# Why average mutual information cannot determine cascade loss

Research note NR-001 · Working draft · 18 December 2026

[LaTeX source](NR-001.tex) · [Reproduction script](check.py)

## 1. Motivation

The intuition motivating this investigation is that the organization of a system's internal flows should contain information about its susceptibility to disturbance. If a system depends heavily on particular relationships between its constituent parts, the interruption of those relationships might reasonably be expected to have consequences beyond the immediate loss of flow. Information theory offers an attractive mathematical language for expressing this intuition. The difficulty lies in determining precisely which information must be measured.

Consider an economy in which the output of one enterprise forms part of the input of another. If a particular producer disappears, the immediate loss is its own production. But if other enterprises cannot replace that input, their production may cease as well. By considering the economy as a network of interactions rather than as a collection of isolated enterprises, we gain a means of studying this second kind of loss. A similar question arises in ecological systems, although the mechanisms of dependence may be rather different.

It would be useful to obtain some intuition about such cascades without having to model the full dynamics of the economy. A first approach is to examine how specialised the exchanges within the system are. If a producer supplies many consumers and a consumer draws on many producers, the exchanges may be relatively diffuse. If each producer supplies only a small number of consumers and each consumer depends heavily on particular producers, the exchanges are more constrained. The loss of a highly specialised relationship might be more difficult to accommodate than the loss of one of many interchangeable relationships.

However, counting the number of relationships is not sufficient. An enterprise receiving nearly all its inputs from one supplier and a negligible amount from several others is in a rather different situation from one receiving equal amounts from the same number of suppliers. Nor should a measure of specialisation confuse the preference for particular relationships with the fact that some enterprises are much larger than others. Average mutual information (AMI), familiar from the study of ecological flows and ascendency, offers a way to address both problems: it compares the distribution of actual exchanges to the distribution expected under independent mixing with the same margins.

This makes AMI a natural measure to investigate, not because it is a measure of failure in itself, but because it measures something which might reasonably be related to failure.

## 2. Hypothesis

There are two distinct steps in the proposed argument. The first is that constrained routing reflects specialised relationships, some of which may be difficult to replace. The second is that the organisation of these relationships, as quantified by AMI, tells us how far a disturbance propagates.

The first step requires assumptions about the nature of the exchanges. A measured flow is not necessarily an essential input. Rather than allow this ambiguity to obscure the second step, we will study a system in which every observed relationship is explicitly essential. This gives the proposed measure the benefit of the strongest possible correspondence between observed flow and dependency.

The hypothesis under investigation is that, once system size, total internal flow and flow margins are fixed, AMI contains sufficient information to determine eventual loss following the removal of a unit. In fact, we consider the stronger observation consisting of AMI at every path length. If even this cannot distinguish systems with different losses, there is a structural obstruction to the inference, independent of how accurately AMI is measured.

This is a hypothesis about sufficiency, not a claim that increasing AMI must increase (or decrease) loss. Nor is it the assertion that AMI cannot be empirically correlated with loss within a particular class of economies.

## 3. Formalization

Let $F_{ij}$ denote the nonnegative internal flow from unit $i$ to unit $j$, let $T=\sum_{ij}F_{ij}>0$, and put $P_{ij}=F_{ij}/T$. Let $r_i$ and $c_j$ be the row and column sums of $P$. Writing $H$ for Shannon entropy (using natural logarithms),

$$
I(P)=\sum_{P_{ij}>0}P_{ij}\log\frac{P_{ij}}{r_i c_j}
=H(r)+H(c)-H(P).
$$

Equivalently, for the origin $X$ and destination $Y$ of a randomly sampled unit of flow, $I(X;Y)=H(Y)-H(Y\mid X)$. AMI measures how much knowing the origin reduces uncertainty about the destination. At fixed margins, a larger AMI corresponds to lower conditional uncertainty. In a balanced system of $n$ equally active units, the largest possible value is $\log n$. It is attained when every source has a unique destination and every destination a unique source.

