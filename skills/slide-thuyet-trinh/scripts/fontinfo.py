"""fontinfo: the installed font faces as PowerPoint names them, their character coverage and embedding rights.

PowerPoint (GDI) names a face by its legacy family name (name ID 1) plus the bold/italic flags (name ID 2):
BeVietnamPro-SemiBold.ttf is "Be Vietnam Pro SemiBold" (Regular), BeVietnamPro-Bold.ttf is "Be Vietnam Pro" + Bold.
ppt_kit always sets Bold/Italic off and names the face, so a run's font name maps to exactly one file.

    import fontinfo
    face = fontinfo.find("Be Vietnam Pro SemiBold")      # FaceInfo or None
    fontinfo.missing("Be Vietnam Pro", "Tâm nhĩ → ≥")    # characters the face lacks: ['→', '≥']
    fontinfo.VIETNAMESE                                    # every Vietnamese letter, NFC, both cases
"""
from __future__ import annotations

import os
import unicodedata
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

from fontTools.ttLib import TTCollection, TTFont

FONT_DIRS = [Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts",
             Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "Windows" / "Fonts"]

# Fonts present on every Windows + Office machine: PowerPoint does not need to embed them.
SYSTEM_FACES = {"Arial", "Calibri", "Calibri Light", "Cambria", "Candara", "Consolas", "Constantia", "Corbel",
                "Courier New", "Georgia", "Segoe UI", "Segoe UI Light", "Segoe UI Semibold", "Segoe UI Symbol",
                "Tahoma", "Times New Roman", "Trebuchet MS", "Verdana", "Cascadia Code", "Cascadia Mono",
                "Aptos", "Aptos Display", "Symbol", "Wingdings"}


def _vietnamese() -> str:
    vowels = "aăâeêioôơuưy"
    marks = ["", "\u0300", "\u0301", "\u0309", "\u0303", "\u0323"]  # none, huyền, sắc, hỏi, ngã, nặng
    out = set("đĐ")
    for v in vowels:
        for m in marks:
            for c in (v, v.upper()):
                out.add(unicodedata.normalize("NFC", c + m))
    return "".join(sorted(out))


VIETNAMESE = _vietnamese()  # 134 letters


@dataclass
class FaceInfo:
    path: Path
    index: int            # face number inside a .ttc, else 0
    family: str           # name ID 1: the name PowerPoint shows
    style: str            # name ID 2: Regular, Bold, Italic, Bold Italic
    full: str             # name ID 4
    fstype: int           # OS/2 fsType: 0 installable, 4 preview & print, 8 editable, bit 1 (2) = restricted
    variable: bool        # has an fvar table
    _cmap: set = field(default=None, repr=False)

    @property
    def embeddable(self) -> bool:
        """PowerPoint can embed it (not 'restricted licence'; bit 9 'bitmap only' also blocks outline embedding)."""
        return not (self.fstype & 0x0002) and not (self.fstype & 0x0200)

    @property
    def cmap(self) -> set:
        if self._cmap is None:
            f = _open(self.path, self.index)
            self._cmap = set(f.getBestCmap() or {})
            f.close()
        return self._cmap


def _open(path: Path, index: int = 0) -> TTFont:
    return TTFont(path, fontNumber=index, lazy=True) if path.suffix.lower() in (".ttc", ".otc") else \
        TTFont(path, lazy=True)


def _name(f: TTFont, nid: int) -> str:
    rec = f["name"].getDebugName(nid)
    return rec or ""


@lru_cache(maxsize=1)
def faces() -> tuple[FaceInfo, ...]:
    """Every installed TrueType/OpenType face (machine and user font folders)."""
    out = []
    for d in FONT_DIRS:
        if not d.is_dir():
            continue
        for p in sorted(d.iterdir()):
            ext = p.suffix.lower()
            if ext not in (".ttf", ".otf", ".ttc", ".otc"):
                continue
            try:
                n = len(TTCollection(p, lazy=True).fonts) if ext in (".ttc", ".otc") else 1
            except Exception:  # noqa: BLE001  (a damaged or non-standard font file: skip it)
                continue
            for i in range(n):
                try:
                    f = _open(p, i)
                    os2 = f["OS/2"] if "OS/2" in f else None
                    out.append(FaceInfo(p, i, _name(f, 1), _name(f, 2), _name(f, 4),
                                        int(os2.fsType) if os2 is not None else 0, "fvar" in f))
                    f.close()
                except Exception:  # noqa: BLE001
                    continue
    return tuple(out)


def find(family: str, bold: bool = False, italic: bool = False) -> FaceInfo | None:
    """The face PowerPoint uses for a run in `family` with these flags (exact name, case-insensitive)."""
    want = {(False, False): "regular", (True, False): "bold", (False, True): "italic",
            (True, True): "bold italic"}[(bold, italic)]
    fam = family.casefold()
    hits = [f for f in faces() if f.family.casefold() == fam]
    for f in hits:
        if f.style.casefold() == want:
            return f
    if not bold and not italic:
        for f in hits:  # a single-style family that calls its regular face "Book", "Normal", ...
            if f.style.casefold() not in ("bold", "italic", "bold italic"):
                return f
        for f in faces():  # a face whose name ID 2 is not R/B/I/BI ("Barlow" + "ExtraBold"): try its full name
            if f.full.casefold() == fam:
                return f
    return None


RIBBI = {"regular", "bold", "italic", "bold italic"}


def odd_style(face: FaceInfo) -> bool:
    """name ID 2 is not Regular/Bold/Italic/Bold Italic: PowerPoint may list it under another name or not at all."""
    return face.style.casefold() not in RIBBI


def missing(family: str, chars: str, bold: bool = False, italic: bool = False) -> list[str] | None:
    """Characters of `chars` the face lacks (controls and spaces ignored); None if the face is not installed."""
    f = find(family, bold, italic)
    if f is None:
        return None
    cmap = f.cmap
    return sorted({c for c in chars if c not in "\r\n\t\v\u000b" and ord(c) not in cmap})


def is_system(family: str) -> bool:
    return family in SYSTEM_FACES
