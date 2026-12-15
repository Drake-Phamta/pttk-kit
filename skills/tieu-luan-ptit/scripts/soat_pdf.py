"""Check the PDF that Word exported, page by page: Word's real layout is the ground truth for everything a reader sees.

Usage: python soat_pdf.py <file.pdf> [--max-pages N] [--bai <bai.py>] [--chi-tiet]
  --bai       the content file, whose COMPOUNDS list joins the compound words checked in titles
  --chi-tiet  also print every table-of-contents line with the page it was found on

Errors (exit code 1): paper not A4; text, tables or pictures outside the margins; a missing or off-centre page number;
a missing running header; a table of contents or list whose page numbers do not match the pages; a field error left
in the text; a font that is not embedded; a picture under 200 dpi at its printed size; more pages than allowed.
Warnings: justified lines stretched over 1.6 times a normal space, one-word last lines, numbers split from their units,
citations split or pushed to the start of a line, ranges split after the dash, titles split inside a compound word or
ending on one word, headings left at the foot of a page, grey text, little room left at the end of a part.
A file someone else sent (downloaded) is checked with python -I.
"""
import importlib.util
import re
import site
import statistics
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))   # the skill's own modules, also under python -I
sys.path.append(site.getusersitepackages())                  # python -I leaves out the user's packages (PyMuPDF)
import fitz  # noqa: E402

from tu_ghep import BASE, split_between  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
OPTIONS = {"--max-pages": None, "--bai": None}
args = []
rest = iter(sys.argv[1:])
for a in rest:
    if a in OPTIONS:
        OPTIONS[a] = next(rest, None)
    elif not a.startswith("--"):
        args.append(a)
if not args:
    raise SystemExit(__doc__)
MAX_PAGES = int(OPTIONS["--max-pages"]) if OPTIONS["--max-pages"] else None
COMPOUNDS = set(BASE)
if OPTIONS["--bai"]:
    bai_path = Path(OPTIONS["--bai"]).resolve()
    sys.path.insert(0, str(bai_path.parent))
    spec = importlib.util.spec_from_file_location("bai_tieu_luan", bai_path)
    bai = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(bai)
    COMPOUNDS |= {c.lower() for c in getattr(bai, "COMPOUNDS", [])}

CM = 72 / 2.54
MM = 72 / 25.4
W, H = 21 * CM, 29.7 * CM
LEFT, RIGHT, TOP, BOTTOM = 3 * CM, W - 2 * CM, 2.5 * CM, H - 2.5 * CM
BULLET_TEXT = LEFT + 1077 / 20          # where the text of a bulleted item (and its wrapped lines) starts
LINE = 19.4                             # one line of body text: 13 pt at 1.3 line spacing
TOL = 1.0
UNITS = {"đồng", "nghìn", "triệu", "tỷ", "usd", "%", "trang", "ngày", "tháng", "năm", "tuần", "giờ", "phút", "giây",
         "người", "sinh", "lần", "km", "kg", "m", "cm", "mm", "gb", "mb", "phần", "điểm", "câu", "phiếu", "bài",
         "đơn", "lượt", "trường", "tài", "token", "mẫu"}
LEAD_WORDS = {"tháng", "năm", "số", "điều", "khoản", "mục", "tr.", "trang", "hình", "bảng", "chương", "ngày", "phụ"}
FIELD_ERRORS = ("Error!", "Lỗi!", "Reference source not found", "No table of contents entries found",
                "không tìm thấy nguồn tham chiếu")

doc = fitz.open(args[0])
errors, warnings, notes = [], [], []


def err(page, msg):
    errors.append(f"tr.PDF {page:>2}: {msg}" if page else msg)


def warn(page, msg):
    warnings.append(f"tr.PDF {page:>2}: {msg}" if page else msg)


def norm(text):
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", text)).strip().casefold()


