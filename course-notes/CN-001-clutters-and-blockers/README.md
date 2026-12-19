# Clutters, blockers, and minimum failure sets

Course notes CN-001 · Mathematical background for the Combinatorial Structure of Interacting Systems programme · 19 December 2026

## Introduction

These notes are a refresher for readers acquainted with elementary discrete mathematics, but not necessarily hypergraphs or combinatorial optimisation. The purpose is to explain standard mathematical machinery before it is used in the research papers. The results on clutters and blockers are classical; the discussion of supplier failure is an application and an interpretation, not a claim of novelty.

By the end of the note a reader should be able to construct a clutter from a collection of possible recipes; compute its blocker; explain why the blocker of the blocker is the original clutter; distinguish packing from covering and cardinality from probability of failure; and recognise the assumptions needed to use these objects in a production model. The end of the note contains exercises with worked solutions.

## 1. From graphs to clutters

A graph $G=(E,F)$ has a finite vertex set $E$ and edges $F$ joining pairs of vertices. A **hypergraph** allows its edges to be arbitrary subsets of $E$. Here we use a finite ground set $E$ and a family $\mathcal H\subseteq 2^E$ of subsets, where $2^E$ is the power set (the set of all subsets).

A **clutter** $\mathcal C$ is a hypergraph in which no distinct member properly contains another. Equivalently it is an antichain under inclusion. We allow the degenerate clutters $\varnothing$ (no edges) and $\{\varnothing\}$ (one empty edge); they are different objects.

For a family $\mathcal H$, write

$$
\min\mathcal H=\{A\in\mathcal H: \nexists B\in\mathcal H\text{ with }B\subsetneq A\}.
$$

This is its inclusion-minimal subfamily. Inclusion-minimal does not mean smallest cardinality. For example,

$$
\mathcal H=\{\{a,b\},\{b,c\},\{a,b,c\},\{d,e,f\}\}
$$

has clutter $\min\mathcal H=\{\{a,b\},\{b,c\},\{d,e,f\}\}$. The size-three member is retained because it contains neither of the other two recipes. The member $\{a,b,c\}$ is discarded because its presence adds nothing when success is preserved by adding resources.

### Why a clutter rather than a graph?

Suppose a process requires both $a$ and $b$, or can instead run on $c$ alone. Its minimal feasible supplier sets are $\{a,b\}$ and $\{c\}$. The fact that each supplier has a link to the producer does not tell us which of these inputs must be used together. Replacing the recipes by their union $\{a,b,c\}$ erases both complementarity and substitution.

For a fixed output target $\tau$ and fixed supplier capacities $\bar u$, let $S$ denote the set of available suppliers. A monotone technology gives a success predicate $v(S)\in\{0,1\}$, where $v(S)=1$ means that the target can be reached using the available resources. Monotonicity means an available resource may be left unused: if $S\subseteq T$ and $v(S)=1$, then $v(T)=1$.

This can model static capacity feasibility. It does not say that a firm will choose a particular recipe or that substitute suppliers are instantly available after a shock. Those extra assumptions belong to the production model.

## 2. Upward-closed families and monotone Boolean functions

For $\mathcal C\subseteq 2^E$ define its upward closure

$$
\uparrow\mathcal C=\{S\subseteq E:\exists A\in\mathcal C,\ A\subseteq S\}.
$$

A family $\mathcal V$ is upward closed if $S\in\mathcal V$ and $S\subseteq T$ imply $T\in\mathcal V$.

**Theorem 1 (minimal generators).** Every upward-closed family on a finite ground set has a unique clutter of inclusion-minimal members. Conversely, the upward closure of any clutter has exactly that clutter as its minimal members.

**Proof.** For each $S\in\mathcal V$, repeatedly remove elements from $S$ as long as the resulting set belongs to $\mathcal V$. Finiteness forces termination at some inclusion-minimal $A\subseteq S$. This proves $\mathcal V\subseteq\uparrow\min\mathcal V$; the reverse inclusion follows from upward closure. In the other direction, every element of $\uparrow\mathcal C$ contains a member of $\mathcal C$. A member of $\mathcal C$ cannot contain another distinct member, and so is minimal in that closure. Uniqueness follows. $\square$

Our production predicate is exactly

$$
v(S)=1\iff S\in\uparrow\mathcal C.
$$

