# -*- coding: utf-8 -*-
"""Topology analysis: why similar edge counts close into very different cycle counts."""
import json
import pickle
import sys
from pathlib import Path

import networkx as nx
import numpy as np

REPO = Path(r"D:\论文\2skillweaver\rebuttle_WWW\core")
WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
sys.path.insert(0, str(REPO))
from modules.multi_skill_pathfinder import UDGBuilder  # noqa: E402

KEYS = ["skillhub_s1", "skillhub_s2", "skillhub_s3", "skillhub_s4",
        "clawhub_s1", "clawhub_s2", "clawhub_s3", "clawhub_s4"]

rows = {}
for key in KEYS:
    nm = pickle.load(open(WS / "RQ1_cycle_discovery" / "parsed" / f"{key}.pkl", "rb"))
    udg = UDGBuilder(tau_m=0.3, tau_t=0.3, rho=0.3, eta=0.56)
    udg.skill_nodes = nm
    udg.build_skill_subgraphs()
    udg.match_all_skill_pairs()
    G = nx.DiGraph()
    G.add_nodes_from(udg.global_action_nodes)
    G.add_edges_from(udg.global_edges)
    skill_of = {a: udg.global_action_nodes[a].parent_skill_id for a in G.nodes}

    sccs = sorted((c for c in nx.strongly_connected_components(G) if len(c) >= 2),
                  key=len, reverse=True)
    scc3 = [c for c in sccs if len(c) >= 3]
    in_deg = dict(G.in_degree())
    out_deg = dict(G.out_degree())
    degs = np.array([in_deg[a] + out_deg[a] for a in G.nodes])
    # hub concentration: share of degree held by top-3 nodes
    top3_share = float(np.sort(degs)[-3:].sum() / max(degs.sum(), 1))
    # inter-skill connectivity: how many distinct skill pairs have >=1 edge
    skill_pairs = {(skill_of[s], skill_of[t]) for s, t in G.edges}
    rows[key] = {
        "nodes": G.number_of_nodes(),
        "edges": G.number_of_edges(),
        "scc_ge3_count": len(scc3),
        "largest_scc": len(sccs[0]) if sccs else 0,
        "nodes_in_scc_ge3": sum(len(c) for c in scc3),
        "top3_degree_share": round(top3_share, 3),
        "connected_skill_pairs": len(skill_pairs),
        "avg_inter_degree": round(float(np.mean(degs)) if len(degs) else 0, 2),
        "density": round(nx.density(G), 5),
    }
    print(f"[done] {key}: {rows[key]}", flush=True)

out = WS / "RQ1_cycle_discovery" / "analysis" / "topology.json"
out.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")

lines = ["# UDG topology at frozen config (eta=0.56)", "",
         "| Scenario | Nodes | Edges | SCCs>=3 | Largest SCC | Nodes in SCC>=3 | Connected skill-pairs | Top-3 degree share | Density |",
         "|---|---|---|---|---|---|---|---|---|"]
for k, r in rows.items():
    lines.append(f"| {k} | {r['nodes']} | {r['edges']} | {r['scc_ge3_count']} | "
                 f"{r['largest_scc']} | {r['nodes_in_scc_ge3']} | "
                 f"{r['connected_skill_pairs']} | {r['top3_degree_share']} | {r['density']} |")
(WS / "RQ1_cycle_discovery" / "analysis" / "topology.md").write_text("\n".join(lines), encoding="utf-8")
print("written")
