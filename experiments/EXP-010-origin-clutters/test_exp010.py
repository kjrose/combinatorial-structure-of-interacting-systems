"""Numerical verification for EXP-010 on a hand-built 2-region, 23-product world.  python3 test_exp010.py"""
import os, sys, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from exp010 import analyse_year, SEC, Q
nS = len(SEC); regions = ['CAN', 'USA']; reg = np.repeat(regions, nS); sec = np.tile(SEC, 2)

def test_single_foreign_origin_is_detected():
    Z = np.zeros((2 * nS, 2 * nS)); j = 0                     # buyer: CAN sector 0
    Z[nS + 5, j] = 10                                         # product 5 bought only from USA
    Z[3, j] = 6; Z[nS + 3, j] = 4                            # product 3 from both origins
    x = np.full(2 * nS, 100.0); D = analyse_year(Z, x, reg, sec, regions, 0.05, 0.10)
    r = D[(D.buyer_country == 'CAN') & (D.buyer_sector == SEC[0])].iloc[0]
    assert r.n_essential == 2 and r.min_failure_size == 1 and r.spof_usa and r.spof_foreign and not r.spof_domestic
    assert np.isclose(r.reliability, (1 - Q) * (1 - Q ** 2))

def test_threshold_changes_qualifying_origins():
    Z = np.zeros((2 * nS, 2 * nS)); Z[3, 0] = 9.5; Z[nS + 3, 0] = 0.5; x = np.full(2 * nS, 100.0)
    a = analyse_year(Z, x, reg, sec, regions, 0.05, 0.10).iloc[0]; b = analyse_year(Z, x, reg, sec, regions, 0.05, 0.04).iloc[0]
    assert a.min_failure_size == 1 and b.min_failure_size == 2

if __name__ == '__main__':
    for k, f in list(globals().items()):
        if k.startswith('test_'): f(); print('ok', k)