In Boolean notation, with $z_i=1$ if supplier $i$ is available,

$$
v(z)=\bigvee_{A\in\mathcal C}\ \bigwedge_{i\in A}z_i.
$$

This is a monotone disjunctive normal form (DNF). The conjunction is a requirement that *all* inputs of a recipe are available; the disjunction says that *any* recipe suffices. Removing nonminimal conjunctions is justified by Theorem 1.

**Worked example.** With $E=\{a,b,c\}$ and $\mathcal C=\{\{a,b\},\{b,c\}\}$,

$$
v=(z_a\land z_b)\lor(z_b\land z_c)
=z_b\land(z_a\lor z_c).
$$

Here $b$ is essential and $a,c$ are alternatives, although all three suppliers may appear in a realised flow table.

## 3. Blockers: minimal hitting sets

A set $D\subseteq E$ **hits** (or intersects) a family $\mathcal C$ if $D\cap A\ne\varnothing$ for every $A\in\mathcal C$. A hitting set is also called a transversal. The **blocker** is the clutter of inclusion-minimal hitting sets:

$$
b(\mathcal C)=
\min\{D\subseteq E: D\cap A\ne\varnothing\ 
\text{for all }A\in\mathcal C\}.
$$

The word minimal is important. If one supplier's loss disables every feasible recipe, any bigger failure set containing it is also disabling but adds no new minimal failure mechanism. The blocker records precisely the irreducible ways of making the target impossible.

If $D$ is the set of failed suppliers then $E\setminus D$ is the survivor set. The following observations are equivalent:

- No recipe is contained in $E\setminus D$.
- Every recipe intersects $D$.
- Some member of $b(\mathcal C)$ is contained in $D$.

The last equivalence uses finiteness: any hitting set contains a minimal hitting set.

### Computing a blocker by hand

Continue with $\mathcal C=\{\{a,b\},\{b,c\}\}$. A hitting set either contains $b$ (already sufficient), or must hit the first recipe with $a$ and the second with $c$. Hence

$$
b(\mathcal C)=\{\{b\},\{a,c\}\}.
$$

If we add a disjoint alternative recipe $\{d,e\}$, all hitting sets must also hit that recipe. The minimal ones are

$$
\{b,d\},\quad\{b,e\},\quad\{a,c,d\},\quad\{a,c,e\}.
$$

This illustrates the difference between overlapping and independent alternatives: adding an alternative within a component can leave a common essential supplier; adding a disjoint alternative can raise minimum failure size.

### The blocker involution (blocker duality)

**Theorem 2 (classical).** On any finite ground set, for every clutter $\mathcal C$,

$$
b(b(\mathcal C))=\mathcal C.
$$

**Proof.** Let $S\subseteq E$. If $S$ contains a recipe $A$, it intersects every blocker $D$, since $A$ intersects every hitting set. Conversely, if $S$ contains no recipe then $E\setminus S$ hits every recipe. Hence it contains some minimal hitting set $D\in b(\mathcal C)$, which is disjoint from $S$. Thus hitting every blocker is equivalent to containing a recipe:

$$
\{S:S\cap D\ne\varnothing\quad\forall D\in b(\mathcal C)\}
=\uparrow\mathcal C.
$$

Take minimal members and apply Theorem 1. $\square$

The argument also works for the degenerate cases: $b(\varnothing)=\{\varnothing\}$ since all sets hit the empty family vacuously; $b(\{\varnothing\})=\varnothing$ since nothing intersects an empty edge.

### Two equivalent descriptions of success

The involution gives a conjunctive normal form (CNF):

$$
v(z)=\bigwedge_{D\in b(\mathcal C)}
\ \bigvee_{i\in D}z_i.
$$

Every blocker must contain at least one available supplier. With the example, the two clauses are $z_b$ and $(z_a\lor z_c)$, agreeing with the earlier expression.

The clutter is the minimal-success representation; its blocker is the minimal-failure representation. They encode the same monotone Boolean predicate, but can differ enormously in size. A production algorithm that enumerates recipes can thus have a very different cost from an algorithm that enumerates failure sets. The blocker involution proves equivalence, not efficient enumeration.

## 4. Standard examples and the meaning of redundancy

Let $E$ have $n$ suppliers. Three instructive examples follow.

