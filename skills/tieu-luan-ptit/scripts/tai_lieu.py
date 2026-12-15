"""Reference list of a Vietnamese tiểu luận: entry formats, Vietnamese alphabetical order, citation numbers.

A source is a dict: lang ("vi" or "en"), sort (the name it is filed under), kind, author, year, title, plus the fields
its kind needs:
  article         Tác giả (Năm), “Tên bài báo”, *Tên tạp chí*, Tập (Số), tr. x–y.       journal, volume, pages
  book            Tác giả (Năm), *Tên sách*, Nhà xuất bản, Nơi xuất bản.               publisher, place
  online          Tác giả hoặc tổ chức (Năm), Tên tài liệu, từ <đường dẫn>.             url
  online_article  Tác giả (Năm), “Tên bài”, *Tên tạp chí*, từ <đường dẫn>.             journal, url
  law             Cơ quan ban hành (Năm), *Tên văn bản*, Nơi ban hành.                 place
Vietnamese sources come first, then English ones, each sorted; the citation numbers follow that order.
The list never prints an access date (the user's rule since 15/11/2026); an old `accessed` field is ignored.
"""
import re
import sys
import unicodedata

NO_YEAR = "không ghi năm"
COMMON = ("lang", "sort", "kind", "author", "year", "title")
FIELDS = {"article": ("journal", "volume", "pages"), "book": ("publisher", "place"), "online": ("url",),
          "online_article": ("journal", "url"), "law": ("place",)}

# Vietnamese alphabet order: base letters first (ă, â, đ, ê, ô, ơ, ư are letters of their own), tone marks break ties.
# f, j, w, z are not Vietnamese letters but appear in foreign names, so they sit where the Latin alphabet puts them.
_ORDER = "aăâbcdđeêfghijklmnoôơpqrstuưvwxyz"
_TONES = {"̀": 1, "̉": 2, "̃": 3, "́": 4, "̣": 5}


def _letters(text):
    out, tones = [], []
    for ch in unicodedata.normalize("NFD", text.lower()):
        if ch in _TONES:
            tones.append(_TONES[ch])
            continue
        if ch == "̆" and out and out[-1] == "a":
            out[-1] = "ă"
        elif ch == "̂" and out and out[-1] in "aeo":
            out[-1] = {"a": "â", "e": "ê", "o": "ô"}[out[-1]]
        elif ch == "̛" and out and out[-1] in "ou":
            out[-1] = {"o": "ơ", "u": "ư"}[out[-1]]
        else:
            out.append(ch)
    return out, tones


def sort_key(text):
    letters, tones = _letters(text)
    return [(_ORDER.index(c) if c in _ORDER else 100 + ord(c)) for c in letters], tones


def check(sources):
    """Stop the build on an entry that would print wrong: unknown kind or language, a missing field."""
    problems = []
    for key, s in sources.items():
        kind = s.get("kind")
        if kind not in FIELDS:
            problems.append(f"{key}: kind “{kind}” không thuộc {', '.join(FIELDS)}")
        if s.get("lang") not in ("vi", "en"):
            problems.append(f"{key}: lang phải là “vi” hoặc “en”")
        missing = [f for f in COMMON + FIELDS.get(kind, ()) if not str(s.get(f, "")).strip()]
        if missing:
            problems.append(f"{key}: thiếu {', '.join(missing)}")
    if problems:
        raise SystemExit("Danh mục tài liệu có lỗi:\n  " + "\n  ".join(problems))


def ordered_keys(sources):
    """Vietnamese sources first, then English, each sorted; this order gives the citation numbers."""
    vi = sorted((k for k, s in sources.items() if s["lang"] == "vi"), key=lambda k: sort_key(sources[k]["sort"]))
    en = sorted((k for k, s in sources.items() if s["lang"] == "en"), key=lambda k: sort_key(sources[k]["sort"]))
    return vi, en


def numbering(sources, used=None):
    """{key: number} over the sources actually cited (all of them when used is None)."""
    vi, en = ordered_keys(sources)
    keys = [k for k in vi + en if used is None or k in used]
    return {k: i for i, k in enumerate(keys, 1)}


def formatted(sources, key):
    """The entry as a list of (text, italic) runs."""
    s = sources[key]
    head = f"{s['author']} ({s['year']}), "
    if s["kind"] == "article":
        pages = f"tr. {s['pages']}." if s["pages"][0].isdigit() else f"{s['pages']}."
        return [(head + f"“{s['title']}”, ", False), (s["journal"], True), (f", {s['volume']}, {pages}", False)]
    if s["kind"] == "book":
        return [(head, False), (s["title"], True), (f", {s['publisher']}, {s['place']}.", False)]
    if s["kind"] == "law":
        return [(head, False), (s["title"], True), (f", {s['place']}.", False)]
    if s["kind"] == "online_article":
        return [(head + f"“{s['title']}”, ", False), (s["journal"], True), (f", từ <{s['url']}>.", False)]
    return [(head + f"{s['title']}, từ <{s['url']}>.", False)]


def _strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for v in value.values():
            yield from _strings(v)
    elif isinstance(value, (list, tuple)):
        for v in value:
            yield from _strings(v)


if __name__ == "__main__":
    # python tai_lieu.py <bai.py>: print the reference list as the build will number it, *italics* marked.
    import importlib.util
    from pathlib import Path

    sys.stdout.reconfigure(encoding="utf-8")
    path = Path(sys.argv[1]).resolve()
    sys.path.insert(0, str(path.parent))
    spec = importlib.util.spec_from_file_location("bai_tieu_luan", path)
    bai = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(bai)
    check(bai.SOURCES)
    text = [bai.INTRO, bai.CHAPTERS, bai.CONCLUSION, getattr(bai, "APPENDICES", [])]
    cited = {part.strip().lstrip("@").partition(",")[0].strip()
             for s in _strings(text) for inner in re.findall(r"\[@([^\]]+)\]", s) for part in inner.split(";")}
    unknown = sorted(cited - set(bai.SOURCES))
    if unknown:
        print("Khóa được trích nhưng không có trong SOURCES:", ", ".join(unknown))
    n = numbering(bai.SOURCES, cited)
    groups = [(name, [k for k in keys if k in n]) for name, keys in zip(("Tiếng Việt", "Tiếng Anh"),
                                                                         ordered_keys(bai.SOURCES))]
    groups = [(name, keys) for name, keys in groups if keys]
    for group, keys in groups:
        if len(groups) > 1:                  # as in the build: a single-language list has no group label
            print(group)
        for k in keys:
            print(f"  [{n[k]}] " + "".join(f"*{t}*" if it else t for t, it in formatted(bai.SOURCES, k)))
    unused = sorted(set(bai.SOURCES) - cited)
    if unused:
        print("Không được trích (không vào danh mục):", ", ".join(unused))
