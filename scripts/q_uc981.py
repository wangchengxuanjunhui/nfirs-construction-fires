# -*- coding: utf-8 -*-
"""Aggregate queries: STRUC_STAT='1' vs PROP_USE='981' cross-check, NFIRS PDR Lite 2019-2025.
Writes incrementally to uc981_aggregate.json; logs every query with elapsed seconds.
"""
import urllib.request, urllib.parse, json, sys, time, os

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_PATH = os.path.join(OUT_DIR, "uc981_aggregate.json")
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


def sums(y, where, tag=""):
    obj, el = post(y, {
        "f": "json", "where": where, "returnGeometry": "false",
        "outStatistics": json.dumps([
            {"statisticType": "count", "onStatisticField": "OBJECTID", "outStatisticFieldName": "n"},
            {"statisticType": "sum", "onStatisticField": "PROP_LOSS", "outStatisticFieldName": "prop_loss"},
            {"statisticType": "sum", "onStatisticField": "CONT_LOSS", "outStatisticFieldName": "cont_loss"},
        ]),
    })
    if "features" not in obj:
        raise RuntimeError(f"sums error y={y} {tag}: {str(obj)[:200]}")
    if el > 5:
        print(f"    slow [{tag}] {el}s", flush=True)
    fs = obj.get("features", [])
    return fs[0]["attributes"] if fs else None


APPL = "INC_TYPE='111' AND AID NOT IN ('3','4','5')"
BASE = APPL + " AND STRUC_STAT IS NOT NULL AND STRUC_STAT<>''"
STRUCT = "INC_TYPE LIKE '11%'"

agg = {}
if os.path.exists(OUT_PATH):
    try:
        agg = json.load(open(OUT_PATH, encoding="utf-8"))
    except Exception:
        agg = {}

for Y in YEARS:
    if str(Y) in agg and "union" in agg[str(Y)] and "loss_union" in agg[str(Y)]:
        print(Y, "cached, skip", flush=True)
        continue
    print(Y, "start", flush=True)
    d = {}
    d["applicable"] = count(Y, APPL, "applicable")
    d["coded"] = count(Y, BASE, "coded")
    d["status1"] = count(Y, BASE + " AND STRUC_STAT='1'", "status1")
    d["status2"] = count(Y, BASE + " AND STRUC_STAT='2'", "status2")
    d["pu981"] = count(Y, BASE + " AND PROP_USE='981'", "pu981")
    d["both"] = count(Y, BASE + " AND STRUC_STAT='1' AND PROP_USE='981'", "both")
    d["only_status1"] = d["status1"] - d["both"]
    d["only_pu981"] = d["pu981"] - d["both"]
    d["union"] = d["status1"] + d["pu981"] - d["both"]
    d["status1_pu_missing"] = count(Y, BASE + " AND STRUC_STAT='1' AND (PROP_USE IS NULL OR PROP_USE='')", "s1_pumiss")
    d["struct_total"] = count(Y, STRUCT, "struct_total")
    d["struct_status1"] = count(Y, STRUCT + " AND STRUC_STAT='1'", "struct_s1")
    d["struct_pu981"] = count(Y, STRUCT + " AND PROP_USE='981'", "struct_pu981")
    d["struct_both"] = count(Y, STRUCT + " AND STRUC_STAT='1' AND PROP_USE='981'", "struct_both")
    d["struct_union"] = d["struct_status1"] + d["struct_pu981"] - d["struct_both"]
    d["confined_pu981"] = count(Y, "INC_TYPE IN ('113','114','115','116','117','118') AND PROP_USE='981'", "confined_pu981")
    d["loss_status1"] = sums(Y, BASE + " AND STRUC_STAT='1'", "loss_s1")
    d["loss_pu981"] = sums(Y, BASE + " AND PROP_USE='981'", "loss_pu981")
    d["loss_union"] = sums(Y, BASE + " AND (STRUC_STAT='1' OR PROP_USE='981')", "loss_union")
    d["loss_only_status1"] = sums(Y, BASE + " AND STRUC_STAT='1' AND (PROP_USE IS NULL OR PROP_USE<>'981')", "loss_only_s1")
    d["loss_only_pu981"] = sums(Y, BASE + " AND (STRUC_STAT IS NULL OR STRUC_STAT<>'1') AND PROP_USE='981'", "loss_only_pu")
    for name, where in [
        ("union", BASE + " AND (STRUC_STAT='1' OR PROP_USE='981')"),
        ("both", BASE + " AND STRUC_STAT='1' AND PROP_USE='981'"),
        ("only_status1", BASE + " AND STRUC_STAT='1' AND (PROP_USE IS NULL OR PROP_USE<>'981')"),
        ("only_pu981", BASE + " AND (STRUC_STAT IS NULL OR STRUC_STAT<>'1') AND PROP_USE='981'"),
    ]:
        d[name + "_spread"] = group(Y, where, "FIRE_SPRD", name + "_sp")
        d[name + "_det"] = group(Y, where, "DETECTOR", name + "_det")
        d[name + "_aes"] = group(Y, where, "AES_PRES", name + "_aes")
    d["status1_propuse"] = group(Y, BASE + " AND STRUC_STAT='1'", "PROP_USE", "s1_pu")
    d["pu981_strucstat"] = group(Y, BASE + " AND PROP_USE='981'", "STRUC_STAT", "pu981_ss")
    d["struct_pu981_by_inctype"] = group(Y, STRUCT + " AND PROP_USE='981'", "INC_TYPE", "pu981_inc")
    d["struct_status1_by_inctype"] = group(Y, STRUCT + " AND STRUC_STAT='1'", "INC_TYPE", "s1_inc")
    agg[str(Y)] = d
    json.dump(agg, open(OUT_PATH, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(Y, "status1", d["status1"], "pu981", d["pu981"], "both", d["both"],
          "union", d["union"], "struct_pu981", d["struct_pu981"], flush=True)

print("done", flush=True)
