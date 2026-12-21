# EXP-012: Why did the world table's relative ascendency fall?

**Status: complete, descriptive.** The answer depends on resolution and on the price basis, and that dependence is the main finding.

## Question

EXP-003 found that the world table's relative ascendency α = AMI / joint entropy fell from 1965 to 2000. This experiment tests three candidate explanations:

1. **Margins.** Sector composition shifted, especially towards services.
2. **Routing.** Each sector spread its purchases over more suppliers.
3. **Prices.** Relative prices changed while quantities did not.

## Methods

- **Margins vs routing.** A Shapley split of the change between the start and end tables. Write each table as P = diag(π)Q, with margins π and routing Q. The margins effect averages the two ways of swapping π with Q held fixed; routing is the remainder.
- **Price vs volume.** Annual changes are split using the previous-year-price tables, as in EXP-011, and chained over 1966–2000.
- **Resolutions.** Both splits are run on the 598-node table (25 countries plus RoW, each with 23 sectors, plus a boundary node) and on the table aggregated to 23 world sectors.

## Results

**Series (Z1).**

- α at 598 nodes fell from 0.1748 (1965) to 0.1630 (2000).
- Services' share of output rose from 0.418 to 0.557.
- Over the 36 years, the Spearman correlation between α and the services share is −0.91.

**Shapley split, 1965–2000 (Z2):**

| Table | Measure | Total | Margins | Routing |
|---|---|---|---|---|
| 598 region-sectors | AMI | −0.0370 | +0.0002 | **−0.0372** |
| 598 region-sectors | α | −0.0118 | −0.0020 | **−0.0098** |
| 23 world sectors | AMI | −0.0495 | **−0.0671** | +0.0177 |
| 23 world sectors | α | −0.0105 | **−0.0144** | +0.0038 |

The two resolutions give opposite answers:

- With countries kept separate, the full-period decline is almost all **routing**, but see the sub-periods below.
- With countries merged, it is almost all **margins**: the shift to services. Within world sectors, routing became slightly *more* concentrated.

The sub-periods (`out/Z2_shapley.csv`) complicate the 598-node reading. Shapley parts do not add across sub-periods, but:

- in 1965–1980, margins *raised* AMI (+0.065)
- in 1980–1990 and 1990–2000, margins account for most of the decline: −0.034 and −0.031, against routing −0.021 and −0.009

So the full-period routing result partly nets a rise in margins against a later fall. It should not be read as "fragmentation explains the decline".

**Price vs volume, 598-node α (Z3).** Total change −0.0118 = **volume +0.0107** + **price −0.0224**.

![World relative ascendency in current and constant prices](out/fig_world_alpha.png)

In volume terms, the world table became slightly *more* specialised over 1965–2000. The measured de-specialisation is a relative-price effect.

## Interpretation

"The world economy de-specialised" is not a robust statement. It is true in current prices and false in volume terms. Its cause also changes with resolution: composition at the sector level, a mix of composition and routing across countries. NR-002's warning that these indices are not invariant to aggregation applies directly. Any statement in the notes about world α should give the resolution and the price basis.

## Limits

- The chained volume series sums annual changes measured in previous-year prices. It is not a constant-price table, and it inherits the deflators' aggregation problems (see EXP-011).
- A Shapley split with two factors is order-free but not unique: other splits, such as log-linear ones, would give somewhat different shares.

## Data, reproduction, files

- **Data.** Long-run WIOD v1.1 world tables in current and previous-year prices, converted by EXP-002. Not committed.
- **Run:** `python3 exp012.py wiot_cur.parquet wiot_pyp.parquet out`, then `python3 figures.py out wiot_cur.parquet wiot_pyp.parquet`, then `python3 test_exp012.py`. It is deterministic.
- **Outputs:** `world_series.csv`, `Z2_shapley.csv`, `exp012_log.txt`, `fig_series.csv`, `fig_world_alpha.png`.
- **Tests:**
  - AMI is zero for an independent table
  - α = 1 and AMI = log n for a permutation table
  - the Shapley parts add up to the total
  - a pure change of margins gives zero routing effect

## Literature

- Relative ascendency comes from Ulanowicz (*Ecology, the Ascendent Perspective*, 1997, and earlier work).
- Price and volume in input-output tables: Dietzenbacher & Hoen (1998).
- Nothing here is claimed as new.

## Open questions

- Does the 598-node routing decline survive in WIOD 2016 volume tables (2000–2014)?
- Write a formal statement of how α changes under aggregation, to turn the opposite answers at the two resolutions into a result in NR-002.
