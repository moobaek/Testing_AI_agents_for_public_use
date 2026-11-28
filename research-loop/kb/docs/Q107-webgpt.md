---
id: Q107-webgpt
question_id: Q107
domain: logistics
source: webgpt
title: 항만 야드 압력과 공장 소진 위험을 함께 보는 호출 규칙
origin: platform_all/factory_automation_mvp_web/claude/handoff-v813-real-board-fable-20261108.md — 야드를 늘리면 공장 정지가 늘어난 메타모픽 위반
---
# Q107 · 웹 GPT 딥리서치 원문

- 채팅: [https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a5619-08a8-83ec-ab39-6814cea365a4](https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a5619-08a8-83ec-ab39-6814cea365a4)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 항만에서 서로 다른 고갈시간을 가진 공장으로 인바운드 컨테이너를 방출하는 근거

## 결론과 증거의 강도

가장 강하게 뒷받침되는 결론은 **“항만에서 먼저 꺼낼 수 있는 컨테이너부터 보내는 것”이 아니라, 각 공장의 재고상태·예상 고갈시점·운송 리드타임·차량/야드 용량을 함께 고려해 방출 시점과 순서를 정하는 것**이 표준적인 inventory-routing/VMI 문제 구조와 일치한다는 것이다. Vendor-managed inventory 연구에서는 공급자가 고객 재고를 관찰하면서 배송 **시점, 수량, 경로**를 동시에 결정하고 stockout을 피하도록 모델링하며, 차량 용량과 고객 저장용량도 명시적 제약으로 둔다. Archetti et al. (2007, *Transportation Science*)은 공급자가 각 소매점 재고를 모니터링하고 각 시점의 배송량과 차량 경로를 결정하는 VMI inventory-routing 문제를 제시했고, Lagos, Boland & Savelsbergh (2020, *Transportation Science*)는 연속시간에서 “배송 가능한 최대량이 도착 시점의 현 재고와 저장용량에 의존”하는 문제를 다룬다. <https://pubsonline.informs.org/doi/abs/10.1287/trsc.1060.0188?journalCode=trsc>, <https://pubsonline.informs.org/doi/10.1287/trsc.2019.0902>  
DOI: `https://doi.org/10.1287/trsc.1060.0188`, `https://doi.org/10.1287/trsc.2019.0902`

항만 쪽에서도 **pickup 순서와 시각이 yard 혼잡과 rehandle에 영향을 주므로 방출 결정을 터미널 상태와 분리해서 취급해서는 안 된다**는 근거가 있다. Azab & Morita (2022, *Transportation Research Part E*)는 truck appointment, truck service order, container relocation을 공동 최적화하면서 delivery schedule, yard capacity, appointment level을 함께 고려했고, 항만에 TAS가 없는 경우 FCFS가 흔한 운영 기준임을 명시한다. <https://www.sciencedirect.com/science/article/abs/pii/S1366554522000680>, <https://trid.trb.org/View/1930218>  
DOI: `https://doi.org/10.1016/j.tre.2022.102673`

다만 **“BMW·Škoda·Toyota·Hyundai류의 자동차 공장에 대해 항만 컨테이너를 projected depletion time 순으로 보내면 실제 line-stop 또는 OTIF가 X% 개선된다”는 공개 실증 근거는 찾지 못했다.** 따라서 귀하의 경우에 가장 적절한 주장은 “time-to-depletion 우선순위가 산업적으로 검증된 자동차 전용 규칙”이 아니라, **VMI/IRP와 항만 appointment/yard-capacity 연구를 합성한 검증 가능한 정책 가설**이라는 것이다. 자동차 JIS 문헌은 재고버퍼가 작고 배송 cycle이 생산 cycle과 밀접하게 연결되는 실제 사례를 보여 주지만, 항만 컨테이너 release 문제 자체의 검증은 아니다. 한 남독일 자동차 JIS 사례에서는 공급업체가 OEM 조립공장에서 18 km 떨어져 있고, 평균 15분마다 15개 seat set을 적재한 FTL이 도착했다고 보고한다. 이 수치는 JIS의 시간민감성을 보여 주는 조건부 사례이지 귀하 네트워크에 직접 이전할 수 있는 보편계수는 아니다. <https://link.springer.com/article/10.1007/s11573-021-01049-6>

