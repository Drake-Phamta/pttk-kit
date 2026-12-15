# Bộ kit PTTK HTTT (PTIT)

Toàn bộ cách làm môn **Phân tích và thiết kế hệ thống thông tin** (PTIT), soạn từ một bài đã đi hết môn: tiểu luận
V6 tiếng Anh (141 trang), ba file Visual Paradigm (Analysis → Data Model → Design), CSDL do VP sinh, ứng dụng Java
chạy được, bộ test, kịch bản demo và câu trả lời cho ngân hàng 50 câu vấn đáp. Kèm hướng dẫn để Claude Code làm việc
với bạn đúng cách, trên cả Windows và Mac.

Trang web: **https://drake-phamta.github.io/pttk-kit/**

## Bắt đầu

Đọc [BAT_DAU_O_DAY.md](BAT_DAU_O_DAY.md). Tóm tắt:

1. Tải zip của repo (nút Code > Download ZIP, hoặc nút trên trang web), giải nén thành `D:\pttk-kit` (Windows) hoặc
   `~/pttk-kit` (Mac).
2. `python tools/cai_dat.py` (Mac: `python3`).
3. Tự chạy `python tools/giai_ma.py` trong terminal của bạn (không nhờ Claude), gõ mật khẩu gói riêng (hỏi người
   gửi kit); hoặc dùng [trang Gói riêng](https://drake-phamta.github.io/pttk-kit/giai-ma.html).
4. `git clone --depth 1 https://github.com/Drake-Phamta/abc-online-shop reference/abc-online-shop`
5. Mở Claude Code trong thư mục kit; Claude đọc [CLAUDE.md](CLAUDE.md) và bắt đầu từ đó.

## Có gì

| Thư mục | Nội dung |
|---|---|
| [CLAUDE.md](CLAUDE.md) | hướng dẫn cho Claude: luật, câu hỏi đầu tiên, bản đồ kit, cổng chất lượng |
| [playbook/](playbook/) | 12 tài liệu: lộ trình, thầy chấm gì, quy trình, sơ đồ VP, data model, thiết kế và code, viết, dựng và soát, demo và vấn đáp, máy móc, bẫy, dùng tài liệu tham khảo |
| [templates/du_an/](templates/du_an/) | khung dự án: CONTROL, DEFENSE (50 câu), VP_DEMO (5 tiêu chí), TRACEABILITY |
| [templates/tieu_luan/](templates/tieu_luan/) | bộ dựng tiểu luận (python-docx + Word), 6 chương mẫu |
| [tools/](tools/) | tạo dự án, soát PDF, văn phong, câu trùng, so hai bản, xem trang, biên dịch code VP sinh, giải mã, cài đặt, dựng trang web |
| [skills/](skills/) | skill cho Claude Code: `pttk-ptit`, `tieu-luan-ptit`, `slide-thuyet-trinh` |
| [downloads/](downloads/) | tiểu luận V6 (PDF) |
| [goi-rieng/](goi-rieng/) | gói riêng mã hoá AES-256-GCM: tài liệu môn, bài mẫu, bản Word V6, ghi chú bảo vệ, toolkit VP |

Dự án tham khảo (code, test, VP, nguồn tiểu luận): https://github.com/Drake-Phamta/abc-online-shop

Bài là của bạn: học cấu trúc, độ sâu, cách lập luận; không chép câu, sơ đồ, code
([playbook/11](playbook/11_dung_tai_lieu_tham_khao.md)).
