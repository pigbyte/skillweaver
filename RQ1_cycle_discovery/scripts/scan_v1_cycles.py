# -*- coding: utf-8 -*-
"""扫描所有已采样环记录，找出经过被删 v1 humanizer (skill_humanizer_2807e58f) 的环。"""
import json
import sys
from pathlib import Path

WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
sys.path.insert(0, str(WS / "RQ1_cycle_discovery" / "scripts"))
from dedupe_cross import canon_hash, load_records  # noqa: E402

V1 = "skill_humanizer_2807e58f"
Q1 = WS / "RQ1_cycle_discovery" / "analysis" / "quality"
QX = WS / "RQ1_cycle_discovery" / "analysis" / "quality_cross"

bad = {}
for base in (Q1, QX):
    for rec in load_records(base, "cycles_*.json"):
        steps = rec.get("steps") or []
        acts = [s.get("action", "") for s in steps]
        if any(V1 in a for a in acts):
            bad.setdefault(rec["config"], []).append(
                (rec["scenario"], rec["cycle_id"], canon_hash(rec)))

for cfg, items in sorted(bad.items()):
    print(f"{cfg}: {len(items)} 条")
    for scen, cid, h in items:
        print(f"   {scen:12s} {cid}  {h}")

print("\n待剔除 hash 集合大小:", len({h for v in bad.values() for *_ , h in v}))
