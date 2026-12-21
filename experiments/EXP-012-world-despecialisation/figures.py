"""Figure for EXP-012.  python3 figures.py out path/to/wiot_cur.parquet path/to/wiot_pyp.parquet"""
import sys, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
out = sys.argv[1]; TXT, TXT2, GRID, C1, C2, C3, GRAY = "#191919", "#666666", "#e6e6e6", "#257de0", "#f47230", "#00b894", "#9a9a9a"
plt.rcParams.update({"font.size": 10, "axes.edgecolor": GRID, "axes.labelcolor": TXT2, "xtick.color": TXT2, "ytick.color": TXT2,
                     "axes.spines.top": False, "axes.spines.right": False})
def finish(fig, title, note, name, top=0.88):
    fig.text(0.01, 0.985, title, fontsize=10.5, color=TXT, va="top"); fig.text(0.01, 0.01, note, fontsize=7.5, color=TXT2)
    fig.tight_layout(rect=(0, 0.03, 1, top)); fig.savefig(f"{out}/{name}", dpi=200)

sys.path.insert(0, "."); from exp012 import build, ami_alpha
cur, S, sec = build(sys.argv[2]); pyp, _, _ = build(sys.argv[3])
yrs = sorted(cur); a = np.array([ami_alpha(cur[y])[1] for y in yrs]); vol = [a[0]]
for y in yrs[1:]: vol.append(vol[-1] + ami_alpha(pyp[y])[1] - ami_alpha(cur[y - 1])[1])
vol = np.array(vol); pd.DataFrame(dict(year=yrs, alpha_current=a, alpha_chained_volume=vol)).to_csv(f"{out}/fig_series.csv", index=False)
fig, ax = plt.subplots(figsize=(7.5, 4.4))
for s, col, lab in ((a, C1, "current prices"), (vol, C2, "chained previous-year prices (volume)")):
    ax.plot(yrs, s / s[0] * 100, color=col, lw=2); ax.text(2000.5, s[-1] / s[0] * 100, lab, color=TXT, fontsize=8.5, va="center")
ax.axhline(100, color=GRID, lw=1); ax.set_ylabel("World relative ascendency, 1965 = 100"); ax.set_xlim(1965, 2013)
ax.set_xticks(range(1965, 2001, 5)); ax.grid(axis="y", color=GRID, lw=0.6); ax.set_axisbelow(True)
finish(fig, "World de-specialisation is a relative-price effect: in volume terms, flows became slightly more specialised",
       "598 region-sectors plus boundary. Source: Woltjer, Gouma & Timmer (2021), Long-run WIOD v1.1.", "fig_world_alpha.png")
