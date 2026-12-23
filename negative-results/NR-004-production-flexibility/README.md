# Non-identifiability of production flexibility from input-output tables

Kelly J. Rose · Research note NR-004 · Working draft for review · 19 December 2026

## Abstract

A realised input-output table records transactions, not the collection of production possibilities that could have substituted for them. We exhibit two monotone, concave, constant-returns technologies with identical observed input quantities, output, prices, and cost-minimising behaviour, but radically different responses to the removal of a supplier. For a single priced observation we obtain sharp upper and lower bounds on production at every capacity vector. For finitely many priced observations the same idea yields sharp, computable inner and outer production envelopes. In particular, any finite set of observations in which all suppliers are active may be consistent both with zero production and with positive production following the loss of an input. The surviving results clarify the distinction between realised exchange, feasible transformation, and operational resilience, and motivate a representation of production by clutters of minimal feasible supplier sets.

## Motivation

The original mesoeconomic intuition was that the arrangement of exchanges ought to tell us something about the development of an economy. A producer whose inputs originate with many different suppliers appears, at least superficially, to have alternatives to a producer whose supplies arrive from one source.

NR-001 showed that average mutual information (AMI) cannot determine cascade loss even in a simple dependency model. NR-002 showed that adding standard whole-table information measures, at fixed margins and throughput, does not recover independent structural coordinates. NR-003 showed that normalisation and the classification of units affect the information reported.

These results still leave an attractive possibility. Perhaps we have simply been asking too much of summaries. Given the full labelled input-output table, rather than an entropy or a network statistic, we know precisely who supplied whom and how much was supplied. Could that information determine which producers can continue operating when their conditions change?

The difficulty is that a transaction can have very different roles. A bakery may receive flour and water because both are required. A furnace may use two sources of heat because either can substitute, in appropriate quantities, for the other. In both cases the observed table contains two positive entries. The entries alone do not specify whether the inputs are complementary, interchangeable, or subject to a more complicated collection of feasible recipes.

This is the distinction between the arrangement of realised production and the arrangement of its alternatives. It is the question underlying the proposed production-clutter programme.

## Hypothesis

Suppose the input and output quantities of a producer, the identities of all suppliers, and even the prices paid for inputs are known. Can we infer its maximum feasible output after the removal or reduction of one supplier?

We will consider a favourable case: the producer has a static, monotone, concave, constant-returns technology, its observed inputs attain the observed output, and those inputs minimise cost for that output at known positive prices. No information is lost through sector aggregation or scalar summarisation.

The hypothesis that these observations determine flexibility fails even in this restricted class. But the observations do impose precise restrictions on the possible responses. The goal is to identify those restrictions, not to argue that input-output data are useless.

## Formalization

Let $E=\{1,\ldots,n\}$ be the labelled suppliers of a single output, with $n\geq2$. A technology is a finite-valued production function

$$
f:\mathbb R_+^n\longrightarrow\mathbb R_+.
$$

Assume $f(0)=0$, coordinatewise monotonicity, concavity, and positive homogeneity of degree one (constant returns to scale). Then $f(x+x')\geq f(x)+f(x')$ by concavity and homogeneity. At a vector of input capacities $u$, the largest attainable output using inputs $0\leq x\leq u$ is $f(u)$ by monotonicity. This is a static capacity-response model, not a model of adjustment times, market clearing, inventories, or propagation in a general economy.

An observed transaction consists of input vector $x^*$ and output $y^*=f(x^*)>0$. The observation may also include the vector of positive input prices $p$. In the strengthened observation model assume

$$
p\cdot x^*=\min\{p\cdot x:f(x)\geq y^*\}.
$$

We need not assume that the minimiser is unique. For a failure set $D\subseteq E$, put $u_i(D)=0$ for $i\in D$ and $u_i(D)=x_i^*$ otherwise. The fractional loss from this intervention is

$$
\ell_f(D)=1-\frac{f(u(D))}{y^*}.
$$

