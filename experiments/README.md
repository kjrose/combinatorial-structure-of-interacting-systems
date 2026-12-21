# Experiments and reproducibility

Keep executable counterexamples beside their research notes. Cross-cutting simulations, datasets and benchmarks belong here, with fixed parameters and environment documentation.

## Available checks

- [NR-001: AMI and cascade loss](../negative-results/NR-001-ami-and-cascade-loss/check.py) — Python 3, standard library only.
- [EXP-001: Domestic and total production depth in the Long-run WIOD national tables](EXP-001-lrwiod-national-depth/README.md) — Python 3 with numpy, pandas and matplotlib; needs `lr_wiod_niot_final.csv` from doi:10.34894/A7AXDN. Supports R-004, NR-002, NR-003 and NR-004.

From the repository root:

```sh
python3 negative-results/NR-001-ami-and-cascade-loss/check.py
```

Expected output:

```text
pairs two-step return 1.0 loss fractions {0.16666666666666666}
ring two-step return 0.0 loss fractions {1.0}
```

Computations illustrate or verify the specified finite cases; they do not replace a proof for general system classes. Archive parameters, random seeds when relevant, dependencies, expected output, and any data provenance.
