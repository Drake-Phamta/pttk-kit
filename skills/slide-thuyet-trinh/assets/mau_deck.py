"""Mẫu bộ slide dựng bằng ppt_kit: chép file này sang thư mục làm việc rồi sửa thành bộ slide của mình.

Usage: python mau_deck.py [--out DIR] [--glb model.glb] [--no-export]

Nine slides, one per kind of building block, in a light "paper" theme with Plus Jakarta Sans: on purpose NOT the
dark "Viewer" look of the 2026 course decks, to show that the look belongs to each deck. Replace the theme, the
frame and the slides; keep the structure:
  THEME          colours, type scale, faces (+ their measured metrics when the face is not Be Vietnam Pro)
  frame()        what every content slide carries (here: corner labels and a progress line with a counter)
  one function per slide, in speaking order, each ending with build()/on_click() and notes()
  main()         Deck -> slides -> finish(frame) -> qa() -> save() -> export()
The numbers on slides 4-5 are real: the line-placement tables that do_chu.py measured for two faces.
Output: <out>/MauBoSlide.pptx (fonts embedded), .pdf, png/slide_NN.png, contact_sheet.png.
"""
import argparse
import os
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def skill_dir() -> Path:
    """The skill folder, wherever this file was copied to: next to it (inside the skill), $SLIDE_SKILL, or the
    usual place ~/.claude/skills/slide-thuyet-trinh."""
    candidates = [Path(__file__).resolve().parents[1], Path(os.environ.get("SLIDE_SKILL", "")),
                  Path.home() / ".claude" / "skills" / "slide-thuyet-trinh"]
    for c in candidates:
        if str(c) and (c / "scripts" / "ppt_kit.py").exists():
            return c
    sys.exit("slide-thuyet-trinh not found: set SLIDE_SKILL to the skill folder")


SKILL = skill_dir()
sys.path.insert(0, str(SKILL / "scripts"))
import fontinfo  # noqa: E402
import ppt_kit as K  # noqa: E402

# ================================================================ theme: decide this per deck (references/thiet-ke.md)
FACE = {"regular": "Plus Jakarta Sans", "medium": "Plus Jakarta Sans Medium",
        "semibold": "Plus Jakarta Sans SemiBold", "xbold": "Plus Jakarta Sans ExtraBold"}
PJS = K.FaceMetrics(cap=0.7438, table={  # do_chu.py "Plus Jakarta Sans" (all four weights measured alike)
    1.0: 0.0438, 1.05: 0.0938, 1.1: 0.1438, 1.15: 0.1938, 1.2: 0.2438, 1.25: 0.1938, 1.3: 0.2313, 1.35: 0.2688,
    1.4: 0.3063, 1.45: 0.3438, 1.5: 0.3813, 1.55: 0.4188, 1.6: 0.4563})
COLOURS = {
    "bg": "f5f1e8", "surface": "ebe5d8", "raised": "e0d8c8", "hair": "d4cbb8",
    "t1": "1c1b19", "t2": "4a4640", "t3": "6f685d",
    "accent": "b4471f", "warn": "a16207", "live": "2f7d4a", "second": "2f5d8a",
    **K.SYNTAX_LIGHT,
}
STYLES = K.type_scale(light=FACE["regular"], regular=FACE["regular"], medium=FACE["medium"],
                      semibold=FACE["semibold"], xbold=FACE["xbold"])
THEME = K.Theme(colours=COLOURS, styles=STYLES, strong={FACE["regular"]: FACE["semibold"]},
                metrics={f: PJS for f in FACE.values()},
                keep_together=K.VN_PAIRS + ("giãn dòng", "hộp chữ", "chữ hoa", "bộ dựng", "bộ soát"))
AUTHOR = "Nhóm [..]"           # the team as it should appear in File > Info (finalize() writes it)
DECK_TITLE = "Mẫu bộ slide"
MAIN = 9                        # slides counted "NN / 09"; an appendix would follow them


