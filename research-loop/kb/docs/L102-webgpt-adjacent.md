---
id: L102-webgpt-adjacent
question_id: L102
domain: dispatch-loading
source: webgpt-adjacent
title: 출발을 미루는 혼적 정책의 채움·납기 절충
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 모아 싣기와 채워 출발 기준
---
# L102 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# L102 — 이웃 분야 · 최근 동향

## 0. 범위, 조사 경계와 결론

이번 보고서는 기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/L102/webgpt.md 를 먼저 읽고 작성했다. 기존 보고서가 이미 다룬 기본 시간·수량·혼합 트리거의 정의, 해상 컨테이너의 적재율 범위, Cargo 2000, Amazon Last Mile 사례, 고전적 shipment consolidation 문헌은 반복하지 않는다. 여기서는 2021–2026년의 인접 분야가 같은 의사결정을 어떻게 풀었는지에 집중한다.

**핵심 결론**

1. 출발 임계값을 보편적인 적재율 하나로 정할 근거는 찾지 못했다. 최근 OR 연구는 누적 지연·배송비용에 기반한 동적 비용 임계값과 수량 임계값을 결합하고, 통계·제어 연구는 미래 도착과 서비스 위험을 반영하며, 3D 적재 VRP 연구는 매 정차 후 실제 적재 가능성을 다시 검사한다. 이들을 결합하는 편이 단일 고정 적재율보다 근거가 강하다.  
   출처: Gautam & Geunes (2024), https://doi.org/10.1287/serv.2022.0042 ; Sluijk et al. (2023), https://doi.org/10.1287/trsc.2022.1154 ; Leloup et al. (2026), https://doi.org/10.1111/itor.70264

2. 정책의 두 층을 분리해야 한다. **물리적 가능성은 매번 참이어야 하는 하드 제약**이고, **지금 출발할지 더 기다릴지는 비용·서비스 수준을 비교하는 경제적 결정**이다. 확률적 수요의 용량 초과 확률을 제한하는 chance constraint는 미래에 아직 도착하지 않은 화물의 불확실성에만 적용한다. 이미 manifest에 확정된 화물의 실제 중량·부피·축하중·적재 위치를 확률로 완화해서는 안 된다.  
   출처: Sluijk et al. (2023), https://doi.org/10.1287/trsc.2022.1154 ; Xu & Ouyang (2026), https://doi.org/10.1016/j.cor.2025.107258

3. 트랙터, 트레일러, 화물은 하나의 “트럭” 객체나 하나의 비용으로 합치지 않는 것이 좋다. 2024–2026년의 trailer-swapping, swap-body, airport baggage drop-and-pull 연구는 트랙터와 트레일러의 작업·대기·교체 시점을 분리해 최적화한다. 화물은 다시 shipment/handling-unit 단위로 분리해야 납기·대기·적재공간 기여도를 측정할 수 있다.  
   출처: Xue et al. (2024), https://doi.org/10.1109/TITS.2024.3428555 ; Peng et al. (2025), https://doi.org/10.1016/j.trc.2025.105188 ; IFORS 2026 baggage transport abstract, https://www.euro-online.org/conf/ifors2026/treat_abstract?paperid=290

4. 실제 입고 manifest와 실제 출발 시각, 트랙터 ID, 트레일러 ID, 정차별 적재 상태를 모두 연결한 **완전 공개 실증 데이터셋은 찾지 못했다**. 실제 운영 로그는 HCS Depot, Valencia, 일본 컨테이너 터미널, TradeLens/Cargo iQ 등에 존재하지만 원시 데이터는 비공개·요청제한·집계 공개다. 공개 데이터는 3D 적재·시간창 벤치마크, 트랙터 텔레매틱스, object-centric 모의 이벤트 로그 등 부분별로 조합해야 한다.  
   출처: HCS Depot 연구, https://doi.org/10.15480/882.4694 ; Valencia 연구, https://doi.org/10.3390/su15108053 ; 일본 터미널 연구, https://doi.org/10.3390/logistics10020051 ; World Bank 물류 추적 보고서, https://lpi.worldbank.org/sites/default/files/2024-05/IDU1898e51581445914e9218cd110f8195f5a07f.pdf

**판정 용어**

- **확립된 결과**: 여러 연구에서 반복되거나, 수학적 제약·데이터 정의로 명확하게 성립하는 것.
- **일반적 실무**: 항만·창고·택배 등에서 실제 운영 또는 공개 사례가 확인되지만, 특정 임계값의 보편성을 뜻하지 않는 것.
- **논쟁 중 / 조건부**: 모델 가정·비용함수·도착분포·운영방식에 따라 결과가 바뀌는 것.

---

## 1. 운영적 정의: 무엇을 언제 결정하는가

### 1.1 관측 단위는 shipment가 아니라 후보 출발 의사결정이다

출발 여부를 판단하는 관측 단위는 다음의 후보 trip bundle 하나다.

\[
b_t=(k,\tau,\rho,M_t)
\]

- \(t\): 의사결정 시각. 시뮬레이터에서는 tick 또는 이벤트 시각.
- \(k\): 후보 트랙터(tractor).
- \(\tau\): 후보 트레일러(trailer).
- \(\rho=(s_0,s_1,\ldots,s_m)\): 현재 검토 중인 수거·배송 정차 순서.
- \(M_t\): 시각 \(t\)에 실제로 출발 manifest에 넣을 수 있는 준비 완료 화물 집합.
- 행동: 출발(release), 대기(hold), 재계획(replan), 또는 다른 트랙터·트레일러 조합 선택.

따라서 “적재율이 80%인가?”만 묻는 것은 불완전하다. 같은 80%라도 트레일러의 사용 가능 부피·허용중량·내부 구조, 화물의 도착지와 납기, 수거할 정차의 시간창, 트랙터의 운행 가능 시간, 다음 도착 예정 화물의 분포에 따라 지금 출발하는 편이 유리할 수도 있고 기다리는 편이 유리할 수도 있다. 동적 order fulfillment 연구는 누적 대기·배송 비용을 출발 trigger로 사용하고, 동적 VRP 연구는 현재 요청과 미래 요청의 가치를 함께 평가한다.  
출처: Gautam & Geunes (2024), https://doi.org/10.1287/serv.2022.0042 ; Zhang et al. (2023), https://doi.org/10.1016/j.ejor.2022.07.026

### 1.2 “소량 화물”은 절대 수량이 아니라 호환 가능한 트레일러 대비 상대량이다

화물 \(i\)에 대해 최소한 다음을 기록한다.

- \(v_i\): 포장·팔레트·취급단위를 포함한 점유 부피 \([\mathrm{m^3}]\).
- \(m_i\): 질량 \([\mathrm{kg}]\).
- \(l_i,w_i,h_i\): 포장 외형 치수 \([\mathrm{m}]\).
- \(r_i\): 준비 완료 시각(ready time).
- \(d_i\): 납기 또는 배송 시간창의 끝.
- \(o_i,\,g_i\): 수거지와 배송지.
- \(c_i\): 취급·온도·위험물·적재방향 등 호환성 속성.

트레일러 \(\tau\)에 대해 사용 가능 부피 \(V_\tau\), 허용 적재중량 \(W_\tau\), 바닥·축·구획 제약을 둔다. 부피 이용률과 중량 이용률은 서로 다른 지표다.

\[
U_V(t)=\frac{\sum_{i\in M_t}v_i}{V_\tau},
\qquad
U_W(t)=\frac{\sum_{i\in M_t}m_i}{W_\tau}
\]

여기서 \(U_V\)의 분모는 트랙터 용량이 아니라 선택된 트레일러의 실제 사용 가능 부피다. 화물 개수만 세는 quantity proxy는 크기 차이가 큰 화물에 적합하지 않다. 3D loading VRP 연구는 상자별 치수·질량·회전·적재 패턴을 별도 변수로 둔다.  
출처: Leloup et al. (2026), https://doi.org/10.1111/itor.70264 ; Wang et al. (2025), https://doi.org/10.1016/j.tre.2025.104032

### 1.3 결정 시각에 알 수 있는 정보와 알 수 없는 정보

결정 시점 \(t\)에서 정책이 사용할 수 있는 정보 집합을 \(\mathcal I_t\)로 둔다.

| 정보 묶음 | 결정 시점에 알려진 값 | 예측으로만 다룰 값 |
|---|---|---|
| 화물 / manifest | 도착·준비 완료된 shipment, 치수·중량·부피, 출발지·목적지, 납기, 취급 호환성 | 아직 도착하지 않은 소량 화물의 수·도착 시각·크기 |
| 트레일러 | ID, 사용 가능 여부, 사용 가능 부피·중량, 적재 형상, 축·구획 제한 | 향후 회수·정비·교체 가능 시각 |
| 트랙터 / 운전자 | ID, 호환 가능한 트레일러, 위치, 현재 운행·휴식 상태, 가용 시간 | 미래 교통·대기·고장 |
| 정차 / 경로 | 현재 계획된 정차, 서비스 시간 추정치, 시간창, 이미 발생한 정차 이벤트 | 시간대별 이동시간·도크 대기시간 |
| 공장 / 고객 | 알려진 수요·재고·작업지시·납기·부족 비용 | 미래 소비량·추가 작업지시 |
| 정책 이력 | 마지막 출발, 대기 중인 화물의 나이, 이전 예측과 실제 오차 | 미래의 실제 도착·교통 상태 |

