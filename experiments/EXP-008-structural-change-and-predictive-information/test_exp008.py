"""Numerical verification for EXP-008.  python3 test_exp008.py"""
import os, sys, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from exp008 import js, predictive_information
rng = np.random.default_rng(8); OUT = os.path.join(HERE, 'out')
def rnd(n=6): P = rng.random((n, n)); return P / P.sum()

def test_js_properties():
    P, R = rnd(), rnd(); assert np.isclose(js(P, P), 0) and np.isclose(js(P, R), js(R, P)) and 0 < js(P, R) <= np.log(2)

def test_predictive_information_self_close_to_ami():
    P = rnd(); r, c = P.sum(1), P.sum(0); ami = float((P * np.log(P / np.outer(r, c))).sum())
    assert abs(predictive_information(P, P) - ami) < 0.01

def test_outputs_consistent():
    if not os.path.exists(f'{OUT}/pairs.csv'): return
    R = pd.read_csv(f'{OUT}/pairs.csv'); j = R.js.dropna()
    assert (j >= 0).all() and (j <= np.log(2)).all()
    assert R.js.isna().sum() == 8 and R.predictive_information.isna().sum() == 9, 'pairs involving a table with a negative boundary cell are undefined and excluded'

if __name__ == '__main__':
    for k, f in list(globals().items()):
        if k.startswith('test_'): f(); print('ok', k)
