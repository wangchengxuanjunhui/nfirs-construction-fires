# -*- coding: utf-8 -*-
"""External-reconciliation counts from NFIRS PDR Lite feature services (2019-2025).

For each year: structure fires by incident type (all AID), with applicable AID
filter (AID not in 3,4,5), and all-fire counts with/without AID filter.
Saves to reconcile_counts.json incrementally.
"""
import urllib.request
import urllib.parse
import json
import sys
import time
import os

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_PATH = os.path.join(OUT_DIR, "reconcile_counts.json")
YEARS = list(range(2019, 2026))
NO_AID = "(AID NOT IN ('3','4','5') OR AID IS NULL OR AID='')"


def svc(y):
    if y == 2021:
        return "https://services.arcgis.com/XG15cJAlne2vxtgt/arcgis/rest/services/NFIRS_PDR_Light_2021/FeatureServer/0/query"
    return f"https://services.arcgis.com/XG15cJAlne2vxtgt/arcgis/rest/services/NFIRS_PDR_Light_Service_{y}/FeatureServer/0/query"


def post(y, body, timeout=60):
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
            print(f"  retry {attempt+1} y={y}: {repr(e)[:150]}", flush=True)
            time.sleep(2 + attempt * 2)
    raise RuntimeError(f"query failed y={y}: {last}")


def count(y, where, tag=""):
    obj, el = post(y, {"f": "json", "where": where, "returnCountOnly": "true"})
    if "count" not in obj:
        raise RuntimeError(f"count error y={y} {tag}: {str(obj)[:200]}")
    if el > 10:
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
    if el > 10:
        print(f"    slow [{tag}] {el}s", flush=True)
    return {str(f["attributes"].get(field)): f["attributes"]["n"] for f in obj["features"]}


agg = {}
if os.path.exists(OUT_PATH):
    try:
        agg = json.load(open(OUT_PATH, encoding="utf-8"))
    except Exception:
        agg = {}

for Y in YEARS:
    if str(Y) in agg and "struct_by_type_all_aid" in agg[str(Y)] and "fire_excl_aid" in agg[str(Y)]:
        print(Y, "cached, skip", flush=True)
        continue
    print(Y, "start", flush=True)
    d = {}
    d["struct_by_type_all_aid"] = group(Y, "INC_TYPE LIKE '11%'", "INC_TYPE", "struct_all")
    d["struct_by_type_no_aid"] = group(Y, "INC_TYPE LIKE '11%' AND " + NO_AID, "INC_TYPE", "struct_noaid")
    d["fire_excl_aid"] = count(Y, "INC_TYPE LIKE '1%' AND " + NO_AID, "fire_noaid")
    d["fire_all_aid"] = count(Y, "INC_TYPE LIKE '1%'", "fire_all")
    agg[str(Y)] = d
    json.dump(agg, open(OUT_PATH, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(Y, "struct_types", sum(d["struct_by_type_all_aid"].values()), "no_aid", sum(d["struct_by_type_no_aid"].values()),
          "fire_noaid", d["fire_excl_aid"], "fire_all", d["fire_all_aid"], flush=True)

print("done", flush=True)
