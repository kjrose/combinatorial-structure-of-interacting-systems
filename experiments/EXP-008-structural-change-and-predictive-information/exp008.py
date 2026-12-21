"""EXP-008: how fast does structure change, and how much of one table's routing predicts the next (R-001)?

Usage: python3 exp008.py path/to/lr_wiod_niot_final.csv out      (after EXP-001 and EXP-003)

VALIDATION. Every quantity below treats a balanced augmented domestic table (EXP-003) as a probability law. A table is
VALID only if every cell is finite and non-negative and the total is positive. Signed tables (negative value added,
negative final demand or negative inventory change put a negative cell in the boundary row or column) are NOT repaired
in the primary analysis: they are excluded, and every pair involving one is excluded. A documented sensitivity version
repairs them by setting negative cells to zero and renormalising (the repaired table is no longer balanced); it is
reported separately, never mixed into the primary counts.

For valid tables P_s (earlier) and P_t (later) with row margins r, column (destination) margins c and routing Q = P / r:
  change      JS(P_s, P_t): Jensen-Shannon divergence of the joint laws (nats; 0 = identical; at most log 2)
  AMI         I_t = I(P_t)
  smoothed historical routing  Qs~ = (1 - eps) Q_s + eps c_s, eps = 1e-3
  routing error      D_route = sum_i r_t(i) KL(Q_t(i,.) || Qs~(i,.))
  marginal shift     D_marg  = KL(c_t || c_s)
  HISTORICAL-BASELINE GAIN  PI_hist = sum_ij P_t(i,j) log(Qs~(j|i) / c_s(j))  = I_t + D_marg - D_route
        the out-of-sample log-loss saving from forecasting destinations with last table's routing instead of last
        table's destination margin. A legitimate forecast benchmark, but NOT a share of I_t: the ratio PI_hist / I_t
        can exceed one (when the margins shift) or be negative.
  CURRENT-MARGINAL SCORE   PI_cur = sum_ij P_t(i,j) log(Qs~(j|i) / c_t(j)) = I_t - D_route   (<= I_t)
  PERSISTENCE              PI_cur / I_t: at most one, possibly negative, undefined (NaN) when I_t = 0. It uses the
        current margin as comparator, which is not available at forecast time; it is a descriptive score, not a
        percentage of future structure that could have been predicted.
Support: Qs~ > 0 wherever c_s > 0, so the terms are finite iff c_s(j) > 0 for every destination j used at t; pairs
violating this are flagged and their PI terms set to NaN. New links (P_t > 0 where P_s = 0) are counted.
"""
import warnings; warnings.filterwarnings("ignore")
import sys, os, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, '..', d) for d in ('EXP-001-lrwiod-national-depth', 'EXP-003-information-indices-real-tables')]
from depth import tables, benchmark_years
from exp003 import augmented, nr002_indices
EPS = 1e-3


def is_valid(P):
    return bool(np.all(np.isfinite(P)) and (P >= 0).all() and P.sum() > 0)


def repair(F):
    """Sensitivity only: negative cells set to zero, then renormalised (no longer balanced)."""
    G = np.where(F < 0, 0.0, F); return G / G.sum()


def _kl(a, b):
    m = a > 0
    if np.any(b[m] <= 0): return np.inf
    return float((a[m] * np.log(a[m] / b[m])).sum())


def js(P, R):
    if not (is_valid(P) and is_valid(R)): raise ValueError('JS needs two valid probability tables')
    P, R = P / P.sum(), R / R.sum(); M = (P + R) / 2
    return 0.5 * _kl(P, M) + 0.5 * _kl(R, M)


def ami(P):
    r, c = P.sum(1), P.sum(0); return _kl(P.ravel(), np.outer(r, c).ravel())


