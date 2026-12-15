# Kịch bản và lời nói

Mục lục:
1. Chia thời lượng
2. Cấu trúc cho bài bảo vệ có vấn đáp 1-1
3. Mẫu KICH_BAN.md
4. Lời nói (notes)
5. Câu chữ: những điều nhóm trưởng đã chốt
6. Các kiểu slide đã dùng tốt

## 1. Chia thời lượng

- **Giảng viên chưa cho thời lượng thì tự chọn và nói rõ.** Hai bộ 2026 chọn khoảng 20 phút cho nhóm 4 người:

  | Phần | App | Học máy |
  |---|---|---|
  | Mở đầu | 3 phút | 3,5 phút |
  | Mỗi người | 4 phút | 3,5 phút |
  | Kết | 1 phút | 2,5 phút |

- **Ước số slide:** khoảng 1 phút cho một slide nội dung, 10–15 giây cho slide mở phần, 20 giây cho bìa.
  - App: 24 slide chính và 4 phụ lục (~19,5 phút).
  - Học máy: 26 slide chính và 7 phụ lục (~20 phút).
- **Phụ lục** đặt sau slide cảm ơn, chỉ mở khi được hỏi. Đếm riêng ("PL k / n"), viền khung đổi sang màu `t3` để người trình bày nhận ra.

## 2. Cấu trúc cho bài bảo vệ có vấn đáp 1-1

Giảng viên của cả hai môn hỏi riêng từng người, nên phần của mỗi người phải tự đứng được:
- **Nhận ra được:** mọi slide của một phần mang overline "PHẦN N · HỌ TÊN". Slide mở phần có số lớn, tên phần và dòng "Phụ trách: …".
- **Có việc của chính người đó:** màn hình họ làm, mã họ viết, số test của họ, kết quả thí nghiệm của họ.
- **Có phụ lục mã riêng:** mỗi người một slide mã ở phụ lục để mở khi bị hỏi sâu.
- **Theo thứ tự báo cáo:** thứ tự phần theo chương mục báo cáo. Ví dụ nhóm bốn người: An → Bình → Chi → Dũng. Mở đầu và kết do nhóm trưởng.
- **Có slide đóng góp:** thành viên, phần việc, phần trăm đóng góp. Phần trăm do nhóm trưởng quyết; hai môn 2026 chia đều 25 %.

## 3. Mẫu KICH_BAN.md

```markdown
# Bộ slide môn <Tên môn>: kịch bản từng slide

Khung: <DESIGN.md của bộ này>. Thời lượng ~20 phút: mở đầu 3 phút (<Tên>), mỗi phần 4 phút, kết 1 phút.
N slide chính "NN / N" + k phụ lục "PL i / k".

## Nguồn (chỉ đọc)
- Báo cáo: <đường dẫn + bản>. Số mục, bảng, hình trong lời nói theo bản này.
- Số liệu cho biểu đồ: <đường dẫn CSV>, đọc lúc dựng.
- Mã: <repo> ở <ref>, nguyên dòng.
- Ảnh: <thư mục ảnh chụp máy thật>; đã che biểu tượng cá nhân.

## Quy ước riêng của bộ này
- <màu của chuỗi số liệu, chữ của nhãn kết luận, chữ ở góc khung...>

## Mở đầu: <Tên> (3 phút)
1. **Bìa.** <hình chính>, tên đề tài như bìa báo cáo, thành viên, giảng viên, lớp, nhóm.
2. **Nội dung.** Bốn phần, người phụ trách, thời lượng mỗi phần.
3. **Bài toán.** <hình thật> bên trái; bên phải 3 ý: ... (Xiong 2021; §1.1).
...
## Phần 1: <Tên>, <chủ đề> (4 phút)
7. Mở phần 01.
8. **<Tiêu đề là một câu>.** <hình/biểu đồ>; số: <giá trị> (Bảng 4.1). **Bấm chuột**: <bước hiện thêm>.
...
## Phụ lục (chỉ mở khi được hỏi)
PL1. ...
```

- **Mỗi slide ghi đủ năm thứ:** nội dung; hình; số kèm nguồn (§, Bảng, Hình); các cú bấm; ý chính của lời nói.
- **Gửi kịch bản cho người dùng duyệt nội dung** nếu họ muốn trước khi dựng. Bộ dựng đọc số từ nguồn, kịch bản chỉ nói số nào lên slide nào.

## 4. Lời nói (notes)

