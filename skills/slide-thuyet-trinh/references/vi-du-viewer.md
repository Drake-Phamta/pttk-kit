# Ví dụ đầy đủ: hai bộ slide bảo vệ tháng 11/2026 (hệ "Viewer")

Mục lục:
1. Hai bộ slide
2. Vì sao hệ này hợp đề tài
3. Những gì đã làm nên chất lượng
4. Tệp nằm đâu
5. Học gì, không chép gì

## 1. Hai bộ slide

| | Môn App (Phát triển ứng dụng di động) | Môn Học máy |
|---|---|---|
| Nội dung | App Android rà soát kết quả phân đoạn tâm nhĩ trái trên ảnh MRI tim | Ảnh hưởng của lượng dữ liệu gán nhãn tới mô hình phân đoạn tâm nhĩ trái |
| Số slide | 28 = 24 chính + 4 phụ lục | 33 = 26 chính + 7 phụ lục |
| Thời lượng | ~19,5 phút | ~20 phút |
| Hình chính | Điện thoại Galaxy A17 với ảnh chụp máy thật, chú thích đánh số | Biểu đồ vẽ bằng hình gốc từ CSV, nhãn kết luận theo Bảng 4.9 |
| Tên file nộp | `Slide_<mã lớp>_Nhom<số>_CardiacMRI.pptx` (+ .pdf) | `Slide_<mã lớp>_HocMay.pptx` (chờ số nhóm rồi mới đặt tên cuối) |

Quá trình: nhóm trưởng duyệt bản xem trước 12 slide ("ok duyệt hướng này", 15/11), xem bộ App ("ngầu đó", 17/11), rồi đặt làm video thuyết trình có giọng đọc từ chính bộ slide.

## 2. Vì sao hệ này hợp đề tài

Sản phẩm là một app xem ảnh MRI, nên bộ slide được thiết kế như một máy xem ảnh y khoa:
- **Nền và chữ.** Nền gần đen `#0a0b0d`, ảnh là nhân vật chính, đường kẻ mảnh thay hộp, một màu nhấn xanh `#5aa2ff`. Font Be Vietnam Pro nhúng sẵn.
- **Khung DICOM ở mọi slide.** Bốn góc có chữ chú thích như phần mềm DICOM:
  - trên trái: tên dự án;
  - trên phải: tên phần;
  - dưới trái: môn, lớp, nhóm;
  - dưới phải: số trang viết như số lát cắt "07 / 24", kèm thanh trượt dài dần nhờ Morph.

  Thêm bốn dấu góc hình chữ L.
- **Tâm nhĩ trái 3D thật.** Dựng từ nhãn chuẩn của ca UPT6DX9I (bộ LA 2018), tô dải màu `#2f5fe0 → #63d6e8` theo trục lát cắt. Ở bìa nó xoay chậm tới khi bấm; Morph đổi tư thế của nó ở mỗi slide mở phần và ở slide kết.
- **Ảnh MRI thật.** Một lát cắt có viền nhãn chuẩn màu cyan như trong app, mờ dần vào nền ở phía giáp chữ.
- **Màu giống hệt app.** Màn hình nào có màu nào thì slide dùng đúng màu đó: nhãn chuẩn cyan, dự đoán cam, TP/FP/FN xanh lá/hồng/xanh dương. Người xem nối slide với sản phẩm ngay.

Bộ Học máy dùng cùng hệ nhưng góc trên trái đổi thành "Tâm nhĩ trái · LGE-MRI", vì báo cáo Học máy không nói về app.

## 3. Những gì đã làm nên chất lượng

- **Không gõ số tay.**
  - Bộ Học máy đọc số từ CSV phân tích và từ file nội dung báo cáo (`bai_ml.py`) lúc dựng.
  - Bảng 1.1, 3.3, 4.9 lấy thẳng từ báo cáo.
  - `ml_qa.py` kiểm lại 719 con số trên slide và trong lời nói, mọi §/Bảng/Hình được dẫn, và mọi nhãn kết luận.
