"""NR-003: reproducible checks (Python 3, standard library only)."""
from fractions import Fraction as F
from math import log, exp, isclose


def require(x, y):
    assert isclose(x, y, abs_tol=2e-12, rel_tol=2e-12), (x, y)


def entropy(xs):
    return -sum(float(x) * log(float(x)) for x in xs if x)


def measures(P):
    r, c = list(map(sum, P)), list(map(sum, zip(*P)))
    assert sum(r) == sum(c) == 1
    H = entropy(x for row in P for x in row)
    I = entropy(r) + entropy(c) - H
    a = I / H
    return I, H, a, -a * log(a) if a > 0 else 0.0


def aggregate(P, k):
    n = len(P) // k
    return [[sum(P[i*k+a][j*k+b] for a in range(k) for b in range(k))
             for j in range(n)] for i in range(n)]


def refine(P, k, q):
    B = [[q * (a == b) + (1-q)/k for b in range(k)] for a in range(k)]
    return [[P[i][j]*B[a][b]/k
             for j in range(len(P)) for b in range(k)]
            for i in range(len(P)) for a in range(k)]


def formula(I, H, k, q):
    h = entropy([q + (1-q)/k] + [(1-q)/k]*(k-1))
    return (I + log(k) - h) / (H + log(k) + h)


P = [[F(3,8), F(1,8)], [F(1,8), F(3,8)]]
F1 = [[F(x,32) for x in row] for row in
      [[3,3,1,1], [3,3,1,1], [1,1,3,3], [1,1,3,3]]]
F2 = [[F(x,32) for x in row] for row in
      [[3,3,1,1], [1,3,3,1], [1,1,3,3], [3,1,1,3]]]
assert F1 == refine(P, 2, F(0))
assert aggregate(F1, 2) == P
assert aggregate(F2, 2) == [[F(5,16), F(3,16)], [F(3,16), F(5,16)]]
I, H, a, R = measures(P)
for x,y in zip(measures(F1), measures(F2)):
    require(x,y)
for name, table in [('coarse P', P), ('F1 fine', F1), ('F2 fine', F2), ('F2 coarse', aggregate(F2,2))]:
    print(name, 'I H alpha R:', ' '.join(f'{v:.6f}' for v in measures(table)))
for k in (2, 4, 8, 16):
    for q in (F(0), F(1,2), F(1)):
        M = refine(P, k, q)
        assert aggregate(M,k) == P
        assert list(map(sum,M)) == [F(1,2*k)] * (2*k)
        assert list(map(sum,zip(*M))) == [F(1,2*k)] * (2*k)
        # Exact strong lumpability (condition on each starting fine state).
        for i in range(2):
            for a in range(k):
                for j in range(2):
                    assert sum(M[i*k+a][j*k+b] for b in range(k)) / F(1,2*k) == 2*P[i][j]
        Ip, Hp, ap, Rp = measures(M)
        require(ap, formula(I,H,k,float(q)))
        if q == 0:
            require(Ip,I); require(Hp,H+2*log(k))
        if q == 1:
            require(Ip,I+log(k)); require(Hp,H+log(k))
        print(f'k={k:2}, q={float(q):.1f}: alpha={ap:.6f}, R={Rp:.6f}')
# Find a positive refinement with R = 1/e (alpha = 1/e).
target = exp(-1)
k = 2
assert formula(I,H,k,0)<target<formula(I,H,k,1)
lo, hi = 0., 1.
for step in range(80):
    mid = (lo+hi)/2
    if formula(I,H,k,mid) < target: lo=mid
    else: hi=mid
q = F((lo+hi)/2)
M = refine(P,k,q)
assert all(x>0 for row in M for x in row)
assert aggregate(M,k)==P
require(measures(M)[2], target)
require(measures(M)[3], target)
print(f'Positive refinement k={k}, q≈{float(q):.8f}, alpha=R≈{target:.8f}')
print('All checks passed.')
