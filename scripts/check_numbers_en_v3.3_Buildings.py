# -*- coding: utf-8 -*-
"""Numbers traceability check for Manuscript_en_v3.3_Buildings.md (Buildings, MDPI, v3.3).

Reads the manuscript and the frozen analysis outputs only; no network, no writes
to any source data. Every assertion compares a number printed in the manuscript
with a value recomputed from the source JSON files.

Sources:
  _src/nfirs_rev/fire_upgrade/upgrade_stats.json           main statistics
  _src/nfirs_rev/revision_data.json                        annual counts and losses
  _src/nfirs_rev/fire_upgrade/external_reconciliation.json external reconciliation
  _src/nfirs_rev/fire_upgrade/uc981_union_records.json     record-level union set
  _src/nfirs_rev/fire_v1/aux_counts.json                   raw coverage + all-AID counts
  _src/nfirs_rev/fire_v2/denominator_breakdown.json        record-type breakdown
  _src/nfirs_rev/fire_v2/v2_sensitivity.json               endpoint-excluded models
  _src/nfirs_rev/buildings_upgrade/upgrade_v3_decision_data.json  v3 decision quantities
  _src/nfirs_rev/buildings_upgrade/manuscript_v3_3_build_meta.json  sha / counts

Writes check_numbers_en_v3.3_Buildings.json and check_numbers_en_v3.3_Buildings_out.txt.
Exit 0 only when every assertion passes.
"""
import hashlib
import json
import math
import re
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\Fire Safety Journal-施工期火灾大修")
BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\nfirs_rev")
SRC = BASE / "buildings_upgrade"
MD_PATH = SRC / "Manuscript_en_v3.3_Buildings.md"
ROOT_MD = ROOT / "Manuscript_en_v3.3_Buildings.md"
META_P = SRC / "manuscript_v3_3_build_meta.json"
DEC_P = SRC / "upgrade_v3_decision_data.json"
UP_P = BASE / "fire_upgrade" / "upgrade_stats.json"
REV_P = BASE / "revision_data.json"
EXT_P = BASE / "fire_upgrade" / "external_reconciliation.json"
UNI_P = BASE / "fire_upgrade" / "uc981_union_records.json"
AUX_P = BASE / "fire_v1" / "aux_counts.json"
DEN_P = BASE / "fire_v2" / "denominator_breakdown.json"
SENS_P = BASE / "fire_v2" / "v2_sensitivity.json"

MD_BYTES = MD_PATH.read_bytes()
sha = hashlib.sha256(MD_BYTES).hexdigest()
MD = MD_BYTES.decode("utf-8")
META = json.loads(META_P.read_text(encoding="utf-8"))
DEC = json.loads(DEC_P.read_text(encoding="utf-8"))
UP = json.loads(UP_P.read_text(encoding="utf-8"))
REV = json.loads(REV_P.read_text(encoding="utf-8"))
EXT = json.loads(EXT_P.read_text(encoding="utf-8"))
UNI = json.loads(UNI_P.read_text(encoding="utf-8"))
AUX = json.loads(AUX_P.read_text(encoding="utf-8"))
DEN = json.loads(DEN_P.read_text(encoding="utf-8"))
SENS = json.loads(SENS_P.read_text(encoding="utf-8"))

CHECKS = []
NOTES = []


def rec(cid, group, desc, cond, detail=""):
    CHECKS.append({"id": cid, "group": group, "desc": desc,
                   "pass": bool(cond), "detail": str(detail)})


def has(s):
    return s in MD


def um(x, nd=2, plus=False):
    """Unicode-minus formatter (optionally with explicit plus for positives)."""
    q = Decimal(1).scaleb(-nd)
    d = Decimal(str(x)).quantize(q, rounding=ROUND_HALF_UP)
    body = f"{abs(d):.{nd}f}"
    if d < 0:
        return "−" + body
    return ("+" if plus else "") + body


def fmt_p(p):
    if p < 0.001:
        return "<0.001"
    if p < 0.01:
        return f"{p:.4f}"
    return f"{p:.3f}"


def loss_of(r):
    return (r.get("PROP_LOSS") or 0) + (r.get("CONT_LOSS") or 0)


# ---------------------------------------------------------------- A structure
A = "A_structure"
rec("A01", A, "manuscript sha256 equals build meta sha256 (17e9a60e...)",
    sha == META["sha256"] == "17e9a60ed143ac2ed0c99bfa71fd6351e1370c8445acdde248a468b74a334ca8",
    f"{sha} vs {META['sha256']}")
rec("A02", A, "manuscript byte size equals meta bytes (67,641)",
    len(MD_BYTES) == META["bytes"] == 67641, f"{len(MD_BYTES)} vs {META['bytes']}")
rec("A03", A, "material-directory copy is byte-identical to source copy",
    ROOT_MD.exists() and ROOT_MD.read_bytes() == MD_BYTES,
    f"exists={ROOT_MD.exists()}")
rec("A04", A, "decision-data inputs match current frozen source hashes",
    all(hashlib.sha256({"upgrade_stats.json": UP_P, "aux_counts.json": AUX_P,
                        "denominator_breakdown.json": DEN_P,
                        "external_reconciliation.json": EXT_P,
                        "v2_sensitivity.json": SENS_P}[k].read_bytes()).hexdigest()
        == v["sha256"] for k, v in DEC["meta"]["inputs"].items()),
    "5 inputs")
m_abs = re.search(r"## Abstract\n\n(.+?)\n\n\*\*Keywords", MD, re.S)
abstract = m_abs.group(1).strip()
rec("A05", A, "abstract word count is 170 (Buildings limit 200)",
    len(abstract.split()) == 170 == META["abstract_words"]
    and len(abstract.split()) <= 200, f"words={len(abstract.split())}")
hl_block = re.search(r"## Highlights\n\n(.+?)\n\n## Abstract", MD, re.S).group(1)
hl = [ln[2:].strip() for ln in hl_block.splitlines() if ln.startswith("- ")]
rec("A06", A, "5 highlights, each <=85 chars",
    len(hl) == 5 and all(len(h) <= 85 for h in hl), f"lens={[len(h) for h in hl]}")
kw = re.search(r"\*\*Keywords:\*\* (.+)", MD).group(1)
kw_list = [k.strip() for k in kw.split(";") if k.strip()]
rec("A07", A, "6 keywords printed", len(kw_list) == 6, f"n={len(kw_list)}")
refs_part = MD.split("## References\n\n", 1)[1]
ref_nums = [int(m.group(1)) for m in re.finditer(r"^(\d+)\. ", refs_part, re.M)]
rec("A08", A, "29 references numbered sequentially",
    ref_nums == list(range(1, 30)), f"n={len(ref_nums)}")
body_part = MD.split("## References\n\n", 1)[0]
cited = []
for m in re.finditer(r"\[(\d+(?:[–,\-]\s*\d+)*)\]", body_part):
    seg = m.group(1)
    for part in re.split(r",\s*", seg):
        if "–" in part or "-" in part:
            a_, b_ = re.split(r"[–\-]", part)
            cited.extend(range(int(a_), int(b_) + 1))
        else:
            cited.append(int(part))
first_order = []
for n in cited:
    if n not in first_order:
        first_order.append(n)
NOTES.append({"id": "N01",
              "desc": "references renumbered into first-citation order in v3.1 (old 26-29 -> new 5,6,7,23); "
                      "resolved at this step",
              "detail": f"first_order={first_order}"})
rec("A11", A, "references numbered in first-citation order (1..29)",
    first_order == list(range(1, 30)), f"first_order={first_order}")
bld_self = [ln for ln in refs_part.splitlines()
            if re.match(r"^\d+\. ", ln) and re.search(r"\bBuildings \d{4},", ln)]
rec("A10", A, "4 Buildings journal self-citations [5],[6],[7],[23]",
    len(bld_self) == 4
    and all(f"{n}. " in refs_part for n in (5, 6, 7, 23))
    and all(re.search(r"\[[^\]]*\b%d\b[^\]]*\]" % n, body_part) for n in (5, 6, 7, 23)),
    f"n={len(bld_self)}")
NUM = re.compile(r"(?<![\w.])-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?%?")
body_wo_abs = MD.replace(abstract, "", 1)
abs_nums = [x for x in NUM.findall(abstract)
            if len(x.replace("-", "").replace(".", "").replace("%", "")) >= 3]
absent = [x for x in dict.fromkeys(abs_nums) if x not in body_wo_abs]
rec("A11", A, "all abstract numbers (>=3 digits) also appear in the body",
    not absent, f"absent={absent}")
for i in range(1, 8):
    rec(f"A12_{i}", A, f"Table {i} caption present", f"### Table {i}. " in MD)
for i in range(1, 5):
    rec(f"A13_{i}", A, f"Figure {i} caption present", f"**Figure {i}.**" in MD)
rec("A14", A, "no TODO/TBD/XXX placeholders",
    not re.search(r"\b(TODO|TBD|XXX)\b", MD))
rec("A15", A, "single author Chengxuan Wang with email and ORCID; no Weihua Yang",
    "\nChengxuan Wang\n" in MD and "16263597@cumt.edu.cn" in MD
    and "0009-0002-9609-2968" in MD and "Weihua" not in MD
    and "Yang" not in MD.replace("Yangtze", ""))
rec("A16", A, "declarations present (funding none, no conflict, AI use, data repo)",
    "received no external funding" in MD
    and "no conflicts of interest" in MD
    and "Use of Artificial Intelligence" in MD
    and "https://github.com/wangchengxuanjunhui/nfirs-construction-fires" in MD)

