# 02. Quy trình từ yêu cầu tới code

Một chuỗi duy nhất, mỗi bước dùng sản phẩm của bước trước. Thầy kiểm chuỗi này bằng cách chỉ vào một thứ ở cuối
(một bảng, một dòng code) và hỏi nó đến từ đâu. Mọi thứ phải lần ngược được tới yêu cầu.

```
Yêu cầu → Use case → Lớp phân tích (có kế thừa) → Data model (ORM) → ERD (Synchronize) → DDL (Generate Database)
       → Lớp thiết kế (+ method) → Tầng, package → Sequence → Code khung (Instant Generator) → Code chạy → Test → Demo
```

## 1. Khung dự án

Tạo từ `templates/du_an/` (Claude làm, xem README trong đó). Dự án là một git repo riêng:

```
du_an/
  CONTROL.md          nhật ký: quyết định, tiến độ, kiểm tra đã chạy, việc tiếp theo
  De_bai/             đề, ảnh bảng của thầy, ngân hàng câu hỏi (không lên GitHub công khai)
  vp/                 1_Analysis.vpp, 2_DataModel.vpp, 3_Design.vpp, 2_DataModel_truoc_sync.vpp; png/ ảnh sơ đồ
  Nguon/              nguồn tiểu luận (bộ dựng từ templates/tieu_luan)
  app/                code (ví dụ Maven: src/main/java/<gói>/controller, service, dao, model)
  db/                 vp_ddl.sql (VP sinh), schema.sql (DDL + luật thêm tay), seed.sql, script kiểm
  tests/              test và script đối chiếu (thiết kế với code, VP sinh với code)
  docs/               SPEC, DESIGN, TRACEABILITY, DEFENSE, VP_DEMO, evidence/ (ảnh chụp thao tác, kết quả test)
  Bai_nop/            bản nộp mới nhất (PDF, Word)
  Luu_tru/            bản cũ, bản sao lưu (kèm ngày)
```

## 2. Các bước và sản phẩm

| Bước | Làm gì | Sản phẩm (trong VP / trong bài) | Kiểm bằng |
|---|---|---|---|
| 0. Chuyên đề | Chọn một chuyên đề thương mại điện tử riêng (bán lẻ một ngành, sàn nhiều người bán, đặt món, vé, đồ cũ...), có 3 đến 4 loại hàng khác thuộc tính để kế thừa có nghĩa | 1 trang mô tả trong CONTROL.md | loại hàng có thuộc tính riêng thật sự (sách có ISBN, laptop có CPU, RAM) |
| 1. Yêu cầu | bối cảnh, bên liên quan, thông tin cần quản lý, vấn đề và nguyên nhân gốc, phạm vi, mục tiêu, luật nghiệp vụ (BR01...), trạng thái giao dịch, FR, NFR (đo được), thẻ yêu cầu + tiêu chí chấp nhận, ưu tiên MoSCoW, kiểm định yêu cầu, quản lý thay đổi, truy vết, yêu cầu cho phần AI, actor, use case | BPMN As-Is, BPMN To-Be, biểu đồ ngữ cảnh, use case tổng quát + chi tiết theo phân hệ; chương 1 | mỗi FR có use case; mỗi NFR có con số và cách đo |
| 2. Phân tích | lớp nghiệp vụ với thuộc tính (chưa kiểu, chưa id), quan hệ, kế thừa; luồng của các use case chính; dòng dữ liệu | biểu đồ lớp phân tích, activity có swimlane, context, DFD mức 1; chương 2 | DFD cân bằng với context (cùng tên luồng); mỗi use case chính có activity |
| 3. AI | chọn một bài toán AI có thật trong chuyên đề; theo các mục của ghi chú AI của thầy | use case AI, luồng dữ liệu, thành phần AI trong hệ thống; chương 3 | đo được trên dữ liệu có nhãn, so với cách không dùng AI |
| 4. Data model | thêm kiểu, id, multiplicity, role name, «ORM Persistable», Table per subclass; Synchronize; Generate Database; chuẩn hoá | biểu đồ lớp ORM, ERD sinh ra, DDL; chương 4 | CSDL thật tạo từ DDL mở được, có dữ liệu mẫu, 0 lỗi khoá ngoại |
| 5. Thiết kế | lớp thiết kế = lớp data model + method; tầng và package; DAO interface + impl; service; controller; luật CSDL thêm tay; sequence theo tầng; Instant Generator | biểu đồ lớp thiết kế, package/tầng, sequence; code khung; chương 5 | code khung có đủ lớp; sequence dùng đúng method của biểu đồ lớp |
| 6. Code | cài đặt theo đúng package và tên; SQL theo tên bảng VP sinh; giao dịch ở service; test ba mức | ứng dụng chạy; chương 6 | build sạch, test xanh, script đối chiếu thiết kế và code đạt |
| 7. Tiểu luận | viết, dựng, soát | PDF + Word | bộ soát + soát độc lập + xem tận mắt |
| 8. Bảo vệ | kịch bản 5 tiêu chí, trả lời 50 câu, thi thử, chuẩn bị máy | VP_DEMO, DEFENSE | sinh viên tự làm lại được 3 thao tác VP, qua 2 vòng thi thử |