중요한 경계는 “현재 시각에 관측 가능한 사실”과 “예측 분포”를 분리하는 것이다. 실제 출발 이후에 알게 된 도착 manifest나 실제 소요시간을 출발 결정의 입력으로 사용하면 look-ahead leakage가 된다. HCS Depot 연구는 실제 gate-in/gate-out과 예약 정보를 별도로 사용해 시간대별 트럭 유입량을 예측했고, TradeLens 데이터는 consignment·transport equipment·shipment 및 이벤트를 연결한다.  
출처: Nakilcioğlu et al. (2022), https://doi.org/10.15480/882.4694 ; World Bank 물류 추적 보고서, https://lpi.worldbank.org/sites/default/files/2024-05/IDU1898e51581445914e9218cd110f8195f5a07f.pdf

### 1.4 “도착”, “준비 완료”, “출발”은 서로 다른 이벤트다

최소한 다음 시각을 분리해야 한다.

- \(t_i^{arr}\): 화물이 집하장·도크에 실제 도착한 시각.
- \(t_i^{ready}\): 검수·분류·포장·상차 준비가 완료된 시각.
- \(t_d^{dep}\): 화물을 실은 후보 trip의 실제 출발 시각.
- \(t_{ij}^{arr}\), \(t_{ij}^{dep}\): trip이 정차 \(j\)에 도착하고 떠난 시각.
- \(t_i^{del}\): 화물 \(i\)의 배송 완료 시각.

출발 대기시간은 \(t_d^{dep}-t_i^{ready}\)로 계산한다. 도크 도착부터 출발까지의 전체 체류시간을 사용하면 검수·상차 대기와 consolidation 대기를 혼합하게 된다. HCS Depot의 데이터 스키마는 gate-in/out과 loading/unloading 시작·종료를 별도 필드로 둔다.  
출처: Nakilcioğlu et al. (2022), https://doi.org/10.15480/882.4694

---

## 2. 매 정차 후 물리적·시간적 가능성을 다시 확인하는 모델

### 2.1 화물 상태는 정차마다 갱신한다

정차 \(j\)를 마친 뒤 트레일러에 실려 있는 화물 \(i\)의 상태를 \(x_{ij}\)로 둔다. 수거 여부 \(p_{ij}\), 배송 여부 \(q_{ij}\)는 각각 0 또는 1이다.

\[
x_{i,j+1}=x_{ij}+p_{ij}-q_{ij},
\qquad x_{ij}\in\{0,1\}
\]

분할 수거·분할 배송이 허용되면 \(x_{ij}\)는 0/1 대신 화물 수량 또는 취급단위 수의 정수값으로 둔다. 모든 leg \(\ell=(j,j+1)\)에서 다음을 다시 검사한다.

\[
\sum_i x_{i\ell}v_i \le V_\tau,
\qquad
\sum_i x_{i\ell}m_i \le W_\tau
\]

이 검사는 출발 시점 한 번으로 끝나지 않는다. 수거 정차에서는 부피·중량이 늘고, 배송 정차에서는 줄어든다. 따라서 매 정차 후와 다음 leg 진입 전에 다시 계산해야 한다. 특히 정차 순서가 달라지면 같은 화물 집합도 각 leg의 최대 적재량과 접근 가능성이 달라진다.

### 2.2 부피 이용률은 3D 적재 가능성의 대체물이 아니다

\[
\sum_i v_i x_{i\ell}\le V_\tau
\]

만 만족한다고 실제 적재가 가능한 것은 아니다. 3D loading VRP는 화물의 길이·너비·높이, 회전 가능 방향, 겹침 금지, 지지·안정성, 적재 순서, 배송 접근성을 다룬다. 2026년 Leloup·Paquay·Pironet 연구는 split pickups, 시간창, 상자 도달 가능성(reachability)과 적재 안정성을 함께 고려한다. Xu·Ouyang의 2026년 pallet-loading VRP는 세미트레일러의 하중 균형을 고객 배송 지점마다 검사한다.  
출처: Leloup, Paquay & Pironet (2026), https://doi.org/10.1111/itor.70264 ; Xu & Ouyang (2026), https://doi.org/10.1016/j.cor.2025.107258

세미트레일러의 축하중은 총중량만으로 결정되지 않고 화물의 종방향 위치에도 의존한다. 따라서 트레일러별 허용 축하중 \(A_{\tau,a}\)와 정차별 계산 축반력 \(R_{a,j}\)를 두고,

\[
R_{a,j}\le A_{\tau,a}\quad \forall a,j
\]

를 강제한다. 화물을 배송한 뒤에도 하중 중심이 이동할 수 있으므로, 출발 전 적합 판정만으로 이후 leg의 하중 균형을 보장할 수 없다. Xu·Ouyang (2026)은 이 문제를 pallet-loading VRP의 branch-and-cut 모델로 다루며, 세미트레일러의 load balance를 경로 전체에서 고려한다.  
출처: https://doi.org/10.1016/j.cor.2025.107258

### 2.3 수거·배송 시간창은 정차별 누적 시간으로 검사한다

정차 \(j\)의 도착시각을 \(A_j\), 출발시각을 \(D_j\), 서비스시간을 \(s_j\), 시간창을 \([a_j,b_j]\), 시간 의존 이동시간을 \(\tau_{j,j+1}(D_j,\omega)\)로 둔다.

\[
D_j=\max(A_j,a_j)+s_j,
\qquad
A_{j+1}=D_j+\tau_{j,j+1}(D_j,\omega)
\]

하드 시간창이면 \(A_j\le b_j\)가 필요하다. 화물 \(i\)에 대해 수거 정차 \(p(i)\)가 배송 정차 \(d(i)\)보다 앞서야 한다.

\[
A_{p(i)}\le A_{d(i)}
\]

시간창을 만족하지 못하는 trip은 부피 이용률이 높아도 feasible로 분류하지 않는다. 2026년 시간 의존 inventory routing 연구는 FIFO를 유지하기 위한 노드 대기와 시간 세분화를 명시적으로 모델링한다. 3L-SPVRP-TW 벤치마크는 split pickup, 시간창, 정차 도착·출발시각과 적재 패턴을 함께 제공한다.  
출처: Touzout et al. (2026), https://doi.org/10.1016/j.cor.2026.107577 ; Mendeley Data, https://data.mendeley.com/datasets/y9rf4nj7rd/1

### 2.4 트랙터와 트레일러는 서로 다른 자원이다

트랙터 \(k\)와 트레일러 \(\tau\)의 호환 여부를 \(g_{k\tau}\in\{0,1\}\)로 둔다. trip 시작 시 \(g_{k\tau}=1\)이어야 하고, 두 자원의 가용시간도 각각 충족해야 한다.

- 트랙터: 운행거리·운전시간·연료·운전자 임금·휴식·고장·동력계통.
- 트레일러: 적재 부피·허용중량·축하중·구획·적재 형상·정비·주차·연결/분리 시간.
- 화물: 부피·중량·치수·준비 시각·납기·수거/배송 위치·취급비용·지연비용.

트레일러 교환(swap-body / trailer swapping) 모델은 트랙터가 네트워크 노드에서 트레일러를 교체하고 다른 트레일러를 끌고 가는 운영을 명시한다. 2025년 Peng et al.의 branch-and-price 연구는 trailer-swapping 그룹 기반 set-partitioning 모델을 사용하고 최대 200개 운송 작업이 있는 인스턴스까지 exact algorithm으로 풀었다고 보고한다. 이 방식은 실제로 교환 지점과 분리 운영이 있을 때만 전이 가능하다.  
출처: Xue et al. (2024), https://doi.org/10.1109/TITS.2024.3428555 ; Peng et al. (2025), https://doi.org/10.1016/j.trc.2025.105188

### 2.5 비용 귀속도 분리한다

trip 비용을 단일 “truck cost”로 합치지 말고 다음처럼 기록한다.

\[
C_{\text{trip}}=
C_{\text{tractor}}(k)+
C_{\text{trailer}}(\tau)+
\sum_i C_{\text{freight}}(i)+
C_{\text{stops}}(\rho)
\]

예시 구성요소:

\[
C_{\text{tractor}}=
c_k^{km}D_k+c_k^{drive}T_k^{drive}
+c_k^{idle}T_k^{idle}+c_k^{fuel}F_k
\]

\[
C_{\text{trailer}}=
c_\tau^{time}T_\tau^{occupied}
+c_\tau^{km}D_\tau+c_\tau^{couple}N_\tau^{couple}
\]

\[
C_{\text{freight}}=
\sum_i \left[
h_i v_i W_i+
\pi_i q_i \max(0,t_i^{del}-d_i)
+S_i
\right]
\]

- \(D_k,D_\tau\): 트랙터·트레일러의 거리 [km].
- \(T_k^{drive},T_k^{idle},T_\tau^{occupied}\): 각 자원의 운행·공회전·점유시간 [h].
- \(F_k\): 연료 [L].
- \(W_i=t_i^{dep}-t_i^{ready}\): 화물의 출발 대기시간 [h].
- \(h_i\): 부피·시간당 보유/대기 비용 계수.
- \(\pi_i\): 수량·시간당 지각 비용 계수.
- \(S_i\): 화물 \(i\)의 재고부족·라인정지 등 영향 비용.
- \(N_\tau^{couple}\): 트레일러 연결·분리 횟수.

