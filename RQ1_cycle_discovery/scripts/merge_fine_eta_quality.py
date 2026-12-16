# -*- coding: utf-8 -*-
"""Per-(eta, tau_m) mean quality over sampled cycles, mixing reused merged
scores (skip combos evaluated earlier) with new human+DeepSeek averages.
Emits fine_eta_quality.json used by the sensitivity figure."""
import json
import sys
from pathlib import Path

import numpy as np

WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
QX = WS / "RQ1_cycle_discovery" / "analysis" / "quality_cross"
Q1 = WS / "RQ1_cycle_discovery" / "analysis" / "quality"
sys.path.insert(0, str(WS / "RQ1_cycle_discovery" / "scripts"))
from dedupe_cross import canon_hash, load_records  # noqa: E402

DIMS = ["coherence", "io_feasibility", "handoff"]

merged_by_hash = {}
merged_all = json.load(open(QX / "merged_cross_scores.json", encoding="utf-8"))
for rec in load_records(Q1, "cycles_*.json") + load_records(QX, "cycles_*.json"):
    cid = rec["cycle_id"]
    if cid in merged_all:
        merged_by_hash.setdefault(canon_hash(rec), merged_all[cid]["avg"])

extra_human = {}
for n in ("scores_human_eta055.json", "scores_human_w1t15m5.json",
          "scores_human_w1sup.json", "scores_human_fineeta.json"):
    extra_human.update(json.load(open(QX / n, encoding="utf-8")))
extra_ds = {}
for n in ("scores_deepseek_eta055.json", "scores_deepseek_w1t15m5.json",
          "scores_deepseek_w1sup.json", "scores_deepseek_fineeta.json"):
    extra_ds.update(json.load(open(QX / n, encoding="utf-8")))


def score(rec):
    h = canon_hash(rec)
    if h in merged_by_hash:
        return merged_by_hash[h]
    if h in extra_ds:
        return [(extra_human[h][d] + extra_ds[h][d]) / 2 for d in DIMS]
    if h in extra_human:
        return [float(extra_human[h][d]) for d in DIMS]
    raise KeyError(h)


# new fine-eta cells
fine = json.load(open(QX / "sampling_summary_fineeta.json", encoding="utf-8"))
res = {}
for c in fine:
    eta, tm = c["eta"], c["tau_m"]
    key = f"{eta:.3f}/{tm:.2f}"
    cell = res.setdefault(key, {"eta": eta, "tau_m": tm, "scores": []})
    if c["sampled"]:
        p = QX / f"cycles_e{eta:.3f}tm{tm:.2f}_{c['scenario']}.json"
        for rec in json.load(open(p, encoding="utf-8"))["records"]:
            cell["scores"].append(float(np.mean(score(rec))))

# canonical cells: full-eval quality computed from their sampled records
# (was hardcoded; now derived so dataset fixes flow through automatically)
FIXED_SRC = {
    "0.540/0.30": (Q1, "cycles_C1_eta054_*.json"),
    "0.550/0.30": (QX, "cycles_W1T15_*.json"),
    "0.560/0.30": (Q1, "cycles_C2_eta056_*.json"),
    "0.550/0.50": (QX, "cycles_W1T15m5_*.json"),
    "0.560/0.50": (Q1, "cycles_C3_eta056_tm050_*.json"),
}
for key, (dirpath, pattern) in FIXED_SRC.items():
    vals = [float(np.mean(score(rec))) for rec in load_records(dirpath, pattern)]
    res.setdefault(key, {"eta": float(key.split("/")[0]),
                         "tau_m": float(key.split("/")[1]), "scores": []})["fixed"] = \
        round(float(np.mean(vals)), 2)
    print(f"[fixed] {key} <- mean of {len(vals)} records = "
          f"{res[key]['fixed']}")

out = {}
for key, cell in sorted(res.items()):
    if "fixed" in cell:
        q, n, src = cell["fixed"], None, "full-eval"
    elif cell["scores"]:
        q = round(float(np.mean(cell["scores"])), 2)
        n, src = len(cell["scores"]), "sampled"
    else:
        q, n, src = None, 0, "-"
    out[key] = {"eta": cell["eta"], "tau_m": cell["tau_m"], "quality": q,
                "n": n, "src": src}
    print(f"{key}: quality={q} (n={n}, {src})")

(QX / "fine_eta_quality.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("saved ->", QX / "fine_eta_quality.json")
