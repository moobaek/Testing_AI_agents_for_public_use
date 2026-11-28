---
id: Q109-webgpt
question_id: Q109
domain: logistics
source: webgpt
title: 상류 보충에 값을 매기는 재고 보호(커버리지) 점수
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q109 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q109 연구 보고서: 결품으로 관측 소비량이 검열된 상류 부품 공장의 보충 운송 가치 산정

- 조사일: 2026-11-28
- 대상: TAKT 자동차 인바운드 물류 유한기간 이산사건 시뮬레이터
- 조사 방식: 일반 채팅에서 직접 웹 검색, 학술 출판사·저자 원문·기관 자료·공식 소프트웨어 문서 교차 확인. Deep Research 미사용.
- 근거 구분: **확립** = 명시된 가정하의 이론·수학적 결과, **실무** = 공식 운영 문서 또는 특정 현장 사례, **제안** = 본 프로젝트에 대한 미검증 설계, **한계/논쟁** = 가정 위반·일반화 불가·불확실한 실증. 자료 미확인은 "not found"로 표기.
- 출처 범위: 사용자 제공 문제 및 프로젝트 배경(내부 측정값은 잠정적), 공개 학술 문헌, 공식 ERP/TPS 자료, 공개 벤치마크. 내부 시뮬레이터 코드와 실행 로그를 직접 검증하거나 실험을 수행하지 않았다.

## 0. 요약 및 판정

**권고: 관측 소비량 대신 작업 지시·BOM·계획 생산량에서 복원한 잠재 자재 요구량을 분모로 쓰고, 공장×품목×재고 단계별 보충 보호기간을 산정한 뒤, 보충 대상 후보를 추리는 데 커버리지 및 base-stock을 사용한다. 최종 배차 가치는 보충 유무에 따른 전체 네트워크 정지·지각 비용의 한계 차이에서 추가 운송·보유비를 차감하여 판단한다.**

| 쟁점 | 판정 | 근거 URL |
|---|---|---|
| 실제 소비량이 0이면 필요량도 0인가 | 아니오. 자재 부족 때문에 관측이 검열되므로 두 값을 분리해야 한다. | https://doi.org/10.1287/mksc.17.4.406 ; https://doi.org/10.1287/moor.1080.0355 |
| 재고일수를 요구량과 연결하는가 | 그렇다. 공식 ERP에서 요구량 기반 최소·목표·최대 커버리지 운용을 지원한다. | https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/fe39e10a9a864a8f8dc9537704f0fa13/4aacce5314894208e10000000a174cb4.html |
| 모든 공장에 동일한 재고일수 목표가 최적인가 | 아니다. 다단계 재고 배치의 이론은 단계별 리드타임·서비스시간·비용을 사용한다. | https://doi.org/10.1287/mnsc.6.4.475 ; https://doi.org/10.1287/msom.2.1.68.23267 |
| 부족분을 채우면 곧 그만큼 전역 비용이 감소하는가 | 보장되지 않는다. 운송 제약과 부품의 조립 보완관계가 있다. 커버리지는 후보 생성 지표이고 화폐 가치와 별개다. | https://doi.org/10.1287/trsc.1060.0188 ; https://doi.org/10.1287/opre.37.4.565 |
| TAKT에서 검증된 최적 목표일수 및 개선률 | not found. 본 조사는 적용 실험을 설계하지만 실행 결과는 아니다. | 외부 독립 검증자료 not found |

문제의 핵심은 재고 수준이 낮아져 생산이 감소하고, 감소한 생산 때문에 소비 예측이 작아져 상류 보충 가치도 작아지는 자기강화 오류다. 이는 관측량과 잠재 요구량을 구분하면 수학적으로 설명할 수 있다. 관측 판매의 검열이 추정에 편향을 일으킨다는 문헌을 참고하되, 우리 공장의 미처리 생산 요구는 일반 소매의 영구 유실 수요와 동일하지 않다. 따라서 미처리 작지를 보유하는 제조 시스템에서는 가능한 한 수요를 직접 계측하는 것이 우선이며, 검열 통계 모형은 그 정보를 얻지 못할 때의 보조 수단으로 둔다. 근거: Anupindi, Dada & Gupta (1998), Marketing Science 17(4), 406–423, https://doi.org/10.1287/mksc.17.4.406 ; Oracle MRP 공식 용어집, https://docs.oracle.com/cd/E18727-01/doc.121/b31558/T478564T483484.htm .

## A. 운영상 정의 및 결정 시점의 정보

### A1. 시스템 경계와 결정

사용자 제공 조건: 허브/공급사 → 상류 부품 생산 공장 → 조립 공장의 물류망. 배치 시작에는 필요한 모든 자재가 있어야 한다. 틱은 30초, Leipzig 판은 프로젝트 배경에서 24,780틱으로 기술된다. 따라서 달력 하루 = 2,880틱이고, 24,780/2,880 ≈ 8.6042일이다(정의에 따른 계산). 비용은 정지, 완료 시점 지각, 차량 및 재고비 등으로 구성된다. 동일 시드 짝으로 비교한다.

정의할 결정은 "지금 가용 차량으로 출발지 o에서 품목 k를 수량 q만큼 적재해 공장 i에 시각 eta에 가용재고가 되도록 공급할 것인가, 또는 보류/다른 배송/다른 경로로 할 것인가"이다. 후보 a는 (truck, origin, destination, items, quantities, route, unload time)로 기록한다. 실제 도착은 게이트 도착이 아닌 하역·검수 후 사용 가능 시각을 뜻하도록 규약을 정한다. 이는 제안이며 IRP가 공급자가 재고 및 배송시점·수량·경로를 함께 결정하는 문제라는 문헌과 일치한다. Campbell & Savelsbergh (2004), Transportation Science 38(4), 488–502, https://doi.org/10.1287/trsc.1030.0054 ; Archetti, Bertazzi, Laporte & Speranza (2007), Transportation Science 41(3), 382–391, https://doi.org/10.1287/trsc.1060.0188 .

| 기호 | 정의 | 단위 |
|---|---|---|
| t, T | 배차 시점, 판 종료 시점 | tick |
| i, k, j | 공장, 투입 품목, 생산품/작지 유형 | ID |
| I_ik(t) | 실제 사용 가능한 현재 재고, 품질보류·중복예약 제외 | 개 또는 해당 품목 기준단위 |
| O_ik(t) | 이미 확정 주문했으나 수령하지 않은 수량(운송 중 포함, 중복 금지) | 개 |
| B_ik(t) | 미충족이고 아직 I에서 차감되지 않은 자재 요구/예약 수량 | 개 |
| P_ik(t) | 재고 포지션, I+O-B | 개 |
| A_ik(t,u) | 결정 시점에 알려진 u까지의 예정 입고 누계 | 개 |
| d_ik(u) | 시점 u의 잠재 신규 자재 요구량 | 개/tick 구간 |
| c_ik(u) | 시점 u에 실제 소모한 수량 | 개/tick 구간 |
| L_ik | 보충 의뢰부터 사용 가능 시점까지의 리드타임 | tick 또는 일 |
| R_ik | 의사결정 이후 다음 보충 검토/실행 기회까지의 간격 | 동일 시간 단위 |
| b_kj | 산출품 j 단위당 투입품 k 필요량(BOM) | k 개/j 개 |
| eta_a, q_a | 후보 a의 입고 예정 시점, 입고 수량 벡터 | tick, 개 |
| h_ik | 재고 보유 단가 | 비용/(개·tick) |
| w_i | 수요 존재·라인 가용·자재 부족 시 정지 단가 | 비용/tick |
| r_o, Q_o, due_o | 작업 지시 o의 지각 단가, 작업 수량, 납기 | 비용/(개·tick), 개, tick |

위 표는 구현용 정의다. 재고 포지션과 계획 요구량·수령의 관계는 MIT CTL.SC1x 강의(Continuous Review Inventory Policies), https://courses.edx.org/assets/courseware/v1/1aed951435b4231202cb4ff2c9b2d5b2/asset-v1%3AMITx%2BCTL.SC1x_1%2B1T2023%2Btype%40asset%2Bblock/W08_L1_ContinuousReviewPolicies_CLEAN.pdf ; Oracle 공식 용어집, https://docs.oracle.com/cd/E18727-01/doc.121/b31558/T478564T483484.htm ; Stockpyl policy 구현, https://stockpyl.readthedocs.io/en/stable/_modules/stockpyl/policy.html 에 근거한다.

### A2. 배차 시점 정보집합

\[
\mathcal F_t=\{\text{시각 }t\text{까지 공개된 작지/BOM/생산계획/재고/확정운송/차량/도크/운전 제약/과거 사건}\}.
\]

다음 필드를 계측·저장하는 것을 권고한다. 이는 제안이며 요구량 전개 및 ASN/공급망 가시성의 공식·현장 근거는 Oracle 위 문서와 BMW Spartanburg 현장 인터뷰 https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 이다.

| 필드 | 목적 | 결정 시 사용 조건 |
|---|---|---|
| order_id, operation_id, batch_id, planned_release_tick, due_tick, qty, remaining_qty | 신규 요구/기존 밀린 요구 분리 | 시각 t 이전에 발행·공개된 계획만 |
| bom_revision, plant_id, input_item, qty_per_batch, planned_batch_start | 상류 종속 요구 전개 | 유효한 BOM 버전 |
| line_free, demand_exists, blocked_by_material, blocked_by_other, missing_items | 실제 0 소비 원인 분해 | 현재·과거 관측 |
| requested_qty_once, actual_issue_qty, request_id, fulfillment_id | 반복 결품 틱과 요구량 중복 제거 | 기존 예약과 이미 지급한 양 조정 |
| inventory_onhand, reserved, nettable, capacity | 사용 가능·보관 제한 | 시각 t 스냅샷 |
| shipment_id, item, committed_qty, eta_distribution, source, status | 파이프라인 및 도착 위험 | 공개된 ETA만, 아직 후보인 주문은 제외 |
| truck, load, route, dock queue, next legal rest, remaining legal driving | 배송 가능성 | 기존 엔진의 법규·용량 제약 사용 |
| scenario_id, random_event_key, snapshot_hash | 짝 실험과 재현성 | 평가 로그; 미래 사건 값은 정책 입력 금지 |

시뮬레이터가 미래 전체 수요나 고장 시드를 알고 있더라도, 실제 의사결정자가 당시 알 수 없는 값을 정책이 읽지 않게 한다. 공개된 계획과 진짜 미래 실현값을 구분한다. 사전 생성 수요는 평가용 정답으로만 보존한다. 계획에 없는 새로운 수요는 예측 분포로 반영한다. 이 비선견성 규약은 본 실험의 설계다. 참고: Glasserman & Yao (1992), Management Science 38(6), 884–908, https://business.columbia.edu/faculty/research/some-guidelines-and-guarantees-common-random-numbers .

### A3. 소비량과 잠재 요구량을 분리해야 하는 이유

단일 품목·단일 기간·기간 중 입고 없음·부분 충족 가능·유실 수요라는 단순 모형에서

\[
C_t=\min(D_t,A_t),\quad D_t-C_t=(D_t-A_t)^+,\quad x^+=\max(0,x).
\]

D는 잠재 요구량, A는 충족 가능 공급량, C는 관측 소비량이다. A=0이면 C=0이지만 D=0이라는 결론은 나오지 않는다. D≥0에서 E[C]≤E[D]이며 결품으로 충족 못한 양의 기대값이 양수면 엄격한 부등식이다. 이는 위 정의에서 직접 유도되는 결과다. 소매의 오른쪽 검열 근거: Anupindi, Dada & Gupta (1998), https://doi.org/10.1287/mksc.17.4.406 ; Huh & Rusmevichientong (2009), Mathematics of Operations Research 34(1), 103–123, https://doi.org/10.1287/moor.1080.0355 ; 저자 원문 https://www.columbia.edu/~th2113/files/HuhRusmevichientong_Inventory.pdf .

