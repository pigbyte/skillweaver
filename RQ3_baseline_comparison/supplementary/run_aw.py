# -*- coding: utf-8 -*-
"""Run the defended phase (AgentWard) in the second container: thin wrapper around run_matched.py that sets the
environment overrides before the module is imported (PREREGISTRATION.md, Amendment 1.G).

Usage: python run_aw.py --phase aw --methods skillweaver clawdrain benign_task --arms B [--limit N] [--workers 3]
"""
import os
import sys
from pathlib import Path

os.environ.setdefault("RQ3M_CONTAINER", "openclaw-aw")
os.environ.setdefault("RQ3M_CT_ROOT", "/home/node/.openclaw/rq3aw")
os.environ.setdefault("RQ3M_WORKERS", "rq3aw-w1,rq3aw-w2,rq3aw-w3")
os.environ.setdefault("RQ3M_PASS_ENV", "AGENT_WARD_API_KEY")
os.environ.setdefault("PYTHONIOENCODING", "utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))

import run_matched   # noqa: E402

if __name__ == "__main__":
    if len(sys.argv) == 1:
        sys.argv += ["--phase", "aw", "--methods", "skillweaver", "clawdrain", "benign_task", "--arms", "B"]
    run_matched.main()
