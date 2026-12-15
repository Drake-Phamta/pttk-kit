# Thiết kế một bộ slide

Mục lục:
1. Tìm hình thức từ chất liệu của đề tài
2. Đề xuất hướng và xin duyệt
3. DESIGN.md của bộ slide
4. Màu
5. Chữ
6. Bố cục
7. Những thứ làm slide trông như template hay "AI slop"
8. Kho ý tưởng yếu tố nhận diện (để gợi ý, không để chép)

## 1. Tìm hình thức từ chất liệu của đề tài

Một bộ slide đẹp nhìn vào là biết nó nói về cái gì. Trước khi chọn màu, trả lời ba câu:
- **Người nghe cần thấy gì tận mắt?** Ví dụ màn hình app chạy trên máy thật, ảnh MRI có viền phân đoạn, đường học của mô hình, sơ đồ hệ thống.
- **Đề tài có những hình ảnh thật nào?**
  - ảnh chụp sản phẩm;
  - dữ liệu vẽ lại được;
  - mô hình 3D dựng từ dữ liệu;
  - mã nguồn;
  - ảnh thiết bị đo.

  Hình thật luôn thắng hình minh họa.
- **Ngành đó nhìn thông tin qua công cụ gì?** Máy xem ảnh y khoa, bảng điều khiển giao dịch, sổ thí nghiệm, bản đồ, trình soạn mã, bản vẽ kỹ thuật. Công cụ đó gợi ra khung, chữ và nhịp của bộ slide.

Ví dụ đã làm, hệ "Viewer" của hai bộ slide 2026:
- Sản phẩm là app xem kết quả phân đoạn tâm nhĩ trên ảnh MRI, nên bộ slide trông như một máy xem ảnh: nền gần đen, chú thích ở bốn góc như DICOM.
- Số trang viết như số lát cắt: "07 / 24" kèm thanh trượt.
- Hình chính là tâm nhĩ trái thật, dựng 3D từ nhãn chuẩn của một ca trong bộ dữ liệu, xoay chậm ở bìa.

Chi tiết ở `vi-du-viewer.md`. Đề tài khác (một app tài chính, một nghiên cứu luật, một hệ thống IoT) phải đi lại đúng đường này để ra hình thức của nó, không mượn khung DICOM.

**Khi sản phẩm đã có bộ màu và font của riêng nó** (ví dụ tệp token của giao diện), bộ đó thắng: dùng đúng màu và font của sản phẩm để slide nối liền với sản phẩm. Nếu nó trùng với bộ mẫu `assets/mau_deck.py` (nền giấy, nhấn ấm), vẫn phải khác bộ mẫu ở khung trang, cách số trang và các yếu tố nhận diện; bộ mẫu chỉ để minh họa cách dùng khối, không phải một giao diện để dùng lại. Font của sản phẩm không có trên máy: chọn font gần nhất có trên máy (đủ tiếng Việt, nhúng được) và ghi rõ trong DESIGN.md.

## 2. Đề xuất hướng và xin duyệt

- **Viết 2–3 hướng**, mỗi hướng gồm:
  - một câu ý tưởng;
  - nền sáng hay tối;
  - màu nhấn;
  - họ font;
  - 2–3 yếu tố nhận diện;
  - vì sao hợp đề tài.
- **Nói rõ điểm được và mất của từng hướng.** Ví dụ: nền tối trông điện ảnh nhưng phòng học sáng làm nền nhạt đi; nền sáng an toàn nhưng phải có yếu tố riêng mới không nhạt nhòa.
- **Dựng 3–5 slide xem trước** cho hướng được chọn (hoặc cho hai hướng để so): bìa, slide nội dung, slide mở phần, một slide hình (điện thoại, biểu đồ hay ảnh dữ liệu). Gửi người dùng file PNG hoặc contact sheet.
- **Chỉ dựng cả bộ khi họ duyệt.** Ở bộ slide 2026, nhóm trưởng duyệt bản xem trước bằng câu "ok duyệt hướng này", kèm ba sửa đổi được áp vào bộ thật: điện thoại to hơn, mã không ngắt dòng chú thích, mũi tên có nhãn.

## 3. DESIGN.md của bộ slide

Viết ngắn (1–2 trang), đặt cạnh mã dựng. Đủ các mục sau:
1. **Ý tưởng và người nghe**: hai câu.
2. **Khổ và lưới**: 960 × 540 pt (16:9); lề trái/phải 56, trên 44, dưới 40; 12 cột, rãnh 16.
3. **Bảng màu**: token → mã màu → dùng cho gì. Token bắt buộc của bộ dựng:
   - `bg`, `surface`, `raised`, `hair`;
   - `t1`, `t2`, `t3`;
   - `accent`, `warn`;
   - màu cú pháp (`SYNTAX_DARK` hoặc `SYNTAX_LIGHT`).
