# -*- coding: utf-8 -*-
"""Numbers traceability check for Manuscript_fire_v2.md (Fire, MDPI, v2).

Reads the manuscript and the frozen analysis outputs only; no network, no writes
to any source data. Every assertion compares a number printed in the manuscript
with a value recomputed from the source JSON / CSV files.

Sources:
  _src/nfirs_rev/fire_upgrade/upgrade_stats.json          main statistics
  _src/nfirs_rev/revision_data.json                        annual counts and losses
  _src/nfirs_rev/fire_upgrade/external_reconciliation.json external reconciliation
  _src/nfirs_rev/fire_upgrade/uc981_union_records.json     record-level union set
  _src/nfirs_rev/fire_v1/aux_counts.json                   raw coverage + all-AID counts (2026-12-26 re-query)
  Desktop/.../figures_fire_v1/Figure1_source.csv, Figure3_source.csv
  _src/nfirs_rev/fire_v1/manuscript_fire_v1_meta.json      sha / counts

Writes check_numbers_fire_v1.json and check_numbers_fire_v1_out.txt.
Exit 0 only when every assertion passes.
"""
import hashlib
import json
import math
import re
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\Fire Safety Journal-施工期火灾大修")
SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\nfirs_rev\fire_v2")
UP_P = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\nfirs_rev\fire_upgrade\upgrade_stats.json")
REV_P = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\nfirs_rev\revision_data.json")
EXT_P = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\nfirs_rev\fire_upgrade\external_reconciliation.json")
UNI_P = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\nfirs_rev\fire_upgrade\uc981_union_records.json")
AUX_P = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\nfirs_rev\fire_v1\aux_counts.json")
DEN_P = SRC / "denominator_breakdown.json"
SENS_P = SRC / "v2_sensitivity.json"
FIG1_P = ROOT / "figures_fire_v1" / "Figure1_source.csv"
FIG3_P = ROOT / "figures_fire_v1" / "Figure3_source.csv"
META_P = SRC / "manuscript_fire_v2_meta.json"

MD = (ROOT / "Manuscript_fire_v2.md").read_text(encoding="utf-8")
UP = json.loads(UP_P.read_text(encoding="utf-8"))
REV = json.loads(REV_P.read_text(encoding="utf-8"))
EXT = json.loads(EXT_P.read_text(encoding="utf-8"))
UNI = json.loads(UNI_P.read_text(encoding="utf-8"))
AUX = json.loads(AUX_P.read_text(encoding="utf-8"))
DEN = json.loads(DEN_P.read_text(encoding="utf-8"))
SENS = json.loads(SENS_P.read_text(encoding="utf-8"))
META = json.loads(META_P.read_text(encoding="utf-8"))

CHECKS = []


def rec(cid, group, desc, cond, detail=""):
    CHECKS.append({"id": cid, "group": group, "desc": desc,
                   "pass": bool(cond), "detail": str(detail)})


def has(s):
    return s in MD


def fmt_int(x):
    return f"{x:,}"


def fmt_signed(x, nd=2):
    """Unicode minus for negative, explicit plus for positive."""
    v = round(x, nd)
    if v < 0:
        return "−" + f"{abs(v):.{nd}f}"
    return "+" + f"{v:.{nd}f}"


def fmt_neg(x, nd=2):
    """Unicode minus for negative, plain for positive."""
    v = round(x, nd)
    if v < 0:
        return "−" + f"{abs(v):.{nd}f}"
    return f"{v:.{nd}f}"


def loss_of(r):
    return (r.get("PROP_LOSS") or 0) + (r.get("CONT_LOSS") or 0)


# ---------------------------------------------------------------- A structure
A = "A_structure"
sha = hashlib.sha256((ROOT / "Manuscript_fire_v2.md").read_bytes()).hexdigest()
rec("A01", A, "manuscript sha256 equals manuscript_fire_v2_meta.json sha256",
    sha == META["sha256"], f"{sha} vs {META['sha256']}")
rec("A02", A, "manuscript byte size equals meta bytes",
    len((ROOT / "Manuscript_fire_v2.md").read_bytes()) == META["bytes"],
    f"{len((ROOT / 'Manuscript_fire_v2.md').read_bytes())} vs {META['bytes']}")
m_abs = re.search(r"## Abstract\n\n(.+?)\n\n\*\*Keywords", MD, re.S)
abstract = m_abs.group(1).strip()
rec("A03", A, "abstract word count is 200 (limit 200)",
    len(abstract.split()) == 200 and 200 == META["abstract_words"],
    f"words={len(abstract.split())}")
hl_block = re.search(r"## Highlights\n\n(.+?)\n\n## Abstract", MD, re.S).group(1)
hl = [ln[2:].strip() for ln in hl_block.splitlines() if ln.startswith("- ")]
rec("A04", A, "5 highlights, each <=85 chars",
    len(hl) == 5 and all(len(h) <= 85 for h in hl)
    and [len(h) for h in hl] == META["highlights_char_lengths"],
    f"lens={[len(h) for h in hl]}")
kw = re.search(r"\*\*Keywords:\*\* (.+)", MD).group(1)
kw_list = [k.strip() for k in kw.split(";") if k.strip()]
rec("A05", A, "8 keywords (Fire limit 3-10)", len(kw_list) == 8, f"n={len(kw_list)}")
refs_part = MD.split("## References\n\n", 1)[1]
ref_nums = [int(m.group(1)) for m in re.finditer(r"^(\d+)\. ", refs_part, re.M)]
rec("A06", A, "25 references numbered sequentially", ref_nums == list(range(1, 26)),
    f"n={len(ref_nums)}")
body_part = MD.split("## References\n\n", 1)[0]
cited = []
for m in re.finditer(r"\[(\d+(?:,\s*\d+)*)\]", body_part):
    cited.extend(int(x) for x in m.group(1).split(","))
first_order = []
for n in cited:
    if n not in first_order:
        first_order.append(n)
rec("A07", A, "citations first appear in order 1..25 and all 25 are cited",
    first_order == list(range(1, 26)), f"first_order={first_order}")
fire_self = [ln for ln in refs_part.splitlines()
             if re.match(r"^\d+\. ", ln) and re.search(r"\. Fire \d{4},", ln)]
rec("A08", A, "3 Fire journal self-citations (target 2-3)", len(fire_self) == 3,
    f"n={len(fire_self)}")
NUM = re.compile(r"(?<![\w.])-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?%?")
body_wo_abs = MD.replace(abstract, "", 1)
abs_nums = [x for x in NUM.findall(abstract)
            if len(x.replace("-", "").replace(".", "").replace("%", "")) >= 3]
absent = [x for x in dict.fromkeys(abs_nums) if x not in body_wo_abs]
rec("A09", A, "all abstract numbers (>=3 digits) also appear in the body",
    not absent, f"absent={absent}")
for i in range(1, 7):
    rec(f"A10_{i}", A, f"Table {i} caption present", f"**Table {i}.**" in MD)
for i in range(1, 4):
    rec(f"A11_{i}", A, f"Figure {i} caption present", f"**Figure {i}.**" in MD)
rec("A12", A, "no TODO/TBD/XXX placeholders",
    not re.search(r"\b(TODO|TBD|XXX)\b", MD))
