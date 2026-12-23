# Production clutters: sharp resilience bounds and identification by intervention

Kelly J. Rose · Research note R-003 · Working draft for review · 19 December 2026

## Abstract

Realised transactions do not determine feasible production alternatives (NR-004). We show what becomes identifiable when observations instead record whether a producer can meet a fixed output target after specified supplier failures. Minimal feasible supplier sets form a clutter, whose blocker gives all minimal failure sets. Incomplete exact intervention data determine two extremal compatible monotone viability functions; these attain sharp simultaneous bounds on failure cost and on reliability under any specified joint survival law. The bounds remain sharp even within the single-priced-observation, concave constant-returns model of NR-004 at sufficiently low targets: an explicit production function realises every nondegenerate clutter while rationalising the original cost-minimising observation. Exact recovery requires observing every minimal success and maximal failure not already known, and a boundary-search procedure gives a finite query bound. Finally, a relative-entropy ambiguity ball on the survivor law gives sharp distributionally robust failure-probability bounds, reducing to two binary KL calculations. Classical blocker duality, reliability and monotone Boolean identification provide the mathematical background; the purpose here is to integrate them into the production-identifiability programme and establish the stated economic realisation and robustness consequences, not to claim priority for the classical theory.

## Motivation

The intuition behind the original AMI work was not merely that an economy has a complicated flow table. It was that the structure of interactions ought to reveal what the economy is capable of doing when something changes. The difficulty, made explicit in NR-001 through NR-004, is that the way agents *currently* exchange does not reveal which alternative transformations are available.

Consider a small producer that can reach the same output using either suppliers $a,b$ together or suppliers $c,d$ together. A fifth supplier $e$ may or may not provide an entirely different route. A transaction with all five tells us little about this distinction. But a carefully controlled experiment -- whether the producer can attain a prespecified output with only $a,b$ available, for example -- records something about its options.

The central shift is from measuring the arrangement of a realised exchange to learning the combinatorial structure of feasible alternatives. The previous notes showed why the first kind of observation cannot substitute for the second. This note asks what can be recovered with the second kind.

The background is developed progressively in [CN-001: Clutters, blockers, and minimum failure sets](../../course-notes/CN-001-clutters-and-blockers/README.md). The observation-fibre language is introduced in [FND-001](../../foundations/FND-001-identifiability/README.md). We use the production assumptions and priced observation from [NR-004](../../negative-results/NR-004-production-flexibility/README.md) in the economic-realisation section.

## Hypothesis and formalization

Fix a finite labelled set of suppliers $E$, a vector $u\in\mathbb R_{++}^{E}$ of capacities, and a positive output target $q$. For a survivor set $S\subseteq E$, let $u^S$ agree with $u$ on $S$ and be zero off $S$. A static monotone production function $f$ defines the viability predicate

$$
v(S)=\mathbf1\{f(u^S)\ge q\}.
$$

Assume $v(\varnothing)=0$ and $v(E)=1$. These two endpoint facts are treated as known background facts throughout. They exclude the degenerate cases of an impossible target and a target attainable without suppliers. Monotonicity means $S\subseteq T$ implies $v(S)\le v(T)$: additional capacity can be left unused. We are studying maximum feasible output, not observed production choices, and hold the target, capacities of surviving suppliers, other resources and technology fixed. If an intervention also changes prices, demand, technology or other constraints, this model need not apply.

A *clutter* is a family of sets none of which properly contains another. The target-specific production clutter is

$$
\mathcal C=\min_{\subseteq}\{S:v(S)=1\}.
$$

The blocker $b(\mathcal C)$ consists of the inclusion-minimal subsets of $E$ meeting every member of $\mathcal C$. In the language of reliability theory these are minimal path and cut sets, respectively. A cost of failure set $D$ is denoted $w(D)=\sum_{i\in D}w_i$, with finite $w_i\ge0$. It need not mean money: it could represent effort, scarce resources or disruption cost. A probability law $P$ on the survivor sets is a separate modelling input; it need not be a product law, and need not arise from the observed exchange matrix.

An intervention is an exact binary observation of $v(S)$ at a chosen $S$. Let $\mathcal P$ be the positive observations (including $E$) and $\mathcal N$ the negative observations (including $\varnothing$). Data are assumed noiseless, and whether an experiment can be executed is a separate question from the mathematics of its informational content.

