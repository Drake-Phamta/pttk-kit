"""QA of a saved deck, from the .pptx file itself (no PowerPoint): what a lecturer would catch, checked by machine.

Usage: python qa_deck.py <deck.pptx> [--config qa.json] [--final]

Always checked:
  notes     every slide has speaker notes in the kit's format: first line "[who · how long]", then the script,
            then "Nguồn: ..." saying where the slide's numbers come from
  glyphs    every character of every run exists in the face that run names (no silent font substitution)
  fonts     every face used that is not a Windows/Office system font is embedded in the file; file size
  props     creator / last modified by = the team (config "author"), not the Windows or Office account;
            no tool or AI names in the file's metadata and text (Claude, Anthropic, ChatGPT, OpenAI, Copilot, ...)
  wording   no version strings on slides or in notes (v12, nháp, draft, "bản 3"), plus the config's own
            forbidden patterns; placeholders ("[..]", "[điền sau]", TODO, [[...]] in notes, and any run that is
            only "[words]" as ppt_kit draws [[words]] on a slide) are listed, and fail with --final
Checked when the config gives the source:
  numbers   every number on the slides and in the notes appears, in the same format, in the source text (the
            report: .pdf, .md/.txt, or the string literals of a .py content file); exempt: the frame ("!!c_..."),
            axis tick labels (names with "tick" or "_axis", or starting "!!y"), shapes matching
            "numbers_exempt_shapes", text matching a "numbers_exempt" regex, code panels, "Dòng N" line references,
            "(Bấm N)" click cues and the notes' first line. Addresses and versions (127.0.0.1, 25.9.8) are compared
            verbatim as one token. A Markdown source is read as plain text: cite it in the notes as "tệp, dòng a–b"
  refs      every "§x.y", "Bảng x.y", "Hình x.y" in slides and notes exists in the report PDF
  code      every code panel (a box in the code font, several lines) equals contiguous whole lines of the file
            named by the header text above it ("code": {"name.py": "path" | {"git": repo, "ref": r, "path": p}})
  chips     every chip (a rounded pill + one text, grouped) reads exactly as one of "chips_allowed"

qa.json (every key optional):
  {"author": "Nguyễn A, Trần B", "main_slides": 24, "max_mb": 40, "code_font": "Consolas",
   "numbers_source": ["D:/.../bai.py"], "numbers_exempt_shapes": "duration|partno",
   "numbers_exempt": ["\\bPython 3\\.\\d+\\b"],
   "refs_pdf": "D:/.../BaoCao.pdf", "code": {...}, "chips_allowed": ["Được ủng hộ", ...],
   "forbidden": [["(?i)xử lý ảnh", "names the other course"], ...], "notes_min_script": 60,
   "source_label": "Nguồn:"}
Exit code 0 when every check passes.
"""
import argparse
import ast
import getpass
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path

from pptx import Presentation

import fontinfo

sys.stdout.reconfigure(encoding="utf-8")
ap = argparse.ArgumentParser()
ap.add_argument("deck")
ap.add_argument("--config")
ap.add_argument("--final", action="store_true", help="placeholders fail (the file is about to be handed in)")
a = ap.parse_args()
deck = Path(a.deck)
cfg = json.loads(Path(a.config).read_text(encoding="utf8")) if a.config else {}
prs = Presentation(deck)
z = zipfile.ZipFile(deck)
CODE_FONT = cfg.get("code_font", "Consolas")
SOURCE_LABEL = cfg.get("source_label", "Nguồn:")
results = {}


def check(name, problems, info=None):
    results[name] = (problems, info or [])


def norm(s):
    return (s.replace("\u00a0", " ").replace("\u2009", " ").replace("\u202f", " ").replace("\u200b", "")
            .replace("\u000b", "\n"))


def shapes_of(container):
    for shp in container.shapes:
        if shp.shape_type == 6:  # group
            yield from shapes_of(shp)
        else:
            yield shp


def fonts_of(shp):
    return {r.font.name for p in shp.text_frame.paragraphs for r in p.runs}


def is_code(shp):
    return (shp.has_text_frame and CODE_FONT in fonts_of(shp) and len(shp.text_frame.paragraphs) > 1
            and not shp.text_frame.text.replace("\n", "").strip().isdigit())