The target is the maximum attainable output after a capacity change, not the output a firm is necessarily observed to choose. Other capacities can also be considered, but the following comparisons keep the surviving suppliers' capacities fixed.

## Counterexample

### Same realised exchange, different response

Take $x^*=\mathbf 1$, $y^*=1$, and $p=\mathbf 1$. Compare the technologies

$$
f_A(x)=\min_i x_i,\qquad f_B(x)=\frac1n\sum_{i=1}^n x_i.
$$

Each satisfies the assumptions. Both give $f(\mathbf1)=1$. Both require a total input expenditure of at least $n$ to attain unit output, and the observed bundle costs exactly $n$. For $f_A$ the inputs are perfect complements, whereas for $f_B$ they are perfect substitutes at the stated conversion rates.

All observed input quantities and output quantities are identical. The producer can be embedded in the same open flow network, with identical supplier and final-demand observations and the same valuations of realised transactions. Thus every quantity derived solely from that realised table, including its supplier count and its information measures, is also identical. The response is not.

After losing one supplier and retaining unit capacities for everyone else,

$$
f_A(u)=0,\qquad f_B(u)=\frac{n-1}{n}.
$$

The losses are $1$ and $1/n$. For twelve suppliers these are total loss and a loss of one twelfth. Nothing in the observed table or the cost-minimisation assumption distinguishes the two possibilities.

| Observation or response | Complementary technology | Substitutable technology |
|---|---:|---:|
| Each realised input | 1 | 1 |
| Original output | 1 | 1 |
| Minimum unit cost | $n$ | $n$ |
| Output after one failure | 0 | $(n-1)/n$ |
| Fractional loss | 1 | $1/n$ |

The ratio of the two loss fractions is $n$, and their absolute difference tends to one as $n$ increases.

The flat cost-minimising face of the perfectly substitutable example is not essential. For $0<\varepsilon<1$ use

$$
f_{B,\varepsilon}(x)=(1-\varepsilon)f_B(x)+\varepsilon f_A(x).
$$

Since the minimum is at most the average, with equality only when all entries agree, attaining output one at cost $n$ requires exactly the observed bundle. Indeed both $f_A$ and $f_{B,\varepsilon}$ have that unique cost minimiser. After a single loss the second produces $(1-\varepsilon)(n-1)/n$. The separation approaches the original gap as $\varepsilon\downarrow0$, even when observed inputs are uniquely optimal.

### The exact ambiguity of a single priced observation

The two functions above are extreme cases of a more useful statement.

**Proposition 1.** Suppose $x^*\in\mathbb R_{++}^n$, $y^*>0$, and $p\in\mathbb R_{++}^n$ are observed, with the technology and cost-minimality assumptions above. Define

$$
L(u)=y^*\min_i\frac{u_i}{x_i^*},\qquad
U(u)=y^*\frac{p\cdot u}{p\cdot x^*}.
$$

For every $u\geq0$, the set of attainable values of $f(u)$ among all compatible technologies is precisely $[L(u),U(u)]$. The same two extremal functions attain the lower and upper envelopes for all $u$ simultaneously.

**Proof.** Set $t=\min_i u_i/x_i^*$. Then $u\geq t x^*$, so monotonicity and homogeneity imply $f(u)\geq t y^*$. If $f(u)>0$, the bundle $y^*u/f(u)$ attains $y^*$ by homogeneity. Its cost cannot be below $p\cdot x^*$, which rearranges to the upper bound; if $f(u)=0$ that bound holds trivially.

The functions $L$ and $U$ themselves are monotone, concave and homogeneous and agree with the observation. Moreover, $L\leq U$: the upper ratio is a weighted average of the component ratios with weights $p_i x_i^*/(p\cdot x^*)$. For either function, any bundle attaining $y^*$ has expenditure at least $p\cdot x^*$, so each rationalises the observed cost-minimising bundle. Each convex combination $(1-\theta)L+\theta U$ has the same properties and attains the corresponding intermediate value at $u$. This proves sharpness. $\square$

