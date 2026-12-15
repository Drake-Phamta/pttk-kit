# DEFENSE: kịch bản demo, quyết định thiết kế, trả lời 50 câu vấn đáp

Buổi: <thứ, ngày, giờ>, <bảo vệ / demo / vấn đáp cá nhân với laptop>. Ngân hàng câu hỏi: `private/de_bai/` ở thư
mục gốc của kit (chép nguyên văn từng câu vào đây khi soạn). Số trang ghi trong file này là trang của
`Bai_nop/<tên file>.pdf` (<số> trang); dựng lại bài thì soát lại số trang. Đường dẫn như `Bai_nop/`, `vp/`, `app/`
tính từ thư mục dự án (`du_an/`); lệnh `python tools/...` chạy từ thư mục gốc của kit.

Cách soạn (`playbook/08_demo_va_van_dap.md`, mục 5): Claude soạn từ **chính dự án này** (tên lớp, bảng, method, số
trang, số đo của bạn), không lấy câu trả lời của bài tham khảo. Bạn đọc to, sửa thành lời của mình, cắt còn 30 đến
60 giây nói. Mỗi câu trả lời: câu đầu trả lời thẳng, một bằng chứng mở được, một lý do hoặc phương án đã loại, dừng.

## 0. Mười phút trước giờ thi

| Mở | Cách làm | Kiểm tra |
|---|---|---|
| Ứng dụng | `<lệnh chạy, có cờ làm mới CSDL nếu có>` | `<địa chỉ>` hiện trang chủ; dữ liệu mẫu còn mới |
| Visual Paradigm | mở `vp/1_Analysis.vpp`, `vp/2_DataModel.vpp`, `vp/3_Design.vpp` (mỗi lúc một cửa sổ VP; mở file bằng Project → Open) | Model Explorer hiện đủ thư mục; đếm sơ đồ khớp CONTROL mục 6 |
| File tập dượt | `vp/2_DataModel_truoc_sync.vpp` | chưa có ERD, sẵn sàng bấm Synchronize |
| Bài nộp | `Bai_nop/<tên>.pdf` mở ở trang mục lục | |
| Terminal | thư mục gốc của kit (`D:\pttk-kit`, Mac `~/pttk-kit`) | `python tools/compile_generated.py du_an/<thư mục code VP sinh>`; lệnh test (`<lệnh>`, chạy trong `du_an/app`, kết quả mong đợi `<...>`) |
| Trình soạn code | thư mục `app/` | mở sẵn một Controller, một Service, một DAO, một Model |

Tài khoản demo: `<email / mật khẩu thử>`. Dữ liệu thử đặc biệt (thẻ bị từ chối, sản phẩm hết hàng...): `<...>`.

## 1. Kịch bản demo (5 đến 6 phút)

| Thời gian | Nói | Mở cho xem |
|---|---|---|
| 0:00 đến 0:40 | Bối cảnh: doanh nghiệp, vấn đề, nguyên nhân gốc; hệ thống giải quyết nguyên nhân gốc thế nào | mục <...> (bảng vấn đề, nguyên nhân); BPMN As-Is và To-Be (Hình <...>) |
| 0:40 đến 1:20 | Yêu cầu: <số> bên liên quan, <số> FR, <số> NFR, <số> use case; phần đã cài đặt chạy thật | use case tổng quát, use case của phần cài đặt |
| 1:20 đến 2:10 | Phân tích: activity có swimlane; lớp phân tích có kế thừa (chưa kiểu, chưa id) | activity của use case chính; lớp phân tích |
| 2:10 đến 3:00 | Dữ liệu: lớp phân tích thêm năm thứ thành data model; Synchronize sinh ERD; Generate Database sinh DDL; luật thêm tay | data model, ERD, DDL; file tập dượt |
| 3:00 đến 3:50 | Thiết kế: ba tầng, package, mỗi method service là một bước use case và một giao dịch | sơ đồ tầng; sequence của use case chính |
| 3:50 đến 4:50 | Chạy thật một luồng trọn vẹn, có một trường hợp lỗi (thẻ bị từ chối, hết hàng...) | ứng dụng đang chạy |
| 4:50 đến 5:30 | Phần AI (chương 3): chạy thử, số đo so với cách không dùng AI | ứng dụng; kết quả đo |
| 5:30 đến 6:00 | Bằng chứng: VP sinh ERD, DDL, code khung; test; truy vết yêu cầu → code → test | lệnh kiểm; `docs/TRACEABILITY.md` |

