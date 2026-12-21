# EXP-003 — The NR-001 and NR-002 measures on real input-output tables

Experiment for [NR-001](../../negative-results/NR-001-ami-and-cascade-loss/README.md) and [NR-002](../../negative-results/NR-002-dimensional-collapse/README.md), using the same data as [EXP-001](../EXP-001-lrwiod-national-depth/README.md) and [EXP-002](../EXP-002-lrwiod-global-depth/README.md). Working draft, 21 December 2026.

**Later data-validity audit ([EXP-017](../EXP-017-data-validity-audit/README.md)).** The historical national results below used all tables; 222 of 900 augmented domestic tables (70 of 283 benchmarks) are signed and are not probability laws. The audited eligible sample contains 678 tables (213 benchmarks). The balanced-table identities and walk interpretations require their stated probabilistic domain. In the eligible sample, the AMI–two-step-return correlation is +0.028 (original +0.230); the mean-depth/HEM LOCO R² is 0.951 (original 0.933), and information-index LOCO R² remains weak (maximum 0.092). The 1990–95 comparison now covers 11 countries, not 16. See EXP-017 for dispositions and the post-review residual recheck status. The tables and figures below are preserved as the historical version A, not asserted as valid probability measurements on the signed observations.

## Question

NR-001 and NR-002 prove what AMI and the ascendency family **cannot** determine in principle. They explicitly leave open whether the indices are useful in practice, as descriptions of real economies or as heuristics within a defined family of systems. This experiment computes every NR-001 and NR-002 quantity for all 900 national tables (25 countries, 1965–2000) and all 36 world tables, and tests them against two explicitly stated failure rules, as NR-001 requires.

## Short answer

- **As a heuristic for cascade loss: no.** Out of sample, no information index predicts either loss rule across countries (leave-one-country-out R² between −0.32 and +0.04). Within a single country over time, AMI and relative ascendency do move with a low-threshold cascade (Spearman 0.55–0.57), but that relationship does not transfer between countries.
- **As a phenomenological descriptor: yes, with care.** The indices are smooth, reproducible and show a strong common trend: flows in the world table became steadily less specialised from 1965 to 2000 (relative ascendency −7%, Spearman with year −0.92). That trend is not depth and not displacement; it is a separate regularity.
- **Practically, the family is small.** On these tables the whole NR-002 vector is economy size plus two numbers, and three of its "different" indices are exactly one.

## Data and conventions

National tables: `lr_wiod_niot_final.csv` (EXP-001), 23 sectors; 283 benchmark country-years are used for inference, all 900 for the history files. World tables: `wiot_cur.parquet` from EXP-002's conversion, 598 region-sectors.

NR-002 requires one flow table for every index. The table used here is the **balanced, boundary-augmented domestic table**: 23 industries plus one boundary node, with domestic intermediate flows (import proportionality, as in EXP-001), domestic output to final use (including exports) into the boundary, and value added plus imported inputs out of it. On eligible tables with positive row sums, row and column sums agree, so NR-001's walk is well defined. Self-supply is admissible, so the maximum AMI at these margins is H(r) and η = I/H(r) exactly. The internal-only block (no boundary) is reported alongside to show how much the convention matters.

**Failure rules** (stated, as NR-001 requires; neither is claimed to be realistic):

- **HEM** (hypothetical extraction): delete industry k entirely, recompute output from the remaining final demand with the domestic Leontief inverse; loss is the fall in total output. Linear and demand-driven.
- **CASC(θ)** (threshold cascade): industry k fails; any industry whose failed domestic suppliers account for at least θ of its domestic intermediate inputs fails; repeat. Loss is the output share of failed industries. Imports never fail. θ = 0.2, 0.3, 0.4.

Both are averaged over a uniformly chosen initial failure.

## Results

### N0. NR-002 on real tables

- The identities A + C = T·S and Φ = T·S − 2A hold on all 900 tables to 2·10⁻¹⁶.
- **The extensive indices measure the size of the economy.** Across benchmark tables, Spearman correlations with total throughput T are 0.994 for ascendency, 0.999 for development capacity and 0.999 for overhead. T spans 60,000 to 30 million (US$ million).
- **Relative ascendency, margin-normalised AMI and robustness are one index on balanced tables.** With r = c and self-supply admissible, H = 2H(r) − I and I_max = H(r), so

  α = η / (2 − η)

  exactly (maximum error 6·10⁻¹⁷ over 900 tables). Every α is below 1/e (maximum 0.164), where robustness −α log α is increasing, so all three rank tables identically. This is stronger than NR-002's Proposition 1: it holds **across** tables with different margins, given this convention.
- **Convention matters.** AMI on internal flows only and on the augmented table have Spearman 0.84 across tables; relative ascendency 0.84. NR-002's warning against mixing conventions has real consequences.

### N1. NR-001 on real tables

Median over benchmark tables of AMI of the k-step endpoint table, and of the internal return probability:

| k | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| AMI(P_k) | 0.493 | 0.111 | 0.033 | 0.011 | 0.004 | 0.001 |
| Return probability R_k | 0.069 | 0.052 | 0.029 | 0.036 | | |

Real walks mix quickly (median second eigenvalue 0.60), so the multistep AMI profile NR-001 considered carries almost nothing beyond k = 3. Return probabilities, NR-001's identity-preserving alternative, stay between 0.02 and 0.11 and are nearly unrelated to AMI (Spearman 0.23 between one-step AMI and two-step return).

### N2–N3. Do the indices track the loss rules?

Losses across benchmark tables (median, range): HEM 0.066 (0.054–0.087); CASC(0.3) 0.087 (0.045–0.182).

