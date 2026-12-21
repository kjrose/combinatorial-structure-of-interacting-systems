# EXP-002 — Global production depth and where Canada's stages are located

Experiment for [R-004](../../results/R-004-dual-trophic-structure/README.md), following [EXP-001](../EXP-001-lrwiod-national-depth/README.md). Working draft, 21 December 2026. Descriptive only: nothing here identifies a causal effect of the Canada–US FTA or NAFTA.

## Question

EXP-001 found that Canada's domestic production depth fell between the 1990 and 1995 benchmarks while total depth rose, using national tables and an import-proportionality imputation. The world tables locate every supplier by country, so they can answer three things EXP-001 could not:

1. Does the pattern survive without the import-proportionality step?
2. Where did the stages go: the United States, elsewhere, or nowhere (genuine shallowing)?
3. Does it survive previous-year-price valuation, i.e. is it not a relative-price artefact?

## Data

Woltjer, P., Gouma, R. and Timmer, M. P. (2021), Long-run WIOD v1.1, doi:[10.34894/A7AXDN](https://doi.org/10.34894/A7AXDN), files `lr_wiod_wiot_wide.xlsx` (current prices) and `lr_wiod_wiot_pyp_wide.xlsx` (previous-year prices), 176 MB each, CC BY 4.0. 25 countries plus rest of world, 23 ISIC Rev. 3 sectors, 1965–2000, millions of US dollars. The data files are not stored in this repository.

Benchmark years are taken from EXP-001's provenance analysis (Canada: 1971, 1976, 1981, 1986, 1990, 1995–2000; source changes from OECD-based to WIOD 2013-based tables at 1995). The current-price world tables balance exactly by row and column. The previous-year-price tables balance by column (within 0.4%) but not by row, which does not affect input coefficients.

The bilateral split of each country's imports by origin and using industry is itself modelled by the database builders from trade statistics; it is closer to observation than EXP-001's single import share per product, but it is not a survey of each industry's suppliers.

## Definitions

With A = Z/x over all 598 region-sectors and L = (I − A)⁻¹ (memo section 6):

- **Global depth** `T^g_j = (Lᵀ1)_j`.
- **Domestic-only depth** `T^d_j = ((I − A_CCᵀ)⁻¹ 1)_j` from the bilateral domestic block.
- **Stages located in country K**: `S_K,j = Σ_{i∈K} L_ij`; the S_K sum to T^g exactly (checked: error below 3·10⁻¹⁵).
- **Round-trip stages**: `S_C,j − T^d_j ≥ 0`, domestic stages reached only through a foreign supplier.
- **Foreign share of upstream stages**: `Σ_{K≠C} S_K / (T^g − 1)`.

Country aggregates are output-weighted means over 23 industries.

## Results

### X1. Canada, benchmark years

![Canada's upstream stages by supplier location](out/fig3_canada_stage_location.png)

| | 1986 | 1990 | 1995 | 2000 |
|---|---:|---:|---:|---:|
| Global depth T^g | 1.832 | 1.821 | 1.875 | 1.956 |
| Domestic-only depth T^d (bilateral) | 1.601 | 1.597 | 1.561 | 1.594 |
| T^d with import proportionality (EXP-001) | 1.625 | 1.615 | 1.574 | 1.604 |
| US-located stages | 0.134 | 0.126 | 0.186 | 0.204 |
| Foreign share of upstream stages | 0.275 | 0.270 | 0.355 | 0.374 |
| US share of foreign stages | 0.585 | 0.566 | 0.600 | 0.572 |

1. **Without import proportionality the pattern remains.** Bilateral domestic depth is 0.01–0.02 below the proportional imputation in every year, but moves the same way: down 0.036 from 1990 to 1995.
2. **The stages moved abroad, mostly to the US, and the total grew.** Upstream stages rose from 0.82 to 0.88 per unit of output: Canadian suppliers −0.04, US suppliers +0.06, others +0.03. The US kept roughly its usual share (57–60%) of a much larger foreign component.
3. **Not collapse.** Global depth did not fall at any Canadian benchmark from 1990 on.

### X2. Canada against other countries, 1990 → 1995

Per-year change from 1990 (Mexico from 1980, Australia from 1989) to 1995 (`out/X2_switch_comparison.csv`):

| Country | ΔT^g | ΔT^d | Δ foreign share of upstream stages (pp) |
|---|---:|---:|---:|
| CAN | +0.011 | −0.007 | +1.71 |
| USA | +0.001 | −0.003 | +0.34 |
| MEX (from 1980) | +0.016 | +0.008 | +0.37 |
| AUS (from 1989) | +0.028 | +0.024 | −0.15 |
| JPN | −0.018 | −0.011 | −0.51 |
| KOR | −0.010 | −0.011 | +0.26 |
| GBR | +0.007 | +0.003 | +0.21 |
| DEU | −0.011 | −0.005 | −0.36 |
| FRA | −0.004 | −0.004 | +0.10 |

Only Canada and the US had global depth rising while domestic depth fell, and the US changes are far smaller (+0.001 and −0.003 a year). Canada's foreign share rose more than four times faster than any other country's. The OECD-to-WIOD source change also affects AUS, DEU, FRA and GBR, none of which show the pattern.

### X3. The memo's sign condition holds on real data

Theorem 6.3 of the memo says global depth rises when the depth-weighted change in each buyer's input mix, Σ_i T_i ΔA_il, is nonnegative. For Canadian buyers 1990 → 1995, valued at 1990 global depths:

- US suppliers were globally deeper than Canadian suppliers of the same product in 15 of 23 products (median difference +0.048 stages).
- Output-weighted contributions to Σ_i T_i ΔA_il: Canadian suppliers −0.028, US suppliers +0.038, other foreign +0.014, net +0.024. The condition holds in 15 of 23 Canadian industries.

The coefficient changes between benchmarks mix technology and sourcing, so this checks consistency with the theorem rather than isolating relocation.

### X3b. Round trips are small (a correction to the memo)

The memo expected the round-trip term (Canadian stages reached via a foreign supplier) to be large for autos under the 1965 Auto Pact. It is not: the largest value over all Canadian industries is 0.012 stages in 1990 and 0.016 in 1995, and both maxima are in transport equipment. What autos do have is far more US-located stages than any other Canadian industry: 0.60 in 1990 and 0.76 in 1995, against a global depth of 2.49 and 2.61. At 23-sector resolution, Canada–US integration shows up as US-located upstream stages, not as Canadian stages circling back.

### X4. No global shallowing (memo H4)

World gross output over world final demand:

| 1965 | 1970 | 1975 | 1980 | 1985 | 1990 | 1995 | 2000 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1.899 | 1.895 | 1.939 | 1.979 | 1.909 | 1.908 | 1.910 | 1.946 |

The ratio was flat from 1985 to 1995 and rose afterwards. The only fall in the series is 1980–1985.

### X5. Price robustness (memo H3)

Change in output-weighted depth split into a chained volume part (each year's table in the previous year's prices against the previous year's table in current prices) and a price part (`out/X5_price_robustness.csv`):

| Country | Period | ΔT^g current | of which volume | of which price | ΔT^d current | of which volume | of which price |
|---|---|---:|---:|---:|---:|---:|---:|
| CAN | 1986–1990 | −0.011 | +0.028 | −0.039 | −0.004 | −0.005 | +0.002 |
| CAN | 1990–1995 | +0.054 | +0.045 | +0.009 | −0.037 | −0.030 | −0.007 |
| CAN | 1995–2000 | +0.081 | +0.088 | −0.007 | +0.033 | +0.023 | +0.010 |
| USA | 1990–1995 | +0.004 | +0.027 | −0.023 | −0.013 | −0.004 | −0.009 |
| MEX | 1980–1995 | +0.233 | +0.222 | +0.011 | +0.125 | +0.277 | −0.152 |

Canada's 1990–1995 rise in global depth and fall in domestic depth are both mostly volume, not price. The 1986–1990 fall in Canadian global depth, by contrast, is a price effect that hides a volume increase. Mexico's 1980–1995 domestic change is dominated by prices across the 1982 and 1994–95 crises and should not be interpreted.

## Status of the memo's hypotheses

| | Statement | Status after EXP-001 and EXP-002 |
|---|---|---|
| H1 | Domestic depth fell more than total depth, more where tariff cuts were larger | First half supported for 1990–1995; tariff dose-response not yet tested |
| H2 | Global depth did not fall; foreign-stage share rose | Supported for Canada, 1990–1995 and 1995–2000 |
| H3 | The fall survives constant-price recomputation | Supported (volume −0.030 of −0.037) |
| H4 | World gross output over final demand did not fall 1985–2000 | Supported |
| H5 | No FTA break in autos | Consistent: auto import shares flat 1990–1995 (EXP-001), though US-located auto stages rose |

## Limits

- Benchmarks are five years apart and the source changes at 1995; nothing here dates a change to 1989 or 1994.
- 23 sectors; round trips and supplier substitution inside sectors are invisible.
- Bilateral flows by using industry are modelled by the database builders.
- Statistics Canada's annual Link-1961 tables are still needed for genuine annual Canadian structure through 1986–1995, and Trefler's tariff cuts for any causal claim.

## Reproduction

Python 3 with numpy, pandas, pyarrow, matplotlib and python-calamine (`pip install python-calamine pyarrow`). From this folder, with the two workbooks downloaded and EXP-001 already run:

```sh
python3 convert.py lr_wiod_wiot_wide.xlsx wiot_cur.parquet
python3 convert.py lr_wiod_wiot_pyp_wide.xlsx wiot_pyp.parquet
python3 exp002.py wiot_cur.parquet wiot_pyp.parquet ../EXP-001-lrwiod-national-depth/out/country_year_measures.csv out
python3 figures002.py out
```

Conversion takes about 20 seconds per workbook and the analysis about 5 seconds. `exp002.py` reproduces `out/exp002_log.txt`.