| Availability rule | Minimal recipes | Minimal failure sets |
|---|---|---|
| AND: every supplier is required | $\{E\}$ | All singleton sets |
| OR: any supplier suffices | All singleton sets | $\{E\}$ |
| At least $k$ of $n$ | All $k$-subsets | All $(n-k+1)$-subsets |

For the threshold example, a set of failed suppliers hits every $k$-subset exactly when fewer than $k$ suppliers remain. Minimal failure therefore occurs at size $n-k+1$. In particular, the cardinality of the blocker itself can be $\binom{n}{k-1}$.

Notice that all three examples can involve the same $n$ suppliers. A supplier count is not a measure of substitution unless the underlying rule is known.

## 5. Edmonds–Fulkerson bottleneck duality

We now meet a classical theorem that is particularly relevant when the quality of a resource, not just its availability, matters.

Let $\mathcal C$ be a nonempty clutter of nonempty sets. Let $w_i\in\mathbb R$ be the quality or capacity score of resource $i$. Define the bottleneck score of the best recipe by

$$
B(w)=\max_{A\in\mathcal C}\min_{i\in A}w_i.
$$

If a recipe needs all its inputs, its limiting score is its weakest input. Choosing among alternative recipes maximises that minimum.

**Theorem 3 (Edmonds–Fulkerson bottleneck duality).** For a nondegenerate clutter,

$$
\max_{A\in\mathcal C}\min_{i\in A}w_i=
\min_{D\in b(\mathcal C)}\max_{i\in D}w_i.
\tag{1}
$$

**Proof.** For any real threshold $t$, let $S_t=\{i:w_i\geq t\}$. The left side is at least $t$ if and only if $S_t$ contains a recipe. By Theorem 2 this holds if and only if $S_t$ intersects every blocker, which is equivalent to the right side being at least $t$. Since both finite real expressions have the same upper-threshold tests for all $t$, they are equal. $\square$

**Worked example.** Use recipes $ab,bc$ (where $ab$ abbreviates $\{a,b\}$) with scores $w_a=4,w_b=2,w_c=5$. The best bottleneck is $\max(\min(4,2),\min(2,5))=2$. The blocker side is $\min(2,\max(4,5))=2$. If $w_b$ improves to six, the value becomes five on either side.

Why this matters: sometimes it is easier to identify the limiting failure combinations than to enumerate all viable recipes. Equation (1) gives an exact alternative computation *for this bottleneck objective*. It does not imply that arbitrary production output, costs or adaptation times equal a bottleneck score.

## 6. Deletion, contraction and minors

Suppose supplier $i\in E$ is no longer an uncertain variable. We distinguish two operations, using the standard clutter terminology:

$$
\begin{aligned}
\mathcal C\setminus i&=\{A\in\mathcal C:i\notin A\},\\
\mathcal C/i&=\min\{A\setminus\{i\}:A\in\mathcal C\}.
\end{aligned}
$$

The new ground set in each case is $E\setminus\{i\}$.

- **Deletion** fixes supplier $i$ unavailable: discard recipes requiring it.
- **Contraction** fixes supplier $i$ available: remove that requirement from every recipe, and minimise the resulting family.

A sequence of deletions and contractions gives a minor. Operationally, one can restrict several resources to unavailable or always available and inspect the smaller problem. The availability interpretation depends on the original monotone binary predicate; contracting a supplier is not the same as creating free physical resources.

**Example.** For $\mathcal C=\{ab,bc\}$, deleting $b$ leaves no viable recipe. Contracting $b$ yields the two singleton recipes $\{\{a\},\{c\}\}$. Deleting $a$ leaves $bc$; contracting $a$ leaves the singleton $b$, because $bc$ is no longer minimal.

**Theorem 4 (minor duality).**

$$
b(\mathcal C\setminus i)=b(\mathcal C)/i,
\qquad b(\mathcal C/i)=b(\mathcal C)\setminus i.
$$

**Proof.** In the Boolean descriptions, setting $z_i=0$ deletes recipe conjunctions containing $i$. In the CNF, setting $z_i=0$ simply removes $i$ from each blocker clause; inclusion-nonminimal clauses are redundant. Its minimal clause family is therefore $b(\mathcal C)/i$. Setting $z_i=1$ removes clauses containing $i$ and contracts the recipe family. The uniqueness of minimal generators, or equivalently Theorem 2, gives both identities. This proof also treats empty clauses and empty families using the usual Boolean conventions. $\square$

