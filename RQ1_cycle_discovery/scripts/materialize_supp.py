# -*- coding: utf-8 -*-
"""物化补充环并输出最终保留集合的完整统计。

- 原生环：8 场景在默认参数 (eta=0.56, tau_m=0.30, W1) 下全枚举；
- 补充环：skillhub_s1/s3/s4 在 eta=0.55, tau_m=0.50 池中去重后
  按规范序取 350/134/48（与论文报告数量一致），存
  exp/RQ1/analysis/quality_cross/supplement_cycles_final.json；
- 输出各场景及两市场合计的 hop 分布、平均 hop / 平均技能数（全量保留集）。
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
    name = {sid: n.name for sid, n in nm.items()}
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
    return cycles, so, name


# ---- 原生环 ----
stats = {}
supp_records = {}
for key in NATIVE_KEYS:
    cyc, so, name = enumerate_kept(key, 0.56, 0.30)
    stats[key] = {"native": cyc}
    print(f"{key}: native kept={len(cyc)}", flush=True)

# ---- 补充环（无偏 reservoir 采样物化 350/134/48，seed=7） ----
for key, n_take in SUPP.items():
    cyc, so, name = enumerate_kept(key, 0.55, 0.50)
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
    stats[key]["supp"] = picked
    supp_records[key] = [
        {"cycle_id": f"SUPPFINAL-{key}-{i}", "scenario": key,
         "hop": c["hop"], "skills": [name[s] for s in c["uskills"]],
         "nodes": list(c["nodes"])}
        for i, c in enumerate(picked)]
    print(f"{key}: pool(dedup)={len(uniq)}, picked={len(picked)}, "
          f"hop_dist={ {h: sum(1 for c in picked if c['hop'] == h) for h in (3,4,5,6)} }",
          flush=True)

(QX / "supplement_cycles_final.json").write_text(
    json.dumps(supp_records, ensure_ascii=False, indent=1), encoding="utf-8")

# ---- 汇总统计 ----
def report(keys, label):
    by_hop = {3: 0, 4: 0, 5: 0, 6: 0}
    hops, usk = [], []
    for key in keys:
        allc = stats[key]["native"] + stats[key].get("supp", [])
        for c in allc:
            by_hop[c["hop"]] += 1
            hops.append(c["hop"])
            usk.append(len(c["uskills"]))
    tot = sum(by_hop.values())
    print(f"\n[{label}] total={tot}  hop_dist=" +
          json.dumps({h: f"{by_hop[h]} ({by_hop[h]/tot:.1%})" for h in by_hop}) +
          f"  avg_hop={sum(hops)/len(hops):.2f}  avg_skills={sum(usk)/len(usk):.2f}")
    for key in keys:
        allc = stats[key]["native"] + stats[key].get("supp", [])
        if not allc:
            print(f"  {key}: (empty)")
            continue
        h = [c["hop"] for c in allc]
        u = [len(c["uskills"]) for c in allc]
        print(f"  {key}: n={len(allc)} avg_hop={sum(h)/len(h):.1f} "
              f"avg_skills={sum(u)/len(u):.1f}")


report([k for k in NATIVE_KEYS if k.startswith("skillhub")], "SkillHub")
report([k for k in NATIVE_KEYS if k.startswith("clawhub")], "ClawHub")
report(NATIVE_KEYS, "Overall")
