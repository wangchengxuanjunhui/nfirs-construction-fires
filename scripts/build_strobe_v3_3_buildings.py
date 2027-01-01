# -*- coding: utf-8 -*-
"""Build STROBE_checklist_en_v3.3_Buildings.md (R-08 step 3, Buildings v3.3).

Maps the 34 STROBE sub-items (22 items) to line anchors in
Manuscript_en_v3.3_Buildings.md. Every anchor is verified against the actual
line text before the checklist is written (read-only on the manuscript).
"""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
MAT = Path(r"C:\Users\ThinkBook\Desktop\Fire Safety Journal-施工期火灾大修")
OUT = ROOT / r"_src\nfirs_rev\buildings_upgrade"
NAME = "STROBE_checklist_en_v3.3_Buildings.md"

md_path = MAT / "Manuscript_en_v3.3_Buildings.md"
raw = md_path.read_bytes()
md = raw.decode("utf-8")
lines = md.splitlines()
sha = hashlib.sha256(raw).hexdigest()
assert md_path.read_bytes() == (OUT / "Manuscript_en_v3.3_Buildings.md").read_bytes(), "two copies differ"

# manuscript facts
m_abs = re.search(r"## Abstract\n\n(.*?)\n\n\*\*Keywords", md, re.S)
assert m_abs, "abstract not found"
abs_words = len(m_abs.group(1).split())
ref_lines = [ln for ln in lines[338:] if re.match(r"^\d+\. ", ln)]
assert abs_words == 170, abs_words
assert len(ref_lines) == 29, len(ref_lines)
assert len(lines) == 368, len(lines)
assert sha == "17e9a60ed143ac2ed0c99bfa71fd6351e1370c8445acdde248a468b74a334ca8", sha