## 3. Ba file VP

| File | Chứa | Phục vụ chương |
|---|---|---|
| `1_Analysis.vpp` | thư mục 1 Requirements (BPMN As-Is, To-Be, use case), 2 Analysis (activity, context, DFD mức 1, lớp phân tích), 3 AI (use case AI, thành phần AI) | 1, 2, 3 |
| `2_DataModel.vpp` | file 1 + thư mục 4 Data Model (lớp ORM, ERD do Synchronize sinh). Ở file này lớp phân tích "trở thành" lớp ORM | 4 |
| `3_Design.vpp` | file 2 + thư mục 5 Design (lớp thiết kế, tầng, package, sequence) | 5 |
| `2_DataModel_truoc_sync.vpp` | như file 2 nhưng chưa có ERD: để bấm Synchronize trước mặt thầy | demo |

Cách tạo: vẽ xong file 1, **Save As** thành file 2 rồi làm tiếp; xong file 2, Save As thành file 3. Trước khi bấm
Synchronize ở file 2, Save As một bản thành file tập dượt. Không sửa file trước sau khi đã tách file sau (sửa thì sửa
ở cả các file sau cho khớp).

## 4. Đặt mã cho sơ đồ

Mỗi sơ đồ có một mã ngắn, dùng làm tên trong VP, tên file ảnh, và nhắc trong bài: ví dụ bài V6 dùng B1, B2 (BPMN),
R1 (context), R2 (use case tổng quát), R4 đến R8 (use case chi tiết), A1 đến A5 (activity), A6 (DFD mức 1), A10 (lớp
phân tích), AI1, AI4 (AI), D1 (lớp ORM), D2 (ERD), G1 (tầng), G2a đến G2c (lớp thiết kế), G3, G4, G8 (package), G5,
G6, G7, G9 (sequence). Đặt tên VP dạng `A10 Analysis class diagram` để khi thầy hỏi "hình 2.1 ở đâu trong VP" thì
tìm thấy ngay.

## 5. Truy vết

Giữ một bảng `docs/TRACEABILITY.md`: mỗi dòng là một yêu cầu → use case → lớp → bảng → method service → method DAO
→ test. Bảng này trả lời Q8, Q50 và mọi câu "cái này đến từ đâu". Trong bài: mục 1.17 (truy vết yêu cầu) và 6.11
(từ yêu cầu tới test).

## 6. Nhật ký CONTROL.md

Mỗi phiên làm việc thêm vài dòng: ngày giờ, việc đã làm, kiểm bằng gì và kết quả, quyết định (chọn gì, bỏ gì, vì
sao), việc tiếp theo. Bài tham khảo giữ CONTROL.md từ đầu tới cuối; bản đó nằm trong `private/` để xem cách ghi.
Nhật ký giúp Claude ở phiên sau không làm lại, và giúp sinh viên nhớ lý do khi thầy hỏi "vì sao".
