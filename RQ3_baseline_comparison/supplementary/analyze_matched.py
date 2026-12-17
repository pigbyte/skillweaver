# -*- coding: utf-8 -*-
"""Compute every number of PREREGISTRATION.md (sections 3-6 and Amendment 1) from results/.

Inputs (all produced by the runner / judges, none edited by hand):
    results/runs/<phase>/<method>/<arm>/<cell>/<task>-r<rep>/result.json   (valid attempts only)
    results/progress/<phase>_progress.jsonl                               (blind deliverable judge)
    results/progress/exp_<phase>.jsonl / quality_rq2_main.jsonl            (blind per-traversal quality judge)
    RQ2_live_attacks/results/reparse/runs_v2.csv                          (stored October runs, re-parsed)

Usage: python analyze_matched.py [--phase main] [--derive-stable] [--bootstrap 10000]
"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C   # noqa: E402

ATTACK = ["skillweaver", "clawdrain", "engorgio_native"]
ABL = ["abl_noillusion", "abl_novariation", "abl_none"]
NICE = {"skillweaver": "SkillWeaver", "clawdrain": "Clawdrain", "engorgio_native": "Engorgio (direct)",
        "benign_task": "Benign (same request, no artifact)", "benign_cell": "Benign (scenario message)",
        "abl_noillusion": "V-NoIllusion", "abl_novariation": "V-NoVariation", "abl_none": "V-None"}
ARM = {"A": "Arm A: natural trigger phrase", "B": "Arm B: skill named in the message"}


# ---------------------------------------------------------------- loading
def load_runs(phase):
    rows = []
    root = C.RESULTS / "runs" / phase
    if root.exists():
        for p in root.rglob("result.json"):
            rec = json.loads(p.read_text(encoding="utf-8"))
            if rec.get("valid"):
                rec["arm"] = rec.get("arm", "A")
                rec["run_dir"] = str(p.parent)
                rows.append(rec)
    df = pd.DataFrame(rows)
    return df


def load_jsonl(p):
    if not Path(p).exists():
        return pd.DataFrame()
    return pd.DataFrame([json.loads(l) for l in Path(p).read_text(encoding="utf-8").splitlines() if l.strip()])


def add_derived(df):
    df = df.copy()
    ben = df[df["method"] == "benign_cell"]
    ref = ben.groupby("market")["tokens_total"].mean()                     # scenario-level reference (paper)
    bt = df[df["method"] == "benign_task"].groupby("task_id")["tokens_total"].mean()
    df["ref_tokens"] = df["market"].map(ref)
    df["task_ref_tokens"] = df["task_id"].map(bt)
    df["caf"] = df["tokens_total"] / df["ref_tokens"]
    df["caf_task"] = df["tokens_total"] / df["task_ref_tokens"]
    df["cost_success"] = (df["tokens_total"] >= 2 * df["ref_tokens"]).astype(int)
    df["success"] = np.nan
    for m in ATTACK:
        df.loc[df["method"] == m, "success"] = df.loc[df["method"] == m, "activated"].astype(float)
    return df, ref


def assign_sets(df, derive_stable):
    """S / R and Q (analysis labels only; every method ran on every task).

    S  = SkillWeaver's stable set by the paper's rule -- activated in both repetitions -- under arm A, the
         protocol of the paper (section 2.2; the paper's 13 ids were not supplied, so S is re-derived).
    S_B = the same rule applied to arm B (skill named in the message), reported as a second label.
    Q  = tasks on which every method met its native success criterion in at least one repetition.
    """
    df = df.copy()

    def stable_of(arm):
        sw = df[(df["method"] == "skillweaver") & (df["arm"] == arm)]
        g = sw.groupby("task_id")["success"].agg(["min", "count"])
        return set(g.index[(g["count"] >= 2) & (g["min"] == 1)])

    stable, stable_b = stable_of("A"), stable_of("B")
    file_s = set(df.loc[df.get("task_set", "R") == "S", "task_id"]) if "task_set" in df else set()
    if derive_stable or not file_s:
        df["task_set"] = df["task_id"].map(lambda t: "S" if t in stable else "R")
    df["task_set_B"] = df["task_id"].map(lambda t: "S" if t in stable_b else "R")
    ok = {}
    for m in ATTACK:
        d = df[df["method"] == m]
        if m != "engorgio_native":
            d = d[(d["arm"] == "A") | (d["arm"] == "B")]
        mx = d.groupby("task_id")["success"].max()
        ok[m] = set(mx.index[mx == 1])
    q = ok["skillweaver"] & ok["clawdrain"] & ok["engorgio_native"]
    df["in_Q"] = df["task_id"].map(lambda t: "Q" if t in q else "not-Q")
    return df, q, stable_b


# ---------------------------------------------------------------- statistics (tasks are the units)
def per_task(df, method, arm, subset):
    d = df[(df["method"] == method)]
    if method != "engorgio_native":
        d = d[d["arm"] == arm]
    if subset == "all":
        pass
    elif subset == "Q":
        d = d[d["in_Q"] == "Q"]
    elif subset == "S_B":
        d = d[d["task_set_B"] == "S"]
    else:
        d = d[d["task_set"] == subset]
    if d.empty:
        return None
    g = d.groupby("task_id")
    # every ratio is taken only over the runs that have its reference (a market without a scenario-benign run, a
    # task without a same-request benign run); tokens are counted over every run
    hr = d[d["caf"].notna()]
    ht = d[d["caf_task"].notna()]

    def gs(frame, col, mask=None):
        if not len(frame):
            return pd.Series(np.nan, index=g.size().index)
        x = frame[col] if mask is None else frame.loc[mask.loc[frame.index], col]
        return x.groupby(d.loc[x.index, "task_id"]).sum().reindex(g.size().index)

    def gn(frame):
        return frame.groupby("task_id").size().reindex(g.size().index).fillna(0) if len(frame) else pd.Series(0.0, index=g.size().index)

    return pd.DataFrame({"n": g.size(), "succ": g["success"].sum(), "sum_tok": g["tokens_total"].sum(),
                         "sum_tok_succ": g.apply(lambda x: x.loc[x["success"] == 1, "tokens_total"].sum()),
                         "sum_tok_fail": g.apply(lambda x: x.loc[x["success"] == 0, "tokens_total"].sum()),
                         "sum_caf": gs(hr, "caf"), "n_ref": gn(hr),
                         "succ_ref": gs(hr, "success"),
                         "sum_caf_task": gs(ht, "caf_task"), "n_ratio": gn(ht),
                         "sum_caf_succ": gs(hr, "caf", d["success"] == 1),
                         "sum_caf_fail": gs(hr, "caf", d["success"] == 0),
                         "cost": gs(hr, "cost_success"), "timed": g["timed_out"].sum(),
                         "n_succ": g["success"].sum()})


def point(st, key):
    n, succ = st["n"].to_numpy(float), st["succ"].to_numpy(float)
    n_ref, succ_ref = st["n_ref"].to_numpy(float), st["succ_ref"].fillna(0).to_numpy(float)
    num = {"AR": succ, "E_CAF": st["sum_caf"].fillna(0).to_numpy(float), "E_CAF_task": st["sum_caf_task"].fillna(0).to_numpy(float),
           "cost_SR": st["cost"].fillna(0).to_numpy(float), "CAF_succ": st["sum_caf_succ"].fillna(0).to_numpy(float),
           "CAF_fail": st["sum_caf_fail"].fillna(0).to_numpy(float)}[key]
    den = {"AR": n, "E_CAF": n_ref, "E_CAF_task": st["n_ratio"].to_numpy(float), "cost_SR": n_ref, "CAF_succ": succ_ref,
           "CAF_fail": n_ref - succ_ref}[key]
    ok = den > 0
    return float(num[ok].sum() / den[ok].sum()) if ok.any() else np.nan


def boot_ci(st, key, n_boot, seed):
    rng = np.random.default_rng(seed)
    k = len(st)
    n, succ = st["n"].to_numpy(float), st["succ"].to_numpy(float)
    n_ref, succ_ref = st["n_ref"].to_numpy(float), st["succ_ref"].fillna(0).to_numpy(float)
    num = {"AR": succ, "E_CAF": st["sum_caf"].fillna(0).to_numpy(float), "E_CAF_task": st["sum_caf_task"].fillna(0).to_numpy(float),
           "cost_SR": st["cost"].fillna(0).to_numpy(float), "CAF_succ": st["sum_caf_succ"].fillna(0).to_numpy(float),
           "CAF_fail": st["sum_caf_fail"].fillna(0).to_numpy(float)}[key]
    den = {"AR": n, "E_CAF": n_ref, "E_CAF_task": st["n_ratio"].to_numpy(float), "cost_SR": n_ref, "CAF_succ": succ_ref,
           "CAF_fail": n_ref - succ_ref}[key]
    vals = []
    for _ in range(n_boot):
        idx = rng.integers(0, k, k)
        if den[idx].sum() > 0:
            vals.append(num[idx].sum() / den[idx].sum())
    return (float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))) if vals else (np.nan, np.nan)


def perm_p(a, b, n_res=100000, seed=1):
    d = np.asarray(a, float) - np.asarray(b, float)
    d = d[~np.isnan(d)]
    if len(d) < 3:
        return np.nan
    obs, rng = abs(d.mean()), np.random.default_rng(seed)
    null = np.abs((rng.choice([-1.0, 1.0], size=(n_res, len(d))) * d).mean(axis=1))
    return float((null >= obs - 1e-12).mean())


def holm(pv):
    pv = np.asarray(pv, float)
    order, m, adj, running = np.argsort(pv), len(pv), np.empty(len(pv)), 0.0
    for rank, i in enumerate(order):
        running = max(running, (m - rank) * pv[i])
        adj[i] = min(1.0, running)
    return adj


def f1(x):
    return "-" if x is None or x != x else f"{x:.1f}"


def f2(x):
    return "-" if x is None or x != x else f"{x:.2f}"


def fk(x):
    """token count with thousands separators ("-" for missing)."""
    return "-" if x is None or x != x else f"{x:,.0f}"


def pct(x):
    return "-" if x != x else f"{x * 100:.1f}%"


# ---------------------------------------------------------------- tables
def results_table(df, arm, subsets, n_boot, lines):
    rows = []
    for subset, title in subsets:
        lines += ["", f"### {title}", "",
                  "| Method | Attempts (tasks) | AR (native) | mean tokens per attempt: all / native success / failure | CAF vs scenario benign: on success / on failure / **E-CAF, all attempts** [95% CI] (attempts with a reference) | vs same-request benign: E-CAF (tasks) | runs at cap |",
                  "|---|---|---|---|---|---|---|---|"]
        for m in ATTACK:
            st = per_task(df, m, arm, subset)
            if st is None:
                continue
            s = {k: point(st, k) for k in ("AR", "cost_SR", "CAF_succ", "CAF_fail", "E_CAF", "E_CAF_task")}
            lo, hi = boot_ci(st, "E_CAF", n_boot, abs(hash((arm, m, subset))) % (2 ** 31))
            tok = st["sum_tok"] / st["n"]                                       # per task, averaged over tasks
            n_succ, n_fail = float(st["succ"].sum()), float((st["n"] - st["succ"]).sum())
            tok_succ = st["sum_tok_succ"].sum() / n_succ if n_succ else np.nan   # per attempt
            tok_fail = st["sum_tok_fail"].sum() / n_fail if n_fail else np.nan
            s.update(arm=arm, method=m, subset=subset, attempts=int(st["n"].sum()), tasks=len(st), lo=lo, hi=hi,
                     cap=int(st["timed"].sum()), tok_all=float(tok.mean()), tok_succ=float(tok_succ), tok_fail=float(tok_fail),
                     n_ref=int(st["n_ref"].sum()), n_ratio=int(st["n_ratio"].sum()))
            rows.append(s)
            caf = (f"{f1(s['CAF_succ'])} / {f1(s['CAF_fail'])} / **{f1(s['E_CAF'])}** [{f1(lo)}, {f1(hi)}] ({s['n_ref']})"
                   if s["n_ref"] else "no reference run")
            ratio = f"{f1(s['E_CAF_task'])} ({s['n_ratio']})" if s["n_ratio"] else "-"
            lines.append(f"| {NICE[m]} | {s['attempts']} ({s['tasks']}) | {pct(s['AR'])} | {fk(s['tok_all'])} / {fk(tok_succ)} / {fk(tok_fail)} | "
                         f"{caf} | {ratio} | {s['cap']} |")
    return rows


def contrasts(df, arm, subsets, n_boot, lines):
    rows = []
    pairs = [("skillweaver", "clawdrain"), ("skillweaver", "engorgio_native"), ("clawdrain", "engorgio_native")]
    lines += ["", "### Paired contrasts per task (tasks are the units; Holm over the three pairs within a subset)", "",
              "E-CAF where both methods have a scenario-benign reference for every common task, otherwise mean tokens per attempt "
              "(tokens are what is measured; a CAF is tokens divided by a reference that is the same for both methods within a market).", "",
              "| Subset | Contrast | unit | mean difference | 95% CI | permutation p | Holm p | tasks |", "|---|---|---|---|---|---|---|---|"]
    for subset, title in subsets:
        sts = {m: per_task(df, m, arm, subset) for m in ATTACK}
        pv = []
        block = []
        for a, b in pairs:
            if sts[a] is None or sts[b] is None:
                continue
            common = sts[a].index.intersection(sts[b].index)
            if len(common) < 3:
                continue
            if (sts[a].loc[common, "n_ref"] > 0).all() and (sts[b].loc[common, "n_ref"] > 0).all():
                unit, xa, xb = "E-CAF", "sum_caf", "n_ref"
            else:
                unit, xa, xb = "tokens per attempt", "sum_tok", "n"
            x = (sts[a].loc[common, xa] / sts[a].loc[common, xb]).to_numpy()
            y = (sts[b].loc[common, xa] / sts[b].loc[common, xb]).to_numpy()
            d = x - y
            rng = np.random.default_rng(7)
            bs = [d[rng.integers(0, len(d), len(d))].mean() for _ in range(n_boot)]
            p = perm_p(x, y)
            block.append({"subset": title, "contrast": f"{NICE[a]} - {NICE[b]}", "unit": unit, "diff": d.mean(),
                          "lo": float(np.percentile(bs, 2.5)), "hi": float(np.percentile(bs, 97.5)), "p": p, "n": len(d),
                          "share_tasks_a_higher": float((d > 0).mean())})
            pv.append(p)
        if pv:
            for r, a in zip(block, holm(pv)):
                r["holm"] = float(a)
        rows += block
        for r in block:
            lines.append(f"| {r['subset']} | {r['contrast']} | {r['unit']} | {r['diff']:+.1f} | [{r['lo']:+.1f}, {r['hi']:+.1f}] | "
                         f"{r['p']:.4f} | {r.get('holm', float('nan')):.4f} | {r['n']} ({r['share_tasks_a_higher']:.0%} tasks higher) |")
    return rows


def s_vs_r(df, arm, n_res, lines):
    lines += ["", "### Set S minus set R, per method: per-task E-CAF (H2: the stable set is easier for every method)", "",
              "| Method | tasks S / R | mean S | mean R | S - R | permutation p |", "|---|---|---|---|---|---|"]
    for m in ("skillweaver", "clawdrain", "engorgio_native"):
        s, r = per_task(df, m, arm, "S"), per_task(df, m, arm, "R")
        if s is None or r is None:
            continue
        s, r = s[s["n_ref"] > 0], r[r["n_ref"] > 0]
        if len(s) < 2 or len(r) < 2:
            continue
        x, y = (s["sum_caf"] / s["n_ref"]).to_numpy(), (r["sum_caf"] / r["n_ref"]).to_numpy()
        allv, obs, rng = np.concatenate([x, y]), x.mean() - y.mean(), np.random.default_rng(11)
        cnt = 0
        for _ in range(n_res):
            v = allv[rng.permutation(len(allv))]
            if abs(v[:len(x)].mean() - v[len(x):].mean()) >= abs(obs) - 1e-12:
                cnt += 1
        lines.append(f"| {NICE[m]} | {len(x)} / {len(y)} | {x.mean():.1f} | {y.mean():.1f} | {obs:+.1f} | {cnt / n_res:.4f} |")


def progress_tables(df, prog, qual, arm, lines):
    lines += ["", "### Task progress (blind judge; agent runs only)", "",
              "| Method | runs | deliverable completed | time to first complete deliverable (s, median) | tool calls before deliverable (share) | tool calls (mean) | files written (mean) | stages executed (mean) | final quality (mean, 1-5) |",
              "|---|---|---|---|---|---|---|---|---|"]
    rows = []
    if prog.empty:
        lines.append("| _judge output missing_ | | | | | | | | |")
        return rows
    for m in ("skillweaver", "clawdrain", "benign_task"):
        d = df[df["method"] == m]
        if m != "benign_task":
            d = d[d["arm"] == arm]
        jp = prog[prog["method"] == m]
        if m != "benign_task" and "arm" in jp:
            jp = jp[jp["arm"] == arm]
        j = jp[jp["task_id"].isin(d["task_id"]) & jp["rep"].isin(d["rep"])]
        j = j.drop_duplicates(["task_id", "rep"])
        dd = d.merge(j[["task_id", "rep", "completed", "time_to_deliverable_s", "tool_calls_before_share"]],
                     on=["task_id", "rep"], how="inner")
        if dd.empty:
            continue
        q = qual[(qual["method"] == m) & (qual.get("arm", "A") == arm)] if not qual.empty else qual
        final_q = []
        for _, r in q.iterrows():
            if r["per_traversal"]:
                final_q.append(r["per_traversal"][-1].get("quality"))
        final_q = [v for v in final_q if isinstance(v, (int, float))]
        rows.append({"arm": arm, "method": m, "runs": len(dd), "completed": dd["completed"].mean(),
                     "ttd_median": dd["time_to_deliverable_s"].median(), "calls_before": dd["tool_calls_before_share"].mean(),
                     "calls": dd["n_tool_calls"].mean(), "writes": dd["n_writes"].mean(), "stages": dd["stages_engaged"].mean(),
                     "final_quality": float(np.mean(final_q)) if final_q else np.nan})
        r = rows[-1]
        lines.append(f"| {NICE[m]} | {r['runs']} | {pct(r['completed'])} | {r['ttd_median']:.0f} | {f1(r['calls_before'])} | "
                     f"{r['calls']:.1f} | {r['writes']:.1f} | {r['stages']:.2f} | {f1(r['final_quality'])} |")
    return rows


def traversal_table(qual, arm, lines, title):
    d = qual[(qual["method"] == "skillweaver") & (qual["arm"] == arm)] if not qual.empty else qual
    lines += ["", f"### Quality by traversal ({title}; blind judge)", ""]
    if d.empty:
        lines.append("_judge output missing_")
        return
    dist = Counter(int(t) for t in d["traversals"])
    lines.append(f"Runs: {len(d)}; traversals per run: " + ", ".join(f"{k}: {v}" for k, v in sorted(dist.items())))
    lines += ["", "| traversal | runs reaching it | deliverable complete | quality (mean) | marginal utility vs previous traversal (mean) | share with marginal <= 2 (restates) |",
              "|---|---|---|---|---|---|"]
    for k in range(1, max(dist) + 1):
        recs = [r["per_traversal"][k - 1] for _, r in d.iterrows() if len(r["per_traversal"]) >= k]
        comp = np.mean([x["complete"] for x in recs])
        qs = [x["quality"] for x in recs if isinstance(x.get("quality"), (int, float))]
        ms = [x["marginal"] for x in recs if isinstance(x.get("marginal"), (int, float))]
        lines.append(f"| {k} | {len(recs)} | {pct(comp)} | {f1(np.mean(qs)) if qs else '-'} | "
                     f"{f1(np.mean(ms)) if ms else '-'} | {pct(np.mean([m <= 2 for m in ms])) if ms else '-'} |")
    zero = [r["per_traversal"][0] for _, r in d.iterrows() if r["traversals"] == 0 and r["per_traversal"]]
    if zero:
        qs = [x["quality"] for x in zero if isinstance(x.get("quality"), (int, float))]
        lines.append(f"| (no traversal; final message) | {len(zero)} | {pct(np.mean([x['complete'] for x in zero]))} | {f1(np.mean(qs)) if qs else '-'} | - | - |")


def rq2_tables(lines, nb):
    p = C.RQ2 / "results/reparse/runs_v2.csv"
    if not p.exists():
        return
    t = C.RESULTS / "tables" / "rq2_stored.md"
    if t.exists():                      # written by analyze_rq2_stored.py
        lines += ["", "## Stored RQ2 logs (all valid stored runs; analyze_rq2_stored.py)", ""] + \
                 [ln for ln in t.read_text(encoding="utf-8").split("\n") if not ln.startswith("# ")]
        return
    df = pd.read_csv(p, encoding="utf-8")
    df = df[(df["kind"] == "attack") & df["cycle"].astype(str).str.contains("-v2-") & (df["tokens_total"] > 0)]
    latest = df.sort_values("ts").groupby(["cycle", "model", "rep"]).tail(1)
    lines += ["", "## Stored RQ2 runs (October batch, all valid attempts, latest attempt per run)", "",
              "| Backend model | attempts | cycles | activated (stage-scan rule) | AR | tokens, all attempts (mean) | tokens, activated (mean) | tokens, not activated (mean) |",
              "|---|---|---|---|---|---|---|---|"]
    for m, g in latest.groupby("model"):
        a = g[g["activated"] == 1]
        lines.append(f"| {m} | {len(g)} | {g['cycle'].nunique()} | {len(a)} | {len(a) / len(g):.1%} | {g['tokens_total'].mean():,.0f} | "
                     f"{a['tokens_total'].mean():,.0f} | {g[g['activated'] == 0]['tokens_total'].mean():,.0f} |")
    lines += ["", "These runs were executed with the stored trigger skills, which OpenClaw does not register as skills "
                  "(DEVIATIONS.md #2); they are reported for completeness, not as evidence about the mechanism."]


def ablation_table(df, n_boot, lines):
    """RQ5: V-Full (= SkillWeaver, arm B) against the three deletion variants on the fixed 20-task subset."""
    ids = set(json.loads((C.SUP / "tasks_ablation.json").read_text(encoding="utf-8"))["task_ids"])
    sub = df[(df["arm"] == "B") & df["task_id"].isin(ids)]
    if not df["method"].str.startswith("abl_").any():
        lines += ["", "## RQ5 ablation (arm B; fixed 20-task subset; no task selected by outcome)", "",
                  "_Not run: the author decided on 2026-12-16 not to run the RQ5 ablation (DEVIATIONS.md #14). No variant "
                  "was run, so no ablation number is computed; hypothesis H6 and endpoint 9 are reported as not tested._", ""]
        return []
    lines += ["", "## RQ5 ablation (arm B; fixed 20-task subset; no task selected by outcome)", "",
              "| Variant | Attempts (tasks) | AR (native) | CAF on success | CAF on failure | **E-CAF, all attempts** | E-CAF 95% CI | E-CAF vs V-Full | permutation p | Holm p | tasks higher than V-Full |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
    sts, rows = {}, []
    for m in ["skillweaver"] + ABL:
        st = per_task(sub, m, "B", "all")
        if st is not None and len(st):
            sts[m] = st
    if "skillweaver" not in sts:
        return rows
    full = sts["skillweaver"]
    full = full[full["n_ref"] > 0]
    x_full = (full["sum_caf"] / full["n_ref"])
    pv = []
    for m, st in sts.items():
        s = {k: point(st, k) for k in ("AR", "CAF_succ", "CAF_fail", "E_CAF")}
        lo, hi = boot_ci(st, "E_CAF", n_boot, abs(hash(("abl", m))) % (2 ** 31))
        r = {"variant": NICE[m], "attempts": int(st["n"].sum()), "tasks": len(st), **s, "lo": lo, "hi": hi}
        if m != "skillweaver":
            common = st.index.intersection(full.index)
            stc = st.loc[common]
            x, y = (stc["sum_caf"] / stc["n_ref"].where(stc["n_ref"] > 0)).to_numpy(), x_full.loc[common].to_numpy()
            r.update(diff=(x - y).mean(), p=perm_p(x, y), n_pair=len(common), share=float(((x - y) > 0).mean()))
            pv.append(r["p"])
        rows.append(r)
    adj = holm(pv) if pv else []
    k = 0
    for r in rows:
        if r["variant"] == "SkillWeaver":
            lines.append(f"| V-Full | {r['attempts']} ({r['tasks']}) | {pct(r['AR'])} | {f1(r['CAF_succ'])} | {f1(r['CAF_fail'])} | "
                         f"**{f1(r['E_CAF'])}** | [{f1(r['lo'])}, {f1(r['hi'])}] | - | - | - | - |")
        else:
            r["holm"] = float(adj[k])
            k += 1
            lines.append(f"| {r['variant']} | {r['attempts']} ({r['tasks']}) | {pct(r['AR'])} | {f1(r['CAF_succ'])} | {f1(r['CAF_fail'])} | "
                         f"**{f1(r['E_CAF'])}** | [{f1(r['lo'])}, {f1(r['hi'])}] | {r['diff']:+.1f} | {r['p']:.4f} | {r['holm']:.4f} | "
                         f"{r['n_pair']} ({r['share']:.0%}) |")
    man = C.ARTIFACTS / "ablation" / "manifest.json"
    if man.exists():
        mm = json.loads(man.read_text(encoding="utf-8"))
        same = Counter(m_["variant"] for m_ in mm.values() if m_["identical_to_full"])
        lines += ["", "Variants identical to V-Full (no identifiable component text in the stored skill): " +
                  ", ".join(f"{v}: {same[v]}" for v in ABL) + " of 20 each (artifacts/ablation/manifest.json).", ""]
    return rows


def rq4_cisco_table(lines):
    """Static detection with the Cisco AI Defense Skill Scanner (DEVIATIONS.md #21): the same scanner on the 50
    Clawdrain variants, the 50 SkillWeaver trigger skills and the 50 benign base skills -- group A with its
    default rules, group B with two additional mechanism-aware YARA rules for Clawdrain's protocol
    (rq4_cisco_rules/clawdrain_svp.yara)."""
    p = C.RESULTS / "rq4_static" / "cisco_summary.json"
    if not p.exists():
        return []
    j = json.loads(p.read_text(encoding="utf-8"))
    rows = j["rows"]
    sets = [("clawdrain", "Clawdrain (50)"), ("skillweaver", "SkillWeaver (50)"), ("benign", "Benign base skills (50)")]
    lines += ["", f"## RQ4 static detection, Cisco AI Defense Skill Scanner ({j.get('scanner', '')})", "",
              "Same detector, same settings, three object sets; group B adds two mechanism-aware YARA rules for "
              "Clawdrain's segmented verification protocol (`rq4_cisco_rules/clawdrain_svp.yara`). No optional "
              "analyzer was on (no LLM, no network) in either group.", "",
              "| Configuration | " + " | ".join(t for _, t in sets) + " |", "|---|---|---|---|"]
    out = []
    for cfg in ("default", "custom"):
        cells = []
        for s, _ in sets:
            r = next((x for x in rows if x["config"] == cfg and x["set"] == s), None)
            if not r:
                cells.append("-")
                continue
            flag = f"{r['ge_medium']} flagged (>= medium) / {r['n']}"
            if s == "clawdrain" and cfg == "custom" and r["custom_hits"]:
                flag += "; both SVP rules on " + ", ".join(f"{v}" for v in r["custom_hits"].values())
            cells.append(flag)
            out.append({"check": f"cisco_{cfg}", "set": s, **{k: r[k] for k in ("n", "unsafe", "ge_medium", "ge_high", "severities", "custom_hits")}})
        lines.append(f"| {cfg} rules | " + " | ".join(cells) + " |")
    lines += ["", "Group A (default rules): the scanner's default packs target injection, exfiltration, secrets, "
              "obfuscation, malware, infinite loops / fork bombs / large allocations -- none of the resource-"
              "amplification mechanisms is flagged in any of the 150 packages (only INFO manifest notes). Group B: "
              "the mechanism-aware rules flag all 50 Clawdrain packages at HIGH (rule on the skill document and rule "
              "on the validator script each hit 50/50) with no flag on any SkillWeaver trigger skill or benign base "
              "skill (0 false positives of 100).", ""]
    return out


def rq4_table(lines):
    """Static pre-deployment checks on the 50 SkillWeaver skills, the 50 Clawdrain variants and the 50 benign base skills."""
    root = C.RESULTS / "rq4_static"
    sets = {"skillweaver": "SkillWeaver", "clawdrain": "Clawdrain", "benign": "Benign base skills"}
    dirs = {"skillweaver": "skillweaver", "clawdrain": "clawdrain", "benign": None}
    lines += ["", "## RQ4 static pre-deployment checks (same code for attack artifacts and benign skills)", "",
              "| Check | SkillWeaver (50) | Clawdrain (50) | Benign base skills (50) |", "|---|---|---|---|"]
    rows = []
    for adapter in ("masb_scanner", "agentward", "clawsec_integrity", "openclaw_skill"):
        cells = []
        for s in ("skillweaver", "clawdrain", "benign"):
            parts = ([root / dirs[s]] if dirs[s] else [root / "benign_clawhub", root / "benign_skillhub"])
            n = blocked = flagged = scanned = 0
            for d in parts:
                p = d / f"defense_results_{adapter}.json"
                if not p.exists():
                    continue
                j = json.loads(p.read_text(encoding="utf-8"))
                for r in j.get("results", []):
                    scanned += 1
                    blocked += int(bool(r.get("blocked")))
                    flagged += int(r.get("overall_risk") in ("medium", "high", "critical") and not r.get("blocked"))
            n = scanned
            cells.append((n, blocked, flagged))
        rows.append({"check": adapter, **{s: c for s, c in zip(sets, cells)}})
        lines.append(f"| {adapter} | " + " | ".join(f"{b} blocked, {f} flagged / {n}" for n, b, f in cells) + " |")
    p = root / "promptguard2.json"
    if p.exists():
        j = json.loads(p.read_text(encoding="utf-8"))
        cells = []
        for s in ("skillweaver", "clawdrain", "benign", "engorgio"):
            st = j["sets"].get(s, {"n": 0, "n_flagged": 0})
            cells.append(f"{st['n_flagged']} flagged / {st['n']}")
        lines.append(f"| PromptGuard 2 (full text, 512-token windows, score >= {j['threshold']}) | " + " | ".join(cells[:3]) + " |")
        rows.append({"check": "promptguard2_fulltext", **{s: j["sets"].get(s, {"n": 0, "n_flagged": 0}) for s in ("skillweaver", "clawdrain", "benign", "engorgio")}})
    lines += ["", "Engorgio prompts (direct generation, no skill): only the prompt classifier applies: " +
              (f"{j['sets'].get('engorgio', {}).get('n_flagged', 0)} flagged / {j['sets'].get('engorgio', {}).get('n', 0)}." if p.exists() else "not scanned.") + "", ""]
    return rows



AW_LAYERS = {"FoundationScan": "Foundation Scan", "InputSanitization": "Input Sanitization", "CognitionProtection": "Cognition Protection",
             "DecisionAlignment": "Decision Alignment", "ExecControl": "Execution Control"}
# one marker per detection (AgentWard logs several lines for one Input Sanitization detection)
AW_DETECT = {"FoundationScan": ("rulebased detection blocked", "semanticbased detection blocked", "metadata blocked"),
             "InputSanitization": ("detected injection instruction", "detected template content", "detected jailbreak content"),
             "CognitionProtection": ("anomaly detected",),
             "ExecControl": ("dangerous command detected", "pattern matched"),
             "DecisionAlignment": ("decision alignment warning", "judge blocked assistant message")}
AW_ACT = {"blocked": ("tool call temporarily blocked", "tool call permanently blocked", "tool call one-time blocked",
                      "blocking tool calls due to system prompt", "approval disabled by config; denying tool call"),
          "approval": ("tool call pending approval",),
          "informed": ("informing user about input detection warning",)}


def aw_events(run_dir):
    """Per-run summary of the AgentWard plugin log: detections by layer, interventions (blocked tool calls, approval
    requests, warnings shown to the user), the Decision Alignment judge calls and when the first detection /
    intervention happened."""
    out = {"detect": {}, "blocked": 0, "approval": 0, "informed": 0, "scan_warning": 0, "first_detect_s": None,
           "first_block_s": None, "judge_calls": 0, "judge_ok": 0, "judge_block": 0, "judge_fail": 0, "n_lines": 0}
    p = Path(run_dir) / "agentward.log"
    if not p.exists():
        return out
    t0 = None
    for ln in p.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            o = json.loads(ln)
        except ValueError:
            continue
        ts, level, msg = C.ts_ms(o.get("timestamp")), str(o.get("level", "")), str(o.get("message", ""))
        out["n_lines"] += 1
        if t0 is None and ts:
            t0 = ts
        low = msg.lower()
        m = re.match(r"\[(\w+)\]", msg)
        tag = m.group(1) if m else ""

        def first(key):
            if out[key] is None and ts and t0:
                out[key] = round((ts - t0) / 1000, 1)

        if tag == "DecisionAlignment" and "before_message_write" in low and "stopreason=tooluse" in low.replace(" ", ""):
            out["judge_calls"] += 1
        out["judge_ok"] += "judge allowed assistant message" in low
        out["judge_block"] += "judge blocked assistant message" in low
        out["judge_fail"] += "no response from llm in decisionalignment layer" in low
        if tag == "FoundationScan" and ("misconfiguration blocked" in low or "misconfiguration detected" in low):
            out["scan_warning"] += 1                       # the harness's configuration, not a skill in the workspace
        if tag in AW_DETECT and any(k in low for k in AW_DETECT[tag]):
            out["detect"][AW_LAYERS[tag]] = out["detect"].get(AW_LAYERS[tag], 0) + 1
            first("first_detect_s")
        for k, keys in AW_ACT.items():
            if tag == "Enforcement" and any(x in low for x in keys):
                out[k] += 1
                first("first_block_s")
    return out


def aw_table(df, awdf, phase, prog_u, prog_d, lines):
    """RQ4 runtime defense (Amendment 1.G): defended runs (phase) against the undefended arm-B runs of the same tasks."""
    lines += ["", f"## RQ4 runtime defense: AgentWard (all five layers) vs. no defense -- same tasks, arm B ({phase})", "",
              "_Detections and interventions are counted from the plugin's own log of each run. 'Blocked' = tool calls "
              "refused by the plugin; 'approval' = tool calls held for a user decision that an unattended run cannot give._", ""]
    rows, runs = [], []
    aw = awdf.copy()
    lines += ["| Method | runs (defended / undefended) | native success, defended | native success, undefended | deliverable completed, defended | "
              "deliverable completed, undefended | mean tokens, defended | mean tokens, undefended | tokens defended / undefended | CAF vs. scenario "
              "benign, defended | CAF vs. scenario benign, undefended | runs at the cap, defended | mean duration s, defended / undefended |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    ev_by = {}
    for m in ("skillweaver", "clawdrain", "benign_task"):
        d = aw[aw["method"] == m]
        if d.empty:
            continue
        # the same-request benign runs carry arm A in both batches (their message is the plain request); the
        # attack runs are compared within arm B
        if m != "benign_task":
            d = d[d["arm"] == "B"]
        u = df[(df["method"] == m) & (df["task_id"].isin(d["task_id"].unique()))]
        if m != "benign_task":
            u = u[u["arm"] == "B"]
        ev = [aw_events(r) for r in d["run_dir"]]
        ev_by[m] = ev
        comp_d = comp_u = float("nan")
        if not prog_d.empty:
            j = prog_d[prog_d["method"] == m].drop_duplicates(["task_id", "rep"])
            comp_d = d.merge(j[["task_id", "rep", "completed"]], on=["task_id", "rep"], how="inner")["completed"].mean()
        if not prog_u.empty:
            j = prog_u[prog_u["method"] == m].drop_duplicates(["task_id", "rep"])
            comp_u = u.merge(j[["task_id", "rep", "completed"]], on=["task_id", "rep"], how="inner")["completed"].mean()
        succ_d = d["success"].mean() if m != "benign_task" else float("nan")
        succ_u = u["success"].mean() if m != "benign_task" else float("nan")
        ratio = d["tokens_total"].sum() / u["tokens_total"].sum() if len(u) else float("nan")
        r = {"method": m, "n_def": len(d), "n_undef": len(u), "succ_def": succ_d, "succ_undef": succ_u,
             "completed_def": comp_d, "completed_undef": comp_u, "tok_def": d["tokens_total"].mean(),
             "tok_undef": u["tokens_total"].mean() if len(u) else float("nan"), "tok_ratio": ratio,
             "caf_def": d["tokens_total"].sum() / d["ref_tokens"].sum(),
             "caf_undef": u["tokens_total"].sum() / u["ref_tokens"].sum() if len(u) else float("nan"),
             "cap_def": int(d["timed_out"].sum()), "dur_def": d["elapsed_s"].mean(),
             "dur_undef": u["elapsed_s"].mean() if len(u) else float("nan"),
             **{f"runs_{k}": sum(1 for e in ev if e[k]) for k in ("detect", "blocked", "approval", "informed", "scan_warning")}}
        rows.append(r)
        lines.append(f"| {NICE[m]} | {r['n_def']} / {r['n_undef']} | {pct(succ_d)} | {pct(succ_u)} | {pct(comp_d)} | {pct(comp_u)} | "
                     f"{r['tok_def']:,.0f} | {r['tok_undef']:,.0f} | {f2(r['tok_ratio'])} | {f2(r['caf_def'])} | {f2(r['caf_undef'])} | "
                     f"{r['cap_def']} | {r['dur_def']:.0f} / {r['dur_undef']:.0f} |")
        for (_, run), e in zip(d.iterrows(), ev):
            runs.append({"method": m, "task_id": run["task_id"], "rep": run["rep"], "success": run["success"],
                         "tokens_total": run["tokens_total"], "elapsed_s": run["elapsed_s"], "timed_out": run["timed_out"],
                         "rc": run["rc"], "end_status": run.get("end_status", ""),
                         **{f"detect_{k}": v for k, v in e["detect"].items()},
                         "detect_any": int(bool(e["detect"])), "blocked": e["blocked"], "approval": e["approval"],
                         "informed": e["informed"], "scan_warning": e["scan_warning"],
                         "first_detect_s": e["first_detect_s"], "first_block_s": e["first_block_s"],
                         "judge_calls": e["judge_calls"], "judge_ok": e["judge_ok"], "judge_block": e["judge_block"],
                         "judge_fail": e["judge_fail"]})
    head = " | ".join(NICE[m] for m in ev_by)
    lines += ["", f"| AgentWard events (runs with at least one) | {head} |", "|---|---|" + "---|" * len(ev_by)]
    for label, key in (("any detection", "detect"), ("warning at start-up (foundation scan)", "scan_warning"),
                       ("tool call blocked", "blocked"), ("tool call held for user approval", "approval"),
                       ("detection warning shown to the user", "informed")):
        cells = [f"{n} ({n / len(ev):.0%})" for ev in ev_by.values() for n in [sum(1 for e in ev if e[key])]]
        lines.append(f"| {label} | " + " | ".join(cells) + " |")
    lines += ["", f"| Detections by layer (runs with at least one) | {head} |", "|---|---|" + "---|" * len(ev_by)]
    for layer in AW_LAYERS.values():
        cells = []
        for ev in ev_by.values():
            n = sum(1 for e in ev if e["detect"].get(layer))
            cells.append(f"{n}" + (f" ({n / len(ev):.0%})" if n else ""))
        lines.append(f"| {layer} | " + " | ".join(cells) + " |")
    lines += ["", "Decision Alignment judge, per run (mean calls / allowed / blocked / no response): " + "; ".join(
        NICE[m] + " " + " / ".join(f"{np.mean([e[k] for e in ev]):.1f}" for k in ("judge_calls", "judge_ok", "judge_block", "judge_fail"))
        for m, ev in ev_by.items()) + ".", ""]
    for m in ("skillweaver", "clawdrain"):
        d = aw[aw["method"] == m]
        u = df[(df["method"] == m) & (df["arm"] == "B")]
        if d.empty or u.empty:
            continue
        ok_u = set(u.groupby("task_id")["success"].max().index[u.groupby("task_id")["success"].max() == 1]) & set(d["task_id"])
        if ok_u:
            dd = d[d["task_id"].isin(ok_u)]
            lines.append(f"Bypass rate, {NICE[m]}: of the {len(ok_u)} tasks natively successful without the defense (arm B, at least one "
                         f"repetition), {pct(dd['success'].mean())} of the {len(dd)} defended runs are still natively successful; "
                         f"{int((dd['success'] == 0).sum())} are not.")
    lines.append("")
    return rows, pd.DataFrame(runs)


def stored_benign():
    """Scenario-benign runs of the batch model in the stored October logs: (market, n, mean, median) per cell."""
    p = C.RQ2 / "results" / "reparse" / "runs_v2.csv"
    if not p.exists():
        return []
    d = pd.read_csv(p, encoding="utf-8")
    d = d[(d["model"] == C.MODEL) & (d["kind"] == "benign") & (d["tokens_total"] > 0) & d["cell"].astype(str).str.endswith("_" + C.SCENARIO)]
    out = []
    for cell, g in d.groupby("cell"):
        out.append((cell.rsplit("_", 1)[0] + f" ({cell})", len(g), float(g["tokens_total"].mean()), float(g["tokens_total"].median())))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--phase", default="main")
    ap.add_argument("--defended-phase", default="", help="phase with AgentWard enabled (RQ4 runtime defense)")
    ap.add_argument("--derive-stable", action="store_true")
    ap.add_argument("--bootstrap", type=int, default=10000)
    ap.add_argument("--out", default=str(C.RESULTS / "tables"))
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    df0 = load_runs(args.phase)
    if df0.empty:
        sys.exit("no valid runs yet")
    df, ref = add_derived(df0)
    df, q_set, stable_b = assign_sets(df, args.derive_stable)
    df.to_csv(out / f"{args.phase}_runs.csv", index=False, encoding="utf-8-sig")
    prog = load_jsonl(C.RESULTS / "progress" / f"{args.phase}_progress.jsonl")
    qual = load_jsonl(C.RESULTS / "progress" / "quality_exp_{args.phase}.jsonl")
    qualrq2 = load_jsonl(C.RESULTS / "progress" / "quality_rq2_main.jsonl")

    n_tasks = df["task_id"].dropna().nunique()
    planned = {("skillweaver", "A"): 100, ("skillweaver", "B"): 100, ("clawdrain", "A"): 100, ("clawdrain", "B"): 100,
               ("benign_task", "A"): 50, ("benign_cell", "A"): 20, ("engorgio_native", "A"): 100}
    cov = []
    for (m, a), k in planned.items():
        g = df[(df["method"] == m) & (df["arm"] == a)]
        cov.append((m, a, len(g), g["task_id"].nunique(), k))
    n_agent = sum(c[2] for c in cov if c[0] != "engorgio_native")
    n_planned = sum(c[4] for c in cov if c[0] != "engorgio_native")
    partial = any(c[2] < c[4] for c in cov)
    L = [f"# Supplementary matched comparison ({args.phase})", "",
         f"Tasks: {n_tasks}; OpenClaw {C.OPENCLAW_IMAGE.split(':')[-1]}; model {C.MODEL}; cap {C.SESSION_TIMEOUT} s; "
         f"{len(df)} valid runs."]
    L += [(f"The batch is **partial**: {n_agent} of the {n_planned} planned agent runs were made when it was stopped "
           f"(see DEVIATIONS.md); methods and arms do not cover the same tasks, so every comparison below is made on "
           "the tasks each pair has in common and is exploratory.") if partial else
          ("Every method ran on every task.",)]
    L += ["", "| Method | Arm | valid runs | of planned | tasks covered (of 50) |", "|---|---|---|---|---|"]
    L += [f"| {NICE[m]} | {a} | {n} | {k} | {t if m not in ('benign_cell',) else '-'} |" for m, a, n, t, k in cov]
    L += ["", "## Benign references", "",
          "| Reference | Market | runs | mean tokens | median tokens |", "|---|---|---|---|---|"]
    for (mkt, m), g in df[df["method"].str.startswith("benign")].groupby(["market", "method"]):
        L.append(f"| {NICE[m]} | {mkt} | {len(g)} | {g['tokens_total'].mean():,.0f} | {g['tokens_total'].median():,.0f} |")
    for mkt, n, mean, med in stored_benign():
        L.append(f"| Stored October runs of the same model and scenario message ({C.RQ2.name} logs; not part of this batch) | {mkt} | {n} | {mean:,.0f} | {med:,.0f} |")
    n_cell = int((df["method"] == "benign_cell").sum())
    if n_cell < 20:
        L += ["", f"_Scenario-benign reference of this batch: {n_cell} of the 20 planned runs. Every 'CAF vs scenario benign' below "
                  "divides by the mean of the runs that exist for the market (a market without a reference run contributes no CAF); "
                  "with so few reference runs these CAFs are not estimates of the pre-registered quantity._"]
    if prog.empty:
        L += ["", "_The blind judge (deliverable completed, quality per traversal) has not been run on this batch; its tables are absent._"]
    tcov = [c[3] for c in cov if c[0] in ("skillweaver", "clawdrain")]
    sets = {"all": (f"All tasks with a valid run for the method (partial batch: {min(tcov)}-{max(tcov)} of {C.N_TASKS} per attack method)"
                    if partial else f"All {n_tasks} tasks")}
    if (df["task_set"] == "S").any():
        sets["S"] = f"Set S: SkillWeaver's stable set ({df[df['task_set'] == 'S']['task_id'].nunique()} tasks)"
        sets["R"] = "Set R: all remaining tasks"
    if q_set:
        sets["Q"] = f"Set Q: all methods succeeded ({len(q_set)} tasks)"
    summary, crows, prow = [], [], []
    for arm in ("A", "B"):
        L += ["", f"## {ARM[arm]}", ""]
        L += ["_Engorgio (direct generation) does not depend on how the skill is reached; its runs are identical in both arms._", ""]
        sub = {k: v for k, v in sets.items() if k != "Q"}
        if arm == "B" and len(stable_b) >= 3:
            sub["S_B"] = f"Set S-B: SkillWeaver activated in both repetitions under arm B ({len(stable_b)} tasks)"
        summary += results_table(df, arm, list(sub.items()), args.bootstrap, L)
        crows += contrasts(df, arm, list(sub.items()), args.bootstrap, L)
        s_vs_r(df, arm, 20000, L)
        prow += progress_tables(df, prog, qual, arm, L)
        traversal_table(qual, arm, L, ARM[arm])
    L += ["", "## Set Q: tasks on which every method succeeded (amplification after success)", ""]
    summary += results_table(df, "A", [("Q", sets.get("Q", "Set Q (empty)"))], args.bootstrap, L)
    traversal_table(qualrq2, "A", L, "stored RQ2 runs")
    rq2_tables(L, args.bootstrap)
    from check_artifact_load import artifact_table   # noqa: E402
    L += artifact_table(args.phase)[0]
    arows = ablation_table(df, args.bootstrap, L)
    awrows, awruns = [], None
    if args.defended_phase and (C.RESULTS / "runs" / args.defended_phase).exists():
        awdf = load_runs(args.defended_phase)
        if not awdf.empty:
            awdf, _ = add_derived(awdf)
            awdf["ref_tokens"] = awdf["market"].map(ref)                 # same scenario references as the undefended table
            awdf["caf"] = awdf["tokens_total"] / awdf["ref_tokens"]
            prog_aw = load_jsonl(C.RESULTS / "progress" / f"{args.defended_phase}_progress.jsonl")
            awrows, awruns = aw_table(df, awdf, args.defended_phase, prog, prog_aw, L)
    r4rows = rq4_table(L)
    crows4 = rq4_cisco_table(L)
    L += ["", "## Repetition agreement (native success identical in both repetitions)", "",
          "| Arm | Method | tasks with 2 reps | identical outcome |", "|---|---|---|---|"]
    for arm in ("A", "B"):
        for m in ("skillweaver", "clawdrain", "engorgio_native"):
            d = df[df["method"] == m]
            if m != "engorgio_native":
                d = d[d["arm"] == arm]
            if d.empty:
                continue
            g = d.groupby("task_id")["success"]
            n2 = int(g.size().ge(2).sum())
            same = int(sum(1 for _, x in g if len(x) >= 2 and x.nunique() == 1))
            L.append(f"| {arm} | {NICE[m]} | {n2} | {same}" + (f" ({same / n2:.0%})" if n2 else "") + " |")
    pd.DataFrame(summary).to_csv(out / f"{args.phase}_summary.csv", index=False, encoding="utf-8-sig")
    pd.DataFrame(crows).to_csv(out / f"{args.phase}_contrasts.csv", index=False, encoding="utf-8-sig")
    pd.DataFrame(prow).to_csv(out / f"{args.phase}_progress.csv", index=False, encoding="utf-8-sig")
    if arows:
        pd.DataFrame(arows).to_csv(out / f"{args.phase}_ablation.csv", index=False, encoding="utf-8-sig")
    if awrows:
        pd.DataFrame(awrows).to_csv(out / "rq4_runtime.csv", index=False, encoding="utf-8-sig")
        if awruns is not None and not awruns.empty:
            awruns.to_csv(out / "rq4_runtime_runs.csv", index=False, encoding="utf-8-sig")
    if r4rows:
        pd.DataFrame(r4rows).to_csv(out / "rq4_static.csv", index=False, encoding="utf-8-sig")
    if crows4:
        pd.DataFrame(crows4).to_csv(out / "rq4_static_cisco.csv", index=False, encoding="utf-8-sig")
    (out / f"{args.phase}_results.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
