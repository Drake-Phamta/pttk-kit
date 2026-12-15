# Bộ dựng ppt_kit: cách dùng và các bẫy của PowerPoint

Mục lục:
1. Cách bộ dựng làm việc
2. Theme
3. Deck: vòng đời một bộ slide
4. Chữ
5. Hình, ảnh, quầng sáng, mô hình 3D
6. Điện thoại và chú thích
7. Số lớn, mở phần, nhãn kết luận, bảng
8. Biểu đồ vẽ bằng hình gốc
9. Khung mã
10. Lời nói
11. Các bẫy của PowerPoint đã gặp (đọc trước khi sửa bộ dựng)

Mọi chữ ký hàm đầy đủ nằm trong `scripts/ppt_kit.py` (mỗi hàm có docstring). Ví dụ chạy được: `assets/mau_deck.py`.

## 1. Cách bộ dựng làm việc

- Python điều khiển PowerPoint thật qua COM (pywin32), chạy ẩn. Vì vậy có đủ những gì PowerPoint có: Morph, mô hình 3D, hiệu ứng, nhúng font, xuất PDF/PNG/video. python-pptx không làm được những thứ này.
- **Toạ độ** tính bằng point trên slide 960 × 540. `K.col(i)` là mép trái cột i (0–11); `K.span(n)` là bề rộng n cột kể cả rãnh.
- **Màu** viết bằng tên token của Theme (`"accent"`, `"t2"`) hoặc mã `"rrggbb"`.
- **Morph ghép cặp theo tên.** Hai hình liên tiếp cùng tên bắt đầu bằng `"!!"` là một vật đang di chuyển. `build()` và `on_click()` không gắn hiệu ứng xuất hiện cho hình `"!!"`, vì Morph đưa chúng vào.

## 2. Theme

```python
STYLES = K.type_scale(light="Be Vietnam Pro Light", regular="Be Vietnam Pro", medium="Be Vietnam Pro Medium",
                      semibold="Be Vietnam Pro SemiBold", xbold="Be Vietnam Pro ExtraBold")
THEME = K.Theme(
    colours={"bg": "0a0b0d", "surface": "121419", "raised": "1b1e24", "hair": "262a31",
             "t1": "e8ebef", "t2": "a2a9b3", "t3": "848c97", "accent": "5aa2ff", "warn": "e8a94a",
             **K.SYNTAX_DARK},                       # thêm token riêng: "live", màu chuỗi số liệu...
    styles=STYLES,                                   # đổi vai trò nào thì replace(STYLES["title"], size=34)
    strong={"Be Vietnam Pro": "Be Vietnam Pro Medium", "Be Vietnam Pro Light": "Be Vietnam Pro Medium"},
    keep_together=K.VN_PAIRS + ("tâm nhĩ", "lát cắt"),   # thuật ngữ hai tiếng của đề tài
    metrics={},                                      # font khác Be Vietnam Pro: dán kết quả do_chu.py
)
```
- **Theme thiếu token hay vai trò bắt buộc thì báo lỗi ngay.** Token bắt buộc:
  - `bg surface raised hair t1 t2 t3 accent warn`;
  - 7 màu cú pháp.

  Vai trò bắt buộc: `title overline body small label big caption code corner divider`. `type_scale()` cho đủ, cộng thêm `cover` và `lead`.
- **`metrics`:** `{"Font": K.FaceMetrics(cap=..., table={L: offset})}`. Mặc định là bảng đo của Be Vietnam Pro. Nhiều độ đậm cùng họ thường chung một bảng: `{f: M for f in faces}`.
- **Hai họ font** (ví dụ tiêu đề và số dùng chữ có chân, thân bài dùng chữ không chân):
  ```python
  from dataclasses import replace
  ST = K.type_scale(light="Be Vietnam Pro Light", regular="Be Vietnam Pro", medium="Be Vietnam Pro Medium",
                    semibold="Be Vietnam Pro SemiBold", xbold="Be Vietnam Pro ExtraBold")
  for role in ("cover", "divider", "title", "big"):            # các vai trò đổi sang họ thứ hai
      ST[role] = replace(ST[role], font="Source Serif 4 Display SemiBold")
  SERIF = K.FaceMetrics(cap=..., table={...})                 # in ra bởi: python do_chu.py "Source Serif 4 Display SemiBold"
  THEME = K.Theme(colours=..., styles=ST, metrics={"Source Serif 4 Display SemiBold": SERIF})
  ```
  Đo mỗi họ một lần bằng `do_chu.py`, rồi gộp các bảng in ra vào cùng một `metrics`. Họ nào không khai thì dùng bảng Be Vietnam Pro.

