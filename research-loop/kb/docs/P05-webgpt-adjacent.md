---
id: P05-webgpt-adjacent
question_id: P05
domain: common-engine
source: webgpt-adjacent
title: 불확실성을 넣은 조정값 제안 — 예상 범위와 검증 수준을 어떻게 보여 주나
origin: 공통 엔진 급기 수분 시나리오(v1212) — 재료 · 경계조건 · 측정 오차의 불확실성을 조정값 제안에 반영
---
# P05 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 공통 물리 엔진의 예측 범위와 설정값 보증: 이웃 분야에서 이전할 기술과 2021–2026년 동향

조사 기준일: 2026-11-29. 범위: 항공우주·원자력·전력 운용·화학공정 제어·로봇·통계/기계학습·의료기기·제조 디지털 트윈·기상/역학 예측. 일반 조사본인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P05/webgpt.md 를 GitHub에서 읽었다. 기존 보고서의 기본 UQ, Kennedy–O'Hagan, BMA, E0–E3, 독립 재평가, NASA/PCMM/V&V 40 설명을 전제로 한다. 여기서는 그 결론을 반복하지 않고 다른 분야의 구체적 사용례, 새로운 계산 기법, 실측 피드백과 수용/보류 규칙을 추가한다. 필수 고전 출처는 비교 기준으로만 재사용했다. Deep Research는 사용하지 않았다.

**근거 구분:** [확립] 수학적 정리·표준의 공개 확인 범위·재현 가능한 정의, [실증] 해당 논문의 실험/벤치마크에 한정된 결과, [제안] TAKT에 대한 설계 판단, [조건부/논쟁] 가정이나 모델 의존성이 커서 무조건 이전할 수 없는 방법. 'not found'는 이번 조사에서 적절한 공개 근거를 확인하지 못했다는 의미이며 존재하지 않는다는 주장이 아니다. 논문은 출판 연도와 온라인 선공개 연도를 구별했다. 출판사 접근 제한이 있는 경우 공개 초록·저자본/기관 메타데이터를 사용했고, 원문을 확인하지 못한 세부 수치나 유료 표준 조항은 추정하지 않았다.

## 1. 결론: 예측값 생성기에서 용도별 증거 계약을 가진 결정지원 엔진으로

[제안] TAKT의 핵심 개선점은 불확실성을 한꺼번에 크게 또는 작게 만드는 것이 아니라, **계산 비용과 물리 오차를 분리하여 보증을 점진적으로 높이는 것**이다. 항공우주는 값싼 모델을 비싼 모델의 통계적 보조로 쓰고, 원자력은 분포 자체의 불확실성을 보존하며, 전력계통은 물리적 상하한을 반영한 분포 강건 최적화를 사용한다. 로봇은 알려진 안전 조건에서만 탐색하고, 의료기기는 질문과 용도에 필요한 증거를 정한 후 모델을 사용한다. 감염병 예측은 실현된 결과로 구간의 폭과 포함률을 채점한다. 각각의 근거는 아래 표와 본문에 제시한다.

| 이웃 분야 | 이전할 핵심 기술 | 그대로 이전할 수 없는 것 | 출처 |
|---|---|---|---|
| 핵융합/항공우주 계산 | 다중 충실도 Monte Carlo, 다중 출력 통계 추정, 예산별 표본 할당 | 다른 물리계에서 나온 가속률, 상위 모델의 현실 정확도 | Farcaș 등 2023, https://doi.org/10.1016/j.cma.2023.115908 ; Dixon 등 2024, https://doi.org/10.1137/23M1607994 |
| 원자력 | 코드 간 연계 시 p-box, 내부 변동과 외부 인식 불확실성 분리 | 원전 인허가의 위험수준 및 설계 여유 | Duran-Vinuesa & Cuervo 2021, https://doi.org/10.1016/j.net.2021.02.010 |
| 전력/운용과학 | 분포 강건 확률제약, 물리적 지지집합, 예비 여유 | 선형 제약의 정확 재정식화를 비선형 하이브리드 DAE에 그대로 적용 | Arrigo 등 2022, https://doi.org/10.1016/j.ejor.2021.04.015 ; Chen 등 2024, https://doi.org/10.1287/opre.2022.2330 |
| 공정 제어/로봇 | 시나리오 트리, 이동 지평선 추정, 안전 탐색, 측정에 따른 재계산 | 실험 장비의 안전 보장을 미검증 공정에 자동 적용 | Fiedler 등 2023, https://doi.org/10.1016/j.conengprac.2023.105676 ; Berkenkamp 등 2023, https://doi.org/10.1007/s10994-021-06019-1 |
| 통계/ML | 투영 보정, 물리 사전분포, 예측 stacking, conformal 보정 | 가중치=모델의 진실 확률, 분포 이동 하에서 모든 조건의 보장 | Xie & Xu 2021, https://doi.org/10.1080/01621459.2020.1753519 ; Yao 등 2022, https://doi.org/10.1214/21-BA1287 ; Gibbs & Candès 2024, https://www.jmlr.org/papers/v25/22-1218.html |
| 의료기기/제조 | 질문별 증거, 생애주기 관리, 변경 후 재평가 | 의료 규제 준수 주장, 보편적인 등급 환산 | Nagaraja 등 2024, https://doi.org/10.1016/j.ymeth.2024.03.003 ; ASME VVUQ 50.1-2025 §1.1, https://www.asme.org/codes-standards/find-codes-standards/vvuq501-vvuq-50-1-guide-to-a-model-life-cycle-approach-that-incorporates-verification-validation-and-uncertainty-quantification |
| 기후/감염병/인지과학 | 증거 신뢰와 예측 확률 분리, 구간 점수, 사용자 해석 실험 | 기후 언어의 확률 기준 또는 일반인 실험 결과를 현장 엔지니어에게 그대로 적용 | IPCC AR6 WG1 2021 Ch.1 Box 1.1, https://www.ipcc.ch/report/ar6/wg1/chapter/chapter-1/ ; Bracher 등 2021, https://doi.org/10.1371/journal.pcbi.1008618 ; Padilla 등 2021, https://pmc.ncbi.nlm.nih.gov/articles/PMC7868089/ |

프로젝트 내부 전제(외부 검증 사실 아님): 2026-11-23 기준 자체 평가 65/100, UQ·실측 피드백 4/10, 독립 실험 정확도 채택 없음. 온도 제어 1,202점과 석고 흡착 37점 비교는 존재하나 아직 승인된 독립 실험 검증의 대체물이 아니다. 고정 유량의 평면 배관, 일정 단면의 막힌 채널, 두 습도 조건에서 동작이 확인되었다는 사실과 임의 3D 배관/연속 운전 영역 전체에서 유효하다는 주장은 별개다. 따라서 이 보고서에서 실측 없는 예측 범위나 물성 계수의 숫자는 만들어내지 않는다.

## 2. (a) 불확실성 전파: 계산량을 통제하는 이웃 분야의 방법

### 2.1 입력의 구조를 보존한다: 개별 숫자가 아니라 궤적과 공동 실현

[제안] 한 번의 공정 실행을

$$F(\dot x,x,z,u,\theta,b(t),t)=0,\qquad Y=H(x,z,u,\theta,b)$$

로 적는다. 시간 t [s], 미분 상태 x(예: 온도 [K], 수분 [kg]), 대수 상태 z(예: 압력 [Pa], 질량유량 [kg/s]), 설정값 u(히터 전력 [W], 지속시간 [s]), 물성 θ(예: 확산계수 [m²/s], 접촉 열저항 [K/W]), 경계 b(t)(온도 [K], 상대습도 [0–1], 공급 유량 [kg/s])를 구별한다. H는 종료 온도, 종료 수분 또는 전 공정의 최대 온도 등의 관심량(QoI) 추출기다. 제어 목표가 종료 조건이라도 안전 제약은 전 시간/공간에 걸쳐 평가할 수 있다.

공급 변동은 매 시간 독립 난수가 아니라, 센서의 시계열로 정당화할 수 있을 때 동일한 장비 편향 및 자기상관을 반영한 궤적으로 구성한다. 예를 들어 b(t)=μ(t)+Σ_k a_k φ_k(t), φ_k는 무차원 시간 기저, a_k는 b와 같은 단위의 계수다. 같은 물리 연결의 두 FMU는 동일한 a_k와 θ의 실현을 받아야 한다. 측정은 y_obs(t)=h(x(t))+β+e(t), β는 반복 실행에 공유되는 센서 편향, e는 관측 잡음이다. 이미 θ 사후분포에 반영한 계측 오차를 다시 독립 오차로 넣지 않는다. 실제 관측값 예측과 잠재 물리량 예측은 따로 보관한다. 이 구조는 JCGM 100:2008 GUM §5.2의 공분산 전파를 시스템에 옮긴 설계다. https://www.bipm.org/en/committees/jc/jcgm/publications

### 2.2 항공우주/핵융합: 다중 충실도 Monte Carlo (MFMC)

[확립] 제어변량의 이점을 가장 간단히 나타내는 식은 다음과 같다. 동일한 입력 실현 ξ에서 정밀 실행 Y_H=H(ξ), 축약 실행 Y_L=L(ξ)을 계산한다. N_H개 정밀·축약 쌍과 이를 포함한 N_L개 축약 표본(N_L≥N_H)을 사용하면

$$\widehat{\mu}_H=\bar Y_H^{N_H}+\alpha(\bar Y_L^{N_L}-\bar Y_L^{N_H}),$$

