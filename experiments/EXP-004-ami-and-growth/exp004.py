"""EXP-004: does AMI (or any structural index) predict next-year real growth?  Plus PCA of the structural indices.

Usage (after EXP-001, EXP-002's conversion and EXP-003 have been run):
  python3 exp004.py ../EXP-002-lrwiod-global-depth/wiot_cur.parquet ../EXP-002-lrwiod-global-depth/wiot_pyp.parquet out

Outcome: real value-added growth of country c, g[c,t] = VA_t at (t-1) prices / VA_(t-1) at current prices - 1,
from the LR-WIOD world tables. Structural indices come only from benchmark years (non-interpolated structure).

PRIMARY TEST (declared before estimation):
  g[c,t+1] = a_c + b_t + beta * z(AMI[c,t]) + e,   AMI = EXP-003's balanced augmented domestic table,
  country and year fixed effects, benchmark years t <= 1999, countries with >= 3 observations.
  p-value from a wild cluster bootstrap by country (Rademacher weights, null imposed, 9,999 draws).
Everything else is exploratory and reported with Benjamini-Hochberg q-values over the whole family.
"""
import sys, os, numpy as np, pandas as pd
import statsmodels.formula.api as smf

SEC = ['AtB', 'C', 'D15t16', 'D17t19', 'D21t22', 'D23', 'D24', 'D25', 'D26', 'D27t28', 'D29', 'D30t33', 'D34t35',
       'Dnec', 'E', 'F', 'G', 'H', 'I60t63', 'I64', 'J', 'K', 'LtQ']
HERE = os.path.dirname(os.path.abspath(__file__))
RNG = np.random.default_rng(20261221)
B = 9999


def real_growth(cur_path, pyp_path):
    def va(path):
        d = pd.read_parquet(path); t = d[(d.row_country == 'xTOT') & (d.row_isic3 == 'xVA')]
        inter = [c for c in d.columns if '_' in c and c.split('_', 1)[1] in SEC]
        s = t.set_index('year')[inter].T; s['country'] = [c.split('_')[0] for c in s.index]
        return s.groupby('country').sum()
    cur, pyp = va(cur_path), va(pyp_path)
    g = pd.DataFrame({y: pyp[y] / cur[y - 1] - 1 for y in range(1966, 2001)})
    return g.stack().rename('g').reset_index().rename(columns={'level_1': 'year'})


def design(df, x, fe):
    parts = [np.ones(len(df))]
    if x is not None: parts.append(df[x].to_numpy(float))
    D = [np.column_stack(parts)]
    if fe in ('country', 'twoway'): D.append(pd.get_dummies(df.country, drop_first=True).to_numpy(float))
    if fe == 'twoway': D.append(pd.get_dummies(df.year, drop_first=True).to_numpy(float))
    return np.column_stack(D)


def cluster_t(X, y, groups, k=1):
    beta, *_ = np.linalg.lstsq(X, y, rcond=None); e = y - X @ beta
    XtXi = np.linalg.pinv(X.T @ X); meat = np.zeros((X.shape[1],) * 2)
    for g in np.unique(groups):
        s = X[groups == g].T @ e[groups == g]; meat += np.outer(s, s)
    G, n, p = len(np.unique(groups)), len(y), np.linalg.matrix_rank(X)
    V = XtXi @ meat @ XtXi * G / (G - 1) * (n - 1) / (n - p)
    return beta[k], np.sqrt(V[k, k]), beta[k] / np.sqrt(V[k, k])


def wild_cluster_p(df, x, y, fe):
    X = design(df, x, fe); X0 = design(df, None, fe); yv = df[y].to_numpy(float); grp = df.country.to_numpy()
    b, se, t = cluster_t(X, yv, grp)
    b0, *_ = np.linalg.lstsq(X0, yv, rcond=None); fit0 = X0 @ b0; e0 = yv - fit0
    groups = np.unique(grp); idx = {g: grp == g for g in groups}; ts = np.empty(B)
    for r in range(B):
        w = RNG.choice([-1.0, 1.0], len(groups)); ystar = fit0.copy()
        for g, wg in zip(groups, w): ystar[idx[g]] += wg * e0[idx[g]]
        ts[r] = cluster_t(X, ystar, grp)[2]
    return b, se, t, (np.abs(ts) >= abs(t)).mean()


