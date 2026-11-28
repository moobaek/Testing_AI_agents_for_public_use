---
id: X015-webgpt-adjacent
question_id: X015
domain: dispatch-loading
source: webgpt-adjacent
title: 의사결정 손실 중심 예측 교정
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #15 — 도착시각 예측 오차를 줄이는 것과 실제 더 좋은 배차를 고르는 것이 같은 목표인지 따로 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X015 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X015 보완 연구 — 다른 산업에서 예측을 결정 가치로 바꾸는 방법

조사일: 2026-11-28 (KST). 대상: TAKT 제조 물류, 29대 차량의 배차. 방법: 기존 보고서 GitHub 조회, 일반 웹 검색, 공개 논문·출판사·대학 저장소·공식 코드/데이터 확인, 독립 합성 공동배정 실험. Deep Research 미사용.

## 0. 요약과 기존 보고서와의 차이

**답: 가능하지만, 결정 지향 감독학습(DFL)이 일반 회귀보다 늘 낫지는 않다. 특히 배차가 미래의 차량·도크·재고 상태를 바꾸는 문제에서는 단일 결정 regret의 개선이 전체 판의 개선을 보장하지 않는다.**

기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X015/webgpt.md (조회 blob SHA 6709bb1e470957af023b0fe92b9519497e84dcba)는 SPO+, SPOT, 합성 최단경로, PyEPO, Warcraft, JAIR 비교, 동일 seed 평가 계약 및 깊이 1 두 경로 실험을 이미 상세히 다뤘다. 여기서는 이들을 반복 조사하지 않고 동적 택배, 전력계통, 에너지 저장, 재고·통계적 추정, 인과적 처방, 시변 도로 데이터에서 추가로 가져올 내용을 다룬다. 요청한 두 기초 논문은 방법의 정의를 위해서만 참조한다. 새로 찾은 주요 근거는 다음과 같다.

| 이웃 분야 | 확인된 발견 | TAKT에 의미 있는 차이 | 근거 URL |
|---|---|---|---|
| 동적 택배 배차 | 미래를 아는 오프라인 해를 교사로 쓰되 온라인에는 현재 정보만 공급하는 구조학습+조합최적화가 경쟁력 있음 | 배차/보류와 공동 경로를 함께 학습할 수 있음; RL 불필요 | https://doi.org/10.1287/trsc.2023.0107 |
| 배터리 운용 | 동일한 예측 모델에서도 손실을 바꾸면 경제성이 달라짐; 반대로 단일단계 DFL이 다단계 일반 회귀보다 열세인 사례도 있음 | 차량 가용성 및 다음 투어에 미치는 영향이 중요 | https://arxiv.org/html/2405.14719 ; https://doi.org/10.1016/j.eswa.2025.130554 |
| 재고·통계 | 잘 지정된 분포 모델에서 충분한 데이터가 있으면 분리형 추정·최적화가 점근적으로 유리할 수 있음 | 미지정 모델과 OOD를 구분하고 좋은 기존 기준 모델을 반드시 남길 것 | https://arxiv.org/abs/2304.06833 ; https://proceedings.mlr.press/v258/elmachtoub25a.html |
| 경제학/처방 | 관측된 선택의 결과만으로 미선택 행동을 평가하는 것은 식별 조건을 요구함 | 단순 운행 기록으로 모든 대안 라벨을 채우지 말 것 | https://doi.org/10.3982/ECTA15732 |
| 시변 교통 경로 | 출발시각별 도착시간 함수 및 빠른 경로 삽입·삭제 평가 | 이동시간의 물리적 예측과 경제적 순위 점수를 분리 | https://doi.org/10.1016/j.disopt.2024.100848 |
| 2026 동적 배송 연구 | 강건 SPO+와 배차 조정의 결합이 일부 시험에서 우세했으나 명목 환경에서는 유의한 차이를 확인하지 못함 | 개별 팔의 효과를 분리하고 강건성 추가는 별도 실험 | https://doi.org/10.1016/j.ejor.2026.09.028 |

[확립] 수학적 정의 또는 명시된 가정 하의 정리. [실험] 출판 논문/프리프린트에 보고된 특정 조건의 결과. [관행] 해당 분야에서 사용되는 구조 또는 검증 방법. [제안] 본 보고서가 TAKT에 맞춰 정한 실험 설계. [미확인] not found. 논문 수치와 직접 만든 합성 수치 및 프로젝트 내부 수치를 서로 대체하지 않는다.

프로젝트 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/common/logistics-sim.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/common/dispatch-loading.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; 내부 00-PROJECT-BRIEF.md (2026-11-28, 잠정 측정). 1틱=30초, Leipzig 24,780틱, 약 8.6일, 기존 장부 및 판정 계약을 고정한다. 숫자는 내부 설정이다. 29대 실제 실행 파일과 후보별 학습 라벨의 접근 가능 여부를 다시 GitHub master 재귀 트리로 확인했다(1,412 entries, truncated=false, X015 폴더에는 기존 webgpt.md만 존재; logistics/simulator/dispatch/X015/truck 관련 이름의 TS/JS/PY/CSV/JSONL/Parquet/NPZ를 찾지 못함). 이는 모든 파일명이나 외부 SSD까지 없다는 증명이 아니다. **실제 29대 TAKT 실험: not found / NOT RUN.** 프로젝트 밖의 29×29 공동배정 모형은 §8에서 실제 실행하되 대체 성과로 주장하지 않는다.

## 1. 공통 문제와 이웃 분야에서 얻는 최소 인터페이스

### 1.1 예측할 숫자와 실제 결정의 분리

[제안] 결정 이벤트 i 직전 공개 정보 집합을 F_i, 관측 특징을 x_i=phi(F_i), 현재 물리 상태를 s_i, 공동 후보 집합을 A_i=A(s_i), 외생 시나리오를 omega라 한다. 후보 a는 트랙터, 운전자, 트레일러, 화물, 정차 순서, 출발과 도크 시간 및 보류를 나타낸다. 비용 라벨은 동일한 상태, 외생 시나리오, 창 및 후속 규칙 pi_0에서의 실제 기존 장부 차이로 만든다.

$$
T_{ia}=t^{available}_{ia}-t_i,\quad
V_{ia}=J^{stop+late}_i(hold;\omega,\pi_0)-J^{stop+late}_i(a;\omega,\pi_0).
$$

T 단위 tick(초=30T), V 단위 기존 비용. 시간에 주행뿐 아니라 적재·하역·대기·연결 및 기존 규칙상 휴게·복귀를 포함하되 구성 시간을 중복 합산하지 않는다. 미완료는 우측 검열로 기록한다. 순회 점수의 선형 형태가 필요하면 실제 축약 장부 가치와 차량 고유 비용 K로 c_ia=K_ia-V_ia; 이미 전체 장부 차이로 라벨링했다면 K를 다시 더하지 않는다. J는 별도 시험에서 명시하지 않는 한 동일 장부를 쓰며, 전체 판 성과와 국소 창 성과는 분리한다. 근거: 프로젝트의 do/hold 제안 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; 타 분야의 동일 결정기 유지 가능성 https://doi.org/10.1016/j.epsr.2024.110665 .

| 항목 | 결정 전에 사용 가능 | 라벨/평가 전용; 추론 금지 |
|---|---|---|
| 외부 수요 | 이미 공개된 작지·BOM·release/due | 아직 공개되지 않은 작지, 미래 난수/실현 수요 |
| 차량 | 현재 위치, 트랙터/트레일러 ID·연결, 누적 운전/휴게, 공차 제원 | 미래 도착/휴게·위반 |
| 화물 | 공개된 품목·수량·중량·부피·시간창 | 사후 납품 성패, 미래 재고 |
| 도로와 도크 | 현재/과거 관측 속도, 현재 예약·대기열, 당시 공개된 예보 | 실제 미래 정체·대기열·입고 시각 |
| 생산 | 현재 재고·WIP·라인 상태·알려진 동시 결손 | 미래 정지비·지각비·최종 닫힘 |
| 후보 | 계획된 정차와 적재 상태, 현행 검증기의 결과 | 미래를 아는 oracle 선택과 regret |

특성마다 관측시각과 공개시각을 저장한다. 시드 번호와 난수 내부 상태는 학습 그룹 키일 뿐 특성이 아니다. 사전에 알려진 미래 계획의 예정시각은 허용하지만, 미래에 실현된 사건은 금지한다. 시간·수량·통화/판 비용 단위를 분리한다. 이 표는 새 모델의 설계이고 출처의 실제 스키마가 아니다. 관련 근거: 동적 배송의 현재상태 특징 및 오프라인 교사 분리 https://arxiv.org/pdf/2304.00789 ; 프로젝트 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/common/dispatch-loading.md .

### 1.2 공동 제약과 정차 후 재검증

[제안] a_j를 공동 후보의 열, w_j를 선택 이진변수라 한다. S_i는 현재 상태에서 동일 검증기가 허용하는 조합이다.

$$
S_i=\{w\in\{0,1\}^{m_i}:A_i^{res}w\le b_i,\ w\text{ passes existing validator}\}.
$$

트랙터 r, 트레일러 b, 운전자 d, 운송 가능한 화물 l, 시간구간별 도크 g,tau의 점유 계수는 별도 행이다. 예를 들어 sum_j a_rj w_j<=1, sum_j a_bj w_j<=1, sum_j q_lj w_j<=q_l^available, sum_j a_g,tau,j w_j<=D_g,tau. 수량과 도크 단위는 기존 모델에 따른다. 정차 k 직후 화물 수량은 q_l,k+1=q_l,k+pickup_l,k-delivery_l,k; 각각 음수 불가. 총 중량은 트랙터 공차+트레일러 공차+화물 합, 실제 축하중·부피·배치·결속·호환성·운전시간은 별도 기존 검사. 최적화 점수가 어떤 값이 되어도 이 제약을 해제할 권한은 없다. 물리적으로 다른 trailer와 tractor ID를 단일 truck ID로 축약하지 말고, 후보가 정차마다 다시 실행 가능한지 검증한다. 프로젝트 근거 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/common/dispatch-loading.md ; 이웃 분야 시변 경로 계산 근거 https://doi.org/10.1016/j.disopt.2024.100848 .

공유 자원에 대한 평가 단위는 개별 차량이 아니라 공동 결정이다. 차량 1의 배송과 차량 2의 배송이 조립 라인의 두 필수 부품을 공급하는 예에서 단독으로는 둘 다 절감이 없고 공동 배송만 비용을 줄일 수 있다. 이는 프로젝트의 BOM 조건에서 유도한 예이지 외부 실측이 아니다. 두 후보의 상호작용을 계산할 때

