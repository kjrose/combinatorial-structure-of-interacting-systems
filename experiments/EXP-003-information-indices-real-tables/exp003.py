"""EXP-003: information indices (NR-001, NR-002) on real input-output tables, with explicit failure rules.

Usage: python3 exp003.py lr_wiod_niot_final.csv wiot_cur.parquet out
       (imports depth.py from the sibling EXP-001 folder.)

Flow table convention (one table for every index, as NR-002 requires): the balanced, boundary-augmented
domestic table with n = 23 industries plus one boundary node B:
    F[i, j] = domestic intermediate flow (import proportionality, as in EXP-001)
    F[i, B] = domestic output to final use (incl. exports);  F[B, j] = value added + imported inputs of j;  F[B, B] = 0
Row and column sums agree (x for industries), so NR-001's walk Q = F / rowsum is well defined with r = c.
Because self-supply is admissible in the unrestricted transportation polytope, I_max(r, r) = H(r), so eta = I / H(r) exactly.

Failure rules (NR-001 requires one to be stated):
  HEM   hypothetical extraction: delete industry k's row and column, recompute x' = (I - A_-k)^-1 f_-k with the
        remaining final demand; loss = 1 - sum(x') / sum(x).  Linear, demand-driven, no capacity constraints.
  CASC  binary threshold cascade on domestic inputs: k fails; j fails once failed suppliers provide at least theta
        of j's domestic intermediate inputs; loss = output share of failed industries.  Imports never fail.
Both are averaged over a uniformly chosen initial failure (as in NR-001).
"""
import sys, os, numpy as np, pandas as pd
_here = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [_here, os.path.join(_here, '..', 'EXP-001-lrwiod-national-depth')]
from depth import tables, benchmark_years

THETAS = (0.2, 0.3, 0.4)


def H(p):
    p = p[p > 0]; return float(-(p * np.log(p)).sum())


def nr002_indices(F):
    """NR-002's whole-table measures for a nonnegative flow table F (natural logs)."""
    T = F.sum(); P = F / T; r = P.sum(1); c = P.sum(0)
    Hp = H(P.ravel()); S = H(r) + H(c); I = S - Hp
    A, C = T * I, T * Hp; Phi = C - A; alpha = A / C
    return dict(T=T, H=Hp, I=I, S=S, A=A, C=C, overhead=Phi, specific_overhead=Phi / T, alpha=alpha,
                rel_overhead=Phi / C, robustness=-alpha * np.log(alpha), eta=I / min(H(r), H(c)),
                eff_flows=np.exp(Hp), eff_nodes=np.exp((Hp + I) / 2), eff_link_density=np.exp((Hp - I) / 2),
                eff_roles=np.exp(I), chk_AplusC=abs(A + C - T * S) / (T * S), chk_Phi=abs(Phi - (T * S - 2 * A)) / (T * S))


def augmented(t):
    Z, x = t['Z'], t['x']; keep = x > 1e-6
    Z, x = Z[np.ix_(keep, keep)], x[keep]
    dfin, M = t['dfin'][keep], t['M'][keep]
    A = Z / x[None, :]
    absorption = Z.sum(1) + dfin
    m = np.clip(np.where(absorption > 0, M / absorption, 0), 0, 1)
    Ad = (1 - m)[:, None] * A; Zd = Ad * x[None, :]
    n = len(x); F = np.zeros((n + 1, n + 1))
    F[:n, :n] = Zd; F[:n, n] = x - Zd.sum(1); F[n, :n] = x - Zd.sum(0)
    return F, Ad, x


def walk_stats(F, kmax=6):
    r = F.sum(1) / F.sum(); Q = F / F.sum(1, keepdims=True); n = len(F) - 1
    out, Qk = {}, np.eye(len(F))
    for k in range(1, kmax + 1):
        Qk = Qk @ Q; Pk = r[:, None] * Qk
        out[f'AMI_k{k}'] = nr002_indices(Pk)['I']
        out[f'return_k{k}'] = float((r[:n] * np.diag(Qk)[:n]).sum())      # internal returns only
    ev = np.sort(np.abs(np.linalg.eigvals(Q)))[::-1]
    out['second_eigenvalue'] = float(ev[1])
    return out


