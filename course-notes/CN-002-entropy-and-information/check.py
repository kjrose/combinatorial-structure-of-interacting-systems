"""Numerical checks of CN-002. Standard library only; not a substitute for proofs."""
from itertools import product
from math import log, exp, sqrt, inf, isclose

TOL = 1e-11


def close(a, b):
    assert isclose(a, b, rel_tol=TOL, abs_tol=TOL), (a, b)


def H(p):
    return -sum(a*log(a) for a in p if a)


def D(p, q):
    if any(a and not b for a, b in zip(p, q)):
        return inf
    return sum(a*log(a/b) for a, b in zip(p, q) if a)


def margins(p):
    return [sum(p[0:2]), sum(p[2:4])], [p[0]+p[2], p[1]+p[3]]


def conditional(p):
    r, _ = margins(p)
    return sum(r[i]*H([p[j]/r[i] for j in range(2*i, 2*i+2)])
               for i in range(2) if r[i])


def mi(p):
    r, c = margins(p)
    return D(p, [a*b for a in r for b in c])


def joint_kl(p, q):
    r, _ = margins(p)
    s, _ = margins(q)
    return D(r, s)+sum(r[i]*D([p[j]/r[i] for j in range(2*i, 2*i+2)],
                              [q[j]/s[i] for j in range(2*i, 2*i+2)])
                        for i in range(2) if r[i])


def tables(k):
    for a,b,c in product(range(k+1), repeat=3):
        if a+b+c <= k:
            yield [a/k,b/k,c/k,1-(a+b+c)/k]


def event_kl(t,r):
    return D([t,1-t],[r,1-r])


def upper(r,rho):
    if event_kl(1,r)<=rho:
        return 1.
    a,b=r,1.
    for _ in range(90):
        m=(a+b)/2
        if event_kl(m,r)<=rho:
            a=m
        else:
            b=m
    return a


def kernel(p, k):
    return [sum(p[i]*k[i][j] for i in range(len(p))) for j in range(len(k[0]))]


def main():
    p = [3/8,1/8,1/8,3/8]
    r,c = margins(p)
    h = H([.75,.25])
    close(H(p),log(2)+h)
    close(mi(p),log(2)-h)
    close(conditional(p),h)
    close(80*H(p),100.43858601430028)
    for label in ([.25]*4,[.5,0,0,.5]):
        fine = [a*b for a in p for b in label]
        close(H(fine),H(p)+H(label))
        # A distribution over (X,A,Y,B); calculate its MI directly.
        fine_xy = {(i,k,j,l):p[2*i+j]*label[2*k+l]
                   for i,k,j,l in product(range(2),repeat=4)}
        fine_r = {(i,k):sum(v for (ii,kk,j,l),v in fine_xy.items() if (i,k)==(ii,kk))
                  for i,k in product(range(2),repeat=2)}
        fine_c = {(j,l):sum(v for (i,k,jj,ll),v in fine_xy.items() if (j,l)==(jj,ll))
                  for j,l in product(range(2),repeat=2)}
        fine_I = sum(v*log(v/(fine_r[i,k]*fine_c[j,l])) for (i,k,j,l),v in fine_xy.items() if v)
        close(fine_I,mi(p)+mi(label))
    ps=list(tables(8))
    # 165 2x2 tables, including structural zeros.
    for p in ps:
        r,c=margins(p)
        close(H(p),H(r)+conditional(p))
        close(mi(p),H(r)+H(c)-H(p))
        assert -TOL<=mi(p)<=min(H(r),H(c))+TOL
        for q in ps:
            if D(p,q)==inf:
                continue
            close(D(p,q),joint_kl(p,q))
            tv=sum(abs(a-b) for a,b in zip(p,q))/2
            assert D(p,q)+TOL>=2*tv*tv
            for k in ([[1,0],[1,0],[0,1],[0,1]], [[.6,.4],[.4,.6],[.8,.2],[.1,.9]]):
                assert D(kernel(p,k),kernel(q,k))<=D(p,q)+TOL
    print(f"Entropy, MI and chain rules, Pinsker and KL data processing checked on {len(ps)} two-by-two grid tables.")
    p,q=[.6,.4],[.5,.5]
    rho=D(p,q)
    close(upper(.5,rho),.6)
    close(upper(.5,.05),.6567815983649667)
    close(1-upper(.5,.05),.34321840163503325)
    print("Binary ambiguity interval at rho=.05:",1-upper(.5,.05),upper(.5,.05))
    q=[.2,.5,.3]; f=[.4,-.6,1.2]
    Z=sum(a*exp(b) for a,b in zip(q,f)); tilted=[a*exp(b)/Z for a,b in zip(q,f)]
    close(log(Z),sum(a*b for a,b in zip(tilted,f))-D(tilted,q))
    p1,p2=[.8,.2],[.2,.8]; w=.3
    bar=[w*a+(1-w)*b for a,b in zip(p1,p2)]
    q=[.6,.4]
    close(w*D(p1,q)+(1-w)*D(p2,q),w*D(p1,bar)+(1-w)*D(p2,bar)+D(bar,q))
    # One-step symmetric flip followed by another.
    assert log(2)-H([3/8,5/8]) < log(2)-H([1/4,3/4])
    close(D([.5,.5],[.75,.25]),.5*log(4/3))
    close(H([.5,.25,.25]),1.5*log(2))
    print("Variational, mixture, refinement, noisy-signal and free-energy examples passed.")
    print("All CN-002 checks passed.")


if __name__=="__main__":
    main()
