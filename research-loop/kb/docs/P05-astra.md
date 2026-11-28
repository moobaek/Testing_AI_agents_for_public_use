---
id: P05-astra
question_id: P05
domain: common-engine
source: astra
title: 불확실성을 넣은 조정값 제안 — 예상 범위와 검증 수준을 어떻게 보여 주나
origin: 공통 엔진 급기 수분 시나리오(v1212) — 재료 · 경계조건 · 측정 오차의 불확실성을 조정값 제안에 반영
---
# P05 · 불확실성을 넣은 조정값 제안 — 예상 범위와 검증 수준을 어떻게 보여 주나
- 조사: gpt-6.2-astra(high) · 2026-11-28 10:42:35 KST
- 질문 문서: queue/P05-uncertainty-setpoint-proposal.md

## 요약

- **관행·권고** 히터 전력·시간을 제안할 때 같은 배치에서 최고온도와 최종 함수율을 동시에 만족할 확률, 그 확률을 추정한 오차, 실측 검증 범위를 따로 표시한다. [1–3,6,7,11]
- **확립** 표본 수를 늘리면 주어진 모델의 표본오차는 줄지만 누락된 물리나 부정확한 경계조건의 편향은 남는다. 모델 불일치와 측정 오차를 구별할 실험이 필요하다. [1,8,9,11]
- **관행·권고** 입력 분포가 입증되지 않으면 범위·최악 여유로 답한다. 허용 실패확률, 독립 검증 또는 탐색 예산이 부족하면 ‘제안 보류’와 가장 부족한 증거를 반환한다. [4–7,11–13]

## (a) 무엇을 어떤 비용으로 전파할 것인가

**확립·정의** 조정값 u=(전력 [W], 운전시간 [s]), 불확실 입력 ξ=(물성·초기 함수율·입구 온습도의 시간 이력·센서 편향), 장치 상태 x와 대수변수 z를 둔다. 미분대수방정식(differential-algebraic equation, DAE) F(ẋ,x,z,u,ξ,t)=0을 풀어 y=(최고 제품온도 [°C], 종료 함수율 [kg 물/kg 건량])를 얻는다. 예측할 물리량과 센서가 표시할 값은 다르며 후자에는 관측모형의 오차가 한 번 더 들어간다. 입력 보정에 쓴 공통 센서 편향은 배치 내에서 공유하도록 전파한다. [1–3,8]

| 방법 | 계산과 비용 | 적용·한계 |
|---|---|---|
| 몬테카를로(MC)·라틴 초입방(LHS) | 결합분포에서 N개를 뽑아 기존 솔버를 N회 호출한다. 독립·동일분포 MC 평균의 표준오차는 s_y/√N이다. 표본 변동성 s_y는 N을 늘려도 사라지지 않는다. LHS는 주변 분포를 층화한다. [1,2] | 온도와 습도, 같은 배치의 시계열 상관을 보존한다. 센서 시점 수를 독립 배치 수로 세지 않는다. 분포 꼬리·실패율 추정은 평균 수렴과 별도 확인한다. [1,2,7] |
| 비침입 다항 혼돈 전개(polynomial chaos expansion, PCE) | y≈Σ c_α Ψ_α(ξ). 차원 d, 총차수 p에서 가능한 항 수는 (d+p)!/(d!p!)다. 예를 들어 6차원·3차는 84항이다. 회귀 계수의 식별에는 충분한 독립 설계행과 양호한 조건수가 필요하다. 각 행에서 기존 솔버를 호출한다. [2] | 매끄럽고 저차원인 출력은 대리모형으로 반복 평가할 수 있다. 응축 개시·제어기 전환 등에서 응답이 꺾이면 영역을 분리하고 경계와 꼬리에서 별도 솔버 해로 오차를 검증한다. 84항을 84회 실행 보증으로 해석하지 않는다. [2,3] |
| 구간(interval) | ξ∈U만 알면 출력의 inf/sup를 구한다. 단조성이 증명된 변수는 끝점, 나머지는 전역 경계 계산이나 검증된 구간 포위를 쓴다. 유한 개 무작위 최솟값·최댓값은 발견한 범위다. [4,5] | 직사각형 U가 현실에 없는 극단 조합을 포함할 수 있어 물성·공급 조건의 결합 제약을 명시한다. 범위에는 확률을 억지로 부여하지 않는다. [4,5] |
| 확률상자(probability box, p-box) | 누적분포 F의 하·상한 Fₗ≤F≤Fᵤ만 안다면, 허용 분포군에서 초과확률의 하·상한을 계산한다. 예를 들어 상한 y_lim을 넘을 확률은 [1−Fᵤ(y_lim),1−Fₗ(y_lim)]이다. [4] | 범위만 아는 인식적 불확실성과 반복 변동을 함께 표현한다. 외부 분포·모수 탐색 M개와 내부 표본 N개면 단순 중첩은 약 M×N개 궤적이며 엄밀한 포위 여부를 따로 밝힌다. [2,4] |

