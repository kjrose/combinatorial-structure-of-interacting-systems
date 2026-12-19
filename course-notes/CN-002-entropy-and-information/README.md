# Probability, entropy, relative entropy and mutual information

Course notes CN-002 · Mathematical background for the Combinatorial Structure of Interacting Systems programme · 19 December 2026

## Introduction

What exactly is being measured when we say that an economy, an ecological network or a sequence of observations contains information?

It helps to start with a less ambitious question. If a unit of flow is sampled at random, how uncertain are its endpoints? How much better can its destination be predicted if its source is known? How different is the distribution of these endpoints from some specified reference distribution?

These are precise questions with precise mathematical answers. They also illustrate why entropy and mutual information are useful without automatically measuring flexibility, physical energy, welfare, or resilience.

These notes assume basic finite probability and elementary calculus. They develop the standard results needed for [NR-001](../../negative-results/NR-001-ami-and-cascade-loss/README.md), [NR-002](../../negative-results/NR-002-dimensional-collapse/README.md), [NR-003](../../negative-results/NR-003-classification-dependence/README.md), [R-001](../../results/R-001-information-and-log-growth/README.md), [R-002](../../results/R-002-correlation-free-energy/README.md), and [R-003](../../results/R-003-production-clutter-resilience/README.md). These are classical foundations, not research-priority claims. Throughout, all random variables have finite alphabets and logarithms are natural unless otherwise specified. Results for densities and differential entropy require additional care and are outside the scope of this note.

## 1. Probability and the experiment behind the numbers

A probability mass function $p$ on a finite set $E$ satisfies $p_i\ge0$ and $\sum_i p_i=1$. The support $\operatorname{supp}p$ is the set of indices with positive probability. A random variable is a function of the underlying experiment; its distribution is the induced probability on its values.

For random variables $X,Y$, write $p_{xy}=\Pr(X=x,Y=y)$, $r_x=\sum_y p_{xy}$ and $c_y=\sum_x p_{xy}$. The conditional law is $p(y\mid x)=p_{xy}/r_x$ when $r_x>0$. Conditional distributions on zero-probability events may be left unspecified, because they contribute nothing to the expectations used here.

Independence means $p_{xy}=r_xc_y$ for all $x,y$; conditional independence of $X,Y$ given $Z$ means that the conditional joint law factors for every $z$ with positive probability. Expectations are weighted sums, for example $\mathbb E_p f=\sum_i p_if(i)$.

**The flow experiment.** Let $F_{ij}\ge0$ represent observed flows from labelled source $i$ to labelled destination $j$. Let $T=\sum_{ij}F_{ij}>0$ be the total throughput of this table. Sampling a unit of that flow gives

$$
p_{ij}=F_{ij}/T,\qquad
r_i=\sum_jp_{ij},\qquad c_j=\sum_ip_{ij}.
$$

This is a probability distribution on endpoint pairs, not a distribution on unobserved possible transactions. Multiplying the whole table by a positive constant does not change it. Changing which flows are included, their weights, or the system boundary may change the probability experiment itself. A monetary unit drawn from a transaction table and a transaction drawn uniformly from a list are different experiments.

For a square table, equality of row and column margins allows a stationary Markov interpretation if we choose the forward kernel $Q_{ij}=p_{ij}/r_i$ on the positive-margin states. That is an additional model; a general flow matrix need not describe transitions of a single particle or agent through time.

## 2. Shannon entropy: expected surprise

An outcome of probability $p_i>0$ has self-information $-\log p_i$. Independent occurrences have multiplicative probabilities, so their self-information adds. Shannon entropy averages this surprise:

$$
H(p)=-\sum_i p_i\log p_i,
$$

with $0\log0=0$. We write $H(X)$ for the entropy of the law of $X$. Using natural logs gives nats; dividing by $\log2$ converts to bits. Entropy is not the number of states itself: it depends on their probabilities.

For two outcomes with probabilities $t,1-t$ define

$$
h(t)=-t\log t-(1-t)\log(1-t).
$$

For $t=1/2$ we get $h(t)=\log2=0.693147$ nats, or one bit. For $t=3/4$, $h(t)=0.562335$ nats. If one outcome is certain the entropy is zero. The derivative $h'(t)=\log((1-t)/t)$ vanishes at $1/2$ and $h''(t)=-1/[t(1-t)]<0$ in the interior.

More generally, $-t\log t$ is concave (strictly so on positive $t$), hence entropy is concave on the simplex: for probability laws $p,q$ and $0\le\lambda\le1$,

$$
H(\lambda p+(1-\lambda)q)\ge\lambda H(p)+(1-\lambda)H(q).
$$

Uncertainty about which distribution generated an observation can increase uncertainty about the outcome itself. This is not evidence of a new production possibility.

**Joint and conditional entropy.** Define

$$
H(X,Y)=-\sum_{xy}p_{xy}\log p_{xy},\qquad
H(Y\mid X)=\sum_xr_xH(p(\cdot\mid x)).
$$

**Theorem 1 (entropy chain rule).** $H(X,Y)=H(X)+H(Y\mid X)$. More generally,

$$
H(X_1,\ldots,X_m)=\sum_{k=1}^m
H(X_k\mid X_1,\ldots,X_{k-1})
$$

