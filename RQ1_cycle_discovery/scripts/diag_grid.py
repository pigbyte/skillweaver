# -*- coding: utf-8 -*-
"""Grid diagnostic: enumeration-feasible region for the new corpus.

For each (eta, tau_t, rho): build UDG, enumerate cycles with a hard cap per
SCC, report raw cycles / elapsed / distinct-skill-filtered count.
"""
import sys
import time
from pathlib import Path

REPO = Path(r"D:\论文\2skillweaver\rebuttle_WWW\core")
sys.path.insert(0, str(REPO))
import networkx as nx  # noqa: E402
from modules.multi_skill_pathfinder import UDGBuilder  # noqa: E402

SKILLS_DIR = sys.argv[1] if len(sys.argv) > 1 else \
    r"D:\论文\2skillweaver\rebuttle_WWW\datasets\skillhub\s1-office-collaboration"

from modules.skill_graph_builder import SkillGraphBuilder  # noqa: E402
b = SkillGraphBuilder()
nodes = b.parse_skill_directory(SKILLS_DIR)
node_map = {n.skill_id: n for n in nodes}
print(f"parsed {len(node_map)} skills", flush=True)

MIN_HOP, MAX_HOP, MAX_SKILLS = 3, 6, 4
CAP = 20000  # per-SCC enumeration cap (diagnostic safety)


def enumerate_capped(G, scc, min_hop, max_hop, cap):
    sub = G.subgraph(scc)
    skill_of = {a: udg.global_action_nodes[a].parent_skill_id for a in sub.nodes}
    count = 0
    kept = 0
    for hop in range(min_hop, max_hop + 1):
        for cyc in nx.simple_cycles(sub, length_bound=hop):
            if len(cyc) != hop:
                continue
            count += 1
            us = {skill_of[a] for a in cyc}
            if 2 <= len(us) <= MAX_SKILLS:
                kept += 1
            if count >= cap:
                return count, kept, True
    return count, kept, False


ETAS = [float(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else \
    [0.45, 0.48, 0.50, 0.52]
TAUS = [float(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else [0.3, 0.4]

for eta in ETAS:
    for tau_t in TAUS:
        rho = 0.3
        t0 = time.time()
        udg = UDGBuilder(tau_m=0.3, tau_t=tau_t, rho=rho, eta=eta)
        udg.skill_nodes = node_map
        udg.build_skill_subgraphs()
        udg.match_all_skill_pairs()
        G = nx.DiGraph()
        for a in udg.global_action_nodes:
            G.add_node(a)
        for (s, t) in udg.global_edges:
            G.add_edge(s, t)
        sccs = sorted((c for c in nx.strongly_connected_components(G) if len(c) >= 3),
                      key=len, reverse=True)
        total_raw, total_kept, capped = 0, 0, False
        for scc in sccs:
            r, k, c = enumerate_capped(G, scc, MIN_HOP, MAX_HOP, CAP)
            total_raw += r
            total_kept += k
            capped = capped or c
        el = time.time() - t0
        print(f"eta={eta} tau_t={tau_t} rho={rho}: edges={len(udg.global_edges):5d} "
              f"scc_max={len(sccs[0]) if sccs else 0:3d} raw={total_raw:6d} "
              f"kept={total_kept:5d} capped={capped} {el:.1f}s", flush=True)
