# CN-006 — Leontief systems and nonnegative matrices

**Working teaching note · 21 December 2026.** Mathematical background for R-004 and EXP-001/002. The first-exit and displacement derivations below are research-facing applications of standard matrix and Markov-chain tools; no priority or causal empirical claim is made.

Prerequisites: basic linear algebra and probability, [CN-003 — Convexity, linear programming and production possibilities](../CN-003-convexity-and-production/README.md), and [CN-004 — Markov chains and network dynamics](../CN-004-markov-chains-and-network-dynamics/README.md).

Related research: [R-004 — Dual trophic structure](../../results/R-004-dual-trophic-structure/README.md), [NR-003](../../negative-results/NR-003-classification-dependence/README.md), [NR-004](../../negative-results/NR-004-production-flexibility/README.md), [EXP-001](../../experiments/EXP-001-lrwiod-national-depth/README.md), [EXP-002](../../experiments/EXP-002-lrwiod-global-depth/README.md).

## 1. Why input-output matrices?

A national input-output table records money-valued exchanges among industries. A multiregional table additionally identifies the supplying country or region. Its Leontief inverse gives the direct and indirect requirements implied by a fixed coefficient system.

The programme's motivating question is whether a domestic economy can appear to become less interconnected when its supply chains actually extend abroad. We will show precisely how to distinguish domestic-only requirements, foreign stages, and domestic stages reached through foreign suppliers. We also distinguish a transaction table from a feasible production technology: NR-004 shows that the former does not, by itself, identify the latter.

A Leontief system is a useful model, not a general assertion that producers cannot substitute inputs or that all monetary flows represent physical material.

## 2. Accounting convention and the coefficient system

All vectors are columns unless transposed; $\mathbf{1}$ denotes an all-ones vector of the appropriate dimension. Index $i$ is a supplier and $j$ is a buyer.

Let $Z_{ij}\geq0$ denote intermediate purchases from $i$ by $j$, $x_i>0$ sector gross output, and $f_i$ net final demand. For a closed accounting system,

$$x=Z\mathbf{1}+f.$$

Set $D_x=\operatorname{diag}(x)$ and define $A=ZD_x^{-1}$. Then $A_{ij}=Z_{ij}/x_j$ is the direct requirement from supplier $i$ per unit of buyer $j$'s output. Thus

$$x=Ax+f.$$

Products, industries, imports, inventory changes and value added must be treated consistently with the accounting convention. In a domestic-only model, imports are external primary inputs in the upstream-walk interpretation; in a world model, imported intermediate inputs can be supplied by explicit foreign nodes.

The **Leontief inverse** is $L=(I-A)^{-1}$, when it exists. In the fixed linear demand-driven model, an additional final demand $y$ generates the gross requirement vector $Ly$. This is a counterfactual within the specified coefficient model, not a theorem of observed economic behaviour or a capacity-feasibility result.

## 3. Productive nonnegative matrices and the resolvent

For a square matrix $A\geq0$, write $\rho(A)$ for its spectral radius. The finite-dimensional Perron–Frobenius theory gives a nonnegative eigenvector at $\rho(A)$; for irreducible $A$ with $\rho(A)>0$, the eigenvector is strictly positive. Irreducibility is not required for the inverse formulas below.

A productive system in this note means $\rho(A)<1$. Then the Neumann series converges:

$$L=I+A+A^2+\cdots\geq0.$$

Proof: since every eigenvalue of $A$ has modulus below one, $A^k\to0$ (e.g. via Jordan form). Multiply the partial sum by $I-A$ to obtain $I-A^{k+1}$ and pass to the limit. Each summand is entrywise nonnegative. Conversely, if there is $z>0$ with $Az<z$ componentwise, then $D_z^{-1}AD_z$ has every row sum strictly below one; its infinity operator norm is below one, hence $\rho(A)<1$. If $\rho(A)<1$, $z=L\mathbf{1}>0$ satisfies $Az=z-\mathbf{1}<z$. These give a simple equivalent positive-vector test.

