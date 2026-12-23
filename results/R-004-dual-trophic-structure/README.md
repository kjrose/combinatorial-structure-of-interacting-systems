# Dual trophic structure in input-output networks: mathematical foundations and structural change

Kelly J. Rose · R-004 · Research prospectus and recollection record · 19 December 2026

## Status and provenance

This is a prospectus, not a completed research paper. It preserves the author's recollection of earlier mesoeconomic work, sets down the candidate mathematical objects and preliminary calculations, and specifies the replication and further research that should follow. The historical results have not yet been independently reproduced. No priority claim is made for classical input-output linkage measures or for any unverified observation.

## Motivation and historical recollection

In discussing the broader research programme, the author recalled an investigation undertaken approximately two decades earlier into the ecological interpretation of industrial input-output structures. Alongside average mutual information (AMI) and related flow-based measures, the author examined what he called *trophic levels* and *anti-trophic levels* of industries.

The direction of dependence was central: the trophic quantity was associated with summing columns of a Leontief matrix, emphasising industries that rely on other industries (an analogy to ecological predators). The anti-trophic quantity was associated with summing its rows, emphasising industries providing inputs relied upon by other industries (an analogy to producers). The exact matrix convention and any historical normalisations remain to be recovered from the author's original notes.

The author further recalls observing a collapse of the measured trophic levels following NAFTA and other major economic disturbances. This was striking because the hierarchy of interdependence appeared to change even when conventional economic measures did not fully reveal that change. The lead was not developed extensively at the time because the research concentrated on AMI and other information-theoretic measures.

This recollection is now part of the programme's record. The observed change, its size, geographical scope, normalisation and statistical significance, and any causal attribution to trade liberalisation are matters for an independent replication. They are not established conclusions of this note. The originating question is whether an economy can grow in measured activity while losing internal productive depth or changing the distribution of its productive dependencies.

## Candidate mathematical model

Let $Z_{ij}$ be the monetary intermediate flow from supplying industry $i$ to consuming industry $j$, and $x_j>0$ its gross output in consistent units. Let $A_{ij}=Z_{ij}/x_j$ be the technical input coefficient matrix, with $A\ge0$ and spectral radius $\rho(A)<1$. The candidate interpretation of the historical calculation is the Leontief inverse

$$
L=(I-A)^{-1}=I+A+A^2+\cdots.
$$

Define two vectors, with terminology provisional:

$$
t=L^{\mathsf T}\mathbf1,\qquad a=L\mathbf1.
$$

Thus $t_j$ is the total gross output induced by one unit of final demand for sector $j$ in the fixed-coefficient demand-driven model, and $a_i$ is sector $i$'s response to a one-unit increment of final demand in every sector. The identity term counts the direct unit; an alternative convention subtracts one from both scores. Their sums and normalisations should be documented explicitly.

These correspond to classical backward and row-sum linkage measures. The row sum of the Leontief inverse cannot be interpreted as the physical response to an arbitrary supply disruption. In particular the Ghosh output-allocation matrix $B=\operatorname{diag}(x)^{-1}Z$ is distinct from $A$ and is similar to $A$: $B=\operatorname{diag}(x)^{-1}A\operatorname{diag}(x)$. Its inverse $(I-B)^{-1}$ has different row sums and interpretations. Modern measures of upstreamness, downstreamness and directed trophic coherence should be compared carefully rather than identified by terminology alone.

If $A$ is column-substochastic, its transpose can also be viewed as a substochastic kernel tracing a unit of requirements backwards, with the unallocated mass representing absorption out of the specified network. Its expected number of visits, including the starting state, is $t$. This is a precise mathematical interpretation in that sampling model, not a claim that monetary transactions are necessarily physical paths. Under row-substochastic $B$, the analogous forward quantity is $(I-B)^{-1}\mathbf1$, not generally $a$.

## Preliminary identities to develop

The following are elementary deductions from the proposed model and starting points for a full draft.

**Shared total.** We have $\mathbf1^{\mathsf T}t=\mathbf1^{\mathsf T}a=\mathbf1^{\mathsf T}L\mathbf1$. The two unweighted means must therefore agree. Their distributions, rankings, deviations from their mean, and joint structure are not thereby identified. A conventional mean-normalised linkage index has mean one by construction, so a reported collapse in such indices has to refer to something other than the overall mean.

**Change of structure.** For two productive matrices on the same labelled industries with inverses $L_0,L_1$,

$$
L_1-L_0=L_1(A_1-A_0)L_0.
$$

This follows by inserting $(I-A_0)-(I-A_1)$ between the two inverses. Consequently

