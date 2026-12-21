# EXP-001 — Domestic and total production depth in the Long-run WIOD national tables

Experiment for [R-004](../../results/R-004-dual-trophic-structure/README.md), with real-data companions to [NR-002](../../negative-results/NR-002-dimensional-collapse/README.md), [NR-003](../../negative-results/NR-003-classification-dependence/README.md) and [NR-004](../../negative-results/NR-004-production-flexibility/README.md). Working draft, 20 December 2026. Descriptive only: nothing here identifies a causal effect of the Canada–US FTA or NAFTA.

## Question

R-004 recalls that Canadian trophic structure collapsed around trade liberalisation. Four readings of "collapse" make different predictions (mean depth falls; depth compresses; domestic relationships disappear; stages are displaced abroad). National tables that report imports can separate the last of these from the others: displacement lowers **domestic** depth while leaving **total** depth (all suppliers, any origin) unchanged or higher.

## Data

Woltjer, P., Gouma, R. and Timmer, M. P. (2021), *Long-run World Input-Output Database: Version 1.1 Sources and Methods*, GGDC Research Memorandum 190. Dataset doi:[10.34894/A7AXDN](https://doi.org/10.34894/A7AXDN), file `lr_wiod_niot_final.csv` (40.1 MB, CC BY 4.0). 25 countries, 1965–2000, 23 ISIC Rev. 3 sectors, current prices. The data file is not stored in this repository; download it from the DOI.

**Provenance matters more than anything else in this file.** Every cell carries a source label. For Canada the inter-industry coefficients are benchmarked only in **1971, 1976, 1981, 1986, 1990 (OECD-based) and 1995–2000 (WIOD 2013-based)**; all other years are interpolated or extrapolated between benchmarks, scaled to national-accounts totals. Mexico is benchmarked in 1970, 1975, 1980 and 1995–2000. The United States is benchmarked every year. Consequently:

- Year-to-year movement between Canadian benchmarks is an artefact of interpolation and must not be read as structural change. Only benchmark years are used below (283 of 900 country-years).
- The FTA (1989) falls between the 1986 and 1990 benchmarks. NAFTA (1994) falls between 1990 and 1995, **and the source changes at 1995**. A source switch coinciding with the treaty is the central threat to interpretation, so experiment E1 tests it directly.

## Definitions

Rows 1–23 of a national table are total use by product (domestic plus imported); imports are a negative final-demand column. With input coefficients `A = Z / x`:

- `T = (I − Aᵀ)⁻¹ 1`: embodied stages using all suppliers (Fally's index; R-004's trophic vector).
- `T_d = (I − A_dᵀ)⁻¹ 1`: domestic stages, with `a^d_ij = (1 − m_i) a_ij` and import share `m_i = M_i / (intermediate use_i + domestic final use_i)`. **Import proportionality is an imputation**, not an observation; the bilateral world tables can replace it (follow-up EXP-002).
- Domestic share of stages: `Σ x_j (T_d,j − 1) / Σ x_j (T_j − 1)`.
- `U = L1` (R-004's anti-trophic candidate), `Up = (Lx)/x` (Ghosh upstreamness), AMI and development capacity of the domestic flow table (industries, imports and value added as sources; industries and final use as destinations), x-weighted means and standard deviations.

Identities checked on all 900 tables (maximum relative error below 10⁻¹⁵): `f_netᵀ T = Σx`, `Σ T = Σ U`, and the output-weighted mean of `T` equals the output-weighted mean of `Up` (both equal `1ᵀ L x / Σx`).

## Results

### E1. The 1995 source switch is not a generic artefact, but Canada is an outlier across it

Per-year change from each country's last pre-1995 benchmark to 1995 (`out/E1_source_switch.csv`, `out/fig1_source_switch_placebo.png`):

| | Domestic share of stages, pp/yr | Import share of intermediates, pp/yr |
|---|---:|---:|
| Canada (1990→1995) | −2.11 | +1.19 |
| Mexico (1980→1995) | −1.01 | +0.42 |
| Median of 12 other countries | +0.04 | −0.15 |
| Range of the 6 other OECD-to-WIOD switches (AUS, DEU, DNK, FRA, GBR, ITA) | −0.71 to +0.78 | −0.28 to +0.56 |

Canada's fall in domestic stage share across the switch is the largest of the 14 countries with a pre-1995 benchmark. Other countries that changed from OECD-based to WIOD-based tables show no systematic shift, so a mechanical source effect common to all countries is unlikely. A Canada-specific difference between the two sources cannot be ruled out with this file.

### E2. Canada 1990–1995: domestic depth fell through sourcing, not technology

Change in output-weighted domestic depth `T_d`, split into technology (ΔA) and sourcing (Δm), averaged over both orderings (`out/E2_decomposition.csv`):

| Country | Period | ΔT_d | Technology | Sourcing |
|---|---|---:|---:|---:|
| CAN | 1981–1986 | −0.014 | −0.010 | −0.004 |
| CAN | 1986–1990 | +0.002 | +0.008 | −0.006 |
| CAN | 1990–1995 | −0.039 | +0.007 | −0.046 |
| CAN | 1995–2000 | +0.031 | +0.051 | −0.020 |
| USA | 1990–1995 | −0.007 | +0.008 | −0.015 |

Over 1990–1995 Canadian total depth `T` rose (1.829 → 1.902) while domestic depth fell (1.615 → 1.574): the displacement pattern (D4 in the memo's taxonomy), not collapse. Sector detail (`out/fig2_canada_import_shares.png`): import shares of domestic use rose 10 to 16 points in chemicals, machinery, textiles, metals, electrical goods, rubber and plastics, and non-metallic minerals, but **did not move in transport equipment** (71% in both years). Autos and parts had duty-free Canada–US trade under the 1965 Auto Pact, so this is the placebo R-004's replication plan anticipates. The 1986–1990 window, which contains the FTA's first two years, shows only a small sourcing effect.

The sign survives counting international margins as imports (domestic stage share 0.731 → 0.621 instead of 0.742 → 0.637).

### E3. Classification dependence on real data (NR-003)

Median over benchmark country-years, aggregating 23 sectors to 12, 6 and 3 (`out/E3_classification.csv`):

| Sectors | GO/VA | x-mean T | x-sd T | mean U | AMI |
|---:|---:|---:|---:|---:|---:|
| 23 | 2.061 | 2.098 | 0.406 | 2.211 | 0.521 |
| 12 | 2.061 | 2.103 | 0.389 | 2.161 | 0.426 |
| 6 | 2.061 | 2.095 | 0.377 | 2.034 | 0.317 |
| 3 | 2.061 | 2.095 | 0.348 | 2.064 | 0.283 |

Gross output over value added is exactly invariant, as proved. Output-weighted mean depth moves by under 0.5%. AMI falls by 44% from 23 to 3 sectors and depth dispersion by 16%. NR-003's effect is large for AMI on real tables, and modest for depth.

### E4. Dimensional structure across 283 benchmark tables (NR-002)

Eight structural measures (GO/VA, x-sd of T and T_d, domestic stage share, ρ(A), trophic incoherence, AMI, ascendency ratio) have an effective dimension (participation ratio) of **2.8**; the first three principal components explain 49%, 29% and 16% of variance (`out/E4_correlations.csv`). Trophic incoherence is almost a function of mean depth (Spearman 0.95 with GO/VA; R² = 0.93 on AMI, GO/VA and ascendency ratio). Domestic stage share and domestic depth dispersion are not (R² = 0.38 and 0.53): **the location of stages is a genuinely separate coordinate**, while incoherence adds little in practice.

### E5. How wide the NR-004 interval is in real tables

Losing a sector's largest single intermediate supplier, with surviving capacities fixed, has identified loss interval `[a_max, 1]` under NR-004's single-observation model. Across 6,509 sector-tables the lower endpoint has quantiles 0.08 / 0.18 / 0.34 (10th / 50th / 90th percentile); for 72% of sectors it is below 0.25. Realised tables leave most of the unit interval unidentified. Aggregated sectors understate the problem, because each aggregated "supplier" bundles many establishments.

## Limits

- Current prices only; relative price changes move depth with physical technology fixed. The world tables in previous-year prices are the next check.
- Domestic coefficients rest on import proportionality. EXP-002 should repeat E1–E2 with the bilateral world tables, which also give Canada's US-origin share and global depth.
- 23 sectors; Statistics Canada's Link-1961 annual tables are needed for finer detail and for real (non-interpolated) annual Canadian structure across 1986–1995.
- One cross-country comparison is not inference. The memo's tariff-cut design (H1, H5) remains the route to any causal claim.

## Reproduction

Python 3 with numpy, pandas and matplotlib. From this folder, with the data file downloaded:

```sh
python3 depth.py path/to/lr_wiod_niot_final.csv out
python3 experiments.py path/to/lr_wiod_niot_final.csv out
python3 figures.py path/to/lr_wiod_niot_final.csv out
```

`depth.py` prints `country-years 900  max identity error` followed by a number below 1e-14. `experiments.py` reproduces `out/experiments_log.txt`. Runtime is under a minute on a laptop.
