# -*- coding: utf-8 -*-
"""重枚举 skillhub_s2 在全部受影响参数格下的保留环数。

用法: python reenum_s2.py <pkl路径> <tag>
输出每格一行: tag|w|eta|tau_m|kept|actions|edges
口径与 RQ1 一致: hop in [3,6], unique skills in [2,4], 无 frozenset 去重(=旋转去重口径)。
"""
import pickle
import sys
from pathlib import Path

import networkx as nx

REPO = Path(r"D:\论文\2skillweaver\rebuttle_WWW\core")
WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
sys.path.insert(0, str(REPO))
from modules.multi_skill_pathfinder import UDGBuilder  # noqa: E402

W1 = (0.35, 0.35, 0.30)
W2 = (0.60, 0.20, 0.20)
ETAS = [0.540, 0.545, 0.550, 0.555, 0.560, 0.565, 0.570, 0.575, 0.580]

# (weights, eta, tau_m) 参数格
CELLS = ([(W1, e, 0.30) for e in ETAS] + [(W1, e, 0.50) for e in ETAS] +
         [(W1, 0.560, 0.55), (W1, 0.560, 0.61)] +
         [(W2, 0.540, 0.30), (W2, 0.550, 0.30), (W2, 0.560, 0.30), (W2, 0.560, 0.50)])

pkl_path, tag = sys.argv[1], sys.argv[2]
nm = pickle.load(open(pkl_path, "rb"))
for (w, eta, tm) in CELLS:
    udg = UDGBuilder(tau_m=tm, tau_t=0.30, rho=0.3, eta=eta,
                     w_type=w[0], w_input=w[1], w_sem=w[2])
    udg.skill_nodes = nm
    udg.build_skill_subgraphs()
    udg.match_all_skill_pairs()
    G = nx.DiGraph()
    G.add_nodes_from(udg.global_action_nodes)
    G.add_edges_from(udg.global_edges)
    skill_of = {a: udg.global_action_nodes[a].parent_skill_id for a in G.nodes}
    kept = 0
    for comp in [c for c in nx.strongly_connected_components(G) if len(c) >= 3]:
        sub = G.subgraph(comp)
        for hop in range(3, 7):
            for cyc in nx.simple_cycles(sub, length_bound=hop):
                if len(cyc) != hop:
                    continue
                us = {skill_of[n] for n in cyc}
                if 2 <= len(us) <= 4:
                    kept += 1
    wtag = "W1" if w == W1 else "W2"
    print(f"{tag}|{wtag}|{eta:.3f}|{tm:.2f}|{kept}|{len(G.nodes)}|{len(G.edges)}", flush=True)
