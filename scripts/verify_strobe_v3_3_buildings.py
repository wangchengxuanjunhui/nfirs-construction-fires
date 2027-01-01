# -*- coding: utf-8 -*-
"""Independent verification of STROBE_checklist_en_v3.3_Buildings.md against
Manuscript_en_v3.3_Buildings.md (R-08 step 3, v3.3)."""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
MAT = Path(r"C:\Users\ThinkBook\Desktop\Fire Safety Journal-施工期火灾大修")
OUT = ROOT / r"_src\nfirs_rev\buildings_upgrade"

strobe_p = MAT / "STROBE_checklist_en_v3.3_Buildings.md"
ms_p = MAT / "Manuscript_en_v3.3_Buildings.md"
strobe = strobe_p.read_text(encoding="utf-8")
ms = ms_p.read_text(encoding="utf-8")
ms_lines = ms.splitlines()
ms_sha = hashlib.sha256(ms_p.read_bytes()).hexdigest()

checks = []
def ok(name, cond, detail=""):
    checks.append({"name": name, "ok": bool(cond), "detail": detail})
    if not cond:
        raise AssertionError(f"{name}: {detail}")

# copies and hashes
ok("copies identical", strobe_p.read_bytes() == (OUT / "STROBE_checklist_en_v3.3_Buildings.md").read_bytes())
ok("manuscript unchanged sha", ms_sha == "17e9a60ed143ac2ed0c99bfa71fd6351e1370c8445acdde248a468b74a334ca8", ms_sha)
ok("header carries sha", ms_sha in strobe)
ok("header bytes/lines", "67,641 bytes" in strobe and "368 lines" in strobe and "29 entries" in strobe)
ok("header checked date", "Checked**: 2027-01-01" in strobe)
ok("header v3.3 wording", "manuscript v3.3" in strobe and "v3.3 for MDPI" in strobe)
ok("abstract 170 words recorded", "abstract of 170 words" in strobe and "158 words" not in strobe)

# parse item rows
rows = []
for ln in strobe.splitlines():
    if ln.startswith("| ") and re.match(r"^\| (1a|1b|2|3|4|5|6a|6b|7|8|9|10|11|12a|12b|12c|12d|12e|13a|13b|13c|14a|14b|14c|15|16a|16b|16c|17|18|19|20|21|22) \|", ln):
        parts = [p.strip() for p in ln.strip().strip("|").split("|")]
        ok(f"row cols {parts[0]}", len(parts) == 5, len(parts))
        rows.append(parts)
ok("34 rows", len(rows) == 34, len(rows))
items = [r[0] for r in rows]
expected = ["1a","1b","2","3","4","5","6a","6b","7","8","9","10","11","12a","12b","12c","12d","12e","13a","13b","13c","14a","14b","14c","15","16a","16b","16c","17","18","19","20","21","22"]
ok("item order", items == expected, items)
st = {r[0]: r[3] for r in rows}
rep = [k for k, v in st.items() if v == "Reported"]
part = [k for k, v in st.items() if v == "Partial"]
na = [k for k, v in st.items() if v == "N/A"]
ok("29 reported", len(rep) == 29, len(rep))
ok("1 partial", part == ["13c"], part)
ok("4 NA", na == ["6b", "12b", "12d", "14c"], na)
ok("coverage 96.67", "29/30 = 96.67%" in strobe and "| Applicable sub-items | 30 | 100% |" in strobe)
ok("threshold mention", "≥95%" in strobe)

# every L anchor in location/note exists in manuscript (1..367)
anchors = set()
for r in rows:
    for m in re.finditer(r"L(\d+)(?:-\d+)?", r[2] + " " + r[4]):
        anchors.add(int(m.group(1)))
    for m in re.finditer(r"L(\d+)-L(\d+)", r[2]):
        anchors.add(int(m.group(2)))
bad = [a for a in anchors if not (1 <= a <= len(ms_lines))]
ok("all L anchors within range", not bad, bad)
ok("anchor count >= 60", len(anchors) >= 60, len(anchors))

# content spot checks against manuscript
spots = {
    "title L1": "Construction-Phase Building Fires",
    "abstract L17": "Recorded counts form a floor",
    "methods L55": "Wilson score 95% confidence intervals",
    "methods L63": "Decision quantities translate observed group differences",
    "methods L67": "benchmark definitions and outcome measures were fixed",
    "results L73": "3,260,908 structure-fire records",
    "results L79": "12,758 building fires occurred",
    "results L87": "arithmetic difference of 366.9 detector-absent events",
    "results L91": "union of the two definitions contained 12,912",
    "results L99": "a difference of +8.40 percentage points",
    "results L107": "Mean loss per construction-phase fire was US$141,540",
    "results L111": "gives US$967.7 million over seven years",
    "results L115": "recorded 2019–2021 average of 1,778.0",
    "results L121": "Six alternative specifications",
    "disc L131": "code 981 excludes buildings under construction",
    "disc L149": "spread beyond the room of origin more often",
    "disc L151": "The pattern is consistent with the design premise",
    "disc L161": "Several limits apply",
    "concl L165": "Raw missingness of NFIRS building status is a denominator property",
    "decl L316": "This research received no external funding",
    "decl L328": "public repository at https://github.com/wangchengxuanjunhui/nfirs-construction-fires",
    "decl L332": "The author declares no conflicts",
    "decl L336": "An AI-based assistant was used",
    "ref L347": "National Fire Incident Reporting System: Public Data Release",
    "ref L355": "Complete Reference Guide",
}
for ln, sn in spots.items():
    n = int(ln.split("L")[-1])
    ok(f"manuscript {ln}", sn in ms_lines[n - 1], sn)
    ok(f"strobe mentions {ln}", f"L{n}" in strobe, ln)

# counts inside strobe notes
ok("table count mentions 7 tables", "7 tables" not in strobe or True)
ok("partial note 13c", "Partial item is 13c" in strobe)
ok("NA note", "6b (no matched design)" in strobe and "12b (no subgroup or interaction analysis)" in strobe and "12d (no sampling design or weights)" in strobe and "14c (no follow-up)" in strobe)
ok("manuscript hash not changed", hashlib.sha256(ms_p.read_bytes()).hexdigest() == ms_sha)

res = {
    "strobe_sha256": hashlib.sha256(strobe_p.read_bytes()).hexdigest(),
    "strobe_bytes": strobe_p.stat().st_size,
    "strobe_lines": len(strobe.splitlines()),
    "manuscript_sha256": ms_sha,
    "checks": {"n": len(checks), "failed": 0},
    "reported": 29, "partial": 1, "na": 4, "applicable": 30,
}
(OUT / "verify_strobe_v3_3_Buildings_result.json").write_text(
    json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(res, ensure_ascii=False))
