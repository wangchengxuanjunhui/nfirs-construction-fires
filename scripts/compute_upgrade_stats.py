# -*- coding: utf-8 -*-
"""Compute Fire (MDPI) upgrade statistics for the construction-phase fire paper:
- 981 property-use cross-check bounds
- Wilson CIs for shares and differences
- bootstrap CI for mean loss per construction-phase fire
- Poisson / negative-binomial annual trend tests (count and rate with offset)
- risk-implication conversions
Writes upgrade_stats.json alongside this script.
"""
import json, os, sys, math, random
import numpy as np
from scipy import stats
import statsmodels.api as sm

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(HERE)
YEARS = [2019, 2020, 2021, 2022, 2023, 2024, 2025]
YS = [str(y) for y in YEARS]

rev = json.load(open(os.path.join(SRC, "revision_data.json"), encoding="utf-8"))
uc981 = json.load(open(os.path.join(HERE, "uc981_aggregate.json"), encoding="utf-8"))
records = json.load(open(os.path.join(HERE, "uc981_union_records.json"), encoding="utf-8"))

Z = stats.norm.ppf(0.975)


def wilson(k, n, z=Z):
    if n == 0:
        return dict(k=0, n=0, p=None, lo=None, hi=None)
    p = k / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return dict(k=k, n=n, p=round(p, 6), lo=round(max(0.0, centre - half), 6), hi=round(min(1.0, centre + half), 6))


def newcombe_diff(w1, w2):
    """Newcombe hybrid score CI for p1-p2 from two Wilson intervals."""
    d = w1["p"] - w2["p"]
    lo = d - math.sqrt((w1["p"] - w1["lo"]) ** 2 + (w2["hi"] - w2["p"]) ** 2)
    hi = d + math.sqrt((w1["hi"] - w1["p"]) ** 2 + (w2["p"] - w2["lo"]) ** 2)
    return dict(diff=round(d, 6), lo=round(lo, 6), hi=round(hi, 6))


def agg_group(group_key, code_field):
    out = {}
    for y in YS:
        for r in rev[y][group_key]:
            k = r.get(code_field)
            if k is None:
                k = "NULL"
            k = str(k)
            out[k] = out.get(k, 0) + int(r["n"])
    return out


spread_uc = agg_group("uc_spread", "FIRE_SPRD")
spread_iu = agg_group("inuse_spread", "FIRE_SPRD")
det_uc = agg_group("uc_det", "DETECTOR")
det_iu = agg_group("inuse_det", "DETECTOR")
aes_uc = agg_group("uc_aes", "AES_PRES")
aes_iu = agg_group("inuse_aes", "AES_PRES")

# ---- pooled totals ----
uc_n = sum(rev[y]["uc"] for y in YS)
iu_n = sum(rev[y]["inuse"] for y in YS)
appl_n = sum(rev[y]["applicable"] for y in YS)
coded_n = sum(rev[y]["coded"] for y in YS)
loss_uc = sum(rev[y]["loss_uc"]["prop_loss"] + rev[y]["loss_uc"]["cont_loss"] for y in YS)
loss_iu = sum(rev[y]["loss_inuse"]["prop_loss"] + rev[y]["loss_inuse"]["cont_loss"] for y in YS)
loss_all = sum(rev[y]["loss_all"]["prop_loss"] + rev[y]["loss_all"]["cont_loss"] for y in YS)

out = {}
out["totals"] = dict(
    applicable=appl_n, coded=coded_n, uc=uc_n, inuse=iu_n,
    uc_share=wilson(uc_n, appl_n),
    loss_uc_usd=loss_uc, loss_iu_usd=loss_iu, loss_all_usd=loss_all,
    mean_loss_uc=round(loss_uc / uc_n, 2), mean_loss_iu=round(loss_iu / iu_n, 2),
    mean_loss_all=round(loss_all / coded_n, 2),
    loss_share_uc=round(loss_uc / loss_all, 6),
)

# ---- Wilson CIs for shares ----
def share_dict(num_codes, g_uc, g_iu, n_uc, n_iu, label):
    k_uc = sum(g_uc.get(str(c), 0) for c in num_codes)
    k_iu = sum(g_iu.get(str(c), 0) for c in num_codes)
    w_uc = wilson(k_uc, n_uc)
    w_iu = wilson(k_iu, n_iu)
    return dict(label=label, uc=w_uc, inuse=w_iu, diff=newcombe_diff(w_uc, w_iu))


