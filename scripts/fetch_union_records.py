# -*- coding: utf-8 -*-
"""Fetch individual union records (STRUC_STAT='1' OR PROP_USE='981') among applicable
building fires (INC_TYPE='111', AID not 3/4/5, status recorded), 2019-2025."""
import urllib.request, urllib.parse, json, sys, os, time

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "uc981_union_records.json")
YEARS = list(range(2019, 2026))
APPL = "INC_TYPE='111' AND AID NOT IN ('3','4','5')"
BASE = APPL + " AND STRUC_STAT IS NOT NULL AND STRUC_STAT<>''"
WHERE = BASE + " AND (STRUC_STAT='1' OR PROP_USE='981')"
FIELDS = "OBJECTID,STRUC_STAT,PROP_USE,FIRE_SPRD,DETECTOR,AES_PRES,PROP_LOSS,CONT_LOSS,INC_TYPE,AID"


def svc(y):
    if y == 2021:
        return "https://services.arcgis.com/XG15cJAlne2vxtgt/arcgis/rest/services/NFIRS_PDR_Light_2021/FeatureServer/0/query"
    return f"https://services.arcgis.com/XG15cJAlne2vxtgt/arcgis/rest/services/NFIRS_PDR_Light_Service_{y}/FeatureServer/0/query"


def post(y, body, timeout=60):
    data = urllib.parse.urlencode(body).encode()
    req = urllib.request.Request(svc(y), data=data, headers={"Content-Type": "application/x-www-form-urlencoded", "User-Agent": "Mozilla/5.0"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                obj = json.load(r)
            if "error" in obj:
                raise RuntimeError(str(obj["error"])[:200])
            return obj
        except Exception as e:
            if attempt == 2:
                raise
            time.sleep(2 + attempt * 2)


def count(y):
    r = post(y, {"f": "json", "where": WHERE, "returnCountOnly": "true"})
    return r["count"]


recs = []
for Y in YEARS:
    total = count(Y)
    got = 0
    offset = 0
    while got < total:
        r = post(Y, {
            "f": "json", "where": WHERE, "outFields": FIELDS, "returnGeometry": "false",
            "resultOffset": str(offset), "resultRecordCount": "1000", "orderByFields": "OBJECTID",
        })
        batch = [f["attributes"] for f in r.get("features", [])]
        for b in batch:
            b["_year"] = Y
        recs.extend(batch)
        got += len(batch)
        offset += len(batch)
        print(Y, "page", len(batch), "got", got, "/", total, flush=True)
        if not batch:
            break
    if got != total:
        print("WARN", Y, "got", got, "total", total, flush=True)

json.dump(recs, open(OUT, "w", encoding="utf-8"), ensure_ascii=False)
print("saved", len(recs), flush=True)
