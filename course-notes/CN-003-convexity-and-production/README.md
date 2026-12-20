# Convexity, linear programming and production possibilities

Kelly J. Rose · CN-003 · Working teaching note · 19 December 2026

## How much can the plant produce?

A plant has three units of labour and three units of material. One recipe uses two units of labour and one of material. A second uses one of labour and two of material. Each produces three units of finished goods. Run each once and you get six. How would you convince someone that seven is impossible?

Count the inputs together. Each recipe uses three units in total and produces three. The plant has six units to spend. That settles it, provided these are the only recipes and they scale linearly.

There is a catch that matters throughout this programme. If we only **observed** those two recipes, we have proved that the plant can make at least six. We have no assurance another recipe could not produce seven. Keep that distinction in mind when reading [NR-004](../../negative-results/NR-004-production-flexibility/README.md) and [R-005](../../results/R-005-production-clutter-geometry/README.md).

This note assumes finite-dimensional vectors, dot products and elementary inequalities. Sections 1–3 explain the geometry. Sections 4–6 give the optimisation argument. Sections 7–8 connect it to the research.

## 1. Convex combinations and cones

Write $x\le z$ when every coordinate of $x$ is at most the corresponding coordinate of $z$. A convex set contains $s x+(1-s)y$ whenever it contains $x,y$ and $0\le s\le1$. A convex cone contains every nonnegative linear combination of its elements.

Half of each recipe consumes $(1.5,1.5)$ and produces three. One of each consumes $(3,3)$ and produces six. The first plan mixes two activities with weights summing to one. The second adds them. A convex set permits the first operation. A convex cone permits both.

For a production function $f$, the feasible input-output pairs are $(x,r)$ with $x\ge0$ and $0\le r\le f(x)$. Free disposal allows more input or less output. Concavity makes this set convex. Constant returns to scale, $f(sx)=s f(x)$ for $s\ge0$, makes it closed under scaling.

## 2. Why concavity permits addition

Concavity means

$$
f(sx+(1-s)y)\ge s f(x)+(1-s)f(y).
$$

Apply this at $s=1/2$ and multiply by two. With constant returns the left side becomes $f(x+y)$. Thus production is superadditive. Conversely superadditivity applied to $sx$ and $(1-s)y$ gives concavity under constant returns. Neither argument requires differentiability.

Why insist on the scaling assumption? The function $f(x)=\min(x,1)$ is concave and monotone on the nonnegative line, yet doubling the input from one to two leaves output unchanged. A fixed machine may be the reason. Applying the addition rule to this example would count the machine twice.

## 3. Supporting prices

A supporting linear upper bound at $x$ is a vector $q$ such that $f(z)\le q\cdot z$ everywhere and equality holds at $x$. Imagine an observed bundle $x$ producing $y>0$ at minimum cost with prices $p>0$. Assume all nonnegative bundles are available to the cost minimiser and production has constant returns.

For any $z$ producing positive output, the scaled bundle $yz/f(z)$ produces $y$. Its cost must be at least $p\cdot x$. Rearranging gives

$$
f(z)\le \frac{y}{p\cdot x}p\cdot z.
$$

For zero output the inequality holds directly. The normalisation converts dollars into units of output. A purchase record alone provides no such guarantee.

For example, take $x=(3,3)$, $y=6$ and $p=(2,2)$. The normalised vector is $(1,1)$. Under the cost assumption, a hidden recipe producing seven at $(3,3)$ would contradict the observation since we could scale it down and pay less.

## 4. The primal programme

Collect the recipe inputs in the columns of a matrix $A$ and outputs in a vector $b$. The available input vector is $z$. The decision variable $\lambda_j$ says how many times to run recipe $j$, allowing fractions. In the opening example the constraints are

$$
2\lambda_1+\lambda_2\le3,\qquad
\lambda_1+2\lambda_2\le3,\qquad \lambda_1,\lambda_2\ge0.
$$

Maximise $3\lambda_1+3\lambda_2$. The intersection of the first two boundary lines gives $(1,1)$. The two nonzero axis vertices give only 4.5 units each. With three labour units and no material, both activity levels must vanish. This is why the total input count alone cannot describe all capacity shocks.

In general the packing value is

$$
L(z)=\max_{\lambda\ge0,\ A\lambda\le z} b^\top\lambda.
$$

Assume finitely many nonzero nonnegative columns and finite nonnegative $b,z$. The zero plan is feasible. Each variable is bounded by some $z_i/A_{ij}$ with $A_{ij}>0$. The feasible polytope is compact, so the maximum exists.

## 5. The dual programme

Give each unit of input $i$ a nonnegative weight $w_i$. Require that every recipe consumes at least its output in weighted inputs. In symbols, $A^\top w\ge b$. The cheapest such certificate solves

$$
\min_{w\ge0,\ A^\top w\ge b} w^\top z.
$$

**Weak duality.** Every feasible plan and certificate satisfy

$$
b^\top\lambda\le w^\top A\lambda\le w^\top z.
$$

