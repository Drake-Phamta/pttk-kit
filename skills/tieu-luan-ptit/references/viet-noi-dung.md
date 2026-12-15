# Viết nội dung tiểu luận

Rút từ bản FIA1376 và từ bốn bản soát độc lập ngày 29/10/2026. Điểm 7,5/10 trong file này là điểm mà vai “người chấm khó tính” tự đặt thang và ước cho bản trước khi sửa; giảng viên không chấm con số đó. Ví dụ trong ngoặc là lỗi có thật đã sửa.

1. Bố cục và số trang
2. Mở đầu
3. Các chương và Kết luận
4. Gắn với học phần
5. Văn phong
6. Số liệu và ví dụ
7. Bảng kiểm “người chấm khó tính”
8. Bài nhóm và giới hạn

## 1. Bố cục và số trang

Khung cho bài 15–20 trang:

| Phần | Số trang | Ghi chú |
|---|---|---|
| Bìa, mục lục, các danh mục | khoảng 3 | Hỏi đề bài xem có tính vào giới hạn không. Bản FIA1376 tính cả: 20 trang là tổng số trang của file. |
| Mở đầu | 1 | 5 mục |
| Chương 1: Cơ sở lý thuyết | 2–3 | |
| Chương 2: Thực trạng | 4 | Phần nặng bằng chứng nhất |
| Chương 3: Giải pháp | 4 | |
| Chương 4: Đánh giá (nếu có) | 2–3 | |
| Kết luận | 0,5–1 | |
| Tài liệu tham khảo | 1–2 | |

- **Ước số trang bằng `dem_chu.py`, đừng ước bằng số chữ.** Một trang chữ thuần chứa khoảng 570 chữ, nhưng tiêu đề, đoạn ngắn, bảng và hình chiếm thêm chỗ. Ví dụ Mở đầu có 5 tiêu đề mục chỉ chứa khoảng 350–470 chữ một trang, tùy số đoạn.
  - `dem_chu.py` dàn chữ theo phông thật như Word rồi ước số trang từng phần. Thử trên bản FIA1376 và một bài thử, sai lệch khoảng một dòng.
  - Công cụ báo phần nào vượt `PAGE_BUDGET` và phần nào sát mép trang.
- **Phần nào cũng bắt đầu trang mới.** Vì vậy cân số trang theo từng phần, không theo cả bài. Phần nào còn dưới một dòng trống thì phần đó đã khít trang.
- **Cắt bớt khi phải giữ số trang.** Ưu tiên cắt:
  - câu rào đón lặp lại;
  - tên tiếng Anh đã có trong danh mục chữ viết tắt;
  - câu nhắc lại ý đã nói;
  - chi tiết phụ của ví dụ.

## 2. Mở đầu
1. **Lý do chọn đề tài.**
   - Đi theo thứ tự: bối cảnh, rồi vấn đề cụ thể có số liệu, rồi vì sao hướng này đáng nghiên cứu. Câu cuối nêu lý do chọn.
   - Mỗi con số ghi kèm nơi khảo sát, cỡ mẫu, năm và nguồn. (Lỗi đã sửa: con số 93,9% thiếu năm.)
   - Không dùng liên từ sai chỗ (“Dù vậy” đặt sai).
   - Không dùng tính từ không có căn cứ (“quen thuộc”, “phổ biến nhất”).
2. **Mục tiêu nghiên cứu.** Một câu mục tiêu chung, rồi 3–4 mục tiêu cụ thể ứng với các chương. Câu cụ thể không lặp ý câu chung, và không lặp một từ hai lần trong cùng câu.
3. **Đối tượng và phạm vi.**
   - Câu về đối tượng tách khỏi câu về phạm vi.
   - Phạm vi gồm: nội dung (làm gì, không đi sâu vào gì), không gian, thời gian (số liệu năm nào, thông tin tính đến tháng nào).
   - Câu nào cũng đủ động từ. (Lỗi đã sửa: “Số liệu lấy từ…” được viết lại thành “Số liệu được lấy từ…”.)
