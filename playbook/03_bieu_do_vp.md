# 03. Sơ đồ trong Visual Paradigm

Sơ đồ là thứ thầy nhìn đầu tiên và bảo mở ra trong VP. Hai yêu cầu: **đúng ký pháp** và **sạch tuyệt đối**. Ảnh tham
khảo: mọi sơ đồ của bài V6 nằm ở `reference/abc-online-shop/vp/png/` (và trong PDF ở `downloads/`). Xem để biết mức
sạch cần đạt; không chép bố cục.

## 1. Danh mục sơ đồ của bài (theo bài V6)

| Chương | Sơ đồ | Số lượng ở bài V6 |
|---|---|---|
| 1 Yêu cầu | BPMN As-Is, BPMN To-Be (pool, lane theo vai trò); biểu đồ ngữ cảnh; use case tổng quát; use case chi tiết cho từng phân hệ | 2 + 1 + 1 + 5 |
| 2 Phân tích | biểu đồ lớp phân tích (có kế thừa); activity có swimlane cho các use case chính; DFD mức 1 | 1 + 5 + 1 |
| 3 AI | use case của phần AI; thành phần AI trong hệ thống (component hoặc class) | 2 |
| 4 Data model | biểu đồ lớp ORM; ERD do Synchronize sinh | 2 |
| 5 Thiết kế | lớp thiết kế (chia 2 đến 3 hình nếu lớn); tầng; package; sequence cho các use case chính | khoảng 12 |

Tổng bài V6: 33 sơ đồ khác nhau trong 3 file VP, 45 hình trong bài (thêm ảnh chụp thao tác VP và màn hình ứng dụng).

## 2. Mười lăm điểm sạch (soát từng sơ đồ trên ảnh phóng 100 %)

1. Dây thẳng hoặc vuông góc (rectilinear); không dây xiên tuỳ tiện.
2. Không dây nào cắt ngang qua một hộp (lớp, use case, bảng, action).
3. Không dây hụt: đầu dây chạm đúng mép hộp, không lơ lửng, không thừa đoạn.
4. Nhãn (tên quan hệ, multiplicity, role name, tên luồng, guard) nằm sát đúng dây của nó, gần dây đó hơn mọi dây khác.
5. Nhãn không che dây và không đè lên hộp; giữa nhãn và dây có khoảng trống nhỏ.
6. Hai dây không nối tiếp thẳng hàng xuyên qua một hộp (nhìn như một dây đâm xuyên hộp).
7. Dây không chồng lên nhau trên một đoạn; chỗ cắt nhau ít nhất có thể và cắt vuông góc.
8. Tên package, system boundary, pool, lane không bị dây đè hay phần tử con che.
9. Hộp đủ rộng: không chữ nào bị cắt ("Ord..."), không xuống dòng giữa tên.
10. Thẳng hàng, khoảng cách đều; đọc từ trái sang phải, trên xuống dưới; luồng chính đi thẳng.
11. Không phần tử thừa: không hộp "Diagram Info", không ký hiệu nhỏ ở góc phần tử (dấu hiện khi một phần tử có nhiều
    view trên các sơ đồ), không note bỏ quên.
12. Ảnh sạch: không watermark, không khung chọn, không thanh cuộn, không viền canvas, không lưới.
13. Chữ in ra đủ lớn: khoảng 7 pt trên giấy, tối thiểu 5.5 pt. Sơ đồ rộng quá 900 px ở zoom 100 % thì đặt trang ngang
    (tới khoảng 1450 px), hoặc tách thành hai hình.
14. Tên bằng tiếng Anh, đúng chính tả, khớp tên trong bài và trong code (lớp viết hoa kiểu `OrderItem`).
15. Đúng ký pháp theo mục 3.

Cách soát với Claude: chụp hoặc xuất ảnh sơ đồ, gửi cho Claude và nói "soát 15 điểm". Claude phải chỉ đúng phần tử
và nói cách sửa trong VP. Sửa xong chụp lại, soát lại tới khi 0 lỗi.

## 3. Ký pháp đúng

