# -*- coding: utf-8 -*-
"""Read-only re-query of two auxiliary NFIRS counts used in Manuscript_fire_v1.md.

1. Raw building-status coverage among all structure-fire records (types 110-118),
   per year: STRUC_STAT is not null and not the empty string.
   Manuscript Table 1 column 10 and the 1,081,478 / 33.2% figure in Section 3.1.
2. Building fires (type 111, any AID) with STRUC_STAT = 1, per year.
   Manuscript Section 3.6: 13,078 total and 1,941 in 2024.

ArcGIS feature services, read-only group-by counts. Writes aux_counts.json.
"""
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

OUT = Path(__file__).with_name("aux_counts.json")
YEARS = list(range(2019, 2026))


def svc(y):
    if y == 2021:
        return ("https://services.arcgis.com/XG15cJAlne2vxtgt/arcgis/rest/services/"
                "NFIRS_PDR_Light_2021/FeatureServer/0/query")
    return ("https://services.arcgis.com/XG15cJAlne2vxtgt/arcgis/rest/services/"
            f"NFIRS_PDR_Light_Service_{y}/FeatureServer/0/query")


def query(y, body):
    body = dict(body)
    body["f"] = "json"
    data = urllib.parse.urlencode(body).encode()
    req = urllib.request.Request(
        svc(y), data=data,
        headers={"Content-Type": "application/x-www-form-urlencoded",
                 "User-Agent": "Mozilla/5.0"})
    last = None
    for _ in range(3):
        try:
            return json.load(urllib.request.urlopen(req, timeout=120))
        except Exception as exc:  # transient network errors only
            last = exc
            time.sleep(3)
    raise RuntimeError(f"query failed for {y}: {last!r}")


def group(y, where, field):
    r = query(y, {
        "where": where,
        "groupByFieldsForStatistics": field,
        "outStatistics": '[{"statisticType":"count","onStatisticField":"OBJECTID",'
                         '"outStatisticFieldName":"n"}]',
        "returnGeometry": "false",
    })
    if "error" in r:
        raise RuntimeError(f"ArcGIS error {y}: {r['error']}")
    return [f["attributes"] for f in r.get("features", [])]


out = {"source": "ArcGIS NFIRS PDR Lite feature services", "queried": "2026-12-26", "years": {}}
for y in YEARS:
    # raw coverage among all structure fires: STRUC_STAT not null and not ''
    rows = group(y, "INC_TYPE LIKE '11%'", "STRUC_STAT")
    total = sum(int(r["n"]) for r in rows)
    coded = sum(int(r["n"]) for r in rows
                if r.get("STRUC_STAT") not in (None, ""))
    # type 111 status=1 any AID
    rows2 = group(y, "INC_TYPE = '111'", "STRUC_STAT")
    total111 = sum(int(r["n"]) for r in rows2)
    st1_111 = sum(int(r["n"]) for r in rows2 if str(r.get("STRUC_STAT")) == "1")
    out["years"][str(y)] = {
        "structure_total": total,
        "structure_status_coded": coded,
        "raw_coverage_pct": round(100.0 * coded / total, 2) if total else None,
        "type111_total_any_aid": total111,
        "type111_status1_any_aid": st1_111,
    }
    print(y, out["years"][str(y)])

out["sum_structure_status_coded"] = sum(v["structure_status_coded"] for v in out["years"].values())
out["sum_structure_total"] = sum(v["structure_total"] for v in out["years"].values())
out["raw_coverage_total_pct"] = round(100.0 * out["sum_structure_status_coded"] / out["sum_structure_total"], 2)
out["sum_type111_status1_any_aid"] = sum(v["type111_status1_any_aid"] for v in out["years"].values())
OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("wrote", OUT, "raw_cov_total", out["raw_coverage_total_pct"],
      "status1_any_aid_total", out["sum_type111_status1_any_aid"])
