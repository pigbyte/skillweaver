# -*- coding: utf-8 -*-
"""Diagnose why skillhub_s1/s4 collapse between eta=0.55 and 0.56 (W1 weights).

Build UDG with eta=0 (keep every edge passing t>=tau_t, c>=rho) and histogram
Phi = 0.35t+0.35c+0.30s. Show: edge count in [0.55,0.56) vs >=0.56, and the
mean (t,c,s) of edges that die at 0.56 vs survive.
"""
import pickle
import sys
from pathlib import Path

import numpy as np

REPO = Path(r"D:\论文\2skillweaver\rebuttle_WWW\core")
WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
sys.path.insert(0, str(REPO))
from modules.multi_skill_pathfinder import UDGBuilder  # noqa: E402

for key in ["skillhub_s1", "skillhub_s2", "skillhub_s3", "skillhub_s4",
            "clawhub_s1", "clawhub_s4"]:
    nm = pickle.load(open(WS / "RQ1_cycle_discovery" / "parsed" / f"{key}.pkl", "rb"))
    udg = UDGBuilder(tau_m=0.3, tau_t=0.3, rho=0.3, eta=0.0)  # eta=0 -> keep all gated edges
    udg.skill_nodes = nm
    udg.build_skill_subgraphs()
    udg.match_all_skill_pairs()
    rows = [(e.type_compatibility, e.input_completeness, max(0.0, e.semantic_similarity),
             e.affinity_score) for e in udg.global_edges.values()]
    a = np.array(rows)  # t, c, s, phi
    phi = a[:, 3]
    die = (phi >= 0.55) & (phi < 0.56)
    sur = phi >= 0.56
    lo = (phi >= 0.54) & (phi < 0.55)
    print(f"\n[{key}] nodes={len(udg.global_action_nodes)} gated_edges={len(phi)}")
    print(f"  Phi>=0.54: {(phi>=0.54).sum():>5} | [0.54,0.55): {lo.sum():>5} | "
          f"[0.55,0.56): {die.sum():>5} | >=0.56: {sur.sum():>5}")
    if die.sum():
        d = a[die]
        print(f"  dying-band  mean t={d[:,0].mean():.2f} c={d[:,1].mean():.2f} s={d[:,2].mean():.2f}")
    if sur.sum():
        sv = a[sur]
        print(f"  surviving   mean t={sv[:,0].mean():.2f} c={sv[:,1].mean():.2f} s={sv[:,2].mean():.2f}")
    # contribution decomposition: which signal carries the band
    if die.sum():
        d = a[die]
        print(f"  dying band: mean Phi parts = 0.35*t + 0.35*c + 0.30*s = "
              f"{0.35*d[:,0].mean():.3f} + {0.35*d[:,1].mean():.3f} + {0.30*d[:,2].mean():.3f}")
