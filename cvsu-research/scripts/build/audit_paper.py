"""Full audit of a title-proposal .docx/.pdf (+ deck) against the DCIT 60 checklist, the CvSU template and APA 6th.
usage: python audit_paper.py <template.docx> <proposal.docx> <proposal.pdf> <deck.pptx or -> --config paper.json [--master] [--online]"""
import json, re, sys, time, zipfile, difflib, urllib.request
import pymupdf
TPL, DOCX, PDF, PPTX = sys.argv[1:5]; CFG = json.load(open(sys.argv[sys.argv.index("--config") + 1], encoding="utf-8")); MASTER = "--master" in sys.argv; ONLINE = "--online" in sys.argv
zt, zd = zipfile.ZipFile(TPL), zipfile.ZipFile(DOCX)
tx, x = zt.read("word/document.xml").decode(), zd.read("word/document.xml").decode()
def clean(s): return s.replace("&amp;", "&").replace("&apos;", "'").replace("&quot;", '"').replace("&lt;", "<").replace("&gt;", ">")
def paras(s): return [re.sub(r"\s+", " ", clean("".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", p)))).strip() for p in re.findall(r"<w:p[ >].*?</w:p>", s, re.S)]
P = paras(x)
doc = pymupdf.open(PDF); pages = [p.get_text() for p in doc]
res = []
def check(ok, area, msg): res.append(("PASS" if ok else "FAIL", area, msg)); return ok
def warn(area, msg): res.append(("WARN", area, msg))
def has(s): return any(p == s for p in P)
def last(s): return max(k for k, p in enumerate(P) if p == s)

NAMES_TC = CFG["researchers"]                  # e.g. "Juan A. Dela Cruz"
NAMES = [n.upper() for n in NAMES_TC]
BIO_START = [n + " was born" for n in NAMES_TC]

# ---------------- 1. DCIT 60 checklist
A = "Checklist"
check(CFG["title"].upper() in pages[0].upper() and all(n in pages[0] for n in NAMES), A, "Title page: full title and all researchers")
bio_idx = [next((k for k, p in enumerate(P) if p.startswith(b)), None) for b in BIO_START]
check(all(i is not None for i in bio_idx), A, "Biographical sketch: one page per researcher, each filled with the researcher's own text")
bio_text = " ".join(" ".join(P[i:i + 3]) for i in bio_idx if i is not None)
check(not re.search(r"<[^>]+>|Second paragraph|Third paragraph|Write 3", bio_text), A, "Biographical sketches have no placeholder text left")
check(not re.search(r"\b(I|my|me)\b", bio_text), A, "Biographical sketches are written in the third person")
check(has("TABLE OF CONTENTS"), A, "Table of Contents present")
check(has("LIST OF APPENDICES"), A, "List of Appendices present")
for h in ["INTRODUCTION", "REVIEW OF RELATED LITERATURE", "METHODOLOGY", "REFERENCES", "APPENDICES"]:
    check(has(h), A, f"Section present: {h}")
apx = " ".join(P[last("APPENDICES"):])
for a in ["Data flow diagram", "Screen layout (low-fidelity prototype)", "Request letter"]:
    check(f". {a}" in apx or a in apx, A, f"Appendix present: {a}")
if MASTER:
    extra = [h for h in ["MANUSCRIPT APPROVAL FORM", "ACKNOWLEDGMENT", "PERSONAL ACKNOWLEDGMENT", "ABSTRACT", "LIST OF TABLES", "LIST OF FIGURES", "LIST OF APPENDIX TABLES", "LIST OF APPENDIX FIGURES", "RESULTS AND DISCUSSION", "SUMMARY, CONCLUSION AND RECOMMENDATIONS"] if has(h)]
    check(not extra, A, "Only what the professor listed (no approval form, acknowledgments, abstract, lists of tables/figures, Ch4–5)" + (f"; found: {extra}" if extra else ""))

# ---------------- 2. researchers' names everywhere
A = "Researchers"
i_intro = last("INTRODUCTION"); i_ref = last("REFERENCES"); i_apx = last("APPENDICES")
inner = " ".join(P[max(0, i_intro - 25):i_intro])
check(all(n in inner for n in NAMES_TC), A, "Inner title block before Chapter 1 lists all researchers")
letter = apx[apx.find("Request letter"):]
check(all(n in letter for n in NAMES) and "We are" in letter and " our " in letter, A, "Request letter: 'we/our', signed by all researchers")
if not MASTER:
    af = " ".join(P[:last("BIOGRAPHICAL DATA") if has("BIOGRAPHICAL DATA") else 200])
    check(all(n in af for n in NAMES), A, "Approval form lists all researchers")
check("FNAME" not in " ".join(P) and "Complete Name of the Researcher" not in " ".join(P), A, "No template name placeholders left (FNAME…, Complete Name of the Researcher…)")
deck = ""
if PPTX != "-":                               # no defense deck yet: pass "-" to skip
  zp = zipfile.ZipFile(PPTX)
  slides = sorted([n for n in zp.namelist() if re.match(r"ppt/slides/slide\d+\.xml$", n)], key=lambda n: int(re.findall(r"\d+", n)[0]))
  deck = " ".join(clean("".join(re.findall(r"<a:t>([^<]*)</a:t>", zp.read(n).decode()))) for n in slides)
  check(all(n in deck for n in NAMES_TC), A, f"Deck ({len(slides)} slides) title slide lists all researchers")

# ---------------- 3. chapters: voice, tense, wording
A = "Chapters 1–3"
ch = " ".join(P[i_intro:i_ref])
sing = re.findall(r"[^.]{0,30}\b[Tt]he researcher\b(?!s)[^.]{0,20}", ch)
check(not sing, A, "Refers to 'the researchers' (plural)" + (f": {sing[:2]}" if sing else ""))
fp = re.findall(r"[^.]{0,30}\b(I|my|me|we|our|us)\b[^.]{0,20}", ch)
check(not fp, A, "Third person only (no I/my/we/our)" + (f": {fp[:2]}" if fp else ""))
ALLOWED_FUTURE = CFG.get("allowed_future", [])   # sentences the group chose to keep in future tense
fut = re.findall(r"[^.]{0,40}\b(will|shall)\b[^.]{0,20}", " ".join(p for p in P[i_intro:i_ref] if not any(p.startswith(a) for a in ALLOWED_FUTURE)))
check(not fut, A, "Past tense except the Time and Place sentence (researchers' choice); no other 'will'/'shall'" + (f": {fut[:2]}" if fut else ""))
sample = [s for s in ["This should include", "alumni", "Term refers to the <", "Related literature title in sentence case", "TITLE 1", "Discuss based on", "Stage 1 (based on the model used)", "Hardware/Software requirement. Article"] if s in ch]
check(not sample, A, "No template sample sentences left" + (f": {sample}" if sample else ""))
for kind in ("Table", "Figure"):
    caps = [(k, m.group(1)) for k, p in enumerate(P[i_intro:i_ref], i_intro) for m in [re.match(kind + r" (\d+)\. ", p)] if m]
    late = [n for k, n in caps if not any(re.search(rf"\b{kind} {n}\b", P[j]) for j in range(i_intro, k))]
    check(not late, A, f"Every {kind.lower()} ({len(caps)}) is mentioned in the text before it appears" + (f"; not introduced first: {late}" if late else ""))
ob = [p for p in P[i_intro:i_ref] if re.match(r"(design|develop|test|evaluate|prepare)", p, re.I)]
check(len([p for p in P[i_intro:i_ref] if p.lower().startswith(("design ", "develop ", "test ", "evaluate ", "prepare "))]) >= 5, A, "Five specific objectives in the template's design / develop / test / evaluate / implementation-plan form")
check("ISO/IEC 25010:2023" in ch and "25010:2011" not in ch.replace("ISO/IEC 25010:2011, which has been withdrawn", ""), A, "Uses ISO/IEC 25010:2023 (the current edition)")

# ---------------- 4. references (APA 6th, ≤10 years)
A = "References"
refs = [p for p in P[i_ref + 1:i_apx] if p and re.search(r"\((\d{4}|n\.d\.)\)", p)]
years = [re.search(r"\((\d{4}|n\.d\.)\)", r).group(1) for r in refs]
dated = sorted(int(y) for y in years if y != "n.d.")
check(all(y >= 2016 for y in dated), A, f"All {len(refs)} references are within 10 years (dated {dated[0]}–{dated[-1]}, median {dated[len(dated)//2]}; {years.count('n.d.')} official docs n.d.)")
check(refs == sorted(refs, key=str.lower), A, "Alphabetical order")
check(not any("https://doi.org/" in r for r in refs) and all(("doi:" in r) or ("Retrieved" in r) for r in refs), A, "APA 6th form: doi:10.xxxx or 'Retrieved from URL' on every entry")
def first_author(r):
    m = re.match(r"([A-ZÀ-Þ][\w'\-]+(?: [A-ZÀ-Þ][\w]+)*?)(?:,| \(|\. \()", r); return m.group(1) if m else r.split(".")[0]
keys = {(first_author(r), y) for r, y in zip(refs, years)}
body = " ".join(P[i_intro:i_ref])
cited = set()
for a, y in keys:
    if re.search(re.escape(a) + r"[^()]{0,80}?\(?,? ?" + re.escape(y), body): cited.add((a, y))
check(cited == keys, A, f"Every reference is cited in Chapters 1–3" + (f"; not cited: {sorted(keys - cited)}" if cited != keys else ""))
names = {a for a, _ in keys}
cites = set()
for m in re.finditer(r"\(([^()]*?(?:\d{4}|n\.d\.)[^()]*)\)", body):
    for part in m.group(1).split(";"):
        mm = re.match(r"\s*(?:e\.g\., )?([A-ZÀ-Þ][\w'\-]+(?: [A-ZÀ-Þ][\w]+)*?)(?: et al\.| & [^,]+|, [^,]+, & [^,]+)?, (\d{4}|n\.d\.)", part)
        if mm: cites.add((mm.group(1), mm.group(2)))
for m in re.finditer(r"([A-ZÀ-Þ][\w'\-]+)(?: et al\.| and [A-ZÀ-Þ][\w'\-]+|(?:, [A-ZÀ-Þ][\w'\-]+(?: [A-ZÀ-Þ][\w'\-]+)*)+,? and [A-ZÀ-Þ][\w'\-]+)? \((\d{4}|n\.d\.)\)", body):
    cites.add((m.group(1), m.group(2)))
TABLE1_HEADERS = set(CFG.get("column_labels", []))   # surnames used as table column labels, not citations
keys |= {(k[0].split()[-1], k[1]) for k in keys}   # "International Organization for Standardization" may be matched by its last word
dangling = sorted(c for c in cites if c not in keys and c[0] not in ("Table", "Figure", "Appendix") and c[0] not in TABLE1_HEADERS)
check(not dangling, A, "Every in-text citation has a matching reference (name and year)" + (f"; unmatched: {dangling}" if dangling else ""))
if ONLINE:
    bad = []
    for r in refs:
        m = re.search(r"doi:(\S+)$", r)
        if not m: continue
        try:
            meta = json.load(urllib.request.urlopen(urllib.request.Request("https://api.crossref.org/works/" + m.group(1), headers={"User-Agent": "research-client"}), timeout=40))["message"]
            ct = re.sub(r"\W", "", re.sub(r"<[^>]+>", "", meta["title"][0]).lower()); mt = re.sub(r"\W", "", r.split(").", 1)[1].lower())
            yr = (meta.get("published") or meta["issued"])["date-parts"][0][0]
            if difflib.SequenceMatcher(None, ct, mt[:len(ct)]).ratio() < 0.85 or f"({yr})" not in r: bad.append(m.group(1))
        except Exception as e: bad.append(f"{m.group(1)}: {e}")
        time.sleep(0.4)
    check(not bad, A, f"All {sum('doi:' in r for r in refs)} DOIs resolve on Crossref with the same title and year" + (f"; problems: {bad}" if bad else ""))

# ---------------- 5. template format
A = "Format"
sect = lambda s: [re.sub(r'r:id="[^"]*"', 'r:id=""', re.sub(r'\s*w:rsid\w*="[^"]*"', "", m)) for m in re.findall(r"<w:sectPr[ >].*?</w:sectPr>", s, re.S)]   # relationship ids may be renumbered
check(sect(x) == sect(tx), A, "Sections, A4 page, margins and roman/arabic numbering identical to the template")
hf = lambda z: {n: re.findall(r"<w:instrText[^>]*>([^<]*)<", z.read(n).decode()) for n in z.namelist() if re.match(r"word/(header|footer)\d+\.xml", n)}
check(hf(zt) == hf(zd), A, "Headers/footers (page-number fields) identical to the template")
import lxml.etree as ET
Wn = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
def canon(el): return re.sub(r'\s+w:rsid\w*="[^"]*"|\s+xmlns:\w+="[^"]*"|\s+w14:\w+="[^"]*"', "", ET.tostring(el, encoding="unicode"))
def styles(z):
    root = ET.fromstring(z.read("word/styles.xml"))
    return {e.get(Wn + "styleId"): "".join(canon(c) for c in e if c.tag in (Wn + "pPr", Wn + "rPr", Wn + "basedOn")) for e in root.iter(Wn + "style")}, canon(root.find(Wn + "docDefaults"))
(ts, tdd), (ds, ddd) = styles(zt), styles(zd)
used = set(re.findall(r'<w:(?:pStyle|rStyle|tblStyle) w:val="([^"]+)"', x))
bad = sorted(k for k in used if ts.get(k) != ds.get(k))
check(tdd == ddd and not bad, A, f"All {len(used)} styles used are the template's exact definitions" + (f"; differ: {bad}" if bad else ""))
if MASTER: check("FF0000" not in x, A, "No red template guidance text left")
# TOC / list page numbers vs the PDF's printed page numbers
def printed(i):
    lines = [l.strip() for l in pages[i].splitlines() if l.strip()]
    for l in lines[:2] + lines[-2:]:
        if re.fullmatch(r"[0-9]+|[ivxlc]+", l): return l
    return None
labels = [printed(i) for i in range(len(pages))]
def page_of(heading, nth=0):
    hits = [labels[i] for i, t in enumerate(pages) if "TABLE OF CONTENTS" not in t for l in t.splitlines() if l.strip() == heading]
    return hits[nth] if len(hits) > nth else None
def pos_of(heading):
    for m in re.finditer(r"<w:p[ >].*?</w:p>", x, re.S):
        if re.sub(r"\s+", " ", clean("".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", m.group(0))))).strip() == heading: return m.end()
    raise ValueError(heading)
def table_after(heading):
    t = x[pos_of(heading):]; return t[t.index("<w:tbl>"):t.index("</w:tbl>")]
toc_tbl = table_after("TABLE OF CONTENTS")
rows = [[clean("".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", c))).strip() for c in re.findall(r"<w:tc>.*?</w:tc>", r, re.S)] for r in re.findall(r"<w:tr[ >].*?</w:tr>", toc_tbl, re.S)]
rows = [r for r in rows if len(r) >= 2 and r[0] and r[1] and r[1] != "Page"]
wrong = []
seen = {}
for label, pg in rows:
    got = page_of(label, seen.get(label, 0)); seen[label] = seen.get(label, 0) + 1
    if got != pg: wrong.append(f"{label}: TOC {pg}, PDF {got}")
check(not wrong, A, f"Table of Contents page numbers match the PDF ({len(rows)} entries)" + (f"; {wrong}" if wrong else ""))
la = table_after("LIST OF APPENDICES")
arows = [[clean("".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", c))).strip() for c in re.findall(r"<w:tc>.*?</w:tc>", r, re.S)] for r in re.findall(r"<w:tr[ >].*?</w:tr>", la, re.S)]
awrong = []
for r in arows:
    if len(r) >= 3 and r[0].isdigit():
        pg_i = next((i for i, t in enumerate(pages) if f"Appendix {r[0]}. {r[1][:20]}" in re.sub(r"\s+", " ", t)), None)
        if pg_i is None or labels[pg_i] != r[2]: awrong.append(f"Appendix {r[0]}: list {r[2]}, PDF {labels[pg_i] if pg_i is not None else 'not found'}")
check(not awrong, A, "List of Appendices page numbers match the PDF" + (f"; {awrong}" if awrong else ""))

# ---------------- 6. what's still yours to fill
hl = re.findall(r'<w:r>(?:(?!</w:r>).)*?<w:highlight w:val="yellow"/>(?:(?!</w:r>).)*?<w:t[^>]*>([^<]*)</w:t>', x, re.S)
warn("To fill", f"{len(hl)} yellow placeholders: " + "; ".join(sorted({clean(h).strip()[:45] for h in hl if h.strip()})))

for s_, a_, m_ in res: print(f"[{s_}] {a_}: {m_}")
print("TOTAL", {k: sum(1 for r in res if r[0] == k) for k in ("PASS", "WARN", "FAIL")}, "| PDF pages:", len(pages))
