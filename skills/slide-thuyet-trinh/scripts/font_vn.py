"""Which installed fonts can set Vietnamese in PowerPoint, and can they travel inside the .pptx?

Usage: python font_vn.py [filter] [--all]
  filter  part of a family name (case-insensitive), e.g. "jakarta"
  --all   also list faces that lack Vietnamese letters

Prints one row per face, as PowerPoint names it: family (name ID 1) and style, then
  VN        "đủ" when all 134 Vietnamese letters are there, else how many are missing (and a few of them)
  nhúng     "được" when the licence allows embedding in the .pptx, else "KHÔNG" (the deck would fall back to
            another font on the lecturer's machine)
  ghi chú   "biến thiên" for a variable font: prefer the static files of the family for PowerPoint, and always
            confirm with the build's fonts report that PowerPoint says Embedded = True;
            "tên kiểu lạ" when the style (name ID 2) is not Regular/Bold/Italic/Bold Italic (e.g. "Barlow" +
            "ExtraBold"): PowerPoint may not offer that face by the name you expect, so try it on one slide first
"""
import sys

import fontinfo

sys.stdout.reconfigure(encoding="utf-8")
args = [a for a in sys.argv[1:] if not a.startswith("--")]
needle = args[0].casefold() if args else ""
show_all = "--all" in sys.argv
vn = {ord(c) for c in fontinfo.VIETNAMESE}

rows = []
for f in fontinfo.faces():
    if needle and needle not in f.family.casefold() and needle not in f.full.casefold():
        continue
    try:
        lack = sorted(vn - f.cmap)
    except Exception:  # noqa: BLE001
        continue
    if lack and not show_all:
        continue
    cover = "đủ" if not lack else f"thiếu {len(lack)}: " + "".join(chr(c) for c in lack[:8])
    embed = "được" if f.embeddable else "KHÔNG"
    note = ("biến thiên" if f.variable else "") + (" · tên kiểu lạ, thử trước" if fontinfo.odd_style(f) else "") \
        + (" · có sẵn trên Windows" if fontinfo.is_system(f.family) else "")
    rows.append((f.family, f.style, cover, embed, note.strip(" ·"), f.path.name))

rows.sort(key=lambda r: (r[0].casefold(), r[1]))
w = max((len(r[0]) for r in rows), default=10)
print(f"{'Họ font (tên trong PowerPoint)':<{w}}  {'Kiểu':<12} {'VN':<14} {'Nhúng':<6} {'Ghi chú':<28} Tệp")
for fam, style, cover, embed, note, name in rows:
    print(f"{fam:<{w}}  {style:<12} {cover:<14} {embed:<6} {note:<28} {name}")
print(f"\n{len(rows)} kiểu chữ. Chọn họ có đủ các độ đậm cần dùng (Light/Regular/Medium/SemiBold/Bold) ở dạng tệp tĩnh.")
