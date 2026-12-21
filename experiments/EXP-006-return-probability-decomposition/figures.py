"""Figure for EXP-006.  python3 figures.py out ../EXP-005-structural-growth-replication/out"""
import sys, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
out = sys.argv[1]; TXT, TXT2, GRID, C1, C2, C3, GRAY = "#191919", "#666666", "#e6e6e6", "#257de0", "#f47230", "#00b894", "#9a9a9a"
plt.rcParams.update({"font.size": 10, "axes.edgecolor": GRID, "axes.labelcolor": TXT2, "xtick.color": TXT2, "ytick.color": TXT2,
                     "axes.spines.top": False, "axes.spines.right": False})
def finish(fig, title, note, name, top=0.88):
    fig.text(0.01, 0.985, title, fontsize=10.5, color=TXT, va="top"); fig.text(0.01, 0.01, note, fontsize=7.5, color=TXT2)
    fig.tight_layout(rect=(0, 0.03, 1, top)); fig.savefig(f"{out}/{name}", dpi=200)

rep = sys.argv[2]
B = pd.read_csv(f"{out}/components_all_tables.csv"); B = B[B.benchmark]
T3 = pd.read_csv(f"{out}/T3_component_regressions.csv").set_index("predictor")
SD = pd.read_csv(f"{rep}/secondary_definitions.csv"); EX = pd.read_csv(f"{rep}/exploratory.csv")
repl = {"return_k2": (SD.query("predictor=='R2_p_domrows'").beta.iloc[0]*0+pd.read_csv(f"{rep}/primary.csv").set_index("hypothesis").loc["H1","beta"],
                      pd.read_csv(f"{rep}/primary.csv").set_index("hypothesis").loc["H1","se"]),
        "SELF": tuple(SD.query("predictor=='SELF_p'")[["beta","se"]].iloc[0]), "RECIP": tuple(SD.query("predictor=='RECIP_p'")[["beta","se"]].iloc[0]),
        "BOUND": tuple(SD.query("predictor=='BOUND_p'")[["beta","se"]].iloc[0]),
        "C3_simple": tuple(EX.query("predictor=='C3_simple_p' and outcome=='g_next3'")[["beta","se"]].iloc[0]),
        "C4_simple": tuple(EX.query("predictor=='C4_simple_p' and outcome=='g_next3'")[["beta","se"]].iloc[0])}
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.8), gridspec_kw=dict(width_ratios=[0.8, 1.4]))
shares = [np.median(B.SELF/B.R2), np.median(B.RECIP/B.R2), np.median(B.BOUND/B.R2)]
labs = ["Repeated self-supply", "Reciprocal interindustry", "Boundary-mediated"]
a1.barh(range(3), shares, color=[C1, C3, GRAY], height=0.6)
for i, s in enumerate(shares): a1.text(s + 0.01, i, f"{s:.0%}", va="center", color=TXT)
a1.set_yticks(range(3)); a1.set_yticklabels(labs, color=TXT); a1.invert_yaxis(); a1.set_xlim(0, 0.85)
a1.set_xlabel("Median share of two-step return R2"); a1.set_title("What R2 is made of (283 tables)", loc="left", fontsize=9.5, color=TXT)
names = {"return_k2": "R2 (total)", "SELF": "Self-supply", "RECIP": "Reciprocal", "BOUND": "Boundary", "C3_simple": "Simple 3-cycles", "C4_simple": "Simple 4-cycles"}
for i, k in enumerate(list(names)[::-1]):
    for b, se, col, dy in ((T3.loc[k, "beta_3yr"], T3.loc[k, "se_3yr"], C2, 0.15), (repl[k][0], repl[k][1], C1, -0.15)):
        a2.plot([b-1.96*se, b+1.96*se], [i+dy, i+dy], color=col, lw=2, solid_capstyle="round")
        a2.scatter([b], [i+dy], s=50, color=col, edgecolor="white", linewidth=2, zorder=3)
a2.set_xlim(right=4.6); a2.axvline(0, color=TXT2, lw=0.8); a2.set_yticks(range(len(names))); a2.set_yticklabels(list(names.values())[::-1], color=TXT)
a2.set_xlabel("Effect on 3-year growth, pp per s.d. (95% interval)"); a2.grid(axis="x", color=GRID, lw=0.6); a2.set_axisbelow(True)
a2.scatter([], [], color=C2, label="Discovery (LR-WIOD 1965-99)"); a2.scatter([], [], color=C1, label="Replication (WIOD 2016, 2000-14)")
a2.legend(frameon=False, fontsize=8.5, loc="upper right"); a2.set_title("Growth association by component", loc="left", fontsize=9.5, color=TXT)
finish(fig, "Most of the two-step return is boundary-mediated, and none of its components carries a replicable growth signal",
       "Country and year effects; cluster-robust intervals. Cycle statistics are exploratory in both datasets. Source: Long-run WIOD v1.1; WIOD 2016.", "fig_components.png")