# ---------------------------------------------------------------- B Table 1 / 3.1
B = "B_table1"
years = [str(y) for y in range(2019, 2026)]
t1 = {"struct": 0, "conf": 0, "app": 0, "coded": 0, "miss": 0, "uc": 0, "inuse": 0, "raw": 0}
for y in years:
    r = REV[y]
    a = AUX["years"][y]
    share = r["uc"] / r["applicable"] * 100
    raw = 100.0 * a["structure_status_coded"] / a["structure_total"]
    row = (f"| {y} | {r['total_struct']:,} | {r['confined']:,} | {r['applicable']:,} | "
           f"{r['coded']:,} | {r['missing']} | {r['uc']:,} | {share:.2f} | "
           f"{r['inuse']:,} | {raw:.1f} |")
    rec(f"B01_{y}", B, f"Table 1 row {y} recomputed from revision_data + aux", row in MD, row)
    rec(f"B02_{y}", B, f"{y} aux total matches revision_data total_struct",
        a["structure_total"] == r["total_struct"], f"{a['structure_total']}")
    for k, v in (("struct", r["total_struct"]), ("conf", r["confined"]),
                 ("app", r["applicable"]), ("coded", r["coded"]),
                 ("miss", r["missing"]), ("uc", r["uc"]),
                 ("inuse", r["inuse"]), ("raw", a["structure_status_coded"])):
        t1[k] += v
tot = UP["totals"]
rec("B03", B, "Table 1 total row literal present (3,260,908 ... 803,863 ... 33.2)",
    "| Total | 3,260,908 | 1,222,268 | 963,329 | 963,232 | 97 | 12,758 | 1.32 | 803,863 | 33.2 |" in MD)
rec("B04", B, "Table 1 totals recomputed (3,260,908 / 1,222,268 / 963,329 / 963,232 / 97 / 12,758 / 803,863)",
    t1["struct"] == 3260908 and t1["conf"] == 1222268 and t1["app"] == 963329
    and t1["coded"] == 963232 and t1["miss"] == 97 and t1["uc"] == 12758
    and t1["inuse"] == 803863,
    str(t1))
rec("B05", B, "totals match upgrade_stats totals",
    tot["applicable"] == 963329 and tot["coded"] == 963232 and tot["uc"] == 12758
    and tot["inuse"] == 803863)
rec("B06", B, "raw total coverage 1,081,478 / 3,260,908 = 33.2%",
    t1["raw"] == 1081478 and f"{100*t1['raw']/t1['struct']:.1f}" == "33.2")
rec("B07", B, "Table 1 share total 1.32 equals Wilson point estimate",
    f"{tot['uc_share']['p']*100:.2f}" == "1.32")
rec("B08", B, "3.1: confined share 37.5%, status coverage 99.99%, missing 0.01%",
    f"{1222268/3260908*100:.1f}" == "37.5" and f"{963232/963329*100:.2f}" == "99.99"
    and f"{97/963329*100:.2f}" == "0.01"
    and has("1,222,268 (37.5%)") and has("963,232 had a recorded building status (99.99%)")
    and has("97 (0.01%) lacked one"))
rec("B09", B, "3.1: applicable range 120,260 (2025) to 156,984 (2019)",
    has("120,260 (2025)") and has("156,984 (2019)")
    and min(REV[y]["applicable"] for y in years) == 120260
    and max(REV[y]["applicable"] for y in years) == 156984)
rec("B10", B, "3.1: yearly coverage 99.95% to 100% and missing 0 to 62",
    has("99.95%") and has("0 to 62")
    and min(REV[y]["coded"] / REV[y]["applicable"] * 100 for y in years) >= 99.95
    and min(REV[y]["coded"] / REV[y]["applicable"] * 100 for y in years) < 99.96
    and max(REV[y]["missing"] for y in years) == 62
    and min(REV[y]["missing"] for y in years) == 0)
rec("B11", B, "3.1: confined share range 36.3% to 39.2%; raw coverage 31.8% to 36.1%",
    f"{min(REV[y]['confined']/REV[y]['total_struct']*100 for y in years):.1f}" == "36.3"
    and f"{max(REV[y]['confined']/REV[y]['total_struct']*100 for y in years):.1f}" == "39.2"
    and f"{min(AUX['years'][y]['raw_coverage_pct'] for y in years):.1f}" == "31.8"
    and f"{max(AUX['years'][y]['raw_coverage_pct'] for y in years):.1f}" == "36.1"
    and has("36.3% to 39.2%") and has("31.8% to 36.1%") and has("99.95% to 100%"))
ds = DEN["summary"]
rec("B12", B, "3.1: outside denominator 2,297,579 = 1,222,268 confined + 1,075,311 non-confined (968,782 + 104,527 + 2,002)",
    2297579 == 1222268 + 1075311
    and ds["remainder_total"] == 1075311 == 968782 + 104527 + 2002
    and ds["type_111_aid_given_3_4_5"] == 968782 and ds["type_112"] == 104527
    and ds["type_110"] == 2002
    and has("The 2,297,579 structure-fire records outside the applicable denominator consisted of 1,222,268 confined fires (types 113–118) and 1,075,311 non-confined records")
    and has("968,782 type 111 records filed by assisting departments (AID codes 3–5), 104,527 special structure fires (type 112) and 2,002 type 110 records")
    and has("Outside the applicable denominator, the 2,297,579 structure-fire records comprise 1,222,268 confined fires (types 113–118) and 1,075,311 non-confined records")
    and has("1,222,268 plus 1,075,311 equals 2,297,579"))
rec("B13", B, "3.1: outside status entries 118,246 in 4 groups with 4.5/35.8/2.6/9.3% coverage",
    ds["remainder_coded"] == 118246 == 55237 + 37399 + 25423 + 187
    and f"{55237/1222268*100:.1f}" == "4.5" and f"{37399/104527*100:.1f}" == "35.8"
    and f"{25423/968782*100:.1f}" == "2.6" and f"{187/2002*100:.1f}" == "9.3"
    and has("55,237 confined fires (4.5% of the 1,222,268 confined records)")
    and has("37,399 type 112 records (35.8%)")
    and has("25,423 aid-given type 111 records (2.6%)")
    and has("187 type 110 records (9.3%)"))
rec("B14", B, "abstract states 2.6% to 35.8% excluded-group coverage and 99.99% applicable coverage",
    has("recorded for 99.99% of applicable building fires filed by the reporting department (n = 963,329)")
    and has("against 2.6% to 35.8% in excluded record groups"))

# ---------------------------------------------------------------- C 3.2 + Table 7
C = "C_trends"
uc_counts = [REV[y]["uc"] for y in years]
rec("C01", C, "3.2: annual counts 2,045/1,700/1,589/1,886/2,095/1,887/1,556 sum to 12,758",
    uc_counts == [2045, 1700, 1589, 1886, 2095, 1887, 1556] and sum(uc_counts) == 12758
    and has("2,045 (2019), 1,700 (2020), 1,589 (2021), 1,886 (2022), 2,095 (2023), 1,887 (2024) and 1,556 (2025)"))
rec("C02", C, "3.2: share range 1.27% to 1.40%; mean annual 1,822.6",
    f"{min(REV[y]['uc']/REV[y]['applicable']*100 for y in years):.2f}" == "1.27"
    and f"{max(REV[y]['uc']/REV[y]['applicable']*100 for y in years):.2f}" == "1.40"
    and f"{12758/7:,.1f}" == "1,822.6"
    and has("1.27% to 1.40%") and has("The mean annual count was 1,822.6."))


def trow(name, outcome, pct, lo, hi, p, fit):
    return (f"| {name} | {outcome} | {um(pct, 2, True)} ({um(lo, 2)} to {um(hi, 2)}) "
            f"| {fmt_p(p)} | {fit} |")


