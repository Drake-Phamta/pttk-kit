"""Render PDF pages to PNG for a visual check, and a contact sheet of every page.

Usage: python xem_trang.py <file.pdf> <out dir> [--dpi N] [page …]
Without page numbers every page is rendered. tong-quan.png shows all pages side by side for a first look; open the
single pages to read them (100 dpi), and render a page again at 200–300 dpi to look at a detail.
"""
import site
import sys
from pathlib import Path

sys.path.append(site.getusersitepackages())      # python -I leaves out the user's packages (PyMuPDF)
import fitz  # noqa: E402
from PIL import Image  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
args = [a for a in sys.argv[1:] if not a.startswith("--")]
dpi = 100
if "--dpi" in sys.argv:
    dpi = int(sys.argv[sys.argv.index("--dpi") + 1])
    args.remove(str(dpi))
if len(args) < 2:
    raise SystemExit(__doc__)
doc = fitz.open(args[0])
out = Path(args[1])
out.mkdir(parents=True, exist_ok=True)
pages = [int(a) for a in args[2:]] or list(range(1, len(doc) + 1))
for p in pages:
    doc[p - 1].get_pixmap(dpi=dpi).save(out / f"trang-{p:02d}.png")
thumbs = [Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
          for pix in (doc[i].get_pixmap(dpi=28) for i in range(len(doc)))]
cols = 5
w, h = thumbs[0].size
sheet = Image.new("RGB", (cols * (w + 8) + 8, ((len(thumbs) + cols - 1) // cols) * (h + 8) + 8), (128, 128, 128))
for i, t in enumerate(thumbs):
    sheet.paste(t, (8 + (i % cols) * (w + 8), 8 + (i // cols) * (h + 8)))
sheet.save(out / "tong-quan.png")
print(f"{len(doc)} trang; đã xuất {len(pages)} trang ở {dpi} dpi và tong-quan.png vào {out}")
