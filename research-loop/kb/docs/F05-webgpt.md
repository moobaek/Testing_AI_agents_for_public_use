---
id: F05-webgpt
question_id: F05
domain: factory-sim
source: webgpt
title: 전력으로 운전 상태 가르기 · 상태별 사전학습(데이터가 얇을 때)
origin: 무백의 AMS 방향 — 상태 먼저(완전 꺼짐 · 대기 · 풀가동 · 초기 생산), 상태별 패턴 · 룰 · 순위, 공통 + 상태별 사전학습
---
# F05 · 웹 GPT 딥리서치 원문

- 채팅: [https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1c3a-62c8-83e8-90ef-b40e2016372b](https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1c3a-62c8-83e8-90ef-b40e2016372b)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Operating-State-First Modelling for TAKT/AMS

## Executive finding

The proposed architecture is well supported in its **general form**, but not in the exact four-state vocabulary. The strongest evidence supports this sequence: infer a temporally coherent operating regime; retain uncertainty rather than forcing every sample into a state; build monitoring models conditional on regime; share statistical strength across regimes when data are thin; and choose the degree of pooling by leakage-free predictive comparison rather than by rule. Multi-mode process-monitoring literature shows that ignoring legitimate operating modes can create false alarms, while disjoint per-mode models can become unstable when each mode has little data. Hierarchical/partial-pooling and multi-task formulations give a principled middle ground. [1, 2, 3, 4]

The important correction is standards-related. **SEMI E167 and E175 do not establish TAKT's proposed `off / idle / full-power / ramp-up` taxonomy.** As of November 28, 2026, SEMI's official store still lists **SEMI E167-1213** and **SEMI E175-1116** as the current published revisions. E167 specifies host-to-equipment communications and a state model for equipment energy-saving mode; E175 specifies equipment-to-subsystem communication and sleep-level management. SEMI's separate S23 guide, currently listed as **SEMI S23-1021E2**, explicitly discusses *process, idle, rest, and sleep* modes. SEMI's terminology compilation defines E167 “idle mode” as energized and ready for processing but not actively moving material or processing, and “sleep mode” as energized but using less energy than idle. [5, 6, 7, 8, 9]

A revision of E167 is still active in SEMI's standards process: the October 14, 2026 North America Information & Control committee record lists Document 7187 for a **Cycle 2-2027 revision of E167/E167.1**, and a line-item E175 revision is also in progress. Therefore TAKT should treat SEMI terminology as an interoperability mapping, not as proof that SEMI standardizes TAKT's four analysis states. [10, 11]

For TAKT, the recommended production design is therefore a **soft-state semi-Markov regime layer**, using measured per-machine electrical signals wherever available, with `off`, `idle`, `processing/full-load`, `ramp-up`, `ramp-down`, and `unknown/ambiguous` as TAKT analysis classes. Downstream AMS models should consume state posterior probabilities or high-confidence state intervals rather than raw hard labels at every sample. The pooled-versus-state-specific decision should be learned separately for each AMS quantity—limits, patterns, PCA loadings, ranking parameters, and possibly cause models—using held-out seeds/events. That is a design recommendation based on the evidence below, not a SEMI prescription. [12, 13, 4]

## What is established about power-based operating-state identification

### Direct per-machine electrical measurement

There is substantial manufacturing evidence that machine operating conditions leave identifiable structure in electrical current or power. Yan, Lu, Liu, Zhang & Zhang (2022, *Sensors*) collected three-phase current from **20 XK713 milling machines across 400 blank-milling tests**, represented five operating states—starting, standby, spindle idling, air cutting and cutting—and trained wavelet/AlexNet classifiers. They report state-recognition performance around 97%; their ACNN comparison table gives **97.89% accuracy**, versus 85.17% linear regression, 89.17% BP and 91.56% LeNet-5, under their train/test experiment. They explicitly note that similar-power states were more easily confused and that their validation was milling-specific rather than a universal machine-state result. Wei Yan et al., 2022, *Sensors* 22, 6628, DOI `https://doi.org/10.3390/s22176628`. [14]

That result is useful evidence that electrical signatures can identify machining states, but it should **not** be interpreted as a likely TAKT accuracy: the paper used a balanced image dataset, augmentation and machines of one model; its authors explicitly state that the work was validated only on milling and needs further validation on other processes. [14]

Unsupervised approaches also exist. An 2019 *Procedia CIRP* study, “Automatic Time Series Segmentation as the Basis for Unsupervised, Non-Intrusive Load Monitoring of Machine Tools,” first separated near-constant from non-constant electrical segments, then used HDBSCAN for steady segments and agglomerative clustering plus dynamic time warping for transient segments on a real gear-manufacturing system. The study demonstrates feasibility without labelled training data; **a general state-classification accuracy figure was not found in the accessible primary-source abstract**. DOI `https://doi.org/10.1016/j.procir.2019.03.178`. [15]

