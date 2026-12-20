# Combinatorial Structure of Interacting Systems

An independent mathematical research programme by Kelly J. Rose.

> **New to the programme?** Start with the [reader's guide](READING-GUIDE.md) — a guided path through the central questions, with optional mathematical background and specialist reading paths.

This research programme investigates the relationship between the combinatorial structure of interacting systems and their observable behaviour, with particular emphasis on identifiability, resilience, redundancy, flexibility and discovery.

Motivated by problems in mesoeconomics and ecological network theory, the aim is to establish mathematical results that hold independently of the particular domain in which a system is realised.

An initial focus is on **negative results**: establishing what cannot be inferred from commonly used structural and information-theoretic measures, and identifying the additional information necessary to overcome these limitations.

The motivating distinction is between growth (the magnitude of realised flows), organisation (the arrangement of exchanges), and response (what the system can do when its conditions change). The first three notes investigate whether flow information can identify response, whether the standard measures provide independent information, and whether that information is comparable across classifications. Their positive conclusions point toward identity-preserving, structurally independent and resolution-aware observations. NR-004 goes further: even complete realised flows do not necessarily identify production alternatives. Sharp capacity-response bounds make this distinction quantitative and lead toward production clutters. R-003 constructs these clutters within the priced production model at sufficiently low targets and proves sharp resilience and reliability bounds from incomplete intervention data. [R-005](results/R-005-production-clutter-geometry/README.md) asks whether one technology fits several targets and observed prices. [CN-003](course-notes/CN-003-convexity-and-production/README.md) develops the supporting geometry and linear programming.

The [research programme roadmap](ROADMAP.md) sets out the next negative results, the constructive production-clutter programme, and the thermodynamic, financial-mathematical, game-theoretic and economic trophic-structure research directions.

## Research areas

- [Foundations](foundations/README.md) — mathematical models, observation maps and identifiability.
- [Negative results](negative-results/README.md) — impossibility results, counterexamples and limitations of structural invariants.
- [Positive results](results/README.md) — exact interpretations, constructive theorems and boundaries of validity.
- [Course notes](course-notes/README.md) — self-contained mathematical refreshers, proofs, exercises and worked examples.
- [Production clutters](production-clutters/README.md) — combinatorial representations of production alternatives, substitution and redundancy.
- [Economic discovery](economic-discovery/README.md) — feasible transformations, generalised arbitrage and the adjacent possible.
- [Ecological networks](ecological-networks/README.md) — structural and information-theoretic properties of ecological systems.

## Research note structure

The purpose of a research note is to communicate a line of mathematical thought, not merely a result. It should leave the reader understanding why the question was worth asking, where the proposed approach succeeds or fails, and what remains worth pursuing.

Each paper and substantive research note follows the same progression:

**Motivation → Hypothesis → Formalization → Counterexample → Explanation of failure → Surviving results → Open questions**

1. **Motivation:** Begin with the phenomenon or structural intuition that makes the problem interesting. Explain why a reasonable researcher might pursue the proposed idea.
2. **Hypothesis:** State precisely what is being investigated and distinguish the intended claim from stronger claims not being made.
3. **Formalization:** Introduce only the mathematical objects, assumptions and definitions required to study that question. Explain why the model is appropriate.
4. **Counterexample:** Develop the construction or decisive test from the hypothesis. Show what is held fixed, what changes and why the comparison matters. For a positive result, present the theorem and examine its limiting cases instead of manufacturing a counterexample.
5. **Explanation of failure:** Identify the structural mechanism behind failure or the boundary of the positive result. A calculation alone is not an explanation.
6. **Surviving results:** State what remains valid, including restricted theorems, useful invariants, and the precise scope of any negative result.
7. **Open questions:** Identify specific next steps that follow from the argument, distinguishing proved results from conjectures. Where the construction suggests a substantive mathematical question in another field, include an **Open questions from different fields** subsection; distinguish research directions from verified open problems.

Rigour and intuition are complementary. The narrative should make the mathematics natural, and the mathematics should make the intuition testable. Negative results are valuable when they clarify which information or assumptions were missing and suggest a more fruitful approach.

The README should introduce the argument in a readable form; substantive papers should also have a self-contained LaTeX source, a compiled PDF when available, and reproducible verification where applicable. [NR-001](negative-results/NR-001-ami-and-cascade-loss/README.md) is the first example of this convention.

The course notes are background material, not research-priority claims. Research papers should link to appropriate background notes when using less familiar mathematical tools. The positive series distinguishes established benchmarks from derived consequences and new results, without asserting novelty until the relevant literature has been checked.

## Research notes

| Note | Status |
|---|---|
| [NR-001 — Why average mutual information cannot determine cascade loss](negative-results/NR-001-ami-and-cascade-loss/README.md) | Working draft |
| [NR-002 — Dimensional collapse of ecological flow measures](negative-results/NR-002-dimensional-collapse/README.md) | Working draft |
| [NR-003 — Classification dependence of ecological flow measures](negative-results/NR-003-classification-dependence/README.md) | Working draft |
| [NR-004 — Non-identifiability of production flexibility from input-output tables](negative-results/NR-004-production-flexibility/README.md) | Working draft |
| [FND-001 — Observation maps, identifiability, and sharp response bounds](foundations/FND-001-identifiability/README.md) | Working draft |
| [R-001 — Mutual information as the value of a signal in log-optimal allocation](results/R-001-information-and-log-growth/README.md) | Working draft |
| [R-002 — Mutual information as correlation free energy](results/R-002-correlation-free-energy/README.md) | Working draft |
| [R-003 — Production clutters: sharp resilience bounds and identification by intervention](results/R-003-production-clutter-resilience/README.md) | Working draft |
| [R-004 — Dual trophic structure in input–output networks](results/R-004-dual-trophic-structure/README.md) | Research prospectus; historical observation to replicate |
| [R-005 — The geometry of production clutters across output targets](results/R-005-production-clutter-geometry/README.md) | Working draft |

Read the [four-note working synthesis](negative-results/NR-001-004-review.md) for the narrative, surviving results and constructive next direction; the [first three-note review](negative-results/NR-001-003-review.md) is retained.

See the [negative-results index](negative-results/README.md) for the wider research agenda.

## Open research

- [Conjectures](conjectures/README.md) — open questions, refuted conjectures and resolved problems.
- [Experiments](experiments/README.md) — reproducible calculations and computational counterexamples.
- [References](references/README.md) — shared literature and research provenance.
- [Research log](research-log/README.md) — development of the programme, revisions and publication conventions.

Mathematical claims are stated with their assumptions, proofs or counterexamples, and limitations. Computational results are accompanied by reproducible verification where applicable. Corrections, alternative proofs and counterexamples are welcome through GitHub issues.

## Citation

Please cite the individual research note and its specific revision or tagged release. Formal licensing is pending.
