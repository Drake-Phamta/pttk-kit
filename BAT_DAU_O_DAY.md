# Bắt đầu ở đây

Bộ kit này gói lại toàn bộ cách làm môn **Phân tích và thiết kế hệ thống thông tin** (PTIT) từ một bài đã đi hết
môn: tiểu luận V6 (141 trang), ba file Visual Paradigm, CSDL sinh từ VP, ứng dụng chạy được, bộ test, kịch bản demo
và câu trả lời cho ngân hàng 50 câu vấn đáp. Nó có hai phần:

1. **Làm sản phẩm tốt nhất**: quy trình, chuẩn sơ đồ, cách viết, bộ dựng tiểu luận, các script soát lỗi.
2. **Qua buổi demo và vấn đáp**: thầy chấm gì, kịch bản 5 tiêu chí, thao tác VP trước mặt thầy, thi thử với Claude.

> Buổi demo hoặc vấn đáp của bạn còn **dưới 3 ngày**? Làm bước 1 đến 5 bên dưới (khoảng 30 phút), rồi nói với Claude:
> "Tôi đi lộ trình C". Lộ trình C ở `playbook/00_lo_trinh.md`.

## Bước 1. Tải bộ kit

- Trên trang của kit (https://drake-phamta.github.io/pttk-kit/) bấm **Tải trọn bộ kit (.zip)** (khoảng 56 MB, có
  cả tiểu luận V6 và gói riêng đã mã hoá), giải nén. Thư mục giải nén ra tên `pttk-kit-main`: đổi tên thành
  `pttk-kit`.
  - Windows: đặt thành `D:\pttk-kit` (đường dẫn **không dấu tiếng Việt, không dấu cách**, nếu không Maven và
    PowerShell sẽ lỗi).
  - Mac: đặt thành `~/pttk-kit` (thư mục nhà của bạn).
- Hoặc, nếu có Git: `git clone https://github.com/Drake-Phamta/pttk-kit.git D:\pttk-kit` (Mac: `~/pttk-kit`).

## Bước 2. Cài công cụ

1. Cài Python 3.10 trở lên.
   - Windows: python.org, khi cài tick **Add python.exe to PATH**.
   - Mac: `brew install python` (cài Homebrew ở brew.sh nếu chưa có), hoặc bản cài của python.org.
2. Mở terminal trong thư mục kit và chạy:
   - Windows (PowerShell): `python tools\cai_dat.py`
   - Mac (Terminal): `python3 tools/cai_dat.py`

   Script kiểm tra và cài các gói Python cần cho bộ dựng và bộ soát, chép ba skill vào `~/.claude/skills`, rồi in
   bảng những gì còn thiếu (Java 17, Maven, Visual Paradigm, DB Browser for SQLite, Word). Cài phần còn thiếu theo
   `playbook/09_may_moc.md`.

## Bước 3. Giải mã gói riêng

Gói riêng chứa những thứ không được để công khai: ngân hàng 50 câu vấn đáp, tài liệu môn của thầy, bài mẫu thầy chỉ
định, bản Word của tiểu luận V6, ghi chú bảo vệ, kịch bản thao tác VP, nhật ký dự án, toolkit tự động hoá VP.

Mật khẩu: hỏi người gửi kit cho bạn. Hai cách, chọn một:

1. **Dòng lệnh (nên dùng)**: **bạn tự chạy** trong cửa sổ PowerShell (Mac: Terminal) mở ở thư mục kit:
   `python tools/giai_ma.py` (Mac: `python3`), gõ mật khẩu (không hiện chữ khi gõ), Enter. Script giải mã hai file
   trong `goi-rieng/` và giải nén thẳng vào `private/`. Cần gói `cryptography`, bước 2 đã cài. Đừng nhờ Claude chạy
   lệnh này và đừng dán mật khẩu vào khung chat: Claude không gõ mật khẩu hộ được, còn mật khẩu dán vào chat sẽ nằm
   lại trong lịch sử phiên.
