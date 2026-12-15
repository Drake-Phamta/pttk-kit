"""Silent slideshow video of the dashboard deck, made by PowerPoint from a COPY of the deck.

Every on-click step becomes "after previous" with a delay, every slide advances by time, and the hold on each
step follows the number of words that step puts on screen (reading time, no narration).
Usage: python quay_video.py <deck.pptx> <out.mp4> [--plan]      (--plan: print the timetable only, no export)
"""
import shutil
import sys
import tempfile
import time
from pathlib import Path

import psutil
import win32com.client as w

SRC, OUT = Path(sys.argv[1]), Path(sys.argv[2])
PLAN_ONLY = "--plan" in sys.argv

# reading time of one step = clamp(BASE + PER_WORD * words, lo, HI) seconds, counted from when its animation ends
BASE, PER_WORD, LO, HI = 0.8, 0.16, 4.0, 8.0
OVERRIDE_LO = {1: 6.0, 24: 6.0}          # cover and close: let the picture sit
TAIL = 1.5                                # extra hold at the very end of the video


def words_of(shp):
    if shp.Type == 6:                                     # group
        return sum(words_of(it) for it in shp.GroupItems)
    if shp.HasTextFrame and shp.TextFrame2.HasText:
        return len(shp.TextFrame2.TextRange.Text.split())
    return 0


def read_time(words, lo):
    return min(HI, max(lo, BASE + PER_WORD * words))


def stages_of(sld):
    """Simulate the animation timeline. Returns [{"first": effect index of the click (None for stage 0),
    "words": words that stage shows, "anim": seconds from its start to its last effect's end}]."""
    seq = sld.TimeLine.MainSequence
    stages, cur = [], None
    grp_start = prev_end = 0.0                            # "with previous" delays count from the start of its group
    animated = set()
    for i in range(1, seq.Count + 1):
        e = seq.Item(i)
        trig, delay, dur = int(e.Timing.TriggerType), float(e.Timing.TriggerDelayTime), float(e.Timing.Duration)
        animated.add(e.Shape.Name)
        if trig == 1:                                     # a click starts a new stage at the end of everything so far
            cur = {"first": i, "words": 0, "t0": prev_end}
            stages.append(cur)
            start = grp_start = prev_end + delay
        elif trig == 3:                                   # after previous
            if cur is None:                               # effects that run on their own as the slide opens
                cur = {"first": None, "words": 0, "t0": 0.0}
                stages.append(cur)
            start = grp_start = prev_end + delay
        else:                                             # with previous
            if cur is None:
                cur = {"first": None, "words": 0, "t0": 0.0}
                stages.append(cur)
            start = grp_start + delay
        end = start + dur
        cur["words"] += words_of(e.Shape)
        prev_end = max(prev_end, end)
        cur["end"] = prev_end
    static_words = sum(words_of(s) for s in sld.Shapes if s.Name not in animated)
    if stages:
        stages[0]["words"] += static_words                # what is already on the slide is read in step 0
        for st in stages:
            st["anim"] = st["end"] - st["t0"]
    return stages, static_words


def main():
    running = any(p.name().lower() == "powerpnt.exe" for p in psutil.process_iter())
    tmp = Path(tempfile.mkdtemp()) / "deck_video.pptx"
    shutil.copy2(SRC, tmp)
    app = w.Dispatch("PowerPoint.Application")
    pres = app.Presentations.Open(str(tmp), ReadOnly=False, Untitled=False, WithWindow=False)
    grand = 0.0
    try:
        count = pres.Slides.Count
        for k, sld in enumerate(pres.Slides, 1):
            lo = OVERRIDE_LO.get(k, LO)
            stages, static_words = stages_of(sld)
            if stages:
                reads = [read_time(st["words"], lo) for st in stages]
                seq = sld.TimeLine.MainSequence
                orig = [(int(seq.Item(i).Timing.TriggerType), float(seq.Item(i).Timing.TriggerDelayTime))
                        for i in range(1, seq.Count + 1)]
                for si in range(1, len(stages)):           # a click becomes "after previous", waiting out the last step;
                    # in order: PowerPoint fixes each group's start from the groups before it when it is changed
                    first = stages[si]["first"]
                    end = stages[si + 1]["first"] if si + 1 < len(stages) else seq.Count + 1
                    wait = round(reads[si - 1], 2)
                    t = seq.Item(first).Timing
                    t.TriggerType = 3
                    t.TriggerDelayTime = wait
                    for i in range(first + 1, end):        # "with previous" delays count from the start of the group,
                        t2 = seq.Item(i).Timing            # not from the delayed first effect: shift them by the same wait
                        t2.TriggerDelayTime = round(orig[i - 1][1] + wait, 2)
                total = sum(st["anim"] + r for st, r in zip(stages, reads))
            else:                                          # nothing animated: hold the static slide
                reads = [read_time(static_words, lo)]
                total = reads[0]
            if k == count:
                total += TAIL
            total = round(total, 1)
            tr = sld.SlideShowTransition
            tr.AdvanceOnTime = True
            tr.AdvanceTime = total
            tr.AdvanceOnClick = False
            grand += total
            shown = [(round(st["anim"], 1), st["words"], round(r, 1)) for st, r in zip(stages, reads)]
            print(f"slide {k:2d}: {total:5.1f} s   steps (anim, words, read) {shown}")
        print(f"total {grand:.0f} s = {int(grand // 60)}:{int(grand % 60):02d}")
        if PLAN_ONLY:
            return
        if "--only" in sys.argv:                            # test export: keep just these slides
            keep = {int(x) for x in sys.argv[sys.argv.index("--only") + 1].split(",")}
            for k in range(count, 0, -1):
                if k not in keep:
                    pres.Slides(k).Delete()
        OUT.parent.mkdir(parents=True, exist_ok=True)
        if OUT.exists():
            OUT.unlink()
        pres.CreateVideo(str(OUT), True, 7, 1080, 30, 100)
        t0 = time.time()
        while True:
            status = pres.CreateVideoStatus                 # 0 none, 1 in progress, 2 queued, 3 done, 4 failed
            if status in (3, 4):
                break
            if time.time() - t0 > 900:
                raise TimeoutError("video export took more than 15 minutes")
            time.sleep(2)
        size = OUT.stat().st_size if OUT.exists() else "missing"
        print("status", status, "after", round(time.time() - t0), "s;", OUT, size)
    finally:
        pres.Saved = True
        pres.Close()
        if not running:
            app.Quit()


main()
