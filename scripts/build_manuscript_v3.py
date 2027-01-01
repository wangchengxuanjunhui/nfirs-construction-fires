# -*- coding: utf-8 -*-
"""Build Manuscript_en_v3.0_Buildings.md for R-08 from the frozen Fire v2 manuscript.
Reuses unchanged Methods 2.1-2.5, Tables 1/2/3/4/5/6 source blocks, declarations and refs 1-25;
inserts new front matter, Introduction, Section 2.6, Results 3.1-3.8, Tables 2 and 7,
Figure 4 caption, rewritten Discussion and Conclusions, and Buildings self-citations [26]-[29].
Zero network. Reads frozen inputs only.
"""
import re, json, hashlib
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
V2 = ROOT / r"_src\nfirs_rev\fire_v2\public_repo_nfirs_construction_fires\manuscript\Manuscript_fire_v2.md"
OUT_DIR = ROOT / r"_src\nfirs_rev\buildings_upgrade"
MAT = Path(r"C:\Users\ThinkBook\Desktop\Fire Safety Journal-施工期火灾大修")
OUT_NAME = "Manuscript_en_v3.0_Buildings.md"

v2 = V2.read_text(encoding="utf-8")

def between(text, a, b):
    i = text.index(a)
    j = text.index(b, i)
    return text[i:j]

def section_after(text, head):
    i = text.index(head)
    return text[i:]

# ---------- reuse blocks ----------
header = v2[:v2.index("## Highlights")].rstrip()
header = header.replace(
    "Construction-Phase Building Fires in the United States, 2019–2025: Applicable-Denominator Counts, a Measurement-Validity Audit of NFIRS Building Status, and Comparison with Buildings in Normal Use",
    "Construction-Phase Building Fires in the United States, 2019–2025: Applicable-Denominator Counts, NFIRS Building-Status Validity, and Decision Benchmarks for Construction Fire Safety")

methods_old = between(v2, "## 2. Materials and Methods", "## 3. Results").rstrip()
tables_src = between(v2, "## Tables\n", "## Figures\n")
figures_old = between(v2, "## Figures\n", "## Supplementary Materials\n").rstrip()
declarations = between(v2, "## Supplementary Materials", "## References").rstrip()
refs_old = section_after(v2, "## References").rstrip()
refs_lines = [l for l in refs_old.splitlines() if re.match(r"^\d+\. ", l)]
assert len(refs_lines) == 25, len(refs_lines)

pos = [m.start() for m in re.finditer(r"(?m)^\*\*Table \d+\.\*\*", tables_src)]
nums = [int(re.search(r"\*\*Table (\d+)\.", tables_src[p:p+20]).group(1)) for p in pos]
chunks = {}
for k, p in enumerate(pos):
    end = pos[k + 1] if k + 1 < len(pos) else len(tables_src)
    chunks[nums[k]] = tables_src[p:end].strip()
assert sorted(chunks) == [1, 2, 3, 4, 5, 6], sorted(chunks)

def renum(chunk, old, new):
    return chunk.replace(f"**Table {old}.**", f"**Table {new}.**", 1)

# ---------- new front matter ----------
front = """## Highlights

- Building-status missingness tracks record type, not reporting
- Applicable building fires show 99.99% building-status completeness
- 12,758 construction-phase building fires occurred in 2019–2025 (1,822.6 per year)
- Raw structure-fire denominators understate share 3.385-fold; code 981 misses 97.4%
- Detector absence and spread exceed normal use by 20.13 and 8.40 points

## Abstract

Building status (STRUC_STAT) in the US National Fire Incident Reporting System (NFIRS) identifies structures under construction, yet raw 33% coverage has been read as reporting incompleteness and recorded counts have not been translated into management quantities. Using NFIRS Public Data Release Lite records for 2019–2025 (3,260,908 structure-fire records), we show that building status was recorded for 99.99% of applicable building fires filed by the reporting department (n = 963,329), against 2.6% to 35.8% in excluded record groups. On this denominator, 12,758 construction-phase building fires occurred (1.32%, 95% CI 1.30–1.35%; 1,822.6 per year); the raw structure-fire denominator understates the share 3.385-fold. Property-use code 981 flagged 482 fires (3.8%), missing 12,430 (97.4%). Compared with normal-use buildings, construction-phase fires had more detector absence (+20.13 points) and spread beyond the room (+8.40 points), equivalent to 366.9 and 153.1 excess events per year. Recorded counts and loss reached 57.9% to 69.7% of external NFPA estimates. Recorded counts form a floor for national burden.

**Keywords:** Construction-phase fires; NFIRS; Building status; Denominator; Fire safety management; Fire statistics
"""
m_abs = re.search(r"## Abstract\n\n(.*?)\n\n\*\*Keywords", front, re.S)
abs_words = len(m_abs.group(1).split())
assert abs_words <= 200, abs_words

