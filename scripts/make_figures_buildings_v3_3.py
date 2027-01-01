# -*- coding: utf-8 -*-
"""R-08 Buildings v3.3 figure set: reuse verified Figure 1-3 (source data
unchanged since Fire v1) and regenerate Figure 4 from upgrade_v3_decision_data.json
with v3.3 terminology (event difference under the normal-use reference profile;
skew-sensitivity band).

Reads only frozen local files; no network. Writes figures_buildings_v3.3/.
"""
import csv
import hashlib
import json
import shutil
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.gridspec import GridSpec
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")

SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\nfirs_rev")
UPG = SRC / "buildings_upgrade"
BASE = Path(r"C:\Users\ThinkBook\Desktop\Fire Safety Journal-施工期火灾大修")
FIRE_FIG = BASE / "figures_fire_v1"
OUT = BASE / "figures_buildings_v3.3"
OUT.mkdir(exist_ok=True)

MD = BASE / "Manuscript_en_v3.3_Buildings.md"
DATA = UPG / "upgrade_v3_decision_data.json"
MD_SHA = "17e9a60ed143ac2ed0c99bfa71fd6351e1370c8445acdde248a468b74a334ca8"

CHECKS = []


def ck(cond, msg):
    CHECKS.append({"ok": bool(cond), "msg": msg})
    assert cond, msg


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


md_bytes = MD.read_bytes()
ck(hashlib.sha256(md_bytes).hexdigest() == MD_SHA, "v3.3 manuscript SHA-256 unchanged")
md = md_bytes.decode("utf-8")
DATA = json.loads(DATA.read_text(encoding="utf-8"))
ck(DATA["checks"]["failed"] == 0 and DATA["checks"]["n"] == 31, "decision data 31 checks 0 failed")

# ---- Figure 1-3: captions verbatim in v3.1 and source data unchanged ----
fire_caps = (FIRE_FIG / "figure_captions.md").read_text(encoding="utf-8")
fire_src = json.loads((FIRE_FIG / "figure_sources.json").read_text(encoding="utf-8"))
for n in (1, 2, 3):
    line = [l for l in md.splitlines() if l.startswith(f"**Figure {n}.**")]
    ck(len(line) == 1, f"Figure {n} caption exactly once in v3.3")
    ck(line[0] in fire_caps, f"Figure {n} caption identical to verified Fire v1 caption")
# frozen inputs recorded in figures_fire_v1/figure_sources.json still match upstream files
for key, fname in [("upgrade_stats.json", SRC / "fire_upgrade" / "upgrade_stats.json"),
                   ("revision_data.json", SRC / "revision_data.json")]:
    if fname.exists():
        ck(sha256(fname) == fire_src["inputs"][key], f"{key} unchanged vs Fire v1 figure build")

for n in (1, 2, 3):
    for ext in ("png", "tif"):
        srcp = FIRE_FIG / f"Figure{n}.{ext}"
        dstp = OUT / f"Figure{n}.{ext}"
        shutil.copyfile(srcp, dstp)
        ck(sha256(dstp) == sha256(srcp), f"Figure{n}.{ext} copied byte-identical")
    csvp = FIRE_FIG / f"Figure{n}_source.csv"
    shutil.copyfile(csvp, OUT / f"Figure{n}_source.csv")
    ck(sha256(OUT / f"Figure{n}_source.csv") == sha256(csvp), f"Figure{n}_source.csv copied")

# ---- Figure 4: decision quantities ----
nb = DATA["naive_benchmarks"]
ev = DATA["external_validation"]
dq = DATA["decision_quantities"]
shares = [
    ("Raw structure\nfires", nb["raw_structure_denominator"]["share_pct"], None, "#8C8C8C"),
    ("Applicable\nbuilding fires", nb["applicable_denominator"]["share_pct"],
     nb["applicable_denominator"]["wilson_pct"], "#C0392B"),
    ("Code 981\ncapture", nb["code981_only_identification"]["capture_pct"], None, "#D98C3F"),
]
gaps = [dq["gap_counts_per_year"]["detector_none_gap"],
        dq["gap_counts_per_year"]["spread_beyond_room_gap"],
        dq["gap_counts_per_year"]["spread_beyond_building_gap"]]
band = dq["loss_excess_band"]

