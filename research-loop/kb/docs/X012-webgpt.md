---
id: X012-webgpt
question_id: X012
domain: logistics
source: webgpt
title: 운송 부하를 반영한 작지 투입 제어
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #12 — 트럭을 두고 경쟁하는 내부 작업을 언제 실행 가능 상태로 내보낼지 별도 제어할 필요가 있는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X012 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X012 연구 보고서 — 운송 부하를 반영한 작지 투입 제어: 반도체 WLC의 자동차 인바운드 물류 전용

- 조사일: 2026-11-28 (KST)
- 연구 질문: 배차 점수로 이미 투입된 운송 작업의 순서만 정할 것이 아니라, 공유 트럭과 생산 설비를 사용하는 내부 작업이 언제 실행 가능 상태로 들어오는지 제어할 수 있는가?
- 판정: **전용 가능, 채택은 실험 대기.** 출하 순위와 별개의 실행 허가 레버를 시험할 문헌 근거는 충분하다. 다만 반도체 연구의 성능 우위는 TAKT의 실험 결과가 아니다.
- 조사 방법: 일반 채팅에서 공개 웹 검색으로 시드 두 편, 그 원전, 반례, 후속 연구, 데이터·코드 저장소를 찾아 대조했다. Deep Research는 사용하지 않았다. 원문 표를 열 수 있는 경우 표를 우선했다. IJPR 시드의 출판사 페이지 직접 열기는 403이어서 검색에 색인된 출판사 본문·PDF의 해당 절과 표, 저자 대학의 서지 및 데이터 페이지를 읽었다. 일부 PDF 화면 확인은 실패했으므로 확인 가능한 텍스트·수치만 사용했다. 원본 모델을 실행하거나 TAKT에 정책을 구현하지 않았다.
- 근거 구분: [확립] 원전의 정의·수학적 항등식; [문헌 실험] 해당 모형에서 나온 결과; [논쟁/한계] 조건에 따라 달라지는 결과; [TAKT 제안] 이번 보고서의 새 모형·실험 설계; [not found] 이번 조사에서 직접 확인하지 못한 근거. 문헌 수치와 내부 잠정 측정 및 예시 파라미터는 섞지 않는다.

## 0. 결론과 적용 범위

**외부 수요를 조절하는 것이 아니라 내부 실행 대기열의 입구를 조절하라.** 주문 도착 → 사전 대기열 → 실행 허가 → 기존 배차/생산 규칙 → 실행 → 완료의 두 층 구조다. 반도체 WLC는 주문을 받는 일과 작업을 공장에 투입하는 일을 분리한다. 기존 배차는 투입된 작업 중 무엇을 다음에 실행할지 정한다. 이 둘을 분리해야 WLC의 효과를 측정할 수 있다. 근거: Neuner & Haeussler (2021), IJPR 59(19), 5972–5991, https://doi.org/10.1080/00207543.2020.1797208 ; Thürer et al. (2012), POM 21(5), 939–953, https://doi.org/10.1111/j.1937-5956.2011.01307.x .

권장 실험 순서는 (1) 허가 입구를 별도 계측하고 무한 한도에서 기준판과 정확히 같은 결과가 나오는지 확인, (2) 운송만 잔여 부하로 제한, (3) 생산·운송 이중 부하 제한, (4) 하류 부품 부족 및 설비 기아 방지 예외를 추가하는 것이다. 반도체 원전 알고리즘을 별도의 비교군으로 두고, TAKT 제안과 동일시하지 않는다.

특히 **운송만 제한해 미처리 물량을 숨기거나 생산을 일부러 쉬게 하여 정지 비용을 회피하는 것은 성능 개선이 아니다.** 외부 수요·납기·원래 장부·운전자 법규를 봉인하고, 미허가 대기·종료 미완료·실제 생산량을 같이 보고해야 한다.

### 0.1 내부 상황과 연구의 필요성

프로젝트 요약(2026-11-28, 내부 잠정 자료)에는 Leipzig 24,780틱, 1틱=30초, 부품 동시 충족 시 배치 시작, 주문별 release tick·quantity·due tick, 정지/지각/운송·재고 장부가 기록되어 있다. Leipzig 정지 비용 약 54%, 지각 약 32%라는 수치는 내부 측정이지 공개 공장 자료가 아니다. 29대 복귀→머무름 15짝 실험에서 정시율 +3.06%p [2.07, 4.11], 총비용 +3.27% [−2.31, 8.82]로 방향 불명, 빈 복귀 시간 감소에도 가용 차량 부족이 거의 그대로이고 도크 대기가 증가했다. 기존 결과는 판정 대기이며 WLC 결과가 아니다. 내부 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md .

이는 가설을 세울 이유이지 원인 확정은 아니다. 한정된 차량을 두고 상류의 여러 보충 요청이 동시에 경쟁한다면, 하류 완성에 아직 필요하지 않은 운송을 뒤로 미뤄 실제 긴급 운송의 선택지를 보존할 수 있는가? 반대로 허가 지연으로 도착이 늦어져 조립이 멈추는가? 본 실험은 이 두 가능성을 동시에 평가해야 한다. 이미 존재하는 내부 작지·재고 정책과 배차 규칙을 봉인한다. 원자재 재고에는 실제 lot identity가 없다는 점도 고려한다(위 내부 요약).

## 1. 수요, 실행 허가, 사전 대기열과 관측량

### 1.1 용어와 경계

| 용어 | 이 보고서의 조작적 정의 | 단위/관측 방법 |
|---|---|---|
| 외부 수요 도착·공개(external demand release) | 시드/시나리오가 발행한 원래 작지 j의 공개 시각 a_j, 수량 q_j, 납기 d_j, 품종, 목적지. 정책이 변경할 수 없다. | 주문 ID, tick, 개수 |
| 내부 실행 허가(internal execution authorization) | 외부 주문의 충족에 필요한 내부 생산 배치 또는 운송 의무를 실행 후보로 넘기는 사건 u_x. 실제 시작 s_x와 별도. | task ID, tick |
| 사전 대기열(pre-shop pool) | 이미 발생한 내부 의무 중 허가받지 않은 작업. 준비되지 않은 것과 준비되었으나 제한에 막힌 것을 분리한다. | task ID, 생성·준비·대기시간·사유·잔여량 |
| 허가된 작업 | 실행 후보, 예약, 진행 중인 작업. 선행 조건 불충족 여부를 별도 표시한다. | 상태별 건수, 잔여 시간 |
| 잔여 운송 부하 | 운송 작업 집합의 앞으로 필요한 차량 점유 시간 추정치. 빈 이동, 상차, 운행, 하차, 차량이 묶이는 대기 및 공유 순회의 중복을 반영한다. | truck-tick (차량·틱) |
| 잔여 생산 부하 | 설비군 g에서 앞으로 수행할 작업의 기계 점유량 추정치. | machine-tick (설비·틱) |
| 하류 가시 재공/완성 준비량 | 목적지·품종별 실제 사용 가능 재고, 예약 차감, 이동 중 수량, 도착예정, 상류 진행량, 하류 작업 준비량. 실제 재고와 예측량을 분리한다. | 부품 개수, 배치 수, 설비·틱, ETA |
| 전체 백로그 | 공개되었으나 충족되지 않은 외부 수요(허가 여부 불문). 미허가 내부 작업 수와는 다른 지표. | 주문 수 및 수량, 연체 수량·틱 |

사전 대기열과 투입의 문헌 근거: Neuner & Haeussler (2021), §1–3, https://www.tandfonline.com/doi/full/10.1080/00207543.2020.1797208 ; Thürer et al. (2012), §2, https://pure.rug.nl/ws/portalfiles/portal/134701334/Workload_control_and_order_release_A_lean_solution_for_make.pdf . 잔여 운송 부하 및 복합 재고 정의는 [TAKT 제안]이다.

외부 작지와 내부 작업은 일대일이 아니다. 작지 하나에 여러 부품·배치·순회가 필요하며, 한 순회가 여러 작지를 돕기도 한다. 재고 보충 요청이 기존 규칙으로 동적으로 생길 경우 그 요청은 외부 수요와 구분한다. 고정하는 것은 외부 수요 및 원래 보충 생성 규칙이지, 정책에 의해 합법적으로 달라지는 모든 내부 이동 건수가 아니다.

### 1.2 수요 보존 및 시간 정의 [확립: 정의에서 유도]

주문별로 완료를 C_j, 미완료는 C_j=+∞로 둔다. a_j, d_j, q_j를 양 팔에서 일치시킨다. 주문 단위 상태가 배타적이라면 다음이 매 tick 성립해야 한다.

$$
N_{\rm arrived}(t)+N_{\rm initial}
=N_{\rm pool}(t)+N_{\rm open,released}(t)+N_{\rm closed}(t).
$$

여기서 pool은 외부 작지 자체가 아직 내부 실행에 진입하지 않은 상태라는 주문 수준 파생 분류이다. 여러 내부 작업이 섞여 있다면 주문을 중복 계수하지 않고, 별도로 작업 수준의 pool·authorized·executing 상태를 센다. 주문별 일부 완료량 y_j(t)를 관측할 수 있다면 외부 수량 보존식은 다음과 같다.

$$
D_q(t)=\sum_{j:a_j\le t}q_j + Q_{\rm initial},\qquad
B_q(t)=D_q(t)-\sum_j y_j(t).
$$

초기 수요를 별도 집합에 넣어 이중 합산하지 않는다. y_j는 충족된 양만 포함하며, 상류 부품 생산이나 운송 완료가 외부 주문 충족은 아니다. 취소·폐기·대체는 기존 시뮬레이터에 그 사건이 실제로 있는 경우만 별도 항으로 보존식에 기록한다. 시험군만 임의 취소하는 것은 금지한다.

단일 경로 주문에서 총 리드타임은 다음처럼 분해된다.

$$
C_j-a_j=(u_j-a_j)+(C_j-u_j).
$$

첫째 항은 사전 대기, 둘째 항은 투입 후 경과시간이다. 병렬 작업에서는 주문의 최초 허가 시각으로 이 식을 사용하고 각 내부 작업의 대기를 별도 계측한다. 따라서 투입 후 cycle time만 줄어드는 것은 충분조건이 아니다. 유한 구간의 정확한 주문 백로그 면적은 다음과 같다(초기 주문은 관측 시작 시각으로 절단).

$$
\sum_{t=0}^{H-1}B_N(t)=
\sum_j[\min(C_j,H)-\max(a_j,0)]_+ .
$$