**확립·비용 산정** 강성 DAE에서 초기 상태와 미분은 F(t₀,y₀,ẏ₀)=0을 만족해야 한다. SUNDIALS IDA는 가변 차수 1–5의 후진차분(BDF)과 비선형·선형 해법을 사용한다. 따라서 총비용은 단순히 평균 실행시간×표본 수로 보장되지 않는다. 예상 자원은 실제 표본별 초기화·적분·이벤트·재시도 비용의 합으로 계측하고, 수렴하지 않은 표본을 제외한 확률은 별도 표시한다. 이 엔진의 실행당 초·방법별 가속배수는 찾지 못함. [2,3]

## (b) 강건 탐색과 제안 보류

**확립·정의** j번째 제약을 g_j(u,ξ)≤0으로 쓴다. 예를 들어 온도 상한은 T_peak−T_max [K], 건조 완료는 w_end−w_max [kg/kg]다. 비용을 최소화할 때 강건(robust) 제약은 모든 ξ∈U에 대해 모든 g_j≤0이고, 결합 확률제약(joint chance constraint)은 Pr_ξ(모든 j에 대해 g_j≤0)≥1−ε이다. 두 출력의 실패가 상관되므로 각 출력 95% 충족률을 그대로 결합 충족률로 표시할 수 없다. [5–7]

**관행·권고** 먼저 전력·시간의 허용 영역, 과열의 전 시간 최대치, 잔류수분의 종료 기준, ε와 계산상의 신뢰수준 1−α를 고정한다. 단위가 다른 제약을 한 점수로 찾으려면 s_j>0인 사전 오차 예산으로 정규화해 max_j(g_j/s_j)를 쓴다. 후보의 순위를 정하는 표본과 최종 후보 하나를 확인하는 독립 표본을 분리한다. 실패 궤적은 원인을 분류하고 보수 판정에서는 위반으로 센다. [2,5–7,11]

**확립·계산 예시** 후보를 먼저 고정하고 명시한 같은 입력분포에서 독립 시뮬레이션 N회를 새로 시행한다. 공동 제약 위반 0건이면 위반확률 p의 단측 정확 이항 상한은 p_U=1−α^(1/N)이다. 95% 신뢰수준에서 0/59면 약 4.95%, 0/299면 약 0.997%다. 이 결론은 선언한 모델·입력분포에서의 실패확률에 관한 것이다. 동일 표본을 보며 후보를 계속 바꾸거나 N회를 채우기 전에 임의 종료하면 이 고정 시험의 보장을 전용할 수 없다. [6,7]

**관행·권고** p_U≤ε 또는 강건 상한을 확인하고, 해당 관심량의 실측 증거가 의사결정에 충분한 경우에 제안한다. p-box라면 위반확률 범위의 상단을 사용한다. 비볼록 히터–건조 시스템에 대해 유한 탐색이 빈 결과를 내면 ‘탐색한 후보 중 입증된 조합 없음’으로 표시한다. 전체 영역 불가능이라는 판정은 전역 불가능성 증명이 있을 때만 쓴다. Campi–Garatti의 시나리오 보장은 가정이 있는 불확실 볼록계획에 관한 것이므로, 이 사례에서 별도의 독립 확인 없이 옮기지 않는다. [4–7]

## (c) 모델 불일치와 제한된 실측

**확립** Kennedy–O’Hagan 보정의 단순화식은 y_obs(x)=f(x,θ)+δ(x)+e이다. θ는 미지 물성, δ는 모델 형식 불일치(model discrepancy), e는 측정 오차다. 예측에서는 θ와 δ의 결합 사후분포를 전파한다. 실물 참값의 분포와 새 센서 판독값의 분포 중 무엇을 표시하는지에 따라 e 포함 여부가 달라진다. [8,9]

**논쟁·조건부** 데이터가 적을 때 낮은 열전달계수와 빠진 열손실항은 비슷한 온도곡선을 낼 수 있다. θ와 유연한 δ가 같은 편차를 설명하는 식별성 문제가 생긴다. Brynjarsdóttir·O’Hagan의 예제에서는 물리적으로 의미 있는 사전정보가 실제 모수 회복 및 외삽에 중요했다. 우리 경우에는 별도로 잰 접촉저항, 반대 방향의 습도 변화, 보류한 시편으로 가능한 설명을 구별한다. 근거 없는 δ=0 가정으로 외삽 구간을 축소하지 않는다. [8,9,11]

