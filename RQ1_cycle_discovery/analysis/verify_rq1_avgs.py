# -*- coding: utf-8 -*-
"""核验：全量保留集口径的 per-scenario avg hop / avg skills / hop 分布。

与 materialize_supp.py 同口径：
- 原生环：eta=0.56, tau_m=0.30, W1 全枚举（8 场景）
- 补充环：sh_s1/s3/s4 在 eta=0.55, tau_m=0.50 池去重后 reservoir seed=7 取 350/134/48
用法: python verify_rq1_avgs.py <native|supp|all> [scene...]
结果写 verify_rq1_avgs.json
"""
import json
import pickle
import random
import sys
from pathlib import Path

import networkx as nx

REPO = Path(r"D:\论文\2skillweaver\rebuttle_WWW\core")
WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
sys.path.insert(0, str(REPO))
from modules.multi_skill_pathfinder import UDGBuilder  # noqa: E402

QX = WS / "RQ1_cycle_discovery" / "analysis" / "quality_cross"

NATIVE_KEYS = ["skillhub_s1", "skillhub_s2", "skillhub_s3", "skillhub_s4",
               "clawhub_s1", "clawhub_s2", "clawhub_s3", "clawhub_s4"]
SUPP = {"skillhub_s1": 350, "skillhub_s3": 134, "skillhub_s4": 48}


def enumerate_kept(key, eta, tau_m):
    nm = pickle.load(open(WS / "RQ1_cycle_discovery" / "parsed" / f"{key}.pkl", "rb"))
    udg = UDGBuilder(tau_m=tau_m, tau_t=0.30, rho=0.3, eta=eta,
                     w_type=0.35, w_input=0.35, w_sem=0.30)
    udg.skill_nodes = nm
    udg.build_skill_subgraphs()
    udg.match_all_skill_pairs()
    G = nx.DiGraph()
    G.add_nodes_from(udg.global_action_nodes)
    G.add_edges_from(udg.global_edges)
    so = {a: udg.global_action_nodes[a].parent_skill_id for a in G.nodes}
    cycles = []
    for comp in [c for c in nx.strongly_connected_components(G) if len(c) >= 3]:
        sub = G.subgraph(comp)
        for hop in range(3, 7):
            for cyc in nx.simple_cycles(sub, length_bound=hop):
                if len(cyc) != hop:
                    continue
                us = sorted({so[n] for n in cyc})
                if 2 <= len(us) <= 4:
                    cycles.append({"hop": hop, "nodes": tuple(cyc),
                                   "uskills": us})
    return cycles


mode = sys.argv[1] if len(sys.argv) > 1 else "all"
only = set(sys.argv[2:])

out_path = WS / "RQ1_cycle_discovery" / "analysis" / "verify_rq1_avgs.json"
out = json.loads(out_path.read_text(encoding="utf-8")) if out_path.exists() else {}

if mode in ("native", "all"):
    for key in NATIVE_KEYS:
        if only and key not in only:
            continue
        cyc = enumerate_kept(key, 0.56, 0.30)
        out.setdefault(key, {})["native"] = [
            {"hop": c["hop"], "uskills": c["uskills"]} for c in cyc]
        print(f"{key}: native kept={len(cyc)}", flush=True)

if mode in ("supp", "all"):
    for key, n_take in SUPP.items():
        if only and key not in only:
            continue
        cyc = enumerate_kept(key, 0.55, 0.50)
        seen, uniq = set(), []
        for c in sorted(cyc, key=lambda c: (c["hop"], c["nodes"])):
            sig = (c["hop"], frozenset(c["nodes"]))
            if sig in seen:
                continue
            seen.add(sig)
            uniq.append(c)
        rng = random.Random(7)
        reservoir = []
        for i, c in enumerate(uniq):
            if i < n_take:
                reservoir.append(c)
            else:
                j = rng.randint(0, i)
                if j < n_take:
                    reservoir[j] = c
        picked = sorted(reservoir, key=lambda c: (c["hop"], c["nodes"]))
        out.setdefault(key, {})["supp"] = [
            {"hop": c["hop"], "uskills": c["uskills"]} for c in picked]
        print(f"{key}: pool(dedup)={len(uniq)} picked={len(picked)}", flush=True)

out_path.write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")

# ---- 汇总 ----
def report(keys, label):
    by_hop = {3: 0, 4: 0, 5: 0, 6: 0}
    hops, usk = [], []
    for key in keys:
        if key not in out:
            continue
        allc = out[key].get("native", []) + out[key].get("supp", [])
        for c in allc:
            by_hop[c["hop"]] += 1
            hops.append(c["hop"])
            usk.append(len(c["uskills"]))
    tot = sum(by_hop.values())
    if not tot:
        print(f"[{label}] (no data)")
        return
    print(f"\n[{label}] total={tot} hop_dist=" +
          json.dumps({h: f"{by_hop[h]} ({by_hop[h]/tot:.1%})" for h in by_hop}) +
          f" avg_hop={sum(hops)/len(hops):.2f} avg_skills={sum(usk)/len(usk):.2f}")
    for key in keys:
        if key not in out:
            continue
        allc = out[key].get("native", []) + out[key].get("supp", [])
        if not allc:
            print(f"  {key}: (empty)")
            continue
        h = [c["hop"] for c in allc]
        u = [len(c["uskills"]) for c in allc]
        print(f"  {key}: n={len(allc)} avg_hop={sum(h)/len(h):.2f} avg_skills={sum(u)/len(u):.2f}")


report([k for k in NATIVE_KEYS if k.startswith("skillhub")], "SkillHub")
report([k for k in NATIVE_KEYS if k.startswith("clawhub")], "ClawHub")
report(NATIVE_KEYS, "Overall")