For a nonempty failure set $D$, the lower bound becomes zero and

$$
\ell_f(D)\in\left[\sum_{i\in D}\frac{p_i x_i^*}{p\cdot x^*},\,1\right].
$$

This is an exact identified interval, not a confidence interval. The lower endpoint of loss is the failed suppliers' share of observed input expenditure under the maintained model. The upper endpoint is total loss. For all suppliers lost, both endpoints equal one. It would be incorrect to read this bound as an empirical law of cascading failures: it assumes constant returns, fixed technology, known prices with baseline cost minimisation, and surviving capacities at their baseline levels. If surviving suppliers have reserve capacity or can be replaced, change the capacity vector and use the proposition again.

## Explanation of failure

A complete labelled flow table is sufficient to recover the edges of the realised exchange network. It is not sufficient to recover the feasible-production set. The graph records that a bundle was used, not which other bundles could have been used. Even an observation of optimal behaviour at one price vector does not describe preferences or technology away from the supporting cost plane.

The counterexample does not dispute the Leontief model *when fixed input coefficients are a maintained technological assumption*. Under that assumption the response is calculated from the specified technology. Rather, it shows that the fixed-coefficient interpretation cannot be inferred from the observed coefficient vector alone. We must be careful not to confuse an input-output accounting matrix with a complete model of production possibilities.

Unlike NR-001, whose counterexample changes the arrangement of a network while keeping a particular dependency rule, NR-004 holds the entire observed local arrangement fixed and varies the underlying technological rules. This is a different obstruction: even perfect measurement of the realised arrangement leaves counterfactual alternatives unobserved.

## Surviving results

### Finite observations give computable production envelopes

A natural objection is that we should observe the producer at several operating points, perhaps with different prices. In the constant-returns class there is a precise answer.

Suppose there are $m\geq1$ observations $(x^k,y^k,p^k)$ of a **single unchanged** technology, with nonzero $x^k\geq0$, $y^k>0$, and $p^k\in\mathbb R_{++}^n$. Each is taken to attain exactly $y^k$ and minimise the cost of attaining it at its own prices. Define the normalized supporting cost vectors

$$
s^k=\frac{y^k p^k}{p^k\cdot x^k}.
$$

The finite data are consistent with the stated class if and only if

$$
s^k\cdot x^j\geq y^j
\quad(1\leq j,k\leq m).
\tag{1}
$$

When (1) holds, define the envelopes

$$
\begin{aligned}
L_m(u)&=\max_{\lambda\geq0}
\left\{\sum_{k=1}^m\lambda_k y^k:
\sum_{k=1}^m\lambda_k x^k\leq u\right\},\\
U_m(u)&=\min_{1\leq k\leq m}s^k\cdot u .
\end{aligned}
$$

**Proposition 2.** The exact attainable interval for output at any capacity $u\geq0$ is $[L_m(u),U_m(u)]$. Both envelopes are themselves compatible production functions, simultaneously attaining the bounds at all $u$.

**Proof.** Each cost-minimality observation supplies an upper bound $f(u)\leq s^k\cdot u$ by the scaling argument in Proposition 1, yielding (1) and the upper envelope. By superadditivity, homogeneity and monotonicity, for every feasible $\lambda$,

$$
f(u)\geq f\left(\sum_k\lambda_k x^k\right)
\geq\sum_k\lambda_k y^k .
$$

Thus $f\geq L_m$. The maximisation has a feasible zero vector; since each nonzero $x^k$ has a positive component, each $\lambda_k$ is bounded for fixed $u$. Its feasible polytope is compact.

Conversely under (1), every feasible $\lambda$ satisfies $\sum_j\lambda_j y^j\leq s^k\cdot u$ for every $k$, which gives $L_m\leq U_m$. At $u=x^j$, the choice $\lambda_j=1$ gives $L_m(x^j)\geq y^j$ and the $j$-th supporting plane gives $U_m(x^j)\leq y^j$. Hence equality holds at every observation.

