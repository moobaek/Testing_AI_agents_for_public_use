---
id: Q137-webgpt-adjacent
question_id: Q137
domain: logistics
source: webgpt-adjacent
title: 매트릭스 · 유연 생산의 부품 공급 동기화(2019 – 2026)
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — Claude 가 이웃 연구 갈래에서 뽑음(그록 탐색은 시간 초과)
---
# Q137 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q137 — 이웃 분야 · 최근 동향
## 자동차 부품 공급 동기화와 매트릭스·유연 생산: 운영연구·제어·통계·머신러닝·경제학·타 산업의 해법 (2019–2026)

## 0. 범위, 비교 기준 및 결론 요약

### 0.1 조사 범위

이 보고서는 기존 일반 조사인 [기존 Q137 웹 GPT 보고서](https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q137/webgpt.md)를 먼저 읽고, 그 보고서가 이미 다룬 자동차 인바운드 물류·AGV/터거·JIT·밀크런·생산/운송 통합 스케줄링의 일반 목록을 반복하지 않는 방향으로 작성했다.

이번 관점은 유사한 문제를 다른 학문과 산업이 어떻게 표현하고 풀었는지다.

- 운영연구(OR): 확률적 재고-경로 통합, 분포 불확실성, 온라인 생산 스케줄링, 다중 자원 유연 작업장
- 제어: 모델예측제어(MPC), 종단 재고 제약, max-plus 이벤트 스케줄링, 시뮬레이션 안의 재계획
- 통계: 공통난수(CRN), 시뮬레이션 최적화, 우측 검열, 제한평균 완료시간
- 머신러닝: 제약 강화학습, 사후결정 상태 가치함수, 다중 에이전트 RL, 예측과 최적화의 혼합
- 경제학: 한계가치·그림자가격, 정보의 가치, 지역/전역 비용의 인센티브 정렬
- 타 산업: 병원 수술실·수술도구, 공항 지상조업, 전자상거래 창고, 로봇 모바일 풀필먼트, 연료 터미널, 수소 재고-경로 문제

검색 범위는 2019–2026년이며, 실제 최근 방법론의 중심은 2021–2026년이다. 결과가 공개된 논문·저자 원고·공개 소스코드를 우선했다. 각 문헌의 실험 결과는 해당 논문이 사용한 시스템·가정·비용함수 안에서만 유효하다. 서로 다른 논문의 백분율을 직접 순위화하지 않는다.

### 0.2 핵심 결론

1. 이 문제의 핵심량은 개별 부품의 평균 ETA가 아니라 **배치에 필요한 모든 부품이 동시에 준비되는 시각**이다. 생산 배치는 AND-join 구조이며 마지막 필수 부품의 도착이 준비 시각을 결정한다. 병원 수술도구와 창고 피킹-배송 연구는 재고·준비 작업·운송을 분리 최적화하지 말아야 한다는 실증적 근거를 제공한다. [R07][R08][R10][R11]
2. 매트릭스/유연 생산에서는 생산기계 선택, 부품 재고, 운송 자원, 도크, 배치 투입을 한 번에 완전 최적화하려 하기보다 **rolling horizon + terminal inventory/kit 제약**으로 연결하는 편이 실용적이다. 온라인 생산 스케줄링의 종단 재고 제약 연구와 실제 제약 공장의 다중 자원 MILP 연구가 이 방향을 뒷받침한다. [R01][R13]
3. 수요·공급·운송시간이 불확실할 때 기대 ETA만 쓰는 것은 부족하다. 공항 지상조업은 Monte Carlo 시나리오를 최적화 안에 넣어 시간창 신뢰도를 개선했고, 재고-경로 문제는 분포 불확실성과 재고 위반의 빈도·크기를 함께 고려한다. [R05][R09][R33]
4. 강화학습은 유망하지만, 2026년 생산계획 문헌 검토에서도 산업 배치 성숙도는 낮다. 최근 재고-경로 연구는 PPO에 맡기기보다 MIP로 실행 가능 행동을 보장하고, 학습한 사후결정 상태 가치함수로 미래 비용을 근사하는 제약 RL을 제안한다. [R16][R18][R19]
5. 통계적으로는 같은 시드 번호를 쓰는 것만으로 충분하지 않다. 정책이 달라져도 수요·공급·교통·고장 시나리오가 같은 의미로 대응되도록 난수 스트림을 설계해야 한다. 완료되지 않은 작지는 0 지각이 아니라 우측 검열 관측이다. [R20][R21][R22]
6. **not found:** 공급업체-부품공장-조립공장, 다품목 BOM, 배치 AND-join, 도로 트럭, 운전·휴식 규칙, 도크, 재고, 지각/정지 비용을 모두 포함하는 공개 자동차 인바운드 실데이터 또는 공개 종단 간 벤치마크는 찾지 못했다.

---

## 1. 운영적 정의: 무엇을 동기화하고, 결정 시점에 무엇을 아는가

### 1.1 문제를 작업 단위로 정의

공급 동기화는 “트럭이 언제 도착하는가” 하나로 정의하면 불충분하다. 한 배치 \(b\)가 시작되려면 다음 조건이 함께 만족되어야 한다.

- 해당 공장/셀에서 배치 수요가 존재한다.
- 생산 자원 또는 라인이 배치 시작 가능 상태다.
- 배치에 필요한 모든 부품의 수량이 사용 가능한 재고로 확보되어 있다.
- 운송·도크·운전자 제약을 위반하지 않는다.

따라서 의사결정 대상은 부품별 재고 보충량만이 아니라, 다음을 함께 포함하는 시공간 계획이다.

\[
a_t =
(\text{차량 배정},\ \text{경로·방문 순서},\ \text{적재 품목·수량},\
\text{도크 시간},\ \text{공장/셀 목적지},\ \text{배치 투입·기계 배정})
\]

여기서 \(t\)는 의사결정 시각이며, 실제 구현에서는 30초 틱마다 반드시 전체 최적화를 다시 할 필요는 없다. 새 작지 릴리스, 트럭 출발·도착, 재고 임계점 도달, 도크 해제, 설비/공급 차질처럼 의사결정이 바뀌는 사건을 재계획 트리거로 쓸 수 있다. 이는 이 보고서의 설계 권고이며, 모든 논문에서 공통으로 검증된 트리거 주기는 아니다.

### 1.2 AND-join 준비 시각

배치 \(b\)에 필요한 부품 집합을 \(K_b\)라 하고, \(A_{bi}\)를 부품 \(i\)의 필요 수량이 목적 공장에서 사용 가능해지는 시각이라고 하자. 그러면 완전 키트 준비 시각은 다음과 같다.

\[
T_b^{kit} = \max_{i\in K_b} A_{bi}
\]

부품 도착의 첫 시각과 마지막 시각의 차이는 공급 시점의 어긋남을 나타낸다.

\[
\Delta_b^{sync} =
\max_{i\in K_b} A_{bi} - \min_{i\in K_b} A_{bi}
\]

라인/기계가 배치 시작 가능한 시각을 \(T_b^{line}\)이라 하면, 키트가 먼저 준비되어 라인/기계가 준비될 때까지 기다리는 시간은 다음과 같다.

\[
W_b^{kit-hold} = \max(0,\ T_b^{line}-T_b^{kit})
\]

반대로 라인이 먼저 준비되어 자재를 기다리는 시간은 다음과 같다.

\[
W_b^{starve} = \max(0,\ T_b^{kit}-T_b^{line})
\]

두 값은 서로 보완적이다. 라인이 먼저 준비되면 \(W_b^{starve}\)가 양수이고, 키트가 먼저 준비되면 \(W_b^{kit-hold}\)가 양수다. 단, 실제 생산 시작 시각은 라인 상태·작업 순서·다른 배치와의 자원 경합까지 반영해야 한다.

부품 도착 시각이 서로 독립이라는 강한 가정 아래서는 다음 식이 성립한다.

\[
P(T_b^{kit}\le \tau)
=
P(A_{bi}\le\tau,\ \forall i\in K_b)
=
\prod_{i\in K_b}F_{bi}(\tau)
\]

하지만 같은 트럭, 도로 혼잡, 도크, 공급업체 차질을 공유하면 도착 시각은 상관될 수 있다. 이 경우 위 곱셈식은 일반적으로 성립하지 않는다. **공동 시나리오에서 마지막 필수 부품 도착 시각을 직접 계산**해야 한다. 병렬 작업이 모두 끝나야 주문이 완성되는 fork-join 구조는 로봇 창고 연구에서 실제로 사용된다. [R06]

### 1.3 의사결정 시점의 정보집합

정책은 결정 시각 \(t\)에 실제로 알 수 있는 정보 \(\mathcal F_t\)만 사용해야 한다.

\[
a_t = \pi(\mathcal F_t)
\]

권장 정보 구분은 다음과 같다.

| 정보 등급 | 결정 시점에 이용 가능한 내용 | 모델에서의 사용 |
|---|---|---|
| 관측 상태 | 공장·품목별 가용재고, 입고 예정 물량, 작지 상태, 라인/기계 상태, 트럭 위치·적재량, 운전자 잔여 운전시간, 도크 대기열 | 실행 가능성 제약 |
| 확정 약속 | 릴리스된 작지와 납기, 확정 공급 주문, 확정 출발/도착 약속, 고정된 BOM·라우팅 | 계획의 결정론적 부분 |
| 예측 정보 | ETA 분포, 공급 지연 가능성, 수요 예측, 처리시간·고장 위험 | 시나리오·확률 제약 |
| 사용 금지 정보 | 현재 시점 이후 실제로 발생한 미래 수요·교통·고장 결과, 시뮬레이터 내부 미래 난수 | 정보 누출 방지 |

병원 수술 일정은 수개월 전에 예약될 수 있지만, 수술별 소모품 사용량은 수술이 끝나야 확정되므로 예약 정보는 불완전한 사전 정보다. 자동차에서도 확정 작지와 예측 수요를 구분해야 한다. 확정 릴리스가 알려주는 정보와 아직 릴리스되지 않은 예측 수요를 같은 확실성으로 다루면 안 된다. [R11]

### 1.4 동기화 지표의 표준 여부

