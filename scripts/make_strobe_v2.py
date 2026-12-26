# -*- coding: utf-8 -*-
"""Create STROBE_checklist_fire_v2.md from the v1 checklist, remapping v1 line
numbers to v2 (v2 = v1 +2 for lines 65-182, +8 for lines >=184, unchanged <=63)."""
import re
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\Fire Safety Journal-施工期火灾大修")
v1 = (ROOT / "STROBE_checklist_fire_v1.md").read_text(encoding="utf-8")


def map_line(m):
    n = int(m.group(1))
    if n <= 63:
        return "L%d" % n
    if n <= 182:
        return "L%d" % (n + 2)
    return "L%d" % (n + 8)


v2 = re.sub(r"L(\d+)", map_line, v1)
# header facts
v2 = v2.replace("STROBE checklist · Construction-phase building fires manuscript v1 (Fire submission)",
                "STROBE checklist · Construction-phase building fires manuscript v2 (Fire submission)")
v2 = v2.replace("`Fire Safety Journal-施工期火灾大修/Manuscript_fire_v1.md` (306 lines, 46,556 bytes, SHA-256 43725514c954a356cc525e191944a53ea6dc1a3b912f510cf557720608f8ae55; English submission draft v1 for MDPI *Fire*; author block L3–L5; declarations L256–L284; references L288–L314).",
                "`Fire Safety Journal-施工期火灾大修/Manuscript_fire_v2.md` (314 lines, 52,021 bytes, SHA-256 e07e7d3884b2c2f55cbab543a96129c6d3386a7e11641f439d8ffb5acd52c8db; English submission draft v2 for MDPI *Fire*; author block L3–L5; declarations L256–L286; references L288–L314).")
v2 = v2.replace("Line numbers refer to `Manuscript_fire_v1.md` v1 (L = line).",
                "Line numbers refer to `Manuscript_fire_v2.md` v2 (L = line).")
(ROOT / "STROBE_checklist_fire_v2.md").write_text(v2, encoding="utf-8", newline="\n")
print("written", len(v2), "chars", len(v2.splitlines()), "lines")
