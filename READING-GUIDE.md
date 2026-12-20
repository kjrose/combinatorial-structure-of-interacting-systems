# A reader's guide to the research programme

**Start here if you are encountering this work for the first time.**

What can we infer about what a system *could do* from observing what it *is doing*?

An economy may have the same recorded transactions as another economy, yet be able to adapt to a disruption in a completely different way. An ecological network may have the same information-theoretic statistics as another network, yet respond differently to the loss of a species. The central question is what structural information makes those differences identifiable.

This programme began with an attempt to understand organisation and resilience through average mutual information (AMI). The failure of that particular approach is not the end of the story: it motivates a progression from observed flows, through identifiability, to the combinatorial structure of feasible alternatives.

The guide is a suggested reading order, not a publication chronology or a list of prerequisites. For planned investigations rather than existing reading, see the [research programme roadmap](ROADMAP.md).

## How I ended up back here

When I finished my master's in mathematical biology, this was more or less where I expected my research to go. My background was in combinatorics and optimisation, and I had been working with people in the complexity group at Perimeter Institute on questions about economic systems. I was particularly interested in what the mathematics of ecological and other interacting systems might tell us about the structure of an economy.

Then life had other plans. I stepped away from academic research, built a technology business and raised a family. It turns out that a degree in optimisation does not actually help you fit more than 24 hours into a day.

I never really put the mathematics down. I kept coming back to the questions privately over the years, working through bits of them whenever I had the opportunity, and accumulating rather more ideas than finished papers. Running a business in the intervening years has also made some of the original questions considerably less abstract. There is a rather important difference between knowing which suppliers you are currently using and knowing which suppliers you *could* use when one of them disappears.

I am finally at a point where I have the time, tools and resources to start laying this work out properly. Some of the ideas I was pursuing back then have survived rather better than others. In fact, one of the first things I wanted to do was to go back and work out precisely why some of them did not work. That is how the negative-results series came about.

What interests me is not vindicating my younger self, but finding out where these questions actually lead. I would be delighted if this work started a few conversations with people investigating related problems. And if you know of a paper I should have read twenty years ago, I would genuinely like to hear about it.

— Kelly J. Rose

## If you have only a little time

1. Read the [four-note synthesis](negative-results/NR-001-004-review.md) for the original question, the counterexamples and what survives.
2. Read the motivation and worked examples in [NR-001](negative-results/NR-001-ami-and-cascade-loss/README.md) and [NR-004](negative-results/NR-004-production-flexibility/README.md). Together they make the distinction between realised exchanges and possible responses concrete.
3. Read the abstract, worked production example and open questions in [R-003](results/R-003-production-clutter-resilience/README.md) to see where the constructive mathematics leads.

If one of these questions catches your interest, follow the relevant branch below rather than reading every note in order.

## The main storyline

### 1. The original intuition: can information in flows tell us about resilience?

**Read [NR-001 — Why average mutual information cannot determine cascade loss](negative-results/NR-001-ami-and-cascade-loss/README.md).**

Begin with the motivation rather than the formal statement. Compare the two networks with identical endpoint-information profiles but different dependency cycles. Ask what is lost when we remember how predictable exchanges are but forget the identity of the partners. The return-time result shows that structural information can still answer the question within the specified model.

**Detour:** If entropy or AMI is unfamiliar, read [CN-002](course-notes/CN-002-entropy-and-information/README.md), §§1–3 and 5–6. The two-sector example is a useful way to see what sampling a unit of flow means. Return to NR-001 once mutual information is clear.

### 2. Can more information-theoretic measures solve the problem?

**Read [NR-002 — Dimensional collapse of ecological flow measures](negative-results/NR-002-dimensional-collapse/README.md).**

The natural objection to NR-001 is that one statistic alone is too little. NR-002 asks whether the other familiar ecological flow measures supply independent coordinates. Under fixed throughput and margins, several apparently different measures carry the same information. The note makes clear which structural distinctions are still missing.

**Detour:** Revisit CN-002 §§2–6, especially the entropy identities and worked flow table. See [CN-003](course-notes/CN-003-convexity-and-production/README.md) §8 for a two-sector transportation polytope.

### 3. Does the answer depend on how we classify the system?

**Read [NR-003 — Classification dependence of ecological flow measures](negative-results/NR-003-classification-dependence/README.md).**

Even a perfectly consistent accounting system can be divided into different sets of industries or compartments. Following the coarse/fine constructions shows why the choice of resolution matters. The surviving information-loss identity tells us exactly what aggregation can conceal under the stated assumptions.

**Detour:** CN-002 §§4–6 cover chain rules, data processing, and independent subdivision. More on process-level coarse-graining is planned in CN-004.

### 4. State the underlying mathematical problem

**Read [FND-001 — Observation maps, identifiability, and sharp response bounds](foundations/FND-001-identifiability/README.md).**

The first three examples are instances of a general question: if two admissible systems give the same observation, must they give the same answer to the question being asked? The language of observation fibres, attainable target sets and minimax recovery bounds makes this precise. Read this now, or return to it after NR-004 if the abstract formulation is easier with a production example in mind.

