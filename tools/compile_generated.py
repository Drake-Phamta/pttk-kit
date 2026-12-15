# -*- coding: utf-8 -*-
"""Code Visual Paradigm sinh ra (Instant Generator) có biên dịch và chạy được không?

    python tools/compile_generated.py <thư mục code VP sinh>

Chép thư mục đó sang một thư mục tạm, biên dịch bằng javac hai lần: lần đầu đúng như VP viết; lần hai sau khi sửa các
lỗi cú pháp hay gặp trong bản sao (để xem còn thiếu gì nữa). Đếm thân method: bao nhiêu chỉ ném
UnsupportedOperationException, bao nhiêu là getter. Thư mục gốc không bị sửa. Kết quả là số liệu cho câu thầy hỏi
"code sinh ra từ VP hiện tại chạy chưa" (playbook/05, mục 6).

Cần JDK 17: JAVA_HOME, hoặc javac trên PATH (Mac: /usr/libexec/java_home -v 17 cũng được dò). Luôn thoát với mã 0.
Gốc: tests/compile_generated.py của dự án tham khảo (bài V6: 80 file, 5 lỗi cú pháp ở 4 file; sửa xong còn 227 lỗi,
226 "cannot find symbol"; mọi thân method trừ 3 getter ném UnsupportedOperationException).
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")   # tiếng Việt in được cả khi chuyển hướng ra file
except AttributeError:
    pass


def javac():
    names = []
    home = os.environ.get("JAVA_HOME")
    if home:
        names += [Path(home) / "bin" / "javac.exe", Path(home) / "bin" / "javac"]
    found = shutil.which("javac")
    if found:
        names.append(Path(found))
    if sys.platform == "darwin":
        try:
            jh = subprocess.run(["/usr/libexec/java_home", "-v", "17"], capture_output=True, text=True).stdout.strip()
            if jh:
                names.append(Path(jh) / "bin" / "javac")
        except OSError:
            pass
    for base in (Path(os.environ.get("ProgramFiles", "C:/Program Files")) / "Eclipse Adoptium",):
        names += sorted(base.glob("jdk-17*/bin/javac.exe"), reverse=True)
    return next((str(n) for n in names if n.is_file()), None)

def compile_all(exe, src, out):
    files = [str(p.relative_to(src)) for p in sorted(src.rglob("*.java"))]
    r = subprocess.run([exe, "-encoding", "UTF-8", "-nowarn", "-Xmaxerrs", "5000", "-d", str(out)] + files,
                       cwd=src, capture_output=True, text=True, encoding="utf-8", errors="replace")
    text = r.stdout + r.stderr
    errors = re.findall(r"^(.+?\.java):(\d+): error: (.+)$", text, re.M)
    missing = Counter(re.findall(r"symbol:\s+class (\w+)", text))
    return files, errors, missing


def bodies(src):
    kinds = Counter()
    for f in src.rglob("*.java"):
        text = f.read_text(encoding="utf-8")
        for m in re.finditer(r"^\t[^\n;{]*\(([^)]*)\)\s*\{(.*?)^\t\}", text, re.M | re.S):
            body = m.group(2).strip()
            if body == "throw new UnsupportedOperationException();":
                kinds["throw UnsupportedOperationException"] += 1
            elif re.fullmatch(r"return this\._\w+;", body):
                kinds["getters that return their field"] += 1
            else:
                kinds["other bodies"] += 1
        kinds["abstract"] += len(re.findall(r"^\t[^\n]*\babstract\b[^\n]*\);", text, re.M))
    return kinds


def correct_syntax(src):
    """The three corrections that let javac read every file: what the generator wrote, and what Java needs."""
    notes = []
    for f in src.rglob("*.java"):
        text = f.read_text(encoding="utf-8")
        new = re.sub(r"^import \w+\.\.\.;\n", "", text, flags=re.M)          # varargs Role... written as an import
        new = new.replace("List<_>", "List<?>")                              # wildcard written as _
        new = re.sub(r"(public enum \w+ \{)(\s*\n\s*public )", r"\1;\2", new)  # enum body without constants
        if new != text:
            f.write_text(new, encoding="utf-8")
            notes.append(f.name)
    return notes


def main():
    if len(sys.argv) < 2 or not Path(sys.argv[1]).is_dir():
        print(__doc__)
        return 0
    gen = Path(sys.argv[1]).resolve()
    exe = javac()
    if not exe:
        print("không thấy javac: cài JDK 17 và đặt JAVA_HOME (playbook/09)")
        return 0
    tmp = Path(tempfile.mkdtemp(prefix="vpgen_compile_"))
    try:
        src, out = tmp / "src", tmp / "classes"
        shutil.copytree(gen, src)
        out.mkdir()
        files, errors, _ = compile_all(exe, src, out)
        if not files:
            print("thư mục không có file .java")
            return 0
        kinds = bodies(src)
        version = subprocess.run([exe, "-version"], capture_output=True, text=True)
        version = (version.stdout + version.stderr).strip() or "javac"
        print(f"{len(files)} file VP sinh, biên dịch bằng {version}")
        print(f"đúng như VP sinh: {len(errors)} lỗi cú pháp ở {len({e[0] for e in errors})} file")
        short = {"as of release 9, '_' is a keyword, and may not be used as an identifier": "'_' là từ khoá",
                 "enum constant expected here": "thiếu hằng enum"}
        for path, line, msg in errors[:30]:
            source = (src / path).read_text(encoding="utf-8").splitlines()[int(line) - 1].strip()
            print(f"  {Path(path).name}:{line} {source} ({short.get(msg, msg)})")
        fixed = correct_syntax(src)
        _, errors2, missing = compile_all(exe, src, out)
        cannot = sum(1 for e in errors2 if e[2].startswith("cannot find symbol"))
        print(f"sau khi sửa các lỗi đó trong {len(fixed)} file của bản sao: {len(errors2)} lỗi, {cannot} là \"cannot find symbol\"")
        if missing:
            print("  thiếu nhiều nhất: " + ", ".join(f"{n} {c}" for n, c in missing.most_common(6)))
        total = sum(v for k, v in kinds.items())
        print(f"method: {total} = " + " + ".join(f"{v} {k}" for k, v in kinds.most_common() if v))
        imports = Counter()
        for f in src.rglob("*.java"):
            for m in re.finditer(r"^import ([\w.]+);", f.read_text(encoding="utf-8"), re.M):
                if m.group(1).startswith("java."):
                    imports[m.group(1)] += 1
        print("import thư viện Java trong code sinh: " + (", ".join(sorted(imports)) or "không có"))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