Thầy ngắt bằng một câu hỏi: trả lời từ mục 3 rồi quay lại dòng tiếp theo.

## 2. Các quyết định thiết kế cần bảo vệ (nguồn của mọi câu WHY)

Lấy từ `CONTROL.md` mục 4. Mỗi dòng phải nói được trong 20 giây.

| Quyết định | Lý do | Phương án đã loại |
|---|---|---|
| Kế thừa của <lớp cha> lưu bằng <Table per subclass / một bảng / mỗi lớp cụ thể một bảng> | | |
| CSDL đi ra từ data model của VP; luật nghiệp vụ (CHECK, UNIQUE, ON DELETE) thêm bằng <cách> | | |
| Thứ tự tạo đơn và thanh toán | | |
| Trạng thái đơn hàng quản lý bằng <...> | | |
| Tầng nào sở hữu giao dịch | | |
| Giữ tồn kho khi hai người cùng mua món cuối | | |
| Giá lưu vào dòng đơn hàng hay đọc giá hiện tại | | |
| DAO viết tay (JDBC) hay ORM framework | | |
| Kỹ thuật AI của chương 3 | | |

## 3. Trả lời ngân hàng câu hỏi

Mỗi câu: **Em nói** (2 đến 4 câu, có tên lớp, bảng, số trang của dự án này), rồi **Mở cho xem** (sơ đồ, file, trang).
Nhóm in đậm là nhóm nặng (20 %); ưu tiên soạn và tập trước các câu ghi ở `playbook/08`, mục 5.

### Nhóm 1. Nền tảng HTTT và SDLC (khái niệm 15 %)
Hay mở: mục giới thiệu hệ thống, BPMN To-Be, bảng bên liên quan, bảng FR, NFR.

**Q1. HTTT và các thành phần.** Em nói: <...> **Mở cho xem:** <...>

**Q2. Phân tích khác thiết kế, ví dụ từ dự án.** Em nói: <...> **Mở cho xem:** <...>

**Q3. Các pha SDLC và em đã áp dụng thế nào.** Em nói: <...> **Mở cho xem:** <...>

**Q4. Bên liên quan và ảnh hưởng của họ tới thiết kế.** Em nói: <...> **Mở cho xem:** <...>

**Q5. Yêu cầu chức năng và phi chức năng, ví dụ.** Em nói: <...> **Mở cho xem:** <...>

### Nhóm 2. Kỹ thuật yêu cầu (yêu cầu và quy trình 15 %)
Hay mở: bảng nguồn yêu cầu, SRS (chương 1), thẻ yêu cầu, bảng truy vết, quy trình quản lý thay đổi.

**Q6. Thu thập yêu cầu bằng cách nào.** Em nói: <...> **Mở cho xem:** <...>

**Q7. SRS gồm gì, của em ở đâu.** Em nói: <...> **Mở cho xem:** <...>

**Q8. Một FR quan trọng đi tới thiết kế và code thế nào.** Em nói: <...> **Mở cho xem:** <...>

**Q9. NFR xác định và đo thế nào.** Em nói: <...> **Mở cho xem:** <...>

**Q10. Khách thêm yêu cầu mới sau khi đã thiết kế xong.** Em nói: <...> **Mở cho xem:** <...>

### Nhóm 3. Quy trình nghiệp vụ và use case
Hay mở: BPMN As-Is và To-Be, biểu đồ ngữ cảnh, DFD mức 1, use case, đặc tả Place Order.

**Q11. Quy trình mua hàng.** Em nói: <...> **Mở cho xem:** <...>

**Q12. Biểu đồ ngữ cảnh và DFD mức 1.** Em nói: <...> **Mở cho xem:** <...>

**Q13. As-Is khác To-Be thế nào, hệ thống đổi quy trình ra sao.** Em nói: <...> **Mở cho xem:** <...>

**Q14. Biểu đồ use case: actor, use case chính, quan hệ.** Em nói: <...> **Mở cho xem:** <...>

**Q15. Đặc tả Place Order: tiền điều kiện, luồng chính, luồng phụ, hậu điều kiện.** Em nói: <...> **Mở cho xem:** <...>

