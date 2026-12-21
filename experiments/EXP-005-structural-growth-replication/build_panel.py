"""EXP-005 step 1: build predictors and outcomes from the WIOD 2016 release, exactly as PROTOCOL.md specifies.

Usage: python3 build_panel.py path/to/NIOTS.zip path/to/Socio_Economic_Accounts.xlsx out
Writes out/panel.csv (one row per country-year) and out/table_checks.csv.
"""
import sys, os, zipfile, io, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, '..', d) for d in ('EXP-001-lrwiod-national-depth', 'EXP-003-information-indices-real-tables',
                                                       'EXP-006-return-probability-decomposition')]
from exp003 import augmented, nr002_indices, walk_stats
from exp006 import components, closed_walks

CODES = ['A01', 'A02', 'A03', 'B', 'C10-C12', 'C13-C15', 'C16', 'C17', 'C18', 'C19', 'C20', 'C21', 'C22', 'C23', 'C24', 'C25',
         'C26', 'C27', 'C28', 'C29', 'C30', 'C31_C32', 'C33', 'D35', 'E36', 'E37-E39', 'F', 'G45', 'G46', 'G47', 'H49', 'H50',
         'H51', 'H52', 'H53', 'I', 'J58', 'J59_J60', 'J61', 'J62_J63', 'K64', 'K65', 'K66', 'L68', 'M69_M70', 'M71', 'M72',
         'M73', 'M74_M75', 'N', 'O84', 'P85', 'Q', 'R_S', 'T', 'U']
# PROTOCOL.md section 10, fixed before data access
CONCORD = {'AtB': ['A01', 'A02', 'A03'], 'C': ['B'], 'D15t16': ['C10-C12'], 'D17t19': ['C13-C15'], 'D21t22': ['C17', 'C18', 'J58'],
           'D23': ['C19'], 'D24': ['C20', 'C21'], 'D25': ['C22'], 'D26': ['C23'], 'D27t28': ['C24', 'C25'], 'D29': ['C28', 'C33'],
           'D30t33': ['C26', 'C27'], 'D34t35': ['C29', 'C30'], 'Dnec': ['C16', 'C31_C32'], 'E': ['D35', 'E36'], 'F': ['F'],
           'G': ['G45', 'G46', 'G47'], 'H': ['I'], 'I60t63': ['H49', 'H50', 'H51', 'H52'], 'I64': ['H53', 'J61'],
           'J': ['K64', 'K65', 'K66'], 'K': ['J62_J63', 'L68', 'M69_M70', 'M71', 'M72', 'M73', 'M74_M75', 'N'],
           'LtQ': ['E37-E39', 'J59_J60', 'O84', 'P85', 'Q', 'R_S', 'T', 'U']}
SEC23 = list(CONCORD)
DOMFIN = ['CONS_h', 'CONS_np', 'CONS_g', 'GFCF', 'INVEN']
MANUF_CODES = CODES[4:23]                              # C10-C12 .. C33


def concordance_matrix():
    S = np.zeros((23, 56))
    for k, s in enumerate(SEC23):
        for c in CONCORD[s]: S[k, CODES.index(c)] = 1
    assert (S.sum(0) == 1).all(), 'every WIOD 2016 code maps to exactly one sector'
    return S


def read_niot(fh):
    d = pd.read_excel(fh, sheet_name='National IO-tables', engine='calamine', header=None)
    cols = list(d.iloc[0]); body = d.iloc[2:].copy(); body.columns = cols
    out = {}
    for y, g in body.groupby('Year'):
        dom = g[g.Origin == 'Domestic'].set_index('Code'); imp = g[g.Origin == 'Imports'].set_index('Code'); tot = g[g.Origin == 'TOT'].set_index('Code')
        assert list(dom.index) == CODES and list(imp.index) == CODES
        out[int(y)] = dict(Zdom=dom[CODES].to_numpy(float), Zimp=imp[CODES].to_numpy(float),
                           Fdom=dom[DOMFIN].to_numpy(float).sum(1), Fimp=imp[DOMFIN].to_numpy(float).sum(1),
                           EXPdom=dom['EXP'].to_numpy(float), EXPimp=imp['EXP'].to_numpy(float),
                           GFCF=float(dom['GFCF'].sum() + imp['GFCF'].sum()), DOMFIN_total=float(dom[DOMFIN].sum().sum() + imp[DOMFIN].sum().sum()),
                           x=tot.loc['GO', CODES].to_numpy(float), VA=tot.loc['VA', CODES].to_numpy(float))
    return out


def table_dict(t, S=None, domestic_rows=False):
    """Inputs in the format EXP-003's augmented() expects. With S, aggregate first (protocol: aggregate, then impute)."""
    agg = (lambda v: S @ v) if S is not None else (lambda v: v)
    aggm = (lambda M: S @ M @ S.T) if S is not None else (lambda M: M)
    Z = aggm(t['Zdom'] + t['Zimp']); x = agg(t['x'])
    dfin = agg(t['Fdom'] + t['Fimp']); M = agg(t['Zimp'].sum(1) + t['Fimp'] + t['EXPimp'])
    d = dict(Z=Z, x=x, dfin=dfin, X=agg(t['EXPdom']), M=M, MRG=np.zeros_like(x), VA=agg(t['VA']))
    if domestic_rows: d['Zdom_actual'] = aggm(t['Zdom'])
    return d


