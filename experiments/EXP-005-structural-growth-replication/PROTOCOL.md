# EXP-005 replication protocol

Written and committed on 21 December 2026, before the replication data were downloaded or inspected. Any analysis not specified here is exploratory and is reported as such. This file is not to be edited after results are seen; amendments, if any, go in a separate dated section at the end with reasons.

## 1. Purpose

EXP-004 searched 72 specifications on the Long-run WIOD (1965–2000) and found two candidate within-country associations between network structure and subsequent real growth. This experiment tests both once, on data not used to find them.

## 2. Replication data

- **Primary:** WIOD 2016 release (Timmer et al. 2015; doi:10.34894/PJ2M1C, CC BY 4.0), files `NIOTS.zip` (national input-output tables, current prices, 43 countries, 2000–2014, 56 industries, with domestic and imported intermediate use reported separately) and `Socio_Economic_Accounts.xlsx` (industry value added at current prices and volume indices, employment).
- **Overlap with the discovery data:** the Long-run WIOD ends in 2000. Year 2000 is in both; it can enter the replication only as the base year of a change (H2) or as a predictor year (H1). No observation used in EXP-004's estimation is reused.
- **OECD ICIO:** not used in this protocol. A second replication on OECD ICIO would need a separate protocol, because real value-added growth is not distributed with the tables.

## 3. Predictors (reproducing EXP-003 and EXP-004 definitions)

For each country and year, build the balanced, boundary-augmented **domestic** flow table exactly as `augmented()` in EXP-003:

- Total intermediate use Z = domestic + imported intermediate use (the NIOT's two blocks summed), gross output x.
- Import share of each product m_i = imports_i / (intermediate use_i + domestic final use_i), with domestic final use = household, non-profit, government consumption, gross fixed capital formation and inventory change. Domestic coefficients a^d_ij = (1 − m_i) a_ij (import proportionality, as in EXP-001 and EXP-003).
- One boundary node B: F[i,B] = x_i − Σ_j Z^d_ij; F[B,j] = x_j − Σ_i Z^d_ij; F[B,B] = 0.

**Primary sector classification:** the 56 WIOD 2016 industries aggregated to the 23 Long-run WIOD sectors by the fixed concordance in section 10, chosen before seeing any data, so that classification is as close as possible to EXP-004 (NR-003 shows these statistics depend on classification).

- **P1, two-step return probability:** R2 = Σ_{i≠B} π_i (Q²)_ii, with Q = F row-normalised and π = row sums of F over total flow, exactly EXP-003's `return_k2`. The boundary node is admissible as an intermediate state, as in EXP-003.
- **P2, change in AMI:** ΔAMI_t = I(F_t) − I(F_{t−1}), where I is EXP-003's AMI of the same table. All WIOD 2016 years are annual, so ΔAMI is a one-year change. (In EXP-004 it was a per-year change over gaps of one to five years.)

## 4. Outcomes

Real value-added growth of country c in year t:

g_{c,t} = Σ_i VA_{c,i,t−1} · (VA_QI_{c,i,t} / VA_QI_{c,i,t−1}) / Σ_i VA_{c,i,t−1} − 1,

with VA at current prices and VA_QI the SEA volume index, summed over the 56 industries (a chained Laspeyres volume index, the same concept as EXP-004's value added at previous-year prices). Industries with missing or zero VA_QI in either year are dropped from both numerator and denominator for that year. Growth is in percentage points.

- **H1 outcome:** mean of g_{c,t+1}, g_{c,t+2}, g_{c,t+3} (predictor years 2000–2011).
- **H2 outcome:** g_{c,t+1} (predictor years 2001–2013).

## 5. Primary hypotheses

| | Predictor | Outcome | Expected sign | EXP-004 estimate |
|---|---|---|---|---|
| H1 | z(R2) | 3-year mean growth | positive | +0.83 pp per s.d. |
| H2 | z(ΔAMI) | next-year growth | positive | +0.45 pp per s.d. |

Model for each: outcome = country effects + year effects + β·z(predictor) + error, ordinary least squares.

## 6. Sample

- All 43 WIOD 2016 countries; the Rest of World model is excluded.
- A country-year enters if the predictor and the outcome are both defined and the table passes: all gross outputs nonnegative, total gross output positive, and the augmented table nonnegative after clipping entries below zero of magnitude under 10⁻⁶ of total flow. Country-years that fail any check are excluded and listed.
- Countries with fewer than three remaining observations are excluded.

## 7. Standardisation

Predictors are z-scored (mean 0, standard deviation 1) over the analysis sample of each hypothesis, as in EXP-004. For out-of-sample analyses (section 9), scaling is fitted on training observations only.

## 8. Inference and decision rules

- **Primary test:** wild cluster bootstrap by country, Rademacher weights, null imposed, 9,999 draws, seed 20261221, two-sided p-value for β.
- **Multiplicity:** Holm correction over H1 and H2.
- **Successful replication** of a hypothesis: Holm-adjusted p < 0.05 and β positive.
- **Partial replication:** β positive with unadjusted wild p < 0.10, or Holm p < 0.05 in the primary model but the effect reverses sign in either secondary classification (native 56 sectors) or the domestic-rows version (section 9).
- **Failed replication:** neither of the above. A failure is not evidence that the effect is zero; the 95% interval will be reported and compared with the EXP-004 estimate.
- **Contrary result:** β negative with Holm p < 0.05.

## 9. Secondary analyses (declared now; they do not change the verdict in section 8)

1. Native 56-industry classification.
2. Domestic flows taken directly from the NIOT domestic block instead of import proportionality.
3. Non-overlapping three-year windows for H1 (predictor years 2000, 2003, 2006, 2009).
4. Controls, one set at a time and jointly: current growth g_{c,t}; log value added per person employed in the first available year (SEA); gross fixed capital formation share of final demand; manufacturing share of value added; country-specific linear trends.
5. Temporal-dependence-preserving inference: circular shifts of the predictor series within country (all shifts), and a moving-block bootstrap within country (block length 3).
6. Cross-country residual dependence: Pesaran's CD statistic on the residuals of the primary models.
7. Out-of-sample forecasting: rolling-origin forecasts, training on all years up to t and predicting the outcome for years after t, for t = 2005 to the last possible year. Baselines: (a) each country's training-sample mean growth; (b) (a) plus current growth. Augmented: baseline plus the predictor. Scaling fitted on training data only. Evaluation by root mean squared error and the Clark–West test of equal predictive accuracy for nested models.
8. The EXP-006 decomposition of R2 into self-supply, reciprocal and boundary-mediated parts, each as a predictor of the H1 outcome.

## 10. Classification concordance (WIOD 2016 code → Long-run WIOD sector)

| Long-run WIOD sector | WIOD 2016 codes |
|---|---|
| AtB | A01, A02, A03 |
| C | B |
| D15t16 | C10-C12 |
| D17t19 | C13-C15 |
| D21t22 | C17, C18, J58 |
| D23 | C19 |
| D24 | C20, C21 |
| D25 | C22 |
| D26 | C23 |
| D27t28 | C24, C25 |
| D29 | C28, C33 |
| D30t33 | C26, C27 |
| D34t35 | C29, C30 |
| Dnec | C16, C31_C32 |
| E | D35, E36 |
| F | F |
| G | G45, G46, G47 |
| H | I |
| I60t63 | H49, H50, H51, H52 |
| I64 | H53, J61 |
| J | K64, K65, K66 |
| K | J62_J63, L68, M69_M70, M71, M72, M73, M74_M75, N |
| LtQ | E37-E39, J59_J60, O84, P85, Q, R_S, T, U |

ISIC Rev. 4 and Rev. 3 do not map one to one; this concordance is approximate, and secondary analysis 1 (native 56 industries) checks its influence.

## 11. Reporting commitments

- Both hypotheses are reported whatever the outcome, with estimates, intervals, p-values and the EXP-004 estimates side by side.
- Null and contrary results are given the same prominence as positive ones.
- Any analysis not listed in sections 5–9 is labelled exploratory.