def pi_terms(Ps, Pt, eps=EPS):
    """All predictive-information terms for valid tables; see the module docstring."""
    if not (is_valid(Ps) and is_valid(Pt)): raise ValueError('predictive information needs two valid probability tables')
    Ps, Pt = Ps / Ps.sum(), Pt / Pt.sum()
    rs, cs, rt, ct = Ps.sum(1), Ps.sum(0), Pt.sum(1), Pt.sum(0)
    Qs = np.divide(Ps, rs[:, None], out=np.tile(cs, (len(rs), 1)), where=rs[:, None] > 0)   # unseen origin: use the margin
    Qs_t = (1 - eps) * Qs + eps * cs[None, :]
    Qt = np.divide(Pt, rt[:, None], out=np.zeros_like(Pt), where=rt[:, None] > 0)
    I_t = ami(Pt); new_links = int(((Pt > 0) & (Ps <= 0)).sum())
    support_ok = not np.any((ct > 0) & (cs <= 0))
    if not support_ok:
        return dict(AMI_t=I_t, D_marg=np.inf, D_route=np.nan, PI_hist=np.nan, PI_cur=np.nan, persistence=np.nan,
                    hist_gain_over_AMI=np.nan, support_ok=False, new_links=new_links)
    D_marg = _kl(ct, cs)
    D_route = float(sum(rt[i] * _kl(Qt[i], Qs_t[i]) for i in range(len(rt)) if rt[i] > 0))
    m = Pt > 0
    PI_hist = float((Pt[m] * np.log(Qs_t[m] / np.broadcast_to(cs[None, :], Pt.shape)[m])).sum())
    PI_cur = float((Pt[m] * np.log(Qs_t[m] / np.broadcast_to(ct[None, :], Pt.shape)[m])).sum())
    pos = I_t > 1e-15
    return dict(AMI_t=I_t, D_marg=D_marg, D_route=D_route, PI_hist=PI_hist, PI_cur=PI_cur,
                persistence=PI_cur / I_t if pos else np.nan, hist_gain_over_AMI=PI_hist / I_t if pos else np.nan,
                support_ok=True, new_links=new_links)


def predictive_information(Ps, Pt):
    """Historical-baseline gain PI_hist (kept under its old name for the tests)."""
    return pi_terms(Ps, Pt)['PI_hist']


def pair_rows(T, bm):
    rows = []
    for c, g in bm.groupby('country'):
        yrs = sorted(g.year); src = g.set_index('year').main_source
        for s_, t in zip(yrs[:-1], yrs[1:]):
            Ps, Pt = T[(c, s_)], T[(c, t)]
            base = dict(country=c, from_year=s_, to_year=t, gap=t - s_, same_source=src[s_] == src[t], crosses_1995=(s_ < 1995 <= t),
                        valid_from=is_valid(Ps), valid_to=is_valid(Pt))
            if base['valid_from'] and base['valid_to']:
                base.update(js=js(Ps, Pt), **pi_terms(Ps, Pt))
            rows.append(base)
    return pd.DataFrame(rows)


