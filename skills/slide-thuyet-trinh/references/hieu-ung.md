# Chuyển động: Morph, hiện dần, cú bấm, mô hình 3D

Mục lục:
1. Nguyên tắc
2. Chuyển cảnh
3. Morph: nối vật giữa hai slide bằng tên
4. Hiện dần sau chuyển cảnh
5. Hiện theo cú bấm
6. Mô hình 3D xoay
7. Không dùng
8. Kiểm chuyển động

## 1. Nguyên tắc

Chuyển động phải trả lời được câu hỏi "vì sao vật này chuyển như thế". Có ba lý do chính đáng:
1. **Giữ mạch:** vật đi tiếp sang slide sau (Morph).
2. **Dẫn mắt theo thứ tự nói:** tiêu đề → hình → chú thích.
3. **Cho người trình bày giữ nhịp:** hiện bước tiếp theo khi nói tới (cú bấm).

Ngoài ba lý do đó thì đứng yên. Cảm giác "điện ảnh mà điềm tĩnh" của bộ 2026 đến từ việc mọi thứ chỉ mờ dần, quét theo chiều đọc và Morph, không gì bay hay nảy.

## 2. Chuyển cảnh

- **Bìa:** Fade từ đen 0,8 s (`deck.slide(transition="fade")`).
- **Mọi slide khác:** Morph 1,0 s (mặc định của `deck.slide()`). Morph không có cặp tên thì tự mờ chuyển, nên dùng cho mọi slide đều an toàn.

## 3. Morph: nối vật giữa hai slide bằng tên

Hai hình trên hai slide liền nhau có cùng tên bắt đầu bằng `"!!"` thì PowerPoint coi là một vật và tự nội suy vị trí, cỡ, góc xoay, màu.

| Mục đích | Cách làm |
|---|---|
| Khung trang đứng yên, số trang đổi | Hàm `frame` đặt tên `!!c_tl`, `!!c_tr`, `!!c_br`…; thanh tiến độ `!!prog_fill` tự dài ra |
| Tiêu đề và overline giữ chỗ giữa các slide của một phần | `K.title(..., name="!!title", overline_name="!!ov")`; chữ đổi thì Morph chuyển chữ tại chỗ |
| Vật chính đổi tư thế giữa bìa, các slide mở phần và slide kết | Cùng tên `"!!model"`, mỗi slide một góc xoay và vị trí |
| Vật chính bay vào từ ngoài khung | Ở slide trước, đặt vật ngoài mép phải (x ≈ 1010) cùng tên; slide sau đặt vào chỗ |
| Hai biểu đồ cùng trục: trục đứng yên, dữ liệu đổi | `K.x_axis(...)` mặc định `"!!x_..."`; trục y `prefix="!!y"` |
| Điện thoại đi từ slide này sang slide kia | `K.phone(..., name="phone")` tạo `!!phone` và `!!phone_screen` |
| Quầng sáng đi theo vật chính | `K.glow(...)` tên `!!glow` |

- **`build()` và `on_click()` không gắn hiệu ứng xuất hiện cho hình `"!!"`.** Nếu gắn, hình đó sẽ biến mất lúc đầu slide rồi hiện lại, tức là tiêu đề nháy. Lỗi này đã gặp ở bản đầu của bộ 2026.
- **Tên trùng trong cùng một slide làm Morph ghép sai.** Mỗi slide chỉ một hình cho mỗi tên `"!!"`.

## 4. Hiện dần sau chuyển cảnh

```python
K.build(s, [(0.0, head, "fade"), (0.15, phone.shapes, "fade", 0.5), (0.3, rule, "wipe"), (0.45, body, "rise")])
```
- **Mỗi bước gồm** (giây bắt đầu, hình hoặc danh sách hình, hiệu ứng[, thời lượng[, hướng]]). Các bước tính từ lúc chuyển cảnh xong, đọc như một thời gian biểu.
- **Ba hiệu ứng dùng chính:**

  | Hiệu ứng | Dùng cho | Thời lượng |
  |---|---|---|
  | `"fade"` | nhóm chữ | 0,35 s |
  | `"rise"` | tiêu đề lớn | 0,6 s (mờ dần và nhích lên 1,5 % chiều cao slide) |
  | `"wipe"` | đường kẻ, mũi tên, đường biểu đồ | 0,5 s |