# ================================================================ frame: this deck's own furniture
def frame(slide, section, index, total):
    """Corner labels top left/right, a full-width progress line at the bottom with the counter at its end.
    Names start with "!!" so Morph keeps them still (and grows the fill) from slide to slide."""
    x0, x1, y = K.T().margin_x, K.T().right, 506
    K.text(slide, x0, 24, 300, DECK_TITLE, "corner", name="!!c_tl", nbsp=False)
    K.text(slide, x1 - 360, 24, 360, section, "corner", align="right", name="!!c_tr", nbsp=False)
    K.text(slide, x1 - 80, y + 10, 80, f"**{index:02d}** / {min(total, MAIN):02d}", "corner", align="right",
           name="!!c_br", nbsp=False)
    K.rect(slide, x0, y, x1 - x0 - 96, 1.5, fill="hair", name="!!prog_track")
    K.rect(slide, x0, y, max(1.5, (x1 - x0 - 96) * index / MAIN), 1.5, fill="accent", name="!!prog_fill")


def head(s, words, overline):
    """Overline + title, named so Morph holds them still between slides of one part."""
    return K.title(s, words, overline=overline, name="!!title", overline_name="!!ov")


# ================================================================ slides
def s01_cover(deck, glb):
    s = deck.slide(transition="fade")
    x = K.col(0)
    over = K.text(s, x, 118, K.span(7), "Mẫu · bộ dựng slide", "overline", nbsp=False)
    title = K.text(s, x, 148, K.span(7), "Một bộ slide\vdựng bằng mã", "cover", nbsp=False)
    sub = K.text(s, x, K.baseline(title, "cover") + 34, K.span(6),
                 "Chữ đứng đúng chỗ, số có nguồn, hiệu ứng có chủ đích", "lead")
    rule_y = K.baseline(sub, "lead") + 30
    rule = K.hairline(s, x, rule_y, x + K.span(5), rule_y)
    meta = K.text(s, x, rule_y + 22, K.span(6), "Nhóm [[..]] · Lớp [[..]]\vGiảng viên: [[..]]", "small",
                  colour="t3", nbsp=False)
    steps = [(0.0, over, "rise"), (0.15, title, "rise"), (0.3, sub, "rise"), (0.5, rule, "wipe"), (0.65, meta, "fade")]
    if glb:
        K.glow(s, 735, 270, 560)
        model = K.model3d(s, glb, 560, 90, 360, 360, (-60, 160, 0), spin=True)
        K.build(s, steps)
        K.spin(s, model)
    else:  # a type specimen: the face of this deck, with its Vietnamese marks
        K.glow(s, 745, 250, 520, core=0.16)
        spec = K.text(s, 600, 150, 300, "Ầệ", "cover", size=190, tracking=-6, line=1.0, nbsp=False,
                      name="!!specimen")
        cap = K.text(s, 606, 404, 300, "Plus Jakarta Sans · đủ 134 chữ cái tiếng Việt", "caption", nbsp=False)
        K.build(s, steps + [(0.4, cap, "fade")])
        _ = spec
    K.notes(s, "Mở đầu · [[Tên]] · 20 giây",
            "Chào thầy cô. Đây là bộ slide mẫu của bộ dựng: mỗi slide trình bày một loại khối, để nhóm chép "
            "sang bộ slide thật rồi thay chủ đề, màu và nội dung.",
            "tên font và số chữ cái: scripts/font_vn.py (fontinfo.VIETNAMESE, 134 chữ).")


def s02_agenda(deck):
    s = deck.slide("Nội dung")
    y, hd = head(s, "Bốn phần, bốn người", "Nội dung")
    rows = [("01", "Chữ đứng đúng chỗ", "[[Thành viên 1]]"), ("02", "Số có nguồn", "[[Thành viên 2]]"),
            ("03", "Mã nguyên dòng", "[[Thành viên 3]]"), ("04", "Soát trước khi nộp", "[[Thành viên 4]]")]
    steps, yy = [(0.0, hd, "fade")], 170
    for k, (no, part, who) in enumerate(rows):
        rl = K.hairline(s, K.col(0), yy, K.T().right, yy)
        n = K.text(s, K.col(0), yy + 22, 60, no, "label", colour="accent", nbsp=False, name=f"partno{k}")
        t = K.text(s, K.col(1), yy + 20, K.span(5), part, "label", size=20)
        w = K.text(s, K.col(7), yy + 23, K.span(3), who, "body", size=15, nbsp=False)
        d = K.text(s, K.col(10), yy + 23, K.span(2), "4 phút", "body", size=15, colour="t3", align="right",
                   name=f"duration{k}")
        steps.append((0.15 + 0.12 * k, [rl, n, t, w, d], "fade"))
        yy += 70
    steps.append((0.7, K.hairline(s, K.col(0), yy, K.T().right, yy), "wipe"))
    K.build(s, steps)
    K.notes(s, "Mở đầu · [[Tên]] · 30 giây",
            "Bài gồm bốn phần, mỗi bạn trình bày phần mình làm khoảng bốn phút, nên khi thầy cô hỏi riêng từng "
            "người thì phần của người đó đứng riêng được.",
            "phân công và thời lượng theo kịch bản slide (KICH_BAN.md của bộ slide thật).")