## 3. Deck: vòng đời một bộ slide

```python
with K.Deck(THEME, author="Họ Tên 1, Họ Tên 2", title="Tên đề tài", subject="Tên môn") as deck:
    s = deck.slide(transition="fade")             # bìa: không có section -> không có khung
    s = deck.slide("02 · Kiến trúc")              # Morph 1 s, có khung (vẽ trong finish)
    ...
    deck.finish(frame)                            # frame(slide, section, index, total) của bộ này
    deck.qa()                                     # tương phản, thay ký tự thiếu, tràn chữ, ngắt dòng
    path = deck.save(out / "Slide_....pptx")      # nhúng font, đặt thuộc tính file
    deck.export(out)                              # PDF, png/slide_NN.png, contact_sheet.png
# ra khỏi with: đóng bản trình chiếu, tắt PowerPoint nếu script này mở nó, finalize() file
```
- **Gặp lỗi giữa chừng:** `with` tự đóng PowerPoint, không lưu gì.
- **Hàm `frame` là của từng bộ slide:** góc, số trang, thanh tiến độ. Vẽ sau cùng nên nằm trên ảnh. Đặt tên `"!!..."` để Morph giữ yên hoặc kéo dài thanh tiến độ.
- **`finalize(pptx, author)`** chạy khi đóng:
  - ghi lại người tạo và người sửa cuối thành `author`;
  - biến hiệu ứng `spin()` thành "lặp tới cú bấm sau".

## 4. Chữ

```python
t = K.text(s, x, y, w, "Thân bài có **nhấn**, ==màu nhấn==, [[chờ điền]] và chỉ số P‹D›.", "body")
y2 = K.baseline(t, "body") + 24                       # đường chân chữ dòng cuối -> xếp khối tiếp
yb, shapes = K.title(s, "Một câu nói ra ý", overline="Phần 1 · Tên", name="!!title", overline_name="!!ov")
```
- **`y` là đỉnh chữ hoa của dòng đầu**, không phải mép hộp. Hộp tự cao theo chữ.
- **Đánh dấu trong chữ:**
  - `**nhấn**`: face `strong` của Theme, màu `t1`;
  - `==màu nhấn==`;
  - `[[giữ chỗ]]`: hiện `[giữ chỗ]` màu `warn`;
  - `‹chỉ số dưới›`;
  - `\n`: đoạn mới; `\v`: xuống dòng trong đoạn.
- **`nbsp=True` (mặc định):** nối cặp từ hai tiếng, số với đơn vị, chống chữ trơ cuối đoạn. Đặt `nbsp=False` cho nhãn, mã, dòng đơn.
- **Ghi đè từng chữ:** `colour=`, `size=`, `font=`, `line=`, `tracking=`, `align="left|center|right|justify"`.

## 5. Hình, ảnh, quầng sáng, mô hình 3D

- **Hình cơ bản:**
  - `rect(s, x, y, w, h, fill=, line=, radius=, transparency=)`, `disc(s, cx, cy, d, fill=)`;
  - `hairline(s, x1, y1, x2, y2, colour="hair", arrow="end", dash=4)`, `polyline(s, pts, ...)`;
  - `area(s, pts, fill, transparency)` (đa giác đặc);
  - `picture(s, path, x, y, w=None, h=None)` (đưa w hoặc h, chiều kia theo tỉ lệ).
- **Nhóm:** `group(s, shapes, name=)`. `bundle(s, shapes)` gom các dấu thành một hiệu ứng.
- **Quầng sáng:** `glow(s, cx, cy, d, colour="accent", core=0.22)`. Ảnh PNG tạo một lần, lưu tạm trong `%TEMP%\ppt_kit`. Tối đa một cái mỗi slide.
- **Mô hình 3D:** `model3d(s, "x.glb", x, y, w, h, rot=(rx, ry, rz), name="!!model", spin=False)`.
  - Mô hình nằm gọn trong hộp; `spin=True` thì gọn trong suốt một vòng xoay.
  - Tư thế đẹp tìm bằng cách xuất thử một lưới góc xoay rồi xem. Bộ 2026 dùng RotationX −60, RotationY 135–180.
  - Tạo `.glb` từ dữ liệu: xem `make_atrium_glb.py` trong `vi-du-viewer.md`.

## 6. Điện thoại và chú thích

