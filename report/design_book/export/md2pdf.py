#!/usr/bin/env python3
"""Build a print-quality PDF from DESIGN_BOOK.md. Usage: md2pdf.py [input.md] [output.pdf]"""
import re, sys, os, html, subprocess, json, tempfile, shutil
from pathlib import Path
from markdown_it import MarkdownIt
from pypdf import PdfReader, PdfWriter

HERE = Path(__file__).resolve().parent
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
SRC = Path(ARGS[0] if len(ARGS) > 0 else "/Users/tritran2411/Desktop/COS30045A3-Shu-Group/report/design_book/DESIGN_BOOK.md").resolve()
OUT = Path(ARGS[1] if len(ARGS) > 1 else HERE / "DESIGN_BOOK.pdf").resolve()
NODE = os.environ.get("NODE", "/Users/tritran2411/.local/bin/node")
FOOTER = "Beyond the Road Toll — Design Book · page <span class='pageNumber'></span> of <span class='totalPages'></span>"
PH = r"\[\[(?:SCREENSHOT|TEAM|URL|USABILITY RESULT|FINAL|SITE FIX)[^\]]*\]\]"

md = MarkdownIt("commonmark", {"html": True, "linkify": True}).enable(["table", "linkify"])
text = SRC.read_text(encoding="utf-8")
# drop hr, title page TOC list
text = re.sub(r"^---\s*$", "", text, flags=re.M)
text = re.sub(r"(## Table of Contents\n).*?(?=\n## 1 Introduction)", r"\1", text, flags=re.S)
body = md.render(text)

def slug(s): return re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]+>", "", s).lower()).strip("-")

def mark(s): return re.sub(PH, lambda m: f"<mark>{m.group(0)}</mark>", s)

# figures: "<p><strong>Figure..</strong> caption <img></p>"
def fig(m):
    cap, imgs = m.group(1).strip(), re.findall(r"<img [^>]*>", m.group(1))
    cap = re.sub(r"\s*<img [^>]*>", "", cap)
    return "<figure>" + "".join(imgs) + f"<figcaption>{cap}</figcaption></figure>"
body = re.sub(r"<p>(<strong>Figure[^<]*</strong>(?:(?!</p>).)*?<img (?:(?!</p>).)*)</p>", fig, body, flags=re.S)
def phfig(m):
    cap, ph = m.group(1).strip(), m.group(2)
    return f"<figure><div class='ph-box'><span><mark>{ph}</mark></span></div><figcaption>{cap}</figcaption></figure>"
body = re.sub(r"<p>(<strong>Figure[^<]*</strong>(?:(?!</p>|\[\[SCREENSHOT).)*?)\s*(\[\[SCREENSHOT[^\]]*\]\])</p>", phfig, body, flags=re.S)
body = re.sub(r"<p>\s*(\[\[SCREENSHOT[^\]]*\]\])\s*</p>", lambda m: f"<figure><div class='ph-box'><span><mark>{m.group(1)}</mark></span></div></figure>", body)
# remaining placeholders -> mark (skip ones already inside <mark>)
body = re.sub(r"(<mark>)?(" + PH + r")", lambda m: m.group(0) if m.group(1) else f"<mark>{m.group(2)}</mark>", body)

# title page
m = re.search(r"<h1>(.*?)</h1>\s*<h2>Title Page</h2>\s*<p>(<strong>.*?</strong>)</p>\s*<ul>(.*?)</ul>", body, re.S)
meta = "".join(f"<p>{x}</p>" for x in re.findall(r"<li>(.*?)</li>", m.group(3), re.S))
title = f"<section class='title-page'><h1>{m.group(1)}</h1><div class='proj'>{m.group(2)}</div><div class='meta'>{meta}</div></section>"
body = body[:m.start()] + "@@TITLE@@" + body[m.end():]

# headings: ids, page-break classes, toc entries
toc = []
def head(m):
    lvl, inner = int(m.group(1)), m.group(2)
    plain = html.unescape(re.sub(r"<[^>]+>", "", inner))
    hid = "h-" + slug(plain)
    cls = ""
    if lvl == 1:
        cls = " class='part'"
        toc.append((1, plain, hid))
    elif lvl == 2:
        cls = " class='pb'"
        if plain != "Table of Contents": toc.append((2, plain, hid))
    elif lvl == 3: toc.append((3, plain, hid))
    return f"<h{lvl} id='{hid}'{cls}>{inner}</h{lvl}>"
body = re.sub(r"<h([1-4])>(.*?)</h\1>", head, body, flags=re.S)
body = body.replace("@@TITLE@@", title)
# wrap references section
body = re.sub(r"(<h2 id='h-references' class='pb'>.*?)(?=<h1 id='h-appendices')", r"<div class='refs'>\1</div>", body, flags=re.S)
body = re.sub(r"(<h2 id='h-table-of-contents' class='pb'>)(.*?)(</h2>)", r"\1\2\3@@TOC@@", body)

