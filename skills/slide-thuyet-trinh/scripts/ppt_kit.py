"""ppt_kit: build a real PowerPoint deck (.pptx) through COM, for Vietnamese text, with Morph, 3-D models, native
charts, code panels and a clean finished file. It has no look of its own: every colour, face and size comes from the
Theme the deck script defines, so each deck can be designed for its own topic.

Grew out of two defence decks (App and Machine Learning courses, PTIT, 11/2026) whose lecturer-facing quality was
checked slide by slide; the measurements and workarounds below were found there, on PowerPoint 365 for Windows.

    import ppt_kit as K
    theme = K.Theme(colours={...}, styles=K.type_scale(...), strong={...})
    with K.Deck(theme, author="Nhóm ...") as deck:           # PowerPoint runs hidden; your open files are untouched
        s = deck.slide("01 · Bài toán")                       # blank slide, Morph transition, framed in finish()
        y, head = K.title(s, "Một câu tiêu đề", overline="Phần 1 · Tên")
        body = K.text(s, K.col(0), y + 30, K.span(6), "Chữ có **nhấn** và ==màu nhấn==.")
        K.build(s, [(0.0, head, "fade"), (0.15, body, "rise")])
        K.notes(s, "Mở đầu · Tên · 30 giây", "Lời nói ...", "báo cáo §1.1")
        deck.finish(frame=my_frame)                           # your frame function draws counters, corner labels
        deck.qa()                                             # overflow, line breaks, glyph fallback, fonts
        deck.save(out / "Deck.pptx", title="...", subject="...")
        deck.export(out)                                      # PDF, png/slide_NN.png 1920x1080, contact_sheet.png
    # leaving the with-block closes PowerPoint (only if it was not already running) and finalizes the file

Coordinates are points on the slide (960 x 540 by default). A text's y is where its first line's capitals start
(Vietnamese marks rise above it), so text lines up with rules, images and discs by its cap height, not by an
invisible box. Inline markup in every text: **strong**, ==accent==, [[placeholder]] (shown "[placeholder]" in the
warn colour), ‹sub› (subscript), "\\n" new paragraph, "\\v" line break inside a paragraph.

Shapes whose names start with "!!" are what Morph pairs across slides (same name on two consecutive slides = the
same object moving); build()/on_click() never give them an entrance effect, Morph brings them in.
"""
from __future__ import annotations

import re
import shutil
import tempfile
import time
import unicodedata
import zipfile
from dataclasses import dataclass, field, replace
from pathlib import Path

import numpy as np
import psutil
import win32com.client as win32
from PIL import Image

import com_retry
import fontinfo

# Early binding for the Office library too, so TextRange2 has GetCharacters(start, length) and typed fonts.
win32.gencache.EnsureModule("{2DF8D04C-5BFA-101B-BDE5-00AA0044DE52}", 0, 2, 8)

NBSP = " "

# ================================================================ theme
@dataclass(frozen=True)
class Style:
    font: str
    size: float
    colour: str
    tracking: float = 0.0
    line: float = 1.2      # line pitch in em (exact spacing)
    caps: bool = False
    bold: bool = False     # the Bold flag, for families whose bold is not a face of its own (Aptos Narrow, Arial)

    @property
    def pitch(self) -> float:
        return self.size * self.line


# Vietnamese pairs that must not be split across two lines (their space becomes a no-break space). General words of
# a student talk only: add your topic's own terms with Theme(keep_together=K.VN_PAIRS + (...)).
VN_PAIRS = (
    "màn hình", "ảnh chụp", "nghiên cứu", "ứng dụng", "điện thoại", "máy tính", "máy thật", "thí nghiệm",
    "thực nghiệm", "giao diện", "chế độ", "riêng tư", "dữ liệu", "cơ sở dữ liệu", "kết quả", "mô hình", "học máy",
    "phát hiện", "chỉnh sửa", "rà soát", "so sánh", "tổng quan", "kiến trúc", "trình bày", "đóng góp", "thành viên",
    "nhóm trưởng", "giảng viên", "sinh viên", "phụ trách", "con số", "người xem", "người dùng", "thiết bị", "di động",
    "lắng nghe", "cảm ơn", "thời gian", "vấn đáp", "câu hỏi", "đánh số", "của mình", "không chỉ", "hiển thị",
    "kiểm thử", "kiểm tra", "huấn luyện", "kiểm định", "tăng cường", "hiệu chuẩn", "bằng chứng", "giả thuyết",
    "đặc trưng", "công thức", "độ rộng", "tham số", "khoảng cách", "bác bỏ", "ủng hộ", "lấy mẫu", "hệ thống",
    "chức năng", "đề tài", "mục tiêu", "phương pháp", "đánh giá", "độ chính xác", "bài toán", "giải pháp",
    "triển khai", "máy chủ", "mã nguồn", "thuật toán", "tài liệu", "báo cáo", "hạn chế", "hướng phát triển",
)
# A number keeps its unit on the same line ("20 phút", "4 GB", "95 %").
VN_UNITS = ("phút", "giây", "giờ", "ngày", "tuần", "tháng", "năm", "lần", "lượt", "bước", "vòng", "đợt", "ca", "lát",
            "khối", "hạt", "người", "phần", "màn", "trang", "slide", "dòng", "điểm", "mẫu", "ảnh", "lớp", "test",
            "triệu", "nghìn", "tỷ", "đồng", "voxel", "px", "dp", "pt", "ms", "MB", "GB", "KB", "W", "%", "tham")

# Where PowerPoint draws the first line's capitals inside a box with exact line spacing, in em of the font size,
# as a function of L = pitch / size: the cap top lies size * offset(L) below the box top and capitals are `cap` em
# tall. It depends on the face only, not on the size, but it is not smooth: PowerPoint switches how it places the
# first line at a face-dependent L (between 1.20 and 1.25 for Be Vietnam Pro and Plus Jakarta Sans, between 1.30
# and 1.35 for Source Sans 3; past it the baseline sits at 0.75 of the pitch). So the metrics are a measured table,
# interpolated between its points; keep your styles' line factors on the 0.05 grid of the table.
# The default below is Be Vietnam Pro (all weights measured alike). For another face run do_chu.py "Face" and pass
# what it prints: Theme(metrics={"Face": FaceMetrics(cap=..., table={...})}).
@dataclass(frozen=True)
class FaceMetrics:
    cap: float     # cap height in em
    table: dict    # L -> cap top below the box top, in em

    def offset(self, L: float) -> float:
        ks = sorted(self.table)
        if L <= ks[0]:  # below the table: the change is all above the text
            return self.table[ks[0]] + (L - ks[0])
        if L >= ks[-1]:  # above it: the baseline keeps 0.75 of the pitch
            return self.table[ks[-1]] + 0.75 * (L - ks[-1])
        for a, b in zip(ks, ks[1:]):
            if a <= L <= b:
                t = (L - a) / (b - a)
                return self.table[a] + t * (self.table[b] - self.table[a])
        return self.table[ks[-1]]


# Be Vietnam Pro, measured 22/11/2026 with do_chu.py on PowerPoint 365 (16.0.20625): Light, Regular, SemiBold and
# ExtraBold gave the same table; worst error with it 0.6 pt over 17-80 pt.
DEFAULT_METRICS = FaceMetrics(cap=0.7406, table={
    1.0: 0.0094, 1.05: 0.0594, 1.1: 0.1094, 1.15: 0.1594, 1.2: 0.2094, 1.25: 0.1969, 1.3: 0.2344, 1.35: 0.2719,
    1.4: 0.3094, 1.45: 0.3469, 1.5: 0.3844, 1.55: 0.4219, 1.6: 0.4594})

REQUIRED_STYLES = ("title", "overline", "body", "small", "label", "big", "caption", "code", "corner", "divider")
REQUIRED_COLOURS = ("bg", "t1", "t2", "t3", "accent", "hair", "surface", "raised", "warn",
                    "kw", "str", "num", "comment", "fn_name", "plain", "lineno")
# Syntax colours that read well on a dark surface / a light surface; merge one into Theme.colours.
SYNTAX_DARK = {"kw": "c792ea", "str": "9ece6a", "num": "f0a868", "comment": "6b7380", "fn_name": "5aa2ff",
               "plain": "d6dbe2", "lineno": "4a5160"}
SYNTAX_LIGHT = {"kw": "8250df", "str": "0a7a3e", "num": "b35900", "comment": "6e7781", "fn_name": "0b5cad",
                "plain": "1f2328", "lineno": "9aa1a9"}