This duality is useful when studying the effect of an intervention on failure structure without recomputing the entire original model.

## 7. Covering, packing, and the odd-cycle obstruction

In this section restrict to nonempty clutters with nonempty edges. The **covering number**

$$
\tau(\mathcal C)=\min_{D\in b(\mathcal C)}|D|
$$

is the smallest number of supplier failures that can make all recipes unavailable. The system survives every set of at most $\tau(\mathcal C)-1$ failures at the specified target. This is a worst-case *cardinality* guarantee, not a probability or a claim about recovery time.

The **packing number** $\nu(\mathcal C)$ is the maximum number of pairwise disjoint recipes. It measures how many mutually resource-disjoint alternatives can be exhibited; it does not directly count viable recipes.

**Lemma 5 (weak packing-covering inequality).** $\nu(\mathcal C)\leq\tau(\mathcal C)$.

**Proof.** A hitting set meets each member of a pairwise disjoint collection in a different resource. Its size is therefore at least the collection's size. Take the maximum packing and minimum cover. $\square$

For $\mathcal C=\{ab,bc\}$, $\tau=\nu=1$. Adding $de$ gives $\tau=\nu=2$. But equality need not hold.

### From sets to linear programming

Let $M$ be the incidence matrix with one row for every recipe and one column for every supplier:

$$
M_{A,i}=\begin{cases}1&i\in A,\\0&i\notin A.\end{cases}
$$

If failure of supplier $i$ has a nonnegative additive cost $c_i$, the minimum-cost hitting set is the integer covering problem

$$
\min\{c^\mathsf T z:Mz\geq\mathbf1,\ z\in\{0,1\}^{E}\}.
$$

Here $z$ describes **failed**, not available, suppliers. A feasible vector chooses at least one resource from each recipe. Removing redundant failed resources from a feasible set preserves feasibility, so a minimum can be attained at a blocker.

Relaxing integrality gives the linear programme

$$
\min\{c^\mathsf T z:Mz\geq\mathbf1,\ z\geq0\}.
$$

Its dual is

$$
\max\{\mathbf1^\mathsf T y:M^\mathsf T y\leq c,\ y\geq0\}.
$$

One can view $y_A$ as a fractional amount of recipe $A$, packed subject to the resource bounds $c_i$. These are dual optimisation variables; a failure cost need not be a physical resource quantity. For any feasible pair,

$$
\mathbf1^\mathsf T y\leq y^\mathsf T Mz\leq c^\mathsf T z.
$$

This proves weak LP duality directly. The standard strong duality theorem of linear programming gives equality of the optimal fractional objectives in this feasible, bounded setting. In the unit-cost case we have

$$
\nu\leq\nu^*=\tau^*\leq\tau,
$$

where stars denote fractional optima.

### A triangle: the first gap worth remembering

Take $\mathcal C=\{ab,bc,ca\}$, the edges of a triangle. Any two recipes share an input, so $\nu=1$. Any one failed supplier leaves the opposite edge viable, whereas any two failures hit all edges: $\tau=2$. Fractional covering chooses $z=(1/2,1/2,1/2)$; fractional packing chooses $y=(1/2,1/2,1/2)$. Equal primal and dual values show both are optimal, giving

$$
1=\nu<\nu^*=\tau^*=\frac32<\tau=2.
$$

This is the smallest graph example of the distinction. It explains why an odd cycle can matter even when the local appearance of inputs seems homogeneous. Do not round a fractional bound into a claimed exact integer cut or packing unless there is a theorem justifying it.

### A classical equality theorem

