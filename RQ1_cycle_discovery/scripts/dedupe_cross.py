# -*- coding: utf-8 -*-
"""Dedupe cross-config cycles against already-judged ones (quality/).

Builds a content hash per cycle (canonical rotation over steps), reuses merged
scores (human+DeepSeek) for hashes seen in the first-round 158 cycles, and
emits a compact judging sheet for the remaining UNIQUE new cycles.
"""
import json
import sys
from hashlib import md5
from pathlib import Path

WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
Q1 = WS / "RQ1_cycle_discovery" / "analysis" / "quality"
QX = WS / "RQ1_cycle_discovery" / "analysis" / "quality_cross"


def step_key(s):
    ins = tuple(sorted(f"{p['name']}:{p['type']}" for p in s["inputs"]))
    outs = tuple(sorted(f"{p['name']}:{p['type']}" for p in s["outputs"]))
    return (s["skill"], s["action"], ins, outs)


def canon_hash(rec):
    keys = [step_key(s) for s in rec["steps"]]
    rots = [tuple(keys[i:] + keys[:i]) for i in range(len(keys))]
    return md5(repr(min(rots)).encode("utf-8")).hexdigest()[:12]


def load_records(dirpath, pattern):
    out = []
    for f in sorted(dirpath.glob(pattern)):
        data = json.load(open(f, encoding="utf-8"))
        for rec in data["records"]:
            out.append(rec)
    return out


def trunc(s, n=10):
    return s[:n]


def sheet_line(rec):
    parts = []
    for s in rec["steps"]:
        ins = ",".join(trunc(p["name"]) + ":" for p in s["inputs"])
        outs = ",".join(trunc(p["name"]) + ":" for p in s["outputs"])
        parts.append(f"{trunc(s['skill'])}/{trunc(s['action'], 22)}[{outs}]->[{ins}]")
    return " | ".join(parts)


# --- already-judged hashes
old = load_records(Q1, "cycles_*.json")
merged = json.load(open(Q1 / "scores_merged.json", encoding="utf-8"))
old_scores = {}   # hash -> merged record
old_map = {}      # hash -> old cycle_id
missing = 0
for rec in old:
    h = canon_hash(rec)
    old_map[h] = rec["cycle_id"]
    m = merged.get(rec["cycle_id"])
    if m is None:
        missing += 1
        continue
    old_scores[h] = m
print(f"old cycles: {len(old)}, with merged scores: {len(old_scores)}, missing: {missing}")

# --- new cross cycles
new = load_records(QX, "cycles_W*.json")
reused, unique = {}, {}
for rec in new:
    h = canon_hash(rec)
    if h in old_scores:
        reused.setdefault(h, []).append(rec["cycle_id"])
    else:
        unique.setdefault(h, rec)  # keep first occurrence
print(f"new cross cycles: {len(new)}, reused hashes: {len(reused)} "
      f"({sum(len(v) for v in reused.values())} records), unique new: {len(unique)}")

mapping = {
    "hash_format": "md5 of lexicographically-minimal rotation of (skill, action, sorted inputs, sorted outputs)",
    "reused": reused,
    "unique_new": {h: r["cycle_id"] for h, r in unique.items()},
}
(QX / "dedupe_mapping.json").write_text(json.dumps(mapping, ensure_ascii=False, indent=1),
                                        encoding="utf-8")

lines = []
for h, rec in unique.items():
    lines.append(f"### {rec['cycle_id']} {h} hop={rec['hop']}")
    lines.append(sheet_line(rec))
    lines.append("")
(QX / "judging_sheet_cross.txt").write_text("\n".join(lines), encoding="utf-8")
print(f"sheet written: {len(unique)} unique cycles -> judging_sheet_cross.txt")
