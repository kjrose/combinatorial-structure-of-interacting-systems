"""Figure for EXP-008.  python3 figures.py out"""
import sys, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
out = sys.argv[1]; TXT, TXT2, GRID, C1, C2, C3, GRAY = "#191919", "#666666", "#e6e6e6", "#257de0", "#f47230", "#00b894", "#9a9a9a"
plt.rcParams.update({"font.size": 10, "axes.edgecolor": GRID, "axes.labelcolor": TXT2, "xtick.color": TXT2, "ytick.color": TXT2,
                     "axes.spines.top": False, "axes.spines.right": False})
def finish(fig, title, note, name, top=0.88):
    fig.text(0.01, 0.985, title, fontsize=10.5, color=TXT, va="top"); fig.text(0.01, 0.01, note, fontsize=7.5, color=TXT2)
    fig.tight_layout(rect=(0, 0.03, 1, top)); fig.savefig(f"{out}/{name}", dpi=200)

R = pd.read_csv(f"{out}/pairs.csv"); f = R[R.gap.between(4, 6) & R.js.notna()].copy()
f["label"] = f.country + " " + f.from_year.astype(str) + "-" + f.to_year.astype(str); f = f.sort_values("js")
fig, ax = plt.subplots(figsize=(8, 6.2))
for i, r in enumerate(f.itertuples()):
    col = C1 if (r.country == "CAN" and r.from_year == 1990) else (C2 if not r.same_source else GRAY)
    ax.plot([0, r.js], [i, i], color=col, lw=1.6); ax.scatter([r.js], [i], s=36, color=col, edgecolor="white", linewidth=1.5, zorder=3)
ax.set_yticks(range(len(f))); ax.set_yticklabels(f.label, fontsize=7.5, color=TXT)
ax.set_xlabel("Jensen-Shannon divergence between the two tables (nats)"); ax.grid(axis="x", color=GRID, lw=0.6); ax.set_axisbelow(True)
ax.scatter([], [], color=C1, label="Canada 1990-1995"); ax.scatter([], [], color=C2, label="data source changes in the interval"); ax.scatter([], [], color=GRAY, label="same source")
ax.legend(frameon=False, fontsize=8, loc="lower right")
finish(fig, "Canada's 1990-1995 structural change is the largest of the valid source-change intervals\nbut source changes inflate such jumps, so it cannot be dated to the economy alone",
       "Consecutive benchmark tables 4-6 years apart; pairs involving a signed (invalid) table are excluded. Source: Long-run WIOD v1.1.", "fig_structural_change.png", top=0.92)
