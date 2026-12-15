"""Copies of Android phone screenshots with the notification icons of the status bar painted out.

Usage: python mask_statusbar.py <out dir> <screenshot.png> [more.png ...] [--right 0.593]

A screenshot of your own phone shows your Messenger, Instagram or bank icons next to the clock; on a projected
slide they are personal and distracting. In each copy only those icons (right of the clock, left of the mute /
wifi / signal / battery cluster) are covered with the bar's own colour; the clock, the right-hand cluster and
everything below the bar stay as they were. The originals are never modified.

How the area is found, per screenshot:
- the bar colour = the most common colour of the top rows; the status text = the first run of rows holding "ink"
  (pixels differing from that colour by more than 24 in some channel);
- the clock = the first run of ink columns from the left, closed by the first gap wider than 12 px;
- the icons = the ink columns after the clock and left of the right-hand cluster, which starts at
  --right x the width (0.593 = 640 px on a 1080 px wide screen; lower it if your phone's cluster is wider);
- it stops with an error (the copy is not written) when the bar around the fill is not flat, i.e. a gradient or a
  picture behind the bar would show a patch.
Writes <out>/<name>.png and <out>/_check/<name>_before_after.png (top band, before above after): look at each one.
"""
import argparse
from pathlib import Path

import numpy as np
from PIL import Image

INK, CLOCK_GAP = 24, 12

ap = argparse.ArgumentParser()
ap.add_argument("out")
ap.add_argument("shots", nargs="+")
ap.add_argument("--right", type=float, default=640 / 1080)
a = ap.parse_args()
out = Path(a.out)
(out / "_check").mkdir(parents=True, exist_ok=True)


def status_band(arr, bg):
    rows = (np.abs(arr[:int(arr.shape[0] * 0.1)].astype(int) - bg).max(axis=2) > INK).any(axis=1)
    ys = np.where(rows)[0]
    if not len(ys):
        raise ValueError("no status text found in the top band")
    top = bot = ys[0]
    for y in ys[1:]:
        if y - bot > 3:
            break
        bot = y
    return top, bot


def clean(path: Path):
    im = Image.open(path).convert("RGB")
    arr = np.asarray(im).copy()
    W = arr.shape[1]
    right = int(W * a.right)
    corner = arr[0:6, int(W * 0.37):int(W * 0.65)].reshape(-1, 3)
    colours, counts = np.unique(corner, axis=0, return_counts=True)
    bg = colours[counts.argmax()].astype(int)
    top, bot = status_band(arr, bg)
    band = arr[top:bot + 1].astype(int)
    ink_cols = (np.abs(band - bg).max(axis=2) > INK).any(axis=0)
    xs = np.where(ink_cols[:right])[0]
    clock_end = xs[0]
    for x in xs[1:]:
        if x - clock_end > CLOCK_GAP:
            break
        clock_end = x
    icons = xs[xs > clock_end + CLOCK_GAP]
    if not len(icons):
        print(f"{path.name}: no notification icons, copied unchanged")
        im.save(out / path.name)
        return
    x0, x1 = clock_end + 10, icons.max() + 9
    y0, y1 = max(0, top - 12), bot + 13
    if x1 >= right:
        raise ValueError(f"{path.name}: the icons run into the right-hand cluster; adjust --right")
    ring = np.concatenate([arr[y0:y1, x0 - 2:x0].reshape(-1, 3), arr[y0:y1, x1:x1 + 2].reshape(-1, 3),
                           arr[max(0, y0 - 2):y0, x0:x1].reshape(-1, 3), arr[y1:y1 + 2, x0:x1].reshape(-1, 3)])
    worst = int(np.abs(ring.astype(int) - bg).max())
    if worst > 3:
        raise ValueError(f"{path.name}: the bar around the fill is not flat (max difference {worst}); mask by hand")
    arr[y0:y1, x0:x1] = bg
    Image.fromarray(arr).save(out / path.name)
    band_h = min(arr.shape[0], 140)
    check = Image.new("RGB", (W, 2 * band_h + 6), (255, 0, 255))
    check.paste(im.crop((0, 0, W, band_h)), (0, 0))
    check.paste(Image.fromarray(arr).crop((0, 0, W, band_h)), (0, band_h + 6))
    check.save(out / "_check" / f"{path.stem}_before_after.png")
    print(f"{path.name}: bar {tuple(int(c) for c in bg)}, text rows {top}-{bot}, clock ends x={clock_end}, "
          f"fill x {x0}-{x1} y {y0}-{y1}")


for p in a.shots:
    clean(Path(p))
