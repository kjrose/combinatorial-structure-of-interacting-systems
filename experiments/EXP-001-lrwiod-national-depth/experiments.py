"""Experiments on LR-WIOD national tables. Run after depth.py.  python3 experiments.py niot.csv out"""
import sys, numpy as np, pandas as pd
from depth import tables, measures, linv, benchmark_years, ami
path, out = sys.argv[1], sys.argv[2]
d = pd.read_csv(path); r = pd.read_csv(f'{out}/country_year_measures.csv')
T = {(c, y): t for c, y, t in tables(d)}
pd.set_option('display.width', 250)
lines = []
def say(s=''): print(s); lines.append(str(s))

# --- E1. 1995 source-switch placebo: anchor-to-anchor changes around the OECD->WIOD switch
say('E1. Change across the 1995 source switch vs within-source changes (benchmark years only)')
keys = ['T_xmean', 'Td_xmean', 'Td_xsd', 'dom_stage_share', 'import_share_intermediate']
rows = []
for c, g in r[r.benchmark].groupby('country'):
    g = g.set_index('year')
    pre = [y for y in g.index if y < 1995]
    if not pre or 1995 not in g.index or 2000 not in g.index: continue
    y0 = max(pre)
    if g.loc[y0, 'main_source'] == g.loc[1995, 'main_source']: continue
    row = dict(country=c, pre_year=y0, pre_src=g.loc[y0, 'main_source'])
    for k in keys:
        row['switch_' + k] = (g.loc[1995, k] - g.loc[y0, k]) / (1995 - y0)      # per year, across the switch
        row['post_' + k] = (g.loc[2000, k] - g.loc[1995, k]) / 5                 # per year, within WIOD
    rows.append(row)
P = pd.DataFrame(rows).set_index('country')
say(P.round(4).to_string())
say('\nCross-country median per-year change (excluding CAN, MEX):')
oth = P.drop(index=[c for c in ['CAN', 'MEX'] if c in P.index])
say(oth.drop(columns=['pre_year', 'pre_src']).median().round(4).to_string())
P.to_csv(f'{out}/E1_source_switch.csv')

# --- E2. Canada and Mexico: decompose the change in domestic depth into technology vs sourcing
def xmean_Td(A, m, x):
    Ad = (1 - m)[:, None] * A; Td = linv(Ad).T @ np.ones(len(x)); return (x * Td).sum() / x.sum()
say('\nE2. Decomposition of change in output-weighted domestic depth (avg of two orderings; weights = mean of end-year outputs)')
dec = []
for c, (y0, y1) in [('CAN', (1981, 1986)), ('CAN', (1986, 1990)), ('CAN', (1990, 1995)), ('CAN', (1995, 2000)),
                    ('MEX', (1980, 1995)), ('MEX', (1995, 2000)), ('USA', (1986, 1990)), ('USA', (1990, 1995)), ('USA', (1995, 2000))]:
    _, s0 = measures(T[(c, y0)]); _, s1 = measures(T[(c, y1)])
    x = (s0['x'] / s0['x'].sum() + s1['x'] / s1['x'].sum()) / 2
    base = xmean_Td(s0['A'], s0['m'], x); end = xmean_Td(s1['A'], s1['m'], x)
    tech = 0.5 * ((xmean_Td(s1['A'], s0['m'], x) - base) + (end - xmean_Td(s0['A'], s1['m'], x)))
    src = 0.5 * ((xmean_Td(s0['A'], s1['m'], x) - base) + (end - xmean_Td(s1['A'], s0['m'], x)))
    dec.append(dict(country=c, period=f'{y0}-{y1}', dTd=end - base, technology=tech, sourcing=src))
D = pd.DataFrame(dec); say(D.round(4).to_string(index=False)); D.to_csv(f'{out}/E2_decomposition.csv', index=False)

# --- E3. Classification dependence (NR-003): aggregate 23 sectors to coarser groupings
groups = {
  23: list(range(23)),
  12: [0,1,2,2,2,3,4,4,3,5,6,6,6,2,7,7,8,8,9,9,10,10,11],
  6:  [0,1,2,2,2,2,2,2,2,2,2,2,2,2,3,3,4,4,4,4,5,5,5],
  3:  [0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,2,2,2,2,2,2,2]}