tick 경계에서 도착 직후~완료 직전으로 정의할 때의 항등식이며 B_N은 미완료 주문 수, H는 종료 tick이다. [x]_+=max(0,x). 모든 미허가 주문을 포함한다. 주문 단위 총 대기 감소의 직접 검사에 쓸 수 있다. WLC에서 투입 전 시간과 투입 후 시간을 구분하는 원전: Thürer et al. (2012), https://doi.org/10.1111/j.1937-5956.2011.01307.x ; Neuner & Haeussler (2021), §5, https://doi.org/10.1080/00207543.2020.1797208 .

### 1.3 기존 엔진에서 바뀌면 안 되는 경계

[TAKT 제안] 기존 demandExists, due tick, 작지 완료 판정, 배치 수량 및 수요 발생 조건은 그대로 둔다. 외부 수요가 존재하고 설비는 가동 가능하지만 자재가 부족할 때 원래 정지 비용은 허가 지연 여부와 무관하게 발생해야 한다. 허가 플래그를 demandExists의 입력으로 쓰지 않는다. 자재는 있지만 허가 때문에 쉬는 경우는 guard_idle로 계측하고, 기존 장부 정의를 임의로 바꾸지는 않는다. 이때 감소한 생산량을 별도 탈락 조건으로 둔다.

운송 작업도 계획·예약·실행을 나눈다. 허가를 받은 작업이 반드시 트럭을 즉시 점유하는 것은 아니다. 이미 이동 중인 트럭을 한도 초과 때문에 강제 취소하거나 도로에 세우지 않는다. 실제 배차 및 법규 검사는 기존 엔진에 맡긴다. 엔진에서 수요 공개와 배치 실행 가능성이 하나의 상태로 결합되어 있어 이를 분리할 수 없다면, 현 구조 그대로 적용은 보류한다.

## 2. 문헌의 제어 규칙과 TAKT 전용식

### 2.1 기준: CONWIP, workload regulation, CONLOAD

[확립: 원전 정의] Oliver Rose (1999), CONLOAD – A New Lot Release Rule for Semiconductor Wafer Fabs, Proceedings of the Winter Simulation Conference, pp. 850–855, https://www.informs-sim.org/wsc99papers/123.PDF , https://doi.org/10.1109/WSC.1999.823297 . 단순 CONWIP은 현장 내 lot 수를 제한한다. CONWORK(Wein의 workload regulation을 Rose가 지칭한 명칭)는 lot이 요구하는 병목 처리시간을 합한다. CONLOAD는 제품별 평균 현장 체류시간으로 정규화한다.

$$
b_{j,g}=\sum_{k:r_{jk}=g}p_{jk},\quad
w_{j,g}=\frac{b_{j,g}}{\bar F_{h(j)}},\quad
L_g(t)=\sum_{j\in A(t)}w_{j,g}.
$$

- p_jk: 주문 j의 k번째 처리시간(예: machine-minute).
- r_jk: 그 단계의 설비군. h(j): 제품 유형. b_jg: g에서 필요할 총 설비시간.
- 평균 현장 체류시간 Fbar_h: 시간, 투입→완료, 사전 대기 제외.
- A(t): 허가 후 아직 전체 공정을 완료하지 않은 작업. w_jg는 평균 동시 필요 설비 수에 대응하는 무차원 부하이다.

원전의 prospective upper bound 버전은 후보 i에 대해 다음을 만족할 때만 투입한다.

$$
L_g(t)+w_{i,g}<\theta_g,\qquad
\theta_g=m_g\rho_g^* .
$$

m_g는 병목 병렬 설비 수, rho*는 목표 이용률이다. Rose의 예시는 m=4, 목표 0.95일 때 theta=3.8. 투입 시 가산, **주문의 모든 공정 완료 시** 동일한 기여량을 차감한다. 따라서 이것은 작업의 실제 잔여 시간 카운터가 아니다. Neuner et al. (2020), §2.2에서는 현재 부하가 임계값 아래면 임계값을 넘을 때까지 투입하는 trigger식 표현을 사용한다. 경계 초과를 허용하는 버전과 prospective cap 버전을 같은 코드라고 취급하면 안 된다. 두 버전의 출처: https://www.informs-sim.org/wsc99papers/123.PDF ; https://informs-sim.org/wsc20papers/189.pdf .

이 식의 해석은 안정된 평균 유량 lambda_h와 평균 체류시간 Fbar_h에서 활성 lot 수가 약 lambda_h Fbar_h라는 관계를 이용하면 명확하다. 평균 활성 lot 수에 b/Fbar를 곱하면 lambda_h b, 즉 평균 필요 설비 수가 된다. 실제 한 시점의 이용률 보장은 아니다. 8.6일 비정상상태 및 차량 이동에서 Fbar가 정책에 따라 크게 바뀔 수 있으므로 고정 pilot 추정치를 사용하고 실제 관측 이용률과 대조한다. 원전도 제품 혼합 변화·추정 오차 및 full-fab 검증을 제한으로 든다(위 Rose, §5).

### 2.2 CONLOAD의 공유 운송·생산 전용 [TAKT 제안]

기본 버전은 한도를 서로 다른 차원으로 둔다.

$$
w^T_j=\frac{\hat b^T_j}{\bar F_{h(j)}},\qquad
w^P_{jg}=\frac{\hat b^P_{jg}}{\bar F_{h(j)}} .
$$

운송군 T는 공유 차량, 생산군 P_g는 공장·공정별 병렬 자원이다. 분모는 같은 생애 경계에서 측정한 평균 시간(내부 작업 경계인지 상위 주문 경계인지 명시)이다.

$$
L_T+w^T_i\le \theta_T,\qquad
L^P_g+w^P_{ig}\le\theta^P_g\ \ (\forall g\ {\rm used}).
$$

T와 P를 같은 raw tick 수로 비교하지 않는다. 각 한도는 별개이며, 운송에서 29대는 총 차량 수일 뿐, 운전자·휴식·현재 위치·차량 적합성에 따른 실제 가용도는 다르다. 따라서 고정된 29를 병목 머신 수처럼 그대로 곱하는 것은 [검증되지 않은 가정]이다. 아래의 잔여 부하 방식이 첫 구현에 더 적합하다.

### 2.3 잔여 운송/생산 부하의 물리적 계산 [TAKT 제안; CONLOAD 변형과 명확히 구분]

허가된 운송 의무 집합 A_T(t)와 실제 순회 후보를 대상으로 차량 점유 시간 추정치를 계산한다. 개별 배송 x의 대표 작업시간:

$$
\hat p^T_x(t)=\hat\tau_{\rm reposition}+
\hat\tau_{\rm load}+\hat\tau_{\rm loaded\ travel}+
\hat\tau_{\rm unload}+\hat\tau_{\rm occupied\ wait}.
$$

모든 항은 truck-tick이다. 공차 위치이동과 순회 종료 후 기존 정책상 요구되는 복귀를 포함한다. 차량이 점유되지 않는 물품 대기는 차량시간에 넣지 않는다. 법정 휴식은 가용 용량에서 차감하거나 차량 점유시간에 넣을 수 있으나 같은 시간에 두 번 반영하지 않는다. 예: 차가 자유롭지 않은 휴식은 용량 측에서 제외하고 작업 잔여 부하에서는 운행·도크 등만 세는 규약을 채택한다. 실제 엔진의 점유 구분에 따라 한 가지 규약을 봉인한다.

공유 순회 묶음 R이 같은 빈 이동·주행 구간을 공유하면 배송마다 전부 합하지 않는다. 순회 구간의 합으로 계산하거나, 실제 고정 dispatch가 생성한 후보 순회에서 증가분을 추정한다.

$$
\Delta W_T(i\mid A_T,t)=
\widehat W_T(A_T\cup\{i\},t)-\widehat W_T(A_T,t).
$$

계획 순회 변경 시 추정치가 내려갈 수도 있으므로, 안전한 첫 버전은 고정 보수적 추정 또는 재계산된 합계 검사로 구현한다. 미래 배차의 완전 최적해를 요구하지 않는다. 확정 순회는 잔여 구간만 합하고 미배차 작업은 고정 추정치·불확실성 구간을 사용한다.

$$
W_T(t)=\widehat W_T(A_T,t),\qquad
W_{P,g}(t)=\sum_{x\in A_P(t)}\hat p^{P,{\rm rem}}_{xg}(t).
$$

공유 운송 차량군과 생산 설비군의 미래 h틱 유효 처리량을 정의한다.

$$
K_T(t,h)=\sum_{\ell=t}^{t+h-1}\sum_{v=1}^{29} e_v(\ell),\qquad
K_{P,g}(t,h)=\sum_{\ell=t}^{t+h-1}\sum_{m\in g}e_m(\ell).
$$

e_v 또는 e_m은 해당 자원에서 법적으로/물리적으로 활용할 수 있는 시간 비율(0~1) 예측값. truck-tick 및 machine-tick 단위이다. 이미 허가된 일이 소비할 용량을 두 번 차감하지 않는다. 고장·휴식·달력은 고려하되 미래 난수의 실제 실현값을 읽어 예측에 사용하면 안 된다. 현재 알려진 상태, 예정 달력 및 과거 관측만 사용한다.

$$
\begin{aligned}
W_T+\Delta W_T(i)&\le N_T(t)=\beta_T K_T(t,h_T),\\
W_{P,g}+\Delta W_{P,g}(i)&\le N_{P,g}(t)=\beta_{P,g}K_{P,g}(t,h_{P,g}).
\end{aligned}
$$

beta는 무차원 여유계수. h_T, h_P는 시간창 길이(tick). N_T, N_P는 해당 자원 단위의 허가 부하 한도다. 이것은 Rose의 원래 CONLOAD가 아니라 **remaining-work guard**다. 부하가 작업 종료 때까지 고정인 원래 CONLOAD 팔과 잔여 소진형 팔을 구분한다. 자원이 완전히 불능이라면 해당 신규 허가는 보류하되 외부 수요와 backlog는 유지한다. 운송만 필요한 의무에 무관한 생산군 한도를 기계적으로 적용하지 않는다. 아직 미허가 후속 운송은 다음 절의 경로 예약형을 쓰는 경우에만 미래 부하로 반영하고, 사전 대기 부하는 따로 보고한다.

차량 보유 위치·방향·적재 가능 품목·도크가 제약이면 전체 T 한도에 더하여 겹치지 않는 eligibility class 또는 위치별 보조 한도와 도크 점유량을 계측한다. 한 차량을 여러 클래스에서 독립적인 용량으로 중복 판매하지 않는다. 초기에는 전체 차량 한도 하나 및 도크·법규 feasibility check가 단순하다.

