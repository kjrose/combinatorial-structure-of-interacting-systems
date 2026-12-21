"""EXP-017: construct eligibility and masked inputs without changing original observations.
Usage: python3 build_inputs.py niot.csv A/experiments B/experiments S/experiments out
Post-review diagnostics are additional outputs; they do not change the frozen audit.
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd

KEY = ['country', 'year']


def boundary_accounting(t, augmented):
    """Exact retained-row decomposition, including clipping and accounting residuals.

    depth.tables() negates raw xMRG_int in t['MRG']; restore the recorded sign.
    The residual e also covers intermediate flows to industries removed by augmented().
    """
    keep = t['x'] > 1e-6
    z = t['Z'][np.ix_(keep, keep)].sum(1)
    x = t['x'][keep]
    d, M = t['dfin'][keep], t['M'][keep]
    X, margin = t['X'][keep], -t['MRG'][keep]
    a = z + d
    m = np.clip(np.divide(M, a, out=np.zeros_like(a, dtype=float), where=a > 0), 0, 1)
    clipping = m * a - M
    accounting = x - (a + X - M + margin)
    simple = X + (1 - m) * d + margin
    F, _, _ = augmented(t)
    actual = F[:-1, -1]
    return pd.DataFrame(dict(industry=np.flatnonzero(keep) + 1, boundary=actual,
        negative=actual < 0, absorption=a, import_share=m, exports=X, domestic_final=d,
        margin_adjustment=margin, clipping_residual=clipping, accounting_residual=accounting,
        simple_error=actual-simple, corrected_error=actual-(simple+clipping+accounting)))


def ineligible_summary(A, E, out):
    """Descriptive summaries of archived A calculations on excluded observations.
    Signed-input probability indices are historical computations, not valid probabilities.
    """
    sources = {
        'EXP-003': 'EXP-003-information-indices-real-tables/out/history_national.csv',
        'EXP-006': 'EXP-006-return-probability-decomposition/out/components_all_tables.csv',
        'EXP-007': 'EXP-007-irreversibility-and-hierarchy/out/measures_all_tables.csv',
    }
    summaries = []
    for exp, rel in sources.items():
        H = pd.read_csv(A / rel)
        H = H.drop(columns=['benchmark'], errors='ignore').merge(
            E[KEY+['eligible','benchmark']], on=KEY, how='left', validate='one_to_one')
        assert len(H) == len(E) and H.eligible.notna().all()
        for label, frame in [('all', H), ('benchmark', H[H.benchmark])]:
            for status, g in frame.groupby('eligible'):
                for c in g.select_dtypes(include='number').columns.difference(['year']):
                    v = g[c].replace([np.inf, -np.inf], np.nan).dropna()
                    summaries.append(dict(experiment=exp, sample=label, eligible=status,
                        measure=c, n_tables=len(g), n_finite=len(v), mean=v.mean(),
                        median=v.median(), std=v.std(), minimum=v.min(), maximum=v.max()))
    pd.DataFrame(summaries).to_csv(out/'A_descriptive_by_eligibility.csv', index=False)


def main():
    niot, A, B, S, out = sys.argv[1:6]
    A, out = Path(A), Path(out)
    out.mkdir(parents=True, exist_ok=True)
    sys.path[:0] = [str(A/'EXP-001-lrwiod-national-depth'),
                    str(A/'EXP-003-information-indices-real-tables')]
    from depth import tables
    from exp003 import augmented
    d = pd.read_csv(niot)
    rows, boundary = [], []
    for c, y, t in tables(d):
        F, _, _ = augmented(t); neg = F[F < 0]
        finite = bool(np.isfinite(F).all())
        valid = finite and neg.size == 0 and F.sum() > 0
        rows.append(dict(country=c, year=y, eligible=valid, n_negative_cells=int(neg.size),
            min_entry_over_total=float(F.min()/F.sum()),
            passes_tolerance_1e6=bool(finite and F.sum()>0 and
                (neg.size==0 or abs(neg.min())<1e-6*F[F>0].sum())),
            positive_row_sums=bool((F.sum(1)>0).all())))
        b = boundary_accounting(t, augmented)
        b.insert(0, 'year', y); b.insert(0, 'country', c); boundary.append(b)
    E = pd.DataFrame(rows)
    H = pd.read_csv(A/'EXP-003-information-indices-real-tables/out/history_national.csv')
    E = E.merge(H[KEY+['benchmark']], on=KEY, how='outer', validate='one_to_one', indicator=True)
    assert E['_merge'].eq('both').all() and len(E) == len(H)
    E.drop(columns='_merge').to_csv(out/'eligibility.csv', index=False)
    E = E.drop(columns='_merge')
    print(f'eligible {E.eligible.sum()} of {len(E)}; benchmark eligible {(E.eligible & E.benchmark).sum()} of {E.benchmark.sum()}; '
        f'ineligible that would pass a 1e-6 tolerance: {(~E.eligible & E.passes_tolerance_1e6).sum()}')
    assert E.loc[E.eligible, 'positive_row_sums'].all(), 'Valid probability law with zero row needs a support-aware walk'
    audit = pd.concat(boundary, ignore_index=True)
    assert np.allclose(audit.corrected_error, 0, atol=1e-7)
    audit.to_csv(out/'boundary_accounting_diagnostics.csv', index=False)
    bsum = []
    for label, g in [('all retained rows',audit),('negative boundary cells', audit[audit.negative])]:
        bsum.append(dict(sample=label, n=len(g),
            max_abs_simple_error=g.simple_error.abs().max(),
            max_abs_corrected_error=g.corrected_error.abs().max(),
            max_abs_clipping_residual=g.clipping_residual.abs().max(),
            max_abs_accounting_residual=g.accounting_residual.abs().max(),
            domestic_final_negative=int((g.domestic_final<0).sum()),
            margin_negative=int((g.margin_adjustment<0).sum())))
    pd.DataFrame(bsum).to_csv(out/'boundary_accounting_summary.csv', index=False)
    ineligible_summary(A, E, out)
    bad = set(zip(E.country[~E.eligible], E.year[~E.eligible]))
    keep = [(c,y) not in bad for c,y in zip(d.countrycode,d.year)]
    (out/'work').mkdir(exist_ok=True)
    d[keep].to_csv(out/'work/lr_wiod_niot_eligible.csv', index=False)
    Hm = H.copy()
    cols = [c for c in H.columns if c not in ('country','year','benchmark','main_source')]
    m = [(c,y) in bad for c,y in zip(Hm.country,Hm.year)]
    Hm.loc[m, cols] = np.nan
    Hm.to_csv(out/'history_national_masked.csv', index=False)
    print('masked rows:', sum(m))


if __name__ == '__main__':
    main()