$$\alpha^*=\frac{\operatorname{Cov}(Y_H,Y_L)}{\operatorname{Var}(Y_L)},\quad
\operatorname{Var}(\widehat{\mu}_H)=\frac{\sigma_H^2}{N_H}
\left[1-\rho^2(1-N_H/N_L)\right].$$

여기서 σ_H²는 관심량의 분산 [QoI 단위²], ρ는 쌍의 상관계수 [-1,1], α의 단위는 H의 단위/L의 단위(동일 단위일 경우 무차원), N은 무차원 표본 수다. 위 식은 고정 α, 독립 동일분포의 기본 입력, 중첩 표본, 유한 분산을 가정한 2수준 제어변량의 직접 유도다. 표본 비용은 C=N_H c_H+N_L c_L+C_train, c_H/c_L는 각각 실행당 초 또는 core-second다. α를 같은 작은 표본에서 적응적으로 선택할 경우 이 단순 분산/불편성 설명에 그대로 의존하지 말고 독립 pilot 및 최종 확인을 둔다. 원리와 실제 구현: https://kiwi.oden.utexas.edu/research/multi-fidelity-uncertainty-quantification.php

[실증] Farcaș, Peherstorfer, Neckel, Jenko, Bungartz (2023), *Computer Methods in Applied Mechanics and Engineering*, 406, 115908은 저충실도 모델 학습과 Monte Carlo 비용을 함께 최적화한다. 핵융합 gyrokinetic GENE 사례에서 최대 약 두 자릿수 배의 가속, 한 컴퓨팅 노드에서 약 72일→약 4시간의 계산 사례를 보고한다. 이 결과는 해당 계산/추정량의 결과이지 TAKT의 예상 속도가 아니다. https://doi.org/10.1016/j.cma.2023.115908 ; 공개 저자본 https://arxiv.org/abs/2211.10835

[실증] Dixon, Warner, Bomarito, Gorodetsky (2024), *SIAM/ASA Journal on Uncertainty Quantification* 12(3), 1005–1049는 평균·분산·Sobol 주효과 추정량에 대한 다중 출력 공분산을 정리하고 진입·하강·착륙 궤적 예제로 활용했다. 온도/수분을 각각 독립 surrogate로만 다루는 대신 같이 계산되는 출력의 상관을 활용할 근거다. https://doi.org/10.1137/23M1607994

[제안] TAKT의 H는 기존 상세 열·수분/배관 결합 모델, L은 질량 및 에너지 수지를 보존한 축약 모델 또는 같은 모델의 거친 공간/시간 해상도다. 먼저 H와 L의 실행 비용·상관을 측정한다. 온도의 ρ가 높더라도 수분 또는 제약 위반 지시함수 I(g>0)의 ρ는 작을 수 있으므로 QoI별로 판단한다. 알려진 편향을 갖는 L을 단독 최종 모델로 승격하지 않는다. MFMC의 정밀 모델 평균에 대한 보증은 실물과 일치한다는 보증이 아니다. 실험상 공정별 ρ와 비용 비율: not found.

### 2.3 구조 신뢰성: 희소 PCE와 적응 설계

[확립/실증] Lüthen, Marelli, Sudret (2021), *SIAM/ASA Journal on Uncertainty Quantification* 9(2), 희소 다항 카오스 비교 연구는 희소 회귀 해법과 실험점 선택에 따라 평균제곱 근사오차가 몇 자릿수 규모로 달라질 수 있고 어느 하나가 모든 차원/표본수 조건에서 우세하지 않음을 보고한다. https://doi.org/10.1137/20M1315774 ; 저자기관 https://sudret.ibk.ethz.ch/publications/preprints-archive/2020-002.html

전체 PCE의 K=binom(d+p,p) 항(d 입력 차원, p 총차수) 대신 희소 집합 A를 찾는다. 한 예인 L1 정규화 회귀는

$$\widehat c=\arg\min_c\left\{\frac{1}{2N}\sum_{i=1}^N
(y_i-\sum_{\nu\in A}c_\nu\Psi_\nu(\xi_i))^2+\lambda\sum_\nu|c_\nu|\right\}.$$

Ψ는 무차원 기저, y와 c는 같은 QoI 단위, 위 표현의 λ는 QoI 단위이며 λ=0이면 보통 최소제곱형이다. 서로 독립인 표준화 입력의 정규직교 기저에서 평균 c_0, 분산 Σ_{ν≠0} c_ν². 제안 예시로 d=10, p=3이면 전체 286항이라는 조합론적 계산이 된다. 이 값은 표본 권장 수가 아니다. 독립 가정이 맞지 않는 입력은 공동 분포를 보존한 변환/기저가 필요하다. 희소화는 전체 물리의 희소성이라는 가정에 의존한다. 근거: 위 Lüthen 등 및 원 일반 조사.

[제안] smooth regime에서만 비침투식 PCE를 시험한다. 저차원, 고정 토폴로지, 증발/유동 전환 없음 같은 분류 안에서 훈련하고, 별도의 제약 경계·극단 입력에 대해 검증한다. 평균 오차가 작다고 희귀 위반을 잘 검출하는 것은 아니다. 특히 구조 자체가 달라진 3D 배관을 기존 평면 PCE 차원에 무조건 추가하지 않는다. PCE로 얻은 분산/민감도는 surrogate 오차를 별도로 표시한다. TAKT에서 최적 차수, 희소 항 수, λ, 검증오차: not found.

### 2.4 원자력: p-box와 tolerance bound를 혼동하지 않기

Duran-Vinuesa & Cuervo (2021), *Nuclear Engineering and Technology* 53(8), 2523–2533, 원자력 best-estimate-plus-uncertainty(BEPU)에서 서로 다른 계산 코드의 불확실성 연계를 위해 분포형 p-box와 nested sampling을 연구했다. 단일 tolerance interval로 후속 코드에 불확실성을 넘기는 문제를 다룬다. https://doi.org/10.1016/j.net.2021.02.010 ; 저자/서지 확인 https://www.kci.go.kr/kciportal/landing/article.kci?arti_id=ART002739046 . 공개 초록 확인, 출판사 직접 열람은 403; 해당 연구의 개별 실험 수치는 인용하지 않는다.

[확립] 가능한 분포의 집합 P가 있다면

$$\underline F_Y(y)=\inf_{P\in\mathcal P}P(H(\Xi)\le y),\quad
\overline F_Y(y)=\sup_{P\in\mathcal P}P(H(\Xi)\le y).$$

F는 무차원 누적확률, y는 QoI 단위. 내부는 정당화한 확률변동, 외부는 분포 모수/형태·종속성의 모호성이다. 제약 상한 y_max에서 보수적 만족확률은 하한 CDF \underline F_Y(y_max)이다. 여러 제약에 대해 한 개의 무차원 위반함수 G=max_j g_j/s_j를 정의하고 같은 공동 실현으로 F_G(0)을 평가한다(s_j는 g_j와 같은 단위의 양의 척도). 서로 다른 분포의 하한/상한을 독립 입력처럼 조립하면 의존성을 잃는다.

[제안] 구현은 우선 소수의 epistemic 구간/모수 경우에 대해 내부 MC를 실행한다. 비용은 N_outer×N_inner×c_H + 외부 탐색 비용이며, 유한 외부 탐색에서 찾은 CDF 범위는 추정일 뿐 참 p-box 외피 보증이 아니다. 정밀한 상하한이 필요하면 인증된 외부 최적화 또는 도달가능집합 방법을 사용한다. 초기에는 물성 구간과 실측 공급 변동의 혼합이 가장 자연스럽다. 상대습도는 정의된 RH 척도와 상변화 조건을 명시하고, 건조 모형의 질량·에너지 수지에 맞는 입력만 허용한다. p-box를 적용한 공정별 표본 예산과 수렴 보증: not found.

[확립: 독립 표본을 전제로 한 순서통계의 직접 유도] 단측 표본 최대값 M_N을 쓰면 연속 CDF F에서 P(F(M_N)≥p)=1-p^N. 따라서 목표 내용률 p와 신뢰도 1-β를 만족시키려면

$$N\ge \left\lceil\frac{\log\beta}{\log p}\right\rceil.$$

예를 들어 p=0.95, β=0.05를 사용자가 정했다고 가정하면 N=59이다. 이는 설명용 수학 결과이지 원전 규정이나 TAKT의 안전 기준이 아니다. 표본 최대가 물리적 최악값이라는 뜻도 아니고 임의 다변량/양측 tolerance에 그대로 적용되지 않는다. 복수 후보를 선택한 표본으로 재사용하면 독립 검증으로 해석할 수 없다. 원자력 문제 맥락은 위 Duran-Vinuesa & Cuervo, 일반적인 확률/샘플링 근거는 기존 조사.

### 2.5 자동제어의 interval reachability: 전 궤적 안전을 집합으로 검사

[실증/도구] CORA v2021(2021-08-04, TUM의 공식 릴리스)은 제약 다항 zonotope, 비선형 시스템의 적응 도달가능집합, 집합 기반 관측자를 지원한다. https://tumcps.github.io/CORA/pages/archive/v2021/index.html

$$\mathcal R(t)=\{x(t;x_0,u,b,\theta): x_0\in X_0,\,(b,\theta)\in\mathcal U\},\quad
\widehat{\mathcal R}(t)\supseteq\mathcal R(t).$$