### Use case
- **Include**: hành vi luôn cần; mũi tên nét đứt «include» chỉ vào use case được gộp.
- **Extend**: hành vi tuỳ chọn, có điều kiện; mũi tên nét đứt «extend» đi từ use case mở rộng **chỉ vào use case gốc**.
  Vẽ xong kiểm lại chiều mũi tên; ngược thì xoá và vẽ lại theo chiều kia.
- **Các cách khác nhau cho cùng một mục tiêu** (tìm bằng chữ, bằng giọng nói, bằng ảnh) là **generalization** tới một
  use case cha trừu tượng (tên in nghiêng), không phải extend.
- Actor nối với use case bằng association; system boundary có tên hệ thống; use case tổng quát + mỗi phân hệ một
  sơ đồ chi tiết.

### Activity
- Swimlane theo vai trò (khách, hệ thống, nhân viên...).
- **Một action không nhận hai luồng vào**: gộp bằng merge node trước action.
- Decision có guard `[điều kiện]` trên mỗi nhánh; fork/join cho việc song song; một initial node, có final node.

### Lớp phân tích
- Chỉ lớp nghiệp vụ; thuộc tính **chưa có kiểu, chưa có id** (kiểu và khoá là chuyện lưu trữ, thêm ở data model).
- **Kế thừa**: generalization, mũi tên tam giác rỗng chỉ vào lớp cha; lớp cha trừu tượng in nghiêng.
- Association có multiplicity ở hai đầu. Composition (thoi đặc) khi phần không tồn tại thiếu tổng thể (Order và
  OrderItem). Aggregation (thoi rỗng) gần như không thêm nghĩa trong UML 2; bài V6 không dùng và giải thích vì sao
  ở mục 5.1.3, vì Q38 hỏi sự khác nhau.

### Sequence thiết kế
- Mỗi lifeline có khuôn mẫu theo tầng (robustness): **boundary** cho view/form và cổng ra hệ thống ngoài; **control**
  cho controller, service, DAO; **entity** cho model. Vẫn ghi `: TênLớp`.
- Message mang đúng tên method của biểu đồ lớp thiết kế, có tham số.
- Thanh kích hoạt từ lời gọi nhận vào tới message cuối của lifeline đó.
- Tạo đối tượng mới: message «create», đầu lifeline hạ xuống ngang message.
- Lỗi: fragment `break`; rẽ nhánh: `alt` có guard; lặp: `loop`.
- Sequence phân tích (nếu có): actor chỉ nói với boundary; entity chỉ xử lý phần dữ liệu của nó.

### Context và DFD mức 1
- Context: một tiến trình là cả hệ thống, các thực thể ngoài, luồng dữ liệu có tên.
- DFD mức 1 **cân bằng** với context: cùng thực thể ngoài, cùng tên luồng; luồng nào bị chia thì ghi rõ trong bài.
  Tiến trình đánh số 1 đến n, kho D1 đến Dn. Thực thể hay kho vẽ lặp lại để dây ngắn thì ghi chú trên hình.

### BPMN As-Is và To-Be
- Pool cho tổ chức, lane cho từng vai trò; As-Is cho thấy bước làm tay; To-Be cho thấy bước hệ thống làm thay.
- Nối kho dữ liệu bằng data association. Mỗi vấn đề ở mục "Current Problems" phải chỉ ra được trên As-Is.

### ERD
- Sinh bằng Synchronize (`playbook/04`). Lớp con theo Table per subclass: khoá chính của bảng con đồng thời là khoá
  ngoại tới bảng cha. Sửa tên khoá ngoại VP ghép (`CategoryCategoryId` thành `CategoryId`); tránh từ khoá SQL
  (`Order` thành `Orders`).

## 4. Thao tác VP hay dùng (VP 18)

Các bước Synchronize, Generate Database, Instant Generator ở `playbook/04`, `playbook/05` đã được bấm thử thật trên
VP 18.1 (Windows). Bảng dưới là thao tác vẽ thường ngày; tên mục ghi theo bản tiếng Anh, có thể lệch vài chữ giữa
các bản. Không thấy đúng mục thì chụp màn hình gửi Claude.

