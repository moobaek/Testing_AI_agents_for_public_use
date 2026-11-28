---
id: X016-webgpt-practice
question_id: X016
domain: dispatch-loading
source: webgpt-practice
title: 상관된 운행시간과 키트 도착 확률
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #16 — 개별 배송의 도착 확률이 높아도 다섯 부품의 동시 도착 위험이 다를 수 있어 결합분포를 검증해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X016 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X016 현장 실무 연구 보고서 — 다섯 필수 투입품의 공동 도착 위험과 배차 점수

- 조사일: 2026-11-28.
- 대상: TAKT 자동차 부품 지역 물류판. 트랙터, 트레일러, 화물, 정차, 공장 수요를 분리하는 시뮬레이터.
- 기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X016/webgpt.md (master에서 읽음, blob SHA 571cb58736108d271afc9ac5038a875c2aa9c7f9). 일반 보고서의 학술 수치 및 알고리즘 비교를 반복하지 않고, 이번에는 현장 적용 조건, 표준 데이터, 실제 운영 사례, 교통관리기관의 측정 방법과 제품의 공개 기능을 추가한다.
- 근거 등급: **확립** = 법령·공개 표준에 명시된 규칙, 측정 정의 또는 직접 유도한 수학; **현장 관행/사례** = 특정 지침·제품·현장 사례에서 확인된 운영(업계 전체 보급률은 아님); **벤더 주장** = 공급자 자체 발표 성과로 독립적인 인과 검증 없음; **제안** = TAKT 구현·시험 설계; **not found** = 조사 범위에서 직접 증거를 찾지 못함. 서로 다른 범주의 숫자를 합치지 않는다.
- 출처 접근: 아래 모든 외부 문서에 원 URL을 붙였다. 저자가 개인이 아닌 경우 발행 기관을 저자로 적었다. 공개 웹 기술 문서의 발행연도 또는 버전 표시가 없으면 연도 not found(2026-11-28 열람). 비공개 현장 로그나 제품 소스는 확인하지 않았다.

## 0. 결론: 실무의 관측 단위는 유지하고, 확률 결합은 TAKT가 책임진다

**추천은 현행 배차를 단순히 공분산 벌점으로 대체하는 것이 아니다.** 물류 현장의 TMS(운송관리), YMS(야드관리), WMS(창고관리), ERP(전사 자원관리)처럼 각 단계의 계획·예측·실적을 분리하고, 도로·근무조·도크·트레일러의 동일한 충격을 공유하는 시나리오에서 다섯 필수품의 사용 가능 수량과 배치 시작을 재계산한다.

실제 자동차 공급망 지침인 Odette OA02(2021)는 운송 추적 REST API를, VDA 4996/Odette OT10(2020)은 공장 YMS와 운송사 TMS 사이 도착구역 정보 교환을, Odette/AIAG LK03(2020)은 납품 수량·시각 정확도와 편차를 다룬다. SAP TM은 트레일러 단위를 별도로 관리하고 복수 트랙터에 할당할 수 있는 구조를 설명한다. 이들은 공통 충격을 식별하는 데이터·상태의 근거이지 5품목 결합 확률을 계산하는 규격은 아니다. 출처: https://www.odette.org/resources/inbound-transport-track-trace-api ; https://www.odette.org/news/story/further-advance-in-digital-collaboration-between-the-automotive-industry-an ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/d755929157d74e4f8c8e70bae2a20368.html .

