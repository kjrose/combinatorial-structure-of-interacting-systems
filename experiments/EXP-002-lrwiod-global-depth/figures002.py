"""Figure for EXP-002.  python3 figures002.py out"""
import sys, numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
out = sys.argv[1]
TXT, TXT2, GRID = '#191919', '#666666', '#e6e6e6'
C1, C2, C3 = '#257de0', '#f47230', '#00b894'
plt.rcParams.update({'font.size': 10, 'axes.edgecolor': GRID, 'axes.labelcolor': TXT2, 'xtick.color': TXT2,
                     'ytick.color': TXT2, 'axes.spines.top': False, 'axes.spines.right': False})
R = pd.read_csv(f'{out}/country_year_global.csv')
g = R[(R.country == 'CAN') & R.benchmark & R.year.isin([1971, 1976, 1981, 1986, 1990, 1995, 2000])].sort_values('year')
dom = g.dom_stages - 1; usa = g.usa_stages; oth = g.foreign_stages - g.usa_stages
pos = np.array([0, 1, 2, 3, 4, 5.6, 6.6])
fig, ax = plt.subplots(figsize=(7.5, 4.8))
b1 = ax.bar(pos, dom, 0.62, color=C1, edgecolor='white', linewidth=2, label='Canadian suppliers')
b2 = ax.bar(pos, usa, 0.62, bottom=dom, color=C2, edgecolor='white', linewidth=2, label='US suppliers')
b3 = ax.bar(pos, oth, 0.62, bottom=dom + usa, color=C3, edgecolor='white', linewidth=2, label='Other foreign suppliers')
for p, a, b, c in zip(pos, dom, usa, oth):
    ax.text(p, a + b + c + 0.015, f'{a + b + c:.2f}', ha='center', color=TXT, fontsize=9)
    ax.text(p, a / 2, f'{a:.2f}', ha='center', va='center', color='white', fontsize=8.5)
    ax.text(p, a + b / 2, f'{b:.2f}', ha='center', va='center', color=TXT, fontsize=8.5)
ax.axvline(4.8, color=TXT2, lw=0.8, ls=(0, (3, 3)))
ax.text(4.72, 0.05, 'data source changes (OECD → WIOD 2013)', color=TXT2, fontsize=8, rotation=90, va='bottom', ha='right')
ax.set_xticks(pos); ax.set_xticklabels(g.year.astype(str), color=TXT)
ax.set_ylim(0, 1.12); ax.set_ylabel('Upstream stages per unit of output')
ax.grid(axis='y', color=GRID, lw=0.6); ax.set_axisbelow(True)
ax.legend(frameon=False, loc='upper left', fontsize=9, ncol=3, bbox_to_anchor=(0, 1.0))
fig.text(0.01, 0.985, 'From 1990 to 1995, Canada\'s upstream production stages grew, and the growth was all abroad\n'
         'Output-weighted upstream stages (global depth minus 1) by supplier location, benchmark years',
         fontsize=10.5, color=TXT, va='top')
fig.text(0.01, 0.01, 'Current prices. Source: Woltjer, Gouma & Timmer (2021), Long-run WIOD v1.1 world tables.',
         fontsize=7.5, color=TXT2)
fig.tight_layout(rect=(0, 0.03, 1, 0.9)); fig.savefig(f'{out}/fig3_canada_stage_location.png', dpi=200)
