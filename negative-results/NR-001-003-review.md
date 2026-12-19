# The first three negative results: narrative and mathematical review

Kelly J. Rose · Review working document · 19 December 2026

## 1. The motivating programme

The first three notes should read as an investigation of a single attractive idea rather than a succession of objections to ecological network analysis. The original idea is that an economy is organised through exchanges and, like an ecology, may be analysed using information about those relations. A system can increase throughput without developing new relationships, or reorganise substantially without increasing throughput. Information theory can separate several aspects of the realised flows; the question is which of them tell us something about what the system can do, particularly under disturbance.

The successive tests proceed from what was initially the strongest intuition to the assumptions underneath it:

| Note | Reasonable hypothesis | Controlled comparison | Obstruction | What survives |
|---|---|---|---|---|
| NR-001 | Specialised exchange may govern propagation; endpoint AMI could suffice to infer cascade loss. | Same size, totals, degrees, margins, AMI at every path length; same exclusive dependency rule. | AMI forgets which endpoint is reached and therefore where a dependency closes. | In permutation networks, first return time gives individual loss; trace profile gives the loss distribution. |
| NR-002 | Perhaps a collection of ecological flow indices is richer than AMI. | Same totals, margins and full cell-value multiset; positive but differently arranged flows. | Whole-table measures factor through one scalar at fixed margins. | Their accounting interpretation, independent marginal diversity and throughput when allowed to vary, and structural coordinates independent of AMI. |
| NR-003 | Perhaps normalisation makes measures comparable across classifications, or the coarse process determines fine indices. | Same coarse table; independent label refinements versus correlated label refinements, same fine margins and coarse path law. | Resolution changes joint uncertainty; hidden label dependence may be invisible in the observed process. | AMI monotonicity under aggregation, exact information-loss decomposition, and invariance under independent conditional refinement. |

A recurring mathematical form is an observation map O from admissible systems to reported quantities, and a target D describing a feature of interest. The question is whether D factors through O: D = d ∘ O on the relevant class. NR-001's target is the cascade response; NR-002 first analyses the internal dimension of O, then exhibits structural targets not determined by it; NR-003 asks which targets are invariant under a change in observation resolution. This is a common conceptual framework, not an assertion that the three proofs are instances of exactly the same theorem.

The thesis that survives is not “information measures fail”, but that the identity of relations, the independent dimension of observations, and the observational resolution must be specified before an inference about organisation or function can be made.

## 2. Review of NR-001

### Mathematical assessment

The permutation pair/ring construction correctly proves the stated impossibility under a fixed essential-predecessor rule for even n≥4. Every power of a permutation matrix is a permutation, so the two endpoint tables share AMI log n for all positive path lengths. The loss equals cycle length divided by n, so the endpoint-statistic ambiguity is exact. The positive-flow extension is correctly confined to return probabilities. It must not be promoted to a cascade counterexample unless a separate operational model is supplied.

The 12-unit construction is a motivating illustration, not a necessary assumption. Preserve its cycle-joining explanation: it shows how a natural rewiring changes global dependence while preserving all local margins. The trace reconstruction at the end is important: it demonstrates that the research question was good even though the proposed observation was inadequate. The relation b_k=∑_{d|k} d a_d is a classical divisor-sum transform; an explicit Möbius inversion is available: a_d=(1/d)∑_{e|d} μ(d/e)b_e. No novelty should be claimed for that identity.

### Suggested addition to the end of the surviving results

The difference between AMI and the trace is that one discards the identity of the endpoint whereas the other asks whether the endpoint is the origin itself. Thus the result gives a positive prescription: seek observations which preserve a feature of the network that the target actually depends on. But before introducing additional quantities, it is worth asking whether the other information-theoretic indices already used in ecological network analysis provide this missing information or merely transform the same underlying scalar. This is the question of NR-002.

### Open questions from different fields — proposed addition

The following are questions suggested by the obstruction, not claims that no related results are known.

- **Number theory and arithmetic reconstruction.** The return-count sequence is a divisor-sum transform of the cycle counts. Knowing b₁,…,bₙ yields exact inversion. With n known but only an admissible subset of the b_k observable, what collections of exponents distinguish all possible loop-free cycle multisets? What is the minimum number or total cost of such observations, and how stable is the reconstruction to bounded measurement error? This is a finite constrained arithmetic inverse problem, not an assertion that Möbius inversion itself is open.
- **Complexity theory and query models.** Suppose a permutation network is hidden, n is known, and querying a vertex reveals its successor. How many deterministic or randomised queries are necessary to approximate the distribution of single-unit cascade losses, or to distinguish networks whose maximum cascade losses are separated by a specified fraction? The goal is to compare indirect global statistics with the cost of acquiring identity-preserving local data. The precise oracle and error model must be stated.
- **Dynamical systems.** NR-001's positive-flow extension preserves the AMI profile yet changes the return law. For a specified threshold or graded dependency rule, can strongly mixing positive-flow systems with common stationary distribution and endpoint AMI profiles exhibit substantially different operational cascades? Conversely, what additional return, hitting-time or reachability observables yield stability bounds? This asks for a new response model, not an extension already proved in NR-001.

## 3. Review of NR-002

### Mathematical assessment

The entropy identity and one-coordinate factorisation are correct under fixed total and margins. The local dimension argument uses a positive non-independent table in the full transportation polytope, where a 2×2 margin-preserving direction has nonzero derivative, and is correctly qualified. The proof does not imply that arbitrary fixed-AMI level sets are globally connected or that all ENA indices collapse outside the stated class.

