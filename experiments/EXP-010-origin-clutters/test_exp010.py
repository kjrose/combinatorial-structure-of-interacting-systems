"""Numerical verification for EXP-010.  python3 test_exp010.py   (pytest also works)"""
import os, sys, itertools, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from exp010 import (analyse_year, SEC, Q, minimal_family, exact_reliability, inclusion_exclusion_reliability,
                    enumeration_reliability)
nS = len(SEC); regions = ['CAN', 'USA']; reg = np.repeat(regions, nS); sec = np.tile(SEC, 2)
CAN, USA, MEX = 1, 2, 4                      # bitmasks of countries
rng = np.random.default_rng(10)

def test_two_products_sourced_only_from_the_same_country():
    """Shared origin: survival is 1 - q, not (1 - q)^2 (the review's counterexample to the product formula)."""
    assert np.isclose(exact_reliability([USA, USA]), 1 - Q) and np.isclose(enumeration_reliability([USA, USA]), 1 - Q)

def test_duplicates_and_supersets_do_not_change_reliability():
    assert minimal_family([USA, USA, USA | CAN, CAN | MEX, CAN | MEX]) == tuple(sorted([USA, CAN | MEX]))
    a = exact_reliability([USA, CAN | MEX]); assert np.isclose(a, exact_reliability([USA, USA, USA | CAN, CAN | MEX, CAN | MEX | USA]))
    assert np.isclose(a, (1 - Q) * (1 - Q ** 2))           # disjoint minimal sets: here the product IS exact

def test_overlapping_sets_closed_form():
    # {CAN,USA} and {USA,MEX}: fail iff USA fails and (CAN or MEX fails)  ->  R = 1 - q(1 - (1-q)^2)
    r = exact_reliability([CAN | USA, USA | MEX]); assert np.isclose(r, 1 - Q * (1 - (1 - Q) ** 2))
    assert not np.isclose(r, (1 - Q ** 2) ** 2)

def test_empty_family_and_empty_set():
    assert exact_reliability([]) == 1.0 and exact_reliability([0]) == 0.0 and exact_reliability([0, USA]) == 0.0

def test_against_enumeration_and_inclusion_exclusion_on_random_instances():
    for _ in range(400):
        n = int(rng.integers(1, 8)); k = int(rng.integers(1, 9)); q = float(rng.uniform(0.01, 0.6))
        sets = [int(rng.integers(1, 1 << n)) for _ in range(k)]
        e = enumeration_reliability(sets, q)
        assert np.isclose(exact_reliability(sets, q), e, atol=1e-12) and np.isclose(inclusion_exclusion_reliability(sets, q), e, atol=1e-12)

def test_world_example_single_foreign_origin_and_exact_reliability():
    Z = np.zeros((2 * nS, 2 * nS)); j = 0
    Z[nS + 5, j] = 10                                    # product 5 from USA only
    Z[3, j] = 6; Z[nS + 3, j] = 4                        # product 3 from CAN and USA
    x = np.full(2 * nS, 100.0); D = analyse_year(Z, x, reg, sec, regions, 0.05, 0.10)
    r = D[(D.buyer_country == 'CAN') & (D.buyer_sector == SEC[0])].iloc[0]
    assert r.n_essential == 2 and r.min_failure_size == 1 and r.spof_usa and r.spof_foreign and not r.spof_domestic
    assert r.n_minimal_failure_sets == 1 and np.isclose(r.reliability, 1 - Q)          # {USA} absorbs {CAN, USA}
    assert np.isclose(r.reliability_product_formula, (1 - Q) * (1 - Q ** 2))             # the old, wrong value

def test_threshold_changes_qualifying_origins():
    Z = np.zeros((2 * nS, 2 * nS)); Z[3, 0] = 9.5; Z[nS + 3, 0] = 0.5; x = np.full(2 * nS, 100.0)
    a = analyse_year(Z, x, reg, sec, regions, 0.05, 0.10).iloc[0]; b = analyse_year(Z, x, reg, sec, regions, 0.05, 0.04).iloc[0]
    assert a.min_failure_size == 1 and b.min_failure_size == 2

def test_no_qualifying_origin_is_flagged_not_scored():
    regs = [f'R{i}' for i in range(26)]; rg = np.repeat(regs, nS); sc = np.tile(SEC, 26)
    Z = np.zeros((26 * nS, 26 * nS)); Z[[i * nS + 3 for i in range(26)], 0] = 1.0      # product 3 spread evenly over 26 origins
    D = analyse_year(Z, np.full(26 * nS, 100.0), rg, sc, regs, 0.05, 0.10).iloc[0]
    assert D.n_products_no_qualifying_origin == 1 and np.isnan(D.reliability) and np.isnan(D.min_failure_size)

if __name__ == '__main__':
    for k, f in list(globals().items()):
        if k.startswith('test_'): f(); print('ok', k)
