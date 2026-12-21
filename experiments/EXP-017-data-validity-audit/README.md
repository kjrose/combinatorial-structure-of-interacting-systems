# EXP-017: Data-validity and sensitivity audit of signed flow tables

**Status: archived audit completed; post-merge review corrections incorporated, fresh raw-data recheck pending. The audit follows the frozen [PROTOCOL.md](PROTOCOL.md), committed (d6a0020) before any audit outcome was calculated.** It is kept separate from the corrections reviewed in PR #4. It does not change the EXP-005 replication protocol or its verdicts: both hypotheses **failed**, and the contrary signs stand.

## Summary

About a quarter of the Long-run WIOD national tables are valid economic tables but not valid probability distributions, once the repo builds its boundary-augmented domestic table. Repeating the original analyses on eligible tables only (protocol version **B**) shows:

- **Most descriptive and mathematical results survive.** Of 47 audited claims, 23 survive under the ordinary classification, 2 survive as null results, 2 exploratory simple-cycle claims survive the validity check only (not replication), 17 are qualified and 3 are withdrawn. The post-review ledger qualifies two additional claims for changed scope.
- **The discovery growth associations do not survive in their original strength.** On eligible tables:
  - **H1**, two-step return → mean growth over the next 3 years: +0.825 (wild p 0.008) becomes **+0.063 (p 0.768)**.
  - **H2**, change in AMI → next-year growth: +0.445 (p 0.028) becomes **+0.192 (p 0.307)**.
  - **No exploratory regression survives the Benjamini–Hochberg correction.** The 4 survivors become 0, and the smallest q rises from 0.044 to 0.509.
- **Eligibility matters much more than the particular zero-clipping repair in these comparisons.** Retained raw table measures and growth outcomes are unchanged by filtering; the pipeline refits sample standardisation, PCA and fixed effects. Zeroing the negative cells instead (sensitivity version **S**) reproduces the original H1/H2 estimates almost exactly. Eligibility changes the economies represented, notably Japan, Korea, Taiwan, Italy and Finland and part of China's series. This is evidence of composition sensitivity, not identification of a causal economic mechanism or a guarantee under every alternative accounting construction.
- **Three claims are withdrawn.** Their signs reverse, or they rested on ineligible tables:
  - "four exploratory regressions survive BH"
  - EXP-006's association of growth with the conditional return R2/π(V)
  - EXP-006's SELF association in the joint and controlled models
- **Simple-cycle associations did not depend on signed tables** (C3 +1.80, p 0.022; C4 +1.65, p 0.038). This does not revive them: they reversed sign in the replication data (EXP-005). They are not findings.

## 1. What a negative cell means

**Negative entries are not data errors.** Changes in inventories are negative when stocks are drawn down. The international trade and transport margin column (`xMRG_int`, column 49) is a signed c.i.f./f.o.b. valuation adjustment. Neither is a mistake.

**The national tables themselves have none of the problematic negatives.** No intermediate flow, value added or export entry is negative in any of the 900 tables. 166 country-years have at least one industry with negative total domestic final demand, from inventory drawdown.

**The negative cells appear only in the repo's derived table.** All 253 negative cells, in 222 tables, sit in the boundary column of the augmented domestic table: domestic output delivered to final use and exports. For retained industry i, let z_i be its intermediate row sum over retained industries, d_i domestic final demand, a_i = z_i + d_i, X_i exports, M_i imports, and J_i the margin adjustment in its recorded sign. The construction uses m_i = clip(M_i/a_i, 0, 1) when a_i > 0, and m_i = 0 otherwise. Define the retained-row accounting residual e_i = x_i − (a_i + X_i − M_i + J_i).

The exact decomposition is

```text
F[i, B] = x_i − (1 − m_i) z_i
        = X_i + (1 − m_i) d_i + J_i + (m_i a_i − M_i) + e_i.
```