문헌에서 입력 제어와 실제 용량 조정을 분리해 결합한 연구: Thürer, Stevenson & Land (2016), On the integration of input and output control: Workload Control order release, International Journal of Production Economics 174, 43–53, https://doi.org/10.1016/j.ijpe.2016.01.005 , https://eprints.lancs.ac.uk/77613/1/Thurer_et_al_IJPE_2016.pdf . 본 실험은 용량 증설을 하지 않고 29대 고정이므로 그 논문의 통합 용량 조정 결과를 직접 적용하지 않는다.

### 2.4 Starvation Avoidance (SA): 하한을 이용한 병목 기아 방지

[확립: 원전 정의] C. Roger Glassey & Mauricio G. C. Resende (1988), Closed-Loop Job Release Control for VLSI Circuit Manufacturing, IEEE Transactions on Semiconductor Manufacturing 1(1), 36–46, https://www.resende.info/mauricio/doc/sa-ieee.pdf . 같은 해 짧은 논문: Operations Research Letters 7(5), 213–217, https://doi.org/10.1016/0167-6377(88)90033-8 .

B를 고정 병목, m을 병렬 설비 수, i를 공정 위치, d_i를 기대 처리시간, K_i를 해당 위치의 lot 수(대기 및 처리 중), n_i를 다음 병목 방문 위치(현재 위치가 병목이면 그 방문 포함)로 둔다. i_0은 최초 병목 방문.

$$
S_B=\{i:r_i=B\},\quad F=\{1,\ldots,i_0-1\},
\quad L=\sum_{i=1}^{i_0-1}d_i,
$$
$$
P=\{i:\text{다음 병목 방문 존재},\ \sum_{k=i}^{n_i-1}d_k<L\},
\quad Q=F\cup P\cup S_B .
$$

가상 재고 W는 병목의 가까운 미래 처리시간이다. 1988 원전은 고장 중 설비의 수리시간 추정도 포함한다.

$$
R=MTTR_B\,N_{\rm down}(B),\qquad
W=\frac{R+\sum_{i\in Q}K_i d_{n_i}}{m}.
$$

W, L은 시간 단위, alpha>0은 안전계수. W<alpha L이면 새 작업 투입을 발동한다. 수리항 R은 병목 설비가 다운되어 있을 때 자재 소진이 늦어진다는 보정으로 해석한다. Neuner et al. (2020), §2.1의 구현 설명에서는 R을 생략한 버전 W=(sum K_i d_ni)/m을 쓴다. 하나는 다른 버전임을 밝혀야 한다. 근거: https://www.resende.info/mauricio/doc/sa-ieee.pdf (식 6–12); https://informs-sim.org/wsc20papers/189.pdf (식 1–3).

[논쟁/한계] 이것은 병목의 작업 부족을 줄이려는 하한 트리거이며, 과부하를 막는 상한과 동일하지 않다. 원전은 정상적 확률 변수, 일정한 목표 생산률, 단일 유일 병목, 단순화를 위한 단일 제품, 신규 투입에 충분한 원료, 이동시간을 무시하는 SA+ 우선순위식 등을 전제로 했다. 공유 트럭 문제에서는 이런 조건이 일반적으로 성립하지 않는다. W가 기준보다 높아도 모든 물자가 다른 조립 부품만 공급한다면 해당 라인은 굶을 수 있다.

### 2.5 다부품 조립의 SA 전용 [TAKT 제안]

공장 p의 부품 k에 대해 현재 실제 가용 재고 I_pk, 확정 예약/선행 소요 R_pk, 앞으로 h틱 내 도착할 것으로 예측되는 적법 운송 물량 Ahat_pk(t,h), BOM의 배치당 수요 b_pk>0을 둔다. 공급 예측량은 동일 화물을 중복 계수하지 않고 시간대별 누적 경계를 지킨다.

$$
U_{pk}(t,h)=I_{pk}(t)-R_{pk}(t)+\widehat A_{pk}(t,h)
-\widehat D^{\rm prior}_{pk}(t,h).
$$

R과 선행 소요가 같은 항목이면 한 번만 차감한다. 특정 검토 대상 라인용 물량과 다른 확정 소비분을 구분한다. h 동안 필요한 배치 n_p^need(t,h)는 기존 외부 작지 및 실행 예정에서 계산한다. 단일 종류의 배치 기준 완성 가능량 상한:

$$
K_p^{\rm kit}(t,h)=\min_{k:b_{pk}>0}
\left\lfloor\frac{[U_{pk}(t,h)]_+}{b_{pk}}\right\rfloor .
$$

실제 즉시 생산 가능한 batch는 h=0의 실제 가용 재고와 설비·작지 준비조건을 같이 확인한다. 여러 제품이 같은 부품을 경쟁하면 위 식을 제품마다 독립 계산해 합할 수 없다. 수량 배분 x_{jp} 또는 기존 주문 우선순위에 따라 재고를 한 번만 예약한다. 예를 들어 다음 제약을 사용한다.

$$
\sum_{j\in{\cal J}_p}b_{jk}x_{jp}\le [U_{pk}]_+,\quad
0\le x_{jp}\le n_j,\quad x_{jp}\in\mathbb Z .
$$

시간창 전체의 kit 상한만 충분하다고 판단하지 않는다. 납기 및 배치 시작 예상 시각별 누적 공급·수요를 대조한다. 도착이 h 마지막에 몰리면 그 전의 정지를 피하지 못한다. 안전 측면에서 확정 ETA와 위험한 ETA를 구분하고, 보수적 도착량으로 하한을 계산한다.

예외 트리거는 다음 중 하나: (i) 실제 수요가 있고 배치 자재 부족이 예측됨, (ii) 생산 자원의 직접 준비 부하가 0이고, 내부 후보가 투입되면 가용 작업을 만들 수 있음, (iii) 원 납기를 고려한 latest feasible authorization을 지나감. 이 경우 제한에 의해 보류된 작업 중 법적으로 실행 가능하고 누락된 kit를 가장 일찍 완성할 수 있는 작업을 후보로 올린다. 모든 부품 중 최소 공급량이 0인 경우 관련 두 작업을 함께 허가해야만 효과가 생길 수 있으므로 개별 증가량이 0인 후보를 일괄 탈락시키지 않는다. 기존 배송 순서 규칙은 유지하며, 필요한 경우 별도 연구 팔에서만 kit 기반 우선순위까지 변경한다.

원전 LUMS-COR의 기아 예외에는 workload norm 무시가 있으나, TAKT에서는 제한 초과 허가 1건/최소 실행가능 bundle씩 원자적 재평가, 최대 초과량·예외 이유·만료 계측 및 기존 법적/물리적 제약 불변을 추가한다. 만약 한 번의 예외로 하류 부족을 해결할 수 없더라도 백로그를 숨기지 않는다. 실질적으로 미래 부족을 예측하지 못하는 상황은 not found(현재 데이터로 식별 불가)로 표기하고 불확실성을 기록한다. 이 규칙은 안전 보장이 아니라 반증 대상이다.

### 2.6 Corrected aggregate load (COLA)와 LUMS-COR

[확립: 원전 정의] Bas Oosterman, Martin Land & Gerard Gaalman (2000), The influence of shop characteristics on workload control, International Journal of Production Economics 68(1), 107–119, https://doi.org/10.1016/S0925-5273(99)00141-3 ; Matthias Thürer, Mark Stevenson, Cristovão Silva, Martin J. Land & Lawrence D. Fredendall (2012), Workload Control and Order Release: A Lean Solution for Make-to-Order Companies, Production and Operations Management 21(5), 939–953, https://doi.org/10.1111/j.1937-5956.2011.01307.x , 공개 대학 PDF https://pure.rug.nl/ws/portalfiles/portal/134701334/Workload_control_and_order_release_A_lean_solution_for_make.pdf .

작지 j의 k번째 공정이 g라면 허가 시 기여량은 p_jk/k이다. 원래 경로에서의 위치 k를 사용하고, 잔여 단계마다 다시 번호를 매기는 것이 아니다.

$$
c_{jg}=\sum_{k:r_{jk}=g}\frac{p_{jk}}{k},\qquad
CL_g(t)=\sum_{j\in A(t)}\sum_{k\in U_j(t):r_{jk}=g}\frac{p_{jk}}{k}.
$$

U_j(t)는 완료되지 않은 공정 단계 집합. 원전 방식은 해당 작업 단계를 완료할 때 그 단계에 가산한 기여량을 제거한다. 여러 번 방문하는 동일 설비군은 단계별로 계산한다. p는 설비시간, CL과 N은 보정된 설비시간. 후보 i의 모든 해당 설비군 g에서 CL_g+c_ig<=N_g면 허가한다. 아니면 pool에 두고 다음 후보를 검사한다. 원전 예시는 처리시간 2,1,3인 A→B→C에 2/1,1/2,3/3을 더한다. COLA는 주기적인 상한 검사이고, LUMS-COR는 여기에 주기 사이 직접 부하가 0인 설비의 기아 방지 투입을 결합한다. 원전의 연속 예외는 해당 설비가 첫 공정인 작업을 workload norm과 무관하게 허가한다. (위 Thürer et al., §2.2.)

[TAKT 전용] 내부 실행 계획을 생산·운송 단계의 경로 또는 의존 DAG로 표현한다. 단계별 원래 위치 k_x를 사전에 결정하고, 운송과 생산을 각각의 자원군으로 넣어 다음을 계산한다.

$$
CL_T=\sum_{x\ {\rm committed,unfinished}:r_x=T}\frac{\hat p_x^T}{k_x},\quad
CL_{P,g}=\sum_{x\ {\rm committed,unfinished}:r_x=P_g}\frac{\hat p_x^P}{k_x}.
$$

$$
CL_T+\Delta CL_T\le N_T^{\rm COR},\qquad
CL_{P,g}+\Delta CL_{P,g}\le N_{P,g}^{\rm COR}.
$$

경로별 부하 예약형인 경우, 상위 작업을 허가할 때 향후 여러 단계의 기여량을 예약하고 각 단계 완료 시 그 기여량을 소거한다. 그 뒤 하위 단계 허가 시 이미 예약된 부하를 다시 가산하지 않는다. stage gate형인 경우에는 실제 허가한 단계만 계산한다. 두 버전의 예약 집합과 해제 시점이 달라 결과도 달라질 수 있으므로 섞지 않는다. DAG에서 순서가 유일하지 않으면 고정 topological stage depth(첫 단계=1) 등의 정책을 명시하고 테스트한다. 이는 논문의 선형 routing correction을 확장한 새 휴리스틱이다. 공유 순회·재고의 다대다 귀속을 제대로 정의할 수 없는 초기 버전에서는 단순 잔여 부하를 우선한다.