![Leave-one-country-out R² by predictor](out/fig4_heuristic_value.png)

Leave-one-country-out R² of one-predictor linear fits (`out/N3_loco_r2.csv`):

| Predictor | HEM | CASC(0.3) |
|---|---:|---:|
| Mean domestic depth (gross output / boundary input) | 0.93 | −0.00 |
| Mean depth + AMI | 0.93 | 0.08 |
| Second eigenvalue of the walk | 0.76 | −0.03 |
| Spectral radius of domestic coefficients | 0.74 | −0.00 |
| Median largest-supplier share | 0.30 | −0.03 |
| Three-step return probability | 0.26 | −0.08 |
| Two-step AMI | 0.01 | 0.04 |
| AMI | −0.04 | −0.05 |
| Relative ascendency (= η, robustness ranking) | −0.17 | 0.02 |
| Overhead | −0.32 | −0.06 |

- **Linear extraction loss is a depth quantity.** Mean depth predicts it almost perfectly out of sample. This is close to mechanical: both are linear functionals of the same Leontief inverse. AMI adds nothing to it.
- **Nothing predicts the threshold cascade across countries**, including depth, spectral measures and every information index. Threshold cascades depend on which specific links cross θ, which whole-table statistics discard.
- **Within a country, there is some association.** With country means removed, AMI and relative ascendency have Spearman 0.57 and 0.55 with CASC(0.2), and overhead −0.59 (`out/N2_spearman_within.csv`). Higher specialisation goes with larger low-threshold cascades over a country's own history. This is the "explicitly defined family" NR-001 allowed for; it is a descriptive correlation, not a portable predictor.

### N4. History, Canada, US and Mexico

Benchmark years, augmented domestic table (`out/history_national.csv` has all years and all indices):

| | 1971 | 1981 | 1986 | 1990 | 1995 | 2000 |
|---|---:|---:|---:|---:|---:|---:|
| CAN AMI | 0.497 | 0.507 | 0.485 | 0.480 | 0.452 | 0.442 |
| CAN relative ascendency | 0.115 | 0.116 | 0.112 | 0.112 | 0.105 | 0.102 |
| CAN CASC(0.3) loss | 0.168 | 0.170 | 0.167 | 0.123 | 0.089 | 0.087 |
| USA AMI | 0.510 (1970) | 0.514 (1980) | 0.496 (1985) | 0.470 | 0.447 | 0.433 |

Canada's domestic threshold-cascade loss roughly halved between 1986 and 1995. Under this rule imports never fail, so displacing suppliers abroad mechanically lowers measured domestic cascade exposure while raising exposure to foreign suppliers that the rule ignores. The measure is behaving exactly as defined; the definition, not the economy, makes Canada look safer.

### N6. AMI does not see the displacement

Per-year change from 1990 (or the last earlier benchmark) to 1995 (`out/N6_change_1990_1995.csv`): Canada had the largest fall in domestic share of stages of 16 countries (−2.11 pp a year) but ranks 8th of 16 on AMI change (−0.0056 a year). Across countries the two changes are negatively related (Spearman −0.52): Belgium had the largest AMI fall while its domestic share rose. The displacement found in EXP-001 and EXP-002 is invisible to the information indices.

### W. World history

![World mean depth and relative ascendency, 1965-2000](out/fig5_world_history.png)

Every year of the world table (`out/history_world.csv`): relative ascendency fell from 0.175 (1965) to 0.163 (2000), with Spearman −0.92 against the year; AMI fell from 1.18 to 1.14. Mean depth (gross output over final demand) moved with the oil shocks and ended 2.5% higher. The two are nearly unrelated over time (Spearman 0.17). The steady de-specialisation of flows is a real, smooth regularity of this database; whether it reflects the economy or the construction of the 23-sector tables (for example the growing weight of services, whose flows are diffuse) is untested.

## Interpretation for the programme

| Measure | Proven limits (notes) | Behaviour on real tables |
|---|---|---|
| AMI, ascendency family | Cannot determine cascade loss (NR-001); collapse to one coordinate at fixed margins (NR-002); classification-dependent (NR-003) | Size plus two coordinates; α = η and robustness exactly; no portable predictive value for either loss rule; smooth common downward trend; some within-country association with low-threshold cascades |
| Return probabilities | Determine loss in permutation networks (NR-001) | Weakly related to AMI; modest out-of-sample value for linear loss (R² 0.26 at k = 3), none for cascades |
| Mean depth, spectral radius | Mean depth is an aggregate (memo, Prop. 4.1) | Near-perfect proxy for linear extraction loss; no value for threshold cascades |
| Location of stages (EXP-001/002) | Displacement theorem (memo section 6) | Picks up the Canadian 1990–1995 change that AMI misses |

## What has not been run

- Statistics Canada's annual Link-1961 tables (annual Canadian structure through 1986–1995, finer sectors).
- The tariff dose-response design with Trefler's industry tariff cuts (the only route to causal claims).
- Feasible depth and production clutters (memo section 7): these need recipe or substitution data that input-output tables do not contain.
- Loss rules with substitution or imports that can fail. Both rules here are deliberately simple; NR-004 explains why realised tables cannot choose between richer rules.

## Reproduction

Requires EXP-001 to have been run (it imports `depth.py` and reads its `out/country_year_measures.csv`) and EXP-002's conversion of the current-price world table. From this folder:

```sh
python3 exp003.py path/to/lr_wiod_niot_final.csv path/to/wiot_cur.parquet out
python3 figures003.py out
```

Runtime about 25 seconds. `exp003.py` reproduces `out/exp003_log.txt`.