### **Nhóm 4. Phân rã hệ thống và package (20 %)**
Hay mở: sơ đồ package, sơ đồ tầng, bảng "package nào phục vụ use case nào".

**Q16. Từ yêu cầu tới package.** Em nói: <...> **Mở cho xem:** <...>

**Q17. Cấu trúc package và trách nhiệm từng package.** Em nói: <...> **Mở cho xem:** <...>

**Q18. Phân rã theo nghiệp vụ hay theo tầng; em chọn gì, vì sao.** Em nói: <...> **Mở cho xem:** <...>

**Q19. Cohesion cao, coupling thấp trong package của em.** Em nói: <...> **Mở cho xem:** <...>

**Q20. Package đơn hàng cần package sản phẩm: tránh phụ thuộc vòng thế nào.** Em nói: <...> **Mở cho xem:** <...>

### **Nhóm 5. Kiến trúc ba tầng (kiến trúc và cài đặt 20 %)**
Hay mở: sơ đồ tầng, sequence đặt hàng, một Controller và Service thật.

**Q21. Kiến trúc và trách nhiệm từng tầng.** Em nói: <...> **Mở cho xem:** <...>

**Q22. Vì sao lớp này nằm ở tầng này (ví dụ cụ thể).** Em nói: <...> **Mở cho xem:** <...>

**Q23. Luồng đặt hàng đi qua các tầng.** Em nói: <...> **Mở cho xem:** <...>

**Q24. Vì sao Controller không chạy SQL.** Em nói: <...> **Mở cho xem:** <...>

**Q25. Đổi hệ quản trị CSDL thì sửa những đâu.** Em nói: <...> **Mở cho xem:** <...>

### **Nhóm 6. Controller, Service, DAO, Model**
Hay mở: một luồng đi trọn từ Controller xuống DAO; interface DAO và lớp cài đặt; Model Order.

**Q26. Trách nhiệm của Controller, Service, DAO, Model.** Em nói: <...> **Mở cho xem:** <...>

**Q27. Một method Controller: tham số, kiểm tra đầu vào, gọi gì, trả gì.** Em nói: <...> **Mở cho xem:** <...>

**Q28. Service và DAO; luật nghiệp vụ nằm ở đâu.** Em nói: <...> **Mở cho xem:** <...>

**Q29. Một method DAO (findById, save, update, delete) và câu SQL của nó.** Em nói: <...> **Mở cho xem:** <...>

**Q30. Model Order được tạo, điền dữ liệu, lưu, đọc lại thế nào.** Em nói: <...> **Mở cho xem:** <...>

### **Nhóm 7. Thiết kế CSDL và chuẩn hoá (UML và CSDL 20 %)**
Hay mở: ERD do Synchronize sinh, DDL, CSDL trong DB Browser, bảng chuẩn hoá trong chương 4.

**Q31. ERD: thực thể, thuộc tính, khoá, quan hệ.** Em nói: <...> **Mở cho xem:** <...>

**Q32. Một bảng thật: cột, kiểu, khoá, ràng buộc, vì sao.** Em nói: <...> **Mở cho xem:** <...>

**Q33. Chuẩn hoá một bảng đơn hàng thiết kế kém từ 1NF tới 3NF.** Em nói: <...> **Mở cho xem:** <...>

**Q34. Vì sao Order và OrderDetail tách bảng.** Em nói: <...> **Mở cho xem:** <...>

**Q35. Chuẩn hoá ảnh hưởng Model, DAO, truy vấn thế nào.** Em nói: <...> **Mở cho xem:** <...>

### **Nhóm 8. Mô hình lớp và tương tác UML**
Hay mở: lớp phân tích, lớp thiết kế, sequence đặt hàng.

**Q36. Biểu đồ lớp: chọn một lớp, giải thích thuộc tính, method, quan hệ.** Em nói: <...> **Mở cho xem:** <...>

**Q37. Use case thành các lớp và method cộng tác thế nào.** Em nói: <...> **Mở cho xem:** <...>

**Q38. Association, aggregation, composition, inheritance (ví dụ trong bài).** Em nói: <...> **Mở cho xem:** <...>

**Q39. Quan hệ giữa Customer, Cart, Order, OrderDetail, Product (multiplicity).** Em nói: <...> **Mở cho xem:** <...>

**Q40. Sequence đặt hàng.** Em nói: <...> **Mở cho xem:** <...>

