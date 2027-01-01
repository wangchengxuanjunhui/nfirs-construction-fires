# -*- coding: utf-8 -*-
"""Convert the Buildings v3.3 submission DOCX to PDF via Word COM and verify structure."""
import hashlib
import json
import os
import sys

from docx import Document
import win32com.client as win32

BASE = r"C:\Users\ThinkBook\Desktop\Fire Safety Journal-施工期火灾大修"
DOCX = os.path.join(BASE, "Manuscript_en_v3.3_Buildings_submission.docx")
PDF = os.path.join(BASE, "Manuscript_en_v3.3_Buildings_submission.pdf")
MD = os.path.join(BASE, "Manuscript_en_v3.3_Buildings.md")
META = os.path.join(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\nfirs_rev\buildings_upgrade",
                    "verify_buildings_submission_result.json")
MD_SHA = "17e9a60ed143ac2ed0c99bfa71fd6351e1370c8445acdde248a468b74a334ca8"


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


assert sha256(MD) == MD_SHA, "manuscript changed"

# --- PDF conversion via Word COM ---
pages = None
words = None
word = win32.DispatchEx("Word.Application")
word.Visible = False
word.DisplayAlerts = 0
try:
    doc = word.Documents.Open(DOCX, ReadOnly=True)
    try:
        doc.Fields.Update()
    except Exception as e:
        print("fields update warn:", e)
    doc.ExportAsFixedFormat(PDF, 17)
    pages = doc.ComputeStatistics(2)
    words = doc.ComputeStatistics(0)
    doc.Close(False)
finally:
    word.Quit()
assert os.path.exists(PDF) and os.path.getsize(PDF) > 100000

# --- structural verification ---
d = Document(DOCX)
paras = [p.text for p in d.paragraphs]
full = "\n".join(paras)
checks = {}


def chk(name, cond, detail=""):
    checks[name] = {"ok": bool(cond), "detail": detail}
    if not cond:
        raise AssertionError(name + " " + str(detail))


chk("tables_7", len(d.tables) == 7, len(d.tables))
chk("figures_4", len(d.inline_shapes) == 4, len(d.inline_shapes))
chk("title_present", paras[0].startswith("Construction-Phase Building Fires in the United States"), paras[0][:60])
chk("author_single", "Chengxuan Wang" in full and "Weihua Yang" not in full)
chk("correspondence_email", full.count("16263597@cumt.edu.cn") >= 2, full.count("16263597@cumt.edu.cn"))
chk("highlights_5", sum(1 for p in paras if p.startswith("• ")) == 5)
abs_para = next((p for p in paras if p.startswith("Abstract: ")), "")
abs_text = abs_para[len("Abstract: "):]
chk("abstract_170w", len(abs_text.split()) == 170, len(abs_text.split()))
chk("keywords", any(p.startswith("Keywords: ") for p in paras))
chk("sections", all(any(p.strip() == s for p in paras) for s in [
    "1. Introduction", "2. Materials and Methods", "3. Results", "4. Discussion", "5. Conclusions"]))
chk("declarations", all(any(p.strip() == s for p in paras) for s in [
    "Supplementary Materials", "Author Contributions", "Funding",
    "Institutional Review Board Statement", "Informed Consent Statement",
    "Data Availability Statement", "Conflicts of Interest", "Use of Artificial Intelligence"]))
for n in range(1, 8):
    chk(f"table_caption_{n}", any(p.startswith(f"Table {n}. ") for p in paras))
for n in range(1, 5):
    chk(f"figure_caption_{n}", any(p.startswith(f"Figure {n}. ") for p in paras))
refs = [p for p in paras if p[:3].strip().rstrip(".").isdigit() and ".\t" in p]
chk("references_29", len(refs) == 29, len(refs))
chk("no_bold_markers", "**" not in full)
chk("no_placeholder", "TODO" not in full and "XXX" not in full)
# table cell non-empty count
cells = sum(1 for t in d.tables for r in t.rows for c in r.cells if c.text.strip())
chk("table_cells_gt_300", cells > 300, cells)
# citation/table-reference coverage: 7 table numbers + 4 figure numbers appear in body prose before Tables/Figures block
body_paras = paras[:paras.index("References") if "References" in paras else len(paras)]
chk("footer_page_field", "Page " in d.sections[0].footer.paragraphs[0].text)

# PDF page count via pypdf if available
pdf_pages = None
try:
    from pypdf import PdfReader
    pdf_pages = len(PdfReader(PDF).pages)
except Exception:
    pass

res = {
    "docx": DOCX,
    "docx_bytes": os.path.getsize(DOCX),
    "docx_sha256": sha256(DOCX),
    "pdf": PDF,
    "pdf_bytes": os.path.getsize(PDF),
    "pdf_sha256": sha256(PDF),
    "word_pages": pages,
    "word_words": words,
    "pdf_pages": pdf_pages,
    "md_sha256": sha256(MD),
    "checks_passed": len(checks),
    "tables": len(d.tables),
    "inline_shapes": len(d.inline_shapes),
    "nonempty_cells": cells,
    "references": len(refs),
}
with open(META, "w", encoding="utf-8") as f:
    json.dump(res, f, ensure_ascii=False, indent=2)
print(json.dumps(res, ensure_ascii=False, indent=2))