Power-based sequence models are also established in machining. Cai, Shi, Shao, Wang & Liao (2018, *Journal of Cleaner Production*) combined information reasoning with an HMM for milling energy-efficiency-state identification. The accessible primary-source material establishes the HMM methodology but **a numerical operating-state classification accuracy was not found**. DOI `https://doi.org/10.1016/j.jclepro.2018.04.265`. [16]

Pantazis, Goodall, Conway & West (2019, *Mechanical Systems and Signal Processing*) used a continuous HMM with Gaussian-mixture emissions to segment machining power sequences. Their reported **1.12% mean absolute error for extracted cutting energy and 3.33% for spindle-acceleration energy are energy-feature extraction errors, not state-classification accuracies**; they should not be quoted as state accuracy. DOI `https://doi.org/10.1016/j.ymssp.2019.01.023`. [17]

A convenient generic HMM formulation for TAKT is

\[
z_t \sim \operatorname{Categorical}(A_{z_{t-1},:}),
\qquad
x_t\mid z_t=k\sim p_k(x_t),
\]

where \(z_t\) is the hidden machine state, \(A_{ij}=P(z_t=j\mid z_{t-1}=i)\), and \(x_t\) may contain active power \(P\), reactive power \(Q\), RMS current, harmonics and derivatives. Ordinary HMMs imply geometrically distributed state durations; hidden semi-Markov models instead attach an explicit state-duration distribution \(d_k(\tau)=P(D=\tau\mid z=k)\). Explicit durations are the main reason HSMMs are attractive when a machine should not plausibly switch `idle → full → idle` over a few noisy samples. HSMM duration modelling is well established in machine-condition and NILM literature. [12, 18, 19]

### Change points rather than instantaneous classification

Another established approach is to detect boundaries first and classify segments second. The 2023 *Procedia CIRP* machine-tool study “Data mining approach for production order identification in load profiles of machine tools” segmented industrial milling and turning load profiles by change points and clustered the resulting sequences; it reports that machining-cycle timestamps could be identified reliably, but **a numeric state-identification accuracy was not found** in the accessible primary-source text. DOI `https://doi.org/10.1016/j.procir.2023.09.104`. [20]

More broadly, change-point methods are established for manufacturing processes because mode transitions appear as changes in signal mean, slope, variance or multivariate structure. A 2022 manufacturing study formulated synchronous multi-signal change points using piecewise-linear regression, group LASSO and BIC, explicitly targeting operating-environment or equipment-state changes. [21]

For a scalar power signal, a basic segment model is

\[
P_t=\mu_j+\beta_j(t-\tau_j)+\epsilon_t,\qquad
\tau_j<t\le \tau_{j+1},
\]

and change-point inference estimates \(\{\tau_j,\mu_j,\beta_j\}\). For TAKT, this is often preferable to classifying every tick independently because the transition itself is treated as an object to estimate rather than as a collection of misclassified steady samples. This recommendation is an inference from the segmentation and multi-mode literature. [20, 21]

### Semiconductor equipment evidence and SEMI scope

There is direct semiconductor-equipment evidence for electrical state sensing. Ren & Li (2022, *Journal of Manufacturing Systems*) implemented a contextual sensor system on multiple semiconductor fabrication machines, including a PlasmaTherm system and an e-beam machine, using a power meter, finite-state-machine knowledge and component-level energy disaggregation. Their machine concepts included component states such as active, idle and off, and the paper reports successful real-time extraction of component states and energy usage. **A numerical overall state-classification accuracy was not found in the accessible primary-source material.** Yutian Ren & Guann-Pyng Li, 2022, *Journal of Manufacturing Systems* 62:87–101, DOI `https://doi.org/10.1016/j.jmsy.2021.11.010`. [22, 23]

This evidence is notably different from plant-level NILM. With a meter on a machine, \(x_t\) is directly associated with that machine and the problem is machine-state inference. With one plant/floor meter,

\[
P^{plant}_t \approx \sum_{m=1}^{M}P_{m,t}+\epsilon_t,
\]

and inferring each \(P_{m,t}\) or state \(z_{m,t}\) is **load disaggregation/NILM**, a materially harder inverse problem. Industrial NILM research can identify off, multilevel and variable loads, but disaggregation error, energy error and machine-state classification accuracy are distinct metrics and must not be interchanged. [24, 25]

Consequently, TAKT should use aggregate plant NILM only when per-machine power is unavailable, or as a consistency check. The semiconductor Ren & Li system is closer to your intended per-equipment regime classifier than household-style NILM because its meter observes semiconductor equipment directly and uses component logic. This is a design interpretation, not a published benchmark claim. [22]

## Handling transitions, spikes and state uncertainty

### What is established

Independent per-sample thresholding is vulnerable to rapid label chatter around boundaries. Time-dependent state models address this explicitly: transition-constrained Gaussian mixtures suppress frequent implausible mode switches, while HSMMs represent state residence time directly rather than inheriting the HMM's geometric-duration assumption. [13, 12]

A two-threshold hysteresis classifier is a simple engineering implementation:

\[
z_t=
\begin{cases}
\text{high},&P_t>\theta_{\uparrow}\\
\text{low},&P_t<\theta_{\downarrow}\\
z_{t-1},&\theta_{\downarrow}\le P_t\le\theta_{\uparrow},
\end{cases}
\qquad \theta_{\uparrow}>\theta_{\downarrow}.
\]

This exact TAKT equation is a **design choice**, not a SEMI definition. Its purpose is to introduce a dead band so noise around one threshold does not repeatedly flip the state.

A dwell requirement can be written

\[
\hat z_t=k
\quad\text{only if}\quad
P(z_{t-j}=k\mid x)\ge p_{\min}
\;\;\forall j=0,\ldots,n_k-1,
\]

with

\[
n_k=\left\lceil \frac{T_{\mathrm{dwell},k}}{\Delta t}\right\rceil .
\]

HSMMs implement the same idea probabilistically with a learned \(d_k(\tau)\), avoiding a single hard dwell constant. Duration-aware models are established; the specific \(T_{\mathrm{dwell},k}\) for TAKT is not universal and should be estimated from your data. [12, 19]

A useful derivative feature is

\[
r_t^{(h)}=
\frac{P_t-P_{t-h}}{h\Delta t}.
\]

Large positive \(r_t\) is evidence for ramp-up; large negative \(r_t\) is evidence for ramp-down. TAKT should therefore add **ramp-down**, even if the business-facing taxonomy initially listed only ramp-up, because collapsing both signs of a transient into one class destroys directional information. This is a recommended modelling choice; **no SEMI requirement for such a ramp-down state was found**.

### Deriving margins from the signal rather than inventing percentages

There is no established universal rule such as “use 5% hysteresis” or “require 10 seconds dwell” across semiconductor equipment. **No universal power-margin percentage was found.** Data-driven time scales are preferable.

Two established ways to estimate a relevant time scale are autocorrelation and spectral/dynamic-process analysis. Dynamic process-monitoring literature chooses temporal windows according to process dynamics rather than arbitrary sample counts; recent power-equipment work explicitly derives candidate window sizes from critical autocorrelation lags. [26, 27]

For a stable-state power residual \(e_t=P_t-\hat\mu_k\), define the sample autocorrelation

\[
\hat\rho(\ell)=
\frac{\sum_{t=1}^{N-\ell}(e_t-\bar e)(e_{t+\ell}-\bar e)}
{\sum_{t=1}^{N}(e_t-\bar e)^2}.
\]

A practical TAKT design is to estimate a correlation/settling time \(T_c\) from the first ACF decay or dominant spectral period and require a candidate new state to persist for a fraction or multiple of that physical time, then select the multiplier on held-out events. This is a **recommended design**, not an established universal constant. The literature supports using process time scale to define windows, but the multiplier remains application-specific. [27, 26]

For hysteresis amplitude, estimate stable-state noise robustly rather than use a percentage of rated power:

\[
\sigma_{\mathrm{MAD}}
=1.4826\;
\operatorname{median}\left(
|P_t-\operatorname{median}(P)|
\right),
\]

then start with candidate bands proportional to \(\sigma_{\mathrm{MAD}}\) and select the factor by false-transition versus detection-delay validation. That specific tuning recipe is a TAKT design choice; **an industry-standard value of the multiplier was not found**.

Spikes should normally be classified as `transition/unknown` unless there is enough duration evidence for a new state. Event-based NILM likewise distinguishes transient intervals from steady-state feature regions rather than mixing them. [28, 29]

### Preserve uncertainty

Hard assignment should not be mandatory. For a mixture/HMM/HSMM, retain

\[
\gamma_{t,k}=P(z_t=k\mid x_{1:T}),
\]

and define an uncertainty measure such as entropy

\[
H_t=-\sum_k\gamma_{t,k}\log \gamma_{t,k}.
\]

For TAKT, samples with \(\max_k\gamma_{t,k}<p_{\min}\), high entropy, conflicting electrical/non-electrical evidence, or a novel power signature should enter `unknown/ambiguous`. This is a design recommendation consistent with probabilistic multi-mode modelling; **a universal \(p_{\min}\) was not found**. Finite-Gaussian-mixture process monitoring explicitly uses posterior mode probabilities rather than requiring deterministic pre-assignment. [2]

This matters to AMS because a fault can itself alter electrical power. If the state classifier simply says “different power means another normal regime,” downstream state-conditioned limits can inadvertently normalize the fault. Multi-mode process-monitoring literature explicitly notes that normal mode transitions and faults can become confounded. [1]

The TAKT safeguard should therefore be: state classification answers **“which operating context is most plausible?”**, while a separate residual/anomaly channel asks **“is this observation plausible even within that context?”** Do not use the state label to erase the raw power residual. For example,

\[
a_t=(x_t-\mu_{\hat z_t})^\top
\Sigma_{\hat z_t}^{-1}
(x_t-\mu_{\hat z_t})
\]

or a posterior-averaged version

\[
a_t=\sum_k\gamma_{t,k}
(x_t-\mu_k)^\top\Sigma_k^{-1}(x_t-\mu_k).
\]

