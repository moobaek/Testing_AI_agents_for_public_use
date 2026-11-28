---
id: E102-webgpt-adjacent
question_id: E102
domain: simulation-evaluation
source: webgpt-adjacent
title: 같은 기준 시드를 공유한 효과 예측에서 평가 누출 막기
origin: platform_all/factory_automation_mvp_web/claude/math-third-batch-review-20261128.md — 다른 팔도 같은 기준 시드를 써서 새 시드 성능 미상
---
# E102 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 공유 기준판 대비값으로 학습한 대리모형의 검증 — 이웃 분야와 2021–2026년 동향

조사일: 2026-11-29. 대상: TAKT 물류·공장·AMS·공통 물리의 정책 및 레버 대리모형. 기존 일반 조사와 다른 분야의 실험 설계, 검증 기준, 공개 자료, 재현 실험을 중심으로 작성한다.

## 0. 요약 및 조사 경계

기존 E102 일반 보고서 원문을 GitHub master에서 읽었다. 원본: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E102/webgpt.md (읽은 blob SHA: 8c47c917563fb60f986e957739070cc0c65b6c57). 이미 검토한 CRN, Dunnett, stochastic kriging, 그룹 CV, 일반 군집 회귀, SimOpt 재고 모형의 설명은 반복하지 않는다. 이번 조사의 핵심은 **다른 분야에서는 어떤 추가 검증을 요구하는가**이다.

| 판정 | 이웃 분야가 주는 새로운 결론 | 근거 |
|---|---|---|
| 확립·권위 있는 방법론 | 임상시험의 estimand처럼 배포 모집단, 정책, 결과변수, 중도사건, 요약량을 계약으로 고정한다. 공유 기준판 자체보다 시대·버전·모집단 차이가 더 위험할 수 있다. | FDA/ICH E9(R1), 2021, https://www.fda.gov/regulatory-information/search-fda-guidance-documents/e9r1-statistical-principles-clinical-trials-addendum-estimands-and-sensitivity-analysis-clinical ; Bofill Roig et al., 2022, https://doi.org/10.1186/s12874-022-01683-w |
| 확립: 명시적 조건 아래 | 경제학의 다중 군집 교차적합은 두 군집 축 모두에서 학습 관측과 평가 관측을 격리한다. 행 무작위 분할과는 다른 표본 설계다. | Chiang, Kato, Ma & Sasaki, 2022, https://doi.org/10.1080/07350015.2021.1895815 |
| 경험적 증거, 전이 조건부 | 단일세포 연구는 미관측 조합과 공통 대조군의 일반 변동을 분리한다. 2025–2026년에는 단순 모델 우위라는 결론과 평가척도 자체가 둔감하다는 반론이 함께 발표되었다. | Viñas Torné et al., 2025/2026, https://www.nature.com/articles/s41587-025-02777-8 ; Miller et al., 2026, https://www.nature.com/articles/s41587-026-03307-w |
| 일반 관행·적용 권고 | 제어·OR에서는 예측오차 외에 실제 선택의 후회손실, 안전제약 및 교란에 대한 강건성, 평가 비용을 측정한다. | Yuan et al., 2022, https://doi.org/10.1109/LRA.2022.3196132 ; Mandi et al., 2024, https://doi.org/10.1613/JAIR.1.15320 |
| 조건부 이론 | 예측구간의 보정과 잘못된 정책 추천 위험의 보정은 다르다. 단조 손실 기반 conformal risk control 및 순차적 분포 이동 대응이 발전 중이다. | Angelopoulos et al., 2024, https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; Gibbs & Candès, 2024, https://www.jmlr.org/papers/v25/22-1218.html |
| 직접 근거 부족 | 모든 기준판 실행 ID, 체크포인트 계보, 시드, 시나리오 및 정책 조합이 동시에 미관측이고 공유 대조군 대비에 대한 실제 산업 성능·구간 보정까지 제공하는 사전 공개 고정 벤치마크: **not found**. | 아래 §6 공개 자료의 범위 및 제한 참조 |

**이번 보고서의 실행 증거:** 공개 CartPole 동역학을 참조한 독립 제어 모형에 외력 교란과 두 제어 이득을 추가했다. 모든 기준 정책과 후보 정책의 완전한 조합, 초기조건/교란 시드, 질량 시나리오를 서로 다른 학습·보정·시험 집합으로 나누었다. 시험 70개의 독립 생성 블록, 210개 대비에서 평균 예측기의 sign accuracy 56.19%에 대해 ridge 79.05%, 공분산 가중 FGLS 82.38%를 관측했다. 단, FGLS가 ridge보다 MAE를 줄인 차이의 조건부 95% bootstrap 구간은 0을 포함한다. 이는 여기서 실행한 제어 예제의 결과이며, TAKT 또는 실제 설비의 성능은 아니다. 코드와 수치·반증 조건은 §7.

### 0.1 조사 방법과 한계

Deep Research를 사용하지 않았다. 일반 웹 검색으로 platform trials/non-concurrent controls, multiway clustered cross-fitting, perturbation response benchmark, unseen combination, safe learning control, decision-focused learning, conformal risk control, online conformal prediction, surrogate benchmark를 조사했다. 출판사 및 저자 공개 원문/초록, 공식 소프트웨어 문서, 공개 코드와 데이터 접근 페이지를 확인했다. 2021–2026년 자료를 우선했다. FDA 지침은 공식 웹 페이지의 지위와 범위를, Bofill Roig et al. (2022) 및 Systema는 공개 본문을, 경제학은 출판기록·저자본 및 DoubleML 공식 예제를, 제어는 저자 arXiv 기록과 공개 코드·문서를 확인했다. Miller et al. (2026)은 PubMed 및 출판사 검색에서 제공된 원문 텍스트를 확인했으나 출판사 페이지 재열기 실패; Wei et al. (2026)은 출판사 초록·데이터 접근 기록까지만 확인했다. 세부 수치가 없는 문헌의 수치는 추정하지 않았다. 체계적 전수 문헌고찰은 아니다.

내부 문서(00-PROJECT-BRIEF.md, 01-FACTORY-SIM-BRIEF.md, 02-COMMON-ENGINE-BRIEF.md)는 프로젝트 상황 설명에만 사용한다. 공개 원시 데이터 URL 및 실제 실험의 난수 독립성·운영 고장 빈도: **not found**. 따라서 프로젝트에 대한 수치 승인선은 제안하지 않으며, 본문 예제의 수치·가중치·비용식·분할 규칙은 연구자가 이 보고서를 위해 정한 예제 설계로 명시한다.

## 1. (a) 임상시험의 estimand를 운영 정책의 판정 계약으로 옮기기

FDA가 2021년 5월 게시한 ICH E9(R1) 최종 지침은 임상 질문에 맞추어 비교할 치료, 대상 모집단, 평가변수, 치료 후 발생하는 중도사건의 취급, 모집단 수준 요약을 명시하도록 하는 구조를 제공한다. 이를 추정 대상(estimand), 추정 방법(estimator), 계산된 추정치(estimate)로 구분하는 것이 핵심이다. 공식 지침: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/e9r1-statistical-principles-clinical-trials-addendum-estimands-and-sensitivity-analysis-clinical . 적용 설명: https://www.bmj.com/content/384/bmj-2023-076316 (2024, BMJ). 지침은 의약품 임상시험용이지 공장 시뮬레이터에 적용되는 법규가 아니다.

| 임상시험에서 명시하는 항목 | TAKT에 옮길 운영 정의(본 보고서 제안) |
|---|---|
| 모집단 | 특정 판/운영 상태/고장 종류와 강도/계절·수요 분포; 실제 배포에서 마주치는 의사결정 시점의 분포 P |
| 치료 조건 | 현재 운영 정책 b, 개입 정책 a, 허용 레버 범위와 선택 절차 |
| 평가변수 | 비용/실행, OTIF(납기 도래 작지 중 정시 종료 비율), 해결 여부, 안전 및 품질 제한 |
| 중도사건 | 후보 실행 중 고장 자연 회복, 유지보수 선승인, 시뮬레이터 중단, 재고나 운전시간 제약으로 불능, 평가 기한 종료 |
| 모집단 요약 | 기대 절감액, 최소 개선폭 초과 확률, 악화 위험, 제약 위반률; 정해진 층별 가중치와 독립 블록 단위 CI |

근거: ICH/FDA 위 지침과 https://www.bmj.com/content/384/bmj-2023-076316 . 표는 의약 분야 용어의 운영 적용 제안이며 프로젝트의 확정 표준은 아니다.

### 1.1 수학적 정의와 시간 경계

비용 최소화 문제에서 X_t는 의사결정 t까지 이용 가능한 관측과 알려진 시나리오 조건, R은 t 이후 외생 난수, H는 평가 구간이다. Y^H(X_t,a,R)는 해당 구간 비용(비용 단위/실행)이다. 모든 후보 비교의 방향을 다음과 같이 통일한다.

