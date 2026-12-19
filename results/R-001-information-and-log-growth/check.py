#!/usr/bin/env python3
"""Numerical checks of R-001; not investment or betting advice."""
from math import log, isclose


def H(r):
    return -sum(v * log(v) for v in r if v)


def D(r, b):
    return sum(v * log(v / w) for v, w in zip(r, b) if v)


def G(r, b, odds):
    return sum(v * log(w * o) for v, w, o in zip(r, b, odds) if v)


def main():
    p = (.5, .5)
    for q in (.75, .51, .9):
        rs = [(q, 1-q), (1-q, q)]
        for odds in [(2, 2), (1.4, 3.7)]:
            I = H(p) - sum(H(r) for r in rs)/2
            assert isclose(sum(G(r, r, odds) for r in rs)/2-G(p,p,odds), I, abs_tol=1e-14)
            for low, high in [(0.2, 0.7), (0.45, 0.55)]:
                def opt(r):
                    v = max(low, min(high, r[0]))
                    return v, 1-v
                gap = sum(G(r,opt(r),odds) for r in rs)/2-G(p,opt(p),odds)
                exact = I+D(p,opt(p))-sum(D(r,opt(r)) for r in rs)/2
                assert isclose(gap,exact,abs_tol=1e-14)
                assert -1e-14 <= gap <= I+1e-14
    a,q = .9,.51
    odds=(2,2)
    rs=[(q,1-q),(1-q,q)]
    C=[(a,1-a),(1-a,a)]
    gap=sum(max(G(r,b,odds) for b in C) for r in rs)/2-max(G(p,b,odds) for b in C)
    I=H(p)-H(rs[0])
    assert isclose(gap,(q-.5)*log(a/(1-a)),abs_tol=1e-14)
    assert gap>I
    print("Complete and convex allocation checks passed.")
    print(f"Nonconvex menu: log-value increment = {gap:.9f}; mutual information = {I:.9f}.")


if __name__ == "__main__":
    main()
