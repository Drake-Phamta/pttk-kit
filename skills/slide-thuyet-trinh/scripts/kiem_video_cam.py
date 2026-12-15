"""Check a silent slideshow video: sample it every 0.25 s, list where the picture changes (slide changes and
click steps) and save a thumbnail contact sheet plus full frames at chosen seconds.
Usage: python kiem_video.py <video.mp4> <out dir> [t1 t2 ...]   (extra args = seconds to save as full frames)"""
import sys
from pathlib import Path

import cv2
import numpy as np

video, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
extra = [float(a) for a in sys.argv[3:]]

cap = cv2.VideoCapture(str(video))
fps = cap.get(cv2.CAP_PROP_FPS)
n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
dur = n / fps
print(f"{video.name}: {dur:.1f} s, fps {fps:.2f}, {int(cap.get(3))}x{int(cap.get(4))}")

STEP = 0.25
prev, rows = None, []
t = 0.0
while t < dur:
    cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
    ok, fr = cap.read()
    if not ok:
        break
    small = cv2.cvtColor(cv2.resize(fr, (192, 108), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY).astype(np.float32)
    rows.append((t, float(small.mean()), None if prev is None else float(np.abs(small - prev).mean())))
    prev = small
    t += STEP

# blocks of change: consecutive samples whose difference is above the threshold
TH = 0.6
blocks, cur = [], None
for t, mean, d in rows:
    if d is not None and d > TH:
        if cur is None:
            cur = [t, t, d]
        else:
            cur[1] = t
            cur[2] = max(cur[2], d)
    elif cur is not None:
        blocks.append(cur)
        cur = None
if cur:
    blocks.append(cur)
print("changes (start-end s, peak diff):")
for a, b, d in blocks:
    print(f"  {a:6.2f} - {b:6.2f}   {d:5.1f}")
dark = [t for t, mean, d in rows if mean < 8]
print("near-black samples:", dark[:20], "..." if len(dark) > 20 else "")

for s in extra:
    cap.set(cv2.CAP_PROP_POS_MSEC, s * 1000)
    ok, fr = cap.read()
    if ok:
        cv2.imwrite(str(out / f"t_{s:07.2f}.png"), fr)
cap.release()
