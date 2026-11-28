---
id: L102-webgpt-data
question_id: L102
domain: dispatch-loading
source: webgpt-data
title: 출발을 미루는 혼적 정책의 채움·납기 절충
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 모아 싣기와 채워 출발 기준
---
# L102 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# L102 — 소량 화물 합적 출발 임계값: 재사용 가능한 검증 자료와 재현 실험

조사일: 2026-11-29. 대상: 지역 제조 물류 게임 TAKT. 연구 시각: 공개 데이터·벤치마크·오픈소스에 한정.

## 1. 결론과 조사 범위

기존 일반 보고서(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/L102/webgpt.md)를 GitHub 플러그인으로 읽었다(기존 파일 blob SHA: efa1d87de8c2dee62350af1c2d81361d1c1d4d81). 해당 보고서의 고전적 합적 모형, 역사적 적재율 수치, Amazon Last Mile 및 Cargo 2000 소개를 반복하지 않고, 별도로 확보 가능한 검증 자료와 실제 재현 계산을 중심으로 확장한다.

**핵심 결론: 실제 제조공장 간 운송 주문 데이터에 기반한 공개 벤치마크는 존재한다. 하지만 그것이 실제 출발 임계값의 관측 데이터와 동일한 것은 아니다.** 가장 우선할 자료는 Huawei ICAPS 2021 DPDP(주문 공개 시각, 팔레트 수량, 출발·도착 공장, 완료 약속 시각, 차량 용량, 도크, LIFO)이다. 다음은 EURO Meets NeurIPS 2022(온라인 출발/보류 선택의 비교 환경), Lan 등의 재현 코드, 크로스도크 팔레트 입력 자료이다. 독일 DT-DISPO는 실제 운송 관리 시스템(TMS) 자료이지만 계획 시간창과 주문 여행 단위의 자료이다. 실제 화물 준비 시각, 출발 적재 명세, 실측 차량 출발 시각, 트레일러의 실사용 부피 용량을 동일 ID로 결합할 수 있는 공개 제조 물류 자료는 **not found**이다. (https://arxiv.org/abs/2202.01256 ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://github.com/leonlan/dynamic-dispatch-waves ; https://data.mendeley.com/datasets/bgbspn8bxm/1 ; https://doi.org/10.1016/j.dib.2026.113019)

특히 이번 조사에서는 Huawei의 공개 CSV 두 개를 직접 읽어서 별도의 단순 합적 비교를 실행했다. 첫 입력 50건 중 차량 용량 이내인 49건과 두 번째 입력 50건 중 48건을 사용했다. 적재율의 분모는 표준 팔레트 환산 용량이며 실제 m³가 아니다. 출발 즉시 기준 대비 혼합 정책의 적재율은 첫 사례에서 6.463% → 7.724%, 두 번째 사례에서 5.451% → 6.230%였지만 P90 대기시간은 두 사례 모두 0분 → 60분이었다. 시간 단독 정책과 혼합 정책의 결과는 동일했다. 이 수치는 원 논문 결과가 아닌 본 보고서에서 직접 계산한 제한적 재현 실험이며, 이하에 입력 경로, SHA, 코드, 제외 대상, 비교 기준을 모두 적는다. (https://github.com/huawei-noah/xingtian/blob/master/simulator/dpdp_competition/benchmark/instance_1/50_1.csv ; https://github.com/huawei-noah/xingtian/blob/master/simulator/dpdp_competition/benchmark/instance_2/50_2.csv)

판정 용어:
- 확립: 공개 자료의 명세 또는 명시된 모형 내에서 확인 가능한 결과.
- 일반적 방법: 문헌과 공개 구현에서 사용하는 방식. 실제 산업체 보급률까지 확인했다는 의미는 아니다.
- 조건부/논쟁적: 다른 조건으로 일반화할 때 검증이 필요한 주장.
- 제안: TAKT 적용을 위한 본 보고서의 설계·실험 선택.
- not found: 검색한 자료에서 해당 필드·수치·라이선스·검증 결과를 확인하지 못했음. 세상에 존재하지 않는다는 주장이 아니다.

내부 가정: 첨부 프로젝트 브리프의 30초/틱, 유한한 판 실행, 짝지은 시드, 정지·지각 비용, 정시율 판정 계약을 프로젝트 전제로만 사용한다. 이는 외부 검증 결과가 아니다. 현행 TAKT 합적 파라미터와 실제 가동 설정은 조사 대상 코드에서 확인하지 않았으므로 not found. 이하의 후보 임계값과 검증용 한계는 제안값이지 승인된 운영 정책이 아니다.

## 2. 무엇을 재현할 것인가: 관측 단위와 데이터 계약 (질문 a)

### 2.1 서로 다른 시간과 사건

출발 의사결정의 기본 관측 단위는 (판, 시드, 의사결정 시각, 정류점, 출발 후보, 트랙터 ID, 트레일러 ID) 한 건이다. 실제 출발은 이와 별도 사건으로 기록한다. 출발하지 않은 후보도 남겨야 출발과 보류를 비교할 수 있다. 다음은 본 보고서의 데이터 계약 제안이다. Huawei의 미할당 주문/차량/운송 중 물품 상태 교환 구조, 크로스도크의 팔레트-반입차량 매핑, DT-DISPO의 차량·기사·시간창 식별자를 참고한다. (https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; https://data.mendeley.com/datasets/bgbspn8bxm/1 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/)

| 레코드 | 관측 단위와 필수 필드 | 확인하려는 것 |
|---|---|---|
| shipment / item | shipment_id, item_id, origin, destination, created_at, revealed_at, ready_at, due_at, volume_m3, mass_kg, dimensions_m, stack_rule | 주문 생성·공개·준비의 구별, 분할 여부 |
| tractor | tractor_id, driver_id, position, available_at, legal_state, cost_rate | 동력, 기사 가용성, 비용 |
| trailer | trailer_id, usable_volume_m3, payload_kg, inner_dimensions_m, compatible_tractor_type, location, attached_tractor_id | 실제 용량, 연결 상태 |
| stop_event | trip_id, stop_id, sequence, arrival_at, dock_start_at, load_end_at, decision_at, departed_at, delivered_at | 도크 대기, 적재 작업, 출발 및 인도 |
| manifest_delta | event_id, trailer_id, item_id, action=load/unload, quantity, position | 각 방문 후 적재 명세의 변화 |
| decision | candidate_id, timestamp, eligible_item_ids, feasible_selected_ids, policy_version, target_L, target_H, action, reason, forecast_version | 보류를 포함한 온라인 의사결정 재현 |
| manifest_snapshot | trip_id, departure_event_id, trailer_id, loaded_item_ids, actual_volume_m3, actual_mass_kg | 출발 때의 분자·분모 및 검증 정답 |

정의: 주문 공개 시각을 a_i, 물리적 준비 시각을 r_i, 적재 완료를 l_i, 출발을 d_i, 최종 인도를 c_i, 약속 완료 시각을 b_i라 한다(동일 시계, 초 또는 분). a_i와 r_i가 반드시 같다고 가정하지 않는다. 실제 화물의 정보가 알려졌지만 생산이 완료되지 않은 상황을 구별해야 하기 때문이다. 공개 데이터에서 a_i만 있으면 r_i를 추정하거나 동일시한 사실을 표시하며, 실제 준비-출발 지연이라고 부르지 않는다.

시각 t에 알려진 집합 A(t)={i:a_i≤t}, 적재 가능한 집합 R(t)={i∈A(t):r_i≤t, 미출발, 현재 정류점 및 배송 후보와 양립}. 이미 적재된 집합 B(t)은 별도이다. 정책에는 t 이후의 실제 주문·고장·정체를 넘기지 않는다. 예측은 사전에 동결한 모델과 그 시점의 입력만 사용한다. 이 정보 구조의 외부 참조는 매 의사결정 때 주문이 공개되는 DDWP 및 ICAPS 환경이다. (https://arxiv.org/abs/2308.14476 ; https://arxiv.org/abs/2202.01256)

### 2.2 출발 임계값과 물리적 가능성을 분리한다

트레일러 τ의 사용 가능한 내부 부피 V_τ [m³], 적재 허용 질량 M_τ [kg], 품목 i의 포장 외형 부피 v_i [m³], 질량 m_i [kg]에 대해 정류점 s에서 하차 집합 D_s, 상차 집합 P_s를 두면:

$$
B_s=(B_{s-1}\setminus D_s)\cup P_s,\qquad
U_s=\frac{\sum_{i\in B_s}v_i}{V_\tau},\quad
U^m_s=\frac{\sum_{i\in B_s}m_i}{M_\tau}.
$$

상차·하차 중간 상태도 확인하고, 개별 품목의 단일 소유권·선행 픽업·위치/회전·겹침·적재 안정성·하차 접근성·중량 제약을 별도 판정한다. 체적과 질량 합계는 필요조건이지 충분조건이 아니다. LIFO의 사례는 ICAPS, 실제 상하차 순서에서 같은 물체를 이동하지 않아야 하는 문제는 Männel & Bortfeldt(2018)의 3L-PDP 연구를 참조한다. (https://arxiv.org/abs/2202.01256 ; https://doi.org/10.1016/j.ejor.2017.05.034)

$$
F(S_t,B,\pi)=F_{\rm cargo}(B,\tau)\land F_{\rm stops}(\pi,B)
\land F_{\rm tractor}(k,\tau,t)\land F_{\rm docks}(\pi,t)
\land F_{\rm time/legal}(k,\pi,t).
$$

F는 불리언, π는 정류점 순서, k는 트랙터이다. 각 팔의 F 구현은 동일해야 한다. 트레일러 교환에 의해 용량이 바뀌면 분모를 새 트레일러로 갱신하지만 트랙터만 교환될 때는 부피를 바꾸지 않는다. 이 분해는 TAKT 제안이며 공개 자료 중 트랙터/트레일러/화물 실측 3종을 완전히 분리해 제공하는 것은 not found.

각 품목의 부피를 확인할 수 없다면 q_i [표준 팔레트 환산 단위]와 Q_τ [동일 단위]로 계산한 U^q를 별도 지표로 기록한다. q_i의 분수값을 m³로 변환하는 계수는 not found. 3L-PDP에는 상자 치수 자료가 있으나 시간 기반 출발 실측 자료가 아니다. (https://arxiv.org/abs/2202.01256 ; https://www.mansci.ovgu.de/en/-richtung-desc-sortierung-type-p-532.html)

## 3. 공개 구현으로 검증할 정책군과 표준 연구 (질문 b)

고전 모델의 시간·수량·혼합 분류는 기존 보고서의 결론과 일치한다. 최소 기준 문헌: S. Çetinkaya, J. H. Bookbinder(2003), Transportation Research Part B, Stochastic models for the dispatch of consolidated shipments, https://www.sciencedirect.com/science/article/pii/S0191261502000607 ; F. Mutlu, S. Çetinkaya, J. H. Bookbinder(2010), IIE Transactions, An analytical model for computing the optimal time-and-quantity-based policy for consolidated shipments, https://doi.org/10.1080/07408170903462368 . 본 조사에서는 이들의 역사적 수치를 운영 기본값으로 재인용하지 않는다.

정책의 테스트 가능한 정의(TAKT 제안):
- B0(즉시): 가능한 후보가 있으면 다음 허용 출발 시점에 보낸다. 빈 차량 출발 강제 없음.
- T(고정 시각): 매 T분의 출발 웨이브에서 보낼 수 있는 집합을 선택한다.
- A(최고령 시간): 현재 후보 중 최고령 화물의 대기시간이 H분을 넘으면 출발 요청한다. T와 A는 같은 알고리즘이 아니다.
- Q(수량): 현재 실제 적재 가능한 집합의 U≥L이면 출발 요청한다. 수량 합계가 용량을 초과하면 분할 허용 여부에 따라 복수 후보를 만든다.
- HQ(혼합): A 또는 Q 조건이 먼저 충족되면 출발 요청한다.
- S(상태 기반): 실현 가능한 현재 출발과 보류의 예상 총비용 차이를 평가한다.

$$
A(t)=\max_{i\in R(t)}(t-r_i),\qquad
\operatorname{request\_release}=1\{R(t)\ne\varnothing\}
\,1\{U(t)\ge L\ \lor\ A(t)\ge H\ \lor\ \min_{i\in R(t)}s_i(t)\le 0\}.
$$

여기에서 A(t)는 최고령 대기 [분], L은 부피 또는 팔레트 적재율 기준(무차원), H는 시간 기준 [분], s_i(t)=b_i-t-\widehat{\ell}_i(t) [분]은 예상 잔여 이동·도크·서비스 시간 \widehat{\ell}_i(t)를 빼고 남은 여유이다. 수식의 A(t)는 앞 절의 알려진 집합과 달리 스칼라 age로 사용한다. 실제 출발은 요청 후 F=true일 때만 허용한다. F=false이면 강제 출발 대신 BLOCKED와 사유를 기록한다. H가 있어도 물리·차량 제약으로 실제 출발 지연이 H를 넘을 수 있다. 빈 집합의 max/min은 계산하지 않는다. 외부 연구의 고전 정책 구조를 참조한 프로젝트 확장이다. (https://doi.org/10.1080/07408170903462368 ; https://arxiv.org/abs/2308.14476)

### 3.1 새 표준 참고문헌: DDWP와 출발 이후 서비스

- Wouter Kool, Laurens Bliek, Danilo Numeroso, Yingqian Zhang, Tom Catshoek, Kevin Tierney, Thibaut Vidal, Joaquim Gromicho(2022), Proceedings of the NeurIPS 2022 Competitions Track, PMLR 220:35–49. https://proceedings.mlr.press/v220/kool23a.html . 정적 VRPTW와 시간별 공개 주문의 동적 변형을 같은 평가 환경에서 다룬다.
- Leon Lan, Jasper van Doorn, Niels A. Wouda, Arpan Rijal, Sandjai Bhulai(2024), Transportation Science 58(4):726–740, https://doi.org/10.1287/trsc.2023.0111 . ICD(iterative conditional dispatch)는 표본 미래 시나리오에서 주문을 현재 처리/보류/미결로 분류한다. 공개 코드 https://github.com/leonlan/dynamic-dispatch-waves ; 공개 원문 https://arxiv.org/abs/2308.14476 .
- Natarajan Gautam, Joseph Geunes(2023 온라인 공개), Service Science, Analysis of Real-Time Order Fulfillment Policies: When to Dispatch a Batch?, https://doi.org/10.1287/serv.2022.0042 . 출발 전 대기뿐 아니라 배송 순서에 따른 도착까지의 리드타임을 비용에 포함한다. 위치 자료와 합성 실험을 사용했으며, 실제 출발-준비 결합 원자료의 공개 배포 및 별도 라이선스: not found.

ICD의 출발 점수는 현재 주문 i가 미래 시나리오 표본 M개에서 현 웨이브에 출발하는 상대 빈도이다:

$$
\phi_i(t)=\frac{1}{M}\sum_{j=1}^{M}\mathbf{1}\{i\in a^{(j)}_t\}.
$$

M은 시나리오 수 [개], a^(j)_t는 j번째 시나리오 해의 현재 출발 주문 집합, φ_i는 무차원이다. φ_i≥ε_D이면 출발 쪽, φ_i<ε_P이면 보류 쪽, 그 사이면 미결로 분류한다(ε_P≤ε_D). 미결은 반복적으로 갱신한다. 이 임계값은 **트레일러 적재율 L이 아니라 시나리오 해의 출발 빈도**다. 저자 사전공개 원문은 출발 점수 후보 0.4/0.5/0.6/0.7, 보류 점수 후보 0.2/0.3/0.4/0.5를 36 동적 인스턴스×5 주문 실현에 검토했다고 설명한다. 이는 검증용 탐색 격자이고 실제 산업 적재율이 아니다. (https://arxiv.org/abs/2308.14476)

장부형 S는 다음 제안으로 연결한다.

$$
\Delta_t=\mathbb E[C_{\rm hold}-C_{\rm depart}\mid S_t],\qquad
C=C_{\rm vehicle}+C_{\rm inventory}+C_{\rm stop}+C_{\rm late}.
$$

S_t는 의사결정 시각까지의 상태, C는 같은 화폐 또는 게임 비용 단위, Δ_t>0이면 출발의 기대비용이 낮다는 뜻이다. 같은 미래 외생 난수와 충분한 평가 길이를 사용하고, F가 참인 경우에만 행동한다. Gautam & Geunes의 리드타임 포함 관점과 Lan 등의 온라인 표본 비교 구조를 연결하는 설계이며 이 식이 두 논문의 특정 추정식이라고 주장하지 않는다. (https://doi.org/10.1287/serv.2022.0042 ; https://doi.org/10.1287/trsc.2023.0111)

## 4. 공개 자산 목록 — 얻는 법, 권리, 규모, 재사용 경계 (질문 c,d)

### D1. Huawei ICAPS 2021 Dynamic Pickup and Delivery Problem — 최우선

Jianye Hao, Jiawen Lu, Xijun Li, Xialiang Tong, Xiang Xiang, Mingxuan Yuan, Hankz Hankui Zhuo(2022), arXiv:2202.01256, ICAPS 2021 Competition 소개 자료(정식 학술지 게재 여부는 not found). 대회 https://icaps21.icaps-conference.org/Competitions/ ; 논문 https://arxiv.org/abs/2202.01256 ; 구현·명세 https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; 데이터 https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition/benchmark .

획득: git clone https://github.com/huawei-noah/xingtian.git 후 simulator/dpdp_competition 디렉터리의 benchmark, algorithm, src 및 README를 읽는다. README는 MIT를 표시한다. 원 실측 TMS 원본 및 데이터에 대한 별도 재배포 조건은 not found. 공개 벤치마크를 사용할 때 출처를 표시하고 원자료와 별도 권리를 확인한다.

규모를 혼동하지 않는다. 논문 서론의 원천 데이터 설명은 30일, 일 2,000–5,000 주문, 100–200 차량이다. 공개 파일 형식 설명은 주문 50–4,000개, 차량 5–100개 범위다. Horváth & Kis(2025)의 독립 분석은 공개 벤치마크 64 인스턴스, 153 공장, 8 집합 및 10분 간격 알고리즘 호출을 보고했다. 이는 서로 다른 자료 계층이다. (https://arxiv.org/abs/2202.01256 ; https://doi.org/10.1007/s12293-025-00462-6)

| 공개 필드 | 단위 | 해석 |
|---|---|---|
| order_id, pickup_id, delivery_id | 식별자 | 제조공장 간 OD |
| creation_time, committed_completion_time | HH:MM:SS | 주문 생성 및 약속 완료; 실측 출발이 아님 |
| q_standard, q_small, q_box | 개 | 포장 유형별 개수 |
| demand | 표준 팔레트 환산량 | q_standard + 0.5 q_small + 0.25 q_box |
| load_time, unload_time | 초 | 처리 시간 입력 |
| capacity, operation_time | 표준 팔레트, 시간 | 차량 입력 |
| route_map distance, time | km, 초 | 공장 간 이동 입력 |
| vehicle_info / unallocated_order_items / ongoing_order_items | JSON | 시뮬레이터와 정책 간 현재 정보 |

출처: https://arxiv.org/abs/2202.01256 ; https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition .

실제 파일 검증: 첫 50건 사례의 vehicle_info_5.csv는 5대 모두 capacity=15, operation_time=24였다(https://github.com/huawei-noah/xingtian/blob/master/simulator/dpdp_competition/benchmark/instance_1/vehicle_info_5.csv). 서론의 예시 적재용량 12팔레트 등과 이 파일의 실제 15팔레트를 혼용하지 않는다.

가능: 실제 업무 기반의 주문 공개 패턴, OD 분류, 팔레트 단위 용량, 픽업-인도 선행 관계, LIFO, 도크 경쟁, 주문 완료 지각과 이동거리 목적을 테스트. 시뮬레이터 출력의 도착/출발 시각과 carrying_items를 재현 가능한 이벤트 로그로 변환하는 구현도 가능하다.

불가능: 실측 화물 준비 시각, 원래 실제 차량 출발의 정답, 실제 m³·축하중·트레일러별 분모, TAKT 생산정지 비용의 직접 보정. vehicle_info.json의 arrive_time_at_current_factory 및 leave_time_at_current_factory는 시뮬레이터가 정책에 제공하는 상태 예이며 실측 출발 manifest로 바꾸어 해석하면 안 된다. (https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition)

**독립 재현에서 확인된 중대한 결함/오용 위험:** Markó Horváth, Tamás Kis(2025), Memetic Computing 17:27, https://doi.org/10.1007/s12293-025-00462-6 . 원래의 각 공장 도크 6개를 100개(사실상 무제한)로 바꾸면 은상·동상 알고리즘 결과가 95%, 88% 개선되었고, 저자들은 문제를 완화한 수치가 다른 논문의 결과와 일치한다고 보고했다. 작은 사례에서는 차량 수가 도크 수보다 적어 영향이 없지만 큰 사례에서는 대기 때문에 영향이 커진다. 그러므로 공장정보 파일과 도크 수 해시가 정책 결과에 필수다. 본 보고서는 해당 비판 논문의 재현 보고를 인용하며 독립적으로 그 전체 실험을 다시 실행한 것은 아니다. 또 README의 중국어/영어 item status 번호 설명이 서로 어긋나는 부분이 있어, 문서의 숫자만 그대로 매핑하지 말고 src의 실제 enum 및 이벤트 출력을 확인해야 한다. (https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition)

### D2. EURO Meets NeurIPS 2022 VRP competition — 온라인 출발/보류 대조군

Kool 등(2022), NeurIPS Competitions Track, PMLR 220:35–49, https://proceedings.mlr.press/v220/kool23a.html .
대회 문제: https://ortec.github.io/euro-neurips-vrp-2022/ ; 코드 및 데이터: https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; 논문·순위·실험 결과는 같은 저장소의 papers, results에 제공된다.

획득: git clone https://github.com/ortec/euro-neurips-vrp-2022-quickstart.git . README의 Python 3.8 이상, C++ 컴파일러, install.sh를 참조한다. 코드 MIT, instances는 CC BY-NC 4.0(비상업적 이용 및 출처 표기). 상용 TAKT 배포판에 데이터를 포함하는 권리는 별도 확인이 필요하다. (https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://creativecommons.org/licenses/by-nc/4.0/)

규모: 고객 200–1,000명, 동적 요청 공개 1시간 웨이브, ORTEC 도로 이동시간 행렬. 50개 넘는 팀이 참가했다. 공개 폴더의 정확한 파일 수/압축 크기: not found. 공식 대회는 최종 숨김 인스턴스 평가를 사용했으며, 당시 숨김 인스턴스 원자료의 현재 완전 배포 여부는 not found. (https://ortec.github.io/euro-neurips-vrp-2022/ ; https://proceedings.mlr.press/v220/kool23a.html)

제공 기준선: greedy(현재 주문 전부 출발), lazy(지금 출발해야 하는 주문만), random(필수 외 주문 각각 50% 확률로 출발), hindsight oracle(실제 미래를 아는 사후 비교용, 온라인 유효 정책 아님). C++ HGS 정적 솔버와 Python controller/environment가 포함된다. README의 실행 예:

~~~sh
python controller.py --instance instances/ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt --epoch_tlim 5 -- ./run.sh
~~~

공식 결과표의 Kleopatra 동적 비용 348831.6, OptiML 359270.1, Team_sb 358161.4는 동일 대회의 집계 목적값이다. 순수 이동시간 기반 목적이며 부피 적재율이나 자동차 조립 정지 비용 수치가 아니다. (https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://ortec.github.io/euro-neurips-vrp-2022/)

가능: no-lookahead 어댑터, dispatch/hold/must-go 정책과 시간창 검증, 동일 평가기, 제한된 계산시간에서의 비교. 불가능: 실제 적재/하차 명세, 다수 출발지 제조 픽업, 트랙터 수 제약과 트레일러 교환, 실제 화물 준비·출발 사건. 공식 문제에서는 필요한 만큼 차량 사용이 가능하다는 가정이며 차량 수 최적화 목적이 없다. 알려진 결함이 아니라 전이 한계다. 대회 결과를 원자료의 실측 출발 정책 성능으로 해석하는 것은 잘못이다.

### D3. Lan 등의 DDWP 재현 패키지 — 상태 의존적 출발 정책

논문: https://doi.org/10.1287/trsc.2023.0111 ; arXiv https://arxiv.org/abs/2308.14476 ; 코드 https://github.com/leonlan/dynamic-dispatch-waves . MIT 코드, 2024-03-19 아카이브(read-only). data/instances/experiments/configs/notebooks/tune 폴더가 있다. 인스턴스 원본의 권리가 코드 MIT와 동일하다고 단정하지 말고 ORTEC 원자료의 CC BY-NC 조건 등 각각 확인한다. 전체 파일 용량/인스턴스의 정확한 수: not found.

획득: git clone https://github.com/leonlan/dynamic-dispatch-waves.git ; Poetry 및 해당 브랜치의 의존 버전을 동결한다. README의 재현 명령은 다음과 같다.

~~~sh
poetry run benchmark instances/hg/C1_10_1.txt \
  --env_seed 1 \
  --num_requests_per_epoch 75 75 75 75 75 75 75 75 \
  --sampling_method TW2 \
  --agent_config_loc configs/icd-hamming-distance.toml \
  --epoch_tlim 5 --strategy_tlim 3
~~~

입력 예는 8 웨이브에 각각 기대 주문 75건, 2시간 시간창, 웨이브 계산 제한 5초 중 전략 3초이다. 같은 README에서 ORTEC 인스턴스 및 icd-double-threshold.toml도 실행 예로 제공한다. 수치는 논문 재현용 설정이지 현장 도착률·권장 대기시간이 아니다. (https://github.com/leonlan/dynamic-dispatch-waves)

가능: 미래 표본 생성과 실제 미래의 분리, 출발 점수 및 두 임계값, 고정 시드 재현. 불가능: 자동차 부품 부피, 법적 운행 및 도크, 실측 출발. 패키지는 아카이브되어 신규 라이브러리 버전에서의 설치 가능성은 보장하지 않는다. 본 조사에서 전체 Poetry 실행은 하지 않았다. 알려진 재현 장애의 구체적 이슈 번호: not found. 논문에서 특정 문제 가정 아래 우승 ML 전략에 근접한 결과를 보고했으나 TAKT 이전 효과는 미검증이다. (https://doi.org/10.1287/trsc.2023.0111)

### D4. Torbali & Alpan 크로스도크 실시간 트럭 스케줄링 데이터

Bilge Torbali, Gülgün Alpan(2023), Mendeley Data v1, Real-time truck scheduling model for single inbound and outbound doors cross-dock, https://doi.org/10.17632/bgbspn8bxm.1 ; 획득 및 스키마 https://data.mendeley.com/datasets/bgbspn8bxm/1 . CC BY 4.0. Download All, Excel 파일. 6 교통 조합×10 인스턴스=60개, 각각 168시간(7일), 반입/반출 교통 수준 L/M/H가 각각 39/78/156 pallets/hour. 이는 시뮬레이션 입력 강도이며 측정된 자동차 부품 도착률이 아니다.

| 시트 | 핵심 키와 자료 |
|---|---|
| inboundTrucks | 반입 차량 ID와 시뮬레이션 시작 이후 도착(분) |
| outboundTrucks | 반출 차량 ID, 도착(분), 기한(분), 목적지 1–3 |
| pallets | 팔레트 ID, 반입 차량 ID, 기한(분), 목적지, 유형 A/B/C |

이 자료로 반입 차량 도착 → 팔레트 하역/사용가능(별도 모형) → 목적지별 합적 → 도크와 반출차량 시간 제약을 테스트할 수 있다. TAKT의 30초 틱으로 변환 시 분×2. 단순히 반입 차량 도착을 화물 ready로 쓰면 하역시간만큼 앞당겨지므로 별도 사건으로 만들어야 한다. 실제 반출 팔레트-트레일러 매핑과 실측 출발시각은 입력 스키마에 없다. 차량의 m³·kg와 유형 A/B/C의 물리 치수 환산계수: not found. 실제 현장 로그로 부르지 않는다. 원 자료의 정확한 총 바이트 수 및 각 유형의 개별 크기: not found. 출처 https://data.mendeley.com/datasets/bgbspn8bxm/1 .

재사용 순서 제안: 6개 교통 조합 중 적어도 하나를 완전히 홀드아웃하고, 조합 내부 반복을 paired seed로 삼는다. 독립 비교에서만 도크/차량이 같은지 확인한다. 7일 입력은 TAKT 판과 비슷한 기간이지만 운영 공정은 다르며 동일한 정책 최적값을 보장하지 않는다.

### D5. Ojha의 cross-dock trailer scheduling with workforce constraints

Ritesh Ojha(2024), Zenodo v1, https://doi.org/10.5281/zenodo.13999430 ; 다운로드 https://zenodo.org/records/13999430 ; NLM 공식 카탈로그 및 CC BY 4.0 권리 https://datasetcatalog.nlm.nih.gov/dataset?q=0002175275 . 자료 제목과 연결된 논문의 확정 저자 전체/학술지 권호: not found.

규모: 640 인스턴스, 인스턴스마다 3종 CSV, 총 1,920 CSV. ZIP XDTS_TS_2024_Data_RO.zip 9.7 MB, 제공 MD5 7e14ee530b86260a270b45e5dcfb7b82. 직접 다운로드 페이지는 일부 요청에서 429 오류였으므로 ZIP 내부 파일을 전부 검증한 것은 아니다. 공개 기록의 설명 및 NLM 카탈로그로 확인했다.

파일명 접두어와 의미: LoadingDoor(도크 인덱스, 기한, 위반 페널티); Trailer_&_Processing(트레일러, 하역 도크, 처리시간); Trailer_&_Shipment(트레일러, 도착시간, 반출 도크, 해당 도크로 환적할 화물 건수). 상세 시간 단위/전체 실측 출발 명세: not found. 출처 https://zenodo.org/records/13999430 .

가능: 트레일러별 inbound 도착과 행선 도크별 건수, 작업자·도크 자원이 제약된 반출 시간의 스케줄링 시험. 실제 출발 임계값 추정 및 부피 검증은 불가. 알려진 데이터 오류 보고: not found. TAKT에선 manifest 집합 보존 및 출발 지연 원인 분리의 부품 벤치마크로 사용한다.

### D6. DT-DISPO — 2026년 공개 독일 실제 중대형 화물차 운송 기록

Tom Winkler, Marcel Brödel, Laura Heindl, Niclas Klein, Anna Paper(2026), Data in Brief 67, 113019, https://doi.org/10.1016/j.dib.2026.113019 ; 데이터 설명 https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ ; 데이터 Winkler & Heindl(2026), https://doi.org/10.5281/zenodo.19052657 및 https://zenodo.org/records/19052657 .

규모: 두 독일 포워더의 2024년 TMS 기록, CSV 31,352 trip records, 285 unique days, 총 120 trucks(37대와 83대), 두 업체 제공 기간 각각 5개월/10개월. 초록은 총 운영기간 16개월이라고도 기재하므로 이를 합산 월수와 동일하다고 단정하지 않는다. CSV dataset_hdv_order_data.csv, 2.5 MB, 제공 MD5 fd00233fe87b9f84cbac6245904b7bd8. 라이선스: 논문은 Creative Commons 공개로 표시되나 Zenodo 원자료의 정확한 라이선스 종류는 접근한 메타데이터에서 not found. 원자료 재배포·제품 번들에 넣기 전 DOI의 Rights를 직접 확인한다(페이지 일부 요청 429). (https://www.sciencedirect.com/science/article/pii/S2352340926005573 ; https://zenodo.org/records/19052657)

주요 필드: forwarder_id, day_id, trip_id, truck_id, driver_id, trip_window_start_time_hhmm(가장 이른 픽업 가능 시각) 및 계획 시간창, 출발/도착 좌표, 이동거리. HH:MM 시간창은 실측 출발과 다르다. 트럭 ID는 업체별 익명화되므로 업체 ID와 결합한다. 실제 관측이 아니라 계획 주문 여행이라는 자료 수준을 보존한다. (https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/)

알려진 제한: 출발/도착 위치 또는 시간창 결측 레코드를 필터링하고, 날짜·차량·기사 식별자 및 좌표를 익명화했다. 두 번째 포워더의 기사 데이터가 원천에서 누락되었다. 공간 익명화로 실제 공장명/지도·노선별 정확한 대응을 보장하지 않는다. 원문 필터링 전의 업체별 건수 10,670 및 30,329와 공개 후 31,352건을 비교할 때 같은 단위인지 확인한다. 실측 화물 ready, 실제 출발 명세/부피, 트레일러 ID와 분리된 트랙터 조합은 not found. (https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/)

가능: 시간대별 주문 여행의 분포, 차량별 작업 시간창 및 지역 운송 패턴의 외부 합리성 점검. 두 업체를 나누는 전이 시험의 후보. 불가능: 실측 출발 시의 가득 찬 비율, 대기 시각 분포, 인과적 release threshold 최적값. 본 조사에서는 CSV 원본 다운로드 및 분포 계산은 수행하지 않았고, 공개 설명과 메타데이터 확인까지만 했다.

### D7. Jeong & Chae DPDP — 도착 변동성/요청 납기 스트레스

Dongjin Jeong, Junjae Chae(2024), Mendeley Data v1, https://doi.org/10.17632/5h526jk8j9.1 ; https://data.mendeley.com/datasets/5h526jk8j9/1 . CC BY 4.0, Download All. 기존 van Lon & Holvoet(2015) 자료를 수정한 데이터라고 설명한다. Timely ratio, Dynamism, Rep 폴더, 각 replication 360 주문, JSON. 정확한 반복 수 및 전체 크기: not found.

Time window 의미: timely는 정확한 요청 시각에 도착, within은 요청 시각 이내 도착. 데이터는 주문 도착 간격을 변화시킨 dynamism 변수를 제공한다. currOrder, vehicleList, prevOrderList, vehicleScheduleList, vehicleLocation 구조이고 제작자는 자신의 연구에는 currOrder를 사용하라고 설명한다. 이에 따라 외생 입력은 currOrder만 취하고 기존 schedule/location으로 후보 정책의 상태를 덮어쓰지 않는 것을 권고한다. 해당 주문/차량 부피 실측과 원래 출발 로그, 알려진 오류: not found. (https://data.mendeley.com/datasets/5h526jk8j9/1)

가능: 시간 엄격성, 도착 군집, 반복을 바꿔 동일 임계값이 얼마나 취약한지 비교. 불가능: 자동차 물량 m³의 물리적 용량, 실측 제조 물류 정책의 외부 정확도. 생성 설정에서 0~1 dynamism 방향의 의미가 주문 간격과 관련된다는 설명은 있지만 모든 교통에 동일한 통계적 계수라는 주장은 근거 없음.

### D8. 3L-PDP 및 3L-CVRP 공개 적재 가능성 검사 자료

Dirk Männel, Andreas Bortfeldt(2016), European Journal of Operational Research 254(3):840–858, https://doi.org/10.1016/j.ejor.2016.04.016 ; 동일 저자(2018), EJOR 264(1):119–137, https://doi.org/10.1016/j.ejor.2017.05.034 . 저자 소속 대학 자료 페이지 https://www.mansci.ovgu.de/en/-richtung-desc-sortierung-type-p-532.html 는 54개 3L-PDP 데이터 파일을 제공한다고 설명한다. 공개 working paper https://journals.ub.ovgu.de/index.php/FEMM-WPS/article/view/150 . 개별 데이터 파일의 명시 라이선스 및 압축 크기: not found. 접근 가능한 대학 페이지의 다운로드 링크 및 원 논문 확인까지이며 ZIP은 읽지 않았다.

3L-PDP에서 하나의 경로는 여러 적재 상태를 가지며, reloading ban은 여러 상태에 계속 실린 동일 상자의 배치를 보존해야 한다. 각 상태의 독립 포장 가능성이 모든 상태의 연속적 가능성을 보장하지 않는다는 검증 과제를 제공한다. 이 연구의 적재 타당성은 출발량만으로 판단하는 것과 구별된다. 공개 실제 화물 도착·출발 이력은 아니다.

추가 공개 구현: Felix Tamke, Florian Linß, Leopold Kuttner, Udo Buscher(2026, 온라인 2025), EJOR 331(3):790–808, https://doi.org/10.1016/j.ejor.2025.10.010 ; https://github.com/felicze/3l-cvrp . MIT 코드, 인스턴스·해·시각화. 논문의 Gendreau 인스턴스 19개×5 로딩 변형=95건, 최대 50 고객, 최대 99 items. 연구 코드가 필요로 하는 Gurobi 12.0.1+, OR-Tools 9.8+, Boost 1.79+를 확인했다. 논문에서 설명한 extreme-point packing heuristic은 저장소에 포함되지 않는다고 명시한다. 따라서 MIT라고 해서 전체 실험이 별도 라이선스 없이 재현되는 것은 아니다. 원본 데이터의 별도 권리: not found. (https://github.com/felicze/3l-cvrp ; https://doi.org/10.1016/j.ejor.2025.10.010)

중요한 적재 제약: 지지면 제약이 적용되면 이전에 불가능했던 적재가 새 물체 추가로 가능해지는 incremental feasibility 사례가 보고된다. 용량만 검사하는 단조성 가정을 실제 3D 안정성 판정에 적용하면 잘못이다. 그러나 해당 벤치마크는 동적 제조 픽업 자료가 아니라 정적 CVRP 계열이며, 출발 임계값 자체를 검증하는 것은 아니다. TAKT에선 작은 적재 상태 검사 및 잘못된 단조성 가지치기 회귀 테스트로만 활용한다. (https://doi.org/10.1016/j.ejor.2025.10.010)

## 5. 공개 자료의 증거 강도와 결측 매트릭스

기호: Y=해당 관측/입력 제공, P=대체 지표 또는 시뮬레이션에서만 생성, N=해당 공개 명세에서 not found, ?=확인 불가. 열별 Y가 있더라도 서로 다른 자료를 ID가 없는 상태에서 합쳐 실측 정답을 만들 수는 없다.

| 자산 | 주문/화물 공개·도착 | OD/적재 명세 | 부피/용량 | 실제 출발 | 재현용 정책 | 근거 URL |
|---|---|---|---|---|---|---|
| ICAPS DPDP | Y 주문 공개 | Y 주문·OD, P 차량별 시뮬레이션 적재 | P 표준 팔레트 | N; P 모의 출발 | Y | https://arxiv.org/abs/2202.01256 ; https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition |
| EURO NeurIPS | P 공개 웨이브 | P 배송 요청·경로 | P 단일 demand/capacity | N | Y | https://github.com/ortec/euro-neurips-vrp-2022-quickstart |
| Lan DDWP | P 표본 주문 | P 경로 | P routing demand | N | Y | https://github.com/leonlan/dynamic-dispatch-waves |
| Torbali–Alpan | P 반입 차량 및 팔레트 | Y 입력 팔레트-반입차량 | P 팔레트 개수 | N | P 입력 시나리오 | https://data.mendeley.com/datasets/bgbspn8bxm/1 |
| Ojha | P 트레일러 도착 | P 환적 화물 개수 | N m³ | N | P 스케줄링 입력 | https://zenodo.org/records/13999430 |
| DT-DISPO | P 시간창 | Y trip·차량·OD | N | N 실측 출발 | N | https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ |
| Jeong–Chae | P 생성 주문 | P 상태 JSON | ? | N | P 동적 입력 | https://data.mendeley.com/datasets/5h526jk8j9/1 |
| 3L-PDP / 3L-CVRP | N 실제 도착 | Y 상자·경로 문제 | Y 기하 입력 | N | Y 적재 검증용 일부 | https://www.mansci.ovgu.de/en/-richtung-desc-sortierung-type-p-532.html ; https://github.com/felicze/3l-cvrp |

기존 보고서의 Cargo 2000과 Amazon Last Mile은 중복 조사 대신 연결만 유지한다. 전자는 운송 이벤트 시간, 후자는 경로 적재량과 출발 시간에 관한 보조 자료이다. 각각의 출처는 https://archive.ics.uci.edu/dataset/382/cargo%2B2000%2Bfreight%2Btracking%2Band%2Btracing 및 https://registry.opendata.aws/amazon-last-mile-challenges/ 이다. 두 자료와 신규 자료를 합쳐서 동일한 화물의 실제 준비 및 출발 사건을 복원할 수는 없다.

**결론(d)**: 공개 실측 제조 화물의 arrival manifest + actual departure + trailer capacity + cargo volume을 동일 품목/차량/시간 ID로 연결한 데이터: not found. 공개 데이터의 관측 항목이 빠진 상태에서 임계값 추정의 경험적 정확도, 적재율 임계값의 산업 평균 및 분위수, 실제 자동차 공장별 보류시간 범위: not found. 실제 기록을 얻을 경우 2절의 데이터 계약으로 수집하고, 계획/실측/모의 필드를 독립적으로 표시한다.

## 6. 수치의 적용 조건 — 비교할 수 있는 단위만 비교 (질문 c)

| 수치 | 분모/단위 | 자료의 조건 | TAKT 해석 |
|---|---|---|---|
| ICAPS 공개 주문 50–4,000, 차량 5–100 | 건/인스턴스, 대/인스턴스 | 제조 업무 기반 공개 문제, 이산 주문, LIFO | 규모 스트레스; 최적 임계값 아님 |
| Huawei 15 | 표준 팔레트 환산량/차량 | 실제 공개 예제 차량 CSV | 대체 적재율 분모; m³ 아님 |
| ICAPS 호출 10분 | 분/의사결정 웨이브 | 원 평가 시뮬레이터 | 30초/틱 가정에서 20틱, 단지 호출 주기 |
| EURO 웨이브 1시간 | 시간/공개 웨이브 | 당일 배송, 충분한 차량 | 120틱, 제조 임계시간 아님 |
| Lan 예제 75 | 기대 주문/웨이브 | 합성 요청 표본, TW2 | 부피 흐름과 다름 |
| Lan ε_D 0.4–0.7, ε_P 0.2–0.5 | 출발 빈도/시나리오 해 | ICD 설정 탐색 | L(트레일러 적재율)과 무관 |
| Torbali–Alpan 39/78/156 | 팔레트/시간 | 시뮬레이션 교통 설정 | 도착부하 민감도 입력 |
| DT-DISPO 31,352 | 계획 여행 레코드 수 | 두 독일 업체, 익명화된 시간창 | 외부 여행 분포, 임계값 추정 불가 |

행별 출처: ICAPS https://arxiv.org/abs/2202.01256 ; https://doi.org/10.1007/s12293-025-00462-6 ; https://github.com/huawei-noah/xingtian/blob/master/simulator/dpdp_competition/benchmark/instance_1/vehicle_info_5.csv ; EURO https://ortec.github.io/euro-neurips-vrp-2022/ ; Lan https://github.com/leonlan/dynamic-dispatch-waves ; https://arxiv.org/abs/2308.14476 ; Torbali–Alpan https://data.mendeley.com/datasets/bgbspn8bxm/1 ; DT-DISPO https://doi.org/10.1016/j.dib.2026.113019 .

전이 가능성의 제안 지표:

$$
\rho_L=\frac{\widehat{\lambda}_v H}{L V_\tau},\quad
\rho_C=\frac{\widehat{\lambda}_v H}{V_\tau},\quad
\gamma=\frac{\lambda_{\rm dock} E[S_{\rm dock}]}{m}.
$$

λ̂_v [m³/분]는 과거 데이터로 추정한 양립 가능한 화물 부피 도착률, H [분], V_τ [m³], L [무차원], λ_dock [차량/분], E[S_dock] [분/차량], m [동일한 병렬 도크 수], ρ_L, ρ_C, γ 모두 무차원이다. 분자와 분모가 같은 물리량일 때만 의미 있다. 팔레트 자료에선 양쪽을 동일 팔레트 단위로 대체한다. ρ_L가 작으면 예상되는 H 안의 도착량이 목표에 미달할 수 있고, 큰 값이라도 도착 분산·적재 물리·기한·차량 가용성이 다르면 동일한 결과를 보장하지 않는다. γ는 도크 부하의 단순 지표이지 비정상·이질 서버에서의 정확 대기시간 식이 아니다. 제안식이며 공학적 유사성 판단의 출발점으로만 사용한다. 도크 제약의 중요성은 Horváth & Kis(2025) https://doi.org/10.1007/s12293-025-00462-6 에서 실험적으로 드러났고, 도착률의 공개 변화 사례는 https://data.mendeley.com/datasets/bgbspn8bxm/1 에 있다.

## 7. 공개 입력으로 직접 실행한 비교 (질문 e)

### 7.1 목적, 자료, 사전 명세에 준하는 계산 규칙

이는 원 ICAPS 대회의 최적화 재현이 아니라 **출발 임계값만 격리한 온라인 합적 리플레이**다. GitHub 플러그인으로 두 원본 CSV와 차량 CSV를 읽었으며, 간단한 JavaScript 이벤트 계산을 실제 실행했다. 아래 Python 코드가 동일한 계산을 재현하도록 작성되었다(별도 Python 실행 검증은 하지 않았다). 계산 데이터는 원본 공개 자료이고 정책과 지표의 계산 규칙은 이 보고서에서 작성했다.

| 구분 | 파일 및 검증한 blob SHA |
|---|---|
| 탐색/교정 사례 | https://github.com/huawei-noah/xingtian/blob/master/simulator/dpdp_competition/benchmark/instance_1/50_1.csv — 5927078a48eda9824cbb3c0fc681650f87917518 |
| 홀드아웃 역할 사례 | https://github.com/huawei-noah/xingtian/blob/master/simulator/dpdp_competition/benchmark/instance_2/50_2.csv — 1c8ba28cdc62a7f8fea820f767fcfdb5e0611223 |
| 차량 용량 | https://github.com/huawei-noah/xingtian/blob/master/simulator/dpdp_competition/benchmark/instance_1/vehicle_info_5.csv — 09aafd7a01518a16a55cb5aecd9cd2062d0b80a7 |
| 사례 2 차량 파일 | https://github.com/huawei-noah/xingtian/blob/master/simulator/dpdp_competition/benchmark/instance_2/vehicle_info_5.csv — 동일 blob SHA(디렉터리 메타데이터) |

가정 및 실행 규칙:
1. 동일한 픽업 ID·배송 ID의 주문만 합적한다. 다수 정류점 우회 최적화는 하지 않는다.
2. creation_time을 가상 ready로 사용하고 입력 시간 해상도 1초 유지. 실측 ready가 없으므로 주문 공개 후 대기 proxy이다. 코드의 주문은 표준 팔레트 환산량 q를 사용한다. m³, kg는 없음.
3. 각 후보 용량 Q=15 표준 팔레트. q>15의 대형 주문은 ICAPS에서 분할할 수 있으나 이번 소량 합적 시험에서 제외하고 별도 기록한다. 첫 사례 주문 1617220031(q=17); 두 번째 0810030013(q=18), 2333590050(q=18). 양쪽 정책에 동일 필터 적용. 실제 ICAPS에서 전부 서비스해야 한다는 규칙과 다르므로 이 실험 결과를 대회 점수로 비교하지 않는다.
4. OD마다 무한 가용 가상 차량을 가정하고 적재/도크/주행시간은 0으로 놓는다. 정렬 기준 creation_time, order_id. 실제 엔진에서는 이 가정이 성립하지 않으므로 출발 지연의 낙관적 하위 모형이다. 같은 시각의 도착을 먼저 큐에 넣고, FIFO로 용량에 들어오는 최대 prefix를 선택한다.
5. 즉시 B0는 모든 현재 적재 가능 주문을 바로 출발; 시간 A는 oldest age≥H; 수량 Q는 q합≥L×15; HQ는 둘의 OR. 어떤 팔에서든 다음 주문이 현재 prefix에 맞지 않으면 현재 prefix 출발. 24:00에 남은 주문 강제 출발(명시적인 공통 종료 예외; pure-Q는 사실상 종료 플러시가 있는 수량 정책).
6. 탐색 격자 L∈{0.1,0.2,0.4}, H∈{30,60,120}분. p90≤60분인 후보 중 적재율이 최대인 조합을 선택하고, 동률이면 작은 L 선택. 사례 1에서는 L=0.2, H=60분이 선택된다. 사례 2에는 이 값으로 적용한다. 사용자의 운영 서비스 허용치가 제공되지 않아 임의의 시험값으로 선택했다. 완전히 봉인된 사전등록 시험은 아니고 두 파일을 같은 조사 중 다뤘으므로 홀드아웃은 절차 시범이며 확증 효과의 주장은 아니다.

### 7.2 측정식

출발 d에서 실제 적재된 q의 합을 X_d라 하고, 그 출발의 사용 가능 용량을 Q_d라 하면:

$$
U_q=\frac{\sum_{d=1}^{D}X_d}{\sum_{d=1}^{D}Q_d},\quad
U_V=\frac{\sum_{d=1}^{D}\sum_{i\in B_d}v_i}{\sum_{d=1}^{D}V_{\tau(d)}}.
$$

D는 출발 횟수. U_q와 U_V는 무차원이며 각각 팔레트/팔레트, m³/m³이다. 정류점의 빈 이동도 전체 다정류점 운영 지표에는 포함하고, 비어 있는 후보나 미출발은 출발 분모에 넣지 않는다. 이번 독립 OD 시험에는 빈 이동이 없다. 거리 가중 지표가 필요하면 별도로 U_Vkm=Σ_e(v_e×dist_e)/Σ_e(V_e×dist_e), 분모 m³·km, e는 실제 이동 구간이다. 트랙터 기여는 이용 가능 시간, 운행/대기 시간과 비용으로 따로 표시한다.

$$
W_i=(d_i-r_i)/60,\quad
T_i=(c_i-b_i)_+/60,\quad
P_p(W)=W_{(\lceil pN\rceil)}.
$$

원 시각은 초, W_i는 화물당 출발 전 지연 [분], T_i는 약속 초과 [분], N은 해당 실험에 포함된 주문 수, p는 0~1, nearest-rank quantile(정렬한 값의 ceil(pN)번째). 화물 또는 팔레트로 가중한 분위수와 섞지 않는다. 이번 리플레이는 c_i를 산출하지 않으므로 T_i, OTIF, 주행/정지비용은 not found/미산출로 둔다. 출발 지연과 인도 지연을 혼동하지 않는 참고: https://doi.org/10.1287/serv.2022.0042 .

### 7.3 결과: 본 조사에서 계산한 값

입력 확인: 사례 1은 49 주문, 20 OD, 47.5 표준 팔레트 환산량, 소량 주문 범위 0.25–6.0, 사례 2는 48 주문, 26 OD, 39.25 환산량, 범위 0.25–2.5. 모든 출발의 분모 15. 아래 수치는 위 CSV에서 본 보고서가 산출한 값으로 외부 논문에서 발표한 숫자가 아니다. 원본 URL은 7.1 및 표 하단에 명시한다.

| 사례 | 정책 | 출발 수 D | U_q % | P50 분 | P90 분 | P95 분 | 최대 분 | 종료 플러시 출발 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | B0 | 49 | 6.463 | 0 | 0 | 0 | 0 | 0 |
| 1 | A H=60분 | 41 | 7.724 | 60 | 60 | 60 | 60 | 1 |
| 1 | Q L=0.2 + 종료 | 22 | 14.394 | 429.267 | 1054.583 | 1122.600 | 1426.050 | 15 |
| 1 | HQ L=0.2 H=60분 | 41 | 7.724 | 60 | 60 | 60 | 60 | 1 |
| 2 | B0 | 48 | 5.451 | 0 | 0 | 0 | 0 | 0 |
| 2 | A H=60분 | 42 | 6.230 | 60 | 60 | 60 | 60 | 2 |
| 2 | Q L=0.2 + 종료 | 28 | 9.345 | 439.967 | 1202.433 | 1399.883 | 1425.000 | 25 |
| 2 | HQ L=0.2 H=60분 | 42 | 6.230 | 60 | 60 | 60 | 60 | 2 |

출처: https://github.com/huawei-noah/xingtian/blob/master/simulator/dpdp_competition/benchmark/instance_1/50_1.csv ; https://github.com/huawei-noah/xingtian/blob/master/simulator/dpdp_competition/benchmark/instance_2/50_2.csv ; https://github.com/huawei-noah/xingtian/blob/master/simulator/dpdp_competition/benchmark/instance_1/vehicle_info_5.csv .

사례 1 탐색 격자(각 셀 U_q%; 모든 셀 P90은 해당 H와 같았음):

| L \ H | 30분 | 60분 | 120분 |
|---|---:|---:|---:|
| 0.1 | 7.197 | 7.540 | 7.917 |
| 0.2 | 7.197 | 7.724 | 8.120 |
| 0.4 | 7.197 | 7.724 | 8.120 |

해석: 첫 사례에서 동률 규칙에 따라 0.2/60 선택. 두 번째 사례의 HQ는 기준선에 비해 약 +0.779%p, 6회 출발 감소이지만 시간 단독과 결과가 같다. 순수 수량은 종료에 수많은 주문이 밀려 늦어진다. 즉, 제한된 OD와 희박한 화물 흐름에서 혼합 정책의 추가 수량 조건이 유용하다는 증거는 없다. 오히려 시간 정책만으로 같은 결과가 나왔다. 60분 기다리는 비용을 평가하지 않았으므로 경제성 결론은 not found. 사례별 50건은 작은 표본이고 독립 사례가 두 개뿐이므로 유의성 및 일반화 성능은 계산하지 않는다.

### 7.4 동일 계산 재현 코드(표준 Python, 두 CSV만 사용)

아래 파일을 로컬에서 저장하여 실행한다. 원 자료는 GitHub에서 직접 얻거나 다운로드한 CSV를 인자로 지정한다. 15 팔레트는 검증된 차량 CSV의 값이다. 실행 전에 Git blob hash를 비교할 수 있다. 이 코드는 보고서의 실제 JavaScript 계산을 동일 규칙으로 옮긴 것으로, 전체 원본 ICAPS 평가기의 일부가 아니다.

~~~python
import csv, math, sys
from collections import defaultdict
from pathlib import Path

INF = math.inf

def sec(s):
    h, m, z = map(int, s.split(":"))
    return h * 3600 + m * 60 + z

def read(path):
    with Path(path).open(newline="", encoding="utf-8-sig") as f:
        all_rows = [
            (sec(r["creation_time"]), r["order_id"], float(r["demand"]),
             (r["pickup_id"], r["delivery_id"]))
            for r in csv.DictReader(f)
        ]
    rows = [r for r in all_rows if 0 < r[2] <= 15]
    excluded = [(r[1], r[2]) for r in all_rows if not 0 < r[2] <= 15]
    return rows, excluded

def run(rows, L, H, cap=15, end=86400):
    lanes = defaultdict(list)
    for r in rows:
        assert 0 < r[2] <= cap and 0 <= r[0] < end
        lanes[r[3]].append(r)
    departures, waits = [], []
    for rs in lanes.values():
        rs.sort(key=lambda r: (r[0], r[1]))
        queue, j = [], 0
        while j < len(rs) or queue:
            arrival = rs[j][0] if j < len(rs) else INF
            timer = min(queue[0][0] + H, end) if queue else INF
            t = min(arrival, timer)
            while j < len(rs) and rs[j][0] == t:
                queue.append(rs[j])
                j += 1
            while queue:
                total, k = 0, 0
                while k < len(queue) and total + queue[k][2] <= cap:
                    total += queue[k][2]
                    k += 1
                assert k > 0
                if not (k < len(queue) or total >= L * cap
                        or t >= queue[0][0] + H or t >= end):
                    break
                batch, queue = queue[:k], queue[k:]
                departures.append((t, total))
                waits.extend(t - r[0] for r in batch)
    assert len(waits) == len(rows)
    assert sum(v for _, v in departures) == sum(r[2] for r in rows)
    assert min(waits) >= 0
    waits.sort()
    def quantile(p):
        return waits[math.ceil(p * len(waits)) - 1] / 60
    return (
        len(departures),
        round(100 * sum(v for _, v in departures) / (cap * len(departures)), 3),
        *[round(quantile(p), 3) for p in (0.5, 0.9, 0.95, 1.0)],
        sum(t == end for t, _ in departures)
    )

for path in sys.argv[1:]:
    rows, excluded = read(path)
    print(path, len(rows), len({r[3] for r in rows}),
          sum(r[2] for r in rows), excluded)
    for name, L, H in [("B0", 0, 0), ("A", INF, 3600),
                       ("Q", .2, INF), ("HQ", .2, 3600)]:
        print(name, run(rows, L, H))
    for L in (.1, .2, .4):
        for H in (1800, 3600, 7200):
            print("grid", L, H // 60, run(rows, L, H))
~~~

~~~sh
git clone https://github.com/huawei-noah/xingtian.git
cd xingtian/simulator/dpdp_competition/benchmark
git hash-object instance_1/50_1.csv instance_2/50_2.csv
python /path/to/l102_replay.py instance_1/50_1.csv instance_2/50_2.csv
~~~

원본 파일과 코드 출력의 SHA/실행 환경을 고정할 것을 권장한다. git autocrlf 설정 등으로 작업트리의 바이트 표현이 달라지면 Git 객체 SHA를 원격의 blob과 직접 비교한다.

### 7.5 실제 m³ 지표의 별도 검산과 반증용 합성 사례

공개 화물 CSV에 실제 부피가 없어 U_V의 외부 검증은 not found. 하지만 계산식을 테스트할 **가상 부피 사례**는 명시적으로 만들 수 있다. 본 보고서 자체 정의(외부 사실 아님): 10m³ 트레일러, 동일 OD, 중량·가용·물리 제약은 충족, 상하차/운행시간 없음, H=60분 L=0.2 동결. (시각 분, 부피 m³) 입력과 결과:

| 사례 | 입력 | B0 출발 수/U_V/P90 | HQ 출발 수/U_V/P90 |
|---|---|---|---|
| 밀집 | (0,1.5),(10,1.5),(20,3),(90,2),(100,1),(160,3) | 6 / 20% / 0분 | 4 / 30% / 60분 |
| 희박 반례 | (0,1),(120,1),(240,1),(360,1) | 4 / 10% / 0분 | 4 / 10% / 60분 |

밀집 사례 HQ는 10, 20, 90, 160분에 출발하여 각각 3, 3, 2, 4m³를 싣는다. 주문 대기는 10,0,0,0,60,0분. 희박 사례는 모두 60분 기다리고 합적 추가 이익이 없다. 이는 원 데이터에서 도출한 m³ 환산 수치가 아니며 본 보고서의 수기 검산 사례이다. 지표 코드에는 cap=10, 해당 시각×60, 동일 OD, m³ 값을 입력하여 같은 산술을 확인할 수 있다. 이 반례의 논리만으로 실제 TAKT에서 어느 비율이 최적인지는 결정할 수 없다.

## 8. TAKT 본실험과 판정 계약: 외부 공개 자료에서 내부 실측으로 연결

### 8.1 검증 층 분리

1층 — 불변조건: 화물 ID 보존, 한 화물의 동시 중복 적재 금지, 트랙터/트레일러 교체, 각 정류점 상하차 중간 상태, 빈 이동. ICAPS LIFO와 3L-PDP reloading ban을 사용하여 참/거짓 사례를 구성한다. (https://arxiv.org/abs/2202.01256 ; https://doi.org/10.1016/j.ejor.2017.05.034)

2층 — 온라인 정책: EURO greedy/lazy/oracle 분리 구조와 Huawei 주문 이벤트를 사용하고 정책 입력/시뮬레이터 실제 미래 스트림을 분리. ORTEC 데이터 라이선스 때문에 상업 배포판에는 원자료를 그대로 넣지 않는다. (https://github.com/ortec/euro-neurips-vrp-2022-quickstart)

3층 — 도크/합적: Torbali–Alpan 및 Ojha 입력으로 차량 도착과 화물 준비의 차이, 인력/도크 제약, 결합 manifest를 검증. 원본의 도크·처리시간을 임의 변경했다면 별도 문제 ID로 기록한다. (https://data.mendeley.com/datasets/bgbspn8bxm/1 ; https://zenodo.org/records/13999430 ; https://doi.org/10.1007/s12293-025-00462-6)

4층 — 외부 타당성: DT-DISPO의 계획 여행 패턴과 TAKT의 여행/차량 패턴을 비교. 실제 출발 정책 정답으로 사용하지 않는다. 실제 제조 데이터의 ready/departure 관측 확보 후 2절 스키마로 비교한다. (https://doi.org/10.1016/j.dib.2026.113019)

5층 — 최종 프로젝트 효과: 기준판 현재 정책과 시간/수량/HQ/S 후보를 동일 시드에서 짝짓고, 정지/지각/운송 비용과 정시율을 함께 판정. 외부 연구가 직접 검증하지 않는 TAKT 고유 단계이다.

### 8.2 지연 꼬리, 가용 자원, 종료 상태

동일 코호트 C={i:r_i≤T_eval}를 고정한다. 판 끝에 출발하지 않은 주문을 제외하거나 0분 처리하지 않는다. 두 정책 모두 새 주문 유입을 끝낸 후 C를 drain하는 후속 평가, 또는 미완료를 우측 검열로 보고한다. 종료 시 대기 하한은 (T_eval-r_i)이며 완료된 것으로 처리하지 않는다. drain 결과는 기존 판 장부와 분리하고 실제 판을 바꾸지 않는다. 사용자 제공 프로젝트 브리프에는 종료시 미완료 작지 지각 비용 누락 가능성이 있으므로, 해당 원인으로 정책이 좋아 보이는지 함께 검사한다(내부 가정).

각 판의 utilization, W P50/P90/P95/P99, 기한 초과 T, 미출발/미인도 비율, 주문수 N, 출발 수 D, 도크 대기, 적재 작업시간, 트랙터 대기, 트레일러 대기, 물리 위반 및 새로 막힌 작지 수를 각각 저장한다. P99를 추정할 데이터가 충분한지 N과 함께 제시한다. 공개 자료는 부품 단위 검증이고, 실제 정책 효과에 관한 신뢰구간은 TAKT 실행 결과로만 산출한다.

### 8.3 제안하는 반증 기준

정책 채택과 수치 최적화를 분리한다. 먼저 사전등록할 항목은 상대 비용 허용치 δ_C, 정시율 허용 하락 δ_OTIF, 허용 지연 분위수 H_service, 최소 개선량 δ_U, 새 법적/물리적 위반 0, 추가 blocked work order 금지이다. 승인된 δ 값은 not found. 아래는 임의 설정 예시가 아닌 부등식 형태이다.

$$
\Delta U_b=U_{\rm candidate,b}-U_{\rm baseline,b},\qquad
\Delta C_b=C_{\rm candidate,b}-C_{\rm baseline,b}.
$$

b는 같은 외생 입력을 공유하는 시드 쌍. 비용·정시율·지연·적재율을 각각 별도로 평가한다. 사전 지정된 비열등/개선 계약을 사용하며 사후에 δ를 바꾸지 않는다. 실제 쌍 수는 검정력 및 판 간 변동성을 바탕으로 정한다; 이번 2개 소규모 사례는 추론용 표본이 아니다.

다음 조건에서 후보 정책을 기각 또는 보류한다.
- 홀드아웃에서 ΔU의 개선이 사라지거나 δ_U 미달이고 지연만 증가함.
- P90 또는 P95가 서비스 한계를 넘음, 또는 마감 미완료/정지 비용이 증가함.
- HQ가 단순 시간 A와 동등한 결과인데 추가 연산·상태관리 비용만 늘어남: 수량 임계값의 추가 효용 주장을 기각.
- 출발 시 용량은 충족했지만 후속 정류점에서 수량/물리/LIFO/도크/법적 제약 위반 발생. 성능 이전에 F 판정 자체를 기각.
- 정책 개선 효과가 무제한 차량 또는 무제한 도크, 실제 미래 노출, 종료 플러시 예외에서만 발생함.
- 수량 대체 적재율 U_q 상승을 실제 m³ U_V 증가로 해석하는 오류가 발견됨.

도크 완화가 결과를 뒤바꾼 외부 실례: https://doi.org/10.1007/s12293-025-00462-6 . 온라인 정책과 사후 oracle 구분 근거: https://github.com/ortec/euro-neurips-vrp-2022-quickstart . 총 리드타임 포함 근거: https://doi.org/10.1287/serv.2022.0042 . 이번 공개 CSV 제한적 비교는 HQ의 추가 효용이 입증되지 않는 반례이며, 이를 실제 제조정책의 최종 거부로 확대하지 않는다.

## 9. 수집·재현 자산의 등록 규격과 시행 순서

제안: 연구 라이브러리의 각 evidence asset에 source_url, paper_doi, data_doi, retrieved_at, version/ref, blob_sha 또는 archive checksum, licence_code, licence_data, access_status, observation_unit, units, planned_or_actual_or_simulated, time_zone, missing_fields, transformation, excluded_records, validation_scope, invalidation_test, source_provenance를 등록한다. 특히 외부 라이선스가 확인되지 않은 파일은 다운로드 링크와 메타데이터만 기록하고, 재배포 자산에 편입하지 않는다. CC BY 4.0과 CC BY-NC 4.0의 권리 차이는 https://creativecommons.org/licenses/by/4.0/ 및 https://creativecommons.org/licenses/by-nc/4.0/ 참고.

우선순위 제안: (1) ICAPS 원본 64 사례 중 규모별 입력과 도크/LIFO 검사, (2) Torbali–Alpan의 60개 입력 및 3L-PDP 적재 상태, (3) EURO 비교용 정책 및 Lan ICD의 의사결정 코드 패턴, (4) DT-DISPO 권리 확인 후 시간창/차량 수준 검증. 실제 실측 ready/manifest/departure가 부족한 상태에서 전체 임계값을 교정 완료로 기록하지 않는다.

이번 보고서의 확인 범위: 기존 L102 원문 열람, 공개 1차 문헌·공식 데이터 설명·저장소 README/공개 파일 조사, Huawei CSV 두 개와 차량 CSV 직접 읽기 및 제한적 재현 계산 완료. Zenodo 일부 접근 제한으로 모든 원시 ZIP/CSV를 내려받아 검사하지 않았으며 전체 공개 솔버를 빌드·실행하지 않았다. 실제 생산 결합 TAKT 실험 미실행. 소량 필터, OD 고정, 무한 가용 차량, 24시간 플러시, 탐색 격자, 예시 60분 제한 등은 본 보고서에서 선언한 선택이다. 라이선스·실측 필드가 확인되지 않은 항목은 not found로 보존하였다.

## 10. 이 시각이 우리 사례에서 바꾸는 것 → 근거

| TAKT에서 바꿀 사항 | 판단과 적용 범위 | 근거 URL |
|---|---|---|
| 합적 임계값을 단일 비율이 아닌 온라인 출발/보류 시험으로 등록 | 확립된 공개 비교 구조; 현재판과 동일 자원으로 검증 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://doi.org/10.1287/trsc.2023.0111 |
| 제조 주문의 공개 기준 입력부터 도입 | Huawei는 제조공장 간 동적 주문·팔레트·도크를 함께 검증; 실제 m³/출발 측정 아님 | https://arxiv.org/abs/2202.01256 ; https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition/benchmark |
| 시간 단독을 반드시 혼합 정책의 비교 팔에 둠 | 공개 CSV 재현에서 HQ와 시간 단독 결과 동일; 개선 주장 기각 가능 | https://github.com/huawei-noah/xingtian/blob/master/simulator/dpdp_competition/benchmark/instance_1/50_1.csv ; https://github.com/huawei-noah/xingtian/blob/master/simulator/dpdp_competition/benchmark/instance_2/50_2.csv |
| 주문 준비·도크·출발 사건을 분리하여 로그화 | 크로스도크 자료의 반입차량-팔레트 관계 및 반출 기한 활용 | https://data.mendeley.com/datasets/bgbspn8bxm/1 ; https://zenodo.org/records/13999430 |
| 도크 수·차량 수·평가기 버전을 동결 | 도크 무제한 완화에 의한 비교 오류가 독립 연구에서 확인됨 | https://doi.org/10.1007/s12293-025-00462-6 |
| 각 정류점의 실제 적재 상태와 동일 물체 위치를 검사 | 3L-PDP 재적재 금지 및 3D 지지 제약의 반례; 단순 부피 합만으로는 부족 | https://doi.org/10.1016/j.ejor.2017.05.034 ; https://doi.org/10.1016/j.ejor.2025.10.010 ; https://github.com/felicze/3l-cvrp |
| 팔레트 환산과 m³ 적재율을 구별, 실제 물리 분모 별도 등록 | Huawei capacity/demand 단위가 표준 팔레트임 | https://arxiv.org/abs/2202.01256 |
| 외부 독일 실제 여행 기록은 패턴 점검에만 사용 | DT-DISPO 시간창은 실제 출발이 아니며 직접 임계값 식별 불가 | https://doi.org/10.1016/j.dib.2026.113019 ; https://zenodo.org/records/19052657 |
| 후보의 미래 이용 금지, 실제 도착 스트림과 예측 분리 | ICD 표본 시나리오와 대회 oracle 구별 | https://arxiv.org/abs/2308.14476 ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart |
| 평균만 보지 않고 출발 지연·인도 지연의 꼬리와 완료 코호트 판정 | 리드타임 전체를 다루는 연구 및 공개 입력 재현의 수량 정책 지연 반례 | https://doi.org/10.1287/serv.2022.0042 ; https://github.com/huawei-noah/xingtian/blob/master/simulator/dpdp_competition/benchmark/instance_2/50_2.csv |
| 실제 제조 manifest+ready+actual departure+trailer m³ 근거 확보 전에는 경험적 임계값 미검증으로 유지 | not found; 위 공개 자산의 필드 차이로 직접 검증 불가 | https://arxiv.org/abs/2202.01256 ; https://data.mendeley.com/datasets/bgbspn8bxm/1 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ |
