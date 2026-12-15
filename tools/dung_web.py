# -*- coding: utf-8 -*-
"""Dựng trang web của bộ kit (GitHub Pages) từ các file Markdown: doc/**.html và doc/cong_cu.html.

    python tools/dung_web.py

Cần: pip install markdown-it-py. index.html và giai-ma.html ở thư mục gốc viết tay, dùng chung assets/style.css.
Chạy lại sau mỗi lần sửa một file .md của kit, rồi commit cả doc/.
"""
import ast
import html
import os
import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except AttributeError:
    pass

from markdown_it import MarkdownIt

KIT = Path(__file__).resolve().parent.parent
OUT = KIT / "doc"
REPO = "https://github.com/Drake-Phamta/pttk-kit"
BLOB, TREE = REPO + "/blob/main/", REPO + "/tree/main/"

PAGES = [  # (file .md, nhóm trên thanh bên)
    ("BAT_DAU_O_DAY.md", "Bắt đầu"),
    ("CLAUDE.md", "Bắt đầu"),
    *[(f"playbook/{p.name}", "Playbook") for p in sorted((KIT / "playbook").glob("*.md"))],
    ("templates/du_an/README.md", "Mẫu dự án"),
    ("templates/du_an/CONTROL.md", "Mẫu dự án"),
    ("templates/du_an/DEFENSE.md", "Mẫu dự án"),
    ("templates/du_an/VP_DEMO.md", "Mẫu dự án"),
    ("templates/du_an/TRACEABILITY.md", "Mẫu dự án"),
    ("skills/README.md", "Khác"),
]
SHORT = {  # tên ngắn trên thanh bên
    "BAT_DAU_O_DAY.md": "Bắt đầu ở đây",
    "CLAUDE.md": "CLAUDE.md (cho Claude)",
    "templates/du_an/README.md": "Tạo khung dự án",
    "templates/du_an/CONTROL.md": "CONTROL.md",
    "templates/du_an/DEFENSE.md": "DEFENSE.md",
    "templates/du_an/VP_DEMO.md": "VP_DEMO.md",
    "templates/du_an/TRACEABILITY.md": "TRACEABILITY.md",
    "skills/README.md": "Skill cho Claude Code",
}

md = MarkdownIt("commonmark", {"html": False}).enable("table")


def title_of(text, fallback):
    m = re.search(r"^# (.+)$", text, re.M)
    return m.group(1).strip() if m else fallback


def short_of(rel, title):
    if rel in SHORT:
        return SHORT[rel]
    if rel.startswith("playbook/"):
        return title.replace(". ", " ", 1)
    return title


def page_url(rel):
    return "doc/" + rel[:-3] + ".html"


def slug(text):
    s = re.sub(r"<[^>]+>", "", text)
    s = html.unescape(s).lower()
    s = re.sub(r"[^\w\s-]", "", s, flags=re.U)
    return re.sub(r"\s+", "-", s.strip())[:60] or "muc"


PLAYBOOK = {p.name[:2]: p.name for p in (KIT / "playbook").glob("*.md")}


def target_of(text):
    """Đường dẫn trong kit (theo gốc repo) mà một đoạn `code` trỏ tới, hoặc None."""
    t = html.unescape(text).strip().rstrip(",.;:")
    m = re.fullmatch(r"playbook/(\d\d)(?:_[\w]+\.md)?", t)
    if m and m.group(1) in PLAYBOOK:
        return page_url("playbook/" + PLAYBOOK[m.group(1)])
    if t.endswith(".md") and any(t == rel for rel, _ in PAGES):
        return page_url(t)
    if t.startswith(("tools/", "templates/", "skills/", "playbook/", "downloads/", "goi-rieng/")):
        p = KIT / t
        if p.is_file():
            return "downloads/" + p.name if t.startswith("downloads/") else BLOB + t
        if p.is_dir():
            return TREE + t.rstrip("/")
    return None


def rel_link(target, here):
    if target.startswith("http"):
        return target
    return os.path.relpath(target, os.path.dirname(here)).replace(os.sep, "/")


