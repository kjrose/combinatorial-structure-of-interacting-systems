"""Exact small-case checks of R-003; KL calculations use floating point."""
from itertools import product
from fractions import Fraction as F
from math import log, comb


def subsets(n):
    return tuple(range(1 << n))


def leq(a, b):
    return a & b == a


def minimal(xs):
    return tuple(x for x in xs if not any(y != x and leq(y, x) for y in xs))


def maximal(xs):
    return tuple(x for x in xs if not any(y != x and leq(x, y) for y in xs))


def blocker(C, n):
    return minimal([d for d in subsets(n) if all(d & a for a in C)])


def predicates(n):
    ss = subsets(n)
    for inner in product((0, 1), repeat=len(ss)-2):
        v = (0,) + inner + (1,)
        if all(v[a] <= v[b] for a in ss for b in ss if leq(a, b)):
            yield v


def cover(P, N, n):
    return (tuple(int(any(leq(a, s) for a in P)) for s in subsets(n)),
            tuple(int(not any(leq(s, b) for b in N)) for s in subsets(n)))


def cheapest(v, costs, n):
    E = (1 << n)-1
    return min(sum(costs[i] for i in range(n) if not (s >> i) & 1)
               for s in subsets(n) if not v[s])


def boundary_search(v, n):
    E = (1 << n)-1
    P, N = {E}, {0}
    queries = set()

    def ask(s):
        l, u = cover(P, N, n)
        if l[s] == u[s]:
            return l[s]
        queries.add(s)
        (P if v[s] else N).add(s)
        return v[s]

    while True:
        L, U = cover(P, N, n)
        unknown = next((s for s in subsets(n) if L[s] != U[s]), None)
        if unknown is None:
            assert L == U == v
            return len(queries)
        current = unknown
        result = ask(current)
        for i in range(n):
            bit = 1 << i
            if result and current & bit:
                candidate = current ^ bit
                if ask(candidate):
                    current = candidate
            elif not result and not current & bit:
                candidate = current | bit
                if not ask(candidate):
                    current = candidate
        if result:
            assert current in minimal([s for s in subsets(n) if v[s]])
        else:
            assert current in maximal([s for s in subsets(n) if not v[s]])


def exact_checks():
    n = 3
    E = (1 << n)-1
    vs = list(predicates(n))
    costs = (F(1, 3), F(5, 2), F(4, 3))
    weights = tuple(F(s+1, 36) for s in subsets(n))  # arbitrary positive correlated law
    assert sum(weights) == 1
    count = 0
    for labels in product((-1, 0, 1), repeat=E-1):
        P = {E} | {s for s, z in enumerate(labels, 1) if z == 1}
        N = {0} | {s for s, z in enumerate(labels, 1) if z == 0}
        fits = [v for v in vs if all(v[s] for s in P) and all(not v[s] for s in N)]
        L, U = cover(P, N, n)
        contradiction = any(leq(a, b) for a in P for b in N)
        assert bool(fits) == (not contradiction)
        if not fits:
            continue
        count += 1
        assert L in fits and U in fits
        assert all(L[s] == min(v[s] for v in fits) and U[s] == max(v[s] for v in fits) for s in subsets(n))
        C_L = minimal(P)
        B_U = minimal([E ^ b for b in N])
        assert set(blocker(minimal([s for s in subsets(n) if U[s]]), n)) == set(B_U)
        failcost = lambda ds: sum(costs[i] for i in range(n) if ds >> i & 1)
        assert min(cheapest(v, costs, n) for v in fits) == min(map(failcost, blocker(C_L, n)))
        assert max(cheapest(v, costs, n) for v in fits) == min(failcost(E ^ b) for b in N)
        reliab = lambda v: sum(weights[s] * v[s] for s in subsets(n))
        assert min(map(reliab, fits)) == reliab(L)
        assert max(map(reliab, fits)) == reliab(U)
        if len(fits) == 1:
            actual = fits[0]
            assert set(minimal([s for s in subsets(n) if actual[s]])) <= P
            assert set(maximal([s for s in subsets(n) if not actual[s]])) <= N
        else:
            assert L != U
    print(f"All {count} consistent exact three-supplier observation transcripts passed.")


