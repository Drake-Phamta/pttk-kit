# -*- coding: utf-8 -*-
"""Giải mã gói riêng của bộ kit vào thư mục private/.

    python tools/giai_ma.py                      giải mã mọi file goi-rieng/*.enc
    python tools/giai_ma.py goi-rieng/abc.enc    chỉ một file

Hỏi mật khẩu (không hiện khi gõ), nên sinh viên tự chạy trong cửa sổ PowerShell hoặc Terminal của mình; Claude Code
không gõ mật khẩu hộ được (script dừng và báo nếu không có ai gõ). Mỗi file .enc là một file zip đã mã hoá
AES-256-GCM, khoá lấy từ mật khẩu bằng PBKDF2-SHA256 400 000 vòng (giống trang giai-ma.html chạy trong trình duyệt).
Zip được giải mã trong bộ nhớ rồi giải nén thẳng vào private/ (ghi đè file cùng tên); không ghi file zip ra đĩa.
Cần: pip install cryptography (Mac: pip3). Không muốn cài: dùng trang Gói riêng trên web của kit.
"""
import getpass
import hashlib
import io
import os
import sys
import zipfile
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except AttributeError:
    pass

KIT = Path(__file__).resolve().parent.parent
MAGIC = b"ABCENC01"


def decrypt(blob, password):
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    if blob[:8] != MAGIC:
        raise ValueError("không phải file của bộ kit (thiếu đầu ABCENC01)")
    salt, iv, data = blob[8:24], blob[24:36], blob[36:]
    key = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 400000, 32)
    return AESGCM(key).decrypt(iv, data, None)


def co_nguoi_go():
    """True khi có người gõ được mật khẩu: stdin là bàn phím thật (cửa sổ PowerShell, Terminal).

    Windows: thiết bị NUL cũng báo isatty() là True, còn getpass đọc thẳng console nên treo khi chạy qua Claude Code;
    vì vậy hỏi Windows xem stdin có đúng là console không (GetConsoleMode).
    """
    if os.name == "nt":
        import ctypes
        import msvcrt
        from ctypes import wintypes
        try:
            handle = msvcrt.get_osfhandle(sys.stdin.fileno())
        except (OSError, ValueError, AttributeError):
            return False
        k32 = ctypes.WinDLL("kernel32", use_last_error=True)
        k32.GetConsoleMode.argtypes = [wintypes.HANDLE, ctypes.POINTER(wintypes.DWORD)]
        k32.GetConsoleMode.restype = wintypes.BOOL
        mode = wintypes.DWORD()
        return bool(k32.GetConsoleMode(handle, ctypes.byref(mode)))
    try:
        return sys.stdin is not None and sys.stdin.isatty()
    except (OSError, ValueError):
        return False


def main():
    try:
        import cryptography  # noqa: F401
    except ImportError:
        print("Thiếu thư viện: chạy  pip install cryptography  (Mac: pip3 install cryptography), rồi chạy lại.")
        print("Hoặc mở trang Gói riêng của bộ kit trong trình duyệt và tải bản đã giải mã.")
        return 1
    files = [Path(a) for a in sys.argv[1:]] or sorted((KIT / "goi-rieng").glob("*.enc"))
    if not files:
        print("Không thấy file .enc trong goi-rieng/")
        return 1
    password = os.environ.get("PTTK_MAT_KHAU")
    if not password:
        if not co_nguoi_go():
            print("Lệnh này cần bạn tự gõ mật khẩu. Mở PowerShell (Mac: Terminal), vào thư mục kit, chạy lại:")
            print("    python tools/giai_ma.py        (Mac: python3 tools/giai_ma.py)")
            print("Claude Code không gõ mật khẩu hộ được. Cách khác: trang Gói riêng (giai-ma.html) trên web của kit.")
            return 2
        password = getpass.getpass("Mật khẩu gói riêng (gõ không hiện chữ, xong bấm Enter): ")
    out = KIT / "private"
    out.mkdir(exist_ok=True)
    for f in files:
        print(f"{f.name}: đang giải mã ({f.stat().st_size / 1e6:.1f} MB)...")
        try:
            plain = decrypt(f.read_bytes(), password)
        except Exception:
            print("  sai mật khẩu hoặc file hỏng")
            return 1
        with zipfile.ZipFile(io.BytesIO(plain)) as z:
            names = z.namelist()
            for n in names:
                target = (out / n).resolve()
                if not str(target).startswith(str(out.resolve())):
                    raise ValueError(f"đường dẫn lạ trong zip: {n}")
            z.extractall(out)
        print(f"  xong: {len(names)} mục vào {out}")
    print("Mở private/MUC_LUC.md để xem có gì.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
