# Soát lỗi và bàn giao

Mục lục:
1. Phép kiểm trong lúc dựng (`deck.qa()`)
2. Soát file (`qa_deck.py`) và tệp cấu hình `qa.json`
3. Xem tận mắt: danh sách từng slide
4. Lỗi đã gặp ở các bộ trước
5. Soát độc lập
6. Bàn giao

## 1. Phép kiểm trong lúc dựng (`deck.qa()`)

| Dòng in ra | Ý nghĩa | Sửa |
|---|---|---|
| `contrast t2 on bg: 5.9 << below 7` | Màu chữ quá mờ trên nền khi chiếu | Sáng hoặc tối màu chữ lên; không chuyển thân bài sang `t3` |
| `glyph fallback: → (slide 4)` | Font của chữ đó thiếu ký tự, bộ dựng đã đặt ký tự sang Consolas | Ổn nếu chỉ là mũi tên, ký hiệu. Nếu là chữ tiếng Việt thì font sai: đổi font |
| `text overflow: … wider than box` | Chữ rộng hơn hộp, hoặc tràn khỏi slide | Rút chữ hoặc nới hộp; không giảm cỡ dưới bộ cỡ |
| `line breaks: … \| …` | Mọi chỗ PowerPoint ngắt dòng | Đọc lướt: không tách cặp từ, không tách mã như SCR-02 |
| `break warnings` | Dòng kết thúc bằng gạch nối, hoặc dòng cuối trơ một chữ | Thêm cặp vào `keep_together`, sửa câu, hoặc nới hộp |
| `fonts embedded in the file: [...]` | Font thật sự nằm trong file | Mọi font thân, tiêu đề, mã phải có mặt |

## 2. Soát file (`qa_deck.py`) và tệp cấu hình `qa.json`

```
python scripts/qa_deck.py <deck.pptx> --config qa.json [--final]
```
Đọc thẳng file pptx, không cần PowerPoint, nên soát được cả file người khác gửi. Mỗi phép kiểm in PASS hoặc FAIL kèm chi tiết:

| Phép kiểm | Bắt gì |
|---|---|
| `notes` | Slide thiếu lời nói, thiếu dòng `[tag]`, lời nói quá ngắn, thiếu `Nguồn:` |
| `glyphs` | Ký tự không có trong font mà đoạn chữ đó gọi. PowerPoint sẽ thay âm thầm bằng font khác |
| `fonts` | Font không phải font hệ thống mà chưa nhúng; file quá nặng; ảnh hay mô hình nặng nhất |
| `props` | Người tạo hoặc sửa cuối không phải nhóm (là tài khoản máy hay tài khoản Office); tên công cụ hay AI trong file |
| `wording` | Số phiên bản (v12, nháp, "bản 3"), chữ cấm của dự án; chữ giữ chỗ (lỗi khi có `--final`) |
| `numbers` | Con số trên slide hay trong lời nói không có trong nguồn, hoặc khác cách viết |
| `refs` | §, Bảng, Hình được dẫn nhưng không có trong PDF báo cáo |
| `code` | Khung mã không phải các dòng liền nhau, nguyên văn của tệp nguồn |
| `chips` | Nhãn kết luận không đúng câu chữ cho phép |

Mẫu `qa.json`. Mọi khóa đều tùy chọn; đặt cạnh mã dựng:
```json
{
  "author": "Nguyễn Văn A, Trần Thị B, Lê Văn C, Phạm Thị D",
  "main_slides": 26,
  "numbers_source": ["D:/.../report_ml/bai_ml.py"],
  "numbers_exempt_shapes": "partno|listno|duration",
  "refs_pdf": "D:/.../BaoCao_HocMay.pdf",
  "code": {"losses.py": {"git": "D:/.../repo", "ref": "ml/khanh", "path": "research/.../losses.py"},
           "app.mjs": "D:/.../wt-final/src/app.mjs"},
  "chips_allowed": ["Được ủng hộ", "Chưa đủ bằng chứng", "Mô tả, không có ngưỡng"],
  "forbidden": [["(?i)xử lý ảnh|image processing", "nhắc môn khác"],
                ["(?<![\\w/.\\-])[Vv][1-4](?![\\w.\\-])", "nhãn phần kiểu V1-V4"]]
}
```
- **Nguồn số liệu:**
  - PDF thì đọc chữ của PDF;
  - `.py` thì gom mọi chuỗi chữ trong file nội dung (như `bai_ml.py` của skill tieu-luan-ptit);
  - `.md` hoặc `.txt` thì đọc nguyên văn.
