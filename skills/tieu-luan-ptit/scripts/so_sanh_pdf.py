"""Compare the body paragraphs of two builds from their PDFs (Word's real layout): for every paragraph whose line count
or page changed, print old → new; then the fill of every page. Word squeezes word spaces a little on justified lines,
so measuring text widths alone cannot predict every line break; the PDF is the ground truth.

Usage: python so_sanh_pdf.py <old.pdf> <new.pdf>
Paragraphs are matched by their opening words, so one added or removed paragraph does not shift the comparison; a
paragraph whose opening changed shows as removed and added.
"""
import difflib
import site
import sys

sys.path.append(site.getusersitepackages())      # python -I leaves out the user's packages (PyMuPDF)
import fitz  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
LEFT = 85.04
BULLET_TEXT = LEFT + 1077 / 20


def paragraphs(path):
    doc = fitz.open(path)
    paras, fills = [], []
    for pno, page in enumerate(doc, 1):
        rows = []
        for b in page.get_text("dict")["blocks"]:
            for ln in b.get("lines", []):
                spans = [s for s in ln["spans"] if s["text"].strip()]
                if spans:
                    rows.append((ln["bbox"][1], ln["bbox"][0], ln["bbox"][3], spans))
        rows.sort(key=lambda r: (round(r[0]), r[1]))
        merged = []                          # pieces of one visual line
        for y, x0, y1, spans in rows:
            if merged and abs(merged[-1][0] - y) < 2:
                merged[-1][3].extend(spans)
                merged[-1][1] = min(merged[-1][1], x0)
            else:
                merged.append([y, x0, y1, list(spans)])
        bottom = max((m[2] for m in merged if m[0] < page.rect.height - 60), default=0)
        fills.append(bottom / (page.rect.height - 70.9))
        for y, x0, _, spans in merged:
            size = spans[0]["size"]
            text = "".join(s["text"] for s in spans).strip()
            if y < 60 or y > page.rect.height - 60 or abs(size - 12.96) > 0.2:
                continue
            if abs(x0 - (LEFT + 36)) < 1.5:          # first line of a paragraph, or a bullet glyph
                paras.append([pno, 1, text])
            elif abs(x0 - LEFT) < 1.5 and not all("Bold" in sp["font"] for sp in spans) and paras:
                paras[-1][1] += 1
            elif abs(x0 - BULLET_TEXT) < 1.5 and paras:  # wrapped line of a bulleted item
                paras[-1][1] += 1
    return paras, fills


def main():
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    old, old_fill = paragraphs(sys.argv[1])
    new, new_fill = paragraphs(sys.argv[2])
    print(f"số đoạn: cũ {len(old)}, mới {len(new)}; tổng dòng: cũ {sum(p[1] for p in old)}, "
          f"mới {sum(p[1] for p in new)}")
    match = difflib.SequenceMatcher(None, [p[2][:40] for p in old], [p[2][:40] for p in new], autojunk=False)
    for op, i1, i2, j1, j2 in match.get_opcodes():
        if op == "equal":
            for o, n in zip(old[i1:i2], new[j1:j2]):
                if o[1] != n[1] or o[0] != n[0]:
                    print(f"  trang {o[0]}→{n[0]}  {o[1]}→{n[1]} dòng  {n[2][:70]}")
            continue
        for o in old[i1:i2]:
            print(f"  bỏ   trang {o[0]}  {o[1]} dòng  {o[2][:70]}")
        for n in new[j1:j2]:
            print(f"  thêm trang {n[0]}  {n[1]} dòng  {n[2][:70]}")
    print("trang  đầy cũ → mới")
    for i in range(max(len(old_fill), len(new_fill))):
        a = f"{old_fill[i]:4.0%}" if i < len(old_fill) else "  — "
        b = f"{new_fill[i]:4.0%}" if i < len(new_fill) else "  — "
        print(f"  {i + 1:>2}   {a} → {b}{'  <<' if a != b else ''}")


if __name__ == "__main__":
    main()