The first inequality uses nonnegative activity levels and the second uses nonnegative weights. One matching pair proves optimality of both. In our example $\lambda=(1,1)$ and $w=(1,1)$ each give six. At $(3,0)$ use $w=(0,3)$ to certify zero.

**Strong duality.** For a finite linear programme with a feasible, finite optimum, the dual attains the same value. Here is a proof for this packing form using the separating hyperplane theorem and the standard fact that a finitely generated cone is closed.

Form the cone of points $(A\lambda+s,b^\top\lambda-r)$ with $\lambda,s,r\ge0$. It is generated by the activity columns with outputs, the positive input axes and the negative output axis. For $h>L(z)$ the point $(z,h)$ lies outside. Strict separation from a closed convex cone gives a functional $(w,-a)$ nonnegative on the cone and negative at $(z,h)$. The axes imply $w\ge0$ and $a\ge0$. Since $w^\top z-ah<0$, we have $a>0$. The activity generators imply $A^\top(w/a)\ge b$. Thus a feasible certificate has cost below every proposed $h>L(z)$, with the certificate allowed to depend on $h$.

Weak duality gives equality of the infimum and maximum. To see attainment, cap each weight at the largest ratio $b_j/A_{ij}$ over positive entries in its row, taking zero for an unused row. A changed coordinate alone still covers each column it touches. This preserves feasibility and never raises cost. The resulting closed bounded feasible set contains a minimiser.

## 6. Reading the gap

Subtracting plan output from certificate cost gives

$$
w^\top(z-A\lambda)+(A^\top w-b)^\top\lambda.
$$

Both terms are nonnegative. At equality every input with positive weight is exhausted and every active recipe is covered exactly. This is complementary slackness. The reverse implications can fail. A scarce input can have zero weight when another constraint already enforces the same bound.

As a function of capacities, the dual represents $L$ as the minimum of linear functions. For any two capacities and a mixing weight, each linear function at the mixture is at least the mixture of the two minima. Taking the minimum proves concavity. One optimal weight vector supports $L$ at that capacity. The optimal vector may change as capacities change.

## 7. From pairs to production clutters

Suppose each of the pairs AB, AC and BC can produce 100 using one unit of each named supplier. With unit capacities the three half-scale activities give 150. Weights $(50,50,50)$ cover every pair and total 150. If only whole batches are allowed, at most one pair can run. The fractional optimum and the integer optimum differ.

If these are merely known successes, 150 is the least full output forced by the model. A claim that the full set fails at 150 contradicts the packing. A claim that it fails at 151 is compatible with these successes because the recipe technology itself fits. Adding a priced observation introduces further inequalities. See R-005 for the joint test and [CN-001](../CN-001-clutters-and-blockers/README.md) for blockers.

## 8. A different polytope for flow tables

In [NR-002](../../negative-results/NR-002-dimensional-collapse/README.md) the variables are entries of a nonnegative table with prescribed row and column totals. These linear equalities and inequalities define a transportation polytope. With two rows and two columns, all margins equal to one, the whole polytope consists of

$$
\begin{pmatrix} s & 1-s \\ 1-s & s \end{pmatrix},\qquad 0\le s\le1.
$$

The endpoints route each row deterministically. The midpoint splits each row equally. Identical margins allow these very different arrangements. A flow table describes recorded exchanges. Specifying how alternative activities consume inputs requires extra modelling assumptions.

## Exercises

1. At capacity $(4,2)$ find matching primal and dual certificates for the opening recipes.
2. With three unit suppliers and the pair recipes, take prices $(1,1,2)$ and observed full output 150. Which recipe contradicts cost minimisation?
3. Show that replacing strict failure by a weak upper bound changes the verdict at 150.
4. In the transportation example decide when the matrix loses rank. What is its rank then?
5. Find two distinct supporting weights at $(4,2)$ for the opening technology. What does this say about uniqueness of shadow prices?

## Worked solutions

1. Run the first recipe twice. Both resources are exhausted and output is six. Weights $(1,1)$ certify six.
2. The normalised weights are $(37.5,37.5,75)$. AB uses only 75 in weighted inputs for output 100. Running it at scale 1.5 costs three, below the observed four.
3. The least compatible output is exactly 150, so an upper bound of 150 holds for the recipe technology. Failure to reach 150 requires strictly less.
4. The determinant is $2s-1$. At half the two rows coincide and are nonzero, giving rank one.
5. Both $(1,1)$ and $(0,3)$ cover the recipes and cost six at $(4,2)$. Their convex combinations do too. The output value is unique even when its supporting prices are not.

## Further reading and verification

For linear programming and separation see Alexander Schrijver, *Theory of Linear and Integer Programming*, Wiley, 1986. For fractional coalition activities see L. S. Shapley and M. Shubik, [On Market Games](https://doi.org/10.1016/0022-0531(69)90008-8), 1969, §4. Run **python3 check.py** for exact small examples. These are teaching calculations using classical results.
