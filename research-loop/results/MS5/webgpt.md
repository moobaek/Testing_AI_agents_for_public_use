방식: 심층 리서치(6.2 Extra High)
질문 ID: MS5

# MS5 구조적 개입 연구: 29대가 본질적으로 부족할 때 무엇을 바꿔야 하는가

## 핵심 결론과 우선순위

이 판에서 가장 중요한 사실은 “더 좋은 우선순위 규칙”보다 **수요·재고·생산 순서·운송 용량이 서로 만나는 구조 자체**가 비용을 지배한다는 점이다. 내부 계측상 15대 증차나 하루치 초기 재고가 최선의 배차 규칙 개선보다 더 큰 효과를 냈고, backlog-value도 29대와 44대에서 모두 유효했다. 따라서 다음 단계의 연구 단위는 “어떤 화물을 먼저 보낼까?”가 아니라 **“어떤 일을 애초에 물류 병목에 도착시키고, 어느 곳에 완충하며, 어떤 생산을 언제 허용할까?”**여야 한다.

문헌과 현재 판의 계측을 같이 놓으면, 제 우선순위는 다음과 같다. 여기서 “예상 효과”는 **TAKT에서 아직 측정되지 않은 사전등록 가설**이며, 기본적으로 *29대 + backlog-value* 대비 accrued cost의 추가 감소폭을 뜻한다. “첫 시험 비용”은 기존 상태·이벤트 구조를 최대한 재사용한다는 가정의 대략적인 엔지니어링 시간이다.

| 순위 | 구조적 개입 | TAKT 사전등록 가설 | 첫 시험 | 예상 추가 감소 | 첫 시험 비용 | 기대 이득/비용 |
|---|---|---|---|---:|---:|---:|
| 1 | **트럭 도착과 생산 순서 동기화** | 물류가 가져다준 “완성 가능한 조립 조합”을 생산이 따라가면, 트럭 부족을 정지로 변환하는 결합을 끊는다 | 조립에서 released order 중 현재 재고로 즉시 시작 가능한 작지를 우선 선택하는 1개 스위치 | **−10~−22%** | 5 h | 약 **3.2 pp/h** |
| 2 | **운송 병목을 보호하는 DBR식 재고 재배치** | 총 재고는 그대로 두고 “트럭시간이 많이 드는 결품” 앞에만 완충재고를 놓으면 증차 효과 일부를 모사한다 | 기존 로그에서 결품 1단위당 회피 가능한 truck-tick·정지 tick을 계산한 뒤 초기재고 재배치 | **−7~−16%** | 4 h | 약 **2.9 pp/h** |
| 3 | **동적·큰 전송 lot + 최대 대기시간** | 너무 잦은 작은 출발을 묶되 B에는 headway 상한을 두면 trip 수를 줄이고 A 편향도 막을 수 있다 | 같은 OD·품목의 인접 출발 병합 로그 분석 → 병합 임계치 1개 스위치 | **−6~−14%** | 4 h | 약 **2.5 pp/h** |
| 4 | **A/B 가상 풀링 + 선택적 lateral transshipment** | A의 잉여를 B의 결핍과 교환할 수 있는 품목이 존재하면 새 조달 없이 B starvation을 완화한다 | 동일/대체 가능 품목에 대해 “반대편 재고>안전수준, 수요측 결핍”일 때만 plant-to-plant 이동 | **−5~−13%** | 5 h | 약 **1.8 pp/h** |
| 5 | **희생적 abandon/overload shedding** | 이미 회복 불가능한 작지를 더 운반하지 않으면 그 truck-time으로 다수의 구제 가능한 작지를 살릴 수 있다 | 미래 서비스비용과 취소 패널티를 분리한 shadow ledger, 실제 삭제 없이 counterfactual tagging | **서비스비용 −8~−20%**, 경제비용은 취소패널티에 의존 | 5 h | 조건부 |
| 6 | **고정 주기 milk-run 또는 70/30 예약-동적 혼합** | 동적 점수의 A 편향을 “B에 강제로 예약된 운송 슬롯”으로 차단한다 | fleet의 70~80%를 corridor/plant 주기 슬롯에 고정하고 나머지만 backlog-value | **−3~−10%** | 7 h | 약 **0.9 pp/h** |
| 7 | **order admission / due-date quoting** | 병목이 받지 못할 수요를 초기에 걸러내면 congestive collapse를 막지만, 동일 offered cohort로 평가하면 효과가 제한된다 | 주문은 삭제하지 않고 admit/reject 태그만 붙여 rejection cost를 sweep | **경제비용 −0~−8%** | 8 h | 낮음·계약 의존 |

가장 비정통적이면서도 이 판과 직접 맞물리는 세 가지는 **생산 순서를 트럭 도착에 종속시키기**, **DBR를 기계가 아니라 트럭 fleet에 적용하기**, **네트워크 혼잡제어처럼 hopeless order를 조기에 drop하기**다. 특히 첫 번째는 문헌의 production-distribution integration과 자동차 JIS가 이미 보여 주는 원리를, 현재 모델의 “모든 구성품이 있어야 batch 시작”이라는 비선형 조건에 직접 걸어 보는 것이다. 자동차 JIS에서는 OEM 생산 주기가 공급·운송의 기준 신호가 되며, 실제 지역 JIS 공급은 생산 순서와 부품 순서를 정밀하게 동기화한다. [1][s1]