아래 지표 중 OTIF, 재고 서비스 수준, fill rate, WIP, 리드타임, 평균/분위수 완료시간은 여러 운영연구·공급망 문헌에서 사용되는 지표다. 반면 이 보고서의 \(KOT\), \(\Delta_b^{sync}\)는 배치 AND-join에 맞춘 프로젝트 지표 제안이다. 모든 산업에서 통용되는 단일 표준 “kit synchronization index”는 **not found**.

---

## 2. 운영연구: 재고·운송·생산을 하나의 불확실성 문제로 본다

### 2.1 확률적 재고-경로 통합

재고-경로 문제(Inventory Routing Problem, IRP)는 “언제 어느 고객/공장에 얼마나 보낼지”와 “어떤 차량이 어떤 경로로 갈지”를 결합한다. 확률적 공급·수요를 포함한 최근 연구는 계획 시점의 결정과 시나리오가 관측된 뒤의 조정 결정을 분리한다. [R04][R05]

일반적인 2단계 확률계획 형태는 다음과 같다.

\[
\min_{x\in X}
\left[
c^\top x + \sum_{\omega\in\Omega}p_\omega Q(x,\omega)
\right]
\]

\[
Q(x,\omega)=
\min_{y_\omega\in Y(x,\omega)}
q_\omega^\top y_\omega
\]

- \(x\): 불확실성 관측 전 결정(초기 차량·보충·시간창 계획)
- \(\omega\): 공급량, 수요, 운송시간 등 미래 시나리오
- \(p_\omega\): 시나리오 확률
- \(y_\omega\): 시나리오 관측 후 재배차·수량 조정 등 recourse
- \(Q(x,\omega)\): 시나리오별 후속 비용

중요한 제약은 **비선견성(non-anticipativity)**이다. 같은 시각까지 동일한 정보를 가진 시나리오 경로에서는 동일한 결정을 내려야 한다. 미래 시나리오를 미리 아는 것처럼 경로별로 초기에 다른 차량을 배정하면 낙관적인 하한을 계산하게 된다.

자동차 공장 적용 시 \(Q\)에는 재고 부족뿐 아니라 배치가 시작되지 못하는 정지 비용과 작지 지각 비용을 넣을 수 있다. 단, 부품이 모두 모여야 배치가 시작되는 AND-join 때문에 SKU별 stockout 비용을 단순 합산하는 것만으로는 충분하지 않다. 완전 키트가 되는 순간의 가치와 생산 배치의 가치가 함께 반영되어야 한다.

### 2.2 분포 불확실성·강건 최적화

수요의 평균·분산을 알고 있다고 가정하기 어려울 때는 분포 자체의 불확실성을 고려한다. Timonina-Farkas 등은 수요 분포의 불확실성과 공급망 차질 시나리오를 함께 고려하고, Cui 등은 불확실한 재고-경로 문제에서 재고 수준 위반의 빈도와 크기를 측정하는 service-violation 관점을 제시한다. [R33][R05]

일반적인 분포강건 목적식은 다음과 같다.

\[
\min_{\pi}\ \sup_{P\in\mathcal P}
E_{P}[J(\pi,\xi)]
\]

- \(\pi\): 재고·운송 정책
- \(\xi\): 수요·공급·운송시간 등 불확실 변수
- \(\mathcal P\): 관측 자료와 가정으로 구성한 가능한 확률분포 집합
- \(J\): 전체 운영 비용

서비스 제약을 확률로 표현할 수도 있다.

\[
\inf_{P\in\mathcal P}
P\{OTIF(\pi)\ge \theta\}
\ge 1-\epsilon
\]

꼬리 비용을 중시한다면 CVaR를 사용할 수 있다.

\[
CVaR_{\alpha}(J)
=
\min_{\eta}
\left[
\eta+\frac{1}{1-\alpha}E[(J-\eta)^+]
\right]
\]

여기서 \(\alpha\)는 신뢰수준, \(\eta\)는 VaR에 해당하는 임계값이다. CVaR는 평균 비용이 낮지만 드물게 큰 라인 정지가 발생하는 정책을 구분하는 데 유용하다. \(\alpha=0.95\) 또는 \(0.99\)가 자동차 공장에 자동으로 맞는다는 근거는 **not found**. 실제 리스크 허용 수준에 따라 사전 등록해야 한다.

Timonina-Farkas 등은 공급망 차질과 수요 분포의 불확실성이 겹치는 경우를 다루며, 강건·분포강건 접근이 불확실성에 대해 보수적인 계획을 만들 수 있음을 논의한다. 특정 서비스 수준이나 안전재고 비율을 모든 공장에 적용하라는 결론은 아니다. 논문의 조건부 결과를 자동차 공장에 옮길 때는 수요·공급 분포와 차질 가정을 다시 보정해야 한다. [R33]

Cui 등의 논문은 재고 범위 위반의 빈도와 심각도를 함께 측정하는 service-violation index를 제시한다. 다만 공개 초록에서 그 지표의 정확한 수식은 **not found**. 이 보고서에서는 그 지표를 임의로 재현하지 않고, 별도의 프로젝트 지표를 제안한다.

\[
SVI^{proj} =
\sum_{p,i,t}
w_{pi}
\left[
(I_{pi}^{min}-I_{pi,t})^+
+
\gamma(I_{pi,t}-I_{pi}^{max})^+
\right]
\]

이는 논문 원식이 아니라, 공장 \(p\)·품목 \(i\)·시각 \(t\)별 부족·과잉의 크기를 측정하기 위한 프로젝트용 정의다. \(w_{pi}\)는 품목 중요도, \(\gamma\)는 과잉재고 페널티 계수다.

### 2.3 온라인 생산 스케줄링과 종단 재고 제약

Dong과 Maravelias(2021)는 온라인 생산 스케줄링에서 계획 구간 끝의 재고 수준을 단순히 초기 재고와 같게 두거나 품목별 안전재고로 처리하는 방식이 부적절할 수 있음을 보였다. 여러 품목의 재고는 서로 연결되어 있고, 어떤 품목이 충분히 많으면 다른 품목을 생산할 자원을 더 배정할 수 있다. 저자들은 품목 간 관계를 반영하는 선형 terminal inventory constraints를 제안하고, 결정론적 문제에서 유효성과 재귀적 실행 가능성을 분석했다. 다단계·다품목·병렬기계로 확장했다. [R01]

일반 MPC 표기로는 계획 구간 \(L\) 끝의 상태가 terminal feasible set에 들어가도록 둔다.

\[
x_{t+L}\in X_f
\]

여기서 \(x_t\)는 재고·WIP·생산 상태, \(X_f\)는 계획 종료 후에도 생산을 이어갈 수 있는 종단 상태 집합이다. 품목별 안전재고를 따로 두는 것과 달리, \(X_f\)는 여러 자재의 결합 가능성을 표현할 수 있다.

자동차 배치 AND-join에 적용할 수 있는 한 가지 **프로젝트 확장안**은 계획 종료 시점에 완전 키트로 확보 가능한 근접 배치 수를 명시하는 것이다. 배치 \(b\)의 키트 완성 여부를 \(y_b\in\{0,1\}\), 배치에 필요한 품목 \(i\)의 수량을 \(q_{bi}\), 종단 시점의 사용 가능 재고와 확정 입고량을 합한 양을 \(I^{term}_{pi}\)라 하면 다음과 같이 둘 수 있다.

\[
\sum_{b\in B^{near}} q_{bi}y_b
\le I^{term}_{pi}
\qquad \forall i
\]

\[
y_b\in\{0,1\}
\]

이 식은 각 품목을 따로 안전재고로 보유하는 대신, 같은 재고가 실제로 완성할 수 있는 배치 키트의 집합을 나타낸다. 위 식은 Dong–Maravelias의 논문 원식이 아니라, 그들의 종단 재고 관계 제약 아이디어를 다품목 키트에 적용한 설계안이다. 생산 경로에 따라 BOM이 달라지는 매트릭스 공장에서는 기계/경로 선택 변수도 함께 연결해야 한다.

### 2.4 확률적 재고-경로 문제의 최근 강화학습 결합

Hasturk, Roodbergen, Ursavas, Schrotenboer의 2025년 arXiv 사전공개본은 공급·수요가 확률적인 동적 재고-경로 문제에서 **MIP 기반 실행 가능 행동 선택 + 사후결정 상태 가치함수**를 결합한 Constrained Reinforcement Learning(CRL)을 제안한다. 2026년 12월호 Transportation Research Part E 216, 105207로 배정된 저널 버전이 공개되어 있으나, 이 보고서 작성 시점은 2026-11-29이므로 연도 비교의 기본 인용은 2025년 arXiv 버전으로 한다. [R16]

논문의 구조를 일반화하면 다음과 같다.

\[
a_t^* =
\arg\min_{a\in A(s_t)}
\left[
c(s_t,a)+\widehat V(\tilde s_t(a))
\right]
\]

- \(s_t\): 현재 상태
- \(A(s_t)\): 현재 상태에서 실행 가능한 행동 집합
- \(c(s_t,a)\): 즉시 운송·처리 비용
- \(\tilde s_t(a)\): 행동 후 불확실 사건이 발생하기 전의 사후결정 상태
- \(\widehat V\): 학습된 미래 비용 근사치

핵심은 신경망이 임의의 차량·수량 조합을 출력한 뒤 사후 수리하는 것이 아니라, MIP가 처음부터 실행 가능한 행동만 선택하게 하는 것이다. 학습은 주로 불확실한 미래 비용을 근사한다.

논문은 작은 \(N=3\) 고객, 차량 \(q=2\) 사례 10개에서 CRL과 LCRL의 최적성 차이를 각각 1.8%, 2.3%로 보고했다. LCRL은 CRL보다 평균 비용이 10% 개선됐지만 계산 부담이 더 컸다. 반면 \(N=5\), \(q=3\), 5기간 lookahead, 20개 시나리오의 단순 시나리오 트리 MIP는 CRL보다 평균 비용이 15% 높았고 한 상태의 계산시간이 약 100배 길었다. 이 수치는 수소 공급의 단일 품목·직접 배송·동질 차량 가정에 해당하며, 자동차 다품목 키트에 그대로 이전되지 않는다. 그러나 **짧은 실행 가능 최적화 + 학습 가치함수**가 긴 시나리오 트리보다 현실적일 수 있다는 설계 신호다. [R16]

---

## 3. 제어이론: rolling horizon, terminal cost, 이벤트 시간

### 3.1 모델예측제어(MPC)

