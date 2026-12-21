# Course notes and mathematical background

This is a companion reading series for the research programme, written in a course-note style rather than as research papers. The purpose is to refresh the standard mathematics needed to understand the notes, including definitions, theorems with hypotheses and proofs where helpful, worked examples, notation, exercises and solutions. Familiarity with basic discrete mathematics and probability is helpful; specialist background in every area is not assumed.

Established results, explanatory derivations and research-specific applications are distinguished. The research papers should link to the relevant background for unfamiliar terms and named results rather than expecting readers to reconstruct them from a citation alone. These notes are not presented as new research or a replacement for standard textbooks.

## Reading sequence

| Note | Contents | Related research | Status |
|---|---|---|---|
| [CN-001 — Clutters, blockers, and minimum failure sets](CN-001-clutters-and-blockers/README.md) | Antichains, blockers and their involution, monotone Boolean functions, Edmonds–Fulkerson bottleneck duality, deletion and contraction, packing/covering LPs, Kőnig's theorem, odd cycles, reliability, exercises | [NR-004](../negative-results/NR-004-production-flexibility/README.md), [production clutters](../production-clutters/README.md) | Working teaching note |
| [CN-002 — Probability, entropy, relative entropy and mutual information](CN-002-entropy-and-information/README.md) | Entropy, KL, chain rules, data processing, Pinsker, variational principles, AMI, log prediction, finance, free energy and twelve exercises | NR-001–003, R-001–003 | Working teaching note |
| [CN-003 — Convexity, linear programming and production possibilities](CN-003-convexity-and-production/README.md) | Cones, supporting prices, duality, complementary slackness, transportation polytopes and five solved exercises | NR-002, NR-004, [R-005](../results/R-005-production-clutter-geometry/README.md) | Working teaching note |
| [CN-004 — Markov chains and network dynamics](CN-004-markov-chains-and-network-dynamics/README.md) | Stationarity, first returns, endpoint information, return decomposition, boundary conventions, lumpability, artificial cycles, time reversal, spectral relaxation and seven solved exercises | NR-001, NR-003, R-002, [EXP-003](../experiments/EXP-003-information-indices-real-tables/README.md), [EXP-004](../experiments/EXP-004-ami-and-growth/README.md) | Working teaching note |
| CN-005 — Mathematical finance and information thermodynamics | Log-optimal contingent allocation, value of information, Gibbs distributions, free energy and entropy production; state functions versus process quantities | [R-001](../results/R-001-information-and-log-growth/README.md), [R-002](../results/R-002-correlation-free-energy/README.md) | Planned |
| [CN-006 — Leontief systems and nonnegative matrices](CN-006-leontief-and-nonnegative-matrices/README.md) | Input–output conventions, Perron–Frobenius and resolvents, upstream walks, domestic/global blocks, first exits, single-buyer reallocation, aggregation, valuation and eight solved exercises | [R-004](../results/R-004-dual-trophic-structure/README.md), [EXP-001](../experiments/EXP-001-lrwiod-national-depth/README.md), [EXP-002](../experiments/EXP-002-lrwiod-global-depth/README.md) | Working teaching note |

The numbering is an ordering of background topics, not a required prerequisite order or a promise that every topic will become a separate paper. Develop additional notes only when the research needs them. Readers interested in the positive log-growth and free-energy benchmarks may start directly with R-001 and R-002, whose core derivations are self-contained.

## Reading and building

Each available note has a readable Markdown version and a self-contained LaTeX source. For a compiled PDF, enter the individual note directory and run the following twice with a standard TeX Live installation (XeLaTeX and the common AMS math, Latin Modern, fontspec and longtable packages):

```sh
xelatex CN-001.tex
xelatex CN-001.tex
```

The course notes can be built and distributed as individual PDFs; no proprietary tools are required. For CN-001 through CN-004 and CN-006, optional `python3 check.py` illustrates the definitions, examples and exercises with exact or numerical arithmetic. For the other notes, substitute `CN-002.tex`, `CN-003.tex`  `CN-004.tex` or `CN-006.tex` in the build commands. The proofs themselves are in the notes.

Teaching notes are working documents and will be corrected or expanded as the programme develops.