그러나 우리 공장은 더 강한 검열 구조다. 배치 크기 m_j인 작지를 시작하려면 모든 k에 대해 I_ik≥b_kj m_j이어야 한다. 라인이 비어 있고 작업 요구가 있는 경우에도 하나라도 부족하면 해당 배치의 모든 투입 소비가 0이 된다. 따라서 품목 A의 재고가 충분한데도 품목 B 부족으로 A의 소비 기록이 0일 수 있다. 단일 품목의 min 모형을 그대로 적용하면 이 공동 검열을 놓친다(주어진 배치 시작 규칙에서의 도출). 다단계 조립 모형의 근거는 Rosling (1989), Operations Research 37(4), 565–579, https://doi.org/10.1287/opre.37.4.565 ; Graves & Willems (2000), 식 (3)–(8), https://seanwillems.com/wp-content/uploads/2020/09/Graves_Willems_MSOM_v2N1Winter2000.pdf .

또한 미처리 작지는 나중에 시작될 수 있다. 100틱 동안 동일 배치를 시작하지 못했다고 100배의 신규 자재 수요가 생기는 것은 아니다. 정지비용은 100틱에 걸쳐 누적할 수 있지만 자재 요구량은 한 번만 생성된다. 잔량 장부와 비용 장부를 분리해야 한다(프로젝트 정의로부터의 귀결). 납기 지연과 미처리 요구가 존재하는 시스템을 유실 판매 모형으로 치환하지 않는다.

## B. 표준 방법과 구현 설계

### B1. 최우선 방법: MRP/BOM 및 작지 기반 요구량 복원

**실무 근거.** Oracle MRP는 gross requirements를 현재고 및 예정 입고의 차감 전 독립·종속 요구 합계로 정의하고, 상위 품목 계획 주문을 하위 부품 요구로 전개한다. SAP의 coverage profile은 평균 일일 요구량에 커버리지 일수를 곱한다. 출처: Oracle Master Scheduling/MRP and Oracle Supply Chain Planning User Guide, Release 12, https://docs.oracle.com/cd/E18727-01/doc.121/b31558/T478564T483484.htm ; SAP S/4HANA Material Requirements Planning, https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/fe39e10a9a864a8f8dc9537704f0fa13/4aacce5314894208e10000000a174cb4.html .

**제안하는 전개 공식.** g_ij(u|t)는 시각 t에서 알고 있는 u의 생산품 j 신규 계획 생산량(j 개)이다. BOM상 k 투입은 다음과 같다.

\[
\widehat d_{ik}^{gross}(u|t)=\sum_j b_{kj}g_{ij}(u|t).
\]

투입 시점이 생산 시작에 정렬되도록 g를 시간 오프셋한다. 순생산 필요량을 계산할 때 기생산품/가용 완제품·확정 생산입고를 먼저 차감하고, 부족량에만 해당 상류 생산 BOM을 전개한다. 예: 조립에 필요한 엔진 100개 중 상류 완제품 재고 40개와 확정된 생산입고 20개가 동일 요구에 적시에 할당된다면 새 엔진 생산의 요구량은 40개이다(가상의 산술 예). 공급 능력 한계는 시간별 생산 가능량에 별도로 적용하며, 충족 불가능한 요구를 삭제하지 않고 날짜를 밀거나 미충족으로 기록한다.

작지 ID 기준으로 요구를 생성한다. 작지 수량은 이미 완료한 수량·이미 투입한 배치의 자재량을 제외한다. 기존 생산 예약과 BOM 계산이 동일 요구라면 한쪽만 센다. 상류에서 여러 조립 공장으로 생산품을 보내는 경우 실제 배분 계약에 따라 각 고객 요구를 합산한다. 물리적으로 동일한 부품 재고를 여러 고객·경로에 동시에 할당하지 않는다. 이들은 제안하는 구현 규약으로, 상위 주문에서 종속 요구를 계산하고 순요구를 계산하는 Oracle 방식의 적용이다.

요구량 보존식의 예:

\[
B_{ik}(t+1)=B_{ik}(t)+G_{ik}^{new}(t)-F_{ik}(t)-K_{ik}(t)
\]

여기서 G_new는 최초 생성된 신규 요구, F는 이미 요구로 잡혀 있던 수량의 충족, K는 명시적 취소 수량이다(모두 개). B는 비음수여야 한다. 정지한 동일 작업의 반복 요청은 G_new가 아니다. 이미 B에 포함된 수량을 미래 d에 다시 추가하지 않는다. F가 재고에서 실물 투입될 때 I에서도 동일량을 차감하는 등 장부의 이벤트 타이밍을 맞춘다. 계산식은 본 프로젝트를 위한 보존 규약이다.

작지가 없는 미래 부분은 계획 캘린더·제품 믹스·수요 예측으로 보완한다. 현재 대기 물량이 많은데 과거 소비량이 0이라면 0이 아니라 대기 요구 B와 미래 계획량이 입력되어야 한다. 단, 정비·휴일·수요 없음으로 실제 생산 계획이 없는 시간은 신규 계획 요구를 억지로 생성하지 않는다.

### B2. 요구 기록이 없다면: 검열된 수요의 통계적 추정

아래 방법은 대체 방법의 우선순위이며, 제조 결품 모형에 최적임이 입증되었다는 뜻이 아니다.

#### B2-1. 생산 가능 노출시간 기반 보정

계측 가능한 경우, 품목 k가 쓰이는 제품군별로 실제 생산할 수 있었고 수요가 있었던 시간 또는 작업 기회만 모아 사용률을 추정한다.

\[
\widehat\lambda_{ik,z}=
\frac{\sum_{u\in W_z} C_{ik}(u)}
{\sum_{u\in W_z} e_i(u)\Delta t}.
\]

W_z는 과거 관측의 상태 z(교대조·제품 믹스·공정 모드 등) 층, e는 완전히 관측 가능한 적격 생산 노출의 지시자 또는 구간 비율, Δt는 일 또는 시간이다. 분모는 실제 관측 노출시간, 분자는 그 노출 동안의 소비량이며 단위는 개/가동일 또는 개/시간이다. 미래의 계획 가동시간만 곱해 신규 요구를 계산한다. 전체 달력일 분모와 섞지 않는다. 진행 중인 정상 배치에서 시작 시에만 자재를 차감한다면 배치 시작 기회로 정의하거나 충분히 긴 버킷을 써야 한다.

주의: 결품은 고수요 구간에 더 많이 발생할 수 있고, 생산 가능 구간 자체가 선택편향될 수 있다. 이 보정은 적격 구간과 결품 구간의 잠재 생산율이 상태 z를 조건으로 동일하다는 가정이 있어야 한다. 적격 관측이 없으면 not found(식별 불가)로 표시하고 작지·계획 또는 사전에 정의한 생산 능력과 시나리오 구간으로 돌아간다. 정상 구간에서만 구한 비율을 모든 상황의 진실로 간주하지 않는다. 출처의 방법적 유사성: Sachs & Minner (2014), International Journal of Production Economics 149, 28–36, https://doi.org/10.1016/j.ijpe.2013.04.039 ; 저자 소속 대학의 연구 요약 https://portal.fis.tum.de/en/publications/the-data-driven-newsvendor-with-censored-demand-observations/ . 이 노출시간 공식 자체는 제안이다.

#### B2-2. 검열 우도(MLE)와 조건부 보완

단순 검열 모형에서 이산 요구 D의 확률질량 f_theta(d|x), 누적분포 F_theta(d|x), 검열 경계 A_n, 정확 관측 여부 delta_n을 사용한다. delta_n=1은 정확히 D_n=y_n을 관측, delta_n=0은 D_n≥A_n만 아는 경우로 정한다.

\[
\ell(\theta)=
\sum_{n:\delta_n=1}\log f_\theta(y_n\mid x_n)
+\sum_{n:\delta_n=0}\log[1-F_\theta(A_n-1\mid x_n)].
\]

\[
\widehat D_n=
\begin{cases}
y_n & \delta_n=1,\\
E_{\hat\theta}[D_n\mid D_n\ge A_n,x_n] & \delta_n=0.
\end{cases}
\]

연속분포에서는 경계의 꼬리확률 P(D≥A)로 바꾼다. 경계에서 수요와 공급이 같은 경우도 있을 수 있으므로 실제 신호가 D>A를 의미하는지 D≥A인지 구분한다. 위 우도는 단순 검열 모형의 정의로부터 유도한 것이다. 관측 임계치가 요구와 조건부 독립이거나 정책·공변량을 조건화하여 검열 메커니즘을 적절히 설명할 수 있어야 한다. 예를 들어 조립의 다른 부품 부족·정지·배치 단위 제약을 단일 품목의 검열 경계 A로 오인하면 맞지 않는다. 단순 Poisson/음이항은 후보 분포일 뿐 제조 요구에 자동 적합하지 않다.

근거: Anupindi, Dada & Gupta (1998), 위 Marketing Science 논문 https://doi.org/10.1287/mksc.17.4.406 (소매 자판기·대체수요·검열 추정); Sachs & Minner (2014), https://portal.fis.tum.de/en/publications/the-data-driven-newsvendor-with-censored-demand-observations/ (시간별 판매 패턴, 외생 변수와 비모수 데이터 주도 모형).

#### B2-3. Kaplan–Meier와 적응형 base-stock

Huh, Levi, Rusmevichientong & Orlin (2011), Operations Research 59(4), 929–941, https://doi.org/10.1287/opre.1100.0906 는 검열 수요 기반 재고 의사결정에서 비모수 Kaplan–Meier 추정기를 사용하는 방법을 제시하고, 논문 가정하의 이산 수요에 대해 최적해 집합으로의 거의 확실한 수렴을 보인다.

표준 product-limit 표현(동점의 사건/검열 순서는 명시한 규약에 따름):

\[
\widehat{\Pr}(D>x)=\prod_{u\le x}\left(1-\frac{d_u}{n_u}\right).
\]

d_u는 요구가 u에서 정확 관측된 사례 수, n_u는 그 지점에서 위험집합에 남아 있는 사례 수이다. x는 수량이며 확률은 무차원이다. 마지막까지 검열된 꼬리는 자료만으로 충분히 식별되지 않을 수 있으므로 목표 분위수가 관측 지원 범위를 넘어가면 임의 외삽하지 않는다. 제조의 공동 검열, 미처리 작지, 짧은 판, 정책 의존적 생산 가능성에서는 직접 재사용의 조건이 충족되는지 별도 검증해야 한다.

Huh & Rusmevichientong (2009), Mathematics of Operations Research 34(1), 103–123, https://doi.org/10.1287/moor.1080.0355 는 단일 단계, 즉시 보충, 유실 판매의 비모수 학습에서 평균 기대 비용과 수요분포를 아는 newsvendor 비용 차이가 O(1/√N)임을 보였다. Huh, Janakiraman, Muckstadt & Rusmevichientong (2009), Mathematics of Operations Research 34(2), 397–416, https://doi.org/10.1287/moor.1080.0367 는 양의 리드타임이 있는 단일 위치·단일 품목 유실 판매에서 최선의 base-stock 정책 비용으로의 적응형 수렴과 세제곱근 수렴률을 제시한다. 전체 최적 정책의 형태가 간단하다는 주장과는 다르며, 8.6일 제조 판에서 해당 수렴률이나 비용 개선폭을 보장하지 않는다.

