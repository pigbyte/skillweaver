# -*- coding: utf-8 -*-
"""Compute Avg Hop / Avg Skills per scenario over the final retained-cycle
samples (C2 native + W1SUP supplement where applicable)."""
import glob
import json
import statistics
from pathlib import Path

ANA = Path(r"D:\论文\2skillweaver\rebuttle_WWW\exp\RQ1\analysis")


def load(pat):
    out = []
    for f in glob.glob(str(pat)):
        d = json.load(open(f, encoding="utf-8"))
        out += d["records"] if isinstance(d, dict) and "records" in d else d
    return out


for scen in ["skillhub_s1", "skillhub_s2", "skillhub_s3", "skillhub_s4",
             "clawhub_s1", "clawhub_s2", "clawhub_s3", "clawhub_s4"]:
    recs = load(ANA / "quality" / f"cycles_C2_eta056_{scen}.json")
    if scen in ("skillhub_s1", "skillhub_s3", "skillhub_s4"):
        recs += load(ANA / "quality_cross" / f"cycles_W1SUP_{scen}.json")
    hops = [r.get("hop_count") or r.get("hop") for r in recs]
    us = [len(set(r["skills"])) for r in recs]
    print(f"{scen}: n={len(recs)} avg_hop={statistics.mean(hops):.1f} "
          f"avg_skills={statistics.mean(us):.1f} "
          f"hop_dist={ {h: hops.count(h) for h in sorted(set(hops))} }")
