# -*- coding: utf-8 -*-
"""Build the Buildings (MDPI) v3.3 submission DOCX from the validated
Manuscript_en_v3.3_Buildings.md.

Layout follows the MDPI/Buildings Submission Template conventions:
  - A4, 2.5 cm margins, Palatino Linotype 10 pt body, single spacing
  - Title 20 pt bold; author 11 pt; affiliation 9 pt; abstract/keywords 9 pt
  - Highlights bulleted; numbered sections; three-line tables with captions above;
    figures inserted after the paragraph of first mention with captions below
  - MDPI declarations blocks and numbered reference list

Input manuscript is read-only; its SHA-256 is asserted before and after the build.
"""
import hashlib
import json
import os
import re

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

BASE = r"C:\Users\ThinkBook\Desktop\Fire Safety Journal-施工期火灾大修"
MD = os.path.join(BASE, "Manuscript_en_v3.3_Buildings.md")
FIGDIR = os.path.join(BASE, "figures_buildings_v3.3")
OUT = os.path.join(BASE, "Manuscript_en_v3.3_Buildings_submission.docx")
META = os.path.join(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\nfirs_rev\buildings_upgrade",
                    "build_buildings_submission_docx_result.json")
MD_SHA_EXPECTED = "17e9a60ed143ac2ed0c99bfa71fd6351e1370c8445acdde248a468b74a334ca8"

FONT = "Palatino Linotype"
TEXT_WIDTH_CM = 16.0


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def set_font(run, size=10, bold=None, italic=None, color=None):
    run.font.name = FONT
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rfonts.set(qn(attr), FONT)
    run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    if color is not None:
        run.font.color.rgb = color


def add_runs(par, text, size=10, bold=False, italic=False):
    """Add text, honouring **bold** runs if present."""
    for tok in re.split(r"(\*\*[^*]+\*\*)", text):
        if not tok:
            continue
        r = par.add_run()
        if tok.startswith("**") and tok.endswith("**") and len(tok) > 4:
            r.text = tok[2:-2]
            set_font(r, size=size, bold=True, italic=italic)
        else:
            r.text = tok
            set_font(r, size=size, bold=bold, italic=italic)


def para(doc, text="", size=10, bold=False, italic=False, align=None,
         space_before=0, space_after=6, line_spacing=1.0, keep_with_next=False,
         left_indent=None, first_line_indent=None):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.line_spacing = line_spacing
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    if keep_with_next:
        pf.keep_with_next = True
    if left_indent is not None:
        pf.left_indent = Cm(left_indent)
    if first_line_indent is not None:
        pf.first_line_indent = Cm(first_line_indent)
    if align == "center":
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif align == "right":
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    elif align == "justify":
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    else:
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    if text:
        add_runs(p, text, size=size, bold=bold, italic=italic)
    return p


def add_field(par, instr, size=8):
    run = par.add_run()
    set_font(run, size=size)
    f1 = OxmlElement("w:fldChar")
    f1.set(qn("w:fldCharType"), "begin")
    it = OxmlElement("w:instrText")
    it.set(qn("xml:space"), "preserve")
    it.text = " " + instr + " "
    f2 = OxmlElement("w:fldChar")
    f2.set(qn("w:fldCharType"), "end")
    run._r.append(f1)
    run._r.append(it)
    run._r.append(f2)


# ------------------------- parsing -------------------------
raw = open(MD, encoding="utf-8").read()
md_sha = sha256(MD)
assert md_sha == MD_SHA_EXPECTED, f"manuscript SHA changed: {md_sha}"
lines = raw.splitlines()
assert len(lines) == 368, len(lines)

IDX = {name: lines.index(name) for name in [
    "## Highlights", "## Abstract", "## 1. Introduction", "## Tables",
    "## Figures", "## Supplementary Materials", "## References"]}

title = lines[0][2:].strip()
author = lines[2].strip()
affiliation = lines[4].strip()
assert author == "Chengxuan Wang", author
assert "16263597@cumt.edu.cn" in affiliation

