# -*- coding: utf-8 -*-
"""FISJ-D-26-01296 -> Fire (MDPI) manuscript v1: Figure 1 to Figure 3.

Reads ONLY derived stage-2/upgrade files (no network, no source recomputation):
  _src/nfirs_rev/fire_upgrade/upgrade_stats.json
  _src/nfirs_rev/revision_data.json
  Desktop/Fire Safety Journal-施工期火灾大修/Manuscript_fire_v1.md (captions)

Writes Desktop/Fire Safety Journal-施工期火灾大修/figures_fire_v1/:
  Figure1.png / .tif / Figure1_source.csv
  Figure2.png / .tif / Figure2_source.csv
  Figure3.png / .tif / Figure3_source.csv
  figure_captions.md / figure_sources.json / verify_figures.json
"""
import csv
import hashlib
import json
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.gridspec import GridSpec
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")

SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\nfirs_rev")
UPG = SRC / "fire_upgrade"
OUT = Path(r"C:\Users\ThinkBook\Desktop\Fire Safety Journal-施工期火灾大修\figures_fire_v1")
OUT.mkdir(exist_ok=True, parents=True)
MANUSCRIPT = Path(r"C:\Users\ThinkBook\Desktop\Fire Safety Journal-施工期火灾大修\Manuscript_fire_v1.md")

STATS_PATH = UPG / "upgrade_stats.json"
REV_PATH = SRC / "revision_data.json"

with open(STATS_PATH, encoding="utf-8") as fh:
    STATS = json.load(fh)
with open(REV_PATH, encoding="utf-8") as fh:
    REV = json.load(fh)

YEARS = [2019, 2020, 2021, 2022, 2023, 2024, 2025]
YS = [str(y) for y in YEARS]

Z = 1.959963984540054

UC = "#C0392B"       # under construction
IU = "#2E6DA4"       # in normal use
UC_LIGHT = "#E8B4AC"
IU_LIGHT = "#B7CDE3"
INK = "#222222"
GRID = "#D9D9D9"

plt.rcParams.update({
    "font.family": "Arial",
    "font.size": 8,
    "axes.linewidth": 0.7,
    "axes.edgecolor": "#555555",
    "axes.labelcolor": INK,
    "xtick.color": "#444444",
    "ytick.color": "#444444",
    "text.color": INK,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "savefig.facecolor": "white",
})


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def wilson(k: int, n: int):
    """Wilson score 95% CI (same formula as compute_upgrade_stats.py)."""
    p = k / n
    denom = 1 + Z * Z / n
    centre = (p + Z * Z / (2 * n)) / denom
    half = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / denom
    return p, max(0.0, centre - half), min(1.0, centre + half)


def agg_group(group_key: str, code_field: str):
    out = {}
    for y in YS:
        for r in REV[y][group_key]:
            k = r.get(code_field)
            k = "NULL" if k is None else str(k)
            out[k] = out.get(k, 0) + int(r["n"])
    return out


def clean_axes(ax, xgrid=False):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    if xgrid:
        ax.grid(axis="x", color=GRID, lw=0.5, zorder=0)
    else:
        ax.grid(axis="y", color=GRID, lw=0.5, zorder=0)
    ax.set_axisbelow(True)
    ax.tick_params(length=2.5, width=0.6, labelsize=7)


def save_figure(fig, stem: str):
    png = OUT / f"{stem}.png"
    tif = OUT / f"{stem}.tif"
    fig.savefig(png, dpi=600, facecolor="white")
    plt.close(fig)
    im = Image.open(png)
    rgb = Image.new("RGB", im.size, (255, 255, 255))
    if im.mode == "RGBA":
        rgb.paste(im, mask=im.split()[3])
    else:
        rgb = im.convert("RGB")
    rgb.save(tif, format="TIFF", compression="tiff_lzw", dpi=(600, 600))
    return png, tif


# =====================================================================
# Data assembly and assertions against the manuscript numbers
# =====================================================================
tot = STATS["totals"]
cross = STATS["cross_981"]["total"]
annual = STATS["annual"]