A measure of the immediate organisation of flow might be insufficient simply because a cascade is a multistep process. For a balanced system with positive margins $r=c$, define the row-stochastic transition matrix $Q$ by $Q_{ij}=P_{ij}/r_i$. Starting a walk with distribution $r$, the joint law of the starting and ending units after $k$ transitions is $P_k=\mathrm{diag}(r)Q^k$. The distribution $r$ is stationary, and $P_1=P$. We use the walk only to define the multistep flow statistic, not to model failure.

Our strengthened hypothesis is that there exists a function of $n,T,r,c$, the entire profile $(I(P_k))_{k\geq1}$, and the identity of the removed unit $i$ that gives the eventual loss $L(i)$ under a fixed dependency rule. We specify such a rule below and show that no such function exists on the resulting class.

## 4. Counterexample

### Constructing the two networks

Start with the most specialised possible balanced system: twelve identical units, each supplying one unit and receiving one unit of flow, with no self-supply. Because each unit has precisely one supplier and one consumer, the network is a disjoint union of directed cycles. There is no uncertainty about the next destination, and the destination of a uniformly sampled starting unit is itself uniform. Thus AMI is maximal, equal to $\log 12$.

Now vary only the wiring. Imagine beginning with a collection of cycles. Cutting one directed edge in each of two cycles and exchanging their destinations joins the two cycles into one longer cycle. No unit gains or loses a supplier or consumer, and no flow amount changes. Only the size of the resulting cycle changes. This operation can be repeated until all the units lie in one cycle.

The smallest possible cycle without self-supply is a reciprocal pair. At one extreme, organise the twelve units into six independent pairs. At the other extreme, join them into a single directed ring of twelve.

```text
Six reciprocal pairs                 One directed ring

1 <-> 2    3 <-> 4    5 <-> 6       1 -> 2 -> 3 -> ... -> 12
7 <-> 8    9 <-> 10  11 <-> 12      ^                    |
                                    +--------------------+
```

The choice of twelve is illustrative, not a mathematical requirement. It gives six small modules and makes the contrast easy to see. Both networks have identical total flow, uniform margins, identical in- and out-degrees, no self-loops, and the same maximum local routing certainty. Only the placement of dependencies relative to one another changes.

Why should this affect propagation? Assume each unit requires its unique predecessor's output, cannot substitute another supplier, and fails permanently if that input is lost. In the paired network, a failure reaches the partner and then returns to the already failed starting unit. In the ring, it travels to a new unit at every step until all twelve have failed.

### A family with arbitrarily large ambiguity

Let $n\geq 4$ be even. Let $U$ be a permutation matrix whose row $i$ sends one unit to its unique successor. Start uniformly, so the joint law of the starting and ending units after $k$ steps is $P_k=U^k/n$.

**Failure rule.** Remove one unit permanently. Each unit depends on its unique predecessor and fails permanently when that predecessor fails. There are no substitute inputs, inventories, or restarts. Loss $L$ is the fraction of units eventually lost, including the initial removal.

**Proposition.** Two networks can agree on all margins, total internal flow, and the complete profile $(I(P_k))_{k\geq1}$ while their losses for every initial removal differ by a factor of $n/2$.

**Proof.** Compare a permutation of $n/2$ disjoint transpositions with one cycle of length $n$. Every power of either permutation is a permutation. Each endpoint table therefore has exactly $n$ positive cells of mass $1/n$, with uniform margins. Hence

$$
I(P_k)=n\frac{1}{n}\log\frac{1/n}{1/n^2}=\log n
$$

for every positive integer $k$. Failure travels exactly around the cycle containing the removed unit. The respective losses are $2/n$ and $1$. Their ratio is $n/2$. $\square$

| Network on 12 units | One-step AMI | Two-step AMI | Probability of return after two steps | Loss |
|---|---:|---:|---:|---:|
| Six pairs | log 12 | log 12 | 1 | 1/6 |
| One ring | log 12 | log 12 | 0 | 1 |

## 5. Explanation of failure

