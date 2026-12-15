"""Automated QA of the .docx: every rule the layout promises, checked on the saved file.

Usage: python soat_docx.py <file.docx> [--final] [--dau-moi]
  --final    guidance lines ([Hướng dẫn] …) and “…” gaps left to fill are errors (use on the version to submit)
  --dau-moi  accept the new tone-mark placement (hoá, khoẻ); by default the traditional one (hóa, khỏe) is required

Exit code 1 when any error is found. Warnings are printed but do not fail the run.
A file someone else sent (downloaded) is checked with python -I.
"""
import re
import site
import sys
import unicodedata
import zipfile

sys.path.append(site.getusersitepackages())      # python -I leaves out the user's packages (python-docx)
from docx import Document  # noqa: E402
from docx.oxml.ns import qn  # noqa: E402
from docx.shared import Emu  # noqa: E402
from lxml import etree  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
args = [a for a in sys.argv[1:] if not a.startswith("--")]
if len(args) != 1:
    raise SystemExit(__doc__)
path = args[0]
final = "--final" in sys.argv
new_tones_ok = "--dau-moi" in sys.argv
doc = Document(path)
errors, warnings = [], []


def err(msg):
    errors.append(msg)


def warn(msg):
    warnings.append(msg)


# Word rewrites custom style ids on save (e.g. "Tiêu đề phần" -> "Tiuphn"), so rules use style names.
ALLOWED_STYLES = {
    "Normal", "heading 1", "heading 2", "heading 3", "heading 4", "heading 5", "Tiêu đề phần", "Tiêu đề trang",
    "Mục mở đầu", "Gạch đầu dòng 1", "Gạch đầu dòng 2", "Liệt kê số", "Liệt kê chữ", "Danh sách tự kiểm", "Hình",
    "caption", "Chú thích bảng", "Nguồn", "Nội dung bảng", "Tiêu đề cột bảng", "Nhóm tài liệu", "Tài liệu tham khảo",
    "Hướng dẫn", "toc 1", "toc 2", "toc 3", "table of figures", "header", "footer", "Bìa – cơ quan",
    "Bìa – đường kẻ", "Bìa – logo", "Bìa – loại bài", "Bìa – học phần", "Bìa – nhãn", "Bìa – tên đề tài",
    "Bìa – phụ đề", "Bìa – thông tin", "Bìa – địa điểm",
}
EMPTY_OK = {"Bìa – đường kẻ", "Bìa – logo", "Hình", "Nội dung bảng", "Tiêu đề cột bảng", "Bìa – thông tin"}
HEADINGS = {"heading 1", "heading 2", "heading 3", "heading 4", "heading 5", "Tiêu đề phần", "Mục mở đầu"}
NAMES = {s.get(qn("w:styleId")): s.find(qn("w:name")).get(qn("w:val"))
         for s in doc.styles.element.findall(qn("w:style"))}


def style_of(el):
    """Style name of a w:p element (or a python-docx Paragraph)."""
    p = getattr(el, "_p", el)
    ps = p.find(qn("w:pPr") + "/" + qn("w:pStyle"))
    return NAMES.get(ps.get(qn("w:val")), ps.get(qn("w:val"))) if ps is not None else "Normal"


def all_paragraphs():
    for p in doc.paragraphs:
        yield "thân", p
    for t in doc.tables:
        for row in t.rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    yield "bảng", p


# ------------------------------------------------------------------ page setup
for i, s in enumerate(doc.sections, start=1):
    got = [round(Emu(v).cm, 2) for v in (s.page_width, s.page_height, s.top_margin, s.bottom_margin,
                                         s.left_margin, s.right_margin)]
    # The cover (section 1) has equal side margins inside its frame; every other section uses the PTIT margins.
    want = [21.0, 29.7, 2.5, 2.5, 2.5, 2.5] if i == 1 else [21.0, 29.7, 2.5, 2.5, 3.0, 2.0]
    if got != want:
        err(f"Section {i}: khổ giấy/lề {got}, cần {want} (cm)")