def rows_of(page):
    """Visual lines of a page: the text lines PyMuPDF finds, pieces on one baseline merged, sorted top to bottom."""
    pieces = []
    for b in page.get_text("dict")["blocks"]:
        for ln in b.get("lines", []):
            spans = [s for s in ln["spans"] if s["text"].strip()]
            if spans:
                pieces.append((ln["bbox"], spans))
    pieces.sort(key=lambda p: (round(p[0][1]), p[0][0]))
    rows = []
    for bbox, spans in pieces:
        if rows and abs(rows[-1]["y0"] - bbox[1]) < 1.5:
            r = rows[-1]
            r["spans"] += spans
            r["x0"], r["x1"] = min(r["x0"], bbox[0]), max(r["x1"], bbox[2])
            r["y1"] = max(r["y1"], bbox[3])
        else:
            rows.append(dict(y0=bbox[1], y1=bbox[3], x0=bbox[0], x1=bbox[2], spans=list(spans)))
    # A justified line ends with a space that PyMuPDF counts in the line's box; the edges come from the words instead.
    words = page.get_text("words")
    for r in rows:
        r["spans"].sort(key=lambda s: s["bbox"][0])
        r["text"] = " ".join(s["text"].strip() for s in r["spans"])
        r["size"] = max(s["size"] for s in r["spans"])
        r["bold"] = all(s["flags"] & 16 for s in r["spans"])
        ws = [w for w in words if r["y0"] - 1 <= (w[1] + w[3]) / 2 <= r["y1"] + 1]
        if ws:
            r["x0"], r["x1"] = min(w[0] for w in ws), max(w[2] for w in ws)
    return rows


pages = []
for pno, page in enumerate(doc, 1):
    rows = rows_of(page)
    body = [r for r in rows if r["y0"] >= TOP - 2 and r["y1"] <= BOTTOM + 2]
    head = [r for r in rows if r["y1"] < TOP - 2]
    foot = [r for r in rows if r["y0"] > BOTTOM + 2]
    number = foot[-1]["text"].strip() if foot else ""
    kind = "cover" if pno == 1 else "front" if re.fullmatch(r"[ivxlcdm]+", number) else (
        "body" if number.isdigit() else "?")
    pages.append(dict(no=pno, page=page, rows=rows, body=body, head=head, foot=foot, number=number, kind=kind))

# ------------------------------------------------------------------ paper, margins, header and footer
print("== Trang, lề, đầu trang, chân trang")
for p in pages:
    page, pno = p["page"], p["no"]
    if abs(page.rect.width - W) > 1 or abs(page.rect.height - H) > 1:
        err(pno, f"khổ giấy {page.rect.width:.1f}×{page.rect.height:.1f} pt, không phải A4")
    if p["kind"] == "cover":
        continue
    for r in p["body"]:
        if r["x0"] < LEFT - TOL:
            err(pno, f"chữ lấn lề trái ({r['x0']:.1f} < {LEFT:.1f}): {r['text'][:50]!r}")
        if r["x1"] > RIGHT + TOL:
            err(pno, f"chữ lấn lề phải ({r['x1']:.1f} > {RIGHT:.1f}): {r['text'][:50]!r}")
    for b in page.get_text("dict")["blocks"]:
        if b["type"] == 1 and (b["bbox"][0] < LEFT - TOL or b["bbox"][2] > RIGHT + TOL):
            err(pno, f"hình vượt lề: x {b['bbox'][0]:.1f}–{b['bbox'][2]:.1f}")
    for dr in page.get_drawings():
        r = dr["rect"]
        if (r.x0 < LEFT - TOL or r.x1 > RIGHT + TOL) and r.y0 > TOP - 2 and r.y1 < BOTTOM + 2:
            err(pno, f"đường kẻ/bảng vượt lề: x {r.x0:.1f}–{r.x1:.1f}")
    if p["kind"] == "?":
        err(pno, f"không đọc được số trang ở chân trang ({p['number']!r})")
    elif p["foot"]:
        f = p["foot"][-1]
        centre = (f["x0"] + f["x1"]) / 2
        if abs(centre - (LEFT + RIGHT) / 2) > 2:
            err(pno, f"số trang “{p['number']}” không nằm giữa khối chữ (tâm {centre:.1f}, cần {(LEFT + RIGHT) / 2:.1f})")
    if p["kind"] == "body" and not p["head"]:
        err(pno, "thiếu đầu trang")
    if p["kind"] == "front" and p["head"]:
        warn(pno, f"trang mục lục/danh mục có đầu trang: {p['head'][0]['text'][:50]!r}")
    for r in p["head"]:
        if r["x0"] < LEFT - TOL or r["x1"] > RIGHT + TOL:
            err(pno, f"đầu trang lệch khỏi lề chữ: x {r['x0']:.1f}–{r['x1']:.1f}")