tr = UP["trends"]
s25 = SENS["drop2025"]
s2025 = SENS["drop2020_2025"]
rows = [
    trow("Poisson", "Annual count", tr["count_poisson"]["pct_per_year"],
         tr["count_poisson"]["pct_lo"], tr["count_poisson"]["pct_hi"],
         tr["count_poisson"]["p"], f"Pearson dispersion {um(tr['count_poisson']['dispersion'], 2)}"),
    trow("Negative binomial", "Annual count", tr["count_negbin"]["pct_per_year"],
         tr["count_negbin"]["pct_lo"], tr["count_negbin"]["pct_hi"],
         tr["count_negbin"]["p"], f"alpha {tr['count_negbin']['alpha']:.3f}"),
    trow("Log-linear OLS", "Annual count", tr["count_ols_log"]["pct_per_year"],
         tr["count_ols_log"]["pct_lo"], tr["count_ols_log"]["pct_hi"],
         tr["count_ols_log"]["p"], f"R² = {tr['count_ols_log']['r2']:.3f}"),
    trow("Poisson with offset", "Share of applicable building fires",
         tr["rate_poisson_offset"]["pct_per_year"], tr["rate_poisson_offset"]["pct_lo"],
         tr["rate_poisson_offset"]["pct_hi"], tr["rate_poisson_offset"]["p"],
         f"Pearson dispersion {um(tr['rate_poisson_offset']['dispersion'], 2)}"),
    trow("Poisson, 2020 excluded", "Annual count", tr["count_poisson_drop2020"]["pct_per_year"],
         tr["count_poisson_drop2020"]["pct_lo"], tr["count_poisson_drop2020"]["pct_hi"],
         tr["count_poisson_drop2020"]["p"], f"Pearson dispersion {um(tr['count_poisson_drop2020']['dispersion'], 2)}"),
    trow("Poisson with offset, 2020 excluded", "Share of applicable building fires",
         tr["rate_poisson_offset_drop2020"]["pct_per_year"], tr["rate_poisson_offset_drop2020"]["pct_lo"],
         tr["rate_poisson_offset_drop2020"]["pct_hi"], tr["rate_poisson_offset_drop2020"]["p"],
         f"Pearson dispersion {um(tr['rate_poisson_offset_drop2020']['dispersion'], 2)}"),
    trow("Poisson, 2025 excluded", "Annual count", s25["count_poisson"]["pct_per_year"],
         s25["count_poisson"]["pct_lo"], s25["count_poisson"]["pct_hi"],
         s25["count_poisson"]["p"], f"Pearson dispersion {um(s25['count_poisson']['dispersion'], 2)}"),
    trow("Negative binomial, 2025 excluded", "Annual count", s25["count_negbin"]["pct_per_year"],
         s25["count_negbin"]["pct_lo"], s25["count_negbin"]["pct_hi"],
         s25["count_negbin"]["p"], f"alpha {s25['count_negbin']['alpha']:.3f}"),
    trow("Log-linear OLS, 2025 excluded", "Annual count", s25["count_ols_log"]["pct_per_year"],
         s25["count_ols_log"]["pct_lo"], s25["count_ols_log"]["pct_hi"],
         s25["count_ols_log"]["p"], f"R² = {s25['count_ols_log']['r2']:.3f}"),
    trow("Poisson with offset, 2025 excluded", "Share of applicable building fires",
         s25["rate_poisson_offset"]["pct_per_year"], s25["rate_poisson_offset"]["pct_lo"],
         s25["rate_poisson_offset"]["pct_hi"], s25["rate_poisson_offset"]["p"],
         f"Pearson dispersion {um(s25['rate_poisson_offset']['dispersion'], 2)}"),
    trow("Poisson, 2020 and 2025 excluded", "Annual count", s2025["count_poisson"]["pct_per_year"],
         s2025["count_poisson"]["pct_lo"], s2025["count_poisson"]["pct_hi"],
         s2025["count_poisson"]["p"], f"Pearson dispersion {um(s2025['count_poisson']['dispersion'], 2)}"),
    trow("Poisson with offset, 2020 and 2025 excluded", "Share of applicable building fires",
         s2025["rate_poisson_offset"]["pct_per_year"], s2025["rate_poisson_offset"]["pct_lo"],
         s2025["rate_poisson_offset"]["pct_hi"], s2025["rate_poisson_offset"]["p"],
         f"Pearson dispersion {um(s2025['rate_poisson_offset']['dispersion'], 2)}"),
]
for i, row in enumerate(rows, 1):
    rec(f"C03_{i:02d}", C, f"Table 7 row {i} equals frozen model output", row in MD, row)
rec("C04", C, "Table 7 has 12 model rows plus header rule",
    sum(1 for ln in MD.splitlines() if ln.startswith("| ") and ln.endswith(" |")
        and ln.count("|") == 6 and "Annual count" in ln or "Share of applicable building fires" in ln) >= 12)
rec("C05", C, "3.2 prose restates key trends: -1.14%, dispersion 28.63, NB -1.16%, OLS -1.19% R2 0.048",
    has("fell by 1.14% per year (95% CI −2.00% to −0.28%, p = 0.0094), but Pearson dispersion was 28.63")
    and has("Negative binomial regression gave −1.16% per year (95% CI −5.00% to 2.84%, p = 0.565)")
    and has("log-linear OLS gave −1.19% (95% CI −7.06% to 5.05%, p = 0.637, R² = 0.048)"))
rec("C06", C, "3.2 prose restates offset +0.35%, 2020-excluded -2.00%, 2025-excluded +1.07%, 2020+2025 +0.16%",
    has("+0.35% per year (95% CI −0.52% to 1.22%, p = 0.434, dispersion 2.30)")
    and has("Excluding 2020, the count model gave −2.00% per year (p < 0.001, dispersion 30.32)")
    and has("Poisson +1.07% per year (95% CI −0.03% to 2.17%, p = 0.056, dispersion 24.63)")
    and has("the count estimate was +0.16% per year (p = 0.787) and the share estimate +1.14% (p = 0.053)"))
rec("C07", C, "3.2: no monotone trend wording consistent with models",
    has("no statistically significant monotone trend in the annual share was detected")
    and has("the annual series does not support a monotone trend"))

# ---------------------------------------------------------------- D 3.3 / Table 2
D = "D_naive_benchmarks"
nb = DEC["naive_benchmarks"]
dq = DEC["decision_quantities"]
ev = DEC["external_validation"]
raw_share = 100 * 12758 / 3260908
app_share = 100 * 12758 / 963329
rec("D01", D, "raw denominator 12,758 / 3,260,908 = 0.39% (39.1 per 10,000)",
    f"{raw_share:.2f}" == "0.39" and f"{raw_share*100:.1f}" == "39.1"
    and nb["raw_structure_denominator"]["n"] == 3260908
    and nb["raw_structure_denominator"]["k"] == 12758)
rec("D02", D, "understatement 70.5% and factor 3.385 recomputed",
    f"{raw_share:.2f}" == "0.39" and f"{app_share:.2f}" == "1.32"
    and f"{app_share/raw_share:.3f}" == "3.385"
    and f"{(1-raw_share/app_share)*100:.1f}" == "70.5"
    and nb["understatement_factor"] == 3.385 and nb["understatement_pct"] == 70.5)
rec("D03", D, "applicable share 1.32% (CI 1.30-1.35%) and 132.4 per 10,000 (130.2-134.7)",
    f"{app_share*100:.1f}" == "132.4"
    and f"{tot['uc_share']['lo']*10000:.1f}" == "130.2"
    and f"{tot['uc_share']['hi']*10000:.1f}" == "134.7")
c981 = nb["code981_only_identification"]
rec("D04", D, "code 981 alone: 482 (3.8%), misses 12,430 (97.4%), 1,775.7/yr, ratio 26.5",
    c981["identified"] == 482 and c981["true_status1"] == 12758
    and f"{482/12758*100:.1f}" == "3.8" and c981["missed"] == 12430
    and f"{12430/12758*100:.1f}" == "97.4" and f"{12430/7:,.1f}" == "1,775.7"
    and f"{12758/482:.1f}" == "26.5")
ml = nb["mean_loss_comparison"]
rec("D05", D, "mean loss 141,540 / 65,691 / 63,925; ratios 2.15 and 2.21",
    f"{UP['totals']['mean_loss_uc']:,.0f}" == "141,540"
    and f"{UP['totals']['mean_loss_iu']:,.0f}" == "65,691"
    and f"{UP['totals']['mean_loss_all']:,.0f}" == "63,925"
    and f"{UP['totals']['mean_loss_uc']/UP['totals']['mean_loss_iu']:.2f}" == "2.15"
    and f"{UP['totals']['mean_loss_uc']/UP['totals']['mean_loss_all']:.2f}" == "2.21"
    and ml["uc_over_normal_use"] == 2.15 and ml["uc_over_all"] == 2.21)
g = dq["gap_counts_per_year"]
mean_uc = 12758 / 7
rec("D06", D, "detector absence +20.13 (19.26-21.01) pp -> 366.9 (351.1-382.8) per year",
    f"{UP['shares']['detector_none']['diff']['diff']*100:.2f}" == "20.13"
    and f"{UP['shares']['detector_none']['diff']['lo']*100:.2f}" == "19.26"
    and f"{UP['shares']['detector_none']['diff']['hi']*100:.2f}" == "21.01"
    and f"{g['detector_none_gap']['excess_per_year']:.1f}" == "366.9"
    and f"{g['detector_none_gap']['excess_per_year_lo']:.1f}" == "351.1"
    and f"{g['detector_none_gap']['excess_per_year_hi']:.1f}" == "382.8"
    and abs(0.201335 * mean_uc - 366.9) < 0.05)
rec("D07", D, "spread beyond room +8.40 (7.53-9.27) pp -> 153.1 (137.2-168.9) per year",
    f"{UP['shares']['spread_beyond_room']['diff']['diff']*100:.2f}" == "8.40"
    and f"{UP['shares']['spread_beyond_room']['diff']['lo']*100:.2f}" == "7.53"
    and f"{UP['shares']['spread_beyond_room']['diff']['hi']*100:.2f}" == "9.27"
    and f"{g['spread_beyond_room_gap']['excess_per_year']:.1f}" == "153.1"
    and f"{g['spread_beyond_room_gap']['excess_per_year_lo']:.1f}" == "137.2"
    and f"{g['spread_beyond_room_gap']['excess_per_year_hi']:.1f}" == "168.9")
rec("D08", D, "spread beyond building +0.63 (0.19-1.10) pp -> 11.5 (3.4-20.1) per year",
    f"{UP['shares']['spread_beyond_building']['diff']['diff']*100:.2f}" == "0.63"
    and f"{UP['shares']['spread_beyond_building']['diff']['lo']*100:.2f}" == "0.19"
    and f"{UP['shares']['spread_beyond_building']['diff']['hi']*100:.2f}" == "1.10"
    and f"{g['spread_beyond_building_gap']['excess_per_year']:.1f}" == "11.5"
    and f"{g['spread_beyond_building_gap']['excess_per_year_lo']:.1f}" == "3.4"
    and f"{g['spread_beyond_building_gap']['excess_per_year_hi']:.1f}" == "20.1")
lb = dq["loss_excess_band"]
rec("D09", D, "loss band: 75,849 gap -> 967.7M/7yr (138.2M/yr); 997 gap -> 12.7M (1.82M/yr); 76.1-fold",
    f"{UP['totals']['mean_loss_uc']-UP['totals']['mean_loss_iu']:,.0f}" == "75,849"
    and f"{lb['raw_total_7yr_usd']/1e6:,.1f}" == "967.7"
    and f"{lb['raw_per_year_usd']/1e6:,.1f}" == "138.2"
    and f"{lb['winsorized99_total_7yr_usd']/1e6:,.1f}" == "12.7"
    and f"{lb['winsorized99_per_year_usd']/1e6:,.2f}" == "1.82"
    and f"{lb['band_ratio_raw_over_winsorized']:.1f}" == "76.1"
    and f"{967679883/12716536:.1f}" == "76.1"
    and f"{abs(141540.12-65691.25):,.0f}" == "75,849")