```python
ph = K.phone(s, "man.png", K.col(5), 44, 452)            # khung + ảnh chụp, tên "!!phone", "!!phone_screen"
steps = K.phone_callouts(s, ph, [
    (960, 335, "right", "Ô tìm kiếm", "Lọc ngay khi gõ."),            # (px, py) là điểm ảnh của ảnh chụp
    (560, 2196, "right", "Thanh điều hướng", "Mục đang mở.", 1940),   # bẻ góc ở hàng 1940 (khoảng trống)
])
K.build(s, [(0.0, hd, "fade"), (0.1, ph.shapes, "fade", 0.5)] + steps)
```
- **`ph.at(px, py)`** đổi điểm ảnh của ảnh chụp sang toạ độ slide. Đổi cỡ điện thoại, chú thích vẫn đúng chỗ.
- **Chú thích đánh số theo thứ tự nói.** Nhãn cách thân máy 24 pt. Chấm đặt ở mép phần tử, đường đi qua chỗ trống của ảnh.
- **Hàm cùng họ:** `callout(...)` cho một chú thích lẻ (có `via=` để bẻ góc); `phone_width(h)` tính bề rộng trước khi đặt.

## 7. Số lớn, mở phần, nhãn kết luận, bảng

- **Số lớn:** `big_number(s, x, y, w, "0,5", "lệch lớn nhất", sub="…", unit="pt")`. Đơn vị nhỏ, màu `t3`.
- **Mở phần:** `section_divider(s, "02", "Phần 2", "Tên phần", "Phụ trách: …")` trả về [số viền, overline, tên, người].
- **Nhãn kết luận:** `chip(s, x, y, "Được ủng hộ", "live", middle=True)` trả về (nhóm, chiều cao). Chữ chép đúng câu của báo cáo.
- **Bảng:** `table_rows(s, x, y, [w1, w2, w3], header, rows, pitch=44)` trả về `Table`.
  - Gồm `.shapes`, `.bottom`, `.mids` (tâm từng hàng, để đặt chip hay dấu), `.xs` (mép cột).
  - Ô một dòng; dài quá thì rút gọn chữ, đừng để ô tự xuống dòng.

## 8. Biểu đồ vẽ bằng hình gốc

```python
sx, sy = K.Scale(1.0, 1.6, x0, x1), K.Scale(0.0, 0.5, bot, top)      # log=True cho trục log
axis = K.y_axis(s, sy, ticks_y, fmt, x0, x1) + K.x_axis(s, sx, bot, ticks_x, fmt, title_words="…")
line = K.series_line(s, [(sx(a), sy(b)) for a, b in data], "accent", 2, dash=None)
dots = K.bundle(s, [K.mark(s, "disc", sx(a), sy(b), "accent") for a, b in data])
ci = K.band(s, upper_pts, lower_pts, "accent", 0.84)
key = K.series_key(s, x0 + 16, top + 14, "disc", "accent", "Tên chuỗi")   # khi không ghi được cạnh đường
```
- **Số liệu đọc từ CSV lúc dựng.** Định dạng số theo báo cáo: viết một hàm `vn(v, d)` như `ml_deck.py` (phẩy thập phân, "−").
- **Trục x mặc định tên `"!!x_..."`** nên đứng yên khi Morph sang slide sau cùng trục. Muốn trục y cũng đứng yên thì đặt `prefix="!!y"`. Bộ soát số liệu bỏ qua nhãn trục (tên có `tick`, `_axis` hoặc bắt đầu bằng `!!y`).
- **Đường dùng hiệu ứng `"wipe"` theo chiều đọc**, dấu dùng `"fade"`. Hiện từng chuỗi bằng `on_click()`.

## 9. Khung mã

```python
lines = K.lines_from_git(repo, "origin/main", "src/x.py", 37, 48)     # hoặc K.lines_from_file(path, a, b)
w = K.code_width(lines, size=12, first=37)
code = K.code_panel(s, K.col(0), 150, w, lines, lang="py", first=37, header="x.py", highlight=(42,), size=12)
steps = K.code_notes(s, K.col(0) + w + 28, 150, K.T().right - K.col(0) - w - 28,
                     [("Dòng 40–42", "Làm gì, vì sao."), ("Dòng 45", "…")])
K.build(s, [(0, hd, "fade"), (0.15, code.shapes, "fade"), (0.45, code.bands, "fade")] + steps)
```
- **Không ngắt dòng.** Dòng nào dài hơn khung thì `code_panel` báo lỗi thay vì ngắt. Nới khung, giảm cỡ (11–12), hoặc chọn đoạn ngắn hơn.
- **`lang`:** `"py"`, `"js"`, `"ts"`, `"mjs"`, hoặc `None` (không tô màu).
- **Tệp có tab** thì báo lỗi, vì tab làm sai phép tính cột.
- **Tên tệp ở tiêu đề khung** là thứ `qa_deck.py` dùng để tìm nguồn và so từng dòng. Tiêu đề giữ nguyên chữ hoa, chữ thường của đường dẫn (không viết hoa) và lớn theo cỡ mã; ghi đường dẫn đầy đủ nếu muốn, ví dụ `src/utils/apiClient.js`.