4. **Phương pháp nghiên cứu.**
   - Gọi đúng tên các phương pháp thực sự dùng: tổng hợp tài liệu thứ cấp, so sánh, mô hình hóa, khảo sát…
   - Nêu tiêu chí chọn nguồn, ví dụ khảo sát đã công bố, có ghi cỡ mẫu và phạm vi.
   - Không tự khảo sát thì nói rõ.
5. **Kết cấu.** Một câu nêu các chương.

## 3. Các chương và Kết luận
- **Cơ sở lý thuyết.**
  - Định nghĩa phải có nguồn: hoặc trích nguyên văn trong ngoặc kép kèm trang, hoặc viết lại bằng lời mình.
  - Lý thuyết và mô hình mà chương sau dùng thì đặt ở đây. (Lỗi đã sửa: mô hình chấp nhận công nghệ chỉ xuất hiện tới Chương 4 mới nói.)
  - Không dựa quá nhiều vào một nguồn, nhất là nguồn không công bố dữ liệu. (Một bài báo bị dẫn 10 lần trong 43 chỗ trích.)
- **Thực trạng.**
  - Nhận định nào cũng có số liệu hoặc dẫn chứng, kèm trường, cỡ mẫu, thời điểm.
  - Tách số liệu đo được khỏi “nhận định” của tác giả.
  - Nói thẳng giới hạn: mẫu nhỏ, một trường, số liệu cũ.
  - Không dùng lời quảng cáo của doanh nghiệp làm bằng chứng về nhu cầu.
  - Bảng so sánh công cụ theo “mô tả chính thức”: đọc đủ trang hướng dẫn của hãng trước khi ghi “không nêu”, và ghi chú rằng “không nêu” không có nghĩa là không có. (Lỗi đã sửa: ghi một ứng dụng “không nêu cảnh báo”, trong khi trang hướng dẫn của chính hãng có.)
- **Giải pháp.**
  - Mỗi chức năng đáp một nhu cầu đã nêu ở chương thực trạng.
  - Điểm mới phải được kiểm chứng, không suy ra từ việc đối thủ “không nêu”.
  - Ví dụ số tính đúng và khớp nhau.
  - Hình mô hình khớp với lời giải thích.
  - Tên mục không hứa nhiều hơn nội dung.
- **Đánh giá.**
  - Lợi ích kỳ vọng.
  - Tính khả thi về kỹ thuật, kinh tế, người dùng và pháp lý.
  - Hạn chế và rủi ro, có căn cứ cho mức độ, kèm biện pháp; không bỏ sót rủi ro lớn.
  - Chỉ tiêu đo phải đo đúng điểm được nói là mới, và có ngưỡng đạt.
  - Câu kết về chi phí không nói mạnh hơn phép tính. (Lỗi đã sửa: “chỉ khoảng 5,4 USD” trong khi phép tính mới tính một phần chi phí.)
- **Kết luận.**
  - Tóm tắt theo từng mục tiêu, nêu hạn chế và hướng phát triển.
  - Không đưa thông tin mới, không tự khen (“đột phá”, “toàn diện”).

## 4. Gắn với học phần
- **Dùng kiến thức của chính học phần** để thiết kế và đánh giá, không chỉ nhắc tên. Ví dụ ở FIA1376 (tài chính kế toán):
  - nguyên tắc chứng từ, ghi sổ, đối chiếu, kiểm kê;
  - kiểm soát nội bộ;
  - Luật Kế toán.

  Người chấm khó tính đã trừ điểm nặng nhất ở chỗ này và chắc chắn sẽ hỏi: “Môn này là tài chính kế toán. Kế toán nằm ở đâu trong bài?”
