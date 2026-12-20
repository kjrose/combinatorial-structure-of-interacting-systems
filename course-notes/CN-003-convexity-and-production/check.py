"""Exact small examples for R-005 and CN-003. Python 3, standard library."""
from fractions import Fraction as Q
from itertools import combinations


def solve(rows):
    a = [list(map(Q, row)) for row in rows]
    for i in range(len(a)):
        pivot = next((j for j in range(i, len(a)) if a[j][i]), None)
        if pivot is None:
            return None
        a[i], a[pivot] = a[pivot], a[i]
        a[i] = [v / a[i][i] for v in a[i]]
        for j in range(len(a)):
            if j != i:
                a[j] = [x - a[j][i]*y for x, y in zip(a[j], a[i])]
    return tuple(row[-1] for row in a)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def packing(cols, b, z):
    n = len(cols)
    rows = [(*row, cap) for row, cap in zip(zip(*cols), z)]
    rows += [tuple(-int(i == j) for j in range(n)) + (0,) for i in range(n)]
    vertices = (solve(active) for active in combinations(rows, n))
    return max(dot(b, x) for x in vertices if x is not None
               and all(dot(row[:-1], x) <= row[-1] for row in rows))


pairs = [(1,1,0), (1,0,1), (0,1,1)]
full = (1,1,1)
for mask in range(8):
    z = tuple((mask >> i) & 1 for i in range(3))
    value = packing(pairs, [100]*3, z)
    assert value == [0,0,100,150][sum(z)]
    assert packing(pairs+[full], [100]*3+[150], z) == value
    print(z, value)
assert packing(pairs, [100]*3, full) == dot((50,50,50), full)
for prices, expected in [((1,1,1), True), ((1,1,2), False)]:
    q = [Q(150*p, sum(prices)) for p in prices]
    assert all(dot(q, a) >= 100 for a in pairs) == expected
    print("Price support", prices, [str(dot(q,a)) for a in pairs])
assert packing([(2,1),(1,2)], [3,3], (3,3)) == 6
assert packing([(2,1),(1,2)], [3,3], (3,0)) == 0
print("All exact checks passed.")
