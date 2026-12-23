# Dimensional collapse of ecological flow measures

Research note NR-002 · Working draft for review · 18 December 2026

[LaTeX manuscript](NR-002.tex) · [Reproduction script](check.py)

## 1. Motivation

One of the more interesting aspects of ecological network analysis is the attempt to distinguish between the growth of a system and its development. An ecosystem may process more material or energy without materially changing the relationships between its constituent parts. On the other hand, a system may develop a considerably more organised set of relationships without increasing the total amount of flow. It is reasonable to suppose that these two phenomena should be measured differently.

There is a similar distinction in economics. Two economies may produce the same quantity of goods and services, yet organise their production in substantially different ways. Merely knowing that each producer has increased its output tells us little about whether the economy has developed new relationships, become more specialised, or acquired additional ways of reorganising itself in response to a disturbance.

Information theory provides an attractive language in which to investigate this distinction. If we consider the transfers between units of a system as a probability distribution, the entropy of that distribution measures the diversity of the realised flows, while average mutual information (AMI) quantifies the extent to which knowing the origin of a flow tells us something about its destination. Multiplying these quantities by total system throughput gives the familiar ecological measures of development capacity and ascendency. The difference between them is called overhead.

It is particularly tempting to interpret ascendency and overhead as two distinct properties of organisation: the first associated with the constraint imposed by existing relationships, the second with the multiplicity of relationships available to the system. This suggests that measuring both, together with measures of relative organisation and a balance between organisation and overhead, might provide a richer description of an economy than measuring AMI alone.

This is a plausible direction to pursue. The calculations are inexpensive, the quantities have meaningful information-theoretic interpretations, and closely related indices have already been applied to economic input-output networks (Huang and Ulanowicz, 2014).

There is, however, an important distinction between giving two quantities different interpretations and establishing that the quantities carry independent information. It is this distinction which we investigate here.

## 2. Hypothesis

In NR-001 we considered whether AMI alone could determine the response of a system to the removal of one of its constituent units. We found networks with the same AMI at every path length and very different cascade losses. A natural response is to ask whether a broader collection of information-theoretic measures might distinguish systems which AMI alone cannot.

Before considering a particular dynamical model, we ought to ask a simpler question: **how many independent observations does this collection actually provide?**

For the purposes of this investigation, suppose that we already know how much flow originates at, and terminates at, each unit. This is a particularly natural comparison in input-output systems: gross output, final demand and value added constrain the marginal totals of the internal exchanges. The structural question concerns how those exchanges are distributed among specific pairs of units.

The hypothesis is that joint flow entropy, AMI, ascendency, overhead, relative ascendency and the associated robustness index might provide more than one independent coordinate of variation in these relationships, once the total flow and margins are controlled.

We will show that they do not. Moreover, normalising AMI by the maximum information theoretically attainable at those margins does not change this conclusion. The observation concerns the standard whole-table information measures, not all ecological network analysis.

## 3. Formalization

Let $F=(F_{ij})$ be a nonnegative $m\times n$ table of flows measured in a common unit, with positive total throughput

$$
T=\sum_{i,j}F_{ij},\qquad P=F/T.
$$

Let $r_i=\sum_j P_{ij}$ and $c_j=\sum_i P_{ij}$ be its source and destination margins. We assume strictly positive margins, with $m,n\geq2$, and use natural logarithms throughout. Zero cells contribute zero to entropy sums.

Write $H$ for the Shannon entropy of the joint distribution and $I$ for the mutual information of its endpoints:

$$
H(P)=-\sum_{P_{ij}>0}P_{ij}\log P_{ij},
$$

$$
I(P)=\sum_{P_{ij}>0}P_{ij}\log\frac{P_{ij}}{r_i c_j}.
$$

By expanding the logarithm and summing first over rows and columns,

$$
I(P)=H(r)+H(c)-H(P).
$$

Denote the development capacity by $C$, ascendency by $A$, total overhead by $\Phi$, and relative ascendency by $\alpha$:

$$
C=TH(P),\qquad A=TI(P),\qquad \Phi=C-A,
$$

