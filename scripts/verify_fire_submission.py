# -*- coding: utf-8 -*-
"""Verify the Fire submission DOCX/PDF against Manuscript_fire_v2.md and render pages."""
import collections
import hashlib
import json
import os
import re

import pymupdf as fitz
from docx import Document
from PIL import Image

BASE = r"C:\Users\ThinkBook\Desktop\Fire Safety Journal-施工期火灾大修"
SRC = os.path.join(BASE, "Manuscript_fire_v2.md")
DOCX = os.path.join(BASE, "Manuscript_fire_v2_Fire_submission.docx")
PDF = os.path.join(BASE, "Manuscript_fire_v2_Fire_submission.pdf")
OUTDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pages_fire_v2_submission")
EXPECT_MD_SHA = "e07e7d3884b2c2f55cbab543a96129c6d3386a7e11641f439d8ffb5acd52c8db"
os.makedirs(OUTDIR, exist_ok=True)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def num_tokens(text):
    return re.findall(r"\d+(?:[.,]\d+)*", text)


# ---------- DOCX checks ----------
doc = Document(DOCX)
md = open(SRC, encoding="utf-8").read()
lines = md.splitlines()

doc_text_parts = []
for p in doc.paragraphs:
    if p.text.strip():
        doc_text_parts.append(p.text)
doc_par_text = "\n".join(doc_text_parts)
doc_all_text = doc_par_text
for t in doc.tables:
    for row in t.rows:
        doc_all_text += "\n" + " | ".join(c.text for c in row.cells)

# MD tables to compare cell by cell
md_tables = []
cur = None
in_tables = False
for l in lines:
    s = l.strip()
    if s == "## Tables":
        in_tables = True
        continue
    if s == "## Figures":
        in_tables = False
    if not in_tables:
        continue
    m = re.match(r"^\*\*Table (\d+)\.\*\*", s)
    if m:
        cur = []
        md_tables.append(cur)
        continue
    if cur is not None and s.startswith("|"):
        if re.match(r"^\|[\s\-:|]+\|$", s):
            continue
        cur.append([c.strip() for c in s.strip("|").split("|")])

assert len(doc.tables) == len(md_tables) == 6, (len(doc.tables), len(md_tables))
table_ok = []
for ti, (dt, mt) in enumerate(zip(doc.tables, md_tables), 1):
    drows = [[c.text.replace("\t", " ").strip() for c in row.cells] for row in dt.rows]
    ok = drows == mt
    table_ok.append(ok)
    if not ok:
        print(f"TABLE {ti} MISMATCH")
        for ri, (a, b) in enumerate(zip(drows, mt)):
            if a != b:
                print(" row", ri, "\n  docx:", a, "\n  md  :", b)

# references present
ref_lines = [l.strip() for l in lines[lines.index("## References") + 1:] if l.strip()]
refs_ok = all(re.sub(r"\s+", " ", l) in re.sub(r"\s+", " ", doc_par_text) for l in ref_lines)
if not refs_ok:
    for l in ref_lines:
        if l not in doc_par_text:
            print("REF MISS:", l[:100])

# numeric token multiset (MD vs DOCX all text)
md_nums = collections.Counter(num_tokens(md.replace("**", "")))
doc_nums = collections.Counter(num_tokens(doc_all_text))
only_md = md_nums - doc_nums
only_doc = doc_nums - md_nums

# abstract words in DOCX
abs_par = [p.text for p in doc.paragraphs if p.text.startswith("Abstract: ")]
abstract = abs_par[0][len("Abstract: "):] if abs_par else ""
abs_words = len(abstract.split())

# structure
h2s = [p.text for p in doc.paragraphs if p.runs and p.runs[0].font.size and p.runs[0].font.size.pt == 12 and p.runs[0].bold]
h3s = [p.text for p in doc.paragraphs if p.runs and p.runs[0].font.size and p.runs[0].font.size.pt == 11 and p.runs[0].bold]
n_images = len(doc.inline_shapes)

# captions present & in order relative to the text? check all captions and table numbers
fig_caps = [p.text for p in doc.paragraphs if p.text.startswith("Figure ")]
tab_caps = [p.text for p in doc.paragraphs if re.match(r"^Table \d\.", p.text)]
print("fig captions:", len(fig_caps), "tab captions:", len(tab_caps))

# check no markdown residue
residue = [tok for tok in ("**", "##", "| ---", "|---") if tok in doc_all_text]