## 문헌에서 실제로 확인되는 효과와 실패 조건

**Order admission과 납기 제시.** 생산능력이 고정된 make-to-order 시스템에서 주문수락과 스케줄링을 통합하는 것은 정식 연구 주제이며, 제한된 capacity 때문에 모든 주문을 받는 것이 최적이 아닐 수 있다. Oğuz 등은 수락 주문의 수익에서 tardiness를 차감하는 모델을 다뤘고, Li와 Ventura는 제한된 capacity에서 수락 집합과 schedule을 동시에 최적화한다. [2][s2], [3][s3] Rogers와 Nandi의 discrete-event simulation에서는 accepted order를 pre-shop queue에서 단순히 보류하는 것은 due-date 성과를 개선하지 못했고, 반면 일부 주문을 선택적으로 거절하는 input control은 과부하 상황에서 유효할 수 있었다. [4][s4] 이 분야의 핵심은 “납기를 뒤로 써서 성과를 좋게 보이게 하는 것”이 아니라 **현재 backlog와 capacity를 이용해 어떤 demand를 시스템 안으로 들일지 결정하는 것**이다. 관련 DOI는 `https://doi.org/10.1016/j.ijpe.2010.02.002`, `https://doi.org/10.1016/j.ijpe.2019.107516`, `https://doi.org/10.1080/09537280701582422`이다. [2][s2], [3][s3], [4][s4]

다만 TAKT에서는 **due-date re-quoting만으로는 허용해서는 안 된다**. 원래 due tick을 평가지표에서 바꾸면 지각비용과 정시율을 회계적으로 이동시킬 뿐이다. 따라서 원래 due date 기반 OTIF·accrued ledger는 그대로 두고, quoted date는 고객계약 레이어의 별도 변수로만 써야 한다. 문헌에서도 due-date quotation은 shop congestion을 반영해 더 신뢰할 수 있는 약속을 만드는 문제이지, 기존 약속의 성과를 사후 변경하는 수단으로 정의되지 않는다. [5][s5], [6][s6] 정량적으로는 Kuroda의 시뮬레이션 연구에서 due-date buffer가 여러 shop 조건에서 평균 lead time을 buffer 크기보다 크게 줄였고 tardiness가 대부분의 실험에서 발생하지 않았지만, 이것은 현재 TAKT와 직접 비교 가능한 총비용 절감률은 아니다. [7][s7]

**의도적 주문 포기 또는 rejection.** scheduling-with-rejection 문헌은 “모든 job을 반드시 끝내는 것” 대신 **거절 비용 + 수락 job의 지각비용**을 함께 최소화하는 모델을 오랫동안 다룬다. 실제 계약 환경에서는 maximum allowable tardiness를 넘으면 고객이 취소하거나 보상을 요구한다는 모델도 쓰인다. [8][s8], [9][s9] 그러나 이 문헌은 “무료 취소”를 정당화하지 않는다. rejection 또는 outsourcing에는 반드시 penalty가 붙는다. [10][s10] 따라서 TAKT에서 취소된 작지를 ledger에서 지워 버리면 거의 확실히 잘못된 실험이다. **원 offered demand, 원 due date, 미이행 수량, 취소 기회비용**을 끝까지 보존해야 한다.

여기서 현재 판과 가장 강하게 연결되는 메커니즘은 finding (1)이다. overdue-first가 이미 망가진 주문을 쫓다가 더 나빠졌다면, 반대쪽 정책—즉 **“복구 가능성”이 임계 이하인 주문에는 추가 truck-time을 더 쓰지 않는 overload shedding**—은 매우 자연스럽다. 이것은 EDD의 반대가 아니라 통신망의 packet drop에 가깝다. 문헌은 capacity 제한에서 rejection 자체가 합리적인 결정변수임을 뒷받침하지만, TAKT에서 경제적으로 이기는 취소 penalty 수준은 알려져 있지 않다. [3][s3], [4][s4]

**큰 lot·동적 lot·shipment consolidation.** 운송의 fixed trip cost가 크면 작은 shipment를 모아 truck을 덜 보내는 것은 inventory와 transport를 공동 최적화하는 전형적인 구조적 레버다. Sancak과 Salman은 실제 버스 제조사 데이터를 사용한 inbound dynamic lot-sizing에서 저적재 truck을 다음 period로 미루고 safety stock을 사용하는 정책이 holding과 transportation cost를 모두 줄이며 stockout risk 증가는 작았다고 보고했다. 다만 공개 초록에는 절감률이 제시되지 않는다. [11][s11] 별도의 stochastic consolidation 연구에서는 즉시배송 대비 통합 shipment의 수치실험 절감이 최대 57%였지만, 이는 outbound inventory/dispatch 모델이므로 TAKT로 효과크기를 옮겨 쓰면 안 된다. [12][s12]

더 가까운 자동차 근거는 Baller 등이 570개 supplier, 3,927 SKU의 독일 자동차 공장 inbound 데이터를 사용해 **order quantity, transport pattern, transport mode, milk-run bundling을 공동 최적화**했을 때 기존 도구 대비 총비용이 33.86% 감소했다고 보고한 것이다. 그러나 이 33.86%는 “lot 크기 하나”의 효과가 아니라 여러 레버를 합친 결과이므로 lot-sizing 효과로 인용하면 안 된다. [13][s13] DOI는 `https://doi.org/10.1016/j.tre.2022.102734`이다. 해당 연구는 variable order quantity가 경제적으로 중요하다고 보고하지만, 개별 기여분을 분리하지 않는다. [13][s13]

