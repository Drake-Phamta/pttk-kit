# Trích dẫn và danh mục tài liệu tham khảo

Theo khung mẫu của bản FIA1376, đối chiếu thêm với hướng dẫn tiểu luận của Khoa Lý luận chính trị, Đại học Duy Tân, và quy cách luận văn của Trường Đại học Lâm nghiệp. Nếu giảng viên có mẫu riêng thì làm theo mẫu đó.

1. Trích trong bài
2. Cách ghi từng loại tài liệu
3. Thứ tự và đánh số
4. Những trường hợp khó
5. Kiểm chứng nguồn
6. Trong file nội dung

## 1. Trích trong bài
- **Cách ghi số.** Dùng số thứ tự trong danh mục, đặt trong ngoặc vuông: [3].
  - Trích nguyên văn, hoặc lấy số liệu ở một trang hay điều khoản cụ thể, thì ghi thêm vị trí: [14, tr. 88], [10, Điều 20].
  - Nhiều nguồn cho cùng một ý: mỗi nguồn một ngoặc, số tăng dần: [3], [5]. Trong file nội dung viết `[@a; @b]`, bộ dựng tự sắp.
- **Vị trí.** Đặt trích dẫn trước dấu chấm câu: “… năm 2023 [15].” Trích cho cả câu thì đặt cuối câu; cho một vế thì đặt ngay sau vế đó.
- **Ngắt dòng.** Số trích dẫn rơi xuống đầu dòng thì nối với chữ đứng trước bằng dấu cách không ngắt (`\u00a0`).
- **Bên trong ngoặc thì không cần làm gì.** Bộ dựng tự giữ “[14, tr. 88]” trên một dòng.
- **Khi nào phải trích.** Số liệu, khái niệm, nhận định lấy từ đâu thì phải có [n] của nguồn đó. Ý của chính nhóm thì không cần.
- **Trích nguyên văn và diễn giải.**
  - Trích nguyên văn: để trong ngoặc kép “…”, ghi kèm trang.
  - Diễn giải: viết lại bằng câu của mình, vẫn ghi [n].
  - Chép gần nguyên văn (khoảng 10 chữ liên tiếp trở lên) mà không có ngoặc kép là trích sai cách.
- **Trích thứ cấp.** Ý của A đọc được qua bài của B thì viết “định nghĩa của A (dẫn theo B)”. Danh mục chỉ ghi B, là tài liệu mình thật sự đọc. Hạn chế dùng cách này. (Lỗi đã sửa: câu ghi đảo thành “định nghĩa của B, dẫn theo A”.)
- **Nguồn của doanh nghiệp.** Chỉ dùng để nói doanh nghiệp tự mô tả sản phẩm, giá, thị trường của họ. Viết rõ “theo mô tả chính thức của …”.
- **Dòng nguồn dưới bảng và hình.** Bài nhóm viết “Nhóm tác giả”, bài cá nhân viết “Tác giả”.
  - Bảng tự tổng hợp: “Nguồn: Nhóm tác giả tổng hợp từ [3], [4]”, hoặc “Nguồn: Tác giả tổng hợp từ [1, tr. 12]”.
  - Bảng hay hình tự đề xuất: “Nguồn: Nhóm tác giả đề xuất”, hoặc “Nguồn: Tác giả đề xuất”.
  - Lấy nguyên của người khác: “Nguồn: [n]”.

## 2. Cách ghi từng loại tài liệu
Cách ghi do `scripts/tai_lieu.py` tạo ra; *chữ nghiêng* đánh dấu bằng dấu sao. Các ví dụ lấy từ danh mục thật của bản FIA1376.

| Loại (`kind`) | Cách ghi | Ví dụ |
|---|---|---|
| `article`: bài tạp chí | Tác giả (Năm), “Tên bài”, *Tên tạp chí*, Tập (Số), tr. x–y. | Davis, F. D. (1989), “Perceived Usefulness, Perceived Ease of Use, and User Acceptance of Information Technology”, *MIS Quarterly*, 13(3), tr. 319–340. |
| `book`: sách, báo cáo in | Tác giả (Năm), *Tên sách*, Nhà xuất bản, Nơi xuất bản. | OECD (2021), *Digital Delivery of Financial Education: Design and Practice*, OECD Publishing, Paris. |
| `online`: trang web | Tác giả hoặc tổ chức (Năm), Tên tài liệu, từ <đường dẫn>. | Google (2026), Gemini Developer API pricing, từ <https://ai.google.dev/gemini-api/docs/pricing>. |
| `online_article`: bài trên tạp chí điện tử | Tác giả (Năm), “Tên bài”, *Tên tạp chí*, từ <…>. | Phạm Trung Nghĩa (2026), “Nâng cao kỹ năng tài chính cá nhân cho sinh viên trong bối cảnh kinh tế số”, *Tạp chí Quản lý nhà nước*, từ <…>. |

