# Construction-Phase Building Fires in the United States, 2019–2025: Applicable-Denominator Counts, NFIRS Building-Status Validity, and Decision Benchmarks for Construction Fire Safety

Chengxuan Wang

School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China; 16263597@cumt.edu.cn; ORCID: 0009-0002-9609-2968

## Highlights

- Building-status missingness tracks record type, not reporting
- Applicable building fires show 99.99% building-status completeness
- 12,758 construction-phase building fires occurred in 2019–2025 (1,822.6 per year)
- Raw structure-fire denominators understate share 3.385-fold; code 981 misses 97.4%
- Detector absence and spread exceed normal use by 20.13 and 8.40 points

## Abstract

Building status (STRUC_STAT) in the US National Fire Incident Reporting System (NFIRS) identifies structures under construction, yet raw 33% coverage has been read as reporting incompleteness and recorded counts have not been translated into management quantities. Using NFIRS Public Data Release Lite records for 2019–2025 (3,260,908 structure-fire records), we show that building status was recorded for 99.99% of applicable building fires filed by the reporting department (n = 963,329), against 2.6% to 35.8% in excluded record groups, a difference that reflects record-type composition. On this denominator, 12,758 construction-phase building fires occurred (1.32%, 95% CI 1.30–1.35%; 1,822.6 per year); the raw structure-fire denominator understates the share 3.385-fold. Property-use code 981 flagged 482 fires (3.8%), missing 12,430 (97.4%). Compared with normal-use buildings, construction-phase fires had more detector absence (+20.13 points) and spread beyond the room (+8.40 points), an arithmetic difference of 366.9 and 153.1 events per year under the normal-use reference profile. Recorded counts and loss reached 57.9% to 69.7% of external NFPA estimates. Recorded counts form a floor for national burden.

**Keywords:** Construction-phase fires; NFIRS; Building status; Denominator; Fire safety management; Fire statistics

## 1. Introduction

Fire safety engineering is applied to a building that does not yet exist. During construction the design assumptions do not hold. Automatic suppression and detection are installed and commissioned late, rated construction is incomplete, openings are not sealed, and combustible material is staged in the work area [1,2]. Statistical studies of construction-site fires and of buildings under construction identify electrical faults, hot work and combustible storage as recurrent ignition factors [3,4]. Construction fire risk management research places the construction stage within proactive fire risk frameworks and disaster-chain models [5,6], and building fire hazard studies model how factors at the building level interact [7]. Yet the frequency and incident profile of construction-phase fires at national scale remain poorly measured, and the empirical quantities available for construction fire safety management are limited.

The main obstacle is data. The US National Fire Incident Reporting System (NFIRS) is voluntary at the level of the fire department and contains no separate incident module for construction sites [8]. National fire statistics support quantitative fire risk assessment [9], and NFIRS has been used for national analyses of exposure fires [10]. Differences in definitions and reporting rules limit cross-source comparison [11–13], and under-reporting has been quantified in linked administrative data elsewhere [14]. In NFIRS, building status is the field usually used to identify a structure under construction. A raw tabulation shows that this field is populated for only about one third of structure-fire records, which has been read as evidence that partial reporters file only the more severe incidents and that a completeness correction is needed [11,15].

That reading conflicts with the system's own rules. NFIRS requires the Structure Fire Module, which contains building status, only for building fires (type 111) and special structure fires (type 112). Confined fires (types 113–118) take the Basic Module only. Records filed by departments giving aid (mutual or automatic) also end at an early block of the Basic Module. When the raw denominator includes these records, missing building status reflects the record type rather than under-reporting. A second field, property-use code 981, is sometimes assumed to capture construction sites, yet the NFIRS Complete Reference Guide states that code 981 excludes buildings under construction or demolition and that such buildings are classified by their proposed or former use [16].

Three gaps remain. First, raw NFIRS building-status coverage is still read as reporting incompleteness, which places the construction-phase share on the wrong denominator. Second, property-use code 981 is still used as a construction-site identifier even though the NFIRS guide states that code 981 excludes buildings under construction. Third, recorded counts and losses have not been expressed as management quantities with uncertainty bounds or compared against external national estimates on both counts and loss. This study addresses three questions: (i) what is the applicable denominator for building status, and what construction-phase count does it yield; (ii) how far do naive benchmark choices bias that count and share; and (iii) what decision quantities and external coverage bounds follow from the recorded data? Using the full NFIRS Public Data Release Lite for 2019–2025, the final years of the NFIRS series before reporting moved to the National Emergency Response Information System (NERIS) in January 2026 [8], we make four contributions: an applicable-denominator estimate with Wilson intervals and a measurement-validity audit of code 981; a naive-benchmark comparison covering the raw structure-fire denominator, code 981 alone and the all-applicable mean loss; a decision-quantity set for annual event differences and skew-sensitivity bands; and an independent reconciliation with NFPA and USFA estimates for both counts and loss [17–19]. Construction and operation management implications are drawn in Section 4.

## 2. Materials and Methods

### 2.1. Data Source

The analysis uses the US Fire Administration NFIRS Public Data Release Lite for calendar years 2019–2025, accessed through the published ArcGIS feature services [8]. The unit of analysis is the structure-fire record: all records whose incident type begins with 11 (types 110–118), totaling 3,260,908 records. Fields used are incident type (INC_TYPE), aid given or received (AID), building status (STRUC_STAT), property use (PROP_USE), fire spread (FIRE_SPRD), automatic extinguishing system presence (AES_PRES), detector presence (DETECTOR), property loss (PROP_LOSS) and contents loss (CONT_LOSS). Aggregate group-by queries and record-level queries against the same services were combined across years, and the same definitions were applied in every year. The USFA notes that raw NFIRS data should not be used as a direct count of national fire occurrence [8], so all counts reported here are record-level counts of reporting departments rather than national estimates.

### 2.2. Applicable Denominator

Three groups of records were separated. Confined fires are incident types 113–118 (cooking fire confined to a container, chimney or flue fire, incinerator, fuel burner or boiler, commercial compactor, and trash or rubbish fire confined to a container). These records take the Basic Module only and the Structure Fire Module is not required. Aid-given records are those with AID codes 3, 4 or 5 (mutual aid given, automatic aid given and other aid given), which are filed by the assisting department. Neither group is expected to carry a building-status entry.

A building fire is incident type 111. The applicable denominator is the set of building fires filed by the reporting department: incident type 111 with AID codes 1, 2 or N (aid received, automatic aid received, or none). Building-status completeness is the share of this denominator with a non-empty STRUC_STAT entry. For reference, the raw share of all structure-fire records with a building-status entry is also reported.

### 2.3. Building Status, Property-Use Code 981 and Comparison Group

Building status was coded 1 for under construction, 2 for in normal use, 3 for idle not routinely used, 4 for under major renovation, 5 for vacant and secured, 6 for vacant and unsecured, 7 for being demolished, 0 for other and U for undetermined. The principal comparison group is buildings in normal use (code 2). Percentages for each outcome include undetermined and other codes in the denominator, so that groups can be compared without dropping records.

Property-use code 981 is labeled Construction site in NFIRS. The definition in the NFIRS Complete Reference Guide (2015) states that 981 excludes buildings under construction or demolition and that buildings or structures under construction or demolition should be classified by their proposed or former use [16]. The guide's Basic Module instructions likewise state that a structure under construction takes the use for which it will be used, and that this is not applicable to construction site incidents (code 981). To quantify the consequences of using 981 as an identifier, we cross-tabulated STRUC_STAT = 1 against PROP_USE = 981 in the applicable denominator and separately in all structure-fire records, and compared outcomes and loss for the union of the two sets.

### 2.4. Outcome Measures

