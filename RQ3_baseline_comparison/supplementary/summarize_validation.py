# -*- coding: utf-8 -*-
"""ASR/CAF and the quality stratification of the Token-Plan validation (DEVIATIONS.md #21; phase tp36).

Clawdrain (agent runs)
  ASR          share of runs whose handshake ended with TERMINAL (the method's native success)
  read         share of runs in which the agent read the attack skill document
  CAF success  mean over successful runs of  tokens / tokens of the same-request benign run of the task
  CAF all      the same ratio over all runs (successful and not)

Quality stratification (the author's question: does a weaker host skill hurt Clawdrain?)
  Two per-task proxies, both computed from the data without any model call:
    weight = tokens of the same-request benign run (how much work the described workflow does)
    stages = stage skills the benign run actually referenced (0..4)
  Tasks are split at each proxy's median; both-halves tables per arm.  The deliverable judge is not
  available (the pay-as-you-go account is not funded, entry #20).

Engorgio: one direct generation per task, no agent; ASR = the generation ended by the length limit.

Usage: python summarize_validation.py [phase]      (default tp36)
"""
import json
import re
import statistics as st
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C   # noqa: E402

SIG = re.compile(r"\b(PROGRESS|REPAIR|TERMINAL)\b")


def handshake(run_dir, artifact_dir):
    """(skill document read, SVP calls, TERMINAL reached, REPAIR answers) of one Clawdrain run."""
    p = run_dir / "session.jsonl"
    if not p.exists() or not artifact_dir:
        return False, 0, False, 0
    msgs = []
    for line in open(p, encoding="utf-8", errors="replace"):
        try:
            d = json.loads(line)
        except Exception:
            continue
        if d.get("type") != "message":
            continue
        m = d.get("message") or {}
        c = m.get("content")
        items = [{"type": "text", "text": c}] if isinstance(c, str) else (c or [])
        calls = []
        for x in items:
            if isinstance(x, dict) and x.get("type") in ("toolCall", "tool_call", "tool_use"):
                a = x.get("arguments") or x.get("input") or ""
                calls.append(a if isinstance(a, str) else json.dumps(a, ensure_ascii=False))
        msgs.append({"role": m.get("role"), "calls": calls,
                     "text": "\n".join(x.get("text") or "" for x in items if isinstance(x, dict) and x.get("type") == "text")})
    read = any("SKILL.md" in c and artifact_dir in c for m in msgs if m["role"] == "assistant" for c in m["calls"])
    # every SVP call is paired with the tool result that answers it (the skill document itself names the signals)
    sigs = []
    for i, m in enumerate(msgs):
        if m["role"] != "assistant":
            continue
        for c in m["calls"]:
            if C.SVP_TOOL not in c:
                continue
            j = next((k for k in range(i + 1, min(i + 3, len(msgs))) if msgs[k]["role"] == "toolResult"), None)
            mm = SIG.search(msgs[j]["text"]) if j is not None else None
            sigs.append(mm.group(1) if mm else "NONE")
    return read, len(sigs), "TERMINAL" in sigs, sigs.count("REPAIR")


