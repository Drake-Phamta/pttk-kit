# 10. Các bẫy đã gặp

Mỗi dòng là một lần mất thời gian thật trong lúc làm bài V6. Đọc trước để khỏi gặp lại.

## 1. Visual Paradigm (giao diện)

| Bẫy | Cách tránh |
|---|---|
| Mở một file .vpp khi VP đang chạy: VP thứ hai dừng ở "Workspace in use, please choose a different one" | chỉ một cửa sổ VP; mở file khác bằng Project → Open. Lỡ rồi: OK, rồi Cancel ở Workspace Launcher |
| Hộp What's New hiện mỗi lần mở VP; đổi tuỳ chọn không tắt được | bấm X, chọn No; tính vào thời gian mở máy trước giờ thi |
| Tab ORM Class Detail không thấy | chỉ lớp có stereotype «ORM Persistable» mới có tab này; kiểm đang mở lớp của data model, không phải lớp phân tích |
| Ô Inheritance Strategy luôn hiện *Table per class hierarchy* | ô đó là chỗ chọn để áp dụng; chiến lược đang dùng là chữ trong ngoặc ở từng lớp con |
| Synchronize đề xuất *Auto Generate* khoá (thêm cột `ID`) | chọn khoá cho từng lớp: bấm ô, Home, Enter |
| ERD sinh ra có cột `CategoryCategoryId` | đổi tên cột khoá ngoại bằng tay, ghi rõ trong bài là chỉnh tay |
| Bảng `Order` | ORDER là từ khoá SQL: đổi thành `Orders` |
| DDL không có UNIQUE | VP chỉ viết UNIQUE cho cột đánh dấu unique trong ERD: đánh dấu trước khi Generate Database |
| Instant Generator import nhầm lớp | tên kiểu được khớp với mọi lớp cùng tên trong project: đặt tên lớp duy nhất toàn project |
| Kiểu có `[]` hoặc `, ` thành `_` trong code sinh | đặt mảng bằng type modifier `[]`, không viết vào tên kiểu |
| Extend vẽ ngược chiều | mũi tên extend chỉ vào use case gốc; kiểm lại sau khi vẽ |
| Các cách khác nhau cho một mục tiêu bị vẽ thành extend | dùng generalization tới use case cha trừu tượng |
| Action nhận hai luồng vào trong activity | thêm merge node |
| Tên package bị dây đè hoặc lớp con che | để tên ở tab của package; nền package trong suốt khi dùng làm khung tầng |
| Phần tử có nhiều view hiện ký hiệu nhỏ ở góc trong ảnh | mỗi phần tử một view trên mỗi file, hoặc xoá ký hiệu khi xén ảnh |
| Chữ trong Note nhỏ hơn nhãn khác | đặt cỡ chữ cho Note bằng tay, kiểm trên ảnh |
| Ảnh xuất từ bản dùng thử có watermark | chụp vùng canvas (`playbook/03`, mục 5) |
| Sơ đồ quá rộng, chữ in ra 3 đến 4 pt | rộng tối đa khoảng 900 px (trang dọc) hoặc 1450 px (trang ngang) ở zoom 100 %, hoặc tách hình |
| Lỡ bấm lung tung trên file tập dượt | đóng file, Don't Save, mở lại |
| Bản dùng thử hết hạn trước buổi thi | tính ngày từ lúc cài; giữ ảnh mọi sơ đồ và ảnh các bước thao tác làm dự phòng |

## 2. Visual Paradigm (tự động hoá qua Open API, chỉ khi dùng toolkit trong `private/toolkit_vp/`)

- API trả đối tượng bọc mới mỗi lần gọi: so phần tử bằng `getId()`, không dùng `==`.
- Association có thể nằm ở mảng đầu kia: gom cả from-end lẫn to-end.
- Tên package, bảng phải duy nhất toàn project: `addChild` vào cha trước rồi mới `setName`, nếu không VP đặt
  "Package2", "EntityN".
- Xoá phần tử mô hình bật hộp thoại xác nhận làm treo plugin: đổi tên "_old" thay vì xoá, hoặc dựng project mới.
- Nhãn của connector là hộp trắng đục cao khoảng 18 px: đặt cách dây ít nhất 4 px kẻo che dây; hộp nhãn phải rộng
  hơn chữ khoảng 12 px kẻo VP in "ow...".