A sufficient condition for productivity is $\max_j\sum_i A_{ij}<1$ (positive leakage from every column). In a nonnegative column-substochastic system with some column sums equal to one, productivity requires eventual leakage; for example a closed nonleaking communicating class has spectral radius one. Do not infer productivity merely from invertibility: $I-A$ can be invertible with an inverse containing negative entries when $\rho(A)>1$.

Likewise, if $0\leq B\leq A$ and $\rho(A)<1$, then $B^k\leq A^k$ by induction; hence $(I-B)^{-1}\leq (I-A)^{-1}$. In particular a principal submatrix is productive. These monotonicity statements apply at the coefficient level, not to an arbitrary change in nominal output or final demand.

The entries of $A^k$ sum products of coefficients along length-$k$ upstream paths (with repeated vertices allowed). An individual entry need not be a probability unless the model meets additional assumptions.

## 4. Backward and forward linkage, depth and the upstream walk

Define

$$T=L^\top\mathbf{1},\qquad U=L\mathbf{1}.$$

$T_j$ is the sum of the total requirements from all suppliers to satisfy one unit of final demand at buyer $j$; $U_i$ sums the reaction of supplier $i$ to unit demand at each of the sectors. The row/column distinction is the basis of the dual trophic structure in R-004.

They satisfy

$$T=\mathbf{1}+A^\top T,\qquad U=\mathbf{1}+AU.$$

Their totals agree ($\mathbf{1}^\top T=\mathbf{1}^\top U$), but attached to sector identities they can behave very differently. Even on the same set of labels, high backward requirements and high forward exposure are not the same property.

When $x=Lf$,

$$f^\top T=\mathbf{1}^\top Lf=\mathbf{1}^\top x.$$

Thus if $f\geq0$ and $\mathbf{1}^\top f>0$, the final-demand-weighted mean of $T$ equals gross output divided by final demand. This is not the output-weighted mean of $T$ in general. Let $B=D_x^{-1}Z=D_x^{-1}AD_x$ be the row-normalized allocation coefficients (the Ghosh convention). Its inverse is $(I-B)^{-1}=D_x^{-1}LD_x$. The vector $\mathrm{Up}=D_x^{-1}Lx$ is the row sum of that inverse, and $x^\top T=x^\top\mathrm{Up}=\mathbf{1}^\top Lx$. This is an accounting identity; a causal supply-driven reading of the Ghosh inverse requires separate assumptions.

### An operational interpretation of depth

Suppose $A\geq0$ has column sums at most one and $\rho(A)<1$. Regard $A_{ij}$ as the probability that an upstream walk from buyer $j$ continues to supplier $i$. With remaining probability $1-\sum_iA_{ij}$ the walk terminates (external/primary inputs). The matrix of transient transitions in the row convention of CN-004 is $Q=A^\top$.

Starting at $j$, the probability of still visiting an industry at step $k$ is $\mathbf{1}^\top A^ke_j$. Counting the starting industry as one stage, the expected number of visits before termination is the sum of these survival probabilities:

$$E_j N=\sum_{k\geq0}\mathbf{1}^\top A^ke_j=T_j.$$

This is an exact probabilistic interpretation under the stated assumptions. It is a walk on the coefficients, not the literal observed itinerary of a unit of material, nor a count of distinct establishments. If column sums exceed one, the inverse may still be valid but this probability interpretation is not.

In national tables, the domestic-only system terminates when an imported intermediate supplier would be reached. In world tables the walk can continue through the foreign block. This provides the bridge between matrices and production-stage displacement.

## 5. Domestic and global blocks

Split the set of industries into a domestic set $D$ and its complement $F$. With the supplier-as-row convention,

$$A=\begin{pmatrix}A_{DD}&A_{DF}\\A_{FD}&A_{FF}\end{pmatrix}.$$

$A_{FD}$ describes foreign inputs purchased by domestic buyers; $A_{DF}$ is the reverse direction. Let

