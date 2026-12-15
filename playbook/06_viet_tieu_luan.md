# 06. Viết tiểu luận

Bài viết bằng tiếng Anh, ngôi thứ nhất. Độ dài tham khảo: bài mẫu thầy chỉ 105 đến 106 trang, bài V6 141 trang
(nhiều hình). Thầy từng ghi "mỗi chương khoảng 15 trang"; dài hơn chỉ đáng khi mỗi trang có nội dung thầy chấm.

## 1. Định dạng (bộ dựng `templates/tieu_luan` làm sẵn)

| Thứ | Quy định trong bài V6 |
|---|---|
| Trang | A4; lề trái 2.5 cm, phải 2 cm, trên 2 cm, dưới 2 cm; trang ngang cho sơ đồ rộng (lề 1.5 cm) |
| Chữ | Times New Roman 13, giãn dòng 1.25, cách đoạn sau 4 pt, canh đều |
| Đề mục | `CHAPTER n. TITLE` (16 pt, đậm, sang trang mới); `n.m. Title` (13.5 pt); `n.m.k. Title` (13 pt) |
| Hình | căn giữa, chú thích **dưới** hình: `Figure 2.1. ...` nghiêng 11 pt; đánh số theo chương |
| Bảng | chú thích **trên** bảng: `Table 2.1. ...`; chữ 11 pt; hàng tiêu đề tô nền nhạt, lặp lại khi bảng sang trang; hàng không bị tách |
| Code | Consolas 9 pt, khối code không bị tách trang |
| Đầu trang, chân trang | tên môn và đề tài ở đầu trang (phải, nghiêng, xám); số trang giữa chân trang; bìa không có |
| Mục lục | tự động, mức 1 đến 2; số trang khớp trang thật |
| Số | dấu chấm thập phân (0.97), `%` liền số hoặc cách theo một kiểu thống nhất |

Bìa: tên học viện, tên môn, "COURSE ESSAY", tên đề tài, phụ đề, khối Student / Student ID / Class (thêm Group,
Lecturer, Version nếu lớp bạn yêu cầu), "Hanoi, <tháng> <năm>". Tên file theo quy định thầy ghi cho lớp bạn
(lớp 04: `minorthesis_04_<nhóm>_<tên>.pdf`).

## 2. Cấu trúc và nội dung từng mục

Cấu trúc 6 chương theo bài mẫu, tên mục theo bài V6. Cột "Câu" là số câu trong ngân hàng 50 câu mà mục đó trả lời:
viết mục đó sao cho khi thầy hỏi câu ấy, sinh viên mở đúng trang.

### Phần đầu
| Mục | Viết gì | Câu |
|---|---|---|
| Abstract + Keywords | đoạn 1: hệ thống là gì, bài đi qua 6 phần, công việc cả kỳ dẫn tới đâu; đoạn 2: kết quả bằng số (số yêu cầu, use case, sơ đồ, bảng, lớp, test, kết quả AI) và một câu về giới hạn | |
| Abbreviations | bảng viết tắt (AI, API, BCE, CRUD, DAO, DDL, ERD, FR/NFR, MoSCoW, MVC, ORM, SRS...) | |
| Table of Contents | tự động | |
| Introduction | mục đích; bảng "chương ↔ bài tập trong kỳ mà nó dựa trên"; cách đọc bài; nếu có vòng sửa: bảng thay đổi kèm lý do | |

