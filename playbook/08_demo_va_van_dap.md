# 08. Demo và vấn đáp

## 1. Buổi thi diễn ra thế nào

- Từng sinh viên, mang laptop, mở sẵn các sản phẩm của cả kỳ. Thầy chọn câu trong ngân hàng 50 câu, sinh viên trả
  lời miệng và **mở sản phẩm làm bằng chứng** (sơ đồ, code, cấu trúc package, bảng CSDL, test).
- Thầy hỏi thêm ba kiểu: **WHY** (vì sao chọn), **HOW** (biến thành package, lớp, method thế nào), **WHAT IF** (yêu
  cầu, kiến trúc, CSDL đổi thì sao).
- Thầy hay bảo **thao tác trực tiếp trên VP** (mở đặc tả lớp, chỉ kế thừa, bấm Synchronize, Generate Database,
  Instant Generator) và chạy ứng dụng.
- Buổi demo 19/11 thầy hỏi "code sinh ra từ VP hiện tại chạy chưa"; buổi cuối kỳ thêm "bài có gì mới", "có gì ấn
  tượng".

## 2. Mười phút trước giờ thi: mở sẵn

| Mở | Kiểm |
|---|---|
| Tiểu luận PDF, ở trang bảng thay đổi (hoặc mục lục) | đúng bản đã nộp |
| Visual Paradigm với `1_Analysis.vpp` (chỉ **một** cửa sổ VP) | đã qua hộp What's New; biết còn bao nhiêu ngày dùng thử |
| File tập dượt `2_DataModel_truoc_sync.vpp` biết chỗ để mở bằng Project → Open | chưa có ERD |
| Ứng dụng đang chạy, dữ liệu mới | trang chủ mở được, đăng nhập được các tài khoản demo |
| Trình soạn code (VS Code) ở thư mục dự án | mở được file theo tên (Ctrl+P / Cmd+P) |
| Một terminal ở thư mục gốc của kit | đã chạy thử `python tools/compile_generated.py du_an/...` và lệnh test của dự án một lần |
| DB Browser for SQLite | mở được CSDL tạo từ DDL của VP, rồi đóng lại (để không khoá file) |
| `du_an/docs/VP_DEMO.md` (kịch bản) trên điện thoại hoặc giấy | |

## 3. Kịch bản 5 tiêu chí (mẫu `templates/du_an/VP_DEMO.md`)

Mỗi tiêu chí một dòng: **mở trang nào trong bài**, **mở sơ đồ nào trong VP / màn hình nào trong app**, **nói một câu**,
**làm một thao tác nếu thầy bảo**. Ví dụ dòng của bài V6:

| # | Mở trong bài | Mở trong VP / app | Nói | Thao tác |
|---|---|---|---|---|
| 1 | Hình 2.1 (lớp phân tích) | `1_Analysis.vpp`, sơ đồ lớp phân tích | "Bốn loại sản phẩm kế thừa Product; lớp phân tích chưa có kiểu, chưa có id." | chỉ mũi tên tam giác rỗng từ lớp con lên Product |
| 2 | Hình 4.1 → 4.3 → 4.4, mục 4.3 Data Model → DB | file tập dượt, sơ đồ lớp ORM | "Data model là lớp phân tích thêm kiểu, id, multiplicity, role name, ORM; ERD do Synchronize sinh, DDL do Generate Database viết." | Synchronize; Tools → DB → Generate Database |
| 3 | 5.1, Hình 5.1 | `3_Design.vpp`, lớp thiết kế | "Class design giữ các lớp của data model và thêm method có tham số, kiểu trả về; lớp con ghi đè." | Product → Open Specification → tab Operations |
| 4 | 5.2, 5.5, Hình 5.13 | `3_Design.vpp`, sơ đồ tầng | "Mỗi lớp nằm trong một tầng; code sinh từ các lớp đã xếp tầng bằng Instant Generator." | Tools → Code → Instant Generator; mở một file sinh ra (`extends Product`) |
| 5 | 6.8, hình code cạnh màn hình | app + VS Code | "Code theo đúng package của thiết kế, SQL dùng tên bảng VP sinh; màn hình nào cũng có code tương ứng." | chạy một luồng mua hàng trọn vẹn |

