"""Figure for EXP-010.  python3 figures.py out path/to/wiot_cur.parquet"""
import sys, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
out = sys.argv[1]; TXT, TXT2, GRID, C1, C2, C3, GRAY = "#191919", "#666666", "#e6e6e6", "#257de0", "#f47230", "#00b894", "#9a9a9a"
plt.rcParams.update({"font.size": 10, "axes.edgecolor": GRID, "axes.labelcolor": TXT2, "xtick.color": TXT2, "ytick.color": TXT2,
                     "axes.spines.top": False, "axes.spines.right": False})
def finish(fig, title, note, name, top=0.88):
    fig.text(0.01, 0.985, title, fontsize=10.5, color=TXT, va="top"); fig.text(0.01, 0.01, note, fontsize=7.5, color=TXT2)
    fig.tight_layout(rect=(0, 0.03, 1, top)); fig.savefig(f"{out}/{name}", dpi=200)

sys.path.insert(0, "."); from exp010 import analyse_year, SEC
w = pd.read_parquet(sys.argv[2]); inter = [c for c in w.columns if "_" in c and c.split("_", 1)[1] in SEC]
reg = np.array([c.split("_", 1)[0] for c in inter]); sec = np.array([c.split("_", 1)[1] for c in inter]); regions = list(dict.fromkeys(reg))
rows = []
for y, g in w.groupby("year"):
    Z = g[g.row_country != "xTOT"][inter].to_numpy(float); x = g[g.row_country == "xTOT"].set_index("row_isic3").loc["xGO", inter].to_numpy(float)
    for eo in (0.1, 0.2):
        D = analyse_year(Z, x, reg, sec, regions, 0.05, eo)
        for c in ("CAN", "MEX"):
            d = D[D.buyer_country == c]; rows.append(dict(year=int(y), eps=eo, country=c, share=float((d.x * d.spof_usa).sum() / d.x.sum())))
R = pd.DataFrame(rows); R.to_csv(f"{out}/fig_series.csv", index=False)
fig, ax = plt.subplots(figsize=(8, 4.4))
for (c, eo), col, ls in ((("CAN", 0.2), C1, "-"), (("CAN", 0.1), C1, ":"), (("MEX", 0.2), C3, "-"), (("MEX", 0.1), C3, ":")):
    g = R[(R.country == c) & (R.eps == eo)]; ax.plot(g.year, g.share * 100, color=col, lw=2, ls=ls)
    if not (c == "MEX" and eo == 0.1): ax.text(2000.5, g.share.iloc[-1] * 100 + (1.2 if c == "MEX" else 0), f"{c}, origin threshold {eo:.0%}" if c == "CAN" else "MEX, both thresholds", color=TXT, fontsize=8, va="center")
ax.set_ylabel("Output share, %"); ax.set_xlim(1965, 2009); ax.grid(axis="y", color=GRID, lw=0.6); ax.set_axisbelow(True)
finish(fig, "Under a stated origin model, more Canadian output came to rely on the US\nas the sole qualifying source of an essential input; the size depends on the threshold",
       "Share of output in industries for which the US is the only origin supplying at least the threshold share of some essential product (>= 5% of inputs). Model assumption (NR-004). Canadian structure between benchmark years is partly interpolated.", "fig_us_single_origin.png")