### Chapter 1. Requirement Determination
| Mục | Viết gì | Câu |
|---|---|---|
| 1.1 Requirements in the Development Life Cycle | yêu cầu nằm ở đâu trong SDLC, vì sao sai ở đây đắt nhất | 3 |
| 1.2 Investigation Approach | thu thập yêu cầu bằng cách nào (phỏng vấn, quan sát, tài liệu, bảng hỏi), với ai | 6 |
| 1.3 Business Context and Activities | doanh nghiệp, sản phẩm, quy mô, hoạt động chính | 1 |
| 1.4 Stakeholder Analysis | bảng bên liên quan: vai trò, mối quan tâm, ảnh hưởng | 4 |
| 1.5 Information Analysis | thông tin cần quản lý, ai tạo, ai dùng | 1 |
| 1.6 Current Problems + 1.6.1 The As-Is Process | bảng vấn đề → nguyên nhân gốc → hệ quả; BPMN As-Is chỉ ra từng vấn đề | 13 |
| 1.7 Scope, Boundary and Context | trong và ngoài phạm vi; ranh giới hệ thống | |
| 1.8 System Objectives + 1.8.1 The To-Be Process | mục tiêu đo được; BPMN To-Be, so với As-Is | 13 |
| 1.9 From Stakeholders to Needs | nhu cầu (N01...) gắn với bên liên quan | |
| 1.10 Business Rules + 1.10.1 Transaction States | bảng BR01...; bảng trạng thái và chuyển trạng thái của đơn hàng, thanh toán | 28 |
| 1.11 Functional Requirements | FR01... có tác nhân, kích hoạt, kết quả | 5, 8 |
| 1.12 Non-functional Requirements | NFR có con số và cách đo | 5, 9 |
| 1.13 Requirement Cards and Acceptance Criteria | vài thẻ yêu cầu với tiêu chí chấp nhận (Given/When/Then hoặc fit criterion) | 8 |
| 1.14 Prioritization | MoSCoW, vì sao | |
| 1.15 Validating the Requirements | kiểm định: bản nháp yếu → bản tốt, cách kiểm | |
| 1.16 Managing Requirement Change | quy trình khi có yêu cầu mới | 10 |
| 1.17 Traceability | ma trận nhu cầu → FR → use case | 8, 50 |
| 1.18 Requirements for the AI Extension | yêu cầu riêng cho phần AI | 47 |
| 1.19 Actors; 1.20 Use Case Model (1.20.1 General, 1.20.2 Detailed) | actor; use case tổng quát và chi tiết từng phân hệ | 14 |
| 1.21 Use Case Specifications | đặc tả các use case chính (bài mẫu 6, bài V6 6): tiền điều kiện, luồng chính, luồng thay thế, ngoại lệ, hậu điều kiện, luật | 15 |
| 1.22 Chapter Summary | tóm tắt bằng số; sáu thành phần HTTT; SRS nằm ở đâu trong chương | 1, 7 |

### Chapter 2. Analysis
| Mục | Viết gì | Câu |
|---|---|---|
| 2.1 Class Diagram (2.1.1 Classes, Attributes and Responsibilities; 2.1.2 Relationships; 2.1.3 Design Decisions Visible in the Model) | lớp phân tích có kế thừa; bảng lớp và trách nhiệm; quan hệ và multiplicity; quyết định thấy được trên mô hình | 36, 38 |
| 2.2 Activity Diagram (một mục con cho mỗi use case chính) | activity có swimlane, giải thích nhánh và luật | 11 |
| 2.3 Context Diagram | thực thể ngoài và luồng | 12 |
| 2.4 Data Flow Diagram (Level 1) | tiến trình, kho, cân bằng với context (bảng đối chiếu luồng) | 12 |
| 2.5 Chapter Summary | | |

### Chapter 3. AI in E-commerce (theo ghi chú AI của thầy trong `private/`)
| Mục | Viết gì |
|---|---|
| 3.1 Where AI Can Help | các cơ hội AI trong chuyên đề, bảng so sánh |
| 3.2 Selecting the AI Component | chọn một, vì sao, phương án bỏ |
| 3.3 Business Problem and Requirements; 3.4 AI Requirements and Data Requirements | bài toán, yêu cầu AI, dữ liệu cần |
| 3.5 Use Cases of the AI; 3.6 Data Flow | use case AI (generalization nếu nhiều cách), luồng dữ liệu |
| 3.7 The AI Component in the System; 3.8 Input and Output Specification | thành phần, giao diện vào ra |
| 3.9 Non-functional Requirements; 3.10 Failure, Fallback and Human Control; 3.11 Risk Analysis | NFR của AI, khi AI sai thì sao, rủi ro |
| 3.12 Evaluation Metrics and Results | đo trên dữ liệu có nhãn, so với cách không AI (bài V6: hit@1 0.97 so với 0.23) |
| 3.13 Traceability; 3.14 Summary | |