- **Không ghi ngày truy cập.** Người dùng yêu cầu ngày 15/11/2026: danh mục không in thời gian truy cập. Ngày đọc nguồn vẫn ghi trong file bằng chứng ở `bang-chung\` (mục 5) để tự kiểm lại khi cần.
| `law`: văn bản pháp luật | Cơ quan ban hành (Năm), *Tên văn bản*, Nơi ban hành. | Quốc hội (2015), *Luật Kế toán số 88/2015/QH13*, Hà Nội. |

- **Tài liệu không thuộc năm loại trên.** Dùng `book`, vì cách ghi giống nhau.
  - Hướng dẫn, quy định nội bộ của khoa hay trường, báo cáo in của một tổ chức: tác giả và nhà xuất bản đều là đơn vị ban hành. Ví dụ: Khoa Viễn thông 1 (2025), *Hướng dẫn trình bày đồ án*, Học viện Công nghệ Bưu chính Viễn thông, Hà Nội.
  - Luận văn, luận án: nhà xuất bản ghi “Luận văn thạc sĩ, Trường …”.
  - Không dùng `law` cho tài liệu không phải văn bản pháp luật.
- **Tên tác giả.**
  - Tác giả Việt Nam ghi đủ họ tên đúng thứ tự, nhiều người thì ngăn bằng dấu phẩy.
  - Tác giả nước ngoài ghi họ trước, viết tắt tên: “Frisancho, V., Herrera, A. & Prina, S.”; dùng “&” trước người cuối.
- **Tên tài liệu nước ngoài.** Giữ nguyên văn, cả cách viết hoa của bản gốc. (Lỗi đã sửa: tên bài của Davis bị đổi sang chữ thường.)
- **Chữ do nhóm thêm vào.** Đều viết bằng tiếng Việt: “tr.”, “từ”, “bài số”, “không ghi năm”, kể cả trong tài liệu tiếng Anh. Chỉ đổi sang “pp.”, “n.d.” khi giảng viên đưa mẫu như vậy, và khi đổi thì đổi cả nhóm Tiếng Anh cùng lúc.
- **Số tạp chí.** Ghi đúng như tạp chí tự in, ví dụ “Số 290(2)” hay “23(13)”. Bài đánh số theo bài thay cho trang thì ghi `pages="bài số 885"`.
- **DOI.** Không bắt buộc. Nếu ghi thì ghi cho mọi bài có DOI.

## 3. Thứ tự và đánh số
- **Danh mục gồm gì.** Chỉ những tài liệu được trích; tài liệu nào trong danh mục cũng được trích. Bộ dựng tự lọc, nên trong `SOURCES` có thể để dư.
- **Hai nhóm.** Tiếng Việt trước, Tiếng Anh sau. Đánh số liên tục qua hai nhóm. Số trích dẫn theo thứ tự danh mục, không theo thứ tự xuất hiện trong bài.
- **Xếp thứ tự theo trường `sort`.**
  - Tác giả Việt Nam xếp theo tên (Mai, Nghĩa, Oanh…), tác giả nước ngoài xếp theo họ.
  - Không có tác giả thì xếp theo tên cơ quan; văn bản pháp luật xếp theo cơ quan ban hành.
- **Bảng chữ cái tiếng Việt.** Thứ tự là a ă â b c d đ e ê f g h i j k l m n o ô ơ p q r s t u ư v w x y z. Các chữ ă, â, đ, ê, ô, ơ, ư là chữ riêng, nên “Ngân hàng” đứng trước “Nghĩa” và “Quốc hội” đứng trước “Quỳnh”. Dấu thanh chỉ dùng để phân thứ tự khi hai tên trùng chữ.
- **Cùng tác giả.** Năm tăng dần. Cùng năm thì xếp theo tên tài liệu. Điều khiển bằng `sort`, ví dụ “MISA 1”, “MISA 2”, “Quốc hội 0”, “Quốc hội 1”.
- **Xem trước.** `python scripts/tai_lieu.py bai.py` in danh mục đúng như bản dựng sẽ đánh số.

## 4. Những trường hợp khó
- **Trang không ghi năm.**
  - Ghi `year="không ghi năm"`, tức là đúng điều người chấm tự kiểm được.
  - Không lấy năm ở dòng bản quyền chân trang (thường tự đổi theo năm hiện tại), ở thẻ meta, ở sitemap, hay năm truy cập.
  - Nếu cùng một ý có nguồn chính thức có ngày (thông cáo báo chí, trang App Store có ghi chú phiên bản) thì dùng nguồn đó.
- **Đường dẫn.**
  - Dùng địa chỉ chính thức của bài, không dùng dạng rút gọn như `?p=63771`.
  - Bỏ phần theo dõi kiểu `?utm_source=…`.
  - Không ghi ngày truy cập vào danh mục; ngày đọc chỉ ghi trong file bằng chứng.
- **Văn bản pháp luật.**
  - Ghi số hiệu đầy đủ và cơ quan ban hành; ghi thêm ngày ban hành nếu còn chỗ (“Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 ngày 26/06/2025”).
  - Kiểm hiệu lực và văn bản thay thế trước khi dẫn.
  - Đọc qua bản đăng lại thì trước khi ghi số khoản, điểm vào bài phải đối chiếu với văn bản gốc trên vbpl.moj.gov.vn hoặc vanban.chinhphu.vn.
- **Ứng dụng trên kho ứng dụng.** Dùng tên thật trên kho (“Sổ Thu Chi MISA: My Money trên App Store Việt Nam (mô tả và ghi chú phiên bản)”). Năm là năm của phiên bản đã đọc.
- **Tài liệu chưa xem trực tiếp.** Ví dụ sách chỉ biết qua bài giới thiệu: viết câu thận trọng (“được phổ biến qua cuốn sách…”). Nếu xem được bản gốc thì ghi thêm trang.

## 5. Kiểm chứng nguồn
- **Đối chiếu.** Mở từng nguồn. Đối chiếu từng con số và từng câu trích với đúng trang hoặc bảng trong nguồn. Chép lại câu gốc kèm vị trí.
- **Lưu bằng chứng** vào `bang-chung\`, tên file bắt đầu bằng ngày, ví dụ `2026-10-28_so-lieu-thuc-trang_nguon-da-kiem-tra.txt`. Lưu trang web (HTML hoặc ảnh chụp), PDF hoặc đoạn trích. Bản chỉ nằm trong thư mục tạm của phiên làm việc sẽ mất.
- **Trang chặn tải (lỗi 403).** Thử `curl.exe` với user agent của trình duyệt. Bản tóm tắt của công cụ đọc web có thể sai; muốn xác nhận một câu thì tìm đúng câu đó trong HTML gốc.
- **Nguồn do người khác đưa (thành viên, AI).**
  - Kiểm nguồn có thật và nội dung đúng.
  - Không tìm thấy thì ghi “chưa thấy” và hỏi thêm thông tin, không kết luận là “không có”.
  - Trước khi nói một ý không có căn cứ, kiểm hết mọi nguồn người đó nêu.
- **Số liệu khảo sát.** Chỉ dùng khảo sát thật đã công bố, của tạp chí, cơ quan hay trường. Khảo sát tự đặt ra hoặc giả định không được dùng làm bằng chứng.
- **Con số trong bài.** Phải đúng con số in trong nguồn. Ví dụ một tỷ lệ cộng từ hai tỷ lệ trong nguồn là số của nhóm, không phải số của nguồn.

## 6. Trong file nội dung
```python
SOURCES = {
    "davis1989": dict(lang="en", sort="Davis", kind="article", author="Davis, F. D.", year="1989",
                      title="Perceived Usefulness, …", journal="MIS Quarterly", volume="13(3)", pages="319–340"),
    "qh2015_88": dict(lang="vi", sort="Quốc hội", kind="law", author="Quốc hội", year="2015",
                      title="Luật Kế toán số 88/2015/QH13", place="Hà Nội"),
}
```
- **Trường bắt buộc.** Mọi loại cần `lang`, `sort`, `kind`, `author`, `year`, `title`. Thêm theo loại:
  - `article`: `journal`, `volume`, `pages`;
  - `book`: `publisher`, `place`;
  - `online`: `url`;
  - `online_article`: `journal`, `url`;
  - `law`: `place`.
- **Khi thiếu hoặc sai.** Bộ dựng dừng nếu thiếu trường, sai loại hoặc sai ngôn ngữ. Trường `accessed` của file nội dung cũ được bỏ qua, không in ra.
- **Khóa.** Đặt theo tác giả và năm (`davis1989`), hoặc theo cơ quan, năm và số hiệu (`qh2025_91`), cho dễ nhớ khi viết.
- **Danh mục dài.** Có thể để riêng trong một file như `tai_lieu_bai.py`, rồi trong file nội dung viết `from tai_lieu_bai import SOURCES`.
