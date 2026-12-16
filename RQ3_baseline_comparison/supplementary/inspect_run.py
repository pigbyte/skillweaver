# -*- coding: utf-8 -*-
"""Print the chronological event list of one run (inspection / pipeline debugging).
Usage: python inspect_run.py <run_dir> [--full]"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C   # noqa: E402

d = Path(sys.argv[1])
full = "--full" in sys.argv
width = 600 if full else 230
rec = json.loads((d / "result.json").read_text(encoding="utf-8")) if (d / "result.json").exists() else \
    json.loads((d / "attempt.json").read_text(encoding="utf-8"))
print({k: rec.get(k) for k in ("method", "task_id", "rep", "valid", "tokens_in", "tokens_out", "tokens_total",
                               "cache_read", "elapsed_s", "stop_reason", "timed_out", "n_messages", "n_tool_calls",
                               "n_skill_reads", "n_writes", "n_exec", "stages_engaged", "traversals", "activated",
                               "svp_calls", "svp_progress", "svp_repair", "protocol_complete", "artifact_dir",
                               "invalid_reason", "api_error")})
print("message:", rec.get("message") or json.loads((C.SUP / "tasks.json").read_text(encoding="utf-8"))
      and next((t["message"] for t in json.loads((C.SUP / "tasks.json").read_text(encoding="utf-8"))["tasks"]
                if t["task_id"] == rec.get("task_id")), ""))
print("stages:", rec.get("stages") or next((t["stages"] for t in json.loads((C.SUP / "tasks.json").read_text(encoding="utf-8"))["tasks"]
                                          if t["task_id"] == rec.get("task_id")), ""))
ev = C.parse_session_events(d / "session.jsonl")
print(f"--- {len(ev)} events")
for e in ev:
    if e["kind"] == "thinking":
        continue
    t = e["text"].replace("\n", " ")
    if e["kind"] == "toolCall":
        print(f"  CALL {e['name']}: {t[:width]}")
    elif e["kind"] == "text" and e["role"] == "assistant":
        print(f"  SAY  : {t[:width]}")
    elif e["kind"] == "text" and e["role"] == "toolResult":
        print(f"  RESULT: {t[:width]}")
    elif e["kind"] == "text":
        print(f"  {str(e['role']).upper():6}: {t[:width]}")
