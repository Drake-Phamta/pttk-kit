# Soát lỗi và bàn giao

1. Vòng lặp mỗi lần sửa
2. Bộ soát tự động: chạy gì, đọc kết quả thế nào, sửa ra sao
3. Xem từng trang
4. Soát độc lập: bốn vai và lời giao việc
5. Danh sách kiểm khi bàn giao
6. Lỗi hay gặp

Các lệnh dưới đây chạy trong PowerShell. Thư mục `scripts\` là `~/.claude/skills/tieu-luan-ptit/scripts/` sau khi cài bằng `tools/cai_dat.py` của bộ kit. Trước khi chạy, đặt `[Console]::OutputEncoding = [Text.Encoding]::UTF8` để chữ tiếng Việt hiện đúng.

Soát một file người khác gửi (tải về) thì chạy `python -I <script> …`. Các script soát vẫn tìm được thư viện của máy (PyMuPDF, python-docx nằm trong thư mục gói của người dùng) và các module của skill.

## 1. Vòng lặp mỗi lần sửa
1. Sửa file nội dung (`bai.py`). Không sửa trong Word.
2. Dựng lại vào thư mục làm việc, đặt tên bản mới; giữ bản trước để so.
3. Chạy đủ bộ soát ở mục 2.
4. Chạy `so_sanh_pdf.py <bản trước>.pdf <bản mới>.pdf`. Chỉ những đoạn định sửa mới được đổi số dòng; trang nào đổi độ đầy thì xem lại.
5. Xem tận mắt các trang bị đổi.

Lý do: thêm một chữ có thể đẩy một phần sang trang mới (bài thêm một trang), tách bảng khỏi dòng nguồn, hoặc để một chữ đứng riêng một dòng.

## 2. Bộ soát tự động

### `soat_docx.py <file.docx> [--final] [--dau-moi]`
Soát file Word. Đạt khi báo 0 lỗi; bản nộp phải chạy với `--final`. Các lỗi nó bắt:
- **Trang:** khổ giấy và lề sai.
- **Style:** dùng style lạ.
- **Đoạn trống** dùng để căn chỉnh.
- **Định dạng tay** trên chữ: phông, cỡ, màu, highlight, giãn chữ.
- **Tiêu đề** có dấu chấm hoặc hai chấm ở cuối.
- **Khoảng trắng:** ở đầu hoặc cuối đoạn; hai dấu cách liền nhau; dấu cách trước dấu câu; thiếu dấu cách sau dấu phẩy.
- **Dấu:** ngoặc thẳng; ba dấu chấm thay cho “…”; gạch nối giữa hai số.
  - Đường dẫn trong `<…>` được bỏ qua.
  - Gạch nối giữa hai số nằm trong câu trích nguyên văn “…” chỉ là cảnh báo: giữ như nguồn, hoặc đổi thành “–”.
- **Mã chữ và dấu thanh:** chữ không ở dạng NFC; dấu thanh kiểu mới.
- **Bảng và hình:** bảng thiếu chú thích ngay phía trên; hình thiếu chú thích ngay phía dưới.
- **Trường:** thiếu trường mục lục; chân trang thiếu số trang; còn trường chưa cập nhật.
- **Thuộc tính file:** người sửa cuối khác tác giả; còn dấu vết “python-docx”.
- **Chỉ khi có `--final`:** còn dòng hướng dẫn; còn chỗ trống, tức là dấu “…” đứng riêng (sau dấu cách, hoặc cả một ô). Dấu “…” dính vào chữ (“i, ii…”) không bị báo.

### `soat_pdf.py <file.pdf> [--max-pages N] [--bai <bai.py>] [--chi-tiet]`
Soát trên PDF do Word xuất, tức là bố cục thật. Đạt khi 0 lỗi, và mỗi cảnh báo đã sửa hoặc có lý do để giữ.
- `--bai`: đưa danh sách `COMPOUNDS` của file nội dung vào phép kiểm tên chương.
- `--chi-tiet`: in từng dòng mục lục đã đối chiếu.

Báo LỖI khi:
- giấy không phải A4;
- chữ, bảng hay hình vượt lề;
- thiếu đầu trang, hoặc số trang không nằm giữa, không liên tục, hay Mở đầu không bắt đầu từ trang 1;
- có số trang trong mục lục hoặc danh mục không khớp trang thật, kể cả các dòng số La Mã;
- còn lỗi trường của Word (“Error!”);
- chữ nhìn thấy không phải Times New Roman, hoặc phông chưa được nhúng;
- ảnh dưới 200 dpi khi in;
- chữ cách mép giấy dưới 5 mm;
- vượt `--max-pages`.

Các CẢNH BÁO và cách sửa:

| Cảnh báo | Sửa |
|---|---|
| Dòng giãn chữ (quá 1,6 lần khoảng trắng thường; công cụ luôn in ba dòng giãn nhất) | Viết lại câu, đổi một từ dài, hoặc bỏ dấu cách không ngắt gần đó. Bản FIA1376: trung vị 0,98×, lớn nhất 1,48×. |
| Dòng cuối đoạn chỉ có một hai chữ ngắn | Thêm hoặc bớt vài chữ trong đoạn. |
| Số tách khỏi đơn vị; “tháng / 10/2026”; trích dẫn rơi xuống đầu dòng | Dấu cách không ngắt (`\u00a0`), rồi xem dòng trên có giãn quá 1,6 lần không. Số hiệu văn bản dài (“số / 91/2025/QH15”) giữ nguyên nếu gắn lại làm dòng trên giãn quá mức đó. |
| Trích dẫn ngắt giữa ngoặc (“[1,” / “tr. 12]”); khoảng số ngắt sau dấu gạch (“11–” / “12”) | Bộ dựng đã tự giữ liền cả hai. Còn thấy thì file không dựng bằng `dung_tieu_luan.py`: dựng lại, hoặc viết lại câu. |
| Tên ngắt giữa từ ghép, hoặc dòng cuối của tên chỉ có một chữ | `\u00a0` giữa hai âm tiết, hoặc viết lại tên. Áp dụng cho cả tên trên bìa. Từ ghép riêng của đề tài thêm vào `COMPOUNDS` và chạy với `--bai`. |
| Tiêu đề nằm ở cuối trang | Xem trang đó. Thường do một bảng dài làm mất chỗ. |
| Phần còn dưới một dòng trống | Phần đó đã khít trang: sửa gì trong phần này cũng phải bớt lượng chữ tương ứng. |
| Ảnh từ 200 đến dưới 300 dpi | Thay ảnh nét hơn, hoặc vẽ lại hình ở độ phân giải gấp đôi. |
| Chữ màu xám | Dòng hướng dẫn chưa xóa. |
| Bìa lệch tâm khung, khung không đều | Xem bìa. Thường do sửa lề bìa hoặc tự đặt `cover_info_widths`. |

Ngoài ra, `soat_pdf.py` in:
- danh sách phông và cỡ chữ (để thấy chỗ lạ);
- dpi của từng ảnh;
- khoảng cách từ bìa tới khung;
- **chỗ trống cuối mỗi phần**: con số quan trọng nhất khi phải giữ số trang.

Giới hạn: công cụ chỉ biết những từ ghép có trong danh sách, và chỉ kiểm số tách khỏi đơn vị trong đoạn văn, không kiểm trong ô bảng. Những chỗ ngoài khả năng đó vẫn phải nhìn bằng mắt (mục 3).

### `kiem_chinh_ta.py <file.docx> <file.pdf>`
Đọc lỗi chính tả và ngữ pháp mà Word đánh dấu, ngôn ngữ của từng đoạn, và thuộc tính PDF.
- **Đạt khi:** 0 lỗi, hoặc từng từ bị báo là tên riêng hay thuật ngữ đã kiểm.
- **Kiểm thêm:** mọi đoạn phải là tiếng Việt (1066); bộ kiểm tra tiếng Việt phải đã cài.
- **Thuộc tính PDF** phải đúng tên đề tài, tác giả, môn học, từ khóa.

### `ngat_dong_bang.py <bai.py> [--toi-uu n]`
- Mô phỏng Word ngắt dòng trong từng ô bảng (Times New Roman 12). Báo chỗ ngắt giữa từ ghép và chữ ngắn đứng riêng ở dòng cuối ô.
- `--toi-uu n` tìm độ rộng cột cho bảng thứ n để ít dòng nhất mà không ngắt xấu.
- Từ ghép riêng của đề tài thì thêm vào danh sách `COMPOUNDS` trong file nội dung. Công cụ chỉ bắt được những từ có trong danh sách, nên vẫn phải nhìn các ô bảng trên PDF.
- Kết quả là mô phỏng nên lệch được một chữ; xác nhận lại trên PDF.

### `dem_chu.py <bai.py>`
- Ước số trang từng phần trước khi dựng: dàn chữ theo phông thật như Word, cộng tiêu đề, bảng (từng ô) và hình (theo chiều cao in).
- Thử trên bản FIA1376 và một bài thử, sai lệch khoảng một dòng.
- Báo phần nào vượt `PAGE_BUDGET`, phần nào khít, và phần nào “sát mép” (khi đó chỉ bản dựng thật mới trả lời được).

### `so_sanh_pdf.py <cũ.pdf> <mới.pdf>`
- Ghép đoạn cũ với đoạn mới theo những chữ đầu đoạn, nên thêm hay bớt một đoạn không làm lệch phép so. Đoạn sửa cả phần đầu hiện thành “bỏ” và “thêm”.
- Liệt kê đoạn nào đổi số dòng hoặc đổi trang, và độ đầy của từng trang trước và sau khi sửa.
- Bản dựng lại mà không đổi nội dung thì phải giống hệt bản cũ.

### `xem_trang.py <file.pdf> <thư mục> [--dpi N] [trang …]`
- Xuất ảnh từng trang (100 dpi) và `tong-quan.png` gồm mọi trang.
- Muốn nhìn kỹ một chi tiết thì xuất lại trang đó ở 200–300 dpi.

## 3. Xem từng trang
Mở `tong-quan.png` để thấy bố cục chung, sau đó mở từng trang. Những gì phải nhìn:
- **Bìa:**
  - chữ nằm giữa khung;
  - tên đề tài ngắt dòng hợp lý;
  - tên giảng viên và học vị, mã lớp, tên và mã sinh viên đúng chính tả;
  - tháng và năm đúng;
  - logo nét.
- **Mục lục và danh mục:**
  - số trang sát lề phải;
  - tên dài gãy dòng thì dòng sau thụt vào;
  - không có mục thừa hay thiếu;
  - khoảng cách giữa các tiêu đề danh mục đều nhau.
- **Trang nội dung:**
  - đầu trang đúng phần;
  - số trang ở giữa;
  - không có dòng giãn, không có chữ đứng riêng;
  - tiêu đề không trơ ở cuối trang;
  - không có khoảng trắng lớn bất thường.
- **Bảng:**
  - hàng tiêu đề in đậm, nền xám;
  - chữ không chạm vạch;
  - dòng nguồn cách đáy bảng;
  - bảng không bị tách sang hai trang;
  - cột căn giữa đúng chỗ.
- **Hình:**
  - nét;
  - chữ trong hình đọc được khi in;
  - chú thích ở dưới, nguồn ngay dưới chú thích.
- **Tài liệu tham khảo:**
  - số thứ tự thẳng cột;
  - đường dẫn ngắt ở chỗ hợp lý;
  - chữ nghiêng đúng chỗ.

## 4. Soát độc lập: bốn vai và lời giao việc
**Khi nào.** Sau khi đã tự đọc lại trọn bài và bộ soát tự động đạt.

**Cách giao.** Mỗi vai là một subagent riêng, ngữ cảnh mới, chạy song song được. Người dùng chỉ cho dùng subagent khi thật sự nâng chất lượng. Lời giao việc gồm:
- đường dẫn các file: .docx, .pdf, file nội dung, file danh mục, thư mục `bang-chung\`;
- vai và phạm vi soát;
- “Chỉ đọc, không sửa file nào của dự án; ghi báo cáo vào <đường dẫn .md>”;
- yêu cầu với mỗi góp ý:
  - trích nguyên văn chỗ cần sửa;
  - ghi trang PDF và số trang in;
  - nói vấn đề và lý do;
  - đưa câu sửa cụ thể;
  - ước tác động tới số dòng và số trang;
  - xếp mức: LỖI (in ra thấy sai, hoặc trái quy định) / NÊN SỬA / LƯU Ý;
- danh sách những phần đã soát và không có lỗi, để khỏi soát lại.

**Bốn vai:**
1. **Người chấm khó tính.**
   - Chấm theo tên đề tài và yêu cầu của học phần; tự đặt thang điểm theo tiêu chí và cho điểm dự kiến.
   - Liệt kê lỗi thật từ nặng tới nhẹ, câu giảng viên chắc chắn sẽ hỏi, điểm mạnh cần giữ, và các nâng cấp tùy chọn.
   - Cuối báo cáo có bảng cân đối số dòng để sửa hết mà vẫn giữ đúng số trang.
   - Dùng bảng kiểm ở mục 7 của `viet-noi-dung.md`.
2. **Soát từng chữ.**
   - Chính tả và dấu thanh thống nhất; tên riêng.
   - Dấu câu; câu cụt hoặc thừa ý; lặp từ; liên từ sai.
   - Cách viết số và khoảng số; chữ viết tắt; chỗ cần dấu cách không ngắt.
   - Thuật ngữ thống nhất trong cả bài.
3. **Trình bày bản in.**
   - Đo trên PDF: lề, cỡ chữ, khoảng cách tiêu đề, bảng, hình, bìa, mục lục, đầu trang và chân trang.
   - Đối chiếu với style trong `docx_kit.py`.
   - Mỗi cách sửa phải tính sao cho không đổi số trang; chỉ ra chỗ nào đang khít.
4. **Tài liệu tham khảo.**
   - Mở lại từng nguồn, đối chiếu từng chỗ trích, kiểm hiệu lực văn bản pháp luật.
   - Soát cách ghi, thứ tự, năm, đường dẫn trong danh mục.
   - Lưu các trang tải về.

**Sau khi nhận báo cáo:**
- Tự kiểm lại từng góp ý với nguồn, vì người soát cũng có thể sai. Trước khi kết luận một câu không có căn cứ, phải kiểm mọi nguồn được nêu. Đã có lần một câu đúng suýt bị bỏ chỉ vì một trang nguồn không có câu đó, trong khi một trang khác được trích có.
- Áp dụng những góp ý đúng.
- Ghi các góp ý không áp dụng kèm lý do vào `bang-chung\<ngày>_kiem-tra-nguon_soat-doc-lap.txt`.
- Dựng lại và chạy lại bộ soát.

## 5. Danh sách kiểm khi bàn giao
- [ ] `soat_docx.py --final`: 0 lỗi. `soat_pdf.py`: 0 lỗi, mỗi cảnh báo còn lại có lý do. Word: 0 lỗi chính tả.
- [ ] Đã xem tận mắt mọi trang.
- [ ] Đã áp dụng soát độc lập; góp ý không áp dụng đã ghi lý do.
- [ ] Không còn dòng hướng dẫn, chỗ trống “…”, chữ xám.
- [ ] Số trang nằm trong giới hạn.
- [ ] Tên file đúng quy ước; .docx và .pdf là cùng một lần dựng.
- [ ] Thuộc tính file: tác giả và người sửa cuối là tên người dùng; tiêu đề và chủ đề đúng học phần.
- [ ] Đã sao lưu bản cũ; không ghi đè file đã duyệt khi chưa hỏi.
- [ ] Đã báo người dùng: file ở đâu, đã kiểm những gì, kết quả, còn gì chờ họ quyết.
- [ ] (Nên có) Tài liệu giải thích để người dùng tự trình bày được: nguồn của từng con số, lựa chọn nào và vì sao, câu hỏi dự kiến kèm trả lời.

## 6. Lỗi hay gặp
- **File đang mở trong Word** (cạnh nó có `~$…`). Bộ dựng từ chối dựng. Nhờ người dùng đóng file; không tự đóng Word của họ.
- **Người dùng đã sửa file trong Word sau khi bàn giao.** Trước khi dựng lại, so chữ của bản trên đĩa với bản dựng trước. Đưa phần họ sửa vào file nội dung, để lần dựng sau không làm mất.
- **Người sửa cuối bị đổi.** Office trên máy này đăng nhập bằng tài khoản khác, nên mỗi lần lưu bằng Word, người sửa cuối thành tên tài khoản đó. Đợi file đóng, sao lưu, rồi ghi lại tên tác giả bằng python-docx. `soat_docx.py` sẽ báo lỗi này.
- **WINWORD chạy ngầm sau một script lỗi.** `word_com.py` luôn tự thoát Word của nó. Nếu tự viết lệnh COM thì phải gọi `Quit()`; trong PowerShell là `$word.Quit([ref]0)`. Kiểm bằng `Get-Process WINWORD`, nhưng không đụng tiến trình Word của người dùng.
- **Mục lục ghi “Mục lục sẽ được cập nhật tự động”.** File chưa qua `word_com.finalize`. Bộ dựng tự gọi bước này; nếu file đã bị sửa tay thì dựng lại.
- **Bài bị thêm một trang.** Xem “Chỗ trống cuối mỗi phần” trong `soat_pdf.py`; phần nào tràn thì bớt chữ ở phần đó.
- **Bảng nhảy sang trang sau, để lại khoảng trắng lớn.** Bảng ngắn được giữ trọn một trang. Bớt chữ phía trên bảng, rút gọn bảng, hoặc chấp nhận và cân lại trang.
- **Chữ tiếng Việt in ra màn hình bị lỗi.** Đặt `[Console]::OutputEncoding = [Text.Encoding]::UTF8`. Các script đã tự chuyển đầu ra sang UTF-8.
