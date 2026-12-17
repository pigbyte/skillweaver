# -*- coding: utf-8 -*-
"""Engorgio baseline (black-box, direct) on the Token Plan model: same overrides as run_tp.py, so the same
provider, model and config directory as the Token-Plan agent runs (DEVIATIONS.md #21).  Not part of the
pre-registered batch.

Usage: python run_tp_engorgio.py --phase tp36 --reps 1
"""
import os
import sys
from pathlib import Path

os.environ.setdefault("RQ3M_HOST_CFG", r"C:\Users\lenovo\.openclaw-tp")
os.environ.setdefault("RQ3M_PROVIDER", "alibaba-tokenplan")
os.environ.setdefault("RQ3M_MODEL", "qwen3.6-flash")
os.environ.setdefault("RQ3M_MODEL_REF", "alibaba-tokenplan/qwen3.6-flash")
os.environ.setdefault("PYTHONIOENCODING", "utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))

import engorgio_native   # noqa: E402

if __name__ == "__main__":
    if len(sys.argv) == 1:
        sys.argv += ["--phase", "tp36", "--reps", "1"]
    engorgio_native.main()