with the first term unconditioned.

**Proof.** On the positive joint support, $\log p_{xy}=\log r_x+\log p(y\mid x)$. Multiply by $-p_{xy}$ and sum. Apply the two-variable identity repeatedly for the general case. $\square$

In particular independent variables have additive entropy. A deterministic label $U=f(X)$ has $H(U\mid X)=0$, so $H(X,U)=H(X)=H(U)+H(X\mid U)$. Classification never increases the entropy of the variable classified. Refinement can, precisely by the unresolved conditional entropy.

## 3. Relative entropy: departure from a reference law

Entropy needs one law; relative entropy (Kullback-Leibler divergence, or KL divergence) needs two laws on the same alphabet:

$$
D(p\Vert q)=\sum_{i:p_i>0}p_i\log\frac{p_i}{q_i}.
$$

It is infinite when some $p_i>0$ has $q_i=0$. When both probabilities vanish the term is omitted. The order matters: $D(p\Vert q)$ averages under $p$, not $q$. Never interchange the arguments without justification.

For example, $p=(3/4,1/4)$ and $q=(1/2,1/2)$ give

$$
D(p\Vert q)=\log2-h(3/4)=0.130812,
$$

whereas $D(q\Vert p)=\tfrac12\log(4/3)=0.143841$. If $q=(1,0)$ the first divergence is infinite. The reverse divergence $D(q\Vert p)=\log(4/3)$ is finite. Though often informally called a distance, KL is neither symmetric nor a metric. For instance $D((.1,.9)\Vert(.9,.1))=0.8\log9$ is greater than the sum of the two directed divergences through $(.5,.5)$ (about $0.879$).

**Theorem 2 (Gibbs inequality).** $D(p\Vert q)\ge0$, with equality if and only if $p=q$.

**Proof.** The case of infinite divergence is immediate. For finite divergence use $-\log t\ge1-t$ for $t>0$, with equality only at one:

$$
D(p\Vert q)\ge\sum_{i:p_i>0}p_i(1-q_i/p_i)
=1-\sum_{i:p_i>0}q_i\ge0.
$$

Equality implies $q_i=p_i$ on the support of $p$, and the remaining $q_i$ must be zero. The converse is immediate. $\square$

Consequences worth remembering are $0\le H(p)\le\log m$ on an alphabet of size $m$, with equality at the upper bound exactly for the uniform law and at the lower bound exactly for a point mass. Indeed, if $u_i=1/m$, then $D(p\Vert u)=\log m-H(p)$. This explains why entropy maximisation depends on what the admissible states are: changing the alphabet or the reference changes the comparison.

Define the cross-entropy $H(p,q)=-\sum_{i:p_i>0}p_i\log q_i$. Then

$$
H(p,q)=H(p)+D(p\Vert q).
$$

In logarithmic prediction this is exact, not a metaphor: if the truth is $p$ and the prediction is $q$, the expected log-loss penalty for predicting with $q$ rather than with the true law is $D(p\Vert q)$. No claim about the accuracy of a different loss function (for example squared error) follows automatically.

### The log-sum inequality and convexity

**Lemma 3 (log-sum inequality).** For nonnegative arrays $a_i,b_i$, put $a=\sum_i a_i>0$, $b=\sum_i b_i>0$. Then

$$
\sum_i a_i\log(a_i/b_i)\ge a\log(a/b).
$$

Equality holds exactly when $a_i/a=b_i/b$ for all $i$. If $a=0$ both sides are zero; if $b=0<a$ both are infinite. The probabilities in the proof are defined only in the positive-total case.

**Proof.** Subtract the right side, obtaining $a D((a_i/a)_i\Vert(b_i/b)_i)$. Apply Theorem 2. $\square$

This inequality explains why lumping several categories into one cannot increase their relative entropy. It also proves joint convexity: if $p_\lambda=\lambda p_1+(1-\lambda)p_2$ and $q_\lambda=\lambda q_1+(1-\lambda)q_2$, apply the log-sum inequality separately at each coordinate to the two weighted summands. Summing yields

$$
D(p_\lambda\Vert q_\lambda)\le
\lambda D(p_1\Vert q_1)+(1-\lambda)D(p_2\Vert q_2).
$$

Use the natural extended-value conventions and take $0<\lambda<1$; the endpoints are identities. In particular KL balls $\{p:D(p\Vert q)\le\rho\}$ are convex. A reverse ball with varying $q$ and fixed $p$ is convex too, but not generally the same set.

### The law of mixtures

Let $w_z$ be mixing probabilities and $p_z$ a family of laws on the same alphabet, with $\bar p=\sum_z w_zp_z$. For any reference $q$ positive on the support of $\bar p$,

$$
\boxed{\sum_z w_zD(p_z\Vert q)
=\sum_z w_zD(p_z\Vert\bar p)+D(\bar p\Vert q).}
$$

To prove it, split $\log(p_z/q)=\log(p_z/\bar p)+\log(\bar p/q)$, then use the mixture identity in the second sum. This separates heterogeneity within a population from the departure of its average from a reference. It will be useful when distinguishing structural change from the effects of combining sectors. It also identifies the mixture law as the unique minimiser of the weighted KL objective over all reference laws.