The second version is preferable around uncertain transitions because it propagates state uncertainty downstream. This is a recommended TAKT construction based on probabilistic multi-mode monitoring. [2, 13]

## Per-regime modelling when some states are thin

### Established multi-mode process monitoring

The process-monitoring literature strongly supports modelling legitimate operating modes separately when distributions differ. Zhao, Xu & Zhang (2004) proposed multiple PCA models because a single nominal PCA region can produce continuous warnings when a healthy process moves to another legitimate operating condition. [30]

Yu & Qin (2008, *AIChE Journal*) instead represented normal multi-mode operation as a finite Gaussian mixture and used Bayesian posterior probabilities for monitoring, illustrating the approach on a linear example, a continuous stirred-tank heater and the Tennessee Eastman benchmark. Jie Yu & S. Joe Qin, 2008, *AIChE Journal* 54:1811–1829, DOI `https://doi.org/10.1002/aic.11515`. [2]

Zhu, Song & Palazoglu (2012, *Journal of Process Control*) explicitly motivated multi-mode monitoring by product changes and capacity adjustments and showed that dynamic transitions can confound fault diagnosis if modes are not represented. DOI `https://doi.org/10.1016/j.jprocont.2011.08.002`. [1]

Thus the AMS idea of building pattern distributions, limits, PCA representations and rankings **conditional on operating regime is established in principle**. What is not established is that every downstream quantity must have a completely independent model in every regime.

### Partial pooling is the natural thin-state model

For a state-specific scalar parameter, complete pooling is

\[
\theta_k=\theta\quad \forall k,
\]

no pooling is

\[
\theta_k\ \text{estimated independently},
\]

and hierarchical partial pooling can be written

\[
\theta_k\sim\mathcal N(\mu_\theta,\tau_\theta^2),
\qquad
y_{ki}\sim p(y_{ki}\mid\theta_k).
\]

When \(n_k\) is small, the posterior for \(\theta_k\) shrinks toward \(\mu_\theta\); when a state has abundant distinct evidence, it can move farther away. That is exactly the statistical interpretation of “pre-train shared parameters across states and only state-specific parameters individually.” Empirical and methodological work on partial pooling shows that it can reduce the extreme prediction error of no-pooling models in small groups, while converging toward more state-specific estimates when data support heterogeneity. [4, 31]

For a linear AMS component this can be

\[
y_{it}
=
x_{it}^{\top}
(\beta_0+b_{z_{it}})
+\epsilon_{it},
\qquad
b_k\sim\mathcal N(0,\Sigma_b).
\]

Here \(\beta_0\) is the shared cross-state parameter and \(b_k\) is the state deviation. A neural equivalent is

\[
h=f_{\theta_{\mathrm{shared}}}(x),
\qquad
\hat y_k=g_{\phi_k}(h),
\]

which is classical multi-task learning: tasks share a representation while retaining task-specific outputs. Caruana's foundational formulation describes multi-task learning as learning related tasks in parallel through a shared representation to improve generalization. Rich Caruana, 1997, *Machine Learning* 28:41–75, DOI `https://doi.org/10.1023/A:1007379606734`. [3]

### Offline simulation pre-training

Using simulated batches to supply scarce fault or operating-mode data is established as a **source-domain training strategy**, but it does not prove real-world validity. Li, Gu, Zhang & Chen (2020, *Computers & Chemical Engineering*) trained fault-diagnosis models using computer-simulation data and applied domain adaptation because model/process mismatch is expected between simulation and physical plants. Their evaluation used two process benchmarks under varying model-plant mismatch. DOI `https://doi.org/10.1016/j.compchemeng.2020.106904`. [32]

That supports your internal design in which thin states receive a baseline pretrained on offline simulator batches, but **simulation-to-real validation for TAKT's semiconductor states is not established and was not found**. The correct claim is “simulation provides an informative prior/initialization”; it should not be called a validated real-factory state model without physical-equipment testing. [32]

A good partial-pooling implementation for TAKT is therefore

\[
\theta_{\text{machine},k}
=
\theta_{\text{global}}
+u_{\text{equipment-family}}
+v_{\text{machine}}
+w_k
+q_{\text{machine},k},
\]

with shrinkage priors on increasingly specific terms. That hierarchy is a TAKT design proposal, not a published semiconductor standard. It lets an under-observed `ramp-down` state borrow information from other machines, machine families and transitions while still learning a machine-specific correction when evidence appears.

## When state-specific models lose to pooling, and how to decide

State-specific modelling is not automatically better. It trades reduced bias against increased estimation variance. When regimes are genuinely different and each has enough data, independent models can win. When differences are small or state sample sizes are thin, independent estimates can overfit; complete or partial pooling can predict better. Empirical comparisons of complete, partial and no pooling show precisely this dependence on sample size, imbalance and interaction magnitude. [4, 31]

Multi-task learning has the same limitation. When tasks are insufficiently related, sharing parameters can create **negative transfer**, where a multi-task predictor is worse for a particular task than a separately trained one. Liu, Liang & Gitter (2019, AAAI) explicitly document this effect and identify task dissimilarity and dominance by one task group as mechanisms. [33]

