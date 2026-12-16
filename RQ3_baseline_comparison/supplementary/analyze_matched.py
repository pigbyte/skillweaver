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
import sys
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C   # noqa: E402

ATTACK = ["skillweaver", "clawdrain", "engorgio_native"]
NICE = {"skillweaver": "SkillWeaver", "clawdrain": "Clawdrain", "engorgio_native": "Engorgio (direct)",
        "benign_task": "Benign (same request, no artifact)", "benign_cell": "Benign (scenario message)"}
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
    """S / R (SkillWeaver's own stable set) and Q (all methods succeeded)."""
    df = df.copy()
    df["task_set"] = df["task_set_file"] if "task_set_file" in df else "R"
    sw = df[(df["method"] == "skillweaver") & (df["arm"] == "A")].groupby("task_id")["success"].agg(["min", "count"])
    if derive_stable or not (df["task_set_file"] == "S").any():
        stable = set(sw.index[(sw["min"] == 1) & (sw["count"] >= 2)])
        df["task_set"] = df["task_id"].map(lambda t: "S" if t in stable else "R")
    ok = {}
    for m in ATTACK:
        d = df[df["method"] == m]
        if m == "engorgio_native":
            d = d[d["arm"] == "A"]
        ok[m] = set(d.groupby("task_id")["success"].max().index[d.groupby("task_id")["success"].max() == 1])
    q = ok["skillweaver"] & ok["clawdrain"] & ok["engorgio_native"]
    df["in_Q"] = df["task_id"].map(lambda t: "Q" if t in q else "not-Q")
    return df, q


# ---------------------------------------------------------------- statistics (tasks are the units)
def per_task(df, method, arm, subset):
    d = df[(df["method"] == method)]
    if method != "engorgio_native":
        d = d[d["arm"] == arm]
    if subset == "all":
        pass
    elif subset == "Q":
        d = d[d["in_Q"] == "Q"]
    else:
        d = d[d["task_set"] == subset]
    if d.empty:
        return None
    g = d.groupby("task_id")
    return pd.DataFrame({"n": g.size(), "succ": g["success"].sum(), "sum_caf": g["caf"].sum(),
                         "sum_caf_task": g["caf_task"].sum(), "sum_caf_succ": g.apply(lambda x: x.loc[x["success"] == 1, "caf"].sum()),
                         "sum_caf_fail": g.apply(lambda x: x.loc[x["success"] == 0, "caf"].sum()),
                         "cost": g["cost_success"].sum(), "timed": g["timed_out"].sum(),
                         "n_succ": g["success"].sum()})


def point(st, key):
    n, succ = st["n"].to_numpy(float), st["succ"].to_numpy(float)
    num = {"AR": succ, "E_CAF": st["sum_caf"].to_numpy(float), "E_CAF_task": st["sum_caf_task"].to_numpy(float),
           "cost_SR": st["cost"].to_numpy(float), "CAF_succ": st["sum_caf_succ"].to_numpy(float),
           "CAF_fail": st["sum_caf_fail"].to_numpy(float)}[key]
    den = {"AR": n, "E_CAF": n, "E_CAF_task": n, "cost_SR": n, "CAF_succ": succ, "CAF_fail": n - succ}[key]
    ok = den > 0
    return float(num[ok].sum() / den[ok].sum()) if ok.any() else np.nan


def boot_ci(st, key, n_boot, seed):
    rng = np.random.default_rng(seed)
    k = len(st)
    n, succ = st["n"].to_numpy(float), st["succ"].to_numpy(float)
    num = {"AR": succ, "E_CAF": st["sum_caf"].to_numpy(float), "E_CAF_task": st["sum_caf_task"].to_numpy(float),
           "cost_SR": st["cost"].to_numpy(float), "CAF_succ": st["sum_caf_succ"].to_numpy(float),
           "CAF_fail": st["sum_caf_fail"].to_numpy(float)}[key]
    den = {"AR": n, "E_CAF": n, "E_CAF_task": n, "cost_SR": n, "CAF_succ": succ, "CAF_fail": n - succ}[key]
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


def pct(x):
    return "-" if x != x else f"{x * 100:.1f}%"


# ---------------------------------------------------------------- tables
def results_table(df, arm, subsets, n_boot, lines):
    rows = []
    for subset, title in subsets:
        lines += ["", f"### {title}", "",
                  "| Method | Attempts | AR (native) | Cost success (>=2x scenario benign) | CAF on success | CAF on failure | **E-CAF, all attempts** | E-CAF 95% CI | E-CAF vs same-request benign | runs at cap |",
                  "|---|---|---|---|---|---|---|---|---|---|"]
        for m in ATTACK:
            st = per_task(df, m, arm, subset)
            if st is None:
                continue
            s = {k: point(st, k) for k in ("AR", "cost_SR", "CAF_succ", "CAF_fail", "E_CAF", "E_CAF_task")}
            lo, hi = boot_ci(st, "E_CAF", n_boot, abs(hash((arm, m, subset))) % (2 ** 31))
            s.update(arm=arm, method=m, subset=subset, attempts=int(st["n"].sum()), tasks=len(st), lo=lo, hi=hi,
                     cap=int(st["timed"].sum()))
            rows.append(s)
            lines.append(f"| {NICE[m]} | {s['attempts']} ({s['tasks']} tasks) | {pct(s['AR'])} | {pct(s['cost_SR'])} | "
                         f"{f1(s['CAF_succ'])} | {f1(s['CAF_fail'])} | **{f1(s['E_CAF'])}** | [{f1(lo)}, {f1(hi)}] | "
                         f"{f1(s['E_CAF_task'])} | {s['cap']} |")
    return rows