The difference is not in specialisation; it is in **where a dependency chain closes**. Small cycles confine the effect locally. A large cycle couples the fate of the whole system.

The same argument also explains why looking farther ahead using endpoint AMI does not help. After two steps a unit in a pair has returned to itself; a unit in the long ring has reached a different unit. But both destinations are equally predictable given the origin. This remains true at every path length.

The fundamental difficulty is that AMI measures how well the origin predicts the destination, not which destination it predicts. Independent permutations of the rows and columns of a joint endpoint table leave its AMI unchanged. As a statistic of two random variables this symmetry is natural. In a directed system, however, the receiver labelled $j$ is the same entity as the sender labelled $j$ on the next step. Independent permutations can change this identification, while a simultaneous relabelling preserves it.

This is precisely what joining two cycles exploits. AMI forgets the alignment between successive relationships. In a pair, the two-step destination is the origin itself; in a ring it is another unit. Both endpoint tables carry the same amount of information, even though they describe different structural relationships.

### Does the ambiguity require disconnected networks?

For the endpoint return statistic, no. Write $J$ for the matrix with every entry $1/n$. For $0<q<1$, replace either transition matrix by $M=qU+(1-q)J$. Both networks now have strictly positive flows. Since $UJ=JU=J^2=J$,

$$
M^k=q^k U^k+(1-q^k)J.
$$

The endpoint tables $M^k/n$ have identical multisets of entries and uniform margins for every $k$, so their AMI profiles remain identical. Yet the two-step return probabilities

$$
R_2=\frac{\mathrm{tr}(M^2)}{n}
$$

are $q^2+(1-q^2)/n$ for the paired construction and $(1-q^2)/n$ for the ring. Their difference is exactly $q^2$.

This extension concerns **return probabilities only**, not the cascade-loss proposition. The unique-predecessor failure rule no longer applies to a dense matrix. Declaring every positive input essential would cause either dense network to fail completely. A graded, threshold-based, or substitutable-input rule would need to be specified and analysed separately.

## 6. Surviving results

The counterexample does not invalidate the intuition with which we began. Specialisation and dependency may be informative about vulnerability. What fails is the inference that the amount of endpoint information is sufficient to determine the extent of propagation.

**Consequence for prediction.** Any point estimate using only the common observations must give the same answer for both networks. By the triangle inequality, its worst absolute error on this pair is at least $(1-2/n)/2$. For twelve units this is $5/12$, or approximately 41.7 percentage points. The midpoint attains the bound on this pair. The multiplicative ambiguity grows without bound as $n$ increases, although loss itself remains bounded by one.

Since both networks attain the maximum AMI at their uniform margins, dividing by that maximum cannot resolve the ambiguity either.

There is also a positive result within the model. For a permutation network, let $d_i$ be the length of the cycle containing the removed unit $i$. Then

$$
L(i)=\frac{d_i}{n},\qquad
d_i=\min\{k\geq 1:(U^k)_{ii}=1\}.
$$

Thus the first return time of that same unit determines its loss exactly. Where AMI discards identity, the diagonal of a transition power preserves it. In particular, the uniform-start two-step return probability separates the two constructions immediately.

More generally, write $a_d$ for the number of cycles of length $d$. If $b_k=\mathrm{tr}(U^k)$, then

$$
b_k=\sum_{d\mid k}d a_d.
$$

The cycle counts can be recovered recursively from $b_1,\ldots,b_n$, since $k a_k=b_k-\sum_{d\mid k, d<k}d a_d$. Consequently the distribution of losses under uniformly random initial removal is determined by the trace profile, with probability $d a_d/n$ of losing the fraction $d/n$. This is a statement about permutation networks under the specified failure rule, not about arbitrary weighted networks.

The difference between AMI and the trace is that one discards the identity of the endpoint whereas the other asks whether the endpoint is the origin itself. Thus the result gives a positive prescription: seek observations which preserve a feature of the network that the target actually depends on. But before introducing additional quantities, it is worth asking whether the other information-theoretic indices already used in ecological network analysis provide this missing information or merely transform the same underlying scalar. This is the question of [NR-002](../NR-002-dimensional-collapse/README.md).