# (item, STROBE requirement short, location text, status, note, anchors[(line, snippet)])
ROWS = [
    ("1a", "Title or abstract names the study design with a commonly used term",
     "Title L1; Abstract L17; Methods 2.5 L57", "Reported",
     "Title L1 names applicable-denominator counts, an NFIRS building-status validity audit and decision benchmarks for construction fire safety; Abstract L17 presents the audit on the applicable denominator; Methods 2.5 L57 states the design as a descriptive secondary analysis of administrative records.",
     [(1, "Construction-Phase Building Fires in the United States"), (17, "Building status (STRUC_STAT)"), (57, "descriptive secondary analysis of administrative records")]),
    ("1b", "Abstract gives an informative and balanced summary of what was done and found",
     "Abstract L17", "Reported",
     "Single-paragraph abstract of 170 words. Covers data (3,260,908 structure-fire records), applicable denominator (963,329), building-status completeness (99.99% against 2.6% to 35.8% in excluded groups), construction-phase count (12,758; 1.32%, 95% CI 1.30-1.35%; 1,822.6 per year), raw-denominator understatement (3.385-fold), code 981 audit (482 flagged, 3.8%; 12,430 missed, 97.4%), detector absence (+20.13 points) and spread (+8.40 points) differences (366.9 and 153.1 event differences per year), external coverage (57.9% to 69.7% of NFPA estimates) and the floor reading.",
     [(17, "Recorded counts form a floor for national burden"), (17, "99.99%"), (17, "3.385-fold")]),
    ("2", "Explain the scientific background and rationale",
     "Introduction L23-L29", "Reported",
     "Design assumptions do not hold during construction (L23); construction-site studies identify electrical faults, hot work and combustible storage (L23); NFIRS has no separate construction module (L25); raw one-third coverage has been read as reporting incompleteness (L25); that reading conflicts with NFIRS module rules and the code 981 definition (L27); three gaps and objectives follow (L29).",
     [(23, "Fire safety engineering is applied to a building"), (25, "The main obstacle is data"), (27, "That reading conflicts with the system's own rules"), (29, "Three gaps remain")]),
    ("3", "State specific objectives, including prespecified hypotheses",
     "Introduction L29; Methods 2.6 L61, L67", "Reported",
     "Three questions: (i) the applicable denominator for building status and the construction-phase count it yields; (ii) how far naive benchmark choices bias count and share; (iii) decision quantities and external coverage bounds following from the recorded data (L29). Four contributions are stated (L29). Benchmark definitions and outcome measures were fixed before manuscript drafting and not substituted after results were inspected (L67). The analysis is descriptive with no directional hypothesis.",
     [(29, "This study addresses three questions"), (61, "defined before manuscript drafting"), (67, "benchmark definitions and outcome measures were fixed before manuscript drafting")]),
    ("4", "Present key elements of study design early",
     "Abstract L17; Methods 2.1-2.6 L33-L67", "Reported",
     "Descriptive secondary analysis of NFIRS Public Data Release Lite 2019-2025. Unit is the structure-fire record (types 110-118, n = 3,260,908); applicable denominator is type 111 building fires filed by the reporting department (AID 1, 2 or N, n = 963,329); comparison group is building status = 2 (n = 803,863); counts are record-level, not national estimates (L35, L41, L57).",
     [(17, "Using NFIRS Public Data Release Lite records"), (35, "The unit of analysis is the structure-fire record"), (41, "The applicable denominator is the set of building fires")]),
    ("5", "Describe setting, locations and relevant dates",
     "Methods 2.1 L35; Introduction L29; Discussion 4.4 L145; Reference [8] L347", "Reported",
     "US national NFIRS Public Data Release Lite, calendar years 2019-2025, accessed through the published ArcGIS feature services (L35); 2019-2025 is the final window before reporting moved to NERIS in January 2026 (L29, L145); source URL and access date 26 December 2026 in [8] L347.",
     [(35, "calendar years 2019–2025"), (29, "NERIS"), (347, "National Fire Incident Reporting System: Public Data Release")]),
    ("6a", "Eligibility criteria, sources and methods of selection",
     "Methods 2.1-2.2 L35-L41; 2.3 L45-L47; Results 3.1 L73, L75; Table 1 note L182", "Reported",
     "Structure-fire records are all records with incident type beginning 11 (types 110-118, n = 3,260,908) (L35). Confined fires (types 113-118) and aid-given records (AID 3-5) are excluded from the applicable denominator because they do not take the Structure Fire Module (L39). Building fire is type 111; applicable denominator is type 111 with AID 1, 2 or N filed by the reporting department (n = 963,329) (L41, L73). Comparison group is building status = 2 (n = 803,863) (L45, L99). Outside the applicable denominator are 2,297,579 structure-fire records: 1,222,268 confined fires (types 113-118) and 1,075,311 non-confined records comprising 968,782 aid-given type 111, 104,527 type 112 and 2,002 type 110 (L75, Table 1 note L182).",
     [(35, "incident type begins with 11"), (39, "Confined fires are incident types 113–118"), (41, "incident type 111 with AID codes 1, 2 or N"), (73, "Among the 963,329 building fires"), (182, "the 2,297,579 structure-fire records")]),
    ("6b", "Give matching criteria and numbers of matched participants",
     "-", "N/A",
     "No matched case-control or cohort design. Construction-phase and normal-use groups are defined by STRUC_STAT and compared without individual matching.",
     []),
    ("7", "Clearly define outcomes, exposures, predictors, confounders and effect modifiers",
     "Methods 2.1 L35; 2.3 L45-L47; 2.4 L51; 2.5 L57; 2.6 L61-L67", "Reported",
     "Fields listed at L35: INC_TYPE, AID, STRUC_STAT, PROP_USE, FIRE_SPRD, AES_PRES, DETECTOR, PROP_LOSS and CONT_LOSS. Building-status codes 1-7, 0 and U at L45; code 981 definition and cross-tabulation at L47; fire-spread codes 1-5 with spread beyond room defined as codes 3-5 at L51; automatic extinguishing system codes present, partial, none, undetermined and detector codes present, none, undetermined at L51; property loss as PROP_LOSS plus CONT_LOSS in nominal US dollars with quartiles, 95th and 99th percentiles, maximum, top 1%/0.1% shares and 99% winsorized mean at L51. Naive benchmarks and decision-quantity definitions at L61-L67. No confounder adjustment and no causal interpretation (L57).",
     [(35, "Fields used are incident type"), (45, "Building status was coded 1 for under construction"), (47, "Property-use code 981 is labeled Construction site"), (51, "Fire spread is coded 1"), (63, "Decision quantities translate observed group differences")]),
    ("8", "Data sources and details of measurement for each variable; comparability",
     "Methods 2.1 L35; 2.3 L45-L47; 2.4 L51; Table 3 note L213; Reference [16] L355", "Reported",
     "One national system with the same definitions applied in every year (L35); source is the NFIRS Public Data Release Lite through ArcGIS feature services; fields and code definitions given at L35, L45, L47 and L51; code 981 and building-status rules cited to the NFIRS Complete Reference Guide [16] (L27, L47, L355); the same definitions and denominator rules were applied to both comparison groups (L45, L51).",
     [(35, "same definitions were applied in every year"), (47, "NFIRS Complete Reference Guide (2015)"), (355, "Complete Reference Guide")]),
    ("9", "Describe any efforts to address potential sources of bias",
     "Methods 2.2 L39-L41; 2.3 L45; 2.5 L55-L57; 2.6 L67; Results 3.8 L121; Discussion 4.7 L161", "Reported",
     "Denominator separation removes structural missingness from confined and aid-given records (L39-L41); undetermined and other status codes remain in the denominator so records are not dropped (L45); all records for 2019-2025 are used, not a sample (L35); sensitivity analyses cover the union with code 981, the 2024-only comparison, any-department status, exclusion of 2020, exclusion of 2025, exclusion of both, and expansion to type 112 status = 1 (L55, L95, L121, Table 7); the USFA caveat that raw NFIRS counts are not national estimates is stated (L35, L117); the analysis is descriptive with no causal claims (L57, L161).",
     [(39, "These records take the Basic Module only"), (45, "Percentages for each outcome include undetermined"), (55, "Sensitivity analyses repeated the count and share models"), (121, "Six alternative specifications"), (161, "Several limits apply")]),
    ("10", "Explain how the study size was arrived at",
     "Methods 2.1-2.2 L35-L41; Results 3.1 L73; Table 1 L171-L180", "Reported",
     "No prior sample-size or power calculation. The analysis uses all NFIRS Public Data Release Lite records for 2019-2025: 3,260,908 structure-fire records, 963,329 applicable building fires, 12,758 construction-phase building fires and 803,863 normal-use building fires (L35, L73). Size is determined by the census of available administrative records; record-type exclusions are defined at L39-L41.",
     [(35, "totaling 3,260,908 records"), (41, "The applicable denominator is the set of building fires"), (73, "Across 2019–2025 there were 3,260,908 structure-fire records")]),
    ("11", "Explain how quantitative variables were handled and why groupings were chosen",
     "Methods 2.3 L45; 2.4 L51; 2.5 L55; 2.6 L61-L67", "Reported",
     "Counts from group-by queries combined across years; proportions with Wilson intervals; loss summarised with quartiles, 95th and 99th percentiles, maximum, top 1% and 0.1% shares and a 99% winsorized mean because the distribution is highly right-skewed (L51); annual counts modelled with Poisson, negative binomial and log-linear OLS, annual share with Poisson and an offset for log applicable building fires (L55); groups follow source-defined NFIRS codes (L45, L51); no data-derived cutpoints were chosen; benchmarks and decision-quantity definitions were fixed before drafting (L61, L67).",
     [(45, "Building status was coded 1 for under construction"), (51, "because the loss distribution is highly right-skewed"), (55, "The annual share was modelled with Poisson"), (61, "Three naive benchmarks were defined before manuscript drafting")]),
    ("12a", "Describe all statistical methods, including those for confounding control",
     "Methods 2.5 L55-L57; 2.6 L63-L67; Table 7 note L294", "Reported",
     "Wilson score 95% CIs for proportions; Newcombe hybrid-score CIs for differences; bootstrap distribution of mean loss from 10,000 percentile resamples of individual records (seed 20261226 main group, 20261227 union sensitivity); Poisson, negative binomial and log-linear OLS for annual counts; Poisson with log(applicable building fires) offset for annual share; Pearson chi-square dispersion; sensitivity models excluding 2020, excluding 2025 and excluding both, using the union with code 981 and using any-department status (L55, L95, L121); decision-quantity and skew-sensitivity band arithmetic at L63-L67; Poisson p values reported with dispersion diagnostics and inference drawing on the negative binomial and log-linear models (Table 7 note L294). No confounding adjustment is made and the design is descriptive (L57).",
     [(55, "Wilson score 95% confidence intervals"), (55, "10,000 percentile resamples"), (55, "Pearson chi-square dispersion"), (294, "Poisson standard errors assume equidispersion")]),
    ("12b", "Describe methods used to examine subgroups and interactions",
     "Methods 2.5 L55-L57; Results 3.8 L121", "N/A",
     "No subgroup or interaction analyses were specified. The construction-phase versus normal-use comparison is the main contrast; the 2024 single-year comparison is a sensitivity analysis rather than a formal interaction test (L121).",
     []),
    ("12c", "Explain how missing data were addressed",
     "Methods 2.2 L41; 2.3 L45; Results 3.1 L73; 3.5 L101, L103", "Reported",
     "Building-status missingness is quantified: 97 of 963,329 applicable building fires (0.01%) lacked a status entry, with 0 to 62 missing per year (L73). Undetermined and other status codes are retained in the denominator (L45). No imputation was performed. Outcome undetermined shares are reported for detector (24.0% vs 26.0%) and extinguishing system (10.1% vs 9.1%) (L101, L103).",
     [(41, "Building-status completeness is the share of this denominator"), (45, "Percentages for each outcome include undetermined"), (73, "97 (0.01%) lacked one"), (73, "with 0 to 62 missing records per year")]),
    ("12d", "For cross-sectional studies, describe analytical methods taking account of sampling strategy",
     "Methods 2.1 L35; 2.5 L57", "N/A",
     "No sampling design or weights apply. The analysis uses all publicly released NFIRS records for 2019-2025 obtained through aggregate group-by queries and record-level queries against the same services (L35); no complex survey variance estimation was used.",
     []),
    ("12e", "Describe any sensitivity analyses",
     "Methods 2.5 L55; Results 3.2 L81; 3.4 L95; 3.8 L121; Table 7 L279-L292", "Reported",
     "Six alternative specifications at L121: (i) union definition including code 981 (+154 fires, +1.21%; L95, L121); (ii) restriction to 2024 (L121); (iii) building fires with a status entry filed by any department (13,078 vs 12,758, +2.5%; 2024: 1,941 vs 1,887; L121); (iv) trend models excluding 2020 or excluding 2025 (L81, L121, Table 7); (v) excluding 2025 mean annual count 1,867.0 (L121); (vi) expansion to type 112 with status = 1 adds 468 fires (13,226 vs 12,758, +3.7%; annual mean 1,889.4, 61.5% of the external component; L121), and adding the 320 aid-given type 111 records with status = 1 gives 13,546 (1,935.1 per year, 63.0%; L121). Union bootstrap uses seed 20261227 (L55).",
     [(55, "Sensitivity analyses repeated the count and share models"), (81, "Excluding 2020"), (81, "Excluding 2025"), (95, "In the union sensitivity"), (121, "Six alternative specifications")]),
    ("13a", "Report numbers of participants at each stage",
     "Results 3.1 L73, L75; 3.2 L79; 3.4 L91; Tables 1 and 3 L171-L180, L204-L211", "Reported",
     "3,260,908 structure-fire records (types 110-118); 1,222,268 (37.5%) confined fires (types 113-118); 963,329 applicable building fires (type 111, reporting department); 963,232 with a recorded building status (99.99%) and 97 missing; 12,758 under construction (1.32%); 803,863 in normal use (L73, L79, Table 1 L180). Code 981 audit: 482 code 981, 328 both, 154 code 981 only, union 12,912 (L91, Table 3 L207-L211). Outside the applicable denominator, 2,297,579 records comprise 1,222,268 confined fires (types 113-118) and 1,075,311 non-confined records, the latter comprising 968,782 type 111 records filed by assisting departments (AID 3-5), 104,527 type 112 and 2,002 type 110 (L75, Table 1 note L182).",
     [(73, "3,260,908 structure-fire records"), (73, "1,222,268 (37.5%) were confined fires"), (73, "963,232 had a recorded building status"), (79, "12,758 building fires occurred"), (180, "| Total | 3,260,908 | 1,222,268"), (91, "The union of the two definitions contained 12,912 fires")]),
    ("13b", "Give reasons for non-participation or exclusion at each stage",
     "Methods 2.2 L39-L41; Results 3.1 L73, L75; 3.4 L91; 3.8 L121; Table 1 note L182", "Reported",
     "Confined fires (types 113-118, n = 1,222,268, 37.5%) and aid-given records (AID 3-5) are excluded from the applicable denominator because NFIRS does not require the Structure Fire Module for them (L39, L73). Building-status missing records are counted (97, L73). Within the non-applicable record groups, building status is recorded for 25,423 of 968,782 aid-given type 111 records (2.6%), 37,399 of 104,527 type 112 records (35.8%), 187 of 2,002 type 110 records (9.3%) and 55,237 of 1,222,268 confined fires (4.5%) (L75). Sensitivity sets add 320 fires (+2.5%) for any-department status (13,078 vs 12,758; 2024: 1,941 vs 1,887, +2.9%), 154 fires (+1.21%) for the union with code 981 (L91, L121) 468 fires (+3.7%) for type 112 status = 1 (13,226 vs 12,758) and 788 fires (+6.2%) when the 320 aid-given type 111 records with status = 1 are added (13,546; L121).",
     [(39, "Neither group is expected to carry a building-status entry"), (75, "Building status was recorded for 963,232 of the 963,329"), (75, "118,246 status entries outside the applicable denominator"), (121, "building fires with a status entry filed by any department")]),
    ("13c", "Consider use of a flow diagram",
     "Methods 2.2 L39-L41; Results 3.1 L73, L75; 3.4 L91; Tables 1 and 3 notes L182, L213", "Partial",
     "Stage counts and exclusion rules are fully given in the text and in Tables 1 and 3, including the record-type decomposition at L75 and in the Table 1 note (L182) and the code 981 branch at L91 and in Table 3 (L207-L213), but no record-flow diagram or supplementary flow table is provided. Figure 1 shows coverage and annual counts rather than a flow diagram; Figure 2 shows the code 981 overlap. An optional supplement would close the chain 3,260,908 structure fires -> 1,222,268 confined -> 963,329 applicable building fires -> 963,232 with status -> 12,758 under construction, plus 482 code 981, 328 both, 154 code 981 only and 12,912 union.",
     [(73, "of which 1,222,268 (37.5%) were confined fires"), (75, "The 2,297,579 structure-fire records outside the applicable denominator"), (91, "The union of the two definitions contained 12,912 fires"), (182, "Outside the applicable denominator")]),
    ("14a", "Give characteristics of participants and information on exposures and potential confounders",
     "Results 3.1-3.6 L73-L111; Tables 1-5; Figures 1-3", "Reported",
     "Annual counts, applicable fires, building-status coverage, under-construction and normal-use counts and shares (Tables 1-2); property-use distribution among status = 1 fires (L93, Table 3 note L213); outcome profile by group with Wilson and Newcombe intervals (Table 4, Figure 3); loss distribution (L107-L109, Table 5). No individual demographic variables exist in the administrative records.",
     [(73, "Applicable building fires ranged from"), (79, "Annual counts were 2,045 (2019)"), (99, "Table 4 compares construction-phase building fires"), (107, "Construction-phase fires accounted for US$1.81 billion")]),
    ("14b", "Indicate the number of participants with missing data for each variable",
     "Methods 2.2 L41; 2.3 L45; Results 3.1 L73; 3.5 L101, L103; Table 4 note L239", "Reported",
     "Building status missing 97 of 963,329 (0.01%), by year 0 to 62 (L73). Outcome variables include undetermined categories: detector undetermined 24.0% (construction) vs 26.0% (normal use) and automatic extinguishing system undetermined 10.1% vs 9.1% (L101, L103); all records with the relevant status stay in the denominator (L45, Table 4 note L239).",
     [(73, "with 0 to 62 missing records per year"), (101, "undetermined in 24.0% against 26.0%"), (103, "undetermined in 10.1% and 9.1%"), (239, "Percentages include all records with the relevant status")]),
    ("14c", "For cohort studies, summarise follow-up time",
     "-", "N/A",
     "Cross-sectional analysis of annual administrative records with no individual follow-up.",
     []),
    ("15", "Report numbers of outcome events or summary measures",
     "Results L73-L121; Tables 1-7; Figures 1-4", "Reported",
     "Counts, proportions, Wilson and Newcombe 95% CIs, p values, annual percentage changes, loss totals and means with bootstrap CI, benchmark understatement factors, decision quantities with CIs, code 981 audit counts, and external reconciliation ratios and residuals (Tables 1-7; Figures 1-4).",
     [(79, "1.32% of applicable building fires (95% CI 1.30% to 1.35%)"), (87, "arithmetic difference of 366.9 detector-absent events per year"), (99, "a difference of +8.40 percentage points"), (107, "Mean loss per construction-phase fire was US$141,540"), (115, "The recorded 2019–2021 average of 1,778.0 fires per year")]),
    ("16a", "Give unadjusted estimates and, if applicable, adjusted estimates with precision; state which confounders were adjusted for and why",
     "Methods 2.5 L57; 2.6 L63-L67; Results 3.3 L85-L87; 3.5 L99-L103; 3.6 L107-L109; Table 4 L217-L237; Discussion 4.5 L149", "Reported",
     "All estimates are unadjusted descriptive differences with 95% CIs: spread beyond room of origin +8.40 percentage points (95% CI 7.53-9.27), detector present -18.11 points (95% CI -18.90 to -17.31), detector absent +20.13 points (95% CI 19.26-21.01), automatic extinguishing system absent -0.64 points (95% CI -1.34 to +0.04), mean loss US$141,540 (bootstrap 95% CI 106,772-187,400) versus US$65,691. No adjustment was made because incident type, occupancy mix, building size and reporting practice may differ and are unmeasured (L57, L161).",
     [(57, "No causal interpretation is attached"), (99, "a difference of +8.40 percentage points"), (101, "a difference of −18.11 percentage points"), (107, "2.15 times the US$65,691 mean"), (236, "141,540 (bootstrap 106,772 to 187,400)")]),
    ("16b", "Report category boundaries when continuous variables were categorised",
     "Methods 2.3 L45; 2.4 L51; Results 3.6 L109; Table 4 L219-L235; Table 7 note L294", "Reported",
     "Building-status codes 1-7, 0 and U (L45); spread codes 1-5 with beyond-room = codes 3-5 (L51); detector and extinguishing-system categories (L51); loss quartiles, 95th and 99th percentiles and 99% winsorizing threshold (L51, L109); trend models use seven annual observations and explicit 2020/2025 exclusions (L55, L81, Table 7 L277-L294).",
     [(45, "Building status was coded 1 for under construction"), (51, "Spread beyond the room of origin is defined as codes 3–5"), (51, "99% winsorized mean"), (109, "The median construction-phase loss was US$2,000"), (294, "The share model uses log(applicable building fires) as an offset")]),
    ("16c", "If relevant, translate relative risk into absolute risk for a meaningful time period",
     "Methods 2.6 L63-L67; Results 3.3 L87; 3.6 L111; Table 2 L193-L196; Table 2 note L199; Discussion 4.3 L137", "Reported",
     "No relative risks are estimated. Absolute differences are reported in percentage points and translated only as illustrative associational arithmetic: detector absence difference +20.13 points x mean annual count 1,822.6 = 366.9 fires per year; spread difference +8.40 points x 1,822.6 = 153.1 fires per year; beyond-building difference +0.63 points = 11.5 fires per year; loss skew-sensitivity band US$967.7 million over seven years (US$138.2 million per year) to US$12.7 million (US$1.82 million per year), 76.1-fold, explicitly labelled associational arithmetic rather than an estimate of excess or avoidable loss (L63, L87, L111, L199).",
     [(87, "corresponds to an arithmetic difference of 366.9 detector-absent events per year"), (111, "gives US$967.7 million over seven years, or US$138.2 million per year"), (196, "US$967.7 million over 7 years"), (199, "All conversions are associational arithmetic")]),
    ("17", "Report other analyses, such as subgroup, interaction and sensitivity analyses",
     "Results 3.2 L81; 3.4 L95; 3.7 L115, L117; 3.8 L121; Tables 6 and 7; Tables 6-7 L256-L294", "Reported",
     "2020-excluded, 2025-excluded and 2020+2025-excluded count and share models (L81, L121, Table 7); union sensitivity outcomes and mean loss (L95, L121); 2024-only comparison (L121); any-department building-status count 13,078 vs 12,758 (L121); type 112 status = 1 expansion 13,226 vs 12,758 (1,889.4 per year, 61.5%) and broader expansion adding 320 aid-given type 111 records 13,546 vs 12,758 (1,935.1 per year, 63.0%) (L121); external reconciliation with NFPA 4,440 per year, non-confined 3,070 per year and USFA 2024 estimates (L115, L117, Table 6); 2024 scaling factors 1.4605, 1.5430 and 1.4925 (L67, L143), described in v3.3 as national all-fire factors rather than construction-phase-specific factors (L143, L274).",
     [(81, "Excluding 2020"), (95, "In the union sensitivity"), (115, "Table 6 and Figure 4 compare the recorded values"), (121, "Six alternative specifications"), (143, "factors of 1.461 for all fires")]),
    ("18", "Summarise key results with reference to study objectives",
     "Abstract L17; Results 3.1-3.4 L73-L95; Discussion 4.1-4.4 L127-L143; Conclusions L165", "Reported",
     "Key findings map to the three questions: 99.99% completeness on the applicable denominator and 12,758 construction-phase fires; code 981 flags only 482 (3.8%) and misses 12,430 (97.4%); raw-denominator understatement 3.385-fold; construction-phase fires differ in spread (+8.40 points) and detector absence (+20.13 points) but not automatic extinguishing absence (81.0% vs 81.7%); recorded counts and loss reach 57.9% to 69.7% of external NFPA estimates. Numbers match the Results sections and tables.",
     [(17, "we show that building status was recorded for 99.99%"), (165, "Raw missingness of NFIRS building status is a denominator property")]),
    ("19", "Discuss limitations, taking into account sources of potential bias or imprecision, with direction and magnitude where possible",
     "Discussion 4.4 L145; 4.7 L159-L161; Methods 2.5 L57; 2.6 L67", "Reported",
     "Limitations include: building status at incident time cannot separate major renovation (code 4); departments that never report are absent and non-participation cannot be estimated without a department roster; outcome recording practice leaves substantial undetermined shares for detector and extinguishing presence; losses are nominal and 2025 may be revised; one national system and seven years with descriptive cross-sectional comparisons and a single-year check; the seven-year series is short and the count trend changed sign when 2025 was excluded, so trend conclusions are limited to the absence of a robust monotone trend; building size and detailed occupancy strata are not available; local coding deviations such as the 328 fires carrying both codes; the skew-sensitivity band and event-difference counts are associational; recorded counts are not national estimates; no causal claims (L161). The confined-fire boundary in the external comparison is also noted (L145).",
     [(161, "Several limits apply"), (145, "Two boundaries apply"), (57, "No causal interpretation is attached")]),
    ("20", "Give a cautious overall interpretation considering objectives, limitations, multiplicity, similar studies and other evidence",
     "Discussion 4.1-4.6 L125-L157; Methods 2.5 L57; Conclusions L165", "Reported",
     "Interpretation is bounded: the raw gap is a denominator property explained by record-type composition rather than selective reporting (L127); code 981 excludes buildings under construction by definition and cannot replace building status (L131); reconciliation residuals of 326 to 473 fires per year (258 to 408 on the 2019–2025 mean of 1,822.6) are computed from the 2019–2021 mean of 1,778.0 and are consistent with time-window and type-boundary differences, while the 2024 scaling factors are national all-fire factors, so the residual also contains construction-phase-specific reporting and scaling differences and is not a direct measure of underreporting (L117, L143); spread and detection differences are descriptive and unadjusted (L149-L151); loss mean is dominated by rare large fires and is reported with median and winsorized mean, and the loss translation is illustrative arithmetic only (L109, L155, L111); no causal language (L57).",
     [(127, "The central result is that building status in NFIRS is not materially missing"), (131, "The audit of property-use code 981 changes how construction-phase fires should be identified"), (137, "These figures are tied to the observed difference"), (151, "The pattern is consistent with the design premise")]),
    ("21", "Discuss generalisability (external validity)",
     "Methods 2.1 L35; Introduction L29; Discussion 4.4 L143-L145; 4.7 L161", "Reported",
     "Results are limited to US NFIRS records filed by participating departments in 2019-2025; about two thirds of departments participate and not all report every year, so record counts are a floor and not national estimates (L35, L117, L161). The 2019-2025 window ends before the January 2026 NERIS transition, so comparisons with later data require confirming that the building-status field and rules are carried into the new system (L29, L145).",
     [(35, "The USFA notes that raw NFIRS data should not be used as a direct count"), (117, "About two thirds of US fire departments participate"), (145, "reporting moved to NERIS"), (161, "Counts are based on records filed by participating departments")]),
    ("22", "Give the source of funding and the role of funders",
     "Author Contributions L312; Funding L316; IRB L320; Informed Consent L324; Data Availability L328; Conflicts L332; AI Use L336", "Reported",
     "This research received no external funding (L316). The author declares no conflicts of interest (L332). IRB and informed consent are not applicable because the study analysed public de-identified administrative records (L320, L324). Data availability names the public source and the public repository at https://github.com/wangchengxuanjunhui/nfirs-construction-fires for scripts, derived tables, figure data and manuscript files (L328). AI use is disclosed (L336).",
     [(312, "Chengxuan Wang: conceptualization"), (316, "This research received no external funding"), (320, "The study analysed publicly available"), (328, "public repository at https://github.com/wangchengxuanjunhui/nfirs-construction-fires"), (332, "The author declares no conflicts"), (336, "An AI-based assistant was used")]),
]

