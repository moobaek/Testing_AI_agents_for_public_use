---
id: X006-webgpt-practice
question_id: X006
domain: dispatch-loading
source: webgpt-practice
title: 재사용 자원의 온라인 매칭 한계
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #6 — 트럭을 일회성 자원으로 보는 점수 대신 재사용 가능성이 실제 선택 순위를 바꿀 근거가 있는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X006 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 희소 순회 차량의 재사용 자원 배차 — 현장 실무·표준·벤더 관점

조사일: 2026-11-28. 대상: TAKT 지역 제조 물류 시뮬레이터의 X006. 기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X006/webgpt.md (조회 시 blob SHA 121da7c037218961cbc10cee6f46f7c9f4af5423)를 GitHub 연결로 읽었다. 그 문서에는 경쟁분석의 상세 증명·의사코드, 논문별 수치, 16,640개 작은 그래프 검사, 29대 합성 45개 실행과 재현 코드가 있다. 이번 문서는 그것을 재작성하지 않고 자동차 OEM의 EDI, 자산 및 제약 모델, 적재 안전, 실제 회전시간 계측, 현장형 배차와 동결/재계획을 추가한다. 이론 수치는 실무 이전 가능성을 판정하는 데 필요한 만큼만 교차 확인한다. 딥리서치를 사용하지 않았다.

## 0. 결론과 적용 판정

**결론: 재사용 자원의 경쟁분석에서 현장으로 이전할 가장 유용한 것은 경쟁비율 자체가 아니라 차량이 다음 일을 할 수 있게 되는 조건의 정의, 유연한 자산을 남겨 두는 규칙, 현재 공개된 요청끼리의 제한적 배치 배정, 그리고 동일 제약을 가진 정답지이다.** 현장 제품 문서에서 확인되는 접근은 제약을 무시한 무작위 순위가 아니라 자산 가용 달력, 운전자·견인차·장비 결합, 화물별 적합성, 시간창, 실제 완료 이벤트와 변경 불가 경로 구간을 함께 다루는 방식이다. 근거: Oracle Transportation Management Fleet Management 26C https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/asset_mgt/about_fleet_management.htm ; SAP TM Incompatibilities https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/8ba9663c23fe4930b93e6e594069a754.html?locale=en-US&version=LATEST ; Google Route Optimization API https://developers.google.com/maps/documentation/route-optimization/reference/rpc/google.maps.routeoptimization.v1 .

판정은 다음과 같다.

| 판정 | 이번 관점이 바꾸는 것 | 근거 |
|---|---|---|
| 채택 권고 | 트랙터·트레일러·운전자·화물·정차·운송요청 ID를 각각 보존하고 결합/해제와 실제 가용화 이벤트를 별도로 기록한다. | https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/asset_mgt/power_unit_mgr.htm?agt=index ; https://support.gs1.org/support/solutions/articles/43000734430-how-do-the-various-parts-of-the-gs1-system-come-together- |
| 채택 권고 | 하역 후 총중량이 감소해도 축하중이나 고박 조건이 악화될 수 있으므로 매 정차의 출발 직전 재검증을 강제한다. | https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan |
| 시험 | 실제 관측 시각을 가진 ETA 및 도크 대기 분포를 사용하고, 현재 공개된 대기 요청의 제약이 엄격한 것부터 배차하는 기준을 추가한다. | https://www.vda.de/en/news/publications/publication/vda-4945---transport-status-report-with-edi-v-3.2-2026-10 ; https://doi.org/10.1002/nav.22089 |
| 시험 후 보류 | 고정 주기 배치·재순위화. 이번 독립 합성 시험에서 29대의 2틱 배치 규칙은 강한 즉시 배정 규칙보다 평균 처리량이 낮고 대기가 증가했다. | 본문 8~9절 자체 실행; 실무 동기 https://www.uber.com/us/en/marketplace/matching/ ; https://sumo.dlr.de/docs/Simulation/Taxi.html |
| 기각 | 0.589, 0.505, 0.632를 실제 공장의 비용·정시율 보장으로 사용하거나 29대를 하나의 대량 동질재고로 간주한다. | https://pubsonline.informs.org/doi/10.1287/moor.2022.0242 ; https://pubsonline.informs.org/doi/10.1287/opre.2021.0695 |
| 미완료 | 실제 TAKT의 29대 봉인판 replay, OEM 운영로그에서의 새 정책 성과. not found. | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/sources.json ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X006/webgpt.md |

근거 등급: [표준·법령]은 적용 범위와 판본이 특정된 규정/권고, [벤더 기능]은 공개 문서상 지원 기능이지 시장 전체의 관행 또는 성과 보장이 아님, [현장 사례]는 실제 운영자료를 포함한 논문·기업 사례, [잠정]은 자체 보고 또는 내부 프로젝트 측정, [직접 유도/제안]은 본 연구의 수학·실험·설계, [not found]는 이번 검색 범위에서 확인되지 않은 항목이다. 서로 다른 국가의 규정·벤더 기본값을 혼합하여 운영 규격으로 확정하지 않는다.

### 0.1 조사 범위, 가정, 접근 한계

검색은 VDA/Odette/Volkswagen OEM 문서, GS1, ISO, VDI, EU 법령, 영국 DVSA, SAP·Oracle·Google, Uber, Eclipse SUMO, ATRI, Chicago 시 공개자료, 자동차 공급망 운영자료가 있는 논문에 집중하였다. 세 시드 링크의 출판사/기관 초록도 다시 열었다. Volkswagen EDI PDF는 본문을 확인했으나 스크린샷 조회 실패; GS1 가이드 p.15는 본문 및 페이지 이미지 확인. SAP·Oracle 일부 페이지, ATRI·Wiley·ScienceDirect 일부 링크의 직접 열기는 403 또는 캐시 오류였으므로 해당 검색에서 노출된 발행자 본문/표/초록에 한정한다. ISO/VDI 유료 본문 전체와 EN 12195-1 계산 표의 정확한 판본별 상세는 not found. 아래의 안전 모델은 설계 검증용이며 정식 적재 설계 인증이 아니다.

내부 브리프는 Leipzig 24,780틱, 1틱=30초, 29대 조건, 공장 BOM의 모든 구성품이 필요하다는 사실을 제시한다. 빈 복귀 제거 실험의 15짝에서 OTIF +3.06%p, 총비용 +3.27%(방향 미확정), 도크 대기 약 1.7배라는 잠정 내부 측정이 있다. 이는 현장 업계 평균이 아니다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

실제 엔진 소스·실행 환경 및 봉인 시드 접근: 기존 보고서가 확보하지 못했다고 기록했다. 이번에도 GitHub 연결로 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/sources.json 의 내부 원본 기준 경로와 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/.gitmodules 를 확인했으나 platform_all의 읽을 수 있는 파일 본문을 확보하지 못했다. 실제 판에서 29대를 재생했다는 주장은 하지 않는다. 대신 새로운 독립 대체 실험을 수행했다. 외부 주문 고정, 같은 합성 자산 제약, 동일 오프라인 기준은 만족하지만 실제 장부·도로·BOM·휴식 규정을 모사하지 않는 수학적 축소판이라는 점을 명시한다.

## 1. 현장에서는 요청과 자산을 어떻게 구분하는가

### 1.1 자동차 EDI: 미공개 미래와 사전 공개된 계획은 다르다

[표준·OEM 사례] Volkswagen Konzernlogistik, Change Management Logistics Service Provider EDI 2023, p.8은 자동차 자재 운송의 업무 단계별 메시지를 구분한다. 다음 표의 메시지와 발신자는 VW 공개 문서에 근거한다(해당 OEM의 구현 예이며 모든 자동차 업체의 동일 구현을 주장하지 않는다).
출처: https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf .

| 업무 단계 | EDI 예시 | 실제 발생과 계획의 구별 | TAKT에 추가할 기록(제안) |
|---|---|---|---|
| 수요 일정/호출 | VDA 4984, OEM | 공개된 수요 전망/호출 | announcedAt, version, forecast/firm 구별 |
| 운송 주문 | VDA 4933 T1, 공급사 | 출하 예정 운송 | requestId, issuedAt, pickup/delivery 창 |
| 출하 통지 | VDA 4987, 공급사 | 실제 출하 정보 | shipmentId, freightId, actualDispatchAt |
| 운송 상태 | VDA 4945, 운송사 | 운송 중의 사건 | legId, vehicleId, eventAt, receivedAt |
| 수령 | 수령처 | 실제 인도 | actualReceiveAt, 수량, 상태, 재고 반영 사건 |

VDA 4945 V3.2(2026-10)의 공개 소개는 운송 과정의 정의된 사건을 일관되게 기록하고 업체 간에 전송하기 위한 권고임을 확인한다. 버전별 전체 코드 목록 및 필수 세그먼트의 상세 비교는 not found. 출처: https://www.vda.de/en/news/publications/publication/vda-4945---transport-status-report-with-edi-v-3.2-2026-10 . VW의 실제 메시지 배포 목록에는 VDA 4933 T1 material transport order와 VDA 4987 despatch advice가 별도 항목으로 있다. 출처: https://volkswagen-group-business.de/one-kbp-pub/en/kbp_public/information/communication_1/elelctronic_data_interchange__edi__neu/basicpage_for_general_pages__html_37.html .

[제안] 비선견 정보 집합을 실제 이벤트 시각만으로 정의하면 안 된다. 메시지가 늦게 도착할 수 있기 때문이다. 이벤트 e의 발생시각 a_e, 정책이 관측한 수신시각 v_e, 계획의 발행시각 p_e(모두 틱)를 분리한다.

$$\mathcal F_t=\sigma(S_0,\{e:v_e\le t\},\{m:p_m\le t,\ v_m\le t\},\xi_{\le t}).$$

여기서 m은 계획 메시지, $\xi$는 정책용 난수. 현재 시각보다 나중에 실행될 예정인 일이라도 이미 발행되고 수신된 계획이면 알려진 정보로 쓸 수 있다. 아직 생성되지 않은 작지, 나중에 발생할 실제 도크 지연, 또는 테스트 시드의 미래 난수는 사용할 수 없다. 과거 요청 공개시각과 향후 픽업 가능시각을 혼동하지 말아야 한다. 예를 들어 08:00에 수신한 10:00 픽업 주문은 08:00의 예약 후보일 수 있지만 실제 상차는 10:00 이후에만 한다. 이는 설명용 가상 시각이며 OEM의 운영 수치가 아니다. 기존 게임의 외부 요청 공개 규약을 변경하지 않고, 이미 공개된 정보만 사용한다.

