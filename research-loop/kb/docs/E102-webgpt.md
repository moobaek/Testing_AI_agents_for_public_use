---
id: E102-webgpt
question_id: E102
domain: simulation-evaluation
source: webgpt
title: 같은 기준 시드를 공유한 효과 예측에서 평가 누출 막기
origin: platform_all/factory_automation_mvp_web/claude/math-third-batch-review-20261128.md — 다른 팔도 같은 기준 시드를 써서 새 시드 성능 미상
---
# E102 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# E102 연구보고서 — 기준판을 재사용한 정책 대비값으로 학습하는 대리모형의 독립 검증

조사일: 2026-11-28  
연구 범위: 확률적 이산사건 시뮬레이션, 정책 팔(arm)과 기준판(baseline run) 간 대비(contrast), 공통 난수(CRN), 그룹 외 일반화, 희귀 고장 유형의 과대표집, 예측오차 및 의사결정 검증.

## 0. 결론과 근거 판정

**권고: 기준판을 재사용해 학습 데이터를 늘리는 것은 허용하되, 대비 행을 독립 실행으로 세지 않는다. 최종 검증에서는 기준판 실행 ID와 그 파생 상태, 난수 시나리오, 신규 정책 조합을 함께 격리하고, 공분산을 보존한 통계량으로 평가한다.** 기준판 공유를 제거하는 것 자체가 목적은 아니다. 배포 시점에 실제로 사용할 정보와 동일한 정보로 예측해야 하며, 새 기준판에서 예측 가능한지와 새 정책 팔에서 예측 가능한지는 다른 질문이다.

| 판정 | 연구 결론 | 근거 |
|---|---|---|
| 확립: 수학적 항등식 | 공통 기준값을 차감한 대비값의 오차에는 공유된 기준값의 분산 및 팔 간 공분산이 포함된다. 행 단위 독립 가정은 일반적으로 성립하지 않는다. | Glasserman & Yao (1992), Management Science, https://doi.org/10.1287/mnsc.38.6.884 ; Dunnett (1955), JASA, https://doi.org/10.1080/01621459.1955.10501294 |
| 확립: 경험적·방법론적 결과 | 구조적 종속성을 무시한 무작위 분할은 신규 그룹에 대한 오차를 낙관적으로 추정할 수 있다. 쌍을 입력받는 모형은 구성요소 재사용 여부를 구별해야 한다. | Roberts et al. (2017), Ecography, https://doi.org/10.1111/ecog.02881 ; Park & Marcotte (2012), Nature Methods, https://pmc.ncbi.nlm.nih.gov/articles/PMC3531800/ |
| 일반 관행 및 권고 | 외부 그룹 검증, 내부 그룹 CV, 독립 보정 집합, 실행 원장과 난수 스트림 기록, 그룹 bootstrap 및 확률예측 점수 병기. | https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupKFold.html ; https://www.jmlr.org/papers/v11/cawley10a.html ; https://doi.org/10.1287/ijoc.2023.1273 ; https://doi.org/10.1198/016214506000001437 |
| 조건부·논쟁적 | CRN이 정책 차이의 정밀도를 높일 수 있으나 모든 대리모형의 절대 수준 예측을 개선하지는 않는다. 그룹 분할이 항상 더 적절하다는 주장도 배포 목표가 알려진 그룹 내 보간이라면 지나치다. | Chen, Ankenman & Nelson (2012), ACM TOMACS, https://doi.org/10.1145/2133390.2133391 ; https://doi.org/10.1111/ecog.02881 |
| 미확인 | TAKT/AMS와 동일한 공유 기준판 대비를 사용하고 기준판·시드·시나리오·팔 조합을 모두 독립적으로 봉인한 외부 공개 표준 데이터 및 합격선: **not found**. | 검색 및 대체 검증재료는 §5 참조 |

이 보고서는 방법의 채택 근거와 방법의 실제 성능 증거를 구분한다. 아래 공개 모형 기반 실행 예제에서는 공분산 인식 회귀가 평균 예측기보다 절대오차를 줄였지만, 부호 정확도 개선은 확정되지 않았고 목표 그룹 포함률도 달성하지 못했다. 따라서 대리모형은 우선 후보 평가의 보조 수단으로 검증하고, 확증적 채택 판정은 별도 독립 시뮬레이션으로 남겨야 한다.

### 0.1 조사 방식, 가정 및 한계

일반 채팅의 웹 검색으로 시뮬레이션 통계, 공통 대조군, stochastic kriging, 쌍 입력 예측, 블록 교차검증, 군집 추론, covariate shift, conformal prediction, 공개 테스트베드의 원문·저자 공개본·공식 문서를 조사했다. 주요 검색어는 common baseline contrasts, common random numbers stochastic kriging, pair-input prediction unseen entities, blocked cross validation, multiway clustering, hierarchical conformal prediction, SimOpt simulation optimization testbed, unseen policy combinations benchmark이다. Deep Research는 사용하지 않았다.

Dunnett 논문은 서지와 출판사 기록을 확인했으나 직접 원문 열람은 실패했다. Chen et al. (2012)는 저자 소속 기관의 논문 기록 및 초록을 확인했다. 해당 논문의 세부 수치 표는 확인되지 않아 인용하지 않았다. Roberts et al. 및 MacKinnon et al. 저자 공개본은 텍스트를 열람했으나 페이지 이미지 확인은 일부 실패했다. Park & Marcotte, Glasserman & Yao, SimOpt 저자본, Agarwal et al., Gneiting & Raftery는 원문 텍스트와 일부 페이지 이미지를 확인했다. 모든 관련 문헌을 체계적 문헌고찰 방식으로 전수 조사한 것은 아니다.

프로젝트 맥락은 첨부 내부 요약 00-PROJECT-BRIEF.md, 01-FACTORY-SIM-BRIEF.md, 02-COMMON-ENGINE-BRIEF.md에 근거한다. 내부 문서의 공개 URL 및 원시 실행 데이터: **not found**. 내부 잠정 측정치는 외부 검증 결과로 취급하지 않으며 수치 합격선을 전용하지 않는다. 실제 프로젝트의 실행 ID, 난수 스트림, 데이터 파일 및 배포 고장 빈도는 이번 연구에서 검증하지 않았다. 예제의 수치와 계약은 이 보고서에서 설정한 재현용 가정이며 문헌에서 측정된 성능 수치가 아니다.

## 1. (a) 배포 대상·관측 단위·추정량·결정 시점

### 1.1 대리모형이 예측해야 할 것

기준 정책 b, 후보 정책 a, 판 또는 시나리오 s, 난수 실현 r, 평가 시작 시점 t, 유한 평가 구간 H를 구별한다. 고장 유형 f와 강도, 운영 상태, 설비 및 경제 제약도 상황 변수에 포함할 수 있다. 비용 최소화 방향을 통일하기 위하여 다음을 **이 프로젝트에 대한 제안 정의**로 사용한다.

$$
D_{s,r,t}(b,a)=Y_{s,r,t}(b)-Y_{s,r,t}(a).
$$

Y는 t부터 t+H까지 동일 장부 정의로 계산한 비용(비용 단위/실행); D는 후보의 절감액(비용 단위/실행)이며 양수이면 후보가 유리하다. 처리량·정시율처럼 클수록 좋은 지표는 D=Y(a)-Y(b)로 정의한다. 정시율 차이는 비율 또는 퍼센트포인트이며 상대 변화율 %와 혼용하지 않는다. 비용의 단위가 원 또는 유로라면 D도 같은 화폐 단위이다. 전체 실행 비용과 일평균 비용을 혼용하지 않는다. 동일한 초기 상태와 외생 입력에 대한 paired contrast는 Glasserman & Yao의 차이 추정 문제와 대응한다: https://doi.org/10.1287/mnsc.38.6.884 .

예측 대상은 다음 세 가지를 구분한다.

$$
m(x,b,a)=E_R[D(b,a)\mid X_t=x],\qquad
p(x,b,a)=P_R(D(b,a)>\delta\mid X_t=x).
$$

- m: 새 외생 난수에서의 기대 절감액.
- p: 실질적 최소 절감액 δ(비용 단위/실행)를 초과할 확률; 0~1. δ=0인 경우 단순 개선 부호 확률.
- D: 구체적 미래 시드 실현에서 관측되는 확률 변수. 조건부 평균 m과 다르다.

이 구분은 확률적 모형에서 내재 시뮬레이션 잡음과 응답표면 불확실성을 분리하는 Ankenman, Nelson & Staum (2010), Operations Research 58(2), 371–382와 맞닿아 있다: https://doi.org/10.1287/opre.1090.0754 . 개별 실현의 sign accuracy와 충분히 반복한 평균 효과의 sign accuracy는 별도 추정 대상이다.

정책 추천은 수치 예측보다 더 좁은 계약을 요구한다. 예를 들어 제약 위반 여부를 V(a), 허용 OTIF 감소를 ε_OTIF라고 하면 다음은 본 연구의 제안 규칙이다.

$$
a^*(x)=\arg\max_{a\in\mathcal A_{\rm feasible}(x)}\widehat m(x,b,a).
$$

승격 전에 독립 재시뮬레이션으로 E[D]와 제약(법규, 미완료 작지, 품질, 정시율)을 판정한다. 비용 개선 확률과 모든 제약을 동시에 만족하는 확률은 다르므로 별도 원장에 기록한다. 후보 중 최댓값을 선택하는 과정 자체가 추정 잡음에 적응할 수 있다. Cawley & Talbot (2010), JMLR 11, 2079–2107의 모형 선택 편향 연구에 따라 선택과 최종 평가를 분리하는 설계이다: https://www.jmlr.org/papers/v11/cawley10a.html .

### 1.2 관측 단위와 독립 단위