$$L_D=(I-A_{DD})^{-1},\qquad L_F=(I-A_{FF})^{-1},\qquad L=(I-A)^{-1}.$$

Here $L_F$ restricts the walk to the foreign set (all other countries collectively, if $D$ denotes one country). It is not the foreign block of $L$.

For a unit of final demand at domestic industry $j$, define the following quantities:

- Domestic-only depth $T_j^d=\mathbf{1}_D^\top L_De_j$: upstream paths never leave $D$.
- Domestic-located stages $S_{D,j}=\mathbf{1}_D^\top L_{DD}e_j$: all domestic visits, including visits reached through foreign suppliers.
- Foreign-located stages $S_{F,j}=\mathbf{1}_F^\top L_{FD}e_j$: every foreign visit, no matter how reached.
- Global depth $T_j^g=S_{D,j}+S_{F,j}$.

The nonnegative difference $S_{D,j}-T_j^d$ counts additional domestic visits on paths having left $D$ earlier. It is a round-trip-stage measure, not the count of actual closed paths or of returning material. In particular a foreign supplier may use a different domestic industry than the starting buyer.

### Block resolvent identity

For domestic final demand $y\geq0$, let $z=L\binom{y}{0}$ be global requirements. Then

$$z_D=y+A_{DD}z_D+A_{DF}z_F,\quad z_F=A_{FD}z_D+A_{FF}z_F.$$

Eliminating $z_F=L_FA_{FD}z_D$ gives

$$L_{DD}=(I-A_{DD}-A_{DF}L_FA_{FD})^{-1},\quad L_{FD}=L_FA_{FD}L_{DD}.$$

The additional effective domestic coefficient matrix $A_{DF}L_FA_{FD}$ records an upstream exit, possible foreign stages, and re-entry into $D$.

Let $K=L_DA_{DF}L_FA_{FD}$. Productive nonnegative $A$ implies $\rho(K)<1$: with $w=L\mathbf{1}>0$, the block equations give

$$w_D=L_D(\mathbf{1}_D+A_{DF}L_F\mathbf{1}_F)+Kw_D>Kw_D.$$

The positive-vector test in Section 3 proves the claim. Consequently

$$L_{DD}=(I-K)^{-1}L_D=L_D+KL_D+K^2L_D+\cdots.$$

The extra terms account for successive excursions into $F$ and back. This yields the exact domestic round-trip identity

$$L_{DD}-L_D=L_DA_{DF}L_FA_{FD}L_{DD}\geq0.$$

A geographic decomposition sums over locations, not necessarily over economic ownership or product origin in a physical sense. Paths in this accounting model may visit several foreign regions.

## 6. A first-exit identity for displaced depth

This identity is particularly useful when interpreting the empirical movement in Canada around 1990–1995. Let $T_D^g$ and $T_F^g$ denote the corresponding subvectors of $T^g=L^\top\mathbf{1}$.

**Proposition (first-exit depth decomposition).** For any productive nonnegative system with the preceding block convention,

$$\boxed{T_D^g-T^d=L_D^\top A_{FD}^\top T_F^g.}$$

Proof: the domestic part of the global depth recursion is

$$T_D^g=\mathbf{1}_D+A_{DD}^\top T_D^g+A_{FD}^\top T_F^g.$$

Subtract $T^d=\mathbf{1}_D+A_{DD}^\top T^d$ and solve for the difference. Equivalently, every path not wholly contained in $D$ has a unique first exit via an $A_{FD}$ edge; concatenate its domestic prefix (summed by $L_D$), its exit edge, and the global tail beginning in $F$.

No probabilistic interpretation is needed for the algebraic identity. Under the column-substochastic assumptions of Section 4, define

$$E=A_{FD}L_D,\qquad h_j=\mathbf{1}_F^\top Ee_j.$$

$E_{ij}$ is the probability of first exiting through foreign industry $i$ when starting at domestic buyer $j$, and $h_j\in[0,1]$ is the probability of ever leaving $D$ before the walk terminates. When $h_j>0$,