## 10. Lời nói

`K.notes(s, "Phần 2 · Tên · 40 giây", "Lời nói …", "Bảng 4.1; tệp x.csv")` ghi `[tag]`, lời nói, rồi `Nguồn: …`. Muốn tự do hoàn toàn thì dùng `K.raw_notes(s, text)`, nhưng phải giữ định dạng nếu muốn `qa_deck.py` đạt.

## 11. Các bẫy của PowerPoint đã gặp (đọc trước khi sửa bộ dựng)

| Bẫy | Đã xử lý thế nào |
|---|---|
| Vị trí dòng đầu trong hộp chữ phụ thuộc font và giãn dòng, không trơn: đổi cách đặt quanh L = 1,25 (Be Vietnam Pro, Plus Jakarta Sans) hoặc 1,30–1,35 (Source Sans 3) | Bảng đo theo từng font (`FaceMetrics`), đo bằng `do_chu.py`. Công thức đoán cũ lệch tới 5 pt |
| `TextRange2.GetCharacters`, `GetLines`, `GetRuns` chỉ có khi gắn sớm thư viện Office | `gencache.EnsureModule("{2DF8D04C-…}", 0, 2, 8)` ở đầu `ppt_kit` |
| Đổi `Direction` của Wipe làm mất `Duration` đã đặt | Đặt hướng trước, thời lượng sau |
| Tên hướng của PowerPoint gây nhầm: `msoAnimDirectionDown` hiện là "From Bottom" | `DIRECTIONS` đặt tên theo phía bắt đầu quét: left/right/top/bottom |
| Model3D luôn tự co khung theo mô hình sau mỗi lần xoay | Xoay trước, khóa tỉ lệ, rồi mới co giãn khung |
| Không có thuộc tính "lặp tới cú bấm sau" trong COM | `spin()` ghi số lặp đánh dấu, `finalize()` sửa XML thành `repeatCount="indefinite"` + `onNext` |
| Mỗi lần lưu, PowerPoint ghi tài khoản Office vào người tạo/sửa cuối | `finalize()` ghi lại; `qa_deck.py` kiểm |
| `Fonts(i).Embedded` vẫn báo False ngay sau SaveAs | Đọc danh sách font nhúng từ chính file (`embedded_fonts()`) |
| Bullet của master mặc định gọi Arial, nên Arial bị tính là font "đang dùng" | Deck đặt font bullet = font thân |
| PowerPoint bận vì người dùng đang làm việc trong đó: "Call was rejected by callee" | `com_retry.install()` thử lại tới 3 phút |
| Hai script cùng điều khiển PowerPoint, một bên chết với "The remote procedure call failed" | Khóa chung `acquire_powerpoint()` / `release_powerpoint()` trong mọi script của skill (Deck tự lấy) |
| Tắt PowerPoint rồi mở ngay: lệnh mới bám vào bản đang tắt ("object invoked has disconnected") | `Deck` chờ tiến trình POWERPNT thoát hẳn |
| Font biến thiên, font có tên kiểu lạ (Barlow + "ExtraBold") | `font_vn.py` cảnh báo; thử một slide và xem báo cáo font nhúng |
| Ô mã bị PowerPoint ngắt dòng | Hộp mã tắt WordWrap; `code_panel` từ chối dòng quá dài |
| Một cú bấm trong lúc slide đang tự hiện chỉ làm hiện nốt, không sang slide | Giữ phần tự hiện ≤ 1,6 s (`build()` tự nén lịch) |
| `CreateVideo` ghi khung hình hơi khác số yêu cầu (30 thành 30,3) | Tìm thời điểm theo giây, không theo số thứ tự khung |
| Xuất video PowerPoint trong lúc GPU chạy việc nặng làm tiến trình kia sập (0xC0000409) | Không chạy song song hai việc này |
| PowerPoint 2016 không có Morph và 3D | Hiện ảnh tĩnh và Fade; nói rõ khi bàn giao |
