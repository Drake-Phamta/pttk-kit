# 11. Dùng tài liệu tham khảo mà không chép

Bộ kit đưa cho bạn ba bài hoàn chỉnh (bài V6 và hai bản bài mẫu) và một dự án chạy được. Chúng giúp bạn biết **phải
làm gì và tới mức nào**. Chúng không được thành **chữ, hình hay code của bạn**, vì ba lý do:

1. Thầy đã đọc cả hai bài và dự án tham khảo cùng đề tài thương mại điện tử: một câu, một bố cục sơ đồ quen là đủ để
   thầy hỏi "em tự làm không".
2. Bị nghi chép thì cả người cho lẫn người nhận cùng mất điểm.
3. Buổi vấn đáp hỏi WHY, HOW, WHAT IF trên chính bài của bạn: thứ chép về thì không trả lời được.

## 1. Đọc bài tham khảo để lấy gì

| Lấy | Không lấy |
|---|---|
| danh sách mục, thứ tự, độ dài từng mục | câu chữ, đoạn văn, cách mở bài |
| loại sơ đồ cần có, mức sạch cần đạt | bố cục sơ đồ, vị trí hộp, tên use case, tên luật nghiệp vụ |
| loại bằng chứng cần có (hình thao tác VP, bảng ánh xạ, kết quả biên dịch, test) | số liệu (số bảng, số test, kết quả đo) |
| cách lập luận một quyết định (lý do + phương án bỏ) | chính quyết định đó, nếu chuyên đề của bạn không cần |
| cách tổ chức code ba tầng, cách viết script kiểm | code (viết lại cho lớp, bảng của bạn) |
| câu hỏi thầy hay hỏi, cách trả lời có bằng chứng | câu trả lời (dự án của bạn khác) |

Những thứ **giống nhau là đương nhiên** vì thầy quy định: tên chương, tên các mục thầy ghi trên bảng ("Data Model →
DB"), tên chức năng VP (Synchronize to Entity Relationship Diagram...), kiến trúc Controller / Service / DAO / Model,
kế thừa ở lớp sản phẩm. Các câu mô tả thao tác VP vẫn phải viết bằng lời của bạn.

## 2. Làm cho bài của bạn khác thật sự

- **Chuyên đề riêng**: một ngành hàng hoặc mô hình kinh doanh khác (bài V6: bán lẻ sách, điện tử, thời trang có tìm
  kiếm AI; bài mẫu: sàn nhiều người bán). Chuyên đề khác kéo theo bên liên quan, luật nghiệp vụ, loại hàng, thuộc
  tính, luồng khác.
- **Luật nghiệp vụ của bạn**: tự liệt kê từ cách doanh nghiệp của chuyên đề vận hành; mỗi luật dẫn tới một ràng buộc
  trong CSDL hoặc một kiểm tra trong code.
- **Thành phần AI của bạn**: một bài toán khác (gợi ý, phát hiện gian lận, dự báo tồn kho, phân loại đánh giá, chatbot
  hỏi đáp chính sách...), đo trên dữ liệu của bạn.
- **Số liệu của bạn**: đếm trên hệ thống của bạn bằng script.

## 3. Kiểm trùng trước khi nộp

```
python tools/so_trung.py du_an/Bai_nop/<bài>.pdf downloads/tieu_luan_V6_tham_khao.pdf private/bai_mau/*.pdf
```

Script tách câu, so cụm 8 từ liên tiếp, in mọi câu của bạn có cụm trùng và tỉ lệ trùng. Mục tiêu: 0 câu trùng ngoài
tên riêng, tên chức năng VP và câu trích có nguồn. Câu nào trùng thì viết lại từ ý của bạn, không đổi vài từ cho khác.

## 4. Dùng dự án tham khảo với Claude

- Clone vào `reference/abc-online-shop` (chỉ đọc). Claude đọc để hiểu cách tổ chức, rồi viết mới cho dự án của bạn.
- Script kiểm (`db/compare_schema.py`, `tests/design_vs_code.py`, `tests/vpgen_vs_code.py`, `tools/seq_to_code.py`)
  có thể làm theo ý tưởng, viết lại cho tên lớp, tên bảng của bạn.
- Không sao chép thư mục `vp/`, `Nguon/ch*.py` hay ảnh `vp/png/` sang dự án của bạn.

## 5. Bài mẫu nằm ở đâu

Trong gói riêng: `private/bai_mau/` (ba bản: V4 thầy phát cho lớp, V5 thầy chỉ định làm theo sau buổi 12/11, bản
minorThesis V1 mới nhất), `private/bai_v6/` (bản Word của bài V6). Bản PDF của bài V6:
`downloads/tieu_luan_V6_tham_khao.pdf`.