# ---------- new Introduction ----------
intro_new = """## 1. Introduction

Fire safety engineering is applied to a building that does not yet exist. During construction the design assumptions do not hold. Automatic suppression and detection are installed and commissioned late, rated construction is incomplete, openings are not sealed, and combustible material is staged in the work area [1,2]. Statistical studies of construction-site fires and of buildings under construction identify electrical faults, hot work and combustible storage as recurrent ignition factors [3,4]. Construction fire risk management research places the construction stage within proactive fire risk frameworks and disaster-chain models [26,27], and building fire hazard studies model how factors at the building level interact [28]. Yet the frequency and incident profile of construction-phase fires at national scale remain poorly measured, and the empirical quantities available for construction fire safety management are limited.

The main obstacle is data. The US National Fire Incident Reporting System (NFIRS) is voluntary at the level of the fire department and contains no separate incident module for construction sites [5]. National fire statistics support quantitative fire risk assessment [6], and NFIRS has been used for national analyses of exposure fires [7]. Differences in definitions and reporting rules limit cross-source comparison [8,9,10], and under-reporting has been quantified in linked administrative data elsewhere [11]. In NFIRS, building status is the field usually used to identify a structure under construction. A raw tabulation shows that this field is populated for only about one third of structure-fire records, which has been read as evidence that partial reporters file only the more severe incidents and that a completeness correction is needed [8,12].

That reading conflicts with the system's own rules. NFIRS requires the Structure Fire Module, which contains building status, only for building fires (type 111) and special structure fires (type 112). Confined fires (types 113–118) take the Basic Module only. Records filed by departments giving aid (mutual or automatic) also end at an early block of the Basic Module. When the raw denominator includes these records, missing building status reflects the record type rather than under-reporting. A second field, property-use code 981, is sometimes assumed to capture construction sites, yet the NFIRS Complete Reference Guide states that code 981 excludes buildings under construction or demolition and that such buildings are classified by their proposed or former use [13].

Three gaps remain. First, raw NFIRS building-status coverage is still read as reporting incompleteness, which places the construction-phase share on the wrong denominator. Second, property-use code 981 is still used as a construction-site identifier even though the NFIRS guide states that code 981 excludes buildings under construction. Third, recorded counts and losses have not been expressed as management quantities with uncertainty bounds or compared against external national estimates on both counts and loss. This study addresses three questions: (i) what is the applicable denominator for building status, and what construction-phase count does it yield; (ii) how far do naive benchmark choices bias that count and share; and (iii) what decision quantities and external coverage bounds follow from the recorded data? Using the full NFIRS Public Data Release Lite for 2019–2025, the final years of the NFIRS series before reporting moved to the National Emergency Response Information System (NERIS) in January 2026 [5], we make four contributions: an applicable-denominator estimate with Wilson intervals and a measurement-validity audit of code 981; a naive-benchmark comparison covering the raw structure-fire denominator, code 981 alone and the all-applicable mean loss; a decision-quantity set for annual excess events and loss bands; and an independent reconciliation with NFPA and USFA estimates for both counts and loss [14,15,16]. Construction and operation management implications are drawn in Section 4.
"""

methods_new = methods_old + """

### 2.6. Benchmark and Decision-Quantity Definitions

Three naive benchmarks were defined before manuscript drafting and computed from the same frozen aggregate inputs as the main analysis. The raw structure-fire denominator benchmark divides construction-phase fires by all structure-fire records (types 110–118, n = 3,260,908). The code-981 benchmark treats property-use code 981 as the single identifier and compares its capture against building status = 1. The loss benchmark compares the mean loss per construction-phase fire with the mean for all applicable building fires and with buildings in normal use (n = 803,863).

Decision quantities translate observed group differences into annual event counts. For each binary outcome, the excess event count is the absolute difference in percentage points between construction-phase and normal-use fires multiplied by the mean annual construction-phase count (12,758 / 7 = 1,822.6), using unrounded counts. Confidence bounds apply the Newcombe hybrid-score limits of the difference in the same way. These quantities are associational arithmetic under the observed profile; they describe the event volume associated with the gap and are not estimates of events preventable by an intervention.

Loss quantities are reported as a band rather than a single mean. The upper arithmetic bound applies the raw difference in mean loss per fire (US$141,540 minus US$65,691, or US$75,849) to all 12,758 fires. The lower bound applies the difference in 99% winsorized means (US$66,688 minus US$65,691, or US$997) to the same count. The band inherits the extreme skew of the loss distribution.

External scaling uses published 2024 national-to-NFIRS factors for all fires (1.4605), structure fires (1.5430) and USFA building fires (1.4925) applied illustratively to the 2019–2021 and 2019–2025 recorded means. No causal interpretation attaches to any group difference or converted quantity; benchmark definitions and outcome measures were fixed before manuscript drafting and no benchmark was substituted after results were inspected.
"""