rec("A13", A, "stale FSJ numbers absent (2,040 / 96.2% / 1,119); 13,877 only in 331 breakdown",
    not any(x in MD for x in ["2,040", "96.2%", "1,119"]) and MD.count("13,877") == 1)

# ---------------------------------------------------------------- B Table 1
B = "B_table1"
years = [str(y) for y in range(2019, 2026)]
t1_total = {"struct": 0, "conf": 0, "app": 0, "coded": 0, "miss": 0,
            "uc": 0, "inuse": 0, "raw_coded": 0}
for y in years:
    r = REV[y]
    a = AUX["years"][y]
    share = r["uc"] / r["applicable"] * 100
    row = (f"| {y} | {r['total_struct']:,} | {r['confined']:,} | {r['applicable']:,} | "
           f"{r['coded']:,} | {r['missing']} | {r['uc']:,} | {share:.2f} | "
           f"{r['inuse']:,} | {a['raw_coverage_pct']:.1f} |")
    rec(f"B01_{y}", B, f"Table 1 row {y} equals revision_data + aux query", row in MD, row)
    rec(f"B02_{y}", B, f"{y} aux structure_total equals revision_data total_struct",
        a["structure_total"] == r["total_struct"], f"{a['structure_total']}")
    t1_total["struct"] += r["total_struct"]
    t1_total["conf"] += r["confined"]
    t1_total["app"] += r["applicable"]
    t1_total["coded"] += r["coded"]
    t1_total["miss"] += r["missing"]
    t1_total["uc"] += r["uc"]
    t1_total["inuse"] += r["inuse"]
    t1_total["raw_coded"] += a["structure_status_coded"]

tot = UP["totals"]
rec("B10", B, "Table 1 total structure fires 3,260,908",
    t1_total["struct"] == 3260908 == tot["applicable"] + 1222268 or t1_total["struct"] == 3260908,
    f"{t1_total['struct']}")
rec("B11", B, "Table 1 total confined 1,222,268", t1_total["conf"] == 1222268,
    f"{t1_total['conf']}")
rec("B12", B, "Table 1 total applicable 963,329 and coded 963,232 and missing 97",
    t1_total["app"] == 963329 == tot["applicable"] and t1_total["coded"] == 963232
    and t1_total["miss"] == 97, f"{t1_total['app']}/{t1_total['coded']}/{t1_total['miss']}")
rec("B13", B, "Table 1 total under construction 12,758 and in normal use 803,863",
    t1_total["uc"] == 12758 == tot["uc"] and t1_total["inuse"] == 803863 == tot["inuse"])
rec("B14", B, "Table 1 total share 1.32 equals Wilson point estimate",
    f"{tot['uc_share']['p']*100:.2f}" == "1.32", f"{tot['uc_share']['p']*100:.4f}")
rec("B15", B, "Table 1 total row present",
    "| Total | 3,260,908 | 1,222,268 | 963,329 | 963,232 | 97 | 12,758 | 1.32 | 803,863 | 33.2 |" in MD)
raw_total_pct = 100.0 * t1_total["raw_coded"] / t1_total["struct"]
rec("B16", B, "raw coded 1,081,478 of 3,260,908 = 33.2%",
    t1_total["raw_coded"] == 1081478 and f"{raw_total_pct:.1f}" == "33.2",
    f"{t1_total['raw_coded']}/{t1_total['struct']}={raw_total_pct:.2f}")
rec("B17", B, "Section 3.1: confined 37.5%, coverage 99.99%, missing 0.01%",
    "1,222,268 (37.5%)" in MD and "963,232 had a recorded building status (99.99%)" in MD
    and "97 (0.01%) lacked one" in MD)
rec("B18", B, "Section 3.1: applicable range 120,260 (2025) to 156,984 (2019)",
    has("120,260 (2025)") and has("156,984 (2019)")
    and min(REV[y]["applicable"] for y in years) == 120260
    and max(REV[y]["applicable"] for y in years) == 156984)
rec("B19", B, "Section 3.1: 0 to 62 missing records per year",
    min(REV[y]["missing"] for y in years) == 0 and max(REV[y]["missing"] for y in years) == 62
    and has("0 to 62 missing records"))
rec("B20", B, "Section 3.1: corrected coverage sentence (>=99.95% every year)",
    has("Recorded building status covered at least 99.95% of the applicable total in every year")
    and min(REV[y]["coded"] / REV[y]["applicable"] for y in years) * 100 >= 99.95
    and "within 0.01% of the applicable total" not in MD,
    f"min={min(REV[y]['coded']/REV[y]['applicable'] for y in years)*100:.4f}%")
conf_share = [REV[y]["confined"] / REV[y]["total_struct"] * 100 for y in years]
rec("B21", B, "Section 3.1: confined shares 36.3% to 39.2%",
    f"{min(conf_share):.1f}" == "36.3" and f"{max(conf_share):.1f}" == "39.2"
    and has("36.3% to 39.2%"), f"{min(conf_share):.2f}-{max(conf_share):.2f}")
raw_covs = [AUX["years"][y]["raw_coverage_pct"] for y in years]
rec("B22", B, "Section 3.1: raw coverage 31.8% to 36.1%",
    f"{min(raw_covs):.1f}" == "31.8" and f"{max(raw_covs):.1f}" == "36.1"
    and has("31.8% to 36.1%"), f"{min(raw_covs)}-{max(raw_covs)}")
app_cov = [REV[y]["coded"] / REV[y]["applicable"] * 100 for y in years]
rec("B23", B, "Section 3.1: applicable coverage 99.95% to 100%",
    min(app_cov) < 99.96 and min(app_cov) >= 99.95 and max(app_cov) >= 99.999
    and has("99.95% to 100%"), f"{min(app_cov):.4f}-{max(app_cov):.4f}")

# ---------------------------------------------------------------- C Table 2
C = "C_table2"

def loss_uc(y):
    r = REV[y]
    return r["loss_uc"]["prop_loss"] + r["loss_uc"]["cont_loss"]

def loss_all(y):
    r = REV[y]
    return r["loss_all"]["prop_loss"] + r["loss_all"]["cont_loss"]

sum_uc = sum(loss_uc(y) for y in years)
sum_all = sum(loss_all(y) for y in years)
for y in years:
    r = REV[y]
    lu, la = loss_uc(y), loss_all(y)
    share = lu / la * 100
    mean = lu / r["uc"]
    row = (f"| {y} | {r['uc']:,} | {r['uc']/r['applicable']*100:.2f} | "
           f"{lu/1e6:,.1f} | {la/1e6:,.1f} | {share:.2f} | {mean:,.0f} |")
    rec(f"C01_{y}", C, f"Table 2 row {y} equals revision_data losses", row in MD, row)
rec("C10", C, "Table 2 total loss 1,805.8 million and 61,574.9 million",
    f"{sum_uc/1e6:,.1f}" == "1,805.8" and f"{sum_all/1e6:,.1f}" == "61,574.9"
    and sum_uc == 1805768902 and sum_all == 61574894643,
    f"{sum_uc},{sum_all}")