def is_gutter(shp):
    return shp.has_text_frame and CODE_FONT in fonts_of(shp) and shp.text_frame.text.replace("\n", "").strip(
        ).isdigit()


def notes_of(slide):
    return slide.notes_slide.notes_text_frame.text if slide.has_notes_slide else ""


def slide_texts(slide):
    return [(s, norm(s.text_frame.text)) for s in shapes_of(slide) if s.has_text_frame and s.text_frame.text.strip()]


n_slides = len(prs.slides)
main = cfg.get("main_slides", n_slides)

# ================================================================ notes
problems, info = [], []
min_script = cfg.get("notes_min_script", 60)
for k, slide in enumerate(prs.slides, 1):
    txt = norm(notes_of(slide))
    lines = txt.splitlines()
    tag_ok = bool(lines) and re.match(r"^\[.+\]$", lines[0].strip()) is not None
    at = txt.find(SOURCE_LABEL)
    script = txt[len(lines[0]) if lines else 0:at if at > 0 else None].strip()
    ok = tag_ok and at > 0 and len(script) >= min_script and len(txt[at + len(SOURCE_LABEL):].strip()) > 5
    info.append(f"slide {k:2d}: {len(txt):5d} chars {'ok' if ok else 'MISSING PARTS'}: {lines[0] if lines else ''}")
    if not ok:
        why = [w for w, bad in (("[tag] first line", not tag_ok), (f"script >= {min_script} chars",
                                len(script) < min_script), (f"'{SOURCE_LABEL} ...'", at <= 0)) if bad]
        problems.append(f"slide {k}: notes need " + ", ".join(why or ["a source after the label"]))
check("notes", problems, info)

# ================================================================ glyphs, per run against the run's face
problems, info, used, cmaps = [], [], {}, {}
theme_minor = None
m = re.search(r'<a:minorFont><a:latin typeface="([^"]+)"', z.read("ppt/theme/theme1.xml").decode("utf8"))
if m:
    theme_minor = m.group(1)
for k, slide in enumerate(prs.slides, 1):
    for shp in shapes_of(slide):
        if not shp.has_text_frame:
            continue
        for p in shp.text_frame.paragraphs:
            for r in p.runs:
                face = r.font.name or theme_minor or "?"
                if face not in cmaps:
                    fi = fontinfo.find(face, bool(r.font.bold), bool(r.font.italic))
                    cmaps[face] = fi.cmap if fi else None
                if cmaps[face] is None:
                    problems.append(f"slide {k}: face {face!r} is not installed here: {r.text[:30]!r}")
                    cmaps[face] = set()  # report once
                    continue
                for ch in r.text:
                    if ch in "\n\t\v\u000b":
                        continue
                    used.setdefault(face, set()).add(ch)
                    if cmaps[face] and ord(ch) not in cmaps[face]:
                        problems.append(f"slide {k}: {ch!r} (U+{ord(ch):04X}) missing in {face}: {r.text[:30]!r}")
for face, chars in sorted(used.items()):
    info.append(f"{face}: {len(chars)} characters, non-ASCII: " + "".join(sorted(c for c in chars if ord(c) > 127)))
check("glyphs", problems, info)

# ================================================================ fonts embedded, size
pres_xml = z.read("ppt/presentation.xml").decode("utf8")
embedded = re.findall(r'<p:embeddedFont><p:font typeface="([^"]+)"', pres_xml)
problems = [f"{f!r} is used but not embedded (the lecturer's PowerPoint would substitute it)"
            for f in sorted(used) if not fontinfo.is_system(f) and f not in embedded]
size_mb = deck.stat().st_size / 1e6
if size_mb > cfg.get("max_mb", 40):
    problems.append(f"file is {size_mb:.1f} MB (limit {cfg.get('max_mb', 40)})")
media = sorted(((i.file_size, i.filename) for i in z.infolist() if i.filename.startswith(("ppt/media/",
                                                                                        "ppt/model3d/"))),
               reverse=True)[:5]
check("fonts", problems, [f"embedded: {embedded}", f"size {size_mb:.1f} MB, {n_slides} slides "
                          f"({main} main + {n_slides - main} appendix)"]
      + [f"largest media: {n} {s / 1e6:.2f} MB" for s, n in media])

