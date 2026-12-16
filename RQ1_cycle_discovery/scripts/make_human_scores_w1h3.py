# -*- coding: utf-8 -*-
"""Human scores for the 54 unique W1H3 cycles (eta=0.55, tau_m=0.5, hop=3).
Strict protocol, keyed by hash. DeepSeek judge pending (Bailian arrears).
"""
import json
from pathlib import Path

WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
QX = WS / "RQ1_cycle_discovery" / "analysis" / "quality_cross"

S = {
    # ---- clawhub_s1 ----
    "7ba418112bcb": (2, 2, 1), "7ca69623c0be": (2, 1, 1),
    "1233d5b0d833": (2, 1, 1), "2bf7dc185ca7": (1, 1, 1),
    "76928dc79074": (1, 1, 1), "568ff4a90819": (2, 1, 1),
    # ---- clawhub_s2 ----
    "c92ca4b5cf8e": (2, 2, 1), "e36c4dc277d6": (2, 2, 1),
    "cb460501c924": (2, 2, 1), "7de19cf5b3f8": (2, 1, 1),
    "e3772816cb6c": (1, 1, 1), "403594719e2b": (2, 1, 1),
    "b62ada39034f": (1, 1, 1), "9b10aa5d61ae": (1, 1, 1),
    # ---- clawhub_s3 ----
    "b0873c7ca48a": (3, 2, 2), "112ff2202b4f": (3, 2, 2),
    "eb956e23954d": (3, 2, 2), "6aed65ac5da4": (2, 2, 1),
    "456998853ea5": (2, 1, 1), "969bd69eb053": (2, 2, 1),
    "3f44ca245c27": (3, 2, 2),
    # ---- clawhub_s4 ----
    "27f101aac236": (2, 2, 1), "7c3763c0f556": (2, 1, 1),
    "e87eaf483c14": (2, 2, 1), "4aec52f42459": (2, 1, 1),
    "8dd867196260": (2, 2, 1),
    # ---- skillhub_s1 ----
    "249453ec51b4": (2, 2, 1), "7418f57dba8f": (2, 2, 1),
    "ab3415961af3": (2, 2, 1), "c67377cb3210": (2, 1, 1),
    "e625ccd70442": (1, 1, 1), "7827e60d2c0f": (2, 1, 1),
    "bc24a5afe90d": (2, 1, 1), "5fb00b36b4df": (2, 1, 1),
    # ---- skillhub_s2 ----
    "7cce9229abb8": (1, 1, 1), "fc4c79f59f63": (2, 1, 1),
    "67158c4ee271": (1, 1, 1), "4ccb50e4d3f4": (1, 1, 1),
    "be660a879345": (2, 2, 1), "d0a84147d053": (2, 2, 1),
    "795b17976368": (2, 2, 1), "4470cba2e9b2": (2, 1, 1),
    # ---- skillhub_s3 ----
    "c164759a3d1a": (2, 1, 1), "9a08f4cb299e": (1, 1, 1),
    "1a56d14bf18f": (1, 1, 1), "a44e08659d75": (2, 1, 1),
    "34aa7974d186": (2, 1, 1), "43c3274ac474": (2, 1, 1),
    # ---- skillhub_s4 ----
    "ebea28a23f9c": (1, 1, 1), "77fbe5872631": (2, 1, 1),
    "8c8aa390138e": (2, 1, 1), "182abc954a22": (2, 1, 1),
    "22969480d3c3": (1, 1, 1), "4fed3caa2fa5": (2, 1, 1),
}

scores = {h: {"coherence": c, "io_feasibility": i, "handoff": hf}
          for h, (c, i, hf) in S.items()}
out = QX / "scores_human_w1h3.json"
out.write_text(json.dumps(scores, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"saved {len(scores)} human scores -> {out}")

mapping = json.load(open(QX / "dedupe_mapping_w1h3.json", encoding="utf-8"))
need = set(mapping["unique_new"].keys())
have = set(scores.keys())
print("sheet unique:", len(need), "| scored:", len(have),
      "| missing:", sorted(need - have), "| extra:", sorted(have - need))
