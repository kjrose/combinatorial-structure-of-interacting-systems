# CN-004 — Markov chains and network dynamics

**Working teaching note · 21 December 2026.** Mathematical background, not a claim of new research or of an empirical relationship.

Prerequisites: elementary probability, matrix multiplication, and [CN-002 — Entropy and information](../CN-002-entropy-and-information/README.md). See [CN-003](../CN-003-convexity-and-production/README.md) for transportation polytopes.

Related notes: [NR-001](../../negative-results/NR-001-ami-and-cascade-loss/README.md), [NR-003](../../negative-results/NR-003-classification-dependence/README.md), [R-002](../../results/R-002-correlation-free-energy/README.md), [EXP-003](../../experiments/EXP-003-information-indices-real-tables/README.md), [EXP-004](../../experiments/EXP-004-ami-and-growth/README.md).

## 1. Why a walk on a flow table?

A flow table records exchanges between labelled units. A random walk is one way of asking what happens when we repeatedly follow outgoing flows, choosing each next destination in proportion to its observed flow. It gives a precisely defined probability model, but not automatically a physical, temporal or economic causal process.

The distinction matters: a return in this walk is not necessarily a production cycle, a feasible production recipe, an executable arbitrage, or a mechanism of growth. Each of the latter requires additional assumptions.

We shall distinguish endpoint information, ordinary and first-return probabilities, spectral quantities, observational boundaries and reversibility.

## 2. Finite chains and stationary edge flows

Let $V=\{1,\ldots,n\}$ and let $Q$ be row-stochastic: $Q_{ij}\geq0$ and $\sum_jQ_{ij}=1$. A time-homogeneous Markov chain satisfies

$$\Pr(X_{t+1}=j\mid X_0,\ldots,X_t=i)=Q_{ij}.$$

Its distribution, written as a row vector, evolves as $\mu_{t+1}=\mu_tQ$. The Chapman–Kolmogorov identity gives $(Q^k)_{ij}=\Pr_i(X_k=j)$ by repeated conditioning.

A stationary distribution is a probability row vector $\pi$ with $\pi Q=\pi$. A finite chain has at least one stationary law; irreducibility (each state can reach every other state) implies uniqueness and strictly positive coordinates. Aperiodicity is additionally needed for convergence from every starting state in an irreducible finite chain.

For a nonnegative observed flow table $F$ with total throughput $T=\sum_{ij}F_{ij}>0$, define $f_i=\sum_jF_{ij}$. On states with $f_i>0$, set

$$P_{ij}=F_{ij}/T,\qquad Q_{ij}=F_{ij}/f_i,\qquad \pi_i=f_i/T.$$

When all positive-throughput rows balance their corresponding columns, $\pi$ is stationary:

$$(\pi Q)_j=\sum_i F_{ij}/T=f_j/T=\pi_j.$$

Zero-throughput states can be omitted if the table is balanced. If it is not balanced, the observed row marginal is not generally stationary; do not silently call it a stationary law. A boundary node or a different starting distribution is a modelling choice, not an identity.

For a stationary chain, the endpoint law of a $k$-step walk is

$$P^{(k)}_{ij}=\pi_i(Q^k)_{ij}.$$

Both margins equal $\pi$. In particular $P^{(1)}=P$ for a balanced observed flow table.

## 3. Endpoint information is different from identity preservation

By CN-002, average mutual information (AMI) of the $k$-step endpoint law is

$$I_k=I(X_0;X_k)=\sum_{ij}P^{(k)}_{ij}\log\frac{P^{(k)}_{ij}}{\pi_i\pi_j}.$$

Data processing along $X_0\to X_k\to X_{k+1}$ gives $I_{k+1}\leq I_k$. For an irreducible aperiodic finite chain, $Q^k$ converges rowwise to $\pi$, so $I_k\to0$.

AMI asks how much knowing a starting label reduces uncertainty about the ending label. It does not ask whether the two labels are identical.

