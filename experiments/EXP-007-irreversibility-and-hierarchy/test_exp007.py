"""Numerical verification for EXP-007.  python3 test_exp007.py"""
import os, sys, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from exp007 import irreversibility, hodge, mackay
from exp006 import aggregate_F
rng = np.random.default_rng(7); OUT = os.path.join(HERE, 'out')

def balanced(n, density=0.6):
    Z = rng.random((n, n)) * (rng.random((n, n)) < density); x = np.maximum(Z.sum(1), Z.sum(0)) * (1.2 + rng.random(n))
    F = np.zeros((n + 1, n + 1)); F[:n, :n] = Z; F[:n, n] = x - Z.sum(1); F[n, :n] = x - Z.sum(0); return F

def test_irreversibility_zero_iff_symmetric():
    A = rng.random((6, 6)); assert np.isclose(irreversibility(A + A.T)[0], 0) and irreversibility(A)[0] > 0

def test_irreversibility_bounded_by_2log2():
    for _ in range(100): assert irreversibility(rng.random((5, 5)) * (rng.random((5, 5)) < 0.5) + np.eye(5) * 1e-3)[0] <= 2 * np.log(2) + 1e-12

def test_monotone_under_coarse_graining():
    for _ in range(300):
        n = rng.integers(4, 10); F = balanced(n); gm = list(rng.integers(0, max(2, n // 2), n))
        gm = list(np.unique(gm, return_inverse=True)[1]); assert irreversibility(aggregate_F(F, gm))[0] <= irreversibility(F)[0] + 1e-12

def test_balanced_table_has_no_gradient_part():
    for _ in range(50): assert hodge(balanced(rng.integers(3, 9)))['gradient_share'] < 1e-20

def test_pure_potential_flow_is_all_gradient():
    h = rng.random(6); D = h[:, None] - h[None, :]; F = np.maximum(D, 0) + 1.0; assert np.isclose(hodge(F)['gradient_share'], 1)

def test_pure_cycle_has_no_gradient_part():
    F = np.zeros((5, 5)); [F.__setitem__((i, (i + 1) % 5), 1) for i in range(5)]; assert hodge(F)['gradient_share'] < 1e-20

def test_mackay_chain_is_coherent():
    W = np.zeros((5, 5)); [W.__setitem__((i, i + 1), 1) for i in range(4)]; h, F0 = mackay(W)
    assert np.isclose(F0, 0) and np.allclose(np.diff(h), 1)

def test_outputs_consistent():
    if not os.path.exists(f'{OUT}/measures_all_tables.csv'): return
    M = pd.read_csv(f'{OUT}/measures_all_tables.csv')
    assert (M.gradient_share.fillna(0) < 1e-12).all() and (M.irreversibility_12 <= M.irreversibility + 1e-12).all()
    assert (M.irreversibility_6 <= M.irreversibility_12 + 1e-12).all() and (M.irreversibility_3 <= M.irreversibility_6 + 1e-12).all()

if __name__ == '__main__':
    for k, f in list(globals().items()):
        if k.startswith('test_'): f(); print('ok', k)