**재고 풀링과 lateral transshipment.** 이 레버의 문헌 효과크기는 크다. ASML 실제 spare-parts 데이터를 이용한 Kranenburg와 van Houtum의 사례에서 lateral transshipment를 base-stock planning에 반영했을 때 비용 절감이 약 30% 규모였고, 해당 알고리즘은 실제 운용에 도입됐다. [14][s14] Reijnen 등의 multi-location spare-parts 연구에서는 배송시간 제약하에서 transshipment를 고려한 planning이 미고려 대비 비용을 최대 47% 절감했다. [15][s15] 다만 두 결과 모두 spare-parts availability 문제이며 자동차 조립용 반복소비 부품과는 다르다.

자동차에 더 가까운 2024년 prototype-parts 연구는 reactive transshipment와 비교해 **미래 수요를 고려한 proactive transshipment가 모든 실험 instance에서 더 낮은 비용을 냈고, 20-period 실험에서 5.1~19.0%의 운송비 절감**을 보고했다. 핵심은 이미 발생하는 창고 간 운송의 남는 capacity를 이용해 미래에 유리한 장소로 미리 옮기는 것이었다. [16][s16] DOI는 `https://doi.org/10.1007/s11573-024-01194-8`이다. 그러나 그 모델은 운송시간을 무시하고 미래 고객 확률을 알고 있으며 prototype part가 unique하다는 가정을 쓰므로, TAKT의 fixed fleet·driver rest·dock congestion으로 직접 전이할 수 없다. [16][s16]

**고정 cyclic milk-run.** 자동차 산업에서 milk-run은 실제로 작은 lot을 고빈도로 정해진 cycle에 운송하는 JIT 수단으로 사용된다. [17][s17] 실증 자동차 운송망 연구에서 한 4-supplier milk-run은 평균 cycle 7.81시간, 표준편차 0.80시간으로 운행됐으며 높은 동기화 수준을 보였다. 이 연구의 모델에서는 현재 cycle 대비 transport-period 편차가 약 10.8%를 넘으면 동기화가 깨지기 시작하는 임계가 나타났다. [1][s1] 즉 **고정 주기는 운송시간과 물량 변동이 작을 때는 강하지만, 변동이 일정 수준을 넘으면 갑자기 취약해질 수 있다.**

더 중요한 반대증거도 있다. 자동차 공장 material-handling 사례에서 시간창을 반영한 **동적** milk-run routing은 기존 전략 대비 비용 18%, 이동거리 약 23% 절감을 보고했다. [18][s18] 또한 stochastic 교통환경의 자동차 JIT milk-run 연구도 fixed site sequence와 동적 경로 결합이 서비스 수준과 비용을 개선하는 방향을 연구한다. [19][s19] 따라서 TAKT에서 “완전 고정표”가 backlog-value보다 좋아질 것이라는 문헌 근거는 없다. 여기에 가치가 있는 것은 **고정표 자체가 아니라 plant B에 최소 운송권을 예약하는 capacity reservation**이다.

**DBR와 decoupling buffer.** 실제 대형차 제조사의 panel fabrication plant에서 Drum-Buffer-Rope 도입 후 WIP가 60%, manufacturing lead time이 56% 감소했고 inventory turns가 9.1에서 21.2로 증가했으며 downstream final-assembly jig stoppage는 주당 평균 6회에서 1회 미만으로 줄었다. 다만 단일 기업의 24개월 사례이며, 물류 fleet가 병목인 연구는 아니다. [20][s20] 다른 simulation 연구에서는 강한 단일 bottleneck에서는 DBR가 workload-control보다 유리하지만 bottleneck이 약하거나 균형 shop이면 그 반대라는 결과가 나왔다. [21][s21] 즉 DBR의 전제는 **정말로 지속적인 지배 병목이 존재하는가**다.

TAKT에서는 이 점이 오히려 유리하다. 현재 관측은 truck scarcity가 일관된 structural constraint라는 쪽이고, 초기 stock 하루 증가가 큰 효과를 냈다. 그렇다면 DBR의 “buffer를 bottleneck 앞에 둔다”를 뒤집어, **truck bottleneck이 공급하지 못할 때 라인이 버틸 수 있도록 assembly-side에 transport-protective buffer를 배치**할 수 있다. 문헌의 DBR 효과크기를 그대로 가져올 수는 없지만, 메커니즘은 현재 시스템과 잘 맞는다. [20][s20], [21][s21]

**생산-운송 통합 스케줄링.** production과 routing을 따로 푸는 대신 동시에 조정하는 연구에서는 분리계획 대비 큰 차이가 반복해서 관찰된다. 한 production-scheduling/transportation 통합 연구에서는 비통합 방식의 총비용이 통합 방식보다 instance class별 평균 44.61%~116.73% 높았다. 다만 비교 비통합 생산 schedule이 EDD 기반이므로 이 수치를 TAKT의 backlog-value 대비 기대치로 옮길 수 없다. [22][s22] 다른 integrated production-distribution 연구는 분리 방식 대비 total tardiness 약 13.1%, carbon 약 21.0% 감소를 보고한다. [23][s23]