Mỗi slide có lời nói theo đúng ba phần. `K.notes(s, tag, script, source)` ghi đúng định dạng, `qa_deck.py` kiểm:
```
[Phần 2 · Lê Văn C · 40 giây]
<lời nói 2–4 câu, giọng của người trình bày phần đó>

Nguồn: <mỗi con số trên slide và trong lời nói lấy từ đâu: §, Bảng, Hình, tệp CSV, phiên đo>
```
- **Lời nói tự nhiên, không liệt kê khô, không dùng thuật ngữ mà không giải thích.** Bản đầu kịch bản môn Xử lý ảnh bị chê "thô, mang tính liệt kê, dùng quá nhiều từ học thuật không đi kèm giải thích". Viết như đang nói với giảng viên: mở bằng ý chính, rồi lý do, rồi con số.
- **Đánh dấu cú bấm ngay trong câu:** "... (Bấm 1) Đường xanh là ...". Số cú bấm phải khớp `click_order.py`.
- **Con số trong lời nói cũng phải có trong nguồn**, cùng cách viết (0,7741, không phải 0.7741).
- **Nguồn không phải báo cáo PDF** (README, tài liệu Markdown, tệp cấu hình): ghi tên tệp và dòng, ví dụ `README.md dòng 3–9`, hoặc tên mục. Phép kiểm §/Bảng/Hình của bộ soát chỉ chạy với PDF báo cáo; số trong tệp Markdown vẫn được kiểm khi khai tệp đó trong `numbers_source`.
- **Giọng nhóm:** "nhóm em", "em". Không nhận công việc nhóm là của một người.

## 5. Câu chữ: những điều nhóm trưởng đã chốt (2026)

Áp dụng cho mọi sản phẩm của nhóm (báo cáo, slide, tài liệu ôn, trang học tập):
- **Không gắn nhãn phần kiểu "V1–V4".** Nó đọc như số phiên bản. Gọi phần theo người và màn hình. Tên định danh trong mã (`v1-cases`) giữ nguyên.
- **Không có số phiên bản hay chữ "nháp"** trên slide và trong lời nói.
- **Không nhắc môn học khác** trong bộ slide của một môn ("thầy cô không quan tâm điều đó"). Mô hình làm từ trước thì giới thiệu là "mô hình nhóm đã xây dựng từ trước".
- **Tên người, học vị, mã lớp, tên khoa đúng như nguồn.** Số nhóm chưa có thì để `[[..]]`; môn không có số nhóm thì bỏ chữ "Nhóm".
- **Ảnh chụp điện thoại** che biểu tượng thông báo cá nhân trên thanh trạng thái (`mask_statusbar.py`, chỉ trên bản sao).
- **Kho mã công khai:** không để lộ IP, số serial thiết bị, ảnh dữ liệu y tế thô.

Mỗi điều cấm cụ thể của một dự án ghi vào `qa.json` (`"forbidden"`) để bộ soát bắt tự động.

## 6. Các kiểu slide đã dùng tốt

| Kiểu | Nội dung | Ghi chú |
|---|---|---|
| Bìa | Hình chính, tên đề tài như bìa báo cáo, thành viên, giảng viên, lớp, nhóm | Fade từ đen; mô hình 3D xoay tới khi bấm |
| Nội dung | Mỗi dòng: số phần, tên phần hoặc câu hỏi, người phụ trách, thời lượng | Đặt tên hình thời lượng `duration*` để bộ soát số bỏ qua |
| Bài toán | Ảnh dữ liệu thật bên trái, 3 ý bên phải, một câu đặt vấn đề | Dẫn nguồn ngoài nếu có |
| Giải pháp | Luồng các màn hoặc bước, mũi tên vẽ dần | Mũi tên nào cũng có nhãn |
| Kiến trúc | Khối, mũi tên có nhãn (giao thức, dữ liệu đi qua) | Một dòng về chế độ chạy không cần máy chủ nếu có |
| Chất lượng | 3–6 số lớn (test, vòng thử máy thật, crash, hiệu năng) | Mỗi số có nguồn |
| Mở phần | Số lớn viền, "Phần N", tên phần, người phụ trách | Morph đổi tư thế vật chính |
| Màn hình + chú thích | Điện thoại lớn, 3 chú thích đánh số theo thứ tự nói | Số đo của màn đó trong lời nói |
| Mã + ghi chú | Khung mã 5–12 dòng nguyên văn, ghi chú "Dòng N" bên phải | Tô dòng chính |
| Biểu đồ | Đường, chấm, dải tin cậy vẽ bằng hình; hiện thêm theo cú bấm | Giữ trục giữa hai slide bằng Morph |
| Kết luận | Nhãn chép đúng cột "Kết luận" của bảng tổng hợp trong báo cáo | `chips_allowed` trong `qa.json` |
| Thành viên | Thẻ người, phần việc, % đóng góp | |
| Cảm ơn / Hỏi đáp | Hình chính về giữa | |
| Phụ lục | Ma trận truy vết, kiểm thử, co giãn màn hình, hiệu năng, mã từng người | Đếm "PL k / n" |
