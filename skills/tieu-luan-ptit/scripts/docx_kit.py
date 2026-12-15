"""Shared building blocks for a tiểu luận in the PTIT layout (styles, numbering, fields, tables, sections).

Formatting follows the PTIT guide (Khoa Viễn thông 1, 10/2025) and stays inside
Nghị định 30/2020: Times New Roman 13, margins top/bottom 25 mm, left 30 mm, right 20 mm,
line spacing 1.3, 6 pt after paragraphs, 1.27 cm first-line indent.

Every style, list and table style is written as raw WordprocessingML so each property is
explicit: nothing inherits Word's theme fonts, theme colours or default heading look.
Units: twips (1 cm = 567, 1 pt = 20) and half-points for font sizes.
"""
import copy
import datetime

from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm

W = nsdecls("w")
FONT = "Times New Roman"
TEXT_WIDTH = 9072          # 16 cm: A4 width 21 cm minus 3 cm left and 2 cm right
INDENT = 720               # 1.27 cm first-line indent
LINE = 312                 # 1.3 lines ("auto" rule, 240 = single)
AFTER = 120                # 6 pt

PPR_ORDER = ["pStyle", "keepNext", "keepLines", "pageBreakBefore", "framePr", "widowControl", "numPr",
             "suppressLineNumbers", "pBdr", "shd", "tabs", "suppressAutoHyphens", "kinsoku", "wordWrap",
             "overflowPunct", "topLinePunct", "autoSpaceDE", "autoSpaceDN", "bidi", "adjustRightInd",
             "snapToGrid", "spacing", "ind", "contextualSpacing", "mirrorIndents", "suppressOverlap", "jc",
             "textDirection", "textAlignment", "textboxTightWrap", "outlineLvl", "divId", "cnfStyle", "rPr",
             "sectPr", "pPrChange"]
SECT_ORDER = ["headerReference", "footerReference", "footnotePr", "endnotePr", "type", "pgSz", "pgMar",
              "paperSrc", "pgBorders", "lnNumType", "pgNumType", "cols", "formProt", "vAlign", "noEndnote",
              "titlePg", "textDirection", "bidi", "rtlGutter", "docGrid", "printerSettings", "sectPrChange"]


def insert_ordered(parent, child, order):
    """Insert `child` into `parent` at the position the schema sequence `order` requires."""
    tag = child.tag.split("}")[1]
    old = parent.find(qn("w:" + tag))
    if old is not None:
        parent.replace(old, child)
        return child
    later = set(order[order.index(tag) + 1:])
    for i, existing in enumerate(parent):
        if existing.tag.split("}")[1] in later:
            parent.insert(i, child)
            return child
    parent.append(child)
    return child


# ------------------------------------------------------------------ run / paragraph properties
def rpr(size=26, bold=False, italic=False, caps=False, color="000000", font=FONT):
    parts = [f'<w:rFonts w:ascii="{font}" w:hAnsi="{font}" w:eastAsia="{font}" w:cs="{font}"/>']
    if bold:
        parts += ["<w:b/>", "<w:bCs/>"]
    if italic:
        parts += ["<w:i/>", "<w:iCs/>"]
    if caps:
        parts.append("<w:caps/>")
    parts.append(f'<w:color w:val="{color}"/>')
    parts += [f'<w:sz w:val="{size}"/>', f'<w:szCs w:val="{size}"/>', '<w:lang w:val="vi-VN"/>']
    return "".join(parts)


def ppr(jc="both", before=0, after=AFTER, line=LINE, first=INDENT, left=0, right=0, hanging=0,
        keep_next=False, keep_lines=False, page_break=False, outline=None, num=None, extra=""):
    parts = []
    if keep_next:
        parts.append("<w:keepNext/>")
    if keep_lines:
        parts.append("<w:keepLines/>")
    if page_break:
        parts.append("<w:pageBreakBefore/>")
    parts.append("<w:widowControl/>")
    if num:
        parts.append(f'<w:numPr><w:ilvl w:val="{num[1]}"/><w:numId w:val="{num[0]}"/></w:numPr>')
    parts.append(extra)
    parts.append(f'<w:spacing w:before="{before}" w:after="{after}" w:line="{line}" w:lineRule="auto"/>')
    ind = f'<w:ind w:left="{left}" w:right="{right}"'
    ind += f' w:hanging="{hanging}"/>' if hanging else f' w:firstLine="{first}"/>'
    parts.append(ind)
    parts.append(f'<w:jc w:val="{jc}"/>')
    if outline is not None:
        parts.append(f'<w:outlineLvl w:val="{outline}"/>')
    return "".join(parts)


