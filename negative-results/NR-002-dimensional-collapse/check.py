"""Numerical and exact checks for the witness in NR-002 (Python 3)."""
from fractions import Fraction
from math import exp, log, isclose

F1 = [
    [3, 3, 1, 1],
    [3, 3, 1, 1],
    [1, 1, 3, 3],
    [1, 1, 3, 3],
]
F2 = [
    [3, 3, 1, 1],
    [1, 3, 3, 1],
    [1, 1, 3, 3],
    [3, 1, 1, 3],
]


def entropy(probs):
    return -sum(p * log(p) for p in probs if p > 0)


def measures(F):
    """Here margins are uniform, hence I_max = log(number of units)."""
    T = sum(map(sum, F))
    P = [[x / T for x in row] for row in F]
    r = list(map(sum, P))
    c = list(map(sum, zip(*P)))
    assert all(isclose(x, 1 / len(F)) for x in r + c)
    H = entropy(p for row in P for p in row)
    I = sum(p * log(p / (r[i] * c[j]))
            for i, row in enumerate(P) for j, p in enumerate(row) if p)
    S = entropy(r) + entropy(c)
    assert isclose(I, S - H)
    A, C = T * I, T * H
    overhead = C - A
    alpha = A / C
    assert isclose(A + C, T * S)
    assert isclose(overhead, T * S - 2 * A)
    return {
        "T": T, "H": H, "I": I, "A": A, "C": C,
        "overhead": overhead, "specific overhead": overhead / T,
        "relative ascendency": alpha, "relative overhead": overhead / C,
        "robustness": -alpha * log(alpha) if alpha > 0 else 0,
        "eta": I / log(len(F)),
        "effective flows": exp(H), "effective nodes": exp((H + I) / 2),
        "effective link density": exp((H - I) / 2),
        "effective roles": exp(I),
    }


def rank(F):
    """Exact Gaussian elimination over Q."""
    a = [[Fraction(x) for x in row] for row in F]
    m, n = len(a), len(a[0])
    p = 0
    for j in range(n):
        pivot = next((i for i in range(p, m) if a[i][j]), None)
        if pivot is None:
            continue
        a[p], a[pivot] = a[pivot], a[p]
        for i in range(p + 1, m):
            k = a[i][j] / a[p][j]
            a[i] = [x - k * y for x, y in zip(a[i], a[p])]
        p += 1
        if p == m:
            break
    return p


def strong_components(F):
    """Connected components of the bipartite graph of exactly weight-3 links."""
    m, n = len(F), len(F[0])
    edges = [set() for _ in range(m + n)]
    for i, row in enumerate(F):
        for j, w in enumerate(row):
            if w == 3:
                edges[i].add(m + j)
                edges[m + j].add(i)
    unseen = set(range(m + n))
    sizes = []
    while unseen:
        todo = [unseen.pop()]
        size = 0
        while todo:
            v = todo.pop()
            size += 1
            neighbours = edges[v] & unseen
            unseen.difference_update(neighbours)
            todo.extend(neighbours)
        sizes.append(size)
    return sorted(sizes)


def main():
    assert sorted(x for row in F1 for x in row) == sorted(
        x for row in F2 for x in row)
    a, b = measures(F1), measures(F2)
    assert all(isclose(a[k], b[k], rel_tol=1e-12, abs_tol=1e-12) for k in a)
    assert isclose(a["H"], log(32) - 0.75 * log(3))
    assert isclose(a["I"], 0.75 * log(3) - log(2))
    assert (rank(F1), rank(F2)) == (2, 3)
    assert (strong_components(F1), strong_components(F2)) == ([4, 4], [8])
    print("Identical whole-table measures")
    for k, v in a.items():
        print(f"  {k:24s} {v:.9f}")
    print("Ranks:", rank(F1), rank(F2))
    print("Strong bipartite component sizes:", strong_components(F1),
          strong_components(F2))
    print("All checks passed.")


if __name__ == "__main__":
    main()