[확립] 인증된 외부 근사라면 모든 t∈[0,t_f]에 대해 \widehat{\mathcal R}(t)⊆X_safe인 것이 안전의 충분조건이다. 외부 집합이 금지 영역과 겹치더라도 실제 위반이 증명된 것은 아니다. 단순 구간 사칙연산에서 동일 변수 중복에 의한 과대폭, 시간 전파의 wrapping이 발생한다. zonotope류는 상관된 집합 표현을 활용하는 방법이다. [제안] 온도 1–3 상태의 축약 모델처럼 구조를 분석할 수 있는 문제부터 적용하고, 기존 임의 FMU를 black-box로 여러 번 돌린 것에 '인증된 외부집합'이라는 명칭을 붙이지 않는다. 해당 CORA 버전이 TAKT의 임의 index·event DAE 및 FMI 결합을 완전하게 처리한다는 근거: not found.

### 2.6 stiff DAE: FMI의 미분과 저장 기능은 실행 횟수를 줄일 단서이지 UQ 증명은 아니다

[확립/공식 도구] Modelica Association, FMI 3.0.2 (2024-11-27) §2.2.12는 directional derivative Jv와 adjoint derivative vᵀJ 접근을 명시하며, ME에서 시간점, CS에서 통신점에 정의된 변수의 미분과 capability flag에 의존한다. FMU 상태 저장/복원도 해당 기능 지원 여부와 상태 제약을 확인해야 한다. https://fmi-standard.org/docs/3.0.2/

LLNL SUNDIALS IDAS는 DAE F(t,x,ẋ,θ)=0의 forward/adjoint sensitivity를 지원한다. 매끄러운 구간에서

$$s_i=\partial x/\partial\theta_i,\quad
F_{\dot x}\dot s_i+F_x s_i+F_{\theta_i}=0.$$

s_i의 단위는 상태 단위/θ_i 단위다. 초기조건과 대수 제약의 일관성도 필요하다. forward는 소수 파라미터에 대한 다수 출력, adjoint는 다수 입력에 대한 소수 목적량에 유리한 구조다. https://computing.llnl.gov/projects/sundials/idas ; SUNDIALS IDAS 사용자 문서 §§6.4.4, 6.4.5, https://sundials.readthedocs.io/en/latest/idas/Usage/FSA.html ; https://sundials.readthedocs.io/en/latest/idas/Usage/ADJ.html

[제안] (1) FMU별 지원 capability를 등록하고, (2) 제공 미분을 중앙차분/물리 단위 점검과 비교하고, (3) event 전후 미분 불연속을 감시한다. 국소 민감도 ∂Y/∂θ_i [QoI/θ_i]로 빠른 후보 탐색을 하되 안전 경계 근처는 full-run으로 확인한다. 저장·복원은 동일한 설정값/파라미터/외부 난수 궤적의 공통 과거를 공유할 때만 재사용한다. 과거 열 이력을 바꾸는 물성을 바꿨는데 기존 snapshot을 그대로 쓰면 새 실현과 일관되지 않을 수 있다. FMU 간 결합 잔차, RNG 상태, event 상태, solver 내부 상태까지 실행 재현성을 확인한다.

| 전파 방법 | 정밀 실행/비용(정의 또는 대략적 구조) | 채택 조건 | 실물 보증 여부 |
|---|---|---|---|
| iid MC | N회, 총 N c_H; 병렬화 시 wall time 별도 | 공동 입력분포와 유효 표본 | 조건부 통계만 |
| LHS/희소 PCE | N_train회 + surrogate 평가 + holdout | smooth, 저차 유효차원, 별도 경계오차 | surrogate 자체는 아님 |
| MFMC | N_H c_H+N_L c_L+C_train | 값싼 상관 보조모델, pilot | 상위 모델에 대한 통계만 |
| p-box | N_outer N_inner c_H + 탐색 | 분포 모호성 명시 | 인증 외부한계일 때만 집합 보증 |
| 도달집합 | 분할·집합 크기·시간길이 의존 | 지원되는 방정식/모드와 인증 | 수학 모델과 불확실성 집합 조건부 |
| DAE forward/adjoint | 확대/역방향 문제 및 checkpoint 비용 | 미분 가능성 및 접근 가능한 DAE | 국소 민감도이지 보증 아님 |

표의 비용식은 정의/설계식이며 실제 시간 측정치는 아니다. 출처: https://doi.org/10.1137/20M1315774 ; https://doi.org/10.1016/j.cma.2023.115908 ; https://doi.org/10.1016/j.net.2021.02.010 ; https://tumcps.github.io/CORA/pages/archive/v2021/index.html ; https://computing.llnl.gov/projects/sundials/idas . TAKT OpenModelica/FMUs에서 일관된 실측 속도 배율, 메모리 상한, stiff solver의 최적 tolerance: not found. 같은 관심량·정확도·컴퓨팅 자원으로 실험해 보고할 것.

## 3. (b) 강건 및 확률제약 설정값 검색: 분포 강건성, 피드백, 안전 탐색

### 3.1 전력 운용의 Wasserstein distributionally robust chance constraint (DRCC)

[확립] 일반 확률제약은 주어진 P에 의존한다. 데이터가 적어 P를 확정할 수 없으면 경험분포 P_hat_N=N^{-1}Σ_i δ_{ξ_i} 주변의 분포 집합을 이용할 수 있다.

$$\mathcal P_r=\{Q:W_1(Q,\widehat P_N)\le r,\ \operatorname{supp}(Q)\subseteq\Xi_{\rm phys}\},$$

$$\min_{u\in U}J(u),\qquad
\sup_{Q\in\mathcal P_r}Q\{G(u,\Xi)>0\}\le\varepsilon.$$