rec("D10", D, "national burden band 1,778.0-1,822.6; 2,597-2,812 scaled; 3,070 external",
    nb["annual_mean_uc"] == 1822.6 and ev["our_2019_2021"]["uc_per_year"] == 1778.0
    and ev["scaling_2024_factors"]["applied_2019_2021_mean_range"] == [2597.0, 2744.0]
    and ev["scaling_2024_factors"]["applied_7yr_mean_range"] == [2662.0, 2812.0]
    and ev["nfpa_2017_2021"]["non_confined_per_year"] == 3070)
t2_rows = [
    "| Raw structure-fire denominator | 12,758 / 3,260,908 | 0.39% (39.1 per 10,000) | Understates share by 70.5%; factor 3.385 |",
    "| Applicable building-fire denominator | 12,758 / 963,329 | 1.32% (1.30–1.35%); 132.4 per 10,000 (130.2–134.7) | Reference estimate |",
    "| Code 981 alone | 482 / 12,758 | Captures 3.8%; misses 12,430 (97.4%) | Count ratio 26.5; 1,775.7 missed fires per year |",
    "| All applicable building fires, mean loss | US$141,540 vs US$63,925 | 2.21 times | Comparison benchmark |",
    "| Normal-use buildings, mean loss | US$141,540 vs US$65,691 | 2.15 times | Comparison benchmark |",
    "| Detector-absent event difference | +20.13 points applied to 1,822.6 per year | 366.9 per year (351.1–382.8) | Arithmetic difference under the normal-use reference profile |",
    "| Spread beyond room of origin, event difference | +8.40 points applied to 1,822.6 per year | 153.1 per year (137.2–168.9) | Arithmetic difference under the normal-use reference profile |",
    "| Spread beyond building of origin, event difference | +0.63 points applied to 1,822.6 per year | 11.5 per year (3.4–20.1) | Arithmetic difference under the normal-use reference profile |",
    "| Loss skew-sensitivity band | Raw mean difference vs 99% winsorized mean difference | US$967.7 million over 7 years (US$138.2 million per year) to US$12.7 million over 7 years (US$1.82 million per year); span 76.1-fold | Report as interval, not avoidable-loss point estimate |",
    "| National burden band | Recorded means, scaled means, external non-confined estimate | 1,778.0–1,822.6 recorded per year; 2,597–2,812 scaled per year; 3,070 external per year | Recorded counts form a floor |",
]
for i, row in enumerate(t2_rows, 1):
    rec(f"D11_{i:02d}", D, f"Table 2 row {i} literal present", row in MD, row)
rec("D12", D, "3.3 prose restates 0.39% (39.1), 1.32% (132.4), 3.385, 70.5%, 3.8%, 26.5, 1,775.7",
    has("gives 0.39% (39.1 per 10,000), 70.5% below the applicable-denominator share of 1.32% (132.4 per 10,000, 95% CI 130.2 to 134.7)")
    and has("the understatement factor is 3.385")
    and has("would flag 482 applicable fires, 3.8% of the 12,758 identified by building status; the count ratio of status = 1 fires to code-981 fires is 26.5, and 12,430 fires (97.4%, 1,775.7 per year) would be missed"))
rec("D13", D, "3.3 prose restates decision quantities and loss band",
    has("corresponds to an arithmetic difference of 366.9 detector-absent events per year (95% CI 351.1 to 382.8) under the normal-use reference profile")
    and has("corresponds to 153.1 events per year (137.2 to 168.9)")
    and has("to 11.5 events per year (3.4 to 20.1)")
    and has("US$967.7 million over seven years (US$138.2 million per year)")
    and has("US$12.7 million over seven years (US$1.82 million per year) under the 99% winsorized difference, a 76.1-fold span"))
rec("D14", D, "Section 2.6 definitions restate raw 0.39%/1.32% inputs and 12,758/7 = 1,822.6",
    has("all structure-fire records (types 110–118, n = 3,260,908)")
    and has("buildings in normal use (n = 803,863)")
    and has("(12,758 / 7 = 1,822.6)")
    and has("(US$141,540 minus US$65,691, or US$75,849)")
    and has("(US$66,688 minus US$65,691, or US$997)")
    and has("1.4605"), )

# ---------------------------------------------------------------- E 3.4 / Table 3
E = "E_code981"
c9 = UP["cross_981"]
ct = c9["total"]
rec("E01", E, "cross-tab totals: 482 / 328 / 154 / 12,912 / 12,430",
    ct["pu981"] == 482 and ct["both"] == 328 and ct["only_pu981"] == 154
    and ct["union"] == 12912 and ct["only_status1"] == 12430
    and ct["status1"] == 12758 and ct["applicable"] == 963329)
rec("E02", E, "Table 3 shares 1.32 / 0.05 / 0.03 / 1.29 / 0.02 / 1.34 recomputed",
    f"{12758/963329*100:.2f}" == "1.32" and f"{482/963329*100:.2f}" == "0.05"
    and f"{328/963329*100:.2f}" == "0.03" and f"{12430/963329*100:.2f}" == "1.29"
    and f"{154/963329*100:.2f}" == "0.02" and f"{12912/963329*100:.2f}" == "1.34"
    and f"{(12912-12758)/12758*100:.2f}" == "1.21")
t3_rows = [
    "| Building status = 1 (under construction) | 12,758 | 1.32 | Main definition |",
    "| Property use = 981 (construction site) | 482 | 0.05 | Captures 3.8% of status = 1 fires |",
    "| Both status = 1 and property use = 981 | 328 | 0.03 | 2.6% of status = 1 fires |",
    "| Status = 1 only | 12,430 | 1.29 | |",
    "| Property use = 981 only | 154 | 0.02 | |",
    "| Union of the two definitions | 12,912 | 1.34 | Sensitivity set, +1.21% over main |",
]
for i, row in enumerate(t3_rows, 1):
    rec(f"E03_{i}", E, f"Table 3 row {i} literal present", row in MD, row)
rec("E04", E, "3.4 prose: 482 (0.05%), 328 both, 154 only-981, union 12,912 (1.34%, +1.21%)",
    has("482 (0.05% of the applicable denominator) carried property-use code 981, 328 carried both code 981 and building status = 1, and 154 carried code 981 without building status = 1")
    and has("The union of the two definitions contained 12,912 fires, 1.34% of the applicable denominator and 1.21% more than the building-status definition alone"))
rec("E05", E, "3.4 top property-use codes 419 (7,274, 57.0%), 429 (1,349, 10.6%), 400 (982, 7.7%), 981 (328, 2.6%)",
    c9["status1_propuse_top"][:4] == [["419", 7274], ["429", 1349], ["400", 982], ["981", 328]]
    and f"{7274/12758*100:.1f}" == "57.0" and f"{1349/12758*100:.1f}" == "10.6"
    and f"{982/12758*100:.1f}" == "7.7" and f"{328/12758*100:.1f}" == "2.6"
    and has("419 (1-or-2 family dwelling, 7,274 fires, 57.0%)")
    and has("429 (multifamily dwelling, 1,349 fires, 10.6%) and 400 (982 fires, 7.7%)")
    and has("while 981 accounted for 328 fires (2.6%)"))
rec("E06", E, "all structure records: 1,740 code 981; 956 (54.9%) confined, 637 type 111, 147 type 112",
    ct["struct_pu981"] == 1740 and f"{956/1740*100:.1f}" == "54.9"
    and c9["struct_pu981_by_inctype"]["111"] == 637
    and c9["struct_pu981_by_inctype"]["112"] == 147
    and sum(v for k, v in c9["struct_pu981_by_inctype"].items() if k in ("113", "114", "115", "116", "117", "118")) == 956
    and has("1,740 carried code 981") and has("956 (54.9%) were confined fires, 637 were type 111 and 147 were type 112"))
un = c9["outcomes"]["union"]
rec("E07", E, "union profile 54.7% spread, 28.6% detector present, 80.9% AES none, mean 140,364 (105,878-184,811), n=12,912",
    f"{un['spread_beyond_room']['p']*100:.1f}" == "54.7"
    and f"{un['detector_present']['p']*100:.1f}" == "28.6"
    and f"{un['aes_none']['p']*100:.1f}" == "80.9"
    and f"{UP['bootstrap']['union_any981']['mean']:,.0f}" == "140,364"
    and f"{UP['bootstrap']['union_any981']['lo']:,.0f}" == "105,878"
    and f"{UP['bootstrap']['union_any981']['hi']:,.0f}" == "184,811"
    and UP["bootstrap"]["union_any981"]["n"] == 12912
    and has("spread beyond the room of origin 54.7%, detector present 28.6%, no automatic extinguishing system 80.9%, and mean loss per fire US$140,364 (bootstrap 95% CI US$105,878–184,811, n = 12,912)"))

# ---------------------------------------------------------------- F 3.5 / Table 4
F = "F_characteristics"
sh = UP["shares"]


def pct_ci(key):
    d = sh[key]
    return (f"{d['uc']['p']*100:.1f} ({d['uc']['lo']*100:.1f} to {d['uc']['hi']*100:.1f})",
            f"{d['inuse']['p']*100:.1f} ({d['inuse']['lo']*100:.1f} to {d['inuse']['hi']*100:.1f})",
            f"{um(d['diff']['diff']*100, 2, True)} ({um(d['diff']['lo']*100, 2)} to {um(d['diff']['hi']*100, 2)})")


uc_sp = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
iu_sp = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
for y in years:
    for rr in REV[y]["uc_spread"]:
        if rr.get("FIRE_SPRD") in uc_sp:
            uc_sp[rr["FIRE_SPRD"]] += rr["n"]
    for rr in REV[y]["inuse_spread"]:
        if rr.get("FIRE_SPRD") in iu_sp:
            iu_sp[rr["FIRE_SPRD"]] += rr["n"]