$$
h_{jk}=J(j,k)-J(j)-J(k)+J(hold),\quad y_{jk}=w_j w_k
$$

이며 J는 동일한 창/시나리오의 비용. y를 y<=w_j,y<=w_k,y>=w_j+w_k-1로 선형화해 비용식에 h y를 추가할 수 있지만, 고차 상호작용이나 다른 후보가 바뀔 때의 효과를 보장하지 않는다. 실제 공동 계획 전체를 하나의 후보로 만들어 전체 장부 비용을 직접 라벨링하는 방법은 후보수 증가가 단점이다. [설계] https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

### 1.3 비교해야 하는 두 종류의 regret과 오차

[확립] 선형 비용 oracle w*(c)=argmin_{w∈S_i} c^T w, z*(c)=min c^T w. 예측 비용 ĉ=f_theta(x), 실제 비용 c는 동일 단위.

$$
r_i=c_i^\top w^*(\hat c_i)-z_i^*(c_i)\ge 0.
$$

동일 S와 정확 oracle에서 성립한다. 공통 후보집합이 제한됐거나 solver가 근사면 실제 최적 regret이라고 부르지 않고 후보 regret 또는 참값 범위와 solver gap을 기록한다. 전체 시뮬레이터의 국소 의사결정 R_i(a)=J_i(a;omega,pi_0)-min_{b∈A_i}J_i(b;omega,pi_0)는 원래 장부 또는 선언된 축약 장부로 계산하며, 전체 실행 비용은 별도이다. 출처: Elmachtoub & Grigas (2022), Management Science 68(1), 9–26, https://doi.org/10.1287/mnsc.2020.3922 ; 공개본 https://arxiv.org/abs/1710.08005 .

$$
MAE={\sum_{ij\in M}|\hat c_{ij}-c_{ij}|\over |M|},
\quad MSE={\sum_{ij\in M}(\hat c_{ij}-c_{ij})^2\over |M|}.
$$

M은 평가 가능하고 사전 정의된 동일 라벨 성분 집합. MAE는 타깃 단위, MSE는 타깃 제곱 단위, RMSE=sqrt(MSE). 비용 regret은 비용/결정, 정규화 regret은 양의 oracle 비용 합이 있을 때 sum r/sum z*로 무차원. 배송 가치가 음수도 가능하면 절대 regret을 우선 사용한다. [정의/설계] https://doi.org/10.1287/mnsc.2020.3922 .

오프라인 미래를 아는 해로 평가하는 regret과 온라인에서 달성 가능한 최선 기대비용과의 차이를 구별한다.

$$
\min_a E[J(a,\omega)\mid F_i] \ge E[\min_a J(a,\omega)\mid F_i].
$$

이는 최솟값과 기대값의 순서에서 나오는 부등식이다. 미래를 아는 해는 감독 라벨/하한일 뿐 추론 입력도, 달성해야 할 온라인 기준도 아니다. 동적 택배의 anticipative baseline도 이와 유사한 구분을 사용하되 휴리스틱 해라 엄밀한 최적 하한이라고 단정하지 않는다. https://arxiv.org/pdf/2304.00789 .

## 2. 운영연구·통계: 분리형 추정의 역습(2023–2025)

### 2.1 정량 실험보다 먼저 확인할 통계적 조건

Adam N. Elmachtoub, Henry Lam, Haofeng Zhang, Yunfan Zhao, Estimate-Then-Optimize versus Integrated-Estimation-Optimization versus Sample Average Approximation: A Stochastic Dominance Perspective, arXiv 2023, 조회 v4 2025-05-22. 정식 게재처 not found(저자 페이지에서 under review로 분류). https://arxiv.org/abs/2304.06833 ; https://arxiv.org/pdf/2304.06833 ; https://www.columbia.edu/~ae2516/ .

이 논문이 비교하는 것은 모든 비용 회귀 알고리즘이 아니라 분포 모델 P_theta를 쓰는 추정-최적화 구조이다. 이를 우리 표기로 옮기면 관측 Z(불확실한 시간/수요/비용), 실제 분포 P, 비용 J(a,Z), 모델 분포 P_theta, 행동 규칙 a_theta=argmin_a E_{P_theta}J(a,Z), 목적 v(a)=E_P J(a,Z)라 둘 수 있다.

$$
\hat\theta_{ETO}=\arg\max_\theta \sum_i\log p_\theta(z_i),
\quad
\hat\theta_{IEO}=\arg\min_\theta {1\over n}\sum_i J(a_\theta,z_i),
\quad
\hat a_{SAA}=\arg\min_a {1\over n}\sum_i J(a,z_i).
$$

확률밀도 p_theta 및 로그우도는 선택한 통계 모형에 따른다. regret= v(â)-min_a v(a), 단위 비용. 맥락형이라면 a_theta(x_i) 및 조건부분포를 사용한다. 세 방법은 모두 같은 기대비용 목적을 풀려고 하지만 데이터 사용 방식이 다르다.

[정리, 조건부] 참분포가 모델족에 포함되고 일치성 및 연속성 등이 성립하면 세 방법의 regret이 확률적으로 0에 수렴한다. 추가 정칙성 하에서는 적절히 스케일링된 regret의 점근 분포를 비교할 때 ETO가 IEO보다, 적용 가능한 경우 IEO가 SAA보다 유리한 확률적 순서를 논증한다. 비용과 결정의 미분 가능성, 최적해의 정칙성, 표본 가정이 필요한 결과다. 선형 정수 배차에 대한 무조건적 정리는 아니다. 모델이 틀렸을 때 IEO는 실제 비용 목적에 맞는 pseudo-true 파라미터를 선택할 수 있으며 분리형의 통계적 최적 파라미터와 다를 수 있다. 근거: 같은 공개본 §4–6.

[실험] §7.1 다품목 newsvendor: 실제 수요 D_j~N(3j,1). 잘 지정된 모델은 평균 j theta, 분산 1; 잘못 지정된 모델은 분산 1+0.9j로 고정. 공유 용량을 넣은 변형은 sum q_j<=40. 두 상품의 잘 지정된 모형에서는 500 seed 실험의 n-scaled regret의 1–3차 표본 모멘트에서 ETO가 가장 작고 SAA가 가장 컸다. 용량 제약과 맥락형도 시험한다. 그림의 정확한 수치 배열 not found; 그림 중앙값을 숫자로 추정하지 않는다. 재현 코드 https://github.com/yzhao3685/StocContextualOpti ; 논문 https://arxiv.org/pdf/2304.06833 .

2025년 후속 논문: Adam N. Elmachtoub, Henry Lam, Haixiang Lan, Haofeng Zhang, Dissecting the Impact of Model Misspecification in Data-Driven Optimization, AISTATS 2025, PMLR 258:1594–1602. https://proceedings.mlr.press/v258/elmachtoub25a.html . [정리] 유한표본 꼬리 regret 경계를 고차 전개로 비교하며 모델 오지정 크기에 따라 통합 추정의 유리한 항들이 발생하고, 거의 잘 지정된 경우 전통적 추정이 유리할 수 있음을 보인다. 이 논문 역시 모든 이산 최적화기에 대한 DFL의 보편적 우위 증명은 아니다.

**TAKT의 변경** [제안]: 비교 기준을 단순 선형 MSE 하나로 고정하지 말고, 현재 시간 추정기가 잘 설명하는 구간(정시/자유주행)과 설명하기 어려운 구간(동시 부품 부족, 도크 대기, 경로변경)을 훈련 전에 정의한다. 같은 모델군에서 손실만 교체하는 1차 시험과, 모델군 확장(예: 교호작용 및 비선형 특징)의 2차 시험을 분리한다. DFL 개선이 비선형 특징을 추가한 잘 지정된 일반 회귀에서도 남는지 검증한다. 최종 채택에 필요한 29대의 오지정 정도 임계값: not found.

### 2.2 재고관리·경제학: 비용의 비대칭과 공동 자원

Congzheng Liu, Adam N. Letchford, Ivan Svetunkov, Newsvendor problems: An integrated method for estimation and optimisation, European Journal of Operational Research 300(2):590–601, 2022, https://doi.org/10.1016/j.ejor.2021.08.013 . [실험/출판사 초록] 선형 비용에서는 기존 방법과 적어도 대등, 비선형 재고비용에서는 우수, 오지정에도 강건한 통합 추정법을 보고한다. 개별 조건별 regret 및 MSE 쌍: not found(본문 접근 제한).

[확립: 직접 유도] 단일기간 재고 결정 q, 실제 수요 d, 과잉 단가 h>0, 부족 단가 b>0 (비용/수량)일 때

$$
L(q,d)=h(q-d)_++b(d-q)_+,\qquad (x)_+=\max(0,x).
$$

연속 수요분포 F_D이면 기대비용 미분은 hF_D(q)-b[1-F_D(q)]. 따라서 q*=F_D^{-1}(b/(b+h)). 최적 재고량은 일반적으로 평균이나 중앙값이 아닌 비용 비대칭에 따른 분위수다. 이 손실을 tau=b/(b+h), u=d-q로 쓰면 L=(b+h)rho_tau(u), rho_tau(u)=u(tau-1[u<0]). MAE는 tau=1/2인 특수 경우의 상수배다. 다품목 및 용량이 공유되는 경우 각 분위수만으로 공동 최적 결정을 보장하지 않는다. 출처: newsvendor 형태 및 공동 용량 모델 https://arxiv.org/pdf/2304.06833 ; https://doi.org/10.1016/j.ejor.2021.08.013 . 위 미분 및 분위수 식은 이 비용식에서 본 보고서가 직접 도출했다.

Niels van der Laan, Ruud H. Teunter, Ward Romeijnders, Onur A. Kilic, The data-driven newsvendor problem: Achieving on-target service-levels using distributionally robust chance-constrained optimization, International Journal of Production Economics 249:108509, 2022. https://doi.org/10.1016/j.ijpe.2022.108509 . [실험/초록] 데이터에서 직접 주문량을 맞추는 기존 방식의 서비스 목표 미달(과적합)을 분석하며 DRO chance constraint를 실제 자전거 공유 수요와 합성 자료에서 시험했다. 구체적 목표 달성률: not found(본문 접근 실패). 이 결과는 비용 목적과 서비스 제약을 별도로 검증해야 한다는 근거이지 TAKT의 OTIF 목표 숫자를 정하는 근거는 아니다.

