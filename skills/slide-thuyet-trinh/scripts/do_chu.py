"""Measure where PowerPoint really draws a face, so ppt_kit can line text up by its cap height.

Usage: python do_chu.py "Face Name" ["Another Face" ...] [--keep DIR]

ppt_kit.text(y=...) puts a text box so that the first line's capitals start at y. With exact line spacing the cap
top lies size * offset(L) below the box top (L = line pitch / size) and capitals are `cap` em tall; both depend on
the face only. offset(L) is not smooth (PowerPoint changes how it places the first line at about L = 1.25), so the
kit keeps a measured table. For each face given, this script:
  1. draws "H" at 80 pt for L = 1.00, 1.05 ... 1.60 and renders it at 4 px per point (0.003 em precision);
  2. checks the table at 30 pt and 17 pt (the offset must scale with the size);
  3. prints the error of the current setting and the measured metrics, ready to paste:
     Theme(metrics={"Face": FaceMetrics(cap=..., table={...})}).
Under 0.5 pt is invisible; over 1 pt a rule or a disc beside the text visibly misses it.
PowerPoint runs hidden and nothing is saved (--keep DIR keeps the rendered probe images).
"""
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

import ppt_kit as K

argv = sys.argv[1:]
keep = None
if "--keep" in argv:
    i = argv.index("--keep")
    keep = Path(argv[i + 1])
    argv = argv[:i] + argv[i + 2:]
faces = [a for a in argv if not a.startswith("--")]
if not faces:
    sys.exit(__doc__)

GRID = tuple(round(1.0 + 0.05 * k, 2) for k in range(13))  # 1.00 .. 1.60
CHECK = [(30, L) for L in (1.1, 1.15, 1.3, 1.35)] + [(17, L) for L in (1.25, 1.3, 1.35)]
PX = 4  # pixels per point

colours = {k: "ffffff" for k in K.REQUIRED_COLOURS}
colours.update(t1="000000", t2="000000", t3="000000", accent="000000", bg="ffffff")
out_dir = keep or Path(tempfile.mkdtemp(prefix="do_chu_"))
out_dir.mkdir(parents=True, exist_ok=True)


def theme_for(face):
    st = K.type_scale(light=face, regular=face, medium=face, semibold=face, xbold=face)
    return K.Theme(colours=colours, styles=st)


def place(deck, face, samples, tag):
    """samples: [(size, L)] -> renders them in rows on as many slides as needed; returns [(size, L, y, top, png)]."""
    out, k = [], 0
    while k < len(samples):
        K.use(theme_for(face))
        s = deck.slide(transition=None)
        x, placed = 20, []
        while k < len(samples):
            size, L = samples[k]
            w = size * 1.6  # one "H", far from wrapping
            if x + w > 940:
                break
            y = 60
            tb = K.text(s, x, y, w, "H", "title", size=size, line=L, tracking=0, nbsp=False)
            placed.append((size, L, x, y, tb.Top))
            x += w + 30
            k += 1
        png = out_dir / f"{face.replace(' ', '_')}_{tag}_{k:02d}.png"
        s.Export(str(png), "PNG", 960 * PX, 540 * PX)
        out += [p + (png,) for p in placed]
    return out


def measure(rows):
    res, arrays = [], {}
    for size, L, x, y, top, png in rows:
        a = arrays.setdefault(png, np.asarray(Image.open(png).convert("L")))
        x0, x1 = int(x * PX), int((x + size) * PX)
        y0, y1 = int((top - 1) * PX), int((top + size * L + 1) * PX)  # the first line's own box only
        ink = np.where((a[y0:y1, x0:x1] < 128).any(axis=1))[0]
        if not len(ink):
            print(f"   no ink at size {size}, L {L}: is the face installed under this name?")
            continue
        res.append((size, L, y, top, (y0 + ink[0]) / PX, (y0 + ink[-1] + 1) / PX))
    return res


results = {}
with K.Deck(theme_for(faces[0]), author="do_chu") as deck:
    for face in faces:
        results[face] = (place(deck, face, [(80, L) for L in GRID], "grid"), place(deck, face, CHECK, "check"))

for face, (grid_rows, check_rows) in results.items():
    grid, check = measure(grid_rows), measure(check_rows)
    if len(grid) < len(GRID):
        continue
    table = {float(L): round(float((ct - top) / size), 4) for size, L, y, top, ct, b in grid}
    cap = round(float(np.median([(b - ct) / size for size, L, y, top, ct, b in grid])), 4)
    fm = K.FaceMetrics(cap=cap, table=table)
    now = K.T().metrics.get(face, K.DEFAULT_METRICS)
    print(f"\n== {face}")
    print(f"   {'size':>5} {'L':>5} {'error now':>10} {'with table':>11}")
    worst_now = worst_new = 0.0
    for size, L, y, top, ct, b in grid + check:
        err_new = (ct - top) - size * fm.offset(L)     # the real offset vs the table's, for the same drawing
        err_now = ct - y
        worst_now, worst_new = max(worst_now, abs(err_now)), max(worst_new, abs(err_new))
        print(f"   {size:5.0f} {L:5.2f} {err_now:+10.2f} {err_new:+11.2f}")
    verdict = "fine" if worst_now < 0.5 else "borderline" if worst_now <= 1 else "visible"
    print(f"   current setting: worst error {worst_now:.2f} pt ({verdict}); with the measured table: "
          f"{worst_new:.2f} pt")
    same = now.table == table and abs(now.cap - cap) < 0.005
    print("   the current setting already is this table" if same else
          f'   Theme(metrics={{"{face}": K.FaceMetrics(cap={cap}, table={table})}})')
print(f"\nprobe images: {out_dir}")