def realization_checks():
    n = 4
    E = (1 << n)-1
    p = tuple(map(F, (2, 3, 5, 7)))
    xstar = tuple(map(F, (1, 2, 3, 4)))
    ystar = F(11, 3)
    cost = sum(pi*xi for pi, xi in zip(p, xstar))
    share = tuple(pi*xi/cost for pi, xi in zip(p, xstar))
    q = min(share)*ystar
    cnt = 0
    for v in predicates(n):
        cnt += 1
        C = minimal([s for s in subsets(n) if v[s]])
        B = blocker(C, n)
        M = maximal([s for s in subsets(n) if not v[s]])
        assert set(E ^ d for d in B) == set(M)
        assert blocker(B, n) == C

        def f(x):
            ratios = [x[i]/xstar[i] for i in range(n)]
            return ystar*min(sum(pi*xi for pi, xi in zip(p, x))/cost,
                            min(sum(ratios[i] for i in range(n) if d >> i & 1)/d.bit_count() for d in B))

        assert f(xstar) == ystar
        for s in subsets(n):
            x = tuple(xstar[i] if s >> i & 1 else F(0) for i in range(n))
            value = f(x)
            assert (value >= q) == bool(v[s])
            assert (value == 0) == (not v[s])
            # strict threshold and unique-optimality mixture preserves the labels
            mixed = F(3, 4)*value+F(1, 4)*ystar*min(x[i]/xstar[i] for i in range(n))
            assert (mixed >= q/2) == bool(v[s])
        assert boundary_search(v, n) <= min((n+1)*(len(C)+len(B)), 2**n-2)
        # Certify and test the necessity of each non-background boundary point.
        P, N = set(C) | {E}, set(M) | {0}
        assert cover(P, N, n) == (v, v)
        for a in C:
            if a != E:
                assert cover(P-{a}, N, n)[0][a] == 0
        for b in M:
            if b:
                assert cover(P, N-{b}, n)[1][b] == 1
    print(f"All {cnt} nondegenerate four-supplier monotone functions passed realisation, duality and adaptive recovery checks.")


def binary_kl(t, r):
    return (t*log(t/r) if t else 0.0) + ((1-t)*log((1-t)/(1-r)) if t != 1 else 0.0)


def endpoint(r, rho, upper):
    outer, inner = (1.0, r) if upper else (0.0, r)
    if binary_kl(outer, r) <= rho:
        return outer
    for _ in range(90):
        t = (outer+inner)/2
        if binary_kl(t, r) > rho:
            outer = t
        else:
            inner = t
    return inner


def example():
    P, N = {31, 3, 12}, {0, 5, 10}
    L, U = cover(P, N, 5)
    C_L, C_U = (minimal([s for s in subsets(5) if v[s]]) for v in (L, U))
    assert set(C_L) == {3, 12}
    assert set(C_U) == {3, 9, 6, 12, 16}
    assert set(blocker(C_L, 5)) == {5, 9, 6, 10}
    assert set(blocker(C_U, 5)) == {21, 26}
    assert sum(L) == 14 and sum(U) == 25
    assert cheapest(L, (1,)*5, 5) == 2 and cheapest(U, (1,)*5, 5) == 3
    Q = [1/32]*32
    rho = 0.05
    endpts = []
    for v, upper in ((U, False), (L, True)):
        r = sum(Q[s] for s in subsets(5) if not v[s])
        t = endpoint(r, rho, upper)
        p = [Q[s]*(t/r if not v[s] else (1-t)/(1-r)) for s in subsets(5)]
        assert abs(sum(p)-1) < 1e-12
        assert abs(sum(p[s] for s in subsets(5) if not v[s])-t) < 1e-12
        assert abs(sum(a*log(a/b) for a,b in zip(p,Q) if a)-rho) < 1e-10
        endpts.append(t)
    print(f"Five-supplier nominal failure bounds: {F(7,32)}, {F(9,16)}; KL radius {rho}: {endpts[0]:.8f}, {endpts[1]:.8f}")
    print("All R-003 checks passed.")


if __name__ == "__main__":
    exact_checks()
    realization_checks()
    example()
