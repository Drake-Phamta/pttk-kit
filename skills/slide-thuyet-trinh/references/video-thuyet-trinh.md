# Video thuyết trình có giọng đọc (tùy chọn)

Mục lục:
1. Đã làm được gì
2. Các bước
3. Phát âm
4. Lỗi đã gặp
5. Video câm (không giọng đọc)
6. Đưa lên trang học tập

Đây là quy trình người soạn kit dùng tháng 11/2026. Nó dựa vào công cụ giọng đọc (TTS) và nhận dạng tiếng nói (ASR) cài riêng trên máy người soạn, **không kèm trong bộ kit**:
- script đọc (`tts_vi.py`), nhận dạng (`asr_vi.py`), chuẩn hoá chữ (`vi_text.py`);
- một môi trường Python riêng cho mô hình giọng đọc VieNeu-TTS;
- mô hình tải từ Hugging Face.

Các script ở bảng mục 2 cũng nằm trên máy người soạn; bảng giữ lại để biết thứ tự việc. **Trước khi làm video có giọng đọc, hỏi người dùng máy họ có công cụ TTS, ASR nào và đặt ở đâu; không có thì làm video câm (mục 5).** Dùng công cụ của người khác thì chỉ chạy, không sửa, không xoá gì của họ.

## 1. Đã làm được gì

- **App:** 14:09, 28,5 MB, 24 chương, phụ đề tiếng Việt. **Học máy:** 11:39, 21,8 MB.
- **Hình do PowerPoint dựng** từ chính bộ slide, nên Morph, 3D, hiện dần đều chạy. Mỗi bước bấm khớp đúng câu đang đọc. Phụ lục bị ẩn.
- **Giọng đọc:** một người dẫn trung tính, giọng "Trúc Ly" của VieNeu-TTS v3 Turbo (giọng nhóm trưởng chọn). Người dẫn nói "nhóm em" và gọi tên thành viên ở ngôi thứ ba; không giọng nào giả làm một thành viên.
- **Kiểm từng câu:** mỗi câu đọc 1–3 lần, nhận dạng lại bằng Whisper, giữ lần đọc giống chữ nhất. Bản App làm lại 33/154 câu.

## 2. Các bước

| Bước | Tệp | Làm gì |
|---|---|---|
| 1 | `narration_<bộ>.json` | Lời đọc theo slide, mỗi slide chia đoạn theo cú bấm: `{"slide": 5, "segments": ["trước cú bấm 1", "sau cú bấm 1"]}`. Viết từ notes, cùng số liệu |
| 2 | `make_lines.py` | Tách câu thành `lines.json` (mỗi câu một id) và `segments.json` |
| 3 | `tts_vi.py` (công cụ TTS riêng, venv VieNeu) | Đọc từng câu thành WAV, dùng từ điển phát âm (`--lexicon`) |
| 4 | `asr_vi.py`, `retake_list.py`, `pick_best.py` | Nhận dạng lại, đọc lại các câu thấp điểm, giữ lần tốt nhất |
| 5 | `assemble.py` | Ghép câu thành đoạn (nghỉ 0,32 s giữa câu), ghi thời điểm từng câu |
| 6 | `build_video.py` | Mở **bản sao** bộ slide, đặt thời gian mỗi slide và mỗi bước bấm theo lời đọc, ẩn phụ lục, để PowerPoint xuất video câm |
| 7 | `mux_audio.py` | Ghép tiếng vào hình theo đúng chỗ chuyển slide đo được trên video; ghi chương và phụ đề `.vtt` |
| 8 | `finish_video.py` | Bỏ khung đen lẻ, nén bản web (H.264 1080p, CRF 27, AAC mono) |
| 9 | `cut_clips.py` + `parts_<bộ>.json` | Cắt đoạn của từng thành viên kèm phụ đề riêng |
| 10 | `slide_audio.py` | Âm thanh từng slide cho nút "Nghe đoạn này" trên trang học tập |

Lệnh mẫu cho cả vòng sửa nhỏ: `redo_small_fixes.ps1` (đọc lại các câu đổi, dựng lại bộ slide, dựng lại video).

## 3. Phát âm