MPC는 현재 상태에서 일정 구간을 최적화하고 첫 행동만 실행한 다음, 새 관측을 받아 다시 최적화한다. 자동차 물류에서는 매 틱 전체 미래를 확정하는 대신, 현재의 차량·재고·작지·도크 상태와 앞으로의 예측 분포를 이용해 근거리 계획을 만들고 사건이 발생할 때 갱신하는 방식이다.

\[
\min_{a_{t:t+L-1}}
E\left[
\sum_{k=0}^{L-1}
\ell(x_{t+k},a_{t+k},\xi_{t+k})
+
V_f(x_{t+L})
\right]
\]

subject to

\[
x_{t+k+1}=f(x_{t+k},a_{t+k},\xi_{t+k})
\]

\[
x_{t+k}\in X,\quad a_{t+k}\in A(x_{t+k})
\]

- \(L\): 예측 구간
- \(\ell\): 정지·지각·재고·운송의 단계 비용
- \(V_f\): 종단 비용 또는 terminal value
- \(\xi\): 불확실 수요·공급·운송시간·고장
- \(X,A\): 상태·행동 제약

실행은 \(a_t^*\) 하나만 하고, \(t+1\) 또는 다음 재계획 사건에서 다시 계산한다. 유한 구간 끝에 \(V_f\)나 \(X_f\)를 두지 않으면 MPC가 계획 끝 이후의 재고 고갈이나 미완료 배치를 과소평가할 수 있다. 온라인 생산 스케줄링의 terminal inventory constraints가 이 문제를 다룬다. [R01]

Tang 등(2022)은 공정산업의 lot sizing 및 scheduling에서 수요와 설비능력의 양방향 불확실성을 예측하고 MPC로 계획을 갱신하는 구조를 제안했다. Elman 신경망 예측과 생산 스케줄 최적화를 연결한 사례다. 이 논문은 생산계획과 예측을 묶는 구조의 근거이지, 자동차 인바운드 트럭에 대한 검증은 아니다. [R03]

### 3.2 Max-plus 이벤트 모델과 연료 터미널

연료 터미널의 탱크로리 적재·출차 문제는 작업 선후관계와 자원 가용 시각을 max-plus 모델로 표현하고, 모델예측제어로 차량 작업을 스케줄링했다. Max-plus 대수의 기본 연산은 다음과 같다.

\[
a\oplus b=\max(a,b),\qquad
a\otimes b=a+b
\]

작업 \(j\)가 선행 작업 \(i\)와 자원 준비를 기다리는 경우 시작 시각은 일반적으로 다음 형태로 표현된다.

\[
t_j =
\max\left(
r_j,\
\max_{i\in Pred(j)}(t_i+p_i+\tau_{ij})
\right)
\]

- \(r_j\): 작업의 릴리스 시각
- \(p_i\): 선행 작업 처리시간
- \(\tau_{ij}\): 이동·전달시간
- \(Pred(j)\): 작업 \(j\)의 선행 작업 집합

Gonçalves와 da Cunha(2021)는 브라질 연료 유통 터미널의 탱크로리 스케줄링에서 max-plus MPC를 사용했다. 논문에서 보고한 기준 설정은 WIP 42.7% 감소, 리드타임 41.4% 감소와 생산성 2.8% 감소의 교환관계였다. 파라미터를 조정한 설정에서는 WIP와 리드타임을 각각 34.7% 줄이면서 생산성 손실을 완화했다. 이는 터미널의 작업 선후관계·대기열·차량 출차 제어 결과이며, 공급업체 간 장거리 도로 운송의 성과가 아니다. [R02]

이 방법은 공장 게이트, 하역장, 도크, 내부 야드처럼 이벤트 선후관계가 뚜렷한 구간에 유용하다. 도로 주행시간이 확률적이고 운전자 휴식 규칙이 있는 전체 네트워크에는 확률적 시간 모델과 함께 써야 한다.

### 3.3 실제 유연 작업장과 계획 갱신 시간

Flamini, Freda, Nicosia(2026)는 제약 생산의 실제 다중 자원 유연 작업장 문제를 MILP로 모델링했다. 클린룸·기계·작업자 등 자원을 동시에 고려하고, 동적으로 들어오는 작업에 맞춰 계획을 갱신했다. 2개월 계획을 5일 단위로 갱신하는 설정에서 업데이트 계산시간은 사례별 평균 약 13–51초, 보고된 최적성 차이는 약 11–28%였다. 오프라인 전체 계획의 큰 MILP는 30개 작업 사례에서 1시간 제한 안에 유효한 해를 찾기 어려운 반면, 주기적 재계획은 더 큰 작업 집합을 처리했다. [R13]

이 결과는 30초 틱마다 모든 생산·운송 결정을 완전 최적화해야 한다는 생각을 지지하지 않는다. 생산/재고 계획은 더 긴 구간에서, 트럭의 다음 행동은 이벤트 발생 시점에서 갱신하는 다중 시간척도 구조가 더 적절할 수 있다. 다만 13–51초라는 계산시간은 논문 인스턴스와 하드웨어의 결과이며 우리 시스템의 실행시간 보장은 아니다.

### 3.4 재사용 가능한 제어 도구

Fiedler 등(2023)의 do-mpc는 비선형·경제적 MPC, robust multi-stage MPC, 이동구간 상태/파라미터 추정(MHE)을 제공하는 Python 도구다. 코드 라이선스는 LGPL-3.0이다. [R23]

이 도구는 열·유체·공정의 연속 동역학 또는 예측 모델에 적합하다. 반면 트럭 경로, 차량 정수 배정, 적재량, 시간창, 운전자 법규처럼 조합적 정수 제약이 큰 문제를 그대로 해결하는 완성형 차량 스케줄러는 아니다. 연속 MPC와 정수 최적화가 필요한 운송계획은 별도 계층으로 분리해야 한다.

---

## 4. 대기행렬·fork-join과 타 산업의 동기화

### 4.1 로봇 모바일 풀필먼트: 재고 보충과 피킹은 같은 로봇 풀을 경쟁한다

Lamballais, Roy, Woumans(2022)는 로봇 모바일 풀필먼트 시스템에서 주문 피킹과 재고 보충이 같은 로봇·작업대 자원을 공유하는 문제를 다뤘다. 모델은 nested fork-join queueing network와 2상태 Markov-modulated Poisson process(MMPP) 수요를 사용한다. 고정 자원 배분 대신 피킹/보충 간 자원을 동적으로 재배분하는 정책을 분석했다. [R06]

논문은 특정 설정에서 최적 고정 정책과 비교해 비용을 최대 52.18% 줄일 수 있다고 보고한다. 중요한 가정은 재배분에 setup cost가 없다는 점이다. 로봇을 보충에서 피킹으로 바꾸는 데 별도의 이동·전환 비용이 거의 없는 시스템이다. 자동차 도로 트럭은 위치 재배치, 운전시간, 휴식, 적재, 도크, 빈 차 이동 비용이 있으므로 이 비율은 이전할 수 없다.

이 연구에서 이전 가능한 것은 숫자가 아니라 구조다.

- 차량/로봇을 피킹 또는 보충처럼 다른 임무에 배분한다.
- 수요가 시간에 따라 달라지면 고정 배분이 비효율적일 수 있다.
- 자원 재배분의 편익과 전환 비용을 함께 모델링해야 한다.
- 배치 완료는 여러 병렬 작업 중 가장 늦은 작업이 끝나는 시각에 의해 결정된다.

### 4.2 Physical Internet 허브: 주문·공정·정보 동기화

Leung, Lee, Ouyang(2022)은 전통 창고에서 Physical Internet(PI) 허브로의 전환을 다루며, Total Inbound Synchronization Strategy를 제안했다. 이 연구의 핵심은 세 계층을 함께 맞추는 것이다. [R07]

1. **주문 동기화:** 주문에 필요한 PI-SKU를 묶어 보충·출고 계획에 연결
2. **공정 동기화:** 입고·분류·보충·출고 작업의 시간과 처리능력을 맞춤
3. **정보 동기화:** IoT/디지털 정보로 주문·재고·운송 상태를 공유

논문 시뮬레이션에서 내부 이동거리는 80.9%, 사이클당 운송 횟수는 85.5%, 보충 구역 방문 횟수는 79.8% 감소했다. 이는 60분 사이클의 도심 물류 허브에서 나온 결과로, 자동차 공급망의 장거리 트럭 운송비 절감률로 사용할 수 없다. 이전 가능한 것은 “입고 보충”과 “주문 이행”을 분리하지 않고 하나의 물류 작업으로 묶는 구조다. [R07]

### 4.3 병원: 수술 일정·재고·자재 운반의 동시 조정

Bhosekar 등(2023)은 실제 병원의 9개월 수술 데이터로 재고 관리와 자재 운반을 함께 조정하는 이산사건 시뮬레이션을 만들었다. 현재 방식, Two-Batch, JIT의 세 가지 운영 시나리오를 비교했다. 재고 수준이 낮아지는 실험 조건에서 현재 방식의 평균 수술 지연은 0.42분에서 31.27분으로 커졌고, Two-Batch는 0.01분에서 5.12분, JIT는 0분에서 1.47분이었다. 이 값은 해당 병원 데이터·도구 준비·수술 운영 시나리오에서 나온 것이며, 자동차 생산의 지각 비용으로 직접 환산할 수 없다. [R08]

자동차 공장으로 이전할 수 있는 원리는 다음과 같다.

- 재고 목표를 낮추는 결정은 내부 운반의 빈도·시각과 함께 해야 한다.
- “재고가 충분한가”와 “필요한 시각에 사용 장소에 있는가”는 다른 질문이다.
- 자재 준비와 생산 시작을 서로 독립적인 계획으로 두면, 재고 절감이 라인 정지나 작업 지연으로 바뀔 수 있다.

### 4.4 병원 수술 예약 정보: 사전 정보의 경제적 가치

