# Experiments and reproducibility

Keep executable counterexamples beside their research notes. Cross-cutting simulations, datasets and benchmarks belong here, with fixed parameters and environment documentation.

## Available checks

- [NR-001: AMI and cascade loss](../negative-results/NR-001-ami-and-cascade-loss/check.py) — Python 3, standard library only.
- [EXP-001: Domestic and total production depth in the Long-run WIOD national tables](EXP-001-lrwiod-national-depth/README.md) — Python 3 with numpy, pandas and matplotlib; needs `lr_wiod_niot_final.csv` from doi:10.34894/A7AXDN. Supports R-004, NR-002, NR-003 and NR-004.
- [EXP-002: Global production depth and where Canada's stages are located](EXP-002-lrwiod-global-depth/README.md) — Python 3 with numpy, pandas, pyarrow, matplotlib and python-calamine; needs the two LR-WIOD world-table workbooks from doi:10.34894/A7AXDN and EXP-001's output. Supports R-004.
- [EXP-003: The NR-001 and NR-002 measures on real input-output tables](EXP-003-information-indices-real-tables/README.md) — Python 3 with numpy, pandas and matplotlib; needs EXP-001's data and output and EXP-002's converted world table. Supports NR-001 and NR-002.
- [EXP-004: Does AMI predict next-year growth? Plus a PCA of the structural indices](EXP-004-ami-and-growth/README.md) — Python 3 with numpy, pandas, matplotlib, scipy and statsmodels; needs EXP-001, EXP-002's converted world tables and EXP-003. Supports NR-001, NR-002 and R-004.
- [EXP-005: Pre-registered replication of the two structural growth signals on WIOD 2016](EXP-005-structural-growth-replication/README.md) — **both primary hypotheses failed to replicate** (H1 β +0.90, CI −1.10 to 2.91; H2 reversed, β −0.12). Protocol committed before the data were downloaded. Needs WIOD 2016 NIOTs and Socio-Economic Accounts (doi:10.34894/PJ2M1C). Bears on EXP-004, NR-001, NR-002.
- [EXP-006: What the two-step return probability is made of](EXP-006-return-probability-decomposition/README.md) — exact split R2 = self-supply + reciprocal + boundary-mediated; 69% of R2 is boundary-mediated (a margin statistic, not a production cycle); reciprocity identity and the NR-001 q² construction; the fitted coarse quotient's return can fall under aggregation, while the return to the same block in the original walk cannot (they agree under lumpability; CN-004). Component–growth associations did not replicate. Supports NR-001.
- [EXP-007: Irreversibility and hierarchy of input-output flows](EXP-007-irreversibility-and-hierarchy/README.md) — symmetrised irreversibility (monotone under aggregation; 95% explained by existing indices); internal Hodge gradient share (a new dimension); balanced augmented tables have no gradient part. No growth signal. Supports NR-002, NR-004.
- [EXP-008: Structural change and predictive information](EXP-008-structural-change-and-predictive-information/README.md) — 70 of 283 benchmark tables are signed and are now excluded; annual routing persistence (1 − routing error / AMI) median 0.9965; median JS about three times higher across source changes; Canada 1990–95 is the largest valid source-change jump but confounded with the source change.
- [EXP-009: Do new cross-border input links form next to existing ones?](EXP-009-adjacent-possible-links/README.md) — raw rates 20–25× higher with two-step paths; almost no out-of-sample gain beyond current link strength. Not a test of the adjacent possible in Kauffman's sense.
- [EXP-010: Origin clutters on the world table](EXP-010-origin-clutters/README.md) — an explicit NR-004 clutter model with exact reliability under independent country failures (corrected from a product formula); near-degenerate at sector resolution, where reliability ≈ 1 − q; Canada's US single-origin share depends on thresholds. Supports NR-004.
- [EXP-011: How much of measured structural change is relative prices?](EXP-011-price-versus-volume/README.md) — price and volume components of change are of similar size for global depth, foreign stage share and R2 (component-variance ratio 0.44–0.50; covariance reported, no unique variance share); AMI and α are mostly volume; Canada 1990–95 is volume-driven.
- [EXP-012: Why did the world table's relative ascendency fall?](EXP-012-world-despecialisation/README.md) — the fall is a relative-price effect (in volume terms α rose); its cause differs by resolution (margins at 23 sectors, mostly routing at 598 nodes over the full period). Supports NR-002.
- [EXP-017: Data-validity and sensitivity audit of signed flow tables](EXP-017-data-validity-audit/README.md) — protocol committed before results; 222 of 900 national augmented tables (70 of 283 benchmarks) are valid economic tables but not probability distributions; descriptive and mathematical results mostly survive; the EXP-004 discovery associations shrink to +0.06 and +0.19 (n.s.) on eligible tables and no exploratory regression survives BH — a composition effect, not a measurement effect. EXP-005's verdicts are unchanged.

EXP-005 to EXP-012 share the dependencies of EXP-004 (Python 3.13; numpy, pandas, statsmodels, scipy, matplotlib, pyarrow, python-calamine) and import functions from EXP-001, EXP-003 and EXP-004. Each folder has a `test_*.py` that runs without data for its mathematical checks; output checks run when `out/` is present. Results from EXP-006 to EXP-012 are exploratory unless a README says otherwise; only EXP-005 is a pre-registered test.

See [ROADMAP-PROPOSAL-2026-12.md](ROADMAP-PROPOSAL-2026-12.md) for proposed additions to the research roadmap from these experiments.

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
