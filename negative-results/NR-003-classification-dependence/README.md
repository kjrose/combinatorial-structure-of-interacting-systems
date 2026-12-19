# NR-003 — Classification dependence of ecological flow measures

**Kelly J. Rose · Working draft for review · 19 December 2026**

Read the [LaTeX paper](NR-003.tex) or [reproducible verification](check.py). To build the review PDF, run `xelatex NR-003.tex` twice. This note follows [NR-001](../NR-001-ami-and-cascade-loss/README.md) and [NR-002](../NR-002-dimensional-collapse/README.md). No mathematical priority or independent peer-review claim is made.

## 1. Motivation

NR-001 began with the idea that the specialisation of exchanges might tell us something about vulnerability to disturbance. Identical endpoint mutual information proved compatible with radically different cascades. NR-002 then asked whether a broader collection of ecological information measures could overcome this problem. With margins and throughput fixed, those measures turned out to describe a single scalar, not several independent aspects of organisation.

Both investigations assumed that we had already decided what constituted a unit of the system. But an input-output table is not given to us by nature. One may classify production by individual enterprise, by product, by region, or by industrial sector. An ecologist may distinguish species, functional groups, or finer populations. Even if the underlying transfers have not changed, their representation has.

A relative measure of organisation is particularly tempting here: dividing ascendency by development capacity appears to eliminate the scale of the system. Does this also make it independent of the resolution at which the system is observed? If not, what is being measured when we compare two economies using different classifications?

## 2. Hypothesis

The hypothesis is that relative ascendency and its derived robustness index are insensitive to subdivisions which leave the original flow relationships intact. A stronger possible claim is that such indices at a fine resolution are determined by a complete description at a coarser resolution.

We distinguish two tests: an independent subdivision (no additional dependence between subcategory labels) and more general refinements with identical coarse flow tables and, in a balanced Markov model, identical coarse trajectory laws. The first isolates a bookkeeping effect. The second isolates information unavailable at the coarse scale. Neither test assumes that a measured flow is an essential dependency or that a robustness score equals actual resilience.

## 3. Formalization

Use the whole-table convention of NR-002. For a flow table $F$ with throughput $T>0$, put $P=F/T$, with source and destination margins $r$ and $c$. Let $X$ and $Y$ denote the endpoints of a randomly sampled unit of flow. Write $H=H(X,Y)$, $I=I(X;Y)$, $A=TI$, $C=TH$, $\Phi=C-A$, $\alpha=I/H$ and $R(\alpha)=-\alpha\log\alpha$ (natural logarithms, $R(0)=0$). Assume $H>0$. Let $U=f(X)$, $V=g(Y)$ denote deterministic coarsenings; in a directed network the same partition is normally applied to both endpoints. The coarse table is obtained by summing all cells in each block, with no changes in T.

To study refinement, replace every source and destination by k labelled copies. Let $B$ be a $k\times k$ doubly stochastic transition matrix and $W=B/k$. Define

$$
P^{(B)}_{(i,a),(j,b)}=P_{ij}W_{ab}.
$$

Every block sums to $P_{ij}$, and the refined margins are $r_i/k$ and $c_j/k$, independently of $B$. This is a product experiment: the pair of original endpoints is independent of the pair of labels, but the source label and destination label may depend on each other.

## 4. Counterexample

### 4.1 Independent subdivision: the same dependence, a different index

First take $B$ to be the matrix $J_k$ with every entry $1/k$. Then $W$ is the uniform joint distribution on $k^2$ label pairs. By entropy additivity and uniform margins,

$$
H(P^{(J_k)})=H(P)+2\log k,\qquad I(P^{(J_k)})=I(P).
$$

Thus $A$ is unchanged, $C$ increases by $2T\log k$, and overhead increases by the same amount. Relative ascendency becomes

$$
\alpha_k=\frac{I(P)}{H(P)+2\log k}\longrightarrow0.
$$

If $I(P)>0$, the index strictly decreases for $k>1$ despite the absence of any new dependence between labels. The relative overhead approaches one and $R$ approaches zero. $R$ itself need not decrease at every subdivision: its maximum is at $\alpha=1/e$. The added overhead is conditional label uncertainty, not evidence that physical alternatives now exist.

