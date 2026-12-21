"""EXP-008: how fast does structure change, and how much of AMI is predictive across time (R-001)?
import warnings; warnings.filterwarnings("ignore")

Usage: python3 exp008.py path/to/lr_wiod_niot_final.csv out      (after EXP-001 and EXP-003)

For two measured tables of one country, P_s (earlier) and P_t (later), both the balanced augmented domestic tables of EXP-003:
  change          JS(P_s, P_t), Jensen-Shannon divergence of the joint flow distributions (nats; 0 = identical, max log 2)
  in-sample AMI   I(P_t)
  predictive information  PI = sum_ij P_t(i,j) log( Qs~(j|i) / c_s(j) ), the log-loss saving at t from predicting each unit's
                  destination with last table's conditional law rather than last table's destination margin (R-001's
                  log-optimal value of the source as a signal, evaluated out of sample). Qs~ = (1 - eps) Q_s + eps c_s, eps = 1e-3,
                  so that links absent at s do not give infinite loss.
  persistence     PI / I(P_t): the share of this year's AMI already usable from the earlier table.
"""
import sys, os, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, '..', d) for d in ('EXP-001-lrwiod-national-depth', 'EXP-003-information-indices-real-tables')]
from depth import tables, benchmark_years
from exp003 import augmented, nr002_indices
EPS = 1e-3


def js(P, R):
    M = (P + R) / 2
    kl = lambda A: float((A[A > 0] * np.log(A[A > 0] / M[A > 0])).sum())
    return 0.5 * kl(P) + 0.5 * kl(R)


def predictive_information(Ps, Pt):
    rs = Ps.sum(1); cs = Ps.sum(0); Qs = Ps / np.maximum(rs[:, None], 1e-300)
    Qt = (1 - EPS) * Qs + EPS * cs[None, :]; m = Pt > 0
    return float((Pt[m] * np.log(Qt[m] / np.broadcast_to(cs[None, :], Pt.shape)[m])).sum())


if __name__ == '__main__':
    niot, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True); pd.set_option('display.width', 250); log = []
    def say(s=''): print(s); log.append(str(s))
    d = pd.read_csv(niot); bm = benchmark_years(d).reset_index()
    T = {}
    for c, y, t in tables(d):
        F, _, _ = augmented(t)
        if F.shape[0] == 24: T[(c, y)] = F / F.sum()
    bm = bm[bm.benchmark & bm.apply(lambda r: (r.country, r.year) in T, axis=1)]
    rows = []
    for c, g in bm.groupby('country'):
        yrs = sorted(g.year)
        for s, t in zip(yrs[:-1], yrs[1:]):
            Ps, Pt = T[(c, s)], T[(c, t)]; I_t = nr002_indices(Pt)['I']; pi = predictive_information(Ps, Pt)
            src = g.set_index('year').main_source
            rows.append(dict(country=c, from_year=s, to_year=t, gap=t - s, js=js(Ps, Pt), AMI_t=I_t, predictive_information=pi,
                             persistence=pi / I_t, same_source=src[s] == src[t], crosses_1995=(s < 1995 <= t)))
    R = pd.DataFrame(rows); R.to_csv(f'{out}/pairs.csv', index=False)

    say('W1. Consecutive measured tables: change and predictive persistence by gap')
    say(R.groupby('gap')[['js', 'persistence']].agg(['count', 'median']).round(4).to_string())
    a = R[R.gap == 1]
    say(f'\nW2. Annual pairs ({len(a)}, {a.country.nunique()} countries): median JS {a.js.median():.5f}; '
        f'median persistence {a.persistence.median():.3f}; 10th percentile {a.persistence.quantile(.1):.3f}')

    say('\nW3. Canada 1990 -> 1995 against other pairs with a gap of 4-6 years')
    five = R[R.gap.between(4, 6)].copy()
    can = five[(five.country == 'CAN') & (five.from_year == 1990)].iloc[0]
    for lab, ref in (('all 4-6-year pairs', five), ('pairs crossing 1995 with a source change', five[five.crosses_1995 & ~five.same_source]),
                     ('pairs within one source', five[five.same_source])):
        ref = ref[~((ref.country == 'CAN') & (ref.from_year == 1990))]
        say(f'  {lab} (n = {len(ref)}): Canada JS {can.js:.4f} is above {(ref.js < can.js).mean():.0%} of them; '
            f'persistence {can.persistence:.3f} is below {(ref.persistence > can.persistence).mean():.0%} of them')
    can_all = R[R.country == 'CAN'][['from_year', 'to_year', 'js', 'persistence', 'same_source']]
    say('  Canada, all consecutive benchmark pairs:'); say(can_all.round(4).to_string(index=False))

    say('\nW4. Is the source change itself a large structural jump? JS for gap-5 pairs, by whether the source changes')
    g5 = R[R.gap == 5]
    say(g5.groupby(~g5.same_source).js.describe()[['count', '50%', 'max']].rename(index={False: 'same source', True: 'source changes'}).round(4).to_string())

    say('\nW5. Annual change across the US series (every year measured): largest five JS jumps')
    us = R[(R.country == 'USA')].sort_values('js', ascending=False).head(5)
    say(us[['from_year', 'to_year', 'js', 'persistence']].round(5).to_string(index=False))
    open(f'{out}/exp008_log.txt', 'w').write('\n'.join(log))