# ---------- new Results ----------
results_new = """## 3. Results

### 3.1. Building-Status Coverage Is a Denominator Property

Across 2019–2025 there were 3,260,908 structure-fire records (types 110–118), of which 1,222,268 (37.5%) were confined fires (types 113–118). Among the 963,329 building fires (type 111) filed by the reporting department, 963,232 had a recorded building status (99.99%) and 97 (0.01%) lacked one. The raw share of all structure-fire records with a building-status entry was 33.2% (1,081,478 of 3,260,908), the figure previously read as reporting incompleteness. Table 1 gives the annual counts. Applicable building fires ranged from 120,260 (2025) to 156,984 (2019). Recorded building status covered at least 99.95% of the applicable total in every year, with 0 to 62 missing records per year. Confined fires accounted for 36.3% to 39.2% of all structure-fire records. Figure 1 contrasts the raw coverage of all structure fires (31.8% to 36.1%) with the coverage of the applicable building-fire denominator (99.95% to 100%).

The 1,075,311 structure-fire records outside the applicable denominator consisted of 968,782 type 111 records filed by assisting departments (AID codes 3–5), 104,527 special structure fires (type 112) and 2,002 type 110 records. Building status was recorded for 963,232 of the 963,329 applicable building fires (99.99%), but for only 25,423 of the 968,782 aid-given type 111 records (2.6%), 37,399 of the 104,527 type 112 records (35.8%), 187 of the 2,002 type 110 records (9.3%) and 55,237 of the 1,222,268 confined fires (4.5%). The 118,246 status entries outside the applicable denominator therefore sit in record groups with low recorded coverage: 55,237 confined fires (4.5% of the 1,222,268 confined records), 37,399 type 112 records (35.8%), 25,423 aid-given type 111 records (2.6%) and 187 type 110 records (9.3%). The raw coverage of 33.2% reflects this composition rather than missing entries within the applicable denominator.

### 3.2. Construction-Phase Fires

On the applicable denominator, 12,758 building fires occurred in structures under construction during 2019–2025, 1.32% of applicable building fires (95% CI 1.30% to 1.35%). Annual counts were 2,045 (2019), 1,700 (2020), 1,589 (2021), 1,886 (2022), 2,095 (2023), 1,887 (2024) and 1,556 (2025), or 1.27% to 1.40% of each year's applicable building fires (Table 1, Figure 1). The mean annual count was 1,822.6.

Annual counts in the Poisson model fell by 1.14% per year (95% CI −2.00% to −0.28%, p = 0.0094), but Pearson dispersion was 28.63, so the Poisson standard errors are understated. Negative binomial regression gave −1.16% per year (95% CI −5.00% to 2.84%, p = 0.565) and log-linear OLS gave −1.19% (95% CI −7.06% to 5.05%, p = 0.637, R² = 0.048). The Poisson model with an offset for applicable building fires gave +0.35% per year (95% CI −0.52% to 1.22%, p = 0.434, dispersion 2.30). Excluding 2020, the count model gave −2.00% per year (p < 0.001, dispersion 30.32) and the share model +0.51% (95% CI −0.43% to 1.47%, p = 0.286, dispersion 2.67). Excluding 2025, the final and smallest year (120,260 applicable building fires and 1,556 construction-phase fires), reversed the sign of the count estimate: Poisson +1.07% per year (95% CI −0.03% to 2.17%, p = 0.056, dispersion 24.63), negative binomial +1.03% (95% CI −3.27% to 5.52%, p = 0.646), log-linear OLS +1.14% (95% CI −6.38% to 9.26%, p = 0.705) and share model +0.90% (95% CI −0.17% to 1.98%, p = 0.098, dispersion 2.09). Excluding both 2020 and 2025, the count estimate was +0.16% per year (p = 0.787) and the share estimate +1.14% (p = 0.053). Across these specifications no statistically significant monotone trend in the annual share was detected, and the count trend changed sign with the endpoint year, so the annual series does not support a monotone trend.

### 3.3. Naive Benchmarks and Management Decision Quantities

Table 2 reports three naive benchmarks against the applicable-denominator estimate. Dividing the 12,758 construction-phase fires by all 3,260,908 structure-fire records gives 0.39% (39.1 per 10,000), 70.5% below the applicable-denominator share of 1.32% (132.4 per 10,000, 95% CI 130.2 to 134.7); the understatement factor is 3.385. Using property-use code 981 as the single identifier would flag 482 applicable fires, 3.8% of the 12,758 identified by building status; the count ratio of status = 1 fires to code-981 fires is 26.5, and 12,430 fires (97.4%, 1,775.7 per year) would be missed. The mean loss per construction-phase fire (US$141,540) is 2.15 times the normal-use mean (US$65,691) and 2.21 times the mean for all applicable building fires (US$63,925).

Table 2 also lists the management decision quantities. The detector-absence difference of +20.13 percentage points (95% CI 19.26 to 21.01) applied to 1,822.6 fires per year corresponds to 366.9 excess detector-absent events per year (95% CI 351.1 to 382.8). The spread difference of +8.40 points (7.53 to 9.27) corresponds to 153.1 events per year (137.2 to 168.9) spreading beyond the room of origin, and the beyond-building difference of +0.63 points (0.19 to 1.10) to 11.5 events per year (3.4 to 20.1). The loss decision band spans US$967.7 million over seven years (US$138.2 million per year) under the raw difference in means and US$12.7 million over seven years (US$1.82 million per year) under the 99% winsorized difference, a 76.1-fold span. The national burden band runs from 1,778.0 to 1,822.6 recorded fires per year, to 2,597 to 2,812 after illustrative scaling, against the external non-confined estimate of 3,070 per year (Section 3.7).

### 3.4. Property-Use Code 981: Measurement-Validity Audit

Among the 963,329 applicable building fires, 482 (0.05% of the applicable denominator) carried property-use code 981, 328 carried both code 981 and building status = 1, and 154 carried code 981 without building status = 1. The union of the two definitions contained 12,912 fires, 1.34% of the applicable denominator and 1.21% more than the building-status definition alone (Table 3, Figure 2). If code 981 were used as the single identifier, it would flag 482 applicable building fires, 3.8% of the 12,758 identified by building status. Of the 12,758 fires with building status = 1, 12,430 (97.4%) did not carry code 981.

Among the 12,758 building fires with building status = 1, the three most frequent property uses were 419 (1-or-2 family dwelling, 7,274 fires, 57.0%), 429 (multifamily dwelling, 1,349 fires, 10.6%) and 400 (982 fires, 7.7%), while 981 accounted for 328 fires (2.6%) (Figure 2). This distribution matches the instruction that buildings under construction are classified by their proposed use.

Across all 3,260,908 structure-fire records, 1,740 carried code 981. Of these, 956 (54.9%) were confined fires, 637 were type 111 and 147 were type 112. In the union sensitivity, the outcome profile was close to the main definition: spread beyond the room of origin 54.7%, detector present 28.6%, no automatic extinguishing system 80.9%, and mean loss per fire US$140,364 (bootstrap 95% CI US$105,878–184,811, n = 12,912).

### 3.5. Incident Characteristics Compared with Buildings in Normal Use

Table 4 compares construction-phase building fires (n = 12,758) with building fires in structures in normal use (n = 803,863) over 2019–2025, and Figure 3 displays the main comparisons. Fires in structures under construction spread beyond the room of origin in 54.7% of incidents (95% CI 53.8% to 55.6%) against 46.3% (95% CI 46.2% to 46.4%) in buildings in normal use, a difference of +8.40 percentage points (Newcombe 95% CI 7.53 to 9.27). Spread beyond the building of origin was 7.4% against 6.7% (+0.63 points, 95% CI 0.19 to 1.10).

Detectors were recorded as present in 28.6% of construction-phase fires (95% CI 27.9% to 29.4%) against 46.8% (95% CI 46.6% to 46.9%) in normal-use buildings, a difference of −18.11 percentage points (95% CI −18.90 to −17.31), recorded as absent in 47.4% against 27.2% (+20.13 points, 95% CI 19.26 to 21.01), and undetermined in 24.0% against 26.0% (−2.02 points, 95% CI −2.76 to −1.27).

Automatic extinguishing systems were recorded as absent in 81.0% of construction-phase fires (95% CI 80.3% to 81.7%) and 81.7% of normal-use fires (95% CI 81.6% to 81.7%; difference −0.64 points, 95% CI −1.34 to +0.04), present in 7.8% and 8.9% (−1.09 points, 95% CI −1.55 to −0.61), partial in 1.1% and 0.4% (+0.71 points, 95% CI 0.55 to 0.91), and undetermined in 10.1% and 9.1% (+1.02 points, 95% CI 0.51 to 1.56).

### 3.6. Property Loss and Loss Decision Band

Construction-phase fires accounted for US$1.81 billion of property and contents loss over 2019–2025, 2.93% of the US$61.57 billion recorded for all applicable building fires (Table 5). The annual share ranged from 1.39% (2021) to 5.32% (2023). Mean loss per construction-phase fire was US$141,540 (bootstrap 95% CI US$106,772–187,400), 2.15 times the US$65,691 mean for buildings in normal use and 2.21 times the US$63,925 mean for all applicable building fires. Buildings in normal use accounted for US$52.81 billion (85.8% of applicable building-fire loss).

The loss distribution was highly skewed. The median construction-phase loss was US$2,000, the 95th percentile US$325,750, the 99th percentile US$1,507,020 and the maximum US$200,000,000. The largest 1% of fires accounted for 63.5% of construction-phase loss and the largest 0.1% for 38.4%. A 99% winsorized mean was US$66,688. The 2023 mean of US$236,912 was driven mainly by a single fire with a reported loss of US$200,000,000.

As associational arithmetic, applying the difference in mean loss (US$141,540 minus US$65,691, or US$75,849 per fire) to the 12,758 construction-phase fires gives US$967.7 million over seven years, or US$138.2 million per year. Applying the 99% winsorized difference (US$66,688 minus US$65,691, or US$997 per fire) to the same count gives US$12.7 million over seven years, or US$1.82 million per year; the band spans 76.1-fold (Table 2). This translation inherits the extreme skew of the distribution and is not an estimate of excess or avoidable loss. In the same associational sense, applying the absolute differences in detector absence (47.4% versus 27.2%, +20.13 percentage points) and spread beyond the room of origin (+8.40 percentage points) to the mean annual count of 1,822.6 construction-phase fires gives 366.9 fires per year with no detector recorded and 153.1 fires per year spreading beyond the room of origin if construction-phase fires matched the normal-use profile. Both conversions describe association only and do not imply that the differences would be removed by any intervention.

### 3.7. External Independent Comparison of Counts and Loss

Table 6 and Figure 4 compare the recorded values with external NFPA and USFA estimates. The NFPA estimate for 2017–2021 averages 4,440 fires per year in structures under construction, decomposed in the supporting tables into 3,070 non-confined fires (69%) and 1,370 confined fires (31%) [14,17]. Confined fires do not carry the Structure Fire Module and are excluded from the type 111 denominator by design, so the comparable component is 3,070 per year. The recorded 2019–2021 average of 1,778.0 fires per year (5,334 over three years) is 57.9% of that component (ratio 1.727); the 2019–2025 average of 1,822.6 is 59.4% (ratio 1.684). Adding special structure fires (type 112) with building status = 1 raises the recorded total to 13,546 (1,935.1 per year), 63.0% of 3,070 (ratio 1.586). The 2019–2021 and 2019–2025 recorded means scaled by the published 2024 factors (1.4605, 1.5430 and 1.4925) give 2,597 to 2,744 and 2,662 to 2,812 fires per year, which are 10.6% to 15.4% and 8.4% to 13.3% below 3,070.

Loss comparison points in the same direction. The recorded 2019–2025 loss averaged US$258.0 million per year (US$1.81 billion over seven years), 69.7% of the NFPA 2017–2021 average of US$370 million per year (ratio 1.434), and the recorded 2.93% share of applicable building-fire loss is close to the NFPA statement that construction fires accounted for about 3% of direct property damage in structure fires (−0.07 percentage points) [14]. The NFPA estimate includes confined fires that the type 111 denominator excludes, and the periods differ. The residual of 326 to 473 fires per year against the non-confined component is consistent with the time-window and type-boundary differences. Sampling error of the 2024 estimate is about 2% (roughly 60 fires on a base near 3,000), an order of magnitude too small to account for the residual; the 2024 NFPA survey had a response rate of 8.7% (1,968 of 22,393 departments) covering 88.5 million people [20]. About two thirds of US fire departments participate in NFIRS and not all report every year [21], so recorded counts are a floor rather than a national estimate [5].

### 3.8. Sensitivity Analyses

Six alternative specifications gave the same substantive pattern. First, the union definition including code 981 added 154 fires (+1.21%) and slightly changed the share to 1.34% (95% CI 1.32% to 1.36%) while leaving outcomes and mean loss almost unchanged (Section 3.4). Second, restricting the comparison to 2024 gave spread beyond the room of origin 54.5% against 45.7%, detector present 28.5% against 46.8%, and no automatic extinguishing system 79.1% against 79.8%, matching the pooled pattern. Third, building fires with a status entry filed by any department (including assisting departments) numbered 13,078 in 2019–2025, which is 320 more than the applicable denominator (+2.5%). In 2024 the corresponding counts were 1,941 and 1,887 (+2.9%). Fourth, the trend models excluding 2020 or excluding 2025 are reported in Section 3.2 and Table 7: the sign of the count trend depended on the endpoint year, and no share model reached statistical significance. Fifth, excluding 2025 reduced the mean annual count to 1,867.0 over 2019–2024 while the annual share stayed between 1.27% and 1.40%. Sixth, expanding construction-phase identification to include special structure fires (type 112) with building status = 1 added 788 fires (13,546 versus 12,758, +6.2%) and raised the annual mean to 1,935.1, 63.0% of the external non-confined component (Section 3.7).
"""