This already answers the first hypothesis. Subdivision does not need to manufacture any interaction to alter the relative indices.

### 4.2 A bridge from NR-002

The first table in NR-002 was

$$
F^{(1)}=\begin{pmatrix}3&3&1&1\\3&3&1&1\\1&1&3&3\\1&1&3&3\end{pmatrix}.
$$

Grouping units $\{1,2\}$ and $\{3,4\}$ gives a $2\times2$ probability table $P=\frac18\begin{pmatrix}3&1\\1&3\end{pmatrix}$. The original table divided by 32 is exactly its independent $k=2$ refinement. Therefore the observed difference is not just a hypothetical effect:

| Table | I (nats) | H (nats) | $\alpha$ | $R$ |
|---|---:|---:|---:|---:|
| 2 categories | 0.130812 | 1.255482 | 0.104193 | 0.235633 |
| 4 (independent) | 0.130812 | 2.641777 | 0.049517 | 0.148820 |

NR-002's second table has the same fine-scale $I$ and $H$, but aggregation by the same partition yields $\frac1{32}\begin{pmatrix}10&6\\6&10\end{pmatrix}$, not $\frac1{32}\begin{pmatrix}12&4\\4&12\end{pmatrix}$. Its coarse I is about 0.031584 nats. Fine-scale equality therefore does not guarantee equality after a specified aggregation. What matters is where the strong cells sit relative to the partition.

### 4.3 Correlated labels: what the coarse description cannot determine

At the other extreme take $B=\mathrm{Id}_k$, so every sampled flow retains its subcategory label. In this model the label is persistent; unlike the independent subdivision it is a different microscopic routing rule, not a claim that merely changing names changes physical structure. Yet both refinements have the same coarse $P$, throughput, fine margins and number of subcategories. Now

$$
I(P^{(\mathrm{Id}_k)})=I(P)+\log k,\qquad H(P^{(\mathrm{Id}_k)})=H(P)+\log k,
$$

and relative ascendency tends to one. More generally, take $B(q)=q\mathrm{Id}_k+(1-q)J_k$, $0\le q\le1$. Let $h(q,k)$ denote the entropy of one row of $B(q)$. The tag marginals are uniform; their mutual information is $j=\log k-h$, and their joint entropy is $\log k+h$. Hence

$$
\alpha_{k,q}=\frac{I+\log k-h(q,k)}{H+\log k+h(q,k)}.
$$

For each k this is continuous in q, joining the two extremes. For every target $0<a<1$, sufficiently large k places a strictly between these endpoints; some q strictly between zero and one gives $\alpha=a$ exactly. If P is positive, the corresponding refined table is positive. Consequently any robustness value in $(0,1/e]$ can occur in positive refinements of the same positive coarse table, given sufficient subdivision. Values arbitrarily near zero are possible. The maximum is reached at $\alpha=1/e$, not at maximal organisation.

### 4.4 The coarse path law is unchanged

If $r=c$ is positive, define $Q_{ij}=P_{ij}/r_i$, with stationary law $r$. The refined transition matrix is $Q\otimes B$. Summing over destination labels gives $Q_{ij}$ for every starting label, so the partition is strongly lumpable: the observed category process has transition matrix Q for any initial fine distribution, with its projected initial law. With the stationary initial distributions, every finite-dimensional coarse path law is identical for all B, not merely the one-step flow table or coarse AMI profile.

Thus even complete passive observations of the category process cannot identify the refined relative ascendency. This does not assert that the microscopic path laws, returns, mixing, or operational failure rules coincide. Indeed $B(q)$ has eigenvalue $q$ on the zero-sum label subspace; for q near one, label memory can be arbitrarily long while coarse dynamics remain fixed.

## 5. Explanation of failure

The denominator H counts uncertainty of both endpoints at the chosen resolution. Independent labels create more possible descriptions of an exchange without creating new constraints. Correlated labels can do the opposite: they make a finely specified origin unusually informative about a finely specified destination, even when the original exchange pattern has not changed. This is an identifiability problem about the observation map and the partition.