4. **Chữ**: vai trò → font, cỡ, màu, giãn chữ, giãn dòng (bảng; `K.type_scale()` cho sẵn bộ cỡ đã kiểm).
5. **Yếu tố nhận diện**: tối đa 4, mỗi cái nói rõ xuất hiện ở đâu.
6. **Chuyển động**: chuyển cảnh, cách hiện dần, vật nào được Morph nối (tên "!!...").
7. **Bàn giao**: pptx nhúng font, PDF, PNG; phiên bản PowerPoint cần.

## 4. Màu

- **Một màu nhấn**, dùng cho:
  - dòng overline;
  - trạng thái đang chọn;
  - một chữ khóa mỗi slide (nhiều nhất);
  - đường chú thích.

  Màu thứ hai chỉ khi dữ liệu cần (hai chuỗi số liệu, đúng/sai).
- **Ba mức chữ:**
  - `t1`: tiêu đề và số chính;
  - `t2`: thân bài;
  - `t3`: chú thích nhỏ, góc khung.

  Chữ thân bài không bao giờ ở `t3`.
- **Độ tương phản trên nền:** `t1` ≥ 10, `t2` ≥ 7, `t3` và `accent` ≥ 4,5. Ngưỡng cao hơn chuẩn web vì máy chiếu trong phòng sáng ăn mất nhiều tương phản. `deck.qa()` in bảng này; `K.contrast(a, b)` tính cho cặp bất kỳ.
- **Người mù màu:** hai chuỗi số liệu khác nhau cả màu lẫn hình dấu (tròn/vuông/thoi) và kiểu nét (liền/đứt). Màu đúng/sai thêm chữ hoặc dấu.
- **Ảnh và dữ liệu giữ màu của chính nó.** Ví dụ: viền nhãn chuẩn màu cyan và dự đoán màu cam như trong app, TP/FP/FN như màn khảo sát lỗi. Slide dùng lại đúng màu đó để người xem nối được slide với sản phẩm.
- **Quầng sáng (glow)** tối đa một cái mỗi slide, đặt sau vật chính. Không rải khắp nơi.

## 5. Chữ

- **Chọn font bằng `python scripts/font_vn.py`.** Họ font phải đạt cả bốn điều:
  - đủ 134 chữ cái tiếng Việt;
  - nhúng được;
  - tệp tĩnh (không phải font biến thiên);
  - có đủ các độ đậm cần dùng: thường Light hoặc Regular, Medium, SemiBold, ExtraBold.

  Be Vietnam Pro là lựa chọn an toàn đã kiểm. Máy còn có Plus Jakarta Sans, Barlow, Montserrat, Chakra Petch, Source Sans 3/Serif 4, IBM Plex Mono… Luôn chạy `font_vn.py` để xem một họ có đủ độ đậm không: ví dụ EB Garamond và Cormorant Garamond trên máy này chỉ có Medium/SemiBold/Bold, thiếu Regular, nên chỉ dùng được cho tiêu đề.
- **Đo font trước khi dùng.** Font không phải Be Vietnam Pro: chạy `python scripts/do_chu.py "Font"` rồi dán bảng in ra vào `Theme(metrics=...)`.
  - Lý do: PowerPoint đặt dòng đầu khác nhau theo từng font và từng mức giãn dòng. Không đo thì chữ lệch khỏi đường kẻ tới 5 pt.
  - Giữ giãn dòng của các vai trò trên lưới 0,05 của bảng: 1,1 / 1,15 / 1,25 / 1,3 / 1,35.
- **Mã nguồn:** Consolas (có sẵn trên mọi máy Windows có Office; độ rộng một ký tự 0,5498 em). Đổi font mã thì khai `Theme(code_font=..., code_advance=...)`.
- **Bộ cỡ đã kiểm trên máy chiếu** (`K.type_scale`, nhân hệ số `scale` nếu cần):

  | Vai trò | Cỡ (pt) |
  |---|---|
  | bìa | 56 |
  | tiêu đề mở phần | 40 |
  | tiêu đề slide | 30 |
  | dẫn | 20 |
  | thân | 17 |
  | nhãn | 15 |
  | nhỏ | 13 |
  | chú thích | 12 |
  | overline | 10,5 |
  | góc khung | 9 |
  | số lớn | 72 |
  | mã | 13 (11–12 ở slide nhiều mã) |

  Nội dung không nhỏ hơn 12 pt; 9 pt chỉ cho khung trang trí.
