# nfirs-construction-fires

Construction-phase building fires in the United States, 2019-2025: applicable-denominator counts, a measurement-validity audit of NFIRS building status, and comparison with buildings in normal use.

- Manuscript version: v2 for MDPI *Fire* (Article), 314 lines, 52,021 bytes, SHA-256 e07e7d3884b2c2f55cbab543a96129c6d3386a7e11641f439d8ffb5acd52c8db. Fire submission typesetting: `Manuscript_fire_v2_Fire_submission.docx` (756,248 bytes, SHA-256 32376d06c2ef26e768875ea476a8b6d0cfa91463f9a91e2e5ede9ea1995a7d94) and `.pdf` (14 pages, 544,992 bytes, SHA-256 50caddeae60a343f7b1a68482466f85361e260ff7c6a28fc0038d082a48ea166).
- Author: Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. Email: 16263597@cumt.edu.cn. ORCID: 0009-0002-9609-2968.

## What this repository contains

This is a reproducibility archive for a descriptive secondary analysis of the US Fire Administration NFIRS Public Data Release Lite for calendar years 2019-2025, accessed through the published ArcGIS feature services. It contains the v2 manuscript, the STROBE checklist, numeric traceability documents, revision notes, the innovation assessment, target-journal and scope material, journal self-citation verification, the external NFPA/USFA reconciliation, the Gate B adversarial review records v1 and v2, the Fire submission typesetting files and Gate A and Gate C records, aggregate derived tables, analysis scripts, results, and the 600 dpi figures with their source CSVs. The raw NFIRS incident-level records (about 3.26 million structure-fire records; the 12,912-record union extract is 2.5 MB) are not redistributed here; they are publicly available from the USFA NFIRS Public Data Release Lite and can be re-queried with the scripts in `scripts/`.

| Path | Contents |
|---|---|
| `manuscript/` | Manuscript v2, STROBE checklist v2 (Reported 29, Partial 1, N/A 4; 29/30 = 96.67%), numeric traceability v2, revision notes v2, innovation assessment, target-journal recommendation and scope alignment, Fire journal self-citation verification, external NFPA/USFA reconciliation, Gate B adversarial review records v1 and v2 (four vendors each, v2 P0 cleared), Fire submission typesetting DOCX and PDF (14 pages), typesetting verification record, Gate A page-by-page record, Gate C text-gate record, quality gate report |
| `data/` | Aggregate derived tables: `upgrade_stats.json`, `denominator_breakdown.json`, `v2_sensitivity.json`, `external_reconciliation.json`, `reconcile_counts.json`, `aux_counts.json`, `revision_data.json`, `uc981_aggregate.json`, figure source CSVs, figure captions and source manifest |
| `results/` | `check_numbers_fire_v2.json` (179 assertions passed, 0 failed) with `check_numbers_fire_v2_out.txt`, `verify_manuscript_fire_v2.json` (173 checks passed), `verify_strobe_v2.json` (66 anchors passed), `manuscript_fire_v2_meta.json`, `verify_fire_submission_submission.json` (typeset DOCX/PDF consistency, 14 pages, 0 overflow), `gate_text_fire_v2_submission.txt` (FAIL 0 / WARN 0) |
| `figures/` | Figure 1-3 at 600 dpi PNG and RGB LZW TIFF |
| `scripts/` | Denominator breakdown query, 2025-exclusion sensitivity models, manuscript builder, numeric and structural verification, STROBE generator and anchor verifier, figure generation, upgrade statistics and external reconciliation scripts, Fire submission DOCX builder, PDF conversion and layout verification scripts |
| `docs/` | `data_manifest.md` with bytes and SHA-256 of every file in this repository |

## Key results (NFIRS 2019-2025)

