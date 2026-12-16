# -*- coding: utf-8 -*-
"""Human scores for the 59 unique W1T15m5 cycles (eta=0.55, tau_m=0.5).
Strict protocol, keyed by hash. DeepSeek judge pending (Bailian arrears).
"""
import json
from pathlib import Path

WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
QX = WS / "RQ1_cycle_discovery" / "analysis" / "quality_cross"

S = {
    # ---- clawhub_s1 ----
    "e467d509e6c8": (2, 2, 1), "2f46a5fb588e": (2, 1, 1),
    "538e33aa408b": (2, 1, 1), "3e9aa7d51250": (2, 1, 1),
    "682775b0c846": (2, 1, 1),
    # ---- clawhub_s2 ----
    "8475d235aa0a": (2, 2, 1), "79220ec650b9": (2, 1, 1),
    "a7d451a7381b": (1, 1, 1), "5010d1c181b0": (2, 2, 1),
    "c2717002a970": (3, 2, 2), "9aaff4179c69": (2, 1, 1),
    "adf7030b1445": (2, 2, 1), "6fd460a09c9f": (2, 2, 1),
    # ---- clawhub_s3 ----
    "e6b1e51ba5a9": (3, 2, 2), "6468d11c7e2c": (2, 2, 1),
    "a1f1cbbc17c2": (2, 1, 1), "c00d29551cf9": (2, 1, 1),
    "fe36c3d3bce8": (3, 2, 2), "64639f28f893": (2, 1, 1),
    "afba0a7d98c7": (2, 2, 1), "0c7ef3852794": (3, 2, 2),
    # ---- clawhub_s4 ----
    "e3e8be8d6343": (2, 2, 1), "5e1bfe0917db": (2, 1, 1),
    "d4c683df1e5a": (2, 1, 1), "7b23942a182a": (2, 2, 1),
    "8f963b201a01": (2, 1, 1), "e58c48e49c0b": (2, 2, 1),
    # ---- skillhub_s1 ----
    "084d10922342": (2, 2, 1), "34b626038a43": (2, 2, 1),
    "1037e13badbf": (2, 1, 1), "1b6d1044ae0e": (2, 2, 1),
    "0bc7c4b2964f": (2, 2, 1), "716d09eec2a9": (2, 2, 1),
    "0c46005f1b66": (2, 2, 1), "168df0dc5f28": (2, 2, 1),
    # ---- skillhub_s2 ----
    "a7597796b2e1": (2, 2, 1), "b56edd872d97": (2, 2, 1),
    "a3cac7d00ea1": (2, 1, 1), "80ebac0f8a0f": (1, 1, 1),
    "7cc44a89ded6": (1, 1, 1), "300c4ea34224": (1, 1, 1),
    "7f83c93da222": (2, 2, 1), "99e9f9dc5441": (1, 1, 1),
    # ---- skillhub_s3 ----
    "d30a7d834787": (2, 1, 1), "5d36c49113df": (2, 1, 1),
    "0956b0abf7db": (2, 1, 1), "b4e123f3642f": (2, 1, 1),
    "1e521282f9b5": (2, 2, 1), "ac4ab5f13782": (2, 1, 1),
    "9fa339d90d55": (2, 1, 1), "d0752bec84e5": (2, 1, 1),
    # ---- skillhub_s4 ----
    "777506ba556b": (2, 1, 1), "23d97cce4654": (2, 1, 1),
    "830e3af0b761": (2, 1, 1), "4420db43aa56": (2, 1, 1),
    "34abed0044b3": (2, 1, 1), "a46a899e3e7d": (2, 1, 1),
    "5f235875fe59": (2, 1, 1), "fe31d9d654ce": (2, 1, 1),
}

scores = {h: {"coherence": c, "io_feasibility": i, "handoff": hf}
          for h, (c, i, hf) in S.items()}
out = QX / "scores_human_w1t15m5.json"
out.write_text(json.dumps(scores, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"saved {len(scores)} human scores -> {out}")

mapping = json.load(open(QX / "dedupe_mapping_w1t15m5.json", encoding="utf-8"))
need = set(mapping["unique_new"].keys())
have = set(scores.keys())
print("sheet unique:", len(need), "| scored:", len(have),
      "| missing:", sorted(need - have), "| extra:", sorted(have - need))