$$T_j^g-T_j^d=h_j\,\sum_{i\in F}\frac{E_{ij}}{h_j}T_i^g.$$

The second factor is the conditional expected remaining global length from the first foreign visit (including that visit). Thus excess depth has two distinct mechanisms: a greater chance of exiting the boundary, or a longer expected tail after exit. This separation is useful even when the same difference in global and domestic depth is observed for two economies.

It also gives direct bounds:

$$h_j\min_{i\in F} T_i^g\leq T_j^g-T_j^d\leq h_j\max_{i\in F} T_i^g.$$

If $h_j=0$, all extra depth is zero and the conditional tail length is undefined. The first-exit probability is **not** the foreign share of visits; the latter weights the number of foreign visits rather than whether the path ever leaves. Nor is the excess depth just the foreign-located stages: domestic re-entry can contribute.

### Worked example: first exits versus foreign-located stages

Take one domestic and one foreign sector, with

$$A=\begin{pmatrix}1/5&1/4\\1/3&1/5\end{pmatrix},
\qquad L=\frac1{167}\begin{pmatrix}240&75\\100&240\end{pmatrix}.$$

The domestic-only depth is $5/4$, global depth of the domestic sector is $340/167$, and foreign-located stages are $100/167$. The first-exit probability is $(1/3)(5/4)=5/12$. Foreign global depth is $315/167$, so the total excess is $(5/12)(315/167)=525/668$. Of this, $400/668$ is foreign-located and $125/668$ is additionally domestic-located via a foreign excursion. Both appear in the global-minus-domestic difference.

## 7. Exact perturbation and geographical displacement

A comparison of two productive nonnegative coefficient systems $A,A'$ admits an exact identity. Write $\Delta A=A'-A$, $L'=(I-A')^{-1}$. Multiplying by the two inverse matrices proves the resolvent identities

$$L'-L=L\Delta A L'=L'\Delta A L.$$

Hence

$$T'^\top-T^\top=T^\top\Delta A L'.$$

If every entry of $T^\top\Delta A$ is nonnegative, then $T'\geq T$ componentwise. This is only a sufficient condition in general. It compares **depth-weighted** changes in coefficients, not just totals.

### Proposition (single-buyer reallocation)

Suppose only the column for domestic buyer $j$ changes, so $\Delta A=\delta e_j^\top$, where both $A$ and $A'$ remain productive. Then

$$T'^\top-T^\top=(T^\top\delta)e_j^\top L'.$$

Thus all nonzero changes to global depth have the sign of the single scalar $T^\top\delta$, and the changed buyer's own depth changes strictly when it is nonzero, since $L'_{jj}\geq1$. This is an exact finite reallocation result, not just a differential approximation.

In particular, suppose an amount $m>0$ of the buyer's coefficient is transferred from domestic suppliers to foreign suppliers, with $\delta_D\leq0$, $\delta_F\geq0$, and $\mathbf{1}^\top\delta=0$. The domestic block decreases entrywise, so domestic-only depths weakly decrease by monotonicity in Section 3. For buyer $j$ the decrease is strict whenever some domestic coefficient is removed; the first-order path sum already decreases and all higher-order terms are nonincreasing.

Let $\bar T_{\rm removed}$ and $\bar T_{\rm added}$ be the initial global depths averaged using the masses of the removed and added coefficients. Then

$$T^\top\delta=m(\bar T_{\rm added}-\bar T_{\rm removed}).$$

If $\bar T_{\rm added}>\bar T_{\rm removed}$, the changed buyer's global depth increases strictly while its domestic-only depth decreases strictly, even though its total direct input coefficient is unchanged. Any other buyer that can reach $j$ in the new upstream system also gains global depth.

This is a sufficient constructive mechanism for the displacement pattern motivated by R-004. It does not assert that historical changes are single-column, or that a monetary coefficient reallocation identifies a causal factor in trade liberalisation.

### Worked example: deeper global production, shallower domestic production

Let

$$A=\begin{pmatrix}2/5&0\\1/10&7/10\end{pmatrix},\quad
A'=\begin{pmatrix}3/10&0\\1/5&7/10\end{pmatrix}.$$