| 층위 | 키 예시 | 의미 및 용도 |
|---|---|---|
| 배포 모집단 | board_family, state, fault_type, severity, decision_kind, horizon | 일반화하려는 범위. 사전 고정 |
| 시나리오 | scenario_id, generator_version, exogenous_profile_hash | 외생 수요, 지형, 고장 강도 등 |
| 난수 실현/상태 | rng_family_id, stream/substream, checkpoint_root_id | 같은 난수 경로 또는 공유 초기 상태를 찾는 키 |
| 실제 실행 | run_id, policy_hash, simulator_version | 비용·OTIF 등 원시 결과를 가진 유일 실행 |
| 기준판 | baseline_run_id | 동일 원시 비용값을 재사용하는 실행 |
| 대비 행 | contrast_id, baseline_run_id, candidate_run_id, decision_tick | 하나의 감독학습 레이블. 독립 표본 수가 아님 |
| 독립 블록 | dependency_group_id | 독립 생성된 난수·초기 상태 묶음; 묶음 내 모든 대비는 공동 관측 |
| 정책 조합 | canonical_arm_hash, component_ids, reference_policy_hash | 조합 전체 및 레버 구성요소의 홀드아웃 확인 |

표는 제안 스키마이다. 근거는 그룹 종속성에 따른 검증 설계 Roberts et al. https://doi.org/10.1111/ecog.02881, 쌍 구성요소 교차분할 Park & Marcotte https://pmc.ncbi.nlm.nih.gov/articles/PMC3531800/, 난수 스트림 분리를 지원하는 SimOpt Eckman et al. https://doi.org/10.1287/ijoc.2023.1273 이다.

독립 단위는 단순히 정수 seed 문자열이 아니다. 독립적인 난수 스트림과 외생 경로 및 초기 상태가 실제로 생성되었는지 확인해야 한다. 같은 난수 정수라도 완전히 분리된 스트림이면 다른 블록이 될 수 있고, 다른 정수여도 같은 저장 상태를 재사용하면 공동 블록으로 취급할 이유가 있다. 특히 체크포인트에서 갈라진 do/hold 브랜치, 동일 기준판을 참조한 모든 대비, 다른 이름으로 복제한 실행은 한 원천을 공유한다. **구체적 프로젝트 스트림의 독립성 확인: not found.** 시뮬레이터의 실제 난수 사용 기록이 필요하다. CRN의 조건과 동기화 문제 근거: https://doi.org/10.1287/mnsc.38.6.884 ; https://eckman.engr.tamu.edu/wp-content/uploads/sites/233/2022/01/SimOpt-software-paper.pdf .

### 1.3 결정 시점의 정보 경계

| 정보 | t 이전 정책 선택 모드 | 기준판 선실행 모드 |
|---|---|---|
| 판 구조, 현재 재고·설비 상태, t까지 관측한 센서, 공개 레버 값, 예정 수요 | 허용 | 허용 |
| 실제 미래 수요·고장, t 이후 센서, 후보 실행 비용 | 금지 | 금지(의도적으로 제공한 외생 예측치와 실현값 구별) |
| 기준판 전체 장부 Y(b) | 금지 | 실제 기준판을 먼저 실행하여 그 비용을 알 수 있는 배포 절차에 한해 허용 |
| 시드·기준판 ID, 체크포인트 ID | 감사·분할용; 원칙적으로 예측 변수 제외 | 동일 |
| 고장 주입기의 숨은 참원인·실제 남은 수명 | 온라인 센서로 추정한 값만 허용 | 동일 |

이 표는 배포 정책의 제안 정보 계약이다. 미래 레이블의 대리변수 및 그룹 고유 정보를 모델에 흘려 넣지 않는 원칙은 신규 그룹 예측에서 비인과적 대리변수가 낙관적 검증을 만드는 Roberts et al.의 문제 설정과 연결된다: https://doi.org/10.1111/ecog.02881 . 전처리·특징 선택·정규화·튜닝도 훈련 fold 내부에서 수행한다: https://www.jmlr.org/papers/v11/cawley10a.html .

기준판 선실행 모드와 무실행 모드는 동일 평가표에 섞지 않는다. 첫 모드에서 Y(b)를 실제 제공한다면 테스트에서 새 기준판을 한 번 실행한 후 후보를 예측하는 비용과 시간까지 기록한다. 둘째 모드에서는 기준판 장부를 입력에 사용하지 않는다. 두 모드의 오차와 실행 절감량을 분리해 보고한다.

## 2. (b) 공유 기준판과 공통 난수의 공분산

### 2.1 대비 공분산의 정확한 식

독립 블록 g 내부의 원시 실행 벡터를 Y_g=(Y_{g0},Y_{g1},...,Y_{gm})^T라 하고 0이 기준판, j가 후보 팔이라고 하자. 비용 절감 대비 D_{gj}=Y_{g0}-Y_{gj}이다.

$$
\begin{aligned}
\operatorname{Var}(D_j)&=\operatorname{Var}(Y_0)+\operatorname{Var}(Y_j)-2\operatorname{Cov}(Y_0,Y_j),\\
\operatorname{Cov}(D_j,D_k)&=\operatorname{Var}(Y_0)-\operatorname{Cov}(Y_0,Y_k)\\
&\quad-\operatorname{Cov}(Y_j,Y_0)+\operatorname{Cov}(Y_j,Y_k).
\end{aligned}
$$

모든 Y와 D의 단위가 비용/실행이면 분산·공분산의 단위는 (비용/실행)^2이다. 첫 식은 Glasserman & Yao (1992), Management Science 38(6), 884–908, p.884의 기본 식과 같다: https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf . 두 번째 식은 공분산의 쌍선형성에서 직접 유도한 항등식이며 CRN에서도 적용된다.

더 일반적으로 방향이 정해진 대비 행렬 L의 각 행에 기준 실행 위치 +1, 후보 실행 위치 -1을 쓰면

$$
D_g=L_gY_g,\qquad \Sigma_{D,g}=L_g\Sigma_{Y,g}L_g^T.
$$

이 표현은 서로 다른 기준판끼리 후보 실행을 공유한 경우도 처리한다. 원시 실행을 중복 저장하지 않고 대비 간선으로 연결해야 하는 이유이다. 고전적 공통 대조군 비교는 Dunnett, Charles W. (1955), Journal of the American Statistical Association 50(272), 1096–1121, https://doi.org/10.1080/01621459.1955.10501294 . 고전 Dunnett 검정의 독립 정규군·공통분산 조건을 CRN 자료에 그대로 적용한다는 뜻은 아니다.

특수 사례로 원시 실행들이 독립이고 모두 분산 σ²라면 Var(D_j)=2σ², Cov(D_j,D_k)=σ², 따라서 j≠k에 대해 Corr(D_j,D_k)=1/2이다. 이것은 위 식의 대입 결과이지 TAKT 측정치가 아니다. CRN에서 팔의 공분산이 달라지면 대비 상관은 양수·음수·0 모두 가능하다. 공통 시드가 항상 분산을 줄인다는 가정은 채택하지 않는다.

또한 한 기준판에서 D_j-D_k=Y_k-Y_j이므로 기준판이 소거된다. 모든 쌍 대비를 만들어도 새 원시 실행이 생기지 않는다. 선형 종속 대비를 모두 사용하면 Σ_D가 특이할 수 있다. 원시 실행 모델을 적합한 뒤 차이를 계산하거나, 독립 대비 기저, 일반화 역행렬 등을 사용한다. 이 문단은 행렬 항등식에 따른 수학적 귀결이다.

### 2.2 유효 표본수와 행 분할 누출의 정량적 예

동일 크기 m의 독립 그룹 G개, 공통 대비 분산 σ_D², 그룹 내 동일 상관 ρ라는 단순 가정에서 전체 평균의 분산은

$$
\operatorname{Var}(\bar D)=\frac{\sigma_D^2}{Gm}[1+(m-1)\rho],\qquad
n_{\rm eff}=\frac{Gm}{1+(m-1)\rho}.
$$

이는 공분산 합을 직접 계산한 식이며 모든 불균형 군집에 적용되는 보편적 n_eff 식은 아니다. G=10, m=10, ρ=0.5를 넣으면 100개 대비 행의 평균 분산은 행 독립 가정의 5.5배, 표준오차는 √5.5≈2.345배, n_eff≈18.18이다. 이 예제의 수치는 가정에서 유도한 것이다. 군집 수와 크기·영향도의 중요성에 대한 근거: MacKinnon, Nielsen & Webb (2023), Journal of Econometrics 232(2), 272–299, https://doi.org/10.1016/j.jeconom.2022.04.001 .

행을 각각 독립적으로 훈련 집합에 확률 q로 배정한다고 하자. 어떤 행이 테스트에 있는 조건에서, 같은 기준판에 속한 m-1개의 다른 행 중 적어도 하나가 훈련에 들어갈 확률은

$$
P(\text{공유 기준판의 학습 노출}\mid \text{test row})=1-(1-q)^{m-1}.
$$

예시 q=0.8, m=6이면 99.968%이다(이 보고서의 계산). 이는 실제 정확도나 데이터 누출의 실측 비율이 아니라 무작위 행 배정의 노출 가능성이다. 같은 기준판에 기반한 새로운 대비를 예측하는 조건부 배포 목적이라면 노출 자체가 항상 금지되는 것은 아니다. 하지만 신규 기준판 검증에는 부적합하다. 실제 쌍 입력 연구의 사례는 §4 참고: https://pmc.ncbi.nlm.nih.gov/articles/PMC3531800/ .

### 2.3 회귀, 혼합모형, stochastic kriging

**권고 모델 1 — 원시 실행 응답표면.** Y(b), Y(a)를 같은 함수 f(x,arm)에서 예측해 차감한다. 다음은 본 연구가 제안하는 선형/비선형 회귀 기본식이다.

$$
Y_{ga}=f_\theta(x_g,a)+u_g+v_g(a)+\epsilon_{ga},
\qquad
\widehat D_{ga}=f_\theta(x_g,b)-f_\theta(x_g,a).
$$

u_g는 공통 블록 효과, v_g(a)는 팔과 블록의 상호작용, ε는 잔차이다. u_g가 단순 가산이고 양 팔에 공통이면 대비에서 소거되지만 v_g(a)는 남는다. 신규 그룹 예측 시 해당 그룹의 랜덤효과를 테스트 레이블에서 추정하여 끌어오지 않고 적분하거나 평균 0 등 학습한 모집단 모형으로 처리한다. 출력 분산은 차이를 취한 공분산 공식으로 계산한다. 응답표면 및 내재/외재 불확실성 근거: https://doi.org/10.1287/opre.1090.0754 .

