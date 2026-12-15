"""Build a tiểu luận in the PTIT layout from one content file, then let Word finish it.

Usage: python dung_tieu_luan.py <bai.py> <out.docx>

The content file (start from assets/mau_bai.py) defines META, MEMBERS, ABBREVIATIONS, INTRO, CHAPTERS, CONCLUSION,
SOURCES and, if needed, APPENDICES. Citations [@key] become the numbers of the reference list, which holds only the
sources the text cites: every [n] has an entry and every entry is cited. Word then refreshes the table of contents,
captions and lists, and exports <out>.pdf next to the .docx. Word runs as its own hidden instance, so a Word window
the user has open is never touched; the output itself must not be open in Word.
"""
import importlib.util
import os
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.shared import Cm, Pt, Twips

import docx_kit as K
import tai_lieu
import word_com

LOGO = Path(__file__).resolve().parent.parent / "assets" / "logo-ptit.png"
MARK = re.compile(r"\*\*(.+?)\*\*|\*(.+?)\*|\[@([^\]]+)\]")
CITE = re.compile(r"\[@([^\]]+)\]")
RANGE = re.compile(r"(\d)–(?=\d)")
CENTER = WD_ALIGN_PARAGRAPH.CENTER
STYLE = {"muc": "MucMoDau", "h2": "Heading2", "h3": "Heading3", "h4": "Heading4", "h5": "Heading5", "p": "Normal",
         "bullet": "GachDauDong1", "bullet2": "GachDauDong2", "num": "LietKe1", "num2": "LietKe2", "guide": "HuongDan"}
HEADINGS = ("muc", "h2", "h3", "h4", "h5")
META_DEFAULTS = dict(school="Học viện Công nghệ Bưu chính Viễn thông", subtitle="", course_code="", cover_info=(),
                     keywords="", header=None, image_root=None, front_lists=True, abbr_widths=(1450, 3620, 4002),
                     cover_info_widths=None, member_widths=(850, 4200, 2300))
META_REQUIRED = ("faculty", "kind", "course", "title_lines", "place_date", "author")
# The cover's place and date line sits in the cover's footer, so it stays at one height whatever the cover holds:
# 1579 twips (2.79 cm) from the paper's bottom edge puts it exactly where the approved cover had it, 1.75 cm inside
# the double frame.
COVER_FOOTER = Twips(1579)