Define the ordinary $k$-step return probability at state $i$ by $u_i(k)=(Q^k)_{ii}$, with $u_i(0)=1$. Under stationary sampling, the unconditional return probability is

$$R_k=\Pr_\pi(X_k=X_0)=\sum_i\pi_i(Q^k)_{ii}.$$

A uniform start instead gives $\operatorname{tr}(Q^k)/n$; these agree if $\pi$ is uniform, but not in general. In the irreducible aperiodic case the stationary-sampling baseline is $R_k\to\sum_i\pi_i^2$, not zero. A useful descriptive contrast is $R_k-\sum_i\pi_i^2$, which may have either sign.

### Worked example: the same endpoint information, different returns

Consider deterministic permutation walks on four equally weighted states. One consists of two disjoint reciprocal pairs $(1\ 2)(3\ 4)$; the other is a directed four-cycle $(1\ 2\ 3\ 4)$. Both have $I_k=\log4$ at every step: the endpoint is exactly determined by the start. Yet their two-step return probabilities are respectively $1$ and $0$.

This is not merely a degeneracy of disconnected or periodic chains. Let $J$ be the matrix whose entries are $1/4$, let $S$ denote either permutation matrix, and set

$$Q_\varepsilon=(1-\varepsilon)S+\varepsilon J,\quad 0<\varepsilon<1.$$

Both chains are strictly positive with uniform stationary distribution. Since $SJ=JS=J^2=J$,

$$Q_\varepsilon^k=(1-\varepsilon)^kS^k+[1-(1-\varepsilon)^k]J.$$

For any fixed $k$, both endpoint tables have identical multisets of entries and uniform margins; hence their complete AMI profiles coincide. For $k=2$ their return probabilities differ by exactly $(1-\varepsilon)^2$.

This is a teaching refinement of the identity-preservation obstruction in NR-001, not a novelty claim. It also shows why requiring positive flows or fast mixing does not by itself recover the missing labels.

## 4. First returns and closed walks

Let $\tau_i=\min\{t\geq1:X_t=i\mid X_0=i\}$ denote the first positive return time. Write $a_i(k)=\Pr_i(\tau_i=k)$. Conditioning on the first return gives the renewal identity

$$u_i(k)=\sum_{s=1}^k a_i(s)u_i(k-s),\qquad k\geq1.$$