# Highlights
highlights = []
for l in lines[IDX["## Highlights"] + 1:IDX["## Abstract"]]:
    if l.strip().startswith("- "):
        highlights.append(l.strip()[2:].strip())
assert len(highlights) == 5, highlights
assert all(len(h) <= 85 for h in highlights), [len(h) for h in highlights]

# Abstract + Keywords
abstract_pars = []
keywords = ""
for l in lines[IDX["## Abstract"] + 1:IDX["## 1. Introduction"]]:
    s = l.strip()
    if not s:
        continue
    if s.startswith("**Keywords:**"):
        keywords = s[len("**Keywords:**"):].strip()
    else:
        abstract_pars.append(s)
assert len(abstract_pars) == 1
abstract = abstract_pars[0]
assert len(abstract.split()) == 170, len(abstract.split())
assert keywords

# Body blocks (headings and paragraphs), lines IDX[Introduction] .. IDX[Tables]
body_blocks = []
cur_p = []
for l in lines[IDX["## 1. Introduction"]:IDX["## Tables"]]:
    s = l.strip()
    if s.startswith("## ") or s.startswith("### "):
        if cur_p:
            body_blocks.append(("p", " ".join(cur_p)))
            cur_p = []
        if s.startswith("### "):
            body_blocks.append(("h3", s[4:].strip()))
        else:
            body_blocks.append(("h2", s[3:].strip()))
    elif not s:
        if cur_p:
            body_blocks.append(("p", " ".join(cur_p)))
            cur_p = []
    else:
        cur_p.append(s)
if cur_p:
    body_blocks.append(("p", " ".join(cur_p)))
assert any(b[0] == "h2" for b in body_blocks)

# Tables (lines IDX[Tables]+1 .. IDX[Figures])
tables = []
cur = None
for l in lines[IDX["## Tables"] + 1:IDX["## Figures"]]:
    s = l.strip()
    if not s:
        continue
    m = re.match(r"^### Table (\d+)\.\s*(.*)$", s)
    if m:
        if cur:
            tables.append(cur)
        cur = {"num": int(m.group(1)), "title": m.group(2).strip(), "rows": [], "notes": []}
        continue
    if cur is None:
        continue
    if s.startswith("|"):
        if re.match(r"^\|[\s\-:|]+\|$", s):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        cur["rows"].append(cells)
    else:
        cur["notes"].append(s)
if cur:
    tables.append(cur)
assert [t["num"] for t in tables] == [1, 2, 3, 4, 5, 6, 7], [t["num"] for t in tables]
assert all(len(t["rows"]) > 1 for t in tables)
assert all(t["notes"] for t in tables)
tmap = {t["num"]: t for t in tables}

# Figures (lines IDX[Figures]+1 .. IDX[Supplementary Materials])
figs = {}
for l in lines[IDX["## Figures"] + 1:IDX["## Supplementary Materials"]]:
    s = l.strip()
    m = re.match(r"^\*\*Figure (\d+)\.\*\*\s*(.*)$", s)
    if m:
        figs[int(m.group(1))] = m.group(2).strip()
assert sorted(figs) == [1, 2, 3, 4], sorted(figs)

# Declarations (lines IDX[Supplementary Materials] .. IDX[References])
decls = []
cur_name = None
cur_pars = []
for l in lines[IDX["## Supplementary Materials"]:IDX["## References"]]:
    s = l.strip()
    if s.startswith("## "):
        if cur_name is not None:
            decls.append((cur_name, cur_pars))
        cur_name = s[3:].strip()
        cur_pars = []
    elif s:
        cur_pars.append(s)
if cur_name is not None:
    decls.append((cur_name, cur_pars))
assert [d[0] for d in decls] == [
    "Supplementary Materials", "Author Contributions", "Funding",
    "Institutional Review Board Statement", "Informed Consent Statement",
    "Data Availability Statement", "Conflicts of Interest",
    "Use of Artificial Intelligence"], [d[0] for d in decls]

# References
refs = []
for l in lines[IDX["## References"] + 1:]:
    s = l.strip()
    if s:
        m = re.match(r"^(\d+)\.\s+(.*)$", s)
        assert m, s[:80]
        refs.append((int(m.group(1)), m.group(2)))
