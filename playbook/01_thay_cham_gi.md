# 01. Thầy chấm gì

Ghi theo những gì lớp 04 đã nhận trong học kỳ mùa thu 2026. Lớp khác có thể khác ngày hoặc khác chi tiết: luôn
ưu tiên điều thầy ghi trên bảng cho lớp mình, rồi mới tới tài liệu này. Nguyên văn tài liệu của thầy nằm trong gói
riêng (`private/`).

## 1. Các mốc yêu cầu

| Mốc | Thầy yêu cầu | Ghi chú cho bạn |
|---|---|---|
| Bài A1 | Điều tra hệ thống thông tin thương mại điện tử, cá nhân, 8 đến 10 trang | nguồn cho chương 1 (bối cảnh, bên liên quan, vấn đề) |
| Bài A2, A3, Kiểm tra 01, Design 01 | yêu cầu và use case (A2 kèm bản mẫu AI gợi ý sản phẩm); mô hình dữ liệu, hành vi, cấu trúc (A3, Kiểm tra 01); thiết kế phân tầng (Design 01) | nguồn cho chương 1, 2, 5 |
| Bài A6 (01/10) | thiết kế và code một bản mẫu AI; **từ đây mọi bài nộp bằng tiếng Anh** (bài, chú thích Figure/Table, tên file, tên thư mục trong gói nộp) | số thập phân dấu chấm |
| 21/10 | tiểu luận 5 chương: Requirement Determination, Analysis, AI in E-commerce, Design, Code; mỗi chương khoảng 15 trang | |
| 28/10 | chương Design làm lại theo thứ tự: lớp phân tích, data model và database, lớp thiết kế, tầng + lớp + quan hệ, sinh code từ phần tầng, kết luận; bảng ghi "generate DB, figures" | đây là gốc của chương 4 và 5 về sau |
| 29/10, 5/11 | đánh giá Design; đánh giá code | |
| 12/11 | đánh giá tiểu luận final + demo từng sinh viên. Bảng ghi **5 tiêu chí** (mục 2) và chuỗi ANALYSIS → DATAMODEL → DESIGN (mục 3). Thầy chỉ định một bài V5 của lớp khác làm mẫu (bài mẫu, trong gói riêng) | sau buổi này bài tham khảo đổi sang 6 chương như bài mẫu |
| 18/11 | tên file bài cuối `minorthesis_04_<nhóm>_<tên>`, chỉ tiếng Anh, nộp trước 23:30 thứ Tư | lớp bạn có thể có tên khác: hỏi |
| 19/11 | đánh giá final + demo. Thầy hỏi: **"code sinh ra từ Visual Paradigm hiện tại chạy chưa?"** | người soạn kit khựng ở câu này; câu trả lời đúng ở `playbook/05`, mục 6 |
| 17/12 | vấn đáp cuối kỳ: không nộp gì trước; hỏi như buổi demo, thêm **"bài có gì mới"** và **"có gì ấn tượng"**; câu hỏi lấy từ ngân hàng 50 câu | |

## 2. Năm tiêu chí (bảng ngày 12/11)

| # | Tiêu chí | Thầy muốn thấy |
|---|---|---|
| 1 | Biểu đồ lớp phân tích **có kế thừa** | lớp nghiệp vụ, thuộc tính chưa có kiểu, chưa có id; Product là lớp cha, các loại hàng là lớp con (bài mẫu và bài V6: BookDetail, LaptopDetail, PhoneDetail, ApparelDetail); có thể thêm Customer (VIP, New), Payment (Cash, Card) |
| 2 | **Data Model → DB** | lớp phân tích thêm kiểu, id, multiplicity, role name, «ORM Persistable», chiến lược kế thừa; ERD **sinh** bằng Synchronize to Entity Relationship Diagram (không vẽ tay); DDL sinh bằng Generate Database; CSDL thật |
| 3 | **Class Design = lớp phân tích + method** | giữ đúng các lớp của data model, thêm method có tham số và kiểu trả về; lớp con ghi đè method |
| 4 | **Layer → sinh code** | mỗi lớp nằm trong một tầng (package); code khung sinh bằng Instant Generator từ các lớp đã xếp tầng |
| 5 | **Code + Demo** | code theo đúng package và tên của thiết kế, SQL dùng đúng tên bảng VP sinh, ứng dụng chạy, màn hình nào cũng chỉ ra được code tương ứng |

## 3. Chuỗi ba mô hình (bảng ngày 12/11)

