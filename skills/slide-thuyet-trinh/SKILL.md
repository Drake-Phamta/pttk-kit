---
name: slide-thuyet-trinh
description: Thiết kế, dựng và soát bộ slide thuyết trình PowerPoint (.pptx) thật sự đẹp, có hiệu ứng thật (Morph, mô hình 3D xoay, biểu đồ vẽ bằng hình gốc, hiện dần theo cú bấm), chữ tiếng Việt đặt chuẩn, mọi con số có nguồn, cho bài bảo vệ môn học, đồ án, nghiên cứu hay báo cáo nhóm. Mỗi bộ slide tự thiết kế giao diện riêng theo chủ đề; skill giữ quy trình, bộ dựng Python điều khiển PowerPoint và bộ soát tự động đã kiểm qua hai bộ slide bảo vệ tháng 11/2026. Dùng skill này mỗi khi cần làm slide, bộ slide, file pptx, PowerPoint, bài thuyết trình, slide bảo vệ, template hay hướng thiết kế slide, hiệu ứng chuyển cảnh, hoặc cần soát, sửa, xuất PDF/ảnh một bộ slide có sẵn, hay làm video thuyết trình từ slide. Dùng cả khi người dùng chỉ nói "làm slide cho môn X", "slide phải wow" hay "chuẩn bị thuyết trình".
---

# Slide thuyết trình

Skill này đóng gói cách làm hai bộ slide bảo vệ của nhóm Cardiac MRI (môn App và môn Học máy, PTIT, 11/2026). Nhóm trưởng xem xong nói "ngầu đó". Hai bộ đạt được:
- 28 và 33 slide, PowerPoint thật, có Morph và mô hình 3D tâm nhĩ dựng từ dữ liệu;
- mọi số trên slide khớp báo cáo, kể cả số trong lời nói;
- mã trích nguyên dòng từ git;
- font nhúng sẵn trong file;
- bộ soát tự động báo 0 lỗi.

Đọc kỹ điều này trước: **quy trình là cố định, giao diện thì mới cho mỗi bộ slide.** Hệ "Viewer" (nền gần đen, khung góc như máy xem ảnh DICOM) đẹp vì nó sinh ra từ chính đề tài ảnh MRI. Đề tài khác phải tìm hình thức của riêng nó. Bộ dựng (`scripts/ppt_kit.py`) không có màu, font hay cỡ chữ nào của riêng nó: mọi thứ khai báo trong `Theme` của từng bộ.

## Tinh thần làm việc
- **Hình thức sinh ra từ chất liệu thật của đề tài:** ảnh sản phẩm, dữ liệu, sơ đồ, công cụ mà ngành đó dùng. Không dùng template có sẵn của PowerPoint, không biểu tượng kho, không trang trí vô nghĩa.
- **"Wow" đến từ sự kiềm chế:** một màu nhấn, chữ đặt chuẩn, hình ảnh thật, chuyển động có chủ đích. Không phải từ nhiều hiệu ứng.
- **Không có nguồn thì không lên slide.** Mỗi slide ghi nguồn trong lời nói (notes). Mã trích nguyên dòng, không sửa.
- **Mỗi người đứng riêng được.** Khi giảng viên hỏi 1-1, phần của mỗi thành viên phải tự trình bày được: có slide mở phần, có sản phẩm và mã của chính người đó.
- **Không vội.** Mỗi lần sửa phải dựng lại, chạy soát, xem tận mắt các slide bị đổi. Chỉ làm slide khi sản phẩm và bằng chứng đã có.

## Quy trình

### 1. Đề bài, người nghe, nguồn
- **Gom thông tin:**
  - tên môn đúng như thời khóa biểu;
  - giảng viên kèm học vị;
  - lớp, số nhóm;
  - thành viên và phần việc của từng người;
  - thời lượng; hình thức bảo vệ (cả nhóm hay 1-1);
  - hạn nộp, dạng file phải nộp.

  Điều gì không tự suy ra được thì hỏi người dùng. Chưa có thì để chữ giữ chỗ `[[..]]`: bộ dựng tô màu cảnh báo, bộ soát liệt kê ra.
