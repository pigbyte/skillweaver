# -*- coding: utf-8 -*-
"""Diagnostic: how do UDG density and SCC sizes vary with thresholds?"""
import json
import sys
from pathlib import Path

REPO = Path(r"D:\论文\2skillweaver\rebuttle_WWW\core")
sys.path.insert(0, str(REPO))
from modules.skill_graph_builder import SkillGraphBuilder  # noqa: E402
from modules.multi_skill_pathfinder import UDGBuilder  # noqa: E402

import networkx as nx  # noqa: E402

SKILLS_DIR = sys.argv[1] if len(sys.argv) > 1 else \
    r"D:\论文\2skillweaver\rebuttle_WWW\datasets\skillhub\s1-office-collaboration"

builder = SkillGraphBuilder()
nodes = builder.parse_skill_directory(SKILLS_DIR)
node_map = {n.skill_id: n for n in nodes}
print(f"skills={len(node_map)}, actions={sum(len(n.actions) for n in node_map.values())}")

for eta in [0.35, 0.40, 0.44, 0.50, 0.55, 0.60]:
    udg = UDGBuilder(tau_m=0.3, tau_t=0.3, rho=0.3, eta=eta)
    udg.skill_nodes = node_map
    udg.build_skill_subgraphs()
    udg.match_all_skill_pairs()
    G = nx.DiGraph()
    for a in udg.global_action_nodes:
        G.add_node(a)
    for (s, t) in udg.global_edges:
        G.add_edge(s, t)
    sccs = [c for c in nx.strongly_connected_components(G) if len(c) >= 2]
    sccs.sort(key=len, reverse=True)
    print(f"eta={eta}: edges={len(udg.global_edges)}, "
          f"sccs>=2={len(sccs)}, top_scc_sizes={[len(c) for c in sccs[:5]]}")