Thus $a_i(1)=Q_{ii}$ and $a_i(2)=(Q^2)_{ii}-Q_{ii}^2$. In a finite irreducible chain, the mean recurrence time is $E_i\tau_i=1/\pi_i$ (Kac's recurrence formula). One proof counts visits to each state during an excursion from $i$ back to $i$: the expected occupation vector is invariant under $Q$, has coordinate $i$ equal to one, and sums to $E_i\tau_i$; uniqueness of the stationary probability vector yields the identity. Finite irreducibility ensures finite excursion means.

For $k\geq3$, ordinary returns, first returns and simple directed cycles are different. A first return to the start can revisit another state before returning; a simple cycle cannot. Trace powers count weighted closed walks, including repeated edges and vertices, not just simple cycles.

In matrix terms

$$\operatorname{tr}(Q^k)=\sum_{i_0,\ldots,i_{k-1}}Q_{i_0i_1}\cdots Q_{i_{k-1}i_0}=\sum_{\ell=1}^n\lambda_\ell^k,$$

with eigenvalues counted algebraically. The spectral identity remains valid for nondiagonalizable matrices by triangularization. The stationary-weighted statistic instead equals $\operatorname{tr}(\operatorname{diag}(\pi)Q^k)$ and is not generally a function of the eigenvalues alone.

## 5. Boundary augmentation and exact two-step decomposition

In EXP-003, a domestic table is balanced by adding one artificial boundary state $B$. Domestic firms send final use to $B$, while $B$ sends primary inputs and imports to industries. The full augmented walk is stationary. This construction can be useful for flow accounting but may introduce paths that do not correspond to interindustry production.

Let $V$ contain only the industrial states. Define the endpoint-restricted statistic implemented by EXP-003:

$$R_2^{V}=\sum_{i\in V}\pi_i(Q^2)_{ii}.$$

Expanding the intermediate state gives the exact decomposition

$$R_2^{V}=
\underbrace{\sum_{i\in V}\pi_iQ_{ii}^2}_{\text{twice following self-supply}}
+\underbrace{\sum_{i,j\in V:i\ne j}\pi_iQ_{ij}Q_{ji}}_{\text{distinct-industry reciprocity}}
+\underbrace{\sum_{i\in V}\pi_iQ_{iB}Q_{Bi}}_{\text{boundary-mediated return}}.$$

The last term is present even though $B$ is excluded as an endpoint. For balanced $F$ each pair contribution has a direct flow expression:

$$\pi_i Q_{ij}Q_{ji}=\frac{F_{ij}F_{ji}}{T f_j}.$$

In particular the boundary contribution is $\sum_i F_{iB}F_{Bi}/(Tf_B)$ whenever $f_B>0$. These are accounting identities, not behavioural interpretations. EXP-006 can therefore ask which of the three terms carries any association with subsequent growth.

### Worked example: returns with no industrial transactions

Take states $1,2,B$, with

$$F=\begin{pmatrix}0&0&1\\0&0&1\\1&1&0\end{pmatrix},\qquad Q=\begin{pmatrix}0&0&1\\0&0&1\\1/2&1/2&0\end{pmatrix}.$$

Then $\pi=(1/4,1/4,1/2)$ and $R_2^{V}=1/4$. The whole statistic arises from boundary-mediated returns, despite the absence of any transaction between industries. The conditional return probability given an industrial starting state is $1/2$. There is no industrial two-cycle.

### Three different ways of restricting a walk

- **Endpoint restriction:** $R_k^V=\sum_{i\in V}\pi_i(Q^k)_{ii}$. Paths may visit $B$ between endpoints. Dividing by $\pi(V)$ conditions only on an industrial start.
- **Killed walk:** write $K=Q_{VV}$, generally substochastic. Then $\sum_{i\in V}\pi_i(K^k)_{ii}$ counts returns without leaving $V$. Its ratio to $\sum_{i\in V}\pi_i(K^k\mathbf{1})_i$ conditions on an industrial start and survival through step $k$ (if the denominator is positive).
- **Internal renormalization:** row-normalize $Q_{VV}$ on nonzero rows (specify how zero rows are treated). This defines a different transition law, conditioning each step locally on remaining inside. It is not the same as conditioning the original walk on survival over a fixed horizon.

A comparison must specify the law, starting weights, endpoint event and treatment of the boundary. Do not interpret values from these conventions as interchangeable.

## 6. Aggregation, lumpability and artificial cycles

Partition the states into blocks $\mathcal B$. Let $g(i)$ be the block containing $i$ and $\bar\pi_A=\sum_{i\in A}\pi_i$. The stationary one-step aggregated flow is

$$\bar P_{AB}=\sum_{i\in A,j\in B}\pi_iQ_{ij},\qquad \bar Q_{AB}=\bar P_{AB}/\bar\pi_A.$$

Positive-mass blocks have a well-defined stochastic quotient with stationary law $\bar\pi$. Its one-step joint law is exact.

However, the observed sequence $g(X_t)$ need not be Markov. The partition is **strongly lumpable** when for every pair of blocks $A,B$, $\sum_{j\in B}Q_{ij}$ is independent of $i\in A$. In that case the aggregated sequence is a Markov chain with transition matrix $\bar Q$ for every starting distribution, because the conditional next-block distribution depends only on the current block. This condition is also necessary for a common quotient to describe all point-mass starting laws.

For a lumpable partition,

$$\bar R_k=\Pr(g(X_k)=g(X_0))\geq R_k,$$

with equality precisely when the probability of ending in a different state of the starting block is zero. The apparent return can increase merely because the identity resolution was lowered. For a general non-lumpable partition the true block-return event still contains the exact-state-return event, but powers of $\bar Q$ need not give its probability.

### Worked example: aggregation creates a two-cycle

On the directed four-cycle $1\to2\to3\to4\to1$, take blocks $A=\{1,3\}$ and $B=\{2,4\}$. The quotient alternates deterministically between $A$ and $B$ and is strongly lumpable. Its two-step return probability is $1$; the underlying four-state two-step return probability is $0$.

The apparent two-cycle is real at the recorded block level but cannot establish a reciprocal pair at the underlying level. No approximation or sampling error is needed for this obstruction.

### Worked example: an exact one-step quotient is not always an exact walk

For a directed three-cycle $1\to2\to3\to1$, aggregate $\{1,2\}$ into $A$ and $\{3\}$ into $B$. Under the uniform stationary law, $\bar Q=\begin{pmatrix}1/2&1/2\\1&0\end{pmatrix}$ and $\bar\pi=(2/3,1/3)$. Taking two steps in the quotient yields a return probability of $2/3$. Directly aggregating the true two-step endpoint law gives only $1/3$. The partition is not lumpable.

Therefore a statistic computed from a coarse input-output table must not be interpreted as if it described the same labelled paths as one computed from a finer table. Endpoint AMI also obeys data processing under deterministic aggregation of the endpoints, but that does not imply that a newly constructed coarse-state Markov chain reproduces all multi-step endpoint laws.

## 7. Reversibility and time reversal

For a stationary chain with positive $\pi_i$, define the reversed transition kernel by

$$Q^*_{ij}=\frac{\pi_jQ_{ji}}{\pi_i}.$$

The numerator sums over $j$ to $\pi_i$, so $Q^*$ is stochastic. If $D=\operatorname{diag}(\pi)$, then $Q^*=D^{-1}Q^\top D$.

Detailed balance means $\pi_iQ_{ij}=\pi_jQ_{ji}$ for all pairs, equivalently $Q^*=Q$. In this case $D^{1/2}QD^{-1/2}$ is symmetric, yielding real eigenvalues and an orthonormal eigenbasis in the $\pi$-weighted inner product (for the operator acting on column functions).

The one-step forward/reverse divergence is

$$D_{\mathrm{KL}}(P\Vert P^\top)=\sum_{ij}P_{ij}\log(P_{ij}/P_{ji}).$$

It is nonnegative, equals zero exactly under detailed balance, and is infinite if a forward edge has positive probability but its reverse is absent. A physical entropy-production interpretation requires an appropriate thermodynamic dynamics and assumptions about time reversal; see R-002.

Ordinary return probabilities alone cannot distinguish a chain from its reversal: $(Q^*)^k=D^{-1}(Q^k)^\top D$ gives $(Q^*)^k_{ii}=(Q^k)_{ii}$ for every state and every $k$. This is a precise warning against interpreting closure of walks as directional irreversibility. It does not mean all reversible and irreversible chains have identical return probabilities.

## 8. Spectral relaxation

The stochastic matrix always has eigenvalue one. For a finite irreducible aperiodic chain, every other eigenvalue has modulus strictly less than one. If the chain is reversible, the self-adjoint representation of Section 7 implies the exact weighted $L^2(\pi)$ contraction bound for functions of mean zero:

$$\|Q^k h\|_{2,\pi}\leq \lambda_*^k\|h\|_{2,\pi},\qquad \lambda_*=\max_{\ell\ne1}|\lambda_\ell|.$$

This follows by expanding $h$ in the orthonormal eigenbasis of the weighted inner product. The modulus is needed: negative eigenvalues can produce oscillation. For nonreversible chains, eigenvalues describe asymptotic decay, but nonnormality can prevent the same finite-time bound with constant one. Singular values, reversiblization or other bounds may be more appropriate.

A small endpoint AMI at longer horizons, observed in EXP-003, is consistent with mixing. It is not evidence that the underlying economy has actually forgotten its earlier state after that number of real transactions.

## 9. Exercises (with solutions)

1. **Stationarity.** Show that balanced row and column sums imply stationarity for the normalized flow walk.  
   **Solution.** Apply the computation of Section 2; each column sum divided by total throughput equals its corresponding row sum divided by throughput.

2. **Return baseline.** A stationary independent-redraw walk has $Q_{ij}=\pi_j$. Find its AMI and stationary return probability for any positive number of steps.  
   **Solution.** The endpoint law is $\pi_i\pi_j$, hence $I_k=0$ and $R_k=\sum_i\pi_i^2$. Independence does not imply absence of returns.

3. **First return.** For $Q=\begin{pmatrix}3/4&1/4\\1/2&1/2\end{pmatrix}$, compute $u_1(2)$, $a_1(2)$ and the mean recurrence time to 1.  
   **Solution.** $u_1(2)=9/16+1/8=11/16$; $a_1(2)=1/8$. The stationary law is $(2/3,1/3)$, hence the mean recurrence time is $3/2$.

4. **Positive flows and equal AMI.** In the noisy permutation example, compute both two-step return probabilities for $\varepsilon=1/2$.  
   **Solution.** Reciprocal pairs yield $1/4+3/16=7/16$; the four-cycle yields $3/16$. Their difference is $1/4$, yet the AMI profiles agree.

5. **Boundary ambiguity.** For the example of Section 5, compute the two-step killed-walk return.  
   **Solution.** $K$ is identically zero, hence the killed-walk return is zero; conditional-on-survival return is undefined because survival probability is zero.

6. **Lumpability.** Explain why the alternating partition of the four-cycle is lumpable, whereas the displayed partition of the three-cycle is not.  
   **Solution.** In the first, every member of each block has the same next-block destination. In the second, states 1 and 2 of block $A$ have distinct next-block destinations.

7. **Direction.** Prove directly that first-return probabilities are also invariant under stationary time reversal.  
   **Solution.** All ordinary return probabilities agree by Section 7; recursively solve the renewal identity $a_i(k)=u_i(k)-\sum_{s=1}^{k-1}a_i(s)u_i(k-s)$ to conclude equality at every horizon.

## 10. Research-facing questions

The established tools here suggest specific questions for the programme, rather than establishing new open problems in the wider literature:

- Can reciprocity in observed flows be separated from the effects of margins, self-supply and boundary construction?
- What sharp ranges for return probabilities are possible under prescribed margins and endpoint information?
- Which aggregation or refinement assumptions preserve the meaning of shorter labelled walks?
- Can a cycle statistic that preserves labels or edge identities explain more than a whole-table scalar, without being mistaken for an economic technology?
- Under a specified production response model, does path closure have operational consequences? NR-004 prevents us from presuming that observed transactions uniquely specify the feasible alternatives.

EXP-003 and EXP-004 motivate these questions. Neither an observed growth association nor an elegant identity establishes a causal mechanism; independent empirical replication and model-specific proofs are separate tasks.

## Further reading

- J. R. Norris, *Markov Chains*, Cambridge University Press, 1997 (finite chains, recurrence, stationary laws and reversibility).
- D. A. Levin and Y. Peres, with E. L. Wilmer, *Markov Chains and Mixing Times*, second edition, American Mathematical Society, 2017 (mixing and spectral methods).
- J. G. Kemeny and J. L. Snell, *Finite Markov Chains* (classical lumpability theory).
- The adjacent course notes and research papers linked above give the programme-specific flow and information conventions.

The mathematical derivations and small examples are explanatory; priority has not been investigated for research-specific observations.