def para_style(sid, name, p, r, based="Normal", nxt=None, custom=True, priority=None, hidden=False):
    custom_attr = ' w:customStyle="1"' if custom else ""
    head = f'<w:style {W} w:type="paragraph"{custom_attr} w:styleId="{sid}">'
    head += f'<w:name w:val="{name}"/>'
    if based:
        head += f'<w:basedOn w:val="{based}"/>'
    if nxt:
        head += f'<w:next w:val="{nxt}"/>'
    if priority is not None:
        head += f'<w:uiPriority w:val="{priority}"/>'
    if hidden:
        head += "<w:semiHidden/><w:unhideWhenUsed/>"
    head += "<w:qFormat/>"
    return head + f"<w:pPr>{p}</w:pPr><w:rPr>{r}</w:rPr></w:style>"


def table_style(sid, name, borders=True, header_fill="D9D9D9"):
    edge = '<w:{e} w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
    none = '<w:{e} w:val="nil"/>'
    tpl = edge if borders else none
    bdr = "".join(tpl.format(e=e) for e in ("top", "left", "bottom", "right", "insideH", "insideV"))
    first_row = ""
    if borders:
        # Only the grey fill: the header cells' bold comes from their paragraph style, and bold set in both places
        # would toggle back to regular in Word.
        first_row = (f'<w:tblStylePr w:type="firstRow">'
                     f'<w:tcPr><w:shd w:val="clear" w:color="auto" w:fill="{header_fill}"/></w:tcPr></w:tblStylePr>')
    return (f'<w:style {W} w:type="table" w:customStyle="1" w:styleId="{sid}"><w:name w:val="{name}"/>'
            f'<w:basedOn w:val="TableNormal"/><w:uiPriority w:val="59"/><w:tblPr><w:tblBorders>{bdr}</w:tblBorders>'
            f'<w:tblCellMar><w:top w:w="0" w:type="dxa"/><w:left w:w="85" w:type="dxa"/>'
            f'<w:bottom w:w="0" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tblCellMar></w:tblPr>'
            f'{first_row}</w:style>')


# ------------------------------------------------------------------ numbering
NUM_HEADINGS, NUM_INTRO, NUM_BULLET, NUM_LIST, NUM_REFS, NUM_CHECK = 10, 11, 12, 13, 14, 15
H1_INDENT = 851            # 1.5 cm each side: centred titles break into balanced lines


def _lvl(ilvl, fmt, text, style=None, left=0, hanging=0, legal=False, suff="space", font=None):
    x = f'<w:lvl w:ilvl="{ilvl}"><w:start w:val="1"/><w:numFmt w:val="{fmt}"/>'
    if style:
        x += f'<w:pStyle w:val="{style}"/>'
    if legal:
        x += "<w:isLgl/>"
    x += f'<w:suff w:val="{suff}"/><w:lvlText w:val="{text}"/><w:lvlJc w:val="left"/>'
    ind = f'<w:ind w:left="{left}" w:hanging="{hanging}"/>' if hanging else f'<w:ind w:left="{left}" w:firstLine="0"/>'
    x += f"<w:pPr>{ind}</w:pPr>"
    # Every level names the report's face, so the number and the space or tab after it never fall back to the
    # theme or default face (Word's PDF otherwise embeds Arial or Aptos just for those blank characters).
    font = font or FONT
    x += f'<w:rPr><w:rFonts w:ascii="{font}" w:hAnsi="{font}" w:eastAsia="{font}" w:cs="{font}" w:hint="default"/></w:rPr>'
    return x + "</w:lvl>"


def _unused_levels(start):
    return "".join(_lvl(i, "decimal", f"%{i + 1}.", left=0) for i in range(start, 9))


