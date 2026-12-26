# -*- coding: utf-8 -*-
"""Patch STROBE_checklist_fire_v2.md content notes for the v2 manuscript."""
from pathlib import Path

p = Path(r"C:\Users\ThinkBook\Desktop\Fire Safety Journal-施工期火灾大修\STROBE_checklist_fire_v2.md")
t = p.read_text(encoding="utf-8")

REPL = [
    ("Manuscript_fire_v1.md` (306 lines, 46,556 bytes, SHA-256 43725514c954a356cc525e191944a53ea6dc1a3b912f510cf557720608f8ae55; English submission draft v1",
     "Manuscript_fire_v2.md` (314 lines, 52,021 bytes, SHA-256 e07e7d3884b2c2f55cbab543a96129c6d3386a7e11641f439d8ffb5acd52c8db; English submission draft v2"),
    ("The single Partial item is 13c (flow diagram): Section 2.2 L39–L41, Section 3.1 L63 and Tables 1 and 4 give the stage counts and exclusion rules in text and tables, but no record-flow diagram or flow table is provided. Figure 1 shows coverage and annual counts, not a record flow. Recommended optional addition for v2: a supplementary record-flow table or diagram.",
     "The single Partial item is 13c (flow diagram): Section 2.2 L39–L41, Section 3.1 L63 and L65 and Tables 1 and 4 give the stage counts and exclusion rules in text and tables, but no record-flow diagram or flow table is provided. Figure 1 shows coverage and annual counts, not a record flow. v2 adds the record-type decomposition in Section 3.1 L65 and the Table 1 note; an optional supplement would add a record-flow table or diagram."),
    ("Single-paragraph abstract of 190 words. Covers data (3,260,908 structure-fire records), applicable denominator (963,329), building-status completeness (99.99%), construction-phase count (12,758, 1.32%, 95% CI 1.30–1.35), code 981 audit (482, 3.8%), spread (54.7% vs 46.3%, difference 8.40 points, 95% CI 7.53–9.27), detector present (28.6% vs 46.8%, −18.11 points, 95% CI −18.90 to −17.31), automatic extinguishing absence (81.0% vs 81.7%), mean loss (US$141,540, bootstrap 95% CI 106,772–187,400, median US$2,000) and no consistent annual trend.",
     "Single-paragraph abstract of 200 words. Covers data (3,260,908 records), applicable denominator (963,329), building-status completeness (99.99% against 2.6% to 35.8% in the record groups outside the denominator), construction-phase count (12,758, 1.32%, 95% CI 1.30–1.35), code 981 audit (482, 3.8%), spread (54.7% vs 46.3%, difference 8.40 points, 95% CI 7.53–9.27), detector present (28.6% vs 46.8%, −18.11 points, 95% CI −18.90 to −17.31), automatic extinguishing absence (81.0% vs 81.7%), mean loss (US$141,540, bootstrap 95% CI 106,772–187,400, 2.2 times the mean for all applicable building fires, median US$2,000, 99% winsorized mean US$66,688) and no significant monotone trend in the annual share."),
    ("sensitivity analyses cover the union with code 981, the 2024-only comparison, any-department status and the 2020 exclusion (L55, L99);",
     "sensitivity analyses cover the union with code 981, the 2024-only comparison, any-department status, the 2020 exclusion, the 2025 exclusion and the 2020+2025 exclusion (L55, L99, Table 3);"),
    ("sensitivity analyses excluding 2020, using the union with code 981 and using building fires with a status entry filed by any department (L55). No confounding adjustment is made and the design is descriptive (L57).",
     "sensitivity analyses excluding 2020, excluding 2025 and excluding both years, using the union with code 981 and using building fires with a status entry filed by any department (L55); Poisson p values are reported with dispersion diagnostics and inference draws on the negative binomial and log-linear models (Table 3 note L192). No confounding adjustment is made and the design is descriptive (L57)."),
    ("(iv) count and share models excluding 2020 (L55, L71). The union bootstrap uses seed 20261227 (L55).",
     "(iv) count and share models excluding 2020 (L55, L71); (v) count and share models excluding 2025 and excluding 2020 and 2025 (L55, L71, Table 3 L179–L192). The union bootstrap uses seed 20261227 (L55)."),
    ("Annual counts in Table 1 L149–L156.",
     "Annual counts in Table 1 L149–L156. Outside the applicable denominator, 1,075,311 records comprise 968,782 type 111 records filed by assisting departments (AID 3–5), 104,527 type 112 and 2,002 type 110, leaving 118,246 building-status entries outside the applicable denominator (L65)."),
    ("Building-status missing records are counted (97, L63). Sensitivity sets add 320 fires (+2.5%)",
     "Building-status missing records are counted (97, L63). Within the non-applicable record groups, building status is recorded for 25,423 of 968,782 aid-given type 111 records (2.6%), 37,399 of 104,527 type 112 records (35.8%), 187 of 2,002 type 110 records (9.3%) and 55,237 of 1,222,268 confined fires (4.5%) (L65). Sensitivity sets add 320 fires (+2.5%)"),
    ("| 13c | Consider use of a flow diagram | Methods 2.2 L39–L41; Results 3.1 L63; Tables 1 and 4 | Partial | Stage counts and exclusion rules are fully given in the text and in Tables 1 and 4, but no record-flow diagram or supplementary flow table is provided. Figure 1 shows coverage and annual counts rather than a flow diagram. Recommended optional addition for v2: a supplementary record-flow table or diagram closing the chain",
     "| 13c | Consider use of a flow diagram | Methods 2.2 L39–L41; Results 3.1 L63, L65; Tables 1 and 4 | Partial | Stage counts and exclusion rules are fully given in the text and in Tables 1 and 4, including the record-type decomposition at L65 and in the Table 1 note, but no record-flow diagram or supplementary flow table is provided. Figure 1 shows coverage and annual counts rather than a flow diagram. An optional supplement would close the chain"),
    ("No relative risks are estimated. Absolute differences are reported in percentage points and translated to annual counts and excess loss: detector absence difference +20.13 points × mean annual count 1,822.6 = 366.9 fires per year; spread difference +8.40 points × 1,822.6 = 153.1 fires per year; mean loss difference US$75,849 × 12,758 = US$967.7 million over seven years (US$138.2 million per year), explicitly labelled associational and sensitive to extreme values (L95).",
     "No relative risks are estimated. Absolute differences are reported in percentage points and translated only as illustrative arithmetic: detector absence difference +20.13 points × mean annual count 1,822.6 = 366.9 fires per year; spread difference +8.40 points × 1,822.6 = 153.1 fires per year; mean loss difference US$75,849 × 12,758 = US$967.7 million over seven years (US$138.2 million per year), explicitly labelled illustrative arithmetic rather than an estimate of excess or avoidable loss (L95)."),
    ("2020-excluded count and share models (L71); union sensitivity outcomes and mean loss (L79, L99);",
     "2020-excluded, 2025-excluded and 2020+2025-excluded count and share models (L71, L99, Table 3 L179–L192); union sensitivity outcomes and mean loss (L79, L99);"),
    ("one national system and seven years with descriptive comparisons and a single-year check; local coding deviations",
     "one national system and seven years with descriptive comparisons and a single-year check; the seven-year series is short and the count trend changed sign when 2025 was excluded, so trend conclusions are limited to the absence of a robust monotone trend; building size and detailed occupancy strata are not available; local coding deviations"),
    ("the raw gap is a denominator artefact of record-type rules rather than selective reporting (L105);",
     "the raw gap is a denominator property explained by record-type composition rather than selective reporting (L105);"),
    ("reconciliation residuals of 326 to 473 fires per year are within the range plausibly explained by time windows, type boundary and survey error (L115);",
     "reconciliation residuals of 326 to 473 fires per year are consistent with time-window and type-boundary mismatch, while survey sampling error is too small to explain them (L115);"),
    ("loss mean is dominated by rare large fires and is reported with median and winsorized mean (L127); no causal language.",
     "loss mean is dominated by rare large fires and is reported with median and winsorized mean, and the loss translation is illustrative arithmetic only (L95, L127); no causal language."),
    ("Data availability names the public source and states that derived tables, scripts and figure data will be deposited in a public repository upon acceptance (L278).",
     "Data availability names the public source and the public repository at https://github.com/wangchengxuanjunhui/nfirs-construction-fires for scripts, derived tables, figure data and manuscript files (L278)."),
    ("- **13c (flow diagram)**: Section 2.2 L39–L41, Section 3.1 L63 and Tables 1 and 4 give the full chain of counts and exclusion rules, but the manuscript contains no record-flow figure or supplementary flow table.",
     "- **13c (flow diagram)**: Section 2.2 L39–L41, Section 3.1 L63 and L65 and Tables 1 and 4 give the full chain of counts and exclusion rules, but the manuscript contains no record-flow figure or supplementary flow table."),
    ("the code 981 branch adds 482 code 981, 328 both, 154 code 981 only and 12,912 union. Reported coverage would then be 30/30 = 100%.",
     "the non-applicable remainder is decomposed at L65 into 968,782 aid-given type 111, 104,527 type 112 and 2,002 type 110 records (sum 1,075,311); the code 981 branch adds 482 code 981, 328 both, 154 code 981 only and 12,912 union. Reported coverage would then be 30/30 = 100%."),
    ("Item 16c is met by converting absolute differences to annual counts and excess loss as associational magnitudes (L95).",
     "Item 16c is met by converting absolute differences to annual counts and a loss total as illustrative arithmetic (L95)."),
    ("An optional wording improvement for v2 is to add the phrase descriptive secondary analysis to Abstract L17.",
     "The abstract does not repeat the design label, which remains an optional wording improvement."),
]

miss = []
for old, new in REPL:
    if old not in t:
        miss.append(old[:80])
    else:
        t = t.replace(old, new, 1)
p.write_text(t, encoding="utf-8", newline="\n")
print("applied", len(REPL) - len(miss), "of", len(REPL), "missing:", miss)