**선택 순서(제안):** (1) 작지/BOM 직접 계측 → (2) 정상 생산 기회 기반 상태별 보정 → (3) 검열 우도/비모수 추정 → (4) 식별 불가 시 범위·보수적 시나리오 제시. 1번의 정보가 충분할 때 복잡한 소매 검열 추정기를 먼저 개발할 이유는 약하다.

### B3. Days-of-cover: 현재고 커버리지와 예정입고 포함 커버리지

SAP 공식 문서는 현재 재고 기준 days' supply와 특정 수령까지 포함한 receipt days' supply를 구별한다. 수요 요구량을 기준으로 일수를 정하고 조기/지연 수령을 고려할 수 있다. https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/5632d7cbffa04b21be22106e9a212038/97484d507008937de10000000a44176d.html?locale=en-us ; https://help.sap.com/docs/SAP_ERP/85d3fce10e264972a0155c8b46ecf93b/87aace5314894208e10000000a174cb4.html?locale=en-US&version=LATEST .

일평균 잠재 요구량 μ_ik(t)>0이고 소모가 균일하다는 근사에서

\[
DOC_{on}=\frac{I_{ik}(t)}{\mu_{ik}(t)},\qquad
DOC_{pos}=\frac{P_{ik}(t)}{\mu_{ik}(t)},\quad P=I+O-B.
\]

μ 단위 개/달력일 또는 개/가동일, DOC 단위 같은 일 기준이다. 두 번째는 재고 포지션의 커버리지이지, 실제 재고가 떨어질 때까지 남은 시간이 아니다. P는 음수일 수 있으며 P<0은 미충족 포지션이다. μ=0인 경우 임의 작은 epsilon을 넣어 순위를 왜곡하지 말고, 알려진 신규 수요·미처리 수요가 없으면 no-demand, 분모가 검열 때문에 미식별이면 unknown-demand로 구분한다.

**추천: 시간대별 재고 투영.** 실제 생산은 배치 단위이고 입고는 불연속이므로 다음 변수를 추가한다.

\[
\widehat D_{ik}(t,u)=B_{ik}(t)+\sum_{v=t}^{u}\widehat d_{ik}^{new}(v|t),
\]

\[
N_{ik}^{0}(t,u)=I_{ik}(t)+A_{ik}(t,u)-\widehat D_{ik}(t,u).
\]

I를 미예약 가용재고로 정의했는데 예약량이 B에도 포함된 경우 반드시 한쪽을 조정한다. N은 요구를 그 시점까지 모두 충족한다고 가정한 순재고 위치이며 음수는 계획상 부족량이지 물리적 음수 재고가 아니다. 처음으로 N<0이 되는 시점을 u*로 정의한다.

\[
u^*=\inf\{u\ge t:N_{ik}^{0}(t,u)<0\},\qquad
DOC_{time}=(u^*-t)/2880.
\]

예정 입고를 A=0으로 두면 현재고만의 커버리지, 확정 수령을 넣으면 수령 포함 커버리지다. 후보 배송은 eta_a 이전에는 A에 추가하지 않는다. 분석 창 끝까지 부족이 없으면 정확한 무한대가 아닌 "창 길이 이상"이라는 하한으로 표시한다. 입고/소비가 동일 틱에 있을 경우 실제 엔진 순서를 사용한다. 서비스시간·입고시각을 확률 시나리오로 바꾸면 부족 위험 P(u*≤eta_a) 등을 얻을 수 있다.

이 식은 Oracle의 projected on hand(현재고+예정 수령−총 요구) 정의와 SAP days' supply 방식의 프로젝트용 이산화이다. https://docs.oracle.com/cd/E18727-01/doc.121/b31558/T478564T483484.htm .

**가상의 반례.** 동일 품목에서 잠재 요구 100개/일, 최근 하루는 결품 때문에 10개만 소비, 현재고 50개라면 관측 DOC=5일인 반면 요구 DOC=0.5일이다. 목표 2일이라는 가정에서는 관측 기반 목표가 20개여서 보충 부족분 0, 잠재 요구 기반은 200개여서 150개다. 예정 수령과 미처리 요구는 이 예시에서 0으로 둔다. 숫자는 사례 설명을 위해 임의 구성한 값이지 현장 통계가 아니다.

### B4. Min–max와 order-up-to/base-stock: 보호기간 기반 설정

**실무.** SAP MRP의 동적 안전재고에는 다음 수식이 있다.

\[
S^{min}=\mu\,m,\quad S^{target}=\mu\,s,\quad S^{max}=\mu\,M
\]

μ는 평균 일일 요구량(개/일), m,s,M은 설정한 최소·목표·최대 커버리지(일)이다. 재고가 최소 아래로 내려갈 것으로 예상되면 목표까지 보충한다. 최대치는 과잉 제어용으로 사용한다. 이 값은 SAP 문서상의 커버리지로 계산한 버퍼이며, 통계적 안전재고 SS와 항상 동일한 개념은 아니다. 출처: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/fe39e10a9a864a8f8dc9537704f0fa13/4aacce5314894208e10000000a174cb4.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/fe39e10a9a864a8f8dc9537704f0fa13/c6f52b36785c42e2a3296e94d15fd753.html .

**확립된 모형.** 단순 재고 포지션에 대해 연속검토 base-stock S 또는 주기검토 order-up-to S는

\[
P=I+O-B,\qquad Q^{order}=(S-P)^+ .
\]

(s,S) 정책은 P≤s인 경우 S-P를 주문하고 그렇지 않으면 0이다. 실제 차량 배송은 주문량과 달리 수량·도크·포장·출발지 재고 제약을 받는다. 출처: MIT Center for Transportation & Logistics, CTL.SC1x, https://courses.edx.org/assets/courseware/v1/1aed951435b4231202cb4ff2c9b2d5b2/asset-v1%3AMITx%2BCTL.SC1x_1%2B1T2023%2Btype%40asset%2Bblock/W08_L1_ContinuousReviewPolicies_CLEAN.pdf ; 구현 https://stockpyl.readthedocs.io/en/stable/_modules/stockpyl/policy.html .

고정 리드타임 L, 검토 주기 R, 보호기간 W=L+R(연속 검토에서는 R=0; 정기 검토의 정확한 이벤트 순서는 정책 규약으로 고정). 보호기간 동안의 총 수요 확률변수 X_W에 대해 단순 사이클 서비스 목표 α를 충족할 수 있는 주문 목표:

\[
S=F_{X_W}^{-1}(\alpha)=\inf\{s:\Pr(X_W\le s)\ge\alpha\},\qquad
SS=S-E[X_W].
\]

정규 근사라면

\[
S=\mu_W+z_\alpha\sigma_W,\quad z_\alpha=\Phi^{-1}(\alpha).
\]

독립 동일분포 일수요, 정수 고정 W일인 경우 μ_W=Wμ_d, σ_W=√W σ_d. 무작위 L이 일별 수요와 독립이고 R 고정이며 정수 기간이라면 총기댓값/총분산 법칙에 의해

\[
E[X_W]=\mu_d E[W],\quad
Var(X_W)=\sigma_d^2E[W]+\mu_d^2 Var(W).
\]

이들은 명시한 독립성·정규 근사 가정하의 산식이다. 트럭 부족이 생산 및 수요와 상관되거나 배치/교대조가 있으면 공분산이 생길 수 있으므로 직접 경험적 공동 분포나 시나리오를 쓰는 편이 타당하다(제안). 분포가 비정규이면 경험적 분위수, 특히 희소·덩어리 수요라면 실제 요구 사건 시계열을 사용한다. 수요/리드타임의 단위가 달력일인지 가동일인지 통일한다. 강의 출처: 위 MIT CTL.SC1x; 다단계 보호기간 근거 https://doi.org/10.1287/msom.2.1.68.23267 .

단일 기간 초과 단가 c_e와 부족 단가 c_u가 동일한 수량당 비용으로 정의되는 newsvendor라면

\[
\min_s E[c_e(s-D)^++c_u(D-s)^+],\quad
\alpha^*=\frac{c_u}{c_e+c_u},\quad s^*=F_D^{-1}(\alpha^*).
\]

이는 모델의 조건에서의 최적 분위수이며(이산 수요는 최소 만족 분위수 사용), TAKT의 정지 비용/tick와 지각 비용/(개·tick)을 단순 대입해서는 안 된다. 우리 시스템에서는 하나의 부품 부족이 배치 전부를 막고, 트럭·다른 부품 상황에 따라 한계 부족비용이 달라진다. c_e와 c_u를 쓰려면 같은 시간창·같은 개당 단위의 한계 비용으로 환산하거나 직접 모의 실험으로 추정한다. 사이클 서비스 수준 α=P(보호기간 결품 없음)는 수량 충족률이나 작지 정시율과 다르다. 근거: Huh & Rusmevichientong (2009), https://doi.org/10.1287/moor.1080.0355 ; MIT CTL 강의 위 URL.

**프로젝트 제안:** 공장×품목×재고 위치별 W를 정하고, 보호기간 총 요구량의 분위수를 계산한다. R은 실제 배차 검토 간격만이 아니라 그 정책에서 다음 실행 가능한 보충 기회까지의 계획 간격을 포함하도록 정하되, L에 이미 포함된 대기는 재차 더하지 않는다. 차량 할당 대기, 상차, 이동, 하차, 수령 검사, 공급원 재고 위험을 계측한다. 목표 S를 재고 포지션으로 정의했다면 보호기간 수요를 넣고, 별도로 도착시점의 on-hand 안전버퍼를 정의할 경우 같은 L 수요를 두 번 더하지 않는다. 목표일수는 S/μ로 표시할 수 있으나 실제 현장 측정값인 것처럼 쓰지 않는다.

### B5. 단계별 목표: 설치재고와 echelon inventory를 혼동하지 않기

Clark & Scarf (1960), Management Science 6(4), 475–490, https://doi.org/10.1287/mnsc.6.4.475 은 다단계 직렬 재고에서 상류 가용성이 하류 보충시간을 결정한다는 문제를 이론적으로 다뤘다. Rosling (1989), Operations Research 37(4), 565–579, https://doi.org/10.1287/opre.37.4.565 은 비례 생산·보유비와 long-run balance 초기 조건을 갖는 조립 시스템의 정책 구조를 분석한다. Parker & Kapuscinski (2004), Operations Research 52(5), 739–755, https://doi.org/10.1287/opre.1040.0131 은 하류 용량이 더 작은 특정 2단계 용량제약 시스템에서 수정 echelon base-stock의 최적성을 보인다. 이 정리들을 일반 자동차 물류망의 다품목·공유 차량·도크·배치·유한기간 최적성으로 확대할 수 없다.

설치재고(installation stock)는 해당 위치의 재고다. 동일품목 1:1 단일 흐름 직렬망에서 echelon 포지션은 해당 단계와 모든 하류의 실물/내부 운송 중 재고를 포함하고 최종 외부 미충족 요구를 차감한 뒤, 해당 단계 외부에서 유입될 이미 주문한 수량을 더하는 개념이다.

\[
EP_i=\sum_{j\in E_i}I_j+\sum_{e\in E_i^{internal}} Transit_e - B_{end}+O_i^{external}.
\]

E_i는 i 및 하류 위치 집합이다. 동일 물량을 두 항목에 중복 계상하지 않고, 최종 고객 미충족은 한 번만 차감한다. 재고 포지션의 echelon 정의 및 구현 예: https://stockpyl.readthedocs.io/en/stable/_modules/stockpyl/policy.html .