## Resilience identified by the complete clutter

**Proposition 1 (classical blocker interpretation).** A survivor set is successful exactly when it contains a member of $\mathcal C$. A failure set $D$ prevents the target exactly when it contains a member of $b(\mathcal C)$. In particular the smallest number of supplier losses that can cause failure is the transversal number $\tau(\mathcal C)$; the cheapest such failure has cost $\min_{D\in b(\mathcal C)}w(D)$.

**Proof.** Every successful set contains an inclusion-minimal successful set by finiteness, and every superset of a successful set is successful by monotonicity. The survivors $E\setminus D$ contain no member of $\mathcal C$ precisely when $D$ meets every member of $\mathcal C$. Every hitting set contains a minimal hitting set. Nonnegative costs imply that deleting elements cannot increase cost, so the minimum is attained at a blocker. $\square$

Consequently $\tau-1$ is the largest number of arbitrary supplier losses for which the target is guaranteed to remain attainable. This is a worst-case guarantee, not an expected output or a failure probability. For a specified survivor law the probability of success is instead

$$
R_P(v)=\sum_{S\subseteq E}P(S)v(S).
$$

The *entire* clutter identifies this number for any given law. The single scalar $\tau$ does not. For example on $E=\{a,b,c,d\}$, take $\mathcal C_1=\{ab,cd\}$ and $\mathcal C_2=\{a,b\}$, where juxtaposition means a set of elements. Both have $\tau=2$, yet with independent survival probability $1/2$ their respective reliabilities are $7/16$ and $3/4$. More alternatives do not automatically mean equal capacities, and the probability law itself is not determined by either clutter.

The dichotomy is narrower but more useful than a scalar resilience index: the full clutter determines which failures matter at a stated target, while the blocker expresses exactly the minimal obstructions. It does not determine output below or above that target, adjustment time, or how failures propagate between different producers.

## Sharp bounds from incomplete interventions

Define the two monotone functions

$$
\begin{aligned}
L(S)&=\mathbf1\{\exists A\in\mathcal P:A\subseteq S\},\\
U(S)&=\mathbf1\{\nexists B\in\mathcal N:S\subseteq B\}.
\end{aligned}
$$

The first says success is certain when an observed success is contained in $S$; the second says success remains possible unless $S$ is contained in an observed failure. The gap $L(S)=0,U(S)=1$ records exactly where monotonicity has not resolved the question.

**Theorem 2 (exact intervention envelopes).** There exists a monotone binary viability function satisfying all the data if and only if no $A\in\mathcal P$ is contained in a $B\in\mathcal N$. In that case $L$ and $U$ are themselves compatible nondegenerate viability functions. The entire observation fibre consists precisely of the monotone binary functions $v$ satisfying

$$
L\le v\le U.
$$

Thus each unknown intervention can have either outcome in a compatible model; the lower and upper envelopes are attained *simultaneously* over all survivor sets.

**Proof.** A success contained in a failure contradicts monotonicity. If there is no contradiction, the upward closure of $\mathcal P$ and downward closure of $\mathcal N$ are disjoint; $L\le U$. Both functions are monotone and agree with every observation. The endpoint facts guarantee nondegeneracy. Any compatible function must agree with all consequences of the observations, so lies between the two envelopes. Conversely, a monotone binary function between them agrees with every observed success and failure. $\square$

Let $\mathcal C_L=\min_{\subseteq}\mathcal P$ and $\mathcal B_U=\min_{\subseteq}\{E\setminus B:B\in\mathcal N\}$. Then $\mathcal C_L$ is the production clutter of $L$ and $\mathcal B_U$ is the blocker of the production clutter of $U$: the maximal negative sets of $U$ are precisely the maximal observed failures. Blocker involution gives $\mathcal C_U=b(\mathcal B_U)$.

**Corollary 3 (sharp resilience and reliability bounds).** Define $m_w(v)=\min\{w(D):v(E\setminus D)=0\}$. For every compatible function,

$$
\boxed{
\min_{D\in b(\mathcal C_L)} w(D)
\le m_w(v)\le
\min_{B\in\mathcal N}w(E\setminus B).
}
$$

Also, writing $P\{L=1\}$ for the probability of the event of guaranteed success,

$$
\boxed{P\{L=1\}\le R_P(v)\le P\{U=1\}.}
$$