$$
t_1-t_0=L_0^{\mathsf T}(A_1-A_0)^{\mathsf T}t_1,
\qquad a_1-a_0=L_1(A_1-A_0)a_0.
$$

For an infinitesimal change of one coefficient $A_{kl}$, $dL=L(dA)L$ gives

$$
\frac{\partial t_j}{\partial A_{kl}}=t_kL_{lj},
\qquad\frac{\partial a_i}{\partial A_{kl}}=L_{ik}a_l.
$$

These are sensitivities of the fixed-coefficient model, not predictions of the effects of a policy intervention where prices, choices or technical coefficients also adjust. If $A_1\le A_0$ componentwise and both are productive, the nonnegative inverse identity implies $L_1\le L_0$. This supplies one clear mechanism for a fall in domestic linkages, but does not equate such a fall with falling welfare or resilience.

**Masking domestic production versus moving it abroad.** Partition a global productive matrix by domestic ($D$) and foreign ($F$) industries, using the same supplier-row convention:

$$
A=\begin{pmatrix}A_{DD}&A_{DF}\\ A_{FD}&A_{FF}\end{pmatrix}.
$$

The domestic-only inverse is $L_D=(I-A_{DD})^{-1}$. The domestic block of the global inverse is

$$
L_{DD}=\big[I-A_{DD}-A_{DF}(I-A_{FF})^{-1}A_{FD}\big]^{-1}.
$$

This is the Schur complement identity, obtained by eliminating the foreign outputs from the block system. The correction describes paths from a domestic sector through foreign sectors and back into a domestic sector. It is not the entirety of foreign requirements: these are additionally represented by $L_{FD}=(I-A_{FF})^{-1}A_{FD}L_{DD}$. For a domestic final-demand vector, the global gross requirements have both domestic and foreign components. Directly expanding nonnegative paths also shows $L_{DD}\ge L_D$.

A small chain illustrates the importance of reference boundaries. Let $A_{12}=A_{23}=0.8$ with all other entries zero. The global trophic vector is $(1,1.8,2.44)$. If the middle stage becomes foreign while the first and third remain domestic, the fixed global chain is unchanged, but the domestic-only matrix restricted to those two industries is zero: the corresponding domestic trophic vector is $(1,1)$. The third industry still has global trophic score 2.44. This is a model of displacement across a boundary, not empirical evidence about NAFTA. It also shows why domestic-only inverse measures, the domestic block of a global inverse, and the global total induced by domestic final demand should not be conflated.

## What constitutes trophic collapse?

Distinguish measurable possibilities before attempting interpretation:

- *Contraction*: a decrease in unnormalised mean total requirements.
- *Compression*: reduced dispersion or tail weight of the sector scores, even after mean normalisation.
- *Polarity change*: a change in the joint pattern of supplier-oriented and consumer-oriented linkages, or in the distribution of $t-a$.
- *Displacement*: parts of production paths leave the domestic boundary while global path requirements are unchanged or increase.
- *Hierarchy/coherence change*: a shift in the ordering of industries or in the directionality and cycle structure of the network.

These are different hypotheses. Study both unweighted and economically weighted statistics; they can produce different findings. Establish robust indicators of dispersion, rank stability and sectoral contributions before calling any change a collapse. Realised linkage is not substitution capacity: NR-004 and R-003 establish why capacity and feasibility interventions are distinct observations.

## Empirical replication plan

1. Recover the original calculation if historical notes or code survive: direct coefficient matrix versus inverse; inclusion of the identity term; source/destination orientation, valuation basis, sector classification, country scope, handling of imports and treatment of final demand.
2. Reconstruct Canadian annual historical input-output matrices using Statistics Canada's harmonised historical 1961-1996 input-output series, checking the availability of the necessary use and make data, price basis, import allocations and the historical classification bridges. Reproduce rather than assume the recalled result.
3. Compare pre- and post-1989 Canada-US trade liberalisation and 1994 NAFTA, including pre-trends, phased implementation and plausible comparison economies or industries. Treat recessions, exchange rates, sectoral composition, productivity, technological change and other concurrent events as possible confounders.
4. Compare consistent domestic matrices with international tables spanning the period, for example Eora's historical MRIO series beginning in 1990, after checking data provenance, licence, table construction and reliability. OECD ICIO releases beginning in 1995 can support later analysis but cannot on their own establish the pre-NAFTA trend.
5. Plot yearly unnormalised and normalised scores, dispersion and quantiles, sector rankings, domestic versus global multipliers, and AMI using explicitly harmonised flow experiments. Test sensitivity to sector aggregation and relative prices. Where possible use constant-price evidence and decompose structural changes from valuation effects.
6. Report the descriptive pattern before attempting causal identification. An event-study design or other credible causal strategy needs explicit assumptions, outcomes, treatment definitions, comparison groups and falsification checks. An observed time-series discontinuity alone cannot identify the effect of NAFTA.