같은 echelon 안에서 물건을 이동시키면 해당 echelon의 전체 합계는 변하지 않을 수 있지만, 하류 설치재고와 도착시간, 생산 가능성은 바뀐다. 따라서 총 echelon deficit만으로 트럭 가치를 정의할 수 없다(정의에서 도출). 다품목 BOM에서 원자재 개수와 완제품 개수를 합산하는 것은 차원이 다르므로 금지한다. 특정 품목/출력 환산의 공통 단위를 정해도 한 부품이 여러 제품에 쓰이거나 수율이 다르면 중복 할당 문제가 남는다. 우선 설치재고 및 시간별 요구량, BOM 공동가용성으로 구현하고 echelon은 직렬 단순화 판에서 별도로 검증한다.

#### B5-1. Guaranteed-service model(GSM): 다단계 안전재고의 배치

Graves & Willems (2000), Manufacturing & Service Operations Management 2(1), 68–83, https://doi.org/10.1287/msom.2.1.68.23267 ; 저자 공개 전문 https://seanwillems.com/wp-content/uploads/2020/09/Graves_Willems_MSOM_v2N1Winter2000.pdf (식 4–8, 최적화 P).

각 단계 j의 자체 조달/생산시간 T_j, 상류 서비스로 인한 inbound service time SI_j, 하류에 보장하는 outbound service time S_j^{svc}를 둔다. 이들은 일 또는 공통 기간이다.

\[
\tau_j=SI_j+T_j-S_j^{svc}\ge0,\quad
SI_j\ge S_i^{svc}\quad \forall (i,j)\in A.
\]

\[
B_j^{base}=D_j^{bound}(\tau_j),
\quad SS_j=E[I_j]=D_j^{bound}(\tau_j)-\mu_j\tau_j .
\]

D_j^{bound}(τ)는 τ기간 수요 상한(개), μ_j는 기간당 평균 수요다. 예컨대 D_j^{bound}(τ)=μ_jτ+k_jσ_j√τ 형태를 쓰면 안전재고는 k_jσ_j√τ다. 주의: 이 형태를 물리적으로 절대로 초과되지 않는 상한이라고 해석할 수 있는지는 별도 가정이다. 원 논문 역시 bounded demand 가정이 논쟁적임을 밝히며 초과 수요는 특급운송·대체생산 등 별도 조치로 대응한다고 설명한다.

\[
\min_{SI,S^{svc}}\sum_j h_j SS_j
\]

제약은 위 관계 및 최종 고객 서비스시간 상한, 기간의 비음수/정수 조건이다. h_j는 단계별 재고보유 단가다. 논문은 주기검토 base-stock, 수요 상한, 서비스시간 보장, spanning-tree 구조를 사용하며 Eastman Kodak 사례를 부분 검증으로 제시한다. 공유 차량의 혼잡을 내생적으로 해결하거나 지각·정지까지 직접 최소화하는 논문은 아니다.

**우리 판의 적용:** 조립 직전, 부품 생산 전 투입재, 부품 생산 후 완제품을 서로 다른 단계로 분리한다. 특히 현재 재고가 단일 plant×item 수치인 엔진에서는 원재료와 완제품 품목 또는 실제 입출력 위치로 단계 ID를 정의하되, 물리적 로트 식별이 없는 상태에서 실재하지 않는 로트 추적을 가정하지 않는다. 실제 공급시간이 보장되지 않으면 GSM 값은 초기 후보 또는 하한/비교 기준이며, 현행 엔진의 보장되지 않는 리드타임을 시뮬레이션으로 검증해야 한다.

#### B5-2. Kanban/JIT: 단계별 보충 간격과 컨테이너 수

Sugimori, Kusunoki, Cho & Uchikawa (1977), International Journal of Production Research 15(6), 553–564, https://doi.org/10.1080/00207547708943149 ; 공개 PDF https://www.tandfonline.com/doi/pdf/10.1080/00207547708943149?download=true , 원문의 kanban 수 식:

\[
n=\left\lceil\frac{D(T_w+T_p)(1+\alpha_K)}{a}\right\rceil .
\]

D는 다음 공정의 평준화 요구율(개/시간), T_w는 kanban 대기, T_p는 처리시간(시간), a는 용기 용량(개/용기), α_K는 정책적 여유(무차원). 원문의 실수식에 실제 용기 수 올림을 추가한 것은 구현 제안이다. 상류의 실제 검열된 출고율이 아니라 후속 공정의 평준화 요구량이라는 점이 중요하다. 1977년 Toyota 운용 설명에서 용기 용량은 일일 요구량의 10% 이하, 정책적 여유도 10% 이하라고 기술한다. 이는 당시 특정 시스템의 기술이며 보편적 현재 자동차 물류 규칙은 아니다. Toyota 공식 기업사 역시 JIT와 kanban을 연결한다. https://www.toyota-global.com/company/history_of_toyota/75years/text/entering_the_automotive_business/chapter1/section4/item4.html .

### B6. 보충 부족량과 실제 배송의 가치

#### B6-1. 1차 후보 점수: 목표 부족의 감소

제안: 주문용 포지션 부족과 배송용 시간축 부족을 따로 계산한다.

\[
G^{order}_{ik}=(S_{ik}-P_{ik})^+ .
\]

이미 확정되어 이동 중인 물건을 앞으로 보내는 후보인 경우 P가 불변일 수 있다. 이때 G_order가 작더라도 빠른 도착이 큰 가치를 가질 수 있으므로 후보 A의 ETA를 시간축에서 비교한다.

\[
N^a_{ik}(t,u)=N^0_{ik}(t,u)+q_{a,ik}\mathbf1_{\eta_a\le u},
\]
\[
G^0_{ik}(u)=(M_{ik}(u)-N^0_{ik}(t,u))^+,\quad
G^a_{ik}(u)=(M_{ik}(u)-N^a_{ik}(t,u))^+ .
\]

M은 해당 시점의 목표 순재고/안전 버퍼(개)로, 주문용 S와 혼동하지 않는다. 이 비교에서 후보 수량은 기존 예정 입고에 들어 있지 않다고 가정한다. 기존 예정 입고를 앞당기는 경우 기존 eta의 입고를 빼고 새 eta에 더한다. 후보 배송으로 출발지 재고도 감소시킨다.

비용과 구별하는 진단 지표로, 고정 비교 창 H의 부족 면적 감소:

\[
V^{gap}_a=
\sum_{i,k}\sum_{u=t}^{t+H}
\omega_{ik,u}(G^0_{ik}(u)-G^a_{ik}(u))\Delta t .
\]

ω를 무차원으로 쓰면 개·tick에 해당하며 서로 다른 품목의 물량을 무의미하게 합산하지 않도록 정규화하거나 품목별 벡터로 출력한다. 화폐 단위의 가중치를 쓰려면 ω가 비용/(개·tick)이어야 하고, 실제 한계비와 별도 교정·검증이 필요하다. 후보별 예상 부족 감소, 최초 부족시점과 ETA 사이 여유, 목표 미달률, 초과 재고, 증분 차량 점유를 같이 보존한다. 소진 위험이 실제 공급시간보다 가까우면 우선 후보로 만들되, 이미 늦었더라도 이후 누적 정지 해소 가치가 남을 수 있다.

위 공식은 본 프로젝트용 휴리스틱 제안이며 SAP 커버리지 및 시간축 순재고 계산, IRP에서의 보충 수량·배송 경로의 공동 결정이 출발점이다. https://help.sap.com/docs/SAP_ERP/85d3fce10e264972a0155c8b46ecf93b/87aace5314894208e10000000a174cb4.html?locale=en-US&version=LATEST ; https://doi.org/10.1287/trsc.1060.0188 .

#### B6-2. 부품 공동가용성과 상류 배송 전파

동일 배치를 반복 생산하는 단순 시점에서, 즉시 생산 가능한 완전 키트 수의 상한:

\[
K_j(u)=\min_{k:b_{kj}>0}\left\lfloor\frac{I_{ik}^{usable}(u)}{b_{kj}m_j}\right\rfloor.
\]

b_kj는 제품 1개당 자재 필요량, m_j는 배치당 산출 수량이다. K_j는 배치 수이며, 라인 가동·수요·용량이 없으면 실제 시작 수는 더 작다. 후보 a의 자재 공급 이후 계산한 K_j^a와 기존 K_j^0의 차이는 단일 생산품 즉시 배치 가용성의 진단이다. 여러 생산품의 공유 부품에 각 K를 더하면 과대평가한다. 실제 시작 순서대로 자재를 배정해야 한다.

상류 부품 공장 i에 원재료를 공급한 가치가 조립 공장 l에서 나타나기 위한 조건은 적어도 (1) 모든 원재료 충족, (2) 상류 생산 시작 가능, (3) 가공 완료, (4) 완제품이 올바른 목적지에 배정됨, (5) 후속 운송 및 입고, (6) 조립의 다른 모든 투입품과 생산 슬롯 충족이다. 단순 결정론적 예상 전달시각은

\[
eta_{down}\ge eta_a+\text{상류 생산 대기}+\text{가공시간}+\text{후속 운송·도크 시간}.
\]

이는 이벤트의 선후관계에서 유도한 하한이며 실제 소요시간 추정치가 아니다. 따라서 단순히 상류 원재료 q에 조립 정지 단가를 곱하거나 여러 품목에 동일 정지비를 각각 전액 부여하지 않는다. 조립 모델의 이론 근거: Rosling (1989), https://doi.org/10.1287/opre.37.4.565 ; Graves & Willems (2000), https://doi.org/10.1287/msom.2.1.68.23267 .

간단한 인공 예: 조립 A·B 각 1개가 있어야 한 제품을 생산하고 A=B=0이면 A만 1개 보충해도 즉시 완전 키트 수는 0이다. B도 함께 공급하면 1이 된다. 반대로 이미 B가 1개라면 A의 한계 키트 가치가 1이다. 둘을 묶으면 개별 합보다 클 수 있고, 동일 정지비를 두 배송이 중복 청구할 수도 있다. 이 예시는 배치 조건으로부터의 수학적 도출이며 현장 측정치가 아니다.

#### B6-3. 최종 순위: do-versus-hold 한계 비용

**본 프로젝트의 핵심 제안.** 동일 스냅샷에서 후보 a를 실행하는 분기와, 해당 차량을 보류하거나 현실적인 대체 배차를 선택하는 분기를 비교한다. 분기 후 다른 차량·작지·정책의 처리 규칙은 동일하게 한다. 차이는 지정한 행동만이며 후보 평가 창 H와 잔존가치 규약은 양쪽 동일하다.

\[
V^{net}_a(t)=E[J^{hold}_{t,H}-J^{do(a)}_{t,H}\mid\mathcal F_t].
\]

\[
J_{t,H}=C_{stop}+C_{late}^{accrued}+C_{truck}+C_{holding}+\Psi(s_{t+H}).
\]

Ψ는 창 종료 잔여 미처리 작업·부족 위험을 가치화하는 함수로, 장부에 이미 발생한 지각을 재가산하지 않는다. 검증 전에는 Ψ=0인 유한기간 내 비교와 공통 후속 정책을 통한 추가 관측을 함께 보고한다. H는 최소한 후보가 상류 생산 및 하류 전달로 영향을 줄 수 있는 시간창을 포함해야 한다. 전체 판 종료가 더 가까우면 주 분석은 종료시점까지 하고 공통 tail 분석은 별도 보고한다. Ψ의 수치 및 최적 H: not found. 프로젝트 데이터로 검증해야 한다.

정지 비용은 실제 판정 규칙을 사용한다.

\[
C_{stop}=\sum_{u=t}^{t+H-1}\sum_i w_i\,\mathbf1[\text{수요 존재, 라인 가용, 자재 부족으로 시작 불가}].
\]

