"""Word's own spelling and grammar flags for a .docx, the language of its paragraphs, and the PDF's metadata.

Usage: python kiem_chinh_ta.py <file.docx> <file.pdf>
Word opens the file read-only in its own hidden instance. Every flagged word must be fixed or explained (a proper
name, a foreign term); Word flags nothing in Vietnamese unless its Vietnamese proofing tools are installed.
"""
import site
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))   # the skill's own modules, also under python -I
sys.path.append(site.getusersitepackages())                  # python -I leaves out the user's packages (PyMuPDF)
import fitz  # noqa: E402

import word_com  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
if len(sys.argv) != 3:
    raise SystemExit(__doc__)
docx_path, pdf_path = (str(Path(a).resolve()) for a in sys.argv[1:3])
with word_com.word_app() as app:
    doc = app.Documents.Open(docx_path, ReadOnly=True, AddToRecentFiles=False)
    try:
        langs = {}
        for p in doc.Paragraphs:
            lid = p.Range.LanguageID
            langs[lid] = langs.get(lid, 0) + 1
        print("ngôn ngữ của đoạn (LanguageID: số đoạn):", langs, "| 1066 = tiếng Việt")
        print("bộ kiểm tra tiếng Việt đã cài:", any(
            lang.ID == 1066 and lang.SpellingDictionaryType is not None for lang in app.Languages))
        errs = doc.SpellingErrors
        words = {}
        for i in range(1, errs.Count + 1):
            w = errs(i).Text
            words[w] = words.get(w, 0) + 1
        print("lỗi chính tả Word đánh dấu:", errs.Count)
        for w, n in sorted(words.items(), key=lambda kv: -kv[1])[:80]:
            print(f"  {n:>3} × {w}")
        g = doc.GrammaticalErrors
        print("lỗi ngữ pháp Word đánh dấu:", g.Count)
        for i in range(1, min(g.Count, 30) + 1):
            print("  -", g(i).Text[:100])
    finally:
        doc.Close(False)
meta = fitz.open(pdf_path).metadata
print("thuộc tính PDF:", {k: v for k, v in meta.items() if v})
