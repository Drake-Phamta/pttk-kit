# -*- coding: utf-8 -*-
"""Dựng tiểu luận: .docx (python-docx) → Word cập nhật mục lục và xuất PDF → soát → chép vào Bai_nop/.

    python Nguon/make.py                    Windows: tự động hết (Word chạy ẩn qua PowerShell COM)
    python3 Nguon/make.py                   Mac: dựng .docx, mở Word, bạn làm 2 thao tác (script in hướng dẫn)
    python3 Nguon/make.py --libreoffice     không có Word: xuất PDF bằng LibreOffice để xem thử (mục lục có thể sai số trang)
    tuỳ chọn: --root <thư mục dự án> (mặc định: thư mục cha của file này), --khong-chep (không chép vào Bai_nop)

Tên file lấy từ config.py (META["file_name"]). Bản trong Bai_nop/ (nếu có) được chép sang Luu_tru/<ngày giờ>/ trước
khi ghi đè. File .docx ra không được đang mở trong Word.
"""
import datetime
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)
except AttributeError:
    pass

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from config import META  # noqa: E402

args = sys.argv[1:]
ROOT = Path(args[args.index("--root") + 1]).resolve() if "--root" in args else HERE.parent
NAME = META.get("file_name", "essay")
IS_WIN, IS_MAC = os.name == "nt", sys.platform == "darwin"


def build_dir():
    # Word qua COM ổn định hơn với đường dẫn ASCII: dựng trong thư mục tạm, rồi chép về
    if IS_WIN:
        base = Path(tempfile.gettempdir())
        if re.search(r"[^\x00-\x7f]", str(base)):
            base = Path("C:/pttk_build_tmp")
        d = base / "pttk_build"
    else:
        d = ROOT / "_build"
    d.mkdir(parents=True, exist_ok=True)
    return d


WORD_PS = r"""
$ErrorActionPreference = 'Stop'
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {
    $doc = $word.Documents.Open($env:PTTK_DOCX, $false, $false, $false)
    if ($doc.TablesOfContents.Count -ge 1) { $doc.TablesOfContents.Item(1).Update() }
    $doc.Save()
    try { $doc.ExportAsFixedFormat2($env:PTTK_PDF, 17, $false, 0, 0, 1, 1, 0, $true, $true, 1, $true, $true, $false, $true); 'pdf: full image quality' }
    catch { $doc.ExportAsFixedFormat($env:PTTK_PDF, 17, $false, 0, 0, 1, 1, 0, $true, $true, 1); 'pdf: standard export' }
    'pages: ' + $doc.ComputeStatistics(2)
    $doc.Close($false)
} catch { 'WORD ERROR: ' + $_ } finally { $word.Quit() }
"""


def word_windows(docx, pdf):
    env = dict(os.environ, PTTK_DOCX=str(docx), PTTK_PDF=str(pdf))
    try:
        r = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", WORD_PS], env=env,
                           capture_output=True, text=True, timeout=300)
        print((r.stdout + r.stderr).strip())
        return "pages:" in r.stdout
    except subprocess.TimeoutExpired:
        print("Word không trả lời sau 5 phút: mở Task Manager, dừng WINWORD.EXE do script mở, rồi chạy lại")
        return False


def word_mac(docx, pdf):
    if not Path("/Applications/Microsoft Word.app").exists():
        print("Không thấy Microsoft Word. Chạy lại với --libreoffice để xem thử, hoặc cài Word.")
        return False
    subprocess.run(["open", "-a", "Microsoft Word", str(docx)])
    print()
    print("Word đã mở file. Làm hai việc (chưa thử trên Mac; nếu Word hỏi quyền truy cập thư mục thì cho phép):")
    print("  1. Bấm vào mục lục → chuột phải → Update Field → Update entire table → OK.")
    print(f"  2. File → Save As → File Format: PDF → lưu tên {pdf.name} vào thư mục {pdf.parent} → Export/Save.")
    print("Xong thì đóng file trong Word, quay lại đây và bấm Enter.")
    input()
    return pdf.exists() and pdf.stat().st_mtime > docx.stat().st_mtime - 5