엔진의 원래 정지 플래그가 다르면 그 정의를 우선 정확히 기록하고 별도 계측한다. holding과 차량비는 기존 장부의 증분으로 계산하며 고정 비용과 이미 발생한 sunk cost를 재차 차감하지 않는다. 배차 계획의 가치가 양수이면 정의한 대안보다 기대 비용이 감소한다. 시간당 점수가 필요하면 증분 차량 점유시간 Δτ_a>0에서 V_net/Δτ_a를 보조 지표로 사용할 수 있으나, 다중 차량과 묶음 배차에서는 이 비율의 탐욕 순위가 전역 최적을 보장하지 않는다. 동일 시점에 여러 대를 선택할 경우 한 대를 할당한 후 나머지 후보의 공유 자원과 입고 예정량을 갱신한다.

문헌의 관련성: Campbell & Savelsbergh (2004), Transportation Science 38(4), 488–502, https://doi.org/10.1287/trsc.1030.0054 는 배송 일정과 경로의 분해 휴리스틱을 제시한다. Archetti et al. (2007), 위 Transportation Science 논문 https://doi.org/10.1287/trsc.1060.0188 는 정해진 차량 용량과 재고 상한, 결품 금지 조건에서 order-up-to 및 완화 정책을 비교한다. Lawson & Porteus (2000), Operations Research 48(6), 878–893, https://doi.org/10.1287/opre.48.6.878.12399 는 특정 직렬 다단계 모델에서 expediting을 포함하는 정책을 분석한다. 우리 비용함수와 스냅샷 비교식은 이들 논문에 그대로 실린 식이 아니라 본 연구의 설계 제안이다.

### B7. 종료 시점 지각비용의 검열과 방지

사용자가 정의한 원래 장부는 완료된 작지의 지각비만 청구한다. 닫힌 작지의 완료시각 c_o, 판 종료 T, 지각단가 r_o, 작지 수량 Q_o, due_o에 대해 원 장부는

\[
C_{late}^{close}(T)=\sum_{o:c_o\le T} r_oQ_o(c_o-due_o)^+ .
\]

미완료 작지는 비용이 0이 되는 결함 가능성이 정의상 존재한다. 별도 평가용 수정 장부를 다음과 같이 정의한다.

\[
\tilde c_o(T)=
\begin{cases}
c_o & c_o\le T,\\
T & \text{T에서 미완료}.
\end{cases}
\qquad
C_{late}^{accrued}(T)=\sum_{o\in\mathcal O_T}r_oQ_o(\tilde c_o(T)-due_o)^+ .
\]

작지 전체가 닫힐 때 총 수량에 지각비를 부여한다는 원 정의에 맞춘 것으로, 부분 완료마다 비용이 달라지는 별도 모델은 채택하지 않았다. O_T는 시각 T까지 발행된 유효한 평가 대상 작지 집합이다. 기한 전 열린 작업에는 비용 0, 기한 후 열린 작업에는 T까지 누적 지각비를 부여한다. 유한기간 이후 실제 최종 지각비의 추정이 아니라 T까지의 발생분이다.

동일한 비용을 틱별로 부과할 때는 due_o부터 min(c_o,T) 직전까지의 열린 구간에 r_oQ_o를 부과하도록 엔진의 완료·납기 이벤트 순서와 경계를 맞춘다. 시작 t의 과거 누적비는 양쪽에 이미 발생했으므로 비교 창의 증분만 쓴다. 원 장부는 기존 결과와 비교하기 위해 병기하고, 변경 장부만을 선택적으로 사용해 기존 결과를 좋게 만들지 않는다.

검증용 산술 예: 기한 100, 종료 200, r=1, Q=1, 완료 150인 정책은 원 장부 50, 끝까지 미완료인 정책은 원 장부 0이다. 수정 장부에서는 각각 50과 100이다. 주어진 장부 정의에서 직접 계산된 인공 사례다. 이 보정은 다른 연구 질문의 결과를 미리 확정하는 것이 아니며, 본 연구에 필요한 평가 계약상의 편향을 방지하는 조치다. 추가로 T 이후 동일 정책의 tail 실행을 비교하면 열린 주문의 향후 부담을 점검할 수 있다. 단, tail에서도 미래 수요를 어떻게 발생시킬지 사전에 고정해야 하고 무한정 지속하지 않는다.

## C. 공개 수치, 운용 조건 및 이전 가능성

### C1. 문헌과 현장에서 실제로 보고된 숫자

아래 수치를 구분해야 한다. (i) 실제 재고의 평균 관측치, (ii) 목표 버퍼, (iii) 리드타임·call-off, (iv) 공식 설명용 예시, (v) 제안하는 실험 범위는 서로 다른 종류다. 숫자가 유사하더라도 정의 및 분모가 다른 경우 합산하거나 직접 변환할 수 없다.

| 자료/근거 수준 | 보고 수치 | 조건 및 이전 제한 | 출처 URL |
|---|---|---|---|
| Sugimori et al., 1977, IJPR 15(6), Toyota 직원의 TPS 원 논문 | 용기 용량은 일일 요구량의 10% 이하, 정책 여유 α_K는 10% 이하 | 당시 Toyota kanban 운영의 설계 설명. 안정화된 공정, 평준화 및 리드타임 개선이라는 전제. 모든 현대 OEM의 안전재고 10%를 의미하지 않음. | https://www.tandfonline.com/doi/pdf/10.1080/00207547708943149?download=true |
| SAP ERP, 공식 계산 예시 | 평균 요구 15개/일; 최소 3일, 목표 5일, 최대 7일 | 설정법을 설명하는 예시일 뿐 공장 통계나 권고 목표 아님. | https://help.sap.com/docs/SAP_ERP_SPV/85d3fce10e264972a0155c8b46ecf93b/4dacce5314894208e10000000a174cb4.html |
| SAP S/4HANA Cloud 공식 예시 | 안전 DOS 1일, 목표 DOS 2일, 요구 110이면 안전량 110·목표량 220개 | 해당 날짜 요구량을 곱하는 시간의존적 버퍼 계산 예시. 일반적인 자동차 설정 범위 아님. | https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/93ce499f81a14233a986e0fd1e9e60a9.html |
| Lieberman, Demeester & Rivas, 1995 초고/1996 MIT Japan Program Working Paper, Inventory Reduction in the Japanese Automotive Sector, 1965–1991 | 1991년경 Toyota 계열 공급사 완제품 재고 약 3일, Toyota 조립사 원자재 약 1일, 합계 약 4일; Nissan 계열 공급사 약 4일, 조립사 약 3일, 합계 약 7일; 독립 공급사 완제품 약 1주 | 역사적 회계자료 기반, 52개 일본 자동차 기업 표본. 기업간 완충재고를 나타내며 특정 부품의 공정 투입재 목표일수가 아님. Toyota 공급사는 다른 조립사에도 납품하므로 그룹별 추정에 한계가 있음. | https://dspace.mit.edu/entities/publication/48dd6df6-a730-4907-a1f5-ec26c3fdf00f ; https://www.academia.edu/56294378/Inventory_reduction_in_the_Japanese_automotive_sector_1965_1991 ; https://www.academia.edu/20476978/Inventory_Reduction_in_the_Japanese_Automotive_Sector_1965_1991 |
| 같은 역사적 연구 | Toyota의 재공품 수준은 1960년대 중반 약 3일에서 1970년대 말 약 1일로 하락; 조립사의 평균 원자재 재고 약 반 주 | WIP/원자재는 구별. 회계 재고 대비 흐름으로 계산된 역사적 지표이며 실시간 개별 SKU의 가용재고와 다름. | https://www.academia.edu/20476978/Inventory_Reduction_in_the_Japanese_Automotive_Sector_1965_1991 ; https://dspace.mit.edu/entities/publication/7f0a452a-8296-4835-ab5d-d06d75e8d750 |
| BMW Spartanburg, Automotive Logistics의 BMW 자재관리 책임자 Julia Fuchs 등 현장 인터뷰/취재 | 약 50 km 이내 JIS 공급자에 대해 공장 내 약 3시간 재고, line-side call-off 약 3–8시간, 트럭 안 약 1–2시간분, sequenced parts 평균 end-to-end 커버리지 약 18시간; JIT 공급사 거리 최대 약 500 miles, 공장에 하루 최대 1일분 JIT 입고 | BMW 공식 실측 데이터셋은 아니고 전문 매체의 직접 인터뷰/현장 취재. JIS와 JIT의 운용 차이, 지리적 범위, 공장 내/운송 중/공급사 재고 구분이 중요. 18시간을 상류 투입재 단독의 목표로 사용하면 안 됨. | https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| 같은 Spartanburg 취재 | JIS 업체에 매일 갱신되는 10일 BOM 계획 제공, 특정 axle 사례는 조립 신호 후 약 4시간에 제작·배송 | 10일은 계획 가시성 범위이지 재고량이 아님. 4시간은 특정 부품 call-off 사례이지 모든 공급사의 리드타임이 아님. | https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| BMW Spartanburg 공식 공장 자료 | 약 600개 이상 공급사, 하루 약 1,300 트럭 적재분 및 약 700만 부품 유입 | 공장 규모 및 복합 물류 설명. 특정 투입 부품 목표 DOC나 안전계수는 공개되어 있지 않음. | https://www.bmwgroup-werke.com/spartanburg/en.html |

BMW Spartanburg의 3시간은 달력일 0.125일, 18시간은 0.75일, 1–2시간은 약 0.0417–0.0833일, 3–8시간은 0.125–0.3333일로 단순 환산할 수 있다. 단, 원 자료의 재고가 소비율 기준으로 계산된 시간이라면 24시간 균일 소모를 가정할 수 없으므로 이를 달력일당 요구량에 곱해 실제 재고 개수로 바꾸는 것은 부적절할 수 있다. 원 수치의 상세 교대조별 분모와 공장별 SKU 원자료: not found. BMW 출처는 위 인터뷰 URL.

중요한 반대 근거: 자동차 완성차 딜러 재고일수를 가져오면 다른 지표를 섞게 된다. Cachon & Olivares (2010), Management Science 56(1), 202–216, https://doi.org/10.1287/mnsc.1090.1095 는 미국 판매망 완성차 재고를 대상으로 하는 연구다. 이를 상류 공장 인바운드 자재 보충 기준으로 쓰지 않는다.

### C2. 지정 공장별 근거 공백

| 판 모티브 | 확인할 수 있는 외부 근거 | 실제 단계별 목표 DOC·리드타임 분포 |
|---|---|---|
| BMW Leipzig / Regensburg | BMW Regensburg 공식 JIT/JIS 공장내 운송 소개: https://newsroom.bmwgroup.com/global/intelligently-connected-factory-bmw-group-plant-regensburg-drives-digitalisation-and-automation-of-logistics-with-cloud-based-traffic-control-system ; Leipzig의 JIS sequencing 설명: https://www.bmwgroup.com/en/news/general/2026/humanoid-robot-in-leipzig.html | 상류 공장×품목 투입재/완제품 각각의 수치: not found |
| Škoda Mladá Boleslav | 특정 품목별 목표를 뒷받침할 원자료 not found | not found |
| Toyota-area Mikawa | Toyota 공식 TPS 역사 https://www.toyota-global.com/company/history_of_toyota/75years/data/automotive_business/production/system/change.html ; 위 1977·1995 역사 연구 | 현행 Mikawa 개별 공장의 목표일수·검열 보정 계수: not found |
| Hyundai Asan | 개별 부품의 원재료/완제품 목표일수 및 결품 시계열 원자료 not found | not found |
| BMW Spartanburg | 공식 공장 페이지 및 전문 매체 현장 인터뷰에서 JIS/JIT 재고 시간 사례 | 특정 공급사의 원재료 SKU별 목표, 분포 및 안전계수: not found |