이 식은 프로젝트에 맞춘 권고 회계 구조이며, 특정 논문이 이 계수를 보편값으로 제공한다는 뜻은 아니다. 핵심은 트랙터의 주행시간과 트레일러의 점유시간, 화물의 지연·부족 비용을 별도 이벤트와 ID에 귀속하는 것이다. swap-body 연구는 트랙터·트레일러를 분리해 운영할 때 운전자 시간과 전체 운영비가 달라짐을 보이며, 항공 수하물 drop-and-pull 연구도 트랙터와 트레일러의 작업·대기 시간을 분리한다.  
출처: Xue et al. (2024), https://doi.org/10.1109/TITS.2024.3428555 ; IFORS 2026 baggage transport abstract, https://www.euro-online.org/conf/ifors2026/treat_abstract?paperid=290

공통 trip 고정비를 화물에 배분해야 한다면 부피-거리 또는 중량-거리 배분 규칙을 사전에 선언한다. 배분 결과를 물리적 feasibility 판정에 다시 넣어서는 안 된다. 비용 귀속은 회계·비교를 위한 것이고, 실제 적재 가능성은 별도 제약으로 계산한다.

---

## 3. 2021–2026 인접 분야의 방법과 최근 변화

### 3.1 확률적 clearing / order fulfillment: 고정 수량에서 누적 비용 임계값으로

2024년 Gautam·Geunes의 Service Science 논문은 주문이 들어올 때마다 즉시 출발하는 대신, 주문 대기와 배송 과정에서 누적되는 비용을 관측해 배치를 출발시키는 Z 정책을 연구한다. 이 논문의 Z(t)는 최초 주문 도착 이후 누적된 주문 대기·배송 비용이며,

\[
T(z)=\inf\{t:Z(t)\ge z\}
\]

로 정의되는 첫 임계값 도달 시각에 dispatch한다. Zq 정책은 누적 비용 임계값 \(z\) 또는 배치 수량 \(q^*\) 중 먼저 도달하는 조건으로 출발한다.

\[
\text{dispatch at }t
\iff
Z(t)\ge z \;\lor\; N(t)\ge q^*
\]

논문은 비용 임계값을 사용해 주문 지연과 배송비용을 함께 반영한다. 이 연구의 의미는 단순히 “더 채울 것인가?”가 아니라 “추가로 기다리는 동안 증가하는 비용이 지금 출발하는 비용보다 커졌는가?”를 판단한다는 데 있다. 다만 연구 모델은 Poisson 주문 도착, 추상화된 배송 위치·이동비용, order fulfillment 중심이다. 혼합 트레일러의 3D 적재, 축하중, 다중 수거·배송 시간창, 공장 라인정지를 직접 모델링하지 않는다.  
출처: Gautam & Geunes (2024), Service Science, https://doi.org/10.1287/serv.2022.0042

프로젝트에 맞게 이를 일반화하면 다음 action-value 비교가 된다.

\[
Q_D(s_t)=c_D(s_t)+
\mathbb E[V(S_{t+1})\mid s_t,\text{depart}]
\]

\[
Q_H(s_t)=c_H(s_t)+
\mathbb E[V(S_{t+1})\mid s_t,\text{hold}]
\]

\[
\text{depart iff }Q_D(s_t)\le Q_H(s_t)
\]

여기서 \(s_t\)는 현재 manifest·트랙터·트레일러·경로·공장상태, \(c_D\)는 지금 출발할 때의 즉시 비용, \(c_H\)는 한 번 더 기다릴 때의 대기·부족·지각 비용, \(V\)는 이후 상태의 기대 비용이다. 이 Bellman형 표현은 이 보고서의 적용 제안이며, Gautam·Geunes의 Z 정책과 동일한 원식이라고 주장하지 않는다. Z 정책은 이 비교를 빠르게 근사하는 설명 가능한 trigger로 사용할 수 있다.

### 3.2 같은 hybrid라도 어떤 비용함수인지에 따라 최적 정책이 바뀐다

Wei·Çetinkaya·Cline (2023)은 확률적 수요가 있는 단일 물류 노드에서 inbound replenishment와 outbound dispatch를 함께 분석한다. Poisson 도착을 가정한 분석 모델에서, 동일한 기대 replenishment/dispatch cycle 조건으로 비교하면 quantity-based policy가 hybrid, time-based policy보다 average order delay(AOD), average inventory, long-run average cost에서 유리한 결과를 보고한다. 이는 “hybrid가 항상 quantity보다 낫다”는 일반 법칙이 없음을 보여준다.  
출처: Wei, Çetinkaya & Cline (2023), Transportation Research Part E 175, 103135, https://doi.org/10.1016/j.tre.2023.103135

반면 Wei·Çetinkaya·Cline의 후속 논문은 지연 페널티가 선형이 아니라 평균 주문 제곱 지연(average order squared delay)과 같이 비선형일 때 practical quantity policy가 항상 최적이 아니며, hybrid policy가 비용 또는 서비스 성능에서 더 나을 수 있음을 보인다. 이 논문은 2025년 온라인 발표, 2026년 Transportation Research Part E 권호 게재다. 공개 초록에서 우리 문제에 그대로 쓸 수 있는 보편적인 부피 임계값이나 분 단위 대기 임계값은 찾지 못했다.  
출처: Wei, Çetinkaya & Cline, “Cost- and Service-based Comparison of Practical Policies for Stochastic Clearing under Nonlinear Delay Penalty,” Transportation Research Part E (2026), https://doi.org/10.1080/24725854.2025.2568452

따라서 비용이 선형일 때의 평균 지연 최적화 결과를, 지연 꼬리나 라인정지 페널티가 큰 제조 물류에 그대로 적용하면 안 된다. 평균 지연 AOD와 함께 지연의 제곱 평균 AOSD, P90/P95를 함께 봐야 한다.

\[
AOD=\frac{1}{N}\sum_{i=1}^{N}W_i
\quad [\mathrm{h/order}]
\]

\[
AOSD=\frac{1}{N}\sum_{i=1}^{N}W_i^2
\quad [\mathrm{h^2/order}]
\]

\(W_i\)는 shipment \(i\)의 대기 또는 지연시간, \(N\)은 평가 대상 shipment 수다. AOSD는 큰 지연을 더 크게 벌점화하지만 그 자체가 P95를 대체하지는 않는다.

### 3.3 제어·queueing: 서비스 수준을 관측해 임계값을 움직인다

승객 ride-matching 분야는 차량이 비어 있다고 즉시 매칭하지 않고, 승객 대기·취소·운전자 유휴 상태의 균형을 보고 매칭 임계값을 조절한다. Hu·Wang·Yu (2024)는 공간 모델에서 승객의 abandonment와 cancellation을 고려하고, expected pickup rate에 기반한 threshold policy와 최적성 조건을 제시한다.

\[
\mu_1(t)=\widetilde C\,Q(t)^{\alpha_1}Z_0(t)^{\alpha_2}
\]

여기서 \(Q(t)\)는 대기 승객 수, \(Z_0(t)\)는 유휴 운전자 수, \(\mu_1(t)\)는 시점별 매칭률 관련 상태 지표다. 이 논문의 최적 threshold 조건은 취소/포기와 배정/유휴 운전자 비율의 균형으로 표현된다.  
출처: Hu, Wang & Yu (2024), Operations Research, https://doi.org/10.1287/opre.2022.2399

화물로 전이할 수 있는 것은 “고정 대기시간 대신 대기열과 자원 여유를 함께 보는 상태 의존형 threshold”라는 구조다. 승객의 취소·포기율 자체는 화물에 그대로 전이할 수 없다. 화물에서는 이를 라인정지 위험, 납기 여유(slack), 재고부족 비용, shipment의 최대 허용 대기시간으로 바꿔야 한다. 즉, 대기 중 화물 수와 유휴 트랙터 수만이 아니라, 해당 화물이 늦어졌을 때 downstream plant에 미치는 영향까지 봐야 한다.

### 3.4 확률적 OR: 물리 용량과 미래 수요의 불확실성을 분리한다

Sluijk et al. (2023)은 stochastic demand를 가진 two-echelon VRP에 chance constraint를 적용한다. 예를 들어 차량이 방문할 고객들의 확률적 수요 합계가 용량을 초과하지 않을 확률을 제한한다.

\[
P\left(\sum_{i\in R}\xi_i\le Q\right)\ge \eta
\]

- \(\xi_i\): 고객 \(i\)의 확률적 수요.
- \(R\): 차량 경로에 배정된 고객 집합.
- \(Q\): 차량 용량.
- \(\eta\): 용량 초과를 피할 최소 확률 수준.

이 방식은 아직 확정되지 않은 future pickup/demand를 예상할 때 유용하다. 하지만 이미 manifest에 실린 화물의 실제 합계가 트레일러 허용중량을 넘는 경우를 \(95\%\) 확률로 허용하는 방식으로 쓰면 안 된다. 알려진 적재물은 deterministic hard constraint, 아직 도착하지 않은 수요만 chance constraint로 처리한다.  
출처: Sluijk et al. (2023), Transportation Science, https://doi.org/10.1287/trsc.2022.1154