def libreoffice(docx, pdf):
    soffice = shutil.which("soffice") or "/Applications/LibreOffice.app/Contents/MacOS/soffice"
    if not Path(soffice).exists() and not shutil.which("soffice"):
        print("Không thấy LibreOffice (soffice).")
        return False
    r = subprocess.run([soffice, "--headless", "--convert-to", "pdf", "--outdir", str(pdf.parent), str(docx)],
                       capture_output=True, text=True, timeout=300)
    print((r.stdout + r.stderr).strip())
    print("Lưu ý: LibreOffice không cập nhật số trang trong mục lục; bản nộp nên xuất bằng Word.")
    return pdf.exists()


def kit_tool(name):
    # tools/ của kit: theo kit_path.txt (tools/tao_du_an.py ghi), hoặc ở một thư mục cha
    roots = [HERE, *HERE.parents]
    hint = HERE / "kit_path.txt"
    if hint.exists():
        roots.insert(0, Path(hint.read_text(encoding="utf-8").strip()))
    for d in roots:
        t = d / "tools" / name
        if t.exists():
            return t
    return None


def main():
    if HERE.parent.name == "templates" and "--root" not in args:
        print("Đây là bản mẫu trong kit, không dựng ở đây (sẽ tạo Bai_nop/, Luu_tru/ trong kit).")
        print("Tạo dự án trước: python tools/tao_du_an.py, rồi chạy du_an/Nguon/make.py (hoặc thêm --root <thư mục dự án>).")
        return 1
    out = build_dir()
    docx, pdf = out / f"{NAME}.docx", out / f"{NAME}.pdf"
    started = time.time()
    r = subprocess.run([sys.executable, str(HERE / "build_essay.py"), str(ROOT), str(docx)])
    if r.returncode != 0:
        print("DỰNG .docx LỖI (xem thông báo ở trên)")
        return 1
    if "--libreoffice" in args:
        ok = libreoffice(docx, pdf)
    elif IS_WIN:
        ok = word_windows(docx, pdf)
    elif IS_MAC:
        ok = word_mac(docx, pdf)
    else:
        ok = libreoffice(docx, pdf)
    if not ok or not pdf.exists() or pdf.stat().st_mtime < started - 5:
        print(f"CHƯA CÓ PDF MỚI. File .docx ở {docx}")
        return 1
    if pdf.read_bytes()[:5] != b"%PDF-":
        print("PDF hỏng (không bắt đầu bằng %PDF-)")
        return 1
    for tool in ("soat_pdf.py", "trang_trong.py"):
        t = kit_tool(tool)
        if t:
            print(f"\n===== {tool}")
            subprocess.run([sys.executable, str(t), str(pdf)])
        else:
            print(f"\n(không thấy tools/{tool} của kit: ghi đường dẫn thư mục kit vào {HERE / 'kit_path.txt'})")
    if "--khong-chep" in args:
        print(f"\nBản dựng: {docx}, {pdf}")
        return 0
    dest = ROOT / "Bai_nop"
    dest.mkdir(exist_ok=True)
    old = [dest / f"{NAME}.docx", dest / f"{NAME}.pdf"]
    if any(f.exists() for f in old):
        keep = ROOT / "Luu_tru" / datetime.datetime.now().strftime("%Y-%m-%d_%H%M")
        keep.mkdir(parents=True, exist_ok=True)
        for f in old:
            if f.exists():
                shutil.copy2(f, keep / f.name)
        print(f"bản cũ chép sang {keep}")
    shutil.copy2(docx, dest / docx.name)
    shutil.copy2(pdf, dest / pdf.name)
    print(f"\nĐã chép vào {dest}: {docx.name}, {pdf.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
