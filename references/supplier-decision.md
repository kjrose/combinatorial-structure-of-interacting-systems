# Which supplier should we protect?

**23 December 2026 · Worked example for the [roadmap](../ROADMAP.md) · No experiment number**

**[V]** With three suppliers and the price observation below, six binary tests are necessary in the worst case to learn the entire viability predicate at output target 1. The best single protection can be certified with four tests under independent outages and two under a specified shared shock. If the shock law itself is hidden, *even all eight labels can be insufficient*. These numbers concern this finite problem only.

**[D]** Labels here denote elementary derivations and definitions [D], source results [L], verified computations [V], research questions [C] and proposed experiments [P]. See the [comparative review](2024-2026-prior-art.md) for full citations and priority limits.

## Model and what is observed

**[D]** Suppliers A, B and C have unit capacities and unit prices. The full bundle produces 3 and minimizes expenditure for 3 over all nonnegative bundles. Maintain the monotone, concave, constant-returns model of [R-005](../results/R-005-production-clutter-geometry/README.md) with no extra shared production constraint. Fix one output target $t$ and write $v(S)$ for whether the available set $S$ can reach it. A unit-cost experiment returns that exact bit. The empty set fails and the full set succeeds. A successful pair need not be a minimal recipe.

**[D]** By the single-target test in R-005, a nondegenerate monotone predicate is compatible precisely when every minimal success has size at least $t$. Indeed the observed supporting price values each available supplier at one output unit. Conversely include the full activity at 3 and every minimal success at $t$ in the fractional activity model. A losing set supports none of them. We enumerate the targets **separately**. Two separately admissible predicates need not have a common technology.

**[D]** One equal-cost protection makes the selected supplier available regardless of the initial survivor set $S$ and leaves everybody else unchanged. Its utility is the success probability $U_a(v,p)=\sum_S p(S)v(S\cup\{a\})$. This is an ideal backup including any common input needed by that supplier. A different intervention, such as hardening a plant while leaving its power supply exposed, needs another response map.

- **[D] Independent.** Every supplier survives independently with probability one half. Each of eight masks has probability 1/8.
- **[D] AB.** Exactly AB or C survives, with equal probability. A and B move together and C moves oppositely. Individual survival probabilities remain one half.
- **[D] BC.** Exactly BC or A survives, with equal probability. This law is used in the final impossibility example.

**[L]** Under independent survival the Birnbaum importance of component $a$ is the partial derivative of success probability in its reliability [Rausand–Høyland, §5.2]. **[D]** Multilinearity makes the gain from perfect protection equal to that derivative times the failure probability. Hence in the independent panel the best protection is a classical component-importance question with an *unknown predicate*. This derivative shortcut does not carry over unchanged to correlated shocks.

## What counts as solving the decision?

**[D]** For a nonempty cell $B$ of compatible worlds $w=(v,p)$ and deterministic actions, define

$$
R(B)=\min_a\max_{w\in B}\bigl[\max_b U_b(w)-U_a(w)\bigr].
$$

**[D]** A common optimum exists iff $R=0$. Ties are allowed. The comparison always uses the same world on both sides. For tolerance $e$, world $w$ accepts all actions within $e$ of its optimum. Stop iff all remaining worlds share an acceptable action. No prior weights on technologies enter this calculation.

**[D]** For an exact adaptive policy let $d_e(B)=0$ when $R(B)\le e$. Otherwise minimize $1+\max_y d_e(B_{q,y})$ over tests $q$ splitting the cell, where $B_{q,y}$ retains worlds answering $y$. If none splits, use infinity. Every first test incurs the worst branch cost, and attaching optimal subtrees attains the recurrence by induction on cell size. To learn the predicate instead, stop when the cell contains a single distinct $v$. This need not identify the production function or the shock law.

**[L]** Javdani et al. (2014), Theorem 1, already give a hyperedge characterization of overlapping decision regions. **[D]** Here is a direct fixed-test formulation. Call a family of worlds conflicting if its acceptable-action sets have empty intersection. A fixed panel succeeds iff it includes a test with nonconstant answers on each inclusion-minimal conflicting family. Necessity follows because unsplit worlds give identical transcripts. For sufficiency, any unacceptable transcript cell contains a minimal conflict. Thus minimum-cost panels reduce to weighted hitting set on these test lists. With $m$ actions every minimal conflict contains at most $m$ worlds, since one witness excluding each action suffices. Empty test lists certify impossibility. This counts conflicts in a given explicit world list, which itself may be enormous.

**[V]** With independent outages and sole recipes AB, AC and BC in three separate worlds, the optimal action sets are AB, AC and BC respectively. Each pair of worlds admits a common action. All three together do not. A search for just two worlds with disjoint optimum sets can miss failure of identification.

### A tractable subproblem on the explicit observation set

**[D]** For a fixed law and ordered pair of actions, collect the coefficients of $v(T)$ in the advantage of $b$ over $a$,

$$
c_T=\Pr(S\cup\{b\}=T)-\Pr(S\cup\{a\}=T).
$$

