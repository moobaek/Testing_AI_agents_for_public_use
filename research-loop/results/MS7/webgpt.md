방식: 심층 리서치(6.2 Extra High)
질문 id: MS7

# [MS7] 29대 고정 차량·생산 결합 인바운드 물류의 실시간 의사결정 대안: 시간확장 흐름, 컬럼 생성, MPC, CP, 그리고 feasibility-first

## 결론

가장 중요한 결론은 **현재 ALNS가 실패하는 이유를 “탐색이 약해서”라고 볼 근거가 거의 없다는 것**이다. 지금 병목은 31개 목적항의 평가가 아니라 **후보 생성기가 실행 가능한 상태공간을 존중하지 못한다는 것**이다. 시간창, 이미 실린 화물, 미배송 화물, 운전·휴식, 도크와 차량 위치가 결합된 상태에서 불가능한 tour를 만든 뒤 repair하는 구조는, 좋은 목적함수가 있어도 후보가 선택 단계까지 도달하지 못한다. 반대로 실제 실시간 차량계획 문헌에서 반복해서 성공하는 패턴은 “큰 경로를 먼저 만들고 수리”보다 **처음부터 실행 가능성을 보존하는 작은 재최적화**, **실행 가능한 route/column만 master에 넣기**, 또는 **차량을 개별 경로가 아니라 집계 flow로 먼저 계획하고 실제 dispatch는 별도 계층에서 수행하기**다. 동적 VRPTW의 column-generation 연구도 과거 epoch의 실행 가능한 route를 재사용하고 제한된 시간만 새 column을 생성하는 방식으로 실시간화했으며, insertion 계열은 애초에 feasible position에만 요청을 넣는 구조 때문에 상용·동적 계획에 오래 쓰여 왔다. [출처](https://pubsonline.informs.org/doi/10.1287/trsc.1050.0133) [출처](https://www.sciencedirect.com/science/article/pii/S0377221705004698) [출처](https://pubsonline.informs.org/doi/10.1287/trsc.1030.0046)

질문의 다섯 방법 중 **“수십 대 차량에서 실시간으로 작동했다”는 증거가 가장 강한 것은 집계형 time-expanded flow/MPC, 동적 column generation, feasibility-preserving insertion**이다. Rossi·Zhang·Pavone의 time-expanded MPC는 7,175번의 MILP를 commodity PC에서 평균 15.1초, 중앙값 14초, 최대 61초에 풀었고, 차량·승객 개별 변수를 제거한 집계 모델이라 대규모 fleet로 확장된다고 보고한다. 다만 이는 승객 수요의 지역 간 흐름·rebalancing 문제이지, 다품목 BOM, pickup–delivery precedence, 적재 중 화물, EU 운전시간을 갖는 귀하의 문제를 그대로 푼 증거는 아니다. [출처](https://cs.stanford.edu/people/jure/pubs/driving-icra18.pdf#page=6) [출처](https://cs.stanford.edu/people/jure/pubs/driving-icra18.pdf) Chen–Xu의 동적 column generation은 hard time window VRP에서 각 decision epoch마다 기존 column을 재사용하고 set-partitioning master를 푸는 방식이며, 후속 문헌은 Solomon 기반 실험에서 계산을 10초로 제한한 DYCOL이 무제한 column generation과 비슷한 품질을 낸다고 정리한다. [출처](https://pubsonline.informs.org/doi/10.1287/trsc.1050.0133) [출처](https://www.researchgate.net/publication/257196300_A_review_of_dynamic_vehicle_routing_problems) 별도의 실제 긴급출동 사례에서는 약 100 service units와 약 200 events 규모의 custom dynamic column generation이 좋은 해를 1초 미만에, 최적 또는 거의 최적인 해를 5초 이내에 낸다고 보고되었다. [출처](https://webdoc.gwdg.de/ebook/e/2003/zib_2/reports/ZR-01-22.pdf#page=5)

반면 **constraint programming(CP)을 귀하의 29대 fleet에서 매 dispatch epoch마다 full reoptimization하는 것은 아직 “실시간이라고 검증된 안전한 선택”으로 분류하기 어렵다**. CP Optimizer의 interval/sequence variable은 시간창·순서·자원·동기화 제약을 매우 자연스럽게 표현할 수 있고, VRP with synchronization 연구에서도 그 구조가 사용되었다. [출처](https://eprints.uet.vnu.edu.vn/eprints/id/eprint/4061/2/COR-H%C3%A0%20et%20al%202020.pdf#page=4) [출처](https://doi.org/10.1007/s10951-014-0408-7) 그러나 2026년 Savannah 실제 paratransit 연구는 수백 요청 규모의 풍부한 pickup–delivery/shift 문제를 OR-Tools CP로 잘 풀었지만 **정적 day-ahead 문제에 30분 time limit**을 썼으며, 저자들도 dynamic rolling horizon을 향후 연구로 명시한다. 따라서 “CP는 rich feasibility model로 매우 유망”과 “CP가 귀하의 의사결정 주기로 실시간”은 다른 주장이다. [출처](https://drops.dagstuhl.de/storage/00lipics/lipics-vol379-cp2026/html/LIPIcs.CP.2026.31/LIPIcs.CP.2026.31.html)

따라서 제가 권하는 첫 번째 moonshot은 **route optimizer를 하나 더 만드는 것이 아니라, time-expanded flow를 “shadow advisor”로 붙이는 것**이다. 실제 행동은 지금의 greedy가 만든 **검증된 feasible bundles 중에서만** 고르게 하고, flow 모델은 6–24시간 앞의 “truck-time가 어디에 있어야 가치가 높은가”를 계산해 **현재 후보의 점수에 작은 dual/flow bonus만 더한다**. 이렇게 하면 현재 ALNS의 가장 치명적인 문제—불가능한 tour 생성—를 완전히 우회하면서도, 15/15 seed에서 이긴 backlog-value의 핵심 메커니즘인 “지금 보내지 않을 때 미래에 밀리는 작업의 가치”를 훨씬 싼 집계 최적화로 근사할 수 있다. 이 부분은 아래에서 가장 구체적으로 설계한다.

## 어떤 방법이 실제로 실시간인가

여기서 “실시간”은 논문이 그 표현을 사용했다는 것과, **귀하의 29대·생산 BOM·EU 휴식 제약에 바로 적용 가능하다**는 것을 분리해 판정해야 한다. 다음 표의 “증거” 열은 출판된 결과이고, 마지막 열은 귀하의 문제에 대한 제 판단이다.

| 접근 | 출판된 실시간성 증거 | 규모·시간·제약 | 귀하의 문제로의 외삽 |
|---|---|---|---|
| **Rolling-horizon time-expanded flow / aggregate MPC** | 강함. AMoD time-expanded MPC가 실제 DiDi 수요 기반 시뮬레이션에서 반복 최적화되었고 7,175 solve 평균 15.1초, max 61초. [출처](https://cs.stanford.edu/people/jure/pubs/driving-icra18.pdf#page=6) [출처](https://cs.stanford.edu/people/jure/pubs/driving-icra18.pdf) | 지역×시간 집계 vehicle flow, demand forecast, rebalancing. 차량 수에 직접 비례하지 않는 모델 구조. | **Advisor로는 최상**, exact dispatcher로는 과도한 단순화. BOM·cargo identity·driver rest를 집계하면 근사 모델이 된다. |
| **Dynamic column generation** | 강함. Chen–Xu는 hard-TW dynamic VRP에 real-time column generation을 제안했고 insertion보다 대부분의 test에서 우수. [출처](https://pubsonline.informs.org/doi/10.1287/trsc.1050.0133) 후속 정리는 10초 제한을 보고한다. [출처](https://www.researchgate.net/publication/257196300_A_review_of_dynamic_vehicle_routing_problems) | Solomon 계열 dynamic VRPTW; 이전 epoch column 재사용. 별도 ADAC 사례는 약 100 units/200 events에서 <5초 near-optimal. [출처](https://webdoc.gwdg.de/ebook/e/2003/zib_2/reports/ZR-01-22.pdf#page=5) | **29대는 충분히 현실적인 규모**지만 pricing에 귀하의 BOM/driver/legal state를 넣으면 난도가 급증. “기존 feasible tour를 column으로 재사용”하면 위험이 크게 줄어듦. |
| **Coarse fluid MPC** | 강함, 단 차량 routing 자체보다는 fleet redistribution에 강함. time-expanded aggregate flow가 대규모 fleet에서 real-time 가능하다는 실험이 있음. [출처](https://cs.stanford.edu/people/jure/pubs/driving-icra18.pdf#page=6) | 개별 lot/vehicle 대신 지역·시간별 수량을 제어. | **생산 starvation의 장기 압력 신호를 만드는 데 매우 적합**. 현재 greedy와 결합하면 full route exactness가 필요 없다. |
| **Constraint programming / interval variables** | rich VRP 제약을 잘 표현한다는 증거는 강함. [출처](https://eprints.uet.vnu.edu.vn/eprints/id/eprint/4061/2/COR-H%C3%A0%20et%20al%202020.pdf#page=4) [출처](https://doi.org/10.1007/s10951-014-0408-7) 그러나 real-time tens-of-vehicles 증거는 약함. | time windows, sequence, synchronization, capacities 표현 가능. Savannah 실사례는 30분 static solve. [출처](https://drops.dagstuhl.de/storage/00lipics/lipics-vol379-cp2026/html/LIPIcs.CP.2026.31/LIPIcs.CP.2026.31.html) | **feasibility checker나 short-horizon repair engine으로는 유망**, 매 free-truck event full optimization에는 아직 고위험. |
| **Feasibility-first insertion + repair** | 매우 강한 실무적 실시간성. PDPTW insertion은 빠르고 상용 routing에서 널리 쓰인다고 보고되며, time-window slack을 직접 보존하는 변형도 있다. [출처](https://www.sciencedirect.com/science/article/pii/S0377221705004698) [출처](https://pubsonline.informs.org/doi/10.1287/trsc.1030.0046) | 한 연구의 100–1,000 customer initial construction은 평균 0.02–1.88초. [출처](https://doi.org/10.1016/j.jksuci.2011.10.006) | **현재 ALNS를 가장 적은 코드로 구조적으로 고칠 방법**. 단, global production coupling은 별도 score/advisor가 필요. |

특히 insertion 결과는 귀하의 실패 양상과 정확히 반대 방향이다. Lu–Dessouky의 알고리즘은 “최저 추가 거리”만 보지 않고 **삽입으로 소모되는 time-window slack**도 비용에 넣으며, feasible insertion이 없으면 새 route를 만드는 방식이다. [출처](https://www.sciencedirect.com/science/article/pii/S0377221705004698) Campbell–Savelsbergh는 time window, shift limit, variable quantity 등 실제 제약을 포함한 insertion을 신중히 구현하면 기본적인 \(O(n^3)\) 수준을 대체로 유지할 수 있다고 보였다. [출처](https://pubsonline.informs.org/doi/10.1287/trsc.1030.0046) 즉 귀하의 ALNS에서 destroy–repair를 유지하더라도, repair가 “목적함수 좋은 삽입”보다 **법적·물리적 feasibility를 보존하는 삽입**을 우선해야 한다는 문헌적 근거가 있다.

Column generation도 같은 철학이다. 한 column을 “차량 하나가 실제로 수행할 수 있는 complete 또는 committed-prefix-compatible trip”으로 정의하면, master는 애초에 불가능한 경로를 볼 필요가 없다. Chen–Xu의 동적 방법은 과거 epoch의 column을 보존하면서 새 요청을 다루기 때문에 매번 route space를 처음부터 재생성하지 않는다. [출처](https://pubsonline.informs.org/doi/10.1287/trsc.1050.0133) 이는 귀하의 state save/restore와도 잘 맞지만, pricing subproblem에 **이미 적재된 cargo, pickup–delivery precedence, release, 시간창, 540/1,080/90/1,320틱 운전·휴식 상태, 도크**를 모두 넣으면 resource-constrained shortest path가 무거워진다. 따라서 처음부터 branch-and-price를 만드는 것은 time-expanded advisor보다 시험비용이 높다. 최신 branch-and-price 연구도 soft windows와 picking/loading을 포함한 50-customer 인스턴스에서 “수분 안에 near-optimal” 수준을 보고하므로, 귀하의 1분 baseline에 바로 삽입할 만큼 가벼운 방법이라고 보기는 어렵다. [출처](https://www.wi.uni-muenster.de/research/publications/171174) [출처](https://pubsonline.informs.org/doi/abs/10.1287/ijoc.2021.1151?journalCode=ijoc)

## 다섯 접근법에 대한 moonshot 가설과 kill criterion

아래 수치는 **실측값이 아니라 사전등록용 예측값**이다. 귀하가 이미 관찰한 15-seed 결과—backlog-value가 accrued cost를 평균 23% 낮췄지만 느리고, A/B starvation이 local value-density에서 심해졌으며, fleet slack과 policy quality가 상호대체가 아니라 상호증폭—를 이용한 추정이다.

| 우선순위 | 아이디어 | 한 문장 가설 | 메커니즘과 이 환경에서 이길 이유 | 가장 싼 첫 시험 | 사전등록 예측 | Kill criterion |
|---|---|---|---|---|---|---|
| **1** | **Time-expanded flow shadow advisor** | “경로를 직접 결정하지 않아도, 미래의 truck-time 희소가치만 제대로 계산하면 backlog-value 이득의 절반 이상을 회수할 수 있다.” | 29대가 거의 항상 바쁘고, local score가 A/B 중 한쪽을 굶기는 환경에서는 truck 한 대의 **미래 위치**가 핵심 상태다. aggregate flow는 이 전역 scarcity를 싸게 계산한다. | 실제 dispatch를 바꾸지 않는 shadow mode에서 각 greedy candidate의 flow marginal value를 로그로 남김. 그 후 offline replay로 순위 뒤집힘만 측정. | baseline 대비 accrued **−6%~−12%**, backlog-value 개선폭의 30~60% 회수; 추가 계산시간 **<20%**. | 15 paired seeds에서 median 개선 <3%, 또는 blocked order/법규 위반 증가, 또는 advisor가 25% 이상 epoch에서 greedy feasible set과 모순된 신호를 냄. |
| **2** | **Feasibility-first insertion repair** | “31-term objective를 건드리지 않고 repair 순서만 뒤집어도 ALNS 후보의 대부분을 실제 선택 가능한 상태로 만들 수 있다.” | 지금은 평가 함수가 아니라 candidate validity가 병목. 하드 제약을 insertion 단계에서 만족시키고 soft TW violation을 별도 penalty로 보내면 평가 가능한 후보 수가 급증한다. | 기존 destroy는 그대로 두고 repair만 `feasible insertion → regret/slack → soft-TW repair`로 교체. | candidate hard-feasible rate **>95%**, ALNS가 적어도 **20%의 decision epochs에서** baseline과 다른 유효 후보 제시; accrued −2%~−7%. | hard-feasible <90% 또는 15 seeds 중 ALNS가 실제 선택되는 epoch <5%, 혹은 runtime >2×. |
| **3** | **Coarse fluid MPC** | “lot와 truck identity를 지운 유체 모델도 A/B starvation의 방향성은 정확히 잡아낼 것이다.” | value-density 실패는 개별 lot 우선순위보다 **공장 간 capacity allocation** 오류였다. 시간대별 truck-hours와 BOM-equivalent deficit만 최적화하면 그 global allocation을 포착 가능. | 1시간 bucket, A/B 및 상류군별 truck-time supply/demand만 LP로 계산해 shadow price를 기록. | A/B open-order 불균형의 seed별 절대차 **30% 이상 감소**, accrued −5%~−10%. | 전체 accrued가 <3% 개선하거나 한 plant의 terminal open orders가 baseline 대비 >25% 악화. |
| **4** | **Dynamic column generation from known-feasible tours** | “새 route를 무작정 만들지 말고 simulator가 이미 검증한 tour 변형만 column으로 쌓으면, exact-ish optimization을 feasibility 붕괴 없이 할 수 있다.” | vehicle-wise feasible column은 master가 cargo/time-window 오류를 만들 수 없게 한다. 생산 coupling은 column reward나 master side constraint로 처리 가능. | 처음에는 pricing solver 없이, greedy/backlog-value가 이미 생성한 feasible tours를 column pool로 모아 set-partitioning LP만 풂. | LP advisor가 baseline 선택을 10~25% epoch에서 뒤집고 accrued −5%~−12%; master solve <2초. | column pool의 95%가 dominated되거나 LP signal과 realized marginal value 상관이 <0.2, 또는 pricing 없이는 개선 <3%. |
| **5** | **CP interval-variable short-horizon oracle** | “CP의 가치는 global optimizer가 아니라 ‘이 prefix 뒤에 실제로 실행 가능한 2~3 stop continuation이 존재하는가’를 빠르게 증명하는 데 있다.” | 귀하의 현재 실패는 temporal/resource feasibility다. interval/sequence propagation은 이 종류의 논리적 배제에 강하다. [출처](https://eprints.uet.vnu.edu.vn/eprints/id/eprint/4061/2/COR-H%C3%A0%20et%20al%202020.pdf#page=4) [출처](https://doi.org/10.1007/s10951-014-0408-7) | free truck 한 대와 상위 5~10 bundles만 2-stop horizon CP로 검사하고, greedy의 top candidate가 extendable인지 shadow logging. | top greedy candidate 중 **5~15%가 미래 infeasibility 위험**으로 걸러지고, 이를 제외할 경우 accrued −2%~−6%. | median solve >1초/decision 또는 15 seeds에서 걸러진 후보의 실제 후속 손실이 대조군보다 유의하게 크지 않음. |

이 순위는 “최종 기대 성능” 순서가 아니라 **예상 이득 ÷ 첫 실험 비용** 순서다. Column generation이나 CP가 장기적으로 더 강력할 수 있지만, 귀하의 현재 상황에서는 **먼저 optimizer가 정확한 route를 만들 필요 자체가 없는 advisor 계층**을 시험하는 것이 훨씬 싸다.

## 가장 적은 변경으로 만드는 time-expanded flow advisor

가장 작은 버전은 **화물을 flow로 정확히 모델링하지 않는 것**이다. 첫 실험에서 모델링할 것은 “truck-equivalent capacity의 미래 위치”뿐이다. 이는 중요한 의도적 단순화다. 표준 단일상품 min-cost flow는 정수 supply/capacity를 갖는 경우 integral basic feasible solution을 갖는 network structure를 이용할 수 있고, 전용 min-cost-flow solver는 일반 MIP보다 빠를 수 있다. [출처](https://web.stanford.edu/~ashishg/msande111/aut07/notes/supplement.pdf#page=21) [출처](https://developers.google.com/optimization/mip) 그러나 BOM item별 화물 흐름, 동일 lot의 대안 bundle, pickup–delivery pairing, 차량별 driver state 같은 side constraint를 붙이는 순간 순수 network-flow 구조를 잃을 수 있고 LP/MILP 또는 근사가 필요하다. 따라서 **“MCF이니까 29개의 실제 truck route가 자동으로 exact하게 나온다”는 주장은 여기서는 잘못**이다.

가장 싼 F0 모델은 다음과 같다. 시간 bucket을 처음에는 \(\Delta=120\) ticks=1시간으로 잡고, horizon은 12~24시간으로 둔다. 노드는 \((l,t)\), 즉 location \(l\)에 bucket \(t\) 시작 시 가용한 truck 수다. wait arc \((l,t)\rightarrow(l,t+1)\)은 truck이 그 위치에 남는 것을 뜻한다. move arc \((l,t)\rightarrow(l',t+\tau_{ll'})\)는 empty 또는 generic service movement다. 이미 진행 중인 truck은 현재 committed arrival node로 supply를 고정하여 넣고, 이미 적재된 cargo는 **advisor가 취소하거나 재배치하지 못하게** 한다. 미래 free truck만 decision flow가 된다.

순수 F0 objective는 대략

\[
\min \sum_{a\in A} c_a x_a
\;+\;
\sum_{p,t} \lambda_{p,t}\,s_{p,t}
\;+\;
\sum_{p} \phi_p\,B_{p,H}
\]

로 두면 된다. 여기서 \(x_a\)는 truck-equivalent flow, \(s_{p,t}\)는 plant \(p\)의 예상 shortage/stoppage proxy, \(B_{p,H}\)는 horizon 끝의 terminal backlog proxy다. \(c_a\)는 travel·truck cost이고, \(\lambda_{p,t}\)는 “그 시간에 truck capacity를 공급하지 못했을 때 발생할 것으로 추정되는 생산비용”이다. **due date 자체를 \(\lambda\)로 쓰면 안 된다.** 귀하의 결과에서 overdue forcing이 15/15로 졌기 때문이다. 대신 현재 backlog-value 계산에서 이미 사용하는 “후속 작업 지연 비용”을 plant×time bucket 수준으로 집계하는 것이 더 일관된다.

핵심 보존식은 단순하다.

\[
\sum_{a\in \delta^-(l,t)}x_a + q_{l,t}
=
\sum_{a\in \delta^+(l,t)}x_a ,
\]

여기서 \(q_{l,t}\)는 현재 상태에서 주입되는 차량 supply다. 이 구조만 유지하면 **vehicle conservation은 exact**하다. 반면 화물은 첫 버전에서 conservation equation을 만들지 않는다. 실제 cargo feasibility는 전적으로 기존 greedy bundle generator와 simulator validator가 책임진다.

dispatch epoch에서 기존 코드가 feasible candidates \(b\in\mathcal B(v)\)를 만든 뒤, 각 후보를 “이 트럭이 이 bundle을 실행하면 future flow state가 어떻게 변하는가”로만 평가한다. 가장 단순한 score는

\[
\text{score}'(b)
=
\text{score}_{greedy}(b)
-\alpha\left[V_{\mathrm{flow}}(S\mid b)-V_{\mathrm{flow}}(S)\right],
\]

또는 더 싸게는 flow LP의 node potential \(\pi_{l,t}\)를 사용하여

\[
\text{bonus}(b)
=
\alpha \bigl(
\pi_{\text{dest}(b),\,t+\tau_b}
-\pi_{\text{origin}(v),t}
\bigr)
+
\beta\,R_b
\]

로 만든다. \(R_b\)는 그 bundle이 완화하는 plant-time shortage reward다. 이때 **advisor는 새 tour를 생성하지 않는다.** 기존 greedy가 “법규·적재·release·cargo·시간창을 만족한다”고 이미 판정한 bundle들 중 순서만 살짝 바꾼다. 이것이 현재 ALNS와 구조적으로 가장 큰 차이다.

구현은 아래 정도의 논리면 충분하다.

```text
on dispatch_epoch(free_truck v, state S):

    B = existing_greedy_generator.feasible_bundles(v, S)
    if B is empty:
        return existing_fallback()

    if flow_plan is stale:
        snapshot aggregate truck positions / committed arrivals
        estimate plant-time shortage pressure from current released work + BOM
        solve coarse time-expanded LP/MCF with strict timeout
        cache node potentials and planned lane flows

    for b in B:
        base = current_greedy_score(b)
        advice = marginal_flow_value(b, cached_plan)
        score[b] = base + clipped(alpha * advice)

    chosen = argmax(score)

    if simulator_validator(chosen) fails:
        chosen = current_greedy_choice(B)

    return chosen
```

첫 번째 실험에서는 `alpha=0`으로 shadow mode만 돌리면 된다. 즉 **아무 행동도 바꾸지 않고** 각 decision마다 “flow advisor라면 어떤 후보를 선호했는가”, “그 후보를 실제 backlog-value가 얼마나 높게 평가했는가”, “A와 B 중 어느 plant 쪽 capacity shadow price가 높았는가”를 로그로 남긴다. 이미 state save/restore와 decision-diff가 있으므로, advisor가 greedy와 다른 상위 후보를 낸 epoch만 선택적으로 branch하여 realized 1–3 tour marginal cost를 재면 전체 simulation을 매 후보마다 다시 돌리는 것보다 훨씬 싸게 calibration할 수 있다.

### 화물·BOM을 조금 더 넣는 F1 버전

F0가 방향성은 맞지만 신호가 너무 거칠다면 다음 한 단계만 추가한다. **기존 greedy가 생성한 feasible bundle을 service arc로 사용**한다. bundle \(b\)가 현재 위치 \(i\)에서 출발해 \(j\)에 도착하고 duration이 \(d_b\)라면

\[
(i,t)\rightarrow(j,t+d_b)
\]

라는 arc를 만든다. 이 arc의 cost에 그 bundle이 공급하는 BOM-equivalent shortage relief를 음의 비용으로 넣는다. 그러면 future lane capacity와 생산가치가 한 모델에서 만나게 된다.

문제는 같은 lot가 여러 bundle arc에 중복될 수 있다는 점이다. 여기에

\[
\sum_{b:\ell\in b} x_b \le 1
\]

같은 constraint를 붙이면 모델은 더 이상 순수 min-cost flow가 아니다. 이때는 **LP relaxation으로만 풀고 dual/advice를 사용**하면 된다. advisor가 실제로 \(x_b=0.37\) truck을 보내라고 해도 상관없다. 실제 action은 greedy feasible bundle 하나뿐이다. 이 방식은 “fractional plan을 실제 route로 둔갑시키는” 위험 없이 LP의 빠른 global scarcity signal만 얻는다.

다품목 flow를 직접 만들 수도 있지만 첫 시험으로는 권하지 않는다. item별 commodity \(k\)에 대해 \(f^k_a\)를 만들고 truck arc capacity와

\[
\sum_k \frac{f^k_a}{Q_k} \le x_a
\]

같은 coupling을 넣으면 multi-commodity flow가 되고, BOM 동시충족과 pickup precedence까지 포함하면 network-flow의 깔끔한 integrality 이점이 사라진다. 귀하의 simulator는 plant 입고 후 lot identity가 없어지므로 **plant stock 이후의 lot tracking은 오히려 모델링할 필요가 없다**는 장점이 있지만, upstream transport 이전에는 lot duplication 방지가 여전히 필요하다.

## production coupling, A/B starvation, 운전시간을 어떻게 다룰 것인가

귀하의 결과에서 가장 위험한 실패는 단순한 지각이 아니라 **global capacity capture**다. value-density replenishment는 A를 거의 완전히 구조하면서 B의 open orders를 68→272로 밀었고 B raw material의 truck wait를 세 배로 만들었다. 따라서 flow advisor는 total value만 최소화하면 안 된다. 그렇다고 EDD식 overdue guard를 다시 넣는 것도 금물이다.

가장 싼 anti-starvation 장치는 due-date priority가 아니라 **terminal deficit price**다. 예를 들어 plant \(p\)별 horizon terminal shortage \(B_{p,H}\)에 convex 또는 piecewise-linear penalty를 주어, 어느 plant의 backlog가 특정 band를 넘어가면 다음 단위 truck-time의 marginal value가 급상승하게 만든다. 이것은 “늦은 주문을 무조건 먼저 보내라”가 아니라 **capacity allocation이 한 plant를 장기간 방치하지 못하게 하는 효과**를 낸다. 더 공격적인 방법은 각 assembly plant의 projected service fraction에 soft floor를 두는 것이다. hard floor는 실제 capacity가 부족한 seed에서 infeasibility를 만들 수 있으므로 첫 실험에는 penalty가 낫다.

BOM coupling은 lot별 exact synchronization 대신 assembly batch \(q\)의 “부족 벡터”를 이용해 근사할 수 있다. 현재 재고와 이미 committed inbound를 뺀 후,

\[
g_{q,t}
=
\min_{k\in BOM(q)}
\frac{\text{projected stock}_{k,t}}
     {\text{required}_{q,k}}
\]

또는 그 deficit counterpart를 만들어 **가장 부족한 component가 개선될 때만 reward**를 주면 된다. 이것은 단순 value-density보다 assembly complementarity를 훨씬 잘 반영한다. 귀하의 backlog-value가 성공한 이유와도 정합적이다. 이 식 자체는 본 프로젝트에 대한 제안이지 문헌에서 직접 검증된 결과가 아니다.

EU 운전시간·휴식도 첫 advisor에 exact resource dimension으로 넣지 않는 편이 낫다. 이미 simulator와 greedy generator가 540틱 연속운전, 1,080틱 일일운전, 90틱 휴게, 1,320틱 일일휴식을 exact하게 검사하고 있기 때문이다. F0에서는 “향후 2시간 안에 mandatory rest에 들어가는 truck”의 flow supply를 해당 future location에 고정하거나 availability를 0으로 만드는 정도면 충분하다. advisor가 추천한 bundle은 다시 simulator validator를 통과시키고, timeout·LP infeasible·stale state면 무조건 기존 greedy로 fallback한다. 이 구조에서는 advisor 오류가 곧바로 법규 위반으로 이어지지 않는다.

도크도 같은 원칙이 좋다. 처음부터 time-expanded network에 dock resource를 정수 capacity로 넣지 말고, 기존 로그에서 plant별 `expected dock wait(t)`를 arc travel time 또는 cost에 더한다. 머무름 정책이 empty return을 거의 제거했지만 dock wait를 약 1.7배 늘렸다는 내부 측정 때문에 이 correction은 무시하기 어렵다. shadow mode에서 advisor가 특정 plant의 도크 혼잡을 과도하게 유발한다는 것이 보이면 그때 resource constraint로 승격한다.

## lower bound와 “floor”를 찾는 방법

귀하가 아직 모르는 중요한 양은 **29대에서 가능한 최소 비용의 하한**이다. time-expanded model이 여기도 도움이 되지만, advisor objective 값을 곧바로 “진짜 비용의 lower bound”라고 부르면 안 된다.

표준 min-cost-flow LP는 정수 supply/capacity를 갖는 순수 network formulation에서 integral extreme point를 갖는다는 고전적 성질이 있다. [출처](https://web.stanford.edu/~ashishg/msande111/aut07/notes/supplement.pdf#page=21) [출처](https://web.stanford.edu/~ashishg/cs261/win21/notes/l7_note.pdf#page=2) 그러나 귀하의 실제 문제가 multi-item BOM, pickup–delivery, driver-rest state, docks, lot alternatives를 가지므로 그 결과를 직접 적용할 수 없다. 더욱이 advisor cost가 backlog-value의 근사나 임의의 terminal penalty를 포함하면, 그 objective는 실제 simulation ledger와 다른 함수다.

**유효한 oracle relaxation lower bound**가 되려면 두 조건이 동시에 필요하다. 첫째, relaxation의 feasible set은 실제 feasible policy set의 **superset**이어야 한다. 예를 들어 truck을 fractional하게 허용하거나 dock congestion을 제거하고 driver rest를 완화하는 것은 이 조건에 맞을 수 있다. 둘째, relaxation objective가 모든 실제 policy에 대해 **실제 accrued cost 이하**여야 한다. 실제 line-stoppage/tardiness를 정확히 계산하지 못하면서 임의의 shortage proxy를 쓰면 이 조건을 보장하지 못한다. 따라서 F0/F1 advisor objective는 **ranking signal**이지 lower bound가 아니다.

29-truck floor를 따로 추정하고 싶다면 오히려 “더 낙관적인 물리”를 명시적으로 만들어야 한다. 예를 들어 fractional trucks, zero dock wait, instantaneous bundling, 완벽한 future release knowledge, driver-rest relaxation을 허용하되 **실제 생산 batch/BOM과 accrued ledger는 그대로 계산**하는 offline clairvoyant relaxation을 만들 수 있다. 그 값은 조건을 제대로 지키면 실제 최적비용의 하한 후보가 된다. 이 relaxation과 현재 baseline 간 gap이 매우 크면 policy research 가치가 남아 있고, gap이 작으면 29대 capacity 자체가 거의 지배적이라는 신호다. 사용자가 이미 본 “+15 trucks 또는 +1 day stock이 어떤 규칙보다 큰 효과”와 함께 보면 특히 유용하다.

또 하나의 중요한 진단은 44-truck 결과다. 2 seeds뿐이라 통계적으로 강한 결론은 아니지만, backlog-value의 상대 이득이 44대에서 더 커졌다는 관찰은 “더 좋은 policy와 더 많은 fleet가 대체재”라는 단순 모델을 반박하는 방향이다. 따라서 flow advisor도 29대에서만 평가하면 안 된다. 15-seed 주판정은 29대로 유지하되, 44대에서는 적어도 탐색적 2–5 seeds를 병행하여 **flow shadow price가 fleet slack에 따라 어떻게 달라지는지**를 보는 것이 가치 있다.

## 권장 실행 순서와 판정 계약

첫 실험은 optimizer 교체가 아니라 **정보가치 검증**이어야 한다. 15개 paired seeds에서 현재 baseline을 그대로 실행하면서 1시간 bucket, 12시간 horizon의 F0 flow advisor를 shadow mode로 매 30–60분 또는 주요 dispatch event batch마다 풀고, 각 free-truck decision에서 greedy top bundle과 advisor-preferred bundle을 모두 기록한다. flow solve에는 예컨대 0.5초 hard timeout을 두고, timeout이면 신호 없음으로 처리한다. OR-Tools에는 전용 min-cost-flow solver가 있고 network-flow 구조에서는 일반 MIP/CP-SAT보다 유리할 수 있다고 공식 문서도 명시한다. [출처](https://developers.google.com/optimization/flow/mincostflow?hl=en) [출처](https://developers.google.com/optimization/mip)

그 다음에는 `alpha`를 아주 작게 열어 **advisor가 greedy의 상위 2–3 후보 안에서만 tie-break**하도록 한다. due-date tie-break가 15/15로 실패했기 때문에 “tie-break는 harmless하다”는 가정조차 두면 안 되며, 이 단계도 별도 paired test로 판정해야 한다. 성공하면 후보 집합 전체에 bonus를 허용하고, 그 뒤에만 F1 bundle-arc LP로 간다.

판정 지표는 기존 계약을 유지하되 accrued ledger를 주목적으로 해야 한다. 현재 ledger만 좋아지고 terminal open orders가 늘면 이번 시스템에서는 착시일 가능성이 높다. 동시에 `current cost`, `accrued cost`, `blocked orders`, OTIF, A/B별 open orders, raw-material-to-trip wait, 신규 법규 위반, runtime을 모두 저장해야 한다. 특히 **A/B imbalance**는 사전등록된 guardrail로 넣는 것을 권한다. 예를 들어 “어느 assembly plant도 baseline 대비 terminal open orders +20% 초과 불가”를 hard acceptance criterion으로 둘 수 있다. 이 수치 자체는 제안이며 기존 실측에서 나온 것이 아니다.

backlog-value와의 비교도 “누가 최종적으로 더 낮은 cost인가”만 보면 안 된다. flow advisor의 성공 기준은 **backlog-value의 23% 평균 개선 중 절반 정도를 1–2분대 runtime으로 회수하는가**여야 한다. backlog-value가 4–51분 걸리는 상황에서 advisor가 baseline 대비 8–10%만 낮추더라도 계산시간이 거의 baseline 수준이면 실시간 의사결정 엔진으로 더 가치 있을 수 있다. 반대로 flow advisor가 10% 개선해도 A/B starvation이나 blocked orders를 늘리면 kill해야 한다.

ALNS는 그 뒤에 다시 살릴 수 있다. 그때는 31-term objective를 더 손대지 말고 **generation과 evaluation을 완전히 분리**해야 한다. destroy 후에도 각 truck의 현재 위치, committed cargo, driver clock을 immutable prefix로 두고, insertion마다 simulator의 feasibility predicate를 호출한다. hard feasible insertion이 없으면 해당 request를 “unassigned with penalty” 상태로 남긴다. soft time window만 repair 가능 대상으로 두고, cargo delivery·driver law·pickup precedence는 softening하지 않는다. 이 방식은 feasibility-first insertion 문헌의 철학과 맞고, “infeasible candidate를 완성한 후 평가”하는 현재 구조를 뒤집는다. [출처](https://www.sciencedirect.com/science/article/pii/S0377221705004698) [출처](https://pubsonline.informs.org/doi/10.1287/trsc.1030.0046)

핵심적으로, **첫 번째로 시도할 것은 “더 똑똑한 경로검색”이 아니라 “경로를 만들지 않는 전역 예측기”**다. 귀하의 데이터는 이미 local greedy보다 lookahead가 중요함을 15/15 seeds에서 보여주고 있다. 따라서 가장 값싼 다음 질문은 “정확한 lookahead가 필요한가, 아니면 미래 truck-capacity의 shadow price만 알면 충분한가?”이다. time-expanded flow advisor가 바로 그 질문을 최소 비용으로 검증한다.

## 출처와 검증 수준

아래는 본 보고서에서 “출판된 사실”로 사용한 핵심 1차 자료 및 공식 자료다. 귀하의 프로젝트 수치와 모든 numeric prediction은 이 문헌의 결과가 아니라 별도로 구분한 내부 관찰 또는 제안이다.

| 자료 | 무엇을 근거로 사용했는가 | URL |
|---|---|---|
| Chen & Xu, *Dynamic Column Generation for Dynamic Vehicle Routing with Time Windows*, Transportation Science (2006) | hard-TW dynamic VRP에서 decision epoch별 column 재사용과 set-partitioning 기반 real-time 접근, insertion과 비교 | https://doi.org/10.1287/trsc.1050.0133 [출처](https://pubsonline.informs.org/doi/10.1287/trsc.1050.0133) |
| Yang, Jaillet & Mahmassani, *Real-Time Multivehicle Truckload Pickup and Delivery Problems* (2004) | rolling-horizon 재최적화가 truckload pickup–delivery 실시간 dispatch에 적용 가능함 | https://doi.org/10.1287/trsc.1030.0068 [출처](https://pubsonline.informs.org/doi/10.1287/trsc.1030.0068) |
| Rossi, Zhang, Hindy & Pavone, *Data-Driven Model Predictive Control of Autonomous Mobility-on-Demand Systems* | time-expanded aggregate network + MPC, 7,175 solves 평균 15.1초/최대 61초, commodity hardware | https://cs.stanford.edu/people/jure/pubs/driving-icra18.pdf [출처](https://cs.stanford.edu/people/jure/pubs/driving-icra18.pdf#page=6) [출처](https://cs.stanford.edu/people/jure/pubs/driving-icra18.pdf) |
| Lu & Dessouky, *A new insertion-based construction heuristic for the PDPTW* (2006) | feasible insertion과 time-window slack 보존, insertion의 실시간 실무 사용 근거 | https://doi.org/10.1016/j.ejor.2005.05.012 [출처](https://www.sciencedirect.com/science/article/pii/S0377221705004698) |
| Campbell & Savelsbergh, *Efficient Insertion Heuristics for Vehicle Routing and Scheduling Problems* (2004) | time windows·shift limit·variable quantities를 포함한 빠른 insertion 구현 | https://doi.org/10.1287/trsc.1030.0046 [출처](https://pubsonline.informs.org/doi/10.1287/trsc.1030.0046) |
| Diana & Dessouky, *A new regret insertion heuristic for large-scale dial-a-ride* | 500/1,000-request 규모의 feasibility-constrained insertion 실험 | https://doi.org/10.1016/S0191-2615(03)00091-2 [출처](https://www.sciencedirect.com/science/article/pii/S0191261503000912) |
| Meisel et al., *Branch-and-Price Approaches for Real-Time Vehicle Routing with Picking, Loading, and Soft Time Windows* | rich soft-TW routing의 branch-and-price는 실시간 지향이지만 50 customers에 수분 수준이라는 현실적 계산비용 | https://doi.org/10.1287/ijoc.2021.1151 [출처](https://pubsonline.informs.org/doi/abs/10.1287/ijoc.2021.1151?journalCode=ijoc) [출처](https://www.wi.uni-muenster.de/research/publications/171174) |
| Hà et al., *A new constraint programming model … VRP with synchronization constraints* | CP Optimizer interval/sequence variables로 time windows·synchronization·routing 표현 | https://doi.org/10.1016/j.cor.2020.105085 [출처](https://eprints.uet.vnu.edu.vn/eprints/id/eprint/4061/2/COR-H%C3%A0%20et%20al%202020.pdf#page=4) |
| 2026 Savannah paratransit CP case study | 실제 pickup–delivery, shift, capacity 문제에서 OR-Tools CP가 강력하지만 static 30-minute solve이고 dynamic은 future work임을 확인 | https://drops.dagstuhl.de/storage/00lipics/lipics-vol379-cp2026/html/LIPIcs.CP.2026.31/LIPIcs.CP.2026.31.html [출처](https://drops.dagstuhl.de/storage/00lipics/lipics-vol379-cp2026/html/LIPIcs.CP.2026.31/LIPIcs.CP.2026.31.html) |
| Stanford MS&E network-flow notes | 정수 demand/capacity의 pure min-cost-flow basic feasible solution integrality | https://web.stanford.edu/~ashishg/msande111/aut07/notes/supplement.pdf [출처](https://web.stanford.edu/~ashishg/msande111/aut07/notes/supplement.pdf#page=21) |
| Google OR-Tools Min Cost Flow documentation | 전용 min-cost-flow 모델·solver와 일반 MIP/CP-SAT 대비 network-flow 문제에서의 효율성 | https://developers.google.com/optimization/flow/mincostflow [출처](https://developers.google.com/optimization/flow/mincostflow?hl=en) [출처](https://developers.google.com/optimization/mip) |
