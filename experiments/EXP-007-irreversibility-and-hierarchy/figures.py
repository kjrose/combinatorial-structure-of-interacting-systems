"""Figure for EXP-007.  python3 figures.py out"""
import sys, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
out = sys.argv[1]; TXT, TXT2, GRID, C1, C2, C3, GRAY = "#191919", "#666666", "#e6e6e6", "#257de0", "#f47230", "#00b894", "#9a9a9a"
plt.rcParams.update({"font.size": 10, "axes.edgecolor": GRID, "axes.labelcolor": TXT2, "xtick.color": TXT2, "ytick.color": TXT2,
                     "axes.spines.top": False, "axes.spines.right": False})
def finish(fig, title, note, name, top=0.88):
    fig.text(0.01, 0.985, title, fontsize=10.5, color=TXT, va="top"); fig.text(0.01, 0.01, note, fontsize=7.5, color=TXT2)
    fig.tight_layout(rect=(0, 0.03, 1, top)); fig.savefig(f"{out}/{name}", dpi=200)

R = pd.read_csv(f"{out}/measures_all_tables.csv"); B = R[R.benchmark]
fig, ax = plt.subplots(figsize=(8, 4.6))
for c, col in (("CAN", C1), ("USA", C2), ("MEX", C3)):
    g = B[B.country == c].sort_values("year")
    ax.plot(g.year, g.internal_gradient_share, color=col, lw=2, marker="o", ms=4)
    ax.text(g.year.iloc[-1] + 0.5, g.internal_gradient_share.iloc[-1], c, color=TXT, va="center", fontsize=9)
others = B[~B.country.isin(["CAN", "USA", "MEX"])]
ax.scatter(others.year, others.internal_gradient_share, s=8, color=GRAY, alpha=0.5, zorder=1)
ax.axvline(1992.5, color=TXT2, lw=0.8, ls=(0, (3, 3))); ax.text(1992.7, 0.43, "data source changes\nbetween 1990 and 1995", fontsize=7.5, color=TXT2)
ax.set_ylabel("Gradient share of internal net flows"); ax.set_xlim(1964, 2003); ax.grid(axis="y", color=GRID, lw=0.6); ax.set_axisbelow(True)
finish(fig, "Canada's domestic interindustry flows became far more one-directional between 1990 and 1995\nLargest rise of 16 countries; grey dots are all other benchmark tables",
       "Least-squares (Hodge) gradient share of the net flows among the 23 domestic industries. Source: Long-run WIOD v1.1.", "fig_gradient_share.png")
