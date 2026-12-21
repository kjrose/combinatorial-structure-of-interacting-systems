"""Figures for the LR-WIOD national-table experiments.  python3 figures.py niot.csv out"""
import sys, numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from depth import tables, measures
path, out = sys.argv[1], sys.argv[2]
TXT, TXT2, GRID, BLUE, GRAY = '#191919', '#666666', '#e6e6e6', '#257de0', '#b3b3b3'
plt.rcParams.update({'font.size': 10, 'axes.edgecolor': GRID, 'axes.labelcolor': TXT2, 'xtick.color': TXT2,
                     'ytick.color': TXT2, 'axes.spines.top': False, 'axes.spines.right': False})
P = pd.read_csv(f'{out}/E1_source_switch.csv').set_index('country')
s = (P['switch_dom_stage_share'] * 100).sort_values()
fig, ax = plt.subplots(figsize=(7.5, 4.6))
ax.axvline(0, color=GRID, lw=1, zorder=0)
for i, (c, v) in enumerate(s.items()):
    col = BLUE if c == 'CAN' else GRAY
    ax.plot([0, v], [i, i], color=col, lw=2, solid_capstyle='round')
    ax.scatter([v], [i], s=64, color=col, edgecolor='white', linewidth=2, zorder=3)
    ax.text(v + (0.1 if v >= 0 else -0.12), i, f'{v:+.2f}', va='center', ha='left' if v >= 0 else 'right', color=TXT, fontsize=8.5)
ax.set_yticks(range(len(s))); ax.set_yticklabels(s.index, color=TXT)
ax.set_xlim(-2.9, 3.4); ax.set_xlabel('Change in domestic share of production stages, percentage points per year')
fig.text(0.01, 0.985, 'Across the 1995 data-source switch, Canada\'s domestic share of stages fell fastest\n'
             'Per-year change from last pre-1995 benchmark table to 1995, LR-WIOD national tables',
             fontsize=10.5, color=TXT, va='top')
ax.grid(axis='x', color=GRID, lw=0.6); ax.set_axisbelow(True)
fig.text(0.01, 0.01, 'Domestic coefficients imputed by import proportionality. Source: Woltjer, Gouma & Timmer (2021), Long-run WIOD v1.1.',
         fontsize=7.5, color=TXT2)
fig.tight_layout(rect=(0, 0.03, 1, 0.9)); fig.savefig(f'{out}/fig1_source_switch_placebo.png', dpi=200)

d = pd.read_csv(path); T = {(c, y): t for c, y, t in tables(d) if c == 'CAN' and y in (1990, 1995)}
names = d[['row_id', 'row_isic3']].drop_duplicates().set_index('row_id').row_isic3.loc[range(1, 24)].values
labels = {'D24': 'Chemicals', 'D29': 'Machinery', 'D26': 'Non-metallic minerals', 'D17t19': 'Textiles, leather',
          'D30t33': 'Electrical, optical', 'Dnec': 'Other manufacturing', 'D27t28': 'Metals', 'D25': 'Rubber, plastics',
          'D21t22': 'Paper, printing', 'D15t16': 'Food, beverages', 'D34t35': 'Transport equipment (Auto Pact 1965)',
          'D23': 'Petroleum, coke'}
_, a = measures(T[('CAN', 1990)]); _, b = measures(T[('CAN', 1995)])
df = pd.DataFrame(dict(code=names, dm=(b['m'] - a['m']) * 100))
df = df[df.code.isin(labels)].assign(label=lambda x: x.code.map(labels)).sort_values('dm')
fig, ax = plt.subplots(figsize=(7.5, 4.6))
for i, r in enumerate(df.itertuples()):
    col = BLUE if r.code == 'D34t35' else GRAY
    ax.barh(i, r.dm, color=col, height=0.62)
    ax.text(r.dm + 0.3 if r.dm >= 0 else 0.3, i, f'{r.dm:+.1f}', va='center', color=TXT, fontsize=8.5)
ax.set_yticks(range(len(df))); ax.set_yticklabels(df.label, color=TXT)
ax.axvline(0, color=TXT2, lw=0.8)
ax.set_xlabel('Change in import share of domestic use, percentage points, 1990 to 1995')
fig.text(0.01, 0.985, 'Canadian manufacturing import shares rose by up to 16 points, but not in autos\n'
             'Transport equipment, already integrated under the 1965 Auto Pact, did not move',
             fontsize=10.5, color=TXT, va='top')
ax.grid(axis='x', color=GRID, lw=0.6); ax.set_axisbelow(True)
fig.text(0.01, 0.01, 'Import share = imports / (intermediate + domestic final use). 1990: OECD-based; 1995: WIOD 2013-based. Source: Long-run WIOD v1.1.',
         fontsize=7.5, color=TXT2)
fig.tight_layout(rect=(0, 0.03, 1, 0.9)); fig.savefig(f'{out}/fig2_canada_import_shares.png', dpi=200)