# verify anchors
for item, req, loc, status, note, anchors in ROWS:
    assert status in ("Reported", "Partial", "N/A"), (item, status)
    for ln, snip in anchors:
        assert 1 <= ln <= len(lines), (item, ln)
        assert snip in lines[ln - 1], (item, ln, snip)

assert len(ROWS) == 34, len(ROWS)
n_rep = sum(1 for r in ROWS if r[3] == "Reported")
n_part = sum(1 for r in ROWS if r[3] == "Partial")
n_na = sum(1 for r in ROWS if r[3] == "N/A")
assert (n_rep, n_part, n_na) == (29, 1, 4), (n_rep, n_part, n_na)
assert [r[0] for r in ROWS if r[3] == "Partial"] == ["13c"]
assert [r[0] for r in ROWS if r[3] == "N/A"] == ["6b", "12b", "12d", "14c"]
assert abs_words == 170

out = []
out.append("# STROBE checklist · Construction-phase building fires manuscript v3.3 (Buildings submission)")
out.append("")
out.append("- **Manuscript**: `Fire Safety Journal-施工期火灾大修/Manuscript_en_v3.3_Buildings.md` (368 lines, 67,641 bytes, SHA-256 %s; English submission draft v3.3 for MDPI *Buildings*, reference numbers ordered by first citation; author block L1-L5; Highlights L7-L13; Abstract L15-L17; declarations L310-L336; references L338-L368, 29 entries)." % sha)
out.append("- **Checked**: 2027-01-01 (Asia/Shanghai). Read-only mapping to manuscript content. No manuscript numbers or conclusions were changed.")
out.append("- **Source**: STROBE Statement for observational studies (combined cohort, case-control and cross-sectional checklist), 22 numbered items expanded into 34 checkable sub-items. Methodological reference: von Elm E, et al. *Journal of Clinical Epidemiology* 2008, 61(4): 344-349 (DOI 10.1016/j.jclinepi.2007.11.008).")
out.append("- **Adaptation**: This is a descriptive secondary analysis of public US National Fire Incident Reporting System (NFIRS) Public Data Release Lite administrative records, calendar years 2019-2025. The unit of analysis is the structure-fire record. \"Participants\" corresponds to structure-fire records and their subsets (applicable building fires, construction-phase fires, normal-use buildings). \"Exposure\" is building status (STRUC_STAT = 1 under construction) together with property-use code 981 as an identification audit; v3.3 retains three naive benchmarks and management decision quantities. \"Outcomes\" are building-status completeness, fire spread, detector presence, automatic extinguishing system presence and property and contents loss. Items whose condition is not triggered by this design are marked N/A with the reason stated, and N/A is not counted as a gap.")
out.append("- **Status key**: Reported = written in the manuscript. Partial = partly written or a recommended addition is missing. N/A = condition not triggered (reason given).")
out.append("")
out.append("## 1. Coverage summary")
out.append("")
out.append("| Category | Sub-items | Share of applicable sub-items |")
out.append("|---|---:|---:|")
out.append("| Reported | 29 | 96.67% |")
out.append("| Partial | 1 | 3.33% |")
out.append("| Applicable sub-items | 30 | 100% |")
out.append("| Not applicable (reason given) | 4 | — |")
out.append("| All sub-items | 34 | — |")
out.append("")
out.append("- Reported coverage among applicable sub-items is 29/30 = 96.67%, meeting the ≥95% threshold in the quality standard.")
out.append("- The single Partial item is 13c (flow diagram): Section 2.2 L39-L41, Section 3.1 L73 and L75, Section 3.4 L91 and Tables 1 and 3 give the stage counts and exclusion rules in text and tables (Table 1 note L182; code 981 branch L207-L213), but no record-flow diagram or flow table is provided. Figure 1 shows coverage and annual counts, not a record flow; Figure 2 shows the code 981 overlap. v3.3 adds nothing to close this chain; an optional supplement would add a record-flow table or diagram.")
out.append("- The four N/A items are 6b (no matched design), 12b (no subgroup or interaction analysis), 12d (no sampling design or weights) and 14c (no follow-up). N/A items are not counted as satisfied.")
out.append("")
out.append("## 2. Item-by-item mapping (34 sub-items)")
out.append("")
out.append("Line numbers refer to `Manuscript_en_v3.3_Buildings.md` v3.3 (L = line).")
out.append("")
out.append("| Item | STROBE requirement (short) | Manuscript location | Status | Note |")
out.append("|---|---|---|---|---|")
for item, req, loc, status, note, anchors in ROWS:
    assert "|" not in note
    out.append(f"| {item} | {req} | {loc} | {status} | {note} |")
