"""EXP-011: how much of the movement in structural measures is relative prices rather than volumes?

Usage: python3 exp011.py path/to/wiot_cur.parquet path/to/wiot_pyp.parquet path/to/lr_wiod_niot_final.csv out

For country c and year t, with M a measure computed from a world table:
  total change   M(cur_t) - M(cur_{t-1})
  volume part    M(pyp_t) - M(cur_{t-1})   (year t's table valued at t-1 prices)
  price part     M(cur_t) - M(pyp_t)
Measures, all from the world table: global depth T^g and domestic-only depth T^d (output-weighted), foreign share of upstream
stages, and, on the country's balanced augmented domestic block, AMI, relative ascendency, two-step return R2 and the
symmetrised irreversibility of EXP-007. Changes are summed between benchmark years (EXP-001 provenance) so that
interpolated structure is not read year by year.
"""
import sys, os, warnings, numpy as np, pandas as pd
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, '..', d) for d in ('EXP-001-lrwiod-national-depth', 'EXP-003-information-indices-real-tables',
                                                       'EXP-007-irreversibility-and-hierarchy')]
from depth import benchmark_years
from exp003 import nr002_indices, walk_stats
from exp007 import irreversibility
SEC = ['AtB', 'C', 'D15t16', 'D17t19', 'D21t22', 'D23', 'D24', 'D25', 'D26', 'D27t28', 'D29', 'D30t33', 'D34t35',
       'Dnec', 'E', 'F', 'G', 'H', 'I60t63', 'I64', 'J', 'K', 'LtQ']
MEASURES = ['Tg', 'Td', 'foreign_share', 'AMI', 'alpha', 'R2', 'irreversibility']


def load(path):
    d = pd.read_parquet(path); inter = [c for c in d.columns if '_' in c and c.split('_', 1)[1] in SEC]; out = {}
    for y, g in d.groupby('year'):
        Z = g[g.row_country != 'xTOT'][inter].to_numpy(float)
        x = g[g.row_country == 'xTOT'].set_index('row_isic3').loc['xGO', inter].to_numpy(float); out[int(y)] = (Z, x)
    return out, np.array([c.split('_', 1)[0] for c in inter])


def measures(Z, x, reg, countries):
    A = Z / np.maximum(x[None, :], 1e-9); n = len(x); L = np.linalg.inv(np.eye(n) - A); T = L.T @ np.ones(n); res = {}
    for c in countries:
        idx = np.where(reg == c)[0]; w = x[idx] / x[idx].sum()
        Td = np.linalg.inv(np.eye(len(idx)) - A[np.ix_(idx, idx)].T) @ np.ones(len(idx))
        dom = L[np.ix_(idx, idx)].sum(0)
        Zc = Z[np.ix_(idx, idx)]; xc = x[idx]; m = len(idx)
        F = np.zeros((m + 1, m + 1)); F[:m, :m] = Zc; F[:m, m] = np.clip(xc - Zc.sum(1), 0, None); F[m, :m] = np.clip(xc - Zc.sum(0), 0, None)
        ind = nr002_indices(F)
        res[c] = dict(Tg=float(w @ T[idx]), Td=float(w @ Td), foreign_share=float(w @ (T[idx] - dom)) / float(w @ (T[idx] - 1)),
                      AMI=ind['I'], alpha=ind['alpha'], R2=walk_stats(F, kmax=2)['return_k2'], irreversibility=irreversibility(F)[0])
    return res


if __name__ == '__main__':
    cur_p, pyp_p, niot, out = sys.argv[1:5]; os.makedirs(out, exist_ok=True); pd.set_option('display.width', 250); log = []
    def say(s=''): print(s); log.append(str(s))
    cur, reg = load(cur_p); pyp, _ = load(pyp_p); countries = [c for c in dict.fromkeys(reg) if c != 'xROW']
    MC = {y: measures(*cur[y], reg, countries) for y in cur}; MP = {y: measures(*pyp[y], reg, countries) for y in pyp if y - 1 in cur}
    rows = []
    for y in sorted(MP):
        for c in countries:
            for k in MEASURES:
                rows.append(dict(country=c, year=y, measure=k, total=MC[y][c][k] - MC[y - 1][c][k],
                                 volume=MP[y][c][k] - MC[y - 1][c][k], price=MC[y][c][k] - MP[y][c][k]))
    A = pd.DataFrame(rows); A.to_csv(f'{out}/annual_decomposition.csv', index=False)
    bm = benchmark_years(pd.read_csv(niot)).reset_index(); bm = bm[bm.benchmark]
    iv = []
    for c, g in bm.groupby('country'):
        yrs = sorted(g.year)
        for s, t in zip(yrs[:-1], yrs[1:]):
            sub = A[(A.country == c) & (A.year > s) & (A.year <= t)]
            for k, gk in sub.groupby('measure'):
                iv.append(dict(country=c, from_year=s, to_year=t, measure=k, total=gk.total.sum(), volume=gk.volume.sum(), price=gk.price.sum()))
    I = pd.DataFrame(iv); I.to_csv(f'{out}/benchmark_interval_decomposition.csv', index=False)
    say('X1. Between consecutive benchmark years: variance of the price and volume components of change')
    say('    component_variance_ratio_price = var(price) / (var(price) + var(volume)): a NORMALISED COMPONENT-VARIANCE RATIO.')
    say('    It is not a share of var(total), because var(total) = var(price) + var(volume) + 2 cov(price, volume) and the')
    say('    covariance is not zero. The additive attribution below splits the covariance equally (one convention among several):')
    say('    contrib_price = (var(price) + cov) / var(total), contrib_volume = (var(volume) + cov) / var(total); they sum to one and')
    say('    either can be negative. sign_agree = share of intervals where the volume part has the sign of the total.')
    rows = []
    for k, g in I.groupby('measure'):
        vp, vv, vt, cv = g.price.var(), g.volume.var(), g.total.var(), g.price.cov(g.volume)
        rows.append(dict(measure=k, intervals=len(g), var_total=vt, var_price=vp, var_volume=vv, cov_price_volume=cv,
                         identity_error=vt - (vp + vv + 2 * cv), component_variance_ratio_price=vp / (vp + vv),
                         contrib_price_equal_cov_split=(vp + cv) / vt, contrib_volume_equal_cov_split=(vv + cv) / vt,
                         corr_price_volume=g.price.corr(g.volume), sign_agree=float((np.sign(g.volume) == np.sign(g.total)).mean()),
                         median_abs_total=g.total.abs().median(), median_abs_price=g.price.abs().median()))
    X1 = pd.DataFrame(rows)
    say(X1.drop(columns=['var_total', 'var_price', 'var_volume', 'cov_price_volume', 'identity_error']).round(3).to_string(index=False))
    say(f'    max |var(total) - var(price) - var(volume) - 2 cov| = {X1.identity_error.abs().max():.2e}')
    X1.to_csv(f'{out}/X1_price_volume_variance.csv', index=False)
    say('\nX2. Canada between benchmark years')
    say(I[I.country == 'CAN'].pivot_table(index=['from_year', 'to_year'], columns='measure', values=['volume', 'price']).round(4).to_string())
    open(f'{out}/exp011_log.txt', 'w').write('\n'.join(log))