def s03_part1(deck):
    s = deck.slide("01 · Chữ đứng đúng chỗ")
    shapes = K.section_divider(s, "01", "Phần 1", "Chữ đứng đúng chỗ", "Phụ trách: [[Thành viên 1]]")
    K.build(s, [(0.0, shapes[0], "fade", 0.6), (0.2, shapes[1:], "rise")])
    K.notes(s, "Phần 1 · [[Thành viên 1]] · 10 giây",
            "Phần một: vì sao bộ dựng phải đo font trước khi đặt chữ, và đo được những gì trên PowerPoint thật.",
            "scripts/do_chu.py và bảng DEFAULT_METRICS trong scripts/ppt_kit.py.")


def s04_numbers(deck):
    s = deck.slide("01 · Chữ đứng đúng chỗ")
    y, hd = head(s, "Ba con số của một lần đo", "Phần 1 · [[Thành viên 1]]")
    cols = [("0,5", "pt", "lệch lớn nhất", "khi tra bảng đo, chữ từ 17 tới 80 pt"),
            ("13", None, "mức giãn dòng", "từ 1,0 tới 1,6, cách nhau 0,05"),
            ("4", "px/pt", "độ phân giải đo", "ảnh slide xuất ở 3840 × 2160")]
    steps = [(0.0, hd, "fade")]
    for k, (v, unit, lab, sub) in enumerate(cols):
        x = K.col(4 * k)
        steps.append((0.2 + 0.15 * k, K.big_number(s, x, 200, K.span(4) - 10, v, lab, sub=sub, unit=unit), "rise"))
    line = K.text(s, K.col(0), 410, K.span(10),
                  "Công thức đoán trước đó lệch **1,25 pt** ở chữ 17 pt và **5,25 pt** ở chữ 80 pt, cùng giãn "
                  "dòng 1,3.", "body")
    steps.append((0.8, line, "fade"))
    K.build(s, steps)
    K.notes(s, "Phần 1 · [[Thành viên 1]] · 40 giây",
            "Bộ dựng đặt chữ theo đỉnh chữ hoa. Khi tra bảng đo, lệch lớn nhất còn 0,5 pt, mắt không thấy. Bảng "
            "có 13 mức giãn dòng, đo ở độ phân giải 4 điểm ảnh mỗi pt. Công thức đoán dùng trước đó lệch 1,25 pt "
            "ở chữ thân bài 17 pt và 5,25 pt ở chữ 80 pt, cùng giãn dòng 1,3.",
            "do_chu.py chạy ngày 22/11/2026 trên Be Vietnam Pro: lệch lớn nhất 0,50 pt khi tra bảng; lần đo "
            "công thức cũ (khoảng dòng trừ cỡ chữ) cho 1,25 pt ở 17 pt và 5,25 pt ở 80 pt, giãn dòng 1,3.")


