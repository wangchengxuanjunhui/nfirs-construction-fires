# -*- coding: utf-8 -*-
"""Fire v2 sensitivity: exclude 2025 (and 2025+2020) from the annual trend models.

Uses the annual series in fire_upgrade/upgrade_stats.json (uc count and
applicable building fires by year, 2019-2025). Writes v2_sensitivity.json.
"""
import json
import math
import os
import sys

import numpy as np
import statsmodels.api as sm

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(HERE)
UP = os.path.join(SRC, "fire_upgrade", "upgrade_stats.json")
OUT = os.path.join(HERE, "v2_sensitivity.json")

up = json.load(open(UP, encoding="utf-8"))
annual = up["annual"]
years = np.array([a["year"] for a in annual], dtype=float)
counts = np.array([a["uc"] for a in annual], dtype=float)
appl = np.array([a["applicable"] for a in annual], dtype=float)
shares = counts / appl


def design(ys):
    return np.column_stack([np.ones_like(ys), ys - ys.mean()])


def glm_trend(y, X, offset=None, family="poisson", label=""):
    fam = sm.families.Poisson() if family == "poisson" else sm.families.NegativeBinomial(alpha=1.0)
    kw = {}
    if offset is not None:
        kw["offset"] = offset
    res = sm.GLM(y, X, family=fam, **kw).fit()
    b = float(res.params[1])
    ci = res.conf_int()[1]
    outd = dict(
        label=label, family=family, n=int(len(y)),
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


def nb_trend(y, X, label):
    nb = sm.NegativeBinomial(y, X).fit(disp=0, maxiter=200)
    b = float(nb.params[1])
    ci = nb.conf_int()[1]
    return dict(label=label, family="negbin", n=int(len(y)),
                slope=round(b, 6),
                pct_per_year=round((math.exp(b) - 1) * 100, 3),
                pct_lo=round((math.exp(float(ci[0])) - 1) * 100, 3),
                pct_hi=round((math.exp(float(ci[1])) - 1) * 100, 3),
                p=float(nb.pvalues[1]), alpha=float(nb.params[-1]))


def ols_trend(y, X, label):
    res = sm.OLS(np.log(y), X).fit()
    b = float(res.params[1])
    ci = res.conf_int()[1]
    return dict(label=label, family="ols_log", n=int(len(y)),
                slope=round(b, 6),
                pct_per_year=round((math.exp(b) - 1) * 100, 3),
                pct_lo=round((math.exp(float(ci[0])) - 1) * 100, 3),
                pct_hi=round((math.exp(float(ci[1])) - 1) * 100, 3),
                p=float(res.pvalues[1]), r2=round(float(res.rsquared), 4))


def suite(mask, tag):
    ys, cs, ap = years[mask], counts[mask], appl[mask]
    X = design(ys)
    out = {
        "tag": tag,
        "years": [int(v) for v in ys],
        "count_poisson": glm_trend(cs, X, None, "poisson", f"annual count, Poisson, {tag}"),
        "rate_poisson_offset": glm_trend(cs, X, np.log(ap), "poisson", f"share, Poisson offset, {tag}"),
        "count_negbin": nb_trend(cs, X, f"annual count, Negative Binomial, {tag}"),
        "count_ols_log": ols_trend(cs, X, f"log annual count, OLS, {tag}"),
    }
    out["annual_share_pct"] = [round(float(s) * 100, 4) for s in shares[mask]]
    return out


res = {
    "source": "fire_upgrade/upgrade_stats.json annual series",
    "series": [dict(year=int(y), uc=int(c), applicable=int(a), share=round(float(c / a), 6))
               for y, c, a in zip(years, counts, appl)],
    "drop2025": suite(years != 2025, "2025 excluded"),
    "drop2020_2025": suite(~np.isin(years, [2020, 2025]), "2020 and 2025 excluded"),
    "drop2024_2025": suite(~np.isin(years, [2024, 2025]), "2024 and 2025 excluded"),
}
json.dump(res, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
print("done")