Every endpoint in these two inequalities is attainable. Indeed, the same pair $L,U$ attains the respective lower and upper endpoints for every nonnegative cost vector and every joint survival law simultaneously.

**Proof.** Success becomes more common as $v$ increases pointwise, so reliability and the cheapest failure cost are both nondecreasing. Apply Proposition 1 to $L$ and $U$. In the upper case the minimum is over the complements of maximal observed failures; including nonmaximal observed failures cannot reduce that minimum since costs are nonnegative. Theorem 2 gives sharpness. $\square$

The interval for minimum failure cost is an interval of bounds, not a claim that every real value inside it is attainable: the possible values are a finite set. The exact interval width for reliability at a fixed law is $P\{L=0,U=1\}$. Thus an experiment that resolves many high-probability unknown states can be more useful for reliability than one that merely resolves many states.

## A worked production example

Let $E=\{a,b,c,d,e\}$ and suppose, besides the endpoints, we observe success at $ab$ and $cd$ and failure at $ac$ and $bd$. We have two known disjoint recipes, so losing just one supplier cannot prevent the target. But we have not established that these are the only recipes.

The extremal clutters and blockers can be computed by hand:

| Object | Pessimistic completion $L$ | Optimistic completion $U$ |
|---|---|---|
| Minimal successes | $ab,cd$ | $ab,ad,bc,cd,e$ |
| Minimal failures | $ac,ad,bc,bd$ | $ace,bde$ |
| Minimum failure size | 2 | 3 |
| Reliability at independent $p_i=1/2$ | $7/16$ | $25/32$ |

For $L$, a failure must remove at least one supplier from each known recipe, giving the four two-element blockers. For $U$, the only maximal failed survivor sets are $ac$ and $bd$, whose complements are $bde$ and $ace$. A successful survivor set in $U$ must meet both of these complements, and the five minimal ways to do so give the displayed recipes. The reliability of $L$ is the probability of at least one of the two disjoint recipes surviving. For $U$ the only failed states are subsets of $ac$ or $bd$: there are $4+4-1=7$ such states out of 32.

Therefore one can conclude from the data alone that the minimum number of failures is either two or three, and reliability lies between $7/16$ and $25/32$ under this specified law. Neither point value is yet identifiable.

Observing $v(\{e\})$ is a particularly illuminating next intervention. If it succeeds, the three disjoint recipes $ab,cd,e$ certify resilience to any two losses, so the minimum failure cardinality is exactly three, even though the full clutter may still be unknown. If it fails, the optimistic completion loses one possible recipe; it still has four pair recipes and can still have minimum failure size three. Different objectives therefore require different experiments. Recovering a scalar bound to equality is not the same task as recovering the technology.

## Economic realisation: sharpness inside the NR-004 model

It would be unsatisfactory if the sharp envelopes required arbitrary Boolean systems that could not occur in the production model motivating them. CN-001 shows how a clutter can be realised by a monotone concave homogeneous function using its blocker. The following strengthens this construction by preserving a priced observation.

Let $x^*\in\mathbb R_{++}^{E}$, $y^*>0$ and $p\in\mathbb R_{++}^{E}$ be the observed input quantities, maximum output and prices of NR-004. The observed bundle must minimise cost to attain $y^*$. Let $s_i=p_ix_i^*/(p\cdot x^*)$ be the expenditure shares, and put $s_*=\min_i s_i>0$. Interventions retain capacities $x^*$ for surviving suppliers.

**Theorem 4 (priced-observation realisation).** For every nondegenerate clutter $\mathcal C$ (a nonempty family of nonempty sets), there exists a finite nonnegative monotone concave positively homogeneous production function $f_{\mathcal C}$ with $f_{\mathcal C}(x^*)=y^*$, for which $x^*$ is cost-minimising at prices $p$ to attain $y^*$. At the binary capacity configurations $x^{*S}$,

$$
\begin{cases}
f_{\mathcal C}(x^{*S})=0,& S\text{ contains no member of }\mathcal C,\\
f_{\mathcal C}(x^{*S})\ge s_* y^*,& S\text{ contains a member of }\mathcal C.
\end{cases}
$$

In particular, for every common target $0<q\le s_*y^*$, the target-specific production clutter is exactly $\mathcal C$. All the envelopes in Theorem 2 and Corollary 3 remain simultaneously sharp within the class of technologies compatible with this single priced observation and such threshold interventions.

