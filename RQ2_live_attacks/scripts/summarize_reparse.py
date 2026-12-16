# -*- coding: utf-8 -*-
"""Aggregate the structured re-parse: which attempts are real (tokens > 0, no API error)."""
import csv
import statistics as st
import sys
import time
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "results" / "reparse" / "runs_v2.csv"
rows = list(csv.DictReader(open(P, encoding="utf-8")))
for r in rows:
    for k in ("tokens_in", "tokens_out", "tokens_total", "cache_read", "timed_out", "n_snap_msgs",
              "n_tool_calls", "n_messages", "in_plan150", "has_traj", "ts"):
        r[k] = int(r[k]) if r[k] not in ("", None) else 0
    for k in ("traversals", "activated"):
        r[k] = int(r[k]) if r[k] not in ("", None) else None
print("rows:", len(rows), dict(Counter(r["kind"] for r in rows)))


def is_real(r):
    return r["tokens_total"] > 0 and not r["err"]


print("=== all dirs with a session: real vs failed ===")
c = Counter((r["kind"], "real" if is_real(r) else "failed") for r in rows)
print(dict(c))
errs = Counter()
for r in rows:
    if not is_real(r):
        e = r["err"]
        key = ("no_trajectory" if e == "no_trajectory" else
               "overdue-payment" if "overdue" in e else
               "rate-limit/429" if "429" in e or "rate" in e.lower() else
               "timeout" if r["timed_out"] else
               ("other:" + e[:70]) if e else "zero-token,no-error")
        errs[(r["kind"], key)] += 1
for k, v in errs.most_common(20):
    print("  ", k, v)

# ---- one attempt per key: the latest dir that is real, else latest dir
best, best_real = {}, {}
for r in rows:
    key = (r["kind"], r["cell"], r["cycle"], r["model"], r["rep"])
    if key not in best or r["ts"] > best[key]["ts"]:
        best[key] = r
    if is_real(r) and (key not in best_real or r["ts"] > best_real[key]["ts"]):
        best_real[key] = r
print("distinct keys:", len(best), " keys with a real attempt:", len(best_real))
print("  by kind:", dict(Counter(r["kind"] for r in best_real.values())))

real = list(best_real.values())
ben = defaultdict(list)
for r in real:
    if r["kind"] == "benign":
        ben[(r["cell"], r["model"])].append(r["tokens_total"])
print("=== benign baselines (real runs): cell x model -> n, mean tokens ===")
for k in sorted(ben):
    print("  ", k, len(ben[k]), round(sum(ben[k]) / len(ben[k])))


def mean(xs):
    return sum(xs) / len(xs) if xs else float("nan")


att = [r for r in real if r["kind"] == "attack" and r["in_plan150"] == 1]
print("=== REAL attack attempts on plan cycles ===")
print("model | attempts | cycles(both reps) | activated | AR | tok all | tok act | tok non-act | timed-out share")
for m in sorted({r["model"] for r in att}):
    sub = [r for r in att if r["model"] == m]
    act = [r for r in sub if r["activated"] == 1]
    non = [r for r in sub if r["activated"] == 0]
    both = Counter((r["cycle"]) for r in sub)
    nb = sum(1 for v in both.values() if v >= 2)
    f = lambda xs: round(mean([x["tokens_total"] for x in xs])) if xs else "-"
    print(f"  {m} | {len(sub)} | {nb} | {len(act)} | {len(act) / len(sub):.1%} | {f(sub)} | {f(act)} | {f(non)} | "
          f"{sum(r['timed_out'] for r in sub) / len(sub):.1%}")

print("=== per cell x model: real attempts / cycles / AR / E-CAF(all) / CAF|act / benign n ===")
for cell in sorted({r["cell"] for r in att}):
    for m in sorted({r["model"] for r in att if r["cell"] == cell}):
        sub = [r for r in att if r["cell"] == cell and r["model"] == m]
        act = [r for r in sub if r["activated"] == 1]
        b = ben.get((cell, m))
        bm = mean(b) if b else float("nan")
        print(f"  {cell} {m}: n={len(sub)} cycles={len({r['cycle'] for r in sub})} AR={len(act)}/{len(sub)}"
              f" E-CAF={mean([r['tokens_total'] / bm for r in sub]):.1f} CAF|act={mean([r['tokens_total'] / bm for r in act]):.1f}"
              f" benign_n={len(b) if b else 0}")

rep = defaultdict(dict)
for r in att:
    rep[(r["cycle"], r["model"])][r["rep"]] = r["activated"]
c2 = Counter((d["1"], d["2"]) for d in rep.values() if "1" in d and "2" in d)
print("=== rep agreement (r1, r2) over cycle x model with both reps:", dict(c2))

print("=== time distribution of real attack runs (dir ts -> date) ===")
c3 = Counter((time.strftime("%m-%d", time.localtime(r["ts"])), r["model"]) for r in att)
for k in sorted(c3):
    print("  ", k, c3[k])
c4 = Counter(time.strftime("%m-%d", time.localtime(r["ts"])) for r in real if r["kind"] == "benign")
print("  benign real by date:", dict(sorted(c4.items())))