**권고 모델 2 — 대비 직접 예측 + 그룹 공분산.** 각 그룹의 벡터 D_g와 설계 행렬 X_g를 사용해 일반화 최소제곱(GLS) 목적함수를 최소화한다.

$$
\widehat\beta=\arg\min_\beta\sum_g(D_g-X_g\beta)^T\widehat\Sigma_{D,g}^{-1}(D_g-X_g\beta).
$$

비용 대비 D, 설계 특징 X, 계수 β, 추정 공분산 Σ_D의 차원을 기록한다. 정규화 후 변수 단위는 무차원, 계수는 비용 단위일 수 있다. 공분산은 반드시 훈련 블록에서만 추정하고 반복 수가 작으면 대각 성분 쪽으로 수축시키거나 단순 블록 모형을 사용한다. 예측 손실의 실제 우위는 신규 블록에서 비교한다. 이 식은 GLS의 적용 제안이다. CRN과 응답표면의 관계: https://doi.org/10.1145/2133390.2133391 ; 일반화된 그룹 추론: https://doi.org/10.1198/jbes.2010.07136 .

**권고 모델 3 — 확률적 kriging / GP.** Ankenman, Nelson & Staum (2010)의 stochastic kriging은 시뮬레이터의 반복 잡음과 응답표면 추정오차를 별개로 다룬다. 여기서 제안하는 대비 GP의 학습 관측 공분산은

$$
K_{\rm obs}=L(K_{\rm signal}+K_{\rm noise})L^T.
$$

신호 공분산 K_signal과 CRN에 의한 잡음 공분산 K_noise를 원시 실행 단위로 정의한다. 완전히 새로운 시드의 잠재 기대효과를 예측할 때에는 신규 시드 실현 잡음의 교차 공분산을 훈련 시드와 연결하지 않는다. 개별 새 실행 D 예측에는 미래 실현 잡음도 포함한다. 동일 시드에 조건부인 예측과 시드 평균 응답표면 예측을 혼동하지 않는다. https://doi.org/10.1287/opre.1090.0754 ; Pearce, Poloczek & Branke (2022), Operations Research 70(6), 3457–3472, https://doi.org/10.1287/opre.2021.2208 .

**조건부 증거:** Chen, Xi, Bruce E. Ankenman, Barry L. Nelson (2012), ACM Transactions on Modeling and Computer Simulation 22(2), Article 7, 1–20은 분석한 stochastic kriging 모형에서 CRN이 응답표면 예측을 악화시킬 수 있지만 기울기 계수 및 gradient 추정에는 유리하다고 보고했다. 절대 비용 예측과 정책 간 차이 예측은 같은 최적 설계를 보장하지 않는다. 저자 소속 기관의 초록: https://research.lancaster-university.uk/en/publications/the-effects-of-common-random-numbers-on-stochastic-kriging-metamo/ ; DOI https://doi.org/10.1145/2133390.2133391 . 해당 연구의 모든 실험별 RMSE 수치 범위: **not found** (원문 수치표 미확인). TAKT에서 동일 효과를 보장하는 근거도 **not found**.

### 2.4 대비 추정의 불확실성: 반복, 군집, 다중 비교

고정 시나리오 및 팔에서 독립적인 G개 시드 블록의 차이가 D_g이면 다음 paired mean과 표준오차를 사용한다.

$$
\bar D=G^{-1}\sum_g D_g,\quad
s_D^2=(G-1)^{-1}\sum_g(D_g-\bar D)^2,\quad
SE(\bar D)=s_D/\sqrt G.
$$

정규 독립 차이 가정에서 95% 양측 t 구간은 bar D ± t_(G-1,0.975) SE이다. 비정규·희소 그룹에서는 이 근사에 의존하지 말고 분포와 그룹 영향도를 확인한다. 여러 팔에서 동시에 공유 기준판을 사용할 경우 D_g 전체 벡터를 유지한다. 공통 대조군의 동시 비교는 Dunnett의 원리(고전 가정 한정)를 참고하고, 현재 자료에서 CRN과 이분산을 허용하려면 공분산을 추정한 동시 대비 또는 그룹별 max-statistic 재표집 등을 사용한다. 출처: https://doi.org/10.1287/mnsc.38.6.884 ; https://doi.org/10.1080/01621459.1955.10501294 ; https://doi.org/10.1016/j.jeconom.2022.04.001 .

회귀 잔차 e_g가 묶음 내에서 임의로 상관될 수 있다면 OLS의 단일 군집 sandwich 기본형(CR0)은

$$
\widehat V(\widehat\beta)=(X^TX)^{-1}
\left[\sum_g X_g^Te_ge_g^TX_g\right](X^TX)^{-1}.
$$

X는 전체 회귀 설계행렬, e_g는 그룹 g 잔차 벡터, V는 계수 공분산 행렬. 위 식은 유한표본 보정을 생략했다. 시나리오와 시드가 교차하여 독립되지 않으면 Cameron, Gelbach & Miller (2011), Journal of Business & Economic Statistics 29(2), 238–249의 다중 군집 inclusion-exclusion 원리를 검토한다.

$$
\widehat V_{s,r}=\widehat V_s+\widehat V_r-\widehat V_{s\cap r}.
$$

각 V는 동일 회귀에 대한 해당 수준의 군집 sandwich이다. 팔 자체가 무작위 모집단에서 표집되었거나 팔별 공유 오차가 있다면 arm 축도 검토한다. 팔이 고정된 설계값이라는 이유만으로 무작위 팔 군집 추론을 적용할 필요는 없다. 그룹이 적거나 불균형하면 이 추론의 근사가 나빠질 수 있다. 출처: https://doi.org/10.1198/jbes.2010.07136 ; https://www.nber.org/papers/t0327 ; https://doi.org/10.1016/j.jeconom.2022.04.001 .

실무 평가 손실의 CI는 같은 시험 그룹에 대한 두 모델 손실 차이를 계산한 후 전체 그룹을 재표집한다. 고정 시나리오별 목표라면 시나리오 내에서 시드 블록을 재표집하고 시나리오 가중치는 고정한다. 새로운 시나리오 모집단까지 추론하려면 독립적으로 표집한 시나리오를 상위 재표집 단위에 포함한다(시드가 여러 시나리오에서 공유되면 중첩 방식은 부적절할 수 있어 교차구조를 유지). 시드별 개별 팔 행을 흩어 재표집하는 방식은 사용하지 않는다. 모델을 고정한 테스트 오차의 CI와 전체 학습 절차의 변동성을 포함하는 CI를 구별한다. 층화 bootstrap의 예: Agarwal et al. (2021), NeurIPS 34, https://proceedings.neurips.cc/paper_files/paper/2021/file/f514cec81cb148559cf475e7426eed5e-Paper.pdf . 소수 군집 추론 한계: https://doi.org/10.1016/j.jeconom.2022.04.001 .

## 3. (b 계속) 학습·보정·시험 분할과 희귀 유형

### 3.1 목표별 홀드아웃 표

| 검증 이름 | 시드/기준 실행 | 시나리오 | 팔 조합 | 무엇을 검증하는가 |
|---|---|---|---|---|
| Row split (진단용) | 공유 허용 | 공유 허용 | 공유 허용 | 기존 데이터 근처 적합도; 신규 기준판 성능 아님 |
| Baseline/seed holdout | 전부 미관측 | 알려진 판 허용 | 알려진 정책 허용 | 고정 정책·판에서 새 난수/초기 상태 |
| Scenario holdout | 시험 시드 독립 | 판 또는 시나리오 가족 미관측 | 알려진 팔 허용 | 새 운영 조건 |
| Arm-combination holdout | 시험 기준 실행 독립 | 알려진 판 허용 | 정확한 정책 조합 전체 미관측 | 새 레버 조합, 단일 레버 값은 관측 가능 |
| Cold-start arm/component | 독립 | 목적에 따라 고정/신규 | 새로운 팔 구성요소까지 미관측 | 미관측 구성요소 외삽 |
| Strict joint holdout | 기준 실행·루트·시드 독립 | 새 시나리오 | 기준 정책과 후보 조합 모두 미관측 | 가장 어려운 동시 일반화 |

위 표는 프로젝트 권고이다. 분할 방식의 근거는 Roberts et al.의 구조별 blocking과 외삽 구분: https://doi.org/10.1111/ecog.02881 ; Park & Marcotte의 C1/C2/C3 구성요소 중복 구분: https://pmc.ncbi.nlm.nih.gov/articles/PMC3531800/ . 기준 실행의 미관측과 기준 정책 조합의 미관측은 별도 조건이다. 같은 기준 정책을 새로운 시드로 실행한 경우는 신규 기준 실행이지 신규 기준 정책은 아니다.

### 3.2 구현 규칙

1. 원시 실행과 대비 간선을 분리해 저장한다. 기준판·후보판이 같은 실제 실행이면 동일 노드를 사용한다.
2. 공유 실행 노드, 공유 체크포인트 root, 동일 난수 경로 등 금지된 의존 연결에 따라 대비 그래프의 연결 성분을 계산한다. 이 성분을 원자적 분할 블록으로 사용한다. 시나리오나 팔 전체를 그룹화해야 하는 시험이라면 그 축의 키도 함께 제약한다.
3. 모든 조합이 연결되어 하나의 거대 성분만 남으면 임의로 끊지 않는다. 신규 기준판과 정책을 독립 블록으로 생성하거나 기존 자료에서 교차 셀을 보류·제외하고 제외 수를 기록한다.
4. 개발·훈련, 튜닝, 확률·구간 보정, 최종 시험을 분리한다. 튜닝은 내부 그룹 분할로 한다. 마지막 시험의 레이블은 최종 평가 이전에 보지 않는다.
5. GroupKFold는 한 그룹 축의 중복 방지를 지원하지만 시드·시나리오·팔 각각의 비중복을 자동으로 보장하지 않는다. (시드, 시나리오, 팔)의 복합 튜플만 그룹으로 삼으면 한 축이 훈련과 시험에 동시에 나타날 수 있다.
6. 완전 교차 설계에서는 축별 train/test 집합을 선결정하고 교집합 셀을 만든다. 예: 훈련 S_tr×R_tr×A_tr, 시험 S_te×R_te×A_te. 두 집합 사이에 걸친 혼합 셀은 목표에 맞는 별도 평가 외에는 사용하지 않는다. 기준 정책 집합에도 같은 검사 적용.
7. 훈련과 보정으로 만든 모든 파생 데이터·정규화·통계량은 계보를 보존한다. 시험 기준판 전체 비용을 입력으로 제공하는 모드라도 그 값은 독립적으로 생성한 후 결정 계약에 맞게만 사용한다.