물리 부하와 COR 보정 부하는 다른 지표다. 예를 들어 나중 단계의 운송시간 300 truck-tick을 3으로 나눈 100은 허가용 점수이지, 200 truck-tick이 사라졌다는 뜻이 아니다. 수요·잔여 물리 부하 원장을 별도로 유지한다. 예: 운송 180, 생산 90, 다음 운송 120의 순차 계획은 corrected 기여량 T=180/1+120/3=220, P=90/2=45이지만 원래 물리적 T는 300, P는 90이다. 예시는 계산 검사용이며 실제 측정은 아니다.

### 2.7 Pool 순서, 주기, 하한·상한 결합 구현

[문헌] FCFS(도착순), EDD(빠른 납기순), CR(critical ratio) 등이 pool sequencing에 사용된다. CR은 여기서 다음과 같이 구현하되, 분모 정의와 tie-break를 봉인한다.

$$
CR_j(t)=\frac{d_j-t}{\hat R_j(t)}.
$$

Rhat_j는 원래 완료 지점까지 남은 예상 소요 시간(운송·생산의 종속 경로 및 현재 알려진 대기 고려). Rhat>0인 경우 작은 값 우선. 완료 작업 제외, 음수는 연체를 의미한다. 이 식의 TAKT 분모는 이번 제안이다. 물리 처리시간만 쓴 CR도 별도 구현 가능하다. 비교 첫 팔은 기존 pool 순서 또는 EDD를 동일하게 고정한다. 문헌: Neuner & Haeussler (2021), §3.1, https://doi.org/10.1080/00207543.2020.1797208 .

[TAKT 제안] 아래는 실험용 LUMS-COR-inspired gate의 실행 명세이며 문헌 원본 코드가 아니다.

~~~text
on tick(t):
  register original external arrivals; immutable (id, a, q, due)
  execute pre-existing completion, inventory, and legal-state updates
  create/refresh internal obligations using unchanged generation rules
  assert demand, inventory and task conservation
  recompute committed residual loads and downstream kits/ETA
  if release review is due:
      scan eligible pool in frozen order
      for candidate or feasible bundle:
          if all dependencies/eligibility and relevant load limits pass:
              authorize atomically; reserve workload once
          else retain with explicit reason, including oversized tasks
  if starvation or latest-safe-authorization trigger:
      examine withheld feasible obligations that can help affected kit/resource
      allow one minimum feasible task/bundle within emergency allowance
      log trigger, capacity excess, and reason; recompute before another exception
  run original dispatch/production selection on authorized eligible set
  charge original ledger from unchanged demand and actual physical states
  log pool, authorized queues, physical inventory, WIP, guard-idle, completions
  assert no duplicate authorization or illegal dispatch
~~~

후보가 최대 한도를 단독으로 넘으면 영구 대기할 수 있다. 허가 전에 oversized 사유를 기록하고 제한된 예외 또는 사전에 허용된 기존 분할 단위를 사용한다. 실험군만 배송/생산 lot 크기 자체를 바꾸지 않는다. 순서가 앞인 큰 작업이 막혔다고 모든 후보 탐색을 중단하면 head-of-line blocking이 생길 수 있다. 반복적으로 뒤로 밀리는 주문에 대해 원 납기 slack·대기 age의 최대값과 예외 발생을 측정한다.

## 3. 반도체 팹 실험 결과, 반례와 튜닝

### 3.1 시드 2: Neuner, Haeussler & Ilmer (2020), WSC

Philipp Neuner, Stefan Haeussler, Quirin Ilmer, Periodic Workload Control: A Viable Alternative for Semiconductor Manufacturing, Proceedings of the 2020 Winter Simulation Conference, 1765–1776. 원문 https://informs-sim.org/wsc20papers/189.pdf ; DOI https://doi.org/10.1109/WSC48552.2020.9384083 .

[문헌 실험] §3·Table 2–3: 11개 작업센터, 광학 병목인 4번 센터 2대(나머지 1대씩), 3제품 경로 길이 22/14/14와 병목 방문 6/4/0, 수요 혼합 60/20/20, 지수 주문 도착 간격 평균 98분, 병목 목표 90%. 초기 배치 장비 1·2번, 주요 고장 장비 3·7번. EDD pool, FIFO dispatch. 50개 설정, 각 80회, 주기 1,440분, warm-up 800일, 관측 1,000일. 즉시 투입은 평균 체류시간 추정 및 납기 설정의 pilot로 사용했다. 이 표의 본 비교는 세 가지 제한 정책의 비교이며 동일한 원 장부의 immediate-release 대 gated 비교 결과는 아니다.

납기는 주문 도착 시 부여한다(분).

$$
d_j=a_j+U[7868,14612]\ \text{(loose)},\qquad
d_j=a_j+U[5620,12364]\ \text{(tight)}.
$$

논문 평가 장부는 매 기간 WIP, 완제품 재고(FGI), backorder(BO) 비용:

$$
C_{\rm fab}=\sum_{t=1}^{T}\sum_{g=1}^{G}\omega WIP_{g,t}
+\sum_{t=1}^{T}(\pi FGI_t+\kappa BO_t),\qquad
\omega:\pi:\kappa=7/3:1:10/3.
$$

WIP·FGI·BO는 논문의 각 상태별 계수, omega·pi·kappa는 해당 기간 비용률. TAKT의 tick 정지 비용과 종료시 일회 지각 비용 구조가 아니다. BO를 기간마다 집계하는 차이가 중요하다. 원문 식 (4)–(6), https://informs-sim.org/wsc20papers/189.pdf .

| 파라미터 | loose 납기 | tight 납기 |
|---|---|---|
| SA alpha | 2.5, 3, 3.5, 4, 4.5 | 3.5, 4, 4.5, 5, 5.5 |
| CONLOAD 한도 | 2.0~2.4 (0.1 간격) | 2.3~2.7 (0.1 간격) |
| COLA corrected workload norm | 1900, 2000, 2100 | 동일 |
| COLA time limit, 분 | 8640, 10080, 11520, 12960 | 5760, 7200, 8640, 10080 |

출처: Table 3, https://informs-sim.org/wsc20papers/189.pdf . 이 범위는 해당 모델의 pilot 설정값이지, 물류용 추천 범위가 아니다. time limit은 현재 시각 기준 납기가 가까운 주문만 pool 검사하는 창이다.

Table 4의 각 기법 최저 총비용 설정(논문 표기 $, 평균). 일부 수치는 센트 반올림으로 합계 오차가 있을 수 있다.

| 납기 | 기법/설정 | backorder | WIP | FGI | 총비용 |
|---|---|---:|---:|---:|---:|
| loose | SA 3 | 3,140.52 | 102,310.47 | 57,706.59 | 163,157.59 |
| loose | CONLOAD 2.3 | 1,137.69 | 101,560.62 | 66,332.76 | 169,031.08 |
| loose | COLA unlimited 1900 | 782.59 | 89,994.71 | 53,865.80 | 144,643.10 |
| loose | COLA tight 1900 / 8640 | 6,870.62 | 90,575.60 | 28,013.61 | 125,459.84 |
| tight | SA 4 | 2,949.46 | 96,918.36 | 44,123.99 | 143,991.81 |
| tight | CONLOAD 2.5 | 1,647.43 | 101,013.07 | 46,720.00 | 149,380.51 |
| tight | COLA unlimited 1900 | 5,215.24 | 89,994.71 | 32,240.79 | 127,450.73 |
| tight | COLA tight 1900 / 8640 | 8,705.66 | 89,020.65 | 23,610.51 | 121,336.82 |

출처: https://informs-sim.org/wsc20papers/189.pdf , Table 4, p. 1772. loose에서 COLA tight 총비용은 SA 대비 37,697.75, CONLOAD 대비 43,571.24만큼 작다(논문 §4); 그러나 BO 비용은 더 크다. tight에서 norm=1900, time limit 5760분이면 BO 37,230.77, 총비용 135,006.35로 최적 설정보다 악화된다. 과도한 납기창 축소의 수치 반례이다.

절대 납기 편차 ADDD는 평균 |C_j-d_j|, 평균 편차 MDDD는 평균 (C_j-d_j)의 형태로 해석한다. loose에서 COLA tight ADDD 2943.59분, SA 5745.40분, CONLOAD 6542.39분. 양쪽 조기/지각 편차를 함께 보므로 ADDD 감소가 지각만 감소했다는 뜻은 아니다. tight에서도 COLA tight의 ADDD=2571.09분이지만 BO 비용은 증가한다. 이 연구는 조기 재고 보유 비용 비중이 있는 환경에서 적정 늦춤이 유리함을 보였다. 우리의 정시율 분모나 8.6일 terminal backlog 검증을 대신하지 못한다. 출처: 같은 Table 4·§4.

### 3.2 시드 1: Neuner & Haeussler (2021), IJPR

Philipp Neuner, Stefan Haeussler, Rule based workload control in semiconductor manufacturing revisited, International Journal of Production Research 59(19), 5972–5991 (온라인 2020-08-13, 권호 2021). 출판사 https://www.tandfonline.com/doi/full/10.1080/00207543.2020.1797208 ; PDF https://www.tandfonline.com/doi/pdf/10.1080/00207543.2020.1797208 ; DOI https://doi.org/10.1080/00207543.2020.1797208 ; 저자 소속 대학 서지 https://www.uibk.ac.at/en/wipl/research/publications/ .

[문헌 실험] FCFS/EDD/CR, SA/CONLOAD/LUMS-COR 비교, 156개 시나리오, 하루 단위 주기, 800기간 warm-up + 1,000기간 관측, 80회 반복, FIFO dispatch. SA와 CONLOAD는 병목 경유 제품을 제어한다. 공통 gateway가 있어 LUMS-COR의 연속 요소를 SA로 바꾸고 주기 요소를 병목에 한정한 모델을 기본으로 시험했다. 병목 비경유 제품은 SA/CONLOAD에서 즉시, 수정 LUMS-COR에서는 다음 주기 시작에 허가했다. 따라서 원래의 all-work-centre LUMS-COR와 구분해야 한다(§3.2, §4). 긴 고장·제품 혼합·비병목 제품 납기창·all-WC 제어를 민감도 분석했다. 전체 Table 2의 열별 기본 범위는 직접 완전 복원하지 못해 not found로 두고, 확인한 후속 범위만 적는다.

Table 4의 CR pool, 제품 혼합별 설정과 총비용 및 backorder (논문 $, 평균):

