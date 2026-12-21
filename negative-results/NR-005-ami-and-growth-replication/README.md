# NR-005 — From promising information-theoretic growth signals to failed replication

**Working draft · 21 December 2026 · Reconciled with PR #4 as revised after the PR #5 review, and with EXP-017 (data-validity audit) · Pending review of EXP-017.**

This note records a failed predictive hypothesis, not a universal impossibility theorem. It follows [NR-001](../NR-001-ami-and-cascade-loss/README.md), [NR-002](../NR-002-dimensional-collapse/README.md), [NR-003](../NR-003-classification-dependence/README.md) and [NR-004](../NR-004-production-flexibility/README.md), and is grounded in [EXP-004](../../experiments/EXP-004-ami-and-growth/README.md), [EXP-005](../../experiments/EXP-005-structural-growth-replication/README.md) and [EXP-006](../../experiments/EXP-006-return-probability-decomposition/README.md). The [replication protocol](../../experiments/EXP-005-structural-growth-replication/PROTOCOL.md) and reported outputs remain the authoritative empirical record. This draft incorporates the corrections to PR #4 following the PR #5 review and the subsequent [EXP-017 data-validity audit](https://github.com/kjrose/combinatorial-structure-of-interacting-systems/blob/exp-017-data-validity-audit/experiments/EXP-017-data-validity-audit/README.md), which remains pending review.

## Abstract

A major historical motivation for this programme was the possibility that average mutual information (AMI), and particularly changes in AMI, could reveal something about subsequent economic growth. The idea was appealing because an input-output table records the organization of economic exchanges rather than just their aggregate volume; AMI measures dependence between the labelled endpoints of a sampled realized flow. In a modern reconstruction using Long-run WIOD national tables, pooled AMI and future real value-added growth were positively associated, but the level association weakened substantially after accounting for country and year effects. Exploratory analysis found two stronger within-country signals, change in AMI and a two-step random-walk return statistic. Both failed the primary tests of a pre-registered replication in the later WIOD 2016 release, and neither improved on a country-mean forecasting benchmark. A subsequent data-validity audit of the discovery panel found that restricting the original analysis to valid probability tables substantially attenuated both associations; no exploratory regression survived multiplicity correction. The audit qualifies the original discovery associations without establishing that their effects are zero. Change in AMI reversed sign; the return result was imprecise, sensitive to one country, and reversed upon introducing country trends. The result is not proof of zero effects. It identifies the limits of using these particular scalar flow measures as portable growth predictors and redirects the programme toward structural descriptions, observation maps and model-specific dynamics.

## 1. Motivation — why the original idea was worth pursuing

Approximately two decades before this working note, during the author's earlier mesoeconomic and complexity research, a suggestive relationship between AMI in economic flow tables and subsequent growth attracted sustained attention. The author remembers the relationship as interesting but not conclusive, and particularly recalls the possibility that changes in the organization of an economy could precede changes in its output. The original dataset, calculation and exact historical specifications have not been recovered or independently reconstructed. This is the motivation for a fresh modern investigation, not a claim that a particular historical coefficient has been exactly replicated.

At the time, there was a good intellectual reason to pursue the question. If output alone measures the magnitude of recorded activity, perhaps the way industries exchange intermediate inputs contains information about the organization of the productive system not captured by output. Ecological flow measures motivate similar distinctions between the size of a system, its organization and its possible responses. In a rapidly developing economy, specialization, coordination, evolving supply chains and the appearance of new exchanges might plausibly precede economic transformation.

Suppose a nonnegative flow table $F$ with positive total flow is normalized to a joint distribution $P_{ij}=F_{ij}/\sum_{a,b}F_{ab}$. With row and column margins $r_i$ and $c_j$,

$$I(P)=\sum_{ij}P_{ij}\log\frac{P_{ij}}{r_ic_j}=D_{\rm KL}(P\Vert rc^\top).$$

In the Long-run WIOD national tables used here, the repository's boundary-augmented domestic construction gives a signed table in about a quarter of country-years. A margin adjustment or an inventory drawdown can leave a negative cell in the final-use boundary column. These are valid economic accounts, but not valid probability distributions; AMI and probabilistic walk statistics are undefined on the resulting signed tables (EXP-008, EXP-017).

AMI alone does not measure technology, welfare, productivity, physical energy, or feasible production alternatives. What makes it worth considering is its precise information-theoretic meaning: knowing the source of a sampled realized flow reduces uncertainty about its destination by $I(P)$ under optimal logarithmic prediction (see [CN-002](../../course-notes/CN-002-entropy-and-information/README.md) and [R-001](../../results/R-001-information-and-log-growth/README.md)). A statistical association between this structure and later growth was therefore plausible. But moving from the value of a signal about a sampled transaction to the value of a signal about *future economic output* is a nontrivial change of question.