@dataclass
class Theme:
    """Everything the kit needs to know about one deck's look.

    colours   token -> "rrggbb". Needs REQUIRED_COLOURS; add your own (e.g. "glow", "live", series colours).
    styles    role -> Style. Needs REQUIRED_STYLES (type_scale() makes a full set); "cover" and "lead" are usual.
    strong    base face -> face used for **strong** inside it (e.g. {"Be Vietnam Pro": "Be Vietnam Pro Medium"});
              a face not listed keeps its font and only takes strong_colour.
    metrics   face -> FaceMetrics printed by do_chu.py, for every face that is not Be Vietnam Pro.
    """
    colours: dict
    styles: dict
    strong: dict = field(default_factory=dict)
    strong_colour: str = "t1"
    strong_bold: bool = False            # **strong** sets the Bold flag (families with only regular + bold)
    code_font: str = "Consolas"
    code_advance: float = 0.5498        # advance width of one code character in em (Consolas)
    major_font: str = ""                 # the presentation theme's heading / body fonts (defaults: title, body)
    minor_font: str = ""
    width: float = 960
    height: float = 540
    margin_x: float = 56
    margin_top: float = 44
    margin_bottom: float = 40
    columns: int = 12
    gutter: float = 16
    keep_together: tuple = VN_PAIRS
    units: tuple = VN_UNITS
    metrics: dict = field(default_factory=dict)
    language_id: int = 1066              # Vietnamese (spell check, line breaking)

    def __post_init__(self):
        miss_s = [s for s in REQUIRED_STYLES if s not in self.styles]
        miss_c = [c for c in REQUIRED_COLOURS if c not in self.colours]
        if miss_s or miss_c:
            raise ValueError(f"Theme is missing styles {miss_s} and colours {miss_c} "
                             "(type_scale() gives every style; SYNTAX_DARK / SYNTAX_LIGHT give the code colours)")
        for k, v in self.colours.items():
            if not re.fullmatch(r"#?[0-9a-fA-F]{6}", v):
                raise ValueError(f"colour {k!r} = {v!r} is not rrggbb")
        self.major_font = self.major_font or self.styles["title"].font
        self.minor_font = self.minor_font or self.styles["body"].font
        self.col_w = (self.width - 2 * self.margin_x - (self.columns - 1) * self.gutter) / self.columns
        self._keep_re = re.compile(r"(?<!\w)(" + "|".join(re.escape(k) for k in sorted(self.keep_together, key=len,
                                   reverse=True)) + r")(?!\w)", re.IGNORECASE) if self.keep_together else None
        self._unit_re = re.compile(r"(?<![\w,.])(\d[\d.,]*) (" + "|".join(re.escape(u) for u in self.units)
                                   + r")(?!\w)", re.IGNORECASE) if self.units else None

    @property
    def right(self) -> float:
        return self.width - self.margin_x

    def faces(self) -> set:
        """Every face the theme names (for the font checks)."""
        out = {st.font for st in self.styles.values()} | set(self.strong.values()) | {self.code_font}
        return out | {self.major_font, self.minor_font}


def type_scale(*, light, regular, medium, semibold, xbold, code="Consolas", scale=1.0):
    """A full set of styles with the sizes of the 2026 decks (checked on a classroom projector at 960 x 540 pt):
    cover 56, divider 40, title 30, lead 20, body 17, label 15, small 13, caption 12, overline 10.5, corner 9,
    big number 72, code 13. scale multiplies every size. Colours are the tokens t1 / t2 / t3 / accent."""
    def s(font, size, colour, tracking=0.0, line=1.2, caps=False):
        return Style(font, round(size * scale, 2), colour, tracking, line, caps)
    return {
        "cover": s(xbold, 56, "t1", -1.5, 1.1),
        "divider": s(semibold, 40, "t1", -0.8, 1.15),
        "title": s(semibold, 30, "t1", -0.5, 1.15),
        "overline": s(semibold, 10.5, "accent", 2.5, 1.3, caps=True),
        "lead": s(regular, 20, "t2", 0, 1.3),
        "body": s(regular, 17, "t2", 0, 1.3),
        "small": s(regular, 13, "t2", 0, 1.35),
        "label": s(medium, 15, "t1", 0, 1.25),
        "big": s(light, 72, "t1", -2, 1.1),
        "caption": s(regular, 12, "t3", 0, 1.3),
        "corner": s(medium, 9, "t3", 1.5, 1.25, caps=True),
        "code": s(code, 13, "plain", 0, 1.35),
    }


_T: Theme | None = None


def use(theme: Theme) -> Theme:
    """Make theme the current one (Deck() does this)."""
    global _T
    _T = theme
    return theme


def T() -> Theme:
    if _T is None:
        raise RuntimeError("no theme: create a Deck(theme, ...) or call ppt_kit.use(theme) first")
    return _T


def col(i: float) -> float:
    """Left edge of grid column i (0 .. columns-1)."""
    t = T()
    return t.margin_x + i * (t.col_w + t.gutter)


def span(n: float) -> float:
    """Width of n grid columns including the gutters between them."""
    t = T()
    return n * t.col_w + (n - 1) * t.gutter


def hexof(colour: str) -> str:
    return T().colours.get(colour, colour).lstrip("#")


def bgr(colour: str) -> int:
    """Token name or rrggbb -> the BGR integer COM wants."""
    h = hexof(colour)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", h):
        raise ValueError(f"unknown colour token {colour!r}")
    return int(h[0:2], 16) | int(h[2:4], 16) << 8 | int(h[4:6], 16) << 16


def contrast(c1: str, c2: str) -> float:
    """WCAG contrast ratio of two colours (tokens or rrggbb): 1 (none) .. 21 (black on white)."""
    def lum(c):
        h = hexof(c)
        ch = [int(h[k:k + 2], 16) / 255 for k in (0, 2, 4)]
        ch = [v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4 for v in ch]
        return 0.2126 * ch[0] + 0.7152 * ch[1] + 0.0722 * ch[2]
    a, b = sorted((lum(c1), lum(c2)), reverse=True)
    return (a + 0.05) / (b + 0.05)


# A projector in a lit classroom loses much of the contrast a monitor shows: aim well above the web minimums.
CONTRAST_MIN = {"t1": 10.0, "t2": 7.0, "t3": 4.5, "accent": 4.5}


def contrast_report(theme: Theme | None = None) -> list:
    """Contrast of the text tokens on bg, with a warning where one is below CONTRAST_MIN. Returns warnings."""
    t = theme or T()
    if theme is not None:
        use(theme)
    out = []
    for tok, need in CONTRAST_MIN.items():
        r = contrast(tok, "bg")
        flag = "" if r >= need else f"  << below {need}: too faint on a projector"
        print(f"   contrast {tok:7s} on bg: {r:5.1f}{flag}")
        if flag:
            out.append(f"{tok} on bg is {r:.1f}, want >= {need}")
    return out


def style(name: str, **over) -> Style:
    st = T().styles[name]
    return replace(st, **{k: v for k, v in over.items() if v is not None})


def metrics_of(font: str) -> FaceMetrics:
    return T().metrics.get(font, DEFAULT_METRICS)


def cap_offset(st: Style) -> float:
    """Distance from a text box's top to its first line's cap top."""
    return st.size * metrics_of(st.font).offset(st.line)


def cap_height(st: Style) -> float:
    return metrics_of(st.font).cap * st.size


# ================================================================ text
MARKUP = re.compile(r"\*\*(.+?)\*\*|==(.+?)==|\[\[(.+?)\]\]|‹(.+?)›")
KINDS = ("strong", "accent", "placeholder", "sub")


def _parse(content: str, caps: bool, nbsp: bool):
    """Markup -> (plain text with \\r paragraphs, [(start, length, kind)])."""
    content = unicodedata.normalize("NFC", content)
    plain, spans, pos = [], [], 0
    for m in MARKUP.finditer(content):
        plain.append(content[pos:m.start()])
        k = [g is not None for g in m.groups()].index(True)
        kind, inner = KINDS[k], m.groups()[k]
        if kind == "placeholder":
            inner = f"[{inner}]"
        start = sum(len(p) for p in plain)
        spans.append((start, len(inner), kind))
        plain.append(inner)
        pos = m.end()
    plain.append(content[pos:])
    s = "".join(plain)
    if caps:
        s = s.upper()
    if nbsp:  # no split pairs, numbers kept with their unit, no single word alone on a paragraph's last line
        t = T()
        if t._keep_re:
            s = t._keep_re.sub(lambda m: m.group().replace(" ", NBSP), s)
        if t._unit_re:
            s = t._unit_re.sub(lambda m: m.group(1) + NBSP + m.group(2), s)
        paras = s.split("\n")
        for k, p in enumerate(paras):
            words = p.split(" ")
            if len(words) >= 4 and len(words[-1]) <= 12:
                cut = p.rfind(" ")
                paras[k] = p[:cut] + NBSP + p[cut + 1:]
        s = "\n".join(paras)
    return s.replace("\n", "\r"), spans