## 4. KL chain rules and coarse-graining

**Theorem 4 (relative entropy chain rule).** Let $p_{XY}$ and $q_{XY}$ be joint laws on a common finite alphabet, with $q_{XY}>0$ wherever $p_{XY}>0$. Then

$$
\boxed{D(p_{XY}\Vert q_{XY})
=D(p_X\Vert q_X)
+\sum_x p_X(x)D(p_{Y\mid x}\Vert q_{Y\mid x}).}
$$

**Proof.** On the positive support, $p_{xy}/q_{xy}=(p_X(x)/q_X(x))(p(y\mid x)/q(y\mid x))$. Take logs and sum with weights $p_{xy}$. $\square$

The formula holds also with infinite divergences if conditional laws on irrelevant zero-mass events are handled consistently; our finite-divergence statement avoids expressions involving undefined conditionals.

If $Z=f(X)$ records only the category of $X$, apply the chain rule to $(Z,X)$. Because $Z$ is deterministic given $X$, the joint divergence equals $D(p_X\Vert q_X)$. Thus

$$
D(p_X\Vert q_X)-D(p_Z\Vert q_Z)
=\sum_z p_Z(z)D(p_{X\mid z}\Vert q_{X\mid z})\ge0.
$$

The loss is the average discrepancy among the fine states concealed within each category. Equality holds precisely when the two conditional laws agree in every category of positive $p_Z$ mass. For full-support laws this is equivalent to the likelihood ratio $p_i/q_i$ being constant inside each category.

**Theorem 5 (data processing for KL).** A stochastic kernel $K(z\mid x)\ge0$, $\sum_z K(z\mid x)=1$, transforms a law by $(pK)(z)=\sum_x p(x)K(z\mid x)$. For the *same* kernel applied to both laws,

$$
D(pK\Vert qK)\le D(p\Vert q).
$$

**Proof.** In the finite-divergence case the joint laws $p(x)K(z\mid x)$ and $q(x)K(z\mid x)$ have divergence $D(p\Vert q)$, because the conditional kernel ratios cancel. Apply Theorem 4 in the opposite order, first exposing $Z$, then $X$. The remaining conditional divergence is nonnegative. If the original divergence is infinite the inequality is immediate. $\square$

A coarse-graining is a deterministic kernel. A noisy measurement is a random kernel. Comparing two distributions after applying different kernels to them is not an application of this theorem. In particular, changing the measurement system between two economies is not automatically a neutral operation.

## 5. Mutual information: how much does one endpoint tell us?

Define

$$
I(X;Y)=D(p_{XY}\Vert p_Xp_Y)
=\sum_{xy:p_{xy}>0}p_{xy}\log\frac{p_{xy}}{r_xc_y}.
$$

The denominator is always positive on the positive joint support. Mutual information compares the observed joint distribution with a specific reference: the independent coupling of its own margins. It is always finite in the finite setting.

Expanding the logarithm yields the equivalent forms

$$
\begin{aligned}
I(X;Y)&=H(X)+H(Y)-H(X,Y)\\
&=H(Y)-H(Y\mid X)=H(X)-H(X\mid Y)\\
&=\sum_x r_xD(p_{Y\mid x}\Vert p_Y).
\end{aligned}
$$

**Theorem 6.** $0\le I(X;Y)\le\min(H(X),H(Y))$. It is zero precisely when $X,Y$ are independent. Equality $I=H(Y)$ holds precisely when $Y$ is a deterministic function of $X$ almost surely.

**Proof.** Nonnegativity and the independence equality follow from Theorem 2. Conditional entropy is nonnegative, giving the bounds. The deterministic equality follows because an average of nonnegative conditional entropies is zero precisely when each positive-probability conditional law has a single possible outcome. $\square$

This also proves that on average learning $X$ cannot increase the uncertainty of $Y$. An individual conditional law can be more uncertain than the marginal; the inequality concerns the average.

The *pointwise* mutual information $\log[p_{xy}/(r_xc_y)]$ can be negative when a particular pair occurs less often than predicted by independence. It is its probability-weighted average that is nonnegative. Nor is the symmetry $I(X;Y)=I(Y;X)$ a statement that real flows are physically reversible.

### Worked two-sector flow table

Use the flow distribution

$$
P=\frac18\begin{pmatrix}3&1\\1&3\end{pmatrix}.
$$

Both margins are $(1/2,1/2)$. The destination matches the source with probability $3/4$ and differs with probability $1/4$. Consequently

$$
H(X)=H(Y)=\log2,\quad H(Y\mid X)=h(3/4),
$$

$$
H(X,Y)=\log2+h(3/4)=1.255482,
\quad I=\log2-h(3/4)=0.130812.
$$

The diagonal pointwise information is $\log(3/2)>0$; the off-diagonal pointwise information is $\log(1/2)<0$. Thus the same table can contain positive and negative local contributions. This is the two-sector table from which the independent-refinement example in NR-003 is built.

### Conditional mutual information

Define $I(X;Y\mid Z)=\sum_z p_Z(z)I(X;Y\mid Z=z)$. Applying the preceding formula in each conditional experiment gives

$$
I(X;Y\mid Z)=H(Y\mid Z)-H(Y\mid X,Z)\ge0.
$$

