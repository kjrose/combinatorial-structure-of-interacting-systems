# Research programme roadmap

Working research plan · 19 December 2026

This is a living agenda, not a list of established or claimed new results. The programme grew out of attempts to understand organisation and change in economies and ecological systems through flow networks and information theory, including possible thermodynamic and financial interpretations. The challenge is to retain the original intuition while distinguishing mathematical identities, model-dependent interpretations, limitations of observations, and genuinely new structural or dynamical questions.

### Immediate test across the programme · 23 December 2026

**[P] Proposed experiment.** Which observation settles a specified decision at the least cost? Begin with one output target and one supplier to protect. State the observed prices and capacities, allowed technologies, joint failure law, protection mechanism, horizon, utility, test menu and cost. Compare the minimum cost of certifying an action, bounding a property to tolerance and learning the full viability predicate. Follow the [worked example and executable checks](references/supplier-decision.md) and the [2024–26 prior-art review](references/2024-2026-prior-art.md). The [December audit](references/2026-12-literature-integration.md) covers the flow and measurement identities.

**[D] Decision rule.** Use one compatible system for both sides of each payoff comparison. Either exhibit a common optimal action across the fibre or give a family with no common optimum. Two witnesses suffice for some failures. Ties can require more. If no available test separates a conflict, name the missing observation. Distinguish exact decisions, minimax regret and probabilistic prediction.

**[V] First finite check.** At target 1 in the three-supplier example, worst-case exact decision cost is four tests under independent outages and two under the stated correlated law. Complete predicate recovery costs six. With the dependence law unknown, even a known predicate can leave the decision unresolved. These counts use equal test costs and deterministic actions.

**[P] Next comparison.** Repeat with four suppliers, then vary the target and the cost of observing joint outages. Record the observation, feasible systems, sharp widths, common action or conflicting worlds, regret, query cost and solver time. Keep cases with no advantage. Apply the same reporting standard to network reconstruction, deletion experiments, investment dynamics and hidden dissipation only after defining their respective actions and responses. Keep earlier failed tests visible. No new series number or priority claim follows.

## 1. Observability and negative results

The first four working notes establish a progression from a particular statistic to broader questions about what observations can identify, culminating in feasible production alternatives. See the [four-note synthesis](negative-results/NR-001-004-review.md) and the [foundational identifiability note FND-001](foundations/FND-001-identifiability/README.md).

| Note | Question | Status |
|---|---|---|
| NR-001 | Can endpoint AMI determine cascade response? | Working draft |
| NR-002 | Do the usual ecological flow measures add independent structural information? | Working draft |
| NR-003 | Are those measures invariant under classification or refinement? | Working draft |
| [NR-004](negative-results/NR-004-production-flexibility/README.md) | Even given the realised input-output matrix, can we infer production flexibility? | Working draft |
| [FND-001](foundations/FND-001-identifiability/README.md) | How do observation fibres, sharp bounds and further data quantify identifiability? | Working draft |

For NR-004, compare a producer with n inputs under the fixed-complement and perfect-substitute technologies $f_A(x)=\min_i x_i$ and $f_B(x)=\sum_i x_i/n$. With all input capacities equal to one, both attain output one at the same realised input vector. Loss of one input eliminates output in the first and reduces it by only $1/n$ in the second. NR-004 states the observation and intervention model, derives sharp response intervals for one priced observation and finite-data production envelopes, and shows why all-active observations leave positive-output viability after a supplier loss unidentified; the example is a limitation of inference from realised transactions, not a claim against input-output analysis or a claim to originality for these production functions.

Further candidate notes, subject to precise constructions and literature review: limits of supplier diversity as a resilience proxy, limits of arbitrage indicators as measures of transformational opportunity, odd-cycle production interactions, identifiability of the adjacent possible, and dependence of production-plan ensembles on how plans are enumerated. Do not assign permanent note numbers before the arguments are developed.

## 2. What AMI actually measures

Rather than merely documenting where AMI fails, establish when it has an operational interpretation. For a normalized finite flow table $P$ with margins $r,c$, AMI is $I(X;Y)=D_{\mathrm{KL}}(P\Vert rc^\mathsf T)$. It is a measure of dependence between the endpoints of a sampled unit of flow. With logarithmic prediction loss, it is exactly the reduction in optimal expected loss from knowing the source rather than only the destination distribution. It is not automatically a physical entropy, work, financial return, or measure of production capability.

The two complementary deliverables throughout the thermodynamic and financial tracks are:

- **Interpretation and boundaries:** specify the model and derive a theorem or counterexample identifying when an information measure really represents the proposed physical or financial quantity; determine when that interpretation is useful.
- **Constructive extension:** develop mathematical questions that follow from the structural obstruction, whether or not AMI itself plays a role.

If an analogy cannot be made precise or provides no new question, document that outcome rather than forcing it.

## 3. Thermodynamics, irreversibility and statistical mechanics

### Working draft R-002: Correlation free energy and dissipation