Chan, Görgülü, Sarhangian(2024)은 선택 수술(elective surgery)의 예약 정보(Advance Booking Information, ABI)를 수술 소모품 재고 결정에 반영했다. 수술 일정은 수개월 앞서 예약될 수 있지만, 실제 소모품 사용량은 수술이 끝나야 알 수 있으므로 ABI는 완전한 미래 정보가 아니다. 저자들은 주문 리드타임 이후 한 기간의 예약 정보만 추가해도 특정 비용 구조에서는 편익의 상당 부분을 얻을 수 있다고 보고했다. 실제 데이터 사례에서 서비스 수준을 위반하지 않으면서 평균 재고를 최대 26% 줄였다. 이 편익은 backlog 비용이 보유 비용에 비해 크고 수술이 충분히 일찍 예약되는 조건에서 나타났다. [R11]

자동차에 이전할 점은 확정 작지·확정 생산계획의 정보를 재고와 차량 계획에 함께 쓰는 것이다. 아직 릴리스되지 않은 수요를 확정 주문처럼 다루면 안 된다. 이 논문은 단일 품목의 주기적 재고 검토 문제이므로 다품목 BOM·트럭 경로의 직접 검증은 아니다.

### 4.5 수술실 일정과 재사용 도구 재고의 공동 최적화

Bhosekar 등(2026)은 수술실 스케줄과 수술 도구 재고/대여를 통합하는 모델을 제안했다. 보고된 실험에서 비용은 최대 6.65% 감소했고, 평균 도구 대여량은 약 72% 줄었으며, 최적성 차이는 1% 미만이었다. 이 연구는 주간 선택 수술 일정이 사전에 알려지고 수술 시간·도구 수요가 계획 가능한 환경을 가정한다. 응급 수술이나 자동차 부품의 확률적 공급 차질을 직접 다루지 않는다. [R12]

자동차에 이전할 수 있는 것은 returnable rack·용기·전용 치공구처럼 회수·재사용 자산이 있는 경우다. 이들 자산의 회수·세척·재배치와 생산 일정을 함께 계획할 수 있다. 일반 소모성 부품의 재고 최적화로 결과를 확대 해석하면 안 된다.

### 4.6 공항 지상조업: 시뮬레이션을 최적화 안에 넣고 신뢰도를 측정

Guimarans와 Padrón(2022)은 공항 지상조업 차량·작업 배정을 확률적으로 계획했다. 실제 항공기 도착 데이터를 사용하고, 지상조업 서비스 시간과 이동 지연을 시나리오로 생성해 1,000개 Monte Carlo 시나리오에서 계획을 평가했다. 서비스 시간은 비대칭 삼각분포, 이동 지연은 로그정규분포 등으로 표현했다. [R09]

논문은 개별 작업의 평균 지연뿐 아니라 “한 시나리오 안의 모든 항공기 turnaround가 기준 시간 안에 끝나는가”라는 시스템 신뢰도 지표를 썼다. 15분 허용 기준의 시나리오 신뢰도 \(r_{15}\)는 10개 인스턴스에서 기존 온라인 디스패처가 0–0.67, 제안한 stochastic sequence iterative method(SSIM)가 0.84–1.00으로 보고됐다. 이 지표는 **모든 turnaround가 기준을 만족한 시나리오의 비율**이며 개별 작지 OTIF와 같지 않다. [R09]

자동차에 이전할 점은 다음과 같다.

- 평균 ETA만 최소화하지 말고 공동 시나리오에서 정지/납기 위험을 측정한다.
- 개별 작지 OTIF와 “모든 공장/배치가 문제없이 운영된 시나리오 비율”을 함께 보고한다.
- 가장 위험한 운송·도크·부품 조합을 중심으로 계획을 반복 개선한다.

공항의 15분 허용치, 지상조업 서비스 시간 분포, 항공기 turnaround 결과는 자동차 트럭에 직접 적용할 수 없다.

### 4.7 전자상거래 창고: 피킹과 차량 출차를 순차적으로 동기화

Ouyang, Leung, Shen, Huang(2024)은 피킹과 배송을 반드시 하나의 거대한 공동 최적화 문제로 풀지 않고, 주기적으로 전달되는 배송 결정에 맞춰 피킹 순서를 조정하는 Dynamic Order Picking Problem with Delivery Decisions를 제안했다. MDP와 CNN 예측을 사용해 가까운 미래의 배송 결정을 예측하고, 차량의 도크 대기시간을 줄이는 선택적 피킹 정책을 만들었다. 23개 인스턴스에서 피킹 능력이 제한된 경우 세 기준 정책보다 우수하고 자원 부족에 더 강건했다고 보고한다. 정확한 개선 백분율은 공개 초록에서 **not found**. [R10]

자동차 공장에서는 트럭 도착이 확정되기 전에 필요한 부품을 피킹·키팅·도크 앞에 준비하되, 너무 일찍 준비해 과잉 WIP를 만들지 않도록 할 수 있다. 이 연구는 창고 피킹과 배송을 대상으로 하며, 공장 배치 시작과 공급업체 간 운송을 함께 다루지는 않는다.

---

## 5. 경제학: 부품·차량·정보의 가치는 상태에 따라 바뀐다

### 5.1 단일한 부품 단가가 아니라 상태 의존 한계가치

부품 \(i\)의 가치가 고정된 한 숫자라고 가정하면, 같은 부품도 어떤 배치에 필요한지, 다른 부품이 준비되었는지, 어느 공장이 기다리는지에 따라 달라지는 가치를 놓친다.

상태 \(s\)에서 최적 미래 비용을 \(V_t(s)\)라 하면, 공장 \(p\)에 부품 \(i\) 한 단위를 더 보유하는 한계가치는 다음과 같이 정의할 수 있다.

\[
\lambda_{pi,t}
=
V_t(s)-V_t(s+e_{pi})
\]

- \(e_{pi}\): 공장 \(p\)의 품목 \(i\) 재고를 한 단위 늘리는 상태 변화
- \(\lambda_{pi,t}>0\): 해당 재고가 기대 미래 비용을 줄이는 정도

이는 동적 가치함수의 유한 차분 정의다. 선형계획 완화에서는 재고/용량 제약의 dual variable을 근사적인 그림자가격으로 쓸 수 있지만, 정수 생산·차량·AND-join이 있는 원래 문제에서는 LP dual을 정확한 한계가치로 해석할 수 없다.

### 5.2 키트의 보완성: 부품별 점수를 더하면 안 되는 이유

배치에 A와 B가 모두 필요하다고 하자. A만 도착하거나 B만 도착하면 생산을 시작할 수 없지만, 둘이 함께 준비되면 배치가 시작된다. 따라서 부품 A와 B의 가치에는 보완성이 생긴다.

\[
\Delta V(A,B)
\ne
\Delta V(A)+\Delta V(B)
\]

단순 예에서 A만 보유하거나 B만 보유한 상태의 즉시 생산가치는 0일 수 있지만, A와 B를 함께 보유한 상태에서는 라인 정지 비용을 피할 수 있다. 그러므로 각 부품의 독립적인 긴급도 점수만 합산하면 마지막 필수 부품을 잘못 평가할 수 있다.

권고는 다음과 같다.

- 후보 운송계획의 가치는 완전 키트·배치 단위로 계산한다.
- 그림자가격은 대량 후보를 빠르게 걸러내는 근사치로 사용한다.
- 최종 행동 선택은 시뮬레이션 또는 가치함수 기반 do/hold 차이로 검증한다.
- 한 트럭이 여러 부품을 한 번에 가져오는 경우, 번들 운송의 가치를 부품별 점수 합으로 대체하지 않는다.

### 5.3 정보의 가치(Value of Information)

완전한 미래 정보를 갖는 경우와 현재 정보만으로 결정하는 경우의 비용 차이를 정보의 가치로 정의할 수 있다.

\[
VOI =
\min_a E_{\xi}[J(a,\xi)]
-
E_{\xi}\left[\min_a J(a,\xi)\right]
\ge 0
\]

- \(a\): 재고·운송·생산 결정
- \(\xi\): 미래 수요·공급·운송시간
- 첫 항: 미래를 모르는 상태에서 최선의 행동을 선택한 기대비용
- 둘째 항: 미래를 알고 각 상황에 맞춰 행동했을 때의 기대비용

실제 사전 정보는 완전하지 않으므로, 조건부 예측분포를 이용한 정보의 가치가 필요하다. Chan 등(2024)의 ABI 결과는 예약 정보가 충분히 일찍 들어오고 backlog 비용이 높은 경우 재고를 줄이면서 서비스 수준을 유지할 수 있음을 보여준다. [R11]

자동차 적용에서는 확정 작지·확정 출하·생산계획의 정보 가치를 분리해서 평가할 수 있다. “미래 주문을 더 많이 예측하면 항상 좋아진다”는 결론은 아니다. 정보가 늦거나 자주 변경되거나 예측 오차가 크면 재고와 운송계획을 오히려 흔들 수 있다.

### 5.4 지역 비용과 전체 비용의 인센티브

Liu 등(2025)은 다단계 재고 네트워크에서 HAPPO를 적용했다. 각 에이전트가 전체 시스템 비용만 최소화하거나 자기 비용만 최소화하는 것보다, 자기 비용과 전체 비용을 섞은 보상으로 학습할 때 더 나은 전체 비용을 얻었다고 보고했다. 정보 공유는 학습 단계에만 수행하고 실행 시에는 지역 관측만 쓰는 centralized training, decentralized execution 구조다. [R17]

이 결과는 공장별·운송팀별 지역 KPI만 최적화하면 전역 비용이 나빠질 수 있음을 시사한다. 반대로 전역 비용만 각 에이전트에 주면 지역 의사결정의 학습이 불안정할 수도 있다. 다만 이 논문은 재고 주문 에이전트의 문제이며 차량 이동·도크·생산 배치가 포함된 것은 아니다.

---

## 6. 통계와 실험 설계: 공통난수, 시뮬레이션 최적화, 검열

### 6.1 같은 시드를 쓰는 것과 공통난수는 다르다

정책 A와 B의 결과를 같은 시나리오에서 비교하면 시나리오 간 변동을 상쇄할 수 있다. 시드 \(s\)의 정책별 비용을 \(J_s^A,J_s^B\)라 하고 짝지은 차이를 다음처럼 둔다.

\[
D_s=J_s^A-J_s^B
\]

그 분산은 다음과 같다.

\[
Var(D)=Var(J^A)+Var(J^B)-2Cov(J^A,J^B)
\]