**[D]** Propagate all measured successes upwards and failures downwards, including all failures forced by the single price observation. Reject a contradiction. On the remaining subsets the possible ones form exactly the upward-closed sets. In the inclusion graph on those subsets, direct each cover edge upward. Add a source edge of capacity $c_T$ for positive coefficients, and a sink edge of capacity $-c_T$ for negative coefficients. Give each implication capacity greater than the sum of absolute coefficients.

**[L]** This is the maximum-closure reduction of Picard and Queyranne (1975). **[D]** A minimum cut never cuts an implication, since placing all free vertices on the sink side costs less. Its free source side maximizes the signed sum. The sharp advantage is the fixed-one contribution plus the sum of positive free weights minus the cut capacity. Compare all rivals and then minimize over actions. This works in polynomial time in the explicit graph, which can have $2^n$ vertices. Coupled output levels, additional technology inequalities or a restricted count of recipes require a separate feasibility argument. **[V]** The script implements a second version with all vertices present and large-capacity arcs enforcing fixed labels. It checks all $2\times3^6$ partial transcripts (two targets and three statuses for each nonendpoint label), including consistency rejection. On feasible transcripts, all 11,376 ordered comparisons across three laws and six ordered pairs agree with direct enumeration.

**[V]** At target 1 the smallest and largest predicates both tie all actions under independent outages. A predicate between the two extremes with sole recipe BC strictly prefers B or C to A. Therefore testing only the two extremal predicates from [R-003](../results/R-003-production-clutter-resilience/README.md) does not generally certify an optimal action, even though their utilities bound every individual action sharply.

## Exact comparison

**[V]** Run `python3 references/decision-checks.py` without optimization flags. The [script](decision-checks.py) checks the twelve rows with rational arithmetic. It enumerates every admissible truth table, solves the adaptive recurrence and independently searches all fixed panels by increasing size. Both test counts agree in each displayed case. This is no general equivalence. In the code A, B and C are bits 1, 2 and 4. Each additional observation is cumulative. Width is the range of A's success probability. Regret is measured in success probability. The last three columns are additional worst-case test counts.

| Target | Law | Observations | Predicates | Width | Regret | Exact action | Within 1/4 | Full predicate |
|---|---|---|---:|---:|---:|---:|---:|---:|
| 1 | Independent | Endpoints | 18 | 3/4 | 1/2 | 4 | 2 | 6 |
| 1 | Independent | AB succeeds | 13 | 1/2 | 1/2 | 3 | 1 | 5 |
| 1 | Independent | Also AC fails | 3 | 0 | 0 | 0 | 0 | 2 |
| 1 | AB | Endpoints | 18 | 1 | 1/2 | 2 | 2 | 6 |
| 1 | AB | AB succeeds | 13 | 1/2 | 1/2 | 1 | 1 | 5 |
| 1 | AB | Also AC fails | 3 | 0 | 0 | 0 | 0 | 2 |
| 2 | Independent | Endpoints | 8 | 1/2 | 1/4 | 2 | 0 | 3 |
| 2 | Independent | AB succeeds | 4 | 1/4 | 1/4 | 1 | 0 | 2 |
| 2 | Independent | Also AC fails | 2 | 0 | 0 | 0 | 0 | 1 |
| 2 | AB | Endpoints | 8 | 1 | 1/2 | 2 | 2 | 3 |
| 2 | AB | AB succeeds | 4 | 1/2 | 1/2 | 1 | 1 | 2 |
| 2 | AB | Also AC fails | 2 | 0 | 0 | 0 | 0 | 1 |

**[V]** At target 1 the fixed panel A, B, AC, BC suffices for the independent case. AB, AC suffices under law AB. **[D]** In the latter case if AB fails, C guarantees at least one half and neither rival can do better. If AB and AC both work, A guarantees success. If AB works and AC fails, B weakly dominates the other choices. The first observation can lower payoff width while leaving worst regret unchanged.

**[D]** After AB succeeds and AC fails, all successful sets must contain B. Under the independent and AB laws, replacing another protection by B cannot hurt here. To see this, the possible minimal recipe lists are B alone, AB alone, or AB together with BC. Under either displayed law B is optimal in each case. This assertion concerns these two laws. With an arbitrary survivor distribution, ensuring B need not beat ensuring a missing complement.

## When more supplier tests cannot help

**[V]** Suppose the only recipe is ABC. Under law AB the protection payoffs in A, B, C order are $(0,0,1/2)$. Under law BC they are $(1/2,0,0)$. All viability tests agree, all one-firm survival probabilities agree and the optimal actions are disjoint. Deterministic minimax regret is 1/2. **[D]** A fair randomization between A and C achieves 1/4 and no mixture improves on it, since the smaller of the two selection probabilities is at most one half. Randomization changes the problem.

**[D]** An exact joint statistic separates these two laws, for example the chance A and B both survive is 1/2 versus 0. Even one correctly observed full survivor mask discriminates here because the supports are disjoint. A finite sample need not identify more general laws. A viability oracle supplies no such frequency information.

**[C]** How does the minimum test count change with bounded recipe size, price restrictions or a priced menu of joint outage observations? **[P]** For four and five suppliers, compare exact and approximate decisions, including randomization as a separate benchmark. Validate every cut against enumeration on small instances. Report query depth, computation time, explicit graph size and the cost of observing dependence separately. An instance with no savings is an informative outcome.