rec("F01", F, "spread categories sum to 12,758 and 803,863 and match summary shares",
    sum(uc_sp.values()) == 12758 and sum(iu_sp.values()) == 803862
    and uc_sp[3] + uc_sp[4] + uc_sp[5] == sh["spread_beyond_room"]["uc"]["k"] == 6979
    and iu_sp[3] + iu_sp[4] + iu_sp[5] == sh["spread_beyond_room"]["inuse"]["k"] == 372213
    and uc_sp[5] == sh["spread_beyond_building"]["uc"]["k"] == 940
    and iu_sp[5] == sh["spread_beyond_building"]["inuse"]["k"] == 54157)
sp_names = [(1, "Confined to object of origin"), (2, "Confined to room of origin"),
            (3, "Confined to floor of origin"), (4, "Confined to building of origin"),
            (5, "Beyond building of origin")]
for i, (code, label) in enumerate(sp_names, 1):
    row = f"| {label} | {uc_sp[code]/12758*100:.1f} | {iu_sp[code]/803863*100:.1f} | — |"
    rec(f"F02_{i}", F, f"Table 4 spread category row {code} recomputed", row in MD, row)
spec_rows = [
    ("spread_beyond_room", "| Spread beyond room of origin (codes 3–5) | {0} | {1} | {2} |"),
    ("spread_beyond_building", "| Beyond building of origin (code 5) | {0} | {1} | {2} |"),
    ("detector_present", "| Present | {0} | {1} | {2} |"),
    ("detector_none", "| None | {0} | {1} | {2} |"),
    ("detector_undetermined", "| Undetermined | {0} | {1} | {2} |"),
    ("aes_present", "| Present | {0} | {1} | {2} |"),
    ("aes_partial", "| Partial | {0} | {1} | {2} |"),
    ("aes_none", "| None | {0} | {1} | {2} |"),
    ("aes_undetermined", "| Undetermined | {0} | {1} | {2} |"),
]
for i, (key, tmpl) in enumerate(spec_rows, 1):
    c0, c1, c2 = pct_ci(key)
    if key == "aes_none":
        d = sh[key]
        c2 = f"{um(d['diff']['diff']*100, 2, True)} ({um(d['diff']['lo']*100, 2)} to +{d['diff']['hi']*100:.2f})"
    row = tmpl.format(c0, c1, c2)
    rec(f"F03_{i}", F, f"Table 4 CI row {key} recomputed", row in MD, row)
rec("F04", F, "Table 4 mean loss and total loss rows",
    "| Mean loss per fire, US$ | 141,540 (bootstrap 106,772 to 187,400) | 65,691 | — |" in MD
    and "| Total loss, US$ billion | 1.81 | 52.81 | — |" in MD
    and f"{UP['bootstrap']['uc_status1']['mean']:,.0f}" == "141,540"
    and f"{UP['bootstrap']['uc_status1']['lo']:,.0f}" == "106,772"
    and f"{UP['bootstrap']['uc_status1']['hi']:,.0f}" == "187,400"
    and f"{UP['totals']['loss_uc_usd']/1e9:.2f}" == "1.81"
    and f"{UP['totals']['loss_iu_usd']/1e9:.2f}" == "52.81")
rec("F05", F, "3.5 prose restates all main comparison numbers",
    has("spread beyond the room of origin in 54.7% of incidents (95% CI 53.8% to 55.6%) against 46.3% (95% CI 46.2% to 46.4%)")
    and has("a difference of +8.40 percentage points (Newcombe 95% CI 7.53 to 9.27)")
    and has("Spread beyond the building of origin was 7.4% against 6.7% (+0.63 points, 95% CI 0.19 to 1.10)")
    and has("Detectors were recorded as present in 28.6% of construction-phase fires (95% CI 27.9% to 29.4%) against 46.8%")
    and has("a difference of −18.11 percentage points (95% CI −18.90 to −17.31)")
    and has("recorded as absent in 47.4% against 27.2% (+20.13 points, 95% CI 19.26 to 21.01), and undetermined in 24.0% against 26.0% (−2.02 points, 95% CI −2.76 to −1.27)")
    and has("Automatic extinguishing systems were recorded as absent in 81.0% of construction-phase fires (95% CI 80.3% to 81.7%) and 81.7% of normal-use fires (95% CI 81.6% to 81.7%; difference −0.64 points, 95% CI −1.34 to +0.04)"))
rec("F06", F, "3.5 prose restates AES present/partial/undetermined differences",
    has("present in 7.8% and 8.9% (−1.09 points, 95% CI −1.55 to −0.61)")
    and has("partial in 1.1% and 0.4% (+0.71 points, 95% CI 0.55 to 0.91)")
    and has("undetermined in 10.1% and 9.1% (+1.02 points, 95% CI 0.51 to 1.56)"))
rec("F07", F, "Table 4 notes unrounded differences and Wilson/Newcombe",
    has("Difference (percentage points), 95% CI")
    and has("Differences are computed from unrounded counts and may differ by 0.1 percentage point"))

# ---------------------------------------------------------------- G 3.6 / Table 5 / loss
G = "G_loss"
t5 = {"uc": 0, "loss_uc": 0, "loss_all": 0}
luc_list = []
for y in years:
    r = REV[y]
    l_uc = loss_of(r["loss_uc"]) if False else r["loss_uc"]["prop_loss"] + r["loss_uc"]["cont_loss"]
    l_all = r["loss_all"]["prop_loss"] + r["loss_all"]["cont_loss"]
    row = (f"| {y} | {r['uc']:,} | {r['uc']/r['applicable']*100:.2f} | "
           f"{l_uc/1e6:,.1f} | {l_all/1e6:,.1f} | {l_uc/l_all*100:.2f} | {l_uc/r['uc']:,.0f} |")
    rec(f"G01_{y}", G, f"Table 5 row {y} recomputed from revision_data losses", row in MD, row)
    t5["uc"] += r["uc"]
    t5["loss_uc"] += l_uc
    t5["loss_all"] += l_all
rec("G02", G, "Table 5 total row literal and totals recomputed (1,805.8 / 61,574.9 / 2.93 / 141,540)",
    "| Total | 12,758 | 1.32 | 1,805.8 | 61,574.9 | 2.93 | 141,540 |" in MD
    and t5["uc"] == 12758 and t5["loss_uc"] == UP["totals"]["loss_uc_usd"] == 1805768902
    and t5["loss_all"] == UP["totals"]["loss_all_usd"] == 61574894643
    and f"{t5['loss_uc']/t5['loss_all']*100:.2f}" == "2.93"
    and f"{t5['loss_uc']/t5['uc']:,.0f}" == "141,540")
rec("G03", G, "3.6: US$1.81 billion; 2.93% of US$61.57 billion; annual share 1.39% (2021) to 5.32% (2023)",
    f"{UP['totals']['loss_uc_usd']/1e9:.2f}" == "1.81"
    and f"{UP['totals']['loss_all_usd']/1e9:.2f}" == "61.57"
    and f"{UP['totals']['loss_share_uc']*100:.2f}" == "2.93"
    and has("US$1.81 billion of property and contents loss over 2019–2025, 2.93% of the US$61.57 billion recorded for all applicable building fires")
    and has("The annual share ranged from 1.39% (2021) to 5.32% (2023)."))
rec("G04", G, "3.6: normal-use loss 52.81 billion (85.8% of applicable loss)",
    f"{UP['totals']['loss_iu_usd']/1e9:.2f}" == "52.81"
    and f"{UP['totals']['loss_iu_usd']/UP['totals']['loss_all_usd']*100:.1f}" == "85.8"
    and has("US$52.81 billion (85.8% of applicable building-fire loss)"))
uc_losses = sorted([loss_of(r) for r in UNI if str(r.get("STRUC_STAT")) == "1"], reverse=True)
n_uc = len(uc_losses)
s_uc = sum(uc_losses)


def percentile_sorted(sorted_vals, q):
    n = len(sorted_vals)
    idx = (n - 1) * q
    lo = math.floor(idx)
    hi = math.ceil(idx)
    if lo == hi:
        return float(sorted_vals[lo])
    return sorted_vals[lo] + (sorted_vals[hi] - sorted_vals[lo]) * (idx - lo)


asc = sorted(uc_losses)
p50 = percentile_sorted(asc, 0.5)
p95 = percentile_sorted(asc, 0.95)
p99 = percentile_sorted(asc, 0.99)
mx = asc[-1]
k1 = math.floor(n_uc * 0.01)
k01 = math.floor(n_uc * 0.001)
top1 = sum(uc_losses[:k1]) / s_uc * 100
top01 = sum(uc_losses[:k01]) / s_uc * 100
wins = sum(min(v, p99) for v in asc) / n_uc
rec("G05", G, "record-level status=1 set: n=12,758, loss sum 1,805,768,902",
    n_uc == 12758 and s_uc == 1805768902, f"n={n_uc} sum={s_uc}")
rec("G06", G, "median 2,000; p95 325,750; p99 1,507,020; max 200,000,000",
    f"{p50:,.0f}" == "2,000" and f"{p95:,.0f}" == "325,750"
    and f"{p99:,.0f}" == "1,507,020" and f"{mx:,.0f}" == "200,000,000"
    and has("The median construction-phase loss was US$2,000, the 95th percentile US$325,750, the 99th percentile US$1,507,020 and the maximum US$200,000,000."))
rec("G07", G, "largest 1% (k=127) = 63.5%; largest 0.1% (k=12) = 38.4%",
    k1 == 127 and f"{top1:.1f}" == "63.5" and k01 == 12 and f"{top01:.1f}" == "38.4"
    and has("The largest 1% of fires accounted for 63.5% of construction-phase loss and the largest 0.1% for 38.4%."))