**확립·한계** 베이지안 모델 평균(Bayesian model averaging)은 후보 M_k에 대해 p(y*|D)=Σ_k p(y*|D,M_k)p(M_k|D)이다. 확산계수가 일정한 모델과 함수율 의존 모델처럼 근거가 다른 후보의 구조적 불확도를 나타낼 수 있다. 모든 후보가 같은 물리를 빠뜨리면 이 평균만으로 누락을 감지할 수 없다. 독립 검증이 적은 동안에는 가중치·사전분포를 밝히고, 확률을 정당화하기 어렵다면 모델별 예측 범위와 보류 사유를 제시한다. [8–11]

## (d) 신뢰성 기준을 사용자 수준으로 옮기기

| 원 체계 | 실제 평가 단위 | 우리에게 적용할 해석 |
|---|---|---|
| NASA-STD-7009B | 개발·사용 증거와 출력별 검증 영역을 기록한다. 표 9의 validation factor 최고 단계 4는 실제 운전 영역 전체를 걸치는 검증점과 모든 응답의 양호한 비교를 요구한다. [11] | 같은 건조기여도 온도와 수분의 검증 범위를 별도로 그린다. 사건의 확률과 모델의 검증 수준을 한 백분율로 합치지 않는다. [11] |
| Sandia PCMM | 형상, 물리·재료, 코드 검증, 해 검증, 실측 타당화, 불확도·민감도의 6축에 각 4단계가 있다. [12] | 축별 증거를 내부에 남기고 제안의 결정적 출력에 필요한 축이 비었으면 등급을 올리지 않는다. [11,12] |
| ASME V&V 40-2018 | 의료기기 사용 맥락에서 모델 의존도와 오판의 결과에 비례해 증거의 적절성·관련성을 평가한다. FDA 2023 지침도 위험 기반 평가를 설명한다. [13,14] | 가상 설정 비교와 실제 생산 설정 승인에는 다른 증거 수준을 요구한다. 공장용 등급은 자체 설계다. [11,13,14] |

**관행·권고 — 세 가지 화면 표시.** ① **탐색용**은 계산·수치 시험만 있거나 필수 관심량에 독립 실측이 없는 경우, ② **실측 비교됨**은 명시한 조건·출력에서 독립 결과와 사전 허용오차를 비교한 경우, ③ **이 용도에서 제안 가능**은 요청 조건이 해당 검증 영역 안이고 모델 차이·입력 불확도를 포함한 제약과 사전 판정 기준을 충족한 경우다. ②에서 불합격한 관심량은 결과를 표시하되 ③으로 올리지 않는다. 범위 밖, 보류, 수치 실패는 이유를 병기한다. 세 표시는 NASA·Sandia·ASME 공식 등급으로 환산한 것이 아니다. [11–14]

## (e) 엔지니어가 읽을 출력과 오독 방지

**확립** 항공우주 엔지니어의 설계 여유(margin) 연구는 같은 ‘여유’라는 낱말도 공통 정의 부족으로 다르게 쓰인다고 보고했다. Belia 등의 연구자 473명 대상 실험에서는 평균의 표준오차 막대와 신뢰구간, 독립 측정과 반복 측정을 자주 혼동했다. 후자의 참여자는 공장 운전원이 아니므로 공장 화면에서의 오독률로 환산할 수 없다. [15,16]

| 표시 필드 | 최소 표현 |
|---|---|
| 조정값과 예상 범위 | 히터 W, 유지 s, 모델·재료·시편 버전. 출력마다 단위, 중앙값, ‘다음 배치 물리량의 5–95% 예측 분위수’ 또는 ‘지정한 입력 집합에서 계산한 상·하한’을 쓴다. 곡선의 시점별 범위와 전 공정 최고온도 범위를 구분한다. [1,2,8,16] |
| 결정 여유와 실패 | 온도 상한에서 예측 상단을 뺀 K, 함수율 상한까지의 kg/kg, 공동 위반 건수/N과 단측 신뢰상한을 나란히 표시한다. N번 시뮬레이션과 독립 실측 배치 수는 각각 표기한다. [7,11,15] |
| 주요 불확도 | 입력과 출력의 이름·단위·방법을 적는다. 입력 독립성이 타당하면 분산기반 민감도, 상관이 강하면 묶음별 재평가를 이용한다. 분포 꼬리를 결정하는 변수가 평균의 민감 변수와 다른지도 본다. [1,2,11] |
| 검증거리 | 가장 가까운 실측 조건의 온도·습도·두께 차이를 원 단위로 보여 준다. 같은 재료·형상군에서만 d=min_i √Σ_j[(x_j−x_ij)/s_j]²를 보조로 쓴다(s_j는 사전 지정한 물리적 변화 폭). 데이터가 없는 위상·상변화는 거리와 별도로 ‘검증 밖’이다. 거리를 정확도로 바꾸는 범용 임계값은 찾지 못함. [9,11–14] |