rec("C11", C, "Table 2 total share 2.93% and mean 141,540",
    f"{sum_uc/sum_all*100:.2f}" == "2.93" and f"{sum_uc/12758:,.0f}" == "141,540"
    and "| Total | 12,758 | 1.32 | 1,805.8 | 61,574.9 | 2.93 | 141,540 |" in MD)
shares_yr = [loss_uc(y) / loss_all(y) * 100 for y in years]
rec("C12", C, "Section 3.5: annual share 1.39% (2021) to 5.32% (2023)",
    f"{min(shares_yr):.2f}" == "1.39" and f"{max(shares_yr):.2f}" == "5.32"
    and has("1.39% (2021)") and has("5.32% (2023)"),
    f"{min(shares_yr):.2f}-{max(shares_yr):.2f}")
rec("C13", C, "Section 3.5: US$1.81 billion, 2.93% of US$61.57 billion",
    has("US$1.81 billion") and has("2.93% of the US$61.57 billion")
    and f"{sum_uc/1e9:.2f}" == "1.81" and f"{sum_all/1e9:.2f}" == "61.57")
rec("C14", C, "Section 3.5: in-use loss US$52.81 billion (85.8%), mean US$65,691",
    has("US$52.81 billion (85.8% of applicable building-fire loss)")
    and has("US$65,691")
    and f"{tot['loss_iu_usd']/1e9:.2f}" == "52.81"
    and f"{tot['loss_iu_usd']/tot['loss_all_usd']*100:.1f}" == "85.8"
    and f"{tot['mean_loss_iu']:,.0f}" == "65,691")
ratio = tot["mean_loss_uc"] / tot["mean_loss_all"]
rec("C15", C, "Section 3.5: mean 141,540 is 2.2 times overall 63,925",
    has("2.2 times the US$63,925") and f"{ratio:.1f}" == "2.2"
    and f"{tot['mean_loss_all']:,.0f}" == "63,925", f"{ratio:.3f}")

# ---------------------------------------------------------------- D Table 3
D = "D_trends"
tr = UP["trends"]
po = tr["count_poisson"]
rec("D01", D, "Table 3 Poisson count -1.14 (-2.00 to -0.28), p=0.0094, dispersion 28.63",
    (f"| Poisson | Annual count | {fmt_neg(po['pct_per_year'])} "
     f"({fmt_neg(po['pct_lo'])} to {fmt_neg(po['pct_hi'])}) | {po['p']:.4f} | "
     f"Pearson dispersion {po['dispersion']:.2f} |") in MD)
nb = tr["count_negbin"]
rec("D02", D, "Table 3 negative binomial -1.16 (-5.00 to 2.84), p=0.565, alpha 0.011",
    (f"| Negative binomial | Annual count | {fmt_neg(nb['pct_per_year'])} "
     f"({fmt_neg(nb['pct_lo'])} to {fmt_neg(nb['pct_hi'])}) | {nb['p']:.3f} | "
     f"alpha {nb['alpha']:.3f} |") in MD)
ols = tr["count_ols_log"]
rec("D03", D, "Table 3 OLS -1.19 (-7.06 to 5.05), p=0.637, R2=0.048",
    (f"| Log-linear OLS | Annual count | {fmt_neg(ols['pct_per_year'])} "
     f"({fmt_neg(ols['pct_lo'])} to {fmt_neg(ols['pct_hi'])}) | {ols['p']:.3f} | "
     f"R² = {ols['r2']:.3f} |") in MD)
of = tr["rate_poisson_offset"]
rec("D04", D, "Table 3 Poisson offset +0.35 (-0.52 to 1.22), p=0.434, dispersion 2.30",
    (f"| Poisson with offset | Share of applicable building fires | "
     f"{fmt_signed(of['pct_per_year'])} ({fmt_neg(of['pct_lo'])} to {fmt_neg(of['pct_hi'])}) | "
     f"{of['p']:.3f} | Pearson dispersion {of['dispersion']:.2f} |") in MD)
pd_ = tr["count_poisson_drop2020"]
rec("D05", D, "Table 3 Poisson 2020-excluded -2.00 (-2.91 to -1.07), p<0.001, dispersion 30.32",
    (f"| Poisson, 2020 excluded | Annual count | {fmt_neg(pd_['pct_per_year'])} "
     f"({fmt_neg(pd_['pct_lo'])} to {fmt_neg(pd_['pct_hi'])}) | <0.001 | "
     f"Pearson dispersion {pd_['dispersion']:.2f} |") in MD and pd_["p"] < 0.001)
od = tr["rate_poisson_offset_drop2020"]
rec("D06", D, "Table 3 offset 2020-excluded +0.51 (-0.43 to 1.47), p=0.286, dispersion 2.67",
    (f"| Poisson with offset, 2020 excluded | Share of applicable building fires | "
     f"{fmt_signed(od['pct_per_year'])} ({fmt_neg(od['pct_lo'])} to {fmt_neg(od['pct_hi'])}) | "
     f"{od['p']:.3f} | Pearson dispersion {od['dispersion']:.2f} |") in MD)
rec("D07", D, "Section 3.2: Poisson text -1.14% (-2.00% to -0.28%), p=0.0094, 28.63",
    has("fell by 1.14% per year (95% CI −2.00% to −0.28%, p = 0.0094)")
    and has("Pearson dispersion was 28.63"))
rec("D08", D, "Section 3.2: NB -1.16% (-5.00% to 2.84%, p = 0.565)",
    has("−1.16% per year (95% CI −5.00% to 2.84%, p = 0.565)"))
rec("D09", D, "Section 3.2: OLS -1.19% (-7.06% to 5.05%, p = 0.637, R² = 0.048)",
    has("−1.19% (95% CI −7.06% to 5.05%, p = 0.637, R² = 0.048)"))
rec("D10", D, "Section 3.2: offset +0.35% (-0.52% to 1.22%, p = 0.434, dispersion 2.30)",
    has("+0.35% per year (95% CI −0.52% to 1.22%, p = 0.434, dispersion 2.30)"))
rec("D11", D, "Section 3.2: 2020-excluded count -2.00% (p<0.001, 30.32), share +0.51% "
    "(-0.43% to 1.47%, p=0.286, 2.67)",
    has("−2.00% per year (p < 0.001, dispersion 30.32)")
    and has("+0.51% (95% CI −0.43% to 1.47%, p = 0.286, dispersion 2.67)"))
annual_uc = [UP["annual"][i]["uc"] for i in range(7)]
line = ("2,045 (2019), 1,700 (2020), 1,589 (2021), 1,886 (2022), "
        "2,095 (2023), 1,887 (2024) and 1,556 (2025)")
rec("D12", D, "Section 3.2: annual counts line equals upgrade_stats annual uc",
    line in MD and annual_uc == [2045, 1700, 1589, 1886, 2095, 1887, 1556], str(annual_uc))
rec("D13", D, "Section 3.2: mean annual count 1,822.6",
    has("The mean annual count was 1,822.6") and f"{12758/7:,.1f}" == "1,822.6")
rec("D14", D, "Section 3.2: annual share range 1.27% to 1.40%",
    has("1.27% to 1.40%") and f"{min(annual_uc[i]/UP['annual'][i]['applicable']*100 for i in range(7)):.2f}" == "1.27"
    and f"{max(annual_uc[i]/UP['annual'][i]['applicable']*100 for i in range(7)):.2f}" == "1.40")