# ---------- PDF checks ----------
pdf = fitz.open(PDF)
n_pages = pdf.page_count
page_summary = []
overflow = []
glyph_issues = []
pdf_text_all = []
for i, page in enumerate(pdf):
    t = page.get_text("text")
    pdf_text_all.append(t)
    tlines = [x.strip() for x in t.splitlines() if x.strip()]
    page_summary.append({"page": i + 1, "chars": len(t), "first": " | ".join(tlines[:2])[:100]})
    if "\ufffd" in t:
        glyph_issues.append(i + 1)
    for b in page.get_text("blocks"):
        x0, y0, x1, y1 = b[:4]
        if x0 < 20 or x1 > page.rect.width - 20 or y0 < 18 or y1 > page.rect.height - 18:
            overflow.append({"page": i + 1, "bbox": [round(x0, 1), round(y0, 1), round(x1, 1), round(y1, 1)],
                             "text": b[4][:60].replace("\n", " ")})
    for d in page.get_drawings():
        r = d.get("rect")
        if r and (r.x0 < 20 or r.x1 > page.rect.width - 20):
            overflow.append({"page": i + 1, "draw_bbox": [round(r.x0, 1), round(r.y0, 1), round(r.x1, 1), round(r.y1, 1)]})

pdf_text = "\n".join(pdf_text_all)
pdf_compact = re.sub(r"\s+", " ", pdf_text)
key_vals = ["3,260,908", "1,222,268", "963,329", "99.99%", "12,758", "1.32%", "482", "3.8%",
            "12,912", "1.21%", "803,863", "54.7%", "46.3%", "8.40", "28.6%", "46.8%", "−18.11",
            "81.0%", "81.7%", "141,540", "106,772", "187,400", "66,688", "63,925", "1,805.8",
            "61,574.9", "2.93%", "4,440", "3,070", "1,370", "1,778", "2,597", "2,744", "326", "473",
            "1.461", "1.543", "1.492", "0.011", "28.63", "200", "Highlights"]
key_hits = {k: (k in pdf_compact) for k in key_vals}
key_miss = [k for k, v in key_hits.items() if not v]

# render pages at 110 dpi for Gate A
imgs = []
for i, page in enumerate(pdf):
    pix = page.get_pixmap(dpi=110)
    p = os.path.join(OUTDIR, f"p{i + 1:02d}.png")
    pix.save(p)
for i, page in enumerate(pdf):
    pix = page.get_pixmap(dpi=60)
    p = os.path.join(OUTDIR, f"t{i + 1:02d}.png")
    pix.save(p)
    imgs.append(Image.open(p))
w, h = imgs[0].size
cols = 5
rows = (len(imgs) + cols - 1) // cols
sheet = Image.new("RGB", (cols * w, rows * h), "white")
for i, im in enumerate(imgs):
    sheet.paste(im, ((i % cols) * w, (i // cols) * h))
sheet.save(os.path.join(OUTDIR, "contact_sheet.png"))

report = {
    "md_sha256": sha256(SRC),
    "md_sha_unchanged": sha256(SRC) == EXPECT_MD_SHA,
    "docx_sha256": sha256(DOCX),
    "pdf_sha256": sha256(PDF),
    "docx": {
        "bytes": os.path.getsize(DOCX),
        "paragraphs_nonempty": len(doc_text_parts),
        "tables": len(doc.tables),
        "table_cells_match_md": table_ok,
        "images": n_images,
        "abstract_words": abs_words,
        "references_present": refs_ok,
        "numeric_tokens_md": sum(md_nums.values()),
        "numeric_tokens_docx": sum(doc_nums.values()),
        "numeric_only_in_md": dict(only_md),
        "numeric_only_in_docx": dict(only_doc),
        "markdown_residue": residue,
        "h2_headings": h2s,
        "h3_count": len(h3s),
        "figure_captions": len(fig_caps),
        "table_captions": len(tab_caps),
    },
    "pdf": {
        "pages": n_pages,
        "bytes": os.path.getsize(PDF),
        "page_summary": page_summary,
        "overflow_blocks": overflow[:30],
        "overflow_count": len(overflow),
        "glyph_issue_pages": glyph_issues,
        "key_hits": key_hits,
        "key_miss": key_miss,
        "contact_sheet": os.path.join(OUTDIR, "contact_sheet.png"),
        "pages_dir": OUTDIR,
    },
}
json.dump(report, open(os.path.join(OUTDIR, "verify.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(json.dumps(report, ensure_ascii=False, indent=2))
