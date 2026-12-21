# Proposed roadmap additions from EXP-005 to EXP-012

21 December 2026, revised the same day after the review in PR #5. This is a proposal for review. It does not edit [ROADMAP.md](../ROADMAP.md). Each item below names the roadmap section it would go under. Accept, change or reject each one separately.

## What changes in status

- **The EXP-004 growth associations are now "not replicated".** EXP-005 tested them under a protocol written before the data were seen, and both failed: H1 (R2 → 3-year growth) and H2 (ΔAMI → next-year growth). H2 reversed sign. Nothing in the notes should describe R2, ΔAMI or any cycle statistic as a growth predictor.
  - The failure does not show the effects are zero. H1's interval still contains the discovery estimate.
  - Exploratory cycle–growth results (C3, C4, SELF) are recorded in EXP-006. They also failed, and C3 reversed sign.
- **R-004 (dual trophic structure) keeps its status as a prospectus.**
  - EXP-011 strengthens the descriptive Canada 1990–95 shift: the move toward foreign upstream stages is mostly volume, not price.
  - EXP-008 weakens any claim that it is a clean break: it coincides with a change of data source, and source changes double measured structural change.
  - No causal attribution to NAFTA is supported.

## Proposed additions by roadmap section

### §2 What AMI actually measures

1. **Price basis and resolution clause.** Any claim about a *trend* in AMI or α should state the price basis and the resolution. Reasons:
   - The world-table fall in α is a relative-price effect: in volume terms α rose (EXP-012).
   - Its cause is composition at 23 sectors and a mix of composition and routing at 598 nodes (EXP-012).
   - For global depth and foreign stage share the price component of change is as large as the volume component; there is no unique variance share because the components covary (EXP-011).
2. **Formal aggregation statement for α** (candidate positive result for NR-002 or NR-003). When does coarse-graining raise or lower α, and can the margins/routing Shapley split be bounded? EXP-012 gives two real tables where the answers disagree.
3. **Persistence as a base rate.** Year-to-year predictive persistence of routing is 0.998 (EXP-008). Any proposed structural "signal" should be compared against this.

### §3 Thermodynamics, irreversibility and statistical mechanics

4. **Symmetrised irreversibility as the direction-aware index.** It is finite, and provably non-increasing under aggregation (data processing). On these tables it is largely redundant with existing indices (R² = 0.95, EXP-007). The open question for R-002: is it the "dissipation" quantity the note wants, or only a proxy for depth?
5. **Divergence-free observation.** A balanced boundary-augmented table has no Hodge gradient part. Hierarchy must therefore be read on the internal network, and the boundary closure is not neutral for any direction-based measure. Worth one paragraph in FND-001.

### §4 Financial mathematics, gauge invariance and strategic dynamics

6. **Flows, prices and arbitrage (candidate note).** EXP-006 separates five notions that the notes sometimes run together:
   - random-walk return
   - physical cycle
   - reciprocal trade
   - Leontief feedback
   - arbitrage cycle (in price ratios, which these tables do not observe)

   The candidate note "Flows, prices and arbitrage are different observations" can cite this split directly.

### §5 From observed flows to constructive combinatorial models

7. **Clutters need sub-sector data.** The explicit NR-004 origin-clutter model is near-degenerate at country × 23-sector resolution: almost everything has a single, domestic point of failure. Its cross-border results are set by thresholds (EXP-010). Proposal: the next empirical clutter step uses product × origin data (customs or BACI) and an LP shortfall model instead of a threshold rule.
8. **Return probability as a combinatorial object.**
   - The exact split R2 = SELF + RECIP + BOUND
   - The reciprocity bound RECIP ≤ RECIP(symmetric part)
   - The q² separation of NR-001's pairs and ring

   These belong in NR-001's surviving results (EXP-006). Open problem: bound the change in R2 under aggregation, which can go either way.

### §6 Economic trophic structure and structural change

9. **Internal gradient share as the one new dimension** (R² 0.27 on existing indices, EXP-007).
   - Next test: WIOD 2016, 2000–2014, which has a single data source and so no source break.
   - Canada's 1995 jump (rank 1 of 16) can only be read once that exists.
10. **Adjacent possible, stated honestly.** At sector level, new cross-border links are 20 to 25 times more common next to existing paths. Once current link strength is known, adjacency adds almost no predictive power (EXP-009). A real test of Kauffman's adjacent possible needs data where new *kinds* of inputs appear.
11. **Compare with the ecological cycling literature before any further cycle work.**
    - Finn's cycling index and its comprehensive variant (Allesina & Ulanowicz 2004)
    - its application to national input-output tables (Braun, Sebestyén & Kiss 2021)
    - its link to reciprocity across 155 economic networks (Iskrzyński et al. 2022)

    These should be computed on the same tables as R2 (proposed EXP-013).

### §7 Research sequence and standards

0. **Validate before computing.** Any information index, divergence or walk probability is computed only on tables that are non-negative and normalised. Signed tables are excluded or repaired by a documented rule, and exclusions are reported (EXP-008, revised after the PR #5 review).

12. **Pre-registration for every growth or forecasting claim**, following the EXP-005 template:
    - a dated protocol committed before the data are downloaded
    - a fixed primary test and verdict rules
    - declared secondary analyses
    - deviations listed in the README
13. **Power before replication.** Before the next replication, simulate the power of a 40-country, 12-year panel at the discovery effect size, so that a failure can be interpreted.
14. **Data source change as a standing control.** Any comparison across benchmark years in the Long-run WIOD should report whether the source changed (EXP-008, W4).

## Proposed next experiments

- **EXP-013.** Finn cycling index, comprehensive cycling index, R2 and RECIP on the same tables. Do the cycle measures agree, and do Braun et al.'s openness and asymmetry findings reproduce?
- **EXP-014.** Gradient share and irreversibility on WIOD 2016, where there is no source break, with a protocol written first if any growth or forecasting claim is tested.
- **EXP-015.** Power simulation for structural-growth replications.
- **EXP-016.** A third-dataset replication on OECD ICIO 1995–2020 with external real value-added growth, under its own protocol. H1 would include country trends in the primary model, because EXP-005 showed they matter.
- **EXP-017.** Validation pass over EXP-003, EXP-004, EXP-006 and EXP-007. 70 of the 283 Long-run WIOD benchmark tables (every Japanese table 1970–2000, and others) have a negative boundary cell, and these experiments computed information indices on them with negative cells masked out of log sums (EXP-008). Recompute their *descriptive* results on valid tables, and with a documented repair as a sensitivity check. Do not re-estimate the growth regressions as a new test: they have already failed replication.
