# Structural observations after replication: synthesis of EXP-001–EXP-012

**Working synthesis and review memorandum · 21 December 2026**

**Status.** This supersedes the earlier, discovery-stage interpretation of the growth associations in EXP-004. It is a synthesis of the reported results in [PR #4](https://github.com/kjrose/combinatorial-structure-of-interacting-systems/pull/4), which is still under review, not a declaration that those experiments have been independently reproduced by a second reviewer. Several targeted corrections below should be resolved before merging. The numerical results are identified with their experiment and price basis; the mathematical identities are distinguished from empirical associations.

## 1. What the programme has learned

The programme is not a search for a universal index of economic complexity. Its central question is what properties of an interacting system can be inferred from its observed flows, and which require extra structural, behavioural or experimental information.

The first four negative results remain intact:

- NR-001: endpoint information need not identify propagation or cascade response.
- NR-002: many flow indices are algebraically related, and apparently different measurements need not be independent.
- NR-003: the observation's classification and resolution matter.
- NR-004: realised input-output transactions need not identify a producer's feasible alternatives or its response to loss of an input.

The experiments now add empirical scope, not proofs of universal relationships. The particularly useful outcomes are the displacement of upstream stages across geographic boundaries; the distinction between actual interindustry reciprocal flow and a return via an artificial boundary; the importance of price basis and resolution; and the failure of forecast claims to replicate.

## 2. Canada: relocation, not established destruction of structure

[EXP-001](EXP-001-lrwiod-national-depth/README.md) and [EXP-002](EXP-002-lrwiod-global-depth/README.md) motivate R-004. In the Long-run WIOD national and bilateral tables, Canada over 1990–1995 shows global production depth rising while domestic-only depth falls. The bilateral result survives removal of the national import-proportionality approximation.

| Canada, output-weighted measures | 1990 | 1995 | Change |
|---|---:|---:|---:|
| Global depth | 1.821 | 1.875 | +0.054 |
| Domestic-only depth | 1.597 | 1.561 | −0.036 (rounded) |
| Foreign share of upstream stages | 27.0% | 35.5% | +8.5 pp |
| US-located stages | 0.126 | 0.186 | +0.060 |

[EXP-011](EXP-011-price-versus-volume/README.md) estimates respective chained volume contributions of +0.045 to global depth, −0.030 to domestic depth and +0.073 to foreign-stage share over this interval. This strengthens the **description** that Canadian upstream stages moved abroad while total depth increased; relative prices alone do not account for it.

But the source changes at the 1995 benchmark. [EXP-008](EXP-008-structural-change-and-predictive-information/README.md) reports substantially higher median measured change among five-year pairs spanning a source transition (0.0141 versus 0.0058 in same-source pairs; see review item 2). This is a comparison of observed medians, not an identified causal measurement-error effect. The 1990–1995 window cannot date a break exactly at either trade treaty or distinguish a Canada-specific source discontinuity from economic change. Even the subsequent volume decomposition shares the database's measurement and deflator limitations.

**Status of R-004:** a prospectus with descriptive evidence for geographical displacement. Recover harmonised genuine annual Canadian observations around the FTA and NAFTA, with source and classification controls and, for a causal design, independently specified tariff exposure. Do not describe this as proof that NAFTA caused a collapse.

## 3. Growth: the attractive discovery signals did not replicate

[EXP-004](EXP-004-ami-and-growth/README.md) found suggestive historical associations in the Long-run WIOD, after a 72-specification search. [EXP-005](EXP-005-structural-growth-replication/README.md) recorded the protocol in commit 6153069 before obtaining WIOD 2016 data and applied its fixed primary tests to the later period (43 countries, 2000–2014).

| Predictor; outcome | Discovery estimate | Replication estimate | Replication 95% interval | Wild cluster p | Verdict |
|---|---:|---:|---:|---:|---|
| Two-step return; next three years mean real VA growth | +0.825 | +0.905 | −1.10 to +2.91 | 0.739 | Failed |
| Change in AMI; next-year real VA growth | +0.445 | −0.123 | −0.49 to +0.25 | 0.526 | Failed, sign reversed |

Estimates are percentage points per standard deviation of the predictor. Both Holm-adjusted p-values are 1. The first point estimate remains comparable to the initial estimate, but deleting Malta reverses its sign (−0.29), and adding country-specific linear trends gives −0.84. The second interval excludes the original point estimate and the sign is negative throughout the leave-one-country-out analyses. Simple three-cycles, tested exploratorily, reverse sign too (+2.09 to −0.88).

Neither predictor improves forecasts over the plain country-mean baseline in EXP-005. A positive Clark–West comparison with a weaker baseline is not evidence of practical predictive improvement, especially with overlapping outcome windows.

**What this establishes and what it does not:** neither association is currently a validated leading indicator. It does not establish that either effect is exactly zero or impossible in every setting. The two periods, samples, classifications and trends differ, and H1's wide interval still contains the discovery estimate. Do not retrofit a new growth hypothesis to this same replication data; a third dataset would require a new protocol, realistic power analysis, country trends and a credible forecast benchmark.

## 4. Returns, reciprocity and the boundary of observation

[EXP-006](EXP-006-return-probability-decomposition/README.md) decomposes the statistic used in EXP-003/004. For stationary flow law $P$, transition kernel $Q$, stationary weights $\pi$, internal states $V$ and artificial boundary $B$:

$$R_2^V=\sum_{i\in V}\pi_i(Q^2)_{ii}=\mathrm{SELF}+\mathrm{RECIP}+\mathrm{BOUND},$$

where

$$\begin{aligned}
\mathrm{SELF}&=\sum_{i\in V}\pi_iQ_{ii}^2,\\
\mathrm{RECIP}&=\sum_{i\ne j\in V}\pi_iQ_{ij}Q_{ji},\\
\mathrm{BOUND}&=\sum_{i\in V}\pi_iQ_{iB}Q_{Bi}.
\end{aligned}$$

The endpoint restriction does not forbid an intermediate visit to $B$. In particular

$$\mathrm{BOUND}=\frac{\sum_iP_{iB}P_{Bi}}{\pi_B}.$$

Among the 283 historical benchmarks, median component shares are roughly 21% SELF, 9% RECIP and 69% BOUND (separate medians, rounded). The final-use/value-added/import boundary makes most of the headline return statistic a composition measure, not a physical production cycle. Reciprocated industries nevertheless have a distinct structural coordinate, and the noisy pairs-versus-ring example has a reciprocal-return difference of exactly $q^2$ at equal margins, diagonals and AMI; this is an elementary identity, not a priority claim.

Writing $P_{VV}=S+D$ with symmetric $S$ and antisymmetric $D$ gives

$$\mathrm{RECIP}=\sum_{i<j}(S_{ij}^2-D_{ij}^2)(1/\pi_i+1/\pi_j).$$

For fixed weights and symmetric part, directional imbalance reduces reciprocal return. This comparison is algebraic; the symmetric part of an internal flow block need not itself satisfy the original full table's constraints without adjustment.

The experiment also supplies counterexamples to monotonicity of the **newly fitted coarse quotient's** two-step return. This is compatible with CN-004: returning to the same coarse block in the original chain contains the exact-label return event, but for a non-lumpable partition quotient powers generally do not recover the original block-return probability. Where aggregation is lumpable, the ordinary stationary return is nondecreasing under coarsening of labels. A separate issue arises if the endpoint restriction, starting distribution or boundary convention changes.

There is no surviving growth claim for the components or simple cycle measures. Retain these as structurally interpretable descriptors and compare them with established Finn and comprehensive cycling indices, reciprocity null models and Leontief feedback, rather than treating them as new universal indices.

## 5. The observation itself is part of the model

| Experiment | Surviving interpretation | What it does not identify |
|---|---|---|
| EXP-003 | Information indices are substantially redundant; mean depth fits linear extraction loss; threshold cascades transfer poorly. | General disruption vulnerability or resilience. |
| EXP-007 | Symmetrised irreversibility is finite and non-increasing under joint coarse-graining. Internal net-flow gradient share is less well explained by the existing index set ($R^2=0.27$); the balanced augmented table has no unweighted complete-graph gradient part. | Thermodynamic dissipation, statistical independence from every measure, causal growth or a clean Canadian structural break. |
| EXP-008 | Historical conditional routing is highly persistent by the reported predictive-information score; source-change pairs show larger measured shifts. | A bounded share of current AMI as presently implemented, or a causal decomposition of changes. See review item 2. |
| EXP-009 | Threshold crossings are much more frequent next to existing paths (roughly 20–25× in raw rates); incremental held-out AUC over current strength and covariates is tiny. | Kauffman's generative adjacent possible, new types of products, or genuine capabilities. |
| EXP-010 | Under a fixed origin-substitution/essential-product model, minimum failure sets at 23-sector resolution usually have size one. Canadian US-single-origin results vary greatly with thresholds. | Actual supplier flexibility or national fragility; the reported reliability requires correction (review item 1). |
| EXP-011 | Previous-year-price revaluation substantially alters some observed changes; Canada 1990–95 retained its displacement pattern in the volume contribution. | A unique share of total change variance attributable to prices. See review item 3. |
| EXP-012 | World relative ascendency falls in current prices but rises in the chained volume contribution; the margins/routing split also depends on resolution. | A price-invariant world de-specialisation trend or a unique economic mechanism. |

The world-table relative ascendency decline originally reported in EXP-003 is not robust to valuation. At 598 region-sector resolution (with the boundary state also present), the reported change in $\alpha$ from 1965 to 2000 was −0.0118; the annual chained volume contribution was +0.0107 and the price contribution −0.0224 (rounding explains the small discrepancy). At 23 world sectors the current-price change was mostly associated with changing margins; at region-sector resolution the full-period Shapley split assigns more to routing. These are decompositions under chosen observation rules, not causal explanations. The chained volume contribution is not one fixed-base-price flow table.

The shared lesson is that the observation map must specify at least labels/resolution, geographic boundary, valuation, balancing and normalization conventions before interpreting structural evidence.

## 6. Review corrections required before merging PR #4

The following findings were independently read from the implementation source; the full experiments were not independently rerun. They concern analysis definitions, not the validity of the raw research programme.

### 1. EXP-010: reliability with shared country failures is not a product

In the declared model one random failure event applies to an origin country, not separately to every product it supplies. Let $O_p$ be the qualifying origin set for essential product $p$. If a country is independently failed with probability $q$, production survives iff every $O_p$ has at least one surviving member.

The code computes $\prod_p(1-q^{|O_p|})$. This assumes independent *product-success events*, which do not follow from independent country failures when the origin sets overlap. Two essential products both supplied only by the US give survival probability $1-q$ (0.95 at $q=0.05$), not $(1-q)^2=0.9025$. Duplicate product origin sets certainly must not change model survival.

Let $\mathcal C$ be the family of inclusion-minimal sets among the $O_p$ (duplicates and supersets eliminated). The exact independent-country-failure reliability is

$$\Pr(\text{survival})= \sum_{\mathcal J\subseteq\mathcal C}(-1)^{|\mathcal J|}q^{|\bigcup_{C\in\mathcal J}C|}.$$

This is inclusion–exclusion on the events that all countries of a blocker fail. Use memoized deletion/contraction on countries or a union-mask inclusion–exclusion algorithm for efficient exact calculation; compare against exhaustive enumeration for small instances. Add duplicate/overlapping-origin and empty-qualifying-set tests. Alternatively rename the product formula and explicitly specify a different model of independent product-origin failures, which is not the declared country-failure model.

Correct the implementation, tests, reliability outputs and logs, and re-run the experiment. Minimum failure size and single-origin indicators do not use the faulty product calculation, so their descriptive threshold results need not be discarded solely on this account. The extreme sensitivity to thresholds still stands.

### 2. EXP-008: validate the flow law, and distinguish historical log-loss gain from a share of current AMI

A probability flow table must be nonnegative. The implementation's masking of negative cells in log sums does not repair a signed table or turn it into a probability distribution. Exclude invalid tables or adopt an explicit documented balancing procedure; report exclusions and sensitivity, and rerun affected rankings and counts. In particular BEL 1990 is not a valid JS input merely because a finite number happened to be computed from it.

There is a second issue. The code uses the previous destination marginal $c_s$ in the comparator, while the README calls it the current column marginal. Define $P_t=r_tQ_t$, current destination marginal $c_t$, and smoothed historical routing $\widetilde Q_s$. For valid distributions and the necessary support conditions,

$$\begin{aligned}
\mathrm{PI}_{s,t}
&=\sum_{ij}P_t(i,j)\log\frac{\widetilde Q_s(j\mid i)}{c_s(j)}\\
&=I(P_t)+D_{\rm KL}(c_t\Vert c_s)
-\sum_i r_t(i)D_{\rm KL}(Q_t(i,\cdot)\Vert\widetilde Q_s(i,\cdot)).
\end{aligned}$$

The historical baseline is legitimate as a forecast benchmark, but its excess marginal loss permits $\mathrm{PI}_{s,t}/I(P_t)>1$; the ratio is not constrained to be a share of current information, and could also be negative. Report the actual historical log-loss score and the terms separately. If a bounded-above fraction of current AMI is desired, dividing $I(P_t)-\sum_i r_t(i)D_{\rm KL}(Q_t(i,\cdot)\Vert\widetilde Q_s(i,\cdot))$ by positive $I(P_t)$ provides an upper bound of one, though it can be negative and uses the current (not forecast-time) marginal as comparator. Define behaviour at zero AMI, missing states and support changes. Neither score is a percentage of all future economic structure predictable in the ordinary sense.

### 3. EXP-011: the reported ratio is not an additive share of variance of total change

The code reports $v_P/(v_P+v_V)$, where $v_P=\mathrm{Var}(\Delta_{\rm price})$ and $v_V=\mathrm{Var}(\Delta_{\rm volume})$. This is a legitimate normalized component-variance ratio. However, since price and volume components are negatively correlated,

$$\mathrm{Var}(\Delta_{\rm total})=v_P+v_V+2\mathrm{Cov}(\Delta_{\rm price},\Delta_{\rm volume}).$$

The reported ratio is not literally a share of $\mathrm{Var}(\Delta_{\rm total})$. Rename and interpret it accurately; provide the variance and covariance terms. If using additive attribution, one possible convention splits the covariance equally: contributions are $(v_P+\mathrm{Cov})/\mathrm{Var}(\Delta_{\rm total})$ and $(v_V+\mathrm{Cov})/\mathrm{Var}(\Delta_{\rm total})$. Such contributions may be negative, and the convention is not unique. The exact annual decomposition and Canada volume estimates are unaffected by this terminology issue.

### 4. Discovery statistics and interpretation

Check the discovery p-value cited for H2 against EXP-004's original report, which lists a wild-bootstrap p of 0.028 and an unrestricted within-country permutation p of 0.026. The 0.004 cited in PR #4/EXP-005 may use another inference convention; identify it rather than silently conflating tests. The failed replication does not depend on the discrepancy.

Clarify that EXP-006's $R_2^V$ measures an *unconditional* stationary return event with internal start and end, not the conditional probability given an industrial start. The latter divides by $\pi(V)$. Use the same convention when comparing resolutions and counting boundary-mediated paths.

## 7. How the mathematical programme should respond

The most valuable next work is not another search through regressions. It is strengthening the observation theory that governs what can be asked, and pursuing the structural questions which survived the empirical tests.

- **NR-001 and CN-004:** incorporate the return decomposition and the distinction between true coarse-block returns and the refitted quotient. Explore upper/lower bounds on distortion from non-lumpability. Compare the elementary reciprocity identity with existing cycling literature before any novelty claim.
- **NR-002/NR-003:** formalize how normalized AMI/relative ascendency, Jensen–Shannon direction measures and return statistics depend on classification and boundary choice. Separate exact algebraic redundancy from high empirical correlation. Price weighting is an additional observation map, not an inconvenience to hide.
- **FND-001:** represent the observation pipeline as a family of maps (accounting valuation, classification, balancing, normalization), with different fibres and invariants. What assumptions allow quantities to be compared across that family?
- **R-002/CN-005:** a direction statistic or divergence of a monetary flow table is not thermodynamic entropy production without specified dynamics and units. Balanced closure eliminates the unweighted gradient component; it must not erase the question of hierarchy in the internal network.
- **R-003/R-005 and production clutters:** exact origin-failure reliability follows from the blockers under a stated joint failure law. Realised tables are not evidence that a particular origin-substitution model is true. Finer product- and firm-level information and capacity interventions are the next empirical need.
- **R-004/CN-006:** document Leontief resolvents, block decompositions, domestic versus global requirements, valuation and classification. Pursue the empirical Canadian displacement question without claiming a causal treaty effect.
- **Economic discovery:** study creation of feasible transformations and new product types rather than treating threshold crossing of an existing edge as a test of the adjacent possible.

The [roadmap proposal](ROADMAP-PROPOSAL-2026-12.md) suggests EXP-013 (Finn and comprehensive cycling), EXP-014 (hierarchy without this particular source break), EXP-015 (power simulations), and EXP-016 (independent ICIO replication with external real growth). Review and, if accepted, incorporate these into ROADMAP.md after the corrections above. EXP-015 should inform whether EXP-016 is worth undertaking and how to design it.

## 8. Research standard going forward

Record discovery, independent confirmation, model assumptions, source provenance, and counterexamples separately. State null and contrary findings prominently. Distinguish mathematical identifiability, descriptive association, transferable prediction, and causality. For probabilistic observations validate nonnegativity and normalization before computing information indices. For comparisons state the price basis, sector resolution, balancing convention and source discontinuities.

The original motivating intuition that economic structure matters survives. A particular purported growth predictor did not. This is progress: the programme now has sharper questions about the combinatorial structure of interacting systems, not an obligation to rescue a scalar index.