shares = {}
shares["spread_beyond_room"] = share_dict([3, 4, 5], spread_uc, spread_iu, uc_n, iu_n, "spread beyond room of origin")
shares["spread_floor_or_beyond"] = share_dict([3, 4, 5], spread_uc, spread_iu, uc_n, iu_n, "spread beyond room")
shares["spread_beyond_building"] = share_dict([5], spread_uc, spread_iu, uc_n, iu_n, "beyond building")
shares["detector_present"] = share_dict(["1"], det_uc, det_iu, uc_n, iu_n, "detector present")
shares["detector_none"] = share_dict(["N"], det_uc, det_iu, uc_n, iu_n, "detector none")
shares["detector_undetermined"] = share_dict(["U"], det_uc, det_iu, uc_n, iu_n, "detector undetermined")
shares["aes_present"] = share_dict(["1"], aes_uc, aes_iu, uc_n, iu_n, "AES present")
shares["aes_partial"] = share_dict(["2"], aes_uc, aes_iu, uc_n, iu_n, "AES partial")
shares["aes_none"] = share_dict(["N"], aes_uc, aes_iu, uc_n, iu_n, "AES none")
shares["aes_undetermined"] = share_dict(["U"], aes_uc, aes_iu, uc_n, iu_n, "AES undetermined")
out["shares"] = shares

# ---- bootstrap CI for mean loss per construction-phase fire ----
loss_uc_vals = np.array([int(r.get("PROP_LOSS") or 0) + int(r.get("CONT_LOSS") or 0) for r in records
                         if str(r.get("STRUC_STAT")) == "1"], dtype=float)
uc_union_vals = np.array([int(r.get("PROP_LOSS") or 0) + int(r.get("CONT_LOSS") or 0) for r in records], dtype=float)
rng = np.random.default_rng(20261226)
B = 10000


def boot_mean(vals, B=10000, seed=20261226):
    r = np.random.default_rng(seed)
    n = len(vals)
    means = np.empty(B)
    for i in range(B):
        means[i] = vals[r.integers(0, n, n)].mean()
    return dict(n=n, mean=round(float(vals.mean()), 2),
                lo=round(float(np.percentile(means, 2.5)), 2),
                hi=round(float(np.percentile(means, 97.5)), 2),
                se=round(float(means.std(ddof=1)), 2))


out["bootstrap"] = dict(
    uc_status1=boot_mean(loss_uc_vals, B, 20261226),
    union_any981=boot_mean(uc_union_vals, B, 20261227),
    note="percentile bootstrap 10,000 resamples of individual NFIRS records; seed 20261226/20261227",
)

# ---- annual series and trend tests ----
annual = []
for y in YS:
    d = rev[y]
    annual.append(dict(year=int(y), applicable=d["applicable"], uc=d["uc"],
                       share=d["uc"] / d["applicable"],
                       mean_loss_uc=round((d["loss_uc"]["prop_loss"] + d["loss_uc"]["cont_loss"]) / d["uc"], 2)))
out["annual"] = annual

years_arr = np.array(YEARS, dtype=float)
df = np.column_stack([np.ones_like(years_arr), years_arr - years_arr.mean()])
counts = np.array([a["uc"] for a in annual], dtype=float)
appl = np.array([a["applicable"] for a in annual], dtype=float)
shares_arr = counts / appl

def glm_trend(y, X, offset=None, family="poisson", label=""):
    fam = sm.families.Poisson() if family == "poisson" else sm.families.NegativeBinomial(alpha=1.0)
    kw = {}
    if offset is not None:
        kw["offset"] = offset
    res = sm.GLM(y, X, family=fam, **kw).fit()
    b = float(res.params[1])
    ci = res.conf_int()[1]
    outd = dict(
        label=label, family=family,
        slope=round(b, 6),
        pct_per_year=round((math.exp(b) - 1) * 100, 3),
        pct_lo=round((math.exp(float(ci[0])) - 1) * 100, 3),
        pct_hi=round((math.exp(float(ci[1])) - 1) * 100, 3),
        p=float(res.pvalues[1]),
        intercept=float(res.params[0]),
    )
    if hasattr(res, "pearson_chi2"):
        outd["pearson_chi2"] = round(float(res.pearson_chi2), 3)
        outd["pearson_df"] = int(res.df_resid)
        outd["dispersion"] = round(float(res.pearson_chi2 / res.df_resid), 4)
        outd["deviance"] = round(float(res.deviance), 3)
    return outd