def s05_chart(deck):
    s = deck.slide("01 · Chữ đứng đúng chỗ")
    y, hd = head(s, "Hai font gãy ở cùng một chỗ", "Phần 1 · [[Thành viên 1]]")
    x0, x1, top, bot = 150, 640, 188, 440
    sx, sy = K.Scale(1.0, 1.6, x0, x1), K.Scale(0.0, 0.5, bot, top)
    fmt = lambda v: f"{v:.1f}".replace(".", ",")  # noqa: E731
    axis = K.y_axis(s, sy, [0.0, 0.1, 0.2, 0.3, 0.4, 0.5], fmt, x0, x1) + \
        K.x_axis(s, sx, bot, [1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6], fmt, title_words="giãn dòng L = khoảng dòng / cỡ chữ")
    ytitle = K.text(s, x0 - 70, top - 30, 260, "đỉnh chữ hoa dưới mép hộp (em)", "caption", nbsp=False)
    series = []  # the two lines run together past 1,25, so their names go in keys, not at the line ends
    for k, (table, colour, kind, name) in enumerate(((K.DEFAULT_METRICS.table, "accent", "disc", "Be Vietnam Pro"),
                                                     (PJS.table, "second", "square", "Plus Jakarta Sans"))):
        pts = [(sx(L), sy(v)) for L, v in sorted(table.items())]
        left = [p for (L, _), p in zip(sorted(table.items()), pts) if L <= 1.2]
        right = [p for (L, _), p in zip(sorted(table.items()), pts) if L >= 1.25]
        lines = [K.series_line(s, left, colour, 2), K.series_line(s, right, colour, 2)]
        marks = K.bundle(s, [K.mark(s, kind, px, py, colour, 8) for px, py in pts])
        key = K.series_key(s, x0 + 16, top + 14 + 22 * k, kind, colour, name, font=FACE["semibold"])
        series.append((lines, marks, key))
    jx = sx(1.225)
    jump = K.hairline(s, jx, top - 6, jx, bot, colour="t3", weight=1, dash=4)
    note = K.text(s, jx + 10, top + 2, 230, "giữa 1,20 và 1,25: dòng đầu bị đặt lại", "small", colour="t1")
    side = K.text(s, K.col(9) + 10, 290, K.span(3) - 10,
                  "Với hai font này, từ 1,25 đường chân chữ nằm ở 0,75 khoảng dòng. Font khác gãy chỗ khác, "
                  "nên phải đo từng font.", "small")
    K.build(s, [(0.0, hd, "fade"), (0.15, axis + [ytitle], "fade"), (0.4, series[0][0], "wipe"),
                (0.7, [series[0][1]] + series[0][2], "fade")])
    K.on_click(s, [(0.0, series[1][0], "wipe"), (0.3, [series[1][1]] + series[1][2], "fade")])
    K.on_click(s, [(0.0, jump, "wipe", 0.4, "top"), (0.25, [note, side], "fade")])
    K.notes(s, "Phần 1 · [[Thành viên 1]] · 50 giây",
            "Trục ngang là giãn dòng, trục dọc là khoảng cách từ mép trên hộp chữ tới đỉnh chữ hoa, tính theo cỡ "
            "chữ. Đường cam là Be Vietnam Pro. (Bấm 1) Đường xanh là Plus Jakarta Sans: cùng dáng, khác độ cao. "
            "(Bấm 2) Cả hai gãy giữa 1,20 và 1,25. Source Sans 3 thì gãy giữa 1,30 và 1,35, nên bộ dựng đo bảng "
            "cho từng font chứ không dùng một công thức chung.",
            "DEFAULT_METRICS (Be Vietnam Pro) trong scripts/ppt_kit.py và bảng PJS trong assets/mau_deck.py; "
            "Source Sans 3 cũng đo bằng do_chu.py; cả ba ngày 22/11/2026.")


def s06_code(deck):
    s = deck.slide("01 · Chữ đứng đúng chỗ")
    y, hd = head(s, "Bộ dựng tra bảng, không đoán", "Phần 1 · [[Thành viên 1]]")
    src = SKILL / "scripts" / "ppt_kit.py"
    lines_all = src.read_text(encoding="utf8").splitlines()
    first = next(i for i, ln in enumerate(lines_all, 1) if ln.strip().startswith("def offset(self, L"))
    last = first + 10
    lines = K.lines_from_file(src, first, last)
    w = K.code_width(lines, size=12, first=first)
    code = K.code_panel(s, K.col(0), 150, w, lines, lang="py", first=first, header="ppt_kit.py",
                        highlight=(first + 8, first + 9), size=12)
    rx = K.col(0) + w + 28
    notes_steps = K.code_notes(s, rx, 150, K.T().right - rx, [
        (f"Dòng {first + 2}–{first + 5}", "Ngoài khoảng đã đo: kéo dài theo hai đầu."),
        (f"Dòng {first + 6}–{first + 9}", "Trong khoảng: nội suy thẳng giữa hai mức gần nhất."),
    ])
    K.build(s, [(0.0, hd, "fade"), (0.15, code.shapes, "fade"), (0.45, code.bands, "fade")] + notes_steps)
    K.notes(s, "Phần 1 · [[Thành viên 1]] · 40 giây",
            "Đây là đoạn mã tra bảng, chép nguyên dòng từ ppt_kit.py. Ngoài khoảng đã đo thì kéo dài theo hai đầu, "
            "trong khoảng thì nội suy giữa hai mức gần nhất, dòng được tô là phép nội suy.",
            "scripts/ppt_kit.py, hàm FaceMetrics.offset (số dòng lấy lúc dựng, qa_deck.py so từng dòng).")