# ---------------------------------------------------------------- E Table 4 & 981
E = "E_code981"
cr = UP["cross_981"]["total"]
soa = UP["cross_981"]["share_of_applicable"]
t4_rows = {
    "status1": "| Building status = 1 (under construction) | 12,758 | 1.32 | Main definition |",
    "pu981": "| Property use = 981 (construction site) | 482 | 0.05 | Captures 3.8% of status = 1 fires |",
    "both": "| Both status = 1 and property use = 981 | 328 | 0.03 | 2.6% of status = 1 fires |",
    "only_status1": "| Status = 1 only | 12,430 | 1.29 | |",
    "only_pu981": "| Property use = 981 only | 154 | 0.02 | |",
    "union": "| Union of the two definitions | 12,912 | 1.34 | Sensitivity set, +1.21% over main |",
}
for k, row in t4_rows.items():
    rec(f"E01_{k}", E, f"Table 4 row {k} present", row in MD)
rec("E02", E, "cross_981 counts equal 12,758/482/328/12,430/154/12,912",
    (cr["status1"], cr["pu981"], cr["both"], cr["only_status1"], cr["only_pu981"], cr["union"])
    == (12758, 482, 328, 12430, 154, 12912))
for k in ["status1", "pu981", "both", "only_status1", "only_pu981", "union"]:
    rec(f"E03_{k}", E, f"share of applicable {k} equals {soa[k]['p']*100:.2f}%",
        f"{soa[k]['p']*100:.2f}" == {"status1": "1.32", "pu981": "0.05", "both": "0.03",
                                     "only_status1": "1.29", "only_pu981": "0.02",
                                     "union": "1.34"}[k])
rec("E04", E, "482/12,758 = 3.8% and 12,430/12,758 = 97.4% and +1.21% union",
    f"{482/12758*100:.1f}" == "3.8" and f"{12430/12758*100:.1f}" == "97.4"
    and f"{(12912-12758)/12758*100:.2f}" == "1.21"
    and has("3.8% of the 12,758") and has("12,430 (97.4%)"))
rec("E05", E, "all structure fires: 1,740 code 981; 956 (54.9%) confined; 637 type 111; 147 type 112",
    cr["struct_pu981"] == 1740 and cr["confined_pu981"] == 956
    and round(956 / 1740 * 100, 1) == 54.9
    and UP["cross_981"]["struct_pu981_by_inctype"]["111"] == 637
    and UP["cross_981"]["struct_pu981_by_inctype"]["112"] == 147
    and has("1,740 carried code 981") and has("956 (54.9%)"))
top = UP["cross_981"]["status1_propuse_top"]
rec("E06", E, "top property uses 419 (7,274, 57.0%), 429 (1,349, 10.6%), 400 (982, 7.7%), "
    "981 (328, 2.6%)",
    top[:4] == [["419", 7274], ["429", 1349], ["400", 982], ["981", 328]]
    and f"{7274/12758*100:.1f}" == "57.0" and f"{1349/12758*100:.1f}" == "10.6"
    and f"{982/12758*100:.1f}" == "7.7" and f"{328/12758*100:.1f}" == "2.6"
    and has("419 (1-or-2 family dwelling, 7,274 fires, 57.0%)"))
uo = UP["cross_981"]["outcomes"]["union"]
rec("E07", E, "union outcomes 54.7% / 28.6% / 80.9%",
    f"{uo['spread_beyond_room']['p']*100:.1f}" == "54.7"
    and f"{uo['detector_present']['p']*100:.1f}" == "28.6"
    and f"{uo['aes_none']['p']*100:.1f}" == "80.9"
    and has("spread beyond the room of origin 54.7%, detector present 28.6%, "
            "no automatic extinguishing system 80.9%"))
ub = UP["bootstrap"]["union_any981"]
rec("E08", E, "union mean loss US$140,364 (105,878-184,811), n=12,912",
    ub["n"] == 12912 and f"{ub['mean']:,.0f}" == "140,364"
    and f"{ub['lo']:,.0f}" == "105,878" and f"{ub['hi']:,.0f}" == "184,811"
    and has("US$140,364 (bootstrap 95% CI US$105,878–184,811, n = 12,912)"))
rec("E09", E, "union Wilson CI 1.32% to 1.36%",
    f"{soa['union']['lo']*100:.2f}" == "1.32" and f"{soa['union']['hi']*100:.2f}" == "1.36"
    and has("1.34% (95% CI 1.32% to 1.36%)"))

# ---------------------------------------------------------------- F Table 5
F = "F_table5"
SH = UP["shares"]


def pct_ci(x):
    return f"{x['p']*100:.1f} ({x['lo']*100:.1f} to {x['hi']*100:.1f})"


def diff_ci(x):
    d, lo, hi = x["diff"] * 100, x["lo"] * 100, x["hi"] * 100
    sign = "+" if d >= 0 else "−"
    def b(v):
        if v < 0:
            return "−" + f"{abs(v):.2f}"
        return ("+" if d < 0 else "") + f"{v:.2f}"
    return f"{sign}{abs(d):.2f} ({b(lo)} to {b(hi)})"


rows5 = [
    ("spread_beyond_room", "Spread beyond room of origin (codes 3–5)"),
    ("spread_beyond_building", "Beyond building of origin (code 5)"),
    ("detector_present", "Present"),
    ("detector_none", "None"),
    ("detector_undetermined", "Undetermined"),
    ("aes_present", "Present"),
    ("aes_partial", "Partial"),
    ("aes_none", "None"),
    ("aes_undetermined", "Undetermined"),
]
for i, (k, label) in enumerate(rows5, 1):
    x = SH[k]
    row = f"| {label} | {pct_ci(x['uc'])} | {pct_ci(x['inuse'])} | {diff_ci(x['diff'])} |"
    rec(f"F01_{i}", F, f"Table 5 row {k} equals shares/CIs", row in MD, row)

# spread category rows from Figure3_source.csv
import csv
fig3 = list(csv.DictReader(FIG3_P.open(encoding="utf-8-sig")))
by_cat = {}
for r in fig3:
    if r["panel"] == "a":
        by_cat.setdefault(r["category"], {})[r["group"]] = r
cat_labels = ["Confined to object of origin", "Confined to room of origin",
              "Confined to floor of origin", "Confined to building of origin",
              "Beyond building of origin"]
for i, cat in enumerate(cat_labels, 1):
    uc = by_cat[cat]["under_construction"]
    iu = by_cat[cat]["in_normal_use"]
    row = f"| {cat} | {float(uc['pct']):.1f} | {float(iu['pct']):.1f} | — |"
    rec(f"F02_{i}", F, f"Table 5 spread category {cat}", row in MD, row)
rec("F03", F, "Table 5 mean loss row 141,540 (bootstrap 106,772 to 187,400) | 65,691",
    "| Mean loss per fire, US$ | 141,540 (bootstrap 106,772 to 187,400) | 65,691 | — |" in MD
    and f"{UP['bootstrap']['uc_status1']['lo']:,.0f}" == "106,772"
    and f"{UP['bootstrap']['uc_status1']['hi']:,.0f}" == "187,400")
