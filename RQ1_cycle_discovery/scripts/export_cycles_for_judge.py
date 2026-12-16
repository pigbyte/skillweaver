# -*- coding: utf-8 -*-
"""Export sampled cycles (with full content) for quality judging across configs.

Configs (fixed parse from exp/parsed/*.pkl, so only parameters vary):
  C1 eta=0.54 tau_t=0.30 tau_m=0.30   (lenient)
  C2 eta=0.56 tau_t=0.30 tau_m=0.30   (frozen default)
  C3 eta=0.56 tau_t=0.30 tau_m=0.50   (strict param match)

For each config x scenario: enumerate cycles (hop 3-6, 2-4 unique skills),
count exactly (cap 2,000,000 raw), reservoir-sample up to 8 kept cycles,
export JSON with action descriptions + I/O for judging.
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
CONFIGS = {
    "C1_eta054": dict(eta=0.54, tau_t=0.30, tau_m=0.30),
    "C2_eta056": dict(eta=0.56, tau_t=0.30, tau_m=0.30),
    "C3_eta056_tm050": dict(eta=0.56, tau_t=0.30, tau_m=0.50),
}
SAMPLE_N = 8
RAW_CAP = 2_000_000
OUT = WS / "RQ1_cycle_discovery" / "analysis" / "quality"
OUT.mkdir(parents=True, exist_ok=True)

summary = []
for cfg_name, cfg in CONFIGS.items():
    for key in KEYS:
        t0 = time.time()
        nm = pickle.load(open(WS / "RQ1_cycle_discovery" / "parsed" / f"{key}.pkl", "rb"))
        udg = UDGBuilder(tau_m=cfg["tau_m"], tau_t=cfg["tau_t"], rho=0.3, eta=cfg["eta"])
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

        cell = {"config": cfg_name, "scenario": key, "edges": len(udg.global_edges),
                "raw_cycles": total_raw, "kept_cycles": kept_total, "capped": capped,
                "sampled": len(records), "elapsed_s": round(time.time() - t0, 1)}
        summary.append(cell)
        (OUT / f"cycles_{cfg_name}_{key}.json").write_text(
            json.dumps({"cell": cell, "records": records}, ensure_ascii=False, indent=1),
            encoding="utf-8")
        print(f"[{cfg_name}/{key}] edges={cell['edges']} raw={total_raw} "
              f"kept={kept_total} capped={capped} sampled={len(records)} "
              f"({cell['elapsed_s']}s)", flush=True)

(OUT / "sampling_summary.json").write_text(
    json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
print("total sampled cycles:", sum(c["sampled"] for c in summary))
