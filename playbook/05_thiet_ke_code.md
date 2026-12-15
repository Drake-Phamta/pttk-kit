# 05. Thiết kế, sinh code, code chạy

Tiêu chí 3 (Class Design = lớp phân tích + method), 4 (Layer → sinh code), 5 (Code + Demo), và các nhóm 4, 5, 6, 8, 9
của ngân hàng câu hỏi. Nhóm 4 đến 8 cộng lại là 60 % trọng số (nhóm 7 về CSDL ở `playbook/04_data_model_db.md`);
nhóm 9 (toàn vẹn, giao dịch, test) không có trọng số riêng nhưng thầy vẫn hỏi.

## 1. Lớp thiết kế

- Giữ **đúng các lớp của data model** (cùng tên, cùng thuộc tính, cùng kiểu), thêm **method có tham số và kiểu trả
  về**. Lớp con ghi đè method của lớp cha (bài V6: `kind()`, `specs()` ở các lớp con của Product).
- Method lấy từ các bước của use case: mỗi bước "hệ thống làm X" thành một method của service, gọi xuống DAO và model.
- Luật nghiệp vụ đặt ở model khi chỉ cần dữ liệu của một đối tượng (`Cart.addItem` kiểm tồn kho, số lượng), ở service
  khi cần nhiều đối tượng hoặc giao dịch (`OrderService.placeOrder`); DAO chỉ đọc ghi (Q28).
- Bảng chuyển trạng thái đơn hàng ở **một chỗ** (bài V6: `OrderStatus` theo BR09), không rải boolean trong controller.
- Mục "What I updated": liệt kê cái gì đổi từ data model sang thiết kế (method thêm, lớp thêm như DAO, service,
  controller, DTO), và vì sao.

## 2. Ba tầng và package (Q16 đến Q25)

| Tầng | Package (bài V6, gốc `vn.ptit.ecom`) | Trách nhiệm | Không được |
|---|---|---|---|
| Presentation | `controller` (+ trang HTML/JS) | nhận HTTP, kiểm định dạng đầu vào, gọi service, trả JSON | chạy SQL, giữ luật nghiệp vụ, mở giao dịch (Q24, Q48) |
| Business Logic | `service`, `model`, `ai` | một bước use case = một method service = một giao dịch; luật nghiệp vụ | biết HTTP |
| Data Access | `dao` (interface + Impl), `integration` (cổng thanh toán) | SQL theo tên bảng VP sinh, ánh xạ dòng sang model | quyết định nghiệp vụ |

- Phụ thuộc chỉ đi xuống; không có vòng giữa package (Q20: Order cần Product thì `OrderService` gọi `ProductDAO`
  hoặc `ProductService`, không để `ProductService` gọi ngược `OrderService`).
- Phân rã theo nghiệp vụ hay theo tầng (Q18): bài V6 chia theo tầng ở mức package gốc, theo nghiệp vụ ở mức lớp
  (`OrderService`, `CartService`...). Nói được vì sao chọn và nhược điểm của cách kia.
- Đổi hệ quản trị CSDL (Q25): chỉ DAO Impl và DDL đổi; interface DAO, service, controller giữ nguyên.

## 3. Giao dịch và toàn vẹn (Q41, Q42)

- Service sở hữu giao dịch: đặt hàng = tạo Orders + các OrderItem + giữ tồn kho trong **một** giao dịch; lỗi ở bất kỳ
  bước nào thì rollback hết.
- Giữ tồn kho bằng một câu UPDATE có điều kiện (`... SET StockQuantity = StockQuantity - ? WHERE ProductId = ? AND
  StockQuantity >= ?`) để hai khách không cùng mua đơn vị cuối cùng; kiểm số dòng bị ảnh hưởng.
- Gọi hệ thống ngoài (cổng thanh toán) nằm ngoài giao dịch; ghi kết quả trong một giao dịch ngắn sau đó.
- Có test chứng minh: bài V6 có test cố ý làm lỗi lúc ghi đơn để kiểm rollback (đoạn lỗi "simulated failure" in ra
  giữa lúc chạy test là cố ý).

## 4. Sequence thiết kế

- Mỗi use case chính một sequence (bài V6: 4 sequence cho giỏ hàng, đặt hàng, thanh toán, tìm kiếm AI). Lifeline có
  khuôn mẫu theo tầng (`playbook/03`, mục 3).
- Message là method có thật của lớp thiết kế. Sau khi có code, lập bảng **message → dòng code** (dòng gọi và dòng
  định nghĩa); bài mẫu thầy chỉ có bảng này, bài V6 sinh bằng `tools/seq_to_code.py` của dự án tham khảo. Thầy hỏi
  "message số 5 là dòng code nào" thì mở đúng dòng (VS Code: Ctrl+P, gõ `OrderService.java:56`).

## 5. Instant Generator (Layer → sinh code)

1. Mở `3_Design.vpp`. **Tools → Code → Instant Generator...**
2. *Language* = **Java**. Ở *Select elements for code generation* chọn tab **Model Elements**, tick **chỉ thư mục
   Design** (không tick các thư mục yêu cầu, phân tích, data model).
