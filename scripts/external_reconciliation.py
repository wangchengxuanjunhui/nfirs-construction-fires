# -*- coding: utf-8 -*-
"""External reconciliation: our NFIRS counts vs NFPA / USFA published estimates.

Reads:
  - sources/* (downloaded 2026-12-26; sha256 recorded)
  - reconcile_counts.json (queries against NFIRS PDR Lite feature services)
  - upgrade_stats.json (annual applicable / under-construction counts)
  - uc981_aggregate.json (status=1 by incident type, property-use 981 audit)
Writes external_reconciliation.json.
"""
import os
import re
import json
import hashlib
import fitz

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, "sources")
OUT = os.path.join(BASE, "external_reconciliation.json")

EXPECTED = {
    "nfpa_construction_report.pdf": "https://content.nfpa.org/-/media/Project/Storefront/Catalog/Files/Research/NFPA-Research/Building-and-life-safety/osFiresInStructuresUnderConstruction.pdf",
    "nfpa_construction_tables.pdf": "https://content.nfpa.org/-/media/Project/Storefront/Catalog/Files/Research/NFPA-Research/Building-and-life-safety/osStructuresUnderConstructionTables.pdf",
    "nfpa_fireloss_2024.pdf": "https://content.nfpa.org/-/media/Project/Storefront/Catalog/Files/Research/NFPA-Research/US-Fire-Problem/osFireLoss.pdf",
    "usfa_residential_fires.html": "https://www.usfa.fema.gov/data-insights/nfirs/archive/residential-fires/",
    "usfa_nonresidential_fires.html": "https://www.usfa.fema.gov/data-insights/nfirs/archive/non-residential-fires/",
    "usfa_statistics.html": "https://www.usfa.fema.gov/statistics/",
    "usfa_national_estimate_methodology.pdf": "https://www.usfa.fema.gov/downloads/pdf/statistics/national_estimate_methodology.pdf",
    "nfpa_methodology_2024_survey.pdf": "https://content.nfpa.org/-/media/Project/Storefront/Catalog/Files/Research/NFPA-Research/PDFs/MethodologyForFireLoss.pdf",
    "nfpa_how_estimates_home_structure.pdf": "https://content.nfpa.org/-/media/Project/Storefront/Catalog/Files/Research/NFPA-Research/PDFs/HowNationalEstimatesAreCalculatedForHomeStructureFires.pdf",
    "usfa_access_nfirs_data.html": "https://www.usfa.fema.gov/data-insights/nfirs/data/",
}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def pdf_pages(path):
    doc = fitz.open(path)
    return [pg.get_text() for pg in doc]


def html_text(path):
    raw = open(path, "rb").read().decode("utf-8", "ignore")
    t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", raw, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"\s+", " ", t)
    return t


def find_page(pages, needle):
    for i, t in enumerate(pages):
        if needle in t:
            return i + 1
    return None


# ---------------------------------------------------------------- manifest
manifest = {}
for fn, url in EXPECTED.items():
    p = os.path.join(SRC, fn)
    manifest[fn] = {
        "url": url,
        "bytes": os.path.getsize(p),
        "sha256": sha256(p),
        "accessed": "2026-12-26",
    }

# ---------------------------------------------------------------- NFPA construction
rep = pdf_pages(os.path.join(SRC, "nfpa_construction_report.pdf"))
def norm(s):
    return re.sub(r"\s+", " ", s).strip()

headline_page = None
for i, t in enumerate(rep):
    if "4,440 fires in structures under construction per year" in norm(t):
        headline_page = i + 1
        break
assert headline_page is not None, "NFPA headline sentence not found"
nfpa_report = {
    "authors": "Richard Campbell",
    "date": "October 2023",
    "pages": len(rep),
    "headline_sentence": "From 2017 to 2021, local fire departments responded to an estimated average of 4,440 fires in structures under construction per year. These fires caused an annual average of five civilian deaths, 59 civilian injuries, and $370 million in direct property damage.",
    "share_sentence": "Only 1 percent of all the reported structure fires were in structures under construction, but these fires accounted for 3 percent of the direct property damage in structure fires.",
    "residential_sentence": "Three of every four fires (76 percent) in structures under construction involved residential properties.",
    "page_of_headline": headline_page,
    "local_copy": "sources/nfpa_construction_report.pdf",
}

