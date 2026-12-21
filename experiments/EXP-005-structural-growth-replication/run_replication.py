"""EXP-005 step 2: the pre-registered tests (PROTOCOL.md sections 5-9), then clearly labelled exploratory analyses.

Usage: python3 run_replication.py out      (after build_panel.py)
"""
import sys, os, numpy as np, pandas as pd
from scipy import stats
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'EXP-004-ami-and-growth'))
import exp004
from exp004 import wild_cluster_p, cluster_t, design
import statsmodels.formula.api as smf

RNG = np.random.default_rng(20261221)
EXP004 = {'H1': 0.825, 'H2': 0.445}
out = sys.argv[1]; log = []
def say(s=''): print(s); log.append(str(s))
pd.set_option('display.width', 250)

P = pd.read_csv(f'{out}/panel.csv').sort_values(['country', 'year']).reset_index(drop=True)
gi = P.set_index(['country', 'year']).g
P['g_t'] = P.g
P['g_next'] = [gi.get((c, y + 1), np.nan) for c, y in zip(P.country, P.year)]
P['g_next3'] = [np.mean([gi.get((c, y + k), np.nan) for k in (1, 2, 3)]) for c, y in zip(P.country, P.year)]
for suf in ['p', 'n56', 'p_domrows', 'n56_domrows']:
    prev = P.groupby('country')[f'AMI_{suf}'].shift(1); prevy = P.groupby('country').year.shift(1)
    P[f'dAMI_{suf}'] = np.where(P.year - prevy == 1, P[f'AMI_{suf}'] - prev, np.nan)


def sample(pred, outcome, years):
    d = P[P.year.isin(years)].dropna(subset=[pred, outcome]).copy()
    n = d.groupby('country').size(); d = d[d.country.isin(n[n >= 3].index)].reset_index(drop=True)
    d['z'] = (d[pred] - d[pred].mean()) / d[pred].std(); return d


H = {'H1': ('R2_p', 'g_next3', range(2000, 2012)), 'H2': ('dAMI_p', 'g_next', range(2001, 2014))}

# ---------------- PRIMARY ----------------
say('PRIMARY TESTS (PROTOCOL.md sections 5 and 8)')
prim = {}
for h, (x, y, yrs) in H.items():
    d = sample(x, y, yrs); b, se, t, p = wild_cluster_p(d, 'z', y, 'twoway')
    prim[h] = dict(hypothesis=h, predictor=x, outcome=y, n=len(d), countries=d.country.nunique(), beta=b, se=se,
                   ci_low=b - 1.96 * se, ci_high=b + 1.96 * se, wild_p=p, exp004_beta=EXP004[h])
pv = sorted(prim, key=lambda k: prim[k]['wild_p'])
holm = {}; running = 0
for i, k in enumerate(pv):
    running = max(running, min(1, prim[k]['wild_p'] * (len(pv) - i))); holm[k] = running
for k in prim:
    r = prim[k]; r['holm_p'] = holm[k]
    r['verdict'] = ('successful' if (r['holm_p'] < 0.05 and r['beta'] > 0) else
                    'contrary' if (r['holm_p'] < 0.05 and r['beta'] < 0) else
                    'partial (pending secondary checks)' if (r['beta'] > 0 and r['wild_p'] < 0.10) else 'failed')
PR = pd.DataFrame(prim.values()); say(PR.round(4).to_string(index=False)); PR.to_csv(f'{out}/primary.csv', index=False)

# ---------------- SECONDARY 1-3, 8: alternative definitions and windows ----------------
say('\nSECONDARY 1-3 and 8 (declared; do not change the verdict)')
rows = []
alts = [('H1', 'R2_n56', 'g_next3', range(2000, 2012), 'native 56 industries'),
        ('H1', 'R2_p_domrows', 'g_next3', range(2000, 2012), 'domestic rows, no proportionality'),
        ('H1', 'R2_p', 'g_next3', [2000, 2003, 2006, 2009], 'non-overlapping 3-year windows'),
        ('H2', 'dAMI_n56', 'g_next', range(2001, 2014), 'native 56 industries'),
        ('H2', 'dAMI_p_domrows', 'g_next', range(2001, 2014), 'domestic rows, no proportionality')]
alts += [('H1', f'{k}_p', 'g_next3', range(2000, 2012), f'EXP-006 component {k}') for k in ('SELF', 'RECIP', 'BOUND')]
for h, x, y, yrs, lab in alts:
    d = sample(x, y, yrs); b, se, t, p = wild_cluster_p(d, 'z', y, 'twoway')
    rows.append(dict(hypothesis=h, analysis=lab, predictor=x, n=len(d), beta=b, se=se, wild_p=p))
SE = pd.DataFrame(rows); say(SE.round(4).to_string(index=False)); SE.to_csv(f'{out}/secondary_definitions.csv', index=False)