## 우리 경우의 권고

| 순서 | 최소 실행 규칙 | 근거 |
|---|---|---|
| 1 | 제품·출력마다 목표, 허용오차, 결합 위반허용률 ε와 통계 신뢰수준을 먼저 기록한다. 지금처럼 독립 정확도가 승인되기 전에는 탐색용으로 표시한다. | [7,11–14] |
| 2 | 근거 있는 입력에는 상관을 보존한 표본, 범위만 있는 입력에는 구간을 사용한다. 모델·측정·수치 오차를 구분하고 수치 실패 횟수를 남긴다. | [1–4,8,9] |
| 3 | 한 후보를 고정한 뒤 새 표본으로 결합 위반 상한을 구한다. 예산 안에 든 후보가 없으면 가장 가까운 후보의 부족 여유만 보여 주고 제안은 보류한다. | [5–7] |
| 4 | 예상 생산범위·독립 실험의 적용 영역·가장 큰 불확도 원인을 같은 화면에 둔다. 검증자료를 보정에 쓰면 새 배치로 검증한다. | [8–16] |

## 출처

[1] JCGM, Evaluation of Measurement Data—Supplement 1 to the GUM: Propagation of Distributions Using a Monte Carlo Method, JCGM 101:2008, §§5–7. https://www.bipm.org/documents/20126/2071204/JCGM_101_2008_E.pdf/325dcaad-c15a-407c-1105-8b7f322d651c?download=true&t=1740559054233&version=1.17
[2] Sandia National Laboratories, Dakota User’s Manual 6.16, 제5장 Uncertainty Quantification Capabilities. https://www.sandia.gov/app/uploads/sites/241/2023/03/Users-6.16.0.pdf
[3] SUNDIALS, IDA Mathematical Considerations, §5.2 Initial Condition·IVP Solution, 온라인판, 2026년 열람. https://sundials.readthedocs.io/en/latest/ida/Mathematics_link.html
[4] Enszer·Stadtherr, Rigorous Propagation of Imprecise Probabilities in Process Models, 저자 공개본, 발행연도 확인 못 함. https://academicweb.nd.edu/~markst/enszer-focapd99-proceedings.pdf
[5] Bertsimas·Sim, The Price of Robustness, Operations Research 52, 2004. https://www.mit.edu/~dbertsim/papers/Robust%20Optimization/The%20price%20of%20Robustness.pdf
[6] Campi·Garatti, The Exact Feasibility of Randomized Solutions of Uncertain Convex Programs, SIAM Journal on Optimization 19, 2008. https://marco-campi.unibs.it/pdf-pszip/Campi-Garatti-exact.pdf
[7] NIST, Dataplot Reference Manual, Exact Binomial Confidence Limits, 온라인판, 2026년 열람. https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbino.htm
[8] Kennedy·O’Hagan, Bayesian Calibration of Computer Models, Journal of the Royal Statistical Society B 63, 2001. https://www.tonyohagan.co.uk/academic/abs/calib.html
[9] Brynjarsdóttir·O’Hagan, Learning about Physical Parameters: The Importance of Model Discrepancy, Inverse Problems 30, 2014. https://www.tonyohagan.co.uk/academic/pdf/simmach.pdf
[10] Hoeting·Madigan·Raftery·Volinsky, Bayesian Model Averaging: A Tutorial, Statistical Science 14, 1999. https://sites.stat.washington.edu/www/research/online/hoeting1999.pdf
[11] NASA, Standard for Models and Simulations, NASA-STD-7009B, 2024, §4.2·표 9. https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf
[12] Oberkampf 등, Predictive Capability Maturity Model for Computational Modeling and Simulation, Sandia, 2007. https://www.sandia.gov/research/publications/details/predictive-capability-maturity-model-for-computational-modeling-and-simulat-2007-10-01/
[13] ASME, V&V 40-2018, Assessing Credibility of Computational Modeling Through Verification and Validation: Application to Medical Devices, FDA 공식 표준 기록. https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfstandards/detail.cfm?standard__identification_no=38534
[14] FDA, Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions, 2023. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions
[15] Brahma 등, Managing Uncertainty through Margins: Insights from Aerospace Engineering Practice, Design Science 12, 2026. https://www.cambridge.org/core/journals/design-science/article/managing-uncertainty-through-margins-insights-from-aerospace-engineering-practice/D745F300A6A9BFF08A15C104729EC611
[16] Belia 등, Researchers Misunderstand Confidence Intervals and Standard Error Bars, Psychological Methods 10, 2005. https://pubmed.ncbi.nlm.nih.gov/16392994/