Sluijk et al.은 demand correlation이 있는 경우 독립 가정이 route capacity risk를 과소평가할 수 있음을 보인다. 따라서 지역 공급업체의 동시 지연이나 특정 시간대의 군집 도착을 모델링할 때는 독립 Poisson만 가정하지 말고, 공통 원인으로 상관된 arrival scenario도 테스트해야 한다.  
출처: https://doi.org/10.1287/trsc.2022.1154

### 3.5 통계·예측: 평균 도착률보다 도착 분포와 예측 오차를 기록한다

HCS Depot 연구는 실제 gate-in/gate-out 및 appointment 정보를 이용해 시간대별 트럭 유입량을 예측했다. appointment 정보를 추가했을 때 hourly truck-rate 예측 MSE가 약 25% 개선되었다고 보고한다. 이는 appointment·예약 정보가 다음 시간대에 도착할 화물량을 예측하는 데 도움이 될 수 있다는 근거다. 다만 이 데이터는 빈 컨테이너 depot의 운영 데이터이며, 모든 화물의 부피·중량·상품 특성을 가진 제조 물류 데이터가 아니다. 원시 HCS 데이터도 논문에 공개되지 않았다.  
출처: Nakilcioğlu et al. (2022), https://doi.org/10.15480/882.4694

예측 입력은 점추정 \(\hat\lambda\) 하나로 축약하지 말고 다음 도착시각과 물량의 분포로 유지하는 것이 좋다.

\[
P(N_{t,t+H}=n\mid\mathcal I_t)
\]

\[
P(V_{t,t+H}\le v\mid\mathcal I_t),
\qquad
P(T_{\text{next ready}}-t\le h\mid\mathcal I_t)
\]

- \(N_{t,t+H}\): 다음 \(H\)시간 동안 준비 완료될 화물 수.
- \(V_{t,t+H}\): 같은 기간 준비 완료될 화물 부피 합계.
- \(T_{\text{next ready}}\): 다음 화물이 준비될 시각.

예측 오차가 큰 시간대에는 volume trigger만 기다리는 정책이 위험할 수 있다. 이 경우 최대 대기시간과 납기 여유를 guardrail로 둔다.

### 3.6 ML/RL: feasibility는 제약 모델이 보장하고, 학습은 미래 가치 추정에 쓴다

Rana et al. (2023)은 stochastic capacitated lot-sizing에 PPO를 적용한다. 제조 lot-sizing은 setup 비용, 재고 보유, backorder, 생산능력 제약을 가진 batch release 문제다. 이 연구는 PPO의 행동 공간에서 불가능한 행동을 mask하는 접근을 사용한다. 실험에서는 PPO의 비용이 benchmark보다 약 7% 낮은 경우가 있었지만, 90% 서비스 목표 설정에서 관측 서비스 수준이 91.3%로, 비교 benchmark의 95.1%보다 낮은 결과도 보고한다. 평균 비용을 줄였다고 서비스 꼬리까지 좋아지는 것은 아니라는 사례다.  
출처: Rana et al. (2023), Processes 11(10), 2811, https://doi.org/10.3390/pr11102811

Soeffker·Ulmer·Mattfeld (2023)는 stochastic dynamic VRP에서 RL이 모든 조합 경로를 직접 탐색하기보다, OR 알고리즘이 만든 후보 행동을 평가하거나 value function을 근사하는 용도가 현실적이라고 정리한다. 이 방향은 트랙터·트레일러·화물·정차 조합의 거대한 action space를 가진 시뮬레이터에 적합하다.  
출처: Soeffker, Ulmer & Mattfeld (2023), https://doi.org/10.1016/j.ejor.2023.02.006

Akkerman et al. (2025)은 동적 차량경로 문제에서 여러 RL value-function / policy-function 근사 방법을 비교했다. Amsterdam parcel case는 하루 약 300건 요청, 차량당 20개 parcel 용량을 가정하지만 시간창이 없고 차량은 동질적이다. NNPFA는 myopic baseline보다 총비용을 낮추고 평균 대기시간을 줄였지만 더 많은 차량을 사용했다. 이 수치는 parcel pickup/delivery 사례의 결과이지 제조 부품 트레일러의 부피·중량 임계값이 아니다.  
출처: Akkerman et al. (2025), Computers & Industrial Engineering 199, 110747, https://doi.org/10.1016/j.cie.2024.110747 ; code repository, https://github.com/frakkerman/dynamic_vrp_rl

Lagos (2026)는 fine time granularity의 stochastic dynamic inventory routing에 온라인 Monte Carlo control과 Fourier-basis value-function approximation을 적용한다. 연속적인 재고·경로 상태를 촘촘한 시간 단위로 업데이트하는 방향은 30초 tick 기반 시뮬레이터와 개념적으로 가깝다. 다만 이 연구는 재고·배송 routing 문제이며, 트레일러의 3D 적재나 tractor-trailer matching을 직접 해결하는 것은 아니다.  
출처: Lagos (2026), Computers & Operations Research 185, 107298, https://doi.org/10.1016/j.cor.2025.107298

**전이 권고:** RL이 적재 가능성을 학습으로 “추측”하게 하지 말고, deterministic feasibility checker가 불가능한 행동을 먼저 제거한 뒤, RL 또는 근사 가치함수가 “지금 출발할지 더 기다릴지”의 장기 비용을 평가하도록 한다.

### 3.7 시간 의존 경로와 trailer swapping

Touzout et al. (2026)은 시간 의존 inventory routing에서 실제 Lyon 교통 데이터를 사용해 시간 세분화 수준과 FIFO·대기 처리를 분석한다. 5·10·15 고객, 3·6 planning periods의 인스턴스와 1·12·30·60·120의 시간 세분화 설정을 비교한다. 논문은 시간 의존 이동시간을 단순 평균으로 대체하면 도착시각 오차가 생길 수 있음을 보인다. 다만 해당 모델은 고정 출발시각·단일 차량 등 제한된 구조여서 출발 release threshold 자체를 제공하지 않는다.  
출처: Touzout et al. (2026), Computers & Operations Research 194, 107577, https://doi.org/10.1016/j.cor.2026.107577

트레일러를 트랙터와 분리해 운영하는 분야에서는 swap-body / trailer-swapping이 연구되고 있다.

- Xue et al. (2024)은 long-haul trucking의 swap-body 운영모드를 모델링했고, 제안한 사례에서 전통적 운영 대비 총 운영비 34.06%, 운전자 작업시간 29.29% 감소를 보고한다. 이 값은 해당 모델·시나리오의 결과이며, 일반적인 제조 물류 절감률이 아니다. https://doi.org/10.1109/TITS.2024.3428555
- Peng et al. (2025)은 trailer-swapping trucking problem을 branch-and-price로 풀고 최대 200개 task 인스턴스를 처리했다고 보고한다. 이는 트랙터와 트레일러의 자원 배정을 별도로 표현하는 OR 구조의 근거다. https://doi.org/10.1016/j.trc.2025.105188
- Peng et al. (2025)은 ML-incorporated heuristic column generation으로 trailer-swapping 운송의 truck grouping과 scheduling을 다룬다. ML은 열 생성·탐색을 보조하고, 자원·시간 제약은 OR 모델에 둔다. https://doi.org/10.1016/j.eswa.2025.127327
- IFORS 2026의 airport baggage abstract는 drop-and-pull 차량에서 트랙터와 트레일러를 분리하고, baggage release/waiting, 시간창, 여러 trip, 동시 수거·배송, 주차용량을 함께 다룬다. 이는 학회 초록이며 full paper와 수치 결과는 찾지 못했다. https://www.euro-online.org/conf/ifors2026/treat_abstract?paperid=290

### 3.8 3D 적재와 split delivery를 경로·정차와 통합

Wang et al. (2025)은 다중 depot, split delivery, 3D loading constraint를 결합한 협력 물류 네트워크 설계 모델을 Chongqing 사례에 적용했다. 논문 초록은 사례에서 총비용 43.57% 감소, 차량 수 32.14% 감소, 평균 적재율 33.51% 증가를 보고한다. 이는 network design·split delivery·3D 적재를 함께 최적화한 사례이지, 출발 대기 임계값만 바꾼 실험이 아니다.  
출처: Wang et al. (2025), Transportation Research Part E 196, 104032, https://doi.org/10.1016/j.tre.2025.104032

Leloup et al. (2026)은 3D loading VRP with split pickups and time windows에 model-based heuristic을 적용한다. 논문은 선행 three-phase algorithm 대비 평균 비용 13.71% 감소와 추가 8개 인스턴스의 최적해 도달을 보고한다. 이 연구는 소량 수거, 적재 순서, 시간창, box reachability를 함께 검사한다는 점에서 정차 후 feasibility 재검사의 근거로 적합하다.  
출처: Leloup, Paquay & Pironet (2026), https://doi.org/10.1111/itor.70264

---

## 4. 발표된 수치: 임계값으로 오해하면 안 되는 범위

아래 숫자는 문헌에 보고된 실험 설정·사례 결과다. 이 값들을 TAKT의 권장 부피 임계값이나 시간 임계값으로 직접 옮기면 안 된다.