[제안] 배차시간 예측의 과소 추정은 도크 예약, 자재 결손의 마지막 시점, 운전자 시간에서 과대 추정보다 큰 손실을 줄 수 있다. 그러므로 작은 비용의 quantile/pinball baseline도 함께 둔다. 다만 연체 위험에 대한 통계적 서비스 제약 P(T<=slack)>=1-alpha와 법규·적재 hard constraint는 구별한다. alpha는 허용하는 실패확률(무차원), T와 slack은 tick. 기존 법적 제약에는 확률적 위반 허용치를 도입하지 않는다. 서비스 OTIF 역시 기존 계약의 고정 분모를 유지한다. 뉴스벤더 비유는 단일 품목의 손실이지 다품목 BOM 조립의 실제 비용함수는 아니다.

### 2.3 인과적 처방: 관측된 결과와 반사실의 구별

Susan Athey, Stefan Wager, Policy Learning With Observational Data, Econometrica 89(1):133–161, 2021, https://doi.org/10.3982/ECTA15732 ; https://gsbpreserve.stanford.edu/view/43714/policy-learning-with-observational-data . [정리/방법] 이진 처치나 연속 처치의 미세 변화의 인과효과가 식별되는 조건에서 관측자료와 doubly robust 추정으로 제약이 있는 정책을 학습하는 방법 및 점근 regret 결과를 보인다.

유한 행동으로 확장한 설명용 평가식(논문의 TAKT 적용 결과가 아니라 표준 AIPW 아이디어의 표기):

$$
\widehat V(\pi)=\frac{1}{n}\sum_{i=1}^n
\left[\hat m(x_i,\pi(x_i))+
\frac{\mathbf{1}\{a_i=\pi(x_i)\}}{\hat e(a_i\mid x_i)}
(y_i-\hat m(x_i,a_i))\right].
$$

x=공개 특징, a_i=로그 정책이 실제 선택한 행동, y=실제 관측 비용, m=조건부 평균 비용, e=행동 선택 확률, pi=평가할 규칙. 결과는 비용/결정. 양의 선택 확률(overlap), 교란 통제/식별, 일관성 및 적합한 추정 등의 조건이 필요하다. 공유 자원·연속상태에서 다른 차량의 배차가 결과에 간섭하며, 결정론적 로그 정책에서 선택하지 않은 후보 e=0일 수 있다. 따라서 이를 그대로 실제 29대의 모든 미선택 후보 라벨로 사용할 수 없다. 현 엔진의 공통 상태 복원·외생 시나리오 분기가 가능하다면 그것이 더 직접적인 감독 라벨을 제공한다. 데이터가 있는 경우에도 다른 행동을 하지 않았다는 이유로 비용을 0으로 대치하지 않는다.

이웃 경제학의 정책 학습은 본 연구에서 RL 사용을 요구한다는 뜻이 아니다. 여기서는 관측적 배차로그의 식별 한계를 점검하는 데만 사용한다. TAKT 실제 로그 정책의 선택 확률 및 반사실 식별 가능성: not found.

## 3. 동적 배송 분야: RL 없이 오프라인 교사와 온라인 조합 최적화

### 3.1 EURO Meets NeurIPS 2022, Transportation Science 2024

Léo Baty, Kai Jungel, Patrick S. Klein, Axel Parmentier, Maximilian Schiffer, Combinatorial Optimization-Enriched Machine Learning to Solve the Dynamic Vehicle Routing Problem with Time Windows, Transportation Science 58(4):708–725, 2024 (online 2024-02-14). https://doi.org/10.1287/trsc.2023.0107 ; 공개 사전판 https://arxiv.org/pdf/2304.00789 . 원문 §5–6의 실험 및 공개 코드 https://github.com/tumBAIS/euro-meets-neurips-2022 를 확인했다.

[관행/실험] 동적 도착 요청 가운데 지금 보낼 것과 보류할 것을 선택하고, 조합 최적화 층의 prize-collecting VRP를 이용해 실행가능한 경로를 생성한다. 미래 요청을 알고 풀어 본 오프라인 경로에서 현재 dispatch wave의 교사 행동을 만든다. 온라인 추론에서는 현 상태와 알려진 분포 특징만 제공한다. 이는 감독 구조학습이지 RL 보상 반복으로 정책을 탐색하는 실험이 아니다. 단순화하면

$$
\max_{y,w\in S_i}\ \sum_j p_\theta(x_{ij})y_j-\sum_{e}d_e w_e.
$$

y_j=요청 j를 지금 배송하는지 여부(0/1), w_e=선택 경로 간선 여부, d_e=운전 비용 또는 시간, p_theta=같은 목적 단위의 학습 prize. 실제 논문의 최적화 문제는 경로/요청·필수 배차 제약을 포함한다. 이 식은 구조를 설명하기 위한 축약이며 논문 전체 MILP를 인용한 것이 아니다. TAKT의 prize는 고객 선호가 아니라 기존 생산·지각·운송 비용에서 유도해야 한다.

공식 대회 문제는 ORTEC 도로주행시간 행렬, 고객 200–1000, 수요·서비스시간·시간창을 제공한다. 동적 요청은 1시간 epoch에 도착한다. 목적은 순수 운전시간 최소화로 대기시간·서비스시간·차량수 자체는 포함하지 않으며 차량수 제한도 없다. 이 점이 29대 고정, 차량 가용성, 생산정지비가 주요 항인 TAKT와 가장 큰 차이다. https://ortec.github.io/euro-neurips-vrp-2022/ ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://arxiv.org/pdf/2304.00789 .

[실험] 사전판 §6.2–6.4의 기준 학습은 15개 훈련 인스턴스, epoch당 요청 표본 50, 교사 HGS 최대 3,600초, 온라인 ML-CO PC-HGS 90초/epoch, 평가 표본은 epoch당 100개, 인스턴스마다 20개 seed 결과 평균이다. 온라인 대안의 일부는 훨씬 긴 예산으로 실행한다.

| 방법 | 미래를 아는 anticipative baseline 대비 목적값 gap | 온라인 제한 (초/epoch) |
|---|---:|---:|
| ML-CO | 5.15% | 90 |
| Monte Carlo | 6.97% | 5,400 |
| rolling horizon | 7.12% | 600 |
| greedy | 20.99% | 90 |
| random | 36.29% | 90 |
| lazy | 74.05% | 90 |

gap=해당 정책 목적값의 상대적 초과 비용, 분모는 anticipative baseline 목적값; 표의 수치가 논문에서 보고한 평균 gap이다. 저자 보고의 ML-CO 대 Monte Carlo 목적 개선은 1.57%. 분모가 다른 gap 차이(1.82%p)와 혼용하지 않는다. 이는 동일 학습 구조의 MSE 대 DFL 시험은 아니며 정확한 예측 오차 비교는 not found. 출처: §6.2–6.3 https://arxiv.org/pdf/2304.00789 .

| 같은 ML-CO, 변경 조건 | 보고된 baseline 대비 gap | 해석 |
|---|---:|---|
| 온라인 30/60/90/120/180/240초 | 5.66/5.18/5.15/5.01/4.89/4.87% | 동일 기능의 시간-품질 곡선 |
| 전체/분포 정보만/현재상태만 특징 | 5.15/13.83/6.78% | 현재상태 특징만으로도 상당한 성과 |
| 훈련 epoch당 요청 10/25/50/75/100개 | 8.71/6.31/5.15/7.41/13.08% | 큰 훈련 인스턴스가 항상 낫지 않음 |
| 훈련 인스턴스 1/2/5/10/15/20/25/30개 | 10.19/7.77/7.26/5.89/5.15/5.23/4.50/4.94% | 표본수에 대한 비단조성 |

모든 숫자는 해당 사전판 Table 2, 3, 5, 6에서 추출. https://arxiv.org/pdf/2304.00789 . PDF 그림 렌더링은 캐시 오류였으나 표 텍스트를 읽었다. 최종 저널 버전과 표가 완전히 동일한지 확인하지 못했으므로 공개 사전판 수치라고 명시한다. 이 훈련 규모를 우리 29대 표본수로 그대로 복사하지 않는다.

대회 공식 quickstart의 leaderboard에서도 해당 팀 Kleopatra가 동적 순위 1위, 정적 순위 2위, 종합 1위로 기록되어 있다. https://github.com/ortec/euro-neurips-vrp-2022-quickstart . 대회 평가 점수는 TAKT 전체 장부의 비용 단위가 아니다.

**전이할 것:** 오프라인 대안의 반복 시뮬레이션을 교사로 만들고, 온라인에는 아주 작은 비용/가치 예측기와 동일한 기존 공동 최적화기를 둔다. 시간-품질 곡선과 보류 효과, 크기가 다른 훈련 사례의 성능을 따로 기록한다. **전이하지 않을 것:** 무제한 차량, 순수 주행시간 목적, 미래 요청의 실현 정보, 도크/생산손실이 없는 목적함수, 휴리스틱 anticipative baseline을 참 최적해로 간주하는 것.

### 3.2 2026년 동적 전자상거래 배송: 강건화가 항상 효과적이지 않음

Ruowei Liu, Yuhao Ma, Rongfei Ma, Decision-focused learning for distributionally robust multi-agent dynamic vehicle routing in e-commerce last-mile delivery, European Journal of Operational Research, corrected proof, available online 2026-09-21, https://doi.org/10.1016/j.ejor.2026.09.028 ; 출판사 페이지 https://www.sciencedirect.com/science/article/pii/S0377221726007678 .

[실험/접근 제한] 검색에서 확인한 출판사 초록/본문 발췌에 따르면 adversarial SPO+ 기반 비용 예측과 강건 라우팅, 이후 다중 에이전트 best response를 순차 결합한다. 저자는 샘플별 강건화가 population Wasserstein DRO와 동일하다는 보장을 주장하지 않는다. 기준 hybrid ALNS 대비 Solomon, 분포변화, multi-agent 조건에서 총비용 개선 각각 1.5%, 1.4%, 2.5%; 명목 전자상거래 조건 0.5% 차이는 통계적으로 유의하지 않았다고 보고한다. 수요·시간창·이동시간 변화에서 비용 증가 각각 6.1%, 8.7%, 5.2%, 비교 최강 기준 6.8%, 9.5%, 5.8%. 이 숫자는 각 조건의 논문 보고값이며 같은 실제 물류 장부나 같은 DFL 단독 손실 변경 효과는 아니다. 정밀 예측 MSE, paired CI와 전체 코드/seed 및 최적화 시간 원문 검증: not found(출판사 직접 열기 실패; 확인 범위는 공개 검색 발췌). 따라서 §3.1보다 낮은 증거 가중치로 사용한다.

