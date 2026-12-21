# EXP-017: Data-validity and sensitivity audit of signed flow tables

**Status: complete. The audit follows [PROTOCOL.md](PROTOCOL.md), committed (d6a0020) before any audit outcome was calculated.** It is kept separate from the corrections reviewed in PR #4. It does not change the EXP-005 replication protocol or its verdicts: both hypotheses **failed**, and the contrary signs stand.

## Summary

About a quarter of the Long-run WIOD national tables are valid economic tables but not valid probability distributions, once the repo builds its boundary-augmented domestic table. Repeating the original analyses on eligible tables only (protocol version **B**) shows:

- **Most descriptive and mathematical results survive.** Of 47 audited claims, 27 survive (including 2 null results that stay null) and 15 are qualified, mostly because the country set shrinks from 16 to 11.
- **The discovery growth associations do not survive in their original strength.** On eligible tables:
  - **H1**, two-step return → mean growth over the next 3 years: +0.825 (wild p 0.008) becomes **+0.063 (p 0.768)**.
  - **H2**, change in AMI → next-year growth: +0.445 (p 0.028) becomes **+0.192 (p 0.307)**.
  - **No exploratory regression survives the Benjamini–Hochberg correction.** The 4 survivors become 0, and the smallest q rises from 0.044 to 0.509.
- **The cause is sample composition, not measurement.** Every retained observation has exactly its original value. Zeroing the negative cells instead (sensitivity version **S**) reproduces the original estimates almost exactly. The associations were carried by which countries enter the sample, above all Japan, Korea and Taiwan, together with Italy, Finland and part of China's series, which leave the eligible sample.
- **Three claims are withdrawn.** Their signs reverse, or they rested on ineligible tables:
  - "four exploratory regressions survive BH"
  - EXP-006's association of growth with the conditional return R2/π(V)
  - EXP-006's SELF association in the joint and controlled models
- **Simple-cycle associations did not depend on signed tables** (C3 +1.80, p 0.022; C4 +1.65, p 0.038). This does not revive them: they reversed sign in the replication data (EXP-005). They are not findings.

## 1. What a negative cell means

**Negative entries are not data errors.** Changes in inventories are negative when stocks are drawn down. The international trade and transport margin column (`xMRG_int`, column 49) is a signed c.i.f./f.o.b. valuation adjustment. Neither is a mistake.

**The national tables themselves have none of the problematic negatives.** No intermediate flow, value added or export entry is negative in any of the 900 tables. 166 country-years have at least one industry with negative total domestic final demand, from inventory drawdown.

**The negative cells appear only in the repo's derived table.** All 253 negative cells, in 222 tables, sit in the boundary column of the augmented domestic table: domestic output delivered to final use and exports. For industry i, with import share m_i taken by proportionality,

F[i, B] = exports_i + (1 − m_i) · domestic final demand_i + margin adjustment_i

This identity is exact; `test_exp017.py` checks it.

**Where they occur.**

- **By industry:** 200 of the 253 are mining (C). The rest: coke and refined petroleum (19), financial intermediation (16), manufacturing n.e.c. (8), pulp and paper (5), non-metallic minerals (4), basic metals (1).
- **By country:** they are concentrated in economies that import far more crude material than they produce.
- **By cause:** in 158 cells a negative margin adjustment exceeds the domestic residual. In 95 cells domestic final demand is negative; 79 of those also have a negative margin adjustment.

**Conclusion.** These are **valid economic tables**. After domestic use is split by import proportionality, with margins left in the residual, they do not give **valid probability distributions**. Information indices, divergences and walk "probabilities" are undefined for them. Depth and Leontief measures (EXP-001 and EXP-002) do not use this table and are unaffected.

**A better construction is open.** One could allocate margins to their own boundary category, or split domestic and imported use from source data rather than proportionally. That would be a modelling change and is not attempted here (see *Open questions*).

## 2. Eligibility and what left the sample

**Rule.** A table is eligible if its augmented domestic table has no negative entry. There is no tolerance; none of the 222 would pass even a 1e-6 tolerance. Changes are not bridged across an ineligible table.

**Counts.** 678 of 900 tables are eligible, and 213 of 283 benchmark tables (`out/eligibility.csv`).

| | Original | Eligible |
|---|---|---|
| EXP-004 sample | 258 benchmark country-years, 24 countries | 193 country-years, 19 countries |
| H1 sample (n) | 210 | 155 |
| H2 sample (n) | 234 | 173 |

- **Countries that leave EXP-004 entirely:** Japan (28 observations), Korea (7), Taiwan (7), Italy (6) and Finland (5). They are ineligible in every benchmark year, or keep too few eligible years for EXP-004's rule of at least 3 observations. China loses 6 of its 19 observations, Belgium and Denmark 3 each.
- **Countries that leave EXP-003's 1990–95 comparisons:** JPN, KOR, ITA, TWN and BEL, which takes those comparisons from 16 countries to 11.

**World tables are unaffected.** The world-table experiments clip negative boundary cells to zero. The clipped mass is at most 0.013% of total flow in any year (current prices) and 0.005% (previous-year prices), far below the 0.1% trigger in the protocol (`out/world_clipping.csv`).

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
| Per-country tests surviving BH | none | none | – | survives |

**Reading.**