def augmented_actual(d):
    """Secondary analysis 2: domestic block taken directly from the NIOT, no proportionality step."""
    keep = d['x'] > 1e-6; Zd = d['Zdom_actual'][np.ix_(keep, keep)]; x = d['x'][keep]; n = len(x)
    F = np.zeros((n + 1, n + 1)); F[:n, :n] = Zd; F[:n, n] = x - Zd.sum(1); F[n, :n] = x - Zd.sum(0)
    return F


def check(F, tol=1e-6):
    neg = F[F < 0]; T = F[F > 0].sum()
    ok = (T > 0) and (neg.size == 0 or abs(neg.min()) < tol * T)
    return ok, float(neg.min()) if neg.size else 0.0


def preds(F):
    ind = nr002_indices(np.clip(F, 0, None)); ws = walk_stats(np.clip(F, 0, None), kmax=3)
    comp = components(np.clip(F, 0, None)); cw = closed_walks(np.clip(F, 0, None), kmax=4)
    return dict(AMI=ind['I'], R2=ws['return_k2'], SELF=comp['SELF'], RECIP=comp['RECIP'], BOUND=comp['BOUND'],
                R2_cond_start=comp['R2_cond_start'], C3_simple=cw['C3_simple'], C4_simple=cw.get('C4_simple', np.nan))


def growth_from_sea(sea):
    va = sea[sea.variable == 'VA'].set_index(['country', 'code']); qi = sea[sea.variable == 'VA_QI'].set_index(['country', 'code'])
    emp = sea[sea.variable == 'EMP'].set_index(['country', 'code'])
    years = [c for c in sea.columns if isinstance(c, (int, np.integer))]; rows = []
    for c in sea.country.unique():
        V, Qi = va.loc[c], qi.loc[c]
        for y in years[1:]:
            v0 = V[y - 1].astype(float); q0 = Qi[y - 1].astype(float); q1 = Qi[y].astype(float)
            ok = v0.notna() & q0.notna() & q1.notna() & (q0 > 0) & (q1 > 0) & (v0 > 0)
            g = (v0[ok] * q1[ok] / q0[ok]).sum() / v0[ok].sum() - 1 if ok.any() else np.nan
            mv = V[y].astype(float); manuf = mv.loc[[k for k in MANUF_CODES if k in mv.index]].sum() / mv.sum()
            rows.append(dict(country=c, year=y, g=g * 100, n_industries=int(ok.sum()), manuf_va_share=manuf,
                             emp_total=float(emp.loc[c][y].astype(float).sum())))
        mv = V[years[0]].astype(float)
        rows.append(dict(country=c, year=years[0], g=np.nan, n_industries=0,
                         manuf_va_share=mv.loc[[k for k in MANUF_CODES if k in mv.index]].sum() / mv.sum(),
                         emp_total=float(emp.loc[c][years[0]].astype(float).sum())))
    return pd.DataFrame(rows)


if __name__ == '__main__':
    zpath, sea_path, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
    S = concordance_matrix(); rows, checks = [], []
    with zipfile.ZipFile(zpath) as z:
        for name in sorted(n for n in z.namelist() if n.endswith('.xlsx')):
            c = os.path.basename(name)[:3]
            data = read_niot(io.BytesIO(z.read(name)))
            for y, t in data.items():
                row = dict(country=c, year=y, GFCF_share=t['GFCF'] / t['DOMFIN_total'], VA_usd=float(t['VA'].sum()))
                for label, dd in (('p', table_dict(t, S, domestic_rows=True)), ('n56', table_dict(t, None, domestic_rows=True))):
                    F, _, _ = augmented(dd); ok, mn = check(F)
                    checks.append(dict(country=c, year=y, version=label, passes=ok, min_entry=mn))
                    for k, v in preds(F).items(): row[f'{k}_{label}'] = v if ok else np.nan
                    Fa = augmented_actual(dd); oka, mna = check(Fa)
                    checks.append(dict(country=c, year=y, version=label + '_domrows', passes=oka, min_entry=mna))
                    for k, v in preds(Fa).items(): row[f'{k}_{label}_domrows'] = v if oka else np.nan
                rows.append(row)
    P = pd.DataFrame(rows)
    sea = pd.read_excel(sea_path, sheet_name='DATA', engine='calamine')
    G = growth_from_sea(sea)
    P = P.merge(G, on=['country', 'year'], how='left')
    P['log_va_per_worker_usd'] = np.log(P.VA_usd / P.emp_total)
    P.to_csv(f'{out}/panel.csv', index=False); pd.DataFrame(checks).to_csv(f'{out}/table_checks.csv', index=False)
    ch = pd.DataFrame(checks); print('tables', len(P), 'countries', P.country.nunique(), 'years', P.year.min(), P.year.max())
    print('table checks failed:', ch[~ch.passes].groupby('version').size().to_dict())