[제안] 강건형을 넣더라도 기존 현장 조건 명목시험과 별도의 OOD 스트레스 시험을 분리하고, SPO+만 교체한 팔과 robust/coordination까지 교체한 팔을 구별한다. 법적·물리적 제약과 외생 수요는 강건 loss 때문에 바꾸지 않는다. 중앙 관제인 TAKT에 탈중앙 best response를 적용해야 한다는 근거는 not found.

## 4. 제어·전력·금융: 단일 결정이 아닌 순환 상태의 효과

### 4.1 다단계 결정 지향 예측(DFF)과 실패 반례

Egon Peršak, Miguel F. Anjos, Decision-Focused Forecasting: A Differentiable Multistage Optimisation Architecture, 2024년 arXiv 프리프린트(조회 HTML 제목; 이전 버전 제목 Decision Losses for Multistage Optimisation). 정식 게재처 not found. https://arxiv.org/abs/2405.14719 ; https://arxiv.org/html/2405.14719 .

[방법] 배터리 에너지 저장량 s_t가 다음 결정의 제약이 된다. 설명을 위해 에너지 단위를 kWh, 단가를 비용/kWh로 설정하면 s_{t+1}=s_t+eta u_t^in-u_t^out, 0<=s_t<=B이며 u는 한 기간의 충/방전량, eta는 효율, B는 용량이다. 가격 예측으로 미래 여러 단계 계획을 계산하되 첫 행동만 실행하고 실제 상태를 관측해 다시 계획하는 MPC 구조다. 논문에는 열화 및 상태 관련 이차 패널티와 terminal term도 포함되어 있다. 논문 §4.1.

TAKT에서 이를 추상화하면

$$
\hat \xi_{t:t+h}=f_\theta(x_t),\qquad
a_t=O(s_t,\hat \xi_{t:t+h}),\qquad
s_{t+1}=F(s_t,a_t,\xi_t)
$$

이며 h는 계획 지평, O는 고정된 최적화기, F는 실제 시뮬레이터 상태 전이. 운송시간·재고·도크·가용 차량 및 비용은 s/xi에 속한다. 전체 실행 목적

$$
J(\theta)=\sum_{t=0}^{H-1} L(s_t,a_t,\xi_t)
$$

의 기울기(미분 가능한 경우)는

$$
\frac{d s_{t+1}}{d\theta}
=F_s\frac{d s_t}{d\theta}
+F_a\left(O_s\frac{d s_t}{d\theta}+O_{\hat\xi}\frac{d f_\theta(x_t)}{d\theta}\right)
$$

를 포함한다(입력 특징이 상태의 함수라면 df/dtheta는 그 전체 도함수). 단일단계 훈련은 앞의 행동이 다음 상태를 바꾸어 생기는 항을 놓칠 수 있다. 식은 논문에서 다루는 state-path adjustment를 설명하는 일반 체인룰 유도. https://arxiv.org/html/2405.14719 §3.

[실험] 6년 시간별 전력가격의 앞 80%를 train, 뒤 20%를 test. 계획창 48시간, train 약 42,000 subtask, test 약 10,000시간(약 14개월), 5회 훈련. DFF 8 epoch, 일반 RMSE(2S) 및 단일단계 DFL 50 epoch까지 돌려 계산량 차이를 일부 조정했다. DFF 한 epoch가 DFL의 약 5배, 대략 200만 planning 문제/epoch. 동일 wall clock의 엄밀한 실험은 아니라고 구분한다.

| 결과 | 저자 보고 |
|---|---|
| 배터리 | DFF의 평균 상대 regret이 가장 좋은 대안인 일반 회귀+다단계(2S M)보다 6.7% 낮음 |
| 단일단계 DFL 대 2S | 2S 방식들이 DFL보다 우세 |
| 예측값 자체 | DFF의 시계열은 실제 가격과 스케일 및 모양이 크게 다름; 정밀 MAE/MSE 수치 not found |
| 포트폴리오 | 5개 지수, 지평 7일, 과거창 21일, 1.4k 학습 subtask, 126일 test, 15회 반복; DFF 평균 개선 추세이나 분산 큼 |

출처 §4–5 https://arxiv.org/html/2405.14719 . 특히 마지막 결과는 예측력이 약하고 상태 연결성이 약한 문제에서 안정성이 제한됨을 보여준다. 연속 convex 계열 문제와 달리 TAKT의 사건·정수 배차·BOM 임계에서는 미분 가능한 O와 F를 확보했다는 근거는 not found. DFF의 전체 역전파를 첫 구현으로 채택하지 말고 rolling replay에서 실제 상태 경로를 평가하는 구조만 가져온다.

### 4.2 현실적인 대안: loss tuning, 미분 불가능한 엔진과 기존 최적화기 유지

Ruben Smets, Jean-François Toubeau, Mihaly Dolanyi, Kenneth Bruninx, Erik Delarue, Value-oriented price forecasting for arbitrage strategies of Energy Storage Systems through loss function tuning, Energy 333, 2025, https://www.sciencedirect.com/science/article/pii/S0360544225027549 ; 저자 working paper (2023) https://www.mech.kuleuven.be/en/tme/research/energy-systems-integration-modeling/pdf-publications/wp-esim2023-8 .

[방법/실험] 여러 손실 함수의 파라미터를 이용해 예측기를 훈련하고, 최적화 후 얻는 실제 운용 가치를 모델 선택 기준으로 삼는다. 벨기에 시장의 실제 가격 사례에서 서로 다른 에너지 저장 설정의 out-of-sample 이익이 기존 정확도 기준 대비 13–176% 증가했다고 보고한다. 이익의 상대 증가율이며 regret 감소율이나 비용 절감률이 아니다. 절대 수익이 작으면 상대 증가율이 커질 수 있다. 정확한 쌍별 MAE와 비용 수치: not found. 최종 출판사 본문 접근은 실패했고, 2023 저자 공개본 및 출판사 초록을 읽었다.

[제안] TAKT는 미분 불가능한 DES를 억지로 differentiable simulator로 다시 만들기보다, 학습 손실의 후보를 사전 정의하고 validation seed에서 고정 장부로 고르는 방법을 저비용 팔로 추가할 수 있다. 예시:

$$
L_{\lambda,\gamma}=\frac1M\sum_{ij\in M} \omega_{ij}(\lambda)|\hat T_{ij}-T_{ij}|^\gamma,\qquad
\lambda^*=\arg\min_{\lambda\in\Lambda} \overline{C}^{val}_{full}(\theta_\lambda)
$$

T 단위 tick, gamma>0, omega는 현재 공개된 slack·BOM 동시부족에서 산출한 무차원 가중치, Lambda는 미리 정한 유한 후보 집합, 모델 선택은 기존 서비스·법적·물리적 제약을 통과한 후보에만 적용한다. 다른 gamma끼리 손실 절대값을 직접 비교하지 않고 동일 비용 ledger로 고른다. 이 식은 원 논문 손실의 복제가 아니라 TAKT용 제안이다. 미래 실현값으로 weight를 추론 입력에 넣지 않으며 test seed로 lambda를 고르지 않는다. 고정된 학습시간, validation replay 횟수 및 추론시간을 양쪽에 부과한다.

Petros Ellinas, Vassilis Kekatos, Georgios Tsaousoglou, Decision-focused learning under decision dependent uncertainty for power systems with price-responsive demand, Electric Power Systems Research 235:110665, 2024, https://doi.org/10.1016/j.epsr.2024.110665 . [방법/초록] 실제 가격에 반응하는 수요가 있기 때문에 예측과 결정이 실제 수요에 영향을 주는 문제를 Bayesian optimization으로 다뤘다. 기존 dispatch 알고리즘을 바꾸지 않고 비용이 감소했다고 보고한다. 정확한 비용 감소율: not found. TAKT에서도 행동이 도크 대기·재고·라인 정지라는 내생 결과를 바꾸지만, 외부 작지 수요 자체를 가격반응처럼 바꿀 이유는 없다. 외생 trace를 공통으로 고정하되 내생 대기까지 강제로 동일하게 만들지 않는다.

### 4.3 2026년 실데이터 기반 배터리 시험: SPO+와 DBB의 우열도 다름

Nasser Alkhulaifi, Ismail Gokay Dogan, Timothy R. Cargan, Alexander L. Bowler, Direnc Pekaslan, Nicholas J. Watson, Isaac Triguero, Decision-Focused Learning Enhanced by Automated Feature Engineering for Energy Storage Optimisation, Expert Systems with Applications 302:130554, 2026-03-15 (online 2025-11-26). https://doi.org/10.1016/j.eswa.2025.130554 ; https://eprints.whiterose.ac.uk/id/eprint/238066/ ; 공개 본문 https://eprints.whiterose.ac.uk/id/eprint/238066/1/DecisionFocusedLearning.pdf . 대학 저장소와 출판사 본문 검색 발췌 확인.

[실험] UK 단일 건물의 55일 실제 자료에 기반해 14일 시험 기간, 10번 독립 run 평균의 일일 regret을 보고한다(Table 5). AFE는 automated feature engineering, PTO는 분리형 예측 후 최적화, DBB는 black-box differentiation.

| 학습 | AFE 없음 평균 regret (GBP/일) | AFE 있음 평균 regret (GBP/일) |
|---|---:|---:|
| PTO | 0.2539 | 0.2046 |
| SPO+ | 0.1543 | 0.0672 |
| DBB | 0.3187 | 0.2458 |

regret은 실제 가격·수요를 아는 최적 battery schedule 대비 추가 전력비. AFE를 동일하게 켠 SPO+는 PTO 대비 절대 0.1374 GBP/일, 상대 67.16% regret 감소(출판사 보고). 반면 DBB는 PTO보다 나쁘다. 개별 가격/수요 예측 MAE/MSE와 위 regret의 정확한 쌍 및 원 데이터 전체 공개 여부: not found(출판사 직접 열기 제한). 단일 건물·짧은 시험, 여러 변형 간의 차이로 제조물류에 같은 개선율을 가정할 수 없다. 근거 위 DOI 및 대학 아카이브.

[제안] MSE와 SPO+의 입력 특징을 완전히 맞춘 비교와, 도크·동시 BOM 결손·자원 가용성을 추가한 특징의 효과를 분리할 것. AFE를 DFL 팔에만 주면 학습손실 효과를 식별할 수 없다. 또한 DFL은 하나의 모델군이 아니며 DBB가 실패했다고 SPO+도 실패하는 것은 아니고 그 역도 아니다.