nums = [p["number"] for p in pages if p["kind"] == "body"]
if nums and nums[0] != "1":
    err(0, f"phần Mở đầu phải bắt đầu ở trang 1, đang là {nums[0]}")
if any(int(b) != int(a) + 1 for a, b in zip(nums, nums[1:])):
    err(0, f"số trang không liên tục: {', '.join(nums)}")
print(f"{len(doc)} trang: bìa, {sum(p['kind'] == 'front' for p in pages)} trang số La Mã, "
      f"{len(nums)} trang số Ả Rập ({nums[0] if nums else '–'}–{nums[-1] if nums else '–'})")
if MAX_PAGES and len(doc) > MAX_PAGES:
    err(0, f"{len(doc)} trang, vượt giới hạn {MAX_PAGES} trang")
for p in pages:
    text = p["page"].get_text()
    for bad in FIELD_ERRORS:
        if bad in text:
            err(p["no"], f"còn lỗi trường của Word: “{bad}”")

# ------------------------------------------------------------------ fonts and sizes
print("== Phông, cỡ chữ")
fonts, sizes = {}, {}
for p in pages:
    for r in p["rows"]:
        for s in r["spans"]:
            fonts[s["font"]] = fonts.get(s["font"], 0) + len(s["text"].strip())
            sizes[round(s["size"], 1)] = sizes.get(round(s["size"], 1), 0) + len(s["text"].strip())
print("phông (số ký tự nhìn thấy):", fonts)
print("cỡ chữ (pt: số ký tự):", dict(sorted(sizes.items())))
for name, count in fonts.items():
    if count and not name.replace(" ", "").lower().startswith("timesnewroman"):
        err(0, f"chữ nhìn thấy dùng phông {name} ({count} ký tự); chỉ được Times New Roman")
embedded = {}
for pno in range(len(doc)):
    for xref, ext, ftype, base, name, enc, *rest in doc.get_page_fonts(pno):
        embedded[base] = ext
for base, ext in sorted(embedded.items()):
    if not ext or ext == "n/a":
        err(0, f"phông {base} chưa được nhúng vào PDF")
others = sorted(b for b in embedded if "TimesNewRoman" not in b.replace(" ", ""))
if others:
    notes.append(f"Phông khác có trong PDF (chỉ dùng cho dấu cách, tab vô hình do Word tự chèn): {', '.join(others)}")

# ------------------------------------------------------------------ table of contents and lists
print("== Mục lục và danh mục")
entries = []
for p in pages:
    if p["kind"] != "front":
        continue
    pending, last_y = "", None
    for r in p["body"]:
        if abs(r["size"] - 13) > 0.3:        # titles (16 pt) and the abbreviation table (12 pt) are not entries
            pending = ""
            continue
        if last_y is not None and r["y0"] - last_y > 25:
            pending = ""
        last_y = r["y0"]
        # An entry ends with dot leaders and its page number; a long title fills its line, leaving a single dot.
        m = re.match(r"^(.*?)\s*\.[\s.…]*(\d+|[ivxlcdm]+)$", r["text"])
        if m:
            entries.append((p["no"], (pending + " " + m.group(1)).strip(), m.group(2)))
            pending = ""
        else:                                # the first line of an entry that wraps
            pending = (pending + " " + r["text"]).strip()
body_pages = [p for p in pages if p["kind"] == "body"]


def matches(row, key, heading):
    """A heading is set bold; a long one wraps, so its first line may hold only the start of the key."""
    t = norm(row["text"])
    if heading and not row["bold"]:
        return False
    return t.startswith(key) or (len(t) >= 12 and key.startswith(t))


