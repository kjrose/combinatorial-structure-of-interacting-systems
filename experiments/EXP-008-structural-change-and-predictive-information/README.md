# EXP-008: How fast does structure change, and how much does last period's structure predict this period's?

**Status: complete, descriptive.**

## Question

Two related questions:

- How large are year-to-year changes in a national table's flow distribution?
- How much of a table's structure (its AMI) could be predicted from the previous measured table?

The second question gives a base rate. Without it, a "structural break" such as Canada between 1990 and 1995 cannot be judged.

## Measures

Both are computed on consecutive measured tables P_s and P_t of the same country: normalised, balanced, augmented, with 24 nodes.

- **Change:** the Jensen–Shannon divergence JS(P_s, P_t), in nats. It is symmetric and bounded by log 2.
- **Predictive information:** the out-of-sample log-loss gain from routing flows with last period's conditional distribution Q_s instead of the current column margins. Q_s is smoothed with ε = 10⁻³ towards the margins.
- **Persistence:** predictive information divided by AMI_t. A value of 1 means last period's routing is as informative as the current one.

## Results (Long-run WIOD v1.1)

**Base rate (W1, W2).** Across 219 annual pairs (24 countries):

- median JS: 0.00054
- median persistence: **0.998**
- 10th percentile of persistence: 0.991

Year to year, routing is almost entirely predictable from the previous year. Larger gaps show more change. At 5 years apart, the median JS is 0.0069.

**Source changes (W4).** For pairs 5 years apart:

| | Pairs | Median JS | Max JS |
|---|---|---|---|
| Same data source | 16 | 0.0058 | 0.0234 |
| Source changes | 7 | 0.0141 | 0.0494 |

A change of statistical source at least doubles measured structural change.

**Canada 1990 → 1995 (W3).** JS 0.0225 and persistence 0.810. Its JS ranking among pairs 4–6 years apart:

| Compared with | JS is above | Persistence is below |
|---|---|---|
| All 27 pairs | 81% | 93% |
| The 8 pairs that cross 1995 with a source change | 75% | 88% |
| The 19 pairs within one source | 84% | 95% |

Canada's change is large, but other countries whose source also changed show comparable jumps, for example Belgium (0.049) and Taiwan. Every other consecutive pair for Canada has JS ≤ 0.0065.

![Structural change between benchmark tables](out/fig_structural_change.png)

**United States (W5).** In the US series, which is measured every year, the largest annual jumps are 1979–80 and 1973–74. Both are oil-price years, which suggests relative prices (see EXP-011). That is a reading, not a test.

## Interpretation

- **Persistence is near 1 year to year.** So differences in AMI between countries are about levels, not dynamics, and ΔAMI is mostly measurement noise plus price effects. That fits H2's failure to replicate in EXP-005.
- **The Canada 1990–95 change is real in the tables but confounded with a change of data source.** The tables cannot separate NAFTA-era restructuring from the change in how the tables were built. This experiment makes no causal claim.

## Missing values

- 8 pairs have undefined JS and 9 have undefined predictive information. In each case one table has a negative cell in the boundary row or column (negative value added or final demand, e.g. JPN 1978–79, ITA 1985 and 1997), so the log terms are undefined.
- These pairs are left as NaN and excluded from medians. `test_exp008.py` asserts the counts.
- BEL 1990 has a negative boundary cell. Its JS is defined, because no negative cell enters the JS log term, but its persistence is not. This is why BEL 1990–95 appears in the figure.

## Data, reproduction, files

- **Data.** Long-run WIOD v1.1 national tables (doi:10.34894/A7AXDN). Not committed.
- **Run:** `python3 exp008.py path/to/lr_wiod_niot_final.csv out`, then `python3 figures.py out`, then `python3 test_exp008.py`. It is deterministic.
- **Outputs:** `pairs.csv`, `exp008_log.txt`, `fig_structural_change.png`.
- **Tests:** JS is zero for identical tables, symmetric and bounded; predictive information from a table to itself is close to its AMI; output checks.

## Literature

- Jensen–Shannon divergence and log-loss gains are standard information-theoretic tools.
- The deflation and comparison problems for input-output tables over time are long-standing; see Dietzenbacher & Hoen (1998), Rev. Income Wealth 44(1):111–122.
- Nothing here is claimed as new.

## Open questions

- Repeat on WIOD 2016 (annual, one source, 2000–2014), where there is no source break.
- Separate price from volume in JS using the previous-year-price tables, as EXP-011 does for the other indices.