Therefore do not encode “shared is always better” or “state-specific is always better.” For each AMS model family compare at least:

\[
M_0:\text{pooled},
\qquad
M_1:\text{independent by state},
\qquad
M_2:\text{partial pooling/shared+state deviation}.
\]

The winner should be selected by held-out predictive performance and, for monitoring, by downstream fault-localization/resolution performance—not by in-sample fit.

The comparison must be leakage-free. A random split of windows from the same simulated run or same injected event can let nearly identical temporal segments appear in train and test. Time-series evaluation literature warns that temporal dependence complicates ordinary cross-validation, and repeated-measure validation studies show large optimism when correlated observations from the same entity leak across folds. [34, 35]

For TAKT, use **outer splits by simulation seed and/or injected event**, keeping every window from one event/seed together. Inside each outer training fold, estimate states, thresholds, PCA dimensions, shrinkage strength and other hyperparameters. Never discover the state boundaries using the complete dataset and then claim the outer fold is untouched; that leaks test distribution information into the representation.

A useful state-weighted predictive score is

\[
L(M)
=
\sum_k w_k
\frac{1}{N_k}
\sum_{i:z_i=k}
\ell(y_i,\hat y_i^{(M)}),
\]

where \(w_k\) is chosen before seeing test outcomes. To prevent `idle` from overwhelming rare `ramp-up/down`, report both sample-weighted loss and macro/state-balanced loss. For your actual objective, also report the full AMS funnel **event by event**: state correct/uncertain → detected → correct equipment → correct cause → linked feasible lever → physically cleared → economically resolved.

Because the current internal bottleneck is ranking rather than raw detection, the most important experiment is not merely “did state accuracy rise?” but

\[
\Delta_{\mathrm{equip}}
=
I(\text{true equipment ranked first under new model})
-
I(\text{true equipment ranked first under baseline})
\]

and similarly for cause, lever and resolution on the **same event/seed**. Paired simulation using common random numbers is an established variance-reduction design because alternative policies are compared under matched stochastic conditions. Jack P. C. Kleijnen, 1988, *Management Science* 34:65–74, DOI `https://doi.org/10.1287/mnsc.34.1.65`. [36]

For binary paired outcomes such as “resolved versus not resolved,” exact McNemar-style matched-proportion tests are appropriate when the comparison unit is the same event; for continuous economic loss, use paired differences or a paired bootstrap at the event/seed level. Westfall & Troendle (2010) give exact multiple-McNemar procedures for matched proportions. [37]

## Retraining triggers and recommended AMS architecture

### Retraining triggers that are defensible

Retraining should be triggered by **evidence of distribution or performance change**, not merely elapsed wall time. Dataset-shift literature distinguishes changes in \(P(X)\), \(P(Y)\), \(P(X\mid Y)\) and \(P(Y\mid X)\); these can have different effects on prediction. [38]

For TAKT, a signal being added or removed is a **structural feature-schema change**, so the affected feature extractor, PCA/shared representation and dependent downstream models should be rebuilt or explicitly support missing/new channels. That conclusion follows from the model's changed input space; there is no meaningful way to claim the old PCA basis is unchanged after adding a variable whose covariance may be nonzero.

For gradual regime-mix shifts, monitor

\[
\pi_{k,t}=\frac{1}{W}\sum_{j=t-W+1}^{t}\gamma_{j,k}
\]

against the training mixture \(\pi_{k,0}\). A change in \(\pi_k\) alone does **not** prove \(P(X\mid z=k)\) changed, so it should first trigger recalibration/revalidation, not automatically destructive retraining. That distinction is important: a factory running more often at full load may change \(P(z)\) while all within-state physics remain stable.

Within each state, separately monitor the conditional feature distribution

\[
P_t(X\mid z=k)
\]

and downstream residual/performance distribution. A detector such as ADWIN maintains an adaptive window and declares drift when subwindows differ beyond a confidence-controlled threshold; it is an established streaming concept-drift approach. [39]

The state mixture itself can be monitored with, for example,

\[
D_{\mathrm{JS}}(\pi_t,\pi_0)
=
\frac12D_{\mathrm{KL}}(\pi_t\|m)
+
\frac12D_{\mathrm{KL}}(\pi_0\|m),
\qquad
m=\frac12(\pi_t+\pi_0).
\]

A universal \(D_{\mathrm{JS}}\) retraining threshold is **not found**; TAKT should calibrate its alert point by false-retrain cost and held-out drift scenarios.

Retraining should also be triggered when labelled online performance changes materially even if \(P(X)\) appears stable. Dataset shift can affect the conditional relationship relevant to prediction without creating an obvious marginal feature shift, so performance monitoring and feature-distribution monitoring are complementary. [38]

### Recommended state layer

For each machine \(m\), use low-cost electrical features at runtime:

\[
x_{m,t}
=
[
P,\ Q,\ I_{\mathrm{RMS}},
\Delta P/\Delta t,
\operatorname{Var}(P)_{W_s},
\operatorname{Var}(P)_{W_l},
\text{optional harmonics},
\text{equipment commands if available}
].
\]

