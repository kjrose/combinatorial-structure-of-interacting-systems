# Mutual information as the value of a signal in log-optimal allocation

Research note R-001 · Working draft for review · 19 December 2026

## Abstract

Average mutual information (AMI) has a precise operational financial interpretation in a particular model: it is the increment in optimal expected logarithmic wealth when a signal can be observed before a complete allocation among mutually exclusive payoff outcomes. This is the classical result of J. L. Kelly Jr. (1956), a motivating benchmark for the present programme, not a novelty claim. We give a direct proof, then distinguish the full-allocation identity from the value of information with restricted choices. For a common closed convex subset of the probability simplex containing a strictly positive vector, the gain in optimal log wealth is nonnegative and at most the mutual information. An explicit two-outcome, two-action example shows why that upper bound can fail for a nonconvex action menu. These distinctions establish where the information-theoretic interpretation survives and why it cannot simply be transferred to a realised input-output matrix.

## Motivation

The negative results on AMI establish limitations of its use as a predictor of cascade loss, structural organisation, and production flexibility. That is not a reason to abandon information theory. There is a strong positive motivation for considering AMI in economic systems in the first place: under a particular decision model, mutual information is exactly a value of information.

The author recalls this relationship as one of the motivations for the earlier mesoeconomic investigations approximately two decades before the present write-up. The classical theorem is established prior literature (Kelly, 1956; Cover and Thomas, 1991); this note does not assert a date of discovery or independent priority. The objective is to make the interpretation precise, test its assumptions, and identify legitimate routes from the benchmark to more general economic and strategic systems.

A key difference between a statistical observation and an economically valuable signal is the availability of an action that can use the signal. Receiving information before making an allocation is different from recording a correlation between two endpoints of a transaction after it has happened.

## Hypothesis and formalization

Let $Y$ be an outcome taking values in a finite set of size $m$, with strictly positive marginal probabilities $p_y$. Let $X$ be a finite signal, with positive-probability signal values retained. Write $p_x(y)=\Pr(Y=y\mid X=x)$ and $q_x=\Pr(X=x)$. Use natural logarithms throughout.

Consider an idealized contingent-payoff model. Initial wealth is normalized to one. Before the outcome occurs, choose a vector of nonnegative allocations $b\in\Delta_m=\{b\geq0:\sum_y b_y=1\}$. A unit allocated to outcome $y$ returns a fixed positive gross multiplier $o_y$ if that outcome occurs, and zero otherwise; exactly one outcome occurs. Thus the terminal wealth is $o_Y b_Y$. The outcome law does not depend on the choice of allocation. The payoff multipliers are fixed and available both with and without the signal; there is no borrowing, separate cash asset, execution friction, or optional adjustment of the payoffs.

The objective is expected logarithmic wealth (not expected monetary profit):

$$
G_p(b)=\sum_y p_y\log(o_y b_y).
$$

An allocation assigning zero to a positive-probability outcome has log value $-\infty$. Terms with probability zero contribute zero, as usual. The signal-aware decision uses a separate allocation $b_x$ after seeing $X=x$ but before observing $Y$.

Define the optimal value without and with the signal by

$$
g_0=\sup_{b\in\Delta_m}G_p(b),
\qquad
g_X=\sum_x q_x\sup_{b\in\Delta_m} G_{p_x}(b).
$$

All comparisons below hold the feasible decisions and payoff convention fixed unless explicitly changed. This is a mathematical idealization, not advice for real investing or betting.

## Result: the exact information identity

For a probability vector $r$, let Shannon entropy be $H(r)=-\sum_y r_y\log r_y$, and define relative entropy

$$
D(r\Vert b)=\sum_{y:r_y>0}r_y\log\frac{r_y}{b_y},
$$

with value $+\infty$ if a positive numerator has zero denominator.

**Proposition 1 (classical log-optimal allocation).** For any outcome law $r$,

$$
G_r(b)=\sum_y r_y\log o_y-H(r)-D(r\Vert b).
$$

The optimum over the full simplex is attained at $b=r$.

**Proof.** Expand the logarithm and add and subtract $\sum_y r_y\log r_y$. The divergence is nonnegative: when finite, applying $-\log t\geq1-t$ to $b_y/r_y$ on the support of $r$ gives $D(r\Vert b)\geq1-\sum_{y:r_y>0}b_y\geq0$. At $b=r$ it is zero, and equality requires $b=r$. This gives the stated optimum including distributions with zero components. $\square$

**Theorem 2 (classical Kelly information value).** In this model,

$$
\boxed{\quad g_X-g_0=H(Y)-H(Y\mid X)=I(X;Y).\quad}
$$

**Proof.** Proposition 1 gives the unconditional optimum

$$
g_0=\sum_y p_y\log o_y-H(Y).
$$

Applying it to each signal-conditional law gives

