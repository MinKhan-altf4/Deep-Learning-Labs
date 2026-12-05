# -*- coding: utf-8 -*-
"""Chuyển file Markdown (cú pháp đơn giản dùng trong thư mục notes) thành HTML rồi in ra PDF bằng Edge/Chrome.

Dùng:  python md2pdf.py noi-dung-cot-loi-cac-chuong.md "Tiêu đề trang bìa"
Kết quả: <tên>.pdf cạnh file .md (HTML trung gian được xóa sau khi in).
"""
import html, os, re, subprocess, sys

BROWSERS = [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Google\Chrome\Application\chrome.exe"]

# ---------------- inline ----------------
def inline(t):
    codes = []
    def keep(m):
        codes.append(html.escape(m.group(1))); return f"\x00{len(codes)-1}\x00"
    t = re.sub(r"`([^`]+)`", keep, t)
    t = t.replace("\\|", "\x01").replace("\\*", "\x02").replace("\\_", "\x03")
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", t)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
    t = t.replace("\x01", "|").replace("\x02", "*").replace("\x03", "_")
    return re.sub(r"\x00(\d+)\x00", lambda m: f"<code>{codes[int(m.group(1))]}</code>", t)

def split_row(line):
    s = line.strip().replace("\\|", "\x01")
    if s.startswith("|"): s = s[1:]
    if s.endswith("|"): s = s[:-1]
    return [c.strip().replace("\x01", "\\|") for c in s.split("|")]

LIST_RE = re.compile(r"^(\s*)([-*]|\d+\.)\s+(.*)$")

# ---------------- block ----------------
def render(lines):
    out, i, para = [], 0, []
    stack = []                      # [(indent, tag)]
    def flush_para():
        if para: out.append("<p>" + inline(" ".join(para)) + "</p>"); para.clear()
    def close_lists(to=-1):
        while stack and stack[-1][0] > to:
            out.append(f"</li></{stack.pop()[1]}>")
    n = len(lines)
    while i < n:
        raw = lines[i]; line = raw.rstrip("\n"); s = line.strip()
        ind = len(line) - len(line.lstrip(" "))
        if not s:
            flush_para(); i += 1; continue
        if s.startswith("```"):
            flush_para(); i += 1; buf = []
            while i < n and not lines[i].strip().startswith("```"):
                buf.append(lines[i].rstrip("\n")[ind:] if lines[i].startswith(" " * ind) else lines[i].rstrip("\n")); i += 1
            out.append("<pre><code>" + html.escape("\n".join(buf)) + "</code></pre>"); i += 1; continue
        if s.startswith("|"):
            flush_para(); rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(split_row(lines[i])); i += 1
            body = [r for r in rows[1:] if not all(re.fullmatch(r":?-{2,}:?", c) for c in r)]
            h = "<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in rows[0]) + "</tr></thead><tbody>"
            h += "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
            out.append(h + "</tbody></table>"); continue
        if s.startswith(">"):
            flush_para(); close_lists(); buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(re.sub(r"^\s*>\s?", "", lines[i])); i += 1
            out.append("<blockquote>" + render(buf) + "</blockquote>"); continue
        m = re.match(r"^(#{1,4})\s+(.*)$", s)
        if m and ind == 0:
            flush_para(); close_lists(); lvl = len(m.group(1)); txt = m.group(2)
            hid = "s" + str(len(out))
            out.append(f'<h{lvl} id="{hid}">{inline(txt)}</h{lvl}>'); i += 1; continue
        if re.fullmatch(r"-{3,}", s):
            flush_para(); close_lists(); out.append("<hr>"); i += 1; continue
        m = LIST_RE.match(line)
        if m:
            flush_para(); lind = len(m.group(1)); tag = "ol" if m.group(2)[0].isdigit() else "ul"
            if stack and lind < stack[-1][0]: close_lists(lind)
            if stack and stack[-1][0] == lind and stack[-1][1] != tag: close_lists(lind - 1)
            if not stack or lind > stack[-1][0]:
                out.append(f"<{tag}><li>"); stack.append((lind, tag))
            else:
                out.append("</li><li>")
            out.append(inline(m.group(3))); i += 1; continue
        # continuation text inside a list item
        if stack and ind > stack[-1][0]:
            out.append("<br>" + inline(s)); i += 1; continue
        close_lists(); para.append(s); i += 1
    flush_para(); close_lists()
    return "\n".join(out)

CSS = """
@page { size: A4; margin: 16mm 14mm 16mm 14mm;
  @bottom-center { content: counter(page) " / " counter(pages); font-size: 8pt; color: #888; } }
body { font-family: "Segoe UI", Arial, sans-serif; font-size: 10.3pt; line-height: 1.5; color: #1b1b1b; }
h1 { font-size: 19pt; color: #1f3a5f; border-bottom: 3px solid #1f3a5f; padding-bottom: 4px; margin-top: 0; }
h2 { font-size: 15pt; color: #fff; background: #1f3a5f; padding: 6px 10px; border-radius: 4px; margin: 0 0 8px 0; break-before: page; }
h3 { font-size: 12pt; color: #1f3a5f; border-bottom: 1px solid #c9d6e6; padding-bottom: 2px; margin: 14px 0 6px; break-after: avoid; }
h4 { font-size: 11pt; color: #333; margin: 10px 0 4px; }
p { margin: 5px 0; }
ul, ol { margin: 4px 0 6px; padding-left: 22px; }
li { margin: 2px 0; }
table { border-collapse: collapse; width: 100%; margin: 8px 0; font-size: 9.4pt; break-inside: avoid; }
th { background: #e6eef8; color: #1f3a5f; text-align: left; }
th, td { border: 1px solid #b9c7d9; padding: 4px 6px; vertical-align: top; }
tr:nth-child(even) td { background: #f7f9fc; }
code { font-family: Consolas, "Courier New", monospace; font-size: 9pt; background: #f1f3f5; padding: 1px 3px; border-radius: 3px; }
pre { background: #f6f8fa; border: 1px solid #dde3ea; border-left: 4px solid #1f3a5f; padding: 8px 10px; border-radius: 4px; overflow-wrap: anywhere; white-space: pre-wrap; break-inside: avoid; }
pre code { background: none; padding: 0; font-size: 8.8pt; }
blockquote { margin: 8px 0; padding: 6px 12px; background: #fff8e1; border-left: 4px solid #e0a100; border-radius: 3px; }
blockquote p, blockquote ul { margin: 3px 0; }
hr { border: 0; border-top: 1px solid #ccc; margin: 12px 0; }
a { color: #1f5fa8; text-decoration: none; }
.cover { height: 250mm; display: flex; flex-direction: column; justify-content: center; text-align: center; }
.cover h1 { border: 0; font-size: 26pt; }
.cover .sub { font-size: 12pt; color: #555; margin-top: 6px; }
.toc { break-before: page; }
.toc h2 { break-before: avoid; }
.toc ol { columns: 1; font-size: 11pt; line-height: 1.9; }
"""

def main():
    md_path = os.path.abspath(sys.argv[1]); title = sys.argv[2] if len(sys.argv) > 2 else ""
    lines = open(md_path, encoding="utf-8").read().split("\n")
    # bỏ dòng H1 đầu file (đưa lên trang bìa)
    h1 = next((l[2:] for l in lines if l.startswith("# ")), title)
    if lines and lines[0].startswith("# "): lines = lines[1:]
    body = render(lines)
    toc = "".join(f'<li><a href="#{m.group(1)}">{m.group(2)}</a></li>'
                  for m in re.finditer(r'<h2 id="(\w+)">(.*?)</h2>', body))
    cover = (f'<div class="cover"><h1>{inline(title or h1)}</h1>'
             f'<div class="sub">{inline(h1) if title else ""}</div>'
             f'<div class="sub">Phạm Trần Minh Khang · 3123411143 · DCT123C3</div></div>')
    doc = (f'<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>{html.escape(h1)}</title>'
           f'<style>{CSS}</style></head><body>{cover}<div class="toc"><h2>Mục lục</h2><ol>{toc}</ol></div>'
           f'{body}</body></html>')
    base = os.path.splitext(md_path)[0]; html_path = base + ".tmp.html"; pdf_path = base + ".pdf"
    open(html_path, "w", encoding="utf-8").write(doc)
    exe = next(b for b in BROWSERS if os.path.exists(b))
    subprocess.run([exe, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf_path}", "file:///" + html_path.replace("\\", "/")],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
    if "--keep-html" not in sys.argv: os.remove(html_path)
    print(pdf_path)

if __name__ == "__main__":
    main()