# ---- totals from revision_data (sum of 7 years) ----
rev_tot = {k: sum(int(REV[y][k]) for y in YS) for k in ("total_struct", "confined", "applicable", "coded", "uc", "inuse")}
assert rev_tot["total_struct"] == 3260908, rev_tot
assert rev_tot["confined"] == 1222268, rev_tot
assert rev_tot["applicable"] == 963329, rev_tot
assert rev_tot["coded"] == 963232, rev_tot
assert rev_tot["uc"] == 12758, rev_tot
assert rev_tot["inuse"] == 803863, rev_tot
assert tot["applicable"] == 963329 and tot["uc"] == 12758 and tot["inuse"] == 803863

# raw coverage among all structure-fire records: 1,081,478 of 3,260,908 (Manuscript §3.1 / Table 1 = 33.2%)
# applicable coverage: 963,232 of 963,329 = 99.99%
RAW_COVERED = 1081478
raw_cov_pct = 100.0 * RAW_COVERED / rev_tot["total_struct"]
app_cov_pct = 100.0 * rev_tot["coded"] / rev_tot["applicable"]
assert round(raw_cov_pct, 1) == 33.2, raw_cov_pct
assert round(app_cov_pct, 2) == 99.99, app_cov_pct

# annual
yr = [a["year"] for a in annual]
assert yr == YEARS
uc_annual = [a["uc"] for a in annual]
assert uc_annual == [2045, 1700, 1589, 1886, 2095, 1887, 1556], uc_annual
assert sum(uc_annual) == 12758
share_annual = [100.0 * a["uc"] / a["applicable"] for a in annual]
share_pct = [round(v, 2) for v in share_annual]
assert share_pct == [1.30, 1.34, 1.27, 1.31, 1.40, 1.34, 1.29], share_pct

# 981 cross-tab
assert cross["applicable"] == 963329
assert cross["status1"] == 12758 and cross["pu981"] == 482
assert cross["both"] == 328 and cross["only_status1"] == 12430 and cross["only_pu981"] == 154
assert cross["union"] == 12912
assert cross["only_status1"] + cross["both"] + cross["only_pu981"] == cross["union"]
assert round(100.0 * cross["only_status1"] / 963329, 2) == 1.29
assert round(100.0 * cross["union"] / 963329, 2) == 1.34

# top property uses among status = 1
top4 = STATS["cross_981"]["status1_propuse_top"][:4]
assert top4 == [["419", 7274], ["429", 1349], ["400", 982], ["981", 328]], top4
assert [round(100.0 * n / 12758, 1) for _, n in top4] == [57.0, 10.6, 7.7, 2.6]

# ---- outcome distributions from revision_data ----
spread_uc = agg_group("uc_spread", "FIRE_SPRD")
spread_iu = agg_group("inuse_spread", "FIRE_SPRD")
det_uc = agg_group("uc_det", "DETECTOR")
det_iu = agg_group("inuse_det", "DETECTOR")
aes_uc = agg_group("uc_aes", "AES_PRES")
aes_iu = agg_group("inuse_aes", "AES_PRES")


def pct_rows(counts, codes, n_total):
    out = []
    for c in codes:
        k = int(counts.get(c, 0))
        p, lo, hi = wilson(k, n_total)
        out.append(dict(code=c, k=k, n=n_total, pct=p * 100, lo=lo * 100, hi=hi * 100))
    return out


N_UC, N_IU = 12758, 803863
SPREAD_CODES = ["1", "2", "3", "4", "5"]
SPREAD_LABELS = [
    "Confined to object of origin",
    "Confined to room of origin",
    "Confined to floor of origin",
    "Confined to building of origin",
    "Beyond building of origin",
]
DET_CODES = ["1", "N", "U"]
DET_LABELS = ["Present", "None", "Undetermined"]
AES_CODES = ["1", "2", "N", "U"]
AES_LABELS = ["Present", "Partial", "None", "Undetermined"]