Fire spread is coded 1 (confined to object of origin), 2 (confined to room of origin), 3 (confined to floor of origin), 4 (confined to building of origin) and 5 (beyond building of origin). Spread beyond the room of origin is defined as codes 3–5. Automatic extinguishing system presence is present (1), partial (2), none (N) or undetermined (U). Detector presence is present (1), none (N) or undetermined (U). Property loss is the sum of PROP_LOSS and CONT_LOSS in nominal US dollars, reported as a total, as a share of applicable building-fire loss and as mean loss per fire. Quartiles, the 95th and 99th percentiles, the maximum, the share of total loss contributed by the largest 1% and 0.1% of fires, and a 99% winsorized mean are reported because the loss distribution is highly right-skewed.

### 2.5. Statistical Analysis

Counts were obtained by group-by queries and combined across years. Proportions are reported with Wilson score 95% confidence intervals. Differences between the construction-phase and normal-use groups are reported in percentage points with Newcombe hybrid-score confidence intervals. The bootstrap distribution of mean loss per fire used 10,000 percentile resamples of individual records (seed 20261226 for the main group and 20261227 for the union sensitivity). Annual counts were modelled with Poisson regression, negative binomial regression and log-linear ordinary least squares. The annual share was modelled with Poisson regression with log(applicable building fires) as an offset. Overdispersion was assessed by the Pearson chi-square dispersion statistic, and inference for counts draws on the negative binomial and log-linear models because Poisson standard errors assume equidispersion. Sensitivity analyses repeated the count and share models excluding 2020 (the year with an abrupt drop in applicable building fires), excluding 2025 (the final year, with the lowest applicable total), and excluding both years, and reassessed the construction-phase identification using the union with code 981 and using building fires with a status entry filed by any department.

The analysis is a descriptive secondary analysis of administrative records. Incident type, occupancy mix, building size and reporting practice may differ between groups and are not adjusted. No causal interpretation is attached to group differences. Absolute differences were translated into annual count equivalents and a loss total only as illustrative arithmetic, applying the difference to the mean annual construction-phase count; these translations are associational and are not estimates of avoidable loss.

### 2.6. Benchmark and Decision-Quantity Definitions

Three naive benchmarks were defined before manuscript drafting and computed from the same frozen aggregate inputs as the main analysis. The raw structure-fire denominator benchmark divides construction-phase fires by all structure-fire records (types 110–118, n = 3,260,908). The code-981 benchmark treats property-use code 981 as the single identifier and compares its capture against building status = 1. The loss benchmark compares the mean loss per construction-phase fire with the mean for all applicable building fires and with buildings in normal use (n = 803,863).

Decision quantities translate observed group differences into annual event counts. For each binary outcome, the event-difference count is the absolute difference in percentage points between construction-phase and normal-use fires multiplied by the mean annual construction-phase count (12,758 / 7 = 1,822.6), using unrounded counts. Confidence bounds apply the Newcombe hybrid-score limits of the difference in the same way. These quantities are associational arithmetic under the normal-use reference profile; they describe the event volume associated with the gap under that profile and are not estimates of events preventable by an intervention.

Loss quantities are reported as a skew-sensitivity band rather than a single mean. The upper arithmetic bound applies the raw difference in mean loss per fire (US$141,540 minus US$65,691, or US$75,849) to all 12,758 fires. The lower bound applies the difference in 99% winsorized means (US$66,688 minus US$65,691, or US$997) to the same count. Winsorization at the 99th percentile (US$1,507,020) caps the top 1% of fires, which carry 63.5% of construction-phase loss. The band therefore brackets the translation from the total-inclusive mean to a mean insensitive to the top 1% of losses and is not a decision rule or an avoidable-loss estimate.

External scaling uses published 2024 national-to-NFIRS factors for all fires (1.4605), structure fires (1.5430) and USFA building fires (1.4925) applied illustratively to the 2019–2021 and 2019–2025 recorded means. No causal interpretation attaches to any group difference or converted quantity; benchmark definitions and outcome measures were fixed before manuscript drafting and no benchmark was substituted after results were inspected.

## 3. Results

### 3.1. Building-Status Coverage Is a Denominator Property of Record-Type Composition

Across 2019–2025 there were 3,260,908 structure-fire records (types 110–118), of which 1,222,268 (37.5%) were confined fires (types 113–118). Among the 963,329 building fires (type 111) filed by the reporting department, 963,232 had a recorded building status (99.99%) and 97 (0.01%) lacked one. The raw share of all structure-fire records with a building-status entry was 33.2% (1,081,478 of 3,260,908), the figure previously read as reporting incompleteness. Table 1 gives the annual counts. Applicable building fires ranged from 120,260 (2025) to 156,984 (2019). Recorded building status covered at least 99.95% of the applicable total in every year, with 0 to 62 missing records per year. Confined fires accounted for 36.3% to 39.2% of all structure-fire records. Figure 1 contrasts the raw coverage of all structure fires (31.8% to 36.1%) with the coverage of the applicable building-fire denominator (99.95% to 100%).

The 2,297,579 structure-fire records outside the applicable denominator consisted of 1,222,268 confined fires (types 113–118) and 1,075,311 non-confined records, the latter comprising 968,782 type 111 records filed by assisting departments (AID codes 3–5), 104,527 special structure fires (type 112) and 2,002 type 110 records. No type 110 record had building status = 1 (187 of the 2,002 type 110 records carried a status entry). Building status was recorded for 963,232 of the 963,329 applicable building fires (99.99%), but for only 25,423 of the 968,782 aid-given type 111 records (2.6%), 37,399 of the 104,527 type 112 records (35.8%), 187 of the 2,002 type 110 records (9.3%) and 55,237 of the 1,222,268 confined fires (4.5%). The 118,246 status entries outside the applicable denominator therefore sit in record groups with low recorded coverage: 55,237 confined fires (4.5% of the 1,222,268 confined records), 37,399 type 112 records (35.8%), 25,423 aid-given type 111 records (2.6%) and 187 type 110 records (9.3%). The raw coverage of 33.2% reflects this composition rather than missing entries within the applicable denominator.

### 3.2. Construction-Phase Fires

On the applicable denominator, 12,758 building fires occurred in structures under construction during 2019–2025, 1.32% of applicable building fires (95% CI 1.30% to 1.35%). Annual counts were 2,045 (2019), 1,700 (2020), 1,589 (2021), 1,886 (2022), 2,095 (2023), 1,887 (2024) and 1,556 (2025), or 1.27% to 1.40% of each year's applicable building fires (Table 1, Figure 1). The mean annual count was 1,822.6.

Annual counts in the Poisson model fell by 1.14% per year (95% CI −2.00% to −0.28%, p = 0.0094), but Pearson dispersion was 28.63, so the Poisson standard errors are understated. Negative binomial regression gave −1.16% per year (95% CI −5.00% to 2.84%, p = 0.565) and log-linear OLS gave −1.19% (95% CI −7.06% to 5.05%, p = 0.637, R² = 0.048). The Poisson model with an offset for applicable building fires gave +0.35% per year (95% CI −0.52% to 1.22%, p = 0.434, dispersion 2.30). Excluding 2020, the count model gave −2.00% per year (p < 0.001, dispersion 30.32) and the share model +0.51% (95% CI −0.43% to 1.47%, p = 0.286, dispersion 2.67). Excluding 2025, the final and smallest year (120,260 applicable building fires and 1,556 construction-phase fires), reversed the sign of the count estimate: Poisson +1.07% per year (95% CI −0.03% to 2.17%, p = 0.056, dispersion 24.63), negative binomial +1.03% (95% CI −3.27% to 5.52%, p = 0.646), log-linear OLS +1.14% (95% CI −6.38% to 9.26%, p = 0.705) and share model +0.90% (95% CI −0.17% to 1.98%, p = 0.098, dispersion 2.09). Excluding both 2020 and 2025, the count estimate was +0.16% per year (p = 0.787) and the share estimate +1.14% (p = 0.053). Across these specifications no statistically significant monotone trend in the annual share was detected, and the count trend changed sign with the endpoint year, so the annual series does not support a monotone trend.

### 3.3. Naive Benchmarks and Management Decision Quantities