Bản đầy đủ của bài V6 (kèm câu trả lời ngắn, các bước bấm từng nút) là `private/docs/VP_DEMO.vi.md` và trang
`private/showcase/report.vi.html`.

## 4. Ba câu gần như chắc chắn gặp

**"Code sinh ra từ VP hiện tại chạy chưa?"**: `playbook/05`, mục 6. Có số liệu biên dịch thật, có script, có ví dụ
một method đi từ sơ đồ tới màn hình.

**"Bài có gì mới?"**: mở bảng thay đổi trong bài. Câu mở đầu mẫu (bài V6): *"Sau buổi demo em đã bổ sung bài. Bảng 2
ở trang 8 liệt kê từng thay đổi, nằm ở mục nào và vì sao: dòng đầu là câu thầy hỏi hôm demo; các dòng còn lại phần
lớn theo những câu trong ngân hàng câu hỏi vấn đáp. Chữ đỏ là phần mới hoặc đã sửa."*

**"Có gì ấn tượng?"**: chuẩn bị đúng ba điểm, mỗi điểm có thứ mở ra được trong 10 giây và một con số. Ví dụ của bài V6:
(1) chuỗi VP → CSDL → code được script kiểm tự động (thiết kế khớp code, code giữ mọi phần VP sinh, schema khớp DDL);
(2) tìm kiếm AI chạy thật trong cửa hàng và đo được (hit@1 0.97 so với 0.23 của tìm theo từ khoá); (3) mỗi màn hình
chỉ ra được code của nó (design lens, bảng message của sequence → dòng code). Chọn ba điểm **của bạn**.

## 5. Ngân hàng 50 câu: soạn và học

1. Với mỗi câu, Claude soạn trong `du_an/docs/DEFENSE.md` (mẫu ở `templates/du_an/DEFENSE.md`): **Em nói** (2 đến 4
   câu, có tên lớp, bảng, số trang của chính dự án) và **Mở cho xem** (sơ đồ, file, trang).
2. Ưu tiên: nhóm 4, 5, 6, 7, 8 (mỗi nhóm thuộc khối 20 %) và các câu Q12, Q13, Q18, Q20, Q24, Q28, Q33, Q38, Q40, Q42,
   Q46, Q48, Q49, Q50.
3. Sinh viên đọc to từng câu trả lời, **sửa thành lời của mình**, cắt còn 30 đến 60 giây nói.
4. Thêm mục "Các quyết định thiết kế cần bảo vệ": mỗi dòng một quyết định, lý do, phương án đã loại (bài V6 có 12
   dòng: Table per subclass, CSDL đi ra từ VP, đơn tạo trước khi thanh toán, bảng chuyển trạng thái, service sở hữu
   giao dịch, gọi cổng thanh toán ngoài giao dịch, UPDATE có điều kiện để giữ tồn kho, chép giá vào dòng đơn, DAO
   JDBC thay cho ORM...). Đây là nguồn trả lời mọi câu WHY.
5. Bản trả lời 50 câu của bài V6: `private/docs/DEFENSE.vi.md` (tiếng Việt) và `DEFENSE.md` (tiếng Anh). Đọc để
   thấy độ cụ thể cần có; câu trả lời của bạn phải dựa trên dự án của bạn.

