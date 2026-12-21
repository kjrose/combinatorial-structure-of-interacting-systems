"""Numerical verification for EXP-017.  python3 test_exp017.py
Data-free checks always run; checks against the audit outputs run when out/ and the original experiment outputs exist."""
import os, sys, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.dirname(HERE); OUT = os.path.join(HERE, 'out'); RUNS = os.path.join(OUT, 'runs')
sys.path[:0] = [os.path.join(EXP, 'EXP-003-information-indices-real-tables'), os.path.join(EXP, 'EXP-001-lrwiod-national-depth')]

def test_boundary_cell_accounting_identity():
    """F[i,B] = exports + (1 - m) * domestic final demand + margin adjustment, where x = sum Z + dfin + X - M + MRG_raw."""
    from exp003 import augmented
    rng = np.random.default_rng(17); n = 5
    for _ in range(200):
        Z = rng.random((n, n)); dfin = rng.normal(0.5, 1, n); X = rng.random(n); M = rng.random(n) * 3; mrg = rng.normal(0, 0.5, n)
        x = Z.sum(1) + dfin + X - M + mrg
        if (x <= 1e-3).any() or (Z.sum(0) > x).any(): continue
        F, _, _ = augmented(dict(Z=Z, x=x, dfin=dfin, M=M))
        absn = Z.sum(1) + dfin; m = np.clip(np.where(absn > 0, M / absn, 0), 0, 1)
        assert np.allclose(F[:n, n], X + (1 - m) * dfin + mrg)

def test_eligibility_rule_counts():
    if not os.path.exists(f'{OUT}/eligibility.csv'): return
    E = pd.read_csv(f'{OUT}/eligibility.csv')
    assert len(E) == 900 and E.eligible.sum() == 678 and ((E.n_negative_cells > 0) == ~E.eligible).all()

def test_eligible_tables_identical_in_A_and_B():
    a = os.path.join(EXP, 'EXP-003-information-indices-real-tables', 'out', 'history_national.csv')
    b = os.path.join(RUNS, 'B', 'EXP-003-information-indices-real-tables', 'history_national_eligible_only.csv')
    if not (os.path.exists(a) and os.path.exists(b)): return
    A, B = pd.read_csv(a), pd.read_csv(b); M = A.merge(B, on=['country', 'year'], suffixes=('_a', '_b'))
    assert len(M) == 678
    for c in ['aug_I', 'aug_alpha', 'return_k2', 'second_eigenvalue', 'HEM_mean', 'CASC30_mean']:
        assert np.allclose(M[c + '_a'], M[c + '_b'], equal_nan=True)

def test_no_bridging_of_changes():
    a = os.path.join(EXP, 'EXP-004-ami-and-growth', 'out', 'analysis_sample.csv'); b = os.path.join(RUNS, 'B', 'EXP-004-ami-and-growth', 'analysis_sample.csv')
    if not (os.path.exists(a) and os.path.exists(b)): return
    A, B = pd.read_csv(a), pd.read_csv(b); M = A.merge(B, on=['country', 'year'], suffixes=('_a', '_b'))
    v = M.dAMI_per_year_b.notna()
    assert np.allclose(M.dAMI_per_year_a[v], M.dAMI_per_year_b[v])          # every retained change equals its original value
    E = pd.read_csv(f'{OUT}/eligibility.csv'); bad = set(zip(E.country[~E.eligible], E.year[~E.eligible]))
    assert not any((c, y) in bad for c, y in zip(B.country, B.year))

def test_claims_table_complete():
    if not os.path.exists(f'{OUT}/claims_audit.csv'): return
    D = pd.read_csv(f'{OUT}/claims_audit.csv')
    assert D.classification.notna().all() and set(D.experiment) == {'EXP-003', 'EXP-004', 'EXP-006', 'EXP-007'}

def test_world_clipping_below_trigger():
    if not os.path.exists(f'{OUT}/world_clipping.csv'): return
    assert (pd.read_csv(f'{OUT}/world_clipping.csv').clipped_share_of_total_flow <= 0.001).all()

if __name__ == '__main__':
    for k, f in list(globals().items()):
        if k.startswith('test_'): f(); print('ok', k)
