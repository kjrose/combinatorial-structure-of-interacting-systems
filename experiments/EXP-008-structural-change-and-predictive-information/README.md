# EXP-008: How fast does structure change, and how well does last period's routing predict this period's?

**Status: complete, descriptive. Revised 21 December 2026 after the review in PR #5.** Signed tables are now rejected rather than masked. The predictive-information score has been decomposed into its exact terms and renamed. See *Changes from the first version*.

## Question

Two related questions:

- How large are year-to-year changes in a national table's flow distribution?
- How well does last period's routing forecast this period's?

The answers give a base rate. Without one, a "structural break" such as Canada between 1990 and 1995 cannot be judged.

## Validation comes first

Every quantity here treats a balanced augmented domestic table (EXP-003) as a probability law. A table is **valid** only if every cell is finite and non-negative and the total is positive.

- **How many fail.** 222 of the 900 national tables, including **70 of the 283 benchmark tables**, have a negative cell. The negative cells are negative value added, final demand or inventory change, placed in the boundary row or column. They affect every Japanese table from 1970 to 2000, Korea 1985–2000, Taiwan 1984–2000, Finland 1996–2000, and others (`out/invalid_tables.csv`).
- **Size.** The negative mass is small, 0.001% to 0.16% of absolute flow. But a signed table is not a probability law, and dropping its negative cells from a log sum does not make it one.
- **Primary analysis.** Signed tables are excluded, together with every pair that involves one. That leaves 189 of 258 consecutive benchmark pairs.
- **Sensitivity analysis.** A separate, documented version sets negative cells to zero and renormalises. The repaired table is no longer balanced. It is reported separately (`out/pairs_repaired_sensitivity.csv`) and never mixed into the primary counts.

## Measures

For valid tables P_s (earlier) and P_t (later), let r be the row margins, c the column (destination) margins, and Q = P / r the routing.

- **Change:** JS(P_s, P_t), the Jensen–Shannon divergence of the joint laws, in nats. It is 0 for identical tables and at most log 2.
- **Smoothed historical routing:** Q̃_s = (1 − ε) Q_s + ε c_s, with ε = 10⁻³.
- **Routing prediction error:** D_route = Σ_i r_t(i) KL(Q_t(i,·) ‖ Q̃_s(i,·)).
- **Marginal shift:** D_marg = KL(c_t ‖ c_s).
- **Historical-baseline forecasting gain:** PI_hist = Σ P_t log(Q̃_s / c_s). This is the out-of-sample log-loss saving from forecasting each unit's destination with last table's routing instead of last table's destination margin. Exactly,

  PI_hist = I(P_t) + D_marg − D_route.

  It is a legitimate forecast benchmark, but it is **not a share of current AMI**. PI_hist / I(P_t) can exceed one when the margins shift, and it can be negative.
- **Current-marginal benchmark:** PI_cur = Σ P_t log(Q̃_s / c_t) = I(P_t) − D_route ≤ I(P_t).
- **Persistence:** PI_cur / I(P_t) = 1 − D_route / I(P_t).
  - It is at most one, can be negative, and is undefined when I(P_t) = 0 (NaN).
  - It uses the current margin, which is not available at forecast time. So it is a descriptive score of how far routing moved, not the percentage of future structure that could have been predicted.

**Support.** Q̃_s > 0 wherever c_s > 0, so every term is finite if every destination used at t was used at s. Pairs violating this are flagged and their terms set to NaN; there are none in these data. New links (P_t > 0 where P_s = 0) are counted in `new_links`.

The two identities hold to 2e-16 on every valid pair, and `test_exp008.py` checks them on random tables.

## Results (Long-run WIOD v1.1; primary, signed tables excluded)

**Base rate (W1, W2).** Over 162 annual pairs (19 countries), medians:

| JS | D_route | Persistence (10th percentile) | PI_hist / AMI_t |
|---|---|---|---|
| 0.00053 | 0.0016 | 0.9965 (0.985) | 0.998 |

- Year to year, routing moves very little.
- PI_hist / AMI_t exceeds one in 1 of 189 pairs.
- At 5 years apart, the medians are JS 0.0065, D_route 0.016 and persistence 0.968.

**Source changes (W4).** Pairs 5 years apart:

| | Pairs | Median JS | Max JS |
|---|---|---|---|
| Same data source | 10 | 0.0049 | 0.0234 |
| Source changes | 5 | 0.0141 | 0.0225 |

This compares observed medians. It is not an estimate of a causal measurement-error effect.

**Canada 1990 → 1995 (W3).**

- **Values.** JS 0.0225, D_route 0.091 and persistence 0.798. Every other consecutive Canadian pair has persistence ≥ 0.97.
- **Ranking among the 18 other valid pairs 4–6 years apart:** its JS is above 83% of them, its routing error above 89%, and its persistence is the lowest.
- **Ranking among the 5 other valid pairs where the source changes** (AUS, FRA, DEU, GBR, DNK 1990–95): it is the largest on all three measures.

![Structural change between benchmark tables](out/fig_structural_change.png)

**This ranking changed with the correction.** The first version said that Belgium (JS 0.049) and Taiwan (0.040) showed comparable source-change jumps. BEL 1990 and TWN 1995 are signed tables, so those comparisons were invalid. Two things now hold:

- Canada's 1990–95 change is the largest among the *valid* source-change pairs.
- It is still exceeded by three same-source pairs: GBR 1984–90, AUS 1968–74 and GBR 1979–84.

**Sensitivity (signed tables repaired by clipping).** With all 258 pairs, the earlier rankings return: JS above 75% and persistence below 88% of source-change pairs. The annual base rates are essentially unchanged (median JS 0.00054, persistence 0.9965).

**United States (W5).** In the annual US series, the largest jumps are 1979–80 and 1973–74. Both are oil-price years, which suggests relative prices (EXP-011). That is a reading, not a test.

## Interpretation

- **Routing is very persistent year to year.** So differences in AMI between countries are about levels, and ΔAMI is mostly small changes plus price effects. That fits H2's failure to replicate in EXP-005, without explaining it.
- **Canada 1990–95 is a large change even among valid source-change intervals.** But the tables cannot separate economic restructuring from the change in how the tables were built, and the window cannot date a break at either trade agreement. This experiment makes no causal claim.

## Changes from the first version

1. **Signed tables.** These were previously used with their negative cells dropped from the log sums; now they are rejected. This changes the counts: annual pairs fall from 219 to 162 and benchmark pairs from 258 to 189. It also changes the Canada source-change ranking: from above 75% to the largest. The base rates hardly change.
2. **"Predictive information" was mislabelled.** The code compared historical routing with the **historical** destination margin c_s, while the README said "current margin". The score is now decomposed and reported as three terms (D_marg, D_route, PI_hist) plus PI_cur. The bounded persistence ratio is now PI_cur / AMI_t. Earlier "persistence" (PI_hist / AMI_t, median 0.998) is renamed `hist_gain_over_AMI` and is no longer described as a share.

## Data, reproduction, files

- **Data.** Long-run WIOD v1.1 national tables (doi:10.34894/A7AXDN). Not committed.
- **Run:** `python3 exp008.py path/to/lr_wiod_niot_final.csv out`, then `python3 figures.py out`, then `python3 test_exp008.py`. It is deterministic.
- **Outputs:**
  - `pairs.csv`: primary, with validity flags and every term
  - `pairs_repaired_sensitivity.csv`
  - `invalid_tables.csv`, `exp008_log.txt`, `fig_structural_change.png`
- **Tests:**
  - signed tables raise an error instead of being masked
  - both identities hold on random tables
  - PI_hist / AMI_t > 1 on a constructed margin shift
  - NaN ratios at zero AMI
  - support violations are flagged
  - new links are counted
  - output checks

## Literature

- Jensen–Shannon divergence and log-loss gains are standard information-theoretic tools.
- The deflation and comparison problems for input-output tables over time are long-standing; see Dietzenbacher & Hoen (1998), Rev. Income Wealth 44(1):111–122.
- Nothing here is claimed as new.

## Open questions

- Repeat on WIOD 2016 (annual, one source, 2000–2014), where there is no source break.
- Signed tables affect EXP-003, EXP-004, EXP-006 and EXP-007 too, which computed information indices on them. A validation pass over those experiments is proposed in the roadmap (EXP-017).