### 4.4 확률 시나리오가 필요한 경우

Dimitris Bertsimas, Christopher McCord, Bradley Sturt, Dynamic optimization with side information, European Journal of Operational Research 304(2):634–651, 2023, https://doi.org/10.1016/j.ejor.2022.03.030 . [정리/방법, 초록] kNN·커널·random forest로 데이터 기반 불확실성 집합의 중요도를 가중하는 다단계 robust optimization, 조건부 점근 최적성 및 선형 결정 규칙 근사를 제시한다. 이는 DFL이 반드시 점 예측을 왜곡해야 한다는 뜻이 아니다.

[제안] 같은 checkpoint의 K개 외생 시나리오에서 동일 행동의 평균 비용을 평가하는 baseline을 둘 수 있다.

$$
\hat J(a\mid s)=\sum_{k=1}^K p_k(s)J(a,\omega_k),\quad p_k\ge0,\quad\sum p_k=1.
$$

p는 train/validation에서 적합한 무차원 확률, J는 기존 비용. K가 늘면 재실행 비용이 커지고, 이를 동일한 추론 budget으로 비교해야 한다. 실제 29대 시뮬레이터의 K에 따른 시간 및 regret 곡선: not found. 단일 실현 비용을 맞히는 것, 확률분포 추정, DFL 점수 학습을 서로 다른 팔로 명명한다.

## 5. ML 방법: 원래 SPO+를 넘어 순위 학습과 해석 가능한 결정 분할

### 5.1 최소 공식(기존 보고서의 반복이 아니라 전이 조건 확인)

기초 논문 Adam N. Elmachtoub, Paul Grigas (2022), Management Science 68(1):9–26, https://pubsonline.informs.org/doi/10.1287/mnsc.2020.3922 ; https://arxiv.org/abs/1710.08005 . Adam N. Elmachtoub, Jason Cheuk Nam Liang, Ryan McNellis (2020), ICML, PMLR 119:2858–2867, https://proceedings.mlr.press/v119/elmachtoub20a.html . 기존 조사에서 검증된 원문을 읽은 것으로 확인했으며 여기서는 기호를 일치시키고 이웃 분야 방법을 추가한다.

[확립] 최소화, 동일 S, w_c=w*(c), w_h=w*(ĉ)에서 ĉ^T(w_h-w_c)<=0이다. 그래서

$$
\begin{aligned}
\ell_{SPO}(\hat c,c)&=c^\top(w_h-w_c)\\
&=(c-2\hat c)^\top(w_h-w_c)+2\hat c^\top(w_h-w_c)\\
&\le \max_{w\in S}(c-2\hat c)^\top(w-w_c)\\
&=\ell_{SPO+}(\hat c,c).
\end{aligned}
$$

$$
\ell_{SPO+}=-z^*(2\hat c-c)+2\hat c^\top w_c-z^*(c),\quad
g=2[w_c-w^*(2\hat c-c)]\in\partial_{\hat c}\ell_{SPO+}.
$$

SPO+는 ĉ에서 affine 함수 최대값으로 볼록이며 실제 결정 regret의 상계다. 동률에 강건한 원 SPO는 예측 최적해 중 가장 큰 실제 비용을 쓰지만 실험에서는 deterministic tie-break로 구현한 oracle regret을 명시한다. c와 ĉ 단위 비용, w는 무차원 선택 또는 동일 물리량 단위에 따른 결정량, 내적 단위 비용. 신경망 파라미터 전체에 대한 볼록성은 보장하지 않는다. 2ĉ−c가 음수가 될 수 있으므로 Dijkstra만으로는 일반 그래프에서 안전하지 않다. 이 선형 계수 모델의 조건부 일관성을 임의 상태 의존 제약이나 실제 시간의 변화에 대한 보장으로 확대하지 않는다. https://arxiv.org/abs/1710.08005 .

SPOT의 leaf L에서 동일 S를 가정할 경우 leaf의 최적 예측 평균 μ_L=(1/|L|)Σ c_i. split의 regret score:

$$
|L|z^*(\mu_L)+|R|z^*(\mu_R)-\sum_{i\in L\cup R}z_i^*(c_i).
$$

CART는 leaf 안의 제곱 오차를 비교하는 데 반해 SPOT는 결정 비용을 비교한다. 각 state마다 feasible mask가 다를 때 위 공통 S 등식은 그대로 성립하지 않는다. 개별 S_i를 호출하는 분할 loss나 동일 action schema별 트리를 별도 시험한다. 트리의 분할을 실제 인과효과나 축하중 법규로 해석하지 않는다. https://proceedings.mlr.press/v119/elmachtoub20a.html .

### 5.2 2022년의 학습순위 관점: 비선형 평가와 시간예산

Jayanta Mandi, Víctor Bucarey, Maxime Mulamba Ke Tchomba, Tias Guns, Decision-Focused Learning: Through the Lens of Learning to Rank, ICML 2022, PMLR 162:14935–14947. https://proceedings.mlr.press/v162/mandi22a.html ; https://arxiv.org/abs/2112.03609 .

[방법] 선형 계수의 정확한 회귀에 한정되지 않고 feasible solution 집합 안의 순위를 맞추는 pointwise, pairwise, listwise 손실을 제시한다. 평가할 solution subset을 제어하여 oracle 비용을 제한할 수 있다. 원 논문 초록에서 경쟁력 있는 regret 및 제한된 subset의 효과를 보고하지만 각 문제의 정확한 시간–regret 값은 이번 조사에서 추출하지 않았다: not found.

[제안] 전체 장부 J(a)가 비선형이거나 시뮬레이터만 평가할 수 있는 경우, 고정 A_i에 대해 실제 J_i(a)<J_i(b)인 pair에 다음 손실을 사용할 수 있다.

$$
\ell_{pair}=\frac{1}{N_p}\sum_{i,a,b:J_i(a)<J_i(b)}
\omega_{iab}\log\{1+\exp[(\hat J_i(a)-\hat J_i(b))/s]\},
\qquad
\omega_{iab}=|J_i(b)-J_i(a)|/s.
$$

N_p는 사용한 pair의 수, s>0은 훈련에서 고정한 비용 스케일. loss 무차원. tie는 별도 처리, pair의 양쪽에 실제 동일 조건 비용이 필요하다. 비용 큰 순위 실수를 크게 벌하는 설계이며 위 논문 pairwise loss와 동일 구현이라는 주장은 하지 않는다. 새로운 공동 행동이 후보집합에 빠지면 좋은 순위 예측도 이를 구할 수 없고, train에서 좋은 subset이 test에서도 좋은 것을 보장하지 않는다. 후보 coverage, 최선 해 발견률, regret을 따로 남긴다.

### 5.3 현실적인 모델 계층

| 조건 | 적용 | 하지 말 것 |
|---|---|---|
| 알려진 제약, 비용 선형 | SPO+ oracle, MSE/MAE 동일 특징/모델 | 법규 완화, solver 차이 섞기 |
| 비선형 전체 비용 | 공동 plan 단위 비용 또는 §5.2 직접 순위 loss | 각 트럭 가치 단순합을 실제 비용으로 단정 |
| 예측 시간이 시간창·운전시간 제약에 들어감 | 독립 ETA head, 보수적 planning, 정차별 현행 검증 및 재계획 | 왜곡된 DFL 점수를 실제 시간이라 주장 |
| 다단계, 불연속 상태 | validation loss tuning / rolling replay, 후속 정책 고정 | 단일단계 regret 개선을 전체 지평 개선으로 일반화 |
| 설명 가능성이 중요 | 동일 깊이 CART/SPOT, 비용 기여량 표시 | tree split을 인과/물리 법칙으로 읽기 |
| 외생 분포 변화 | 확률 시나리오·별도 강건 팔 | 테스트 시드로 재적합 |

위는 제안 매핑이다. 근거: https://doi.org/10.1287/mnsc.2020.3922 ; https://proceedings.mlr.press/v119/elmachtoub20a.html ; https://proceedings.mlr.press/v162/mandi22a.html ; https://arxiv.org/html/2405.14719 ; https://doi.org/10.1016/j.ejor.2022.03.030 .

## 6. 시변 최단경로와 공개 자료: 합성 격자 다음 단계

### 6.1 실제 도로 속도를 이용한 경로 알고리즘 검증

Jannis Blauth, Stephan Held, Dirk Müller, Niklas Schlomberg, Vera Traub, Thorben Tröbst, Jens Vygen, Vehicle routing with time-dependent travel times: Theory, practice, and benchmarks, Discrete Optimization 53:100848, 2024, https://doi.org/10.1016/j.disopt.2024.100848 ; 저자 공개본 초록 https://arxiv.org/abs/2205.00889 ; 자료 https://doi.org/10.60507/FK2/X22BKR .

[방법/초록] 출발시각에 따라 달라지는 piecewise-linear arrival time function, 경로 삽입·삭제·스케줄의 빠른 갱신을 연구한다. 데이터는 OpenStreetMap과 Uber Movement 속도 기반이며 실제 도로 속도를 고려한 routing 검증이다. 보관소의 CC BY-NC 4.0 조건과 원자료 ODbL 및 Uber 라이선스를 확인하고 상업 활용 가능성을 별도 검토해야 한다. 보관소에서 보고한 git revision 1306f4b22a5ecf3307ed, 2024-09-20 V1, 압축파일 5,452,745,131 bytes, MD5 8577cdadb01da914d879b89b536e3496. 출처 https://bonndata.uni-bonn.de/catalog/datasets/10.60507/FK2/X22BKR/ ; https://bonndata.uni-bonn.de/catalog/exports/5879/ddi-codebook.html . 이번에는 전체 파일을 다운로드하지 않았다.

[정의] 간선 e=(u,v)의 주행시간 tau_e(t)>=0, 도착 함수 A_e(t)=t+tau_e(t). FIFO 조건은 t_1<=t_2이면 A_e(t_1)<=A_e(t_2)이다. 정차 순서 v_k에서 도착 시각 t_k, 시간창 하한 l_k, 서비스시간 s_k, 서비스 시작 b_k=max(t_k,l_k), 다음 도착 t_{k+1}=A_{(v_k,v_{k+1})}(b_k+s_k). 시간창 상한은 b_k<=u_k(기존 서비스 시작 정의인 경우). 모두 동일 시간 단위. 경로 이동함수의 합성이 출발시각에 따라 변하며, 시간 예측에 비물리적인 순위 값을 넣으면 이 검사와 분리되지 않을 수 있다. 출처 https://arxiv.org/abs/2205.00889 ; 대회 시간창 정의 https://ortec.github.io/euro-neurips-vrp-2022/ . FIFO는 실제 관측 속도가 항상 만족한다는 단정이 아니라 time-dependent oracle의 모델링 조건이다. 장시간 휴게, 적재 순서·축하중 및 공장 BOM 비용은 별도 검사한다.

