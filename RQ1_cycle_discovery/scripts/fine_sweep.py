# -*- coding: utf-8 -*-
"""Fine-grained count-only sweep to land every scenario in the hundreds.

W1 weights fixed. Grid: eta in {0.55, 0.56} x tau_m in {0.5,...,0.85}.
Reports kept cycles per scenario (no sampling). Resume-safe.
"""
import json
import pickle
import sys
import time
from pathlib import Path

import networkx as nx

REPO = Path(r"D:\论文\2skillweaver\rebuttle_WWW\core")
WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
sys.path.insert(0, str(REPO))
from modules.multi_skill_pathfinder import UDGBuilder  # noqa: E402

KEYS = ["skillhub_s1", "skillhub_s2", "skillhub_s3", "skillhub_s4",
        "clawhub_s1", "clawhub_s2", "clawhub_s3", "clawhub_s4"]
ETAS = [0.55, 0.56]
TAU_MS = [0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85]
TAU_T, RHO = 0.30, 0.3
RAW_CAP = 2_000_000
OUT = WS / "RQ1_cycle_discovery" / "analysis" / "quality_cross" / "fine_sweep_counts.json"

results = json.load(open(OUT, encoding="utf-8")) if OUT.exists() else {}
done = set(results)

for eta in ETAS:
    for tau_m in TAU_MS:
        tag = f"eta{eta:.2f}_tm{tau_m:.2f}"
        for key in KEYS:
            ck = f"{tag}/{key}"
            if ck in done:
                continue
            t0 = time.time()
            nm = pickle.load(open(WS / "RQ1_cycle_discovery" / "parsed" / f"{key}.pkl", "rb"))
            udg = UDGBuilder(tau_m=tau_m, tau_t=TAU_T, rho=RHO, eta=eta,
                             w_type=0.35, w_input=0.35, w_sem=0.30)
            udg.skill_nodes = nm
            udg.build_skill_subgraphs()
            udg.match_all_skill_pairs()
            actions = udg.global_action_nodes
            G = nx.DiGraph()
            G.add_nodes_from(actions)
            G.add_edges_from(udg.global_edges)
            skill_of = {a: actions[a].parent_skill_id for a in G.nodes}
            total_raw, kept, capped = 0, 0, False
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
                        if 2 <= len({skill_of[a] for a in cyc}) <= 4:
                            kept += 1
                    if capped:
                        break
                if capped:
                    break
            results[ck] = {"edges": len(udg.global_edges), "kept": kept,
                           "capped": capped, "t": round(time.time() - t0, 1)}
            OUT.write_text(json.dumps(results, ensure_ascii=False, indent=1),
                           encoding="utf-8")
            print(f"[{ck}] edges={results[ck]['edges']} kept={kept} "
                  f"capped={capped} ({results[ck]['t']}s)", flush=True)

# summary table
print("\neta\\tm   " + "".join(f"tm={m:.2f}  " for m in TAU_MS))
for eta in ETAS:
    row = f"eta={eta:.2f} "
    for m in TAU_MS:
        tag = f"eta{eta:.2f}_tm{m:.2f}"
        tot = sum(results[f"{tag}/{k}"]["kept"] for k in KEYS)
        row += f"{tot:>8,}  "
    print(row)
print("\nper-scenario (eta=0.55):")
for m in TAU_MS:
    tag = f"eta0.55_tm{m:.2f}"
    cells = [results[f"{tag}/{k}"]["kept"] for k in KEYS]
    print(f"  tm={m:.2f}: " + " ".join(f"{c:>7,}" for c in cells))
print("\nper-scenario (eta=0.56):")
for m in TAU_MS:
    tag = f"eta0.56_tm{m:.2f}"
    cells = [results[f"{tag}/{k}"]["kept"] for k in KEYS]
    print(f"  tm={m:.2f}: " + " ".join(f"{c:>7,}" for c in cells))
