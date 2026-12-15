# 04. Data Model → DB

Tiêu chí 2 của thầy. Thầy kiểm bằng cách bảo bấm Synchronize trên VP, hỏi NOT NULL lấy từ đâu, database thật ở đâu,
và chuẩn hoá tới đâu. Mọi bước dưới đây đã được bấm thử thật trên VP 18.1 Enterprise (bản dùng thử).

## 1. Từ lớp phân tích sang lớp ORM: năm thứ thêm vào

Câu trả lời ngắn khi thầy hỏi: *"Em giữ nguyên các lớp phân tích và thêm năm thứ để VP sinh được bảng: kiểu và id,
multiplicity của thuộc tính, multiplicity và role name ở hai đầu liên kết, stereotype ORM Persistable, và chiến lược
kế thừa Table per subclass. Sau đó em chạy Synchronize to Entity Relationship Diagram."*

1. **Stereotype**: chuột phải lớp → Stereotypes → **ORM Persistable**. Chỉ lớp có stereotype này mới có tab ORM Class
   Detail ở bước 5 (mở nhầm lớp phân tích thì không thấy tab).
2. **Kiểu và id**: nháy đúp thuộc tính, gõ dạng `productId : Integer`. Khoá chính được chọn lúc Synchronize.
3. **Multiplicity của thuộc tính**: chuột phải thuộc tính → Open Specification → Multiplicity `1` (bắt buộc, sinh
   NOT NULL) hoặc `0..1` (được trống, sinh NULL). Đây là câu trả lời cho "NOT NULL lấy từ đâu".
4. **Hai đầu liên kết**: chuột phải đường liên kết → Open Specification → tab của từng đầu (From / To) → Role name,
   Multiplicity.
5. **Kế thừa**: chuột phải lớp cha (Product) → Open Specification → tab **ORM Class Detail** → nút **Subclasses...**
   → chọn cả các lớp con (bấm lớp đầu, giữ Shift bấm lớp cuối) → ô *Inheritance Strategy* ở dưới chọn **Table per
   subclass** → Apply → Close → OK. Làm tương tự với các cây kế thừa khác.

   Bẫy: ô *Inheritance Strategy* ở dưới chỉ là chỗ chọn chiến lược để áp dụng, mỗi lần mở hộp thoại nó lại hiện mặc
   định *Table per class hierarchy*. Chiến lược đang dùng là chữ trong ngoặc ở mỗi dòng, ví dụ
   "BookDetail (Table per subclass)". Thầy hỏi thì chỉ vào chữ trong ngoặc.

Vì sao Table per subclass (câu hay bị hỏi): gộp một bảng thì thừa nhiều cột trống (bài V6: 15 cột, 11 cột trống ở một
dòng sách); mỗi lớp cụ thể một bảng thì lặp cột của lớp cha và CartItem, OrderItem phải có nhiều khoá ngoại. Table per
subclass giữ dữ liệu chung một chỗ và một khoá `ProductId` cho mọi tham chiếu.

## 2. Synchronize to Entity Relationship Diagram

1. Lưu một bản tập dượt trước (Save As `2_DataModel_truoc_sync.vpp`), rồi làm trên file chính.
2. Mở sơ đồ lớp ORM. Chuột phải **vào chỗ trống** của sơ đồ → **Synchronize to Entity Relationship Diagram**.
3. Hộp thoại đầu ghép sơ đồ lớp với một ERD mới → OK.
4. Hộp thoại *Select Primary Key*: VP đề xuất *Auto Generate* (tự thêm cột `ID`). Với từng dòng, bấm ô Primary Key,
   nhấn **Home** (chọn mục đầu, chính là thuộc tính `...Id` của lớp đó) rồi **Enter**. Lớp con không có trong danh
   sách vì dùng khoá của lớp cha. Kéo thanh cuộn kiểm hết các dòng, rồi OK.
5. VP sinh ERD. Chỉnh tay (và ghi trong bài là chỉnh tay):
   - tên cột khoá ngoại VP ghép tên lớp với tên khoá (`CategoryCategoryId`) → đổi thành tên khoá được tham chiếu
     (`CategoryId`); khoá tự tham chiếu đặt tên có nghĩa (`ParentId`);
   - bảng trùng từ khoá SQL: `Order` → `Orders`;
   - sắp lại vị trí bảng cho sạch (15 điểm ở `playbook/03`).
6. Ảnh chụp từng bước (hộp thoại Synchronize, Select Primary Key, ERD sinh ra) lưu vào `docs/evidence/`; bài V6 đưa
   ba bước này vào một hình (Hình 4.3) để thầy thấy ERD là sinh ra, không vẽ tay.

## 3. Generate Database

1. **Tools → DB → Generate Database...**
2. *Generate Database* = Create Database; *Schema* = <All>; tick **Generate DDL**; không tick *Export to database*;
   tick Upper Case SQL nếu muốn.
3. **Database Options** → tick hệ quản trị dùng trong app (bài V6: **SQLite**) → OK.
4. *Output Path*: chọn thư mục → OK → chờ **Finish 100%** → Close.
5. Mở file `.ddl` vừa sinh: các câu `CREATE TABLE` có PRIMARY KEY, NOT NULL, FOREIGN KEY. Chép vào `db/vp_ddl.sql`.
6. **Database thật**: chạy DDL đó trên một file SQLite trống, nạp dữ liệu mẫu, mở bằng DB Browser for SQLite (chế độ
   chỉ đọc). Claude viết script nhỏ `db/make_vp_db.py` làm việc này (mẫu: `reference/abc-online-shop/db/vp/`).
   Thầy hỏi "database thật đâu" thì mở file này.

Bẫy: VP chỉ viết UNIQUE cho cột được đánh dấu unique trong ERD. Muốn DDL có UNIQUE thì đánh dấu ngay trong ERD; nếu
thêm bằng tay ở bước sau thì giải thích được vì sao.

## 4. Database revised (thuộc chương Design)

Data model không chứa được mọi luật nghiệp vụ. Bài V6 thêm bằng script: 34 CHECK, 9 UNIQUE, 5 ON DELETE CASCADE, mỗi
luật có chú thích `-- rule` và số luật nghiệp vụ (BR..). Một script kiểm (`db/compare_schema.py` của dự án tham khảo)
báo lỗi nếu schema của app làm mất bảng, cột, kiểu hay khoá mà VP đã sinh. Câu trả lời khi thầy hỏi "sao DDL không có
CHECK": *"Data model không có chỗ cho luật đó; em thêm ở mục Database Revised, mỗi luật gắn với một BR, và script
kiểm schema của app vẫn đúng là bảng VP sinh cộng các luật đó."*

## 5. Chuẩn hoá (Q33, Q34, Q35)

Bài V6 làm một mục riêng (4.4) đi từ **phiếu đơn hàng của quy trình thủ công** (bảng phẳng, nhóm lặp) tới đúng các
bảng VP sinh:

1. **0NF → 1NF**: tách nhóm lặp (các dòng hàng) ra để mỗi ô một giá trị; xác định khoá (OrderId, dòng).
2. **1NF → 2NF**: bỏ phụ thuộc bộ phận (thuộc tính chỉ phụ thuộc ProductId, như tên hiện tại của sản phẩm, sang bảng
   Product).
3. **2NF → 3NF**: bỏ phụ thuộc bắc cầu (thông tin khách hàng phụ thuộc CustomerId sang bảng Customer).
4. Ghi khoá, phụ thuộc hàm, ràng buộc của từng bảng kết quả (bài V6: Bảng 4.7 cho Orders và OrderItem).
5. **Nói rõ chỗ cố ý không chuẩn hoá** và vì sao. Ví dụ bài V6: OrderItem giữ tên và giá lúc mua (luật BR03) không
   trái chuẩn hoá vì đó là dữ kiện lúc mua, phụ thuộc cả đơn lẫn sản phẩm; Orders giữ TotalAmount (giá trị dẫn xuất,
   giữ vì là số tiền khách đã xác nhận, có CHECK) và CustomerId cạnh AddressId (AddressId → CustomerId theo BR06,
   giữ để lịch sử đơn và phép kiểm quyền không phải đi qua Address).

Một lượt soát độc lập đã bắt lỗi ở đúng mục này trong bài V6 (khoá phải đứng đầu mỗi quan hệ; phụ thuộc giữ có chủ ý
phải ghi ra). Soát kỹ mục chuẩn hoá hơn các mục khác.

## 6. Câu hỏi hay gặp

| Câu hỏi | Trả lời |
|---|---|
| Lớp phân tích sao không có kiểu, không có id? | Phân tích mô tả khái niệm nghiệp vụ; kiểu, id, khoá là chuyện lưu trữ, thêm ở data model |
| Kế thừa ở đâu? | lớp phân tích và lớp ORM; ERD: mỗi lớp con một bảng, khoá vừa là PK vừa là FK; code: `class BookDetail extends Product` |
| NOT NULL lấy từ đâu? | multiplicity của thuộc tính: `1` là NOT NULL, `0..1` cho phép NULL |
| Vì sao bảng tên Orders? | ORDER là từ khoá SQL |
| Vì sao đổi tên cột khoá ngoại? | VP ghép tên lớp với tên khoá; đổi cho dễ đọc; đây là chỉnh tay duy nhất ngoài tên bảng và bố cục |
| Database thật đâu? | CSDL tạo từ đúng file DDL VP sinh, mở trong DB Browser |
| Order và OrderDetail sao tách bảng? (Q34) | một đơn nhiều dòng; gộp thì lặp thông tin đơn ở mọi dòng, sửa một chỗ phải sửa nhiều chỗ |