def toc_html(pages):
    li = "".join(f"<li class='l{l}'><span class='t'>{html.escape(t)}</span><span class='dots'></span><span class='n'>{pages.get(h, '00')}</span></li>" for l, t, h in toc)
    return f"<div class='toc'><ul>{li}</ul></div>"
css = (HERE / "book.css").read_text()
base = SRC.parent.as_uri() + "/"
def page(pages, notitle=False):
    b = body.replace("@@TOC@@", toc_html(pages)).replace("<h2 id='h-table-of-contents' class='pb'>", "<h2 id='h-table-of-contents' class='pb' style='border:none'>")
    return f"<!DOCTYPE html><html lang='en-AU'><head><meta charset='utf-8'><base href='{base}'><style>{css}</style></head><body>{b}</body></html>"

TMP = Path(tempfile.mkdtemp())
JS = r"""
const puppeteer = require(process.env.PUPPETEER_CORE || 'puppeteer-core');
(async()=>{
 const [,, htmlPath, pdfPath, footer, report] = process.argv;
 const b = await puppeteer.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless:'new', args:['--allow-file-access-from-files']});
 const p = await b.newPage();
 await p.goto('file://'+htmlPath, {waitUntil:'networkidle0'});
 const info = await p.evaluate(()=>{
  const miss=[...document.images].filter(i=>!i.complete||i.naturalWidth===0).map(i=>i.getAttribute('src'));
  const w=document.body.clientWidth; const over=[];
  document.querySelectorAll('body *').forEach(e=>{ if(e.scrollWidth>e.clientWidth+1 && e.clientWidth>0 && getComputedStyle(e).display!=='inline') over.push(e.tagName+':'+(e.textContent||'').slice(0,50));
    const r=e.getBoundingClientRect(); if(r.right>document.documentElement.clientWidth+1) over.push('RIGHT '+e.tagName+':'+(e.textContent||'').slice(0,50));});
  return {miss, over, n:document.images.length};
 });
 require('fs').writeFileSync(report, JSON.stringify(info));
 await p.pdf({path:pdfPath, format:'A4', printBackground:true, displayHeaderFooter:true,
  headerTemplate:'<span></span>',
  footerTemplate:`<div style="width:100%;font-family:Helvetica,Arial,sans-serif;font-size:8px;color:#666;text-align:center">${footer}</div>`,
  margin:{top:'22mm',bottom:'22mm',left:'20mm',right:'20mm'}});
 await b.close();
})();
"""
(TMP / "r.js").write_text(JS)
def render(pages, name, hide_footer=False):
    h = TMP / f"{name}.html"; h.write_text(page(pages), encoding="utf-8")
    pdf = TMP / f"{name}.pdf"
    subprocess.run([NODE, str(TMP / "r.js"), str(h), str(pdf), "" if hide_footer else FOOTER, str(TMP / f"{name}.json")], check=True)
    return pdf, json.loads((TMP / f"{name}.json").read_text())

import unicodedata
norm = lambda s: re.sub(r"\s+", "", unicodedata.normalize("NFKC", s)).lower()
def find_pages(pdf):
    r = PdfReader(str(pdf)); lines = [[norm(l) for l in p.extract_text().splitlines()] for p in r.pages]
    pages, cur = {}, first_body[0]
    for l, t, h in toc:
        key = norm(t)[:30]
        for i in range(cur, len(lines)):
            if any(x.startswith(key) for x in lines[i]):
                pages[h] = i + 1; cur = i; break
        else: print("NOT FOUND", t)
    return pages, len(r.pages)

pdf1, rep = render({}, "pass1")
r1 = PdfReader(str(pdf1)); texts = [norm(p.extract_text()) for p in r1.pages]
# first body page = first page whose text starts with the Introduction heading (after TOC pages)
first_body = [next(i for i, t in enumerate(texts) if i > 1 and t.startswith("1introduction"))]
pages, n1 = find_pages(pdf1)
pdf2, rep = render(pages, "pass2")
pages2, n2 = find_pages(pdf2)
assert pages2 == pages, "TOC unstable"
# title page without footer
pdf3, _ = render(pages, "nofooter", hide_footer=True)
w = PdfWriter(); w.append(PdfReader(str(pdf3)), pages=[0]); w.append(PdfReader(str(pdf2)), pages=list(range(1, n2)))
w.write(str(OUT))
print(f"OUT {OUT} pages={n2}")
print("missing images:", rep["miss"], "of", rep["n"])
print("overflow:", rep["over"][:20])
if "--keep" in sys.argv: print(TMP)