Fit a six-state HSMM or transition-constrained probabilistic model over `off`, `idle`, `processing/full-power`, `ramp-up`, `ramp-down`, `unknown`. “Unknown” may be implemented as a rejection rule rather than a generative HSMM state. The explicit state names are TAKT design choices; the evidence supports temporal state models, not that particular taxonomy. [12, 13]

Where equipment has reliable GEM/PLC/recipe status, use it as auxiliary evidence or training labels rather than discarding it simply because power is the primary sensor. Electrical-only recognition is valuable for legacy/controller-independent monitoring, but authoritative machine status can resolve electrically overlapping regimes. The Yan study itself shows confusion when electrical signatures of two states are close. [14]

For the plant-level state, do not simply run machine-state NILM and call its output “plant operating state.” Define plant state from the joint machine posterior and directly measured aggregate power, for example

\[
\Phi_t
=
\left[
P_t^{plant},
\sum_m\gamma_{m,t,\mathrm{processing}},
\sum_m\gamma_{m,t,\mathrm{idle}},
\sum_m\gamma_{m,t,\mathrm{transition}}
\right].
\]

Then learn plant regimes on \(\Phi_t\). This explicitly separates **machine inference** from **plant aggregation**, avoiding a category error between NILM disaggregation and plant-state classification.

### Recommended downstream AMS structure

Keep one shared representation and shrink state-specific deviations:

\[
h_t=f_{\theta_s}(x_t),\qquad
\theta_k=\theta_s+\delta_k,
\qquad
\delta_k\sim\mathcal N(0,\Sigma_\delta).
\]

Use this pattern for state-conditioned feature normalization, pattern models and—insofar as practical—PCA/probabilistic-PCA parameters. Do **not** force every state to have a distinct PCA basis if held-out evidence says the shared basis predicts better.

For limit construction, use posterior-weighted state statistics rather than discarding boundary points:

\[
\mu_k=
\frac{\sum_t\gamma_{t,k}x_t}{\sum_t\gamma_{t,k}},
\]

\[
\Sigma_k=
\frac{\sum_t\gamma_{t,k}(x_t-\mu_k)(x_t-\mu_k)^\top}
{\sum_t\gamma_{t,k}},
\]

with covariance shrinkage/hierarchical regularization for thin states. This propagates state uncertainty instead of pretending every transition label is known exactly.

For AMS ranking, state conditioning should be allowed to affect a sensor's expected baseline but should **not suppress cross-state abnormality evidence**. A fault that increases etcher power must remain visible as a residual even if that power resembles another legitimate operating state. Maintaining both a state-conditional residual and an unconditioned/change-point score is the safest design supported by the multi-mode literature. [1, 21]

### Relation to the present AMS funnel and time budget

Your provisional internal results indicate that detection is already materially better than equipment localization, and that one what-if evaluation consumes most of the decision budget. Therefore the value proposition for the state layer is **not another expensive action simulation**. State inference, transition filtering, PCA and partial-pooling ranking should be inexpensive preprocessing that improves the ordering of candidate equipment **before** the approximately one action that can be simulated.

Given your present funnel, the acceptance criterion for this upgrade should therefore be paired improvement against the currently enabled AMS baseline in at least:

\[
\text{MRR}_{equip}
=
\frac1N\sum_i\frac{1}{\operatorname{rank}_i(e_i^*)},
\]

top-1 true-equipment rate,

\[
P(\operatorname{rank}(e^*)=1),
\]

true-cause rank, feasible-lever availability, and finally physical/economic resolution. A state classifier can achieve 97% state accuracy and still be useless if those downstream quantities do not improve; conversely a modest classifier may be valuable if it separates the states that currently cause ranking confusion. This is a design/evaluation conclusion, not a published TAKT result.

The `people / incident / vehicle` blocker also remains conceptually separate. Better operating-state identification may stop those events from corrupting normal machine-state baselines, but it cannot make a lever shorten a self-ending event when no such causal control exists. State modelling improves diagnosis; it does not create missing interventions.

The strongest blocker is therefore **causal action coverage**, not state recognition alone. Likewise, consumable faults with no remaining adjustable lever cannot become resolvable merely because the state model identifies them more cleanly. The state project should be judged primarily on whether it improves equipment/cause ranking and prevents false conditioning, not presented as a complete cure for the end-to-end resolution funnel.

## Established, contested, and recommended conclusions

**Established:** Electrical power/current can discriminate manufacturing operating states; sequence models, clustering and change-point segmentation are all used successfully in machine monitoring. Multi-mode monitoring is justified when healthy operating regimes have materially different distributions. HSMMs explicitly model duration, and hierarchical/multi-task models can share information across related thin-data tasks. [14, 15, 12, 1, 3]

**Established but often misunderstood:** SEMI E167/E175 concern energy-saving communications/state management, not a generic four-class power classifier. S23 supplies the more directly relevant process/idle/rest/sleep vocabulary. As of November 28, 2026, the official SEMI store still identifies E167-1213, E175-1116 and S23-1021E2 as current, while E167/E175 revision activity remains underway. [5, 6, 7, 10]