$$
D_{g,a}=Y^H(X_{t,g},b_g,R_g)-Y^H(X_{t,g},a,R_g),\quad
m(x,b,a)=E_{R\mid x}[D],\quad p_\delta(x,b,a)=P(D>\delta\mid x).
$$

D>0이면 개선이며 δ는 사전 정한 비용 단위의 실질 최소 개선폭이다. m은 미래 시드에 대한 평균, D는 실현 대비, p는 무차원 확률이다. 운영자는 이 중 어느 것을 예측하는지 결정해야 한다. 현재 시점에서 기준판 장부 전체가 없으면 Y(b)를 특징으로 넣지 않는다. 기준판을 먼저 한 번 실행하는 제품이라면 그 결과만 허용하고 실행 시간과 비용을 포함한다. 완전 미래 정보와 알려진 외생 예측을 구분한다. 이 식은 프로젝트 적용 정의이며 ICH의 estimand 원칙 및 Gymnasium의 관측/행동 인터페이스에 근거한다: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/e9r1-statistical-principles-clinical-trials-addendum-estimands-and-sensitivity-analysis-clinical ; Towers et al., 2024, arXiv:2407.17032, https://arxiv.org/abs/2407.17032 .

실제로 비교할 정책 선택기 π도 평가 대상으로 등록한다. 선택할 수 없을 때 현 정책 b를 유지하는 것을 포함한다. 제약을 위반한 후보의 숫자를 미집계하지 않는다. 예를 들어 시뮬레이션 끝까지 미완료인 작지가 지각 장부에서 사라진다면 대상 변수 자체가 왜곡될 수 있다. 이는 내부 프로젝트 요약의 잠정적 문제이며 외부 증거가 아니다. 해법으로 평가 기간, 종료 시 미완료 처리, 실패 실행의 사전 규칙을 고정하고 같은 대상에 대한 민감도 분석을 한다. 법규나 품질 위반을 비용 절감으로 상쇄할지는 별도 정책 결정이다. ICH의 중도사건 구별 근거: https://www.bmj.com/content/384/bmj-2023-076316 .

### 1.2 희귀 사건의 과대표집 — 모집단과 위험층은 별개다

고장 층 f의 배포 비율을 P_f, 실험 표본 비율을 Q_f로 놓자. 동일한 층 안의 표본이 목표 모집단을 대표하며 Q_f>0 whenever P_f>0일 때 다음은 조건부 평균의 전확률 항등식에서 나온 층화 추정량이다.

$$
\widehat L_P=\sum_f P_f\,\widehat L_f,\qquad
\widehat L_f=\frac{1}{G_f}\sum_{g\in f}\ell_g,\qquad
w_f=P_f/Q_f.
$$

G_f는 독립 블록 수이고 ℓ_g는 그 블록에서 후보 손실을 사전 선언한 배포 후보 분포로 평균한 값이다. 층 간 공유 블록이 있으면 합의 분산에 공분산을 포함한다. 모든 후보 행을 단순히 합쳐 Q_f 기준으로 평가한 값은 시험 설계 분포의 성능이다. 안전 중요층은 최악층 결과와 표본 부족 여부를 별도 공개한다. P_f 자체 미상인 경우 각 층별 결과만 식별 가능하다고 보고, 가중치 민감도 또는 상·하한을 제시한다. 실제 TAKT의 P_f: **not found**. 임상 estimand의 모집단 조건과 제어 제약 분리의 프로젝트 적용이다: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/e9r1-statistical-principles-clinical-trials-addendum-estimands-and-sensitivity-analysis-clinical ; https://doi.org/10.1109/LRA.2022.3196132 .

## 2. (b) 플랫폼 임상시험 — 공유 기준판의 비용 절감과 비동시 대조군의 함정

### 2.1 임상시험의 대응 구조

Bofill Roig, Krotka, Burman, Glimm, Gold, Hees, Jacko, Koenig, Magirr, Mesenbrink, Viele & Posch (2022), BMC Medical Research Methodology 22:228, https://doi.org/10.1186/s12874-022-01683-w 는 팔이 시차를 두고 추가되는 플랫폼 임상시험을 연구했다. 동일 시기에 배정될 수 있었던 대조군과 과거 대조군을 나누고, 시간 효과가 공통이고 모형 척도에서 가산적인 경우 과거 대조군까지 활용할 수 있음을 보였다. 팔별 시간 변화가 다르면 오차 및 편향이 커질 수 있다. 논문 원문: https://link.springer.com/article/10.1186/s12874-022-01683-w .

다음은 해당 분석 구조의 시뮬레이션 적용식이다.

$$
E[Y_{ga}\mid a,v]=\eta+\theta_a+\tau_v+\xi_{av},\quad\theta_b=0.
$$

v는 실행 버전/기간, τ_v는 공통 기간 효과, ξ_av는 팔×기간 상호작용, Y는 비용/실행, η와 θ_a, τ_v, ξ_av도 비용 단위이다. 공통 시간 효과 모형은 ξ_av=0으로 제한한 특수 사례다. 새로운 레버의 효과를 오래된 기준판과 비교하는 상황에서는 엔진·장부·수요 생성기가 바뀌는 것을 기간 변화로 본다. 원인과 해법의 구분: 해당 논문은 환자의 무작위 배정 구조를 사용하므로 TAKT의 공통 난수 브랜치에 동일 표준오차를 그대로 적용할 수 없다. 버전 변경이 목표 변수의 정의까지 바꾸면 단순 공통 기간 절편으로 보정할 근거가 없다.

단순 과거 기준판 사용 편향을 직접 유도하면 다음과 같다.

$$
E[Y_{b,v_0}-Y_{a,v_1}]-E[Y_{b,v_1}-Y_{a,v_1}]
=E[Y_{b,v_0}]-E[Y_{b,v_1}].
$$

단위는 비용/실행. 표본을 무한히 늘려도 목표 시기 기준판 평균의 변화가 0이 아니라면 이 편향은 사라지지 않는다. 이는 기대값 선형성으로부터 나오는 항등식이며 위 임상 논문의 시간 변화 문제와 대응한다.

### 2.2 최근 연구와 전이

| 연구 | 증거 및 수치의 분모 | 우리 프로젝트에서 할 일 |
|---|---|---|
| Bofill Roig et al., 2022, BMC Medical Research Methodology | 기본 모형에서 2개 기간, 대조군+2개 시험 팔; 제1종 오류는 공통 가산 효과와 분석·배정 조건에 의존. 기간별 분산·팔별 추세를 다룬다. https://doi.org/10.1186/s12874-022-01683-w | 동일 엔진 버전 기준판으로 주 판정. 과거 버전 데이터는 전이 실험으로 분리. |
| Bofill Roig et al., 2023, Trials 24:408, 범위 문헌고찰 | 비동시 대조군 이용의 편향 위험과 방법론을 정리. https://doi.org/10.1186/s13063-023-07398-7 | 과거 기준판의 버전·생성 날짜·코드 해시 기록. 새로운 기준판을 생략할 수 있는 조건을 검증. |
| Statistical Modeling to Adjust for Time Trends in Adaptive Platform Trials Utilizing Non-Concurrent Controls, 2025, Statistics in Medicine (저자 및 권호 세부: 이번 확인 범위에서 not found) | 스플라인은 충분히 매끄러운 추세에서 검정력 이득 가능; 공통 추세의 급변에서는 기간 고정효과가 강건한 경우. https://pubmed.ncbi.nlm.nih.gov/40491339/ | 엔진 버전의 불연속 점프를 연속적 드리프트로 자동 보정하지 않는다. |
| FDA, 2026년 6월, Master Protocols for Drug and Biological Product Development | 공식 웹 페이지상 비구속 초안이며 시행용 최종 지침이 아니다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/master-protocols-drug-and-biological-product-development | 플랫폼별 분석 계획과 근거 기록 관행을 참고. 산업 규정 또는 최종 지침으로 오인 금지. |

위 연구에서 얻은 공통 결론은 신규 후보가 추가될 때 구 기준판을 재사용해 계산을 줄이는 설계에 **시간/버전과 정책 상호작용의 검증**이 추가로 필요하다는 것이다. TAKT에서 실제 ξ_av 크기, 과거 기준판을 빌릴 수 있는 허용 기간, 장부 변경 간 보정계수의 산업 측정치: **not found**.

### 2.3 공분산을 어떻게 추적하는가: 공유 대조군 수와 실제 정보량

독립 환자군을 가정한 단순 다중 대조군 비교에서 대조군 평균 분산은 σ_0²/n_0이고 각 치료군 평균은 서로 독립이라면, 두 치료-대조 차이의 공분산은 σ_0²/n_0이다. 기간마다 일부 대조 관측만 공통일 경우, Δ_a와 Δ_c의 공유 대조 측 공분산은 공통 관측들의 가중치 곱의 합으로 계산된다. 일반식:

$$
\Delta_a=\sum_i w_{ai}Y_i,\quad
\operatorname{Cov}(\Delta_a,\Delta_c)=\sum_{ij}w_{ai}w_{cj}\operatorname{Cov}(Y_i,Y_j).
$$

가중치 w는 무차원이고 Y는 비용/실행이면 공분산은 비용 단위의 제곱이다. 위 식은 공분산 선형성의 직접 유도이다. TAKT에서는 환자 대신 실제 실행을 인덱스로, 동일 기준판의 복제 행 대신 동일 원시 실행 키로, 공통 난수로 상관된 모든 다른 실행의 공분산도 포함한다. 기존 E102의 행렬 표현을 재설명하는 대신 여기서는 **서로 다른 시기에서 어떤 대조 관측을 공유하는지를 기록하는 가중치 원장**을 추가한다. 임상 비동시 대조군과 추세의 근거: https://doi.org/10.1186/s12874-022-01683-w .

예제(수학적 가정, 실측 아님): 두 후보가 동일 기준 결과 하나를 각각 차감하고 후보 결과는 독립이라면 기준값 잡음이 둘 모두로 전파된다. 반대로 같은 외생 충격이 기준판과 후보판에 완전히 같은 가산량으로 작용하면 그 항은 차이에서 소거된다. 따라서 대조군 재사용 횟수 자체는 독립 관측 수나 상관계수가 아니다. 공분산을 고정 상수로 가정하기보다 각 판/팔에서 반복 계측해야 한다.

## 3. (b) 경제학 — 교차 구조의 표본 분할 및 추론

Chiang, Harold D., Kengo Kato, Yukun Ma & Yuya Sasaki (2022), Journal of Business & Economic Statistics 40(3), 1046–1056, 온라인 2021, https://doi.org/10.1080/07350015.2021.1895815 ; 저자본 https://arxiv.org/abs/1909.03489 . 시장×상품처럼 여러 축에서 충격이 공유되는 자료의 double/debiased ML을 위해 다중 군집 교차적합과 표준오차를 제시하였다. 시장점유율 분석에서 비군집 표준오차보다 두 축의 군집 표준오차가 커지는 사례를 보고한다(수치 표의 본 보고서 전사: not found). 공식 구현 예제: https://docs.doubleml.org/stable/examples/R_double_ml_multiway_cluster.html .

### 3.1 교차 분할을 그림 없이 수식으로 정의

기준판 계보 i∈I와 정책 조합 j∈J를 각각 K개의 서로소 묶음 I_k, J_l로 나눈다. 평가 블록과 그 블록에 사용할 학습 집합을 다음처럼 정의한다.

$$
T_{kl}=I_k\times J_l,\qquad
A_{kl}=(I\setminus I_k)\times(J\setminus J_l).
$$

실제 데이터에 존재하는 관측만 취한다. 한 평가 블록을 기준으로 같은 기준판 행에 있지만 다른 팔인 셀 및 다른 기준판이지만 같은 팔인 셀은 학습에서 제외한다. 평가 묶음은 K²개다. 시나리오 그룹 h를 새 축으로 추가하면 제안 방식은 I_k×J_l×S_m과 세 축 각각의 여집합의 곱을 사용한다. 그러나 단순 세 축의 공식이 자동으로 모든 의존성에 대한 DML 정리의 보장을 준다는 뜻은 아니다. 원문의 다중 군집 교차적합 및 구현 근거: https://arxiv.org/abs/1909.03489 ; https://docs.doubleml.org/stable/examples/R_double_ml_multiway_cluster.html .

프로젝트 적용 규칙:

| 평가 목표 | 차단해야 할 축 | 허용하는 일반화 주장 |
|---|---|---|
| 같은 판과 팔, 새로운 실행 | baseline_run_id, seed/stream/checkpoint genealogy | 이미 알려진 정책 조합의 새 시드 |
| 같은 판, 신규 조합 | 위 + baseline/candidate의 canonical policy tuple | 알려진 판에서 신규 조합 |
| 신규 구성요소 | 위 + 사전 지정한 모든 레버 범주/정책 구성요소 | 신규 레버 수준 또는 계열, 단 조합 신규보다 어려움 |
| 신규 판/상태 | 위 + scenario family / board / fault generator version | 대상 신규 시나리오 |
| strict joint cold start | 위 중 주장에 필요한 모든 축, 특히 기준 정책의 조합도 제외 | 동시 미관측 환경·시드·정책에 한정한 성능 |

기준판과 후보판이 원시 실행 또는 체크포인트를 다른 방식으로 공유하면 먼저 실제 실행 의존 그래프의 연결 성분을 묶는다. 기준판 그룹과 팔 그룹은 일반화 축이며 모든 팔이 같은 이름이라는 이유로 전체 데이터가 하나의 확률적 독립 단위가 되는 것은 아니다. 새로운 팔에 대한 추론을 원할 때만 별도의 정책 모집단과 교차 의존성을 설계한다. 연결 성분이 하나뿐이면 독립 평가가 불가능할 수 있다. 그 경우 새 독립 블록을 생성한다. 이는 다중 교차적합 구조에서 가져온 설계 권고이다.

K=5의 균형 완전 교차 표(가정)에서는 1개 셀 그룹에 대해 학습에 사용할 수 있는 셀 비율이 (4/5)²=0.64, 테스트 1/25=0.04, 나머지 0.32는 그 fold에서 제외된다. 3축이라면 (4/5)³=0.512이다. 이는 교차 분할의 조합적 계산이며 논문의 측정값이 아니다. 데이터가 희소·불균형하면 비율은 달라진다. 행 개수 감소는 검증이 잘못된 것이 아니라 질문을 더 엄격하게 한 결과일 수 있다.

### 3.2 DML과 단순 감독학습의 차이

경제학 DML의 목표는 교란 변수 등 nuisance 모델을 사용하면서 특정 구조적 추정량을 추론하는 것이다. 이 프로젝트는 두 정책의 시뮬레이션 결과를 직접 만들 수 있다면 인과효과를 관측 자료로부터 식별하는 IV/성향점수 보정이 필요하지 않을 수 있다. 교차적합의 **분할 규칙과 군집 불확실성**은 이전할 수 있지만, DML의 직교 점수·도구변수 모형이 자동으로 대리모형의 예측 성능을 보장하지 않는다. Chiang et al. 논문 및 PLIV 예제의 목표: https://doi.org/10.1080/07350015.2021.1895815 ; https://docs.doubleml.org/stable/examples/R_double_ml_multiway_cluster.html .

고정 모델의 두 축 교차 손실에 대해 개략적으로, 평균 손실의 선형화 잔차 점수 u_ij를 그룹 합 U_i·, U_·j, U_ij로 만들고 두 축 샌드위치의 meat를 다음과 같은 포함-배제 형태로 구성할 수 있다.

$$
M=\sum_i U_{i\cdot}U_{i\cdot}^\top+\sum_j U_{\cdot j}U_{\cdot j}^\top-\sum_{ij}U_{ij}U_{ij}^\top .
$$

스케일 및 bread는 추정량의 정의에 따른다. 이는 다중 군집 원리의 적용 설명이며 실제 프로젝트의 적합도·표본 구조에 따라 달라진다. 관련 원문: Chiang et al., 2022, https://arxiv.org/abs/1909.03489 ; 기초 참고 Cameron, Gelbach & Miller (2011), JBES, https://doi.org/10.1198/jbes.2010.07136 (기존 E102에서도 사용). 몇 개의 고정 팔 또는 고정 판만 있는 상황에서 이를 무조건 적용하여 새로운 판 모집단 CI를 주장하지 않는다. 본 예제에서는 판/팔 고정 조건으로 시드 블록만 재추출한다.

## 4. (b,c) 단일세포·약물 조합 — 기준 대비와 조합 효과를 검증하는 최신 사례

### 4.1 2025–2026: 일반적 변화만 맞추는 모델

Viñas Torné, Wiatrak, Piran, Fan, Jiang, Teichmann, Nitzan & Brbić, Systema, Nature Biotechnology 44, 1050–1059 (2026; 2025-08-25 온라인), https://www.nature.com/articles/s41587-025-02777-8 . 공통 대조군과 처치군 사이의 체계적 변화가 강할 때 단순 처치 평균도 좋은 지표를 얻는다는 문제를 분석하였다. 6개 출처의 10개 데이터셋(3개 기술, 5개 세포주)을 사용했다. 신규 유전자 처치 및 조합에 대해 평균 기반 방법을 비교 대상으로 포함하였다. 분할은 처치의 25%를 시험에 두고 3회 시드 변경으로 반복한다. 두 유전자 모두 훈련에 없었던 Norman 자료의 시험에서 matching mean이 GEARS에 비해 Pearson Δ에서 상대 11% 우위를 보였다는 보고가 있다. 여기서 11%는 상관 지표의 상대 개선이며 11%p 정확도가 아니다. 출처: 위 원문 Methods/Results, https://github.com/mlbio-epfl/systema .

