# -*- coding: utf-8 -*-
"""Parameter sweep with LLM-assisted parsing (cached).

Stage 1 (parse): for each scenario dir, parse skills with
SkillGraphBuilder(use_llm_io_extraction=True); cache node_map pickle under
exp/parsed/<key>.pkl so the LLM is called exactly once per skill.
Stage 2 (sweep): for each cached scenario and each (eta, tau_t, tau_m, rho)
grid point, rebuild UDG + enumerate cycles (hop 3-6, 2-4 unique skills,
per-SCC raw cap 50000). Results appended as JSON lines to
exp/sweep_results.jsonl.
"""
import json
import os
import pickle
import sys
import time
from pathlib import Path

REPO = Path(r"D:\论文\2skillweaver\rebuttle_WWW\core")
WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
sys.path.insert(0, str(REPO))

from modules.multi_skill_pathfinder import UDGBuilder  # noqa: E402

DATASETS = WS / "datasets"
PARSED = WS / "RQ1_cycle_discovery" / "parsed"
OUT = WS / "RQ1_cycle_discovery" / "params" / "sweep_results.jsonl"
PARSED.mkdir(parents=True, exist_ok=True)

SCENARIOS = [
    ("skillhub", "s1-office-collaboration"),
    ("skillhub", "s2-content-creation"),
    ("skillhub", "s3-data-analysis"),
    ("skillhub", "s4-customer-service"),
    ("clawhub", "s1-office-collaboration"),
    ("clawhub", "s2-content-creation"),
    ("clawhub", "s3-data-analysis"),
    ("clawhub", "s4-customer-service"),
]

ETAS = [float(x) for x in os.environ.get("SWEEP_ETAS", "0.40,0.44,0.48").split(",")]
TAUS = [float(x) for x in os.environ.get("SWEEP_TAUS", "0.30").split(",")]
TAUMS = [float(x) for x in os.environ.get("SWEEP_TAUMS", "0.30").split(",")]
RHOS = [float(x) for x in os.environ.get("SWEEP_RHOS", "0.30").split(",")]
ONLY = set(os.environ.get("SWEEP_ONLY", "").split(",")) - {""}
MIN_HOP, MAX_HOP, MIN_U, MAX_U = 3, 6, 2, 4
CAP = 50000


def parse_stage(force=False, only=None):
    from modules.skill_graph_builder import SkillGraphBuilder
    for src, scen in SCENARIOS:
        key = f"{src}_{scen.split('-')[0]}"
        if only and key not in only:
            continue
        cache = PARSED / f"{key}.pkl"
        if cache.exists() and not force:
            print(f"[parse-skip] {key}", flush=True)
            continue
        t0 = time.time()
        builder = SkillGraphBuilder(
            use_llm_io_extraction=True,
            api_key=os.environ.get("DASHSCOPE_API_KEY", ""),
            model="deepseek-v3",
            base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
        )
        nodes = builder.parse_skill_directory(str(DATASETS / src / scen))
        node_map = {n.skill_id: n for n in nodes}
        with open(cache, "wb") as f:
            pickle.dump(node_map, f)
        print(f"[parse-done] {key}: {len(node_map)} skills {time.time()-t0:.0f}s", flush=True)


def sweep_stage():
    import networkx as nx
    out = OUT.open("a", encoding="utf-8")
    for src, scen in SCENARIOS:
        key = f"{src}_{scen.split('-')[0]}"
        if ONLY and key not in ONLY:
            continue
        with open(PARSED / f"{key}.pkl", "rb") as f:
            node_map = pickle.load(f)
        for eta in ETAS:
            for tau_t in TAUS:
                for tau_m in TAUMS:
                    for rho in RHOS:
                        t0 = time.time()
                        udg = UDGBuilder(tau_m=tau_m, tau_t=tau_t, rho=rho, eta=eta)
                        udg.skill_nodes = node_map
                        udg.build_skill_subgraphs()
                        udg.match_all_skill_pairs()
                        G = nx.DiGraph()
                        G.add_nodes_from(udg.global_action_nodes)
                        G.add_edges_from(udg.global_edges)
                        sccs = [c for c in nx.strongly_connected_components(G) if len(c) >= 3]
                        skill_of = {a: udg.global_action_nodes[a].parent_skill_id
                                    for a in G.nodes}
                        total_raw, kept, capped = 0, 0, False
                        for scc in sccs:
                            sub = G.subgraph(scc)
                            cnt = 0
                            for hop in range(MIN_HOP, MAX_HOP + 1):
                                for cyc in nx.simple_cycles(sub, length_bound=hop):
                                    if len(cyc) != hop:
                                        continue
                                    cnt += 1
                                    total_raw += 1
                                    us = {skill_of[a] for a in cyc}
                                    if MIN_U <= len(us) <= MAX_U:
                                        kept += 1
                                    if cnt >= CAP:
                                        capped = True
                                        break
                                if capped:
                                    break
                            if capped:
                                break
                        rec = {
                            "source": src, "scenario": scen, "key": key,
                            "eta": eta, "tau_t": tau_t, "tau_m": tau_m, "rho": rho,
                            "skills": len(node_map),
                            "actions": len(udg.global_action_nodes),
                            "edges": len(udg.global_edges),
                            "raw_paths": total_raw, "kept_cycles": kept,
                            "capped": capped,
                            "elapsed": round(time.time() - t0, 1),
                        }
                        out.write(json.dumps(rec, ensure_ascii=False) + "\n")
                        out.flush()
                        print(f"[sweep] {key} eta={eta} tau_t={tau_t} "
                              f"tau_m={tau_m} rho={rho}: edges={rec['edges']} "
                              f"kept={kept} raw={total_raw} capped={capped} "
                              f"({rec['elapsed']}s)", flush=True)
    out.close()


if __name__ == "__main__":
    if "--parse-only" in sys.argv:
        only = None
        if "--only" in sys.argv:
            only = set(sys.argv[sys.argv.index("--only") + 1].split(","))
        parse_stage(force="--force" in sys.argv, only=only)
    else:
        sweep_stage()
