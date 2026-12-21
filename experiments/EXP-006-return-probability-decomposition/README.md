# EXP-006: What the two-step return probability is made of

**Status: complete.** The decomposition is exact and verified on every table. The growth results in this folder come from the discovery data and are exploratory. The replication on WIOD 2016 (EXP-005) did not reproduce any of them, and for simple 3-cycles it gave the opposite sign.

**Later data-validity audit ([EXP-017](../EXP-017-data-validity-audit/README.md)).** 222 of 900 augmented national tables are signed (70 of 283 benchmarks), so their historical computations lack a probability interpretation. On 213 eligible benchmark tables the median boundary share is 72% (69% originally; qualified, with the descriptive claim strengthened). The conditional-industrial return association changes from +0.556 to −0.020 and the joint SELF association from +1.410 to −0.280; both are withdrawn, including the controlled SELF result. Simple-cycle coefficients survive the eligibility check only, not the independent replication. The decomposition and inequalities refer to their valid mathematical domains; signed-table calculations below are historical A outputs. See EXP-017 for the S/B disagreement flags and pending raw-data recheck.

## Question

EXP-003 and EXP-004 used the two-step return probability R2 of the balanced, boundary-augmented domestic table, and R2 appeared to predict growth. This experiment asks what R2 actually measures. Which kinds of flow make up the returns, how much of R2 is reciprocity between industries, and how much is the economy's boundary (final demand and value added)?

## Setting and definitions

Take a nonnegative balanced augmented table F with positive total and positive row sums, as in EXP-003's `augmented()` on eligible observations. Industries are 1..n, and the boundary B is node n+1, with F[i,B] = x_i − Σ_j Z^d_ij and F[B,j] = x_j − Σ_i Z^d_ij. Let P = F / ΣF, π = P1 (row sums), and Q = diag(π)⁻¹P. Because the table is balanced (row sums equal column sums), π is stationary for Q.

**R2 = Σ_{i≤n} π_i (Q²)_ii** is an **unconditional** probability: under the stationary start π (which can be the boundary), it is the probability that the walk is at some industry at time 0 and at the same industry at time 2. The walk may pass through the boundary at time 1. The return probability *conditional* on an industrial start is R2 / π(V), where π(V) = Σ_{i≤n} π_i; it is reported as `R2_cond_start` (median 0.083, against 0.052 for R2). All comparisons across resolutions below use the unconditional R2 with internal endpoints and the boundary kept as its own node.

## Mathematics

Everything in this section is elementary algebra. It was derived for this experiment and checked numerically (`math_checks.py`, `test_exp006.py`). None of it is claimed as new mathematics. See the literature section.

**1. Exact three-way split.** The two steps from industry i either stay at i twice, go to another industry j and back, or go to the boundary and back:

R2 = SELF + RECIP + BOUND

- SELF = Σ_i π_i Q_ii²
- RECIP = Σ_{i≠j≤n} π_i Q_ij Q_ji
- BOUND = Σ_i π_i Q_iB Q_Bi

Largest error over 900 tables: 5.6e-17.

**2. BOUND depends only on boundary margins.** BOUND = Σ_i P_iB P_Bi / π_B. It is fixed by each industry's value-added share and final-demand share. No change in interindustry routing affects it while those margins stay fixed. BOUND is therefore a composition statistic. It measures how much each industry both draws primary inputs and delivers final output. It is not a production cycle.

**3. The reciprocity identity.** Write the internal block of P as S + D, with S symmetric and D antisymmetric. Since π_i Q_ij Q_ji = P_ij P_ji / π_j,

RECIP = Σ_{i<j} (S_ij² − D_ij²)(1/π_i + 1/π_j).

So, for fixed π, RECIP is at most what the symmetric part alone would give, with equality exactly when the internal flows are symmetric. For fixed weights and fixed symmetric part, net (one-way) flow lowers reciprocal return. The comparison is algebraic: a table with internal block S alone need not satisfy the original table's balance constraints without adjustment, so the bound is not a statement about a feasible alternative economy. The identity holds in every table (largest error 6.9e-18).