start = 0           # headings come in page order, so each search starts where the previous heading was found
checked = 0
front_pages = [p for p in pages if p["kind"] == "front"]
for front_no, title, number in entries:
    if not number.isdigit():
        # A list in the front matter (Danh mục …) carries a roman page number: find its title on those pages.
        key = norm(title)[:30]
        found = next((p for p in front_pages if any(r["size"] >= 15.5 and norm(r["text"]).startswith(key)
                                                    for r in p["body"])), None)
        if found is None:
            err(front_no, f"không tìm thấy trang “{title[:50]}” mà mục lục ghi trang {number}")
            continue
        checked += 1
        if "--chi-tiet" in sys.argv:
            print(f"  {number:>3} → trang {found['number']:>3}  {title[:70]}")
        if found["number"] != number:
            err(front_no, f"“{title[:50]}” ghi trang {number}, nhưng nằm ở trang {found['number']}")
        continue
    caption = title.casefold().startswith(("bảng", "hình"))
    key = norm(title)[:30]
    found = next((i for i in range(0 if caption else start, len(body_pages))
                  if any(matches(r, key, not caption) for r in body_pages[i]["body"])), None)
    if found is None:
        err(front_no, f"không tìm thấy trong bài mục “{title[:50]}” mà mục lục/danh mục ghi trang {number}")
        continue
    checked += 1
    printed = body_pages[found]["number"]
    if "--chi-tiet" in sys.argv:
        print(f"  {number:>3} → trang {printed:>3}  {title[:70]}")
    if printed != number:
        err(front_no, f"“{title[:50]}” ghi trang {number}, nhưng nằm ở trang {printed}")
    if not caption:
        start = found
print(f"{checked}/{len(entries)} dòng mục lục và danh mục đã đối chiếu với trang thật")

# ------------------------------------------------------------------ line breaks
print("== Ngắt dòng")
gap_ratios = []
for p in pages:
    # Titles set large (the cover's title, part and chapter titles) break where Word wraps them: a word left alone on
    # the last line, or a compound split across two lines, shows at a glance.
    titles = [r for r in p["rows"] if r["size"] >= 15.5]
    groups = []
    for r in titles:
        if groups and 0 < r["y0"] - groups[-1][-1]["y0"] < 30:
            groups[-1].append(r)
        else:
            groups.append([r])
    for g in groups:
        for a, b in zip(g, g[1:]):
            if split_between(a["text"], b["text"], COMPOUNDS):
                warn(p["no"], f"tên “{g[0]['text'][:30]}…” ngắt giữa từ ghép “{a['text'].split()[-1]} / "
                              f"{b['text'].split()[0]}”: dùng dấu cách không ngắt (\\u00a0) giữa hai âm tiết")
        if len(g) > 1 and len(g[-1]["text"].split()) == 1:
            warn(p["no"], f"tên “{g[0]['text'][:30]}…” có dòng cuối chỉ một chữ “{g[-1]['text']}”: viết lại hoặc "
                          "ngắt dòng chủ động")
    if p["kind"] != "body":
        continue
    pno = p["no"]
    lines = {}
    for w in p["page"].get_text("words"):
        if TOP - 2 < w[1] < BOTTOM:
            lines.setdefault((w[5], w[6]), []).append(w)
    for ws in lines.values():
        ws.sort(key=lambda w: w[0])
        height = ws[0][3] - ws[0][1]
        gaps = [b[0] - a[2] for a, b in zip(ws, ws[1:])]
        if len(gaps) >= 3 and height > 0 and ws[-1][2] > RIGHT - 3:
            # A normal space in Times New Roman is 0.25 em; Word stretches a justified line when words do not fit.
            ratio = statistics.mean(gaps) / (0.25 * height)
            gap_ratios.append((ratio, pno, " ".join(w[4] for w in ws)))
            if ratio > 1.6:
                warn(pno, f"dòng giãn chữ ({ratio:.2f}× khoảng trắng thường): {' '.join(w[4] for w in ws)[:70]!r}")
    body = [r for r in p["body"] if 12.5 < r["size"] < 13.5 and not r["bold"]]
    for r in body:
        cont = abs(r["x0"] - LEFT) < 1.5 or abs(r["x0"] - BULLET_TEXT) < 1.5
        words = r["text"].split()
        if cont and len(words) <= 2 and r["x1"] - r["x0"] < 60 and not r["text"][:1].isdigit():
            warn(pno, f"dòng cuối đoạn chỉ có “{r['text']}”")
        if r["text"].rfind("[") > r["text"].rfind("]"):
            warn(pno, f"trích dẫn bị ngắt dòng giữa ngoặc: “…{r['text'][-25:]}”")
    for a, b in zip(body, body[1:]):
        same_par = 18 < b["y0"] - a["y0"] < 21 and (abs(b["x0"] - LEFT) < 1.5 or abs(b["x0"] - BULLET_TEXT) < 1.5)
        if not same_par:
            continue
        last, first = a["text"].split()[-1], b["text"].split()[0]
        if re.fullmatch(r"\d(?:[\d.,]*\d)?", last) and first.strip(",.;:()").lower() in UNITS:
            warn(pno, f"số tách khỏi đơn vị: “…{last} / {first}…”: dấu cách không ngắt (\\u00a0) giữa số và đơn vị")
        elif re.match(r"\[\d", first):
            warn(pno, f"trích dẫn rơi xuống đầu dòng: “…{last} / {first}…”: dấu cách không ngắt trước [")
        elif last.lower() in LEAD_WORDS and first[:1].isdigit():
            warn(pno, f"chữ tách khỏi số: “…{last} / {first}…”: dấu cách không ngắt sau “{last}”")
        elif last.rstrip("\u200d").endswith("–") and first[:1].isdigit():
            warn(pno, f"khoảng số bị ngắt sau dấu gạch: “…{last} / {first}…”: dựng lại bằng dung_tieu_luan.py "
                      "(tự giữ liền) hoặc viết lại")
    if p["body"] and p["body"][-1]["bold"] and p["body"][-1]["size"] >= 12.9 and pno < len(pages):
        nxt = pages[pno]["body"]
        if not (nxt and nxt[0]["size"] >= 15.5):
            warn(pno, f"tiêu đề nằm ở cuối trang: {p['body'][-1]['text'][:50]!r}")
