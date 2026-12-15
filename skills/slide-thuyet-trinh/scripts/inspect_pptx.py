"""Inspect a saved .pptx without PowerPoint: embedded fonts, media sizes, properties, fonts named in slides.

Usage: python inspect_pptx.py <deck.pptx>
"""
import re
import sys
import zipfile
from collections import Counter

path = sys.argv[1]
z = zipfile.ZipFile(path)
names = z.namelist()
total = sum(i.file_size for i in z.infolist())
print(f"{path}: {len(names)} parts, {total / 1e6:.1f} MB unpacked")

pres = z.read("ppt/presentation.xml").decode("utf8")
print("presentation flags:", re.findall(r'(embedTrueTypeFonts|saveSubsetFonts)="(\w+)"', pres))
print("embedded fonts:", re.findall(r'<p:embeddedFont><p:font typeface="([^"]+)"', pres))
for part in sorted(n for n in names if n.startswith("ppt/fonts/")):
    print("  ", part, z.getinfo(part).file_size)

big = Counter()
for i in z.infolist():
    if i.filename.startswith(("ppt/media/", "ppt/model3d/")):
        big[i.filename] = i.file_size
for n, size in big.most_common():
    print(f"  media {n} {size / 1e6:.2f} MB")

typefaces = Counter()
for n in names:
    if re.match(r"ppt/(slides|notesSlides|slideMasters|slideLayouts|notesMasters|theme)/[^/]+\.xml$", n):
        typefaces.update(re.findall(r'typeface="([^"]*)"', z.read(n).decode("utf8")))
print("typefaces named in XML:", dict(typefaces))

for part in ("docProps/core.xml", "docProps/app.xml"):
    xml = z.read(part).decode("utf8")
    fields = re.findall(r"<(?:dc|cp|dcterms)?:?(\w+)[^>]*>([^<]{0,80})</", xml)
    print(part, [f for f in fields if f[1].strip()])

text = " ".join(z.read(n).decode("utf8") for n in names if n.endswith(".xml"))
for word in ("Claude", "Anthropic", "OpenAI", "GPT", "LLM", " AI "):
    if word.lower() in text.lower():
        print("WARNING: found", repr(word))
