---
id: F01-webgpt
question_id: F01
domain: factory-sim
source: webgpt
title: 설비 겨냥 — 진짜 문제 설비를 상위 몇 위 안에 넣기 · 후보를 빨리 거르기
origin: AMS 깔때기 근본 원인(11-10) — 위치 14/71 · 후보 평가 1개에 79초
---
# F01 · 웹 GPT 딥리서치 원문

- 채팅: [https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1bf8-cf84-83ee-8cc7-61f4c1e82a78](https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1bf8-cf84-83ee-8cc7-61f4c1e82a78)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Raising True-Equipment Recall and Testing Multiple Corrective Actions Under a Fixed Simulation Budget

## Executive conclusion

For TAKT/AMS, the most important architectural change is to stop treating “largest anomaly” as synonymous with “most likely source.” In a serial line, a fault introduced upstream can produce a larger downstream deviation after transport, transformation, feedback control, or amplification. The classical multistage-manufacturing literature therefore models **variation propagation across stages**, while modern process-RCA methods add **time-lagged causal structure** and counterfactual/reconstruction tests. Those ideas fit your failure mode directly: your detector is already reasonably effective, while localization is the major funnel loss. The external literature supports changing the localization objective from “rank the most abnormal sensor/equipment” to “rank the equipment whose local innovation best explains the observed downstream anomaly after propagation and lag are accounted for.” Ding, Ceglarek & Shi’s state-space diagnosis work is the canonical manufacturing reference; Alcala & Qin’s reconstruction-based contribution work formally shows that ordinary contribution magnitude need not rank the actual faulty variable first even for a single-sensor fault. (<https://www.tandfonline.com/servlet/linkout?type=Scholix&url=https%3A%2F%2Fdx.doi.org%2F10.1115%252F1.1445155>; <https://cal.unibg.it/wp-content/uploads/thesis/13-Alcala-Qin-Automatica-Reconstruction-based-contribution-for-process-monitoring.pdf>)  
Primary sources: Yu Ding, Dariusz Ceglarek & Jianjun Shi, 2002, *Journal of Manufacturing Science and Engineering* 124(2), 313–322, DOI `https://doi.org/10.1115/1.1445155`; Carlos F. Alcala & S. Joe Qin, 2009, *Automatica* 45(7), 1593–1600, DOI `https://doi.org/10.1016/j.automatica.2009.02.027`.

The second change is to separate **candidate retrieval** from **candidate evaluation**. Your internal benchmark says the true equipment is top-ranked in 16/92 cases, the product targets the true equipment in only 10/62 decision moments, direct maintenance cleared 5/5 tested equipment faults, and one what-if consumes about 79 s of a 120 s wall-clock budget. Those are provisional project measurements rather than published evidence. [Factory-simulation brief](sandbox:/mnt/data/01-FACTORY-SIM-BRIEF.md). With 79 s per serial full simulation, even with zero overhead the maximum number of full candidates is

\[
N_{\text{full}}=\left\lfloor \frac{120}{79}\right\rfloor=1.
\]

Two serial full evaluations require an all-in candidate time of at most \(60\) s, a \(24.1\%\) reduction from 79 s; three require at most \(40\) s, a \(49.4\%\) reduction. Therefore ranking improvements alone cannot produce multiple exact what-ifs inside the deadline. AMS needs a **cheap first-stage evaluator**—surrogate, lower fidelity, short horizon, or validated partial replay—and should spend full-fidelity calls only on the few candidates that survive. Successive-halving, Hyperband, multi-fidelity surrogate modeling and OCBA all formalize this principle, although their published speedups are task-specific and cannot be transferred numerically to TAKT without measurement. (<https://proceedings.mlr.press/v51/jamieson16.html>; <https://jmlr.org/papers/v18/16-558.html>; <https://academic.oup.com/biomet/article-abstract/87/1/1/221217?login=false>; <https://cir.nii.ac.jp/crid/1361137044309139072>)

A useful target metric is consequently not top-1 accuracy alone. Track **equipment Hit@1, Hit@3 and adaptive-pool recall**, then separately track “feasible lever exists,” “physical clearance,” and “economic acceptance.” Microservice RCA uses the closely analogous AC@\(k\) metric—the probability that a true root cause is contained in the first \(k\) ranked results—but its results should be treated only as methodological evidence, not manufacturing performance. Xin, Chen & Zhao reported fine-grained AC@1 \(=0.2476\), AC@3 \(=0.719\), and Avg@5 \(=0.6681\) for CausalRCA on their Sock Shop experiments. (<https://pure.uva.nl/ws/files/166189852/CausalRCA.pdf>; <https://doi.org/10.1016%2Fj.jss.2023.111724>)  
Primary source: Rui Xin, Pengfei Chen & Zibin Zhao, 2023, “CausalRCA: Causal inference based precise fine-grained root cause localization for microservice applications,” *Journal of Systems and Software* 203, 111724, DOI `https://doi.org/10.1016/j.jss.2023.111724`.

## Multistage fault localization

### Stream-of-variation and stage-aware monitoring

The established manufacturing model is a stage-recursive state-space representation. A generic form is

\[
x_k=A_{k-1}x_{k-1}+B_k u_k+w_k,
\]

\[
y_k=C_kx_k+v_k,
\]

where \(x_k\) is accumulated product/process variation at stage \(k\), \(u_k\) is variation newly introduced at that stage, \(A_{k-1}\) propagates prior-stage variation, \(B_k\) maps local sources into the state, and \(y_k\) is the measured quality vector. The key diagnostic implication is that an abnormal \(y_k\) is generally a mixture of **upstream propagated variation plus locally introduced variation**. Ding, Ceglarek & Shi used exactly this state-space logic to generate fault-pattern vectors and diagnose fixture failures across multistage processes; Huang, Zhou & Shi similarly used variation-propagation analysis and “virtual machining” to separate faults between machining operations. (<https://aml.engr.tamu.edu/wp-content/uploads/sites/164/2017/11/J2.pdf>; <https://mpac.engr.wisc.edu/pdf/paper07.pdf>)  
Primary sources: Ding, Ceglarek & Shi, 2002, *Journal of Manufacturing Science and Engineering*, DOI `https://doi.org/10.1115/1.1445155`; Qiang Huang, Shiyu Zhou & Jianjun Shi, 2002, “Diagnosis of multi-operational machining processes through variation propagation analysis,” *International Journal of Machine Tools and Manufacture* 42, DOI available via publisher record.

For AMS, the operational score should therefore be based on the **stage innovation**, not merely the stage measurement. Given an upstream prediction \(\hat x_{k|k-1}=A_{k-1}\hat x_{k-1}\), define

\[
e_k=y_k-C_k\hat x_{k|k-1}.
\]

Where \(B_k\) is known or estimated, a local-source estimate can be formed by regularized inversion,

\[
\hat u_k=
\arg\min_u
\left\|
e_k-C_kB_ku
\right\|_{\Sigma^{-1}}^2+\lambda\|u\|^2.
\]

Ranking equipment by a standardized norm or likelihood of \(\hat u_k\) asks, “what new disturbance was needed here after upstream effects were explained?” rather than “where did the biggest deviation appear?” That is a direct adaptation of the stream-of-variation diagnosis principle, not a published TAKT-specific guarantee. (<https://www.tandfonline.com/servlet/linkout?type=Scholix&url=https%3A%2F%2Fdx.doi.org%2F10.1115%252F1.1445155>; <https://aml.engr.tamu.edu/wp-content/uploads/sites/164/2017/11/J2.pdf>)

Your existing state-specific modeling is also directionally consistent with established stage-aware process monitoring: Lu and coauthors showed that batch/process covariance can differ materially by operating stage and proposed separate stage PCA models rather than forcing one covariance model over all stages. That supports keeping AMS’s off/idle/full-power/ramp-up models separate when their normal covariance structures genuinely differ. It does **not** establish that TAKT’s particular state boundaries or offline-simulation pretraining are optimal. (<https://aiche.onlinelibrary.wiley.com/doi/10.1002/aic.10024>; <https://pubs.acs.org/doi/10.1021/ie030736f>)  
Primary sources: Ningyun Lu et al., 2004, “Sub-PCA modeling and on-line monitoring strategy for batch processes,” *AIChE Journal*, DOI `https://doi.org/10.1002/aic.10024`; related uneven-length extension, *Industrial & Engineering Chemistry Research* 43, 3343–3352, DOI `https://doi.org/10.1021/ie030736f`.

### Contribution plots versus reconstruction-based contribution

For a standardized observation \(x\), PCA writes the principal-subspace projection with loading matrix \(P\) and retained eigenvalues \(\Lambda\). Two standard monitoring statistics are

\[
T^2=x^\top P\Lambda^{-1}P^\top x
\]

and

\[
SPE=x^\top(I-PP^\top)x.
\]

A conventional contribution plot decomposes those statistics across variables and ranks large contributors. This is computationally attractive but not causally reliable: Alcala & Qin proved that traditional contribution plots can misidentify the faulty variable even for a single large sensor fault because correlated variables can receive larger apparent contributions. (<https://cal.unibg.it/wp-content/uploads/thesis/13-Alcala-Qin-Automatica-Reconstruction-based-contribution-for-process-monitoring.pdf>)  
Primary source: Alcala & Qin, 2009, *Automatica* 45, 1593–1600, DOI `https://doi.org/10.1016/j.automatica.2009.02.027`.

Their reconstruction-based contribution starts from a general quadratic detection index

\[
J(x)=x^\top Mx.
\]

For variable direction \(\xi_i\), reconstruct

\[
z_i=x-\xi_i f_i,
\]

with the value minimizing the detection statistic,

\[
f_i^*=
(\xi_i^\top M\xi_i)^{-1}\xi_i^\top Mx.
\]

The resulting reconstruction-based contribution is

\[
RBC_i=
\frac{(\xi_i^\top Mx)^2}
{\xi_i^\top M\xi_i}.
\]

For \(T^2\), \(M=P\Lambda^{-1}P^\top\); for SPE, \(M=I-PP^\top\). Conceptually, RBC asks how much abnormality disappears if variable \(i\)'s direction is optimally reconstructed. Alcala & Qin established stronger diagnosability properties than ordinary contributions for single-sensor faults. This makes RBC an appropriate additional AMS ranker, but it does **not** solve equipment localization by itself when a physical fault influences many correlated sensors through propagation. (<https://cal.unibg.it/wp-content/uploads/thesis/13-Alcala-Qin-Automatica-Reconstruction-based-contribution-for-process-monitoring.pdf>)

### Causal localization and time lag

Granger causality supplies a prediction-based definition of directed temporal dependence: \(X\) Granger-causes \(Y\) when past \(X\) improves prediction of \(Y\) after conditioning on the relevant past information. In a linear autoregressive setting a common strength statistic is

\[
F_{X\rightarrow Y}
=
\log\frac{\operatorname{Var}(\epsilon_{\rm restricted})}
{\operatorname{Var}(\epsilon_{\rm unrestricted})}.
\]

This is predictive causality, not intervention-level causality; confounding, feedback and omitted variables can create misleading directions. (<https://www.scienceopen.com/document?vid=3da7047c-9e5b-4cd8-9dd6-eda2e29ae51e>)  
Primary source: C. W. J. Granger, 1969, “Investigating Causal Relations by Econometric Models and Cross-spectral Methods,” *Econometrica* 37(3), 424–438, DOI `https://doi.org/10.2307/1912791`.

Transfer entropy is the nonlinear information-theoretic analogue,

\[
TE_{X\rightarrow Y}
=
I\!\left(
Y_t;
X_{t-1}^{(l)}
\,\middle|\,
Y_{t-1}^{(k)}
\right),
\]

the conditional mutual information between \(X\)'s past and \(Y\)'s next state given \(Y\)'s own past. Schreiber introduced it specifically to distinguish driving from responding systems while conditioning away shared history; it still does not automatically identify interventional causation under arbitrary hidden confounding. (<https://pubmed.ncbi.nlm.nih.gov/10991308/>; <https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.85.461>)  
Primary source: Thomas Schreiber, 2000, “Measuring Information Transfer,” *Physical Review Letters* 85, 461–464, DOI `https://doi.org/10.1103/PhysRevLett.85.461`.

PCMCI is especially relevant when AMS has many autocorrelated sensors. It first selects likely parents and then performs momentary conditional-independence tests of lagged links,

\[
X^i_{t-\tau}\not\!\perp\!\!\!\perp X^j_t
\mid
\widehat{\mathcal P}(X^j_t)\setminus\{X^i_{t-\tau}\},
\widehat{\mathcal P}(X^i_{t-\tau}),
\]

designed to control high-dimensional autocorrelation better than naive pairwise lag testing. Again, this is a discovery method under assumptions, not a guarantee of physical causation. (<https://pubmed.ncbi.nlm.nih.gov/31807692/>; <https://pmc.ncbi.nlm.nih.gov/articles/PMC6881151/>)  
Primary source: Jakob Runge et al., 2019, “Detecting and quantifying causal associations in large nonlinear time series datasets,” *Science Advances* 5(11):eaau4996, DOI `https://doi.org/10.1126/sciadv.aau4996`.

For your 12-step line, use the process route as a **causal admissibility prior** rather than learning an unconstrained graph. Permit same-stage relations, physically plausible upstream-to-downstream edges, known utility/common-cause nodes, and feedback-control edges, each with empirically estimated lag ranges. A candidate upstream equipment item should gain score when its anomaly begins before compatible downstream anomalies and when its lagged signal explains them; a downstream sensor that changes later but by a larger amount should lose score. The statistical literature establishes Granger/TE/PCMCI machinery; the exact topology constraints and scoring weights for TAKT are an engineering design decision that must be validated on held-out injected faults. (<https://www.scienceopen.com/document?vid=3da7047c-9e5b-4cd8-9dd6-eda2e29ae51e>; <https://pubmed.ncbi.nlm.nih.gov/10991308/>; <https://pubmed.ncbi.nlm.nih.gov/31807692/>)

## Why “largest deviation first” fails and how to correct it

“Largest deviation first” works when the faulty equipment produces a strong, locally measured effect, propagation is weak, noise is roughly comparable between sensors, and control actions do not amplify or redistribute the disturbance. Under those conditions a large standardized residual is a useful heuristic. It fails in exactly the situations that multistage and contribution-plot papers emphasize: accumulated upstream variation, correlated measurements, feedback compensation, downstream amplification and statistical “smearing” can make an effect look stronger than its source. Huang, Zhou & Shi explicitly frame final-part variation as accumulated effects from multiple operations; Alcala & Qin show mathematically that a nonfaulty correlated variable can outrank a faulty one in a contribution plot. (<https://mpac.engr.wisc.edu/pdf/paper07.pdf>; <https://cal.unibg.it/wp-content/uploads/thesis/13-Alcala-Qin-Automatica-Reconstruction-based-contribution-for-process-monitoring.pdf>)

A propagation-corrected score can combine four pieces:

\[
S_i=
w_1\,S^{\rm innovation}_i
+w_2\,S^{\rm RBC}_i
+w_3\,S^{\rm onset}_i
+w_4\,S^{\rm causal}_i.
\]

Here \(S^{\rm innovation}\) scores unexplained stage-local residuals after upstream prediction; \(S^{\rm RBC}\) measures how much the monitoring statistic collapses when the candidate's sensor block is reconstructed; \(S^{\rm onset}\) rewards temporally early persistent deviations after adjusting for stage-specific delays; and \(S^{\rm causal}\) rewards source-like position in the lagged anomaly graph. This formula is a proposed engineering fusion rule, not a published standard. Its components are grounded in established state-space multistage diagnosis, reconstruction-based diagnosis, and lagged causal analysis. (<https://www.tandfonline.com/servlet/linkout?type=Scholix&url=https%3A%2F%2Fdx.doi.org%2F10.1115%252F1.1445155>; <https://cal.unibg.it/wp-content/uploads/thesis/13-Alcala-Qin-Automatica-Reconstruction-based-contribution-for-process-monitoring.pdf>; <https://pubmed.ncbi.nlm.nih.gov/31807692/>)

For serial production, align by **physical event time**, not just same-index sensor samples. If wafer/lot \(q\) reaches stage \(k\) at \(t_{qk}\), compare abnormalities along the trajectory \(t_{q1},\ldots,t_{q12}\). For continuous utilities, estimate lag distributions separately. This avoids labeling a downstream effect “earlier” merely because sensor logging cadence or residence time differs. The SoV literature establishes the need to represent interstage propagation, while Granger and transfer entropy explicitly depend on temporal ordering; the exact semiconductor residence-time alignment rule is application-specific and should be learned without using injected truth. (<https://aml.engr.tamu.edu/wp-content/uploads/sites/164/2017/11/J2.pdf>; <https://www.scienceopen.com/document?vid=3da7047c-9e5b-4cd8-9dd6-eda2e29ae51e>; <https://pubmed.ncbi.nlm.nih.gov/10991308/>)

A particularly useful AMS diagnostic is a **virtual restoration test** before physics simulation: replace the candidate equipment's anomalous sensor block with its conditional-normal reconstruction, propagate that correction through a cheap learned transition model, and score the predicted reduction in downstream anomaly. This is a natural combination of RBC and stream-of-variation ideas. It should be called a surrogate counterfactual, not a physical proof of causality, unless intervention validity has been independently demonstrated. (<https://cal.unibg.it/wp-content/uploads/thesis/13-Alcala-Qin-Automatica-Reconstruction-based-contribution-for-process-monitoring.pdf>; <https://academic.oup.com/biomet/article-abstract/87/1/1/221217?login=false>)

## Combining rankers without overfitting the small benchmark

With only 62 pinned decision moments and 92 top-rank observations in your current internal summaries, a high-capacity learned ranker is easy to overfit. The general statistical point is established: tuning model selection and then evaluating on the same cross-validation estimates produces optimistically biased performance, whereas nested evaluation substantially reduces that bias. (<https://pubmed.ncbi.nlm.nih.gov/16504092/>; <https://jmlr.csail.mit.edu/papers/v11/cawley10a.html>)  
Primary sources: Sudhir Varma & Richard Simon, 2006, *BMC Bioinformatics* 7:91, DOI `https://doi.org/10.1186/1471-2105-7-91`; Gavin Cawley & Nicola Talbot, 2010, *Journal of Machine Learning Research* 11, 2079–2107, `https://jmlr.org/papers/v11/cawley10a.html`.

Start with an unsupervised or almost-unsupervised fusion. Reciprocal Rank Fusion is

\[
RRF(i)=
\sum_{m=1}^{M}\frac{1}{k_0+r_m(i)},
\]

where \(r_m(i)\) is candidate \(i\)'s rank under ranker \(m\); Cormack, Clarke & Büttcher used \(k_0=60\). RRF is attractive here because it combines rank order without requiring calibration of score scales or many training examples. In its original information-retrieval experiments it consistently outperformed the constituent systems and Condorcet fusion, but that empirical result does not establish superiority for manufacturing diagnosis. (<https://cormack.uwaterloo.ca/cormack/cormacksigir09-rrf.pdf>; <https://doi.org/10.1145/1571941.1572114>)  
Primary source: Gordon V. Cormack, Charles L. A. Clarke & Stefan Büttcher, 2009, SIGIR, DOI `https://doi.org/10.1145/1571941.1572114`.

Robust Rank Aggregation is another defensible option when individual lists are noisy because it tests whether an item ranks consistently better than expected under a null of uncorrelated rankings and returns significance-like scores. It was developed for gene-list integration, so again its robustness properties are methodological rather than manufacturing-specific evidence. (<https://pubmed.ncbi.nlm.nih.gov/22247279/>; <https://doi.org/10.1093/bioinformatics/btr709>)  
Primary source: Raivo Kolde, Sven Laur, Priit Adler & Jaak Vilo, 2012, *Bioinformatics* 28(4), 573–580, DOI `https://doi.org/10.1093/bioinformatics/btr709`.

Only after you accumulate substantially more independent faults should AMS try supervised learning-to-rank such as LambdaMART. LambdaMART is a boosted-tree learning-to-rank method and has strong large-data IR performance, but boosted ensembles can exploit benchmark idiosyncrasies when observations are few. A safer TAKT progression is: fixed equal-weight RRF first; then 2–4 learned weights over rankers with strong regularization; only later a nonlinear ranker. (<https://www.microsoft.com/en-us/research/publication/from-ranknet-to-lambdarank-to-lambdamart-an-overview/>; <https://proceedings.mlr.press/v14/>; <https://jmlr.csail.mit.edu/papers/v11/cawley10a.html>)

The evaluation split matters as much as the model. Keep all seeds/windows from the same injected event together, and preferably hold out entire fault families or equipment/fault-family groups in the outer test fold. Every step—PCA selection, causal graph tuning, fusion weights, cutoff thresholds and surrogate fitting—must be retrained inside the training fold. That recommendation follows the nested-evaluation principle; the exact grouping by TAKT event/family is application-specific but is necessary to avoid window/seed replicas leaking nearly identical fault signatures across train and test. (<https://pubmed.ncbi.nlm.nih.gov/16504092/>; <https://jmlr.csail.mit.edu/papers/v11/cawley10a.html>)

### What public benchmarks actually tell you

The Tennessee Eastman Process is an authoritative process-control benchmark with 41 measurements, 12 manipulated valves and defined process disturbances, but its original ground truth is a set of process disturbances/fault scenarios, not a standardized “faulty equipment among ranked equipment” benchmark. Therefore a directly comparable published equipment Hit@1/Hit@3 from the original TEP benchmark is **not found**. Do not substitute ordinary fault-classification accuracy for localization recall. (<https://www.sciencedirect.com/science/article/pii/009813549380018I>; <https://users.abo.fi/khaggblo/RS/Downs.pdf>)  
Primary source: J. J. Downs & E. F. Vogel, 1993, “A plant-wide industrial process control problem,” *Computers & Chemical Engineering* 17(3), 245–255, DOI `https://doi.org/10.1016/0098-1354(93)80018-I`.

SECOM contains 1,567 semiconductor-production examples with 591 listed features and a pass/fail line-test label; UCI explicitly describes its task in terms of feature relevance and yield classification. It does not publish equipment identity or injected root-cause equipment labels. Therefore comparable equipment Hit@\(k\) localization accuracy on SECOM is **not found**, and reporting SECOM classification BER as RCA accuracy would be invalid. (<https://archive.ics.uci.edu/dataset/179/secom?trk=public_post_comment-text>; <https://doi.org/10.24432/C54305>)  
Authoritative dataset: Michael McCann & Adrian Johnston, 2008, UCI SECOM, DOI `https://doi.org/10.24432/C54305`.

The canonical multistage-manufacturing state-space papers provide case studies and diagnosability analysis, but I did not find a canonical public benchmark with standardized equipment-level Hit@1/Hit@3 metrics directly comparable to your 12-stage line. **Not found.** Their value for TAKT is mechanistic modeling of variation propagation, not a portable benchmark percentage. (<https://www.tandfonline.com/servlet/linkout?type=Scholix&url=https%3A%2F%2Fdx.doi.org%2F10.1115%252F1.1445155>; <https://aml.engr.tamu.edu/wp-content/uploads/sites/164/2017/11/J2.pdf>)

Microservice RCA is the clearest public top-\(k\) methodological analogue because failures propagate across dependent components and methods return ranked root causes. CausalRCA defines AC@\(k\) as whether true root cause(s) appear within the first \(k\) results and reported average fine-grained AC@1 \(0.2476\) and AC@3 \(0.719\). RCAEval now aggregates 735 failure cases across three microservice systems and explicitly scores AC@1/3/5, but service dependency graphs, telemetry, interventions and candidate counts are materially different from semiconductor production, so those values are comparison points for evaluation design—not expected TAKT performance. (<https://doi.org/10.1016%2Fj.jss.2023.111724>; <https://openreview.net/attachment?id=qHaowcDTzP&name=pdf>; <https://zenodo.org/records/14590730>)  
Primary sources: Xin, Chen & Zhao, 2023, *Journal of Systems and Software*; Luan Pham et al., 2025, “RCAEval,” *WWW Companion 2025*, DOI `https://doi.org/10.1145/3701716.3715290`.

## Evaluating more than one corrective candidate

### Surrogate and multi-fidelity pre-screening

A surrogate or metamodel approximates an expensive simulator's input-output map. For each feasible lever \(a\), train

\[
\hat \Delta(a,x)
\approx
E\!\left[
L_{\rm baseline}-L_{\rm action}
\mid x,a
\right],
\]

with a predictive uncertainty \(\sigma_{\hat\Delta}(a,x)\). Rank by a conservative utility such as

\[
U_{\rm cheap}(a)
=
\hat \Delta(a,x)
-\beta\sigma_{\hat\Delta}(a,x)
-C(a),
\]

where \(C(a)\) captures energy, production and maintenance cost. Gaussian-process/co-kriging multi-fidelity methods were developed specifically to combine many cheap approximate evaluations with relatively few expensive high-fidelity runs. (<https://academic.oup.com/biomet/article-abstract/87/1/1/221217?login=false>; <https://doi.org/10.1098%2Frspa.2007.1900>)  
Primary sources: Marc Kennedy & Anthony O’Hagan, 2000, *Biometrika* 87(1), 1–13, DOI `https://doi.org/10.1093/biomet/87.1.1`; Alexander Forrester, András Sóbester & Andy Keane, 2007, *Proceedings of the Royal Society A* 463, 3251–3269, DOI `https://doi.org/10.1098/rspa.2007.1900`.

The strongest cheap signals for your surrogate are likely to be exactly those already computed by AMS: equipment posterior/rank, local innovation, RBC, causal-source score, fault family, operating state, lever magnitude, predicted downtime, and baseline economic state. The surrogate's training label should be **measured paired improvement from simulator branches**, not injected-fault identity. Otherwise localization truth leaks into action selection. That feature set is a TAKT design proposal; the general surrogate principle is established, but its predictive sufficiency for your simulator is not yet demonstrated. (<https://academic.oup.com/biomet/article-abstract/87/1/1/221217?login=false>; <https://www.informs-sim.org/wsc09papers/019.pdf>)

Multi-fidelity evaluation is useful only when a cheaper fidelity is correlated enough with the full result to rank candidates usefully. Examples could be reduced horizon, simplified physics, fewer stochastic seeds, frozen downstream coupling, or checkpoint-and-branch continuation. Your common engine has demonstrated save and exact restore in one intermediate-state example, but the internal brief explicitly says general cross-process replay savings and validated accuracy should not be assumed. [Common-engine brief](sandbox:/mnt/data/02-COMMON-ENGINE-BRIEF.md). Thus checkpoint branching is a promising engineering path, not yet an evidenced runtime reduction.

### Successive halving and racing

Successive Halving starts with \(n\) candidates, allocates a small resource to each, discards approximately the worst half, and increases resource for survivors. Jamieson & Talwalkar reported comparable test accuracies about an order of magnitude faster than uniform allocation in their hyperparameter experiments. Hyperband repeatedly applies such schedules and reported roughly \(6\times\)–\(70\times\) speedups over random search in its experiments, with results strongly dependent on the cost-resource relationship and overhead. These numbers are not transferable to factory simulation. (<https://proceedings.mlr.press/v51/jamieson16.html>; <https://jmlr.org/papers/v18/16-558.html>; <https://www.jmlr.org/papers/volume18/16-558/16-558.pdf>)  
Primary sources: Kevin Jamieson & Ameet Talwalkar, 2016, AISTATS, PMLR 51, 240–248, `https://proceedings.mlr.press/v51/jamieson16.html`; Lisha Li et al., 2018, *JMLR* 18(185), `https://jmlr.org/papers/v18/16-558.html`.

There is an important blocker in your current system: racing cannot save wall time if every candidate evaluation is an **indivisible deterministic 79 s full run**. Early stopping only helps if the resource is divisible—simulation horizon, replications, number of seeds, solver fidelity, subsystem detail, or some validated partial-run score. This follows directly from the assumptions of Successive Halving/Hyperband, where resource can be progressively allocated. (<https://proceedings.mlr.press/v51/jamieson16.html>; <https://jmlr.org/papers/v18/16-558.html>)

F-Race uses statistical evidence from repeated instances/evaluations to discard inferior configurations and focus computation on survivors. It is appropriate when candidates can be compared incrementally across seeds or scenarios; it is not appropriate as a magical shortcut for one atomic simulator call. (<https://www.academia.edu/63082359/A_racing_algorithm_for_configuring_metaheuristics>; <https://iridia.ulb.ac.be/~stuetzle/pub.html>)  
Primary source: Mauro Birattari, Thomas Stützle, Luis Paquete & Klaus Varrentrapp, 2002, “A Racing Algorithm for Configuring Metaheuristics,” GECCO 2002, pp. 11–18.

### OCBA when simulator output is stochastic

If each lever is evaluated across stochastic seeds, Optimal Computing Budget Allocation allocates more replications to candidates that are difficult to distinguish from the incumbent best and/or have high variance. For non-best alternatives \(i,j\), its classical asymptotic allocation is

\[
\frac{N_i}{N_j}
=
\frac{
(\sigma_i/\delta_{b,i})^2
}{
(\sigma_j/\delta_{b,j})^2
},
\]

where \(\delta_{b,i}=\mu_b-\mu_i\) is the estimated performance gap and \(\sigma_i\) the standard deviation. The best design receives

\[
N_b
=
\sigma_b
\sqrt{
\sum_{i\ne b}\frac{N_i^2}{\sigma_i^2}
}.
\]

The objective is to maximize probability of correct selection under a fixed total simulation budget. (<https://www.informs-sim.org/wsc25papers/inv197.pdf>; <https://cir.nii.ac.jp/crid/1361137044309139072>)  
Primary source: Chun-Hung Chen, Jianwu Lin, Enver Yücesan & Stephen E. Chick, 2000, “Simulation Budget Allocation for Further Enhancing the Efficiency of Ordinal Optimization,” *Discrete Event Dynamic Systems* 10, 251–270, DOI `https://doi.org/10.1023/A:1008349927281`.

In Chen et al.'s numerical experiments, OCBA reduced simulation cost by about 75% at PCS \(=99\%\) in one ten-design experiment, was more than three to four times faster than equal allocation in several ten-design tests, and about \(23\times\) faster in a 210-design buffer-allocation example. Those are **replication-budget** savings in their stochastic examples, not guaranteed wall-clock savings for TAKT. (<https://citeseerx.ist.psu.edu/document?doi=89d5670c7fc763402f65cb6f8aac77486785cccd&repid=rep1&type=pdf>)

## A concrete TAKT procedure

At each detected event, first produce an **equipment posterior/rank pool**, not a hard-coded “top five.” For every equipment item, compute normalized evidence from stage-local innovation, equipment-block RBC, lag-corrected onset, causal-source score, AMS fishbone prior and any validated maintenance history. Fuse the rankers initially with fixed RRF. Convert fused evidence to calibrated probabilities only if calibration is learned on training faults without test leakage. The candidate pool should expand until a data-driven stopping rule is met—for example cumulative posterior mass \(\sum_{i\in P}p_i\ge\tau\), or until the next candidate's score falls outside a bootstrap confidence envelope—not until an arbitrary fixed \(k\). RRF and nested validation are established; the posterior cutoff itself is a TAKT design choice to tune on training data. (<https://cormack.uwaterloo.ca/cormack/cormacksigir09-rrf.pdf>; <https://pubmed.ncbi.nlm.nih.gov/16504092/>)

For your present evidence, the first optimization target should be **retrieval**, because a correct maintenance lever appears effective once the correct equipment is actually tested. Measure, on held-out event groups,

\[
Hit@k=
\frac{1}{N}
\sum_{e=1}^{N}
\mathbf 1\{\text{true equipment}_e\in R_e[1:k]\}.
\]

Also report candidate-set size and “true equipment in adaptive pool.” Your existing 16/92 top-rank statistic is a Hit@1-like measure, but the 42/71 “several allowed” number has a different denominator and apparently a different answer rule, so it should not be presented as Hit@\(k\) unless the candidate-count and scoring rule are reconstructed exactly. The need to keep metric definitions and denominators separate is internal-project methodology, not an external published claim. [Factory-simulation brief](sandbox:/mnt/data/01-FACTORY-SIM-BRIEF.md).

Next run a **near-zero-cost feasibility filter** before any what-if. Remove candidate actions that are not currently adjustable, violate recipe/safety constraints, have already been executed or approved and therefore offer no remaining intervention, or apply to self-ending event families for which no current lever can shorten duration. Always include “do nothing / wait” for self-ending events and a “no feasible action” state. This does not improve localization; it prevents localization success from being wasted on impossible lever recommendations. Your consumable and people/incident/vehicle observations are project-specific provisional evidence. [Factory-simulation brief](sandbox:/mnt/data/01-FACTORY-SIM-BRIEF.md).

Then score all surviving equipment–lever pairs using the surrogate. Do **not** use full simulation to discover whether a candidate is obviously poor. The cheap score should predict physical clearance and economic utility separately:

\[
P_{\rm clear}(a\mid x),
\]

\[
E[\Delta L_{\rm econ}(a)\mid x],
\]

because your benchmark distinguishes physical clearance from economic acceptance. A simple acquisition score is

\[
A(a)
=
P_{\rm clear}(a\mid x)
\left(
E[\Delta L_{\rm econ}(a)\mid x]
-\beta\sigma_{\Delta L}(a)
\right)
-\lambda C_{\rm action}(a).
\]

This is a proposed decision rule; surrogate optimization and uncertainty-aware metamodeling are established, but these exact weights must be trained or policy-set for TAKT. (<https://academic.oup.com/biomet/article-abstract/87/1/1/221217?login=false>; <https://www.informs-sim.org/wsc09papers/019.pdf>)

Under the current 120 s deadline, reserve explicit overhead first:

\[
B_{\rm sim}=120-B_{\rm detect}-B_{\rm rank}-B_{\rm surrogate}-B_{\rm restore}-B_{\rm commit}.
\]

A candidate enters full simulation only if a measured worst-case runtime bound, not a mean runtime, fits the remaining budget. With the current mean-like 79 s observation, two serial candidates cannot be guaranteed inside 120 s. To change that, validate one of three mechanisms: a full branch runtime below 60 s; two truly concurrent simulation workers with independent restored states; or a cheaper first fidelity that can terminate weak candidates before they consume a full run. Parallelism reduces wall-clock time but not compute budget; checkpoint/replay savings should not be claimed until measured on the factory workload. (<https://jmlr.org/papers/v18/16-558.html>; <https://epubs.siam.org/doi/10.1137/16M1082469>)

If the simulator is stochastic, run candidates on **paired seeds** so comparisons use the same random conditions, and initially give every serious survivor a small equal seed budget. If additional replications fit, switch to OCBA/racing based on observed mean gaps and variances. If one full physics run is still indivisible and consumes 79 s, OCBA cannot create a second serial full evaluation; it becomes useful only after you expose replications or fidelity levels as divisible resources. (<https://cir.nii.ac.jp/crid/1361137044309139072>; <https://www.academia.edu/63082359/A_racing_algorithm_for_configuring_metaheuristics>)

Finally, make diagnosis **sequential and action-aware** rather than forcing certainty before acting. Decision-theoretic troubleshooting defines an optimal plan as observations and repairs minimizing expected cost, and explicitly allows a cheap repair to be chosen before further testing when its expected cost is lower. Under the single-fault assumptions in Heckerman, Breese & Rommelse, an observation–repair sequence is ordered by decreasing

\[
\frac{p_i}{C_i^o},
\]

where \(p_i\) is the component-fault probability and \(C_i^o\) the cost of observing/inspecting it. Their expected repair cost for a sequence is

\[
ECR(c_1,\ldots,c_n)
=
\sum_{i=1}^{n}
\left[
\left(
1-\sum_{j<i}p_j
\right)C_i^o
+
p_i(C_i^r+C^p)
\right].
\]

They also define the expected cost of making an optional observation \(o_i\),

\[
ECO(I,o_i)
=
C_i^o+
\sum_k
P(o_i=k\mid I)
ECR(I\cup\{o_i=k\}),
\]

and recommend the observation only when it lowers expected repair cost. (<https://www.microsoft.com/en-us/research/wp-content/uploads/1999/01/Decision-Theoretic-Troubleshooting.pdf>)  
Primary source: David Heckerman, John S. Breese & Koos Rommelse, 1995, “Decision-Theoretic Troubleshooting,” *Communications of the ACM* 38(3), 49–57, DOI `https://doi.org/10.1145/203330.203341`.

That principle maps unusually well to your equipment result: if direct maintenance of a plausible equipment item is cheap, reversible or low-risk relative to a wrong diagnosis, AMS should compare “repair now and observe” against “spend the remaining budget diagnosing more.” Breese & Heckerman extended the framework explicitly to observations, repair actions and configuration changes, with beliefs updated after each action. The contested part is whether TAKT satisfies the simplifying assumptions—especially single fault, independent action costs, and reliable post-repair observation—so use the framework as a decision layer, not the literal \(p_i/C_i\) rule unless those assumptions hold. (<https://www.microsoft.com/en-us/research/wp-content/uploads/1996/03/Decision-Theoretic-Troubleshooting-A-Framework-for-Repair-and-Experiment.pdf>; <https://www.microsoft.com/en-us/research/wp-content/uploads/1999/01/Decision-Theoretic-Troubleshooting.pdf>)  
Primary source: John S. Breese & David Heckerman, 1996, “Decision-Theoretic Troubleshooting: A Framework for Repair and Experiment,” UAI 1996, Microsoft Research PDF `https://www.microsoft.com/en-us/research/wp-content/uploads/1996/03/Decision-Theoretic-Troubleshooting-A-Framework-for-Repair-and-Experiment.pdf`.

The evaluation protocol should report four independent funnels: **localization** \(Hit@1/3/\text{adaptive pool}\); **lever feasibility**; **physical effect**; and **economic acceptance**. Use grouped outer splits by event/fault family, no future samples past the decision time, no injected-truth features, and bootstrap uncertainty over independent event groups rather than individual windows. Compare every new ranker/fusion/surrogate to the currently switched-on AMS baseline on exactly the same held-out events. Nested evaluation is established statistical practice; the grouping unit and “no future data” rule are required by the structure of this application and must be preregistered rather than tuned after results are seen. (<https://pubmed.ncbi.nlm.nih.gov/16504092/>; <https://jmlr.csail.mit.edu/papers/v11/cawley10a.html>)

| Recommendation for TAKT / AMS | Supporting source |
|---|---|
| Replace raw-deviation equipment ranking with propagation-corrected stage innovations. | Ding, Ceglarek & Shi 2002, *J. Manuf. Sci. Eng.*, `https://doi.org/10.1115/1.1445155`; Huang, Zhou & Shi 2002. (<https://www.tandfonline.com/servlet/linkout?type=Scholix&url=https%3A%2F%2Fdx.doi.org%2F10.1115%252F1.1445155>; <https://mpac.engr.wisc.edu/pdf/paper07.pdf>) |
| Add reconstruction-based contribution as a separate ranker; do not treat largest PCA contribution as root cause. | Alcala & Qin 2009, *Automatica*, `https://doi.org/10.1016/j.automatica.2009.02.027`. (<https://cal.unibg.it/wp-content/uploads/thesis/13-Alcala-Qin-Automatica-Reconstruction-based-contribution-for-process-monitoring.pdf>) |
| Correct rankings for physical lag and propagation using topology-constrained Granger/TE/PCMCI evidence. | Granger 1969; Schreiber 2000; Runge et al. 2019. (<https://www.scienceopen.com/document?vid=3da7047c-9e5b-4cd8-9dd6-eda2e29ae51e>; <https://pubmed.ncbi.nlm.nih.gov/10991308/>; <https://pubmed.ncbi.nlm.nih.gov/31807692/>) |
| Fuse several complementary rankers with fixed RRF first; delay high-capacity LTR until substantially more independent faults exist. | Cormack, Clarke & Büttcher 2009; Cawley & Talbot 2010. (<https://doi.org/10.1145/1571941.1572114>; <https://jmlr.csail.mit.edu/papers/v11/cawley10a.html>) |
| Evaluate equipment retrieval with explicit Hit@1/3/adaptive-pool recall; do not substitute classification accuracy. | CausalRCA metric definition; SECOM and TEP label structures. (<https://doi.org/10.1016%2Fj.jss.2023.111724>; <https://archive.ics.uci.edu/dataset/179/secom?trk=public_post_comment-text>; <https://www.sciencedirect.com/science/article/pii/009813549380018I>) |
| Use a learned cheap lever-effect surrogate before physics simulation. | Kennedy & O’Hagan 2000; Forrester, Sóbester & Keane 2007. (<https://academic.oup.com/biomet/article-abstract/87/1/1/221217?login=false>; <https://doi.org/10.1098%2Frspa.2007.1900>) |
| Use Successive Halving/racing only after simulation resource becomes divisible by fidelity, horizon or seeds. | Jamieson & Talwalkar 2016; Li et al. 2018; Birattari et al. 2002. (<https://proceedings.mlr.press/v51/jamieson16.html>; <https://jmlr.org/papers/v18/16-558.html>; <https://www.academia.edu/63082359/A_racing_algorithm_for_configuring_metaheuristics>) |
| Use OCBA for seed/replication allocation among close surviving actions, not as a shortcut for an indivisible 79 s run. | Chen et al. 2000, *Discrete Event Dynamic Systems*, `https://doi.org/10.1023/A:1008349927281`. (<https://cir.nii.ac.jp/crid/1361137044309139072>; <https://citeseerx.ist.psu.edu/document?doi=89d5670c7fc763402f65cb6f8aac77486785cccd&repid=rep1&type=pdf>) |
| Allow a cheap repair to be the next diagnostic action when its expected cost beats further information gathering. | Heckerman, Breese & Rommelse 1995; Breese & Heckerman 1996. (<https://www.microsoft.com/en-us/research/wp-content/uploads/1999/01/Decision-Theoretic-Troubleshooting.pdf>; <https://www.microsoft.com/en-us/research/wp-content/uploads/1996/03/Decision-Theoretic-Troubleshooting-A-Framework-for-Repair-and-Experiment.pdf>) |
| For the current 120 s / 79 s regime, treat “multiple full serial what-ifs” as blocked until runtime falls below 60 s, concurrency is available, or a validated lower fidelity is introduced. | Arithmetic from the project measurement plus multi-fidelity/early-stopping literature; project runtime is provisional internal evidence. [Factory brief](sandbox:/mnt/data/01-FACTORY-SIM-BRIEF.md) (<https://jmlr.org/papers/v18/16-558.html>; <https://epubs.siam.org/doi/10.1137/16M1082469>) |