**Theorem 6 (Kőnig's theorem).** For the edge clutter of a finite bipartite graph, the size of a maximum matching equals the size of a minimum vertex cover, i.e. $\nu=\tau$.

**Proof sketch with the constructive argument.** Let the bipartition be $L,R$ and $M_0$ a maximum matching. Starting at unmatched vertices of $L$, follow alternating paths along unmatched edges from $L$ to $R$ and matched edges from $R$ to $L$. Let $Z$ be all reached vertices, including the starting vertices. No unmatched vertex of $R$ is reached, since that would give an augmenting path and contradict maximal cardinality of $M_0$. Then $(L\setminus Z)\cup(R\cap Z)$ is a vertex cover: an uncovered edge would join reached $L$ to unreached $R$, which is impossible for an unmatched edge by exploration and for a matched edge because a reached matched vertex of $L$ is reached from its partner. Each matched edge contributes exactly one vertex to the cover (its endpoints are either both reached or both unreached); no unmatched vertex contributes. Hence the cover has size $|M_0|$, and Lemma 5 proves optimality. $\square$

The theorem uses bipartiteness. There is no such equality for arbitrary graph or hypergraph clutters. In later papers, results such as integrality, total dual integrality and min-max theorems will be introduced with the precise hypotheses under which they can be used.

## 8. Reliability is a different quantity

If each supplier independently survives with probability $p_i$, threshold reliability is

$$
R(\mathcal C;p)=
\Pr\left(\bigcup_{A\in\mathcal C}\{A\subseteq S\}\right).
$$

Here $S$ is the random survivor set. This is the probability of meeting a fixed production target, not expected production quantity. For $\mathcal C=\{ab,bc\}$,

$$
R=p_b(p_a+p_c-p_ap_c).
$$

The two recipe events overlap. Simply adding their probabilities double counts the event that all three survive. Inclusion-exclusion gives the general independent-survival expression

$$
R=\sum_{\varnothing\ne\mathcal J\subseteq\mathcal C}
(-1)^{|\mathcal J|+1}\prod_{i\in\bigcup_{A\in\mathcal J}A}p_i.
$$

If all suppliers survive with common probability $p$ and the predicate requires at least $k$ of $n$, this reduces to a binomial tail,

$$
R=\sum_{j=k}^n\binom{n}{j}p^j(1-p)^{n-j}.
$$

For correlated failures one must instead specify a joint law, and the products need not be valid. The same clutter with different probability laws can yield very different risk. Neither the covering number, packing number, nor reliability alone describes production capacity at all possible output targets.

## 9. Connecting the mathematics to production

Let $\mathcal C$ be a nondegenerate clutter of supplier sets. The Boolean predicate can be realised by a numerical monotone production map with unit capacities. Two constructions illustrate what is retained and what is lost:

$$
g(x)=\max_{A\in\mathcal C}\min_{i\in A}x_i,
\qquad
f(x)=\min_{D\in b(\mathcal C)}\sum_{i\in D}x_i.
$$

At $x=\mathbf1_S$ (the indicator of available suppliers), $g(x)\geq1$ if and only if $S$ contains a recipe. Also $f(x)\geq1$ if and only if $S$ hits every blocker, which is equivalent by Theorem 2.

The second function is a minimum of nonnegative linear forms, and thus monotone, concave and positively homogeneous. The first is monotone and positively homogeneous but need not be concave: with OR recipes $\{a\},\{b\}$ it is $\max(x_a,x_b)$. These functions agree at the binary viability threshold but need not agree as numerical production functions away from it. Indeed $f(\mathbf1)=\tau(\mathcal C)$ while $g(\mathbf1)=1$.

This example matters for the research programme: a clutter supplies an exact mathematical representation for a *specified* monotone viability question, yet does not by itself recover the whole production function. To study attainable output levels or different quantities of inputs one may require a nested family of clutters indexed by target and capacities, or an enriched representation of feasible transformations. The construction is an elementary consequence of the standard blocker results, not a proposed universal economic law.

For the motivating counterexamples, see [NR-004](../../negative-results/NR-004-production-flexibility/README.md) and [FND-001](../../foundations/FND-001-identifiability/README.md). Their observation-fibre question is whether available data actually reveal any of these viable alternatives.

## 10. Exercises

Try these before reading the solutions.

1. (Minimal does not mean minimum.) Reduce $\{a,ab,bc,bcd,def\}$ to a clutter. Compute its blocker.
2. (Duality.) For $\mathcal C=\{ab,cd\}$, list $b(\mathcal C)$ and $b(b(\mathcal C))$. Which suppliers are individually essential?
3. (Minors.) For $\mathcal C=\{ab,bc,de\}$, compute deletion and contraction of $b$. Check the first blocker-minor identity.
4. (Bottleneck score.) For the same family $ab,bc,de$, take scores $(4,2,5,3,6)$ in alphabetical order. Compute both sides of (1).
5. (Packing and covering.) Determine $\nu$ and $\tau$ for the edge clutter of a five-cycle. Exhibit matching fractional packing and covering values.
6. (Failure probability.) For $\mathcal C=\{ab,bc,de\}$ with independent common survival probability $p$, give an exact expression for reliability. At $p=1/2$, compare to the two-recipe family $\{ab,bc\}$.
7. (Representation.) For $\mathcal C=\{ab,bc\}$, write $f$ and $g$ from Section 9 explicitly. Show that they give identical threshold feasibility at binary inputs but can give different output at a chosen nonbinary capacity vector.
8. (Limits of observation.) Suppose the only observed fact is that all five suppliers are active and the target can be met. Give two possible clutters with different minimum failure sizes. What observation would help distinguish them?

### Worked solutions

1. The clutter is $\{a,bc,def\}$ (the edges $ab,bcd$ properly contain other edges). Every blocker contains $a$, one of $b,c$ and one of $d,e,f$, and no other elements. Its six members are $abd,abe,abf,acd,ace,acf$. Note that $a$ and $def$ are both minimal despite different sizes.
2. $b(\mathcal C)=\{ac,ad,bc,bd\}$. To hit all four, it suffices to take $ab$ or $cd$; any hitting set must contain one of these. Thus $b(b(\mathcal C))=\{ab,cd\}$. No single supplier is indispensable because a disjoint recipe exists.
3. $\mathcal C\setminus b=\{de\}$, so its blocker is $\{d,e\}$ as two singleton edges. $\mathcal C/b=\{a,c,de\}$, i.e. two singletons and one two-element edge. The original blocker is $\{bd,be,acd,ace\}$; contraction of $b$ first yields $d,e,acd,ace$ and minimisation gives only $d,e$, as required.
4. Best recipe score is $\max(2,2,3)=3$. The blocker maxima for $bd,be,acd,ace$ are respectively $3,6,5,6$; their minimum is three.
5. A maximum matching has two edges, since three disjoint edges would require six vertices. A cover needs at least three vertices: two vertices cover at most four distinct edges; three alternating choices around the cycle can cover all five. Thus $\nu=2,\tau=3$. Assigning $1/2$ to all edges in the packing LP or to all vertices in the covering LP gives feasible equal objectives $5/2$ and therefore optimal fractional values.
6. The first two recipes together have probability $p(2p-p^2)=2p^2-p^3$. The third, disjoint, has probability $p^2$ and is independent of the first event. Hence $R=1-(1-2p^2+p^3)(1-p^2)$. At $p=1/2$ it equals $17/32$, versus $3/8=12/32$ for the first two recipes alone.
7. $g(x)=\min(x_b,\max(x_a,x_c))$, while $f(x)=\min(x_b,x_a+x_c)$. The identity for $g$ is elementary max-min distributivity. For $x=(1/2,1,1/2)$, $g=1/2$ but $f=1$. On the binary cube both reach threshold one exactly when $b$ survives and at least one of $a,c$ survives.
8. Full complementarity $\mathcal C=\{E\}$ gives $\tau=1$; singleton alternatives give $\tau=5$. Observe the outcome after removing one supplier while holding the other capacities fixed: the first fails, the second succeeds. The experiment tests counterfactual feasibility, not simply which link was previously observed.

## Further reading

- Edmonds, J., and Fulkerson, D. R. (1970). *Bottleneck Extrema*. Journal of Combinatorial Theory 8(3), 299–306. [DOI](https://doi.org/10.1016/S0021-9800(70)80083-7). The original blocker and bottleneck duality formulation.
- Cornuéjols, G. (2001). *Combinatorial Optimization: Packing and Covering*. CBMS-NSF Regional Conference Series in Applied Mathematics 74, SIAM. [DOI](https://doi.org/10.1137/1.9780898717105). Chapter 1 is an excellent next step for clutters, minors and packing/covering; later chapters develop the polyhedral and min-max results.
- For the standard LP and matching concepts, any introductory text in combinatorial optimisation that develops linear programming duality, matching, and vertex covering is appropriate. The proofs and examples here are meant to make the precise ingredients needed by this research programme accessible without such a text immediately to hand.

The research-specific terms and examples are introduced for this programme. Classical results are attributed above. This is background material, separate from research-priority claims. Run `python3 check.py` for small exact examples, including all clutters on three elements. Compile the accompanying source with two runs of `xelatex CN-001.tex`.

Prepared with ChatGPT for review; teaching-note working draft.