$$
g_X=\sum_{x,y}q_xp_x(y)\log o_y-\sum_xq_xH(p_x)
=\sum_y p_y\log o_y-H(Y\mid X).
$$

The payoff terms cancel. Subtract, and use the entropy identity for mutual information. Equivalently the gain is

$$
\sum_{x,y}q_xp_x(y)\log\frac{p_x(y)}{p_y}
=\mathbb E_X D(p_X\Vert p).
$$

$\square$

There is no need for odds to be fair for this **difference** under the stated full-allocation model. The absolute optimal log growth depends on the odds and may be negative. At fair odds relative to the marginal, $o_y=1/p_y$, the uninformed optimum is zero and the informed optimum is $I(X;Y)$. In base-two logarithms the values are in bits (doublings); in natural logarithms they are in nats. The identity is an expected log-wealth multiplier advantage, not an amount of currency or a guaranteed gain on a realised outcome.

With independently repeated identically distributed signal-outcome pairs and the corresponding fixed optimal policy, the per-period log multipliers have finite expectation on their supported positive-probability outcomes. The strong law of large numbers then yields the same quantity as the long-run difference in almost-sure per-period logarithmic wealth growth for the two policies. No such long-run conclusion is automatic in a changing or dependent market.

### Numerical example

Let $Y\in\{0,1\}$ be uniform and let the equally likely signal satisfy $\Pr(Y=X\mid X)=3/4$. At fixed fair gross multipliers $o_0=o_1=2$, the uninformed allocation is $(1/2,1/2)$ and terminal wealth is one. The full conditional allocation puts $3/4$ on the indicated outcome. Its expected log multiplier is

$$
\frac34\log\frac32+\frac14\log\frac12
=\log2-H_{\rm bin}(3/4)\approx0.130812.
$$

This is exactly the mutual information of the two binary endpoints. On the mismatched outcome wealth is reduced. The theorem compares expected logarithms, not guaranteed wealth.

## Where the interpretation changes: constrained allocation

The premise that every conditional distribution is an admissible allocation can fail. A participant may face capacity limits, portfolio constraints, indivisible positions, or a small set of feasible actions. For a common nonempty closed set $C\subseteq\Delta_m$ containing at least one strictly positive allocation, define the best attainable divergence

$$
d_C(r)=\min_{b\in C}D(r\Vert b).
$$

The minimum exists: the simplex is compact, the feasible set is closed, divergence is lower semicontinuous in $b$, and at least one positive vector gives a finite value. The positive-vector assumption ensures finite values for every outcome law. Let $g_0(C)$ and $g_X(C)$ be the same optimal expected logarithmic wealth values but with each allocation restricted to $C$. The signal does not change $C$ itself.

**Proposition 3 (exact constrained decomposition).**

$$
g_X(C)-g_0(C)=I(X;Y)+d_C(p)-\sum_xq_x d_C(p_x).
\tag{1}
$$

**Proof.** By Proposition 1 the constrained optimum for any law $r$ is the unrestricted optimum minus $d_C(r)$. Substituting into Theorem 2 gives (1). $\square$

The correction terms are the gaps due to action constraints before and after the signal. They depend on the admissible menu as well as on the joint probability distribution. Thus they cannot in general be inferred from AMI.

**Proposition 4 (convex common menu).** If $C$ is also convex, then

$$
0\leq g_X(C)-g_0(C)\leq I(X;Y).
\tag{2}
$$

**Proof.** The lower bound follows because the informed decision can ignore the signal and use an uninformed optimum. For the upper bound, take minimizing $b_x\in C$ for each conditional law. Since $C$ is convex, $\bar b=\sum_xq_xb_x\in C$. Joint convexity of relative entropy gives

$$
d_C(p)\leq D\left(\sum_xq_xp_x\,\middle\Vert\,\sum_xq_xb_x\right)
\leq\sum_xq_xD(p_x\Vert b_x)=\sum_xq_xd_C(p_x).
$$

The joint convexity used here follows coordinatewise from the log-sum inequality: for nonnegative sequences $a_k,b_k$, $\sum_k a_k\log(a_k/b_k)\geq(\sum_k a_k)\log[(\sum_k a_k)/(\sum_k b_k)]$, with the same zero conventions. To prove it when the sums are positive and the left side finite, normalize $a_k,b_k$ by their respective sums and use nonnegativity of divergence; zero-sum cases follow by the conventions. Apply it with $a_x=q_xp_x(y),b_x=q_xb_x(y)$ at each outcome $y$ and sum over $y$. Substituting into (1) proves (2). $\square$

If the conditional laws $p_x$ all belong to $C$ then so does $p$ by convexity, all divergence gaps vanish, and the full AMI identity survives. That is a sufficient condition, not a necessary one. At the other extreme, if the menu is a singleton, there is no decision to change and the gain is zero even when the signal has positive mutual information.

### Why convexity cannot simply be dropped

