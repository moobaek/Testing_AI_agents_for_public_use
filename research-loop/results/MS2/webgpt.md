방식: 심층 리서치(6.2 Extra High)
질문 id: MS2

# 고정 29대 멀티플랜트 인바운드 시스템의 “비용 바닥”을 추정하는 방법

## 결론 요약

이 문제에서 가장 중요한 구분은 **“좋은 디스패처가 아직 못 찾은 비용”과 “29대라는 물리적 용량 때문에 누구도 없앨 수 없는 비용”은 같은 것이 아니라는 점**이다. 그리고 단일 lower bound 하나만으로 둘을 점식별할 수도 없다. 최소비용을 \(C^*_{29}\), 현재 정책 비용을 \(C^\pi_{29}\), 가장 좋은 실행 가능한 정책 비용을 \(U_{29}\), 인증된 lower bound를 \(L_{29}\)라 두면

\[
L_{29}\le C^*_{29}\le U_{29}\le C^\pi_{29}.
\]

따라서 현재 정책의 **policy gap**은 하나의 숫자가 아니라

\[
C^\pi_{29}-C^*_{29}
\in
[C^\pi_{29}-U_{29},\; C^\pi_{29}-L_{29}]
\]

라는 구간으로 보는 것이 맞다. “capacity shortage”도 마찬가지다. 같은 수요·생산계획에서 운송 용량이 사실상 무제한인 기준 문제의 최적비용을 \(C^*_{\infty}\)라 하고 그 하·상한을 \(L_\infty,U_\infty\)라 하면,

\[
C^*_{29}-C^*_\infty
\in
[\max(0,L_{29}-U_\infty),\; U_{29}-L_\infty].
\]