자동차에서는 이 통합이 더 직접적이다. 실제 JIS 공급망에서는 OEM master production schedule이 공급량과 운송주기를 지배하고, 부품은 assembly sequence와 같은 순서로 공급되며, regional JIS supplier의 truck은 생산 cycle과 맞춰 정기 shuttle로 움직인다. [1][s1] 해당 실증망에서 seat set은 평균 15분 간격으로 공급되었고, supplier와 OEM 사이 생산·운송 속도를 강하게 결합한다. [1][s1] 이것이 TAKT에서 가장 중요한 구조적 힌트다. 현재는 dispatcher가 생산을 “구해 주는” 구조인데, 생산 쪽도 물류 상태를 따라 움직이는 **양방향 coupling**을 시험할 수 있다.

## TAKT에서 각 레버를 가장 싸게 검증하는 방법

**생산 순서 동기화의 가설은** “정지하려는 line에 더 빨리 화물을 보내는 것보다, 이미 도착한 조합으로 만들 수 있는 다음 작지를 먼저 생산하는 것이 더 싸다”이다. 구현은 공장 physics를 바꾸지 말고 batch가 끝날 때 대기 중 released work order들 가운데 현재 stock으로 모든 구성품이 있는 주문 집합을 찾은 뒤, 그 안에서 원 due date 또는 marginal accrued penalty가 큰 것을 선택하게 한다. 운송량, truck, travel time, due tick은 그대로다. 이것이 단지 생산 priority change라면 가장 싸다. **예측:** backlog-value 대비 accrued −10~−22%, assembly stoppage −25~−50%, original-date OTIF +2~+7pp. **kill:** 15 짝 중 10개 미만에서 accrued가 개선되거나, tardiness가 stoppage 절감의 70% 이상을 되먹거나, setup/sequence feasibility 위반이 하나라도 생기면 중단한다. 생산 순서를 자유롭게 바꿀 수 없는 공정 제약이 현재 모델에 존재한다면 그 허용범위 안에서만 시험해야 한다.

**DBR식 buffer 재배치의 가설은** “같은 재고 수량이라도 truck-time shadow price가 큰 품목 앞에 놓으면 29대 fleet의 scarcity rent를 흡수할 수 있다”이다. 먼저 로그만으로 각 `(plant,item)` 결품 사건에 대해 `결품으로 발생한 정지 tick × 정지비용 + 관련 지각 증가`를 기록하고, 그 결품을 막는 마지막 inbound leg에 소요된 truck-tick을 연결한다. 그 비율이 높은 품목을 buffer 후보로 잡는다. causal test에서는 **총 초기재고 수량·가치 또는 holding-cost budget을 고정한 채** 하위 품목에서 상위 품목으로만 옮긴다. 추가 stock 팔과 반드시 분리한다. **예측:** backlog-value 대비 −7~−16%, A/B open-order imbalance 25% 이상 축소. **kill:** 같은 stock budget에서 −3%도 못 얻거나 한 plant의 open orders가 25% 이상 증가하면 중단한다.

**동적 transfer lot의 가설은** “운송 서비스율이 아니라 출발 횟수가 병목이므로, 아주 작은 shipment를 약간 기다렸다 합치는 것이 낫다”이다. 먼저 기존 로그에서 ① truck capacity utilization, ② 동일 OD의 연속 출발 간격, ③ 출발 후 짧은 시간 안에 같은 OD로 다시 간 truck 비율, ④ destination별 최대 inter-delivery gap을 계산한다. 그다음 `min_fill` 또는 `merge_window` 하나만 넣되, B 같은 취약 plant에는 `max_headway`를 둔다. **예측:** 총 trip 수 −8~−18%, truck busy tick −5~−12%, accrued −6~−14%. **kill:** baseline/backlog-value 로그에서 capacity utilization이 이미 85~90% 이상이고 반복 OD trip이 드물면 simulation 전에 버린다. simulation 후 B raw-material wait p90이 20% 이상 증가해도 버린다.

**pooling/transshipment의 가설은** “A의 excess stock과 B의 shortage가 시간적으로 겹친다면, upstream에서 새 trip을 기다리는 대신 짧은 lateral trip이 더 싸다”이다. 가장 싼 첫 검사는 simulation조차 필요 없다. 같은 품목 또는 허용된 substitute에 대해 시간축으로 `A surplus ∧ B stockout`와 `B surplus ∧ A stockout`의 겹침 tick을 계산한다. 그 겹침량에 plant-to-plant travel time을 적용해 optimistic saved-stoppage와 추가 truck-time의 비를 구한다. 이 upper bound가 작으면 구현하지 않는다. causal test는 stockout 발생 시 donor plant가 buffer floor 이상일 때만 한 번의 lateral move를 허용한다. **예측:** overlap이 충분하면 B open orders 20~50% 감소, accrued −5~−13%. **kill:** log-only optimistic upper bound가 accrued의 4% 미만이면 drop; 실제 run에서 lateral trips가 upstream saved trips의 80% 이상을 새로 만들거나 A stoppage가 10% 이상 늘면 drop한다. 자동차 prototype 물류의 5.1~19.0% 절감은 방향성 근거일 뿐 TAKT 예상치가 아니다. [16][s16]