- **Những gì phép kiểm số bỏ qua:**
  - khung (`!!c_…`) và nhãn trục (tên có `tick` hay `_axis`);
  - hình khớp `numbers_exempt_shapes`;
  - khung mã;
  - "Dòng N" và "(Bấm N)";
  - dòng đầu của lời nói.
- **Địa chỉ và số phiên bản** (127.0.0.1, 25.9.8) được so nguyên chuỗi; chuỗi nào cố ý không kiểm (ví dụ "Python 3.12") thì khai biểu thức trong `numbers_exempt`.
- **Phép kiểm `refs` chỉ dùng được với báo cáo PDF.** Nguồn Markdown thì dẫn theo "tệp, dòng a–b".
- **Chữ giữ chỗ:** cả `[[...]]` trong lời nói lẫn đoạn "[...]" mà bộ dựng vẽ ra từ `[[...]]` trên slide đều được liệt kê; tác giả còn dạng "[...]" thì `props` báo lỗi.
- **Đã thử trên bộ Học máy 2026:** 712 con số khớp báo cáo, 49 mục dẫn có thật, 8 khung mã khớp git.

## 3. Xem tận mắt: danh sách từng slide

Mở `contact_sheet.png` để xem nhịp chung: các slide cùng phần có cùng bố cục không, có slide nào nặng chữ hơn hẳn không. Sau đó mở từng `png/slide_NN.png` ở cỡ thật và hỏi:
- **Chữ:**
  - Tiêu đề nói ra ý chính, không quá 2 dòng.
  - Không chữ nào đè lên hình, điện thoại, nhãn khác.
  - Dấu tiếng Việt không bị cắt.
  - Chữ giữ chỗ màu cảnh báo chỉ còn ở chỗ thật sự chờ thông tin.
- **Căn chỉnh:** chữ thẳng đỉnh với đường kẻ và chấm bên cạnh; mọi thứ trong lề an toàn; khoảng cách đều giữa các khối.
- **Hình:**
  - Điện thoại đủ lớn để đọc được màn hình.
  - Chú thích chỉ đúng phần tử, đường không cắt chữ của app.
  - Biểu đồ có tên trục, đơn vị, tên chuỗi không đè nhau.
- **Số:** cách viết thống nhất (phẩy thập phân, dấu trừ "−", khoảng trắng trước % theo báo cáo); số nào cũng có trong lời nói ở phần Nguồn.
- **Mã:** chỉ phần chính, đọc được ở cỡ chiếu, dòng tô đúng dòng được nói tới.
- **Khung:** số trang đúng, tên phần ở góc đúng, phụ lục đếm riêng.
- **Lời nói:** đọc bằng `dump_notes.py`, tự đọc thành tiếng một slide xem có tự nhiên không, có giải thích thuật ngữ không.

## 4. Lỗi đã gặp ở các bộ trước (soát kỹ những chỗ này)