**Proof.** Use the explicit function

$$
f_{\mathcal C}(x)=y^*\min\left\{
\frac{p\cdot x}{p\cdot x^*},\ 
\min_{D\in b(\mathcal C)}
\frac{1}{|D|}\sum_{i\in D}\frac{x_i}{x_i^*}
\right\}.
$$

This is a finite minimum of nonnegative linear forms, hence monotone, concave and homogeneous. At $x^*$ each form equals one before multiplication by $y^*$, giving the observed output. The price form is an upper bound on the function, so any bundle attaining $y^*$ must cost at least $p\cdot x^*$. This proves cost-minimality.

If $S$ contains no feasible recipe, the complement contains some blocker $D$, so its blocker form evaluates to zero. If $S$ contains a recipe then $S$ is nonempty and meets every blocker. Its price form is $\sum_{i\in S}s_i\ge s_*$. Every blocker form is $|D\cap S|/|D|\ge1/|D|\ge1/|E|\ge s_*$, the final inequality following from the expenditure shares summing to one. Taking the minimum proves the stated quantification. The lower and upper clutters from Theorem 2 are both nondegenerate, so this construction realises both without changing the original priced observation. $\square$

**Corollary 5 (unique cost minimiser).** If $0<q<s_*y^*$, the realisation can moreover require $x^*$ to be the unique cost-minimising bundle attaining $y^*$.

**Proof.** Replace $f_{\mathcal C}$ by $(1-\epsilon)f_{\mathcal C}+\epsilon y^*\min_i(x_i/x_i^*)$ with $0<\epsilon<1-q/(s_*y^*)$. The new function has the same regularity, observed output and price upper bound. A bundle at cost exactly $p\cdot x^*$ distinct from $x^*$ has at least one input ratio strictly below one, so its minimum-ratio form is strictly below $y^*$; its other form is at most $y^*$. Hence it cannot attain $y^*$. At binary configurations with no recipe, the original function and the minimum-ratio form both vanish. With a recipe the new output is at least $(1-\epsilon)s_*y^*>q$. This preserves the clutter. $\square$

The threshold restriction matters. For a larger target a small surviving expenditure share cannot attain it: NR-004's upper envelope implies $v(S)=0$ whenever $y^*\sum_{i\in S}s_i<q$. Those additional known failures can refine the intervention envelopes, but Theorem 4 does not assert the resulting bounds remain sharp at arbitrary targets or under additional numerical production observations.

The mathematical consequence is constructive: under the low-target assumptions, observing the *entire* priced transaction and even its unique optimality does not shrink the class of possible feasibility clutters at all. Conversely, interventions that identify the clutter identify the associated binary resilience profile, independently of which compatible production function realised it.

## How many interventions identify the clutter?

Theorem 2 shows that recovery is exact if and only if $L=U$ on all subsets. Equivalently every subset either contains a measured success or is contained in a measured failure.

Define $\mathcal M=\max_{\subseteq}\{S:v(S)=0\}$, the maximal failed survivor sets; $\mathcal M=\{E\setminus D:D\in b(\mathcal C)\}$. The minimal successes and maximal failures form the two boundaries of the monotone predicate.

**Theorem 6 (exact certificates).** In the class of all nondegenerate monotone predicates, a transcript of correct observations identifies $v$ if and only if it contains a positive observation at each $A\in\mathcal C$ and a negative observation at each $B\in\mathcal M$, counting the two known endpoints as observations. In particular the smallest certifying set of observations, relative to the known endpoints, has size

$$
|\mathcal C|+|b(\mathcal C)|
-\mathbf1\{E\in\mathcal C\}
-\mathbf1\{\varnothing\in\mathcal M\}.
$$

This is a target-dependent certificate size, not necessarily the number of queries needed to find that certificate without knowing the target.

**Proof.** If $A\in\mathcal C$ is not positively observed, no proper subset is an actual success, so $L(A)=0$ although $v(A)=1$. Consequently $L$ is a different compatible model. Similarly a missing maximal failure $B\in\mathcal M$ has no observed failed superset, so $U(B)=1$ although $v(B)=0$. Conversely, when all these boundary sets have been observed, every success contains a measured minimal success and every failure lies in a measured maximal failure, so $L=U=v$. The two endpoints are known without charge; subtract precisely those that are boundary sets. $\square$