sp_uc = pct_rows(spread_uc, SPREAD_CODES, N_UC)
sp_iu = pct_rows(spread_iu, SPREAD_CODES, N_IU)
det_uc_r = pct_rows(det_uc, DET_CODES, N_UC)
det_iu_r = pct_rows(det_iu, DET_CODES, N_IU)
aes_uc_r = pct_rows(aes_uc, AES_CODES, N_UC)
aes_iu_r = pct_rows(aes_iu, AES_CODES, N_IU)

# compare rounded percentages with Table 5 of the manuscript
assert [round(r["pct"], 1) for r in sp_uc] == [15.1, 30.2, 11.3, 36.0, 7.4]
assert [round(r["pct"], 1) for r in sp_iu] == [17.3, 36.4, 9.1, 30.5, 6.7]
assert [round(r["pct"], 1) for r in det_uc_r] == [28.6, 47.4, 24.0]
assert [round(r["pct"], 1) for r in det_iu_r] == [46.8, 27.2, 26.0]
assert [round(r["pct"], 1) for r in aes_uc_r] == [7.8, 1.1, 81.0, 10.1]
assert [round(r["pct"], 1) for r in aes_iu_r] == [8.9, 0.4, 81.7, 9.1]


# =====================================================================
# Figure 1. Building-status coverage and construction-phase fires
# =====================================================================
fig = plt.figure(figsize=(7.0, 3.25))
gs = GridSpec(1, 2, figure=fig, width_ratios=[1.0, 1.42], wspace=0.42,
              left=0.085, right=0.925, bottom=0.265, top=0.855)
axA = fig.add_subplot(gs[0, 0])
axB = fig.add_subplot(gs[0, 1])

# Panel A: two bars
labelsA = ["All structure fires\n(types 110\u2013118)\n1,081,478 / 3,260,908",
           "Applicable building fires\n(type 111, reporting dept.)\n963,232 / 963,329"]
valsA = [raw_cov_pct, app_cov_pct]
bars = axA.bar([0, 1], valsA, width=0.58, color=["#9AA5B1", IU], edgecolor="none", zorder=3)
for x, v in zip([0, 1], valsA):
    txt = "33.2%" if x == 0 else "99.99%"
    axA.text(x, v + 2.0, txt, ha="center", va="bottom", fontsize=7.8, fontweight="bold")
axA.set_xticks([0, 1])
axA.set_xticklabels(labelsA, fontsize=6.2)
axA.set_ylim(0, 112)
axA.set_yticks([0, 20, 40, 60, 80, 100])
axA.set_ylabel("Records with a building-status entry (%)", fontsize=7.4)
clean_axes(axA)
axA.set_title("A", loc="left", fontsize=10, fontweight="bold", pad=5)

# Panel B: annual construction-phase counts + share line
x = np.arange(len(YEARS))
b = axB.bar(x, uc_annual, width=0.62, color=IU_LIGHT, edgecolor=IU, linewidth=0.7, zorder=2,
            label="Construction-phase fires (left axis)")
for xi, v in zip(x, uc_annual):
    axB.text(xi, v + 35, f"{v:,}", ha="center", va="bottom", fontsize=6.2, color="#1F3B57")
axB.set_xticks(x)
axB.set_xticklabels([str(y) for y in YEARS], fontsize=6.8)
axB.set_ylim(0, 2600)
axB.set_yticks([0, 500, 1000, 1500, 2000, 2500])
axB.set_ylabel("Construction-phase building fires (n)", fontsize=7.4, color="#1F3B57")
clean_axes(axB)

axB2 = axB.twinx()
axB2.plot(x, share_annual, color=UC, marker="o", markersize=3.6, linewidth=1.5,
          markerfacecolor="white", markeredgewidth=1.1, zorder=5,
          label="Share of applicable fires (right axis)")
for xi, s in zip(x, share_annual):
    axB2.annotate(f"{s:.2f}", (xi, s), textcoords="offset points", xytext=(0, 6),
                  ha="center", fontsize=5.9, color=UC,
                  bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.85))
