"""Figure for EXP-004.  python3 figures004.py out"""
import sys, numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
out = sys.argv[1]
TXT, TXT2, GRID, C1, GRAY = '#191919', '#666666', '#e6e6e6', '#257de0', '#9a9a9a'
plt.rcParams.update({'font.size': 10, 'axes.edgecolor': GRID, 'axes.labelcolor': TXT2, 'xtick.color': TXT2,
                     'ytick.color': TXT2, 'axes.spines.top': False, 'axes.spines.right': False})
S = pd.read_csv(f'{out}/analysis_sample.csv'); R = pd.read_csv(f'{out}/exploratory_family.csv')
m = S.groupby('country')[['aug_I', 'g_next']].mean()
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.5, 4.8), gridspec_kw=dict(width_ratios=[1, 1.15]))
a1.scatter(m.aug_I, m.g_next, s=64, color=C1, edgecolor='white', linewidth=2, zorder=3)
dense = (m.aug_I.between(0.46, 0.496)) & (m.g_next.between(2.0, 3.5))
for c, r in m[~dense].iterrows():
    a1.text(r.aug_I + 0.003, r.g_next + 0.15, c, fontsize=7.5, color=TXT)
a1.annotate('USA, CAN, FRA, NLD,\nDEU, DNK, GBR', xy=(0.478, 2.6), xytext=(0.52, 1.35), fontsize=7.5, color=TXT,
            arrowprops=dict(arrowstyle='-', color=TXT2, lw=0.6))
a1.set_ylim(1, 10.6)
a1.set_xlabel('Mean AMI over benchmark years'); a1.set_ylabel('Mean next-year real growth, %')
a1.grid(color=GRID, lw=0.6); a1.set_axisbelow(True)
a1.set_title('Between countries: high-AMI economies grew faster', loc='left', fontsize=9.5, color=TXT)
rows = [('AMI level, no fixed effects', 'g_next', 'aug_I', 'none'), ('AMI level, country effects', 'g_next', 'aug_I', 'country'),
        ('AMI level, country + year effects', 'g_next', 'aug_I', 'twoway'),
        ('Change in AMI, country + year effects', 'g_next', 'dAMI_per_year', 'twoway'),
        ('Two-step return, 3-year growth, country + year', 'g_next3', 'return_k2', 'twoway')]
for i, (lab, y, x, fe) in enumerate(rows[::-1]):
    r = R[(R.outcome == y) & (R.predictor == x) & (R.fixed_effects == fe)].iloc[0]
    col = C1 if r.p_cluster < 0.05 else GRAY
    a2.plot([r.beta_pp_per_sd - 1.96 * r.cluster_se, r.beta_pp_per_sd + 1.96 * r.cluster_se], [i, i], color=col, lw=2, solid_capstyle='round')
    a2.scatter([r.beta_pp_per_sd], [i], s=64, color=col, edgecolor='white', linewidth=2, zorder=3)
    a2.text(2.45, i, f'p = {r.p_cluster:.3f}', va='center', fontsize=8, color=TXT)
a2.axvline(0, color=TXT2, lw=0.8)
a2.set_yticks(range(len(rows))); a2.set_yticklabels([r[0] for r in rows[::-1]], color=TXT, fontsize=8.5)
a2.set_xlim(-1.5, 2.9); a2.set_xlabel('Effect on growth, pp per s.d. of predictor (95% CI)')
a2.grid(axis='x', color=GRID, lw=0.6); a2.set_axisbelow(True)
a2.set_title('Within countries the AMI-level signal disappears', loc='left', fontsize=9.5, color=TXT)
fig.text(0.01, 0.985, 'AMI tracks growth across economies, not within them; two exploratory signals survive multiple-testing correction',
         fontsize=10.5, color=TXT, va='top')
fig.text(0.01, 0.01, '258 benchmark country-years, 24 countries, 1965-1999. Cluster-robust (country) intervals; Blue: p < 0.05 unadjusted; the two blue rows also have BH q = 0.044 over 72 tests. Source: Long-run WIOD v1.1.',
         fontsize=7.5, color=TXT2)
fig.tight_layout(rect=(0, 0.03, 1, 0.93)); fig.savefig(f'{out}/fig6_ami_and_growth.png', dpi=200)