이 알고리즘은 문헌을 프로젝트에 적용한 제안이다. 직접적 API 근거: https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupKFold.html . 구조 분할 및 목표 외삽의 근거: https://doi.org/10.1111/ecog.02881 . 평가 선택 편향: https://www.jmlr.org/papers/v11/cawley10a.html . 쌍 구성요소 분리: https://www.marcottelab.org/paper-pdfs/NatureMethods_FlawedPPICrossValidation_2012.pdf .

필수 검사: raw run ID, baseline run ID, candidate run ID, RNG family, checkpoint root, scenario family, canonical policy hash 각각의 split 교집합을 출력한다. Strict joint 조건의 금지된 교집합은 공집합이어야 한다. hash collision보다 의미론적으로 동일한 설정을 다르게 직렬화하는 문제에 주의하여 동일 팔을 canonicalize한다. 이 검사는 프로젝트 제안이며 실제 현재 원장에 대한 검사 결과: **not found**.

### 3.3 희귀 고장 과대표집과 배포 가중치

배포 모집단의 고장/운영 상태 층 h의 비중을 π_h, 시험 표본 비중을 q_h로 정의한다. Σπ_h=Σq_h=1. h는 단순 고장 개수 기준인지, 고장 발생 시점별 결정 기회 기준인지, 설비시간 기준인지 사전 선언한다. 본 연구는 후보 대비가 아니라 **정책 선택 기회**를 기본 배포 모집단으로 가정한다.

$$
R_{\rm deploy}=\sum_h\pi_h E[\ell\mid h],\qquad
\widehat R_{\rm deploy}=\sum_h\pi_h\frac{1}{G_h}
\sum_{g=1}^{G_h}\bar\ell_{hg}.
$$

G_h는 층 h에 속하는 독립 블록 수, barℓ_hg는 블록 내 사전 정의된 후보 또는 결정 기회의 평균 손실이다. 시험 표본의 행 단위 확률이 실제 표집 단위와 일치한다면 중요도 비중 w_h=π_h/q_h를 사용할 수 있다. 일반적인 가중 평균은 Σ_i w_i ℓ_i / Σ_i w_i이다. 그룹별 후보 수가 다르면 의도하지 않은 팔 수 비례 가중을 피하기 위해 블록 내부의 가중치와 블록 간 가중치를 구분한다. 학습 과대표집과 시험 분포 교정은 별개이다. 근거: Sugiyama, Krauledat & Müller (2007), JMLR 8, 985–1005, https://www.jmlr.org/papers/v8/sugiyama07a.html (covariate shift에서 조건부 출력분포 불변 및 지원집합 겹침 조건).

예시(가정): 정상/일반 고장/희귀 고장의 실제 결정기회 비율이 0.80/0.15/0.05이고 시험에서 각 층을 1/3씩 뽑으면 중요도 가중은 2.40/0.45/0.15이다. 이는 실측 고장 빈도가 아니다. 층별 손실과 macro 평균, 배포 가중 평균, 안전 중요 희귀층 손실을 함께 표시한다. 배포 층 비중이 알려지지 않은 경우 가중 평균 성능: **not found**. 균형 스트레스 시험 결과를 실배포 평균이라고 발표하지 않는다. 실제 배포에서 새로운 고장 메커니즘이 생겨 P(D|x) 자체가 변하면 단순 중요도 가중만으로 교정할 수 없다(위 covariate shift 가정의 한계).

## 4. (c) 문헌의 정량적 수치와 전이 한계

| 출처 | 보고된 수치/분모 | 조건 및 해석 | TAKT 전이 |
|---|---|---|---|
| Yungki Park & Edward M. Marcotte (2012), Nature Methods 9, 1134–1136 | 전형적 pair-input CV의 시험 쌍에서 C1(양 구성요소 학습 관측)이 99% 초과. 인간 단백질 쌍 전체 공간은 C1 19.2%, C2 49.2%, C3 31.6%; 21,946 단백질 코딩 유전자에서 가능한 쌍 240,802,485개를 고려 | 효모·인간 단백질 상호작용, 논문의 Fig.1 및 보충 자료. C1/2/3은 2/1/0개 구성요소 공유 | 중복에 따른 평가 모집단 불일치의 강한 유사 사례. 이 수치는 프로젝트 공유 기준판 비율이나 모델 정확도가 아니다. https://www.marcottelab.org/paper-pdfs/NatureMethods_FlawedPPICrossValidation_2012.pdf |
| Roberts et al. (2017), Ecography 40, 913–929, Box 1 | 50×50 격자, 100개 반복 경관; 블록 10×10, 20×20, 25×50 셀; 버퍼 5, 8, 10 셀 | 공간 구조 모의실험에서 무작위 CV와 차단 CV의 RMSE를 독립 경관 기반 기준과 대조 | 블록 크기를 실제 의존 범위와 예측 목표로 정해야 한다. 이 숫자를 시드 개수로 바꾸면 안 된다. https://www.biom.uni-freiburg.de/mitarbeiter/dormann/roberts-et-al-2017-ecography.pdf/at_download/file |
| Rishabh Agarwal, Max Schwarzer, Pablo S. Castro, Aaron C. Courville, Marc G. Bellemare (2021), NeurIPS 34 | 당시 deep RL의 3–10 runs/task 관행. Atari 100k 26게임, 알고리즘당 게임별 100 독립 훈련 실행(각 실행 성적은 훈련 후 100 평가 에피소드 평균), 3–100 runs로 재표집. 중앙값 기반 비교에서 50–100 runs에도 상당한 불확실성 논의. SPR 인위적 25% 향상에는 25 runs, 10% 향상에는 100 runs에서 논문이 방어 가능한 개선을 보고(해당 실험 조건) | Fig.2–4, task별 실행과 평가 에피소드 구별. 점수는 정규화된 RL 성적. | 3–10 또는 100을 프로젝트 필수 반복수로 전용하지 않는다. 그룹 단위 반복 및 CI 필요성만 전이. https://proceedings.neurips.cc/paper_files/paper/2021/file/f514cec81cb148559cf475e7426eed5e-Paper.pdf |
| MacKinnon, Nielsen & Webb (2023), Journal of Econometrics | WCR bootstrap 반복 B≥9,999 권고 | 회귀 군집 강건 추론에 대한 실무 지침. B는 재표집 반복 수이며 독립 데이터 수가 아님 | 작은 그룹 수를 bootstrap 횟수로 보충할 수 없음. 군집 수·크기·영향도를 함께 보고. https://doi.org/10.1016/j.jeconom.2022.04.001 ; https://pure.au.dk/ws/portalfiles/portal/391370322/1-s2.0-S0304407622000781-main.pdf |
| SimOpt (s,S) 공식 모형 문서 | 평균 수요 μ=100 단위/일, 평균 리드타임 θ=6일, 보유비 h=1 비용/(단위·일), 고정 주문비 f=36 비용/주문, 가변비 c=2 비용/단위. s~Uniform(700,1000), S~Uniform(1500,2000); 미충족 수요 비율 한도 10% | 단일 재고 시스템, 지수 수요·Poisson 리드타임, backlogging, 비용/일 및 수요 분율 | 조합·시드 공유 검증용 공개 모형, 자동차 물류의 물리적 정확도나 실제 비용 수준의 증거는 아님. https://simopt.readthedocs.io/en/development/models/sscont.html |

CRN에서 모든 대리모형이 달성하는 부호 정확도 범위, 시험 대비 수 대비 실제 독립 기준판 수의 산업 표준 비율, 90% 예측구간의 권장 허용오차, TAKT 희귀 고장별 배포 빈도: **not found**. 보편적 정확도 기준(예: 80% 이상이면 배포 가능하다는 근거): **not found**. 이런 값들은 용도별 비용·안전 위험과 사전 정의한 판정 계약으로 정해야 한다.

### 4.1 반복수 산정의 제안

고정 시나리오의 paired difference 표준편차 추정치 s_D와 검출하고 싶은 실질 차이 d_min, 유의수준 α, 목표 검정력 1-β에 대해 독립 정규 차이의 대표본 근사:

$$
G\approx\left[(z_{1-\alpha/2}+z_{1-\beta})s_D/d_{\min}\right]^2.
$$

z는 표준정규 분위수. s_D와 d_min은 동일한 비용 단위/실행. 양측 검정, 독립 블록, 고정 효과 크기 조건의 계획 근사이며 소표본 t, 다중 팔 선택, 불균형 군집, 희귀 고장에서는 실제 시뮬레이션 기반 검정력 계산으로 보완한다. 위 식은 정규 평균 검정의 대수적 도출이다. 예: α=0.05, power=0.8, s_D=2 d_min이라는 가정이면 G≈31.4로 올림 32 독립 블록이다. 이 값은 프로젝트 권장 고정 시드 수가 아니다. 실제 s_D, d_min 및 독립 블록 수가 확인되지 않아 프로젝트 필요 표본 수는 **not found**. 군집이 작을 때의 경고: https://doi.org/10.1016/j.jeconom.2022.04.001 ; 실험 반복 변동성의 예: https://proceedings.neurips.cc/paper_files/paper/2021/file/f514cec81cb148559cf475e7426eed5e-Paper.pdf .

## 5. (d) 공개 검증 재료와 명시적 벤치마크 분할

### 5.1 기존 공개 재료의 조사 결과

