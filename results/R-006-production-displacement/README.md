# R-006 — A displacement calculus for production networks

**Status:** Working draft, 21 December 2026. Mathematical proofs and exact-arithmetic checks; no claim of priority or verified historical attribution. This develops the prospectus [R-004](../R-004-dual-trophic-structure/README.md) and the mathematical background in [CN-006](../../course-notes/CN-006-leontief-and-nonnegative-matrices/README.md).

## Abstract

A domestic production network can become shallower while the global network serving it becomes deeper, without changing the total direct intermediate-input intensity of any affected industry. We prove an exact finite-change formula for a supplier substitution in a productive nonnegative Leontief system, characterize the sign of global and domestic-before-exit responses, and extend the formula to simultaneous substitutions. We distinguish domestic stages before the first border crossing, all domestic requirements (including re-entry), foreign requirements, and total requirements after the first exit. This produces an exact criterion for whether post-exit depth increases, even when global depth falls. Two opposing examples show why neither a decline in pre-exit depth nor increasing direct import intensity alone establishes the direction of all other domestic and foreign requirements. The resulting identities furnish an attribution framework for testing the historical observations recorded in R-004, without requiring mutual information to predict growth.

## 1. Motivation

The historical question in R-004 was why the measured trophic structure of a domestic economy appeared to contract around major disturbances, even though its economic activity had not disappeared. Could portions of its production hierarchy have moved outside the boundary used to construct the table? The empirical record must decide whether that occurred. Here we ask a mathematically prior question: can one separate displacement across a boundary from a change in direct intermediate intensity, and precisely characterize the resulting depth changes?

The intuition is that a buyer can replace a domestic input by a foreign input of the same accounting coefficient. There need not be an increase in the amount of direct intermediate spending per unit output. Nevertheless, if the replacement supplier has a more extended upstream production system, the total requirements behind the buyer's final output can rise. The domestic chain up to its first international crossing contracts. Some paths may come back, however, so domestic contraction before first exit need not imply contraction of all domestic requirements.

We study this as a comparative-static property of a specified input-output system, not a model of firms choosing inputs, physical feasibility, or welfare. It is a constructive result rather than a proposed omnibus indicator.

## 2. Definitions and domain

Let $A\in\mathbb R_{\ge0}^{n\times n}$ have entry $a_{ij}$ equal to the direct requirement from supplier $i$ per unit output of buyer $j$. Assume $\rho(A)<1$ (productivity) and define

$$L=(I-A)^{-1}=\sum_{k\ge0}A^k,\qquad T^\top=\mathbf 1^\top L.$$

$T_j$ is gross output required throughout the system per unit of final demand for output $j$, including the unit of terminal output itself. It is a backward-requirements depth or multiplier, not a count of unweighted graph edges and not automatically the forward upstreamness measure of other authors. For fixed nonnegative final demand $y$, $x=Ly$ and $\mathbf 1^\top x=T^\top y$.

Partition industries into a domestic set $D$ and foreign set $F$. Put $B=A_{DD}$, $P=(I-B)^{-1}$ and $p^\top=\mathbf 1_D^\top P$. Productivity of $B$ follows from $\rho(B)\le\rho(A)$. The domestic-only multiplier $p_j$ counts only paths whose stages have not yet crossed out of $D$; it must not be confused with $\mathbf 1_D^\top L_{DD}$, which counts all domestic requirements induced by domestic final demand, including paths that leave and return.

For $j\in D$, write

$$g_j=T_j,\quad h_j=(\mathbf 1_D^\top L_{DD})_j,\quad f_j=(\mathbf 1_F^\top L_{FD})_j,\quad e_j^{\mathrm{post}}=g_j-p_j.$$

Then $g_j=h_j+f_j$, $h_j\ge p_j$, and $e_j^{\mathrm{post}}=f_j+(h_j-p_j)$. The bold coordinate basis vector $\boldsymbol e_j$ below is distinct from the scalar post-exit depth. When all column sums of $A$ are at most one, the nonnegative walk weights admit an absorbing-chain interpretation (the residual column mass terminates a path). Productivity alone suffices for the weighted-path algebra; it does not imply substochasticity.