| 연구 | 보고된 수치·단위·분모 | 무엇을 뜻하는가 | 전이 조건과 한계 |
|---|---|---|---|
| Gautam & Geunes (2024) | 629개 유효 parameter setting, setting당 1,000회 반복. 주문 도착률 \(\lambda=0.1\)–2.5 orders/model-time; fixed dispatch cost 50–200 model cost units; 지연비용 계수 0.3–3; 배송비용 계수 0.5–5; 평균 이동시간 계수 약 2.8–40 model-time. Portland 예시의 quantity threshold는 약 9에서 batch-size-dependent delay penalty 조건에서 약 7로 감소. | 비용 threshold Z와 Zq가 고정 수량보다 다양한 변동 조건에서 강건할 수 있음을 보임. 고정 수량 정책이 명확한 승자였던 설정은 2.7%였고, 나머지는 Z/Zq 또는 통계적으로 유사한 결과가 많았다. | Poisson 도착, 단순 order fulfillment와 배송비용 모델. model-time과 model-cost는 실제 시간·원화가 아니다. 차량 3D 적재·축하중·제조 라인정지는 직접 모델링하지 않음. URL: https://doi.org/10.1287/serv.2022.0042 |
| Wei, Çetinkaya & Cline (2023) | 수요율 \(\lambda=1,5,10,15,20\) orders/model-time, quantity trigger \(q=2\)–23, time trigger \(T=0.35\)–3.55 model-time의 수치 실험. | 선형 지연비용과 cycle 조건을 고정한 분석에서는 quantity policy가 hybrid/time policy보다 AOD·inventory·long-run average cost에서 유리한 결과. | 단일 물류 노드와 Poisson 도착 기반의 분석 결과. 다른 비용함수·경로·서비스 제약에서는 순위가 바뀔 수 있음. URL: https://doi.org/10.1016/j.tre.2023.103135 |
| Wei, Çetinkaya & Cline (2025 online / 2026 issue) | 공개 초록에서 우리 시스템에 이식할 수 있는 부피·분 단위 threshold 숫자는 not found. | 제곱 지연 등 비선형 delay penalty에서는 quantity policy가 항상 최적이지 않으며 hybrid가 더 나을 수 있음을 보임. | 평균 제곱 지연과 제조 라인정지 비용은 동일하지 않음. 실제 cost coefficients로 재보정 필요. URL: https://doi.org/10.1080/24725854.2025.2568452 |
| Sluijk et al. (2023) | chance level \(\eta=0.95\), \(0.99\) 비교; 15·30·50·75 고객 인스턴스; 10,000개 시나리오를 사용하는 평가. 양의 demand correlation \(\rho=0.3,0.7\)에서 무상관 가정 대비 비용과 route 수가 크게 증가하는 사례를 보고. | 미래 수요의 합이 차량 용량을 초과할 위험을 chance constraint로 제한하는 방법. | 미래 미도착 수요에만 적용. 이미 확정된 화물의 물리적 중량·부피를 확률 제약으로 완화하면 안 됨. URL: https://doi.org/10.1287/trsc.2022.1154 |
| Rana et al. (2023) | stochastic lot-sizing 실험은 10회 반복, 10,000 periods, 수요 변동계수 약 0.14와 0.58 조건을 사용. PPO가 일부 대형 조건에서 비용을 약 7% 줄였지만, 90% 서비스 목표 사례에서 실제 서비스율은 91.3% 대 95.1%로 차이가 났다. | 학습 정책이 비용을 낮추면서 서비스 수준을 악화시킬 수 있다는 생산계획 사례. | 제조 lot-sizing이며 도로·트레일러·정차를 모델링하지 않음. 평균비용만으로 RL 정책을 선택하면 안 됨. URL: https://doi.org/10.3390/pr11102811 |
| Akkerman et al. (2025) | Amsterdam parcel case: 약 300 requests/day, 차량당 20 parcels, 서비스 지역 약 81 km². 비교 결과에서 평균 대기시간 약 29–49분, 차량 수 약 16–28대, 총비용 약 2,886–3,763 model units 범위. | 미래 요청을 고려하는 RL value/policy approximation이 myopic dispatch보다 비용·대기시간을 줄일 수 있음을 보임. | 동질 차량, time window 부재, parcel 개수 용량. 제조 부품의 부피·중량·시간창·라인정지 비용으로 직접 이전 불가. URL: https://doi.org/10.1016/j.cie.2024.110747 |
| Xue et al. (2024) | swap-body 시나리오에서 운영비 34.06%, 운전자 작업시간 29.29% 감소. | 트랙터와 트레일러를 분리해 자원 활용도를 높일 수 있음을 보여주는 모델 기반 결과. | 실제 지역 제조 물류의 실측 절감률이 아니며, trailer swap node와 운영 절차가 있어야 전이 가능. URL: https://doi.org/10.1109/TITS.2024.3428555 |
| Wang et al. (2025) | Chongqing 사례에서 총비용 43.57% 감소, 차량 수 32.14% 감소, 평균 적재율 33.51% 증가. | 다중 depot·split delivery·3D loading의 통합 최적화 효과. | network design 변경 효과이며 release threshold의 단독 효과가 아님. URL: https://doi.org/10.1016/j.tre.2025.104032 |
| Leloup et al. (2026) | 선행 알고리즘 대비 평균 비용 13.71% 감소, 추가 8개 인스턴스 최적해 도달. | 3D loading, split pickups, 시간창, 적재 접근성의 통합. | 벤치마크 알고리즘 성능이며 실제 운영의 적재율 목표가 아님. URL: https://doi.org/10.1111/itor.70264 |
| Touzout et al. (2026) | 300개 인스턴스; 고객 수 5·10·15, planning periods 3·6, 시간 세분화 1·12·30·60·120 설정을 비교. | 시간 의존 이동시간을 어느 시간 간격으로 모델링하는지에 따라 도착시각·경로 품질이 바뀜. | 단일 차량·고정 출발 등 제한된 inventory routing 구조. release threshold 수치로 해석하지 말 것. URL: https://doi.org/10.1016/j.cor.2026.107577 |
| Pusan terminal appointment 연구 (2022) | 30개 일일 인스턴스, 24개 1시간 slot, 7개 yard block, slot당 트럭 수 제한과 appointment quota를 사용. load leveling으로 truck turnaround time을 약 1.9–4.9% 개선한 결과를 보고. | 항만 도크·야드 혼잡을 시간창과 예약량으로 평준화하는 실무 인접 사례. | 집계된 시간대별 container workload이며 개별 manifest의 실제 gate-out 기록은 아님. URL: https://doi.org/10.3390/logistics6030045 |

**수치 해석 원칙**

- 위 논문들의 \(\lambda,q,T,z,\eta\)는 각 연구의 model-time, model-cost, scenario 설정이다. 우리 시뮬레이터의 tick·원가·트레일러 부피로 환산할 수 없다.
- 발표된 20-parcel, 30-truck, 200-task, 300-requests/day 같은 숫자는 해당 연구의 fleet·problem size다. 일반적 차량 용량이나 산업 표준이 아니다.
- 이 자료에서 직접 뒷받침되는 것은 “상태 의존형 비용·서비스 임계값을 시험할 가치가 있다”는 점이지, “우리의 적정 출발 부피는 85% 또는 90%”라는 결론이 아니다.
- 보편적인 제조 물류 release threshold의 수치 범위는 not found.

---

## 5. 공개 검증 데이터와 실제 데이터 접근성

### 5.1 공개 데이터: 제약 검증에 쓸 수 있지만 실제 departure manifest 전체는 아니다

| 자료 | 공개 필드·규모 | 접근 조건 | 가능한 검증 | 알려진 한계 |
|---|---|---|---|---|
| 3L-SPVRP-TW practical instances, Mendeley Data | 240 practical instances. 3D 상자 치수·질량·회전·적재 패턴, 고객 시간창, split pickup, 경로별 도착·출발 schedule을 포함한다. | Mendeley Data 공개 다운로드, CC BY 4.0. https://data.mendeley.com/datasets/y9rf4nj7rd/1 | 매 정차 후 3D 적재·접근성·시간창·split pickup feasibility를 재현하는 가장 좋은 공개 벤치마크 후보. | 실제 운송사의 arrival manifest와 실제 gate departure event가 아니라, 실무 제약을 반영해 구성한 벤치마크 인스턴스와 해다. 실제 출발시간 분포를 보정하는 용도로는 부족하다. |
| Leloup et al. (2026) supplementary dataset | model-based heuristic의 코드·인스턴스·결과 자료. | Mendeley Data 공개 다운로드, CC BY 4.0. https://data.mendeley.com/datasets/pt8dydr77x/1 | 2026 알고리즘을 재현하고 3D loading/route feasibility 테스트를 추가할 수 있다. | 실제 관측 manifest와 실제 출발 이벤트가 아니라 알고리즘 검증 데이터다. |
| DT-CARGO | 54대의 N3급 트럭, 약 1.26 million km의 운행 기록과 차량·주행 관련 필드. 2023 논문은 약 7개월, 2025 dataset version 설명은 12개월을 언급해 기간 설명이 서로 다르다. | Zenodo 공개 데이터, ODbL 1.0 조건을 확인하고 사용. https://doi.org/10.5281/zenodo.7599687 ; repository https://github.com/TUMFTM/dt-cargo | 트랙터 주행시간·속도·거리·운행 패턴을 보정할 수 있다. 차량의 gross weight rating과 trailer 포함 총질량 관련 필드도 차량 측면을 검토하는 데 유용하다. | shipment manifest, 개별 trailer ID, 화물 부피·납기·정차별 load state가 없다. 실제 트랙터 텔레매틱스이지 화물 출발 기록이 아니다. |
| Container Logistics Object-centric Event Log (OCEL 2.0) | 35,761 events, 14,013 objects; customer order, transport document, vehicle, container, truck, handling unit, forklift 등 객체와 이벤트 관계를 포함하는 모의 이벤트 로그. | Zenodo에서 공개 다운로드. 명시적 재사용 라이선스는 record에서 not found. https://zenodo.org/records/24330967 ; OCEL 표준 https://www.ocel-standard.org/ | shipment/handling unit/truck/container/vehicle/transport document를 event-object 관계로 연결하는 데이터 구조와 이벤트 순서를 테스트할 수 있다. | 인위적으로 생성된 시뮬레이션 로그다. 실제 도착 manifest나 실제 현장 출발시간 분포를 검증하지 못한다. record의 재사용 라이선스는 not found. |
| Pusan terminal appointment instances | 30개 일일 인스턴스, 24개 1시간 slot, 7개 yard block, 시간대별 container 수와 truck/appointment 제한. | Logistics 논문 공개, CC BY 4.0. https://doi.org/10.3390/logistics6030045 | 예약·시간창·야드 혼잡·시간대별 수요 평준화 정책의 benchmark. | 시간대별 집계가 중심이다. shipment별 ready time, 개별 트랙터·트레일러 ID, 실제 출발 timestamp를 포함한 원시 이벤트 로그는 아니다. |
| TDIRP benchmark | 공개 GitHub repository에 time-dependent inventory routing benchmark instances가 있다. | https://github.com/faycalt/TDIRP ; repository에서 LICENSE 파일은 not found. | 시간 의존 이동시간·FIFO·정차 도착시각의 회귀 테스트. | 공개 읽기는 가능하지만 명시적 코드/데이터 재사용 라이선스는 not found. 실제 freight manifest나 tractor/trailer data가 아니다. |

