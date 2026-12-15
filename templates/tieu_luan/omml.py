# -*- coding: utf-8 -*-
"""Tiny OMML (Word equation) builder used by build_essay.py.

numbered(parts, n) gives a display equation with its number right-aligned, the same XML Word
writes for "equation#(n)" (an m:eqArr holding the formula, then '#', then the number).
"""
from xml.sax.saxutils import escape

M = ('xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math" '
     'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"')


def r(text, plain=False, normal=False):
    """One math run. plain: upright symbol (TopK, T); normal: ordinary text, no math spacing (0,913)."""
    props = '<m:rPr><m:nor/></m:rPr>' if normal else ('<m:rPr><m:sty m:val="p"/></m:rPr>' if plain else "")
    return (f'<m:r>{props}<w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr>'
            f'<m:t xml:space="preserve">{escape(text)}</m:t></m:r>')


def sub(base, s):
    return f"<m:sSub><m:e>{base}</m:e><m:sub>{s}</m:sub></m:sSub>"


def subsup(base, s, p):
    return f"<m:sSubSup><m:e>{base}</m:e><m:sub>{s}</m:sub><m:sup>{p}</m:sup></m:sSubSup>"


def frac(num, den):
    return f"<m:f><m:num>{num}</m:num><m:den>{den}</m:den></m:f>"


def limlow(base, low):
    return f"<m:limLow><m:e>{base}</m:e><m:lim>{low}</m:lim></m:limLow>"


def numbered(parts, number):
    inner = "".join(parts) + r(f"#({number})")
    return (f'<m:oMathPara {M}><m:oMath><m:eqArr><m:eqArrPr><m:maxDist m:val="1"/></m:eqArrPr>'
            f'<m:e>{inner}</m:e></m:eqArr></m:oMath></m:oMathPara>')