## 7. Open questions

The purpose of this investigation was to find a measure which retains enough information about the structure of exchanges to provide insight into propagation. Rather than abandon the original intuition, the counterexample suggests that we should examine structures and measures which retain the identity of the units through which a disturbance can travel.

- Can the connection between specialised exchange and essential inputs be made precise when a unit requires several complementary inputs or has alternative suppliers? This suggests studying minimal sufficient input sets, rather than inferring a failure rule from the flow matrix alone.
- What identity-preserving structural information, short of the entire network and dependency rule, is sufficient to bound loss? The role of cycle closure in the restricted permutation model suggests examining reachability, strongly connected components, and more general dependency structures.
- Does AMI nevertheless have predictive value within explicitly defined families of systems? A useful empirical study should state which dependency rules and substitution mechanisms are held fixed and compare AMI against baseline structural measures.
- Can a comparable ambiguity result for cascade loss be established with strictly positive flows and a realistic graded or substitutable-input dependency rule? The positive-flow extension above addresses return probabilities only.

An economic interpretation requires essential inputs; an ecological interpretation requires a comparably explicit dependence mechanism, such as obligate support lost when a partner disappears. A measured transfer alone establishes neither. The argument concerns internal flows and does not analyse every convention for boundary inputs or exports.

### Open questions from different fields

**Arithmetic reconstruction.** The return-count relation $b_k=\sum_{d\mid k}d a_d$ is a divisor-sum transform, with classical Möbius inversion giving $a_d=d^{-1}\sum_{e\mid d}\mu(d/e)b_e$. But complete observations are not always available. Let $n$ be known and restrict the unknown cycle counts to nonnegative integers with $\sum_d d a_d=n$ and $a_1=0$. Which finite sets of exponents $K$ make $(b_k)_{k\in K}$ injective on this class? Can one choose a small set of inexpensive exponents, or reconstruct the cycle counts stably from noisy partial traces? This is a constrained arithmetic inverse problem prompted by the surviving result, not a claim that Möbius inversion itself is new.

## Reproduce the example

Run [check.py](check.py) with Python 3. It uses only the standard library. Twelve steps cover the joint period of the two permutations.

Build the manuscript with `latexmk -pdf NR-001.tex` (or run `pdflatex NR-001.tex` twice).

## What a deletion study can test

**Empirical finding.** [Ståhl et al. (2025)](https://doi.org/10.1111/oik.11139), Fig. 5 and supporting analyses, report mostly negative associations between relative ascendency and the fraction of primary removals needed for half loss in Gulf of Riga webs under descending degree or strength. The weighted all-input-loss case showed little association, as did random and ascending orders. [Canning and Death (2018)](https://doi.org/10.1007/s11284-018-1585-1) found stronger predictive value under random deletions in other qualitative webs.

**Elementary derivation.** A within-ensemble association cannot contradict the single-removal counterexample. Multiple primary removals, secondary loss thresholds, and changing degree order to strength order all change the response experiment. Relative ascendency also divides AMI by joint endpoint entropy.

**Proposed experiment.** Replay the archived orders, then hold the intended order and protected species fixed across weights. Report half loss separately from the final fraction lost after one seed. See the [December audit, §3](../../references/2026-12-literature-integration.md) for source discrepancies and the held-out test.

## Background and provenance

- [R. E. Ulanowicz, Information Theory in Ecology](https://people.clas.ufl.edu/ulan/files/INFOECOL.pdf) provides ecological background for flow information and ascendency.
- [enaR implementation](https://rdrr.io/cran/enaR/src/R/enaAscendency.R) documents related indices and flow conventions.

The twelve-unit example originates in Theorem 1 of the first AI-assisted research report in Kelly Rose's mesoeconomics project. This working note extends the comparison to all path lengths, a prediction bound, a positive-flow example for return probabilities, and a trace-based recovery result for permutation networks. Prepared with ChatGPT for review. No priority claim or independent peer review.