W_1(P,Q)=inf_π E_π[d(ξ,ξ')]이며 π는 주어진 두 주변분포를 가진 결합, d는 입력 간 거리다. kg/s, K 등의 단위를 그대로 더하지 않고 각 척도로 정규화하면 W_1과 r은 무차원이다. ε는 한 배치 전체 제약의 허용 위반확률(0–1), J는 비용 [원] 또는 에너지 [J] 등 사전 지정한 단위. G는 안전 또는 제품 목표의 최대 정규화 위반량이다.

[확립/조건부] Chen, Kuhn, Wiesemann, *Operations Research* 72(1), 410–424 (2024; online 2022)은 우변 불확실성을 가진 개별/결합 제약에서 정확한 혼합정수 원뿔 정식화를 제시했다. 같은 저자들의 2023 *Operations Research Letters* 51(3), 226–233은 CVaR, Bonferroni 등의 근사가 데이터 기반 설정에서 임의로 나빠질 수 있고 일반적으로 서로 우열이 없음을 보인다. https://doi.org/10.1287/opre.2022.2330 ; https://doi.org/10.1016/j.orl.2023.02.008 ; 공개 저자본 https://arxiv.org/abs/2206.00231

[실증] Arrigo, Ordoudis, Kazempour, De Grève, Toubeau, Vallée (2022), *European Journal of Operational Research* 296(1), 304–322는 풍력 등 공급의 물리적 지지집합(0~설치 용량)을 반영한 energy/reserve dispatch를 별도 표본으로 평가했다. 저자들은 비용·공급중단 간 절충의 개선을 보고한다. 지지집합 추가 후 쌍선형 문제가 되며, 반복 알고리즘이 전역 최적해에 수렴한다고 일반적으로 증명한 것은 아니다. https://doi.org/10.1016/j.ejor.2021.04.015 ; 기관 저자본 https://orbi.umons.ac.be/handle/20.500.12907/34403

[제안] 건조기의 inlet RH, 온도, 유량 실측 궤적과 물성의 물리적 가능 범위를 함께 사용한다. 데이터 수, 거리 metric, regime별 데이터 이동에 따라 r을 설정하고 독립 시험으로 보정한다. r이 커질 때 에너지·시간 비용 증가 또는 feasible set 감소를 표시한다. 단일 r을 모든 공정에 공유하지 않는다. TAKT용 ε, r, 물리집합 추정범위: not found. DRCC의 확률 보증 역시 실제 분포가 ambiguity set에 있다는 가정에 달려 있다.

CVaR 대체의 의미도 분명히 한다. 무차원 손실 G의 상위 ε 꼬리의 평균에 해당하는 위험량은

$$\operatorname{CVaR}_{1-\varepsilon}(G)=\inf_{\tau\in\mathbb R}\left[\tau+\frac{1}{\varepsilon}E[(G-\tau)_+]\right].$$

조건에 따라 CVaR≤0은 위반확률 제약의 충분조건으로 사용할 수 있으나, 두 문제가 동등하다고 주장할 수 없다. 물리 안전에 대한 예외 없는 제한과 경제적 품질에 대한 확률 허용을 별개로 설정한다. 출처: 위 Chen 등 2023.

### 3.2 화학공정 제어: 한 번 정한 설정값 대신 재계획 가능한 계약

Fiedler, Karg, Lüken, Brandner, Heinlein, Brabender, Lucia (2023), *Control Engineering Practice* 140, 105676, 'do-mpc: Towards FAIR nonlinear and robust model predictive control' 및 공식 문서는 비선형/경제적 MPC, DAE, orthogonal collocation, robust multi-stage MPC, moving horizon estimation(MHE)을 통합한다. https://doi.org/10.1016/j.conengprac.2023.105676 ; https://www.do-mpc.com/en/latest/index.html

[제안] 고정 power/time의 오프라인 설정값과 피드백을 통한 재계획을 구분한다. 공급이 시간에 따라 바뀌는 drying loop의 경우 다음 형태의 시나리오 MPC를 선택적으로 도입한다.

$$\min_{u_{0:H-1}}\sum_s w_s\left[\sum_{k=0}^{H-1}\ell(x_k^s,u_k^s)\Delta t+\ell_f(x_H^s)\right]$$

$$x_{k+1}^s=\Phi_{\Delta t}(x_k^s,z_k^s,u_k^s,\xi_k^s),\quad
G_k^s\le0,\quad u_k^s=u_k^{s'}\quad
\text{if histories through decision }k\text{ coincide}.$$

H는 예측 스텝 수, Δt[s], w_s≥0, Σw_s=1, ℓ는 비용률 [원/s], ℓ_f는 종료 비용 [원], G는 정규화 제약, Φ는 적분된 DAE 전이. 마지막 식은 미래 공급 조건을 아직 관측하지 못한 시점에 시나리오별 서로 다른 전력을 미리 선택하는 오류를 금지한다(non-anticipativity). 분기 수 B, 완전 분기 깊이 H_r인 트리의 말단 수는 단순 계산으로 B^{H_r}; 실제 강건 지평선을 줄이는 설계는 과도한 비용을 막되 누락된 후반 변동의 강건성은 따로 시험해야 한다.

실측 온도/수분의 관측값을 받은 후

$$\min_{x_{k-L},\theta,w}\|x_{k-L}-\bar x\|^2_{P^{-1}}+
\sum_{i=k-L}^{k}\|y_i^{obs}-h(x_i)\|^2_{R^{-1}}+
\sum_{i=k-L}^{k-1}\|w_i\|^2_{Q^{-1}}$$

를 동역학/물리적 경계와 함께 풀어 MHE를 구현할 수 있다. L은 관측 지평선 스텝 수, w는 상태전이 외란(상태 단위), P,R,Q는 해당 오차의 공분산(단위의 제곱 또는 교차곱), ||v||²_A=vᵀAv는 공분산 역으로 정규화한 무차원 비용이다. 위 식은 공정에 맞춘 일반적인 설계 형태이며 do-mpc의 모든 구현을 그대로 재현한 것이 아니다. 유효한 관측이 없으면 추정의 확신을 높이지 않는다. MHE 가중치·관측 가능성·안전한 제어 주기: not found. 실공장 자동제어로 이전하려면 통신 실패, 지연, 인터록, 수동 개입, fallback의 별도 검증이 필요하다. 시뮬레이터 추천 자체가 실장 제어 권한을 의미하지 않는다.

### 3.3 로봇의 safe Bayesian optimization: 추천 후보와 시험 가능한 후보를 나눈다

[실증/조건부] Berkenkamp, Krause, Schoellig, *Machine Learning* 112, 3713–3747 (2023; online 2021-06-24)는 목적함수와 여러 안전 제약을 분리하고 초기 안전집합, GP 정칙성 가정 하에 quadrotor 실험에서 설정값 탐색을 보여줬다. https://doi.org/10.1007/s10994-021-06019-1 . Sukhija, Turchetta, Lindner, Krause, Trimpe, Baumann (2023), *Artificial Intelligence* 320, 103922, GoSafeOpt는 동적 시스템의 안전 탐색을 로봇 팔 실험에서 다룬다. https://doi.org/10.1016/j.artint.2023.103922

안전 여유 q_j(u)≥0의 GP 평균 μ_j와 표준편차 σ_j로

$$S_n=\{u:\mu_{j,n}(u)-\sqrt{\beta_n}\sigma_{j,n}(u)\ge0,\;\forall j\}$$

를 구성하는 것은 위 접근의 직관을 설명하는 단순화다. q_j, μ_j, σ_j의 단위는 제약 여유와 동일, β_n은 무차원. 정리의 동시 신뢰한계, 정칙성, 초기 안전점, 탐색 가능 조건을 생략하면 S_n 자체는 실물 안전 증명이 아니다. 단일 점의 GP 95% 신뢰구간만으로 모든 후보·반복의 안전을 보장할 수 없다.

[제안] 기존 검증된 설정점에서 인접 후보를 펼친다. surrogate가 유망한 후보는 계산으로만 시험하고, 실제 시험은 별도 실물 안전 규칙과 담당자 승인으로 제한한다. 초기 안전 설정이 없거나 조건을 이탈하면 탐색용 계산만 허용하고 제안은 보류한다. 이 경우 실험으로 안전점부터 확보한다. TAKT GP kernel, β_n, 초기 안전집합: not found. 로봇 실험의 안전 성능을 공정으로 옮긴 숫자: not found.

### 3.4 보류는 결과다: 4개의 명시적 반환 상태

[제안] 아래 판정은 기존 보고서의 robust/no-evidence 구분을 제어의 탐색·실행 개념으로 확장한 자체 계약이다. NASA의 용도 평가와 위 안전 탐색, DRCC 연구를 설계 근거로 사용한다. https://standards.nasa.gov/standard/nasa/nasa-hdbk-7009 ; https://doi.org/10.1007/s10994-021-06019-1 ; https://doi.org/10.1287/opre.2022.2330

| 상태 | 수학/증거 조건 | 화면과 후속 |
|---|---|---|
| PROPOSE | 요구 증거와 적용 영역 충족, 강건/확률제약 통과, 독립 재평가 통과 | 설정값, 범위, 허용 조건, 비용, 근거 버전 |
| EXPLORATION_ONLY | 계산은 유효하나 실험 정확도/조건 범위/위험 기준 부족 | 탐색용 후보만; 실장 권고 금지 |
| WITHHOLD_UNKNOWN | 예산 소진, solver 오류, 불충분한 입력/모델/표본, 인증 외피가 경계와 겹침 | 실패 이유, 부족한 증거, 다음에 확인할 시험 |
| INFEASIBLE_CERTIFIED | 정의한 모델·집합·탐색영역에서 feasible point가 없음을 전역적으로 증명 | 증명 범위, 완화 가능한 품질 목표/설비 변경 검토. 안전 제약은 자동 완화하지 않음 |

유한 샘플에서 모두 실패한 것과 INFEASIBLE_CERTIFIED는 구분한다. 반대로 모두 성공했더라도 실제 배치에 대한 확률은 분포와 모델의 가정에 의존한다. 후보 찾기와 그 후보의 검증을 동일한 표본으로 완료하지 않는다.

## 4. (c) 모델 형식 불확실성과 실측 피드백: KOH를 넘어

### 4.1 통계학의 투영 보정: 물리 파라미터와 맞춤 파라미터를 구별

[확립/조건부] 고전 Kennedy–O'Hagan (2001, *JRSS B* 63(3), 425–464)의 y=η(x,θ)+δ(x)+e에서 θ와 δ가 보상할 수 있다는 문제를 기존 보고서가 이미 설명했다. https://www.asc.ohio-state.edu/statistics/comp_exp/jour.club/KennedyOHagan_2002.pdf

Xie & Xu (2021), *Journal of the American Statistical Association* 116(536), 1965–1982, Bayesian projected calibration은 물리 시스템과 불완전한 컴퓨터 모델 간 L2 투영을 통해 보정 파라미터를 식별 가능하도록 정의한다. https://doi.org/10.1080/01621459.2020.1753519

$$\theta^\dagger=\arg\min_{\theta}\int_{\Omega}
\big[f_{\rm real}(x)-\eta(x,\theta)\big]^2\,d\mu(x).$$

Ω는 명시한 운전 영역, μ는 해당 영역에 대한 확률/가중 측도, x는 운전 조건, θ†는 목적에 대한 유효 보정 파라미터다. f_real과 η의 단위가 같으면 목적값은 QoI 단위²(μ가 확률측도인 경우). 여러 QoI를 합칠 때는 사전 척도로 정규화한다. 최적점의 고유성·정칙성 등이 필요하다. θ†는 그 정의상 실제 재료의 참 물성값과 같을 필요가 없다.

[제안] 증발·열전달·확산에서 맞춤용 유효계수와 독립 측정 물성의 필드를 분리한다. 동일 데이터를 맞추도록 만들어진 유효 확산계수는 물리적 참값이라고 표시하지 않는다. 가중 측도 μ를 바꾸면 추정량도 달라질 수 있어 calibration 용도와 영역을 저장한다. 독립 물성 계측 없이 열/수분 궤적만으로 모든 계수가 유일하게 식별된다는 근거: not found.

### 4.2 열방정식과 생체역학의 physics-informed priors

[실증] Spitieris & Steinsland (2023), *Journal of Machine Learning Research* 24(108), 1–39는 미분방정식 구조를 다중 출력 GP 사전분포의 공분산에 넣고 discrepancy 및 HMC 추론을 사용한다. 저자들은 ODE 심혈관 모델 및 PDE 열방정식 실험에서 파라미터/예측 추론을 시험했으며 큰 데이터의 GP 근사 복잡도를 O(N³)에서 O(N m²), m≪N으로 낮추는 방법을 제시했다(N 관측 수, m 근사 규모). https://www.jmlr.org/papers/v24/22-0676.html

[제안] 1,202 온도점에서 시간적 상관을 반영하고 단순 데이터 보간 GP보다는 열수지/확산식을 포함한 구조를 우선 시험한다. 반응열 누락이나 미검증 유동 regime는 GP로 무조건 덮지 않는다. 먼저 빠진 물리 항을 명시하고 독립 측정으로 보정한다. discrepancy의 예측 단위는 K, kg, Pa 등 각각의 QoI 단위이며 공분산 kernel의 단위는 QoI 단위². 열/질량 수지를 깨는 출력 수준 보정은 물리 상태 저장/복원용 상태와 분리해 '관측 예측 보정'임을 표시한다. 임의 형상의 FMI DAE에 대한 이 방법의 동일한 복잡도, 실제 wall-time 절약, 적합한 kernel 하이퍼파라미터: not found.

### 4.3 BMA와 예측 stacking: 지역적으로 유용한 모델들을 이용

고전 BMA는 p(y|D)=Σ_k p(y|M_k,D)p(M_k|D)로 정의한다. 이는 모델·prior·likelihood의 조건부 혼합이다. [최근 실증/조건부] Yao, Pirš, Vehtari, Gelman (2022; online 2021), *Bayesian Analysis* 17(4), 1043–1071은 입력 위치에 따라 달라지는 부분 pooling 가중치의 Bayesian hierarchical stacking을 제안했다. https://doi.org/10.1214/21-BA1287 ; https://arxiv.org/abs/2101.08954

단순 stacking의 예측 가중치는

$$w^*=\arg\max_{w_k\ge0,\sum w_k=1}\sum_{i=1}^n
\log\left[\sum_{k=1}^K w_k\,p_k(y_i|D_{-i},x_i)\right].$$

K는 모델 수, n은 독립 관측 사례 수, D_{-i}는 i번째 사례를 제외한 학습 데이터, p_k는 예측 밀도(1/QoI 단위), w는 무차원. 로그는 동일 단위/측도에 대한 비교다. 계층형 stacking은 w_k(x)를 입력 조건에 따라 바꾸고 pooling을 통해 제한된 데이터의 과적합을 줄이도록 한다. 가중치는 예측 성능에 대한 것이고 모델의 진실 확률로 해석하지 않는다.

[제안] 서로 다른 건조 모델이 같은 영역에서 비교 가능할 때 독립 배치/장비/조건 단위 holdout으로 가중치를 정한다. 시간점 랜덤 분할은 같은 배치 정보가 양쪽에 섞일 수 있으므로 사용하지 않는다. 특정 RH 구간이나 온도 regime에서 경쟁 모델이 유용할 수 있지만, 물리 항 자체가 모든 모델에 누락되면 ensemble도 실패한다. 미검증 geometry를 학습된 가중치로 자동 통과시키지 않는다. 현재 제한된 비교 데이터로 stacking을 채택할 만큼의 독립 사례/가중치: not found.

### 4.4 데이터 과학의 conformal prediction: 독립 현장 결과로 범위를 보정

[확립] split conformal의 간단한 예를 공정에 적용하면, 동결한 점 예측 η와 교환가능한 별도 calibration 배치 n개에 대해 r_i=|y_i-η(x_i)|, 정렬 r_(i), k=ceil((n+1)(1-α))를 정의하여

$$C_\alpha(x)=[\eta(x)-r_{(k)},\eta(x)+r_{(k)}].$$

k=n+1이면 r_(n+1)=∞ 규약을 쓴다. r는 QoI 단위, α는 허용 미포함률. 교환가능성 하의 새 관측에 대한 유한 표본 주변 포함률 ≥1-α가 핵심이다. 이미 예측구간이 있으면 최대 하단/상단 위반을 점수로 사용하는 방식도 가능하다. 특정 x에서의 조건부 포함률이나 공정 물리의 인과적 정확도를 보증하지 않는다. 복수 QoI에 대해서는 허용 오차로 정규화한 최대 residual score를 사용해 결합 예측집합을 구성할 수 있지만, 한 배치에서 시점 수를 독립 배치 수로 부풀리면 안 된다. 근거: conformal 위험 일반화 연구 Angelopoulos, Bates, Fisch, Lei, Schuster (2024), ICLR, https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html

[최근 동향/조건부] 위 Conformal Risk Control은 유계 단조 손실의 기대위험을 통제하는 방식으로 확장한다. 각 후보·개별 x에서 물리 안전을 보증하는 도구는 아니다. Gibbs & Candès, *NeurIPS* 34 (2021), adaptive conformal inference(ACI)는 분포 이동하의 장기 포함률을, 같은 저자의 *JMLR* 25(162), 1–36 (2024)는 적응적으로 시간에 따른 변화를 다루는 절차를 제안하며 금융 변동성과 COVID-19 데이터로 시험했다. https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://www.jmlr.org/papers/v25/22-1218.html . Zaffran, Feron, Goude, Josse, Dieuleveut (2022), ICML PMLR 162, 25834–25866은 시간계열의 ACI 및 학습률 영향을 연구했다. https://proceedings.mlr.press/v162/zaffran22a.html

[제안] 장비/재료/공급 조건별 새 배치의 실측이 쌓이면 다음 회차 예측구간을 수정한다. 가장 간단한 ACI 직관은 α_{k+1}=α_k+γ(α_target-I[y_k∉C_k])로, 미포함 시 α를 낮춰 다음 범위를 넓히는 것이다. γ는 무차원 학습률, C_k는 해당 시점에 이미 발행한 집합이다. 실제 구현은 극단 α 처리와 선택된 알고리즘의 정리 가정을 따른다. drift를 확인하면 기존 evidence level 및 추천 허용을 재검토한다. 장기 평균 포함률이 높아도 다음 한 배치의 최악 위험을 보장하지 않는다. conformal을 시뮬레이션 결과만으로 보정하면 시뮬레이터에 대한 근사 보증일 뿐 실물 검증이 아니다. TAKT 실물 배치 수/γ/재보정 간격: not found.

## 5. (d) 신뢰도·성숙도: 2026년의 용도 평가와 제조 모델 생애주기

### 5.1 NASA-STD-7009B와 2026년 구현 핸드북

NASA-STD-7009B (2024-03-05, §§4.2, 4.3, Appendix E)는 모델 개발 능력 평가와 사용 결과 평가를 분리하는 기존 일반 보고서의 중심 근거다. 공식 표준 페이지는 수용 기준이 사업·프로젝트별로 결정됨을 밝힌다. https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf

[최근 공식 문서] NASA-HDBK-7009B (2026-02-03, active라고 공식 목록에 표시), §§5.5–5.6, Appendix D.2(p.148), Appendix F.2(p.173)는 더 구체적으로 개발 당시의 의도, 허용된 사용, 이번 요청 용도, 수용된 용도, 실제 사용을 구별한다. Appendix D는 특정 평가 요소 수준의 달성과 표준 준수를 등치하지 않도록 설명한다. 공식 페이지 및 링크된 PDF의 해당 페이지를 실제 확인했다. 단, 공개 링크 파일의 본문 머리글에 DRAFT 표기가 남아 있어 공식 페이지의 승인·active 표시와 차이가 있다. 이 구현 가이드를 법적/형식적 준수 판정으로 사용하지 않는다. https://standards.nasa.gov/standard/nasa/nasa-hdbk-7009 ; https://standards.nasa.gov/system/files/tmp/NASA-HDBK-7009B_Final%2002-03-2026.pdf

[제안] CAD에서 새 geometry가 자동 조립되더라도 그 모델의 permissible_use 범위를 자동 확대하지 않는다. 다음의 버전 있는 필드를 둔다.

| 용도 필드(자체 매핑) | 건조기 예 |
|---|---|
| intended_use | 설정값 탐색을 목표로 개발 |
| permissible_use | 현재 확인된 geometry/공급/물성 범위에서 탐색 |
| proposed_use | 신규 3D 배관 + 변동 inlet의 생산 레시피 권고 |
| accepted_use | 근거 부족이면 탐색으로 축소 또는 보류 |
| actual_use | 실제 발행 화면/작업에 사용된 목적과 모델 버전 |

NASA의 체계는 위험을 수용하고 범위 외 사용을 승인하는 경우도 다루지만, TAKT의 자동 추천 기능에서 그런 권한을 부여한다는 뜻은 아니다. 위험의 명시적 담당자 승인 없는 자동 승격은 금지한다. 근거: 위 핸드북 Appendix F.

### 5.2 Sandia PCMM과 제조용 ASME의 새 표준

Sandia, Oberkampf, Pilch, Trucano (2007), SAND2007-5948, PCMM은 geometry, physics/material, code verification, solution verification, validation, UQ/sensitivity의 6축에 4단계 성숙도를 둔다. 해당 방법은 정해진 요구의 정확도 충족 여부를 직접 판정하는 척도가 아니다. https://doi.org/10.2172/976951 ; https://www.sandia.gov/research/publications/details/predictive-capability-maturity-model-for-computational-modeling-and-simulat-2007-10-01/

ASME V&V 40-2018은 의료기기 용도에서 모델 의존도와 잘못된 결정의 결과에 비례하여 V&V 증거의 적절성을 평가하며 단일 정량 점수 방식이 아니다. FDA의 2023-11 최종 가이던스는 물리 기반/기계적 모델에 관한 위험 기반 신뢰도 평가 권고다. 독립 AI/ML 자체에 자동 확장되는 규정이 아니다. https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions

[실증] Nagaraja, Loughran, Baumann, Kartikeya, Horner (2024), *Methods* 225, 74–88은 척추 나사 구조 변경의 영향이라는 구체적인 질문에 V&V 40을 적용했다. 기존 Ti-6Al-4V ELI 구조를 대상으로 실험하고 서로 독립인 3명의 모델러가 강성/항복력 등을 비교한 뒤 새 설계의 F1717 압축-굽힘 계산에 이용했다. 논문의 공개 초록에 명시된 접근으로, 모든 변형 형상을 무시험 승인할 수 있다는 의미가 아니다. https://doi.org/10.1016/j.ymeth.2024.03.003 ; https://pubmed.ncbi.nlm.nih.gov/38493931/

[최근 공식 문서] ASME VVUQ 20.1-2024, Multivariate Metric for Validation은 서로 다른 시간/위치/관심량의 discrepancy를 함께 평가하는 기법을 제시하고 공유·독립 실험/수치/입력 불확실성을 다룬다. https://www.asme.org/codes-standards/find-codes-standards/vvuq201-vvuq-20-1-multivariate-metric-for-validation

ASME VVUQ 50.1-2025 §1.1 Scope는 특히 advanced manufacturing에서 모델 요구 설정, 개발, 배포, 사용·유지보수, 퇴역의 반복적인 생애주기와 V&V를 연결한다. 기존 일반 조사에 없는 직접적인 제조 분야 근거다. https://www.asme.org/codes-standards/find-codes-standards/vvuq501-vvuq-50-1-guide-to-a-model-life-cycle-approach-that-incorporates-verification-validation-and-uncertainty-quantification . ASME 공식 리소스 허브에는 VVUQ 40.1-2026의 tibial tray 피로 시험 사례 및 VVUQ 50.1-2025도 등재돼 있다. https://www.asme.org/codes-standards/vvuq-standards . 상세 유료 조항/정확한 공식과 수용 한계의 전문: not found(공개 범위에서 검증 못함). 공식 20.1 수식을 아래 자체 예시로 대체 주장하지 않는다.

[제안] 다변량 residual의 최소 진단으로 e_i=Y_i^{sim}-Y_i^{obs}를 정의해 eᵀΣ^{-1}e를 기록할 수 있다. Σ는 측정/입력/수치 오차의 공동 공분산(단위 교차곱), 이 값은 무차원이다. Σ가 가역이고 정당화돼야 한다. 시간 상관 및 bias를 생략하고 표준 카이제곱 분포를 가정하지 않는다. 예측 오차에는 별도 모델 discrepancy가 존재할 수 있으며, 추정 공분산의 불확실성도 별개다. 합격 기준은 실험 전 QoI별로 정하며, 온도 1,202점을 1,202개의 독립 시험으로 계산하지 않는다. 기존 석고 37점도 흡착/탈착 단계, 온도·RH 범위, 계측 오차, 독립 반복 횟수를 확인한다. 이는 20.1의 다변량 관점에서 유도한 자체 진단으로서 표준 인증 방법이 아니다.

### 5.3 제조 디지털 트윈의 실제 최근 동향: NIST와 DNV

| 연도·기관 | 확인 내용 | TAKT로의 이전 |
|---|---|---|
| Shao, Hightower, Schindel 2022, *Manufacturing Letters*, NIST | 트윈 생애주기 VVUQ 및 추가 신뢰도 요소, 표준 프레임워크의 확장 논의 | FMU/공정/조립 단계별 증거 등록 |
| DNV-RP-A204, 2023-10 판 | 개념~운영의 assurance, 조직 역량·트윈 품질·의존 위험·통합·운영 유지보수 | 개발 모델 성숙도와 실제 배치의 운영 신뢰성 분리 |
| Shao 2024, EDTconf, NIST | ISO 23247 제조 디지털 트윈 프레임워크 및 표준화 로드맵 논의 | 교체 가능한 모델, 물리 자산과 버전 연계; VVUQ 자동 보장 아님 |
| Frechette, Shao, Pease 2026-07-21, NISTIR 8620 | 3부 워크숍에서 interoperability, VVUQ, 보안 등의 미해결 문제 도출 | 공통 인터페이스뿐 아니라 수용 시험/증거 교환 계약 우선 |
| Srinivasan 2026-10-05, NIST AMS 100-85 | ASME 모델링 UQ와 JCGM 계측 UQ 조화, 분산/분포 전파, adjoint, 모델 위험 | 계측 불확실성과 모델 UQ의 동일 장부, 단위·공분산·민감도 저장 |

출처(순서대로): https://www.nist.gov/publications/credibility-consideration-digital-twins-manufacturing ; https://www.dnv.com/energy/standards-guidelines/dnv-rp-a204-assurance-of-digital-twins/ ; https://www.nist.gov/publications/manufacturing-digital-twin-standards ; https://doi.org/10.6028/NIST.IR.8620 ; https://doi.org/10.6028/NIST.AMS.100-85 . NIST 2026 자료는 공개 발행 정보와 요약 범위로 확인했다. DNV 본문 절 번호와 수치 요구는 공개 요약에서 not found. ISO 23247 준수나 DNV 인증이 TAKT에 확보됐다는 근거: not found.

[제안] 이웃 분야가 보여주는 방향은 공정 프로파일을 등록할 때 검증 증거, 실측 연결, 변경 이력, 퇴역 조건을 함께 관리하는 것이다. CAD topology, 재료 버전, 공급 경계조건, 모델/solver/FMU hash가 변경되면 기존 결과의 적용 여부를 재판정한다. 전체 프로파일의 성공 개수만으로 새로운 형상의 신뢰도를 승격하지 않는다. 모델별 허용 범위와 실제 조립된 시스템의 증거는 별개로 평가한다.

### 5.4 E0–E3: 새로운 점수 체계가 아니라 기존 등급의 실행 계약 강화

| 기존 등급 | 사용자 의미(자체 정의) | 필요한 증거/행동 |
|---|---|---|
| E0 근거 부족 | 신뢰도 판정 불가 | 범위 밖, 필수 물리 누락, 불명 입력/수치 실패 → 보류 |
| E1 탐색용 | 시뮬레이터 조건부 경향 비교 | 코드/수치검증과 한정 범위; 독립 실물 정확도 미채택 → 실장 권고 금지 |
| E2 의사결정 지원 | 명시된 저/중위험 용도에서 선택 지원 | 주요 QoI 독립 시험, 사전 허용 기준, 실측 불확실성, 안전/확률제약 재평가 및 적용 범위 충족 |
| E3 한정 용도의 강한 근거 | 사전 요구된 높은 증거 수준을 충족 | 더 넓은 대표 시험·독립 검토·변경 및 drift 감시, 위험별 수용 승인 |

NASA 요소별 0–4, Sandia 0–3은 내부 증거 매트릭스에 보존하되 E0–E3과 일대일 변환하지 않는다. ASME에는 확률/숫자 등급을 부여하지 않는다. 높은 결과 위험에서 같은 E2라도 승인 요건이 부족할 수 있다. 자체 65/100은 개발 진척이지 예측확률, 표준 준수율, coverage가 아니다. 근거: https://standards.nasa.gov/node/263 ; https://doi.org/10.2172/976951 ; https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices . [제안] 현재 독립 실험 정확도 미채택을 전제로 실장 제안의 E2/E3 승격은 보류한다. 계산 검증 증거가 있는 사례는 E1 탐색, 해당 증거조차 부족한 신규 조건은 E0로 표시한다. 모든 모델에 일괄 E1을 부여한다는 뜻은 아니다.

## 6. (e) 화면과 해석: 예측 구간 자체의 사후 성능을 채점한다

### 6.1 역학 예측에서 배울 interval score와 forecast archive

Bracher, Ray, Gneiting, Reich (2021), *PLOS Computational Biology* 17(2), e1008618은 감염병 예측의 여러 중앙 구간과 quantile을 weighted interval score(WIS)로 채점한다. 2022 정정 e1010592가 있으며, 여기서는 단일 중앙 구간 점수만 사용한다. https://doi.org/10.1371/journal.pcbi.1008618 ; https://doi.org/10.1371/journal.pcbi.1010592

[확립] 100(1-α)% 중앙 예측구간 [l,u], 관측 실현 y에 대해

$$IS_\alpha(l,u;y)=(u-l)+\frac{2}{\alpha}(l-y)_+
+\frac{2}{\alpha}(y-u)_+.$$

l,u,y,IS는 같은 QoI 단위, α∈(0,1), (a)_+=max(a,0). 낮은 점수가 좋다. 좁은 범위를 선호하되 범위를 놓치면 벌점을 부과한다. 예측 포함률만 기록하면 무한히 넓은 범위가 유리해질 수 있다. 경험 포함률은 독립 평가 배치 m개에 대해 C_hat=m^{-1}Σ I(l_i≤y_i≤u_i), 범위 폭은 W_hat=m^{-1}Σ(u_i-l_i)이다. 여러 α의 경우 WIS를 적용할 수 있다. 온도 K와 수분 kg의 점수를 더하려면 공정별 사전 허용오차 등으로 정규화한다. 이는 측정 실현에 대한 점수이며 관측 오차가 있는 경우 목표가 잠재 실제 상태인지 관측값인지 먼저 정의한다.

[제안] 설정값을 발행할 때 구간, 조건, 해시, 시간, 모델 버전, 실험 결과 수집 계획을 동결한다. 실제 결과를 받은 후 별도 prediction ledger에 coverage/폭/IS 및 위반 종류를 저장한다. calibration 전후 구간 점수를 별도로 비교한다. 실패한 배치도 제외하지 않으며, 실측 누락은 별도 결측으로 기록한다. 향후 선택한 설정값의 검증과 연구 단계 예측의 통계적 성능을 별도로 평가한다. 이는 2021년 역학 분야의 점수 체계를 제조 결정의 사후 감사로 이전하는 제안이다.

### 6.2 기후 평가와 인간 판단 실험: 범위와 신뢰도를 다른 차원으로 보여주기

IPCC AR6 WG1 (2021), Chapter 1 Box 1.1 및 Technical Summary는 근거 양·질·일치도에 기반한 질적 confidence와 확률적으로 표현된 likelihood를 구분한다. https://www.ipcc.ch/report/ar6/wg1/chapter/chapter-1/ ; https://www.ipcc.ch/report/ar6/wg1/chapter/technical-summary/

[실증] Padilla, Powell, Kay, Hullman (online 2021-01-22; *Frontiers in Psychology* vol.11, 579267)은 기상 예측 과제의 두 실험에서 정량 분포와 질적 모델 confidence의 두 정보가 판단에 반영됨을 보였다. 결과는 실험 참가자 및 과제에 한정된다. https://pmc.ncbi.nlm.nih.gov/articles/PMC7868089/ ; https://pubmed.ncbi.nlm.nih.gov/33564298/

[실증] Teigen, Løhre, Hohle, *Judgment and Decision Making* 13(4), 309–321 (2018, Cambridge 온라인 게시 2023-01-01; 2023년 신규 연구로 계산하지 않음)은 예측 구간 경계 안과 밖을 정오의 분류처럼 해석하는 boundary effect를 실험했다. 표현 방법이 평가에 영향을 준다. https://doi.org/10.1017/S1930297500009190

[제안] TAKT 화면은 하나의 초록색 점수 대신 아래처럼 서로 다른 세 가지 문장을 병기한다. '90% 예측구간'이 물리 모델 정답 확률이라는 인상을 주지 않고, '모델 근거 E1'은 확률이 아닌 용도별 판단이며, 안전·품질 제약 만족 확률은 별도 표본/분포 가정에 의존한다. 구간 안에 있으면 모두 동일하게 정확하다고 표시하지 않는다. 중위수와 분위수를 함께 보여주고, 목표 경계 및 제약 위반 영역을 별도 표시한다. 사용자 시험으로 (i) 모델이 맞을 확률과 구간 포함률을 구별하는지, (ii) 범위 밖 적용을 인식하는지, (iii) 후보 보류 시 무리한 실행을 선택하지 않는지, (iv) 실제 조건의 차이와 필요한 추가 측정을 찾는지 평가한다. 위 연구는 일반 참가자/기상 과제 중심이며, 공장 현장 엔지니어가 특정 표시를 어느 비율로 오해하는지에 대한 TAKT 직접 연구: not found.

### 6.3 검증 거리: 단일 숫자보다 물리 regime와 적용 조건을 먼저

[제안] 기존 보고서의 거리 d_val에 아래 네 단계의 증거 구조를 추가한다. NASA-HDBK-7009B Appendix F와 FDA의 용도 위험 평가, ASME 20.1의 다변량 검증을 참고한 자체 지표이며 어느 표준의 규정도 아니다. https://standards.nasa.gov/standard/nasa/nasa-hdbk-7009 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://www.asme.org/codes-standards/find-codes-standards/vvuq201-vvuq-20-1-multivariate-metric-for-validation

1. Geometry/physics regime gate: 동일 topology class, 유동/반응 regime, 열·질량 결합 형태, 재료 계열인지 먼저 판단. 다르면 숫자 거리와 무관하게 외삽 표시.
2. 물리량별 범위: 검증 최소·최대 [a_j,b_j]와 스케일 s_j>0를 기록. 초과량 E_j=max(a_j-x_j,0,x_j-b_j)/s_j. x_j,a_j,b_j,s_j는 같은 물리 단위; E_j는 무차원.
3. 다변량 근접도: 같은 regime의 검증점 x_i에 대해 d=min_i sqrt(Σ_j[(x_j-x_ij)/s_j]²). 검증점이 없다면 d=null이지 0이 아니다. convex hull 내부/외부도 별도 표시. 충분한 독립 데이터가 있을 때에만 공분산 기반 거리로 개선한다.
4. QoI와 시간 범위: 온도 검증을 수분 검증으로 간주하지 않고 정상상태 검증을 ramp/변동 경계 검증으로 간주하지 않는다. 제약이 전 궤적이라면 종료점만 검증됐다는 경고를 붙인다.

예를 들어 평면 elbow 계산과 같은 총유량에 맞더라도 새 3D 다중 elbow는 topology/regime gate를 먼저 검사한다. 기하 구조가 다르다는 이유를 사용자에게 설명한다. 검증거리의 범산업 표준 공식, cutoff, 형상별 허용 편차, 상대습도 cutoff: not found.

### 6.4 지배 불확실성은 목표에 따라 달라진다

[제안] 독립 입력일 때는 Sobol 주효과 S_i=Var(E[Y|X_i])/Var(Y), 총효과 S_Ti=1-Var(E[Y|X_-i])/Var(Y), 둘 다 무차원, Y의 분산이 0이면 정의하지 않는다. Dixon 등은 다중 출력의 Sobol 주효과 추정을 다중 충실도 구조에서 다룬다. https://doi.org/10.1137/23M1607994 . 서로 의존하는 입력에서 독립형 분산 분해를 억지로 사용하지 않는다. 목적량이 평균 온도인지, 수분의 상위 분위수인지, 안전 위반 여부인지에 따라 별도 순위를 계산한다. 확률모형을 정하지 못한 인식적 불확실성은 구간 폭 변화량/최악 여유 변화량으로 표시하고 분산 기여율에 합산하지 않는다. '가장 큰 민감도'는 인과관계나 조절 가능한 레버라는 의미가 아니다.

### 6.5 권장 화면의 최소 필드

| 화면 영역 | 표시 예(실제 계산 결과 아님) |
|---|---|
| 설정값/용도 | heater power [W], duration [s]; 탐색용/의사결정 지원 |
| 예측 | 온도 중위수와 명시한 중앙 구간 [K 또는 °C], 수분 [kg 또는 kg/kg dry basis]; 값 not found |
| 보증 | 확률모형 조건부 결합 성공률+독립 재평가 표본수/신뢰한계 또는 인증된 robust bound; 없으면 not found |
| 지배 원인 | QoI별 상위 uncertainty group, 계산 방식, 비확률 구간/확률분산 분리 |
| 검증 적용 | regime, nearest case, 차이량(단위 포함), 사전 허용 오차, 아직 검증되지 않은 QoI |
| 수치/모델 오차 | solver 상태, tolerance 재실행 차이, surrogate 오차, 알려진 누락 물리 |
| 근거 등급 | E0–E3 및 미달 요건, 요구 수준, 왜 권고/보류했는지 |
| 실측 피드백 | 동결 시점, 실제 측정과 구간 점수, drift 경고, 다음 시험 |

이 UI를 기후/인지 실험의 이중 불확실성 표현과 감염병 예측 사후 점수에 연결한다. https://www.ipcc.ch/report/ar6/wg1/chapter/chapter-1/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7868089/ ; https://doi.org/10.1371/journal.pcbi.1008618

## 7. 실제 구현 계획: 고정된 숫자 없이 작동하는 최소 공통 구조

[제안] 기존 E0–E3 체계를 대체하지 않고 다음 5가지 기능을 추가한다. 공통 엔진과 공정 어댑터의 경계를 유지한다.

| 공통 엔진 책임 | 공정 어댑터/시험 담당 책임 |
|---|---|
| uncertainty registry: 분포/구간/p-box/공분산/계측 출처·단위·버전·유효 범위 | 실제 물성 및 시험 조건, 의존 구조, 물리 경계 |
| paired-run sampler, snapshot 조건 확인, 비용/solver failure/저충실도 pilot 추적 | 어떤 축약 모델이 질량·에너지를 보존하는지, regime 분리 |
| 제약 판정, 후보의 독립 재평가, robust/chance/DRCC 모드와 보류 사유 | 허용 위험 ε, 실험 tolerance, 안전·품질 제약, 비용 단위 |
| 용도·증거 계약, applicability gate, E0–E3 및 버전 변경 추적 | 검증 도메인, QoI, 위험 분류, 수용/재검증 승인 |
| prediction ledger, 측정 결과 연결, coverage/IS/drift | 센서 교정, 측정 오차, 독립 시험/배치 정의, 재학습 승인 |

설계 근거: FMI 3.0.2 https://fmi-standard.org/docs/3.0.2/ ; NASA-HDBK-7009B https://standards.nasa.gov/standard/nasa/nasa-hdbk-7009 ; ASME VVUQ 50.1-2025 https://www.asme.org/codes-standards/find-codes-standards/vvuq501-vvuq-50-1-guide-to-a-model-life-cycle-approach-that-incorporates-verification-validation-and-uncertainty-quantification ; Bracher 등 https://doi.org/10.1371/journal.pcbi.1008618 .

### 7.1 단계별 적용과 완료 판정

**단계 A: 증거 계약과 baseline.** 현재 온도·수분 비교의 원자료, 측정 장치/오차, 실험 분할, QoI/사전 tolerance를 등록한다. 물성 범위 및 의존성이 근거 없는 경우 unknown/interval로 남긴다. 독립 정확도 수용이 없으므로 E2를 선부여하지 않는다. 온도/수분 각각의 수치수렴 연구 및 상태복원 재현성을 확인한다. 같은 조건에서만 저장을 재사용한다.

**단계 B: 계산 UQ의 비용 측정.** 표준 iid MC를 비교 baseline으로 만들고 동일 입력쌍의 축약 모델을 기록한다. wall-clock, core-second, peak memory, solver 실패율, QoI별 평균/분산/분위수 오차, 위반확률 오차를 같은 예산에서 비교한다. 수치/물리 오차 비교에 사용한 reference 자체의 한계도 기록한다. 원전 p-box와 sparse PCE는 작은 사례로 시험한다. Fiedler 등 제어 시스템처럼 DAE와 제어 문제를 분리하되 임의 FMU에 새로운 solver를 강제하지 않는다.

**단계 C: 설정값 게이트.** 목표수분 상한, 최소 종료 온도, 전 공정 최대 온도, 액추에이터 한계를 사전 계약으로 정한다. 정규화된 G=max[(M_end-M_max)/s_M,(T_target-T_end)/s_T,(max_t T(t)-T_max)/s_T,…]를 사용한다. s_M[kg 또는 정의한 수분 단위], s_T[K]이다. 단위 혼합을 막는다. 탐색 후 후보를 동결하고 별도 입력 표본으로 G≤0을 평가한다. 분포 모호성은 DRCC 또는 p-box 외부 탐색, 근거 없는 robust 증명은 '찾지 못함'으로 반환한다.

**단계 D: 실측 검증.** 한 번도 학습/선택에 쓰지 않은 배치·재료·조건에서 실험 전 허용오차와 위험을 정한다. 평균오차·최대 안전오차·coverage·IS를 비교한다. 실제 측정 피드백이 확보되면 MHE 또는 conformal을 별도 실험해 검증하고 변경된 모델/구간 버전을 기록한다. prospective confirmation 이전에는 실장 자동 권고를 허용하지 않는다.

**단계 E: 생애주기.** 새 3D 형상, 밀접 elbow, 반응열, 가변 물성, 동적 공급은 변경 영향을 평가하여 각각 별도의 validation coverage를 확보한다. 실측 데이터가 늘어날 때는 holdout 배치로 보정 효과를 재평가하고 기존 허용 용도/등급을 재판정한다.

우선순위 A→C의 기본 게이트와 B의 비용 baseline을 먼저 갖추고, D의 실측 수집을 병행한 뒤 MFMC/PCE/MHE/stacking/conformal 중 실제 증거가 있는 것을 고른다. 단기 계산 속도보다 독립 실물 정확도 수용의 부재를 먼저 해소해야 한다. 근거는 각 절의 이웃 분야 방법에 대한 설계 종합이다: https://doi.org/10.1016/j.cma.2023.115908 ; https://doi.org/10.1016/j.conengprac.2023.105676 ; https://doi.org/10.1016/j.ymeth.2024.03.003 ; https://doi.org/10.1371/journal.pcbi.1008618 ; https://doi.org/10.6028/NIST.IR.8620 .

### 7.2 계수, 단위와 적용 한계: 확인 결과 및 not found 목록

이 질문은 특정 재료/장치의 물성 모델이 아니라 UQ 및 신뢰도 방법에 관한 조사다. 따라서 공통 물성 계수 범위를 문헌에서 차용해 모든 공정에 적용하지 않는다. 아래는 알고리즘 모수의 수학적 영역과 실제 공정에서 근거가 필요한 값의 차이다.

| 항목 | 단위/수학적 범위 | 실제 TAKT 값 및 적용 한계 | 근거 |
|---|---|---|---|
| N, N_H, N_L | 표본수 정수, N_L≥N_H>0 | 적정 예산 not found; 비용·정밀도·위반빈도 의존 | https://doi.org/10.1016/j.cma.2023.115908 |
| ρ, α(제어변량) | ρ∈[-1,1], α는 H/L의 단위 | paired pilot의 실제 값 not found | https://kiwi.oden.utexas.edu/research/multi-fidelity-uncertainty-quantification.php |
| PCE p,d,λ | p≥0 정수, d>0 정수, λ≥0(위 식의 QoI 단위) | optimal p, λ, 매끄러운 regime의 유효 범위 not found | https://doi.org/10.1137/20M1315774 |
| F_lower/F_upper, ε | CDF/확률 [0,1]; ε∈(0,1) | 분포와 허용 위험, outer bound의 인증 not found | https://doi.org/10.1016/j.net.2021.02.010 ; https://doi.org/10.1287/opre.2022.2330 |
| Wasserstein r | ≥0, 선택한 거리 단위(정규화 시 무차원) | 배치/공정별 반경 not found; 물리 support와 거리 검증 필요 | https://doi.org/10.1016/j.ejor.2021.04.015 |
| Δt,H,L,β_n,γ | Δt[s]; H,L 정수; β_n≥0, γ>0 무차원 | 제어/계측 주기, GP 가중치, drift 학습률 not found | https://doi.org/10.1016/j.conengprac.2023.105676 ; https://doi.org/10.1007/s10994-021-06019-1 ; https://www.jmlr.org/papers/v25/22-1218.html |
| θ, b(t) | 확산 [m²/s], 열저항 [K/W], 유량 [kg/s], 온도 [K], RH 무차원 등 | 공정별 독립 측정 범위 not found; 재료/형상/운전 상태에 종속 | https://doi.org/10.6028/NIST.AMS.100-85 (모델·계측 UQ 원칙) |
| 수치 오차, discrepancy | 각 QoI 단위; 공분산 교차곱 단위 | FMU solver tolerance·정확도, discrepancy의 크기/유효영역 not found | https://fmi-standard.org/docs/3.0.2/ ; https://www.jmlr.org/papers/v24/22-0676.html |
| validation 거리/허용오차/등급 승격 | 거리 무차원, 허용오차는 QoI 단위 | 표준 공통 cutoff 및 독립 시험 최소 수 not found | https://standards.nasa.gov/node/263 ; https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices |

조사 한계: 공개 논문·기관 초록·저자본 및 공식 문서 중심이며 체계적 문헌고찰의 전수 검색은 아니다. 일부 출판사 403, 유료 ASME/DNV 본문, 실제 공장의 운영 데이터 및 TAKT 구현 코드를 확인하지 못했다. 2026 NASA 핸드북은 공식 목록과 PDF의 DRAFT 머리글 차이를 명시했다. 해당 한계를 넘어 구체적 계수, 검증 거리 cutoff, 처리 속도, 위험 허용치를 추정하지 않았다. 채택/구현 및 실험의 실행 결과가 아니라 문헌을 바탕으로 한 설계 권고다.

## 8. 이웃 분야·최근 동향의 최종 권고 → 출처

| 우리 공통 엔진에서 달라질 것 | 뒷받침 출처 URL |
|---|---|
| full FMU만 반복 실행하지 말고 paired pilot으로 축약 모델의 가치를 측정; MFMC를 QoI별로 선택 | Farcaș 등 2023 https://doi.org/10.1016/j.cma.2023.115908 ; Dixon 등 2024 https://doi.org/10.1137/23M1607994 |
| 희소 PCE의 회귀·샘플 선택을 독립 경계시험으로 판정; FMI 미분 capability를 직접 확인 | Lüthen 등 2021 https://doi.org/10.1137/20M1315774 ; FMI 3.0.2 https://fmi-standard.org/docs/3.0.2/ |
| 분포 모호성을 p-box/물리 support로 보존; DRCC의 강건성-비용 절충을 표시 | Duran-Vinuesa & Cuervo 2021 https://doi.org/10.1016/j.net.2021.02.010 ; Arrigo 등 2022 https://doi.org/10.1016/j.ejor.2021.04.015 ; Chen 등 2023 https://doi.org/10.1016/j.orl.2023.02.008 |
| 시변 공급을 다단계 MPC/실측 MHE로 처리하되 제어 권한과 단순 시뮬레이션 후보를 구별; 안전 후보 없으면 보류 | Fiedler 등 2023 https://doi.org/10.1016/j.conengprac.2023.105676 ; Berkenkamp 등 2023 https://doi.org/10.1007/s10994-021-06019-1 |
| 유효 보정계수와 물성을 구별; 물리 사전분포·stacking·conformal은 독립 데이터 이후 조건부 도입 | Xie & Xu 2021 https://doi.org/10.1080/01621459.2020.1753519 ; Spitieris & Steinsland 2023 https://www.jmlr.org/papers/v24/22-0676.html ; Yao 등 2022 https://doi.org/10.1214/21-BA1287 ; Gibbs & Candès 2024 https://www.jmlr.org/papers/v25/22-1218.html |
| E0–E3는 용도별 증거 계약과 버전 이력으로 운용; 제조 생애주기에서 새 geometry/경계의 사용 가능성을 재판정 | NASA-HDBK-7009B 2026 https://standards.nasa.gov/standard/nasa/nasa-hdbk-7009 ; ASME VVUQ 50.1-2025 https://www.asme.org/codes-standards/find-codes-standards/vvuq501-vvuq-50-1-guide-to-a-model-life-cycle-approach-that-incorporates-verification-validation-and-uncertainty-quantification ; NISTIR 8620 2026 https://doi.org/10.6028/NIST.IR.8620 |
| 온도·수분 검증은 상관된 다변량 증거를 기록하고 독립 시험의 사전 기준으로 평가 | ASME VVUQ 20.1-2024 https://www.asme.org/codes-standards/find-codes-standards/vvuq201-vvuq-20-1-multivariate-metric-for-validation ; Nagaraja 등 2024 https://doi.org/10.1016/j.ymeth.2024.03.003 |
| 결과 범위·신뢰도·거리·보류를 별개 표시하고 예측을 동결해 실측 coverage/폭/IS로 채점 | Padilla 등 2021 https://pmc.ncbi.nlm.nih.gov/articles/PMC7868089/ ; IPCC AR6 2021 https://www.ipcc.ch/report/ar6/wg1/chapter/chapter-1/ ; Bracher 등 2021 https://doi.org/10.1371/journal.pcbi.1008618 |