Table 2 reports three naive benchmarks against the applicable-denominator estimate. Dividing the 12,758 construction-phase fires by all 3,260,908 structure-fire records gives 0.39% (39.1 per 10,000), 70.5% below the applicable-denominator share of 1.32% (132.4 per 10,000, 95% CI 130.2 to 134.7); the understatement factor is 3.385. Using property-use code 981 as the single identifier would flag 482 applicable fires, 3.8% of the 12,758 identified by building status; the count ratio of status = 1 fires to code-981 fires is 26.5, and 12,430 fires (97.4%, 1,775.7 per year) would be missed. The mean loss per construction-phase fire (US$141,540) is 2.15 times the normal-use mean (US$65,691) and 2.21 times the mean for all applicable building fires (US$63,925).

Table 2 also lists the management decision quantities. The detector-absence difference of +20.13 percentage points (95% CI 19.26 to 21.01) applied to 1,822.6 fires per year corresponds to an arithmetic difference of 366.9 detector-absent events per year (95% CI 351.1 to 382.8) under the normal-use reference profile. The spread difference of +8.40 points (7.53 to 9.27) corresponds to 153.1 events per year (137.2 to 168.9) spreading beyond the room of origin, and the beyond-building difference of +0.63 points (0.19 to 1.10) to 11.5 events per year (3.4 to 20.1). The loss skew-sensitivity band spans US$967.7 million over seven years (US$138.2 million per year) under the raw difference in means and US$12.7 million over seven years (US$1.82 million per year) under the 99% winsorized difference, a 76.1-fold span. The national burden band runs from 1,778.0 to 1,822.6 recorded fires per year, to 2,597 to 2,812 after illustrative scaling, against the external non-confined estimate of 3,070 per year (Section 3.7).

### 3.4. Property-Use Code 981: Measurement-Validity Audit

Among the 963,329 applicable building fires, 482 (0.05% of the applicable denominator) carried property-use code 981, 328 carried both code 981 and building status = 1, and 154 carried code 981 without building status = 1. The union of the two definitions contained 12,912 fires, 1.34% of the applicable denominator and 1.21% more than the building-status definition alone (Table 3, Figure 2). If code 981 were used as the single identifier, it would flag 482 applicable building fires, 3.8% of the 12,758 identified by building status. Of the 12,758 fires with building status = 1, 12,430 (97.4%) did not carry code 981.

Among the 12,758 building fires with building status = 1, the three most frequent property uses were 419 (1-or-2 family dwelling, 7,274 fires, 57.0%), 429 (multifamily dwelling, 1,349 fires, 10.6%) and 400 (982 fires, 7.7%), while 981 accounted for 328 fires (2.6%) (Figure 2). This distribution matches the instruction that buildings under construction are classified by their proposed use.

Across all 3,260,908 structure-fire records, 1,740 carried code 981. Of these, 956 (54.9%) were confined fires, 637 were type 111 and 147 were type 112. In the union sensitivity, the outcome profile was close to the main definition: spread beyond the room of origin 54.7%, detector present 28.6%, no automatic extinguishing system 80.9%, and mean loss per fire US$140,364 (bootstrap 95% CI US$105,878–184,811, n = 12,912).

### 3.5. Incident Characteristics Compared with Buildings in Normal Use

Table 4 compares construction-phase building fires (n = 12,758) with building fires in structures in normal use (n = 803,863) over 2019–2025, and Figure 3 displays the main comparisons. Fires in structures under construction spread beyond the room of origin in 54.7% of incidents (95% CI 53.8% to 55.6%) against 46.3% (95% CI 46.2% to 46.4%) in buildings in normal use, a difference of +8.40 percentage points (Newcombe 95% CI 7.53 to 9.27). Spread beyond the building of origin was 7.4% against 6.7% (+0.63 points, 95% CI 0.19 to 1.10).

Detectors were recorded as present in 28.6% of construction-phase fires (95% CI 27.9% to 29.4%) against 46.8% (95% CI 46.6% to 46.9%) in normal-use buildings, a difference of −18.11 percentage points (95% CI −18.90 to −17.31), recorded as absent in 47.4% against 27.2% (+20.13 points, 95% CI 19.26 to 21.01), and undetermined in 24.0% against 26.0% (−2.02 points, 95% CI −2.76 to −1.27).

Automatic extinguishing systems were recorded as absent in 81.0% of construction-phase fires (95% CI 80.3% to 81.7%) and 81.7% of normal-use fires (95% CI 81.6% to 81.7%; difference −0.64 points, 95% CI −1.34 to +0.04), present in 7.8% and 8.9% (−1.09 points, 95% CI −1.55 to −0.61), partial in 1.1% and 0.4% (+0.71 points, 95% CI 0.55 to 0.91), and undetermined in 10.1% and 9.1% (+1.02 points, 95% CI 0.51 to 1.56).

### 3.6. Property Loss and Skew-Sensitivity Band

Construction-phase fires accounted for US$1.81 billion of property and contents loss over 2019–2025, 2.93% of the US$61.57 billion recorded for all applicable building fires (Table 5). The annual share ranged from 1.39% (2021) to 5.32% (2023). Mean loss per construction-phase fire was US$141,540 (bootstrap 95% CI US$106,772–187,400), 2.15 times the US$65,691 mean for buildings in normal use and 2.21 times the US$63,925 mean for all applicable building fires. Buildings in normal use accounted for US$52.81 billion (85.8% of applicable building-fire loss).

The loss distribution was highly skewed. The median construction-phase loss was US$2,000, the 95th percentile US$325,750, the 99th percentile US$1,507,020 and the maximum US$200,000,000. The largest 1% of fires accounted for 63.5% of construction-phase loss and the largest 0.1% for 38.4%. A 99% winsorized mean was US$66,688. The 2023 mean of US$236,912 was driven mainly by a single fire with a reported loss of US$200,000,000.

As associational arithmetic, applying the difference in mean loss (US$141,540 minus US$65,691, or US$75,849 per fire) to the 12,758 construction-phase fires gives US$967.7 million over seven years, or US$138.2 million per year. Applying the 99% winsorized difference (US$66,688 minus US$65,691, or US$997 per fire) to the same count gives US$12.7 million over seven years, or US$1.82 million per year; the skew-sensitivity band spans 76.1-fold (Table 2). This translation inherits the extreme skew of the distribution and is not an estimate of excess or avoidable loss. In the same associational sense, applying the absolute differences in detector absence (47.4% versus 27.2%, +20.13 percentage points) and spread beyond the room of origin (+8.40 percentage points) to the mean annual count of 1,822.6 construction-phase fires gives 366.9 fires per year with no detector recorded and 153.1 fires per year spreading beyond the room of origin if construction-phase fires matched the normal-use profile. Both conversions describe association only and do not imply that the differences would be removed by any intervention.

### 3.7. External Independent Comparison of Counts and Loss

Table 6 and Figure 4 compare the recorded values with external NFPA and USFA estimates. The NFPA estimate for 2017–2021 averages 4,440 fires per year in structures under construction, decomposed in the supporting tables into 3,070 non-confined fires (69%) and 1,370 confined fires (31%) [17,20]. Confined fires do not carry the Structure Fire Module and are excluded from the type 111 denominator by design, so the comparable component is 3,070 per year. The recorded 2019–2021 average of 1,778.0 fires per year (5,334 over three years) is 57.9% of that component (ratio 1.727); the 2019–2025 average of 1,822.6 is 59.4% (ratio 1.684). Adding special structure fires (type 112) with building status = 1 raises the recorded total to 13,226 (12,758 applicable building fires plus 468 type 112 records; 1,889.4 per year), 61.5% of 3,070 (ratio 1.625). Including the 320 aid-given type 111 records with building status = 1 as well gives 13,546 (1,935.1 per year), 63.0% of 3,070 (ratio 1.586). The 2019–2021 and 2019–2025 recorded means scaled by the published 2024 factors (1.4605, 1.5430 and 1.4925) give 2,597 to 2,744 and 2,662 to 2,812 fires per year, which are 10.6% to 15.4% and 8.4% to 13.3% below 3,070.

