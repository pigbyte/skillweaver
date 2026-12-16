# -*- coding: utf-8 -*-
"""对比四种 cycle 去重口径在各场景下的保留环数（eta=0.56, tau_m=0.30, W1）。

口径：
  A kept_filter   = 仅论文过滤（hop in [3,6] 且 unique skills in [2,4]），无显式去重
                    （旋转重复已由 simple_cycles/Johnson 天然消除）
  B skill_seq     = A + 按 (hop, 技能访问序列的规范旋转) 去重
                    —— 同一组技能、同一访问顺序、不同 action 实例只留一条
  C skill_set     = A + 按 (hop, frozenset(技能集合)) 去重
  D action_set    = A + 按 (hop, frozenset(action 集合)) 去重（= 论文 deduplicate_cycles）
"""
import sys
import pickle
from pathlib import Path

import networkx as nx

REPO = Path(r"D:\论文\2skillweaver\rebuttle_WWW\core")
WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
sys.path.insert(0, str(REPO))
from modules.multi_skill_pathfinder import UDGBuilder  # noqa: E402

ETA, TAU_M = 0.56, 0.30


def canon_rotation(seq):
    """元组序列的规范旋转（取字典序最小的旋转）。"""
    n = len(seq)
    return min(tuple(seq[i:] + seq[:i]) for i in range(n))


keys = sys.argv[1:]
for key in keys:
    nm = pickle.load(open(WS / "RQ1_cycle_discovery" / "parsed" / f"{key}.pkl", "rb"))
    udg = UDGBuilder(tau_m=TAU_M, tau_t=0.30, rho=0.3, eta=ETA,
                     w_type=0.35, w_input=0.35, w_sem=0.30)
    udg.skill_nodes = nm
    udg.build_skill_subgraphs()
    udg.match_all_skill_pairs()
    actions = udg.global_action_nodes

    G = nx.DiGraph()
    G.add_nodes_from(actions)
    G.add_edges_from(udg.global_edges)
    skill_of = {a: actions[a].parent_skill_id for a in G.nodes}

    cnt = {"A": 0, "B": 0, "C": 0, "D": 0}
    seenB, seenC, seenD = set(), set(), set()
    for comp in [c for c in nx.strongly_connected_components(G) if len(c) >= 3]:
        sub = G.subgraph(comp)
        for hop in range(3, 7):
            for cyc in nx.simple_cycles(sub, length_bound=hop):
                if len(cyc) != hop:
                    continue
                uskills = {skill_of[n] for n in cyc}
                if not (2 <= len(uskills) <= 4):
                    continue
                cnt["A"] += 1
                kB = (hop, canon_rotation([skill_of[n] for n in cyc]))
                kC = (hop, frozenset(uskills))
                kD = (hop, frozenset(cyc))
                if kB not in seenB:
                    seenB.add(kB)
                    cnt["B"] += 1
                if kC not in seenC:
                    seenC.add(kC)
                    cnt["C"] += 1
                if kD not in seenD:
                    seenD.add(kD)
                    cnt["D"] += 1
    print(f"{key}: A={cnt['A']} B(skill_seq)={cnt['B']} "
          f"C(skill_set)={cnt['C']} D(action_set/paper)={cnt['D']}", flush=True)