- **Chốt nguồn:**
  - báo cáo bản mới nhất là nguồn duy nhất của số liệu;
  - dữ liệu dạng CSV;
  - mã ở git ref cụ thể;
  - ảnh chụp sản phẩm thật.

  Ghi đường dẫn và phiên bản vào đầu kịch bản.
- Cuộc thi, môn học hay người hướng dẫn có mẫu riêng thì mẫu đó thắng mọi thứ trong skill này.

### 2. Hướng thiết kế (trình duyệt trước khi dựng cả bộ)
Đọc `references/thiet-ke.md`. Tóm tắt:
1. **Tìm chất liệu.** Sản phẩm trông thế nào? Dữ liệu có hình ảnh gì? Ngành đó nhìn thông tin qua công cụ gì?
2. **Đề xuất 2–3 hướng.** Mỗi hướng một đoạn văn kèm bảng màu, font và yếu tố nhận diện.
3. **Chọn font.**
   - `python scripts/font_vn.py` liệt kê font đủ 134 chữ cái tiếng Việt và nhúng được vào file.
   - Không dùng Be Vietnam Pro thì đo font trước: `python scripts/do_chu.py "Tên font"`.
4. **Viết DESIGN.md của bộ slide**, rồi dựng 3–5 slide xem trước (bìa, một slide nội dung, slide mở phần, một slide hình hoặc biểu đồ).
5. **Gửi ảnh slide cho người dùng duyệt.** Chỉ dựng cả bộ sau khi họ đồng ý hướng đó.

### 3. Kịch bản từng slide
Đọc `references/kich-ban.md`, viết `KICH_BAN.md`:
- chia thời lượng;
- thứ tự phần theo báo cáo;
- với mỗi slide: nội dung, hình, con số kèm nguồn (§, Bảng, Hình), các cú bấm, ý chính của lời nói;
- phụ lục cho câu hỏi.

Lời nói phải tự nhiên và giải thích thuật ngữ, không liệt kê khô.

### 4. Dựng
- Chép `assets/mau_deck.py` sang thư mục làm việc, ví dụ `<dự án>\decks\build\<ten>_deck.py`. Bản chép tự tìm bộ dựng ở `~/.claude/skills/slide-thuyet-trinh` (đặt biến `SLIDE_SKILL` nếu skill nằm chỗ khác).
- Thay `THEME`, hàm `frame()` và các hàm slide. Mỗi hàm slide kết thúc bằng `build()` hoặc `on_click()` rồi `notes()`.
- API ở `references/bo-dung.md`; chuyển động ở `references/hieu-ung.md`.
- **Nguồn đọc lúc dựng:**
  - số liệu đọc từ CSV hoặc từ file nội dung báo cáo, không gõ tay;
  - mã lấy bằng `K.lines_from_git()` hoặc `K.lines_from_file()`;
  - hình tạo bằng script;
  - ảnh chụp điện thoại qua `scripts/mask_statusbar.py` để che biểu tượng cá nhân.
- **Chạy:** `python <ten>_deck.py --out <thư mục ra>`. Mất khoảng 1 phút cho 30 slide. Ra:
  - `.pptx` đã nhúng font, `.pdf`;
  - `png/slide_NN.png` (1920×1080) và `contact_sheet.png`;
  - các phép kiểm trong PowerPoint in ra màn hình.
- **Thư mục:** bản dựng nằm trong `out/`. Chỉ bản đã soát xong mới chép sang thư mục nộp, với tên không có số phiên bản.