rec("F04", F, "Table 5 total loss rows 1.81 / 52.81 billion",
    "| Total loss, US$ billion | 1.81 | 52.81 | — |" in MD)
rec("F05", F, "Section 3.4: 54.7% (53.8-55.6) vs 46.3% (46.2-46.4), +8.40 (7.53-9.27)",
    has("54.7% of incidents (95% CI 53.8% to 55.6%) against 46.3% (95% CI 46.2% to 46.4%)")
    and has("+8.40 percentage points (Newcombe 95% CI 7.53 to 9.27)"))
rec("F06", F, "Section 3.4: beyond building 7.4% vs 6.7%, +0.63 (0.19 to 1.10)",
    has("7.4% against 6.7% (+0.63 points, 95% CI 0.19 to 1.10)"))
rec("F07", F, "Section 3.4: detector present 28.6% vs 46.8%, -18.11 (-18.90 to -17.31)",
    has("28.6% of construction-phase fires (95% CI 27.9% to 29.4%) against 46.8% "
        "(95% CI 46.6% to 46.9%)")
    and has("−18.11 percentage points (95% CI −18.90 to −17.31)"))
rec("F08", F, "Section 3.4: detector none 47.4% vs 27.2%, +20.13 (19.26 to 21.01); "
    "undetermined 24.0% vs 26.0%, -2.02 (-2.76 to -1.27)",
    has("47.4% against 27.2% (+20.13 points, 95% CI 19.26 to 21.01)")
    and has("24.0% against 26.0% (−2.02 points, 95% CI −2.76 to −1.27)"))
rec("F09", F, "Section 3.4: AES absent 81.0% vs 81.7% (-0.64, -1.34 to +0.04), present "
    "7.8% vs 8.9%, partial 1.1% vs 0.4%, undet 10.1% vs 9.1%",
    has("81.0% of construction-phase fires (95% CI 80.3% to 81.7%) and 81.7% of normal-use "
        "fires (95% CI 81.6% to 81.7%; difference −0.64 points, 95% CI −1.34 to +0.04)")
    and has("present in 7.8% and 8.9% (−1.09 points, 95% CI −1.55 to −0.61)")
    and has("partial in 1.1% and 0.4% (+0.71 points, 95% CI 0.55 to 0.91)")
    and has("undetermined in 10.1% and 9.1% (+1.02 points, 95% CI 0.51 to 1.56)"))

# ---------------------------------------------------------------- G Table 6 & external
G = "G_external"
sc = EXT["scaling_comparison_2024"]
nf = EXT["nfpa_fireloss_2024"]
us = EXT["usfa_2024"]
nt = EXT["nfpa_construction_tables"]
nc = EXT["our_nfirs_counts"]
ann = {a["year"]: a for a in EXT["our_nfirs_counts"]["annual"]}
rec("G01", G, "Table 6 all fires 2024: 1,388,000 / 950,352 / 1.461",
    f"{nf['total_fires_2024']:,}" == "1,388,000" and ann[2024]["fires_no_aid"] == 950352
    and f"{sc['scale_total_fires_2024']:.3f}" == "1.461"
    and "| All fires, 2024 | 1,388,000 (NFPA) | 950,352 | 1.461 |" in MD)
rec("G02", G, "Table 6 structure fires 2024: 470,500 / 304,919 / 1.543",
    f"{nf['structure_fires_2024']:,}" == "470,500" and ann[2024]["structure_no_aid"] == 304919
    and f"{sc['scale_structure_2024']:.3f}" == "1.543"
    and "| Structure fires (types 110–118), 2024 | 470,500 (NFPA) | 304,919 | 1.543 |" in MD)
rec("G03", G, "Table 6 building fires 2024: 454,900 / 304,791 / 1.492",
    us["residential_plus_nonresidential_fires"] == 454900
    and ann[2024]["building_incl_confined_no_aid"] == 304791
    and f"{sc['scale_usfa_building_2024']:.3f}" == "1.492"
    and "| Building fires (USFA residential plus non-residential), 2024 | 454,900 (USFA) | 304,791 | 1.492 |" in MD)
rec("G04", G, "Table 6 construction 2017-2021: 4,440; 3,070 (69%); 1,370 (31%)",
    nt["total_fires"] == 4440 and nt["non_confined"] == 3070 and nt["confined"] == 1370
    and nt["non_confined_pct"] == 69 and nt["confined_pct"] == 31
    and "| Construction-phase fires per year, 2017–2021, NFPA total | 4,440 | — | 2.50 times the 2019–2021 recorded average of 1,778 |" in MD
    and "| Construction-phase, non-confined component, 2017–2021 | 3,070 (69%) | — | 1.73 times the 2019–2021 recorded average of 1,778 |" in MD
    and "| Construction-phase, confined component, 2017–2021 | 1,370 (31%) | — | Excluded from the type 111 denominator |" in MD)
rec("G05", G, "ratios 2.50 and 1.73 of 1,778",
    f"{4440/1778:.2f}" == "2.50" and f"{3070/1778:.2f}" == "1.73"
    and nc["uc_per_year_2019_2021"] == 1778.0)
lo_s = 1778 * sc["scale_total_fires_2024"]
hi_s = 1778 * sc["scale_structure_2024"]
rec("G06", G, "scaled range 2,597 to 2,744",
    f"{lo_s:,.0f}" == "2,597" and f"{hi_s:,.0f}" == "2,744"
    and "| Scaled 2019–2021 recorded average (x 1.461 to 1.543) | — | 1,778 | 2,597 to 2,744 |" in MD,
    f"{lo_s:.1f}-{hi_s:.1f}")
rec("G07", G, "residual 326 to 473 per year (11% to 15%)",
    round(3070 - hi_s) == 326 and round(3070 - lo_s) == 473
    and f"{(3070-hi_s)/3070*100:.0f}" == "11" and f"{(3070-lo_s)/3070*100:.0f}" == "15"
    and "| Residual against the non-confined component | 3,070 | 2,597 to 2,744 | 326 to 473 per year (11% to 15%) |" in MD)
rec("G08", G, "NFPA annual values 4,000/4,300/4,600/4,800/4,500",
    nt["table2_years"] == {"2017": 4000, "2018": 4300, "2019": 4600, "2020": 4800, "2021": 4500}
    and has("4,000, 4,300, 4,600, 4,800 and 4,500 for 2017 to 2021"))
rec("G09", G, "Section 4.3: 1.73 times 1,778; 3,070 non-confined; 1,370 confined",
    has("1.73 times the 2019–2021 annual average of 1,778 recorded construction-phase building fires")
    and has("3,070 non-confined fires (69%) and 1,370 confined fires (31%)"))
rec("G10", G, "Section 4.3: response 8.7% (1,968 of 22,393), 88.5 million, 26%",
    EXT["nfpa_survey_methodology"]["responses"] == 1968
    and EXT["nfpa_survey_methodology"]["sample_size"] == 22393
    and EXT["nfpa_survey_methodology"]["response_rate_pct"] == 8.7
    and EXT["nfpa_survey_methodology"]["population_protected_million"] == 88.5
    and EXT["nfpa_survey_methodology"]["population_share_pct"] == 26
    and has("response rate of 8.7% (1,968 of 22,393 departments), covering 88.5 million people (26% of the US population)"))
