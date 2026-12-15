# -*- coding: utf-8 -*-
"""Kiểm tra máy và cài phần Python của bộ kit (Windows và macOS).

    python tools/cai_dat.py            kiểm, cài gói Python còn thiếu, chép skill vào ~/.claude/skills
    python tools/cai_dat.py --chi-kiem chỉ kiểm, không cài, không chép

In bảng: công cụ nào có, công cụ nào thiếu và cách cài (chi tiết ở playbook/09_may_moc.md).
Skill đã có trong ~/.claude/skills mà khác bản của kit thì bản cũ được đổi tên thành <tên>.bak-<ngày> trước khi chép.
"""
import datetime
import importlib
import os
import platform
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
ONLY_CHECK = "--chi-kiem" in sys.argv
IS_WIN = os.name == "nt"
IS_MAC = sys.platform == "darwin"
rows = []


def row(name, ok, detail, fix=""):
    rows.append((name, ok, detail, fix))


def run(cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=30, shell=IS_WIN and cmd[0] in ("mvn", "code"))
        return (r.stdout + r.stderr).strip()
    except (OSError, subprocess.TimeoutExpired):
        return None


# 1. Python
v = sys.version_info
row("Python", v >= (3, 10), f"{platform.python_version()} ({sys.executable})", "cần 3.10 trở lên (playbook/09)")

# 2. gói Python
PKGS = [("docx", "python-docx", "bộ dựng tiểu luận"), ("fitz", "pymupdf", "bộ soát PDF"), ("PIL", "pillow", "ảnh"),
        ("cryptography", "cryptography", "giải mã gói riêng bằng dòng lệnh")]
if IS_WIN:
    PKGS.append(("win32com", "pywin32", "Word qua COM khi dựng PDF"))
missing = []
for mod, pip_name, why in PKGS:
    try:
        importlib.import_module(mod)
        row(f"gói {pip_name}", True, why)
    except ImportError:
        missing.append(pip_name)
if missing and not ONLY_CHECK:
    print("Cài gói Python:", " ".join(missing))
    r = subprocess.run([sys.executable, "-m", "pip", "install", "--user", *missing])
    if r.returncode != 0:
        r = subprocess.run([sys.executable, "-m", "pip", "install", *missing])
    if r.returncode != 0 and IS_MAC:
        print("pip từ chối cài (Python của Homebrew). Tạo môi trường ảo rồi chạy lại:")
        print("  python3 -m venv .venv && source .venv/bin/activate && python tools/cai_dat.py")
    importlib.invalidate_caches()
for pip_name in missing:
    mod = next(m for m, p, _ in PKGS if p == pip_name)
    try:
        importlib.import_module(mod)
        row(f"gói {pip_name}", True, "vừa cài")
    except ImportError:
        row(f"gói {pip_name}", False, "chưa có", f"pip install {pip_name}" + (" (Mac: pip3)" if IS_MAC else ""))

# 3. công cụ ngoài
java = run(["java", "-version"])
row("Java", bool(java) and re.search(r'version "(1[7-9]|2\d)', java or "") is not None,
    (java or "không thấy").splitlines()[0], "JDK 17 Temurin (playbook/09)")
javac = run(["javac", "-version"])
row("javac", bool(javac) and "javac" in (javac or ""), (javac or "không thấy").splitlines()[0], "cài JDK (không chỉ JRE)")
mvn = run(["mvn", "-v"])
row("Maven", bool(mvn) and "Apache Maven" in (mvn or ""), (mvn or "không thấy").splitlines()[0][:70], "Maven 3.9 (playbook/09)")
git = run(["git", "--version"])
row("Git", bool(git) and "git version" in (git or ""), git or "không thấy", "git-scm.com / brew install git")
node = run(["node", "--version"])
row("Node.js (tuỳ)", bool(node) and (node or "").startswith("v"), node or "không thấy", "chỉ cần cho test trình duyệt")


def find_app(win_globs, mac_globs):
    import glob
    for g in (win_globs if IS_WIN else mac_globs):
        hits = sorted(glob.glob(g))
        if hits:
            return Path(hits[-1])
    return None


