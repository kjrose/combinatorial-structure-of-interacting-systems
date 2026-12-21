"""EXP-007: time-reversal asymmetry, circulation and hierarchy of real flow networks (R-002; roadmap section 3).

Usage (from this folder, after EXP-001 to EXP-006 have been run):
  python3 exp007.py path/to/lr_wiod_niot_final.csv path/to/wiot_cur.parquet out

For a balanced flow table P (boundary-augmented domestic table of EXP-003, or the world table):
  irreversibility  sigma = sum_{P_ij>0, P_ji>0} P_ij log(P_ij / P_ji)   = D_KL(P || P^T) on the mutually positive support
  net-flow share   nu = sum |P_ij - P_ji| / 2   (share of flow that is one-directional)
  Hodge split of the net flow D_ij = P_ij - P_ji on the complete graph: gradient part h_i - h_j with h = row means of D
  (least-squares potential), remainder = circulation; gradient share = ||grad||^2 / ||D||^2.
  MacKay-Johnson-Sansom trophic levels on internal flows W: (diag(u) - W - W^T) h = v, u = in + out strength,
  v = in - out strength; incoherence F0 = sum W_ij (h_j - h_i - 1)^2 / sum W_ij.
"""
import sys, os, warnings, numpy as np, pandas as pd
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, '..', d) for d in ('EXP-001-lrwiod-national-depth', 'EXP-003-information-indices-real-tables',
                                                       'EXP-004-ami-and-growth', 'EXP-006-return-probability-decomposition')]
from depth import tables
from exp003 import augmented
from exp004 import cluster_t, design, bh
from exp006 import GROUPS, aggregate_F

SEC = ['AtB', 'C', 'D15t16', 'D17t19', 'D21t22', 'D23', 'D24', 'D25', 'D26', 'D27t28', 'D29', 'D30t33', 'D34t35',
       'Dnec', 'E', 'F', 'G', 'H', 'I60t63', 'I64', 'J', 'K', 'LtQ']


def irreversibility(F):
    """Headline: symmetrised divergence  sigma_JS = KL(P || M) + KL(P^T || M) = 2 KL(P || M), M = (P + P^T)/2.
    Always finite, zero iff P is symmetric, and non-increasing under any coarse-graining applied to both ends
    (data-processing inequality). Secondary: KL(P || P^T) restricted to the mutually positive support, which is not
    monotone because one-way flows make the unrestricted divergence infinite."""
    P = F / F.sum(); M = (P + P.T) / 2; m = P > 0
    js = 2 * float((P[m] * np.log(P[m] / M[m])).sum())
    mm = (P > 0) & (P.T > 0)
    return js, float(P[(P > 0) & (P.T == 0)].sum()), float((P[mm] * np.log(P[mm] / P.T[mm])).sum())


def hodge(F):
    P = F / F.sum(); D = P - P.T; n = len(P)
    h = D.mean(1)                                      # least-squares potential on the complete graph
    G = h[:, None] - h[None, :]; tot = (D ** 2).sum()
    return dict(net_share=float(np.abs(D).sum() / 2), gradient_share=float((G ** 2).sum() / tot) if tot > 0 else np.nan, potential=h)


def mackay(W):
    W = W.copy(); np.fill_diagonal(W, 0)
    sin, sout = W.sum(0), W.sum(1); u = sin + sout; v = sin - sout
    Lam = np.diag(u) - W - W.T
    h = np.linalg.lstsq(Lam, v, rcond=None)[0]; h -= h.min()
    F0 = float((W * (h[None, :] - h[:, None] - 1) ** 2).sum() / W.sum())
    return h, F0


def all_measures(F):
    s, zero, klm = irreversibility(F); hd = hodge(F); n = len(F) - 1
    h, F0 = mackay(F[:n, :n]); hi = hodge(F[:n, :n])
    return dict(irreversibility=s, kl_mutual_support=klm, zero_mass=zero, net_share=hd['net_share'], gradient_share=hd['gradient_share'],
                internal_net_share=hi['net_share'], internal_gradient_share=hi['gradient_share'],
                mackay_incoherence=F0, mackay_level_range=float(h.max() - h.min()))


