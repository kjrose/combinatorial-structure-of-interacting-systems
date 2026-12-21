# EXP-007: Irreversibility and hierarchy of input-output flows

**Status: complete, exploratory.** These are descriptive measures. The growth regressions found nothing.

**Later data-validity audit ([EXP-017](../EXP-017-data-validity-audit/README.md)).** The probability interpretations below require valid nonnegative probability laws. On 678 eligible national tables, the monotonicity theorem and the null growth result survive; irreversibility remains largely redundant (R² 0.95), while internal gradient share is less distinct than originally reported (R² 0.27 → 0.40, qualified). MacKay incoherence R² changes from 0.78 to 0.85. The 1990–95 country comparisons shrink from 16 to 11; Canada's values are unchanged. The historical results are preserved as A outputs, not valid divergences on signed tables. See EXP-017 for the completed disposition ledger and post-review recheck status.

## Question

NR-002 treats a table as a joint distribution, and its indices ignore direction. A table that is symmetric (P = Pᵀ) has no direction at all. This experiment measures two things:

- how far each table is from symmetric (irreversibility)
- how much of its net flow lines up with a single upstream-to-downstream ordering (hierarchy)

It then asks whether either is a new dimension or a re-expression of indices the repo already has.

## Measures

- **Symmetrised irreversibility.** σ = KL(P‖M) + KL(Pᵀ‖M) = 2 KL(P‖M), with M = (P + Pᵀ)/2 (a Jensen–Shannon form).
  - It is always finite, lies between 0 and 2 log 2, and is zero exactly when P is symmetric.
  - **It never increases under coarse-graining** applied to both ends, by the data-processing inequality.
- **Mutual-support KL**, KL(P‖Pᵀ) restricted to cells where both directions are positive, is a secondary measure. The unrestricted KL(P‖Pᵀ) is the usual entropy-production form, but it is infinite in 31.9% of tables because of one-way flows. The restricted version is **not** monotone under aggregation, so it is not the headline.
- **Hodge gradient share.** D = P − Pᵀ is the net flow. Its least-squares gradient part is (h_i − h_j) with h = row means of D, on the complete graph. The gradient share is ‖grad‖² / ‖D‖².
- **MacKay–Johnson–Sansom trophic levels** h solve Λh = s_in − s_out. Incoherence is F0 = Σ w_ij (h_j − h_i − 1)² / Σ w_ij.

## Identities found and checked

1. **A balanced augmented table has no gradient part.** Every node's inflow equals its outflow, so the net flow D has zero divergence, and on the complete graph the least-squares potential is h = row means of D = 0. Hierarchy therefore cannot be measured on the augmented table. All hierarchy results below use the **internal** n × n block. The largest gradient share over 900 augmented tables is 1.3e-31.
2. **Irreversibility is monotone.** It falls along 23 → 12 → 6 → 3 sectors in all 900 tables. Medians: 0.1327, 0.0851, 0.0385, 0.0163.