The shorter expression in the original protocol and report holds only if the combined clipping and retained-row accounting residual vanishes. For example, take a one-industry table with Z = [1], d = 0, X = M = 2, J = 0 and x = 1. Then m = 1; the actual boundary cell is 1, the shortened expression gives 2, and the clipping residual −1 restores the exact equality. This correction is algebraic and does not change the eligibility rule or computed F. The original report stated that the short expression matched all 253 negative cells; the new runner explicitly measures both residuals on all retained rows and on negative cells. That empirical check and confirmation of the original cause attribution await the raw-data recheck. `test_exp017.py` now includes explicit clipped, unclipped, nonpositive-absorption and removed-sector cases; the protocol itself remains immutable.

**Where they occur.**

- **By industry:** 200 of the 253 are mining (C). The rest: coke and refined petroleum (19), financial intermediation (16), manufacturing n.e.c. (8), pulp and paper (5), non-metallic minerals (4), basic metals (1).
- **By country:** they are concentrated in economies that import far more crude material than they produce.
- **By cause (original archived attribution, pending residual recheck):** in 158 cells a negative margin adjustment exceeds the domestic residual. In 95 cells domestic final demand is negative; 79 of those also have a negative margin adjustment. These counts are not newly verified by the algebraic correction.

**Conclusion.** These are **valid economic tables**. After domestic use is split by import proportionality, with margins left in the residual, they do not give **valid probability distributions**. Information indices, divergences and walk "probabilities" are undefined for them. Depth and Leontief measures (EXP-001 and EXP-002) do not use this table and are unaffected.

**A better construction is open.** One could allocate margins to their own boundary category, or split domestic and imported use from source data rather than proportionally. That would be a modelling change and is not attempted here (see *Open questions*).

## 2. Eligibility and what left the sample

**Rule.** A table is eligible if its augmented domestic table has finite entries, no negative entry and positive total. A random walk also needs defined transitions on the positive-mass support; the recheck verifies positive row sums. There is no tolerance; none of the 222 would pass even a 1e-6 tolerance. Changes are not bridged across an ineligible table.

**Counts.** 678 of 900 tables are eligible, and 213 of 283 benchmark tables (`out/eligibility.csv`).

| | Original | Eligible |
|---|---|---|
| EXP-004 sample | 258 benchmark country-years, 24 countries | 193 country-years, 19 countries |
| H1 sample (n) | 210 | 155 |
| H2 sample (n) | 234 | 173 |

- **Countries that leave EXP-004 entirely:** Japan (28 observations), Korea (7), Taiwan (7), Italy (6) and Finland (5). They are ineligible in every benchmark year, or keep too few eligible years for EXP-004's rule of at least 3 observations. China loses 6 of its 19 observations, Belgium and Denmark 3 each.
- **Countries that leave EXP-003's 1990–95 comparisons:** JPN, KOR, ITA, TWN and BEL, which takes those comparisons from 16 countries to 11.

**World tables remain in the protocol’s unchanged classification.** The world-table experiments clip negative boundary cells to zero. The clipped mass is at most 0.013% of total flow in any year (current prices) and 0.005% (previous-year prices), far below the 0.1% trigger in the protocol (`out/world_clipping.csv`). This threshold establishes the prespecified disposition, not general mathematical invariance to clipping.

## 3. Results

The full claims table is `out/claims_audit.csv`. All outputs of every run are in `out/runs/B` (eligible sample) and `out/runs/S` (repair sensitivity). Version A is the outputs already on the PR #4 branch.

### Discovery regressions (EXP-004), original specifications on the eligible sample

| Claim | A: original | B: eligible | S: zero-and-renormalise | Classification |
|---|---|---|---|---|
| Primary: AMI level → next-year growth, β (wild p) | +0.217 (0.642) | +0.741 (0.317) | +0.271 (0.552) | survives (null) |
| H2: change in AMI → next-year growth | +0.445 (0.028) | +0.192 (0.307) | +0.437 (0.024) | **qualified** |
| H1: two-step return → 3-year growth | +0.825 (0.008) | +0.063 (0.768) | +0.821 (0.007) | **qualified** |
| PC4 → 3-year growth | −0.995 (0.040) | −0.156 (0.594) | −1.001 (0.040) | **qualified** |
| Exploratory tests with p < 0.05 | 16 of 72 | 7 of 72 | 16 of 72 | qualified |
| Survivors of BH at q < 0.05 | 4 (q 0.044) | 0 (q 0.509) | 4 (q 0.045) | **withdrawn** |
| Per-country tests surviving BH | none | none | none (smallest q ≈ 0.292) | qualified (scope) |

