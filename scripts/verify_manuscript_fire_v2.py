# -*- coding: utf-8 -*-
"""Deterministic verification for Manuscript_fire_v2.md against the source JSONs.

Checks: abstract word count, highlight length, keyword count, reference list
symmetry, in-text citation order, abstract numbers present in body, selected
statistics match upgrade_stats.json / external_reconciliation.json, and no
stale numbers from the rejected FSJ phrasing.
"""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\Fire Safety Journal-施工期火灾大修")
SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\nfirs_rev\fire_v2")
UP = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\nfirs_rev\fire_upgrade\upgrade_stats.json")
EXT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\nfirs_rev\fire_upgrade\external_reconciliation.json")

md = (ROOT / "Manuscript_fire_v2.md").read_text(encoding="utf-8")
up = json.loads(UP.read_text(encoding="utf-8"))
ext = json.loads(EXT.read_text(encoding="utf-8"))

checks = []


def ok(name, cond, detail=""):
    checks.append({"check": name, "pass": bool(cond), "detail": detail})


# --- front matter -----------------------------------------------------------
m_abs = re.search(r"## Abstract\n\n(.+?)\n\n\*\*Keywords", md, re.S)
abstract = m_abs.group(1).strip()
aw = len(abstract.split())
ok("abstract_words<=200", aw <= 200, f"words={aw}")
hl_block = re.search(r"## Highlights\n\n(.+?)\n\n## Abstract", md, re.S).group(1)
hl = [ln[2:].strip() for ln in hl_block.splitlines() if ln.startswith("- ")]
ok("highlights_3_to_5", 3 <= len(hl) <= 5, f"n={len(hl)}")
ok("highlights<=85_chars", all(len(h) <= 85 for h in hl), f"lens={[len(h) for h in hl]}")
kw = re.search(r"\*\*Keywords:\*\* (.+)", md).group(1)
kw_list = [k.strip() for k in kw.split(";") if k.strip()]
ok("keywords_3_to_10", 3 <= len(kw_list) <= 10, f"n={len(kw_list)}")

# --- references --------------------------------------------------------------
refs_part = md.split("## References\n\n", 1)[1]
ref_nums = [int(m.group(1)) for m in re.finditer(r"^(\d+)\. ", refs_part, re.M)]
ok("references_sequential", ref_nums == list(range(1, len(ref_nums) + 1)), f"n={len(ref_nums)}")
body_part = md.split("## References\n\n", 1)[0]
cited = []
for m in re.finditer(r"\[(\d+(?:,\s*\d+)*)\]", body_part):
    cited.extend(int(x) for x in m.group(1).split(","))
# first appearance order
first_order = []
for n in cited:
    if n not in first_order:
        first_order.append(n)
ok("citation_first_appearance_sorted", first_order == sorted(first_order),
   f"first_order_ok={first_order == sorted(first_order)} n={len(first_order)}")
ok("all_refs_cited", set(first_order) == set(ref_nums),
   f"uncited={sorted(set(ref_nums) - set(first_order))}")
fire_refs = [ln for ln in refs_part.splitlines() if re.match(r"^\d+\. ", ln) and re.search(r"\. Fire \d{4},", ln)]
ok("journal_self_citations_2_to_3", 2 <= len(fire_refs) <= 3, f"n={len(fire_refs)}")

# --- abstract numbers present in body ---------------------------------------
NUM = re.compile(r"(?<![\w.])-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?%?")
body_wo_abs = md.replace(abstract, "", 1)
nums = [x for x in NUM.findall(abstract) if len(x.replace("-", "").replace(".", "").replace("%", "")) >= 3]
absent = [x for x in dict.fromkeys(nums) if x not in body_wo_abs]
ok("abstract_numbers_in_body", not absent, f"absent={absent}")

# --- key statistics present --------------------------------------------------
def present(token):
    return token in md