### 5.2 실제 운송 로그가 있지만 원시 데이터가 공개되지 않은 사례

| 실제 자료 | 공개 문헌이 설명하는 내용 | 접근 조건·한계 |
|---|---|---|
| HCS Depot | 2017–2021년 실제 empty-container depot 운영의 gate-in/gate-out, loading/unloading 시작·종료, container size, inbound/outbound, truck movement grouping(DepotMoveID), appointment 관련 데이터가 설명된다. 다음 시간대 truck arrival forecast에 appointment 정보를 추가했을 때 MSE 약 25% 개선을 보고한다. | 논문 자체는 공개되어 있지만 HCS 원시 운영 데이터는 공개 다운로드 링크를 찾지 못했다. 빈 컨테이너 depot이므로 제조 부품의 화물 내용·상품가치·실제 적재 부피와는 다르다. 논문 URL: https://doi.org/10.15480/882.4694 |
| Port of Valencia | 2019년 데이터에서 113,637 container events, 127,509 gate-exit events, vessel arrival→discharge→gate-out이 연결된 7,751 complete container exits를 분석했다. 트럭·컨테이너의 실제 이벤트 시각을 이용한다. | 연구 논문은 공개지만 원시 데이터는 민감한 port/terminal data로 공개되지 않는다. 완전 이벤트는 single-container truck에 한정된 subset이며 모든 차량/이중 컨테이너 운송을 대표하지 않는다. 논문 URL: https://doi.org/10.3390/su15108053 |
| 일본 5개 컨테이너 터미널 TOS | 2026년 연구는 5개 터미널의 약 2개월 TOS 자료와 AIS를 결합해 truck/container turnaround, gate-in/out, full/empty 및 cargo type 차이를 분석한다. | 논문은 공개지만 원시 TOS 자료는 익명성 조건으로 제공되어 공개 데이터셋이 아니다. supplementary example records는 synthetic sample이며 실제 원시 로그가 아니다. 논문 URL: https://doi.org/10.3390/logistics10020051 |
| TradeLens / Cargo iQ / UPU 추적 데이터 | World Bank 보고서는 TradeLens의 3 million 이상 consignment와 30 million 이상 event, 11개 event type을 설명한다. Cargo iQ는 연간 약 110 million data lines, 12 million airport-to-airport shipments, 650개 공항·184개 국가 규모의 데이터를 설명한다. UPU EMSEVT도 대규모 우편 이벤트 데이터를 다룬다. | 보고서는 공개지만 consignment별 원시 이벤트는 상업·기밀 계약 때문에 공개되지 않는다. World Bank는 일부 국가·항만 수준 집계 지표를 설명하며, Cargo iQ/UPU 원시 이벤트도 공개 다운로드가 아니다. TradeLens 서비스는 종료되어 원시 데이터에 대한 신규 접근은 더 제한적이다. 보고서 URL: https://lpi.worldbank.org/sites/default/files/2024-05/IDU1898e51581445914e9218cd110f8195f5a07f.pdf |

**공개 데이터에 대한 결론**

- 실제 관측 departure timestamp와 실제 manifest를 함께 포함하는 자료는 HCS·Valencia·일본 터미널·TradeLens 계열 연구에서 확인되지만 원시 데이터 접근은 제한되어 있다.
- 공개 Mendeley 3L-SPVRP-TW는 load geometry·split pickup·시간창·경로 schedule을 포함해 물리적 feasibility 테스트에 가장 적합하지만 실제 현장 출발 이벤트가 아니다.
- DT-CARGO는 실제 트랙터 운행자료지만 화물 manifest와 trailer ID가 없다.
- OCEL 2.0 물류 로그는 load/vehicle/event 객체를 연결하는 공개 모의 자료지만 실제 운송 기록이 아니다.
- 따라서 “실제 arrival manifest + 실제 출발시각 + tractor ID + trailer ID + 화물 치수/중량 + 정차별 load state”를 모두 포함하는 완전 공개 데이터셋은 not found.

### 5.3 실제 자료를 확보할 때 요청할 최소 필드

HCS·터미널·운송사 데이터 제공자에게는 아래 필드를 익명화해 요청하는 것이 좋다.

1. Manifest: manifest_id, shipment_id, handling_unit_id, ready_at, origin, destination, due window, dimensions, volume, mass, compatibility.
2. Assets: tractor_id, trailer_id, trailer_type, usable_volume, payload_limit, axle/compartment constraints, attach/detach timestamps.
3. Trip: trip_id, planned_departure, actual_departure, route_id, seed/scenario id.
4. Stop events: stop_id, arrival, service_start, service_end, actual_departure, pickup quantities, delivery quantities.
5. Load state: stop 전후 shipment IDs, total volume, total mass, load positions or loading pattern, axle reactions.
6. Forecast inputs: appointment time, forecast issue time, forecasted arrival distribution, actual arrival time.

World Bank의 TradeLens 설명처럼 consignment, shipment, transport equipment를 별도 객체로 두고 event를 이 객체들과 연결하면 하나의 trip에 여러 화물이 실리고, 하나의 트랙터가 여러 트레일러를 순차적으로 끌며, 한 트레일러가 여러 trip에 사용되는 구조를 잃지 않는다.  
출처: World Bank 물류 추적 보고서, https://lpi.worldbank.org/sites/default/files/2024-05/IDU1898e51581445914e9218cd110f8195f5a07f.pdf ; OCEL 2.0, https://www.ocel-standard.org/

---

## 6. 재현 가능한 비교 실험 제안

### 6.1 비교할 정책군

기존 L102 일반 보고서의 기본 시간·수량·혼합 정책은 여기서 다시 설명하지 않고 control arm으로 유지한다. 이번 관점의 신규 정책은 비용·서비스 위험·자산 분리를 추가한다.

| Arm | 정책 | 목적 |
|---|---|---|
| B0 | 현재 운영 정책 | 실제 비교의 기준선 |
| B1 | feasible 상태가 되면 즉시 출발 | consolidation이 없는 기준선 |
| B2 | 기존 시간 기반 정책 | 대기시간만으로 출발하는 효과 |
| B3 | trailer volume threshold | 부피 채움만으로 출발하는 효과 |
| B4 | volume threshold 또는 최대 대기시간 중 먼저 도달 | 기존 hybrid control |
| B5 | 누적 대기·배송·부족비용 Z threshold | 비용 임계값의 독립 효과 |
| P* | 비용 Z 또는 volume threshold 또는 최대 대기시간 또는 납기 slack 경보 | 제안 정책 |

모든 arm은 동일한 물리 feasibility checker와 동일한 후보 route generator를 사용해야 한다. release policy만 바꾸고 route optimizer까지 동시에 바꾸면 어느 변경이 효과를 냈는지 알 수 없다.

### 6.2 제안 정책의 trigger

현재 상태 \(s_t\)에서 다음을 정의한다.

\[
G_t=
\mathbb E[C_{\text{hold}}\mid\mathcal I_t]
-
\mathbb E[C_{\text{depart}}\mid\mathcal I_t]
\]

- \(G_t>0\): 지금 출발하는 편이 더 싸다고 예측.
- \(G_t<0\): 더 기다리는 편이 더 싸다고 예측.
- \(C_{\text{hold}}\): 추가 대기 중 발생할 화물 보유·지각·라인정지·재고부족·트랙터/트레일러 점유 비용.
- \(C_{\text{depart}}\): 지금 출발할 때의 트랙터·트레일러·경로·정차 비용과 배송 후 발생할 잔여 지연·부족 비용.

