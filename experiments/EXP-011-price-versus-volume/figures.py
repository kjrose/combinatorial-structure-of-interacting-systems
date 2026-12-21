"""Figure for EXP-011.  python3 figures.py out"""
import sys, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
out = sys.argv[1]; TXT, TXT2, GRID, C1, C2, C3, GRAY = "#191919", "#666666", "#e6e6e6", "#257de0", "#f47230", "#00b894", "#9a9a9a"
plt.rcParams.update({"font.size": 10, "axes.edgecolor": GRID, "axes.labelcolor": TXT2, "xtick.color": TXT2, "ytick.color": TXT2,
                     "axes.spines.top": False, "axes.spines.right": False})
def finish(fig, title, note, name, top=0.88):
    fig.text(0.01, 0.985, title, fontsize=10.5, color=TXT, va="top"); fig.text(0.01, 0.01, note, fontsize=7.5, color=TXT2)
    fig.tight_layout(rect=(0, 0.03, 1, top)); fig.savefig(f"{out}/{name}", dpi=200)

X = pd.read_csv(f"{out}/X1_price_volume_variance.csv").sort_values("component_variance_ratio_price")
names = {"alpha": "Relative ascendency", "AMI": "AMI", "irreversibility": "Irreversibility (symmetrised)", "Td": "Domestic depth",
         "R2": "Two-step return R2", "Tg": "Global depth", "foreign_share": "Foreign share of upstream stages"}
fig, ax = plt.subplots(figsize=(8, 4.6)); y = np.arange(len(X)); h = 0.36
ax.barh(y + h / 2, X.component_variance_ratio_price * 100, color=C1, height=h, label="var(price) / (var(price) + var(volume))")
ax.barh(y - h / 2, X.contrib_price_equal_cov_split * 100, color=C2, height=h, label="(var(price) + cov) / var(total), equal covariance split")
for i, (a, b) in enumerate(zip(X.component_variance_ratio_price, X.contrib_price_equal_cov_split)):
    ax.text(a * 100 + 0.8, i + h / 2, f"{a:.0%}", va="center", color=TXT, fontsize=8)
    ax.text(b * 100 + 0.8, i - h / 2, f"{b:.0%}", va="center", color=TXT, fontsize=8)
ax.set_yticks(y); ax.set_yticklabels([names[k] for k in X.measure], color=TXT); ax.set_xlim(0, 62)
ax.set_xlabel("Price component, % (two different normalisations)"); ax.legend(frameon=False, fontsize=8, loc="lower right")
ax.grid(axis="x", color=GRID, lw=0.6); ax.set_axisbelow(True)
finish(fig, "Price components are large for depth and foreign-stage measures, small for the information indices\nNeither bar is a unique share of the variance of total change: price and volume components covary",
       "258 benchmark intervals, 1965-2000. Volume part from previous-year-price tables. The covariance split is a convention. Source: Long-run WIOD v1.1.", "fig_price_shares.png")