must = {
    "total_applicable_963329": "963,329",
    "total_uc_12758": "12,758",
    "in_use_803863": "803,863",
    "uc_share_1.32": "1.32%",
    "spread_uc_54.7": "54.7%",
    "spread_iu_46.3": "46.3%",
    "diff_8.40": "8.40",
    "ci_7.53_9.27": "7.53 to 9.27",
    "det_uc_28.6": "28.6%",
    "det_iu_46.8": "46.8%",
    "diff_-18.11": "−18.11",
    "ci_-18.90_-17.31": "−18.90 to −17.31",
    "aes_uc_81.0": "81.0%",
    "aes_iu_81.7": "81.7%",
    "mean_loss_141540": "141,540",
    "bootstrap_ci": "106,772–187,400",
    "median_2000": "2,000",
    "loss_share_2.93": "2.93%",
    "total_loss_61.57": "61.57",
    "uc_loss_1.81": "1.81",
    "inuse_loss_52.81": "52.81",
    "code981_482": "482",
    "code981_328": "328",
    "code981_154": "154",
    "union_12912": "12,912",
    "status_only_12430": "12,430",
    "code981_1740": "1,740",
    "confined_981_956": "956",
    "pct_97.4": "97.4%",
    "pct_3.8": "3.8%",
    "pct_1.21": "1.21%",
    "trend_count_-1.14": "1.14% per year",
    "dispersion_28.63": "28.63",
    "trend_rate_+0.35": "+0.35%",
    "trend_negbin_p_0.565": "0.565",
    "nfpa_4440": "4,440",
    "nfpa_nonconfined_3070": "3,070",
    "nfpa_confined_1370": "1,370",
    "our_2019_2021_1778": "1,778",
    "scaled_2597_2744": "2,597 to 2,744",
    "residual_326_473": "326 to 473",
    "scale_1.461": "1.461",
    "scale_1.543": "1.543",
    "scale_1.492": "1.492",
    "usfa_454900": "454,900",
    "nfpa_470500": "470,500",
    "response_8.7": "8.7%",
    "all_aid_type111_13078": "13,078",
    "year2024_1941": "1,941",
    "winsorized_66688": "66,688",
    "excess_967.7": "967.7",
    "excess_year_138.2": "138.2",
    "det_absent_year_366.9": "366.9",
    "spread_year_153.1": "153.1",
    "fire_selfcite_mcnamara": "10.3390/fire7030074",
    "fire_selfcite_tan": "10.3390/fire6010035",
    "fire_selfcite_rahman": "10.3390/fire6100399",
}
for k, v in must.items():
    ok("present_" + k, present(v), v)

# --- stale/wrong claims must be absent --------------------------------------
for bad in ["2,040", "96.2%", "missed 96", "1,119"]:
    ok("absent_stale_" + bad.replace(" ", "_"), bad not in md, bad)
ok("13,877_only_in_331_breakdown", md.count("13,877") == 1
   and "13,877: 13,078 type 111, 468 type 112 and 331 confined fires" in md)

# --- table cell checks (selected) -------------------------------------------
ok("table1_2019_structure", "| 2019 | 489,562 | 185,756 | 156,984 | 156,984 | 0 | 2,045 | 1.30 | 130,330 | 36.1 |" in md)
ok("table1_total_structure", "| Total | 3,260,908 | 1,222,268 | 963,329 | 963,232 | 97 | 12,758 | 1.32 | 803,863 | 33.2 |" in md)
ok("table2_2023_mean", "| 2023 | 2,095 | 1.40 | 496.3 | 9,332.0 | 5.32 | 236,912 |" in md)
ok("table2_total_mean", "| Total | 12,758 | 1.32 | 1,805.8 | 61,574.9 | 2.93 | 141,540 |" in md)
ok("table3_rate_2020_drop", "| Poisson with offset, 2020 excluded | Share of applicable building fires | +0.51 (−0.43 to 1.47) | 0.286 | Pearson dispersion 2.67 |" in md)
ok("table4_union", "| Union of the two definitions | 12,912 | 1.34 | Sensitivity set, +1.21% over main |" in md)
ok("table5_diff_spread", "| Spread beyond room of origin (codes 3–5) | 54.7 (53.8 to 55.6) | 46.3 (46.2 to 46.4) | +8.40 (7.53 to 9.27) |" in md)
ok("table6_scaled", "| Scaled 2019–2021 recorded average (x 1.461 to 1.543) | — | 1,778 | 2,597 to 2,744 |" in md)

