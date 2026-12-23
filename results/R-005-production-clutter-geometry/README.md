# The geometry of production clutters across output targets

Kelly J. Rose · R-005 · Working draft for review · 19 December 2026

## Which supplier alternatives can coexist?

Suppose any two of three suppliers can keep a plant producing 100 units a day. Can the plant fail to reach 150 with all three available? The first thing I would want to know is whether the three ways of producing 100 compete for something we have left out of the model.

If suppliers are the only scarce inputs and activities can be scaled and combined, run each pair at half scale. Each supplier appears twice, so the three activities together use exactly one full allocation of each supplier. Their combined output is 150. An unrecorded machine or a compulsory minimum batch size could change the answer.

[NR-004](../../negative-results/NR-004-production-flexibility/README.md) asks how much capacity response can be inferred from realised purchases. [R-003](../R-003-production-clutter-resilience/README.md) adds binary interventions at one target. Here we ask whether the answers at several targets could come from **one** production function. [CN-003](../../course-notes/CN-003-convexity-and-production/README.md) develops the linear programming background.

## The tempting hypothesis

As the target rises, the family of successful supplier sets can only shrink. One might hope this nesting, together with compatibility at each level separately, suffices. The three-supplier example disproves this even without prices.

At 100 let the minimal successes be the three pairs. At 150 let no set succeed. The first level alone is realised by 50 times the sum of available unit inputs. The second alone is realised by 40 times their sum. The successful families are nested, yet the half-scale calculation rules out their joint realisation.

## Model and observations

Take a finite nonempty supplier set $N$, positive capacities $c_i$, and write $c_S$ for the vector equal to $c$ on $S$ and zero elsewhere. A technology $f$ on the nonnegative orthant is finite, nonnegative, nondecreasing, concave and homogeneous of degree one. Hence $f(0)=0$ and

$$
f(x+y)=2f((x+y)/2)\ge f(x)+f(y).
$$

The attainable output with survivors $S$ is $f(c_S)$ by monotonicity. At a positive target $t$, the clutter consists of the inclusion-minimal successful sets. Its upward closure contains all successes. Only these closures have to nest. A singleton can be replaced by a pair as the target rises.

Allow three finite lists of observations.

- A success at bundle $a$ gives $f(a)\ge b$ for $b>0$.
- A failure at bundle $u$ gives $f(u)<d$ for $d>0$. Equality counts as success.
- A priced observation $(x^k,y_k,p^k)$ gives positive output $y_k$ at a nonzero bundle $x^k$ minimising cost for that output at strictly positive prices $p^k$. Ties are allowed. Add $(x^k,y_k)$ to the success list and set $q^k=y_k p^k/(p^k\cdot x^k)$.

All bundles are nonnegative. Reject a positive success at zero. An exact unpriced observation can also be recorded by adding a success and a weak upper bound at the same bundle.

For a priced observation the supporting inequality is $f(z)\le q^k\cdot z$ for every $z$. Indeed, when $f(z)>0$, scaling $z$ to output $y_k$ cannot undercut observed cost. Conversely the inequality and the recorded success force equality at $x^k$ and certify cost minimisation.

## A finite compatibility test

Index all successes, including the priced bundles, by $j$. Let $A$ have columns $a_j$ and let $b_j$ be the corresponding outputs. Define

$$
L(z)=\max\{b^\top\lambda:A\lambda\le z,\ \lambda\ge0\}.
$$

With no columns set $L=0$. Each column consumes a positive amount of some input, so its scale is bounded for fixed $z$. The zero vector is feasible and the maximum is attained.

**Theorem.** One admissible technology fits all observations if and only if both tests pass.

1. For every price observation and success, $b_j\le q^k\cdot a_j$.
2. For every failure, $L(u)<d$. For a weak upper bound use $L(u)\le d$.

When the tests pass, $L$ is the pointwise least compatible technology.

**Proof.** Scaling and adding activities, then discarding unused inputs, shows $f(z)\ge b^\top\lambda$ for every feasible packing. Taking the maximum gives $f\ge L$, proving necessity together with the supporting inequalities.

Increasing capacities enlarges the feasible set. Scaling a packing and scaling it back proves homogeneity for positive scales. At zero only the zero packing is possible. Adding optimal packings proves superadditivity, which together with homogeneity gives concavity. Each column can run once at its own bundle. For every feasible packing the first test gives

$$
b^\top\lambda\le q^k\cdot A\lambda\le q^k\cdot z.
$$

Thus $L$ satisfies every supporting inequality and every success. The second test enforces every failure. This single witness works simultaneously at all bundles. This proves the theorem.

**Certificates.** A packing reaching a failed target refutes the data. By finite LP duality, a compatible strict failure has a certificate $w\ge0$ with $A^\top w\ge b$ and $w\cdot u<d$. These shadow prices may differ between failures. They need not equal an observed price vector. For rational data one can compare exact rational optima. A solver tolerance alone cannot settle a strict comparison at equality.