Loss comparison points in the same direction. The recorded 2019–2025 loss averaged US$258.0 million per year (US$1.81 billion over seven years), 69.7% of the NFPA 2017–2021 average of US$370 million per year (ratio 1.434), and the recorded 2.93% share of applicable building-fire loss is close to the NFPA statement that construction fires accounted for about 3% of direct property damage in structure fires (−0.07 percentage points) [17]. The NFPA estimate includes confined fires that the type 111 denominator excludes, and the periods differ. The residual of 326 to 473 fires per year against the non-confined component is computed from the 2019–2021 mean of 1,778.0 fires per year (using the 2019–2025 mean of 1,822.6 gives 258 to 408 fires per year) and is consistent with the time-window and type-boundary differences. The 2024 NFPA survey had a response rate of 8.7% (1,968 of 22,393 departments) covering 88.5 million people [21]; the reported residual is not decomposed into survey error and coverage differences. The 2024 factors are national all-fire factors and are not construction-phase specific, so the residual against 3,070 combines construction-phase-specific reporting differences, the type boundary and the scaling factors; it is not a direct measure of underreporting. About two thirds of US fire departments participate in NFIRS and not all report every year [22], so recorded counts are a floor rather than a national estimate [8].

### 3.8. Sensitivity Analyses

Six alternative specifications gave the same substantive pattern. First, the union definition including code 981 added 154 fires (+1.21%) and slightly changed the share to 1.34% (95% CI 1.32% to 1.36%) while leaving outcomes and mean loss almost unchanged (Section 3.4). Second, restricting the comparison to 2024 gave spread beyond the room of origin 54.5% against 45.7%, detector present 28.5% against 46.8%, and no automatic extinguishing system 79.1% against 79.8%, matching the pooled pattern. Third, building fires with a status entry filed by any department (including assisting departments) numbered 13,078 in 2019–2025, which is 320 more than the applicable denominator (+2.5%). In 2024 the corresponding counts were 1,941 and 1,887 (+2.9%). Fourth, the trend models excluding 2020 or excluding 2025 are reported in Section 3.2 and Table 7: the sign of the count trend depended on the endpoint year, and no share model reached statistical significance. Fifth, excluding 2025 reduced the mean annual count to 1,867.0 over 2019–2024 while the annual share stayed between 1.27% and 1.40%. Sixth, expanding construction-phase identification to include special structure fires (type 112) with building status = 1 added 468 fires (13,226 versus 12,758, +3.7%) and raised the annual mean to 1,889.4, 61.5% of the external non-confined component (ratio 1.625); adding the 320 aid-given type 111 records with building status = 1 as well gives 13,546 (1,935.1 per year, 63.0% of 3,070, ratio 1.586; Section 3.7).

## 4. Discussion

### 4.1. The Reporting Problem Is a Denominator Problem

The central result is that building status in NFIRS is not materially missing where NFIRS requires it. For building fires filed by the reporting department, the field was present for 99.99% of records in 2019–2025. The raw one-third coverage (1,081,478 of 3,260,908) follows from the composition of the record types: 118,246 of those 1,081,478 status entries fall outside the applicable denominator, in confined fires (55,237), special structure fires (37,399), aid-given building fires (25,423) and type 110 records (187), record groups with building-status coverage of 4.5%, 35.8%, 2.6% and 9.3% respectively. Reading the raw share as evidence of selective reporting therefore misreads the record-type composition of the data system, and completeness within the applicable denominator is a property of that composition. State-level differences in raw coverage are expected to track the share of confined and aid-given records rather than reporting behavior. The earlier proposal of a state-stratified national bracket rested on this misreading and is not retained.

### 4.2. Measurement Validity: Code 981 Cannot Replace Building Status

The audit of property-use code 981 changes how construction-phase fires should be identified. The NFIRS Complete Reference Guide states that code 981 excludes buildings under construction or demolition and that such buildings take their proposed or former use [16]. The data match the rule. Among building fires coded as under construction, 57.0% carry the single-family dwelling code 419 and 2.6% carry 981. Used as an identifier, code 981 would flag 482 applicable fires, 3.8% of the 12,758 identified by building status; 12,430 of those 12,758 fires (97.4%) did not carry code 981. The 12,912-fire union adds 1.21% and changes no conclusion. The small overlap of 328 fires is better interpreted as coding inconsistency than as a class of construction fires. Analysts using NFIRS property-use codes to study construction sites should state which code defines the population, because the two codes address different populations.

### 4.3. Decision Quantities for Construction Fire Safety Management

The v3.0 quantities convert the descriptive audit into quantities that construction and operation management can use. The applicable-denominator rate of 132.4 construction-phase fires per 10,000 applicable building fires (95% CI 130.2 to 134.7) sets the exposure base for resource allocation, and the 3.385-fold understatement from the raw structure-fire denominator shows how much that base changes with a single record-type exclusion. The code-981 result sets a surveillance requirement: a 26.5-fold count ratio and 1,775.7 missed fires per year mean that property-use code 981 alone cannot support construction-phase monitoring, and building status must be the reporting field.

Three annual quantities identify where the construction-phase profile differs from normal-use buildings. Detector absence corresponds to an arithmetic difference of 366.9 events per year (95% CI 351.1 to 382.8) and spread beyond the room of origin to 153.1 events per year (137.2 to 168.9), whereas spread beyond the building of origin accounts for 11.5 events per year (3.4 to 20.1), all relative to the normal-use profile. These figures are tied to the observed difference under the stated benchmark condition; they are not estimates of preventable events and do not attribute the difference to any single cause. The loss skew-sensitivity band runs from US$1.82 million to US$138.2 million per year (76.1-fold), so a single mean would misstate the magnitude by up to two orders; the band is the reporting form for a skew-dominated loss outcome. The national burden band, 1,778.0 to 1,822.6 recorded fires per year rising to 2,597 to 2,812 under illustrative scaling against 3,070 external non-confined fires per year, states the coverage of the recorded data explicitly.

These quantities map onto the construction fire risk framework of Barua et al. [5], the disaster-chain model of Zeng et al. [6], the causal hierarchical model of Yu and Wang [7] and the 4D BIM hazard-identification approach of Li and Guo [23]. Those studies identify construction-stage ignition sources, hazard coupling and information-model support for hazard detection; the present results supply the applicable denominator, the annual event volume and the uncertainty bounds needed to place construction-phase fire statistics inside such frameworks. For building operations, the normal-use comparison defines the reference profile against which construction-phase detection and compartmentation gaps are measured.

### 4.4. What the Recorded Count Implies Relative to National Estimates

The gap between the recorded annual average and the external non-confined component is a scale difference rather than a field-completeness problem. In 2024 the national estimates exceed the unaided NFIRS counts by factors of 1.461 for all fires, 1.543 for structure fires and 1.492 for building fires (Table 6) [18,19,24,25]. The USFA estimate scales the NFPA structure-fire estimate with the NFIRS building-to-structure ratio rather than counting NFIRS records directly [25]. Applying the 2024 factors to the 2019–2021 recorded mean of 1,778.0 leaves a residual of 326 to 473 fires per year against 3,070 (258 to 408 with the 2019–2025 mean of 1,822.6). These 2024 factors are national all-fire factors rather than construction-phase-specific factors, so the residual also contains construction-phase-specific reporting and scaling differences and is not a direct measure of underreporting. The recorded loss reaches 69.7% and the recorded loss share of applicable building-fire loss (2.93%) approximates the NFPA statement of about 3% for structure fires. Recorded counts are therefore a floor for national burden, and both the count and loss coverage point in the same direction.

