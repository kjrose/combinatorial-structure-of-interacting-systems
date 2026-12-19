#!/usr/bin/env python3
"""Small numerical checks of the R-002 identities (k_B T = 1)."""
from math import exp, log, isclose


def H(p):
    return -sum(x*log(x) for x in p if x)


def KL(p,q):
    return sum(x*log(x/y) for x,y in zip(p,q) if x)


def F(p,e):
    return sum(x*y for x,y in zip(p,e))-H(p)


def flat(P):
    return [v for row in P for v in row]


def main():
    e=[-1,2,4]
    z=sum(exp(-v) for v in e)
    pi=[exp(-v)/z for v in e]
    p=[.3,.4,.3]
    assert isclose(F(p,e)-F(pi,e),KL(p,pi),abs_tol=1e-14)
    P=[3/8,1/8,1/8,3/8]
    ind=[.25]*4
    I=KL(P,ind)
    for J in (0,.1,1,2):
        energy=[-J,0,0,-J]
        assert isclose(F(P,energy)-F(ind,energy),I-J/4,abs_tol=1e-14)
    prior=[.5,.5]
    post=[(.75,.25),(.25,.75)]
    assert isclose(sum(F(r,[1,3]) for r in post)/2-F(prior,[1,3]),I,abs_tol=1e-14)
    a,b,c=.5,.35,.15
    sym=[[a,b,c],[b,c,a],[c,a,b]]
    circ=[[a,b,c],[c,a,b],[b,c,a]]
    S=[[x/3 for x in row] for row in sym]
    C=[[x/3 for x in row] for row in circ]
    assert all(isclose(sum(row),1/3) for row in S+C)
    assert all(isclose(sum(col),1/3) for col in list(zip(*S))+list(zip(*C)))
    assert sorted(flat(S))==sorted(flat(C))
    assert isclose(KL(flat(S),flat(list(zip(*S)))),0,abs_tol=1e-14)
    assert isclose(KL(flat(C),flat(list(zip(*C)))),(b-c)*log(b/c),abs_tol=1e-14)
    print(f"Gibbs, correlation, conditional and interaction identities passed; I = {I:.9f}.")
    print(f"Matched-AMI reversal divergences: 0 and {(b-c)*log(b/c):.9f}.")


if __name__ == "__main__":
    main()
