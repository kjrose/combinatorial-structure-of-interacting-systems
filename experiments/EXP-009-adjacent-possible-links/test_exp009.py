"""Numerical verification for EXP-009.  python3 test_exp009.py"""
import os, sys, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from exp009 import auc
rng = np.random.default_rng(9)

def test_auc_matches_pairwise_definition():
    y = rng.random(300) < 0.3; s = rng.random(300) + 0.3 * y
    pos, neg = s[y], s[~y]; brute = (pos[:, None] > neg[None, :]).mean(); assert np.isclose(auc(y.astype(int), s), brute)

def test_auc_extremes():
    y = np.array([0, 0, 1, 1]); assert auc(y, np.array([1., 2, 3, 4])) == 1 and auc(y, np.array([4., 3, 2, 1])) == 0

def test_two_path_count():
    L = np.zeros((4, 4), bool); L[0, 1] = L[1, 2] = L[0, 3] = L[3, 2] = True; n2 = L.astype(float) @ L.astype(float)
    assert n2[0, 2] == 2 and n2.sum() == 2

if __name__ == '__main__':
    for k, f in list(globals().items()):
        if k.startswith('test_'): f(); print('ok', k)