**Not established:** a universal hysteresis percentage, dwell time, rate-of-change threshold, posterior-confidence cutoff or drift threshold for semiconductor equipment. These values should be derived and selected from each signal's temporal/noise structure and validated against held-out events. **Not found** for any authoritative source establishing universal values.

**Not established:** that four states—off, idle, full power, ramp-up—are sufficient for all TAKT equipment. Ramp-down and unknown/ambiguous are defensible additions because transitions are directional and state evidence can be uncertain. This is a TAKT design recommendation, not a SEMI state model.

**Not established:** that simulator-pretrained state models automatically transfer to real fabs. Simulation-to-physical transfer has research support, but the literature explicitly treats model–plant mismatch as a domain-adaptation problem. [32]

**Recommended design:** use an HSMM/transition-constrained probabilistic state layer; derive time scales from stable-state autocorrelation/settling behavior; retain posterior state uncertainty; preserve a separate anomaly residual so faults cannot be “explained away” as modes; learn shared parameters plus shrunk state deviations; and choose pooled, independent or partial-pooling variants by nested event/seed-held-out evaluation. [12, 13, 4, 34]

| Recommendation for TAKT/AMS | Supporting source |
|---|---|
| Map SEMI terminology to TAKT, but do not claim SEMI defines `off/idle/full/ramp-up` | SEMI E167 official current abstract; SEMI E175 official current abstract; SEMI S23 current scope. [5, 6, 7] |
| Use measured per-machine electrical signals as primary state evidence; do not equate plant NILM metrics with machine-state accuracy | Yan et al., 2022, *Sensors*; Ren & Li, 2022, *J. Manufacturing Systems*. [14, 22] |
| Prefer temporally constrained state inference—HSMM or transition-constrained mixture—over independent sample labels | HSMM machine/NILM literature; transition-constrained GMM process monitoring. [12, 13] |
| Add `ramp-down` and `unknown/ambiguous`; propagate \(P(z=k\mid x)\) rather than forcing every transition into a normal state | Bayesian mixture monitoring and HSMM methodology. [2, 12] |
| Derive dwell/window scales from ACF/process dynamics; tune margins by held-out false-transition/delay cost, not a universal percentage | Dynamic PCA/window-selection literature. [27, 26] |
| Keep a state-conditioned model **and** a raw/change-point anomaly channel so power-changing faults are not normalized away | Zhu et al., 2012; manufacturing change-point work. [1, 21] |
| Use shared parameters plus hierarchical state deviations for thin regimes; let data decide how much to pool | Caruana, 1997; partial-pooling evidence. [3, 4] |
| Treat offline simulator batches as pretraining/prior information, not proof of real-fab validity | Li et al., 2020, *Computers & Chemical Engineering*. [32] |
| Compare pooled vs independent vs partial-pooling models with nested seed/event-held-out evaluation | Bergmeir, Hyndman & Koo, 2018; partial-pooling predictive evidence. [34, 4] |
| Trigger revalidation on schema change, conditional drift, regime-mix shift or performance drift; do not retrain merely because the mix changed | Dataset-shift diagnostics; ADWIN. [38, 39] |
| Judge the upgrade on paired equipment-rank → cause → lever → resolution outcomes under the same seeds, not state accuracy alone | Kleijnen, 1988 common-random-number simulation comparison; Westfall & Troendle, 2010 matched proportions. [36, 37] |

## Sources