| 혼합 | SA 3.5 총 / BO | LUMS 2, norm 700 총 / BO | CONLOAD 2.1 총 / BO |
|---|---:|---:|---:|
| 60:20:20 | 163,056.83 / 606.35 | 147,695.58 / 2,126.41 | 167,232.76 / 4,205.04 |
| 65:25:10 | 144,094.74 / 429.70 | 133,541.04 / 3,334.83 | 153,556.83 / 6,847.40 |
| 70:30:0 | 130,770.84 / 328.21 | 125,710.01 / 8,529.25 | 141,871.46 / 7,062.47 |

출처: Table 4, p. 5984, https://www.tandfonline.com/doi/pdf/10.1080/00207543.2020.1797208 . 60:20:20에서 LUMS WIP 비용 88,351.15, FGI 57,218.01; SA 100,933.12 및 61,517.35; CONLOAD 98,983.00 및 64,044.71. LUMS 총비용 감소와 SA 대비 BO 증가가 동시에 관측된다. 70:30:0에서는 LUMS BO가 두 경쟁 기법보다 높다. 따라서 비용 목적함수의 비중에 의존하는 결과다.

확인된 tuning 범위:

| 실험 | 확인값 | 원문 위치 |
|---|---|---|
| 기본 탐색 | SA alpha 11개, LUMS alpha 3개·norm 10개, CONLOAD 한도 11개 | §4 |
| Appendix 표시 norm | 병목 norm 600–1000 (표에 선택된 설정) | Appendix A1–A3 |
| 긴 고장 | SA alpha 4–10, 간격 1 | §5.5.2 |
| 긴 고장 | LUMS alpha=4, norm 700–1100 | §5.5.2 |
| 긴 고장 | CONLOAD 2.45–2.75, 간격 0.05 | §5.5.2 |
| 전체 센터 제어 | alpha 2,3; norm 800–1700, 간격 100 | §5.5.4 |

출처: https://www.tandfonline.com/doi/full/10.1080/00207543.2020.1797208 . all-WC의 우수 설정 LUMS_allWCs_2_1500은 병목만 제어하는 LUMS_BN_2_700보다 평균 총비용이 약간 낮으나 backorder 비용은 유의하게 높고 FGI 비용은 낮다. 실제 두 기법 중 무엇이 낫느냐는 정시성·재고 목적에 의존한다. 기본 설정 Table 2의 전체 alpha/한도 끝점은 not found(접근 범위에서 직접 검증하지 못함). 숫자를 WSC 연구의 범위로 대신 채우지 않았다.

### 3.3 기아·처리량 손실 반례: 원전과 독립 모형

| 자료(저자/연도/venue) | 확인된 경고 | 적용 한계/출처 |
|---|---|---|
| Glassey & Resende, 1988, IEEE TSM 1(1) | 안전재고를 낮추면 재공은 줄지만 병목 기아 위험이 커져 출력이 떨어질 수 있다. 목표는 출력–대기 trade-off frontier. | 고정 병목·정상 상태·원료 가용 가정. https://www.resende.info/mauricio/doc/sa-ieee.pdf |
| Rose, 1999, WSC | 제품의 layer 감소 시 CONWORK의 일시적 capacity loss; 제품 mix에 따른 CONWIP의 용량 손실도 관측. CONLOAD는 이용률 평활화가 더 나았으나 모델 단순화 및 cycle-time 추정 민감도는 후속 과제. | 250회 반복, 95% 목표의 단순 병목 팹. https://www.informs-sim.org/wsc99papers/123.PDF |
| Thürer et al., 2012, POM | 순수 주기제의 premature idleness 비판을 다룸. LUMS-COR와 연속형이 모형에서 순수 주기형/CONWIP보다 유리했다. | MTO job shop, 모든 상황의 지배 법칙 아님. https://doi.org/10.1111/j.1937-5956.2011.01307.x |
| Oosterman et al., 2000, IJPE | routing에 지배적인 흐름 방향이 있는지에 따라 투입 규칙의 상대 성능이 바뀜. | 자동차 네트워크의 방향성·합류에 중요하나 직접 검증은 아님. https://doi.org/10.1016/S0925-5273(99)00141-3 |
| Fernandes, Thürer, Silva & Carmo-Silva, 2017, IJPE 194, 181–189 | 연속 상한 제어에도 SA trigger를 결합하여 기아 방지를 시험. | 순수 job shop 연구. https://doi.org/10.1016/j.ijpe.2016.12.029 |
| Neuner, 2021, WSC, Adaptive Rule Based Order Release in Semiconductor Manufacturing | 동적 납기창/overload 변형이 해당 축소 팹에서 WIP·재고 비용 측면 우수. | 동적 제어라는 방향의 보조 근거이지 공유 차량 검증은 아님. https://www.informs-sim.org/wsc21papers/162.pdf |

독립적 정량 반례: Heshan Li, José A. Ramírez-Hernández, Emmanuel Fernandez, Charles R. McLean & Swee K. Leong (2005), A Framework for Standard Modular Simulation: Application to Semiconductor Wafer Fabrication, NIST 공개 논문. 서지 https://www.nist.gov/publications/framework-standard-modular-simulation-application-semiconductor-wafer-fabrication ; 원문 https://www.govinfo.gov/content/pkg/GOVPUB-C13-1d7d08a33cb9fca929f3de4019a1ceb6/pdf/GOVPUB-C13-1d7d08a33cb9fca929f3de4019a1ceb6.pdf .

HP-Wein 모형, Table XXI (RR=lot 간격 h/lot; CT=h; B.I.=병목 idle %, LC=완료 lot 수, WIP=lot 수). 논문 본문 설명에는 마지막 간격/idle 설명이 표와 일부 불일치하므로 수치는 표 우선.

| RR | 평균 CT | B.I.% | LC | WIP |
|---:|---:|---:|---:|---:|
| 36.3769 | 2513.67 | 0 | 739.2 | 69.13 |
| 38.3769 | 1003.54 | 0.59 | 764.6 | 26.15 |
| 41.3769 | 810.40 | 6.41 | 711.4 | 19.59 |
| 47.3769 | 755.29 | 15.95 | 622.6 | 15.94 |

출처: 같은 PDF Table XXI. 마지막 설정은 38.3769 설정 대비 CT와 재공이 감소했지만 완료량이 142 lot 줄었다(표 차이 계산), 병목 idle이 커졌다. 이는 fixed interarrival rate 자체를 변경한 실험이므로 외부 수요 고정 gate의 동일 조건 실험이라고 주장할 수 없다. 다만 낮은 WIP만 보고 유리하다고 결론 내릴 수 없음을 수치로 보여준다.

### 3.4 공유 이동 차량으로 이전 시 깨지는 가정

| 반도체 원전 또는 테스트 환경 | TAKT의 차이 | 필요한 보정 |
|---|---|---|
| 고정 병목·동일 병렬 머신 (Glassey 1988) | 차량 위치·운전 가능 시간·적재품·도크가 변하고 병목이 이동 | 차량별 유효 가용량 및 재배치 비용 |
| 제품별 선형 재진입 경로 | BOM 합류, 여러 공장·공급망·한 트럭의 복합 순회 | 의존 DAG 및 수량 배분, kit 조건 |
| 충분한 원료 및 투입 가능한 lot | 공급원 재고·생산 완료·운전자 휴식 때문에 준비 불가 | readiness, legal feasibility, 실제/예정 공급 구분 |
| 원전 SA+의 미미한 이동시간 가정 | 운송시간과 도크 대기는 중심 문제 | ETA 예측, 순회 잔여량, 도크 점유 |
| 800일 warm-up/1000일 측정 (시드 연구) | H=24,780틱, 약 8.6일의 종단 경계 | 종료 미완료 비용·출력·대기 포함 |
| 팹 WIP/FGI/BO 비용 | 정지 비용 및 종료 시 일회 지각 비용 | 원 장부 보존 + 별도의 검열 보조지표 |
| 일반 job shop의 첫 공정 기아 예외 | 차량이 쉬어도 할 수 있는 운송이 없거나 하류가 과잉 재고 | 단순 idle만으로 예외 허가하지 않고 완성 kit/납기 위험과 결합 |

원전/문헌 조건: https://www.resende.info/mauricio/doc/sa-ieee.pdf ; https://www.informs-sim.org/wsc99papers/123.PDF ; https://informs-sim.org/wsc20papers/189.pdf ; https://doi.org/10.1111/j.1937-5956.2011.01307.x . TAKT 조건: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md . 제안 보정은 미검증이다.

유사한 외부 연구에서 자동차 공급망의 29대 차량, 다품종 kit 조립, 유한 8.6일, 원 비용 및 납기 불변 조건으로 실측한 WLC 결과: **not found**. 각 실제 BMW/Škoda/Toyota/Hyundai 사업장에 이 규칙이 운영 중이라는 공개 근거: **not found**. fab의 norm을 곧바로 truck-tick으로 환산하는 실증식: **not found**.

## 4. 공개 웨이퍼 팹 모델, 입력과 알고리즘

### 4.1 다운로드·재현 후보

| 자료 | 확인한 내용 | 직접 URL / 접근 상태 |
|---|---|---|
| Kopp, Hassoun, Kalir & Mönch (2020), SMT2020—A Semiconductor Manufacturing Testbed, IEEE TSM 33(4), 522–531 | 4종 모델: HVLM, LVHM 및 engineering lot 추가 버전. 공개 시험용 모형. | https://doi.org/10.1109/TSM.2020.3001933 ; https://cris.bgu.ac.il/en/publications/smt2020-a-semiconductor-manufacturing-testbed-3/ ; 공식 배포 https://p2schedgen.fernuni-hagen.de/index.php/downloads/simulation (직접 열기 실패, 아래 미러 확인) |
| PySCFabSim-release, prosysscience 공개 저장소 | Python DES, SMT2020 HVLM/LVHM 데이터 디렉터리 및 simulation 소스, FIFO/CR 재현 스크립트. 저장소 MIT 표시. | https://github.com/prosysscience/PySCFabSim-release ; https://github.com/prosysscience/PySCFabSim-release/tree/master/datasets ; https://github.com/prosysscience/PySCFabSim-release/tree/master/simulation |
| Lee, Song, Chang & Park (2022), A New AMHS Testbed for Semiconductor Manufacturing, WSC, SMAT2022 | SMT2020에 운송 시스템(레일·차량·포트 등)을 추가한 연구자 공개 모형. TAKT에 가장 가까운 공개 보조 시험대. OHT 차량은 논문에서 한 FOUP를 싣는 구조로 모델링. | https://informs-sim.org/wsc22papers/339.pdf ; https://github.com/kwoo-lee/SMAT2022 |
| SMAT2022 실제 파일 | 공개 목록에서 LVHM_E xlsx와 2개 documentation docx 확인. README는 네 종류를 설명하나 현재 루트에서 네 xlsx 전체 및 실행 데모는 확인하지 못했다. | https://github.com/kwoo-lee/SMAT2022/tree/main/General%20Data/dataset%204 ; https://github.com/kwoo-lee/SMAT2022/blob/main/General%20Data/dataset%204/SMAT_2022_Model_Data_-_LVHM_E.xlsx ; https://github.com/kwoo-lee/SMAT2022/blob/main/SMAT_2022_generic.docx |
| Neuner & Haeussler (2020), Mendeley Data V3 | 시드 1 연관 자료, DOI와 CC BY 4.0 표시 확인. Files 목록은 도구에서 노출되지 않음. | https://data.mendeley.com/datasets/jhrzc4wgf5/3 ; https://doi.org/10.17632/jhrzc4wgf5.3 ; 파일명·소스/입력 여부 not found |
| MIMAC, Mini-fab, HP-Wein | NIST 2005 문서에 모형·사례·일부 입력표 확인. 과거 SEMATECH FTP 배포 경로는 문헌에 나오지만 현재 원본 아카이브 다운로드 검증 못 함. | https://www.nist.gov/publications/framework-standard-modular-simulation-application-semiconductor-wafer-fabrication ; https://informs-sim.org/wsc00papers/204.PDF ; ftp://ftp.sematech.org/pub/datasets (현재 접근 not found) |