**Proposition 7 (finite adaptive boundary search).** An exact-query algorithm can identify the predicate using at most $(n+1)(|\mathcal C|+|b(\mathcal C)|)$ queries, where $n=|E|$, and never more than $2^n-2$ distinct nonendpoint queries.

**Proof.** Keep the observed labels and their monotone implications. If any set is unresolved, choose one and test it. If it succeeds, attempt to delete its elements one at a time, retaining each deletion that preserves success. A deletion that fails cannot become successful after more deletions, by monotonicity. After at most $n$ deletion tests the resulting set is a true minimal success. It was not already observed: if it had been, the original chosen set would already be known successful. If the initial query fails, perform the dual procedure of adding elements while preserving failure. This discovers a previously unobserved maximal failure in at most $n$ additional tests. Each iteration therefore discovers a distinct actual boundary set, and there are $|\mathcal C|+|b(\mathcal C)|$ in total. Cache all labels and infer their monotone consequences to avoid repeated oracle queries. The initial known endpoints and the finite cube give the second bound. $\square$

Selecting an unresolved set efficiently is a separate computational problem. When success and failure certificates are large, merely enumerating all feasible sets can be prohibitive. Even with a cheap production oracle, the time spent checking whether two antichains cover the Boolean cube need not be small. Recognising this distinction connects the economic experiment to the well-studied monotone Boolean identification and dualization problems of Bioch and Ibaraki (1995) and Fredman and Khachiyan (1996).

An unavoidable example is the $k$-out-of-$n$ predicate ($1<k<n$): $v(S)=1$ exactly if $|S|\ge k$. There are $\binom nk$ minimal successes and $\binom n{k-1}$ maximal failures. For middle-layer $k$ their sum grows exponentially in $n$, even though the predicate has a very short threshold description. The certificate bound is for identification among *all* monotone predicates, not identification under the prior promise of a known threshold form. By Theorem 4 this exponential obstruction persists within the specified low-target priced production class; the additional economic regularity by itself supplies no such promise.

## Failure probability under relative-entropy uncertainty

So far the supplier survival law has been taken as known. The original programme also investigated whether relative entropy could acquire operational meaning beyond a scalar measure of realised exchange. Here it enters a different, precisely specified comparison: the possible discrepancy between a reference distribution $Q$ on supplier survivor states and their actual joint law $P$.

Assume $Q(S)>0$ for every $S\subseteq E$. For a finite radius $\rho\ge0$, admit laws with

$$
D_{\mathrm{KL}}(P\Vert Q)=\sum_S P(S)\log\frac{P(S)}{Q(S)}\le\rho.
$$

Use the natural logarithm and the convention $0\log0=0$. This is not AMI of the transaction table; $P,Q$ are laws on the entire survivor configuration. No independence assumption is made. The radius is a modelling choice, not a confidence level inferred from the data.

For an event $F$ with reference probability $r=Q(F)\in(0,1)$, define the binary divergence

$$
d(t\Vert r)=t\log(t/r)+(1-t)\log((1-t)/(1-r))
$$

and define $a_\rho(r)$ and $b_\rho(r)$ as the minimum and maximum $t\in[0,1]$ satisfying $d(t\Vert r)\le\rho$. These endpoints exist and can be computed by one-dimensional convex root finding (the endpoints 0 or 1 are included whenever feasible).

**Proposition 8 (sharp ambiguity with uncertain technology and law).** Let $F_U=\{S:U(S)=0\}$ and $F_L=\{S:L(S)=0\}$ from Theorem 2. If the technology and survivor distribution can vary independently over the compatible predicate class and the stated KL ball, respectively, the sharp bounds on the failure probability are

$$
\boxed{
a_\rho(Q(F_U))\le P\{v=0\}\le b_\rho(Q(F_L)).
}
$$

The endpoints are jointly feasible choices of a technology and a law (different choices in general). At $\rho=0$ they reduce to the complement of the nominal bounds in Corollary 3. The same conclusion holds in the low-target priced model by Theorem 4.

**Proof.** Since $L\le v\le U$, $F_U\subseteq\{v=0\}\subseteq F_L$. For each fixed law, the smallest and largest failure probabilities occur at $U$ and $L$. For any fixed nontrivial event $F$ let $t=P(F)$ and $r=Q(F)$. Decomposing the sum defining relative entropy over $F$ and its complement gives the standard conditional relative-entropy identity