# ================================================================ properties, tool names
core = z.read("docProps/core.xml").decode("utf8")
creator = re.search(r"<dc:creator>(.*?)</dc:creator>", core)
last = re.search(r"<cp:lastModifiedBy>(.*?)</cp:lastModifiedBy>", core)
creator, last = (creator.group(1) if creator else ""), (last.group(1) if last else "")
problems, info = [], [f"creator {creator!r}, last modified by {last!r}"]
want = cfg.get("author")
if want and (creator != want or last != want):
    problems.append(f"creator/lastModifiedBy should be {want!r} (finalize() writes it; saving in PowerPoint "
                    "afterwards puts the Office account back)")
user = getpass.getuser()
for who in (creator, last):
    if who and who.casefold() in (user.casefold(), "admin", "user", "administrator"):
        problems.append(f"{who!r} is this computer's account, not the team")
    if "[" in who or "]" in who:
        problems.append(f"author {who!r} is still a placeholder")
TOOL = re.compile(r"\b(Claude|Anthropic|ChatGPT|OpenAI|Copilot|Gemini|GPT-\d|Midjourney|generated by AI)\b", re.I)
for item in z.infolist():
    if item.filename.endswith(".xml") and not item.filename.startswith("ppt/theme"):
        for mt in TOOL.finditer(z.read(item.filename).decode("utf8", "replace")):
            problems.append(f"{item.filename}: names {mt.group()!r}")
check("props", problems, info)

# ================================================================ wording
# a document's own version (v12, nháp, "bản 3"), not a software version such as "API bản 1.2.0" or "Python 3.12"
VERSION = re.compile(r"(?i)(?<![\w/.])v\d{1,2}(?![\w.])|\bnháp\b|\bnhap\d+|\bdraft\b|\bbản\s\d+\b(?![.,]\d)|\(v\d")
PLACEHOLDER = re.compile(r"\[\[[^\]]+\]\]|\[(?:\.\.|…|\.\.\.|điền[^\]]*|chờ[^\]]*|TODO[^\]]*)\]"
                         r"|\bTODO\b|\bFIXME\b|\bXXX\b|lorem", re.I)
forbidden = [(re.compile(p), why) for p, why in cfg.get("forbidden", [])]
# ppt_kit draws [[x]] as "[x]" in the warn colour, i.e. as a run of its own: a run that is only "[...]" with a letter
# in it is a placeholder (a CI such as "[0,031; 0,075]" has a ';', a reference "[3]" no letter)
RUN_PLACEHOLDER = re.compile(r"\[[^\];]*[^\W\d_][^\];]*\]")
problems, info = [], []
for k, slide in enumerate(prs.slides, 1):
    for shp in shapes_of(slide):
        if shp.has_text_frame and not is_code(shp):
            for p in shp.text_frame.paragraphs:
                for r in p.runs:
                    if RUN_PLACEHOLDER.fullmatch(r.text.strip()):
                        msg = f"slide {k} slide: placeholder {r.text.strip()!r} in {norm(p.text)[:50]!r}"
                        (problems if a.final else info).append(msg)
    texts = [("slide", t) for s, t in slide_texts(slide) if not is_code(s)]
    texts.append(("notes", norm(notes_of(slide))))
    for where, t in texts:
        for mt in VERSION.finditer(t):
            problems.append(f"slide {k} {where}: version string {t[max(0, mt.start() - 25):mt.end() + 15]!r}")
        for mt in PLACEHOLDER.finditer(t):
            msg = f"slide {k} {where}: placeholder {t[max(0, mt.start() - 25):mt.end() + 10]!r}"
            (problems if a.final else info).append(msg)
        for pat, why in forbidden:
            for mt in pat.finditer(t):
                problems.append(f"slide {k} {where}: {why}: {t[max(0, mt.start() - 30):mt.end() + 30]!r}")
check("wording", problems, info)