[제안] 정차 사이 이동시간 예측기 검증을 경로의 경제 가치 학습과 분리한다. 시변 최단경로에서 실제 arrival function으로 test oracle을 평가하고, DFL 시간 head를 쓰더라도 음수 이동시간과 FIFO 위반 등 물리적 오류는 별도 검사한다. 이 공개 데이터가 당시 정보 및 미래 실현 속도가 분리된 완전한 감독 train/test 파일이라는 근거: not found.

### 6.2 데이터와 재현 코드의 역할 구분

| 자료(저자/연도/출처) | 얻을 수 있는 것 | 고정 split/제한 |
|---|---|---|
| Transportation Networks for Research (Bar-Gera TNTP 후속 저장소) https://github.com/bstabler/TransportationNetworks | 방향 도로 링크, free-flow time, 용량, OD 수요와 교통배정 benchmark. Berlin/Munich/Sioux Falls 등을 포함 | 정적 도로 그래프에서 최단경로 단위시험. 실제 시점별 실현 주행시간 labels/공식 supervised split not found |
| Blauth et al., 2024, Discrete Optimization https://doi.org/10.60507/FK2/X22BKR ; https://gitlab.com/muelleratorunibonnde/vrptdt-benchmark | 시변 도착시간 함수·VRP 사례 및 해 | V1 snapshot 고정, 도시/인스턴스 분리 제안; 실제 시간별 원시 train/test 분할 not found; NC 라이선스 |
| ORTEC EURO Meets NeurIPS 2022 https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://ortec.github.io/euro-neurips-vrp-2022/ | 실제 도로 주행시간 OD 행렬, dynamic VRPTW 인스턴스 생성기 및 evaluator | 원 대회 설정과 seed 고정. 행렬은 최단경로 간선별 시계열 지도 라벨이 아님 |
| Baty et al., 2024, Transportation Science https://github.com/tumBAIS/euro-meets-neurips-2022 | 교사 생성·학습·PC-HGS 평가 코드, instance files, MIT 표기 | training/master_experiments.sh, evaluation/master_validation.sh, master_test.sh. Slurm 환경 가정, C++20/CMake>=3.14. 정확한 seed 숫자 manifest 파일 내용 not found; 재현 전 저장소 파일 자체를 고정할 것 |
| Elmachtoub et al., 2023–2025, arXiv https://github.com/yzhao3685/StocContextualOpti ; https://arxiv.org/abs/2304.06833 | newsvendor/통계적 오지정 통제 비교 코드 | 논문의 seed 500 반복, 정확한 파일별 seed 목록 not found |
| Mandi et al., 2022, ICML https://proceedings.mlr.press/v162/mandi22a.html | 순위 손실 정의와 논문 실험 | 공개 학습 결과/정확한 split 파일 및 코드 실행 not found |
| 기존 일반 보고서에 기록된 합성 shortest path와 Warcraft https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X015/webgpt.md | 손실 및 solver 구현 검증용 기존 기준 | 그대로 유지; 기존 보고서의 원문 데이터/고정 split caveat 참조. 새로 실행하지 않음 |

TNTP의 링크 비용 함수는 README의 t_e=t_e^0[1+B_e(f_e/K_e)^{p_e}], t_e^0=free-flow time, f_e=흐름, K_e=용량(같은 흐름 단위), B_e와 p_e 무차원. 이는 교통배정의 비용 함수이지 관측된 실제 트럭 주행시간의 지도 라벨은 아니다. 본 프로젝트에 B_e, p_e를 그대로 넣는 교통 보정은 하지 않는다. 출처 https://github.com/bstabler/TransportationNetworks .

공개 실제 도로망과 OD 행렬은 찾았으나 모든 후보에 대한 실제 운송시간과 조립 생산가치, 트랙터/트레일러/적재, 매 정차 검증 및 결정 시점의 정보 공개 이력이 함께 있는 29대 제조 인바운드 감독 데이터: not found.

[제안] 공개 자료에서 사용하는 train/validation/test 프로토콜은 다음 세 가지를 구분한다.
1. 기존 합성 격자: 구조를 만드는 seed와 표본을 만드는 seed를 분리, 동일 구조 조건에서 train/validation/test 표본 고정. 기존 보고서 기준 유지.
2. TNTP/BonnTour: 그래프 고정 상태에서 후보 OD 및 출발시각 그룹 분리; 같은 시각·경로의 역복제 누출 방지. 도시 전체 holdout을 별도의 전이 팔로 설정한다. 단, 공개 데이터에 실제 시간 분리 관측값이 없다면 시나리오 생성 실험이라고 표시한다.
3. ORTEC: 공식 controller 및 대회 동적 instance 설정, 기존 validation scripts를 먼저 실행하고 test를 마지막에 실행한다. 저장소 commit, seed manifest, 코드·자료 hash, solver 버전을 잠근다. 동일 대회 baseline을 그대로 재현하지 않은 경우 별도 결과로 표기한다.

## 7. 2021–2026의 연구 흐름과 전이 가능성 종합

| 연도 | 인접 분야의 진전 | 근거의 수준/제한 | 출처 |
|---|---|---|---|
| 2021 | 관측 데이터 기반 제약된 처방 정책의 인과적 식별/평가 | 이진 처치 정리; 공유 배차로의 직접 전이 없음 | https://doi.org/10.3982/ECTA15732 |
| 2022 | 뉴스벤더 통합 추정 및 서비스 수준 과적합 분석; ML 순위 기반 DFL | 특정 모델/실험 | https://doi.org/10.1016/j.ejor.2021.08.013 ; https://doi.org/10.1016/j.ijpe.2022.108509 ; https://proceedings.mlr.press/v162/mandi22a.html |
| 2023 | side information 기반 다단계 robust 최적화 및 ETO/IEO/SAA 비교 | 정칙성 하의 정리; 이산 배차로 증명 확대 불가 | https://doi.org/10.1016/j.ejor.2022.03.030 ; https://arxiv.org/abs/2304.06833 |
| 2024 | 동적 배송의 감독 구조학습+조합최적화; 다단계 DFF; 시간 의존 도로 경로 | 배송/배터리 실험 및 프리프린트, 물리 벤치마크 | https://doi.org/10.1287/trsc.2023.0107 ; https://arxiv.org/html/2405.14719 ; https://doi.org/10.1016/j.disopt.2024.100848 |
| 2025 | 오지정의 정도에 따른 finite-sample regret 분석, rolling loss tuning | 정리와 분야별 실험 | https://proceedings.mlr.press/v258/elmachtoub25a.html ; https://www.sciencedirect.com/science/article/pii/S0360544225027549 |
| 2026 | 실제 건물 BESS의 소표본 SPO+·AFE 비교, 강건 동적 배송 | 특정 데이터 및 corrected proof; 독립 TAKT 검증 아님 | https://doi.org/10.1016/j.eswa.2025.130554 ; https://doi.org/10.1016/j.ejor.2026.09.028 |

[확립] 목적함수에 따른 결정 regret과 예측 오차가 다른 척도이고, 특정 선형 계수 문제에서 SPO+가 상계를 제공한다. [관행] rolling control은 관측 갱신 시마다 다시 계획하는 구조, 동적 배송은 현재 정보와 오프라인 미래교사를 분리하는 구조를 사용한다. [논쟁/미해결] DFL이 충분한 표본의 잘 지정된 예측기를 항상 이기는가, 한 단계 개선이 누적될까, 의도적으로 왜곡된 점 예측이 새 제약에서도 좋은가: 일반 보장은 없다. 2025 통계 연구와 2024 다단계 연구가 이 반대 가능성을 보여준다. https://proceedings.mlr.press/v258/elmachtoub25a.html ; https://arxiv.org/html/2405.14719 .

## 8. 이번 채팅의 독립 실행: 29×29 공동 배정에서 MSE와 SPO+ 비교

**중요: 실제 TAKT 판이 아닌 명시적 대안 모형.** 실제 29대 차량의 운송 시간, 물리 적재, 비용 장부 또는 서비스 성과를 재현하지 않는다. 일반 보고서의 두 경로 예시와 달리 여기서는 29개의 가상 트럭에 29개 가상 작업을 각각 한 번 배정하는 bipartite matching의 공유 작업 제약을 넣었다. 목적은 misspecification/shift가 같은 optimizer에서 DFL 우위의 방향을 뒤집을 수 있는지 작은 실험으로 확인하는 것이다. 숫자는 직접 실행한 합성 실험 결과이고 외부 논문 값이 아니다. 방법 출처 https://doi.org/10.1287/mnsc.2020.3922 ; 알고리즘 API https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linear_sum_assignment.html .

### 8.1 모형과 사전 선택한 조건

29행(가상 트럭)×29열(가상 작업)의 각 조합에서 x1,x2~U(0,1), eps~N(0,0.15^2), 라벨 c=10+4x1+16x2^p+eps. 특징과 p는 합성 생성 규칙이며 비용은 임의 단위(실제 tick이나 화폐가 아님). p=1이면 잘 지정된 선형 조건, p=4이면 비선형 비용을 선형 모델로 적합하는 오지정 조건. 동일한 c 데이터와 특징을 두 학습 방법이 공유한다.

$$
\min_w\sum_{r=1}^{29}\sum_{j=1}^{29}c_{rj}w_{rj},\quad
\sum_jw_{rj}=1,\ \sum_rw_{rj}=1,\ w_{rj}\in\{0,1\}.
$$

양 팔은 동일한 SciPy linear_sum_assignment와 같은 29×29 후보를 사용한다. 학습 seed 15100–15199(100개 행렬), 시험 seed 15300–15369(70개 행렬), 훈련/시험 서로소. 각 seed에 841개 비용 성분, 모든 후보가 관측 가능한 합성 문제. 같은 시험 seed의 p=4와 p=1을 OOD stress에 사용하되 p를 바꾸는 것은 명시적 대체 데이터 생성 시험이지 TAKT 외생 수요를 바꾼 것이 아니다.