Khung trả lời một câu:
- **Câu đầu trả lời thẳng.** ("Luật kiểm tồn kho nằm ở `Cart.addItem` và trong câu UPDATE có điều kiện của
  `ProductDAO.reserve`.")
- **Một bằng chứng mở ra được.** ("Em mở sơ đồ G5, message số 4.")
- **Một lý do hoặc phương án đã loại.** ("Đặt ở controller thì API khác gọi vào sẽ bỏ qua luật.")
- Dừng. Thầy muốn biết thêm sẽ hỏi.

## 6. Thi thử với Claude

Dán vào Claude Code (trong thư mục kit):

> Đóng vai giảng viên chấm vấn đáp môn Phân tích và thiết kế HTTT, rất kỹ và hay hỏi vặn. Nguồn: ngân hàng câu hỏi
> trong `private/`, bài của tôi `du_an/Bai_nop/`, sơ đồ `du_an/vp/png/`, code `du_an/app/`, ghi chú
> `du_an/docs/DEFENSE.md`. Mỗi lượt: hỏi một câu (chọn theo trọng số các nhóm, ưu tiên câu tôi trả lời yếu), chờ tôi
> trả lời; rồi hỏi vặn một câu WHY, HOW hoặc WHAT IF dựa trên chính câu trả lời của tôi; rồi chấm 0 đến 10 theo bốn
> ý: đúng, cụ thể với dự án (tên lớp, bảng, trang), có bằng chứng mở được, ngắn gọn; rồi đưa câu trả lời tốt hơn
> bằng chính dự án của tôi. Thỉnh thoảng bảo tôi mô tả từng bước thao tác VP (Synchronize, Generate Database,
> Instant Generator, Open Specification). Sau 10 câu: tổng kết, liệt kê câu cần tập lại. Hỏi bằng tiếng Việt.

Làm ít nhất hai vòng; vòng hai chỉ các câu dưới 7 điểm. Tập nói thành tiếng, có bấm giờ.

## 7. Thái độ trong phòng thi

- Trung thực. "Phần đó em chưa làm; nếu làm em sẽ thêm lớp X ở tầng service và bảng Y" tốt hơn nói vòng.
- Câu "sơ đồ có phải tự vẽ không": trả lời đúng sự thật, và làm lại một thao tác ngay để chứng minh.
- Chỉ, đừng tả: mở đúng hình, đúng dòng code trong vài giây (đánh dấu sẵn trang trong PDF, mở sẵn file).
- Bị ngắt giữa chừng: trả lời câu mới, rồi quay lại dòng tiếp theo của kịch bản.
- Không biết: nói cách mình sẽ tìm ra (xem sơ đồ nào, chạy test nào), đừng bịa.

## 8. Sự cố hay gặp và cách xử lý

| Sự cố | Xử lý |
|---|---|
| VP báo "Workspace in use" khi mở file | đã có VP khác đang mở: bấm OK, Cancel ở Workspace Launcher, mở file bằng Project → Open trong VP đang chạy |
| Cửa sổ What's New hiện khi mở VP | bấm X, chọn No (hiện lại mỗi lần mở VP; không tắt hẳn được) |
| VP hỏi lưu khi đóng file tập dượt | Don't Save (giữ file tập dượt chưa sync cho lần sau) |
| VP hết hạn dùng thử | không sửa được tại chỗ: kiểm số ngày từ hôm trước; dự phòng bằng ảnh mọi sơ đồ và ảnh chụp các bước thao tác trong `docs/evidence/` |
| Cổng 8080 bận, app không lên | còn một tiến trình java cũ: dừng nó (Windows: Task Manager; Mac: Activity Monitor) rồi chạy lại |
| CSDL bị khoá | DB Browser đang mở file đó: đóng DB Browser |
| Test end-to-end lỗi vì dữ liệu cũ | chạy lại với dữ liệu mới (lệnh reset của dự án) |
| Máy đòi khởi động lại để cập nhật | hoãn cập nhật từ hôm trước (`playbook/09`, mục 4) |
| Máy chiếu, màn hình nhỏ | phóng to VP, tăng cỡ chữ trình soạn code; tập trước ở độ phân giải thấp |
| Mất mạng | mọi thứ chạy local; không phụ thuộc trang web ngoài trong lúc demo |
