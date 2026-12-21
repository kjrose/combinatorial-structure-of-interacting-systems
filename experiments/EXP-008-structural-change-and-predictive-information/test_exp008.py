"""Numerical verification for EXP-008.  python3 test_exp008.py"""
import os, sys, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from exp008 import js, pi_terms, is_valid, repair, ami
rng = np.random.default_rng(8); OUT = os.path.join(HERE, 'out')
def rnd(n=6): P = rng.random((n, n)); return P / P.sum()

def test_js_properties():
    P, R = rnd(), rnd(); assert np.isclose(js(P, P), 0) and np.isclose(js(P, R), js(R, P)) and 0 < js(P, R) <= np.log(2)

def test_signed_tables_are_rejected_not_masked():
    P = rnd(); S = P.copy(); S[0, 1] = -0.01
    assert not is_valid(S)
    for f in (lambda: js(P, S), lambda: pi_terms(P, S), lambda: pi_terms(S, P)):
        try: f(); raise AssertionError('signed table accepted')
        except ValueError: pass
    Rp = repair(S); assert is_valid(Rp) and np.isclose(Rp.sum(), 1) and Rp[0, 1] == 0

def test_decomposition_identities():
    for _ in range(200):
        Ps, Pt = rnd(), rnd(); d = pi_terms(Ps, Pt)
        assert np.isclose(d['PI_hist'], d['AMI_t'] + d['D_marg'] - d['D_route'])
        assert np.isclose(d['PI_cur'], d['AMI_t'] - d['D_route']) and d['persistence'] <= 1 + 1e-12

def test_historical_ratio_can_exceed_one():
    """Same routing, shifted destination margin: PI_hist > AMI_t, so PI_hist / AMI_t is not a share."""
    Q = rng.random((5, 5)); Q /= Q.sum(1, keepdims=True); Pt = 0.2 * Q
    rs = np.array([0.6, 0.1, 0.1, 0.1, 0.1]); Ps = rs[:, None] * Q      # c_s != c_t, Q identical
    d = pi_terms(Ps, Pt); assert d['D_marg'] > 0 and d['hist_gain_over_AMI'] > 1 and d['persistence'] <= 1

def test_zero_ami_gives_nan_ratios():
    Pt = np.outer(rng.random(4), rng.random(4)); Pt /= Pt.sum(); d = pi_terms(rnd(4), Pt)
    assert abs(d['AMI_t']) < 1e-12 and np.isnan(d['persistence']) and np.isnan(d['hist_gain_over_AMI'])

def test_support_violation_is_flagged():
    Ps = rnd(4); Ps[:, 3] = 0; Ps /= Ps.sum(); d = pi_terms(Ps, rnd(4))
    assert d['support_ok'] is False and np.isnan(d['PI_hist'])

def test_new_links_counted():
    Ps = rnd(4); Ps[0, 1] = 0; Ps /= Ps.sum(); assert pi_terms(Ps, rnd(4))['new_links'] == 1

def test_outputs_consistent():
    if not os.path.exists(f'{OUT}/pairs.csv'): return
    R = pd.read_csv(f'{OUT}/pairs.csv'); V = R[R.valid_from & R.valid_to]
    assert R.js[~(R.valid_from & R.valid_to)].isna().all() and (V.js.between(0, np.log(2))).all()
    assert np.allclose(V.PI_hist, V.AMI_t + V.D_marg - V.D_route) and (V.persistence <= 1 + 1e-12).all()
    assert len(R) == 258 and len(V) == 189

if __name__ == '__main__':
    for k, f in list(globals().items()):
        if k.startswith('test_'): f(); print('ok', k)