### 1.2 자산 ID·부착관계·위치

[표준] GS1의 GIAI는 개별 자산, GRAI는 회수 가능한 자산, SSCC는 물류 단위 식별에 쓰인다. EPCIS/CBV 2.0 구현 가이드(GS1, 2023-03 ratified, p.15)는 물류 이벤트를 대상·시각·위치·업무맥락·센서 조건으로 표현한다. 출처: https://support.gs1.org/support/solutions/articles/43000734430-how-do-the-various-parts-of-the-gs1-system-come-together- ; https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ . 게임에서 반드시 실물 GS1 코드를 발급해야 한다는 뜻은 아니다.

[벤더 기능] Oracle OTM 26C는 운전자, power unit(트랙터), equipment, 자산 가용 달력 및 work assignment를 구분한다. OTM Power Unit 26A는 장비-트랙터 결합에 effective/expiration date를 사용하며 중첩 기간에 장비를 다른 트랙터에 동시에 할당하지 않는다. Driver Manager에는 달력 시간이 겹치지 않는 복수 운전자의 트랙터 공유도 있다. 출처: https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/asset_mgt/about_fleet_management.htm ; https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/asset_mgt/power_unit_mgr.htm?agt=index ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/asset_mgt/driver/driver_manager.htm .

[벤더 기능] SAP TM 2025 FPS01의 combination resource는 고정 결합을 나타낸다. 반면 SAP SCM의 Trailer 문서는 적재 후 연결과 이후 단계에서 다른 차량이 사용할 때의 연결 해제를 별도 활동으로 다룬다. 공개 문서에 나오는 기능은 서로 다른 제품/릴리스이므로 단일 버전의 완전 지원으로 확대하지 않는다. 출처: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/7f5549480717417695a507434980c980.html?locale=en-US ; https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/a4c0b954fad241e6b1335aa80c917cba/4027c9535f267414e10000000a174cb4.html .

[직접 설계] 최소 도메인 모델:

| 자료형 | 식별자 및 상태 | 가용화 조건 |
|---|---|---|
| tractor | tractorId, 위치, 공차 kg, 현재 결합, 정비/운행 상태 | 이전 배정 종료 또는 합법적 연결 해제, 자체 사용 가능 |
| trailer | trailerId, 위치, 허용 축중/치수, 화물 집합, 결합 상대, 적재/고박 상태 | 연결 해제와 필요한 작업 완료, 적합한 트랙터·화물 조합 존재 |
| driver | driverId, 자격, 교대/휴식, 운전 잔여 | 기존 법규·근무시간 충족, 중복 배정 없음 |
| load unit / freight | freightId, 품목, 수량, 중량, 치수, 외부 요청 및 상하차 상태 | 실물 픽업 가능, 기존 예약 없음, 필요한 포장/취급 조건 충족 |
| stop | stopId, 장소, 작업 종류, 도크, 예약창, 실제 완료 | 실제 서비스 완료 및 출발 승인 |
| request / tour | requestId, 공개시간, due; tourId와 불변 확정 경로 | 재사용되는 자산 아님; 요청 완료/잔여 작업 관리 |

위 모델의 필드 이름은 본 연구 제안이다. 실제 입고 후에는 게임 재고가 (plant,item) 수량으로 합쳐진다고 알려져 있으므로, 운송 추적용 ID가 입고 이후 실제 물리 lot을 보장한다고 표시하지 않는다. 내부 모델 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 1.3 호환 그래프를 자산 조합과 정차 상태로 바꾸기

[표준] ISO 1726-1:2000(2023년 재확인)은 일반 화물용 트랙터와 세미트레일러 간 교환 가능성에 필요한 기계적 인터페이스 치수 범위를 다룬다. 세부 치수표는 not found. 출처: https://www.iso.org/standard/22850.html . 이 규격을 준수하는 것만으로 화물·도크·운전자 적합성이 자동 보장되지는 않는다.

[벤더 기능] SAP TM의 incompatibilities에는 차량 크기, 냉장 적합성, 램프·측면 하역 가능성 및 운전자 자격의 예가 포함된다. 출처: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/8ba9663c23fe4930b93e6e594069a754.html?locale=en-US&version=LATEST .

[제안] 후보 a=(i,h,k,P)는 트랙터 i, 트레일러 h, 운전자 k, 공개된 운송요청으로 만든 순회 P의 조합이다. 현재 상태 S_t에서

$$E_t(a)=1\{A_i A_h A_k=1\}1\{L_i=L_h=L_k\text{ 또는 적법한 접근 경로 존재}\}1\{\operatorname{Legal}(a,S_t)\}.$$

각 A는 0/1, L은 관측 위치. 빈 이동으로 합류하는 경우 그 이동의 소요시간·점유·법적 제약을 실제로 계산한다. Legal은 기존 엔진의 모든 하드 제약을 호출한다. 여러 자산을 공유하는 두 후보를 동시에 선택하지 못하도록, 현재 배치에서 후보별 선택 변수 x_a에 대해

$$\sum_{a:u\in a}x_a\le1\quad(\forall u\in\{\text{tractor,trailer,driver,exclusive freight}\}),\quad x_a\in\{0,1\}.$$

이는 동시 출발 시의 제약이며 미래 전체의 점유는 시간 구간으로 검사한다. 한 트럭=한 정점인 이분 매칭은 모든 자산이 고정 결합이고 정차 계획이 미리 실행가능할 때의 특수 경우이다. 후보 조합은 일반적으로 단순 이분 매칭이 아니라 여러 자원 제약을 가진 정수 선택이다.

## 2. 적재와 정차의 물리적 실행가능성 — 합법성은 점수가 아니다

### 2.1 공식 규정 및 공개 지침

| 출처 | 범위/수치 | TAKT 검사에서의 의미 |
|---|---|---|
| EU Directive 2014/47/EU, Annex III, 2014, Official Journal L127 | 화물 중량에 대해 전방 0.8, 측방 0.5, 후방 0.5의 가속/감속에 따른 힘을 견디는 고박과 전도 방지; 최대·필요 최소 축하중 고려 | 실제 중량과 배치에 따른 고박·축하중 검사. 유럽 사례의 참조이며 다른 국가에 자동 적용 금지. https://eur-lex.europa.eu/eli/dir/2014/47/oj/eng |
| EN 12195-1, EN 12640, EN 12642, EN 12195-2/3/4 | 위 지침 Annex III에 열거: 고박력, 고박점, 차량 차체 강도, 벨트·체인·와이어 로프 | 세부 산식·판본 및 인증 한계는 표준 본문 확보 전 not found. https://eur-lex.europa.eu/eli/dir/2014/47/oj/eng |
| VDI 2700 Blatt 4, 2026-01, load distribution plan | 축 최대값뿐 아니라 조향/구동 축 최소 하중과 좌우 바퀴 하중 차이 제한을 고려 | 차량별 적재 분포 계획을 데이터로 가져온다. 유료 26쪽 원문은 not found. https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan |
| ISO 1726-1:2000 | 트랙터·세미트레일러의 기계적 교환가능성 치수 | 결합 종류별 체크. https://www.iso.org/standard/22850.html |
| EU Directive 96/53/EC Annex I, 2019-07-10 통합본 | 예시: 2축 트랙터+3축 세미트레일러 또는 3축 트랙터+2/3축 세미트레일러 40 t, 지정 복합운송은 조건에 따라 42/44 t, 구동축 11.5 t, 국제운송에서 구동축군 최소 총적재중량의 25% | 40t는 적재량이 아니라 차량 조합의 허용 질량 예시; 국가별 예외 및 최신 개정/차량 승인값을 별도로 검증한다. 2026 현재 모든 노선의 한계로 쓰지 않는다. https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A01996L0053-20190710 |
| DVSA(영국), Securing loads on HGVs and goods vehicles, 2023 | 중간 상하차가 총중량·축중·안정성에 미치는 영향을 고려; diminishing load effect 경고 | 다중 정차 검사 명분. 영국 지침이 Leipzig의 법령인 것은 아니다. https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics |
| EU Regulation 561/2006 | 운전·휴식 규제 | 기존 판이 쓰는 법적 제약을 그대로 실행; 적용 예외/개정 확인 없이 본 보고서에서 법률 모델 변경하지 않는다. https://eur-lex.europa.eu/eli/reg/2006/561/oj |

[직접 유도] 질량 m(kg), 중력가속도 g(m/s²), 화물에 대해 요구되는 전방 수평 힘의 크기 $F_{\rm forward}=0.8mg$ (N), 측방·후방 $0.5mg$. 이는 위 EU 규정의 요구 하중을 표현한 것이며, 실제 필요한 벨트 수와 마찰/각도/차체 강도 계산은 EN 12195-1 및 장비 사양이 필요하다. 단순히 총 고박 강도를 더해 위 수치 이상이면 충분하다고 단정할 수 없다.

### 2.2 정차별 검사와 감량 효과의 구체적인 회귀 사례

[제안] 적재 집합 M에서 하역 집합 U와 상차 집합 B를 실제 정차의 순서에 따라 처리한다. 물류 단위 f의 질량 m_f(kg), 체적 v_f(m³), 화물 무게중심 x_f(m), trailer floor geometry를 입력한다.

$$M_{k,\rm out}=(M_{k,\rm in}\setminus U_k)\cup B_k,\quad W_k=W_{\rm tare}+\sum_{f\in M_k}m_f.$$

$W_{\rm tare}$는 해당 차량 조합의 공차 kg. 모든 구간에서 $W_k\le W^{\max}$, 축군별 최소/최대, 실제 비중첩 적재, 취급 호환, 고박, 상하차 접근을 만족해야 한다. 적재 체적의 합은 필요조건이며 충분조건이 아니다. 화물 인도와 후속 픽업 사이에 이동이 없더라도 작업 중 트레일러 안정성 및 도크 안전을 별도 검사할 수 있다. 관련 지침: https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/1-responsibility-for-load-security ; https://www.hse.gov.uk/workPLACETRANSPORT/checklist/section6.htm .

구조적 반례를 수치로 만든다. 두 지지점 간 거리 L=6 m, 공차에 의한 앞/뒤 지지반력의 질량 환산값 각각 2,000 kg, 앞 상한 6,500 kg, 뒤 상한 8,500 kg, 총 허용 15,000 kg로 **가정**한다. 이 수치는 실제 트레일러 승인값이 아니다. 화물 A=6,000 kg, x=1 m; 화물 B=3,000 kg, x=8 m(후방 돌출 지지부를 가진 단순 시험 구조). 지지점 위치 및 화물 배치는 설명용이다. 2지점 정역학 근사:

$$R_{\rm front}/g=2,000+\sum_f m_f(1-x_f/L),\qquad R_{\rm rear}/g=2,000+\sum_f m_fx_f/L.$$

R은 N이고 표는 kg로 환산한 값이다. 이 식은 힘·모멘트 평형에서 직접 얻으며, 트랙터의 조향축/구동축/킹핀/트레일러 축군을 모두 표현하는 실제 다축 모델이 아니다. 적재 후 고박, 실제 배치 및 동적 거동까지 검증된 것으로 간주하지 않는다.

| 화물 집합 | 총중량 kg | 앞 지지 kg | 뒤 지지 kg | 판정(가상 한계) |
|---|---:|---:|---:|---|
| A+B | 13,000 | 6,000 | 7,000 | 통과 |
| A만 | 10,000 | 7,000 | 3,000 | 앞 초과 → 실패 |
| B만 | 7,000 | 1,000 | 6,000 | 통과 |
| 없음 | 4,000 | 2,000 | 2,000 | 통과 |

상차 후 두 배송의 방문 순서를 전수 확인하면 A→B만 통과, B→A는 중간에 실패한다(2개 순열 중 1개). 총중량만 보면 둘 다 통과하여 1개 거짓 feasible을 만든다. 따라서 일반 보고서의 T03을 물리 회귀 사례로 더 구체화한다. 지지점 밖 하중과 앞 반력 변화가 원인이다. 재배치 가능한 경우에는 B 하역 후 A를 옮겨 재고박하는 명시적 시간·도크 활동을 별도 후보로 검토해야 한다. DVSA의 실무 경고 및 VDI의 적재 분포 계획에 해당하는 직접 구성 사례: https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan .

### 2.3 벤더의 하드/소프트 제약과 흔한 모델 오류

[벤더 기능] Google Route Optimization의 ShipmentModel은 화물-차량 호환, 픽업/배송, 시간창, 휴식, 비용 및 미수행 페널티 등을 모델링한다. 사용자 정의 loadDemands와 loadLimits는 같은 키로 연결된다. 주의: Vehicle의 loadLimits에 없는 유형 키는 무한으로 취급된다고 명시한다. 따라서 의도하지 않은 제약 누락의 원인이 될 수 있다. 출처: https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/ShipmentModel ; https://developers.google.com/maps/documentation/route-optimization/concepts/load-demands-limits .

Google의 timeWindows는 개별 방문의 작업 시작 시점에 적용되며 방문 완료가 창을 넘을 수 있다. 별도의 차량 운영시간 등은 지켜야 한다. 또한 loadLimits의 softMaxLoad는 단방향 적재 변화 경로에만 지원되고 pickup/delivery 혼합 경로에는 적용되지 않는다. 출처: https://developers.google.com/maps/documentation/route-optimization/concepts/time-windows ; https://developers.google.com/maps/documentation/route-optimization/concepts/load-demands-limits . SAP VSR 공개 설명도 차량/취급 능력과 incompatibility는 hard, 일부 요구 납기를 지연비용을 붙인 soft 조건으로 구분한다. 출처: https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/c5e165f3a1974bbdafa35108c2689c76.html .

[제안] 실제 안전·법률 위반을 높은 비용으로 허용하는 모델은 채택하지 않는다. 작지 납기 페널티와 상하차 불가능, 운전시간 불법, 법정 중량 초과를 구별한다. 창 [a,b]가 시작시간 창이라면 $a\le s_k\le b$; 완료시간 창이라면 $a\le s_k,\ s_k+\tau_k\le b$. $s_k,\tau_k$는 틱. API 문서와 게임의 due/arrival/close 의미가 같은지 검사한다. 점수가 아무리 좋아도 Legal 실패 후보는 제거한다.

## 3. 현장의 점유시간: 평균 순회시간만으로 희소성을 표현할 수 없다

### 3.1 실제 자동차 공급망 사례

[현장 사례] Florian Klug (2023; 온라인 2022), “Synchronization and stability in automotive transportation networks”, Naval Research Logistics 70(2), 165–183, https://doi.org/10.1002/nav.22089 ; 발행자 페이지 https://onlinelibrary.wiley.com/doi/10.1002/nav.22089 . 독일 대형 OEM과 지역 공급자 네 곳의 밀크런 실측 사례에서 고정 방문 순서, OEM 인접 인바운드 cross-dock, 중앙 운송계획 및 12개의 milk-run을 위한 차량 풀을 보고한다. 주별 호출량과 상하차량/교통의 변화가 순회시간에 영향을 준다.

| 지표 | 원문 Table 2 수치 | 30초/틱으로의 환산(직접 계산) |
|---|---:|---:|
| OEM 예정 운송 주기 | 7.85 h | 942틱 |
| 지역 밀크런 공급자의 평균 주기 | 7.81 h | 937.2틱 |
| 그 표준편차 | 0.80 h | 96틱 |
| 지역 C-supplier 평균/SD | 67.2/18 h | 8,064/2,160틱 |
| 전국 C-supplier 평균/SD | 153.6/85 h | 18,432/10,200틱 |
| 국제 C-supplier 평균/SD | 204/177 h | 24,480/21,240틱 |

단위 h는 시간, 1 h=120틱(프로젝트 단위에 따른 계산). C-supplier 운송주기는 트럭 한 대의 순회 점유시간과 동치가 아니다. 지역 밀크런 주기의 CV는 직접 계산 0.80/7.81≈0.1024(무차원). 이 자료를 Leipzig 29대의 동일 분포라고 가정하지 않는다. 원시 순회별 시계열, 트랙터·트레일러 분리 회전시간, 도크별 조건부분포, 우리 판에서의 F_i 독립성: not found. 실무적 교훈은 고정 순회계획이 있어도 실제 반환시각은 확정되지 않는다는 점이다.

[현장 사례] Anne Meyer, Boris Amberg (2018), “Transport concept selection considering supplier milk runs – An integrated model and a case study from the automotive industry”, Transportation Research Part E, DOI https://doi.org/10.1016/j.tre.2017.07.004 ; https://www.sciencedirect.com/science/article/pii/S136655451631002X . 자동차 인바운드의 point-to-point, area forwarding, milk-run을 함께 고려한 사례에서 저자들은 적재율이 50% 미만인 일부 밀크런도 다른 운송방식보다 비용상 유리할 수 있다고 보고했다. 이는 사례 결과이지 적재율의 보편 최적값이 아니다. 세부 비용계수와 원시 운영자료는 이번 접근 범위에서 not found. 우리에게는 적재율만 또는 현재 매칭 보상만 최대화하는 단일 지표가 부족하다는 추가 근거가 된다.

### 3.2 도크 체류시간: 실제 업계 자료

[산업 보고] American Transportation Research Institute, Costs and Consequences of Truck Driver Detention, 2024-09-10 발표, 공식 요약 https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ . 미국 2023년 보고 자료:

| 지표 | ATRI 발표값 | 분모/해석 |
|---|---:|---|
| 2시간 초과 detention이 보고된 정차 비율 | 39.3% | 조사에서 보고된 전체 정차 |
| 냉장 트레일러 운전자 해당 비율 | 56.2% | 해당 집단 정차 |
| spot market fleet 해당 비율 | 42.5% | 해당 집단 정차 |
| 연간 detention | 운송 부문에 따라 117~209 h | 운전자 1인/년 |
| for-hire 산업 추산 시간 | 1.35억 h 초과 | 미국 for-hire 운송업 2023년 추산 합계 |
| 직접 비용 / 생산성 손실 | 36억 / 115억 USD | 산업 단위 연간 추산, 게임 비용단위로 변환 금지 |

2시간을 넘는 detention을 다룬 이 보고서는 비용 청구 관행·업종별 차이가 있는 미국 자료이다. 2시간=240틱은 단위 환산이지 Leipzig의 무료 대기시간 기준이 아니다. 샘플 수/가중/시설별 분포를 포함한 전문 원자료 직접 다운로드 및 한국·독일 자동차 인바운드의 같은 통계는 not found. 내부 브리프에서 빈 복귀를 줄인 뒤 도크 대기가 늘어난 결과를 해석할 때 참고는 되지만 수치 대입용 보정 자료는 아니다.

[제안] 한 정차에 대해 실제 도착 A, 작업 시작 S, 작업 종료 E, 출발 D(모두 틱)를 기록한다.

$$Q=S-A,\quad V=E-S,\quad P=D-E,\quad W=D-A=Q+V+P.$$

Q=도크 접근/대기, V=서비스, P=후처리/출발 대기, W=총 체류. 도크/야드 분리가 필요하면 별도 사건을 둔다. 관측 정차 n개에서 평균 체류는 $\sum_{\ell=1}^n W_\ell/n$, 기준 θ틱 초과 비율은 $\sum_\ell1\{W_\ell>\theta\}/n$. 초과 시간은 $\sum_\ell(W_\ell-\theta)_+$ (틱). 이 세 지표는 서로 다르다. 종료 시 아직 체류 중인 차량은 검열된 표본이며 완료 표본 평균에 무조건 포함하지 않는다. 정차 이벤트 정의에 대한 참고: https://www.vda.de/en/news/publications/publication/vda-4945---transport-status-report-with-edi-v-3.2-2026-10 ; detention의 실무 자료: 위 ATRI 보고.

### 3.3 Drop-and-hook: 트랙터 점유와 트레일러 점유의 분리

[벤더 사례·잠정] Schneider, “Drop trailer solution improves cross-border shipping of PPE”, 발행연도 페이지 확인 범위에서 not found. 제조사의 수요 급증과 운송 가시성 문제에 대해 초기 10대 트레일러 배치 후 25대 풀을 마련하고 주 최대 40 load를 운송했다고 업체가 설명한다. 사례는 의료용 PPE 제조·미국/멕시코 운송이고 자동차 공장이 아니다. 전후 트랙터 가동률, 축하중, 무작위 비교·원시 이벤트 로그 및 직접 절감액은 not found. 출처: https://schneider-dot-com-ui-schneider-websites.apps.schneider.com/resources/case-study/drop-trailer-solution-improves-cross-border-shipping-ppe .

