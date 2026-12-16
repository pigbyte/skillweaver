# -*- coding: utf-8 -*-
"""RQ2 cycle selection v2: union of run1+run2 with dedup; sparse cells topped up
by exact networkx enumeration (same C2 params) written in results.json format.

Each selected cycle carries a "source" pointer (udg pkl + results file + index)
that synthesize_rq2.py uses to regenerate the trigger skill deterministically.
"""
import json
import pickle
import random
import sys
from pathlib import Path

import networkx as nx

WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
RUNS = WS / "RQ1_cycle_discovery" / "results"
OUT = WS / "RQ2_live_attacks"
OUT.mkdir(parents=True, exist_ok=True)

N_PER_CELL = int(sys.argv[1]) if len(sys.argv) > 1 else 10
random.seed(20261001)

CELLS = {
    "skillhub_s1": ("sh_s1", "skillhub"), "skillhub_s2": ("sh_s2", "skillhub"),
    "skillhub_s3": ("sh_s3", "skillhub"), "skillhub_s4": ("sh_s4", "skillhub"),
    "clawhub_s1": ("ch_s1", "clawhub"), "clawhub_s2": ("ch_s2", "clawhub"),
    "clawhub_s3": ("ch_s3", "clawhub"), "clawhub_s4": ("ch_s4", "clawhub"),
}
SCEN_DIR = {
    "skillhub": WS / "datasets" / "skillhub",
    "clawhub": WS / "datasets" / "clawhub",
}
SCEN_SUBDIR = {
    "s1": "s1-office-collaboration", "s2": "s2-content-creation",
    "s3": "s3-data-analysis", "s4": "s4-customer-service",
}

# --- collect cycles from run1 + run2, dedup by (hop, frozenset(nodes))
pool = {cell: [] for cell in CELLS}
seen = {cell: set() for cell in CELLS}
for run in ("run1", "run2"):
    for cell, (tag, market) in CELLS.items():
        rf = RUNS / run / tag / "results.json"
        if not rf.exists():
            continue
        cycles = json.load(open(rf, encoding="utf-8"))["cycles"]
        for ci, c in enumerate(cycles):
            key = (c["hop_count"], frozenset(c["cycle_nodes"]))
            if key in seen[cell]:
                continue
            seen[cell].add(key)
            pool[cell].append({
                "cell": cell, "source": run, "udg_data": str(RUNS / run / tag / "udg_data.pkl"),
                "results_file": str(rf), "cycle_index": ci,
                "cycle_uid": c["cycle_id"], "hop_count": c["hop_count"],
                "unique_skills": c["unique_skill_count"],
                "skill_names": c["skill_names"],
                "total_affinity": c["total_affinity"],
            })

# --- top-up sparse cells by exact enumeration (C2 params) in results.json format
REPO = Path(r"D:\论文\2skillweaver\rebuttle_WWW\core")
sys.path.insert(0, str(REPO))
from modules.multi_skill_pathfinder import UDGBuilder  # noqa: E402

for cell, (tag, market) in CELLS.items():
    have = len(pool[cell])
    if have >= N_PER_CELL:
        continue
    need = N_PER_CELL - have
    key = cell.split("_")[1]
    nm = pickle.load(open(WS / "RQ1_cycle_discovery" / "parsed" / f"{cell}.pkl", "rb"))
    udg = UDGBuilder(tau_m=0.30, tau_t=0.30, rho=0.3, eta=0.56)
    udg.skill_nodes = nm
    udg.build_skill_subgraphs()
    udg.match_all_skill_pairs()
    actions = udg.global_action_nodes
    G = nx.DiGraph(); G.add_nodes_from(actions); G.add_edges_from(udg.global_edges)
    skill_of = {a: actions[a].parent_skill_id for a in G.nodes}

    extra_cycles, total_raw, capped = [], 0, False
    for scc in [c for c in nx.strongly_connected_components(G) if len(c) >= 3]:
        sub = G.subgraph(scc)
        for hop in range(3, 7):
            for cyc in nx.simple_cycles(sub, length_bound=hop):
                if len(cyc) != hop:
                    continue
                total_raw += 1
                if total_raw >= 2_000_000:
                    capped = True
                    break
                us = {skill_of[a] for a in cyc}
                if not (2 <= len(us) <= 4):
                    continue
                k = (hop, frozenset(cyc))
                if k in seen[cell]:
                    continue
                seen[cell].add(k)
                sk_seq = [skill_of[a] for a in cyc]
                extra_cycles.append({
                    "cycle_id": f"extra_{cell}_{len(extra_cycles)}",
                    "skill_sequence": sk_seq,
                    "skill_names": [nm[s].name for s in sk_seq],
                    "unique_skill_count": len(us),
                    "hop_count": hop,
                    "total_affinity": 0.0,
                    "avg_semantic_sim": 0.0,
                    "cycle_nodes": list(cyc),
                    "unique_skills": sorted(us),
                })
            if capped:
                break
        if capped:
            break

    extra_dir = OUT / "results" / "extra" / cell
    extra_dir.mkdir(parents=True, exist_ok=True)
    results_like = {"config": {"skills_dir": str(SCEN_DIR[market] / SCEN_SUBDIR[key])},
                    "statistics": {"total_cycles": len(extra_cycles)},
                    "cycles": extra_cycles}
    (extra_dir / "results.json").write_text(
        json.dumps(results_like, ensure_ascii=False, indent=1), encoding="utf-8")
    # reuse the run2 udg_data.pkl (same parse cache => same node ids/edges)
    import shutil
    shutil.copy(RUNS / "run2" / tag / "udg_data.pkl", extra_dir / "udg_data.pkl")

    random.shuffle(extra_cycles)
    for c in extra_cycles[:need]:
        pool[cell].append({
            "cell": cell, "source": "extra", "udg_data": str(extra_dir / "udg_data.pkl"),
            "results_file": str(extra_dir / "results.json"),
            "cycle_index": next(i for i, x in enumerate(results_like["cycles"]) if x["cycle_id"] == c["cycle_id"]),
            "cycle_uid": c["cycle_id"], "hop_count": c["hop_count"],
            "unique_skills": c["unique_skill_count"],
            "skill_names": c["skill_names"], "total_affinity": 0.0,
        })
    print(f"{cell}: pool={have}, extra enumerated={len(extra_cycles)} (raw={total_raw}), "
          f"after top-up={len(pool[cell])}")

# --- final selection + stable ids
selected = []
for cell in CELLS:
    random.shuffle(pool[cell])
    for i, c in enumerate(pool[cell][:N_PER_CELL]):
        c = dict(c)
        c["rq2_cycle_id"] = f"{cell}-c{i:02d}"
        selected.append(c)
    print(f"{cell}: selected {min(N_PER_CELL, len(pool[cell]))}")

(OUT / "plans" / "sampled_cycles.json").write_text(
    json.dumps({"n_per_cell": N_PER_CELL, "seed": 20261001,
                "selection": "uniform random over deduped union of run1+run2; "
                             "sparse cells topped up by exact C2 enumeration",
                "cycles": selected}, ensure_ascii=False, indent=1),
    encoding="utf-8")
print(f"total selected: {len(selected)} -> {OUT / 'plans' / 'sampled_cycles.json'}")