### 5. Soát tự động
| Lệnh | Đạt khi |
|---|---|
| `deck.qa()` (tự chạy khi dựng) | Không tràn chữ, không ngắt dòng xấu, không thiếu ký tự, độ tương phản đủ |
| `python scripts/qa_deck.py <pptx> --config qa.json` | Mọi phép kiểm PASS. Bản nộp thêm `--final` để chữ giữ chỗ cũng tính là lỗi |
| `python scripts/click_order.py <pptx>` | Mỗi "(Bấm)" trong kịch bản là một "click N"; mọi thứ khác là "auto" |
| `python scripts/motion_check.py <pptx> <out>` | Xem `change_KK_LL.png`: Morph đi đúng, tiêu đề không nháy, không vật nào nhảy |
| `python scripts/click_check.py <pptx> --slide N` | Trình chiếu thật: slide N dừng đúng số cú bấm của kịch bản rồi mới sang slide sau (slide có mô hình xoay: một cú bấm là sang) |

Ý nghĩa từng kết quả và cách sửa: `references/soat-loi.md`.

### 6. Xem tận mắt
- Mở `contact_sheet.png` để xem nhịp chung, rồi mở **từng** `png/slide_NN.png` ở cỡ thật.
- Đọc lời nói bằng `python scripts/dump_notes.py <pptx>`.
- Danh sách điểm cần nhìn: `references/soat-loi.md`, mục 3. Bộ soát không thay được mắt nhìn: chữ đè lên hình, nhãn chồng nhau, điện thoại che tiêu đề đều chỉ thấy bằng mắt.

### 7. Soát độc lập
- **Khi nào:** sau khi chính mình đã xem hết và bộ soát đạt.
- **Cách làm:** nhờ một người đọc có ngữ cảnh mới (subagent) soát theo bốn vai trong `references/soat-loi.md`, mục 5. Đưa cho họ ảnh slide, lời nói, kịch bản và báo cáo, không đưa kết luận của mình.
- **Xử lý góp ý:** tự kiểm lại từng góp ý với nguồn trước khi sửa.
- **Giới hạn agent:** tối đa 2–3 agent cùng lúc. Opus chỉ cho soát cuối và thiết kế.

### 8. Bàn giao
- **Nộp gì:** `.pptx` (font nhúng) và `.pdf`, cùng ảnh PNG nếu cần.
- **Tên file và chỗ để:** tên theo quy ước của môn, không số phiên bản. Sao lưu bản cũ trước khi ghi đè một file đã duyệt.
- **Phải nói rõ:**
  - Morph và mô hình 3D cần PowerPoint 2019 hoặc 365. PowerPoint 2016 chỉ hiện ảnh tĩnh và chuyển cảnh Fade.
  - Mở file rồi bấm Lưu trong PowerPoint thì mục tác giả bị đổi sang tài khoản Office. Chạy lại `ppt_kit.finalize()` trước khi gửi; `qa_deck.py` sẽ báo nếu quên.
- **Báo người dùng bằng lời giản dị:** file ở đâu, đã kiểm những gì, kết quả ra sao, còn gì chờ họ quyết.

### 9. Tùy chọn: video thuyết trình có giọng đọc
`references/video-thuyet-trinh.md`: PowerPoint tự dựng video theo lời đọc, có phụ đề, chương và đoạn cắt riêng cho từng thành viên.

## Quy tắc không được phá
- **Không bịa:** không bịa số, không cộng ra số mới rồi gán cho nguồn, không sửa mã trích.
- **Đúng tên, đúng công:** tên người, học vị, mã lớp đúng như nguồn. Công việc nhóm ghi là của nhóm.
- **Chỉ một chương trình điều khiển PowerPoint mỗi lúc.**
  - Mọi script của skill giữ một khóa chung (`%TEMP%\ppt_kit\powerpoint.lock`) và tự chờ nếu script khác đang dùng PowerPoint. Khóa này không chặn được chương trình ngoài skill, nên đừng chạy song song một script dựng slide khác.
  - Bộ dựng không đụng tới file người dùng đang mở và không tắt PowerPoint nếu nó đã chạy từ trước.
  - Không xuất video bằng PowerPoint khi máy đang chạy việc nặng về GPU: một lần trích đặc trưng mô hình đã sập vì thế.
