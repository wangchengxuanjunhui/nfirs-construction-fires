# -*- coding: utf-8 -*-
"""Deterministic anchor check: STROBE_checklist_fire_v2.md line references point
to the claimed statements in Manuscript_fire_v2.md."""
import json
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\Fire Safety Journal-施工期火灾大修")
lines = (ROOT / "Manuscript_fire_v2.md").read_text(encoding="utf-8").splitlines()
stro = (ROOT / "STROBE_checklist_fire_v2.md").read_text(encoding="utf-8")

anchors = {
    1: "Construction-Phase Building Fires",
    17: "Building status (STRUC_STAT)",
    23: "Fire safety engineering is applied",
    25: "The main obstacle is data",
    27: "That reading conflicts",
    29: "The present paper tests both points",
    35: "The analysis uses the US Fire Administration",
    39: "Three groups of records were separated",
    41: "A building fire is incident type 111",
    45: "Building status was coded 1",
    47: "Property-use code 981 is labeled",
    51: "Fire spread is coded 1",
    55: "Counts were obtained by group-by queries",
    57: "The analysis is a descriptive secondary analysis",
    63: "Across 2019–2025 there were 3,260,908",
    65: "The 1,075,311 structure-fire records outside the applicable denominator",
    69: "On the applicable denominator, 12,758 building fires",
    71: "Annual counts in the Poisson model fell",
    75: "Among the 963,329 applicable building fires, 482",
    77: "Among the 12,758 building fires with building status = 1",
    79: "Across all 3,260,908 structure-fire records, 1,740",
    83: "Table 5 compares construction-phase building fires",
    85: "Detectors were recorded as present",
    87: "Automatic extinguishing systems were recorded as absent",
    91: "Construction-phase fires accounted for US$1.81 billion",
    93: "The loss distribution was highly skewed",
    95: "As illustrative arithmetic",
    99: "Five alternative specifications",
    105: "The central result is that building status",
    109: "The audit of property-use code 981",
    113: "On the applicable denominator, about 1,800",
    115: "The remaining difference is a matter of scale",
    117: "Two caveats follow",
    121: "At the incident level",
    123: "The pattern is consistent with the design premise",
    127: "Mean loss per construction-phase fire was 2.2 times",
    137: "Several limits apply",
    141: "Raw missingness of NFIRS building status",
    149: "| 2019 | 489,562",
    156: "| Total | 3,260,908",
    179: "| Poisson | Annual count | −1.14",
    184: "| Poisson with offset, 2020 excluded",
    185: "| Poisson, 2025 excluded",
    190: "| Poisson with offset, 2020 and 2025 excluded",
    192: "The share model uses log(applicable building fires) as an offset",
    194: "**Table 4.**",
    207: "**Table 5.**",
    217: "| Spread beyond room of origin (codes 3–5)",
    228: "| Mean loss per fire, US$ | 141,540",
    231: "Percentages include all records with the relevant status",
    233: "**Table 6.**",
    246: "National estimates are from NFPA Fire Loss",
    250: "**Figure 1.**",
    252: "**Figure 2.**",
    254: "**Figure 3.**",
    262: "Chengxuan Wang: conceptualization",
    266: "This research received no external funding",
    270: "Not applicable. The study analysed publicly available",
    274: "Not applicable.",
    278: "https://github.com/wangchengxuanjunhui/nfirs-construction-fires",
    282: "The author declares no conflicts of interest",
    286: "An AI-based assistant was used",
    288: "## References",
    290: "1. Sun, Q.",
    294: "5. US Fire Administration. National Fire Incident Reporting System: Public Data",
    314: "25. Jiao, J.",
}
bad = []
for ln, frag in anchors.items():
    if frag not in lines[ln - 1]:
        bad.append((ln, frag, lines[ln - 1][:80]))
# checklist facts
facts = [
    "Manuscript_fire_v2.md",
    "314 lines, 52,021 bytes",
    "e07e7d3884b2c2f55cbab543a96129c6d3386a7e11641f439d8ffb5acd52c8db",
    "Reported | 29 | 96.67%",
    "Partial | 1 | 3.33%",
    "29/30 = 96.67%",
    "200 words",
    "Table 3 L179–L192",
    "L63, L65",
]
for f in facts:
    if f not in stro:
        bad.append(("strobe", f, ""))
out = {"anchors": len(anchors), "failed": bad, "ok": not bad}
(Path(__file__).parent / "verify_strobe_v2.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("anchors:", len(anchors), "failed:", len(bad))
for b in bad:
    print("FAIL", b)
raise SystemExit(1 if bad else 0)
