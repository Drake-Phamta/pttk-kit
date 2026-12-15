# Skill cho Claude Code

`python tools/cai_dat.py` (Mac: `python3`) chép cả ba thư mục vào `~/.claude/skills/`. Skill đã có cùng tên thì bản
cũ được đổi tên thành `<tên>.bak-<ngày>` trước khi chép. Claude Code tự nhận skill ở phiên mới.

| Skill | Làm gì | Windows | macOS |
|---|---|---|---|
| `pttk-ptit` | trỏ Claude tới bộ kit này (CLAUDE.md, playbook) ở bất kỳ thư mục nào bạn mở Claude | có | có |
| `tieu-luan-ptit` | tiểu luận, báo cáo **tiếng Việt** theo mẫu PTIT (bìa khung đôi, mục lục, trích dẫn [n] chuẩn Việt Nam, bộ soát) cho các môn khác | có (cần Word, `pip install pywin32`) | phần dựng cần Word qua COM nên **không chạy**; các tài liệu `references/` (định dạng, trích dẫn, viết nội dung, soát lỗi) vẫn dùng được |
| `slide-thuyet-trinh` | slide PowerPoint có hiệu ứng thật, chữ tiếng Việt chuẩn, bộ soát | có (cần PowerPoint, `pip install pywin32`) | phần dựng cần PowerPoint qua COM nên **không chạy**; tài liệu `references/` (thiết kế, kịch bản, soát lỗi) vẫn dùng được |

Tiểu luận môn PTTK HTTT viết bằng tiếng Anh: dùng bộ dựng `templates/tieu_luan/` (chạy cả Windows và Mac), không
dùng `tieu-luan-ptit`.

Hai skill sau được làm cho các bài khác (một báo cáo nhóm môn tài chính, hai bộ slide bảo vệ tháng 11/2026); tên
người trong ví dụ đã được thay bằng tên giả.