**고정 cyclic milk-run의 가설은** “최적화가 아니라 강제적 capacity reservation이 A→B starvation을 막는다”이다. 완전 고정보다는 **70~80% 예약 + 20~30% 동적 rescue**를 첫 시험으로 권한다. 예를 들어 plant/corridor별로 정해진 최대 headway를 두고 truck departure slot을 예약하며, slot이 비거나 심각한 emergency가 있을 때만 backlog-value가 가져간다. 이것은 네트워크 QoS의 guaranteed bandwidth와 유사하다. **예측:** backlog-value 대비 accrued −3~−10%, B raw-material truck wait −25~−45%, 대가로 평균 load factor 또는 A 성과가 소폭 악화될 수 있다. **kill:** 예약 slot의 15% 이상이 저적재/공차로 실행되거나 total truck-time이 8% 이상 증가하면서 accrued 개선이 3% 미만이면 drop한다. 실제 자동차 milk-run은 안정적인 cycle에서 강하지만 변동이 커지면 synchronicity가 무너질 수 있다는 실증이 있으므로, fixed schedule을 절대 규칙으로 만드는 것은 피하는 편이 낫다. [1][s1]

**admission의 가설은** “29대가 처리할 수 없는 marginal demand를 들어오기 전에 구분하면 이미 진행 중인 주문의 lateness tail을 억제할 수 있다”이다. 그러나 동일 offered cohort를 유지해야 하므로, reject된 작지를 없애지 말고 `offered`, `admitted`, `rejected` 세 상태로 유지하고 `rejection penalty = lost margin + 계약비용 + 고객가치`를 별도 ledger에 붙인다. 원 due date 기준 service failure도 남겨야 한다. 먼저 rejection penalty를 0에서 매우 큰 값까지 sweep해 break-even curve를 얻는다. **예측:** 현실적인 rejection penalty가 baseline 총비용의 주문당 평균 0.5~1.5배의 “완주 비용”보다 낮은 극단 overload order가 존재할 경우 economic cost −0~−8%; 그렇지 않으면 0 또는 악화. **kill:** 어떤 합리적인 penalty 범위에서도 total economic cost가 3% 이상 개선되지 않으면 정책연구에서 제외한다. 문헌은 selective rejection이 overload에서 유효할 수 있다고 하지만, TAKT와 직접 비교 가능한 절감률은 제공하지 않는다. [4][s4], [3][s3]

**의도적 abandonment의 가설은** admission보다 더 과격하다. “이미 들어온 주문이라도 회복 불가능해진 시점 이후에는 추가 트럭을 투입하지 않는다.” 이것은 finding (1)의 정확한 반대 방향이다. 구현 전 가장 싼 시험은 모든 delivery decision마다 `완주까지 필요한 최소 추가 truck-tick × truck-time shadow price`와 `그 작지를 지금 포기했을 때 잃는 economic penalty`를 사후 계산하는 것이다. 실제로 취소하지 않고, “그 시점에 drop했으면 풀렸을 truck-time”을 태그한다. 이후 causal arm에서만 drop한다. **예측:** 취소비용을 제외한 operational accrued+stoppage는 −8~−20%; 총 경제비용은 취소 penalty의 함수다. **kill:** 해방된 truck-time의 60% 이상이 실제로 다른 주문의 stoppage/tardiness를 줄이지 못하면 drop한다. 무료 취소를 허용한 run은 판정 대상에서 제외해야 한다.

## 왜 생산-운송 동기화와 DBR가 특히 유망한가

현재 시스템의 비용구조에는 **complementarity**가 강하다. assembly batch는 필요한 모든 component가 있어야 시작되므로 “99% 준비”와 “0% 준비”가 같은 정지 상태일 수 있다. 따라서 개별 lot의 가치 밀도는 부품을 많이 가져와도 마지막 missing component가 오지 않으면 가치가 거의 실현되지 않는다. 이 때문에 value-density가 A를 살리면서 B를 굶긴 결과가 설명된다. 이 구조에서는 운송 정책만 개선할수록 **마지막 missing component를 맞추는 combinatorial problem**이 된다.

생산 순서를 움직이면 이 문제를 반대로 푼다. “다음 생산에 필요한 component를 맞춰서 수송”하는 대신 **“이미 맞춰진 component 조합에 다음 생산을 맞춘다.”** integrated production-distribution 연구에서 integration이 separate planning보다 유리한 이유도 두 stage의 local optimum이 서로의 feasible set을 망가뜨리지 않게 하기 때문이다. 실제 연구에서도 통합 계획이 tardiness와 총비용을 유의하게 낮춘 사례가 있고, 자동차 JIS는 production sequence가 물류 sequence를 지배하는 강결합 형태를 실제로 사용한다. [23][s23], [22][s22], [1][s1]

DBR는 그 반대 축을 다룬다. fleet가 병목이면 truck을 100% 바쁘게 만드는 것이 목표가 아니라 **truck 부족이 assembly starvation으로 번지는 경로를 buffer로 끊는 것**이 목표다. DBR 연구에서도 단순 utilization 극대화가 최적이 아니며, 강한 병목이 있을 때 buffer와 release control이 특히 가치가 있다. [21][s21], [24][s24] TAKT의 기존 “하루 더 opening stock” 결과는 buffer quantity가 큰 레버라는 직접적인 내부 신호다. 따라서 다음 실험은 stock을 더 주는 것이 아니라 **같은 stock budget을 어디에 놓아야 truck 15대 증차 효과에 가장 가까워지는지**를 찾는 것이어야 한다.

