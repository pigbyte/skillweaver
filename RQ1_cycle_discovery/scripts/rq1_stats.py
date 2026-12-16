# -*- coding: utf-8 -*-
"""默认参数下分市场的统计：raw 环数、保留环数、保留环 hop 分布。
用法: python rq1_stats.py <key> [<key>...]  输出每场景一行 json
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

for key in sys.argv[1:]:
    nm = pickle.load(open(WS / "RQ1_cycle_discovery" / "parsed" / f"{key}.pkl", "rb"))
    udg = UDGBuilder(tau_m=0.30, tau_t=0.30, rho=0.3, eta=0.56,
                     w_type=0.35, w_input=0.35, w_sem=0.30)
    udg.skill_nodes = nm
    udg.build_skill_subgraphs()
    udg.match_all_skill_pairs()
    G = nx.DiGraph()
    G.add_nodes_from(udg.global_action_nodes)
    G.add_edges_from(udg.global_edges)
    so = {a: udg.global_action_nodes[a].parent_skill_id for a in G.nodes}
    raw = 0
    by_hop = {3: 0, 4: 0, 5: 0, 6: 0}
    kept = 0
    for comp in [c for c in nx.strongly_connected_components(G) if len(c) >= 3]:
        sub = G.subgraph(comp)
        for hop in range(3, 7):
            for cyc in nx.simple_cycles(sub, length_bound=hop):
                if len(cyc) != hop:
                    continue
                raw += 1
                us = {so[n] for n in cyc}
                if 2 <= len(us) <= 4:
                    kept += 1
                    by_hop[hop] += 1
    print(json.dumps({"key": key, "raw": raw, "kept": kept, "by_hop": by_hop}), flush=True)