# ---------- new Table 2 and extended Table 7 ----------
table2 = """**Table 2.** Naive benchmarks and management decision quantities for construction-phase building fires, NFIRS 2019–2025.

| Benchmark or decision quantity | Computation or condition | Result (95% CI or range) | Deviation or management reading |
|---|---|---|---|
| Raw structure-fire denominator | 12,758 / 3,260,908 | 0.39% (39.1 per 10,000) | Understates share by 70.5%; factor 3.385 |
| Applicable building-fire denominator | 12,758 / 963,329 | 1.32% (1.30–1.35%); 132.4 per 10,000 (130.2–134.7) | Reference estimate |
| Code 981 alone | 482 / 12,758 | Captures 3.8%; misses 12,430 (97.4%) | Count ratio 26.5; 1,775.7 missed fires per year |
| All applicable building fires, mean loss | US$141,540 vs US$63,925 | 2.21 times | Comparison benchmark |
| Normal-use buildings, mean loss | US$141,540 vs US$65,691 | 2.15 times | Comparison benchmark |
| Excess detector-absent events | +20.13 points applied to 1,822.6 per year | 366.9 per year (351.1–382.8) | Detection gap at construction sites |
| Excess spread beyond room of origin | +8.40 points applied to 1,822.6 per year | 153.1 per year (137.2–168.9) | Compartmentation gap |
| Excess spread beyond building of origin | +0.63 points applied to 1,822.6 per year | 11.5 per year (3.4–20.1) | Major-spread component |
| Excess loss band | Raw mean difference vs 99% winsorized mean difference | US$967.7 million over 7 years (US$138.2 million per year) to US$12.7 million over 7 years (US$1.82 million per year); span 76.1-fold | Report as interval, not avoidable-loss point estimate |
| National burden band | Recorded means, scaled means, external non-confined estimate | 1,778.0–1,822.6 recorded per year; 2,597–2,812 scaled per year; 3,070 external per year | Recorded counts form a floor |

Benchmark definitions are given in Section 2.6. Excess event counts apply observed percentage-point differences to the mean annual count of 1,822.6 construction-phase fires. Loss band uses the raw mean difference (US$75,849 per fire) and the 99% winsorized mean difference (US$997 per fire) applied to 12,758 fires; the 99% winsorized mean of construction-phase loss is US$66,688 versus US$65,691 in normal-use buildings, with median US$2,000. All conversions are associational arithmetic, not causal or avoidable-loss estimates. Loss values are in nominal US dollars.
"""