2. **Trình duyệt**: mở trang **Gói riêng** (https://drake-phamta.github.io/pttk-kit/giai-ma.html), nhập mật khẩu,
   tải hai file zip, giải nén **vào thư mục `private/` của kit** theo hướng dẫn trên trang (Windows: Extract All;
   Mac: lệnh `unzip`).

Kết quả đúng: có file `private/MUC_LUC.md`; mở file đó để biết gói riêng có gì.

Không đưa `private/` lên GitHub hay gửi cho người khác. File `.gitignore` của kit đã loại nó.

## Bước 4. Lấy dự án tham khảo (nên làm)

```
git clone --depth 1 https://github.com/Drake-Phamta/abc-online-shop reference/abc-online-shop
```

Claude sẽ đọc code, test, 3 file VP và nguồn tiểu luận trong đó để học cách làm (không chép, xem `playbook/11`).
Không có Git thì tải zip ở trang GitHub đó (Code > Download ZIP) và giải nén vào `reference/abc-online-shop`.

## Bước 5. Mở Claude Code trong thư mục kit

```
cd D:\pttk-kit        (Mac: cd ~/pttk-kit)
claude
```

Dán câu đầu tiên:

> Đọc CLAUDE.md và playbook/00_lo_trinh.md. Hỏi tôi các câu ở mục 2 của CLAUDE.md, rồi lập kế hoạch theo lộ trình
> hợp với thời gian tôi còn. Dự án của tôi đặt ở du_an/.

Claude sẽ tạo khung dự án `du_an/` bằng `tools/tao_du_an.py` (thư mục, nhật ký `CONTROL.md`, mẫu ghi chú bảo vệ,
bộ dựng tiểu luận). Bài cũ của bạn (PDF, Word, file VP, code) chép vào `du_an/Luu_tru/` theo hướng dẫn Claude đưa,
hoặc đưa đường dẫn cho Claude.

## Những việc chỉ bạn làm được

- **Vẽ sơ đồ trong Visual Paradigm bằng tay mình.** Claude chỉ từng bước và soát ảnh. Thầy bảo thao tác trực tiếp
  trên VP; người soạn kit từng bị thầy nghi "không tự làm".
- **Tập ba thao tác VP** tới mức làm trơn tru: *Synchronize to Entity Relationship Diagram*, *Generate Database*,
  *Instant Generator* (`playbook/04`, `playbook/05`).
- **Đọc và hiểu từng câu của bài mình.** Câu nào không giải thích được thì sửa cho tới khi giải thích được.
- **Tập trả lời thành tiếng** với Claude đóng vai thầy (`playbook/08_demo_va_van_dap.md`, mục 6).

## Ba câu gần như chắc chắn gặp

1. "Biểu đồ lớp phân tích có kế thừa không? Data model sinh từ đâu?" (mở VP, chỉ mũi tên tam giác rỗng, làm
   Synchronize trên file tập dượt).
2. "Code sinh ra từ Visual Paradigm hiện tại chạy chưa?" (câu trả lời trung thực có số liệu, `playbook/05`, mục 6).
3. "Bài có gì mới? Có gì ấn tượng?" (bảng thay đổi có lý do; ba điểm bạn tự hào nhất, mỗi điểm có thứ để mở ra xem).

## Cấu trúc thư mục

```
pttk-kit/
  CLAUDE.md               hướng dẫn cho Claude (tự nạp khi mở Claude Code ở đây)
  BAT_DAU_O_DAY.md        file này
  playbook/               12 tài liệu: lộ trình, thầy chấm gì, quy trình, VP, data model, thiết kế và code,
                          viết, dựng và soát, demo và vấn đáp, máy móc, bẫy, dùng tài liệu tham khảo
  templates/du_an/        khung dự án của bạn (CONTROL, DEFENSE, VP_DEMO, TRACEABILITY mẫu)
  templates/tieu_luan/    bộ dựng tiểu luận Word/PDF theo mẫu bài V6, 6 chương mẫu
  tools/                  tạo dự án, soát, giải mã, cài đặt; chạy được trên Windows và Mac
  skills/                 ba skill cho Claude Code
  downloads/              tiểu luận V6 (tieu_luan_V6_tham_khao.pdf)
  goi-rieng/              gói riêng đã mã hoá (hai file .enc)
  index.html, giai-ma.html, doc/, assets/   trang web của kit (doc/ dựng bằng tools/dung_web.py)
  private/                gói riêng sau khi giải mã (không lên GitHub)
  reference/              dự án tham khảo (tự clone)
  du_an/                  dự án của bạn
```