공분산이 양수면 같은 난수를 쓰는 것이 분산을 줄인다. 공분산이 음수면 오히려 분산이 늘 수 있으므로 실제 \(\widehat{Cov}\) 또는 \(\hat\rho\)를 확인해야 한다. 같은 정수 seed만 전달했다고 공통난수가 보장되는 것은 아니다. 정책 A가 난수를 한 번 더 소비하면 뒤의 순차 난수 호출이 정책 B와 어긋날 수 있다.

권장 구현은 난수 스트림을 수요, 공급, 운송시간, 도로사건, 설비고장 등 원천별로 분리하고, 가능하면 물리적 사건 ID 또는 개체 ID에 대응하는 난수 하위 스트림을 쓰는 것이다. SimOpt는 MRG32k3a 기반 난수 스트림과 공통난수·부트스트랩·data farming을 지원하는 시뮬레이션 최적화 실험 테스트베드다. [R20][R21]

### 6.2 시뮬레이션 정책 튜닝과 최종 검증을 분리

Pearce, Poloczek, Branke(2022)는 Bayesian Optimization에서 시드 자체를 최적화 변수처럼 모델링하는 Knowledge Gradient for Common Random Numbers(KG-CRN)를 제안했다. 기존 시드를 재사용해 정책 간 비교 분산을 줄이는 것과 새로운 시드를 요청해 특정 시드에 과적합하지 않는 것을 함께 조절한다. [R20]

이 방법은 레버·정책 파라미터를 찾는 개발 단계에 유용하다. 그러나 최종 정책의 성능을 보고할 때는 튜닝에 사용하지 않은 새로운 시드와 보드로 다시 평가해야 한다. 그렇지 않으면 같은 시나리오를 반복 사용한 결과가 일반화 성능처럼 보일 수 있다.

### 6.3 짝지은 신뢰구간과 표본 수

짝지은 시드 \(s=1,\ldots,n\)의 비용 차이 \(D_s\)를 사용한다.

\[
\bar D=\frac{1}{n}\sum_{s=1}^{n}D_s,\qquad
s_D^2=\frac{1}{n-1}\sum_{s=1}^{n}(D_s-\bar D)^2
\]

짝지은 t 신뢰구간은 다음과 같다.

\[
\bar D
\pm
t_{n-1,1-\alpha/2}
\frac{s_D}{\sqrt n}
\]

표본 수는 사전 실험에서 얻은 짝지은 차이의 표준편차 \(s_D\), 최소 의미 효과 \(\delta\), 유의수준 \(\alpha\), 검정력 \(1-\beta\)로 정한다.

\[
n\approx
\left(
\frac{z_{1-\alpha/2}+z_{1-\beta}}{\delta/s_D}
\right)^2
\]

이 식은 정규 근사에 기반한 설계식이다. 실제 정책 비교에는 보드별 군집 효과, 다중 정책 비교, 비대칭 비용분포를 함께 고려해야 한다. 표본 수를 15개나 30개로 고정하는 것이 모든 보드에서 충분하다는 근거는 **not found**.

### 6.4 유한 시뮬레이션 종료 시 미완료 작지는 우측 검열이다

작지 \(j\)의 릴리스 시각을 \(R_j\), 실제 완료 시각을 \(C_j\), 시뮬레이션 종료 시각을 \(H\)라 하자. 종료 시 완료되지 않은 작지는 완료시간이 \(H\)보다 크다는 사실만 관측된다.

\[
T_j=C_j-R_j
\]

\[
\widetilde T_j=
\min(T_j,H-R_j),\qquad
\delta_j=\mathbf 1(C_j\le H)
\]

\(\delta_j=0\)이면 종료 시점에 우측 검열된 관측이다. Kaplan–Meier 생존함수 추정량은 다음과 같다.

\[
\widehat S(t)=
\prod_{u\le t}
\left(1-\frac{d_u}{n_u}\right)
\]

- \(d_u\): 시각 \(u\)에 완료된 작업 수
- \(n_u\): 시각 \(u\) 직전까지 아직 완료되지 않고 관측 중인 작업 수

제한평균 완료시간(RMST/RMTC)은 다음과 같다.

\[
RMTC(\tau)=\int_0^\tau \widehat S(t)\,dt
\]

Zhang 등(2022)은 우측 검열 데이터에서 restricted survival benefit을 추정하는 방법을 다뤘고, 공항 지상조업 연구도 작업 완료/지연을 survival function으로 표현했다. [R09][R22]

주의할 점은 생존분석이 미완료 작지의 최종 지각비용을 자동으로 알아내지는 않는다는 것이다. 관측 구간 이후의 지각 꼬리는 추가 가정이나 추가 관측 없이 식별되지 않는다. 종료 이후 신규 작지 릴리스만 중단하고 기존 작업을 완료까지 계속 실행하는 drain-to-completion 평가를 별도로 두거나, 명시적인 terminal value 모델을 둬야 한다. RMTC는 종료 전 제한 구간의 완료시간 요약이지, 완료 시점에 한 번 부과하는 최종 지각비용과 동일하지 않다.

---

## 7. 머신러닝: 예측, 제약 행동 선택, 다중 에이전트

### 7.1 AGV와 생산 스케줄링의 deep RL

Tang 등(2025)은 lot-streaming hybrid flow shop과 AGV를 함께 스케줄링하는 multi-objective deep RL 접근을 제안했다. 27개 인스턴스에서 기존 비교 방법 대비 makespan 23.17%, 기계 유휴시간 43.78%, AGV 이동거리 9.12% 감소를 보고했다. [R14]

이 결과는 생산 단계 간 AGV 운반과 기계 스케줄을 통합하는 것이 의미 있음을 보여준다. 그러나 논문 설정은 3단계 lot-streaming hybrid flow shop이며, AGV 속도·이동시간과 작업 조건이 제한적으로 모델링되어 있다. 장거리 도로 트럭, 여러 공급업체, 차량 운전자 시간 규칙, 다품목 키트, 확률적 도크·교통 차질을 포함한 결과가 아니다. 이 백분율을 자동차 인바운드 개선 예상치로 쓰면 안 된다.

### 7.2 DRL + 다단계 확률계획의 혼합

Stranieri 등(2024)은 공급망 생산계획과 재고/배송 결정을 하나의 강화학습 정책으로 모두 학습하는 대신, DRL이 생산량 결정을 하고 multi-stage stochastic programming이 배송 결정을 담당하는 혼합 구조를 제안했다. 논문은 순수 기준 정책보다 나은 결과를 보고하지만, 공개 초록에서 자동차 물류로 이전할 수 있는 보편적 개선 백분율은 **not found**. [R15]

이 구조는 다음처럼 나눠 적용할 수 있다.

- 생산량/배치 계획: 수요와 설비 상태에 따라 학습 정책 또는 MPC
- 차량·적재·경로: 실행 가능성을 보장하는 정수 최적화
- 불확실 미래: 시나리오 비용 또는 학습 가치함수
- 최종 평가: 원래 이산사건 시뮬레이터

### 7.3 다단계 재고망의 다중 에이전트 RL

Liu 등(2025)은 serial supply chain과 supply network에서 HAPPO를 적용했다. 3·4·5단계 재고망 실험에서 학습에 필요한 episode 수는 중앙집중 정보 공유가 제한 정보 공유보다 적었고, 예를 들어 3단계에서는 각각 260±33, 311±47 episodes로 보고됐다. HAPPO는 PPO보다 낮은 전체 비용과 덜 심한 bullwhip effect를 보고했다. 다만 무작위 배송 손실 조건의 demand fluctuation amplification은 HAPPO 50.22%, PPO 75.99%, non-stationary base-stock 30.02%로, 모든 지표에서 모든 휴리스틱보다 낫다는 뜻은 아니다. [R17]

자동차 공장에 적용할 때는 공장·공급업체·운송팀을 개별 에이전트로 만들 수 있지만, 실행 중 실시간 정보가 완전히 공유되지 않는 상황이 아니라면 중앙 최적화가 더 단순할 수 있다. 다중 에이전트는 정보 분리나 규모 확장 때문에 필요한 경우에만 검토하는 편이 낫다.

### 7.4 RL의 산업 적용 성숙도와 일반화

Mayerhoff와 Schmidt(2026)의 생산계획·제어 RL 체계적 문헌 검토는 196개 연구를 분석하고, 실제 생산에 가까운 자율 운영으로 이어지는 연구가 제한적이라고 보고한다. 저자들의 성숙도 분류에서 연구의 약 87%가 초기 단계(Level 1)에 머물렀다. [R18]

Kolb, Panzer, Gronau(2024)의 조립 시스템 DRL 일반화 문헌 검토는 38개 연구를 검토했고, 27개가 현실 작업을 단순화하거나 범위를 축소한 환경을 사용했다고 보고한다. 시뮬레이션에서 높은 성능을 얻는 것과 다른 공장·다른 제품·다른 고장·다른 운송 조건으로 일반화되는 것은 별도 검증 문제다. [R19]

따라서 RL을 첫 번째 생산 정책으로 채택하기보다는 다음 조건을 충족한 후 후보로 다루는 편이 안전하다.

- 실행 가능 행동을 수학적 제약으로 보장
- 훈련/검증/최종 홀드아웃 시드와 보드를 분리
- 수요·공급·운송시간 분포를 훈련 중 다양화
- 원래 비용장부와 OTIF를 그대로 사용
- 모든 정책에 동일한 난수 시나리오를 적용
- 미실행 shadow mode로 기존 정책과 행동 차이를 먼저 측정

---

## 8. 공개 데이터·벤치마크·오픈소스 구현

아래는 이번 관점에서 새로 확인한 도구다. 기존 보고서에서 다룬 일반 VRP·OR-Tools·ALNS 목록을 반복하지 않는다. 라이선스는 GitHub 저장소의 LICENSE 파일 또는 저장소 메타데이터를 기준으로 적었다. 코드 라이선스가 데이터 파일의 재배포 권리까지 자동으로 보장하지는 않는다.