The domestic buyer's direct input sum remains $1/2$. Its domestic-only depth falls from $5/3$ to $10/7$, while its global depth rises from $20/9$ to $50/21$. Foreign global depth is $10/3$ in both systems.

The transferred amount is $1/10$. Initially the foreign sector is deeper than the domestic one; $T^\top\delta=(1/10)(10/3-20/9)=1/9$. The exact identity gives the domestic buyer's global depth increase $(1/9)(10/7)=10/63$. Both systems satisfy the upstream-walk probability assumptions.

## 8. Aggregation and valuation

The observed coefficient matrix depends on how production is classified and valued. NR-003's warning applies just as strongly to path-based quantities as to entropy.

### Sector aggregation

Let $S$ be an incidence matrix mapping fine industries to nonempty aggregate sectors, $\bar x=Sx>0$, and $\bar Z=SZS^\top$. Define the within-block output weight matrix

$$W=D_xS^\top D_{\bar x}^{-1},\quad SW=I,\quad \bar A=S A W.$$

The observed accounting identity $\bar x=\bar A\bar x+Sf$ is exact. If the fine and aggregate systems are productive, a stronger sufficient condition for all path-level aggregates to commute with the Leontief inverse is $SA=\bar A S$:

$$S A^k=\bar A^k S,\qquad SL=\bar L S.$$

This is the column-convention analogue of strong lumpability from CN-004 (with the termination probability consistent within every block in the substochastic case). Since $\mathbf{1}_n^\top=\mathbf{1}_m^\top S$, total depth of each fine sector then equals the depth of its aggregate sector.

In general the inverse of the aggregated coefficients is not the aggregation of the inverse: $\bar L\ne SLW$. For example take $A=\left(\begin{smallmatrix}0&1/2\\0&0\end{smallmatrix}\right)$ and $x=(1,1)^\top$. Combining both industries produces $\bar A=1/4$, $\bar L=4/3$, whereas $SLW=5/4$. Nevertheless the final-demand-weighted mean depth, equal to gross output/final demand, is exactly invariant under summing the table. This illustrates how an accounting aggregate can be preserved while paths and individual depths change.

### Relative price changes

In a one-product-per-sector idealisation, let $C$ be fixed physical requirements and $D_p=\operatorname{diag}(p_i)$ the positive vector of product prices. Monetary coefficients are

$$A(p)=D_p C D_p^{-1},\quad L(p)=D_p(I-C)^{-1}D_p^{-1}.$$

Changing relative prices gives a diagonal similarity transformation, preserving the spectrum in this ideal model. But depth $T(p)=L(p)^\top\mathbf{1}$ is not generally invariant. Uniform price rescaling cancels; relative price rescaling does not. For instance $C_{12}=1/2$ is the sole nonzero entry, giving depth of buyer 2 equal to $3/2$ at equal prices. Raising the supplier-to-buyer price ratio to $3/2$ gives $A_{12}=3/4$ and depth $7/4$ with the same physical coefficient.

Real statistical tables aggregate heterogeneous goods, valuations, margins and deflators. They need not obey a single diagonal-similarity revaluation. Previous-year-price tables enable a well-defined *accounting* split of annual index changes into price and volume terms, but chained contributions are not a single constant-base-price table. When price and volume contributions covary, a ratio of component variances is not an additive share of total variance. Always state price basis, classification, and source discontinuities in empirical comparisons.

## 9. Exercises (with solutions)

1. **Productivity.** Let $A\geq0$ and $Ax<x$ for some $x>0$. Prove $L\geq0$.  
   **Solution.** The weighted infinity norm of $D_x^{-1}AD_x$ is strictly below one. Thus $\rho(A)<1$, and the Neumann series is entrywise nonnegative.