assert [r[0] for r in refs] == list(range(1, 30)), len(refs)

# ------------------------- document -------------------------
doc = Document()
sec = doc.sections[0]
sec.page_width = Cm(21.0)
sec.page_height = Cm(29.7)
sec.left_margin = sec.right_margin = Cm(2.5)
sec.top_margin = sec.bottom_margin = Cm(2.5)
sec.header_distance = Cm(1.2)
sec.footer_distance = Cm(1.2)

normal = doc.styles["Normal"]
normal.font.name = FONT
normal.font.size = Pt(10)
normal.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
normal.paragraph_format.line_spacing = 1.0
normal.paragraph_format.space_after = Pt(6)
normal.paragraph_format.space_before = Pt(0)

# force field update on open
settings = doc.settings.element
uf = OxmlElement("w:updateFields")
uf.set(qn("w:val"), "true")
settings.append(uf)

# core properties
doc.core_properties.title = title
doc.core_properties.author = author
doc.core_properties.subject = "Buildings (MDPI) submission manuscript"
doc.core_properties.comments = "Typeset from Manuscript_en_v3.3_Buildings.md; manuscript text unchanged."

# footer: Page X of Y
fp = sec.footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = fp.add_run("Page ")
set_font(r, size=8, color=RGBColor(0x55, 0x55, 0x55))
add_field(fp, "PAGE", size=8)
r = fp.add_run(" of ")
set_font(r, size=8, color=RGBColor(0x55, 0x55, 0x55))
add_field(fp, "NUMPAGES", size=8)

# --- title block (single author, corresponding author = same author) ---
para(doc, title, size=20, bold=True, align="left", space_before=6, space_after=10, line_spacing=1.08)
p = para(doc, "", size=11, space_before=0, space_after=4)
add_runs(p, author + " *", size=11)
p2 = para(doc, "", size=9, space_before=0, space_after=4)
add_runs(p2, affiliation, size=9)
p3 = para(doc, "", size=9, space_before=0, space_after=12)
add_runs(p3, "* Correspondence: 16263597@cumt.edu.cn", size=9)

# --- Highlights ---
para(doc, "Highlights", size=10, bold=True, space_before=4, space_after=3, keep_with_next=True)
for h in highlights:
    hp = para(doc, "", size=9, space_before=0, space_after=1, left_indent=0.55)
    hp.paragraph_format.first_line_indent = Cm(-0.45)
    add_runs(hp, "• " + h, size=9)

# --- Abstract ---
ap = para(doc, "", size=9, align="justify", space_before=8, space_after=4, line_spacing=1.05)
add_runs(ap, "Abstract: ", size=9, bold=True)
add_runs(ap, abstract, size=9)
kp = para(doc, "", size=9, space_before=0, space_after=8, line_spacing=1.05)
add_runs(kp, "Keywords: ", size=9, bold=True)
add_runs(kp, keywords, size=9)

# --- tables & figures helpers ---
COL_WIDTHS = {
    1: [0.92, 1.65, 1.50, 1.78, 1.40, 1.15, 1.62, 1.38, 1.40, 1.52],
    2: [3.30, 3.50, 4.40, 4.60],
    3: [4.20, 1.45, 2.55, 5.60],
    4: [4.55, 4.15, 4.10, 3.00],
    5: [0.90, 2.00, 2.25, 2.55, 2.55, 1.75, 2.30],
    6: [4.55, 2.90, 4.15, 4.30],
    7: [3.55, 3.45, 2.60, 1.30, 4.90],
}
FONT_SIZE = {1: 6.8, 2: 7.6, 3: 8.0, 4: 7.9, 5: 7.5, 6: 7.6, 7: 7.3}
LEFT_COLS = {
    1: {0},
    2: {0, 1, 3},
    3: {0, 3},
    4: {0},
    5: {0},
    6: {0, 1, 3},
    7: {0, 1, 4},
}