| 자산 | 공개 범위와 쓸 수 있는 부분 | 접근 조건 | 우리 문제와의 차이 |
|---|---|---|---|
| FabricatioRL [R25] | 이벤트 기반 생산 스케줄링 RL 환경. 작업장·공정·운송시간을 포함한 생산 실험 기반 | MIT | 공개 README가 설명하는 한계: 제한된 운송 차량 자원/차량 선택이 충분히 모델링되지 않고, 다중 job source/sink를 직접 지원하지 않음. 전체 공급망 인바운드 대체재는 아님. |
| SCIMAI-Gym [R15][R26] | 공급망 재고관리 Gym 환경. 생산/재고 정책과 DRL·다단계 확률계획 혼합을 실험하기 좋음 | MIT | 기본 환경은 단순화된 2단계 재고 네트워크이며, 실제 차량 경로·운송 리드타임·다품목 BOM·도크를 갖춘 자동차 물류 모델은 아님. |
| Stockpyl [R24][R27] | 단일·다단계 재고 최적화 및 시뮬레이션. SSM/GSM 기반 multi-echelon inventory optimization | MIT | 차량 경로·생산 배치·공장 정지의 결합은 없음. 프로젝트용 다품목 BOM/재고 엔진으로 사용하기 전에 제품별 lead time·disruption 제약을 확인해야 함. |
| SimOpt [R21][R28] | 시뮬레이션 최적화 실험 테스트베드. MRG32k3a 난수 스트림, CRN, bootstrap, data farming | MIT | 실제 자동차 인바운드 데이터는 아니며, 실험·정책 파라미터 튜닝 방법의 재사용 자산 |
| RL4CO [R29] | 조합최적화용 RL 벤치마크/라이브러리. 논문은 27개 환경과 23개 baseline을 소개 | MIT | 차량 경로·조합최적화의 알고리즘 비교에는 유용하지만, 생산/재고/배치 AND-join이 통합된 공장 시뮬레이터는 아님. |
| do-mpc [R23][R30] | 비선형·경제적·robust multi-stage MPC와 MHE 도구 | LGPL-3.0 | 연속 동역학 제어에 적합. 트럭 배정·경로·정수 적재 문제의 완성형 MILP 솔버는 아님. |
| Advance Booking Information case study [R11][R31] | 수술 예약정보 기반 재고 연구의 전체 코드와 시뮬레이션 입력 파일 | 코드 MIT. 저장소의 데이터 파일별 별도 권리/재배포 조건은 **not found** | 병원 단일 품목 재고 사례이며 자동차 BOM·차량 경로 데이터는 아님. 데이터 파일은 별도 사용권을 확인해야 함. |
| HAPPO multi-echelon inventory code [R17][R32] | 다단계 재고망 HAPPO 구현을 확장하는 코드 | 저장소 LICENSE **not found** | 코드는 열람 가능하지만 재사용 권한이 명시되지 않아 라이선스 확인 전 복사·배포 금지. |

### 8.1 저장소 URL과 라이선스

- FabricatioRL: https://github.com/malerinc/fabricatio-rl — GitHub 저장소 메타데이터는 MIT로 표시. 논문: Rinciog & Meyer, 2021 Winter Simulation Conference, https://doi.org/10.1109/WSC52266.2021.9715366
- SCIMAI-Gym: https://github.com/frenkowski/SCIMAI-Gym — MIT. 논문: Stranieri et al. (2024), https://doi.org/10.1016/j.cie.2024.110589
- Stockpyl: https://github.com/LarrySnyder/stockpyl — MIT. Snyder (2023), INFORMS TutORials in Operations Research, https://doi.org/10.1287/educ.2023.0256
- SimOpt: https://github.com/INFORMSJoC/2022.0011 — MIT. Eckman, Henderson & Shashaani (2023), https://doi.org/10.1287/ijoc.2022.0186
- RL4CO: https://github.com/ai4co/rl4co — MIT. Berto et al. (2025), ACM SIGKDD 2025, https://doi.org/10.1145/3711896.3737433
- do-mpc: https://github.com/do-mpc/do-mpc — LGPL-3.0. Fiedler et al. (2023), https://doi.org/10.1016/j.conengprac.2023.105676
- Advance Booking Information: https://github.com/surgical-supply-inventory-control/advance-booking-information — MIT. Chan et al. (2024), https://doi.org/10.1287/msom.2021.0063
- HAPPO multi-echelon inventory: https://github.com/xiaotianliu01/Multi-Agent-Deep-Reinforcement-Learning-on-Multi-Echelon-Inventory-Management — LICENSE **not found**.

### 8.2 공개 데이터의 공백

| 데이터/논문 | 확인된 공개 범위 | 공개 데이터 상태 |
|---|---|---|
| 병원 자재 운반 DES (R08) | 9개월 실제 병원 수술 자료로 모델 검증 | 원시 병원 데이터의 공개 다운로드 URL **not found** |
| 수술 예약 ABI (R11) | 논문·보충자료·코드 저장소 및 simulation_inputs 폴더 | 코드 MIT. 입력 파일별 데이터 사용권/재배포권은 **not found** |
| 공항 지상조업 (R09) | 실제 항공기 도착 데이터 기반 1,000개 시나리오 실험 | 독립적인 원시 데이터셋 다운로드 URL **not found** |
| PI 허브 (R07) | 논문 안의 시뮬레이션 조건과 결과 | 재사용 가능한 공개 코드/데이터셋 **not found** |
| AGV lot-streaming RL (R14) | 27개 인스턴스의 결과 | 데이터는 요청 시 제공한다고 명시; 공개 코드 저장소 **not found** |
| 제약 공장 FJSP (R13) | 실제 공장 사례 및 MILP 실험 | 데이터/코드의 공개 다운로드 **not found** |
| 자동차 공급망 인바운드 | 공급업체, 품목 BOM, 차량 위치·경로, 작지·납기, 도크, 재고, 운전 규칙을 모두 포함한 실데이터 | **not found** |

결론적으로 공개 자산은 재고 모델, 생산 RL 환경, MPC, 시뮬레이션 통계 도구 등 **구성요소 벤치마크**로는 쓸 수 있다. 자동차 공급망 인바운드 시뮬레이터 전체를 대체하는 공개 데이터셋/코드는 확인되지 않았다.

---

## 9. 우리 사례에 이전 가능한 것과 이전하면 안 되는 것

| 인접 분야의 방법 | 이전 가능한 원리 | 이전하면 안 되는 것 / 경계 |
|---|---|---|
| 온라인 생산 스케줄링 terminal inventory constraints [R01] | 계획 끝의 재고를 품목별 독립 목표가 아니라 다품목 생산 가능성과 연결 | 논문의 정확한 선형 제약 계수·성능 수치를 자동차 BOM에 그대로 사용 |
| 확률적/강건 IRP [R04][R05][R33] | 공급·수요·ETA 시나리오와 recourse를 함께 최적화 | 논문 수요분포·차량 용량·고객 수·서비스 지표를 우리 보드에 그대로 이식 |
| max-plus MPC [R02] | 도크·야드·적재·출차 등 선후관계가 명확한 구간 | 전체 도로 운송의 확률적 지연과 운전자 법규를 결정론적 max-plus 하나로 대체 |
| fork-join queue [R06] | 배치 준비는 마지막 필수 부품 도착에 의해 결정됨 | 부품 도착이 독립이라고 가정해 개별 ETA 분포를 곱함 |
| PI 허브 동기화 [R07] | 주문·공정·정보 동기화를 한 운영 흐름으로 연결 | 내부 허브 이동거리 절감률을 장거리 트럭 절감률로 해석 |
| 병원 자재 DES [R08] | 재고 정책과 자재 운반을 함께 평가 | 수술 지연 분을 자동차 라인 정지 비용으로 환산 |
| 수술 ABI [R11] | 확정된 미래 작업계획의 정보가 재고/보충에 주는 가치 계산 | 예약/릴리스되지 않은 수요를 확정 주문으로 취급 |
| 공항 simheuristics [R09] | 시뮬레이션 시나리오로 계획의 시간창 신뢰도 평가 | 공항의 15분 기준과 항공기 turnaround를 자동차 OTIF로 동일시 |
| constrained RL [R16] | MIP로 행동 가능성을 보장하고 가치함수로 장기 비용 근사 | 단일 품목 수소 배송 문제의 상태·행동·보상·성능 수치를 자동차에 직접 적용 |
| HAPPO [R17] | 여러 공장/공급업체의 지역 의사결정과 전역 비용을 보상에서 조정 | 정보 공유가 완전한 시스템에서 다중 에이전트가 중앙 최적화보다 항상 낫다고 가정 |
| RL4CO/FabricatioRL/SCIMAI-Gym | 정책 비교·알고리즘 실험·환경 구조 참고 | 이들 벤치마크를 실제 자동차 인바운드 종단 검증으로 간주 |

### 9.1 권장 아키텍처

가장 타당한 조합은 하나의 알고리즘에 모든 기능을 넣는 것이 아니라 계층을 나누는 것이다.

1. **상태/예측 계층:** 공장별 품목 재고, 파이프라인 입고, 배치 필요량, 라인 상태, 차량/운전자/도크 상태를 통합하고 ETA·수요의 분포를 추정한다.
2. **생산·재고 계획 계층:** MPC 또는 MILP가 rolling horizon으로 생산/보충 계획을 만들고, terminal kit coverage 제약으로 계획 종료 이후의 생산 가능성을 유지한다.
3. **운송 실행 계층:** 차량 경로·적재·도크·법규를 만족하는 정수 최적화 또는 휴리스틱이 다음 실행 행동을 선택한다.
4. **시뮬레이션 평가 계층:** 상위 후보만 공통난수 시나리오로 평가하고, 비용·OTIF·키트 준비·꼬리위험을 계산한다.
5. **학습 계층:** 계산비용이 큰 미래 비용은 CRL형 사후결정 가치함수 또는 예측모델로 근사한다. 학습 정책은 안전 제약을 대체하지 않는다.

이 구조는 Dong–Maravelias terminal constraints, MPC, 공항 simheuristics, Hasturk 등의 constrained RL을 조합한 설계 제안이다. 단일 논문이 이 전체 아키텍처를 그대로 검증한 것은 **not found**.

---

## 10. 재현 가능한 시뮬레이션 검증 계획

### 10.1 검증 질문

- H1: 배치별 완전 키트 준비 시각을 직접 최적화하면 현재 운송 점수보다 정지+지각 비용을 줄이는가?
- H2: terminal kit coverage 제약은 품목별 독립 안전재고 제약보다 계획 종료 시점의 생산 가능성을 더 잘 보존하는가?
- H3: ETA/수요 시나리오를 쓰는 robust MPC가 평균 비용만 최적화하는 deterministic MPC보다 홀드아웃 보드에서 더 안정적인가?
- H4: MIP 실행 가능 행동 선택 + 사후결정 가치함수는 긴 시나리오 트리 최적화보다 계산시간 대비 좋은 정책을 제공하는가?