# ------------------------------------------------------------------ styles and direct formatting
seen = set()
for where, p in all_paragraphs():
    sid = style_of(p)
    seen.add(sid)
    text = p.text
    short = text[:60].replace("\u200d", "")
    if sid not in ALLOWED_STYLES:
        err(f"Style lạ “{sid}” ({where}): {short!r}")
    if not text.strip() and sid not in EMPTY_OK and p._p.pPr is not None and p._p.pPr.find(qn("w:sectPr")) is None:
        if not p._p.findall(".//" + qn("w:drawing")):
            err(f"Đoạn trống dùng để căn chỉnh ({sid}, {where})")
    for r in p.runs:
        rPr = r._r.rPr
        if rPr is None:
            continue
        for tag in ("w:rFonts", "w:sz", "w:szCs", "w:color", "w:highlight", "w:spacing", "w:position"):
            if rPr.find(qn(tag)) is not None:
                err(f"Định dạng tay ({tag[2:]}) trong {sid}: {r.text[:40]!r}")
    if sid in HEADINGS and re.search(r"[.:]\s*$", text):
        err(f"Tiêu đề kết thúc bằng dấu chấm hoặc hai chấm: {short!r}")
    if text != text.strip() and text.strip():
        err(f"Khoảng trắng ở đầu/cuối đoạn ({sid}): {short!r}")
    if sid == "Hướng dẫn":
        (err if final else warn)(f"Còn dòng hướng dẫn: {short!r}")

# ------------------------------------------------------------------ text hygiene
# House style: tone mark placed the traditional way in open syllables (hóa, xóa, khỏe, thủy). Closed syllables
# (hoàn, khoảng, hoạt) are identical in both conventions. "uý" after q belongs to "qu" (quý, quỹ): the q is checked
# right before the vowel pair.
NEW = re.compile(r"\b\w*?(?<![qQ])(?:o[àáảãạèéẻẽẹ]|u[ỳýỷỹỵ])\b", re.IGNORECASE)
URL = re.compile(r"<[^>]*>|https?://\S+")
QUOTE = re.compile(r"“[^”]*”")
RANGE_HYPHEN = re.compile(r"\d\s?-\s?\d")
new_hits = set()
for where, p in all_paragraphs():
    t = p.text
    if not t:
        continue
    short = t[:70].replace("\u200d", "")      # the builder's invisible range joiner, left out of messages
    plain = URL.sub("<url>", t)              # web addresses keep their own punctuation (dates, ids with hyphens)
    if unicodedata.normalize("NFC", t) != t:
        err(f"Chữ không ở dạng Unicode dựng sẵn (NFC): {short!r}")
    if "  " in t:
        err(f"Hai dấu cách liền nhau: {short!r}")
    if re.search(r"\s[,.;:!?)\]]", plain):
        err(f"Dấu cách trước dấu câu: {short!r}")
    if re.search(r"[,;](?=[^\s\d\"”’)\]])", plain):
        err(f"Thiếu dấu cách sau dấu phẩy/chấm phẩy: {short!r}")
    if re.search(r"[\"']", plain):
        err(f"Dấu ngoặc kép/nháy thẳng (cần “ ” hoặc ‘ ’): {short!r}")
    if "..." in plain:
        err(f"Ba dấu chấm (cần dấu …): {short!r}")
    if RANGE_HYPHEN.search(QUOTE.sub("", plain)):
        err(f"Gạch nối giữa hai số (khoảng số dùng –): {short!r}")
    elif RANGE_HYPHEN.search(plain):
        warn(f"Gạch nối giữa hai số trong câu trích nguyên văn (giữ như nguồn, hoặc đổi thành –): {short!r}")
    # A gap left to fill is “…” standing alone (a whole cell, or after a space); an ellipsis closing a word, as in
    # “i, ii…” or a quotation cut short, is ordinary text.
    if final and style_of(p) != "Hướng dẫn" and re.search(r"(^|\s)…", t):
        err(f"Còn chỗ trống “…”: {short!r}")
    new_hits |= set(m.group(0).lower() for m in NEW.finditer(t))