Its zero condition is conditional independence, not unconditional independence. The chain rule follows by adding and subtracting $H(X\mid Y)$:

$$
I(X;Y,Z)=I(X;Y)+I(X;Z\mid Y).
$$

A simple example makes the distinction memorable. Take independent fair bits $X,Y$ and set $Z=X\oplus Y$. Every pair is independent, hence has zero mutual information. However $I(X;Y\mid Z)=\log2$, because knowing $Z$ and one bit determines the other. Pairwise independence does not imply joint independence. A collection of pairwise information measures therefore need not identify higher-order constraints, an issue analogous to complements and joint feasibility in production systems.

### Mutual information data processing

**Theorem 7.** If $X\to Y\to Z$ is a Markov chain, meaning $X$ and $Z$ are conditionally independent given $Y$, then $I(X;Z)\le I(X;Y)$.

**Proof.** The mutual-information chain rule gives

$$
I(X;Y)+I(X;Z\mid Y)=I(X;Z)+I(X;Y\mid Z).
$$

The second term on the left is zero by the Markov condition, and the final term on the right is nonnegative. Equality holds if and only if $X$ and $Y$ are conditionally independent given $Z$. $\square$

For deterministic $Z=f(Y)$, equality means that $Y$ adds no information about $X$ once its category $Z$ is known. This is a precise sufficiency criterion for the specified prediction task, not sufficiency for all possible operational questions about the original system.

### Two-endpoint aggregation

Let $U=f(X), V=g(Y)$ be deterministic source and destination classifications. Applying the chain rule first to the source and then the destination gives the exact loss

$$
\boxed{I(X;Y)-I(U;V)=I(X;Y\mid U)+I(U;Y\mid V)\ge0.}
$$

To see this, $I(X,U;Y)=I(X;Y)$, since $U$ is determined by $X$. Expanding with $U$ first yields $I(X;Y)=I(U;Y)+I(X;Y\mid U)$. The analogous identity for $V$ gives the second term. Equality requires both conditional mutual informations to vanish.

An alternative symmetric form is

$$
I(X;Y)-I(U;V)=I(X;V\mid U)+I(U;Y\mid V)+I(X;Y\mid U,V).
$$

Indeed expand $I(X;Y\mid U)$ by adding the deterministic label $V$ and using the conditional chain rule. These formulas identify exactly what was lost, not just that it was lost. They are the mathematical basis of NR-003's aggregation analysis.

## 6. Information measures on realised networks

Return to the flow table $F$ with throughput $T$ and joint law $P=F/T$. Average mutual information (AMI) in these notes is simply $I=I(X;Y)$ for the randomly sampled endpoints. The word average is a reminder of the weights $p_{ij}$; there is no unweighted average over cells.

The whole-table ecological convention used in NR-002 and NR-003 defines the following quantities when $H=H(X,Y)$:

| Quantity | Definition | What it measures in this convention |
|---|---|---|
| AMI | $I$ | Endpoint dependence in nats |
| Development capacity | $C=TH$ | Throughput times endpoint uncertainty |
| Ascendency | $A=TI$ | Throughput times endpoint information |
| Overhead | $\Phi=C-A$ | Throughput times sum of conditional uncertainties |
| Relative ascendency | $\alpha=I/H$ | Ratio of information to joint entropy, if $H>0$ |

In particular, $\Phi/T=H(X\mid Y)+H(Y\mid X)$. This follows by writing $H-I=2H-H(X)-H(Y)$. It does not establish that overhead counts physically available redundant suppliers or spare capacity. Those would be different operational objects.

When the margins are fixed, $H(X)+H(Y)=S$ is fixed, so $H=S-I$. At the same throughput all the table's entropy-based measures above are functions of $I$ alone. The apparent multiplicity of measures has not increased the number of independently observed structural coordinates. This is the elementary identity behind the much more detailed identifiability result NR-002.

Different normalisations answer different questions. For instance $I/H(Y)$, when $H(Y)>0$, is the proportional reduction in optimal expected log loss for predicting the destination; reversing the roles gives $I/H(X)$. By contrast $I/H(X,Y)$ divides by joint uncertainty. All are bounded between zero and one on their domains, but need not be equal. At zero denominator a ratio is undefined unless a separate continuous extension or convention is justified.

### How independent subdivision alters normalisation

Refine each endpoint by attaching an independent uniform tag in $\{1,\ldots,k\}$ to each original source or destination. Let tags $A,B$ be independent of each other and the original pair. The fine endpoints are $(X,A),(Y,B)$. Entropy additivity gives

$$
I((X,A);(Y,B))=I(X;Y),\qquad
H(X,A,Y,B)=H(X,Y)+2\log k.
$$

Hence relative ascendency becomes $I/(H+2\log k)$ even though AMI and throughput are unchanged. The ratio tends to zero as the tags proliferate. If instead the two tags are always equal and independent of the original pair, the new mutual information increases by $\log k$ and the new joint entropy increases by the same amount; the ratio tends to one. These are different refinement experiments: the first adds independent labels; the second adds actual dependence between labels.

The coarse table remains the same in both cases. Further independent structural or intervention observations are needed to identify the fine network. This explains why normalising away the size of a statistic need not remove its dependence on classification.