axB2.set_ylim(1.05, 1.60)
axB2.set_yticks([1.1, 1.2, 1.3, 1.4, 1.5, 1.6])
axB2.set_ylabel("Share of applicable fires (%)", fontsize=7.4, color=UC)
axB2.tick_params(axis="y", labelsize=6.6, colors=UC, length=2.5, width=0.6)
axB2.spines["top"].set_visible(False)
axB2.spines["left"].set_visible(False)
axB2.spines["right"].set_color(UC)
axB2.spines["right"].set_linewidth(0.7)
axB.set_title("B", loc="left", fontsize=10, fontweight="bold", pad=5)

png1, tif1 = save_figure(fig, "Figure1")

# Figure 1 source CSV
with open(OUT / "Figure1_source.csv", "w", encoding="utf-8-sig", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["panel", "group_or_year", "n", "denominator", "value_pct", "label"])
    w.writerow(["a", "all_structure_fires_types_110_118", RAW_COVERED, rev_tot["total_struct"],
                round(raw_cov_pct, 2), "Raw building-status coverage, all structure fires"])
    w.writerow(["a", "applicable_building_fires_type_111_reporting_dept", rev_tot["coded"],
                rev_tot["applicable"], round(app_cov_pct, 2),
                "Building-status coverage, applicable building fires"])
    for y, uc_n, a, s in zip(YEARS, uc_annual, [a["applicable"] for a in annual], share_annual):
        w.writerow(["b", y, uc_n, a, round(s, 4), "Construction-phase building fires (building status = 1)"])

# =====================================================================
# Figure 2. Measurement-validity audit of property-use code 981
# =====================================================================
fig = plt.figure(figsize=(7.0, 3.05))
gs = GridSpec(1, 2, figure=fig, width_ratios=[1.0, 0.95], wspace=0.90,
              left=0.235, right=0.975, bottom=0.185, top=0.86)
axA = fig.add_subplot(gs[0, 0])
axB = fig.add_subplot(gs[0, 1])

# Panel A: overlap counts
labA = ["Status = 1 only", "Both", "Property use 981 only", "Union (status = 1 or 981)"]
valA = [cross["only_status1"], cross["both"], cross["only_pu981"], cross["union"]]
colA = [IU, "#8064A2", "#D68910", "#7F8C8D"]
yA = np.arange(len(labA))[::-1]
axA.barh(yA, valA, height=0.6, color=colA, zorder=3)
for yi, v in zip(yA, valA):
    pct = 100.0 * v / 963329
    axA.text(v + 220, yi, f"{v:,} ({pct:.2f}%)", va="center", ha="left", fontsize=6.6,
             fontweight="bold" if v >= 1000 else "normal")
axA.set_yticks(yA)
axA.set_yticklabels(labA, fontsize=6.6)
axA.set_xlim(0, 20500)
axA.set_xticks([0, 5000, 10000, 15000, 20000])
axA.set_xticklabels(["0", "5,000", "10,000", "15,000", "20,000"])
axA.set_xlabel("Applicable building fires (n = 963,329)", fontsize=7.0)
clean_axes(axA, xgrid=True)
axA.set_title("A", loc="left", fontsize=10, fontweight="bold", pad=5)

# Panel B: top four property-use codes among status = 1
use_names = {
    "419": "1-or-2 family dwelling",
    "429": "Multifamily dwelling",
    "400": "",
    "981": "Construction site",
}
labB = [f"{code}  {use_names[code]}".strip() for code, _ in top4]
valB = [n for _, n in top4]
yB = np.arange(len(labB))[::-1]
colB = [IU, IU, IU, UC]
axB.barh(yB, valB, height=0.6, color=colB, zorder=3)
for yi, v in zip(yB, valB):
    pct = 100.0 * v / 12758
    axB.text(v + 110, yi, f"{v:,} ({pct:.1f}%)", va="center", ha="left", fontsize=6.6,
             fontweight="bold" if v > 2000 else "normal")
