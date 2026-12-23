# Observation maps, identifiability, and sharp response bounds

Kelly J. Rose · Foundations note FND-001 · Working draft for review · 19 December 2026

## Abstract

The combinatorial structure of an interacting system, its feasible transformations, its response to intervention, and the observations available about it are distinct objects. We formalise this distinction through observation maps and their fibres. A target is exactly identifiable if and only if it is constant on every observation fibre; when exact identification fails, the attainable target set, rather than a single reconstruction, is the relevant object. For real-valued targets with bounded fibres, the diameter gives an exact minimax absolute-error bound. We examine refinement of observations, bounded measurement error, and intervention-based identification, and use the first four negative results to illustrate the framework. The aim is common mathematical language and a constructive method for subsequent notes, not a claim to invent the established mathematics of identification or optimal recovery.

## Motivation

The earlier mesoeconomic investigation began with the idea that information contained in realised exchanges might predict the resilience, development or reorganisation of an economy. To test that idea mathematically, one must distinguish the property to be predicted from the observations proposed to predict it. For example, the entropy of a flow table is directly determined by the table, but the feasible output after a supplier disappears may not be.

The first four negative results demonstrate four different obstructions. A statistic can forget labelled relations; a collection of measurements can contain only one independent coordinate under stated controls; changing the observation resolution can alter the reported statistic; and even the complete realised exchange table can omit the alternative technologies that determine response.

It is useful to put these arguments in one framework. This need not imply that they are all the same theorem. The purpose is to specify exactly what is absent, when other observations remedy the absence, and what can be concluded in the meantime.

## Hypothesis

After specifying a class of systems and a property of interest, an observation should be called sufficient for that property only when all admissible systems consistent with the observation agree on it.

When they do not agree, a more productive question than whether we can find a preferred reconstruction is: **what is the set of target values compatible with the observation, and how large is its unavoidable ambiguity?**

The basic set-theoretic and quantitative results below make that question precise and support the transition from the negative-results programme to positive work.

## Formalization

### Systems, observations and responses

Let $\mathcal S$ be a nonempty set of admissible systems. Its definition should specify entities, allowable relations and transformations, capacities and technological constraints, and, when relevant, initial conditions, transition laws, and selection or failure rules. These need not all be present in every model. In particular, realised flows and possible flows are not interchangeable.

An **observation map** $O:\mathcal S\to\mathcal Y$ specifies the data actually available, including any controls known to the observer. A **target** $T:\mathcal S\to\mathcal Z$ is the property we seek to recover. In particular, if an intervention $a$ has a specified response rule common to the model class, $T_a(s)$ denotes the target response of system $s$ under that intervention. The complete response profile, where well defined, is $T(s)=(T_a(s))_{a\in\mathcal A}$ on a specified set of admissible interventions $\mathcal A$. This is different from a state reached by an arbitrary or unspecified adaptation rule.

The observation equivalence relation and the fibre of an attainable observation $y\in O(\mathcal S)$ are

$$
s\sim_O s'\iff O(s)=O(s'),\qquad
\mathcal S_y=\{s\in\mathcal S:O(s)=y\}.
$$

The **identified set** of the target is

$$
\mathcal I_T(y)=\{T(s):s\in\mathcal S_y\}.
$$

This is a set of attainable values, not necessarily connected, convex, closed or an interval. It is relative to the chosen class; altering available interventions, failure rules, observation resolution or prior restrictions changes the question. Throughout, only consistent data are considered unless inconsistency is explicitly discussed.

### Exact identification

**Proposition 1 (factorisation).** The following are equivalent:

1. There exists a function $g:O(\mathcal S)\to\mathcal Z$ such that $T=g\circ O$ on $\mathcal S$.
2. For all $s,s'\in\mathcal S$, $O(s)=O(s')$ implies $T(s)=T(s')$.
3. $\mathcal I_T(y)$ is a singleton for every attainable $y$.

**Proof.** (1) immediately gives (2), and (2) gives (3). If (3) holds, assign each attainable $y$ its unique target value; this defines $g$ and proves (1). $\square$

The induced $g$ is unique on attained observations, with no assertion about unattained data. Equivalently, the partition into observation fibres refines the partition into target fibres. This elementary criterion imposes no continuity, algorithmic efficiency or numerical robustness on $g$. A target can be exactly identifiable but expensive or unstable to compute.

## Counterexamples and what they establish

The following notes all distinguish equal observations from equal targets. Details and operational assumptions remain in the individual proofs.

| Note | Held fixed / observed | Target not determined |
|---|---|---|
| NR-001 | All endpoint AMI values in the even-sized permutation examples | Single-unit cascade loss under the fixed essential-predecessor rule |
| NR-002 | Fixed total, margins and usual whole-table ecological measures | Rank and strong-flow support arrangement |
| NR-003 | Coarse stationary flow table and coarse path law of a strongly lumpable refinement | Fine relative ascendency; normalisation also changes under independent subdivisions |
| NR-004 | Complete realised input-output observations, even known prices and cost minimisation | Maximum output after a capacity intervention |

In NR-001, identity-preserving return-time information gives the loss distribution in the permutation class. NR-002 identifies the dimension of the statistic map at fixed margins and a regular AMI level. NR-003 distinguishes changing measurement resolution alone from changing microscopic dynamics hidden by aggregation. NR-004 changes the technology without changing realised exchanges. These are distinct mechanisms, with the same fibre language.

The natural counterexample to the factorisation hypothesis consists of two systems in one fibre whose target values differ. Such a pair excludes *every* reconstruction using only that observation on the specified class. It does not rule out prediction on a smaller admissible class or empirical correlation in a distribution of systems.

## Explanation of failure

Sometimes a fibre arises because the observation deliberately compresses the system: many labelled exchange networks can share a scalar statistic. Sometimes the observation is exhaustive for a particular description, but that description omits something required for a counterfactual. In NR-004 the transactions are known; the alternatives are not.

Even when an observation is sufficient in principle, it may be unstable under small errors. A suitable notion of sufficiency must be tied to measurement resolution, the target, and eventually the cost of acquiring additional data. An abstract inversion is not yet an operational measurement method.

The observation map should therefore not be an afterthought. Choosing entropy, a centrality score, or a flow matrix is, mathematically, choosing which systems the analysis will distinguish.

## Surviving results

### Sharp scalar ambiguity and optimal recovery

Suppose $T$ is real-valued and its identified set at $y$ is bounded. Let

$$
a(y)=\inf\mathcal I_T(y),\qquad b(y)=\sup\mathcal I_T(y),\qquad
w(y)=b(y)-a(y).
$$

The interval $[a(y),b(y)]$ is its closed interval hull. Interior values may be unattainable and the endpoints need not themselves be attained. The quantity $w(y)$ is the exact diameter of the attainable set.

**Proposition 2 (absolute-error recovery).** For this consistent datum,

$$
\inf_{t\in\mathbb R}\sup_{s\in\mathcal S_y}|T(s)-t|
=\frac{w(y)}{2}.
$$

The midpoint $(a(y)+b(y))/2$ attains the infimum. With an unrestricted real-valued deterministic estimator $g$ on $O(\mathcal S)$, if all fibres are bounded,

$$
\inf_g\sup_{s\in\mathcal S}|T(s)-g(O(s))|
=\frac12\sup_{y\in O(\mathcal S)}w(y).
$$

The supremum on the right may be infinite. If any fibre is unbounded, no finite worst-case real-valued estimate exists for that datum.

**Proof.** For any $t$, the worst-case absolute error over a nonempty bounded set is $\max\{|a-t|,|b-t|\}$, since the endpoint bounds can be approached by actual values. This is at least $(b-a)/2$ by the triangle inequality; the midpoint achieves that value. Taking the supremum over fibres gives the global lower bound for every estimator, and choosing each fibre's midpoint achieves it. $\square$

For two exhibited systems with equal observations and scalar target difference $\delta$, worst-case absolute error is at least $\delta/2$. This lower bound also holds for an estimator randomized independently of the hidden system conditional on the same data, with expected absolute error: the triangle inequality applied to its common output law forces the sum of the two expected errors to be at least $\delta$.

These are deterministic identification bounds, not statistical confidence statements. If an estimator must obey additional physical, integer, computational or continuity constraints, the midpoint need not be admissible. In a general metric target space the appropriate quantity is the smallest enclosing-ball radius (infimum over allowed estimates); half the diameter gives a lower bound, but equality is not general.

### More informative observations

An observation $O_2$ refines $O_1$ on $\mathcal S$ if $O_1=h\circ O_2$ for an appropriate function $h$ on attained data. For any $s$,

$$
\{s':O_2(s')=O_2(s)\}\subseteq
\{s':O_1(s')=O_1(s)\}.
$$

Conversely, inclusion for every $s$ implies the factorisation by Proposition 1 with $T=O_1$.

**Proposition 3 (monotonicity of ambiguity).** On matched data $y_2=O_2(s)$ and $y_1=O_1(s)$,

$$
\mathcal I_T^{(2)}(y_2)\subseteq \mathcal I_T^{(1)}(y_1).
$$

In particular, the scalar width cannot increase, and every target identified by $O_1$ is identified by $O_2$.

**Proof.** Apply $T$ to the inclusion of feasible fibres. $\square$

