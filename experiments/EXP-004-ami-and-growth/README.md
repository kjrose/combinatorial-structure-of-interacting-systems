# EXP-004 — Does AMI predict next-year growth? Plus a PCA of the structural indices

Experiment following [EXP-003](../EXP-003-information-indices-real-tables/README.md). Working draft, 21 December 2026.

**Later data-validity audit ([EXP-017](../EXP-017-data-validity-audit/README.md)).** These are the historical discovery results (version A). Restricting the same pipeline to finite nonnegative augmented tables with positive total yields 193 country-years from 19 countries. H1 (return → three-year growth) falls from +0.825 (wild p 0.008) to +0.063 (p 0.768); H2 (AMI change → next-year growth) falls from +0.445 (p 0.028) to +0.192 (p 0.307). Both are **qualified**, not established effects; no regression survives BH (minimum q 0.509), so the historical four-survivor claim is withdrawn. The specific zero-clipping repair nearly reproduces A. Common-scale coefficients also attenuate. The eligible-sample AMI-level permutation p=0.001 is not a finding (designated wild p=0.317). EXP-005's pre-registered failed replication is unchanged. Read the audit before using any historical discovery claim below; its post-review raw-data recheck remains pending.

## Question

The author recalls a correlation, suggestive but not conclusive, between AMI and the following year's change in GDP in the original mesoeconomic work. With 25 countries and 36 years now available, this experiment asks whether any such signal exists, and whether it survives the corrections a panel of this kind needs: shared time trends, country differences, clustered errors and multiple testing. It also runs a principal component analysis of the structural indices from EXP-001 and EXP-003.

## Data

- **Growth:** real value-added growth by country and year, computed from the Long-run WIOD world tables as value added at previous-year prices over the previous year's value added at current prices (`out/real_va_growth.csv`). The series reproduces known recessions (US and Canada 1982 and 1991, Mexico 1983 and 1995, Japan 1974).
- **Structure:** EXP-003's indices (balanced, boundary-augmented domestic table) and EXP-001's depth measures, **benchmark years only**. Interpolated years would add fake, smoothly trending observations.
- **Sample:** 258 country-years (24 countries, 1965–1999) with next-year growth; 210 with a three-year-ahead average.

## Design

**Primary test, declared before estimation:** next-year real growth (percentage points) on standardised AMI, with country and year fixed effects. Country effects remove permanent differences between economies; year effects remove the world business cycle and shared trends. Inference by wild cluster bootstrap over countries (9,999 draws) and by permuting AMI within each country.

**Exploratory family:** 12 predictors (AMI on two conventions, relative ascendency, change in AMI per year, mean depth, domestic stage share, domestic depth spread, two-step return probability, PC1–PC4) × 2 horizons (next year; mean of next three years) × 3 fixed-effect choices (none; country; country and year) = 72 regressions, cluster-robust by country, with Benjamini–Hochberg q-values over all 72. Hits with q < 0.05 are re-tested with the wild bootstrap, within-country permutation, a control for current growth, leave-one-country-out estimates and a split at 1982.

## Results

![AMI and growth](out/fig6_ami_and_growth.png)

### Primary test: null

| | Estimate |
|---|---|
| Effect of 1 s.d. of AMI on next-year growth | +0.22 pp |
| Cluster-robust 95% interval | −0.74 to +1.17 pp |
| Wild cluster bootstrap p | 0.64 |
| Within-country permutation p | 0.36 |

The data rule out an effect larger than about 1.2 percentage points per standard deviation of AMI, but cannot distinguish a small effect from none.

### Where the remembered signal comes from

Without fixed effects, AMI does go with next-year growth: +1.0 pp per s.d. (cluster p = 0.055). That is "a signal, but not conclusive", as recalled. Its source is entirely **between countries**: mean AMI and mean growth across the 24 countries have Spearman 0.51, because the fast-growing, catching-up economies (Korea, Taiwan, China, India, Mexico, Ireland) have the most specialised flows. With country effects the estimate falls to +0.24 (p = 0.41), and with country and year effects to +0.22 (p = 0.66). AMI is a marker of a country's development stage, not a leading indicator of its next year.

### Exploratory signals

16 of 72 exploratory regressions have p < 0.05, against about 3.6 expected by chance. The tests share data and are highly correlated, so this count overstates the evidence; the BH q-values account for multiplicity. Four regressions have q < 0.05 (all q = 0.044), and they reduce to two signals:

| Predictor | Outcome | Effect (pp per s.d.) | Wild bootstrap p | Permutation p | With current growth control | Leave-one-country-out range | 1965–82 / 1983–99 |
|---|---|---:|---:|---:|---:|---|---|
| Change in AMI per year | Next-year growth | +0.45 | 0.028 | 0.026 | +0.45 (p < 0.001) | +0.24 to +0.51 | −0.40 / +0.56 |
| Two-step return probability | Mean growth, next 3 years | +0.83 | 0.008 | 0.004 | +0.82 (p < 0.001) | +0.71 to +1.01 | +1.14 / +0.77 |
| PC4 (dominated by the return probability) | Mean growth, next 3 years | −1.00 | 0.040 | < 0.001 | −0.99 (p = 0.001) | −1.34 to −0.86 | −0.94 / −1.08 |

- **The change in AMI** is the closest match to the recollection: a rise in AMI this year goes with faster growth next year, within countries and net of world-wide years. It survives bootstrap, permutation, a control for current growth, and removal of any single country. But its sign flips between periods (negative before 1983, positive after), and per-country year-on-year correlations disagree in sign (China +0.41, Japan −0.33, US −0.16). Treat it as fragile.
- **The two-step return probability** (the chance that a unit of flow returns to the industry it left after two transactions, NR-001's identity-preserving statistic) is the more robust signal: it predicts the next three years' growth with the same sign and similar size in both periods and in every leave-one-country-out fit. It is only modestly related to AMI (Spearman 0.24) and to self-supply (0.43). What it captures economically is not yet understood.

Neither is established. Both were found by searching 72 specifications on one database and need confirmation on data they were not found in.

### Per-country tests

For the eight countries with at least ten benchmark years, no correlation between AMI and next-year growth, in levels or year-on-year changes, survives BH correction (smallest q = 0.32; `out/per_country.csv`). Canada's level correlation is negative (Spearman −0.56, p = 0.09, 10 years).

### PCA of 14 structural indices

Across 283 benchmark tables (`out/pca_loadings.csv`), the first four components explain 48%, 20%, 18% and 6% of variance; four reach 90% (participation ratio 3.3). Within countries, two components carry 76%.

| Component | Share | Main loadings | Reading |
|---|---:|---|---|
| PC1 | 48% | Margin entropy S −0.93, spectral radius −0.89, joint entropy −0.83, domestic depth spread −0.82, second eigenvalue +0.82 | Overall density of interindustry linkage |
| PC2 | 20% | Mean depth +0.69, incoherence +0.64 against relative ascendency −0.64, domestic stage share −0.51, AMI −0.46 | Long chains versus specialised flows |
| PC3 | 18% | Depth spread +0.64, internal AMI +0.60, relative ascendency +0.57 against domestic stage share −0.68 | Specialisation versus domestic location of stages |
| PC4 | 6% | Two-step return −0.63 | Return probability, nearly on its own |

So the structural indices span about three to four dimensions: how dense the linkage is, how long the chains are relative to how specialised the flows are, and where the stages sit. AMI does not have a dimension of its own; it loads on all of the first three.

## Interpretation

- The original AMI–growth correlation was most likely real and between countries: economies with more specialised flows grew faster in this period because they were the catching-up economies. It does not show AMI anticipating growth within an economy.
- Two candidate within-country signals survive multiple-testing correction on this database: the change in AMI (fragile) and the two-step return probability (more stable). They are hypotheses, not findings.
- The proper next step is a replication on held-out data with the hypotheses fixed in advance: the WIOD 2016 release (2000–2014, 43 countries, 56 sectors) or the OECD ICIO tables (1995 onward) were not used here. Declared predictions: (a) a rise in AMI goes with faster next-year growth within countries; (b) a higher two-step return probability goes with faster three-year growth within countries. Both with country and year effects, wild cluster bootstrap.

## Limits

- Benchmark years only; benchmark spacing varies by country (annual for the US, Netherlands, Japan and China; about five years for most others), so "change in AMI per year" mixes annual and five-year changes. Restricting to consecutive-year pairs gives a similar estimate (+0.46, t = 2.4, 195 observations).
- 24 clusters is few for cluster-robust inference; the wild bootstrap is used for that reason.
- Real growth is the database's own deflation; value added at basic prices, not GDP at market prices.
- No causal interpretation is possible in either direction.

## Reproduction

After EXP-001, EXP-002 (both world tables converted to Parquet) and EXP-003 have been run, from this folder:

```sh
pip install statsmodels scipy
python3 exp004.py path/to/wiot_cur.parquet path/to/wiot_pyp.parquet out
python3 figures004.py out
```

The random seed is fixed (20261221). Runtime is about two minutes, mostly bootstrap and permutation draws. `exp004.py` reproduces `out/exp004_log.txt`.