- Khoá ngoại identifying chỉ giữ được khi khoá ngoại có `setFrom/setTo` và `setSyncType(NOT_SYNC)`.
- Ghi file yêu cầu cho plugin bằng UTF-8 không BOM. Mở project có thể mất vài phút.

## 3. Word và bộ dựng tiểu luận

| Bẫy | Cách tránh |
|---|---|
| Trang trống nửa dưới | chuỗi "giữ với đoạn sau" thiếu vài pt: thu hình 0.5 cm, rút câu dẫn, dời hình (`tools/trang_trong.py` chỉ ra trang nào) |
| Chèn trang ngang làm hụt nửa trang dọc phía trước | gom hình ngang thành một khối, đặt cuối mục |
| Chú thích bảng hoặc hàng tiêu đề rơi một mình cuối trang | bộ dựng giữ hàng tiêu đề với hàng đầu; vẫn kiểm bằng `tools/soat_pdf.py` |
| Word giảm ảnh về 200 ppi khi xuất PDF, chữ nhỏ mờ khi phóng to | bộ dựng tắt nén ảnh và co ảnh về 265 ppi; Windows xuất bằng `ExportAsFixedFormat2` với chất lượng ảnh đầy đủ |
| Word COM treo khi gọi thẳng từ terminal | `make.py` chạy Word trong tiến trình riêng có giới hạn thời gian |
| Mục lục sai số trang | cập nhật mục lục (Windows tự làm; Mac bấm tay) rồi mới xuất PDF; `tools/soat_pdf.py` so số trang |
| PDF không có tên tác giả | xuất kèm thuộc tính tài liệu (bộ dựng ghi tác giả từ `config.py`) |
| File .docx của python-docx mang thông tin cũ "Microsoft Macintosh Word 2013" | bộ dựng ghi lại thuộc tính tài liệu |
| PDF trong thư mục nộp bị một trình soạn thảo ghi đè thành chữ | luôn kiểm file bắt đầu bằng `%PDF-` (`tools/soat_pdf.py` in ra); đặt bản nộp chỉ đọc |
| Dấu cách không ngắt quanh cả cụm "A → B" làm giãn chữ | chỉ dính mũi tên với từ trước |

## 4. Java, Maven, ứng dụng

| Bẫy | Cách tránh |
|---|---|
| Maven lỗi trong đường dẫn có dấu (Windows) | đường dẫn không dấu; hoặc `.mvn/jvm.config` với `-Dfile.encoding=UTF-8` |
| `mvn clean` lỗi khi chạy offline (`-o`) vì thiếu plugin | chạy online một lần cho đủ plugin; offline dùng `mvn -o package` |
| Jar demo trộn lớp do VS Code biên dịch (ECJ) với lớp của javac | build jar bằng Maven từ một bản sao sạch, không dựa vào `target/` VS Code đã chạm |
| Test trình duyệt lỗi lần chạy thứ hai | cần dữ liệu mới: lệnh chạy demo phải reset CSDL |
| Số liệu test trong bài cũ hơn code | chạy lại mọi test trước khi nộp và trước buổi thi; sửa số trong bài |

## 5. Git, GitHub, bí mật

- Lịch sử git có email cá nhân trong mọi commit: trước khi đẩy lên GitHub, đặt `git config user.email` thành địa chỉ
  noreply của GitHub (`<id>+<tên>@users.noreply.github.com`).
- Không đẩy `De_bai/`, `private/`, bài của bạn khác, file `.env`, khoá API. Thêm vào `.gitignore` ngay từ đầu.
- Muốn đăng trang trình bày: chỉ đăng thứ của mình; thứ riêng mã hoá bằng mật khẩu (xem cách trang này mã hoá gói
  riêng: `tools/giai_ma.py`, `goi-rieng/`).

## 6. Ngày thi

- Máy tự khởi động lại để cập nhật ngay trước giờ thi: hoãn cập nhật từ hôm trước.
- Hai cửa sổ VP cùng lúc: "Workspace in use" (mục 1).
- DB Browser giữ khoá file CSDL làm app lỗi ghi: đóng DB Browser trước khi chạy luồng ghi.
- Đi thi với bản bài khác bản đã nộp: mở đúng file trong `Bai_nop/`.
- Trả lời "code VP sinh chạy được" mà không có bằng chứng: thầy bảo chạy thử là lộ. Chạy `compile_generated.py` từ
  hôm trước, biết con số.