def render(text, here):
    body = md.render(text)
    toc = []

    def head(m):
        level, inner = m.group(1), m.group(2)
        hid = slug(inner)
        if level == "2":
            toc.append((hid, re.sub(r"<[^>]+>", "", inner)))
        return f'<h{level} id="{hid}">{inner}</h{level}>'

    body = re.sub(r"<h([1-4])>(.*?)</h\1>", head, body)

    def code(m):
        tgt = target_of(m.group(1))
        if not tgt:
            return m.group(0)
        return f'<a href="{html.escape(rel_link(tgt, here))}"><code>{m.group(1)}</code></a>'

    body = re.sub(r"(?<!<pre>)<code>([^<]{2,120})</code>", code, body)
    body = body.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    body = re.sub(r"<li>\[ \] ", '<li class="task">&#9744; ', body)
    body = re.sub(r"<li>\[x\] ", '<li class="task">&#9745; ', body)
    return body, toc


def nav_html(here, current):
    groups, out = {}, []
    for rel, group in PAGES:
        groups.setdefault(group, []).append(rel)
    groups.setdefault("Khác", []).append("__tools__")
    for group, rels in groups.items():
        out.append(f'<p class="nav-group">{html.escape(group)}</p><ul>')
        for rel in rels:
            if rel == "__tools__":
                url, name = "doc/cong_cu.html", "Công cụ (tools/)"
            else:
                url = page_url(rel)
                name = short_of(rel, title_of((KIT / rel).read_text(encoding="utf-8"), rel))
            cls = ' class="here"' if url == current else ""
            out.append(f'<li><a{cls} href="{rel_link(url, here)}">{html.escape(name)}</a></li>')
        out.append("</ul>")
    return "\n".join(out)


def page(title, body, toc, here, source=None):
    root = rel_link("index.html", here).replace("index.html", "")
    toc_html = ""
    if len(toc) > 2:
        items = "".join(f'<li><a href="#{h}">{html.escape(t)}</a></li>' for h, t in toc)
        toc_html = f'<nav class="toc"><p>Trong trang</p><ul>{items}</ul></nav>'
    src = f'<p class="src">Nguồn: <a href="{BLOB}{source}">{source}</a> trên GitHub</p>' if source else ""
    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | Bộ kit PTTK HTTT</title>
<link rel="icon" href="data:,">
<link rel="stylesheet" href="{root}assets/style.css">
</head>
<body>
<header class="top">
  <a class="brand" href="{root}index.html">Bộ kit PTTK HTTT</a>
  <nav class="top-links">
    <a href="{root}doc/BAT_DAU_O_DAY.html">Bắt đầu</a>
    <a href="{root}giai-ma.html">Gói riêng</a>
    <a href="{root}downloads/tieu_luan_V6_tham_khao.pdf">Tiểu luận V6 (PDF)</a>
    <a href="{REPO}">GitHub</a>
  </nav>
</header>
<div class="layout">
<aside class="side">
{nav_html(here, here)}
</aside>
<main class="doc">
{toc_html}
{body}
{src}
</main>
</div>
<footer class="foot">Bộ kit PTTK HTTT (PTIT). Mã nguồn và tài liệu: <a href="{REPO}">{REPO.replace("https://", "")}</a></footer>
</body>
</html>
"""


def tools_page():
    here = "doc/cong_cu.html"
    parts = ["<h1 id=\"cong-cu\">Công cụ (tools/)</h1>",
             "<p>Mọi script chạy được trên Windows (<code>python</code>) và macOS (<code>python3</code>), từ thư mục "
             "gốc của kit. Phần mô tả dưới đây lấy từ đầu mỗi file.</p>"]
    toc = []
    for f in sorted((KIT / "tools").glob("*.py")):
        doc = ast.get_docstring(ast.parse(f.read_text(encoding="utf-8"))) or ""
        hid = slug(f.stem)
        toc.append((hid, f.name))
        parts.append(f'<h2 id="{hid}"><a href="{BLOB}tools/{f.name}"><code>tools/{f.name}</code></a></h2>')
        parts.append(f"<pre>{html.escape(doc)}</pre>")
    return page("Công cụ (tools/)", "\n".join(parts), toc, here)


def main():
    n = 0
    for rel, _ in PAGES:
        src = KIT / rel
        text = src.read_text(encoding="utf-8")
        here = page_url(rel)
        body, toc = render(text, here)
        out = KIT / here
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(title_of(text, rel), body, toc, here, rel), encoding="utf-8")
        n += 1
    (OUT / "cong_cu.html").write_text(tools_page(), encoding="utf-8")
    print(f"đã dựng {n + 1} trang vào {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