대조 세포의 평균을 c, 처치 j의 평균을 z_j, 예측을 \hat z_j라 하자. Δ_j=z_j-c, \hat Δ_j=\hat z_j-c는 발현값 단위 벡터다. 공통 처치 변화가 큰 경우 이를 제거한 처치별 잔차를 별도로 측정한다. 다음은 시뮬레이터에 맞춘 제안이다.

$$
\bar D_{\mathrm{train},f}=E_{\mathrm{train}}[D\mid f],\quad
D^\perp=D-\bar D_{\mathrm{train},f},\quad
\hat D^\perp=\hat D-\bar D_{\mathrm{train},f}.
$$

고장층 f의 평균 절감액을 맞춘 것인지 그 안의 후보 구분까지 성공한 것인지 확인한다. 단, 모든 행에서 같은 상수를 빼면 일반 MAE는 변하지 않는다. 그러므로 실제 추가 지표는 층 평균 모델 대비 성능 차이, 동일 블록 내 후보 순위, 후보 간 차이의 오차로 설정한다. 시험 레이블에서 층 평균을 구해 실제 예측에 공급하지 않는다. Systema의 reference 변화 및 처치 특이성 강조에서 가져온 제안이지 생물학적 metric을 그대로 옮긴 것이 아니다.

### 4.2 2026년 반론: 평가지표 자체의 민감도를 양성 대조로 검증

Miller, Henry E., Gabriel M. Mejia, Francis J. A. Leblanc, Brendan Swain, Bo Wang & Lucas Paulo de Lima Camillo, Deep learning perturbation models can outperform baselines on calibrated metrics, Nature Biotechnology, 2026-10-01 온라인, https://www.nature.com/articles/s41587-026-03307-w ; https://pubmed.ncbi.nlm.nih.gov/42823510/ .

이 연구는 14개 데이터셋 및 18개 지표를 검토하여 일부 지표가 처치 특이 신호에 둔감하다고 평가했다. 양성·음성 대조 예측을 사용한 척도 동적 범위 분율(DRF) 제안의 일반화 형태는 다음과 같다.

$$
\mathrm{DRF}=\frac{M(\hat y_+)-M(\hat y_-)}{M(y)-M(\hat y_-)+\epsilon}.
$$

M은 동일한 시험 평가척도(예: 오차 또는 상관), y는 참값, \hat y_+와 \hat y_-는 각각 측정 재현 정보를 가진 양성 대조와 비정보성 음성 대조, ε는 분모 안정화 항(척도와 같은 단위)이다. DRF는 무차원이다. 손실이 작을수록 좋으면 분자·분모가 함께 음수가 될 수 있으므로 실무에서는 부호와 근접 0 분모를 명시적으로 처리한다. 프로젝트에는 동일 조건의 독립 반복 평균으로 만드는 양성 대조(실제 서비스에서는 사용 불가)와 훈련 평균/단일 레버 모델의 음성 대조를 놓아 지표의 개선 여지가 있는지 점검하자. 이는 예측 구간의 확률 보정과 다른 의미의 척도 보정이다.

논문이 보고한 수치: Replogle22 K562 미관측 단일 처치 n=2,045개 및 Wessels23 미관측 조합 n=187개(그림 2의 비교 단위). Norman19에서 훈련 조합 탐색 공간의 0.63%, Wessels23에서 10.3%를 사용한 차이를 논의한다. 해당 실험은 미관측 세포 맥락의 동시 검증을 하지 않았다. 잘 보정한 척도에서는 일부 딥러닝 모형이 단순 기준선을 넘었다. 이 주장을 TAKT의 sign accuracy 또는 가격/비용 정확도로 전환할 수 없다. 출처: https://www.nature.com/articles/s41587-026-03307-w .

따라서 단순 모델을 반드시 비교해야 한다는 2025년 결과와, 양성 대조까지 평가해야 한다는 2026년 보완은 양립한다. 특정 아키텍처가 보편적으로 우수하다는 판정은 논쟁적이다. 특히 시험 레이블을 활용하는 양성 대조는 제품의 후보 점수 경쟁자가 아니라 **평가척도의 해상도를 확인하는 진단용**이다. 이 연구의 출판사 페이지 직접 재열기는 실패했고 PubMed 및 출판사 검색 제공 본문을 사용하였다.

### 4.3 최신 대규모 벤치마크

Wei, Zhiting et al. (2026; 2025-12-11 온라인), Nature Methods 23, 451–464, https://www.nature.com/articles/s41592-025-02980-0 . 27개 방법, 29개 데이터셋, 6개 지표로 새로운 세포 맥락과 처치의 일반화를 비교했다. 공개된 처리 데이터: https://doi.org/10.6084/m9.figshare.28143422 ; https://doi.org/10.6084/m9.figshare.28147883 ; https://doi.org/10.5281/zenodo.14607156 ; https://doi.org/10.5281/zenodo.14638779 . 출판사 본문은 구독 접근 제한으로 수치 표 및 각 분할의 모든 대조 세포 ID를 확인하지 못했다. 각 데이터의 이용 허락 범위는 별도 저장소의 조건에 따르며 이번 조사에서 일괄 라이선스: **not found**.

교훈은 신규 조합의 부분 구성요소가 이미 학습에 있는 경우와 전혀 없는 경우를 분리하고 새로운 환경과 새로운 개입의 검증을 합치지 말라는 것이다. TAKT에서는 동일 레버를 새 값으로 조합한 정책, 처음 보는 레버, 새로운 공장 상태를 세 가지 다른 도전으로 본다.

## 5. (b,c) 제어·운영연구·통계 — 선택 위험과 보정

### 5.1 의사결정 초점 학습

Mandi, Jayanta, James Kotary, Senne Berden, Maxime Mulamba, Victor Bucarey, Tias Guns & Ferdinando Fioretto (2024), Journal of Artificial Intelligence Research, 1623–1701, https://doi.org/10.1613/JAIR.1.15320 . Decision-focused learning(DFL) 방법군을 정리하며 7개 문제에서 11개 방법을 비교하였다. 공개 서지/초록: https://mlanthology.org/jair/2024/mandi2024jair-decisionfocused/ . 세부 문제별 수치 및 성능 순위는 이번 확인에서 **not found**. 본 보고서가 가져오는 것은 비용 추정치 자체만 최소화하지 않고 결정 결과의 손실을 함께 비교하는 관점이다.

$$
\hat a_g=\arg\max_{a\in\{b\}\cup\mathcal A_g}\hat D_{g,a},
\quad \hat D_{g,b}=0,\quad
\mathrm{Regret}_g=\max_{a\in\{b\}\cup\mathcal A_g} D_{g,a}-D_{g,\hat a_g}.
$$

D_{g,b}=0, A_g는 같은 의사결정 시점의 허용 후보이다. regret는 비용/실행 단위, 0 이상이다. 실현별 최대값은 미래를 아는 진단용 oracle이지 실제 배포에서 달성 가능한 정책이 아니다. 평균 효과에 대한 정책 선택을 평가하려면 각 후보를 새 독립 시드에 반복하고 평균 대비로 regret를 추정하는 별도 시험이 필요하다. 또한 제약을 만족하는 후보 집합을 미래 참값으로 미리 제거하면 실무 평가가 낙관적일 수 있으므로, 의사결정 시점에 사용할 제약 판정과 사후 참 제약을 구별한다. 직접 비용 부호, 실제 선택 regret, 제약 위반 비율 및 계산 시간은 서로 다른 지표이다.

### 5.2 제어 분야의 반복 가능한 교란 테스트

Yuan, Zhaocong, Adam W. Hall, Siqi Zhou, Lukas Brunke, Melissa Greeff, Jacopo Panerati & Angela P. Schoellig (2022), IEEE Robotics and Automation Letters 7(4), 11142–11149, https://doi.org/10.1109/LRA.2022.3196132 ; 저자본 기록 https://arxiv.org/abs/2109.06325 ; 공개 코드 https://github.com/learnsyslab/safe-control-gym .

Safe-Control-Gym은 cart-pole, 1D/2D quadrotor의 3개 동역학 시스템, 안정화·추종이라는 2개 과제, 외력/상태/물성 교란과 안전제약을 다루는 연구용 시험 환경이다. MIT 허락 조건은 https://github.com/learnsyslab/safe-control-gym/blob/main/LICENSE . 공개 코드의 재현 branch는 submission(저장소 README 참조). 이를 TAKT에 옮기면 평상시 외에도 마찰·정비·고장·수요처럼 물리적 또는 외생적 변화의 시드 목록을 분리하고, 동일 시드의 현 정책·후보 정책을 함께 평가하되 별도 시험의 교란 목록을 봉인해야 한다. 안전 제약, 안정성 및 시뮬레이션에서 실기기로의 검증은 별도다. 제어기 성능 숫자를 물류 비용으로 변환할 근거: **not found**.

### 5.3 확률 보정에서 조치 위험 보정으로

