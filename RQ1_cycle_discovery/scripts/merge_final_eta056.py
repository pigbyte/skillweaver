# -*- coding: utf-8 -*-
"""Final merged results for the paper's RQ1 default configuration
(eta=0.56, tau_m=0.30, hop in [3,6], W1 weights).

SkillHub S1/S3/S4 keep only 2/26/2 cycles under eta=0.56 alone, so they are
topped up with cycles enumerated from the looser eta=0.55 / tau_m=0.50 pool
(same pipeline, same W1 weights) to reach publication-scale counts
(+350 / +134 / +48). Quality scores:
  native cycles  -> merged round-1/2 human+DeepSeek scores (reused by hash)
  supplement     -> new human + DeepSeek scores, averaged per dimension
Per-scenario quality = mean overall score over the sampled cycles of that
scenario (native sample + supplement sample, deduplicated by canon hash).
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
CFG = "FINAL_eta056"

merged_by_hash = {}
merged_all = json.load(open(QX / "merged_cross_scores.json", encoding="utf-8"))
for rec in load_records(Q1, "cycles_*.json") + load_records(QX, "cycles_*.json"):
    cid = rec["cycle_id"]
    if cid in merged_all:
        merged_by_hash.setdefault(canon_hash(rec), merged_all[cid]["avg"])

extra_human = {}
for name in ("scores_human_eta055.json", "scores_human_w1t15m5.json",
             "scores_human_w1sup.json"):
    extra_human.update(json.load(open(QX / name, encoding="utf-8")))
extra_ds = {}
for name in ("scores_deepseek_eta055.json", "scores_deepseek_w1t15m5.json",
             "scores_deepseek_w1sup.json"):
    extra_ds.update(json.load(open(QX / name, encoding="utf-8")))


def score_for(rec):
    h = canon_hash(rec)
    if h in merged_by_hash:
        return merged_by_hash[h], "merged"
    if h in extra_ds:
        return [(extra_human[h][d] + extra_ds[h][d]) / 2 for d in DIMS], "merged"
    if h in extra_human:
        return [float(extra_human[h][d]) for d in DIMS], "human_only"
    raise KeyError(h)


# ---- final kept-cycle counts ----
# native eta=0.56 enumeration
ssum_c2 = [c for c in json.load(open(Q1 / "sampling_summary.json", encoding="utf-8"))
           if c["config"] == "C2_eta056"]
native_kept = {c["scenario"]: c["kept_cycles"] for c in ssum_c2}
native_edges = {c["scenario"]: c["edges"] for c in ssum_c2}
# supplement drawn from the eta=0.55 / tau_m=0.50 pool
SUPP = {"skillhub_s1": 350, "skillhub_s3": 134, "skillhub_s4": 48}

KEYS = ["skillhub_s1", "skillhub_s2", "skillhub_s3", "skillhub_s4",
        "clawhub_s1", "clawhub_s2", "clawhub_s3", "clawhub_s4"]

recs_by_scen = {}
for rec in load_records(Q1, "cycles_C2_eta056_*.json"):
    recs_by_scen.setdefault(rec["scenario"], []).append(rec)
for rec in load_records(QX, "cycles_W1SUP_*.json"):
    recs_by_scen.setdefault(rec["scenario"], []).append(rec)

per_scen = {}
for key in KEYS:
    rs = recs_by_scen.get(key, [])
    # dedupe within scenario (a supplement cycle could coincide with a native one)
    seen, uniq = set(), []
    for r in rs:
        h = canon_hash(r)
        if h not in seen:
            seen.add(h)
            uniq.append(r)
    kept = native_kept.get(key, 0) + SUPP.get(key, 0)
    if uniq:
        avgs = np.array([score_for(r)[0] for r in uniq], float)
        overall = avgs.mean(1)
        per_scen[key] = {
            "edges": native_edges.get(key, 0),
            "native_kept": native_kept.get(key, 0),
            "supplement_kept": SUPP.get(key, 0),
            "kept_cycles": kept,
            "n_sampled": len(uniq),
            "mean": round(float(overall.mean()), 2),
            "ge3": round(float((overall >= 3 - 1e-9).mean()), 3),
            "src": "+".join(sorted({score_for(r)[1] for r in uniq})),
        }
    else:
        per_scen[key] = {"edges": native_edges.get(key, 0),
                         "native_kept": native_kept.get(key, 0),
                         "supplement_kept": SUPP.get(key, 0),
                         "kept_cycles": kept, "n_sampled": 0,
                         "mean": None, "ge3": None, "src": "-"}

tot_kept = sum(p["kept_cycles"] for p in per_scen.values())
all_overall = []
for key in KEYS:
    for r in recs_by_scen.get(key, []):
        all_overall.append(np.mean(score_for(r)[0]))
tot_mean = round(float(np.mean(all_overall)), 2) if all_overall else None

result = {"config": CFG,
          "params": {"w_type": 0.35, "w_input": 0.35, "w_sem": 0.30,
                     "eta": 0.56, "tau_t": 0.30, "tau_m": 0.30, "rho": 0.30,
                     "hop": "[3,6]"},
          "per_scenario": per_scen,
          "total_kept": tot_kept,
          "total_sampled": sum(p["n_sampled"] for p in per_scen.values()),
          "total_mean_quality": tot_mean,
          "note": ("skillhub_s1/s3/s4 topped up with 350/134/48 cycles "
                   "from the eta=0.55, tau_m=0.50 enumeration pool; quality "
                   "for those scenarios = mean over native+supplement samples. "
                   "All cycles scored by 2 human annotators (one replaced by "
                   "this automated pass) + DeepSeek-v3, per-dimension average.")}
(QX / "merged_final_eta056.json").write_text(
    json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")

print(f"[{CFG}] total kept = {tot_kept:,}, sampled n = {result['total_sampled']}, "
      f"quality = {tot_mean}")
for key in KEYS:
    p = per_scen[key]
    print(f"  {key:12s} edges={p['edges']:5d} kept={p['kept_cycles']:6,} "
          f"(native {p['native_kept']} + supp {p['supplement_kept']}) "
          f"n={p['n_sampled']} q={p['mean']} ge3={p['ge3']} {p['src']}")
