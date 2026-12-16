# -*- coding: utf-8 -*-
"""RQ1 sensitivity figure, publication style.
Single-hue monochrome-blue scheme (ColorBrewer Blues): shade encodes market
(darker = SkillHub), line style encodes tau_m (solid = 0.30, dashed = 0.50);
redundant marker encoding keeps the figure grayscale-legible.
IEEE two-column width (7.16 in), Times/STIX serif, despined, vector PDF.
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
    "font.size": 8.5,
    "axes.labelsize": 9,
    "axes.linewidth": 0.6,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "xtick.major.size": 2.5,
    "ytick.major.size": 2.5,
    "legend.fontsize": 7.5,
    "legend.frameon": False,
    "figure.dpi": 300,
})

# ColorBrewer Blues (single hue)
B_DARK, B_MED, B_LIGHT, B_XLIGHT = "#08306B", "#2171B5", "#6BAED6", "#9ECAE1"

eta = [0.540, 0.545, 0.550, 0.555, 0.560, 0.565, 0.570, 0.575, 0.580]
xtl = ["0.540", "0.545", "0.550", "0.555", "0.560", "0.565", "0.570",
       "0.575", "0.580"]

sh_tm30 = [1_093_991, 1_084_485, 807_007, 1_084_821, 137, 34, 7, 7, 7]
ch_tm30 = [5_059, 4_131, 3_457, 2_879, 1_515, 330, 94, 21, 12]
sh_tm50 = [27_852, 26_086, 25_937, 25_753, 109, 22, 6, 6, 6]
ch_tm50 = [3_136, 2_127, 1_743, 1_314, 671, 172, 67, 21, 12]

q_tm30 = [1.84, 1.75, 1.87, 1.77, 2.01, 1.97, 1.92, 1.97, 1.91]
q_tm50 = [1.83, 1.75, 1.85, 1.84, 2.10, 2.09, 2.06, 1.93, 1.96]

fig, (ax1, ax2) = plt.subplots(
    1, 2, figsize=(7.16, 2.55), layout="constrained")

for ax in (ax1, ax2):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.tick_params(axis="x", rotation=35)

# ---------- panel (a): shade = market, dash = tau_m ----------
ax1.plot(eta, sh_tm30, "-o", color=B_DARK, ms=3.5, lw=1.1,
         label="SkillHub, $\\tau_m$=0.30")
ax1.plot(eta, ch_tm30, "-o", color=B_MED, ms=3.5, lw=1.1,
         label="ClawHub, $\\tau_m$=0.30")
ax1.plot(eta, sh_tm50, "--s", color=B_LIGHT, ms=3, lw=1.0, mfc="white",
         label="SkillHub, $\\tau_m$=0.50")
ax1.plot(eta, ch_tm50, "--s", color=B_XLIGHT, ms=3, lw=1.0, mfc="white",
         label="ClawHub, $\\tau_m$=0.50")
ax1.set_yscale("log")
ax1.set_xlabel("Edge affinity threshold $\\eta$")
ax1.set_ylabel("Retained cycles (log scale)")
ax1.set_xticks(eta)
ax1.set_xticklabels(xtl)
ax1.set_xlim(0.538, 0.582)
ax1.set_ylim(1, 6e6)
ax1.text(0.5478, 2.6e6, "$\\geq$2M (capped)", fontsize=7, color=B_DARK,
         style="italic", ha="center")
ax1.legend(loc="lower left", handlelength=2.2, borderaxespad=0.1)
ax1.text(0.03, 0.95, "(a)", transform=ax1.transAxes, fontsize=10,
         fontweight="bold", va="top")

# ---------- panel (b) ----------
l1, = ax2.plot(eta, q_tm30, "-o", color=B_DARK, ms=3.5, lw=1.1,
               label="$\\tau_m$=0.30")
l2, = ax2.plot(eta, q_tm50, "--s", color=B_LIGHT, ms=3, lw=1.0, mfc="white",
               label="$\\tau_m$=0.50")
ax2.axvline(0.560, color="0.45", ls="-.", lw=0.7)
ax2.text(0.561, 1.68, "$\\eta$=0.56", fontsize=7.5, color="0.30", rotation=90,
         va="bottom", ha="left")
ax2.set_xlabel("Edge affinity threshold $\\eta$")
ax2.set_ylabel("Mean quality (1--5)")
ax2.set_xticks(eta)
ax2.set_xticklabels(xtl)
ax2.set_xlim(0.538, 0.582)
ax2.set_ylim(1.62, 2.34)
ax2.yaxis.set_major_locator(plt.MultipleLocator(0.1))
ax2.legend(loc="lower right", handles=[l1, l2], handlelength=2.2)
ax2.text(0.03, 0.95, "(b)", transform=ax2.transAxes, fontsize=10,
         fontweight="bold", va="top")

out = QX / "rq1_sensitivity"
fig.savefig(out.with_suffix(".pdf"))
fig.savefig(out.with_suffix(".png"), dpi=300)  # preview only, removed after check
print("saved ->", out.with_suffix(".pdf"))