[직접 유도] 예를 들어 트랙터 2, 트레일러 1, 운전자 충분, 두 정차에서 같은 트레일러가 필요한 가상 경우를 생각한다. 트랙터 T1은 t=0~3에 첫 배송, 트레일러 H1은 하역/작업 때문에 t=0~8까지 점유된다. T1은 t=3에 다른 적합 트레일러나 독립 작업이 있으면 재사용할 수 있으나 H1을 t=3에 다른 트랙터에 재배정할 수는 없다. 반대로 모든 자산을 t=8까지 묶으면 T1의 5틱을 잃는다. 이 값은 설명용 가정이다.

시간별 사용량을 자산마다 계산한다.

$$U_g=\frac{\sum_{u\in g}\sum_{t=0}^{H-1}1\{u\text{가 해당 틱에 점유됨}\}}{|g|H},\qquad
I_g(t)=\sum_{u\in g}1\{u\text{가 실제 가용}\}.$$

$H$는 평가틱 수, g는 자산군, |g|는 자산 수. U는 전체 fleet-tick 대비 점유 비율. 점유에 예약, 도크 체류, 필수 휴식 중 무엇을 포함하는지 먼저 고정하고, 별도로 이동률/대기율/예약률을 기록한다. $I_g$는 대수이고, 위치·호환성까지 적용한 요청 j의 가용수는 $I_j(t)=|\{u:A_u(t)=1,E_t(u,j)=1\}|$로 따로 계산한다. 29대 총수만으로 $I_j(t)$를 알 수 없다. 관련 실무 근거: Oracle 자산 결합 문서 https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/asset_mgt/power_unit_mgr.htm?agt=index ; SAP Trailer 활동 https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/a4c0b954fad241e6b1335aa80c917cba/4027c9535f267414e10000000a174cb4.html .

## 4. 현장 배차는 단일 온라인 매칭과 무엇이 다른가

### 4.1 운영 사례 및 구현

| 접근 | 공개 증거 | 현장으로 옮길 조건 |
|---|---|---|
| 즉시 nearest/greedy | Uber는 초기 최근접 배정에서 교통·지리적 차이를 반영하고 짧은 시간 동안 요청을 모아 배정하는 방향으로 발전했다고 공개한다. https://www.uber.com/us/en/marketplace/matching/ | 거리보다 실제 ETA가 중요하다. 가장 가까운 차량 선택이 전체 공장에 최적이라는 보장은 없음. |
| 짧은 배치 배정 | Uber의 설명은 수 초의 대기 후 주변 공급/수요를 모아 평균 대기를 줄이는 목적. 구체적 운영 기간/알고리즘 및 독립 통계는 not found. https://www.uber.com/us/en/marketplace/matching/ | 자동차 주문의 시간창을 위반하지 않는 경우에만 별도 팔로 배치를 시험한다. |
| 주기 dispatch / custom rule | Eclipse SUMO Taxi 문서의 dispatch-period 기본 60 s, greedy, greedyClosest, greedyShared, routeExtension, traci 옵션. https://sumo.dlr.de/docs/Simulation/Taxi.html | 60초는 2틱에 해당하나 SUMO의 모의실험 기본값일 뿐 자동차 업계 권장 배차 주기가 아니다. |
| 경로 동결/부분 재계획 | Google API injectedSolutionConstraint는 기존 완료 구간 또는 변경 불가 방문을 동결하도록 지원한다. https://developers.google.com/maps/documentation/route-optimization/reference/rpc/google.maps.routeoptimization.v1 | 동결 prefix 이후 미확정 경로만 변경. 최적화 힌트와 실제 강제 제약을 구별한다. |
| 계획 엔진·현장 배차 구분 | Oracle은 work assignment와 차량/운전자/장비 추적을 구분한다. https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/asset_mgt/about_fleet_management.htm | 이미 알려진 예정 운송과 새로 공개되는 요청을 별도 상태로 보존한다. |
| 처리시간 예산 | Google Route Optimization timeout 안내의 9~32개 shipments 및 vehicles 행은 조건별 권장 5/10/20 s이다. https://developers.google.com/maps/documentation/route-optimization/timeouts | 29대라는 이유만으로 게임 최적화가 20초에 끝난다고 주장하지 않는다. 요청 수·제약·경로 길이가 다르며 이 값은 벤더 권장 timeout이지 실측 성능이나 최적 보장이 아니다. |

