# 09. Máy móc: Windows và Mac

`python tools/cai_dat.py` (Mac: `python3`) kiểm và in bảng những gì còn thiếu. Bảng dưới là cách cài từng thứ.

## 1. Danh sách công cụ

| Công cụ | Dùng để | Bắt buộc |
|---|---|---|
| Visual Paradigm 18 (bản dùng thử Enterprise 30 ngày) | mọi sơ đồ; Synchronize, Generate Database, Instant Generator | có |
| JDK 17 (Eclipse Temurin) | code Java, biên dịch code VP sinh | có nếu code bằng Java |
| Maven 3.9 | build, test | có nếu dùng Maven |
| Python 3.10 trở lên | bộ dựng tiểu luận, bộ soát, script kiểm | có |
| Word (Microsoft 365) | cập nhật mục lục, xuất PDF | nên có (thay thế: LibreOffice, xem `playbook/07`) |
| DB Browser for SQLite | mở CSDL sinh từ DDL của VP trước mặt thầy | nên có |
| VS Code (+ Extension Pack for Java) | đọc, sửa code, mở nhanh file:dòng khi thầy hỏi | nên có |
| Git | lưu lịch sử dự án, clone dự án tham khảo | nên có |
| Node.js 20 trở lên | chỉ khi viết test trình duyệt bằng Playwright | tuỳ |
| Claude Code | làm việc với bộ kit | có |

## 2. Windows

1. **Visual Paradigm**: tải bộ cài Windows 64-bit ở visual-paradigm.com (Download). Lần mở đầu: hộp *Default Client
   Configuration* bấm Skip; màn hình giấy phép chọn **Evaluate** (bản Enterprise 30 ngày; lần cài của bài V6 không phải
   nhập email). Hộp **What's New** hiện mỗi lần mở: bấm X, chọn No.
2. **JDK 17**: adoptium.net, bộ cài MSI Temurin 17; khi cài bật mục *Set JAVA_HOME*. Hoặc
   `winget install EclipseAdoptium.Temurin.17.JDK`. Kiểm: `java -version`, `javac -version`.
3. **Maven**: tải zip ở maven.apache.org, giải nén vào `C:\tools\maven`, thêm `C:\tools\maven\bin` vào PATH (Start →
   "Edit the system environment variables" → Environment Variables). Kiểm: `mvn -v`.
4. **Python**: python.org, tick **Add python.exe to PATH**. Kiểm: `python --version`.
5. **Git**: git-scm.com. **VS Code**: code.visualstudio.com. **DB Browser for SQLite**: sqlitebrowser.org.
6. **Word**: Microsoft 365 (nhiều trường cấp qua email sinh viên). Bộ dựng cần thêm `pip install pywin32`.

Bẫy riêng của Windows:
- Đặt dự án ở đường dẫn **không dấu tiếng Việt, không dấu cách** (`D:\pttk-kit\du_an`). Maven và PowerShell 5.1 hỏng
  với đường dẫn có dấu; nếu buộc phải dùng, thêm `app/.mvn/jvm.config` chứa `-Dfile.encoding=UTF-8`.
- PowerShell 5.1 đọc file `.ps1` không có BOM theo bảng mã ANSI: đừng viết cứng đường dẫn có dấu trong script.
- Lệnh `java`/`javap` nhận tham số theo code page của máy: dùng đường dẫn tương đối và đứng đúng thư mục.
- Terminal in chữ tiếng Việt lỗi: đặt `PYTHONIOENCODING=utf-8` (PowerShell: `$env:PYTHONIOENCODING="utf-8"`).

## 3. macOS

1. **Homebrew** (brew.sh), rồi:
   ```
   brew install python git maven
   brew install --cask temurin@17 visual-paradigm db-browser-for-sqlite visual-studio-code
   ```
   (Visual Paradigm cũng có bộ cài .dmg trên trang chủ. Lần mở đầu macOS có thể chặn: chuột phải ứng dụng → Open.)
2. **JAVA_HOME**: thêm vào `~/.zshrc`: `export JAVA_HOME=$(/usr/libexec/java_home -v 17)`, mở terminal mới, kiểm
   `java -version`, `mvn -v`.
3. **Python**: dùng `python3`, `pip3`. Nếu pip báo "externally-managed-environment" (Python của Homebrew): tạo môi
   trường ảo trong thư mục kit: `python3 -m venv .venv && source .venv/bin/activate`, rồi chạy lại
   `python tools/cai_dat.py`. Từ đó, mỗi terminal mới phải chạy `cd ~/pttk-kit && source .venv/bin/activate` trước
   khi dùng script của kit; Claude Code thì gọi thẳng `.venv/bin/python tools/<script>.py`. (`.venv/` đã nằm trong
   `.gitignore` của kit.)
4. **Word cho Mac** (Microsoft 365). Lần đầu script mở file, Word có thể hỏi quyền truy cập thư mục: cho phép.
   Không có Word: `brew install --cask libreoffice`.
5. **VP trên Mac**: menu giống Windows; lối tắt dùng Cmd. Thư mục dữ liệu VP: `~/Library/Application Support/VisualParadigm`.
   Thư mục plugin (chỉ khi tự động hoá): trong VP, Help → Install Plugin, chọn cách chép tay và bấm *Copy Path* để
   biết đúng đường dẫn.

Phần đã thử trên Mac: chưa có (bộ kit được làm và kiểm trên Windows 11). Lệnh cài ở trên là lệnh Homebrew chuẩn; gặp
lỗi thì gửi nguyên văn thông báo cho Claude.

## 4. Chuẩn bị máy trước buổi demo hoặc vấn đáp

Hôm trước:
- [ ] **Hoãn cập nhật hệ điều hành**. Windows: Settings → Windows Update → Pause updates (1 tuần). Mac: System
      Settings → General → Software Update, tắt tự cài, và không bấm cập nhật trước buổi thi.
- [ ] Mở VP một lần: qua các hộp thoại, xem còn bao nhiêu ngày dùng thử. Đóng VP đúng cách (để không còn khoá
      workspace).
- [ ] Chạy app với dữ liệu mới; chạy test; chạy `tools/compile_generated.py`; mở CSDL bằng DB Browser rồi đóng.
- [ ] Tập kịch bản 5 tiêu chí một lượt trên file tập dượt.
- [ ] Sao lưu cả dự án sang USB hoặc ổ đám mây.
- [ ] Sạc pin; mang sạc; Mac mang đầu chuyển USB-C sang HDMI.

Trước giờ vào phòng:
- [ ] Tắt thông báo (Windows: Focus / Do not disturb; Mac: Focus → Do Not Disturb), tắt ứng dụng chat.
- [ ] Mở sẵn mọi thứ theo `playbook/08`, mục 2. Chỉ một cửa sổ VP.
- [ ] Màn hình: cỡ chữ đủ lớn; thử phóng to VP.