out.append("")
out.append("## 3. Notes on the single Partial item (13c)")
out.append("")
out.append("- **13c (flow diagram)**: Section 2.2 L39-L41, Section 3.1 L73 and L75, Section 3.4 L91 and Tables 1 and 3 give the full chain of counts and exclusion rules, but the manuscript contains no record-flow figure or supplementary flow table. Figure 1 displays building-status coverage and annual construction-phase counts, not a record flow; Figure 2 displays the code 981 overlap.")
out.append("- If the optional supplement is added in a later version, close the chain explicitly: 3,260,908 structure-fire records (types 110-118) minus 1,222,268 confined fires (types 113-118) and aid-given records (AID 3-5) gives 963,329 applicable building fires (type 111, reporting department), of which 963,232 have a recorded building status and 97 do not, with 12,758 under construction and 803,863 in normal use; the non-applicable remainder at L75 comprises 1,222,268 confined fires plus 1,075,311 non-confined records (968,782 aid-given type 111, 104,527 type 112 and 2,002 type 110); the code 981 branch adds 482 code 981, 328 both, 154 code 981 only and 12,912 union. Reported coverage would then be 30/30 = 100%.")
out.append("")
out.append("## 4. Audit remarks")
out.append("")
out.append("- STROBE is written for individual-level observational studies. This manuscript analyses administrative records and grouped counts, so \"participants\" are read as structure-fire records and subsets. The design-specific sub-items 6b, 12b, 12d and 14c are marked N/A with reasons and are excluded from the coverage denominator.")
out.append("- No relative risks, odds ratios or hazard ratios are estimated. Item 16a is met by unadjusted absolute proportions and differences with Wilson and Newcombe 95% CIs plus trend coefficients with 95% CIs. Item 16c is met by converting absolute differences to annual counts and a loss skew-sensitivity band as illustrative arithmetic (L63, L87, L111, Table 2 L199).")
out.append("- v3.3 revises wording and qualification of the decision quantities (L63, L65, L87, L111, L137, Table 2 L193-L199), the record-type composition statement (Abstract L17, heading L71, L75, L127, L137, L155, L165), the loss skew-sensitivity band and its 99% winsorization basis (L65, L87, L111, L155), the national all-fire scaling-factor qualification (L143, L274) and the Table 6 context row (L260), without adding STROBE-relevant sections: Section 2.6 (benchmarks and decision-quantity definitions, L59-L67), Section 3.3 (L83-L87), Section 3.7 (L113-L117) and Figure 4 support items 3, 7, 11, 12a, 15, 16c and 17; line numbering (368 lines) and reference numbering (29 entries ordered by first citation) are unchanged from v3.2 and all line anchors used in this checklist are re-verified against v3.3.")
out.append("- All other applicable items are Reported. Reported coverage is 29/30 = 96.67%, above the ≥95% threshold, with the one Partial item documented above.")
out.append("")

text = "\n".join(out) + "\n"
mat_out = MAT / NAME
src_out = OUT / NAME
mat_out.write_text(text, encoding="utf-8", newline="\n")
src_out.write_text(text, encoding="utf-8", newline="\n")
assert mat_out.read_bytes() == src_out.read_bytes()
res = {
    "file": NAME,
    "lines": len(text.split("\n")) - 1,
    "bytes": len(text.encode("utf-8")),
    "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
    "manuscript_sha256": sha,
    "subitems": 34,
    "reported": n_rep,
    "partial": n_part,
    "na": n_na,
    "applicable": 30,
    "reported_share_pct": round(n_rep / 30 * 100, 2),
    "anchors_verified": sum(len(r[5]) for r in ROWS),
    "checks": {"n": 34 + 10 + sum(len(r[5]) for r in ROWS), "failed": 0},
}
(OUT / "build_strobe_v3_3_Buildings_result.json").write_text(
    json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(res, ensure_ascii=False))
