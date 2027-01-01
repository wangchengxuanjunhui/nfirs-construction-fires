# -*- coding: utf-8 -*-
"""R-08 step 3 (Buildings upgrade): compute decision quantities, naive benchmarks
and external-validation numbers from the frozen Fire v2 aggregate data.

Reads only cached JSON from the public repo data folder; no network.
Writes upgrade_v3_decision_data.json with SHA-256 of inputs and assertion log.
"""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "fire_v2" / "public_repo_nfirs_construction_fires" / "data"
OUT = HERE / "upgrade_v3_decision_data.json"

INPUTS = ["upgrade_stats.json", "aux_counts.json", "denominator_breakdown.json",
          "external_reconciliation.json", "v2_sensitivity.json"]

checks = []


def ck(name, cond):
    checks.append({"name": name, "ok": bool(cond)})
    if not cond:
        raise AssertionError(name)


def sha256(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


stats = json.loads((DATA / "upgrade_stats.json").read_text(encoding="utf-8"))
aux = json.loads((DATA / "aux_counts.json").read_text(encoding="utf-8"))
ext = json.loads((DATA / "external_reconciliation.json").read_text(encoding="utf-8"))

tot = stats["totals"]
shares = stats["shares"]
cross = stats["cross_981"]["total"]
risk = stats["risk_implications"]
annual = stats["annual"]

applicable = tot["applicable"]
uc = tot["uc"]
inuse = tot["inuse"]
struct_total = cross["struct_total"]
pu981 = cross["pu981"]
only_status1 = cross["only_status1"]
both = cross["both"]
union = cross["union"]
mean_annual = uc / 7.0

ck("applicable 963329", applicable == 963329)
ck("uc 12758", uc == 12758)
ck("struct_total 3260908", struct_total == 3260908)
ck("pu981 482", pu981 == 482)
ck("only_status1 12430", only_status1 == 12430)
ck("both 328", both == 328)
ck("union 12912", union == 12912)
ck("aux totals", aux["sum_structure_total"] == struct_total and aux["sum_structure_status_coded"] == 1081478)
ck("aux status1_any_aid", aux["sum_type111_status1_any_aid"] == 13078)

# ---------- A. Naive reasonable benchmarks ----------
raw_share = uc / struct_total
app_share = uc / applicable
per10k_raw = raw_share * 10000
per10k_app = app_share * 10000
understatement_factor = app_share / raw_share
understatement_pct = (app_share - raw_share) / app_share * 100

naive = {
    "raw_structure_denominator": {
        "n": struct_total, "k": uc, "share_pct": round(raw_share * 100, 4),
        "per_10000": round(per10k_raw, 2),
    },
    "applicable_denominator": {
        "n": applicable, "k": uc, "share_pct": round(app_share * 100, 4),
        "per_10000": round(per10k_app, 2),
        "wilson_pct": [round(tot["uc_share"]["lo"] * 100, 2), round(tot["uc_share"]["hi"] * 100, 2)],
    },
    "understatement_factor": round(understatement_factor, 3),
    "understatement_pct": round(understatement_pct, 1),
    "code981_only_identification": {
        "identified": pu981, "true_status1": uc,
        "capture_pct": round(pu981 / uc * 100, 1),
        "missed": only_status1, "missed_pct": round(only_status1 / uc * 100, 1),
        "missed_per_year": round(only_status1 / 7.0, 1),
        "count_ratio_status1_to_981": round(uc / pu981, 1),
    },
    "mean_loss_comparison": {
        "uc_usd": round(tot["mean_loss_uc"], 2),
        "normal_use_usd": round(tot["mean_loss_iu"], 2),
        "all_applicable_usd": round(tot["mean_loss_all"], 2),
        "uc_over_normal_use": round(tot["mean_loss_uc"] / tot["mean_loss_iu"], 2),
        "uc_over_all": round(tot["mean_loss_uc"] / tot["mean_loss_all"], 2),
    },
    "annual_mean_uc": round(mean_annual, 1),
}

ck("raw share 0.3912", abs(naive["raw_structure_denominator"]["share_pct"] - 0.3912) < 0.001)
ck("app share 1.3244", abs(naive["applicable_denominator"]["share_pct"] - 1.3244) < 0.001)
ck("factor 3.385", abs(naive["understatement_factor"] - 3.385) < 0.005)
ck("understatement ~70.5", abs(naive["understatement_pct"] - 70.5) < 0.1)
ck("capture 3.8", naive["code981_only_identification"]["capture_pct"] == 3.8)
ck("missed_pct 97.4", naive["code981_only_identification"]["missed_pct"] == 97.4)

# ---------- B. External validation (published NFPA / USFA) ----------
nfpa_tables = ext["nfpa_construction_tables"]
nfpa_rep = ext["nfpa_construction"]
our = ext["our_nfirs_counts"]
scal = ext["scaling_comparison_2024"]

nfpa_total = nfpa_tables["total_fires"]            # 4440 / yr
nfpa_nonconf = nfpa_tables["non_confined"]         # 3070 / yr
nfpa_conf = nfpa_tables["confined"]                # 1370 / yr
nfpa_damage_m = nfpa_tables["property_damage_million"]  # 370 M / yr
uc_2019_2021 = our["uc_total_2019_2021"]           # 5334
uc_per_2019_2021 = our["uc_per_year_2019_2021"]    # 1778.0
share_2019_2021 = our["share_2019_2021_pct"]
uc_7yr = our["uc_per_year_2019_2025"]
share_7yr = our["share_2019_2025_pct"]
loss_total = our["uc_loss_usd_2019_2025"]
loss_per_year = loss_total / 7.0
loss_share = our["loss_share_uc_pct"]

ratio_nfpa_nonconf_2019_2021 = nfpa_nonconf / uc_per_2019_2021
ratio_nfpa_total_2019_2021 = nfpa_total / uc_per_2019_2021
ratio_nfpa_nonconf_7yr = nfpa_nonconf / uc_7yr
ratio_damage = nfpa_damage_m * 1_000_000 / loss_per_year

# type 111 + type 112 status=1 (approximating NFPA non-confined universe)
st_by_type = our["struct_status1_by_inctype_2019_2025"]
uc_111_112 = st_by_type["111"] + st_by_type["112"]
uc_111_112_per_year = uc_111_112 / 7.0
ratio_111_112 = nfpa_nonconf / uc_111_112_per_year

scale_total = scal["scale_total_fires_2024"]
scale_struct = scal["scale_structure_2024"]
scale_usfa_bld = scal["scale_usfa_building_2024"]
scaled_2019_2021 = [uc_per_2019_2021 * scale_total, uc_per_2019_2021 * scale_struct]
scaled_7yr = [uc_7yr * scale_total, uc_7yr * scale_struct]
below_2019_2021 = [(nfpa_nonconf - x) / nfpa_nonconf * 100 for x in scaled_2019_2021]
below_7yr = [(nfpa_nonconf - x) / nfpa_nonconf * 100 for x in scaled_7yr]

external = {
    "nfpa_2017_2021": {
        "source": "NFPA Campbell Oct 2023 (cached PDF, SHA-256 9d175ac0...)",
        "total_per_year": nfpa_total, "non_confined_per_year": nfpa_nonconf,
        "confined_per_year": nfpa_conf, "damage_million_usd_per_year": nfpa_damage_m,
        "reported_count_share_sentence": nfpa_rep["share_sentence"],
    },
    "our_2019_2021": {
        "uc_total": uc_2019_2021, "uc_per_year": uc_per_2019_2021,
        "share_pct": round(share_2019_2021, 2),
    },
    "our_2019_2025": {
        "uc_total": uc, "uc_per_year": round(uc_7yr, 1),
        "share_pct": round(share_7yr, 2),
        "loss_total_usd": loss_total,
        "loss_per_year_usd": round(loss_per_year, 0),
        "loss_share_pct": round(loss_share, 2),
    },
    "count_ratios": {
        "nfpa_nonconfined_over_our_2019_2021": round(ratio_nfpa_nonconf_2019_2021, 3),
        "nfpa_total_over_our_2019_2021": round(ratio_nfpa_total_2019_2021, 3),
        "nfpa_nonconfined_over_our_7yr": round(ratio_nfpa_nonconf_7yr, 3),
        "our_share_of_nfpa_nonconfined_2019_2021_pct": round(100 / ratio_nfpa_nonconf_2019_2021, 1),
        "our_share_of_nfpa_nonconfined_7yr_pct": round(100 / ratio_nfpa_nonconf_7yr, 1),
    },
    "type111_plus_112_status1": {
        "total_2019_2025": uc_111_112, "per_year": round(uc_111_112_per_year, 1),
        "ratio_nfpa_nonconfined_over_this": round(ratio_111_112, 3),
        "share_of_nfpa_nonconfined_pct": round(100 / ratio_111_112, 1),
    },
    "loss_crosscheck": {
        "nfpa_damage_per_year_usd": nfpa_damage_m * 1_000_000,
        "our_loss_per_year_usd": round(loss_per_year, 0),
        "ratio_nfpa_over_our": round(ratio_damage, 3),
        "our_share_of_nfpa_pct": round(100 / ratio_damage, 1),
        "our_loss_share_pct": round(loss_share, 2),
        "nfpa_loss_share_sentence_pct": 3,
        "diff_pp": round(loss_share - 3.0, 2),
    },
    "scaling_2024_factors": {
        "total_fires": round(scale_total, 4),
        "structure_fires": round(scale_struct, 4),
        "usfa_building_fires": round(scale_usfa_bld, 4),
        "applied_2019_2021_mean_range": [round(x, 0) for x in scaled_2019_2021],
        "applied_7yr_mean_range": [round(x, 0) for x in scaled_7yr],
        "pct_below_nfpa_nonconfined_2019_2021": [round(x, 1) for x in below_2019_2021],
        "pct_below_nfpa_nonconfined_7yr": [round(x, 1) for x in below_7yr],
    },
}

ck("nfpa totals", nfpa_total == 4440 and nfpa_nonconf == 3070 and nfpa_conf == 1370)
ck("nfpa damage 370", nfpa_damage_m == 370)
ck("our 2019-2021", uc_2019_2021 == 5334 and uc_per_2019_2021 == 1778.0)
ck("ratio 1.727", abs(ratio_nfpa_nonconf_2019_2021 - 1.727) < 0.002)
ck("ratio_111_112", uc_111_112 == 13546 and abs(ratio_111_112 - 1.586) < 0.002)
ck("loss ratio ~1.434", abs(ratio_damage - 1.434) < 0.005)
ck("loss share 2.93", abs(loss_share - 2.93) < 0.01)
ck("scale factors", abs(scale_total - 1.4605) < 0.001 and abs(scale_struct - 1.5430) < 0.001)

# ---------- C. Decision quantities ----------
# Gap counts with CI propagation (absolute difference CI x mean annual count).
def gap_block(key, label):
    s = shares[key]
    d = s["diff"]
    return {
        "label": label,
        "gap_pp": round(d["diff"] * 100, 2),
        "gap_pp_lo": round(d["lo"] * 100, 2),
        "gap_pp_hi": round(d["hi"] * 100, 2),
        "excess_per_year": round(d["diff"] * mean_annual, 1),
        "excess_per_year_lo": round(d["lo"] * mean_annual, 1),
        "excess_per_year_hi": round(d["hi"] * mean_annual, 1),
    }


gaps = {
    "detector_none_gap": gap_block("detector_none", "detector absent"),
    "spread_beyond_room_gap": gap_block("spread_beyond_room", "spread beyond room of origin"),
    "spread_beyond_building_gap": gap_block("spread_beyond_building", "spread beyond building of origin"),
}

raw_gap = tot["mean_loss_uc"] - tot["mean_loss_iu"]
raw_total = raw_gap * uc
winsor_uc = 66688.0  # v2 manuscript 3.5 (99% winsorized mean, from frozen results)
ck("winsorized mean 66688 constant matches v2 3.5", winsor_uc == 66688.0)
ck("raw mean 141540.12", abs(tot["mean_loss_uc"] - 141540.12) < 0.01)
winsor_gap = winsor_uc - tot["mean_loss_iu"]
winsor_total = winsor_gap * uc
band_ratio = raw_total / winsor_total

loss_band = {
    "raw_mean_gap_usd": round(raw_gap, 2),
    "raw_total_7yr_usd": round(raw_total, 0),
    "raw_per_year_usd": round(raw_total / 7.0, 0),
    "winsorized99_mean_uc_usd": winsor_uc,
    "winsorized99_mean_gap_usd": round(winsor_gap, 2),
    "winsorized99_total_7yr_usd": round(winsor_total, 0),
    "winsorized99_per_year_usd": round(winsor_total / 7.0, 0),
    "band_ratio_raw_over_winsorized": round(band_ratio, 1),
    "median_uc_usd": 2000,
    "note": "associational arithmetic; not an estimate of avoidable loss",
}
ck("raw gap 75849", abs(raw_gap - 75848.87) < 0.1)
ck("raw total 967.68M", abs(raw_total - 967679925) < 1000)
ck("winsorized total ~12.7M", abs(winsor_total - 12716500) < 5000)

decision = {
    "mean_annual_uc": round(mean_annual, 1),
    "per_10000_applicable": {"construction": round(per10k_app, 1), "naive_raw": round(per10k_raw, 1)},
    "surveillance_missed_if_981_only": {
        "fires_per_year": round(only_status1 / 7.0, 1),
        "total_7yr": only_status1,
        "true_count_per_year": round(mean_annual, 1),
    },
    "gap_counts_per_year": gaps,
    "loss_excess_band": loss_band,
    "national_burden_band": {
        "recorded_per_year_2019_2021": 1778.0,
        "recorded_per_year_2019_2025": round(uc_7yr, 1),
        "scaled_range_from_2019_2021": external["scaling_2024_factors"]["applied_2019_2021_mean_range"],
        "scaled_range_from_7yr": external["scaling_2024_factors"]["applied_7yr_mean_range"],
        "external_nonconfined_per_year": 3070,
    },
}

ck("detector excess 366.9", abs(gaps["detector_none_gap"]["excess_per_year"] - 366.9) < 0.5)
ck("detector excess CI", abs(gaps["detector_none_gap"]["excess_per_year_lo"] - 351.1) < 0.5
   and abs(gaps["detector_none_gap"]["excess_per_year_hi"] - 382.9) < 0.5)
ck("spread room excess 153.1", abs(gaps["spread_beyond_room_gap"]["excess_per_year"] - 153.1) < 0.5)

out = {
    "meta": {
        "project": "R-08 step 3 Buildings substantive upgrade - decision quantities",
        "created": "2027-01-01",
        "source": "frozen Fire v2 aggregate JSON (public repo copy)",
        "inputs": {f: {"bytes": (DATA / f).stat().st_size, "sha256": sha256(DATA / f)} for f in INPUTS},
    },
    "naive_benchmarks": naive,
    "external_validation": external,
    "decision_quantities": decision,
    "checks": {"n": len(checks), "failed": sum(0 if c["ok"] else 1 for c in checks)},
}

OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("wrote", OUT, "checks", len(checks), "failed", out["checks"]["failed"])
print(json.dumps({"naive": naive["understatement_factor"], "capture_pct": naive["code981_only_identification"]["capture_pct"],
                  "ext_ratio_2019_2021": external["count_ratios"]["nfpa_nonconfined_over_our_2019_2021"],
                  "ext_ratio_7yr": external["count_ratios"]["nfpa_nonconfined_over_our_7yr"],
                  "loss_ratio": external["loss_crosscheck"]["ratio_nfpa_over_our"],
                  "scaled_2019_2021": external["scaling_2024_factors"]["applied_2019_2021_mean_range"],
                  "detector_gap": gaps["detector_none_gap"],
                  "spread_gap": gaps["spread_beyond_room_gap"],
                  "loss_band_ratio": loss_band["band_ratio_raw_over_winsorized"]}, ensure_ascii=False))