SMAT2022의 공개 논문은 SMT2020 자체에 상세 AMHS가 부족하다는 점을 지적한다. 따라서 단순 SMT2020을 공유 운송 부하의 검증 데이터로만 사용하는 것은 부족하며, 이동 자원을 표현한 SMAT2022를 추가한다. 다만 OHT의 레일, 차량 단일 FOUP 조건은 공장 간 도로 트럭과 다르다. 원전: Lee et al. (2022), https://informs-sim.org/wsc22papers/339.pdf . 공개 저장소 파일 목록 확인은 다운로드·실행 검증이나 데이터 자체 재배포 권리 확인과 동일하지 않다.

### 4.2 실제 공개 텍스트 입력 파일

아래 파일명은 PySCFabSim-release의 SMT2020_HVLM 디렉터리에서 실제 확인했다. 용도는 이름에 따른 데이터 접점 후보이며 열 스키마와 단위는 parser 또는 원본 문서로 추가 검증해야 한다.

| 파일 | 적용 후보 | URL |
|---|---|---|
| order.txt | 수요 생성/납기 봉인 입력 후보 | https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_HVLM/order.txt |
| WIP.txt | 초기 상태 | https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_HVLM/WIP.txt |
| part.txt | 제품 정보 | https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_HVLM/part.txt |
| route_3.txt, route_4.txt | 경로·단계·보정 부하 입력 후보 | https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_HVLM/route_3.txt ; https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_HVLM/route_4.txt |
| fromto.txt | 이동 시간/경로 입력 후보 | https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_HVLM/fromto.txt |
| tool.txt.1l | 설비군·용량 후보 | https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_HVLM/tool.txt.1l |
| downcal.txt, pmcal.txt | 고장·정비 달력 후보 | https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_HVLM/downcal.txt ; https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_HVLM/pmcal.txt |
| setup.txt, setupgrp.txt, attach.txt | setup/그룹/연결 추가 입력 | https://github.com/prosysscience/PySCFabSim-release/tree/master/datasets/SMT2020_HVLM |
| simulation/dataset_preprocess.py, events.py, event_queue.py, file_instance.py | 모델 입력 해석 및 DES 연결 지점 | https://github.com/prosysscience/PySCFabSim-release/tree/master/simulation |
| reproduce_dispatcher_experiments.sh | 기존 FIFO/CR 배차 재현 | https://github.com/prosysscience/PySCFabSim-release/blob/master/reproduce_dispatcher_experiments.sh |

LVHM 경로도 확인: https://github.com/prosysscience/PySCFabSim-release/tree/master/datasets/SMT2020_LVHM . 공개된 모델의 소스와 데이터가 있다고 해서 CONLOAD/SA/COLA 원전 구현이 포함된 것은 아니다. **해당 시드 논문의 동일 파라미터 원본 실행 코드와 정확한 입력 파일 세트를 모두 묶은 공개 패키지: not found.** Mendeley V3의 개별 파일·형식은 not found. 따라서 알고리즘 구현은 다음 원전의 수식과 의사 절차에서 독립적으로 작성하고 공개 테스트 입력으로 검증한다.

- CONLOAD: Rose (1999), §2, https://www.informs-sim.org/wsc99papers/123.PDF .
- SA: Glassey & Resende (1988), §III, https://www.resende.info/mauricio/doc/sa-ieee.pdf .
- COLA: Neuner et al. (2020), §2.3, https://informs-sim.org/wsc20papers/189.pdf .
- LUMS-COR: Thürer et al. (2012), §2.2, https://pure.rug.nl/ws/portalfiles/portal/134701334/Workload_control_and_order_release_A_lean_solution_for_make.pdf .

권장 재현 순서: 수작업 가능한 3단계 작업 그래프 → 축소 팹의 알고리즘 단위 시험 → SMT2020 HVLM/LVHM에서 주문 도착·납기를 고정한 immediate vs gate → SMAT2022에서 transport resource를 추가한 동일 정책 → TAKT. 원 논문과 동일한 수치를 재현하려면 그 논문의 입력·고장·난수·비용 설정이 전부 필요하며, 지금까지 찾은 공개 파일만으로 동일 수치 재현을 보장하지 않는다. 다운로드 후 데이터와 코드의 라이선스 및 버전·해시를 각각 기록한다.

## 5. TAKT 29대 실험 — 기존 장부를 보존한 반증 계획

### 5.1 실험 가설과 비교군

H1: 고정 수요에서 운송 내부 허가 제한이 불필요한 상류 경쟁 및 정지를 줄여 총비용을 절감하며 정시율 및 출력에 손해를 주지 않는다. H2: 이중 부하 한도와 기아 방지 예외가 운송만 제한하는 방법보다 견고하다. 반증: 미허가/종료 미완료까지 반영한 후 개선이 소멸하거나 출력 또는 계약상 지표가 악화된다.

| 팔 | 수요 | 내부 허가 | 배차·생산 선택 | 목적 |
|---|---|---|---|---|
| A | 고정 | 즉시(기존 readiness는 유지) | 기존 | 기준판 |
| A0 | A와 동일 | 공통 gate 코드, 무한 한도·예외 비활성 | 기존 | 계측/입구가 원래 동작을 보존하는지 검사 |
| B | A와 동일 | 운송 잔여 부하 상한, 생산 즉시 | 기존 | 운송 입력제어 단독 |
| C | A와 동일 | 운송+생산 잔여 부하 상한 | 기존 | 이중 상한의 순수 효과 |
| D | A와 동일 | C + kit/SA 예외 | 기존 | 기아 방지의 순수 효과 |
| E | A와 동일 | COLA 경로 보정, 주기 검사 + 예외 | 기존 | LUMS-COR-inspired |
| F (선택) | A와 동일 | CONLOAD original prospective/trigger variants | 기존 | 원전과 잔여 부하 전용을 구분 |

gate review가 발생하지 않을 때도 pool은 살아 있고 외부 수요 clock은 진행한다. 즉시 허가에서 이전부터 가능하던 내부 작업의 물리적 readiness를 바꾸지 않는다. A0의 물리 상태, 주문 완료, 각 비용항, 난수 관련 사건이 A와 tick 단위로 같지 않으면 본시험을 중단한다. WLC 단독 효과를 보기 위해 배송 묶음·빈 복귀·재고 목표·생산 batch size·운전자 규정·배차 점수를 동시 변경하지 않는다.

### 5.2 29대 스트레스 층

기존 자료의 29대 복귀/머무름/30대 실험 외에 29대 고정 스트레스 층의 정확한 설정·시드별 WLC 결과는 not found. 다음은 새로 제안한 실험 층이며 사용자 확정값이나 문헌의 실측값이 아니다.

주 실험은 Leipzig 29대, 고정 외부 도착 테이프에서 가용 용량 스트레스만 별도로 조절한다. 기본 판에 알려진 스트레스 장치가 있으면 해당 기존 설정을 그대로 봉인하여 우선 사용한다.

| 층 | 29대 고정 구성 | 수요 | 비고 |
|---|---|---|---|
| S0 | 현재 baseline 복귀·도크·차량 구성 | 원래 테이프 | 본 기준 |
| S1 | 기존 운송/도크 시간의 낮은 충격 또는 동일한 기존 저스트레스 설정 | S0와 동일 | 별도 정의를 사전등록 |
| S2 | 기존 중간 충격, 지정 도크/차량 가용량 감소 | S0와 동일 | 원래 법규 유지 |
| S3 | 강한 동시 운송·도크 충격 | S0와 동일 | 과부하 상태에서 backlog 증가 검증 |

각 층에서 A와 모든 gated 팔의 충격 테이프·초기 상태·수요가 완전히 동일하다. 차량 29대의 소유 비용도 그대로이다. 충격 수치가 제공되지 않았으므로 실제 낮음/중간/높음 물리 설정은 not found. 시험 설계상 baseline의 가용 처리량에 대한 예시 감소율 0/10/20/30% 또는 실제 기존 스트레스 설정을 pilot에서 선택할 수 있으나, 이는 실험자가 정하는 값이며 문헌이나 실제 공장 보정으로 주장하지 않는다. 물리 엔진의 이동/도크/고장 모델이 허용하는 방식으로 구현하고 층별 실제 유효용량 및 소유 차량 수를 기록한다.

외부 수요를 0.8/1.0/1.2배로 만드는 별도 demand-stress 민감도 분석은 다른 시나리오이며 **원래 외부 수요를 변경하는 명시적 대안**이다. 이때도 각 층의 모든 팔 사이 수요 ID/수량/납기는 동일하다. 본 연구의 primary 비교에는 이를 넣지 않는다.

정규화 스트레스 진단을 위해, 미래 h틱의 공개 의무를 기준으로 다음을 추정하되 정책의 실제 투입 작업만 분자에 넣지 않는다.

$$
\hat\rho_T^{\rm offered}(t,h)=
\frac{\widehat{\text{공개 수요 충족에 필요한 운송 점유량}}}{K_T(t,h)} .
$$

