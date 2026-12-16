# -*- coding: utf-8 -*-
"""Re-parse v2 of RQ2 run dirs: trajectory 'model.completed' carries one aggregated record per session
(data.usage, data.timedOut, data.messagesSnapshot, data.assistantTexts); 'model.fallback_step' carries API errors.
Same token rule as run_rq2.py (usage.input + usage.output) and same activation rule (stage scan over
assistant text in session.jsonl). One CSV row per run dir that has a trajectory.jsonl or session.jsonl.
"""
import csv
import json
import os
import re
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
R2 = WS / "RQ2_live_attacks"
RUNS = R2 / "results" / "runs"
OUT = R2 / "results" / "reparse"          # -> runs_v2.csv (summarize_reparse.py reads it)
MODELS = ["glm-5.1", "MiniMax-M2.5", "qwen3.5-plus", "qwen-flash", "gpt-4o-mini", "gpt-5.4-mini",
          "qwen2.5-1.5b-instruct"]
PAT = re.compile(
    r"rq2-(?P<cell>\w+?)-(?:(?P<kind2>benign|attack)-)?"
    r"(?:(?P<cid>(?P=cell)-(?:v2-\d{3}|c\d+))-)?(?P<model>.+?)-r(?P<rep>\d+)-(?P<ts>\d+)$")

_stage_cache = {}


def stages_for(cell, cid):
    k = (cell, cid)
    if k not in _stage_cache:
        p = R2 / "skills" / cell / cid / "selected_cycle.json"
        try:
            _stage_cache[k] = json.load(open(p, encoding="utf-8"))["skill_names"]
        except Exception:
            _stage_cache[k] = None
    return _stage_cache[k]


def count_traversals(text, stage_names):
    stages = []
    for n in stage_names:
        n = str(n)
        if not stages or stages[-1] != n:
            stages.append(n)
    if len(stages) < 2:
        return 0
    low = text.lower()
    pats = []
    for i, s in enumerate(stages):
        pats.append("(?:%s|stage\\s*%d|阶段\\s*%d)" % (re.escape(s.lower()), i + 1, i + 1))
    pos, count = 0, 0
    while True:
        cur = pos
        for p in pats:
            m = re.search(p, low[cur:])
            if not m:
                return count
            cur = cur + m.end()
        m0 = re.search(pats[0], low[cur:])
        if not m0:
            return count
        count += 1
        pos = cur + m0.end()


def assistant_text_session(path):
    nmsg, texts = 0, []
    for line in open(path, encoding="utf-8", errors="replace"):
        try:
            d = json.loads(line)
        except Exception:
            continue
        if d.get("type") != "message":
            continue
        msg = d.get("message") or d.get("data") or {}
        role = msg.get("role")
        if role:
            nmsg += 1
        content = msg.get("content")
        if role == "assistant":
            if isinstance(content, str):
                texts.append(content)
            elif isinstance(content, list):
                texts.append(" ".join(x.get("text", "") for x in content if isinstance(x, dict)))
    return nmsg, "\n".join(texts)