def text(slide, x, y, w, content, style_name="body", *, colour=None, size=None, font=None, align="left", gap=0.0,
         name=None, nbsp=True, line=None, tracking=None, caps=None, bold=None):
    """A text box whose first cap top sits at y; its height is fitted to the text. Returns the shape.
    nbsp=False for labels, codes and single lines that must keep every space breakable. caps overrides the style's
    upper-casing (caps=False for a file path in the corner style: paths are case-sensitive); bold its Bold flag."""
    st = style(style_name, colour=colour, size=size, font=font, line=line, tracking=tracking, caps=caps, bold=bold)
    t = T()
    tb = slide.Shapes.AddTextbox(1, x, y - cap_offset(st), w, st.pitch)
    tf = tb.TextFrame2
    tf.MarginLeft = tf.MarginRight = tf.MarginTop = tf.MarginBottom = 0
    tf.WordWrap, tf.AutoSize, tf.VerticalAnchor = -1, 0, 1
    plain, spans = _parse(content, st.caps, nbsp)
    r = tf.TextRange
    r.Text = plain
    r.LanguageID = t.language_id
    f = r.Font
    f.Name, f.Size, f.Bold, f.Italic, f.Spacing = st.font, st.size, -1 if st.bold else 0, 0, st.tracking
    f.Fill.ForeColor.RGB = bgr(st.colour)
    pf = r.ParagraphFormat
    pf.Alignment = {"left": 1, "center": 2, "right": 3, "justify": 4}[align]
    pf.LineRuleWithin, pf.SpaceWithin = 0, st.pitch
    pf.SpaceBefore, pf.SpaceAfter = 0, gap
    pf.FirstLineIndent = pf.LeftIndent = 0
    for start, length, kind in spans:
        rr = r.GetCharacters(start + 1, length)
        if kind == "strong":
            rr.Font.Name = t.strong.get(st.font, st.font)
            rr.Font.Fill.ForeColor.RGB = bgr(t.strong_colour)
            if t.strong_bold:
                rr.Font.Bold = -1
        elif kind == "accent":
            rr.Font.Fill.ForeColor.RGB = bgr("accent")
        elif kind == "placeholder":
            rr.Font.Fill.ForeColor.RGB = bgr("warn")
        else:
            rr.Font.Subscript = -1
    tb.Height = max(st.pitch, r.BoundHeight)
    if name:
        tb.Name = name
    return tb


def lines_of(shape, style_name="body", size=None) -> int:
    st = style(style_name, size=size)
    return max(1, round(shape.TextFrame2.TextRange.BoundHeight / st.pitch))


def baseline(shape, style_name="body", size=None, line=None) -> float:
    """y of the last line's baseline of a text() shape, for stacking the next element under it."""
    st = style(style_name, size=size, line=line)
    n = max(1, round(shape.TextFrame2.TextRange.BoundHeight / st.pitch))
    return shape.Top + cap_offset(st) + cap_height(st) + (n - 1) * st.pitch


def title(slide, words, overline=None, *, x=None, y=64, w=None, style_name="title", name=None, overline_name=None,
          gap=28):
    """Overline (small caps line above) + slide title. Returns (title's last baseline, [overline, title])."""
    x = col(0) if x is None else x
    w = span(8) if w is None else w
    shapes = []
    if overline:
        shapes.append(text(slide, x, y, w, overline, "overline", nbsp=False, name=overline_name))
        y += gap
    t = text(slide, x, y, w, words, style_name, name=name)
    shapes.append(t)
    return baseline(t, style_name), shapes


# ================================================================ shapes
def _line_style(ln, colour, weight, transparency=0.0, dash=None):
    ln.ForeColor.RGB = bgr(colour)
    ln.Weight = weight
    ln.Transparency = transparency
    if dash:
        ln.DashStyle = dash  # 4 = dash, 3 = round dot, 7 = long dash


def rect(slide, x, y, w, h, fill=None, line=None, weight=1.0, radius=0.0, name=None, transparency=0.0):
    shp = slide.Shapes.AddShape(5 if radius else 1, x, y, w, h)
    if radius:
        shp.Adjustments.SetItem(1, min(0.5, radius / min(w, h)))
    if fill:
        shp.Fill.Visible = -1
        shp.Fill.Solid()
        shp.Fill.ForeColor.RGB = bgr(fill)
        shp.Fill.Transparency = transparency
    else:
        shp.Fill.Visible = 0
    if line:
        shp.Line.Visible = -1
        _line_style(shp.Line, line, weight)
    else:
        shp.Line.Visible = 0
    shp.Shadow.Visible = 0
    if name:
        shp.Name = name
    return shp


def disc(slide, cx, cy, d, fill="accent", line=None, weight=1.0, name=None):
    shp = slide.Shapes.AddShape(9, cx - d / 2, cy - d / 2, d, d)
    shp.Shadow.Visible = 0
    shp.Fill.Solid()
    shp.Fill.ForeColor.RGB = bgr(fill)
    if line:
        _line_style(shp.Line, line, weight)
    else:
        shp.Line.Visible = 0
    if name:
        shp.Name = name
    return shp


def hairline(slide, x1, y1, x2, y2, colour="hair", weight=1.0, name=None, arrow=None, transparency=0.0, dash=None):
    """A straight rule. arrow: None, "end", "start" or "both" (small triangles)."""
    ln = slide.Shapes.AddLine(x1, y1, x2, y2)
    _line_style(ln.Line, colour, weight, transparency, dash)
    if arrow in ("end", "both"):
        ln.Line.EndArrowheadStyle, ln.Line.EndArrowheadLength, ln.Line.EndArrowheadWidth = 2, 2, 2
    if arrow in ("start", "both"):
        ln.Line.BeginArrowheadStyle, ln.Line.BeginArrowheadLength, ln.Line.BeginArrowheadWidth = 2, 2, 2
    if name:
        ln.Name = name
    return ln


def polyline(slide, points, colour="t3", weight=1.0, transparency=0.0, name=None, dash=None, arrow=None):
    fb = slide.Shapes.BuildFreeform(0, *points[0])
    for p in points[1:]:
        fb.AddNodes(0, 0, *p)  # msoSegmentLine, msoEditingAuto
    shp = fb.ConvertToShape()
    shp.Fill.Visible = 0
    _line_style(shp.Line, colour, weight, transparency, dash)
    if arrow in ("end", "both"):
        shp.Line.EndArrowheadStyle, shp.Line.EndArrowheadLength, shp.Line.EndArrowheadWidth = 2, 2, 2
    if name:
        shp.Name = name
    return shp


def area(slide, points, fill, transparency=0.0, name=None):
    """A filled polygon without outline (bands, wedges, highlights)."""
    fb = slide.Shapes.BuildFreeform(0, *points[0])
    for p in list(points[1:]) + [points[0]]:
        fb.AddNodes(0, 0, *p)
    shp = fb.ConvertToShape()
    shp.Fill.Visible = -1
    shp.Fill.Solid()
    shp.Fill.ForeColor.RGB = bgr(fill)
    shp.Fill.Transparency = transparency
    shp.Line.Visible = 0
    if name:
        shp.Name = name
    return shp


def picture(slide, path, x, y, w=None, h=None, name=None):
    """An image; give w or h (or neither: 96 dpi size) and the other follows its aspect ratio."""
    with Image.open(path) as im:
        iw, ih = im.size
    if w is None and h is None:
        w, h = iw * 0.75, ih * 0.75
    elif w is None:
        w = h * iw / ih
    elif h is None:
        h = w * ih / iw
    pic = slide.Shapes.AddPicture(str(path), False, True, x, y, w, h)
    if name:
        pic.Name = name
    return pic


def group(slide, shapes, name=None):
    g = slide.Shapes.Range([s.Name for s in shapes]).Group()
    if name:
        g.Name = name
    return g


def bundle(slide, shapes):
    """Several marks as one group so they are one effect in the animation pane (skips "!!" shapes)."""
    shapes = [x for x in shapes if not x.Name.startswith("!!")]
    return group(slide, shapes) if len(shapes) > 1 else shapes[0]


def glow_png(colour="accent", core=0.22, size=1024) -> Path:
    """A radial glow PNG: colour at `core` alpha in the middle, exactly 0 at the edge, dithered so the long shallow
    ramp does not band on a projector. Cached in %TEMP%/ppt_kit."""
    h = hexof(colour)
    out = Path(tempfile.gettempdir()) / "ppt_kit" / f"glow_{h}_{core:.3f}_{size}.png"
    if out.exists():
        return out
    out.parent.mkdir(parents=True, exist_ok=True)
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float64)
    r = np.hypot(xx - (size - 1) / 2, yy - (size - 1) / 2) / (size / 2)
    falloff = np.clip(1 - r ** 2, 0, 1) ** 2.6
    alpha = 255 * core * falloff + np.random.default_rng(7).uniform(-0.5, 0.5, r.shape)
    rgba = np.zeros((size, size, 4), np.uint8)
    rgba[..., :3] = [int(h[k:k + 2], 16) for k in (0, 2, 4)]
    rgba[..., 3] = np.clip(np.round(alpha), 0, 255).astype(np.uint8)
    Image.fromarray(rgba, "RGBA").save(out, optimize=True)
    return out


def glow(slide, cx, cy, d, colour="accent", core=0.22, name="!!glow"):
    """The one soft glow of a hero slide, centred on (cx, cy). One per slide at most."""
    return picture(slide, glow_png(colour, core), cx - d / 2, cy - d / 2, d, d, name=name)