# --- arithmetic re-checks from the source JSONs -----------------------------
from decimal import Decimal
tot = up["totals"]
ok("json_totals_match", tot["applicable"] == 963329 and tot["uc"] == 12758 and tot["inuse"] == 803863)
ok("json_loss_match", abs(tot["mean_loss_uc"] - 141540.12) < 0.01 and abs(tot["mean_loss_all"] - 63925.3) < 0.01)
sh = up["shares"]
ok("json_spread", abs(sh["spread_beyond_room"]["uc"]["p"] - 0.547029) < 1e-5
   and abs(sh["spread_beyond_room"]["inuse"]["p"] - 0.46303) < 1e-5)
ok("json_detector", abs(sh["detector_present"]["uc"]["p"] - 0.286409) < 1e-5
   and abs(sh["detector_present"]["inuse"]["p"] - 0.467516) < 1e-5)
ok("json_aes_none", abs(sh["aes_none"]["uc"]["p"] - 0.810237) < 1e-5
   and abs(sh["aes_none"]["inuse"]["p"] - 0.816639) < 1e-5)
cr = up["cross_981"]["total"]
ok("json_981_sets", cr["status1"] == 12758 and cr["pu981"] == 482 and cr["both"] == 328
   and cr["only_status1"] == 12430 and cr["only_pu981"] == 154 and cr["union"] == 12912)
ok("json_981_struct", cr["struct_pu981"] == 1740 and cr["confined_pu981"] == 956
   and cr["struct_status1"] == 13877)
ok("ratio_482_over_12758", abs(cr["pu981"] / cr["status1"] * 100 - 3.778) < 0.01)
ok("ratio_not_flagged", abs(cr["only_status1"] / cr["status1"] * 100 - 97.43) < 0.05)
ok("ratio_union_added", abs((cr["union"] - cr["status1"]) / cr["status1"] * 100 - 1.21) < 0.01)
ok("ext_scale", abs(ext["scaling_comparison_2024"]["scale_total_fires_2024"] - 1.461) < 0.001
   and abs(ext["scaling_comparison_2024"]["scale_structure_2024"] - 1.543) < 0.001
   and abs(ext["scaling_comparison_2024"]["scale_usfa_building_2024"] - 1.492) < 0.001)
ok("ext_4440_split", ext["nfpa_construction_tables"]["total_fires"] == 4440
   and ext["nfpa_construction_tables"]["non_confined"] == 3070
   and ext["nfpa_construction_tables"]["confined"] == 1370)
ok("ext_scaled_range", abs(1778 * 1.461 - 2597.7) < 1 and abs(1778 * 1.543 - 2743.5) < 1)
ok("ext_residual_range", (3070 - 2744, 3070 - 2597) == (326, 473))
ok("ext_status1_111", ext["our_nfirs_counts"]["struct_status1_by_inctype_2019_2025"]["111"] == 13078)

meta = json.loads((SRC / "manuscript_fire_v2_meta.json").read_text(encoding="utf-8"))
sha_now = hashlib.sha256((ROOT / "Manuscript_fire_v2.md").read_bytes()).hexdigest()
ok("sha_matches_meta", sha_now == meta["sha256"], sha_now)

# --- figures and tables referenced -------------------------------------------------
main_text = md.split("## Tables", 1)[0]
for i in (1, 2, 3):
    ok(f"figure_{i}_referenced", re.search(rf"Figure {i}\b", main_text) is not None)
    ok(f"figure_{i}_legend", (f"**Figure {i}.**" in md))
for i in (1, 2, 3, 4, 5, 6):
    ok(f"table_{i}_referenced", re.search(rf"Table {i}\b", main_text) is not None)
    ok(f"table_{i}_caption", (f"**Table {i}.**" in md))

# --- v2 additions: denominator breakdown and 2025-exclusion sensitivity ------
den = json.loads((SRC / "denominator_breakdown.json").read_text(encoding="utf-8"))
ds = den["summary"]
ok("den_structure_total", ds["structure_total"] == 3260908, ds["structure_total"])
ok("den_structure_coded", ds["structure_coded"] == 1081478, ds["structure_coded"])
ok("den_confined", ds["confined_113_118"] == 1222268, ds["confined_113_118"])
ok("den_confined_coded", ds["confined_113_118_coded"] == 55237, ds["confined_113_118_coded"])
ok("den_type110", ds["type_110"] == 2002 and ds["type_110_coded"] == 187)
ok("den_type112", ds["type_112"] == 104527 and ds["type_112_coded"] == 37399)
ok("den_aid_given", ds["type_111_aid_given_3_4_5"] == 968782
   and ds["type_111_aid_given_3_4_5_coded"] == 25423)
