# -*- coding: utf-8 -*-
"""Fine-grained eta sweep for the RQ1 sensitivity figure.

Grid: eta in {0.540..0.580 step 0.005} x tau_m in {0.30, 0.50}, W1 weights.
Count-only + small sample (<=4/scenario) for quality judging at new cells.
Skips combos already evaluated elsewhere:
  (0.550,0.30)=W1T15, (0.550,0.50)=W1T15m5, (0.560,0.30)=C2, (0.560,0.50)=C3.
Time-boxed: saves progress and exits after ~230 s; rerun to continue.
"""
import json
import pickle
import random
import sys
import time
from pathlib import Path

import networkx as nx

REPO = Path(r"D:\论文\2skillweaver\rebuttle_WWW\core")
WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
sys.path.insert(0, str(REPO))
from modules.multi_skill_pathfinder import UDGBuilder  # noqa: E402

random.seed(7)
KEYS = ["skillhub_s1", "skillhub_s2", "skillhub_s3", "skillhub_s4",
        "clawhub_s1", "clawhub_s2", "clawhub_s3", "clawhub_s4"]
ETAS = [0.540, 0.545, 0.550, 0.555, 0.560, 0.565, 0.570, 0.575, 0.580]
TAU_MS = [0.30, 0.50]
SKIP = {(0.550, 0.30), (0.550, 0.50), (0.560, 0.30), (0.560, 0.50)}
TAU_T, RHO = 0.30, 0.3
SAMPLE_N = 4
RAW_CAP = 2_000_000
DEADLINE = 230.0
OUT = WS / "RQ1_cycle_discovery" / "analysis" / "quality_cross"
SUMMARY_PATH = OUT / "sampling_summary_fineeta.json"

summary = []
done = set()
if SUMMARY_PATH.exists():
    summary = json.load(open(SUMMARY_PATH, encoding="utf-8"))
    done = {(c["eta"], c["tau_m"], c["scenario"]) for c in summary}

t_start = time.time()
for eta in ETAS:
    for tau_m in TAU_MS:
        if (eta, tau_m) in SKIP:
            continue
        for key in KEYS:
            if (eta, tau_m, key) in done:
                continue
            if time.time() - t_start > DEADLINE:
                print("DEADLINE reached, saving progress", flush=True)
                SUMMARY_PATH.write_text(json.dumps(summary, ensure_ascii=False,
                                                   indent=2), encoding="utf-8")
                sys.exit(0)
            t0 = time.time()
            tag = f"e{eta:.3f}tm{tau_m:.2f}"
            nm = pickle.load(open(WS / "RQ1_cycle_discovery" / "parsed" / f"{key}.pkl", "rb"))
            udg = UDGBuilder(tau_m=tau_m, tau_t=TAU_T, rho=RHO, eta=eta,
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

            total_raw, kept_total, capped = 0, 0, False
            reservoir, seen_kept = [], 0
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
                        us = {skill_of[a] for a in cyc}
                        if not (2 <= len(us) <= 4):
                            continue
                        kept_total += 1
                        seen_kept += 1
                        if len(reservoir) < SAMPLE_N:
                            reservoir.append(cyc)
                        else:
                            j = random.randint(0, seen_kept - 1)
                            if j < SAMPLE_N:
                                reservoir[j] = cyc
                    if capped:
                        break
                if capped:
                    break

            def action_brief(aid):
                a = actions[aid]
                ins = [{"name": getattr(p, "name", ""), "type": getattr(p, "type", "")}
                       for p in (getattr(a, "inputs", None) or [])]
                outs = [{"name": getattr(p, "name", ""), "type": getattr(p, "type", "")}
                        for p in (getattr(a, "outputs", None) or [])]
                return {"action": getattr(a, "name", aid),
                        "skill": skill_name.get(skill_of[aid], skill_of[aid]),
                        "desc": (getattr(a, "description", "") or "")[:200],
                        "inputs": ins, "outputs": outs}

            records = [{
                "cycle_id": f"{tag}-{key}-{i}",
                "config": tag, "scenario": key,
                "hop": len(cyc),
                "skills": sorted({action_brief(a)["skill"] for a in cyc}),
                "steps": [action_brief(a) for a in cyc],
            } for i, cyc in enumerate(reservoir)]

            cell = {"eta": eta, "tau_m": tau_m, "scenario": key,
                    "edges": len(udg.global_edges),
                    "raw_cycles": total_raw, "kept_cycles": kept_total,
                    "capped": capped, "sampled": len(records),
                    "elapsed_s": round(time.time() - t0, 1)}
            summary.append(cell)
            (OUT / f"cycles_{tag}_{key}.json").write_text(
                json.dumps({"cell": cell, "records": records},
                           ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"[{tag}/{key}] edges={cell['edges']} raw={total_raw} "
                  f"kept={kept_total} capped={capped} sampled={len(records)} "
                  f"({cell['elapsed_s']}s)", flush=True)

SUMMARY_PATH.write_text(json.dumps(summary, ensure_ascii=False, indent=2),
                        encoding="utf-8")
print("DONE. cells:", len(summary), "sampled:",
      sum(c["sampled"] for c in summary))
