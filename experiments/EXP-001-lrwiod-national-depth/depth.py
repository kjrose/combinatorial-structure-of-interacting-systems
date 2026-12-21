"""Trophic-depth measures for Long-run WIOD national input-output tables (NIOTs).

Usage:  python3 depth.py path/to/lr_wiod_niot_final.csv  [outdir]

Conventions (see README):
  * NIOT rows 1-23 are total use by product, domestic + imported (competitive imports);
    imports appear as a negative final-demand column xM (col 48).
  * A = Z / x (input coefficients). T = L^T 1 (embodied stages, all suppliers),
    U = L 1 (Rasmussen row sums), Up = (L x)/x (Ghosh upstreamness).
  * Domestic coefficients use the import-proportionality assumption:
    a^d_ij = (1 - m_i) a_ij, m_i = M_i / (intermediate use_i + domestic final use_i).
    This is an imputation, not an observation.
  * Benchmark years: >50% of intermediate cells not labelled [interpolated]/[extrapolated].
"""
import sys, os, json
import numpy as np, pandas as pd

IND = list(range(1, 24))
DOMFINAL = [42, 43, 45, 46]          # household, government, GFCF, inventories
EXPORTS, IMPORTS, MRG = 47, 48, 49
GO_ROW, VA_ROW = 50, 40


def linv(A):
    return np.linalg.inv(np.eye(len(A)) - A)


def ami(F):
    F = np.clip(F, 0, None); P = F / F.sum()
    r = P.sum(1, keepdims=True); c = P.sum(0, keepdims=True); m = P > 0
    return float((P[m] * np.log(P[m] / (r @ c)[m])).sum())


def dev_capacity(F):
    F = np.clip(F, 0, None); P = F / F.sum(); m = P > 0
    return float(-(P[m] * np.log(P[m])).sum())


def wsd(x, w):
    w = w / w.sum(); mu = (w * x).sum(); return float(np.sqrt((w * (x - mu) ** 2).sum()))


def tables(d):
    """Yield (country, year, dict of arrays) for every country-year."""
    for (c, y), g in d.groupby(['countrycode', 'year'], sort=True):
        P = g.pivot_table(index='row_id', columns='col_id', values='value', aggfunc='sum').fillna(0.0)
        P = P.reindex(index=sorted(set(P.index) | set(IND + [GO_ROW, VA_ROW])),
                      columns=sorted(set(P.columns) | set(IND + DOMFINAL + [EXPORTS, IMPORTS, MRG])),
                      fill_value=0.0)
        Z = P.loc[IND, IND].to_numpy()
        x = P.loc[GO_ROW, IND].to_numpy()
        yield c, y, dict(Z=Z, x=x,
                         dfin=P.loc[IND, DOMFINAL].to_numpy().sum(1),
                         X=P.loc[IND, EXPORTS].to_numpy(),
                         M=-P.loc[IND, IMPORTS].to_numpy(),
                         MRG=-P.loc[IND, MRG].to_numpy(),
                         VA=P.loc[VA_ROW, IND].to_numpy())


def measures(t, keep=None, import_def='M'):
    Z, x = t['Z'], t['x']
    keep = (x > 1e-6) if keep is None else keep
    Z, x = Z[np.ix_(keep, keep)], x[keep]
    dfin, M = t['dfin'][keep], t['M'][keep] + (t['MRG'][keep] if import_def == 'M+MRG' else 0)
    n = len(x); one = np.ones(n)
    A = Z / x[None, :]
    v = 1 - A.sum(0)
    L = linv(A); T = L.T @ one; U = L @ one; Up = (L @ x) / x
    absorption = Z.sum(1) + dfin
    m = np.clip(np.where(absorption > 0, M / absorption, 0), 0, 1)
    Ad = (1 - m)[:, None] * A
    Ld = linv(Ad); Td = Ld.T @ one
    # domestic flow table for information measures: rows industries + imports + primary, cols industries + final
    Zd = Ad * x[None, :]
    imp_row = (A - Ad).sum(0) * x
    fd = x - Zd.sum(1)
    F = np.zeros((n + 2, n + 1)); F[:n, :n] = Zd; F[:n, n] = fd
    F[n, :n] = imp_row; F[n + 1, :n] = v * x
    gaps2 = (A * (T[None, :] - T[:, None] - 1) ** 2).sum(0) + v * (T - 1) ** 2   # VA basal at level 0
    out = dict(n=n, GO=float(x.sum()), GO_over_VA=float(x.sum() / (v * x).sum()),
               T_xmean=float((x * T).sum() / x.sum()), T_xsd=wsd(T, x),
               Td_xmean=float((x * Td).sum() / x.sum()), Td_xsd=wsd(Td, x),
               U_mean=float(U.mean()), T_mean=float(T.mean()), Up_xmean=float((x * Up).sum() / x.sum()),
               dom_stage_share=float((x * (Td - 1)).sum() / (x * (T - 1)).sum()),
               import_share_intermediate=float(imp_row.sum() / Z.sum()),
               rho_A=float(max(abs(np.linalg.eigvals(A)))), rho_Ad=float(max(abs(np.linalg.eigvals(Ad)))),
               incoherence=float(np.sqrt((x * gaps2).sum() / x.sum())),
               AMI=ami(F), devcap=dev_capacity(F), min_v=float(v.min()),
               max_supplier_share_median=float(np.median(A.max(0))),
               max_supplier_share_mean=float(A.max(0).mean()))
    out['asc_ratio'] = out['AMI'] / out['devcap']
    # identity checks (must hold to rounding)
    f_net = x - Z.sum(1)
    out['chk_fT'] = float(abs(f_net @ T - x.sum()) / x.sum())
    out['chk_sum'] = float(abs(T.sum() - U.sum()) / T.sum())
    return out, dict(T=T, Td=Td, U=U, Up=Up, A=A, Ad=Ad, m=m, x=x, keep=keep)


def benchmark_years(d):
    z = d[(d.row_id <= 23) & (d.col_id <= 23)]
    lab = ~z.label.isin(['[interpolated]', '[extrapolated]'])
    s = lab.groupby([z.countrycode, z.year]).mean()
    src = z.groupby(['countrycode', 'year']).label.agg(lambda l: l.value_counts().index[0])
    out = pd.DataFrame(dict(benchmark=s > 0.5, main_source=src))
    out.index.names = ['country', 'year']
    return out


if __name__ == '__main__':
    path = sys.argv[1]; outdir = sys.argv[2] if len(sys.argv) > 2 else 'out'
    os.makedirs(outdir, exist_ok=True)
    d = pd.read_csv(path)
    bm = benchmark_years(d)
    rows, sector = [], []
    for c, y, t in tables(d):
        o, s = measures(t)
        o.update(country=c, year=y); rows.append(o)
        names = np.array(IND)[s['keep']]
        for k, j in enumerate(names):
            sector.append(dict(country=c, year=y, sector=int(j), x=s['x'][k], T=s['T'][k], Td=s['Td'][k],
                               U=s['U'][k], Up=s['Up'][k], import_share=s['m'][k]))
    res = pd.DataFrame(rows).set_index(['country', 'year']).join(bm).reset_index()
    res.to_csv(f'{outdir}/country_year_measures.csv', index=False)
    pd.DataFrame(sector).to_csv(f'{outdir}/sector_measures.csv', index=False)
    print('country-years', len(res), ' max identity error', res[['chk_fT', 'chk_sum']].max().max())