$$
\alpha=\frac{A}{C}=\frac{I(P)}{H(P)},\qquad
\frac{\Phi}{C}=1-\alpha.
$$

In these conventions the specific overhead is

$$
\frac{\Phi}{T}=H(P)-I(P)
=H(X\mid Y)+H(Y\mid X),
$$

where $X,Y$ are the source and destination of a sampled unit of flow. Thus overhead measures conditional uncertainty in both directions. This is not, by itself, a measurement of whether one input can substitute for another in a production process.

We also consider the commonly used robustness function

$$
R(\alpha)=-\alpha\log\alpha
$$

(with its continuous extension $R(0)=0$), and the margin-normalised AMI proposed in the original mesoeconomic investigation,

$$
\eta(P)=\frac{I(P)}{I_{\max}(r,c)},\qquad
I_{\max}(r,c)=\max_{Q\in\mathcal{T}(r,c)}I(Q),
$$

where

$$
\mathcal{T}(r,c)=\{Q\geq0:Q\mathbf{1}=r,\ Q^\mathsf{T}\mathbf{1}=c\}
$$

is the transportation polytope. The denominator depends on the specified margins and admissible table class, not on the observed arrangement within that class. For the unrestricted polytope with at least two positive rows and columns, $I_{\max}>0$: a sufficiently small nonzero $2\times2$ exchange at the positive independence table preserves both margins and produces a non-independent table, whose mutual information is positive.

We use a single consistently defined flow table for all these measures. In an open ecological system this may be an augmented table including boundary flows. A measure calculated over only internal cells must not be silently combined with a measure calculated over a different table.

## 4. Counterexample

### Collapse to a single coordinate

Fix $T$, $r$ and $c$, and let

$$
S=H(r)+H(c).
$$

From the entropy identity it follows immediately that

$$
H(P)=S-I(P).
$$

Substitution into the definitions yields the following.

**Proposition 1.** On a fixed marginal class with fixed total throughput, the entire observation vector consisting of AMI, joint entropy, development capacity, ascendency, total and specific overhead, relative ascendency, relative overhead, robustness and margin-normalised AMI factors through the single scalar $I(P)$.

**Proof.** Every entry of the vector is a function of $I=I(P)$ and the fixed constants $T,S,I_{\max}(r,c)$:

| Quantity | Formula at fixed margins and throughput |
|---|---|
| AMI | $I$ |
| Joint entropy | $S-I$ |
| Ascendency | $TI$ |
| Development capacity | $T(S-I)$ |
| Overhead | $T(S-2I)$ |
| Specific overhead | $S-2I$ |
| Relative ascendency | $I/(S-I)$ |
| Relative overhead | $(S-2I)/(S-I)$ |
| Robustness | $-\alpha\log\alpha$ |
| Margin-normalised AMI | $I/I_{\max}(r,c)$ |

Since the vector includes $I$ itself, two tables in this class have identical observation vectors if and only if they have the same AMI. $\square$

In particular,

$$
A+C=TS,\qquad \Phi=TS-2A.
$$

The purported observations of organised flow and overhead cannot vary independently in this experiment. There is exactly one degree of freedom in the values of these indices; the underlying table, of course, may have many.

### Constructing two indistinguishable tables

To understand what this result means structurally, consider four equally active units. Each sends eight units of flow and receives eight. Suppose that each has two relatively strong outgoing relationships (three units of flow) and two weak ones (one unit of flow). We arrange the stronger exchanges in two different ways:

$$
F^{(1)}=\begin{pmatrix}
3&3&1&1\\
3&3&1&1\\
1&1&3&3\\
1&1&3&3
\end{pmatrix},
\qquad
F^{(2)}=\begin{pmatrix}
3&3&1&1\\
1&3&3&1\\
1&1&3&3\\
3&1&1&3
\end{pmatrix}.
$$

In the first system, units 1 and 2 share the same preferred destinations, and units 3 and 4 share another pair of preferred destinations. We might describe this as a strongly modular pattern of exchange. In the second, every unit has a different pair of preferred destinations. Rather than lying in two separate groups, the strong relationships overlap around the system.