Angelopoulos, Anastasios N., Stephen Bates, Adam Fisch, Lihua Lei & Tal Schuster (2024), ICLR, Conformal Risk Control, https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html . 단조 손실의 기대값을 제어하도록 split conformal 아이디어를 확장한다. 이론의 유한 표본 오차 차수 O(1/n)은 보정 독립/교환가능 단위 수 n에 관한 것이지 시뮬레이션 대비 행 수가 아니다. 다음은 그룹을 하나의 관측으로 취하는 적용 제안이다.

$$
L_g(\lambda)=\mathbf 1\{\exists a:\ \hat D_{g,a}-q_\lambda>0,\ D_{g,a}\le \delta\},
\qquad
\hat R(\lambda)=n^{-1}\sum_{g=1}^n L_g(\lambda).
$$

q_λ가 λ에 따라 증가하면 추천 집합은 줄고 L_g는 단조 비증가한다(고정 예측 및 후보 집합). L_g∈[0,1]로, 한 블록에 하나라도 잘못된 개선 추천이 있으면 1이다. 임계값을 크게 하면 모든 후보를 거부할 수 있으므로 coverage/selectivity와 평균 regret도 동시에 보고한다. CRC의 일반적인 유한 표본 상한 구조를 차용하여, 적합한 교환가능성·손실 단조성·존재 조건 아래 보정 시 ((n/(n+1))\hat R(λ)+1/(n+1))≤α인 λ를 선택하는 방식으로 설계할 수 있다. 이것은 조건부 잘못된 추천률 P(실패|추천) 자체의 보장과는 다르며 모든 평가 시나리오에 대한 조건부 보장도 아니다. 이 보고서 예제는 CRC 자체를 검증한 것이 아니라 그룹 절대오차 구간과 결정 지표를 비교한다.

Gibbs, Isaac & Emmanuel J. Candès (2024), JMLR 25(162), 1–36, https://www.jmlr.org/papers/v25/22-1218.html . 순차 예측에서 분포 변화에 적응하는 예측집합을 제안하고 금융 변동성과 COVID-19 사례 수 자료에 시험하였다. 이로부터 가져올 수 있는 것은 시뮬레이터/현장 결과가 순차적으로 들어오는 환경에서 최근 오차의 보정 정책을 따로 운영한다는 관점이다. 라벨이 늦게 확정되거나 레버 선택 때문에 관측 자체가 선택되는 환경에서는 동일 결과를 보장하지 않는다. 예시로 그룹 시점 t에서 목표 누락률 α, 실제 누락 I_t∈{0,1}일 때 다음과 같은 ACI식 업데이트를 생각할 수 있다.

$$
\alpha_{t+1}=\alpha_t+\gamma(\alpha-I_t).
$$

γ는 무차원 학습률이다. 누락이 나면 α_t를 줄여 다음 구간을 넓히는 방향이다. 실제 Gibbs & Candès 2024의 적응 학습률 알고리즘 전체와 동일하지 않으며 이 식은 기본 아이디어의 설명이다. 완전히 새 팔과 시나리오에서 최초 배포 전 충분한 라벨을 얻지 못한다면 순차 보정은 해결책이 아니다. 표본 부족 시 fallback과 신규 시험이 우선이다.

## 6. (d) 공개 검증 자료 및 접근·한계

| 자료 | 공개 접근 및 조건 | 실제 분할/가용성 | E102의 정확한 요구 충족 여부 |
|---|---|---|---|
| Systema (2025/2026) | 원문 OA https://www.nature.com/articles/s41587-025-02777-8 ; 코드 https://github.com/mlbio-epfl/systema ; 데이터 안내 https://brbiclab.epfl.ch/projects/systema/ ; 데이터별 허락 조건 확인 필요, 코드 라이선스 명시 확인 not found | 미관측 처치/조합 분할, 데이터 처리 notebook. 예: Norman GSE146194, Replogle https://doi.org/10.25452/figshare.plus.20022944 | 새로운 처치 검증에 매우 가깝지만 대조 실행 ID와 시드까지 동시 격리한 산업 정책 벤치마크는 아님 |
| Wei et al. (2026) | https://www.nature.com/articles/s41592-025-02980-0 ; 처리 자료 DOI https://doi.org/10.5281/zenodo.14607156 및 https://doi.org/10.6084/m9.figshare.28143422 ; 논문 본문 구독 제한, 데이터 라이선스 개별 확인 | 맥락 및 처치별 OOD 비교, 세부 manifest 직접 검사 not found | 동시 기준판 계보 차단 여부 not found |
| Safe-Control-Gym (2022) | MIT https://github.com/learnsyslab/safe-control-gym/blob/main/LICENSE ; https://github.com/learnsyslab/safe-control-gym | 물리 모델, 제어 제약, 반복 교란, 재현 branch | 시험용 환경. 공유 기준판 대비의 기성 고정 strict split not found |
| Gymnasium CartPole | MIT https://github.com/Farama-Foundation/Gymnasium ; 참조 구현 https://github.com/Farama-Foundation/Gymnasium/blob/main/gymnasium/envs/classic_control/cartpole.py | 공개 동역학, 초기 상태, 종료 조건, 시드 API. 본 보고서에서 별도 split 생성 | §7에서 신규 기준판·정책 조합 동시 차단을 재현 가능하게 구성. 기존 공식 Gymnasium 벤치마크라고 부르지 않음 |
| YAHPO Gym, Pfisterer, Schneider, Moosbauer, Binder & Bischl (2022), AutoML/PMLR 188 | https://proceedings.mlr.press/v188/pfisterer22a.html ; https://github.com/slds-lmu/yahpo_gym ; 라이선스 세부 이번 확인 not found | 14개 시나리오, 700개 초과 HPO 문제, 다중 충실도·다목적 surrogate benchmark. 저자들은 표형 benchmark가 최적화기 순위를 충실히 나타내지 못할 수 있음을 보고 | 대리 평가기의 순위 보존 검증에 참고. 공유 기준판 데이터/독립 실제 실행 시험의 고정 split not found |

**완전히 일치하는 기존 공개 벤치마크: not found.** 다음 절은 외부 모델을 근거로 직접 만든 분할과 실행 결과이다. 이는 공개 생성 코드와 고정 시드 목록을 제공하는 재현 검증 재료이며 독립 제3자가 사전에 봉인한 시험 세트 또는 실공장 원시 데이터는 아니다. 모든 자료의 다운로드 및 전체 재현을 이번 조사에서 수행하지 않았다.

## 7. (e) 재현 비교 — 공개 CartPole 동역학 기반의 제어 대리모형

일반 E102는 재고 모형을 검증했으므로, 이번에는 인접 분야인 제어계의 공개 수식으로 독립 예제를 실행했다. 출처: Gymnasium 참조 구현 https://github.com/Farama-Foundation/Gymnasium/blob/main/gymnasium/envs/classic_control/cartpole.py ; 라이브러리 설명 Towers et al. (2024), https://arxiv.org/abs/2407.17032 . 아래는 원래 환경의 점수나 설치 패키지 실행이 아니라 동역학 식을 사용한 자체 NumPy 구현이다.

### 7.1 공개 동역학과 제안 실험의 단위

카트 위치 x[m], 속도 v[m/s], 막대 각도 θ[rad], 각속도 ω[rad/s], 카트 질량 M=1 kg, 막대 질량 m[kg], 중심까지 거리 l=0.5 m, g=9.8 m/s², 시간 간격 h=0.02 s. 카트에 힘 F[N]가 작용할 때 참조 동역학은 다음과 같다.

$$
u=\frac{F+ml\omega^2\sin\theta}{M+m},\quad
\ddot\theta=\frac{g\sin\theta-u\cos\theta}{l(4/3-m\cos^2\theta/(M+m))},\quad
\ddot x=u-\frac{ml\ddot\theta\cos\theta}{M+m}.
$$

각 위치와 속도를 explicit Euler로 갱신한다. 종료 조건 |x|>2.4 m 또는 |θ|>12°(π/15 rad)는 참조 구현과 같다. 원본 환경은 10 N의 두 방향 힘 및 기본 0.1 kg 막대 질량을 사용한다. 근거: 위 CartPole 공개 코드. 이 보고서는 질량을 변화시키고 외력 교란을 추가하며 제어 법칙과 평가 장부를 새로 정한다. 다음 수치는 원래 벤치마크의 성능 요구나 실제 장치 물성이 아니다.

$$
F_t=10\,\mathrm{sign}_{+}(\theta_t+k_D\omega_t+k_X x_t+0.05 v_t)+e_t,
\quad e_t\sim N(0,2^2)\ {\rm N}.
$$