# ================================================================ 3-D model
def model3d(slide, glb, x, y, w, h, rot=(0, 0, 0), *, name="!!model", spin=False):
    """A 3-D model (.glb), turned to rot = (RotationX, RotationY, RotationZ) and scaled to sit inside the box
    (x, y, w, h), centred. PowerPoint keeps Model3D.AutoFit on: every rotation re-fits the frame around the model,
    keeping its centre and scale, so the kit rotates first, then scales the (aspect-locked) frame. spin=True fits it
    for a whole turn about its y axis (for a Turntable), not only for this pose."""
    m = slide.Shapes.Add3DModel(str(glb), False, True, x, y, w, h)
    md = m.Model3D
    md.RotationX, md.RotationY, md.RotationZ = rot
    fw, fh = m.Width, m.Height
    need_w, need_h = fw, fh
    if spin:
        for a in range(0, 360, 15):
            md.RotationY = rot[1] + a
            need_w, need_h = max(need_w, m.Width), max(need_h, m.Height)
        md.RotationY = rot[1]
    m.LockAspectRatio = -1
    k = min(w / need_w, h / need_h)
    m.Width = fw * k
    m.Left, m.Top = x + (w - m.Width) / 2, y + (h - m.Height) / 2
    m.Name = name
    return m


# ================================================================ phone (or any portrait screenshot in a frame)
@dataclass
class Phone:
    body: object
    screen: object
    sx: float
    sy: float
    sw: float
    sh: float
    px: tuple

    def at(self, px, py):
        """Slide point of a pixel of the screenshot."""
        return self.sx + px * self.sw / self.px[0], self.sy + py * self.sh / self.px[1]

    @property
    def shapes(self):
        return [self.body, self.screen]


def phone_width(height, image_size=(1080, 2340), bezel=0.012):
    b = height * bezel
    return (height - 2 * b) * image_size[0] / image_size[1] + 2 * b


def phone(slide, image, x, y, height, *, name="phone", shadow=True, body="surface", border="hair", radius=0.11,
          bezel=0.012):
    """A drawn phone with a real screenshot; (x, y) is its top-left corner. Shapes are named "!!<name>" and
    "!!<name>_screen" so Morph can move a phone from slide to slide. Use Phone.at(px, py) to point at a pixel."""
    with Image.open(image) as im:
        size = im.size
    b = height * bezel
    sh = height - 2 * b
    sw = sh * size[0] / size[1]
    bw = sw + 2 * b
    frame = rect(slide, x, y, bw, height, fill=body, line=border, weight=1, radius=radius * bw, name=f"!!{name}")
    if shadow:
        s = frame.Shadow
        s.Visible = -1
        s.Style = 2  # outer
        s.ForeColor.RGB = 0
        s.Transparency, s.Blur, s.OffsetX, s.OffsetY, s.Size = 0.45, 28, 0, 8, 100
    scr = slide.Shapes.AddShape(5, x + b, y + b, sw, sh)
    scr.Adjustments.SetItem(1, (radius * bw - b) / sw)
    scr.Line.Visible = 0
    scr.Shadow.Visible = 0
    scr.Fill.UserPicture(str(image))
    scr.Name = f"!!{name}_screen"
    return Phone(frame, scr, x + b, y + b, sw, sh, size)


# ================================================================ callouts, numbers, dividers, chips
def callout(slide, dot, label_x, n, head, line, *, side="right", width=230, via=None, colour="accent"):
    """Dot on a UI element -> 1 pt line -> numbered disc -> head (label style) + one line (small style).
    via: a y to bend at first (a gap between rows of the screenshot), so the line never crosses the app's text.
    Returns its shapes in build order: [line, dot, disc+number, texts]."""
    dx, dy = dot
    vy = dy if via is None else via
    d = 18
    disc_cx = label_x + d / 2 if side == "right" else label_x - d / 2
    edge = disc_cx - d / 2 if side == "right" else disc_cx + d / 2
    if via is None:
        ln = hairline(slide, dx, dy, edge, dy, colour=colour, weight=1)
    else:
        ln = polyline(slide, [(dx, dy), (dx, vy), (edge, vy)], colour=colour, weight=1)
    dt = disc(slide, dx, dy, 5, fill=colour)
    dc = disc(slide, disc_cx, vy, d, fill=colour)
    lab = style("label")
    num_font = style("overline").font  # the strong face of the scale, as the overline uses
    num = text(slide, disc_cx - d / 2, vy - cap_height(style("label", size=10, font=num_font)) / 2, d, str(n),
               "label", size=10, font=num_font, colour="bg", align="center", line=1.2, nbsp=False)
    tx = disc_cx + d / 2 + 10 if side == "right" else disc_cx - d / 2 - 10 - width
    align = "left" if side == "right" else "right"
    t1 = text(slide, tx, vy - cap_height(lab) / 2, width, head, "label", align=align)
    t2 = text(slide, tx, baseline(t1, "label") + 9, width, line, "small", align=align)
    return [ln, dt, group(slide, [dc, num]), group(slide, [t1, t2])]


def phone_callouts(slide, ph: Phone, items, *, t0=0.3, step=0.25, width=230, gap=24):
    """Callouts around a phone, numbered in speaking order. items: (px, py, side, head, line[, bend_py]) in
    screenshot pixels. Returns build steps: dot, then the line wipes out, then disc and words fade in."""
    steps = []
    for k, item in enumerate(items):
        px, py, side, head, words = item[:5]
        lx = ph.body.Left - gap if side == "left" else ph.body.Left + ph.body.Width + gap
        via = ph.at(px, item[5])[1] if len(item) > 5 else None
        c = callout(slide, ph.at(px, py), lx, k + 1, head, words, side=side, width=width, via=via)
        t = t0 + step * k
        steps += [(t, c[1], "fade", 0.2), (t, c[0], "wipe", 0.4, "right" if side == "left" else "left"),
                  (t + 0.25, [c[2], c[3]], "fade")]
    return steps


def big_number(slide, x, y, w, value, label, *, sub=None, align="left", size=None, unit=None):
    """A big Light number (with an optional smaller unit), an overline-style label in t3 and one small line.
    y is the number's cap top. Returns its shapes."""
    st = style("big", size=size)
    content = f"{value}{NBSP}{unit}" if unit else value
    n = text(slide, x, y, w, content, "big", size=size, align=align, nbsp=False)
    if unit:
        r = n.TextFrame2.TextRange.GetCharacters(len(value) + 2, len(unit))
        r.Font.Size, r.Font.Fill.ForeColor.RGB = st.size * 0.45, bgr("t3")
    lab = text(slide, x, y + cap_height(st) + max(18, 0.3 * st.size), w, label, "overline", colour="t3",
               align=align, nbsp=False)
    shapes = [n, lab]
    if sub:
        shapes.append(text(slide, x, baseline(lab, "overline") + 12, w, sub, "small", align=align))
    return shapes


def section_divider(slide, number, overline, head, owner=None, *, x=None, y=300, outline="accent", size=240):
    """Part opener: a giant outlined number, the overline ("PHẦN 2"), a divider-style title and an owner line.
    Returns its shapes (number first)."""
    x = col(0) if x is None else x
    num = text(slide, x - 10, y - 230, span(6), number, "big", size=size, tracking=-8, line=1.0, nbsp=False)
    f = num.TextFrame2.TextRange.Font
    f.Fill.Visible = 0
    f.Line.Visible = -1
    f.Line.ForeColor.RGB = bgr(outline)
    f.Line.Weight = 1.25
    f.Line.Transparency = 0.3
    ov = text(slide, x, y, span(6), overline, "overline", nbsp=False)
    t = text(slide, x, y + 28, span(6), head, "divider")
    shapes = [num, ov, t]
    if owner:
        shapes.append(text(slide, x, baseline(t, "divider") + 30, span(6), owner, "body"))
    return shapes


def chip(slide, x, y, words, tone="accent", *, w_max=300, size=12, align="left", text_colour=None, middle=False,
         pad_y=7):
    """A short verdict or status in its tone colour on a pill tinted with the same colour. Returns (group, height).
    y is the pill's top, or its vertical centre with middle=True (to sit on a table row's centre line).
    Keep the words exactly as the source writes them (the QA can check chips against a list)."""
    pad_x, pitch = 11, size * 1.3
    one_line_h = cap_height(style("label", size=size)) + 2 * pad_y + 1
    if middle:
        y -= one_line_h / 2
    t = text(slide, x + pad_x, y + pad_y, w_max - 2 * pad_x, words, "label", size=size,
             colour=text_colour or tone, nbsp=False, line=1.3)
    r = t.TextFrame2.TextRange
    n = max(1, round(r.BoundHeight / pitch))
    bw = r.BoundWidth + 2 * pad_x + 2
    bh = one_line_h + (n - 1) * pitch
    bx = x if align == "left" else x + w_max - bw
    if align == "right":
        t.Left = bx + pad_x
    box = rect(slide, bx, y, bw, bh, fill=tone, transparency=0.84, line=tone, weight=0.75,
               radius=bh / 2 if n == 1 else 7)
    box.Line.Transparency = 0.35
    box.ZOrder(3)  # just behind its text
    return group(slide, [box, t]), bh


@dataclass
class Table:
    shapes: list
    bottom: float     # y of the last rule
    mids: list        # y of each row's centre line (for chips, ticks or marks placed in the row)
    xs: list          # left edge of each column