**Signed tables (added after the review in PR #5).** 222 of the 900 tables, including 70 of the 283 benchmarks, have a negative cell (EXP-008). For those tables the irreversibility number is not a divergence of a probability law, because negative cells were dropped from the log sums. The monotonicity statement is a theorem only for the 678 valid tables. It also happened to hold numerically for the signed ones, which proves nothing about them. Identity 1 is algebraic and holds for signed tables too. The descriptive results below include signed tables and are scheduled for a validation pass (proposed EXP-017).

`test_exp007.py` also checks that:

- the measure is zero exactly for symmetric tables and bounded by 2 log 2
- monotonicity holds on random balanced tables and random partitions
- pure potential flow has gradient share 1
- a pure cycle has gradient share 0
- a chain has F0 = 0 with unit level steps

## Results (Long-run WIOD v1.1, 283 benchmark tables)

**Does the family add a dimension? (V3)** R² of each measure on the 11 existing indices of EXP-003 and EXP-004:

| Measure | R² on existing indices | Reading |
|---|---|---|
| Irreversibility | **0.95** | Redundant. Spearman with augmented AMI 0.79, with domestic depth 0.76. |
| MacKay incoherence | 0.78 | Mostly redundant. |
| Internal gradient share | **0.27** | A new dimension. |

The participation ratio of the index set rises from 2.75 to 3.38 when the three are added.

**Canada 1990 → 1995 (V4).**

![Internal gradient share](out/fig_gradient_share.png)

| Measure | 1990 | 1995 | Rank of the 1990→1995 change, of 16 countries |
|---|---|---|---|
| Internal gradient share | 0.187 | 0.328 | rise ranked 1 |
| Irreversibility | 0.157 | 0.113 | fall ranked 3 |

Canada's domestic interindustry net flows became much more consistent with a single ordering, while the table as a whole became more symmetric. **Caveat:** most countries' data source changes between 1990 and 1995 (EXP-001), so the jump mixes economic change with source change. EXP-008 shows that source changes inflate structural change in general.

**World (V5).**

- Irreversibility of the 598-node world table rose from 0.200 (1965) to 0.232 (1980), then fell to 0.175 (2000).
- The internal gradient share of the world table is tiny, about 0.01, because most world net flow is circulation rather than ordering.

**Growth (V6, exploratory).** No measure predicts growth one or three years ahead. All BH q ≥ 0.58. The largest effect is irreversibility on 1-year growth: +0.90, p 0.10.

## Interpretation

- **Irreversibility is mostly another view of depth and mutual information.** It is worth keeping only because it is the one direction-aware index that provably behaves well under aggregation.
- **The gradient share of internal net flow is the new quantity here.** It is a candidate for NR-004's "orientation" idea, but it carries no growth signal, and its largest movements coincide with source changes.
- A higher gradient share means **net** flows line up with a ranking. It says nothing about gross flows or about any production cycle.

## Literature

- **MacKay, Johnson & Sansom (2020)**, "How directed is a directed network?", R. Soc. Open Sci. 7:201138, doi:10.1098/rsos.201138. Trophic levels and incoherence for any directed network, including production networks.
- **Helmholtz–Hodge decomposition of economic flows** is established:
  - Sada & Ikeda (2021), PLOS ONE, doi:10.1371/journal.pone.0255698, on the WIOD 2000–2014 value-added network, where circular flow gives an integration index
  - Japanese firm-level transaction networks (Applied Network Science 2019, doi:10.1007/s41109-019-0202-8)
  - de Jonge, Pijpers & Mandjes (2025), Chaos, doi:10.1063/5.0270180, on production chains
  - All build on HodgeRank (Jiang, Lim, Yao & Ye 2011).
- **Entropy production and broken detailed balance in directed networks:** Nartallo-Kaluarachchi et al. (2024), Phys. Rev. E 110:034313 (arXiv:2402.19157). It links network hierarchy to entropy production.
- The measures here are applications of these tools. The only claim specific to this experiment is the observation that balanced augmented tables are divergence-free, which is immediate and not new.

## Data, reproduction, files

- **Data.** Long-run WIOD v1.1 national tables and converted world table (doi:10.34894/A7AXDN). Not committed.
- **Software.** Python 3.13, numpy, pandas, statsmodels.
- **Run:**

  ```sh
  python3 exp007.py path/to/lr_wiod_niot_final.csv path/to/wiot_cur.parquet out
  python3 figures.py out
  python3 test_exp007.py
  ```

  It runs in under a minute, with no randomness. The rerun reproduced all CSVs exactly.
- **Outputs:** `measures_all_tables.csv`, `V3_spearman.csv`, `V4_change_1990_1995.csv`, `V5_world.csv`, `V6_growth_exploratory.csv`, `exp007_log.txt`, `fig_gradient_share.png`.

## Open questions

- What is the gradient share on the WIOD 2016 tables (2000–2014), where there is no source break? That is the clean test of whether Canada's 1995 jump is real.
- Should the Hodge decomposition be weighted by gross flow? It would then use the observed graph rather than the complete one, as Sada & Ikeda do.
- Is there an aggregation inequality for the gradient share? It is not monotone in general, and that has not been checked here.