Uber는 공식 페이지에서 자사 매칭이 하루에 10년 상당의 이용자 시간을 절약한다고 설명하기도 한다(https://www.uber.com/kr/en/marketplace/matching/). 비교 기준, 이용자 수, 표본 분산, 공장 비용과의 관계는 not found. 따라서 이 수치를 경쟁비율 또는 TAKT 기대 효과로 사용하지 않는다. 운영 제품의 PR/OCR/OPD 채택 여부, 정확한 순위 재생성 주기, 29대 자동차 인바운드에서의 실측 우위: not found.

### 4.2 실무식 알고리즘의 유도 — 기존 장부에 연결하는 방법

[직접 유도/제안] 실무 요청은 기다릴 수 있는 경우가 있다. 현재 공개된 미예약 대기열 $J_t$, 실행 가능 차량/조합 집합 $A_t$, 하드 필터 $E_t$를 사용한다. 요청 j의 최신 합법 시작시각 $\ell_j$와 추정 작업시간 $\widehat D_j(t)$는 기존 due와 혼동하지 않는다. latest start가 직접 주어지지 않으면 현재 공개된 납기와 예상 경로·작업으로 추정하되 법적 하드 한계와 불확실한 서비스 예측을 분리한다.

- G: 기존 점수의 최대값을 택하고 동점은 ID로 정한다. 지연 요청은 기존 규칙대로 대기열에 보존한다.
- S: 기존 점수 동점 또는 승인된 근소 차 범위 내에서, 기능이 제한된 차량을 먼저 사용한다. $|\mathcal K_i|$는 차량 i의 정적 지원 능력 집합 크기, 또는 현재 공개된 요청 중 호환 개수이다. 값이 작은 차량을 선호하되 희소 자원이 반드시 가장 제한된 차량인 것은 아니므로 실제 시험 필요.
- U: 현재 공개된 요청 중 deadline slack이 작은 것, 동점이면 요구 능력이 특수한 것을 먼저 처리하고 S를 적용한다. 이 규칙은 요청 우선순위까지 바꾸므로 실제 판에서는 기존 점수를 변경하는 별도 팔이다.
- P: 기존 동점에서만 일정 주기마다 차량 순열을 재생성한다. 배정 자체를 주기에 맞춰 지연시키는 것이 아니다.
- C: 최근 선택시각이 가장 오래된 가용 차량을 선호하는 회전 규칙. 실용 후보이며 이론 OCR의 음의 상관 보장을 갖는 것으로 표시하지 않는다.
- B: 현재 요청의 배정을 2틱마다 검토하고 최신 시작시각에 도달한 요청은 중간 틱에도 검토한다. 반드시 별도 대기 정책 팔로 둔다. 동결된 경로는 변경하지 않는다. 아래 실험에서 B는 U와 같은 정렬·차량 선택을 사용하므로 차이는 배정 시각만이다.

현재 배치에서 후보 a의 점수 v_a를 사용하는 정수 선택은 $\max\sum_a v_ax_a$ 및 1.3절의 자원 중복 방지 제약으로 정의할 수 있다. v_a 단위는 기존 점수 단위; 이것을 비용단위 절감액으로 바꾸려면 별도 정책 팔에서 조건부 do/hold 추정으로 계산한다. 현재 공개된 모든 후보의 가치를 동시에 더할 때 BOM 보완성이나 도크 경쟁을 중복 계산하지 않도록 전체 장부를 재평가한다. 이 최적화는 현재 배치의 후보 모델만 해결하며 미래의 최적성 보장이 아니다. 배치와 동결 방식의 실무 동기: https://www.uber.com/us/en/marketplace/matching/ ; https://developers.google.com/maps/documentation/route-optimization/reference/rpc/google.maps.routeoptimization.v1 .

[제안] ETA 예측은 하나의 고정값 대신 조건부 반환 확률로 계측한다. 연령 a(이미 점유된 틱), 조건 z(차량 유형, 경로, 도크, 시간대, 관측 혼잡 등)를 사용한다.

$$F_z(d)=\Pr(D\le d\mid z),\qquad
\Pr(D\le a+\Delta\mid D>a,z)=\frac{F_z(a+\Delta)-F_z(a)}{1-F_z(a)}.$$

D,d,a,Δ는 틱, F는 확률. 분모 0인 경우 해당 조건에서 아직 반환되지 않았다는 관측이 모형과 모순이므로 별도 경고한다. 완료표본에 대한 단순 경험 CDF $\widehat F_z(d)=n_z^{-1}\sum_{\ell\in z}1\{D_\ell\le d\}$는 n_z>0인 훈련 집단에만 적용한다. 종료 미완료로 인한 검열이 있으면 이를 별도로 처리한 생존모형이 필요하며 완료표본 CDF가 전체 점유 분포라고 간주하지 않는다. 실제 혼잡·도크 경쟁은 정책의 함수일 수 있으므로 과거의 분포를 바꾼 정책에서도 고정 i.i.d.로 쓸 수 있다는 증거는 not found. 현장 변동 근거: https://doi.org/10.1002/nav.22089 ; https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ .

## 5. 경쟁분석 수치에 대한 실무용 사용 제한

기존 일반 보고서 3~6절의 증명·이론 실험·공개 코드를 중복 수록하지 않는다. 세 seed 출판사/기관 링크를 다시 확인했다. 필요한 계산 정의만 명시한다.

| 이론 (저자/연도/venue) | 원문 수치 | 실무적 전제와 판정 |
|---|---|---|
| Delong, Farhadi, Niazadeh, Sivan, Udwani (2024; 2023 online), Mathematics of Operations Research 49(3), 1825–1854 | 단위 재고 공통 확정 점유 d, 정점 가중; greedy 0.5, periodic reranking 0.589, correlated primal-dual 약 0.505 | 요청 도착 즉시 배정, 외생 호환 및 공통 재사용 시간. 도크 지연·위치 전이·BOM 장부에서는 적용 불가. https://pubsonline.informs.org/doi/10.1287/moor.2022.0242 ; https://arxiv.org/pdf/2110.07084 |
| Goyal, Iyengar, Udwani (2025), Operations Research 73(4), 1897–1915 | 자원별 대량 초기 용량·알려진 독립 사용시간 분포에서 극한 1−1/e≈0.6321 | 모든 유형의 최소 용량이 커야 함. 트레일러/위치/자격별 적합성이 갈라지면 29대는 대량재고가 아님. https://pubsonline.informs.org/doi/10.1287/opre.2021.0695 ; https://arxiv.org/pdf/2002.02430 |
| Dickerson, Sankararaman, Srinivasan, Xu (2021), ACM Transactions on Economics and Computation 9(3) | 알려진 도착 분포, LP 기준 1/2−ε; 같은 LP 대비 adaptive 상계 1/2+o(1) | 확률분포와 실현 입력을 구별. 실제 운영비용 최소화의 경쟁비율로 쓰지 않음. https://digitalcommons.njit.edu/fac_pubs/3835/ ; https://doi.org/10.1145/3456756 |

비음수 가산 보상 r_i, 현재 feasible 집합 S_j에서 greedy는 $\arg\max_{i\in S_j}r_i$. PR은 공통 d에 따라 $b=\lfloor t_j/d\rfloor$ (시작 원점 0), 주기별 독립 $y_{ib}\sim U[0,1]$, $r_i(1-\exp(0.89(y_{ib}-1)))$ 최대 선택. 단위 점유 동안 이중 배정을 금지한다. 해당 0.89는 논문 매개변수이지 업체 현장 설정이 아니다. OCR/OPD는 전체 호환 집합에서 최대 2개 제안을 고르고 이전 제안의 선택/미선택 기억과 독립 난수를 사용해 부정적 상관을 유도한다. 원문 가용 보강 조건은 $\Delta\mu_j^i\ge p_j^i/2+\gamma u_j^i$ ($\gamma=1/32$, 공통 d의 유효 기억 창); p는 가용 확률, u는 직전 가용했지만 매칭 안 된 확률, Δμ는 기대 매칭 증가량. 제안이 실제 가용 차량만으로 제한되는 round-robin과 다르다. 알고리즘 1~3 및 증명: https://arxiv.org/pdf/2110.07084 . 실무형 C/P는 해당 정리를 재현하지 않는다.

대량재고 RBA의 점수는 유형 i의 가용한 최고 계산 순번 z_i와 초기 용량 c_i에 대해 $r_i(1-\exp(-z_i/c_i))$; z_i와 c_i는 대수 순번/대수이며 비율은 무차원. 일반 사용시간 분포의 Sample G-ALG 보장은 분포를 이용하고 $c_{\min}\to\infty$ 조건을 둔다. 극한에서의 오차항은 $O(\sqrt{\log c_{\min}/c_{\min}})$; 임의의 상수를 가정해 29에 대입하지 않는다. 근거: https://arxiv.org/pdf/2002.02430 .

경쟁비율의 분모를 분리한다.

$$\rho=\inf_{I:\mathbb E R^*(I)>0}\frac{\mathbb E R_\pi(I)}{\mathbb E R^*(I)}.$$

I는 해당 정리에서 허용된 요청 입력, R은 비음수 가산 보상, 기대값은 점유 및 정책 난수에 대한 것. OPT-SEQ(요청열 선견이지만 미실현 점유를 미리 보지 않는 정책)와 OPT-PATH(외생 실현까지 아는 정답지), LP-UB(완화 상한)는 동일하지 않다. 출처: https://arxiv.org/pdf/2002.02430 ; https://jpdickerson.com/pubs/dickerson21allocation.pdf . 실무 배차에서 미래 수요를 알지 못하는 것은 미공개 주문의 실제 값을 말하며, 이미 공유된 EDI forecast까지 숨기라는 뜻이 아니다. 이론의 즉시 수락/거절과 운영의 대기열을 별개 문제로 구분한다.

Dickerson 등의 30대 NYC taxi 예는 2013년 자료, 5분 단위, 초기 위치 복귀 가정 및 독립 점유분포 근사 아래에서 LP 상한 대비 약 0.5~0.7의 LP 기반 정책 성능을 보고했다. 기존 일반 보고서 5.1절의 추출표와 저자 원문 https://jpdickerson.com/pubs/dickerson21allocation.pdf 참조. Goyal 등의 합성표는 분포·용량에 따라 greedy가 일부 더 높은 사례도 포함한다. 기존 보고서 5.2 및 https://arxiv.org/pdf/2002.02430 Appendix I 참조. 이 보고서에서 동일 수치표를 반복하지 않는다. 운영 중 실제 트랙터·트레일러·BOM 장부, 도크 및 운전자 제약까지 포함해 PR/OCR을 동일한 오프라인 최적과 비교한 공개 현장 성능은 not found.

### 5.1 독립 점유와 가산 보상에서 벗어나는 실무 증거

[판정] 지역 밀크런에서 운송량 및 교통에 따른 시간 변화가 보고되었고(https://doi.org/10.1002/nav.22089), 미국 운송에서 시설별 detention의 문제가 계측되었다(https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/). 이를 곧바로 통계적 상관관계 검정 결과로 해석할 수는 없다. 그러나 모든 순회 D를 차량별 동일 독립분포로 취급하기 전에 점검해야 할 조건을 제공한다. 도크를 동시에 사용하는 차량의 대기시간은 같은 혼잡 상태를 공유할 수 있고, 위치가 바뀌면 미래 호환성이 달라진다. 이는 게임 상태 전이에서 검증할 가설이다.

[직접 유도] 기존 게임의 BOM 조건에서 재고 $I_{pb}$와 배치당 필요량 $q_{pb}>0$ (개)라 할 때 현재 재료가 허용하는 완전 배치 수는 $B_p=\min_b\lfloor I_{pb}/q_{pb}\rfloor$ (배치). 다른 조건이 충족될 때만 생산할 수 있다. A/B가 각각 1개 필요한 공장에서 두 물류 후보가 각각 한 품목만 공급한다면 두 단독 배송의 즉시 생산기여가 0일 수 있어도 두 배송을 합치면 한 배치가 가능하다. 가산적인 $r_i$가 공장 보상이라는 증거가 없다. 내부 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

## 6. 공개 자료·도구 — 새롭게 추가할 실무형 레퍼런스

| 자료/도구 | 공개 접근 URL | 사용할 범위와 경계 |
|---|---|---|
| Eclipse SUMO Taxi / TraCI | https://sumo.dlr.de/docs/Simulation/Taxi.html ; https://github.com/eclipse-sumo/sumo | 현재 요청/차량 상태를 외부 배차기로 조회, dispatchTaxi 호출; 트래픽·위치 기반 구현을 참조. 공개 소스 확인, 이 보고서에서 실행하지 않음. |
| SUMO DRT online | https://sumo.dlr.de/docs/Tools/Drt.html ; https://github.com/eclipse-sumo/sumo/tree/main/tools/drt | PuLP를 쓰는 동적 공유 운송 예시. 공장 화물·법규 모델로 완전히 대체할 수 없음. |
| SUMO greedy dispatch 소스 | https://sumo.dlr.de/daily/doxygen/d0/d0a/_m_s_dispatch___greedy_8cpp_source.html | ETA로 후보를 정렬하는 구현 참고. 원 PR/OCR 코드가 아님. |
| Chicago taxi 2013~2023 | https://data.cityofchicago.org/Transportation/working/ecnn-ix6y | 도시의 공개 파생 뷰, 원 운행기록으로부터 생성. 익명 taxi ID, 운행 초, 구역, 마일, 운임; 시작·종료는 15분 반올림, 일부 구역 누락, 미보고 운행 가능. 미수락 요청과 운전자 실제 대기시간 전수 아님. |
| Chicago TNP 2026 | https://data.cityofchicago.org/Transportation/Transportation-Network-Providers-Trips-2026-/8bbv-3wbe/data | ride-hail 완료 운행, trip_seconds 및 15분 반올림 타임스탬프. 공개된 개별 자산 가용/운송 거절 전수: not found. |
| GS1 EPCIS/CBV | https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ ; https://ref.gs1.org/standards/epcis/ | 물류 이벤트 형식과 업무 문맥 참고. 실제 우리 게임의 확률·수요 자료가 아님. |
| Volkswagen EDI | https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf | 공개 OEM 메시지 흐름, 계획/실제/운송상태 분리. 실물 운영 로그는 not found. |
| Odette LK03 v2.01, May 2020 | https://www.odette.org/resources/key-performance-indicators-for-automotive-supply-chain-management | 자동차 SCM KPI의 일관된 측정을 위한 권고. 상세 계산 공식 전문 확인은 not found. 내부 OTIF 정의를 임의로 교체하지 않음. |
| Odette LK02, Sept 2007 | https://www.odette.org/process/planning-and-performance | LSP KPI 표준화 권고. 세부 값과 업계 목표치 not found. |
| 기존 X006 알고리즘 및 taxi 원자료 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X006/webgpt.md ; https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page | 일반 보고서에서 이미 조사한 논문·코드. 중복 데이터 구축 대신 본 보고서의 운영 제약 및 새 배치 시험을 추가. |
| 본 보고서 9절 | 자체 코드 (이 Markdown에 포함) | 대기 가능한 공개 요청 및 실제 반환의 29대 축소 모형, tiny exact DP + 정수 MILP. |

Chicago 자료의 15분 반올림은 30초 틱에서 30틱 간격에 해당한다(단위 환산). 같은 반올림된 시각 안의 정확한 실제 이벤트 순서, 운행 전 요청 공개시각, 실제 배차 대기·공차 이동시간을 이 자료만으로 복원할 수 없다. 이를 미세 틱으로 균등 보간하면 추가 가정이며 실측이 아니다. 제안: 분리한 훈련일의 trip_seconds/OD 빈도를 사용해 합성 수요와 차량군을 만들고, 시험일은 홀드아웃; 실제 타임스탬프의 미래 값을 배차기에 전달하지 않는다. 원자료에서 완전한 관측 가능한 request stream을 확보하지 못했으므로 본 보고서에서 taxi replay를 실행한 것으로 표시하지 않는다. 자료 정의 근거: 위 Chicago 공식 페이지.

## 7. 평가 장부와 표준 KPI를 섞지 않는 방법

[표준·권고] Odette/AIAG의 MMOG/LE와 Odette LK03은 자동차 공급망 능력 및 KPI 정의의 정합성을 강조한다. 완성차 물류 FV25(2022-05)는 9개의 공통 KPI(시간·체류·이벤트 보고 등)를 정의하는 별도 권고로, 부품 인바운드 OTIF와 동일하지 않다. 출처: https://www.odette.org/process/planning-and-performance ; https://www.odette.org/resources/key-performance-indicators-for-automotive-supply-chain-management ; https://www.odette.org/news/story/kpis-for-finished-vehicle-logistics . 해당 전문의 실제 OTIF 산식·분모를 확인하지 못했으므로 업계 표준 OTIF와 게임 정시율이 같다는 주장은 not found.

[내부 기준/직접 표기] 기존 장부를 보존한다.

$$C_\pi=C_{\rm idle}+C_{\rm late}+C_{\rm truck}+C_{\rm inventory}+C_{\rm other}.$$

$$C_{\rm late}=\sum_{j:close_j\le H}q_jc_j^{late}(close_j-due_j)_+,\quad
OTIF_\pi=\frac{\#\{j:due_j\in[0,H],close_j\le due_j\}}{\#\{j:due_j\in[0,H]\}}.$$

q는 개, c^{late}는 비용단위/(개·틱), close/due/H는 틱. 분모가 0이면 NA. 경계틱 포함 여부는 기존 엔진의 정의 그대로 유지한다. C_idle은 기존 엔진의 수요 존재/배치 시작 불가 조건에 해당하는 매틱 비용(원본에서 기타 정지 분류 확인 필요). 임금·연료·감가·보유·기타 비용도 변경하지 않는다. 원 장부의 종료 미완료 지각 누락은 알려진 의심사항이므로 열린 작지 수/수량/현재 누적지각을 별도 계측하되 기본 비용에 합산하지 않는다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

[제안] 추가 KPI는 독립 보조 지표로만 사용한다.

| 지표 | 정의와 분모 | 사용 이유 |
|---|---|---|
| 트랙터 점유율 | 점유 tractor-tick / 전체 tractor-tick | 트레일러·운전자 점유와 분리 |
| 트레일러 점유율 | 점유 trailer-tick / 전체 trailer-tick | drop 후 대기 검출 |
| 요청 호환 가용수 | $I_j(t)$, 대수 | 총 유휴수의 착시 방지 |
| 도크 대기 | $\sum Q_\ell/n$ 틱/완료 정차; 검열 수 별도 | 차량 증차/빈 복귀 제거의 병목 이동 |
| 공차 이동비 | 빈 이동 km / 전체 이동 km; 거리 0이면 NA | 기존 빈 복귀 정책의 간접 영향 |
| 계획-실제 오차 | $\sum|\widehat r_\ell-r_\ell|/n$ 틱/완료 반환; 예측 발행시점 기록 | 미래 정보 누수와 ETA 성능 분리 |
| 공개 상태 누락 | 누락 필수 이벤트 수 / 발생했어야 할 이벤트 수 | 가용성 및 replay의 신뢰성 |
| 매칭 실패 원인 | 사유별 제외 후보 수 / 검사 후보 수, 중복 사유 처리 규약 명시 | 차량 수 부족과 불호환·도크·휴식 부족 구별 |

표의 식은 본 연구 계측 정의이며 Odette 공식 산식으로 인용하지 않는다. 현장 이벤트 체계의 근거: https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ ; https://www.vda.de/en/news/publications/publication/vda-4945---transport-status-report-with-edi-v-3.2-2026-10 ; https://www.odette.org/process/planning-and-performance .

## 8. 추가 검증: 실제 반환과 시간창이 있을 때 배치 배정은 나은가?

기존 일반 보고서가 즉시 요청과 공간 이동을 포함한 16,640개 전수 시험과 29대 45개 replay를 제공했으므로 이번에는 **기다릴 수 있는 요청/대기 시간창**을 추가한 별도의 축소 모형을 직접 실행했다. 아래 결과는 연구자 자체 계산(외부 실측이 아님)이며 실제 TAKT 성능이 아니다.

### 8.1 실험 계약 및 오프라인 정확해

[직접 구성] 요청 j=(r_j,l_j,z_j,k_j,d_j). r=공개/시작가능 틱, l=최신 시작 틱, z=구역, k=필요 능력(0 일반, 1 특수), d=실현 점유 틱. 모든 운송은 같은 구역으로 돌아오며 트랙터·트레일러·운전자가 고정 결합된 차량을 가정한다. 특수 차량은 일반 작업 가능. 자산 가용은 실제 반환 이벤트에서만 변경된다. 미실현 d는 정책이 아니라 모의 엔진만 읽는다. 예약 이후 취소/재배정 금지. 요청을 l까지 시작하지 못하면 이 대체 실험에서 실패, 전체 성공 요청 수를 최대화한다. 실제 게임의 미완료 작지 및 기존 장부와 다르므로 명시적 대체 보상 실험이다. 축하중·BOM·도로·휴식·도크 경합 등은 모사하지 않았다. d의 단위는 실험틱; 실제 Leipzig 순회시간의 보정값이 아니다.

그룹 g=(z,k), 용량 c_g대. 공개시각/최신 시작을 모두 만족하는 시작시각 s에서 호환 그룹 g에 j를 배정하는 $x_{jgs}\in\{0,1\}$.

$$R^*_{\rm PATH}=\max\sum_{j,g,s}x_{jgs},\quad
\sum_{g,s}x_{jgs}\le1,\quad
\sum_{j,s:s\le t<s+d_j}x_{jgs}\le c_g\quad\forall g,t.$$

변수는 호환 그룹 및 $r_j\le s\le l_j$에 대해서만 생성한다. 목적은 처리된 요청 건수(모든 시작이 결국 완료되는 모형)이며 작업 종료 horizon은 최대 l+d까지 확보한다. 동일 그룹 내 차량은 완전히 교환 가능하므로 각 시점의 겹치는 구간 수가 c_g 이하이면 구간을 실제 개체에 배치할 수 있다(시작순으로 가용 개체에 할당하는 직접 구성). OPT-PATH만 d와 미래 요청을 안다. online은 공개 대기 요청과 반환 이벤트만 읽는다. 동일 seed로 모든 정책과 정수 오프라인 입력을 생성했다. MILP API: https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html . 45개 MILP의 최적 종료 status=0 및 상대 gap < 1e-8를 assert하고 모든 online 결과≤OPT를 확인했다. 전수 tiny DP의 일부(100번째 간격)도 MILP와 교차검증했다.

정책 F=FIFO+최소 ID, S=FIFO+제한 능력 우선, U=최신 시작시각 우선(동점 특수 요청 우선)+제한 능력 차량, P=FIFO+2틱 주기 무작위 차량 순위, C=FIFO+마지막 선택이 오래된 차량, B=U와 동일하되 짝수 틱 또는 최신 시작시각인 요청만 배정. P/C는 이론의 가중 PR 및 OCR 원형이 아니다. B의 2틱 선택은 SUMO 기본 dispatch-period 60초에서 착안하였으며 실제 공장 최적 주기라는 가정이 아니다(https://sumo.dlr.de/docs/Simulation/Taxi.html). 이 실험에서 latest-start를 넘기는 것은 배차 거절 처리이며, 실제 주문을 없애는 정책을 제안하는 것이 아니다.

### 8.2 작은 인스턴스 전수 검사

차량 2대(특수 1, 일반 1), 구역 1개, 요청 3건, 공개시각 배열 (0,0,1) 또는 (0,1,2). 각 요청은 시작 여유 l−r∈{0,1}, 필요 능력 k∈{0,1}, 점유 d∈{1,2}. 전체 입력 수 $2(2^3)^3=1,024$. 모든 입력에 대해 DP로 skip/wait, 가능한 차량과 시작시각 조합을 전수 탐색해 정확한 OPT-PATH를 얻는다. P의 온라인 난수는 seed=17 한 번으로 고정했으므로 최악치가 확률 기대 경쟁비율은 아니다. 양의 OPT 합=2,838건.

| 정책 | 성공건 합 / OPT 합 | 최저 개별 실현 비율 | OPT와 같은 인스턴스 수 / 1,024 | 성공 요청의 시작 대기 합(틱) |
|---|---:|---:|---:|---:|
| F | 2656 / 2838 | 1/3 | 850 | 256 |
| S | 2800 / 2838 | 1/2 | 986 | 192 |
| U | 2810 / 2838 | 1/2 | 996 | 210 |
| P | 2800 / 2838 | 1/2 | 986 | 192 |
| C | 2672 / 2838 | 1/3 | 866 | 240 |
| B | 2790 / 2838 | 1/2 | 976 | 586 |

출처: 본 보고서 9절 코드 자체 실행. 정수 분모와 대기 합을 함께 제시한다. B는 U보다 처리량이 20건 적고 성공한 요청의 대기 합도 376틱 많다. P의 표본 결과와 S가 같다고 두 알고리즘이 일반적으로 동일하다는 뜻은 아니다. 즉시 배차를 희생하여 무조건 주기 배치하는 접근의 일반적 우월성은 이 유한 공간에서도 지지되지 않는다.

### 8.3 29대 동일 제약 replay

자체 생성 대체 실험: 구역 0의 특수 5대+일반 10대, 구역 1의 특수 5대+일반 9대, 합계 29대. 각 12틱에서 요청 10건씩 120건. 구역 균등, 특수 요청 확률 0.35, d∈{2,5} 균등 독립, 조건별 slack은 tight {0}, mixed {0,1}, slack {1,2} 균등이다. 각 조건 seed 0~14, 정책 난수 1000+seed. 총 45개 입력, 정책별 45회 replay, 45개 정수 최적화. 이것들은 연구자가 선택한 합성 입력값이며 현장 분포에서 추정하지 않았다. 동일 입력에서 정책별 비교를 한다. seed별 평균비율은 $\frac1{15}\sum_s R_{\pi,s}/R^*_{\rm PATH,s}$, 처리량 합은 각 조건 1,800개 요청에 대한 성공건 합이다.

| 조건 | OPT 합 | F 합 | S 합 | U 합 | P 합 | C 합 | B 합 |
|---|---:|---:|---:|---:|---:|---:|---:|
| tight | 1520 | 1338 | 1436 | 1436 | 1411 | 1391 | 1436 |
| mixed | 1606 | 1425 | 1494 | 1525 | 1473 | 1452 | 1491 |
| slack | 1708 | 1557 | 1604 | 1624 | 1592 | 1574 | 1545 |

| 조건 | F 평균비율 | S | U | P | C | B |
|---|---:|---:|---:|---:|---:|---:|
| tight | .880369 | .944612 | .944607 | .928333 | .915357 | .944607 |
| mixed | .887237 | .930116 | .949399 | .917144 | .904094 | .928281 |
| slack | .911664 | .938973 | .950583 | .931976 | .921595 | .904496 |

| 조건 | F 성공대기 합 | S | U | P | C | B (틱) | B 대 U 승/무/패(15짝) |
|---|---:|---:|---:|---:|---:|---:|---|
| tight | 0 | 0 | 0 | 0 | 0 | 0 | 0/15/0 |
| mixed | 232 | 230 | 326 | 220 | 225 | 586 | 0/0/15 |
| slack | 796 | 805 | 910 | 820 | 828 | 1533 | 0/1/14 |

모든 숫자 출처: 자체 실행 9절 코드. 성공 요청의 평균 시작대기는 대기합/해당 성공건 합이다(실패 건은 대기 평균에서 빠지므로 단독 KPI 사용 금지). 예: mixed U=326/1525≈0.214틱, B=586/1491≈0.393틱; slack U=910/1624≈0.560틱, B=1533/1545≈0.992틱. 여기서 게임과 같은 30초/틱을 적용하는 것은 단위 환산일 뿐 실제 검증이 아님. B-U의 seed당 평균 처리량 차는 tight=0, mixed=−34/15≈−2.27건, slack=−79/15≈−5.27건. mixed B 대 S 승/무/패 5/4/6, slack 0/0/15. 표본은 사전 등록된 실제 판정 계약이 아닌 탐색적 합성 실험이다. 신뢰구간 및 실질효과 기준을 임의로 부여하지 않는다.

재현을 위한 시드별 OPT,F,S,U,P,C,B 성공건 원시 배열(시드 순서 0~14):
~~~text
tight:
101,85,96,95,94,92,95
97,86,90,90,90,90,90
100,91,98,97,95,93,97
97,85,90,91,89,90,91
99,89,92,92,92,90,92
102,88,96,96,92,96,96
102,96,99,99,100,97,99
103,89,97,97,97,91,97
96,83,90,90,89,88,90
104,90,98,98,98,92,98
104,87,98,98,98,93,98
104,99,101,101,98,99,101
105,85,99,100,93,91,100
103,92,95,95,93,92,95
103,93,97,97,93,97,97
mixed:
108,96,100,103,97,97,101
105,93,99,97,97,95,96
108,95,100,100,99,97,98
103,88,92,94,93,91,92
103,92,94,96,95,94,95
106,95,98,103,97,95,100
107,99,100,104,99,98,101
108,93,100,103,99,98,98
103,91,97,99,94,94,97
110,99,103,106,102,101,103
109,98,104,105,103,99,104
109,101,104,105,103,103,103
110,93,102,103,99,96,100
108,95,100,102,98,96,99
109,97,101,105,98,98,104
slack:
112,103,107,107,105,106,104
110,101,102,104,104,100,99
114,104,108,110,108,104,101
111,99,102,101,102,100,94
110,103,101,102,100,103,97
111,102,107,105,103,105,105
115,106,108,108,107,108,104
116,101,107,111,107,105,104
110,99,101,104,100,100,100
116,108,111,113,111,109,108
116,106,111,112,110,108,106
116,109,110,111,111,109,108
116,104,107,111,108,103,104
117,105,110,113,108,106,107
118,107,112,112,108,108,104
~~~

### 8.4 반증 해석

이 시험은 Uber와 같은 실제 서비스의 최적화 알고리즘을 반증한 것이 아니다. B는 공개 요청을 일부 지연시키는 단순 주기 규칙이고 배치 내부에서도 U의 제약 우선 탐욕을 사용하므로 완전한 최대가중 매칭 구현은 아니다. 결론의 범위는 **단순 주기 보류 자체의 이전이 보장되지 않음**이다. 실제 시간창이 모두 즉시(tight)라면 B의 긴급 예외 때문에 U와 동일하다. 기다릴 수 있는 경우 오히려 재사용 시작을 늦춰 후속 요청을 놓치는 현상이 있다. 합성 상태에서는 강한 U가 P/C/B보다 모든 조건의 평균이 좋았으므로 약한 ID 탐욕과 비교한 개선만으로 채택하면 안 된다. 실제 엔진의 29대에 대해 같은 결과가 나오는지 not found. 향후 완전한 현재 배치 최적화와 동적 ETA 기반 재계획은 별도 후보로 검증해야 한다.

## 9. 재현 코드(본 보고서에서 실행한 축소 실험)

Python 3 환경, NumPy, SciPy MILP. 코드 원천은 본 보고서 자체 작성이며 학술 원저자 실행 코드가 아니다. SciPy API https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html . 실제 기존 게임 장부/법규는 호출하지 않는다. 정책은 d를 선택 전에 읽지 않으며 반환 이벤트 큐를 엔진이 관리한다. 실제 구현에서는 정책의 입력 객체에서 미래 반환 큐 자체를 완전히 제거하고 접근 차단을 검사한다. 아래는 실행한 핵심 코드와 같은 생성/계산을 하는 전체 재현본이다.

~~~python
from itertools import product
from functools import lru_cache
import random, numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint
from scipy.sparse import coo_matrix

# j=(release, latest start, zone, required type, hidden duration)
# vehicle=(zone,type); type 1 also serves type 0.
def play(jobs,fleet,mode,seed=0):
    rng=random.Random(seed)
    avail=set(range(len(fleet)))
    returns={}; pending=set(); count=wait=0; rank={}; last={}
    for t in range(max(j[1] for j in jobs)+1):
        avail.update(returns.pop(t,[]))
        pending.update(i for i,j in enumerate(jobs) if j[0]==t)
        pending={i for i in pending if jobs[i][1]>=t}
        if mode=='P' and t//2 not in rank:
            rank[t//2]=rng.sample(range(len(fleet)),len(fleet))
        ids=sorted(pending,key=lambda i: (
            (jobs[i][1],-jobs[i][3],i) if mode in ('U','B')
            else (jobs[i][0],i)))
        for j in ids:
            r,l,z,k,_=jobs[j]
            if mode=='B' and t%2 and l!=t: continue
            can=[i for i in avail if fleet[i][0]==z
                 and fleet[i][1]>=k]
            if not can: continue
            if mode=='F': i=min(can)
            elif mode=='P': i=min(can,key=lambda i:rank[t//2][i])
            elif mode=='C': i=min(can,key=lambda i:(last.get(i,-1),i))
            else: i=min(can,key=lambda i:(fleet[i][1],i))
            pending.remove(j); avail.remove(i); last[i]=t
            count+=1; wait+=t-r
            # Engine transition: duration only used AFTER selection.
            returns.setdefault(t+jobs[j][4],[]).append(i)
    return count,wait

def tiny_opt(jobs,fleet):
    @lru_cache(None)
    def f(t,used,st):
        if t>max(j[1] for j in jobs): return 0
        ans=f(t+1,used,st)
        for j,(r,l,z,k,d) in enumerate(jobs):
            if used>>j&1 or not r<=t<=l: continue
            for i,(zz,kk) in enumerate(fleet):
                if st[i]>t or z!=zz or kk<k: continue
                nxt=list(st); nxt[i]=t+d
                ans=max(ans,1+f(t,used|(1<<j),tuple(nxt)))
        return ans
    return f(0,0,(0,)*len(fleet))

def exact(jobs,fleet):
    groups=sorted(set(fleet))
    H=max(l+d for r,l,z,k,d in jobs); n=len(jobs)
    rows=[]; cols=[]; opts=[]; vals=[]
    for j,(r,l,z,k,d) in enumerate(jobs):
        for g,(zz,kk) in enumerate(groups):
            if z!=zz or kk<k: continue
            for t in range(r,l+1):
                col=len(opts); opts.append((j,g,t))
                rows.append(j); cols.append(col); vals.append(1)
                for u in range(t,t+d):
                    rows.append(n+g*H+u)
                    cols.append(col); vals.append(1)
    A=coo_matrix((vals,(rows,cols)),
                 shape=(n+len(groups)*H,len(opts))).tocsr()
    cap=np.r_[np.ones(n),np.repeat([fleet.count(g) for g in groups],H)]
    res=milp(-np.ones(len(opts)),integrality=np.ones(len(opts)),
             bounds=Bounds(0,1),constraints=LinearConstraint(A,0,cap),
             options={'mip_rel_gap':0,'time_limit':10})
    assert res.status==0 and res.mip_gap<1e-8,(res.status,res.message)
    return round(-res.fun)

def small():
    modes='FSUPCB'; fleet=[(0,1),(0,0)]
    agg=np.zeros((len(modes),4)); worst=np.ones(len(modes))
    nn=0; optsum=0
    for rr in [(0,0,1),(0,1,2)]:
        for xx in product(list(product([0,1],[0,1],[1,2])),repeat=3):
            jobs=[(r,r+s,0,k,d) for r,(s,k,d) in zip(rr,xx)]
            o=tiny_opt(jobs,fleet); optsum+=o; nn+=1
            if nn%100==1: assert exact(jobs,fleet)==o
            for a,m in enumerate(modes):
                c,w=play(jobs,fleet,m,seed=17)
                agg[a]+=[c,w,int(c==o),int(c<o)]
                worst[a]=min(worst[a],c/o)
    print('tiny',nn,optsum,agg.tolist(),worst.tolist())

def large():
    modes='FSUPCB'
    fleet=[(z,k) for k,counts in [(1,[5,5]),(0,[10,9])]
           for z,c in enumerate(counts) for _ in range(c)]
    for label,slacks in [('tight',[0]),('mixed',[0,1]),('slack',[1,2])]:
        allrows=[]
        for seed in range(15):
            rng=random.Random(seed); jobs=[]
            for t in range(12):
                for _ in range(10):
                    z=rng.randrange(2); k=int(rng.random()<.35)
                    s=rng.choice(slacks); d=rng.choice([2,5])
                    jobs.append((t,t+s,z,k,d))
            o=exact(jobs,fleet)
            cs=[play(jobs,fleet,m,seed+1000) for m in modes]
            assert all(c<=o for c,w in cs)
            allrows.append([o]+[c for c,w in cs]+[w for c,w in cs])
        a=np.array(allrows)
        print(label,'rows',allrows)
        print('totals',a.sum(0),'meanratio',(a[:,1:7]/a[:,:1]).mean(0))
        for col in (2,3):
            delta=a[:,6]-a[:,col]
            print('B-vs',modes[col-1],[(delta>0).sum(),
                   (delta==0).sum(),(delta<0).sum()])

if __name__=='__main__':
    small()
    large()
~~~

정책의 반환시각 누수 방지: play 내부의 선택은 pending/avail, r,l,z,k, fleet, 과거 선택 및 자체 순위만 참조한다. 반환 스케줄은 선택 완료 후 엔진 전이에서 생성한다. 이 코드가 전체 jobs를 메모리에 갖는 것은 시험용 구현이며 실제 보안 경계는 아니다. 온라인과 oracle 데이터를 인터페이스 수준에서 분리하는 검증은 실제 엔진에서 추가해야 한다.

## 10. 실제 29대 운영 검증에 필요한 절차

[제안] 동일 판 버전, 29대, 초기 상태, 외생 주문과 공개시간, 도로/고장 외생 시나리오, 강제 복귀 규칙, 도크·적재·운전자 법적 제약, 기존 비용 장부를 고정한다. 이미 공개된 주문의 재계획 여부를 기존 정책의 권한과 맞춘다. 단순 동일 seed에 더해 외생 이벤트 ID 기반 난수 및 정책 난수를 분리하고 내생 혼잡/서비스 결과는 해당 팔에서 다시 계산한다. 내부 기준: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

| 팔 | 변경 요소 하나 | 확인할 비교 |
|---|---|---|
| B0 | 없음(현재 운영 정책) | 봉인 기준 |
| S0 | 기존 점수 동점에서 제한 능력/호환 보존 | B0와 비교 |
| P0 | 기존 점수 동점에서 주기 순위(시간 단위만 변경 없음) | B0/S0 |
| C0 | 기존 점수 동점에서 과거 선택 기반 상관/회전 | B0/S0 |
| U0 | 공개된 시간창의 긴급도/후보 우선순위 | B0 및 동일 점수 팔 |
| M0 | 공개 요청의 동시 최적 배정, 기존 경로 동결 | 즉시 배정 강한 기준 |
| B1 | 대기 허용 배치 주기, 긴급 예외 | U0/M0 같은 내부 선택 로직의 즉시 팔 |
| Q0 | ETA/도크 조건부 점유 추정 추가 | 다른 점수·대기·경로 정책은 고정 |
| H0 | 동일 행동 로그에 종료 미완료 지각 보조 계측 | 장부를 바꾸는 민감도 분석, 기본 비교와 분리 |

순위 갱신 주기 P0와 배차 대기 B1을 분리해야 한다. U0/M0 등이 기존 작지 정지/지각 비용을 무시하도록 바꾸지 않는다. 동시 배치에서 점수 합을 사용하는 경우 원 장부의 실제 결과가 최종 판정이다. 벤더 참고: https://developers.google.com/maps/documentation/route-optimization/reference/rpc/google.maps.routeoptimization.v1 ; https://www.uber.com/us/en/marketplace/matching/ ; https://sumo.dlr.de/docs/Simulation/Taxi.html .

### 10.1 기록·선견 차단 계약

최소 event record: eventId, eventAt, receivedAt, source, requestId, tourId, stopId, tractorId, trailerId, driverId, freightId, priorState, resultingState, loadWeight/axle check, location, legalResult, actual/estimated/availableAt 구분, 계획 version, 후보 제외 사유, 변경 불가 prefix. 메시지 기원이 forecast인지 firm인지 관측된 actual인지 구별. 기록은 추가 계측이며 우선 정책을 바꾸지 않는다. 표준 기반 동기: https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ ; https://www.vda.de/en/news/publications/publication/vda-4945---transport-status-report-with-edi-v-3.2-2026-10 .

구체적인 계약 테스트(직접 제안):
- 공개 prefix가 같은 두 시나리오에서 미래 요청과 미실현 실제 D만 변경해도 해당 공개 prefix까지의 온라인 결정은 같아야 한다.
- 완료 시각이 ETA보다 늦을 경우 실제 완료 전 해당 자산이 후보로 나타나면 실패한다.
- 트랙터와 트레일러가 다른 시각에 가용해지는 경우 각각의 이후 배차를 검증한다.
- 적재 후 출발, 하역 후 출발, 결합/해제 후 출발에서 동일 Legal 호출 및 제한 사유를 기록한다.
- 최신 시작창의 정의와 작업 완료 납기(작지 close)를 구별한다.
- oracle에는 완전한 외생 실현을 주더라도 release 이전 처리, 자산 이중점유, 축하중·휴식 위반을 허용하지 않는다.

### 10.2 오프라인 정답지, 차이 및 반증 기준

작은 실제 판에서 기존 상태 복제/복구를 활용한 exact event-state DP/분기 탐색을 권한다. 상태에는 자산·화물·도크·공장 재고/BOM·생산 작지·법규·시간이 모두 들어간다. 매 이벤트에서 Legal을 통과하는 확정/hold 행동으로 분기하고 같은 외부 입력으로 앞으로 진행한다. 정확히 같은 feasible 행동집합을 가지는 clairvoyant 비교군을 별도 표기한다. 29대 전체는 정확한 해를 얻지 못할 수 있으므로, feasible incumbent와 relaxation bound, gap, 종료 이유를 기록하고 optimal이라고 표시하지 않는다. 기존 일반 보고서 9.3과 내부 상태 복구 브리프 참고: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X006/webgpt.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

비용 최소화에서는 같은 시드의 비용 $C^*_{\rm PATH}\le C_\pi$가 되어야 한다. 차이 $C_\pi-C^*_{\rm PATH}$는 비용단위; 상대 gap은 $C^*_{\rm PATH}>0$인 경우에만 $C_\pi/C^*_{\rm PATH}-1$. 이것은 이론의 보상 경쟁비율과 별개이다. 실제 replay의 쌍별 개선율은 $(C_{B0,s}-C_{\pi,s})/C_{B0,s}$, 정시율 차는 $OTIF_{\pi,s}-OTIF_{B0,s}$(비율 또는 ×100 %p). 분모가 0인 시드는 별도 표시. 법적 위반, 새 blocked 작지, 종료 미완료 작지 및 장부 성분을 함께 보고한다. 실제 허용 마진과 승인된 시드 목록: not found. 테스트 시드와 모델 튜닝 시드를 분리하고 기존 판정 계약으로 채택 여부를 판정한다. 초기 15짝은 내부 기존 비교의 규모에 대응하는 참고이지 통계적 충분성 증명이 아니다.

다음 조건에서는 이전을 반증/보류한다: (i) 미래 실제 정보가 필요함, (ii) 합법성 또는 외생 수요/기존 장부를 변경해야 이점이 생김, (iii) 강한 운영 기준에 견줘 승인 마진을 안정적으로 충족하지 못함, (iv) 처리량이 늘어도 BOM 정지/지각 비용이 악화됨, (v) 비용이 낮아 보이지만 종료 미완료 증가 때문에 장부 착시가 발생함. 이 기준은 제안이며 실제 판 결과가 확보되기 전 채택하지 않는다.

## 11. 증거의 공백과 최종 권고-출처 매핑

찾지 못한 증거를 분명히 한다: 현장 자동차 인바운드 29대의 PR/OCR 실측 경쟁비율 not found; vendor의 정확한 사내 최적화 알고리즘/랜덤화 주기 not found; VDI 및 EN 유료 전문·차종별 축하중/고박 승인표 not found; Leipzig/Regensburg·Mlada Boleslav·Mikawa·Asan·Spartanburg 각각의 실제 독립 도크 대기 및 자산별 점유분포 not found; 미수락 taxi 요청 전수 not found; 동일 실제 장부와 legal 제약의 29대 TAKT 실행 결과 not found. 그 대신 공개 표준, OEM 데이터 교환, 벤더 제약 기능, 현장 사례 및 별도로 명시한 합성 전수/정수 검증을 제공하였다. 현재 실제 판에서는 **계측과 안전 검증을 먼저 채택하고 배차정책 변경은 별도 검증**하는 것이 결론이다.

| 이번 시각이 우리 사례에서 바꾸는 것 | 직접 근거 URL |
|---|---|
| P01. 29대 수량을 호환·위치·운전자·트레일러별 개체/가용량으로 분해 | https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/asset_mgt/power_unit_mgr.htm?agt=index ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/7f5549480717417695a507434980c980.html?locale=en-US |
| P02. 공개 전망/firm 주문/실제 출하/상태/수령과 이벤트 수신시점 구분 | https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf ; https://www.vda.de/en/news/publications/publication/vda-4945---transport-status-report-with-edi-v-3.2-2026-10 ; https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ |
| P03. 매 정차 축하중/고박/결합/램프 재검증; 2.2절 감량 반례를 회귀로 채택 | https://eur-lex.europa.eu/eli/dir/2014/47/oj/eng ; https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://www.iso.org/standard/22850.html |
| P04. 도크·순회·트랙터/트레일러 반환 시간 분리, 조건부 추정 및 ETA 오차 계측 | https://doi.org/10.1002/nav.22089 ; https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ ; https://schneider-dot-com-ui-schneider-websites.apps.schneider.com/resources/case-study/drop-trailer-solution-improves-cross-border-shipping-ppe |
| P05. 법률/물리 hard, 요청 시간 의미/장부 soft 구분; 경로 동결 | https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/ShipmentModel ; https://developers.google.com/maps/documentation/route-optimization/concepts/time-windows ; https://developers.google.com/maps/documentation/route-optimization/reference/rpc/google.maps.routeoptimization.v1 |
| P06. PR/OCR의 보장을 BOM·위치·29 총대수에 이전하지 않음 | https://pubsonline.informs.org/doi/10.1287/moor.2022.0242 ; https://pubsonline.informs.org/doi/10.1287/opre.2021.0695 ; https://digitalcommons.njit.edu/fac_pubs/3835/ |
| P07. 즉시 강한 기준과 배치/주기 갱신을 분리 시험. 단순 주기 보류는 이번 29대 대체 실험에서 지지되지 않음 | https://www.uber.com/us/en/marketplace/matching/ ; https://sumo.dlr.de/docs/Simulation/Taxi.html ; 본문 8~9절 자체 실행 |
| P08. 공개 시뮬레이터 및 taxi 자료로 동적 배차 모형 검증하되 원 데이터의 15분 반올림과 미수락 자료 부족을 명시 | https://github.com/eclipse-sumo/sumo ; https://sumo.dlr.de/docs/Tools/Drt.html ; https://data.cityofchicago.org/Transportation/working/ecnn-ix6y |
| P09. 실제 29대 비용/정시율·기존 legal·외생 수요 불변, 미완료 지각은 별도 계측; 동일 feasible oracle | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X006/webgpt.md ; https://www.odette.org/resources/key-performance-indicators-for-automotive-supply-chain-management |