def mock_screenshot(path: Path):
    """A plain app screen drawn here, so the sample needs no real screenshot. Use real ones in a real deck."""
    W, H = 1080, 2340
    im = Image.new("RGB", (W, H), (250, 250, 247))
    d = ImageDraw.Draw(im)
    reg = str(fontinfo.find(FACE["regular"]).path)
    semi = str(fontinfo.find(FACE["semibold"]).path)
    f_s, f_m, f_l = ImageFont.truetype(reg, 34), ImageFont.truetype(reg, 40), ImageFont.truetype(semi, 64)
    d.text((60, 40), "9:41", font=f_s, fill=(30, 30, 30))
    d.rounded_rectangle((900, 52, 1010, 80), 8, outline=(30, 30, 30), width=3)
    d.text((60, 170), "Danh sách", font=f_l, fill=(28, 27, 25))
    d.rounded_rectangle((60, 290, 1020, 380), 45, fill=(236, 231, 220))
    d.text((110, 312), "Tìm theo tên", font=f_m, fill=(120, 114, 104))
    for k, (name, val) in enumerate((("Mục thứ nhất", 0.92), ("Mục thứ hai", 0.71), ("Mục thứ ba", 0.55),
                                     ("Mục thứ tư", 0.38))):
        y0 = 450 + k * 330
        d.rounded_rectangle((60, y0, 1020, y0 + 290), 36, fill=(255, 255, 255), outline=(222, 214, 200), width=3)
        d.text((110, y0 + 50), name, font=ImageFont.truetype(semi, 48), fill=(28, 27, 25))
        d.rounded_rectangle((110, y0 + 170, 970, y0 + 190), 10, fill=(232, 226, 214))
        d.rounded_rectangle((110, y0 + 170, 110 + int(860 * val), y0 + 190), 10, fill=(180, 71, 31))
        d.text((110, y0 + 210), f"{int(val * 100)} %", font=f_s, fill=(110, 104, 94))
    d.rectangle((0, 2150, W, H), fill=(255, 255, 255))
    d.line((0, 2150, W, 2150), fill=(222, 214, 200), width=3)
    for k, t in enumerate(("Tổng quan", "Danh sách", "Cài đặt")):
        d.text((90 + k * 340, 2220), t, font=f_m, fill=(180, 71, 31) if k == 1 else (110, 104, 94))
    im.save(path)
    return path


def s07_phone(deck, assets):
    s = deck.slide("02 · Số có nguồn")
    # A full-height phone needs the title out of its way: title and words in the left four columns.
    y, hd = K.title(s, "Chú thích chỉ vào đúng điểm ảnh", overline="Phần 2 · [[Thành viên 2]]", w=K.span(4))
    body = K.text(s, K.col(0), y + 28, K.span(4),
                  "Toạ độ lấy theo điểm ảnh của ảnh chụp, nên đổi cỡ điện thoại thì chú thích vẫn đúng chỗ.", "small")
    cap = K.text(s, K.col(0), 470, K.span(4), "Ảnh minh họa vẽ bằng mã", "caption", nbsp=False)
    shot = mock_screenshot(assets / "man_hinh_mau.png")
    ph = K.phone(s, shot, K.col(5), 44, 440, body="t1", border="t1")  # ends above the progress line
    steps = [(0.0, hd, "fade"), (0.1, ph.shapes, "fade", 0.5), (0.2, [body, cap], "fade")]
    steps += K.phone_callouts(s, ph, [
        (960, 335, "right", "Ô tìm kiếm", "Lọc ngay khi gõ, không cần nút."),
        (900, 630, "right", "Thanh tiến độ", "Độ dài theo giá trị, màu nhấn của app."),
        (560, 2196, "right", "Thanh điều hướng", "Mục đang mở mang màu nhấn.", 1940),  # dot above the label
    ], t0=0.5, width=210)
    K.build(s, steps)
    K.notes(s, "Phần 2 · [[Thành viên 2]] · 40 giây",
            "Điện thoại là khung vẽ quanh ảnh chụp màn hình thật. Mỗi chú thích chỉ vào một điểm ảnh của ảnh chụp, "
            "nên đổi kích thước điện thoại thì chú thích vẫn đúng chỗ. Chú thích thứ ba gấp khúc để không cắt qua "
            "chữ của app.",
            "ảnh minh họa tạo bởi mock_screenshot() trong assets/mau_deck.py; bộ slide thật dùng ảnh chụp máy thật "
            "đã che biểu tượng cá nhân (scripts/mask_statusbar.py).")


