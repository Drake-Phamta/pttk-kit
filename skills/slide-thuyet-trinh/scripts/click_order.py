"""Click order of every slide of a .pptx, from the file: the transition, then each step of the main sequence as the
presenter meets it (step 0 = starts by itself after the transition, step N = the N-th click), with the effect, its
delay and duration, and the target shape's name.

Usage: python click_order.py <deck.pptx> [slide number]
Read it against the storyboard: every "(Bấm)" in the script must be a "click N" here, everything else "auto".
"""
import re
import sys
import zipfile

PRESETS = {10: "Fade", 22: "Wipe", 42: "Ascend", 47: "Ascend", 152: "Turntable", 151: "Arrive", 153: "Swing"}
WIPE = {1: "from top", 2: "from right", 4: "from bottom", 8: "from left"}

z = zipfile.ZipFile(sys.argv[1])
only = int(sys.argv[2]) if len(sys.argv) > 2 else None
names = sorted((n for n in z.namelist() if re.match(r"ppt/slides/slide\d+\.xml$", n)),
               key=lambda n: int(re.findall(r"\d+", n)[0]))
for n in names:
    k = int(re.findall(r"\d+", n)[0])
    if only and k != only:
        continue
    xml = z.read(n).decode("utf8")
    shape_names = dict(re.findall(r'<p:cNvPr id="(\d+)" name="([^"]*)"', xml))
    morph = "Morph" if "p159:morph" in xml else ("Fade" if "<p:fade" in xml else "none")
    # PowerPoint writes a duration as p14:dur, except the three that have a speed name of their own: then only
    # spd is written (fast 0.5 s, med 0.75 s, slow 1.0 s)
    d14 = re.search(r'p14:dur="(\d+)"', xml)
    spd = re.search(r'<p:transition[^>]*?spd="(\w+)"', xml)
    speeds = {"fast": 0.5, "med": 0.75, "slow": 1.0}
    dur = (f"{int(d14.group(1)) / 1000:.2g} s" if d14 else
           f"{speeds[spd.group(1)]:.2g} s" if spd and spd.group(1) in speeds else "?")
    print(f"slide {k:2d}: transition {morph} ({dur})")
    seq = re.search(r'<p:cTn [^>]*nodeType="mainSeq"[^>]*>(.*?)</p:cTn></p:par></p:tnLst>', xml, re.S)
    if not seq:
        print("   no animation")
        continue
    steps, click = {}, 0
    for m in re.finditer(r'<p:cTn id="\d+" presetID="(\d+)" presetClass="(\w+)" presetSubtype="(\d+)"([^>]*)>'
                         r'<p:stCondLst><p:cond delay="(\d*)"/>.*?<p:spTgt spid="(\d+)"', seq.group(1), re.S):
        pid, cls, sub, rest, delay, spid = m.groups()
        node = re.search(r'nodeType="(\w+)"', rest).group(1)
        if node == "clickEffect":
            click += 1
        tail = seq.group(1)[m.end():m.end() + 900]
        d = re.search(r'dur="(\d+|indefinite)"', tail)
        rep = re.search(r'repeatCount="(\w+)"', rest)
        label = PRESETS.get(int(pid), f"preset {pid}")
        if int(pid) == 22:
            label += " " + WIPE.get(int(sub), str(sub))
        extra = f", repeat {rep.group(1)}" if rep else ""
        steps.setdefault(click, []).append(f"{label} +{int(delay or 0) / 1000:.2f}s/{d.group(1) if d else '?'}ms "
                                           f"'{shape_names.get(spid, spid)}'{extra}")
    for c, effects in steps.items():
        head = "auto" if c == 0 else f"click {c}"
        print(f"   {head:8s} {len(effects):2d} effects: " + "; ".join(effects[:6]) + (" ..." if len(effects) > 6 else ""))
