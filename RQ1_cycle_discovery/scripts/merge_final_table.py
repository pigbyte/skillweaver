# -*- coding: utf-8 -*-
"""Final RQ1 table: 3 weight settings x 4 threshold settings.

Each cell: retained-cycle count (sum over 8 scenarios, cap noted), sampled n,
quality score. eta=0.55 cells currently use HUMAN scores only (DeepSeek judge
blocked by Bailian account arrears; resume with judge_deepseek_eta055.py).
Merged cells (all others): avg(human, DeepSeek) per round-1/2 protocol.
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

# ---- all merged scores so far (round1 + cross), keyed by hash
merged_by_hash = {}
merged_all = json.load(open(QX / "merged_cross_scores.json", encoding="utf-8"))
for rec in load_records(Q1, "cycles_*.json") + load_records(QX, "cycles_*.json"):
    cid = rec["cycle_id"]
    if cid in merged_all:
        merged_by_hash.setdefault(canon_hash(rec), merged_all[cid]["avg"])

human055 = json.load(open(QX / "scores_human_eta055.json", encoding="utf-8"))
ds055_path = QX / "scores_deepseek_eta055.json"
ds055 = json.load(open(ds055_path, encoding="utf-8")) if ds055_path.exists() else {}
print(f"eta0.55 DeepSeek judged: {len(ds055)} (pending if < 118)")

def score_for(rec):
    """-> (avg3, source)"""
    h = canon_hash(rec)
    if h in merged_by_hash:
        return merged_by_hash[h], "merged"
    if h in ds055:  # both available
        return [(human055[h][d] + ds055[h][d]) / 2 for d in DIMS], "merged"
    if h in human055:
        return [float(human055[h][d]) for d in DIMS], "human_only"
    raise KeyError(h)

CELLS = [  # (label, [(col, cfg, records_dir, summary_path), ...])
    ("W1 (0.35/0.35/0.30)", [
        ("T1 (eta=0.54)", "C1_eta054", Q1, Q1 / "sampling_summary.json"),
        ("T1.5 (eta=0.55)", "W1T15", QX, QX / "sampling_summary_eta055.json"),
        ("T2 (eta=0.56)", "C2_eta056", Q1, Q1 / "sampling_summary.json"),
        ("T3 (eta=0.56, tau_m=0.50)", "C3_eta056_tm050", Q1, Q1 / "sampling_summary.json"),
    ]),
    ("W2 (0.60/0.20/0.20)", [
        ("T1 (eta=0.54)", "W2T1", QX, QX / "sampling_summary_cross.json"),
        ("T1.5 (eta=0.55)", "W2T15", QX, QX / "sampling_summary_eta055.json"),
        ("T2 (eta=0.56)", "W2T2", QX, QX / "sampling_summary_cross.json"),
        ("T3 (eta=0.56, tau_m=0.50)", "W2T3", QX, QX / "sampling_summary_cross.json"),
    ]),
    ("W3 (0.20/0.20/0.60)", [
        ("T1 (eta=0.54)", "W3T1", QX, QX / "sampling_summary_cross.json"),
        ("T1.5 (eta=0.55)", "W3T15", QX, QX / "sampling_summary_eta055.json"),
        ("T2 (eta=0.56)", "W3T2", QX, QX / "sampling_summary_cross.json"),
        ("T3 (eta=0.56, tau_m=0.50)", "W3T3", QX, QX / "sampling_summary_cross.json"),
    ]),
]
COLS = [c[0] for c in CELLS[0][1]]

rows = []
for wlabel, colspec in CELLS:
    row = {"weights": wlabel}
    for col, cfg, rdir, spath in colspec:
        recs = load_records(rdir, f"cycles_{cfg}_*.json")
        ssum = json.load(open(spath, encoding="utf-8"))
        cells = [c for c in ssum if c["config"] == cfg]
        kept = sum(c["kept_cycles"] for c in cells)
        capped = any(c["capped"] for c in cells)
        if recs:
            avgs = np.array([score_for(r)[0] for r in recs], float)
            overall = avgs.mean(1)
            srcs = {score_for(r)[1] for r in recs}
            row[col] = {
                "kept": kept, "capped": capped, "n": len(recs),
                "mean": round(float(overall.mean()), 2),
                "ge3": round(float((overall >= 3 - 1e-9).mean()), 3),
                "src": "+".join(sorted(srcs)),
            }
        else:
            row[col] = {"kept": kept, "capped": capped, "n": 0,
                        "mean": None, "ge3": None, "src": "-"}
    rows.append(row)

def fmt(cell):
    if cell["n"] == 0:
        return f"{cell['kept']} 环 / —（坍缩）"
    star = "≥" if cell["capped"] else ""
    dag = "†" if "human_only" in cell["src"] else ""
    return f"{star}{cell['kept']:,} 环 / {cell['mean']:.2f}{dag} (n={cell['n']}, ≥3:{cell['ge3']:.1%})"

print("\n=== 最终 RQ1 参数敏感表（保留环数 / 质量总分均值）===\n")
hdr = "权重组 | " + " | ".join(COLS)
print(hdr)
print("---|" + "---|" * len(COLS))
for row in rows:
    print(row["weights"] + " | " + " | ".join(fmt(row[c]) for c in COLS))

print("\n† = 目前仅人工评分（DeepSeek 评审因百炼账户欠费暂停，补齐后此列微调）")
print("≥ = 枚举触 200 万上限，环数为下界")

# save machine-readable
out = {"columns": COLS, "rows": rows,
       "note": "eta=0.55 cells human-only pending DeepSeek (Bailian arrears 2026-10-02); "
               "kept = sum over 8 scenarios; capped = hit 2M raw-cycle cap (lower bound)"}
(QX / "final_rq1_table.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("\nwrote final_rq1_table.json")
