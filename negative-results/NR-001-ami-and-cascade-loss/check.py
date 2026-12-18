"""NR-001: verify the twelve-unit permutation counterexample (Python 3)."""
from math import isclose, log

n = 12
for name, successor in [
    ("pairs", [i ^ 1 for i in range(n)]),
    ("ring", [(i + 1) % n for i in range(n)]),
]:
    endpoint = list(range(n))
    for k in range(1, n + 1):
        endpoint = [successor[j] for j in endpoint]
        assert sorted(endpoint) == list(range(n))
        ami = sum(log(n / endpoint.count(j)) / n for j in endpoint)
        assert isclose(ami, log(n))
        if k == 2:
            returns = sum(i == j for i, j in enumerate(endpoint)) / n
    losses = set()
    for start in range(n):
        failed = {start}
        while True:
            expanded = failed | {successor[i] for i in failed}
            if expanded == failed:
                break
            failed = expanded
        losses.add(len(failed) / n)
    expected = (1.0, 2 / n) if name == "pairs" else (0.0, 1.0)
    assert isclose(returns, expected[0])
    assert losses == {expected[1]}
    print(name, "two-step return", returns, "loss fractions", losses)