def set_cell_border(cell, **kwargs):
    tcPr = cell._tc.get_or_add_tcPr()
    tcB = tcPr.find(qn("w:tcBorders"))
    if tcB is None:
        tcB = OxmlElement("w:tcBorders")
        tcPr.append(tcB)
    for edge in ("top", "bottom", "left", "right", "insideH", "insideV"):
        if edge in kwargs:
            el = tcB.find(qn("w:" + edge))
            if el is None:
                el = OxmlElement("w:" + edge)
                tcB.append(el)
            for k, v in kwargs[edge].items():
                el.set(qn("w:" + k), v)


def set_cell_margins(table, left=40, right=40, top=10, bottom=10):
    tblPr = table._tbl.tblPr
    mar = OxmlElement("w:tblCellMar")
    for edge, val in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        e = OxmlElement("w:" + edge)
        e.set(qn("w:w"), str(val))
        e.set(qn("w:type"), "dxa")
        mar.append(e)
    tblPr.append(mar)


def add_table(doc, t):
    num = t["num"]
    ncol = max(len(r) for r in t["rows"])
    assert all(len(r) == ncol for r in t["rows"]), (num, [len(r) for r in t["rows"]])
    cap = para(doc, "", size=8.5, space_before=8, space_after=3, keep_with_next=True, line_spacing=1.05)
    cap.paragraph_format.keep_together = True
    add_runs(cap, f"Table {num}.", size=8.5, bold=True)
    add_runs(cap, " " + t["title"], size=8.5)
    tbl = doc.add_table(rows=len(t["rows"]), cols=ncol)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    tblPr = tbl._tbl.tblPr
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblPr.append(layout)
    widths = COL_WIDTHS[num]
    assert len(widths) == ncol, (num, ncol)
    scale = TEXT_WIDTH_CM / sum(widths)
    widths = [w * scale for w in widths]
    for ci, w in enumerate(widths):
        tbl.columns[ci].width = Cm(w)
    fs = FONT_SIZE[num]
    for ri, row in enumerate(t["rows"]):
        trPr = tbl.rows[ri]._tr.get_or_add_trPr()
        trPr.append(OxmlElement("w:cantSplit"))
        if ri == 0:
            trPr.append(OxmlElement("w:tblHeader"))
        is_group = ri > 0 and bool(row[0]) and all(not c for c in row[1:])
        for ci in range(ncol):
            cell = tbl.cell(ri, ci)
            cell.width = Cm(widths[ci])
            txt = row[ci].replace("**", "")
            cell.text = ""
            cp = cell.paragraphs[0]
            cp.paragraph_format.line_spacing = 1.0
            cp.paragraph_format.space_before = Pt(1)
            cp.paragraph_format.space_after = Pt(1)
            if ci in LEFT_COLS[num] or is_group:
                cp.alignment = WD_ALIGN_PARAGRAPH.LEFT
            else:
                cp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            add_runs(cp, txt, size=fs, bold=(ri == 0 or is_group))
            set_cell_border(cell, left={"val": "nil"}, right={"val": "nil"},
                            top={"val": "nil"}, bottom={"val": "nil"})
            if ri == 0:
                set_cell_border(cell, top={"val": "single", "sz": "12", "space": "0", "color": "000000"},
                                bottom={"val": "single", "sz": "6", "space": "0", "color": "000000"})
            if ri == len(t["rows"]) - 1:
                set_cell_border(cell, bottom={"val": "single", "sz": "12", "space": "0", "color": "000000"})
    set_cell_margins(tbl)
    for ni, note in enumerate(t["notes"]):
        np_ = para(doc, "", size=8, align="justify", space_before=2, space_after=4, line_spacing=1.0)
        np_.paragraph_format.keep_together = True
        if ni < len(t["notes"]) - 1:
            np_.paragraph_format.keep_with_next = True
        add_runs(np_, note, size=8)


