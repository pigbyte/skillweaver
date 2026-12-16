# -*- coding: utf-8 -*-
"""Sweep tau_t and rho at eta=0.55, tau_m=0.50 (count-only)."""
import json
import pickle
import sys
import time
from pathlib import Path

import networkx as nx

REPO = Path(r"D:\论文\2skillweaver\rebuttle_WWW\core")
WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
sys.path.insert(0, str(REPO))
from modules.multi_skill_pathfinder import UDGBuilder  # noqa: E402

KEYS = ["skillhub_s1", "skillhub_s2", "skillhub_s3", "skillhub_s4",
        "clawhub_s1", "clawhub_s2", "clawhub_s3", "clawhub_s4"]
GRID = [(0.3, 0.4), (0.3, 0.5), (0.3, 0.6), (0.3, 0.7), (0.3, 0.8), (0.3, 0.9), (0.3, 1.0),
        (0.4, 0.3), (0.5, 0.3), (0.55, 0.3), (0.58, 0.3), (0.6, 0.3)]
ETA, TAU_M, RAW_CAP = 0.55, 0.50, 2_000_000
OUT = WS / "RQ1_cycle_discovery" / "analysis" / "quality_cross" / "fine_sweep_counts4.json"

results = json.load(open(OUT, encoding="utf-8")) if OUT.exists() else {}

for tau_t, rho in GRID:
    tag = f"tt{tau_t}_r{rho}"
    for key in KEYS:
        ck = f"{tag}/{key}"
        if ck in results:
            continue
        t0 = time.time()
        nm = pickle.load(open(WS / "RQ1_cycle_discovery" / "parsed" / f"{key}.pkl", "rb"))
        udg = UDGBuilder(tau_m=TAU_M, tau_t=tau_t, rho=rho, eta=ETA,
                         w_type=0.35, w_input=0.35, w_sem=0.30)
        udg.skill_nodes = nm
        udg.build_skill_subgraphs()
        udg.match_all_skill_pairs()
        actions = udg.global_action_nodes
        G = nx.DiGraph()
        G.add_nodes_from(actions)
        G.add_edges_from(udg.global_edges)
        skill_of = {a: actions[a].parent_skill_id for a in G.nodes}
        total_raw, kept, capped = 0, 0, False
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
                    if 2 <= len({skill_of[a] for a in cyc}) <= 4:
                        kept += 1
                if capped:
                    break
            if capped:
                break
        results[ck] = {"edges": len(udg.global_edges), "kept": kept,
                       "capped": capped}
        OUT.write_text(json.dumps(results, ensure_ascii=False, indent=1),
                       encoding="utf-8")
        print(f"[{ck}] edges={results[ck]['edges']} kept={kept} "
              f"capped={capped} ({time.time()-t0:.1f}s)", flush=True)

print("\nper-scenario kept (order: sh_s1 sh_s2 sh_s3 sh_s4 ch_s1 ch_s2 ch_s3 ch_s4)")
for tau_t, rho in GRID:
    tag = f"tt{tau_t}_r{rho}"
    cells = [results[f"{tag}/{k}"]["kept"] for k in KEYS]
    print(f"  tt={tau_t} rho={rho}: " + " ".join(f"{c:>7,}" for c in cells))
