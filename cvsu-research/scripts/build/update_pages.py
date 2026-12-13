"""Set the page numbers of the TOC, List of Figures, List of Tables and List of Appendices from an exported PDF.
Headings that appear twice (e.g. 'System Testing' in Ch3 and Ch4) are matched in order.
usage: python update_pages.py <docx> <pdf>   (edits the .docx in place; prints what changed)"""
import re, sys, zipfile
import pymupdf
from lxml import etree as ET
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
DOCX, PDF = sys.argv[1], sys.argv[2]
pages = [p.get_text() for p in pymupdf.open(PDF)]
def printed(i):
    ls = [l.strip() for l in pages[i].splitlines() if l.strip()]
    for l in ls[:2] + ls[-2:]:
        if re.fullmatch(r"[0-9]+|[ivxlc]+", l): return l
    return ""
labels = [printed(i) for i in range(len(pages))]
skip = {i for i, t in enumerate(pages) if re.search(r"^(TABLE OF CONTENTS|LIST OF (TABLES|FIGURES|APPENDIX TABLES|APPENDIX FIGURES|APPENDICES))\s*$", t, re.M) and re.search(r"\.{5,}|Page", t)}
def heading_pages(h): return [labels[i] for i, t in enumerate(pages) if i not in skip for l in t.splitlines() if l.strip() == h]
def caption_page(prefix):
    for i, t in enumerate(pages):
        if i in skip: continue
        if prefix in re.sub(r"\s+", " ", t): return labels[i]
    return None

z = zipfile.ZipFile(DOCX); infos = z.infolist(); data = {i.filename: z.read(i.filename) for i in infos}; z.close()
root = ET.fromstring(data["word/document.xml"]); body = root.find(W + "body"); kids = list(body)
def text(e): return "".join(t.text or "" for t in e.iter(W + "t")).strip()
def table_after(h):
    k = next((i for i, e in enumerate(kids) if e.tag == W + "p" and text(e) == h), None)
    return None if k is None else next(e for e in kids[k:] if e.tag == W + "tbl")
def set_cell(tc, val):
    ts = list(tc.iter(W + "t"))
    if not ts: return False
    old = "".join(t.text or "" for t in ts)
    if old == val: return False
    ts[0].text = val
    for t in ts[1:]: t.text = ""
    return True
changes = []
toc = table_after("TABLE OF CONTENTS"); seen = {}
for tr in toc.findall(W + "tr"):
    c = tr.findall(W + "tc")
    if len(c) < 2: continue
    lab = text(c[0])
    if not lab or text(c[1]) == "Page": continue
    hp = heading_pages(lab); n = seen.get(lab, 0); seen[lab] = n + 1
    if n < len(hp) and set_cell(c[1], hp[n]): changes.append(f"TOC {lab}: {hp[n]}")
for h, pref in [("LIST OF TABLES", "Table"), ("LIST OF FIGURES", "Figure"), ("LIST OF APPENDIX FIGURES", "Appendix Figure"), ("LIST OF APPENDICES", "Appendix")]:
    t = table_after(h)
    if t is None: continue
    for tr in t.findall(W + "tr"):
        c = tr.findall(W + "tc")
        if len(c) < 3 or not text(c[0]).isdigit(): continue
        pg = caption_page(f"{pref} {text(c[0])}. {text(c[1])[:25]}")
        if pg and set_cell(c[2], pg): changes.append(f"{pref} {text(c[0])}: {pg}")
data["word/document.xml"] = ET.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
with zipfile.ZipFile(DOCX, "w", zipfile.ZIP_DEFLATED) as zo:
    for i in infos: zo.writestr(i, data[i.filename])
print(f"{len(changes)} page numbers changed" + (": " + "; ".join(changes) if changes else ""))