2. **The direction of the coefficient matrix.** If $Z_{ij}=20$ and $x_j=100$, what is $A_{ij}$ and what is the direction of the corresponding upstream walk?  
   **Solution.** $A_{ij}=0.2$, going from buyer $j$ to supplier $i$, i.e. the reverse of the supplier-to-buyer transaction edge. The transient row-stochastic convention uses $A^\top$ plus termination.

3. **Two kinds of mean depth.** Show the final-demand-weighted mean of $T$ equals aggregate gross output divided by final demand.  
   **Solution.** $f^\top T=f^\top L^\top\mathbf{1}=(Lf)^\top\mathbf{1}=\mathbf{1}^\top x$. Divide by $\mathbf{1}^\top f$. Output weighting is a different mean.

4. **First departure.** Show that $E=A_{FD}L_D$ is column-substochastic if $A$ is.  
   **Solution.** Use $\mathbf{1}_F^\top A_{FD}\leq\mathbf{1}_D^\top(I-A_{DD})$, multiply by $L_D\geq0$ and obtain $\mathbf{1}_F^\top E\leq\mathbf{1}_D^\top$.

5. **No returning paths.** If $A_{DF}=0$, show domestic-located stages equal domestic-only depth. Is the global depth necessarily the domestic depth?  
   **Solution.** The block resolvent reduces to $L_{DD}=L_D$, but $L_{FD}=L_FA_{FD}L_D$ may be positive. Global depth includes those foreign visits.

6. **Reallocation without a depth change.** In Section 7, suppose the added and removed weighted supplier depths are equal. What happens?  
   **Solution.** $T^\top\delta=0$, so the entire global depth vector is unchanged, though domestic-only depth can decrease, the observed edges change, and the geographic composition of stages can change.

7. **Aggregation and the output-weighted mean.** Compute the fine output-weighted mean in Section 8's two-sector example and compare with aggregate depth.  
   **Solution.** Fine depths are $(1,3/2)$, weighted mean $5/4$; aggregate depth is $4/3$. Fine final demand is $(1/2,1)$, with final-demand-weighted mean $4/3$, as required by the aggregate accounting identity.

8. **The limits of the walk.** Can an input-output matrix prove that foreign suppliers are substitutable, or that a specific domestic sector survives if foreign imports cease?  
   **Solution.** No. A fixed Leontief technology has one model-specific answer, but the transactions need not identify the underlying production feasibility set. See NR-004 and the production-clutter notes.

## 10. Research implications and next questions

- R-004 can distinguish two constructive mechanisms for excess global depth exactly: first-exit propensity and tail depth. Compute each by geography on the same benchmark tables before interpreting the Canadian shift.
- The single-buyer identity gives a finite sufficient mechanism for simultaneous global deepening and domestic shallowing. Develop sharp conditions for simultaneous multibuyer reallocations and admissible coefficient changes, and compare with existing structural decomposition literature before claiming novelty.
- Compare foreign-located stages, first-exit probability, domestic re-entry, Finn cycling measures, and stationary random-walk reciprocal returns. Each is a different statistic under a different path model.
- Test which quantities can be compared under price revaluation or sector aggregation, rather than assuming that an identity of aggregate depth preserves path structure.
- Descriptive displacement around 1990–1995 is not identified as a treaty effect. Canadian annual tables with stable source and classification, together with independently specified trade exposure, are necessary for a more credible empirical design.
- Resilience and discovery depend on available alternatives, capacities, and transformations. They are not identified by the inverse alone.

## Further reading

- R. E. Miller and P. D. Blair, *Input–Output Analysis: Foundations and Extensions* (2nd ed., Cambridge University Press, 2009).
- A. Berman and R. J. Plemmons, *Nonnegative Matrices in the Mathematical Sciences* (classical nonnegative matrix and M-matrix theory).
- J. R. Norris, *Markov Chains* (Cambridge University Press, 1997).
- [R-004](../../results/R-004-dual-trophic-structure/README.md), EXP-001/002 and the related course notes for the programme's conventions and empirical motivation.

The propositions are self-contained derivations. The standard mathematical tools and the literature's potential prior treatments of these applications must be reviewed before any research-priority claim.