# ================================================================ numbers against the source text
if cfg.get("numbers_source"):
    parts = []
    for src in cfg["numbers_source"]:
        p = Path(src)
        if p.suffix.lower() == ".pdf":
            import fitz
            parts.append("\n".join(pg.get_text() for pg in fitz.open(p)))
        elif p.suffix.lower() == ".py":
            tree = ast.parse(p.read_text(encoding="utf8"))
            parts.append(" ".join(n.value for n in ast.walk(tree)
                                  if isinstance(n, ast.Constant) and isinstance(n.value, str)))
        else:
            parts.append(p.read_text(encoding="utf8"))
    source = norm("\n".join(parts))
    NUM = re.compile(r"(?<![\w.,/])([−+±]?)(\d{1,3}(?:\.\d{3})+|\d+)(,\d+)?(/\d+(?:/\d+)?)?(?![\w])")
    REF = re.compile(r"§\s?\d+(?:\.\d+)*|\b(?:Bảng|Hình|bảng|hình)\s\d+\.\d+[a-d]?|\b[Mm]ục\s\d+(?:\.\d+)*"
                     r"|\bChương\s\d|\bPL\s?\d+")
    # the frame's corners and the kit's axis tick labels (x: "!!x_tick", y: "tick_y" or "!!y<k>"); titles named
    # "!!title" are checked like any text
    SKIP = re.compile(r"^!!c_|tick|_axis|^!!y" + ("|" + cfg["numbers_exempt_shapes"]
                                                  if cfg.get("numbers_exempt_shapes") else ""))
    EXEMPT_TEXT = [re.compile(p) for p in cfg.get("numbers_exempt", [])]   # text patterns not to check (regex)
    DOTTED = re.compile(r"(?<![\w.])\d+(?:\.\d+){2,}(?![\w.])")            # 127.0.0.1, 25.9.8: one token each

    def in_source(sign, num):
        token = re.escape(sign + num) if sign else re.escape(num)
        return re.search(rf"(?<![\d])(?<!\d[.,]){token}(?![\d])(?![.,]\d)", source) is not None

    def dotted_problems(t, where):
        """Addresses and versions are checked verbatim, then removed before the number scan."""
        out = [f"{where}: {m.group()} not in the source" for m in DOTTED.finditer(t) if m.group() not in source]
        return DOTTED.sub(" ", t), out

    def numbers(t):
        for pat in EXEMPT_TEXT:
            t = pat.sub(" ", t)
        t = REF.sub(" ", t)
        t = re.sub(r"\(Bấm\s\d+[):]", " ", t)  # click cues in the notes
        t = re.sub(r"\b[Dd]òng\s\d+(?:\s?[–-]\s?\d+|\s(?:tới|đến)\s\d+)?(?:\svà\s\d+(?:\s(?:tới|đến)\s\d+)?)?",
                   " ", t)  # "Dòng 12-18": line numbers of a code excerpt
        for mt in NUM.finditer(t):
            sign, whole, dec, frac = mt.groups()
            yield sign, whole + (dec or "") + (frac or "")

    problems, n_checked = [], 0
    for k, slide in enumerate(prs.slides, 1):
        for s, t in slide_texts(slide):
            if SKIP.search(s.name) or is_code(s) or is_gutter(s):
                continue
            t, bad = dotted_problems(t, f"slide {k} '{s.name}'")
            problems += bad
            for sign, num in numbers(t):
                n_checked += 1
                if not in_source(sign, num):
                    problems.append(f"slide {k} '{s.name}': {sign}{num} not in the source: {t[:70]!r}")
        body = norm(notes_of(slide)).split("\n", 1)
        rest, bad = dotted_problems(body[1] if len(body) > 1 else "", f"slide {k} notes")
        problems += bad
        for sign, num in numbers(rest):
            n_checked += 1
            if not in_source(sign, num):
                problems.append(f"slide {k} notes: {sign}{num} not in the source")
    check("numbers", problems, [f"{n_checked} numbers checked against {len(source):,} characters of source"])