생산군도 같은 방식으로 rho_P,g를 보고한다. 이미 쌓인 backlog를 포함한 load-to-clear 지표는 별도로 표시한다. rho>1가 지속되면 해당 추정 모델에서는 그 기간에 필요한 부하를 다 처리할 수 없다는 뜻이다. 허가량을 줄여 rho를 낮춘 것처럼 보이게 만들지 않는다.

### 5.3 파라미터 실험 및 과적합 방지

문헌의 하루 release interval을 8.6일 판에 그대로 적용하면 검토 기회가 적다. 대신 현재 데이터에서 요청→도착 및 생산 처리시간의 분포를 추정해 h 및 review 주기를 정한다. [TAKT 제안; 실측 최적값 not found] pilot 초기 탐색은 다음과 같다.

| 레버 | 후보(실험 설계 예시) | 조정의 의미 |
|---|---|---|
| 운송·생산 beta | 0.5, 0.75, 1, 1.5, 2, ∞ | 유효 시간창 부하의 상한, 운송/생산 별개 |
| h_T, h_P | 기존 pilot의 해당 자원 리드타임 중앙값/상위 분위수에 대응하는 시간창 | 점유·대기와 자원별 스케일 반영 |
| 검토 간격 | 사건 기반 또는 1, 10, 30, 60틱 (0.5, 5, 15, 30분) | 지나치게 늦은 허가 재검토 방지 |
| SA alpha | 1, 1.5, 2, 3, 4; 별도 pilot | 예측 리드타임에 대한 하한 여유 |
| 기아 예외 | 없음 / 한 최소 실행 단위 / 허용된 최소 kit bundle | 직접 기아 및 조립 합류 보호 |
| 풀 순서 | 기존 순서 우선, 별도 민감도 EDD/CR/age | 투입제어와 순위변경의 혼동 방지 |

예시 grid를 모두 조합하면 실험량이 커진다. 먼저 A/A0의 일치, B에서 T만 탐색, B의 안정 파라미터 고정 후 C/D, 이후 E/F로 진행한다. pilot 시드와 최종 평가 시드를 분리하며 test 결과를 보고 norm을 수정하지 않는다. 결과가 민감하면 하나의 우연한 최적값이 아니라 설정의 안정 영역을 보고한다. Neuner et al. (2020)의 pilot→80반복 및 Neuner & Haeussler (2021)의 민감도 설계가 방법론적 근거: https://informs-sim.org/wsc20papers/189.pdf ; https://doi.org/10.1080/00207543.2020.1797208 .

기존 15짝(9256–9270)은 비교의 연결성에는 유용하나 이미 다른 정책을 평가한 시드다. 신규 holdout 시드를 별도 사전등록하고, 15짝은 pilot/최소 비교 단위로만 사용해 추정 불확실성을 평가한다. 실제 필요한 샘플 수는 짝 차이의 분산과 사전 효과/비열등 마진에 의존한다. not found: 현 WLC 정책의 분산, 필요한 정확한 시드 수. 내부 실행 예산 참고: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md .

### 5.4 원래 장부와 유한구간 보조 원장

기존 비용 정의를 봉인한다. H=24,780틱(Leipzig 내부 요약). 예를 들어 기존 장부는 아래와 같이 표기할 수 있다.

$$
C_{\rm legacy}
=\sum_{t=0}^{H-1}\sum_p c_{p}^{stop}1_{\{D_p(t)>0,\ \text{원래 정지 조건}\}}
+\sum_{j:C_j\le H}r_j q_j[C_j-d_j]_+
+C_{\rm truck}+C_{\rm inv}+C_{\rm other}.
$$

여기서 D_p는 원래 정의의 활성 수요, c_stop은 cost/tick, r_j는 cost/(tick·unit), q_j는 원 작지 수량. 실제 구현의 tick 경계와 정지 조건을 그대로 사용한다. 총비용이 0인 짝에는 상대비용을 정의하지 않고 절대비용을 보고한다.

기존 정시율:

$$
{\rm OTIF}(H)=\frac{\sum_{j:d_j\in{\cal H}}1_{\{C_j\le d_j\}}}
{|\{j:d_j\in{\cal H}\}|},
$$

H 집합은 원래 판 내 납기 구간(종료 tick 포함 여부 기존 규약 동일). 미허가 작지도 분모에 포함하고, due cohort가 비어 있으면 N/A로 기록한다. 내부 프로젝트가 OTIF라고 부르는 주문 단위 정시율이며 외부 표준의 모든 OTIF 정의와 동일하다고 주장하지 않는다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

현 장부의 구조상 미완료 주문은 지각 비용을 내지 않는다. **보조 장부**를 따로 계산하여 이미 발생한 연체를 누락하지 않는다(원 장부 교체 아님).

$$
C_{\rm overdue,open}(H)=\sum_{j:a_j\le H,\ C_j>H}r_j q_j[H-d_j]_+,\quad
C_{\rm accrued}=C_{\rm legacy}+C_{\rm overdue,open}(H).
$$

기존 지각료가 주문 전체 수량 q_j에 대해 완료 시 발생하므로, 보조식도 그 기준의 하한을 맞춰 적용한다. 부분 충족량을 기준으로 하는 단위별 적체 면적은 별도 보조지표이며 같은 비용으로 두 번 더하지 않는다.

$$
BO_{\rm qty,ticks}=\sum_{t=0}^{H-1}\sum_{j:a_j\le t,\ d_j<t}[q_j-y_j(t)]_+.
$$

단위: unit·tick. 이미 경과한 연체량을 표시하는 것이지 H 이후 미래 비용을 추정하는 것은 아니다. 모든 미허가 작업도 부모 주문으로 연결해 센다. 초기 연체 주문 및 종료 tick의 기존 계수 규약을 동일하게 적용한다. 추가로 동일한 미래 외부 수요 차단(혹은 양 팔 동일 미래 테이프) 및 동일 사후 실행 정책으로 run-off를 수행해 H 시점 잔여 작업의 실제 처리시간·비용을 비교할 수 있다. 이는 원래 8.6일 판의 결과를 대체하지 않는 명시적인 종단 민감도 대안이며 run-off 종료 미완료도 공개한다.

짧은 산술 반례(가정 예시, 실제 결과 아님): due=100, H=120, q=10, r=1인 주문을 A가 tick 110에 완료하면 기존 late=100; B가 허가하지 않아 미완료이면 기존 late=0이다. 기존 장부만 보면 B가 100 절감했지만 accrued에서 B의 이미 발생한 연체는 200이며 완료량은 10 적다. 이 결과는 B가 우수하다는 결론을 반증한다. 원 장부 정의에 따른 항등식이다.

### 5.5 관측 데이터와 통과 기준

| 지표 | 정의/단위 | 판정의 역할 |
|---|---|---|
| legacy 총비용 및 항별 비용 | 원래 비용 단위, raw 및 짝차이 | 기존 판정 계약 유지 |
| accrued 총비용, BO_qty,ticks | 위 식 | 미완료로 숨긴 지각 검사 |
| OTIF | 동일 due cohort, 주문 기준 | 고정 분모 |
| 실제 외부 충족량·완료 주문 | unit 및 건, 필요시 품종별 | output guard |
| 생산량 | 공장·품종별 완료 배치/양 | 상류 부하를 하류 출력과 혼동 금지 |
| 전체/연체 backlog | pool 포함 미완료 건·수량; H의 age 분포 | 대기열 이동 확인 |
| 사전 대기 | 각 obligation의 u_x-e_x 및 종료 검열값 | 허가 차단·무한 대기 |
| 주문 리드타임 | 완료시 C_j-a_j, 전체 backlog 면적 포함 | 투입 후 시간만의 개선 배제 |
| 물류 부하 | 허가/미허가별 truck-tick, corrected score 별도 | 과부하의 실제 감소인지 구분 |
| 도크/차량 상태 | 차량 busy·빈 이동·도크 대기·법정 휴식·idle 비율 | 병목 이동 확인 |
| 가드 정지 | 재료·설비는 준비되나 정책만이 배치/운송을 막은 tick | 정책 기아 |
| 하류 부족 | 부품별·kit 기준 위험 시각, 실제 자재 부족 | SA 유효성 |
| 예외와 초과 | 허가 이유, 부하 상한 초과량/기간, 반복 비율 | 실질적인 gate 작동 여부 |
| 법규 위반 및 새 blocked work orders | 기존 계약의 항목/정의 그대로 | hard rejection |

[TAKT 제안] 기존 판정 계약의 비용 상대 상한·정시율 마진·법적 위반 금지·새 막힘 금지를 그대로 적용한다. 현재 첨부 요약에 정확한 비용/정시율 마진 수치가 없으므로 not found; 임의 값으로 덮어쓰지 않는다. 추가 반증 기준은 미허가 포함 전체 backlog/연체와 완료 output의 악화이다. 엄격한 출력 보존이 요청되므로 최종 후보는 조립/외부 충족량의 의미 있는 감소가 없는지 먼저 평가하며, guard로 인한 명확한 감소가 관측되면 비용 절감과 무관하게 탈락시킨다. 미완료 포함 비용 개선이 사라지면 WLC가 개선했다는 주장을 기각한다. 단지 신뢰구간이 넓어 결론을 내릴 수 없다면 실패 원인과 함께 보류 판정한다. 판정 계약의 exact margins와 출력 비열등 허용량을 본 실험 전에 소유자가 봉인해야 한다. 기존 자료의 판정 계약 미충족 사례: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md .

### 5.6 난수 짝 비교 및 결과 형식

[확립: 통계 원리] Common random numbers에서 같은 난수 입력을 사용한 각 짝의 차이를 독립 반복 단위로 분석한다. 출처: Gordon M. Clark (1990), Use of Common Random Numbers in Comparing Alternatives, WSC, https://informs-sim.org/wsc90papers/1990_0066.pdf ; Samuel M. T. Ehrlichman & Shane G. Henderson (2008), Comparing Two Systems: Beyond Common Random Numbers, WSC, https://informs-sim.org/wsc08papers/027.pdf .

$$
D_s=X_{{\rm gate},s}-X_{A,s},\qquad
\bar D=\frac1n\sum_s D_s,\quad
s_D^2=\frac1{n-1}\sum_s(D_s-\bar D)^2 .
$$

독립 시드 쌍 및 t 근사가 적절한 경우 95% 양측 구간:

$$
\bar D\pm t_{n-1,0.975}\frac{s_D}{\sqrt n}.
$$

상대비용은 시드별 100*(C_gate-C_A)/C_A의 평균(짝 평균 상대변화)과 총합 기준 비율을 혼동하지 않는다. OTIF 차이는 100*(OTIF_gate-OTIF_A) percentage points. 15짝이라면 per-seed 차이 전체를 공개하고 분포가 비대칭이면 시드 쌍을 재표집하는 bootstrap 보조 구간을 사용한다. 시간틱이나 주문들을 독립 시드처럼 취급하지 않는다. 여러 stress·정책 중 가장 좋은 것만 보고하는 편향을 막기 위해 primary contrast(예: D−A, S0), holdout 및 다중 비교 처리를 사전등록한다.

