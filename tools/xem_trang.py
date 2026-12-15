# -*- coding: utf-8 -*-
"""Vẽ trang PDF ra ảnh PNG để xem bằng mắt (Claude mở được ảnh). Chạy:
    python tools/xem_trang.py <bai.pdf>                 tờ tổng quan mọi trang + mỗi trang một ảnh
    python tools/xem_trang.py <bai.pdf> 12,40-42 [dpi]  chỉ các trang đó (dpi mặc định 110; xem chữ nhỏ dùng 200)
Ảnh ghi vào thư mục <tên pdf>_trang/ cạnh file PDF.
Cần: pip install pymupdf pillow
"""
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")   # tiếng Việt in được cả khi chuyển hướng ra file
except AttributeError:
    pass

try:
    import fitz
    from PIL import Image
except ImportError:
    sys.exit("Thiếu thư viện: pip install pymupdf pillow")

if len(sys.argv) < 2:
    sys.exit(__doc__)
pdf = Path(sys.argv[1])
doc = fitz.open(pdf)
out = pdf.with_name(pdf.stem + "_trang")
out.mkdir(exist_ok=True)
dpi = int(sys.argv[3]) if len(sys.argv) > 3 else 110


def parse(spec):
    pages = []
    for part in spec.split(","):
        if "-" in part:
            a, b = part.split("-")
            pages += range(int(a), int(b) + 1)
        elif part:
            pages.append(int(part))
    return [p for p in pages if 1 <= p <= len(doc)]


wanted = parse(sys.argv[2]) if len(sys.argv) > 2 else list(range(1, len(doc) + 1))
thumbs = []
for n in wanted:
    pix = doc[n - 1].get_pixmap(dpi=dpi)
    im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    im.save(out / f"trang_{n:03d}.png")
    small = im.copy()
    small.thumbnail((360, 360))
    thumbs.append(small)
if len(sys.argv) <= 2:
    cols = 6
    w = max(t.width for t in thumbs)
    h = max(t.height for t in thumbs)
    rows = (len(thumbs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (w + 8), rows * (h + 8)), (90, 90, 90))
    for i, t in enumerate(thumbs):
        sheet.paste(t, ((i % cols) * (w + 8), (i // cols) * (h + 8)))
    sheet.save(out / "tong_quan.png")
    print("tờ tổng quan:", out / "tong_quan.png")
print(f"{len(wanted)} trang ghi vào {out}")
