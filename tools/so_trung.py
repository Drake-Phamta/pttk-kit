# -*- coding: utf-8 -*-
"""Đo câu trùng nguyên văn giữa bài của bạn và các bài tham khảo.

    python tools/so_trung.py <bai_cua_ban.pdf|.docx|.txt> <tham_khao_1.pdf> [<tham_khao_2.pdf> ...] [--n 8]
    (tham khảo ghi được dạng mẫu, ví dụ private/bai_mau/*.pdf, trên cả Windows và Mac)

Cách đo: chuẩn hoá chữ (chữ thường, bỏ dấu câu), cắt bài tham khảo thành mọi cụm n từ liên tiếp (mặc định 8), rồi tìm
những cụm đó trong từng câu của bài bạn. In mọi câu có cụm trùng (kèm trang và bài tham khảo), và tỉ lệ từ của bài bạn
nằm trong cụm trùng. Phần REFERENCES của bài bạn được bỏ qua. Tên riêng, tên chức năng của Visual Paradigm và câu trích
có nguồn trùng là bình thường; mọi câu khác thì viết lại từ ý của bạn.
Cần: pip install pymupdf (và python-docx nếu bài là .docx)
"""
import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")   # tiếng Việt in được cả khi chuyển hướng ra file
except AttributeError:
    pass

args = [a for a in sys.argv[1:] if not a.startswith("--")]
N = 8
if "--n" in sys.argv:
    N = int(sys.argv[sys.argv.index("--n") + 1])
    args = [a for a in args if a != str(N)]
if len(args) < 2:
    sys.exit(__doc__)

# PowerShell không tự mở rộng "*.pdf" cho chương trình ngoài: script tự mở rộng
import glob  # noqa: E402
refs = []
for a in args[1:]:
    hits = sorted(glob.glob(a)) if any(ch in a for ch in "*?[") else [a]
    if not hits:
        sys.exit(f"không thấy file nào khớp {a}")
    refs.extend(hits)

# cụm chung không tính (tên chức năng VP, tên trường, cụm thầy quy định)
ALLOWED = [
    "posts and telecommunications institute of technology",
    "synchronize to entity relationship diagram",
    "information system analysis and design",
    "information systems analysis and design",
]


def pages_of(path):
    p = Path(path)
    if p.suffix.lower() == ".pdf":
        import fitz
        return [pg.get_text() for pg in fitz.open(p)]
    if p.suffix.lower() == ".docx":
        import docx
        d = docx.Document(p)
        text = "\n".join(par.text for par in d.paragraphs)
        for t in d.tables:
            for row in t.rows:
                text += "\n" + " | ".join(c.text for c in row.cells)
        return [text]
    return [p.read_text(encoding="utf-8")]


def words(text):
    text = text.lower().replace("’", "'")
    text = re.sub(r"[^a-z0-9à-ỹđ' ]+", " ", text)
    return text.split()


def drop_references(pages):
    for i in range(len(pages) - 1, -1, -1):
        if re.search(r"^\s*REFERENCES\s*$", pages[i], re.M):
            head = re.split(r"^\s*REFERENCES\s*$", pages[i], flags=re.M)[0]
            return pages[:i] + [head]
    return pages


mine = drop_references(pages_of(args[0]))
allowed = [" ".join(words(a)) for a in ALLOWED]
total_words = sum(len(words(p)) for p in mine)
print(f"bài của bạn: {args[0]} ({len(mine)} trang, {total_words} từ); cụm so: {N} từ")

for ref in refs:
    ref_words = words(" ".join(pages_of(ref)))
    shingles = {" ".join(ref_words[i:i + N]) for i in range(len(ref_words) - N + 1)}
    covered = 0
    found = []
    for pno, page in enumerate(mine, 1):
        flat = re.sub(r"\s+", " ", page)
        for sent in re.split(r"(?<=[.!?:;])\s+", flat):
            w = words(sent)
            if len(w) < N:
                continue
            mark = [False] * len(w)
            for i in range(len(w) - N + 1):
                g = " ".join(w[i:i + N])
                if g in shingles and not any(g in a or a in g for a in allowed):
                    for k in range(i, i + N):
                        mark[k] = True
            n = sum(mark)
            if n:
                covered += n
                found.append((pno, n, sent.strip()))
    pct = 100 * covered / max(1, total_words)
    print()
    print(f"== so với {Path(ref).name}: {len(found)} câu có cụm trùng, {covered} từ ({pct:.2f} % bài của bạn)")
    for pno, n, sent in sorted(found, key=lambda x: -x[1])[:40]:
        print(f"   trang {pno}, {n} từ trùng: {sent[:160]}")
    if len(found) > 40:
        print(f"   ... và {len(found) - 40} câu nữa")
print()
print("Mục tiêu: 0 câu trùng ngoài tên riêng, tên chức năng VP và câu trích có nguồn.")