```
ANALYSIS  →  DATAMODEL                                         →  DESIGN
             class diagram with multiplicity, labels, ORM          class design
             data model                                            layer + relationship
             database                                              database (revised)
```

Bài V6 làm đúng chuỗi này bằng **ba file VP**: `1_Analysis.vpp` → `2_DataModel.vpp` → `3_Design.vpp`, file sau là file
trước cộng thêm phần mới; cộng một file tập dượt `2_DataModel_truoc_sync.vpp` (chưa có ERD) để bấm Synchronize trước
mặt thầy. "Database (revised)" ở DESIGN là các luật CSDL mà data model không chứa được (CHECK, UNIQUE, ON DELETE),
thêm bằng tay và giải thích.

## 4. Ngân hàng 50 câu vấn đáp

Cách thi (theo đầu tài liệu): sinh viên mang laptop, mở các bài đã làm trong học kỳ; thầy chọn câu trong ngân hàng;
sinh viên trả lời miệng và dùng chính sản phẩm của mình làm bằng chứng (sơ đồ UML, code, cấu trúc package...); thầy
hỏi thêm về quyết định thiết kế. Ba kiểu câu hỏi thêm: **WHY** (vì sao chọn), **HOW** (biến thành package, lớp,
method thế nào), **WHAT IF** (nếu yêu cầu, kiến trúc, CSDL thay đổi thì sao).

| Nhóm | Câu | Chủ đề (diễn giải) | Trọng số |
|---|---|---|---|
| 1. IS Fundamentals and SDLC | 1 đến 5 | HTTT và thành phần; phân tích khác thiết kế; các pha SDLC; bên liên quan; yêu cầu chức năng và phi chức năng | khái niệm 15 % |
| 2. Requirements Engineering | 6 đến 10 | thu thập yêu cầu; SRS; một FR đi tới thiết kế, code; NFR đo thế nào; yêu cầu mới sau khi đã thiết kế | yêu cầu và quy trình 15 % |
| 3. Business Processes and Use Cases | 11 đến 15 | quy trình mua hàng; **context + DFD mức 1** (Q12); **As-Is và To-Be** (Q13); biểu đồ use case; đặc tả Place Order | (chung với nhóm 2) |
| 4. System Decomposition and Package Design | 16 đến 20 | từ yêu cầu tới package; trách nhiệm package; **phân rã theo nghiệp vụ hay theo tầng** (Q18); cohesion, coupling; **Order cần Product: phụ thuộc vòng** (Q20) | 20 % |
| 5. Three-Layer Architecture | 21 đến 25 | kiến trúc và trách nhiệm tầng; xếp lớp vào tầng; luồng đặt hàng qua các tầng; **vì sao Controller không chạy SQL** (Q24); đổi hệ quản trị CSDL | kiến trúc và cài đặt 20 % |
| 6. Controller, Service, DAO, Model | 26 đến 30 | trách nhiệm bốn thành phần; một method controller; **luật nghiệp vụ nằm ở Service hay DAO** (Q28); một method DAO; vòng đời Model Order | (chung với nhóm 5) |
| 7. Database Design and Normalization | 31 đến 35 | ERD; một bảng thật; **chuẩn hoá bảng order từ 1NF tới 3NF** (Q33); vì sao Order và OrderDetail tách bảng; chuẩn hoá ảnh hưởng Model, DAO | UML và CSDL 20 % |
| 8. UML Class and Interaction Modeling | 36 đến 40 | biểu đồ lớp; use case thành lớp và method; **association, aggregation, composition, inheritance** (Q38); quan hệ giữa Customer, Cart, Order...; **sequence đặt hàng** (Q40) | (chung với nhóm 7) |
| 9. Data Integrity, Testing, and Quality | 41 đến 45 | toàn vẹn khi đơn có 5 sản phẩm; **giao dịch, commit, rollback** (Q42); các mức test; kịch bản test checkout; đánh giá chất lượng | |
| 10. System Evaluation and Project Defense | 46 đến 50 | **demo một chức năng**; thêm tính năng gợi ý sản phẩm (Q47); **OrderController truy cập CSDL trực tiếp** (Q48); **ba điểm mạnh, điểm yếu** (Q49); bảo vệ trọn một use case từ yêu cầu tới code (Q50) | phản biện 10 % |

Cuối tài liệu thầy liệt kê 10 thứ sinh viên phải mở được: mục tiêu, phạm vi, yêu cầu; SRS và mô hình quy trình
nghiệp vụ; biểu đồ và đặc tả use case; DFD và cấu trúc package; sơ đồ kiến trúc ba tầng; biểu đồ lớp và sequence;
ERD, bảng quan hệ và chuẩn hoá; code có Controller, Service, DAO, Model; câu SQL và thao tác CSDL; test case và demo.

Kiến trúc chuẩn của môn (từ ngân hàng câu hỏi): ba tầng Presentation / Business Logic / Data Access với Controller,
Service, DAO, Model; quy trình Requirements → Use Cases → System Decomposition → Packages → Layers → Classes and
Methods → DAO → Models → Database. Bài làm phải có tầng Service rõ ràng.

## 5. Bài học từ bài tham khảo (để không đi lại đường sai)

1. **Làm theo bảng của thầy từng chữ.** Tên mục "Data Model → DB" trong bài V6 lấy đúng chữ trên bảng. Mục thầy ghi
   trên bảng mà bài không có tên mục tương ứng thì thầy coi như thiếu.
2. **Không thêm sơ đồ hay tầng mà không có lý do thầy công nhận.** Bản V4 thêm BPMN, ArchiMate, DFD, ERD ba mức; bản V5
   bỏ hết để giống bài mẫu; bản V6 đưa lại đúng ba sơ đồ (As-Is, To-Be, DFD mức 1) vì Q12 và Q13 hỏi tới chúng. Mỗi
   thứ thêm vào phải chỉ ra được câu hỏi hay yêu cầu nào cần nó.
3. **Data model phải sinh từ biểu đồ lớp.** Thầy kiểm bằng cách bảo bấm Synchronize trước mặt. ERD vẽ tay là mất
   tiêu chí 2.
4. **Bài quá trau chuốt mà không nói được thì bị nghi.** Ngày 12/11 thầy nghi người soạn kit không tự làm. Từ đó mọi
   thao tác Synchronize, Generate Database, Instant Generator đều làm bằng giao diện VP, có ảnh chụp, và tập lại
   được trước mặt thầy; câu "sơ đồ có phải tự vẽ" được trả lời trung thực.
5. **Câu "code VP sinh chạy chưa" cần số liệu, không cần chữa thẹn.** Code khung VP sinh không chạy được một mình và
   không được sinh ra để chạy; trả lời bằng kết quả biên dịch thật và chỉ ra phần mình viết thêm (`playbook/05`).
6. **"Có gì mới" phải có bảng.** Bài V6 có Bảng 2 "Changes since the demonstration": mỗi dòng là một thay đổi, nằm ở
   mục nào, và lý do (câu thầy hỏi hôm demo hoặc số câu trong ngân hàng). Phần chữ mới in màu đỏ (C00000) vì người
   soạn kit muốn thầy thấy ngay; chỉ làm vậy nếu lớp bạn cũng có vòng sửa sau demo.
7. **Code phải khớp thiết kế.** Bài Design 01 trước đó bị chê vì code lệch tên thiết kế và chữ trong hình quá nhỏ.
   Bài V6 có script đối chiếu tên lớp, thuộc tính, thao tác giữa thiết kế và code.
8. **Bài mẫu là thước đo, không phải khuôn để chép.** Bài V6 đối chiếu với bài mẫu từng chương (trang so sánh) để
   không thiếu mục, nhưng viết lại toàn bộ cho dự án của mình; độ trùng câu với bài mẫu khoảng 2 %, dồn ở chương 4
   (những câu mô tả thao tác VP).

## 6. Bài mẫu và bài tham khảo nằm ở đâu

| Bài | Ở đâu | Dùng để |
|---|---|---|
| Tiểu luận V6 (141 trang, chữ đỏ là phần sửa sau demo) | `downloads/tieu_luan_V6_tham_khao.pdf`, bản Word trong `private/bai_v6/` | mức chất lượng, độ sâu từng mục, cách lập luận |
| Bài mẫu thầy chỉ định: V4 (thầy phát cho lớp), V5 (thầy chỉ định làm theo sau buổi 12/11), bản minorThesis V1 (mới nhất, có code đặt cạnh message của sequence, ảnh DB Browser, 5 sequence) | `private/bai_mau/` | cấu trúc 6 chương, mức thầy đánh giá cao |
| Dự án tham khảo (code, test, 3 file VP, nguồn tiểu luận) | GitHub `Drake-Phamta/abc-online-shop` | cách tổ chức code ba tầng, script kiểm, bộ dựng tiểu luận |
| Ghi chú bảo vệ: DEFENSE (trả lời 50 câu), VP_DEMO (thao tác VP), trang kịch bản 5 tiêu chí | `private/` | mẫu để soạn bản của chính bạn |