plt.rcParams.update({
    "font.family": "Arial",
    "font.size": 7.2,
    "axes.labelsize": 7.4,
    "axes.titlesize": 7.8,
    "xtick.labelsize": 6.6,
    "ytick.labelsize": 6.6,
    "axes.linewidth": 0.7,
    "axes.edgecolor": "#333333",
    "axes.spines.top": False,
    "axes.spines.right": False,
})
INK = "#222222"
GRID = "#DDDDDD"

fig = plt.figure(figsize=(7.2, 5.3))
gs = GridSpec(2, 2, figure=fig, height_ratios=[1.0, 1.12], hspace=0.42, wspace=0.30,
              left=0.075, right=0.975, top=0.93, bottom=0.09)

# Panel A
axA = fig.add_subplot(gs[0, 0])
xs = np.arange(3)
vals = [s[1] for s in shares]
cols = [s[3] for s in shares]
axA.bar(xs, vals, width=0.58, color=cols, edgecolor="none", zorder=3)
for i, s in enumerate(shares):
    if s[2]:
        lo, hi = s[2]
        axA.errorbar(i, s[1], yerr=[[s[1] - lo], [hi - s[1]]], fmt="none",
                     ecolor=INK, elinewidth=1.0, capsize=2.6, capthick=1.0, zorder=5)
    top = s[1] + 0.10
    if s[2]:
        top = hi + 0.16
    axA.text(i, top, f"{s[1]:.2f}%" if i < 2 else f"{s[1]:.1f}%",
             ha="center", va="bottom", fontsize=7.0, color=INK, fontweight="bold")
axA.set_xticks(xs)
axA.set_xticklabels([s[0] for s in shares])
axA.set_ylabel("Percent (%)")
axA.set_ylim(0, 5.1)
axA.yaxis.grid(True, color=GRID, linewidth=0.6, zorder=0)
axA.set_axisbelow(True)
axA.text(-0.02, 4.42, "Raw denominator understates share 3.385-fold",
         ha="left", va="bottom", fontsize=6.2, color=INK)
axA.set_title("Construction-phase share by denominator", loc="left", color=INK, pad=4)
axA.text(-0.13, 1.03, "A", transform=axA.transAxes, fontsize=9.5, fontweight="bold")

# Panel B
axB = fig.add_subplot(gs[0, 1])
ys = np.arange(len(gaps))[::-1]
for y, g in zip(ys, gaps):
    axB.barh(y, g["excess_per_year"], height=0.52, color="#C0392B", alpha=0.88, zorder=3)
    axB.errorbar(g["excess_per_year"], y,
                 xerr=[[g["excess_per_year"] - g["excess_per_year_lo"]],
                       [g["excess_per_year_hi"] - g["excess_per_year"]]],
                 fmt="none", ecolor=INK, elinewidth=1.0, capsize=2.6, capthick=1.0, zorder=5)
    axB.text(g["excess_per_year_hi"] + 14, y,
             f'{g["excess_per_year"]:.1f} ({g["excess_per_year_lo"]:.1f}–{g["excess_per_year_hi"]:.1f})',
             va="center", ha="left", fontsize=6.5, color=INK)
axB.set_yticks(ys)
axB.set_yticklabels([g["label"].replace(" of origin", "").replace("spread", "Spread").capitalize() for g in gaps])
axB.set_xlabel("Event difference per year (95% CI)")
axB.set_xlim(0, 760)
axB.xaxis.grid(True, color=GRID, linewidth=0.6, zorder=0)
axB.set_axisbelow(True)
axB.set_title("Event difference vs normal-use reference", loc="left", color=INK, pad=4)
axB.text(-0.13, 1.03, "B", transform=axB.transAxes, fontsize=9.5, fontweight="bold")

# Panel C (two sub-panels)
gsC = gs[1, :].subgridspec(1, 2, width_ratios=[1.0, 1.0], wspace=0.28)
axC1 = fig.add_subplot(gsC[0, 0])
axC2 = fig.add_subplot(gsC[0, 1])

