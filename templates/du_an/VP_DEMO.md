# Thao tác Visual Paradigm khi demo với thầy

Tài liệu riêng để tập trước buổi thi; in ra giấy hoặc mở trên điện thoại. Số trang là trang của
`Bai_nop/<tên file>.pdf` (<số> trang). Mọi thao tác ở mục 3 đến 5 phải do **chính bạn** bấm thử trên máy sẽ mang đi
thi, ghi ngày và phiên bản VP vào cột "Đã thử".

## 0. Kịch bản theo 5 tiêu chí trên bảng của thầy

Thầy chấm 5 dòng: (1) biểu đồ lớp phân tích có kế thừa, (2) Data Model → DB, (3) Class Design = lớp phân tích +
method, (4) Layer → sinh code, (5) Code + Demo. Mỗi dòng: mở trang trong bài, mở VP, nói một câu, làm một thao tác.

| # | Mở trong bài | Mở trong VP / app | Nói (một câu, lời của bạn) | Thao tác nếu thầy bảo làm |
|---|---|---|---|---|
| 1 | Hình <...> (tr. <...>) | `vp/1_Analysis.vpp` → <mã lớp phân tích> | "<các lớp con> kế thừa <lớp cha>; lớp phân tích chưa có kiểu, chưa có id." | chỉ mũi tên tam giác rỗng (generalization) từ lớp con lên lớp cha |
| 2 | Hình <data model> → Hình <ba bước Synchronize> → Hình <ERD sinh ra> → mục <Data Model → DB> (tr. <...>) | `vp/2_DataModel_truoc_sync.vpp` → <mã data model> | "Data model là lớp phân tích thêm kiểu, id, multiplicity, role name, ORM; ERD do Synchronize sinh, DDL do Generate Database viết." | mục 3 và 4 bên dưới |
| 3 | mục <Class Design> (tr. <...>), Hình <...> | `vp/3_Design.vpp` → <mã lớp thiết kế> | "Class design giữ các lớp của data model và thêm method có tham số, kiểu trả về." | chuột phải một lớp → Open Specification → tab Operations |
| 4 | mục <Layer> (tr. <...>) → mục <Code Generated> (tr. <...>) | `vp/3_Design.vpp` → <mã sơ đồ tầng> | "Mỗi lớp nằm trong một tầng; code sinh từ các lớp đã xếp tầng bằng Instant Generator." | mục 5 bên dưới; mở một file sinh ra (ví dụ lớp con có `extends <lớp cha>`) |
| 5 | mục <Code> (tr. <...>), hình code cạnh màn hình | app đang chạy + trình soạn code | "Code theo đúng package của thiết kế, SQL dùng đúng tên bảng VP sinh." | chạy một luồng trọn vẹn, có một trường hợp lỗi |

Câu mở đầu (sửa theo bài của bạn): *"Sau buổi <...> em đã bổ sung bài. Bảng <...> ở trang <...> liệt kê từng thay
đổi, nằm ở mục nào và vì sao: dòng đầu là câu thầy hỏi lần trước; các dòng còn lại theo những câu trong ngân hàng câu
hỏi. Trong bài, chữ đỏ là phần mới hoặc đã sửa."*

## 1. Ba file mô hình

Mở file bằng **Project → Open** trong VP đang chạy. Mỗi lúc chỉ một cửa sổ VP: nháy đúp file `.vpp` khi VP đang mở có
thể dừng ở "Workspace in use" (bấm OK, Cancel, rồi mở bằng Project → Open). Lỡ bấm thử lung tung: đóng file, chọn
**không lưu**, mở lại.

| File | Nội dung | Chương |
|---|---|---|
| `vp/1_Analysis.vpp` (<số> sơ đồ) | 1 Requirements: BPMN As-Is, To-Be, use case; 2 Analysis: activity, ngữ cảnh, DFD mức 1, lớp phân tích; 3 AI | 1, 2, 3 |
| `vp/2_DataModel.vpp` (<số> sơ đồ) | file 1 + 4 Data Model: lớp ORM, ERD do Synchronize sinh | 4 |
| `vp/3_Design.vpp` (<số> sơ đồ) | file 2 + 5 Design: lớp thiết kế, tầng, package, sequence | 5 |
| `vp/2_DataModel_truoc_sync.vpp` | **file tập dượt**: như file 2 nhưng chưa có ERD | demo |