# supporting tables
tab = pdf_pages(os.path.join(SRC, "nfpa_construction_tables.pdf"))
tot_page = None
for i, t in enumerate(tab):
    if "Total Fires" in t and "3,070" in t and "1,370" in t:
        tot_page = i + 1
        break
assert tot_page is not None
tpage = tab[tot_page - 1]
m = re.search(r"Total Fires\s*\n\s*4,440\s*\n.*?\nNon-confined\s*\n\s*3,070\s*\n.*?\nConfined\s*\n\s*1,370", tpage.replace("\r", ""), flags=re.S)
# fall back: verify the individual tokens exist on that page
assert "4,440" in tpage and "3,070" in tpage and "1,370" in tpage
mf = re.search(r"Non-confined\s+3,070\s*\(69%\)", tpage)
cf = re.search(r"Confined\s+1,370\s*\(31%\)", tpage)
assert mf and cf

# Table 2 year rows 2017-2021
yr_page = tab[3]
yr_rows = {}
for yr in range(2017, 2022):
    mm = re.search(rf"\n{yr}\s*\n([\d,]+)\s*\n", yr_page)
    if mm:
        yr_rows[str(yr)] = int(mm.group(1).replace(",", ""))
assert yr_rows == {"2017": 4000, "2018": 4300, "2019": 4600, "2020": 4800, "2021": 4500}, yr_rows
nfpa_tables = {
    "page_of_total_split": tot_page,
    "printed_page_of_total_split": tot_page - 1,
    "total_fires": 4440,
    "non_confined": int(mf.group(0).split()[1].replace(",", "")),
    "confined": int(cf.group(0).split()[1].replace(",", "")),
    "non_confined_pct": 69,
    "confined_pct": 31,
    "table2_years": yr_rows,
    "table2_mean_2017_2021": sum(yr_rows.values()) / 5,
    "table2_mean_2019_2021": sum(v for k, v in yr_rows.items() if k >= "2019") / 3,
    "residential_2017_2021": 3370,
    "residential_share_pct": 76,
    "deaths": 5,
    "injuries": 59,
    "property_damage_million": 370,
    "method_note": "Estimates were derived from the US Fire Administration's National Fire Incident Reporting System (NFIRS) and NFPA's annual fire department experience survey and include proportional shares of unknown or missing data.",
    "intro_year_quirk": "The supporting-tables introduction says '2016 to 2020 annual averages' (a leftover from the previous edition), while the report text (October 2023), Table 1 and Table 2 headings and the 2017-2021 year rows are labelled '2017-2021 Annual Averages'. Treated as a typographical residue; the 2017-2021 period is used throughout.",
    "local_copy": "sources/nfpa_construction_tables.pdf",
}

# ---------------------------------------------------------------- NFPA Fire Loss 2024
fl = pdf_pages(os.path.join(SRC, "nfpa_fireloss_2024.pdf"))
fltxt = "\n".join(fl)
assert "1,388,000" in fltxt and "470,500" in fltxt and "351,000" in fltxt and "119,500" in fltxt
assert "3,920" in fltxt and "11,780" in fltxt
nfpa_fireloss = {
    "authors": "Shelby Hall",
    "date": "November 2025",
    "total_fires_2024": 1388000,
    "structure_fires_2024": 470500,
    "residential_structure_fires_2024": 351000,
    "nonresidential_structure_fires_2024": 119500,
    "civilian_deaths_2024": 3920,
    "civilian_injuries_2024": 11780,
    "property_loss_million_2024": 19086,
    "structure_deaths_2024": 3170,
    "structure_injuries_2024": 10335,
    "structure_loss_million_2024": 15305,
    "residential_structure_deaths_2024": 3000,
    "residential_structure_injuries_2024": 9330,
    "residential_structure_loss_million_2024": 11690,
    "nonresidential_structure_deaths_2024": 170,
    "nonresidential_structure_injuries_2024": 1020,
    "nonresidential_structure_loss_million_2024": 3615,
    "local_copy": "sources/nfpa_fireloss_2024.pdf",
}

# ---------------------------------------------------------------- USFA summaries
res_html = html_text(os.path.join(SRC, "usfa_residential_fires.html"))
non_html = html_text(os.path.join(SRC, "usfa_nonresidential_fires.html"))
stat_raw = open(os.path.join(SRC, "usfa_statistics.html"), "rb").read().decode("utf-8", "ignore")
stat_html = html_text(os.path.join(SRC, "usfa_statistics.html"))
for s in ["343,000 fires", "2,975 deaths", "9,225 injuries", "$11,561,100,000"]:
    assert s in res_html, s