Two boundaries apply. The 1,370 confined fires per year in the NFPA estimate are obtained by proportional allocation of unknown data and cannot be matched to building-status records [22]; only 331 confined structure fires with building status = 1 appear in the seven years of NFIRS data (all status = 1 structure fires numbered 13,877: 13,078 type 111, 468 type 112 and 331 confined fires), and 956 confined fires carry code 981. Also, NFIRS was decommissioned in January 2026 and reporting moved to NERIS, so 2019–2025 is the final window of the series [8]; comparisons with later national estimates will need to confirm that the building-status field and its rules are carried into the new system.

### 4.5. Construction-Phase Fires Differ in Spread and Detection, Not in Suppression

At the incident level, construction-phase building fires spread beyond the room of origin more often than fires in normal-use buildings (54.7% versus 46.3%, difference 8.40 percentage points, 95% CI 7.53 to 9.27) and had a detector recorded as present about half as often (28.6% versus 46.8%, difference −18.11 points, 95% CI −18.90 to −17.31). Absence of automatic extinguishing systems was high in both groups (81.0% and 81.7%, difference −0.64 points, 95% CI −1.34 to 0.04). In NFIRS the extinguishing-system item refers to the area of origin and most fires occur in spaces without systems in both groups, so this measure does not discriminate between them.

The pattern is consistent with the design premise that detection and compartmentation are late or absent during construction [1,2], and the spread difference is the outcome that would follow. These are descriptive differences. Incident type, occupancy mix, building size and reporting practice could all contribute, and the data cannot separate them. Three observations support the measurement. The differences are large relative to their confidence intervals, the spread distribution differs across every category rather than only the tail, and the 2024 single-year comparison reproduces the pooled pattern. The results identify spread and detection as the quantities that construction-phase fire statistics should report and that site measures should target.

### 4.6. Loss under Extreme Skew and Relation to Other Fire-Statistics Work

Mean loss per construction-phase fire was 2.15 times the normal-use mean (US$141,540 versus US$65,691) and 2.21 times the mean for all applicable building fires, but the distribution is dominated by rare large losses. The median was US$2,000, the largest 1% of fires accounted for 63.5% of total loss, and a 99% winsorized mean was US$66,688, close to the normal-use mean of US$65,691. Reporting the mean alone overstates the typical loss; reporting the median alone conceals the tail that drives the total. The 76.1-fold span between the raw-mean and winsorized-mean translations is the same property expressed as a skew-sensitivity band, and the translations should be read as illustrative arithmetic rather than an estimated excess burden. The loss fields cover direct property and contents damage only; the economic cost of fires also includes deaths, injuries, treatment and productivity losses [26], so construction-phase fire costs are reportable property loss rather than total economic burden.

The findings align with the broader point that fire statistics are shaped by reporting rules and data systems as much as by fire occurrence [11–14]. National fire statistics are the empirical basis for quantitative fire risk assessment [9], and NFIRS-based analyses of exposure fires [10], firefighter injury [27] and upholstered-furniture fires [15] face the same denominators. Data-driven fire risk models [28,29] would benefit from stating whether the denominator includes confined and aid-given records. The present analysis shows that a small number of record-type exclusions changes the usable denominator by a factor of three and removes the appearance of a reporting bias.

### 4.7. Limitations

Several limits apply. Building status identifies the structure at the time of the incident and does not distinguish a building under construction from one under major renovation (code 4), which was not analysed separately. Counts are based on records filed by participating departments. Departments that never report are absent from the denominator, and the size of that non-participation cannot be estimated from the fields used here. FDID-level linkage to a department roster would quantify participation directly and is left for future work. The outcome variables are collected by fire departments and are subject to recording practice, with substantial undetermined shares for detector presence and extinguishing-system presence. Loss amounts are nominal US dollars and were not adjusted for inflation or depreciation, and 2025 loss may be revised. The analysis uses one national system and seven years of data with descriptive cross-sectional comparisons and a single-year check for 2024. The seven-year series is short, and the count trend changed sign when 2025 was excluded, so trend conclusions are limited to the absence of a robust monotone trend. Building size and detailed occupancy strata are not available in the fields used, so stratified comparisons by building size were not feasible. Property-use code 981 was audited against the official guide, but local coding deviations cannot be ruled out, as the 328 fires carrying both codes illustrate. The benchmark band and converted event counts are associational and inherit the unadjusted group differences. The recorded counts are not national estimates. No causal claims are made.

## 5. Conclusions

Raw missingness of NFIRS building status is a denominator property: the field is recorded for 99.99% of building fires filed by the reporting department, and coverage of 2.6% to 35.8% in the record groups outside that denominator produces the raw one-third figure. On the applicable denominator, 12,758 construction-phase building fires were recorded in the United States in 2019–2025 (1.32% of applicable building fires, 95% CI 1.30% to 1.35%; 1,822.6 per year). The raw structure-fire denominator understates this share by a factor of 3.385. Property-use code 981 excludes buildings under construction and, used as an identifier, flags 482 applicable fires (3.8%) and misses 12,430 (97.4%, 1,775.7 per year). Compared with buildings in normal use, construction-phase fires had more detector absence (+20.13 points, an arithmetic difference of 366.9 events per year relative to the normal-use profile) and more spread beyond the room of origin (+8.40 points, 153.1 events per year), whereas absence of automatic extinguishing systems was common in both groups. Recorded counts and loss reached 57.9% to 69.7% of external NFPA estimates, and the illustrative loss skew-sensitivity band spans 76.1-fold. Construction fire statistics should use the applicable denominator, identify construction-phase fires by building status, and report the recorded-to-national coverage and skew-sensitivity band alongside point estimates. The field definitions and rules for the transition to NERIS should retain building status.

## Tables

### Table 1. Structure fires, applicable building fires, building-status coverage and construction-phase building fires by year, NFIRS 2019–2025.

| Year | Structure fires (types 110–118) | Confined fires (types 113–118) | Applicable building fires (type 111, reporting department) | Building status recorded | Missing | Under construction (code 1) | Share of applicable fires (%) | In normal use (code 2) | Raw coverage of all structure fires (%) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019 | 489,562 | 185,756 | 156,984 | 156,984 | 0 | 2,045 | 1.30 | 130,330 | 36.1 |
| 2020 | 440,739 | 172,917 | 126,816 | 126,754 | 62 | 1,700 | 1.34 | 104,982 | 32.6 |
| 2021 | 439,275 | 160,981 | 125,232 | 125,218 | 14 | 1,589 | 1.27 | 105,654 | 32.3 |
| 2022 | 502,571 | 182,450 | 143,759 | 143,748 | 11 | 1,886 | 1.31 | 120,134 | 32.4 |
| 2023 | 504,035 | 188,335 | 149,174 | 149,172 | 2 | 2,095 | 1.40 | 123,602 | 33.2 |
| 2024 | 468,594 | 169,903 | 141,104 | 141,097 | 7 | 1,887 | 1.34 | 117,542 | 33.4 |
| 2025 | 416,132 | 161,926 | 120,260 | 120,259 | 1 | 1,556 | 1.29 | 101,619 | 31.8 |
| Total | 3,260,908 | 1,222,268 | 963,329 | 963,232 | 97 | 12,758 | 1.32 | 803,863 | 33.2 |

Applicable building fires are incident type 111 filed by the reporting department (AID codes 1, 2 or N). Raw coverage is the share of all structure-fire records (types 110–118) with a building-status entry. Outside the applicable denominator, the 2,297,579 structure-fire records comprise 1,222,268 confined fires (types 113–118) and 1,075,311 non-confined records, the latter comprising 968,782 type 111 records filed by assisting departments (AID 3–5), 104,527 type 112 and 2,002 type 110 (1,222,268 plus 1,075,311 equals 2,297,579). Percentages are rounded.

### Table 2. Naive benchmarks and management decision quantities for construction-phase building fires, NFIRS 2019–2025.