sign_+는 0 이상 +1, 미만 -1. k_D는 s, k_X는 rad/m, 속도 계수 0.05는 rad·s/m 단위(각도를 rad로 간주)이다. 초기 상태 네 성분은 각자 해당 단위에서 U(-0.05,0.05)로 생성한다. 한 독립 블록에서 초기 상태와 150개의 외력 잡음을 한 번 생성한 후 모든 팔이 공유한다. 결정 시점은 첫 실행 전이며, 초기 관측 z와 질량 m과 제어 이득만 사용한다. 실제 미래 외력 및 기준 결과는 특징에서 제외한다.

$$
J(a)=\frac{1}{T}\left[\sum_{t=1}^{n_a}((x_t/2.4)^2+(\theta_t/(\pi/15))^2)+2(T-n_a)\right],\quad D=J(b)-J(a).
$$

T=150 스텝(3 s), n_a는 종료까지 스텝(최대 T), 정규화 비용 J와 개선 D는 무차원이다. 종료 시 남은 스텝마다 2의 비용을 더해 조기 종료가 짧은 관측 분모 때문에 유리해지지 않도록 설계했다. x와 θ는 업데이트 직후 값. 이 비용식은 본 보고서의 가정이며 제약 안전을 증명하지 않는다. 외력 분포, 이득 격자, 비용 가중치, 모델 정규화 및 기준선은 프로젝트의 사용자 승인값이 아니라 재현용 선택이다.

### 7.2 엄격 분할 manifest (이 보고서 생성)

| 집합 | 질량 m kg (시나리오) | 시드(각 질량 순서대로 연속 할당) | 기준 정책 이득 (k_D,k_X) | 후보 정책 이득 | 독립 블록/대비/원시 실행 |
|---|---|---|---|---|---|
| train | 0.08, 0.10, 0.14 | 0–89, 질량당 30 | (0.12,0.03), (0.18,0.06) | (0.08,0.03), (0.08,0.09), (0.15,0.03), (0.15,0.09), (0.24,0.03), (0.24,0.09) | 90 / 540 / 630 |
| calibration | 0.09, 0.13 | 1000–1049, 질량당 25 | (0.15,0.06), (0.24,0.06) | (0.10,0.04), (0.17,0.08), (0.22,0.05) | 50 / 150 / 200 |
| test | 0.11, 0.16 | 2000–2069, 질량당 35 | (0.10,0.06), (0.22,0.06) | (0.10,0.08), (0.17,0.04), (0.22,0.09) | 70 / 210 / 280 |

한 블록의 기준 정책은 두 개 중 j mod 2로 결정한다. 각 블록에서 기준판은 한 번만 계산한다. 후보 모두 다른 실행이며 기준판은 해당 블록 내 대비에 재사용된다. 전체 조합, 기준판 시드 및 질량값의 집합은 서로소임을 코드로 검사한다. 단, 개별 이득 값 및 동역학 구조는 공유하므로 신규 구성요소 완전 외삽은 아니다. 질량 0.16 kg은 훈련 최대값 0.14 kg 밖이다. 난수는 NumPy default_rng로 시드별 생성하며 이 예제에서는 독립 모의실현으로 간주한다. 실제 TAKT의 RNG 계보에 대한 증명은 아니다.

### 7.3 모델·보정·비교 기준

- M0: 훈련 대비 평균으로 모든 후보를 예측. 이 자료에서 음수여서 모든 후보를 비개선으로 판단한다.
- M1: 초기 상태와 질량 및 두 이득의 15개 정규화 특징을 가진 차분 ridge. 동일 정책 함수의 특징 차분을 사용하여 기준과 후보가 같으면 0을 예측한다.
- M2: M1과 같은 특징, ridge 0.1을 사용하되 훈련 잔차의 팔별 공분산을 이용하는 feasible GLS. 공분산 S를 0.5 S+0.5 diag(S)+10^-8 I로 정규화하고 역행렬의 평균 대각값을 1로 맞춘다. 후보 위치에 따른 공분산이 다른 기준 정책에도 공통이라는 근사이며 검증이 필요하다.

임계값 δ=0(실제와 예측 D>0이면 개선, D=0은 비개선). 학습에서만 모형과 S를 산출한다. 50개 보정 블록에서 그룹 최대 절대 잔차 E_g=max_a |D_ga-\hat D_ga|를 사용하여 90% 명목 구간의 폭 q를 46번째 순서 통계량(ceil((50+1)×0.9))으로 정한다. 예측구간은 [\hat D-q,\hat D+q]. 보정과 시험의 질량과 정책 조합이 다르므로 교환가능성 보장이 없으며 실제 포함률을 진단값으로만 사용한다. 이 방식은 그룹 단위 보정 제안이며 CRC의 본 실험 적용이나 확률 보정 완성을 주장하지 않는다. 관련 위험 보정 방법: https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html .

$$
SA=\frac{1}{Gm}\sum_{g,a}\mathbf 1\{(\hat D_{ga}>0)=(D_{ga}>0)\},\quad
MAE=\frac{1}{Gm}\sum_{g,a}|D_{ga}-\hat D_{ga}|,\quad
RMSE=\sqrt{\frac{1}{Gm}\sum_{g,a}(D_{ga}-\hat D_{ga})^2}.
$$

여기서 G=70, m=3(이 식에서 m은 후보 수; 질량 기호와 별개), 분모 210. 단위 SA는 비율, MAE/RMSE/구간 반폭 q 및 regret는 무차원 비용. 행 포함률은 포함된 대비/210, 그룹 포함률은 3개 후보 모두 포함한 블록/70. M0 대비 개선뿐 아니라 M1 대비 개선을 구별한다. 확률형 개선확률 p의 calibration 및 Brier score까지 검증한 결과: **not found**(이 예제는 보정된 오차구간을 검증한다). 대조적으로 §5.3은 잘못된 추천 손실에 대한 확률 위험 보정의 향후 설계이다.

### 7.4 재현 실행 코드

Python + NumPy 2.3.5로 아래 계산을 실제 수행했다. 출력 수치는 §7.5에 기록했다. 외부 환경 설치나 원시 파일 다운로드 없이 실행 가능한 독립 구현이며, Gymnasium 패키지 자체의 정책 실험이나 Safe-Control-Gym의 원래 논문을 재현한 것은 아니다.

~~~python
import numpy as np
from math import ceil

# scenario: pole mass kg; each block has new initial state and force-noise path
specs=[
    ([.08,.10,.14],30,0,[(.12,.03),(.18,.06)],
     [(.08,.03),(.08,.09),(.15,.03),(.15,.09),(.24,.03),(.24,.09)]),
    ([.09,.13],25,1000,[(.15,.06),(.24,.06)],
     [(.10,.04),(.17,.08),(.22,.05)]),
    ([.11,.16],35,2000,[(.10,.06),(.22,.06)],
     [(.10,.08),(.17,.04),(.22,.09)])
]
T=150
for get in [
    lambda s:set(s[0]),
    lambda s:set(range(s[2],s[2]+len(s[0])*s[1])),
    lambda s:set(s[3]+s[4])
]:
    sets=list(map(get,specs))
    assert all(not sets[i]&sets[j] for i in range(3) for j in range(i))

def sim(m,a,z,noise):
    x,v,th,w=z.copy(); c=0.
    for t,e in enumerate(noise):
        F=10*(1 if th+a[0]*w+a[1]*x+.05*v>=0 else -1)+e
        h=(F+m*.5*w*w*np.sin(th))/(1+m)
        aa=(9.8*np.sin(th)-np.cos(th)*h)/(.5*(4/3-m*np.cos(th)**2/(1+m)))
        ax=h-m*.5*aa*np.cos(th)/(1+m)
        x,v,th,w=x+.02*v,v+.02*ax,th+.02*w,w+.02*aa
        c+=(x/2.4)**2+(th/(np.pi/15))**2
        if abs(x)>2.4 or abs(th)>np.pi/15:
            c+=2*(T-t-1); break
    return c/T

# Only initial condition and scenario are available at decision time.
def phi(m,a,z):
    p,q=(a[0]-.16)/.08,(a[1]-.06)/.03
    s=(m-.12)/.04
    x,v,t,w=z/.05
    return np.array([p,q,p*p,q*q,p*q,p*s,q*s,p*x,q*x,
                     p*v,q*v,p*t,q*t,p*w,q*w])

def make(spec):
    ms,n,off,bs,arms=spec; P=[]; D=[]; R=[]
    for i,m in enumerate(ms):
        for j in range(n):
            seed=off+i*n+j; rng=np.random.default_rng(seed)
            z=rng.uniform(-.05,.05,4); noise=rng.normal(0,2,T)
            b=bs[j%len(bs)]; y0=sim(m,b,z,noise)
            xs=[]; ds=[]; rows=[]
            for a in arms:
                ya=sim(m,a,z,noise)
                xs.append(phi(m,b,z)-phi(m,a,z)); ds.append(y0-ya)
                rows.append((m,seed,b,a,y0,ya))
            P.append(xs); D.append(ds); R.append(rows)
    return np.array(P),np.array(D),R