for s in ["111,900 fires", "150 deaths", "950 injuries", "$3,473,800,000"]:
    assert s in non_html, s
# The raw statistics page carries 343,000 and 111,900 in HTML; the 10-year series table
# is loaded client-side and was read from the rendered page (web fetch, 2026-12-26).
assert "343,000" in stat_raw and "111,900" in stat_raw
assert "1,414,191" in stat_raw  # widget figure that conflicts with the series table

usfa = {
    "residential_2024": {"fires": 343000, "deaths": 2975, "injuries": 9225, "dollar_loss": 11561100000},
    "nonresidential_2024": {"fires": 111900, "deaths": 150, "injuries": 950, "dollar_loss": 3473800000},
    "total_fires_2024": 1388000,
    "total_deaths_2024": 3920,
    "total_injuries_2024": 11780,
    "total_dollar_loss_2024": 19086000000,
    "statistics_page_series_table_2024": {
        "fires": 1388000,
        "deaths": 3920,
        "injuries": 11780,
        "dollar_loss": 19086000000,
        "read_from": "rendered https://www.usfa.fema.gov/statistics/ (web_fetch, 2026-12-26); table loaded client-side, not present in raw HTML",
        "agrees_with_nfpa_fireloss": True,
    },
    "statistics_page_trend_widget_note": "The Statistics page also shows a trend widget with 2024 Fires = 1,414,191 (and $21.3 billion loss), which differs from the series table (1,388,000 fires; $19,086,000,000). The series table agrees with NFPA Fire Loss in the United States During 2024 (1,388,000 fires), so the series table is used and the widget figure is not.",
    "sources": ["usfa_residential_fires.html", "usfa_nonresidential_fires.html", "usfa_statistics.html"],
}

usfa["residential_plus_nonresidential_fires"] = usfa["residential_2024"]["fires"] + usfa["nonresidential_2024"]["fires"]
usfa["residential_plus_nonresidential_deaths"] = usfa["residential_2024"]["deaths"] + usfa["nonresidential_2024"]["deaths"]
usfa["residential_plus_nonresidential_injuries"] = usfa["residential_2024"]["injuries"] + usfa["nonresidential_2024"]["injuries"]
usfa["residential_plus_nonresidential_loss"] = usfa["residential_2024"]["dollar_loss"] + usfa["nonresidential_2024"]["dollar_loss"]

# ---------------------------------------------------------------- methodology docs
meth = pdf_pages(os.path.join(SRC, "usfa_national_estimate_methodology.pdf"))
mtxt = "\n".join(meth)
assert "Formula 1" in mtxt and "NFPA estimate of structure fires" in mtxt
usfa_method = {
    "title": "USFA National Estimates Methodology for Building Fires and Losses, August 2012",
    "formula_1": "National Estimate of Building Fires = NFIRS raw count of building fires / NFIRS raw count of structure fires * NFPA estimate of structure fires",
    "page_formula_1": find_page(meth, "Formula 1"),
    "source": "usfa_national_estimate_methodology.pdf",
    "note": "USFA scales the NFPA survey structure-fire estimate by the NFIRS building/structure ratio; national estimates are not raw NFIRS tallies.",
}

nfpa_meth = pdf_pages(os.path.join(SRC, "nfpa_methodology_2024_survey.pdf"))
nmtxt = "\n".join(nfpa_meth)
assert "8.7 percent" in nmtxt and "1,968" in nmtxt
nfpa_survey = {
    "title": "Methodology used for calculating national estimates from NFPA's 2024 fire experience survey (November 2025)",
    "responses": 1968,
    "sample_size": 22393,
    "response_rate_pct": 8.7,
    "population_protected_million": 88.5,
    "population_share_pct": 26,
    "estimate_fires_2024": 1388000,
    "estimate_fires_range_2024": "1,357,000 to 1,419,000",
    "estimate_deaths_2024": 3920,
    "estimate_injuries_2024": 11780,
    "estimate_property_loss_2024": "$19.1 billion",
    "source": "nfpa_methodology_2024_survey.pdf",
}