- Raw building-status coverage of all structure-fire records (types 110-118, n = 3,260,908) was 33.2% (1,081,478). On the applicable denominator of building fires filed by the reporting department (type 111, AID codes 1, 2 or N; n = 963,329), building status was recorded for 99.99% (963,232; 97 missing).
- Denominator decomposition: 1,075,311 structure-fire records lie outside the applicable denominator, comprising 968,782 type 111 records filed by assisting departments (AID 3-5), 104,527 type 112 and 2,002 type 110 records. Building status was recorded for 25,423 of the 968,782 aid-given type 111 records (2.6%), 37,399 of the 104,527 type 112 records (35.8%), 187 of the 2,002 type 110 records (9.3%) and 55,237 of the 1,222,268 confined fires (4.5%).
- Construction-phase building fires (building status = 1): 12,758, 1.32% of applicable building fires (95% CI 1.30% to 1.35%); annual counts 2,045, 1,700, 1,589, 1,886, 2,095, 1,887 and 1,556 for 2019-2025.
- Property-use code 981 (construction site) flagged only 482 applicable fires, 3.8% of the 12,758 status-counted fires; 328 fires carried both definitions, 154 code 981 only, union 12,912 (1.34%, +1.21%).
- Compared with buildings in normal use (n = 803,863), construction-phase fires spread beyond the room of origin more often (54.7% vs 46.3%; difference 8.40 percentage points, 95% CI 7.53 to 9.27) and less often had a detector present (28.6% vs 46.8%; -18.11 points, 95% CI -18.90 to -17.31). Absence of automatic extinguishing systems was similarly common (81.0% vs 81.7%).
- Loss: US$1.81 billion, 2.93% of applicable building-fire loss; mean per fire US$141,540 (bootstrap 95% CI 106,772 to 187,400), 2.2 times the mean for all applicable building fires; median US$2,000, 99% winsorized mean US$66,688. Loss translations (US$967.7 million over seven years, 366.9 and 153.1 fires per year) are illustrative arithmetic only.
- Trends: no statistically significant monotone trend was detected in the annual share. Count models were dominated by overdispersion (Pearson dispersion 28.63). Excluding 2025 reversed the sign of the Poisson count estimate (+1.07% per year, 95% CI -0.03% to 2.17%, p = 0.056, dispersion 24.63); negative binomial +1.03% (p = 0.646); log-linear OLS +1.14% (p = 0.705); share model +0.90% (p = 0.098, dispersion 2.09). Excluding both 2020 and 2025 gave count +0.16% (p = 0.787) and share +1.14% (p = 0.053).
- External reconciliation: NFPA 2017-2021 construction-phase estimate 4,440 per year (3,070 non-confined, 1,370 confined). Applying the 2024 scaling factors 1.461 to 1.543 illustratively to the 2019-2021 recorded average gives 2,597 to 2,744 per year, 11% to 15% below the 3,070 non-confined component; the residual of 326 to 473 per year is consistent with time-window and type-boundary mismatch, while survey sampling error (about 2%) is too small to explain it.

## Reproduce

1. Query the NFIRS Public Data Release Lite feature services (URLs in `scripts/q_uc981.py`, `scripts/q_denominator_breakdown.py` and `scripts/q_aux_counts.py`; 2019-2025).
2. Run `scripts/compute_upgrade_stats.py` for the main statistics, `scripts/q_denominator_breakdown.py` for the denominator decomposition and `scripts/compute_v2_sensitivity.py` for the 2025-exclusion models.
3. Run `scripts/make_figures_fire_v1.py` for Figure 1-3, then `scripts/build_manuscript_fire_v2.py` for the v2 manuscript.
4. Run `scripts/check_numbers_fire_v2.py` (179 assertions), `scripts/verify_manuscript_fire_v2.py` (173 checks) and `scripts/verify_strobe_v2.py` (66 anchors).
5. Run `scripts/build_fire_submission_docx.py` for the Fire submission DOCX, export the PDF with Microsoft Word via `scripts/convert_fire_submission_pdf.py`, and run `scripts/verify_fire_submission.py` for the 14-page layout verification.

Scripts use the local Windows absolute paths of the author's working copy; adjust the `ROOT` and `_src` paths at the top of each script when running elsewhere. Analysis was performed in Python 3.14 with NumPy, SciPy, statsmodels, matplotlib and Pillow.

## Limitations

Descriptive secondary analysis of administrative records. Counts are record-level counts of reporting departments, not national estimates. Incident type, occupancy mix, building size and reporting practice are not adjusted. Building status at the time of the incident does not separate major renovation (code 4). Loss amounts are nominal US dollars. The seven-year annual series is short and the count trend changed sign when 2025 was excluded. Property-use code 981 was audited against the NFIRS Complete Reference Guide; local coding deviations cannot be ruled out. No causal claims are made.