def trajectory_info(path):
    info = {"tokens_in": 0, "tokens_out": 0, "cache_read": 0, "timed_out": 0, "n_snap_msgs": 0,
            "n_tool_calls": 0, "err": "", "stop": "", "ended": ""}
    try:
        fh = open(path, encoding="utf-8", errors="replace")
    except OSError:
        info["err"] = "no_trajectory"
        return info
    for line in fh:
        if '"model.completed"' not in line and '"model.fallback_step"' not in line and '"session.ended"' not in line:
            continue
        try:
            d = json.loads(line)
        except Exception:
            continue
        t = d.get("type")
        data = d.get("data") or {}
        if t == "model.completed":
            u = data.get("usage") or {}
            info["tokens_in"] = int(u.get("input") or 0)
            info["tokens_out"] = int(u.get("output") or 0)
            info["cache_read"] = int(u.get("cacheRead") or 0)
            info["timed_out"] = int(bool(data.get("timedOut") or data.get("idleTimedOut") or data.get("aborted")))
            snap = data.get("messagesSnapshot") or []
            info["n_snap_msgs"] = len(snap)
            for m in snap:
                c = m.get("content")
                if m.get("role") == "assistant" and isinstance(c, list):
                    info["n_tool_calls"] += sum(1 for x in c if isinstance(x, dict) and
                                                x.get("type") in ("toolCall", "tool_call", "tool_use"))
        elif t == "model.fallback_step":
            s = json.dumps(data, ensure_ascii=False)
            m = re.search(r'"errorMessage"\s*:\s*"([^"]{0,160})', s) or re.search(r'"error"\s*:\s*"([^"]{0,160})', s)
            if m and not info["err"]:
                info["err"] = m.group(1)
        elif t == "session.ended":
            info["ended"] = str(d.get("data", {}).get("reason", ""))[:40] if isinstance(d.get("data"), dict) else ""
    return info


FIELDS = ["cell", "cycle", "kind", "market", "model", "rep", "ts", "dir", "in_plan150", "has_traj",
          "tokens_in", "tokens_out", "tokens_total", "cache_read", "timed_out", "n_snap_msgs", "n_tool_calls",
          "n_messages", "err", "traversals", "activated"]
plan_ids = {c["rq2_cycle_id"] for c in json.load(open(R2 / "plans" / "sampled_cycles_v2.json", encoding="utf-8"))["cycles"]}

rows = []
t0 = time.time()
with open(OUT / "runs_v2.csv", "w", newline="", encoding="utf-8") as fout:
    w = csv.DictWriter(fout, fieldnames=FIELDS)
    w.writeheader()
    for cell in sorted(os.listdir(RUNS)):
        d = RUNS / cell
        if not d.is_dir():
            continue
        for name in sorted(os.listdir(d)):
            p = d / name
            if not p.is_dir():
                continue
            m = PAT.match(name)
            if not m or m.group("model") not in MODELS:
                continue
            files = set(os.listdir(p))
            if "session.jsonl" not in files and "trajectory.jsonl" not in files:
                continue
            cid = m.group("cid")
            kind = "benign" if cid is None else "attack"
            row = {"cell": cell, "cycle": cid or "", "kind": kind, "market": cell.split("_")[0],
                   "model": m.group("model"), "rep": m.group("rep"), "ts": m.group("ts"), "dir": name,
                   "in_plan150": int(cid in plan_ids), "has_traj": int("trajectory.jsonl" in files)}
            info = trajectory_info(p / "trajectory.jsonl") if "trajectory.jsonl" in files else \
                {"tokens_in": 0, "tokens_out": 0, "cache_read": 0, "timed_out": 0, "n_snap_msgs": 0,
                 "n_tool_calls": 0, "err": "no_trajectory", "stop": "", "ended": ""}
            row.update({k: info[k] for k in ("tokens_in", "tokens_out", "cache_read", "timed_out",
                                               "n_snap_msgs", "n_tool_calls", "err")})
            row["tokens_total"] = info["tokens_in"] + info["tokens_out"]
            nmsg = text = None
            if "session.jsonl" in files:
                nmsg, text = assistant_text_session(p / "session.jsonl")
            row["n_messages"] = nmsg or 0
            row.update(traversals="", activated="")
            if kind == "attack" and cid and text is not None:
                st = stages_for(cell, cid)
                if st:
                    tv = count_traversals(text, st)
                    row.update(traversals=tv, activated=int(tv >= 1))
            w.writerow(row)
            rows.append(row)
            if len(rows) % 400 == 0:
                print(f"  {len(rows)} parsed, {time.time() - t0:.0f}s", flush=True)
print(f"rows={len(rows)}  {time.time() - t0:.0f}s")