[R-002 — Mutual information as correlation free energy](results/R-002-correlation-free-energy/README.md) establishes the classical additive-energy correlation identity, its interaction-energy correction, and the following comparison of stationary flows. Further work on attainable trade-offs and dynamics remains open within the programme.

Begin with a balanced stationary Markov flow $P_{ij}=\pi_i Q_{ij}$, where $Q$ is a transition kernel and $\pi$ its stationary law. Contrast AMI (departure from endpoint independence) with the dimensionless time-reversal asymmetry $D_{\mathrm{KL}}(P\Vert P^\mathsf T)$. For a stationary Markov chain this is the one-step forward-versus-reversed path divergence; a physical entropy production or heat interpretation requires further assumptions about time reversal, energies, reservoirs and local detailed balance.

A concrete comparison is available with three states. Take positive $a,b,c$ summing to one, with $b\ne c$. Compare the balanced flows

$$
P_{\mathrm{sym}}=\frac13\begin{pmatrix}
a&b&c\\
b&c&a\\
c&a&b
\end{pmatrix},\qquad
P_{\mathrm{circ}}=\frac13\begin{pmatrix}
a&b&c\\
c&a&b\\
b&c&a
\end{pmatrix}.
$$

Both have uniform margins and the same multiset of cell values, hence identical AMI and the whole-table measures of NR-002 at fixed throughput. The first is symmetric; the second is not. Their time-reversal divergences are respectively zero and $(b-c)\log(b/c)>0$. R-002 develops this explicit obstruction; next investigate which additional constraints permit bounds linking information, currents, dissipation and relaxation. Do not identify throughput times AMI with an energy unless a physical model gives the appropriate units and conversion.

### Constructive questions

- For a specified dynamics with local detailed balance, when can information acquired through observation or feedback be used to bound extractable work? Which information is relevant: endpoint AMI, information about a controllable state, or a quantity defined over trajectories? What, if anything, is invariant under observational coarse-graining?
- Study reversible and non-reversible transport networks, cycle currents, dissipation and spectral relaxation separately. With margins, conservation laws, and admissible edge costs fixed, characterize attainable trade-offs between organization and dissipation rather than assuming a universal optimum.
- Develop statistical mechanics of feasible production configurations. A partition function requires an explicitly specified configuration space, measure, energy/cost or payoff and ensemble. Distinguish entropy of realised flows from entropy of available configurations. Test whether criticality, phase transitions or changes in the adjacent possible can be derived in a defined model, including finite-size checks, rather than inferred from a scalar index.

## 4. Financial mathematics, gauge invariance and strategic dynamics

### Working draft R-001: When information is economically valuable

[R-001 — Mutual information as the value of a signal in log-optimal allocation](results/R-001-information-and-log-growth/README.md) derives the classical Kelly benchmark and an exact constrained-allocation correction, including the upper bound for common convex feasible sets and a counterexample for a nonconvex action menu.

Use an idealized log-optimal betting model as a positive benchmark. For a complete set of mutually exclusive outcomes $Y$, a fixed positive payoff multiplier $o_y$, and a signal $X$, a bettor allocates unit wealth over the outcomes. The best allocations, with and without the signal, are respectively the conditional and marginal outcome distributions. The difference in optimal expected log wealth is

$$
\mathbb E\log \frac{p(Y\mid X)}{p(Y)}=I(X;Y).
$$

This is a classical benchmark derived under explicit assumptions (complete contingent bets, fixed odds, log utility, observable signal before allocation), not a theorem equating arbitrary network AMI with profits. Determine what survives with incomplete markets, risk and utility constraints, transaction costs, portfolio feasibility and strategic price formation. In a realised-flow network, identify what would correspond to the signal, payoff and admissible decision; without these, financial value is not specified.

### Candidate note: Flows, prices and arbitrage are different observations

Revisit generalized arbitrage through exchange-rate networks and gauge transformations. Write an executable rate as $R_{ij}$, separately from realised volume $P_{ij}$. Rescaling the units of each good by positive factors $s_i$ gives $R'_{ij}=(s_j/s_i)R_{ij}$; cycle products remain invariant. Compare identical realised flow tables with different feasible rates, constraints and cycle gains. A positive cycle gain represents an executable arbitrage only in an appropriately specified frictionless, simultaneous or otherwise admissible exchange model. Costs, capacity, timing, financing and risk must be modelled explicitly. Distinguish this deterministic cycle notion from stochastic no-arbitrage for admissible self-financing strategies.

The initial goal is to state exactly what a flow statistic can and cannot determine about these financial observables. Then ask about genuinely new structure: how do profitable transformations change the *set of future feasible transformations*, beyond their immediate payoff?

### Constructive questions

- Model transformations that consume resources but enable new recipes, markets or production possibilities. Is there a robust notion of the generative or option value of an expansion of the feasible set, without enumerating the entire future economy?
- In stochastic games where participants learn, bargain, invest, or change their own available actions, examine how information affects value under explicitly defined payoffs, constraints and information sets. When do prices, strategic equilibria or observations identify underlying production opportunities? When is identification impossible?
- Investigate whether cycle-based gauge invariants extend usefully to multilateral transformations requiring complementary inputs, and whether their value can be characterized under resource, time and strategic constraints. Do not assume that ordinary graph cycles capture hypergraph production relations.