| 자료·출처 | 접근 조건 | 실제 제공 범위 | 본 연구 요구와의 차이 |
|---|---|---|---|
| David J. Eckman, Shane G. Henderson, Sara Shashaani (2023), INFORMS Journal on Computing 35(2), 495–508, SimOpt: https://doi.org/10.1287/ijoc.2023.1273 | 논문 저자 공개본 https://eckman.engr.tamu.edu/wp-content/uploads/sites/233/2022/01/SimOpt-software-paper.pdf ; 연구 재현 스냅샷 https://github.com/INFORMSJoC/2022.0011 (MIT); Zenodo https://doi.org/10.5281/zenodo.7468744 ; 개발판 https://github.com/simopt-admin/simopt | 공개 확률 모형/최적화 솔버, 난수 스트림 관리, CRN, 실험 및 데이터 farming | 본 질문의 신규 기준판+신규 팔 조합용 고정 surrogate split: not found. 독립 split을 생성할 수 있음 |
| SimOpt (s,S) inventory https://simopt.readthedocs.io/en/development/models/sscont.html | 공개 문서 및 위 코드 저장소 | 두 정책 변수, 비용 및 수요 충족 제약을 가진 명시적 모델 | 실제 공장/차량/설비 고장 미포함. 아래 보고서에서 신규 manifest와 재생성 코드 제공 |
| Roberts et al. 데이터·코드 https://doi.org/10.5061/dryad.737gk | 공개 Dryad 다운로드, 10.63 MB ZIP. 개별 자료의 재배포 허가 조건은 이번 열람에서 명시 확인되지 않아 not found | 논문 Boxes 1–4 실험 R 코드·데이터 | 공간·계층 종속 검증 자료; 정책 팔 대비 benchmark 아님 |
| Park & Marcotte 2012 https://pmc.ncbi.nlm.nih.gov/articles/PMC3531800/ ; https://www.marcottelab.org/paper-pdfs/NatureMethods_FlawedPPICrossValidation_2012.pdf | 공개 원문/저자 PDF; 원문 저작권과 원천 단백질 DB별 재배포 조건 별도; 전체 benchmark 데이터 라이선스 not found | 쌍 구성요소 미관측 C3 개념 및 실험 | 기준 비용을 공유하는 시뮬레이션 팔과 동일한 회귀 문제 아님 |
| Agarwal et al. 2021 https://agarwl.github.io/rliable/ ; https://github.com/google-research/rliable | 공개 코드 저장소. 이번 조사에서 데이터별 이용조건 전체는 not found | 반복 실험 점수의 층화 bootstrap 및 aggregate 성능 평가 | 동일 baseline 대비 간선 데이터 및 양 끝 신규 분할을 직접 제공하지 않음 |
| MacKinnon et al. 2023 재현 코드/데이터 https://qed.econ.queensu.ca/pub/faculty/mackinnon/guide/ | 공개 다운로드 링크; 데이터별 라이선스 not found. 논문은 CC BY-NC-ND 4.0 (https://creativecommons.org/licenses/by-nc-nd/4.0/) | 군집 추론을 검증하는 프로그램과 자료 | 정책 예측 외삽 분할 아님 |
| HPOBench https://github.com/automl/HPOBench | 공개 Apache-2.0 코드; 개별 벤치마크 데이터 이용조건 별도, 이번 조사에서 전체 확인 not found | 하이퍼파라미터 최적화 테스트베드 | 시뮬레이션 기준판 공유 대비의 고정 분할 증거 not found |

**엄격한 요구에 대한 답:** 기존 연구자가 공개하고, 기준판 원시 실행·정책 조합·시드·시나리오가 훈련 및 시험에서 모두 미관측이며, 동일 기준판을 공유하는 대비값과 실제 물류/공장 레이블을 포함하는 사전 지정된 benchmark split은 이번 검색에서 **not found**. 아래는 그 부재를 숨기지 않고 공개 재고모형을 바탕으로 새로 만든 독립 재생성 벤치마크이다. 공개 논문 결과라고 주장하지 않는다.

### 5.2 E102 재현 벤치마크: 공개 (s,S) 모델의 독립 구현

SimOpt 공식 (s,S) 모델의 규칙을 독립적으로 구현하되, 본 보고서에서 평가 구간, 초기 조건, 난수 생성기, 리드타임 발생 방식과 분할을 고정하였다. 원래 SimOpt 패키지의 정확한 bit-for-bit 재현이 아니다. 문서의 비용·수요·주문 원리를 차용한 교육적 실험이다. 공개 모형 설명 URL: https://simopt.readthedocs.io/en/development/models/sscont.html ; MIT 연구 스냅샷 https://github.com/INFORMSJoC/2022.0011 .

일별 D_t~Exponential(μ), L_t~Poisson(6)를 생성한다. 이 보고서의 독립 난수 실현마다 길이 200일 배열을 만들고 모든 팔에 공유한다. 주문일의 리드타임 L_t를 참조하여 t+L_t+1일 아침에 입고시킨다. 재고 I_t는 음수이면 backlog이며, 당일 수요 이전 가용 양을 A_t라 하면 미충족 수요량 U_t=D_t-min(max(A_t,0),D_t)이다. 입고 후 수요를 차감하고, 미입고 주문량 P_t와 합하여 inventory position IP_t=I_t+P_t를 얻는다. 주문량 Q_t=(S-IP_t)1(IP_t<s).

$$
Y(a)=\frac1T\sum_{t=0}^{T-1}[h\max(I_t,0)+f\,1(Q_t>0)+cQ_t],
\quad
F(a)=\frac{\sum_t U_t}{\sum_t D_t}.
$$

T=200일(본 연구 설정), I_0의 시작 재고=1,000단위, 초기 미입고 주문 없음. h=1, f=36, c=2는 공개 모형 설정. Y는 비용/일, F는 수요량 기준 무차원 비율. 이 예제는 장부 종료 시 backlog의 별도 비용을 부과하지 않는 모형이며 실제 자동차 지각 원장과 동일하지 않다. 미충족 비율 0.10 제약은 별도 측정한다. 비용 부호를 평가하되 제약을 통과한 정책이라고 자동 판정하지 않는다.

분할은 이 보고서가 정한 고정 manifest이다. s,S는 재고 단위. 각 기준 실행을 그 그룹의 모든 후보 대비가 공유한다.

| 분할 | μ (단위/일) | 시드 범위/시나리오당 블록 | 기준 정책 조합 (s,S) | 후보 조합 (s,S) | 총 기준 실행 / 대비 행 |
|---|---|---|---|---|---|
| Train | 80, 100, 120 | 0–59, 각 20 | (800,1600), (900,1800), 교대로 | (700,1500), (700,2000), (800,1500), (900,2000), (1000,1600), (1000,1800) | 60 / 360 |
| Calibration | 90, 110 | 1000–1039, 각 20 | (800,1800) | (700,1600), (900,1500), (1000,2000) | 40 / 120 |
| Test | 95, 115 | 2000–2059, 각 30 | (900,1600) | (700,1800), (800,2000), (1000,1500) | 60 / 180 |

모든 split에서 기준 및 후보의 정확한 전체 조합 집합은 상호 배타적이다. 각 레버의 개별 값은 중복될 수 있어 신규 구성요소 외삽 시험은 아니다. μ의 정확한 값 역시 분리하지만 학습 범위 [80,120] 내에 있으므로 극단적 시나리오 외삽이 아니다. 총 160 기준 실행, 660 대비 행, 820 원시 실행을 생성하며 모든 행에서 독립성이 있는 것은 아니다. 시드는 서로 다른 NumPy PCG64 초기값을 사용하고, 각 블록 내 공통 난수를 유지한다. seed 목록과 모델이 공개되어 있어 향후 이 시험으로 반복 튜닝한 모델에는 새 미공개 holdout을 만들어야 한다. 이 수치는 manifest 및 아래 코드에서 직접 산출한 연구 설계 값이다.

## 6. (e) 지표와 보정 방법

### 6.1 부호, 크기, 확률, 의사결정

시험 행 i의 실제 대비 d_i, 사전 고정한 대리모형 예측 hat d_i, 오차 e_i=d_i-hat d_i, 비음수 가중치 w_i, W=Σw_i라고 한다. δ는 최소 실질 효과 단위(비용/일 또는 비용/실행)이다. 비용 절감 방향 양수를 일관되게 적용한다. 제안 지표는 다음과 같다.

$$
\operatorname{sgn}_\delta(d)=
\begin{cases}1&d>\delta\\0&|d|\leq\delta\\-1&d<-\delta.\end{cases}
$$

$$
SA_\delta=W^{-1}\sum_i w_i1[\operatorname{sgn}_\delta(\widehat d_i)=\operatorname{sgn}_\delta(d_i)].
$$

SA는 정확한 방향 판정의 가중 비율. sign accuracy의 분모에 중립 사례 포함 여부를 고정하고 별도 방향 혼동행렬을 기록한다. 예제는 d=0이 없는 데이터에서 δ=0, 양수와 비양수 이진 분류를 사용한다. 정확도는 단위 없음. 전체 시험 대비 수 외에 독립 그룹 수 및 층별 분모를 병기한다. 오차 크기 정의:

$$
MAE=\frac{\sum_iw_i|e_i|}{W},\quad RMSE=\sqrt{\frac{\sum_iw_i e_i^2}{W}},\quad Bias=\frac{\sum_iw_i e_i}{W}.
$$

세 수치 단위는 D와 동일. Bias 양수이면 평균적으로 절감액을 과소 예측했다. 상대오차는 0 근방에서 불안정하므로 사전 정한 규모로 나눈 정규화 오차를 부지표로 사용한다. SA는 방향만, MAE/RMSE는 절감 규모를 평가한다. 확률 예측은 p_i=P(D_i>δ|x_i)를 구해 이진 Brier loss를 보고한다.

$$
BS=\frac1W\sum_iw_i(p_i-1[d_i>\delta])^2.
$$