### 5. Move from actual flows to possible transformations

**Read [NR-004 — Non-identifiability of production flexibility from input-output tables](negative-results/NR-004-production-flexibility/README.md).**

The key transition: suppose we stop compressing the flow data altogether. Even complete labelled realised transactions, prices and cost-minimality need not identify whether inputs can substitute for one another. Follow the complementary and substitutable production examples, then the sharp capacity-response envelopes. Notice that the ambiguity is about technology, not merely the choice of statistic.

**Detour:** The assumptions on monotone, concave, constant-returns production functions matter. Read [CN-003](course-notes/CN-003-convexity-and-production/README.md) §§1–5 for supporting prices and production bounds. For a formal treatment of the uncertainty interval, return to FND-001.

### 6. What could we observe instead?

**Read [CN-001 — Clutters, blockers, and minimum failure sets](course-notes/CN-001-clutters-and-blockers/README.md)** if these objects are new to you, then **[R-003 — Production clutters: sharp resilience bounds and identification by intervention](results/R-003-production-clutter-resilience/README.md).**

CN-001 §§1–4 establish the language of minimal feasible sets and their blockers; §§5–9 develop the optimisation, reliability and production connections. In R-003, the focus shifts from realised transactions to interventions: observe whether a fixed output target remains attainable under specified surviving suppliers. This yields sharp bounds, a realisation theorem at sufficiently low targets in the priced model, and questions about how many interventions are needed.

For the distributionally robust reliability section, revisit CN-002 §§3 and 8 (relative entropy and binary robust probabilities). The reference distribution is now a law on supplier-survival states, not the original endpoint distribution of realised flows.

### 7. Can one technology explain all the targets?

Read [R-005](results/R-005-production-clutter-geometry/README.md). If any two of three suppliers can produce 100, why must all three be able to produce at least 150 under this model? Try the half-scale plan, then check what happens when only prices change.

**Detour:** [CN-003](course-notes/CN-003-convexity-and-production/README.md) §§4–7 explains how a feasible plan and matching input weights certify the answer. Return to the compatibility theorem for the general test.

## Parallel reading paths

These strands share the programme's questions about structure and observation, but can be read independently.

| Interest | Suggested path | Why it matters |
|---|---|---|
| Information theory and ecological networks | NR-001 → NR-002 → NR-003; CN-002 as needed | What information measures identify, how they relate, and how classification changes them. |
| Financial mathematics | [R-001](results/R-001-information-and-log-growth/README.md); CN-002 §9; then NR-002 or the roadmap's financial branch | Mutual information has an exact value in the classical log-optimal contingent allocation model, with restrictions when actions are constrained. |
| Statistical mechanics and irreversibility | [R-002](results/R-002-correlation-free-energy/README.md); CN-002 §§3, 6 and 9; then NR-003 | Correlation free energy has a precise interpretation under energy assumptions. Endpoint AMI and time-reversal asymmetry need not agree. |
| Combinatorial optimisation, reliability and learning | NR-004 → CN-001 → FND-001 → R-003 → R-005 | Minimal success and failure sets, incomplete observation, sharp bounds, and experiment selection. |
| Input-output economics and structural change | [R-004](results/R-004-dual-trophic-structure/README.md); then NR-003 and the roadmap's trophic branch | A distinct earlier line of work on sectoral dependence and provision. R-004 is a prospectus with an historical observation to replicate, not a verified empirical finding. CN-006 is planned. |
| Economic discovery and changing possibilities | NR-004 → R-003 → [economic discovery](economic-discovery/README.md) → [roadmap](ROADMAP.md) | How transformations might change the set of future feasible transformations, rather than merely the observed allocation. |

R-001 and R-002 are useful counterweights to the negative results: the aim is not to discard information theory, but to establish what an information quantity means in a model with specified observations, actions and objectives.

## Questions worth discussing

For a researcher looking for a place to join the conversation:

- Which additional observations or interventions identify resilience under realistic restrictions on production technologies?
- Can target-specific production clutters be composed across coupled producers with shared resources, or what richer structure is required?
- What useful bounds survive coarse-graining in a specified dynamical, financial or thermodynamic model?
- Which aspects of sectoral dependency and provision are robust to classification, prices and domestic versus global accounting boundaries?

These are directions suggested by the present work, not assertions that the questions are unresolved throughout the literature. Related results, counterexamples, alternative formulations, and references are particularly welcome via [GitHub issues](https://github.com/kjrose/combinatorial-structure-of-interacting-systems/issues).

## Research status and how this guide will evolve

The NR, FND and R-001–003 and R-005 notes are working drafts, not independently reviewed publications; R-004 is a prospectus. Course notes are background, not claims to new mathematics. For a technical assessment, consult the full mathematical arguments, assumptions, source files and reproducible checks in the individual note directories. See the [course-note index](course-notes/README.md) for background topics that are available or planned.

As notes are added, this guide should be updated where they belong in the logical progression: identify the question they answer, the preceding result they build on, any optional background detour, and what the reader is ready to investigate next. The [research roadmap](ROADMAP.md) remains the forward-looking account of the programme.