Phần AI phải **chạy thật trong ứng dụng** và đo được; bài V6 bị thầy chỉ ra khi chương 3 còn là nội dung cũ không có
trong thiết kế và code.

### Chapter 4. Data Model (`playbook/04`)
| Mục | Viết gì | Câu |
|---|---|---|
| 4.1 Class Diagram with Multiplicity, Labels and ORM | năm thứ thêm vào lớp phân tích; hình cài Table per subclass | 31 |
| 4.2 Data Model (4.2.1 Tables Generated by Synchronize; 4.2.2 Product and Its Kinds; 4.2.3 Why Each Attribute Is Stored; 4.2.4 Data Not Stored) | hình ba bước Synchronize; ERD sinh ra; bảng thuộc tính và lý do lưu; dữ liệu cố ý không lưu | 31, 32 |
| 4.3 Data Model → DB | Generate Database (hình hộp thoại), DDL, CSDL thật; bảng ánh xạ lớp → bảng | 32 |
| 4.4 Normalization (4.4.1 From an order slip to 3NF; 4.4.2 Keys, dependencies and constraints) | `playbook/04`, mục 5 | 33, 34, 35 |
| 4.5 Chapter Summary | | |

### Chapter 5. Design (`playbook/05`)
| Mục | Viết gì | Câu |
|---|---|---|
| 5.1 Class Design (5.1.1 What I updated; 5.1.2 Attributes and methods; 5.1.3 Relationships) | lớp thiết kế = lớp data model + method; vì sao không dùng aggregation | 36, 37, 38, 39 |
| 5.2 Layer (5.2.1 Layers and packages; 5.2.2 DAO; 5.2.3 Controllers and services; 5.2.4 Classes each view works with; 5.2.5 AI in the layers) | tầng, package, phụ thuộc, REST và quyền truy cập | 16 đến 30 |
| 5.3 Database Revised | luật thêm tay (CHECK, UNIQUE, ON DELETE), mỗi luật một BR | 41 |
| 5.4 Sequence Diagram | sequence thiết kế cho use case chính | 23, 40 |
| 5.5 Code Generated (5.5.1 Generating with VP; 5.5.2 From model elements to code; 5.5.3 Packages; 5.5.4 Class code; 5.5.5 How the code is checked; 5.5.6 Does the generated code run?) | Instant Generator, ánh xạ phần tử mô hình → code, kết quả biên dịch thật | câu demo 19/11 |
| 5.6 Conclusion | một phần tử đi qua ba mô hình (lớp phân tích → lớp ORM → bảng → lớp thiết kế → code) | 37 |

### Chapter 6. Code
| Mục | Viết gì | Câu |
|---|---|---|
| 6.1 Implementation Strategy and Environment | công nghệ, vì sao, phiên bản | |
| 6.2 Project Structure: the Design Packages | cây thư mục = package thiết kế | 17 |
| 6.3 The Database Comes from the Data Model | DDL VP + luật thêm tay + script kiểm | 32 |
| 6.4 DAO; 6.5 Model Classes and Business Rules; 6.6 Services: One Use Case Step, One Transaction; 6.7 Controllers and Views | trích code ngắn (copy từ code thật), giải thích | 26 đến 30, 42 |
| 6.8 The Running System | ảnh màn hình đặt cạnh code tương ứng, số đánh dấu nối hai bên | 46 |
| 6.9 Keeping Code and Design Consistent | script đối chiếu, kết quả | |
| 6.10 Testing; 6.11 Traceability from Requirement to Test | ba mức test, số liệu thật; bảng yêu cầu → test | 43, 44, 50 |
| 6.12 The AI in Code | | 47 |
| 6.13 Limitations and Future Work (6.13.1 what-if: bốn thay đổi và chỗ chúng chạm tới) | giới hạn thật; vài thay đổi giả định và lớp, bảng bị ảnh hưởng | 25, 47, WHAT IF |
| 6.14 Chapter Summary | | |