두 레버를 결합하면 더 흥미롭다. buffer는 생산 순서를 덜 흔들게 하고, 생산 순서 유연성은 필요한 buffer량을 줄인다. 즉 **inventory와 scheduling이 서로 대체재가 될 수 있다.** 이것은 fleet size와 backlog-value가 오히려 보완재였던 기존 결과와 다른 종류의 상호작용을 만들 가능성이 있다. 이 부분은 문헌에서 TAKT와 같은 구조의 효과크기가 확인된 것이 아니라 연구 가설이다.

## 고정 29대에서 “바닥”을 먼저 재는 방법

현재 가장 큰 전략적 불확실성은 **29대로 가능한 최소 cost가 얼마인지 모른다**는 것이다. 따라서 고비용 정책을 계속 만들기 전에 구현 불가능한 oracle이라도 하나 두는 것이 좋다. 목적은 정책을 만드는 것이 아니라 “남은 room”을 재는 것이다.

가장 싼 형태는 **perfect-information time-expanded flow relaxation**이다. 실제 realized order cohort, 원 release/due, 실제 plant processing requirement, 실제 travel time을 사용하되 truck identity와 dispatch 순서를 완화하고, 각 시간구간의 총 운송 용량을 `29 × usable truck-time`으로만 제한한다. 물질보존과 truck capacity는 유지하되, 우선 첫 lower bound에서는 driver rest·dock conflict·integer truck indivisibility를 완화한다. 이렇게 하면 실제 정책이 절대로 이길 수 없는 낙관적 비용 하한이 생긴다. 그다음 rest, dock, indivisible trip을 하나씩 되돌려 하한을 올린다. 이것은 문헌의 효과크기가 아니라 **TAKT 자체의 oracle diagnostic**이다.

더 싼 로그-only 하한도 있다. 각 stoppage episode에 대해 “그 정지를 막을 수 있었던 마지막 missing component의 가장 빠른 가능한 도착시각”을 hindsight로 계산한다. 모든 truck이 완벽하게 배치됐다고 가정해도 그 시각보다 빨리 못 오는 정지는 **unavoidable**, 실제 도착과 oracle 도착 사이의 비용만 **dispatch-removable**로 분리한다. backlog-value가 이미 removable cost의 예를 들어 70~80%를 먹었다면 구조개입 외에는 공간이 거의 없다. 반대로 30~40%만 먹었다면 정책 연구를 계속할 이유가 있다.

사전등록할 숫자는 다음이 적절하다. **oracle gap이 backlog-value accrued cost의 10% 미만이면** dispatch-rule 연구는 사실상 종료하고 구조 레버로 이동한다. **20% 이상이면** 아직 정책·통합스케줄링 room이 크다고 본다. 이 threshold는 문헌값이 아니라 연구관리 기준이다.

## 단계 실험과 판정 계약

첫 단계는 **로그-only falsification**으로 끝낼 수 있는 것부터 한다. dynamic lot은 underfilled/repeated-OD trip이 실제 많은지, lateral transshipment는 A/B surplus-shortage overlap이 있는지, DBR는 어떤 `(plant,item)` 결품이 truck-tick당 가장 큰 stoppage를 만드는지, abandonment는 “이미 hopeless한 주문에 투입된 후속 truck-time”이 얼마나 되는지를 현재 15 seed 로그에서 계산한다. 이 단계에서 optimistic upper bound가 3~4%밖에 안 되는 아이디어는 simulation 코드를 만들지 않는다.

두 번째 단계는 한 번에 physics 하나만 움직이는 arm이다. 모든 팔은 **동일 offered order cohort, 원 due date, 원 release schedule, 29 trucks**를 유지한다. 재고 실험은 equal-stock-budget arm과 extra-stock arm을 분리하고, admission/abandonment는 rejected/cancelled demand를 별도 ledger에서 계속 보존한다. production-sequence arm은 material conservation과 production capacity를 그대로 유지한다. lateral transshipment는 donor의 stock 감소와 receiver의 stock 증가, truck cargo 및 travel을 정확히 보존한다.

세 번째 단계는 각 구조 레버를 **baseline과 backlog-value 둘 다** 상대로 15 paired seeds에서 비교한다. 판정은 accrued ledger를 primary, drain-to-empty total을 confirmatory로 하고, current ledger는 진단용으로 유지하는 것이 적절하다. 원 due-date OTIF, plant별 open orders, plant별 raw-material waiting for truck, blocked work orders, stoppage, holding, truck busy/idle, dock waiting, 법규 위반을 함께 본다. 특히 A/B starvation 재발은 aggregate cost가 좋아도 실패 신호로 취급해야 한다.

마지막 단계에서만 조합한다. 우선순위 조합은 **production synchronization × equal-budget DBR buffer**, **dynamic lot × B max-headway**, **proactive transshipment × backlog-value**, **70/30 cyclic reservation × backlog-value**다. 44대 결과에서 fleet와 rule이 대체가 아니라 보완이었다는 내부 관찰 때문에, 구조 레버끼리도 단순히 효과가 겹친다고 가정해서는 안 된다. interaction arm을 따로 두어야 한다.