- **Applying the protocol's rule.** H1 and H2 are *qualified*: same sign, wild p ≥ 0.05. The point estimates shrink by 92% and 57%.
- **What this shows.** The discovery associations, which already failed the independent replication, were not robust within their own discovery data to the restriction to valid probability tables. The audit does not show that the effects are zero. It shows that the evidence for them depended on which economies were measurable.
- **The permutation p-value.** On the eligible sample, the within-country permutation p for the AMI-level primary test is 0.001, while the pre-specified wild bootstrap p is 0.317. With 19 clusters the two can disagree. The protocol makes this a reported number, not a finding, and it is not followed up.
- **Other new significant results.** In the 72-test family on the eligible sample, 7 tests have p < 0.05 and none survives BH. None is a finding.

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

- **S agrees with A** on every claim in sign and to within the protocol's tolerances. So no claim is marked "sensitive to the treatment of signed tables".
- **The measurement effect is tiny; the composition effect is large.** Measurement is the A → S comparison; composition is A → B.
- **S breaks balance.** The repaired tables are not balanced, so two balance-dependent identities fail slightly under S, as expected:
  - α = η/(2 − η) has a maximum error of 1.9e-4
  - the divergence-free gradient identity has a maximum of 1.1e-4

## 4. Deviations from the protocol

1. **Null results under the regression rule.** The protocol's regression rule ("survives if same sign and wild p < 0.05") was written for positive associations. Two audited regression claims are *null* claims: EXP-004's primary test and EXP-007's "no growth signal". For these I applied the evident analogue: the claim survives if it is still null under its original inference. They are labelled "survives (null)" so the departure is visible.
2. **Inference for EXP-007 V6.** EXP-007 V6 reported only cluster-robust p-values and BH q, so those are used. It has no wild bootstrap, and none was added.
3. **Hard-coded log labels.** Some log headers are hard-coded text, for example "283 benchmark tables" in EXP-006 T2 and "900 tables" in EXP-007 V1. In the B runs they describe the eligible sample, as the sample sizes printed beside them show. The code was not edited to change the labels.

Nothing else was added, removed or changed after results were seen.

## 5. Implications

**Withdraw:**

- the statement that four exploratory regressions survive BH in EXP-004
- EXP-006's associations of growth with R2/π(V) and with SELF (joint and controlled models)

**Qualify:**

- **EXP-004 H1 and H2 (discovery):** "did not depend on measurement of signed tables, but depended on sample composition. On eligible tables β is +0.06 and +0.19, not significant."
- **Comparisons across 16 countries:** restate them as across 11.
- **EXP-007's gradient share:** "partly new" rather than "a new dimension".

**Unchanged:**

- EXP-005's failed replication and contrary signs
- all mathematical identities
- the Canadian descriptive results
- the world-table results
- EXP-008 to EXP-012, beyond their own PR #4 revisions

**Proposed follow-ups:**

- Update EXP-004's README with a pointer to this audit.
- Update the synthesis (PR #5) and NR-005. Corrections for NR-005 have been sent to its author separately, not committed to its branch.

## Reproduce

Needs Python 3.13 with numpy, pandas, statsmodels, scipy, matplotlib and pyarrow; the Long-run WIOD national file; and EXP-002's converted world tables. From this folder:

```sh
sh run_audit.sh path/to/lr_wiod_niot_final.csv path/to/wiot_cur.parquet path/to/wiot_pyp.parquet   # about 20 minutes
python3 test_exp017.py
```

**What the script does.** It copies the experiments tree to a temporary directory three times (A, B, S), builds the eligibility inputs, applies the one-line S patch (`out/audit_patches.diff`), runs EXP-003, EXP-004, EXP-006 and EXP-007 in B and S, counts world-table clipping, and writes the claims table.

**Reproducibility.** A complete second run with `run_audit.sh` reproduced all 60 outputs byte for byte. The only exception is `claims_audit.csv`, in which one note was edited between the two runs; its numbers are unchanged.

## Files

- `PROTOCOL.md`: the protocol, committed before any results; unchanged
- `build_inputs.py`: the eligibility list, the eligible national file (`out/work/`, 30 MB, not committed) and the masked history for EXP-004
- `world_clipping.py`, `claims.py`, `run_audit.sh`, `test_exp017.py`
- `out/eligibility.csv`, `out/world_clipping.csv`, `out/audit_patches.diff`, `out/history_national_masked.csv`, `out/claims_audit.csv`
- `out/runs/B/…` and `out/runs/S/…`: every log and CSV of the audited experiments

## Checks

`test_exp017.py` checks:

- the boundary-cell accounting identity, on random tables
- the eligibility counts
- that the 678 eligible tables have identical per-table values in A and B
- that no change is bridged (every retained ΔAMI equals its original value, and no ineligible country-year appears in the B sample)
- that the claims table is complete
- that world clipping is below the trigger

## Open questions

- **A construction that is a probability law by design.** A boundary-augmented table that is non-negative by construction, with a separate margins node and source-based domestic and imported splits, would make information measures defined for every country-year. Results under it would be a new observation map, not a repair, and would need their own protocol.
- **Why composition matters so much.** The discovery associations rested on a particular set of economies, mostly raw-material-importing ones, including the East Asian high-growth economies. Whether that reflects a genuine regime-specific relation or a confound of catch-up growth and raw-material import dependence cannot be settled with these data. It would need a pre-registered design, which is not proposed here.
