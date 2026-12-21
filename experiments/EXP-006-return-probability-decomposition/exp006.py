"""EXP-006: structural decomposition of the two-step return probability.

Usage (from this folder, after EXP-001, EXP-002's conversion, EXP-003 and EXP-004 have been run):
  python3 exp006.py path/to/lr_wiod_niot_final.csv path/to/wiot_cur.parquet out

Notation (balanced boundary-augmented domestic table F of EXP-003; V = industries, B = boundary node):
  P = F / sum(F), pi_i = row sums of P (= column sums), Q_ij = P_ij / pi_i.
  R2 = sum_{i in V} pi_i (Q^2)_ii  (EXP-003 return_k2) = SELF + RECIP + BOUND, where
    SELF  = sum_{i in V} pi_i Q_ii^2
    RECIP = sum_{i != j in V} pi_i Q_ij Q_ji
    BOUND = sum_{i in V} pi_i Q_iB Q_Bi
Since pi_i Q_ij Q_ji = P_ij P_ji / pi_j, every term is a function of P only.
"""
import sys, os, itertools, warnings, numpy as np, pandas as pd
warnings.filterwarnings('ignore', category=RuntimeWarning)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, '..', d) for d in ('EXP-001-lrwiod-national-depth', 'EXP-003-information-indices-real-tables',
                                                       'EXP-004-ami-and-growth')]
from depth import tables
from exp003 import augmented, nr002_indices
from exp004 import wild_cluster_p, cluster_t, design, bh
import statsmodels.formula.api as smf

GROUPS = {12: [0, 1, 2, 2, 2, 3, 4, 4, 3, 5, 6, 6, 6, 2, 7, 7, 8, 8, 9, 9, 10, 10, 11],
          6: [0, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 4, 4, 4, 4, 5, 5, 5],
          3: [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2]}
MANUF = list(range(2, 14))                         # D15t16 .. Dnec in the 23-sector order


def walk(F):
    P = F / F.sum(); pi = P.sum(1); Q = P / pi[:, None]; return P, pi, Q


def components(F):
    """F: (n+1)x(n+1) with the boundary last. Returns the decomposition and the walk variants."""
    P, pi, Q = walk(F); n = len(F) - 1; V = slice(0, n)
    Q2 = Q @ Q
    R2 = float((pi[V] * np.diag(Q2)[V]).sum())
    self_ = float((pi[V] * np.diag(Q)[V] ** 2).sum())
    QV = Q[:n, :n]; off = QV * QV.T; np.fill_diagonal(off, 0)
    recip = float((pi[V][:, None] * off).sum())
    bound = float((pi[V] * Q[:n, n] * Q[n, :n]).sum())
    piV = pi[V].sum()
    stay2 = float((pi[V][:, None] * QV * QV.sum(1)[None, :]).sum())        # P(X1 in V, X2 in V, X0 in V)
    # internal-only row-normalised walk, started from its own row-flow distribution
    Zi = F[:n, :n]; qi = Zi / Zi.sum(1, keepdims=True); wi = Zi.sum(1) / Zi.sum()
    R2_internal = float((wi * np.diag(qi @ qi)).sum())
    # substochastic walk (boundary terminates): output coefficients, started from output shares
    x = F[:n].sum(1); Bm = Zi / x[:, None]; R2_sub = float(((x / x.sum()) * np.diag(Bm @ Bm)).sum())
    # symmetric / antisymmetric identity for the reciprocal term (balanced table)
    S = (P[:n, :n] + P[:n, :n].T) / 2; D = (P[:n, :n] - P[:n, :n].T) / 2
    iu = np.triu_indices(n, 1); w = 1 / pi[:n][iu[0]] + 1 / pi[:n][iu[1]]
    recip_sym = float(((S[iu] ** 2 - D[iu] ** 2) * w).sum()); recip_symbound = float(((S[iu] ** 2) * w).sum())
    return dict(R2=R2, SELF=self_, RECIP=recip, BOUND=bound, R2_cond_start=R2 / piV,
                R2_cond_stay=(self_ + recip) / stay2 if stay2 > 0 else float("nan"), R2_internal=R2_internal, R2_substochastic=R2_sub,
                recip_via_SD=recip_sym, recip_if_symmetric=recip_symbound, pi_V=piV)