def s08_table(deck):
    s = deck.slide("04 · Soát trước khi nộp")
    y, hd = head(s, "Bộ soát nói gì trước khi nộp", "Phần 4 · [[Thành viên 4]]")
    rows = [("notes", "Mỗi slide có lời nói và dòng Nguồn"), ("glyphs", "Mọi chữ có trong font đang dùng"),
            ("numbers", "Mọi con số có trong báo cáo"), ("code", "Mã trên slide là nguyên dòng của tệp")]
    tb = K.table_rows(s, K.col(0), 170, [150, 480, 170], ["Kiểm", "Nội dung", "Kết quả"], rows, size=15,
                      pitch=44, strong_first=True)
    steps = [(0.0, hd, "fade"), (0.2, tb.shapes, "fade")]
    for k, (name, _) in enumerate(rows):
        tone, words = ("warn", "Cần nguồn") if name == "numbers" else ("live", "Đạt")
        g, _h = K.chip(s, tb.xs[2], tb.mids[k], words, tone, w_max=170, size=12, middle=True)
        steps.append((0.5 + 0.12 * k, g, "fade"))
    K.build(s, steps)
    K.notes(s, "Phần 4 · [[Thành viên 4]] · 40 giây",
            "Bộ soát đọc thẳng tệp pptx. Bốn dòng này là bốn phép kiểm chính; dòng con số báo cần nguồn khi slide "
            "có một số không tìm thấy trong báo cáo, và phải sửa trước khi nộp.",
            "scripts/qa_deck.py (các phép kiểm notes, glyphs, numbers, code).")


def s09_close(deck, glb):
    s = deck.slide("Kết")
    K.glow(s, 480, 250, 640, core=0.14)
    t = K.text(s, 0, 190, K.T().width, "Cảm ơn thầy cô\vđã lắng nghe", "cover", align="center", nbsp=False)
    q = K.text(s, 0, K.baseline(t, "cover") + 40, K.T().width, "Hỏi & đáp", "overline", align="center", nbsp=False)
    K.build(s, [(0.0, t, "rise"), (0.3, q, "fade")])
    K.notes(s, "Kết · [[Tên]] · 15 giây",
            "Chúng em xin cảm ơn thầy cô đã lắng nghe, và xin nhận câu hỏi. Các slide phụ lục chỉ mở khi được hỏi.",
            "không có số liệu trên slide này.")


# ================================================================ build
def main():
    ap = argparse.ArgumentParser(description="build the sample deck")
    ap.add_argument("--out", type=Path, default=Path.cwd() / "out_mau")
    ap.add_argument("--glb", type=Path, help="a .glb 3-D model for the cover (optional)")
    ap.add_argument("--no-export", action="store_true", help="save the .pptx only")
    a = ap.parse_args()
    assets = a.out / "_assets"
    assets.mkdir(parents=True, exist_ok=True)
    with K.Deck(THEME, author=AUTHOR, title=DECK_TITLE, subject="Mẫu bộ dựng slide") as deck:
        s01_cover(deck, a.glb)
        s02_agenda(deck)
        s03_part1(deck)
        s04_numbers(deck)
        s05_chart(deck)
        s06_code(deck)
        s07_phone(deck, assets)
        s08_table(deck)
        s09_close(deck, a.glb)
        assert deck.pres.Slides.Count == MAIN, deck.pres.Slides.Count
        deck.finish(frame)
        deck.qa()
        path = deck.save(a.out / "MauBoSlide.pptx")
        if not a.no_export:
            deck.export(a.out)
    print("done", path, f"{path.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
