# -*- coding: utf-8 -*-
"""Merge round-1 (W1 row) and cross (W2/W3 rows) scores into the final 3x3 grid.

Grid cells:
  W1 (0.35,0.35,0.30): T1=C1_eta054, T2=C2_eta056, T3=C3_eta056_tm050  [quality/]
  W2 (0.60,0.20,0.20): T1/T2/T3                                       [quality_cross/]
  W3 (0.20,0.20,0.60): T1/T2/T3                                       [quality_cross/, collapsed]

For each sampled cycle: reuse round-1 merged score if the content hash was
already judged; otherwise avg(human_cross, deepseek_cross) per dimension.
Outputs: merged_cross_scores.json, cross_grid.csv, printed summary.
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

# --- round-1 merged scores keyed by content hash
old_records = load_records(Q1, "cycles_*.json")
old_merged = json.load(open(Q1 / "scores_merged.json", encoding="utf-8"))
old_by_hash = {}
for rec in old_records:
    h = canon_hash(rec)
    m = old_merged[rec["cycle_id"]]
    old_by_hash[h] = {"human": m["human"], "deepseek": m["deepseek"],
                      "avg": m["avg"], "overall": m["overall"]}

# --- cross scores
human_cross = json.load(open(QX / "scores_human_cross.json", encoding="utf-8"))
ds_cross = json.load(open(QX / "scores_deepseek_cross.json", encoding="utf-8"))

new_hashes = [h for h in human_cross if h not in old_by_hash]
hv = np.array([[human_cross[h][d] for d in DIMS] for h in new_hashes], float)
dv = np.array([[ds_cross[h][d] for d in DIMS] for h in new_hashes], float)
r = np.corrcoef(hv.mean(1), dv.mean(1))[0, 1]
print(f"[inter-rater, new {len(new_hashes)} cycles] Pearson r={r:.3f}, "
      f"human mean={hv.mean():.2f}, deepseek mean={dv.mean():.2f}, "
      f"diff={hv.mean()-dv.mean():+.2f}")

merged_all = {}   # cycle_id -> merged record
def merged_for(rec):
    h = canon_hash(rec)
    if h in old_by_hash:
        m = dict(old_by_hash[h]); m["source"] = "round1_reused"
        return m
    hs, ds = human_cross[h], ds_cross[h]
    avg = [(hs[d] + ds[d]) / 2 for d in DIMS]
    return {"human": [hs[d] for d in DIMS], "deepseek": [ds[d] for d in DIMS],
            "avg": avg, "overall": float(np.mean(avg)), "source": "cross_new"}

CELLS = {  # cell -> (config name in files, records loader, sampling summary)
    "W1T1": ("C1_eta054", Q1, Q1 / "sampling_summary.json"),
    "W1T2": ("C2_eta056", Q1, Q1 / "sampling_summary.json"),
    "W1T3": ("C3_eta056_tm050", Q1, Q1 / "sampling_summary.json"),
    "W2T1": ("W2T1", QX, QX / "sampling_summary_cross.json"),
    "W2T2": ("W2T2", QX, QX / "sampling_summary_cross.json"),
    "W2T3": ("W2T3", QX, QX / "sampling_summary_cross.json"),
    "W3T1": ("W3T1", QX, QX / "sampling_summary_cross.json"),
    "W3T2": ("W3T2", QX, QX / "sampling_summary_cross.json"),
    "W3T3": ("W3T3", QX, QX / "sampling_summary_cross.json"),
}

grid = []
enum = {}
for cell, (cfg, dirpath, sum_path) in CELLS.items():
    recs = [r for r in load_records(dirpath, f"cycles_{cfg}_*.json")]
    for rec in recs:
        merged_all[rec["cycle_id"]] = merged_for(rec)
    vals = np.array([merged_all[rec["cycle_id"]]["avg"] for rec in recs], float) if recs else np.zeros((0, 3))
    overall = vals.mean(1) if len(recs) else np.array([])
    ssum = json.load(open(sum_path, encoding="utf-8"))
    cells = [c for c in ssum if c["config"] == cfg]
    enum[cell] = {
        "edges_sum": sum(c["edges"] for c in cells),
        "kept_sum": sum(c["kept_cycles"] for c in cells),
        "capped_any": any(c["capped"] for c in cells),
        "sampled": sum(c["sampled"] for c in cells),
        "scenarios_nonzero": sum(1 for c in cells if c["kept_cycles"] > 0),
    }
    grid.append({
        "cell": cell, "n": len(recs),
        "overall_mean": round(float(overall.mean()), 2) if len(recs) else None,
        "ge3_ratio": round(float((overall >= 3 - 1e-9).mean()), 3) if len(recs) else None,
        "coherence": round(float(vals[:, 0].mean()), 2) if len(recs) else None,
        "io_feasibility": round(float(vals[:, 1].mean()), 2) if len(recs) else None,
        "handoff": round(float(vals[:, 2].mean()), 2) if len(recs) else None,
        **enum[cell],
    })

print("\ncell  n   overall  >=3    coh    io    hof  | edges  kept  capped  nz_scen")
for g in grid:
    if g["n"] == 0:
        print(f"{g['cell']}  {g['n']:>3}  (collapsed: edges={g['edges_sum']}, kept={g['kept_sum']})")
    else:
        print(f"{g['cell']}  {g['n']:>3}  {g['overall_mean']:.2f}   {g['ge3_ratio']:.3f}  "
              f"{g['coherence']:.2f}  {g['io_feasibility']:.2f}  {g['handoff']:.2f} | "
              f"{g['edges_sum']:>6} {g['kept_sum']:>7} {str(g['capped_any']):>5} {g['scenarios_nonzero']}/8")

(QX / "merged_cross_scores.json").write_text(
    json.dumps(merged_all, ensure_ascii=False, indent=1), encoding="utf-8")
hdr = "cell,n,overall_mean,ge3_ratio,coherence,io_feasibility,handoff,edges_sum,kept_sum,capped_any,scenarios_nonzero"
lines = [hdr] + [",".join(str(g[k]) for k in hdr.split(",")) for g in grid]
(QX / "cross_grid.csv").write_text("\n".join(lines), encoding="utf-8")
print("\nwrote merged_cross_scores.json & cross_grid.csv")