def within_permutation_p(df, x, y, fe):
    """Randomisation inference: permute the predictor within country (keeps each country's distribution, breaks timing)."""
    X = design(df, x, fe); yv = df[y].to_numpy(float)
    b = np.linalg.lstsq(X, yv, rcond=None)[0][1]; xs = df[x].to_numpy(float).copy(); cnt = 0
    groups = [np.where(df.country.to_numpy() == g)[0] for g in df.country.unique()]
    for r in range(B):
        xp = xs.copy()
        for ix in groups: xp[ix] = xs[RNG.permutation(ix)]
        Xp = X.copy(); Xp[:, 1] = xp
        cnt += abs(np.linalg.lstsq(Xp, yv, rcond=None)[0][1]) >= abs(b)
    return cnt / B


def bh(p):
    p = np.asarray(p); n = len(p); o = np.argsort(p); q = np.empty(n)
    q[o] = np.minimum.accumulate((p[o] * n / np.arange(1, n + 1))[::-1])[::-1]
    return np.minimum(q, 1)


if __name__ == '__main__':
    cur_path, pyp_path, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
    pd.set_option('display.width', 250); log = []
    def say(s=''): print(s); log.append(str(s))
    G = real_growth(cur_path, pyp_path); G.to_csv(f'{out}/real_va_growth.csv', index=False)
    H3 = pd.read_csv(os.path.join(HERE, '..', 'EXP-003-information-indices-real-tables', 'out', 'history_national.csv'))
    E1 = pd.read_csv(os.path.join(HERE, '..', 'EXP-001-lrwiod-national-depth', 'out', 'country_year_measures.csv'))
    P = H3.merge(E1[['country', 'year', 'GO_over_VA', 'Td_xsd', 'T_xsd', 'dom_stage_share', 'incoherence']], on=['country', 'year'])
    P = P[P.benchmark].copy()
    P = P.sort_values(['country', 'year'])
    P['dAMI_per_year'] = P.groupby('country').aug_I.diff() / P.groupby('country').year.diff()
    Gi = G.set_index(['country', 'year']).g
    P['g_t'] = [Gi.get((c, y), np.nan) for c, y in zip(P.country, P.year)]
    P['g_next'] = [Gi.get((c, y + 1), np.nan) for c, y in zip(P.country, P.year)]
    P['g_next3'] = [np.mean([Gi.get((c, y + k), np.nan) for k in (1, 2, 3)]) if y <= 1997 else np.nan for c, y in zip(P.country, P.year)]

    # ---------- PCA of structural indices (benchmark tables) ----------
    feats = {'aug_I': 'AMI (augmented)', 'int_I': 'AMI (internal)', 'aug_alpha': 'relative ascendency', 'aug_S': 'margin entropy S',
             'aug_H': 'joint entropy H', 'GO_over_VA': 'mean depth (GO/VA)', 'T_xsd': 'depth spread', 'Td_xsd': 'domestic depth spread',
             'dom_stage_share': 'domestic stage share', 'rho_Ad': 'spectral radius', 'incoherence': 'trophic incoherence',
             'return_k2': 'two-step return', 'second_eigenvalue': 'second eigenvalue', 'max_supplier_share': 'largest-supplier share'}
    F = P[list(feats)].dropna(); Z = (F - F.mean()) / F.std()
    w, V = np.linalg.eigh(np.corrcoef(Z.T)); o = np.argsort(w)[::-1]; w, V = w[o], V[:, o]
    say('PCA of 14 structural indices across benchmark country-years (n = %d)' % len(F))
    say('  variance shares: ' + ' '.join(f'{x/w.sum():.3f}' for x in w[:8]))
    say(f'  components needed for 90% of variance: {int(np.searchsorted(np.cumsum(w)/w.sum(), 0.9) + 1)};  participation ratio {w.sum()**2/(w**2).sum():.2f}')
    L = pd.DataFrame(V[:, :4] * np.sqrt(w[:4]), index=[feats[k] for k in feats], columns=['PC1', 'PC2', 'PC3', 'PC4'])
    say('  loadings (correlations with components):'); say(L.round(2).to_string())
    L.to_csv(f'{out}/pca_loadings.csv')
    scores = Z.to_numpy() @ V[:, :4]
    for k in range(4): P.loc[F.index, f'PC{k+1}'] = scores[:, k]
    # within-country PCA (country means removed)
    Zw = Z - Z.groupby(P.loc[F.index, 'country']).transform('mean')
    ww = np.sort(np.linalg.eigvalsh(np.cov(Zw.T)))[::-1]
    say('  within-country PCA variance shares: ' + ' '.join(f'{x/ww.sum():.3f}' for x in ww[:6]))

    # ---------- sample ----------
    S = P.dropna(subset=['aug_I', 'g_next']).copy()
    keep = S.groupby('country').size(); S = S[S.country.isin(keep[keep >= 3].index)].reset_index(drop=True)
    for c in ['aug_I', 'int_I', 'aug_alpha', 'dAMI_per_year', 'GO_over_VA', 'dom_stage_share', 'Td_xsd', 'return_k2', 'PC1', 'PC2', 'PC3', 'PC4']:
        S['z_' + c] = (S[c] - S[c].mean()) / S[c].std()
    for c in ['g_t', 'g_next', 'g_next3']: S[c] = S[c] * 100        # percentage points
    say(f'\nSample: {len(S)} benchmark country-years, {S.country.nunique()} countries, years {S.year.min()}-{S.year.max()}')

    # ---------- primary test ----------
    b, se, t, p = wild_cluster_p(S, 'z_aug_I', 'g_next', 'twoway')
    p_perm = within_permutation_p(S, 'z_aug_I', 'g_next', 'twoway')
    say('\nPRIMARY: next-year real growth (pp) on standardised AMI, country and year fixed effects')
    say(f'  beta = {b:+.3f} pp per s.d. of AMI;  cluster s.e. {se:.3f};  95% CI [{b-1.96*se:+.2f}, {b+1.96*se:+.2f}];  '
        f'wild cluster bootstrap p = {p:.3f};  within-country permutation p = {p_perm:.3f}')

    # ---------- exploratory family ----------
    rows = []
    preds = ['aug_I', 'int_I', 'aug_alpha', 'dAMI_per_year', 'GO_over_VA', 'dom_stage_share', 'Td_xsd', 'return_k2', 'PC1', 'PC2', 'PC3', 'PC4']
    for y in ['g_next', 'g_next3']:
        for x in preds:
            for fe in ['none', 'country', 'twoway']:
                d = S.dropna(subset=['z_' + x, y]).reset_index(drop=True)
                X = design(d, 'z_' + x, fe); bb, ss, tt = cluster_t(X, d[y].to_numpy(float), d.country.to_numpy())
                rows.append(dict(outcome=y, predictor=x, fixed_effects=fe, n=len(d), beta_pp_per_sd=bb, cluster_se=ss, t=tt))
    R = pd.DataFrame(rows)
    from scipy import stats
    R['p_cluster'] = 2 * stats.t.sf(np.abs(R.t), df=S.country.nunique() - 1)
    R['q_BH'] = bh(R.p_cluster)
    R.to_csv(f'{out}/exploratory_family.csv', index=False)
    say(f'\nEXPLORATORY: {len(R)} regressions (12 predictors x 2 horizons x 3 fixed-effect choices); cluster-robust p, BH q')
    say(R.sort_values('p_cluster').head(12).round(3).to_string(index=False))
    say(f'  smallest q = {R.q_BH.min():.3f};  tests with p < 0.05: {(R.p_cluster < 0.05).sum()} of {len(R)} (about {0.05*len(R):.1f} expected by chance)')

    # ---------- robustness of the strongest exploratory hits (wild bootstrap, permutation, controls, influence) ----------
    say('\nROBUSTNESS of the hits that survive BH at q < 0.05')
    hits = [('z_dAMI_per_year', 'g_next'), ('z_return_k2', 'g_next3'), ('z_PC4', 'g_next3')]
    rb = []
    for x, y in hits:
        d = S.dropna(subset=[x, y]).reset_index(drop=True)
        b, se, t, pw = wild_cluster_p(d, x, y, 'twoway'); pp = within_permutation_p(d, x, y, 'twoway')
        dc = d.dropna(subset=['g_t']).reset_index(drop=True)
        mc = smf.ols(f'{y} ~ {x} + g_t + C(country) + C(year)', data=dc).fit(cov_type='cluster', cov_kwds={'groups': dc.country})
        loo = []
        for c in d.country.unique():
            e = d[d.country != c].reset_index(drop=True)
            loo.append(cluster_t(design(e, x, 'twoway'), e[y].to_numpy(float), e.country.to_numpy())[0])
        early = d[d.year <= 1982].reset_index(drop=True); late = d[d.year > 1982].reset_index(drop=True)
        be = cluster_t(design(early, x, 'twoway'), early[y].to_numpy(float), early.country.to_numpy())
        bl = cluster_t(design(late, x, 'twoway'), late[y].to_numpy(float), late.country.to_numpy())
        rb.append(dict(predictor=x[2:], outcome=y, n=len(d), beta=b, wild_p=pw, perm_p=pp, beta_with_g_t=mc.params[x], p_with_g_t=mc.pvalues[x],
                       loo_min=min(loo), loo_max=max(loo), beta_1965_82=be[0], beta_1983_99=bl[0]))
        if x == 'z_dAMI_per_year':
            one = d[d.groupby('country').year.diff().fillna(0).eq(1) | False]
            # annual-gap observations only (consecutive benchmark years)
            gap = S.sort_values(['country', 'year']).groupby('country').year.diff()
            a = S.loc[gap.eq(1)].dropna(subset=[x, y]).reset_index(drop=True)
            ba = cluster_t(design(a, x, 'twoway'), a[y].to_numpy(float), a.country.to_numpy())
            say(f'  dAMI, consecutive-year benchmarks only (n = {len(a)}, {a.country.nunique()} countries): beta {ba[0]:+.3f}, t {ba[2]:+.2f}')
    RB = pd.DataFrame(rb); say(RB.round(3).to_string(index=False)); RB.to_csv(f'{out}/robustness.csv', index=False)
    m0 = smf.ols('g_next ~ z_aug_I', data=S).fit(cov_type='cluster', cov_kwds={'groups': S.country})
    say(f'\nNaive pooled AMI level (no fixed effects): beta = {m0.params["z_aug_I"]:+.3f}, p = {m0.pvalues["z_aug_I"]:.3f}')
    mt = smf.ols('g_next ~ year', data=S).fit(); ma = smf.ols('aug_I ~ year', data=S).fit()
    say(f'  shared trends: growth {mt.params["year"]*10:+.2f} pp per decade, AMI {ma.params["year"]*10:+.4f} per decade')

    # ---------- per-country ----------
    say('\nPER COUNTRY (>= 10 benchmark years): Spearman of AMI_t with g_(t+1), and of year-to-year changes')
    pc = []
    for c, d in S.groupby('country'):
        if len(d) < 10: continue
        r1, p1 = stats.spearmanr(d.aug_I, d.g_next)
        dd = d.sort_values('year'); ok = dd.year.diff() == 1
        r2, p2 = (stats.spearmanr(dd.aug_I.diff()[ok], dd.g_next.diff()[ok]) if ok.sum() >= 8 else (np.nan, np.nan))
        pc.append(dict(country=c, n=len(d), rho_level=r1, p_level=p1, n_annual_diffs=int(ok.sum()), rho_diff=r2, p_diff=p2))
    PC = pd.DataFrame(pc); allp = pd.concat([PC.p_level, PC.p_diff.dropna()]).to_numpy(); qs = bh(allp)
    PC['q_level'] = qs[:len(PC)]; PC.loc[PC.p_diff.notna(), 'q_diff'] = qs[len(PC):]
    say(PC.round(3).to_string(index=False)); PC.to_csv(f'{out}/per_country.csv', index=False)
    S.to_csv(f'{out}/analysis_sample.csv', index=False)
    open(f'{out}/exp004_log.txt', 'w').write('\n'.join(log))