## 의사결정의 운영적 정의와 의사결정 시점 정보

귀하의 시뮬레이터에 가장 명확한 결정변수는 컨테이너 \(c\)에 대해

\[
x_{c,t}=
\begin{cases}
1,&\text{decision epoch }t\text{에서 항만 반출/plant-bound dispatch를 확정}\\
0,&\text{항만에 보류}
\end{cases}
\]

로 두는 것이다. 여기서 **release는 customs clearance와 구분**해야 한다. World Bank는 import container dwell time을 “선박에서 하역된 뒤 항만을 떠날 때까지”의 시간으로 정의하며, 따라서 customs release·truck appointment·physical gate-out은 동일한 사건이 아니다. 귀하의 정책에서는 release를 “통관/화물 release 요건을 만족한 컨테이너에 대해 truck/slot을 배정하여 실제 port gate-out을 유발하는 dispatch commitment”로 고정하는 것이 좋다. <https://lpi.worldbank.org/en/about/methodology>, <https://documents1.worldbank.org/curated/en/714571468778763118/pdf/291780TN.pdf>

관측단위는 **container × decision epoch**가 가장 재현성이 높다. 한 컨테이너가 여러 item을 포함한다면 container-level 행동을 유지하되, urgency 계산만 item-level로 분해할 수 있다. 의사결정 시점 \(t\)에서 허용할 정보집합 \(\mathcal F_t\)은 미래 실현값을 포함해서는 안 되며, 최소한 다음을 포함시키는 것이 문헌과 일치한다: 현재 plant/item inventory, 이미 release되어 transit 중인 물량, 확정·공개된 work-order/demand 정보, 현재 port availability/customs 상태, yard 위치와 yard occupancy, 현재 truck availability/position, 예약 가능한 appointment/gate/receiving capacity, 시점 \(t\)까지 관측된 travel/service-time 정보. Busan 실증 연구는 inbound-container handling에서 dwell-time distribution, truck dispatch notice, truck appointment, real-time truck position이 실제로 유용한 정보원임을 보였고, 8개월간 20만 개가 넘는 inbound container 실자료를 사용했다. <https://trid.trb.org/View/1893188>

공장의 “남은 재고량” 자체보다 **lead-time-adjusted depletion slack**을 사용하는 것이 더 적절하다. 아래는 표준 IRP 원리를 귀하 문제에 맞게 합성한 정의이며, 특정 논문에서 그대로 가져온 공식은 아니다.

\[
T^{dep}_{p,i}(t)
=
\inf\{\tau\ge0:
\widehat I_{p,i}(t+\tau)<R_{p,i}(t+\tau)\}
\]

여기서 \(p\)는 plant, \(i\)는 item, \(\widehat I\)는 현재 알려진 inbound를 반영한 projected inventory, \(R\)은 그 시각까지 생산을 실행하기 위해 필요한 누적 material requirement이다. 귀하 모델에서는 batch가 모든 필요 부품을 갖춰야 시작하므로 plant-level critical depletion은 단순 재고최소가 아니라

\[
T^{crit}_p(t)=\min_{i\in \mathcal B_p(t)}T^{dep}_{p,i}(t)
\]

처럼 “다음 생산을 막는 최초 component” 기준이 자연스럽다. 이는 귀하 시뮬레이터의 complementarity를 반영한 내부 정의이다.

컨테이너 \(c\rightarrow p\)의 urgency는

\[
S_c(t)=T^{crit}_{p,c}(t)-\widehat L_{c\rightarrow p}(t)
\]

