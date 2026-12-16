# -*- coding: utf-8 -*-
"""Human scores for the 118 unique eta=0.55 cycles (DeepSeek judge pending:
 Bailian account in arrears on 2026-10-02). Same strict protocol, keyed by hash.
"""
import json
from pathlib import Path

WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
QX = WS / "RQ1_cycle_discovery" / "analysis" / "quality_cross"

S = {
    # ---- W1T15 (default weights, eta=0.55) ----
    "208fff97b0b6": (2, 2, 2), "2e023a49cf66": (2, 2, 1), "53d884f52c49": (2, 2, 1),
    "8f62381d2afe": (2, 2, 2), "953d318833ae": (2, 2, 1), "f13731c2bc4a": (2, 2, 1),
    "970f4903a67c": (2, 2, 1), "c48d064561de": (2, 2, 1),
    "93cef56ebd51": (1, 1, 1), "0d9926b0c0bd": (2, 1, 1), "06b018af47ce": (1, 1, 1),
    "48bad5046f25": (1, 1, 1), "e76287f20d51": (2, 2, 1), "8cde054dee09": (2, 1, 1),
    "3e3482f3087c": (1, 1, 1),
    "4af04b3b6fa3": (3, 2, 2), "23f7d2b12afb": (3, 2, 2), "7d90fe50a829": (2, 2, 1),
    "359446fb264c": (2, 2, 1), "432e20b0c07b": (1, 1, 1), "3c32dd2e19e5": (3, 2, 2),
    "34241abeb8d2": (3, 2, 2), "f507f52e88dc": (3, 2, 2),
    "b438104a58ff": (3, 2, 2), "e7d5a5216c5c": (2, 2, 1), "f5e4910698df": (2, 2, 2),
    "91d98c855ac7": (3, 2, 2), "30682298fa5d": (2, 2, 1), "969cb643f342": (2, 2, 2),
    "e8fab5b98e86": (2, 2, 1), "67a1fd2214aa": (2, 2, 1),
    "edaaf950342f": (2, 2, 1), "50e3ab80f880": (2, 2, 1), "8979365fa1b8": (2, 2, 1),
    "027630702d3f": (2, 2, 1), "33f5661bdd68": (2, 2, 1), "d8c20f82d7e6": (2, 2, 1),
    "9c12b9a871b3": (2, 2, 1), "43ba22cb38b2": (2, 2, 1),
    "04e56fcae2c1": (1, 1, 1), "490b9aa29697": (1, 1, 1), "1693d561adca": (2, 1, 1),
    "fb77b36c9dc0": (1, 1, 1), "a15432cd1fff": (1, 1, 1), "27dc15ad2c87": (1, 1, 1),
    "b25243a0c856": (1, 1, 1), "e0f898c2671e": (1, 1, 1),
    "6f42b8bb5817": (2, 2, 1), "1de0bd42d52e": (2, 2, 1), "2f2544c202ae": (2, 2, 1),
    "f1d7f30b2057": (2, 2, 1), "22ec19316879": (1, 1, 1), "58c459779748": (2, 2, 1),
    "0cdd9646fb9f": (1, 1, 1), "3543dd9cfa2e": (2, 2, 1),
    "78d0b8009271": (2, 1, 2), "04684229b836": (2, 2, 2), "990599816705": (2, 1, 2),
    "743fccfe5f5d": (1, 1, 1), "493a10222322": (2, 1, 1), "bb82a70de44e": (2, 1, 2),
    "1fa499ff776a": (1, 1, 1), "2bcd4ff7791a": (2, 1, 2),
    # ---- W2T15 (type-heavy, eta=0.55) ----
    "006fcd4e98e0": (2, 2, 1), "a0a6c079469b": (2, 2, 2), "f5e1e5c36042": (2, 2, 1),
    "7dbe41b0ef68": (2, 2, 1), "6e633de8d9ae": (2, 2, 1), "1cf8bd6c2e54": (2, 2, 1),
    "61e0b4c7cc05": (2, 2, 1),
    "92f795d1af09": (2, 1, 1), "920818969b2d": (1, 1, 1), "3f754eb624c8": (2, 1, 1),
    "9385a7b764f6": (1, 1, 1), "4ca8e586ac94": (1, 1, 1), "6c3805a80e40": (1, 1, 1),
    "2547f78e7e4e": (1, 1, 1),
    "d4d7f1386b02": (2, 2, 1), "aa65141b2f97": (3, 2, 2), "d3380cde8e15": (3, 2, 2),
    "a6ddedeae757": (2, 2, 1), "71417790bc4c": (2, 2, 1), "4f5b757adf2a": (2, 1, 1),
    "ac1940fc4610": (2, 2, 1),
    "a2f602fb8a27": (2, 2, 1), "71011247caa8": (2, 2, 2),
    "82f9679946fd": (2, 2, 1), "7127d4b22cc3": (2, 2, 1), "5fbcff87cba9": (2, 2, 1),
    "a1b9004d9b86": (2, 2, 1), "4a424c04d727": (2, 2, 1), "14e4189d3591": (2, 2, 1),
    "000b3afe2c88": (2, 2, 1), "63d598be9b5e": (2, 2, 1),
    "b7e28f302214": (1, 1, 1), "faf2016d7d0c": (1, 1, 1), "4aee2997773e": (1, 1, 1),
    "d948a74edfa3": (1, 1, 1), "2ca009248a1b": (1, 1, 1), "e91d757f84a9": (1, 1, 1),
    "4084c1ff8eaf": (1, 1, 1), "2c31c4bcee7c": (1, 1, 1),
    "d88d9eb33824": (2, 2, 1), "ccedd1857c5d": (2, 2, 1), "98f00817623f": (2, 2, 1),
    "361fce2189ae": (2, 2, 1), "3d30ddd12ae6": (2, 2, 1), "4888d2a3ec7e": (2, 2, 1),
    "c287ca375ab0": (2, 2, 1), "809fd9b0e31a": (2, 2, 1),
    "447a0e6dca13": (2, 1, 2), "9f043851433e": (1, 1, 1), "f575e2e4d556": (1, 1, 1),
    "5e25510b872d": (1, 1, 1), "a26b14937c6c": (2, 1, 2), "8cd63169384e": (2, 1, 2),
    "6931dd7734ef": (2, 1, 2), "5ec4b095a0d1": (2, 1, 1),
}

scores = {h: {"coherence": c, "io_feasibility": i, "handoff": hf}
          for h, (c, i, hf) in S.items()}
out = QX / "scores_human_eta055.json"
out.write_text(json.dumps(scores, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"saved {len(scores)} human scores -> {out}")

mapping = json.load(open(QX / "dedupe_mapping_eta055.json", encoding="utf-8"))
need = set(mapping["unique_new"].keys())
have = set(scores.keys())
print("sheet unique:", len(need), "| scored:", len(have),
      "| missing:", sorted(need - have), "| extra:", sorted(have - need))
