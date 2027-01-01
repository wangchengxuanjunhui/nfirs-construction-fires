# -*- coding: utf-8 -*-
"""Independent verification of Manuscript_en_v3.3_Buildings.md (R-08 step 3, v3.3 Gate B v3.2 re-review P1/P2 fixes).
Reads the manuscript and the frozen upgrade_v3_decision_data.json; asserts structure,
key decision numbers, table/figure mapping, references, author block and no placeholders.
"""
import json, re, hashlib
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
MAT = Path(r"C:\Users\ThinkBook\Desktop\Fire Safety Journal-施工期火灾大修")
OUT = ROOT / r"_src\nfirs_rev\buildings_upgrade"
md_path = MAT / "Manuscript_en_v3.3_Buildings.md"
md = md_path.read_text(encoding="utf-8")
js = json.loads((OUT / "upgrade_v3_decision_data.json").read_text(encoding="utf-8"))

checks = []
def ok(name, cond, detail=""):
    checks.append((name, bool(cond), detail))
    if not cond:
        raise AssertionError(f"{name}: {detail}")

# 1 copies identical
other = OUT / "Manuscript_en_v3.3_Buildings.md"
h1 = hashlib.sha256(md.encode("utf-8")).hexdigest()
ok("two copies identical", other.read_bytes() == md_path.read_bytes(), h1)
ok("nonempty size > 55000", len(md.encode("utf-8")) > 55000, len(md.encode("utf-8")))

# 2 title and authorship
ok("title", md.startswith("# Construction-Phase Building Fires in the United States, 2019–2025: Applicable-Denominator Counts, NFIRS Building-Status Validity, and Decision Benchmarks for Construction Fire Safety"))
ok("single author block", "Chengxuan Wang" in md and "16263597@cumt.edu.cn" in md and "0009-0002-9609-2968" in md)
ok("no Yang / QQ", "Weihua Yang" not in md and "wcx15905213607" not in md)
ok("no placeholder", not re.search(r"\b(TODO|TBD|XXX|待补|占位)\b", md, re.I))

# 3 abstract
m_abs = re.search(r"## Abstract\n\n(.*?)\n\n\*\*Keywords", md, re.S)
ok("abstract exists", bool(m_abs))
words = len(m_abs.group(1).split())
ok("abstract <= 200 words", words <= 200, words)
ab = m_abs.group(1)
for token in ["3.385", "97.4%", "366.9", "153.1", "57.9%", "69.7%", "12,758", "99.99%", "963,329"]:
    ok(f"abstract token {token}", token in ab)
kw = re.search(r"\*\*Keywords:\*\* (.*)", md).group(1)
ok("6 keywords", len([x for x in kw.split(";") if x.strip()]) == 6, kw)

# 4 heading structure
heads = re.findall(r"(?m)^(#{2,3}) (.+)$", md)
h2 = [t for lvl, t in heads if lvl == "##"]
h3 = [t for lvl, t in heads if lvl == "###"]
ok("H2 includes 1-5", all(any(t.startswith(f"{n}. ") for t in h2) for n in range(1, 6)), h2[:8])
for n in ["2.1.", "2.2.", "2.3.", "2.4.", "2.5.", "2.6."]:
    ok(f"H3 {n}", any(t.startswith(n) for t in h3))
for n in [f"3.{i}." for i in range(1, 9)] + [f"4.{i}." for i in range(1, 8)]:
    ok(f"H3 {n}", any(t.startswith(n) for t in h3))
ok("new 2.6 heading", any("Benchmark and Decision-Quantity Definitions" in t for t in h3))

# 5 decision numbers from JSON present in text
vals = [
    "12,758", "963,329", "3,260,908", "0.39%", "39.1", "70.5%", "3.385",
    "1.32%", "132.4", "130.2", "134.7", "0.05%", "482", "328", "154", "12,912", "1.21%",
    "3.8%", "12,430", "97.4%", "1,775.7", "26.5", "2.15", "2.21",
    "141,540", "65,691", "63,925", "20.13", "19.26", "21.01", "366.9", "351.1", "382.8",
    "8.40", "7.53", "9.27", "153.1", "137.2", "168.9", "0.63", "0.19", "1.10", "11.5", "3.4", "20.1",
    "967.7", "138.2", "12.7", "1.82", "76.1", "99%", "66,688", "75,849", "997",
    "1,778.0", "5,334", "1,822.6", "2,597", "2,744", "2,662", "2,812", "3,070",
    "4,440", "1,370", "1.727", "57.9%", "1.684", "59.4%", "13,546", "1,935.1", "1.586", "63.0%",
    "1.4605", "1.5430", "1.4925", "10.6%", "15.4%", "8.4%", "13.3%", "326", "473",
    "258.0", "370", "1.434", "69.7%", "2.93%", "0.07", "1,740", "956", "637", "147",
    "803,863", "1,081,478", "33.2%", "118,246",
]
for v in vals:
    ok(f"number {v}", v in md, v)
# cross-check JSON anchors
ok("json checks 0 failed", js["checks"]["failed"] == 0 and js["checks"]["n"] == 31)
ok("raw denom n match", "3,260,908" in md and js["naive_benchmarks"]["raw_structure_denominator"]["n"] == 3260908)
ok("factor match", "3.385" in md and js["naive_benchmarks"]["understatement_factor"] == 3.385)

