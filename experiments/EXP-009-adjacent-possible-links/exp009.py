"""EXP-009: do new cross-border input links form next to existing ones? (economic discovery; C-004)

Usage: python3 exp009.py path/to/wiot_cur.parquet out     (EXP-002's converted current-price world table)

Link i -> j present at year t if the input coefficient a_ij = Z_ij / x_j >= THETA. Only cross-border pairs (i and j in
different countries) are studied: their flows rest on annual trade data rather than on interpolated national structure.
For every pair absent at t, outcome = present at t + 5. Predictor of interest: number of two-step paths i -> k -> j present
at t (the pair is 'adjacent' through k). Controls: out-degree of i and in-degree of j at t, log of the current (sub-threshold)
coefficient, whether j -> i is present, same sector, and period dummies. Logistic regression; out-of-sample check trains on
1965-1990 transitions and tests on 1990 -> 1995 and 1995 -> 2000.
"""
import sys, os, warnings, numpy as np, pandas as pd
import statsmodels.api as sm
warnings.filterwarnings('ignore')
SEC = ['AtB', 'C', 'D15t16', 'D17t19', 'D21t22', 'D23', 'D24', 'D25', 'D26', 'D27t28', 'D29', 'D30t33', 'D34t35',
       'Dnec', 'E', 'F', 'G', 'H', 'I60t63', 'I64', 'J', 'K', 'LtQ']
YEARS = [1965, 1970, 1975, 1980, 1985, 1990, 1995, 2000]


def auc(y, s):
    o = np.argsort(s); r = np.empty(len(s)); r[o] = np.arange(1, len(s) + 1)
    n1 = y.sum(); n0 = len(y) - n1; return float((r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))


if __name__ == '__main__':
    path, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True); pd.set_option('display.width', 250); log = []
    def say(s=''): print(s); log.append(str(s))
    w = pd.read_parquet(path); inter = [c for c in w.columns if '_' in c and c.split('_', 1)[1] in SEC]
    reg = np.array([c.split('_', 1)[0] for c in inter]); sec = np.array([c.split('_', 1)[1] for c in inter])
    A = {}
    for y in YEARS:
        g = w[w.year == y]; Z = g[g.row_country != 'xTOT'][inter].to_numpy(float)
        x = g[g.row_country == 'xTOT'].set_index('row_isic3').loc['xGO', inter].to_numpy(float)
        A[y] = Z / np.maximum(x[None, :], 1e-9)
    cross = reg[:, None] != reg[None, :]; same_sec = sec[:, None] == sec[None, :]
    results = []
    for theta in (1e-3, 1e-4):
        rows = []
        for t0, t1 in zip(YEARS[:-1], YEARS[1:]):
            L0 = A[t0] >= theta; L1 = A[t1] >= theta; Li = L0.astype(float)
            n2 = Li @ Li; np.fill_diagonal(n2, 0)
            cand = cross & ~L0
            I, J = np.where(cand)
            rows.append(pd.DataFrame(dict(period=t0, new=L1[I, J].astype(int), n2=n2[I, J], outdeg=L0.sum(1)[I], indeg=L0.sum(0)[J],
                                          loga=np.log(A[t0][I, J] + 1e-9), recip=L0[J, I].astype(int), same_sector=same_sec[I, J].astype(int))))
        D = pd.concat(rows, ignore_index=True)
        D['log_n2'] = np.log1p(D.n2); D['log_out'] = np.log1p(D.outdeg); D['log_in'] = np.log1p(D.indeg)
        per = pd.get_dummies(D.period, prefix='p', drop_first=True).astype(float)
        base_cols = ['log_out', 'log_in', 'loga', 'recip', 'same_sector']
        Xb = sm.add_constant(pd.concat([D[base_cols], per], axis=1)); Xf = sm.add_constant(pd.concat([D[['log_n2'] + base_cols], per], axis=1))
        mf = sm.Logit(D.new, Xf).fit(disp=0, maxiter=200)
        # out of sample: train on periods up to 1985 (transitions ending by 1990), test on 1990 and 1995 starts
        tr = D.period <= 1985; te = ~tr
        cols_b = ['log_out', 'log_in', 'loga', 'recip', 'same_sector']; cols_f = ['log_n2'] + cols_b
        mb_tr = sm.Logit(D.new[tr], sm.add_constant(D.loc[tr, cols_b])).fit(disp=0, maxiter=200)
        mf_tr = sm.Logit(D.new[tr], sm.add_constant(D.loc[tr, cols_f])).fit(disp=0, maxiter=200)
        pb = mb_tr.predict(sm.add_constant(D.loc[te, cols_b])); pf = mf_tr.predict(sm.add_constant(D.loc[te, cols_f]))
        yte = D.new[te].to_numpy()
        ll = lambda p: float(np.mean(yte * np.log(np.clip(p, 1e-12, 1)) + (1 - yte) * np.log(np.clip(1 - p, 1e-12, 1))))
        # raw association without controls
        raw = D.groupby(D.n2 > 0).new.mean()
        results.append(dict(theta=theta, candidate_pairs=len(D), new_links=int(D.new.sum()), rate_no_paths=raw.get(False, np.nan),
                            rate_with_paths=raw.get(True, np.nan), odds_ratio_log_n2=float(np.exp(mf.params['log_n2'])),
                            ci_low=float(np.exp(mf.conf_int().loc['log_n2', 0])), ci_high=float(np.exp(mf.conf_int().loc['log_n2', 1])),
                            oos_auc_base=auc(yte, pb.to_numpy()), oos_auc_with_paths=auc(yte, pf.to_numpy()),
                            oos_loglik_base=ll(pb), oos_loglik_with_paths=ll(pf)))
        say(f'theta = {theta:g}: {len(D):,} candidate cross-border pairs, {int(D.new.sum()):,} new links over 5-year steps')
        say(mf.summary2().tables[1].loc[['log_n2'] + base_cols, ['Coef.', 'Std.Err.', 'P>|z|']].round(4).to_string())
    Rz = pd.DataFrame(results); say('\nSummary'); say(Rz.round(4).to_string(index=False)); Rz.to_csv(f'{out}/link_formation.csv', index=False)
    say('Note: pairs are not independent (shared exporters and importers); standard errors are optimistic. The out-of-sample AUC and log-likelihood are the more reliable comparison.')
    open(f'{out}/exp009_log.txt', 'w').write('\n'.join(log))
