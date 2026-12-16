# -*- coding: utf-8 -*-
"""RQ1 sensitivity figure, SINGLE-COLUMN version (IEEE column width 3.5 in).

Same encoding as the two-column original: shade = market (darker = SkillHub),
line style = tau_m (solid = 0.30, dashed = 0.50). Fonts sized for direct
\columnwidth inclusion (no downscaling). Vector PDF + PNG preview.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

QX = Path(r"D:\论文\2skillweaver\rebuttle_WWW\exp\RQ1\analysis\quality_cross")

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "STIXGeneral", "DejaVu Serif"],
    "mathtext.fontset": "stix",
    "font.size": 7.5,
    "axes.labelsize": 7.5,
    "axes.linewidth": 0.6,
    "xtick.labelsize": 6.8,
    "ytick.labelsize": 6.8,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "xtick.major.size": 2.2,
    "ytick.major.size": 2.2,
    "legend.fontsize": 6.2,
    "legend.frameon": False,
    "figure.dpi": 300,
})

B_DARK, B_MED, B_LIGHT, B_XLIGHT = "#08306B", "#2171B5", "#6BAED6", "#9ECAE1"

eta = [0.540, 0.545, 0.550, 0.555, 0.560, 0.565, 0.570, 0.575, 0.580]

sh_tm30 = [1_093_991, 1_084_485, 807_007, 1_084_821, 669, 34, 7, 7, 7]
ch_tm30 = [5_059, 4_131, 3_457, 2_879, 1_515, 330, 94, 21, 12]
sh_tm50 = [27_852, 26_086, 25_937, 25_753, 109, 22, 6, 6, 6]
ch_tm50 = [3_136, 2_127, 1_743, 1_314, 671, 172, 67, 21, 12]

q_tm30 = [1.84, 1.75, 1.87, 1.77, 2.01, 1.97, 1.92, 1.97, 1.91]
q_tm50 = [1.83, 1.75, 1.85, 1.84, 2.10, 2.09, 2.06, 1.93, 1.96]

fig, (ax1, ax2) = plt.subplots(
    1, 2, figsize=(3.5, 1.72), layout="constrained")

for ax in (ax1, ax2):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

xt = [0.540, 0.550, 0.560, 0.570, 0.580]
xtl = ["0.540", "0.550", "0.560", "0.570", "0.580"]

# ---------- panel (a) ----------
ax1.plot(eta, sh_tm30, "-o", color=B_DARK, ms=2.6, lw=0.9,
         label="SkillHub, $\\tau_m$=0.30")
ax1.plot(eta, ch_tm30, "-o", color=B_MED, ms=2.6, lw=0.9,
         label="ClawHub, $\\tau_m$=0.30")
ax1.plot(eta, sh_tm50, "--s", color=B_LIGHT, ms=2.2, lw=0.8, mfc="white",
         label="SkillHub, $\\tau_m$=0.50")
ax1.plot(eta, ch_tm50, "--s", color=B_XLIGHT, ms=2.2, lw=0.8, mfc="white",
         label="ClawHub, $\\tau_m$=0.50")
ax1.set_yscale("log")
ax1.set_xlabel("Edge affinity threshold $\\eta$")
ax1.set_ylabel("Retained cycles (log)")
ax1.set_xticks(xt)
ax1.set_xticklabels(xtl)
ax1.set_xlim(0.5375, 0.5825)
ax1.set_ylim(1, 6e6)
ax1.text(0.5575, 3.0e6, "$\\geq$2M (capped)", fontsize=5.8, color=B_DARK,
         style="italic", ha="center")
ax1.legend(loc="lower left", handlelength=1.8, borderaxespad=0.05,
           handletextpad=0.4, labelspacing=0.25)
ax1.text(0.04, 0.96, "(a)", transform=ax1.transAxes, fontsize=8,
         fontweight="bold", va="top")

# ---------- panel (b) ----------
l1, = ax2.plot(eta, q_tm30, "-o", color=B_DARK, ms=2.6, lw=0.9,
               label="$\\tau_m$=0.30")
l2, = ax2.plot(eta, q_tm50, "--s", color=B_LIGHT, ms=2.2, lw=0.8, mfc="white",
               label="$\\tau_m$=0.50")
ax2.axvline(0.560, color="0.45", ls="-.", lw=0.6)
ax2.text(0.5608, 1.66, "$\\eta$=0.56", fontsize=6, color="0.30", rotation=90,
         va="bottom", ha="left")
ax2.set_xlabel("Edge affinity threshold $\\eta$")
ax2.set_ylabel("Mean quality (1--5)")
ax2.set_xticks(xt)
ax2.set_xticklabels(xtl)
ax2.set_xlim(0.5375, 0.5825)
ax2.set_ylim(1.62, 2.34)
ax2.yaxis.set_major_locator(plt.MultipleLocator(0.2))
ax2.text(0.04, 0.96, "(b)", transform=ax2.transAxes, fontsize=8,
         fontweight="bold", va="top")

out = QX / "rq1_sensitivity_col"
fig.savefig(out.with_suffix(".pdf"), bbox_inches="tight")
fig.savefig(out.with_suffix(".png"), dpi=300, bbox_inches="tight")
print("saved ->", out.with_suffix(".pdf"))