axB.set_yticks(yB)
axB.set_yticklabels(labB, fontsize=6.6)
axB.set_xlim(0, 10000)
axB.set_xticks([0, 2000, 4000, 6000, 8000])
axB.set_xticklabels(["0", "2,000", "4,000", "6,000", "8,000"])
axB.set_xlabel("Building fires with building status = 1 (n = 12,758)", fontsize=6.3)
clean_axes(axB, xgrid=True)
axB.set_title("B", loc="left", fontsize=10, fontweight="bold", pad=5)

png2, tif2 = save_figure(fig, "Figure2")

# Figure 2 source CSV
with open(OUT / "Figure2_source.csv", "w", encoding="utf-8-sig", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["panel", "group", "n", "denominator", "pct_of_denominator"])
    for lab, v in zip(labA, valA):
        w.writerow(["a", lab, v, 963329, round(100.0 * v / 963329, 4)])
    for code, v in top4:
        w.writerow(["b", f"property_use_{code}", v, 12758, round(100.0 * v / 12758, 4)])


# =====================================================================
# Figure 3. Incident characteristics, construction vs normal use
# =====================================================================
fig = plt.figure(figsize=(7.0, 4.55))
gs = GridSpec(2, 2, figure=fig, width_ratios=[1.25, 1.0], height_ratios=[1, 1],
              hspace=0.62, wspace=0.50, left=0.235, right=0.965, bottom=0.105, top=0.875)


def grouped_hbar(ax, labels, uc_rows, iu_rows, xlim, xticks, xlabel, title):
    y = np.arange(len(labels))[::-1].astype(float)
    h = 0.36
    ax.barh(y - h / 2, [r["pct"] for r in uc_rows], height=h, color=UC, zorder=3,
            label="Under construction (n = 12,758)")
    ax.barh(y + h / 2, [r["pct"] for r in iu_rows], height=h, color=IU, zorder=3,
            label="In normal use (n = 803,863)")
    for yi, r in zip(y - h / 2, uc_rows):
        err = [[r["pct"] - r["lo"]], [r["hi"] - r["pct"]]]
        ax.errorbar(r["pct"], yi, xerr=err, fmt="none", ecolor="#333333",
                    elinewidth=0.7, capsize=1.4, capthick=0.7, zorder=4)
        ax.text(r["hi"] + xlim * 0.012, yi, f"{r['pct']:.1f}", va="center", ha="left",
                fontsize=5.8, color=UC)
    for yi, r in zip(y + h / 2, iu_rows):
        err = [[r["pct"] - r["lo"]], [r["hi"] - r["pct"]]]
        ax.errorbar(r["pct"], yi, xerr=err, fmt="none", ecolor="#333333",
                    elinewidth=0.7, capsize=1.4, capthick=0.7, zorder=4)
        ax.text(r["hi"] + xlim * 0.012, yi, f"{r['pct']:.1f}", va="center", ha="left",
                fontsize=5.8, color=IU)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=6.7)
    ax.set_xlim(0, xlim)
    ax.set_xticks(xticks)
    ax.set_xlabel(xlabel, fontsize=7.0)
    clean_axes(ax, xgrid=True)
    ax.set_title(title, loc="left", fontsize=10, fontweight="bold", pad=4)


axA = fig.add_subplot(gs[0:2, 0])
grouped_hbar(axA, SPREAD_LABELS, sp_uc, sp_iu, xlim=48, xticks=[0, 10, 20, 30, 40],
             xlabel="Percentage of fires in group (%)", title="A")

axB = fig.add_subplot(gs[0, 1])
grouped_hbar(axB, DET_LABELS, det_uc_r, det_iu_r, xlim=62, xticks=[0, 20, 40, 60],
             xlabel="Percentage of fires (%)", title="B")

axC = fig.add_subplot(gs[1, 1])
grouped_hbar(axC, AES_LABELS, aes_uc_r, aes_iu_r, xlim=112, xticks=[0, 25, 50, 75, 100],
             xlabel="Percentage of fires (%)", title="C")

handles = [
    Patch(facecolor=UC, edgecolor="none", label="Under construction (n = 12,758)"),
    Patch(facecolor=IU, edgecolor="none", label="In normal use (n = 803,863)"),
    Line2D([0], [0], color="#333333", lw=0.7, marker="|", markersize=4,
           label="Wilson 95% confidence interval"),
]
fig.legend(handles=handles, loc="upper center", ncol=3, bbox_to_anchor=(0.56, 0.985),
           frameon=False, fontsize=6.6, handlelength=1.6, columnspacing=1.4)