BS 범위 [0,1]은 이진 정의에서 유도된다. 예측 확률의 신뢰도 도표는 bin별 평균 p_i와 실제 개선 비율을 비교하며 bin별 독립 그룹 수도 제시한다. p>0.5라는 사건 판단과 기대 절감액 hat d>0이라는 판단은 비대칭 분포에서 다를 수 있다. Brier/확률 점수의 원전: Tilmann Gneiting & Adrian E. Raftery (2007), JASA 102(477), 359–378, https://doi.org/10.1198/016214506000001437 ; 공개 원문 https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf .

의사결정 검증에는 추천한 팔 hat a의 실제 regret도 넣는다. 모든 후보의 독립 실제 평가가 있는 경우 아래를 정의한다.

$$
\mathrm{Regret}_g=\max_{a\in\mathcal A_g^{\rm feasible}}D_g(b,a)-D_g(b,\widehat a_g).
$$

단위 비용/실행 또는 비용/일. hold(기준 정책, D=0)도 허용 후보에 넣고, 미실행 후보의 진짜 효과를 모르면 oracle regret은 not found로 처리한다. 제약 위반 추천은 단순히 비용 regret과 상쇄하지 않고 별도 실패로 센다. 이 regret 및 채택 기준은 본 연구의 제안 정의이며, 기대 성능을 최적화하는 시뮬레이션 최적화의 배경 근거는 https://doi.org/10.1287/ijoc.2023.1273 이다.

### 6.2 예측구간 및 그룹 보정

단일 미래 실행 D의 예측구간과 평균 효과 m의 신뢰구간은 다르다. 전자는 미래 난수의 변동을 포함하며, 후자는 기대효과 추정의 불확실성이다. stochastic kriging의 내재/외재 불확실성 구분: https://doi.org/10.1287/opre.1090.0754 .

예제와 신규 기준판에서 후보 여러 개를 함께 평가하는 모드에서는 독립 calibration 블록 g의 최대 절대잔차 A_g=max_j|d_gj-hat d_gj|를 사용한다. calibration 그룹 수 G_c, 목표 포함률 1-α, k=ceil((G_c+1)(1-α))라 하면 다음 구간을 제안한다.

$$
q=A_{(k)},\qquad [L_{gj},U_{gj}]=[\widehat d_{gj}-q,\widehat d_{gj}+q].
$$

k>G_c이면 q=∞로 둔다. A_(k)는 오름차순 k번째 그룹 점수이며 단위는 비용/일 또는 비용/실행이다. calibration 및 test 그룹 점수가 교환가능하고 모형이 보정에 적응하지 않았다면 순위 논리로 신규 그룹 전체의 동시 포함률이 최소 1-α가 되는 split conformal 구성이다. 그룹 안 행들의 독립성을 요구하지 않는다. 후보 개수·그룹 생성 분포·선택 절차가 달라지면 점수 교환가능성이 깨질 수 있다. 본 보고서의 strict split은 조합과 시나리오를 고정해 다르게 정했으므로 **이론적 90% 보장은 적용하지 않고** 실제 시험 포함률을 평가한다.

관련 연구: Rina Foygel Barber, Emmanuel J. Candès, Aaditya Ramdas, Ryan J. Tibshirani (2023), Annals of Statistics 51(2), 816–845, Conformal prediction beyond exchangeability, https://doi.org/10.1214/23-AOS2276 ; Yonghoon Lee, Rina Foygel Barber, Rebecca Willett (2023 공개 초판, 2025 수정 arXiv preprint), Distribution-free inference with hierarchical data, https://arxiv.org/abs/2306.06342 . latter의 일반 hierarchical 방법과 본 예제의 그룹 최대값 단순 구성은 동일 알고리즘이라고 주장하지 않는다.

시험 행의 coverage와 그룹 동시 coverage를 구별한다.

$$
C_{\rm row}=\frac1W\sum_i w_i1[L_i\le d_i\le U_i],\qquad
C_{\rm group}=\frac1G\sum_g1[\forall j,\ L_{gj}\le d_{gj}\le U_{gj}].
$$

넓은 구간만으로 coverage를 인위적으로 높이는 것을 막기 위해 평균 폭 및 interval score를 보고한다.

$$
IS_\alpha(L,U;d)=(U-L)+\frac{2}{\alpha}(L-d)1[d<L]+\frac{2}{\alpha}(d-U)1[d>U].
$$

L,U,d는 같은 비용 단위, IS도 같은 단위. 작을수록 좋다. 여기서 α=0.10은 예제 설정. 출처: Gneiting & Raftery (2007), JASA, https://doi.org/10.1198/016214506000001437 . 이 예제의 max-residual 구간은 행별 중앙 분위수 구간이 아니므로 행 interval score는 폭과 미포함의 비교 진단으로 해석한다.

### 6.3 비교할 모델

- M0: 훈련 대비 평균을 항상 예측. 훈련 다수 부호를 갖는 단순 대조군. 실제 프로젝트에서 지금 사용 중인 점수 규칙도 별도 필수 비교군.
- M1: 원시 팔 특징 φ의 차이에 OLS를 적용, 학습 기준판 ID 없이 예측.
- M2: 같은 특징을 사용하지만 그룹별 잔차 공분산을 이용한 feasible GLS. 공분산은 훈련에서 추정하고 20% 대각 수축(본 보고서의 가정). 동일 학습 특징·동일 시험으로 비교한다.
- M3(향후 프로젝트): 기존 dispatch/AMS 점수, 명시적인 무조치 선택, 물리적 full simulation. full simulation은 시험 레이블의 근거이기도 하므로 surrogate와 동일 입력 계약/실행 시간까지 비교한다.

M0~M2의 예측 구간은 같은 calibration 방식으로 만든다. 회귀 특징은 (s,S,μ)의 무차원 이차 항 및 μ와의 상호작용이다. 훈련 기준판 ID와 비용 결과는 예측 입력으로 쓰지 않는다. M2 공분산이 모형 잔차에서 계산되어 원시 CRN 공분산뿐 아니라 모형 부정확성도 포함할 수 있으므로 GLS 가정은 근사이다.

## 7. 재현 코드 및 실제 실행 결과

다음 코드를 이 채팅의 Python 환경에서 실행했다. NumPy 2.3.5. 외부 데이터 다운로드나 SimOpt 설치 없이 §5의 공개 수식에 대한 독립 예제가 재생성된다. 코드와 분할, 실제 출력이 이 보고서에 포함되어 있으므로 같은 설정을 재생할 수 있다. 전체 대상은 모의 재고 시스템이며 실제 공장 정확도를 인증하지 않는다. 숫자는 논문에서 가져온 것이 아니라 이 코드의 계산 결과이다. 모형의 공개 근거: https://simopt.readthedocs.io/en/development/models/sscont.html .

~~~python
import numpy as np
from math import ceil

# (scenario means, groups per scenario, seed offset, baselines, candidates)
specs = [
    ([80,100,120],20,0,[(800,1600),(900,1800)],
     [(700,1500),(700,2000),(800,1500),(900,2000),(1000,1600),(1000,1800)]),
    ([90,110],20,1000,[(800,1800)],
     [(700,1600),(900,1500),(1000,2000)]),
    ([95,115],30,2000,[(900,1600)],
     [(700,1800),(800,2000),(1000,1500)])
]
T = 200

# Split audit: unique seeds, scenario values and full arm combinations.
seed_sets = [set(range(off,off+len(mus)*n)) for mus,n,off,bs,arms in specs]
scenario_sets = [set(mus) for mus,n,off,bs,arms in specs]
arm_sets = [set(bs+arms) for mus,n,off,bs,arms in specs]
for sets in (seed_sets,scenario_sets,arm_sets):
    for i in range(3):
        for j in range(i):
            assert not (sets[i] & sets[j])

def sim(a,d,l):
    s,S = a
    I = 1000.
    due = np.zeros(T+int(l.max())+2)
    outstanding = 0.
    cost = unmet = 0.
    for t in range(T):
        I += due[t]
        outstanding -= due[t]
        unmet += d[t]-min(max(I,0),d[t])
        I -= d[t]
        ip = I+outstanding
        q = S-ip if ip<s else 0.
        if q>0:
            due[t+int(l[t])+1] += q
            outstanding += q
        cost += max(I,0) + 36*(q>0) + 2*q
    return cost/T, unmet/d.sum()

def phi(a,mu):
    x,y,z=(a[0]-850)/150,(a[1]-1750)/250,(mu-100)/20
    return np.array([x,y,x*x,y*y,x*y,x*z,y*z])

def make(spec):
    mus,n,off,bs,arms=spec
    X=[]; Y=[]; rows=[]
    for i,mu in enumerate(mus):
        for j in range(n):
            seed=off+i*n+j
            rng=np.random.default_rng(seed)
            d=rng.exponential(mu,T)
            l=rng.poisson(6,T)
            b=bs[j%len(bs)]
            cb,fb=sim(b,d,l)
            X.append([phi(a,mu)-phi(b,mu) for a in arms])
            out=[]; group=[]
            for a in arms:
                ca,fa=sim(a,d,l)
                out.append(cb-ca)
                group.append((mu,seed,b,a,cb,ca,fb,fa))
            Y.append(out)
            rows.append(group)
    return np.array(X),np.array(Y),rows

(X,Y,_),(C,V,_),(H,Z,rows)=map(make,specs)
P=X.shape[-1]
ols=np.linalg.lstsq(X.reshape(-1,P),Y.ravel(),rcond=None)[0]
res=Y-X@ols
cov=np.cov(res,rowvar=False,ddof=1)
W=np.linalg.inv(.8*cov+.2*np.diag(np.diag(cov)))
gls=np.linalg.solve(
    sum(x.T@W@x for x in X),
    sum(x.T@W@y for x,y in zip(X,Y))
)

def score(predcal,pred):
    r=V-predcal
    g=np.max(abs(r),axis=1)
    k=ceil((len(g)+1)*.9)
    q=np.sort(g)[k-1] if k<=len(g) else np.inf
    e=Z-pred
    ok=abs(e)<=q
    # Empirical residual probability; smoothing, not a distribution-free guarantee.
    p=(1+(r.ravel()[None,None,:]+pred[:,:,None]>0).sum(axis=2))/(len(r.ravel())+2)
    loss=2*q+20*np.maximum(abs(e)-q,0)
    return (np.mean((pred>0)==(Z>0)),
            np.mean(abs(e)),np.sqrt(np.mean(e**2)),np.mean(e),
            q,ok.mean(),ok.all(axis=1).mean(),
            np.mean(loss),np.mean((p-(Z>0))**2)),p