All comparisons hold at a common classification, orientation and valuation. In an empirical table, negative transactions can have legitimate accounting meanings; the nonnegative model is not automatically applicable to those entries. Validate the coefficient matrix and nonnegative final-demand weights actually used, and check any separate full-table probability construction independently. Signed accounting data must not be silently clipped. Depth at current prices is a value-based quantity, not a physical count of production stages.

## 3. The single-buyer displacement theorem

Let $j,d\in D$ and $f\in F$, and let $0<\varepsilon\le a_{dj}$. Consider the replacement of a domestic coefficient by an equal foreign coefficient:

$$A'=A+\varepsilon(\boldsymbol e_f-\boldsymbol e_d)\boldsymbol e_j^\top.$$

Assume $A'$ is productive. Primes denote all quantities recomputed in the new system. Every column sum is unchanged, so this isolates a change in supplier allocation from a change in direct intermediate-input intensity. It does not establish that the suppliers are technically substitutable in a real economy.

**Theorem 1 (exact finite displacement).** The following identities hold:

$$T'^\top-T^\top=\varepsilon(T_f-T_d)\boldsymbol e_j^\top L'.$$

$$p'^\top-p^\top=-\varepsilon p_d\boldsymbol e_{j,D}^\top P'.$$

Here $\boldsymbol e_{j,D}$ is the coordinate vector restricted to $D$. Consequently:

- Global depth increases at precisely the buyers $k$ for which $T_f>T_d$ and $L'_{jk}>0$; if $T_f<T_d$ it decreases on the same support; if $T_f=T_d$ it is unchanged everywhere.
- Domestic pre-exit depth decreases at every domestic buyer $k$ for which $P'_{jk}>0$. In particular, the affected buyer $j$ always has a strictly lower pre-exit depth.
- If $T_f>T_d$, the affected buyer has strictly greater global depth and strictly smaller domestic pre-exit depth. The same holds for any nonnegative fixed domestic final-demand bundle that induces strictly positive pre-exit output of buyer $j$.

**Proof.** The resolvent identity gives $L'-L=L(A'-A)L'$. Premultiplication by $\mathbf1^\top$ yields the first equation. The domestic perturbation is $B'-B=-\varepsilon\boldsymbol e_{d,D}\boldsymbol e_{j,D}^\top$; applying the same identity to $P$ gives the second. Both inverses are nonnegative; $p_d\ge1$ and their diagonal entries are at least one. These facts imply all sign claims. When a domestic demand bundle has positive pre-exit exposure to $j$, its global exposure is also positive, since the global paths contain every pre-exit path. $\square$

### 3.1 Finite changes, feedback and exposed buyers

The perturbation is rank one. Sherman–Morrison moreover gives

$$\boldsymbol e_j^\top L'=\frac{\boldsymbol e_j^\top L}{1-\varepsilon(L_{jf}-L_{jd})}.$$

The denominator is positive: by the determinant lemma it equals $\det(I-A')/\det(I-A)$, and both determinants are positive for productive nonnegative matrices (each real eigenvalue has modulus less than one and complex eigenvalues occur in conjugate pairs). Thus the response sign is determined by the baseline depth contrast, and the reachability support of row $j$ does not change. The entire nonnegative line segment between these endpoints is productive: the determinant is affine and nonzero along this rank-one segment, and a crossing of spectral radius through one would force a zero determinant. This argument is specific to this rank-one perturbation, not arbitrary convex combinations of productive matrices.

The denominator accounts for feedback into the changed buyer. For infinitesimal changes it tends to one. A finite transfer cannot generally be assessed by multiplying the baseline derivative by the transfer size.

The dual supplier score $L\mathbf1$, corresponding to R-004's anti-trophic quantity for uniform final-product weights, responds by

$$L'\mathbf1-L\mathbf1=\varepsilon(\boldsymbol e_j^\top L'\mathbf1)L(\boldsymbol e_f-\boldsymbol e_d).$$

Its componentwise signs need not coincide: upstream suppliers can gain or lose requirements from the same substitution. Uniform final-product weights are a convention; use $y$ instead of $\mathbf1$ when actual final demand is intended.

### 3.2 A fixed-bundle interpretation