png3, tif3 = save_figure(fig, "Figure3")

# Figure 3 source CSV
with open(OUT / "Figure3_source.csv", "w", encoding="utf-8-sig", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["panel", "outcome", "category", "group", "k", "n", "pct", "ci_low_pct", "ci_high_pct"])
    for panel, outcome, labels, rows_uc, rows_iu in [
        ("a", "fire_spread", SPREAD_LABELS, sp_uc, sp_iu),
        ("b", "detector_presence", DET_LABELS, det_uc_r, det_iu_r),
        ("c", "automatic_extinguishing_system", AES_LABELS, aes_uc_r, aes_iu_r),
    ]:
        for lab, ru, ri in zip(labels, rows_uc, rows_iu):
            w.writerow([panel, outcome, lab, "under_construction", ru["k"], ru["n"],
                        round(ru["pct"], 2), round(ru["lo"], 2), round(ru["hi"], 2)])
            w.writerow([panel, outcome, lab, "in_normal_use", ri["k"], ri["n"],
                        round(ri["pct"], 2), round(ri["lo"], 2), round(ri["hi"], 2)])

# =====================================================================
# Captions verbatim from manuscript and metadata files
# =====================================================================
ms_lines = MANUSCRIPT.read_text(encoding="utf-8").splitlines()
ms_caps = [ln.strip() for ln in ms_lines if ln.strip().startswith("**Figure ")]
assert len(ms_caps) == 3, len(ms_caps)
assert ms_caps[0].startswith("**Figure 1.** Building-status coverage")
assert ms_caps[1].startswith("**Figure 2.** Measurement-validity audit")
assert ms_caps[2].startswith("**Figure 3.** Incident characteristics")

cap_md = "# Figure captions (verbatim from Manuscript_fire_v1.md, Figures section)\n\n"
cap_md += "\n\n".join(ms_caps) + "\n"
(OUT / "figure_captions.md").write_text(cap_md, encoding="utf-8", newline="\n")

# ---- verify output files ----
checks = []
assertions = 0
for stem, pngp, tifp in [("Figure1", png1, tif1), ("Figure2", png2, tif2), ("Figure3", png3, tif3)]:
    im_png = Image.open(pngp)
    im_tif = Image.open(tifp)
    d_png = im_png.info.get("dpi")
    d_tif = im_tif.info.get("dpi")
    assert im_png.size == im_tif.size, (stem, im_png.size, im_tif.size)
    assert abs(d_png[0] - 600) < 0.05 and abs(d_png[1] - 600) < 0.05, (stem, d_png)
    assert abs(d_tif[0] - 600) < 0.05 and abs(d_tif[1] - 600) < 0.05, (stem, d_tif)
    assert im_tif.mode == "RGB", (stem, im_tif.mode)
    assert im_tif.info.get("compression") == "tiff_lzw", (stem, im_tif.info)
    assertions += 5
    checks.append({
        "png": {"file": f"{stem}.png", "size": list(im_png.size),
                "dpi": [round(float(d_png[0]), 4), round(float(d_png[1]), 4)],
                "mode": im_png.mode},
        "tif": {"file": f"{stem}.tif", "size": list(im_tif.size),
                "dpi": [round(float(d_tif[0]), 4), round(float(d_tif[1]), 4)],
                "mode": im_tif.mode, "compression": im_tif.info.get("compression")},
    })

# source CSVs non-empty and row counts
csv_rows = {}
for nm in ["Figure1_source.csv", "Figure2_source.csv", "Figure3_source.csv"]:
    with open(OUT / nm, encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.reader(fh))
    assert len(rows) > 5, (nm, len(rows))
    csv_rows[nm] = len(rows) - 1

# captions verbatim check
cap_text = (OUT / "figure_captions.md").read_text(encoding="utf-8")
for c in ms_caps:
    assert c in cap_text
