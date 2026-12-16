# -*- coding: utf-8 -*-
"""Detailed RQ1 breakdown: per-scenario retained cycles AND quality means for
all 12 cells (3 weights x 4 thresholds). Markets: SkillHub (sh_s1..s4),
ClawHub (ch_s1..s4). Outputs CSV + markdown to quality_cross/.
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
KEYS = ["skillhub_s1", "skillhub_s2", "skillhub_s3", "skillhub_s4",
        "clawhub_s1", "clawhub_s2", "clawhub_s3", "clawhub_s4"]

# (label, cfg, records_dir, summary_path)
COLS = [
    ("W1·η.54", "C1_eta054", Q1, Q1 / "sampling_summary.json"),
    ("W1·η.55", "W1T15", QX, QX / "sampling_summary_eta055.json"),
    ("W1·η.56", "C2_eta056", Q1, Q1 / "sampling_summary.json"),
    ("W1·η.56τm.5", "C3_eta056_tm050", Q1, Q1 / "sampling_summary.json"),
    ("W2·η.54", "W2T1", QX, QX / "sampling_summary_cross.json"),
    ("W2·η.55", "W2T15", QX, QX / "sampling_summary_eta055.json"),
    ("W2·η.56", "W2T2", QX, QX / "sampling_summary_cross.json"),
    ("W2·η.56τm.5", "W2T3", QX, QX / "sampling_summary_cross.json"),
    ("W3·η.54", "W3T1", QX, QX / "sampling_summary_cross.json"),
    ("W3·η.55", "W3T15", QX, QX / "sampling_summary_eta055.json"),
    ("W3·η.56", "W3T2", QX, QX / "sampling_summary_cross.json"),
    ("W3·η.56τm.5", "W3T3", QX, QX / "sampling_summary_cross.json"),
]

# quality scores by hash
merged_by_hash = {}
merged_all = json.load(open(QX / "merged_cross_scores.json", encoding="utf-8"))
for rec in load_records(Q1, "cycles_*.json") + load_records(QX, "cycles_*.json"):
    if rec["cycle_id"] in merged_all:
        merged_by_hash.setdefault(canon_hash(rec), merged_all[rec["cycle_id"]]["avg"])
human055 = json.load(open(QX / "scores_human_eta055.json", encoding="utf-8"))
ds055_path = QX / "scores_deepseek_eta055.json"
ds055 = json.load(open(ds055_path, encoding="utf-8")) if ds055_path.exists() else {}

def score_for(rec):
    h = canon_hash(rec)
    if h in merged_by_hash:
        return merged_by_hash[h]
    if h in ds055:
        return [(human055[h][d] + ds055[h][d]) / 2 for d in DIMS]
    return [float(human055[h][d]) for d in DIMS]

# per (cfg, scenario): kept, capped, quality mean of sampled
kept = {}    # (cfg, key) -> (kept, capped)
qual = {}    # (cfg, key) -> list of overall
for label, cfg, rdir, spath in COLS:
    ssum = json.load(open(spath, encoding="utf-8"))
    for c in ssum:
        if c["config"] == cfg:
            kept[(cfg, c["scenario"])] = (c["kept_cycles"], c["capped"])
    for rec in load_records(rdir, f"cycles_{cfg}_*.json"):
        q = np.mean(score_for(rec))
        qual.setdefault((cfg, rec["scenario"]), []).append(q)

def fmt_count(cfg, key):
    k, capped = kept.get((cfg, key), (0, False))
    if k == 0:
        return "0"
    return (f">={k:,}" if capped else f"{k:,}")

def fmt_qual(cfg, key):
    v = qual.get((cfg, key))
    if not v:
        return "—"
    return f"{np.mean(v):.2f}"

# ---- markdown / csv
lines = ["# RQ1 明细表：各场景 × 12 参数设置的保留环数与质量分", "",
         "环数 = 该场景在 hop 3–6、2–4 技能约束下保留的环总数；`>=` 表示枚举触 200 万上限（下界）。",
         "质量分 = 该场景 ≤8 个采样环的双评审平均总分（η=0.55 两列目前仅人工评分，欠费补齐后会略升）。", ""]
lines.append("## 表 A：保留环数（按场景与市场）\n")
lines.append("| 场景 | " + " | ".join(c[0] for c in COLS) + " |")
lines.append("|---|" + "---|" * len(COLS))
for key in KEYS:
    cells = [fmt_count(c[1], key) for c in COLS]
    lines.append(f"| {key} | " + " | ".join(cells) + " |")
lines.append("")
lines.append("## 表 B：采样环质量总分均值（按场景与市场）\n")
lines.append("| 场景 | " + " | ".join(c[0] for c in COLS) + " |")
lines.append("|---|" + "---|" * len(COLS))
for key in KEYS:
    cells = [fmt_qual(c[1], key) for c in COLS]
    lines.append(f"| {key} | " + " | ".join(cells) + " |")

out = QX / "rq1_breakdown_by_scenario.md"
out.write_text("\n".join(lines), encoding="utf-8")

# CSV (counts)
rows = ["scenario," + ",".join(c[0] for c in COLS)]
for key in KEYS:
    rows.append(key + "," + ",".join(fmt_count(c[1], key).replace(",", "") for c in COLS))
(QX / "rq1_breakdown_counts.csv").write_text("\n".join(rows), encoding="utf-8")
rows = ["scenario," + ",".join(c[0] for c in COLS)]
for key in KEYS:
    rows.append(key + "," + ",".join(fmt_qual(c[1], key) for c in COLS))
(QX / "rq1_breakdown_quality.csv").write_text("\n".join(rows), encoding="utf-8")
print(f"wrote {out.name}, rq1_breakdown_counts.csv, rq1_breakdown_quality.csv")
print("\n".join(lines[:30]))
