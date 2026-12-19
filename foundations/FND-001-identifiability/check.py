#!/usr/bin/env python3
"""Finite examples of the FND-001 fibre and absolute-error bounds."""
from fractions import Fraction as F
from itertools import product


def fibres(systems, observe, target):
    result = {}
    for s in systems:
        result.setdefault(observe(s), set()).add(target(s))
    return result


def width(S):
    return max(S) - min(S)


def main():
    systems = [(0, 0), (0, 2), (1, 1), (1, 3)]
    O = lambda s: s[0]
    T = lambda s: s[1]
    old = fibres(systems, O, T)
    new = fibres(systems, lambda s: s, T)
    assert all(len(v) == 1 for v in new.values())
    for y, vals in old.items():
        midpoint = F(min(vals) + max(vals), 2)
        assert max(abs(t - midpoint) for t in vals) == F(width(vals), 2)
        for test in [F(i, 4) for i in range(-8, 21)]:
            assert max(abs(t - test) for t in vals) >= F(width(vals), 2)
    assert all(new[s] <= old[O(s)] for s in systems)

    # Intersect compatible systems, not just their target images.
    S = [("a", "x", 0), ("a", "y", 1), ("b", "x", 1)]
    A = fibres(S, lambda s: s[0], lambda s: s[2])
    B = fibres(S, lambda s: s[1], lambda s: s[2])
    AB = fibres(S, lambda s: s[:2], lambda s: s[2])
    assert AB[("a", "x")] < A["a"] & B["x"]

    # Normed real observation space, half-integer candidate data are sufficient
    # to attain every pair's midpoint for this finite integer example.
    for eps in [F(0), F(1, 2), F(1), F(3, 2)]:
        possible = [{T(s) for s in systems if abs(O(s) - z) <= eps}
                    for z in [F(i, 2) for i in range(-4, 7)]]
        noisy_width = max(width(vals) for vals in possible if vals)
        omega = max(abs(T(s) - T(t)) for s, t in product(systems, repeat=2)
                    if abs(O(s) - O(t)) <= 2 * eps)
        assert noisy_width == omega

    n = 12
    assert F(1 - F(2, n), 2) == F(5, 12)  # NR-001 two-example lower bound
    assert F(1 - F(1, n), 2) == F(11, 24) # NR-004 sharp one-price bound
    print("Exact finite-fibre, midpoint, refinement, and noisy-data checks passed.")


if __name__ == "__main__":
    main()