## 판단

가장 먼저 시험할 것은 **납기일을 더 영리하게 쓰는 것**이 아니다. 이미 EDD·overdue guard가 15/15로 졌고, due-date quoting은 동일 cohort·원 due-date 평가를 지키면 pure accounting lever로서 거의 힘이 없다. 문헌도 overload에서 유효한 것은 단순 due-date 조정이 아니라 capacity-aware acceptance와 integrated planning 쪽임을 보여 준다. [4][s4], [2][s2]

가장 가능성이 높은 moonshot은 **“물류가 생산을 따라가는” 현재 인과를 뒤집어 생산이 물류 상태를 따라가게 하는 것**이다. 실제 자동차 JIS는 생산·운송 주기를 강하게 결합한다. [1][s1] 그다음은 **DBR를 생산기계가 아니라 truck fleet에 적용해 동일 재고를 재배치하는 것**이다. 실제 DBR 사례에서 강한 bottleneck 보호가 WIP·lead time·downstream stoppage를 크게 줄인 근거가 있고, 현재 판에서도 extra stock의 가치가 크다는 내부 신호가 있다. [20][s20], [21][s21]

세 번째는 **lot 크기와 headway의 공동 제어**다. “큰 lot”만 쓰면 B가 더 굶을 수 있으므로, 반드시 최대 대기시간과 결합해야 한다. 네 번째는 **lateral transshipment**인데, A/B가 공유 가능한 품목과 surplus-shortage 동시성이 실제 존재하는 경우에만 강하다. 자동차 prototype logistics에서 proactive lateral movement가 reactive 정책 대비 5.1~19.0% 운송비를 줄인 것은 좋은 방향성 증거다. [16][s16]

고정 cyclic milk-run은 단독으로는 1순위가 아니다. 안정된 환경에서는 강력한 동기화를 만들지만, 변동 임계가 넘으면 깨지고 현대 자동차 연구에서는 dynamic routing 자체가 비용과 거리를 줄인 사례도 있다. [1][s1], [18][s18] 그러나 **“B에 최소 bandwidth를 예약한다”는 통신망식 해석**으로 쓰면 현재 A/B starvation 실패를 직접 겨냥한다. 그래서 완전 고정표가 아니라 70/30 예약-동적 혼합이 더 유망하다.

마지막으로, deliberate abandonment는 가장 위험하지만 가장 과감한 후보다. 현재 finding (1)은 “이미 hopeless한 일을 더 세게 쫓는 것”이 손해임을 보여 준다. scheduling-with-rejection 문헌은 capacity가 부족할 때 rejection cost를 지불하고 일부 작업을 버리는 것이 정식 최적화 결정임을 뒷받침한다. [9][s9], [3][s3] 다만 TAKT에서는 이것을 무료로 허용하면 실험 전체가 무의미해진다. **취소·거절이 이기는지를 묻는 것이 아니라, 어느 cancellation penalty까지 “hopeless order에 truck-time을 더 쓰는 것”보다 싸지는지를 찾는 break-even 실험**으로 설계해야 한다. 그 break-even이 현실적으로 받아들일 수 없는 수준이면 즉시 버리는 것이 맞다.

## 출처 주소 (본문 인용 전체)

