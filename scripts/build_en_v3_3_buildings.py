# -*- coding: utf-8 -*-
"""Build Manuscript_en_v3.3_Buildings.md from v3.2 (R-08 Gate B v3.2 re-review P1/P2 minor fixes).

P1-1: excess / Detection gap wording -> associational arithmetic difference under the normal-use reference profile.
P1-2: loss decision band -> skew-sensitivity band with 99% winsorization rationale.
P1-3: 2024 scaling factors stated as national all-fire factors, not construction-phase specific;
      residual stated as not a direct measure of underreporting.
P2:   Table 6 NFPA total row marked context only; type 110 status = 1 stated as zero (187 of 2,002 status entries);
      Table 5 rounding note with unrounded sum US$1,805,768,902 vs rounded components 1,805.7;
      section 3.1 heading and abstract clarify record-type composition.
Also derive check_numbers_en_v3.3_Buildings.py and verify_manuscript_v3_3.py from the v3.2 versions.
"""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\Fire Safety Journal-施工期火灾大修")
SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\nfirs_rev\buildings_upgrade")

md32 = (SRC / "Manuscript_en_v3.2_Buildings.md").read_text(encoding="utf-8")
assert (ROOT / "Manuscript_en_v3.2_Buildings.md").read_bytes() == (SRC / "Manuscript_en_v3.2_Buildings.md").read_bytes()
assert hashlib.sha256(md32.encode("utf-8")).hexdigest() == "745c85f65b6e9348abc447690637f1b7112f8c0be08ef6837496784b958b9e43"

