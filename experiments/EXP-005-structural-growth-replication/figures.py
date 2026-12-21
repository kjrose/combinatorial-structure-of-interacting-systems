"""Figure for EXP-005.  python3 figures.py out"""
import sys, pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
out = sys.argv[1]; TXT, TXT2, GRID, C1, C2, GRAY = '#191919', '#666666', '#e6e6e6', '#257de0', '#f47230', '#9a9a9a'
plt.rcParams.update({'font.size': 10, 'axes.edgecolor': GRID, 'axes.labelcolor': TXT2, 'xtick.color': TXT2, 'ytick.color': TXT2,
                     'axes.spines.top': False, 'axes.spines.right': False})
P = pd.read_csv(f'{out}/primary.csv').set_index('hypothesis'); S = pd.read_csv(f'{out}/secondary_definitions.csv')
E4 = {'H1': (0.825, 0.239), 'H2': (0.445, 0.130)}
rows = []
for h, lab in (('H1', 'H1  two-step return -> 3-year growth'), ('H2', 'H2  change in AMI -> next-year growth')):
    rows.append((f'{lab}\n     discovery (EXP-004, LR-WIOD 1965-99)', E4[h][0], E4[h][1], C2))
    rows.append(('     replication, primary (WIOD 2016, 2000-14)', P.loc[h, 'beta'], P.loc[h, 'se'], C1))
    for _, r in S[S.hypothesis == h].iterrows():
        if 'component' in r.analysis: continue
        rows.append((f'     replication, {r.analysis}', r.beta, r.se, GRAY))
fig, ax = plt.subplots(figsize=(9, 5.4))
for i, (lab, b, se, col) in enumerate(rows[::-1]):
    ax.plot([b - 1.96 * se, b + 1.96 * se], [i, i], color=col, lw=2, solid_capstyle='round')
    ax.scatter([b], [i], s=60, color=col, edgecolor='white', linewidth=2, zorder=3)
ax.axvline(0, color=TXT2, lw=0.8)
ax.set_yticks(range(len(rows))); ax.set_yticklabels([r[0] for r in rows[::-1]], fontsize=8.5, color=TXT)
ax.set_xlabel('Effect on growth, pp per s.d. of predictor (95% interval; country and year effects)')
ax.grid(axis='x', color=GRID, lw=0.6); ax.set_axisbelow(True)
fig.text(0.01, 0.985, 'Neither structural growth signal replicates on held-out data\nH1 keeps its point estimate but loses precision (and depends on Malta); H2 reverses',
         fontsize=10.5, color=TXT, va='top')
fig.text(0.01, 0.01, 'Orange: discovery estimate. Blue: pre-registered primary test (wild cluster bootstrap p = 0.74 and 0.53). Grey: declared secondary analyses.',
         fontsize=7.5, color=TXT2)
fig.tight_layout(rect=(0, 0.03, 1, 0.9)); fig.savefig(f'{out}/fig_replication.png', dpi=200)