동일 seed 숫자만으로 외생 사건의 일치가 보장되지 않는다. gate가 RNG 호출 순서를 바꿀 수 있으므로 주문 ID 기준 고정 수요 테이프와 각 자원/사건용 난수 스트림, 외생 충격 달력을 봉인한다. 정책에 따라 발생 여부가 달라지는 내생 사건은 대응 가능한 키를 쓰되 물리 결과를 강제로 같게 만들지 않는다. 난수 짝 분산 감소는 공분산 양수일 때 성립하며, 짝차이의 실측 분산을 점검한다(위 Ehrlichman & Henderson).

본 조사에서 실행된 TAKT 비교: **not found / 미실행**. 아래는 보고용 결과표의 스키마다. 문헌의 총비용 값을 TAKT 셀에 넣지 않는다.

| 29대 층 | A 대비 B: 비용/OTIF/출력/종료 backlog | A 대비 C | A 대비 D | A 대비 E |
|---|---|---|---|---|
| S0 기준 | not found | not found | not found | not found |
| S1 낮은 충격 | not found | not found | not found | not found |
| S2 중간 충격 | not found | not found | not found | not found |
| S3 높은 충격 | not found | not found | not found | not found |

각 셀의 상세 결과는 n, seed hashes, raw ledger, accrued ledger, OTIF %p, completed units, new blocked/legal violations, guard-idle, pool age, CI, 최종 판정 사유를 포함해야 한다.

## 6. 개발 적용과 검증 순서

### 6.1 상태 원장과 관측 로그

기존 수요 레코드를 별도로 유지한다. 새로운 authorization 원장은 taskId, parentOrderIds 또는 수량귀속, createdTick, readyTick, authorizedTick, startTick, completedTick, status, reason, resourceGroup, plannedRemaining, originalRouteIndex, reservationKey 및 guardVersion을 가진다. 원래 재고는 plant,item 단위이며 실제 lot identity가 없으므로, parentOrderIds는 물량 기여를 위한 회계상 귀속에 한정한다. 재고가 물리적으로 특정 작지에 속한다고 가정하지 않는다.

추천 상태: waiting_dependencies → ready_pool → authorized → assigned/in_execution → completed. 정상 경로를 떠나는 기존 failure/retry 사건은 전이 원장을 작성하고 동일 의무 ID를 유지한다. 작지 재료 부족과 내부 허가 부족을 구분한다. 생산의 내부 허가와 실제 시작 사이에도 BOM/라인 상태의 기존 검사 유지. 배차가 취소·재계획되면 이전 예약을 해제하고 새 예약을 한 번만 계상한다. Gate 자체가 무한 루프 또는 순환 대기 조건을 만들면 탈락한다.

### 6.2 최소 단위시험 [TAKT 제안]

| 시험 | 기대 결과 |
|---|---|
| 무한 한도 A0 | A와 정확히 동일한 수요, 완료, 물리 해시, 장부 |
| 하나의 작업·상한 초과 | prospective cap에서 pool 유지, trigger 버전과 명확히 다름 |
| CONLOAD 마지막 공정 완료 | 원래 고정 기여량은 전체 완료 시 한 번 제거 |
| COLA 3단계 | 2/1, 1/2, 3/3 부하 및 단계별 해제 |
| 두 작업이 한 순회 | 공통 빈 이동·운행 구간 한 번 계상 |
| 동일 재고를 두 작지가 요구 | 수량 보존과 중복 예약 금지 |
| 서로 다른 누락 부품 두 개 | 각각만 허가해도 kit=0; 허용된 최소 bundle 후보 검토 |
| 차량은 있으나 법정 휴식 필요 | legal gate 거부; SA override가 규정 위반 불가 |
| 단독 norm 초과 및 뒤의 작은 작업 | starvation/oversize 사유 기록; 무기한 대기 감지 |
| H 이전 납기, H 이후 완료 | 기존 지각은 0, 보조 accrued에는 이미 경과한 지각 포함 |
| H 이후 납기 | 기존 OTIF due cohort 불포함, 전체 backlog에는 포함 |
| 수요는 있는데 생산 허가 보류 | demand flag와 정지 비용 조건 불변; guard-idle 계측 |
| ETA 예측 | 미래 실제 난수 또는 시험 종료 정보를 읽지 않음 |

원전 규칙 테스트 근거: Rose (1999) https://www.informs-sim.org/wsc99papers/123.PDF ; Glassey & Resende (1988) https://www.resende.info/mauricio/doc/sa-ieee.pdf ; Thürer et al. (2012) https://doi.org/10.1111/j.1937-5956.2011.01307.x ; 원 장부/법규 전제는 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 6.3 단계별 의사결정

1. 계측만 하는 A/A0: 외부 수요 해시, 동작 불변 검증, 사전 대기 및 종단 백로그 원장 정의. 실패하면 WLC 이전에 상태 모델 수정.
2. B 운송 잔여 부하: 배차 점수·경로 등 고정. 과부하를 줄이는지, 단순 미허가 축적에 그치는지 확인.
3. C/D 이중 상한 및 SA: 상한만의 기아와 예외의 기아 완화 차이를 확인. 특히 재료는 있는데 guard로 생산이 늦어지는 경우 계측.
4. E/F 문헌 방식: 경로 보정 및 CONLOAD의 비교를 통해 단순 잔여 부하의 성능이 우연한지 검증. 비용 개선이 특정 norm 한 점에만 있는지 평가.
5. Leipzig 통과 후 나머지 판: Škoda, Mikawa, Asan, Spartanburg 등으로 사전 고정된 파라미터 생성 규칙을 외삽 평가. 지역마다 실제 가용 자원·법규·공장 구조는 기존 판 정의를 그대로 사용한다.
6. 이미 프로젝트에 있는 paired what-if 분기 실행기를 사용할 수 있으나 globally coupled 변경은 일찍 분기한다는 내부 한계가 있으므로, 정책 효과 판정은 완전한 독립 판의 짝 결과를 우선한다. 내부 출처 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

## 7. 조사 한계와 최종 판정

- 문헌적으로 확립된 것은 order release와 dispatching의 분리, CONLOAD/SA/COLA/LUMS-COR 알고리즘 및 각 모형의 비용·출력 trade-off다. 모든 산업에서 동일한 비용·정시율 개선은 확립되지 않았다.
- 시드 1은 출판사 원문 URL 직접 열기 403 및 대학 full-text resolver 접근 실패. 색인된 출판사 본문과 PDF 표(특히 Table 4)로 확인한 수치만 사용했으며 Table 2 전체 기본 탐색 범위와 일부 절의 정확한 수치는 not found. 시드 2는 WSC 공개 PDF 본문/표를 직접 읽었다. 여러 원전 PDF의 화면 확인은 일부 cache miss가 있었으나 읽을 수 있었던 본문으로 검증했다.
- Mendeley V3의 라이선스와 서지는 확인했지만 개별 파일 이름/다운로드, 원 저자의 실행 모델 완전 재현은 not found. SMT2020 공식 배포 페이지 직접 접근 실패를 PySCFabSim 공개 파일 목록으로 보완했다. SMAT2022 실제 LVHM_E 파일 목록 및 문서를 확인했지만 전체 4종 실제 파일 존재와 binary 내용 검증은 not found. 공개 소스 실행하지 않았다.
- BMW 등 실제 공급망에서 이 WLC를 시행한 실증 근거, 29대 고정의 최적 norm, 현재 스트레스 단계별 WLC 성능, 정확한 judge margin, 필요한 시드 수: not found.
- 본 보고서에서 자체 결정한 것은 자원별 잔여부하 한도, DAG 보정, kit-SA, 실험 팔, pilot grid·stress 예시, 종단 보조 장부 및 output guard이다. 모두 설계 제안이지 논문의 원래 알고리즘/파라미터가 아니다. 29대 TAKT 실험 자체는 미실행.
- 현재 추천 판정: **연구 후보 채택(실험 발주 가능), 실제 운영 정책 채택 보류.** 사전 대기열을 포함하여 전체 수요 충족이 개선되고 기존 장부 및 판정 계약을 만족하는지 확인하기 전에는 배차 정책 개선으로 인정하지 않는다.

## 8. 최종 권고 → 근거 출처

| 우리 사례 권고 | 지원 근거 URL |
|---|---|
| 외부 수요/납기 불변, 내부 실행 허가와 배차 분리 | https://doi.org/10.1111/j.1937-5956.2011.01307.x ; https://doi.org/10.1080/00207543.2020.1797208 |
| 단순 작업 수 대신 예상 자원 부하를 쓰고 운송/생산 한도를 구분 | https://www.informs-sim.org/wsc99papers/123.PDF ; https://doi.org/10.1016/j.ijpe.2016.01.005 |
| 주기 상한과 연속 기아 방지 조합, 하류 kit로 보정하는 실험 | https://www.resende.info/mauricio/doc/sa-ieee.pdf ; https://doi.org/10.1111/j.1937-5956.2011.01307.x ; https://doi.org/10.1016/j.ijpe.2016.12.029 |
| 원전 COLA와 전용 잔여 부하의 비교 및 납기창 민감도 | https://informs-sim.org/wsc20papers/189.pdf ; https://doi.org/10.1016/S0925-5273(99)00141-3 ; https://www.informs-sim.org/wsc21papers/162.pdf |
| 공개 팹/AMHS 파일로 단계별 재현 | https://doi.org/10.1109/TSM.2020.3001933 ; https://github.com/prosysscience/PySCFabSim-release/tree/master/datasets ; https://informs-sim.org/wsc22papers/339.pdf ; https://github.com/kwoo-lee/SMAT2022 |
| 재공·재고 감소와 출력/납기 악화 분리, 보조 종단 장부 | https://informs-sim.org/wsc20papers/189.pdf ; https://www.tandfonline.com/doi/pdf/10.1080/00207543.2020.1797208 ; https://www.govinfo.gov/content/pkg/GOVPUB-C13-1d7d08a33cb9fca929f3de4019a1ceb6/pdf/GOVPUB-C13-1d7d08a33cb9fca929f3de4019a1ceb6.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| 29대·동일 외생 난수·동일 장부·출력 guard로 반증 | https://informs-sim.org/wsc08papers/027.pdf ; https://informs-sim.org/wsc90papers/1990_0066.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md |