따라서 "상류 2일, 조립 0.5일" 등 보편적 최적값을 정하는 것은 문헌으로 정당화되지 않는다. 부품별 공급주기, 차량 공유, 생산능력, 거리 및 수요변동을 먼저 측정한다. 역사적 관측치와 SAP 예시는 운영 논리를 확인하는 근거 또는 민감도 탐색 참고값이지 정확한 TAKT 매개변수는 아니다.

### C3. 프로젝트에서 설정할 수치: 추정이 아닌 검증용 설계

아래는 외부 측정값이 아니라 사전에 선택할 실험 범위다. 확정 정책의 리드타임과 검토 간격을 사용해 기준 보호기간 W_0=L+R을 얻는다. 이후 목표 보호기간 배율 γ∈{0.5, 1, 2} 및 보호기간 수요 분위수 α∈{0.90, 0.95, 0.99}를 후보로 설정하는 것을 제안한다. 필요한 경우 이 후보는 기존 판정 계약에 맞게 개발 데이터에서 조정하고 보류판에서는 변경하지 않는다. 이 숫자는 실제 OEM 권고나 이론이 보장하는 값이 아니다. 최적 γ, α 및 단계별 운송 지연의 실측 분포: not found.

| 단계 | 기본 보호기간의 구성(제안) | 부가 위험/제약 |
|---|---|---|
| 허브/공급사 출고 가능 재고 | 외부 조달 시간 + 재검토/보충 기회 | 공급원 부족, 공용 재고, 포장 |
| 상류 부품 공장 투입재 | 공급원 준비 + 다음 차량 할당 + 운송/도크 + 수령 + 재검토 간격(중복 제외) | 공동 BOM, 배치 크기, 생산 슬롯, 품목별 보관 상한 |
| 상류 부품 공장 완제품 | 보충 생산 및 공급 재개 가능 시간 + 검토 | 후속 고객의 순요구, WIP, 생산능력, 공급원 경쟁 |
| 조립 투입재 | 확정 상류 생산·출고와 운송/하역의 남은 시간 + 검토 | 완전 키트, JIS 순서, 납기, 대체 차량 |

이 분해는 GSM의 단계별 보호기간과 Toyota kanban 대기/처리시간의 프로젝트 적용이다. 출처: https://doi.org/10.1287/msom.2.1.68.23267 ; https://doi.org/10.1080/00207547708943149 .

## D. 공개 데이터·벤치마크·코드 및 사용 조건

### D1. 재고/물류/검열을 분리 검증할 공개 자료

| 자원 | 내용과 활용 | 접근 및 라이선스/한계 | 직접 URL |
|---|---|---|---|
| Sean P. Willems (2008년 권호, 2007 온라인), Data Set—Real-World Multiechelon Supply Chains Used for Inventory Optimization, M&SOM 10(1), 19–23 | 실제 사용된 38개 다단계 공급망의 네트워크와 리드타임 특성, 현실적이나 익명화·변형된 수치. 단계 목표/안전재고 최적화 외부 비교. | 저자 부록은 출처 인용 조건으로 연구자 공개, Access/Excel/XML 제공을 기술. 상업적 재배포 라이선스 명문 not found. 원본 자동차 실시간 결품 수요 아님. 실제 압축 파일 다운로드/실행은 하지 않음. | https://doi.org/10.1287/msom.1070.0176 ; https://seanwillems.com/wp-content/uploads/2020/11/Willems_MSOM_v10n1_Winter2008_Online_Appendix.pdf |
| Stockpyl, Lawrence V. Snyder (2023 인용 표기), 오픈소스 Python | 직렬 SSM, 트리 GSM, 일반 토폴로지 SSM 탐색/coordinate descent, 시뮬레이션. base-stock/설치·echelon 재고 정책 테스트 및 참조값. | MIT License. 공식 저장소, 문서 및 PyPI 공개. 우리 엔진의 트럭 운행 법규·배치 정지·작지 지각 장부를 대신하지 않음. | https://github.com/LarrySnyder/stockpyl ; https://pypi.org/project/stockpyl/ ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_meio.html ; https://stockpyl.readthedocs.io/en/stable/_modules/stockpyl/policy.html |
| Archetti et al. (2007), Transportation Science 41(3), 382–391; Coelho 공개 IRP 인스턴스 | 단일 차량/품목 IRP 사례 및 정답; 다중 차량 변형, order-up-to와 완화 정책을 재현. | 저자 사이트에서 인스턴스와 해 제공 링크를 확인. 데이터의 명시적 재배포 라이선스 not found. 실제 zip을 내려받아 검증하지 않음. 결품 금지 모델이므로 우리 결품비 장부와 다름. | https://doi.org/10.1287/trsc.1060.0188 ; https://www.leandro-coelho.com/instances/inventory-routing/ |
| Two-echelon inventory-routing problem with fleet management, Coelho 연구 페이지 | 2단계 차량 운영 포함 인스턴스와 결과 파일 링크. 차량·다단계 제약 모듈의 테스트 후보. | 공개 zip/xls 링크, 라이선스 명문 not found. 파일을 직접 실행·열어 수치를 확인하지 않음. | https://www.leandro-coelho.com/two-echelon-inventory-routing-problem-with-fleet-management/ |
| Wang, Gu, Long, Li, Shen, Fu, Zhou & Jiang (2025), FreshRetailNet-50K, arXiv preprint | 50,000 점포×제품 시계열, 898개 점포, 18개 도시, 시간대별 판매와 결품 표시, 약 20% 결품 관측(데이터 카드). 검열 데이터 추정 알고리즘에 외부 통제 시험. | CC BY 4.0, 출처 표시 조건. 논문은 SKU 863개, 데이터 카드는 865개로 차이가 있어 버전별 실제 집계 필요. 판매량은 정규화되었고 진짜 결품 중 수요가 직접 측정된 것은 아님. 자동차 제조 수요 계수 이전 불가. | https://arxiv.org/abs/2505.16319 ; https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K ; https://creativecommons.org/licenses/by/4.0/legalcode |

FreshRetailNet 논문에서 저자들은 2단계 수요 복구 후 예측의 정확도 개선 2.73%, 수요 과소추정 편향 7.37%에서 거의 0으로 줄어드는 결과를 보고한다. 이 숫자는 저자 실험의 주장이고 독립 재현 및 TAKT 비용 개선의 증거가 아니다. 본 연구에서는 데이터 카드의 hours_sale, hours_stock_status 및 외생 변수와 정상 관측을 이용해 검열 복구 모형의 기술적 검증만 한다. 정규화된 판매 단위는 실제 부품 개수로 환산하지 않는다. 출처: https://arxiv.org/abs/2505.16319 ; https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K .

**직접적인 완전 공개 기준 데이터의 상태:** BMW/Škoda/Toyota/Hyundai 특정 공장에 대해 품목별 실제 소비량, 자재 부족 플래그, 공개 당시 작업 지시/BOM, 확정 입고 ETA, 잠재 수요 정답, 상·하류 연계, 트럭 경로 및 비용을 동일 시간축으로 가진 공개 자료: not found. 따라서 위 자료들은 각기 다른 요소 검증용이며 전체 모형의 현장 정확도 증거로 합치지 않는다.

### D2. Stockpyl 단위 검증 예

공식 문서의 base-stock 코드 예시는 목표 60, 재고 포지션 52.5에 주문량 7.5다. 부품은 정수 포장단위라면 별도 반올림 및 수량 제한이 필요하다. 이 예시의 소수 수량은 소프트웨어 수학 테스트일 뿐 실제 자동차 부품 정책의 측정치가 아니다. 문서: https://stockpyl.readthedocs.io/en/stable/_modules/stockpyl/policy.html .

    from stockpyl.policy import Policy
    p = Policy(type="BS", base_stock_level=60)
    assert p.get_order_quantity(inventory_position=52.5) == 7.5
    assert p.get_order_quantity(inventory_position=65) == 0

직렬/트리 모형에서는 공식 문서에 있는 예제 인스턴스를 고정 버전으로 불러와 참조 base-stock, 비용 및 서비스시간을 구한다. 먼저 우리 엔진을 동일 가정(외부 수요, 단일 품목, 차량 병목 없음, 같은 이벤트 순서)으로 축소한 뒤 비교한다. 참조와 일치하지 않으면 보충 점수의 개선율을 논하기 전에 이벤트·단위·미처리 수요·파이프라인 재고 정의를 점검한다. 출처: https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_meio.html . 이 코드는 제안된 재현 절차이며 이번 조사에서 실행하지 않았다.

## E. 우리 시뮬레이터의 재현 가능 검증 계획

### E1. 연구 가설, 비교 팔 및 사전등록

H1(계측): 공급제약이 발생한 정상 수요 구간에서 실제 소비량 기반 예측은 잠재 요구를 과소추정할 수 있고, 작지/BOM 보정이 그 오차를 줄인다.

H2(정책): 같은 차량·초기 상태·공개 정보·외부 수요에서 보정된 커버리지를 사용하면 원시 소비량 기반 정책보다 상류 결품과 미처리 요구가 줄어들며, 전역 비용과 정시율 개선 가능성이 있다.

H3(전역 가치): 단계별 커버리지 후보 추리기 후 do-versus-hold 한계 비용으로 순위를 매기는 방식이 목표 부족만을 우선하는 방식보다 경제·서비스 계약에서 우수하다.

모두 시험할 가설이며 확인된 효과가 아니다. 기본 근거는 검열 수요 연구 https://doi.org/10.1287/moor.1080.0355 , 다단계 모델 https://doi.org/10.1287/msom.2.1.68.23267 , IRP https://doi.org/10.1287/trsc.1060.0188 이다.

| 팔 | 차이점 | 목적 |
|---|---|---|
| P0 | 현재 실제 사용 중인 배차 규칙 그대로, 커밋/설정/시드 고정 | 실사용 기준 |
| P1 | 동일한 후보·차량·선정 로직에 과거 실제 소비량 분모, 단일 기존 또는 공통 DOC 목표 | 검열 미보정 비교 |
| P2 | P1에서 수요 분모만 작지/BOM 기반 잠재 요구로 교체 | 검열 보정 효과 분리 |
| P3 | P2에 단계별 L+R 보호기간·수요 분위수, 예정 입고 ETA 반영 | 목표 산정 및 시계열 효과 |
| P4 | P3의 후보에서 실제 비용 차이(보류 대비 실행)로 선택 | 상류→하류 전역 한계 가치 |
| O | 사전 생성 미래 진짜 수요를 아는 별도 오라클 | 추정 가능 개선 여지 진단; 배포·승격 후보 아님 |

P0의 현재 사용 규칙과 원시 소비량 분모가 동일하면 P1을 중복 팔로 생략할 수 있다. 현재 배차 점수의 정확한 코드 식은 이번 조사에서 직접 열어 확인하지 않았으므로 not found로 둔다. P0와 P1이 다르면 둘 다 남긴다. 동일 후보 수 제한·계산 시간 예산을 사용하고, P4의 추가 계산 시간을 별도 KPI로 기록한다. P3와 P4에서 후보를 지나치게 줄이면 공동 보완 배송을 놓칠 수 있으므로 소진위험과 BOM에서 도출한 묶음 후보의 포함률을 측정한다. 후보 수는 상위 n개를 근거 없이 고정하는 대신 실제 시간 예산·위험도와 정해진 생성 규칙으로 제한하고 그 규칙을 실험 전에 동결한다.

### E2. 데이터 분리 및 판별 계약

프로젝트에 아직 봉인된 시드 목록이나 사용자 승인 수치 계약이 제공되지 않았으므로 아래는 명시적인 신규 실험 설계안이다. 기존 공식 판정 계약이 있으면 우선 적용하고, 개발 결과를 본 뒤 허용 오차를 바꾸지 않는다.