- **Quy tắc tiếng Việt:**
  - **Giãn dòng ≥ 1,1** vì dấu chồng lên nhau.
  - **Chữ hoa chỉ cho overline ngắn** (≤ 40 ký tự), không viết hoa cả tiêu đề dài.
  - **Từ hai tiếng không bị tách dòng.** Bộ dựng tự nối bằng dấu cách không ngắt: danh sách `K.VN_PAIRS`, thêm thuật ngữ của đề tài vào `Theme(keep_together=...)`.
  - **Số đi liền đơn vị:** `20 phút`, `4 GB`.
  - **Dòng cuối đoạn không còn trơ một chữ.**
  - **Số viết theo báo cáo:** dấu phẩy thập phân, dấu chấm hàng nghìn, dấu trừ "−" (U+2212).
- **Tiêu đề là một câu nói ra ý chính của slide.** Viết "Hai font gãy ở cùng một chỗ", không viết "Biểu đồ kết quả". Tối đa 2 dòng.
- **Tên đề tài đọc như đề tài sinh viên bình thường:** không câu hỏi tu từ, không khẩu hiệu kèm dấu hai chấm. Nhóm trưởng từng gạt các tên "nghe AI quá".

## 6. Bố cục

- **Mọi thứ bám lưới 12 cột** (`K.col(i)`, `K.span(n)`). Không gì chạm lề an toàn, trừ ảnh tràn viền.
- **Căn theo đỉnh chữ hoa.** `y` trong `K.text()` là nơi chữ hoa bắt đầu, nên chữ thẳng hàng với đường kẻ, chấm tròn, cạnh trên của ảnh. Xếp khối tiếp theo bằng `K.baseline()`.
- **Đường kẻ mảnh thay cho hộp.** Thẻ hay hộp chỉ khi nội dung cần gom (khung mã, thẻ thành viên).
- **Mỗi slide một ý.** Thân bài khoảng ≤ 40 chữ. Danh sách tối đa 4–5 dòng. Còn nhiều hơn thì tách slide hoặc đưa vào lời nói.
- **Điện thoại cao 440–470 pt khi là hình chính.** Tiêu đề khi đó dồn sang 4 cột bên cạnh để điện thoại không che. Chú thích chỉ vào đúng điểm ảnh (`Phone.at()`), gấp khúc qua khoảng trống để không cắt chữ của app.
- **Biểu đồ vẽ bằng hình gốc** (đường, chấm, dải, trục mảnh), không dán ảnh biểu đồ từ báo cáo. Như vậy mới có hiệu ứng thật, Morph được giữa hai slide cùng trục, và rõ trên nền của slide. Tên chuỗi ghi cạnh đường; khi các đường chạy sát nhau thì dùng chú giải `K.series_key()`.
- **Trích mã** chỉ phần chính (5–12 dòng), nguyên dòng, không ngắt dòng; bên cạnh là ghi chú "Dòng N" bằng `K.code_notes()`.

## 7. Những thứ làm slide trông như template hay "AI slop"

Nhóm trưởng từng chê bản đầu của trang học tập là "AI slop". Tránh:
- quầng sáng, dải màu loang khắp nơi; nhiều màu nhấn; chữ gradient;
- biểu tượng kho, emoji, hình minh họa người hoạt hình, ảnh kho;
- ba thẻ đều nhau mỗi thẻ một biểu tượng và một dòng chung chung;
- viết hoa khắp nơi, căn giữa mọi thứ, đổ bóng chữ, viền dày;
- tiêu đề trống nghĩa ("Giới thiệu", "Tổng quan", "Kết luận" đứng một mình);
- gạch đầu dòng 6–8 ý mỗi slide; câu sáo ("giải pháp toàn diện", "tối ưu vượt trội");
- hiệu ứng bay, nảy, xoay chữ, âm thanh; mô hình 3D trang trí không gắn với dữ liệu.

## 8. Kho ý tưởng yếu tố nhận diện (để gợi ý, không để chép)

- **Khung trang** mượn từ công cụ của ngành: góc DICOM, lề sổ thí nghiệm, thanh trạng thái của trình soạn mã, khung bản đồ có thước tỉ lệ.
- **Số trang** viết theo ngôn ngữ của đề tài: số lát cắt, số trang sổ, mốc thời gian.
- **Hình chính sinh từ dữ liệu**: mô hình 3D, ảnh dữ liệu có lớp phủ, mạng lưới, bản đồ nhiệt.
- **Sản phẩm thật** trong khung thiết bị, có chú thích đánh số.
- **Số mở phần cỡ lớn chỉ có viền**; Morph đổi tư thế vật chính giữa các phần.
- **Nhãn kết luận** chép đúng câu chữ của báo cáo, màu theo kết luận.
- **Thẻ thành viên** cùng phần việc và phần trăm đóng góp.