There were three distinguishable intuitions:

1. **Level:** economies with more specialized or organized exchanges might grow faster.
2. **Change:** a shift in flow specialization, rather than its current level, might reflect structural transformation that precedes growth.
3. **Identity-preserving network structure:** short returns or reciprocal connections might contain information that whole-table endpoint indices discard, as NR-001 establishes mathematically.

The third intuition arose naturally from the negative results rather than being part of the original remembered AMI correlation. It should be kept distinct from it.

## 2. Hypothesis — a testable statement rather than a universal analogy

Let $P_{ct}$ be the specified country $c$, time $t$ observed flow table, $g_{c,t}$ real annual value-added growth (percentage points), $I_{ct}=I(P_{ct})$, and $R_{2,ct}$ the two-step industrial return statistic defined in EXP-003/006, unconditional under the stationary start; the corresponding return conditional on an industrial start is $R_{2,ct}/\pi(V)$ for stationary industrial mass $\pi(V)$. The world-table and national-table accounting and classifications are not interchangeable. EXP-004's primary discovery test was

$$g_{c,t+1}=\alpha_c+\gamma_t+\beta\,z(I_{ct})+\varepsilon_{ct},$$

where $z$ denotes sample standardisation, $\alpha_c$ country fixed effects and $\gamma_t$ year fixed effects. The question was whether the level of AMI predicts next-year growth after accounting for permanent country differences and common year effects.

A larger exploratory family then suggested two hypotheses worth independent testing:

- H1: larger two-step return probability is positively associated with mean real growth across the next three years.
- H2: a rise in AMI per year is positively associated with real growth in the next year.

These were made primary in EXP-005 before seeing the later dataset. A positive in-sample coefficient is not enough. A predictive claim needs transferable evidence in data not used to select the specification and an improvement over a meaningful forecast benchmark. A causal claim would require additional identification assumptions. Neither growth nor AMI was treated as an instrument or a randomized intervention.

## 3. Formalization — why pooled correlations can look so persuasive

The historical hypothesis is particularly susceptible to a distinction familiar in panel analysis. For a random compatible country-period observation $(X,Y,C)$, the law of total covariance gives

$$\operatorname{Cov}(X,Y)=
E[\operatorname{Cov}(X,Y\mid C)]
+\operatorname{Cov}(E[X\mid C],E[Y\mid C]).$$

Proof: write $X=(X-E[X\mid C])+E[X\mid C]$, and similarly for $Y$. The terms involving one centered conditional residual and one conditional mean vanish on conditioning on $C$.

The second term may be positive even when the first is zero or negative. A pooled level association may mean that high-AMI countries tend to differ from low-AMI countries, rather than that increasing AMI within a country anticipates its own growth. Country fixed effects remove the time-invariant country means; year effects also account for shared period variation. These adjustments do not prove causality, and a fixed-effects coefficient is not by itself a held-out forecast.

### A synthetic illustration

Take two countries with two observations each:

| Country | Structural predictor $X$ | Growth $Y$ |
|---|---:|---:|
| A | 0 | 2 |
| A | 1 | 1 |
| B | 2 | 6 |
| B | 3 | 5 |

The pooled ordinary least-squares slope is $+1.4$; within each country it is $-1$. The within-country covariance is $-1/4$ and the between-country covariance is $2$ under equal observation weights. This example is not a model of the historical dataset and does not establish the sign of an actual AMI effect. It explains why the discovery and replication designs must distinguish cross-country and within-country variation.

A related issue is that changes in a monetary flow distribution combine routing, scale composition, valuation and measurement changes. Uniform rescaling of $F$ leaves $P$ invariant, but relative prices, sector aggregation and boundary augmentation do not generally do so. A change in AMI is not a uniquely identified change in production technology.

## 4. Decisive empirical test — the discovery sequence and the failed replication

### 4.1 Discovery on Long-run WIOD, 1965–2000

EXP-004 used benchmark country-years to avoid treating interpolated observations as independent measured structures. Its next-year outcome sample contained 258 country-years from 24 countries.

| AMI-level specification | Effect, pp per s.d. of AMI | Reported cluster p |
|---|---:|---:|
| No country or year effects | +1.00 | 0.055 |
| Country effects | +0.24 | 0.405 |
| Country and year effects | +0.22 | 0.660 |