- **Mã nguyên dòng từ git.**
  - Mỗi người một slide mã ở phụ lục, lấy bằng `git show <nhánh của người đó>:<tệp>`.
  - Bộ soát so từng dòng.
  - Bộ dựng từ chối mọi dòng phải ngắt.
- **Ảnh máy thật.** Ảnh chụp lấy từ các vòng thử trên điện thoại thật, đã che biểu tượng thông báo cá nhân. Màn nào có số đo hiệu năng thì số đó đi cùng trong lời nói.
- **Mỗi phần đứng riêng.**
  - Overline "PHẦN N · TÊN" trên mọi slide của phần.
  - Slide mở phần có số viền cỡ 240 pt.
  - Số test của từng người hiện ngay trên slide của người đó.
- **Lời nói đủ ba phần** ở cả 61 slide: `[ai · bao lâu]`, lời nói, `Nguồn: báo cáo bản chốt, §x.y`.
- **Kiểm chuyển động bằng video thật.** Kiểm từng chỗ chuyển slide, kiểm cú bấm trên bìa đang xoay, chụp từng khung quanh cú bấm để chắc mô hình không giật.

## 4. Tệp nằm đâu

Các tệp dưới đây nằm trong thư mục làm slide trên máy người soạn, **không kèm trong bộ kit**; bảng giữ lại để biết một dự án slide gồm những gì:

| Tệp | Là gì |
|---|---|
| `DESIGN.md` | Hệ thiết kế Viewer: lưới, màu, chữ, yếu tố nhận diện, chuyển động |
| `APP_STORYBOARD.md`, `ML_STORYBOARD.md` | Kịch bản từng slide của hai bộ: mẫu tốt cho `KICH_BAN.md` |
| `build\deck_kit.py` | Bộ dựng gốc. `ppt_kit.py` của skill là bản tách màu và font ra Theme, đo lại cách đặt chữ, thêm biểu đồ, bảng, nhãn |
| `build\app_deck.py`, `build\ml_deck.py` | Mã dựng hai bộ: xem cách viết từng loại slide, Morph giữa các slide biểu đồ (`ml_deck.py` `s08`–`s10`), slide mã phụ lục (`code_slide`) |
| `build\app_qa.py`, `build\ml_qa.py` | Bộ soát riêng của hai bộ; `qa_deck.py` của skill là bản tổng quát |
| `build\template_preview.py` | Bản xem trước 12 slide đã gửi duyệt |
| `build\make_atrium_glb.py`, `make_atrium_hero.py` | Dựng mặt tâm nhĩ 3D (.glb) từ một nhãn: làm mượt, marching cubes, Taubin, tô dải màu |
| `build\make_mri_hero.py` | Ảnh MRI có viền nhãn và quầng sáng, mờ vào nền |
| `build\app_statusbar.py` | Bản gốc của `mask_statusbar.py` |
| `build\click_capture.py` | Chụp cửa sổ trình chiếu từng khung quanh một cú bấm |
| `assets\` | `atrium_hero.glb`, `mri_hero.png`, `glow.png`, ảnh điện thoại đã che |
| `out\template_preview\`, `out\app\`, `out\ml\` | Các bản dựng, mỗi bản có `png\` và `contact_sheet.png` |

## 5. Học gì, không chép gì

- **Học:**
  - cách đi từ sản phẩm tới hình thức;
  - kỷ luật nguồn: số đọc lúc dựng, bộ soát so lại;
  - cấu trúc phần đứng riêng cho vấn đáp 1-1;
  - cách dùng Morph có chủ đích;
  - các phép kiểm.
- **Không chép:**
  - khung DICOM, màu xanh trên nền đen, tâm nhĩ 3D cho một đề tài không phải ảnh y khoa;
  - chữ góc "Cardiac MRI Workspace";
  - danh sách từ ghép riêng của đề tài tim (`tâm nhĩ`, `lát cắt`…).
- **`deck_kit.py` gốc đặt chữ theo công thức cũ, lệch 1–1,3 pt ở chữ thân bài.** Bộ mới của skill đặt đúng theo bảng đo. Đừng chép hàm từ `deck_kit.py` sang mà không qua `ppt_kit`.
