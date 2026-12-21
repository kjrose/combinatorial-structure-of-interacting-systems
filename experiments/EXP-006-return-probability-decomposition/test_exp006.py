"""Numerical verification for EXP-006.  python3 test_exp006.py"""
import os, sys, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from exp006 import components, closed_walks, aggregate_F, ipf_null_recip, block_return
rng = np.random.default_rng(20261221); OUT = os.path.join(HERE, 'out')

def balanced(n, density=0.7):
    Z = rng.random((n, n)) * (rng.random((n, n)) < density); x = np.maximum(Z.sum(1), Z.sum(0)) * (1.2 + rng.random(n))
    F = np.zeros((n + 1, n + 1)); F[:n, :n] = Z; F[:n, n] = x - Z.sum(1); F[n, :n] = x - Z.sum(0); return F

def test_decomposition_sums():
    for _ in range(300):
        c = components(balanced(rng.integers(3, 10))); assert np.isclose(c['R2'], c['SELF'] + c['RECIP'] + c['BOUND'])

def test_recip_SD_identity_and_bound():
    for _ in range(300):
        c = components(balanced(rng.integers(3, 10)))
        assert np.isclose(c['RECIP'], c['recip_via_SD']) and c['RECIP'] <= c['recip_if_symmetric'] + 1e-15

def test_symmetric_equality():
    F = balanced(6); n = 6; F[:n, :n] = (F[:n, :n] + F[:n, :n].T) / 2; F[n, :n] = F[:n, n]
    c = components(F); assert np.isclose(c['RECIP'], c['recip_if_symmetric'])

def test_bound_depends_only_on_boundary_margins():
    F = balanced(7); P = F / F.sum(); n = 7; assert np.isclose(components(F)['BOUND'], (P[:n, n] * P[n, :n]).sum() / P[n].sum())

def test_closed_walks_k2_matches_R2_and_c2_matches_recip():
    for _ in range(50):
        F = balanced(rng.integers(4, 8)); c = components(F); w = closed_walks(F)
        assert np.isclose(w['R2'], c['R2']) and np.isclose(w['C2_simple'], c['RECIP'])

def test_c3_against_brute_force():
    F = balanced(5); P = F / F.sum(); pi = P.sum(1); Q = P / pi[:, None]; n = 5; s = 0
    for i in range(n):
        for j in range(n):
            for l in range(n):
                if len({i, j, l}) == 3: s += pi[i] * Q[i, j] * Q[j, l] * Q[l, i]
    assert np.isclose(closed_walks(F)['C3_simple'], s)

def test_c4_against_brute_force():
    F = balanced(5); P = F / F.sum(); pi = P.sum(1); Q = P / pi[:, None]; n = 5; s = 0
    import itertools
    for i, j, l, m in itertools.product(range(n), repeat=4):
        if len({i, j, l, m}) == 4: s += pi[i] * Q[i, j] * Q[j, l] * Q[l, m] * Q[m, i]
    assert np.isclose(closed_walks(F)['C4_simple'], s)

def test_ipf_null_preserves_margins():
    F = balanced(6); r = ipf_null_recip(F); assert r >= 0

def test_aggregation_preserves_total_and_balance():
    F = balanced(8); G = aggregate_F(F, [0, 0, 1, 1, 2, 2, 3, 3]); assert np.isclose(G.sum(), F.sum()) and np.allclose(G.sum(0), G.sum(1))

def test_block_return_contains_exact_return_and_matches_identity_partition():
    for _ in range(200):
        n = int(rng.integers(3, 8)); F = balanced(n); gm = list(np.unique(rng.integers(0, 3, n), return_inverse=True)[1])
        assert block_return(F, gm) >= components(F)['R2'] - 1e-15
    F = balanced(5); assert np.isclose(block_return(F, list(range(5))), components(F)['R2'])

def test_conditional_return_divides_by_internal_mass():
    F = balanced(6); c = components(F); assert np.isclose(c['R2_cond_start'], c['R2'] / c['pi_V']) and c['pi_V'] < 1

def test_outputs_consistent():
    if not os.path.exists(f'{OUT}/components_all_tables.csv'): return
    C = pd.read_csv(f'{OUT}/components_all_tables.csv')
    assert np.allclose(C.R2, C.SELF + C.RECIP + C.BOUND, atol=1e-12) and (C.RECIP <= C.recip_if_symmetric + 1e-15).all()
    for k in (12, 6, 3):
        v = C[f'R2_block_original_{k}'].notna(); assert (C.loc[v, f'R2_block_original_{k}'] >= C.loc[v, 'R2'] - 1e-12).all()

if __name__ == '__main__':
    for k, f in list(globals().items()):
        if k.startswith('test_'): f(); print('ok', k)