nfpa_how = pdf_pages(os.path.join(SRC, "nfpa_how_estimates_home_structure.pdf"))
nhtxt = "\n".join(nfpa_how)
nh_norm = norm(nhtxt)
assert "Roughly two- thirds of U.S. fire departments participate" in nh_norm
assert "Reports for incidents in which mutual aid was given are excluded from NFPA" in nh_norm
nfpa_est_doc = {
    "title": "How NFPA's National Estimates Are Calculated for Home Structure Fires",
    "quote_participation": "Roughly two-thirds of U.S. fire departments participate, although not all of these departments provide data every year.",
    "quote_scaling": "Scaling ratios are obtained by comparing NFPA's projected totals of residential structure fires, non-residential structure fires, vehicle fires, and outside and other fires, and associated civilian deaths, civilian injuries, and direct property damage with comparable totals in NFIRS.",
    "quote_mutual_aid": "Estimates of specific fire problems and circumstances are obtained by multiplying the NFIRS data by the scaling ratios. Reports for incidents in which mutual aid was given are excluded from NFPA's analyses.",
    "quote_unknowns": "For most fields other than Property Use and Incident Type, NFPA allocates unknown data proportionally among known data.",
    "source": "nfpa_how_estimates_home_structure.pdf",
}

acc_html = html_text(os.path.join(SRC, "usfa_access_nfirs_data.html"))
assert "2025 was the last year for which the NFIRS PDR was produced" in acc_html
assert "is not a proper use of the PDR" in acc_html
usfa_access = {
    "quote_sunset": "Beginning in January 2026, NFIRS was decommissioned and all fire department reporting moved to the National Emergency Response Information System (NERIS). Therefore, 2025 was the last year for which the NFIRS PDR was produced.",
    "quote_raw_data": "Using raw NFIRS data as a count of fires and associated deaths, injuries and dollar loss is not a proper use of the PDR.",
    "source": "usfa_access_nfirs_data.html",
}

# ---------------------------------------------------------------- our counts
rc = json.load(open(os.path.join(BASE, "reconcile_counts.json"), encoding="utf-8"))
us = json.load(open(os.path.join(BASE, "upgrade_stats.json"), encoding="utf-8"))
u981 = json.load(open(os.path.join(BASE, "uc981_aggregate.json"), encoding="utf-8"))

annual = []
CONF = ["113", "114", "115", "116", "117", "118"]
for row in us["annual"]:
    y = str(row["year"])
    d = rc[y]
    allt = {k: int(v) for k, v in d["struct_by_type_all_aid"].items()}
    noa = {k: int(v) for k, v in d["struct_by_type_no_aid"].items()}
    annual.append({
        "year": row["year"],
        "applicable_building_fires_111_reporting": row["applicable"],
        "construction_111_reporting": row["uc"],
        "construction_share_applicable": row["share"],
        "structure_all_aid": sum(allt.values()),
        "structure_no_aid": sum(noa.values()),
        "building_incl_confined_no_aid": int(noa.get("111", 0) + noa.get("112", 0) + sum(noa.get(c, 0) for c in CONF)),
        "building_111_112_no_aid": int(noa.get("111", 0) + noa.get("112", 0)),
        "type111_all_aid": allt.get("111", 0),
        "type112_all_aid": allt.get("112", 0),
        "confined_all_aid": sum(allt.get(c, 0) for c in CONF),
        "type110_all_aid": allt.get("110", 0),
        "fires_all_aid": d["fire_all_aid"],
        "fires_no_aid": d["fire_excl_aid"],
    })

tot = us["totals"]
uc_by_year = [a["construction_111_reporting"] for a in annual]
app_by_year = [a["applicable_building_fires_111_reporting"] for a in annual]
our = {
    "years": [a["year"] for a in annual],
    "annual": annual,
    "applicable_total_2019_2025": tot["applicable"],
    "uc_total_2019_2025": tot["uc"],
    "uc_per_year_2019_2025": tot["uc"] / 7,
    "uc_per_year_2019_2021": sum(uc_by_year[:3]) / 3,
    "uc_total_2019_2021": sum(uc_by_year[:3]),
    "applicable_2019_2021": sum(app_by_year[:3]),
    "share_2019_2025_pct": 100 * tot["uc"] / tot["applicable"],
    "share_2019_2021_pct": 100 * sum(uc_by_year[:3]) / sum(app_by_year[:3]),
    "uc_share_wilson_2019_2025": tot["uc_share"],
    "uc_loss_usd_2019_2025": tot["loss_uc_usd"],
    "loss_share_uc_pct": 100 * tot["loss_share_uc"],
}
# structure-fire records with STRUC_STAT=1 by incident type (all AID), sum over years from uc981 annual
s1_by_type = {}
for y, dd in u981.items():
    for r in dd["struct_status1_by_inctype"]:
        # group() returns list of dicts? inspect structure
        k = r.get("INC_TYPE") if isinstance(r, dict) else None
        n = r.get("n") if isinstance(r, dict) else None
        if k is None:
            continue
        s1_by_type[str(k)] = s1_by_type.get(str(k), 0) + int(n)