| Benchmark or decision quantity | Computation or condition | Result (95% CI or range) | Deviation or management reading |
|---|---|---|---|
| Raw structure-fire denominator | 12,758 / 3,260,908 | 0.39% (39.1 per 10,000) | Understates share by 70.5%; factor 3.385 |
| Applicable building-fire denominator | 12,758 / 963,329 | 1.32% (1.30–1.35%); 132.4 per 10,000 (130.2–134.7) | Reference estimate |
| Code 981 alone | 482 / 12,758 | Captures 3.8%; misses 12,430 (97.4%) | Count ratio 26.5; 1,775.7 missed fires per year |
| All applicable building fires, mean loss | US$141,540 vs US$63,925 | 2.21 times | Comparison benchmark |
| Normal-use buildings, mean loss | US$141,540 vs US$65,691 | 2.15 times | Comparison benchmark |
| Detector-absent event difference | +20.13 points applied to 1,822.6 per year | 366.9 per year (351.1–382.8) | Arithmetic difference under the normal-use reference profile |
| Spread beyond room of origin, event difference | +8.40 points applied to 1,822.6 per year | 153.1 per year (137.2–168.9) | Arithmetic difference under the normal-use reference profile |
| Spread beyond building of origin, event difference | +0.63 points applied to 1,822.6 per year | 11.5 per year (3.4–20.1) | Arithmetic difference under the normal-use reference profile |
| Loss skew-sensitivity band | Raw mean difference vs 99% winsorized mean difference | US$967.7 million over 7 years (US$138.2 million per year) to US$12.7 million over 7 years (US$1.82 million per year); span 76.1-fold | Report as interval, not avoidable-loss point estimate |
| National burden band | Recorded means, scaled means, external non-confined estimate | 1,778.0–1,822.6 recorded per year; 2,597–2,812 scaled per year; 3,070 external per year | Recorded counts form a floor |

Benchmark definitions are given in Section 2.6. Event-difference counts apply observed percentage-point differences to the mean annual count of 1,822.6 construction-phase fires under the normal-use reference profile. The skew-sensitivity band uses the raw mean difference (US$75,849 per fire) and the 99% winsorized mean difference (US$997 per fire) applied to 12,758 fires; the 99% winsorized mean of construction-phase loss is US$66,688 versus US$65,691 in normal-use buildings, with median US$2,000, and winsorization at the 99th percentile (US$1,507,020) removes the leverage of the top 1% of fires that carry 63.5% of loss. All conversions are associational arithmetic, not causal or avoidable-loss estimates. Loss values are in nominal US dollars.


### Table 3. Cross-tabulation of building status = 1 and property-use code 981 in applicable building fires (type 111, reporting department, n = 963,329), NFIRS 2019–2025.

| Definition set | Fires | Share of applicable building fires (%) | Note |
|---|---:|---:|---|
| Building status = 1 (under construction) | 12,758 | 1.32 | Main definition |
| Property use = 981 (construction site) | 482 | 0.05 | Captures 3.8% of status = 1 fires |
| Both status = 1 and property use = 981 | 328 | 0.03 | 2.6% of status = 1 fires |
| Status = 1 only | 12,430 | 1.29 | |
| Property use = 981 only | 154 | 0.02 | |
| Union of the two definitions | 12,912 | 1.34 | Sensitivity set, +1.21% over main |

Among the 12,758 building fires with status = 1, the most frequent property-use codes were 419 (7,274 fires, 57.0%), 429 (1,349, 10.6%), 400 (982, 7.7%) and 981 (328, 2.6%). Across all 3,260,908 structure-fire records, 1,740 carried code 981, of which 956 (54.9%) were confined fires, 637 were type 111 and 147 were type 112. Shares are rounded.

### Table 4. Characteristics of construction-phase building fires and building fires in buildings in normal use, NFIRS 2019–2025, with 95% confidence intervals and differences.

| Characteristic | Under construction (n = 12,758), % or US$ (95% CI) | In normal use (n = 803,863), % or US$ (95% CI) | Difference (percentage points), 95% CI |
|---|---|---|---|
| Fire spread | | | |
| Confined to object of origin | 15.1 | 17.3 | — |
| Confined to room of origin | 30.2 | 36.4 | — |
| Confined to floor of origin | 11.3 | 9.1 | — |
| Confined to building of origin | 36.0 | 30.5 | — |
| Beyond building of origin | 7.4 | 6.7 | — |
| Spread beyond room of origin (codes 3–5) | 54.7 (53.8 to 55.6) | 46.3 (46.2 to 46.4) | +8.40 (7.53 to 9.27) |
| Beyond building of origin (code 5) | 7.4 (6.9 to 7.8) | 6.7 (6.7 to 6.8) | +0.63 (0.19 to 1.10) |
| Detector presence | | | |
| Present | 28.6 (27.9 to 29.4) | 46.8 (46.6 to 46.9) | −18.11 (−18.90 to −17.31) |
| None | 47.4 (46.5 to 48.2) | 27.2 (27.1 to 27.3) | +20.13 (19.26 to 21.01) |
| Undetermined | 24.0 (23.3 to 24.7) | 26.0 (25.9 to 26.1) | −2.02 (−2.76 to −1.27) |
| Automatic extinguishing system | | | |
| Present | 7.8 (7.3 to 8.2) | 8.9 (8.8 to 8.9) | −1.09 (−1.55 to −0.61) |
| Partial | 1.1 (0.9 to 1.3) | 0.4 (0.3 to 0.4) | +0.71 (0.55 to 0.91) |
| None | 81.0 (80.3 to 81.7) | 81.7 (81.6 to 81.7) | −0.64 (−1.34 to +0.04) |
| Undetermined | 10.1 (9.6 to 10.7) | 9.1 (9.1 to 9.2) | +1.02 (0.51 to 1.56) |
| Mean loss per fire, US$ | 141,540 (bootstrap 106,772 to 187,400) | 65,691 | — |
| Total loss, US$ billion | 1.81 | 52.81 | — |

Percentages include all records with the relevant status in the two groups. Confidence intervals for construction-phase proportions are Wilson intervals. Differences are Newcombe hybrid-score intervals; the sign is under construction minus normal use. Differences are computed from unrounded counts and may differ by 0.1 percentage point from the difference of the rounded percentages. The spread categories are shown as rounded percentages without intervals, and the spread summary rows restate the categories. Dashes mark cells where no difference is reported.

### Table 5. Construction-phase building fires, share of applicable building fires and property and contents loss by year, NFIRS 2019–2025.

| Year | Under construction (n) | Share of applicable building fires (%) | Construction-phase loss (US$ million) | Applicable building-fire loss (US$ million) | Share of loss (%) | Mean loss per construction-phase fire (US$) |
|---|---:|---:|---:|---:|---:|---:|
| 2019 | 2,045 | 1.30 | 162.9 | 6,892.8 | 2.36 | 79,682 |
| 2020 | 1,700 | 1.34 | 227.8 | 6,160.8 | 3.70 | 134,018 |
| 2021 | 1,589 | 1.27 | 92.7 | 6,663.8 | 1.39 | 58,350 |
| 2022 | 1,886 | 1.31 | 281.7 | 8,710.9 | 3.23 | 149,377 |
| 2023 | 2,095 | 1.40 | 496.3 | 9,332.0 | 5.32 | 236,912 |
| 2024 | 1,887 | 1.34 | 239.7 | 10,769.9 | 2.23 | 127,004 |
| 2025 | 1,556 | 1.29 | 304.6 | 13,044.8 | 2.33 | 195,732 |
| Total | 12,758 | 1.32 | 1,805.8 | 61,574.9 | 2.93 | 141,540 |

Loss is the sum of property loss and contents loss in nominal US dollars. Applicable building fires are incident type 111 filed by the reporting department. Mean loss per construction-phase fire is the total loss divided by the year count. Components may not sum to totals because of rounding: the unrounded annual losses sum to US$1,805,768,902 (US$1,805.8 million), whereas the rounded annual values shown sum to US$1,805.7 million.

### Table 6. External independent comparison of recorded construction-phase counts and loss with NFPA and USFA estimates.

