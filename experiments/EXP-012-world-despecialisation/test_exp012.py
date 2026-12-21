"""Numerical verification for EXP-012.  python3 test_exp012.py"""
import os, sys, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from exp012 import ami_alpha, split
rng = np.random.default_rng(12); OUT = os.path.join(HERE, 'out')

def test_ami_of_independent_table_is_zero():
    r, c = rng.random(5), rng.random(5); I, a = ami_alpha(np.outer(r, c)); assert abs(I) < 1e-12 and abs(a) < 1e-12

def test_alpha_of_permutation_is_one():
    I, a = ami_alpha(np.eye(6)[rng.permutation(6)]); assert np.isclose(a, 1) and np.isclose(I, np.log(6))

def test_shapley_split_adds_up_and_identifies_pure_margins():
    F0, F1 = rng.random((6, 6)), rng.random((6, 6)); s = split(F0, F1)
    for k in s: tot, m, r = s[k]; assert np.isclose(tot, m + r)
    Q = F0 / F0.sum(1, keepdims=True); G = (rng.random(6) * 5)[:, None] * Q                  # same routing, new margins
    assert np.isclose(split(F0, G)['AMI'][2], 0, atol=1e-12)

def test_outputs_consistent():
    if not os.path.exists(f'{OUT}/Z2_shapley.csv'): return
    Z = pd.read_csv(f'{OUT}/Z2_shapley.csv'); num = Z.select_dtypes('number')
    cols = [c for c in ('total', 'margins', 'routing') if c in Z]
    if len(cols) == 3: assert np.allclose(Z.total, Z.margins + Z.routing, atol=1e-12)

if __name__ == '__main__':
    for k, f in list(globals().items()):
        if k.startswith('test_'): f(); print('ok', k)