rec("G11", G, "Section 4.3: 343,000 residential + 111,900 non-residential = 454,900; 470,500",
    us["residential_2024"]["fires"] == 343000 and us["nonresidential_2024"]["fires"] == 111900
    and 343000 + 111900 == 454900 and nf["structure_fires_2024"] == 470500
    and has("343,000 residential and 111,900 non-residential building fires (454,900 combined)"))
rec("G12", G, "Section 4.3: 331 confined status=1 fires and 956 code 981 confined",
    EXT["derived_for_text"]["all_struct_status1_confined"] == 331
    and cr["confined_pu981"] == 956
    and has("Only 331 confined structure fires with building status = 1 appear in the seven years of NFIRS data (all structure-fire records with building status = 1 numbered 13,877: 13,078 type 111, 468 type 112 and 331 confined fires), and 956 confined fires carry code 981."))
rec("G13", G, "Section 4.3: sampling error stated as too small; estimate range stays in source JSON",
    EXT["nfpa_survey_methodology"]["estimate_fires_range_2024"] == "1,357,000 to 1,419,000"
    and has("Sampling error of the 2024 estimate (about 2%, roughly 60 fires on a base near 3,000) is an order of magnitude too small to account for the residual"))
rec("G14", G, "Section 4.3: 2.50 times total 4,440 vs 1,778 (table row)",
    f"{4440/1778:.2f}" == "2.50")
rec("G15", G, "Section 4.3: NFIRS decommissioned Jan 2026 and 2019-2025 final window",
    "decommissioned in January 2026" in MD and "final window of the series" in MD)

# ---------------------------------------------------------------- H loss distribution
H = "H_loss_distribution"
uc_losses = sorted([loss_of(r) for r in UNI if str(r.get("STRUC_STAT")) == "1"], reverse=True)
n_uc = len(uc_losses)
s_uc = sum(uc_losses)


def percentile_sorted(sorted_vals, q):
    """Linear-interpolation percentile matching numpy default."""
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
rec("H01", H, "record-level union set: 12,758 status=1 records, loss sum 1,805,768,902",
    n_uc == 12758 and s_uc == 1805768902, f"n={n_uc} sum={s_uc}")
rec("H02", H, "median 2,000", f"{p50:,.0f}" == "2,000" and has("median construction-phase loss was US$2,000"),
    f"{p50}")
rec("H03", H, "p95 325,750", f"{p95:,.0f}" == "325,750", f"{p95}")
rec("H04", H, "p99 1,507,020", f"{p99:,.0f}" == "1,507,020", f"{p99}")
rec("H05", H, "max 200,000,000", f"{mx:,.0f}" == "200,000,000", f"{mx}")
rec("H06", H, "largest 1% (k=127) = 63.5% of loss",
    k1 == 127 and f"{top1:.1f}" == "63.5" and has("largest 1% of fires accounted for 63.5%"),
    f"k={k1} {top1:.2f}%")
rec("H07", H, "largest 0.1% (k=12) = 38.4% of loss",
    k01 == 12 and f"{top01:.1f}" == "38.4" and has("largest 0.1% for 38.4%"),
    f"k={k01} {top01:.2f}%")
rec("H08", H, "99% winsorized mean 66,688",
    f"{wins:,.0f}" == "66,688" and has("99% winsorized mean was US$66,688"), f"{wins:.1f}")
r23 = [r for r in UNI if str(r.get("STRUC_STAT")) == "1" and r.get("_year") == 2023]
l23 = [loss_of(r) for r in r23]
rec("H09", H, "2023 mean 236,912 and max 200,000,000",
    len(r23) == 2095 and f"{sum(l23)/len(l23):,.0f}" == "236,912" and max(l23) == 200000000
    and has("2023 mean of US$236,912") and has("single fire with a reported loss of US$200,000,000"),
    f"n={len(r23)} mean={sum(l23)/len(l23):.1f} max={max(l23)}")
excl23 = (sum(l23) - 200000000) / (len(l23) - 1)
rec("H10", H, "2023 mean without the 200M fire is ~141,514 (supports 'driven mainly by')",
    abs(excl23 - 141514) < 1, f"{excl23:.1f}")
rec("H11", H, "bootstrap mean CI 106,772-187,400 and n=12,758",
    UP["bootstrap"]["uc_status1"]["n"] == 12758
    and f"{UP['bootstrap']['uc_status1']['lo']:,.0f}" == "106,772"
    and f"{UP['bootstrap']['uc_status1']['hi']:,.0f}" == "187,400")

# ---------------------------------------------------------------- I risk conversions
I = "I_risk_conversions"
ri = UP["risk_implications"]
rec("I01", I, "mean loss difference 75,849 (141,540 - 65,691)",
    f"{ri['mean_loss_uc']-ri['mean_loss_iu']:,.0f}" == "75,849"
    and has("or US$75,849 per fire"))
rec("I02", I, "cumulative excess US$967.7 million",
    f"{ri['excess_total_vs_inuse_usd']/1e6:,.1f}" == "967.7"
    and has("US$967.7 million"), f"{ri['excess_total_vs_inuse_usd']}")
rec("I03", I, "annual excess US$138.2 million",
    f"{ri['excess_per_year_vs_inuse_usd']/1e6:,.1f}" == "138.2"
    and has("US$138.2 million per year"))
rec("I04", I, "detector absence excess 366.9 fires/year",
    f"{ri['detector_absent_excess_per_year']:.1f}" == "366.9"
    and has("366.9 fires per year"))
rec("I05", I, "spread excess 153.1 fires/year",
    f"{ri['spread_excess_per_year']:.1f}" == "153.1"
    and has("153.1 fires per year"))
rec("I06", I, "mean annual count 1,822.6 used in conversions",
    f"{ri['annual_uc_mean']:,.1f}" == "1,822.6" and has("mean annual count of 1,822.6"))

# ---------------------------------------------------------------- J sensitivities
J = "J_sensitivity"
rec("J01", J, "union adds 154 fires (+1.21%) and share 1.34%",
    has("union definition including code 981 added 154 fires (+1.21%)")
    and has("slightly changed the share to 1.34%"))
y24 = REV["2024"]


def spread_share(rows, codes=(3, 4, 5)):
    tot_ = sum(r["n"] for r in rows)
    k = sum(r["n"] for r in rows if r.get("FIRE_SPRD") in codes)
    return k / tot_ * 100


def det_present(rows):
    tot_ = sum(r["n"] for r in rows)
    k = sum(r["n"] for r in rows if r.get("DETECTOR") == "1")
    return k / tot_ * 100


def aes_none(rows):
    tot_ = sum(r["n"] for r in rows)
    k = sum(r["n"] for r in rows if r.get("AES_PRES") == "N")
    return k / tot_ * 100


s24_uc, s24_iu = spread_share(y24["uc_spread"]), spread_share(y24["inuse_spread"])
rec("J02", J, "2024 comparison spread 54.5% vs 45.7%",
    f"{s24_uc:.1f}" == "54.5" and f"{s24_iu:.1f}" == "45.7"
    and has("spread beyond the room of origin 54.5% against 45.7%"),
    f"{s24_uc:.2f}/{s24_iu:.2f}")