### 10.2 기준선과 비교군

| 팔 | 정책 | 목적 |
|---|---|---|
| B0 | 현재 tour-bundle + replenishment ranking 정책 | 기존 기준선 |
| B1 | 결정론적 rolling-horizon 계획 + 품목별 terminal safety stock | 단순 MPC 기준 |
| B2 | B1 + 다품목 terminal kit coverage 제약 | AND-join/terminal inventory 효과 분리 |
| B3 | B2 + 공급·수요·ETA 공동 시나리오 + chance constraint 또는 CVaR | 불확실성 처리 효과 |
| B4 | B3의 실행 가능 행동 선택을 MIP로 고정하고, 미래 비용은 사후결정 가치함수로 근사 | constrained RL/ADP 후보 |

B0는 기존 정책을 바꾸지 않는다. B1–B4는 한 번에 모두 변경하지 않고, B1 대 B2, B2 대 B3, B3 대 B4의 차이를 각각 분리한다.

### 10.3 실험 범위와 홀드아웃

- 기존 프로젝트와 동일한 30초 틱, 약 8.6일의 유한 시뮬레이션 지평을 유지한다.
- 개발/튜닝은 Leipzig와 Skoda 보드에서 수행한다.
- **홀드아웃 보드:** Spartanburg 보드 전체를 정책·파라미터 튜닝에서 제외하고 최종 평가에만 사용한다.
- **홀드아웃 불확실성:** 개발 데이터에서 추정한 운송시간 잔차의 상위 변동 구간을 이용해 ETA 분산이 큰 시나리오를 구성한다. 특정 퍼센트의 임의 지연을 추가하지 않고, 실제 보정 잔차 분포의 분위수로 정의한다.
- 시드 풀은 개발, 검증, 최종 홀드아웃으로 완전히 분리한다. 개발 시드로 정책을 선택하고, 검증 시드로 파라미터를 고정한 뒤, 최종 홀드아웃 시드는 마지막 한 번만 연다.
- 파일럿 짝지은 시드로 \(s_D\)를 추정하고, 최소 의미 효과 \(\delta\), 유의수준, 검정력으로 최종 \(n\)을 계산한다. 사전 실험 없이 특정 시드 수가 충분하다고 가정하지 않는다.

### 10.4 공통난수 설계

수요·공급·운송시간·도로사건·설비고장 난수 스트림을 분리한다. 정책 A와 B가 같은 시드에서 같은 외생 사건을 경험하도록 한다. 정책별로 내부 난수 소비 순서가 달라져도 외생 사건이 서로 다른 사건으로 밀리지 않도록 entity/event-keyed random stream을 사용한다.

각 시드에서 다음을 저장한다.

- 외생 수요·공급·교통·고장 시나리오 식별자
- 정책별 의사결정 시각과 선택 행동
- 배치별 필요 부품과 각 부품의 가용 시각
- 차량 위치·적재·운전자 시계·도크 대기
- 정지·지각·재고·차량 비용의 원장 항목

### 10.5 1차·2차 결과변수

**1차 결과**

\[
J_{core}=J_{stop}+J_{tardy}
\]

기존 프로젝트의 핵심 손실인 라인 정지 비용과 작지 지각 비용을 우선 비교한다. 전체 비용 \(J_{total}\)은 별도 보고한다.

**서비스·동기화 결과**

- OTIF: 시뮬레이션 안에서 납기가 도래한 작지 중 납기까지 닫힌 비율
- KOT: 계획된 배치 중 완전 키트가 요구 시각까지 준비된 비율
- \(T_b^{kit}\): 배치별 마지막 필수 부품의 가용 시각
- \(\Delta_b^{sync}\): 첫 부품과 마지막 부품의 가용 시각 차이
- \(W_b^{starve}\): 라인이 준비된 뒤 완전 키트를 기다리는 시간
- \(W_b^{kit-hold}\): 완전 키트가 준비된 뒤 라인/기계를 기다리는 시간
- 공장/품목별 재고 부족 빈도와 부족량
- 전체 시스템 무정지 시나리오 비율

**운송·자원 결과**

- 트럭 주행거리, 빈 차 거리, 적재율
- 도크 대기시간과 방문 횟수
- 운전자 운전/휴식 법규 위반
- 차량 유휴시간, 상류/조립 공장별 납품량

**꼬리위험·통계 결과**

- 총비용의 평균, 중앙값, p90/p95
- \(CVaR_{0.95}(J_{core})\) 등 사전 지정한 꼬리위험
- 짝지은 비용 차이의 평균과 신뢰구간
- 정책별 계산시간의 중앙값/p95

### 10.6 종료 시점의 미완료 작지 처리

현재 장부처럼 종료 시점에 미완료 작지의 지각비용이 0으로 남으면 정책 간 비교가 왜곡될 수 있다. 이를 본 실험에서 숨기지 말고 두 결과를 나눠 보고한다.

1. **고정 지평 결과:** 원래 8.6일 지평의 OTIF, KOT, 정지, 재고, 종료 시 미완료 작지 수를 보고한다. 미완료 작지는 생존분석에서 우측 검열로 취급한다.
2. **Drain-to-completion 보조 결과:** 원래 지평 이후 신규 작지 릴리스만 중단하고 기존 작지는 동일 정책으로 완료될 때까지 계속 실행한다. 최종 작지 지각비용과 최종 총비용을 계산한다.

Drain-to-completion은 원래 유한 지평 운영과 다른 보조 평가이므로 1차 지표를 대체하지 않는다. 두 결과가 다른 정책 순위를 만들면 그 차이를 보고한다.

### 10.7 방법을 기각하는 조건

다음 중 하나라도 발생하면 해당 방법은 이 실험에서 채택 근거를 얻지 못한 것으로 판정한다.

- B2/B3/B4의 홀드아웃 \(J_{core}\) 개선이 사전 등록한 최소 의미 효과 \(\delta\)에 미달한다.
- 비용은 감소했지만 OTIF가 사전 등록한 비열등성 한계를 넘어서 악화된다.
- 운전자 운전·휴식 규칙 위반 또는 불가능한 적재·도크 배정이 새로 발생한다.
- 개발 보드에서는 좋아도 홀드아웃 Spartanburg에서 비용/OTIF 개선이 사라진다.
- 예측한 ETA/키트 준비시간의 p90 또는 p95가 홀드아웃에서 심하게 과소포착되어 chance constraint의 명목 신뢰도를 달성하지 못한다.
- 최적화 계산시간이 운영에서 사전 등록한 최대 의사결정 시간을 초과한다.
- terminal kit 제약이 생산 가능성을 높이지 않고 재고·운송 비용만 증가시킨다.
- 정책이 미래 실현값을 사용하거나 공통난수 대응이 깨져 짝지은 비교가 유효하지 않다.

### 10.8 최소 검증 순서

1. 2개 필수 부품의 작은 AND-join 예제로 \(T_b^{kit}=\max_i A_{bi}\)와 독립 ETA 근사 오차를 검증한다.
2. 한 공장·한 도크·제한된 차량의 작은 사례에서 B0/B1/B2를 완전 탐색 또는 정확한 MIP 결과와 비교한다.
3. Leipzig에서 시나리오 수와 계산시간을 늘리며 B2/B3의 품질-시간 곡선을 측정한다.
4. 개발 시드에서 파라미터를 고정한 뒤 Spartanburg 홀드아웃으로 최종 평가한다.
5. 최종 정책은 drain-to-completion 및 검열 보정 지표를 함께 보고한다.

---

## 11. 권고: 이번 관점이 우리 문제를 어떻게 바꾸는가

| 권고 | 이번 관점에서 바뀌는 점 | 근거 |
|---|---|---|
| 배치의 공급 준비를 AND-join으로 모델링 | SKU별 평균 ETA가 아니라 마지막 필수 부품의 가용 시각과 완전 키트율을 1차 지표로 둔다 | fork-join RMFS [R06], 병원 자재 DES [R08] |
| 생산·재고·운송의 rolling-horizon 통합 | 차량 경로만 최적화하지 않고 terminal kit coverage와 생산 투입 가능성을 함께 제약한다 | 온라인 생산 terminal inventory [R01], MPC [R02][R03] |
| 확률적 ETA와 공급 시나리오 | 평균 비용뿐 아니라 chance constraint·CVaR·홀드아웃 신뢰도를 함께 본다 | 강건 IRP [R05][R33], 공항 simheuristics [R09] |
| 자원 재배분 비용 명시 | 차량을 상류 보충/조립 공급 사이에서 옮길 때 실제 이동·휴식·도크·재배치 비용을 포함한다 | RMFS 동적 자원 재배분 [R06], 연료 터미널 MPC [R02] |
| 미래 계획 정보의 가치 측정 | 확정 작지·생산계획을 재고·운송에 반영하고, 미확정 예측은 별도 확률로 취급한다 | 병원 ABI [R11], PI 허브 정보 동기화 [R07] |
| 학습 정책은 제약 안에서만 행동 | MIP 실행 가능 행동 + 사후결정 가치함수로 미래 비용을 근사하고, 순수 PPO는 기준 비교로 둔다 | 제약 RL [R16], 다중 에이전트 재고 [R17] |
| 정책 비교의 통계 설계 강화 | 공통난수 스트림을 물리 사건에 정렬하고, 튜닝 시드와 최종 홀드아웃 시드를 분리한다 | KG-CRN [R20], SimOpt [R21] |
| 미완료 작지의 검열을 별도 처리 | 고정 지평 성능과 drain-to-completion 최종 지각비용을 함께 보고한다 | 공항 survival [R09], right-censored survival [R22] |
| 공개 코드는 구성요소로만 사용 | 재고·RL·MPC·실험 설계의 모듈은 재사용하되 자동차 인바운드 전체 검증으로 간주하지 않는다 | FabricatioRL·Stockpyl·SimOpt·RL4CO·do-mpc [R21][R23][R24][R25][R26][R27][R28][R29][R30] |