(X,Y,_),(C,V,_),(H,Z,rows)=map(make,specs)
p=X.shape[-1]; A=X.reshape(-1,p); y=Y.ravel(); ridge=.1*np.eye(p)
beta=np.linalg.solve(A.T@A+ridge,A.T@y)
r=Y-X@beta
S=np.cov(r,rowvar=False)
W=np.linalg.inv(.5*S+.5*np.diag(np.diag(S))+1e-8*np.eye(Y.shape[1]))
W/=np.trace(W)/len(W)
gamma=np.linalg.solve(
    sum(x.T@W@x for x in X)+ridge,
    sum(x.T@W@d for x,d in zip(X,Y)))
models={
    'mean':(np.full_like(V,Y.mean()),np.full_like(Z,Y.mean())),
    'ridge':(C@beta,H@beta),
    'fgls':(C@gamma,H@gamma)
}
cor=np.corrcoef(r,rowvar=False)[np.triu_indices(Y.shape[1],1)]
print('np',np.__version__,X.shape,C.shape,H.shape,
      'train mean',Y.mean(),'positive',np.sum(Z>0),'ties',np.sum(Z==0),
      'corr min max',cor.min(),cor.max())
for name,(pc,pt) in models.items():
    score=np.max(abs(V-pc),axis=1)
    q=np.sort(score)[ceil((len(score)+1)*.9)-1]
    e=Z-pt; ok=abs(e)<=q
    # Choose largest predicted benefit, allow hold with score zero.
    d0=np.c_[np.zeros(len(Z)),Z]; p0=np.c_[np.zeros(len(Z)),pt]
    chosen=d0[np.arange(len(Z)),p0.argmax(1)]
    regret=d0.max(1)-chosen
    print(name,'SA',np.sum((pt>0)==(Z>0)), 'MAE',abs(e).mean(),
          'RMSE',np.sqrt((e*e).mean()),'bias',e.mean(),'q',q,
          'row',ok.sum(),'group',ok.all(1).sum(),
          'regret',regret.mean(),'gain',chosen.mean(),'case',pt[0])
    print('strata',[(np.sum((pt[i:i+35]>0)==(Z[i:i+35]>0)),
                     abs(e[i:i+35]).mean()) for i in (0,35)])
    print('TP',np.sum((pt>0)&(Z>0)),
          'FP',np.sum((pt>0)&(Z<=0)), 'pred positive',np.sum(pt>0))
print('held',rows[0],Z[0])

# Paired bootstrap within two fixed test scenarios; not a scenario-population CI.
rng=np.random.default_rng(9000)
idx=np.concatenate([rng.integers(0,35,(9999,35)),
                    rng.integers(35,70,(9999,35))],axis=1)
b=models['fgls'][1]
for ref in ['mean','ridge']:
    a=models[ref][1]
    for k,v in [
        ('SA',((b>0)==(Z>0)).astype(float)-((a>0)==(Z>0)).astype(float)),
        ('MAE',abs(Z-b)-abs(Z-a))
    ]:
        print(ref,k,v.mean(),np.quantile(v.mean(1)[idx].mean(1),[.025,.975]))
~~~

### 7.5 실제 산출된 결과

훈련 배열 (90,6,15), 보정 (50,3,15), 시험 (70,3,15). 시험 개선 대비 92/210, D=0 7/210, 비개선 118/210. 훈련 평균 D=-0.0002370584. 훈련 M1 잔차의 후보 위치 간 상관은 최소 -0.21063, 최대 0.92162(무차원). 양·음의 상관 모두 관측되었다. 모두 위 코드에서 산출한 수치다.

| 모델 | sign accuracy | MAE (무차원) | RMSE (무차원) | bias: 실제−예측 | 개선이라고 분류한 수 중 실제 비개선 |
|---|---:|---:|---:|---:|---:|
| M0 평균 | 118/210 = 56.19% | 0.00082969 | 0.00122046 | +0.00017006 | 0/0 (정의 불가) |
| M1 ridge | 166/210 = 79.05% | 0.00054753 | 0.00084838 | -0.00008660 | 31/110 |
| M2 FGLS | 173/210 = 82.38% | 0.00052593 | 0.00081808 | -0.00004571 | 26/107 |

M2의 참 개선 분류 수는 81/92, M1은 79/92, M0는 0/92. M2에서 개선 추천 중 실제 비개선 비율 26/107≈24.30%이며, 후보 행 수준의 경험 비율이다. 개선 부호 정확도가 높다는 사실만으로 개별 추천의 안전성을 주장할 수 없다. 특히 M0의 0/0을 오류 0%로 기록해서는 안 된다.

| 모델 | 명목 90% 반폭 q | 행 포함률 | 블록 전체 포함률 | 평균 regret (무차원) | 실제 선택 평균 개선 (무차원) |
|---|---:|---:|---:|---:|---:|
| M0 | 0.00452527 | 208/210 = 99.05% | 69/70 = 98.57% | 0.00071542 | 0 |
| M1 | 0.00309666 | 208/210 = 99.05% | 69/70 = 98.57% | 0.00002290 | 0.00069252 |
| M2 | 0.00302647 | 208/210 = 99.05% | 69/70 = 98.57% | 0.00001559 | 0.00069983 |

모든 모델이 90% 명목보다 높은 경험 포함률을 보였지만 구간이 넓어 약한 개선을 보류할 수 있다. 보정된 구간의 폭도 비교해야 한다. 이 구간은 새 질량·새 조합에 대한 이론적 90% 보장을 갖지 않는다. 행/블록 포함률이 같다는 수치가 세 모델이 같은 개별 행을 포함했음을 의미하지도 않는다.

| 시험 질량 kg | M0 SA, MAE | M1 SA, MAE | M2 SA, MAE |
|---|---|---|---|
| 0.11 (35블록, 105대비) | 58/105, 0.00093900 | 84/105, 0.00061014 | 88/105, 0.00056939 |
| 0.16 (35블록, 105대비) | 60/105, 0.00072039 | 82/105, 0.00048491 | 85/105, 0.00048247 |

두 질량에 대해 35블록씩 독립 재추출한 paired bootstrap 9,999회(시드 9000). 훈련·보정 모델 고정, 시험 시나리오 및 후보 집합 고정 조건이다.

| 비교 | 점 추정 | 95% percentile bootstrap 구간 |
|---|---:|---:|
| M2−M0 sign accuracy 차이 (%p) | +26.19 | [+17.62,+35.24] |
| M2−M0 MAE 차이 | -0.00030376 | [-0.00041283,-0.00019534] |
| M2−M1 sign accuracy 차이 (%p) | +3.33 | [+0.95,+5.71] |
| M2−M1 MAE 차이 | -0.00002160 | [-0.00004489,+0.0000000716] |

이 실험에서 FGLS와 ridge 모두 단순 평균 예측기보다 유용했다. FGLS의 MAE 개선이 ridge보다 확실하다는 결론은 유보해야 한다. 여러 지표와 비교를 탐색적으로 확인한 결과이고 다중비교 보정된 확증 시험은 아니다. bootstrap 수를 독립 실행 수로 세지 않는다. 이 조건부 구간은 새로운 공장 판·새 고장 유형·새 학습 표본의 불확실성을 포함하지 않는다.

### 7.6 완전히 미관측한 기준판 사례

시험 seed=2000, 질량 0.11 kg, 기준 정책 b=(0.10,0.06), J(b)=0.0012130252. 모든 시험 후보의 전체 조합은 훈련·보정에 없으며 기준판 실행도 미관측이다. 각 후보 결과는 같은 초기 상태·외력 경로로 계산했다.

| 후보 (k_D,k_X) | 실제 J(a) | 실제 D | M1 예측 D | M2 예측 D |
|---|---:|---:|---:|---:|
| (0.10,0.08) | 0.0012561467 | -0.0000431214 | -0.0000248217 | -0.0000280923 |
| (0.17,0.04) | 0.0031903516 | -0.0019773264 | -0.0009082646 | -0.0008636023 |
| (0.22,0.09) | 0.0048512306 | -0.0036382054 | -0.0017305599 | -0.0016401970 |

세 모델은 이 사례에서 개선 후보를 추천하지 않는다. M2는 악화 규모를 상당히 과소추정했다. 세 번째 후보의 M2 구간은 약 [-0.004667,0.001386]으로 0과 실제 악화량을 모두 포함한다. 이 사례에서 기준 유지가 최선이다. 단, 후보별 모든 시드에서 이 결론이 성립한다는 뜻은 아니다.

### 7.7 무엇이 이 방법을 반증하는가

아래는 이번 예제 및 프로젝트의 향후 사전 등록 권고이다. 근거는 §2–5의 인접 분야 연구이며 수치 한계는 운영자가 결정한다.