### Three different reference laws

For a square table $P$, consider three possible reference distributions:

- $P_XP_Y$: dependence relative to independent endpoints.
- $P^{\mathsf T}$: discrepancy under reversing the two endpoint labels.
- A separately specified reference table $Q$: departure from a historical, theoretical or experimental benchmark with the same labelled alphabet and appropriate support.

The divergences are not interchangeable. In a balanced stationary Markov flow, $D(P\Vert P^{\mathsf T})$ measures one-step time-reversal asymmetry, which can differ from AMI even at fixed margins and histogram. If $P=P^{\mathsf T}$ it is zero, even when $I>0$. A physical entropy-production interpretation requires a specified dynamics and reversal convention, not merely a square matrix.

The same warning applies to a Leontief coefficient matrix: technical coefficients are not automatically a joint probability law. State the experiment, normalisation and reference before assigning an information-theoretic meaning to their entries. The trophic-structure prospectus R-004 treats production depth as a different type of observable.

## 7. A useful quantitative bound: Pinsker's inequality

A divergence compares two full laws. How large an error can it permit for one event of interest? Define total variation distance by

$$
\|p-q\|_{\mathrm{TV}}=\frac12\sum_i|p_i-q_i|.
$$

It equals $\max_{E_0}|p(E_0)-q(E_0)|$: the sum of the positive differences $p_i-q_i$ is half the total absolute difference, and the event containing precisely these positive differences attains the maximum.

**Theorem 8 (Pinsker, natural logarithms).**

$$
D(p\Vert q)\ge 2\|p-q\|_{\mathrm{TV}}^2.
$$

**Proof.** If the divergence is infinite the inequality is trivial. Otherwise choose the event $E_0$ consisting of coordinates with $p_i>q_i$, and write $a=p(E_0)$, $b=q(E_0)$. Unless $p=q$, $0<b<1$ in the finite-divergence case. Apply Theorem 5 to the binary indicator of the event:

$$
D(p\Vert q)\ge d(a\Vert b)
=a\log(a/b)+(1-a)\log((1-a)/(1-b)).
$$

For fixed $b$, the function of $a$ has value and first derivative zero at $a=b$; its second derivative is $1/[a(1-a)]\ge4$ for $0<a<1$. Integrate twice to obtain $d(a\Vert b)\ge2(a-b)^2$, extending to the endpoints by continuity. Since $a-b=\|p-q\|_{\mathrm{TV}}$, the result follows. $\square$

Thus every event probability changes by at most $\sqrt{D/2}$. More generally if a bounded payoff $f$ lies in $[m,M]$, its mean changes in absolute value by at most $(M-m)\sqrt{D/2}$, because rescaling to $[0,1]$ and separating positive and negative differences bounds the expectation discrepancy by total variation.

This bound is universal over events, but it need not be sharp for a particular event or reference. R-003 uses the binary divergence directly rather than losing information by applying Pinsker after aggregation.

### Local geometry of KL

For a fixed strictly positive reference law $q$, perturb it to $p_i=q_i+\epsilon u_i$, with $\sum_i u_i=0$ and $\epsilon$ small enough to preserve positivity. Taylor expansion of $\log(1+\epsilon u_i/q_i)$ gives

$$
D(q+\epsilon u\Vert q)
=\frac{\epsilon^2}{2}\sum_i\frac{u_i^2}{q_i}+O(\epsilon^3).
$$

The linear term vanishes since the perturbations sum to zero. The same quadratic term occurs when the two arguments are reversed: the asymmetry is visible in higher-order terms. This is the finite-simplex version of the local Fisher information metric. The approximation is local around an interior law; near zero probabilities it need not be uniform or accurate. It gives a useful bridge from global information divergences to sensitivity analysis without claiming KL is globally a squared Euclidean distance.

## 8. Variational representations and exponential tilting

One of the most useful ways to work with KL is to exchange a divergence for an optimisation over functions. Let $q$ have full support on a finite state space and let $f$ be real-valued. Define

$$
Z_q(f)=\sum_i q_ie^{f_i},\qquad
q_i^f=\frac{q_ie^{f_i}}{Z_q(f)}.
$$

This is an exponentially tilted reference law; highly weighted states become more likely, with the normalisation ensuring that it is still a probability distribution.

**Theorem 9 (finite Gibbs variational identity).** For any real $f$,

$$
\boxed{\log\mathbb E_q e^f=\max_p
\{\mathbb E_p f-D(p\Vert q)\}.}
$$

The maximum is attained uniquely by $p=q^f$.

**Proof.** Substituting the tilted law into KL gives

$$
D(p\Vert q^f)=D(p\Vert q)-\mathbb E_p f+\log Z_q(f)\ge0.
$$

Equality holds at the tilted law and only there. Rearrange. $\square$

**Corollary 10 (variational representation of KL).**

$$
\boxed{D(p\Vert q)=\sup_f\{\mathbb E_p f-\log\mathbb E_q e^f\}.}
$$

Theorem 9 bounds the supremum above by $D(p\Vert q)$. If $p$ has full support, set $f_i=\log(p_i/q_i)$, so $Z_q(f)=1$ and the bound is attained. If some $p_i=0$, use $f_i=\log(p_i/q_i)$ on the positive support and $-M$ off it, then send $M\to\infty$. The value is still exact, although a finite maximising $f$ may not exist.