### Nhóm 9. Toàn vẹn dữ liệu, kiểm thử, chất lượng
Hay mở: Service đặt hàng (giao dịch), test rollback, ràng buộc trong DDL, kết quả test.

**Q41. Đơn có 5 sản phẩm: CSDL giữ toàn vẹn thế nào.** Em nói: <...> **Mở cho xem:** <...>

**Q42. Giao dịch tạo Order và OrderDetail: commit, rollback.** Em nói: <...> **Mở cho xem:** <...>

**Q43. Unit, integration, system, acceptance test trong dự án.** Em nói: <...> **Mở cho xem:** <...>

**Q44. Kịch bản test checkout (tồn kho, giá, thanh toán, lỗi).** Em nói: <...> **Mở cho xem:** <...>

**Q45. Đánh giá usability, reliability, maintainability.** Em nói: <...> **Mở cho xem:** <...>

### Nhóm 10. Đánh giá hệ thống và bảo vệ (phản biện 10 %)
Hay mở: ứng dụng đang chạy, bảng điểm mạnh và điểm yếu, bảng truy vết.

**Q46. Demo một chức năng quan trọng.** Em nói: <...> **Mở cho xem:** <...>

**Q47. Thêm tính năng gợi ý sản phẩm: đổi gì ở yêu cầu, package, lớp, CSDL.** Em nói: <...> **Mở cho xem:** <...>

**Q48. OrderController truy cập CSDL trực tiếp và chứa luật nghiệp vụ: sai ở đâu, sửa thế nào.** Em nói: <...> **Mở cho xem:** <...>

**Q49. Ba điểm mạnh, ba điểm yếu của thiết kế.** Em nói: <...> **Mở cho xem:** <...>

**Q50. Bảo vệ trọn một use case từ yêu cầu tới code và test.** Em nói: <...> **Mở cho xem:** <...>

## 4. Ba câu gần như chắc chắn gặp

**"Code sinh ra từ Visual Paradigm hiện tại chạy chưa?"** (`playbook/05`, mục 6). Em nói: <số file VP sinh, kết quả
biên dịch thật đo bằng `tools/compile_generated.py`, vì sao code khung không tự chạy, phần nào của code khung được
giữ trong code chạy>. **Mở cho xem:** <thư mục code VP sinh, kết quả lệnh, một lớp sinh ra cạnh lớp thật>

**"Bài có gì mới?"** Em nói: <bảng thay đổi ở trang nào, dòng đầu là câu thầy hỏi lần trước, chữ đỏ là phần mới>.
**Mở cho xem:** <bảng thay đổi>

**"Có gì ấn tượng?"** Đúng ba điểm, mỗi điểm có thứ mở ra được trong 10 giây và một con số.
1. <...> **Mở cho xem:** <...>
2. <...> **Mở cho xem:** <...>
3. <...> **Mở cho xem:** <...>

## 5. Câu hỏi thêm kiểu WHY, HOW, WHAT IF

| Thầy có thể hỏi | Em nói (ngắn) | Mở cho xem |
|---|---|---|
| Vì sao chọn kiến trúc ba tầng mà không làm gọn trong controller? | | |
| Vì sao chọn cách lưu kế thừa này? | | |
| Lớp X biến thành package, lớp, method nào? | | |
| Nếu thêm một loại sản phẩm mới thì sửa những đâu? | | |
| Nếu đổi SQLite sang MySQL hay PostgreSQL thì sao? | | |
| Nếu hai khách cùng mua món hàng cuối cùng? | | |
| Nếu cổng thanh toán lỗi giữa chừng? | | |

## 6. Câu hỏi về phần AI (chương 3)

| Câu | Em nói | Mở cho xem |
|---|---|---|
| Bài toán AI là gì, vì sao cần AI ở chỗ này? | | |
| Dữ liệu vào, kết quả ra, đo bằng gì, số đo bao nhiêu? | | |
| So với cách không dùng AI thì hơn bao nhiêu? | | |
| AI sai thì hệ thống xử lý thế nào (fallback)? | | |
| Thành phần AI nằm ở tầng, package nào? | | |

## 7. Câu trả lời còn yếu (ghi sau mỗi vòng thi thử)

| Câu | Vòng | Điểm | Yếu ở đâu | Đã sửa câu trả lời chưa |
|---|---|---|---|---|
| | | | | |