- **Phần pháp lý.**
  - Nói rõ văn bản đòi hỏi gì ở giải pháp, đúng điều và khoản, không chỉ nêu tên.
  - Chỉ dẫn văn bản còn hiệu lực. Kiểm trên vbpl.moj.gov.vn hoặc vanban.chinhphu.vn. Ví dụ: Nghị định 13/2023/NĐ-CP về bảo vệ dữ liệu cá nhân đã được thay bằng Luật 91/2025/QH15 và Nghị định 356/2025/NĐ-CP từ 01/01/2026.
- **Câu trả lời phải nằm trong bài.** Giảng viên chấm bài viết, không chấm phần giải thích miệng. Câu hỏi nào chắc chắn sẽ bị hỏi thì phần cốt lõi của câu trả lời phải có trong bài.

## 5. Văn phong
- **Giọng.**
  - Học thuật, trung tính.
  - Bài nhóm gọi “nhóm” và “tiểu luận”, bài cá nhân gọi “tiểu luận”. Không dùng “chúng tôi”, “em”, “mình”.
- **Câu.**
  - Câu đủ chủ ngữ và vị ngữ; mỗi câu một ý chính; câu dài thì tách ra.
  - Lời văn không nối nhiều vế bằng dấu chấm phẩy. Dấu chấm phẩy chỉ dùng trong ô bảng hoặc trong liệt kê.
- **Tránh lặp kiểu câu.** Kiểu “A, còn B” xuất hiện 15 lần trong 6.900 chữ đã bị chê “đọc đều đều như máy viết”. Tránh cả “, và” kiểu tiếng Anh.
- **Không giọng quảng cáo, không khẩu ngữ.** Ví dụ: “nhắc nhẹ” → “gửi một lời nhắc”; “Chatbot chung” → “Chatbot đa năng”.
- **Không so sánh nhất khi không có căn cứ.** Tránh “nhiều nhất”, “đầu tiên”, “duy nhất”, và không viết câu khẩu hiệu. Câu giống khẩu hiệu của một sản phẩm thật cũng phải bỏ.
- **Dùng động từ cụ thể, đo được.** Ví dụ: “Trong năm 2026, Money Lover bổ sung ba tính năng tự động” thay cho “liên tục bổ sung”.
- **Thuật ngữ thống nhất.** Một khái niệm một tên. Lập bảng thuật ngữ khi bắt đầu viết, soát lại bằng tìm kiếm. (Lỗi đã sửa: lẫn “tháng” và “kỳ” trong cùng một thiết kế ngân sách theo kỳ.)
- **Rào đón vừa đủ.** Nói giới hạn ở chỗ cần, không lặp lại ở mọi chương.
- **Chữ viết tắt.** Lần đầu viết đầy đủ kèm viết tắt trong ngoặc; sau đó chỉ dùng chữ viết tắt. Cụm chỉ dùng một lần thì không cần viết tắt.
- **Không chép gần nguyên văn.** Không chép khoảng 10 chữ liên tiếp trở lên của nguồn mà không để trong ngoặc kép; phần mềm kiểm tra trùng lặp sẽ đánh dấu. (Lỗi đã sửa: hai câu trùng 20–21 chữ liên tiếp với một bài báo.)

## 6. Số liệu và ví dụ
- **Con số lấy từ nguồn.** Chỉ dùng con số in trong nguồn. Số tự tính thì ghi “nhóm tính từ [n]” và giữ phép tính để trả lời khi bị hỏi. Không cộng các tỷ lệ của nguồn ra một số mới rồi gán cho nguồn.
- **Bốn thông tin đi kèm.** Mỗi con số đi với: ai khảo sát, ở đâu, cỡ mẫu, năm.
- **Số liệu giả định.** Nói rõ là giả định. Khảo sát “giả định” không được dùng làm bằng chứng.
- **Ví dụ minh họa.**
  - Tính lại mọi phép tính.
  - Các con số trong một ví dụ phải khớp nhau và khớp mô hình.
  - Không dùng ví dụ do chính mình đặt ra làm bằng chứng.