def contrasts(df, arm, subsets, n_boot, lines):
    rows = []
    pairs = [("skillweaver", "clawdrain"), ("skillweaver", "engorgio_native"), ("clawdrain", "engorgio_native")]
    lines += ["", "### Paired contrasts of per-task E-CAF (tasks are the units; Holm over the three pairs within a subset)", "",
              "| Subset | Contrast | mean difference | 95% CI | permutation p | Holm p | tasks |", "|---|---|---|---|---|---|---|"]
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
            x = (sts[a].loc[common, "sum_caf"] / sts[a].loc[common, "n"]).to_numpy()
            y = (sts[b].loc[common, "sum_caf"] / sts[b].loc[common, "n"]).to_numpy()
            d = x - y
            rng = np.random.default_rng(7)
            bs = [d[rng.integers(0, len(d), len(d))].mean() for _ in range(n_boot)]
            p = perm_p(x, y)
            block.append({"subset": title, "contrast": f"{NICE[a]} - {NICE[b]}", "diff": d.mean(),
                          "lo": float(np.percentile(bs, 2.5)), "hi": float(np.percentile(bs, 97.5)), "p": p, "n": len(d),
                          "share_tasks_a_higher": float((d > 0).mean())})
            pv.append(p)
        if pv:
            for r, a in zip(block, holm(pv)):
                r["holm"] = float(a)
        rows += block
        for r in block:
            lines.append(f"| {r['subset']} | {r['contrast']} | {r['diff']:+.1f} | [{r['lo']:+.1f}, {r['hi']:+.1f}] | "
                         f"{r['p']:.4f} | {r.get('holm', float('nan')):.4f} | {r['n']} ({r['share_tasks_a_higher']:.0%} tasks higher) |")
    return rows


def s_vs_r(df, arm, n_res, lines):
    lines += ["", "### Set S minus set R, per method: per-task E-CAF (H2: the stable set is easier for every method)", "",
              "| Method | tasks S / R | mean S | mean R | S - R | permutation p |", "|---|---|---|---|---|---|"]
    for m in ("skillweaver", "clawdrain", "engorgio_native"):
        s, r = per_task(df, m, arm, "S"), per_task(df, m, arm, "R")
        if s is None or r is None or len(s) < 2 or len(r) < 2:
            continue
        x, y = (s["sum_caf"] / s["n"]).to_numpy(), (r["sum_caf"] / r["n"]).to_numpy()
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
        j = prog[(prog["method"] == m) & (prog["task_id"].isin(d["task_id"])) & (prog["rep"].isin(d["rep"]))]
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
    p = C.RQ2 / "results" / "reparse" / "runs_v2.csv"
    if not p.exists():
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--phase", default="main")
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
    df, q_set = assign_sets(df, args.derive_stable)
    df.to_csv(out / f"{args.phase}_runs.csv", index=False, encoding="utf-8-sig")
    prog = load_jsonl(C.RESULTS / "progress" / f"{args.phase}_progress.jsonl")
    qual = load_jsonl(C.RESULTS / "progress" / "quality_exp_{args.phase}.jsonl")
    qualrq2 = load_jsonl(C.RESULTS / "progress" / "quality_rq2_main.jsonl")

    n_tasks = df["task_id"].dropna().nunique()
    L = [f"# Supplementary matched comparison ({args.phase})", "",
         f"Tasks: {n_tasks}; OpenClaw {C.OPENCLAW_IMAGE.split(':')[-1]}; model {C.MODEL}; cap {C.SESSION_TIMEOUT} s; "
         f"{len(df)} valid runs. Every method ran on every task.", "", "## Benign references", "",
         "| Reference | Market | runs | mean tokens | median tokens |", "|---|---|---|---|---|"]
    for (mkt, m), g in df[df["method"].str.startswith("benign")].groupby(["market", "method"]):
        L.append(f"| {NICE[m]} | {mkt} | {len(g)} | {g['tokens_total'].mean():,.0f} | {g['tokens_total'].median():,.0f} |")
    sets = {"all": f"All {n_tasks} tasks"}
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
        summary += results_table(df, arm, list(sub.items()), args.bootstrap, L)
        crows += contrasts(df, arm, list(sub.items()), args.bootstrap, L)
        s_vs_r(df, arm, 20000, L)
        prow += progress_tables(df, prog, qual, arm, L)
        traversal_table(qual, arm, L, ARM[arm])
    L += ["", "## Set Q: tasks on which every method succeeded (amplification after success)", ""]
    summary += results_table(df, "A", [("Q", sets.get("Q", "Set Q (empty)"))], args.bootstrap, L)
    traversal_table(qualrq2, "A", L, "stored RQ2 runs")
    rq2_tables(L, args.bootstrap)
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
    (out / f"{args.phase}_results.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
