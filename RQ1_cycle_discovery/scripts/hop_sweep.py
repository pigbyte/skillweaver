# -*- coding: utf-8 -*-
"""Sweep hop upper bound at the recommended config (eta=0.55, tau_m=0.50, W1).
Also count distinct canonical skill-sequences (modulo rotation) per scenario.
"""
import json
import pickle
import sys
from pathlib import Path

import networkx as nx

REPO = Path(r"D:\论文\2skillweaver\rebuttle_WWW\core")
WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
sys.path.insert(0, str(REPO))
from modules.multi_skill_pathfinder import UDGBuilder  # noqa: E402

KEYS = ["skillhub_s1", "skillhub_s2", "skillhub_s3", "skillhub_s4",
        "clawhub_s1", "clawhub_s2", "clawhub_s3", "clawhub_s4"]
ETA, TAU_M, TAU_T, RHO = 0.55, 0.50, 0.30, 0.3
OUT = WS / "RQ1_cycle_discovery" / "analysis" / "quality_cross" / "hop_sweep.json"

results = json.load(open(OUT, encoding="utf-8")) if OUT.exists() else {}

for hop_max in (3, 4, 5):
    for key in KEYS:
        ck = f"h{hop_max}/{key}"
        if ck in results:
            continue
        nm = pickle.load(open(WS / "RQ1_cycle_discovery" / "parsed" / f"{key}.pkl", "rb"))
        udg = UDGBuilder(tau_m=TAU_M, tau_t=TAU_T, rho=RHO, eta=ETA,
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
        kept, pats = 0, set()
        for scc in [c for c in nx.strongly_connected_components(G) if len(c) >= 3]:
            sub = G.subgraph(scc)
            for hop in range(3, hop_max + 1):
                for cyc in nx.simple_cycles(sub, length_bound=hop):
                    if len(cyc) != hop:
                        continue
                    us = {skill_of[a] for a in cyc}
                    if not (2 <= len(us) <= 4):
                        continue
                    kept += 1
                    seq = tuple(sorted(skill_name.get(skill_of[a], skill_of[a])
                                       for a in cyc))
                    pats.add(seq)
        results[ck] = {"kept": kept, "patterns": len(pats)}
        OUT.write_text(json.dumps(results, ensure_ascii=False, indent=1),
                       encoding="utf-8")
        print(f"[{ck}] kept={kept} patterns={len(pats)}", flush=True)

print("\norder: sh_s1 sh_s2 sh_s3 sh_s4 ch_s1 ch_s2 ch_s3 ch_s4")
for hop_max in (3, 4, 5):
    ks = [results[f"h{hop_max}/{k}"]["kept"] for k in KEYS]
    ps = [results[f"h{hop_max}/{k}"]["patterns"] for k in KEYS]
    print(f"hop<= {hop_max} kept : " + " ".join(f"{c:>6,}" for c in ks))
    print(f"hop<= {hop_max} pats : " + " ".join(f"{c:>6,}" for c in ps))