- **Phân bố.** Cộng thử, phải ra khoảng 100%.

## 7. Bảng kiểm “người chấm khó tính”
Hai mươi mốt lỗi thật mà vai này tìm ra trên bản FIA1376, viết lại thành câu hỏi dùng cho mọi bài:
1. Bài có dùng kiến thức của học phần để thiết kế và đánh giá không?
2. Điểm “mới” có được kiểm chứng, hay chỉ dựa vào chỗ người khác “không nêu”? Bảng so sánh có bỏ sót tính năng gần với điểm mới không? Có ô nào bị chính tài liệu của hãng bác không?
3. Có mâu thuẫn nội tại không? Ví dụ chương này chê một việc mà chương sau lại làm, hoặc kế hoạch thử nghiệm trái với lời khuyên pháp lý.
4. Phần “nhu cầu” có bằng chứng, hay chủ yếu là suy luận? Số liệu chính có quá cũ không? Có dẫn lời quảng cáo không?
5. Phần pháp lý có nói văn bản đòi hỏi gì, đúng điều khoản, còn hiệu lực không?
6. Câu kết có nói mạnh hơn phép tính hay bằng chứng không? Có nguồn tài trợ nào nêu ra mà không có căn cứ không?
7. Có thiếu một nguyên tắc cơ bản của ngành không? (Kế toán: đối chiếu số dư thực tế.)
8. Ví dụ số có tự mâu thuẫn, bị dùng làm bằng chứng vòng, hay lẫn cách phân loại không?
9. Giải pháp có kém cái đã có ở đúng nhu cầu quan trọng nhất không?
10. Chỉ tiêu đánh giá có đo đúng điểm được nói là mới, có ngưỡng đạt không?
11. Lý thuyết có dựa quá nhiều vào một nguồn yếu, có câu chép gần nguyên văn, có mô hình đặt sai chỗ không?
12. Lời giải thích có khớp với hình không?
13. Tên mục có hứa nhiều hơn nội dung không?
14. Kết luận có tự khen, nói quá không?
15. Thuật ngữ có bị lẫn không?
16. Mở đầu có số liệu thiếu năm, liên từ sai, tính từ không căn cứ không?
17. Phần phương pháp đã gọi tên phương pháp và nêu tiêu chí chọn nguồn chưa?
18. Có chỗ nào diễn đạt quá ý của nguồn, hay thiếu thông tin về thành phần mẫu không?
19. Mức độ rủi ro có căn cứ không? Có thiếu rủi ro lớn không, ví dụ phụ thuộc nhà cung cấp?
20. Có giọng quảng cáo, khẩu ngữ, kiểu câu lặp không?
21. Có câu nào nói hơn nguồn, hoặc không có nguồn không?

Thêm hai việc nữa:
- **Lập danh sách câu giảng viên chắc chắn sẽ hỏi**, rồi kiểm xem bài đã trả lời trong phần viết chưa.
- **Ghi lại điểm mạnh** để khi sửa không làm mất. Bản FIA1376 có các điểm mạnh sau:
  - con số nào cũng có trường, cỡ mẫu, năm;
  - dùng cả bằng chứng ngược chiều;
  - định nghĩa trích luật ghi đúng điều và khoản;
  - bảng và hình đều có tên, có nguồn, được nhắc trong bài;
  - có câu chuyển tiếp giữa các chương.

## 8. Bài nhóm và giới hạn
- **Giữ đúng phân công.** Phần của ai do người đó viết. Người tổng hợp ghép bài, sửa định dạng và trích dẫn, viết các phần được giao cho mình; không tự viết thay phần của người khác khi trưởng nhóm chưa quyết.
- **Không làm quá.** Không thêm phần ngoài đề cương đã chốt, không vượt số trang, không trang trí (màu, khung, biểu tượng). Bài vượt mức tiểu luận cũng bị đánh giá là làm quá.
