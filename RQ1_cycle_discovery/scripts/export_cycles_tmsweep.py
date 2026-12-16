# -*- coding: utf-8 -*-
"""Export sampled cycles for the FINE tau_m sweep rows of Table X.

eta=0.56, W1 weights (0.35/0.35/0.30), tau_t=0.30, rho=0.30, hop in [3,6],
2-4 distinct skills. Same enumeration as export_cycles_cross.py so counts are
directly comparable with the published Table X.

Configs: TM30 (sanity), TM50 (sanity), TM55, TM61.
Reservoir sampling SAMPLE_N=8 per scenario, seed 7 (same protocol as cross).
Resume-safe: completed cells are skipped.
"""
import json
import pickle
import random
import sys
import time
from pathlib import Path

import networkx as nx

REPO = Path(r"D:\论文\2skillweaver\rebuttle_WWW\core")
WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
sys.path.insert(0, str(REPO))
from modules.multi_skill_pathfinder import UDGBuilder  # noqa: E402

random.seed(7)
KEYS = ["skillhub_s1", "skillhub_s2", "skillhub_s3", "skillhub_s4",
        "clawhub_s1", "clawhub_s2", "clawhub_s3", "clawhub_s4"]
TAU_MS = {"TM30": 0.30, "TM50": 0.50, "TM55": 0.55, "TM61": 0.61}
ETA, TAU_T, RHO = 0.56, 0.30, 0.3
SAMPLE_N = 8
RAW_CAP = 2_000_000
OUT = WS / "RQ1_cycle_discovery" / "analysis" / "quality_cross"
SUMMARY_PATH = OUT / "sampling_summary_tmsweep.json"

summary = []
done = set()
if SUMMARY_PATH.exists():
    summary = json.load(open(SUMMARY_PATH, encoding="utf-8"))
    done = {(c["config"], c["scenario"]) for c in summary}

for cfg_name, tau_m in TAU_MS.items():
    for key in KEYS:
        if (cfg_name, key) in done:
            print(f"[skip] {cfg_name}/{key}", flush=True)
            continue
        t0 = time.time()
        nm = pickle.load(open(WS / "RQ1_cycle_discovery" / "parsed" / f"{key}.pkl", "rb"))
        udg = UDGBuilder(tau_m=tau_m, tau_t=TAU_T, rho=RHO, eta=ETA,
                         w_type=0.35, w_input=0.35, w_sem=0.30)
        udg.skill_nodes = nm
        udg.build_skill_subgraphs()
        udg.match_all_skill_pairs()
        actions = udg.global_action_nodes
        skill_name = {sid: n.name for sid, n in nm.items()}

        G = nx.DiGraph()
        G.add_nodes_from(actions)
        G.add_edges_from(udg.global_edges)
        skill_of = {a: actions[a].parent_skill_id for a in G.nodes}

        total_raw, kept_total, capped = 0, 0, False
        reservoir, seen_kept = [], 0
        for scc in [c for c in nx.strongly_connected_components(G) if len(c) >= 3]:
            sub = G.subgraph(scc)
            for hop in range(3, 7):
                for cyc in nx.simple_cycles(sub, length_bound=hop):
                    if len(cyc) != hop:
                        continue
                    total_raw += 1
                    if total_raw >= RAW_CAP:
                        capped = True
                        break
                    us = {skill_of[a] for a in cyc}
                    if not (2 <= len(us) <= 4):
                        continue
                    kept_total += 1
                    seen_kept += 1
                    if len(reservoir) < SAMPLE_N:
                        reservoir.append(cyc)
                    else:
                        j = random.randint(0, seen_kept - 1)
                        if j < SAMPLE_N:
                            reservoir[j] = cyc
                if capped:
                    break
            if capped:
                break

        def action_brief(aid):
            a = actions[aid]
            ins = [{"name": getattr(p, "name", ""), "type": getattr(p, "type", "")}
                   for p in (getattr(a, "inputs", None) or [])]
            outs = [{"name": getattr(p, "name", ""), "type": getattr(p, "type", "")}
                    for p in (getattr(a, "outputs", None) or [])]
            return {
                "action": getattr(a, "name", aid),
                "skill": skill_name.get(skill_of[aid], skill_of[aid]),
                "desc": (getattr(a, "description", "") or "")[:200],
                "inputs": ins, "outputs": outs,
            }

        records = [{
            "cycle_id": f"{cfg_name}-{key}-{i}",
            "config": cfg_name, "scenario": key,
            "hop": len(cyc),
            "skills": sorted({action_brief(a)["skill"] for a in cyc}),
            "steps": [action_brief(a) for a in cyc],
        } for i, cyc in enumerate(reservoir)]

        cell = {"config": cfg_name, "scenario": key,
                "weights": {"w_type": 0.35, "w_input": 0.35, "w_sem": 0.30},
                "thresholds": {"eta": ETA, "tau_t": TAU_T, "tau_m": tau_m},
                "edges": len(udg.global_edges),
                "raw_cycles": total_raw, "kept_cycles": kept_total,
                "capped": capped, "sampled": len(records),
                "elapsed_s": round(time.time() - t0, 1)}
        summary.append(cell)
        SUMMARY_PATH.write_text(json.dumps(summary, ensure_ascii=False, indent=1),
                                encoding="utf-8")
        (OUT / f"cycles_{cfg_name}_{key}.json").write_text(
            json.dumps({"config": cfg_name, "scenario": key, "records": records},
                       ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"[{cfg_name}/{key}] edges={cell['edges']} kept={kept_total} "
              f"sampled={len(records)} capped={capped} ({cell['elapsed_s']}s)",
              flush=True)

print("\n=== totals ===")
for cfg_name in TAU_MS:
    cells = [c for c in summary if c["config"] == cfg_name]
    print(f"{cfg_name} (tau_m={TAU_MS[cfg_name]}): "
          f"total_kept={sum(c['kept_cycles'] for c in cells)} "
          f"sampled={sum(c['sampled'] for c in cells)} "
          f"per-scenario={[c['kept_cycles'] for c in cells]}")