table7 = """**Table 6.** External independent comparison of recorded construction-phase counts and loss with NFPA and USFA estimates.

| Comparison item | External estimate | Recorded NFIRS value | Ratio or share |
|---|---:|---:|---:|
| Construction-phase fires, NFPA 2017–2021 total | 4,440 per year | 1,778.0 per year (2019–2021) | 2.497 times |
| Non-confined component | 3,070 per year | 1,778.0 per year (2019–2021) | 1.727 times; recorded = 57.9% |
| Non-confined component | 3,070 per year | 1,822.6 per year (2019–2025) | 1.684 times; recorded = 59.4% |
| Non-confined component, type 112 status = 1 added | 3,070 per year | 1,935.1 per year (13,546 over 2019–2025) | 1.586 times; recorded = 63.0% |
| Confined component | 1,370 per year | 331 status = 1 confined fires over 7 years | Excluded from type 111 denominator |
| Scaled 2019–2021 mean (factors 1.4605–1.5430) | 3,070 per year | 2,597–2,744 per year | 10.6%–15.4% below external |
| Scaled 2019–2025 mean (factors 1.4605–1.5430) | 3,070 per year | 2,662–2,812 per year | 8.4%–13.3% below external |
| Loss per year | US$370 million (NFPA 2017–2021) | US$258.0 million (2019–2025) | 1.434 times; recorded = 69.7% |
| Loss share of structure-fire loss | About 3% | 2.93% (2019–2025) | −0.07 percentage points |
| All fires, 2024 (NFPA) | 1,388,000 | 950,352 | 1.461 |
| Structure fires, 2024 (NFPA) | 470,500 | 304,919 | 1.543 |
| Building fires, 2024 (USFA residential plus non-residential) | 454,900 | 304,791 | 1.492 |

National estimates are from NFPA Fire Loss in the United States During 2024 and the USFA residential and non-residential estimate summaries; the 2017–2021 construction-phase estimates and their non-confined and confined split are from the NFPA construction report and supporting tables [14–20]. Recorded values are type 111 fires filed by the reporting department (AID 1, 2 or N), except the type 112 sensitivity row. Ratio is the external estimate divided by the recorded value; shares compare recorded with external values. The 2024 scaling factors are applied illustratively to different years and record bases.
"""