| 주장 | 필요한 시험 | 실패/보류 조건 |
|---|---|---|
| 기준판을 몰라도 개선 부호를 맞힌다 | strict joint 홀드아웃, M0와 실제 현재 정책 점수 비교 | 동일 계보가 시험/학습에 섞이거나, 개선폭의 사전 CI 하한이 승인선 이하 |
| 공분산 가중이 별도로 이득을 준다 | 같은 특징·학습량 ridge와 FGLS를 paired 비교 | 오차 및 선택 손실 차이에서 확정 개선 없음. 이번 M2−M1 MAE는 보류 |
| 불확실성을 보정했다 | 새 독립 그룹의 명목 포함률, 폭, 위험을 별도 보고 | 포함률 하락, 무의미하게 넓은 구간, 잘못된 개선 추천 위험 미충족 또는 심한 분포 이동 |
| 신규 조합 선택을 개선한다 | 비교 가능 후보들에 대해 full simulation, baseline 유지도 후보로 포함 | regret 또는 실제 선택 효과가 기준선보다 나쁘거나 제약 위반 |
| 실제 배포 모집단에 적용 가능 | 새 판/버전/고장층을 대표하는 별도 표본 | P_f 불명, 필수 고장층 독립 표본 부족, 의미 있는 예측 능력 상실 |
| 척도 자체가 유의미하다 | 독립 반복 양성 대조 및 무정보 음성 대조 | 양성 대조가 음성 대조와 구별되지 않음; 단순히 성능이 높은 척도만 선택하지 않음 |

이번 예제는 좋은 결과가 나온 하나의 인접 모형에서 계산을 한 것이고, 초기조건과 외력의 분포가 동일하며 몇 개 고정 질량만 사용한다. 실제 설비의 이상 상태, 결함의 장기 지속, 시뮬레이터 구조 오차, 정책의 경제·안전 계약을 증명하지 않는다. M2의 후보별 비개선 예측 오류는 여전히 남아 있으며 선택기 승격용 위험 승인선은 적용하지 않았다. 프로젝트 수준의 공통 합격 임계값 및 실제 외부 공장 데이터 비교: **not found**.

## 8. 지식베이스에 추가할 근거 단위

기존 E102의 실행 원장 및 그룹 키에 더해 다음 필드를 도입하자(본 보고서의 제안 스키마).

~~~yaml
claim_id: E102-adjacent-cartpole-demo
status: illustrative_fixed_scenario_test_only
estimand: single_realization_normalized_cost_reduction
decision_information: initial_observation_mass_controller_parameters
intercurrent_event_rule: penalize_remaining_steps_after_termination
deployment_population: fixed_masses_0.11_and_0.16_with_equal_weights
scenario_population_uncertainty: not_estimated
independent_sampling_unit: seed_initial_state_and_force_path_block
baseline_run_count_test: 70
candidate_run_count_test: 210
raw_run_count_test: 280
contrast_count_test: 210
scenario_count_test: 2
unseen_baseline_policy_tuple: true
unseen_candidate_policy_tuple: true
unseen_component_values: false
split_calibration_test_exchangeability: not_assumed
comparators: [training_mean, ridge, feasible_GLS]
sign_accuracy_fgls: 0.8238095238
sign_accuracy_ridge: 0.7904761905
sign_accuracy_mean: 0.5619047619
paired_fgls_minus_ridge_sa_ci95_pp: [0.95, 5.71]
paired_fgls_minus_ridge_mae_ci95: [-0.00004489, 0.0000000716]
prediction_interval_nominal: 0.90
prediction_interval_group_coverage: 69/70
positive_prediction_nonimprovement_count: 26/107
metric_positive_control: proposed_not_executed
real_plant_validation: not_found
rare_fault_population_weights: not_found
source_dynamics: https://github.com/Farama-Foundation/Gymnasium/blob/main/gymnasium/envs/classic_control/cartpole.py
~~~

실제 증거 원장은 기본 판정 계약, 기준판 생성 시간, simulator/ledger version, 새 팔 조합의 정의(조합 단위/레버 단위), 분석 시점 정보, 분포 이동 측정, 실행 실패의 취급, 지표 양성/음성 대조, 배포 가중치 출처, 정규화 및 보정의 fit 범위, CI가 조건부인 축, 모델과 정책의 독립 시험을 별도 기록한다. 과거 기준판에서 학습하는 것은 허용하되 같은 버전 신규 기준판의 확증 결과를 대체하지 않는다.

권고 구현 순서: (1) ICH식 판정 질문과 중도사건을 먼저 고정하고 기준판의 동시성 정의; (2) 경제학식 교차 블록 분할과 cold-start 종류별 시험 구축; (3) 단일세포식 평균·단일 레버·조합 및 양성 대조를 추가; (4) 예측·구간·선택 위험을 각각 채점; (5) 버전이 바뀌면 새로운 시나리오에서 재보정 후 독립 full simulation으로 승격. 최종 운영 계약은 현재 판정 계약과 연결한다.

## 9. 최종 권고표 — 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 변경 사항 | 전이 판정 | 근거 URL |
|---|---|---|
| E102-A01. 주장마다 모집단·정책·변수·중도사건·요약량을 고정하고, 미완료/자연 회복/실행 중단을 분모에서 임의 제거하지 않음 | 임상 estimand 원칙 전이. 제약 처리의 실제 선택은 프로젝트 판단 | FDA/ICH, 2021, https://www.fda.gov/regulatory-information/search-fda-guidance-documents/e9r1-statistical-principles-clinical-trials-addendum-estimands-and-sensitivity-analysis-clinical ; BMJ, 2024, https://www.bmj.com/content/384/bmj-2023-076316 |
| E102-A02. 오래된 기준판을 별도 버전으로 분리하고 동시 기준판을 확증에 사용 | 플랫폼 임상시험의 비동시 대조군 교훈. 공통 가산 추세 가정 필요 | Bofill Roig et al., 2022, https://doi.org/10.1186/s12874-022-01683-w ; 2023, https://doi.org/10.1186/s13063-023-07398-7 |
| E102-A03. 기준판 계보×팔×시나리오의 교차 차단, 교차 fold에서 혼합 셀 제외 | 경제학의 다중 군집 설계를 전이. DML의 인과추정 보장을 예측 문제에 자동 부여하지 않음 | Chiang et al., 2022, https://doi.org/10.1080/07350015.2021.1895815 ; https://docs.doubleml.org/stable/examples/R_double_ml_multiway_cluster.html |
| E102-A04. 신규 전체 조합, 신규 레버, 신규 환경을 다른 검증 태그로 분리하고 평균/단일레버 기준선 비교 | 단일세포의 신규 처치·조합 검증. 생물학 성능 수치 전용 불가 | Viñas Torné et al., 2025/2026, https://www.nature.com/articles/s41587-025-02777-8 ; Wei et al., 2026, https://www.nature.com/articles/s41592-025-02980-0 |
| E102-A05. 평가척도에 독립 반복 양성 대조와 무정보 음성 대조를 두고 실제 신호 해상도 점검 | 2026년의 보완 연구, 제품의 예측정보로 양성 대조 사용 금지 | Miller et al., 2026, https://www.nature.com/articles/s41587-026-03307-w ; https://pubmed.ncbi.nlm.nih.gov/42823510/ |
| E102-A06. 선택 regret·현 정책 유지·제약 위반·평가시간을 예측오차와 함께 기록 | 운영연구/제어의 결정 평가 원리 전이 | Mandi et al., 2024, https://doi.org/10.1613/JAIR.1.15320 ; Yuan et al., 2022, https://doi.org/10.1109/LRA.2022.3196132 |
| E102-A07. 반복 교란과 고정 시드로 별도 신규 블록 공개 시험을 만들고 그룹 포함률·폭을 함께 보고 | 제어 벤치마크 구조 전이; §7 신규 실행 예제, 실제 공장 검증 not found | https://github.com/learnsyslab/safe-control-gym ; https://github.com/Farama-Foundation/Gymnasium/blob/main/gymnasium/envs/classic_control/cartpole.py |
| E102-A08. 잘못된 개선 추천 위험과 구간 보정을 분리; 분포 이동은 별도 보정/보류 | CRC는 교환가능성 등 조건 필요, 순차 보정은 새 라벨 필요 | Angelopoulos et al., 2024, https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; Gibbs & Candès, 2024, https://www.jmlr.org/papers/v25/22-1218.html |
| E102-A09. 과대표집 빈도 대신 사전 정의한 배포층 가중치로 손실 집계, 안전층 별도 판정 | 모집단 요약량 및 제약 분리의 프로젝트 적용; 실제 고장 빈도 not found | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/e9r1-statistical-principles-clinical-trials-addendum-estimands-and-sensitivity-analysis-clinical ; https://doi.org/10.1109/LRA.2022.3196132 |
| E102-A10. 대리 평가기의 정책 순위 보존과 full-simulation 재확증 | 벤치마크 순위와 실제 성능 분리. 완전히 일치하는 기성 공개 strict split not found | Pfisterer et al., 2022, https://proceedings.mlr.press/v188/pfisterer22a.html ; Mandi et al., 2024, https://doi.org/10.1613/JAIR.1.15320 |