if gap_ratios:
    gap_ratios.sort()
    print(f"{len(gap_ratios)} dòng căn đều; khoảng trắng trung vị {statistics.median(r for r, *_ in gap_ratios):.2f}×; "
          "giãn nhất:")
    for ratio, pno, text in gap_ratios[:-4:-1]:
        print(f"  tr.PDF {pno:>2} {ratio:.2f}×  {text[:80]}")

# ------------------------------------------------------------------ room left at the end of each part
print("== Chỗ trống cuối mỗi phần (mỗi phần bắt đầu trang mới: tràn một dòng là thêm một trang)")
for i, p in enumerate(pages):
    if p["kind"] == "cover":
        continue
    nxt = pages[i + 1] if i + 1 < len(pages) else None
    ends_part = nxt is None or (nxt["body"] and nxt["body"][0]["size"] >= 15.5)
    if not ends_part or not p["body"]:
        continue
    free = (BOTTOM - max(r["y1"] for r in p["body"])) / LINE
    title = next((r["text"] for q in reversed(pages[:i + 1]) for r in q["body"][:1] if r["size"] >= 15.5), "")
    print(f"  tr.PDF {p['no']:>2} (số {p['number']:>4}): còn {free:4.1f} dòng   {title[:50]}")
    if free < 1:
        warn(p["no"], f"phần “{title[:40]}” khít trang (còn {free:.1f} dòng): thêm một dòng là thêm một trang")

# ------------------------------------------------------------------ printing
print("== In ấn")
for p in pages:
    page = p["page"]
    images = page.get_images(full=True)
    masks = {img[1] for img in images if img[1]}       # a picture's transparency mask is listed as a picture too
    seen = set()                                       # the full-resolution swap leaves a second, undrawn entry
    for xref, w, h in sorted({(img[0], img[2], img[3]) for img in images if img[0] not in masks}):
        for rect in page.get_image_rects(xref):
            spot = tuple(round(v) for v in rect)
            if spot in seen:
                continue
            seen.add(spot)
            dpi = round(min(w / (rect.width / 72), h / (rect.height / 72)))
            print(f"  ảnh tr.PDF {p['no']}: {w}×{h} px in ở {rect.width / MM:.0f}×{rect.height / MM:.0f} mm → {dpi} dpi")
            if dpi < 200:
                err(p["no"], f"ảnh chỉ {dpi} dpi khi in (tối thiểu 200, nên 300)")
            elif dpi < 300:
                warn(p["no"], f"ảnh {dpi} dpi khi in (nên từ 300)")