| Comparison item | External estimate | Recorded NFIRS value | Ratio or share |
|---|---:|---:|---:|
| Construction-phase fires, NFPA 2017–2021 total (context only; includes confined) | 4,440 per year | 1,778.0 per year (2019–2021) | 2.497 times |
| Non-confined component | 3,070 per year | 1,778.0 per year (2019–2021) | 1.727 times; recorded = 57.9% |
| Non-confined component | 3,070 per year | 1,822.6 per year (2019–2025) | 1.684 times; recorded = 59.4% |
| Non-confined component, type 112 status = 1 added | 3,070 per year | 1,889.4 per year (13,226 over 2019–2025) | 1.625 times; recorded = 61.5% |
| Non-confined component, type 112 and aid-given type 111 status = 1 added | 3,070 per year | 1,935.1 per year (13,546 over 2019–2025) | 1.586 times; recorded = 63.0% |
| Confined component | 1,370 per year | 331 status = 1 confined fires over 7 years | Excluded from type 111 denominator |
| Scaled 2019–2021 mean (factors 1.4605–1.5430) | 3,070 per year | 2,597–2,744 per year | 10.6%–15.4% below external |
| Scaled 2019–2025 mean (factors 1.4605–1.5430) | 3,070 per year | 2,662–2,812 per year | 8.4%–13.3% below external |
| Loss per year | US$370 million (NFPA 2017–2021) | US$258.0 million (2019–2025) | 1.434 times; recorded = 69.7% |
| Loss share of applicable building-fire loss | About 3% (NFPA structure fires) | 2.93% (2019–2025) | −0.07 percentage points |
| All fires, 2024 (NFPA) | 1,388,000 | 950,352 | 1.461 |
| Structure fires, 2024 (NFPA) | 470,500 | 304,919 | 1.543 |
| Building fires, 2024 (USFA residential plus non-residential) | 454,900 | 304,791 | 1.492 |

National estimates are from NFPA Fire Loss in the United States During 2024 and the USFA residential and non-residential estimate summaries; the 2017–2021 construction-phase estimates and their non-confined and confined split are from the NFPA construction report and supporting tables [17,18,19,20,21,24,25]. Recorded values are type 111 fires filed by the reporting department (AID 1, 2 or N), except the type 112 sensitivity row. Ratio is the external estimate divided by the recorded value; shares compare recorded with external values. The 2024 scaling factors are applied illustratively to different years and record bases; they are national all-fire factors and are not construction-phase specific. The 2.93% loss share uses recorded loss of applicable building fires (type 111 filed by the reporting department) as its denominator, whereas the NFPA statement of about 3% refers to direct property damage in structure fires including confined fires, so the two shares are compared as context. The type 112 sensitivity total of 13,226 adds 468 type 112 records to the 12,758 applicable building fires; the broader total of 13,546 also includes 320 aid-given type 111 records with building status = 1. No type 110 record has building status = 1 (187 of the 2,002 type 110 records have a status entry), so type 110 records contribute to the record counts but not to any status-based total.


### Table 7. Annual trend models for construction-phase building fires, 2019–2025 (n = 7 years).

| Model | Outcome | Annual change, % (95% CI) | p value | Fit |
|---|---|---:|---:|---|
| Poisson | Annual count | −1.14 (−2.00 to −0.28) | 0.0094 | Pearson dispersion 28.63 |
| Negative binomial | Annual count | −1.16 (−5.00 to 2.84) | 0.565 | alpha 0.011 |
| Log-linear OLS | Annual count | −1.19 (−7.06 to 5.05) | 0.637 | R² = 0.048 |
| Poisson with offset | Share of applicable building fires | +0.35 (−0.52 to 1.22) | 0.434 | Pearson dispersion 2.30 |
| Poisson, 2020 excluded | Annual count | −2.00 (−2.91 to −1.07) | <0.001 | Pearson dispersion 30.32 |
| Poisson with offset, 2020 excluded | Share of applicable building fires | +0.51 (−0.43 to 1.47) | 0.286 | Pearson dispersion 2.67 |
| Poisson, 2025 excluded | Annual count | +1.07 (−0.03 to 2.17) | 0.056 | Pearson dispersion 24.63 |
| Negative binomial, 2025 excluded | Annual count | +1.03 (−3.27 to 5.52) | 0.646 | alpha 0.008 |
| Log-linear OLS, 2025 excluded | Annual count | +1.14 (−6.38 to 9.26) | 0.705 | R² = 0.040 |
| Poisson with offset, 2025 excluded | Share of applicable building fires | +0.90 (−0.17 to 1.98) | 0.098 | Pearson dispersion 2.09 |
| Poisson, 2020 and 2025 excluded | Annual count | +0.16 (−1.00 to 1.34) | 0.787 | Pearson dispersion 27.39 |
| Poisson with offset, 2020 and 2025 excluded | Share of applicable building fires | +1.14 (−0.02 to 2.31) | 0.053 | Pearson dispersion 2.40 |

The share model uses log(applicable building fires) as an offset. Annual changes are percentage changes in the yearly count or share. Negative binomial, OLS and the endpoint-excluded models are sensitivity analyses. Poisson standard errors assume equidispersion; with Pearson dispersion far above 1 for count models, Poisson p values and intervals are shown for completeness and inference draws on the negative binomial and log-linear models.

## Figures

**Figure 1.** Building-status coverage and construction-phase building fires, NFIRS 2019–2025. (A) Raw coverage of building status among all structure-fire records (types 110–118) compared with coverage among applicable building fires (type 111 filed by the reporting department). (B) Construction-phase building fires (building status = 1) by year with the share of applicable building fires.

**Figure 2.** Measurement-validity audit of property-use code 981 in applicable building fires, NFIRS 2019–2025. (A) Overlap of building status = 1 and property use = 981: status = 1 only 12,430, both 328, property use = 981 only 154, union 12,912. (B) The four most frequent property-use codes among building fires with building status = 1: 419 (7,274), 429 (1,349), 400 (982) and 981 (328).

**Figure 3.** Incident characteristics of construction-phase building fires compared with building fires in buildings in normal use, NFIRS 2019–2025, with Wilson 95% confidence intervals. (A) Distribution of fire spread (confined to object, room, floor, building, or beyond building of origin). (B) Detector presence (present, none, undetermined). (C) Automatic extinguishing system presence (present, partial, none, undetermined).

**Figure 4.** Decision quantities and external benchmarks for construction-phase building fires, NFIRS 2019–2025. (A) Construction-phase share under naive benchmarks and the applicable denominator (raw structure fires 0.39%, applicable 1.32%, code 981 capture 3.8%). (B) Event differences per year relative to buildings in normal use for detector absence (366.9), spread beyond the room of origin (153.1) and spread beyond the building of origin (11.5), with 95% intervals. (C) Recorded counts against the external NFPA non-confined estimate (3,070 per year) and the skew-sensitivity band from the raw mean translation (US$138.2 million per year) to the 99% winsorized mean translation (US$1.82 million per year). Source data: upgrade_v3_decision_data.json.

## Supplementary Materials

Not applicable.

## Author Contributions

Chengxuan Wang: conceptualization, methodology, software, formal analysis, data curation, writing (original draft), writing (review and editing), visualization, project administration, and funding acquisition (none). The author has read and agreed to the published version of the manuscript.

## Funding

This research received no external funding.

## Institutional Review Board Statement

Not applicable. The study analysed publicly available, de-identified administrative records and involved no human subjects or personal data.

## Informed Consent Statement

Not applicable.

## Data Availability Statement

The incident data analysed in this study are publicly available from the USFA NFIRS Public Data Release Lite for 2019–2025 through the ArcGIS feature services documented in Section 2.1 [8]. The analysis scripts, derived tables, figure data and manuscript files are available in a public repository at https://github.com/wangchengxuanjunhui/nfirs-construction-fires. The incident-level records extracted for the union set (building status = 1 or property use = 981) are available from the corresponding author on reasonable request.

