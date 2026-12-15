# -*- coding: utf-8 -*-
"""Soát văn phong bài tiếng Anh. Chạy: python tools/soat_van_phong.py <bai.pdf|.docx|.txt>

Báo: gạch ngang dài và chấm tròn; cụm sáo rỗng hay gặp ở văn máy (nên viết lại); từ nối dùng quá nhiều; "we/our" lẫn
với "I"; số thập phân viết dấu phẩy; câu quá dài; viết tắt kiểu nói (don't, can't). Đây là gợi ý để đọc lại, không
phải luật tuyệt đối: một cụm trong danh sách vẫn có thể đúng chỗ, nhưng phải là lựa chọn có ý thức.
Cần: pip install pymupdf (và python-docx nếu bài là .docx)
"""
import re
import sys
from collections import Counter
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")   # tiếng Việt in được cả khi chuyển hướng ra file
except AttributeError:
    pass

if len(sys.argv) < 2:
    sys.exit(__doc__)
path = Path(sys.argv[1])


def pages_of(p):
    if p.suffix.lower() == ".pdf":
        import fitz
        return [pg.get_text() for pg in fitz.open(p)]
    if p.suffix.lower() == ".docx":
        import docx
        d = docx.Document(p)
        return ["\n".join(par.text for par in d.paragraphs)]
    return [p.read_text(encoding="utf-8")]


pages = pages_of(path)
# cụm nên viết lại (hầu như luôn là chữ thừa hoặc chữ máy)
HEAVY = [
    r"in today'?s", r"fast-paced", r"digital (?:age|era|landscape)", r"ever-evolving", r"plays? an? (?:crucial|vital|pivotal|key|important) role",
    r"\bdelv(?:e|es|ing)\b", r"\bseamless(?:ly)?\b", r"\bleverag(?:e|es|ing)\b", r"\bcutting-edge\b", r"state-of-the-art",
    r"\bpivotal\b", r"a testament to", r"\bharness(?:es|ing)?\b", r"\bunlock(?:s|ing)?\b", r"\btapestry\b", r"\brealm\b",
    r"navigat(?:e|ing) the complexit", r"it is worth noting", r"it is important to note", r"it should be noted",
    r"\bgame[- ]changer\b", r"\brevolutioni[sz]e", r"\bembark", r"\bparamount\b", r"\bmeticulous(?:ly)?\b",
    r"\bholistic\b", r"\bsynerg", r"in conclusion", r"to sum up", r"this chapter aims to", r"the purpose of this chapter is",
]
# từ dùng được nhưng dễ lạm dụng: báo khi xuất hiện nhiều
LIGHT = ["furthermore", "moreover", "additionally", "overall", "robust", "comprehensive", "utilize", "facilitate",
         "ensure", "various", "significant", "effectively", "efficiently", "crucial", "essential"]

problems = 0


def report(label, items, limit=15):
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


dash = [f"trang {i + 1}" for i, t in enumerate(pages) if re.search("[–—•]", t)]
report("trang có gạch ngang dài, gạch vừa hoặc chấm tròn", dash)

heavy = []
for i, t in enumerate(pages):
    flat = re.sub(r"\s+", " ", t)
    for pat in HEAVY:
        for m in re.finditer(pat, flat, re.I):
            heavy.append(f"trang {i + 1}: ...{flat[max(0, m.start() - 50):m.end() + 40]}...")
report("cụm sáo rỗng nên viết lại", heavy)

text = re.sub(r"\s+", " ", " ".join(pages))
words_total = len(text.split())
cnt = Counter(w.lower() for w in re.findall(r"[A-Za-z]+", text))
light = [f"{w}: {cnt[w]} lần" for w in LIGHT if cnt[w] >= max(4, words_total // 4000)]
report("từ dễ lạm dụng, dùng nhiều (đọc lại từng chỗ)", light)

i_count = len(re.findall(r"\bI\b", text))
we_count = cnt["we"] + cnt["our"] + cnt["us"]
print(f"   ngôi: I {i_count} lần; we/our/us {we_count} lần")
if i_count and we_count > i_count / 5:
    problems += 1
    print("!! dùng lẫn I và we: bài cá nhân dùng I (trừ khi nói về nhóm hay lớp)")

dec = sorted({m.group(0) for m in re.finditer(r"(?<![\d,])\d+,\d{1,2}(?![\d,])", text)})
report("có thể là số thập phân dấu phẩy (tiếng Anh dùng dấu chấm)", dec)

contractions = sorted({m.group(0) for m in re.finditer(r"\b\w+n't\b|\b(?:it|that|there|I)'(?:s|m|ll|d|ve)\b", text, re.I)} - {"Won't", "won't"})  # Won't have: MoSCoW
report("viết tắt kiểu nói trong bài học thuật", contractions)

def paragraphs():
    """Đoạn văn (bỏ bảng, chú thích, code): với PDF lấy các khối chữ rộng gần bằng khổ chữ."""
    if path.suffix.lower() == ".pdf":
        import fitz
        for i, page in enumerate(fitz.open(path)):
            blocks = [b for b in page.get_text("blocks") if b[4].strip()]
            if not blocks:
                continue
            left = min(b[0] for b in blocks)
            right = max(b[2] for b in blocks)
            for b in blocks:
                if (b[2] - b[0]) >= 0.85 * (right - left) and b[4].count("\n") >= 2:
                    yield i + 1, re.sub(r"\s+", " ", b[4])
    else:
        for t in pages:
            for para in t.split("\n"):
                yield 1, para


long_sent = []
for pno, para in paragraphs():
    for s in re.split(r"(?<=[.!?])\s+", para):
        toks = s.split()
        n = len(toks)
        caps = sum(1 for t in toks if t[:1].isupper() or any(c.isdigit() for c in t))
        if n > 55 and caps / n < 0.25 and s.rstrip().endswith((".", "?", "!")):   # bỏ hàng bảng (nhiều mã, tên)
            long_sent.append(f"trang {pno} ({n} từ): {s[:120]}...")
report("câu rất dài (trên 55 từ), có thể tách", long_sent, limit=10)

print()
print("KẾT QUẢ:", "không thấy gì cần sửa" if problems == 0 else f"{problems} nhóm cần đọc lại")
