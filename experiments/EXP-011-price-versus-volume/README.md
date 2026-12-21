# EXP-011: How much of measured structural change is relative prices?

**Status: complete, descriptive. Revised 21 December 2026 after the review in PR #5:** the variance statistic is renamed, the covariance is reported, and the additive attribution now states its convention. The exact price–volume decomposition and the Canada results are unchanged.

## Question

Every index in this repo is computed from tables in current prices. A change in an index between two years can come from two sources:

- quantities change (volume)
- relative prices change, with the same quantities

The Long-run WIOD publishes each world table both in current prices and in previous-year prices. That allows an exact split of each annual change:

- total = M(current_t) − M(current_{t−1})
- volume = M(pyp_t) − M(current_{t−1})
- price = M(current_t) − M(pyp_t)

The intervals between benchmark years are then summed. The measures are computed for each country's domestic block of the world table (25 countries; benchmark intervals exist for 24 of them).

**Boundary convention.** The boundary row and column are x − (domestic row or column sums), with negative values set to zero. This is an explicit repair: a block with a negative residual is not exactly balanced after clipping. It is the same convention as EXP-006's world-table section.

## Results

**Variance of the price and volume components of change between benchmark years** (258 intervals). The two components covary, so

var(total) = var(price) + var(volume) + 2 cov(price, volume).

Two normalisations are reported. Neither is *the* share of the variance of total change that is due to prices, because no such unique share exists when the components covary.

- **Component-variance ratio** = var(price) / (var(price) + var(volume)). It compares the sizes of the two components and ignores their covariance. (The first version of this README called this the "price share of the variance of change". That was wrong.)
- **Additive attribution with an equal covariance split** = (var(price) + cov) / var(total). The volume counterpart is (var(volume) + cov) / var(total). The two sum to one, and either can be negative. Splitting the covariance equally is one convention among several.

| Measure | Component-variance ratio, price | Attribution, price (equal cov split) | corr(price, volume) | Volume part has the sign of the total |
|---|---|---|---|---|
| Foreign share of upstream stages | 0.50 | 0.49 | −0.62 | 75% |
| Global depth Tg | 0.49 | 0.48 | −0.37 | 71% |
| Two-step return R2 | 0.44 | 0.42 | −0.25 | 78% |
| Domestic depth Td | 0.33 | **0.21** | −0.43 | 74% |
| Irreversibility | 0.30 | **0.17** | −0.43 | 75% |
| AMI | 0.17 | 0.17 | +0.04 | 78% |
| Relative ascendency α | 0.08 | 0.09 | +0.04 | 85% |

All variance and covariance terms are in `out/X1_price_volume_variance.csv`. The identity holds to 2e-19.

![Price component by measure](out/fig_price_shares.png)

- **Foreign share, global depth and R2 have price components as large as their volume components.** Both normalisations put prices at 42–50%.
- **For domestic depth and irreversibility, the normalisation matters.** The negative covariance offsets much of the price component, so the attribution falls to 17–21%.
- **AMI and α are mostly volume** under both normalisations: price 8–17%.

**Canada 1990 → 1995** (sum of annual parts):

| Measure | Price part | Volume part |
|---|---|---|
| Domestic depth Td | −0.007 | **−0.030** |
| Global depth Tg | +0.009 | **+0.045** |
| Foreign share of upstream stages | +0.013 | **+0.073** |
| AMI | +0.003 | **−0.030** |
| Irreversibility | −0.003 | **−0.038** |

Canada's early-1990s shift towards foreign upstream stages is **mostly volume, not price**. That supports EXP-002's reading that the change was in quantities. It is still a description, not a causal attribution.

## Interpretation and limits

- Any statement in the notes about trends in depth or foreign stage share should say which price basis it uses. For global depth and foreign stage share, the price component of change is about as large as the volume component under either normalisation.
- The previous-year-price tables come from the database's own deflation. Double deflation has known aggregation problems (Dietzenbacher & Hoen 1998, 1999), so the volume part inherits whatever error the deflators carry.
- The world-table domestic blocks are not identical to the national tables of EXP-001. They agree in level but not exactly.

## Data, reproduction, files

- **Data:**
  - Long-run WIOD v1.1 world tables in current and previous-year prices, converted by EXP-002 (`wiot_cur.parquet`, `wiot_pyp.parquet`)
  - national tables, used only for the benchmark-year list
  - Not committed.
- **Run:** `python3 exp011.py wiot_cur.parquet wiot_pyp.parquet lr_wiod_niot_final.csv out`, then `python3 figures.py out`, then `python3 test_exp011.py`. It is deterministic.
- **Outputs:** `annual_decomposition.csv`, `benchmark_interval_decomposition.csv`, `X1_price_volume_variance.csv` (replaces `X1_price_shares.csv`), `exp011_log.txt`, `fig_price_shares.png`.
- **Tests:**
  - total = volume + price, exactly, for every row
  - var(total) = var(price) + var(volume) + 2 cov, and the equal-split attributions sum to one
  - a simulated example in which the component-variance ratio differs from any share of var(total)
  - depth is invariant to a uniform rescaling of all prices, so the price part reflects relative prices only

## Literature

- Dietzenbacher & Hoen (1998), "Deflation of input-output tables from the user's point of view", Rev. Income Wealth 44(1):111–122.
- Dietzenbacher & Hoen (1999), "Double deflation and aggregation", Environment and Planning A 31(9):1695–1704.
- Splitting structural-decomposition results into price and volume parts is standard in input-output analysis. Nothing here is claimed as new.

## Open questions

- Repeat in WIOD 2016, which also publishes previous-year-price tables, for 2000–2014.
- Does EXP-004's R2–growth association weaken when R2 is measured in volume terms? It was not tested, because it would be a new post-hoc analysis of a signal that has already failed replication.