The two 4×4 tables are a strong construction: equal entry histograms and margins, but ranks two and three and different strong-flow bipartite component counts. This is not simply the endpoint-alignment obstruction of NR-001. Verify that the rank distinction is a table property; interpreting it as substitutability would require further modelling. NR-002 already properly handles the non-monotonicity of R(α), the margin-dependent η denominator, and the presence of boundary-specific measures.

### Additional positive structural consequence for review

Both examples are balanced, so their row-normalised transition matrices are Q₁=F¹/8 and Q₂=F²/8. The first has eigenvalues {1, 1/2, 0, 0}; the second is circulant with eigenvalues {1, (1+i)/4, (1−i)/4, 0}. This follows either by direct multiplication or diagonalising the circulant using fourth roots of unity. The subdominant eigenvalue moduli are respectively 1/2 and √2/4. Both are positive, doubly stochastic, and normal (the first symmetric, the second circulant), so these moduli give their exact l² contraction factor on zero-mean vectors. Thus even a precise relaxation-rate statistic is not determined by the listed indices in this example. This is a candidate extension, not a claim about operational resilience. It can be included after checking against the intended scope and existing literature.

### Suggested addition to the end of the surviving results

These comparisons fix the identities and marginal totals of the units. In practical input-output and ecological networks, deciding which units to observe is itself a modelling choice. The first table has two pairs of identical row and column profiles, so it admits a particularly natural coarsening. The second does not share that block structure. This gives a direct next question: can the measures themselves be compared across a change of classification, even when underlying exchange patterns are not changed? NR-003 investigates precisely this point.

### Open questions from different fields — proposed addition

- **Combinatorics and algebra.** For integer matrices with fixed row and column sums and a prescribed multiset of entries, characterise the attainable ranks, spectral properties and support connectivity. The two NR-002 matrices constitute one nontrivial fibre. How broad can these ranges be as dimensions grow? Do particular regularity or sparsity restrictions force structural equivalence? This is an algebraic and combinatorial question about realizations of a histogram-and-margins constraint.
- **Optimisation and complexity.** Fix integer margins and cell-value multiplicities. Decide whether there exists a table realising them with rank at most k, or with a connected strong-flow graph for a prescribed threshold. Determine complexity or tractable subclasses and possible parameterisations. Unlike minimising coupling entropy, this formulation fixes the histogram and therefore the entropy; it asks about structural degrees of freedom remaining after information is fixed. Related matrix-realisation and graph-realisation problems must be surveyed before making a novelty claim.
- **Geometry and dynamics.** The local dimension of a regular constant-AMI fibre is known, but how are its strata organised when support constraints are imposed? Can one move continuously within a fibre between systems with dramatically different relaxation rates or dependency responses? For balanced stochastic tables, obtain extremal mixing or contraction bounds conditional on fixed margins and I, stating what class of chains and what notion of mixing is used. This separates geometric feasibility from dynamical interpretation.

## 4. Review of NR-003

The working draft uses two distinct refinements, and that distinction must be kept explicit throughout: independent subdivision changes the bookkeeping without introducing endpoint dependence; persistent or partially correlated labels change the underlying microscopic routing while leaving all coarse observations unchanged. Confusing these would overstate the classification-dependence claim. The first already proves failure of normalisation invariance, and the second proves non-identifiability from coarse data. Strictly positive refined examples follow by taking interior q. Continuity produces every interior alpha value for sufficiently large k (for a specified base with H>0); the robustness maximum is an exact consequence, not evidence of a physical maximum.

The aggregation example provides the narrative connection: F¹/32 is P⊗J₂/2, exactly the independent refinement of P=[[3,1],[1,3]]/8. F² has the same fine information measures, but applying the same coarse partition gives [[5,3],[3,5]]/16. This both reuses the earlier construction and shows the failure is genuine at more than one resolution.

The surviving result is the data-processing decomposition into two conditional mutual information terms. The equality characterisation says that if the discarded subcategory labels carry no extra endpoint dependence conditional on their category, the unnormalised AMI remains exactly invariant. This enables a hierarchy of comparisons based on information gains/losses. It does not solve the classification problem by itself; a principled response-relevant partition remains an open direction.

The cross-field section is part of the NR-003 draft, covering integer feasibility under uniform splits, constrained partition optimisation, and hidden modes in lumpable dynamics. In each case the construction identifies an actual technical object to study rather than a loose analogy.

## 5. Editorial recommendations before calling the series checked

1. Add the cross-field sections to the README and LaTeX source of NR-001 and NR-002, not only to the web summaries. Use the shared headings and keep the distinction between established facts, new results, conjectures and proposed problems.
2. Add concise connecting paragraphs to the prior notes as proposed above; preserve their existing proof text and figures until a source-level review. Update both paper indexes and describe NR-003 as a working draft, not a checked or released result.
3. Include in the programme introduction the original aim to distinguish growth, organisation, and response in mesoeconomic and ecological networks. Make the observation-map framework common vocabulary without replacing clear motivation with abstract notation.
4. For future positive work, define the target first (e.g. a specified loss, feasible-production set, or relaxation statistic), then seek the weakest sufficient structural observation. This is more fruitful than adding another scalar index without checking independence or resolution.
5. Conduct a literature/prior-art review of data processing, aggregation and information-theoretic coclustering, Markov lumpability, entropy-constrained couplings, network identifiability, and the specific applications to ENA before asserting novelty. The open questions in these drafts are questions emerging from this research programme, not verified unsolved problems in the wider literature.

## 6. Review status

This review is based on the saved working-draft PDFs of NR-001 and NR-002, the published repository overview, and the present proposed NR-003 construction. It checks the central arguments and proposes targeted amendments rather than claiming a complete independent mathematical audit. The actual repository source versions must be checked before applying modifications, and the amended papers must be rebuilt from source. Keep all three marked working drafts until these checks and the author's review are complete.
