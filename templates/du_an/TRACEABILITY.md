# Truy vết: yêu cầu → use case → lớp → bảng → method → code → test

Thầy chỉ vào một thứ ở cuối chuỗi (một bảng, một dòng code, một test) và hỏi nó đến từ đâu; hoặc chỉ vào một yêu cầu
và hỏi nó được cài đặt ở đâu (Q8, Q50). File này trả lời cả hai chiều. Mỗi ô ghi tên thật (đúng như trong VP và code)
và, nếu được, đường dẫn bấm được. Bảng rút gọn của file này đưa vào bài (chương 1 hoặc 6).

## 1. Yêu cầu chức năng

| FR | Use case | Activity | Lớp phân tích | Bảng (VP sinh) | Lớp thiết kế: method | Sequence | Code (file: method) | Test |
|---|---|---|---|---|---|---|---|---|
| FR01 | UC.. | A.. | | | | | | |

## 2. Luật nghiệp vụ

| BR | Phát biểu | Kiểm ở CSDL (CHECK, UNIQUE, FOREIGN KEY) | Kiểm ở Model hoặc Service | Test |
|---|---|---|---|---|
| BR01 | | | | |

## 3. Yêu cầu phi chức năng

| NFR | Phát biểu đo được (con số) | Cách đạt được trong thiết kế | Cách đo | Kết quả đo |
|---|---|---|---|---|
| NFR01 | | | | |

## 4. Phần AI (chương 3)

| Yêu cầu AI | Use case AI | Thành phần, package | Code | Đánh giá (dữ liệu, chỉ số, kết quả) |
|---|---|---|---|---|
| AI01 | | | | |

## 5. Kiểm tra file này

Mỗi lần đổi tên lớp, bảng, method: tìm tên cũ trong toàn dự án (`git grep <tên cũ>`) và sửa cả ở đây. Một liên kết
hỏng hay một tên lệch giữa bảng này, VP và code là lỗi thầy dễ thấy nhất.