The construction deliberately holds constant the number of units, the total flow, every margin, the number of strong and weak relationships of each unit, and indeed the entire multiset of individual flows. Both tables are strictly positive. No distinction relies on missing links or a comparison between a disconnected network and a connected one.

For each table $T=32$, $r_i=c_i=1/4$, and eight entries of $P$ equal $3/32$ while eight equal $1/32$. Consequently both have

$$
H=\log32-\tfrac34\log3,\qquad
I=\tfrac34\log3-\log2.
$$

All the measures in Proposition 1 are therefore identical. Yet we can make a purely structural distinction independent of any assumptions about failure or substitution: $F^{(1)}$ has rank two, whereas $F^{(2)}$ has rank three. For the first table there are two independent rows. For the second the sum of rows 1 and 3 equals the sum of rows 2 and 4, but the upper-left $3\times3$ minor has determinant 16.

There is also a direct combinatorial distinction. If we represent suppliers and recipients as the two sides of a bipartite graph and retain precisely the stronger relationships, the first table gives two disjoint four-cycles and the second gives a single eight-cycle. This distinction concerns the pattern of strong flows, not the connectivity of the full positive flow graph. It persists even under independent permutations of rows and columns.

| Observation | First table | Second table |
|---|---:|---:|
| Total throughput | 32 | 32 |
| AMI (nats) | 0.130812 | 0.130812 |
| Joint entropy (nats) | 2.641777 | 2.641777 |
| Relative ascendency | 0.049517 | 0.049517 |
| Matrix rank | 2 | 3 |
| Components of strong-flow bipartite graph | 2 | 1 |

This is a different obstruction from NR-001. There we exploited the distinction between a contingency table and the identification of endpoints in a directed network. Here the two contingency tables themselves are structurally different: no independent row and column permutations can transform one into the other, since such permutations preserve rank.

## 5. Explanation of failure

Why does the collection collapse? If we select a unit of flow at random, the total uncertainty about its source and destination, considered separately, is $S$. At fixed margins this uncertainty is known before examining any individual relationship. The joint entropy records the amount of uncertainty remaining when the endpoints are considered together; their mutual information records the difference. These cannot be independent quantities once $S$ is fixed.

The same holds for the extensive flow measures. Capacity and ascendency divide a fixed sum $TS$ between them in this comparison. Overhead is their difference. Changing the notation, dividing by capacity, or applying a nonlinear function does not create a new observation.

The normalisation $\eta$ is particularly instructive. It was proposed because the maximum attainable AMI depends on the margins. Comparing a system with that maximum may be more meaningful than comparing absolute AMI across systems with very different marginal distributions. Nevertheless, if the margins are fixed, computing that maximum (a minimum-entropy coupling problem, known to be NP-hard in general; see Kovačević et al., 2015) and dividing by it changes only the scale of the existing observation. It cannot distinguish any pair already tied on AMI. The computational difficulty of finding the normalising constant does not alter this fact.

We should also distinguish information equivalence from monotonicity. Relative ascendency is strictly increasing in $I$ at fixed margins, since its derivative with respect to $I$ is $S/(S-I)^2>0$. The function $R(\alpha)=-\alpha\log\alpha$ increases for $0<\alpha<1/e$ and decreases for $1/e<\alpha<1$. Its derivative is $-\log\alpha-1$. Thus it may give the same value at two different degrees of organisation. It is a deterministic function of AMI in a marginal class, but it does not generally determine AMI in return. The same factorisation holds for any prescribed function of $\alpha$, including variants of the robustness curve with fixed shape parameters.

The deeper issue is dimensional. The transportation polytope with $m$ source units and $n$ recipient units has affine dimension $(m-1)(n-1)$: the $m+n$ row and column constraints contain one redundancy. At a positive table other than the independence table $rc^\mathsf{T}$, the AMI function has a nonzero differential within this polytope.

To see why, consider the infinitesimal reassignment which increases cells $(i,j),(k,l)$ and decreases cells $(i,l),(k,j)$ by equal amounts. This leaves both margins unchanged. The directional derivative of AMI is

