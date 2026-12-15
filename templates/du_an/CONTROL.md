# CONTROL: nhật ký dự án <tên hệ thống>

File điều khiển duy nhất của dự án. Claude đọc file này đầu mỗi phiên, làm tiếp từ mục 10 "Việc tiếp theo", và cập
nhật mục 9, mục 10 cuối mỗi phiên. Trạng thái dùng bốn giá trị: **ĐẠT** (đã kiểm, ghi rõ bằng chứng), **MỘT PHẦN**,
**KẸT** (ghi kẹt vì ai, vì gì), **CHƯA LÀM**. Không ghi ĐẠT khi chưa chạy kiểm tra.

Đường dẫn: `Bai_nop/`, `vp/`, `app/`, `db/`, `docs/`, `De_bai/` tính từ thư mục dự án (`du_an/`); `tools/`,
`playbook/`, `private/`, `downloads/`, `reference/` tính từ thư mục gốc của kit. Lệnh `python tools/...` chạy từ
thư mục gốc của kit (Mac: `python3`), nên file dự án trong lệnh viết `du_an/...`.

## 1. Sinh viên và mốc (trả lời 8 câu ở CLAUDE.md mục 2)

| Mục | Trả lời |
|---|---|
| Họ tên, mã sinh viên, lớp, nhóm | |
| Giảng viên | |
| Mốc tiếp theo: ngày, giờ, hình thức (bảo vệ, demo, vấn đáp) | |
| Còn bao nhiêu ngày; lộ trình A, B hay C (`playbook/00_lo_trinh.md`) | |
| Chuyên đề thương mại điện tử; 3 đến 4 loại hàng khác thuộc tính (để kế thừa có nghĩa) | |
| Đã có gì và ở đâu: A1 đến A6, Design 01, Kiểm tra 01, các bản tiểu luận, file VP, code, CSDL | |
| Thầy đã nhận xét gì, ở buổi nào (ảnh bảng chép vào `De_bai/`) | |
| Máy: Windows hay Mac; VP bản nào, dùng thử còn bao nhiêu ngày | |
| Java 17, Maven, Python 3.10+, Word hoặc LibreOffice: có chưa (`python tools/cai_dat.py --chi-kiem`) | |
| Ngôn ngữ code quen | |
| Mức hỗ trợ: hướng dẫn để tự làm, hay dựng khung để sửa | |
| Tên file nộp và quy định trình bày của lớp | |

## 2. Nguồn đã đọc

| Nguồn | Ở đâu | Rút ra điều gì cho dự án này |
|---|---|---|
| Thầy chấm gì, các mốc, 5 tiêu chí | `playbook/01_thay_cham_gi.md` | |
| Ngân hàng 50 câu vấn đáp | `private/de_bai/` | |
| Yêu cầu tiểu luận, ảnh bảng của thầy | `private/de_bai/`, `De_bai/` | |
| Bài mẫu thầy chỉ định | `private/bai_mau/` | |
| Bài tham khảo V6 (PDF, chữ đỏ là phần sửa sau buổi demo) | `downloads/` | |
| Dự án tham khảo (code, 3 file VP, nguồn tiểu luận) | `reference/abc-online-shop/` | |
| Slide và tài liệu môn, ghi chú về AI | `private/de_bai/` | |

## 3. Kiểm kê theo 5 tiêu chí của thầy

| # | Tiêu chí | Trang trong bài | Sơ đồ trong VP | Hiện trạng (có / thiếu / yếu) | Việc cần làm |
|---|---|---|---|---|---|
| 1 | Biểu đồ lớp phân tích **có kế thừa** | | | | |
| 2 | **Data Model → DB** (Synchronize, Generate Database, CSDL thật) | | | | |
| 3 | **Class Design = lớp phân tích + method** | | | | |
| 4 | **Layer → sinh code** (tầng, package, Instant Generator) | | | | |
| 5 | **Code + Demo** (chạy thật, dùng đúng CSDL VP sinh) | | | | |

## 4. Quyết định

Mỗi quyết định do sinh viên chốt; Claude ghi lại lý do bằng lời của sinh viên. Đây là nguồn cho bảng "quyết định
thiết kế" trong `docs/DEFENSE.md` và các đoạn "I chose ... because ..." trong bài.

| Ngày | Quyết định | Lý do | Phương án đã loại và vì sao | Ảnh hưởng tới (chương, sơ đồ, code) |
|---|---|---|---|---|
| | Chuyên đề: | | | |
| | Phần cài đặt (các use case sẽ chạy thật): | | | |
| | Công nghệ: | | | |
| | Kế thừa của <lớp cha> lưu bằng: | | | |
| | Bài toán AI của chương 3: | | | |