def aggregate(t, gmap):
    k = max(gmap) + 1; S = np.zeros((k, 23)); S[gmap, range(23)] = 1
    return dict(Z=S @ t['Z'] @ S.T, x=S @ t['x'], dfin=S @ t['dfin'], X=S @ t['X'], M=S @ t['M'], MRG=S @ t['MRG'], VA=S @ t['VA'])
say('\nE3. Classification dependence: median over benchmark country-years of measure at each aggregation level')
rows = []
for (c, y), t in T.items():
    if not r[(r.country == c) & (r.year == y)].benchmark.iloc[0]: continue
    for k, gm in groups.items():
        o, _ = measures(aggregate(t, gm), keep=np.ones(k, bool))
        rows.append(dict(country=c, year=y, sectors=k, GO_over_VA=o['GO_over_VA'], T_xmean=o['T_xmean'], T_xsd=o['T_xsd'],
                         Td_xsd=o['Td_xsd'], U_mean=o['U_mean'], AMI=o['AMI'], asc_ratio=o['asc_ratio']))
C = pd.DataFrame(rows)
say(C.groupby('sectors')[['GO_over_VA', 'T_xmean', 'T_xsd', 'Td_xsd', 'U_mean', 'AMI', 'asc_ratio']].median().round(4).to_string())
rel = C.pivot_table(index=['country', 'year'], columns='sectors', values=['T_xmean', 'U_mean', 'AMI', 'T_xsd'])
for m in ['T_xmean', 'U_mean', 'AMI', 'T_xsd']:
    say(f'  {m}: median ratio 3-sector/23-sector = {np.median(rel[(m, 3)] / rel[(m, 23)]):.3f}')
C.to_csv(f'{out}/E3_classification.csv', index=False)

# --- E4. Dimensional structure across benchmark country-years (NR-002)
say('\nE4. Spearman correlations and PCA across benchmark country-years')
B = r[r.benchmark]
V = ['GO_over_VA', 'T_xsd', 'Td_xsd', 'dom_stage_share', 'rho_A', 'incoherence', 'AMI', 'asc_ratio']
Cm = B[V].corr(method='spearman'); say(Cm.round(2).to_string())
Zs = (B[V] - B[V].mean()) / B[V].std(); ev = np.sort(np.linalg.eigvalsh(np.corrcoef(Zs.T)))[::-1]
say('  PCA variance shares: ' + ' '.join(f'{e/ev.sum():.2f}' for e in ev))
say(f'  participation ratio (effective dimension): {ev.sum()**2/(ev**2).sum():.2f} of {len(V)}')
# partial: does T dispersion add beyond AMI and GO/VA?
import numpy.linalg as la
Xr = np.column_stack([np.ones(len(B)), B['AMI'], B['GO_over_VA'], B['asc_ratio']])
for y in ['T_xsd', 'Td_xsd', 'incoherence', 'dom_stage_share']:
    beta, *_ = la.lstsq(Xr, B[y], rcond=None); res = B[y] - Xr @ beta
    say(f'  R^2 of {y} on (AMI, GO/VA, A/C): {1 - res.var()/B[y].var():.2f}')
Cm.to_csv(f'{out}/E4_correlations.csv')

# --- E5. NR-004 identified loss interval for losing the largest single supplier (all origins combined)
say('\nE5. NR-004: identified loss interval [a_max, 1] for losing a sector\'s largest intermediate supplier')
vals = []
for (c, y), t in T.items():
    if not r[(r.country == c) & (r.year == y)].benchmark.iloc[0]: continue
    _, s = measures(t); vals.extend(s['A'].max(0))
vals = np.array(vals)
say(f'  {len(vals)} sector-tables: lower endpoint quantiles 10/50/90% = {np.quantile(vals,[.1,.5,.9]).round(3)}; '
    f'share with lower endpoint < 0.25: {(vals<0.25).mean():.2f}')
say('  Upper endpoint is 1 (total loss) in every case: the realised table leaves the interval width at 1 - a_max.')
open(f'{out}/experiments_log.txt', 'w').write('\n'.join(lines))