로 정의할 수 있다. \(S_c<0\)이면 현재 출발해도 예상 고갈 뒤에 도착한다. 리드타임을 명시적으로 경로 결정에 결합해야 한다는 점은 route-dependent lead-time inventory-routing 연구와 일치하며, 일반 IRP는 본질적으로 배송 시점·배송량·routing을 함께 결정한다. <https://www.mdpi.com/2076-3417/13/4/2229>, <https://pubsonline.informs.org/doi/pdf/10.1287/trsc.2013.0472>

**확립된 것:** inventory state, storage capacity, vehicle capacity, lead time과 routing을 공동 고려하는 IRP/VMI 구조. <https://pubsonline.informs.org/doi/10.1287/trsc.2019.0902>, <https://pubsonline.informs.org/doi/abs/10.1287/trsc.1060.0188?journalCode=trsc>, <https://pubsonline.informs.org/doi/10.1287/trsc.1110.0387>  
**귀하 사례에 대한 제안:** batch-feasible depletion slack \(S_c\)를 dispatch urgency로 쓰는 것. 이 정확한 지표가 자동차 항만 inbound에서 표준이라는 근거는 **not found**.

## 야드 점유·리드타임·긴급도·용량을 동시에 다루는 방법

가장 표준적인 수학적 골격은 inventory-routing이다. plant \(p\), period \(t\)에 대해

\[
I_{p,t+1}=I_{p,t}+q_{p,t-L_p}-d_{p,t}
\]

\[
0\le I_{p,t}\le U_p
\]

\[
\sum_p q_{p,t}\le Q\,n_t
\]

로 둘 수 있다. \(I_{p,t}\)는 재고, \(q_{p,t}\)는 출발한 replenishment, \(L_p\)는 release-to-receipt lead time, \(d_{p,t}\)는 material consumption, \(U_p\)는 plant storage capacity, \(Q\)는 truck capacity, \(n_t\)는 가용 truck 수이다. 이 식은 귀하 시스템에 맞춘 canonical formulation이며, IRP 문헌의 핵심 구조인 고객재고, 고객 최대저장량, 배송량, 차량용량, stockout/shortage 비용을 그대로 반영한다. Archetti et al.은 retailer maximum inventory와 capacitated vehicle을 함께 두었고, Solyalı, Cordeau & Laporte (2012, *Transportation Science*)는 uncertain dynamic demand 아래 transportation, holding, shortage cost를 동시에 최소화하는 robust IRP를 제시했다. <https://pubsonline.informs.org/doi/abs/10.1287/trsc.1060.0188?journalCode=trsc>, <https://pubsonline.informs.org/doi/10.1287/trsc.1110.0387>  
DOI: `https://doi.org/10.1287/trsc.1110.0387`

항만 yard capacity는 plant inventory와 별개의 상태변수로 둬야 한다.

\[
Y_t=\text{number of import containers physically occupying the relevant yard at }t,
\qquad
Y_t\le K_Y
\]

를 hard constraint로 둘 수도 있고, 현실적으로 overflow를 허용하는 simulator라면

\[
O_t=\max(0,Y_t-K_Y)
\]

를 penalty로 두는 것이 적절하다. terminal 연구에서는 yard congestion을 단순 capacity cutoff가 아니라 **truck waiting time의 함수**로 직접 목적함수에 넣는 방법도 확립돼 있다. Lee 계열의 2022 *Transportation Research Part B* 연구는 stochastic space allocation model에서 truck waiting time을 명시적으로 포함하고, ship-side와 road-truck service의 priority 차이와 불확실성까지 고려했다. <https://www.sciencedirect.com/science/article/pii/S0191261522000315>  
DOI: `https://doi.org/10.1016/j.trb.2022.02.012`

귀하 ledger와 가장 잘 맞는 목적함수는 다음과 같다.

\[
\min_\pi
E_\pi[
C_{\text{stop}}
+C_{\text{tardy}}
+C_{\text{truck}}
+C_{\text{fuel}}
+C_{\text{depr}}
+C_{\text{holding}}
+\lambda_O C_{\text{overflow}}
]
\]

