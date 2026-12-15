# -*- coding: utf-8 -*-
"""Hai bản dựng của cùng bài khác nhau ở trang nào? Chạy: python tools/so_sanh_pdf.py <cu.pdf> <moi.pdf>

So chữ từng trang (bỏ khoảng trắng). In các trang mới có chữ khác trang cùng số của bản cũ, và đoạn đầu chỗ khác.
Sau mỗi lần sửa: xem tận mắt đúng các trang này (tools/xem_trang.py moi.pdf <các trang>).
Cần: pip install pymupdf
"""
import difflib
import re
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")   # tiếng Việt in được cả khi chuyển hướng ra file
except AttributeError:
    pass

try:
    import fitz
except ImportError:
    sys.exit("Thiếu PyMuPDF: pip install pymupdf")

if len(sys.argv) < 3:
    sys.exit(__doc__)
old, new = fitz.open(sys.argv[1]), fitz.open(sys.argv[2])
norm = lambda t: re.sub(r"\s+", " ", t).strip()
a = [norm(p.get_text()) for p in old]
b = [norm(p.get_text()) for p in new]
print(f"bản cũ {len(a)} trang, bản mới {len(b)} trang")
changed = []
for i in range(max(len(a), len(b))):
    x = a[i] if i < len(a) else ""
    y = b[i] if i < len(b) else ""
    if x != y:
        changed.append(i + 1)
        sm = difflib.SequenceMatcher(None, x, y, autojunk=False)
        op = next((o for o in sm.get_opcodes() if o[0] != "equal"), None)
        hint = y[op[3]:op[3] + 80] if op else ""
        print(f"trang {i + 1}: khác từ: ...{hint}")
print("trang khác:", ",".join(map(str, changed)) or "không có")
