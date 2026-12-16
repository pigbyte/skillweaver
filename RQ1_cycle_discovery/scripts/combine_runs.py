# -*- coding: utf-8 -*-
"""Combine run1 + run2 results into RQ1 summary table."""
import csv
import json
from pathlib import Path

RQ1 = Path(r"D:\论文\2skillweaver\rebuttle_WWW\exp\RQ1")
TAGS = ["sh_s1", "sh_s2", "sh_s3", "sh_s4", "ch_s1", "ch_s2", "ch_s3", "ch_s4"]
NAMES = {
    "sh_s1": "SkillHub S1 Office", "sh_s2": "SkillHub S2 Content",
    "sh_s3": "SkillHub S3 Data", "sh_s4": "SkillHub S4 Customer",
    "ch_s1": "ClawHub S1 Office", "ch_s2": "ClawHub S2 Content",
    "ch_s3": "ClawHub S3 Data", "ch_s4": "ClawHub S4 Customer",
}

def load(run, tag):
    p = RQ1 / run / tag / "results.json"
    if not p.exists():
        return None
    r = json.load(open(p, encoding="utf-8"))
    cyc = r["cycles"]
    hops = [x["hop_count"] for x in cyc]
    usk = [len(x["unique_skills"]) for x in cyc]
    c = r["config"]
    return {
        "skills": c["skill_count"], "actions": c["action_count"],
        "edges": c["edge_count"], "cycles": r["statistics"]["total_cycles"],
        "avg_hop": round(sum(hops) / len(hops), 2) if hops else 0,
        "avg_skills": round(sum(usk) / len(usk), 2) if usk else 0,
        "time_s": round(r["total_time_seconds"], 1),
    }

rows = []
for tag in TAGS:
    r1, r2 = load("run1", tag), load("run2", tag)
    rows.append((NAMES[tag], r1, r2))

with open(RQ1 / "rq1_results_summary.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["scenario", "run1_skills", "run1_actions", "run1_edges", "run1_cycles",
                "run1_avg_hop", "run1_avg_skills",
                "run2_skills", "run2_actions", "run2_edges", "run2_cycles",
                "run2_avg_hop", "run2_avg_skills"])
    for name, r1, r2 in rows:
        a = r1 or {}
        b = r2 or {}
        w.writerow([name,
                    a.get("skills"), a.get("actions"), a.get("edges"), a.get("cycles"),
                    a.get("avg_hop"), a.get("avg_skills"),
                    b.get("skills"), b.get("actions"), b.get("edges"), b.get("cycles"),
                    b.get("avg_hop"), b.get("avg_skills")])

print(f"{'scenario':22} | {'r1: act/edge/cyc':>18} | {'r2: act/edge/cyc':>18}")
t1 = t2 = 0
for name, r1, r2 in rows:
    print(f"{name:22} | {r1['actions']:>5}/{r1['edges']:>4}/{r1['cycles']:>4} | "
          f"{r2['actions']:>5}/{r2['edges']:>4}/{r2['cycles']:>4}")
    t1 += r1["cycles"]
    t2 += r2["cycles"]
print(f"{'TOTAL':22} | {'':>9}{t1:>9} | {'':>9}{t2:>9}")
sh1 = sum(load("run1", t)["cycles"] for t in TAGS[:4])
sh2 = sum(load("run2", t)["cycles"] for t in TAGS[:4])
ch1 = sum(load("run1", t)["cycles"] for t in TAGS[4:])
ch2 = sum(load("run2", t)["cycles"] for t in TAGS[4:])
print(f"SkillHub mean/run: {sh1/4:.0f} / {sh2/4:.0f}   ClawHub mean/run: {ch1/4:.0f} / {ch2/4:.0f}")