def hem(Ad, x):
    n = len(x); f = x - Ad @ x; losses = []
    for k in range(n):
        keep = np.arange(n) != k
        xk = np.linalg.solve(np.eye(n - 1) - Ad[np.ix_(keep, keep)], f[keep])
        losses.append(1 - xk.sum() / x.sum())
    return np.array(losses)


def cascade(Ad, x, theta):
    n = len(x); share = Ad / np.maximum(Ad.sum(0, keepdims=True), 1e-15); losses = []
    for k in range(n):
        failed = np.zeros(n, bool); failed[k] = True
        while True:
            new = (share[failed].sum(0) >= theta) & ~failed
            if not new.any(): break
            failed |= new
        losses.append(x[failed].sum() / x.sum())
    return np.array(losses)


def spearman(a, b):
    return float(pd.Series(a).rank().corr(pd.Series(b).rank()))


if __name__ == '__main__':
    niot_path, wiot_path, out = sys.argv[1:4]
    os.makedirs(out, exist_ok=True); pd.set_option('display.width', 250)
    log = []
    def say(s=''): print(s); log.append(str(s))
    d = pd.read_csv(niot_path); bm = benchmark_years(d).reset_index()
    rows = []
    for c, y, t in tables(d):
        F, Ad, x = augmented(t)
        row = dict(country=c, year=y)
        row.update({f'aug_{k}': v for k, v in nr002_indices(F).items()})
        row.update({f'int_{k}': v for k, v in nr002_indices(F[:-1, :-1]).items() if k in ('I', 'H', 'alpha', 'eta')})
        row.update(walk_stats(F))
        L = np.linalg.inv(np.eye(len(x)) - Ad)
        row['GO_over_boundary'] = x.sum() / F[-1, :-1].sum()          # domestic depth aggregate (memo Prop. 4.1)
        row['rho_Ad'] = float(max(abs(np.linalg.eigvals(Ad))))
        row['max_supplier_share'] = float(np.median(Ad.max(0)))
        hl = hem(Ad, x); row['HEM_mean'] = hl.mean(); row['HEM_max'] = hl.max(); row['HEM_xweighted'] = float(hl @ (x / x.sum()))
        for th in THETAS:
            cl = cascade(Ad, x, th); row[f'CASC{int(th*100)}_mean'] = cl.mean(); row[f'CASC{int(th*100)}_max'] = cl.max()
        rows.append(row)
    R = pd.DataFrame(rows).merge(bm, on=['country', 'year'])
    R.to_csv(f'{out}/history_national.csv', index=False)

    say('N0. NR-002 identities on all 900 augmented national tables')
    say(f'  max relative error A + C = T S: {R.aug_chk_AplusC.max():.1e};  Phi = T S - 2A: {R.aug_chk_Phi.max():.1e}')
    say('  Index vector is an exact function of (T, H, I): verified by construction; empirical spread of the three coordinates:')
    B = R[R.benchmark].copy()
    say(f'  benchmark tables: {len(B)};  T spans {B.aug_T.min():.0f} to {B.aug_T.max():.0f} (US$ m);  '
        f'H spans {B.aug_H.min():.3f}-{B.aug_H.max():.3f};  I spans {B.aug_I.min():.3f}-{B.aug_I.max():.3f}')
    say(f'  Spearman(A, T) = {spearman(B.aug_A, B.aug_T):.3f};  Spearman(C, T) = {spearman(B.aug_C, B.aug_T):.3f};  '
        f'Spearman(overhead, T) = {spearman(B.aug_overhead, B.aug_T):.3f}')
    say(f'  Spearman(I, S) = {spearman(B.aug_I, B.aug_S):.3f};  Spearman(alpha, I) = {spearman(B.aug_alpha, B.aug_I):.3f};  '
        f'Spearman(eta, I) = {spearman(B.aug_eta, B.aug_I):.3f};  Spearman(robustness, alpha) = {spearman(B.aug_robustness, B.aug_alpha):.3f}')
    say(f'  internal-only vs augmented convention: Spearman(I_int, I_aug) = {spearman(B.int_I, B.aug_I):.3f}, '
        f'Spearman(alpha_int, alpha_aug) = {spearman(B.int_alpha, B.aug_alpha):.3f}')

    say('\nN1. NR-001 on real tables: multistep AMI decays; return probabilities do not')
    say(B[[f'AMI_k{k}' for k in range(1, 7)] + [f'return_k{k}' for k in range(1, 5)] + ['second_eigenvalue']].describe()
        .loc[['min', '50%', 'max']].round(4).to_string())
    say(f'  Spearman(AMI_k1, return_k2) = {spearman(B.AMI_k1, B.return_k2):.3f};  '
        f'Spearman(AMI_k1, AMI_k2) = {spearman(B.AMI_k1, B.AMI_k2):.3f}')

    say('\nN2. Do the indices track explicit loss rules? Spearman across benchmark country-years (n = %d)' % len(B))
    X = ['aug_I', 'aug_alpha', 'aug_robustness', 'aug_eta', 'aug_overhead', 'int_I', 'AMI_k2', 'return_k2', 'return_k3',
         'second_eigenvalue', 'GO_over_boundary', 'rho_Ad', 'max_supplier_share']
    Y = ['HEM_mean', 'HEM_max', 'CASC20_mean', 'CASC30_mean', 'CASC40_mean']
    say(B[Y].describe().loc[['min', '50%', 'max']].round(4).to_string())
    corr = pd.DataFrame({y: {x_: spearman(B[x_], B[y]) for x_ in X} for y in Y})
    # within-country: demean ranks by country (time variation only)
    Bw = B.copy()
    for col in X + Y: Bw[col] = Bw[col] - Bw.groupby('country')[col].transform('mean')
    within = pd.DataFrame({y: {x_: spearman(Bw[x_], Bw[y]) for x_ in X} for y in Y})
    say('  across countries and years:'); say(corr.round(2).to_string())
    say('  within country (country means removed):'); say(within.round(2).to_string())
    corr.to_csv(f'{out}/N2_spearman_pooled.csv'); within.to_csv(f'{out}/N2_spearman_within.csv')

    say('\nN3. Out-of-sample heuristic value: leave-one-country-out R^2 of one-predictor linear fits')
    countries = B.country.unique(); res = {}
    for y in ['HEM_mean', 'CASC30_mean']:
        res[y] = {}
        for x_ in X + ['aug_I+GO_over_boundary', 'GO_over_boundary+return_k2']:
            cols = x_.split('+'); pred = np.zeros(len(B))
            for c in countries:
                tr, te = B.country != c, B.country == c
                Xt = np.column_stack([np.ones(tr.sum())] + [B.loc[tr, k] for k in cols])
                beta, *_ = np.linalg.lstsq(Xt, B.loc[tr, y], rcond=None)
                pred[te.values] = np.column_stack([np.ones(te.sum())] + [B.loc[te, k] for k in cols]) @ beta
            res[y][x_] = 1 - ((B[y] - pred) ** 2).sum() / ((B[y] - B[y].mean()) ** 2).sum()
    O = pd.DataFrame(res); say(O.round(3).to_string()); O.to_csv(f'{out}/N3_loco_r2.csv')

    say('\nN4. History: Canada, US, Mexico benchmark years (augmented domestic table)')
    for c in ['CAN', 'USA', 'MEX']:
        g = R[(R.country == c) & R.benchmark]
        if c == 'USA': g = g[g.year % 5 == 0]
        say(c); say(g[['year', 'aug_I', 'aug_alpha', 'aug_robustness', 'aug_eta', 'return_k2', 'GO_over_boundary', 'HEM_mean', 'CASC30_mean']]
                    .round(4).to_string(index=False))

    say('\nN5. Balanced tables: alpha = eta / (2 - eta) exactly, so alpha, eta and robustness rank identically')
    say(f'  max |alpha - eta/(2 - eta)| over 900 tables = {np.abs(R.aug_alpha - R.aug_eta / (2 - R.aug_eta)).max():.1e};  '
        f'max alpha = {R.aug_alpha.max():.3f} < 1/e, so robustness is increasing in alpha')
    say('\nN6. Change per year, 1990 (or last earlier benchmark) to 1995: AMI against domestic share of stages (EXP-001)')
    E = pd.read_csv(os.path.join(_here, '..', 'EXP-001-lrwiod-national-depth', 'out', 'country_year_measures.csv'))
    RB = R.merge(E[['country', 'year', 'dom_stage_share']], on=['country', 'year'])
    ch = []
    for c, g in RB[RB.benchmark].groupby('country'):
        g = g.set_index('year'); pre = [y for y in g.index if y < 1995]
        if 1995 not in g.index or not pre: continue
        y0 = 1990 if 1990 in g.index else max(pre); k = 1995 - y0
        ch.append(dict(country=c, from_year=y0, dAMI_x100=(g.loc[1995, 'aug_I'] - g.loc[y0, 'aug_I']) / k * 100,
                       dalpha_x100=(g.loc[1995, 'aug_alpha'] - g.loc[y0, 'aug_alpha']) / k * 100,
                       d_dom_stage_share_pp=(g.loc[1995, 'dom_stage_share'] - g.loc[y0, 'dom_stage_share']) / k * 100))
    CH = pd.DataFrame(ch).sort_values('d_dom_stage_share_pp'); say(CH.round(3).to_string(index=False))
    say(f'  Canada ranks {int(CH.dAMI_x100.rank().loc[CH.country == "CAN"].iloc[0])} of {len(CH)} on AMI change (1 = largest fall); '
        f'Spearman(dAMI, d domestic share) = {spearman(CH.dAMI_x100, CH.d_dom_stage_share_pp):.2f}')
    CH.to_csv(f'{out}/N6_change_1990_1995.csv', index=False)

    # world table history (598 region-sectors + boundary): indices and walk statistics, every year
    say('\nW. World table indices, every year (598 region-sectors plus boundary)')
    SEC = ['AtB', 'C', 'D15t16', 'D17t19', 'D21t22', 'D23', 'D24', 'D25', 'D26', 'D27t28', 'D29', 'D30t33', 'D34t35',
           'Dnec', 'E', 'F', 'G', 'H', 'I60t63', 'I64', 'J', 'K', 'LtQ']
    w = pd.read_parquet(wiot_path); inter = [c for c in w.columns if '_' in c and c.split('_', 1)[1] in SEC]
    wr = []
    for y, g in w.groupby('year'):
        body = g[g.row_country != 'xTOT']; Z = body[inter].to_numpy(float)
        x = g[g.row_country == 'xTOT'].set_index('row_isic3').loc['xGO', inter].to_numpy(float)
        n = len(x); F = np.zeros((n + 1, n + 1)); F[:n, :n] = Z; F[:n, n] = x - Z.sum(1); F[n, :n] = x - Z.sum(0)
        F = np.clip(F, 0, None)                                   # negative inventory-driven final use is rare and small
        ind = nr002_indices(F); ws = walk_stats(F, kmax=3)
        wr.append(dict(year=int(y), T=ind['T'], H=ind['H'], I=ind['I'], alpha=ind['alpha'], robustness=ind['robustness'],
                       eta=ind['eta'], return_k2=ws['return_k2'], AMI_k2=ws['AMI_k2'], GO_over_final=x.sum() / F[:n, n].sum()))
    W = pd.DataFrame(wr); W.to_csv(f'{out}/history_world.csv', index=False)
    say(W[W.year % 5 == 0].round(4).to_string(index=False))
    say(f'  Spearman over 36 years: (alpha, GO/final) = {spearman(W.alpha, W.GO_over_final):.2f}; (I, year) = {spearman(W.I, W.year):.2f}; '
        f'(alpha, year) = {spearman(W.alpha, W.year):.2f}')
    open(f'{out}/exp003_log.txt', 'w').write('\n'.join(log))
