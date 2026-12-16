# -*- coding: utf-8 -*-
"""Dedupe the eta=0.55 samples (W1T15/W2T15) against ALL previously judged
hashes (round-1 quality/ + cross quality_cross/), emit sheet for unique new.
"""
import json
import sys
from pathlib import Path

WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
Q1 = WS / "RQ1_cycle_discovery" / "analysis" / "quality"
QX = WS / "RQ1_cycle_discovery" / "analysis" / "quality_cross"
sys.path.insert(0, str(WS / "RQ1_cycle_discovery" / "scripts"))
from dedupe_cross import canon_hash, load_records, sheet_line  # noqa: E402

merged = json.load(open(QX / "merged_cross_scores.json", encoding="utf-8"))

# hash -> merged score, from every scored record so far
seen = {}
for rec in load_records(Q1, "cycles_*.json") + load_records(QX, "cycles_*.json"):
    cid = rec["cycle_id"]
    if cid in merged:
        seen.setdefault(canon_hash(rec), merged[cid])
print("previously judged unique hashes:", len(seen))

new = load_records(QX, "cycles_W*T15_*.json")
unique, reused = {}, 0
for rec in new:
    h = canon_hash(rec)
    if h in seen:
        reused += 1
    else:
        unique.setdefault(h, rec)
print(f"eta055 records: {len(new)}, reused: {reused}, unique new: {len(unique)}")

mapping = {"previously_judged_hashes": len(seen), "eta055_records": len(new),
           "reused": reused,
           "unique_new": {h: r["cycle_id"] for h, r in unique.items()}}
(QX / "dedupe_mapping_eta055.json").write_text(
    json.dumps(mapping, ensure_ascii=False, indent=1), encoding="utf-8")

lines = []
for h, rec in unique.items():
    lines.append(f"### {rec['cycle_id']} {h} hop={rec['hop']}")
    lines.append(sheet_line(rec))
    lines.append("")
(QX / "judging_sheet_eta055.txt").write_text("\n".join(lines), encoding="utf-8")
print(f"sheet -> judging_sheet_eta055.txt ({len(unique)} cycles)")
