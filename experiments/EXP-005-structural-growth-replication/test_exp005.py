"""Numerical verification for EXP-005.  python3 test_exp005.py   (pytest also works)
Synthetic checks need no data; the output checks run only if out/ exists."""
import os, sys, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from build_panel import concordance_matrix, CODES, SEC23, check
from exp003 import augmented
OUT = os.path.join(HERE, 'out')

def test_concordance_is_a_partition():
    S = concordance_matrix(); assert S.shape == (23, 56) and (S.sum(0) == 1).all() and (S.sum(1) >= 1).all()

def test_aggregation_preserves_totals():
    rng = np.random.default_rng(1); S = concordance_matrix(); Z = rng.random((56, 56)); Za = S @ Z @ S.T
    assert np.isclose(Za.sum(), Z.sum()) and np.allclose(Za.sum(1), S @ Z.sum(1))

def test_augmented_table_is_balanced():
    rng = np.random.default_rng(2); n = 6; Z = rng.random((n, n)); x = Z.sum(1) + Z.sum(0) + 1
    F = np.zeros((n + 1, n + 1)); F[:n, :n] = Z; F[:n, n] = x - Z.sum(1); F[n, :n] = x - Z.sum(0)
    assert np.allclose(F.sum(0), F.sum(1)) and check(F)

def test_outputs_consistent():
    if not os.path.exists(f'{OUT}/primary.csv'): return
    P = pd.read_csv(f'{OUT}/primary.csv').set_index('hypothesis'); panel = pd.read_csv(f'{OUT}/panel.csv')
    assert set(P.index) == {'H1', 'H2'}
    assert panel.country.nunique() == 43 and panel.year.between(2000, 2014).all()
    p = P.wild_p.sort_values(); holm = np.minimum(1, np.maximum.accumulate(p.values * np.array([2, 1])))   # Holm, two hypotheses
    assert np.allclose(P.loc[p.index, 'holm_p'], holm)
    assert np.isclose(P.loc['H1', 'beta'], 0.9049, atol=1e-3) and np.isclose(P.loc['H2', 'beta'], -0.1233, atol=1e-3)
    assert (P.verdict == 'failed').all(), 'recorded verdicts'

if __name__ == '__main__':
    for k, f in list(globals().items()):
        if k.startswith('test_'): f(); print('ok', k)