For two observations on the same system, the combined map $(O_1,O_2)$ always refines both. Its fibre is the intersection of their compatible-system sets. The corresponding target set is contained in the intersection of the two individual target sets, but need not be equal: the same target value may be attained by incompatible systems in the two separate fibres. One must intersect the *systems*, not only the target values. Adding a prior restriction $\mathcal S'\subseteq\mathcal S$ also narrows the compatible fibres, but should be reported as a modelling assumption, not as new evidence.

The distinction between refinement and reclassification is important. A refined observation can resolve more detail about the same system; its increased information does not mean that a numerical index computed at two resolutions is invariant. In NR-003, the aggregation relation and the fine/coarse target definitions both matter.

### Bounded measurement error

Let $d$ be a metric on $\mathcal Y$. For observed $z$ known to satisfy $d(O(s),z)\leq\varepsilon$, replace the exact fibre by

$$
\mathcal S_{z,\varepsilon}
=\{s\in\mathcal S:d(O(s),z)\leq\varepsilon\}.
$$

Take the target image of this set and apply Proposition 2 whenever it is nonempty and bounded. Define the modulus of indistinguishability at observation distance $r$ by

$$
\omega_T(r)=\sup\{|T(s)-T(s')|:
d(O(s),O(s'))\leq r\}.
$$

For each consistent $z$, the noisy target width is at most $\omega_T(2\varepsilon)$ by the triangle inequality. If a pair has distance at most $2\varepsilon$ and there exists a datum within distance $\varepsilon$ of both observations, that pair forces error at least half its target difference. Such a common datum exists, for example, if the allowable datum space is a normed vector space and contains the midpoint of the observations. In that case the supremum of noisy widths over consistent data equals $\omega_T(2\varepsilon)$; without the common-datum condition the equality need not hold.

At $\varepsilon=0$, exact identification is equivalent to $\omega_T(0)=0$. Uniformly reliable scalar recovery under vanishing bounded error additionally requires the supremum noisy width to tend to zero. In the normed-space setting this is equivalent to $\omega_T(r)\to0$ as $r\downarrow0$. Thus exact recovery does not ensure stable recovery: ill-conditioning or observation resolution may matter even when the exact factorisation exists.

### Interventions and selecting the next observation

Given an existing fibre $\mathcal S_y$, suppose an experimental operation $e$ has a specified, comparable response observation $O_e(s)$ (including the ability to implement the operation). The compatible set after observing result $z$ is

$$
\mathcal S_{y,z}^{e}=\{s\in\mathcal S_y:O_e(s)=z\}.
$$

The worst residual scalar ambiguity of this experiment is

$$
W_e(y)=\sup_{z\in O_e(\mathcal S_y)}
\operatorname{diam} T(\mathcal S_{y,z}^{e}).
$$

The experiment is exactly identifying for $T$ within the current fibre if and only if $W_e(y)=0$. For bounded real targets its minimax post-experiment error is $W_e(y)/2$ by Proposition 2 applied to the restricted class. One may compare candidate experiments by $W_e(y)$ at a given cost. This is a criterion, not a theorem asserting that inexpensive optimal experiments always exist.

For a fixed collection of experiments their combined observations successively shrink the compatible class. Adaptive experiments can be represented by the observation transcript, provided that admissible actions and their effects are included in the system model. If an experiment irreversibly changes the technology, the unchanged-system representation is insufficient unless the effect is explicitly modelled in the response map and target.

### Quantitative consequences for the research programme

- **NR-001:** the matching endpoint-AMI observations for disjoint pairs and a single ring have loss values $2/n$ and $1$ under the specified rule. Any real-valued AMI-profile-only estimator has worst-case absolute loss error at least $(1-2/n)/2$ on that pair. The return-count profile does identify the distribution of losses in the permutation class; a labelled single-unit response also requires identity-preserving return data.
- **NR-002:** identical whole-table observations can correspond to ranks two and three. The scalar ambiguity in rank is at least one; a real-valued rank estimate has worst-case absolute error at least one half. This does not identify the full attainable rank set, and the local dimension of an information level set is not itself a theorem about operational failure.
- **NR-003:** for a fixed balanced coarse flow with positive margins and nonzero joint entropy, independent and persistent tag refinements keep the coarse table and coarse stationary Markov path law fixed. The associated fine relative ascendency values approach zero and one, respectively, as the allowed refinement size grows. On a class allowing all these refinements, the scalar diameter is exactly one since $0\leq\alpha\leq1$; the minimax absolute error is one half for estimating fine $\alpha$ from that coarse datum. The endpoints need not be attained. This concerns the hidden fine index, not uncertainty about the observed coarse index.
- **NR-004:** with a single known priced observation the identified output interval is exactly $[L(u),U(u)]$ as proved there. With one lost supplier at equal baseline capacities and prices, the loss interval is exactly $[1/n,1]$, and minimax absolute error is $(1-1/n)/2$. With several compatible observations the interval becomes $[L_m(u),U_m(u)]$. The linear programme for the lower endpoint and minimum of supporting planes for the upper endpoint make abstract fibre bounds computationally meaningful in this model.

The first three pairs or families establish obstructions to particular observations. NR-004 also characterises the entire scalar identified set in its restricted model class. This is a useful pattern for future work: specify target and class, exhibit indistinguishable systems, then characterise the extremal responses or develop an observation that distinguishes them.

## Open questions

- For feasible systems defined by production clutters or finite transformations, which target-specific observation families achieve a desired residual width at minimum cost? Which are efficiently computable, and how does adaptive observation change the cost?
- Under what regularity conditions on the admissible system class and observation map do small measurement errors imply small target ambiguity? Can response bounds be obtained for capacity interventions in large networks without recovering the entire network technology?
- For dynamical or strategic systems, can observed action profiles identify possible and counterfactual actions? If not, which constraints on dynamics, payoffs or admissible interventions give useful bounds? Do not equate a single realised equilibrium with its entire game.
- How should observation resolution be chosen when coarsening preserves projected dynamics but changes the fine targets of interest? Which response quantities can be defined invariantly under the permitted changes of representation?

The particular fields and questions should be introduced only when they yield concrete mathematical problems; no general novelty claim is made here.

## Partial identification and decisions

**Literature result.** [Luo, Tsang and Yang (2026)](https://arxiv.org/abs/2609.29905v1), Lemmas 1–2 and Proposition 1, specialize partial identification to production releases $Af=y$, $f\ge0$. Restrict to the union $E$ of coordinates positive in some compatible table. Then $c^\top f$ is identified precisely when $c_E$ lies in the row space of $A_E$. Their Proposition 5 also treats the next propagation round conditional on observing the preceding response. These are prior results for this programme.

**Elementary derivation.** The width $w(y)$ concerns one target. For a finite menu with utility $V$, action $a$ is optimal throughout the fibre precisely when every difference $V(b,F)-V(a,F)$ has nonpositive supremum there. This allows ties and positive widths of individual payoffs. Compare both actions on the same system. A common optimum can therefore be cheaper to certify than a table. Conversely, with fixed margins, exact AMI on a convex fibre of normalized tables requires a singleton. See the [December audit, §§1–2](../../references/2026-12-literature-integration.md) for the proof, boundary cases and measurement problem.

## How to test a decision certificate

**[L] Literature.** [Javdani et al., Theorem 1](https://proceedings.mlr.press/v33/javdani14.pdf) address overlapping decision regions. [Jin et al., Theorem 1](https://arxiv.org/abs/2404.05900) address costly information revelation followed by recourse. The [comparison review](../../references/2024-2026-prior-art.md) distinguishes their objectives, partial identification and functional observability.

**[D] Elementary derivation.** Intersect the sets of optimal actions across compatible systems. Two disjoint sets disprove a common optimum, but pairwise intersections alone do not prove one. With a finite action menu and no common optimum, one witness excluding each action suffices. Compare the cost of removing such conflicts with the cost of learning a scalar or recovering the system. **[V]** The [supplier example](../../references/supplier-decision.md) exhibits a three-way conflict, a decision that needs fewer observations than full recovery and a missing shock measurement that no viability test replaces.

## Background and provenance

Run `python3 check.py` for small exact-arithmetic checks of the fibre, midpoint, refinement and noisy-data examples. These are illustrations; the propositions follow from the proofs.

The fibre criterion is elementary, the recovery bound is a scalar radius-of-information argument, and identified sets are standard in partial identification. See Manski, C. F. (2005), *Partial Identification with Missing Data: Concepts and Findings*, International Journal of Approximate Reasoning 39, 151–165, [doi:10.1016/j.ijar.2004.10.006](https://doi.org/10.1016/j.ijar.2004.10.006). The present note uses these ideas as common foundations for the interacting-systems research programme. It is not intended to claim a new general identification theory. See [NR-001](../../negative-results/NR-001-ami-and-cascade-loss/README.md), [NR-002](../../negative-results/NR-002-dimensional-collapse/README.md), [NR-003](../../negative-results/NR-003-classification-dependence/README.md) and [NR-004](../../negative-results/NR-004-production-flexibility/README.md) for the proofs and assumptions of the individual examples. Compile with two runs of `xelatex FND-001.tex`.

Prepared with ChatGPT for author review. Working draft; further independent mathematical and prior-art review is required.