**Reading.**

- **Applying the protocol's rule.** H1 and H2 are *qualified*: same sign, wild p ≥ 0.05. The point estimates per sample-specific standard deviation shrink by 92% and 57%. On the original A predictor scale, B gives approximately +0.060 (H1) and +0.214 (H2), versus A +0.825 and +0.445; S gives approximately +0.822 and +0.434. These common-scale values use the archived standardisation (A/B/S s.d. 0.006602/0.006902/0.006594 for return and 0.005782/0.005194/0.005819 for AMI change) and rounded source coefficients. Attenuation therefore persists after accounting for changed units.
- **What this shows.** The discovery associations, which already failed the independent replication, were not robust within their own discovery data to the restriction to valid probability tables. The audit does not show that the effects are zero. It shows that the evidence for them depended on which economies were measurable.
- **The permutation p-value.** On the eligible sample, the within-country permutation p for the AMI-level primary test is 0.001, while the pre-specified wild bootstrap p is 0.317. With 19 clusters the two can disagree. Permuting predictor values within country presupposes exchangeability of time order, which is not established in a serially dependent panel; overlapping three-year outcomes also warrant caution. The protocol makes this a reported number, not a finding, and it is not followed up.
- **Other new significant results.** In the 72-test family on the eligible sample, 7 tests have p < 0.05 and none survives BH. None is a finding.
- **Inference conventions.** EXP-004 used the full analysis sample's number of clusters for the exploratory t reference. Review of archived sample rows establishes that all 24 countries are present in every original and S specification, and all 19 in every B specification; the per-specification reference degrees of freedom therefore coincide for this audit. The pooled AMI fit in the log uses statsmodels clustered covariance and its default asymptotic normal reference, not unadjusted OLS (the original report's CR1 t-reference p is 0.055). The recheck exports exact per-specification cluster counts and reference p/q values without changing the frozen models.
- **PCA orientation.** PC4 is refitted in each sample; sign alone is not evidence of an identical latent component. Matching the archived loadings by cosine shows original PC4's closest match among the four reported refitted axes is PC4, with cosine +0.951 (B) and +0.99998 (S). This supports common orientation but not identical scores or estimands. Its exploratory association remains a non-finding.

### EXP-006 components and growth (T3)

- **H1 again:** R2 → 3-year growth drops to +0.063 (p 0.776).
- **Withdrawn:**
  - R2/π(V), the return conditional on an industrial start: +0.556 (p 0.007) → −0.020 (p 0.90)
  - SELF in the joint model: +1.41 (p 0.001) → −0.28
  - SELF with controls: +2.26 (p 0.004) → −0.40
- **Qualified:** R3, +0.99 (p 0.016) → +0.34 (p 0.28).
- **Simple cycles** survive the validity check: C3 +2.09 → +1.80 (p 0.022) and C4 +1.58 → +1.65 (p 0.038). The replication contradicts them, and they remain non-findings.

### Descriptive and mathematical results

| Experiment | Survives | Qualified (direction kept, size or scope changed) |
|---|---|---|
| EXP-003 | α = η/(2 − η); size dominates the extensive indices; conventions differ (0.84 → 0.79); walks mix quickly; mean depth predicts linear extraction loss (LOCO R² 0.93 → 0.95); no information index predicts either loss rule; within-country AMI–cascade correlation 0.57 → 0.52; world trends (unaffected) | AMI–return correlation 0.23 → 0.03 (the "nearly unrelated" claim becomes stronger); Canada's largest fall in domestic stage share (1 of 16 → 1 of 11); Canada mid-table on AMI change (8 of 16 → 6 of 11) |
| EXP-006 | median R2 0.052 → 0.051; SELF and RECIP shares; reciprocity above the null (95% → 94%); block return ≥ fine return | BOUND share 69% → 72% (the claim becomes stronger); BOUND vs manufacturing share −0.63 → −0.46; C4 median −11% |
| EXP-007 | monotonicity (a theorem on eligible tables); irreversibility redundant (R² 0.95); MacKay incoherence mostly redundant (0.78 → 0.85); participation ratios; no growth signal survives BH | internal gradient share R² 0.27 → 0.40 (still the least-explained, less separate); Canada's gradient-share rise (1 of 16 → 1 of 11; Canadian values unchanged); Canada's irreversibility fall (3 of 16 → 2 of 11) |