colours = {}
for p in pages:
    for r in p["rows"]:
        for s in r["spans"]:
            c = f"#{s['color']:06X}"
            colours[c] = colours.get(c, 0) + len(s["text"].strip())
print("màu chữ (số ký tự):", colours)
for c, n in colours.items():
    if c != "#000000":
        warn(0, f"{n} ký tự màu {c} (chữ xám in ra mờ; màu 7F7F7F là dòng hướng dẫn chưa xóa)")
near = min((min(w[0], p["page"].rect.width - w[2], w[1], p["page"].rect.height - w[3]) / MM
            for p in pages for w in p["page"].get_text("words")), default=99)
print(f"chữ gần mép giấy nhất: {near:.1f} mm")
if near < 5:
    err(0, f"có chữ cách mép giấy {near:.1f} mm, máy in không in tới (cần ≥ 5 mm)")

# ------------------------------------------------------------------ cover
print("== Bìa")
cover = pages[0]
frame = [dr["rect"] for dr in cover["page"].get_drawings()]
if frame:
    x0, y0 = min(r.x0 for r in frame), min(r.y0 for r in frame)
    x1, y1 = max(r.x1 for r in frame), max(r.y1 for r in frame)
    sides = [x0, W - x1, y0, H - y1]
    print("khung bìa cách mép giấy trái/phải/trên/dưới (mm):", [round(v / MM, 1) for v in sides])
    if max(sides) - min(sides) > 1:
        warn(1, "khung bìa không cách đều bốn mép giấy")
    rows = cover["rows"]
    if rows:
        print(f"chữ trong khung: cách khung trên {(rows[0]['y0'] - y0) / CM:.2f} cm, "
              f"dòng cuối cách khung dưới {(y1 - rows[-1]['y1']) / CM:.2f} cm")
        centre = (x0 + x1) / 2
        centred = [r for r in rows if r["size"] >= 13.9]     # cover titles and labels are centred
        worst = max(centred, key=lambda r: abs((r["x0"] + r["x1"]) / 2 - centre), default=None)
        if worst and abs((worst["x0"] + worst["x1"]) / 2 - centre) > 3:
            warn(1, f"dòng “{worst['text'][:40]}” lệch {(worst['x0'] + worst['x1']) / 2 - centre:+.1f} pt so với tâm khung")
        # The label/value block (“Giảng viên: …”) is centred as a whole: its widest extent sits on the frame's centre.
        info = [r for r in rows if abs(r["size"] - 13) < 0.3 and ":" in r["text"]]
        if info:
            shift = (min(r["x0"] for r in info) + max(r["x1"] for r in info)) / 2 - centre
            print(f"khối thông tin lệch {shift:+.1f} pt so với tâm khung")
            if abs(shift) > 3:
                warn(1, f"khối thông tin trên bìa lệch {shift / MM:+.1f} mm so với tâm khung")
        # The place and date line sits at the foot; a very large blank above it reads as an unfinished cover.
        foot_row = rows[-1]
        above = [r for r in rows if r["y1"] < foot_row["y0"] - 1]
        if above:
            gap = (foot_row["y0"] - max(r["y1"] for r in above)) / CM
            print(f"khoảng trống phía trên dòng địa điểm: {gap:.1f} cm")
            if gap > 5:
                warn(1, f"bìa trống {gap:.1f} cm phía trên dòng địa điểm, ngày")
else:
    warn(1, "bìa không có khung")

for n in notes:
    print("  GHI CHÚ:", n)
for w in warnings:
    print("  CẢNH BÁO:", w)
for e in errors:
    print("  LỖI:", e)
print(f"Kết quả: {len(errors)} lỗi, {len(warnings)} cảnh báo")
sys.exit(1 if errors else 0)