$$
\begin{aligned}
D(P\Vert Q)=d(t\Vert r)
&+tD(P(\cdot\mid F)\Vert Q(\cdot\mid F))\\
&+(1-t)D(P(\cdot\mid F^c)\Vert Q(\cdot\mid F^c)).
\end{aligned}
$$

Terms weighted by zero are omitted. Nonnegativity implies $d(t\Vert r)\le\rho$. Conversely every $t$ satisfying that inequality is feasible: set $P(S)=tQ(S)/r$ on $F$ and $P(S)=(1-t)Q(S)/(1-r)$ outside it, so both conditional divergences vanish. Thus the exact attainable event-probability interval has the defined binary endpoints. Apply this to $F_U,F_L$, which are nontrivial because the known endpoints have opposite labels and $Q$ has full support. $\square$

In the five-supplier example with a uniform reference law on all 32 survivor states, $Q(F_U)=7/32$ and $Q(F_L)=9/16$. A KL radius of $0.05$ nats enlarges the nominal failure interval $[7/32,9/16]$ to approximately $[0.0990,0.7159]$ (the numerical check below solves the two scalar equations). The two sources of uncertainty are conceptually different: more viability experiments can narrow the structural envelope; better information about the failure process can narrow the law ambiguity. Neither is automatically resolved by knowing the AMI of ordinary exchanges.

This elementary event reweighting is a standard consequence of the KL chain rule and is related to distributionally robust chance constraints. Our application combines it with the exact production-intervention envelope. The improvement over a generic Pinsker-type estimate is exactness for the specified uncertainty class, not a universal economic interpretation of relative entropy.

## Surviving results and open questions

The core mathematical objects have clear operational meaning. A production clutter specifies viable alternatives; its blocker specifies the minimal ways those alternatives can all be destroyed. With incomplete exact interventions, the data give two explicit extremal structures. These give sharp bounds without choosing a parametric production function. At sufficiently low targets, the extremal structures are realised even by the concave homogeneous price-rationalising technologies of NR-004.

Several questions remain inside the programme:

- At higher output targets, which clutters are realisable under a fixed priced observation, rather than merely compatible with the observed binary labels? Can the exact class be characterised using convex duality or a finite feasibility system? How do multiple numerical and priced observations restrict it?
- How should experiments be selected when the objective is minimum failure cost, or reliability under an uncertain law, rather than full recovery? The exact envelope is a starting point for value-of-information calculations under experiment costs. When is recovering the complete clutter wasteful?
- A single clutter is tied to a fixed capacity vector and output target. As targets vary, their successful families are nested. Which nested families arise from a common concave homogeneous production function, and what additional consistency restrictions follow? This would bring quantities back into the set-system model without abandoning its combinatorial structure.
- With several producers, capacity constraints and shared resources, local feasibility does not automatically imply simultaneous global feasibility. Which composition rules preserve monotone viability, and how do local blockers combine in a network of complementary transformations? A formal joint resource model is needed before applying the single-producer results.

### Open questions from different fields

**Computational complexity and learning.** Monotone Boolean identification and hypergraph dualization already supply a substantial literature. The specific economic question is whether restricted families of viable production recipes (bounded rank, limited complements, or structured resource-sharing) admit efficient adaptive experiments for *resilience* even when learning all recipes is expensive. Distinguish oracle query count, computation time and physical experiment cost. The present exponential certificate example makes these distinctions substantive.

**Information theory and robust optimization.** Proposition 8 uses a KL ball around a survivor-state law, not around the realised flow matrix. What if only marginal supplier-failure rates or limited joint statistics are known, together with a divergence budget? Conditional reweighting may then violate these constraints. Characterise the sharp bounds with those constraints, and identify whether a useful reduced divergence or dual certificate exists. This is a natural point of contact with the author's earlier KL and financial-mathematical investigations, but no particular further historical result is asserted without the author's notes.

These questions are research directions arising from the model, not claims that the wider literature has left them unsolved.

## Shared causes of supplier failures

**Elementary derivation.** Let $D_i$ be the set of primitive resources all required for supplier $i$ to operate. Replace each minimal recipe $S$ by $\bigcup_{i\in S}D_i$ and minimize by inclusion. This gives exactly the successful resource clutter, since a recipe works iff every resource in its union survives. Its blocker gives minimal resource failures. Two disjoint supplier alternatives can now share a singleton cut. Theorem 2 still applies at the chosen level with the induced joint law.