여기서 \(\pi\)는 release policy이다. 이 형태는 귀하 simulator ledger를 직접 최적화한다는 점에서 장점이 있으며, 일반 IRP의 transportation/holding/shortage cost 구조와 호환된다. <https://pubsonline.informs.org/doi/10.1287/trsc.1110.0387>

한 단계 더 가면, 귀하가 이미 고려 중인 **do-versus-hold counterfactual value**가 단순 depletion-time score보다 더 강하다.

\[
V_c(t)
=
E[
L(\text{hold }c)\mid\mathcal F_t
-
L(\text{release }c)\mid\mathcal F_t
]
\]

여기서 \(L\)은 line-stop + tardiness + logistics + holding + overflow ledger이다. \(V_c>0\)가 클수록 지금 보내는 편이 좋다. 이는 IRP 논문에 있는 표준 공식은 아니며 **귀하 시스템에 맞춘 simulation look-ahead 정책**이다. 특히 assembly가 여러 부품의 동시 availability를 요구할 때 단순 \(I/d\) ratio보다 complementarity와 downstream consequence를 반영할 수 있다는 장점이 있다. 그러나 전역적으로 branch가 빠르게 발산한다면 짧은 look-ahead 또는 top-\(k\) 후보만 branch하는 식으로 계산량을 통제해야 한다.

## 보고된 수치와 어디까지 이전할 수 있는가

항만 연구에는 수치효과가 있으나, 이 수치들을 자동차 plant shortage 개선률로 직접 가져오면 안 된다.

Busan 터미널 연구는 **8개월, 20만 개 초과 inbound containers** 실자료를 기반으로 truck dispatch notice, appointment, 실시간 truck position 등의 정보를 활용했을 때 평균 truck system time을 **47%**, retrieval당 rehandling을 **98%** 줄였다고 보고했다. 단위는 각각 system-time 상대감소율과 rehandling 상대감소율이며, 이것은 **terminal retrieval 성능**이다. plant stockout이나 line-stop 개선률은 아니다. <https://trid.trb.org/View/1893188>

Lee 등의 stochastic yard-space 연구에서는 새 모델의 objective가 기존 capacity-constraint 모델보다 평균 **7.89%** 개선됐고, transporter system time과 road-truck system time이 각각 **17.39%**, **7.14%** 감소했으며, 제안 heuristic의 optimality gap은 실험에서 **0.69% 이하**였다. 이 역시 yard-allocation·truck-delay 결과이며, plant depletion urgency를 사용한 효과가 아니다. <https://www.sciencedirect.com/science/article/pii/S0191261522000315>

Parmaksizoglou, Bombelli & Sharpanskykh (2024, *Logistics*)의 auction-based TAS에서는 demand가 특정 시간대에 몰리는 최악 instance에서 appointment로 서비스된 truck 비율이 **79%**까지 떨어졌고, 70 jobs가 넘는 집중형 instance에서는 1시간 제한 내 최적성 증명이 어려웠으나 대부분 best solution은 10분 이내 발견됐으며, 대부분 instance에서 theoretical optimum 대비 **5% 이내** solution이 얻어졌다. 이것은 **slot capacity가 release 가능성을 실제로 제한한다**는 증거로 쓸 수 있지만 plant material urgency의 효과를 의미하지 않는다. <https://www.mdpi.com/2305-6290/8/2/40>  
DOI 및 공개 코드: `https://doi.org/10.4121/BFDAB7C9-6BF0-4B36-BFDD-B0B87D6DDBFD` <https://research.tudelft.nl/en/datasets/truck-appointment-systems-auction-based/>

자동차 JIS 사례의 **18 km, 15분 간격, 15 seat sets/FTL**은 소형 buffer와 생산 cycle 동기화가 가능한 매우 짧은 공급루프 사례다. 귀하의 port-to-plant release lead time이 수시간~수일이라면 이 숫자를 parameter로 이전해서는 안 된다. 이전 가능한 것은 “고갈시간과 lead time의 상대관계가 중요하다”는 구조적 아이디어뿐이다. <https://link.springer.com/article/10.1007/s11573-021-01049-6>

