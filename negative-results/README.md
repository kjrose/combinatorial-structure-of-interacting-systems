# Negative results — research notes

This series records precise limitations: two admissible systems may have the same measured observables but different target properties. A negative result should specify the observation map, target quantity, system class and assumptions; where possible it should supply a constructive counterexample. Empirical negative results should instead specify the discovery, test protocol, evidence, limitations and what survives; failure to replicate is not a theorem of impossibility.

## Notes and proposed sequence

| ID | Topic | Status |
|---|---|---|
| NR-001 | [Why average mutual information cannot determine cascade loss](NR-001-ami-and-cascade-loss/README.md) | Working draft |
| NR-002 | [Dimensional collapse of ecological flow measures](NR-002-dimensional-collapse/README.md) | Working draft |
| NR-003 | [Classification dependence of ecological flow measures](NR-003-classification-dependence/README.md) | Working draft |
| NR-004 | [Non-identifiability of production flexibility from input-output tables](NR-004-production-flexibility/README.md) | Working draft |
| NR-005 | [From promising information-theoretic growth signals to failed replication](NR-005-ami-and-growth-replication/README.md) | Working draft (empirical) |
| NR-006 | Limits of gauge-theoretic arbitrage models | Candidate |
| NR-007 | Odd-cycle and global-redundancy counterexamples | Candidate |
| NR-008 | Non-identifiability of the adjacent possible | Candidate |
| NR-009 | Limitations of naive production-network models | Candidate |
| Unassigned | Limits of supplier diversity as a resilience metric (previously proposed as NR-005) | Candidate |

The candidate list is a research queue, not a list of established theorems. Each candidate needs a carefully delimited statement, proof or counterexample, and literature review before publication.

## The first four notes

The initial sequence tests three successive assumptions about the information available from realised flows: whether AMI determines propagation (NR-001), whether additional whole-table measures supply independent structure (NR-002), and whether those measures survive a change in classification (NR-003). NR-004 then asks whether complete realised transactions, even with priced cost-minimising observations, identify feasible production under intervention. Each identifies an obstruction and a corresponding positive direction. See the [four-note synthesis](NR-001-004-review.md), the [original three-note review](NR-001-003-review.md), and the foundational [observation-map and response-bounds note](../foundations/FND-001-identifiability/README.md).

## The empirical turn

[NR-005](NR-005-ami-and-growth-replication/README.md) explains the motivation for pursuing AMI and change in AMI, the initial exploratory growth signals, and their subsequent failure to replicate. It complements the first four formal notes rather than replacing them.

## Note convention

Use a directory named `NR-NNN-short-title/` containing a README.md (working paper), check.py or other verification source where applicable, and versioned TeX and PDF when ready. Do not promote a draft to checked or released until the relevant proof and computation have been reviewed.