if not s1_by_type:
    # handle dict form
    for y, dd in u981.items():
        g = dd.get("struct_status1_by_inctype")
        if isinstance(g, dict):
            for k, n in g.items():
                s1_by_type[str(k)] = s1_by_type.get(str(k), 0) + int(n)
        elif isinstance(g, list):
            for r in g:
                s1_by_type[str(r.get("INC_TYPE"))] = s1_by_type.get(str(r.get("INC_TYPE")), 0) + int(r.get("n", 0))
our["struct_status1_by_inctype_2019_2025"] = s1_by_type
our["struct_status1_total_2019_2025"] = sum(s1_by_type.values())
our["struct_status1_per_year_2019_2025"] = sum(s1_by_type.values()) / 7 if s1_by_type else None

# ---------------------------------------------------------------- reconciliation arithmetic
y24 = next(a for a in annual if a["year"] == 2024)
y19_21 = [a for a in annual if a["year"] in (2019, 2020, 2021)]

scal = {
    "usfa_building_total_2024": usfa["residential_plus_nonresidential_fires"],
    "nfpa_structure_2024": nfpa_fireloss["structure_fires_2024"],
    "our_structure_no_aid_2024": y24["structure_no_aid"],
    "our_building_incl_confined_no_aid_2024": y24["building_incl_confined_no_aid"],
    "our_type111_reporting_2024": y24["applicable_building_fires_111_reporting"],
    "our_structure_all_aid_2024": y24["structure_all_aid"],
    "scale_structure_2024": nfpa_fireloss["structure_fires_2024"] / y24["structure_no_aid"],
    "scale_usfa_building_2024": usfa["residential_plus_nonresidential_fires"] / y24["building_incl_confined_no_aid"],
    "scale_total_fires_2024": nfpa_fireloss["total_fires_2024"] / y24["fires_no_aid"],
}
# USFA building vs NFPA structure ratio (definitional bridge)
scal["usfa_building_over_nfpa_structure_2024"] = usfa["residential_plus_nonresidential_fires"] / nfpa_fireloss["structure_fires_2024"]
scal["usfa_res_over_nfpa_res_structure_2024"] = usfa["residential_2024"]["fires"] / nfpa_fireloss["residential_structure_fires_2024"]
scal["usfa_nonres_over_nfpa_nonres_structure_2024"] = usfa["nonresidential_2024"]["fires"] / nfpa_fireloss["nonresidential_structure_fires_2024"]
scal["nfpa_structure_over_our_structure_all_aid_2024"] = nfpa_fireloss["structure_fires_2024"] / y24["structure_all_aid"]

uc = {
    "nfpa_total_2017_2021": 4440,
    "nfpa_nonconfined_2017_2021": nfpa_tables["non_confined"],
    "nfpa_confined_2017_2021": nfpa_tables["confined"],
    "nfpa_mean_2019_2021_from_table2": nfpa_tables["table2_mean_2019_2021"],
    "our_uc_2019_2021_per_year": our["uc_per_year_2019_2021"],
    "our_uc_2019_2025_per_year": our["uc_per_year_2019_2025"],
    "ratio_nfpa_total_to_our_2019_2021": 4440 / our["uc_per_year_2019_2021"],
    "ratio_nfpa_nonconfined_to_our_2019_2021": nfpa_tables["non_confined"] / our["uc_per_year_2019_2021"],
    "ratio_nfpa_total_to_our_2019_2025": 4440 / our["uc_per_year_2019_2025"],
    "ratio_nfpa_nonconfined_to_our_2019_2025": nfpa_tables["non_confined"] / our["uc_per_year_2019_2025"],
    "expected_uc_if_scaled_structure": our["uc_per_year_2019_2021"] * scal["scale_structure_2024"],
    "expected_uc_if_scaled_usfa_building": our["uc_per_year_2019_2021"] * scal["scale_usfa_building_2024"],
    "nfpa_nonconfined_over_scaled_structure": nfpa_tables["non_confined"] / (our["uc_per_year_2019_2021"] * scal["scale_structure_2024"]),
}
# alternative: all structure status=1 records (any type, all AID) 2019-2025 per year
if our["struct_status1_per_year_2019_2025"]:
    uc["all_struct_status1_per_year_2019_2025"] = our["struct_status1_per_year_2019_2025"]
    uc["ratio_nfpa_nonconfined_to_all_struct_status1"] = nfpa_tables["non_confined"] / our["struct_status1_per_year_2019_2025"]
    uc["ratio_nfpa_total_to_all_struct_status1"] = 4440 / our["struct_status1_per_year_2019_2025"]
