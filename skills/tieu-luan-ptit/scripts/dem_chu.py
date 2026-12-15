"""Estimate how many pages each part of a content file will take, from the text itself, to plan cuts before building.

Usage: python dem_chu.py <bai.py>
Every paragraph is measured with Times New Roman's real widths and wrapped as Word does (13 pt on 16 cm, 1.3 lines);
headings, tables (cells wrapped at 12 pt) and figures (their printed height) are added with their spacing. The result
is a planning estimate, good to a few lines: the built PDF is the truth (soat_pdf.py prints the room left at the end
of each part). A budget given as PAGE_BUDGET = {"Mở đầu": 1, "Chương 1": 3, …, "Kết luận": 1} is checked.
"""
import importlib.util
import math
import re
import sys
from pathlib import Path

from PIL import Image, ImageFont

sys.stdout.reconfigure(encoding="utf-8")
S = 20                                        # measure at 20 units a point
FONTS = {(size, bold): ImageFont.truetype(rf"C:\Windows\Fonts\{'timesbd' if bold else 'times'}.ttf", size * S)
         for size in (12, 13, 14, 16) for bold in (False, True)}
WIDTH = 453.6                                 # the 16 cm text block, in points
PAGE = 700.15                                 # the text block's height: 29.7 cm less 2.5 cm top and bottom
SINGLE = 1.149                                # Times New Roman's line height, in ems
CITE = re.compile(r"\[@([^\]]+)\]")


def load(path):
    path = Path(path).resolve()
    sys.path.insert(0, str(path.parent))
    spec = importlib.util.spec_from_file_location("bai_tieu_luan", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module, path


def plain(text):
    """The text as printed: markup gone, a citation as wide as “[12]” or “[12, tr. 88]”."""
    def cite(m):
        locs = [p.partition(",")[2].strip() for p in m.group(1).split(";")]
        return ", ".join(f"[12, {loc}]" if loc else "[12]" for loc in locs)
    return CITE.sub(cite, text).replace("**", "").replace("*", "").replace("\u00a0", " ")


def lines(text, avail, size=13, bold=False, first_indent=0.0):
    """Lines Word needs for `text` in a column `avail` points wide. Word squeezes the spaces of a justified line to
    keep one more word on it, by up to about a quarter of each space."""
    font = FONTS[(size, bold)]
    count, line, room = 1, "", avail - first_indent
    for word in plain(text).split():
        trial = f"{line} {word}".strip()
        if font.getlength(trial) / S <= room + 0.06 * size * trial.count(" ") or not line:
            line = trial
        else:
            count, line, room = count + 1, word, avail
    return count


def height(kind, value, image_root):
    """Points a block takes on the page, spacing included."""
    body = 13 * SINGLE * 1.3
    if kind in ("p", "guide"):
        size = 12 if kind == "guide" else 13
        line = size * SINGLE * (1.15 if kind == "guide" else 1.3)
        return lines(value, WIDTH, size, first_indent=0 if kind == "guide" else 36) * line + 6
    if kind in ("bullet", "num"):
        return lines(value, WIDTH - 53.85) * body + 6
    if kind in ("bullet2", "num2"):
        return lines(value, WIDTH - 72) * body + 6
    # A heading has 12 pt before and 6 pt after; Word keeps the larger of a paragraph's 6 pt after and the next
    # one's before, so a heading adds 6 pt above the text before it and its own 6 pt below.
    if kind in ("muc", "h2"):
        return lines("1.1 " + value, WIDTH, 14, True) * 14 * SINGLE * 1.3 + 12
    if kind in ("h3", "h4", "h5"):
        return lines("1.1.1 " + value, WIDTH, 13, True) * body + 12
    source = lines(value["source"], WIDTH, 12) * 12 * SINGLE * 1.3 + 10
    if value.get("note"):
        source += lines(value["note"], WIDTH, 12) * 12 * SINGLE * 1.3 + 6
    if kind == "table":
        total = lines("Bảng 1.1. " + value["caption"], WIDTH) * body + 9
        for i, row in enumerate([value["header"]] + list(value["rows"])):
            cells = [lines(c, w / 20 - 8.5, 12, i == 0) for c, w in zip(row, value["widths"])]
            total += max(cells) * 12 * SINGLE + 4
        return total + source
    with Image.open(image_root / value["image"]) as im:
        picture = value["width_cm"] * 28.35 * im.height / im.width
    return picture + 9 + lines("Hình 1.1. " + value["caption"], WIDTH) * body + 9 + source


def part(name, blocks, title, budget, image_root):
    words = 0
    used = lines(title, WIDTH - 85.1, 16, True) * 16 * SINGLE * 1.3 + 12 if title else 0
    for kind, value in blocks:
        used += height(kind, value, image_root)
        if kind == "table":
            words += sum(len(plain(c).split()) for row in [value["header"]] + list(value["rows"]) for c in row)
        elif kind != "figure":
            words += len(plain(value).split())
    pages = used / PAGE
    spare = (math.ceil(pages) * PAGE - used) / (13 * SINGLE * 1.3)
    flag = ""
    if 0 < pages - math.floor(pages) < 0.04 and pages > 1:
        # The estimate is good to about a line: this close to a page boundary only the built PDF can tell.
        flag += f"  SÁT MÉP: có thể vừa {math.floor(pages)} trang, có thể tràn sang trang mới"
    elif spare < 1:
        flag += "  khít trang"
    if budget is not None:
        flag += f"  VƯỢT ngân sách {budget} trang" if pages > budget + 0.04 else f"  (ngân sách {budget} trang)"
    print(f"{name[:60]:<60} {words:>5} chữ  ≈ {pages:4.2f} trang, trang cuối còn ≈ {spare:4.1f} dòng{flag}")


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    bai, path = load(sys.argv[1])
    meta = getattr(bai, "META", {})
    root = Path(meta.get("image_root") or ".")
    image_root = root if root.is_absolute() else (path.parent / root).resolve()
    budget = getattr(bai, "PAGE_BUDGET", {})
    part("Mở đầu", bai.INTRO, "MỞ ĐẦU", budget.get("Mở đầu"), image_root)
    for i, (title, blocks) in enumerate(bai.CHAPTERS, 1):
        part(f"Chương {i}: {title}", blocks, f"CHƯƠNG {i}: {title.upper()}", budget.get(f"Chương {i}"), image_root)
    part("Kết luận", bai.CONCLUSION, "KẾT LUẬN", budget.get("Kết luận"), image_root)
    for i, (title, blocks) in enumerate(getattr(bai, "APPENDICES", []), 1):
        part(f"Phụ lục {i}: {title}", blocks, f"PHỤ LỤC {i}: {title.upper()}", budget.get(f"Phụ lục {i}"), image_root)
    print("Mỗi phần bắt đầu ở trang mới: phần nào còn dưới 1 dòng ở trang cuối là đang khít, thêm chữ sẽ thêm trang.")


if __name__ == "__main__":
    main()