def numbering_xml():
    headings = (_lvl(0, "decimal", "Chương %1:", "Heading1", left=H1_INDENT)
                + _lvl(1, "decimal", "%1.%2", "Heading2", legal=True)
                + _lvl(2, "decimal", "%1.%2.%3", "Heading3", legal=True)
                + _lvl(3, "decimal", "%1.%2.%3.%4", "Heading4", legal=True)
                + _lvl(4, "lowerLetter", "%5.", "Heading5")
                + _unused_levels(5))
    intro = _lvl(0, "decimal", "%1.", "MucMoDau") + _unused_levels(1)
    bullets = (_lvl(0, "bullet", "–", "GachDauDong1", left=1077, hanging=357, suff="tab", font=FONT)
               + _lvl(1, "bullet", "+", "GachDauDong2", left=1440, hanging=363, suff="tab", font=FONT)
               + _unused_levels(2))
    lists = (_lvl(0, "decimal", "%1)", "LietKe1", left=1077, hanging=357, suff="tab")
             + _lvl(1, "lowerLetter", "%2)", "LietKe2", left=1440, hanging=363, suff="tab")
             + _unused_levels(2))
    refs = _lvl(0, "decimal", "%1.", "TaiLieu", left=567, hanging=567, suff="tab") + _unused_levels(1)
    check = _lvl(0, "bullet", "□", "DanhSachKiem", left=1077, hanging=357, suff="tab", font=FONT) + _unused_levels(1)
    abstracts = [(NUM_HEADINGS, headings), (NUM_INTRO, intro), (NUM_BULLET, bullets), (NUM_LIST, lists),
                 (NUM_REFS, refs), (NUM_CHECK, check)]
    out = []
    for aid, body in abstracts:
        out.append(f'<w:abstractNum {W} w:abstractNumId="{aid}"><w:multiLevelType w:val="multilevel"/>{body}'
                   f"</w:abstractNum>")
    nums = [f'<w:num {W} w:numId="{aid}"><w:abstractNumId w:val="{aid}"/></w:num>' for aid, _ in abstracts]
    return out, nums


def _numbering_element(doc):
    """The numbering part's root; a blank Word file has none and python-docx cannot create one."""
    from docx.opc.constants import CONTENT_TYPE as CT
    from docx.opc.constants import RELATIONSHIP_TYPE as RT
    from docx.opc.packuri import PackURI
    from docx.parts.numbering import NumberingPart

    try:
        return doc.part.part_related_by(RT.NUMBERING).element
    except KeyError:
        part = NumberingPart(PackURI("/word/numbering.xml"), CT.WML_NUMBERING,
                             parse_xml(f"<w:numbering {W}/>"), doc.part.package)
        doc.part.relate_to(part, RT.NUMBERING)
        return part.element


def install_numbering(doc):
    numbering = _numbering_element(doc)
    for child in list(numbering):
        numbering.remove(child)
    abstracts, nums = numbering_xml()
    for x in abstracts + nums:
        numbering.append(parse_xml(x))