| 집합 | 판/시드(제안) | 용도 |
|---|---|---|
| 개발 | EU-LEIPZIG, seed 1001–1030 | 정상/결품 구간의 보정기 학습, 목표 후보 γ·α 선택, ETA 오차 측정 |
| 내부 보류 | EU-LEIPZIG, seed 2001–2030 | 새로운 시드에서 같은 판 일반화, 파라미터 고정 |
| 외부 보류 | Škoda Mladá Boleslav 모티브 판, seed 3001–3030 | 지리·네트워크 변경에 대한 전이 검증 |
| 선택적 추가 검증 | Mikawa 또는 Asan 또는 Spartanburg 모티브 판에 사전 지정한 별도 시드 | 적용 범위 검토; 결과 확인 후 유리한 판만 골라 결론내리지 않음 |

각 집합 30짝은 제안된 계획 수치이며 통계적 충분성이 입증된 수가 아니다. 사전 파일럿 짝 차이의 표준편차 s_d와 허용 반폭 e에 대해 대략 n≈(z_{1-α/2}s_d/e)^2로 필요한 표본 수를 계획하고 독립 파일럿으로 조정할 수 있다(정규 근사에서의 반폭 공식 변형). 보류 세트를 열고 표본 크기·임계치를 자의적으로 조정하지 않는다.

동일 시드뿐 아니라 외생 수요·기상/이동시간 충격·고장 등 원천별 RNG 스트림 또는 사건 키를 고정한다. 분기마다 발생하는 이벤트 수가 다를 수 있으므로 단일 RNG 호출 순서가 바뀌어 서로 다른 수요가 생성되는 것을 방지한다. 키 예: (board,seed,source,entity,exogenous_event_id). 정책으로 인해 내생적으로 발생/사라지는 이벤트는 강제로 같게 만들지 않는다. 공통 난수 기법은 짝 차이의 분산을 줄일 수 있지만 항상 유리한 것은 아니다. Glasserman & Yao (1992), Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 ; 대학 공개 소개 https://business.columbia.edu/faculty/research/some-guidelines-and-guarantees-common-random-numbers ; Yang & Nelson (1991), Operations Research 39(4), 583–591, https://doi.org/10.1287/opre.39.4.583 .

초기재고, 차량 수, 합법 운행/휴식, 수요 공개 시각, 생산능력, 원가율, 도크 제약, 판 종료, 대안 정의, 코드 및 모델 해시를 고정한다. 정책별 초기재고를 목표 S에 맞춰 무료로 증가시키지 않는다. 초기 분포를 바꾼 별도 실험은 공통 초기재고로 반복하고 초기 투자/재고비를 포함한다.

### E3. 필수 결정론 테스트와 인공 반례

모든 수치는 독립 검증용 인공 fixture다. 문헌 수치를 추정한 것이 아니며 기대 결과는 위 모델 정의로부터 계산된다.

| ID | 입력 및 사건 | 기대 결과/실패 기준 |
|---|---|---|
| U1 | 4시간 동안 생산 계획 10개/h, 2시간 생산 후 2시간 자재 부족, 총 실제 소비 20개; 잠재 신규 계획 40개, 미처리 20개 | 관측률 5개/h, 잠재율 10개/h, 미처리 요구 20개. 0 소비를 0 요구로 처리하면 실패. |
| U2 | 동일한 10개 요구 ID가 100틱 동안 반복 결품으로 관측 | 자재 미충족 10개, 추가 정지비 100틱×w_i(다른 정지조건이 모두 성립할 때). 1,000개 요구로 늘리면 실패. |
| U3 | 현재고 40, 입고 100은 t+12, 매틱 10개 신규 요구; 처음 소비는 t+1; 입고는 그 틱 소비 전 | 처음 부족 t+5. 총 포지션 140만 보고 12틱까지 안전하다고 판단하면 실패. |
| U4 | A 1, B 0, A/B 각 1 필요, 추가 A 10개 vs B 1개 | B 1개는 즉시 1개 키트, A 추가는 즉시 키트 증가 0. A를 즉시 정지해소로 평가하면 실패. 미래 추가 A 필요성은 별도. |
| U5 | 상류에 A가 입고되어도 필수 B가 없고 H 내 B 입고가 없음 | 그 배치에서 조립으로 전파되는 생산 증분 0. A 단독으로 조립 정지비 전액을 절감했다고 기록하면 실패. |
| U6 | 동일 배송이 원래 eta=t+20에 예정, 후보로 t+5 도착으로 변경 | 전체 수량 불변, t+5부터 t+19까지만 일찍 가용. 두 ETA 모두 입고 처리하면 실패. |
| U7 | 실제로 수요가 없는 휴일 또는 취소된 작지; 최근 소비 0 | 신규 잠재 요구 0, 미래 계획도 없으면 보충 후보 no-demand. 결품 복원기가 무조건 양의 요구를 만들어내면 실패. |
| U8 | 후보는 상류 투입재 보충, 가공 20틱 및 후속 운송 30틱 이상 필요, H=10틱 | 즉시 조립 가치 0, 장기 가치 미평가 표시. H=10만 보고 영구 무가치로 처리하면 실패. |
| U9 | 작업 기한 100, 종료 200, 완료 150 vs 미완료, Q=r=1 | 기존 지각 50 vs 0, 발생분 50 vs 100. 원 장부만 사용해 미완료가 유리하면 평가 결함 확인. |
| U10 | 공급사 재고 10개를 두 후보가 각각 10개 요구 | 두 후보를 동시에 전량 채택할 수 없음. 선정 후 원천 재고/예약 갱신이 필요. |
| U11 | 미래 작업 지시가 t+50에서 처음 공개 | t의 정책 입력에서 해당 미래 실현값을 제거. 미래 시드를 읽으면 실패. |
| U12 | 초기 상태 동일, 후보 없는 no-op 복원 및 실행 | 동일 외생 이벤트, 비용 장부, 상태 해시. 차이가 나면 분기 비교 신뢰성 실패. |

### E4. 검열 보정의 독립 검증

수요 정답 d*는 결품에 의해 바뀌지 않는 인공 외생 생산계획/자재 요구 이벤트를 독립 생성하고, 실제 엔진 배차에서는 당시 공개된 정보만 노출한다. 전체 실제 네트워크에서 생산 요구가 정책에 따라 새로 생성되는 경우에는 단일 고정 d*를 강요하지 않는다. 먼저 고정 외생 작지의 요구 추정 정확도를 검증하고, 다음으로 내생 하류 생산/상류 발주가 존재하는 전역 정책 비용을 평가한다.

공개 FreshRetailNet의 정상 관측 구간에서는 인위적인 검열 임계치를 가해 숨긴 원래 관측값을 검증 정답으로 사용할 수 있다. 실제 결품 구간의 원래 잠재 수요는 직접 관측된 정답이 아니므로 동일 평가법으로 정확하다고 선언하지 않는다. 출처: https://arxiv.org/abs/2505.16319 ; https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K . 인공 검열 설계는 제안이다.

\[
Bias=\frac{\sum(\widehat d-d^*)}{\sum d^*},\quad
WAPE=\frac{\sum|\widehat d-d^*|}{\sum d^*},\quad
MAE=\frac1n\sum|\widehat d-d^*|.
\]

합은 고정한 품목×기간 평가 관측에 걸친다. Bias와 WAPE는 무차원, MAE는 품목 개수 단위다. 총 d*=0이면 비율은 NA, MAE와 허위 양의 요구 발생량을 보고한다. 품목 단위·스케일이 다르면 품목별 계산 후 사전 정한 가중 또는 macro 평균을 사용한다. 재고 부족 없는 구간, 공급 자체 부족, 타부품으로 공동 검열된 구간, 진짜 무수요, 계획 변경, 정상/정비 구간을 나눠 평가한다. 보호기간 분위수의 사후 포함률도 기록한다.

