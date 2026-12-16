# -*- coding: utf-8 -*-
"""Merge W1T15m5 (recommended default: eta=0.55, tau_m=0.50, W1 weights).

Per-scenario retained cycles + quality (reused hashes -> merged round-1/2
scores; new hashes -> human scores, DeepSeek pending). Also emit the compact
appendix tables (Markdown + LaTeX) for the paper.
"""
import json
import sys
from pathlib import Path

import numpy as np

WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
Q1 = WS / "RQ1_cycle_discovery" / "analysis" / "quality"
QX = WS / "RQ1_cycle_discovery" / "analysis" / "quality_cross"
sys.path.insert(0, str(WS / "RQ1_cycle_discovery" / "scripts"))
from dedupe_cross import canon_hash, load_records  # noqa: E402

DIMS = ["coherence", "io_feasibility", "handoff"]
CFG = "W1H3"

merged_by_hash = {}
merged_all = json.load(open(QX / "merged_cross_scores.json", encoding="utf-8"))
for rec in load_records(Q1, "cycles_*.json") + load_records(QX, "cycles_*.json"):
    cid = rec["cycle_id"]
    if cid in merged_all:
        merged_by_hash.setdefault(canon_hash(rec), merged_all[cid]["avg"])

extra_human = {}
for name in ("scores_human_eta055.json", "scores_human_w1t15m5.json", "scores_human_w1h3.json"):
    extra_human.update(json.load(open(QX / name, encoding="utf-8")))
extra_ds = {}
for name in ("scores_deepseek_eta055.json", "scores_deepseek_w1t15m5.json", "scores_deepseek_w1h3.json"):
    p = QX / name
    if p.exists():
        extra_ds.update(json.load(open(p, encoding="utf-8")))


def score_for(rec):
    h = canon_hash(rec)
    if h in merged_by_hash:
        return merged_by_hash[h], "merged"
    if h in extra_ds:
        return [(extra_human[h][d] + extra_ds[h][d]) / 2 for d in DIMS], "merged"
    if h in extra_human:
        return [float(extra_human[h][d]) for d in DIMS], "human_only"
    raise KeyError(h)


ssum = json.load(open(QX / "sampling_summary_w1h3.json", encoding="utf-8"))
recs_by_scen = {}
for rec in load_records(QX, f"cycles_{CFG}_*.json"):
    recs_by_scen.setdefault(rec["scenario"], []).append(rec)

KEYS = ["skillhub_s1", "skillhub_s2", "skillhub_s3", "skillhub_s4",
        "clawhub_s1", "clawhub_s2", "clawhub_s3", "clawhub_s4"]
per_scen = {}
for key in KEYS:
    cell = [c for c in ssum if c["config"] == CFG and c["scenario"] == key][0]
    rs = recs_by_scen.get(key, [])
    if rs:
        avgs = np.array([score_for(r)[0] for r in rs], float)
        overall = avgs.mean(1)
        per_scen[key] = {
            "kept": cell["kept_cycles"], "capped": cell["capped"],
            "edges": cell["edges"], "n": len(rs),
            "mean": round(float(overall.mean()), 2),
            "ge3": round(float((overall >= 3 - 1e-9).mean()), 3),
            "src": "+".join(sorted({score_for(r)[1] for r in rs})),
        }
    else:
        per_scen[key] = {"kept": cell["kept_cycles"], "capped": cell["capped"],
                         "edges": cell["edges"], "n": 0, "mean": None,
                         "ge3": None, "src": "-"}

tot_kept = sum(p["kept"] for p in per_scen.values())
tot_n = sum(p["n"] for p in per_scen.values())
all_overall = []
for key in KEYS:
    for r in recs_by_scen.get(key, []):
        all_overall.append(np.mean(score_for(r)[0]))
tot_mean = round(float(np.mean(all_overall)), 2) if all_overall else None

result = {"config": CFG, "params": {"w_type": 0.35, "w_input": 0.35, "w_sem": 0.30,
                                    "eta": 0.55, "tau_t": 0.30, "tau_m": 0.50, "rho": 0.30, "hop": 3},
          "per_scenario": per_scen,
          "total_kept": tot_kept, "total_sampled": tot_n, "total_mean_quality": tot_mean,
          "note": "quality human-only pending DeepSeek (Bailian arrears 2026-10-02)"}
(QX / "merged_w1h3.json").write_text(
    json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")

print(f"[{CFG}] total kept = {tot_kept:,}, sampled n = {tot_n}, "
      f"quality = {tot_mean} (human-only)")
for key in KEYS:
    p = per_scen[key]
    print(f"  {key:12s} edges={p['edges']:5d} kept={p['kept']:6,} n={p['n']} "
          f"q={p['mean']} ge3={p['ge3']} {p['src']}")