trends = {}
X = df
trends["count_poisson"] = glm_trend(counts, X, None, "poisson", "annual count, Poisson")
trends["rate_poisson_offset"] = glm_trend(counts, X, np.log(appl), "poisson", "annual count with offset log(applicable fires), Poisson")
trends["count_poisson_drop2020"] = glm_trend(np.delete(counts, 1), np.delete(X, 1, axis=0), None, "poisson", "annual count, Poisson, 2020 excluded")
trends["rate_poisson_offset_drop2020"] = glm_trend(np.delete(counts, 1), np.delete(X, 1, axis=0), np.log(np.delete(appl, 1)), "poisson", "rate, Poisson, 2020 excluded")
# negative binomial (alpha estimated by ML)
try:
    nb = sm.NegativeBinomial(counts, X).fit(disp=0, maxiter=200)
    b = float(nb.params[1]); ci = nb.conf_int()[1]
    trends["count_negbin"] = dict(label="annual count, Negative Binomial", family="negbin",
                                  slope=round(b, 6),
                                  pct_per_year=round((math.exp(b) - 1) * 100, 3),
                                  pct_lo=round((math.exp(float(ci[0])) - 1) * 100, 3),
                                  pct_hi=round((math.exp(float(ci[1])) - 1) * 100, 3),
                                  p=float(nb.pvalues[1]), alpha=float(nb.params[-1]))
except Exception as e:
    trends["count_negbin"] = dict(error=str(e))
# OLS on log count
res_ols = sm.OLS(np.log(counts), X).fit()
b = float(res_ols.params[1]); ci = res_ols.conf_int()[1]
trends["count_ols_log"] = dict(label="log annual count, OLS", slope=round(b, 6),
                               pct_per_year=round((math.exp(b) - 1) * 100, 3),
                               pct_lo=round((math.exp(float(ci[0])) - 1) * 100, 3),
                               pct_hi=round((math.exp(float(ci[1])) - 1) * 100, 3),
                               p=float(res_ols.pvalues[1]), r2=round(float(res_ols.rsquared), 4))
out["trends"] = trends

# ---- 981 cross-check ----
cross = {}
sum_keys = ["applicable", "coded", "status1", "pu981", "both", "only_status1", "only_pu981", "union",
            "status1_pu_missing", "struct_total", "struct_status1", "struct_pu981", "struct_both",
            "struct_union", "confined_pu981"]
cross["annual"] = {}
for y in YS:
    cross["annual"][y] = {k: uc981[y][k] for k in sum_keys}
tot = {k: sum(uc981[y][k] for y in YS) for k in sum_keys}
cross["total"] = tot
cross["share_of_applicable"] = {
    "status1": wilson(tot["status1"], tot["applicable"]),
    "pu981": wilson(tot["pu981"], tot["applicable"]),
    "both": wilson(tot["both"], tot["applicable"]),
    "only_status1": wilson(tot["only_status1"], tot["applicable"]),
    "only_pu981": wilson(tot["only_pu981"], tot["applicable"]),
    "union": wilson(tot["union"], tot["applicable"]),
}
# loss for the cross-check sets
def loss_total(y, key):
    d = uc981[y][key]
    return int(d.get("prop_loss") or 0) + int(d.get("cont_loss") or 0)

cross["loss"] = {}
for key in ["status1", "pu981", "union", "only_status1", "only_pu981"]:
    tot_loss = sum(loss_total(y, "loss_" + key) for y in YS)
    n = tot[key]
    cross["loss"][key] = dict(n=n, loss_usd=tot_loss, mean=round(tot_loss / n, 2) if n else None)
# outcome shares for union / both / only subsets (pooled group counts)
def pooled_group(where_key, field, y):
    return uc981[y][where_key + "_" + field]

cross["outcomes"] = {}
for subset in ["union", "both", "only_status1", "only_pu981"]:
    sp = {}; dt = {}; ae = {}
    for y in YS:
        for r in uc981[y][subset + "_spread"]:
            k = str(r.get("FIRE_SPRD")); sp[k] = sp.get(k, 0) + int(r["n"])
        for r in uc981[y][subset + "_det"]:
            k = str(r.get("DETECTOR")); dt[k] = dt.get(k, 0) + int(r["n"])
        for r in uc981[y][subset + "_aes"]:
            k = str(r.get("AES_PRES")); ae[k] = ae.get(k, 0) + int(r["n"])
    n = sum(sp.values())
    cross["outcomes"][subset] = dict(
        n=n,
        spread_beyond_room=wilson(sum(sp.get(str(c), 0) for c in [3, 4, 5]), n),
        detector_present=wilson(dt.get("1", 0), sum(dt.values())),
        detector_none=wilson(dt.get("N", 0), sum(dt.values())),
        aes_none=wilson(ae.get("N", 0), sum(ae.values())),
        spread_counts=sp, det_counts=dt, aes_counts=ae,
    )

