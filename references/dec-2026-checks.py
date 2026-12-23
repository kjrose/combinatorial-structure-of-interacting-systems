"""Finite checks for the December 2026 memorandum. Python 3, no input files."""
from fractions import Fraction as F
from math import isclose, log


def check(condition):
    if not condition:
        raise AssertionError("December audit witness failed")


def transpose(p):
    return list(zip(*p))


def margins(p):
    return list(map(sum, p)), list(map(sum, transpose(p)))


def kl(p, q):
    return sum(x * log(x / y) for a, b in zip(p, q)
               for x, y in zip(a, b) if x)


def ami(p):
    r, c = margins(p)
    check(sum(r) == 1 and min(map(min, p)) >= 0)
    return kl(p, [[a * b for b in c] for a in r])


def product(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in transpose(b)]
            for row in a]


def mat(values, scale):
    return [[F(x, scale) for x in row] for row in values]


def square(a):
    return [[x*x for x in row] for row in a]


def close(a, b):
    check(isclose(a, b, abs_tol=1e-12))


# All integer 2 by 2 couplings with margins (2,2), normalized by four.
p = [mat([[x, 2-x], [2-x, x]], 4) for x in range(3)]
for table, target in zip(p, (log(2), 0, log(2))):
    close(ami(table), target)
# Monitoring comparison on the full segment, affine gaps at both endpoints.
check(min(1 + a[0][0] - a[0][1] for a in p) == F(1, 2))

# Two sectors with two firms each. Every block has positive mass.
block = mat([[3, 1], [1, 3]], 8)
base = [[block[i//2][j//2] / 4 for j in range(4)] for i in range(4)]
close(ami(base), ami(block))
for k in range(-3, 4):
    alt = [row[:] for row in base]
    for i in range(2):
        for j in range(2):
            alt[i][j] += (-1)**(i+j) * F(k, 32)
    check(margins(alt) == margins(base))
    check(sum(sum(row[:2]) for row in alt[:2]) == block[0][0])
    close(ami(alt) - ami(base), kl(alt, base))
    check((ami(alt) > ami(base)) == (k != 0))

# Diamond. Two length-two walks, one innovation, no other lengths.
b = mat([[0, 1, 1, 0], [0, 0, 0, 1], [0, 0, 0, 1], [0, 0, 0, 0]], 2)
check(square(product(b, b))[0][3] == F(1, 4))
check(product(square(b), square(b))[0][3] == F(1, 8))
check(1 - F(1, 10)**2 == F(99, 100))
check(1 - F(1, 10) == F(9, 10))

# Nonnegative, unit-sum cost-share columns annihilate the aggregate residual.
for s in (mat([[1, 4], [2, 3], [7, 3]], 10),
          mat([[2, 8], [3, 1], [5, 1]], 10)):
    check(sum(row[0] for row in product(s, [[4], [6]])) == 10)

# The same one-period input vector with capacities (0,1).
check(min(0, 1) == 0 and F(0 + 1, 2) == F(1, 2))
# Next-period capacity response, observed current flows fixed.
for t in (0, 1):
    m = [[t, 1-t], [1-t, t]]
    check(product(m, [[1], [1]]) == [[1], [1]])
    check(product([[2, 1]], product(m, [[1], [0]])) == [[1+t]])

# Independent hidden circulant factor leaves the observed path law fixed.
a = mat([[3, 1], [1, 3]], 8)
for x, y in ((2, 2), (3, 1)):
    hidden = mat([[1, x, y], [y, 1, x], [x, y, 1]], 15)
    joint = [[a[i][j]*hidden[u][v] for j in range(2) for v in range(3)]
             for i in range(2) for u in range(3)]
    check(margins(joint)[0] == margins(joint)[1])
    for i in range(2):
        for j in range(2):
            check(sum(joint[3*i+u][3*j+v] for u in range(3)
                      for v in range(3)) == a[i][j])
    close(kl(joint, transpose(joint)), (x-y)/5 * log(x/y))

print("December audit: all finite witnesses passed")
