# -*- coding: utf-8 -*-
"""Tạo khung dự án của sinh viên từ templates/du_an và templates/tieu_luan.

    python tools/tao_du_an.py                      tạo du_an/ trong thư mục kit
    python tools/tao_du_an.py D:\\pttk-kit\\du_an    (Windows) hoặc ~/pttk-kit/du_an (Mac)
    thêm --git để git init và commit đầu tiên

Không bao giờ ghi đè: file đã có thì giữ nguyên, nên chạy lại để bổ sung phần thiếu vẫn an toàn.
"""
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except AttributeError:
    pass

KIT = Path(__file__).resolve().parent.parent
TPL = KIT / "templates" / "du_an"
ESSAY = KIT / "templates" / "tieu_luan"

DIRS = ["De_bai", "vp/png", "app", "db", "tests", "docs/evidence", "Anh_bieu_do", "Bai_nop", "Luu_tru"]  # Nguon/ do bước chép tạo
FILES = [  # (mẫu, đích trong dự án)
    ("CONTROL.md", "CONTROL.md"),
    ("DEFENSE.md", "docs/DEFENSE.md"),
    ("VP_DEMO.md", "docs/VP_DEMO.md"),
    ("TRACEABILITY.md", "docs/TRACEABILITY.md"),
    ("README_du_an.md", "README.md"),
    ("gitignore.txt", ".gitignore"),
]
SKIP = {"__pycache__", "_build"}

made, kept = [], []


def copy_new(src: Path, dst: Path):
    if dst.exists():
        kept.append(dst)
        return
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)
    made.append(dst)


def copy_tree_new(src: Path, dst: Path):
    for p in sorted(src.rglob("*")):
        rel = p.relative_to(src)
        if any(part in SKIP for part in rel.parts) or p.suffix == ".pyc":
            continue
        if p.is_file():
            copy_new(p, dst / rel)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    dest = Path(os.path.expanduser(args[0])).resolve() if args else KIT / "du_an"

    if not TPL.is_dir() or not ESSAY.is_dir():
        print(f"Không thấy {TPL} hoặc {ESSAY}: chạy script từ bộ kit đầy đủ.")
        return 1
    if dest == KIT or KIT / "templates" in [dest, *dest.parents]:
        print(f"Không tạo dự án ở {dest}: chọn thư mục khác (ví dụ {KIT / 'du_an'}).")
        return 1

    bad = re.search(r"[^\x00-\x7f]", str(dest)) or " " in str(dest)
    if bad:
        print(f"CẢNH BÁO: đường dẫn {dest} có dấu tiếng Việt hoặc dấu cách.")
        if os.name == "nt":
            print("Trên Windows, Maven và PowerShell 5.1 hỏng với đường dẫn như vậy. Nên dùng ví dụ D:\\pttk-kit\\du_an.")
        else:
            print("Maven có thể lỗi với đường dẫn như vậy. Nên dùng ví dụ ~/pttk-kit/du_an.")
        if sys.stdin.isatty() and input("Vẫn tạo ở đây? (y/N) ").strip().lower() != "y":
            return 1

    dest.mkdir(parents=True, exist_ok=True)
    for d in DIRS:
        p = dest / d
        p.mkdir(parents=True, exist_ok=True)
        keep = p / ".gitkeep"
        if not any(p.iterdir()):
            keep.touch()
    for src, dst in FILES:
        copy_new(TPL / src, dest / dst)
    copy_tree_new(ESSAY, dest / "Nguon")
    hint = dest / "Nguon" / "kit_path.txt"
    if not hint.exists():
        hint.write_text(str(KIT), encoding="utf-8")
        made.append(hint)

    print(f"Dự án: {dest}")
    print(f"  tạo mới {len(made)} file, giữ nguyên {len(kept)} file đã có")
    for p in kept:
        print(f"  giữ nguyên: {p.relative_to(dest)}")

    if "--git" in sys.argv:
        git = shutil.which("git")
        if not git:
            print("Không thấy git: cài git rồi chạy lại với --git.")
        elif (dest / ".git").exists():
            print("Đã có .git: bỏ qua git init.")
        else:
            subprocess.run([git, "init", "-q"], cwd=dest, check=False)
            email = subprocess.run([git, "config", "user.email"], cwd=dest, capture_output=True, text=True).stdout
            if not email.strip():
                print("git init xong. Chưa đặt tên và email cho git, nên chưa commit:")
                print('  git config --global user.name "Tên bạn"')
                print('  git config --global user.email "email@example.com"')
            else:
                subprocess.run([git, "add", "-A"], cwd=dest, check=False)
                subprocess.run([git, "commit", "-q", "-m", "Project skeleton from pttk-kit"], cwd=dest, check=False)
                print("git init và commit đầu tiên xong.")

    py = "python" if os.name == "nt" else "python3"
    print()
    print("Tiếp theo:")
    print(f"  1. Sửa {dest / 'Nguon' / 'config.py'} (tên, mã sinh viên, lớp, nhóm, tên file nộp).")
    print(f"  2. Thử dựng bài khung: {py} \"{dest / 'Nguon' / 'make.py'}\"")
    print(f"  3. Claude điền {dest / 'CONTROL.md'} mục 1 bằng các câu trả lời của bạn.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