제안하는 정책은 다음과 같다.

\[
\text{depart iff feasible}(s_t)
\land
\left[
G_t\ge 0
\;\lor\;
U_V(t)\ge\theta_V
\;\lor\;
a_{\max}(t)\ge H_{\max}
\;\lor\;
S_{\min}(t)\le S_{\text{crit}}
\right]
\]

- \(\theta_V\): 실험할 부피 이용률 trigger.
- \(a_{\max}\): 현재 준비 완료 manifest 중 가장 오래 기다린 화물의 나이.
- \(H_{\max}\): 최대 대기시간 guardrail.
- \(S_{\min}\): 화물의 최소 납기 slack. 예상 배송완료시각을 \(\widehat{ETA}_i\)라 하면 \(S_i=d_i-\widehat{ETA}_i\), \(S_{\min}=\min_i S_i\).
- \(S_{\text{crit}}\): 납기 위험을 trigger하는 slack 기준.
- feasible(s): 중량·부피·3D 적재·축하중·정차 순서·시간창·트랙터/트레일러 호환을 모두 통과했는지 여부.

이는 Gautam·Geunes의 Z/Zq 비용 trigger를 제조 물류의 부피·최대대기·납기 slack으로 확장한 제안이다. 위 식 자체가 어느 논문에서 실험 검증된 보편 정책이라는 뜻은 아니다.  
기반 출처: https://doi.org/10.1287/serv.2022.0042 ; https://doi.org/10.1287/trsc.2022.1154 ; https://doi.org/10.1111/itor.70264

### 6.3 임계값 탐색 범위

문헌에서 이전 가능한 보편 숫자를 찾지 못했으므로, 다음은 **실험용 grid**로만 사용한다.

- \(\theta_V\in\{0.50,0.65,0.80,0.90,0.95\}\). 이 값들은 권장 산업 기준이 아니라 response curve를 확인하기 위한 실험점이다.
- \(H_{\max}\): 고정 분 단위 숫자를 먼저 정하지 말고 training set의 ready-to-ready interarrival gap 분포에서 \(Q_{50},Q_{75},Q_{90}\)를 추출한다. 별도 민감도 분석으로 0.5·1·2·4·8시간을 추가할 수 있다.
- \(z\): 누적 대기·예상 지각·예상 라인정지 비용의 training 분포에서 \(Q_{50},Q_{75},Q_{90}\)에 해당하는 값으로 grid를 만든다. 논문에서 사용한 model-cost 숫자를 우리 화폐 단위로 복사하지 않는다.
- \(\eta\): 미도착 화물 또는 불확실한 이동시간에 대한 chance constraint를 쓸 경우 0.90·0.95·0.99를 비교한다. 이 값은 미래 수요·시간의 불확실성에만 적용하고 확정 화물의 물리 적재를 완화하지 않는다.  
  근거: Gautam & Geunes, https://doi.org/10.1287/serv.2022.0042 ; Sluijk et al., https://doi.org/10.1287/trsc.2022.1154

### 6.4 주요 지표와 분모

**출발 시점 부피 이용률**

\[
U^{dep}_{V,d}=
\frac{\sum_{i\in M_d}v_i}{V_{\tau(d)}}
\]

- \(d\): 실제 출발 trip.
- \(M_d\): 그 출발 manifest에 포함된 shipment 집합.
- \(V_{\tau(d)}\): 해당 trip의 trailer usable volume.
- 분모는 출발 횟수로 집계한 trip별 이용률이며, 전체 차량 수나 전체 tick 수가 아니다.

평균만 보고하지 말고 trip 단위 P10·P50·P90과 빈 출발 비율도 보고한다.

**정차·leg 가중 부피 이용률**

\[
U^{leg}_V=
\frac{
\sum_{\ell}D_\ell\sum_i x_{i\ell}v_i
}{
\sum_{\ell}D_\ell V_{\tau(\ell)}
}
\]

- \(D_\ell\): leg 거리 [km].
- \(x_{i\ell}\): leg \(\ell\)에서 화물 \(i\)가 onboard면 1, 아니면 0.
- 분모: 같은 leg 거리로 가중한 trailer usable volume.
- 이 지표는 출발 직후의 이용률뿐 아니라 수거·배송 정차 뒤의 적재 변화를 반영한다.

**중량 이용률**

\[
U^{leg}_W=
\frac{
\sum_{\ell}D_\ell\sum_i x_{i\ell}m_i
}{
\sum_{\ell}D_\ell W_{\tau(\ell)}
}
\]

부피 이용률이 높아도 중량·축하중·3D packing feasibility가 실패하면 trip은 불가능하다.

**트랙터·트레일러 이용률**

\[
U_k^{tractor}=
\frac{T_k^{drive}+T_k^{service}+T_k^{occupied}}{T_k^{available}}
\]

\[
U_\tau^{trailer}=
\frac{T_\tau^{attached}+T_\tau^{loaded}}{T_\tau^{available}}
\]

트레일러 교환이 없더라도 두 값을 별도로 기록한다. drop-and-pull이 허용되면 트랙터가 다른 트레일러를 끌고 있는 동안 트레일러는 도크에서 적재·대기할 수 있으므로 두 이용률은 같지 않다.  
근거: Xue et al. (2024), https://doi.org/10.1109/TITS.2024.3428555 ; Peng et al. (2025), https://doi.org/10.1016/j.trc.2025.105188

**화물별 출발 대기와 배송 지연**

\[
W_i=t_i^{dep}-t_i^{ready}
\quad [\mathrm{h/shipment}]
\]

\[
D_i=\max(0,t_i^{del}-d_i)
\quad [\mathrm{h/shipment}]
\]

각각 \(Q_{50},Q_{90},Q_{95}\)를 보고한다.

\[
Q_p(D)=\inf\{d:F_D(d)\ge p\}
\]

- 분모는 trip 수가 아니라 shipment 수다.
- 같은 trip에 여러 shipment가 있으면 각 shipment를 한 번씩 계산한다.
- 한 shipment가 여러 정차를 거치면 shipment-level delivery delay와 stop-level lateness를 별도 지표로 둔다.
- 평균 지연만 줄고 P95가 증가하면 consolidation의 서비스 효과가 나빠진 것이다.

**서비스·경제 지표**

- OTIF/on-time rate: 납기 대상 shipment 중 납기 내 완료된 shipment 수 / 납기 대상 shipment 수.
- line-stoppage ticks: 화물 부족으로 공장이 시작할 수 없는 tick 수.
- unfinished shipment count: 평가 종료시점까지 완료되지 않은 shipment 수.
- \(C_{\text{tractor}},C_{\text{trailer}},C_{\text{freight}},C_{\text{stops}}\)와 total cost.
- hard feasibility violations: volume, weight, axle, 3D packing, time-window, pickup-before-delivery, tractor-trailer compatibility 각각의 위반 수. 정상 정책이면 모두 0이어야 한다.

### 6.5 실험 분할과 통계 비교

1. **paired seeds**: 모든 정책 arm에 동일한 수요·교통·고장 seed를 사용한다. 정책 차이 외의 난수 차이를 제거한다.
2. **training / tuning**: 임계값 \(\theta_V,H_{\max},z,S_{\text{crit}}\)는 training seed에서만 고른다.
3. **held-out board**: 지역·경로·시간창 분포가 다른 board 하나를 통째로 hold out한다. 현재 다섯 지역 board를 유지한다면 예를 들어 BMW Spartanburg를 hold-out으로 두고 나머지 네 board에서 threshold를 선택할 수 있다. 이 선택은 실험 전에 고정한다.
4. **held-out seed pairs**: 각 board에서도 seed pair 일부를 tuning에서 제외하고 최종 평가에만 사용한다.
5. **외부 feasibility holdout**: 공개 3L-SPVRP-TW의 4-shift split-pickup 인스턴스 family를 정차별 3D 적재·시간창 checker의 외부 holdout으로 사용한다. 이 자료는 실제 출발 지연을 보정하는 데이터가 아니라 물리 feasibility 회귀 테스트다. https://data.mendeley.com/datasets/y9rf4nj7rd/1
6. **통계량**: policy별 평균 차이뿐 아니라 seed-pair 단위 paired difference, 95% confidence interval, shipment delay P90/P95를 보고한다. quantile CI는 shipment를 독립 표본으로 간주하지 말고 seed pair 단위 cluster bootstrap으로 계산한다.
7. **반복 수**: 초기에는 최소 50 paired seed sets를 권장하고, P95의 CI 폭이 사전 허용폭보다 크면 seed를 추가한다. P95는 상위 5% 표본으로 추정하므로 shipment 수가 적은 실험에서 숫자 하나만 보고 결론을 내리지 않는다. 이 반복 수는 본 보고서의 실험 설계 권고이지 문헌에서 확립된 표준 숫자는 아니다.

### 6.6 평가 종료시점의 미완료 shipment

시뮬레이션 horizon이 끝났을 때 아직 완료되지 않은 shipment에 지각비용 0을 주거나 delay quantile 계산에서 제거하면 안 된다. 이는 늦은 shipment를 끝까지 미완료 상태로 남기는 정책에 유리한 선택 편향을 만든다.

권장 방식은 두 가지다.

