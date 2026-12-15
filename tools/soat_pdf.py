# -*- coding: utf-8 -*-
"""Soát một bản PDF tiểu luận (tiếng Anh). Chạy: python tools/soat_pdf.py <bai.pdf>

In ra từng nhóm kiểm tra; dòng bắt đầu bằng "!!" là lỗi cần sửa, "ok" là đạt. Không sửa gì trong file.
Cần: pip install pymupdf
Kiểm: header PDF; số trang; metadata; chữ tiếng Việt sót; gạch ngang dài, chấm tròn; lỗi trường Word; đường dẫn máy;
TODO; số trang trong mục lục so với trang thật; trích dẫn [n] so với danh mục; đề mục hoặc chú thích bảng rơi cuối
trang; chú thích hình không có hình; từ lặp; hình và bảng được nhắc mà không có, có mà không được nhắc.
"""
import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")   # tiếng Việt in được cả khi chuyển hướng ra file
except AttributeError:
    pass

try:
    import fitz  # PyMuPDF
except ImportError:
    sys.exit("Thiếu PyMuPDF: pip install pymupdf")

if len(sys.argv) < 2:
    sys.exit(__doc__)
pdf = Path(sys.argv[1])
raw = pdf.read_bytes()
doc = fitz.open(pdf)
pages = [p.get_text() for p in doc]
full = "\n".join(pages)
flat = re.sub(r"\s+", " ", full)
problems = 0


def report(label, items, limit=12):
    global problems
    items = list(items)
    if items:
        problems += 1
        print(f"!! {label}: {len(items)}")
        for it in items[:limit]:
            print("     ", it)
        if len(items) > limit:
            print(f"      ... và {len(items) - limit} chỗ nữa")
    else:
        print(f"ok {label}")


def hits(pattern, flags=0):
    return sorted({m.group(0) for m in re.finditer(pattern, flat, flags)})


print(f"file: {pdf.name}, {len(raw) / 1e6:.1f} MB, {doc.page_count} trang")
report("file không bắt đầu bằng %PDF- (hỏng hoặc bị ghi đè)", [] if raw[:5] == b"%PDF-" else [raw[:20]])
meta = {k: v for k, v in doc.metadata.items() if v and k in ("title", "author", "subject")}
print("   metadata:", meta or "(trống: nên có title, author)")
print("   bìa:", " | ".join(l.strip() for l in pages[0].splitlines() if l.strip())[:300])

VI = r"\S*[ăâđêôơưàáảãạằắẳẵặầấẩẫậèéẻẽẹềếểễệìíỉĩịòóỏõọồốổỗộờớởỡợùúủũụừứửữựỳýỷỹỵĂÂĐÊÔƠƯ]\S*"
report("chữ tiếng Việt sót trong bài tiếng Anh (trừ bìa)",
       sorted({f"trang {i + 1}: {m.group(0)}" for i, t in enumerate(pages[1:], 1) for m in re.finditer(VI, t)}))
dash_pages = [i + 1 for i, t in enumerate(pages) if re.search("[–—•]", t)]
report("trang có gạch ngang dài (U+2014), gạch vừa (U+2013) hoặc chấm tròn (U+2022)", dash_pages)
report("lỗi trường Word", hits(r"Error! [^.]*\.|Reference source not found|Bookmark not defined"))
report("đường dẫn của máy lộ trong bài", hits(r"[A-Z]:\\[^\s]{3,60}|/Users/[^\s]{3,60}|/home/[^\s]{3,60}"))
report("TODO, XXX, lorem, ???", hits(r"\bTODO\b|\bXXX\b|lorem ipsum|\?\?\?", re.I))

imgs = sum(len(p.get_images()) for p in doc)
figs = set(re.findall(r"Figure (\d+\.\d+)\. ", flat))
tabs = set(re.findall(r"Table (\d+(?:\.\d+)?)\. ", flat))
print(f"   ảnh trong PDF: {imgs}; chú thích hình: {len(figs)}; chú thích bảng: {len(tabs)}")
fonts = sorted({f[3] for p in doc for f in p.get_fonts()})
print("   font:", ", ".join(fonts[:12]))

# mục lục: số trang ghi trong mục lục so với trang thật của bookmark
toc = doc.get_toc()
if not toc:
    print("!! PDF không có bookmark (xuất từ Word với tuỳ chọn tạo bookmark theo đề mục)")
    problems += 1
else:
    toc_pages = [i for i, t in enumerate(pages[:12]) if re.search(r"CONTENTS|Table of Contents", t, re.I)]
    toc_text = " ".join(pages[i] for i in range(toc_pages[0], min(toc_pages[0] + 6, len(pages)))) if toc_pages else ""
    toc_text = re.sub(r"\s+", " ", toc_text)
    wrong = []
    for level, title, page in toc:
        m = re.search(re.escape(title) + r"[ .…]*?(\d+)(?=\s|$)", toc_text)
        if m and int(m.group(1)) != page:
            wrong.append(f"{title[:60]}: mục lục ghi {m.group(1)}, thật là {page}")
    report("số trang trong mục lục khác trang thật", wrong)