# ---------------- SECONDARY 4: controls ----------------
say('\nSECONDARY 4: controls (cluster-robust p; country and year effects)')
rows = []
for h, (x, y, yrs) in H.items():
    d = sample(x, y, yrs)
    for c in ['GFCF_share', 'manuf_va_share', 'log_va_per_worker_usd']: d['z_' + c] = (d[c] - d[c].mean()) / d[c].std()
    specs = {'current growth': 'g_t', 'GFCF share': 'z_GFCF_share', 'manufacturing VA share': 'z_manuf_va_share',
             'log VA per worker (USD, current year)': 'z_log_va_per_worker_usd',
             'all of the above': 'g_t + z_GFCF_share + z_manuf_va_share + z_log_va_per_worker_usd'}
    for lab, f in specs.items():
        dd = d.dropna(subset=[c.strip() for c in f.split('+')]).reset_index(drop=True)
        m = smf.ols(f'{y} ~ z + {f} + C(country) + C(year)', data=dd).fit(cov_type='cluster', cov_kwds={'groups': dd.country})
        rows.append(dict(hypothesis=h, control=lab, n=len(dd), beta=m.params['z'], p=m.pvalues['z']))
    m = smf.ols(f'{y} ~ z + C(country) + C(country):year + C(year)', data=d).fit(cov_type='cluster', cov_kwds={'groups': d.country})
    rows.append(dict(hypothesis=h, control='country-specific linear trends', n=len(d), beta=m.params['z'], p=m.pvalues['z']))
    first = d.sort_values('year').groupby('country').log_va_per_worker_usd.first()
    d['init'] = d.country.map(first); d['z_init'] = (d.init - d.init.mean()) / d.init.std()
    m = smf.ols(f'{y} ~ z + z_init + C(year)', data=d).fit(cov_type='cluster', cov_kwds={'groups': d.country})
    rows.append(dict(hypothesis=h, control='initial log VA per worker, year effects only (collinear with country effects)',
                     n=len(d), beta=m.params['z'], p=m.pvalues['z']))
CT = pd.DataFrame(rows); say(CT.round(4).to_string(index=False)); CT.to_csv(f'{out}/secondary_controls.csv', index=False)

# ---------------- SECONDARY 5: temporal-dependence-preserving inference ----------------
say('\nSECONDARY 5: circular shifts within country, and moving-block bootstrap (block length 3)')
rows = []
for h, (x, y, yrs) in H.items():
    d = sample(x, y, yrs); X = design(d, 'z', 'twoway'); yv = d[y].to_numpy(float)
    b0 = np.linalg.lstsq(X, yv, rcond=None)[0][1]
    groups = [np.where(d.country.to_numpy() == c)[0] for c in d.country.unique()]
    L = max(len(g) for g in groups); shifts = []
    for k in range(1, L):
        z = d.z.to_numpy().copy()
        for g in groups: z[g] = np.roll(d.z.to_numpy()[g], k % len(g)) if len(g) > 1 else z[g]
        Xs = X.copy(); Xs[:, 1] = z; shifts.append(np.linalg.lstsq(Xs, yv, rcond=None)[0][1])
    shifts = np.array(shifts); p_shift = (1 + (np.abs(shifts) >= abs(b0)).sum()) / (1 + len(shifts))
    bs = []
    for r in range(1999):
        idx = []
        for g in groups:
            n = len(g); starts = RNG.integers(0, max(n - 2, 1), size=int(np.ceil(n / 3)))
            seq = np.concatenate([g[s:s + 3] for s in starts])[:n]; idx.append(seq)
        idx = np.concatenate(idx); dd = d.iloc[idx].reset_index(drop=True)
        bs.append(np.linalg.lstsq(design(dd, 'z', 'twoway'), dd[y].to_numpy(float), rcond=None)[0][1])
    bs = np.array(bs)
    rows.append(dict(hypothesis=h, beta=b0, n_shifts=len(shifts), circular_shift_p=p_shift, block_boot_se=bs.std(),
                     block_ci_low=np.percentile(bs, 2.5), block_ci_high=np.percentile(bs, 97.5)))
TD = pd.DataFrame(rows); say(TD.round(4).to_string(index=False)); TD.to_csv(f'{out}/secondary_temporal.csv', index=False)

# ---------------- SECONDARY 6: Pesaran CD ----------------
say('\nSECONDARY 6: cross-country residual dependence (Pesaran CD on primary-model residuals)')
for h, (x, y, yrs) in H.items():
    d = sample(x, y, yrs); X = design(d, 'z', 'twoway'); e = d[y].to_numpy(float) - X @ np.linalg.lstsq(X, d[y].to_numpy(float), rcond=None)[0]
    E = pd.DataFrame(dict(c=d.country, t=d.year, e=e)).pivot(index='t', columns='c', values='e')
    N = E.shape[1]; s = 0.0; npairs = 0
    for i in range(N):
        for j in range(i + 1, N):
            ok = E.iloc[:, i].notna() & E.iloc[:, j].notna(); Tij = ok.sum()
            if Tij > 2: s += np.sqrt(Tij) * np.corrcoef(E.iloc[:, i][ok], E.iloc[:, j][ok])[0, 1]; npairs += 1
    CD = np.sqrt(2 / (N * (N - 1))) * s
    say(f'  {h}: CD = {CD:+.2f} (two-sided p = {2*stats.norm.sf(abs(CD)):.3f}); year effects are already in the model')