## From clutters to the tests

At each recorded level add only the minimal successes as columns with output equal to the target. Test only maximal unsuccessful sets at that level. Every successful set contains a minimal success and every unsuccessful set lies in a maximal failure, so monotonicity supplies the rest. A maximal unsuccessful survivor set is the complement of a minimal hitting set of the clutter, as in [CN-001](../../course-notes/CN-001-clutters-and-blockers/README.md). The empty clutter requires testing the full set as a failure. A clutter containing the empty set is impossible at positive output.

A useful simplification follows for fixed capacities. At a failed survivor set $S$, only columns supported inside $S$ can run. For survivor columns alone, divide each capacity row by $c_i$. The programme becomes fractional packing of subsets of $S$ weighted by their recorded targets. General priced bundles must retain their actual input proportions. The number of maximal failures can be exponential. Finiteness gives no polynomial enumeration guarantee.

## A price observation that changes the answer

Take unit capacities and the three pair successes at 100. At full capacity the half-pair packing gives 150. Weights 50 on each input cover every pair at cost 100, giving the matching upper bound on the packing optimum. Thus the least possible full output is exactly 150.

Now observe the full bundle producing 150 at equal prices. Its normalised support is $(50,50,50)$, so the price test passes and full output is pinned down. Change only the price vector to $(1,1,2)$. The normalised support becomes $(37.5,37.5,75)$. The first pair costs only 75 in output units. Scaling its 100-unit activity by 1.5 would produce 150 for a cost of 3 against the observed 4. The priced observation is impossible even though the unpriced production levels remain compatible. The scaling comparison assumes the cost problem allows all nonnegative bundles. Procurement caps in that problem would require a different test.

## What survives at a single target?

With one priced full bundle $c$ of output $y$, a nonempty clutter of nonempty subsets is realisable at target $t>0$ exactly when every minimal success $E$ satisfies

$$
t\le y\,\frac{p\cdot c_E}{p\cdot c}.
$$

Necessity is the price test. For sufficiency use the pair of column types $(c,y)$ and $(c_E,t)$ for each edge. A losing survivor set omits at least one input from every column, so its packing value is zero. This sharpens the sufficiently low target statement for this particular capacity convention. For an empty clutter the criterion is simply $t>y$.

## Relation to earlier work

For complete unpriced values $v(S)$ at all survivor sets, with $v(\varnothing)=0$ and nonnegative values, the test says each coalition equals its fractional packing value. Add zero-output singleton activities to absorb slack, or fill slack with the recorded nonnegative singleton activities. This gives the same optimum with equality constraints. By LP duality each subgame then has a core allocation, a vector summing to its value and covering every subcoalition's value. Conversely any such allocation bounds each fractional packing, and the coalition itself attains its value. This is total balancedness.

Shapley and Shubik, [On Market Games](https://doi.org/10.1016/0022-0531(69)90008-8), Journal of Economic Theory 1 (1969), 9–25, §§4.1–4.2, give the direct market and cover construction. The packing principle is classical. The purpose here is to combine partial target observations, strict failures and priced data in the notation of NR-004 and R-003. Priority for this formulation remains to be assessed against work on partial games and nonparametric production.

## Prior art and a decision benchmark

**[L] Literature.** [Černý, Proposition 3](https://kam.mff.cuni.cz/~cerny/data/papers/positivity-revisited.pdf) treats extensions with nonnegative dividends. [Úradník et al., §§3–4](https://arxiv.org/abs/2402.01930) select coalition disclosures for an allocation gap under superadditivity. [Youmbi Fotso, M’boueke and Pongou, Theorem 1](https://samsonmboueke.com/files/productivity_analysis.pdf) study a common concave technology with productivity shifters. These comparisons narrow the scope of any claim about partial observations.

**[D] Elementary derivation.** With singleton values zero, the pair example above has triple dividend 150 − 3 × 100 = −150 even though it passes the packing test. Positivity would therefore impose a stronger requirement here. The [worked decision example](../../references/supplier-decision.md) uses the single-target price test separately at each output. It makes no joint feasibility inference from those separate checks. **[C]** Which simultaneous tests remain decisive when date-specific productivity changes are allowed? See the [comparison review](../../references/2024-2026-prior-art.md).

## Questions for further work

- Given only the minimal success lists, can we find a violated failure inequality without generating every maximal failure?
- Which next supplier test most reduces the range of a specified output under several price observations?
- What changes when a shared unobserved input limits simultaneous production? The opening example suggests a way to test sensitivity to that assumption.

Run **python3 check.py** for the worked examples. The calculations illustrate the proof and do not establish novelty.
