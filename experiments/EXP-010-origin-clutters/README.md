# EXP-010: Origin clutters on the world table

**Status: complete. The result depends on modelling assumptions. Revised 21 December 2026 after the review in PR #5:** the reliability calculation was wrong and has been replaced by an exact one. At this resolution the clutter is almost degenerate, and its cross-border findings depend strongly on thresholds.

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
- **Reliability** under one failure law: each origin **country** fails independently with probability q = 0.05. There is one event per country, shared by every product it supplies. j survives if no minimal failure set has all its countries failed. Let 𝒞 be the inclusion-minimal family of qualifying-origin sets, with duplicates and supersets removed. Then

  R = Σ_{𝒥 ⊆ 𝒞} (−1)^{|𝒥|} q^{|⋃𝒥|}.

  It is computed exactly by memoized deletion/contraction on countries (`exact_reliability`). It is checked against the closed inclusion–exclusion form and exhaustive enumeration on 400 random instances, and against hand-computed cases: identical sets, nested sets, overlapping sets, and the empty family and the empty set.
- **Empty qualifying sets.** An essential product bought so diffusely that no origin reaches ε_o has no qualifying origin. Under the model as stated, j would then be infeasible even with no failures. That is an artefact of the threshold, so such buyers are flagged (`n_products_no_qualifying_origin`) and excluded from the failure-size and reliability summaries, with their output share reported. There are none at the default thresholds (every buyer and year), and none for Canada in 1990 and 1995 at any of the nine threshold settings.

**Correction.** The first version computed Π_p (1 − q^{|O_p|}), which treats the availability of different products as independent. Independent country failures do not imply that. Two essential products both sourced only from the US survive with probability 1 − q, not (1 − q)². The old value is kept as `reliability_product_formula` for comparison only.

This is a reliability of the **assumed** substitution model. It says nothing about real suppliers' flexibility, which input-output tables do not identify (NR-004).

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
- **Reliability (corrected).** Over 21,528 buyer-years:
  - The minimal failure family is a single set in 95%; the median is 1 and the maximum 5.
  - That single set is usually {home country}, so exact reliability is almost exactly 1 − q. Country-year means range from 0.935 to 0.958, and the overall mean is 0.950.
  - Canada: 0.951 (1990), 0.950 (1995), 0.944 (2000).
  - The old product formula gave 0.73 to 0.92, with an apparent spread across countries and years. That spread came from counting the home country once per essential product. The mean overstatement of failure is 0.139, and 99% of buyer-years are affected.
  - **Under this model, reliability carries no information beyond the minimum failure size and the single-origin indicators.**
- **Unchanged.** Minimum failure sizes, single-point-of-failure shares, the threshold sensitivity table and the figure never used the product formula. Re-running reproduced them exactly.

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
  - `canada_sensitivity.csv`: a 3 × 3 threshold grid, now including exact reliability and the share of output with no qualifying origin
  - `fig_series.csv`, `fig_us_single_origin.png`
- **Tests** (`test_exp010.py`):
  - the review's shared-origin counterexample
  - duplicates and supersets
  - overlapping sets in closed form
  - the empty family and the empty set
  - 400 random instances against enumeration and inclusion–exclusion
  - a hand-built two-region world
  - how the qualifying threshold changes the failure set size
  - empty qualifying sets are flagged, not scored

## Literature

- Supply-network robustness and reconstruction: see Mungo et al. (arXiv:2310.00446) and references.
- The clutter formalism is the repo's own (NR-004). This experiment shows what it does and does not deliver on sector data.

## Open questions

- Repeat at product × origin resolution (customs data, BACI), where substitution between origins is visible.
- Model partial substitution: a failure that removes a share of supply rather than all of it. This would replace the threshold model with an LP-based maximum shortfall.
