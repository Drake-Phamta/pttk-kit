# -*- coding: utf-8 -*-
"""Khoảng trống cuối mỗi trang của PDF (cm), để tìm trang trống nửa dưới. Chạy: python tools/trang_trong.py <bai.pdf>

Trang cuối chương, trang ngay trước một hình lớn hay một khối trang ngang thường còn trống: xem rồi mới quyết. Trang
giữa chương trống từ nửa trang trở lên (mặc định đánh dấu khi trống trên 10 cm; đổi bằng tham số thứ hai) thường do một
chuỗi "giữ với đoạn sau" (đề mục + câu dẫn + hình hoặc bảng) không vừa chỗ còn lại.
Cần: pip install pymupdf
"""
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")   # tiếng Việt in được cả khi chuyển hướng ra file
except AttributeError:
    pass

try:
    import fitz
except ImportError:
    sys.exit("Thiếu PyMuPDF: pip install pymupdf")

if len(sys.argv) < 2:
    sys.exit(__doc__)
doc = fitz.open(sys.argv[1])
limit_cm = float(sys.argv[2]) if len(sys.argv) > 2 else 10.0
total = 0.0
flagged = []
for i, page in enumerate(doc):
    bottom, first = 0.0, ""
    for b in page.get_text("blocks"):
        if b[4].strip() and b[1] < page.rect.height - 60:      # bỏ chân trang (số trang)
            bottom = max(bottom, b[3])
            if not first and b[1] > 50:                         # bỏ dòng đầu trang
                first = b[4].strip().split("\n")[0][:60]
    for img in page.get_image_info():
        bottom = max(bottom, img["bbox"][3])
    limit = page.rect.height - (42.5 if page.rect.width > page.rect.height else 56.7)
    free = max(0.0, (limit - bottom) / 72 * 2.54)
    total += free if i < len(doc) - 1 else 0
    mark = " <==" if free > limit_cm and i < len(doc) - 1 else ""
    if mark:
        flagged.append(i + 1)
    print(f"trang {i + 1:3d}  trống {free:5.1f} cm  {first}{mark}")
print(f"{len(doc)} trang; tổng chỗ trống (trừ trang cuối) {total:.1f} cm; trang trống trên {limit_cm:g} cm: {flagged}")