def add_figure(doc, n):
    img = os.path.join(FIGDIR, f"Figure{n}.png")
    assert os.path.exists(img), img
    ip = doc.add_paragraph()
    ip.alignment = WD_ALIGN_PARAGRAPH.CENTER
    ip.paragraph_format.space_before = Pt(8)
    ip.paragraph_format.space_after = Pt(2)
    ip.paragraph_format.keep_with_next = True
    width_cm = 14.5 if n in (1, 2, 3) else 15.2
    ip.add_run().add_picture(img, width=Cm(width_cm))
    cap = para(doc, "", size=8.5, align="justify", space_before=0, space_after=10, line_spacing=1.05)
    cap.paragraph_format.keep_together = True
    add_runs(cap, f"Figure {n}.", size=8.5, bold=True)
    add_runs(cap, " " + figs[n], size=8.5)


inserted_tables = set()
inserted_figures = set()


def flush_mentions(doc, text):
    """Insert table/figure at its first mention, in order of appearance."""
    hits = []
    for m in re.finditer(r"\b(Table|Figure)\s+(\d+)\b", text):
        kind = m.group(1)
        num = int(m.group(2))
        if kind == "Table" and num in tmap and num not in inserted_tables:
            hits.append((m.start(), "Table", num))
        if kind == "Figure" and num in figs and num not in inserted_figures:
            hits.append((m.start(), "Figure", num))
    hits.sort()
    for _, kind, num in hits:
        if kind == "Table":
            if num in inserted_tables:
                continue
            add_table(doc, tmap[num])
            inserted_tables.add(num)
        else:
            if num in inserted_figures:
                continue
            add_figure(doc, num)
            inserted_figures.add(num)


# --- body ---
for kind, text in body_blocks:
    if kind == "h2":
        para(doc, text, size=12, bold=True, space_before=12, space_after=4, keep_with_next=True)
    elif kind == "h3":
        para(doc, text, size=11, bold=True, space_before=8, space_after=3, keep_with_next=True)
    else:
        para(doc, text, size=10, align="justify", space_before=0, space_after=6, line_spacing=1.0)
        flush_mentions(doc, text)

missing_tables = sorted(set(tmap) - inserted_tables)
missing_figures = sorted(set(figs) - inserted_figures)
assert not missing_tables, missing_tables
assert not missing_figures, missing_figures

# --- declarations ---
for name, pars in decls:
    para(doc, name, size=11, bold=True, space_before=10, space_after=3, keep_with_next=True)
    for txt in pars:
        para(doc, txt, size=9.5, align="justify", space_before=0, space_after=4, line_spacing=1.05)

# --- references ---
para(doc, "References", size=12, bold=True, space_before=12, space_after=5, keep_with_next=True)
for num, txt in refs:
    rp = para(doc, "", size=8.6, align="left", space_before=0, space_after=2.0, line_spacing=1.0)
    rp.paragraph_format.left_indent = Cm(0.6)
    rp.paragraph_format.first_line_indent = Cm(-0.6)
    add_runs(rp, f"{num}.\t{txt}", size=8.6)
    pPr = rp._p.get_or_add_pPr()
    tabs = OxmlElement("w:tabs")
    tab = OxmlElement("w:tab")
    tab.set(qn("w:val"), "left")
    tab.set(qn("w:pos"), str(int(0.6 * 567)))
    tabs.append(tab)
    pPr.append(tabs)

doc.save(OUT)
sha_after = sha256(MD)
assert sha_after == MD_SHA_EXPECTED
result = {
    "docx": OUT,
    "docx_bytes": os.path.getsize(OUT),
    "docx_sha256": sha256(OUT),
    "md_sha256": md_sha,
    "md_sha256_unchanged": sha_after == md_sha,
    "title": title,
    "author": author,
    "tables": {t["num"]: [len(t["rows"]), len(t["rows"][0])] for t in tables},
    "figures": sorted(figs),
    "inserted_tables": sorted(inserted_tables),
    "inserted_figures": sorted(inserted_figures),
    "declarations": [d[0] for d in decls],
    "references": len(refs),
    "abstract_words": len(abstract.split()),
    "highlights": len(highlights),
    "keywords": keywords,
}
with open(META, "w", encoding="utf-8") as f:
    json.dump(result, f, ensure_ascii=False, indent=2)
print(json.dumps(result, ensure_ascii=False, indent=2))
