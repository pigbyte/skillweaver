# -*- coding: utf-8 -*-
"""Token-plan spot check: qwen3.6-flash through the author's Beijing Token Plan, in its own container and its own
results phase (not part of the pre-registered main batch; DEVIATIONS.md #18, #19).  The earlier qwen3.7-plus spot
check stays under phase tp.

Usage: python run_tp.py --phase tp36 --methods skillweaver clawdrain benign_task --arms A B --reps 1 --limit 15
"""
import os
import sys
from pathlib import Path

os.environ.setdefault("RQ3M_CONTAINER", "openclaw-tp")
os.environ.setdefault("RQ3M_HOST_CFG", r"C:\Users\lenovo\.openclaw-tp")
os.environ.setdefault("RQ3M_CT_ROOT", "/home/node/.openclaw/rq3tp")
os.environ.setdefault("RQ3M_WORKERS", "rq3tp-w1,rq3tp-w2")
os.environ.setdefault("RQ3M_PROVIDER", "alibaba-tokenplan")
os.environ.setdefault("RQ3M_MODEL", "qwen3.6-flash")
os.environ.setdefault("RQ3M_MODEL_REF", "alibaba-tokenplan/qwen3.6-flash")
os.environ.setdefault("PYTHONIOENCODING", "utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))

import run_matched   # noqa: E402

if __name__ == "__main__":
    if len(sys.argv) == 1:
        sys.argv += ["--phase", "tp36", "--methods", "skillweaver", "clawdrain", "benign_task", "--arms", "A", "B", "--reps", "1"]
    run_matched.main()