This result is commonly known in its general form as the Donsker-Varadhan variational representation. It exposes a central duality: log-normalisers, expectation constraints and divergence penalties are closely related. For a bounded statistic $g$ and radius $\rho$, using $f=\lambda g$ gives

$$
\sup_{p:D(p\Vert q)\le\rho}\mathbb E_p g
\le\inf_{\lambda>0}\frac{\rho+\log\mathbb E_q e^{\lambda g}}{\lambda}.
$$

The inequality is immediate from the variational representation. With a strictly positive reference on a finite alphabet and a suitable active constraint, the exponential tilt supplies an equality certificate: if $p=q^{\lambda g}$ has divergence exactly $\rho$ and $\lambda>0$, equality holds. Boundary cases, including concentration on a maximising event, are treated in the following binary example rather than assuming an interior solution.

### Binary example: exact robust probability

Let $F$ be a nontrivial event with reference probability $r=q(F)\in(0,1)$, and let the unknown law give it probability $t=p(F)$. The relative-entropy chain rule on the indicator of $F$ gives

$$
\begin{aligned}
D(p\Vert q)=&\ d(t\Vert r)\\
&+tD(p(\cdot\mid F)\Vert q(\cdot\mid F))\\
&+(1-t)D(p(\cdot\mid F^c)\Vert q(\cdot\mid F^c)).
\end{aligned}
$$

Terms weighted by zero are omitted. Therefore $D(p\Vert q)\ge d(t\Vert r)$. Conversely every $t\in[0,1]$ is realised with exactly that divergence by preserving the conditional reference laws and reweighting their total masses:

$$
p_i=\begin{cases}
(t/r)q_i,&i\in F,\\
((1-t)/(1-r))q_i,&i\notin F.
\end{cases}
$$

As a result the admissible event probabilities under a KL budget $\rho$ form exactly

$$
\{t\in[0,1]: d(t\Vert r)\le\rho\}.
$$

This is a closed interval containing $r$. The binary divergence is strictly convex in the interior, decreasing to zero at $r$ and increasing thereafter. The endpoints can be found by one-dimensional bisection (with endpoints 0 and 1 allowed if they satisfy the constraint). At $r=1/2$ and $\rho=0.05$ nats it is approximately $[0.3432,0.6568]$. The Pinsker interval is $[0.3419,0.6581]$; the binary answer is tighter and, importantly, is attainable. If there are other restrictions on $p$ (fixed marginals, known moments, independence), the reweighting need not satisfy them.

In R-003 the failure event is itself uncertain because the production clutter is incompletely observed. The lower and upper viability envelopes bound which states result in failure; the binary calculation then accounts for uncertainty in the joint survival law. The two ambiguities enter through distinct mathematical objects.

## 9. Three operational interpretations

### Log prediction and financial growth

If an outcome $Y$ has prior law $p_Y$, reporting a distribution $q$ and paying the logarithmic loss $-\log q(Y)$ gives expected loss $H(Y)+D(p_Y\Vert q)$. The optimal prior prediction is the true prior law. If $X$ is observed before predicting $Y$, the optimal prediction is the conditional law $p_{Y\mid X}$, with expected loss $H(Y\mid X)$. The improvement is exactly $I(X;Y)$.

R-001 puts this same identity into a specified contingent-payoff model. When the bettor distributes a unit of wealth across a complete set of mutually exclusive outcomes with fixed positive gross odds $o_y$, allocation $b$ gives realised log wealth $\log(o_Yb_Y)$. For an outcome law $p$,

$$
\mathbb E_p\log(o_Yb_Y)
=\mathbb E_p\log o_Y-H(p)-D(p\Vert b).
$$

Hence the optimum in the full simplex is $b=p$. Allowing a signal-dependent allocation rather than only a prior-based allocation increases optimal expected log wealth by $I(X;Y)$. The odds term cancels; neither fair odds nor a positive absolute growth rate is guaranteed. Restricted feasible portfolios change the result as R-001 shows. This is an idealised mathematical identity about logarithmic wealth, not advice for real betting or investing.

### Equilibrium reference laws and energy

Let physical states have energy $E_i$ and a fixed bath temperature $\Theta>0$. Set $\beta=1/(k_B\Theta)$, and let

$$
q_i=\frac{e^{-\beta E_i}}{\sum_j e^{-\beta E_j}}.
$$

Define the nonequilibrium free-energy functional for a finite-state distribution $p$ by $\mathcal F(p)=\sum_i p_i E_i-k_B\Theta H(p)$. Expanding the logarithm in $D(p\Vert q)$ gives

$$
\boxed{\mathcal F(p)-\mathcal F(q)=k_B\Theta D(p\Vert q).}
$$

The Gibbs law minimises this functional by Gibbs inequality. The identity compares physical free energies only when the state energies and temperature have been specified. The factor $k_B\Theta$ gives energy units; entropy alone is dimensionless in nats.