MSE는 절편과 두 기울기를 least squares로 푼다. SPO+는 동일 선형 예측을 쓰되 배정에서 모든 후보에 같은 절편은 결정에 영향이 없으므로 MSE 절편을 공유하고, 두 기울기만 [0,30] 범위에서 Powell로 최대 120 목적함수 평가를 허용했다. 이 제한은 이 실험에서 임의로 정한 값이다. 실제 실행에서 두 SPO+ fit 모두 120번을 소비하여 solver success=False였다(예산 종료, 최적 학습 해로 주장하지 않음). MSE는 폐형식 수치해, SPO+는 반복 최적화이므로 실제 사용 시간이 다르다. 동일 inference optimizer, 동일 oracle 호출당 비용, 같은 29×29 문제; 학습은 동일 기계에서 모두 1초 미만이지만 **학습 wall-clock cap을 엄밀히 동일하게 강제한 시험은 아니다**. validation set은 없는 고정 실험이며 test로 파라미터를 선택하지 않았다. 실제 프로젝트의 예산 매칭·독립 학습 초기화 반복을 대신할 수 없다.

### 8.2 결과

단위: MAE 및 비용은 합성 비용, MSE는 그 제곱, regret은 한 공동 결정(29개 배정)의 비용 초과, 정규화 regret은 70개 행렬의 regret 합/실제 최적비용 합 ×100%. 각 모델의 test 행렬은 같은 seed이다. 값은 아래 코드 실행에서 얻은 수치를 반올림했다.

| 학습 → 시험 | 방법 | test MAE | test MSE | 실제 배정 총비용 평균 | regret 평균 | normalized regret |
|---|---|---:|---:|---:|---:|---:|
| p=1 → p=1 | MSE | 0.1202 | 0.02267 | 356.2166 | 0.1434 | 0.04028% |
| p=1 → p=1 | SPO+ | 0.1321 | 0.02730 | 356.2298 | 0.1567 | 0.04401% |
| p=4 → p=4 | MSE | 1.7921 | 4.5565 | 319.8636 | 14.2130 | 4.65007% |
| p=4 → p=4 | SPO+ | 5.8183 | 46.8837 | 308.4694 | 2.8188 | 0.92223% |
| p=4 → p=1 (OOD) | MSE | 4.7978 | 23.9222 | 356.6105 | 0.5374 | 0.15092% |
| p=4 → p=1 (OOD) | SPO+ | 3.2358 | 14.6234 | 382.9689 | 26.8958 | 7.55344% |

| 조건 | SPO+−MSE paired regret 평균 | seed별 차의 SE | 해석 |
|---|---:|---:|---|
| 잘 지정 | +0.01326 | 0.01274 | 작고 방향 불확실, 우위 없음 |
| 오지정 | −11.39415 | 0.40605 | 예측 MSE 악화에도 regret 감소 |
| OOD | +26.35841 | 0.95663 | MSE는 오히려 개선됐지만 결정 실패 |

SE=sd(D_s)/sqrt(70), D_s=regret_SPO+,s−regret_MSE,s, 단위 비용/결정. 독립 시드 기반 기술 통계이며 여러 실험 조건과 학습 반복을 고려한 사전등록 검정은 아니다. p=4의 동일분포에서 regret 감소는 약 80.2% 상대 감소, 실제 총비용 평균은 약 3.56% 감소이다. 원래 비용은 동일하고 실제 선택이 바뀐 결과이다. OOD에서는 절대적인 예측오차가 낮더라도 상대 비용 순서가 잘못 맞춰진다. 이는 2025년 오지정 연구와 일관되는 사례이지 그 정리의 이산문제 증명은 아니다.

| 훈련 조건 | MSE 계수 (절편,b1,b2) | SPO+ 계수 | 학습 경과초 MSE / SPO+ |
|---|---|---|---|
| p=1 | (10.00066, 3.99910, 15.99997) | (10.00066, 3.91326, 15.96002) | 0.0060 / 0.3919 |
| p=4 | (6.79373, 4.05007, 12.75029) | (6.79373, 16.19949, 11.51137) | 0.0034 / 0.3714 |

시간은 이번 container 측정이며 CPU/라이브러리 환경에서 달라진다. 모든 경우 assignment의 행/열 유일성 조건은 충족되지만 법규·적재·정차 후 재검사·OTIF가 없는 모형이므로 법적/물리적 위반 0이나 서비스 통과라는 의미로 사용하지 않는다.

### 8.3 실행 코드(재현용, 실제 사용한 코드의 정리)

~~~python
import numpy as np
from scipy.optimize import linear_sum_assignment, minimize
import time

K = 29
TRAIN = range(15100, 15200)
TEST = range(15300, 15370)

def data(seeds, mode):
    X, Y = [], []
    for seed in seeds:
        r = np.random.default_rng(seed)
        x = r.uniform(0, 1, (K, K, 2))
        e = r.normal(0, 0.15, (K, K))
        c = 10 + 4*x[:,:,0] + 16*x[:,:,1]**(
            1 if mode == 'linear' else 4) + e
        X.append(x)
        Y.append(c)
    return np.array(X), np.array(Y)

def ass(C):
    i, j = linear_sum_assignment(C)
    return C[i,j].sum(), j

def pred(X, b):
    return b[0] + X @ b[1:]

def train(X, C):
    t = time.perf_counter()
    b = np.linalg.lstsq(
        np.c_[np.ones(C.size), X.reshape(-1,2)],
        C.ravel(), rcond=None)[0]
    tm = time.perf_counter()-t
    t = time.perf_counter()
    sols = np.array([ass(c)[1] for c in C])
    opt = np.array([ass(c)[0] for c in C])
    idx = np.arange(K)
    calls = 0
    def obj(v):
        nonlocal calls
        calls += 1
        h = pred(X, np.r_[b[0], v])
        return np.mean([
            2*h[i,idx,sols[i]].sum()-opt[i]
            -ass(2*h[i]-C[i])[0]
            for i in range(len(C))])/K
    fit = minimize(obj, b[1:], method='Powell',
                   bounds=[(0,30),(0,30)],
                   options={'maxfev':120,'xtol':1e-5,'ftol':1e-8})
    return b, np.r_[b[0],fit.x], tm, time.perf_counter()-t, calls, fit.success

for m in ['linear','nonlinear']:
    x,c = data(TRAIN,m)
    b,d,tm,td,calls,succ = train(x,c)
    print(m,b,d,tm,td,calls,succ)
    for testmode in ([m] if m=='linear' else [m,'linear']):
        xt,ct = data(TEST,testmode)
        oracle = np.array([ass(ci)[0] for ci in ct])
        out = []
        for name,coef in [('MSE',b),('SPO+',d)]:
            ht = pred(xt,coef)
            chosen = np.array([
                ct[i,np.arange(K),ass(h)[1]].sum()
                for i,h in enumerate(ht)])
            reg = chosen-oracle
            out.append(reg)
            print(testmode,name,
                  np.mean(abs(ht-ct)), np.mean((ht-ct)**2),
                  chosen.mean(),reg.mean(),reg.sum()/oracle.sum())
        dd=out[1]-out[0]
        print('paired delta',dd.mean(),dd.std(ddof=1)/np.sqrt(len(dd)))
~~~

실행 명령 OPENBLAS_NUM_THREADS=1 python /tmp/x015_adj_demo.py. 코드가 생성하는 합성 자료만 이용했다. 원 논문과 유사한 SPO+ 수식 구현이며 외부 논문 결과를 복제했다고 주장하지 않는다. 실제 원시 시뮬레이터나 GitHub의 다른 파일을 수정하지 않았다.

## 9. 실제 29대 TAKT 실험에 추가할 검증 — 기존 계획에 대한 차분

[실행 상태] not found / NOT RUN. §8은 29개 배정 자원이라는 차원만 같은 별개의 실험이다. 실제 29대 판을 돌리는 데 필요한 실행기, 잠근 판정 계약, 학습/검증/미관측 시험 seed manifest, 후보 전체 시간 및 기존 비용 라벨을 확보하지 못했다. 기존 일반 보고서의 사전등록안 §7 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X015/webgpt.md 와 프로젝트 체크리스트 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md 를 유지한다. 이웃 분야 조사로 변경하거나 추가할 부분만 아래에 적는다.

### 9.1 고정 비교와 보조 팔

| 팔 | 특징/모델 | 학습 또는 선택 loss | 목적 |
|---|---|---|---|
| P0 | 현재 규칙 | 기존 | 실제 운영 기준, 공통 optimizer 연구와 별도 |
| P1 | 공통 특징, 공통 용량 | MAE | 예측 중심 기준 |
| P2 | 동일 | MSE | 예측 중심 주 비교 |
| D1 | 동일 | SPO+ | DFL 효과 주 비교 |
| D2 | CART와 같은 깊이 | SPOT | 해석가능 비교 |
| D3 | P2와 동일 모델 | 비용가중/quantile, validation loss tuning | 미분 없이 비용 정합 |
| D4 | 동일 후보 subset | 비용가중 pairwise 순위 | 비선형 비용/계산량 통제 |
| A1 | 비선형 특징 추가 | MSE/SPO+ 둘 다 | 오지정 자체를 고칠 때 손실 효과 |
| A2 | 동일 기준 모델 | 강건 시나리오/rolling 평가 | 별도 전이 보조 시험 |

시간 head는 물리량으로 보정한 공통 모델, 비용 head는 의사결정 점수로 분리하는 1차 실험을 우선한다. 시간 자체 DFL은 같은 optimizer와 제약 인터페이스를 쓰는 별도 팔이다. D3/D4/A1/A2는 이 보고서의 제안이며 기존 승인된 정책이 아니다. RL은 사용하지 않는다. 근거 https://arxiv.org/html/2405.14719 ; https://proceedings.mlr.press/v162/mandi22a.html ; https://www.sciencedirect.com/science/article/pii/S0360544225027549 ; https://proceedings.mlr.press/v258/elmachtoub25a.html .

train/val/test는 전체 실행 시드로 서로소인 기존 사전등록 초안(일반 보고서의 100/30/70 예시)을 사용하거나 실제 확정 manifest를 우선한다. seed 번호를 결과를 보아 변경하지 않는다. 동일 외생 수요/사건 trace를 고정하고, 행동에 의해 발생하는 내생 도크 혼잡·재고·차량 가용 상태는 자유롭게 달라지게 한다. 같은 후보 생성기, joint oracle, solver gap, CPU/GPU, 초기화 규칙, wall-clock, 평가 횟수, 실패 fallback, 물리/법적 checker, 종료 틱, 차량수·초기 상태를 동결한다. 정확한 현재 budget과 계약 margin 숫자는 not found; 실행 전 원본을 확인한다.