d24_uc, d24_iu = det_present(y24["uc_det"]), det_present(y24["inuse_det"])
rec("J03", J, "2024 comparison detector present 28.5% vs 46.8%",
    f"{d24_uc:.1f}" == "28.5" and f"{d24_iu:.1f}" == "46.8"
    and has("detector present 28.5% against 46.8%"),
    f"{d24_uc:.2f}/{d24_iu:.2f}")
a24_uc, a24_iu = aes_none(y24["uc_aes"]), aes_none(y24["inuse_aes"])
rec("J04", J, "2024 comparison AES none 79.1% vs 79.8%",
    f"{a24_uc:.1f}" == "79.1" and f"{a24_iu:.1f}" == "79.8"
    and has("no automatic extinguishing system 79.1% against 79.8%"),
    f"{a24_uc:.2f}/{a24_iu:.2f}")
rec("J05", J, "all-department type 111 status=1 total 13,078 (+320, +2.5%)",
    AUX["sum_type111_status1_any_aid"] == 13078
    and 13078 - 12758 == 320 and f"{320/12758*100:.1f}" == "2.5"
    and has("numbered 13,078 in 2019–2025, which is 320 more than the applicable denominator (+2.5%)"))
rec("J06", J, "all-department type 111 status=1 2024 = 1,941 vs 1,887 (+2.9%)",
    AUX["years"]["2024"]["type111_status1_any_aid"] == 1941
    and 1941 - 1887 == 54 and f"{54/1887*100:.1f}" == "2.9"
    and has("In 2024 the corresponding counts were 1,941 and 1,887 (+2.9%)"))

# ---------------------------------------------------------------- K abstract/highlights/consistency
K = "K_abstract_conclusions"
rec("K01", K, "abstract: 3,260,908 records; 963,329; 99.99%; 12,758 (1.32%, CI 1.30-1.35)",
    has("3,260,908 structure-fire records") and has("n = 963,329")
    and has("recorded for 99.99%") and has("12,758 construction-phase building fires (1.32%, 95% CI 1.30–1.35%)"))
rec("K02", K, "abstract: 482, 3.8%; 803,863; 54.7 vs 46.3 (+8.40, 7.53-9.27)",
    has("flagged 482 applicable fires, 3.8%") and has("n = 803,863")
    and has("54.7% versus 46.3%; difference 8.40 points, 95% CI 7.53 to 9.27"))
rec("K03", K, "abstract: detector 28.6 vs 46.8 (-18.11, -18.90 to -17.31); AES 81.0 vs 81.7",
    has("28.6% versus 46.8%; −18.11 points, 95% CI −18.90 to −17.31")
    and has("81.0% versus 81.7%"))
rec("K04", K, "abstract: mean loss 141,540 (106,772-187,400), median 2,000",
    has("US$141,540 (bootstrap 95% CI US$106,772–187,400)") and has("median US$2,000"))
rec("K05", K, "highlights: 99.99%, 12,758, 482, 3.8%",
    has("Applicable building fires show 99.99% building-status completeness")
    and has("12,758 US construction-phase building fires occurred in 2019–2025")
    and has("Code 981 flags 482 fires, 3.8% of the construction-phase count"))
rec("K06", K, "conclusions restate main counts and CIs",
    has("recorded for 99.99% of building fires filed by the reporting department")
    and has("12,758 construction-phase building fires were recorded")
    and has("would flag 482 applicable fires, 3.8% of the construction-phase count")
    and has("328 of the 12,758 status = 1 fires (2.6%) carried code 981"))
rec("K07", K, "conclusions: spread/detector/AES and loss restated",
    has("spread beyond the room of origin more often (54.7% versus 46.3%)")
    and has("less often had a detector present (28.6% versus 46.8%)")
    and has("81.0% versus 81.7%") and has("2.93% of applicable building-fire property loss")
    and has("mean loss per fire of US$141,540, 2.2 times the mean for all applicable building fires, a median of US$2,000 and a 99% winsorized mean of US$66,688"))

# ---------------------------------------------------------------- L v2 breakdown/sensitivity
L = "L_v2_breakdown_sensitivity"
ds = DEN["summary"]
rec("L01", L, "denominator breakdown totals recomputed from denominator_breakdown.json",
    ds["structure_total"] == 3260908 and ds["structure_coded"] == 1081478
    and ds["confined_113_118"] == 1222268 and ds["confined_113_118_coded"] == 55237
    and ds["type_110"] == 2002 and ds["type_110_coded"] == 187
    and ds["type_112"] == 104527 and ds["type_112_coded"] == 37399
    and ds["type_111_aid_given_3_4_5"] == 968782
    and ds["type_111_aid_given_3_4_5_coded"] == 25423
    and ds["type_111_reporting_dept"] == 963329 and ds["type_111_reporting_dept_coded"] == 963232
    and ds["remainder_total"] == 1075311 and ds["remainder_coded"] == 118246,
    json.dumps(ds, ensure_ascii=False)[:200])
rec("L02", L, "breakdown sums: parts 1,075,311 and coded 118,246 and total 1,081,478",
    ds["type_110"] + ds["type_112"] + ds["type_111_aid_given_3_4_5"] == 1075311
    and 55237 + 37399 + 25423 + 187 == 118246 and 963232 + 118246 == 1081478)
rec("L03", L, "breakdown percentages 2.6 / 35.8 / 9.3 / 4.5 printed",
    f"{25423/968782*100:.1f}" == "2.6" and f"{37399/104527*100:.1f}" == "35.8"
    and f"{187/2002*100:.1f}" == "9.3" and f"{55237/1222268*100:.1f}" == "4.5"
    and has("25,423 of the 968,782 aid-given type 111 records (2.6%)")
    and has("37,399 of the 104,527 type 112 records (35.8%)")
    and has("187 of the 2,002 type 110 records (9.3%)")
    and has("55,237 of the 1,222,268 confined fires (4.5%)"))
rec("L04", L, "breakdown sentence in 3.1 and Table 1 note",
    has("1,075,311 structure-fire records outside the applicable denominator consisted of 968,782 type 111 records filed by assisting departments (AID codes 3–5), 104,527 special structure fires (type 112) and 2,002 type 110 records")
    and has("comprise 968,782 type 111 records filed by assisting departments (AID 3–5), 104,527 type 112 and 2,002 type 110"))
rec("L05", L, "2025-excluded Poisson +1.07 (-0.03 to 2.17), p=0.056, dispersion 24.63",
    abs(SENS["drop2025"]["count_poisson"]["pct_per_year"] - 1.065) < 0.001
    and abs(SENS["drop2025"]["count_poisson"]["pct_lo"] + 0.025) < 0.001
    and abs(SENS["drop2025"]["count_poisson"]["pct_hi"] - 2.167) < 0.001
    and f"{SENS['drop2025']['count_poisson']['p']:.3f}" == "0.056"
    and f"{SENS['drop2025']['count_poisson']['dispersion']:.2f}" == "24.63"
    and has("Poisson +1.07% per year (95% CI −0.03% to 2.17%, p = 0.056, dispersion 24.63)")
    and has("| Poisson, 2025 excluded | Annual count | +1.07 (−0.03 to 2.17) | 0.056 | Pearson dispersion 24.63 |"))