따라서 귀하 실험에 외부에서 옮겨 쓸 수 있는 것은 **효과크기 숫자**가 아니라 모델 구조다. 즉, capacity, inventory, lead time, truck availability, terminal congestion을 동시에 취급해야 한다는 구조는 잘 확립되어 있지만, \(\lambda_O\), safety margin, release threshold 또는 기대 cost-improvement %는 귀하 simulation에서 추정해야 한다.

## 공개 검증자료: 무엇이 있고 무엇이 없는가

요구하신 가장 엄격한 형태, 즉 **같은 delivery window에 대해 container-level port-yard history와 destination plant의 item-level stock history가 동시에 공개된 실제 자료**는 **not found**다. 조사한 공개 자료들은 어느 한쪽만 제공하거나 synthetic/benchmark이다.

Moetz, Quetschlich & Otto의 2020 Mendeley automotive production-network dataset은 1 OEM, 4 first-tier, 2 second-tier 공급자를 포함한 12-node 네트워크, 28,049 products, initial/max inventory, 11 arcs의 lead time 및 capacity, BOM, 14-day customer demand를 제공하며 CC BY 4.0이다. 이는 자동차 inventory-routing/production benchmark로는 유용하지만 **실제 항만 yard container history와 동기화된 시계열 plant stock 기록은 아니다**. <https://data.mendeley.com/datasets/pr3sdy5vp3/1>  
접근: `https://data.mendeley.com/datasets/pr3sdy5vp3/1`

TU Delft/4TU의 Truck Appointment Systems 자료는 2024 연구의 공개 코드·supplementary material이며 2025년 공개되었다. terminal appointment 알고리즘 재현에는 쓸 수 있지만 **plant stock history가 없다**. <https://research.tudelft.nl/en/datasets/truck-appointment-systems-auction-based/>

미국 BTS Supply Chain and Freight Indicators에는 port inside/outside-gate 지표, terminal dwell time, container volumes 등이 공개되어 있지만 집계 수준 자료이며 특정 container의 yard 체류와 특정 자동차 공장의 동일 delivery-window inventory를 연결하지 않는다. 따라서 외부 synchronized validation으로 사용할 수 없다. <https://www.bts.gov/freight-indicators>

2026년에 공개된 “Port container dwell time log”라는 CC0 자료도 존재하지만 작성자가 **invented container terminal**에서 생성했다고 명시한 synthetic dataset이다. 약 499 containers, 10 vessel calls, discharge/customs release/gate-out 등의 이벤트를 담지만 plant inventory와 연결되지 않으므로 실제 외부검증 자료로 취급해서는 안 된다. <https://databasesample.com/datasets/port-container-dwell-time-log>

FMC National Shipper Advisory Committee는 오히려 container unloaded, terminal location, pickup-available date 같은 milestone을 표준화·공개할 필요가 있다고 권고했다. 이것은 미국에서도 container-level event data가 일관되게 공개되지 않는 현실을 보여 주지만, plant inventory 제공 권고까지 포함하는 것은 아니다. <https://www.fmc.gov/wp-content/uploads/2022/12/NSAC-Recommendation_December2022.pdf>

따라서 현재 가능한 외부 검증은 두 층으로 구분해야 한다. **구조 검증:** 공개 automotive network benchmark로 inventory/capacity/lead-time 논리를 확인. **항만 검증:** TAS/yard 자료로 pickup, congestion, yard-capacity 논리를 확인. 두 자료를 결합해 “실제 synchronized port→plant validation을 했다”고 표현하는 것은 부정확하다.

## 재현 가능한 비교 프로토콜과 반증 조건

귀하의 30초 tick, 약 8.6일 horizon에 맞춰 다음 프로토콜이면 실제 실행 없이도 완전히 preregister할 수 있다. 비교의 통계적 핵심은 동일 seed를 policy별로 재사용하는 **common random numbers(CRN)**이다. Glasserman & Yao (1992, *Management Science*)는 CRN이 stochastic-system 비교의 차이 추정분산을 줄이는 표준 기법이며, 특히 discrete-event simulation의 event timing 구조에서 조건을 분석했다. <https://pubsonline.informs.org/doi/abs/10.1287/mnsc.38.6.884>  
DOI: `https://doi.org/10.1287/mnsc.38.6.884`