**Canada.** Every Canadian table is eligible, so every Canadian value is unchanged. Only comparisons with other countries change.

### Sensitivity S (zero and renormalise)

- **A versus S:** the completed ledger includes all 47 S entries, including the 13 previously untranscribed values recovered from the archived S outputs. The H1/H2 estimates are nearly unchanged under this particular clipping repair. This is a measurement sensitivity comparison, not a universal claim about all observation maps; balance-dependent equalities are exceptions.
- **B versus S (frozen protocol §7):** three claims are flagged for disagreement in sign or conclusion in the new `S_B_disagreement` column: conditional industrial return (+0.551 in S, −0.020 in B), SELF in the joint model (+1.412 in S, −0.280 in B), and the BH-survival claim (four survivors in S, none in B). These flags are separate from the B/A dispositions. A→B changes the eligible sample through the original estimation pipeline; A→S changes the construction on the affected signed tables.
- **S breaks balance.** The repaired tables are not balanced, so two balance-dependent identities fail slightly under S, as expected:
  - α = η/(2 − η) has a maximum error of 1.9e-4
  - the divergence-free gradient identity has a maximum of 1.1e-4

## 4. Deviations from the protocol

1. **Null results under the regression rule.** The protocol's regression rule ("survives if same sign and wild p < 0.05") was written for positive associations. Two audited regression claims are *null* claims: EXP-004's primary test and EXP-007's "no growth signal". For these I applied the evident analogue: the claim survives if it is still null under its original inference. They are labelled "survives (null)" so the departure is visible.
2. **Inference for EXP-007 V6.** EXP-007 V6 reported only cluster-robust p-values and BH q, so those are used. It has no wild bootstrap, and none was added.
3. **Hard-coded log labels.** Some log headers are hard-coded text, for example "283 benchmark tables" in EXP-006 T2 and "900 tables" in EXP-007 V1. In the B runs they describe the eligible sample, as the sample sizes printed beside them show. The code was not edited to change the labels.

### Post-review corrections and remaining checks

4. **Boundary accounting:** the original protocol's shortened formula is conditional on zero clipping/accounting residual. Section 1 supplies the exact formula and the explicit counterexample; the new runner records the empirical residual check. The frozen protocol is not edited.
5. **Sensitivity classification and ledger:** the original summary used A/S instead of the literal S/B flag, omitted 13 S entries, and did not count the two simple-cycle validity-only claims. The completed ledger now reports 23 ordinary survives, 2 survives (null), 2 survives validity check only, 17 qualified (including two additional scope qualifications), and 3 withdrawn. The primary B/A dispositions for H1/H2 and the EXP-005 results are unchanged.
6. **Descriptive summaries:** §6 promised A summaries restricted to ineligible tables but the original ledger did not provide them. The new runner generates `A_descriptive_by_eligibility.csv` for archived EXP-003/006/007, separating eligible/ineligible and all/benchmark scopes. Signed-input values are labelled as archived computations rather than valid probabilities. This output awaits the recheck.
7. **Additional review diagnostics:** common-scale coefficients, PCA matching and cluster-count/reference checks are post-review diagnostics, not new discovery specifications. Strict tests and a fresh-output runner have been added. Original A/B/S numerical archives are not overwritten. The corrected code passed the four explicit synthetic cases and 398 randomly generated positive-output tables in the review environment; full raw-data re-execution remains pending.

## 5. Implications

**Withdraw:**

- the statement that four exploratory regressions survive BH in EXP-004
- EXP-006's associations of growth with R2/π(V) and with SELF (joint and controlled models)