Both envelopes are nonnegative, finite, monotone, concave, homogeneous, and zero at the origin. For $L_m$, monotonicity and homogeneity follow from its feasible sets, and concavity follows by taking convex combinations of feasible maximizing vectors at two capacities. For $U_m$, these properties follow from the pointwise minimum of positive linear functions. Both are bounded by each supporting plane and attain the corresponding observed output; a bundle giving output at least $y^k$ must therefore cost at least $p^k\cdot x^k$ at prices $p^k$. This proves consistency and extremality. Convex combinations of the envelopes preserve all the observations and assumptions and attain every intermediate value at any fixed capacity. $\square$

For one observation the lower linear programme is just the maximal proportional replication of the observed input bundle, and Proposition 2 reduces to Proposition 1. Adding a compatible observation monotonically raises the lower envelope and lowers the upper envelope. Thus more data can help: some interventions become identifiable when the two bounds meet. Separate pointwise intervals should not be confused with a claim that every arbitrary selection of values between the envelopes is jointly feasible.

There is a particularly strong corollary. Suppose **every** observed $x^k$ is strictly positive, and the intervention leaves a nonzero $u$ with at least one coordinate equal to zero. Feasibility of the lower programme forces all $\lambda_k=0$, so $L_m(u)=0$. Because the supporting cost vectors are strictly positive, $U_m(u)>0$. Thus no finite collection of such compatible, full-support observations, even with prices and cost minimisation, determines whether some positive output is possible after losing a supplier. Deliberately observing alternative recipes with absent inputs can change this conclusion. The result does not cover infinite dense data together with regularity assumptions, or arbitrary changing technologies.

For a small numerical illustration, take two observations with inputs $(2,1,1)$ and $(1,2,1)$, respective prices $(1,2,1)$ and $(2,1,1)$, and output five in both cases. Their normalized supporting vectors equal the two price vectors, and (1) holds. At capacities $u=(1,1,0)$ the exact interval is $[0,3]$. An additional compatible observation at precisely that capacity, with output three and prices $(1,2,1)$, raises the lower envelope to three while the upper envelope stays three. The output under that particular intervention is now identified.

These production envelopes belong to the nonparametric production and revealed-preference tradition. Their usefulness here is to give a concrete, quantitative version of an observation-fibre argument rather than making a novelty claim for nonparametric production theory.

### From observed flows to minimal production alternatives

For fixed capacities $\bar u$, an output target $\tau>0$, and surviving supplier set $S\subseteq E$, define $u(S)_i=\bar u_i$ for $i\in S$ and zero otherwise. Write

$$
\mathcal V_f(\tau)=\{S\subseteq E:f(u(S))\geq\tau\}.
$$

By monotonicity this family is upward closed. Its inclusion-minimal members form a **clutter** (an antichain of subsets). When $0<\tau\leq f(\bar u)$, it is nonempty and contains no empty member. The minimal supplier failures that make the target impossible are exactly the inclusion-minimal sets hitting every member of this clutter: a target remains possible after failures $D$ if and only if some minimal feasible set is disjoint from $D$.

For the equal-capacity example and any $0<\tau\leq1$, the complement technology needs all $n$ suppliers. The substitute technology needs any $\lceil n\tau\rceil$ suppliers, so its minimal feasible sets are all subsets of that size. Its minimal failure sets have size $n-\lceil n\tau\rceil+1$. At the full-output target $\tau=1$ both systems need all suppliers at baseline capacities; the difference emerges at lower targets or with reserve capacity. Thus even the appropriate definition of redundancy is output- and capacity-dependent.

The envelopes provide partial information about this clutter. If $L_m(u(S))\geq\tau$, every compatible technology declares $S$ feasible; if $U_m(u(S))<\tau$, none does. Otherwise the feasibility answer differs across compatible technologies. This last equivalence includes equality at the upper bound. It follows from the sharpness of the two envelope functions and is not an assumption about a particular recipe.