uc["note"] = ("Comparing like with like: the NFPA total 4,440/yr includes 1,370 confined fires (31%) which do not "
              "carry the Structure Fire Module building-status field in NFIRS; the non-confined component 3,070/yr "
              "is the comparator for the type-111 denominator. After scaling by the overall national-estimate factor "
              "(1.46-1.54 for all fires / structure fires in 2024), the raw construction-phase count is of the same "
              "order as the NFPA non-confined estimate; the remaining gap to 4,440 is the confined component.")

derived = {
    "nfpa_uc_confined_share_pct": 100 * nfpa_tables["confined"] / 4440,
    "nfpa_uc_nonconfined_share_pct": 100 * nfpa_tables["non_confined"] / 4440,
    "nfpa_uc_table2_mean_2019_2021": round(nfpa_tables["table2_mean_2019_2021"], 1),
    "ratio_nfpa_uc_2019_2021_mean_to_our_2019_2021": round(4633.333 / our["uc_per_year_2019_2021"], 2),
    "usfa_building_total_deaths_2024": usfa["residential_2024"]["deaths"] + usfa["nonresidential_2024"]["deaths"],
    "usfa_building_total_injuries_2024": usfa["residential_2024"]["injuries"] + usfa["nonresidential_2024"]["injuries"],
    "usfa_building_total_loss_2024": usfa["residential_2024"]["dollar_loss"] + usfa["nonresidential_2024"]["dollar_loss"],
    "our_aid_given_share_type111_2024_pct": 100 * (y24["type111_all_aid"] - y24["applicable_building_fires_111_reporting"]) / y24["type111_all_aid"],
    "our_aid_given_share_structure_2024_pct": 100 * (y24["structure_all_aid"] - y24["structure_no_aid"]) / y24["structure_all_aid"],
    "our_type111_over_structure_no_aid_2024_pct": 100 * y24["applicable_building_fires_111_reporting"] / y24["structure_no_aid"],
    "our_building_incl_confined_no_aid_vs_usfa_pct": 100 * y24["building_incl_confined_no_aid"] / usfa["residential_plus_nonresidential_fires"],
    "nfpa_nonconfined_minus_scaled_structure_2019_2021": round(nfpa_tables["non_confined"] - our["uc_per_year_2019_2021"] * scal["scale_structure_2024"], 1),
    "nfpa_nonconfined_minus_scaled_usfa_building_2019_2021": round(nfpa_tables["non_confined"] - our["uc_per_year_2019_2021"] * scal["scale_usfa_building_2024"], 1),
    "pu981_confined_2019_2025": 956,
    "pu981_confined_per_year_2019_2025": round(956 / 7, 1),
    "all_struct_status1_per_year_2019_2025": round(our["struct_status1_per_year_2019_2025"], 1),
    "all_struct_status1_111": s1_by_type.get("111"),
    "all_struct_status1_112": s1_by_type.get("112"),
    "all_struct_status1_confined": sum(s1_by_type.get(c, 0) for c in CONF),
}

result = {
    "created": "2026-12-26",
    "project": "Construction-phase fires (FISJ-D-26-01296) - external reconciliation",
    "sources": manifest,
    "nfpa_construction": nfpa_report,
    "nfpa_construction_tables": nfpa_tables,
    "nfpa_fireloss_2024": nfpa_fireloss,
    "usfa_2024": usfa,
    "usfa_methodology": usfa_method,
    "nfpa_survey_methodology": nfpa_survey,
    "nfpa_estimates_how": nfpa_est_doc,
    "usfa_access_nfirs": usfa_access,
    "our_nfirs_counts": our,
    "scaling_comparison_2024": scal,
    "construction_reconciliation": uc,
    "derived_for_text": derived,
}

json.dump(result, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", OUT, os.path.getsize(OUT))
print(json.dumps(scal, ensure_ascii=False, indent=1))
print(json.dumps(uc, ensure_ascii=False, indent=1))