For the last specification the reported 95% interval was −0.74 to +1.17 pp and wild cluster bootstrap $p=0.64$. AMI level was not established as a within-country leading indicator. At the country-mean level, the Spearman association between AMI and growth was 0.51: several catching-up economies had relatively specialized flows. This offers a plausible interpretation of the pooled association without identifying the economic mechanism.

The exploratory family examined twelve predictors, two horizons and three fixed-effect choices (72 tests). Four regressions survived its Benjamini–Hochberg correction in the original discovery sample; two candidate signals were selected for independent testing:

- Change in AMI: +0.445 pp per s.d. for next-year growth.
- Two-step return: +0.825 pp per s.d. for mean next-three-year growth.

The reported adjusted $q$ was 0.044 for both signals, using the discovery family of cluster-robust p-values. The inference conventions are reconciled against the original EXP-004 report:

| Discovery hypothesis | Cluster-robust t (CR1, 24 clusters) | Wild cluster bootstrap p | Within-country permutation p | BH q (72 tests) |
|---|---:|---:|---:|---:|
| H1: two-step return → mean three-year growth | 0.002 | 0.008 | 0.004 | 0.044 |
| H2: change in AMI → next-year growth | 0.002 | 0.028 | 0.026 | 0.044 |

An earlier EXP-005 summary inadvertently attributed H1's permutation p-value (0.004) to H2. This reporting error was corrected in the revised PR #4; the EXP-005 protocol did not cite a discovery p-value and is unchanged. Change in AMI already reversed sign across subperiods (−0.40 before 1983, +0.56 thereafter), whereas the return had a more consistent positive association. These were **discovery** signals, not estimates from independent confirmation; their data-validity qualification is discussed in section 4.4.

This intermediate result explains why the research did not stop after the insignificant level coefficient. The data had produced an apparently interesting structural association that survived a multiplicity correction and several robustness checks. It was reasonable to test it, not reasonable to assume it would survive.

### 4.2 Pre-registered replication on WIOD 2016, 2000–2014

The later WIOD release contains 43 countries. In EXP-005 the analysis protocol was committed before downloading the replication data, defining predictors, outcomes, concordance, inclusion rules, country/year effects, wild cluster bootstrap inference, Holm correction, secondary analyses and success/failure verdicts. This is a distinct later release and period from the discovery panel, not a randomized second experiment. The protocol's validity check excluded all eight signed tables, so the primary replication sample contains no signed tables and its verdicts are unaffected by EXP-017.

| Primary hypothesis | Discovery effect | Replication effect | Reported replication 95% interval | Wild p | Verdict |
|---|---:|---:|---:|---:|---|
| H1: two-step return → three-year growth | +0.825 | +0.905 | −1.10, +2.91 | 0.739 | Failed |
| H2: change in AMI → next-year growth | +0.445 | −0.123 | −0.49, +0.25 | 0.526 | Failed; sign reversed |

Estimates are pp per s.d. of the predictor. Holm-adjusted p-values were both 1. H1 has 512 observations; H2 has 551. Neither passes the pre-registered primary test.

H1's new central estimate is close to the discovery coefficient, but the uncertainty interval is wide. Dropping Malta gives −0.29 and introducing country-specific trends gives −0.84. The effect is not stable across these reasonable checks. H2 has the opposite sign; its replication interval excludes the discovery *point estimate*, though that is not a formal joint test of difference between two uncertain estimates. Its leave-one-country-out estimates are all negative. The later period includes a major global crisis and differs from the earlier development regimes, so instability does not resolve whether the original association was spurious, period-specific, or partly driven by observation conventions.

Exploratory simple three-cycle associations in EXP-006 also reversed from +2.09 to −0.88. These were not pre-registered primary hypotheses of EXP-005 and should not be promoted to replacements.

### 4.3 Forecasting

In the reported rolling-origin forecasting comparisons, neither growth measure beats the simple country-mean baseline.

| Predictor | Country-mean RMSE | Baseline + predictor RMSE |
|---|---:|---:|
| H1 return | 3.555 | 4.010 |
| H2 AMI change | 3.945 | 4.312 |

A statistical comparison with an inferior baseline is not sufficient to demonstrate forecast value; overlapping three-year outcomes additionally complicate inference. The evaluated predictors did not deliver incremental forecast accuracy relative to the stronger simple benchmark.

### 4.4 Data-validity audit of the discovery sample (EXP-017)

