# Production clutters

Study the combinatorics of feasible production alternatives, including minimal input sets, substitution, complements, and global redundancy. A clutter is a family of sets none of which properly contains another; whether this representation captures a system's technology is a modelling assumption, not a conclusion from its observed flows.

**Mathematical background:** [CN-001 — Introduction to clutters and blockers](../course-notes/CN-001-clutters-and-blockers/README.md) develops the necessary set-system definitions, blocker duality, bottleneck theorems, packing and covering, and production-feasibility examples, with proofs and exercises. Start there if this vocabulary is unfamiliar or needs a refresher.

**First constructive result:** [R-003 — Production clutters: sharp resilience bounds and identification by intervention](../results/R-003-production-clutter-resilience/README.md) proves exact intervention envelopes, minimum-failure and reliability bounds, and a realisation theorem preserving a priced cost-minimising observation at sufficiently low targets. It also connects exact boundary identification to monotone Boolean learning and gives sharp KL-robust probability bounds. Read [NR-004](../negative-results/NR-004-production-flexibility/README.md) for the motivating impossibility result.

Further questions for investigation:
- What additional data would identify feasible input alternatives from realised production?
- How do minimal input sets and their transversals encode critical vulnerabilities?
- When does local redundancy fail to imply global robustness?
- How should quantities, capacities and dynamics enter or extend a set-based model?

**Status:** R-003 working draft; further questions remain research directions, not established theorems.