For jointly distributed variables $X,Y$ with additive energy $E(x,y)=E_X(x)+E_Y(y)$, the product of their marginals has exactly the same mean energy as the joint distribution. Their free-energy difference is therefore $k_B\Theta I(X;Y)$. Interaction energies change the mean-energy comparison and must be accounted for, as in R-002. This is a state-function difference, not automatically extractable work or a dissipation rate.

### Statistical evidence

For $n$ independent draws $X_1,\ldots,X_n\sim p$ and a strictly positive competing law $q$, the total log-likelihood ratio is

$$
\log\frac{\prod_{k=1}^n p(X_k)}{\prod_{k=1}^n q(X_k)}
=\sum_{k=1}^n\log\frac{p(X_k)}{q(X_k)}.
$$

Its expectation is exactly $nD(p\Vert q)$. This clarifies the direction of KL: it measures average log evidence under the law in its first argument. If the observations are dependent, the joint likelihood ratio still gives a KL divergence of the full path laws, but need not equal the sum of identical marginal divergences. One-step flow information need not identify the entropy rate or the predictive information of an evolving system.

## 10. Choosing the right information quantity

| Mathematical question | Quantity or observation |
|---|---|
| How uncertain is a sampled endpoint? | $H(Y)$ |
| How different is a distribution from an explicit reference? | $D(p\Vert q)$ |
| How useful is the source for predicting the destination under log loss? | $I(X;Y)$ |
| What detail is lost under a specified aggregation? | Conditional KL/MI chain-rule terms |
| How much can an event probability vary under a KL budget? | Binary KL interval, or additional constrained optimisation |
| Is a stationary transition law asymmetric under reversal? | $D(P\Vert P^{\mathsf T})$ in the stated Markov setting |
| Which productive alternatives survive failures? | Production feasibility observations and clutters; not AMI alone |

The earlier negative results establish distinctions between statistics and the quantities they cannot identify, not a rejection of Shannon's mathematics. An informative measure may still be incomplete for a particular research question.

A few precautions are worth retaining:

- Standard formulas here refer to finite discrete laws. Differential entropy changes under coordinate transformations and is not generally nonnegative.
- A change of logarithm base simply rescales entropy and KL; ratios of two such positive quantities are independent of the base.
- Sums of measured flows and sampling frequencies need not represent population laws. Treat empirical zeros and structural zeros differently; smoothing, sampling bias and valuation assumptions can materially alter estimated divergence.
- A small KL has meaning relative to its reference and alphabet, not relative to every possible observable. Pinsker controls a bounded observable of the same probability experiment, not a hidden production function.
- Comparing different classifications or geographical boundaries requires explicit mappings and consistent observation conventions.
- There is no universal inference from mutual information to causality, financial profit, thermodynamic work, or capacity to withstand interventions. Specify the model and show the connection.

## 11. Exercises

Try these without the solutions. All numerical information quantities should be in nats unless stated otherwise.

1. Compute the entropy of $(1/2,1/4,1/4)$ in nats and bits. Compute its divergence from the uniform law on three states.
2. Let $p=(3/4,1/4)$, $q=(1/2,1/2)$. Calculate both directed KL divergences. Which log-loss penalty is associated with predicting under $q$ if the truth is $p$?
3. Given $P=\tfrac18\begin{pmatrix}3&1\\1&3\end{pmatrix}$, find the joint, conditional and mutual information. If throughput is 80, find $A,C,\Phi$, and $\alpha$. What changes when throughput doubles?
4. Let $X,Y$ be independent fair bits, $Z=X\oplus Y$. Calculate the pairwise mutual informations and $I(X;Y\mid Z)$. Explain why pairwise MI is insufficient for full joint structure.
5. Take $p=(1/4,1/4,1/2)$, $q=(1/8,3/8,1/2)$. Merge the first two categories. Calculate the original and coarse KL, and verify the conditional chain-rule decomposition.
6. Refine the flow distribution of Exercise 3 by splitting each endpoint into two independently labelled copies. Calculate the new joint entropy, AMI and relative ascendency. Repeat when both copies share the same uniform tag.
7. With full-support $q=(1/2,1/2)$ and $f=(\log3,0)$, calculate $q^f$ and verify Theorem 9 by evaluating both sides.
8. Let $p=(.6,.4)$ and $q=(.5,.5)$. Compute total variation and KL. Verify Pinsker. Compare the exact event bound when $\rho=D(p\Vert q)$ and $r=1/2$.
9. Let $X$ be a fair bit and $Y=X\oplus N$, where $N$ is an independent bit with $\Pr(N=1)=1/4$. Observe $Z=Y\oplus M$ with $M$ independent of $(X,N)$ and $\Pr(M=1)=1/4$. Compute $I(X;Y)$ and $I(X;Z)$, and verify data processing.
10. Construct two $4\times4$ joint distributions with uniform margins, each supported on exactly four entries of probability $1/4$, but different permutation cycle structure. What is their AMI? Why could a return-time observation distinguish them?
11. For a physical system with two states of energy $0$ and $k_B\Theta\log3$, find the Gibbs law. Compare the free energy of the uniform law with the Gibbs law in units of $k_B\Theta$.
12. Let a signal $X$ be independent of a fair outcome $Y$; then change the signal law so it equals $Y$ with probability $3/4$ and has symmetric errors. What is the expected log-wealth improvement in the complete contingent-allocation model? Why does this not tell us the gain in currency?

