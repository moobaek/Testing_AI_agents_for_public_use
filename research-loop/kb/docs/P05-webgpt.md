---
id: P05-webgpt
question_id: P05
domain: common-engine
source: webgpt
title: 불확실성을 넣은 조정값 제안 — 예상 범위와 검증 수준을 어떻게 보여 주나
origin: 공통 엔진 급기 수분 시나리오(v1212) — 재료 · 경계조건 · 측정 오차의 불확실성을 조정값 제안에 반영
---
# P05 · 웹 GPT 딥리서치 원문

- 채팅: [https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1c9e-b7f0-83ee-bb89-ac3676cda273](https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1c9e-b7f0-83ee-bb89-ac3676cda273)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# TAKT 공통 물리 엔진의 불확실성·강건 최적화·검증 신뢰도 표시 체계

## 핵심 결론

TAKT 같은 공정 독립형 물리 엔진에서 “히터 2.4 kW, 38분” 같은 setpoint를 제안하면서 동시에 “결과가 어디까지 믿을 만한가”를 말하려면, **한 개의 신뢰도 점수나 한 개의 ±오차막대만으로는 부족하다.** 확립된 접근은 서로 다른 질문을 분리한다. 즉, 입력·경계조건·측정의 불확실성은 forward uncertainty propagation으로, 제약 만족은 robust 또는 chance-constrained optimization으로, 모델 자체의 부정확성은 model discrepancy·validation으로, 수치해석 오차는 solution verification으로, 그리고 “이 계산을 이 용도에 써도 되는가”는 context-of-use와 validation-domain/applicability 평가로 다룬다. NASA-STD-7009B는 실제로 verification, validation, uncertainty, sensitivity, use assessment, results robustness를 별도 요소로 기록하도록 요구하며, 결과 보고에는 best estimate뿐 아니라 uncertainty, capability/results assessment, caveat와 risk를 함께 포함하도록 한다. [1](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf)