**최종 판단:** 가장 먼저 구현할 것은 새로운 강화학습 알고리즘이 아니다. 배치별 완전 키트 준비 시각과 종단 키트 가능성을 측정하고, 생산·재고·운송의 rolling-horizon 계획을 연결하는 것이다. 그 다음 확률적 시나리오와 constrained RL을 추가한다. 최근 연구의 수치상 개선폭은 대개 특정 병원·창고·공항·연료 터미널·수소 배송 조건에서 나온 것이므로, 우리 보드에서 재현되기 전까지 예상 개선률로 사용하지 않는다.

---

## 12. 참고문헌 및 원문 URL

### 운영연구·생산 스케줄링·재고-경로

**[R01]** Dong, J. & Maravelias, C.T. (2021). “Terminal inventory level constraints for online production scheduling.” *European Journal of Operational Research*, 295(1), 102–117.  
https://doi.org/10.1016/j.ejor.2021.02.029

**[R02]** Gonçalves, M.V. & da Cunha, A.E.C. (2021). “Scheduling tank trucks at a fuel distribution terminal using max-plus model-based predictive control.” *Journal of Process Control*, 103, 8–18.  
https://doi.org/10.1016/j.jprocont.2021.04.007

**[R03]** Tang, L. et al. (2022). “A Model Predictive Control for Lot Sizing and Scheduling Optimization in the Process Industry under Bidirectional Uncertainty.” *Computers & Industrial Engineering*, 172, 108373.  
https://doi.org/10.1016/j.cie.2022.108373

**[R04]** Alvarez, A. et al. (2021). “An inventory routing problem under stochastic supply and demand.” *Omega*, 102, 102304.  
https://doi.org/10.1016/j.omega.2020.102304

**[R05]** Cui, S., Long, D.Z., Qi, J. & Zhang, L. (2023). “Inventory Routing Problem under Uncertainty.” *Operations Research*, 71(1), 378–395.  
https://doi.org/10.1287/opre.2022.2407

**[R33]** Timonina-Farkas, A., Ceryan, O. & Gürler, Ü. (2022). “Limiting the impact of supply chain disruptions in the face of distributional uncertainty in demand.” *Production and Operations Management*, 31(7).
https://doi.org/10.1111/poms.13781

**[R13]** Flamini, M., Freda, R. & Nicosia, G. (2026). “Dynamic and multi-resource flexible job shop scheduling in pharmaceutical manufacturing: A MILP-based decision support tool.” *Computers & Operations Research*, 191, 107438.  
https://doi.org/10.1016/j.cor.2026.107438

### 제어 도구

**[R23]** Fiedler, F., Karg, B., Lüken, L., Brandner, D., Heinlein, M., Brabender, F. & Lucia, S. (2023). “do-mpc: Towards FAIR nonlinear and robust model predictive control.” *Control Engineering Practice*, 140, 105676.  
https://doi.org/10.1016/j.conengprac.2023.105676

### 창고·병원·공항·타 산업 동기화

**[R06]** Lamballais, T., Roy, D. & Woumans, G. (2022). “Dynamic policies for resource reallocation in a robotic mobile fulfillment system with time-varying demand.” *European Journal of Operational Research*, 300(3), 937–952.  
https://doi.org/10.1016/j.ejor.2021.09.001

**[R07]** Leung, E.K.H., Lee, C.K.M. & Ouyang, Q. (2022). “From traditional warehouses to Physical Internet hubs: the total inbound synchronization strategy.” *International Journal of Production Economics*, 244, 108353.  
https://doi.org/10.1016/j.ijpe.2021.108353

**[R08]** Bhosekar, A., Ekşioğlu, S., Işık, T. & Allen, R. (2023). “A discrete event simulation model for coordinating inventory management and material handling in hospitals.” *Annals of Operations Research*, 320(2), 603–630.  
https://doi.org/10.1007/s10479-020-03865-5

**[R09]** Guimarans, D. & Padrón, S. (2022). “A stochastic approach for planning airport ground support resources.” *International Transactions in Operational Research*.  
https://doi.org/10.1111/itor.13092

**[R10]** Ouyang, Z., Leung, E.K.H., Shen, C. & Huang, G.Q. (2024). “Synchronizing order picking and delivery in e-commerce warehouses under community logistics.” *Transportation Research Part E: Logistics and Transportation Review*, 188, 103631.  
https://doi.org/10.1016/j.tre.2024.103631  
저자 accepted manuscript: https://livrepository.liverpool.ac.uk/3182211/

**[R11]** Chan, J., Görgülü, B. & Sarhangian, V. (2024). “Inventory Management with Advance Booking Information: The Case of Surgical Supplies and Elective Surgeries.” *Manufacturing & Service Operations Management*, 26(3), 931–951.  
https://doi.org/10.1287/msom.2021.0063  
Code: https://github.com/surgical-supply-inventory-control/advance-booking-information  
License: MIT

**[R12]** Bhosekar, A., Işık, T. & Ekşioğlu, S.D. (2026). “Integrated operating room scheduling and surgical instrument inventory management: Models, algorithms, and cost-saving insights.” *Computers & Operations Research*, 191, 107427.  
https://doi.org/10.1016/j.cor.2026.107427

### 머신러닝·강화학습

**[R14]** Tang, Y. et al. (2025). “Integrated scheduling of multi-objective lot-streaming hybrid flowshop with AGV based on deep reinforcement learning.” *International Journal of Production Research*.  
https://doi.org/10.1080/00207543.2024.2373426

**[R15]** Stranieri, A. et al. (2024). “Combining deep reinforcement learning and multi-stage stochastic programming for production planning and inventory control in supply chains.” *Computers & Industrial Engineering*, 197, 110589.  
https://doi.org/10.1016/j.cie.2024.110589  
Code: https://github.com/frenkowski/SCIMAI-Gym  
License: MIT

**[R16]** Hasturk, U., Schrotenboer, A.H., Roodbergen, K.J. & Ursavas, E. (2025). “Constrained Reinforcement Learning for the Dynamic Inventory Routing Problem under Stochastic Supply and Demand.” arXiv:2503.05276.  
https://arxiv.org/abs/2503.05276  
2026 journal version: *Transportation Research Part E: Logistics and Transportation Review*, 216, 105207.  
https://doi.org/10.1016/j.tre.2026.105207

**[R17]** Liu, X., Hu, M., Peng, Y. & Yang, Y. (2025). “Multi-Agent Deep Reinforcement Learning for Multi-Echelon Inventory Management.” *Production and Operations Management*, 34(7), 1836–1856.  
https://doi.org/10.1177/10591478241305863  
Code: https://github.com/xiaotianliu01/Multi-Agent-Deep-Reinforcement-Learning-on-Multi-Echelon-Inventory-Management  
Repository LICENSE: not found

**[R18]** Mayerhoff, J. & Schmidt, M. (2026). “Reinforcement learning for autonomous production planning and control: A systematic literature review.” *Journal of Manufacturing Systems*, 89, 440–466.  
https://doi.org/10.1016/j.jmsy.2026.06.003

**[R19]** Kolb, L., Panzer, M. & Gronau, N. (2024). “Generalizability of deep reinforcement learning in assembly systems: a systematic literature review.” *Journal of Intelligent Manufacturing*.  
https://doi.org/10.1007/s10845-024-02546-5

### 통계·시뮬레이션 최적화·생존분석

**[R20]** Pearce, M., Poloczek, M. & Branke, J. (2022). “Bayesian Optimization Allowing for Common Random Numbers.” *Operations Research*, 70(6), 3457–3472.  
https://doi.org/10.1287/opre.2021.2208

**[R21]** Eckman, D.J., Henderson, S.G. & Shashaani, S. (2023). “SimOpt: A Testbed for Simulation-Optimization Experiments.” *INFORMS Journal on Computing*, 35(2), 495–508.  
https://doi.org/10.1287/ijoc.2022.0186  
Code: https://github.com/INFORMSJoC/2022.0011  
License: MIT

**[R22]** Zhang, Z. et al. (2022). “Restricted survival benefit with right-censored data.” *Biometrical Journal*, 64(4), 696–713.  
https://doi.org/10.1002/bimj.202000392

### 공개 구현·벤치마크

**[R24]** Snyder, L.V. (2023). “Stockpyl: A Python Package for Inventory Optimization and Simulation.” *INFORMS TutORials in Operations Research*, 156–197.  
https://doi.org/10.1287/educ.2023.0256  
Code: https://github.com/LarrySnyder/stockpyl  
License: MIT

**[R25]** Rinciog, C. & Meyer, R. (2021). “FabricatioRL: An Open-Source Reinforcement Learning Environment for Production Scheduling.” *Winter Simulation Conference 2021*.  
https://doi.org/10.1109/WSC52266.2021.9715366  
Code: https://github.com/malerinc/fabricatio-rl  
GitHub repository metadata license: MIT

**[R26]** SCIMAI-Gym — supply chain inventory management RL environment.  
https://github.com/frenkowski/SCIMAI-Gym  
License: MIT

**[R27]** Stockpyl source repository.  
https://github.com/LarrySnyder/stockpyl  
License: MIT

**[R28]** SimOpt source repository.  
https://github.com/INFORMSJoC/2022.0011  
License: MIT

**[R29]** Berto, F. et al. (2025). “RL4CO: an Extensive Reinforcement Learning for Combinatorial Optimization Benchmark.” *ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD 2025)*.  
https://doi.org/10.1145/3711896.3737433  
Code: https://github.com/ai4co/rl4co  
License: MIT

**[R30]** do-mpc source repository.  
https://github.com/do-mpc/do-mpc  
License: LGPL-3.0

**[R31]** Advance Booking Information source repository.  
https://github.com/surgical-supply-inventory-control/advance-booking-information  
Code license: MIT; dataset-specific license: not found

**[R32]** HAPPO multi-echelon inventory source repository.  
https://github.com/xiaotianliu01/Multi-Agent-Deep-Reinforcement-Learning-on-Multi-Echelon-Inventory-Management  
Repository LICENSE: not found

---

## 13. 최종 한 줄 결론

우리 문제는 차량 경로 최적화만이 아니라 **마지막 필수 부품의 도착, 배치 시작 가능 시각, 차량·도크 자원, 계획 종료 후 키트 가능성을 함께 맞추는 확률적 동기화 문제**다. 우선 AND-join 계측과 terminal kit constraints를 추가하고, MPC·시나리오 평가·제약 RL은 그 다음 단계로 검증하는 것이 타 산업의 최근 근거와 가장 잘 맞는다.
