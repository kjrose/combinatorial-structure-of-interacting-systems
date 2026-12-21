# EXP-017 protocol: data-validity and sensitivity audit of signed flow tables

**Dated 21 December 2026. Committed before any audit outcome was calculated.** This protocol fixes which tables are eligible, which results are re-examined, how they are re-examined, and how each result will be classified. Every departure after the results are seen will be reported as a deviation in the README. This file will not be edited.

This audit is separate from the corrections reviewed in PR #4. It does not modify the EXP-005 replication protocol or its verdict, which stays **failed** for both hypotheses whatever the audit finds.

## 1. Why the audit is needed

While revising EXP-008 after the review in PR #5, I found that 222 of the 900 Long-run WIOD national tables have a negative cell in their balanced boundary-augmented domestic table (EXP-003's `augmented()`). These include 70 of the 283 benchmark tables. EXP-003, EXP-004, EXP-006 and EXP-007 computed information indices, divergences and random-walk statistics on all tables, masking negative cells out of log sums or using them as signed "probabilities". This audit asks which of those results depend on the signed tables.

## 2. What was already seen before this protocol (disclosure)

Before writing this protocol I saw the following. All of them are reported in PR #4 or in this file. None is an outcome of the audit specified below.

- The list of signed tables, from EXP-008 (`invalid_tables.csv`), and the counts by country (section 4).
- The location and accounting composition of the negative cells (section 3), computed to define eligibility.
- EXP-008's revised results, which already exclude signed tables.
- EXP-006's descriptive medians on the 213 valid benchmark tables (R2 0.0513; SELF, RECIP and BOUND shares 19%, 9% and 72%). These appear in the revised EXP-006 README.
- EXP-005's primary replication sample, which contains no signed tables (its own protocol excluded them).

**No discovery regression (EXP-004, EXP-006 T3, EXP-007 V6), no EXP-003 result and no EXP-007 result has been computed on the eligible sample** or under the repair sensitivity analysis.

## 3. Economic validity is not probabilistic validity

A negative entry in an economic table is not an error.

- **Inventory changes.** Changes in inventories are negative when stocks are drawn down.
- **Margin adjustments.** The international trade and transport margin adjustment (column 49, `xMRG_int`, in `lr_wiod_niot_final.csv`) is a signed valuation correction between c.i.f. and f.o.b. import values.
- **Other items.** Net taxes, subsidies, and some final-demand components can be negative in the national accounts.

The **national tables themselves contain no negative intermediate flows and no negative value added**. That was checked: none of the 900 tables has a negative intermediate flow, value added or export entry. 166 country-years have at least one industry with negative total domestic final demand, usually from inventory drawdown.

The negative cells arise in the **derived** domestic boundary-augmented table. All 253 negative cells in the 222 tables are in the **boundary column**: the cell for domestic output of industry i delivered to final use and exports. For a retained industry i, with import share m_i = M_i / (Σ_j Z_ij + final demand_i) clipped to [0, 1], the value of that cell is

F[i, B] = exports_i + (1 − m_i) · domestic final demand_i + xMRG_int_i

where xMRG_int_i enters with the sign recorded in the data. This identity holds to 1e-11 on every negative cell.

**Where the negatives are.** By industry:

| Industry | Mining (C) | Pulp and paper (D21t22) | Coke and refined petroleum (D23) | Non-metallic minerals (D26) | Basic metals (D27t28) | Manufacturing n.e.c. (Dnec) | Financial intermediation (J) |
|---|---|---|---|---|---|---|---|
| Negative cells | 200 | 5 | 19 | 4 | 1 | 8 | 16 |

**Causes.** In 158 of the 253 cases the cause is a negative international-margin adjustment that exceeds exports plus the domestic share of final use. In the other 95, domestic final demand is negative (inventory drawdown); 79 of those also have a negative margin adjustment.

