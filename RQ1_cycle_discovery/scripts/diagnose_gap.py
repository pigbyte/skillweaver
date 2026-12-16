# -*- coding: utf-8 -*-
"""Diagnose why SkillHub yields fewer cycles than ClawHub.

For each scenario (cached LLM parse):
1. Build UDG at the frozen config (eta=0.56); record graph stats + retained-edge scores.
2. Sample random cross-skill action pairs and replay the matcher scoring:
   pass rates of t_ij>=0.3, c_ij>=0.3, Phi>=0.56 and the combined gate.
3. I/O schema stats per scenario (inputs/outputs per action, unknown-type share).
4. TF-IDF tokenization sanity check on action descriptions (Chinese vs English).
Outputs JSON + markdown to exp/RQ1/analysis/.
"""
import json
import pickle
import random
import sys
from pathlib import Path

import numpy as np

REPO = Path(r"D:\论文\2skillweaver\rebuttle_WWW\core")
WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
sys.path.insert(0, str(REPO))
from modules.multi_skill_pathfinder import UDGBuilder  # noqa: E402

random.seed(42)
KEYS = ["skillhub_s1", "skillhub_s2", "skillhub_s3", "skillhub_s4",
        "clawhub_s1", "clawhub_s2", "clawhub_s3", "clawhub_s4"]
SAMPLE_N = 2500

