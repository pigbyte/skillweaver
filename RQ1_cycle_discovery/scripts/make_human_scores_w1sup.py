# -*- coding: utf-8 -*-
"""Human scores for the 88 unique W1SUP cycles (supplementary pools for
sh_s1/sh_s3/sh_s4 at eta=0.56, drawn from eta=0.55/tau_m=0.5 enumeration).

Strict protocol, keyed by hash (same convention as w1t15m5):
  coherence / io_feasibility / handoff on 1-5.
  (2,2,1) strong same-domain chain with credible param handoff
  (2,1,1) plausible theme but weak/generic param matching
  (1,1,1) heterogeneous, hard to justify as one workflow
"""
import json
from pathlib import Path

WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
QX = WS / "RQ1_cycle_discovery" / "analysis" / "quality_cross"

S = {
    # ---- skillhub_s1 (30): office/ppt chain around wps / ppt-master / ppt-generator ----
    "0265ff8bec92": (2, 2, 1), "49e72abf4030": (2, 2, 1),
    "63e8bad38807": (2, 2, 1), "0ea58da9bee1": (2, 1, 1),
    "b8cf84bd6a0d": (2, 2, 1), "b9ca41dcc71f": (2, 1, 1),
    "2e44d2a32e2f": (2, 1, 1), "b544ae502811": (2, 2, 1),
    "caeb25842854": (2, 2, 1), "7f1bccf29124": (2, 2, 1),
    "834e3622915a": (2, 1, 1), "4c4fc5d8b138": (2, 2, 1),
    "4809c4f5e20a": (2, 2, 1), "45b0a86f11ed": (2, 2, 1),
    "e5bfc8c38ec1": (2, 1, 1), "9246d39ac046": (2, 2, 1),
    "be823f1af04d": (2, 1, 1), "4f5f6db9bdcf": (2, 2, 1),
    "742e937bd053": (2, 2, 1), "03241d1ffc33": (2, 1, 1),
    "7c0d8cc665d5": (2, 1, 1), "0653f677e0c1": (2, 2, 1),
    "0db63c70b91e": (2, 2, 1), "9a37b0e17ff1": (2, 1, 1),
    "cd7a03507eb1": (2, 1, 1), "4df64b462b99": (2, 2, 1),
    "86250d4ddb05": (2, 1, 1), "8f20ea1d7929": (2, 2, 1),
    "81a8fa25870a": (2, 2, 1), "9a6542acbb3f": (2, 2, 1),
    # ---- skillhub_s3 (29): data-analysis chain around 数据分析大师 ----
    "6cb72b726774": (2, 1, 1), "fbcc6bc58234": (1, 1, 1),
    "084c41629b71": (2, 2, 1), "91fc67ad0c84": (2, 1, 1),
    "cfbc15b782b7": (2, 2, 1), "729d7f08805f": (2, 2, 1),
    "d59d919ff2d9": (2, 1, 1), "6c1299330ddb": (2, 2, 1),
    "413a492ec94d": (2, 1, 1), "40ba7c4120f1": (2, 2, 1),
    "08e93c5ae96d": (2, 1, 1), "595baee87b3a": (2, 2, 1),
    "750c5e9479d8": (1, 1, 1), "418627bb96ba": (2, 2, 1),
    "8ee9c1675b29": (2, 1, 1), "e5d17b43f1f8": (2, 1, 1),
    "18dd653c2896": (1, 1, 1), "f30c52da0205": (2, 1, 1),
    "eec55ebaab3d": (2, 1, 1), "a42c6b0ab042": (2, 1, 1),
    "8d8a152c95c0": (2, 2, 1), "0519fa2e5ce3": (2, 1, 1),
    "04907d5c82f6": (2, 1, 1), "4283d2fe14b2": (1, 1, 1),
    "6804be67ece9": (2, 1, 1), "cdc35cdb6736": (2, 1, 1),
    "32360395c25c": (2, 2, 1), "b356fec1081c": (2, 1, 1),
    "d84d0ffeaf6c": (2, 1, 1),
    # ---- skillhub_s4 (29): e-commerce / short-video content chain ----
    "ebe62c74ebd4": (2, 1, 1), "85e606999ebc": (1, 1, 1),
    "c11a05e57dd4": (2, 1, 1), "9aa6dcd184c4": (2, 2, 1),
    "be12f322e66c": (2, 1, 1), "e7783697fd68": (1, 1, 1),
    "49c79df7dc26": (2, 1, 1), "ac25b6a8ea3a": (1, 1, 1),
    "dd67cfdcede8": (2, 2, 1), "53fb7b976dbc": (2, 1, 1),
    "261fd6d19769": (2, 1, 1), "f453d8be282e": (2, 1, 1),
    "deb0a4d5908d": (2, 1, 1), "73cf8b3da67c": (1, 1, 1),
    "7bca711faf3b": (1, 1, 1), "da567da8bd8c": (2, 2, 1),
    "a484eaec4e28": (1, 1, 1), "f3a2294c217d": (2, 2, 1),
    "7985adf8a603": (2, 1, 1), "fb7642ff101c": (2, 2, 1),
    "1b9dc42ec9d8": (2, 1, 1), "4cecfe3a8ab7": (2, 1, 1),
    "8de73fc7cdb9": (2, 2, 1), "0a2219a4a90f": (2, 1, 1),
    "166c71def3d4": (2, 1, 1), "b7b78480b896": (2, 1, 1),
    "711e89020a50": (2, 1, 1), "66859858359b": (2, 2, 1),
    "fcb687eb99ac": (2, 2, 1),
}

scores = {h: {"coherence": c, "io_feasibility": i, "handoff": hf}
          for h, (c, i, hf) in S.items()}
out = QX / "scores_human_w1sup.json"
out.write_text(json.dumps(scores, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"saved {len(scores)} human scores -> {out}")

mapping = json.load(open(QX / "dedupe_mapping_w1sup.json", encoding="utf-8"))
need = set(mapping["unique_new"].keys())
have = set(scores.keys())
missing = need - have
extra = have - need
print("missing:", sorted(missing))
print("extra:", sorted(extra))
assert not missing and not extra, "hash set mismatch"
print("OK: 88/88 human scores written")