REPL = [
    # (1) abstract: record-type composition + associational arithmetic wording
    ("against 2.6% to 35.8% in excluded record groups.",
     "against 2.6% to 35.8% in excluded record groups, a difference that reflects record-type composition."),
    ("equivalent to 366.9 and 153.1 excess events per year.",
     "an arithmetic difference of 366.9 and 153.1 events per year under the normal-use reference profile."),
    # (1b) introduction and conclusions residual wording
    ("a decision-quantity set for annual excess events and loss bands;",
     "a decision-quantity set for annual event differences and skew-sensitivity bands;"),
    ("report the recorded-to-national coverage and loss band alongside point estimates.",
     "report the recorded-to-national coverage and skew-sensitivity band alongside point estimates."),
    # (2) section 2.6 definitions
    ("Decision quantities translate observed group differences into annual event counts. For each binary outcome, the excess event count is the absolute difference in percentage points between construction-phase and normal-use fires multiplied by the mean annual construction-phase count (12,758 / 7 = 1,822.6), using unrounded counts. Confidence bounds apply the Newcombe hybrid-score limits of the difference in the same way. These quantities are associational arithmetic under the observed profile; they describe the event volume associated with the gap and are not estimates of events preventable by an intervention.",
     "Decision quantities translate observed group differences into annual event counts. For each binary outcome, the event-difference count is the absolute difference in percentage points between construction-phase and normal-use fires multiplied by the mean annual construction-phase count (12,758 / 7 = 1,822.6), using unrounded counts. Confidence bounds apply the Newcombe hybrid-score limits of the difference in the same way. These quantities are associational arithmetic under the normal-use reference profile; they describe the event volume associated with the gap under that profile and are not estimates of events preventable by an intervention."),
    ("Loss quantities are reported as a band rather than a single mean. The upper arithmetic bound applies the raw difference in mean loss per fire (US$141,540 minus US$65,691, or US$75,849) to all 12,758 fires. The lower bound applies the difference in 99% winsorized means (US$66,688 minus US$65,691, or US$997) to the same count. The band inherits the extreme skew of the loss distribution.",
     "Loss quantities are reported as a skew-sensitivity band rather than a single mean. The upper arithmetic bound applies the raw difference in mean loss per fire (US$141,540 minus US$65,691, or US$75,849) to all 12,758 fires. The lower bound applies the difference in 99% winsorized means (US$66,688 minus US$65,691, or US$997) to the same count. Winsorization at the 99th percentile (US$1,507,020) caps the top 1% of fires, which carry 63.5% of construction-phase loss. The band therefore brackets the translation from the total-inclusive mean to a mean insensitive to the top 1% of losses and is not a decision rule or an avoidable-loss estimate."),
    # (3) section 3.1 heading + type 110 status = 1 zero
    ("### 3.1. Building-Status Coverage Is a Denominator Property",
     "### 3.1. Building-Status Coverage Is a Denominator Property of Record-Type Composition"),
    ("104,527 special structure fires (type 112) and 2,002 type 110 records. Building status was recorded for 963,232",
     "104,527 special structure fires (type 112) and 2,002 type 110 records. No type 110 record had building status = 1 (187 of the 2,002 type 110 records carried a status entry). Building status was recorded for 963,232"),
    # (4) section 3.5 (Table 2 prose)
    ("corresponds to 366.9 excess detector-absent events per year (95% CI 351.1 to 382.8).",
     "corresponds to an arithmetic difference of 366.9 detector-absent events per year (95% CI 351.1 to 382.8) under the normal-use reference profile."),
    ("The loss decision band spans US$967.7 million over seven years",
     "The loss skew-sensitivity band spans US$967.7 million over seven years"),
    # (5) section 3.6 heading + prose
    ("### 3.6. Property Loss and Loss Decision Band",
     "### 3.6. Property Loss and Skew-Sensitivity Band"),
    ("the band spans 76.1-fold (Table 2). This translation inherits the extreme skew of the distribution and is not an estimate of excess or avoidable loss.",
     "the skew-sensitivity band spans 76.1-fold (Table 2). This translation inherits the extreme skew of the distribution and is not an estimate of excess or avoidable loss."),
    # (6) section 3.7 scaling caveat
    ("the reported residual is not decomposed into survey error and coverage differences.",
     "the reported residual is not decomposed into survey error and coverage differences. The 2024 factors are national all-fire factors and are not construction-phase specific, so the residual against 3,070 combines construction-phase-specific reporting differences, the type boundary and the scaling factors; it is not a direct measure of underreporting."),
    # (7) section 4.1 composition statement
    ("Reading the raw share as evidence of selective reporting therefore misreads the record-type composition of the data system.",
     "Reading the raw share as evidence of selective reporting therefore misreads the record-type composition of the data system, and completeness within the applicable denominator is a property of that composition."),
    # (8) section 4.3
    ("Detector absence corresponds to 366.9 excess events per year (95% CI 351.1 to 382.8) and spread beyond the room of origin to 153.1 events per year (137.2 to 168.9), whereas spread beyond the building of origin accounts for 11.5 events per year (3.4 to 20.1).",
     "Detector absence corresponds to an arithmetic difference of 366.9 events per year (95% CI 351.1 to 382.8) and spread beyond the room of origin to 153.1 events per year (137.2 to 168.9), whereas spread beyond the building of origin accounts for 11.5 events per year (3.4 to 20.1), all relative to the normal-use profile."),
    ("The loss band runs from US$1.82 million to US$138.2 million per year (76.1-fold)",
     "The loss skew-sensitivity band runs from US$1.82 million to US$138.2 million per year (76.1-fold)"),
    # (9) section 4.4
    ("Applying the 2024 factors to the 2019–2021 recorded mean of 1,778.0 leaves a residual of 326 to 473 fires per year against 3,070 (258 to 408 with the 2019–2025 mean of 1,822.6), while the recorded loss reaches 69.7% and the recorded loss share of applicable building-fire loss (2.93%) approximates the NFPA statement of about 3% for structure fires.",
     "Applying the 2024 factors to the 2019–2021 recorded mean of 1,778.0 leaves a residual of 326 to 473 fires per year against 3,070 (258 to 408 with the 2019–2025 mean of 1,822.6). These 2024 factors are national all-fire factors rather than construction-phase-specific factors, so the residual also contains construction-phase-specific reporting and scaling differences and is not a direct measure of underreporting. The recorded loss reaches 69.7% and the recorded loss share of applicable building-fire loss (2.93%) approximates the NFPA statement of about 3% for structure fires."),
    # (10) section 4.6
    ("is the same property expressed as a decision band",
     "is the same property expressed as a skew-sensitivity band"),
    # (11) conclusions
    ("(+20.13 points, equivalent to 366.9 excess events per year)",
     "(+20.13 points, an arithmetic difference of 366.9 events per year relative to the normal-use profile)"),
    ("and the illustrative loss band spans 76.1-fold.",
     "and the illustrative loss skew-sensitivity band spans 76.1-fold."),
    # (12) Table 2 rows and note
    ("| Excess detector-absent events | +20.13 points applied to 1,822.6 per year | 366.9 per year (351.1–382.8) | Detection gap at construction sites |",
     "| Detector-absent event difference | +20.13 points applied to 1,822.6 per year | 366.9 per year (351.1–382.8) | Arithmetic difference under the normal-use reference profile |"),
    ("| Excess spread beyond room of origin | +8.40 points applied to 1,822.6 per year | 153.1 per year (137.2–168.9) | Compartmentation gap |",
     "| Spread beyond room of origin, event difference | +8.40 points applied to 1,822.6 per year | 153.1 per year (137.2–168.9) | Arithmetic difference under the normal-use reference profile |"),
    ("| Excess spread beyond building of origin | +0.63 points applied to 1,822.6 per year | 11.5 per year (3.4–20.1) | Major-spread component |",
     "| Spread beyond building of origin, event difference | +0.63 points applied to 1,822.6 per year | 11.5 per year (3.4–20.1) | Arithmetic difference under the normal-use reference profile |"),
    ("| Excess loss band | Raw mean difference vs 99% winsorized mean difference |",
     "| Loss skew-sensitivity band | Raw mean difference vs 99% winsorized mean difference |"),
    ("Benchmark definitions are given in Section 2.6. Excess event counts apply observed percentage-point differences to the mean annual count of 1,822.6 construction-phase fires. Loss band uses the raw mean difference (US$75,849 per fire) and the 99% winsorized mean difference (US$997 per fire) applied to 12,758 fires; the 99% winsorized mean of construction-phase loss is US$66,688 versus US$65,691 in normal-use buildings, with median US$2,000.",
     "Benchmark definitions are given in Section 2.6. Event-difference counts apply observed percentage-point differences to the mean annual count of 1,822.6 construction-phase fires under the normal-use reference profile. The skew-sensitivity band uses the raw mean difference (US$75,849 per fire) and the 99% winsorized mean difference (US$997 per fire) applied to 12,758 fires; the 99% winsorized mean of construction-phase loss is US$66,688 versus US$65,691 in normal-use buildings, with median US$2,000, and winsorization at the 99th percentile (US$1,507,020) removes the leverage of the top 1% of fires that carry 63.5% of loss."),
    # (13) Table 5 note: rounding sentence
    ("Components may not sum to totals because of rounding.",
     "Components may not sum to totals because of rounding: the unrounded annual losses sum to US$1,805,768,902 (US$1,805.8 million), whereas the rounded annual values shown sum to US$1,805.7 million."),
    # (14) Table 6 total row context only
    ("| Construction-phase fires, NFPA 2017–2021 total | 4,440 per year | 1,778.0 per year (2019–2021) | 2.497 times |",
     "| Construction-phase fires, NFPA 2017–2021 total (context only; includes confined) | 4,440 per year | 1,778.0 per year (2019–2021) | 2.497 times |"),
    # (15) Table 6 note: scaling non-specificity + type 110 zero
    ("The 2024 scaling factors are applied illustratively to different years and record bases.",
     "The 2024 scaling factors are applied illustratively to different years and record bases; they are national all-fire factors and are not construction-phase specific."),
    ("the broader total of 13,546 also includes 320 aid-given type 111 records with building status = 1.",
     "the broader total of 13,546 also includes 320 aid-given type 111 records with building status = 1. No type 110 record has building status = 1 (187 of the 2,002 type 110 records have a status entry), so type 110 records contribute to the record counts but not to any status-based total."),
    # (16) Figure 4 caption
    ("(B) Excess events per year for detector absence (366.9), spread beyond the room of origin (153.1) and spread beyond the building of origin (11.5), with 95% intervals.",
     "(B) Event differences per year relative to buildings in normal use for detector absence (366.9), spread beyond the room of origin (153.1) and spread beyond the building of origin (11.5), with 95% intervals."),
    ("and the loss band from the raw mean translation (US$138.2 million per year) to the 99% winsorized mean translation (US$1.82 million per year).",
     "and the skew-sensitivity band from the raw mean translation (US$138.2 million per year) to the 99% winsorized mean translation (US$1.82 million per year)."),
]