### Phần cuối
| Mục | Viết gì | Câu |
|---|---|---|
| Conclusion | mỗi chương một câu kết quả bằng số; ba bài học; ba điểm mạnh, ba điểm yếu tự đánh giá | 45, 49 |
| References | danh mục [n] | |

## 3. Văn phong

- **Ngôi thứ nhất, giọng của người làm**: "I chose Table per subclass because...". Nêu **lựa chọn, phương án đã bỏ,
  chỗ còn phân vân**. Đây là thứ phân biệt bài tự làm với bài chép.
- **Câu cụ thể, có số, kiểm được**: "the cart refuses a quantity above the stock (BR02)" thay vì "the system ensures
  data integrity".
- **Không dùng**: gạch ngang dài (U+2014) và gạch ngang vừa (U+2013) (dùng dấu phẩy, hai chấm, ngoặc); dấu chấm tròn
  đầu dòng (dùng danh sách đánh số hoặc gạch `-` của bộ dựng); câu mở và kết sáo rỗng ("In today's digital era",
  "plays a crucial role", "In conclusion, this chapter has...", "delve", "seamless", "leverage", "robust",
  "comprehensive", "cutting-edge", "pivotal", "a testament to", "harness"). `tools/soat_van_phong.py` liệt kê đủ.
- **Mỗi hình, mỗi bảng**: một câu dẫn nhắc tới nó trước ("Figure 2.1 shows..."), hình hoặc bảng, rồi 1 đến 3 câu đọc
  nó (điều gì đáng chú ý, quyết định nào thấy được). Không để hình nào không được nhắc.
- **Trích code**: chỉ chép từ code thật (script soát kiểm từng dòng có trong dự án); ngắn, có chú thích dòng.
- **Tên**: đúng tên trong VP và code, viết y như vậy (`OrderItem`, không "order item" chỗ này "Order Item" chỗ kia).
- **Câu ngắn vừa**: một ý một câu; đoạn 3 đến 6 câu.

## 4. Trích dẫn và tài liệu tham khảo

- Trong bài: `[n]`, đánh số theo thứ tự xuất hiện. Chỉ trích những gì đã mở và đọc.
- Nguồn nên có: tài liệu của thầy (slide, đề bài tập, ghi chú AI, "Từ phân tích đến thiết kế", ngân hàng câu hỏi vấn
  đáp), sách nền (ví dụ Dennis, Wixom, Roth: *Systems Analysis and Design*; Sommerville: *Software Engineering*;
  Fowler: *UML Distilled*; Larman: *Applying UML and Patterns*; Elmasri, Navathe: *Fundamentals of Database Systems*),
  đặc tả UML và BPMN của OMG, tài liệu hướng dẫn của Visual Paradigm cho các chức năng đã dùng.
- Mỗi mục trong danh mục: tác giả, tên, nơi xuất bản hoặc URL, năm; kiểu ghi thống nhất. Skill `tieu-luan-ptit` (mục
  `references/trich-dan-tai-lieu.md`) có quy tắc chi tiết.

## 5. Khi có vòng sửa sau buổi đánh giá

- Giữ bản đã nộp trước (`Luu_tru/`); bản mới tăng số phiên bản nếu lớp bạn ghi phiên bản trên bìa.
- Bảng "Changes since ..." ở phần mở đầu: thay đổi, mục, lý do (câu thầy hỏi hoặc số câu trong ngân hàng).
- Nếu muốn thầy thấy ngay phần mới: in chữ mới màu đỏ C00000 bằng script so câu với bản cũ (bài V6 dùng
  `Nguon/mark_changes.py` của dự án tham khảo; sửa đường dẫn cho dự án của bạn).
