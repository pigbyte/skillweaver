# -*- coding: utf-8 -*-
"""数据集修复（删除重复 humanizer v1 + 补入 humanizer-zh-pro）后的记录级联更新。

步骤：
1. 从 Q1/QX 全部 cycles_*.json 剔除经过 skill_humanizer_2807e58f 的假环记录；
2. 从各评分文件剔除对应条目（Q1 按 cycle_id，QX 按 canon hash）；
3. 更新各采样汇总的 skillhub_s2 kept/edges/sampled；
4. 更新 fine_eta_matrix.json 的 sh_s2 列与合计；
5. 后续由 merge_*.py 重算各聚合（单独执行）。
"""
import json
import sys
from pathlib import Path

WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
Q1 = WS / "RQ1_cycle_discovery" / "analysis" / "quality"
QX = WS / "RQ1_cycle_discovery" / "analysis" / "quality_cross"
sys.path.insert(0, str(WS / "RQ1_cycle_discovery" / "scripts"))
from dedupe_cross import canon_hash  # noqa: E402

V1 = "skill_humanizer_2807e58f"

# ---------- 1. 扫描并剔除假环记录 ----------
removed_hashes, removed_cids = set(), set()
removed_per_cfg = {}
for base in (Q1, QX):
    for f in sorted(base.glob("cycles_*.json")):
        data = json.load(open(f, encoding="utf-8"))
        recs = data.get("records")
        if not recs:
            continue
        keep = []
        n_bad = 0
        for r in recs:
            if any(V1 in (s.get("action") or "") for s in (r.get("steps") or [])):
                n_bad += 1
                removed_hashes.add(canon_hash(r))
                removed_cids.add(r["cycle_id"])
                removed_per_cfg[r["config"]] = removed_per_cfg.get(r["config"], 0) + 1
            else:
                keep.append(r)
        if n_bad:
            data["records"] = keep
            json.dump(data, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            print(f"  {f.name}: -{n_bad} -> {len(keep)}")

print(f"\nremoved hashes={len(removed_hashes)} cids={len(removed_cids)}")
print("removed per config:", json.dumps(removed_per_cfg, indent=1))

# ---------- 2. 评分文件清理 ----------
def drop_keys(path, keys):
    d = json.load(open(path, encoding="utf-8"))
    n0 = len(d)
    d = {k: v for k, v in d.items() if k not in keys}
    if len(d) != n0:
        json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return n0 - len(d)

for f in ["scores_merged.json", "scores_human.json",
          "scores_deepseek_C1_eta054.json", "scores_deepseek_C2_eta056.json",
          "scores_deepseek_C3_eta056_tm050.json"]:
    print(f"Q1/{f}: -{drop_keys(Q1 / f, removed_cids)}")
for f in QX.glob("scores_*.json"):
    if f.name == "merged_cross_scores.json":
        continue
    print(f"QX/{f.name}: -{drop_keys(f, removed_hashes)}")
print(f"QX/merged_cross_scores.json: -{drop_keys(QX / 'merged_cross_scores.json', removed_cids)}")

# ---------- 3. 采样汇总更新（skillhub_s2） ----------
NEW_COUNTS = {  # (config) -> (kept, edges)
    "C1_eta054": (7594, 481),
    "C2_eta056": (107, 103),
    "C3_eta056_tm050": (107, 103),
    "W1T15": (5884, 466),
    "W1T15m5": (5884, 466),
    "W2T1": (5734, 461),
    "W2T15": (5586, 460),
    "W2T2": (5586, 460),
    "W2T3": (5586, 460),
}
FINE_NEW = {"0.540": 7594, "0.545": 6033, "0.550": 5884, "0.555": 5734,
            "0.560": 107, "0.565": 22, "0.570": 6, "0.575": 6, "0.580": 6}

def upd_summary(path, use_fine=False):
    s = json.load(open(path, encoding="utf-8"))
    for c in s:
        if c.get("scenario") != "skillhub_s2":
            continue
        if use_fine:
            c["kept_cycles"] = FINE_NEW[f"{c['eta']:.3f}"]
            cfg = f"e{c['eta']:.3f}tm{c['tau_m']:.2f}"
        elif c["config"] in NEW_COUNTS:
            c["kept_cycles"], c["edges"] = NEW_COUNTS[c["config"]]
            cfg = c["config"]
        else:
            continue
        c["sampled"] = max(0, c["sampled"] - removed_per_cfg.get(cfg, 0))
    json.dump(s, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"updated {path.name}")

upd_summary(Q1 / "sampling_summary.json")
upd_summary(QX / "sampling_summary_eta055.json")
upd_summary(QX / "sampling_summary_cross.json")
upd_summary(QX / "sampling_summary_w1t15m5.json")
upd_summary(QX / "sampling_summary_fineeta.json", use_fine=True)

# ---------- 4. fine_eta_matrix 更新 ----------
mpath = QX / "fine_eta_matrix.json"
m = json.load(open(mpath, encoding="utf-8"))
for key, counts in m.items():
    eta = key.split("/")[0]
    counts[1] = FINE_NEW[eta]
json.dump(m, open(mpath, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("updated fine_eta_matrix.json")
print("\ndone. 下一步: 依次重跑 merge_cross / merge_final_table / merge_final_eta056 / merge_w1t15m5 / merge_fine_eta_quality")