if __name__ == '__main__':
    niot, wiot, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True); pd.set_option('display.width', 250); log = []
    def say(s=''): print(s); log.append(str(s))
    d = pd.read_csv(niot); rows = []
    for c, y, t in tables(d):
        F, Ad, x = augmented(t); row = dict(country=c, year=y, **all_measures(F))
        for k, gm in GROUPS.items():
            row[f'irreversibility_{k}'] = irreversibility(aggregate_F(F, gm))[0]
        rows.append(row)
    R = pd.DataFrame(rows)
    H3 = pd.read_csv(os.path.join(HERE, '..', 'EXP-003-information-indices-real-tables', 'out', 'history_national.csv'))
    E1 = pd.read_csv(os.path.join(HERE, '..', 'EXP-001-lrwiod-national-depth', 'out', 'country_year_measures.csv'))
    E6 = pd.read_csv(os.path.join(HERE, '..', 'EXP-006-return-probability-decomposition', 'out', 'components_all_tables.csv'))
    R = R.merge(H3[['country', 'year', 'benchmark', 'aug_I', 'aug_alpha', 'aug_S', 'aug_H', 'GO_over_boundary', 'rho_Ad',
                    'return_k2', 'second_eigenvalue', 'max_supplier_share', 'int_I']], on=['country', 'year'])
    R = R.merge(E1[['country', 'year', 'T_xsd', 'Td_xsd', 'dom_stage_share', 'incoherence']], on=['country', 'year'])
    R = R.merge(E6[['country', 'year', 'SELF', 'RECIP', 'BOUND']], on=['country', 'year'])
    R['irreversibility_23'] = R.irreversibility
    R.to_csv(f'{out}/measures_all_tables.csv', index=False); B = R[R.benchmark]

    say('V1. Coarse-graining never increases the symmetrised irreversibility (data-processing inequality); checked on all 900 tables')
    ok = bool(((R.irreversibility_12 <= R.irreversibility_23 + 1e-12) & (R.irreversibility_6 <= R.irreversibility_12 + 1e-12) &
               (R.irreversibility_3 <= R.irreversibility_6 + 1e-12)).all())
    say(f'  monotone along 23 -> 12 -> 6 -> 3 in every table: {ok};  tables with zero-mass one-way flows: {(R.zero_mass > 0).mean():.1%}')
    say('  median irreversibility by resolution: ' + ', '.join(f'{k}: {B[f"irreversibility_{k}"].median():.4f}' for k in (23, 12, 6, 3)))

    say(f'  balanced augmented tables are divergence-free, so their net flow has no gradient part: max gradient share over 900 tables = {R.gradient_share.abs().max():.1e}')
    say('\nV2. Distributions across 283 benchmark tables')
    say(f"  Spearman(symmetrised, mutual-support KL) = {B.irreversibility.rank().corr(B.kl_mutual_support.rank()):.2f}")
    say(B[['irreversibility', 'kl_mutual_support', 'net_share', 'internal_net_share', 'internal_gradient_share', 'mackay_incoherence']]
        .describe().loc[['min', '50%', 'max']].round(4).to_string())

    say('\nV3. Does the new family add a dimension? Spearman with existing indices, and PCA with and without it')
    new = ['irreversibility', 'internal_gradient_share', 'mackay_incoherence']
    old = ['aug_I', 'aug_S', 'GO_over_boundary', 'T_xsd', 'Td_xsd', 'dom_stage_share', 'rho_Ad', 'incoherence', 'return_k2',
           'second_eigenvalue', 'max_supplier_share']
    Csp = B[new + old].rank().corr().loc[new, old]; say(Csp.round(2).to_string()); Csp.to_csv(f'{out}/V3_spearman.csv')
    def pr(cols):
        Z = (B[cols] - B[cols].mean()) / B[cols].std(); w = np.linalg.eigvalsh(np.corrcoef(Z.T)); return w.sum() ** 2 / (w ** 2).sum()
    say(f'  participation ratio: existing 11 indices {pr(old):.2f};  plus the 3 new {pr(old + new):.2f}')
    Xo = np.column_stack([np.ones(len(B))] + [(B[c] - B[c].mean()) / B[c].std() for c in old])
    for c in new:
        beta, *_ = np.linalg.lstsq(Xo, B[c], rcond=None); e = B[c] - Xo @ beta
        say(f'  R^2 of {c} on the 11 existing indices: {1 - e.var() / B[c].var():.2f}')

    say('\nV4. History at benchmark years')
    for c in ['CAN', 'USA', 'MEX']:
        g = B[B.country == c]
        if c == 'USA': g = g[g.year % 5 == 0]
        say(c); say(g[['year', 'irreversibility', 'net_share', 'internal_gradient_share', 'mackay_incoherence']].round(4).to_string(index=False))
    ch = []
    for c, g in B.groupby('country'):
        g = g.set_index('year'); pre = [y for y in g.index if y < 1995]
        if 1995 not in g.index or not pre: continue
        y0 = 1990 if 1990 in g.index else max(pre)
        ch.append(dict(country=c, d_irrev_per_year=(g.loc[1995, 'irreversibility'] - g.loc[y0, 'irreversibility']) / (1995 - y0),
                       d_internal_gradient_per_year=(g.loc[1995, 'internal_gradient_share'] - g.loc[y0, 'internal_gradient_share']) / (1995 - y0)))
    CH = pd.DataFrame(ch).sort_values('d_irrev_per_year'); CH.to_csv(f'{out}/V4_change_1990_1995.csv', index=False)
    for k, lab in (('d_irrev_per_year', 'irreversibility (1 = largest fall)'), ('d_internal_gradient_per_year', 'internal gradient share (1 = largest rise)')):
        rk = CH[k].rank(ascending=(k == 'd_irrev_per_year'))
        say(f'  {lab}, 1990 (or last pre-1995 benchmark) to 1995 per year: Canada {CH.set_index("country").loc["CAN", k]:+.4f}, '
            f'rank {int(rk[CH.country == "CAN"].iloc[0])} of {len(CH)}')

    say('\nV5. World table, every year')
    w = pd.read_parquet(wiot); inter = [c for c in w.columns if '_' in c and c.split('_', 1)[1] in SEC]; wr = []
    for y, g in w.groupby('year'):
        body = g[g.row_country != 'xTOT']; Z = body[inter].to_numpy(float)
        x = g[g.row_country == 'xTOT'].set_index('row_isic3').loc['xGO', inter].to_numpy(float); n = len(x)
        F = np.zeros((n + 1, n + 1)); F[:n, :n] = Z; F[:n, n] = np.clip(x - Z.sum(1), 0, None); F[n, :n] = np.clip(x - Z.sum(0), 0, None)
        s, _, _ = irreversibility(F); hd = hodge(F); hi = hodge(F[:n, :n]); _, F0 = mackay(Z)
        wr.append(dict(year=int(y), irreversibility=s, net_share=hd['net_share'],
                       internal_gradient_share=hi['gradient_share'], mackay_incoherence=F0))
    W = pd.DataFrame(wr); W.to_csv(f'{out}/V5_world.csv', index=False); say(W[W.year % 5 == 0].round(4).to_string(index=False))

    say('\nV6. Exploratory: irreversibility and internal gradient share as growth predictors (EXP-004 sample, country and year effects)')
    S = pd.read_csv(os.path.join(HERE, '..', 'EXP-004-ami-and-growth', 'out', 'analysis_sample.csv')).merge(
        R[['country', 'year'] + new], on=['country', 'year'])
    rows = []
    for p in new:
        for y in ('g_next', 'g_next3'):
            dd = S.dropna(subset=[p, y]).reset_index(drop=True); dd['z'] = (dd[p] - dd[p].mean()) / dd[p].std()
            b, se, t = cluster_t(design(dd, 'z', 'twoway'), dd[y].to_numpy(float), dd.country.to_numpy())
            from scipy import stats
            rows.append(dict(predictor=p, outcome=y, n=len(dd), beta=b, se=se, p=2 * stats.t.sf(abs(t), dd.country.nunique() - 1)))
    G6 = pd.DataFrame(rows); G6['q_BH'] = bh(G6.p); say(G6.round(3).to_string(index=False)); G6.to_csv(f'{out}/V6_growth_exploratory.csv', index=False)
    open(f'{out}/exp007_log.txt', 'w').write('\n'.join(log))