# 5b v3.3 Gate B v3.2 re-review P1/P2 fix checks
ok("v3.3 P1-1 wording", "Excess" not in md and "Detection gap" not in md and "event-difference count" in md)
ok("v3.3 P1-2 wording", "decision band" not in md and "decision band" not in md.lower() and md.count("skew-sensitivity band") >= 8)
ok("v3.3 P1-3 scaling caveat", md.count("national all-fire factors") == 3 and md.count("not a direct measure of underreporting") == 2)
ok("v3.3 P2 record-type composition", "Record-Type Composition" in md and "record-type composition" in md)
ok("v3.3 P2 type 110 zero", md.count("No type 110 record") == 2)
ok("v3.3 P2 Table 5 rounding", "US$1,805,768,902" in md and "US$1,805.7 million" in md)
ok("v3.3 P2 Table 6 context row", "NFPA 2017–2021 total (context only; includes confined)" in md)

# 6 tables headings & captions mapping
tab_heads = re.findall(r"(?m)^### Table (\d+)\. (.+)$", md)
ok("7 table headings", [int(x) for x, _ in tab_heads] == [1, 2, 3, 4, 5, 6, 7], tab_heads)
cap = {int(x): y for x, y in tab_heads}
ok("T1 annual", "Structure fires" in cap[1])
ok("T2 benchmarks", "Naive benchmarks" in cap[2])
ok("T3 crosstab", "Cross-tabulation" in cap[3])
ok("T4 characteristics", "Characteristics" in cap[4])
ok("T5 loss by year", "property and contents loss by year" in cap[5])
ok("T6 external", "External independent comparison" in cap[6])
ok("T7 trends", "Annual trend models" in cap[7])
tab_first = []
for x in [int(x) for x in re.findall(r"Table (\d+)", md[:md.index("## Tables")])]:
    if x not in tab_first:
        tab_first.append(x)
ok("table citation order 1-7", tab_first == [1, 2, 3, 4, 5, 6, 7], tab_first)

# 7 figures
figs = re.findall(r"(?m)^\*\*Figure (\d+)\.\*\*", md)
ok("4 figures", figs == ["1", "2", "3", "4"], figs)
body = md[:md.index("## Tables")] + md[md.index("## Figures"):md.index("## References")]
fig_cites = [int(x) for x in re.findall(r"Figure (\d+)", body)]
fig_first = []
for x in fig_cites:
    if x not in fig_first:
        fig_first.append(x)
ok("figure first-citation order", fig_first == [1, 2, 3, 4], fig_first)

# 8 references and citation coverage
refs_sec = md[md.index("## References"):]
ref_lines = [l for l in refs_sec.splitlines() if re.match(r"^\d+\. ", l)]
ok("29 references", len(ref_lines) == 29, len(ref_lines))
for doi in ["10.3390/buildings14113372", "10.3390/buildings15193453", "10.3390/buildings16102013", "10.3390/buildings16132655"]:
    ok(f"Buildings DOI {doi}", doi in refs_sec)
cited = set()
for grp in re.findall(r"\[([0-9,\-–\s]+)\]", body):
    for part in grp.replace("–", "-").split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-", 1)
            if a.strip().isdigit() and b.strip().isdigit():
                cited.update(range(int(a), int(b) + 1))
        elif part.isdigit():
            cited.add(int(part))
missing = [n for n in range(1, 30) if n not in cited]
ok("every ref cited in text", not missing, missing)
for n in ["[5,6]", "[5]", "[6]", "[7]", "[23]"]:
    ok(f"Buildings citation {n}", n in body)

# 8b reference numbers in first-citation order
_c = []
for m in re.finditer(r"\[([0-9,\u2013\-\s]+)\]", body):
    for part in m.group(1).replace("\u2013", "-").split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-", 1)
            if a.strip().isdigit() and b.strip().isdigit():
                for k in range(int(a), int(b) + 1):
                    _c.append(k)
        elif part.isdigit():
            _c.append(int(part))
_first = []
for k in _c:
    if k not in _first:
        _first.append(k)
ok("reference first-citation order 1..29", _first == list(range(1, 30)), _first)

# 9 declarations / MDPI statements / AI disclosure
for key in ["Author Contributions", "Funding", "Institutional Review Board Statement", "Informed Consent Statement",
            "Data Availability Statement", "Conflicts of Interest", "Use of Artificial Intelligence"]:
    ok(f"declaration {key}", f"## {key}" in md)
ok("AI statement updated", "assembling tables" in md and "recomputed independently" in md)
ok("repository URL", "https://github.com/wangchengxuanjunhui/nfirs-construction-fires" in md)
ok("no v2 heading", "a Measurement-Validity Audit of NFIRS Building Status, and Comparison with Buildings in Normal Use" not in md)

res = {"checks": len(checks), "failed": sum(1 for _, c, _ in checks if not c), "bytes": len(md.encode("utf-8")), "sha256": h1, "abstract_words": words}
(OUT / "verify_manuscript_v3_3.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(res, ensure_ascii=False))