if new_hits and not new_tones_ok:
    err(f"Bỏ dấu kiểu mới, cần đổi về kiểu cũ (ví dụ hoà → hòa), hoặc chạy với --dau-moi: {sorted(new_hits)}")

# ------------------------------------------------------------------ captions, figures, tables
# Content tables (after the first chapter heading) need a “Bảng x.y.” caption right above them; the cover and the
# abbreviation list are not content tables.
body = list(doc.element.body)
in_chapters = False
for i, el in enumerate(body):
    if el.tag == qn("w:p") and style_of(el) == "heading 1":
        in_chapters = True
    if el.tag == qn("w:tbl") and in_chapters:
        prev = body[i - 1] if i else None
        if prev is None or prev.tag != qn("w:p") or style_of(prev) != "Chú thích bảng":
            err("Bảng trong chương không có dòng chú thích “Bảng x.y.” ngay phía trên")
xml = etree.tostring(doc.element, encoding="unicode")
for kind in ("Hình", "Bảng"):
    print(f"{kind}: {xml.count(f'SEQ {kind}')} chú thích có đánh số tự động")
for p in doc.paragraphs:
    if style_of(p) == "Hình":
        nxt = p._p.getnext()
        if nxt is None or nxt.tag != qn("w:p") or style_of(nxt) != "caption":
            err("Hình không có dòng chú thích ngay bên dưới")

# ------------------------------------------------------------------ fields, headers, metadata
has_toc_page = any(style_of(p) == "Tiêu đề trang" and p.text.strip().lower() == "mục lục" for p in doc.paragraphs)
if has_toc_page and "TOC \\o" not in xml:
    err("Có trang Mục lục nhưng thiếu trường mục lục tự động")
for i, s in enumerate(doc.sections, start=1):
    fx = etree.tostring(s.footer._element, encoding="unicode") if not s.footer.is_linked_to_previous else ""
    if i > 1 and fx and "PAGE" not in fx:
        err(f"Section {i}: chân trang không có số trang")
with zipfile.ZipFile(path) as z:
    core = z.read("docProps/core.xml").decode("utf-8")
    app = z.read("docProps/app.xml").decode("utf-8")
    parts = "".join(z.read(n).decode("utf-8") for n in z.namelist() if n.startswith("word/") and n.endswith(".xml"))
dirty = parts.count('w:dirty="true"')
if dirty:
    warn(f"{dirty} trường chưa được Word cập nhật (file dựng xong phải qua word_com.finalize)")
for bad in ("python-docx", "python-pptx", "Dell", "ADMIN"):
    if bad.lower() in core.lower():
        err(f"Metadata còn dấu vết “{bad}”")
author = re.search(r"<dc:creator>(.*?)</dc:creator>", core)
last = re.search(r"<cp:lastModifiedBy>(.*?)</cp:lastModifiedBy>", core)
appname = re.search(r"<Application>(.*?)</Application>", app)
print("metadata:", author.group(1) if author else None, "|", last.group(1) if last else None, "|",
      appname.group(1) if appname else None)
if not author or not author.group(1).strip():
    err("Metadata thiếu tác giả")
elif not last or last.group(1) != author.group(1):
    err(f"Metadata: người sửa cuối “{last.group(1) if last else ''}” khác tác giả “{author.group(1)}”")

print(f"styles dùng: {sorted(seen)}")
for w in warnings:
    print("  CẢNH BÁO:", w)
for e in errors:
    print("  LỖI:", e)
print(f"Kết quả: {len(errors)} lỗi, {len(warnings)} cảnh báo")
sys.exit(1 if errors else 0)