## 5. Ma trận yêu cầu và sản phẩm

| # | Hạng mục | Nguồn yêu cầu | Sản phẩm | Kiểm bằng | Trạng thái |
|---|---|---|---|---|---|
| Y1 | Tiểu luận 6 chương + Introduction, Conclusion, References, tiếng Anh | yêu cầu tiểu luận, bảng của thầy | `Bai_nop/<tên>.pdf` + `.docx` | `tools/soat_pdf.py`, `tools/trang_trong.py`, xem tận mắt | CHƯA LÀM |
| Y2 | BPMN As-Is và To-Be | ngân hàng câu hỏi nhóm 3 | sơ đồ VP + ảnh | 15 điểm sạch | CHƯA LÀM |
| Y3 | Use case tổng quát + chi tiết, đặc tả use case chính | slide, bài tập | sơ đồ VP, bảng đặc tả | mỗi FR có use case | CHƯA LÀM |
| Y4 | Activity có swimlane cho các use case chính | bảng ANALYSIS | sơ đồ VP | khớp đặc tả | CHƯA LÀM |
| Y5 | Biểu đồ ngữ cảnh + DFD mức 1 | bảng ANALYSIS, nhóm 3 | sơ đồ VP | DFD cân bằng với ngữ cảnh | CHƯA LÀM |
| Y6 | Biểu đồ lớp phân tích có kế thừa | tiêu chí 1 | sơ đồ VP | chưa có kiểu, chưa có id; kế thừa có thuộc tính riêng thật | CHƯA LÀM |
| Y7 | Data model: kiểu, id, multiplicity, role name, ORM, Table per subclass | tiêu chí 2 | sơ đồ VP (file 2) | `playbook/04` mục 1 | CHƯA LÀM |
| Y8 | ERD do Synchronize sinh | tiêu chí 2 | sơ đồ VP (file 2) + ảnh thao tác | không vẽ tay | CHƯA LÀM |
| Y9 | DDL do Generate Database sinh, CSDL thật | tiêu chí 2 | `db/vp_ddl.sql`, `db/schema.sql`, file CSDL | mở được bằng DB Browser, có dữ liệu mẫu | CHƯA LÀM |
| Y10 | Chuẩn hoá (1NF, 2NF, 3NF) có ví dụ từ chính CSDL | nhóm 7 | bảng trong chương 4 | lý lẽ đúng cho từng bảng | CHƯA LÀM |
| Y11 | Lớp thiết kế = lớp data model + method (tham số, kiểu trả về) | tiêu chí 3 | sơ đồ VP (file 3) | method nào cũng có trong code | CHƯA LÀM |
| Y12 | Tầng và package (Controller, Service, DAO, Model) | tiêu chí 4, nhóm 4 đến 6 | sơ đồ VP | phụ thuộc chỉ hướng xuống, không vòng | CHƯA LÀM |
| Y13 | Sequence cho các use case chính, theo tầng | slide 05 | sơ đồ VP | message = method thật | CHƯA LÀM |
| Y14 | Code khung do Instant Generator sinh, và câu "code VP sinh chạy chưa" | tiêu chí 4, câu thầy hỏi | `docs/evidence/vp_codegen/` | `tools/compile_generated.py` | CHƯA LÀM |
| Y15 | Code chạy, dùng CSDL VP sinh, tên khớp thiết kế | tiêu chí 5 | `app/` | build sạch, chạy được, script đối chiếu | CHƯA LÀM |
| Y16 | Test (đơn vị, API hoặc tích hợp, end-to-end) | nhóm 9 | `app/src/test`, `tests/` | tất cả xanh, lưu kết quả | CHƯA LÀM |
| Y17 | Truy vết yêu cầu → code → test | nhóm 2, nhóm 10 | `docs/TRACEABILITY.md` | mọi dòng có đủ cột | CHƯA LÀM |
| Y18 | Chương 3 AI: một thành phần AI có đo đạc | ghi chú AI của thầy | chương 3, package `ai` | đo trên dữ liệu có nhãn, so với cách không dùng AI | CHƯA LÀM |
| Y19 | Kịch bản 5 tiêu chí | buổi demo | `docs/VP_DEMO.md` | sinh viên tự làm được, tập 3 lần | CHƯA LÀM |
| Y20 | Trả lời 50 câu | ngân hàng câu hỏi | `docs/DEFENSE.md` | qua 2 vòng thi thử với Claude | CHƯA LÀM |
| Y21 | Tên file nộp, trình bày | quy định của lớp | | đúng tên, đúng mẫu bìa | CHƯA LÀM |

