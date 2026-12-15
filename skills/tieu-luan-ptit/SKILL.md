---
name: tieu-luan-ptit
description: Viết, dựng và soát tiểu luận hoặc báo cáo môn học theo định dạng PTIT, ra file Word (.docx) và PDF đủ chuẩn nộp giảng viên. Bài có bìa khung đôi kèm logo, mục lục và danh mục tự động, chương mục tự đánh số, trích dẫn [n] và danh mục tài liệu tham khảo theo chuẩn Việt Nam. Skill có sẵn bộ soát lỗi tự động và quy trình soát độc lập. Dùng skill này mỗi khi cần làm, ghép, định dạng, "làm format", trình bày theo mẫu trường, viết hoặc rà nội dung, sửa trích dẫn, hay kiểm tra trước khi nộp một bài tiểu luận, báo cáo, bài tập lớn hoặc đồ án. Dùng cả khi người dùng chỉ nhắc tới "báo cáo Word", "file docx nộp thầy" hay "tài liệu tham khảo".
---

# Tiểu luận chuẩn PTIT

Skill này đóng gói cách làm bản báo cáo 20 trang của nhóm 9, học phần FIA1376, tháng 10/2026. Kết quả của bản đó:
- bộ soát tự động báo 0 lỗi;
- Word báo 0 lỗi chính tả và ngữ pháp;
- 37 số trang trong mục lục và danh mục khớp trang thật;
- đã qua bốn bản soát độc lập: người chấm khó tính, soát từng chữ, trình bày bản in, tài liệu tham khảo.

Bộ dựng trong skill dựng lại đúng bản đó từ cùng file nội dung: 20/20 trang giống tới vị trí từng dòng.

Người dùng gốc của skill yêu cầu chất lượng "level max", nhưng đúng mức tiểu luận và đúng mẫu trường:
- **Không vội.** Mỗi lần sửa phải dựng lại, chạy đủ bộ soát, rồi xem tận mắt các trang bị đổi.
- **Xong hẳn mới sang việc khác.** Một sản phẩm chỉ xong khi đã được đọc lại toàn bài, soát độc lập và bộ soát đạt.
- **Không làm quá.** Không thêm mục ngoài đề cương, không vượt số trang, không trang trí.
- **Không có nguồn thì không viết.** Mọi con số và câu trích đều phải kiểm lại được từ nguồn.

## Quy trình