For $y\ge0$ supported on $D$, set $x'_j=(L'y)_j$ and $z'_j=(P'y_D)_j$. The global change is $\varepsilon(T_f-T_d)x'_j$ and the domestic pre-exit change is $-\varepsilon p_d z'_j$. Dividing by $\mathbf1^\top y>0$ gives changes in mean depth on a common demand bundle. This is not GDP growth. Changing $y$ simultaneously requires an additional decomposition.

## 4. The post-exit criterion

The identity $L=I+LA$, restricted to domestic columns, implies

$$L_{:,D}=J_DP+L_{:,F}A_{FD}P,$$

where $J_D$ embeds domestic coordinates into the full system. The first term collects domestic-only paths, the second collects paths at and following their first exit into $F$. Thus

$$e^{\mathrm{post}\top}=T_F^\top A_{FD}P.$$

In particular, the post-exit quantity includes foreign output *and* any later domestic re-entry, and is not equivalent to foreign value added.

**Corollary 2 (a displacement criterion for post-exit depth).** For a fixed domestic demand bundle,

$$\Delta E=\varepsilon[(T_f-T_d)x'_j+p_dz'_j],\qquad E=(T_D^\top-p^\top)y_D.$$

If $x'_j>0$, let $r=z'_j/x'_j\in[0,1]$, the fraction of buyer $j$'s induced gross requirements that is reached before first exit. Then

$$\Delta E>0\quad\Longleftrightarrow\quad T_f-T_d>-p_dr.$$

The equality gives the exact zero-change boundary. A shallower foreign supplier may still increase post-exit depth if the loss in global depth is smaller than the domestic pre-exit contraction. Conversely, sufficiently large global contraction may reduce the post-exit quantity even as direct imports increase. If $x'_j=0$ both exposures vanish and all three depth changes on this bundle are zero.

**Proof.** Subtract the two equations of Theorem 1 evaluated on the bundle; $0\le z'_j\le x'_j$ follows from nonnegative path inclusion. $\square$

This is an accounting threshold on an explicitly defined comparative-static experiment. It is not a threshold on economic risk or a claim that import substitution is desirable.

## 5. Simultaneous displacement

Suppose a collection of domestic buyers $j_\ell\in D$ reallocates coefficients from domestic suppliers $d_\ell$ to foreign suppliers $f_\ell$, with nonnegative transfer sizes $\varepsilon_\ell$:

$$A'-A=\sum_\ell\varepsilon_\ell(\boldsymbol e_{f_\ell}-\boldsymbol e_{d_\ell})\boldsymbol e_{j_\ell}^\top.$$

Assume sufficient baseline mass in each subtracted coefficient for $A'\ge0$ and productivity of both endpoints. For fixed $y\ge0$ supported on $D$, the same resolvent calculation gives:

$$\Delta G=\sum_\ell\varepsilon_\ell(T_{f_\ell}-T_{d_\ell})x'_{j_\ell},$$

$$\Delta P_y=-\sum_\ell\varepsilon_\ell p_{d_\ell}z'_{j_\ell},$$

$$\Delta E=\Delta G-\Delta P_y.$$

