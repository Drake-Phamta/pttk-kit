"""Simulate how Word wraps the table cells of a content file (Times New Roman 12 pt, cell margins 85 twips each side)
and flag lines that split a two-syllable word such as “giao / dịch” or leave one short word alone on a cell's last
line, so widths and wording can be fixed before building. With --toi-uu, search the column widths of one table that
give the fewest lines with no such break.

Usage: python ngat_dong_bang.py <bai.py> [--toi-uu <số thứ tự bảng> [bước twip] [biên độ twip]]
The content file may add its own compound words in a list named COMPOUNDS. Check the result on Word's PDF: Word
squeezes word spaces a little, so a simulated break can differ by one word.
"""
import importlib.util
import itertools
import re
import sys
from functools import lru_cache
from pathlib import Path

from PIL import ImageFont

from tu_ghep import BASE, split_between

sys.stdout.reconfigure(encoding="utf-8")
SCALE = 20                                    # measure at 20× to keep sub-point precision
REG = ImageFont.truetype(r"C:\Windows\Fonts\times.ttf", 12 * SCALE)
BOLD = ImageFont.truetype(r"C:\Windows\Fonts\timesbd.ttf", 12 * SCALE)
PAD = 85 * 2 / 20                             # points
CITE = re.compile(r"\[@[^\]]+\]")


def load(path):
    path = Path(path).resolve()
    sys.path.insert(0, str(path.parent))
    spec = importlib.util.spec_from_file_location("bai_tieu_luan", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def tables_of(bai):
    parts = [bai.INTRO] + [blocks for _, blocks in bai.CHAPTERS] + [bai.CONCLUSION]
    parts += [blocks for _, blocks in getattr(bai, "APPENDICES", [])]
    return [value for blocks in parts for kind, value in blocks if kind == "table"]


def plain(text):
    """The cell as Word prints it: markup gone, a citation as wide as a two-digit number."""
    return CITE.sub("[99]", text).replace("**", "").replace("*", "")


def width(text, font):
    return font.getlength(text) / SCALE


def wrap(text, avail, font):
    lines, line = [], ""
    for word in text.split(" "):              # a no-break space (U+00A0) keeps a compound whole, as in Word
        trial = f"{line} {word}".strip()
        if width(trial, font) <= avail or not line:
            line = trial
        else:
            lines.append(line)
            line = word
    return lines + [line]


def breaks(lines, compounds):
    """(split compounds, lonely last word) of one wrapped cell."""
    split = [f"{a.split(' ')[-1]} / {b.split(' ')[0]}" for a, b in zip(lines, lines[1:])
             if split_between(a, b, compounds)]
    lonely = len(lines) >= 2 and len(lines[-1].split(" ")) == 1 and len(lines[-1]) <= 4
    return split, lonely


def report(n, t, compounds):
    bad = 0
    rows = [(t["header"], BOLD)] + [(r, REG) for r in t["rows"]]
    for ri, (row, font) in enumerate(rows):
        for ci, text in enumerate(row):
            lines = wrap(plain(text), t["widths"][ci] / 20 - PAD, font)
            split, lonely = breaks(lines, compounds)
            for s in split:
                bad += 1
                print(f"  bảng {n} hàng {ri} cột {ci + 1}: ngắt giữa từ ghép “{s}”")
            if lonely:
                bad += 1
                print(f"  bảng {n} hàng {ri} cột {ci + 1}: “{lines[-1]}” đứng một mình ở dòng cuối ô")
    print(f"bảng {n} “{t['caption'][:50]}”: {bad} chỗ cần xem; độ rộng {list(t['widths'])} (tổng {sum(t['widths'])})")
    return bad


def optimise(t, compounds, step, span):
    rows = [(t["header"], True)] + [(r, False) for r in t["rows"]]

    @lru_cache(maxsize=None)
    def cell(text, w, bold):
        lines = wrap(plain(text), w / 20 - PAD, BOLD if bold else REG)
        split, lonely = breaks(lines, compounds)
        return len(lines), len(split) + lonely

    def score(widths):
        total = bad = 0
        for row, bold in rows:
            res = [cell(row[i], widths[i], bold) for i in range(len(widths))]
            total += max(n for n, _ in res)
            bad += sum(b for _, b in res)
        return bad, total

    cur = list(t["widths"])
    print(f"hiện tại {cur}: chỗ ngắt xấu {score(cur)[0]}, tổng dòng {score(cur)[1]}")
    best = None
    ranges = [range(max(900, w - span), w + span + 1, step) for w in cur[:-1]]
    for ws in itertools.product(*ranges):
        last = sum(cur) - sum(ws)
        if last < 900:
            continue
        widths = list(ws) + [last]
        s = score(widths)
        key = (s[0], s[1], sum(abs(a - b) for a, b in zip(widths, cur)))
        if best is None or key < best[0]:
            best = (key, widths)
    print(f"tốt nhất {best[1]}: chỗ ngắt xấu {best[0][0]}, tổng dòng {best[0][1]}")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        raise SystemExit(__doc__)
    bai = load(args[0])
    compounds = BASE | {c.lower() for c in getattr(bai, "COMPOUNDS", [])}
    tables = tables_of(bai)
    if "--toi-uu" in sys.argv:
        n = int(args[1])
        step = int(args[2]) if len(args) > 2 else 50
        span = int(args[3]) if len(args) > 3 else 700
        optimise(tables[n - 1], compounds, step, span)
        return
    total = sum(report(n, t, compounds) for n, t in enumerate(tables, 1))
    print(f"Tổng: {total} chỗ cần xem trong {len(tables)} bảng")


if __name__ == "__main__":
    main()