### 1. Chuẩn bị
- **Đọc đề bài.** Đọc đề và mọi file giảng viên giao (thường ở `De-bai\`): số trang, mẫu bìa, cách trích dẫn, hạn và hình thức nộp (Word, PDF, bản in). Mẫu của giảng viên luôn thắng mẫu trong skill. Đổi thế nào thì xem `references/dinh-dang-ptit.md`, mục 13.
- **Đọc quy ước.** README của thư mục làm bài (nếu có) quy định thư mục (`De-bai\`, `Bai-lam\`) và tên file (`<VietTatMon>_<Chu-de>_<Noi-dung>_<Loai>.docx`).
- **Hỏi người dùng** những gì không tự suy ra được:
  - loại bài và khoa;
  - tên học phần đúng như thời khóa biểu;
  - giảng viên, kèm học vị;
  - mã học phần, mã lớp, số nhóm;
  - thành viên và mã sinh viên;
  - tháng ghi trên bìa;
  - số trang tối đa.

### 2. Dàn ý và số trang
- Lập dàn ý và chia số trang từng phần theo `references/viet-noi-dung.md`. Chốt với người dùng trước khi viết.
- Mỗi phần (Mở đầu, từng chương, Kết luận, Tài liệu tham khảo) bắt đầu ở trang mới. Vì vậy một phần dài thêm một dòng có thể làm cả bài thêm một trang.

### 3. Nguồn
- Chỉ dùng nguồn đã tự mở và đọc.
- Ghi lại câu hoặc con số đã dùng, kèm trang, bảng hoặc mục.
- Lưu bằng chứng vào `bang-chung\` trong thư mục đề tài (cạnh `Bai-lam\`; chưa có thì tạo), tên file bắt đầu bằng ngày.
- Cách trích và cách ghi danh mục: `references/trich-dan-tai-lieu.md`.

### 4. Viết vào file nội dung
- **Tạo file nội dung.** Chép `assets/mau_bai.py` (và `assets/hinh-mau.png` nếu cần) sang thư mục làm bài, ví dụ `<đề tài>\cong-cu\bai.py`. Đầu file liệt kê mọi loại khối, cách đánh dấu chữ và mọi khóa của `META`, kể cả các khóa tùy chọn và giá trị mặc định.
- **Viết.** Theo `references/viet-noi-dung.md`. Trích dẫn bằng khóa `[@khoa]`; bản dựng tự đổi thành [n] theo danh mục.
- **Kiểm trước khi dựng.**
  - `python scripts/dem_chu.py bai.py` ước số trang từng phần (sai khoảng một dòng) và báo phần nào vượt số trang đã chia.
  - `python scripts/ngat_dong_bang.py bai.py` báo chỗ ngắt dòng xấu trong ô bảng.
  - `python scripts/tai_lieu.py bai.py` in danh mục đúng như bản dựng sẽ đánh số.

### 5. Dựng
```
python <skill>\scripts\dung_tieu_luan.py <bai.py> <thư mục làm việc>\<tên file>.docx
```
- Ra `.docx` và `.pdf` cùng tên, mất khoảng 20 giây.
- Word chạy ẩn trong phiên riêng nên không đụng cửa sổ Word người dùng đang mở. Riêng file ra thì không được đang mở trong Word.
- Dựng vào thư mục làm việc (ví dụ `ghep-bao-cao\...Ban-ghep-N.docx`), không dựng thẳng vào `Bai-lam\`.
- Nội dung sai thì bộ dựng dừng và nói rõ chỗ sai:
  - khóa tài liệu không có trong danh mục;
  - bảng thừa hoặc thiếu cột, hoặc rộng quá 16 cm;
  - thiếu ảnh;
  - tiêu đề có dấu chấm hoặc trích dẫn;
  - bảng hay hình đặt ngoài chương.

### 6. Soát tự động
Chạy đủ sau mỗi lần dựng. Ý nghĩa từng kết quả và cách sửa xem `references/soat-loi.md`.

| Lệnh (trong `scripts/`) | Đạt khi |
|---|---|
| `soat_docx.py <docx> --final` | 0 lỗi. Bản nháp thì bỏ `--final`, khi đó dòng hướng dẫn chỉ là cảnh báo. |
| `soat_pdf.py <pdf> --max-pages N --bai <bai.py>` | 0 lỗi. Mỗi cảnh báo đã được sửa, hoặc có lý do để giữ. |
| `kiem_chinh_ta.py <docx> <pdf>` | Word báo 0 lỗi, hoặc từng từ bị báo là tên riêng hay thuật ngữ đã kiểm. |
| `ngat_dong_bang.py <bai.py>` | 0 chỗ ngắt xấu trong bảng. |
| `so_sanh_pdf.py <pdf cũ> <pdf mới>` | Chỉ những đoạn định sửa mới đổi số dòng. |

### 7. Xem từng trang
- Chạy `python scripts/xem_trang.py <pdf> <thư mục ảnh>`, mở `tong-quan.png` rồi mở từng trang.
- Xem tận mắt mọi trang bị đổi: bìa, mục lục, bảng, hình, đầu và cuối mỗi phần. Số đo của công cụ không thay được mắt nhìn.

### 8. Soát độc lập
- **Khi nào.** Sau khi đã đọc lại trọn bài và bộ soát đạt.
- **Cách làm.** Nhờ người đọc độc lập (subagent với ngữ cảnh mới) soát theo bốn vai trong `references/soat-loi.md`: người chấm khó tính, soát từng chữ, trình bày bản in, tài liệu tham khảo.
- **Xử lý góp ý.** Tự kiểm lại từng góp ý với nguồn trước khi sửa. Góp ý nào không áp dụng thì ghi lý do.
- **Giới hạn.** Người dùng chỉ cho dùng subagent khi thật sự nâng chất lượng, không dùng tràn lan.

### 9. Bàn giao
- Sao lưu bản cũ, rồi chép bản đạt vào `Bai-lam\` theo quy ước tên. Không ghi đè file đã duyệt khi chưa hỏi.
- Thuộc tính file chỉ được mang tên người dùng ở mục tác giả và người sửa cuối.
  - Office trên máy này đăng nhập bằng tài khoản khác, nên mỗi lần lưu bằng Word, mục người sửa cuối bị đổi thành tên tài khoản đó.
  - Bộ dựng tự sửa lại. Nhưng nếu người dùng mở file rồi lưu trong Word, phải sửa lại trước khi gửi đi (`soat_docx.py` sẽ báo).
- Báo người dùng bằng lời giản dị: file ở đâu, đã kiểm những gì, kết quả ra sao, còn gì chờ họ quyết. Danh sách kiểm khi bàn giao nằm ở `references/soat-loi.md`, mục 5.

## Quy tắc không được phá
- **Không bịa.** Không bịa nguồn, số liệu hay câu trích. Không tự cộng ra số mới rồi gán cho nguồn.
- **Không định dạng tay.** Mọi định dạng đi qua style của bộ dựng.
- **Giữ an toàn cho file.**
  - Không xóa file.
  - Sao lưu trước khi sửa file quan trọng.
  - Không đóng Word hay file người dùng đang mở.
  - Không sửa file đang mở: cạnh nó có file khóa `~$…`.
- **Không để dấu vết AI** trong sản phẩm: thuộc tính file, nội dung, tên tác giả.
- **Lệnh trên Windows.**
  - Dùng PowerShell. Để in tiếng Việt ra màn hình, chạy trước `[Console]::OutputEncoding = [Text.Encoding]::UTF8`.
  - Không viết Python trong `python -c`, vì PowerShell 5.1 làm hỏng dấu ngoặc kép; viết ra file `.py` rồi chạy.
  - Soát file người khác gửi (tải về) thì chạy bằng `python -I`.
- **Ký tự đặc biệt viết dạng thoát.** Trong file `.py` viết `\u00a0`, không dán ký tự cách không ngắt thật, vì ký tự vô hình rất dễ bị một lần sửa biến thành dấu cách thường.

## Tệp trong skill

| Tệp | Dùng để |
|---|---|
| `scripts/dung_tieu_luan.py` | Dựng .docx và .pdf từ file nội dung |
| `scripts/docx_kit.py` | Style, đánh số, trường, bảng, section: định dạng PTIT nằm ở đây |
| `scripts/word_com.py` | Điều khiển Word: tạo file trắng, cập nhật trường và mục lục, xuất PDF |
| `scripts/tai_lieu.py` | Cách ghi và thứ tự danh mục tài liệu |
| `scripts/soat_docx.py`, `scripts/soat_pdf.py` | Soát file Word và bản PDF Word xuất |
| `scripts/kiem_chinh_ta.py` | Chính tả, ngữ pháp theo Word; thuộc tính PDF |
| `scripts/ngat_dong_bang.py` | Ngắt dòng trong ô bảng; `--toi-uu` tìm độ rộng cột |
| `scripts/dem_chu.py` | Số chữ từng phần so với số trang đã chia |
| `scripts/so_sanh_pdf.py` | So hai bản dựng |
| `scripts/xem_trang.py` | Xuất ảnh trang để xem |
| `scripts/tu_ghep.py` | Danh sách từ ghép dùng khi soát ngắt dòng |
| `assets/mau_bai.py` | File nội dung mẫu, đủ mọi loại khối; dựng ra bản mẫu 10 trang |
| `assets/logo-ptit.png`, `assets/hinh-mau.png` | Logo trên bìa; hình giữ chỗ |
| `references/dinh-dang-ptit.md` | Đọc khi cần biết, hoặc cần đổi, một quy định trình bày |
| `references/viet-noi-dung.md` | Đọc trước khi lập dàn ý và trong lúc viết |
| `references/trich-dan-tai-lieu.md` | Đọc khi tìm nguồn, trích dẫn, ghi danh mục |
| `references/soat-loi.md` | Đọc khi soát, sửa lỗi, nhờ soát độc lập, bàn giao |

Cần Windows, Microsoft Word, Python 3 với python-docx, lxml, pywin32, PyMuPDF, Pillow (`tools/cai_dat.py` của bộ kit PTTK cài các gói này). Trên Mac, tiểu luận môn PTTK dựng bằng `templates/tieu_luan` của bộ kit (xem `playbook/07_dung_va_soat.md`).

## Ví dụ đầy đủ
Bản báo cáo FIA1376 của nhóm 9 (bản gốc không đi kèm bộ kit này; tên file dưới đây để biết cách tổ chức):
- **Nội dung:** `cong-cu\docx\noi_dung_bao_cao.py`, dùng cùng tên khối INTRO, CHAPTERS, CONCLUSION, ABBREVIATIONS như file mẫu.
- **Danh mục tài liệu:** `cong-cu\docx\tai_lieu_bao_cao.py`.
- **Bản nộp:** `phien-ban\DMST_Nhom09_AI-tai-chinh-SV_v1.0\`.

Xem ở đó cách viết một bài hoàn chỉnh:
- mỗi con số có nguồn, cỡ mẫu và năm;
- bảng có dòng nguồn và dòng ghi chú;
- ví dụ số có phép tính đúng;
- danh mục ghi đủ năm loại tài liệu.
