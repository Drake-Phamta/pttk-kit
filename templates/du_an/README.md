# Khung dự án của sinh viên

Thư mục này là **mẫu**, không làm bài trực tiếp ở đây. Tạo dự án thật bằng script (chạy từ thư mục gốc của kit):

| Máy | Lệnh |
|---|---|
| Windows | `python tools\tao_du_an.py D:\pttk-kit\du_an` |
| macOS | `python3 tools/tao_du_an.py ~/pttk-kit/du_an` |

Không ghi đường dẫn thì script tạo `du_an/` ngay trong thư mục kit (`.gitignore` của kit đã bỏ qua `du_an/`, nên bài
của bạn không bao giờ lẫn vào repo của kit). Trên Windows, đường dẫn phải **không dấu tiếng Việt, không dấu cách**:
Maven và PowerShell 5.1 hỏng với đường dẫn như vậy; script sẽ cảnh báo.

Thêm `--git` để script chạy `git init` và tạo commit đầu tiên trong dự án.

## Script làm gì

1. Tạo cây thư mục ở `playbook/02_quy_trinh.md`, mục 1 (`De_bai/`, `vp/png/`, `Nguon/`, `app/`, `db/`, `tests/`,
   `docs/evidence/`, `Anh_bieu_do/`, `Bai_nop/`, `Luu_tru/`).
2. Chép các mẫu:

| Mẫu | Thành | Dùng để |
|---|---|---|
| `CONTROL.md` | `du_an/CONTROL.md` | nhật ký dự án: sinh viên, mốc, kiểm kê 5 tiêu chí, quyết định, ma trận yêu cầu, danh mục sơ đồ, nhật ký phiên, việc tiếp theo |
| `DEFENSE.md` | `du_an/docs/DEFENSE.md` | kịch bản demo 6 phút, quyết định thiết kế cần bảo vệ, câu trả lời 50 câu (Em nói / Mở cho xem) |
| `VP_DEMO.md` | `du_an/docs/VP_DEMO.md` | kịch bản 5 tiêu chí trên VP, các thao tác Synchronize, Generate Database, Instant Generator đã bấm thử |
| `TRACEABILITY.md` | `du_an/docs/TRACEABILITY.md` | bảng truy vết yêu cầu → use case → lớp → bảng → method → code → test |
| `README_du_an.md` | `du_an/README.md` | README tiếng Anh của dự án (cách chạy, cách dựng bài) |
| `gitignore.txt` | `du_an/.gitignore` | không đưa đề, bản lưu, file tạm, `.env` lên git |
| `../tieu_luan/` | `du_an/Nguon/` | bộ dựng tiểu luận: `config.py`, `front.py`, `ch1.py` đến `ch6.py`, `back.py`, `make.py` |

File đã có thì **giữ nguyên**: script không bao giờ ghi đè, nên chạy lại để bổ sung phần thiếu vẫn an toàn.

## Sau khi tạo

1. Claude hỏi bạn 8 câu ở `CLAUDE.md` mục 2 và ghi vào `du_an/CONTROL.md` mục 1.
2. Chép đề, ảnh bảng của thầy, ngân hàng câu hỏi vào `du_an/De_bai/` (từ `private/de_bai/` và từ lớp của bạn).
3. Chép bài cũ (PDF, Word, file VP, code) vào `du_an/Luu_tru/<ngày>_ban_cu/` để Claude kiểm kê; không sửa bản gốc.
4. Sửa `du_an/Nguon/config.py` (tên, mã sinh viên, lớp, nhóm, tên file nộp) rồi thử dựng:
   `python du_an/Nguon/make.py` (Mac: `python3`). Lần đầu ra một bài khung khoảng 18 trang.

Muốn công khai dự án lên GitHub: đọc `gitignore.txt` (đã chặn `De_bai/`, `Luu_tru/`), và tự hỏi lại trước khi đẩy
`CONTROL.md`, `docs/DEFENSE.md`, `docs/VP_DEMO.md` (đó là ghi chú ôn thi của bạn, thường nên để riêng tư).
