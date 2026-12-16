# -*- coding: utf-8 -*-
"""Aggregate sweep_results.jsonl into sensitivity tables + heatmap figure.

Keeps the LAST record per (key, eta, tau_t, tau_m, rho). Produces:
  exp/sensitivity_eta.csv   - kept cycles per scenario x eta (tau_t=0.3, tau_m=0.3)
  exp/sensitivity_tt_tm.csv - kept cycles per scenario x (tau_t, tau_m) at eta=0.56
  exp/sensitivity_heatmap.png
"""
import json
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
recs = {}
for line in (WS / "RQ1_cycle_discovery" / "params" / "sweep_results.jsonl").read_text(encoding="utf-8").splitlines():
    r = json.loads(line)
    key = r.get("key") or f"{r['source']}_{r['scenario'].split('-')[0]}"
    k = (key, r["eta"], r["tau_t"], r.get("tau_m", 0.3), r.get("rho", 0.3))
    recs[k] = r

KEYS = ["skillhub_s1", "skillhub_s2", "skillhub_s3", "skillhub_s4",
        "clawhub_s1", "clawhub_s2", "clawhub_s3", "clawhub_s4"]

# --- eta sensitivity (tau_t=0.3, tau_m=0.3, rho=0.3)
etas = sorted({k[1] for k in recs if k[2] == 0.3 and k[3] == 0.3})
lines = ["scenario," + ",".join(f"eta={e}" for e in etas)]
grid = np.zeros((len(KEYS), len(etas)))
for i, key in enumerate(KEYS):
    row = [key]
    for j, e in enumerate(etas):
        r = recs.get((key, e, 0.3, 0.3, 0.3))
        v = r["kept_cycles"] if r else -1
        if r and r["capped"]:
            v = r["kept_cycles"]  # lower bound, mark separately
        grid[i, j] = v
        row.append(str(v) + ("*" if r and r["capped"] else ""))
    lines.append(",".join(row))
(WS / "RQ1_cycle_discovery" / "params" / "sensitivity_eta.csv").write_text("\n".join(lines), encoding="utf-8")
print("\n".join(lines))
print("(* = enumeration hit 50k cap; value is a lower bound)")

# --- tau_t x tau_m sensitivity at eta=0.56
combos = sorted({(k[2], k[3]) for k in recs if k[1] == 0.56})
lines2 = ["scenario," + ",".join(f"tt={a}-tm={b}" for a, b in combos)]
grid2 = np.zeros((len(KEYS), len(combos)))
for i, key in enumerate(KEYS):
    row = [key]
    for j, (a, b) in enumerate(combos):
        r = recs.get((key, 0.56, a, b, 0.3))
        v = r["kept_cycles"] if r else -1
        grid2[i, j] = v
        row.append(str(v) + ("*" if r and r["capped"] else ""))
    lines2.append(",".join(row))
(WS / "RQ1_cycle_discovery" / "params" / "sensitivity_tt_tm.csv").write_text("\n".join(lines2), encoding="utf-8")
print()
print("\n".join(lines2))

# --- figure: two heatmaps
fig, axes = plt.subplots(1, 2, figsize=(13, 4.5))
disp = np.where(grid <= 0, np.nan, np.log10(grid))
disp_cap = np.zeros_like(grid, dtype=bool)
for i, key in enumerate(KEYS):
    for j, e in enumerate(etas):
        r = recs.get((key, e, 0.3, 0.3, 0.3))
        if r and r["capped"]:
            disp_cap[i, j] = True
            disp[i, j] = np.log10(50000)
im = axes[0].imshow(disp, aspect="auto", cmap="viridis")
axes[0].set_xticks(range(len(etas)), [f"{e:.2f}" for e in etas])
axes[0].set_yticks(range(len(KEYS)), KEYS)
axes[0].set_xlabel("dependency threshold eta (tau_t=0.30, tau_m=0.30)")
axes[0].set_title("Retained cycles vs eta (log scale, white = 0)")
for i in range(len(KEYS)):
    for j in range(len(etas)):
        r = recs.get((KEYS[i], etas[j], 0.3, 0.3, 0.3))
        if r is None:
            continue
        txt = f"{r['kept_cycles']}" + ("+" if r["capped"] else "")
        if r["kept_cycles"] == 0:
            axes[0].text(j, i, "0", ha="center", va="center", color="white", fontsize=7)
        else:
            axes[0].text(j, i, txt, ha="center", va="center",
                         color="w" if np.log10(max(r['kept_cycles'],1)) > 3.3 else "k", fontsize=6)
disp2 = np.where(grid2 <= 0, np.nan, np.log10(grid2))
im2 = axes[1].imshow(disp2, aspect="auto", cmap="viridis")
axes[1].set_xticks(range(len(combos)), [f"tt={a}\ntm={b}" for a, b in combos], fontsize=7)
axes[1].set_yticks(range(len(KEYS)), KEYS)
axes[1].set_xlabel("(tau_t, tau_m) at eta=0.56")
axes[1].set_title("Retained cycles vs tau_t / tau_m (log scale)")
for i in range(len(KEYS)):
    for j in range(len(combos)):
        v = grid2[i, j]
        if v > 0:
            axes[1].text(j, i, str(int(v)), ha="center", va="center",
                         color="w" if np.log10(v) > 3.3 else "k", fontsize=6)
        else:
            axes[1].text(j, i, "0", ha="center", va="center", color="white", fontsize=7)
fig.colorbar(im, ax=axes[0], label="log10(cycles)")
fig.colorbar(im2, ax=axes[1], label="log10(cycles)")
fig.tight_layout()
fig.savefig(WS / "RQ1_cycle_discovery" / "params" / "sensitivity_heatmap.png", dpi=150)
print("\nsaved exp/sensitivity_heatmap.png")