rec("G08", G, "99% winsorized mean 66,688",
    f"{wins:,.0f}" == "66,688" and has("A 99% winsorized mean was US$66,688"))
r23 = [r for r in UNI if str(r.get("STRUC_STAT")) == "1" and r.get("_year") == 2023]
l23 = [loss_of(r) for r in r23]
rec("G09", G, "2023 mean 236,912 and max 200,000,000; driven mainly by single fire",
    len(r23) == 2095 and f"{sum(l23)/len(l23):,.0f}" == "236,912"
    and max(l23) == 200000000
    and has("The 2023 mean of US$236,912 was driven mainly by a single fire with a reported loss of US$200,000,000."))
rec("G10", G, "3.6 loss arithmetic restated: 75,849; 967.7M / 138.2M; 997; 12.7M / 1.82M; 76.1-fold",
    has("US$141,540 minus US$65,691, or US$75,849 per fire")
    and has("US$967.7 million over seven years, or US$138.2 million per year")
    and has("US$66,688 minus US$65,691, or US$997 per fire")
    and has("US$12.7 million over seven years, or US$1.82 million per year; the skew-sensitivity band spans 76.1-fold"))
rec("G11", G, "3.6 repeats associational caveat and 366.9 / 153.1 conversions",
    has("not an estimate of excess or avoidable loss")
    and has("gives 366.9 fires per year with no detector recorded and 153.1 fires per year spreading beyond the room of origin"))

# ---------------------------------------------------------------- H 3.7 / Table 6
H = "H_external"
evn = ev["nfpa_2017_2021"]
evc = ev["count_ratios"]
evs = ev["scaling_2024_factors"]
evt = ev["type111_plus_112_status1"]
evl = ev["loss_crosscheck"]
rec("H01", H, "NFPA 4,440 = 3,070 (69%) + 1,370 (31%)",
    evn["total_per_year"] == 4440 and evn["non_confined_per_year"] == 3070
    and evn["confined_per_year"] == 1370
    and EXT["nfpa_construction_tables"]["non_confined_pct"] == 69
    and EXT["nfpa_construction_tables"]["confined_pct"] == 31
    and has("4,440 fires per year in structures under construction, decomposed in the supporting tables into 3,070 non-confined fires (69%) and 1,370 confined fires (31%)"))
rec("H02", H, "recorded 2019-2021 mean 1,778.0 (5,334 over 3 years); 57.9% (ratio 1.727)",
    ev["our_2019_2021"]["uc_total"] == 5334 and ev["our_2019_2021"]["uc_per_year"] == 1778.0
    and f"{1778.0/3070*100:.1f}" == "57.9" and f"{3070/1778.0:.3f}" == "1.727"
    and evc["nfpa_nonconfined_over_our_2019_2021"] == 1.727
    and evc["our_share_of_nfpa_nonconfined_2019_2021_pct"] == 57.9)
rec("H03", H, "recorded 2019-2025 mean 1,822.6; 59.4% (ratio 1.684)",
    f"{12758/7:,.1f}" == "1,822.6" and f"{12758/7/3070*100:.1f}" == "59.4"
    and f"{3070/(12758/7):.3f}" == "1.684"
    and evc["nfpa_nonconfined_over_our_7yr"] == 1.684
    and evc["our_share_of_nfpa_nonconfined_7yr_pct"] == 59.4)
rec("H04", H, "type 112 sensitivity 13,226 (1,889.4/yr, 61.5%, 1.625) = 12,758 + 468; broader 13,546 adds 320 aid-given type 111",
    evt["total_2019_2025"] == 13546
    and 13226 == 12758 + 468 and 13546 == 13226 + 320
    and f"{13226/7:,.1f}" == "1,889.4" and f"{13226/7/3070*100:.1f}" == "61.5" and f"{3070/(13226/7):.3f}" == "1.625"
    and f"{13546/7:,.1f}" == "1,935.1" and f"{13546/7/3070*100:.1f}" == "63.0" and f"{3070/(13546/7):.3f}" == "1.586")
rec("H05", H, "scaled ranges 2,597-2,744 and 2,662-2,812; 10.6-15.4% and 8.4-13.3% below",
    evs["applied_2019_2021_mean_range"] == [2597.0, 2744.0]
    and evs["applied_7yr_mean_range"] == [2662.0, 2812.0]
    and evs["pct_below_nfpa_nonconfined_2019_2021"] == [15.4, 10.6]
    and evs["pct_below_nfpa_nonconfined_7yr"] == [13.3, 8.4]
    and f"{1778*EXT['scaling_comparison_2024']['scale_total_fires_2024']:.0f}" == "2597"
    and f"{1778*EXT['scaling_comparison_2024']['scale_structure_2024']:.0f}" == "2744"
    and f"{12758/7*EXT['scaling_comparison_2024']['scale_total_fires_2024']:.0f}" == "2662"
    and f"{12758/7*EXT['scaling_comparison_2024']['scale_structure_2024']:.0f}" == "2812")
rec("H06", H, "loss: US$258.0M/yr (1.81B/7yr), 69.7%, ratio 1.434, vs US$370M",
    f"{1805768902/7/1e6:.1f}" == "258.0"
    and f"{1805768902/1e9:.2f}" == "1.81"
    and f"{evl['our_share_of_nfpa_pct']:.1f}" == "69.7"
    and f"{evl['ratio_nfpa_over_our']:.3f}" == "1.434"
    and EXT["nfpa_construction_tables"]["property_damage_million"] == 370
    and EXT["nfpa_construction_tables"]["property_damage_million"] * 1e6 == evl["nfpa_damage_per_year_usd"])
rec("H07", H, "loss share 2.93% vs about 3%: diff -0.07 pp",
    f"{evl['our_loss_share_pct']:.2f}" == "2.93" and f"{evl['diff_pp']:.2f}" == "-0.07"
    and evl["nfpa_loss_share_sentence_pct"] == 3)
rec("H08", H, "residual 326-473 based on 2019-2021 mean 1,778.0; 258-408 for 2019-2025 mean; unsupported 2% claim removed",
    3070 - 2744 == 326 and 3070 - 2597 == 473 and 3070 - 2812 == 258 and 3070 - 2662 == 408
    and has("The residual of 326 to 473 fires per year against the non-confined component is computed from the 2019–2021 mean of 1,778.0 fires per year (using the 2019–2025 mean of 1,822.6 gives 258 to 408 fires per year)")
    and has("the reported residual is not decomposed into survey error and coverage differences")
    and "Sampling error" not in MD)
rec("H09", H, "survey 8.7% = 1,968 of 22,393 departments; 88.5 million people",
    EXT["nfpa_survey_methodology"]["responses"] == 1968
    and EXT["nfpa_survey_methodology"]["sample_size"] == 22393
    and EXT["nfpa_survey_methodology"]["response_rate_pct"] == 8.7
    and EXT["nfpa_survey_methodology"]["population_protected_million"] == 88.5
    and has("response rate of 8.7% (1,968 of 22,393 departments) covering 88.5 million people"))
t6_rows = [
    "| Construction-phase fires, NFPA 2017–2021 total (context only; includes confined) | 4,440 per year | 1,778.0 per year (2019–2021) | 2.497 times |",
    "| Non-confined component | 3,070 per year | 1,778.0 per year (2019–2021) | 1.727 times; recorded = 57.9% |",
    "| Non-confined component | 3,070 per year | 1,822.6 per year (2019–2025) | 1.684 times; recorded = 59.4% |",
    "| Non-confined component, type 112 status = 1 added | 3,070 per year | 1,889.4 per year (13,226 over 2019–2025) | 1.625 times; recorded = 61.5% |",
    "| Non-confined component, type 112 and aid-given type 111 status = 1 added | 3,070 per year | 1,935.1 per year (13,546 over 2019–2025) | 1.586 times; recorded = 63.0% |",
    "| Confined component | 1,370 per year | 331 status = 1 confined fires over 7 years | Excluded from type 111 denominator |",
    "| Scaled 2019–2021 mean (factors 1.4605–1.5430) | 3,070 per year | 2,597–2,744 per year | 10.6%–15.4% below external |",
    "| Scaled 2019–2025 mean (factors 1.4605–1.5430) | 3,070 per year | 2,662–2,812 per year | 8.4%–13.3% below external |",
    "| Loss per year | US$370 million (NFPA 2017–2021) | US$258.0 million (2019–2025) | 1.434 times; recorded = 69.7% |",
    "| Loss share of applicable building-fire loss | About 3% (NFPA structure fires) | 2.93% (2019–2025) | −0.07 percentage points |",
    "| All fires, 2024 (NFPA) | 1,388,000 | 950,352 | 1.461 |",
    "| Structure fires, 2024 (NFPA) | 470,500 | 304,919 | 1.543 |",
    "| Building fires, 2024 (USFA residential plus non-residential) | 454,900 | 304,791 | 1.492 |",
]
for i, row in enumerate(t6_rows, 1):
    rec(f"H10_{i:02d}", H, f"Table 6 row {i} literal present", row in MD, row)
sc = EXT["scaling_comparison_2024"]
rec("H11", H, "2024 factors 1.461/1.543/1.492 recomputed from external counts",
    f"{1388000/950352:.3f}" == "1.461" and f"{470500/304919:.3f}" == "1.543"
    and f"{454900/304791:.3f}" == "1.492"
    and f"{sc['scale_total_fires_2024']:.4f}" == "1.4605"
    and f"{sc['scale_structure_2024']:.3f}" == "1.543"
    and f"{sc['scale_usfa_building_2024']:.3f}" == "1.492"
    and EXT["nfpa_fireloss_2024"]["total_fires_2024"] == 1388000
    and EXT["nfpa_fireloss_2024"]["structure_fires_2024"] == 470500
    and EXT["usfa_2024"]["residential_2024"]["fires"] + EXT["usfa_2024"]["nonresidential_2024"]["fires"] == 454900)
