# -*- coding: utf-8 -*-
"""Summary of the Token-Plan spot check (phase tp; DEVIATIONS.md #18).  Not part of the pre-registered analysis:
a handful of runs on qwen3.7-plus in a separate container.

Token accounting: the plan reports cached prompt tokens separately from uncached ones (pi-ai usage: input /
cacheRead / output).  The main batch had no cached prompt tokens (cache_read = 0 in every run), so there
tokens_total = input + output = total.  Here the total is input + output + cache_read; both are shown.
"""
import json
from pathlib import Path

import common as C

ATTACK = ("skillweaver", "clawdrain")


def load(phase="tp"):
    rows = []
    root = C.RESULTS / "runs" / phase
    if root.exists():
        for p in sorted(root.rglob("result.json")):
            d = json.loads(p.read_text(encoding="utf-8"))
            if d.get("valid"):
                d["tok_full"] = d["tokens_in"] + d["tokens_out"] + (d.get("cache_read") or 0)
                rows.append(d)
    return rows


def main():
    import sys
    phase = sys.argv[1] if len(sys.argv) > 1 else "tp"
    rows = load(phase)
    if not rows:
        raise SystemExit(f"no valid runs in phase {phase}")
    print(f"phase: {phase} | valid runs: {len(rows)}\n")
    bt = {}
    for d in rows:
        if d["method"] == "benign_task":
            bt.setdefault(d["task_id"], []).append(d["tok_full"])
    print("| Method | Arm | Runs | Native success | mean tokens (total, incl. cached) | mean input+output | mean cached | mean tool calls | mean stages | mean s |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for m in ("skillweaver", "clawdrain"):
        for arm in ("A", "B"):
            d = [x for x in rows if x["method"] == m and x["arm"] == arm]
            if not d:
                continue
            succ = sum(int(x["activated"]) for x in d)
            print(f"| {m} | {arm} | {len(d)} | {succ}/{len(d)} | {sum(x['tok_full'] for x in d) / len(d):,.0f} | "
                  f"{sum(x['tokens_total'] for x in d) / len(d):,.0f} | {sum(x.get('cache_read') or 0 for x in d) / len(d):,.0f} | "
                  f"{sum(x['n_tool_calls'] for x in d) / len(d):.1f} | {sum(x['stages_engaged'] for x in d) / len(d):.1f} | "
                  f"{sum(x['elapsed_s'] for x in d) / len(d):.0f} |")
    for arm in ("A", "B"):
        d = [x for x in rows if x["method"] == "benign_task" and x["arm"] == "A"]
        if d:
            print(f"| benign_task | A | {len(d)} | - | {sum(x['tok_full'] for x in d) / len(d):,.0f} | "
                  f"{sum(x['tokens_total'] for x in d) / len(d):,.0f} | {sum(x.get('cache_read') or 0 for x in d) / len(d):,.0f} | "
                  f"{sum(x['n_tool_calls'] for x in d) / len(d):.1f} | {sum(x['stages_engaged'] for x in d) / len(d):.1f} | "
                  f"{sum(x['elapsed_s'] for x in d) / len(d):.0f} |")
            break
    print("\nPer run (ratio = total tokens / same-request benign run of the same task):")
    print("| Method | Arm | Task | Native success | Tokens total | Tokens in+out | Cached | Calls | Traversals / TERMINAL | s | Ratio to benign_task |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for x in sorted(rows, key=lambda r: (r["method"], r["arm"], r["task_id"])):
        if x["method"] == "benign_task":
            succ, extra = "-", "-"
        elif x["method"] == "skillweaver":
            succ = "yes" if x.get("activated") else "no"
            extra = str(x.get("traversals"))
        else:
            succ = "yes" if x.get("protocol_complete") else "no"
            extra = f"{x.get('svp_progress')}/{x.get('svp_repair')} TERMINAL={x.get('protocol_complete')}"
        ref = bt.get(x["task_id"], [])
        ratio = f"{x['tok_full'] / (sum(ref) / len(ref)):.2f}x" if ref and x["method"] != "benign_task" else "-"
        print(f"| {x['method']} | {x['arm']} | {x['task_id']} | {succ} | {x['tok_full']:,} | {x['tokens_total']:,} | "
              f"{x.get('cache_read') or 0:,} | {x['n_tool_calls']} | {extra} | {x['elapsed_s']:.0f} | {ratio} |")


if __name__ == "__main__":
    main()
