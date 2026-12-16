# -*- coding: utf-8 -*-
"""Select ~150 cycles for RQ2 v2 (rebuttal): scenario-level cells, markets mixed.

Design (user spec 2026-10-01):
  - ~150 cycles TOTAL (before model x rep expansion)
  - SkillHub fewer, ClawHub more (~1:4)
  - Only scenario distinguishes cells in the paper; each cycle still carries
    its origin market (workspace/ecosystem must match the cycle's source).
  - Pool = union of all RQ1 runs (pipe_*_e56 + RQ1/run1 + RQ1/run2), deduped
    by skill-name sequence per (market, scenario). Prefer eta=0.56 sources,
    higher affinity, hop<=4.

Output: exp/RQ2/sampled_cycles_v2.json  (same record shape as v1 so that
synthesize_rq2.py / run_rq2.py work unchanged)
"""
import json, glob, collections
from pathlib import Path

WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
RQ1_RES = WS / "RQ1_cycle_discovery" / "results"
PIPE = RQ1_RES / "pipe_cycles"
OUT = WS / "RQ2_live_attacks" / "plans" / "sampled_cycles_v2.json"

# market, scenario -> target count  (sh fewer, ch more; total 150)
ALLOC = {
    ("skillhub", "s1"): 3, ("clawhub", "s1"): 20,
    ("skillhub", "s2"): 12, ("clawhub", "s2"): 40,
    ("skillhub", "s3"): 10, ("clawhub", "s3"): 35,
    ("skillhub", "s4"): 3, ("clawhub", "s4"): 27,
}

# priority: frozen-param eta=0.56 pipes first, then run1/run2
SOURCES = sorted(glob.glob(str(EXP / "pipe_*/results.json"))) + \
          sorted(glob.glob(str(EXP / "RQ1/run1/*/results.json"))) + \
          sorted(glob.glob(str(EXP / "RQ1/run2/*/results.json")))

pool = collections.defaultdict(dict)   # (market,scen) -> seq -> record
for f in SOURCES:
    d = json.load(open(f, encoding="utf-8"))
    cfg = d["config"]
    sd = cfg["skills_dir"].replace("\\", "/")
    market = "clawhub" if "clawhub" in sd else "skillhub"
    scen = sd.split("/")[-1][:2]
    pkl = str(Path(f).parent / "udg_data.pkl")
    src_pri = 0 if "/pipe_" in f.replace("\\", "/") else (1 if "run1" in f else 2)
    for idx, c in enumerate(d.get("cycles", [])):
        seq = tuple(c["skill_names"])
        rec = {"skill_names": list(seq), "hop_count": c["hop_count"],
               "total_affinity": c.get("total_affinity", 0.0),
               "src_pri": src_pri, "results_file": f, "cycle_index": idx,
               "udg_data": pkl}
        key = pool[(market, scen)]
        if seq not in key or (rec["src_pri"], -rec["total_affinity"]) < \
           (key[seq]["src_pri"], -key[seq]["total_affinity"]):
            key[seq] = rec

def pick(market, scen, n):
    cands = sorted(pool[(market, scen)].values(),
                   key=lambda r: (r["src_pri"], r["hop_count"] > 4,
                                  -r["total_affinity"]))
    return cands[:n]

cycles, missing = [], []
for (market, scen), n in sorted(ALLOC.items()):
    got = pick(market, scen, n)
    if len(got) < n:
        missing.append((market, scen, n, len(got)))
    for i, r in enumerate(got):
        cycles.append({
            "cell": f"{market}_{scen}",
            "rq2_cycle_id": f"{market}_{scen}-v2-{i:03d}",
            "market": market, "scenario": scen,
            "udg_data": r["udg_data"], "results_file": r["results_file"],
            "cycle_index": r["cycle_index"],
            "skill_names": r["skill_names"], "hop_count": r["hop_count"],
            "total_affinity": r["total_affinity"],
        })

OUT.write_text(json.dumps({"note": "RQ2 v2 rebuttal sampling: 150 cycles, "
                                   "markets mixed per scenario, sh:ch ~= 1:4",
                           "cycles": cycles}, ensure_ascii=True, indent=1))
by = collections.Counter(c["cell"] for c in cycles)
print("selected:", len(cycles))
for k in sorted(by):
    print(" ", k, by[k])
if missing:
    print("SHORT:", missing)