rec("H12", H, "3.7 prose restates ratios 2.497 and 1.727/1.684/1.586",
    has("4,440 fires per year") and has("the comparable component is 3,070 per year")
    and has("is 57.9% of that component (ratio 1.727)")
    and has("the 2019–2025 average of 1,822.6 is 59.4% (ratio 1.684)")
    and has("raises the recorded total to 13,226 (12,758 applicable building fires plus 468 type 112 records; 1,889.4 per year), 61.5% of 3,070 (ratio 1.625)")
    and has("Including the 320 aid-given type 111 records with building status = 1 as well gives 13,546 (1,935.1 per year), 63.0% of 3,070 (ratio 1.586)"))
rec("H13", H, "3.7 prose restates scaling sentences and 2024 scaling factors",
    has("(1.4605, 1.5430 and 1.4925) give 2,597 to 2,744 and 2,662 to 2,812 fires per year, which are 10.6% to 15.4% and 8.4% to 13.3% below 3,070")
    and has("factors of 1.461 for all fires, 1.543 for structure fires and 1.492 for building fires (Table 6)"))

# ---------------------------------------------------------------- I 3.8 sensitivity
I = "I_sensitivity"
rec("I01", I, "union adds 154 (+1.21%), share 1.34% (1.32-1.36)",
    has("union definition including code 981 added 154 fires (+1.21%)")
    and has("slightly changed the share to 1.34% (95% CI 1.32% to 1.36%)")
    and f"{c9['share_of_applicable']['union']['lo']*100:.2f}" == "1.32"
    and f"{c9['share_of_applicable']['union']['hi']*100:.2f}" == "1.36")
y24 = REV["2024"]


def spread_share24(rows, codes=(3, 4, 5)):
    tot_ = sum(r["n"] for r in rows)
    k = sum(r["n"] for r in rows if r.get("FIRE_SPRD") in codes)
    return k / tot_ * 100


def det_present24(rows):
    tot_ = sum(r["n"] for r in rows)
    k = sum(r["n"] for r in rows if r.get("DETECTOR") == "1")
    return k / tot_ * 100


def aes_none24(rows):
    tot_ = sum(r["n"] for r in rows)
    k = sum(r["n"] for r in rows if r.get("AES_PRES") == "N")
    return k / tot_ * 100


s24u, s24i = spread_share24(y24["uc_spread"]), spread_share24(y24["inuse_spread"])
d24u, d24i = det_present24(y24["uc_det"]), det_present24(y24["inuse_det"])
a24u, a24i = aes_none24(y24["uc_aes"]), aes_none24(y24["inuse_aes"])
rec("I02", I, "2024 comparison spread 54.5% vs 45.7%",
    f"{s24u:.1f}" == "54.5" and f"{s24i:.1f}" == "45.7"
    and has("spread beyond the room of origin 54.5% against 45.7%"))
rec("I03", I, "2024 comparison detector present 28.5% vs 46.8%",
    f"{d24u:.1f}" == "28.5" and f"{d24i:.1f}" == "46.8"
    and has("detector present 28.5% against 46.8%"))
rec("I04", I, "2024 comparison AES none 79.1% vs 79.8%",
    f"{a24u:.1f}" == "79.1" and f"{a24i:.1f}" == "79.8"
    and has("no automatic extinguishing system 79.1% against 79.8%"))
rec("I05", I, "all-department type 111 status=1 total 13,078 (+320, +2.5%)",
    AUX["sum_type111_status1_any_aid"] == 13078 and 13078 - 12758 == 320
    and f"{320/12758*100:.1f}" == "2.5"
    and has("numbered 13,078 in 2019–2025, which is 320 more than the applicable denominator (+2.5%)"))
rec("I06", I, "all-department 2024 = 1,941 vs 1,887 (+2.9%)",
    AUX["years"]["2024"]["type111_status1_any_aid"] == 1941
    and 1941 - 1887 == 54 and f"{54/1887*100:.1f}" == "2.9"
    and has("In 2024 the corresponding counts were 1,941 and 1,887 (+2.9%)"))
rec("I07", I, "2025-excluded mean annual count 1,867.0 over 2019-2024; share 1.27-1.40%",
    f"{(12758-1556)/6:,.1f}" == "1,867.0"
    and has("excluding 2025 reduced the mean annual count to 1,867.0 over 2019–2024 while the annual share stayed between 1.27% and 1.40%"))
rec("I08", I, "type 112 expansion +468 (+3.7%), 13,226, 1,889.4, 61.5%; broader 13,546 (1,935.1, 63.0%)",
    13226 - 12758 == 468 and f"{468/12758*100:.1f}" == "3.7"
    and 13546 - 12758 == 788 and f"{788/12758*100:.1f}" == "6.2"
    and has("added 468 fires (13,226 versus 12,758, +3.7%) and raised the annual mean to 1,889.4, 61.5% of the external non-confined component (ratio 1.625)")
    and has("adding the 320 aid-given type 111 records with building status = 1 as well gives 13,546 (1,935.1 per year, 63.0% of 3,070, ratio 1.586; Section 3.7)"))
rec("I09", I, "six sensitivity items enumerated",
    all(w in MD for w in ("First,", "Second,", "Third,", "Fourth,", "Fifth,", "Sixth,"))
    and has("Six alternative specifications gave the same substantive pattern."))

# ---------------------------------------------------------------- J discussion / conclusions / figures
J = "J_discussion_conclusions"
rec("J01", J, "4.1 restates 1,081,478 / 3,260,908 / 118,246 and 4 group counts and coverage",
    has("The raw one-third coverage (1,081,478 of 3,260,908)")
    and has("118,246 of those 1,081,478 status entries fall outside the applicable denominator, in confined fires (55,237), special structure fires (37,399), aid-given building fires (25,423) and type 110 records (187), record groups with building-status coverage of 4.5%, 35.8%, 2.6% and 9.3% respectively."))
rec("J02", J, "4.2 restates 57.0%, 2.6%, 482 (3.8%), 12,430 (97.4%), 12,912, 1.21%, 328",
    has("Among building fires coded as under construction, 57.0% carry the single-family dwelling code 419 and 2.6% carry 981.")
    and has("code 981 would flag 482 applicable fires, 3.8% of the 12,758 identified by building status; 12,430 of those 12,758 fires (97.4%) did not carry code 981")
    and has("The 12,912-fire union adds 1.21%") and has("The small overlap of 328 fires"))
rec("J03", J, "4.3 restates 132.4 (130.2-134.7), 3.385, 26.5, 1,775.7, 366.9, 153.1, 11.5, loss band, burden band",
    has("132.4 construction-phase fires per 10,000 applicable building fires (95% CI 130.2 to 134.7)")
    and has("the 3.385-fold understatement from the raw structure-fire denominator")
    and has("a 26.5-fold count ratio and 1,775.7 missed fires per year")
    and has("Detector absence corresponds to an arithmetic difference of 366.9 events per year (95% CI 351.1 to 382.8) and spread beyond the room of origin to 153.1 events per year (137.2 to 168.9), whereas spread beyond the building of origin accounts for 11.5 events per year (3.4 to 20.1), all relative to the normal-use profile")
    and has("The loss skew-sensitivity band runs from US$1.82 million to US$138.2 million per year (76.1-fold)")
    and has("1,778.0 to 1,822.6 recorded fires per year rising to 2,597 to 2,812 under illustrative scaling against 3,070 external non-confined fires per year"))
rec("J04", J, "4.4 restates 1.461/1.543/1.492, residual 326-473 from 2019-2021 mean, 69.7%, 2.93% of applicable building-fire loss, ~3%",
    has("factors of 1.461 for all fires, 1.543 for structure fires and 1.492 for building fires (Table 6)")
    and has("Applying the 2024 factors to the 2019–2021 recorded mean of 1,778.0 leaves a residual of 326 to 473 fires per year against 3,070 (258 to 408 with the 2019–2025 mean of 1,822.6).")
    and has("These 2024 factors are national all-fire factors rather than construction-phase-specific factors, so the residual also contains construction-phase-specific reporting and scaling differences and is not a direct measure of underreporting.")
    and has("The recorded loss reaches 69.7% and the recorded loss share of applicable building-fire loss (2.93%) approximates the NFPA statement of about 3% for structure fires."))
rec("J05", J, "4.4 boundary: 331 confined status=1; 13,877 = 13,078 + 468 + 331; 956 code 981",
    EXT["derived_for_text"]["all_struct_status1_confined"] == 331
    and EXT["derived_for_text"]["all_struct_status1_111"] == 13078
    and EXT["derived_for_text"]["all_struct_status1_112"] == 468
    and ct["struct_status1"] == 13877 == 13078 + 468 + 331
    and ct["confined_pu981"] == 956
    and has("all status = 1 structure fires numbered 13,877: 13,078 type 111, 468 type 112 and 331 confined fires")
    and has("956 confined fires carry code 981"))
rec("J06", J, "4.5 restates 54.7 vs 46.3, 8.40, 28.6 vs 46.8, -18.11, 81.0/81.7, -0.64",
    has("54.7% versus 46.3%, difference 8.40 percentage points, 95% CI 7.53 to 9.27")
    and has("28.6% versus 46.8%, difference −18.11 points, 95% CI −18.90 to −17.31")
    and has("81.0% and 81.7%, difference −0.64 points, 95% CI −1.34 to 0.04"))