**Literature result.** [Ang, Iancu and Swinney (2017)](https://doi.org/10.1287/mnsc.2016.2471) model overlapping suppliers. [Sanabria (2026)](https://arxiv.org/abs/2607.17491v4), Theorem 3, shows how equal-length walks carrying a common innovation create variance cross terms. That calculation concerns linear stochastic propagation. It gives no independence assumption for binary recipe events.

**Research question (conjectural).** Which dependency measurements certify the best reinforcement at a fixed output target and time horizon? See the [December audit, §§4–5](../../references/2026-12-literature-integration.md).

## Which decision needs another supplier test?

**[L] Literature.** [Gerbner et al., Theorem 1.5](https://arxiv.org/abs/2411.19833) treat the same membership oracle with a known number of minimal successes. [Kobayashi, Kurita and Wasa](https://arxiv.org/abs/2610.11473v2) and [Elbassioni, Gajjala and Ray, Theorem 1.1](https://arxiv.org/html/2612.11633v2) report conditional lower and constructive upper bounds respectively for explicit monotone duality testing. Both are recent preprints. Count oracle calls in Proposition 7 separately from the work of locating an unresolved set. The unrestricted certificate in Theorem 6 need not be necessary with extra structural information.

**[D] Elementary derivation.** The success probability of each protection is monotone in the predicate. A difference of two probabilities can have coefficients of either sign. Checking the lower and upper predicates alone can therefore miss a better rival. With one priced full bundle as in [R-005](../R-005-production-clutter-geometry/README.md), fixed action laws and exact binary tests, maximize each difference by maximum closure on the inclusion order. This reduction is classical. Its explicit graph can be exponential.

**[V] Verified computation.** The [three-supplier comparison](../../references/supplier-decision.md) gives the reduction, a counterexample, and fixed and adaptive test counts. At target 1 the decision costs four or two tests depending on the specified outage law. The predicate costs six. **[C]** Which savings remain at higher targets or when the joint shock law must also be learned? See the [review](../../references/2024-2026-prior-art.md) for the component-importance and elicitation precedents.

## Background and provenance

- Edmonds, J., and Fulkerson, D. R. (1970). *Bottleneck Extrema*. Journal of Combinatorial Theory 8(3), 299–306. [DOI](https://doi.org/10.1016/S0021-9800(70)80083-7). Classical blocker duality.
- Cornuéjols, G. (2001). *Combinatorial Optimization: Packing and Covering*. CBMS-NSF Regional Conference Series in Applied Mathematics 74, SIAM. [DOI](https://doi.org/10.1137/1.9780898717105). Clutter language and covering/packing background.
- Bioch, J. C., and Ibaraki, T. (1995). *Complexity of Identification and Dualization of Positive Boolean Functions*. Information and Computation 123(1), 50–63. [DOI](https://doi.org/10.1006/inco.1995.1157). Membership-query identification of both Boolean boundaries and its relationship to dualization.
- Fredman, M. L., and Khachiyan, L. (1996). *On the Complexity of Dualization of Monotone Disjunctive Normal Forms*. Journal of Algorithms 21, 618–628. [DOI](https://doi.org/10.1006/jagm.1996.0062). Quasipolynomial duality-testing algorithms.
- El-Neweihi, E. (1980). *A Relationship Between Partial Derivatives of the Reliability Function of a Coherent System and its Minimal Path (Cut) Sets*. Mathematics of Operations Research 5(4), 553–555. [DOI](https://doi.org/10.1287/moor.5.4.553). Related coherent-system reliability framework.
- Hu, Z., and Hong, L. J. (2012). *Kullback-Leibler Divergence Constrained Distributionally Robust Optimization*. [Working paper](https://optimization-online.org/2012/11/3677/). Related KL-constrained chance problems.

The classical mathematical components are attributed above; the production interpretation, priced-observation construction and combined bounds are presented as derived mathematical results for author and literature review. No novelty or priority claim is made. The author has described earlier work on AMI and KL divergence; the specific further KL results from that work have not yet been supplied and are not reconstructed by conjecture. Run `python3 check.py` for exhaustive small examples, the construction, and the KL bounds; compile with two runs of `xelatex R-003.tex`.

Prepared with ChatGPT for author review. Working draft, not a reviewed publication.
