# Mutual information as correlation free energy

Research note R-002 · Working draft for review · 19 December 2026

## Abstract

For a finite classical system at a specified positive temperature, relative entropy to the Gibbs distribution equals excess non-equilibrium Helmholtz free energy in units of $k_B T$. When the energy of a joint system is additive and the two marginal distributions are held fixed, the free-energy increment due to correlations is exactly $k_B T I(X;Y)$. An analogous conditional free-energy identity holds for a nondisturbing observation of a system with unchanged energy function. These established thermodynamic identities give precise conditions under which mutual information has an energetic interpretation. An interaction term changes the correlation comparison; moreover, a fixed endpoint mutual information need not determine time-reversal asymmetry of a Markov flow. The note distinguishes the thermodynamic benchmark from the interpretation of information indices in economic or ecological exchange networks.

## Motivation

The original mesoeconomic programme investigated information-theoretic measures partly because of possible financial and thermodynamic interpretations. R-001 describes the exact log-optimal financial benchmark. The corresponding thermodynamic question is not whether an economy is literally a heat engine, but whether the mathematical terms being compared have a precise interpretation under explicit assumptions.

The author recalls pursuing the beginning of this thermodynamic direction in the earlier investigations, approximately two decades before this note. The identities developed here belong to established equilibrium and information thermodynamics; they are presented as positive benchmarks and boundaries for the programme, not as a claim of historical priority.

It is particularly important to distinguish a **state function** (free energy of a distribution) from a **process quantity** (work or entropy production associated with a specified dynamics). Both can involve relative entropy, but with different reference distributions and different physical meanings.

## Formalization

Let $\Omega$ be a finite set of classical microstates, $\varepsilon:\Omega\to\mathbb R$ a fixed energy function, $T>0$ a temperature parameter and $k_B$ Boltzmann's constant. Let $p$ be a probability law on $\Omega$, and use natural logarithms so that dimensionless Shannon entropy is $H(p)=-\sum_i p_i\log p_i$ with $0\log0=0$. The physical Gibbs-Shannon entropy in this finite model is $k_B H(p)$.

Define the non-equilibrium Helmholtz free-energy functional

$$
\mathcal F_T(p;\varepsilon)=\sum_i p_i\varepsilon_i-k_BT H(p).
$$

For the fixed temperature and energy function let $\beta=(k_BT)^{-1}$ and

$$
Z=\sum_i e^{-\beta\varepsilon_i},\qquad
\pi_i=\frac{e^{-\beta\varepsilon_i}}Z.
$$

This Gibbs distribution is strictly positive on the finite state space. The comparison does not require the actual probability law $p$ to be Gibbs, and it does not by itself specify dynamics or a work-extraction protocol.

## Result: the free-energy interpretation

**Proposition 1 (classical Gibbs variational identity).**

$$
\mathcal F_T(p;\varepsilon)-\mathcal F_T(\pi;\varepsilon)
=k_BT D(p\Vert\pi).
$$

**Proof.** Expand

$$
\begin{aligned}
D(p\Vert\pi)
&=\sum_i p_i\log p_i+\beta\sum_i p_i\varepsilon_i+\log Z\\
&=\beta\mathcal F_T(p;\varepsilon)+\log Z.
\end{aligned}
$$

For $p=\pi$ the divergence vanishes, hence $\mathcal F_T(\pi;\varepsilon)=-k_BT\log Z$. Subtraction gives the result. In particular the nonnegativity of relative entropy proves the Gibbs minimum of this free-energy functional. $\square$

### Correlations at fixed marginals

Let $P$ be a joint distribution for two finite systems $X,Y$, with marginal distributions $r,c$. Suppose their joint energy is additive:

$$
\varepsilon(x,y)=\varepsilon_X(x)+\varepsilon_Y(y).
$$

Using a common temperature, their marginal free energies are defined by their own energy functions.

**Theorem 2 (classical correlation free-energy identity).**

$$
\boxed{\quad
\mathcal F_T(P;\varepsilon)
-\mathcal F_T(r;\varepsilon_X)
-\mathcal F_T(c;\varepsilon_Y)
=k_BT I(X;Y).
\quad}
$$

