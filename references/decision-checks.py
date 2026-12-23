"""[V] Exact finite comparison for the 2024-26 review. Python 3.9+, stdlib.
A bit mask denotes survivors. A predicate is its tuple of eight labels.
All tests have unit cost. Ties count as success. No fitted probabilities.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product

ALL = 7
SETS = range(8)
ACTIONS = (1, 2, 4)
TESTS = tuple(range(1, ALL))
LAWS = {"iid": tuple(SETS), "AB": (3, 4), "BC": (6, 1)}  # equiprobable survivors


def systems(target):
    # R-005, unit prices and capacities, full output 3. Endpoints are known.
    for bits in product((0, 1), repeat=6):
        v = (0,) + bits + (1,)
        if any(v[s] and bin(s).count("1") < target for s in SETS):
            continue
        if all(v[s] <= v[s | a] for s in SETS for a in ACTIONS):
            yield v


def values(v, law):
    states = LAWS[law]
    return tuple(F(sum(v[s | a] for s in states), len(states)) for a in ACTIONS)


def analyse(fibre, laws):
    # If the law is unknown, a viability query cannot reveal which law applies.
    payoff = {v: [values(v, k) for k in laws] for v in fibre}

    @lru_cache(None)
    def regret(rows):
        return min(max(max(u) - u[i] for v in rows for u in payoff[v])
                   for i in range(3))

    def split(rows, qs):
        groups = {}
        for v in rows:
            groups.setdefault(tuple(v[q] for q in qs), []).append(v)
        return [tuple(g) for g in groups.values()]

    def costs(tol):
        def done(rows):
            return len(rows) == 1 if tol is None else regret(rows) <= tol

        @lru_cache(None)
        def adaptive(rows):
            if done(rows):
                return 0
            branches = (split(rows, (q,)) for q in TESTS)
            return min((1 + max(map(adaptive, b)) for b in branches if len(b) > 1),
                       default=float("inf"))

        def fixed():
            for k in range(7):
                for qs in combinations(TESTS, k):
                    if all(done(g) for g in split(fibre, qs)):
                        return k
            return float("inf")

        return adaptive(fibre), fixed()

    u1 = [u[0] for v in fibre for u in payoff[v]]
    return (len(fibre), max(u1) - min(u1), regret(fibre),
            costs(0), costs(F(1, 4)), costs(None))


def cut_bound(target, observed, law, a, b):
    """Maximum advantage of b over a. Use integer capacities in count units."""
    states = LAWS[law]
    c = [sum(int(s | b == t) - int(s | a == t) for s in states) for t in SETS]
    pos = {ALL} | {s for s, y in observed.items() if y}
    neg = {s for s in SETS if bin(s).count("1") < target}
    neg.update(s for s, y in observed.items() if not y)
    src, sink = 8, 9
    graph = [[0] * 10 for _ in range(10)]
    big = 1 + sum(map(abs, c))
    for t in SETS:
        graph[src][t] = max(0, c[t]) + big * (t in pos)
        graph[t][sink] = max(0, -c[t]) + big * (t in neg)
        for bit in ACTIONS:
            if not t & bit:
                graph[t][t | bit] = big
    # Augment along shortest residual paths until no source-sink path remains.
    flow = 0
    while True:
        pred, queue = {src: None}, [src]
        for u in queue:
            for v, cap in enumerate(graph[u]):
                if cap > 0 and v not in pred:
                    pred[v] = u
                    queue.append(v)
        if sink not in pred:
            break
        v, path = sink, []
        while v != src:
            path.append((pred[v], v))
            v = pred[v]
        amount = min(graph[u][v] for u, v in path)
        for u, v in path:
            graph[u][v] -= amount
            graph[v][u] += amount
        flow += amount
    if flow >= big:
        raise ValueError("Inconsistent observations")
    return F(sum(max(0, x) for x in c) - flow, len(states))


def check_cuts():
    count = 0
    for target in (1, 2):
        base = tuple(systems(target))
        for bits in product((None, 0, 1), repeat=6):
            obs = {q: y for q, y in zip(TESTS, bits) if y is not None}
            rows = [v for v in base if all(v[s] == y for s, y in obs.items())]
            if not rows:
                try:
                    cut_bound(target, obs, "iid", 1, 2)
                except ValueError:
                    continue
                raise AssertionError(obs)
            for law in LAWS:
                us = [values(v, law) for v in rows]
                for i, a in enumerate(ACTIONS):
                    for j, b in enumerate(ACTIONS):
                        if i != j:
                            exact = max(u[j] - u[i] for u in us)
                            assert cut_bound(target, obs, law, a, b) == exact
                            count += 1
    print("Ordered comparisons checked against min-cut:", count)


def checks():
    rows = tuple(systems(1))
    # Pairwise overlap of optimal actions need not imply common optimality.
    triangle = [tuple(int(s & e == e) for s in SETS) for e in (3, 5, 6)]
    opt = lambda u: {a for a, x in zip(ACTIONS, u) if x == max(u)}
    sets = [opt(values(v, "iid")) for v in triangle]
    assert all(s & t for s, t in combinations(sets, 2)) and not set.intersection(*sets)
    # Both endpoint predicates give ties. An interior completion can reverse a choice.
    assert all(len(opt(values(v, "iid"))) == 3 for v in (min(rows), max(rows)))
    assert 1 not in opt(values(triangle[2], "iid"))
    # Two common-shock laws have identical marginals and disjoint best actions.
    assert values(min(rows), "AB") == (0, 0, F(1, 2))
    assert values(min(rows), "BC") == (F(1, 2), 0, 0)
    assert analyse((min(rows),), ("AB", "BC"))[2:4] == (F(1, 2), (float("inf"),)*2)
    # Every nonempty transcript cell has a common optimum after these fixed tests.
    for law, qs in [("iid", (1, 2, 5, 6)), ("AB", (3, 5))]:
        groups = {}
        for v in rows:
            groups.setdefault(tuple(v[q] for q in qs), set(ACTIONS)).intersection_update(
                opt(values(v, law)))
        assert all(groups.values()), law


def main():
    checks()
    check_cuts()
    # (number of models, width for A, pure minimax regret, depths at 0, 1/4, full)
    expected = {
        (1, "iid"): [(18, "3/4", "1/2", 4, 2, 6), (13, "1/2", "1/2", 3, 1, 5),
                     (3, "0", "0", 0, 0, 2)],
        (1, "AB"): [(18, "1", "1/2", 2, 2, 6), (13, "1/2", "1/2", 1, 1, 5),
                    (3, "0", "0", 0, 0, 2)],
        (2, "iid"): [(8, "1/2", "1/4", 2, 0, 3), (4, "1/4", "1/4", 1, 0, 2),
                     (2, "0", "0", 0, 0, 1)],
        (2, "AB"): [(8, "1", "1/2", 2, 2, 3), (4, "1/2", "1/2", 1, 1, 2),
                    (2, "0", "0", 0, 0, 1)],
    }
    for (t, law), cases in expected.items():
        for observed, expected_row in zip(({}, {3: 1}, {3: 1, 5: 0}), cases):
            rows = tuple(v for v in systems(t) if all(v[s] == y for s, y in observed.items()))
            n, w, r, *depths = expected_row
            result = analyse(rows, (law,))
            assert result == (n, F(w), F(r), *((d, d) for d in depths)), result
            print(t, law, observed, *expected_row)
    print("All finite decision checks passed.")


if __name__ == "__main__":
    main()