3. Giữ tuỳ chọn mặc định (Attribute prefix `_`, Parameter prefix `a`).
4. *Output path*: một **thư mục trống** (ví dụ `Desktop/codegen`) → **Generate**.
5. Khung *Generator Output* liệt kê các file: mỗi lớp thiết kế một file `.java`, đặt theo package. Chép vào
   `docs/evidence/vp_codegen/` làm bằng chứng; bài V6 sinh 80 file.

Bẫy của Instant Generator: tên kiểu trong mô hình được khớp với mọi lớp cùng tên trong project (lớp `Result` ở hai
package thì import nhầm); kiểu có `[]` hoặc `, ` trong tên bị đổi thành `_` (đặt mảng bằng type modifier `[]`, không
viết trong tên kiểu).

## 6. "Code sinh ra từ Visual Paradigm hiện tại chạy chưa?"

Câu thầy hỏi ở buổi demo 19/11. Câu trả lời đúng: **tự nó không chạy, và không được sinh ra để chạy; ứng dụng là bộ
khung đó cộng phần thân em viết, và đây là bằng chứng.**

Chuẩn bị:

1. Từ thư mục gốc của kit, chạy `python tools/compile_generated.py du_an/<thư mục code VP sinh>` (cần JDK 17).
   Script chép code sang thư mục tạm, biên dịch hai lần bằng javac (lần đầu nguyên trạng; lần hai sau khi sửa các lỗi
   cú pháp trong bản sao) và đếm thân method.
2. Kết quả của bài V6 để so: 5 lỗi cú pháp ở 4 file (vararg viết thành `import`, wildcard viết thành `_`, enum thiếu
   dấu `;`); sửa 5 lỗi đó thì còn 227 lỗi, 226 là "cannot find symbol" vì ngoài `java.util.Vector` VP chỉ import lớp
   của mô hình (không có `List`, `Map`, thư viện); mọi thân method, trừ 3 getter, chỉ ném
   `UnsupportedOperationException`.
3. Nói được phần mình viết thêm: thân method, câu SQL, giao dịch, import thư viện, cấu hình chạy. Một script
   (`tests/vpgen_vs_code.py` của dự án tham khảo) kiểm code thật vẫn có mọi lớp, field, method mà VP sinh.
4. Trong bài: một mục riêng (bài V6: 5.5.6 "Does the generated code run?") với số liệu thật và một ví dụ đi trọn một
   method từ sơ đồ lớp tới màn hình (bài V6: `Cart.addItem` tới thông báo BR02 trên cửa hàng).

Câu mẫu (nói bằng lời của mình): *"Dạ, code VP sinh ra là khung: javac báo 5 lỗi cú pháp ở 4 file, sửa xong còn
khoảng 220 lỗi thiếu import, và mọi thân hàm chỉ ném UnsupportedOperationException. Nó không được sinh ra để chạy.
Ứng dụng của em giữ đúng các lớp, field, method của khung đó và em viết phần thân; script này kiểm điều đó, và ứng
dụng chạy đây ạ."*

## 7. Code

- Bài V6: Java 17, Spring Boot 3.2, SQLite (sqlite-jdbc), DAO viết bằng JDBC thuần (không JPA/Hibernate, để phần ánh
  xạ hiện rõ cho thầy xem; stereotype ORM Persistable chỉ để VP sinh bảng). Giao diện: trang HTML + JS gọi REST.
- Package code = package thiết kế; tên lớp, method, field = tên trong VP; SQL dùng tên bảng, cột VP sinh.
- Màn hình nào cũng chỉ ra được code tương ứng; bài V6 có chế độ "design lens" (Alt+L) hiện method view, endpoint,
  controller, service, DAO và bảng của từng phần màn hình. Không bắt buộc, nhưng là điểm "ấn tượng".
- Dữ liệu mẫu đủ để demo mọi luồng (khách thường, khách VIP, nhân viên, thẻ thanh toán được chấp nhận và bị từ chối).
- Một lệnh chạy demo với dữ liệu mới (bài V6: `CHAY_DEMO.bat` reset CSDL rồi mở trình duyệt).

## 8. Kiểm tra nhất quán và test (Q43, Q44, Q45)

| Kiểm | Bài V6 | Trả lời câu |
|---|---|---|
| Thiết kế ↔ code | `tests/design_vs_code.py`: 72 lớp, 169 thuộc tính, 134 thao tác, 48 lời gọi của sequence đều có trong code | "code có đúng thiết kế không" |
| VP sinh ↔ code | `tests/vpgen_vs_code.py`: code có mọi lớp, field, method Instant Generator sinh | "code sinh ra khác code thật thế nào" |
| DDL VP ↔ schema app | `db/compare_schema.py` | "database có đúng data model không" |
| Unit + integration | 24 JUnit (`mvn test`), có test rollback và test bán đơn vị cuối | Q42, Q43 |
| API | 36 kiểm tra HTTP (`tests/smoke_api.py`) | Q44 |
| End-to-end | 30 kiểm tra trên trình duyệt (Playwright) | Q46 |

Mỗi con số trong bài phải lấy từ lần chạy thật gần nhất; chạy lại trước buổi thi.

Bẫy build (bài V6 gặp ngày 15/12): jar demo từng trộn lớp do extension Java của VS Code biên dịch (trình biên dịch
ECJ) với lớp của javac. Build jar nộp và demo bằng Maven từ một bản sao sạch (`mvn -q package`), không dựa vào thư mục
`target/` mà VS Code đã chạm vào.
