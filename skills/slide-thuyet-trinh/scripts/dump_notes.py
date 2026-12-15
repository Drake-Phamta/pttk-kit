"""Print the speaker notes of every slide of a .pptx, as written (read from the file, no PowerPoint).

Usage: python dump_notes.py <deck.pptx> [slide number]

Reads the notes body placeholder with python-pptx, so runs are joined as written (no spaces added inside words that
PowerPoint split into several runs), paragraphs keep their line breaks and the slide-number placeholder of the notes
page is left out.
"""
import sys

from pptx import Presentation

sys.stdout.reconfigure(encoding="utf-8")
prs = Presentation(sys.argv[1])
only = int(sys.argv[2]) if len(sys.argv) > 2 else None
for k, slide in enumerate(prs.slides, 1):
    if only and k != only:
        continue
    text = slide.notes_slide.notes_text_frame.text if slide.has_notes_slide else ""
    print(f"===== slide {k}")
    print(text.replace("\u000b", "\n") if text else "(no notes)")