md33 = md32
for old, new in REPL:
    assert md33.count(old) == 1, f"expected exactly one match: {old[:80]} (count={md33.count(old)})"
    md33 = md33.replace(old, new)

# sanity assertions
m_abs = re.search(r"## Abstract\n\n(.*?)\n\n\*\*Keywords", md33, re.S)
abs_words = len(m_abs.group(1).split())
assert abs_words <= 200, abs_words
for bad in ("Excess", "Detection gap", "decision band", "Decision Band", "loss band"):
    assert bad not in md33, f"stale phrase remains: {bad} ({md33.count(bad)})"
assert md33.count("skew-sensitivity band") >= 8, md33.count("skew-sensitivity band")
assert md33.count("national all-fire factors") == 3, md33.count("national all-fire factors")
assert md33.count("not a direct measure of underreporting") == 2
assert md33.count("No type 110 record") == 2
assert "US$1,805,768,902 (US$1,805.8 million)" in md33 and "US$1,805.7 million" in md33
assert "### 3.1. Building-Status Coverage Is a Denominator Property of Record-Type Composition" in md33
assert "NFPA 2017–2021 total (context only; includes confined)" in md33

b33 = md33.encode("utf-8")
sha33 = hashlib.sha256(b33).hexdigest()
(ROOT / "Manuscript_en_v3.3_Buildings.md").write_bytes(b33)
(SRC / "Manuscript_en_v3.3_Buildings.md").write_bytes(b33)