def load(path):
    """The content file as a module; its folder goes on the path so it can import a separate sources file."""
    sys.path.insert(0, str(path.parent))
    spec = importlib.util.spec_from_file_location("bai_tieu_luan", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def bind(text):
    """Word breaks a line after an en dash and splits a range such as 11–12; its no-width non-break character (U+200D)
    after the dash keeps the range whole. (U+2060, the Unicode word joiner, does not: Word ignores it.)"""
    return RANGE.sub(lambda m: m.group(1) + "–\u200d", text)


def centred_widths(rows, total=6200):
    """Column widths that put the cover's label/value block on the frame's centre line. Labels are right-aligned in
    the first column and values left-aligned in the second, so the block is centred when the column boundary sits
    half the difference between the longest label and the longest value away from the table's middle."""
    from PIL import ImageFont

    regular = ImageFont.truetype(r"C:\Windows\Fonts\times.ttf", 260)     # 13 pt at 20 units a point: twips
    bold = ImageFont.truetype(r"C:\Windows\Fonts\timesbd.ttf", 260)
    label = max(regular.getlength(a) for a, _ in rows)
    value = max(bold.getlength(b) for _, b in rows)
    total = max(total, round(label + value) + 4 * 85 + 400)        # both texts, the cell margins and some air
    first = round(total / 2 + (label - value) / 2)
    return [first, total - first]


def cite_parts(inner):
    """“@thu2026, tr. 88; @nghia2026” -> [("thu2026", "tr. 88"), ("nghia2026", "")]: a key, then an optional
    locator (page, article) after a comma."""
    out = []
    for part in inner.split(";"):
        key, _, locator = part.strip().lstrip("@").partition(",")
        out.append((key.strip(), locator.strip()))
    return out


class Bai:
    """The content file, checked: every mistake that would otherwise surface as a wrong page in Word stops the build
    with a message naming the block."""

    def __init__(self, path):
        self.path = Path(path).resolve()
        c = load(self.path)
        self.meta = {**META_DEFAULTS, **c.META}
        missing = [k for k in META_REQUIRED if not self.meta.get(k)]
        if missing:
            raise SystemExit(f"META thiếu: {', '.join(missing)}")
        if isinstance(self.meta["title_lines"], str):
            self.meta["title_lines"] = [self.meta["title_lines"]]
        self.members = list(getattr(c, "MEMBERS", []))
        self.abbreviations = sorted(getattr(c, "ABBREVIATIONS", []), key=lambda a: a[0].casefold())
        self.intro, self.chapters, self.conclusion = list(c.INTRO), list(c.CHAPTERS), list(c.CONCLUSION)
        self.appendices = list(getattr(c, "APPENDICES", []))
        self.sources = dict(c.SOURCES)
        root = Path(self.meta["image_root"]) if self.meta["image_root"] else Path()
        self.image_root = root if root.is_absolute() else (self.path.parent / root).resolve()
        tai_lieu.check(self.sources)
        self._check()
        cited = self.cited_keys()
        self.numbers = tai_lieu.numbering(self.sources, cited)
        self.unused = sorted(set(self.sources) - cited)

    def parts(self):
        """(name, where, blocks) of every part, in reading order; where is intro, chapter, conclusion or appendix."""
        yield "Mở đầu", "intro", self.intro
        for title, blocks in self.chapters:
            yield title, "chapter", blocks
        yield "Kết luận", "conclusion", self.conclusion
        for title, blocks in self.appendices:
            yield title, "appendix", blocks

    def blocks(self):
        for _, _, blocks in self.parts():
            yield from blocks

    def _check(self):
        problems = []
        for name, where, blocks in self.parts():
            if where in ("chapter", "appendix") and CITE.search(name):
                problems.append(f"Tên “{name[:40]}” có trích dẫn: đặt trích dẫn trong đoạn văn")
            for kind, value in blocks:
                at = f"{name[:30]} › {kind}"
                if kind in STYLE:
                    if not isinstance(value, str) or not value.strip():
                        problems.append(f"{at}: nội dung phải là chuỗi chữ khác rỗng")
                    elif kind in HEADINGS and (CITE.search(value) or re.search(r"[.:]\s*$", value)):
                        problems.append(f"{at}: tiêu đề “{value[:40]}” không có trích dẫn và không kết thúc bằng . hoặc :")
                    continue
                if kind not in ("table", "figure"):
                    problems.append(f"{at}: loại khối không có ({', '.join(list(STYLE) + ['table', 'figure'])})")
                    continue
                if where in ("intro", "conclusion"):
                    problems.append(f"{at}: bảng và hình chỉ đặt trong chương hoặc phụ lục")
                if CITE.search(value.get("caption", "")):
                    problems.append(f"{at}: chú thích “{value['caption'][:40]}” có trích dẫn: đưa vào dòng Nguồn")
                if not value.get("source", "").startswith("Nguồn:"):
                    problems.append(f"{at}: thiếu dòng “Nguồn: …”")
                if kind == "table":
                    cols = len(value["widths"])
                    if sum(value["widths"]) > K.TEXT_WIDTH:
                        problems.append(f"{at} “{value['caption'][:30]}”: tổng độ rộng {sum(value['widths'])} > "
                                        f"{K.TEXT_WIDTH} twip (16 cm)")
                    bad = [r for r in [value["header"]] + list(value["rows"]) if len(r) != cols]
                    if bad:
                        problems.append(f"{at} “{value['caption'][:30]}”: {len(bad)} hàng không đủ {cols} cột")
                else:
                    image = self.image_root / value["image"]
                    if not image.is_file():
                        problems.append(f"{at}: không thấy ảnh {image}")
                    if value["width_cm"] > 16:
                        problems.append(f"{at}: hình rộng {value['width_cm']} cm, quá khổ chữ 16 cm")
        if problems:
            raise SystemExit("Nội dung có lỗi:\n  " + "\n  ".join(problems))

    def texts(self):
        for kind, value in self.blocks():
            if kind == "table":
                yield from [value["source"], value.get("note", "")] + [cell for row in value["rows"] for cell in row]
            elif kind == "figure":
                yield value["source"]
            else:
                yield value

    def cited_keys(self):
        keys = set()
        for text in self.texts():
            for m in CITE.finditer(text):
                for k, _ in cite_parts(m.group(1)):
                    if k not in self.sources:
                        raise SystemExit(f"Khóa tài liệu “{k}” không có trong SOURCES, ở: {text[:80]!r}")
                    keys.add(k)
        return keys

    def title(self):
        title = " ".join(self.meta["title_lines"])
        sub = self.meta["subtitle"]
        return f"{title} {sub[0].upper()}{sub[1:]}" if sub else title

    def chapter_has(self, kind):
        return any(k == kind for _, where, blocks in self.parts() if where == "chapter" for k, _ in blocks)

    def images(self):
        return [self.image_root / v["image"] for k, v in self.blocks() if k == "figure"]


class Builder:
    def __init__(self, bai, path):
        self.bai, self.path = bai, path
        self.list_id = None

    # ------------------------------------------------------------------ text
    def runs(self, par, text):
        """Append `text` to `par`, turning **bold**, *italic* and [@key; @key] into runs and citation numbers."""
        pos = 0
        for m in MARK.finditer(text):
            if m.start() > pos:
                par.add_run(bind(text[pos:m.start()]))
            if m.group(1):
                par.add_run(bind(m.group(1))).bold = True
            elif m.group(2):
                par.add_run(bind(m.group(2))).italic = True
            else:
                # One bracket per source, in increasing order: [3], [5]; a locator stays inside its bracket: [14, tr. 88].
                # No-break spaces inside the bracket, so Word never splits it as “[14,” / “tr. 88]”.
                cites = sorted((self.bai.numbers[k], loc.replace(" ", "\u00a0")) for k, loc in cite_parts(m.group(3)))
                par.add_run(bind(", ".join(f"[{n},\u00a0{loc}]" if loc else f"[{n}]" for n, loc in cites)))
            pos = m.end()
        if pos < len(text):
            par.add_run(bind(text[pos:]))
        return par

    def restart_list(self):
        """A new instance of the numbered list, so every list in the text starts again at 1) and a)."""
        numbering = K._numbering_element(self.doc)
        nid = max(int(n.get(K.qn("w:numId"))) for n in numbering.findall(K.qn("w:num"))) + 1
        numbering.append(K.parse_xml(
            f'<w:num {K.W} w:numId="{nid}"><w:abstractNumId w:val="{K.NUM_LIST}"/>'
            f'<w:lvlOverride w:ilvl="0"><w:startOverride w:val="1"/></w:lvlOverride>'
            f'<w:lvlOverride w:ilvl="1"><w:startOverride w:val="1"/></w:lvlOverride></w:num>'))
        return nid

    def numbered(self, kind, text, previous):
        if previous not in ("num", "num2"):
            self.list_id = self.restart_list()
        par = K.add_par(self.doc, STYLE[kind])
        level = 0 if kind == "num" else 1
        K.insert_ordered(par._p.get_or_add_pPr(), K.parse_xml(
            f'<w:numPr {K.W}><w:ilvl w:val="{level}"/><w:numId w:val="{self.list_id}"/></w:numPr>'), K.PPR_ORDER)
        return self.runs(par, text)

    # ------------------------------------------------------------------ tables and figures
    def caption(self, kind, title, appendix, counters):
        sid = "ChuThichBang" if kind == "Bảng" else "Caption"
        if not appendix:
            return K.caption(self.doc, kind, title, sid=sid)
        # Appendix captions are numbered PL1.1, PL1.2…: no chapter number, and they stay out of the chapter lists.
        counters[kind] = counters.get(kind, 0) + 1
        par = K.add_par(self.doc, sid)
        par.add_run(f"{kind} PL{appendix}.{counters[kind]}. ").bold = True
        par.add_run(title)
        return par

    def table_block(self, t, appendix, counters):
        self.caption("Bảng", t["caption"], appendix, counters)
        aligns = [CENTER if i in t.get("center", ()) else None for i in range(len(t["widths"]))]
        # Body cells are filled afterwards so they can carry citations and bold/italic like any paragraph.
        table = K.table(self.doc, [t["header"]] + [[""] * len(row) for row in t["rows"]], list(t["widths"]),
                        aligns=aligns)
        for ri, row in enumerate(t["rows"], start=1):
            for ci, text in enumerate(row):
                self.runs(table.rows[ri].cells[ci].paragraphs[0], text)
        if not t.get("split"):
            # A table shorter than a page keeps its rows together, so it never breaks across two pages.
            for row in table.rows[:-1]:
                for cell in row.cells:
                    for par in cell.paragraphs:
                        par.paragraph_format.keep_with_next = True
        self.runs(K.add_par(self.doc, "Nguon"), t["source"])
        if t.get("note"):                      # a key to the table's wording, on its own line under the source
            self.runs(K.add_par(self.doc, "Nguon"), t["note"])

    def figure_block(self, f, appendix, counters):
        par = K.add_par(self.doc, "Hinh")
        par.add_run().add_picture(str(self.bai.image_root / f["image"]), width=Cm(f["width_cm"]))
        self.caption("Hình", f["caption"], appendix, counters)
        self.runs(K.add_par(self.doc, "Nguon"), f["source"])

    def body(self, blocks, appendix=0):
        counters, previous = {}, None
        for kind, value in blocks:
            if kind == "table":
                self.table_block(value, appendix, counters)
            elif kind == "figure":
                self.figure_block(value, appendix, counters)
            elif kind in HEADINGS:
                K.add_par(self.doc, STYLE[kind], value)
            elif kind in ("num", "num2"):
                self.numbered(kind, value, previous)
            elif kind == "guide":
                self.runs(K.add_par(self.doc, "HuongDan"), f"[Hướng dẫn] {value[0].upper()}{value[1:]}")
            else:
                self.runs(K.add_par(self.doc, STYLE[kind]), value)
            previous = kind

    # ------------------------------------------------------------------ parts
    def cover(self):
        meta, doc = self.bai.meta, self.doc
        # Without a member table the cover would end halfway down; an individual essay drops its middle block by the
        # same amount the table would have taken (70 pt, twice), so the cover keeps the group cover's proportions.
        extra = 0 if self.bai.members or len(meta["cover_info"]) > 6 or len(meta["title_lines"]) > 3 else 1400
        K.add_par(doc, "BiaCoQuan", meta["school"])
        K.add_par(doc, "BiaCoQuan", meta["faculty"])
        K.add_par(doc, "BiaDuongKe")
        logo = K.add_par(doc, "BiaLogo")
        K.spacing_before(logo, 480)
        logo.add_run().add_picture(str(LOGO), width=Cm(3.4))
        kind = K.add_par(doc, "BiaLoaiBai", meta["kind"])
        K.spacing_before(kind, 480)
        course = K.add_par(doc, "BiaHocPhan", f"Học phần: {meta['course']}")
        K.spacing_before(course, 140)
        label = K.add_par(doc, "BiaNhan", "Đề tài")
        K.spacing_before(label, 480 + extra)
        # The title lines break where the content file says, so no compound word is split across them.
        lines = meta["title_lines"]
        last = K.add_par(doc, "BiaDeTai", lines[0])
        for line in lines[1:]:
            last.add_run().add_break()
            last.add_run(line)
        if meta["subtitle"]:
            last = K.add_par(doc, "BiaPhuDe", meta["subtitle"])
        last.paragraph_format.space_after = Cm(0.85) + Twips(extra)
        if meta["cover_info"]:
            rows = [tuple(r) for r in meta["cover_info"]]
            widths = list(meta["cover_info_widths"] or centred_widths(rows))
            info = K.table(doc, rows, widths, style_id="BangKhongVien", header=False, body_style="BiaThongTin")
            for row in info.rows:
                row.cells[0].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT
                for run in row.cells[1].paragraphs[0].runs:
                    run.bold = True
        if self.bai.members:
            label = K.add_par(doc, "BiaNhan", "Sinh viên thực hiện")
            K.spacing_before(label, 300)
            rows = [("STT", "Họ và tên", "Mã sinh viên")] + [(str(i), name, code)
                                                             for i, (name, code) in enumerate(self.bai.members, 1)]
            K.table(doc, rows, list(meta["member_widths"]), aligns=[CENTER, None, CENTER])
        # The section break needs a paragraph after the last table; 1 pt high, it takes no room on the cover.
        end = K.add_par(doc, "BiaLogo")
        end.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY
        end.paragraph_format.line_spacing = Pt(1)

    def front_matter(self):
        doc, bai = self.doc, self.bai
        K.add_par(doc, "TieuDeTrang", "Mục lục")
        toc = K.add_par(doc, "Normal")
        K.add_field(toc, 'TOC \\o "1-3" \\h \\z \\u', "Mục lục sẽ được cập nhật tự động.")
        lists = []
        if bai.abbreviations:
            lists.append(("Danh mục chữ viết tắt", None))
        # A short essay may leave out the lists of tables and figures (META front_lists=False): they open a page.
        if bai.meta["front_lists"] and bai.chapter_has("table"):
            lists.append(("Danh mục bảng", "Bảng"))
        if bai.meta["front_lists"] and bai.chapter_has("figure"):
            lists.append(("Danh mục hình", "Hình"))
        after_table = False
        for i, (title, label_kind) in enumerate(lists):
            par = K.add_par(doc, "TieuDePhan", title)
            if i == 0:
                K.page_break_before(par)      # the lists start on the page after the table of contents
            else:
                # Word leaves an empty paragraph after an updated list, which already spaces the next title.
                K.spacing_before(par, 480 if after_table else 0)
            if label_kind is None:
                # Widths measured so “Application Programming Interface” and the Vietnamese names fit on one line.
                table = K.table(doc, [("Chữ viết tắt", "Tiếng Anh", "Nghĩa tiếng Việt")] + bai.abbreviations,
                                list(bai.meta["abbr_widths"]), aligns=[CENTER, None, None])
                no_break_hyphens(table)
                after_table = True
            else:
                lst = K.add_par(doc, "Normal")
                K.add_field(lst, f'TOC \\h \\z \\c "{label_kind}"', "Danh mục sẽ được cập nhật tự động.")
                after_table = False

    def references(self):
        doc, bai = self.doc, self.bai
        par = K.add_par(doc, "TieuDePhan", "Tài liệu tham khảo")
        K.page_break_before(par)
        groups = [(name, [k for k in keys if k in bai.numbers])
                  for name, keys in zip(("Tiếng Việt", "Tiếng Anh"), tai_lieu.ordered_keys(bai.sources))]
        groups = [(name, keys) for name, keys in groups if keys]
        for name, keys in groups:
            if len(groups) > 1:               # a single-language list needs no group label
                K.add_par(doc, "NhomTaiLieu", name)
            for k in keys:
                entry = K.add_par(doc, "TaiLieu")
                for text, italic in tai_lieu.formatted(bai.sources, k):
                    run = entry.add_run(bind(text))
                    if italic:
                        run.italic = True

    def appendices(self):
        for i, (title, blocks) in enumerate(self.bai.appendices, 1):
            par = K.add_par(self.doc, "TieuDePhan", f"Phụ lục {i}: {title}" if title else f"Phụ lục {i}")
            K.page_break_before(par)
            self.body(blocks, appendix=i)

    # ------------------------------------------------------------------ document
    def build(self):
        meta = self.bai.meta
        word_com.new_blank(self.path)
        self.doc = doc = Document(str(self.path))
        K.install_styles(doc)
        K.install_numbering(doc)
        for child in list(doc.element.body):
            if child.tag != K.qn("w:sectPr"):
                doc.element.body.remove(child)

        self.cover()                                     # section 1: cover
        K.end_section(doc)
        self.front_matter()                              # section 2: contents and lists, roman page numbers
        K.end_section(doc)
        K.add_par(doc, "TieuDePhan", "Mở đầu")           # section 3: Mở đầu, arabic numbering restarts at 1
        self.body(self.bai.intro)
        K.end_section(doc)
        for title, blocks in self.bai.chapters:          # section 4: the chapters
            K.add_par(doc, "Heading1", title)
            self.body(blocks)
        K.end_section(doc)
        K.add_par(doc, "TieuDePhan", "Kết luận")         # section 5: Kết luận, references, appendices
        self.body(self.bai.conclusion)
        self.references()
        self.appendices()

        secs = doc.sections
        for s in secs:
            K.page_setup(s)
            K.drop_header_footer_refs(s)
        # The cover's double frame is equal on all four sides, so its text area is too (2.5 cm each side, the same 16 cm
        # wide): centred lines then sit on the frame's centre line instead of 0.5 cm to the right.
        secs[0].left_margin = secs[0].right_margin = Cm(2.5)
        secs[0].footer_distance = COVER_FOOTER
        border = (f'<w:pgBorders {K.W} w:offsetFrom="page">'
                  + "".join(f'<w:{e} w:val="double" w:sz="4" w:space="28" w:color="000000"/>'
                            for e in ("top", "left", "bottom", "right"))
                  + "</w:pgBorders>")
        K.section_props(secs[0], borders=border)
        K.section_props(secs[1], num_fmt="lowerRoman", num_start=1)
        K.section_props(secs[2], num_fmt="decimal", num_start=1)
        K.section_props(secs[3], num_fmt="decimal")
        K.section_props(secs[4], num_fmt="decimal")
        secs[0].footer.is_linked_to_previous = False
        p = K.clear(secs[0].footer)
        K.set_style(p, "BiaDiaDiem")
        p.add_run(meta["place_date"])
        for s in secs[1:]:
            s.footer.is_linked_to_previous = False
            footer_page(s.footer)
        header = meta["header"] or meta["course"]
        for s, kind in ((secs[2], "part"), (secs[3], "chapter"), (secs[4], "part")):
            s.header.is_linked_to_previous = False
            header_text(s.header, header, kind)
        code = f" ({meta['course_code']})" if meta["course_code"] else ""
        K.set_core_properties(doc, self.bai.title(), f"{meta['kind']} – {meta['course']}{code}", meta["author"],
                              meta["keywords"])
        full_resolution(doc)
        doc.save(str(self.path))


def header_text(hf, left, right_kind):
    """Left: the course; right: the current part's title, or “Chương n” inside the chapters."""
    p = K.clear(hf)
    K.set_style(p, "Header")
    p.add_run(left)
    p.add_run("\t")
    if right_kind == "part":
        K.add_field(p, 'STYLEREF "Tiêu đề phần"', "Mở đầu")
    else:
        p.add_run("Chương ")
        K.add_field(p, "STYLEREF 1 \\s", "1")


def footer_page(hf):
    p = K.clear(hf)
    K.set_style(p, "Footer")
    K.add_field(p, "PAGE", "1")


def no_break_hyphens(table):
    """Hyphenated words in a table (“Co-operation”, “One-Time”) stay whole: Word's own non-breaking hyphen."""
    for row in table.rows:
        for cell in row.cells:
            for par in cell.paragraphs:
                text = par.text
                if "-" not in text:
                    continue
                for run in list(par.runs):
                    run._r.getparent().remove(run._r)
                for i, part in enumerate(text.split("-")):
                    if i:
                        par.add_run()._r.append(K.parse_xml(f"<w:noBreakHyphen {K.W}/>"))
                    par.add_run(part)


def full_resolution(doc):
    """The report is printed: pictures keep every pixel. Word otherwise compresses them to its default 220 ppi when
    saving and again when making the PDF."""
    st = doc.settings.element
    if st.find(K.qn("w:doNotAutoCompressPictures")) is None:
        el = K.parse_xml(f"<w:doNotAutoCompressPictures {K.W}/>")
        later = ("w:forceUpgrade", "w:captions", "w:readModeInkLockDown", "w:smartTagType", "w:schemaLibrary",
                 "w:shapeDefaults", "w:doNotEmbedSmartTags", "w:decimalSymbol", "w:listSeparator")
        anchor = next((a for a in (st.find(K.qn(t)) for t in later) if a is not None), None)
        anchor.addprevious(el) if anchor is not None else st.append(el)
    w14 = "http://schemas.microsoft.com/office/word/2010/wordml"
    if st.find(f"{{{w14}}}defaultImageDpi") is None:          # 330 ppi: Word's highest fixed setting
        st.append(K.parse_xml(f'<w14:defaultImageDpi xmlns:w14="{w14}" w14:val="330"/>'))


def sharp_pictures_in_pdf(pdf, originals):
    """Word's PDF export lowers every picture to about 200 dpi whatever the document asks; for the printed copy, put
    the full-resolution originals back in their place (matched by shape). Text, bookmarks and metadata stay as Word
    wrote them."""
    import fitz
    from PIL import Image

    sizes = {str(p): Image.open(p).size for p in originals}
    doc = fitz.open(pdf)
    done = set()
    for page in doc:
        for img in page.get_images(full=True):
            xref, w, h = img[0], img[2], img[3]
            match = [p for p, (ow, oh) in sizes.items() if abs(ow / oh - w / h) < 0.01 and ow > w]
            if xref not in done and len(match) == 1:
                page.replace_image(xref, filename=match[0])
                done.add(xref)
    tmp = str(pdf) + ".tmp"
    doc.save(tmp, garbage=3, deflate=True)
    doc.close()
    os.replace(tmp, pdf)
    return len(done)


def restore_author(path, author):
    """Word stamps the Office user as 'last modified by' when it saves; put the document's author back."""
    doc = Document(str(path))
    doc.core_properties.author = author
    doc.core_properties.last_modified_by = author
    doc.save(str(path))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    bai = Bai(sys.argv[1])
    out = Path(sys.argv[2]).resolve()
    if out.suffix.lower() != ".docx":
        raise SystemExit("File ra phải có đuôi .docx")
    if (out.parent / ("~$" + out.name[2:])).exists():
        raise SystemExit(f"{out.name} đang mở trong Word: đóng file rồi dựng lại.")
    out.parent.mkdir(parents=True, exist_ok=True)
    Builder(bai, out).build()
    pdf = out.with_suffix(".pdf")
    pages = word_com.finalize(out, pdf)
    restore_author(out, bai.meta["author"])
    swapped = sharp_pictures_in_pdf(pdf, [LOGO] + bai.images())
    print(f"{out.name}: {pages} trang; trích dẫn {len(bai.numbers)} tài liệu; "
          f"{swapped} ảnh trong PDF ở độ phân giải gốc")
    for k, n in sorted(bai.numbers.items(), key=lambda kv: kv[1]):
        print(f"  [{n}] {k}")
    if bai.unused:
        print("Có trong SOURCES nhưng không được trích (không đưa vào danh mục):", ", ".join(bai.unused))
    limit = bai.meta.get("max_pages")
    if limit and pages > limit:
        print(f"CẢNH BÁO: {pages} trang, vượt giới hạn {limit} trang")


if __name__ == "__main__":
    main()