현장의 도착 관리 방식에 가까운 예는 Magna Steyr Graz의 트레일러 GPS, ETA(예상 도착 시각), EPAT(가장 이른 가능 도착 시각), 지연 경보와 도크 업무 연결이다. 다만 다섯 필수 투입품의 실제 조건부 결합분포, 공분산 모델에 의한 독립적인 생산정지 절감치, 보편적인 공동 정시율 기준은 **not found**. (Malcolm Wheatley, 2019, Automotive Logistics, 현장 책임자 인터뷰: https://www.automotivelogistics.media/packaging/delivering-a-smarter-factory/178993 .)

이 시각의 핵심 추가점은 다음과 같다.

1. 법적/물리적 가능성, 계약상 납품 정확도, 키트 공동 충족 확률, 최종 작지 정시율 및 기존 비용을 별도 계층으로 유지한다.
2. 동일 도로 시간대, 동일 트레일러, 동일 교대·도크 예약을 키로 하는 사건 원장을 만든다. 최종 ETA 하나만 저장하면 원인 귀속과 실시간 갱신이 어렵다.
3. 운송시간의 평균뿐 아니라 P50/P95, 관측 누락, 도크 대기와 작업시간을 따로 기록한다. 지연 경보의 운영 사례는 곧바로 공분산의 경제적 효과를 입증하지 않는다.
4. 동일한 주변분포와 관측가능 정보만을 사용하여 공동 예측 모형을 검증한다. 우선 shadow 평가(기존 배차 불변), 이후 기존 장부를 그대로 사용한 짝 비교를 한다.

내부 전제: 사용자 제공 00-PROJECT-BRIEF.md(2026-11-28, 공개 URL not found) 및 기존 X016 일반 조사에 따르면 EU-LEIPZIG의 실행은 24,780틱, 틱당 30초(0.5분), 약 8.6일이다. 작지·초기 재고·BOM·트럭/트레일러 수·도로망·운전 및 휴식·도크 처리·외부 수요·평가 종료 시각·장부 단가를 기본 비교에서 유지한다. 기존 지각비가 완료시에만 부과되는 종료편향 의심은 이번에 변경하지 않고 별도 진단한다. 어떤 외부 표준도 이 프로젝트의 비용계수나 현행 법적 구현을 승인한 것은 아니다.

## 1. 산업 표준과 지침: 무엇이 실제로 표준화되어 있는가

### 1.1 자동차 공급망 메시지와 이벤트 데이터

| 발행자·연도·문서 | 확인된 내용(범위) | X016에 가져올 것 / 한계 | 출처 URL |
|---|---|---|---|
| Odette, 2021-09, OA02 v1.0, Automotive Supply Chain API for Transport Track & Trace | 기존 EDI를 보완하는 운송 프로세스의 REST 인터페이스와 데이터 모형 | 운송 진행 이벤트·운송 단위 식별; 공개 소개에서 결합확률 계산식은 not found | https://www.odette.org/resources/inbound-transport-track-trace-api |
| VDA/Odette, 2020-09, VDA 4996 / OT10 v1.0, Managing Inbound Transport with Mobile Apps | 공장 도착구역에서 YMS와 TMS 및 운전자 앱 사이 정보 교환을 표준화 | 게이트·야드·도크·출발을 분리하고 관측 시점에 갱신; 상세 다운로드 사양의 필드별 의무성은 확인하지 못함 | https://www.odette.org/news/story/further-advance-in-digital-collaboration-between-the-automotive-industry-an ; https://www.odette.org/resources/api |
| Odette, OM41, Transport Status Report (발행연도는 공개 소개에서 not found) | EDIFACT IFTSTA 기반 운송수단 및 내용물의 경과를 주기 또는 이벤트 발생 시 보고 | 차량과 내용물의 상태를 동일 사건 ID로 결합, 후속 정차 평가; 확률분포 형식 not found | https://www.odette.org/news/story/publication-of-iftsta-message |
| Odette/VDA 등, JM03 DESADV 및 JM05 RECADV, version 2025, 공개 목록상 2026-02 발행 | 출하 통지와 입고 통지가 별도 메시지 | 출하예정량과 실제 수령량을 분리, 입고만으로 생산 사용가능성을 추정하지 않음 | https://www.odette.org/resources/delivery |
| GS1, 2022-06, EPCIS 2.0, ratified; Core Business Vocabulary | 객체 이벤트의 발생 시각(eventTime), 저장소 기록 시각(recordTime), 장소(readPoint), 업무단계(bizStep), 물량, 식별자 및 연계 이벤트 의미 | 발생시각과 정보가 알려진 시각을 구분해 누출 방지, 트레일러/화물의 연계 상태 추적; EPCIS 자체는 ETA 예측기가 아님 | https://ref.gs1.org/standards/epcis/2.0.0/ ; https://ref.gs1.org/epcis/ObjectEvent ; https://ref.gs1.org/epcis/AggregationEvent ; https://ref.gs1.org/cbv/BizStep |
| Odette/AIAG, 2020-05, LK03 v2.01, Key Performance Indicators for Automotive Supply Chain Management | 납품 시간·수량 정확도, 편차 목록, 별도의 생산 영향(선택) | 공급사의 계약 준수와 생산 키트 위험을 분리. 계산 예시는 §1.2 | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| VDA, 2020-05, 5011 v1.0, Bewertung von logistischer Lieferleistung | 수량·시간·합의 장소에 따른 납품 정확도와 물류 편차 분류; 측정 지점은 인도조건에 따라 달라짐 | 납품 오류를 품목·ASN·하역 단위·공급 공장별 추적; 정시 도착 확률과 별도 | https://www.vda.de/dam/jcr%3A5fc0cced-2e30-4c34-aa13-945cd04b99b5/VDA%20Empfehlung%205011%20V.pdf |
| Odette/AIAG, MMOG/LE v5 소개 | 정상 운영에서 벗어날 때 공급 연속성을 위한 위험관리 프로세스를 요구하는 평가 체계 | 경보 후 실제 조치를 기록하는 근거; 현재 버전의 전체 심사 문항이나 X016 전용 수치 기준은 not found | https://www.odette.org/news/story/suppliers-get-ready-for-mmog-le-v5 |

ISO, IEC, SEMI, VDI, ASTM, SAE 문서군에서 다섯 필수 부품의 공동 정시 확률, 도로-교대-도크 공분산 추정계수, 정상분포 대신 특정 copula를 쓰라는 직접 산업 표준은 **not found**. 조사 질문에 더 직접적인 자동차 업계의 Odette/AIAG/VDA, GS1 및 교통기관 규정·벤더 공개 문서가 존재하므로 이를 우선했다. 표준 소개만 열람된 경우 전체 규범 요구사항을 읽었다거나 특정 필드의 법적 강제성을 확인했다고 해석하지 않는다.

### 1.2 자동차 납품 정확도와 생산 키트 정시율은 다르다

**확립(산업 권고).** LK03 §2.1 및 Appendix A에 따르면 납품 정확도는 계약에 따른 품목별 유효 수량 및 시간대의 준수를 측정한다. FCA에서는 공급사 출하, DDP/DAP에서는 고객 도착 등이 측정 지점이 될 수 있다. 납기와 수량 일치 외에 측정 구간 시작 시 이전 과부족이 없어야 하고, 예정수량도 납품량도 없는 구간은 측정에서 제외하는 규칙이 있다. 칸반·VMI·동기 공급 등은 별도 조정이 필요하며 고객과 합의된 예외가 존재한다. VDA 5011도 측정점을 인도조건과 연계한다. 근거: Odette/AIAG (2020) §2.1.3–2.1.7, Appendix A p.20, VDA (2020) §2.2–2.5. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://www.vda.de/dam/jcr%3A5fc0cced-2e30-4c34-aa13-945cd04b99b5/VDA%20Empfehlung%205011%20V.pdf .

공식의 단순화된 표기(허용오차/개별 계약은 따로 설정):

$$
DA=100\frac{\sum_{(i,h)\in E}X_{ih}}{|E|},\qquad
X_{ih}=\mathbf1\{\text{품목 }i\text{의 측정구간 }h\text{가 수량·시간·기존 과부족 조건 충족}\}.
$$

E는 측정 대상 품목-구간의 집합, |E|는 그 건수, X는 0/1, DA 단위는 %. 구간 h는 합의한 시간·교대·일 등이며, 미계획·미납품 기간의 제외나 예외는 해당 계약대로 명시한다. 원문의 Appendix A 예시 1은 두 품목의 유효 7기간 중 3기간 적합, 약 43%를 나타낸다. 이는 측정법 설명 예제이고 자동차 공장의 실측 납기 성과는 아니다. URL: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf .

**제안:** TAKT는 다음 네 지표를 동시에 표시하되 분모를 통합하지 않는다.

| 지표 | 산식/정의 | 단위·분모 | 목적 |
|---|---|---|---|
| 단품 납품정확도 DA | 위 식 | % / 측정 대상 품목-구간 | 공급계약 진단 |
| 키트 완료율 KC | 100 Σ_b 1{모든 필요품목의 수량이 d_b까지 동시 확보}/N_b | % / 사전 고정된 유효 배치 마감 N_b | 생산 투입 가능성 |
| 배치 정시 시작율 BSOT | 100 Σ_b 1{B_b≤d_b}/N_b | % / 같은 마감 배치 | 자재 외 설비·수요 제약 포함 |
| 기존 작지 정시율 OTIF | 100 Σ_o 1{close_o≤D_o}/N_o, D_o가 실행 내인 작지만 포함 | % / 실행 내 납기 작지 N_o | 기존 제품 성과 보존 |

d_b는 배치 시작/자재 요구 기한(틱), B_b는 실제 시작 틱, D_o는 작지 기존 납기(틱), N_o에는 미완료 작지도 포함한다. 분모 0은 NA. KC, BSOT는 신규 계측 제안이고, OTIF는 프로젝트 내부 정의(공개 URL not found)이다. 공급사 DA와 다른 분모라는 점은 LK03에 근거한다. 키트 성공을 DA 또는 기존 OTIF라고 이름 붙이지 않는다. 마감까지 다섯 자재가 도착했어도 기존 공장 배치 선택 규칙 때문에 시작할 수 없을 수 있다.

### 1.3 계약 시각·예측 시각·실적 시각 분리

SAP TM 9.6 FPS02의 Dates/Times in Freight Order Management는 요청 시간창, 수용가능 시간창, 예약, 계획 출발/도착 등을 구별한다. URL: https://help.sap.com/docs/PRODUCT_ID/54cf405c9d9e4c96bf091967ea29d6a7/c46e615477e2053de10000000a441470.html . EPCIS의 eventTime과 recordTime은 사건이 발생한 때와 저장소 기록 시점을 구별한다. URL: https://ref.gs1.org/epcis/ObjectEvent .

이를 이용한 **제안** 데이터 계약:

| 필드(내부 이름) | 정의 | 쓰임 |
|---|---|---|
| requested_start/end, acceptable_start/end | 거래/작업 약속과 허용 시간창 | 서비스 성과·합법적 계획 |
| planned_gate, planned_dock, planned_release | 계획의 각 단계 목표 | 계획 편차 |
| eta_issued_at, forecast_valid_for, forecast_version | ETA가 알려진 시각, 대상 이벤트, 모형 버전 | 과거 예측 복원 |
| event_time, event_recorded_at, received_at | 사건 발생, 기록, 배차 시스템 실제 수신 시각 | 정보 가용성·지연 누출 검사 |
| gate_in, dock_in, load_start/end, gate_out, stock_available | 공장/물류 경계의 실제 업무 이벤트 | 대기·서비스·사용가능 도착 분해 |
| tractor_id, driver_id, trailer_id, consignment_id, item_id, qty, uom | 자산·운전자·화물·품목 및 수량 | 결합/분리, 공유 노출 추적 |
| tour_id, stop_id, edge_id, direction, time_bucket, shift_id, dock_pool_id | 투어의 순서 및 공유 자원 ID | 공동 잔차 및 충격 추정 |
| known_plan_id, legal_state, load_state, observation_quality | 기존 승인 상태·제약·관측 신뢰도 | 평가 재현 및 하드 제약 |

이 필드명은 EPCIS/Odette의 정확한 schema 복제가 아니라 시뮬레이터 내부 어댑터 제안이다. 이벤트의 time zone과 원본 단위를 보관하고 시뮬레이션 절대 tick으로 변환한다. 실제 운송사 이벤트를 늦게 받았다면 발생 시간이 과거라도 수신 전에는 배차기가 알 수 없게 한다.

## 2. 벤더의 실제 모델과 공동 확률 사이의 간격

### 2.1 공개 기술 문서에서 확인된 구현

| 제품/발행자·문서 | 실제 공개 기능 | 하지 말아야 할 해석 | URL |
|---|---|---|---|
| Google Maps Platform, Routes API, TrafficModel (연도 not found) | BEST_GUESS, PESSIMISTIC, OPTIMISTIC 여행시간 추정; 출발시각에 따라 실시간/과거 교통을 이용. 해당 모델은 DRIVE 및 TRAFFIC_AWARE_OPTIMAL 조건에서 사용 | PESSIMISTIC을 P95 또는 OPTIMISTIC을 P05로 임의 치환 금지. 각 차량의 공동 표본·정확한 분위수 정의 not found. 트럭 제약 적용의 증거도 이 문서에는 없음 | https://developers.google.com/maps/documentation/routes/reference/rest/v2/TrafficModel ; https://developers.google.com/maps/documentation/routes/config_trade_offs |
| HERE Technologies, Routing API v8 및 Matrix Routing API v8 (연도 not found) | 출발/도착 시간, 역사·실시간 교통 및 시간별 제한. Matrix는 하나의 출발 시간값을 모든 출발점에 사용. Truck Routing은 차량·도로 제한과 여행시간을 고려 | 같은 시간에 질의한 여러 ETA가 공동 확률표본이 되는 것은 아님. planning mode에서는 시간별 제한을 무시하는 경우가 있으므로 하드 제약 검사 대체 불가 | https://docs.here.com/routing/docs/routing-v8-traffic-in-routing ; https://docs.here.com/routing/docs/matrix-v8-traffic ; https://docs.here.com/routing/docs/routing-v8-truck-routing |
| SAP, TM/EWM Loading Appointment Integration Process Flow (연도 not found) | 요청 예약시각·예상 적재시간·화물 정보와 도크/인력/업무량을 연동하고 예약시간 확정 또는 대안을 교환 | 예약이 있다는 것이 지연 없음이나 도크 실현시간의 독립성을 뜻하지 않음 | https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/b36fb28bcc624c3f88f1de88dca6a814.html?locale=en-US&state=PRODUCTION&version=latest |
| SAP, TM Trailer Unit (연도 not found) | 트레일러의 경로·화물 수량·무게·복수 트랙터 할당·계획 및 실적 | 트랙터가 변경되어도 화물의 연결관계가 유지되도록 할 근거; 자산 식별자는 확률변수가 아님 | https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/d755929157d74e4f8c8e70bae2a20368.html |
| PTV Logistics, Route Optimization API (연도 not found) | 차량 위치·시작시간·운전자 근무가용 구간, 운전/업무/전체 이동시간 및 break/rest 구별 | 운전시간만 더하거나 정차 대기를 무조건 휴식으로 처리할 수 없음. 공분산 또는 결합확률 출력 명세 not found | https://developer.myptv.com/en/documentation/route-optimization-api/concepts/vehicles-and-drivers ; https://developer.myptv.com/en/documentation/route-optimization-api/concepts/drivers-working-hours-break-and-rest-rules |
| Google, Route Optimization API Time windows (연도 not found) | 픽업·배송 및 운전자 시작/종료 시간창과 전체 문제 시간범위 | 단순 시간창 지원은 공동 성공확률 보정 근거가 아님 | https://developers.google.com/maps/documentation/route-optimization/concepts/time-windows |
| project44, Automotive Solutions (연도 not found) | 입고 화물 가시성, 예상 도착, 주문 연결 및 안전재고를 통한 긴급수송 판단을 제품 용례로 제시 | 생산정지 방지·비용 감소는 벤더 제공 기능/목표. 5품목 결합분포, 상관행렬, 실제 예측 오차 표본은 not found | https://www.project44.com/industries/automotive/ |

**현장과 학계의 차이:** 공개된 제품 문서는 대체로 현재 정보 기반 ETA, 시간창·제한, 차량/주문 상태, 이상 경보와 도크 예약을 명시한다. 이 조사에서 본 공개 문서에는 결합 CDF, residual covariance, copula, 극값 근사 오차, 보정 곡선을 외부에 제공하거나 최적화하는 명시가 발견되지 않았다. 내부적으로 사용하지 않는다는 증거는 아니다. 그런 접근이 실제 제품에 적용되었는지는 **not found**. 따라서 공개 API가 주는 예상 시간을 주변모형의 입력으로 활용할 수 있더라도, TAKT의 결합 위험을 위한 학습과 검증은 별도로 필요하다.

### 2.2 운송 ETA를 생산 사용가능 ETA로 변환하는 현장형 모형

배차 시각 t와 후보 a를 고정한다. 정보 집합 I_t는 실제로 수신한 현재 자산 위치, 이미 알려진 계획, 현재 재고·예약, 교통상황, 도크 상태 및 기존 법정 카운터까지만 포함한다. 미래 실제 시드의 사고·차량 주행시간·생산종료를 사용하지 않는다. 계획 정보와 발생 이벤트가 별개라는 근거는 §1.3의 SAP/EPCIS이다.

다음은 **직접 설계**한 시간식이며 모든 시각은 절대 틱, 지속시간은 틱이다.

$$
G_j=D_{j-1}+T_j,\quad
S_j=\max(G_j,o_j,R_j,C_j),\quad
D_j=S_j+H_j.
$$

- G_j: j번째 정차의 게이트 도착; D_(j−1): 이전 정차에서 출발할 수 있는 시각; T_j: 도로 주행 및 해당 구간의 기존 규칙에 따른 중간 지체.
- o_j: 승인된 작업 가능 시작; R_j: 픽업 화물/하역 작업 준비; C_j: 현재 도크·인력·예약 충돌을 해결했을 때 작업가능 시각.
- S_j: 서비스 시작; H_j: 작업 소요; D_j: 서비스 완료 후 출발. 법정 휴식·연결/분리·야드 이동 등 추가 전이가 있다면 기존 엔진 순서대로 삽입하고 중복 계상하지 않는다.
- 실제 사용가능 시각은 하역 종료와 필요 입고 처리 이후. 검사 또는 저장/라인 이송의 지연이 기존 모델에 있는 경우만 별도 전파한다. 기존 엔진에 없는 작업을 도입하는 것은 별도 모델 대안이다.

도크에 대해서는 예컨대 가용 서버 m개와 인력 제한을 가진 실제 사건 큐를 사용한다. 같은 서버가 다른 차량을 처리 중이면 그 작업이 끝나기 전에 새 작업이 시작되어서는 안 된다. 도크 배정은 기존 우선순위 그대로 적용한다. 운영 개념 근거: Odette OT10 https://www.odette.org/news/story/further-advance-in-digital-collaboration-between-the-automotive-industry-an ; SAP TM/EWM https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/b36fb28bcc624c3f88f1de88dca6a814.html?locale=en-US&state=PRODUCTION&version=latest .

공장 b의 필요량 q_i, 해당 배치에 사용가능한 물량 Q_i(s,a,ω), 품목 i=1,…,5에 대해:

$$
A_i=\inf\{s\ge t:Q_i(s,a,\omega)\ge q_i\},\quad M=\max_i A_i,\quad
F_i(x\mid I_t,a)=P(A_i\le x\mid I_t,a).
$$

q_i, Q_i의 단위는 해당 BOM 수량 단위, A_i,M,x는 틱. 이미 충분한 품목은 A_i=t, 평가 종료 H까지 확보 못 하면 A_i>H라는 검열 또는 +∞ 표식으로 구분한다. 물량이 예약되고 계속 유지되는 경우 M은 공동 자재 준비시각. 최초 충족 후 다른 배치가 소비할 수 있으면 다음 식을 직접 실행한다.

$$
B_b=\inf\{s\ge\max(t,r_b):L_b(s)=1,\ Q_i(s,a,\omega)\ge q_i\ \forall i,\ \text{기존 배치 선택 규칙이 허용}\}.
$$

r_b는 수요 release 틱, L_b는 비자재 조건의 가용 지시변수. 비자재 조건과 자재가 모두 단조롭게 충족된다는 특별한 경우에만 B_b=max(r_b,M,R_b,t) (R_b는 비자재 준비 틱). 단일 재고 수량만 존재한다는 내부 전제에서 배치 배분은 수량 장부상의 표식이지 물리 로트 추적 구현이 아니다. 이 두 식은 사용자 조건에서 직접 유도했고 TAKT 실측 검증은 not found. 입고와 납품 수량 측정의 실무 근거: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf .

## 3. 현장에서 사용하는 신뢰도 수치와 실제 사례

### 3.1 도로 관리기관의 관측 지표: 평균 대신 신뢰도

미국 FHWA의 23 CFR Part 490 Subpart F, §490.611은 Interstate 도로 구간별 화물차 시간 신뢰도 TTTR(Truck Travel Time Reliability)을 정의한다. 15분별 화물차 이동시간을 연간 수집하고 평일 06–10시, 10–16시, 16–20시, 주말 06–20시, 매일 20–06시의 다섯 시간대에서 각각 백분위수를 산출한다. 각 구간에서 다섯 비율 중 최대값을 취하고 길이로 가중한다. 일부 트럭 데이터 결측은 동일 시각의 전체 차량 관측값으로 대체하고 도로 폐쇄 기간에는 제외 규정이 적용될 수 있다. 출처: FHWA (2025 CFR 판본), §490.609–611 https://www.govinfo.gov/content/pkg/CFR-2025-title23-vol1/xhtml/CFR-2025-title23-vol1-chapI-subchapE.html ; FHWA Office of Highway Policy Information, https://www.fhwa.dot.gov/policyinformation/pubs/traffic-data-applications-highlights/traffic-data-for-performance-management.cfm ; https://www.fhwa.dot.gov/tpm/faq.cfm .

$$
TTTR_{e,h}=\frac{Q_{0.95}(T_{e,h})}{Q_{0.50}(T_{e,h})},\qquad
TTTR_{\rm network}=\frac{\sum_e l_e\max_h TTTR_{e,h}}{\sum_e l_e}.
$$

e는 방향성 도로 보고 구간, h는 지정된 시간대, l_e는 길이(km 또는 mile로 일관), T는 여행시간(초 또는 분), Q_p는 해당 관측분포 p 분위수. TTTR은 무차원. 전체 네트워크 지표의 분모는 구간 길이 합이지 차량 수가 아니다. FHWA Freight Mobility Trends 2019, Appendix A는 PTI(Planning Time Index)와 BI(Buffer Index)도 설명한다. URL: https://ops-dr.fhwa.dot.gov/publications/fhwahop20073/appendix_a.htm .

$$
PTI=\frac{Q_{0.95}(T)}{T_{\rm freeflow}},\qquad
BI=100\frac{Q_{0.95}(T)-E[T]}{E[T]}.
$$

T_freeflow는 기준 자유흐름 여행시간, E[T]는 평균 여행시간. PTI는 무차원, BI는 %이다. TTTR과 PTI의 분모는 다르다. 예를 들어(계산 예시, 실측 아님) P50=20분, P95=35분, 자유흐름=15분, 평균=25분이면 TTTR=1.75, PTI≈2.333, BI=40%. 이 숫자만으로 함께 움직이는 다섯 트럭의 정시확률은 결정할 수 없다.

**제안:** TAKT의 도로 위험 리포트에는 구간별 방향 및 시간대, P50/P95, 표본수, 누락/대체/폐쇄 여부, 공동으로 관측된 날짜·시간대의 식별자를 저장한다. 15분은 30틱이다(내부 30초 기준의 단위 환산). 15분은 미국 행정 지표의 집계 조건이지 EU/한국 판의 최적 시간해상도가 아니다. 모든 트럭을 15분 동안 강제 동조시키는 모델 계수로 쓰면 안 된다. 같은 구간·시간대의 동시관측을 보존한 경우에만 상관 추정에 이용할 수 있다. 사고가 포함된 운영 시나리오와 행정 지표의 제외규칙도 분리한다.

### 3.2 도크 체류는 교통시간의 작은 보정값이 아니다

ATRI(American Transportation Research Institute), 2024-09-10, 공식 연구 발표는 2023년 조사에서 고객 시설에 2시간을 넘겨 머무는 detention이 보고된 정차의 39.3%에 해당한다고 발표했다. 일부 세부 집단의 보고 비율은 냉장 트레일러 운전자 56.2%, spot-market 운송사 42.5%였고, 업종별 연간 체류 손실은 운전자당 117–209시간이라고 제시했다. 미국 for-hire trucking의 detention 손실시간을 1억 3,500만 시간 초과, 직접비 36억 달러, 생산성 손실 115억 달러로 추산했다. 출처: ATRI (2024), New Research Documents Substantial Financial and Safety Impacts from Truck Driver Detention, https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ . 직접 열기는 403이었고 발행기관의 색인된 발표문을 근거로 했으므로 세부 표본수·가중치 검증은 not found.

**한계:** 이 비율의 분모는 보고된 정차이지 자동차 JIS 도크의 모든 정차나 개별 작업지시가 아니다. 미국 트럭 업계 추계이며 Leipzig의 도크 서비스시간, 작업자 수, 교대별 지연 상관계수로 옮길 수 없다. 2시간=240틱은 단위 환산일 뿐 TAKT의 의무 예약 버퍼가 아니다. 미국 DOT 2019 Agency Financial Report에 수록된 OIG 설명도 계약상 허용시간 이후만 측정하는 자료의 한계와 실제 상하차 시간/지연 구분 곤란을 지적한다. URL: https://www.transportation.gov/sites/dot.gov/files/docs/mission/budget/357706/dot-fy-2019-afr-final.pdf . 이 문서의 해당 PDF는 검색 색인에서 확인했고 본문 전체를 분석하지 않았다.

**제안 측정식:**

$$
W_j=S_j-G_j,\quad H_j=D^{\rm service}_j-S_j,\quad
Dwell_j=G^{\rm out}_j-G_j,\quad
Det^{(L)}_j=(Dwell_j-L)^+ .
$$

W_j는 게이트 도착부터 서비스 시작까지 대기, H_j는 실제 작업, Dwell은 시설 전체 체류, L은 해당 계약의 허용시간(모두 틱). 예시 L=240틱은 위 미국 발표의 2시간 경계에 맞춘 시험값이며 보편적 계약값은 not found. Dwell에는 출문처리·야드 이동 등 추가 시간이 있을 수 있다. Det는 계약 허용시간 초과의 간단한 대용량이며 진짜 원인별 비생산 대기와 동일하지 않다.

$$
r_{\rm det}(L)=\frac{\#\{j:Dwell_j>L\}}{N_{\rm stop}}
$$

분모 N_stop은 사전에 정한 시설/정차 유형의 유효 관측 수. 미출문·검열 사례 별도 보고. 공유 도크의 교대별 작업속도, 동일 작업자·도크 풀에 의해 발생한 서비스 상관계수는 **not found**. 현장 적용에서는 예약시각/실제 입장/작업 시작/완료/출문을 기록하고 도크의 내생 큐 대기와 외생 작업속도 저하를 따로 추정한다.

### 3.3 현장 사례: 실제로 무엇을 개선했는가

| 사례·발표자·연도·유형 | 수치 및 운영 사실 | X016 적용 한계 | URL |
|---|---|---|---|
| Magna Steyr Graz, MIATT/iTrace; Malcolm Wheatley, 2019-05-14, Automotive Logistics, 물류 책임자 Alfons Dachs-Wiesinger 인터뷰 | JIS 공급 거리가 기존 대체로 20km 이내에서 일부 400/600/1,200km로 증가한 상황에서 트레일러 GPS를 도입. 5분 주기 추적, ETA와 EPAT, 지연 경보를 운송사와 공유. 인터뷰 기사에서 공동 사례집을 인용하여 첫 2개월 정시 성과 40% 개선, 긴급 운송비 유사 폭 감소 기대를 보고 | 상대개선인지 퍼센트포인트인지 원 분모 not found. 비용 감소는 기대치, 상관모형 효과는 not found. 5분=10틱은 실제 한 사례의 수집 주기 | https://www.automotivelogistics.media/packaging/delivering-a-smarter-factory/178993 |
| 같은 Graz의 iTrace, 2019, 현장 인터뷰 | 공장·외부 물류센터를 합쳐 하루 약 1,000대의 입출차, 각각 35개 및 25개 도크. 도착 확인→RFID 태그→도크 할당→하역 확인→출문을 디지털화. 인터뷰에서 공장의 수용 트럭 수가 대략 두 배가 되었다고 보고 | 시간당 처리율의 전후 원자료/대기 분포 not found. 도크 수는 실세계 사례일 뿐 TAKT의 고정 자원 수 변경 근거가 아님 | https://www.automotivelogistics.media/packaging/delivering-a-smarter-factory/178993 |
| Penske Logistics, Tier 1 Automotive Supplier Supply Chain Case Study (공개 페이지 정확한 발행일 not found), 벤더 사례 | 익명 Tier 1의 52공장·3,000여 공급사를 대상으로 운송경로와 모드 재설계 및 실시간 추적. 국경통과 8h→6h, 도입 후 6개월 170만 달러의 운송/landed-cost 절감 보고 | 국경통과 시간은 기준 8h 대비 25% 감소라는 직접 계산. 절감은 복합 개입, 기준 전체 비용 및 독립 대조 not found. 공분산의 기여로 귀속 금지 | https://www.penskelogistics.com/insights/case-studies/automotive-case-study/ |
| Nissan/project44, 2023-04-18, 벤더 보도자료 | 공급망 중단 식별과 다중 모드 가시성 도입 발표. 당시 Tokyo/Yokohama 항만 export dwell 약 50% 증가, import dwell 약 30% 증가라는 벤더 조사 인용 | 항만 체류 악화는 도입 전 배경이지 Nissan 도입 후 개선값이 아님. 지역 트럭 ETA/키트 결합 자료 not found | https://www.project44.com/press-releases/nissan-selects-project44s-supply-chain-visibility-platform-to-enhance-global-logistics-network-resiliency/ |

Magna 사례는 인터뷰 기반 업계 전문 매체 보도이며 원 18페이지 기업 공동 사례집의 독립 공개 본문은 이번 조사에서 not found. Penske와 Nissan은 자체 발표의 범위를 넘어서 해석하지 않는다. 이 자료의 공통점은 **차량·트레일러 및 주문 단위 가시성 → 경보 → 생산/운송 일정 조정**이다. 공분산 행렬 추정 또는 확률제약이 수익의 원인이라는 실증은 발견하지 못했다.

### 3.4 시드 논문에서 제시된 숫자를 현장 숫자와 섞지 않는다

시드 3편은 이미 기존 일반 보고서 §4에서 상세 조사되었다. 이번에는 출판사 및 기관 공개 정보를 다시 확인하고 실무에서의 사용 한계를 정리한다. 아래 학술 숫자는 새로운 벤더 성과가 아니라 비교 기준의 위치를 표시하기 위한 최소한의 인용이다.

| 시드(저자·연도·학술지) | 앞선 조사에서 추출된 핵심 및 재확인 상태 | 현장 질문에 대한 판정 |
|---|---|---|
| Iurii Bakach, Ann Melissa Campbell, Jan Fabian Ehmke, Timothy L. Urban (2021), EURO Journal on Transportation and Logistics 10, 100029 | 출판사 색인 및 빈대학 연구정보 페이지에서 상관을 포함한 makespan 휴리스틱의 목적함수 개선 최대 13.76% 확인. 출판 페이지 403 및 EconStor 로봇 방지 화면 때문에 이번 시각에서 본문 수치표의 독립 재열람은 못함. https://www.sciencedirect.com/science/article/pii/S2192437621000017 ; https://doi.org/10.1016/j.ejtl.2021.100029 ; https://ucrisportal.univie.ac.at/en/publications/solving-vehicle-routing-problems-with-stochastic-and-correlated-t/ | 실제 공장 장부 절감 13.76%라는 뜻 아님. 기존 일반 조사 §4.4에 정규·극값 근사 오차를 수록했으며 현장 상용제품에서 동일 오차를 측정한 사례 not found |
| Federica Bomboi, Christoph Buchheim, Jonas Pruente (온라인 2021, 권호 2022), 4OR 20, 217–239 | 출판사 공개 본문 재접근 성공. 시간대와 상관을 고려한 확률적 VRP 가능성 검사. 일반 보고서 §4.2의 결합 시간창 설정 비교에서는 상관 무시 5/30 설정과 상관+절단 1/30 설정이 불가능 경로를 포함한다고 기록하였다. 분모는 설정 수이지 실제 차량 오판율이 아니다. https://link.springer.com/article/10.1007/s10288-021-00476-z ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X016/webgpt.md | 이 방법과 물류 벤더의 실제 운영 false approval rate를 동일 기준으로 직접 비교한 자료 not found. 승인 후보의 수와 임계확률을 별도 기록할 것 |
| Borzou Rostami, Guy Desaulniers, Fausto Errico, Andrea Lodi (2021), Operations Research 69(2), 436–455 | 출판사 초록 및 서지 재확인: 평균-분산 목적, 최대 75 고객 인스턴스 해결, 여행시간 변동 감소. https://pubsonline.informs.org/doi/10.1287/opre.2020.2037 | 도착 확률 또는 공장 정지비의 보증이 아니다. 프로젝트 현장 보정 가중치 not found |

기존 일반 조사에서 제시한 정규·극값 오차는 원 논문의 제한된 분포 및 목적에 관한 결과다. 이번 시각의 현장적인 실패 모드는 별도로 §4.4에서 정의한다. 일반 보고서의 학술 결과를 다시 늘어놓는 대신, 공개 운영 사례에 동일 분모의 실측 비교가 없는 공백 자체를 결과로 기록한다.

## 4. 실무형 공유 위험 계산: 어떤 ETA가 같은 충격을 물려받는가

### 4.1 공통 요인과 내생 자원 대기의 분리

**제안:** 동일 노출에 있는 이동/서비스 시간의 예측 잔차를 e_i=A_i−m_i(I_t,a)라고 놓는다. m_i는 기존 점 ETA(틱), e_i도 틱. 완료 가능한 사례에 대해 잔차 평균을 제거하거나 모델에 절편을 둔다. 단순 선형 표현은 다음과 같다.

$$
e_i=\sum_g b_{ig}Z_g+\epsilon_i,\quad
\operatorname{Cov}(e_i,e_j\mid I_t)=
\sum_{g,h}b_{ig}b_{jh}\operatorname{Cov}(Z_g,Z_h\mid I_t)+\operatorname{Cov}(\epsilon_i,\epsilon_j\mid I_t).
$$

Z_g는 무차원 표준화 공통 요인, b_ig는 틱 단위 민감도, ε_i는 틱 단위 개별 잔차. 공통요인과 개별잔차가 조건부 무상관이라는 가정 하에 성립한다. 독립 Z라면 g=h 항만 남는다. 공분산 단위는 tick²이며 상관계수 ρ_ij=Cov(e_i,e_j)/(σ_iσ_j)는 무차원. 같은 도로를 달린다고 서로 다른 방향·시간대의 b를 동일하다고 가정하지 않는다.

| 물리 공유 원인 | 권장 키 | 무엇을 한 번만 표본화할 것인가 | 무조건 동조하면 안 되는 항 |
|---|---|---|---|
| 도로 혼잡/사고 | road_segment, direction, 실제 예상 진입 시간대, incident_id | 동일 시공간 조건의 충격 | 다른 시간대/방향, 개별 차량 특성 |
| 트레일러 | trailer_id, coupling_interval, trip_leg | 동일 연결 구간의 이동과 트레일러 대기 | 하역 순서·입고처리 차이, 분리 이후 트랙터의 독립 이동 |
| 교대 | site, shift_id, calendar_version | 공장/도크의 미관측 처리환경 변동 | 이미 알려진 근무달력, 다른 사업장 교대 |
| 도크·작업자 | resource_pool, service_interval | 외생 처리율·고장/인력 충격 | 실제 배차가 만든 점유·대기; 이벤트 큐에서 계산 |
| 수요/입고 | external_demand_id, plant, release | 기존 외부 수요는 짝 시드에서 동일 | 정책이 바꾼 재고 배분 및 생산 개시 |

노출키는 §1의 운송·입고 이벤트 표준과 §2의 시간의존 교통/도크 문서를 참고한 내부 설계다. 출처: https://ref.gs1.org/epcis/ObjectEvent ; https://docs.here.com/routing/docs/routing-v8-traffic-in-routing ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/b36fb28bcc624c3f88f1de88dca6a814.html?locale=en-US&state=PRODUCTION&version=latest . 운영 계수는 not found. 표준이 b_ig를 제공하는 것은 아니다.

조건별 공동 잔차를 n개의 같은 날짜/시드/동시 노출 관측 블록에서 얻었다면,

$$
\widehat\Sigma_{ij}=\frac{\sum_{k=1}^n(e_{ki}-\bar e_i)(e_{kj}-\bar e_j)}{n-1}.
$$

완전한 동일 블록 관측으로 계산한 표본 공분산의 정의이다. n은 동시관측 블록 수, e_ki는 k번째 블록의 i번째 틱 잔차. 서로 다른 날짜를 짝지어 상관을 인위적으로 만들지 않는다. 불완전 사례는 원본 미도착/미관측 사유를 남기고 pairwise 삭제로 얻은 비양의준정부호 행렬을 그대로 표본화하지 않는다. 작은 표본에서 저랭크·수축 모형을 사용한다면 대각 주변분산과 적용 계수를 검증세트에서 확인한다. 공분산만으로 꼬리 또는 다섯 변수의 결합을 유일하게 정하지 못한다는 수학적 한계는 일반 보고서 §2.2에 상세 반례가 있다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X016/webgpt.md .

### 4.2 공동 완료확률, 점 ETA 및 독립 비교

**확립(사건 정의에서 직접 유도):**

$$
p_{\rm kit}(a,d\mid I_t)
=P(M\le d\mid I_t,a)
=P\left(\bigcap_{i=1}^5\{A_i\le d\}\mid I_t,a\right).
$$

조건부 독립이 성립하는 때에만 p_ind=∏_i F_i(d|I_t,a). 단일 점 추정은 p_point=1{max_i m_i≤d}이며 확률예측이 아니다. 예약이 아닌 수량의 재소비 가능성이 있으면 Y=1{동시 충족} 또는 Y=1{B_b≤d}를 별도 관측해야 한다.

$$
\max(0,\sum_i F_i(d)-4)\le p_{\rm kit}\le\min_i F_i(d).
$$

위 경계는 집합 합집합 상한과 부분집합 관계에서 직접 얻는다. 예측 원천이 Google의 세 종류 ETA이든 HERE의 한 시점 행렬이든 정확한 F_i를 추정할 보정 자료가 없으면 수치 p_ind조차 정당화할 수 없다. 벤더 공개 출력의 한계 근거: https://developers.google.com/maps/documentation/routes/reference/rest/v2/TrafficModel ; https://docs.here.com/routing/docs/matrix-v8-traffic .

선형 경로 합 T_r=Σ_e w_re T_e에서 Var(T_r)=w_r^TΣ_Tw_r이며, 두 경로 공분산은 w_r^TΣ_Tw_s. w는 구간노출 횟수/무차원 가중치, Σ_T는 tick². 양의 상관은 같은 경로 내 합 시간의 분산을 키우지만, 주변분포가 고정된 여러 도착의 병렬 동조는 공동 정시확률을 키울 수도 있다. 따라서 평균 공분산이 커졌다는 이유로 배차점수에 일률적으로 벌점을 부과할 근거가 없다. 직접 유도 및 선행 비교: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X016/webgpt.md ; https://doi.org/10.1287/opre.2020.2037 .

### 4.3 표본 결합 및 확률제약은 평가기의 기능이지 운전 법규를 완화하는 방식이 아니다

고정된 동일 외생 세계 ω_k에서 모든 트레일러·품목·도크 큐를 같이 전개한다. K는 세계 수(개), 각 표본은 0/1 성공 또는 실제 비용을 산출한다.

$$
\hat p(a)=\frac1K\sum_{k=1}^K\mathbf1\{M(a,\omega_k)\le d\},\qquad
\hat L(a)=\frac1K\sum_k(\min(B_b(a,\omega_k),H)-d)^+.
$$

L은 평가창 H까지 잘린 평균 배치 지연(틱). K개 독립 표본의 확률 추정 분산은 p(1−p)/K, 최대 표준오차 1/(2√K). 예를 들어 K=400이면 최대 0.025(2.5%p), K=2,500이면 0.01(1%p). 이는 수학적으로 계산한 샘플 예산 예시이지 실제 소프트웨어의 표준 샘플 수가 아니다. 기준 임계치에 걸치는 경우 불확실 표시 및 추가 표본으로 판정한다. 시뮬레이션 성능 예산과 적정 K는 not found.

확률제약은 사업상 서비스 수준 α를 사전 지정했을 때 p_kit≥α로 쓸 수 있다. 예를 들어 α=0.95는 연구자가 제안하는 민감도 격자 중 한 값이지 자동차 업체의 확인된 공동 키트 SLA가 아니다. 주변 위험만 아는 안전한 충분조건은 Σ_i(1−F_i(d))≤1−α. α=0.95에서 5품목 균등 분배 시 개별 실패 한도 0.01이라는 직접 계산이 나오지만, 이는 보수적 상한이며 독립을 가정하지 않는다. α를 정하는 산업 직접 기준은 not found. FHWA P95의 행정 목적을 생산 SLA로 바꿔 쓰지 않는다.

모든 표본에서 법적·물리적으로 허용되는 전이만 실행한다. 휴식 때문에 정시 도착하지 못하는 사건은 합법적으로 늦어져야지 확률 α를 만족하도록 법규를 위반해서는 안 된다. 운전시간 규정의 근거: https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en .

### 4.4 정규·극값 근사가 실패하는 실무 경계

| 실제 운송 프로세스/관측의 특징 | 수학적 실패 사례(직접 유도 또는 검증 가설) | 데이터 근거 |
|---|---|---|
| 예약 시작 이전 도착하면 대기 | X가 연속 정규여도 Y=max(X,o)에는 o에서 P(X≤o)의 점질량이 생긴다. Y를 정규로 보정하는 것은 근사 | SAP appointment 및 Odette OT10: https://help.sap.com/docs/PRODUCT_ID/54cf405c9d9e4c96bf091967ea29d6a7/c46e615477e2053de10000000a441470.html ; https://www.odette.org/news/story/further-advance-in-digital-collaboration-between-the-automotive-industry-an |
| 운전시간 한도에 도달해 법정 휴식 | 휴식 여부가 이산적으로 바뀌며, 예를 들어 1틱의 추가 운전이 특정 상태에서 90틱 휴식과 결합될 수 있음. 임계 전후의 단일 정규 ETA로 두 사건을 설명하기 어려움 | EU Commission 일반 규칙의 45분 휴식: https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en ; PTV https://developer.myptv.com/en/documentation/route-optimization-api/concepts/drivers-working-hours-break-and-rest-rules |
| 같은 트레일러로 동시 운송 | A_1=…=A_5이면 max A=A. 독립 최대값 극값 근사와 다름. 실제 하역이 다르면 부분 동조만 남음 | SAP Trailer Unit: https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/d755929157d74e4f8c8e70bae2a20368.html |
| 도크 포화 또는 작업 중단 | 대기시간 분포에 긴 꼬리/검열 또는 여러 봉우리가 생기는지 실제 데이터로 검사. 보편적인 꼬리 모수는 not found | ATRI 고객 시설 체류 보고: https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ ; SAP TM/EWM 문서 |
| 사고·공사/폐쇄 | 통과불가 또는 우회 전이를 단일 정규 속도로 치환하면 경로 구조 자체를 놓칠 수 있음 | HERE 시간별 도로제한: https://docs.here.com/routing/docs/routing-v8-truck-routing ; BayernInfo 도로 상황 데이터 https://www.bayerninfo.de/en/about-bayerninfo-1/data-offer/private-transport-data |

위 항목들은 수학적 반례 또는 실제 프로세스에서 검사해야 할 가설이다. 평균·표준편차 기반 정규 모형을 항상 폐기할 필요는 없지만, 경험적 공동 블록을 비교 기준으로 두고 배치 마감 주변과 사고 조건의 보정을 확인한다. 실제 벤더 정규근사/극값근사의 오판율, 분포별 정량 실패 범위와 5부품 실제 사례에 대한 측정 논문 외 현장 원자료는 **not found**.

## 5. 모든 정차 후 재검사: 트랙터·트레일러·화물·도크의 책임 분리

### 5.1 실제 적재 안전 지침과 법규

영국 DVSA의 2023년 발행 지침 Securing loads on HGVs and goods vehicles, §2는 상하차에 따른 전체 중량, 개별 축하중, 화물 고정 및 안정성의 변화를 고려하도록 설명한다. 일부 화물 제거가 전체 무게를 낮추면서도 특정 축을 과부하시키는 diminishing load effect를 경고한다. HSE의 작업장 운송안전 체크리스트도 적재와 운행 및 하역 과정에서 균형과 출발 전 적재 안전 확인을 강조한다. 영국 지침을 독일 또는 한국의 구체적 법적 한계값으로 전이하지 않는다. 출처: https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://www.hse.gov.uk/WORKPLACETRANSPORT/checklist/section6.htm ; https://www.gov.uk/government/publications/hgv-overloading-the-basics/hgv-overloading-the-basics .

**제안 시험식:** 화물 질량 m_l(kg), 정차 k 후 트레일러 화물 집합 F_k, 픽업 P_k, 하역 U_k에 대해,

$$
F_k=(F_{k-1}\setminus U_k)\cup P_k,\qquad
m^{cargo}_k=m^{cargo}_{k-1}+\sum_{l\in P_k}m_l-\sum_{l\in U_k}m_l .
$$

트랙터, 트레일러 공차 질량 m_T,m_R과 운전자·기타 탑재량 m_X를 더하면 결합차량 총질량 m_T+m_R+m_X+m_cargo. 허용 총질량 및 적재부피·슬롯·축하중·고정·차량 접근 등 기존 제약은 매 정차의 출발 전 재검사한다. 실차 물리 적용 시 트레일러의 킹핀 위치와 축군 위치, 각 화물의 실제 중심 위치가 필요하다. 예컨대 단순 정적 두 지지점 모델에서 거리 L>0(m), 지지점 1에서 질량 i의 중심까지 x_i(m)라면 (공차 자체 하중도 포함):

$$
R_2=\frac{g}{L}\sum_i m_i x_i,\quad
R_1=g\sum_i m_i-R_2.
$$

R_1,R_2는 지지 반력(N), g는 중력가속도(m/s²). kg 상당 축/지지하중은 R/g. 이는 정적 힘·모멘트 평형의 직접 유도이며 실제 다축 차량의 서스펜션, 킹핀 하중 전달, 동하중 및 안전 설계 인증을 대체하지 않는다. 기존 엔진에 축하중 구현이 없다면 새 법적/물리 모형의 도입은 별도 팔. 정확한 지역별 차량 제원은 not found.

유럽위원회의 Regulation (EC) No 561/2006 안내에 따르면 일반 규칙은 연속 운전 4.5시간 후 최소 45분 휴식, 하루 운전 9시간, 정상 일일 휴식 11시간이며 법에 정해진 연장/분할/단축 예외, 주간 56시간, 연속 2주 90시간 규정도 있다. 기존 30초 틱으로 환산한 540/90/1080/1320틱은 프로젝트의 기존 단순화와 일치한다. 이 네 숫자만으로 전체 EU 법규 준수를 보장하지 않는다. 출처: European Commission, Driving time and rest periods https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en ; Regulation (EC) No 561/2006, Articles 6–8 https://eur-lex.europa.eu/eli/reg/2006/561/oj?locale=en .

법적 한도와 규칙은 현행 판 기준 그대로 동결하고, 현재 빠져 있는 예외나 주간 제약이 있다면 별도 법규 정합성 작업으로 분리한다. PTV 문서는 운전·업무·전체 이동 시간을 별개로 설명한다. 도크 서비스 시간을 쉬는 시간으로 임의 치환하지 않는다. URL: https://developer.myptv.com/en/documentation/route-optimization-api/concepts/drivers-working-hours-break-and-rest-rules .

### 5.2 실제 운영과 유사한 검증 인스턴스 설계

아래는 실측 사례의 구조를 반영한 **TAKT 신규 단위시험**이며 실차로 수행했다고 주장하지 않는다. 기존 엔진에 없는 제약은 unsupported로 명시하고 별도 시험한다.

| 시험 | 정차/자산 상태 | 반드시 확인할 결과 | 실무 근거 URL |
|---|---|---|---|
| C1 트레일러 공유 | 부품 1·2가 트레일러 R, 트랙터 T1에 함께 실려 첫 공장 도착 | 동일 이동 사건 한 번만 생성, 서로 다른 하역 완료시각 허용 | https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/d755929157d74e4f8c8e70bae2a20368.html |
| C2 교체 | 정차에서 R을 분리, 이후 T2 인수; T1은 다른 화물 운송 | R과 화물 추적·이미 발생한 지연 유지, T1의 미래 지연은 R에 전파하지 않음, 운전자 카운터 보존 | https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/d755929157d74e4f8c8e70bae2a20368.html |
| C3 중간 하역/픽업 | 무게는 줄었지만 배치 중심 또는 가용 슬롯이 달라짐 | 각 출발 시 기존 용량·고정·지원 축하중 검사, 미래 화물 중복 픽업 금지 | https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics |
| C4 공유 도크 | 2대가 같은 도크에 접근, 교대 마감도 겹침 | 한 서버라면 동시 점유 불가, 공통 교대충격 한 번, 도크 큐는 실제 전이 | https://www.odette.org/news/story/further-advance-in-digital-collaboration-between-the-automotive-industry-an ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/b36fb28bcc624c3f88f1de88dca6a814.html?locale=en-US&state=PRODUCTION&version=latest |
| C5 휴식 경계 | 주행 누적 540틱 경계의 기존 상태와 충격 | 합법적 휴식 반영, 시간창 실패는 실패로 남김 | https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en |
| C6 정보 지연 | 사고 발생은 t−4, 실제 이벤트 수신 t+2(임의 시험값) | t의 후보 평가에 미래 수신 내용 포함 금지, t+2에서 관련 차량 공동 갱신 | https://ref.gs1.org/epcis/ObjectEvent ; https://www.odette.org/news/story/publication-of-iftsta-message |
| C7 물량 | 4품목은 이미 충분, 마지막 품목은 부분 하역으로 여러 번 들어옴 | 필요한 수량 충족 시점부터 키트 성공, 실제 선행소비가 있으면 배치 동시충족 확인 | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| C8 시간창 | 계획 ETA로 정시인 트럭이 실제 경로 변경 후 예약 놓침 | 합법적 대기/재계획, 처음 점수와 갱신 후 점수를 둘 다 남김 | https://docs.here.com/routing/docs/routing-v8-traffic-in-routing ; https://developers.google.com/maps/documentation/route-optimization/concepts/time-windows |

단순 투어 가능성 L(a)와 결합 서비스 확률을 구별한다. 물리적 불가능을 정시확률 점수로 상쇄해서는 안 된다. 실제 상황에서 합법적 회복(대기, 재배차, 복귀 등)은 기존 엔진이 허용하는 수단만 사용한다. 위의 특정 5품목·트레일러·트랙터 전이와 현장 정답 이벤트를 모두 제공하는 공개 산업 인스턴스는 **not found**.

## 6. 공개 데이터와 실행 가능한 코드: 학술 벤치마크가 아닌 운영기관·벤더·도구

### 6.1 원자료 후보와 사용 제약

| 제공자·자료·연도 | 확인된 접근 및 해상도 | X016 사용 방법 / 제한 | URL |
|---|---|---|---|
| FHWA, NPMRDS 및 Freight Mobility Trends 2019 Appendix A | NHS의 트럭/승용/전체 차량별 5분 집계 여행시간을 설명, DOT/MPO 사용 및 월간 갱신. 규정 TTTR은 15분 집계 | 트럭의 동시 구간 시간자료가 있다면 강한 근거. 일반 개인이 동일 원자료를 무조건 자유 다운로드할 수 있다는 근거 not found; 접근 조건 확인 필요 | https://ops-dr.fhwa.dot.gov/publications/fhwahop20073/appendix_a.htm ; https://www.fhwa.dot.gov/tpm/faq.cfm |
| England National Highways, Travel Time Reporting Tool | 2020-04-01~2025-03-31 RIS2의 구간별 역사 여행시간/지연·신뢰도·속도, 자료 내보내기 안내 | 동일 날짜/시간대 원자료를 확보할 때만 결합성 추정. 이미 집계된 장기 평균·P95만으로 상관은 추정 못함 | https://nationalhighways.co.uk/roads-and-travel/road-projects/travel-time-reporting-tool/ |
| National Highways TRIS 및 WebTRIS API v1.0 | 과거 journey time/traffic flow 자료 경로. WebTRIS API 안내상 무료·키 불필요. 2026년 7월부터 TRIS 갱신 중단 및 WebTRIS 서비스 중단 가능 공지 | 날짜별 자료 스냅샷 우선. API 실제 최신 응답/다운로드 실행은 이번에 not found. 속도 관측은 실차의 연속 여행시간과 구별 | https://tris.highwaysengland.co.uk/ ; https://webtris.nationalhighways.co.uk/api/swagger/ui/index ; https://webtris.nationalhighways.co.uk/ |
| Bavaria State Ministry, BayernInfo, Private transport data | Mobilithek DATEX2 XML 교통정체/공사 3분 갱신, 고속도로 센서 CSV 별도 인터페이스 1분 갱신. 무료 제공 가능 범위 명시 | Regensburg 등 독일 지역을 위한 공동 사건 ID 설계 후보. Leipzig의 동일 자료 또는 완전 역사 truck probe 원본 확보는 not found | https://www.bayerninfo.de/en/about-bayerninfo-1/data-offer/private-transport-data |
| 국토교통부, 교통소통정보 (2019 등록, 2025 수정) | 도로 구간 평균 속도 JSON/XML 실시간 API, 무료, 공개 포털에 이용조건 기재 | Asan 판의 시간대별 도로 상태 계측에 사용 가능성. 원시 개별 화물차 경로 및 동시 입고 연결은 제공 확인 못함 | https://www.data.go.kr/data/15040463/openapi.do |
| 한국도로공사, 실시간 영업소간 통행시간 (2021 등록, 2025 수정) 및 실시간 소통 데이터 | 영업소간 통행시간, 인증키 필요, XML/JSON; 별도 소통 API | 장기 수집 또는 기존 다운로드 파일의 시공간 결합. 단일 OD 통행시간 예측치를 원시 구간 여행시간으로 오인하지 않음 | https://www.data.go.kr/data/15076793/openapi.do?recommendDataYn=Y ; https://www.data.go.kr/data/15076684/openapi.do?recommendDataYn=Y |
| USDOT Work Zone Data Exchange (WZDx), 공개 스펙 (연도는 해당 문서에서 not found) | 공사구역 GeoJSON 피드 작성 지침 | 사고/공사와 같은 위치·시간 공통 노출의 데이터 구조 예시. 실현 지연량/원시 트럭 ETA는 별도 | https://github.com/usdot-jpo-ode/wzdx/blob/develop/Creating_a_WZDx_Feed.md |

위 자료는 카탈로그·공개 스펙·제품 가이드를 확인한 것으로, 전체 원자료를 다운로드하여 실측 상관계수를 계산한 것은 아니다. 공개 데이터에서 도로 이동시간과 자동차 부품 ASN, 도크 입출입, 교대, 화물 및 생산 배치가 동일 ID로 연결된 데이터셋은 not found. Czech Mlada Boleslav와 일본 Mikawa의 동일 조건의 공개 역사 화물차 자료도 이번 조사에서는 not found. 원본 행을 확보하지 못하면 §6.2 합성 시험에만 사용하고 현장 보정이라고 명명하지 않는다.

### 6.2 재현 코드 및 도구

| 코드/도구·발행자 | 공개 기능 | 권장 사용 범위 | 출처 |
|---|---|---|---|
| Google OR-Tools, Routing Dimensions, 공개 문서(2026년 열람) | 시간·무게 등 경로 누적 변수 및 차량별 용량을 제약에 사용 | 결정론 하드 제약 비교용. 기존 엔진의 트레일러 인수·법적 상태를 그대로 대체하지 않음 | https://developers.google.com/optimization/routing/dimensions |
| Google OR-Tools, Vehicle Routing with Pickups and Deliveries, 공개 코드 예제 | 픽업/배송 쌍과 동일 차량, 선후관계 예제 | 동일 차량이 운송을 완료하는 간단한 경우만 기준 테스트. 트레일러 스왑은 별도 상태 필요 | https://developers.google.com/optimization/routing/pickup_delivery |
| Eclipse SUMO, VehRoutes, Randomness, Routing 및 Output (연도 not found) | 차량별 경로와 변경, edge별 통과 종료시각 옵션, 미완료 출력, 반복 시드, CSV/Parquet 출력 | 공통 교통망에서 차량들이 실제 같은 혼잡을 경험하는 독립 교통 미시모사. SUMO의 route random-factor는 곧바로 물리적 공동 지연이 아님 | https://eclipse.dev/sumo/docs/Simulation/Output/VehRoutes.html ; https://eclipse.dev/sumo/docs/Simulation/Randomness.html ; https://eclipse.dev/sumo/docs/Simulation/Routing.html ; https://eclipse.dev/sumo/docs/Simulation/Output/ |
| Eclipse SUMO, Tools/Output | vehrouteDiff.py는 같은 차량·경로의 구간 통과시간 비교, tripinfoDiff.py는 같은 차량의 이동시간·도착 차이 | 고정 도로 경로에서 동일 주변분포의 합성 시험과 별개로 물리 시나리오 변동 추적 | https://eclipse.dev/sumo/docs/Tools/Output.html |

SUMO를 사용한다면 동일 도로망·출발 수요·시드별 공사/혼잡을 고정하고 차량별 edge exit time, 전체 경로, 미도착 여부를 추출한 뒤 TAKT tick으로 변환한다. edge 평균 속도로 환산된 travel time과 실제 개별 차량 여행시간은 구별한다(SUMO edge 출력 설명: https://eclipse.dev/sumo/docs/Simulation/Output/Lane-_or_Edge-based_Traffic_Measures.html ). 이는 추가 환경 검증용으로 제안했을 뿐 현재 TAKT에서 SUMO를 실행하거나 연동했다는 의미가 아니다.

## 7. 동일 주변 ETA 오류를 유지하는 실무형 재생 시험

### 7.1 두 시험을 분리한다

**시험 A — 결합 예측의 검증.** 고정된 결정 상태와 후보 집합, 기준 점 ETA 및 각 품목별 관측 오차 목록을 사용한다. 주변분포가 정확히 같은 여러 공동 표본을 재배열한다. 단순 point / independent / exposure-aware 점수의 순위·보정 차이를 오직 의존 구조 때문에 발생한 것으로 식별한다.

**시험 B — 물리와 정책의 효과.** 도로·교대·도크 자원 외생 충격만 재배열하고 동일 사건큐에서 각 후보의 정차·물량·법적 상태를 다시 실행한다. 내생 도크 경합과 실제 배치 시작/장부는 결과로 남긴다. 입력 구간의 주변분포를 고정해도 여러 구간 합과 비선형 큐 때문에 최종 ETA 주변분포까지 같아지지 않을 수 있으므로 별도 측정한다. 필요하면 고정 후보/노출층 내 최종 ETA 주변분포를 동결한 시험 A로 돌아가 의존 효과를 분리한다. 현실적으로 불가능한 합성 ETA를 강제로 차량에 주입해 비용을 계산해서는 안 된다.

운송 이벤트·물리 상태를 분리해야 한다는 근거: https://ref.gs1.org/epcis/ObjectEvent ; https://developer.myptv.com/en/documentation/route-optimization-api/concepts/drivers-working-hours-break-and-rest-rules ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics . 두 시험의 방법과 계수는 자체 설계이다.

### 7.2 고정된 주변분포를 보장하는 합성 노출 충격

먼저 품목/구간별 실측 또는 합성 잔차 표본 e_(i,1),…,e_(i,N)을 동결한다. 날짜·시간·경로 길이·운송 모드·예측 선행시간·교대 등 조건이 섞이지 않도록 strata를 정한다. ρ를 잠재요인 상관으로 사용하는 다음 합성 방법을 제안한다.

$$
Z_{ki}=\sum_g b^*_{ig}G_{kg}+\sqrt{1-\sum_g(b^*_{ig})^2}\ E_{ki},
\quad \sum_g(b^*_{ig})^2\le1,
$$

G_kg,E_ki는 각자 독립 표준정규, k는 합성 세계, g는 공유 도로/교대/도크 외생 환경 그룹. b*는 무차원. 동일 g를 실제로 공유하는 품목만 b*를 갖게 한다. Z_i의 분산은 1이고 두 Z의 공분산은 Σ_g b*_ig b*_jg. 일반적으로 잔차의 Pearson 상관과 Z 상관은 다르다. 각 i에서 Z 열을 오름차순 정렬한 순위 rank_i(k)와 고정 잔차의 정렬 배열 e_(i,(r))를 이용한다.

$$
e'_{ki}=e_{i,(\operatorname{rank}_i(k))},\qquad
A'_{ki}=m_i+e'_{ki}.
$$

같은 i에서 e'의 멀티셋은 정확히 원래 e와 같다. 따라서 고정된 m_i, d_i에서 MAE, RMSE, 모든 분위수, 개별 정시율이 보존된다. m_i/d_i가 행마다 다르면 잔차 멀티셋만으로 개별 정시율 보존이 보장되지 않으므로 동일 상태·기한의 층 안에서 시험하거나 (예측, 기한, 잔차) 묶음과 개별 성공률도 함께 확인한다. 동점은 독립 재현 키로 정한다.

시험 A에서 Gaussian copula와 다른 꼬리를 확인하려면 공통 사고/장시간 정체 블록의 순위만 결합하거나 경험적 동시 잔차 벡터의 날짜 블록을 재표본화한다. 현장 실제 꼬리 의존 수치는 not found. 시험 B에서 동일 도로에 같은 물리 충격을 넣고 정상/폐쇄/우회 상태를 기존 엔진에서 해석한다. 폐쇄를 단순 이동시간의 상위 정규분위수로 바꾸지 않는다. 벤더·기관의 근거는 시간의존 교통 및 공통 사고/공사 자료 구조이다. https://docs.here.com/routing/docs/routing-v8-traffic-in-routing ; https://github.com/usdot-jpo-ode/wzdx/blob/develop/Creating_a_WZDx_Feed.md .

| 합성 환경(자체 시험 제안) | 잠재 공유 방식 | 고정 사항 |
|---|---|---|
| S0 독립 | 모든 b*=0 | 각 열 주변표본 |
| S1 공통 도로 | 노출 품목에 b*=√ρ, ρ=0.25, 0.5, 0.75의 격자 | 실제 경로 중첩 ID, 동일 주변표본 |
| S2 공통 교대 | site/shift 단위, 교대 내 외생 서비스율 변동 | 알려진 근무시간, 기존 서비스 자원 수 |
| S3 공통 도크 | 서비스 환경은 공유, 실제 큐 대기는 내생 | 기존 도크 예약·큐 우선순위 |
| S4 복합 | 도로·교대·도크 로딩 합의 제곱합≤1 | 각 열의 주변분포, 외부 수요/법적 제약 |
| S5 사고 꼬리 | 상위 순위 블록을 일부 공동화, 나머지는 독립 재배열 | 정렬한 주변 오차 목록 |
| S6 상호 배타/경합 | 같은 시나리오에서 일부 품목만 장시간 지연하는 순위 배치 | 고정 주변분포; 물리 의미는 시험 B에서 확인 |

0.25/0.5/0.75는 연구 격자이지 실차 상관계수의 문헌 보고값이 아니다. ρ는 단일 공통요인의 잠재 상관이고 실현 ETA의 상관을 사후 계산하여 별도 보고한다. 완전 동조/완전 독립은 회귀시험 경계로 추가한다.

### 7.3 20개 세계의 현장형 골든 케이스(직접 계산; 학술 실험이나 실측 아님)

다섯 품목 모두 필요량을 1단위라고 놓고 기한 d=200틱, 점 ETA m_i=196틱, 각 품목의 실현 ETA는 18세계에서 196틱, 2세계에서 220틱으로 고정한다. 이때 모든 품목의 MAE=2.4틱(1.2분), RMSE=√57.6≈7.589틱, 정시율=90%, 점 ETA 예측은 5품목 모두 정시. 트레일러/도크 등 모든 비의존 비용이 같다는 단순 계산용 전제를 둔다.

| 후보/구조 | 20개 세계의 늦은 품목 배치 | 공동 정시 세계 | 공동 정시 확률 | 평균 키트 지연 |
|---|---|---:|---:|---:|
| U (모든 부품 한 트레일러, 동조) | 1,2번 세계에서 다섯 모두 늦고 나머지는 정시 | 18/20 | 0.90 | (2×20)/20=2틱 |
| V (두 공유 그룹) | 품목 1·2는 세계 1,2; 품목 3·4·5는 세계 3,4에서 늦음 | 16/20 | 0.80 | (4×20)/20=4틱 |
| W (배타 지연) | 각 품목의 두 지연 세계가 겹치지 않음 | 10/20 | 0.50 | (10×20)/20=10틱 |
| 독립 이론 기준 | 동일 0.9 주변확률을 독립 결합 | 유한 20세계 실측이 아닌 기댓값 | 0.9^5=0.59049 | 20(1−0.59049)=8.1902틱 |

점 ETA/독립 모형의 세 후보 점수는 각각 동률이다. 공동분포에서는 U>V>W. 한 배치만 있고 라인 준비 및 수요가 d에 가용이며 정지 단가 c(비용/tick)가 일정하면 예시 정지비는 U=2c, V=4c, W=10c. U는 동시에 다섯 품목이 늦을 확률이 0.10, W에서는 0이다. 즉 한 배치 최대 지연과 복수 품목의 동시 실패를 구분한다. 실제 운영에서는 트레일러 수, 다른 공장에 대한 영향, 후속 소비, 주행 및 대기비 등이 같지 않으므로 이 단순 순위를 전체 비용 순위로 해석하지 않는다.

검증용으로 공동 위험 구조만 교체한 이 예제는 실측을 요구하지 않는 수학적 회귀 테스트다. 같은 트레일러의 실제 경로 공유라는 현실적 동기: https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/d755929157d74e4f8c8e70bae2a20368.html . 기존 일반 보고서의 확률 항등식: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X016/webgpt.md .

## 8. 배차점수 변경과 실무적 채택 절차

### 8.1 점수는 결합확률과 기존 장부를 연결한다

사업상 목표가 생산 공급 안정성인 경우 공동 준비시각의 분포를 도구로 사용하되 정시확률 자체를 금액처럼 합산하지 않는다. 후보 a_0(기존 배차 또는 보류), a에 대해 기존 비용 장부를 J라고 하면:

$$
J(a,\omega)=C_{\rm idle}+C_{\rm late}+C_{\rm truck}+C_{\rm inventory}+C_{\rm other},
\quad Score(a\mid I_t)=E[J(a_0,\omega)-J(a,\omega)\mid I_t].
$$

단위는 기존 비용 단위, 양수가 절감. 공통 세계의 paired 차이 평균으로 추정한다. 기존 축약 장부를 쓰는 후보 평가에서는 별도 표시하고 전체 운영 판정은 기존 전체 장부로 시행한다. 임계 확률은 경보·서비스 옵션을 위한 부가 진단으로 표시할 수 있으나 사용자 승인 없이 새로운 패널티나 단가를 부과하지 않는다.

예를 들어 기존 공장 정지 단가가 c_b(비용/tick), 라인/수요가 가용하고 단일 배치만 관련된 경우 기대 정지비의 보조 근사는 다음과 같다.

$$
c_b\, E[(\min(M,H)-d)^+]
=c_b\sum_{s=d}^{H-1}(1-F_M(s)).
$$

정수 틱에서 직접 유도한 잘린 기대 지연 식이다. H는 평가 종료 틱, F_M은 공동 최대값의 CDF. 여러 배치·상류 효과 및 중복 정지는 반드시 기존 엔진의 실제 장부를 이용한다. 기존 완료시점 지각 장부는 C_late=Σ_{o:close_o≤H} q_o r_o (close_o−D_o)^+로 유지한다(q_o 수량, r_o 비용/(수량·tick), D_o 납기). 종료 H에서 늦고 미완료인 주문의 비용 미계상 위험은 별도 진단이며 주 점수에서 새 항을 넣지 않는다. 이 장부는 내부 브리프의 정의(공개 URL not found). 설계 연계 근거는 기존 X016 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X016/webgpt.md 와 현장 가시성·긴급배송 기능 https://www.project44.com/industries/automotive/ 이며 외부 벤더가 이 정확한 식을 사용한다는 증거는 not found.

### 8.2 운영자에게 제공할 경보와 조치의 분리

Magna 사례의 ETA/EPAT 지연 경보 및 도크 할당 구조를 참고한다(https://www.automotivelogistics.media/packaging/delivering-a-smarter-factory/178993). 다음은 제안 UI/배차 기록이다.

| 계층 | 표시할 값 | 허용하는 행동 |
|---|---|---|
| Hard feasibility | 실패 정차, 사유, 차량/트레일러/화물 상태 | 기존 합법적 대기/재계획, 불가능한 행동 배제 |
| ETA / EPAT | 점 ETA, 가능하면 P50/P95 및 가장 이른 물리 가능 시각, 마지막 업데이트 | 도로·하역 관측 추가; EPAT 계산 기준 명시 |
| Kit risk | p_kit, 독립 p_ind, 확률 범위, 가장 많이 발생하는 동시 지연 그룹 | 공통 도크·도로·교대 노출을 확인 |
| Decision value | 후보의 기존 장부 기대 절감 및 불확실성, 상위 후보와 차이 | 실제로 가능한 대안 중 선택 |
| Outcome | 실현 키트·배치·작지·비용, 조치 실행 및 후속 결과 | 보정 진단 및 버전 검증 |

공동 확률 경보는 시간창 실패와 법 위반을 혼동하지 않도록 한다. 경보 기준 α와 운영자가 실제로 취할 수 있는 action을 사전 정의한다. 공장 도크 시간을 앞당기는 기능이 기존 정책에 없다면 이번 시험에 임의 도입하지 않는다.

### 8.3 비교 팔과 고정 조건

| 팔 | 평가 정보 | 점수/결합 방식 | 비교 목적 |
|---|---|---|---|
| B0 | 기존에 가용한 정보 | 기존 배차 그대로 | 전체 제품 기준 |
| B1 | 동일 관측 및 동일 점 ETA | max ETA 결정론 판정 | 단순 현장 ETA 대조 |
| B2 | 동일 관측/주변 F_i | 독립 결합 | 의존성을 뺀 대조 |
| B3 | 동일 관측/주변 F_i | 공유 노출 공분산·Gaussian copula 또는 공동 표본 | 결합 정보의 순수 효과 |
| B4 | 동일 관측/주변 F_i | 꼬리 공통 블록·경험적 공동 표본 | 공분산만의 한계 |
| B5 | 위와 동일, 동결된 공동 시나리오 | 기존 장부를 복원 분기에서 평가 | 실제 행동 효과 확인 |

B2–B4는 동일 후보 생성, 목표함수, 물리 제약, 계산예산과 비용 근사로 비교한다. B5의 비용 평가기 자체가 다르면 B3→B5는 별도 변경효과이다. B0와의 운영 차이는 기준정책 전체 변화이다. 모든 팔에서 외부 수요, 기존 장부, 실행 horizon, 차량/트레일러 초기 상태 및 수, 도크 수, 출발/입고/생산 규칙, 휴식/용량 등 법적/물리 제약을 고정한다. 의존 환경의 재구성은 명시된 S0–S6 스트레스 환경에만 적용한다.

먼저 기존 정책 실행 중 모든 B1–B4 후보 점수를 shadow로 저장한다. 그 다음 이미 관측된 공통 상태를 복원하고 동일 미래 외생 환경 및 동일 continuation policy로 후보를 비교한다. 마지막으로 실제 운영정책을 바꾼 전체 실행을 비교한다. 평가기 내부 RNG와 실현 RNG를 분리하고, 공통 사건 ID 기반 난수를 사용한다. 미래 환경 시드의 미실현 난수를 배차기가 읽지 못하도록 별도 인터페이스와 테스트를 둔다.

### 8.4 보류 시드와 보정·순위·행동 결과

훈련/검증/테스트를 세계 또는 날짜 블록 단위로 완전히 분리한다. 다른 판의 도로/교대 조건을 동일하게 취급하지 않는다. 동일 판에서 held-out 시드는 B0–B5 공통, 시드/판/환경을 공개한다. 표본수 및 검정력 기준은 예비 짝차의 분산과 사전 의미 있는 효과량으로 정한다. 적정 운영 시드 수 및 비용/OTIF 마진은 기존 판단계약 우선, 현재 X016 직접 수치 기준 not found.

| 지표(자체 측정 계약) | 산식 및 분모 | 방향 |
|---|---|---|
| 주변 ETA 보존 | 품목별 정렬 잔차 배열의 hash, MAE_i=N_i^-1 Σ|A−m| 및 RMSE_i=√(N_i^-1Σ(A−m)^2), 개별 정시확률 및 분위수 | 시험 A에서 동일. N_i=해당 품목의 고정 유효 관측 수; 검열·무효 수 별도 |
| 공동 Brier score | BS=N^-1 Σ_n(p_n−Y_n)^2, Y_n=1{실제 공동 충족≤d_n} | 낮을수록 좋음; N=사전 지정된 유효 결정-배치-후보 건수 |
| 로그손실 | LL=−N^-1 Σ_n[Y_n log p_n+(1−Y_n)log(1−p_n)] | 낮을수록 좋음, 잘못된 0/1의 확신은 무한대, 수치 clipping 규칙 동결 |
| 확률 보정 | 사전 지정 bin j에서 예측 평균 Σp/n_j와 실현 비율 ΣY/n_j, n_j>0 | 두 값이 일치하는지 및 관측 수 표시 |
| 동시 지연 | N^-1 Σ 1{Σ_i 1(A_ni>d_n)≥k}, k=1…5 | 다수 품목 동시지연 꼬리 진단 |
| false approval | #{p_hat≥α, p_ref<α}/#{p_hat≥α} | 승인 분모 명시. p_ref의 표본구간이 임계치를 가로지르면 미결 분리 |
| false rejection | #{p_hat<α, p_ref≥α}/#{p_ref≥α} | 참 가능 후보 분모 명시 |
| 순위 비교 | 올바른 방향으로 정렬한 후보쌍 수/기준 순위가 통계적으로 비교 가능한 후보쌍 수 | 동률·미결 건수 별도 |
| 선택 후 regret | J_ref(a_selected)−min_{a∈U_feasible}J_ref(a) | 낮을수록 좋음, 비용 단위; reference는 독립 평가 세계에서 고정밀 재생 |
| 실제 운영 | 기존 총비용, 정지비/틱, 지각비, 운송비, 재고비, 기존 OTIF, 막힌 작지·법 위반·미완료, 연산시간 | 원래 판정계약 유지 |

p_ref는 같은 상태와 후보에 대한 별도 고정밀 공동 실행 확률이지 단일 실현의 성공여부가 아니다. log loss, Brier 등 학술적 정의의 근거는 기존 X016 §7.3 및 거기 인용된 Gneiting/Raftery (2007), JASA 102(477), 359–378 https://doi.org/10.1198/016214506000001437 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X016/webgpt.md . 새로운 지표 분모는 위 제안대로 정의했다. 데이터가 같은 배치·시드에서 반복되면 독립 행으로 검정하지 않는다. 시드별/날짜 블록별 paired bootstrap 또는 사전 지정 짝차 신뢰구간을 사용한다.

예시 골든 케이스 U에서 실제 p=0.9, 독립 예측 q=0.59049이면 BS의 기대 증가분은 (p−q)^2≈0.09580. 이는 E[(Y−q)^2]=p(1−p)+(p−q)^2라는 직접 유도에 따른 예시이며 실험 결과가 아니다. W의 p=0.5에 같은 독립 예측을 쓰면 반대로 과신이며 증가분은 약 0.00819. 같은 주변 ETA 오차에서 공동 calibration이 달라지는지를 보이는 손계산 기준이다.

정차별 재검사의 실행 비용도 기록한다. 실제 ETA 갱신이 발생하지 않은 상황에서 후보별 전체 시뮬레이션을 무조건 매 tick 반복하는 것은 운영 요구로 확인되지 않았다. 제안은 이벤트 발생 또는 해당 노출 갱신시 캐시 무효화, 가까운 순위/확률 임계치 후보에 추가 표본, 마지막 후보만 필요한 경우 전체 분기 재생이다. 공개 벤더 SLA 또는 TAKT 전용 계산시간 한도 not found. 동일 예산에서 B2/B3/B4를 비교하지 않으면 표본 수 차이를 모델 개선으로 잘못 해석할 수 있다.

### 8.5 채택 또는 반증

| 명제 | 반증/보류 조건 |
|---|---|
| 공동 예측이 유용 | 동일 주변분포의 충분한 held-out 표본에서 BS/log loss·calibration이 사전 기준 이상 개선되지 않거나 악화되면 의존모형의 채택 근거 없음. 신뢰구간이 넓으면 미결 |
| 실제 결정이 유용 | 더 좋은 보정에도 regret·전체 비용·OTIF 및 기존 판단계약의 의미 있는 개선이 없다면 배차 교체는 보류/기각, 진단만 남길 수 있음 |
| 상관을 추가해도 독립 상황은 손상되지 않음 | S0에서 B3가 허위 상관을 생성하거나 순위/보정 악화가 있으면 반증 |
| 법과 물리 준수 | 기존 지원 제약 위반 증가 또는 막힌 작지 등 계약 위반이면 비용 이득과 무관하게 실패 |
| 공분산이면 충분 | 동일 공분산·다른 꼬리의 held-out 시험에서 B4가 뚜렷하게 우세하면 2차 모멘트 단독 모델을 기각 |
| 자산/정차 귀속이 맞음 | 트레일러 이동을 이중 표본화하거나 인수 시점 이전/이후 운전자·자산·화물 상태를 잘못 전달하면 구현 실패 |

외부 실제 연구에서 이 전체 계약에 따라 자동차 다섯 부품 결합모형을 반증한 현장 결과는 **not found**. 프로젝트 실험도 실행하지 않았다. 정차 후 재계산과 현장 의사결정의 근거는 Odette OT10/OM41, SAP/Penske/Magna 사례 및 법규 문서이고 채택 여부는 TAKT 자체의 짝 시드 검증으로만 판정한다.

## 9. 적용 작업안과 확인하지 못한 부분

**권장 구현 순서(제안):**

- PRAC-A: 기존 기준판에 출하, 트레일러 결합/분리, 게이트, 작업 시작/완료, 입고 사용가능, 교대/도로 및 ETA 발행/수신 이벤트를 계측. 동일 seed에서 기존 비용/상태 hash 보존 확인.
- PRAC-B: 위 C1–C8 및 20개 세계 골든 케이스를 추가하고 시간창·물량·법적 상태를 정차 직후 검사. 현재 지원하지 않는 축하중 등을 unsupported로 기록.
- PRAC-C: 도로 구간·시간대별 P50/P95와 도크 서비스·대기시간을 분리. 동시 노출 ID로 잔차를 추정. 실측 부족 시 합성으로 명확히 구분.
- PRAC-D: B1–B4 shadow 및 고정 후보 시험, 동일 주변 ETA 해시, 결합 보정/순위 검증.
- PRAC-E: 동결된 held-out 시드와 기존 판정계약으로 B0–B5 운영 비교. 결과가 나쁜 조건은 실패로 남긴다.
- PRAC-F: 통과 조건에서만 배차 적용. 장부 종료 미계상, 새로운 도크 수, 재고 버퍼/운행 법규 추가 등은 본 변경과 분리된 연구로 다룬다.

실무용 이벤트 계약 예시(제안):

~~~text
board, policy_version, model_version, world_seed, evaluation_seed,
state_hash, decision_tick, candidate_id, continuation_policy_id,
tractor_id, driver_id, trailer_id, coupling_interval, freight_id,
part_id, quantity, unit, plant_id, stop_id, sequence_no,
edge_id, direction, time_bucket, incident_id, shift_id, dock_pool_id,
scheduled_window, eta_issued_at, information_received_at, event_time,
gate_in, load_start, load_end, gate_out, stock_available_tick,
availability_quantity, existing_legal_state, existing_load_state,
feasible_before, feasible_after, reason_code,
marginal_hash, dependence_arm, scenario_count, kit_p, kit_p_ind,
p_interval, max_eta_point, actual_kit_tick, actual_batch_tick,
action_selected, actual_cost_by_ledger_term, otif_num, otif_den,
unclosed_overdue_count, compute_ms
~~~

위 필드는 표준을 준용한 내부 로그 설계이며 원 표준 schema 그대로가 아니다. 근거: https://ref.gs1.org/epcis/ObjectEvent ; https://www.odette.org/resources/inbound-transport-track-trace-api ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/d755929157d74e4f8c8e70bae2a20368.html .

**한계 및 미확인 목록**

| 필요한 증거 | 이번 결과 |
|---|---|
| 실제 자동차 5부품의 도로-교대-도크-입고-배치 연계 원자료 | not found |
| 5부품 결합 확률을 명시한 ISO/IEC/SEMI/VDA/VDI/ASTM/SAE 규격 및 보편적 α | not found |
| 각 지역 공장별 공유 도로/교대/도크 실제 잔차 상관·꼬리 의존 수치 | not found |
| 벤더의 확률적 VRP 오판율·극값 근사 오차 및 독립 대조 상관절감률 | not found; 시드 학술 사례와 구분 |
| Magna 40% 성과의 원 분모, 원 공동 사례집 및 상관 기여 | not found; 인터뷰 보도만 |
| Penske 비용 절감의 독립 대조 및 기존 총비용 | not found; 벤더 사례만 |
| NPMRDS 일반 사용자 원시 트럭 자료 접근 권한, WebTRIS 최신 실제 응답, 지역별 데이터 적합성 | not found / 문서 수준 확인 |
| TAKT held-out 보정 및 배차 성과, 계산 예산, 최적 모수·필요 표본 수 | not found; 계획·회귀시험을 제시했으나 실제 실행하지 않음 |

LK03 원문은 §§2.1과 Appendix A의 본문 및 페이지 이미지를 확인했다. VDA 5011은 PDF 텍스트를 읽었으나 해당 페이지 이미지의 캐시 오류가 있었다. SAP 일부 Help 페이지는 직접 열기에서 캐시 오류/동적 로딩 때문에 색인된 공식 기술 문서 설명으로 제한했다. Odette OA02/OT10의 공개 소개는 열람했지만 등록 후 전체 첨부 사양까지 검증하지 않았다. ATRI는 공식 색인 발표문만 확인(직접 접근 403). Bakach 출판사 직접 접근 및 EconStor 원문 재접근에 실패하여 기관 서지·공개 초록과 기존 보고서 범위만 인용했다. Rostami의 출판사 초록, Bomboi 공개 본문을 재확인했다. 데이터 API 실행·코드 실행·실차 자료 수집이나 라이선스 개별 검토는 하지 않았다. 이 한계 때문에 제시한 합성 수치와 제품 사례는 TAKT의 예상 성과 또는 채택 확정으로 쓰지 않는다.

## 10. 최종 대응표 — 이 시각이 우리 사례에서 바꾸는 것

| 현장 실무 시각이 바꾸는 항목 | TAKT 권고 | 근거 URL |
|---|---|---|
| 측정 지점 | 출하/게이트/입고/사용가능을 분리, 단품 납품정확도와 키트 및 작지 OTIF를 별도 계산 | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://www.vda.de/dam/jcr%3A5fc0cced-2e30-4c34-aa13-945cd04b99b5/VDA%20Empfehlung%205011%20V.pdf |
| 관측가능 정보 | ETA 발행과 이벤트 수신 기록, 미래 미실현 정보 차단, 정차마다 공동 갱신 | https://ref.gs1.org/epcis/ObjectEvent ; https://www.odette.org/news/story/publication-of-iftsta-message ; https://www.odette.org/resources/inbound-transport-track-trace-api |
| 자원 공유 | 트레일러/트랙터/화물 별도 상태, 도크 예약·교대의 실제 공유 큐 | https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/d755929157d74e4f8c8e70bae2a20368.html ; https://www.odette.org/news/story/further-advance-in-digital-collaboration-between-the-automotive-industry-an |
| 하드 제약 | 부분 하역 후 무게·배치 재검사, 기존 운전/휴식 규칙 절대 유지 | https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en |
| ETA의 신뢰도 | 도로 P50/P95와 도크 체류, 공동 관측 식별자, 벤더 낙관/비관 값을 보정 없는 분위수로 사용 금지 | https://www.fhwa.dot.gov/policyinformation/pubs/traffic-data-applications-highlights/traffic-data-for-performance-management.cfm ; https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ ; https://developers.google.com/maps/documentation/routes/reference/rest/v2/TrafficModel |
| 실무 대응 | ETA·EPAT→지연 경보→운송사·도크·생산 조정과 결과를 기록; 성과는 벤더 주장과 분리 | https://www.automotivelogistics.media/packaging/delivering-a-smarter-factory/178993 ; https://www.penskelogistics.com/insights/case-studies/automotive-case-study/ |
| 공개 시험 입력 | 기관 도로자료 및 SUMO 개별 경로 재생, 합성 충격과 실측 보정을 분리 | https://nationalhighways.co.uk/roads-and-travel/road-projects/travel-time-reporting-tool/ ; https://www.bayerninfo.de/en/about-bayerninfo-1/data-offer/private-transport-data ; https://www.data.go.kr/data/15040463/openapi.do ; https://eclipse.dev/sumo/docs/Simulation/Output/VehRoutes.html |
| 점수와 반증 | 동일 주변분포에서 결합 확률·순위·기존 장부 성과를 held-out 짝 시드로 확인하고 개선 없으면 배차 교체 기각 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X016/webgpt.md ; https://doi.org/10.1198/016214506000001437 ; https://link.springer.com/article/10.1007/s10288-021-00476-z |
