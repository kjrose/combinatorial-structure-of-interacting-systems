# Why average mutual information cannot determine cascade loss

Research note NR-001 · Working draft · 18 December 2026

In one network, losing a single unit stops two of twelve units. In another, it stops all twelve. Even if we measure the mutual information between the starting and ending points of a flow at **every** path length, the two networks give identical answers.

The distinction is between knowing how well the origin predicts the destination and knowing **which** destination it predicts. A deterministic route can be perfectly predictable whether it returns home after two steps or twelve.

## What is measured

Let $P$ be a nonnegative matrix of internal flows divided by their total. Its row and column sums are $r$ and $c$. Using natural logarithms, define average mutual information by

$$
I(P)=\sum_{P_{ij}>0}P_{ij}\log\frac{P_{ij}}{r_i c_j}.
$$

Independently permuting rows and columns leaves this number unchanged. A directed network carries extra information. The receiver labelled $j$ is the sender labelled $j$ at the next step. Independent permutations can change that identification. Simultaneous relabelling preserves it.

At fixed margins, $I(P)=H(r)+H(c)-H(P)$. Consequently, normalizing by the maximum attainable AMI at those margins cannot separate a pair already tied on AMI. This observation alone says nothing about whether additional path lengths help. The next result answers that question for a particular family.

## A family with arbitrarily large ambiguity

Let $n\ge4$ be even. Take a permutation matrix $U$ whose row $i$ sends one unit to its unique successor. Start uniformly, so the joint endpoint law after $k$ steps is $P_k=U^k/n$. Give each unit equal weight.

**Failure rule.** Remove one unit permanently. Each unit depends on its unique predecessor and fails when that predecessor fails. There are no inventories, replacements or restarts. Loss is the fraction of units eventually lost, including the initial removal.

**Proposition.** Two networks can agree on all margins, total internal flow and the entire profile $(I(P_k))_{k\ge1}$ while their losses for every initial removal differ by a factor of $n/2$.

**Proof.** Compare a permutation of $n/2$ disjoint transpositions with one cycle of length $n$. Every power of either permutation is a permutation. Each endpoint table therefore has exactly $n$ positive cells of mass $1/n$, with uniform margins. Hence

$$
I(P_k)=n\frac1n\log\frac{1/n}{1/n^2}=\log n
$$

for every positive integer $k$. Failure travels exactly around the cycle containing the removed unit. The losses are $2/n$ and $1$. ∎

| Network on 12 units | One-step AMI | Two-step AMI | Probability of return after two steps | Loss |
|---|---:|---:|---:|---:|
| Six pairs | log 12 | log 12 | 1 | 1/6 |
| One ring | log 12 | log 12 | 0 | 1 |

**Consequence for prediction.** Any point estimate using only the common observations must give the same answer for both networks. By the triangle inequality, its worst absolute error on the pair is at least $(1-2/n)/2$. For twelve units this is 41⅔ percentage points. The midpoint attains the bound on this pair.

## Does the ambiguity require disconnected networks?

For return probabilities, no. Write $J$ for the matrix with every entry $1/n$. For $0<q<1$ replace either transition matrix by $M=qU+(1-q)J$. Both networks now have strictly positive flows. Since $UJ=JU=J^2=J$,

$$
M^k=q^kU^k+(1-q^k)J.
$$

The endpoint tables $M^k/n$ have identical multisets of entries and uniform margins for every $k$. Yet the two-step return probabilities $\operatorname{tr}(M^2)/n$ differ by exactly $q^2$.

This extension concerns return probabilities only. The unique-predecessor failure rule no longer applies. Declaring every positive input essential would make both dense networks fail completely.

## What remains useful

AMI describes dependence between flow endpoints. These examples rule out exact recovery of the specified loss from the profile alone. They leave open its predictive usefulness in a particular population. For these examples, recording the two-step return probability immediately separates the networks. For the general permutation family, the cycle length of the affected unit gives the exact loss.

An economic reading requires essential inputs. An ecological reading requires an equally explicit dependence mechanism, for example obligate support lost when a partner disappears. A measured transfer alone establishes neither. The argument applies to internal flows and does not analyse every convention for boundary inputs or exports.

## Reproduce the example

Run [check.py](check.py) with Python 3. It uses only the standard library. Twelve steps cover the joint period of the two permutations.

## Background and provenance

- [Ulanowicz, Information Theory in Ecology](https://people.clas.ufl.edu/ulan/files/INFOECOL.pdf) gives the ecological background for flow information and ascendency.
- [enaR implementation](https://rdrr.io/cran/enaR/src/R/enaAscendency.R) documents related indices and flow conventions.
- The twelve-unit example comes from Theorem 1 of the first AI-assisted research report in Kelly Rose’s mesoeconomics project. This draft extends the comparison to all path lengths, a prediction bound and a positive-flow example. Prepared with ChatGPT for review. No priority claim or independent peer review.
