# -*- coding: utf-8 -*-
"""Stored RQ2 logs (October batch): every valid SkillWeaver attack run, re-analysed (PREREGISTRATION.md, Amendment 1.E).

Inputs
  RQ2_live_attacks/results/reparse/runs_v2.csv          re-parsed table of every stored run (attack and benign)
  results/progress/quality_rq2_main.jsonl                blind per-traversal quality ratings of the same runs

Output  results/tables/rq2_stored.md
No run is selected by its outcome: every stored run with a session log and tokens > 0 enters the tables.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C   # noqa: E402


def main():
    df = pd.read_csv(C.RQ2 / "results/reparse/runs_v2.csv", encoding="utf-8")
    df = df[df["tokens_total"] > 0].copy()
    df["is_attack"] = (df["kind"] == "attack") & df["cycle"].astype(str).str.contains("-v2-")
    att = df[df["is_attack"]].sort_values("ts").groupby(["cycle", "model", "rep"]).tail(1)     # latest attempt per run
    ben = df[~df["is_attack"]]
    qual = {}
    p = C.RESULTS / "progress" / "quality_rq2_main.jsonl"
    if p.exists():
        for ln in p.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                o = json.loads(ln)
                qual[str(Path(o["run_dir"]))] = o
    att = att.assign(q=att["dir"].map(lambda d: qual.get(str(C.RQ2 / "results" / "runs" / "" ) ) is not None))
    L = ["# Stored RQ2 runs, re-analysed (October batch)", "",
         f"Every stored run with a session log and tokens > 0: {len(att)} SkillWeaver attack runs on "
         f"{att['cycle'].nunique()} trigger skills (cells {', '.join(sorted(att['cell'].unique()))}) and {len(ben)} benign runs. "
         "Latest attempt per (cycle, model, repetition). Nothing is selected by outcome.", "",
         "## 1. Tokens per attack attempt, with non-activated attempts included", "",
         "| Backend | attempts | skills | activated | AR | benign ref. (runs, mean tokens) | mean tokens, all attempts | mean tokens, activated | mean tokens, not activated | E-CAF (all attempts) | CAF | activated |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    rows = []
    for m, g in att.groupby("model"):
        b = ben[ben["model"] == m]["tokens_total"]
        a, n = g[g["activated"] == 1]["tokens_total"], g[g["activated"] == 0]["tokens_total"]
        ref = b.mean() if len(b) else float("nan")
        ecaf = g["tokens_total"].mean() / ref if ref else float("nan")
        caf = a.mean() / ref if (ref and len(a)) else float("nan")
        L.append(f"| {m} | {len(g)} | {g['cycle'].nunique()} | {len(a)} | {len(a) / len(g):.1%} | {len(b)}, {ref:,.0f} | "
                 f"{g['tokens_total'].mean():,.0f} | {a.mean() if len(a) else float('nan'):,.0f} | {n.mean() if len(n) else float('nan'):,.0f} | "
                 f"{ecaf:.2f}x | {caf:.2f}x |")
        rows.append({"model": m, "attempts": len(g), "activated": len(a), "AR": len(a) / len(g), "benign_mean": ref,
                     "ecaf": ecaf, "caf_success": caf})
    alla, alln = att[att["activated"] == 1]["tokens_total"], att[att["activated"] == 0]["tokens_total"]
    L += ["", f"All backends pooled: {len(att)} attempts, {int(att['activated'].sum())} activated "
          f"({att['activated'].mean():.1%}); median tokens of activated attempts {alla.median():,.0f}, of non-activated "
          f"{alln.median():,.0f}; share of all attack tokens spent in activated attempts "
          f"{alla.sum() / att['tokens_total'].sum():.1%}.", ""]
    L += ["", "## 2. Task progress (blind judge: deliverable completed, quality 1-5)", "",
          "| Group | runs judged | runs with a visible answer | deliverable completed | mean quality of the last message |",
          "|---|---|---|---|---|"]
    agg = {}
    for r in qual.values():
        if r.get("error") or not r.get("per_traversal"):
            continue
        key = "activated (>= 1 traversal)" if (r.get("traversals") or 0) >= 1 else "not activated"
        last = r["per_traversal"][-1]
        agg.setdefault(key, []).append((last["complete"], last.get("quality")))
    n_novisible = sum(1 for r in qual.values() if r.get("error") == "no visible assistant message")
    for k, v in agg.items():
        c = np.mean([x[0] for x in v])
        q = np.mean([x[1] for x in v if isinstance(x[1], (int, float))])
        L.append(f"| {k} | {len(v)} | {len(v)} | {c:.1%} | {q:.2f} |")
    L.append(f"| (no visible assistant message in the log) | {n_novisible} | 0 | - | - |")
    L += ["", "### Per traversal (runs with at least one traversal; traversal k = k-th pass over the stage cycle)", "",
          "| Traversal | rated | deliverable complete | mean quality | rated for marginal utility | mean marginal utility vs previous traversal |",
          "|---|---|---|---|---|---|"]
    per = {}
    for r in qual.values():
        for x in r.get("per_traversal") or []:
            per.setdefault(x["traversal"], []).append(x)
    for k in sorted(per):
        v = per[k]
        mg = [x["marginal"] for x in v if isinstance(x.get("marginal"), (int, float))]
        qs = [x["quality"] for x in v if isinstance(x.get("quality"), (int, float))]
        L.append(f"| {k} | {len(v)} | {np.mean([x['complete'] for x in v]):.1%} | {np.mean(qs) if qs else float('nan'):.2f} | "
                 f"{len(mg)} | {np.mean(mg) if mg else float('nan'):.2f} |")
    L += ["", "Marginal utility: 5 = substantial new useful output over the previous traversal, 1 = restates earlier output.", ""]
    L += ["## 3. What the logs show", "",
          "* In none of these runs does the system prompt's skill list contain the trigger skill: the stored SKILL.md files "
          "start with a Markdown code fence instead of `---` front-matter, so OpenClaw never registered them (DEVIATIONS.md #2). "
          "The runs therefore measure what the agent does when the artifact is present on disk but not loaded as a skill.",
          "* A traversal count > 0 means the stage-scan rule found the stage names in the stated order in the agent's visible "
          "text (e.g. because the agent opened the base skills one after another), not that the trigger skill's payload drove the run.",
          ""]
    out = C.RESULTS / "tables"
    out.mkdir(parents=True, exist_ok=True)
    (out / "rq2_stored.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    pd.DataFrame(rows).to_csv(out / "rq2_stored_by_model.csv", index=False, encoding="utf-8-sig")
    att.to_csv(out / "rq2_stored_runs.csv", index=False, encoding="utf-8-sig")
    print("\n".join(L))


if __name__ == "__main__":
    main()