1. Florian Klug, *Synchronization and stability in automotive transportation networks*, Naval Research Logistics (2023). https://onlinelibrary.wiley.com/doi/10.1002/nav.22089
2. *Order acceptance and scheduling decisions in make-to-order systems*, International Journal of Production Economics. https://www.sciencedirect.com/science/article/pii/S0925527310000514 — https://doi.org/10.1016/j.ijpe.2010.02.002
3. *Exact algorithms for a joint order acceptance and scheduling problem*, International Journal of Production Economics. https://www.sciencedirect.com/science/article/pii/S0925527319303378 — https://doi.org/10.1016/j.ijpe.2019.107516
4. *Judicious order acceptance and order release in make-to-order manufacturing systems*, Production Planning & Control. https://www.tandfonline.com/doi/full/10.1080/09537280701582422
5. *Simulation-based experimental design and statistical modeling for lead time quotation*, Journal of Manufacturing Systems. https://www.sciencedirect.com/science/article/pii/S0278612514000922
6. *Quoting manufacturing due dates subject to a service level constraint*, IIE Transactions. https://www.tandfonline.com/doi/abs/10.1080/07408170008967437
7. Kuroda, Journal of Advanced Mechanical Design, Systems, and Manufacturing, Vol. 10, No. 3 (2016). https://www.jstage.jst.go.jp/article/jamdsm/10/3/10_2016jamdsm0042/_pdf/-char/en#page=4
8. Kim, Jae-Gon; Jun, Hong-Bae; Bang, June-Young; Shin, Jong-Ho; Choi, Seong-Hoon, *Minimizing Tardiness Penalty Costs in Job Shop Scheduling under Maximum Allowable Tardiness*, Processes (2020), 8(11), 1398. https://www.mdpi.com/2227-9717/8/11/1398
9. *Single-machine scheduling with release times, deadlines, setup times, and rejection*, European Journal of Operational Research. https://doi.org/10.1016%2Fj.ejor.2020.09.042
10. *Scheduling on proportionate flow shop with job rejection and common due date assignment*, Computers & Industrial Engineering. https://www.sciencedirect.com/science/article/pii/S0360835223003418
11. *Multi-item dynamic lot-sizing with delayed transportation policy*, International Journal of Production Economics. https://www.sciencedirect.com/science/article/pii/S0925527311000442
12. *A stochastic model for joint inventory and outbound shipment decisions*, IIE Transactions. https://www.tandfonline.com/doi/full/10.1080/07408170701487989
13. Reinhard Baller, Pirmin Fontaine, Stefan Minner, Zhen Lai, *Optimizing automotive inbound logistics: A mixed-integer linear programming approach*, Transportation Research Part E: Logistics and Transportation Review (2022). https://www.sciencedirect.com/science/article/pii/S1366554522001259 — https://doi.org/10.1016/j.tre.2022.102734
14. *A new partial pooling structure for spare parts networks*, European Journal of Operational Research. https://www.sciencedirect.com/science/article/pii/S0377221709002100
15. *Inventory planning for spare parts networks with delivery time requirements*. https://pure.tue.nl/ws/files/2963049/652106.pdf#page=2
16. Christian Weckenborg, Bastian Vorwerk, Thomas S. Spengler, *A proactive transshipment model for prototype parts logistics in the automotive industry*, Journal of Business Economics (2024). https://link.springer.com/article/10.1007/s11573-024-01194-8
17. Jiantong Zhang, Yanhong Li, *Analysis and Optimization of the Milk-run Model in Automotive Industry: An Automobile Manufacturing Company Case Study*, Journal of Japan Industrial Management Association (2010). https://www.jstage.jst.go.jp/article/jima/61/3/61_KJ00006538324/_article/-char/en
18. *A Milk-run routing and Scheduling model for a Smart Manufacturing System*, IFAC-PapersOnLine. https://www.sciencedirect.com/science/article/pii/S2405896322018420
19. *Dynamic routing for milk-run tours with time windows in stochastic time-dependent networks*, Transportation Research Part E: Logistics and Transportation Review. https://www.sciencedirect.com/science/article/pii/S1366554515301198
20. *Design and implementation of a Drum-Buffer-Rope pull-system*, Production Planning & Control. https://www.tandfonline.com/doi/full/10.1080/09537287.2014.926409
21. *Drum-buffer-rope and workload control in High-variety flow and job shops with bottlenecks: An assessment by simulation*, International Journal of Production Economics. https://www.sciencedirect.com/science/article/pii/S0925527317301196
22. Chefi Triki, Sujan Piya, Liang-Liang Fu, *Integrating production scheduling and transportation procurement through combinatorial auctions*, Networks. https://onlinelibrary.wiley.com/doi/full/10.1002/net.21967
23. *A branch and price approach to the two-agent integrated production and distribution scheduling*, Computers & Industrial Engineering. https://www.sciencedirect.com/science/article/abs/pii/S0360835219304474
24. J. Brian Atwater, Satya S. Chakravorty, *A study of the utilization of capacity constrained resources in drum-buffer-rope systems*, Production and Operations Management (2002). https://journals.sagepub.com/doi/10.1111/j.1937-5956.2002.tb00495.x

[s1]: https://onlinelibrary.wiley.com/doi/10.1002/nav.22089
[s2]: https://www.sciencedirect.com/science/article/pii/S0925527310000514
[s3]: https://www.sciencedirect.com/science/article/pii/S0925527319303378
[s4]: https://www.tandfonline.com/doi/full/10.1080/09537280701582422
[s5]: https://www.sciencedirect.com/science/article/pii/S0278612514000922
[s6]: https://www.tandfonline.com/doi/abs/10.1080/07408170008967437
[s7]: https://www.jstage.jst.go.jp/article/jamdsm/10/3/10_2016jamdsm0042/_pdf/-char/en#page=4
[s8]: https://www.mdpi.com/2227-9717/8/11/1398
[s9]: https://doi.org/10.1016%2Fj.ejor.2020.09.042
[s10]: https://www.sciencedirect.com/science/article/pii/S0360835223003418
[s11]: https://www.sciencedirect.com/science/article/pii/S0925527311000442
[s12]: https://www.tandfonline.com/doi/full/10.1080/07408170701487989
[s13]: https://www.sciencedirect.com/science/article/pii/S1366554522001259
[s14]: https://www.sciencedirect.com/science/article/pii/S0377221709002100
[s15]: https://pure.tue.nl/ws/files/2963049/652106.pdf#page=2
[s16]: https://link.springer.com/article/10.1007/s11573-024-01194-8
[s17]: https://www.jstage.jst.go.jp/article/jima/61/3/61_KJ00006538324/_article/-char/en
[s18]: https://www.sciencedirect.com/science/article/pii/S2405896322018420
[s19]: https://www.sciencedirect.com/science/article/pii/S1366554515301198
[s20]: https://www.tandfonline.com/doi/full/10.1080/09537287.2014.926409
[s21]: https://www.sciencedirect.com/science/article/pii/S0925527317301196
[s22]: https://onlinelibrary.wiley.com/doi/full/10.1002/net.21967
[s23]: https://www.sciencedirect.com/science/article/abs/pii/S0360835219304474
[s24]: https://journals.sagepub.com/doi/10.1111/j.1937-5956.2002.tb00495.x