Equivalently $\mathcal F_T(P;\varepsilon)-\mathcal F_T(rc^\mathsf T;\varepsilon)=k_BT I(X;Y)$.

**Proof.** Additivity makes the joint expected energy the sum of marginal expected energies. In the free-energy difference these terms cancel, leaving

$$
k_BT\big[H(r)+H(c)-H(P)\big]=k_BT I(X;Y).
$$

For the product law the same energy identity and entropy additivity give the second equality. $\square$

Thus if the margins and additive energy function are fixed, AMI of a joint microstate distribution expresses the energetic free-energy increment of dependence relative to independence. No stochastic process has been assumed, and the increment is not a dissipation rate. Energies are in energy units, the logarithms dimensionless, and the factor $k_BT$ is essential.

### Observation and conditional free energy

Let $X$ now denote a physical microstate with distribution $p$ and fixed energy function $\varepsilon$, and $M$ a finite observation. Assume a mathematical description of observation in which the underlying physical state and energy function are not changed by the measurement; the post-observation law is the conditional distribution $p(\cdot\mid M=m)$. Averaging the conditional free energies over the possible measurement records gives

$$
\mathbb E_M\mathcal F_T(p(\cdot\mid M);\varepsilon)
-\mathcal F_T(p;\varepsilon)=k_BT I(X;M).
$$

Indeed the law of total expectation makes the averaged conditional energy equal to the original energy, and the corresponding entropy difference is $H(X)-H(X\mid M)$. This is an increase in the free-energy functional evaluated with the conditional state information. It is not a demonstration of net extractable work from a complete measurement-feedback-reset cycle: the memory, actuation, available controls, costs and thermodynamic protocol must be specified.

This provides a precise parallel to R-001: an information gain becomes operational in a model with a defined decision or physical reference, rather than being intrinsically equivalent to money or usable energy.

## Counterexamples and limits

### Interaction energy matters

Let the joint energy include an interaction $V$:

$$
\varepsilon(x,y)=\varepsilon_X(x)+\varepsilon_Y(y)+V(x,y).
$$

Compare the joint law with the product of its own margins, keeping the energy function fixed. Exactly as above,

$$
\mathcal F_T(P;\varepsilon)-\mathcal F_T(rc^\mathsf T;\varepsilon)
=k_BT I(X;Y)+\mathbb E_P V-\mathbb E_{rc^\mathsf T}V.
\tag{1}
$$

**Example.** Let two binary states have uniform margins and joint law

$$
P=\frac18\begin{pmatrix}3&1\\1&3\end{pmatrix}.
$$

Then $I(X;Y)=\tfrac34\log(3/2)+\tfrac14\log(1/2)\approx0.130812$ nats. With zero additive energies and interaction $V(x,y)=-J\mathbf1_{x=y}$ for $J\geq0$, the correlated law has probability $3/4$ of equality instead of $1/2$ under the product law. The free-energy difference (1) is consequently

$$
k_BT I(X;Y)-J/4.
$$

It can be positive, zero or negative as $J$ varies, while AMI remains fixed. The comparison is at fixed $J$ in each system; varying $J$ across examples changes the Hamiltonian and is precisely the additional missing information. The entropy contribution remains $k_BT I$, but interaction energy cannot be silently discarded.

### Organisation is not time-reversal asymmetry

For a stationary finite Markov chain with one-step kernel $Q$ and stationary law $\pi$, write the stationary transition flow $P_{ij}=\pi_i Q_{ij}$. For ordinary state reversal its reversed pair law is $P^\mathsf T$. In a positive stationary pair law, $D(P\Vert P^\mathsf T)$ is the forward-versus-reverse pair divergence. Identifying this as physical entropy production per step requires an appropriate physical time reversal and thermodynamic dynamics, in particular the relevant local detailed balance and reservoir model.

Contrast the following positive stationary pair laws, for positive $a,b,c$ summing to one and $b\ne c$:

$$
P_s=\frac13\begin{pmatrix}a&b&c\\b&c&a\\c&a&b\end{pmatrix},
\qquad
P_c=\frac13\begin{pmatrix}a&b&c\\c&a&b\\b&c&a\end{pmatrix}.
$$

Both have uniform margins, the same entry histogram, and consequently the same AMI. Their induced kernels are doubly stochastic. But $P_s$ is symmetric, so $D(P_s\Vert P_s^\mathsf T)=0$, whereas

$$
D(P_c\Vert P_c^\mathsf T)=(b-c)\log(b/c)>0.
$$

The equality follows by summing the three directed $b/3$ entries and the three reversed $c/3$ entries; diagonal entries contribute zero. Thus endpoint AMI describes departure from independence, not departure from time-reversed dynamics. The two divergences compare different reference laws even when both are defined for the same matrix.

This is a small explicit obstruction, not a claim that the time-reversal divergence captures all physical entropy production of a hidden system. A dedicated dynamical result can investigate bounds under specified circulation, energy and observation constraints.

## Surviving results and open questions

- Information has an exact energetic interpretation as the correlation term in a non-equilibrium free-energy difference for additive energies at fixed temperature. For nondisturbing observations of a fixed-energy system the same information term arises from conditional free-energy averaging. Neither interpretation requires claiming that arbitrary flow tables describe microstates with known Hamiltonians.
- With interaction energies the correction in (1) is necessary. What constraints on feasible interactions permit useful upper and lower bounds relating correlation, energy cost, and changes in attainable system states?
- What additional variables identify work and dissipation in economic, ecological or biological models where the observed flow is not a stationary thermodynamic transition law? Which comparisons genuinely have compatible dimensions, conservation laws and reference distributions?
- Given the same observed organisation, which detailed-balance or circulation constraints bound irreversible currents and response times? How do coarse-graining and access to hidden modes alter the admissible entropy-production bounds?
- Can a statistical-mechanical ensemble over explicitly defined production configurations meaningfully distinguish entropy of realised exchanges from the entropy of feasible or reachable transformations? Specify the configuration space, probability measure, energy or cost and constraints before inferring any criticality or value.

The point is to preserve the exact information-theoretic interpretation without conflating entropy, free energy, dissipative dynamics and realised economic throughput. As in R-001, this is a model-based positive result, with further questions at its boundary.

## What can a sensor establish?

**Literature results.** [Calvert (2026)](https://doi.org/10.1103/4tf9-n1zn) gives a dense random model with nearly Boltzmann occupations and substantial steady dissipation. [Raux, Maier and Seifert (2026)](https://doi.org/10.1103/h28h-g7g7), (30) in the preprint, bound a stationary rate from asymmetric lagged correlations. [Gu (2026)](https://arxiv.org/abs/2609.39205v2), (1)–(6), recovers boundary and excursion laws under source–target closure. [Dobrynin and Stroujkova (2026)](https://arxiv.org/abs/2611.24898v1), (5)–(7), give a reversible binary record excluding every equilibrium realization in their finite-state, even-variable class.

**Elementary derivation.** These observation models differ. Even a complete visible path law permits an independent hidden dissipative cycle if the model class allows it. A visible reversal divergence can then be zero while the microscopic one is unbounded above. Any physical reading must specify the clock, reservoirs and reversal. The [December audit, §6](../../references/2026-12-literature-integration.md) separates this obstruction from the correlation free-energy identity.

## Background and provenance

Parrondo, J. M. R., Horowitz, J. M., and Sagawa, T. (2015), *Thermodynamics of Information*, Nature Physics 11, 131–139, [DOI](https://doi.org/10.1038/nphys3230), reviews the free-energy and measurement relationships behind these benchmarks. The finite Gibbs identity, additivity and conditional-information formulas are established results. The elementary interaction and Markov-flow comparisons delimit the interpretation in this programme; they are not claims of novelty before further literature review.

Run `python3 check.py` for numerical checks of the displayed identities and comparisons. Compile the source with two runs of `xelatex R-002.tex`.

Prepared with ChatGPT for author review. Working draft, not a reviewed publication.
