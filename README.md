# nfirs-construction-fires

Reproducibility archive for: Construction-Phase Building Fires in the United States, 2019–2025: Applicable-Denominator Counts, NFIRS Building-Status Validity, and Decision Benchmarks for Construction Fire Safety (Buildings v3.3, MDPI Buildings).

- Manuscript version: v3.3 for MDPI Buildings (Article), 368 lines, 67,641 bytes, SHA-256 17e9a60ed143ac2ed0c99bfa71fd6351e1370c8445acdde248a468b74a334ca8.
- Author: Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. Email: 16263597@cumt.edu.cn.
- Status: v3.3 submission-ready manuscript after gate B v3.2 three-vendor re-review (P0 = 0) and v3.3 minor revision; archived manuscript files are the v3.3 submission DOCX/PDF in manuscript/.

## What this repository contains

| Path | Contents |
|---|---|
| `manuscript/` | Manuscript v3.3 (Markdown source, submission DOCX and PDF), STROBE checklist v3.3, numeric traceability note, revision notes, gate B record, argument-chain self-check, AI-use record, innovation assessment, target-journal comparison, pre-submission checklist, upgrade plan, gate A/B/C records |
| `data/` | Derived tables and figure source data, including `upgrade_v3_decision_data.json`, `upgrade_stats.json`, `external_reconciliation.json`, `denominator_breakdown.json`, `v2_sensitivity.json`, `revision_data.json`, `aux_counts.json`, figure source CSVs and captions |
| `results/` | Numeric traceability check output for v3.3 and structural / STROBE / gate C verification records |
| `figures/` | Figure 1–4 at 600 dpi PNG and RGB LZW TIFF |
| `scripts/` | Data queries, denominator decomposition, v3 decision data, manuscript builder, submission builder and verification scripts |
| `docs/` | `data_manifest.md` with bytes and SHA-256 of every staged file |

## Highlights (from manuscript)

- Building-status missingness tracks record type, not reporting
- Applicable building fires show 99.99% building-status completeness
- 12,758 construction-phase building fires occurred in 2019–2025 (1,822.6 per year)
- Raw structure-fire denominators understate share 3.385-fold; code 981 misses 97.4%
- Detector absence and spread exceed normal use by 20.13 and 8.40 points

## Reproduce

1. Query the NFIRS Public Data Release Lite feature services with the query scripts in `scripts/`.
2. Run `scripts/compute_upgrade_stats.py`, the denominator query and the external reconciliation scripts.
3. Run `scripts/compute_upgrade_v3_decision_data.py`, `scripts/make_figures_buildings_v3_3.py`, `scripts/build_manuscript_v3.py`, `scripts/build_en_v3_3_buildings.py` and `scripts/build_strobe_v3_3_buildings.py`.
4. Run the numeric and structural verification scripts (`check_numbers_en_v3.3_Buildings.py`, `verify_manuscript_v3_3.py`, `verify_strobe_v3_3_buildings.py`).
5. Build the submission DOCX/PDF with `build_buildings_submission_docx_v3_3.py` and `convert_verify_buildings_submission_v3_3.py`.

Scripts use the authors' local Windows absolute paths; adjust the `ROOT` and `_src` constants at the top of each script when running elsewhere.

## Data source and limitations

NFIRS Public Data Release Lite (US Fire Administration), calendar years 2019–2025. Descriptive secondary analysis of administrative records; counts are record-level counts of reporting departments, not national estimates. See the manuscript section on limitations for scope and interpretation boundaries.