No empirical calculation has yet been executed for this prospectus.

## Research questions and next deliverables

- Develop positive results and counterexamples on how much the two score vectors determine about the underlying graph, Markov dynamics, trophic coherence and spectral structure. Can identical AMI support different trophic profiles, and vice versa, under fixed margins, valuation and throughput?
- Characterise when a domestic decline is explained by changed intermediate input intensity, changed topology, or international displacement. Use exact block decompositions or perturbation identities rather than interpreting a scalar in isolation.
- Investigate whether meaningful signatures of trophic compression survive classification changes in the spirit of NR-003. Study aggregation at the level of flows and gross outputs before recomputing coefficients; generally, inverting a coarse matrix is not the same operation as aggregating the fine inverse.
- Relate realised dependency to genuine production feasibility. Can bounds on alternative production and resource-sharing narrow the interpretation of observed trophic structure? The production-clutter perspective supplies an explicit counterfactual layer, not an automatic inference from $L$.
- Explore temporal change, network directionality, and recovery from shocks with a specified dynamical model. There is an interesting potential connection to spectral graph theory, nonnormal dynamics, and network stability, but a Leontief multiplier is not itself a stability theorem.

The next paper will develop mathematical foundations and structural change in the candidate dual trophic vectors, with explicit hypotheses, proofs and prior-art comparisons. A separate empirical note should document a successful or unsuccessful replication of the author's historical recollection. A short background course note on Leontief systems, nonnegative matrices and spectral theory would accompany these results; the general information refresher is [CN-002](../../course-notes/CN-002-entropy-and-information/README.md).

## Horizon-specific exposure

**Literature result.** [Ho, Lashkari and Sarte (2026)](https://doi.org/10.21144/wp26-11), Theorem 1, Corollaries 2–3 and (29)–(37), separate contemporaneous Domar exposure from propagation through capital services. Their intermediate-input inverse and investment shares enter different parts of the transition. [Luo, Tsang and Yang (2026)](https://arxiv.org/abs/2609.29905v1), Proposition 5 and Appendix F.3, distinguish conditional next-round identification from a sufficient common invariant subspace for all rounds.

**Elementary derivation.** This note's supplier-row requirements and the papers' propagation operators have different conventions. Fix the accounting boundary and normalize by the correct gross outputs before transposing. Static row sums alone do not supply capital allocation or adjustment speeds.

**Research question (conjectural).** Over systems matching observed current transactions, which investment releases identify the response at horizon $h$ to a specified productivity innovation? See the [December audit, §5](../../references/2026-12-literature-integration.md) for a separating example and the possible cancellation of aggregate effects.

## Starting references

- United Nations, *Handbook on Supply and Use Tables and Input-Output Tables with Extensions and Applications*, Chapter 20, section L. [Handbook](https://digitallibrary.un.org/record/3899713). Classical backward and forward linkage distinctions.
- Antràs, P., Chor, D., Fally, T., and Hillberry, R. (2012). *Measuring the Upstreamness of Production and Trade Flows*. American Economic Review 102(3), 412-416. [DOI](https://doi.org/10.1257/aer.102.3.412).
- MacKay, R. S., Johnson, S., and Sansom, B. (2020). *How directed is a directed network?* Royal Society Open Science 7, 201138. [DOI](https://doi.org/10.1098/rsos.201138). Trophic coherence and directed networks, including supply chains.
- Statistics Canada, [historical inputs and outputs, by industry and commodity (1961-1996)](https://www150.statcan.gc.ca/n1/en/catalogue/3610041301). Review the available historical industry and commodity tables and their methodology.
- [Eora global supply chain database](https://www.eora.org/) and [OECD Inter-Country Input-Output tables](https://www.oecd.org/en/data/datasets/inter-country-input-output-tables.html), candidate cross-border sources.
- Global Affairs Canada, [history of the North American trade agreements](https://www.international.gc.ca/trade-commerce/trade-agreements-accords-commerciaux/agr-acc/cusma-aceum/history-multilateral-historique-multilateraux.aspx?lang=eng), for agreement dates, not as evidence of the outcome hypothesised here.

This prospectus preserves the thread for future research, author review and independent investigation. The mathematical notation is a proposed reconstruction of the author's recollection. It should be corrected if the original historical convention differs.

Prepared with ChatGPT for author review. Prospectus, not a reviewed publication.