Let $Y$ be uniform binary, with a uniform binary signal $X$ that agrees with $Y$ with probability $q>1/2$. Consider the nonconvex menu

$$
C=\{(a,1-a),(1-a,a)\},\qquad 1/2<a<1.
$$

In the absence of the signal either action gives the same expected logarithmic value. With the signal, the better action places the larger allocation on the indicated outcome. For fixed common gross multipliers, subtraction gives

$$
\Delta_C(q)=(q-1/2)\log\frac{a}{1-a}.
$$

The mutual information is

$$
I(q)=q\log(2q)+(1-q)\log(2(1-q)).
$$

Near $q=1/2$, $I(q)=2(q-1/2)^2+O((q-1/2)^4)$ by Taylor expansion, whereas $\Delta_C$ is linear in $q-1/2$. For any fixed $a>1/2$, sufficiently weak informative signals therefore give $\Delta_C>I(q)$. For $a=0.9$ and $q=0.51$ the restricted log-wealth advantage is about $0.0219722$ nats, while the mutual information is about $0.000200013$ nats.

The unrestricted informed optimum is still no smaller than the restricted informed optimum; there is no contradiction. The restricted uninformed optimum is worse, so the *increment relative to that baseline* can exceed the unrestricted increment. One must distinguish the value of information from a gain caused by relaxing or altering baseline decision constraints.

The menu here permits no intermediate allocation. If mixing the two vectors before outcome realization becomes an admissible portfolio, the feasible set changes to a convex set and Proposition 4 applies. Randomly choosing one of the two indivisible actions does not create the averaged allocation as actual terminal wealth in this log model.

## Meaning for realised-flow AMI

For a normalized flow table $P$ with source and destination margins $r,c$,

$$
\mathrm{AMI}=D(P\Vert rc^\mathsf T)=I(X;Y)
$$

where $X,Y$ are endpoints of a randomly sampled unit of flow. Theorem 2 then gives an exact log-wealth interpretation **if** a decision maker receives the source as an observable signal before selecting a complete set of destination-contingent claims, the destination is a fixed exogenous outcome of the specified law, payoffs are fixed, and the full simplex is admissible. These conditions are additional to observing the flow matrix.

A flow table is not itself a list of prices, payoffs, feasible claims or information sets. The direction in which information is available matters even though mutual information is symmetric. If the decision affects the flow distribution, if agents are strategic, if feasible transformations depend on the signal, or if costs and outcomes are endogenous, the benchmark cannot be used without modelling those changes. The constrained example illustrates this sharply: even the same joint endpoint distribution and the same payoff multipliers can yield different financial values of information when different allocations are feasible.

A successful interpretation is therefore model-dependent, not a universal identification of AMI with financial value. The negative results isolate other quantities that AMI does not determine; they do not invalidate this operational result.

## What survives and open questions

- The value of information under complete contingent allocation and expected log wealth is an exact positive benchmark. Under convex restricted menus it is an upper bound, with the exact correction (1). For a discrete menu the gap can move in the other direction. These are model-based statements, not claims about a real market's future return.
- Can a realistic production or exchange network be equipped with explicitly specified actions, contingent payoffs, observation timing and risk constraints so that an endpoint statistic has a measurable operational value? When is the relevant quantity a conditional or path-wise information measure rather than one-step AMI?
- If agents change their available transformations through innovation or investment, how should the value of that change be measured separately from immediate returns and the information available to the agent? A signal can affect information, opportunity, or both.
- Can dynamic games with endogenous action sets and payoffs be decomposed into contributions from information, feasible transformations, and equilibrium or learning dynamics? Which of these can be identified from realised transactions?
- The related thermodynamic programme should compare information with appropriately defined free-energy excess and work under a specified physical model, not identify either with financial return or time-reversal dissipation by analogy alone.

These questions bridge the positive interpretation to production clutters, feasible transformation structures, and economic discovery. They are proposed directions, not assertions that the literature has left them unanswered.

## Background and provenance

Kelly, J. L., Jr. (1956), *A New Interpretation of Information Rate*, Bell System Technical Journal 35(4), 917–926, [DOI](https://doi.org/10.1002/j.1538-7305.1956.tb03809.x). Cover, T. M., and Thomas, J. A. (1991), *Elements of Information Theory*, chapter 6, Gambling and Data Compression, [DOI](https://doi.org/10.1002/0471200611.ch6). Proposition 1 and Theorem 2 are classical. The constrained-menu derivation is elementary from relative entropy and the log-sum inequality; it is included to make the boundary of the benchmark explicit, not to assert priority or novelty. Deeper literature review of information value, constrained log-optimal allocations and decision theory is needed before making any novelty claim.

Run `python3 check.py` to reproduce the numerical examples. The checks are illustrations; the proofs do not rely on numerical experimentation. Compile with two runs of `xelatex R-001.tex`.

Prepared with ChatGPT for author review. Working draft of a positive mathematical result and its limits.