- **Thuật ngữ tiếng Anh đọc kiểu tiếng Anh chuẩn.** Nhóm trưởng: "API đang là a pê i thay vì là ây pi ai". Ghi cách đọc vào từ điển (`lexicon_tech.json`, `lexicon_ml.json`):

  | Chữ trên slide | Cách đọc |
  |---|---|
  | MRI | em-a-rai |
  | API | ây-pi-ai |
  | backend | béc-en |
  | DINOv2 | Đai-nô vi-tu |

- **Từ quen đọc nguyên chữ đã rõ** (Android, pixel, server) thì không cần thêm vào từ điển.
- **Theo chính tả tiếng Việt:** "gh" trước e, nên GateFuse viết thành "Ghết-phiu". Tách cụm phụ âm, như "Phờ-rít-mần".
- **Mã lớp và chữ số** đọc kiểu Việt, ví dụ mã lớp D22CN01 đọc "đê hai hai xê en không một".
- **Đổi từ điển xong** thì `changed_retake.py` liệt kê các câu phải đọc lại.

## 4. Lỗi đã gặp

| Lỗi | Sửa |
|---|---|
| Một khung đen lóe ở 1:36 | `finish_video.py` bỏ khung đen lẻ (không phải chuỗi ≥ 3 khung, không ở giây đầu) và chép khung trước vào chỗ đó, giữ nguyên thời gian |
| PowerPoint ghi 30,3 khung/giây khi xin 30 | Tìm chỗ theo giây, không theo số thứ tự khung |
| Lời đọc nhắc thời lượng ("mỗi phần 4 phút") nghe lạ trong video | Bỏ khỏi lời đọc của video, giữ trong notes |
| Xuất video trong lúc máy đang trích đặc trưng bằng GPU làm tiến trình kia sập | Không chạy song song; mỗi lúc chỉ một việc dùng PowerPoint |

## 5. Video câm (không giọng đọc)

Làm khi chỉ cần video trình chiếu để xem, không cần lời đọc. Dùng `scripts/quay_video_cam.py <pptx> <ra.mp4> [--plan] [--only 3,7]` (làm trên **bản sao**, `--plan` chỉ in thời gian), rồi `scripts/kiem_video_cam.py <mp4> <thư mục> [giây…]` để liệt kê chỗ hình đổi và lưu khung hình.
- **Thời gian xem** của mỗi bước = 0,8 s + 0,16 s mỗi từ hiện ra, giới hạn 4–8 s (bìa và slide cuối 6 s). Mỗi cú bấm đổi thành "sau bước trước" kèm độ trễ bằng thời gian xem của bước đó. Bộ slide 24 trang của Nike dài 5:13 (cộng khoảng 1 s chuyển cảnh mỗi slide).
- **Bẫy hiệu ứng:** độ trễ của hiệu ứng "cùng lúc" tính từ đầu nhóm, không tính từ độ trễ của hiệu ứng đầu nhóm. Đổi hiệu ứng bấm thành "sau bước trước" kèm độ trễ thì phải cộng cùng độ trễ đó cho mọi hiệu ứng đi kèm, nếu không thẻ số liệu hiện sớm hơn lớp làm nổi biểu đồ. Đổi theo thứ tự các cú bấm (từ cú đầu), vì PowerPoint tính điểm bắt đầu của nhóm sau từ nhóm trước.
- **Xuất:** `CreateVideo(..., UseTimingsAndNarrations=True, 1080, 30, 100)` rồi nén `ffmpeg -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -r 30 -an -map_metadata -1 -fflags +bitexact`. Nike: 82 MB → 19 MB.
- **Kiểm:** bảng khung hình mỗi 3 s (mỗi cú bấm đổi thật chưa?), khung đen chỉ ở 0,5 s đầu, thời lượng khớp kế hoạch cộng chuyển cảnh.

## 6. Đưa lên trang học tập

- Video tổng quan, kèm nút bật phụ đề và bảng lời đọc bên cạnh (bấm câu nào thì nhảy tới câu đó), như YouTube.
- Mỗi thành viên có đoạn video của phần mình (`cut_clips.py`).
- Trang học tập mã hóa mọi tệp, nên video phải nhỏ: GitHub giới hạn 100 MB một tệp, và trình duyệt phải giải mã cả tệp.