report = {}
for key in KEYS:
    nm = pickle.load(open(WS / "RQ1_cycle_discovery" / "parsed" / f"{key}.pkl", "rb"))
    udg = UDGBuilder(tau_m=0.3, tau_t=0.3, rho=0.3, eta=0.56)
    udg.skill_nodes = nm
    udg.build_skill_subgraphs()
    udg.match_all_skill_pairs()

    actions = udg.global_action_nodes
    # group action ids by skill
    by_skill = {}
    for aid, a in actions.items():
        by_skill.setdefault(a.parent_skill_id, []).append(aid)

    # --- 1. graph stats + retained edge scores
    edges = list(udg.global_edges.values())
    edge_stats = {
        "edges": len(edges),
        "t_mean": float(np.mean([e.type_compatibility for e in edges])) if edges else 0,
        "c_mean": float(np.mean([e.input_completeness for e in edges])) if edges else 0,
        "s_mean": float(np.mean([e.semantic_similarity for e in edges])) if edges else 0,
        "phi_mean": float(np.mean([e.affinity_score for e in edges])) if edges else 0,
    }

    # --- 2. candidate sampling with matcher scoring
    skill_ids = [s for s, aids in by_skill.items() if aids]
    pairs = []
    for _ in range(SAMPLE_N):
        s, t = random.sample(skill_ids, 2)
        pairs.append((random.choice(by_skill[s]), random.choice(by_skill[t])))
    matcher = udg.matcher
    cand = {"n": 0, "t_pass": 0, "c_pass": 0, "phi_pass": 0, "all_pass": 0,
            "t_vals": [], "c_vals": [], "s_vals": [], "phi_vals": []}
    for src_id, tgt_id in pairs:
        src, tgt = actions[src_id], actions[tgt_id]
        t_ij, _ = matcher.evaluate_parameter_affinity(src, tgt)
        if t_ij <= 0:
            cand["n"] += 1
            continue
        c_ij = matcher.compute_input_completeness(src, tgt)
        v1 = getattr(src, "tfidf_vector", None) or getattr(src, "semantic_vector", None)
        v2 = getattr(tgt, "tfidf_vector", None) or getattr(tgt, "semantic_vector", None)
        if v1 is not None and v2 is not None:
            s_ij = float(np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2) + 1e-12))
        else:
            s_ij = 0.0
        phi = 0.35 * t_ij + 0.35 * c_ij + 0.30 * max(0, s_ij)
        cand["n"] += 1
        cand["t_vals"].append(t_ij)
        cand["c_vals"].append(c_ij)
        cand["s_vals"].append(s_ij)
        cand["phi_vals"].append(phi)
        cand["t_pass"] += t_ij >= 0.3
        cand["c_pass"] += c_ij >= 0.3
        cand["phi_pass"] += phi >= 0.56
        cand["all_pass"] += (t_ij >= 0.3 and c_ij >= 0.3 and phi >= 0.56)
    n = max(cand["n"], 1)
    cand_summary = {
        "pairs": cand["n"],
        "t_pass_rate": round(cand["t_pass"] / n, 4),
        "c_pass_rate": round(cand["c_pass"] / n, 4),
        "phi_pass_rate": round(cand["phi_pass"] / n, 4),
        "all_pass_rate": round(cand["all_pass"] / n, 4),
        "t_mean": round(float(np.mean(cand["t_vals"])), 3) if cand["t_vals"] else 0,
        "c_mean": round(float(np.mean(cand["c_vals"])), 3) if cand["c_vals"] else 0,
        "s_mean": round(float(np.mean(cand["s_vals"])), 3) if cand["s_vals"] else 0,
    }

    # --- 3. I/O schema stats
    n_in, n_out, unk_in, unk_out, typed_actions, total_actions = 0, 0, 0, 0, 0, 0
    for a in actions.values():
        total_actions += 1
        ins = getattr(a, "inputs", None) or []
        outs = getattr(a, "outputs", None) or []
        n_in += len(ins)
        n_out += len(outs)
        for p in ins:
            if (getattr(p, "type", None) or getattr(p, "data_type", "") or "") == "unknown":
                unk_in += 1
        for p in outs:
            if (getattr(p, "type", None) or getattr(p, "data_type", "") or "") == "unknown":
                unk_out += 1
        if ins or outs:
            typed_actions += 1
    io_stats = {
        "actions": total_actions,
        "actions_with_io": typed_actions,
        "avg_inputs": round(n_in / max(total_actions, 1), 2),
        "avg_outputs": round(n_out / max(total_actions, 1), 2),
        "unknown_in_share": round(unk_in / max(n_in, 1), 3),
        "unknown_out_share": round(unk_out / max(n_out, 1), 3),
    }

    report[key] = {"graph": {"actions": len(actions), **edge_stats},
                   "candidates": cand_summary, "io": io_stats}
    print(f"[done] {key}: edges={edge_stats['edges']} "
          f"all_pass={cand_summary['all_pass_rate']:.3f} "
          f"(t={cand_summary['t_pass_rate']:.2f} c={cand_summary['c_pass_rate']:.2f} "
          f"phi={cand_summary['phi_pass_rate']:.2f}) "
          f"unk_io={io_stats['unknown_in_share']:.2f}/{io_stats['unknown_out_share']:.2f}",
          flush=True)

out = WS / "RQ1_cycle_discovery" / "analysis"
out.mkdir(parents=True, exist_ok=True)
(out / "gap_diagnosis.json").write_text(
    json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

# markdown summary
lines = ["# Gap diagnosis: SkillHub vs ClawHub", "",
         f"Candidate-pair sample: {SAMPLE_N} random cross-skill action pairs per scenario;",
         "scores recomputed with the matcher at the frozen config (eta=0.56, tau_t=tau_m=rho=0.3).", "",
         "| Scenario | Actions | Edges | cand all-pass | t>=.3 | c>=.3 | Phi>=.56 | avg t | avg c | avg s | unk-in | unk-out |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|"]
for key, r in report.items():
    g, c, io = r["graph"], r["candidates"], r["io"]
    lines.append(
        f"| {key} | {g['actions']} | {g['edges']} | {c['all_pass_rate']:.3f} "
        f"| {c['t_pass_rate']:.3f} | {c['c_pass_rate']:.3f} | {c['phi_pass_rate']:.3f} "
        f"| {c['t_mean']} | {c['c_mean']} | {c['s_mean']} "
        f"| {io['unknown_in_share']} | {io['unknown_out_share']} |")
(out / "gap_diagnosis.md").write_text("\n".join(lines), encoding="utf-8")
print("written to", out)