### 9.2 이웃 연구에서 추가된 네 가지 시험

1. **모델 오지정 층화**: 동일 모델군 내 DFL 비교, 충분한 특징을 넣은 일반 회귀와 비교, 데이터 크기에 따른 regret 곡선. 잘 지정된 구간은 통계적 calibration과 잔차 검사를 train/validation에서만 하고 시험의 하위그룹 정의도 미리 고정한다. https://proceedings.mlr.press/v258/elmachtoub25a.html .
2. **공동 제약/규모 이동**: 실제 29대 명목판을 주 시험으로 유지하고, 29대 내 혼잡과 상태 분포 이동, 다른 지역이나 대수에 대한 holdout을 명시적 스트레스 팔로 분리. 후보가 바뀌어야 하는 경우 oracle gap/feasible set도 별도 보고. https://arxiv.org/pdf/2304.00789 ; https://doi.org/10.1016/j.ejor.2026.09.028 .
3. **시간축 평가**: 같은 checkpoint의 후보 regret와 실제 닫힌 루프 지평을 별도 평가. 고정 시점 이후 차량/트레일러 가용, 재고 결손, 도크 점유, 추가 배차 및 완결 작지를 추적한다. 학습용 시뮬레이션 창은 미리 고정하고 다른 창을 validation에서만 탐색. https://arxiv.org/html/2405.14719 .
4. **반사실·제약 감사**: 교사에만 실제 미래를 사용하고 배포 특징은 공개시각을 검사. 정차마다 트랙터·트레일러·화물의 물리 검사와 시간창/법정 타이머 갱신. 미실행 행동의 라벨을 임의 채우지 않고 분기 실패·검열을 기록. https://doi.org/10.3982/ECTA15732 ; https://doi.org/10.1016/j.disopt.2024.100848 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/common/dispatch-loading.md .

### 9.3 기존 장부와 서비스 반증 계약

프로젝트 브리프에 따라 p=공장, t=틱, I_pt=현행 정지비 부과 조건(0/1), alpha_p=비용/tick, o=작지, Q_o=수량, beta_o=비용/(tick·수량), F_o=완료 tick, D_o=납기 tick, H=평가 종료 tick.

$$
C_{stop}=\sum_{p,t<H}\alpha_p I_{pt},\quad
C_{late}=\sum_{o:\,F_o\le H}\beta_o Q_o(F_o-D_o)_+,
$$

$$
C_{full}=C_{stop}+C_{late}+C_{wages}+C_{fuel}+C_{depr}+C_{inventory}+C_{other},
\quad
OTIF={\#\{o:D_o\in[0,H],o\text{ closed},F_o\le D_o\}\over
\#\{o:D_o\in[0,H]\}}.
$$

시간경계·단가·비용발생 조건은 기존 구현 그대로. OTIF는 이 프로젝트의 작지 수 기준 비율이고 분모 0 처리도 기존 계약. 기존 late 장부가 닫히지 않은 작지의 연체를 포함하지 않는다는 내부 지적이 있어 다음을 별도 진단한다.

$$
U_H=\#\{o:D_o\le H,o\text{ open}\},\quad
A_H=\sum_{o\text{ open},D_o\le H}\beta_oQ_o(H-D_o).
$$

A_H 단위 비용이지만 기존 전체 장부에 합산하지 않는다. 동일 장부를 유지하고 새로운 장부를 시험한다면 별도 명시한 팔로 분리한다. 근거 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/common/logistics-sim.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

seed s별 paired difference D^R_s=R_D,s−R_P,s (비용/결정), D^C_s=C_D,s−C_P,s (비용), D^O_s=100(OTIF_D,s−OTIF_P,s) (%p). 공통 checkpoint regret과 닫힌 루프 장부는 서로 다른 결과이다. seed를 통계 단위로 하고 동일 seed 안의 여러 후보·작지를 독립 반복으로 세지 않는다. paired CI(또는 seed-block bootstrap), 효과의 실용적 최소 기준, 주 비교 및 다중검정 방법을 선행 계약에서 결정한다. 연구 가설은 (i) regret 감소, (ii) 기존 C_full 개선, (iii) 기존 서비스 마진/OTIF, 추가 법규 위반 없음, 새 차단 작지 없음 및 물리 제약 충족이다. 하나라도 개선/계약 충족을 입증하지 못하면 채택하지 않는다. CI가 0을 포함하면 우위 입증 실패/보류, 실제 악화가 입증되면 반증으로 구분한다. 단일단계 DFL이 열세였던 배터리 사례 https://arxiv.org/html/2405.14719 및 서비스 과적합 사례 https://doi.org/10.1016/j.ijpe.2022.108509 가 이 이중 판정을 지지한다.

| 실제 29대 시험 결과 | 현재 |
|---|---|
| seed manifest, engine commit, 실제 후보 라벨 | not found |
| MAE/MSE 시간·가치, SPO+·SPOT train/test | not found / NOT RUN |
| test seed별 공동 regret 및 optimizer gap | not found / NOT RUN |
| 기존 전체 장부와 세부 항목 | not found / NOT RUN |
| 정시율, 미완료·차단 작지 | not found / NOT RUN |
| 정차별 물리 및 법규 위반 | not found / NOT RUN |
| 동일 compute budget 하 성능 | not found / NOT RUN |

### 9.4 자료 요구사항과 재현 검사

실행기 담당자에게 요청할 최소 파일은 기준 engine hash, 판/차량/작지 설정, 외생 trace hash, 기존 비용/법적 제약 계약, 시드 목록, decision-time feature schema, candidate action list와 feasible mask, checkpoint restore 검증 결과, 후보별 비용과 검열 여부, 실제 전체 판 ledger·OTIF·차단·위반 로그이다. 실제 파일명/API는 not found. 구현 전 모형 코드의 이름을 추정해 확정하지 않는다. 기존 보고서의 전체 실험 절차는 유지한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X015/webgpt.md .

## 10. 종합 결론, 조사 제한, 최종 근거 매핑

이웃 분야의 가장 강한 교훈은 '예측이 정확해질 필요가 없다'에서 끝나지 않는다. 첫째, 좋은 기준 모델이 있을 때 DFL의 이득이 작거나 사라질 수 있다. 둘째, 현재 한 결정의 최적 선택이 향후의 공유 자원 상태를 악화시킬 수 있다. 셋째, 물리 시간과 경제적 결정 점수를 같은 수치로 쓰면 실제 실행 가능성과 전이에 문제가 생길 수 있다. 넷째, 기존 optimizer를 유지하고 감독 라벨·비용가중 손실·validation replay만 바꾸는 저위험 경로도 연구 가치가 있다. 실제 TAKT에서 결론을 확정하는 것은 기존 장부의 paired 29대 판 결과뿐이다.

한계 공개: 2026 논문의 일부 출판사 본문 열기는 403/cache 오류로 실패했고, 초록/검색 발췌에서 확인 가능한 값만 썼다. arXiv 및 대학 PDF의 텍스트는 읽었으나 screenshot 요청은 캐시 오류가 발생해 그림을 육안 판독하지 않았다. 확인하지 못한 정확한 수치와 공개 seed manifest는 not found로 남겼다. 모든 저장소를 설치해 외부 연구를 복제하지 않았다. 실제 엔진을 찾지 못했으므로 실제 29대 실험 결과를 제시하지 않았다. §8의 합성 29×29 모델과 seed, 손실 기울기 제한, budget 및 추가 팔은 본 보고서에서 정한 연구상 가정이지 승인된 프로젝트 설정이 아니다. 학습 budget을 모두 동일 wall-clock으로 강제한 실험은 아니며 SPO+ fit은 예산 소진으로 비수렴 상태였다. 보고된 실험 수치는 그 조건의 관측값이다. Deep Research 미사용.

| 이 시각이 바꾸는 TAKT 항목 | 근거 URL(전체) | 판정 |
|---|---|---|
| 오프라인 교사와 온라인 공개 정보 분리, 보류 포함 공동 후보 | https://doi.org/10.1287/trsc.2023.0107 ; https://github.com/tumBAIS/euro-meets-neurips-2022 | 실험 발주 |
| 의사결정 목적의 SPO+ / SPOT를 같은 모델·solver로 비교 | https://pubsonline.informs.org/doi/10.1287/mnsc.2020.3922 ; https://proceedings.mlr.press/v119/elmachtoub20a.html | 이론/실험 근거 |
| 잘 지정된 일반 회귀와 오지정 모델을 따로 비교 | https://arxiv.org/abs/2304.06833 ; https://proceedings.mlr.press/v258/elmachtoub25a.html | 통계적 조건부 권고 |
| 정차와 다음 차량가용 상태까지 rolling replay; 단일 regret과 전체 성과 분리 | https://arxiv.org/html/2405.14719 | 실제 판 미검증 |
| 기존 optimizer 유지, 비용가중·validation loss tuning 팔 추가 | https://www.sciencedirect.com/science/article/pii/S0360544225027549 ; https://doi.org/10.1016/j.epsr.2024.110665 | 저비용 대안 |
| 비가산적 비용은 공동 라벨/순위 학습, subset coverage 검사 | https://proceedings.mlr.press/v162/mandi22a.html ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md | 설계 제안 |
| 관측 로그의 미실행 대안을 반사실 분기로 식별 | https://doi.org/10.3982/ECTA15732 | 조건부 방법론 |
| 시간 예측과 비용 점수 분리, 시변 도로/정차 후 물리 검증 | https://doi.org/10.1016/j.disopt.2024.100848 ; https://doi.org/10.60507/FK2/X22BKR ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/common/dispatch-loading.md | 제약 유지 |
| 공개 도로 자료·대회 controller로 추가 검증 | https://github.com/bstabler/TransportationNetworks ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart | 다운로드/실행 미완료 |
| 동일 특징 및 예산, OOD 별도, 강건화 효과 분리 | https://doi.org/10.1016/j.eswa.2025.130554 ; https://doi.org/10.1016/j.ejor.2026.09.028 ; https://arxiv.org/abs/2304.06833 | 조건부 권고 |
| 기존 전체 장부 및 서비스·법적/물리적 계약 불변, actual 29대 paired 반증 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X015/webgpt.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://doi.org/10.1016/j.ijpe.2022.108509 | not found / NOT RUN |
