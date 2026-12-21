# EXP-005: Pre-registered replication of the two structural growth signals on WIOD 2016

**Status: complete. Both primary hypotheses failed to replicate.** Neither result shows that the effects are zero. See *What the result does and does not show*.

## Question

EXP-004 found two associations in the Long-run WIOD national tables for 1965–2000, with country and year fixed effects:

- **H1.** A higher two-step return probability R2 went with faster mean growth over the next three years: β = +0.825 pp per s.d., wild cluster p = 0.008.
- **H2.** A rise in average mutual information (ΔAMI) went with faster growth the next year: β = +0.445 pp per s.d., wild cluster bootstrap p = 0.028.

EXP-004 reported three p-values for each, from different inference conventions. They should not be mixed:

| | Cluster-robust t (CR1, 24 clusters) | Wild cluster bootstrap (Rademacher, null imposed) | Within-country permutation |
|---|---|---|---|
| H1 (R2 → 3-year growth) | 0.002 | 0.008 | 0.004 |
| H2 (ΔAMI → next-year growth) | 0.002 | **0.028** | 0.026 |

*Erratum (21 December 2026, review in PR #5).* The first version of this README and of PR #4 gave H2's discovery p as 0.004. That value is not H2's under any of EXP-004's conventions; it is H1's permutation p. The wild cluster bootstrap p, which matches the convention of the primary test here, is 0.028. The protocol (PROTOCOL.md) does not cite a discovery p-value and is unchanged. The replication verdicts do not depend on this.

Both came from a search over many indices and lags, so both could be false positives. This experiment tests them on data the search never saw: the WIOD 2016 release, 43 countries, 2000–2014. The test follows a protocol written before the data were downloaded.

## The protocol came first

[PROTOCOL.md](PROTOCOL.md) is dated 21 December 2026. It was committed to this branch (commit `6153069`) before `NIOTS.zip` or the Socio-Economic Accounts were downloaded. It fixes the following in advance:

- the predictors, outcomes and sample rules
- the 56 → 23 sector concordance
- the standardisation
- the primary test: wild cluster bootstrap by country, Rademacher weights, null imposed, 9,999 draws, seed 20261221
- the Holm correction over H1 and H2
- the verdict rules (successful, partial, failed, contrary)
- eight secondary analyses

The protocol has not been edited since. Departures are listed under *Deviations*, and every analysis not named in the protocol is labelled exploratory.

## Primary result

![Discovery and replication estimates](out/fig_replication.png)

| | Predictor → outcome | n (countries) | β, pp per s.d. | 95% CI | wild p | Holm p | EXP-004 β | Verdict |
|---|---|---|---|---|---|---|---|---|
| H1 | R2 → mean growth t+1..t+3 | 512 (43) | **+0.905** | −1.10 to +2.91 | 0.739 | 1 | +0.825 | **failed** |
| H2 | ΔAMI → growth t+1 | 551 (43) | **−0.123** | −0.49 to +0.25 | 0.526 | 1 | +0.445 | **failed** |

Full output: `out/primary.csv` and `out/replication_log.txt`.

- **H1.** The point estimate is almost the same as in the discovery data, but the interval is four times wider and includes zero. The positive estimate also depends on one country. Dropping Malta gives β = −0.29, and the leave-one-out range is −0.29 to +1.43 (`out/leave_one_out_H1.csv`). Malta's R2 rose from 0.044 in 2000 to 0.079 in 2009 while it grew quickly.
- **H2.** The sign reverses. The interval excludes the discovery estimate of +0.445, so the original H2 effect is not consistent with these data. The leave-one-out range is −0.20 to −0.02, so it is not driven by any single country.

## Secondary analyses (declared in the protocol; they do not change the verdicts)

| Analysis | H1 β (p) | H2 β (p) |
|---|---|---|
| Native 56 industries | +0.91 (0.55) | −0.36 (0.075) |
| Domestic block of the NIOT, no import proportionality | +1.18 (0.61) | −0.07 (0.71) |
| Non-overlapping 3-year windows (2000, 03, 06, 09) | +1.01 (0.50) | – |
| Control: current growth g_t | +0.73 (0.47) | negative, n.s. |
| Control: GFCF share of final demand | +0.79 | negative, n.s. |
| Control: manufacturing share of VA | +1.15 (0.27) | negative, n.s. |
| All controls jointly | +0.61 (0.54) | negative, n.s. |
| Country-specific linear trends | **−0.84** (0.13) | negative, n.s. |
| Circular shifts of the predictor within country | p = 0.25 | p = 0.62 |
| Moving-block bootstrap (block 3) | SE 0.56, CI −0.58 to 1.60 | CI −0.33 to 0.17 |
| Pesaran CD on residuals | +0.91 (p 0.36) | +0.42 (p 0.67) |
| EXP-006 components for H1 | SELF +0.30 (0.38), RECIP −0.49 (0.41), BOUND +0.91 (0.97) | – |

**Out-of-sample forecasts** (rolling origin from 2005; `out/secondary_out_of_sample.csv`):

| | Forecasts | RMSE, country mean | RMSE, baseline (country + g_t) | RMSE, baseline + predictor | Clark–West p (one-sided) |
|---|---|---|---|---|---|
| H1 | 299 | **3.555** | 4.035 | 4.010 | 0.018 |
| H2 | 382 | **3.945** | 4.339 | 4.312 | 0.013 |

The Clark–West test says that adding the predictor improves on the declared baseline. That baseline is itself worse than the plain country mean, so the experiment shows no forecasting value. For H1 the forecast errors overlap across three-year windows, and the Clark–West variance assumes independent errors, so its p-value is too small.

The country-trend result matters for interpreting H1. Once each country has its own trend, the H1 estimate turns negative. A plausible reading is that R2 and growth share slow-moving country trends in this period, for example Malta's rapid catch-up together with its growing reciprocal trade. That is an interpretation, not a tested mechanism.

## Exploratory (not in the protocol)

- **Signed tables.** The primary (23-sector, import-proportional) version used no table with a negative cell: the 8 that had one failed the section 6 check and were excluded. The discovery data in EXP-004 did include signed tables (70 of the 283 Long-run WIOD benchmark tables have a negative cell; see EXP-008). This is a difference between the two samples, recorded here and not tested, because re-estimating the discovery regressions on a new sample would be a post-hoc search.
- **Simple 3-cycles.** In the discovery data, EXP-006 found the simple 3-cycle statistic C3 predicting 3-year growth at +2.09 (p 0.015). Here it is **−0.88 (p 0.054)** for 3-year growth and −0.89 (p 0.048) for 1-year growth. This is a contrary result, not a replication. C4 is −0.69 and −0.79 (n.s.). R2 / π(V), the return conditional on an industrial start (R2 itself is unconditional under the stationary start, see EXP-006), is +1.03 (n.s.).
- **Initial productivity.** In a model with year effects only, initial log value added per worker is +0.60 (p 0.015). See *Deviations*.

These were looked at after the primary results and are hypotheses for a future protocol, not findings.

## What the result does and does not show

- It does **not** show that the effects are zero. The H1 interval still contains the discovery estimate. The test had little power: 43 countries, 12 predictor years, and three-year outcomes that overlap.
- It **does** show that neither signal is robust enough to use. Both lose significance on new data, H1 depends on one country and reverses with country trends, and H2 changes sign.
- The 2000–2014 window includes the 2008–09 crisis. Its common shock is absorbed by the year effects, but the crisis may also change how structure relates to growth. One period cannot separate "the effect was spurious" from "the effect differs by era".
- **Status for the notes.** The EXP-004 associations should now be treated as not replicated. ΔAMI should not be described as a leading indicator. R2 is at best an open question with a wide interval, which is the same status NR-001 and NR-002 already assign it as a phenomenological descriptor.

## Deviations from the protocol

1. **Initial log VA per worker.** Section 9.4 lists this as a control. Within a country it is constant, so it is collinear with the country fixed effects and drops out of every fixed-effects model. It was therefore estimated in a year-effects-only model, which is a different model from the primary one. That estimate is reported above as exploratory.
2. **Tables failing the section 6 checks** (augmented table negative under import proportionality): AUS 2012–14, KOR 2000–03 and MLT 2012. As the protocol says, these were excluded from the primary 23-sector version (`out/table_checks.csv`). The other versions apply the same rule to their own tables, so their samples differ slightly.
3. **OECD ICIO.** As stated in the protocol (section 2), OECD ICIO was not used. A second replication on ICIO needs its own protocol and a separate source for real value-added growth.

No other analysis was added, removed or changed after the results were seen.

## Data provenance

| File | Source | Licence |
|---|---|---|
| `NIOTS.zip` | WIOD 2016 release, national input-output tables, current prices, 43 countries, 2000–2014 (Timmer, Dietzenbacher, Los, Stehrer & de Vries 2015), doi:10.34894/PJ2M1C | CC BY 4.0 |
| `Socio_Economic_Accounts.xlsx` | WIOD 2016 Socio-Economic Accounts (VA, VA_QI, EMP) | CC BY 4.0 |

Neither file is committed. Download them from the DOI. Growth is chained Laspeyres real value-added growth computed from VA (current prices) and VA_QI (volume index, 2010 = 100), aggregated over industries.

## Reproduce

Python 3.11+ with numpy, pandas, statsmodels, scipy, matplotlib and python-calamine. EXP-001, EXP-003 and EXP-004 must be in the sibling folders, because their functions are imported.

```sh
cd experiments/EXP-005-structural-growth-replication
python3 build_panel.py path/to/NIOTS.zip path/to/Socio_Economic_Accounts.xlsx out   # about 5 minutes
python3 run_replication.py out                                                       # bootstraps use seed 20261221
python3 figures.py out
python3 test_exp005.py
```

A full rerun from scratch reproduced every CSV to within 1e-9 and gave an identical log.

## Files

- `PROTOCOL.md`: the pre-registered protocol (unchanged)
- `build_panel.py`: reads the NIOTs and SEA; builds the predictors for four table versions (`p`, `n56`, `p_domrows`, `n56_domrows`), growth, and controls → `out/panel.csv`, `out/table_checks.csv`
- `run_replication.py`: primary, secondary, out-of-sample, exploratory and leave-one-out analyses
- `figures.py` → `out/fig_replication.png`
- `test_exp005.py`: checks that the concordance is a partition, that aggregation preserves totals, that the augmented table is balanced, and that the recorded estimates and Holm p-values are consistent

## Open questions

- Is H1 a trend-sharing artefact? A protocol that includes country trends in the primary model, applied to a third dataset such as OECD ICIO 1995–2020 with external growth data, would answer this.
- C3 had opposite signs in the two datasets. Is that era dependence or noise? It needs a pre-registered test before anything is said about cycles and growth.
- What power would a convincing replication need? A simulation at the discovery effect size, with this panel's dimensions, would show how informative a failure can be.