# ------------------------------------------------------------------ styles
def style_definitions():
    S = []
    S.append(para_style("Normal", "Normal", ppr(), rpr(), based=None, custom=False))
    # Headings: chapter 16 pt caps, then 14 / 13 bold / 13 bold italic / 13 italic (PTIT hierarchy).
    S.append(para_style("Heading1", "heading 1",
                        ppr(jc="center", after=240, first=0, left=H1_INDENT, right=H1_INDENT, keep_next=True,
                            keep_lines=True, page_break=True, outline=0, num=(NUM_HEADINGS, 0)),
                        rpr(32, bold=True, caps=True), nxt="Normal", custom=False, priority=9))
    S.append(para_style("Heading2", "heading 2",
                        ppr(jc="left", before=240, after=AFTER, first=0, keep_next=True, keep_lines=True,
                            outline=1, num=(NUM_HEADINGS, 1)),
                        rpr(28, bold=True), nxt="Normal", custom=False, priority=9))
    # Word takes the larger of the paragraph above's "after" and a heading's "before", not their sum: 12 pt before
    # sets every heading apart from the text above it (6 pt would vanish into the 6 pt after a paragraph).
    S.append(para_style("Heading3", "heading 3",
                        ppr(jc="left", before=240, after=AFTER, first=0, keep_next=True, keep_lines=True,
                            outline=2, num=(NUM_HEADINGS, 2)),
                        rpr(26, bold=True), nxt="Normal", custom=False, priority=9))
    S.append(para_style("Heading4", "heading 4",
                        ppr(jc="left", before=240, after=AFTER, first=0, keep_next=True, keep_lines=True,
                            outline=3, num=(NUM_HEADINGS, 3)),
                        rpr(26, bold=True, italic=True), nxt="Normal", custom=False, priority=9))
    S.append(para_style("Heading5", "heading 5",
                        ppr(jc="left", before=240, after=AFTER, first=0, keep_next=True, keep_lines=True,
                            outline=4, num=(NUM_HEADINGS, 4)),
                        rpr(26, italic=True), nxt="Normal", custom=False, priority=9))
    # Unnumbered top-level parts (MỞ ĐẦU, KẾT LUẬN, …) appear in the TOC; the MỤC LỤC title does not.
    S.append(para_style("TieuDePhan", "Tiêu đề phần",
                        ppr(jc="center", after=240, first=0, left=H1_INDENT, right=H1_INDENT, keep_next=True,
                            keep_lines=True, outline=0),
                        rpr(32, bold=True, caps=True), nxt="Normal"))
    S.append(para_style("TieuDeTrang", "Tiêu đề trang",
                        ppr(jc="center", after=240, first=0, left=H1_INDENT, right=H1_INDENT, keep_next=True),
                        rpr(32, bold=True, caps=True), nxt="Normal"))
    S.append(para_style("MucMoDau", "Mục mở đầu",
                        ppr(jc="left", before=240, after=AFTER, first=0, keep_next=True, keep_lines=True,
                            outline=1, num=(NUM_INTRO, 0)),
                        rpr(28, bold=True), nxt="Normal"))
    # Lists: en dash then "+", hanging so wrapped lines align with the text.
    S.append(para_style("GachDauDong1", "Gạch đầu dòng 1", ppr(left=1077, hanging=357, num=(NUM_BULLET, 0)), rpr()))
    S.append(para_style("GachDauDong2", "Gạch đầu dòng 2", ppr(left=1440, hanging=363, num=(NUM_BULLET, 1)), rpr()))
    S.append(para_style("LietKe1", "Liệt kê số", ppr(left=1077, hanging=357, num=(NUM_LIST, 0)), rpr()))
    S.append(para_style("LietKe2", "Liệt kê chữ", ppr(left=1440, hanging=363, num=(NUM_LIST, 1)), rpr()))
    S.append(para_style("DanhSachKiem", "Danh sách tự kiểm", ppr(jc="left", left=1077, hanging=357,
                                                                num=(NUM_CHECK, 0)), rpr()))
    # Figures and tables.
    S.append(para_style("Hinh", "Hình", ppr(jc="center", before=120, after=60, line=240, first=0, keep_next=True),
                        rpr(), nxt="Caption"))
    S.append(para_style("Caption", "caption", ppr(jc="center", before=60, after=AFTER, first=0, keep_lines=True),
                        rpr(), custom=False, priority=35))
    S.append(para_style("ChuThichBang", "Chú thích bảng",
                        ppr(jc="center", before=120, after=60, first=0, keep_next=True, keep_lines=True),
                        rpr(), based="Caption"))
    # 4 pt before keeps the accents of "Nguồn" off a table's bottom rule (under a caption the 6 pt after it wins).
    S.append(para_style("Nguon", "Nguồn", ppr(jc="center", before=80, after=AFTER, first=0), rpr(24, italic=True)))
    S.append(para_style("NoiDungBang", "Nội dung bảng", ppr(jc="left", before=40, after=40, line=240, first=0),
                        rpr(24)))
    S.append(para_style("TieuDeCot", "Tiêu đề cột bảng",
                        ppr(jc="center", before=40, after=40, line=240, first=0, keep_next=True),
                        rpr(24, bold=True), based="NoiDungBang"))
    # References: one numbered list across the Vietnamese and English groups.
    S.append(para_style("NhomTaiLieu", "Nhóm tài liệu",
                        ppr(jc="left", before=240, after=AFTER, first=0, keep_next=True), rpr(26, bold=True)))
    # Spaced like the other lists of the report (table of contents, lists of tables and figures: 1.15 lines), with
    # 4 pt between entries, so the 26 sources stay on two pages.
    S.append(para_style("TaiLieu", "Tài liệu tham khảo",
                        ppr(jc="left", after=80, line=276, left=567, hanging=567, num=(NUM_REFS, 0)), rpr()))
    # Guidance text to delete before submission (the QA script refuses any that is left).
    S.append(para_style("HuongDan", "Hướng dẫn", ppr(jc="left", after=AFTER, line=276, first=0),
                        rpr(24, italic=True, color="7F7F7F")))
    # Tables of contents / figures.
    tab = f'<w:tabs><w:tab w:val="right" w:leader="dot" w:pos="{TEXT_WIDTH}"/></w:tabs>'
    # Sentence case like the PTIT sample (caps would also turn the roman page numbers into "III").
    # Entries stop 1 cm short of the page numbers, which the dotted tab still sets at the margin; a chapter title that
    # wraps continues 1 cm in. Word also treats a hanging indent as a tab stop, so it must stay shorter than the
    # shortest entry ("Mở đầu", about 830 twips in 13 pt bold), or that entry's page number stops there instead of at
    # the margin. The lists use the contents' line spacing.
    S.append(para_style("TOC1", "toc 1", ppr(jc="left", before=80, after=0, line=276, left=567, hanging=567,
                                             right=567, extra=tab),
                        rpr(26, bold=True), custom=False, priority=39, hidden=True))
    S.append(para_style("TOC2", "toc 2", ppr(jc="left", before=0, after=0, line=276, first=0, left=284, right=567,
                                             extra=tab),
                        rpr(), custom=False, priority=39, hidden=True))
    S.append(para_style("TOC3", "toc 3", ppr(jc="left", before=0, after=0, line=276, first=0, left=567, right=567,
                                             extra=tab),
                        rpr(26, italic=True), custom=False, priority=39, hidden=True))
    S.append(para_style("TableofFigures", "table of figures",
                        ppr(jc="left", before=40, after=0, line=276, first=0, right=567, extra=tab), rpr(),
                        custom=False, priority=99, hidden=True))
    # Header / footer (PTIT: Times New Roman 12 bold italic, aligned with the text block).
    hdr_tabs = f'<w:tabs><w:tab w:val="right" w:pos="{TEXT_WIDTH}"/></w:tabs>'
    hdr_line = '<w:pBdr><w:bottom w:val="single" w:sz="4" w:space="4" w:color="000000"/></w:pBdr>'
    S.append(para_style("Header", "header", ppr(jc="left", after=0, line=240, first=0, extra=hdr_line + hdr_tabs),
                        rpr(24, bold=True, italic=True), custom=False, priority=99, hidden=True))
    S.append(para_style("Footer", "footer", ppr(jc="center", after=0, line=240, first=0), rpr(26),
                        custom=False, priority=99, hidden=True))
    # Cover.
    S.append(para_style("BiaCoQuan", "Bìa – cơ quan", ppr(jc="center", after=0, line=276, first=0),
                        rpr(28, bold=True, caps=True)))
    S.append(para_style("BiaDuongKe", "Bìa – đường kẻ",
                        ppr(jc="center", before=60, after=0, line=240, first=0, left=3402, right=3402,
                            extra='<w:pBdr><w:bottom w:val="single" w:sz="8" w:space="1" w:color="000000"/></w:pBdr>'),
                        rpr(12)))
    S.append(para_style("BiaLogo", "Bìa – logo", ppr(jc="center", after=0, line=240, first=0), rpr()))
    S.append(para_style("BiaLoaiBai", "Bìa – loại bài", ppr(jc="center", after=0, line=240, first=0),
                        rpr(44, bold=True, caps=True)))
    S.append(para_style("BiaHocPhan", "Bìa – học phần", ppr(jc="center", after=0, line=276, first=0),
                        rpr(28, bold=True, caps=True)))
    S.append(para_style("BiaNhan", "Bìa – nhãn", ppr(jc="center", after=60, line=240, first=0),
                        rpr(26, bold=True, caps=True)))
    S.append(para_style("BiaDeTai", "Bìa – tên đề tài", ppr(jc="center", after=60, line=276, first=0),
                        rpr(32, bold=True, caps=True)))
    S.append(para_style("BiaPhuDe", "Bìa – phụ đề", ppr(jc="center", after=0, line=276, first=0),
                        rpr(28, bold=True, caps=True)))
    S.append(para_style("BiaThongTin", "Bìa – thông tin", ppr(jc="left", before=20, after=20, line=240, first=0),
                        rpr(26)))
    S.append(para_style("BiaDiaDiem", "Bìa – địa điểm", ppr(jc="center", after=0, line=240, first=0),
                        rpr(26, bold=True)))
    S.append(table_style("BangTieuLuan", "Bảng tiểu luận", borders=True))
    S.append(table_style("BangKhongVien", "Bảng không viền", borders=False))
    return S