def table_rows(slide, x, y, widths, header, rows, *, size=12.5, aligns=None, pitch=None, strong_first=False):
    """A table of thin rows: header in the corner style, hairlines between rows, no boxes. Returns a Table.
    Cells are single lines: shorten the words rather than letting a cell wrap. Give a larger pitch when something
    taller than the text (a chip) sits in a row; the text is centred in the row either way."""
    aligns = aligns or ["left"] * len(widths)
    xs = [float(v) for v in np.cumsum([x] + list(widths[:-1]))]
    shapes = [text(slide, xs[k], y, widths[k] - 10, header[k], "corner", align=aligns[k], nbsp=False)
              for k in range(len(header))]
    yy = y + 16
    pitch = pitch or size * 1.35 + 9
    cap = cap_height(style("small", size=size))
    mids = []
    for row in rows:
        shapes.append(hairline(slide, x, yy, x + sum(widths), yy))
        mid = yy + pitch / 2
        mids.append(mid)
        for k, cell in enumerate(row):
            shapes.append(text(slide, xs[k], mid - cap / 2, widths[k] - 10, cell, "small", size=size,
                               colour="t1" if (k == 0 and strong_first) else "t2", align=aligns[k], nbsp=False))
        yy += pitch
    shapes.append(hairline(slide, x, yy, x + sum(widths), yy))
    return Table(shapes, yy, mids, xs)


# ================================================================ native charts (real shapes: animatable, Morph-able)
class Scale:
    """Data value -> slide coordinate (a = position of lo, b = position of hi). log=True for a log axis."""

    def __init__(self, lo, hi, a, b, log=False):
        self.lo, self.hi, self.a, self.b, self.log = lo, hi, a, b, log

    def __call__(self, v):
        if self.log:
            f = (np.log(v) - np.log(self.lo)) / (np.log(self.hi) - np.log(self.lo))
        else:
            f = (v - self.lo) / (self.hi - self.lo)
        return float(self.a + f * (self.b - self.a))


def mark(slide, kind, cx, cy, colour, d=9.0, hollow=False, name=None):
    """A data point: "disc", "square", "diamond" or "triangle", with a rim in the background colour so overlapping
    marks stay apart. Use a different kind per series as well as a different colour (colour-blind readers)."""
    sid = {"disc": 9, "square": 1, "diamond": 4, "triangle": 7}[kind]
    size = d * {"disc": 1.0, "square": 0.88, "diamond": 1.2, "triangle": 1.15}[kind]
    m = slide.Shapes.AddShape(sid, cx - size / 2, cy - size / 2, size, size)
    m.Shadow.Visible = 0
    m.Fill.Solid()
    m.Fill.ForeColor.RGB = bgr("bg" if hollow else colour)
    m.Line.Visible = -1
    m.Line.ForeColor.RGB = bgr(colour if hollow else "bg")
    m.Line.Weight = 1.5 if hollow else 1.25
    if name:
        m.Name = name
    return m


def series_line(slide, pts, colour, weight=2.0, dash=None, transparency=0.0, name=None):
    return polyline(slide, pts, colour=colour, weight=weight, transparency=transparency, name=name, dash=dash)


def band(slide, upper, lower, colour, transparency=0.84, name=None):
    """A translucent band (confidence interval) between two polylines given left to right."""
    return area(slide, list(upper) + list(reversed(lower)), colour, transparency, name)


def label(slide, x, y, words, colour="t2", size=12, align="left", w=160, font=None, name=None):
    """A chart label whose first line is centred on y; x is its left, centre or right edge per align."""
    if align == "right":
        x -= w
    elif align == "center":
        x -= w / 2
    st = style("caption", size=size, font=font)
    return text(slide, x, y - cap_height(st) / 2, w, words, "caption", colour=colour, size=size, align=align,
                nbsp=False, font=font, name=name)


def series_key(slide, x, y, kind, colour, words, *, size=13, font=None, w=220):
    """A series' marker and name, centred on y. Prefer writing the name next to its line; use keys when the lines
    run together (their end labels would overprint)."""
    m = mark(slide, kind, x + 4.5, y, colour)
    t = label(slide, x + 14, y, words, colour, size, font=font or style("label").font, w=w)
    return [m, t]


def y_axis(slide, sy, ticks, fmt, x0, x1, *, prefix="tick_y", grid=True, w=60, size=12):
    """Hairline grid at the y ticks and tick labels left of the plot. Name the shapes "!!..." (prefix) to keep the
    axis still under Morph between two slides that share it."""
    shapes = []
    for k, v in enumerate(ticks):
        y = sy(v)
        if grid:
            shapes.append(hairline(slide, x0, y, x1, y, colour="hair", weight=0.75,
                                   name=f"{prefix}_grid{k}" if prefix.startswith("!!") else None))
        shapes.append(label(slide, x0 - 10, y, fmt(v), "t3", size, "right", w, name=f"{prefix}{k}"))
    return shapes


def x_axis(slide, sx, y0, ticks, fmt=str, *, title_words=None, prefix="!!x", size=12):
    """Axis rule, tick marks, tick labels and an optional title under the plot. Named for Morph by default."""
    shapes = [hairline(slide, sx.a, y0, sx.b, y0, colour="t3", weight=1, transparency=0.35, name=f"{prefix}_axis")]
    for k, v in enumerate(ticks):
        x = sx(v)
        shapes.append(hairline(slide, x, y0, x, y0 + 4, colour="t3", weight=1, transparency=0.35,
                               name=f"{prefix}_mark{k}"))
        shapes.append(label(slide, x, y0 + 16, fmt(v), "t3", size, "center", 60, name=f"{prefix}_tick{k}"))
    if title_words:
        shapes.append(text(slide, sx.a, y0 + 38, sx.b - sx.a, title_words, "caption", align="center", nbsp=False,
                           name=f"{prefix}_title"))
    return shapes


# ================================================================ code panels (whole source lines, never edited)
JS_KEYWORDS = {"const", "let", "var", "export", "function", "return", "if", "else", "for", "of", "in", "new",
               "import", "from", "default", "true", "false", "null", "undefined", "typeof", "class", "extends",
               "async", "await", "this", "while", "break", "continue", "throw", "try", "catch"}
JS_TOKEN = re.compile(r"(?P<comment>//.*)|(?P<str>'(?:\\.|[^'])*'|\"(?:\\.|[^\"])*\")|(?P<tmpl>`[^`]*`)"
                      r"|(?P<num>\b\d+(?:\.\d+)?\b)|(?P<word>[A-Za-z_$][\w$]*)|(?P<ws>\s+)|(?P<other>.)")
PY_KEYWORDS = {"def", "return", "if", "else", "elif", "for", "in", "is", "not", "and", "or", "None", "True",
               "False", "with", "as", "try", "except", "raise", "yield", "import", "from", "class", "while",
               "lambda", "pass", "async", "await", "global", "assert", "del", "finally", "continue", "break"}
PY_TOKEN = re.compile(r"(?P<comment>#.*)|(?P<str>[rbfuRBFU]{0,2}'(?:\\.|[^'])*'|[rbfuRBFU]{0,2}\"(?:\\.|[^\"])*\")"
                      r"|(?P<num>\b\d+(?:\.\d+)?(?:e-?\d+)?\b)|(?P<word>[A-Za-z_]\w*)|(?P<ws>\s+)|(?P<other>.)")


def js_spans(src: str):
    out = []
    for m in JS_TOKEN.finditer(src):
        kind, tok = m.lastgroup, m.group()
        if kind == "word":
            rest = src[m.end():].lstrip()
            kind = "kw" if tok in JS_KEYWORDS else "fn_name" if rest.startswith("(") else "plain"
        elif kind == "tmpl":  # template literal: string colour, ${ } in keyword colour, names inside plain
            depth = 0
            for part in re.split(r"(\$\{|\})", tok):
                if part == "${":
                    depth = 1
                    out.append((part, "kw"))
                elif part == "}" and depth:
                    depth = 0
                    out.append((part, "kw"))
                else:
                    out.append((part, "plain" if depth else "str"))
            continue
        out.append((tok, {"ws": "plain", "other": "plain"}.get(kind, kind)))
    return out


def py_spans(src: str):
    out = []
    for m in PY_TOKEN.finditer(src):
        kind, tok = m.lastgroup, m.group()
        if kind == "word":
            rest = src[m.end():].lstrip()
            kind = "kw" if tok in PY_KEYWORDS else "fn_name" if rest.startswith("(") else "plain"
        out.append((tok, {"ws": "plain", "other": "plain"}.get(kind, kind)))
    return out


SPANS = {"js": js_spans, "ts": js_spans, "mjs": js_spans, "jsx": js_spans, "tsx": js_spans, "py": py_spans,
         None: lambda s: [(s, "plain")]}


def lines_from_file(path, first, last):
    """Source lines first..last (1-based, inclusive) of a file, exactly as stored."""
    lines = Path(path).read_text(encoding="utf8").splitlines()[first - 1:last]
    if any("\t" in ln for ln in lines):
        raise ValueError(f"{path}:{first}-{last} has tabs: the column maths needs spaces")
    return lines