즉 **하한선 하나는 policy gap과 capacity shortage를 분리해 주지 않는다. 서로 중첩된 relaxation과 feasible upper bound가 함께 있어야 한다.** 이는 라우팅·재고·생산이 결합된 문제에서 특히 중요하다. 생산·재고·라우팅을 함께 다룬 정확해법 문헌도 lower/upper bound를 동시에 보고하며, 최근 inventory-routing with time windows 연구에서도 492개 인스턴스 중 211개만 제한시간 내 최적성이 증명되었고, 396개 대형 인스턴스의 평균 최종 optimality gap은 4.07%였다. 즉 훨씬 단순한 벤치마크조차 “바닥” 계산 자체가 쉽지 않다. [S01](https://onlinelibrary.wiley.com/doi/full/10.1111/itor.70235) [S02](https://pubsonline.informs.org/doi/10.1287/trsc.2015.0635)

이 보드에서는 **accrued ledger를 바닥 계산의 주 목적함수로 삼는 것이 훨씬 안전하다.** current ledger는 horizon 끝까지 주문을 일부러 열어 두면 tardiness가 과소계상되는 구조가 있으므로, relaxed optimizer가 실제 운영보다 “늦은 주문을 닫지 않는 것”을 악용할 수 있다. 반면 accrued ledger는 horizon까지 누적된 lateness를 terminal cost에 남기므로 finite-horizon relaxation의 단조성이 훨씬 낫다. 이것은 문헌에서 직접 나온 사실이라기보다, 사용자가 설명한 두 ledger 정의에서 바로 따라오는 모델링 결론이다.

제가 추천하는 것은 **하나의 거대한 exact model을 만드는 것이 아니라, 강도가 증가하는 floor ladder를 만드는 것**이다.

\[
L_0
\le L_{\rm fluid}
\le L_{\rm workload}
\le L_{\rm space-time}
\le L_{\rm clairvoyant-dual}
\le C^*_{29}.
\]

첫날 목표는 이 사다리의 앞 세 칸을 만드는 것이다. 특히 **“30–60분짜리 coarse time-expanded LP + 운송을 순간이동시키는 no-scarcity relaxation”**이면 현재 데이터만으로도 꽤 유용한 policy-vs-capacity 진단을 만들 수 있다. 뒤에서 구체적인 하루짜리 프로토콜을 제안한다.

## 어떤 하한이 실제로 “인증된 floor”인가

### 유체·LP relaxation

가장 싸고 구현하기 쉬운 바닥은 discrete trucks와 discrete batches를 **분할 가능한 유체**로 바꾸는 것이다. 트럭 29대를 “29개의 개별 차량”이 아니라 시간당 사용 가능한 총 truck-work로 보고, lot·batch·order도 연속량으로 허용한다. 이런 fluid relaxation은 생산·재고·운송 네트워크에서 원래 문제의 제약을 제거하므로, 비용 최소화 문제에서는 원문제보다 낮은 목적값을 주는 정당한 lower bound가 된다. 유체모형은 stochastic processing network와 job-shop scheduling에서 오랫동안 정책 설계와 asymptotic bound의 기반으로 사용되어 왔다. [S03](https://meyn.ece.ufl.edu/wp-content/uploads/sites/77/archive/spm_files/Papers_pdf/Workload.pdf#page=3) [S04](https://www.mit.edu/~dbertsim/papers/Stochastic%20Networks/From%20fluid%20relaxations%20to%20practical%20algorithms%20for%20job%20shop%20scheduling-%20the%20holding%20cost%20objective.pdf#page=10)

EU-LEIPZIG에 맞춘 가장 단순한 버전은 bucket \(k\), plant/item \(p,i\), arc \(a\)에 대해 배송량 \(x_{aik}\), 재고 \(I_{pik}\), 생산량 \(q_{ok}\), truck-equivalent dispatch \(y_{ak}\)를 두고

\[
x_{aik}\le Q_a y_{ak}
\]

와

\[
\sum_a \tau_a y_{ak}\le 29\Delta
\]

를 둔다. 여기서 \(\Delta\)는 bucket 길이이고 \(\tau_a\)는 왕복 또는 해당 이동의 optimistic truck-work다. BOM은

\[
I_{pi,k+1}
=
I_{pik}
+\text{arrivals}_{pik}
-\sum_o b_{oi}q_{ok}
\]

로 연결한다. 생산라인 용량 역시 \(\sum_o p_o q_{ok}\le\Delta\)처럼 연속 relaxation으로 둔다.

이 모델은 실제 트럭의 위치, route continuity, driver rest, dock competition, integer batch를 무시하므로 매우 낙관적이다. 그러나 바로 그 때문에 **계산이 싸고 바닥으로서는 안전하다.** 특히 “29대의 총 work가 수요를 감당할 수 있는가?”를 라우팅 알고리즘과 독립적으로 볼 수 있다.

문헌에서 fluid relaxation 자체의 gap을 이 보드와 직접 비교할 만한 pickup-production-coupled 사례는 찾지 못했다. 따라서 “fluid bound는 보통 몇 % 타이트하다”고 말하는 것은 근거가 없다. 오히려 이 보드에서는 A/B 간 spatial imbalance가 핵심으로 보이므로, truck-work만 보는 fluid model은 상당히 느슨할 가능성이 높다.

### 시간확장 네트워크 flow relaxation

다음 단계는 truck-work 총량만 두는 대신, **트럭 자체를 공간–시간 네트워크의 flow로 만든다.**

노드가 \((location,k)\), arc가 “여기서 기다림”, “supplier→plant 이동”, “plant→supplier 이동”이고,

\[
n_{v,k+1}
=
n_{v,k}
+\sum_{a\to v}f_{ak}
-\sum_{a:v\to}f_{ak}
\]

를 둔다. 총 truck flow는 항상 29다. \(f_{ak}\)를 정수가 아니라 연속값으로 두면 한 트럭을 0.37대와 0.63대로 쪼갤 수 있으므로 여전히 relaxation이다.

시간확장·state-space-time 네트워크는 pickup-and-delivery with time windows에서 차량 상태와 시간의 결합을 표현하는 표준적인 exact/relaxation 구조이며, Lagrangian decomposition을 통해 multi-vehicle 문제를 single-vehicle subproblem으로 나누는 연구도 있다. [S05](https://www.sciencedirect.com/science/article/pii/S0191261516301497)

이 방식이 Leipzig에서 특히 중요한 이유는 이미 관측된 A/B 현상 때문이다. value-density rule은 총 조립 stoppage는 낮췄지만 A를 구하고 B의 raw-material truck wait를 세 배로 늘렸다. 이것은 **총 truck-hours 부족만이 아니라 “트럭이 필요한 장소에 없는 spatial imbalance”가 비용의 큰 부분일 가능성**을 시사한다. Aggregate fluid bound와 space-time flow bound의 차이,

\[
L_{\rm space-time}-L_{\rm workload},
\]

는 실제 capacity shortage 자체는 아니지만 **“공간적 차량 보존을 추가했을 때 unavoidable cost가 얼마나 올라가는지”를 보여 주는 매우 유용한 진단값**이다.

비슷한 network-flow relaxation의 강도에 관한 오래된 강한 결과가 있다. Fisher, Tang, Zheng의 bulk pickup-and-delivery 연구는 empty-vehicle flow의 필요조건을 network-flow relaxation으로 만들었고, 430개가 넘는 테스트 문제에서 resulting heuristic solution이 실제/현실기반 랜덤 문제에서 최적값의 1% 이내였다고 보고했다. 다만 이는 truckload pickup-and-delivery 문제이며 생산 coupling, inventory, terminal backlog가 없으므로 Leipzig에 1%를 전이하면 안 된다. [S06](https://pubsonline.informs.org/doi/10.1287/trsc.29.1.45) [S07](https://ideas.repec.org/a/inm/ortrsc/v29y1995i1p45-55.html)

더 최근 inventory-routing with time windows의 branch-price-and-cut 연구에서는 396개 대형 인스턴스에서 2시간 후 평균 최종 gap 4.07%가 보고되었다. 이 역시 single-supplier/single-product IRP이고 Leipzig보다 구조가 단순하다. “시간확장/flow bound가 Leipzig에서도 4%”라는 뜻은 전혀 아니다. [S01](https://onlinelibrary.wiley.com/doi/full/10.1111/itor.70235)

### 클레어보이언트 oracle과 information-relaxation duality

완벽한 미래정보를 허용하면 정책 집합이 커지므로, 한 sample path \(\omega\)에 대해

\[
C^{PI,*}(\omega)\le C^{NA,*}(\omega).
\]

따라서 **각 seed의 모든 외생적 미래를 미리 알고 최적으로 푼 perfect-information optimum**은 nonanticipative optimum의 lower bound다. Brown, Smith, Sun은 이러한 nonanticipativity relaxation을 일반화해, 미래정보를 허용하되 이를 이용하는 행동에 dual-feasible penalty를 부과하면 훨씬 타이트한 bound를 얻을 수 있고, 적절한 penalty 아래 strong duality가 성립함을 보였다. [S08](https://people.duke.edu/~psun/bio/785.pdf#page=4) [S09](https://people.duke.edu/~psun/bio/opre.1090.0796v1.pdf#page=1) [S10](https://pubsonline.informs.org/doi/10.1287/opre.1090.0796)

중요한 함정이 하나 있다.

**“미래를 알고 만든 feasible route”는 lower bound가 아니다.**

그것은 perfect-information optimum에 대한 **upper bound**일 뿐이다.

\[
C^{PI,*}\le C^{PI,\text{heuristic}}.
\]

그 heuristic cost가 \(C^{NA,*}\)보다 작다는 보장은 없다. 따라서 clairvoyant ALNS나 backlog-lookahead를 그냥 돌려 얻은 숫자를 floor라고 부르면 안 된다. floor로 쓰려면 적어도 MILP/LP solver가 반환한 **dual bound** 또는 relaxation optimum이 필요하다.

마찬가지로 “현재 dispatcher를 그대로 두고 truck만 teleport시킨 replay”도 인증된 floor가 아니다. 같은 나쁜 dispatcher가 teleport 환경에서도 잘못 선택할 수 있기 때문이다. 반면 **teleport가 허용된 문제 자체를 최적화**하면 원문제의 feasible set을 넓힌 것이므로 lower bound가 된다.

Brown–Smith–Sun의 inventory 예에서는 perfect-information relaxation에 approximate value-function penalty를 붙였을 때 “tight bounds”를 얻었으며, 이미 heuristic value function을 계산한 뒤 dual bound를 더 계산하는 추가시간은 1,000 simulation trials 기준 0.2–3.7초 수준이었다. 이는 문제 구조가 Leipzig와 전혀 다르므로 gap 수치를 전이할 수 없지만, “이미 lookahead value estimate가 있으면 information penalty가 싸질 수 있다”는 점은 매우 관련 있다. [S11](https://people.duke.edu/~psun/bio/785.pdf#page=11) [S10](https://pubsonline.informs.org/doi/10.1287/opre.1090.0796)

여기서 Leipzig에는 특별한 기회가 있다. 이미 23% accrued-cost 개선을 낸 **backlog-value lookahead**가 존재한다. 이를 dispatch score로만 쓰지 말고 approximate value function \(\hat V(s)\)로 해석해, martingale-difference 형태의 information-relaxation penalty를 만드는 것이 가능하다. 이것은 상당히 비정통적이지만, 현재 프로젝트에서는 오히려 자연스럽다. “느리지만 좋은 정책”이 **정책 자체보다 lower-bound penalty generator로 더 가치가 있을 가능성**이 있다.

### Lagrangian lower bound

Lagrangian relaxation은 생산–재고–라우팅 coupling constraint를 가격으로 바꾸고 subproblem으로 나눈다. 예를 들어 plant/item별 material balance를 multiplier \(\lambda_{pit}\)로 풀어

\[
\min_x
\{C_{\rm transport}(x)+\lambda^\top A x\}
+
\min_q
\{C_{\rm prod/inv}(q)-\lambda^\top Bq\}
\]

로 나누면, 각 multiplier에서 얻는 Lagrangian value는 minimization 문제의 lower bound이고 multiplier를 최적화할수록 강화된다.

Production-inventory-routing 문제에 대한 연구에서는 단순 LP relaxation보다 coupling 구조를 보존한 Lagrangian decomposition이 더 좋은 bound를 낼 수 있으며, multiplier 최적화 자체가 어려운 부분이라고 보고되었다. 해당 연구의 테스트는 10·20 customers, 5·10·15 periods로 총 18개 인스턴스였다. [S12](https://www.academia.edu/175382962/Lagrangian_Relaxation_Bounds_for_a_Production_Inventory_Routing_Problem) [S13](https://www.academia.edu/116061243/Lagrangian_Relaxation_Bounds_for_a_Production_Inventory_Routing_Problem) [S14](https://www.academia.edu/75790469/Lagrangian_Relaxation_Bounds_for_a_Production_Inventory_Routing_Problem)

Routing 쪽에서도 Lagrangian relaxation과 decision diagrams를 결합한 multicommodity pickup-and-delivery TSP 연구가 33개의 기존 open instance를 새로 닫았고, 그중 27개는 가장 강한 variant가 해결했다. 이는 Lagrangian relaxation이 단순 “dual trick”보다 route combinatorics를 상당히 보존할 수 있음을 보여 준다. [S15](https://pubsonline.informs.org/doi/10.1287/ijoc.2018.0881)

Leipzig에서는 가장 자연스러운 분해가 **A와 B를 따로 푸는 것**이 아니라 **트럭 자원을 공통 가격으로 두고 생산/재고와 운송을 분리하는 것**이다. A/B를 독립 최적화하면 지금 관찰한 starvation externality를 없애 버려 bound는 지나치게 느슨해질 수 있다. 반대로 common truck-work multiplier는 “A의 한 unit replenishment가 B의 truck-time을 얼마나 빼앗는지”를 shadow price로 드러낸다.

## capacity shortage를 어떻게 분해할 것인가

실무적으로 가장 유용한 것은 다음과 같은 **constraint ladder**다.

\[
\begin{aligned}
L_0 &: \text{생산/BOM/초기재고만, 운송 무제한}\\
L_1 &: +29대의 aggregate truck-work}\\
L_2 &: +truck location conservation}\\
L_3 &: +travel time / dock capacity의 relaxed version}\\
L_4 &: +driver-hours/rest의 relaxed 또는 exact constraints}\\
L_5 &: \text{clairvoyant MILP/column-generation dual bound}.
\end{aligned}
\]

각 모델은 앞 모델보다 constraint가 많으므로 제대로 구현되면

\[
L_0\le L_1\le L_2\le L_3\le L_4\le L_5\le C^*_{29}
\]

이어야 한다.

여기서 각 increment를 “진짜 비용 attribution”으로 부르면 안 된다. 예를 들어 \(L_2-L_1\)은 **space imbalance를 추가했을 때 relaxation floor가 증가한 양**이지 실제 최적정책 비용에서 공간 imbalance가 차지하는 Shapley contribution은 아니다. 그래도 capacity diagnosis에는 매우 유용하다.

특히 이미 29→44 trucks 또는 하루치 opening stock이 어떤 dispatch rule보다 더 큰 개선을 준다는 내부 결과는, 지금의 병목이 “순수 ranking policy”만의 문제는 아니라는 강한 실험적 신호다. 그러나 29→40에서 측정한 truck-tick당 2.16 cost units 같은 finite difference는 **현재 정책·해당 fleet 구간에서의 empirical marginal value**일 뿐, 최적문제의 Lagrange multiplier라고 해석해서는 안 된다.

보다 안전한 분해는 다음 세 숫자를 같이 보고하는 것이다.

\[
\text{avoidable-under-29}
=
C^\pi_{29}-C^*_{29},
\]

\[
\text{scarcity penalty}
=
C^*_{29}-C^*_{\rm no\ scarcity},
\]

\[
\text{unavoidable/reference cost}
=
C^*_{\rm no\ scarcity}.
\]

그리고 실제 보고에서는 각각을 interval로 제시한다.

예를 들어 가상의 숫자로

\[
C^\pi_{29}=100,\quad
L_{29}=68,\quad U_{29}=80,\quad
L_\infty=45,\quad U_\infty=49
\]

라면

\[
\text{policy gap}\in[20,32],
\]

\[
\text{capacity shortage}\in[19,35].
\]

“정책 문제 25, capacity 문제 30”처럼 point estimate를 만드는 것보다 훨씬 정직하고 의사결정에도 유용하다.

또 fixed truck cost를 주의해야 한다. 29대 문제와 44대 문제의 total cost를 바로 비교하면 추가 차량의 depreciation/wage 같은 fixed cost와 물류 성능개선이 섞인다. **capacity shortage를 측정할 때는 fleet ownership cost를 공통 상수로 고정하거나, variable operational objective와 fixed fleet cost를 따로 보고해야 한다.**

## 하루 안에 만들 수 있는 “이상하지만 쓸모 있는” floor

가장 추천하는 것은 **30–60분 bucket의 optimistic time-expanded flow model**이다. 이것은 실제 optimizer의 축소판이 아니라, 의도적으로 “너무 좋은 물리세계”를 만든다.

원칙은 하나다.

**coarsening 때문에 원래 feasible solution이 탈락하면 안 된다.**

따라서 lower-bound model에서는 모든 rounding을 낙관적으로 한다.

Release tick은 bucket 시작으로 **내리고**, due tick은 bucket 끝으로 **올리고**, travel/processing time은 **내림**, truck/dock capacity는 필요하면 **올림**, lot/batch/truck integrality는 제거한다. 이렇게 해야 feasible set이 확장된다. 반대로 release를 늦추거나 travel time을 올리면 그것은 lower-bound relaxation이 아니라 원문제보다 더 어려운 문제일 수 있다.

최소 입력은 demand plan, release/due tick, BOM, processing time, initial plant/item inventory, supplier availability, OD travel times, truck payload, 29대 fleet size, nonnegative cost coefficients뿐이다. 기존 event log는 모델 입력보다 **검증**이 더 중요하다.

accrued tardiness는 order \(o\)의 cumulative completion \(z_{ok}\in[0,1]\)를 두고

\[
c_o^{late}
\sum_{k:d_k>d_o}
\Delta_k(1-z_{ok})
\]

처럼 연속 relaxation할 수 있다. 실제 주문은 완전히 끝날 때까지 1의 lateness를 지불하지만 LP는 30% 완료 시 0.7만 청구하므로 원래보다 낙관적이고 따라서 lower bound에 안전하다.

line-stoppage cost는 처음부터 억지로 넣지 않는 편이 낫다. 실제 stoppage 정의가 “line free, demand exists, batch를 시작하려는데 한 component라도 없음”이라면 fractional production LP에서 그 indicator를 그대로 표현하기 어렵다. **stoppage 항을 0으로 놓는 것은 느슨하지만 확실히 valid한 lower bound**다. 이후 별도의 production-only relaxation에서 minimum possible stoppage를 계산하고 합할 수 있다. 모든 cost component가 nonnegative라면

\[
\min_x A(x)+\min_x B(x)
\le
\min_x[A(x)+B(x)]
\]

이므로 서로 다른 relaxation에서 구한 component-wise minima의 합도 여전히 lower bound다.

반드시 해야 할 sanity check가 하나 있다. 실제 baseline trajectory를 coarse model 변수로 aggregate하여 넣었을 때 **항상 feasible**해야 한다. baseline이 들어가지 않는다면 rounding 또는 material balance가 relaxation이 아니라 restriction이 된 것이다.

solver 결과에서는 primal incumbent가 아니라 **dual bound**를 floor로 기록한다. MILP를 제한시간 10분만 돌려도 solver의 best bound는 인증된 lower bound지만 incumbent는 그렇지 않다.

의사코드는 매우 단순하다.

```text
for each seed:
    read exogenous demand/releases/travel primitives
    construct optimistic buckets
    build BOM + inventory + fractional production network

    solve L0: teleport / unlimited transport
    solve L1: add 29-truck aggregate-work constraints
    solve L2: add continuous truck location flow
    optionally solve L3: add relaxed docks / legal driving envelope

    assert L0 <= L1 <= L2 <= L3
    embed baseline trajectory and assert feasible
    record solver dual bound, primal incumbent, runtime
```

주의할 점은 **baseline 실행에서 관측된 endogenous event trace를 미래 입력으로 고정하면 안 된다는 것**이다. 다른 정책은 dock queue, truck arrival, stockout, batch start를 바꾸기 때문이다. 같은 seed 비교에 고정할 것은 demand releases, exogenous travel-time shock 등 **외생 primitive**다.

## 우선순위별 moonshot 실험

아래 순위는 “정책 성능 향상”이 아니라 **첫 테스트 비용 대비 얻는 정보·의사결정 가치** 기준이다. 숫자 예측은 문헌 결과가 아니라 이 보드에 대한 명시적 가설이다.

| 순위 | 아이디어 | 한 문장 가설 | 메커니즘과 이 보드에서 유리한 이유 | 가장 싼 첫 테스트 | 숫자 예측 | Kill criterion |
|---|---|---|---|---|---|---|
| 1 | **Teleport 최적화 + aggregate 29-truck LP** | 비용의 큰 부분이 dispatch ranking이 아니라 총 운송 work scarcity라면, teleport→29-truck 제약을 하나 추가하는 순간 floor가 크게 뛸 것이다. | 실제 routing을 제거한 \(L_0\)와 총 truck-work만 넣은 \(L_1\)을 비교한다. 15대 추가나 opening stock이 rule보다 훨씬 강했다는 내부 결과와 직접 연결된다. | 기존 demand/BOM/OD travel-time만으로 continuous LP 두 개. | \(L_1-L_0\)가 baseline accrued cost의 **15–35%**이면 fleet scarcity가 1차 병목이라는 신호. | 차이가 **<5%**이고 baseline의 zero-idle-truck 지표와도 관계가 없으면 aggregate capacity 가설 폐기. |
| 2 | **Space-time continuous truck flow** | A/B starvation은 총 트럭 수보다 “트럭이 틀린 곳에 있음”에서 상당 부분 발생한다. | value-density가 A를 살리고 B를 굶긴 현상을 직접 표현한다. truck conservation만 추가해도 plant별 competition이 생긴다. | 30–60분 bucket, fractional truck flow. | \(L_2-L_1\)가 accrued cost의 **5–15%**. B raw-material wait가 큰 seed에서 더 클 것. | 차이가 **<2%**이고 seed별 B wait와 상관이 거의 없으면 spatial-flow 강화 중단. |
| 3 | **“Same dispatcher teleport”를 certificate가 아닌 diagnostic으로 사용** | baseline dispatcher가 운송시간을 제거해도 비용이 크게 남는다면 ranking/production coupling 자체가 문제다. | 인증된 하한은 아니지만 switch 하나로 policy-vs-physics 방향을 즉시 알 수 있다. | travel time=0 또는 truck instantly available switch; 다른 로직 동일. | accrued cost가 **30% 이상** 떨어지면 physical transport scarcity 강함; **<10%**면 policy/production coupling 우세. | 결과가 seed마다 방향이 뒤집히거나 teleport가 오히려 비용을 올리면 diagnostic 가치 낮음. |
| 4 | **backlog-value를 information-relaxation penalty로 재활용** | 현재 가장 좋은 느린 score는 dispatcher라기보다 \(\hat V(s)\)로서 더 큰 가치가 있다. | Brown–Smith–Sun 방식처럼 미래정보 oracle의 clairvoyance advantage를 penalty로 상쇄한다. 이미 backlog-value가 15/15 seed에서 accrued cost를 낮췄으므로 value-gradient 정보가 들어 있을 가능성이 높다. 정보완화 dual은 적절한 penalty로 perfect-information bound를 tighten할 수 있다. [S10](https://pubsonline.informs.org/doi/10.1287/opre.1090.0796) [S16](https://optimization-online.org/2013/10/4081/) | 3–5 seeds에서 coarse perfect-info LP에 one-step martingale penalty 추가. | raw perfect-info floor와 feasible best 사이 gap의 **10–25%**를 추가로 닫음. | floor tightening이 **<2%**이거나 계산시간이 coarse LP의 **5배 초과**면 중단. |
| 5 | **Lagrangian “truck price market”** | A와 B가 한 공유 truck shadow price를 통해 경쟁하게 하면 지금의 A-rescue/B-starvation 외부효과가 lower bound에 드러난다. | production/inventory와 routing을 분해하되 truck capacity coupling을 multiplier로 유지한다. PIR 문헌에서 이런 분해는 일반 LP보다 강한 bound를 낼 수 있다. [S13](https://www.academia.edu/116061243/Lagrangian_Relaxation_Bounds_for_a_Production_Inventory_Routing_Problem) [S14](https://www.academia.edu/75790469/Lagrangian_Relaxation_Bounds_for_a_Production_Inventory_Routing_Problem) | \(L_1\) LP의 dual multiplier를 로그로 읽는 것부터 시작. 이후 subgradient 20–50회. | peak bucket의 truck shadow price가 median의 **3배 이상**, B starvation seed에서 더 높을 것. | multiplier가 거의 0이거나 50 iteration 후 bound 개선 **<1%**면 full LR 구현 중단. |
| 6 | **클레어보이언트 coarse MILP의 solver dual bound** | stochastic information value는 있을 수 있지만, 이 보드의 큰 gap은 정보 부족보다 routing/production scarcity일 가능성이 높다. | 모든 exogenous future를 seed별로 공개하고 integer truck/batch 일부를 복원한다. 완전히 최적화하지 않아도 solver lower bound는 certificate다. | 1시간 time limit, 3 seeds, 30–60분 buckets. | coarse LP 대비 dual bound가 **5–15% 상승**, feasible best와의 residual gap이 눈에 띄게 줄 것. | 1시간 후 LP bound 대비 **<2%** 개선이거나 root gap이 **>50%**이면 exactification 우선순위 낮춤. |

첫 세 개는 하루 안에 가능하고, 첫 두 개만으로도 경영적으로 매우 강한 결론을 낼 수 있다.

예를 들어

\[
L_0=40,\quad L_1=66,\quad L_2=74,\quad U_{29}=82,\quad C^\pi=100
\]

이 나오면 해석은 매우 명확하다. 이상적인 순간이동 세계에서도 40은 남고, **29대 aggregate work 때문에 최소 26이 추가되며**, 차량 공간보존 때문에 최소 8이 더 붙는다. 현재 실행가능 최선 82와 \(L_2=74\) 사이가 8뿐이면 디스패처 연구에 남은 upside는 생각보다 작다. 반대로 \(L_2=45\), \(U_{29}=82\)라면 fleet를 더 사기 전에 정책/route optimization에 훨씬 큰 upside가 남아 있다는 뜻이다.

## 문헌이 알려 주는 tightness와 이 프로젝트에서의 판단

비교 가능한 문헌은 다음 정도가 가장 유용하다.

Fisher–Tang–Zheng의 bulk pickup-and-delivery network-flow relaxation은 430개 이상의 문제를 다뤘고, real/realistic-random 문제에서 resulting solutions가 optimal의 1% 이내라고 보고했다. 이것은 **network-flow relaxations가 차량 위치 균형을 잘 잡으면 놀랄 만큼 강할 수 있다는 증거**지만, 생산·재고·multi-stage BOM이 없는 truckload 문제라는 차이가 크다. DOI는 `https://doi.org/10.1287/trsc.29.1.45`이다. [S07](https://ideas.repec.org/a/inm/ortrsc/v29y1995i1p45-55.html)

Ropke–Cordeau는 pickup-and-delivery with time windows에 대해 set-partitioning LP relaxation과 column generation으로 lower bound를 만들고 branch-cut-and-price를 수행했다. 관련 PDPTW exact literature에서는 최대 8 vehicles, 96 requests 규모까지 최적해가 보고되었지만, Leipzig의 29 trucks와 production coupling은 훨씬 다른 규모다. DOI는 `https://doi.org/10.1287/trsc.1090.0272`이다. [S17](https://pubsonline.informs.org/doi/10.1287/trsc.1090.0272) [S18](https://www.scilit.com/publications/87c13ddfdb35ae1a05a55a6bc4b28b69)

최근 single-supplier, single-product IRPTW branch-price-and-cut 연구는 492개 benchmark 중 211개를 풀고 396개 large instances에서 평균 final gap 4.07%를 보고했다. 이는 “강한 exact routing/inventory bound라도 대형 문제에서 몇 % gap은 흔하다”는 현실적인 기준이다. 하지만 Leipzig의 multi-plant production coupling과 EU driver-law 제약 때문에 직접 비교할 수 없다. [S01](https://onlinelibrary.wiley.com/doi/full/10.1111/itor.70235)

Brown–Smith–Sun의 information relaxation은 이론적으로 dual-feasible penalty 아래 strong duality를 가지며, inventory example에서는 heuristic value approximation을 기반으로 tight bounds를 얻었다. perfect-information relaxation 자체는 미래정보의 가치가 클 때 매우 느슨할 수 있다는 후속 연구도 명시적으로 지적한다. DOI는 `https://doi.org/10.1287/opre.1090.0796`이다. [S09](https://people.duke.edu/~psun/bio/opre.1090.0796v1.pdf#page=1) [S19](https://ideas.repec.org/a/inm/oropre/v67y2019i2p577-597.html)

Dynamic VRP literature에서 perfect-information solution과 online policy의 경험적 차이는 문제에 따라 상당히 다르다. 한 stochastic-demand VRP 연구에서는 전체 평균 perfect-information 비교 gap의 confidence interval이 3.56–4.11%였고, dynamic routing review는 다른 문제에서 2.5–4.1%, 또는 10–26.7%의 “value of information”을 보고한다. 그러나 이 수치는 **offline optimum bound의 tightness가 아니라 특정 알고리즘과 hindsight solution의 경험적 차이**다. Leipzig의 floor에 대입해서는 안 된다. [S20](https://www.sciencedirect.com/science/article/pii/S0377221708003172) [S21](https://www.cirrelt.ca/documentstravail/cirrelt-2011-62.pdf#page=18)

따라서 이 프로젝트에서 현실적인 목표는 “문헌상 3% floor”가 아니다. **여러 독립 relaxation이 서로 수렴하는지 확인하는 것**이다. \(L_{\rm workload}\), \(L_{\rm space-time}\), clairvoyant dual bound가 모두 feasible-best의 5–10% 안으로 모이면 그때부터 “29대에서 이미 거의 바닥”이라고 강하게 말할 수 있다. 반대로 bounds가 서로 20–30%씩 벌어지면 아직 floor 자체를 모른다는 뜻이다.

가장 중요한 결정은 **ALNS를 고치기 전에 floor ladder를 만드는 것**이다. 현재 ALNS 후보가 time window와 undelivered cargo 때문에 feasible조차 되지 않는 상황에서는, route search를 더 복잡하게 하는 것보다 “최적 정책이 있어도 대체 얼마나 나아질 수 있는가”를 먼저 알아내는 편이 연구 가치가 높다. 하루짜리 coarse LP가 \(L_2\)를 baseline의 80–90%까지 끌어올린다면 ALNS에 몇 주를 쓰는 것은 경제성이 낮다. 반대로 40–50%라면 지금의 23% backlog-value 개선 뒤에도 거대한 policy gap이 남아 있다는 뜻이다.

제가 첫날 실제로 만들 바닥은 **accrued ledger 기준의 \(L_0\), \(L_1\), \(L_2\)** 세 개다. \(L_0\)는 teleport/unlimited transport, \(L_1\)은 29대 aggregate truck-work, \(L_2\)는 fractional space-time truck conservation이다. 모든 coarse rounding은 optimistic하게 하고, baseline trajectory가 모델 안에 embed되는지 검증하며, solver의 primal solution이 아니라 dual bound를 저장한다. 이 세 값만 있어도 “정책 연구를 계속할 것인가, capacity를 사거나 opening stock을 늘릴 것인가”라는 지금의 핵심 결정을 상당히 더 정직하게 내릴 수 있다.

---

## 출처 주소

원문 인용에 연결된 모든 출처 주소(동일 주소의 추적 매개변수 utm_source=chatgpt.com은 제외). 본문의 [S01]–[S21]과 대응한다.

- S01: <https://onlinelibrary.wiley.com/doi/full/10.1111/itor.70235>
- S02: <https://pubsonline.informs.org/doi/10.1287/trsc.2015.0635>
- S03: <https://meyn.ece.ufl.edu/wp-content/uploads/sites/77/archive/spm_files/Papers_pdf/Workload.pdf#page=3>
- S04: <https://www.mit.edu/~dbertsim/papers/Stochastic%20Networks/From%20fluid%20relaxations%20to%20practical%20algorithms%20for%20job%20shop%20scheduling-%20the%20holding%20cost%20objective.pdf#page=10>
- S05: <https://www.sciencedirect.com/science/article/pii/S0191261516301497>
- S06: <https://pubsonline.informs.org/doi/10.1287/trsc.29.1.45>
- S07: <https://ideas.repec.org/a/inm/ortrsc/v29y1995i1p45-55.html>
- S08: <https://people.duke.edu/~psun/bio/785.pdf#page=4>
- S09: <https://people.duke.edu/~psun/bio/opre.1090.0796v1.pdf#page=1>
- S10: <https://pubsonline.informs.org/doi/10.1287/opre.1090.0796>
- S11: <https://people.duke.edu/~psun/bio/785.pdf#page=11>
- S12: <https://www.academia.edu/175382962/Lagrangian_Relaxation_Bounds_for_a_Production_Inventory_Routing_Problem>
- S13: <https://www.academia.edu/116061243/Lagrangian_Relaxation_Bounds_for_a_Production_Inventory_Routing_Problem>
- S14: <https://www.academia.edu/75790469/Lagrangian_Relaxation_Bounds_for_a_Production_Inventory_Routing_Problem>
- S15: <https://pubsonline.informs.org/doi/10.1287/ijoc.2018.0881>
- S16: <https://optimization-online.org/2013/10/4081/>
- S17: <https://pubsonline.informs.org/doi/10.1287/trsc.1090.0272>
- S18: <https://www.scilit.com/publications/87c13ddfdb35ae1a05a55a6bc4b28b69>
- S19: <https://ideas.repec.org/a/inm/oropre/v67y2019i2p577-597.html>
- S20: <https://www.sciencedirect.com/science/article/pii/S0377221708003172>
- S21: <https://www.cirrelt.ca/documentstravail/cirrelt-2011-62.pdf#page=18>
