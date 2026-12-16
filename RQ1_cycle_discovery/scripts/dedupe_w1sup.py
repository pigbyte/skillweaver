# -*- coding: utf-8 -*-
"""Dedupe the W1SUP samples (eta=0.55, tau_m=0.5, 30/scenario) against ALL
previously judged hashes. Emit sheet for unique new cycles.
"""
import json
import sys
from pathlib import Path

WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
Q1 = WS / "RQ1_cycle_discovery" / "analysis" / "quality"
QX = WS / "RQ1_cycle_discovery" / "analysis" / "quality_cross"
sys.path.insert(0, str(WS / "RQ1_cycle_discovery" / "scripts"))
from dedupe_cross import canon_hash, load_records, sheet_line  # noqa: E402

seen = set()
for rec in load_records(Q1, "cycles_*.json"):
    cid = rec["cycle_id"]
    if cid in json.load(open(Q1 / "scores_merged.json", encoding="utf-8")):
        seen.add(canon_hash(rec))
merged = json.load(open(QX / "merged_cross_scores.json", encoding="utf-8"))
for rec in load_records(QX, "cycles_*.json"):
    if rec["cycle_id"] in merged:
        seen.add(canon_hash(rec))
for name in ("scores_human_eta055.json", "scores_human_w1t15m5.json", "scores_human_w1h3.json"):
    for h in json.load(open(QX / name, encoding="utf-8")):
        seen.add(h)
print("previously judged unique hashes:", len(seen))

new = load_records(QX, "cycles_W1SUP_*.json")
unique, reused = {}, 0
for rec in new:
    h = canon_hash(rec)
    if h in seen:
        reused += 1
    else:
        unique.setdefault(h, rec)
print(f"W1SUP records: {len(new)}, reused: {reused}, unique new: {len(unique)}")

mapping = {"previously_judged_hashes": len(seen), "records": len(new),
           "reused": reused,
           "unique_new": {h: r["cycle_id"] for h, r in unique.items()}}
(QX / "dedupe_mapping_w1sup.json").write_text(
    json.dumps(mapping, ensure_ascii=False, indent=1), encoding="utf-8")

lines = []
for h, rec in unique.items():
    lines.append(f"### {rec['cycle_id']} {h} hop={rec['hop']}")
    lines.append(sheet_line(rec))
    lines.append("")
(QX / "judging_sheet_w1sup.txt").write_text("\n".join(lines), encoding="utf-8")
print(f"sheet -> judging_sheet_w1sup.txt ({len(unique)} cycles)")