def install_styles(doc):
    styles = doc.styles.element
    # Document defaults: Times New Roman 13, Vietnamese proofing, no theme fonts anywhere.
    defaults = styles.find(qn("w:docDefaults"))
    if defaults is not None:
        styles.remove(defaults)
    styles.insert(0, parse_xml(
        f'<w:docDefaults {W}><w:rPrDefault><w:rPr><w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}" '
        f'w:eastAsia="{FONT}" w:cs="{FONT}"/><w:sz w:val="26"/><w:szCs w:val="26"/>'
        f'<w:lang w:val="vi-VN" w:eastAsia="en-US" w:bidi="ar-SA"/></w:rPr></w:rPrDefault>'
        f'<w:pPrDefault><w:pPr><w:spacing w:after="{AFTER}" w:line="{LINE}" w:lineRule="auto"/></w:pPr>'
        f'</w:pPrDefault></w:docDefaults>'))
    for x in style_definitions():
        el = parse_xml(x)
        sid = el.get(qn("w:styleId"))
        for old in styles.findall(qn("w:style")):
            if old.get(qn("w:styleId")) == sid:
                styles.remove(old)
        styles.append(el)


# ------------------------------------------------------------------ paragraphs, runs, fields
def set_style(par, sid):
    pPr = par._p.get_or_add_pPr()
    insert_ordered(pPr, parse_xml(f'<w:pStyle {W} w:val="{sid}"/>'), PPR_ORDER)
    return par


