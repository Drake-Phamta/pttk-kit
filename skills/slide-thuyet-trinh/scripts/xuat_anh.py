"""Export a saved deck as pictures: png/slide_NN.png (1920 x 1080), contact_sheet.png and, with --pdf, a PDF.

Usage: python xuat_anh.py <deck.pptx> <out dir> [--pdf] [--width 1920]

For a deck that was edited by hand after the build, or one somebody sent: look at it slide by slide with the same
pictures the build makes. The deck is opened read-only and never saved. PowerPoint: if it was already running,
other presentations are left alone and it is not quit.
"""
import argparse
import sys
from pathlib import Path

import win32com.client as win32

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ppt_kit as K  # noqa: E402
from ppt_kit import contact_sheet  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("deck")
ap.add_argument("out")
ap.add_argument("--pdf", action="store_true")
ap.add_argument("--width", type=int, default=1920)
a = ap.parse_args()
deck, out = Path(a.deck).resolve(), Path(a.out).resolve()
(out / "png").mkdir(parents=True, exist_ok=True)
K.acquire_powerpoint()
was_running = K._powerpoint_running()
app = win32.gencache.EnsureDispatch("PowerPoint.Application")
pres = app.Presentations.Open(str(deck), True, False, False)
try:
    w = pres.PageSetup.SlideWidth
    h = pres.PageSetup.SlideHeight
    px_h = round(a.width * h / w)
    pngs = []
    for s in pres.Slides:
        p = out / "png" / f"slide_{s.SlideIndex:02d}.png"
        s.Export(str(p), "PNG", a.width, px_h)
        pngs.append(p)
    if a.pdf:
        pres.SaveCopyAs(str(out / f"{deck.stem}.pdf"), 32)
finally:
    pres.Saved = True
    pres.Close()
    K.quit_powerpoint(app, was_running)
    K.release_powerpoint()
contact_sheet(pngs, out / "contact_sheet.png")
print(len(pngs), "slides ->", out)