**Baseline**은 “port-ready oldest-first/FCFS”로 고정한다. 즉 customs/physical availability/appointment feasibility를 만족한 container 중 가장 오래 기다린 것을 먼저 release하고 plant depletion을 보지 않는다. TAS가 없는 터미널에서 FCFS가 흔한 참조 운영이라는 점은 Azab & Morita의 설명과 맞는다. <https://www.sciencedirect.com/science/article/abs/pii/S1366554522000680>

**Treatment**는 feasible container마다 \(S_c=T^{crit}_{p,c}-\widehat L_{c\to p}\)를 계산해 가장 작은 slack을 우선 release하되, yard occupancy가 임계치에 접근하면 dwell reduction value를 tie-breaker로 넣는다. 더 강한 버전은 top-\(k\) 후보에 대해 귀하의 do-versus-hold short-horizon counterfactual \(V_c\)를 계산하여 \(V_c\) 최대를 선택한다. 후자는 표준문헌의 정책이 아니라 귀하 시뮬레이터용 실험정책이다.

**Overflow는 event count와 duration을 분리**해야 한다. yard occupancy를 \(Y_t\), capacity를 \(K_Y\), tick 길이를 \(\Delta=0.5\)분이라 하면

\[
N_{\text{overflow}}
=
\sum_t
1[Y_{t-1}\le K_Y,\;Y_t>K_Y]
\]

는 overflow **진입 횟수**이고,

\[
M_{\text{overflow}}
=
0.5\sum_t1[Y_t>K_Y]
\]

는 overflow **지속분(minutes)**이다. severity까지 보려면

\[
VM_{\text{overflow}}
=
0.5\sum_t\max(0,Y_t-K_Y)
\]

로 container-minutes를 별도 보고한다. 세 지표는 서로 바꿔 쓰면 안 된다.

**Demand-weighted shortage minutes**는 plant \(p\), tick \(t\)의 실제 production demand weight를 \(w_{p,t}\)라 두고

\[
DWSM
=
0.5
\sum_{p,t}
w_{p,t}\,
1[\text{demand exists but batch cannot start for material shortage}]
\]

로 고정한다. \(w_{p,t}=1\)이면 line-shortage minutes이고, \(w_{p,t}=\) 해당 tick의 demanded units 또는 batch quantity이면 units·minutes가 된다. 서로 다른 board를 비교하려면

\[
nDWSM=
\frac{DWSM}{\sum_{p,t}w_{p,t}}
\]

도 같이 보고하여 “수요단위당 shortage minutes”를 만든다. 이 정의는 귀하 simulator를 위한 preregistered metric이며 문헌의 표준 KPI라는 증거는 **not found**.

학습/검증 누수를 막기 위해 다섯 board 중 네 개에서 threshold, safety margin, \(\lambda_O\), counterfactual horizon, \(k\)를 고정하고 **한 board를 완전히 held out**한다. 더 안전한 설계는 five-fold leave-one-board-out이다. 각 seed \(s\)에 대해

\[
\Delta_s=M_s^{treatment}-M_s^{baseline}
\]

를 계산하고 평균은 반드시 paired difference로 보고한다. CRN은 policy별 같은 stochastic input stream을 써 비교분산을 낮추기 위한 방식이다. <https://pubsonline.informs.org/doi/pdf/10.1287/opre.39.4.583>, <https://pubsonline.informs.org/doi/abs/10.1287/mnsc.38.6.884>

