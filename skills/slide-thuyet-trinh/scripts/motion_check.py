"""Motion check: let PowerPoint play the deck into a video and pull the frames around every slide change.

Usage: python motion_check.py <deck.pptx> <out dir> [png dir] [--reuse] [--fps 24] [--height 720]

The deck is opened read-only and never saved. Every Turntable (a 3-D model spinning "until next click") is cut to
one 8 s turn for this video only, or the video would sit on that slide for minutes.
Writes <out>/preview.mp4 and <out>/change_KK_LL.png: 8 frames from the last fully built frame of slide KK to the
first fully built frame of slide LL (transition + build), each labelled with its time. Look at them for: Morph
pairs that fly the wrong way or cross-fade instead of moving (a name differs), a title that blinks (it got an
entrance effect although Morph carries it), text appearing before its rule, a model that jumps at the click.
[png dir] = the build's png/ folder (slide_NN.png at 1920 x 1080), used to recognise "fully built";
default: <deck folder>/png. --reuse skips the export and reads <out>/preview.mp4 again.
In this preview video PowerPoint plays the click steps by itself, so for a slide with clicks the strip shows its
click builds too; check the clicks themselves with click_check.py. --height 1080 --tile 2 gives tiles large enough
to judge a blinking title. PowerPoint: if it was already running, other presentations are left alone and it is
not quit.
"""
import argparse
import sys
import time
from pathlib import Path

import cv2
import numpy as np
import win32com.client as win32

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ppt_kit as K  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("deck")
ap.add_argument("out")
ap.add_argument("pngs", nargs="?")
ap.add_argument("--reuse", action="store_true")
ap.add_argument("--fps", type=int, default=24)
ap.add_argument("--height", type=int, default=720)
ap.add_argument("--tile", type=int, default=3, help="each strip tile is the frame divided by this (2 = larger)")
a = ap.parse_args()
deck, out = Path(a.deck).resolve(), Path(a.out).resolve()
pngs = Path(a.pngs).resolve() if a.pngs else deck.parent / "png"
out.mkdir(parents=True, exist_ok=True)
video = out / "preview.mp4"
if not sorted(pngs.glob("slide_*.png")):
    sys.exit(f"no slide_NN.png in {pngs}: export the PNGs first (Deck.export or xuat_anh.py)")


def export_video():
    K.acquire_powerpoint()
    was_running = K._powerpoint_running()
    app = win32.gencache.EnsureDispatch("PowerPoint.Application")
    pres = app.Presentations.Open(str(deck), True, False, False)  # read-only, not untitled, no window
    try:
        for sl in pres.Slides:
            seq = sl.TimeLine.MainSequence
            for k in range(1, seq.Count + 1):
                e = seq.Item(k)
                if e.EffectType == 152:  # Turntable
                    print(f"slide {sl.SlideIndex}: Turntable {e.Timing.Duration} s x {e.Timing.RepeatCount} "
                          "-> 8 s x 1 for this video")
                    e.Timing.Duration, e.Timing.RepeatCount = 8, 1
        t0 = time.time()
        pres.CreateVideo(str(video), True, 3, a.height, a.fps, 80)
        while pres.CreateVideoStatus in (1, 2):  # in progress, queued
            time.sleep(3)
        print("video status", pres.CreateVideoStatus, f"(3 = done) after {time.time() - t0:.0f} s")
    finally:
        pres.Saved = True
        pres.Close()
        K.quit_powerpoint(app, was_running)
        K.release_powerpoint()


if not a.reuse:
    export_video()

# Streamed: pass 1 keeps each frame's error against every slide PNG; pass 2 re-reads only the frames needed.
refs = np.stack([cv2.resize(cv2.imread(str(p)), (192, 108), interpolation=cv2.INTER_AREA).astype(np.float32)
                 for p in sorted(pngs.glob("slide_*.png"))])
cap = cv2.VideoCapture(str(video))
fps = cap.get(cv2.CAP_PROP_FPS)
errs, h, w = [], None, None
while True:
    ok, f = cap.read()
    if not ok:
        break
    h, w = f.shape[:2]
    s = cv2.resize(f, (192, 108), interpolation=cv2.INTER_AREA).astype(np.float32)
    errs.append(((refs - s[None]) ** 2).mean(axis=(1, 2, 3)))
cap.release()
err = np.stack(errs)  # frames x slides
print(len(err), "frames at", round(fps, 2), "fps (PowerPoint writes a little more than asked, 24 -> 24.4, "
      "30 -> 30.3: find a moment by its time, not by a frame index)")
finished = err <= err.min(axis=0) * 1.3 + 2  # frame i shows slide k fully built (video vs PNG render tolerance)

plans = {}
for k in range(len(refs) - 1):
    done_k, done_next = np.where(finished[:, k])[0], np.where(finished[:, k + 1])[0]
    if not len(done_k) or not len(done_next):
        continue
    first_next = done_next[0]
    before = done_k[done_k < first_next]
    a0 = before.max() if len(before) else done_k[0]
    plans[k] = (a0, first_next, np.linspace(a0, first_next, 8).round().astype(int))
wanted = {int(i) for _, _, idx in plans.values() for i in idx}
grabbed, i = {}, 0
cap = cv2.VideoCapture(str(video))
while wanted:
    ok, f = cap.read()
    if not ok:
        break
    if i in wanted:
        grabbed[i] = cv2.resize(f, (w // a.tile, h // a.tile), interpolation=cv2.INTER_AREA)
        wanted.discard(i)
    i += 1
cap.release()

for k in range(len(refs) - 1):
    if k not in plans:
        print(f"slide {k + 1} -> {k + 2}: no fully built frame found (a slide that never settles, or a hidden one)")
        continue
    a0, b0, idx = plans[k]
    tiles = [grabbed[int(j)] for j in idx]
    strip = np.concatenate([np.concatenate(tiles[:4], axis=1), np.concatenate(tiles[4:], axis=1)], axis=0)
    for j, fr in enumerate(idx):
        x0, y0 = (j % 4) * (w // a.tile), (j // 4) * (h // a.tile)
        cv2.putText(strip, f"{(fr - a0) / fps:+.2f}s", (x0 + 8, y0 + 22), cv2.FONT_HERSHEY_SIMPLEX, 0.6,
                    (0, 255, 255), 1)
    cv2.imwrite(str(out / f"change_{k + 1:02d}_{k + 2:02d}.png"), strip)
    print(f"slide {k + 1} -> {k + 2}: {(b0 - a0) / fps:.2f} s from settled to settled")