base_meta = json.loads((SRC / "manuscript_v3_2_build_meta.json").read_text(encoding="utf-8"))
meta = dict(base_meta)
meta.update({
    "file": "Manuscript_en_v3.3_Buildings.md",
    "source_file": "Manuscript_en_v3.2_Buildings.md",
    "source_sha256": base_meta["sha256"],
    "sha256": sha33,
    "bytes": len(b33),
    "lines": md33.count("\n"),
    "chars": len(md33),
    "abstract_words": abs_words,
    "version": "v3.3",
    "written_to": [
        str(SRC / "Manuscript_en_v3.3_Buildings.md"),
        str(ROOT / "Manuscript_en_v3.3_Buildings.md"),
    ],
    "changes": [
        "P1-1: excess / Detection gap wording replaced by event-difference arithmetic under the normal-use reference profile (abstract, 2.6, 3.5, Table 2, 4.3, conclusions, Figure 4 caption)",
        "P1-2: loss decision band renamed skew-sensitivity band with 99% winsorization rationale (2.6, 3.5, 3.6, Table 2, 4.3, 4.6, conclusions, Figure 4 caption)",
        "P1-3: 2024 scaling factors stated as national all-fire factors, not construction-phase specific; residual not a direct measure of underreporting (3.7, 4.4, Table 6 note)",
        "P2: Table 6 NFPA total row marked context only; type 110 status = 1 stated as zero (3.1, Table 6 note); Table 5 rounding note with unrounded sum; section 3.1 heading, abstract and 4.1 clarify record-type composition",
    ],
})
(SRC / "manuscript_v3_3_build_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# ---------------- check_numbers_en_v3.3 from v3.2
chk = (SRC / "check_numbers_en_v3.2_Buildings.py").read_text(encoding="utf-8")
chk = chk.replace("Manuscript_en_v3.2_Buildings.md", "Manuscript_en_v3.3_Buildings.md")
chk = chk.replace("check_numbers_en_v3.2_Buildings", "check_numbers_en_v3.3_Buildings")
chk = chk.replace("manuscript_v3_2_build_meta.json", "manuscript_v3_3_build_meta.json")
chk = chk.replace("(Buildings, MDPI, v3.2)", "(Buildings, MDPI, v3.3)")
old = 'sha == META["sha256"] == "745c85f65b6e9348abc447690637f1b7112f8c0be08ef6837496784b958b9e43"'
assert old in chk
chk = chk.replace(old, f'sha == META["sha256"] == "{sha33}"')
old_a01 = 'rec("A01", A, "manuscript sha256 equals build meta sha256 (c32bb629...)",'
assert old_a01 in chk
chk = chk.replace(old_a01, f'rec("A01", A, "manuscript sha256 equals build meta sha256 ({sha33[:8]}...)",')

old = '''rec("A02", A, "manuscript byte size equals meta bytes (65,462)",
    len(MD_BYTES) == META["bytes"] == 65462, f"{len(MD_BYTES)} vs {META['bytes']}")'''
new = f'''rec("A02", A, "manuscript byte size equals meta bytes ({len(b33):,})",
    len(MD_BYTES) == META["bytes"] == {len(b33)}, f"{{len(MD_BYTES)}} vs {{META['bytes']}}")'''
assert old in chk, "A02 block not found"
chk = chk.replace(old, new)

old = '''rec("A05", A, "abstract word count is 158 (Buildings limit 200)",
    len(abstract.split()) == 158 == META["abstract_words"]
    and len(abstract.split()) <= 200, f"words={len(abstract.split())}")'''
new = f'''rec("A05", A, "abstract word count is {abs_words} (Buildings limit 200)",
    len(abstract.split()) == {abs_words} == META["abstract_words"]
    and len(abstract.split()) <= 200, f"words={{len(abstract.split())}}")'''
assert old in chk, "A05 block not found"
chk = chk.replace(old, new)

# Table 2 rows
chk = chk.replace(
    '"| Excess detector-absent events | +20.13 points applied to 1,822.6 per year | 366.9 per year (351.1–382.8) | Detection gap at construction sites |",',
    '"| Detector-absent event difference | +20.13 points applied to 1,822.6 per year | 366.9 per year (351.1–382.8) | Arithmetic difference under the normal-use reference profile |",')
chk = chk.replace(
    '"| Excess spread beyond room of origin | +8.40 points applied to 1,822.6 per year | 153.1 per year (137.2–168.9) | Compartmentation gap |",',
    '"| Spread beyond room of origin, event difference | +8.40 points applied to 1,822.6 per year | 153.1 per year (137.2–168.9) | Arithmetic difference under the normal-use reference profile |",')
chk = chk.replace(
    '"| Excess spread beyond building of origin | +0.63 points applied to 1,822.6 per year | 11.5 per year (3.4–20.1) | Major-spread component |",',
    '"| Spread beyond building of origin, event difference | +0.63 points applied to 1,822.6 per year | 11.5 per year (3.4–20.1) | Arithmetic difference under the normal-use reference profile |",')
chk = chk.replace(
    '"| Excess loss band | Raw mean difference vs 99% winsorized mean difference |',
    '"| Loss skew-sensitivity band | Raw mean difference vs 99% winsorized mean difference |')
# D13
chk = chk.replace(
    'has("corresponds to 366.9 excess detector-absent events per year (95% CI 351.1 to 382.8)")',
    'has("corresponds to an arithmetic difference of 366.9 detector-absent events per year (95% CI 351.1 to 382.8) under the normal-use reference profile")')
# G10
chk = chk.replace(
    'has("US$12.7 million over seven years, or US$1.82 million per year; the band spans 76.1-fold"))',
    'has("US$12.7 million over seven years, or US$1.82 million per year; the skew-sensitivity band spans 76.1-fold"))')
# H10 row 1
chk = chk.replace(
    '"| Construction-phase fires, NFPA 2017–2021 total | 4,440 per year | 1,778.0 per year (2019–2021) | 2.497 times |",',
    '"| Construction-phase fires, NFPA 2017–2021 total (context only; includes confined) | 4,440 per year | 1,778.0 per year (2019–2021) | 2.497 times |",')
# J03
chk = chk.replace(
    'has("Detector absence corresponds to 366.9 excess events per year (95% CI 351.1 to 382.8) and spread beyond the room of origin to 153.1 events per year (137.2 to 168.9), whereas spread beyond the building of origin accounts for 11.5 events per year (3.4 to 20.1)")',
    'has("Detector absence corresponds to an arithmetic difference of 366.9 events per year (95% CI 351.1 to 382.8) and spread beyond the room of origin to 153.1 events per year (137.2 to 168.9), whereas spread beyond the building of origin accounts for 11.5 events per year (3.4 to 20.1), all relative to the normal-use profile")')
chk = chk.replace(
    'has("The loss band runs from US$1.82 million to US$138.2 million per year (76.1-fold)")',
    'has("The loss skew-sensitivity band runs from US$1.82 million to US$138.2 million per year (76.1-fold)")')
# J04
old_j04 = '''    and has("Applying the 2024 factors to the 2019–2021 recorded mean of 1,778.0 leaves a residual of 326 to 473 fires per year against 3,070 (258 to 408 with the 2019–2025 mean of 1,822.6)")
    and has("the recorded loss reaches 69.7% and the recorded loss share of applicable building-fire loss (2.93%) approximates the NFPA statement of about 3% for structure fires"))'''
new_j04 = '''    and has("Applying the 2024 factors to the 2019–2021 recorded mean of 1,778.0 leaves a residual of 326 to 473 fires per year against 3,070 (258 to 408 with the 2019–2025 mean of 1,822.6).")
    and has("These 2024 factors are national all-fire factors rather than construction-phase-specific factors, so the residual also contains construction-phase-specific reporting and scaling differences and is not a direct measure of underreporting.")
    and has("The recorded loss reaches 69.7% and the recorded loss share of applicable building-fire loss (2.93%) approximates the NFPA statement of about 3% for structure fires."))'''
assert old_j04 in chk, "J04 block not found"
chk = chk.replace(old_j04, new_j04)
# J09
chk = chk.replace(
    'and has("+20.13 points, equivalent to 366.9 excess events per year")',
    'and has("+20.13 points, an arithmetic difference of 366.9 events per year relative to the normal-use profile")')
chk = chk.replace(
    'and has("Recorded counts and loss reached 57.9% to 69.7% of external NFPA estimates, and the illustrative loss band spans 76.1-fold."))',
    'and has("Recorded counts and loss reached 57.9% to 69.7% of external NFPA estimates, and the illustrative loss skew-sensitivity band spans 76.1-fold."))')
# J11
chk = chk.replace(
    'and has("(+20.13 points) and spread beyond the room (+8.40 points), equivalent to 366.9 and 153.1 excess events per year")',
    'and has("(+20.13 points) and spread beyond the room (+8.40 points), an arithmetic difference of 366.9 and 153.1 events per year under the normal-use reference profile")')
# J14
chk = chk.replace(
    'and has("detector absence (366.9), spread beyond the room of origin (153.1) and spread beyond the building of origin (11.5)")',
    'and has("Event differences per year relative to buildings in normal use for detector absence (366.9), spread beyond the room of origin (153.1) and spread beyond the building of origin (11.5)")')
chk = chk.replace(
    'and has("(3,070 per year) and the loss band from the raw mean translation (US$138.2 million per year) to the 99% winsorized mean translation (US$1.82 million per year)")',
    'and has("(3,070 per year) and the skew-sensitivity band from the raw mean translation (US$138.2 million per year) to the 99% winsorized mean translation (US$1.82 million per year)")')

# K group: v3.3 Gate B v3.2 re-review P1/P2 fixes
k_block = '''
# ---------------------------------------------------------------- K Gate B v3.2 re-review P1/P2 fixes (v3.3)
K = "K_v33_gateB_fixes"
rec("K01", K, "P1-1: excess / Detection gap wording removed; event-difference arithmetic present",
    "Excess" not in MD and "Detection gap" not in MD
    and has("event-difference count")
    and has("arithmetic difference of 366.9 detector-absent events per year (95% CI 351.1 to 382.8) under the normal-use reference profile")
    and has("an arithmetic difference of 366.9 events per year relative to the normal-use profile"))
rec("K02", K, "P1-2: skew-sensitivity band with 99% winsorization rationale; no decision band wording",
    "decision band" not in MD and "Decision Band" not in MD
    and MD.count("skew-sensitivity band") >= 8
    and has("Winsorization at the 99th percentile (US$1,507,020) caps the top 1% of fires, which carry 63.5% of construction-phase loss")
    and has("is not a decision rule or an avoidable-loss estimate"))
rec("K03", K, "P1-3: 2024 factors national all-fire, not construction-phase specific; residual not direct measure",
    MD.count("national all-fire factors") == 3
    and has("The 2024 factors are national all-fire factors and are not construction-phase specific")
    and has("These 2024 factors are national all-fire factors rather than construction-phase-specific factors, so the residual also contains construction-phase-specific reporting and scaling differences and is not a direct measure of underreporting.")
    and MD.count("not a direct measure of underreporting") == 2)
rec("K04", K, "P2: Table 6 NFPA total row context only; scaling note non-specific",
    has("| Construction-phase fires, NFPA 2017–2021 total (context only; includes confined) | 4,440 per year | 1,778.0 per year (2019–2021) | 2.497 times |")
    and has("they are national all-fire factors and are not construction-phase specific."))
rec("K05", K, "P2: type 110 status = 1 is zero (187 of 2,002 have a status entry); status totals add up",
    DEN["summary"]["type_110"] == 2002 and DEN["summary"]["type_110_coded"] == 187
    and ct["struct_status1"] == 13877 == 13078 + 468 + 331
    and 13877 - 13078 - 468 - 331 == 0
    and has("No type 110 record had building status = 1 (187 of the 2,002 type 110 records carried a status entry).")
    and has("No type 110 record has building status = 1 (187 of the 2,002 type 110 records have a status entry), so type 110 records contribute to the record counts but not to any status-based total."))
rec("K06", K, "P2: Table 5 rounding note with unrounded sum 1,805,768,902 vs rounded 1,805.7",
    has("the unrounded annual losses sum to US$1,805,768,902 (US$1,805.8 million), whereas the rounded annual values shown sum to US$1,805.7 million.")
    and f"{t5['loss_uc']:,}" == "1,805,768,902"
    and f"{sum(round((REV[y]['loss_uc']['prop_loss'] + REV[y]['loss_uc']['cont_loss'])/1e6, 1) for y in years):.1f}" == "1805.7")
rec("K07", K, "P2: record-type composition clarification in heading, abstract and 4.1",
    has("### 3.1. Building-Status Coverage Is a Denominator Property of Record-Type Composition")
    and has("a difference that reflects record-type composition.")
    and has("completeness within the applicable denominator is a property of that composition."))
rec("K08", K, "P1/P2: Figure 4 caption uses event differences and skew-sensitivity band",
    has("(B) Event differences per year relative to buildings in normal use")
    and has("skew-sensitivity band from the raw mean translation"))
rec("K09", K, "abstract <= 200 words and no excess wording",
    len(MD.split("## Abstract\\n\\n", 1)[1].split("\\n\\n**Keywords", 1)[0].split()) <= 200
    and "excess events" not in MD.split("## Abstract\\n\\n", 1)[1].split("\\n\\n**Keywords", 1)[0])

'''
anchor = "# ---------------------------------------------------------------- summary + output"
assert anchor in chk
chk = chk.replace(anchor, k_block + anchor)
(SRC / "check_numbers_en_v3.3_Buildings.py").write_text(chk, encoding="utf-8")

# ---------------- verify_manuscript_v3_3 from v3.2
ver = (SRC / "verify_manuscript_v3_2.py").read_text(encoding="utf-8")
ver = ver.replace("Manuscript_en_v3.2_Buildings.md", "Manuscript_en_v3.3_Buildings.md")
ver = ver.replace("verify_manuscript_v3_2.json", "verify_manuscript_v3_3.json")
ver = ver.replace("(R-08 step 3, v3.2 Gate B P0/P1 fixes)", "(R-08 step 3, v3.3 Gate B v3.2 re-review P1/P2 fixes)")
ins = '''# 5b v3.3 Gate B v3.2 re-review P1/P2 fix checks
ok("v3.3 P1-1 wording", "Excess" not in md and "Detection gap" not in md and "event-difference count" in md)
ok("v3.3 P1-2 wording", "decision band" not in md and "decision band" not in md.lower() and md.count("skew-sensitivity band") >= 8)
ok("v3.3 P1-3 scaling caveat", md.count("national all-fire factors") == 3 and md.count("not a direct measure of underreporting") == 2)
ok("v3.3 P2 record-type composition", "Record-Type Composition" in md and "record-type composition" in md)
ok("v3.3 P2 type 110 zero", md.count("No type 110 record") == 2)
ok("v3.3 P2 Table 5 rounding", "US$1,805,768,902" in md and "US$1,805.7 million" in md)
ok("v3.3 P2 Table 6 context row", "NFPA 2017–2021 total (context only; includes confined)" in md)

'''
anchor_v = "# 6 tables headings & captions mapping"
assert anchor_v in ver
ver = ver.replace(anchor_v, ins + anchor_v)
(SRC / "verify_manuscript_v3_3.py").write_text(ver, encoding="utf-8")

print(json.dumps({"sha256": sha33, "bytes": len(b33), "lines": md33.count("\\n"), "chars": len(md33), "abstract_words": abs_words}, ensure_ascii=False))

if "--run" in sys.argv:
    for script in ["check_numbers_en_v3.3_Buildings.py", "verify_manuscript_v3_3.py"]:
        r = subprocess.run([sys.executable, str(SRC / script)], capture_output=True, text=True)
        print("=== RUN", script, "exit", r.returncode)
        print(r.stdout[-2500:])
        print(r.stderr[-2500:])