| Việc | Cách làm |
|---|---|
| Tạo sơ đồ | Diagram → New, chọn loại sơ đồ; hoặc trong Model Explorer chuột phải một model → Sub Diagrams → New Diagram |
| Thư mục theo chương | Model Explorer, chuột phải project → Model → New Model ("1 Requirements", "2 Analysis"...) |
| Kiểu dây cả sơ đồ | chuột phải chỗ trống của sơ đồ → Connectors → Rectilinear |
| Căn hàng, cùng cỡ | chọn nhiều hình → chuột phải → Alignment (căn trái, căn trên, giãn đều, cùng rộng, cùng cao) |
| Kéo nhãn | bấm vào nhãn của dây rồi kéo; đặt sát dây của nó |
| Thuộc tính, multiplicity, role name | chuột phải phần tử → Open Specification |
| Stereotype | chuột phải phần tử → Stereotypes → chọn (ví dụ ORM Persistable) |
| Lớp trừu tượng | Open Specification của lớp → tick Abstract |
| Lifeline theo lớp | Open Specification của lifeline → Base classifier → chọn lớp; rồi gắn stereotype boundary, control hoặc entity |
| Bỏ khỏi sơ đồ, giữ trong mô hình | khi xoá, VP hỏi xoá cả phần tử mô hình hay chỉ hình trên sơ đồ: chọn chỉ hình trên sơ đồ |
| Mở file khác | chỉ một cửa sổ VP mỗi lúc; mở file khác bằng Project → Open (xem `playbook/10`, "Workspace in use") |

Phím tắt trên Mac: thay Ctrl bằng Cmd ở hầu hết lối tắt; menu giống Windows.

## 5. Lấy ảnh sơ đồ cho bài

- **Xuất ảnh bằng VP** (menu Export, ví dụ xuất sơ đồ đang mở ra ảnh): tiện, nhưng bản dùng thử và bản Community
  **đóng watermark** lên ảnh xuất ra; bản có giấy phép thì không.
- **Chụp vùng sơ đồ trên canvas**: cách bài V6 lấy ảnh sạch (canvas hiển thị không có watermark). Làm thế này:
  1. Bỏ chọn mọi phần tử (bấm vào chỗ trống), tắt lưới nếu đang bật, đặt zoom 100 % (sơ đồ lớn: 100 % và chụp vùng).
  2. Windows: `Win+Shift+S` → chế độ hình chữ nhật, kéo sát quanh sơ đồ. Mac: `Cmd+Shift+4`, kéo vùng
     (hoặc `Cmd+Shift+4` rồi `Space` để chụp cả cửa sổ). Màn hình có scale 150 % đến 200 % cho ảnh nét hơn.
  3. Lưu PNG vào `du_an/vp/png/<mã sơ đồ>.png`. Xén sát, chừa lề trắng đều khoảng 10 px.
  4. Kiểm: không viền canvas, không thanh cuộn, không con trỏ chuột, không khung chọn.
- **Tự động hoá** (nâng cao, chỉ Windows đã thử): bài V6 dùng một plugin Open API tự vẽ canvas ra ảnh ở độ phân giải
  gấp đôi. Mã nguồn trong `private/toolkit_vp/`; chỉ dùng sau khi sinh viên đã tự vẽ được sơ đồ đó bằng tay.
- Chèn vào bài: bộ dựng `templates/tieu_luan` tự co ảnh về 265 ppi theo bề rộng in (Word giảm ảnh dày hơn về 200 ppi
  khi xuất PDF, chữ nhỏ sẽ mờ khi phóng to).

## 6. Thứ tự làm một sơ đồ

1. Phác trên giấy hoặc mô tả bằng chữ với Claude: phần tử nào, quan hệ nào, vì sao.
2. Vẽ trong VP, đặt tên đúng (tiếng Anh, khớp code dự kiến).
3. Bố cục: luồng chính thẳng, nhánh phụ ra hai bên; kéo dây vuông góc; đặt nhãn.
4. Chụp ảnh, gửi Claude soát 15 điểm; sửa tới khi 0 lỗi.
5. Ghi mã sơ đồ và một câu "sơ đồ này nói gì" vào CONTROL.md; câu đó sẽ thành câu dẫn trong bài.