[EXP-017](https://github.com/kjrose/combinatorial-structure-of-interacting-systems/blob/exp-017-data-validity-audit/experiments/EXP-017-data-validity-audit/README.md) repeated the original EXP-004 specifications under an audit protocol committed as `d6a0020` before any audit outcome was calculated. The original boundary-augmented domestic table contains negative entries in 222 of 900 country-years, including 70 of 283 benchmark tables. The audit's eligibility rule requires every entry to be nonnegative and does not bridge changes across ineligible tables. EXP-004's next-year sample consequently falls from 258 country-years across 24 countries to 193 across 19 countries. Japan, Korea, Taiwan, Italy and Finland leave that regression sample entirely (ineligible benchmark years or too few eligible observations); China loses six of its nineteen observations, with smaller losses elsewhere.

| Discovery claim | Original (all tables) | Eligible tables only | Negative cells zeroed and renormalized (sensitivity) |
|---|---:|---:|---:|
| H1: return → three-year growth, β (wild p) | +0.825 (0.008), n = 210 | +0.063 (0.768), n = 155 | +0.821 (0.007) |
| H2: change in AMI → next-year growth, β (wild p) | +0.445 (0.028), n = 234 | +0.192 (0.307), n = 173 | +0.437 (0.024) |
| BH survivors in the 72-test family | 4 (q = 0.044) | 0 (smallest q = 0.509) | 4 (q = 0.045) |
| Exploratory tests with p < 0.05 | 16 of 72 | 7 of 72 | 16 of 72 |
| Primary: AMI level, country + year effects, β (wild p) | +0.217 (0.642) | +0.741 (0.317) | +0.271 (0.552) |

Coefficients are in pp per s.d. of the predictor. In the eligible sample the estimates shrink by approximately 92% (H1) and 57% (H2). The audit classifies H1 and H2 as **qualified**: their signs are unchanged, but neither is statistically significant under the designated wild-bootstrap inference. The original claim of four regressions surviving BH correction is **withdrawn**. Zeroing negative cells and renormalizing as a sensitivity exercise nearly reproduces the original estimates, although that construction can break flow balance. Every retained observation's underlying measurement is unchanged under the eligibility restriction. Together these comparisons indicate that sample composition, rather than distortion of the measured indices by the negative entries, accounts for the main change in the discovery results. Whether this reflects a regime-specific relation, catch-up growth or another confound is unresolved. The audit does not show that the effects are zero.

For the AMI-level primary test the eligible-sample within-country permutation p is 0.001, while the prespecified wild-bootstrap p is 0.317. EXP-017 reports this discrepancy without treating it as a finding; it does not establish a level-AMI effect. This is a data-validity and sensitivity check of the original discovery analysis, not a new independent replication or a change to EXP-005's protocol. EXP-005's recorded verdicts stand.

**Empirical negative result.** Neither of the prespecified within-country growth signals from EXP-004 meets the confirmation criteria in EXP-005, and the discovery evidence for both is further qualified by EXP-017. No reported model establishes a portable, reliable growth predictor from these indices. This conclusion is deliberately narrower than the proposition that AMI, its change or network cycles could never relate to economic growth.

## 5. Explanation of failure — what was lost in the compression?

There is no single proven causal explanation for the empirical failure. Several mechanisms in the programme nevertheless explain why the original hope was too strong.

### Association across countries is not change within a country

A level comparison conflates permanent differences in sector composition, income, development and historical conditions. The collapse of the pooled level effect under fixed effects is consistent with this, and the covariance decomposition clarifies its general possibility. The precise economic explanation of the between-country association remains unestablished. Beyond the between/within distinction, the discovery associations are sensitive to which economies are observable under this construction: restricting the sample to valid probability tables changes no retained underlying measurement, yet substantially attenuates both growth associations and eliminates their statistical significance under the designated inference.

### One scalar does not identify the labelled network

NR-001's counterexamples preserve endpoint information while changing short returns and intervention responses. Even complete AMI profiles can agree for structurally distinct positive chains. Therefore a growth mechanism depending on particular production relationships need not be encoded in AMI. NR-002 and NR-003 add algebraic redundancy and classification dependence. These results do not logically imply that AMI cannot correlate with growth in a restricted family; they show why no universal interpretation is warranted.

### The empirical return is dominated by the boundary convention

EXP-006 splits $R_2^V$ into self-supply, distinct-industry reciprocity and artificial-boundary-mediated returns. The reported median boundary share is approximately 69%, increasing to 72% on the 213 valid benchmark tables (EXP-017: qualified, with the descriptive claim strengthened); the latter term is fixed by the boundary-flow proportions. It is not an actual production cycle. The direct reciprocal-return term is structurally different but its reported growth association fails replication too. The exploratory growth association for the return conditional on an industrial start, $R_2/\pi(V)$, changes from +0.556 to −0.020 on the eligible sample and is withdrawn by EXP-017. The exploratory simple-cycle associations did not depend on signed tables (C3 +1.80 and C4 +1.65 on the eligible sample), but their signs reverse in the later replication; they remain non-findings.

### Measurement and time variation matter

The later descriptive experiments show that price valuation, sector resolution, source changes and slow routing persistence materially affect structural measures. These observations motivate sensitivity analyses and observation-aware models, not an untested assertion that all changes in AMI are noise. The independent tests are limited in power, particularly by correlated and overlapping outcomes and the 43-country sample; the tested models do not identify the absence of every smaller or regime-specific effect.

The negative result therefore disciplines the interpretation: a flow table is an observation of realised transactions; an economic growth mechanism requires a model of how firms and industries discover, adopt, expand or change feasible production possibilities. Such mechanisms are not identified by a scalar measure of endpoint dependence alone.

## 6. Surviving results and constructive directions

The time spent investigating AMI was not wasted. The initial reasoning generated a collection of sharper questions and some genuine positive mathematics.

| What survives | Why it matters |
|---|---|
| AMI is exact dependence of the endpoints of a sampled flow and a logarithmic prediction gain. | A mathematically valid interpretation, without claiming future-output prediction. |
| NR-001–003 formalize failures of identifiability, redundancy and invariance. | They explain which structural information is missing and why auxiliary observations are needed. |
| The algebraic return decomposition and reciprocal-product identities. | A way to separate actual observed reciprocal exchange from artificial boundary routes and motivate finer labelled network descriptors. |
| Domestic/global production-depth displacement (R-004, EXP-001/002). | Geographical location of upstream stages is a separate coordinate from AMI and has descriptive support in the Canadian tables, subject to source and price caveats. |
| Production clutters and their blockers (R-003/R-005). | Constructive representations of feasible alternatives and failure sets under explicit assumptions, rather than assuming realised flows identify them. |
| The failed replication itself. | A recorded test of the initial intuition that guards against reusing the discovery associations as established predictive claims. |

The programme's objective is progressively becoming more precise: characterize the relationship between the **observation**, the **underlying interacting structure**, and the **dynamical or intervention model**. An observable may be informative about one question and uninformative about another. It is the restrictions and conditions separating those questions which are mathematically interesting.

## 7. Open questions

1. Can information about changes in a *labelled* flow network predict defined transitions under an independently specified production or learning model, beyond a simple persistence baseline?
2. Which observation maps preserve relevant structural coordinates across different price bases, classifications and geographic boundaries?
3. How would a pre-registered third-dataset study distinguish period heterogeneity from a false discovery? Simulate power first; do not search a new specification until it becomes significant.
4. Can indicators of production discovery be derived from feasible transformations or interventions instead of inferred from aggregate threshold crossings?
5. How do short reciprocal returns, established cycling indices, Leontief depth and genuine technological feedback compare when a concrete model fixes their interpretation?

A further replication, if undertaken, should be justified by a specific restricted hypothesis and a power analysis rather than an obligation to vindicate the original result.

### Open questions from different fields

- **Information theory:** characterize the circumstances under which endpoint information about today's realized flows constrains prediction of a distinct future system variable. Information about the endpoint labels alone does not determine the joint law with that future variable.
- **Dynamical systems and mathematical biology:** study structurally different networks with indistinguishable observations and differing response dynamics, extending the NR-001 and FND-001 perspective.
- **Economic discovery and combinatorial optimization:** identify additional observations of production technologies, substitutes and capacities that bound feasible expansion, rather than treating the historical presence of a link as its feasibility or value.

These are programme research directions, not claims of unresolved problems in all existing literature.

## Reproduction and status

The numerical results are drawn from EXP-004, EXP-005, EXP-006 and EXP-017. Use their archived protocols, data provenance, source code, test scripts and CSVs, including the audit's eligibility file, claims table and A/B/S outputs. This note reconciles reporting with PR #4 as revised after the PR #5 review and with EXP-017; it claims no independent computational rerun. The small covariance illustration is exactly checkable by arithmetic. Before marking the note checked, complete review of EXP-017 and verify the final corrected experimental outputs.

The methodological sequence is itself part of the result: **historical intuition → plausible information measure → discovery association → stronger design → independent replication → data-validity audit → qualified failure → constructive new questions.** The original intuition is worth preserving precisely because we now understand much better what it can and cannot establish.