Here $G=T^\top y$ and $P_y=p^\top y_D$. Each term is an exact baseline-depth contrast weighted by final-system buyer exposure; this is a single endpoint identity, not a sequence of linear approximations. The individual allocation of a net coefficient change to supplier pairs can be non-unique, but the summed identity follows from $T^\top(A'-A)L'y$ independently of that allocation.

**Corollary 3.** Domestic pre-exit depth is componentwise nonincreasing. If every transfer is toward a weakly deeper baseline supplier, global depth is componentwise nondecreasing, and is strictly increasing for every demand bundle exposed to at least one strict positive contrast. The sign of global depth in the mixed-contrast case is determined by the exposure-weighted sum, not by the number of displaced suppliers. The domestic decline is strict on bundles having positive pre-exit exposure to any positive transfer.

### 5.1 A limiting case: equal direct intensity

If $\mathbf1^\top A=c\mathbf1^\top$ for constant $0\le c<1$, then $T^\top=(1-c)^{-1}\mathbf1^\top$. Every intensity-preserving productive rearrangement has the same global depth. The domestic pre-exit contraction can nevertheless be strict. Heterogeneity of baseline supplier depth is therefore indispensable for the strict global increase in Theorem 1. This gives a simple bridge back to NR-002: fixed simple margins may constrain global scalars severely while labelled pathways still change.

## 6. Three exact examples

In each example industries $d,j$ are domestic, $f$ is foreign (and $g$ is an additional foreign industry in the third example). A transfer of $1/4$ from $d$ to $f$ in buyer $j$ preserves every intermediate-input column sum. Final demand is one unit of $j$. All column sums are less than one, hence productivity is immediate.

### A. Global deepening with domestic pre-exit contraction

For the order $(d,j,f)$,

$$A=\begin{pmatrix}1/4 & 1/2 & 0\\0&0&0\\0&0&3/4\end{pmatrix}.$$

$T_d=4/3$, $T_f=4$. Global depth increases from $5/3$ to $7/3$, while domestic pre-exit depth falls from $5/3$ to $4/3$. Post-exit depth rises from zero to one.

### B. Domestic activity can rise despite pre-exit contraction

Now take

$$A=\begin{pmatrix}0&1/2&0\\0&1/4&3/8\\0&0&1/2\end{pmatrix}.$$

The foreign supplier itself purchases from the domestic buyer. Initially, all output induced by final demand for $j$ is domestic. The replacement creates a path that leaves and returns. The result is:

| Measure | Baseline | After substitution |
|---|---:|---:|
| Global depth | $2$ | $28/9$ |
| Domestic pre-exit depth | $2$ | $5/3$ |
| All domestic requirements | $2$ | $20/9$ |
| Foreign requirements | $0$ | $8/9$ |
| Post-exit depth | $0$ | $13/9$ |

The total domestic requirements rise while pre-exit depth falls; the distinction is not semantic.

### C. Increasing direct imports can reduce post-exit depth

For the order $(d,j,f,g)$, let

$$A=\begin{pmatrix}0&1/2&0&0\\0&0&0&0\\0&0&0&0\\3/4&0&0&3/4\end{pmatrix}.$$

Initially $j$ purchases domestically from $d$, whose own inputs have long foreign paths through $g$. Transferring part of that coefficient directly to shallow foreign supplier $f$ increases $j$'s direct import share yet reduces global depth from $3$ to $9/4$, domestic pre-exit depth from $3/2$ to $5/4$, and post-exit depth from $3/2$ to $1$. Direct imported expenditure and the total requirements outside a domestic prefix are different objects.

## 7. An attribution calculus for historical comparisons

The preceding substitution theorems are designed experiments; actual table changes include other mechanisms. For arbitrary productive comparable endpoints $A,A'$ and fixed $y$, the exact identity is

$$\Delta G=T^\top(A'-A)L'y.$$

Set $c_j=\sum_i a_{ij}$ and, when $c_j>0$, $s_{ij}=a_{ij}/c_j$. The change in each nonzero-intensity column has the exact symmetric identity

$$a'_{:j}-a_{:j}=\bar s_{:j}(c'_j-c_j)+\bar c_j(s'_{:j}-s_{:j}),$$

where bars denote arithmetic endpoint means. At a zero-intensity endpoint choose its unobserved routing shares equal to those at the nonzero endpoint; then its change is assigned entirely to intensity. If both intensities are zero, choose the same arbitrary probability vector at both. This convention is explicit rather than a discovery of unobserved suppliers. The second term sums to zero across suppliers, whereas the first sums to the intensity change. Plugging each term into the resolvent identity yields an exact two-part decomposition at fixed demand.

One can further partition routing changes into geographic versus within-geography changes by defining group shares and conditional within-group shares, with the same care at zero groups. Pairing gains and losses across industries is not uniquely identified; attribution to a specific transfer mechanism requires explicit allocation assumptions. A symmetric endpoint version averages the two exact resolvent identities $L'-L=L(A'-A)L'=L'(A'-A)L$; alternative decomposition conventions should be reported, not regarded as invariant causal contributions.

If demand changes too, an exact separate split is

$$T'^\top y'-T^\top y=\overline T^\top(y'-y)+(T'-T)^\top\overline y.$$

For mean depth, use normalized bundles before applying this formula; if normalizing signed final demand is not meaningful, do not use a probability interpretation.

### Proposed empirical test (not yet run)

1. Freeze a common industry/country concordance and valuation, data eligibility and table-source exclusions before calculating outcomes. Identify negative values in the coefficient matrix and in the chosen weights; treat signed observations separately rather than automatically excluding a valid nonnegative submatrix solely due to an unrelated accounting adjustment.
2. Compare matched-country years, report fixed-demand gross, pre-exit, all-domestic, foreign and re-entry requirements separately. Distinguish fixed weights from actual final-demand changes.
3. Apply the exact routing/intensity decomposition, then a documented geographic split. Verify endpoint reconstruction, report changes under alternate attribution conventions and sector aggregation, and assess current-price versus volume measures where comparable.
4. In the Canadian historical case, test whether a decrease in domestic pre-exit depth coexists with nondecreasing global depth and whether the routing component is consistent with outward displacement. Report other countries and source discontinuities too. The experiment is descriptive, not evidence that NAFTA caused the change.
5. Construct feasible *matrix* counterfactual substitutions matched by product category; test the theorem and its predicted sign against exact endpoint recomputation. Do not interpret coefficient-level counterfactuals as evidence of genuine real-world supplier substitutability (see NR-004 and R-003).

## 8. What has been established, and what has not

The positive result is a family of exact comparative-static sign and attribution identities with a specified domain. It distinguishes global deepening from domestic pre-exit contraction at fixed direct intensity and gives a measurable threshold for post-exit depth. Neither AMI nor a GDP growth regression is needed.

These are consequences of familiar resolvent and rank-one inverse identities; the research contribution to assess is the boundary-aware formulation, its implications for the observed trophic phenomenon, and the empirical test. We make no novelty claim pending a thorough comparison with existing work on coefficient changes and production lengths. The closest starting points are:

- Sonis, M. and Hewings, G. J. D. (1992). [Coefficient Change in Input–Output Models: Theory and Applications](https://doi.org/10.1080/09535319200000013), *Economic Systems Research* 4(2), 143–158. Direct prior art for coefficient changes, fields of influence and multiple-column effects.
- Dietzenbacher, E. and Los, B. (1998). [Structural Decomposition Techniques: Sense and Sensitivity](https://doi.org/10.1080/09535319800000023), *Economic Systems Research* 10(4), 307–324. Prior art on nonunique attribution and polar decompositions.
- Antràs, P., Chor, D., Fally, T. and Hillberry, R. (2012). [Measuring the Upstreamness of Production and Trade Flows](https://doi.org/10.1257/aer.102.3.412), *American Economic Review* 102(3), 412–416. Compare the forward-looking distance-to-final-use perspective with the backward requirements used here.
- Wang, Z., Wei, S.-J., Yu, X. and Zhu, K. (2017). [Characterizing Global Value Chains: Production Length and Upstreamness](https://doi.org/10.3386/w23261), NBER Working Paper 23261. Multiregional production-length decompositions by value-added border-crossing paths; compare definitions rather than treating the measures as identical.

The initial literature check is based on publication records and abstracts, not an exhaustive full-text priority review. The mathematical results hold under their assumptions; they do not identify welfare, resilience, production feasibility, employment loss, physical volumes, or the causal effects of a trade agreement.

**Open questions.** Which boundary decompositions are invariant under refinements of sector classification? Can matched flow-level microdata specify economically feasible substitutions and identify alternative routing at realistic resolution? How tightly can the post-exit changes be bounded when prices and supplier allocation are only partially identified? How does the dual response interact with production clutters and constraints? These questions link the present positive result to the combinatorial research programme without treating an accounting identity as a complete theory.

## Verification and status

Run `python check.py` with Python 3 and SymPy (tested with 1.14.0). The script checks all three rational examples and randomly generated productive nonnegative systems using exact rational arithmetic, including rank-one feedback, simultaneous substitutions, first exit, post-exit threshold, uniform intensities and endpoint decompositions. These are sanity and regression checks supplementary to the algebraic proofs, not an empirical replication or independent mathematical review.