- 공식 평가 horizon 뒤에 drain-down 구간을 두어 이미 release된 shipment가 완료될 때까지 추적하고, 공식 horizon 내 성과와 tail completion 성과를 분리한다.
- drain-down이 불가능하면 완료되지 않은 shipment를 right-censored observation으로 표시하고, 최소 지연 하한과 미완료 비율을 함께 보고한다. 완료된 shipment만으로 P95를 계산하지 않는다.

### 6.7 무엇이 제안 방법을 무효화하는가

다음 중 하나라도 발생하면 “비용+부피+최대대기” 제안은 성공으로 판정하지 않는다.

1. **하드 제약 위반**: 어떤 정차 이후라도 trailer volume/weight/axle/3D packing/time-window/precedence 위반이 한 건이라도 발생한다.
2. **꼬리 지연 악화**: 평균 지연은 줄었지만 held-out에서 P90 또는 P95 shipment delay가 기준선보다 사전 허용폭 이상 악화된다.
3. **서비스 비용 악화**: OTIF, line-stoppage cost, unfinished shipment count가 기준선보다 악화되고, 사전 등록한 trade-off margin을 넘는다.
4. **utilization만 상승**: 출발 부피 이용률은 올랐지만 total cost 또는 service quantile이 개선되지 않는다. 이는 대기시간을 화물에 전가해 숫자상 적재율만 높인 결과일 수 있다.
5. **held-out 실패**: tuning board에서는 이기지만 hold-out board 또는 다른 seed에서 개선이 사라지거나 방향이 뒤집힌다.
6. **예측 누수**: 의사결정 당시 알 수 없던 실제 도착·실제 이동시간·미래 manifest를 입력으로 사용한다.
7. **비용 귀속 불일치**: 트랙터·트레일러·화물 비용 합계가 trip 및 전체 ledger와 조정되지 않거나 동일 비용을 중복 계산한다.

---

## 7. 우리 문제로 전이할 것과 전이하지 않을 것

| 인접 분야의 아이디어 | 전이 여부 | 우리 모델에서의 적용 |
|---|---|---|
| Gautam·Geunes의 누적 비용 Z / Zq trigger | 전이 권장 | 수량 trigger를 화물 개수가 아니라 trailer volume/usable capacity로 바꾸고, 최대 대기·납기 slack을 guardrail로 추가한다. https://doi.org/10.1287/serv.2022.0042 |
| stochastic clearing의 AOD와 nonlinear delay penalty | 전이 권장 | 평균 지연만 최적화하지 말고 AOSD와 P90/P95를 함께 평가한다. https://doi.org/10.1016/j.tre.2023.103135 ; https://doi.org/10.1080/24725854.2025.2568452 |
| two-echelon chance constraint | 조건부 전이 | 아직 도착하지 않은 수거량·수요의 불확실성에 적용. 이미 manifest에 확정된 화물은 deterministic hard capacity로 검사. https://doi.org/10.1287/trsc.2022.1154 |
| ride-matching의 상태 의존 threshold | 구조만 전이 | 대기열·가용 트랙터·납기 위험을 함께 보되, 승객 취소·포기율은 화물의 지각·라인정지·재고부족 비용으로 교체. https://doi.org/10.1287/opre.2022.2399 |
| RL의 value-function approximation | 조건부 전이 | OR/packing checker가 feasible action만 생성하고, ML/RL은 depart/hold의 미래 비용을 근사. https://doi.org/10.1016/j.ejor.2023.02.006 ; https://doi.org/10.1016/j.cie.2024.110747 |
| time-dependent inventory routing | 전이 권장 | 정차별 도착시각과 이동시간을 시각 의존 함수로 계산하고, FIFO와 대기 규칙을 명시. https://doi.org/10.1016/j.cor.2026.107577 |
| 3D loading VRP와 split pickup | 전이 강력 권장 | 각 수거·배송 정차 후 적재 상태·접근성·시간창·축하중을 다시 계산. https://doi.org/10.1111/itor.70264 ; https://doi.org/10.1016/j.cor.2025.107258 |
| trailer-swapping / swap-body | 운영 조건부 전이 | 실제 swap node·분리 주차·coupling event가 있을 때 tractor와 trailer의 스케줄을 분리한다. https://doi.org/10.1109/TITS.2024.3428555 ; https://doi.org/10.1016/j.trc.2025.105188 |
| 승객 취소율, parcel 개수 용량, 항만 full/empty 비율 | 직접 전이 금지 | 서비스 메커니즘과 단위가 다르므로 화물의 부피·중량·납기·라인정지·취급 제약으로 재정의해야 한다. https://doi.org/10.1287/opre.2022.2399 ; https://doi.org/10.1016/j.cie.2024.110747 ; https://doi.org/10.3390/logistics10020051 |
| 논문에서 보고한 비용 절감률 | 직접 전이 금지 | 모델·사례별 비용 구조와 비교 기준이 다르므로 threshold의 효과를 뜻하지 않는다. 해당 연구의 숫자는 민감도 범위·재현 기준으로만 사용한다. https://doi.org/10.1016/j.tre.2025.104032 ; https://doi.org/10.1109/TITS.2024.3428555 |

---

## 8. 최종 판단

### 확립된 결과

- 출발 의사결정은 물리적 feasibility와 경제적 release를 분리해야 한다.
- 확정 manifest의 부피·중량·적재 형상·축하중은 하드 제약으로 검사해야 한다.
- 여러 수거·배송 정차가 있으면 매 정차 후 onboard load와 도착·출발시각을 다시 계산해야 한다.
- 미래 수요·도착·이동시간의 불확실성은 분포·시나리오·chance constraint로 다룰 수 있다.
- shipment delay는 평균만이 아니라 P90/P95 등 꼬리 지표를 함께 봐야 한다.

### 일반적 실무

- 항만 예약·야드 slot·시간대별 quota는 트럭 도착을 평준화하는 운영 수단이다.
- trailer swapping / drop-and-pull은 트랙터와 트레일러의 점유시간을 분리할 수 있는 운영 방식이다.
- OR은 feasible route·packing 후보를 만들고, ML은 미래 도착·가치함수를 예측하는 hybrid 구조가 현실적인 방향이다.

### 논쟁 중 / 근거 부족

- quantity, time, hybrid, cost threshold 중 어느 것이 항상 최선인지는 확립되지 않았다.
- 비선형 지연 페널티와 downstream line-stop cost가 있으면 선형 AOD 기준의 정책 순위가 바뀔 수 있다.
- 제조 inbound logistics에 보편적으로 적용할 부피 이용률 임계값이나 최대 대기시간 숫자는 not found.
- 실제 manifest와 실제 출발시각, tractor/trailer identity, 정차별 적재상태를 모두 공개한 실증 데이터셋은 not found.

**권고안:** 현재 정책을 즉시 대체하지 말고, 기존 정책을 baseline으로 유지한 채 Z-cost + trailer volume + max-wait + due-slack 정책을 추가 실험 arm으로 둔다. 물리 feasibility checker는 모든 arm에서 동일하게 강제한다. 임계값은 training seed에서만 선택하고, 다른 board와 seed pair에서 P90/P95 delay, line-stoppage cost, total cost, tractor utilization, trailer utilization, shipment-level volume utilization을 함께 검증한다.

---

## 9. 이 관점이 우리 사례를 바꾸는 점 → 근거 출처

| 이 관점이 바꾸는 점 | 근거 출처 |
|---|---|
| 단일 적재율 기준 대신 누적 비용·부피·최대 대기·납기 slack을 결합한 state-dependent release를 시험한다. | Gautam & Geunes (2024), https://doi.org/10.1287/serv.2022.0042 ; Wei et al. (2026), https://doi.org/10.1080/24725854.2025.2568452 |
| 물리적 가능성은 확률로 완화하지 않고, 매 정차 후 3D 적재·중량·축하중·시간창을 다시 검사한다. | Leloup et al. (2026), https://doi.org/10.1111/itor.70264 ; Xu & Ouyang (2026), https://doi.org/10.1016/j.cor.2025.107258 |
| 트랙터·트레일러·화물의 ID·점유시간·비용을 별도 기록한다. | Xue et al. (2024), https://doi.org/10.1109/TITS.2024.3428555 ; Peng et al. (2025), https://doi.org/10.1016/j.trc.2025.105188 |
| 미래 도착과 이동시간은 점추정 하나가 아니라 분포로 예측하고, 서비스 위험은 shipment delay P90/P95로 평가한다. | Nakilcioğlu et al. (2022), https://doi.org/10.15480/882.4694 ; Sluijk et al. (2023), https://doi.org/10.1287/trsc.2022.1154 ; Touzout et al. (2026), https://doi.org/10.1016/j.cor.2026.107577 |
| 공개 3D loading/time-window benchmark와 실제 트랙터 텔레매틱스를 분리해 feasibility와 vehicle-time을 각각 검증한다. | 3L-SPVRP-TW, https://data.mendeley.com/datasets/y9rf4nj7rd/1 ; DT-CARGO, https://doi.org/10.5281/zenodo.7599687 |
| 실제 departure+manifest 원시 로그는 항만·depot 파트너에게 별도 접근을 요청하고, 공개 합성 로그는 event schema와 회귀 테스트에만 사용한다. | HCS Depot, https://doi.org/10.15480/882.4694 ; Valencia, https://doi.org/10.3390/su15108053 ; Japan terminals, https://doi.org/10.3390/logistics10020051 ; OCEL 2.0 log, https://zenodo.org/records/24330967 |