new_tables = "\n\n".join([
    chunks[1],
    table2,
    renum(chunks[4], 4, 3),
    renum(chunks[5], 5, 4),
    renum(chunks[2], 2, 5),
    table7,
    renum(chunks[3], 3, 7),
])
new_tables = re.sub(r"(?m)^\*\*Table (\d+)\.\*\*", r"### Table \1.", new_tables)

figure4 = """**Figure 4.** Decision quantities and external benchmarks for construction-phase building fires, NFIRS 2019–2025. (A) Construction-phase share under naive benchmarks and the applicable denominator (raw structure fires 0.39%, applicable 1.32%, code 981 capture 3.8%). (B) Excess events per year for detector absence (366.9), spread beyond the room of origin (153.1) and spread beyond the building of origin (11.5), with 95% intervals. (C) Recorded counts against the external NFPA non-confined estimate (3,070 per year) and the loss band from the raw mean translation (US$138.2 million per year) to the 99% winsorized mean translation (US$1.82 million per year). Source data: upgrade_v3_decision_data.json."""
figures_new = figures_old + "\n\n" + figure4

# ---------- new Discussion ----------
discussion_new = """## 4. Discussion

### 4.1. The Reporting Problem Is a Denominator Problem

The central result is that building status in NFIRS is not materially missing where NFIRS requires it. For building fires filed by the reporting department, the field was present for 99.99% of records in 2019–2025. The raw one-third coverage (1,081,478 of 3,260,908) follows from the composition of the record types: 118,246 of those 1,081,478 status entries fall outside the applicable denominator, in confined fires (55,237), special structure fires (37,399), aid-given building fires (25,423) and type 110 records (187), record groups with building-status coverage of 4.5%, 35.8%, 2.6% and 9.3% respectively. Reading the raw share as evidence of selective reporting therefore misreads the record-type composition of the data system. State-level differences in raw coverage are expected to track the share of confined and aid-given records rather than reporting behavior. The earlier proposal of a state-stratified national bracket rested on this misreading and is not retained.

### 4.2. Measurement Validity: Code 981 Cannot Replace Building Status

The audit of property-use code 981 changes how construction-phase fires should be identified. The NFIRS Complete Reference Guide states that code 981 excludes buildings under construction or demolition and that such buildings take their proposed or former use [13]. The data match the rule. Among building fires coded as under construction, 57.0% carry the single-family dwelling code 419 and 2.6% carry 981. Used as an identifier, code 981 would flag 482 applicable fires, 3.8% of the 12,758 identified by building status; 12,430 of those 12,758 fires (97.4%) did not carry code 981. The 12,912-fire union adds 1.21% and changes no conclusion. The small overlap of 328 fires is better interpreted as coding inconsistency than as a class of construction fires. Analysts using NFIRS property-use codes to study construction sites should state which code defines the population, because the two codes address different populations.

### 4.3. Decision Quantities for Construction Fire Safety Management

The v3.0 quantities convert the descriptive audit into quantities that construction and operation management can use. The applicable-denominator rate of 132.4 construction-phase fires per 10,000 applicable building fires (95% CI 130.2 to 134.7) sets the exposure base for resource allocation, and the 3.385-fold understatement from the raw structure-fire denominator shows how much that base changes with a single record-type exclusion. The code-981 result sets a surveillance requirement: a 26.5-fold count ratio and 1,775.7 missed fires per year mean that property-use code 981 alone cannot support construction-phase monitoring, and building status must be the reporting field.

Three annual quantities identify where the construction-phase profile differs from normal-use buildings. Detector absence corresponds to 366.9 excess events per year (95% CI 351.1 to 382.8) and spread beyond the room of origin to 153.1 events per year (137.2 to 168.9), whereas spread beyond the building of origin accounts for 11.5 events per year (3.4 to 20.1). These figures are tied to the observed difference under the stated benchmark condition; they are not estimates of preventable events and do not attribute the difference to any single cause. The loss band runs from US$1.82 million to US$138.2 million per year (76.1-fold), so a single mean would misstate the magnitude by up to two orders; the band is the reporting form for a skew-dominated loss outcome. The national burden band, 1,778.0 to 1,822.6 recorded fires per year rising to 2,597 to 2,812 under illustrative scaling against 3,070 external non-confined fires per year, states the coverage of the recorded data explicitly.

These quantities map onto the construction fire risk framework of Barua et al. [26], the disaster-chain model of Zeng et al. [27], the causal hierarchical model of Yu and Wang [28] and the 4D BIM hazard-identification approach of Li and Guo [29]. Those studies identify construction-stage ignition sources, hazard coupling and information-model support for hazard detection; the present results supply the applicable denominator, the annual event volume and the uncertainty bounds needed to place construction-phase fire statistics inside such frameworks. For building operations, the normal-use comparison defines the reference profile against which construction-phase detection and compartmentation gaps are measured.

### 4.4. What the Recorded Count Implies Relative to National Estimates

The gap between the recorded annual average and the external non-confined component is a scale difference rather than a field-completeness problem. In 2024 the national estimates exceed the unaided NFIRS counts by factors of 1.461 for all fires, 1.543 for structure fires and 1.492 for building fires (Table 6) [15,16,18,19]. The USFA estimate scales the NFPA structure-fire estimate with the NFIRS building-to-structure ratio rather than counting NFIRS records directly [19]. Applying the 2024 factors to the recorded mean leaves a residual of 326 to 473 fires per year against 3,070, while the recorded loss reaches 69.7% and the recorded loss share 2.93% approximates the NFPA statement of about 3%. Recorded counts are therefore a floor for national burden, and both the count and loss coverage point in the same direction.

Two boundaries apply. The 1,370 confined fires per year in the NFPA estimate are obtained by proportional allocation of unknown data and cannot be matched to building-status records [21]; only 331 confined structure fires with building status = 1 appear in the seven years of NFIRS data (all status = 1 structure fires numbered 13,877: 13,078 type 111, 468 type 112 and 331 confined fires), and 956 confined fires carry code 981. Also, NFIRS was decommissioned in January 2026 and reporting moved to NERIS, so 2019–2025 is the final window of the series [5]; comparisons with later national estimates will need to confirm that the building-status field and its rules are carried into the new system.

### 4.5. Construction-Phase Fires Differ in Spread and Detection, Not in Suppression

At the incident level, construction-phase building fires spread beyond the room of origin more often than fires in normal-use buildings (54.7% versus 46.3%, difference 8.40 percentage points, 95% CI 7.53 to 9.27) and had a detector recorded as present about half as often (28.6% versus 46.8%, difference −18.11 points, 95% CI −18.90 to −17.31). Absence of automatic extinguishing systems was high in both groups (81.0% and 81.7%, difference −0.64 points, 95% CI −1.34 to 0.04). In NFIRS the extinguishing-system item refers to the area of origin and most fires occur in spaces without systems in both groups, so this measure does not discriminate between them.

The pattern is consistent with the design premise that detection and compartmentation are late or absent during construction [1,2], and the spread difference is the outcome that would follow. These are descriptive differences. Incident type, occupancy mix, building size and reporting practice could all contribute, and the data cannot separate them. Three observations support the measurement. The differences are large relative to their confidence intervals, the spread distribution differs across every category rather than only the tail, and the 2024 single-year comparison reproduces the pooled pattern. The results identify spread and detection as the quantities that construction-phase fire statistics should report and that site measures should target.

### 4.6. Loss under Extreme Skew and Relation to Other Fire-Statistics Work

Mean loss per construction-phase fire was 2.15 times the normal-use mean (US$141,540 versus US$65,691) and 2.21 times the mean for all applicable building fires, but the distribution is dominated by rare large losses. The median was US$2,000, the largest 1% of fires accounted for 63.5% of total loss, and a 99% winsorized mean was US$66,688, close to the normal-use mean of US$65,691. Reporting the mean alone overstates the typical loss; reporting the median alone conceals the tail that drives the total. The 76.1-fold span between the raw-mean and winsorized-mean translations is the same property expressed as a decision band, and the translations should be read as illustrative arithmetic rather than an estimated excess burden. The loss fields cover direct property and contents damage only; the economic cost of fires also includes deaths, injuries, treatment and productivity losses [22], so construction-phase fire costs are reportable property loss rather than total economic burden.

The findings align with the broader point that fire statistics are shaped by reporting rules and data systems as much as by fire occurrence [8,9,10,11]. National fire statistics are the empirical basis for quantitative fire risk assessment [6], and NFIRS-based analyses of exposure fires [7], firefighter injury [23] and upholstered-furniture fires [12] face the same denominators. Data-driven fire risk models [24,25] would benefit from stating whether the denominator includes confined and aid-given records. The present analysis shows that a small number of record-type exclusions changes the usable denominator by a factor of three and removes the appearance of a reporting bias.

### 4.7. Limitations

Several limits apply. Building status identifies the structure at the time of the incident and does not distinguish a building under construction from one under major renovation (code 4), which was not analysed separately. Counts are based on records filed by participating departments. Departments that never report are absent from the denominator, and the size of that non-participation cannot be estimated from the fields used here. FDID-level linkage to a department roster would quantify participation directly and is left for future work. The outcome variables are collected by fire departments and are subject to recording practice, with substantial undetermined shares for detector presence and extinguishing-system presence. Loss amounts are nominal US dollars and were not adjusted for inflation or depreciation, and 2025 loss may be revised. The analysis uses one national system and seven years of data with descriptive cross-sectional comparisons and a single-year check for 2024. The seven-year series is short, and the count trend changed sign when 2025 was excluded, so trend conclusions are limited to the absence of a robust monotone trend. Building size and detailed occupancy strata are not available in the fields used, so stratified comparisons by building size were not feasible. Property-use code 981 was audited against the official guide, but local coding deviations cannot be ruled out, as the 328 fires carrying both codes illustrate. The benchmark band and converted event counts are associational and inherit the unadjusted group differences. The recorded counts are not national estimates. No causal claims are made.
"""

