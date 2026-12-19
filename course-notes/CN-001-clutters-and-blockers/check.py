#!/usr/bin/env python3
"""Small exact checks for CN-001: definitions, blocker identities, examples."""
from itertools import combinations, product
from fractions import Fraction as F


def subsets(E):
    E = tuple(E)
    return [frozenset(A) for k in range(len(E) + 1) for A in combinations(E, k)]


def minimal(family):
    family = set(family)
    return frozenset(A for A in family if not any(B < A for B in family))


def blocker(C, E):
    return minimal(S for S in subsets(E) if all(S & A for A in C))


def deletion(C, i):
    return frozenset(A for A in C if i not in A)


def contraction(C, i):
    return minimal(A - {i} for A in C)


def clutch(*edges):
    return frozenset(frozenset(e) for e in edges)


def main():
    E = frozenset("abc")
    all_sets = subsets(E)
    for family_mask in range(1 << len(all_sets)):
        C = minimal(A for i, A in enumerate(all_sets) if family_mask & (1 << i))
        B = blocker(C, E)
        assert blocker(B, E) == C
        for S in all_sets:
            assert any(A <= S for A in C) == all(S & D for D in B)
        for i in E:
            E2 = E - {i}
            assert blocker(deletion(C, i), E2) == contraction(B, i)
            assert blocker(contraction(C, i), E2) == deletion(B, i)
        if C and frozenset() not in C:
            for scores in product(range(3), repeat=len(E)):
                w = dict(zip(sorted(E), scores))
                assert max(min(w[i] for i in A) for A in C) == min(
                    max(w[i] for i in D) for D in B)
    print("Exhaustive three-element blocker, minor and bottleneck identities passed.")
    C = clutch("ab", "bc", "de")
    E = frozenset("abcde")
    assert blocker(C, E) == clutch("bd", "be", "acd", "ace")
    p = F(1, 2)
    R = sum((p**len(S) * (1-p)**(len(E)-len(S))
             for S in subsets(E) if any(A <= S for A in C)), F(0))
    assert R == F(17, 32)
    C = clutch("ab", "bc")
    E = frozenset("abc")
    B = blocker(C, E)
    for S in subsets(E):
        assert int(max(min(int(i in S) for i in A) for A in C) >= 1) == int(
            min(sum(int(i in S) for i in D) for D in B) >= 1)
    print("Worked blocker, reliability and binary feasibility examples passed.")


if __name__ == "__main__":
    main()
