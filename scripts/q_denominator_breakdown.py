# -*- coding: utf-8 -*-
"""Denominator breakdown for Fire v2 (gate B v1 P1-1).

Counts, by year 2019-2025 and pooled, for all structure-fire records
(INC_TYPE LIKE '11%'):
  - confined fires (types 113-118)
  - type 110
  - type 112
  - type 111 by AID group (reporting department: AID NOT IN 3,4,5; assisting: AID IN 3,4,5)
  - building-status coded (STRUC_STAT non-empty) for each group
Writes denominator_breakdown.json next to this script.
"""
import json
import os
import sys
import time
import urllib.parse
import urllib.request

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "denominator_breakdown.json")
YEARS = list(range(2019, 2026))


def svc(y):
    if y == 2021:
        return "https://services.arcgis.com/XG15cJAlne2vxtgt/arcgis/rest/services/NFIRS_PDR_Light_2021/FeatureServer/0/query"
    return f"https://services.arcgis.com/XG15cJAlne2vxtgt/arcgis/rest/services/NFIRS_PDR_Light_Service_{y}/FeatureServer/0/query"


def post(y, body, timeout=45):
    data = urllib.parse.urlencode(body).encode()
    req = urllib.request.Request(
        svc(y), data=data,
        headers={"Content-Type": "application/x-www-form-urlencoded", "User-Agent": "Mozilla/5.0"},
    )
    last = None
    for attempt in range(3):
        t0 = time.time()
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                obj = json.load(r)
            el = round(time.time() - t0, 2)
            if isinstance(obj, dict) and "error" in obj:
                raise RuntimeError(str(obj["error"])[:200])
            return obj, el
        except Exception as e:
            last = e
            print(f"  retry {attempt+1} after {round(time.time()-t0,2)}s: {repr(e)[:150]}", flush=True)
            time.sleep(2 + attempt * 2)
    raise RuntimeError(f"query failed y={y}: {last}")


def count(y, where, tag=""):
    obj, el = post(y, {"f": "json", "where": where, "returnCountOnly": "true"})
    if "count" not in obj:
        raise RuntimeError(f"count error y={y} {tag}: {str(obj)[:200]}")
    if el > 5:
        print(f"    slow [{tag}] {el}s", flush=True)
    return obj["count"]


def group(y, where, field, tag=""):
    obj, el = post(y, {
        "f": "json", "where": where, "groupByFieldsForStatistics": field,
        "outStatistics": '[{"statisticType":"count","onStatisticField":"OBJECTID","outStatisticFieldName":"n"}]',
        "returnGeometry": "false",
    })
    if "features" not in obj:
        raise RuntimeError(f"group error y={y} field={field} {tag}: {str(obj)[:200]}")
    if el > 5:
        print(f"    slow [{tag}] {el}s", flush=True)
    return [dict(f["attributes"]) for f in obj["features"]]


STRUCT = "INC_TYPE LIKE '11%'"
CODED = "STRUC_STAT IS NOT NULL AND STRUC_STAT<>''"
CONFINED = "INC_TYPE IN ('113','114','115','116','117','118')"
GROUPS = {
    "confined_113_118": CONFINED,
    "type_110": "INC_TYPE='110'",
    "type_112": "INC_TYPE='112'",
    "type_111_aid_given_3_4_5": "INC_TYPE='111' AND AID IN ('3','4','5')",
    "type_111_reporting_dept": "INC_TYPE='111' AND AID NOT IN ('3','4','5')",
}

agg = {}
if os.path.exists(OUT):
    try:
        agg = json.load(open(OUT, encoding="utf-8"))
    except Exception:
        agg = {}

for Y in YEARS:
    if str(Y) in agg:
        print(Y, "cached, skip", flush=True)
        continue
    print(Y, "start", flush=True)
    d = {}
    d["structure_total"] = count(Y, STRUCT, "struct_total")
    d["structure_coded"] = count(Y, STRUCT + " AND " + CODED, "struct_coded")
    for name, where in GROUPS.items():
        d[name] = count(Y, where, name)
        d[name + "_coded"] = count(Y, where + " AND " + CODED, name + "_coded")
    d["type111_aid_group"] = group(Y, "INC_TYPE='111'", "AID", "aid_group")
    d["type111_aid_given_by_type"] = group(Y, "INC_TYPE='111' AND AID IN ('3','4','5')", "AID", "aid345")
    d["remainder_total"] = d["structure_total"] - d["confined_113_118"] - d["type_111_reporting_dept"]
    d["remainder_coded"] = d["structure_coded"] - d["type_111_reporting_dept_coded"]
    agg[str(Y)] = d
    json.dump(agg, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(Y, "struct", d["structure_total"], "applicable", d["type_111_reporting_dept"],
          "remainder", d["remainder_total"], "coded_appl", d["type_111_reporting_dept_coded"],
          "coded_rem", d["remainder_coded"], flush=True)

# pooled summary
keys = ["structure_total", "structure_coded", "confined_113_118", "confined_113_118_coded",
        "type_110", "type_110_coded", "type_112", "type_112_coded",
        "type_111_aid_given_3_4_5", "type_111_aid_given_3_4_5_coded",
        "type_111_reporting_dept", "type_111_reporting_dept_coded",
        "remainder_total", "remainder_coded"]
summary = {k: sum(agg[str(y)][k] for y in YEARS) for k in keys}
summary["years"] = YEARS
summary["check_parts_sum"] = summary["type_110"] + summary["type_112"] + summary["type_111_aid_given_3_4_5"]
agg["summary"] = summary
json.dump(agg, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(summary, ensure_ascii=False, indent=1), flush=True)
print("done", flush=True)