귀하의 total-cost ledger에는 horizon에서 미완료 주문이 tardiness를 아직 지불하지 않는 구조적 censoring이 있으므로, **total cost만 1차 승패기준으로 두면 안 된다.** 이는 외부문헌 주장이 아니라 귀하가 제시한 모델 속성에서 직접 나오는 문제다. 최소한 paired total cost, OTIF, DWSM, open-late quantity at horizon, overflow event count, overflow minutes를 동시에 기록하고, 가능하면 censoring 보조지표로

\[
C^{terminal}_{late}
=
\sum_{o\;open}
\max(0,H-d_o)\,q_o\,r_o
\]

를 별도로 계산해야 한다. \(H\)는 horizon tick, \(d_o\)는 due tick, \(q_o\)는 order quantity, \(r_o\)는 unit tardiness rate이다. 이 보조항을 공식 ledger에 섞을 필요는 없지만, “late order를 닫아 ledger tardiness가 오히려 증가하는 현상”을 진단할 수 있다.

**이 방법을 반증하는 결과**도 미리 선언해야 한다. Held-out board에서 depletion-aware policy가 baseline보다 DWSM를 줄이지 못하거나, DWSM 감소가 있더라도 overflow event/duration, total paired cost, OTIF 또는 귀하의 legal/blocked-order guardrail을 악화시켜 preregistered acceptance rule을 통과하지 못하면 방법은 실패로 판정한다. 더 강한 반증은 treatment가 공장별 depletion-time ranking을 크게 바꾸면서도 paired seeds 전반에서 shortage outcome에 일관된 개선을 만들지 못하는 경우다. 그 결과라면 “depletion time이 dispatch value의 충분한 proxy”라는 가설을 버리고, complementarity를 직접 포착하는 counterfactual \(V_c\) 또는 더 넓은 rolling-horizon optimization으로 이동해야 한다.

| 귀하 사례에 대한 권고 | 뒷받침 근거 |
|---|---|
| container release를 customs clearance와 분리하고, 실제 gate-out을 유발하는 dispatch decision으로 정의 | World Bank dwell-time 정의 <https://lpi.worldbank.org/en/about/methodology>, <https://documents1.worldbank.org/curated/en/714571468778763118/pdf/291780TN.pdf> |
| 단순 재고량 대신 lead-time-adjusted projected depletion slack 사용 | VMI/IRP의 inventory·delivery timing·capacity 구조: Archetti et al. 2007; Lagos et al. 2020 <https://pubsonline.informs.org/doi/abs/10.1287/trsc.1060.0188?journalCode=trsc>, <https://pubsonline.informs.org/doi/10.1287/trsc.2019.0902> |
| yard occupancy와 truck/appointment capacity를 plant urgency와 동시에 최적화 | Lee et al. 2022; Azab & Morita 2022 <https://www.sciencedirect.com/science/article/pii/S0191261522000315>, <https://www.sciencedirect.com/science/article/abs/pii/S1366554522000680> |
| overflow는 event count, minutes, container-minutes를 별도 보고 | yard congestion을 waiting-time/capacity 효과로 직접 모델링한 terminal 연구 <https://www.sciencedirect.com/science/article/pii/S0191261522000315> |
| paired seeds/CRN으로 baseline 대비 차이를 추정 | Glasserman & Yao 1992; Nelson & Matejcik 계열 CRN 비교 연구 <https://pubsonline.informs.org/doi/abs/10.1287/mnsc.38.6.884>, <https://pubsonline.informs.org/doi/pdf/10.1287/opre.39.4.583> |
| 공개 synchronized yard+plant stock history를 외부 검증 자료로 주장하지 말 것 | 만족하는 공개 dataset은 **not found**; Mendeley automotive data와 TU Delft TAS 자료는 각각 한쪽만 제공 <https://data.mendeley.com/datasets/pr3sdy5vp3/1>, <https://research.tudelft.nl/en/datasets/truck-appointment-systems-auction-based/> |
| held-out board에서 DWSM·OTIF·overflow·paired total cost를 동시에 통과해야 채택 | IRP가 shortage/holding/transport를 공동 목적에 포함한다는 표준 구조 <https://pubsonline.informs.org/doi/10.1287/trsc.1110.0387> |