# C1 counts
rec = dq["national_burden_band"]["recorded_per_year_2019_2025"]
ext = dq["national_burden_band"]["external_nonconfined_per_year"]
axC1.bar([0, 1], [rec, ext], width=0.55, color=["#C0392B", "#2E6DA4"], zorder=3)
axC1.text(0, rec + 90, f"{rec:,.1f}", ha="center", va="bottom", fontsize=7.0, fontweight="bold", color=INK)
axC1.text(1, ext + 90, f"{ext:,}", ha="center", va="bottom", fontsize=7.0, fontweight="bold", color=INK)
axC1.set_xticks([0, 1])
axC1.set_xticklabels(["Recorded NFIRS\n(2019–2025 mean)", "NFPA non-confined\nestimate"])
axC1.set_ylabel("Fires per year")
axC1.set_ylim(0, 3950)
axC1.yaxis.grid(True, color=GRID, linewidth=0.6, zorder=0)
axC1.set_axisbelow(True)
axC1.set_title("Recorded count vs external estimate", loc="left", color=INK, pad=4)
axC1.text(0.02, 0.93, "recorded = 59.4% of external", transform=axC1.transAxes,
          ha="left", fontsize=6.4, color=INK)

# C2 loss band (log scale)
w99 = band["winsorized99_per_year_usd"] / 1e6
raw = band["raw_per_year_usd"] / 1e6
axC2.bar([0, 1], [w99, raw], width=0.55, color=["#D98C3F", "#6A3D9A"], zorder=3)
axC2.set_yscale("log")
axC2.set_ylim(0.5, 600)
axC2.text(0, w99 * 1.18, f"{w99:.2f}", ha="center", va="bottom", fontsize=7.0, fontweight="bold", color=INK)
axC2.text(1, raw * 1.18, f"{raw:.1f}", ha="center", va="bottom", fontsize=7.0, fontweight="bold", color=INK)
axC2.set_xticks([0, 1])
axC2.set_xticklabels(["99% winsorized\nmean translation", "Raw mean\ntranslation"])
axC2.set_ylabel("US$ million per year (log scale)")
axC2.yaxis.grid(True, color=GRID, linewidth=0.6, zorder=0)
axC2.set_axisbelow(True)
axC2.set_title("Skew-sensitivity band", loc="left", color=INK, pad=4)
axC2.text(0.02, 0.93, "76.1-fold skew-sensitivity band", transform=axC2.transAxes, ha="left", fontsize=6.4, color=INK)
axC1.text(-0.13, 1.03, "C", transform=axC1.transAxes, fontsize=9.5, fontweight="bold")

png4 = OUT / "Figure4.png"
tif4 = OUT / "Figure4.tif"
fig.savefig(png4, dpi=600, facecolor="white")
plt.close(fig)
im = Image.open(png4).convert("RGB")
im.save(tif4, format="TIFF", dpi=(600, 600), compression="tiff_lzw")

# Figure4 source CSV
rows = [
    ("panel", "series", "label", "value", "low", "high", "unit"),
    ("A", "share_naive", "raw_structure_denominator", f'{nb["raw_structure_denominator"]["share_pct"]}', "", "", "percent"),
    ("A", "share_applicable", "applicable_denominator", f'{nb["applicable_denominator"]["share_pct"]}',
     f'{nb["applicable_denominator"]["wilson_pct"][0]}', f'{nb["applicable_denominator"]["wilson_pct"][1]}', "percent"),
    ("A", "share_code981", "code981_capture", f'{nb["code981_only_identification"]["capture_pct"]}', "", "", "percent"),
    ("B", "event_difference_per_year", "detector_none_gap", f'{gaps[0]["excess_per_year"]}',
     f'{gaps[0]["excess_per_year_lo"]}', f'{gaps[0]["excess_per_year_hi"]}', "events/year"),
    ("B", "event_difference_per_year", "spread_beyond_room_gap", f'{gaps[1]["excess_per_year"]}',
     f'{gaps[1]["excess_per_year_lo"]}', f'{gaps[1]["excess_per_year_hi"]}', "events/year"),
    ("B", "event_difference_per_year", "spread_beyond_building_gap", f'{gaps[2]["excess_per_year"]}',
     f'{gaps[2]["excess_per_year_lo"]}', f'{gaps[2]["excess_per_year_hi"]}', "events/year"),
    ("C", "counts_per_year", "recorded_2019_2025_mean", f"{rec}", "", "", "fires/year"),
    ("C", "counts_per_year", "nfpa_nonconfined_estimate", f"{ext}", "", "", "fires/year"),
    ("C", "loss_per_year", "winsorized99_mean_translation", f'{band["winsorized99_per_year_usd"]}', "", "", "USD/year"),
    ("C", "loss_per_year", "raw_mean_translation", f'{band["raw_per_year_usd"]}', "", "", "USD/year"),
    ("C", "loss_per_year", "band_ratio", f'{band["band_ratio_raw_over_winsorized"]}', "", "", "ratio"),
]
csv4 = OUT / "Figure4_source.csv"
with open(csv4, "w", encoding="utf-8-sig", newline="") as fh:
    csv.writer(fh).writerows(rows)