The typical case is mining in an economy that imports far more crude material than it produces. Examples are Japan, Korea, Taiwan, Italy and Belgium. Import proportionality assigns most intermediate use to imports. The remaining domestic-output residual is then small, and a negative margin adjustment or inventory drawdown pushes it below zero.

So these are **valid economic tables** that, after the repo's own construction (domestic-use split by import proportionality, margins left in the residual), do not yield a **valid probability distribution**. The audit treats them as ineligible for probability-based measures. It does not treat them as wrong data.

## 4. Eligibility rule

**Eligible table.** A country-year is eligible if its balanced augmented domestic table F, built exactly as by `augmented()` in EXP-003, has every entry finite and ≥ 0 and a positive total. There is no tolerance: any entry < 0 makes the table ineligible.

At a tolerance of 1e-6 of the total, as in EXP-005's protocol, the number of tables that would pass will be reported as a count only.

**Eligible observation.** An analysis observation is eligible if every table it uses is eligible.

- A level measure uses table t.
- A change measure, such as EXP-004's ΔAMI per year, uses t and the previous benchmark table of the same country. If that previous table is ineligible, the change is **not** bridged to an earlier eligible table. The observation is dropped. So every retained observation has exactly the same value as in the original analysis.

**Affected data** (national tables, 23 sectors, Long-run WIOD v1.1):

| Country | Ineligible years (all) | Of which benchmark years |
|---|---|---|
| JPN | 1965–2000 (36) | 29 |
| ITA | 33 years in 1965–2000 | 5 |
| FIN | 27 years in 1971–2000 | 5 |
| KOR | 1974–2000 (27) | 8 |
| CHN | 21 years in 1965–1987 | 6 |
| TWN | 20 years in 1975–2000 | 8 |
| ESP | 19 years in 1971–2000 | 1 |
| DNK | 14 years in 1967–1981 | 3 |
| BEL | 1980–1991 (12) | 3 |
| PRT | 1975, 1984–86, 2000 | 1 |
| BRA | 1979–81, 1983 | 0 |
| FRA | 1975, 1981, 1982, 2000 | 1 |
| **Total** | **222 of 900** | **70 of 283** |

The full list will be published as `out/eligibility.csv`.

**World tables.** The world-table constructions (EXP-003 section W, EXP-006 T6, EXP-007 V5, EXP-011, EXP-012) already clip negative boundary cells to zero, an explicit repair. The audit will count the clipped cells and their share of total flow in every year. If any year's clipped mass exceeds 0.1% of total flow, the world-table results of that experiment will be classified as *qualified*. Otherwise they are unaffected. World tables are not recomputed.

**Not in scope.**

- EXP-001 and EXP-002: depth and stage measures use Z, A and x, which are non-negative, and never the boundary-augmented probability table.
- EXP-009 and EXP-010: input coefficients only.
- EXP-005: its primary sample has no signed tables, and its protocol is not touched.
- EXP-008: already revised.

## 5. Results re-examined, and the original specifications

The audited scripts are the versions on the PR #4 branch at the commit this protocol is added to. They are run **unchanged** except for the eligibility mechanism below, with the same seeds (20261221), bootstrap counts, permutation counts, predictor lists, fixed effects, standardisation rules (within the analysis sample, as originally coded), sample rules (for example EXP-004's "at least 3 observations per country") and hard-coded robustness targets (EXP-004's three "hits").

| Experiment | Results re-examined | Original files |
|---|---|---|
| EXP-003 | N0, N1, N2–N3 (including leave-one-country-out R²), N4, N6: every printed number | `exp003_log.txt` and its CSVs |
| EXP-004 | Primary test; PCA; the 72-regression exploratory family (count with p < 0.05, BH q-values); robustness of the three hits (wild bootstrap, permutation, current-growth control, leave-one-country-out, split at 1982); per-country tests | `exp004_log.txt`, `exploratory_family.csv`, `robustness.csv`, `per_country.csv` |
| EXP-006 | T2, T3 (component regressions and controls), T4, T5 | `exp006_log.txt` and its CSVs |
| EXP-007 | V1–V4 and V6 (national tables) | `exp007_log.txt` and its CSVs |