def lines_from_git(repo, ref, path, first, last):
    """Source lines first..last of <ref>:<path> in a git repository (the version a member committed)."""
    import subprocess
    src = subprocess.run(["git", "-C", str(repo), "show", f"{ref}:{path}"], capture_output=True,
                         check=True).stdout.decode("utf8").splitlines()[first - 1:last]
    if any("\t" in ln for ln in src):
        raise ValueError(f"{ref}:{path}:{first}-{last} has tabs")
    return src


def code_gutter(first, n):
    """Room for the line numbers: wider once they reach three digits."""
    return 42 if first + n - 1 >= 100 else 34


def code_width(lines, size=13, *, first=1, gutter=None, pad=20):
    """The narrowest panel that shows these lines (numbered from first) without a wrap."""
    gutter = gutter or code_gutter(first, len(lines))
    longest = max(len(ln) for ln in lines)
    return int(np.ceil(longest * T().code_advance * size + 2 * pad + gutter + 2))


@dataclass
class Code:
    shapes: list      # panel, header, header rule, line numbers, code text (in that order, missing ones skipped)
    bands: list       # highlight bands and bars (animate them separately, after the code)
    height: float


def code_panel(slide, x, y, w, lines, *, lang="py", first=1, header=None, highlight=(), size=13, pad=20,
               gutter=None):
    """A code card: header (file name), line numbers, syntax colours, highlighted lines. Every row is a whole
    source line: if one is too long for the width at this size it raises instead of wrapping (a wrapped comment
    reads as two lines of code). Use code_width() to size the panel."""
    t = T()
    st = style("code", size=size)
    gutter = gutter or code_gutter(first, len(lines))
    char_w = t.code_advance * size
    code_x = x + pad + gutter
    max_cols = int((x + w - pad - code_x) // char_w)
    longest = max((len(ln) for ln in lines), default=0)
    if longest > max_cols:
        raise ValueError(f"{header or 'code'}: a line has {longest} characters, the panel holds {max_cols} at "
                         f"{size} pt; widen it (code_width) or show fewer/shorter lines")
    head_h = 34 if header else 0
    top = y + head_h + 16
    h = head_h + 16 + len(lines) * st.pitch + 14
    panel = rect(slide, x, y, w, h, fill="surface", line="hair", radius=8)
    shapes, bands = [panel], []
    if header:  # the file name keeps its case (paths are case-sensitive) and grows a little with the code size
        shapes.append(text(slide, x + pad, y + 14, w - 2 * pad, header, "corner", nbsp=False, caps=False,
                           size=max(style("corner").size, round(0.72 * size, 1)), tracking=0.4))
        shapes.append(hairline(slide, x, y + head_h, x + w, y + head_h, colour="hair"))
    for no in highlight:  # drawn after the panel and before the text, so they sit between the two
        r0 = no - first
        bands.append(rect(slide, x + 1, top + r0 * st.pitch - 2, w - 2, st.pitch + 2, fill="raised"))
        bands.append(rect(slide, x + 1, top + r0 * st.pitch - 2, 2, st.pitch + 2, fill="accent"))

    def box(bx, bw, content, align, lang_id):
        tb = slide.Shapes.AddTextbox(1, bx, top - cap_offset(st), bw, max(1, len(lines)) * st.pitch)
        tf = tb.TextFrame2
        tf.MarginLeft = tf.MarginRight = tf.MarginTop = tf.MarginBottom = 0
        tf.AutoSize = 0
        tf.WordWrap = -1 if align == "right" else 0  # never wrapped by PowerPoint
        r = tf.TextRange
        r.Text = content
        r.Font.Name, r.Font.Size, r.Font.Bold, r.Font.Italic = t.code_font, size, 0, 0
        r.ParagraphFormat.LineRuleWithin, r.ParagraphFormat.SpaceWithin = 0, st.pitch
        r.ParagraphFormat.SpaceBefore = r.ParagraphFormat.SpaceAfter = 0
        r.ParagraphFormat.Alignment = {"left": 1, "right": 3}[align]
        r.LanguageID = lang_id
        tb.Left, tb.Width = bx, bw
        tb.Height = max(len(lines) * st.pitch, r.BoundHeight)
        return tb

    nums = box(x + pad - 8, gutter - 12, "\r".join(str(first + k) for k in range(len(lines))), "right", 1033)
    nums.TextFrame2.TextRange.Font.Fill.ForeColor.RGB = bgr("lineno")
    code = box(code_x, x + w - pad - code_x, "\r".join(lines), "left", 1033)
    rng = code.TextFrame2.TextRange
    rng.Font.Fill.ForeColor.RGB = bgr("plain")
    pos = 1
    spans_of = SPANS.get(lang, SPANS[None])
    for ln in lines:
        for tok, c in spans_of(ln):
            if c != "plain" and tok.strip():
                piece = rng.GetCharacters(pos, len(tok))
                piece.Font.Fill.ForeColor.RGB = bgr(c)
                if c == "comment":
                    piece.Font.Italic = -1
            pos += len(tok)
        pos += 1  # the paragraph mark
    shapes += [nums, code]
    return Code(shapes, bands, h)


def code_notes(slide, x, y, w, items, *, t0=0.5, step=0.14, bottom=None):
    """Notes beside a code panel: per item a hairline, a short accent head ("Dòng 12") and one or two lines of
    what that code does. items: (head, words). Returns build steps."""
    steps, yy = [], y
    for k, (head, words) in enumerate(items):
        rl = hairline(slide, x, yy, x + w, yy)
        a = text(slide, x, yy + 12, w, head, "label", size=12, colour="accent", nbsp=False, tracking=0.3)
        b = text(slide, x, baseline(a, "label", size=12) + 8, w, words, "small")
        steps.append((t0 + step * k, [rl, a, b], "fade"))
        yy = baseline(b, "small") + 14
    limit = bottom or (T().height - T().margin_bottom - 10)
    if yy > limit:
        raise ValueError(f"slide {slide.SlideIndex}: code notes run to y={yy:.0f}, past {limit:.0f}")
    return steps


# ================================================================ motion
EFFECTS = {"fade": 10, "wipe": 22, "ascend": 39, "zoom": 53, "turntable": 152, "arrive": 151, "swing": 153,
           "jumpturn": 154}
# Wipe direction = the side the wipe starts from (what click_order.py prints as "from ..."). PowerPoint's own names
# are misleading here: msoAnimDirectionDown (3) is stored and shown as "From Bottom".
DIRECTIONS = {"left": 4, "right": 2, "top": 1, "bottom": 3}
ON_CLICK, WITH_PREVIOUS, AFTER_PREVIOUS = 1, 2, 3
BUILD_MAX = 1.6  # the automatic build of a slide ends within 1.6 s of the transition


def _dur(step):
    return step[3] if len(step) > 3 else {"wipe": 0.5, "rise": 0.6}.get(step[2], 0.35)


def anim(slide, steps, first_trigger=AFTER_PREVIOUS):
    """Entrance effects. steps: (start s, shape or [shapes], effect[, duration[, direction]]).
    effect: "fade" (0.35 s), "wipe" (0.5 s, from the left unless direction "right"/"top"/"bottom"), "rise" (fades up by 1.5 %
    of the slide height, 0.6 s), "zoom", or a 3-D effect for a model. The first effect starts after the transition
    (first_trigger=3) or on the next click (1); the others run with it, delayed by their start time, so a list of
    steps reads as a timetable. Shapes named "!!..." are skipped: Morph brings them in."""
    seq = slide.TimeLine.MainSequence
    first = True
    effects = []
    for step in steps:
        t, shapes, kind = step[:3]
        dur = _dur(step)
        direction = step[4] if len(step) > 4 else "left"
        for shp in shapes if isinstance(shapes, (list, tuple)) else [shapes]:
            if shp.Name.startswith("!!"):
                continue
            e = seq.AddEffect(shp, EFFECTS["ascend" if kind == "rise" else kind], 0,
                              first_trigger if first else WITH_PREVIOUS)
            first = False
            if kind == "wipe":  # set the direction BEFORE the timing: a new direction resets the duration
                e.EffectParameters.Direction = DIRECTIONS[direction]
            e.Timing.Duration = dur
            e.Timing.TriggerDelayTime = t
            if kind == "rise":
                for b in range(1, e.Behaviors.Count + 1):
                    beh = e.Behaviors(b)
                    if beh.Type == 5 and beh.PropertyEffect.Property == 2:  # the y property
                        beh.PropertyEffect.Points(1).Value = "#ppt_y+.015"
                e.Timing.Decelerate = 1.0
            effects.append(e)
    return effects


def build(slide, steps, max_total=BUILD_MAX):
    """Automatic build after the transition. If the timetable would end after max_total seconds, every start time
    is pulled in by one factor (order and durations kept), so the slide is complete by then."""
    late = [(max_total - _dur(st)) / st[0] for st in steps if st[0] > 0 and st[0] + _dur(st) > max_total]
    f = min([1.0] + late)
    steps = [(round(st[0] * f, 3),) + tuple(st[1:]) for st in steps]
    return anim(slide, steps, AFTER_PREVIOUS)


def on_click(slide, steps):
    """One click reveals these steps (call once per click, in order)."""
    return anim(slide, steps, ON_CLICK)


UNTIL_CLICK = 9999  # RepeatCount marker; finalize() turns it into "repeat until the next click"


def spin(slide, model, seconds=24.0):
    """Slow, even Turntable on a 3-D model from the start of the slide, repeating until the next click.
    The object model has no "until next click", so the effect is saved with a marker and finalize() rewrites it as
    PowerPoint stores that option. One click then leaves the slide and Morph carries on from the current angle."""
    e = slide.TimeLine.MainSequence.AddEffect(model, EFFECTS["turntable"], 0, WITH_PREVIOUS)
    e.Timing.Duration = seconds
    e.Timing.Accelerate = e.Timing.Decelerate = 0
    e.Timing.RepeatCount = UNTIL_CLICK
    return e


def morph(slide, seconds=1.0):
    slide.SlideShowTransition.EntryEffect = 3954  # Morph (by object)
    slide.SlideShowTransition.Duration = seconds


def fade_from_black(slide, seconds=0.8):
    slide.SlideShowTransition.EntryEffect = 1793  # Fade through black
    slide.SlideShowTransition.Duration = seconds


def raw_notes(slide, words, font=None, size=14):
    r = slide.NotesPage.Shapes.Placeholders(2).TextFrame2.TextRange
    r.Text = unicodedata.normalize("NFC", words).replace("\n", "\r")
    r.Font.Name, r.Font.Size = font or T().minor_font, size
    r.LanguageID = T().language_id


def notes(slide, tag, script, source, source_label="Nguồn:"):
    """Speaker notes in the checked format: "[who · how long]", what to say, then where every number comes from.
    qa_deck.py checks all three parts."""
    raw_notes(slide, f"[{tag}]\n{script}\n\n{source_label} {source}")


# ================================================================ deck
def _powerpoint_running() -> bool:
    return any((p.info["name"] or "").upper() == "POWERPNT.EXE" for p in psutil.process_iter(["name"]))


# PowerPoint runs one instance per user: two scripts driving it at once break each other ("The remote procedure call
# failed"). Every script of this skill takes this lock first; it only coordinates scripts that use it.
LOCK = Path(tempfile.gettempdir()) / "ppt_kit" / "powerpoint.lock"


def acquire_powerpoint(timeout=1800):
    """Wait (up to timeout s) until no other live process holds the lock, then hold it. A lock left by a process
    that has ended is taken over."""
    import os
    LOCK.parent.mkdir(parents=True, exist_ok=True)
    t0, told = time.time(), False
    while True:
        try:
            fd = os.open(LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.write(fd, str(os.getpid()).encode())
            os.close(fd)
            return
        except FileExistsError:
            try:
                pid = int(LOCK.read_text() or 0)
            except (OSError, ValueError):
                pid = 0
            if pid == os.getpid():
                return
            if not pid or not psutil.pid_exists(pid):
                try:
                    LOCK.unlink()   # the holder has ended: take the lock over
                except OSError:
                    time.sleep(0.5)
                continue
            if time.time() - t0 > timeout:
                raise TimeoutError(f"PowerPoint is in use by process {pid} (lock {LOCK})")
            if not told:
                print(f"waiting for process {pid}, which is using PowerPoint ...", flush=True)
                told = True
            time.sleep(2)


def release_powerpoint():
    import os
    try:
        if int(LOCK.read_text() or 0) == os.getpid():
            LOCK.unlink()
    except (OSError, ValueError):
        pass


def quit_powerpoint(app, was_running, wait=20):
    """Quit PowerPoint if this script started it and nothing is open, then wait until the process has really gone
    (a script started right after would otherwise attach to the dying instance)."""
    try:
        if was_running or app.Presentations.Count:
            return
        app.Quit()
    except Exception:  # noqa: BLE001  (already gone)
        pass
    t0 = time.time()
    while _powerpoint_running() and time.time() - t0 < wait:
        time.sleep(0.25)


class Deck:
    """One presentation. PowerPoint runs hidden; if it was already running (the user's own files open), those are
    left alone and PowerPoint is not quit. A retrying COM message filter rides out "PowerPoint is busy"."""

    def __init__(self, theme: Theme, *, author: str, title: str = "", subject: str = ""):
        use(theme)
        self.theme, self.author, self.title_text, self.subject = theme, author, title, subject
        acquire_powerpoint()
        self.was_running = _powerpoint_running()
        com_retry.install()
        self.app = win32.gencache.EnsureDispatch("PowerPoint.Application")
        self.pres = self.app.Presentations.Add(WithWindow=False)
        p = self.pres
        p.PageSetup.SlideWidth, p.PageSetup.SlideHeight = theme.width, theme.height
        for master in (p.SlideMaster, p.NotesMaster):
            fonts = master.Theme.ThemeFontScheme
            fonts.MajorFont.Item(1).Name = theme.major_font
            fonts.MinorFont.Item(1).Name = theme.minor_font
        for st in (1, 2, 3):  # default, title, body: their bullets name Arial, which then counts as a used font
            levels = p.SlideMaster.TextStyles(st).Levels
            for k in range(1, levels.Count + 1):
                levels(k).ParagraphFormat.Bullet.Font.Name = theme.minor_font
        bg = p.SlideMaster.Background.Fill
        bg.Solid()
        bg.ForeColor.RGB = bgr("bg")
        self.framed = []  # (slide, section) to frame in finish()
        self.path = None

    # -- context manager: always closes PowerPoint's copy, even after an error
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        if exc_type is not None:
            self.abort()
        elif self.pres is not None:
            self.close()
        return False

    def slide(self, section=None, *, transition="morph", seconds=None, layout=7):
        """A new blank slide on the theme background. transition: "morph", "fade" (from black) or None.
        With a section it is framed in finish() (the frame function gets the section text)."""
        s = self.pres.Slides.AddSlide(self.pres.Slides.Count + 1, self.pres.SlideMaster.CustomLayouts(layout))
        s.FollowMasterBackground = -1
        if transition == "morph":
            morph(s, seconds or 1.0)
        elif transition == "fade":
            fade_from_black(s, seconds or 0.8)
        if section is not None:
            self.framed.append((s, section))
        return s

    def finish(self, frame=None):
        """Call frame(slide, section, index, total) for every framed slide, now that the count is known.
        Drawn last, so the frame sits on top of images like a viewer's annotations."""
        total = self.pres.Slides.Count
        if frame:
            for s, section in self.framed:
                frame(s, section, s.SlideIndex, total)

    def fallback_glyphs(self, fallback=None):
        return fallback_glyphs(self.pres, fallback or self.theme.code_font)

    def qa(self, *, show_lines=True):
        """The in-PowerPoint checks, printed: glyph fallback, text overflow, line breaks, break warnings.
        Returns (overflow issues, break warnings)."""
        print("colour contrast (WCAG ratio):")
        contrast_report(self.theme)
        changed = self.fallback_glyphs()
        print("glyph fallback:", sorted({f"{ch} (slide {k})" for k, ch in changed}) or "none")
        issues = qa_text(self.pres)
        print("text overflow:", "none" if not issues else "")
        for m in issues:
            print("  ", m)
        listing, warnings = qa_lines(self.pres)
        if show_lines:
            print("line breaks (every wrapped text, '|' = PowerPoint's break):")
            for row in listing:
                print("  ", row)
        print("break warnings:", "none" if not warnings else "")
        for m in warnings:
            print("  ", m)
        return issues, warnings

    def save(self, path, *, title=None, subject=None):
        """Save as .pptx with every TrueType font embedded and the file properties set to the team."""
        path = Path(path).resolve()
        path.parent.mkdir(parents=True, exist_ok=True)
        props = win32.dynamic.Dispatch(self.pres.BuiltInDocumentProperties._oleobj_)  # makepy lacks Item
        for key, value in (("Author", self.author), ("Last Author", self.author),
                           ("Title", title or self.title_text), ("Subject", subject or self.subject),
                           ("Company", ""), ("Manager", ""), ("Comments", ""), ("Keywords", "")):
            props(key).Value = value
        self.pres.SaveAs(str(path), 24, -1)  # ppSaveAsOpenXMLPresentation, EmbedTrueTypeFonts
        self.path = path
        # Read from the saved file: right after SaveAs PowerPoint's own Fonts(i).Embedded still says False.
        print("fonts embedded in the file:", embedded_fonts(path))
        not_embeddable = [n for n, _, ok in fonts_report(self.pres) if not ok]
        if not_embeddable:
            print("fonts PowerPoint CANNOT embed (licence):", not_embeddable)
        return path

    def export(self, out_dir, *, png=True, pdf=True, sheet=True, px=(1920, 1080)):
        out_dir = Path(out_dir).resolve()
        pngs = []
        if png:
            (out_dir / "png").mkdir(parents=True, exist_ok=True)
            for s in self.pres.Slides:
                p = out_dir / "png" / f"slide_{s.SlideIndex:02d}.png"
                s.Export(str(p), "PNG", *px)
                pngs.append(p)
        if pdf and self.path:
            self.pres.SaveCopyAs(str(out_dir / f"{self.path.stem}.pdf"), 32)  # ppSaveAsPDF
        if sheet and pngs:
            contact_sheet(pngs, out_dir / "contact_sheet.png")
        return pngs

    def _quit(self):
        """Quit PowerPoint if this script started it (and wait for the process to end), then release the lock."""
        try:
            quit_powerpoint(self.app, self.was_running)
        finally:
            self.app = None
            release_powerpoint()

    def close(self):
        """Close this presentation, quit PowerPoint if this script started it, then finalize the saved file."""
        if self.pres is not None:
            self.pres.Saved = True
            self.pres.Close()
            self.pres = None
        self._quit()
        if self.path:
            finalize(self.path, author=self.author)

    def abort(self):
        """After an error: close without saving, quit PowerPoint if this script started it."""
        try:
            if self.pres is not None:
                self.pres.Saved = True
                self.pres.Close()
        except Exception:  # noqa: BLE001  (PowerPoint died with the error: nothing left to close)
            pass
        finally:
            self.pres = None
            self._quit()


_UNTIL_CLICK_RE = re.compile(rf'(<p:cTn [^>]*?)repeatCount="{UNTIL_CLICK * 1000}"([^>]*>)(<p:stCondLst>.*?</p:stCondLst>)')
_ON_NEXT = '<p:endCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:endCondLst>'


def finalize(pptx, author):
    """Last pass on the saved file, after PowerPoint has closed it:
    - creator and lastModifiedBy = author (PowerPoint writes the Windows/Office account on every save);
    - spin() effects become "repeat until next click"."""
    pptx = Path(pptx)
    tmp = pptx.with_suffix(".tmp.pptx")
    esc = author.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    with zipfile.ZipFile(pptx) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "docProps/core.xml":
                xml = data.decode("utf8")
                xml = re.sub(r"<cp:lastModifiedBy>.*?</cp:lastModifiedBy>",
                             f"<cp:lastModifiedBy>{esc}</cp:lastModifiedBy>", xml)
                xml = re.sub(r"<dc:creator>.*?</dc:creator>", f"<dc:creator>{esc}</dc:creator>", xml)
                data = xml.encode("utf8")
            elif re.match(r"ppt/slides/slide\d+\.xml$", item.filename):
                xml = data.decode("utf8")
                if f'repeatCount="{UNTIL_CLICK * 1000}"' in xml:
                    xml = _UNTIL_CLICK_RE.sub(lambda m: m.group(1) + 'repeatCount="indefinite"' + m.group(2)
                                              + m.group(3) + _ON_NEXT, xml)
                    data = xml.encode("utf8")
            zout.writestr(item, data)
    shutil.move(tmp, pptx)


def contact_sheet(pngs, out, cols=3, tile=(640, 360), gap=16, bg=(34, 36, 40)):
    """All slides on one image, to judge rhythm and consistency at a glance."""
    rows = (len(pngs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tile[0] + (cols + 1) * gap, rows * tile[1] + (rows + 1) * gap), bg)
    for k, p in enumerate(pngs):
        with Image.open(p) as im:
            sheet.paste(im.convert("RGB").resize(tile, Image.LANCZOS),
                        (gap + (k % cols) * (tile[0] + gap), gap + (k // cols) * (tile[1] + gap)))
    sheet.save(out)
    return out


# ================================================================ checks inside PowerPoint
def text_items(pres):
    """(slide index, shape) for every shape with text, groups opened (nested groups too)."""
    def walk(shp):
        if shp.Type == 6:  # group
            for k in range(1, shp.GroupItems.Count + 1):
                yield from walk(shp.GroupItems(k))
        elif shp.HasTextFrame and shp.TextFrame2.HasText:
            yield shp
    for s in pres.Slides:
        for shp in s.Shapes:
            for item in walk(shp):
                yield s.SlideIndex, item


def qa_text(pres, slack=1.5):
    """Text wider or taller than its box, or leaving the slide. Returns messages."""
    W, H = pres.PageSetup.SlideWidth, pres.PageSetup.SlideHeight
    issues = []
    for k, item in text_items(pres):
        r = item.TextFrame2.TextRange
        where = f"slide {k} '{item.Name}' {r.Text[:40]!r}"
        if item.TextFrame2.WordWrap and r.BoundWidth > item.Width + slack:
            # BoundWidth counts the space PowerPoint leaves at the end of a wrapped line; measure each line's ink
            right = item.Left + item.Width + slack
            lines = r.GetLines(-1, -1)
            worst = 0.0
            for j in range(1, lines.Count + 1):
                ln = lines.Item(j)
                core = ln.Text.rstrip(" \r\v\n ")
                if core:
                    c = ln.GetCharacters(1, len(core))
                    worst = max(worst, c.BoundLeft + c.BoundWidth - right)
            if worst > 0:
                issues.append(f"{where}: text {r.BoundWidth:.1f} wider than box {item.Width:.1f}")
        if r.BoundHeight > item.Height + slack:
            issues.append(f"{where}: text {r.BoundHeight:.1f} taller than box {item.Height:.1f}")
        if r.BoundLeft < -slack or r.BoundLeft + r.BoundWidth > W + slack or r.BoundTop < -slack \
                or r.BoundTop + r.BoundHeight > H + slack:
            issues.append(f"{where}: text leaves the slide")
    return issues


def qa_lines(pres):
    """How PowerPoint broke every wrapped text, plus suspicious breaks: a line ending in a hyphen (a code such as
    SCR-02 split in two) or a last line holding a single word. Returns (listing, warnings)."""
    listing, warnings = [], []
    for k, item in text_items(pres):
        if not item.TextFrame2.WordWrap or item.TextFrame2.TextRange.Text.replace("\r", "").strip().isdigit():
            continue  # unwrapped boxes, and the line-number column of a code panel
        lines = item.TextFrame2.TextRange.GetLines(-1, -1)
        rows = [lines.Item(j).Text.rstrip("\r\v\n") for j in range(1, lines.Count + 1)]
        if len(rows) < 2:
            continue
        listing.append(f"slide {k:2d} {item.Name}: " + " | ".join(rows))
        for j, row in enumerate(rows[:-1]):
            if row.rstrip().endswith("-"):
                warnings.append(f"slide {k} '{item.Name}': break after a hyphen: {row!r} | {rows[j + 1]!r}")
            elif row.rstrip().endswith("–"):   # a range such as 22–26% or FY2019–FY2021 split in two
                warnings.append(f"slide {k} '{item.Name}': break after an en dash: {row!r} | {rows[j + 1]!r}")
        if len(rows[-1].split()) == 1 and len(rows[-2].split()) > 2 and not rows[-1].strip().isdigit():
            warnings.append(f"slide {k} '{item.Name}': single word on the last line: {rows[-1]!r}")
    return listing, warnings


def fonts_report(pres):
    """(name, embedded, embeddable) for every font PowerPoint counts as used. 'embedded' is only right for a
    presentation opened from disk; for one just saved use embedded_fonts(path)."""
    return [(f.Name, bool(f.Embedded), bool(f.Embeddable)) for f in pres.Fonts]


def embedded_fonts(pptx) -> list:
    """The faces stored inside a saved .pptx (presentation.xml)."""
    with zipfile.ZipFile(pptx) as z:
        xml = z.read("ppt/presentation.xml").decode("utf8")
    return re.findall(r'<p:embeddedFont><p:font typeface="([^"]+)"', xml)


def fallback_glyphs(pres, fallback="Consolas"):
    """Characters a run's face lacks (arrows, Greek, maths signs in a display face) are set in `fallback`, which
    has them, instead of letting PowerPoint substitute a random font. Returns [(slide, char)]."""
    changed, cache = [], {}
    for k, item in text_items(pres):
        r = item.TextFrame2.TextRange
        if all(ord(ch) <= 127 for ch in r.Text):
            continue
        runs = r.GetRuns(-1, -1)  # stretches of one formatting: one font lookup per run, not per character
        todo = []
        for j in range(1, runs.Count + 1):
            run = runs.Item(j)
            face = run.Font.Name
            if face == fallback:
                continue
            if face not in cache:
                info = fontinfo.find(face)
                cache[face] = info.cmap if info else None
            cmap = cache[face]
            if cmap is None:
                continue
            for i, ch in enumerate(run.Text):
                if ord(ch) > 127 and ch not in "\r\n\v " and ord(ch) not in cmap:
                    todo.append((run.Start + i, ch))
        for pos, ch in todo:  # change after the scan: changing a font splits the runs
            r.GetCharacters(pos, 1).Font.Name = fallback
            changed.append((k, ch))
    return changed


def wait_for_video(pres, timeout=1800):
    t0 = time.time()
    while pres.CreateVideoStatus in (1, 2):  # in progress, queued
        if time.time() - t0 > timeout:
            raise TimeoutError("video export took too long")
        time.sleep(2)
    return pres.CreateVideoStatus == 3