$$
\log\frac{P_{ij}P_{kl}}{P_{il}P_{kj}}.
$$

If every such derivative vanishes, all multiplicative $2\times2$ minors vanish: the positive table has rank one, so its margins force it to be $rc^\mathsf{T}$. Conversely the derivatives vanish at that independence table.

**Proposition 2.** By the implicit function theorem, each interior non-independent table lies locally in a constant-AMI level set of dimension

$$
(m-1)(n-1)-1.
$$

The entire observation vector is constant on that level set. In our $4\times4$ example the underlying table has nine free coordinates, and the level set has dimension eight. The issue is not simply the existence of two carefully selected tables: there is a continuum of locally distinct tables which the collection of measures cannot distinguish.

This dimension statement is local, not a claim about the global topology or connectivity of a level set. It also assumes the full positive transportation polytope; structural zeros or further constraints may reduce its dimension.

## 6. Surviving results

The algebraic collapse does not invalidate the distinction between growth and organisation which motivated the investigation. If throughput varies, it is an additional observable; a uniform scaling of all flows changes the extensive measures without changing the probability table. For the standard whole-table family, without fixing margins or totals, the sufficient coordinates are $(T,H,I)$. If throughput is fixed, the family factors through $(H,I)$. If margins are also fixed, $H$ ceases to be independent of $I$.

The margin-normalised index $\eta$ needs the full margins (and the admissible support convention) for its denominator. The three-coordinate statement should not be extended to it without this information.

There is a useful consequence for a related family of weighted ecological indices. Ulanowicz, Holt and Barfield (2014) define effective numbers of flows, nodes, links per node and roles (effective trophic depth). With the common flow-table convention and natural logarithms, these can be written as

$$
f=e^H,\quad
\ell=e^{(H-I)/2},\quad
n_{\mathrm{eff}}=e^{(H+I)/2},\quad
d=e^I.
$$

The notation $\ell,d$ here avoids conflict with our marginal vectors $r,c$. The identity $f=d\ell^2$ is already present in their work. At fixed margins, $n_{\mathrm{eff}}=e^{S/2}$ is constant, while the other three effective counts are functions of $I$ alone. They cannot distinguish the two tables in Section 4. This does not negate the descriptive or empirical value of those indices.

Another useful consequence concerns empirical studies. If a model includes AMI, joint entropy, ascendency, capacity and overhead as separate predictors, their apparent agreement is not independent confirmation of an ecological hypothesis. At fixed margins, a linear combination of the extensive indices is merely an affine function of AMI. Nonlinear functions of AMI may still improve a restricted regression model by supplying useful basis functions, but that is a modelling advantage, not additional information about the original network.

It is important not to overstate the conclusion. Across systems whose margins vary, the measures may vary in more than one coordinate. Boundary-specific subtotals, node-specific quantities, individual link contributions, spectra, support and path statistics are not included in Proposition 1. Nor does the result establish that AMI, ascendency or overhead have no predictive value within a specified system class. It establishes that the listed whole-table indices do not independently resolve ambiguity once the accounting constraints are known.

These comparisons fix the identities and marginal totals of the units. In practical input-output and ecological networks, deciding which units to observe is itself a modelling choice. The first table has two pairs of identical row and column profiles, so it admits a particularly natural coarsening. The second does not share that block structure. This gives a direct next question: can the measures themselves be compared across a change of classification, even when underlying exchange patterns are not changed? [NR-003](../NR-003-classification-dependence/README.md) investigates precisely this point.

## 7. Open questions

We began by asking whether a collection of measures could retain more of the structure of an economy than AMI alone. The answer suggests several directions which are more likely to be fruitful than constructing another transformation of AMI.

- Which additional observations distinguish systems in the same fixed-margin, fixed-AMI level set? The counterexample suggests beginning with the singular spectrum, the overlap of input and output profiles, and weighted patterns of connectivity.
- Can the additional structural coordinates be derived from a particular model of shock propagation or adjustment, rather than chosen solely because they vary independently of AMI?
- When the margins vary over time, can a decomposition separate changes in scale, marginal diversity and endpoint dependence from changes in the arrangement of exchanges?
- Is there a principled way to compare systems at different resolutions and classifications? The dependence of entropy-based measures on aggregation is investigated separately in [NR-003](../NR-003-classification-dependence/README.md).
- What can be learned about genuine replacement capacity from information contained in realised flows, and what requires independent observations of feasible production techniques?

