# EXP-010: Origin clutters on the world table

**Status: complete. The result depends on modelling assumptions.** At this resolution the clutter is almost degenerate, and its cross-border findings depend strongly on thresholds.

## Question

NR-004 proposed treating supply as a clutter: a family of sets of origins whose failure stops production. This experiment implements one explicit version on the world table and asks what it says about Canada's dependence on the United States.

## Model (an assumption, not identified from data)

For each buyer region-sector j:

1. **Essential products.** A product p is essential to j if p makes up at least θ_e of j's intermediate inputs. Default θ_e = 0.05.
2. **Qualifying origins.** An origin region qualifies for p if it supplies at least ε_o of j's purchases of p. Default ε_o = 0.10.
3. **Substitution and complementarity.** Origins of the same product are substitutes. Essential products are complements.
4. **Failure.** j fails if every qualifying origin of some essential product fails.

From this:

- **Minimum failure set size** = the smallest number of qualifying origins of any essential product.
- **US single point of failure (SPOF)** = the US is the only qualifying origin of some essential product.
- **Reliability** = Π_p (1 − q^{k_p}), with independent origin failures at q = 0.05.

## Results

- **Near-degenerate.** At country × 23-sector resolution, the minimum failure set size is 1 for almost all output worldwide. The output-weighted share is above 0.99 in every year. The single origin is almost always **domestic**. With 23 sectors, most essential products are bought mainly at home, so most industries have a single point of failure at home.
- **Canada and the US depend on the thresholds:**

| θ_e | ε_o | Share of Canadian output with US as SPOF, 1990 | 1995 |
|---|---|---|---|
| 0.05 | 0.05 or 0.10 | 0 | 0 |
| 0.05 | 0.20 | 0.051 | 0.186 |
| 0.02 | 0.20 | 0.425 | 0.504 |
| 0.10 | 0.20 | 0.031 | 0.098 |

  At the default (0.05, 0.10), the share is 0 in 1990 and 1995 and 0.133 in 2000.

![US as single qualifying origin](out/fig_us_single_origin.png)

- **Mexico:** under 2.5% in every year at both thresholds.

## Interpretation

- Under some threshold choices, the share of Canadian output that depends on the US as sole qualifying origin rose in the 1990s. Under others it is zero. **The direction is consistent where it is non-zero, but the size is set by the modeller.**
- The near-universal domestic single point of failure is an artefact of sector-level data. A national "product" is an aggregate of many products with many suppliers.
- This is **not** evidence about actual supply-chain fragility. Real substitutability between origins is not observed in input-output tables, which is NR-004's original warning.
- Canadian structure between benchmark years is partly interpolated in the Long-run WIOD, so the year-to-year wiggles in the figure are not informative.

## Data, reproduction, files

- **Data.** Long-run WIOD v1.1 world table, converted by EXP-002. Not committed.
- **Run:** `python3 exp010.py path/to/wiot_cur.parquet out`, then `python3 figures.py out path/to/wiot_cur.parquet`, then `python3 test_exp010.py`. It is deterministic.
- **Outputs:**
  - `industry_year.csv`: every buyer region-sector and year
  - `country_year.csv`, `world_year.csv`
  - `canada_sensitivity.csv`: a 3 × 3 threshold grid
  - `fig_series.csv`, `fig_us_single_origin.png`
- **Tests:** a hand-built two-region world, checking that a single foreign origin is detected, the reliability formula, and how the qualifying threshold changes the failure set size.

## Literature

- Supply-network robustness and reconstruction: see Mungo et al. (arXiv:2310.00446) and references.
- The clutter formalism is the repo's own (NR-004). This experiment shows what it does and does not deliver on sector data.

## Open questions

- Repeat at product × origin resolution (customs data, BACI), where substitution between origins is visible.
- Model partial substitution: a failure that removes a share of supply rather than all of it. This would replace the threshold model with an LP-based maximum shortfall.