# ---------------- SECONDARY 7: out-of-sample ----------------
say('\nSECONDARY 7: rolling-origin out-of-sample forecasts (scaling fitted on training data only)')
rows, fc = [], []
for h, (x, y, yrs) in H.items():
    hz = 3 if h == 'H1' else 1
    d = P[P.year.isin(yrs)].dropna(subset=[x, y, 'g_t']).reset_index(drop=True)
    for t0 in range(2005, max(yrs) + 1):
        tr = d[d.year <= t0 - hz]; te = d[d.year == t0]
        te = te[te.country.isin(tr.country.unique())]
        if len(te) == 0 or tr.country.nunique() < 5: continue
        mu, sd = tr[x].mean(), tr[x].std()
        tr = tr.assign(z=(tr[x] - mu) / sd); te = te.assign(z=(te[x] - mu) / sd)
        cm = tr.groupby('country')[y].mean()
        ma = smf.ols(f'{y} ~ C(country) + g_t', data=tr).fit()
        mb = smf.ols(f'{y} ~ C(country) + g_t + z', data=tr).fit()
        fb = ma.predict(te).to_numpy(); fa = mb.predict(te).to_numpy()
        for k, (_, r) in enumerate(te.iterrows()):
            fc.append(dict(hypothesis=h, origin=t0, country=r.country, actual=r[y], f_mean=cm[r.country],
                           f_base=float(fb[k]), f_aug=float(fa[k])))
FC = pd.DataFrame(fc); FC.to_csv(f'{out}/forecasts.csv', index=False)
for h, g in FC.groupby('hypothesis'):
    e_mean, e_base, e_aug = g.actual - g.f_mean, g.actual - g.f_base, g.actual - g.f_aug
    cw = e_base ** 2 - (e_aug ** 2 - (g.f_base - g.f_aug) ** 2)          # Clark-West adjusted difference
    cwt = cw.mean() / (cw.std(ddof=1) / np.sqrt(len(cw)))
    rows.append(dict(hypothesis=h, forecasts=len(g), rmse_country_mean=np.sqrt((e_mean ** 2).mean()),
                     rmse_baseline=np.sqrt((e_base ** 2).mean()), rmse_augmented=np.sqrt((e_aug ** 2).mean()),
                     clark_west_t=cwt, clark_west_p_one_sided=stats.norm.sf(cwt)))
OS = pd.DataFrame(rows); say(OS.round(4).to_string(index=False)); OS.to_csv(f'{out}/secondary_out_of_sample.csv', index=False)
say('  Note: overlapping three-year outcomes make H1 forecast errors serially correlated; the Clark-West t uses an iid variance.')

# ---------------- EXPLORATORY (not in the protocol) ----------------
say('\nEXPLORATORY (not pre-registered): EXP-006 cycle statistics as predictors of H1 outcome')
rows = []
for x in ['R2_cond_start_p', 'C3_simple_p', 'C4_simple_p', 'R2_p']:
    for y, yrs in (('g_next3', range(2000, 2012)), ('g_next', range(2000, 2014))):
        d = sample(x, y, yrs); b, se, t = cluster_t(design(d, 'z', 'twoway'), d[y].to_numpy(float), d.country.to_numpy())
        rows.append(dict(predictor=x, outcome=y, n=len(d), beta=b, se=se, p_cluster=2 * stats.t.sf(abs(t), d.country.nunique() - 1)))
EX = pd.DataFrame(rows); say(EX.round(4).to_string(index=False)); EX.to_csv(f'{out}/exploratory.csv', index=False)
say('\nEXPLORATORY: leave-one-country-out estimates of the primary models, and the five most influential countries')
for h, (x, y, yrs) in H.items():
    d = sample(x, y, yrs); full = cluster_t(design(d, 'z', 'twoway'), d[y].to_numpy(float), d.country.to_numpy())[0]; lo = {}
    for c in d.country.unique():
        e = d[d.country != c].reset_index(drop=True); lo[c] = cluster_t(design(e, 'z', 'twoway'), e[y].to_numpy(float), e.country.to_numpy())[0]
    lo = pd.Series(lo); infl = (lo - full).abs().sort_values(ascending=False)
    say(f'  {h}: full {full:+.3f}; leave-one-out range {lo.min():+.3f} to {lo.max():+.3f}; most influential: ' +
        ', '.join(f'{c} ({lo[c]:+.2f})' for c in infl.index[:5]))
    pd.DataFrame(dict(beta_without=lo)).to_csv(f'{out}/leave_one_out_{h}.csv')
open(f'{out}/replication_log.txt', 'w').write('\n'.join(log))
