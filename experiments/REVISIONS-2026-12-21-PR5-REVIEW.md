# Revisions to EXP-005 to EXP-012 after the review in PR #5

21 December 2026. These are corrections to PR #4, made in response to the review and synthesis in PR #5. The failed replication of both growth hypotheses and the contrary signs are unchanged. No new growth specification was estimated.

## 1. EXP-010: exact reliability under independent country failures

**What was wrong.** Reliability was computed as Π_p (1 − q^{|O_p|}), the product over essential products of the probability that each product keeps a qualifying origin. In the declared model, one failure event belongs to each country and is shared by every product that country supplies. So product availabilities are not independent when origin sets overlap.

**Correction.** The minimal failure family 𝒞 (duplicates and supersets removed) is computed, and then R = Σ_{𝒥⊆𝒞} (−1)^{|𝒥|} q^{|⋃𝒥|} is evaluated exactly by memoized deletion/contraction on countries.

- **Tests:**
  - the shared-origin counterexample
  - duplicates, supersets and overlaps in closed form
  - the empty family and the empty set
  - 400 random instances against exhaustive enumeration and the inclusion–exclusion formula
- **Empty qualifying sets** are flagged and excluded from the summaries, and the count is reported. There are none at the default thresholds, and none for Canada in 1990 and 1995 at any of the nine settings.

**What changed numerically.** Exact reliability is about 1 − q = 0.950 almost everywhere: country-year means range from 0.935 to 0.958. The old formula gave 0.73 to 0.92, with spurious variation across countries and years. Canada is now 0.951 / 0.950 / 0.944 (1990 / 1995 / 2000), against 0.824 / 0.813 / 0.813 before.

**What did not change.** Minimum failure sizes, single-origin indicators, the threshold sensitivity of Canada's US share, and the figure all reproduce exactly.

**Remaining limits.** The result describes an assumed origin-substitution model, not identified supplier flexibility (NR-004). At this resolution reliability adds nothing beyond the minimum failure size.

## 2. EXP-008: validation, and the terms of the predictive-information score

**What was wrong.**

- Signed tables had their negative cells dropped from the log sums.
- The score compared historical routing with the *historical* destination margin, while the README said "current margin".
- The ratio was presented as a bounded share of current AMI.

**Correction.**

- **Validation.** A table must be finite and non-negative with a positive total. 222 of 900 national tables, including 70 of 283 benchmark tables, fail this. Every Japanese table 1970–2000 fails, as do Korea 1985–2000, Taiwan 1984–2000, Finland 1996–2000 and others.
- **Primary analysis:** signed tables are excluded.
- **Sensitivity analysis:** negative cells are set to zero and the table renormalised. It is reported separately.
- **Reported terms:** AMI_t, D_marg = KL(c_t‖c_s), D_route = Σ r_t KL(Q_t‖Q̃_s), PI_hist = AMI_t + D_marg − D_route, and PI_cur = AMI_t − D_route. Both identities hold to 2e-16.
- **Renamed scores:**
  - The bounded score is now persistence = PI_cur / AMI_t (at most one; NaN at zero AMI).
  - PI_hist / AMI_t is reported as a forecasting gain relative to AMI, not as a share. It exceeds one in 1 of 189 pairs.
- **Support** violations are flagged (none occur), and new links are counted.

**What changed numerically.**

| | First version | Revised |
|---|---|---|
| Usable benchmark pairs | 258 | 189 |
| Annual pairs | 219 (24 countries) | 162 (19 countries) |
| Median annual persistence | 0.998, really PI_hist / AMI_t | 0.9965 = 1 − D_route / AMI_t; PI_hist / AMI_t median 0.998 |
| Gap-5 median JS, same source vs source change | 0.0058 vs 0.0141 | 0.0049 vs 0.0141 |
| Canada 1990–95 JS percentile among source-change pairs | 75% | 100% (largest of 5 valid pairs) |
| Canada 1990–95 persistence | 0.810 | 0.798 |

The first version's claim that Belgium and Taiwan had comparable source-change jumps rested on BEL 1990 and TWN 1995, which are signed tables. It is withdrawn. With the documented repair, the earlier rankings return.

**Remaining limits.** EXP-003, EXP-004, EXP-006 and EXP-007 also computed indices on signed tables (see *Cross-cutting issue*).

## 3. EXP-011: variance terminology

**What was wrong.** var(price) / (var(price) + var(volume)) was called "the price share of the variance of change". Price and volume components covary, so it is not a share of var(total).

**Correction.** The statistic is renamed the *component-variance ratio*. var(total), var(price), var(volume) and cov are all reported; the identity holds to 2e-19. An additive attribution is added that splits the covariance equally, (var(price) + cov) / var(total), and the README states that this is a convention.

**What changed numerically.** Under the attribution, domestic depth falls from 0.33 to 0.21 and irreversibility from 0.30 to 0.17. Foreign share (0.49), global depth (0.48), R2 (0.42), AMI (0.17) and α (0.09) barely move. The exact annual decomposition and the Canada volume estimates are unchanged.

## 4. EXP-005 and EXP-006: statistics and definitions

**Discovery p-value for H2.** PR #4 gave 0.004. EXP-004's values for H2 are:

- cluster-robust t (CR1): 0.002
- wild cluster bootstrap: **0.028**
- within-country permutation: 0.026

The 0.004 is H1's permutation p, misattached. EXP-005's README now tabulates all three conventions for both hypotheses. PROTOCOL.md cites no discovery p-value and is unchanged. The verdicts do not depend on this.

**R2 is unconditional.** R2 = Σ_{i∈V} π_i (Q²)_ii is the stationary probability of starting and ending at the same industry, possibly via the boundary. The return conditional on an industrial start is R2 / π(V), median 0.083. The EXP-005 and EXP-006 READMEs now say this.

**Coarse returns.** The aggregation results compared the fine R2 with the R2 of a newly fitted coarse quotient chain. The return to the same coarse block in the original walk is now computed as well. It is never below the fine R2: this was checked on 2,000 random partitions and on every real table. It equals the quotient return under lumpability, checked on 200 random lumpable chains. In the real tables the quotient is usually slightly below the block return: the median gap is −0.002 at 3 blocks, with a range of −0.011 to +0.002. "Aggregation can lower R2" is now stated only for the fitted quotient (CN-004 in PR #3).

**The reciprocity bound** is now explicitly described as algebraic, for fixed weights and symmetric part. It is not a feasible alternative table.

## Cross-cutting issue found during the revision (not fixed here)

70 of the 283 Long-run WIOD benchmark national tables, and 222 of 900 tables overall, have a negative cell. EXP-003, EXP-004, EXP-006 and EXP-007 computed information indices and walk statistics on them with negative cells masked out of the log sums.

- **EXP-005's primary replication sample is not affected:** its protocol check excluded the 8 signed tables.
- **EXP-006's descriptive medians hardly move** on the 213 valid benchmarks: R2 0.0513, SELF 19%, RECIP 9%, BOUND 72%.
- **The growth regressions were not re-estimated.** They have already failed replication, and re-estimating them on a new sample would be a post-hoc search.

A validation pass over the descriptive results is proposed as EXP-017 in the roadmap proposal.

## Reproduction

- **Rerun from scratch** with the revised code: EXP-006, EXP-008, EXP-010 and EXP-011.
- **Unchanged outputs.** EXP-006's T3 and T6 outputs, and EXP-010's failure-size and single-origin columns, are byte-identical or numerically identical to the first run.
- **Tests.** Every `test_*.py` in EXP-005 to EXP-012 passes, as does EXP-006's `math_checks.py`.