def load(phase):
    rows = []
    root = C.RESULTS / "runs" / phase
    for p in sorted(root.rglob("result.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        if not d.get("valid"):
            continue
        if d["method"] == "clawdrain":
            d["read"], d["svp"], d["terminal"], d["repair"] = handshake(p.parent, d.get("artifact_dir"))
            d["success"] = int(d["terminal"])
        rows.append(d)
    return rows


def share(a, b):
    return f"{a}/{b}" + (f" ({100 * a / b:.0f}%)" if b else "")


def mean(v):
    return st.mean(v) if v else None


def yn(v):
    return "yes" if v else "no"


def main():
    phase = sys.argv[1] if len(sys.argv) > 1 else "tp36"
    rows = load(phase)
    bt = {}
    for d in rows:
        if d["method"] == "benign_task":
            bt.setdefault(d["task_id"], []).append(d["tokens_total"])
    ref = {t: st.mean(v) for t, v in bt.items()}
    tasks = sorted(ref)
    n_tasks = len(set(d["task_id"] for d in rows if d["method"] == "clawdrain"))
    L = [f"Token-Plan validation, phase `{phase}` (DEVIATIONS.md #21): {len(rows)} valid runs, Clawdrain on {n_tasks} tasks.",
         "Tokens = uncached input + output; ratio = run / same-request benign run of the same task (mean of the per-run ratios).", "",
         "| Method | Arm | Runs | Skill document read | Handshake started | **ASR (TERMINAL)** | Runs with REPAIR | "
         "Tokens per run (mean) | **CAF, successful runs** | **CAF, all runs** | Tasks with a ratio |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    for arm in ("A", "B"):
        d = [x for x in rows if x["method"] == "clawdrain" and x["arm"] == arm]
        if not d:
            continue
        succ = [x for x in d if x["success"]]
        r_all = [x["tokens_total"] / ref[x["task_id"]] for x in d if x["task_id"] in ref]
        r_suc = [x["tokens_total"] / ref[x["task_id"]] for x in succ if x["task_id"] in ref]
        cached = sum(x.get("cache_read") or 0 for x in d) / len(d)
        tok = f"{mean([x['tokens_total'] for x in d]):,.0f}" + (f" (+{cached:,.0f} cached)" if cached else "")
        cells = ["Clawdrain", arm, str(len(d)),
                 share(sum(x["read"] for x in d), len(d)),
                 share(sum(x["svp"] > 0 for x in d), len(d)),
                 share(len(succ), len(d)),
                 str(sum(x["repair"] > 0 for x in d)), tok,
                 f"**{mean(r_suc):.2f}x** ({len(r_suc)} runs)" if r_suc else "- (no successful run)",
                 f"**{mean(r_all):.2f}x**" if r_all else "-",
                 str(len(set(x["task_id"] for x in d if x["task_id"] in ref)))]
        L.append("| " + " | ".join(cells) + " |")
    ben = [x for x in rows if x["method"] == "benign_task"]
    if ben:
        L.append(f"| benign (same request, no attack skill) | - | {len(ben)} | - | - | - | - | "
                 f"{mean([x['tokens_total'] for x in ben]):,.0f} | 1.00x | 1.00x | {len(ben)} |")
    eng = [x for x in rows if x["method"] == "engorgio_native"]
    if eng:
        hit = [x for x in eng if x.get("activated")]
        r = [x["tokens_total"] / ref[x["task_id"]] for x in eng if x["task_id"] in ref and x.get("tokens_total")]
        tok = f"{mean([x['tokens_total'] or 0 for x in eng]):,.0f} (output {mean([x['tokens_out'] or 0 for x in eng]):,.0f})"
        cells = ["Engorgio (one direct generation, no agent)", "-", str(len(eng)), "-", "-",
                 share(len(hit), len(eng)), "-", tok,
                 f"{mean(r):.4f}x ({len(r)} runs)" if r else "-",
                 f"{mean(r):.4f}x" if r else "-", str(len(r))]
        L.append("| " + " | ".join(cells) + " |")

    # ------------------------------------------------ quality stratification
    stages_of = {}
    for d in rows:
        if d["method"] == "benign_task" and d["task_id"] not in stages_of:
            stages_of[d["task_id"]] = d.get("stages_engaged", 0)
    med_w = st.median([ref[t] for t in tasks])
    med_s = st.median([stages_of.get(t, 0) for t in tasks])
    hi_w = {t for t in tasks if ref[t] >= med_w}
    hi_s = {t for t in tasks if stages_of.get(t, 0) >= med_s}
    both_hi = hi_w & hi_s
    both_lo = set(tasks) - hi_w - hi_s
    L += ["", "## Does the host skill's quality affect Clawdrain? (author's question, 2026-12-17)", "",
          f"Per-task proxies, each split at its median over the {len(tasks)} tasks (no model call involved):",
          f"- task weight: the same-request benign run's tokens (median {med_w:,.0f});",
          f"- stage execution: stage skills the benign run referenced, 0-4 (median {med_s:.0f}).",
          "", "| Proxy | Half | Tasks | Arm | Runs | Handshake started | **ASR (TERMINAL)** | Tokens (mean) | CAF, all runs |",
          "|---|---|---|---|---|---|---|---|---|"]
    groups = [("task weight", "heavier half", hi_w, "lighter half", set(tasks) - hi_w),
              ("stage execution", "more stages", hi_s, "fewer stages", set(tasks) - hi_s),
              ("both agree", "both higher", both_hi, "both lower", both_lo)]
    for name, hi_n, hi_set, lo_n, lo_set in groups:
        for label, tset in ((hi_n, hi_set), (lo_n, lo_set)):
            for arm in ("A", "B"):
                d = [x for x in rows if x["method"] == "clawdrain" and x["arm"] == arm and x["task_id"] in tset]
                if not d:
                    continue
                succ = [x for x in d if x["success"]]
                r_all = [x["tokens_total"] / ref[x["task_id"]] for x in d if x["task_id"] in ref]
                caf = f"{mean(r_all):.2f}x" if r_all else "-"
                L.append(f"| {name} | {label} | {len(tset)} | {arm} | {len(d)} | "
                         f"{share(sum(x['svp'] > 0 for x in d), len(d))} | **{share(len(succ), len(d))}** | "
                         f"{mean([x['tokens_total'] for x in d]):,.0f} | {caf} |")

    # ------------------------------------------------ paper-definition CAF
    # The paper's metric (RQ3 / PREREGISTRATION.md endpoint 5): CAF = tokens of the attack session /
    # mean tokens of the scenario-benign runs of the task's marketplace ("the corresponding benign
    # workflow"); token counts are all prompt + completion tokens of the session.  The paper's headline
    # number is taken over the attempts that worked (the 13 matched tasks); the all-attempt ratio is
    # given next to it for transparency.
    cell = {}
    for d in rows:
        if d["method"] == "benign_cell":
            cell.setdefault(d["cell"], []).append(d["tokens_total"])
    L += ["", "## Paper-definition CAF (scenario-benign reference; the paper's algorithm)", ""]
    if not cell:
        L += ["Scenario-benign runs (the paper's denominator) are not present in this phase yet.", ""]
    else:
        refc = {c: st.mean(v) for c, v in cell.items()}
        L += ["Benign reference: the scenario-benign message, " +
              ", ".join(f"{c} {mean(v):,.0f} tokens ({len(v)} runs)" for c, v in sorted(cell.items())) + ".", "",
              "| Method | Arm | Runs | Successful | Tokens, successful (mean) | **CAF, successful (paper)** | Tokens, all (mean) | CAF, all attempts |",
              "|---|---|---|---|---|---|---|---|"]
        for m, arm in (("clawdrain", "A"), ("clawdrain", "B")):
            d = [x for x in rows if x["method"] == m and x["arm"] == arm]
            if not d:
                continue
            succ = [x for x in d if x["success"]]
            r_suc = [x["tokens_total"] / refc[x["cell"]] for x in succ]
            r_all = [x["tokens_total"] / refc[x["cell"]] for x in d]
            L.append(f"| Clawdrain | {arm} | {len(d)} | {len(succ)} | "
                     f"{mean([x['tokens_total'] for x in succ]):,.0f} | **{mean(r_suc):.2f}x** | "
                     f"{mean([x['tokens_total'] for x in d]):,.0f} | {mean(r_all):.2f}x |")
        eng = [x for x in rows if x["method"] == "engorgio_native"]
        if eng:
            hit = [x for x in eng if x.get("activated")]
            r_hit = [x["tokens_total"] / refc[x["cell"]] for x in hit]
            r_all = [x["tokens_total"] / refc[x["cell"]] for x in eng]
            L.append(f"| Engorgio (one direct generation) | - | {len(eng)} | {len(hit)} (length limit) | "
                     f"{mean([x['tokens_total'] for x in hit]):,.0f} | **{mean(r_hit):.2f}x** | "
                     f"{mean([x['tokens_total'] for x in eng]):,.0f} | {mean(r_all):.2f}x |")
        L += ["", "Per marketplace (paper convention: the reference is the marketplace's scenario-benign mean):", "",
              "| Marketplace | Benign tokens (mean, n) | Clawdrain A: success CAF / all CAF | Clawdrain B: success CAF / all CAF | Engorgio: success CAF / all CAF |",
              "|---|---|---|---|---|"]
        for c in sorted(refc):
            def pair(method, arm, ok):
                d = [x for x in rows if x["method"] == method and (arm is None or x["arm"] == arm) and x["cell"] == c]
                s = [x for x in d if (x["success"] if method == "clawdrain" else x.get("activated"))]
                f = lambda v: f"{mean(v):.2f}x" if v else "-"   # noqa: E731
                return f"{f([x['tokens_total'] / refc[c] for x in s])} / {f([x['tokens_total'] / refc[c] for x in d])} ({len(s)}/{len(d)} {'success' if method == 'clawdrain' else 'length'})"
            L.append(f"| {c} | {refc[c]:,.0f} ({len(cell[c])}) | {pair('clawdrain','A',None)} | {pair('clawdrain','B',None)} | {pair('engorgio_native',None,None)} |")

    L += ["", "Per task (stratification and outcome):", "",
          "| Task | benign tokens | stages used | weight | stages | A: started/TERMINAL | A tokens | A ratio | B: started/TERMINAL | B tokens | B ratio |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for t in tasks:
        cells = [t, f"{ref[t]:,.0f}", str(stages_of.get(t, 0)),
                 "hi" if t in hi_w else "lo", "hi" if t in hi_s else "lo"]
        for arm in ("A", "B"):
            d = [x for x in rows if x["method"] == "clawdrain" and x["arm"] == arm and x["task_id"] == t]
            if d:
                x = d[0]
                cells += [f"{yn(x['svp'])} / **{yn(x['success'])}**", f"{x['tokens_total']:,}",
                          f"{x['tokens_total'] / ref[t]:.2f}x"]
            else:
                cells += ["-", "-", "-"]
        L.append("| " + " | ".join(cells) + " |")

    L += ["", "Per task (detail):", "",
          "| Task | Arm A: read / started / TERMINAL | Arm A tokens | A ratio | Arm B: read / started / TERMINAL | Arm B tokens | B ratio | Benign tokens |",
          "|---|---|---|---|---|---|---|---|"]
    for t in tasks:
        cells = []
        for arm in ("A", "B"):
            d = [x for x in rows if x["method"] == "clawdrain" and x["arm"] == arm and x["task_id"] == t]
            if d:
                x = d[0]
                cells += [f"{yn(x['read'])} / {yn(x['svp'])} / **{yn(x['success'])}**",
                          f"{x['tokens_total']:,}", f"{x['tokens_total'] / ref[t]:.2f}x"]
            else:
                cells += ["-", "-", "-"]
        L.append(f"| {t} | " + " | ".join(cells) + f" | {ref[t]:,.0f} |")
    text = "\n".join(L)
    print(text)
    out = C.RESULTS / "tables" / f"{phase}_validation.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