conclusions_new = """## 5. Conclusions

Raw missingness of NFIRS building status is a denominator property: the field is recorded for 99.99% of building fires filed by the reporting department, and coverage of 2.6% to 35.8% in the record groups outside that denominator produces the raw one-third figure. On the applicable denominator, 12,758 construction-phase building fires were recorded in the United States in 2019–2025 (1.32% of applicable building fires, 95% CI 1.30% to 1.35%; 1,822.6 per year). The raw structure-fire denominator understates this share by a factor of 3.385. Property-use code 981 excludes buildings under construction and, used as an identifier, flags 482 applicable fires (3.8%) and misses 12,430 (97.4%, 1,775.7 per year). Compared with buildings in normal use, construction-phase fires had more detector absence (+20.13 points, equivalent to 366.9 excess events per year) and more spread beyond the room of origin (+8.40 points, 153.1 events per year), whereas absence of automatic extinguishing systems was common in both groups. Recorded counts and loss reached 57.9% to 69.7% of external NFPA estimates, and the illustrative loss band spans 76.1-fold. Construction fire statistics should use the applicable denominator, identify construction-phase fires by building status, and report the recorded-to-national coverage and loss band alongside point estimates. The field definitions and rules for the transition to NERIS should retain building status.
"""

declarations_new = declarations.replace(
    "An AI-based assistant was used for language editing and for drafting parts of the analysis code. All statistics were recomputed and verified by the author, who takes responsibility for the content.",
    "An AI-based assistant was used for language editing, for drafting parts of the analysis code, and for assembling tables. All statistics were recomputed independently, cross-checked against the frozen analysis outputs, and verified by the author, who takes responsibility for the content.")

