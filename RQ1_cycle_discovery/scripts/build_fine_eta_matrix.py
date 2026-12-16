# -*- coding: utf-8 -*-
"""Assemble the fine-eta count matrix (9 etas x 2 tau_m) for the figure and
build the judging sheet for newly sampled cycles (dedup vs all judged pools)."""
import json
import sys
from pathlib import Path

WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
QX = WS / "RQ1_cycle_discovery" / "analysis" / "quality_cross"
Q1 = WS / "RQ1_cycle_discovery" / "analysis" / "quality"
sys.path.insert(0, str(WS / "RQ1_cycle_discovery" / "scripts"))
from dedupe_cross import canon_hash, load_records  # noqa: E402

KEYS = ["skillhub_s1", "skillhub_s2", "skillhub_s3", "skillhub_s4",
        "clawhub_s1", "clawhub_s2", "clawhub_s3", "clawhub_s4"]
ETAS = [0.540, 0.545, 0.550, 0.555, 0.560, 0.565, 0.570, 0.575, 0.580]
TAU_MS = [0.30, 0.50]

fine = json.load(open(QX / "sampling_summary_fineeta.json", encoding="utf-8"))
cells = {(c["eta"], c["tau_m"], c["scenario"]): c for c in fine}

# fill skipped combos from canonical summaries
for c in json.load(open(Q1 / "sampling_summary.json", encoding="utf-8")):
    if c["config"] == "C1_eta054":
        cells[(0.540, 0.30, c["scenario"])] = c
    elif c["config"] == "C2_eta056":
        cells[(0.560, 0.30, c["scenario"])] = c
    elif c["config"] == "C3_eta056_tm050":
        cells[(0.560, 0.50, c["scenario"])] = c
for c in json.load(open(QX / "sampling_summary_eta055.json", encoding="utf-8")):
    if c["config"] == "W1T15":
        cells[(0.550, 0.30, c["scenario"])] = c
for c in json.load(open(QX / "sampling_summary_w1t15m5.json", encoding="utf-8")):
    if c["config"] == "W1T15m5":
        cells[(0.550, 0.50, c["scenario"])] = c

print("eta      tm    " + " ".join(f"{k:>12s}" for k in KEYS) + "      total")
matrix = {}
for tm in TAU_MS:
    for eta in ETAS:
        row = []
        for k in KEYS:
            c = cells.get((eta, tm, k))
            row.append(c["kept_cycles"] if c else None)
        matrix[(eta, tm)] = row
        print(f"{eta:.3f}  {tm:.2f}  " +
              " ".join((f"{v:>12,}" if v is not None else f"{'--':>12s}")
                       for v in row) +
              f"  {sum(v for v in row if v is not None):>12,}")
json.dump({f"{eta:.3f}/{tm:.2f}": matrix[(eta, tm)]
           for eta in ETAS for tm in TAU_MS},
          open(QX / "fine_eta_matrix.json", "w", encoding="utf-8"), indent=1)

# ---- judging sheet for new fine-eta samples ----
def cyc_text(rec):
    parts = []
    for s in rec["steps"]:
        ins = ",".join(p["name"][:12] for p in s["inputs"])[:40]
        outs = ",".join(p["name"][:12] for p in s["outputs"])[:40]
        parts.append(f"{s['skill'][:10]}/[{ins}:]->[{outs}:]")
    return " | ".join(parts)

judged = set()
for rec in load_records(Q1, "cycles_*.json") + load_records(QX, "cycles_*.json"):
    cid = rec["cycle_id"]
    if cid.startswith("e0."):  # skip this batch itself
        continue
    judged.add(canon_hash(rec))

new_recs, seen = [], set()
for rec in load_records(QX, "cycles_e0.*_*.json"):
    h = canon_hash(rec)
    if h in judged or h in seen:
        continue
    seen.add(h)
    new_recs.append(rec)

with open(QX / "judging_sheet_fineeta.txt", "w", encoding="utf-8") as f:
    for rec in new_recs:
        f.write(f"### {rec['cycle_id']} {rec['scenario']} hop={rec['hop']}\n")
        f.write(cyc_text(rec) + "\n\n")
(QX / "dedupe_mapping_fineeta.json").write_text(json.dumps(
    {"unique_new": {canon_hash(r): r["cycle_id"] for r in new_recs}},
    ensure_ascii=False, indent=1), encoding="utf-8")
print(f"\nnew unique cycles to judge: {len(new_recs)} "
      f"(sheet: judging_sheet_fineeta.txt)")
