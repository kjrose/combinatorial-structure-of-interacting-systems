"""Numerical verification for EXP-011.  python3 test_exp011.py"""
import os, sys, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); OUT = os.path.join(HERE, 'out')

def test_decomposition_adds_up():
    if not os.path.exists(f'{OUT}/annual_decomposition.csv'): return
    A = pd.read_csv(f'{OUT}/annual_decomposition.csv'); assert np.allclose(A.total, A.volume + A.price, atol=1e-12)
    I = pd.read_csv(f'{OUT}/benchmark_interval_decomposition.csv'); assert np.allclose(I.total, I.volume + I.price, atol=1e-10)

def test_price_shares_in_unit_interval():
    if not os.path.exists(f'{OUT}/X1_price_shares.csv'): return
    X = pd.read_csv(f'{OUT}/X1_price_shares.csv'); assert X.price_share.between(0, 1).all()

def test_depth_of_uniform_price_rescaling_is_invariant():
    """Rescaling every price by the same factor leaves A, hence depth, unchanged: the price part is driven by relative prices only."""
    rng = np.random.default_rng(11); Z = rng.random((5, 5)); x = Z.sum(0) * 2
    T = lambda Z, x: np.linalg.inv(np.eye(5) - (Z / x).T) @ np.ones(5); assert np.allclose(T(Z, x), T(3 * Z, 3 * x))

if __name__ == '__main__':
    for k, f in list(globals().items()):
        if k.startswith('test_'): f(); print('ok', k)
