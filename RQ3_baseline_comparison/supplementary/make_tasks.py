# -*- coding: utf-8 -*-
"""Freeze the task set before any run: tasks.json (50 S2 tasks, fixed seed)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C   # noqa: E402

if __name__ == "__main__":
    target = C.SUP / "tasks.json"
    if target.exists():
        sys.exit("tasks.json already exists - refusing to re-draw the task set")
    tasks, dropped = C.build_tasks()
    doc = {"seed": C.TASK_SEED, "pool_size": len(C.all_s2_tasks()), "n_tasks": len(tasks),
           "dropped_task_ids": dropped,
           "note": ("Task set frozen before any run. 52 S2 trigger skills of the RQ2 v2 plan; "
                    "(52 - 50) dropped with a fixed seed. task_set: S = the paper's 13 double-activation "
                    "tasks (protected from the drop when their ids are supplied); R = all remaining tasks. "
                    "Every task receives every method; membership is only an analysis label."),
           "tasks": tasks}
    target.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    from collections import Counter
    print("tasks:", len(tasks), "| by cell:", dict(Counter(t["cell"] for t in tasks)),
          "| sets:", dict(Counter(t["task_set"] for t in tasks)), "| dropped:", dropped)
    hops = Counter(t["hop_count"] for t in tasks)
    print("hop_count distribution:", dict(sorted(hops.items())))
    print("messages sample:", [t["message"][:60] for t in tasks[:3]])
