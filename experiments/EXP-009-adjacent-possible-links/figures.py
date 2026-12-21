"""Figure for EXP-009 (recomputes binned rates).  python3 figures.py out path/to/wiot_cur.parquet"""
import sys, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
out = sys.argv[1]; TXT, TXT2, GRID, C1, C2, C3, GRAY = "#191919", "#666666", "#e6e6e6", "#257de0", "#f47230", "#00b894", "#9a9a9a"
plt.rcParams.update({"font.size": 10, "axes.edgecolor": GRID, "axes.labelcolor": TXT2, "xtick.color": TXT2, "ytick.color": TXT2,
                     "axes.spines.top": False, "axes.spines.right": False})
def finish(fig, title, note, name, top=0.88):
    fig.text(0.01, 0.985, title, fontsize=10.5, color=TXT, va="top"); fig.text(0.01, 0.01, note, fontsize=7.5, color=TXT2)
    fig.tight_layout(rect=(0, 0.03, 1, top)); fig.savefig(f"{out}/{name}", dpi=200)

sys.path.insert(0, "."); from exp009 import SEC, YEARS
w = pd.read_parquet(sys.argv[2]); inter = [c for c in w.columns if "_" in c and c.split("_", 1)[1] in SEC]
reg = np.array([c.split("_", 1)[0] for c in inter]); cross = reg[:, None] != reg[None, :]; A = {}
for y in YEARS:
    g = w[w.year == y]; Z = g[g.row_country != "xTOT"][inter].to_numpy(float)
    x = g[g.row_country == "xTOT"].set_index("row_isic3").loc["xGO", inter].to_numpy(float); A[y] = Z / np.maximum(x[None, :], 1e-9)
bins = [0, 1, 3, 10, 30, 100, 1e9]; labs = ["0", "1-2", "3-9", "10-29", "30-99", "100+"]; res = {}
for theta in (1e-3, 1e-4):
    nn, nw = np.zeros(6), np.zeros(6)
    for t0, t1 in zip(YEARS[:-1], YEARS[1:]):
        L0 = A[t0] >= theta; L1 = A[t1] >= theta; n2 = L0.astype(float) @ L0.astype(float); cand = cross & ~L0
        b = np.digitize(n2[cand], bins) - 1; new = L1[cand]
        for k in range(6): nn[k] += (b == k).sum(); nw[k] += new[b == k].sum()
    res[theta] = np.where(nn >= 200, nw / np.maximum(nn, 1), np.nan)
fig, ax = plt.subplots(figsize=(7.5, 4.4))
for (theta, r), col in zip(res.items(), (C1, C2)):
    ax.plot(range(6), r * 100, color=col, lw=2, marker="o", ms=5); k = int(np.where(~np.isnan(r))[0][-1]); ax.text(k + 0.1, r[k] * 100, f"threshold {theta:g}", color=TXT, va="center", fontsize=8.5)
ax.set_xticks(range(6)); ax.set_xticklabels(labs); ax.set_xlabel("Two-step paths already linking the pair (i -> k -> j)")
ax.set_ylabel("New cross-border links after 5 years, %"); ax.set_xlim(-0.3, 6.3); ax.grid(axis="y", color=GRID, lw=0.6); ax.set_axisbelow(True)
finish(fig, "New cross-border input links form next to existing ones\nbut adjacency adds little once the link's current strength is known",
       "Bins with fewer than 200 candidate pairs omitted. 1965-2000 in five-year steps, 598 region-sectors. Source: Long-run WIOD v1.1 world tables.", "fig_link_formation.png")