def report(R, say, label):
    V = R[R.valid_from & R.valid_to & R.support_ok.fillna(False).astype(bool)]
    say(f'\n==== {label}: {len(V)} usable pairs of {len(R)} ====')
    say('W1. Consecutive measured tables by gap: JS, routing error, persistence (= 1 - D_route / AMI_t), historical gain / AMI_t')
    say(V.groupby('gap')[['js', 'D_route', 'persistence', 'hist_gain_over_AMI']].agg(['count', 'median']).round(4).to_string())
    a = V[V.gap == 1]
    say(f'W2. Annual pairs ({len(a)}, {a.country.nunique()} countries): median JS {a.js.median():.5f}; median D_route {a.D_route.median():.5f}; '
        f'median persistence {a.persistence.median():.4f} (10th pct {a.persistence.quantile(.1):.4f}); '
        f'median PI_hist / AMI_t {a.hist_gain_over_AMI.median():.4f}; pairs with PI_hist / AMI_t > 1: {(V.hist_gain_over_AMI > 1).sum()} of {len(V)}')
    say(f'    identity check, max |PI_hist - (AMI_t + D_marg - D_route)| = {np.abs(V.PI_hist - (V.AMI_t + V.D_marg - V.D_route)).max():.2e}; '
        f'max |PI_cur - (AMI_t - D_route)| = {np.abs(V.PI_cur - (V.AMI_t - V.D_route)).max():.2e}')
    five = V[V.gap.between(4, 6)].copy(); can = five[(five.country == 'CAN') & (five.from_year == 1990)]
    say('W3. Canada 1990 -> 1995 against other pairs with a gap of 4-6 years')
    if len(can):
        can = can.iloc[0]
        for lab, ref in (('all 4-6-year pairs', five), ('pairs crossing 1995 with a source change', five[five.crosses_1995 & ~five.same_source]),
                         ('pairs within one source', five[five.same_source])):
            ref = ref[~((ref.country == 'CAN') & (ref.from_year == 1990))]
            say(f'  {lab} (n = {len(ref)}): JS {can.js:.4f} above {(ref.js < can.js).mean():.0%}; '
                f'routing error {can.D_route:.4f} above {(ref.D_route < can.D_route).mean():.0%}; '
                f'persistence {can.persistence:.3f} below {(ref.persistence > can.persistence).mean():.0%}')
    say('  Canada, all consecutive benchmark pairs:')
    say(V[V.country == 'CAN'][['from_year', 'to_year', 'js', 'AMI_t', 'D_marg', 'D_route', 'PI_hist', 'PI_cur', 'persistence', 'same_source']].round(4).to_string(index=False))
    g5 = V[V.gap == 5]
    say('W4. JS for gap-5 pairs, by whether the source changes')
    say(g5.groupby(~g5.same_source).js.describe()[['count', '50%', 'max']].rename(index={False: 'same source', True: 'source changes'}).round(4).to_string())
    us = V[V.country == 'USA'].sort_values('js', ascending=False).head(5)
    say('W5. US series (every year measured): largest five JS jumps')
    say(us[['from_year', 'to_year', 'js', 'D_route', 'persistence']].round(5).to_string(index=False))
    return V


if __name__ == '__main__':
    niot, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True); pd.set_option('display.width', 250); log = []
    def say(s=''): print(s); log.append(str(s))
    d = pd.read_csv(niot); bm = benchmark_years(d).reset_index()
    T, TR, bad = {}, {}, []
    for c, y, t in tables(d):
        F, _, _ = augmented(t)
        if F.shape[0] != 24: continue
        T[(c, y)] = F / F.sum(); TR[(c, y)] = repair(F)
        if not is_valid(F): bad.append(dict(country=c, year=y, n_negative_cells=int((F < 0).sum()),
                                           negative_mass_share=float(-F[F < 0].sum() / np.abs(F).sum()),
                                           benchmark=bool(((bm.country == c) & (bm.year == y) & bm.benchmark).any())))
    B = pd.DataFrame(bad); B.to_csv(f'{out}/invalid_tables.csv', index=False)
    bm = bm[bm.benchmark & bm.apply(lambda r: (r.country, r.year) in T, axis=1)]
    say(f'Validation: {len(B)} of {len(T)} augmented tables are signed (a negative cell) and are not probability laws; '
        f'{int(B.benchmark.sum()) if len(B) else 0} of them are benchmark tables. Listed in invalid_tables.csv.')
    if len(B): say(B[B.benchmark].round(5).to_string(index=False))
    R = pair_rows(T, bm); R.to_csv(f'{out}/pairs.csv', index=False)
    say(f'Pairs excluded because a table is signed: {int((~(R.valid_from & R.valid_to)).sum())}; '
        f'pairs with a support violation: {int((R.support_ok == False).sum())}')
    V = report(R, say, 'PRIMARY (signed tables excluded)')
    RS = pair_rows(TR, bm); RS.to_csv(f'{out}/pairs_repaired_sensitivity.csv', index=False)
    report(RS, say, 'SENSITIVITY (negative cells set to zero and renormalised)')
    open(f'{out}/exp008_log.txt', 'w').write('\n'.join(log))