# trích dẫn [n] so với danh mục tài liệu tham khảo
ref_pages = [i for i, t in enumerate(pages) if re.search(r"^\s*(REFERENCES|References)\s*$", t, re.M)]
if ref_pages:
    start = ref_pages[-1]
    refs_text = "\n".join(pages[start:])
    listed = {int(x) for x in re.findall(r"^\s*\[(\d+)\]", refs_text, re.M)}
    body = re.sub(r"\s+", " ", "\n".join(pages[:start]))
    cited = set()
    for m in re.finditer(r"\[(\d+(?:\s*[,–-]\s*\d+)*)\]", body):
        for part in re.split(r"\s*,\s*", m.group(1)):
            if re.search(r"[–-]", part):
                a, b = [int(x) for x in re.split(r"\s*[–-]\s*", part)]
                cited.update(range(a, b + 1))
            else:
                cited.add(int(part))
    print(f"   tài liệu tham khảo: {len(listed)} mục, {len(cited)} số được trích")
    report("trích mà không có trong danh mục", sorted(cited - listed))
    report("có trong danh mục mà không được trích", sorted(listed - cited))
else:
    print("!! không thấy trang REFERENCES")
    problems += 1

# đề mục hoặc chú thích bảng rơi ở hai dòng cuối trang
head_re = re.compile(r"^(\d+\.\d+(?:\.\d+)?\.)\s+\S")
bottom = []
for i, page in enumerate(doc):
    lines = []
    for b in page.get_text("dict")["blocks"]:
        if b.get("type") != 0:
            continue
        for l in b["lines"]:
            txt = "".join(s["text"] for s in l["spans"]).strip()
            if txt:
                lines.append((l["bbox"][1], txt, any("Bold" in s["font"] for s in l["spans"])))
    lines.sort()
    body_lines = [l for l in lines if l[0] < page.rect.height - 60]
    for y, txt, bold in body_lines[-2:]:
        if (bold and head_re.match(txt)) or re.match(r"^Table \d+\.\d+\.", txt):
            bottom.append(f"trang {i + 1}: {txt[:70]}")
report("đề mục hoặc chú thích bảng rơi cuối trang", bottom)

nopic = []
for i, page in enumerate(doc):
    caps = re.findall(r"^Figure (\d+\.\d+)\. ", pages[i], re.M)
    if caps and not page.get_images():
        nopic.append(f"trang {i + 1}: chú thích {caps} nhưng trang không có ảnh")
report("chú thích hình nằm khác trang với hình", nopic)

doubled = []
for m in re.finditer(r"\b([A-Za-z]{2,})\s+\1\b", flat):
    w = m.group(1)
    if w.lower() not in ("that", "had", "is") and not w[0].isupper():
        doubled.append(flat[max(0, m.start() - 40):m.end() + 30])
report("từ lặp liền nhau", doubled)

def mentioned(kind):
    """Every number a sentence points at, ranges included: 'Figures 1.4 to 1.8', 'Tables 2.1, 2.2 and 2.5'."""
    out = []
    for m in re.finditer(kind + r"s? ((?:\d+(?:\.\d+)?)(?:(?:, | and | to | or |, and )\d+(?:\.\d+)?)*)(?![\d.]\d)", flat):
        nums = re.findall(r"\d+(?:\.\d+)?", m.group(1))
        out += nums
        for a, b in zip(nums, nums[1:]):
            if "." in a and "." in b and re.search(re.escape(a) + r" to " + re.escape(b), m.group(1)):
                ca, na = a.split(".")
                cb, nb = b.split(".")
                if ca == cb:
                    out += [f"{ca}.{k}" for k in range(int(na) + 1, int(nb))]
    return out


for kind, have in (("Figure", figs), ("Table", tabs)):
    refs = mentioned(kind)
    used = set(refs)
    caption_count = {x: len(re.findall(kind + r" " + re.escape(x) + r"\. ", flat)) for x in have}
    never = sorted((x for x in have if refs.count(x) - caption_count[x] < 1),
                   key=lambda s: [int(n) for n in s.split(".")])
    report(f"{kind} được nhắc mà không tồn tại", sorted(used - have))
    report(f"{kind} không được nhắc trong chữ (chỉ có chú thích)", never)

print()
print("KẾT QUẢ:", "không thấy lỗi" if problems == 0 else f"{problems} nhóm cần xem", "| nhớ xem tận mắt các trang vừa đổi")