## 6. Danh mục sơ đồ

Mã là tên sơ đồ trong VP và tên ảnh trong `vp/png/`. Đổi mã tuỳ ý, nhưng giữ một mã cho một sơ đồ ở mọi nơi.

| Mã | Sơ đồ | File VP | Hình trong bài | 15 điểm sạch | Trạng thái |
|---|---|---|---|---|---|
| B1 | BPMN As-Is | 1 | | | CHƯA LÀM |
| B2 | BPMN To-Be | 1 | | | CHƯA LÀM |
| R1 | Biểu đồ ngữ cảnh | 1 | | | CHƯA LÀM |
| R2 | Use case tổng quát | 1 | | | CHƯA LÀM |
| R3... | Use case chi tiết theo phân hệ | 1 | | | CHƯA LÀM |
| A1... | Activity có swimlane (mỗi use case chính một sơ đồ) | 1 | | | CHƯA LÀM |
| A6 | DFD mức 1 | 1 | | | CHƯA LÀM |
| A10 | Lớp phân tích có kế thừa | 1 | | | CHƯA LÀM |
| AI1... | Use case AI, thành phần AI | 1 | | | CHƯA LÀM |
| D1 | Lớp ORM (data model) | 2 | | | CHƯA LÀM |
| D2 | ERD do Synchronize sinh | 2 | | | CHƯA LÀM |
| G1 | Tầng và package | 3 | | | CHƯA LÀM |
| G2... | Lớp thiết kế (chia 2 đến 3 hình nếu lớn) | 3 | | | CHƯA LÀM |
| G5... | Sequence cho các use case chính | 3 | | | CHƯA LÀM |

## 7. Kế hoạch và trạng thái

| Cổng | Việc | Hạn | Trạng thái | Bằng chứng |
|---|---|---|---|---|
| C0 | Kiểm kê, trả lời 8 câu, chọn lộ trình (file này) | | CHƯA LÀM | |
| C1 | Yêu cầu và phân tích (chương 1, 2; file VP 1) | | CHƯA LÀM | |
| C2 | Data model và CSDL (chương 4; file VP 2; CSDL thật) | | CHƯA LÀM | |
| C3 | Thiết kế (chương 5; file VP 3; code khung) | | CHƯA LÀM | |
| C4 | Code và test (chương 6) | | CHƯA LÀM | |
| C5 | AI (chương 3) | | CHƯA LÀM | |
| C6 | Dựng và soát tiểu luận, soát độc lập | | CHƯA LÀM | |
| C7 | VP_DEMO, DEFENSE, 2 vòng thi thử, chuẩn bị máy | | CHƯA LÀM | |

Phương án cắt nếu thiếu giờ (theo `playbook/00_lo_trinh.md`): cắt phần trang trí, không cắt 5 tiêu chí và các câu
trong ngân hàng.

## 8. Kiểm tra trước khi nộp và trước buổi thi

| Kiểm | Lệnh hoặc cách làm | Kết quả lần gần nhất (ngày) |
|---|---|---|
| Soát PDF | `python tools/soat_pdf.py du_an/Bai_nop/<tên>.pdf` | |
| Trang trống | `python tools/trang_trong.py du_an/Bai_nop/<tên>.pdf` | |
| Văn phong | `python tools/soat_van_phong.py du_an/Bai_nop/<tên>.pdf` | |
| Trùng câu với bài tham khảo | `python tools/so_trung.py du_an/Bai_nop/<tên>.pdf downloads/tieu_luan_V6_tham_khao.pdf private/bai_mau/*.pdf` | |
| Xem tận mắt các trang vừa đổi | `python tools/xem_trang.py du_an/Bai_nop/<tên>.pdf <trang>` | |
| Build và test code | `mvn -q package` trong `du_an/app` (hoặc lệnh của dự án) | |
| Code VP sinh | `python tools/compile_generated.py du_an/docs/evidence/vp_codegen` | |
| Sơ đồ | 15 điểm trên ảnh 100 %, từng sơ đồ | |
| Soát độc lập | subagent "giảng viên khó tính" (`playbook/07`, mục 4) | |
| Sinh viên tự làm lại Synchronize, Generate Database, Instant Generator | trên file tập dượt | |
| Thi thử 10 câu | `playbook/08`, mục 6 | |

## 9. Nhật ký phiên

| Ngày giờ | Đã làm | Đã kiểm (lệnh, kết quả) | Còn dở |
|---|---|---|---|
| | | | |

## 10. Việc tiếp theo

1. Trả lời 8 câu ở mục 1, chọn lộ trình, điền mục 3.
