"""Figures for EXP-003.  python3 figures003.py out"""
import sys, numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
out = sys.argv[1]
TXT, TXT2, GRID, C1, C2 = '#191919', '#666666', '#e6e6e6', '#257de0', '#f47230'
plt.rcParams.update({'font.size': 10, 'axes.edgecolor': GRID, 'axes.labelcolor': TXT2, 'xtick.color': TXT2,
                     'ytick.color': TXT2, 'axes.spines.top': False, 'axes.spines.right': False})
O = pd.read_csv(f'{out}/N3_loco_r2.csv', index_col=0)
names = {'GO_over_boundary': 'Mean depth (gross output / boundary input)', 'aug_I+GO_over_boundary': 'Mean depth + AMI',
         'rho_Ad': 'Spectral radius of domestic coefficients', 'second_eigenvalue': 'Second eigenvalue of the flow walk',
         'max_supplier_share': 'Largest-supplier share (median)', 'return_k3': 'Three-step return probability',
         'AMI_k2': 'Two-step AMI', 'aug_I': 'AMI', 'aug_alpha': 'Relative ascendency (= robustness, eta ranking)',
         'int_I': 'AMI, internal flows only', 'return_k2': 'Two-step return probability', 'aug_overhead': 'Overhead'}
O = O.loc[[k for k in names if k in O.index]].sort_values('HEM_mean')
fig, ax = plt.subplots(figsize=(8, 5.2))
lo = -0.35
ax.axvline(0, color=TXT2, lw=0.8)
for i, (k, r) in enumerate(O.iterrows()):
    for v, col, dy in ((r.HEM_mean, C1, 0.12), (r.CASC30_mean, C2, -0.12)):
        vv = max(v, lo)
        ax.scatter([vv], [i + dy], s=64, color=col, edgecolor='white', linewidth=2, zorder=3, marker='<' if v < lo else 'o')
        if abs(v) >= 0.2: ax.text(vv + 0.025, i + dy, f'{v:.2f}', va='center', fontsize=8, color=TXT)
ax.set_yticks(range(len(O))); ax.set_yticklabels([names[k] for k in O.index], color=TXT)
ax.set_xlim(lo - 0.03, 1.08); ax.set_xlabel('Leave-one-country-out R² (283 benchmark tables, 25 countries)')
ax.grid(axis='x', color=GRID, lw=0.6); ax.set_axisbelow(True)
ax.scatter([], [], color=C1, s=40, label='Linear extraction loss (HEM)'); ax.scatter([], [], color=C2, s=40, label='Threshold cascade, θ = 0.3')
ax.legend(frameon=False, loc='lower right', fontsize=9)
fig.text(0.01, 0.985, 'Mean depth predicts linear extraction loss out of sample; nothing predicts the threshold cascade\n'
         'Information indices (AMI, ascendency, robustness) add nothing portable across countries',
         fontsize=10.5, color=TXT, va='top')
fig.text(0.01, 0.01, 'One-predictor linear fits, each country held out in turn. Values within ±0.2 unlabelled; below -0.35 clipped. Source: Long-run WIOD v1.1 national tables.',
         fontsize=7.5, color=TXT2)
fig.tight_layout(rect=(0, 0.03, 1, 0.9)); fig.savefig(f'{out}/fig4_heuristic_value.png', dpi=200)

W = pd.read_csv(f'{out}/history_world.csv')
fig, ax = plt.subplots(figsize=(7.5, 4.4))
for col, c, lab in (('GO_over_final', C1, 'Gross output / final demand (mean depth)'), ('alpha', C2, 'Relative ascendency (specialisation of flows)')):
    s = W[col] / W[col].iloc[0] * 100
    ax.plot(W.year, s, color=c, lw=2)
    ax.text(W.year.iloc[-1] + 0.4, s.iloc[-1], f'{lab}\n{s.iloc[-1]:.1f}', color=TXT, va='center', fontsize=8.5)
ax.axhline(100, color=GRID, lw=1)
ax.set_xlim(1965, 2011); ax.set_xticks([1965, 1970, 1975, 1980, 1985, 1990, 1995, 2000]); ax.set_ylabel('Index, 1965 = 100')
ax.grid(axis='y', color=GRID, lw=0.6); ax.set_axisbelow(True)
fig.text(0.01, 0.985, 'World flows became steadily less specialised while mean depth ended slightly higher\n'
         'World input-output table, 25 countries plus rest of world, 1965-2000, current prices',
         fontsize=10.5, color=TXT, va='top')
fig.text(0.01, 0.01, 'Current prices: the 1974 and 1980 peaks in depth coincide with the oil shocks. Source: Woltjer, Gouma & Timmer (2021), Long-run WIOD v1.1.', fontsize=7.5, color=TXT2)
fig.tight_layout(rect=(0, 0.03, 1, 0.88)); fig.savefig(f'{out}/fig5_world_history.png', dpi=200)