ok("den_applicable", ds["type_111_reporting_dept"] == 963329
   and ds["type_111_reporting_dept_coded"] == 963232)
ok("den_remainder", ds["remainder_total"] == 1075311 and ds["remainder_coded"] == 118246)
ok("den_parts_sum", ds["type_110"] + ds["type_112"] + ds["type_111_aid_given_3_4_5"] == 1075311)
ok("den_coded_sum", 55237 + 37399 + 25423 + 187 == 118246
   and 963232 + 118246 == 1081478)
ok("den_pct_2.6", abs(25423 / 968782 * 100 - 2.62) < 0.01)
ok("den_pct_35.8", abs(37399 / 104527 * 100 - 35.78) < 0.01)
ok("den_pct_9.3", abs(187 / 2002 * 100 - 9.34) < 0.01)
ok("den_pct_4.5", abs(55237 / 1222268 * 100 - 4.52) < 0.01)
for tok in ["1,075,311", "968,782", "104,527", "2,002", "25,423", "37,399", "187",
            "55,237", "118,246", "2.6%", "35.8%", "9.3%", "4.5%"]:
    ok("v2_breakdown_present_" + tok, tok in md, tok)

sens = json.loads((SRC / "v2_sensitivity.json").read_text(encoding="utf-8"))
d25 = sens["drop2025"]
d205 = sens["drop2020_2025"]
ok("sens_drop2025_poisson", abs(d25["count_poisson"]["pct_per_year"] - 1.065) < 0.001
   and abs(d25["count_poisson"]["dispersion"] - 24.6306) < 0.001)
ok("sens_drop2025_rate", abs(d25["rate_poisson_offset"]["pct_per_year"] - 0.904) < 0.001
   and abs(d25["rate_poisson_offset"]["dispersion"] - 2.085) < 0.001)
ok("sens_drop2025_nb_ols", abs(d25["count_negbin"]["pct_per_year"] - 1.026) < 0.001
   and abs(d25["count_ols_log"]["pct_per_year"] - 1.138) < 0.001)
ok("sens_drop2020_2025", abs(d205["count_poisson"]["pct_per_year"] - 0.162) < 0.001
   and abs(d205["rate_poisson_offset"]["pct_per_year"] - 1.139) < 0.001)
mean_2019_2024 = sum(y["uc"] for y in sens["series"] if y["year"] <= 2024) / 6
ok("sens_mean_2019_2024", abs(mean_2019_2024 - 1867.0) < 0.001, mean_2019_2024)
for tok in ["+1.07%", "−0.03% to 2.17%", "0.056", "24.63", "+1.03%", "0.646",
            "+1.14%", "0.705", "+0.90%", "0.098", "2.09", "+0.16%", "0.787", "1,867.0",
            "27.39", "2.40"]:
    ok("v2_sens_present_" + tok, tok in md, tok)
ok("v2_repo_url", "https://github.com/wangchengxuanjunhui/nfirs-construction-fires" in md)
ok("v2_no_upon_acceptance", "upon acceptance" not in md)
ok("v2_no_artefact", "artefact" not in md.lower())
for bad in ["no consistent trend", "would not be expected if", "plausibly explained",
            "upper-bound associational", "excess of US$967.7"]:
    ok("v2_absent_old_" + bad.replace(" ", "_"), bad not in md, bad)
ok("v2_illustrative_arithmetic", "illustrative arithmetic" in md)
ok("v2_no_significant_trend_wording",
   "no statistically significant monotone trend" in md or "No significant monotone trend" in md)
ok("v2_331_breakdown",
   "13,877: 13,078 type 111, 468 type 112 and 331 confined fires" in md)

failed = [c for c in checks if not c["pass"]]
result = {
    "file": str(ROOT / "Manuscript_fire_v2.md"),
    "sha256": sha_now,
    "n_checks": len(checks),
    "n_failed": len(failed),
    "failed": failed,
    "checks": checks,
}
out = SRC / "verify_manuscript_fire_v2.json"
out.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
print("checks:", len(checks), "failed:", len(failed))
for c in failed:
    print("FAIL", c["check"], ascii(c["detail"]))
print("sha256:", sha_now)
raise SystemExit(1 if failed else 0)