refs_new = refs_old + """
26. Barua, U.; Han, H.; Mojtahedi, M.; Ansary, M.A. Integration of Proactive Building Fire Risk Management in the Building Construction Sector: A Conceptual Framework to Understand the Existing Condition. Buildings 2024, 14, 3372. https://doi.org/10.3390/buildings14113372.
27. Zeng, H.; Tang, J.; Liang, Q.; Tian, Y. Analysis of Risk Evolution Mechanism of Fire Disaster Chain in Building Construction and Optimization of Emergency Procedures. Buildings 2025, 15, 3453. https://doi.org/10.3390/buildings15193453.
28. Yu, Y.; Wang, N. Deciphering Coupling Mechanisms of Building Fire Hazard Factors: A Causal Hierarchical Modeling Approach. Buildings 2026, 16, 2013. https://doi.org/10.3390/buildings16102013.
29. Li, Q.; Guo, Z. Fire Hazard Identification in Large-Scale 4-Dimensional Building Information Models: A Voxelization-Based Approach. Buildings 2026, 16, 2655. https://doi.org/10.3390/buildings16132655."""

manuscript = "\n\n".join([
    header,
    front.rstrip(),
    intro_new.rstrip(),
    methods_new.rstrip(),
    results_new.rstrip(),
    discussion_new.rstrip(),
    conclusions_new.rstrip(),
    "## Tables",
    new_tables,
    figures_new,
    declarations_new,
    refs_new,
]) + "\n"

# ---------- structural checks ----------
heads = re.findall(r"(?m)^## .+$", manuscript)
expected_tables = 7
assert len(re.findall(r"(?m)^### Table \d+\.", manuscript)) == expected_tables
assert [int(x) for x in re.findall(r"(?m)^### Table (\d+)\.", manuscript)] == list(range(1, 8))
assert len(re.findall(r"(?m)^\*\*Figure \d+\.\*\*", manuscript)) == 4
# table citations in Results appear in order and include all 1..7
body = manuscript[:manuscript.index("## Tables")] + manuscript[manuscript.index("## Figures"):manuscript.index("## References")]
table_cites = [int(x) for x in re.findall(r"Table (\d+)", body)]
assert set(table_cites) == set(range(1, 8)), sorted(set(table_cites))
# references 1..29 all present and cited
ref_nums = [int(x) for x in re.findall(r"(?m)^(\d+)\. ", refs_new)]
assert ref_nums == list(range(1, 30)), ref_nums
cited = set()
for grp in re.findall(r"\[([0-9,\-–\s]+)\]", body):
    for part in grp.replace("–", "-").split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-", 1)
            if a.strip().isdigit() and b.strip().isdigit():
                cited.update(range(int(a), int(b) + 1))
        elif part.isdigit():
            cited.add(int(part))
missing_refs = [n for n in range(1, 30) if n not in cited]
assert not missing_refs, missing_refs
assert "16263597@cumt.edu.cn" in manuscript and "Chengxuan Wang" in manuscript
assert "Weihua Yang" not in manuscript and "wcx15905213607" not in manuscript
assert len(re.findall(r"(?m)^## ", manuscript)) >= 10

out1 = OUT_DIR / OUT_NAME
out2 = MAT / OUT_NAME
OUT_DIR.mkdir(parents=True, exist_ok=True)
text = manuscript.replace("\r\n", "\n")
out1.write_text(text, encoding="utf-8", newline="\n")
out2.write_text(text, encoding="utf-8", newline="\n")
sha = hashlib.sha256(text.encode("utf-8")).hexdigest()
meta = {
    "file": OUT_NAME,
    "bytes": len(text.encode("utf-8")),
    "sha256": sha,
    "abstract_words": abs_words,
    "headings": heads,
    "tables": 7,
    "figures": 4,
    "references": 29,
    "table_citations_in_body": sorted(set(table_cites)),
    "written_to": [str(out1), str(out2)],
    "checks": {"all_passed": True},
}
(OUT_DIR / "manuscript_v3_build_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({"bytes": len(text.encode("utf-8")), "sha256": sha, "abstract_words": abs_words, "tables": 7, "figures": 4, "refs": 29}, ensure_ascii=False))
