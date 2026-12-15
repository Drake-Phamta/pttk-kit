"""Click check: run the real slide show from one slide and count what each click does.

Usage: python click_check.py <deck.pptx> [--slide N] [--clicks 3] [--wait 4]

Starts the show at slide N (default 1) in a small window (read-only, nothing saved), waits --wait seconds so the
slide's automatic build has finished, then clicks --clicks times, 3 s apart (a click during an automatic build
only completes the build), and prints the slide showing after each click. A slide with k click steps in the
storyboard must stay on N for k clicks and move on at click k + 1. Typical findings: a spinning 3-D model that eats
the first click (its "repeat until next click" was not finalized), or a click step that was meant to be automatic.
Skips (and touches nothing) if PowerPoint already has presentations open: the show would take over the screen.
"""
import argparse
import sys
import time
from pathlib import Path

import win32com.client as win32

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ppt_kit as K  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("deck")
ap.add_argument("--slide", type=int, default=1)
ap.add_argument("--clicks", type=int, default=3)
ap.add_argument("--wait", type=float, default=4.0)
a = ap.parse_args()
deck = Path(a.deck).resolve()
K.acquire_powerpoint()
was_running = K._powerpoint_running()
app = win32.gencache.EnsureDispatch("PowerPoint.Application")
if app.Presentations.Count:
    K.release_powerpoint()
    sys.exit("PowerPoint has open presentations; not touching them")
pres = app.Presentations.Open(str(deck), True, False, False)
try:
    st = pres.SlideShowSettings
    st.ShowType = 2  # in a window
    st.RangeType = 2  # ppShowSlideRange: without it StartingSlide is ignored and the show starts at slide 1
    st.StartingSlide, st.EndingSlide = a.slide, pres.Slides.Count
    st.AdvanceMode = 1  # manual: only clicks advance
    win = st.Run()
    try:
        win.Width, win.Height = 480, 270
    except Exception:  # noqa: BLE001  (a window restored maximized cannot be resized; the check still works)
        pass
    time.sleep(a.wait)
    view = win.View
    print(f"before the clicks: slide {view.Slide.SlideIndex} (asked to start at {a.slide})")
    for k in range(1, a.clicks + 1):
        view.Next()
        time.sleep(3.0)
        try:
            print(f"after click {k}: slide {view.Slide.SlideIndex}")
        except Exception:  # noqa: BLE001  (the show ended)
            print(f"after click {k}: the show ended")
            break
    try:
        view.Exit()
    except Exception:  # noqa: BLE001
        pass
finally:
    for p in app.Presentations:
        if p.FullName == str(deck):
            p.Saved = True
            p.Close()
    K.quit_powerpoint(app, was_running)
    K.release_powerpoint()