- **Hướng quét** là phía bắt đầu quét: `"left"` (mặc định), `"right"`, `"top"`, `"bottom"`. Mũi tên và đường chú thích quét từ gốc về phía nhãn.
- **So le 0,12–0,15 s** giữa các nhóm. Cả slide phải xong trong 1,6 s: `build()` tự nén lịch nếu dài hơn, giữ thứ tự.
- **Lý do giới hạn 1,6 s:** một cú bấm rơi vào lúc slide đang tự hiện chỉ làm hiện nốt, không sang slide. Hiện lâu thì người trình bày bấm "mất" một lần.

## 5. Hiện theo cú bấm

```python
K.build(s, [...phần luôn có...])
K.on_click(s, [(0.0, series2_line, "wipe"), (0.3, series2_marks, "fade")])     # cú bấm 1
K.on_click(s, [(0.0, jump_line, "wipe", 0.4, "top"), (0.25, note, "fade")])    # cú bấm 2
```
- **Chỉ dùng khi người trình bày cần giữ nhịp:** biểu đồ kể từng chuỗi, quy tắc đọc kết quả từng trường hợp, quy trình từng bước. Slide thường thì để tự hiện.
- **Mỗi cú bấm ghi "(Bấm N)" trong lời nói**, và trong kịch bản ghi "**Bấm chuột**". `click_order.py` phải cho đúng số cú bấm đó.

## 6. Mô hình 3D xoay

```python
model = K.model3d(s, glb, 560, 90, 360, 360, (-60, 160, 0), spin=True)
K.spin(s, model, seconds=24)    # một vòng 24 s, đều, lặp tới cú bấm sau
```
- **Chỉ ở bìa** (và nếu muốn, các slide mở phần). Một vòng 24 s là đủ chậm để không làm rối người nghe.
- **Cú bấm đầu tiên rời slide.** Morph đi tiếp từ đúng góc đang xoay nên không bị giật. `click_check.py` kiểm điều này; `click_capture.py` của bộ 2026 chụp từng khung quanh cú bấm.
- **Tư thế ở các slide mở phần nên khác nhau** để Morph xoay vật giữa các phần.
- **PowerPoint 2016** hiện mô hình như ảnh tĩnh.

## 7. Không dùng

- Bay vào, nảy, xoay chữ, phóng to giật, âm thanh, chuyển cảnh lập phương hay lật trang.
- Nhiều quầng sáng; hiệu ứng lặp mãi ngoài mô hình ở bìa.
- Hiệu ứng thoát (biến mất) giữa slide, trừ khi nội dung thật sự thay thế nhau. Khi đó tách slide và dùng Morph thì gọn hơn.

## 8. Kiểm chuyển động

| Công cụ | Xem gì |
|---|---|
| `click_order.py <pptx> [slide]` | Mỗi slide: chuyển cảnh; bước "auto" và từng "click N"; hiệu ứng, độ trễ, thời lượng, tên hình. Đối chiếu với "(Bấm N)" của kịch bản |
| `motion_check.py <pptx> <out>` | `change_KK_LL.png`: 8 khung từ lúc slide KK hiện đủ tới lúc slide LL hiện đủ. Tìm: Morph đi sai đường hay mờ chuyển thay vì di chuyển (tên không khớp), tiêu đề nháy, chữ hiện trước đường kẻ, vật nhảy |
| `click_check.py <pptx> --slide N [--clicks 3]` | Trình chiếu thật trong cửa sổ nhỏ, bấm thử từng cú cách nhau 3 s: slide N phải dừng đúng số cú bấm của kịch bản rồi mới sang slide sau; slide có mô hình xoay sang ngay ở cú đầu |

`motion_check.py` để PowerPoint tự dựng video xem trước (khoảng 6 giây cho 9 slide). Mô hình xoay chỉ được cắt còn một vòng 8 s trong video này, file gốc không đổi. Trong video này các bước bấm tự chạy, nên dải khung của slide có bấm gồm cả các bước đó; kiểm chính các cú bấm bằng `click_check.py`. Muốn ô ảnh to để soi tiêu đề có nháy không: `--height 1080 --tile 2`.
