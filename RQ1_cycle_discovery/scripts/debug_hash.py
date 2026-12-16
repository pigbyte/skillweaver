# -*- coding: utf-8 -*-
import json
import sys
from pathlib import Path

WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
sys.path.insert(0, str(WS / "RQ1_cycle_discovery" / "scripts"))
from dedupe_cross import canon_hash, load_records  # noqa: E402

ANA = WS / "RQ1_cycle_discovery" / "analysis"
TARGET = "22969480d3c3"

hits = []
for sub in ("quality", "quality_cross"):
    for rec in load_records(ANA / sub, "cycles_*.json"):
        if canon_hash(rec) == TARGET:
            hits.append((sub, rec["cycle_id"], rec["scenario"]))
print("record hits:", hits)

mc = json.load(open(ANA / "quality_cross" / "merged_cross_scores.json", encoding="utf-8"))
print("hit ids in merged_cross_scores:", [i for _, i, _ in hits if i in mc])

# also check the old round merged file
old = json.load(open(ANA / "quality" / "scores_merged.json", encoding="utf-8"))
print("hit ids in scores_merged:", [i for _, i, _ in hits if i in old])