The clutter at one target records attainable/not attainable, not the entire production function, quantities, switching costs or dynamics. A family of clutters across targets and capacities, or a richer feasible-transformation object, is needed for those questions.

## Open questions

- To what extent do observations at new prices, capacity interventions, and deliberately tested alternative recipes shrink the feasible-production interval? Which experiments most efficiently identify a response or a threshold-specific clutter?
- How should one combine firm-level production possibilities to obtain network-level feasible plans, particularly with shared inputs, finite capacities, cycles and final demand? Local feasibility alone may not imply global feasibility.
- How can we incorporate inventories, substitution delays, discrete recipes and increasing returns while retaining meaningful bounds on the response to a disturbance? The present envelopes rely on a convex, constant-returns technology.
- Can the production possibilities that are *created* by a transformation be described and valued independently of the transactions already observed? This leads toward the economic-discovery programme.

### Open questions from different fields

**Combinatorial learning and optimisation.** At a fixed target and capacity profile, a successful/unsuccessful production experiment is a membership query to an upward-closed family of supplier sets. For an unrestricted such family, middle-layer sets can be assigned feasible or infeasible independently: declare every smaller set infeasible and every larger set feasible. If the middle layer has size $\binom{n}{\lfloor n/2\rfloor}$, exact learning under Boolean membership queries needs at least that many queries in the worst case, since an unqueried middle-layer set could have either answer. This elementary bound concerns the unrestricted class, not the much smaller class compatible with particular production observations. The substantive question is whether price-derived envelope restrictions, small minimal recipes, or structured overlap make identification tractable, and which capacity or output-value queries can outperform Boolean tests. This is a precise learning problem about the missing feasible structure; a prior-art review of monotone Boolean learning and hypergraph reconstruction remains necessary.

## What calibration adds

**Literature result.** [Nakano and Nishimura (2026)](https://arxiv.org/abs/2609.15452v5), (1)–(7), condition on a nesting order and use baseline cost shares, then fit substitution elasticities to time-varying prices and accounting totals with regularization. This is direct economic precedent for separating the two information sets.

**Elementary derivation.** At equal prices, the normalized equal-weight two-input CES family shares the same baseline optimum. Its Leontief and linear limits recover the two extreme technologies above. The linear limit admits ties. A fitted finite elasticity and the unrestricted bounds here answer different questions.

**Proposed experiment.** Profile output after a supplier loss over all near-optimal calibrations. Report variation from data fit separately from variation suppressed by the penalty. First check whether the aggregate residual vanishes by adding up. See the [December audit, §4](../../references/2026-12-literature-integration.md).

## Reproduction and prior work

Run `python3 check.py` to verify the single-observation examples and finite-observation envelopes, and to enumerate threshold clutters and minimal failure sets in a small instance. The executable checks support the examples; the propositions are established by the proofs above. The finite linear programme is written explicitly; the check uses exact rational arithmetic and vertex enumeration on small rational instances, not an efficient general-purpose solver.

Relevant background: Afriat, S. N. (1972), *Efficiency Estimation of Production Functions*, International Economic Review 13(3), 568–598, [doi:10.2307/2525845](https://doi.org/10.2307/2525845); Varian, H. R. (1984), *The Nonparametric Approach to Production Analysis*, Econometrica 52(3), 579–597, [doi:10.2307/1913466](https://doi.org/10.2307/1913466). The counterexample uses elementary complement/substitute technologies, and the extremal construction uses standard convex production and revealed-cost ideas. No novelty claim is made for these ingredients or for the general envelope formulation before a deeper literature review. The contribution of this working note to the present programme is the explicit identifiability question, sharp capacity-response bounds, and the connection to production alternatives and clutters. See also [FND-001](../../foundations/FND-001-identifiability/README.md) for the common observation-map framework. Compile the PDF with two runs of `xelatex NR-004.tex`.

Prepared with ChatGPT for author review. This is a working draft, not a reviewed release.