- **Không để dấu vết công cụ:** không để lộ tên công cụ hay AI trong nội dung, thuộc tính file hay tên tác giả. Tác giả là nhóm.
- **Riêng tư:**
  - che biểu tượng thông báo trên ảnh chụp điện thoại;
  - không để lộ IP, số serial, thông tin cá nhân;
  - không đưa ảnh dữ liệu y tế thô vào chỗ công khai.
- **An toàn tệp:** không xóa file của người dùng; sao lưu trước khi ghi đè file đã duyệt.
- **Windows:**
  - dùng PowerShell;
  - để in tiếng Việt, chạy trước `[Console]::OutputEncoding = [Text.Encoding]::UTF8`;
  - không viết Python trong `python -c` mà ghi ra file `.py` rồi chạy.

## Tệp trong skill
| Tệp | Dùng để |
|---|---|
| `scripts/ppt_kit.py` | Bộ dựng: Theme, chữ căn theo đỉnh chữ hoa, hình, điện thoại, chú thích, mô hình 3D, biểu đồ, khung mã, bảng, nhãn kết luận, chuyển động, lời nói, lưu, xuất, hoàn thiện, các phép kiểm trong PowerPoint |
| `scripts/fontinfo.py`, `scripts/font_vn.py` | Tra font như PowerPoint gọi tên, chữ tiếng Việt, quyền nhúng |
| `scripts/do_chu.py` | Đo vị trí PowerPoint đặt chữ của một font, in bảng để khai báo trong Theme |
| `scripts/qa_deck.py` | Soát file pptx: lời nói, ký tự, font nhúng, tác giả, chữ cấm, con số, mục dẫn, mã, nhãn |
| `scripts/click_order.py` | Thứ tự hiệu ứng và cú bấm của từng slide, đọc từ file |
| `scripts/motion_check.py` | Video xem trước và dải khung hình ở mỗi lần chuyển slide |
| `scripts/click_check.py` | Chạy trình chiếu thật vài giây, bấm thử |
| `scripts/xuat_anh.py` | Xuất PNG, contact sheet, PDF từ một pptx có sẵn |
| `scripts/dump_notes.py`, `scripts/inspect_pptx.py` | In lời nói; xem font nhúng, media, thuộc tính file |
| `scripts/mask_statusbar.py` | Che biểu tượng thông báo trên ảnh chụp điện thoại Android |
| `scripts/com_retry.py` | Tự thử lại khi PowerPoint đang bận |
| `assets/mau_deck.py` | Bộ slide mẫu 9 slide (giao diện giấy sáng, Plus Jakarta Sans), mỗi slide một loại khối: chép để bắt đầu |
| `references/thiet-ke.md` | Đọc khi tìm hướng thiết kế, chọn màu và font, bố cục |
| `references/kich-ban.md` | Đọc khi chia thời lượng, viết kịch bản và lời nói |
| `references/bo-dung.md` | Đọc khi viết mã dựng: API và các bẫy của PowerPoint |
| `references/hieu-ung.md` | Đọc khi làm chuyển động: Morph, hiện dần, cú bấm, mô hình 3D |
| `references/soat-loi.md` | Đọc khi soát, xem từng slide, nhờ soát độc lập, bàn giao |
| `references/video-thuyet-trinh.md` | Đọc khi cần video thuyết trình có giọng đọc |
| `references/vi-du-viewer.md` | Ví dụ đầy đủ: hai bộ slide 2026, vì sao đẹp, tệp nằm đâu |

Cần Windows, PowerPoint 365 hoặc 2019, Python 3 với pywin32, Pillow, numpy, fontTools, python-pptx, psutil. Thêm PyMuPDF cho phép kiểm mục dẫn, opencv-python cho motion_check. Máy này đã có đủ.