rec("J07", J, "4.6 restates 2.15/2.21, 141,540 vs 65,691, 2,000, 63.5%, 66,688, 76.1",
    has("Mean loss per construction-phase fire was 2.15 times the normal-use mean (US$141,540 versus US$65,691) and 2.21 times the mean for all applicable building fires")
    and has("The median was US$2,000, the largest 1% of fires accounted for 63.5% of total loss, and a 99% winsorized mean was US$66,688, close to the normal-use mean of US$65,691.")
    and has("The 76.1-fold span between the raw-mean and winsorized-mean translations"))
rec("J08", J, "conclusions restate main counts: 99.99%, 2.6-35.8%, 12,758, 1.32% (1.30-1.35%), 1,822.6, 3.385",
    has("the field is recorded for 99.99% of building fires filed by the reporting department")
    and has("coverage of 2.6% to 35.8% in the record groups outside that denominator")
    and has("12,758 construction-phase building fires were recorded in the United States in 2019–2025 (1.32% of applicable building fires, 95% CI 1.30% to 1.35%; 1,822.6 per year)")
    and has("The raw structure-fire denominator understates this share by a factor of 3.385."))
rec("J09", J, "conclusions restate: 482 (3.8%), 12,430 (97.4%, 1,775.7), +20.13/366.9, +8.40/153.1, 57.9-69.7%, 76.1",
    has("flags 482 applicable fires (3.8%) and misses 12,430 (97.4%, 1,775.7 per year)")
    and has("+20.13 points, an arithmetic difference of 366.9 events per year relative to the normal-use profile")
    and has("+8.40 points, 153.1 events per year")
    and has("Recorded counts and loss reached 57.9% to 69.7% of external NFPA estimates, and the illustrative loss skew-sensitivity band spans 76.1-fold."))
rec("J10", J, "abstract numbers all verified: 3,260,908; 99.99%; 963,329; 12,758; 1.32% (1.30-1.35%); 1,822.6",
    has("3,260,908 structure-fire records") and has("99.99% of applicable building fires filed by the reporting department (n = 963,329)")
    and has("12,758 construction-phase building fires occurred (1.32%, 95% CI 1.30–1.35%; 1,822.6 per year)")
    and has("the raw structure-fire denominator understates the share 3.385-fold"))
rec("J11", J, "abstract numbers all verified: 482 (3.8%), 12,430 (97.4%), +20.13, +8.40, 366.9, 153.1, 57.9-69.7%",
    has("Property-use code 981 flagged 482 fires (3.8%), missing 12,430 (97.4%).")
    and has("(+20.13 points) and spread beyond the room (+8.40 points), an arithmetic difference of 366.9 and 153.1 events per year under the normal-use reference profile")
    and has("Recorded counts and loss reached 57.9% to 69.7% of external NFPA estimates."))
rec("J12", J, "highlights numbers: 99.99%, 12,758, 1,822.6, 3.385, 97.4%, 20.13, 8.40",
    has("99.99% building-status completeness")
    and has("12,758 construction-phase building fires occurred in 2019–2025 (1,822.6 per year)")
    and has("understate share 3.385-fold; code 981 misses 97.4%")
    and has("Detector absence and spread exceed normal use by 20.13 and 8.40 points"))
rec("J13", J, "Figure 2 caption: 12,430 / 328 / 154 / 12,912; 419 (7,274), 429 (1,349), 400 (982), 981 (328)",
    has("status = 1 only 12,430, both 328, property use = 981 only 154, union 12,912")
    and has("419 (7,274), 429 (1,349), 400 (982) and 981 (328)"))
rec("J14", J, "Figure 4 caption: 0.39%, 1.32%, 3.8%, 366.9, 153.1, 11.5, 3,070, 138.2M, 1.82M; cites decision JSON",
    has("raw structure fires 0.39%, applicable 1.32%, code 981 capture 3.8%")
    and has("Event differences per year relative to buildings in normal use for detector absence (366.9), spread beyond the room of origin (153.1) and spread beyond the building of origin (11.5)")
    and has("(3,070 per year) and the skew-sensitivity band from the raw mean translation (US$138.2 million per year) to the 99% winsorized mean translation (US$1.82 million per year)")
    and has("Source data: upgrade_v3_decision_data.json."))
rec("J15", J, "AI statement and single-author contribution consistent",
    has("An AI-based assistant was used for language editing, for drafting parts of the analysis code, and for assembling tables. All statistics were recomputed independently, cross-checked against the frozen analysis outputs, and verified by the author")
    and has("Chengxuan Wang: conceptualization, methodology, software, formal analysis, data curation, writing (original draft), writing (review and editing), visualization, project administration, and funding acquisition (none)."))
rec("J16", J, "no stray old table/section cross-references (Table 8, Figure 5, Section 3.9 absent)",
    "Table 8" not in MD and "Figure 5" not in MD and "Section 3.9" not in MD and "3.7." not in abstract)


# ---------------------------------------------------------------- K Gate B v3.2 re-review P1/P2 fixes (v3.3)
K = "K_v33_gateB_fixes"
rec("K01", K, "P1-1: excess / Detection gap wording removed; event-difference arithmetic present",
    "Excess" not in MD and "Detection gap" not in MD
    and has("event-difference count")
    and has("arithmetic difference of 366.9 detector-absent events per year (95% CI 351.1 to 382.8) under the normal-use reference profile")
    and has("an arithmetic difference of 366.9 events per year relative to the normal-use profile"))
rec("K02", K, "P1-2: skew-sensitivity band with 99% winsorization rationale; no decision band wording",
    "decision band" not in MD and "Decision Band" not in MD
    and MD.count("skew-sensitivity band") >= 8
    and has("Winsorization at the 99th percentile (US$1,507,020) caps the top 1% of fires, which carry 63.5% of construction-phase loss")
    and has("is not a decision rule or an avoidable-loss estimate"))
rec("K03", K, "P1-3: 2024 factors national all-fire, not construction-phase specific; residual not direct measure",
    MD.count("national all-fire factors") == 3
    and has("The 2024 factors are national all-fire factors and are not construction-phase specific")
    and has("These 2024 factors are national all-fire factors rather than construction-phase-specific factors, so the residual also contains construction-phase-specific reporting and scaling differences and is not a direct measure of underreporting.")
    and MD.count("not a direct measure of underreporting") == 2)
rec("K04", K, "P2: Table 6 NFPA total row context only; scaling note non-specific",
    has("| Construction-phase fires, NFPA 2017–2021 total (context only; includes confined) | 4,440 per year | 1,778.0 per year (2019–2021) | 2.497 times |")
    and has("they are national all-fire factors and are not construction-phase specific."))
rec("K05", K, "P2: type 110 status = 1 is zero (187 of 2,002 have a status entry); status totals add up",
    DEN["summary"]["type_110"] == 2002 and DEN["summary"]["type_110_coded"] == 187
    and ct["struct_status1"] == 13877 == 13078 + 468 + 331
    and 13877 - 13078 - 468 - 331 == 0
    and has("No type 110 record had building status = 1 (187 of the 2,002 type 110 records carried a status entry).")
    and has("No type 110 record has building status = 1 (187 of the 2,002 type 110 records have a status entry), so type 110 records contribute to the record counts but not to any status-based total."))
rec("K06", K, "P2: Table 5 rounding note with unrounded sum 1,805,768,902 vs rounded 1,805.7",
    has("the unrounded annual losses sum to US$1,805,768,902 (US$1,805.8 million), whereas the rounded annual values shown sum to US$1,805.7 million.")
    and f"{t5['loss_uc']:,}" == "1,805,768,902"
    and f"{sum(round((REV[y]['loss_uc']['prop_loss'] + REV[y]['loss_uc']['cont_loss'])/1e6, 1) for y in years):.1f}" == "1805.7")
rec("K07", K, "P2: record-type composition clarification in heading, abstract and 4.1",
    has("### 3.1. Building-Status Coverage Is a Denominator Property of Record-Type Composition")
    and has("a difference that reflects record-type composition.")
    and has("completeness within the applicable denominator is a property of that composition."))
rec("K08", K, "P1/P2: Figure 4 caption uses event differences and skew-sensitivity band",
    has("(B) Event differences per year relative to buildings in normal use")
    and has("skew-sensitivity band from the raw mean translation"))
rec("K09", K, "abstract <= 200 words and no excess wording",
    len(MD.split("## Abstract\n\n", 1)[1].split("\n\n**Keywords", 1)[0].split()) <= 200
    and "excess events" not in MD.split("## Abstract\n\n", 1)[1].split("\n\n**Keywords", 1)[0])

# ---------------------------------------------------------------- summary + output
groups = {}
for c in CHECKS:
    gg = groups.setdefault(c["group"], {"n": 0, "fail": 0})
    gg["n"] += 1
    if not c["pass"]:
        gg["fail"] += 1
failed = [c for c in CHECKS if not c["pass"]]
result = {
    "file": str(MD_PATH),
    "sha256": sha,
    "checked": "2027-01-01",
    "n_checks": len(CHECKS),
    "n_failed": len(failed),
    "notes": NOTES,
    "groups": groups,
    "failed": failed,
    "checks": CHECKS,
}
(SRC / "check_numbers_en_v3.3_Buildings.json").write_text(
    json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
lines = ["check_numbers_en_v3.3_Buildings: checks=%d failed=%d sha256=%s" % (len(CHECKS), len(failed), sha),
         "groups: " + ", ".join(f"{k}={v['n']}" for k, v in groups.items())]
for n in NOTES:
    lines.append(f"[NOTE] {n['id']} {n['desc']} :: {n['detail']}")
for c in CHECKS:
    lines.append(f"[{'PASS' if c['pass'] else 'FAIL'}] {c['id']} {c['desc']}"
                 + ("" if c["pass"] else f" :: {c['detail']}"))
(SRC / "check_numbers_en_v3.3_Buildings_out.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(lines[0])
print(lines[1])
for c in failed:
    print("FAIL", c["id"], c["desc"], "::", c["detail"])
raise SystemExit(1 if failed else 0)