def ipf_null_recip(F, iters=500):
    """Strength-preserving null: off-diagonal internal flows replaced by the maximum-entropy matrix with the same
    off-diagonal row and column sums and zero diagonal (fitted by iterative proportional fitting); diagonal and
    boundary flows kept. Returns the reciprocal term of the null table."""
    n = len(F) - 1; Z = F[:n, :n].copy(); d = np.diag(Z).copy(); np.fill_diagonal(Z, 0)
    r, c = Z.sum(1), Z.sum(0); M = np.ones((n, n)); np.fill_diagonal(M, 0)
    for _ in range(iters):
        M *= (r / np.maximum(M.sum(1), 1e-300))[:, None]; M *= (c / np.maximum(M.sum(0), 1e-300))[None, :]
    G = F.copy(); G[:n, :n] = M + np.diag(d)
    return components(G)['RECIP']


def closed_walks(F, kmax=4):
    """k-step internal returns split into closed walks through internal nodes only, and simple cycles (distinct nodes)."""
    P, pi, Q = walk(F); n = len(F) - 1; QV = Q[:n, :n]; out = {}
    Qk = np.eye(len(F))
    for k in range(1, kmax + 1):
        Qk = Qk @ Q; out[f'R{k}'] = float((pi[:n] * np.diag(Qk)[:n]).sum())
        out[f'R{k}_internal_walks'] = float((pi[:n] * np.diag(np.linalg.matrix_power(QV, k))).sum())
    # simple cycles of length 2, 3, 4 weighted by pi of the starting node (each cycle counted once per starting node)
    Qo = QV.copy(); np.fill_diagonal(Qo, 0); idx = np.arange(n)
    out['C2_simple'] = float((pi[:n][:, None] * Qo * Qo.T).sum())
    T3 = np.einsum('i,ij,jl,li->', pi[:n], Qo, Qo, Qo)          # i->j->l->i with i!=j, j!=l, l!=i; l==i impossible since Qo[l,i]... l!=i via Qo[i,i]=0? no:
    # l = i would need Qo[i,i] = 0 in the last step, so those terms vanish; i = j excluded by Qo; all three distinct. Exact.
    out['C3_simple'] = float(T3)
    # length 4: i->j->l->m->i all distinct: subtract walks revisiting a node
    W = np.einsum('i,ij,jl,lm,mi->ilm', pi[:n], Qo, Qo, Qo, Qo, optimize=True) if n <= 30 else None
    if W is not None:
        A4 = np.einsum('i,ij,jl,lm,mi->ijlm', pi[:n], Qo, Qo, Qo, Qo, optimize=True)
        I, J, Lm, Mm = np.meshgrid(idx, idx, idx, idx, indexing='ij')
        distinct = (I != Lm) & (J != Mm)                       # consecutive distinctness already enforced by Qo
        out['C4_simple'] = float(A4[distinct].sum())
    return out


def aggregate_F(F, gm):
    """Flow table of the coarse labels. Its walk is the FITTED QUOTIENT chain (stationary-weighted average of rows)."""
    n = len(F) - 1; k = max(gm) + 1; S = np.zeros((k + 1, n + 1)); S[gm, range(n)] = 1; S[k, n] = 1
    return S @ F @ S.T


def block_return(F, gm):
    """Two-step return to the SAME COARSE BLOCK in the ORIGINAL fine walk, internal endpoints only, unconditional under the
    stationary start: sum over blocks A of sum_{i,k in A} pi_i (Q^2)_{ik}. It contains the exact-label return, so it is
    >= R2 for every partition. It equals the quotient's R2 when the partition is (strongly) lumpable for Q, not in general
    (CN-004)."""
    P, pi, Q = walk(F); n = len(F) - 1; Q2 = Q @ Q; g = np.asarray(gm)
    same = (g[:, None] == g[None, :])
    return float((pi[:n][:, None] * Q2[:n, :n] * same).sum())