preds={
    'mean':(np.full_like(V,Y.mean()),np.full_like(Z,Y.mean())),
    'OLS':(C@ols,H@ols),
    'GLS':(C@gls,H@gls)
}
print('numpy',np.__version__,'shape',X.shape,C.shape,H.shape,
      'train mean',Y.mean(),'test positive',(Z>0).sum(),'test count',Z.size)
print('cov diag',np.diag(cov),'cor',np.corrcoef(res,rowvar=False))
for name,(pc,pt) in preds.items():
    metrics,p=score(pc,pt)
    print(name,metrics,'case',pt[0],p[0])
    print('scenario metrics',[
        (np.mean((pt[i:i+30]>0)==(Z[i:i+30]>0)),
         np.mean(abs(Z[i:i+30]-pt[i:i+30])))
        for i in (0,30)])
print('case',rows[0],Z[0])
print('test feasibility',sum(row[-1]<=.1 for group in rows for row in group))

# Paired test-only cluster bootstrap, two fixed scenario strata.
rng=np.random.default_rng(9000)
a=preds['mean'][1]
b=preds['GLS'][1]
dacc=((b>0)==(Z>0)).astype(float)-((a>0)==(Z>0)).astype(float)
dmae=abs(Z-b)-abs(Z-a)
for name,v in [('dacc',dacc),('dmae',dmae)]:
    idx=np.concatenate([rng.integers(0,30,(9999,30)),
                        rng.integers(30,60,(9999,30))],axis=1)
    vals=v.mean(axis=1)[idx].mean(axis=1)
    print(name,v.mean(),np.quantile(vals,[.025,.975]))
~~~

분할 교집합 assert는 보고서의 manifest에 대한 추가 감사 코드이다. 실제 실행한 계산 부분과 동일한 연산 및 설정이며, 보고서에 assert를 추가했다.

### 7.1 관측된 수치

학습 배열 (60,6,7), 보정 (40,3,7), 시험 (60,3,7). 각각 블록 수, 후보 수, 특징 수이다. 훈련 대비 평균 -16.5255 비용/일. 시험 양수 대비 62/180, 비양수 118/180. 동일 시나리오 및 블록 안 후보 가중치는 균등이다. 아래 표의 실측은 이 보고서의 재현 코드 출력이다.

| 모델 | 시험 sign accuracy | MAE 비용/일 | RMSE 비용/일 | Bias 비용/일 | 그룹 보정 q 비용/일 |
|---|---:|---:|---:|---:|---:|
| M0 훈련 평균 | 65.56% (118/180) | 77.52 | 98.57 | -30.83 | 255.46 |
| M1 OLS | 66.67% (120/180) | 52.59 | 67.46 | 10.82 | 120.99 |
| M2 feasible GLS | 66.67% (120/180) | 52.37 | 67.19 | 10.64 | 118.68 |

| 모델 | 90% 명목 구간 행 포함률 | 그룹 전체 포함률 | 평균 구간 폭 비용/일 | 평균 interval score 비용/일 | Brier loss |
|---|---:|---:|---:|---:|---:|
| M0 | 99.44% (179/180) | 98.33% (59/60) | 510.92 | 518.27 | 0.3128 |
| M1 | 92.22% (166/180) | 81.67% (49/60) | 241.97 | 290.16 | 0.2095 |
| M2 | 92.22% (166/180) | 81.67% (49/60) | 237.37 | 288.11 | 0.2038 |

보정 점수는 G_c=40 그룹의 k=ceil(41×0.90)=37번째 그룹 최대 절대잔차를 사용했다. 확률 p는 120개의 보정 잔차를 사용한 단순 경험적 residual distribution(분자에 1, 분모에 2 추가)으로 산출했다. 이는 확률 예측 진단용이며 독립 120개 표본을 뜻하지 않고 조건부 확률의 완전 보정을 증명하지 않는다. M0 평균은 음수이지만 보정 잔차 기반의 양수 확률은 0.6393이다. 기대값 부호와 양수 확률이 서로 다른 정보를 표현한다는 예이기도 하다.

훈련 그룹 OLS 잔차 공분산 대각 범위는 2,243.22–3,739.29 (비용/일)^2, 비대각 상관 최소 0.07245, 최대 0.72992. 이는 해당 모형 및 분할에서 나타난 추정치로 다른 프로젝트에 전용할 수 없다. GLS의 OLS 대비 MAE 차이는 약 -0.214 비용/일에 불과하고, 두 모형의 sign accuracy가 같았다. 공분산을 고려할 이유가 있다고 해서 예측 성능의 우월성이 자동 증명되는 것이 아님을 보여준다.

| 시험 시나리오 μ | 모델 | 부호 정확도 (90개 행, 30 독립 블록) | MAE 비용/일 |
|---|---|---:|---:|
| 95 | 평균 | 61.11% | 78.79 |
| 95 | OLS | 65.56% | 57.60 |
| 95 | GLS | 65.56% | 57.37 |
| 115 | 평균 | 70.00% | 76.25 |
| 115 | OLS | 67.78% | 47.57 |
| 115 | GLS | 67.78% | 47.37 |

비용 절감 부호가 양수여도 재고 제약이 만족된다는 뜻은 아니다. 시험 후보의 미충족 수요 비율 ≤0.10인 경우는 85/180이었다. 비용 지표만의 검증이며 제약 포함 정책 채택 성능은 이 예제에서 검증하지 않았다.

### 7.2 대응된 불확실성 추정

동일 시험 블록에 대한 M2−M0의 손실 차이를 만들고, 2개 고정 시나리오 내에서 각각 30개 블록을 복원추출하는 paired stratified cluster bootstrap 9,999회를 사용했다(고정 RNG 9000). 시험 데이터의 행을 독립 추출하지 않았다.

| 차이 (M2−M0) | 점 추정 | 95% percentile bootstrap 구간 | 해석 |
|---|---:|---:|---|
| 부호 정확도 차이 (퍼센트포인트) | +1.11 | [-6.67,+8.89] | 개선 방향 불확실 |
| MAE 차이 (비용/일) | -25.15 | [-31.81,-17.98] | 이 고정 시험 조건의 절대오차 개선 |

시험 기준판에 대한 평균 MAE는 낮아졌지만 새 시나리오 전체 모집단에서 개선된다는 CI는 아니다. 훈련·보정 모형은 고정했고, 시나리오도 2개 고정했으며, 새로운 훈련 표본에 따른 모형변동과 시나리오 모집단 간 불확실성은 포함하지 않았다. 9,999는 bootstrap 반복이지 독립 기준판 수가 아니다. 통계적 설계의 문헌 근거: https://proceedings.neurips.cc/paper_files/paper/2021/file/f514cec81cb148559cf475e7426eed5e-Paper.pdf ; https://doi.org/10.1016/j.jeconom.2022.04.001 .

### 7.3 실제 held-out 사례

시나리오 μ=95, seed=2000, 완전히 신규 기준 정책 b=(900,1600), 기준 실행 평균 비용 918.7366/일, 미충족 비율 0.07915. 동일 기준 실행을 세 후보에 재사용했다. 모든 후보 정책 조합과 해당 시드는 훈련 및 보정에서 미관측이다.

| 신규 후보 (s,S) | 실제 비용/일 | 실제 D=기준−후보 비용/일 | OLS 예측 | GLS 예측 | GLS의 P(D>0) | 실제 후보 미충족 수요 비율 |
|---|---:|---:|---:|---:|---:|---:|
| (700,1800) | 889.6959 | +29.0407 | -26.2595 | -24.9782 | 0.2213 | 0.05790 |
| (800,2000) | 1021.5409 | -102.8043 | -159.9191 | -158.3613 | 0.0082 | 0.05794 |
| (1000,1500) | 799.3369 | +119.3997 | +10.2709 | +7.9149 | 0.4344 | 0.02981 |

M2는 첫 후보의 개선 부호를 놓쳤고, 세 번째 후보의 절감 규모를 과소평가했다. M2의 세 번째 후보 구간은 약 [-110.77,126.60] 비용/일로 참값을 포함하지만 0도 포함한다. 따라서 이를 절감 확증으로 해석할 수 없다. 이 특정 사례의 실제 후보들은 모두 10% 미충족 한도를 만족한다. 그러나 다른 블록까지 보장하는 결과는 아니다. 모든 숫자는 위 코드의 출력 또는 출력값 산술 계산이다.

### 7.4 무엇이 방법을 반증하는가

본 예제의 결론은 **부호 예측/정책 승격용으로 검증 완료가 아니다.** MAE는 줄었지만 부호 개선 CI가 0을 포함하며, 그룹 전체 포함률이 명목 90%보다 낮았다. 엄격 홀드아웃에서 보정 점수의 교환가능성이 보장되지 않기 때문에 이 차이를 보정 이론의 반증으로 해석할 수는 없고, 해당 보정의 전이 실패 가능성을 보여주는 실험 결과로 해석한다.

프로젝트의 사전 판정 계약에는 다음을 명시하도록 권고한다.

| 사전 정의할 질문 | 실패/보류 조건 |
|---|---|
| split 독립성 | 금지된 원시 실행 ID, 기준판, checkpoint root, RNG family 또는 홀드아웃 arm/scenario 겹침이 1건이라도 있으면 해당 시험 무효 |
| 비용 방향 분류 | strict joint holdout에서 현재 점수법/다수부호 기준보다 SA 개선이 사전 최소 차이를 충족하지 못하거나 그 하한이 0 이하이면 개선 주장 보류 |
| 비용 크기 예측 | paired ΔMAE 구간이 개선을 뒷받침하지 않거나 허용 오차를 넘으면 배포 보류 |
| 구간·확률 보정 | 목표 배포 모집단의 그룹 포함률, 폭, Brier 및 비용 위험의 사전 허용한도 미충족. 보정이 무효인 분포 이동에서는 abstain 또는 새 calibration |
| 실제 정책 효과 | 추천 정책의 실제 독립 paired full simulation이 경제·OTIF·안전 계약을 위반하거나 현재 정책 대비 우위를 뒷받침하지 못함 |
| 희귀 고장 | 특정 필수 안전층에서 실패 또는 독립 블록 부족. 전체 평균에 묻어 통과시키지 않음 |