## 2. Từ lớp phân tích sang data model (câu thầy hay hỏi)

Câu trả lời ngắn (lời của bạn): *"Em giữ nguyên các lớp phân tích và thêm năm thứ để VP sinh được bảng: kiểu và id,
multiplicity của thuộc tính, multiplicity và role name ở hai đầu liên kết, stereotype ORM Persistable, và chiến lược
kế thừa <...>. Sau đó em chạy Synchronize to Entity Relationship Diagram."*

Chỉ được ngay trong VP (thầy có thể bảo mở): NOT NULL lấy từ multiplicity `1` của thuộc tính; chiến lược kế thừa là
chữ trong ngoặc ở tab ORM Class Detail (`playbook/04_data_model_db.md`, mục 1, bước 5).

## 3. Synchronize to Entity Relationship Diagram

Các bước chuẩn: `playbook/04_data_model_db.md`, mục 2. Ghi lại đúng những gì bạn thấy trên máy mình:

| Bước | Bấm gì | Thấy gì | Đã thử (ngày, bản VP) |
|---|---|---|---|
| 1 | mở file tập dượt, mở <mã data model> | | |
| 2 | chuột phải chỗ trống → Synchronize to Entity Relationship Diagram | | |
| 3 | Select Primary Key: từng dòng Home, Enter | | |
| 4 | ERD sinh ra; các chỉnh tay (tên khoá ngoại, `Order` → `Orders`...) | | |

Sau khi thử: đóng file tập dượt, **không lưu**, để lần sau vẫn bấm lại được.

## 4. Generate Database

Các bước chuẩn: `playbook/04_data_model_db.md`, mục 3.

| Bước | Bấm gì | Thấy gì | Đã thử (ngày, bản VP) |
|---|---|---|---|
| 1 | Tools → DB → Generate Database... | | |
| 2 | Generate DDL, Database Options chọn <hệ quản trị> | | |
| 3 | Output Path → OK → Finish 100% | | |
| 4 | mở file DDL; mở CSDL thật bằng DB Browser | | |

## 5. Instant Generator

Các bước chuẩn: `playbook/05_thiet_ke_code.md`, mục 5. Câu "code VP sinh chạy chưa": mục 6 của playbook đó.

| Bước | Bấm gì | Thấy gì | Đã thử (ngày, bản VP) |
|---|---|---|---|
| 1 | Tools → Code → Instant Generator... | | |
| 2 | Language Java; Model Elements: chỉ thư mục Design | | |
| 3 | Output path: thư mục trống → Generate | | |
| 4 | mở một file sinh ra | | |

## 6. Lệnh kiểm tra chạy được trước mặt thầy

| Câu thầy hỏi | Lệnh | Kết quả mong đợi |
|---|---|---|
| Code VP sinh chạy chưa? | `python tools/compile_generated.py du_an/<thư mục code VP sinh>` (chạy từ thư mục gốc của kit) | <số file, số lỗi> |
| Test có chạy không? | `<lệnh test>` | <số test, BUILD SUCCESS> |
| CSDL của app đúng là CSDL VP sinh? | `<script so schema>` | <...> |
| Code có khớp thiết kế không? | `<script đối chiếu thiết kế với code>` | <...> |

## 7. Câu hỏi dễ gặp, trả lời ngắn

| Thầy hỏi | Em nói |
|---|---|
| ERD này vẽ tay hay sinh ra? | |
| NOT NULL lấy từ đâu? | |
| Sao DDL không có CHECK, UNIQUE? | |
| Lớp con lưu thành bảng thế nào? | |
| Method này ở sơ đồ nào, code ở đâu? | |
| Sequence này có đúng code không? | |

## 8. Trước giờ thi

1. Mở đủ theo `docs/DEFENSE.md` mục 0; tắt thông báo, sạc pin, tắt cập nhật tự động.
2. VP: kiểm hạn dùng thử còn ngày; mở thử file tập dượt; tắt cửa sổ What's New nếu hiện.
3. Chạy lại test và lệnh ở mục 6 một lần; app mở ở trang chủ với dữ liệu mới.
4. Bản PDF nộp mở ở mục lục; bảng thay đổi đánh dấu sẵn.