# ================================================================ references against the report PDF
if cfg.get("refs_pdf"):
    import fitz
    pdf_text = "\n".join(pg.get_text() for pg in fitz.open(cfg["refs_pdf"]))
    sections = set(re.findall(r"^(\d+\.\d+(?:\.\d+)?) \S", pdf_text, re.M))
    tables = set(re.findall(r"Bảng (\d+\.\d+)\. ", pdf_text))
    figures = set(re.findall(r"Hình (\d+\.\d+)\. ", pdf_text))
    problems, seen = [], set()
    for k, slide in enumerate(prs.slides, 1):
        for t in [t for _, t in slide_texts(slide)] + [norm(notes_of(slide))]:
            for mt in re.finditer(r"§\s?(\d+(?:\.\d+)+)", t):
                seen.add("§" + mt.group(1))
                if mt.group(1) not in sections:
                    problems.append(f"slide {k}: §{mt.group(1)} is not a heading of the report")
            for kind, pool in (("Bảng", tables), ("Hình", figures)):
                for mt in re.finditer(rf"\b{kind}\s(\d+\.\d+)", t):
                    seen.add(f"{kind} {mt.group(1)}")
                    if mt.group(1) not in pool:
                        problems.append(f"slide {k}: {kind} {mt.group(1)} is not in the report")
    check("refs", problems, [f"report: {len(sections)} headings, {len(tables)} tables, {len(figures)} figures; "
                             f"deck cites {len(seen)}: " + ", ".join(sorted(seen))])

# ================================================================ code panels against their sources
if cfg.get("code"):
    def source_lines(spec):
        if isinstance(spec, str):
            return Path(spec).read_text(encoding="utf8").splitlines()
        out = subprocess.run(["git", "-C", spec["git"], "show", f"{spec['ref']}:{spec['path']}"],
                             capture_output=True, check=True).stdout
        return out.decode("utf8").splitlines()

    names = {k.lower(): v for k, v in cfg["code"].items()}
    problems, info = [], []
    for k, slide in enumerate(prs.slides, 1):
        shapes = list(shapes_of(slide))
        boxes = [s for s in shapes if is_code(s)]
        heads = [s for s in shapes if s.has_text_frame and re.match(r"^[\w./-]+\.\w{1,5}\b",
                                                                    s.text_frame.text.strip())]
        for box in boxes:
            above = [h for h in heads if h.top < box.top and not is_code(h)]
            if not above:
                problems.append(f"slide {k}: code panel without a file-name header above it")
                continue
            head = max(above, key=lambda h: h.top).text_frame.text.strip()
            fname = re.match(r"^([\w./-]+\.\w{1,5})", head).group(1)
            spec = names.get(fname.lower()) or names.get(Path(fname).name.lower())
            if spec is None:
                problems.append(f"slide {k}: {fname} has no source in the config's \"code\"")
                continue
            src = source_lines(spec)
            got = [p.text for p in box.text_frame.paragraphs]
            hits = [i for i in range(len(src)) if src[i:i + len(got)] == got]
            if hits:
                info.append(f"slide {k}: {fname} lines {hits[0] + 1}-{hits[0] + len(got)} identical "
                            f"({len(got)} lines)")
            else:
                bad = [g for g in got if g not in src][:2]
                problems.append(f"slide {k}: {fname}: the panel is not whole contiguous source lines; "
                                f"first differing rows {bad!r}")
    check("code", problems, info)

# ================================================================ chips against the allowed wording
if cfg.get("chips_allowed"):
    allowed = {norm(c) for c in cfg["chips_allowed"]}
    problems, info = [], []

    def groups_of(container):
        for shp in container.shapes:
            if shp.shape_type == 6:
                yield shp
                yield from groups_of(shp)

    for k, slide in enumerate(prs.slides, 1):
        for g in groups_of(slide):
            items = list(g.shapes)
            if len(items) == 2 and items[0].shape_type == 1 and items[1].has_text_frame:
                try:
                    pill = items[0].auto_shape_type == 5  # rounded rectangle
                except (AttributeError, ValueError):
                    pill = False
                if pill:
                    words = norm(items[1].text_frame.text).replace("\n", " ")
                    info.append(f"slide {k}: chip {words!r}")
                    if words not in allowed:
                        problems.append(f"slide {k}: chip {words!r} is not one of chips_allowed")
    check("chips", problems, info)

# ================================================================ report
fail = 0
for name, (problems, info) in results.items():
    print(f"== {name}: {'PASS' if not problems else 'FAIL'}")
    for line in info:
        print("   ", line)
    for line in problems:
        print("   !!", line)
    fail += bool(problems)
print("== summary:", "all checks pass" if not fail else f"{fail} check(s) fail")
sys.exit(1 if fail else 0)