## Conflicts of Interest

The author declares no conflicts of interest.

## Use of Artificial Intelligence

An AI-based assistant was used for language editing, for drafting parts of the analysis code, and for assembling tables. All statistics were recomputed independently, cross-checked against the frozen analysis outputs, and verified by the author, who takes responsibility for the content.

## References

1. Sun, Q.; Turkan, Y.; Fischer, E. Integrating 4D BIM and FDS to simulate and assess fires in buildings under construction. In Proceedings of the Construction Research Congress 2022; pp. 977–986. https://doi.org/10.1061/9780784483961.102.
2. Alves, M.; Mesquita, L.M.R.; Piloto, P.A.G.; Lopes, N.F.F.S.B. Fire performance of light timber frame construction in Europe: A review on fire protection measures and fire safety design. J. Build. Eng. 2026, 120, 115500. https://doi.org/10.1016/j.jobe.2026.115500.
3. Kim, J.-S.; Kim, B.-S. Analysis of fire-accident factors using big-data analysis method for construction areas. KSCE J. Civ. Eng. 2018, 22, 1535–1543. https://doi.org/10.1007/s12205-017-0767-7.
4. Li, W.; Li, H.; Liu, Y.; et al. Fire risk assessment of high-rise buildings under construction based on unascertained measure theory. PLoS ONE 2020, 15, e0239166. https://doi.org/10.1371/journal.pone.0239166.
5. Barua, U.; Han, H.; Mojtahedi, M.; Ansary, M.A. Integration of Proactive Building Fire Risk Management in the Building Construction Sector: A Conceptual Framework to Understand the Existing Condition. Buildings 2024, 14, 3372. https://doi.org/10.3390/buildings14113372.
6. Zeng, H.; Tang, J.; Liang, Q.; Tian, Y. Analysis of Risk Evolution Mechanism of Fire Disaster Chain in Building Construction and Optimization of Emergency Procedures. Buildings 2025, 15, 3453. https://doi.org/10.3390/buildings15193453.
7. Yu, Y.; Wang, N. Deciphering Coupling Mechanisms of Building Fire Hazard Factors: A Causal Hierarchical Modeling Approach. Buildings 2026, 16, 2013. https://doi.org/10.3390/buildings16102013.
8. US Fire Administration. National Fire Incident Reporting System: Public Data Release. Available online: https://www.usfa.fema.gov/data-insights/nfirs/data/ (accessed on 26 December 2026).
9. Tan, S.; Moinuddin, K.; Joseph, P. The ignition frequency of structural fires in Australia from 2012 to 2019. Fire 2023, 6, 35. https://doi.org/10.3390/fire6010035.
10. McNamara, D.J.; Mell, W.E. Examining exposure fires from the United States National Fire Incident Reporting System between 2002 and 2020. Fire 2024, 7, 74. https://doi.org/10.3390/fire7030074.
11. Manes, M.; Houssami, M.E.; Campbell, R.; et al. Closing data gaps and paving the way for pan-European fire safety efforts: Part I—Overview of current practices for fire statistics. Fire Technol. 2023, 59, 1925–1968. https://doi.org/10.1007/s10694-023-01415-6.
12. Tovey, H. The National Fire Incident Reporting System: A key to fire hazard quantification. Fire Standards and Safety 1976, 11–25. https://doi.org/10.1520/stp37201s.
13. Ray, R.M.; Ahrens, M. Vehicle fire data: Different sources, different goals, different conclusions? SAE Technical Paper Series 2007. https://doi.org/10.4271/2007-01-0877.
14. Ghassempour, N.; Tannous, W.K.; Avsar, G.; et al. Estimating the total number of residential fire-related incidents and underreported residential fire incidents in New South Wales, Australia by using linked administrative data. Int. J. Environ. Res. Public Health 2021, 18, 6921. https://doi.org/10.3390/ijerph18136921.
15. Thomas, D.S.; Butry, D.T. Identifying Residential Fire Involving Upholstered Furniture within the National Fire Incident Reporting System; NIST Technical Note 1845; National Institute of Standards and Technology: Gaithersburg, MD, USA, 2016. https://doi.org/10.6028/nist.tn.1845.
16. US Fire Administration. National Fire Incident Reporting System (NFIRS) 5.0 Complete Reference Guide; USFA: 2015.
17. National Fire Protection Association. Fires in Structures Under Construction; Campbell, R., Ed.; NFPA: Quincy, MA, USA, October 2023. Available online: https://www.nfpa.org/education-and-research/research/nfpa-research/fire-statistical-reports/fires-in-structures-under-construction (accessed on 26 December 2026).
18. US Fire Administration. Residential Building Fire Estimate Summaries (2015–2024). Available online: https://www.usfa.fema.gov/data-insights/nfirs/archive/residential-fires/ (accessed on 26 December 2026).
19. US Fire Administration. Nonresidential Building Fire Estimate Summaries (2015–2024). Available online: https://www.usfa.fema.gov/data-insights/nfirs/archive/non-residential-fires/ (accessed on 26 December 2026).
20. National Fire Protection Association. Fires in Structures Under Construction: Supporting Tables; Campbell, R., Ed.; NFPA: Quincy, MA, USA, October 2023. Available online: https://content.nfpa.org/-/media/Project/Storefront/Catalog/Files/Research/NFPA-Research/Building-and-life-safety/osStructuresUnderConstructionTables.pdf (accessed on 26 December 2026).
21. National Fire Protection Association. Methodology Used for Calculating National Estimates from NFPA's 2024 Fire Experience Survey; NFPA: Quincy, MA, USA, November 2025. Available online: https://content.nfpa.org/-/media/Project/Storefront/Catalog/Files/Research/NFPA-Research/PDFs/MethodologyForFireLoss.pdf (accessed on 26 December 2026).
22. National Fire Protection Association. How NFPA's National Estimates Are Calculated for Home Structure Fires; NFPA: Quincy, MA, USA. Available online: https://content.nfpa.org/-/media/Project/Storefront/Catalog/Files/Research/NFPA-Research/PDFs/HowNationalEstimatesAreCalculatedForHomeStructureFires.pdf (accessed on 26 December 2026).
23. Li, Q.; Guo, Z. Fire Hazard Identification in Large-Scale 4-Dimensional Building Information Models: A Voxelization-Based Approach. Buildings 2026, 16, 2655. https://doi.org/10.3390/buildings16132655.
24. Hall, S. Fire Loss in the United States During 2024; National Fire Protection Association: Quincy, MA, USA, November 2025.
25. US Fire Administration. National Estimates Methodology for Building Fires and Losses; USFA: 2012. Available online: https://www.usfa.fema.gov/downloads/pdf/statistics/national_estimate_methodology.pdf (accessed on 26 December 2026).
26. Rahman, F.S.; Tannous, W.K.; Avsar, G.; Agho, K.E.; Ghassempour, N.; Harvey, L.A. Economic costs of residential fires: A systematic review. Fire 2023, 6, 399. https://doi.org/10.3390/fire6100399.
27. Grunsted, P.; Xu, C.; Hwang, J. Firefighter severe injury incidence: An analysis of National Fire Incidence Reporting System (NFIRS) data from 2010 to 2019. Fire Technol. 2026, 62. https://doi.org/10.1007/s10694-026-01945-9.
28. Ma, C.; Du, H.; Luan, S.; Dong, E.; Gardner, L.M.; Gernay, T. From occurrence to consequence: A comprehensive data-driven analysis of building fire risk. arXiv 2025, arXiv:2503.22689. https://doi.org/10.1016/j.ssci.2026.107411.
29. Jiao, J.; Lewis, R.H.; Seong, K.; Farahi, A.; Navratil, P.; Casebeer, N.; Niyogi, D. Fire and smoke digital twin: A computational framework for modeling fire incident outcomes. arXiv 2023, arXiv:2305.18313. https://doi.org/10.48550/arXiv.2305.18313.