rec("L06", L, "2025-excluded negative binomial +1.03 and OLS +1.14 printed",
    f"{SENS['drop2025']['count_negbin']['pct_per_year']:.2f}" == "1.03"
    and f"{SENS['drop2025']['count_ols_log']['pct_per_year']:.2f}" == "1.14"
    and has("negative binomial +1.03% (95% CI −3.27% to 5.52%, p = 0.646)")
    and has("log-linear OLS +1.14% (95% CI −6.38% to 9.26%, p = 0.705)")
    and has("| Negative binomial, 2025 excluded | Annual count | +1.03 (−3.27 to 5.52) | 0.646 | alpha 0.008 |")
    and has("| Log-linear OLS, 2025 excluded | Annual count | +1.14 (−6.38 to 9.26) | 0.705 | R² = 0.040 |"))
rec("L07", L, "2025-excluded share model +0.90 (-0.17 to 1.98), p=0.098, dispersion 2.09",
    f"{SENS['drop2025']['rate_poisson_offset']['pct_per_year']:.2f}" == "0.90"
    and f"{SENS['drop2025']['rate_poisson_offset']['p']:.3f}" == "0.098"
    and abs(SENS["drop2025"]["rate_poisson_offset"]["dispersion"] - 2.085) < 0.001
    and has("share model +0.90% (95% CI −0.17% to 1.98%, p = 0.098, dispersion 2.09)")
    and has("| Poisson with offset, 2025 excluded | Share of applicable building fires | +0.90 (−0.17 to 1.98) | 0.098 | Pearson dispersion 2.09 |"))
rec("L08", L, "2020+2025 excluded +0.16 (p=0.787) and share +1.14 (p=0.053)",
    f"{SENS['drop2020_2025']['count_poisson']['pct_per_year']:.2f}" == "0.16"
    and f"{SENS['drop2020_2025']['count_poisson']['p']:.3f}" == "0.787"
    and f"{SENS['drop2020_2025']['rate_poisson_offset']['pct_per_year']:.2f}" == "1.14"
    and f"{SENS['drop2020_2025']['rate_poisson_offset']['p']:.3f}" == "0.053"
    and has("| Poisson, 2020 and 2025 excluded | Annual count | +0.16 (−1.00 to 1.34) | 0.787 | Pearson dispersion 27.39 |")
    and has("| Poisson with offset, 2020 and 2025 excluded | Share of applicable building fires | +1.14 (−0.02 to 2.31) | 0.053 | Pearson dispersion 2.40 |"))
mean_19_24 = sum(y["uc"] for y in SENS["series"] if y["year"] <= 2024) / 6
rec("L09", L, "2019-2024 mean annual count 1,867.0 and share range 1.27-1.40",
    f"{mean_19_24:.1f}" == "1867.0"
    and has("excluding 2025 reduced the mean annual count to 1,867.0 over 2019–2024 while the annual share stayed between 1.27% and 1.40%"))
rec("L10", L, "P1-3 wording: no statistically significant monotone trend; old wording gone",
    has("no statistically significant monotone trend in the annual share was detected")
    and has("No significant monotone trend in the annual share was detected.")
    and "no consistent trend" not in MD)
rec("L11", L, "P1-4 illustrative arithmetic wording; old excess wording gone",
    has("As illustrative arithmetic, applying the difference in mean loss")
    and has("it is not an estimate of excess or avoidable loss")
    and "excess-loss total" not in MD and "upper-bound associational" not in MD)
rec("L12", L, "P1-2 residual wording: sampling error order of magnitude too small",
    has("an order of magnitude too small to account for the residual and is not offered as an explanation")
    and "plausibly explained" not in MD)
rec("L13", L, "P1-5 public repository URL in Data Availability; no upon acceptance",
    has("https://github.com/wangchengxuanjunhui/nfirs-construction-fires")
    and "upon acceptance" not in MD)
rec("L14", L, "P1-7 2.2 times clarified as mean for all applicable building fires; in-use mean 65,691",
    has("2.2 times the US$63,925 mean for all applicable building fires")
    and has("The main comparison group, buildings in normal use, accounted for US$52.81 billion")
    and "2.2 times the average" not in MD.split("## 5. Conclusions")[0])
rec("L15", L, "P2 notes: Table 5 unrounded differences, Table 3 equidispersion note",
    has("Differences are computed from unrounded counts and may differ by 0.1 percentage point")
    and has("Poisson standard errors assume equidispersion")
    and has("inference draws on the negative binomial and log-linear models"))
rec("L16", L, "2.2x / median / 99% winsorized mean also in abstract",
    "2.2 times the mean for all applicable " in abstract.replace("\n", " ")
    and "median US$2,000 and 99% winsorized mean US$66,688" in abstract)
rec("L17", L, "2025-excluded models described in 3.2 and 3.6",
    has("Excluding 2025, the final and smallest year (120,260 applicable building fires and 1,556 construction-phase fires), reversed the sign of the count estimate")
    and has("Fourth, the trend models excluding 2020 or excluding 2025 are reported in Section 3.2 and Table 3"))
rec("L18", L, "Table 3 has four 2025-excluded rows and two 2020+2025-excluded rows",
    MD.count("| Poisson, 2025 excluded |") == 1
    and MD.count("| Negative binomial, 2025 excluded |") == 1
    and MD.count("| Log-linear OLS, 2025 excluded |") == 1
    and MD.count("| Poisson with offset, 2025 excluded |") == 1
    and MD.count("2020 and 2025 excluded |") == 2)
rec("L19", L, "old absolute-wording artefacts absent: denominator artefact / excess of",
    "artefact" not in MD.lower() and "excess of US$967.7" not in MD
    and "would not be expected if" not in MD)

# ---------------------------------------------------------------- summary
groups = {}
for c in CHECKS:
    g = groups.setdefault(c["group"], {"n": 0, "fail": 0})
    g["n"] += 1
    if not c["pass"]:
        g["fail"] += 1
failed = [c for c in CHECKS if not c["pass"]]
result = {
    "file": str(ROOT / "Manuscript_fire_v2.md"),
    "sha256": sha,
    "checked": "2026-12-26",
    "n_checks": len(CHECKS),
    "n_failed": len(failed),
    "groups": groups,
    "failed": failed,
    "checks": CHECKS,
}
(SRC / "check_numbers_fire_v2.json").write_text(
    json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
lines = ["check_numbers_fire_v2: checks=%d failed=%d sha256=%s" % (len(CHECKS), len(failed), sha),
         "groups: " + ", ".join(f"{k}={v['n']}" for k, v in groups.items())]
for c in CHECKS:
    lines.append(f"[{'PASS' if c['pass'] else 'FAIL'}] {c['id']} {c['desc']}"
                 + ("" if c["pass"] else f" :: {c['detail']}"))
(SRC / "check_numbers_fire_v2_out.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(lines[0])
print(lines[1])
for c in failed:
    print("FAIL", c["id"], c["desc"], "::", c["detail"])
raise SystemExit(1 if failed else 0)
