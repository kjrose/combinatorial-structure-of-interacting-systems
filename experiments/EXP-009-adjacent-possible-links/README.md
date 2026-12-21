# EXP-009: Do new cross-border input links form next to existing ones?

**Status: complete, exploratory.** The adjacency effect is clear in raw rates, but it adds almost nothing to prediction once a link's current strength is known.

## Question

This is a direct empirical version of the "adjacent possible": are new links more likely between region-sectors that are already linked through intermediaries?

Setup:

- **Network.** In the Long-run WIOD world table (598 region-sectors), a link i → j exists when the input coefficient A_ij is at least θ.
- **Candidates.** For each 5-year step 1965 → 1970 → … → 2000, the candidates are the cross-border pairs with no link at t.
- **Event.** The pair forms a link by t+5.
- **Adjacency.** The number of two-step paths i → k → j at t.

## Results

| θ | Candidate pairs | New links | Rate with no 2-path | Rate with ≥1 2-path | Odds ratio per log(1+n₂) (95% CI) | Out-of-sample AUC: base → with paths |
|---|---|---|---|---|---|---|
| 10⁻³ | 2,347,118 | 14,902 | 0.08% | 1.89% | 2.21 (2.13–2.29) | 0.9422 → 0.9421 |
| 10⁻⁴ | 2,109,901 | 63,999 | 0.18% | 3.85% | 3.27 (3.20–3.35) | 0.869 → 0.873 |

The base model includes the pair's current sub-threshold log coefficient, the exporter's out-degree and importer's in-degree, whether the reverse link exists, same-sector status and period effects.

![Link formation by number of two-step paths](out/fig_link_formation.png)

- New links are 20 to 25 times more frequent where two-step paths already exist.
- At θ = 10⁻³, **adjacency adds nothing to out-of-sample prediction** (AUC unchanged, log-likelihood −0.0329 → −0.0322).
- At θ = 10⁻⁴, the gain is small: AUC +0.004.
- Most of the "adjacency" information is already in how close the link is to the threshold.

## Interpretation

- **Raw rates fit an adjacent-possible story.** Conditional on current strength, they are close to what a threshold-crossing story predicts: links that are almost there cross the line.
- **This does not test Kauffman's adjacent possible.** That concept is about new *kinds* of goods or processes, and a fixed 23-sector classification cannot show new kinds.
- **Standard errors are optimistic.** Pairs share exporters and importers and are not independent, so the out-of-sample comparison is the more reliable evidence.

## Literature

- Link prediction and reconstruction in production networks is an active field, reviewed by Mungo, Brintrup, Garlaschelli & Lafond, "Reconstructing supply networks" (arXiv:2310.00446).
- Firm-level supplier prediction with graph neural networks: Kosasih & Brintrup (2022), Int. J. Production Research 60(17):5380–5393.
- Nothing here is claimed as new. What this adds is a base rate on sector-level world tables.

## Data, reproduction, files

- **Data.** Long-run WIOD v1.1 world table, converted by EXP-002 (`wiot_cur.parquet`). Not committed.
- **Run:** `python3 exp009.py path/to/wiot_cur.parquet out`, then `python3 figures.py out path/to/wiot_cur.parquet`, then `python3 test_exp009.py`.
  - Out-of-sample: trained on transitions starting 1965–1985, tested on those starting 1990 and 1995. Deterministic.
- **Outputs:** `link_formation.csv`, `exp009_log.txt`, `fig_link_formation.png`.
  - In the figure, bins with fewer than 200 candidate pairs are omitted. At θ = 10⁻³ the "100+" bin has very few candidates.
- **Tests:** the AUC matches the brute-force pairwise definition and its extremes; the two-path count is correct.

## Open questions

- Use a product-level or firm-level dataset where new *kinds* of inputs appear, which is the real adjacent-possible test.
- Is the per-link hazard of crossing a threshold explained by growth in the coefficient itself (persistence) rather than network position? A model with a lagged coefficient trend would answer this.