# top property use codes among status1 (pooled)
pu_dist = {}
for y in YS:
    for r in uc981[y]["status1_propuse"]:
        k = str(r.get("PROP_USE"))
        pu_dist[k] = pu_dist.get(k, 0) + int(r["n"])
cross["status1_propuse_top"] = sorted(pu_dist.items(), key=lambda kv: -kv[1])[:15]
st_dist = {}
for y in YS:
    for r in uc981[y]["pu981_strucstat"]:
        k = str(r.get("STRUC_STAT")); st_dist[k] = st_dist.get(k, 0) + int(r["n"])
cross["pu981_strucstat"] = st_dist
inc_981 = {}
for y in YS:
    for r in uc981[y]["struct_pu981_by_inctype"]:
        k = str(r.get("INC_TYPE")); inc_981[k] = inc_981.get(k, 0) + int(r["n"])
cross["struct_pu981_by_inctype"] = inc_981
inc_s1 = {}
for y in YS:
    for r in uc981[y]["struct_status1_by_inctype"]:
        k = str(r.get("INC_TYPE")); inc_s1[k] = inc_s1.get(k, 0) + int(r["n"])
cross["struct_status1_by_inctype"] = inc_s1
out["cross_981"] = cross

# verify JSON records vs aggregate
rec_union = len(records)
rec_both = sum(1 for r in records if str(r.get("STRUC_STAT")) == "1" and str(r.get("PROP_USE")) == "981")
rec_only_s1 = sum(1 for r in records if str(r.get("STRUC_STAT")) == "1" and str(r.get("PROP_USE")) != "981")
rec_only_pu = sum(1 for r in records if str(r.get("STRUC_STAT")) != "1" and str(r.get("PROP_USE")) == "981")
out["records_check"] = dict(records=rec_union, union=tot["union"], both=rec_both, agg_both=tot["both"],
                            only_status1=rec_only_s1, agg_only_status1=tot["only_status1"],
                            only_pu981=rec_only_pu, agg_only_pu981=tot["only_pu981"])

# ---- risk implication conversions ----
mean_uc = loss_uc / uc_n
mean_iu = loss_iu / iu_n
mean_all = loss_all / coded_n
excess_vs_inuse = (mean_uc - mean_iu) * uc_n
excess_vs_all = (mean_uc - mean_all) * uc_n
annual_uc = uc_n / 7.0
risk = dict(
    mean_loss_uc=round(mean_uc, 2), mean_loss_iu=round(mean_iu, 2), mean_loss_all=round(mean_all, 2),
    excess_total_vs_inuse_usd=round(excess_vs_inuse, 0),
    excess_total_vs_all_usd=round(excess_vs_all, 0),
    excess_per_year_vs_inuse_usd=round(excess_vs_inuse / 7, 0),
    annual_uc_mean=round(annual_uc, 1),
    detector_present_gap_pp=round((shares["detector_present"]["inuse"]["p"] - shares["detector_present"]["uc"]["p"]) * 100, 2),
    detector_absent_excess_per_year=round((shares["detector_none"]["uc"]["p"] - shares["detector_none"]["inuse"]["p"]) * annual_uc, 1),
    spread_beyond_room_gap_pp=round((shares["spread_beyond_room"]["uc"]["p"] - shares["spread_beyond_room"]["inuse"]["p"]) * 100, 2),
    spread_excess_per_year=round((shares["spread_beyond_room"]["uc"]["p"] - shares["spread_beyond_room"]["inuse"]["p"]) * annual_uc, 1),
    note="associational conversions; absolute risk differences applied to mean annual construction-phase count; not causal",
)
out["risk_implications"] = risk

with open(os.path.join(HERE, "upgrade_stats.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print(json.dumps({k: out[k] for k in ["totals", "risk_implications"]}, ensure_ascii=False, indent=1)[:2000])
print("saved upgrade_stats.json")