따라서 TAKT의 내부 **65/100 성숙도 점수는 확률도 아니고, 예측구간의 coverage도 아니며, NASA·Sandia·ASME 표준 준수율도 아니다.** 특히 Sandia의 PCMM은 여섯 개 요소별 성숙도를 평가하는 구조이고, 보고서 자체가 이것이 예측 정확도나 응용 요구 만족 여부를 직접 판정하는 척도가 아니라고 명시한다. 후속 Sandia 자료는 더 명시적으로 “summary score”는 인위적이고 오해를 부를 수 있으므로 사용하지 말라고 경고한다. [2](https://www.sandia.gov/research/publications/details/predictive-capability-maturity-model-for-computational-modeling-and-simulat-2007-10-01/) [3](https://www.osti.gov/servlets/purl/2566690)

TAKT에 대한 최소 권고는 다음과 같다. **① 입력 UQ, ② 모델 discrepancy/validation, ③ robust 또는 joint chance constraint, ④ 최종 후보에 대한 독립적인 재평가, ⑤ validation-domain 거리 표시, ⑥ 조건을 만족하지 못하면 setpoint 자체를 보류**하는 구조다. 여기서 “보류”는 두 경우를 구분해야 한다. 수학적으로 admissible uncertainty set 전체에서 feasible point가 없음을 입증한 경우는 **infeasible**, 계산 예산·solver failure·표본 부족 때문에 확인하지 못한 경우는 **insufficient evidence**이다. NASA-STD-7009B도 evidence 부족과 model/use limit 초과를 명시적으로 경고하도록 하고, unexplained solver warning/error를 신뢰도 저하 요인으로 취급한다. [1](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf)

## 시스템 수준 불확실성 전파

### 무엇을 전파해야 하는가

TAKT의 Modelica/FMI 기반 시스템을 일반적인 DAE로 쓰면,

\[
F(\dot x,x,z,u,\theta,b,t)=0,\qquad
y(t)=h(x,z,u,\theta,b,t)
\]

로 둘 수 있다. 여기서 \(u\)는 setpoint, \(\theta\)는 물성·접촉열저항·확산계수 같은 parameter, \(b\)는 유입온도·습도·압력 같은 boundary condition이며, \(y\)가 제품 온도·잔류수분·압력 같은 quantity of interest다. 측정치로 경계조건이나 parameter를 추정했다면 측정 uncertainty와 covariance도 \((\theta,b)\)의 joint distribution에 포함해야 한다. JCGM 100:2008 GUM은 correlated inputs에 대해서 covariance 또는 correlation coefficient를 명시하도록 하고, propagation에 covariance 항을 포함하도록 규정한다. JCGM 101:2008은 joint PDF에서 입력 벡터를 뽑아 모델을 반복 실행하는 Monte Carlo propagation을 공식 보충 절차로 다룬다. [4](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf/cb0ef43f-baa5-11cf-3f85-4dcd86f77bd6?t=1659082531978&version=1.10) [5](https://www.vsl.nl/wp-content/uploads/2022/11/JCGM_100_2008_E.pdf) [6](https://www.bipm.org/en/doi/10.59161/jcgm101-2008) [7](https://www.bipm.org/documents/20126/2071204/JCGM_101_2008_E.pdf/325dcaad-c15a-407c-1105-8b7f322d651c?download=true&t=1716986453493&version=1.16)

선형화 가능한 경우 GUM의 1차 근사는

\[
u_c^2(y)
=
\sum_i\sum_j
\frac{\partial f}{\partial x_i}
\frac{\partial f}{\partial x_j}
\,\mathrm{Cov}(X_i,X_j)
\]

이다. 따라서 heater power calibration error와 inlet-temperature error가 같은 계측 체인에서 생기는 경우처럼 입력이 상관되어 있으면 독립 가정으로 \(\sum_i c_i^2u_i^2\)만 더하면 틀릴 수 있다. GUM은 동일 장비·기준·reference datum을 사용하는 경우 유의한 correlation이 생길 수 있다고 구체적으로 지적한다. [5](https://www.vsl.nl/wp-content/uploads/2022/11/JCGM_100_2008_E.pdf) [4](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf/cb0ef43f-baa5-11cf-3f85-4dcd86f77bd6?t=1659082531978&version=1.10)

### Sampling

Monte Carlo는 가장 일반적이다.

\[
\xi^{(n)}\sim p(\xi),\qquad
y^{(n)}=\mathcal M(u,\xi^{(n)}),
\quad n=1,\ldots,N.
\]

그 후 empirical quantiles, 예를 들어 \(q_{0.05},q_{0.95}\), 또는 constraint violation frequency를 계산한다. 장점은 stiff DAE, event, saturation, 비선형 phase change 등에도 black-box 방식으로 적용된다는 점이다. 비용은 기본적으로 **\(N\)회의 완전한 DAE integration**이다. Latin Hypercube Sampling(LHS)은 각 marginal distribution을 stratify하여 같은 \(N\)에서 단순 random sampling보다 많은 응용에서 더 안정적인 uncertainty/sensitivity estimate를 제공할 수 있고, correlated input을 보존하는 절차도 알려져 있다. 다만 모든 비선형 모델에 대해 일정한 speed-up factor가 보장되는 것은 아니다. Helton & Davis, 2003, *Reliability Engineering & System Safety* 81(1), 23–69. [8](https://www.sciencedirect.com/science/article/abs/pii/S0951832003000589) [9](https://www.sciencedirect.com/science/article/pii/S0951832003000589/pdfft?md5=6ebd58104f694838ca565ecde63d4cac&pid=1-s2.0-S0951832003000589-main.pdf)

Monte Carlo 추정의 전형적인 sampling error는 독립 표본에서 대략 \(O(N^{-1/2})\)로 감소하므로 tail probability, 예를 들어 failure probability \(10^{-3}\), 를 직접 추정하려면 평균값 추정보다 훨씬 많은 표본이 필요하다. TAKT가 최적화를 수백·수천 후보 setpoint에 대해 반복한다면, 각 후보마다 full Monte Carlo를 수행하는 것은 stiff DAE에서 빠르게 비용 지배적이 된다. **TAKT의 실제 Modelica/OpenModelica 모델에 대해 “몇 배 느리다”는 공개 근거는 not found**이며, 이는 solver tolerance, event 빈도, Jacobian reuse, FMU 형태와 병렬화 정도에 따라 벤치마크해야 한다.

### Polynomial chaos

generalized polynomial chaos(PCE)는

\[
Y(\xi)\approx
\sum_{|\alpha|\le p}
c_\alpha\Psi_\alpha(\xi)
\]

로 확률 입력을 orthogonal polynomial basis에 전개한다. \(d\)개의 uncertain variable과 total polynomial order \(p\)를 쓰면 full basis 수는

\[
K={d+p\choose p}
\]

이므로 dimension/order가 올라가면 빠르게 증가한다. Xiu & Karniadakis, 2002, *SIAM Journal on Scientific Computing* 24(2), 619–644은 stochastic differential equation에 generalized polynomial chaos와 Galerkin projection을 정식화했으며, 매끄러운 응답에 대해 spectral convergence가 가능한 점이 핵심 장점이다. [10](https://epubs.siam.org/doi/10.1137/S1064827501387826) [11](https://epubs.siam.org/doi/abs/10.1137/s1064827501387826)

PCE는 두 방식으로 쓸 수 있다. **Intrusive stochastic Galerkin**은 원래 방정식을 \(K\)개 coefficient system으로 확대하므로 기존 Modelica/FMU solver를 그대로 쓰기 어렵고, coupled system의 stiffness와 Jacobian 크기가 커질 수 있다. **Non-intrusive collocation/regression**은 기존 FMU를 그대로 반복 호출하므로 TAKT 구조와 훨씬 잘 맞지만 적어도 basis coefficient를 식별할 만큼의 model run이 필요하고 보통 oversampling이 필요하다. stiff system 전용 연구에서도 Galerkin, collocation, least-squares formulation의 효율 차이가 주요 문제로 다뤄져 왔다. 다만 일반 stiff DAE/FMI에 대해 “PCE가 Monte Carlo보다 항상 몇 배 빠르다”는 보편적 수치는 **not found**이다. [12](https://www.sciencedirect.com/science/article/abs/pii/S037847540900127X)

실무적으로는 phase change, valve switching, dry-out front, regime switch처럼 \(y(\xi)\)가 비매끄럽거나 discontinuous해지면 global low-order PCE의 장점이 약해질 수 있다. 반대로 uncertain dimension이 작고 response가 smooth하며 동일 model을 많은 setpoint에 반복 평가한다면 PCE surrogate의 amortization 효과가 크다. 원 논문이 보여주는 빠른 spectral convergence는 smooth stochastic dependence를 전제로 하므로 이를 arbitrary hybrid DAE 전체에 일반화하면 안 된다. [10](https://epubs.siam.org/doi/10.1137/S1064827501387826)

### Interval과 probability box

분포를 정당화할 데이터가 없는 epistemic parameter에는 확률분포를 억지로 주는 대신 interval

\[
\theta_i\in[\underline\theta_i,\overline\theta_i]
\]

로 두고

\[
Y\in
\left[
\inf_{\theta\in\Theta}\mathcal M(u,\theta),
\;
\sup_{\theta\in\Theta}\mathcal M(u,\theta)
\right]
\]

을 계산할 수 있다. 이는 “95% 확률”이 아니라 **허용한 set 안에서의 bound**다. 따라서 interval output을 95% prediction interval처럼 표시하면 안 된다. Interval propagation은 epistemic bound에는 보수적이고 명확하지만, high-dimensional nonlinear dynamics에서는 dependency와 wrapping 때문에 bound가 넓어지거나 global optimization 비용이 커질 수 있다.

Probability box(p-box)는 CDF 자체를 하나로 정하지 않고

\[
\underline F_Y(y)\le F_Y(y)\le\overline F_Y(y)
\]

로 표현해 aleatory variability와 distributional ignorance를 동시에 보존한다. Ferson 등의 probability-bounds analysis는 imperfectly known input distributions를 p-box로 표현하고 output CDF의 upper/lower bound로 전파한다. 이는 하나의 “확률분포를 알고 있다”는 가정보다 정직하지만 computationally demanding하며, 최근 engineering review 역시 p-box propagation을 여전히 계산량이 큰 문제로 평가한다. [13](https://www.sciencedirect.com/science/article/pii/S0951832005002528) [14](https://www.sciencedirect.com/science/article/abs/pii/S0951832004000560) [15](https://www.sciencedirect.com/science/article/pii/S0167473021000187)

TAKT에는 **혼합 접근**이 가장 자연스럽다. 반복 계측으로 충분히 식별된 inlet temperature/humidity와 sensor error는 joint probability distribution, 문헌 범위만 있는 contact resistance나 porous diffusivity는 interval 또는 p-box, 그리고 model discrepancy는 별도 uncertainty layer로 둔다. PCMM도 높은 maturity 수준에서 aleatory와 epistemic uncertainty를 분리해 propagation하고 해석하는 것을 요구한다. [16](https://www.osti.gov/servlets/purl/1480395)

## 강건·확률제약 setpoint 탐색과 “추천하지 않기”

### Robust optimization

target constraint를

\[
g_j(u,\xi)\le 0,\qquad j=1,\ldots,m
\]

라 하면 robust feasibility는

\[
g_j(u,\xi)\le0
\quad
\forall \xi\in\mathcal U,\ \forall j
\]

이다. 예를 들어 모든 admissible 물성·inlet-humidity 조합에서 제품온도가 상한 이하이고 잔류수분이 목표 이하가 되도록 한다. Ben-Tal & Nemirovski, 1998, *Mathematics of Operations Research* 23(4), 769–805는 uncertainty set 전체에 대해 constraint를 만족시키는 robust counterpart를 정식화했고, 특정 convex 구조에서는 tractable reformulation이 가능함을 보였다. [17](https://www2.isye.gatech.edu/~nemirovs/MOR_RCO_1998.pdf) [18](https://pubsonline.informs.org/doi/10.1287/moor.23.4.769)

따라서 TAKT에서 “robust mode”를 선택했다면 후보 \(u^\*\)가 uncertainty set 전체를 만족하지 못하는 경우에는 **명목조건에서는 성공하더라도 추천해서는 안 된다.** 허용 set \(\mathcal U\)가 지나치게 넓어 모든 후보가 탈락한다면 시스템은 “robust feasible set 없음”을 반환해야 한다. 단, nonconvex DAE 최적화에서 global infeasibility를 증명하지 못했다면 문구는 “no robust candidate found within search/solver limits”여야 하며 “물리적으로 불가능”이라고 쓰면 안 된다.

### Chance constraints와 joint constraints

확률모델이 충분히 정당화되면 chance constraint는

\[
\Pr\{g_j(u,\Xi)\le0\}\ge 1-\varepsilon_j
\]

로 쓸 수 있다. 그러나 온도와 수분을 동시에 만족해야 하는 TAKT의 경우 개별 marginal constraint보다

\[
\Pr\left\{
g_1(u,\Xi)\le0,\ldots,
g_m(u,\Xi)\le0
\right\}
\ge 1-\varepsilon
\]

인 **joint chance constraint**가 사용자 의미에 더 가깝다. 각 constraint가 각각 95% 만족한다고 해서 joint success가 95%라는 보장은 없다. dependence를 모르고 marginal percentages를 곱하거나 동일하게 해석해서는 안 된다.

Scenario approach는 uncertainty sample \(\Xi^{(1)},\ldots,\Xi^{(N)}\)에 대한 finite constraints를 풀어 확률적 feasibility 보장을 얻는 방법이다. Calafiore & Campi, 2005, *Mathematical Programming* 102, 25–46과 Campi & Garatti, 2008, *SIAM Journal on Optimization* 19(3), 1211–1230은 convex uncertain program에서 sample size와 violation probability/confidence를 연결하는 이론을 제시했다. 이 보장은 convexity와 sampling assumptions에 의존하므로 arbitrary hybrid Modelica DAE 최적화에 그대로 적용된다고 주장하면 안 된다. [19](https://iris.polito.it/handle/11583/1398191) [20](https://marco-campi.unibs.it/pdf-pszip/Campi-Garatti-exact.pdf) [21](https://epubs.siam.org/doi/abs/10.1137/07069821X?journalCode=sjope8)

### Optimizer selection bias와 독립 확인

같은 Monte Carlo sample로 수백 개 setpoint를 비교하고 가장 좋아 보이는 후보를 고르면, 선택된 후보의 estimated performance는 평균적으로 낙관적으로 편향될 수 있다. Smith & Winkler, 2006, *Management Science* 52(3), 311–322가 이를 “optimizer’s curse”로 설명한다. 따라서 TAKT의 최종 \(u^\*\)는 **search에 쓰지 않은 독립 random seed/sample set**으로 다시 평가해야 한다. [22](https://scholars.duke.edu/publication/798952) [23](https://ideas.repec.org/a/inm/ormnsc/v52y2006i3p311-322.html)

최종 independent confirmation에서 \(n\)개의 independent trials 중 \(k\)개가 joint constraints를 만족했다면 \(\hat p=k/n\)만 보고 “성공확률 99%”라고 하면 부족하다. true coverage \(p\)에 대한 binomial confidence interval을 함께 제시해야 한다. 특히 failure가 0개이거나 적을 때 normal approximation은 부정확할 수 있으며 NIST는 exact binomial 또는 Wilson/Agresti–Coull 계열을 안내한다. 이것이 **“conditional predictive interval의 coverage”와 “그 coverage 추정치에 대한 confidence”를 분리해야 하는 이유**다. [24](https://itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm) [25](https://itl.nist.gov/div898/handbook/prc/section2/prc241.htm) [26](https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/propconf.htm)

예를 들어 “모델 가정과 입력분포가 맞다면 다음 batch의 \(Y\)가 90% predictive interval 안에 들어간다”는 첫 번째 층의 진술이고, “독립 validation 40건에서 관측된 empirical coverage가 몇 %이며 그 binomial confidence interval은 무엇이다”가 두 번째 층이다. NIST도 prediction interval은 새 random observation의 범위를, confidence interval은 parameter/estimated quantity의 uncertainty를 다루는 서로 다른 개념으로 구분한다. [27](https://itl.nist.gov/div898/handbook/pmd/section1/pmd132.htm) [28](https://itl.nist.gov/div898/handbook/pmd/section5/pmd512.htm) [29](https://www.itl.nist.gov/div898/handbook/pmd/section5/pmd512.htm)

## 모델 형식 불확실성, calibration과 validation

### Model discrepancy

parameter uncertainty를 줄인다고 해서 model-form uncertainty가 없어지지 않는다. 가장 널리 쓰이는 표현 중 하나는

\[
y_{\mathrm{obs}}(x)
=
\eta(x,\theta)
+
\delta(x)
+
\epsilon,
\]

이다. \(\eta\)는 computer model, \(\theta\)는 calibration parameter, \(\delta(x)\)는 model discrepancy, \(\epsilon\)은 measurement error다. Kennedy & O’Hagan, 2001, *Journal of the Royal Statistical Society B* 63(3), 425–464는 이 Bayesian calibration 구조를 체계화했다. [30](https://www.asc.ohio-state.edu/statistics/comp_exp/jour.club/KennedyOHagan_2002.pdf)

이 접근의 중요한 의미는 **calibration으로 parameter를 잘 맞춘다고 해서 physics model이 validated된 것은 아니라는 것**이다. Calibration data를 사용해 \(\theta\)를 맞추면 그 데이터에 대한 residual은 작아질 수 있지만, 이는 independent predictive accuracy evidence가 아니다. Bayarri et al., 2007, *Technometrics* 49(2), 138–154는 field data와 model prediction을 비교하는 validation framework를 제시하고, validation을 “model이 reality를 충분히 나타내는가”라는 별도 질문으로 다룬다. [31](https://www2.stat.duke.edu/courses/Spring14/sta961.01/ref/BayaBergEtal2007.pdf) [32](https://www.tandfonline.com/doi/abs/10.1198/004017007000000092)

Kennedy–O’Hagan 형식도 만능은 아니다. \(\theta\)와 \(\delta(x)\)가 서로 보상할 수 있어 identifiability가 약해질 수 있으며, discrepancy prior 선택에 따라 parameter inference가 크게 달라질 수 있다. Brynjarsdóttir & O’Hagan, 2014, *Inverse Problems* 30, 114007은 discrepancy를 무시하면 physical parameter와 prediction이 biased되고 over-confident해질 수 있음을 보였다. 따라서 TAKT에서 discrepancy GP를 넣는 것 자체가 “검증된 uncertainty band”가 되는 것은 아니다. [33](https://doi.org/doi%3A10.1088/0266-5611/30/11/114007) [34](https://www.tonyohagan.co.uk/academic/pdf/simmach.pdf)

TAKT의 현재 공개 비교 데이터가 temperature-control lab dataset과 gypsum sorption dataset에 한정되고, independent experimental accuracy가 아직 accepted되지 않았다는 프로젝트 상태라면, 그 데이터에 fit/calibration된 결과를 “독립 validation”으로 표시해서는 안 된다. NASA-STD-7009B는 validation status, validation domain, validation에 사용한 referent/data, 아직 validation되지 않은 aspects를 별도로 기록하도록 요구한다. [1](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf)

### Bayesian model averaging

서로 합리적인 physics model이 여러 개일 때, 예를 들어 moisture transport model \(M_1,\ldots,M_K\)가 있다면 Bayesian Model Averaging(BMA)은

\[
p(y^\*|D)
=
\sum_{k=1}^{K}
p(y^\*|D,M_k)\,
p(M_k|D)
\]

로 model uncertainty를 prediction에 반영한다. Hoeting, Madigan, Raftery & Volinsky, 1999, *Statistical Science* 14(4), 382–401은 한 모델을 선택하고 그 모델이 확실한 것처럼 진행하면 model-selection uncertainty를 무시해 inference가 과도하게 확신적일 수 있음을 설명한다. [35](https://sites.stat.washington.edu/www/research/online/hoeting1999.pdf) [36](https://stat.uw.edu/research/tech-reports/bayesian-model-averaging)

그러나 BMA posterior weight를 “물리적으로 이 모델이 참일 확률”이라고 과도하게 해석하면 안 된다. 결과는 후보 model set, priors, likelihood와 data가 정의한 통계적 조건에 의존한다. 후보들이 모두 같은 중요한 physics를 빠뜨렸다면 BMA도 그 공통 model-form error를 제거하지 못한다. 따라서 TAKT에서는 BMA를 **plausible model ensemble 안의 uncertainty**로 표시하고, known missing physics는 별도 caveat로 유지하는 편이 안전하다.

### 수치 오차와 물리 discrepancy를 합치지 말 것

수치 error와 physical model discrepancy는 원인이 다르다. 예를 들어 stiff DAE integration tolerance, nonlinear iteration tolerance, spatial discretization, interpolation/FMU event localization은 verification 문제다. 반면 실제 drying mechanism을 빠뜨렸거나 elbow interaction을 무시한 것은 model-form/validation 문제다. Oberkampf & Trucano의 V&V 문헌은 code verification, solution verification, validation, error와 uncertainty의 구분을 핵심 원칙으로 삼는다. NASA-STD-7009B도 numerical approximation, insufficient discretization, convergence, finite precision에 따른 numerical error estimate를 별도 기록하도록 한다. [37](https://doi.org/10.1016%2FS0376-0421%2802%2900005-2) [38](https://explore.openaire.eu/search/publication?pid=10.1016%2Fs0376-0421%2802%2900005-2) [1](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf)

따라서 UI에서

\[
U_{\text{total}}
\neq
U_{\text{input}}
+
U_{\text{measurement}}
+
U_{\text{numerical}}
+
U_{\text{model}}
\]

처럼 단순 합산하는 관행은 원칙적으로 피해야 한다. 각 성분의 probabilistic/epistemic 의미와 dependence가 다르기 때문이다. 합성 distribution을 만들려면 각 성분의 statistical meaning과 dependence assumptions를 명시해야 하고, 그렇지 않으면 별도 component로 표시하는 것이 더 정직하다.

## NASA, Sandia, ASME를 TAKT에 어떻게 적용할 것인가

### NASA-STD-7009

현재 공개된 active revision은 **NASA-STD-7009B, 2024-03-05**이다. 2016년 NASA-STD-7009A보다 M&S development와 use 단계의 credibility assessment 구조가 개편되었고, capability assessment와 results assessment를 분리했다. [39](https://standards.nasa.gov/node/263) [1](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf)

7009B의 TAKT 관련 핵심 조항은 매우 직접적이다. §4.1.1.5는 verification, validation, uncertainty, sensitivity 및 assessment-level threshold를 **사전에 acceptance criteria로 기록**하도록 하고, §4.2.3은 verification 및 numerical-error 기록을, §4.2.5는 validation과 domain of validation을, §4.2.7은 uncertainty characterization을 다룬다. §4.3.1.5는 V&V domain 밖에서 model을 사용하면 limit의 종류, 초과 정도, 결과에 미치는 영향을 포함한 경고 placard를 요구한다. §4.3.8은 decision maker에게 best estimate, uncertainty, credibility-supporting assessments, explicit caveats, risk를 함께 보고하도록 한다. [1](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf)

7009B Appendix E의 capability level은 **0–4**이다. Level 0은 insufficient evidence, Level 1은 informal/limited evidence, Level 2는 documented/formal evidence와 sufficiently similar referent 수준, Level 3은 representative real-world environment와 rigorous practice/independent peer review, Level 4는 full operating range의 real operating environment와 comprehensive independent evidence에 가까운 수준이다. 이 level은 요소별 discrete step이며 partial credit을 의도하지 않는다. 또한 표준은 어떤 threshold level을 반드시 달성하라고 정하지 않고, project가 필요한 threshold를 정의하고 achieved-vs-threshold gap을 보고하게 한다. [1](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf)

### Sandia PCMM

Oberkampf, Pilch & Trucano, **SAND2007-5948**, 2007의 PCMM은 representation/geometry, physics/material model fidelity, code verification, solution verification, model validation, UQ/sensitivity의 여섯 축에 대해 **0–3 maturity level**을 사용한다. Level 0은 deterministic/judgment 중심, Level 1은 일부 model/data/UQ, Level 2는 중요 SRQ에 대한 quantitative validation과 separated aleatory/epistemic UQ, Level 3은 application-relevant validation, comprehensive UQ, independent review를 요구하는 방향이다. [2](https://www.sandia.gov/research/publications/details/predictive-capability-maturity-model-for-computational-modeling-and-simulat-2007-10-01/) [16](https://www.osti.gov/servlets/purl/1480395)

중요한 한계는 PCMM 자체가 “예측이 정확한가?” 또는 “engineering requirement를 통과했는가?”를 직접 판정하지 않는다는 점이다. 즉 TAKT의 65/100을 PCMM 65% 또는 “예측 성공확률 65%”로 변환하는 것은 근거가 없다. Sandia의 후속 credibility work도 maturity matrix를 planning/communication 도구로 사용하고 artificial summary score를 피하라고 권고한다. [2](https://www.sandia.gov/research/publications/details/predictive-capability-maturity-model-for-computational-modeling-and-simulat-2007-10-01/) [3](https://www.osti.gov/servlets/purl/2566690)

### ASME V&V 40

**ASME V&V 40-2018, *Assessing Credibility of Computational Modeling through Verification and Validation: Application to Medical Devices***는 computational model의 credibility requirement가 **model에 의존하는 정도와 잘못된 결정의 consequence, 즉 model risk에 비례해야 한다**는 risk-informed framework를 제공한다. ASME 공식 설명은 이 표준이 quantitative credibility score를 제공하는 것이 아니라 context of use에 맞춰 completed V&V evidence의 relevance와 adequacy를 평가하는 framework라고 명시한다. [40](https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices?trk=article-ssr-frontend-pulse_little-text-block)

FDA는 V&V 40을 의료기기 분야에서 공식적으로 활용하고 있으며, validation evidence가 context of use와 얼마나 가까운지, 즉 applicability를 중요하게 본다. parameter/QOI/domain이 validation condition과 멀어질수록 predictive credibility가 낮아진다는 개념이 핵심이다. 이 risk-informed 원리는 factory simulation에도 매우 유용하지만, **TAKT가 의료기기용 ASME V&V 40 “compliant”라고 말할 근거는 없다.** ASME 공식 공개 페이지는 표준이 타 분야에도 일반화 가능하다고 보지만 원래 application domain은 medical devices다. [41](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfstandards/detail.cfm?standard__identification_no=38534) [42](https://link.springer.com/chapter/10.1007/978-3-032-09180-2_5)

2026-11-28 기준 ASME V&V 40의 공개 공식 페이지에서 확인 가능한 판은 **V&V 40-2018**이며 stabilized maintenance 상태다. 전체 유료 표준 본문을 직접 확인하지 못했으므로 세부 clause 번호를 여기서 임의로 기재하지 않는다. **세부 clause 번호: not found/independently verified from publicly accessible authoritative full text.** [40](https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices?trk=article-ssr-frontend-pulse_little-text-block)

## 사용자에게 보여줄 최소 체계

TAKT는 NASA/PCMM 점수를 그대로 노출하기보다 **소수의 user-facing level을 별도로 정의하고, 그 뒤에 원 evidence matrix를 보존**하는 편이 좋다. 아래 네 단계는 **TAKT용 제안이며 NASA·Sandia·ASME가 규정한 threshold가 아니다.**

| 제안 레벨 | 사용자 의미 | 제안 gate |
|---|---|---|
| **E0 — 근거 부족 / 추천 보류** | 계산은 가능하나 setpoint 결정을 지지할 증거가 부족 | validation evidence 없음, 주요 physics가 application에 미검증, unresolved solver failure, 또는 validation domain에서 크게 벗어남 |
| **E1 — 탐색용** | 후보 탐색·what-if용 | numerical verification 수행, input UQ 일부 수행, 제한적 calibration/comparison 존재, independent validation은 없음 또는 매우 제한적 |
| **E2 — 의사결정 지원** | engineering decision의 한 입력으로 사용 | 주요 uncertainty propagation, correlation 고려, validation 가까운 domain, 독립 validation 또는 holdout evidence, robust/chance constraint 후 독립 confirmation |
| **E3 — 한정된 용도에서 강한 근거** | 명시된 COU·운전범위 안에서 높은 신뢰도의 decision support | application-specific acceptance criteria 충족, independent review, 주요 SRQ validation, numerical error 작은 수준 확인, UQ와 model discrepancy 기록, proposed use가 validation domain 안에 있음 |

이 체계는 **최솟값 규칙**으로 운영하는 편이 낫다. 예를 들어 geometry는 E3인데 validation은 E0이면 전체를 평균내어 E2로 만들지 않고 결과를 E0/E1로 제한한다. NASA 7009B도 factor별 attained level과 threshold gap을 별도로 보여주며, PCMM 또한 multi-axis maturity model이지 평균 점수 체계가 아니다. [1](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf) [16](https://www.osti.gov/servlets/purl/1480395)

각 setpoint 화면은 최소 다음 정보를 보여줘야 한다.

- **제안:** \(P=2.4\,\mathrm{kW},\ t=38\,\mathrm{min}\)
- **조건부 예측:** 예: residual moisture median 및 5–95% predictive interval. 이 숫자는 “가정한 uncertainty model과 model-discrepancy treatment가 맞다는 조건하의 범위”라고 명시한다.
- **constraint assurance:** 예: “joint success probability estimate 0.982; 독립 confirmation \(n=\dots\), binomial confidence interval \([\dots]\)” 또는 robust mode에서는 “specified uncertainty set 전체에서 constraint satisfied”.
- **dominant uncertainty:** 예: inlet humidity 42%, diffusivity 31%, contact resistance 12% 등. 단 sensitivity metric 정의를 함께 저장한다.
- **validation applicability:** “inside / near / outside validation domain”, 가장 가까운 test 조건과 차이.
- **model-form caveat:** 미검증 physics, 예를 들어 TAKT의 현재 open item인 closely spaced elbow interaction, arbitrary 3-D network, variable fluid property 등.
- **numerical status:** solver warning/failure rate, tolerance study 또는 discretization-error evidence.
- **evidence level:** E0–E3와 그 이유; 내부 65/100은 별도 project-management 정보로만 표시.

NASA-STD-7009B §4.3.8은 uncertainty와 caveat, risk를 result와 함께 보고하도록 하고, validation domain을 벗어난 사용은 placard하도록 요구한다. NASA의 실무 페이지도 caveat의 목적을 “misinterpretation을 방지하기 위한 정보”로 명시한다. [1](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf) [43](https://public.ksc.nasa.gov/mns/ms-use/)

### Validation distance

“검증점으로부터 얼마나 떨어져 있는가”는 반드시 보여줄 가치가 있지만 **모든 물리 모델에 통용되는 표준 단일 거리식은 not found**이다. ASME V&V 40/FDA 계열의 established concept는 validation parameter space와 context-of-use space의 overlap/proximity, 즉 applicability다. [42](https://link.springer.com/chapter/10.1007/978-3-032-09180-2_5) [44](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions?trk=article-ssr-frontend-pulse_little-text-block)

TAKT에서는 이를 정량화하기 위해, 예를 들어

\[
d_{\rm val}(x)
=
\min_i
\sqrt{
\sum_k
\left(
\frac{x_k-x_{ik}^{\rm val}}{s_k}
\right)^2
}
\]

를 **자체 지표**로 둘 수 있다. 여기서 \(s_k\)는 validation span, engineering tolerance 또는 physically meaningful scale이다. 이 식과 threshold는 표준이 아니라 TAKT가 정의한 metric임을 명확히 해야 한다. 더 안전한 표시는 “validation convex hull 내부/외부”, “각 주요 input별 validation range 초과량”, “가장 가까운 validation case”를 함께 제공하는 것이다. 단일 Euclidean distance만으로 physics extrapolation을 판단해서는 안 된다.

## 예상 오해와 방지 규칙

가장 흔한 오해는 **“90% predictive interval”을 “모델이 90% 맞다”라고 읽는 것**이다. Predictive interval은 정의한 probability model 조건하에서 future response의 범위를 나타내며, model correctness probability가 아니다. NIST도 prediction interval과 confidence interval을 명확히 구분한다. [27](https://itl.nist.gov/div898/handbook/pmd/section1/pmd132.htm) [29](https://www.itl.nist.gov/div898/handbook/pmd/section5/pmd512.htm)

둘째는 **epistemic interval을 probability로 읽는 것**이다. \([0.8,1.4]\times10^{-9}\,\mathrm{m^2/s}\)라는 diffusivity interval이 있다면 “95% 확률로 이 안”이라는 뜻이 아니다. 그런 probability statement를 하려면 distribution 또는 confidence construction의 근거가 따로 있어야 한다. P-box 역시 하나의 CDF가 아니라 가능한 CDF들의 bound다. [13](https://www.sciencedirect.com/science/article/pii/S0951832005002528) [14](https://www.sciencedirect.com/science/article/abs/pii/S0951832004000560)

셋째는 **calibration RMSE를 independent predictive accuracy로 읽는 것**이다. KOH calibration은 observed data를 사용해 parameter와 discrepancy를 추론하는 것이고, 같은 data에 대한 fit quality는 independent validation이 아니다. 독립 validation은 별도 data 또는 적어도 calibration에 사용하지 않은 holdout evidence가 필요하다. [30](https://www.asc.ohio-state.edu/statistics/comp_exp/jour.club/KennedyOHagan_2002.pdf) [31](https://www2.stat.duke.edu/courses/Spring14/sta961.01/ref/BayaBergEtal2007.pdf)

넷째는 **solver success를 physics validity로 읽는 것**이다. DAE가 수렴했다는 것은 numerical execution과 관련된 evidence일 뿐이고 real system을 올바르게 나타낸다는 validation evidence와 다르다. 반대로 solver failure가 발생한 sample을 UQ에서 조용히 삭제하면 output distribution이 편향될 수 있다. NASA는 execution warning/error와 failure mode를 기록하고 결과 보고에 경고하도록 요구한다. [1](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf)

다섯째는 **최적화에 사용한 sample에서 가장 좋은 후보가 실제로도 가장 좋다고 믿는 것**이다. optimizer’s curse 때문에 final candidate는 independent sample/seed에서 재확인해야 하며, 가능하면 이후 실제 plant data에서도 prospective confirmation을 수행해야 한다. [22](https://scholars.duke.edu/publication/798952)

## TAKT에 권하는 최소 구현

TAKT의 현 단계에서는 가장 복잡한 Bayesian hierarchy나 intrusive PCE부터 시작하기보다 다음 파이프라인이 비용 대비 가장 방어 가능하다.

먼저 각 model component마다 uncertainty registry를 만든다. 항목은 `value/range`, `type = aleatory | epistemic | measurement | numerical | discrepancy`, `distribution/interval`, `units`, `correlation group`, `source`, `valid domain`이다. 확률분포가 데이터로 뒷받침되지 않으면 임의의 Gaussian을 붙이지 말고 interval 또는 p-box 후보로 유지한다. Correlation은 joint sampling에서 보존한다. 이는 GUM의 covariance 기록 원칙 및 NASA의 uncertainty characterization 요구와 일치한다. [4](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf/cb0ef43f-baa5-11cf-3f85-4dcd86f77bd6?t=1659082531978&version=1.10) [1](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf)

두 번째로 nominal optimization 전에 modest LHS/Monte Carlo로 sensitivity screening을 수행한다. 작은 uncertain dimension과 smooth response가 확인되면 해당 component에만 non-intrusive PCE surrogate를 도입하고, event/regime switching이 큰 model은 sampling을 유지한다. PCE의 polynomial basis 증가가 \( {d+p\choose p}\)라는 점 때문에 모든 공통 엔진 input을 한 번에 고차 PCE로 넣는 것은 권하지 않는다. [10](https://epubs.siam.org/doi/10.1137/S1064827501387826)

세 번째로 setpoint search는 두 모드를 둔다. **Robust mode**는 specified epistemic set 전체에서 constraint를 만족하는 후보만 반환하고, **probabilistic mode**는 joint chance constraint를 사용한다. 온도·수분 목표는 개별 95%가 아니라 joint success criterion으로 평가한다. Search에 사용한 realization은 final confirmation set에서 제외한다. [17](https://www2.isye.gatech.edu/~nemirovs/MOR_RCO_1998.pdf) [20](https://marco-campi.unibs.it/pdf-pszip/Campi-Garatti-exact.pdf) [22](https://scholars.duke.edu/publication/798952)

네 번째로 final candidate \(u^\*\)에 대해 fresh samples로 full model을 다시 돌린다. 성공률뿐 아니라 binomial confidence interval, output quantiles, solver-failure fraction을 저장한다. Solver failure가 physics-valid domain에서 발생했다면 failure를 삭제하지 말고 별도 failure outcome으로 취급한다. Failure가 너무 많아 probability를 정당화할 수 없으면 E0/E1로 낮추고 proposal을 보류한다. [24](https://itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm) [1](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf)

다섯 번째로 validation ledger를 두어 각 physics model마다 calibration data와 independent validation data를 물리적으로 분리한다. Validation record는 QOI, input domain, geometry class, boundary conditions, instrumentation uncertainty, numerical settings, residual/error metric을 저장한다. NASA는 validation domain과 validation되지 않은 aspects 기록을 요구하고, ASME V&V 40의 risk-informed logic도 context of use와 validation evidence의 applicability를 중심으로 한다. [1](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf) [40](https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices?trk=article-ssr-frontend-pulse_little-text-block)

마지막으로 사용자에게는 숫자 하나가 아니라 **“prediction + evidence envelope”**를 보여준다. 즉 “예상 수분 4.1–5.0 g, conditional 90% interval; joint constraint success estimate 98.2%, confirmation confidence interval …; dominant uncertainty: inlet RH; validation: test range 내부이나 geometry는 유사계; numerical warning 없음; evidence E2” 식이다. 검증범위 밖이면 NASA 방식처럼 경고 placard를 붙이고, 결과를 자동으로 더 낮은 evidence level로 제한하는 것이 적절하다. [1](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf)

**제안 threshold에 대한 명시적 제한:** E0–E3의 구체적인 sample size, 허용 failure probability \(\varepsilon\), validation-distance cutoff, numerical-error tolerance, independent-test 개수는 사용자가 지정하지 않았고 어떤 인용 표준도 TAKT 공정 전체에 공통 숫자를 제공하지 않는다. 따라서 본 보고서는 숫자를 추정하지 않는다. 이 값들은 공정별 consequence와 decision risk를 기준으로 사전에 정해야 하며, 현재 단계에서는 **not specified / not found**로 두는 것이 맞다. ASME V&V 40과 NASA-STD-7009B 모두 application/context-specific acceptance threshold의 필요성을 강조하며 universal cutoff를 주지 않는다. [40](https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices?trk=article-ssr-frontend-pulse_little-text-block) [1](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf)

| TAKT에 대한 권고 | 뒷받침 근거 |
|---|---|
| 입력·경계조건·측정 uncertainty를 joint distribution/covariance와 함께 전파 | JCGM 100:2008 §§5.2, 7.2.7; JCGM 101:2008 [4](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf/cb0ef43f-baa5-11cf-3f85-4dcd86f77bd6?t=1659082531978&version=1.10) [7](https://www.bipm.org/documents/20126/2071204/JCGM_101_2008_E.pdf/325dcaad-c15a-407c-1105-8b7f322d651c?download=true&t=1716986453493&version=1.16) |
| 기본은 LHS/Monte Carlo, smooth·저차원 반복 문제만 non-intrusive PCE | Helton & Davis 2003; Xiu & Karniadakis 2002 [8](https://www.sciencedirect.com/science/article/abs/pii/S0951832003000589) [10](https://epubs.siam.org/doi/10.1137/S1064827501387826) |
| 분포 근거가 약한 epistemic input은 interval/p-box로 유지 | Ferson probability-bounds literature [13](https://www.sciencedirect.com/science/article/pii/S0951832005002528) [14](https://www.sciencedirect.com/science/article/abs/pii/S0951832004000560) |
| robust mode에서 uncertainty set 전체를 만족하지 않으면 proposal 보류 | Ben-Tal & Nemirovski 1998 [17](https://www2.isye.gatech.edu/~nemirovs/MOR_RCO_1998.pdf) |
| probabilistic mode는 개별 제약이 아니라 joint chance constraint를 평가 | Campi & Garatti 2008 [20](https://marco-campi.unibs.it/pdf-pszip/Campi-Garatti-exact.pdf) |
| optimizer가 선택한 후보는 독립 sample로 다시 확인 | Smith & Winkler 2006 [22](https://scholars.duke.edu/publication/798952) |
| calibration과 independent validation을 분리하고 model discrepancy를 별도 표시 | Kennedy & O’Hagan 2001; Bayarri et al. 2007; Brynjarsdóttir & O’Hagan 2014 [30](https://www.asc.ohio-state.edu/statistics/comp_exp/jour.club/KennedyOHagan_2002.pdf) [31](https://www2.stat.duke.edu/courses/Spring14/sta961.01/ref/BayaBergEtal2007.pdf) [33](https://doi.org/doi%3A10.1088/0266-5611/30/11/114007) |
| numerical error와 physical model discrepancy를 별도 evidence로 관리 | Oberkampf & Trucano; NASA-STD-7009B §4.2.3 [37](https://doi.org/10.1016%2FS0376-0421%2802%2900005-2) [1](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf) |
| credibility는 단일 65/100이 아니라 factor별 evidence와 achieved-vs-required gap으로 표시 | NASA-STD-7009B Appendix E; Sandia PCMM [1](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf) [16](https://www.osti.gov/servlets/purl/1480395) |
| validation-domain 밖 사용은 거리/범위 초과를 명시하고 경고 | NASA-STD-7009B §4.3.1.5; ASME V&V 40 applicability concept [1](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf) [42](https://link.springer.com/chapter/10.1007/978-3-032-09180-2_5) |
| 사용자 화면에는 결과 범위, dominant uncertainty, validation applicability, solver/numerical status, caveat를 함께 표시 | NASA-STD-7009B §4.3.8 및 NASA M&S guidance [1](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf) [43](https://public.ksc.nasa.gov/mns/ms-use/) |

## 출처

1. NASA-STD-7009B — https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf
2. Predictive Capability Maturity Model for computational modeling and simulation – Publications – Research — https://www.sandia.gov/research/publications/details/predictive-capability-maturity-model-for-computational-modeling-and-simulat-2007-10-01/
3. SAND2024-05983C Toward Improved Credibility Assessment and Communication — https://www.osti.gov/servlets/purl/2566690
4. JCGM 100:2008 — https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf/cb0ef43f-baa5-11cf-3f85-4dcd86f77bd6?t=1659082531978&version=1.10
5. Guide to the expression of uncertainty in measurement - JCGM 100:2008 (GUM 1995 with minor corrections - Evaluation of measurement data) — https://www.vsl.nl/wp-content/uploads/2022/11/JCGM_100_2008_E.pdf
6. JCGM101-2008 - BIPM — https://www.bipm.org/en/doi/10.59161/jcgm101-2008
7. Evaluation of measurement data - Supplement 1 to the GUM — https://www.bipm.org/documents/20126/2071204/JCGM_101_2008_E.pdf/325dcaad-c15a-407c-1105-8b7f322d651c?download=true&t=1716986453493&version=1.16
8. Latin hypercube sampling and the propagation of uncertainty in analyses of complex systems — https://www.sciencedirect.com/science/article/abs/pii/S0951832003000589
9. Latin hypercube sampling and the propagation of uncertainty in analyses of complex systems (PDF) — https://www.sciencedirect.com/science/article/pii/S0951832003000589/pdfft?md5=6ebd58104f694838ca565ecde63d4cac&pid=1-s2.0-S0951832003000589-main.pdf
10. The Wiener--Askey Polynomial Chaos for Stochastic Differential Equations | SIAM Journal on Scientific Computing — https://epubs.siam.org/doi/10.1137/S1064827501387826
11. The Wiener--Askey Polynomial Chaos for Stochastic Differential Equations (abstract) — https://epubs.siam.org/doi/abs/10.1137/s1064827501387826
12. Efficient uncertainty quantification with the polynomial chaos method for stiff systems — https://www.sciencedirect.com/science/article/abs/pii/S037847540900127X
13. Sensitivity analysis using probability bounding — https://www.sciencedirect.com/science/article/pii/S0951832005002528
14. Arithmetic with uncertain numbers: rigorous and (often) best possible answers — https://www.sciencedirect.com/science/article/abs/pii/S0951832004000560
15. Engineering analysis with probability boxes: A review on computational methods — https://www.sciencedirect.com/science/article/pii/S0167473021000187
16. Predictive Capability Maturity Model (PCMM): A credibility tool for PFM — https://www.osti.gov/servlets/purl/1480395
17. Robust Convex Optimization (Georgia Tech PDF) — https://www2.isye.gatech.edu/~nemirovs/MOR_RCO_1998.pdf
18. Robust Convex Optimization — https://pubsonline.informs.org/doi/10.1287/moor.23.4.769
19. Uncertain Convex Programs: Randomized Solutions and Confidence Levels — https://iris.polito.it/handle/11583/1398191
20. The Exact Feasibility of Randomized Solutions of Uncertain Convex Programs (author PDF) — https://marco-campi.unibs.it/pdf-pszip/Campi-Garatti-exact.pdf
21. The Exact Feasibility of Randomized Solutions of Uncertain Convex Programs — https://epubs.siam.org/doi/abs/10.1137/07069821X?journalCode=sjope8
22. The optimizer's curse: Skepticism and postdecision surprise in decision analysis — https://scholars.duke.edu/publication/798952
23. The Optimizer's Curse: Skepticism and Postdecision Surprise in Decision Analysis (IDEAS) — https://ideas.repec.org/a/inm/ormnsc/v52y2006i3p311-322.html
24. EXACT BINOMIAL CONFIDENCE LIMITS — https://itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm
25. 7.2.4.1. Confidence intervals — https://itl.nist.gov/div898/handbook/prc/section2/prc241.htm
26. Proportion Confidence Interval — https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/propconf.htm
27. 4.1.3.2. Prediction — https://itl.nist.gov/div898/handbook/pmd/section1/pmd132.htm
28. 4.5.1.2. How can I predict the value and and estimate the uncertainty of a single response? — https://itl.nist.gov/div898/handbook/pmd/section5/pmd512.htm
29. 4.5.1.2. How can I predict the value and and estimate the uncertainty of a single response? — https://www.itl.nist.gov/div898/handbook/pmd/section5/pmd512.htm
30. Bayesian calibration of computer models, J. R. Statist. Soc. B (2001) — https://www.asc.ohio-state.edu/statistics/comp_exp/jour.club/KennedyOHagan_2002.pdf
31. A Framework for Validation of Computer Models (Duke Statistics PDF) — https://www2.stat.duke.edu/courses/Spring14/sta961.01/ref/BayaBergEtal2007.pdf
32. A Framework for Validation of Computer Models — https://www.tandfonline.com/doi/abs/10.1198/004017007000000092
33. Learning about physical parameters: the importance of model discrepancy — https://doi.org/doi%3A10.1088/0266-5611/30/11/114007
34. Learning about physical parameters: The importance of model discrepancy (author PDF) — https://www.tonyohagan.co.uk/academic/pdf/simmach.pdf
35. Bayesian Model Averaging: A Tutorial — https://sites.stat.washington.edu/www/research/online/hoeting1999.pdf
36. Bayesian model averaging | University of Washington Department of Statistics — https://stat.uw.edu/research/tech-reports/bayesian-model-averaging
37. Verification and validation in computational fluid dynamics — https://doi.org/10.1016%2FS0376-0421%2802%2900005-2
38. Verification and validation in computational fluid dynamics (OpenAIRE) — https://explore.openaire.eu/search/publication?pid=10.1016%2Fs0376-0421%2802%2900005-2
39. Standard for Models and Simulations | Standards — https://standards.nasa.gov/node/263
40. Assessing Credibility of Computational Modeling through Verification and Validation Application to Medical Devices - ASME — https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices?trk=article-ssr-frontend-pulse_little-text-block
41. Recognized Consensus Standards: Medical Devices — https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfstandards/detail.cfm?standard__identification_no=38534
42. An Overview of the ASME V&V 40-2018 Standard — https://link.springer.com/chapter/10.1007/978-3-032-09180-2_5
43. M&S Use – Modeling and Simulations — https://public.ksc.nasa.gov/mns/ms-use/
44. Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions | FDA — https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions?trk=article-ssr-frontend-pulse_little-text-block