# Caption of Figure 4 verbatim in manuscript + numbers cross-check
cap4 = [l for l in md.splitlines() if l.startswith("**Figure 4.**")]
ck(len(cap4) == 1, "Figure 4 caption exactly once in v3.3")
for token in ["0.39%", "1.32%", "3.8%", "366.9", "153.1", "11.5", "3,070", "138.2", "1.82"]:
    ck(token in cap4[0], f"Figure 4 caption token {token}")

# v3.3 terminology: old causal-sounding labels must not appear in Figure 4 labels
fig4_labels = [
    axB.get_xlabel(), axB.get_title(loc="left"),
    axC2.get_title(loc="left"), "76.1-fold skew-sensitivity band",
]
for lbl in fig4_labels:
    low = lbl.lower()
    for banned in ["excess", "detection gap", "decision band"]:
        ck(banned not in low, f"Figure 4 label free of '{banned}': {lbl}")
ck("skew-sensitivity" in axC2.get_title(loc="left").lower(), "Figure 4 C2 uses skew-sensitivity band")
ck("event difference" in axB.get_xlabel().lower(), "Figure 4 B uses event difference")

# Figure 4 differs from v3.2 set (labels changed -> new bytes)
v32 = BASE / "figures_buildings_v3.2"
for ext in ("png", "tif"):
    if (v32 / f"Figure4.{ext}").exists():
        ck(sha256(OUT / f"Figure4.{ext}") != sha256(v32 / f"Figure4.{ext}"),
           f"Figure4.{ext} regenerated vs v3.2")
for n in (1, 2, 3):
    for ext in ("png", "tif"):
        if (v32 / f"Figure{n}.{ext}").exists():
            ck(sha256(OUT / f"Figure{n}.{ext}") == sha256(v32 / f"Figure{n}.{ext}"),
               f"Figure{n}.{ext} unchanged vs v3.2")

# TIFF/PNG checks for all four
meta = {}
for n in (1, 2, 3, 4):
    pngp, tifp = OUT / f"Figure{n}.png", OUT / f"Figure{n}.tif"
    im_p = Image.open(pngp)
    im_t = Image.open(tifp)
    d_p = im_p.info.get("dpi")
    d_t = im_t.info.get("dpi")
    ck(im_p.size == im_t.size, f"Figure{n} png/tif same size")
    ck(abs(d_p[0] - 600) < 0.05 and abs(d_p[1] - 600) < 0.05, f"Figure{n} png 600 dpi")
    ck(abs(d_t[0] - 600) < 0.05 and abs(d_t[1] - 600) < 0.05, f"Figure{n} tif 600 dpi")
    ck(im_t.mode == "RGB", f"Figure{n} tif RGB")
    ck(im_t.info.get("compression") == "tiff_lzw", f"Figure{n} tif LZW")
    meta[f"Figure{n}"] = {
        "size": list(im_t.size),
        "png_sha256": sha256(pngp), "png_bytes": pngp.stat().st_size,
        "tif_sha256": sha256(tifp), "tif_bytes": tifp.stat().st_size,
        "csv_sha256": sha256(OUT / f"Figure{n}_source.csv"),
    }

result = {
    "task": "R-08 Buildings v3.3 figures",
    "manuscript_sha256": MD_SHA,
    "decision_data_sha256": sha256(UPG / "upgrade_v3_decision_data.json"),
    "script_sha256": sha256(Path(__file__)),
    "n_checks": len(CHECKS),
    "failed": 0,
    "figures": meta,
    "figure_captions": {
        "Figure1-3": "reused from figures_fire_v1; captions identical in v3.3",
        "Figure4": cap4[0],
    },
}
(OUT / "verify_figures_buildings_v3_3.json").write_text(
    json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n")
ck(sha256(MD) == MD_SHA, "manuscript unchanged after build")
print(json.dumps({"checks": len(CHECKS), "failed": 0, "out": str(OUT),
                  "figure4_png": meta["Figure4"]["size"]}, ensure_ascii=False))