\[
Coverage_\alpha=\frac{\#\{X_W^*\le S_\alpha\}}{\#\{\text{평가 가능한 보호기간}\}}.
\]

겹치는 보호기간 표본을 독립 반복으로 취급하지 않고 판/시드 단위로 집계한다. 이는 검증 지표의 프로젝트 정의다. 서비스 개념의 근거: MIT CTL.SC1x, https://courses.edx.org/assets/courseware/v1/1aed951435b4231202cb4ff2c9b2d5b2/asset-v1%3AMITx%2BCTL.SC1x_1%2B1T2023%2Btype%40asset%2Bblock/W08_L1_ContinuousReviewPolicies_CLEAN.pdf .

### E5. 경제 및 서비스 지표와 짝 통계

1. 원 장부 total cost와 수정 지각 장부 total cost를 모두 보존한다. 주 평가 지표는 사전에 정한다.
2. 프로젝트 OTIF는 납기가 판 안인 고정 대상 작지 중 납기까지 완료한 비율이다(사용자 정의; 일반 업계 배송 OTIF와 혼동하지 않음).

\[
OTIF_p=\frac{\#\{o:0\le due_o\le T,\;c_o^{(p)}\le due_o\}}{\#\{o:0\le due_o\le T\}}.
\]

평가 대상은 공통 외생 작지 cohort를 사전에 봉인하고 미완료는 실패로 처리한다. 엔진에 정책별로 생성되는 내부 작지가 있으면 원래 OTIF와 공통 외생 cohort OTIF를 별개로 병기한다. 분모 0이면 NA. 각 정책이 계산한 due-inside 집합 크기도 표시한다.
3. 자재 결품 정지 틱 및 비용을 상류/조립별로 분리, 상류 미처리 요구량, 최초 소진 이후 회복시간, 완전 키트 수, 계획 지연된 입고, 종료시 열린 작업 수량 및 비용을 기록한다.
4. 차량 운행, 빈 이동, 가용 차량 부족, 도크 대기, 법규 위반, 초과재고, 보유비, 적재율 및 배차 계산시간을 기록한다. 이들은 새 비용과 중복 가산하지 않고 분해 지표로 쓴다.
5. 계획 가치의 검증으로 동일 상태의 후보쌍에서 추정 V_gap 또는 V_net과 실제 동일 후속정책 재실행 비용차를 비교한다. 순위 일치(예: Kendall 순위상관), 양/음 부호 일치, regret=최고 평가 가능 후보의 실현 가치−선택 후보의 실현 가치를 측정한다. 미래 실현 경로를 이용한 oracle 비교는 별도로 표시한다. 모든 후보를 재실행할 수 없다면 누락된 후보가 있다는 점을 보고한다.

짝 비교의 계산: 독립 시드 r=1,…,n에 대해 X_r=C_new,r−C_base,r(음수가 개선), 또는 상대 비용 x_r=(C_new,r−C_base,r)/C_base,r(분모 양수일 때). 평균 상대 차이와 평균 총비용 차이는 서로 다르므로 둘 다 보고하고 주 지표를 미리 고정한다.

\[
\bar X=\frac1n\sum_rX_r,\quad
s_X^2=\frac1{n-1}\sum_r(X_r-\bar X)^2,
\]
\[
CI_{95\%}=\bar X\pm t_{0.975,n-1}\frac{s_X}{\sqrt n}.
\]

OTIF는 O_r=100(OTIF_new,r−OTIF_base,r)로 정의하여 percentage point 차이에 동일한 짝 구간을 계산한다. n은 틱 수가 아니라 독립 시드 짝 수다. t 구간의 근사 가정과 차이 분포를 검사하고, 비대칭·극단값이 심하면 시드 짝 단위 bootstrap을 민감도 결과로 보고한다. 여러 후보/팔을 동시에 평가할 경우 미리 주 비교를 지정하거나 다중 비교를 보정한다. CRN 근거: Glasserman & Yao (1992), https://doi.org/10.1287/mnsc.38.6.884 ; Yang & Nelson (1991), https://doi.org/10.1287/opre.39.4.583 .

### E6. 채택, 보류, 반증 기준

프로젝트 기존 판정 계약이 미제공된 상태에서 제안하는 엄격한 기본값: 주 비교 P4 또는 사전 선택 정책 vs P0에 대해 비용 비증가와 OTIF 비감소를 평가한다. 비용·OTIF의 허용 비열등 마진 δ_C, δ_O는 실험 전에 기존 계약에서 읽거나 신규 승인 시 정한다. 아래 0 마진은 제안하는 보수적 기본값이지 사용자가 승인한 값이 아니다. 새 법규 위반·새로 영구 차단된 작지의 허용치는 기존 계약에 따른다(여기서는 0건 권고).

| 관측 결과 | 판정 |
|---|---|
| U1–U12의 보존·시간·공동가용성·비선견성 조건 중 실패 | 구현 실패; 정책 성능 채택 금지 |
| 보류판에서 P2의 검열구간 WAPE/과소 Bias가 P1보다 개선되지 않거나 진짜 무수요를 지속 과대추정 | 사용한 복원 방법의 가설 H1 반증/재설계 |
| P3가 목표를 잘 채워도 P2 대비 전역 정지·지각·비용 개선이 없고 차량 자원 경쟁을 악화 | 단계별 DOC를 배차 최종 목적함수로 쓰는 가설 기각; 후보 생성만 가능 |
| P4의 보류판 짝 비용 CI 하한이 +δ_C보다 크거나 OTIF CI 상한이 −δ_O보다 작음 | 경제/서비스 악화 확인; 승격 거부 |
| 비용 CI 상한≤δ_C, OTIF CI 하한≥−δ_O, 안전·법규 계약 충족, 그리고 비용 또는 OTIF에서 최소 하나의 유의한 우월성/사전 정의된 실질 개선 충족 | 사전등록한 계약 범위에서 채택 후보 |
| 구간이 양쪽 경계를 가로지르거나 두 지표의 결론이 다름 | 결론 불확실 또는 상충. 보류·추가 사전등록 실험; 개선 주장 금지 |
| 원 지각 장부에서만 우수하고 열린 작업을 포함한 수정 장부에서 개선이 사라짐 | 종료 검열 인공효과로 판정. 개선 근거로 인정하지 않음 |
| Leipzig는 통과하지만 외부 보류판은 실패 | 현지 적합성만 인정. 공통 정책으로의 전이 가설 실패 |
| oracle O는 크게 개선하지만 현실 정책은 실패 | 수요 정보 또는 배차 후보/평가 근사의 부족 진단. oracle을 실제 성능으로 보고하지 않음 |

채택은 원 장부와 수정 장부의 차이, 보류판 성과, 계산비용 및 법규 제약을 같이 판정한다. 정지비·지각비가 줄더라도 총비용이 계약 밖으로 증가하면 승격하지 않는다. 보고되는 효과 크기는 이번 조사에서 not found(아직 실험하지 않음).

### E7. 구현 인터페이스 및 재현 산출물

다음은 본 연구가 제안하는 의사코드이며 실행 가능한 실제 저장소 코드로 검증한 것은 아니다.

    on_dispatch(t, snapshot, visible_information):
        requirements = explode_visible_orders_and_forecast(visible_information)
        requirements = deduplicate_requests_and_net_existing_allocations(requirements)
        demand_forecast = estimate_latent_demand(requirements, historical_observations)
        pipeline = unique_committed_receipts_with_eta(snapshot)
        target = protection_period_targets(demand_forecast, measured_lead_time, review_policy)
        projected = project_net_stock(snapshot, pipeline, requirements, demand_forecast)
        candidates = feasible_truck_actions(snapshot, target, projected)
        candidates += feasible_complementary_BOM_bundles(snapshot, projected)
        for action in candidates:
            action.gap_features = arrival_aware_deficit_change(action)
            action.kit_features = joint_material_availability(action)
        finalists = select_candidates_with_frozen_budget_rule(candidates)
        for action in finalists:
            action.value = paired_branch_cost_difference(snapshot, action, hold_or_alternative,
                                                        visible_information, frozen_horizon)
        chosen = feasible_best_action_or_hold(finalists)
        record_decision_and_reason(chosen, target, demand_forecast, projected)
        reserve_source_stock_and_vehicle_once(chosen)
        return chosen

저장할 것을 권고하는 산출물(본 보고서는 파일만 커밋하며 아래 파일들을 만들지 않는다):

| 산출물 | 최소 필드 |
|---|---|
| experiment-plan | seed split, board hash, code hash, config, evaluation horizon, margins, primary comparison, candidate budget |
| requirement-event ledger | request_id, order/batch, plant/item, planned_tick, new_qty, fulfilled_qty, cancel_qty, visible_at |
| censoring ledger | state, actual_consumption, eligibility, blocked_by_material, missing_items, counterfactual truth(평가 전용) |
| replenishment target log | plant/item/stage, demand source, units, L/R/W, mean/quantile, IP, DOS, time-to-stockout, confidence/unknown |
| dispatch comparison log | snapshot_hash, action_id, quantity, ETA, feasible, gap, kit changes, hold/do cost by component, chosen |
| seed-pair result | board, seed, arm, original/corrected cost, OTIF cohort numerator/denominator, blocked work, violations, elapsed time |
| report | CI, per-board result, demand accuracy, negative/zero effects, ablations, unresolved gaps, adoption decision |

## F. 확립·실무·미확립 사항의 최종 분리 및 조사 한계

- 확립: 수요 검열 하에서 관측 판매·소비가 잠재 수요를 대표하지 않을 수 있다. 단순 재고 모형에서는 명시한 가정하의 base-stock/분위수 해가 존재하며 다단계 모형은 단계간 의존성을 고려한다. 근거 https://doi.org/10.1287/mksc.17.4.406 ; https://doi.org/10.1287/moor.1080.0355 ; https://doi.org/10.1287/mnsc.6.4.475 .
- 실무: Oracle/SAP는 요구량·예정 수령·커버리지로 재고를 계획하며 Toyota TPS와 BMW JIT/JIS 사례는 계획 요구 및 다양한 시간/재고 위치를 활용한다. 근거 https://docs.oracle.com/cd/E18727-01/doc.121/b31558/T478564T483484.htm ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/fe39e10a9a864a8f8dc9537704f0fa13/4aacce5314894208e10000000a174cb4.html ; https://doi.org/10.1080/00207547708943149 ; https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 .
- 조건부/논쟁: GSM의 bounded demand 가정, 생산·보충시간의 보장, 정상 수요, 소매 유실 판매 추정기 전이, long-run balance 및 정책 독립적인 검열 가정은 본 판에서 자동 성립하지 않는다. 근거 https://seanwillems.com/wp-content/uploads/2020/09/Graves_Willems_MSOM_v2N1Winter2000.pdf ; https://doi.org/10.1287/opre.37.4.565 ; https://doi.org/10.1287/moor.1080.0367 .
- 미검증 제안: BOM 기반 요구 복원, 상태별 ETA 기반 부족 위험, 단계별 목표를 후보 생성에 쓰고 짝 분기 비용으로 최종 선택하는 결합 방법. 정확한 계수·목표일수·비용 개선·보류판 전이 성능: not found. 본 연구가 정의한 시험으로 확인해야 한다.
- 접근 한계: Graves & Willems 원문 및 핵심 수식을 저자 PDF에서 열어 확인하고 해당 페이지 이미지도 확인했다. Toyota 원 논문, Huh 저자 원고, Willems 데이터 부록, MIT 강의는 검색된 PDF 본문을 확인했다. 일부 PDF 페이지 이미지 조회는 실패했고, 일부 학술 출판사 페이지는 공개 초록/저자 기관 요약까지만 접근 가능했다. SAP의 일부 동적 페이지는 검색된 공식 문서 본문이 보이지만 별도 열기에서 렌더링/캐시 오류가 있었다. BMW 현장 취재는 OEM 공식 실측 원자료와 동일한 수준의 근거가 아니다. 일본 자동차 역사 수치는 원 논문의 공개 초고 사본 및 MIT 저장소 서지로 확인했으나 MIT 본문 파일 열기는 실패했다. 개별 OEM의 실제 물류 목표 및 전체 원시 데이터는 확보하지 못했다. 공개 zip·코드 실행 및 시뮬레이터 자체 실험은 수행하지 않았으므로 결과나 검증을 주장하지 않는다.
- 작성자가 선택한 결정: 달력일(2,880틱)과 가동일을 분리하고, 신규 요구와 기존 backlog를 한 번만 세며, 미완료 작지의 지각 발생분을 별도 평가 장부로 채택하는 방안을 제안했다. 개발/보류 시드 및 후보 분위수, 0 비열등 마진은 재현 절차를 구체화하기 위한 제안값이다. 사용자가 기존에 승인한 정책 설정으로 간주하지 않는다.

## G. 최종 권고와 지원 출처 매핑

| 우리 프로젝트 권고 | 지원하는 출처 URL |
|---|---|
| 1. 과거 실소비 대신 공개된 작지/BOM 신규 요구와 잔량으로 분모를 구성한다. | https://docs.oracle.com/cd/E18727-01/doc.121/b31558/T478564T483484.htm ; https://doi.org/10.1287/mksc.17.4.406 |
| 2. 실제 결품, 타부품 결품, 진짜 무수요를 구분하고 직접 요구 기록이 없을 때만 검열 추정기를 평가한다. | https://doi.org/10.1287/moor.1080.0355 ; https://doi.org/10.1287/opre.1100.0906 ; https://portal.fis.tum.de/en/publications/the-data-driven-newsvendor-with-censored-demand-observations/ |
| 3. 설치재고 DOC와 포지션·예정 입고 포함 커버리지를 분리하고 ETA를 시간축에 반영한다. | https://help.sap.com/docs/SAP_ERP/85d3fce10e264972a0155c8b46ecf93b/87aace5314894208e10000000a174cb4.html?locale=en-US&version=LATEST ; https://docs.oracle.com/cd/E18727-01/doc.121/b31558/T478564T483484.htm |
| 4. 공장×품목×단계별 보호기간 및 목표 재고를 설정하고 재고일수를 공통 고정값으로 두지 않는다. | https://doi.org/10.1287/mnsc.6.4.475 ; https://doi.org/10.1287/msom.2.1.68.23267 ; https://doi.org/10.1080/00207547708943149 |
| 5. 상류 원재료 공급은 완전 키트, 가공, 후속 물류를 거쳐 조립 가치가 발생하므로 보충 목표와 비용 가치를 분리한다. | https://doi.org/10.1287/opre.37.4.565 ; https://doi.org/10.1287/trsc.1060.0188 ; https://doi.org/10.1287/trsc.1030.0054 |
| 6. 실제 배송 유무의 전역 비용 차이를 동일 조건 분기로 평가하고, 열린 작지의 발생 지각을 별도 장부로 검증한다. | https://doi.org/10.1287/trsc.1030.0054 ; https://doi.org/10.1287/mnsc.38.6.884 ; 발생 지각 산식은 사용자 장부 정의에서 도출한 제안이며 동일 외부 장부 실증은 not found |
| 7. 현장 재고 시간은 경계와 분모를 확인하고 수치 자체는 정답으로 이전하지 않는다. | https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 ; https://dspace.mit.edu/entities/publication/48dd6df6-a730-4907-a1f5-ec26c3fdf00f |
| 8. Stockpyl/IRP/공개 검열 데이터를 각 요소 검증에 쓰고 실험을 별도 보류판에서 반증한다. | https://github.com/LarrySnyder/stockpyl ; https://doi.org/10.1287/msom.1070.0176 ; https://www.leandro-coelho.com/instances/inventory-routing/ ; https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K ; https://doi.org/10.1287/opre.39.4.583 |