**4. The NR-001 construction, made exact.** NR-001's pairs and ring tables, mixed with uniform noise as M = qU + (1−q)J, have identical AMI, identical margins and identical self-supply. Their reciprocal returns differ by exactly q². This is checked for n = 4, 6, 12 and q = 0.2, 0.5, 0.9. AMI cannot distinguish them, but RECIP can.

**5. Aggregation: two different "coarse returns".** *(Revised after the review in PR #5; see CN-004 in PR #3.)* Coarsening a partition of the labels can mean two different things, and they must not be confused:

- **Return to the same block in the original walk**, Σ_A Σ_{i,k∈A} π_i (Q²)_{ik}. This event contains the exact-label return, so it is **never smaller** than the fine R2, for any partition. Checked on 2,000 random tables and partitions (`math_checks.py`) and on every real table (`R2_block_original_k`).
- **Return of the newly fitted coarse quotient chain**: aggregate the flow table, refit the walk, compute its R2. This is what the first version of this experiment computed (columns `R2_12`, `R2_6`, `R2_3`). The quotient's two-step law is not the original walk's block-to-block law unless the partition is lumpable. So the quotient return can be smaller than the fine return. The random search found such a merge, 0.1783 → 0.1466 (`out/aggregation_lowers_R2_counterexample.csv`, 229 trials, seed 20261221). For the same merge, the block return in the original walk is 0.1972.
- **Lumpable partitions.** When every state of a block has the same transition mass into each block (strong lumpability), the two coincide. This is checked on 200 random lumpable chains.

So the earlier statement "aggregation can raise or lower R2" is true only of the fitted quotient. The original walk's coarse-block return is monotone non-decreasing under coarsening.

The directed 4-cycle example stands for the quotient: the fine walk has no interindustry or self returns (SELF + RECIP = 0), while the two-block quotient has SELF + RECIP = 0.083.

**In the real tables** (T4, medians over 283 benchmarks), the two notions differ little but systematically:

| Blocks | Fitted quotient R2 | Original-walk block return |
|---|---|---|
| 23 (fine) | 0.0524 | 0.0524 |
| 12 | 0.0691 | 0.0700 |
| 6 | 0.1433 | 0.1450 |
| 3 | 0.2366 | 0.2391 |

The quotient is usually slightly below the block return: the median difference is −0.002 at 3 blocks, with a range of −0.011 to +0.002. The non-lumpability distortion is therefore small in these tables, but its sign is not fixed.

**6. Spectral form.** tr(Qᵏ) = Σ λᵏ holds for any chain. A π-weighted return Σ π_i (Qᵏ)_ii has a clean spectral form when Q is reversible (πQ = (πQ)ᵀ, detailed balance). Input-output walks are not reversible: EXP-007 measures how far from reversible they are, and RECIP above depends on that through D. This experiment derives no eigenvalue formula for R2 and makes no claim about one.

## Results (Long-run WIOD v1.1, 283 benchmark tables, 1965–2000)

![Decomposition and growth associations](out/fig_components.png)

**Composition (T2).**

| | 10% | median | 90% | median share of R2 |
|---|---|---|---|---|
| R2 | 0.0457 | 0.0524 | 0.0620 | – |
| SELF | 0.0058 | 0.0111 | 0.0225 | 21% |
| RECIP | 0.0035 | 0.0049 | 0.0074 | 9% |
| BOUND | 0.0268 | 0.0342 | 0.0434 | **69%** |

- **Most of R2 is boundary-mediated.** That part is a margin statistic, and it falls as the manufacturing share rises (Spearman −0.63).
- **Signed tables.** 70 of the 283 benchmark tables have a negative cell (see EXP-008), so they are not probability laws, and their walk "probabilities" are formal. Over the 213 valid tables the medians barely move: R2 0.0513, with shares SELF 19%, RECIP 9% and BOUND 72%. The identities in this experiment are algebraic and hold for signed tables too. The growth regressions (T3) include the signed tables, as EXP-004 did; they were not re-estimated, because they are exploratory and did not replicate.
- **Reciprocity is small but above chance.** Compared with a strength-preserving maximum-entropy null (fitted by IPF; same off-diagonal row and column sums, diagonal and boundary kept), observed RECIP exceeds the null in 95% of tables: median 0.0049 against 0.0040.

**Closed walks and cycles (T5, medians).**

- Internal-only two-step walks: 0.0162
- Simple 2-cycles C2: 0.0049 (equal to RECIP)
- Simple 3-cycles C3: 0.0010
- Simple 4-cycles C4: 0.0003

**Growth (T3, exploratory, discovery data only).** Mean growth over the next three years on each standardised component, with country and year effects, n = 210, wild cluster p:

| Predictor | β | p | β with controls (cluster p) |
|---|---|---|---|
| R2 (total) | +0.83 | 0.008 | +1.25 (0.34) |
| SELF | +1.20 | 0.135 | +2.26 (0.004) |
| RECIP | +0.48 | 0.21 | −0.24 (0.41) |
| BOUND | −0.17 | 0.67 | −0.22 (0.90) |
| RECIP excess over null | +0.00 | 0.998 | – |
| R2 / π(V) (conditional on an industrial start) | +0.56 | 0.007 | +0.51 (0.66) |
| R3 | +0.99 | 0.016 | +1.44 (0.002) |
| Simple 3-cycles | +2.09 | 0.015 | +2.91 (<0.001) |
| Simple 4-cycles | +1.58 | 0.025 | +2.55 (<0.001) |

Controls: self-supply share, output concentration, depth, domestic stage share, manufacturing share and AMI. In a joint model: SELF +1.41 (p 0.001), RECIP +0.39 (0.17), BOUND +0.52 (0.089). After Benjamini–Hochberg correction over the 13 predictors, no 3-year q-value is below 0.05; the smallest is 0.052.

**Replication (EXP-005, WIOD 2016, 2000–2014).**

| Component | β | p |
|---|---|---|
| SELF | +0.30 | 0.38 |
| RECIP | −0.49 | 0.41 |
| BOUND | +0.91 | 0.97 |
| Simple 3-cycles | **−0.88** | 0.054 |
| Simple 4-cycles | −0.69 | n.s. |

**None of the component associations replicates.** For 3-cycles, the sign in the new data is the opposite of the discovery sign.

**World table (T6).** Pair type is known in the world table.

- The cross-border share of reciprocal return rose from 0.9% (1965) to 3.0% (2000).
- For Canada it rose from 7.7% (1965) to 17.2% (1990), 28.9% (1995) and 30.5% (2000).
- 94–99% of Canada's cross-border reciprocal return is with the US.

This is a description of where the reciprocal pairs are. It does not attribute anything to NAFTA.

## Interpretation relative to the notes

- **The headline R2 mostly measures margins.** The interindustry return that NR-001 had in mind is the RECIP term plus part of SELF. That is about 30% of R2, and less once self-supply is counted as its own phenomenon.
- **"Feedback" needs splitting into separate ideas.** In order of how literally they involve goods coming back:
  - *Random-walk return* is a statistic of a Markov chain built from the flows. It is not an event in the economy.
  - *Physical cycle* means goods or their embodied inputs actually come back to the producing industry. A random-walk return is at most a proxy for this, because the walk forgets where each unit came from.
  - *Reciprocal trade* means flows go both ways within a pair. RECIP measures this, weighted by the walk.
  - *Leontief feedback* is the loop terms in L = I + A + A² + …. These are multiplier effects, not traffic.
  - *Arbitrage cycles* are cycles of price ratios, not of quantities, and these tables do not measure them.
- **A boundary-mediated return is not an economic production cycle.** Industry → final demand → (via the boundary node) the same industry is an artefact of closing the table with one boundary node. The value added paid by an industry and the final demand it receives are different flows that happen to meet at the same node.
- **No cycle statistic should be used as a growth indicator.** The cycle-growth associations are exploratory and did not survive replication. They stay recorded here because the sign reversal is itself informative.

## Literature checked before any novelty claim

- **Finn (1976), J. Theor. Biol., doi:10.1016/S0022-5193(76)80080-X** defined the cycling index (FCI) by applying Leontief input-output analysis to ecosystem flows. It measures the fraction of throughflow that is recycled. It is the established whole-system measure of returns. R2 is a two-step, stationary-start relative of that idea, not a replacement for it.
- **Allesina & Ulanowicz (2004), Comput. Biol. Chem. 28:227–233** found that FCI misses some cycling flows and proposed a comprehensive cycling index.
- **Braun, Sebestyén & Kiss (2021), Applied Network Science, doi:10.1007/s41109-021-00411-5** applied FCI to national input-output networks as a measure of how strong domestic production networks are. They found openness lowers it and asymmetry raises it. This is the closest prior application. A comparison of FCI with R2 on these tables is an open item.
- **Iskrzyński, Janssen, Picciolo, Fath & Ruzzenenti (2022), J. Industrial Ecology 26:838–849** studied 169 food webs and 155 economic networks. Cycling (FCI) correlates strongly with reciprocity in both. Identity 3 above is a closed-form version of one link between the two, for two-step returns.
- **Squartini, Picciolo, Ruzzenenti & Garlaschelli (2013), "Reciprocity of weighted networks", Sci. Rep. (arXiv:1208.4208)** measured weighted reciprocity as reciprocated weight min(w_ij, w_ji) against strength-preserving maximum-entropy nulls. RECIP here is product-based (P_ij P_ji / π_j) rather than min-based. The null in T2 follows their idea of preserving strengths but is fitted by IPF.

Within this check, no prior paper was found that uses the exact three-way split of the stationary two-step return on a boundary-augmented table, or the S/D bound for it. Both are elementary, and a broader search (ecological network analysis especially) could well find them. **Nothing here is claimed as novel.**

## Data provenance

Long-run WIOD v1.1 (Woltjer, Gouma & Timmer 2021), doi:10.34894/A7AXDN:

- national tables `lr_wiod_niot_final.csv`
- world table converted by EXP-002 (`wiot_cur.parquet`)

Not committed.

## Reproduce

Python 3.13 with numpy 2.5, pandas 3.0, statsmodels 0.15, scipy 1.18 and matplotlib 3.11. Needs EXP-001, EXP-003 and EXP-004 in the sibling folders, and EXP-005's outputs for the figure.

```sh
cd experiments/EXP-006-return-probability-decomposition
python3 exp006.py path/to/lr_wiod_niot_final.csv path/to/wiot_cur.parquet out   # about 5 minutes
python3 math_checks.py                                                           # no data needed
python3 figures.py out ../EXP-005-structural-growth-replication/out
python3 test_exp006.py
```

The rerun reproduced all CSVs to within 1e-9.

## Files

- `exp006.py`: `components`, `ipf_null_recip`, `closed_walks` (R1–R4, internal walks, simple 2-, 3- and 4-cycles), `aggregate_F`; sections T1–T6
- `math_checks.py`: identities 2 and 4; both aggregation counterexamples; block return ≥ fine return; quotient = block return under lumpability
- `test_exp006.py`:
  - checks the split, the S/D identity and its bound, and the symmetric equality case
  - checks the BOUND margin formula and the k = 2 consistency (R2 = closed-walk R2, C2 = RECIP)
  - checks C3 and C4 against brute-force enumeration, and that aggregation preserves totals
- Outputs:
  - `out/components_all_tables.csv` (900 tables)
  - `T2_spearman.csv`, `T3_component_regressions.csv`, `T3_with_controls.csv`, `T4_aggregation.csv`, `T6_world_reciprocity.csv`
  - `aggregation_lowers_R2_counterexample.csv`, `fig_components.png`

## Open questions

- How do FCI (Finn) and the comprehensive cycling index compare with R2, RECIP and C3 on the same tables? Do the growth associations look any different with a standard measure?
- Is there a bound on the gap between the fitted-quotient return and the original-walk block return, in terms of a measure of non-lumpability (for example, the spread of block-transition masses within each block)? This is CN-004's question, and T4 gives an empirical scale for it.
- Is BOUND useful as a descriptor of how specialised industries are between primary-input users and final-demand suppliers? Or does it duplicate the value-added and final-demand shares outright?