NR-001 lost endpoint alignment; NR-002 lost independent structural coordinates; NR-003 reveals a further ambiguity about which endpoints and relationships are being counted in the first place. The three obstructions are different. Information theory is describing the probability distribution it was supplied with, not malfunctioning.

## 6. Surviving results

For arbitrary deterministic coarsenings $U=f(X)$, $V=g(Y)$, the chain rule gives the exact decomposition

$$
I(X;Y)-I(U;V)=I(X;Y\mid U)+I(U;Y\mid V)\ge0.
$$

The loss is zero precisely when both conditional terms vanish. Equivalently, on each coarse block of positive mass, the refined table factors as $P_{uv}P(x\mid u)P(y\mid v)$. This characterises the independent conditional refinement; labels need not be uniform. Thus unnormalised AMI is monotone under deterministic aggregation, and is invariant under independent conditional subdivision. Given a specified partition, the difference is an exact measure of endpoint dependence discarded by aggregation. T is invariant under block summation; A is invariant for independent subdivision. In contrast, $\alpha$ has no universal coarse-to-fine monotonicity: the two product constructions move it in opposite directions when $0<I<H$.

The surviving information is meaningful, provided the resolution and accounting boundary are specified. Neither $\alpha$ nor $R$ is an invariant of the coarse process. A useful comparison should report the partition, preferably a hierarchy of partitions and their AMI losses. A common resolution allows the relative indices to be used descriptively; actual resilience still requires a model of substitution and response.

## 7. Open questions

- Which partitions preserve the dependence relevant to a particular cascade, input-substitution or adjustment model, rather than merely preserving realised flows? Is exact or approximate lumpability of the response model sufficient?
- Given two non-nested empirical classifications, how much dependence can be compared without inventing a correspondence between incompatible categories? Can a shared refinement or a quantified uncertainty over crosswalks yield defensible bounds?
- How much can $\alpha$ and $R$ vary when refinements must satisfy observed subcategory margins, structural zeros, bounds on individual flows, or a fixed finite number of categories? These restrictions make the unrestricted product construction an upper-level obstruction rather than a direct empirical estimate.
- Can a multi-resolution vector of conditional information losses, paired with identity-preserving path statistics, predict response within a specified family better than the original scalar indices?

### Open questions from different fields

These are research directions, not claims of novelty or established unsolved problems. A literature review is required before asserting any such status.

- **Number theory and discrete mathematics.** With integer flows and fixed throughput T, uniform subdivision may be impossible: $k^2$ must divide each coarse integer cell for the independent uniform construction, whereas k must divide each for the persistent-label construction. For prescribed integer margins and a bounded number of labels, characterise the attainable refined contingency tables and their achievable information range. How much of the continuous obstruction survives integrality at finite throughput?
- **Combinatorial optimisation and complexity.** Given a fine balanced table, find a partition of prescribed block sizes minimising discarded mutual information (or satisfying a bound while preserving response). What is the complexity of this constrained aggregation problem for sparse integer flows? Which graph classes admit efficient algorithms or certified approximation? The unconstrained singleton partition is trivial; the resolution constraint is essential.
- **Dynamical systems and stochastic processes.** The product construction has hidden relaxation modes in the label directions. For a non-product but strongly lumpable chain with fixed coarse Q and fixed refined margins, what bounds can be placed on hidden mixing times and observability from limited tagged or intervention data? Under what conditions does approximate lumpability of a trajectory law control the error in a response statistic? This links to the return-time and identity-preserving observations of NR-001.

## Reproduction and provenance

Run `python3 check.py` to verify the tables, entropy identities, partition sums, product refinements, and target-index construction using the Python standard library. The code is a numerical and exact-arithmetic check of examples, not a proof of the general theorem. Definitions follow NR-002 and the ecological information-measure convention used there. Entropy additivity, the chain rule, data processing and strong lumpability are established concepts; the present note applies them to the classification question arising from the mesoeconomic research programme. Prepared with ChatGPT for review.