assertions += 1

verify = {
    "n_figures": 3,
    "assertions_passed": True,
    "assertions_count": assertions,
    "checks": checks,
    "source_csv_rows": csv_rows,
    "captions_verbatim_from_manuscript": True,
    "assertions_detail": {
        "totals_revision_data": rev_tot,
        "raw_coverage_pct": round(raw_cov_pct, 2),
        "applicable_coverage_pct": round(app_cov_pct, 2),
        "uc_annual": uc_annual,
        "share_pct": share_pct,
        "cross_981": {k: cross[k] for k in ("both", "only_status1", "only_pu981", "union")},
        "top4_propuse": top4,
        "table5_spread_uc": [round(r["pct"], 1) for r in sp_uc],
        "table5_spread_iu": [round(r["pct"], 1) for r in sp_iu],
        "table5_det_uc": [round(r["pct"], 1) for r in det_uc_r],
        "table5_det_iu": [round(r["pct"], 1) for r in det_iu_r],
        "table5_aes_uc": [round(r["pct"], 1) for r in aes_uc_r],
        "table5_aes_iu": [round(r["pct"], 1) for r in aes_iu_r],
    },
}
(OUT / "verify_figures.json").write_text(json.dumps(verify, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n")

# ---- figure_sources.json ----
def file_meta(p: Path):
    im = Image.open(p)
    info = {"name": p.name, "bytes": p.stat().st_size, "sha256": sha256(p), "size_px": list(im.size)}
    dpi = im.info.get("dpi")
    if dpi:
        info["dpi"] = [round(float(dpi[0]), 4), round(float(dpi[1]), 4)]
    if p.suffix.lower() == ".tif":
        info["mode"] = im.mode
        info["compression"] = im.info.get("compression")
    return info


figs = {}
for stem, pngp, tifp in [("Figure1", png1, tif1), ("Figure2", png2, tif2), ("Figure3", png3, tif3)]:
    csvp = OUT / f"{stem}_source.csv"
    figs[stem] = {
        "png": file_meta(pngp),
        "tif": file_meta(tifp),
        "source_csv": {"name": csvp.name, "bytes": csvp.stat().st_size, "sha256": sha256(csvp),
                       "rows": csv_rows[csvp.name]},
    }

sources = {
    "generated_from": str(STATS_PATH),
    "inputs": {
        "upgrade_stats.json": sha256(STATS_PATH),
        "revision_data.json": sha256(REV_PATH),
        "Manuscript_fire_v1.md": sha256(MANUSCRIPT),
        "make_figures_fire_v1.py": sha256(Path(__file__)),
    },
    "figure_notes": {
        "Figure1": {
            "panel_a": "raw coverage 1,081,478 / 3,260,908 = 33.16% (table 1 / section 3.1) vs applicable coverage 963,232 / 963,329 = 99.99%",
            "panel_b": "annual construction-phase counts (upgrade_stats annual.uc) and share = uc / applicable",
        },
        "Figure2": {
            "panel_a": "cross_981 total: only_status1 12,430, both 328, only_pu981 154, union 12,912; percentages of 963,329",
            "panel_b": "cross_981 status1_propuse_top first four codes among n = 12,758",
        },
        "Figure3": {
            "panel_a": "fire spread distribution, revision_data uc_spread/inuse_spread aggregated 2019-2025, Wilson 95% CI",
            "panel_b": "detector presence, revision_data uc_det/inuse_det, Wilson 95% CI",
            "panel_c": "automatic extinguishing system presence, revision_data uc_aes/inuse_aes, Wilson 95% CI",
        },
    },
    "figures": figs,
}
(OUT / "figure_sources.json").write_text(json.dumps(sources, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n")

print("OK: figures written to", OUT)
for nm in ["Figure1.png", "Figure1.tif", "Figure2.png", "Figure2.tif", "Figure3.png", "Figure3.tif"]:
    print(" ", nm, (OUT / nm).stat().st_size, "bytes")
print("verify:", json.dumps(checks, ensure_ascii=False)[:600])