### Worked solutions

1. The entropy is $(3/2)\log2$, about 1.039721 nats, or 1.5 bits. The divergence from the three-state uniform is $\log3-(3/2)\log2\approx0.058892$.
2. $D(p\Vert q)=\log2-h(3/4)\approx0.130812$, and $D(q\Vert p)=\tfrac12\log(4/3)\approx0.143841$. The former is the excess expected log loss when $p$ generates the data and $q$ is used for prediction.
3. Both marginal entropies are $\log2$, conditional entropy in either direction is $h(3/4)$, joint entropy is $1.255482$, and AMI is $0.130812$. Thus $A\approx10.464963$, $C\approx100.438586$, $\Phi\approx89.973623$, and $\alpha\approx0.104193$. Doubling throughput doubles the first three quantities, but neither the probability distribution nor the ratio changes.
4. All three pairwise MIs vanish. Given $Z$, either bit is fair, but the other is fully determined when one bit is known. Therefore $I(X;Y\mid Z)=\log2$. The parity restriction is a higher-order constraint absent from the pairwise laws.
5. The original KL is $\tfrac14\log2+\tfrac14\log(2/3)=\tfrac14\log(4/3)$. Both coarse laws are $(1/2,1/2)$, giving zero coarse KL. Inside the merged category the laws are $(1/2,1/2)$ and $(1/4,3/4)$; their divergence is $\tfrac12\log(4/3)$. Weighting it by the category probability $1/2$ recovers the full KL. The singleton category contributes zero.
6. Independent tags add $2\log2$ to joint entropy and nothing to AMI. The new ratio is about $0.049517$ ($I=0.130812$, $H=2.641777$). The shared tag adds $\log2$ to both joint entropy and AMI; the new ratio is about $0.42284$ ($I=0.823959$, $H=1.948629$). The original two-sector aggregate is the same in both cases, but the fine endpoint dependence is not.
7. $Z_q(f)=2$, $q^f=(3/4,1/4)$. At this law the objective is $(3/4)\log3-D(q^f\Vert q)=\log2$, agreeing with $\log Z_q(f)$. Any other law gives a smaller objective by Theorem 9.
8. TV is $0.1$; KL is $0.6\log(1.2)+0.4\log(0.8)\approx0.020136$, exceeding $2(0.1)^2=0.02$. Symmetry of the binary divergence about $1/2$ and strict convexity give exact endpoints $0.4,0.6$; Pinsker gives approximately $0.39966,0.60034$.
9. $I(X;Y)=\log2-h(1/4)\approx0.130812$. Two independent flips disagree with the original bit if exactly one flips, which occurs with probability $2(1/4)(3/4)=3/8$. So $I(X;Z)=\log2-h(3/8)\approx0.031584$. Information decreased, as Theorem 7 requires.
10. One example is the identity permutation (four one-cycles); another is a single four-cycle. Each joint law is uniform over four cells with uniform marginals. Joint entropy is $\log4$ and mutual information is $\log4$, but under the corresponding deterministic transition kernels the first returns immediately and the second returns after four steps. The equality of AMI does not identify return-time distributions; see NR-001.
11. The reference weights are $1,1/3$, so $q=(3/4,1/4)$. The dimensionless free-energy excess of the uniform law is $D((1/2,1/2)\Vert q)=\tfrac12\log(4/3)$ by Section 9.
12. Independence initially gives zero information and thus zero value of the signal under the specified log-optimal model. The symmetric signal law gives a uniform marginal and conditional outcome probabilities $(3/4,1/4)$, so the improvement is $\log2-h(3/4)=0.130812$ nats. It is an expected increment of log wealth, not expected monetary profit; absolute payoffs and the decision model still matter.

## Further reading

- Shannon, C. E. (1948). *A Mathematical Theory of Communication*. Bell System Technical Journal 27, 379-423, 623-656. [Part I](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x), [Part II](https://doi.org/10.1002/j.1538-7305.1948.tb00917.x). The classical foundation for entropy and communication.
- Kullback, S., and Leibler, R. A. (1951). *On Information and Sufficiency*. Annals of Mathematical Statistics 22, 79-86. [DOI](https://doi.org/10.1214/aoms/1177729694). Historical origin of relative information and its relationship to sufficiency.
- Cover, T. M., and Thomas, J. A. (2006). *Elements of Information Theory*, 2nd edition, Wiley, Chapter 2. [Chapter](https://doi.org/10.1002/047174882X.ch2). Especially useful for entropy and relative entropy chain rules, data processing, log-sum, and sufficiency.
- Duchi, J. (2023). *Lecture Notes on Statistics and Information Theory*. [Lecture notes](https://web.stanford.edu/class/stats311/lecture-notes.pdf). See the sections on information measures, inequalities, and variational representations for a route toward modern statistical and optimisation applications.

These finite-alphabet notes give independent derivations of standard theorems and use examples from the research programme rather than imply an original claim to these established results. The author's earlier recollections of additional KL results are recorded in the roadmap and will be developed as separate research notes once their specific statements are available.

For numerical checks run `python3 check.py`. Compile with two runs of `xelatex CN-002.tex`.

Prepared with ChatGPT for review; teaching-note working draft.