**Qualify:**

- **EXP-004 H1 and H2 (discovery):** "The particular zero-clipping repair nearly reproduces A; eligibility through the original analysis pipeline substantially attenuates both associations. On eligible tables β is +0.06 and +0.19 per eligible-sample s.d., not significant."
- **Comparisons across 16 countries:** restate them as across 11.
- **EXP-007's gradient share:** "partly new" rather than "a new dimension".

**Unchanged:**

- EXP-005's failed replication and contrary signs
- mathematical identities on their stated valid domains (the boundary accounting expression is corrected above)
- the Canadian descriptive results
- the world-table results
- EXP-008 to EXP-012, beyond their own PR #4 revisions

**Proposed follow-ups:**

- Update EXP-004 and EXP-006 READMEs with pointers to this audit.
- Reconcile the synthesis (PR #5) and NR-005 (PR #7, previously reconciled at b4c199b) with the final reviewed audit. Complete the raw-data recheck before marking EXP-017 checked.

## Reproduce

Needs Python 3.13 with numpy, pandas, statsmodels, scipy, matplotlib and pyarrow; the Long-run WIOD national file; and EXP-002's converted world tables. From this folder:

```sh
sh run_audit.sh path/to/lr_wiod_niot_final.csv path/to/wiot_cur.parquet path/to/wiot_pyp.parquet   # about 20 minutes
python3 test_exp017.py --synthetic-only  # only algebra; archival checks explicitly skipped
python3 test_exp017.py                  # requires all original archived files
```

**What the script does.** It materializes the frozen protocol-parent commit `695f29f5971139a64908dd109830a1515ac8baac` using Git into an audit-owned temporary directory. A is the archived baseline, not rerun; B and S start from identical code with fresh experiment outputs. It builds eligibility and residual diagnostics, applies the one-line S patch, reruns EXP-003/004/006/007, counts world clipping, recreates the transcribed claims ledger, verifies the recheck and writes post-review diagnostics and hashes. It records input hashes and software versions. Results go into a new `out/recheck.*` directory (or a new path specified by `EXP017_OUT`); `EXP017_WORK` is an existing scratch parent, never a path to be deleted. The original archives are preserved.

**Reproducibility.** The original audit reported a complete second run with all 60 numerical outputs reproduced byte for byte except an edited note in `claims_audit.csv`. The post-review runner writes a SHA-256 comparison against those archives; no fresh raw-data rerun of the corrected runner is claimed here.

## Files

- `PROTOCOL.md`: the protocol, committed before any results; unchanged
- `build_inputs.py`: the eligibility list, the eligible national file (`out/work/`, 30 MB, not committed) and the masked history for EXP-004
- `world_clipping.py`, `claims.py`, `run_audit.sh`, `test_exp017.py`
- `out/eligibility.csv`, `out/world_clipping.csv`, `out/audit_patches.diff`, `out/history_national_masked.csv`, `out/claims_audit.csv`
- `out/runs/B/…` and `out/runs/S/…`: every log and CSV of the audited experiments

## Checks

`test_exp017.py` checks:

- the exact boundary-cell decomposition, including explicit counterexamples and random tables
- the eligibility and benchmark counts, keys and positive row sums where supplied
- the retained per-table values in A and B, and the exact non-bridged ΔAMI key set
- the unchanged fixed-period comparisons for retained countries
- all 47 claims, completed S entries and the B/S disagreement flags
- the world clipping threshold
- the optional post-review reference-distribution, common-scale, PCA and accounting diagnostics. Missing required archives are errors rather than silent passes.

## Open questions

- **A construction that is a probability law by design.** A boundary-augmented table that is non-negative by construction, with a separate margins node and source-based domestic and imported splits, would make information measures defined for every country-year. Results under it would be a new observation map, not a repair, and would need their own protocol.
- **Why composition matters so much.** The discovery associations rested on a particular set of economies, mostly raw-material-importing ones, including the East Asian high-growth economies. Whether that reflects a genuine regime-specific relation or a confound of catch-up growth and raw-material import dependence cannot be settled with these data. It would need a pre-registered design, which is not proposed here.