1. Process pattern construction and multi-mode monitoring — <https://www.sciencedirect.com/science/article/pii/S0959152411001727>
2. Multimode process monitoring with Bayesian inference-based finite Gaussian mixture models — <https://aiche.onlinelibrary.wiley.com/doi/pdfdirect/10.1002/aic.11515>
3. Multitask Learning — <https://doi.org/10.1023%2Fa%3A1007379606734>
4. Partial-pooling comparison (Columbia University manuscript) — <https://sites.stat.columbia.edu/gelman/research/published/final_sub.pdf>
5. SEMI E167 — Specification for Equipment Energy Saving Mode Communications (EESM) — <https://store-us.semi.org/products/e16700-semi-e167-specification-for-equipment-energy-saving-mode-communications-eesm>
6. SEMI E175 — Specification for Subsystem Energy Saving Mode Communication (SESMC) — <https://store-us.semi.org/products/e17500-semi-e175-specification-for-subsystem-energy-saving-mode-communication-sesmc>
7. SEMI S23 — Guide for Conservation of Energy, Utilities and Materials Used by Semiconductor Manufacturing Equipment — <https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment>
8. SEMI Compilation of Terms (0324) — <https://www.semi.org/sites/semi.org/files/2024-05/CompilationTerms0324.pdf>
9. SEMI Compilation of Terms (0721) — <https://www.semi.org/sites/semi.org/files/2023-04/CompilationTerms0721.pdf>
10. CER — North America Information & Control Committee Meeting held on 10/14/2026 — <https://dom.semi.org/web/wstandards.nsf/a9007eac0de24c3e8825656a0067661b/4f1c47f55919c17f88258e9c005fd21a%21OpenDocument>
11. SNARF for Doc 7187 — <https://downloads.semi.org/web/wstdsbal.nsf/18a679096dfd445188256d35007d447d/1cd7ee2d35aa92d588258aa6006d02e5%21OpenDocument>
12. Hidden Semi-Markov Models for Predictive Maintenance — <https://onlinelibrary.wiley.com/doi/10.1155/2015/278120>
13. Multimodal process monitoring based on transition-constrained Gaussian mixture model — <https://www.sciencedirect.com/science/article/pii/S1004954120304651>
14. An Energy Data-Driven Approach for Operating Status Recognition of Machine Tools Based on Deep Learning — <https://www.mdpi.com/1424-8220/22/17/6628>
15. Automatic Time Series Segmentation as the Basis for Unsupervised, Non-Intrusive Load Monitoring of Machine Tools — <https://www.sciencedirect.com/science/article/pii/S2212827119304834>
16. Energy efficiency state identification in milling processes based on information reasoning and Hidden Markov Model — <https://www.sciencedirect.com/science/article/abs/pii/S0959652618313076>
17. An automated feature extraction method with application to empirical model development from machining power data — <https://www.sciencedirect.com/science/article/pii/S0888327019300238>
18. Real-time load disaggregation algorithm using particle-based distribution truncation with state occupancy model — <https://ietresearch.onlinelibrary.wiley.com/doi/full/10.1049/el.2013.3967>
19. A time-efficient factorial hidden Semi-Markov model for non-intrusive load monitoring — <https://www.sciencedirect.com/science/article/pii/S0378779621003539>
20. Data mining approach for production order identification in load profiles of machine tools: A change-point and clustering based analysis — <https://www.sciencedirect.com/science/article/pii/S2212827123008363>
21. A synchronous multiple change-point detecting method for manufacturing process — <https://www.sciencedirect.com/science/article/pii/S036083522200184X>
22. A contextual sensor system for non-intrusive machine status and energy monitoring (abstract) — <https://www.sciencedirect.com/science/article/abs/pii/S0278612521002405>
23. A contextual sensor system for non-intrusive machine status and energy monitoring (article) — <https://www.sciencedirect.com/science/article/pii/S0278612521002405>
24. Energy Disaggregation of Industrial Machinery Utilizing Artificial Neural Networks for Non-intrusive Load Monitoring — <https://www.sciencedirect.com/science/article/pii/S2666546824000739>
25. Semi-supervised learning with flexible threshold for non-intrusive load monitoring — <https://pmc.ncbi.nlm.nih.gov/articles/PMC11325277/>
26. Information criterion for determination time window length of dynamic PCA for process monitoring — <https://www.sciencedirect.com/science/article/pii/S157079460380158X>
27. KIEE — The Transactions of the Korean Institute of Electrical Engineers — <https://www.tkiee.org/kiee/ArticleDetail/RD_R/455096>
28. Practical Insights from Implementing Event-Based NILM Systems — <https://www.comsys.rwth-aachen.de/publication/2025/2025_breyer_practical-insights/2025_breyer_practical-insights.pdf>
29. NILM-based approach for energy efficiency assessment of household appliances — <https://link.springer.com/article/10.1186/s42162-020-00131-7>
30. A multiple PCA model based technique for the monitoring of processes with multiple operating modes — <https://www.sciencedirect.com/science/article/pii/S1570794604802104>
31. Using Bayesian Multilevel Whole Genome Regression Models for Partial Pooling of Training Sets in Genomic Prediction — <https://pmc.ncbi.nlm.nih.gov/articles/PMC4528317/>
32. Transfer learning for process fault diagnosis: Knowledge transfer from simulation to physical processes — <https://www.sciencedirect.com/science/article/pii/S0098135420301915>
33. Loss-Balanced Task Weighting to Reduce Negative Transfer in Multi-Task Learning — <https://cdn.aaai.org/ojs/5125/5125-13-8188-1-10-20190710.pdf>
34. A note on the validity of cross-validation for evaluating autoregressive time series prediction — <https://robjhyndman.com/publications/cv-time-series/>
35. Participant-Aware Model Validation for Repeated-Measures Data: Comparative Cross-Validation Study — <https://pmc.ncbi.nlm.nih.gov/articles/PMC13176815/>
36. Analyzing Simulation Experiments with Common Random Numbers — <https://pubsonline.informs.org/doi/10.1287/mnsc.34.1.65>
37. Multiple McNemar tests — <https://pubmed.ncbi.nlm.nih.gov/20345498/>
38. A unified framework for dataset shift diagnostics — <https://www.sciencedirect.com/science/article/pii/S0020025523011970>
39. Scalable Detection of Concept Drifts on Data Streamswith Parallel Adaptive Windowing — <https://hpi.de/fileadmin/user_upload/fachgebiete/rabl/publications/2018/ADWIN-EDBT2018.pdf>
