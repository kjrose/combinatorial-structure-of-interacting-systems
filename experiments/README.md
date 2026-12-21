# Experiments and reproducibility

Keep executable counterexamples beside their research notes. Cross-cutting simulations, datasets and benchmarks belong here, with fixed parameters and environment documentation.

## Available checks

- [NR-001: AMI and cascade loss](../negative-results/NR-001-ami-and-cascade-loss/check.py) — Python 3, standard library only.
- [EXP-001: Domestic and total production depth in the Long-run WIOD national tables](EXP-001-lrwiod-national-depth/README.md) — Python 3 with numpy, pandas and matplotlib; needs `lr_wiod_niot_final.csv` from doi:10.34894/A7AXDN. Supports R-004, NR-002, NR-003 and NR-004.
- [EXP-002: Global production depth and where Canada's stages are located](EXP-002-lrwiod-global-depth/README.md) — Python 3 with numpy, pandas, pyarrow, matplotlib and python-calamine; needs the two LR-WIOD world-table workbooks from doi:10.34894/A7AXDN and EXP-001's output. Supports R-004.
- [EXP-003: The NR-001 and NR-002 measures on real input-output tables](EXP-003-information-indices-real-tables/README.md) — Python 3 with numpy, pandas and matplotlib; needs EXP-001's data and output and EXP-002's converted world table. Supports NR-001 and NR-002.
- [EXP-004: Does AMI predict next-year growth? Plus a PCA of the structural indices](EXP-004-ami-and-growth/README.md) — Python 3 with numpy, pandas, matplotlib, scipy and statsmodels; needs EXP-001, EXP-002's converted world tables and EXP-003. Supports NR-001, NR-002 and R-004.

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
