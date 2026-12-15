# -*- coding: utf-8 -*-
"""作品层编码（data/works.csv）一次算出的全部计数 → data/works_summary.json
口径：46 行，人工编码（C）；每行 fact 为可核事实（B）。两把量法（人层 60 行／作品层 46 行）不混算。"""
import csv, json, os
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = list(csv.DictReader(open(os.path.join(ROOT, "data", "works.csv"), encoding="utf-8")))

out = {
    "n": len(rows),
    "columns": list(rows[0].keys()) if rows else [],
    "line": dict(Counter(r["line"] for r in rows)),
    "be": dict(Counter(r["be"] for r in rows)),
    "canon": dict(Counter(r["canon"] for r in rows)),
    "dev": dict(Counter(r["dev"] for r in rows)),
    "be_ge2": sum(1 for r in rows if int(r["be"]) >= 2),
    "canon_ge1": sum(1 for r in rows if int(r["canon"]) >= 1),
    "be_ge2_canon0": sum(1 for r in rows if int(r["be"]) >= 2 and int(r["canon"]) == 0),
    "canon2_be0": sum(1 for r in rows if int(r["canon"]) == 2 and int(r["be"]) == 0),
    "grade": dict(Counter(r["grade"] for r in rows)),
    "by_line_canon": {ln: dict(Counter(r["canon"] for r in rows if r["line"] == ln)) for ln in ("中", "西", "类型", "合流")},
}
json.dump(out, open(os.path.join(ROOT, "data", "works_summary.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