## 5. From observed flows to constructive combinatorial models

[CN-001 — Introduction to clutters and blockers](course-notes/CN-001-clutters-and-blockers/README.md) provides a self-contained mathematical refresher for this track, including worked exercises, proofs of classical results, and cautions about production interpretations. Further [course notes](course-notes/README.md) will accompany research where the background warrants it.

After NR-004, the [production clutters](production-clutters/README.md) thread becomes central. For a fixed output target and specified capacities, collect the inclusion-minimal supplier sets that can attain the target. Their blockers describe the minimal sets of supplier failures that intersect every feasible minimal set. [R-003 — Production clutters: sharp resilience bounds and identification by intervention](results/R-003-production-clutter-resilience/README.md) gives the exact lower and upper viability envelopes from binary observations, sharp cost and reliability bounds, realisation of every nondegenerate clutter inside the single-priced-observation model at sufficiently low targets, and exact query certificates. It also derives KL-robust probability bounds with a specified survivor-state reference law. Next investigate higher targets, nested families across capacities and targets, objective-specific experiment design, and coupled producers.

Combine this with [economic discovery](economic-discovery/README.md): the distinction between a system's present realised configuration, its feasible alternatives, and configurations that become attainable after new transformations. Here the dynamics and game-theoretic questions above may connect naturally to combinatorics. Develop the model before choosing the measure; preserve both useful positive results and clear impossibility statements.

## 6. Economic trophic structure and structural change

[R-004 — Dual trophic structure in input–output networks](results/R-004-dual-trophic-structure/README.md) preserves another line from the author's earlier work: column sums were interpreted as trophic dependence (industries reliant on other industries), row sums as anti-trophic provision (industries relied upon), and a marked contraction was recalled following NAFTA and other economic disruptions. The original matrix convention, dataset, dates and numerical findings remain to be recovered or replicated. This is a historical recollection, not an independently confirmed empirical finding or causal claim.

The candidate model uses the Leontief inverse with the supplier-as-row convention, distinguishing backward requirements from forward demand exposure and from alternative supply-side or ecological definitions. Compare contraction in total domestic requirements, compression of sectoral differences, rank changes, and relocation of production through imported inputs. Develop exact perturbation and block-decomposition identities and ask which conclusions survive price changes, sector aggregation and altered trading boundaries.

The empirical priority is a transparent replication using harmonized historical Canadian input–output data around the 1989 Canada–US FTA and the 1994 NAFTA transition, with domestic and multi-regional comparisons where feasible. Begin with description and competing explanations; causal analyses require their own identification assumptions. The planned CN-006 will supply the relevant nonnegative matrix and input–output background.

## 7. Research sequence and standards

1. **Draft-stage milestone:** NR-004 and FND-001 have working drafts, exact example checks and a four-note synthesis. Review them independently and begin formalizing production clutters, with target-specific blockers and the cost of identifying minimal feasible supplier sets.
2. **Draft-stage milestone:** R-001 and R-002 contain the financial and thermodynamic benchmarks, exact corrections and boundary examples. Review these as distinct questions; extend the positive series as models and proofs mature, without assigning novelty or publication status prematurely. CN-001 is available as an introductory companion to the production-clutter work.
3. **Draft-stage milestone:** R-003 supplies constructive production-clutter results, an explicit realisation in the NR-004 economic model, adaptive boundary identification and distributionally robust reliability. Review the assumptions and relevant literature. Next build model-specific results for higher output targets, dynamics, value and discovery, testing their limits.
4. **Earlier KL-divergence results:** reserve a follow-on research thread to document the author's additional historical derivations of Kullback–Leibler divergence identities and inequalities when their statements and assumptions are supplied. Do not attribute new statements or priority until the original notes and relevant literature have been reviewed. Distinguish divergences of realised endpoint flows, distributions on survivor states, and path laws. [CN-002](course-notes/CN-002-entropy-and-information/README.md) now supplies a self-contained entropy and relative-entropy refresher.
5. **Historical research prospectus:** R-004 records the author's earlier trophic and anti-trophic investigations; recover the original data or replicate the observation, then develop structural and dynamical results. CN-006 is planned as background.
6. Conduct targeted prior-art reviews (information-theoretic prediction, stochastic thermodynamics and feedback, log-optimal portfolios and information, no-arbitrage and gauge formulations, network games, production technologies and hypergraph realization) before making claims about novelty or asserting that a question is open in the literature.

Every substantive note should distinguish a motivating intuition, a precise mathematical model, the result and its limits, and the questions it leaves open. Cross-disciplinary questions are included only where they genuinely emerge from the work; there is no requirement to name a field in every note.

The programme should remain an inquiry into the mathematical relationship between structure, observation, dynamics and possibility, not an attempt to defend a particular statistic.