| Lỗi | Bắt bằng |
|---|---|
| Điện thoại quá nhỏ, không đọc được màn hình | Mắt; điện thoại chính cao 440–470 pt |
| Mã ngắt dòng ở chú thích dài, trông như hai dòng mã | `code_panel` từ chối; chỉ lấy phần chính |
| Mũi tên trong sơ đồ không có nhãn | Mắt; mọi mũi tên phải ghi "cái gì đi qua" |
| Nhãn phần "V1–V4" đọc như số phiên bản | `forbidden` trong `qa.json` |
| Số phiên bản tài liệu trong lời nói ("báo cáo v12") | `wording` |
| Biểu tượng Messenger, Instagram trên thanh trạng thái ảnh chụp | `mask_statusbar.py`, xem ảnh `_check` |
| Chữ viết hoa overline làm hỏng mã "2A/2B" | Mắt; tách mã ra khỏi overline hoặc tắt viết hoa |
| Con số trên slide không có trong báo cáo, hoặc làm tròn khác | `numbers` |
| Nhãn kết luận viết lại theo ý mình, khác bảng tổng hợp | `chips` |
| Tiêu đề nháy khi sang slide (bị gắn hiệu ứng xuất hiện) | `motion_check.py`; tên `"!!"` |
| Cặp từ bị tách ("tâm / nhĩ"), dòng cuối trơ một chữ | `break warnings` |
| Một khung đen lóe ở giữa video thuyết trình | `finish_video.py` (xem `video-thuyet-trinh.md`) |
| Giọng đọc đọc "API" thành "a-pê-i" | Từ điển phát âm (xem `video-thuyet-trinh.md`) |
| Mục tác giả là tài khoản Office sau khi mở file rồi lưu tay | `props`; chạy lại `finalize()` |

## 5. Soát độc lập

- **Khi nào:** sau khi tự xem hết và bộ soát đạt.
- **Cách làm:** nhờ một subagent ngữ cảnh mới (Opus cho vòng soát cuối; tối đa 2–3 agent cùng lúc). Đưa cho nó:
  - thư mục `png/` và `contact_sheet.png`;
  - lời nói (`dump_notes.py`);
  - `KICH_BAN.md`, `DESIGN.md`;
  - đường dẫn báo cáo.

  Không đưa kết luận của mình. Nhờ nó soát theo bốn vai, trả danh sách lỗi có số slide, bằng chứng và mức nặng nhẹ:
  1. **Giảng viên khó tính:**
     - Mỗi thành viên có thể hiện rõ phần mình làm không?
     - Câu hỏi nào sẽ bị hỏi, slide nào trả lời được?
     - Chỗ nào nói quá so với bằng chứng?
  2. **Người soát chữ:** chính tả, dấu, thuật ngữ thống nhất, tên người và học vị, cách viết số.
  3. **Người trình bày bản chiếu:**
     - Đọc được ở cuối phòng không?
     - Căn chỉnh, khoảng trắng, nhịp giữa các slide có ổn không?
     - Chỗ nào rối, chỗ nào "giống template"?
  4. **Người soát số liệu:** từng con số và từng câu kết luận so với báo cáo; con số trong lời nói cũng vậy.
- **Xử lý góp ý:** kiểm lại từng góp ý với nguồn rồi mới sửa. Góp ý nào không áp dụng thì ghi lý do. Sửa xong thì dựng lại và chạy lại mục 1–3.

## 6. Bàn giao

- [ ] `qa_deck.py --final` đạt; `click_order.py` khớp kịch bản; đã xem từng slide sau lần dựng cuối.
- [ ] Đủ file: `.pptx` (font nhúng) và `.pdf` cùng tên, đặt trong thư mục nộp, tên theo quy ước, **không số phiên bản**. Bản cũ đã sao lưu nếu ghi đè.
- [ ] Thuộc tính file: tác giả là nhóm, không tên công cụ.
- [ ] Báo người dùng bằng lời giản dị:
  - file ở đâu, bao nhiêu slide, dài khoảng bao nhiêu phút;
  - đã kiểm gì, kết quả;
  - cần PowerPoint 2019 hoặc 365 để có Morph và 3D (2016 thì ảnh tĩnh và Fade);
  - không bấm Lưu trong PowerPoint trước khi gửi (hoặc chạy lại `finalize`);
  - còn gì chờ họ quyết (số nhóm, phần trăm đóng góp, mã học phần…).
