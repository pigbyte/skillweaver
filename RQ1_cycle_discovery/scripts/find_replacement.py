# -*- coding: utf-8 -*-
"""找出 skillhub/s2-content-creation 中未入数据集的候选 skill。"""
import sys
import pickle

sys.path.insert(0, r"D:\论文\2skillweaver\rebuttle_WWW\core")
from pathlib import Path

WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
nm = pickle.load(open(WS / "RQ1_cycle_discovery" / "parsed" / "skillhub_s2.pkl", "rb"))

have = set()
for v in nm.values():
    rel = v.source_file.split("s2-content-creation")[1]
    have.add(rel.strip("\\/").split("\\")[0].split("/")[0])

d = WS / "datasets" / "skillhub" / "s2-content-creation"
allf = {p.name for p in d.iterdir() if p.is_dir()}
print("已在数据集 (%d):" % len(have))
for h in sorted(have):
    print("  ", h)
print("候选新 skill:", sorted(allf - have))