The intent is not to discard information theory, but to determine precisely which information is being measured. A richer description of the organisation of interacting systems must look beyond names given to transformations of the same scalar.

### Open questions from different fields

**Combinatorial matrix realisation.** Fix integer row and column sums and the multiset of cell values. NR-002 exhibits two realisations of these data having different ranks and strong-flow support connectivity. What ranks and support-component structures are attainable within such a fibre? For instance, with a prescribed threshold, what is the computational complexity of deciding whether a realisation of rank at most $k$ exists with connected strong-flow bipartite support? Here the histogram fixes entropy in advance; the problem concerns the combinatorial structure remaining after information measures are fixed. A literature review of matrix- and graph-realisation problems is needed before claiming novelty.

## Reproduce the example

Run [check.py](check.py) with Python 3. The script uses only the standard library and computes the measures, verifies the exact rational matrix ranks, and counts the components of the strong-flow bipartite graphs. Build the manuscript with `latexmk -pdf NR-002.tex` or two runs of `pdflatex NR-002.tex`.

## Level sets and reconstruction

**Elementary derivation.** On a fixed-margin segment of probability tables the second derivative of AMI in nats is $\sum_{D_{ij}\ne0}D_{ij}^2/P_{ij}(t)>0$ for nonzero direction $D$ at interior times. Thus a curved level set as in Proposition 2 can contain distinct tables but no nontrivial straight segment. An exact convex observation fibre determines AMI only when it determines the normalized table.

**Literature result and scope.** [Kovačević, Stanojević and Šenk (2015)](https://doi.org/10.1016/j.ic.2015.04.003) treat joint-law entropy extrema for couplings. [Devetak and Mandel (2026)](https://arxiv.org/abs/2603.21895v1), Lemma 3.3, give the unrestricted sector-pair completion.

**Elementary derivation.** With compatible block totals and no forbidden cells, that completion sets firm AMI exactly to block AMI. The excess in any compatible table is its KL divergence to the completion. Post-hoc diagonal deletion can break the margins. See the [December audit, §2](../../references/2026-12-literature-integration.md) for the proof and the distinction from a distribution on networks.

## Background and provenance

- R. E. Ulanowicz, S. J. Goerner, B. Lietaer and R. Gomez (2009). [Quantifying sustainability: Resilience, efficiency and the return of information theory.](https://doi.org/10.1016/j.ecocom.2008.10.005) *Ecological Complexity* 6(1), 27–36.
- J. Huang and R. E. Ulanowicz (2014). [Ecological Network Analysis for Economic Systems: Growth and Development and Implications for Sustainable Development.](https://doi.org/10.1371/journal.pone.0100923) *PLOS ONE* 9(6), e100923.
- R. E. Ulanowicz, R. D. Holt and M. Barfield (2014). [Limits on ecosystem trophic complexity: insights from ecological network analysis.](https://doi.org/10.1111/ele.12216) *Ecology Letters* 17(2), 127–136.
- M. Kovačević, I. Stanojević and V. Šenk (2015). [On the entropy of couplings.](https://doi.org/10.1016/j.ic.2015.04.003) *Information and Computation* 242, 369–382.
- [enaR ascendency implementation](https://rdrr.io/cran/enaR/src/R/enaAscendency.R) documents the standard measured quantities and the separate treatment of boundary flows.

The starting observation is Theorem T2 of the first AI-assisted mesoeconomic research report of 17 December 2026. This working note corrects its monotonicity statement about robustness and develops a positive-flow counterexample, a local dimension argument, and implications for the effective ecological indices. The algebraic entropy identities are classical, and the relationships among the effective indices are established in the literature. The present purpose is to delimit their independent information content in controlled marginal comparisons. Prepared with ChatGPT for review; no mathematical priority or independent peer-review claim.