구체적 최소 개선폭, 허용 비용 오차, 위해 방향 false-positive 허용률 및 포함률 검정 계약은 프로젝트 운영 주체가 정해야 한다. 산업에서 검증된 공통 수치: **not found**. 아래 코드에서 사용한 δ=0, α=0.10은 방법 비교를 위한 가정이며 사용자가 지정한 안전/경제 판정 기준이 아니다.

## 8. 지식베이스에 남겨야 할 증거 계약

제안하는 한 주장 단위 기록:

~~~yaml
claim_id: E102-example
claim_type: out_of_sample_sign_and_error
status: inconclusive_for_policy_promotion
estimand: expected_savings_or_single_realization_explicitly_choose
metric_units: cost_per_day
direction: positive_is_improvement
decision_information_mode: no_future_baseline_outcome
deployment_population: fixed_test_scenarios_mu_95_and_115
scenario_weights: [0.5, 0.5]
sampling_unit: independent_seed_and_baseline_block
raw_run_count_test: 240
contrast_count_test: 180
independent_block_count_test: 60
scenario_count_test: 2
test_arm_count_candidate: 3
test_arm_count_baseline: 1
group_size_test: 3
split_policy: strict_joint_unseen_run_seed_scenario_full_arm
train_calibration_test_overlap_required: zero_on_all_declared_axes
sign_accuracy: 0.6666666667
baseline_sign_accuracy: 0.6555555556
sign_accuracy_difference_CI95_pp: [-6.67, 8.89]
mae: 52.3732671
baseline_mae: 77.5217037
mae_difference_CI95: [-31.81, -17.98]
interval_nominal_coverage: 0.90
row_coverage: 0.9222222222
group_coverage: 0.8166666667
coverage_guarantee: not_claimed_under_shift
uncertainty_method: fixed_models_paired_cluster_bootstrap_within_fixed_scenarios
rare_fault_deployment_weights: not_found
external_real_factory_validation: not_found
source_model_url: https://simopt.readthedocs.io/en/development/models/sscont.html
~~~

실제 TAKT용 원장에는 simulator_version, ledger_version, checkpoint_hash, scenario_generator_hash, RNG stream manifest, 팔 구성 canonical hash, 훈련·보정·시험 split hash, 실행 실패 수, 후보 선택 정책과 시간, 분모 및 모든 제외 사유를 추가한다. 평가 장부가 바뀌면 이전 모형의 목표 Y가 달라질 수 있으므로 재계산 후 버전별 별도 판정한다. 이 스키마는 직접 제안한 운영 계약이지 기존 국제 표준 스키마가 아니다. 설계 근거: https://doi.org/10.1287/ijoc.2023.1273 ; https://doi.org/10.1111/ecog.02881 ; https://doi.org/10.1016/j.jeconom.2022.04.001 .

### 8.1 적용 순서

1. 현재 학습 자료에서 baseline_run_id, candidate_run_id, checkpoint root와 난수 계보를 추출하고 종속 그룹·고유 원시 실행 수·대비 행 수·그룹 크기를 계산한다.
2. 현재 정책과 비교할 대상 및 비용·정시율·해결 계약, 배포 모집단, 결정 시점 정보 경계를 고정한다.
3. 고정 판/새 시드, 신규 판, 신규 조합, strict joint 시험을 각각 마련한다. 시험 봉인 전에 모델/특징/보정 절차/허용한도를 등록한다.
4. 훈련 평균 및 현재 정책 점수와 직접 대비 OLS/GLS 또는 원시 실행 모델을 비교한다. 공분산 추정과 실제 일반화 오차를 서로 다른 증거로 기록한다.
5. 시험 지표 및 불확실성을 기준판 블록 기준으로 집계하며 희귀 유형·정책 팔·시나리오별 성능을 남긴다.
6. 신규 기준판에서 신뢰할 수 있는 후보만 screening에 사용하고, 최종 선택은 독립 paired full simulator의 현재 판정 계약에 맡긴다. 신규 환경 또는 보정 실패에는 abstain/fallback 및 신규 데이터 수집.

절차 자체는 이 연구의 권고이며, 아래 최종 표에서 각 조치의 근거 URL을 연결한다.

## 9. 근거 URL 매핑 및 최종 권고표

| ID | 권고 사항 | 근거 성격·적용 제한 | 저자/연도/발행처 및 원문 URL |
|---|---|---|---|
| E102-R01 | 원시 실행과 대비 간선을 분리하고 기준판 재사용 그룹을 추적 | 확립된 공분산 대수 및 시뮬레이션 비교 방법. 독립 실행 수를 대비 행 수로 대체 금지 | Glasserman & Yao, 1992, Management Science 38(6), https://doi.org/10.1287/mnsc.38.6.884 ; Dunnett, 1955, JASA 50(272), https://doi.org/10.1080/01621459.1955.10501294 |
| E102-R02 | 예측 목표·정보 시점·배포 모집단을 먼저 선언 | 방법론적 근거; 프로젝트의 결정 계약은 별도 제안 | Ankenman, Nelson & Staum, 2010, Operations Research 58(2), https://doi.org/10.1287/opre.1090.0754 ; Roberts et al., 2017, Ecography 40, https://doi.org/10.1111/ecog.02881 |
| E102-R03 | 기준판·난수 계보를 그룹 단위로 분리 | 확립된 구조 종속 검증 원리의 프로젝트 적용 | Roberts et al., 2017, https://doi.org/10.1111/ecog.02881 ; 공식 GroupKFold https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupKFold.html |
| E102-R04 | 기준 정책과 후보 정책 전체 조합의 cold-start 및 신규 시나리오 검증을 별도 실시 | pair-input의 C1/C2/C3 결과에서 전이한 설계. 산업 정확도 수치 전용 불가 | Park & Marcotte, 2012, Nature Methods 9, https://pmc.ncbi.nlm.nih.gov/articles/PMC3531800/ ; https://www.marcottelab.org/paper-pdfs/NatureMethods_FlawedPPICrossValidation_2012.pdf ; Roberts et al., 2017, https://doi.org/10.1111/ecog.02881 |
| E102-R05 | CRN 공분산을 직접 계측하고 GLS/GP와 단순 모델 비교 | CRN의 예측 향상은 조건부; gradient와 절대 수준 예측 구별 | Chen, Ankenman & Nelson, 2012, ACM TOMACS 22(2), https://doi.org/10.1145/2133390.2133391 ; Pearce, Poloczek & Branke, 2022, Operations Research 70(6), https://doi.org/10.1287/opre.2021.2208 ; Ankenman et al., 2010, https://doi.org/10.1287/opre.1090.0754 |
| E102-R06 | 군집 단위 paired CI와 필요한 경우 다중 군집 분산 | 확립된 회귀 추론 방법; 작은 그룹 수·교차구조 주의 | Cameron, Gelbach & Miller, 2011, JBES 29(2), https://doi.org/10.1198/jbes.2010.07136 ; MacKinnon, Nielsen & Webb, 2023, Journal of Econometrics 232(2), https://doi.org/10.1016/j.jeconom.2022.04.001 |
| E102-R07 | 튜닝·보정·최종 평가 분리, 선택 후 재시험 | 확립된 모형선택 편향 문제에 대한 권고 | Cawley & Talbot, 2010, JMLR 11, https://www.jmlr.org/papers/v11/cawley10a.html |
| E102-R08 | 희귀 고장 과대표집과 배포 비율 가중을 구분 | covariate shift 조건부 이론; 목표 비율 미상/조건부 분포 변화 시 보장 없음 | Sugiyama, Krauledat & Müller, 2007, JMLR 8, https://www.jmlr.org/papers/v8/sugiyama07a.html |
| E102-R09 | 부호·MAE/RMSE·Brier·포함률·폭·regret 분리, 분모 병기 | 확률점수 원전 및 재현성 권고. 구체적 승인값은 프로젝트가 정함 | Gneiting & Raftery, 2007, JASA 102(477), https://doi.org/10.1198/016214506000001437 ; Agarwal et al., 2021, NeurIPS 34, https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html |
| E102-R10 | 독립 그룹으로 예측구간 보정, 분포 이동 시 커버리지 실측 및 fallback | 교환가능성에서의 정리; 새로운 조합으로 이동 시 무조건 보장하지 않음 | Lee, Barber & Willett, 2023/2025, arXiv preprint, https://arxiv.org/abs/2306.06342 ; Barber, Candès, Ramdas & Tibshirani, 2023, Annals of Statistics 51(2), https://doi.org/10.1214/23-AOS2276 |
| E102-R11 | 공개 모형으로 독립 분할 재현 시험을 유지하고 실제 프로젝트에서는 별도 원시 실행 benchmark 구축 | 공개 소프트웨어 및 이 보고서의 실행 예제; 원래 논문이 strict surrogate split을 제공한다는 근거는 not found | Eckman, Henderson & Shashaani, 2023, INFORMS Journal on Computing 35(2), https://doi.org/10.1287/ijoc.2023.1273 ; MIT 스냅샷 https://github.com/INFORMSJoC/2022.0011 ; (s,S) 모델 https://simopt.readthedocs.io/en/development/models/sscont.html |
| E102-R12 | 정확도 개선과 실제 정책 해결을 분리; 최종 채택은 별도 full simulation 및 판정 계약 | 프로젝트 권고. 본 예제는 부호 개선 확증 및 구간 전이 검증에 실패, 실공장 검증 not found | Agarwal et al., 2021, https://proceedings.neurips.cc/paper_files/paper/2021/file/f514cec81cb148559cf475e7426eed5e-Paper.pdf ; Cawley & Talbot, 2010, https://www.jmlr.org/papers/v11/cawley10a.html ; SimOpt, 2023, https://doi.org/10.1287/ijoc.2023.1273 |
