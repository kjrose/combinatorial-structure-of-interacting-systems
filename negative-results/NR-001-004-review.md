# From flow summaries to production possibilities: the first four results

Kelly J. Rose · Working synthesis · 19 December 2026

This note extends the [first three-note review](NR-001-003-review.md). It is a synthesis for author review, not a declaration that the papers have been independently checked or released. The foundational language is developed formally in [FND-001: Observation maps, identifiability, and sharp response bounds](../foundations/FND-001-identifiability/README.md).

## A sequence of increasingly demanding hypotheses

The programme started from the idea that the organisation of exchanges might reveal something about the economy or ecology's capacity to respond. It would have been useful if a cheaply computed information measure distinguished growth, organisation and resilience. Each of the following tests challenges a narrower or more basic assumption behind that idea.

| Note | Hypothesis and controlled comparison | Obstruction | What survives |
|---|---|---|---|
| [NR-001](NR-001-ami-and-cascade-loss/README.md) | Can the complete endpoint AMI profile predict cascading loss under a common dependency rule? Same margins, degrees and endpoint AMI; pairs versus a ring. | AMI forgets the identity of the endpoint and how dependencies close. | First return determines loss in the permutation class; trace data determine its distribution. |
| [NR-002](NR-002-dimensional-collapse/README.md) | Can other ecological information measures compensate? Same total, margins and entry histogram. | Joint entropy and AMI determine one another at fixed margins; the listed indices collapse to one scalar, leaving rank and strong-flow arrangement unresolved. | Accounting interpretation and independent structural coordinates; additional marginal/throughput information when those controls vary. |
| [NR-003](NR-003-classification-dependence/README.md) | Are the indices at least invariant across classification, and can the coarse process determine fine indices? Same coarse table and, in the balanced product construction, the same coarse path law. | Independent subdivision changes normalisation, and hidden label-routing changes can alter fine AMI without changing coarse dynamics. | AMI's exact data-processing decomposition and equality under independent conditional refinement. |
| [NR-004](NR-004-production-flexibility/README.md) | Suppose the complete realised labelled input-output observations are known, even with prices and cost-minimality. Do they determine capacity response? | Complementary and substitutable technologies can rationalise the same realised transactions and have drastically different output after a supplier failure. | Sharp attainable response bounds, computable finite-data production envelopes, and threshold-specific minimal feasible supplier sets. |

The decisive shift is from **observed exchanges** to **feasible alternatives**. The first three notes establish why particular observations are insufficient. The fourth shows that a faithful observation of every realised exchange still does not specify the counterfactual possibilities of the system. It avoids confusing a fixed-coefficients input-output model (a technological assumption) with an observed input-output matrix (a datum).

## Mathematical review of the new results

NR-004 uses nonnegative, finite, coordinatewise monotone, concave, positively homogeneous single-output production functions. These assumptions matter; output after a shock is the maximum over the surviving capacity box, not an unspecified adjustment process. Both the complement and substitute examples rationalise the same price and cost-minimising baseline. A mixture with a positive complement component gives a unique baseline cost optimum and retains nearly the full separation.

With a single strictly positive observed input vector, output and price vector, proportional replication gives a sharp lower envelope and the observed supporting cost gives a sharp upper envelope. With several compatible priced observations of the same technology, their conic combinations give a lower linear programme and their supporting planes give an upper envelope. The cross-observation cost inequalities are necessary and sufficient for consistency in this class; both extremal functions rationalise every observation. Convex combinations fill the scalar interval at any capacity, not an arbitrary joint assignment of values to capacities.

A particularly useful corollary is that finite full-support data do not establish positive-output viability after a capacity has been reduced to zero (provided some other capacity survives). The lower envelope is zero and the upper envelope strictly positive. Deliberately observing previously absent inputs can narrow this ambiguity. This motivates experimentation, not rejection of input-output data.

The finite envelopes are closely related to the established revealed-preference and nonparametric production tradition (Afriat, Varian); novelty must not be asserted for these constructions without a dedicated literature review. The value to this programme is the formal identification target and explicit connection to resilience and minimal supplier sets.

FND-001 defines observation fibres, the attainable target set, exact factorisation, minimax absolute error for scalar targets, observation refinements and noisy measurements. Its general statements are elementary identification and recovery tools. They yield quantitative lower bounds from the earlier counterexamples, and exact uncertainty intervals for NR-004; the framework is constructive rather than merely a vocabulary for failure. No new general identification theory is claimed.

## The research direction remaining

The next technical step is to formalise production clutters at a specified output target and capacity vector. The inclusion-minimal feasible supplier sets retain the information necessary for binary viability at that target; their blockers exactly describe minimal failure sets. A single clutter does not specify quantitative output, timing or the possibility that one transformation changes the feasible set. A richer family of clutters or feasible-transformation geometry may be needed.

This leads to concrete questions about how many interventions identify a target, when price and output observations make the learning problem tractable, and how local production possibilities compose in a network with shared resources and cycles. NR-004's cross-field question is a constrained combinatorial-learning problem, not an obligatory analogy to another field.

The [programme roadmap](../ROADMAP.md) separately preserves two directions rooted in the original work: precise thermodynamic/financial interpretations of information measures, and constructive mathematical work on the changing set of feasible transformations in dynamical or strategic systems. Neither depends on treating AMI as physical dissipation or a financial return without a model.

## Status and next checks

- Keep NR-001 through NR-004 and FND-001 as working drafts for author review.
- Reproduce the counterexamples and finite-data envelope checks. The checks are illustrative; the proofs must be assessed independently.
- Review the assumptions on relevant observations, capacity interventions, traded quantities and valuation, particularly before moving from a single producer to an economy or ecology.
- Conduct deeper prior-art work on nonparametric production, partial identification, optimal recovery and learning of monotone Boolean functions before asserting originality.
- Continue with production clutters and the thermodynamic/financial benchmark notes in the roadmap, developing cross-disciplinary questions only where the mathematics genuinely supports them.