pf = os.environ.get("ProgramFiles", r"C:\Program Files")
pf86 = os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")
local = os.environ.get("LOCALAPPDATA", "")
vp = find_app([pf + r"\Visual Paradigm*", local + r"\Programs\Visual Paradigm*"], ["/Applications/Visual Paradigm*.app"])
row("Visual Paradigm", vp is not None, str(vp or "không thấy"), "visual-paradigm.com, bản dùng thử Enterprise 30 ngày")
dbb = find_app([pf + r"\DB Browser for SQLite", local + r"\Programs\DB Browser for SQLite*"],
               ["/Applications/DB Browser for SQLite.app"])
row("DB Browser for SQLite", dbb is not None, str(dbb or "không thấy"), "sqlitebrowser.org")
word = find_app([pf + r"\Microsoft Office\root\Office16\WINWORD.EXE", pf86 + r"\Microsoft Office\root\Office16\WINWORD.EXE"],
                ["/Applications/Microsoft Word.app"])
soffice = shutil.which("soffice") or (Path("/Applications/LibreOffice.app/Contents/MacOS/soffice") if IS_MAC and Path("/Applications/LibreOffice.app").exists() else None)
row("Word", word is not None, str(word or "không thấy"), "Microsoft 365; thay thế tạm: LibreOffice" + (f" (có: {soffice})" if soffice else ""))

# 4. đường dẫn của kit
kit_str = str(KIT)
bad_path = IS_WIN and (re.search(r"[^\x00-\x7f]", kit_str) or " " in kit_str)
row("Đường dẫn bộ kit", not bad_path, kit_str, "Windows: chuyển kit tới đường dẫn không dấu, không dấu cách (D:\\pttk-kit)")

# 5. gói riêng, dự án tham khảo
row("Gói riêng đã giải mã", (KIT / "private" / "MUC_LUC.md").exists(), str(KIT / "private"),
    "BAT_DAU_O_DAY.md, bước 3")
row("Dự án tham khảo", (KIT / "reference" / "abc-online-shop" / "README.md").exists(), str(KIT / "reference"),
    "git clone --depth 1 https://github.com/Drake-Phamta/abc-online-shop reference/abc-online-shop")

# 6. skill
skills_home = Path.home() / ".claude" / "skills"
if not ONLY_CHECK:
    skills_home.mkdir(parents=True, exist_ok=True)
stamp = datetime.date.today().strftime("%Y%m%d")
for sk in sorted(p for p in (KIT / "skills").iterdir() if p.is_dir()):
    dest = skills_home / sk.name
    if ONLY_CHECK:
        row(f"skill {sk.name}", dest.exists(), str(dest), "chạy lại không có --chi-kiem để chép")
        continue
    if dest.exists():
        backup = skills_home / f"{sk.name}.bak-{stamp}"
        n = 1
        while backup.exists():
            n += 1
            backup = skills_home / f"{sk.name}.bak-{stamp}-{n}"
        dest.rename(backup)
    shutil.copytree(sk, dest, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    skill_md = dest / "SKILL.md"
    text = skill_md.read_text(encoding="utf-8")
    if "{{KIT_PATH}}" in text:
        skill_md.write_text(text.replace("{{KIT_PATH}}", kit_str), encoding="utf-8")
    row(f"skill {sk.name}", True, f"đã chép vào {dest}")

# bảng kết quả
print()
print(f"Bộ kit: {KIT}")
print(f"Hệ điều hành: {platform.system()} {platform.release()}")
print()
w = max(len(r[0]) for r in rows)
for name, ok, detail, fix in rows:
    print(f"{'OK   ' if ok else 'THIẾU'}  {name.ljust(w)}  {detail}")
    if not ok and fix:
        print(f"{'':7}{'':{w}}  -> {fix}")
print()
lack = [r[0] for r in rows if not r[1]]
print("Thiếu:", ", ".join(lack) if lack else "không thiếu gì")