**Eligibility mechanism** (the only code change):

1. EXP-003 is run on a copy of `lr_wiod_niot_final.csv` from which ineligible country-years are removed. Each of its per-table statistics depends only on its own table.
2. For EXP-004, the original full-data `history_national.csv` is used, with every table-derived column set to missing for ineligible country-years. Rows and benchmark flags are kept, so ΔAMI cannot bridge. EXP-001's outputs are used unchanged.
3. EXP-006 and EXP-007 are run on the filtered national file and read the audited EXP-003 and EXP-004 outputs.

All patches are saved as a unified diff in `out/audit_patches.diff`.

## 6. Composition versus measurement

Three versions of every result are reported:

- **A (original)**: as published on the PR #4 branch, all tables.
- **B (eligible sample)**: the original computation on eligible observations only. For an eligible table, the computation is identical to A's, so **A → B is a pure change of sample composition**. The audit reports which countries, years and observations leave, and how many clusters remain.
- **S (repair sensitivity; labelled separately)**: all tables, with negative entries of F set to zero and the table renormalised. Every measure here normalises by the table total, so renormalisation is implicit. The repaired table is no longer balanced: the walk's row-sum distribution is then not exactly stationary. **A → S is a change of measurement** on the 222 signed tables only. S is a sensitivity analysis. It never replaces B and never enters a classification on its own.

For descriptive statistics over many tables, the audit also reports the A-value restricted to the ineligible tables. This shows whether the excluded tables were atypical.

## 7. Classification rules (fixed now)

Each audited claim, taken from the READMEs of EXP-003, EXP-004, EXP-006 and EXP-007 and listed in the README's claims table, is classified by comparing B with A. These are the tolerances:

| Kind of quantity | Within tolerance if |
|---|---|
| Median, level or regression coefficient | \|B − A\| ≤ 10% of \|A\| |
| Share or proportion | \|B − A\| ≤ 2 percentage points |
| Correlation or R² | \|B − A\| ≤ 0.10 |
| Rank statement (e.g. "largest of 16") | the rank statement still holds |
| Identity or theorem | holds on all eligible tables |

The classes:

- **Survives:** same sign or direction, and within tolerance.
- **Qualified:** same sign or direction but outside tolerance. Also qualified: any claim whose scope must change because countries or periods left the sample, even if the number is within tolerance.
- **Withdrawn:** the sign or direction reverses, or the claim rested on ineligible tables (for example, a statement about a named ineligible country-year).

**Regression-based claims** (EXP-004's discovery associations and primary test, EXP-006 T3, EXP-007 V6):

- **Survives the validity check:** same sign and wild cluster bootstrap p < 0.05.
- **Qualified:** same sign and p ≥ 0.05.
- **Withdrawn:** opposite sign.

"Survives the validity check" means only that the discovery-sample association did not depend on signed tables. **It does not change EXP-005's verdict.** It is not evidence for a growth predictor, and it is not a new finding.

**No new hypotheses.** Any specification in the 72-regression family, or in EXP-006 T3 or EXP-007 V6, that becomes significant on the eligible sample is reported in the full tables. It is labelled "not a finding" and is not followed up. No specification outside the original lists is estimated.

**When S disagrees with B** in sign or direction, the claim is additionally marked "sensitive to the treatment of signed tables".

Every result is reported, whatever it shows. A lack of significance on the smaller eligible sample is reported as such and is not read as evidence of a zero effect.

## 8. Outputs

- `out/eligibility.csv`
- `out/world_clipping.csv`
- `out/audit_patches.diff`
- The A, B and S logs and CSVs of every audited experiment
- `out/claims_audit.csv`: each claim with its A, B and S values and its classification
- `README.md`: results, deviations, limitations
- `test_exp017.py`, which checks:
  - the eligibility rule
  - that eligible tables give identical values in A and B
  - the boundary-cell accounting identity
  - that no change is bridged
