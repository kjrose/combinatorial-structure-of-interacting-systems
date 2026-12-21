"""Figure for EXP-011.  python3 figures.py out"""
import sys, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
out = sys.argv[1]; TXT, TXT2, GRID, C1, C2, C3, GRAY = "#191919", "#666666", "#e6e6e6", "#257de0", "#f47230", "#00b894", "#9a9a9a"
plt.rcParams.update({"font.size": 10, "axes.edgecolor": GRID, "axes.labelcolor": TXT2, "xtick.color": TXT2, "ytick.color": TXT2,
                     "axes.spines.top": False, "axes.spines.right": False})
def finish(fig, title, note, name, top=0.88):
    fig.text(0.01, 0.985, title, fontsize=10.5, color=TXT, va="top"); fig.text(0.01, 0.01, note, fontsize=7.5, color=TXT2)
    fig.tight_layout(rect=(0, 0.03, 1, top)); fig.savefig(f"{out}/{name}", dpi=200)

X = pd.read_csv(f"{out}/X1_price_shares.csv").sort_values("price_share")
names = {"alpha": "Relative ascendency", "AMI": "AMI", "irreversibility": "Irreversibility (symmetrised)", "Td": "Domestic depth",
         "R2": "Two-step return R2", "Tg": "Global depth", "foreign_share": "Foreign share of upstream stages"}
fig, ax = plt.subplots(figsize=(7.5, 4.2))
ax.barh(range(len(X)), X.price_share * 100, color=C1, height=0.6)
for i, v in enumerate(X.price_share): ax.text(v * 100 + 1, i, f"{v:.0%}", va="center", color=TXT, fontsize=9)
ax.set_yticks(range(len(X))); ax.set_yticklabels([names[k] for k in X.measure], color=TXT); ax.set_xlim(0, 60)
ax.set_xlabel("Share of variance of change between benchmark years due to relative prices, %")
ax.grid(axis="x", color=GRID, lw=0.6); ax.set_axisbelow(True)
finish(fig, "Relative prices drive up to half the measured change in depth measures, but little of the information indices",
       "258 benchmark intervals, 25 countries, 1965-2000. Volume part from previous-year-price tables. Source: Long-run WIOD v1.1.", "fig_price_shares.png")