def add_par(container, sid, text="", bold=None, italic=None):
    par = container.add_paragraph()
    set_style(par, sid)
    if text:
        run = par.add_run(text)
        if bold is not None:
            run.bold = bold
        if italic is not None:
            run.italic = italic
    return par


def page_break_before(par):
    insert_ordered(par._p.get_or_add_pPr(), parse_xml(f"<w:pageBreakBefore {W}/>"), PPR_ORDER)


def spacing_before(par, twips):
    pPr = par._p.get_or_add_pPr()
    sp = pPr.find(qn("w:spacing"))
    if sp is None:
        sp = insert_ordered(pPr, parse_xml(f"<w:spacing {W}/>"), PPR_ORDER)
    sp.set(qn("w:before"), str(twips))


def add_field(par, instr, result="", bold=None):
    """A complex field (begin / instruction / separate / result / end) appended to `par`."""
    runs = []

    def run_with(xml):
        r = par.add_run()
        r._r.append(parse_xml(xml))
        runs.append(r)
        return r

    run_with(f'<w:fldChar {W} w:fldCharType="begin" w:dirty="true"/>')
    r = par.add_run()
    instr_el = parse_xml(f'<w:instrText {W} xml:space="preserve"> {instr} </w:instrText>')
    r._r.append(instr_el)
    runs.append(r)
    run_with(f'<w:fldChar {W} w:fldCharType="separate"/>')
    runs.append(par.add_run(result))
    run_with(f'<w:fldChar {W} w:fldCharType="end"/>')
    if bold is not None:
        for r in runs:
            r.bold = bold
    return runs


def caption(container, kind, title, sid="Caption"):
    """'Hình 2.1. Title' / 'Bảng 2.1. Title': chapter number from STYLEREF, counter restarts per chapter."""
    par = add_par(container, sid)
    par.add_run(f"{kind} ").bold = True
    add_field(par, "STYLEREF 1 \\s", "1", bold=True)
    par.add_run(".").bold = True
    add_field(par, f"SEQ {kind} \\* ARABIC \\s 1", "1", bold=True)
    par.add_run(". ").bold = True
    par.add_run(title)
    return par