if __name__ == '__main__':
    niot_path, wiot_path, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
    pd.set_option('display.width', 250); log = []
    def say(s=''): print(s); log.append(str(s))
    d = pd.read_csv(niot_path)
    H = pd.read_csv(os.path.join(HERE, '..', 'EXP-003-information-indices-real-tables', 'out', 'history_national.csv'))
    rows = []
    for c, y, t in tables(d):
        F, Ad, x = augmented(t)
        row = dict(country=c, year=y, signed_table=bool((F < 0).any()), **components(F))
        row['RECIP_null'] = ipf_null_recip(F); row['RECIP_excess'] = row['RECIP'] - row['RECIP_null']
        row.update(closed_walks(F))
        row['self_supply_share'] = float(np.trace(F[:-1, :-1]) / F[:-1, :-1].sum())
        row['manuf_share'] = float(x[MANUF].sum() / x.sum()) if len(x) == 23 else np.nan
        row['output_hhi'] = float(((x / x.sum()) ** 2).sum())
        for k, gm in GROUPS.items():
            if len(x) != 23: continue
            ca = components(aggregate_F(F, gm))
            for key in ('R2', 'SELF', 'RECIP', 'BOUND'): row[f'{key}_{k}'] = ca[key]
            row[f'R2_block_original_{k}'] = block_return(F, gm)
        rows.append(row)
    R = pd.DataFrame(rows).merge(H[['country', 'year', 'benchmark', 'return_k2', 'aug_I', 'GO_over_boundary']], on=['country', 'year'])
    R.to_csv(f'{out}/components_all_tables.csv', index=False)
    B = R[R.benchmark].copy()

    # ---------- T1: exact verification ----------
    err1 = (R.R2 - (R.SELF + R.RECIP + R.BOUND)).abs().max(); err2 = (R.R2 - R.return_k2).abs().max()
    err3 = (R.RECIP - R.recip_via_SD).abs().max()
    say('T1. Verification on all 900 tables')
    say(f'  max |R2 - (SELF + RECIP + BOUND)| = {err1:.1e};  max |R2 - EXP-003 return_k2| = {err2:.1e};  '
        f'max |RECIP - sum (S^2 - D^2)(1/pi_i + 1/pi_j)| = {err3:.1e}')
    say(f'  RECIP <= RECIP(symmetric part) in every table: {bool((R.RECIP <= R.recip_if_symmetric + 1e-15).all())}')
    assert err1 < 1e-12 and err2 < 1e-12 and err3 < 1e-12

    # ---------- T2: distributions and shares ----------
    say('\nT2. Components across 283 benchmark tables (shares of R2 in brackets)')
    say('  R2 here is UNCONDITIONAL: P(X0 = X2 = i for some industry i) under the stationary start, which may begin at the boundary;')
    say('  the conditional return given an industrial start is R2 / pi(V) (column R2_cond_start).')
    for k in ['R2', 'SELF', 'RECIP', 'BOUND']:
        q = B[k].quantile([.1, .5, .9]).to_numpy()
        say(f'  {k:6s} 10/50/90%: {q[0]:.4f} {q[1]:.4f} {q[2]:.4f}' + ('' if k == 'R2' else f'   median share {np.median(B[k]/B.R2):.2f}'))
    sp = lambda a, b: float(pd.Series(a).rank().corr(pd.Series(b).rank()))
    cols = ['R2', 'SELF', 'RECIP', 'BOUND', 'RECIP_excess', 'R2_internal', 'R2_substochastic', 'R2_cond_stay', 'self_supply_share',
            'manuf_share', 'output_hhi', 'aug_I', 'GO_over_boundary']
    CR = B[cols].rank().corr(); CR.to_csv(f'{out}/T2_spearman.csv')
    say('  Spearman with R2: ' + ', '.join(f'{k} {CR.loc["R2", k]:.2f}' for k in cols[1:]))
    Bv = B[~B.signed_table]
    say(f'  signed tables (a negative cell; not probability laws) among benchmarks: {int(B.signed_table.sum())}. Medians over the '
        f'{len(Bv)} valid tables: R2 {Bv.R2.median():.4f}, SELF share {np.median(Bv.SELF/Bv.R2):.2f}, RECIP share {np.median(Bv.RECIP/Bv.R2):.2f}, '
        f'BOUND share {np.median(Bv.BOUND/Bv.R2):.2f}; R2 / pi(V) median {B.R2_cond_start.median():.4f}')
    say(f'  Spearman(BOUND, manufacturing share) = {CR.loc["BOUND", "manuf_share"]:.2f};  Spearman(SELF, self-supply share) = {CR.loc["SELF", "self_supply_share"]:.2f}')
    say(f'  reciprocity against strength-preserving null: median observed {B.RECIP.median():.4f}, null {B.RECIP_null.median():.4f}, '
        f'excess > 0 in {(B.RECIP_excess > 0).mean():.0%} of tables')

    # ---------- T3: growth regressions (EXP-004 sample and design) ----------
    S = pd.read_csv(os.path.join(HERE, '..', 'EXP-004-ami-and-growth', 'out', 'analysis_sample.csv'))
    S = S.merge(R[['country', 'year', 'SELF', 'RECIP', 'BOUND', 'RECIP_excess', 'R2_internal', 'R2_substochastic', 'R2_cond_stay',
                   'R2_cond_start', 'self_supply_share', 'manuf_share', 'output_hhi', 'R3', 'R4', 'C3_simple', 'C4_simple']],
                on=['country', 'year'])
    preds = ['return_k2', 'SELF', 'RECIP', 'BOUND', 'RECIP_excess', 'R2_internal', 'R2_substochastic', 'R2_cond_start', 'R2_cond_stay',
             'R3', 'R4', 'C3_simple', 'C4_simple']
    for p in preds + ['self_supply_share', 'manuf_share', 'output_hhi', 'GO_over_VA', 'dom_stage_share', 'aug_I']:
        S['z_' + p] = (S[p] - S[p].mean()) / S[p].std()
    say('\nT3. Mean growth over the next three years (pp) on each standardised component, country and year effects (EXP-004 sample)')
    rows = []
    for p in preds:
        dd = S.dropna(subset=['z_' + p, 'g_next3']).reset_index(drop=True)
        b, se, t, pw = wild_cluster_p(dd, 'z_' + p, 'g_next3', 'twoway')
        dn = S.dropna(subset=['z_' + p, 'g_next']).reset_index(drop=True)
        b1, se1, t1 = cluster_t(design(dn, 'z_' + p, 'twoway'), dn.g_next.to_numpy(float), dn.country.to_numpy())
        rows.append(dict(predictor=p, n=len(dd), beta_3yr=b, se_3yr=se, wild_p_3yr=pw, beta_1yr=b1, t_1yr=t1))
    T3 = pd.DataFrame(rows); T3['q_BH_3yr'] = bh(T3.wild_p_3yr); say(T3.round(3).to_string(index=False))
    T3.to_csv(f'{out}/T3_component_regressions.csv', index=False)
    dd = S.dropna(subset=['g_next3']).reset_index(drop=True)
    m = smf.ols('g_next3 ~ z_SELF + z_RECIP + z_BOUND + C(country) + C(year)', data=dd).fit(cov_type='cluster', cov_kwds={'groups': dd.country})
    say('  joint model: ' + ', '.join(f'{k[2:]} {m.params[k]:+.3f} (p {m.pvalues[k]:.3f})' for k in ['z_SELF', 'z_RECIP', 'z_BOUND']))
    ctrl = 'z_self_supply_share + z_output_hhi + z_GO_over_VA + z_dom_stage_share + z_manuf_share + z_aug_I'
    rows = []
    for p in ['return_k2', 'SELF', 'RECIP', 'BOUND', 'R2_cond_start', 'R3', 'C3_simple', 'C4_simple']:
        dc = S.dropna(subset=['g_next3', 'z_' + p, 'z_manuf_share', 'z_dom_stage_share']).reset_index(drop=True)
        mc = smf.ols(f'g_next3 ~ z_{p} + {ctrl} + C(country) + C(year)', data=dc).fit(cov_type='cluster', cov_kwds={'groups': dc.country})
        rows.append(dict(predictor=p, beta_with_controls=mc.params['z_' + p], p_with_controls=mc.pvalues['z_' + p], n=len(dc)))
    CT = pd.DataFrame(rows); say('  with controls (self-supply share, output concentration, depth, domestic stage share, manufacturing share, AMI):')
    say(CT.round(3).to_string(index=False)); CT.to_csv(f'{out}/T3_with_controls.csv', index=False)

    # ---------- T4: aggregation ----------
    say('\nT4. Aggregation (median over benchmark tables)')
    ag = pd.DataFrame({k: [B[f'{c}_{k}'].median() if k != 23 else B[c].median() for c in ['R2', 'SELF', 'RECIP', 'BOUND']]
                       for k in [23, 12, 6, 3]}, index=['R2', 'SELF', 'RECIP', 'BOUND']).T
    say(ag.round(4).to_string()); ag.to_csv(f'{out}/T4_aggregation.csv')
    say('  NOTE: the columns above are returns of the newly FITTED COARSE QUOTIENT chain (aggregate the table, refit the walk).')
    say(f'  tables where the 3-sector quotient return is below the fine R2: {(B.R2_3 < B.R2).mean():.0%};  above: {(B.R2_3 > B.R2).mean():.0%}')
    say('  Return to the same coarse block in the ORIGINAL walk (always >= fine R2; equals the quotient return under lumpability):')
    for k in (12, 6, 3):
        say(f'    {k:>2} blocks: median {B[f"R2_block_original_{k}"].median():.4f} (quotient {B[f"R2_{k}"].median():.4f}); '
            f'quotient minus block return: median {(B[f"R2_{k}"] - B[f"R2_block_original_{k}"]).median():+.4f}, '
            f'range {(B[f"R2_{k}"] - B[f"R2_block_original_{k}"]).min():+.4f} to {(B[f"R2_{k}"] - B[f"R2_block_original_{k}"]).max():+.4f}; '
            f'block >= fine in {(B[f"R2_block_original_{k}"] >= B.R2 - 1e-15).mean():.0%}')
    ag['R2_block_original'] = [B.R2.median()] + [B[f'R2_block_original_{k}'].median() for k in (12, 6, 3)]
    ag.to_csv(f'{out}/T4_aggregation.csv')
    say(f'  Spearman across tables, R2 at 23 vs 3 sectors: {sp(B.R2, B.R2_3):.2f};  RECIP 23 vs 12: {sp(B.RECIP, B.RECIP_12):.2f}')

    # ---------- T5: longer returns ----------
    say('\nT5. k-step internal returns: all walks, internal-only walks, simple cycles (median over benchmark tables)')
    say(B[['R1', 'R2', 'R3', 'R4', 'R2_internal_walks', 'R3_internal_walks', 'R4_internal_walks', 'C2_simple', 'C3_simple', 'C4_simple']]
        .median().round(5).to_string())

    # ---------- T6: international reciprocity in the world table ----------
    say('\nT6. Reciprocal return in the world table, split by pair type (share of RECIP)')
    SEC = ['AtB', 'C', 'D15t16', 'D17t19', 'D21t22', 'D23', 'D24', 'D25', 'D26', 'D27t28', 'D29', 'D30t33', 'D34t35',
           'Dnec', 'E', 'F', 'G', 'H', 'I60t63', 'I64', 'J', 'K', 'LtQ']
    w = pd.read_parquet(wiot_path); inter = [c for c in w.columns if '_' in c and c.split('_', 1)[1] in SEC]
    reg = np.array([c.split('_', 1)[0] for c in inter]); wr = []
    for y, g in w.groupby('year'):
        body = g[g.row_country != 'xTOT']; Z = body[inter].to_numpy(float)
        x = g[g.row_country == 'xTOT'].set_index('row_isic3').loc['xGO', inter].to_numpy(float)
        n = len(x); F = np.zeros((n + 1, n + 1)); F[:n, :n] = Z; F[:n, n] = np.clip(x - Z.sum(1), 0, None); F[n, :n] = np.clip(x - Z.sum(0), 0, None)
        P, pi, Q = walk(F); QV = Q[:n, :n]; T = pi[:n][:, None] * QV * QV.T; np.fill_diagonal(T, 0)
        same = reg[:, None] == reg[None, :]
        can = reg == 'CAN'; usa = reg == 'USA'
        canus = (can[:, None] & usa[None, :]) | (usa[:, None] & can[None, :])
        canall = can[:, None] | can[None, :]
        wr.append(dict(year=int(y), RECIP=T.sum(), domestic_share=T[same].sum() / T.sum(), cross_border_share=T[~same].sum() / T.sum(),
                       CAN_pairs_cross_border_share=T[canall & ~same].sum() / T[canall].sum(),
                       CAN_USA_share_of_CAN_cross_border=T[canus].sum() / T[canall & ~same].sum()))
    W = pd.DataFrame(wr); W.to_csv(f'{out}/T6_world_reciprocity.csv', index=False)
    say(W[W.year.isin([1965, 1970, 1975, 1980, 1985, 1990, 1995, 2000])].round(4).to_string(index=False))
    open(f'{out}/exp006_log.txt', 'w').write('\n'.join(log))