# ------------------------------------------------------------------ tables
def _set_table_props(table, style_id, widths, center=True):
    tbl = table._tbl
    tblPr = tbl.tblPr
    for tag in ("w:tblStyle", "w:tblW", "w:jc", "w:tblLayout", "w:tblLook"):
        old = tblPr.find(qn(tag))
        if old is not None:
            tblPr.remove(old)
    tblPr.insert(0, parse_xml(f'<w:tblStyle {W} w:val="{style_id}"/>'))
    total = sum(widths)
    tblPr.append(parse_xml(f'<w:tblW {W} w:w="{total}" w:type="dxa"/>'))
    if center:
        tblPr.append(parse_xml(f'<w:jc {W} w:val="center"/>'))
    tblPr.append(parse_xml(f'<w:tblLayout {W} w:type="fixed"/>'))
    tblPr.append(parse_xml(f'<w:tblLook {W} w:val="04A0" w:firstRow="1" w:lastRow="0" w:firstColumn="0" '
                           f'w:lastColumn="0" w:noHBand="1" w:noVBand="1"/>'))
    grid = tbl.tblGrid
    for i, gc in enumerate(grid.findall(qn("w:gridCol"))):
        gc.set(qn("w:w"), str(widths[i]))
    for row in table.rows:
        for i, cell in enumerate(row.cells):
            cell.width = Cm(widths[i] / 567)


def table(container, rows, widths, style_id="BangTieuLuan", header=True, center=True, body_style="NoiDungBang",
          head_style="TieuDeCot", aligns=None):
    """A fixed-layout table; header row repeats on every page and rows never split across pages."""
    t = container.add_table(rows=len(rows), cols=len(widths))
    _set_table_props(t, style_id, widths, center)
    for ri, values in enumerate(rows):
        tr = t.rows[ri]._tr
        trPr = tr.get_or_add_trPr()
        trPr.append(parse_xml(f"<w:cantSplit {W}/>"))
        if header and ri == 0:
            trPr.append(parse_xml(f"<w:tblHeader {W}/>"))
        for ci, value in enumerate(values):
            cell = t.rows[ri].cells[ci]
            par = cell.paragraphs[0]
            set_style(par, head_style if header and ri == 0 else body_style)
            if aligns and not (header and ri == 0) and aligns[ci]:
                par.alignment = aligns[ci]
            if value:
                par.add_run(value)
            tcPr = cell._tc.get_or_add_tcPr()
            tcPr.append(parse_xml(f'<w:vAlign {W} w:val="center"/>'))
    return t


def merge_row(table, row_index):
    row = table.rows[row_index]
    first = row.cells[0]
    first.merge(row.cells[-1])
    return first


# ------------------------------------------------------------------ sections
def end_section(doc):
    """Close the current section on its last paragraph, as Word itself stores a section break.

    (python-docx's add_section appends an extra empty paragraph to hold the break, which can
    spill onto a blank line or page; this keeps the break on real content.)
    """
    body = doc.element.body
    sentinel = body.get_or_add_sectPr()
    last_p = [el for el in body if el.tag == qn("w:p")][-1]
    insert_ordered(last_p.get_or_add_pPr(), copy.deepcopy(sentinel), PPR_ORDER)
    for ref in sentinel.xpath("w:headerReference|w:footerReference"):
        sentinel.remove(ref)


def section_props(section, borders=None, num_fmt=None, num_start=None):
    sectPr = section._sectPr
    if borders:
        insert_ordered(sectPr, parse_xml(borders), SECT_ORDER)
    if num_fmt:
        attrs = f'w:fmt="{num_fmt}"' + (f' w:start="{num_start}"' if num_start is not None else "")
        insert_ordered(sectPr, parse_xml(f"<w:pgNumType {W} {attrs}/>"), SECT_ORDER)


def page_setup(section):
    section.page_width, section.page_height = Cm(21), Cm(29.7)
    section.top_margin, section.bottom_margin = Cm(2.5), Cm(2.5)
    section.left_margin, section.right_margin = Cm(3), Cm(2)
    section.header_distance, section.footer_distance = Cm(1.25), Cm(1.25)
    section.gutter = 0


def drop_header_footer_refs(section):
    sectPr = section._sectPr
    for tag in ("w:headerReference", "w:footerReference"):
        for ref in sectPr.findall(qn(tag)):
            sectPr.remove(ref)


def clear(hf):
    for p in list(hf.paragraphs)[1:]:
        p._p.getparent().remove(p._p)
    p = hf.paragraphs[0]
    for child in list(p._p):
        if child.tag != qn("w:pPr"):
            p._p.remove(child)
    return p


def set_core_properties(doc, title, subject, author, keywords=""):
    cp = doc.core_properties
    now = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0, tzinfo=None)
    cp.title, cp.subject, cp.author, cp.last_modified_by = title, subject, author, author
    cp.keywords, cp.comments, cp.category = keywords, "", ""
    cp.created = cp.modified = now
    cp.revision = 1


def clone(el):
    return copy.deepcopy(el)
