---
id: X025-webgpt-practice
question_id: X025
domain: logistics
source: webgpt-practice
title: 광역 운송시간의 상관과 꼬리 위험
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #1 — 같은 도로망을 쓰는 차량들이 동시에 늦어지는 위험을 과소평가하지 않기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X025 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 밀크런 통행시간 공동충격 — 실무 교통자료, 표준 인터페이스, 벤더 기능과 현장 검수 계약

- 조사일: 2026-11-28
- 대상: TAKT 자동차 조달 물류 이산사건 시뮬레이터
- 기존 총론: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X025/webgpt.md (GitHub 플러그인으로 master 원문 열람).
- 이번 시각: 실제 도로 관리기관, 자동차 물류업계, 운송 계획·교통 데이터 공급업체가 무엇을 측정·교환·검수하는가. 총론의 학술 copula 비교, 분위수 회귀 문헌, 기존 데이터 목록을 반복하기보다 실제 구매/수집 가능한 자료와 업무 계약, 공공기관 실증 및 검수 절차를 추가한다. Deep Research 미사용.
- 표시: **[규정]** 관할에 적용되는 법적 성과측정/교환 규정; **[표준/지침]** 표준 및 정부/협회 권고의 범위; **[실측]** 해당 관측의 수치; **[벤더]** 벤더의 공개 기능 또는 사례 설명(독립 성능 검증은 아님); **[제안]** 본 보고서의 TAKT 설계·수학적 유도; **[한계]** 이번 조사에서 확인되지 않은 부분. 'not found'는 공개 조사 범위에서 확인하지 못했다는 뜻이다.
- 가정: 사용자 제공 30초/틱, 한 판 약 8.6일, 동일 시드 정책 짝비교, 부품 공장과 조립 공장, 도로 이동과 생산/도크 이벤트를 별개로 평가. 내부 프로젝트 브리프 00-PROJECT-BRIEF.md의 Leipzig 24,780틱은 743,400초 = 약 8.604일이다. 이 문서는 기존 코드나 현지 운행 데이터의 구현 감사가 아니다. 프로젝트 설정의 공개 URL: not found.

## 0. 실무 관점의 결론

**먼저 예측 행렬과 관측 교통장을 분리하고, 실제 날짜의 회랑별 교통상태를 시나리오로 저장·재생하라. 조건부 분위수는 계획과 개별 분포 교정에 사용하며, 모든 차량이 함께 읽는 공통 충격은 별도 시나리오 관리자에 맡긴다. 독립 추출은 동일 주변분포의 검수 대조군으로 남긴다.**

이 방식은 FHWA SHRP2 L04의 외생 시나리오 생성기–교통 시뮬레이션–차량 궤적 후처리 구조를 TAKT 규모에 맞춰 축약한 제안이다. 그 사업은 실제 교통 모델에 날씨·수요·사고 시나리오를 적용하지만, TAKT의 간이 인자식 자체를 승인한 것은 아니다. 출처: FHWA, SHRP2 L04, https://www.fhwa.dot.gov/goshrp2/Solutions/Reliability/L04/Reliability_in_Simulation_and_Planning_Models .

| 실무에서 확인한 것 | TAKT에서 달라질 결정 | 근거/지위 |
|---|---|---|
| 시간에 따라 달라지는 계획 행렬은 실제 상용 라우터가 제공 | 출발시각별 계획 ETA를 인터페이스로 분리 | PTV Logistics, https://developer.myptv.com/en/documentation/matrix-routing-api/concepts/time-dependent-matrix [벤더] |
| 과거 전체 경로 통과 차량의 분포와 구간 통계는 다르게 얻을 수 있음 | 링크 주변분포만이 아니라 경로 실측 분위수까지 교정 | TomTom, https://docs.tomtom.com/traffic-stats/documentation/product-information/faq [벤더] |
| 사고·날씨·수요 조합이 도로 신뢰도 시나리오의 실무 입력 | 회랑 사건을 차량별로 생성하지 않음 | FHWA, https://ops.fhwa.dot.gov/shrp2/products.htm [지침/사례] |
| 평균으로 만든 합성일의 부적절함을 교정 지침이 명시 | 동일 날짜의 여러 링크를 함께 재생, 혼잡 발현·회복 시각 검수 | FHWA 2019, https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm [지침] |
| 자동차 물류에서는 운송 상태 보고와 예외 통보가 별도 업무 | 예상 도착과 실제 도착, 사건 발생과 수신시각, 도크와 도로를 분리 | Odette 2021, https://www.odette.org/news/story/publication-of-iftsta-message ; EUROLOG BMW 사례 https://www.eurolog.com/en/use-cases/real-time-control-in-supply-chain-at-bmw-group/ |
| 어느 공장 판에나 적용되는 잔차 상관·지속시간·공동 지각 허용오차 | not found. 외부 지수로 임의 확정하지 않음 | 본 조사 한계 |

이번 조사에서 얻은 새로운 중요한 수치는 South Carolina의 2022 기준 TTTR 1.31 및 목표 1.45, Greenville I-85의 FHWA 2018 병목 TRI 1.78·PTI 3.12, ATRI 2025 관측 첨두/비첨두 트럭 속도 36.1/53.1 mph이다. 서로 다른 기간, 지리 및 분모이므로 하나의 보정 계수로 합치지 않는다. 각각의 원문 및 해석은 §4에 적었다.

## 1. 실제 업무 경계와 표준: 출발할 때 무엇을 알고 있는가

### 1.1 자동차 운송 상태 보고와 도로 정보는 서로 다른 업무 데이터

| 문서(기관·연도·버전) | 공개 원문에서 확인한 적용 대상 | 범위 밖 |
|---|---|---|
| Odette, Transport Status Report OM41, 2021-07-01, EDIFACT IFTSTA 기반 | 운송 진행 또는 운송 중 사건을 주기적/사건별로 전달; 공급망 참여자 간 자재·부품 등의 상태 공유 | 도로 링크 분포, 상관계수, 시간 슬롯 길이 규정 아님. https://www.odette.org/news/story/publication-of-iftsta-message |
| Odette, OA02 Automotive Supply Chain API for Transport Track & Trace, v1.0, 2021-09 | 기존 EDI를 보완하는 운송 정보 REST API 데이터 모델/기능 | 확률모형 표준 아님. https://www.odette.org/resources/inbound-transport-track-trace-api |
| VDA 4945, Transport status report with EDI, v3.2, 2026-10 | 발송인부터 환적지·수하인까지 운송 사건 상태정보를 자동차사와 물류사 사이에 전달하는 권고 | 공개 검색 색인의 공식 페이지 설명까지만 확인; 원본 ZIP 및 상세 코드·필수 필드 not found. https://www.vda.de/en/news/publications/publication/vda-4945---transport-status-report-with-edi-v-3.2-2026-10 |
| GS1 EPCIS, ObjectEvent 공개 어휘 | eventTime(실제 사건으로 주장하는 시각), eventTimeZoneOffset, readPoint, recordTime(저장소 기록시각) 등 구분 | 도로 속도장 또는 미래 확률 예측을 제공하는 규격 아님. https://ref.gs1.org/epcis/ObjectEvent |
| ISO 17572-1:2022, ed.3, ITS 위치참조 | 다른 지리 DB 사이에서 교통현상 위치를 해석하기 위한 위치참조 개념과 요구사항 | 공개 초록 확인; 유료 표준의 세부 요구사항은 미열람. 분포/상관 규정 not found. https://www.iso.org/standard/81955.html |
| 유럽위원회 위임규정 (EU) 2022/670, Art.3, 6, 7 등 및 부속서 | 국가 접근점 등을 통한 실시간 도로 정보 교환·재사용, 품질 메타데이터, DATEX II(EN 16157/CEN/TS 16157) 등 표준화 요구 | 법적 데이터 교환 범위와 라이선스 조건을 고려해야 하며 무료 전 기간 트럭 GPS 공개 의무로 해석 불가. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32022R0670 |
| DATEX II v3.4 공개 사용자 문서 | 실측/가공/예측 데이터 구분, 위치·시각·측정기간, 도로 상태, 통행시간 종류와 차량 종류 등 | 각 제공기관의 실제 공급 범위·결측률은 별도 확인. https://docs.datex2.eu/v3.4/general/index.html |

[표준/지침] 이 범위에서는 VDA/Odette가 공급망 이벤트, GS1이 비즈니스 사건과 기록의 시각, ISO와 DATEX II가 위치·도로 상태 교환에 직접 관련된다. ISO/IEC, SEMI, VDI, ASTM, SAE에서 자동차 밀크런 링크 잔차의 copula, 공통인자 적재량, 공동 지각 허용오차를 규정하는 공개 원문은 not found. 규격 번호를 관련 없는 안전·공정 규격으로 채우지 않았다. CEN 전문, VDA ZIP, Odette 전체 규격은 이번 조사에서 대조하지 못했으므로 준수 인증 또는 전체 필드의 의무성 주장도 하지 않는다.

### 1.2 도로에서 무엇을 측정할 것인가

[표준/지침] DATEX II의 공개 설명은 도로 통행시간 자료를 보통 가공된 값으로 다루며, 현장 장치가 직접 측정한 자료도 제공할 수 있다고 구분한다. 통행시간 종류에는 estimated, instantaneous, reconstituted, best 등이 있다. 측정/계산 시각, 기간, 위치, 차종과 별도로 실제 값·자유류·평상시 예상시간을 구분할 수 있다. 출처: https://docs.datex2.eu/v3.4/general/index.html ; https://docs.datex2.eu/levels/mastering/roadtrafficdata/ .

[제안] 이 구분에 맞춰 TAKT 데이터 계약을 아래처럼 만들자. 필드명은 표준의 정확한 XML/JSON 이름을 복제한 것이 아니라 내부 초안이다.

| 레코드 | 필요한 필드 | 검수/실패 사례 |
|---|---|---|
| 도로 지도 | provider, map_version, directed_link_id, geometry, length_m, direction, road_class, access_profile, corridor_id | 공급자마다 링크가 다름. 위치를 매핑하고 버전 변경 때 재검증 |
| 운행계획 | trip_id, truck_id, planned_departure, promised_arrival, route_version, predicted_time_s, traffic_mode, request_time, as_of | 예측을 실제로 잘못 적재하는 것을 차단 |
| 교통 관측 | event_time, period_s, published_at, available_at, link_id, vehicle_class, value_type, travel_time_s, reference_time_s, sample_n, quality, imputed | 관측 시작/끝 및 집계 수준, 데이터가 늦게 전달될 때 정보 누출 방지 |
| 외생 교통 사건 | event_id, event_type, affected directed links, start, known_at, end/reopened_at, severity, source | 사고/공사 중복 업데이트를 별도 사고로 합산 금지 |
| 차량 실현 이동 | trip_id, vehicle_class, segment_entry, segment_exit, gps/map_match_quality, route_taken | 교통 예측치로 실측을 채우면 provenance를 proxy로 표시 |
| 수령 및 서비스 | appointment, gate_arrival, dock_start, unload_end, material_available, work_order/part-group mapping | 도로 통행시간에 도크 대기나 하역을 혼입하지 않음 |
| 정책 정보기록 | decision_time, forecast_version, data_vintage, last_observation_time, forecast_horizon | 실제 출발 이전 알려진 정보만 사용 |

측정 예:

$$
T_e^{obs}=t_e^{exit}-t_e^{entry},\quad
D_e=T_e^{obs}-T_e^{ref},\quad
d_e=D_e/L_e.
$$

e는 방향 도로 구간, t는 초 단위의 연속 물리시각, T와 D는 초, L_e는 km일 때 d_e는 초/km다. 자유류 기준과 평상시 기준은 별도 컬럼이다. D_e의 음수를 없앨지 여부는 데이터·지표 계약에 명시한다. 도로상의 정차는 도로 시간에 포함하고 공장 진입 후 게이트/도크는 별도로 적재하는 본 보고서의 경계 선택이다. 위치참조와 값 종류의 근거: ISO 17572-1 및 DATEX II 위 URL; FHWA 도로 지연 측정 사례 https://ops.fhwa.dot.gov/freight/freight_analysis/mobility_trends/national_list_2018.pdf .

### 1.3 BMW 실제 사례의 함의: ETA를 고쳐도 과거의 약속을 덮어쓰지 않는다

[벤더] EUROLOG의 BMW Group Connected Supply Chain 사례는 다중 운송수단에 걸쳐 실제 운송시간을 ETA 정보에 반영하고, 출발 지연·수량 편차·지각 등 예외에 통보를 제공한다고 설명한다. 사례 문서상 일부 공급망 연결과 시험 버전은 수개월 단위로 수행되었다. 독립적으로 검증된 ETA 오차 분포, 노선별 원자료, 조달 트럭의 교통 공통인자 계수, Leipzig/Regensburg별 공동 지각 확률: not found. 출처: EUROLOG, Real-time control in supply chain at BMW Group, 발행연도 페이지에서 not found, https://www.eurolog.com/en/use-cases/real-time-control-in-supply-chain-at-bmw-group/ .

[제안] TAKT 배차의 운용 의미를 세 가지로 분리한다.

- 운송 약속 N: 고객/도크에 처음 약속한 기준 또는 계약에 따라 조정된 기준. 변경 이력은 append-only.
- ETA(t): 시각 t에 배차 담당자가 추정한 도착시각. 사고 통보가 오면 업데이트 가능.
- A: 실제 게이트 도착 또는 실제 수령완료 중 계약으로 정한 사건. ETA와 분리.

도로 정시 도착은 1(A ≤ N)이다. 예측이 나빠 ETA를 지연 후 다시 산정한 것만으로 실제 지각이 사라지는 것으로 계산하지 않는다. 집계 시 원약속 기준과 공식적으로 재합의된 약속 기준을 따로 보고한다. 이 계산은 TAKT의 검수 정의다. 자동차 분야의 상태 전달 및 예외 통보 근거는 Odette OM41와 EUROLOG 위 URL이다.

## 2. 벤더 문서로 확인한 출발시각별 행렬과 조건부 분위수

### 2.1 PTV Logistics: 계획 입력의 세 종류

[벤더] PTV Matrix Routing API의 공개 개념 문서는 시간 독립, 특정 시점, 기간별 프로파일을 구분한다. 다음은 문서의 선택지 요약이다.

| 종류 | 요청 파라미터의 의미 | 결과/해석 |
|---|---|---|
| Time-independent | AVERAGE, startTime 없음, duration=0 | 날짜 무관 평균 도로 속도 기반 계획시간 |
| Point-in-time | AVERAGE 또는 REALISTIC, 지정 시각, duration=0 | 특정 시점의 계획 통행시간. REALISTIC는 현재 상황도 이용 |
| Multiple TravelTime | AVERAGE 또는 REALISTIC, 시작시각·양의 duration | 시간 범위에 걸친 같은 경로의 통행시간 프로파일. 인코딩된 응답 해독 필요 |
| CONSTANT | 설정된 차종의 고정 속도, 교통상황을 반영하지 않음 | 결정론적 기준 팔에 해당. 관측 자유류 속도와 자동으로 같지 않음 |

PTV가 설명하는 AVERAGE는 시각을 지정하면 전형적인 요일·시간대 교통상황을 이용하며, REALISTIC는 라이브 상황까지 사용하여 짧은 미래에 적합하다. 따라서 동일 요청이라도 REALISTIC는 호출 시점에 따라 결과가 달라질 수 있다. 원문: https://developer.myptv.com/en/documentation/matrix-routing-api/concepts/time-dependent-matrix ; https://developer.myptv.com/en/traffic-modes-matrix .

[벤더] PTV Routing API는 대형 상용차의 크기·중량·도로 접근 조건을 고려하는 트럭 경로 기능과 날짜/시각의 제한을 설명한다. 출처: https://developer.myptv.com/en/documentation/routing-api ; https://developer.myptv.com/en/documentation/routing-api/concepts/date-and-time .

[제안] M_ij(t|I_s)를 시각 s에 아는 정보 I_s로 출발 t의 i→j 계획시간을 산출한 행렬[초]로 두고, 조회 당시 라우터 지도·프로파일 및 request_id를 고정한다. 시뮬레이터의 실제 교통 세계 ω에서 진입시각 t의 실현시간 T_ij(t,ω)는 별도 함수다. 예측 행렬에 이미 혼잡이 들어가 있다면 전체 혼잡 배율을 다시 곱하지 말고, 그 기준과 일치하는 조건부 잔차로만 보정한다. 다른 정책이 우회해서 경로 P_ij를 바꿨다면 실제 달린 경로를 기록한다. 실측을 동반하지 않은 벤더 ETA의 정량 오차: not found.

### 2.2 Google Routes API: '낙관/비관'은 곧 Q05/Q95가 아니다

[벤더] Google Routes API는 TRAFFIC_AWARE_OPTIMAL 및 DRIVE 조건에서 BEST_GUESS, OPTIMISTIC, PESSIMISTIC이라는 예측 옵션을 제공한다. 예측은 과거 및 현재 교통 정보를 활용할 수 있고 BEST_GUESS가 다른 두 예측의 바깥으로 나오는 경우도 가능하다고 명시한다. 문서 예시는 Kyoto의 한 요청에서 OPTIMISTIC 1,238초, PESSIMISTIC 2,436초를 보여 준다. 이는 문서의 예시 응답이지 Kyoto나 Mikawa의 실측 표본 통계가 아니다. 이 이름들에 대응하는 고정 5/50/95 분위수의 확률 보장: not found. 출처: https://developers.google.com/maps/documentation/routes/traffic-model ; https://developers.google.com/maps/documentation/routes/reference/rest/v2/TrafficModel .

[제안] 이 값들은 계획상의 낙관/비관 스트레스 시나리오 입력으로 태그할 수 있으나, 세 값을 정렬해 경험 분위수 또는 삼각분포로 선언하지 않는다. 대형 트럭 접근제약이나 전체 회랑의 동시 확률 또한 위 옵션으로 검증된 것이 아니다. 특정 벤더의 재사용 권한·저장 조건은 계약 확인이 필요하며, API 호출 및 결과 검증은 미수행이다.

### 2.3 TomTom Traffic Stats: 역사적 통계와 실제 전 구간 통과를 구별

[벤더] TomTom은 Route Analysis API와 포털에서 날짜 범위·시간대별로 도로 구간 및 경로 통계를 조회할 수 있도록 문서화한다. 아래는 구매/시험 시 어떤 필드를 요청할지 정리한 것이다.

| 조회 대상 | 공개 문서의 산출물 | TAKT 이용 |
|---|---|---|
| 구간 | 시간/날짜 구분, 평균·중앙값 시간, 속도 분위수, 속도/시간 표준편차, sample 관련 필드, 도로 등급 | 주변분포와 도로 분류 |
| 경로 | 전체/관측 길이, 평균·중앙값 시간, 5~95분위(5% 간격, 총 19점), PTI 및 시간비 | 경로 꼬리 검수 |
| fullTraversal=true | 모든 구간을 통과한 차량에 한해 경로 통계 계산 | 실제 연속 경로의 분포 검수 후보 |
| 일반 구간 분석 | 전체 통과를 하지 않은 차량도 구간별 정보에 포함 가능 | 경로별 통과 표본과 동일한 코호트로 가정 금지 |

출처: TomTom Traffic Stats, Route Analysis API(service v1, 문서 개정 2025-03-27), https://docs.tomtom.com/traffic-stats/documentation/api/route-analysis ; FAQ https://docs.tomtom.com/traffic-stats/documentation/product-information/faq ; 포털 결과 https://docs.tomtom.com/traffic-stats/documentation/user-guide/output-results/route-analysis-results .

[벤더] fullTraversal 선택은 경로 일부만 통과한 차를 제외해 표본이 감소할 수 있다. 긴 문전 간 경로에서는 주의를 권한다. 전 구간 통과의 표준편차를 이용할 수 있지만, 공개 결과 스키마는 일련의 개별 차량 GPS 시계열을 그대로 제공하는 것과 다르다. 출처: https://docs.tomtom.com/traffic-stats/documentation/user-guide/report-creation-process/create-the-report ; 위 FAQ와 Route Analysis API.

| 포털 기본 사용 제한(공개 문서) | 수치 |
|---|---:|
| Route Analysis 한 요청의 날짜 범위 수 | 24 |
| 한 날짜 범위 | 최소 1일, 최대 1년 |
| 시간대 집합 수 | 24 |
| 시간대 집합의 길이 | 최소 15분, 최대 24시간 |
| 한 요청의 경로 수 | 20 |
| 경로 최대 길이 | 200 km |

출처: https://docs.tomtom.com/traffic-stats/documentation/user-guide/introduction . 이는 계약·상품 구성에 따라 다를 수 있는 벤더 사용 제한이지 교통의 고유 시간 분해능이 아니다. 한 날짜를 하루 단위로 조회하고 15분 시간대를 나누는 것은 가능성 있는 구매 요청이지만, 모든 판의 충분한 트럭 표본과 연속 8.6일 교통장 원자료를 실제로 얻을 수 있는지: not found. 데이터 권한, 비용, 제공 형태 실견적: not found.

**PTI의 분모 주의:** TomTom API의 planningTimeIndex는 조회 시간대의 Q95를 지정된 base time set의 평균시간으로 나눈 값이다. 평균 travelTimeRatio 역시 base time set의 평균을 분모로 삼는다. FHWA의 자유류 기준 PTI 및 중앙값 기준 TTTR과 혼용 금지. 출처: https://docs.tomtom.com/traffic-stats/documentation/api/route-analysis .

### 2.4 조건부 분위수의 실무 최소 구현

[제안] 벤더/운송사에서 Q를 직접 구하거나 날짜별 통행시간을 받았다면, 시간대·요일·도로 등급·차종·당시 알려진 교통 조건 x에서 다음 경험분포를 먼저 구성한다.

$$
\widehat F_{e,x}(y)=\frac{1}{n_{e,x}}\sum_{i=1}^{n_{e,x}}\mathbf1(T_{e,i}\le y),\quad
\widehat Q_e(p|x)=\inf\{y:\widehat F_{e,x}(y)\ge p\}.
$$

T와 y는 초, n은 해당 조건의 유효 관측 수, p는 [0,1] 확률이다(역분포 정의는 0<p<1). 경험분위수의 정렬 방법 및 작은 n의 처리 규칙을 사전 명시한다. 시간/도로 조건별 표와 실제 경로 분포를 확보할 수 있다는 실무 근거는 TomTom 문서와 PTV 시간 의존 행렬이다. 이 식은 통계적 정의를 적용한 제안으로 벤더 내부 계산 방법을 추정한 것은 아니다.

데이터가 부족하면 도로 등급 단위로 주변분포를 부분 공유하는 후보를 두되, 현지 검수 없이 타국 수치를 대입하지 않는다. 원자료가 있다면 분위수 회귀의 pinball loss L_p(u)=u(p-1(u<0)) 최소화를 사용해 출발 조건별로 Q를 추정할 수 있다. 수학 및 연구 배경은 기존 총론 §2.2, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X025/webgpt.md 에 맡긴다. 벤더별 원시 분포의 적합 함수, 회귀계수 및 내부 상관 처리: not found.

계획상 시간 여유 B_p=Q(p|x)-Q(0.5|x), 단위 초. 지정된 조건과 도로 여행의 p 수준을 목표로 한 시간 여유이지, 도크/부품 완결까지 포함한 OTIF의 확률 보장은 아니다. 예를 들어 두 배송 모두 95%의 한계 정시 확률을 가져도 동시 정시 확률의 범위는 수학적으로 90~95%이며, 두 도착 사건 자체가 독립일 때 90.25%이다. 이 예는 포함배제와 독립 곱셈에서 유도한 수치일 뿐 실측률이 아니다.

## 3. 현장 교통 시뮬레이션의 시나리오 관리자와 공통충격

### 3.1 FHWA SHRP2 L04: 현장에서 시험한 구조

[지침] FHWA SHRP2 L04는 외부 사건을 시나리오로 만드는 전처리기, 교통 모델, 궤적에서 신뢰도 지표를 구하는 후처리기로 업무를 나눈다. 외부 시나리오에는 수요, 날씨, 사고 등이 포함되고 교통 모델 내부에서 주행자 특성, 흐름 붕괴 등을 표현할 수 있다. 공식 개요: https://www.fhwa.dot.gov/goshrp2/Solutions/Reliability/L04/Reliability_in_Simulation_and_Planning_Models ; 도구 목록 https://ops.fhwa.dot.gov/shrp2/products.htm .

[사례] W. Kittelson, S. Quayle, B. Nevers, Y.C. Chiu, X. Zhou, E. Nava(2022), Incorporating Reliability Performance Measures in Operations and Planning Modeling Tools, FHWA-HOP-20-042, February 2022, FHWA Office of Operations. 공개 보고서: https://ops.fhwa.dot.gov/publications/fhwahop20042/fhwahop20042.pdf .

| 시험 항목 | 보고된 조건 및 결과 |
|---|---|
| 시험 장소/도구 | Portland(OR), Phoenix(AZ), Scenario Manager, DynusT DTA 및 NeXTA Vehicle Trajectory Processor |
| 연간 분포 비교 | Phoenix 4개 회랑, 약 6~15 mile; 2014 기준연도 관측 분포와 비교 |
| 시나리오 구성 | 평일 15~19시 4시간, 3계절×2개 데이터 군집×군집별 20개 시나리오; 달력 비중으로 가중 |
| 궤적 표본 축소 실험 | 5%, 10%, 20% 비교 후 이 사례에서 20% 표본 사용 |
| 중요한 실패 | 혼잡이 적은 회랑의 적합도가 가장 좋았음; 교정 부족인 상류 회랑의 용량 오류가 하류 시간 과소추정에도 영향을 줬다고 연구진 해석 |
| 적용 범위 | 장기 공사 기능은 당시 시험에서 미구현; 모든 외부 사건이나 모델 정확도를 일반 보증하지 않음 |

수치/범위는 위 보고서 초록, Scenario Manager 설명, pp.49–50 부근 본문에서 확인했다. 궤적 20% 표본으로 TAKT의 공동 지각 사건을 충분히 추정한다는 근거는 아니다. 회랑별 정확한 실측 상관계수, 군집별 공동 지각 기각 결과: not found.

[사례] FHWA(2022), Maryland DOT State Highway Administration SHRP2 Reliability Tools, FHWA-HOP-21-067. I-95의 MD 198–I-895 구간에서 L08 시나리오 분석을 수행했다. 기존의 신뢰도 가산 배율이 평균 상황과 신뢰도 사이의 단순 선형관계를 전제한다는 점을 지적한다. 출처: https://ops.fhwa.dot.gov/trafficanalysistools/pdfs/CaseStudy_FHWA-HOP-21-067_MD_20230309.pdf . 이것은 현장에서 시나리오 방식의 필요성을 제시한 사례이지 공장 운송의 특정 상관모수에 대한 증거가 아니다.

### 3.2 TAKT의 축약형: 날짜를 먼저 뽑고 회랑 충격을 공유

[제안] 차로 변경, 교통류 시뮬레이션을 TAKT에 모두 넣는 대신 다음 구조로 구분한다. 차량 수가 외부 도로 전체 교통을 실질적으로 바꾸지 않는다는 가정 아래 외생 교통 세계를 재생한다. 플릿이 도로 용량에 영향을 주거나 공장 게이트 대기가 공공도로까지 역류한다면 이 가정은 실패할 수 있다. 실제 각 공장 주변 영향 크기: not found.

| 모듈 | 책임 |
|---|---|
| Scenario Manager | 날짜/시간대, 날씨·교통 사건, 회랑별 동기화된 관측 또는 생성 상태, 시드·버전 |
| Dispatch / Router | 시각 t에 알려진 교통과 계획 행렬로 경로/출발 결정 |
| Transport executor | 실제 도로 세계에서 진입시각별 상태 읽기, 연속 경로 시간 계산 |
| Plant / dock | 도착 후 게이트·대기·서비스·자재 가용과 비용 장부 |
| Trajectory auditor | 차량 통과·실제/예상 ETA·약속·회랑 혼잡 지속·공동 지각 후처리 |

실무 구조의 근거는 FHWA L04(위 공식 개요와 2022 파일)이며 모듈명·경계는 TAKT 제안이다.

공통원인을 저장한 관측 테이블이 있으면 먼저 날짜/조건을 표본화한다. C를 관측 운용조건(예: 수요-날씨-사고 조합)으로, w_c를 학습 표본에서 그 조건이 나타난 날짜 비중으로 둔다.

$$
w_c=\frac{n_c}{\sum_{c'}n_{c'}},\quad
F_{e,h}(y)=\sum_c w_c F_{e,h,c}(y).
$$

h는 현지 시간대, n_c는 대상 모집단에 맞게 관측한 날짜 수(대표 요일 등이 달라지면 별도 층화/가중치 필요), y는 초. 혼잡일만 선별한 시험의 w_c를 달력 전체 발생률인 것처럼 사용하지 않는다.

두 링크 E,F의 시간이 C가 고정되어서는 독립이어도 날짜의 C를 함께 추출하면 전체 공분산에는 다음 항이 생긴다(전공분산 법칙).

$$
\operatorname{Cov}(T_E,T_F)=E_C[\operatorname{Cov}(T_E,T_F|C)]+\operatorname{Cov}_C(E[T_E|C],E[T_F|C]).
$$

두 번째 항은 공통 운용조건으로 인해 함께 움직이는 부분이다. 이 항이 0이라는 가정은 검증해야 한다. 교통 사건의 지속과 공간 구조가 중요한 이유를 보여주는 수학적 분해이며 실제 회랑의 수치는 아니다. FHWA 2019는 운용조건을 수요·날씨·사건 등과 시스템 성과로 군집화할 것을 안내한다. https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter2.htm .

### 3.3 단순한 실무 우선순위: 관측 블록 → 인자 모형 → 필요하면 교통류 도구

[제안 A: 관측 블록] 학습 날짜 d를 하나 뽑고 그 날짜의 모든 관련 도로 구간·시간 슬롯 벡터를 함께 읽는다. 관측 교통장의 실제 표본과 개별 차량의 궤적은 명확히 분리한다. 날짜 자체가 공유 인자다. 시간대별 주변분포는 경험적 재생에서 자동으로 관측 수준을 따른다. 표본이 얇은 회랑을 독립 일자에서 무작위로 채우면 동시성이 깨지므로 결측 마스크를 보존하고 교정 불가 부분을 표시한다.

[제안 B: 공통인자 샘플링] 실제 날짜의 상태를 분해·재조합할 필요가 있을 때 기존 총론의 공통인자 방식에 다음과 같이 실무형 단순화 옵션을 둔다. 같은 날짜/시간 슬롯 b에 모든 트럭이 참조할 공통 회랑 z를 정규 잠재척도로 구성한다.

$$
Z_{e,b}=\alpha_e G_{d}+\sum_{c\in C_e}\lambda_{ec}F_{c,b}+
\sqrt{1-\alpha_e^2-\sum_c\lambda_{ec}^2}\ \epsilon_{e,b},
$$
$$
F_{c,b}=\phi_c F_{c,b-1}+\sqrt{1-\phi_c^2}\eta_{c,b},\qquad
U_{e,b}=\Phi(Z_{e,b}),\quad T_e(t,\omega)=Q_e(U_{e,b(t)}|x(t)).
$$

G는 날짜 공통 인자, F는 회랑 공통 인자, ε는 링크 잔차, η는 혁신, Φ는 표준정규 CDF. 독립 표준정규 G, ε, η와 정상 초기 F, |φ|<1, α²+Σλ²≤1 가정에서 고정 슬롯의 Z는 표준정규이므로 역분포를 통해 Q 주변분포를 유지한다. α,λ,φ 무차원; T는 초. 같은 회랑의 링크 e,f에 대한 같은 슬롯 잠재 공분산은 α_eα_f+Σλ_ecλ_fc이다(공유 링크 잔차나 추가 인자가 없는 경우). 이는 제시한 모형에서 유도한 식이지 PTV/TomTom이 내부적으로 이 방식을 사용한다는 뜻이 아니다. 링크 자체의 시차 잔차가 남으면 별도 지속 항을 추가한다. 극단 동시성은 별도 검수한다. 일반 모델 상세: 기존 총론 §2.3, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X025/webgpt.md ; 시나리오 관리 구조: FHWA L04 https://www.fhwa.dot.gov/goshrp2/Solutions/Reliability/L04/Reliability_in_Simulation_and_Planning_Models .

실제 적재량과 지속시간은 동기화된 학습 관측이 없으면 not found. 업체의 PTI, 평균 및 표준편차만으로 λ 또는 φ를 결정할 수 없다. 동일한 주변분포 U를 유지하고 공통인자만 0으로 하는 대조군(I)도 둔다. 간이 모형을 검증하기에 가장 좋은 단위는 차량 호출 수가 아니라 물리 링크와 교통 슬롯이다. 키는 (board, date, slot, corridor/link, seed_namespace)로 고정하여 배차의 난수 소비순서와 분리한다.

[제안 C: 명시적 사건] 사고/공사/폐쇄처럼 평균 배율로 표현하기 어려운 사건은 영향을 받는 방향 링크·발생과 회복 시간·공개된 시각·차량 접근 조건을 사건 파일에서 지정한다. 관측 분위수가 이미 같은 사건을 포함하면 상태 C에 조건화하고 잔차와 사건 비용의 중복을 제거한다. 완전 폐쇄는 긴 숫자 통행시간이 아니라 경로 불능 상태로 처리한다. 실제 사고 빈도/회복시간의 판별 공개 수치: not found. 정보 모델 근거: DATEX II https://docs.datex2.eu/v3.4/general/index.html .

[제안 D: 교통류 연동] 외생 재생·공통인자 방식이 검수에 실패하고 우회/병목 전파가 중요할 때에만 차량·교통류 모의 도구를 검토한다. FHWA L04의 DynusT 사례는 가능성을 보이지만 미교정 용량의 한계도 나타냈다. 모델링 비용·TAKT 실행시간은 별도 실험이 필요하며 수치 not found. 교통 흐름 도구가 연구실에서 정교하다는 사실 자체가 운송 현장의 최적 선택을 의미하지 않는다.

### 3.4 연속 이동과 30초 틱: 계획 값과 실행 값

[제안] 출발시각 t0와 링크 경로 e1,…,em에 대해 다음을 순서대로 평가한다.

$$
t_k=t_{k-1}+T_{e_k}(t_{k-1},\omega),\quad
T_P=t_m-t_0.
$$

긴 구간을 속도장으로 표현하면, L[m], v[m/s]에 대하여 T=inf{s≥0:∫_t^{t+s}v(u,ω)du≥L}. 속도장이 시간에 따라 변화할 때 교통 상태가 끝나지 않았는데 새 독립 샘플로 지워지는 것을 막는다. 모든 구간을 출발시각의 한 번의 혼잡 배율로 평가하는 것과는 다르다.

5분=10틱, 15분=30틱이다. FHWA 데이터 및 TomTom의 시간 구분은 15분 집계와 같은 입력을 지원하지만 TAKT의 30초 시계가 30초마다 독립 도로 혼잡을 생성해야 한다는 규정은 아니다. 실수초에서 실제 통과시각을 누적하고 이벤트 틱에 매핑하는 방식을 제안한다. 데이터 슬롯이 15분이면 30틱을 같은 물리 상태로 처리하거나 지속성이 있는 보간을 사용하고, 보간과 구간 경계의 영향은 보류일에 확인한다. PTV의 출발시각별 프로파일과 FHWA의 15분 교정 근거: https://developer.myptv.com/en/documentation/matrix-routing-api/concepts/time-dependent-matrix ; https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm .

## 4. 현장에서 보고하는 수치: 실제 비율과 의존을 구분

### 4.1 법정 TTTR와 사업용 PTI는 분모가 다르다

[규정] 미국 23 CFR Part 490 Subpart F §§490.609, 611, 613. Interstate System 보고 구간 e의 시간 구분 h에 대하여 규정상 15분 평균 트럭 통행시간 Y의 분포를 사용한다.

$$
R_{e,h}=\frac{Q_{0.95}(Y_{e,h})}{Q_{0.50}(Y_{e,h})},\quad
TTTR_e=\max_h R_{e,h},\quad
TTTR_{Index}=\frac{\sum_e l_e TTTR_e}{\sum_e l_e}.
$$

| h | 현지 시각 |
|---|---|
| AM | 평일 06–10 |
| Midday | 평일 10–16 |
| PM | 평일 16–20 |
| Weekend | 토·일 06–20 |
| Overnight | 매일 20–06 |

Y는 초, l은 mile(일관된 거리 단위로 비율 자체는 무차원), R 및 TTTR은 무차원. 적용 기간, 구간별 최댓값·길이 반올림 등은 규정에 따라 계산한다. 트럭 자료 누락 때 all-vehicle 데이터 대체 규정도 있으므로 자체 추정 표본에서는 대체 플래그를 보존한다. 출처: https://www.ecfr.gov/current/title-23/chapter-I/subchapter-E/part-490/subpart-F ; 사용자 seed 1 https://www.fhwa.dot.gov/policyinformation/pubs/traffic-data-applications-highlights/traffic-data-for-performance-management.cfm .

[표준/지침] FHWA Freight Performance Measure Primer, FHWA-HOP-16-089, Chapter 4(사용자 seed 2)는 운송사/화주가 제공하는 이동시간 자료와 교통 데이터 공급자의 자료를 함께 이용하는 방법 및 시간 신뢰도 지표를 설명한다. https://ops.fhwa.dot.gov/Publications/fhwahop16089/chp4.htm . 이 primer의 표현보다 규정·해당 지표의 정확한 분모를 우선한다.

| 지표 | 계산 | 주의 |
|---|---|---|
| TTTR | Q95/Q50 | 최악 시간대/길이 가중의 규정 집계 추가 |
| FHWA bottleneck PTI | Q95/T_free | 자유류 기준, 해당 첨두 분석 |
| FHWA BI | (Q95−평균 T)/평균 T ×100% | 평균 대비 여유 |
| TomTom API PTI | Q95/mean(T_base set) | 지정한 비교 시간대 기준 |
| 실제 동시 지각률 | 같은 기회에서 약속 초과 차량 2대 이상 비율 | TTTR와는 별개 |

FHWA 병목 지표: https://ops.fhwa.dot.gov/freight/freight_analysis/mobility_trends/national_list_2018.pdf ; FHWA 일반 지표 https://ops.fhwa.dot.gov/publications/tt_reliability/ttr_report.htm ; TomTom https://docs.tomtom.com/traffic-stats/documentation/api/route-analysis . 마지막 행은 본 프로젝트의 시험 지표 제안이다.

### 4.2 Spartanburg 인근 보정 후보: 지역 전체 지수보다 실제 회랑

[실측/공공 보고] South Carolina Department of Transportation, Cambridge Systematics, CDM Smith, Quetica, South Carolina Statewide Freight Plan Update, 2022-12-15, FHWA 승인 2023-03-03. 2022년 계획의 기준 TTTR Index 1.31, 2년/4년 성과목표 모두 1.45. 기준은 관측 자료를 바탕으로 한 계획 수치이며 목표값은 미래 실측과 다르다. 출처: https://projects.scdot.org/Multimodal/pdf/SCDOT_Freight%20Plan%20Update_2022_Final_FHWA%20Approval_3.3.23%20%28Low%20Res%29.pdf .

[실측/공공 보고] FHWA Freight Mobility Trends, National List of Major Freight Highway Bottlenecks and Congested Corridors, 2018 NPMRDS. 같은 주의 실제 병목 사례 Greenville I-85, I-385–Aviation Pkwy의 표를 아래와 같이 인용한다.

| 항목 | 2018 관측/산정 |
|---|---:|
| 회랑 길이 | 5.6 mile |
| AADTT | 9,962 trucks/day |
| 연간 truck delay | 100,432 truck-hours |
| 지연/mile | 17,916 truck-hours/mile/year |
| PTI | 3.12 |
| BI | 112% |
| TTI | 1.43 |
| TRI | 1.78 |

출처 및 정의: https://ops.fhwa.dot.gov/freight/freight_analysis/mobility_trends/national_list_2018.pdf (Table 1, Greenville 행). 이 목록은 심한 병목을 선택한 표이며 전국/지역 평균을 대표하지 않는다. 대형 병목의 시간당 지연 산정은 가장 혼잡한 구간·방향에 대한 것일 수 있다. TRI는 규정 TTTR와 유사한 분위수 비율을 이용하지만 구간 분할의 차이로 값이 달라질 수 있다고 원문에서 설명한다. 주 전체 TTTR 1.31을 이 병목에 적용하면 안 된다.

[실측/산업 보고] American Transportation Research Institute(ATRI), Top Truck Bottlenecks – 2026, Greenville SC: I-85 at I-385, 2025 관측. 동일 명칭의 교차로를 대상으로 공개한 통계:

| 평균 속도 | 첨두 평균 속도 | 비첨두 평균 속도 | 비첨두/첨두 속도비 | 2024→2025 첨두 속도 변화 |
|---:|---:|---:|---:|---:|
| 47.3 mph | 36.1 mph | 53.1 mph | 1.47 | -8.0% |

출처: https://truckingresearch.org/wp-content/uploads/2026/02/2026-bn36.pdf ; 전체 보고 안내 https://truckingresearch.org/2026/02/top-100-truck-bottlenecks-2026/ . 속도 단위는 mph. 같은 거리 L를 각 평균속도로 주행한다고 가정했을 때 대표 통행시간의 비는 (L/36.1)/(L/53.1)=53.1/36.1≈1.47이다. 평균 속도의 역수는 개별 통행시간 평균의 역수와 일반적으로 같지 않으므로 계산 예시는 실제 Q95/Q50나 평균 통행시간비의 추정으로 사용하지 않는다.

**해석:** 2018 회랑 지수, 2022 주 전체 기준, 2025 교차로 평균속도는 조사 기간·도로 경계·산정 방식이 다르다. 도로 연결을 확인한 뒤 Spartanburg 판의 외부 sanity check 후보로만 사용한다. 실제 BMW 공급 경로가 해당 교차로를 통과하는지, 날짜별 트럭 속도 벡터, 상관계수 및 동시 배송 지각 실측: not found.

### 4.3 도로 등급과 시간대에 따른 외부 비교

| 자료 | 공개 수치 | 올바른 용도 |
|---|---|---|
| FHWA/FTA, 25th Conditions & Performance Report, Exhibit 4-13, 2018 NHS | 트럭 Q95/Q50≥1.50인 길이 비율: 평일 AM 38%, PM 40%, 야간 32% | 시간대별 분포 차이의 외부 근거. 전국 NHS 길이 분모이지 차량 수 비율이 아님. https://www.fhwa.dot.gov/policy/25cpr/pdf/CP25_Full_Report.pdf |
| FHWA Freight Mobility Trends 2019, §2 | 전국 PTI 1.61, TRI 1.19, BI 30%; 도시/농촌 및 freeway/arterial 차이 설명 | 주변분포 분리; 도로별 정확 수치 표는 기존 총론 및 이번 조사에서 not found. https://ops.fhwa.dot.gov/publications/fhwahop20073/ch2.htm |
| UK Department for Transport, Travel time measures, 2024 관측·2025-03-06 발행 | England SRN(고속도로 및 관리 A-road) 평균 55.9 mph, 지연 11.7 sec/vehicle/mile; local A-road 평균 23.0 mph, 지연 48.3 sec/vehicle/mile | 도로 계층별 평균 수준 차이. TTTR나 상관 자체가 아님. https://www.gov.uk/government/statistics/travel-time-measures-for-the-strategic-road-network-and-local-a-roads-january-to-december-2024 |
| Australian ATAP / ARRB, Road Reliability Measurement Research Report, 2022 정정본 | 퍼스 사례의 간선 링크 상관 약 0.4, freeway는 1에 더 가까운 양의 관계; 15분, 2018년 8–11월; AM/PM과 방향에 따른 차이 | 직접 의존성의 실무 지침 연구 예시. 전체 네트워크 대표 계수나 트럭 전용 계수 아님. https://www.atap.gov.au/sites/default/files/documents/november-2022-atap-road-reliability-measurment-research-report_arrb-correction.pdf |

FHWA 2018/2019와 ATAP 수치는 기존 총론 §4에서 이미 검증된 표/보고서의 교차 참조만 남겼다. 이번 추가 조사에서는 원문 PDF의 해당 표를 독립 재판독하지 않았으며 새 FHWA Greenville 행·SCDOT·ATRI·영국 자료를 실무 비교 근거로 추가했다. 미국과 영국의 서로 다른 지표를 합쳐 국가별 위험 순위를 만들지 않았다.

[한계] 새로 조사한 상용 벤더 공개 기능 문서, VDA/Odette, FHWA L04 사례에서 공장 대상 지역의 차종별·시간대별 **조건부 잔차** Pearson/Spearman 상관계수 및 시차별 수치 표는 not found. 기존 총론에 있는 ATAP의 링크 상관이나 연구논문의 속도 상관을 그대로 통행시간 공통인자 적재량으로 사용하지 않는다. 속도·통행시간, 날짜/시간대 제거 전·후, 서로 다른 차량 표본·집계 길이의 통계는 다르다.

### 4.4 TTTR로 공통충격 크기를 식별할 수 없는 이유

[제안/수학] 예를 들어 두 경로의 개별 주변분포가 동일하면 각 TTTR도 동일하다. 그러나 동일 U를 사용하면 두 경로 Q(U)가 완전히 함께 움직이고, 독립 U를 사용하면 주변분포와 TTTR를 유지하면서 동시 지연 확률이 달라진다.

$$
\Pr(T_1>Q_1(0.95),T_2>Q_2(0.95))=
\begin{cases}
0.05^2=0.0025,&\text{독립, 연속분포}\\
0.05,&\text{동일 분위수 충격, 연속분포}.
\end{cases}
$$

따라서 TTTR 1.31·1.78 또는 어떤 목표값을 입력해 상관계수까지 결정할 수 없다. 완전 공유는 설명용 극단 예이며 현장 보정값이 아니다. 이 수학적 예는 앞선 법정 TTTR의 정의와 FHWA L04에서 외부 시나리오를 따로 표현하는 필요성을 연결한다. 지연사건이 아니라 링크 충격을 독립화하더라도 연속 정차는 이전 도착의 영향을 받으므로 실제 공동 지각의 독립 대조군 값은 시뮬레이션에서 계산해야 한다.

## 5. 나라별 자료 계약 및 공개 접근성

### 5.1 공개 데이터와 상용 API를 구분한 조달 후보

[벤더] TomTom Traffic Stats 시장 지원 목록(2026-09-24로 표시된 공개 문서)에는 독일·체코가 2008년부터, 미국 2016년부터, 일본 2020년부터로 기재되어 있으며 대한민국은 그 목록에서 확인되지 않는다. 일부 국가의 지원은 선택 도시로 제한될 수 있다. 출처: https://docs.tomtom.com/traffic-stats/documentation/product-information/market-coverage .

| 판 | 첫 조사/수집 창구 | 국가별 이전 제한 |
|---|---|---|
| Leipzig/Regensburg | 독일 NAP 및 DATEX II 방식, TomTom DE(2008~), 실제 공급사/운송사 트랙앤트레이스. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32022R0670 ; https://docs.tomtom.com/traffic-stats/documentation/product-information/market-coverage | 도시별 트럭 표본·회랑 연속 자료 접근 확인 필요. 실제 공급 경로별 Q·상관: not found |
| Mladá Boleslav | 체코 NAP/DATEX II와 TomTom CZ(2008~), 운송사 이벤트. 같은 EU 규정 및 시장 지원 URL | 유럽 공통 포맷은 값의 동일성을 의미하지 않음. 현지 트럭 분포: not found |
| Mikawa | MLIT 도로 데이터 뷰어 및 TomTom JP(2020~), 현지 운행 데이터. https://view.xroad.mlit.go.jp/ ; TomTom 시장 URL | 해당 현지 링크·차종 표본, 장기 이력 반출 조건: not found |
| Asan | 국토교통부 교통소통정보, 한국도로공사 콘존 자료, 운송사 GPS. https://www.data.go.kr/data/15040463/openapi.do ; https://www.data.go.kr/data/1774/linkedData.do | TomTom Traffic Stats에서 KR 시장 기재 not found. 현지 일반 차량 관측과 트럭 관측을 구분; 공개 플릿 궤적 not found |
| Spartanburg | SCDOT/FHWA 집계, TomTom US(2016~), 운송사 GPS. https://ops.fhwa.dot.gov/perf_measurement/ucr/ ; https://docs.tomtom.com/traffic-stats/documentation/product-information/market-coverage | 주·도시 지수를 공장 경로값으로 이전 불가; 해당 플릿 원자료 not found |

MLIT·한국 포털 등은 기존 총론 §5.4의 확인된 공개 후보를 이어받았다. 이번 조사에서는 해당 포털의 실제 다운로드/지역 범위를 독립 확인하지 않았다. 실제 수집 계약에서는 다음을 확인한다(제안): 방향, 지도 버전과 매핑률, 차종 분류, 날짜/요일/휴일/시각대, 장기 공사·폐쇄 처리, 예측 vs 관측, 결측 대체, 재배포/상업 사용 가능 여부. 같은 15분/도로 종류를 사용해도 관측 표본이 다를 수 있어 원자료 없이 계수 이식을 승인하지 않는다.

### 5.2 공개 FHWA 증거로 할 수 있는 것

| 자료 | 접근성 | 제공/적합한 작업 |
|---|---|---|
| FHWA UCR | 분기별 공개 보고서 목록. https://ops.fhwa.dot.gov/perf_measurement/ucr/ | NPMRDS 기반 도시/전국 혼잡·신뢰도 요약. 회랑별 실제 궤적 자료가 아님 |
| FHWA FMT National List 2018 | 공개 PDF 표. https://ops.fhwa.dot.gov/freight/freight_analysis/mobility_trends/national_list_2018.pdf | 병목 후보의 길이·지연·지표 비교 |
| FHWA NPMRDS | 관측 구간 자료; 접근 계정/사용조건 별도. https://ritis.org/access ; https://ops.fhwa.dot.gov/publications/fhwahop20028/index.htm | 동기화된 구간 평균 교통장과 차종별 집계. 개별 차량 궤적 아님 |
| FHWA L04 2022 파일 | 공개 기술보고서. https://ops.fhwa.dot.gov/publications/fhwahop20042/fhwahop20042.pdf | 교통 시나리오 및 관측 분포 대조 사례. 실제 TAKT 지역 입력 데이터 아님 |

일반 사용자가 NPMRDS의 전 지역·전 기간 개별 트럭 자료를 자유롭게 내려받을 수 있다는 주장: not found. 사용 권한과 기록의 의미를 먼저 확인한다. 도로 구간 평균만 있으면 '관측 교통장에 의한 재생 proxy'라 표시하고, 실제 개별 트럭의 실현 ETA와 구분한다.

### 5.3 공개/접근 가능 행렬은 정답 궤적이 아니다

| 서비스/자료 | 계획 또는 실현 성격 | 접근상의 제한과 근거 |
|---|---|---|
| OSRM Table API v5.24 | OD duration/distance, 지도 프로파일 기반 계획행렬 | 오픈소스 API 문서; 기본 프로파일의 대형차 적합성·실시간 교통 보장 없음. https://project-osrm.org/docs/v5.24.0/api/ |
| openrouteservice Matrix | 프로파일 기반 계획행렬 | 공식 호스팅 문서 검색에서 origin×destination 3,500개(일반), 동적 옵션 25개 제한 확인. 페이지 직접 열람 실패; 실제 서비스 이용 제한 재확인 필요. https://giscience.github.io/openrouteservice/hosted-api-restrictions |
| PTV Time-dependent Matrix | 평균/특정시각/기간별 예상시간 | 상용 API, 공개 문서. 계약/API 테스트 미수행. https://developer.myptv.com/en/documentation/matrix-routing-api/concepts/time-dependent-matrix |
| Amazon Last Mile | 실제 수행 순서와 역사적 평균 OD 통행시간을 별도로 보유 | 공개 연구 데이터 CC BY-NC 4.0, 2018년 미국 5개 대도시권 9,184개 노선. https://registry.opendata.aws/amazon-last-mile-challenges/ |
| TomTom historical Traffic Stats | 역사적 route/segment 통계, full traversal 옵션 | 가입/시험 상품, 실현 차량 원시 궤적의 공개 제공은 확인되지 않음. https://docs.tomtom.com/traffic-stats/documentation/api/route-analysis |

Amazon seed 3의 원문 AWS 페이지를 다시 열어 데이터 규모 및 라이선스를 확인했다. 상세 데이터 스키마와 저자 논문은 기존 총론의 분석을 참조한다: D. Merchán, J. Arora, J. Pachon, K. Konduri, M. Winkenbach, S. Parks, J. Noszek(2022 online, Transportation Science), https://doi.org/10.1287/trsc.2022.1173 ; https://github.com/MIT-CAVE/rc-cli/blob/main/templates/data_structures.md . 평균 행렬과 실제 방문 순서로 얻은 재구성 ETA는 개별 운행의 실현 타임스탬프가 아니다. 개별 링크의 동시충격·공장 OTIF 정답은 not found. 상업적 이용 및 재배포 전 라이선스를 확인한다.

추가로 원시 GPS가 필요한 경우 운송사 TMS/텔레매틱스와 Odette 상태 기록을 결합하는 것을 최우선으로 권고한다. 공개 자료만으로 실현 궤적의 형식 시험이 필요하면 기존 총론의 NGSIM(영상 기반 국소 궤적)도 후보이다. https://catalog.data.gov/dataset/next-generation-simulation-ngsim-vehicle-trajectories-and-supporting-data . 전 기간의 대형차 조달 노선 정답은 아니며 본 연구에서 다운로드·경로 계산을 실행하지 않았다.

### 5.4 벤더 구매요청서/현장 계측 요청서 초안

[제안] 소프트웨어 구독을 바로 구매하기보다 다음 산출물을 동일 지도·동일 기간으로 요청하는 것이 이 연구의 실무 결론이다.

| 요구 | 수용 조건 | 불수용 예 |
|---|---|---|
| 도로/시간대/차종별 주변 통계 | Q50/Q95, 평균, 표본 수 또는 명시적 정규화 지표, 품질, 결측 정의 | Q95를 'pessimistic'이라고만 표시 |
| 전 경로 검수 표본 | 실제 전 구간 통과 기준과 분석 기간, 커버리지 | 구간 평균 합을 개별 실제 차량의 경로 분포라고 표시 |
| 공통충격 학습 자료 | 같은 날짜·슬롯에 동기화된 여러 회랑/링크 관측; 시간 기준 | 날짜를 제거한 시간대별 평균 행렬만 제공 |
| 독립 보류 자료 | 학습과 겹치지 않는 날짜 블록, 사고·공사·날씨 및 출발 시간의 실제 기록 | 전체 이력에 적합한 뒤 일부 행만 섞어서 시험 |
| 배송 지각 검수 | 실제 약속, gate/receiving 시간, 취소·미도착 여부, 익명 운행 연결키 | 수정된 ETA를 약속으로 사용 |
| 사용 권한/출처 | 학습·재생·저장·배포 허용 범위, 데이터 버전 | 상용 게임에서 재사용 권한 미확인 |

실무 요구의 배경은 DATEX II 측정 메타데이터, TomTom full traversal와 품질 문서, Odette 운송 상태 보고, FHWA 대표일 방법이다. https://docs.datex2.eu/v3.4/general/index.html ; https://docs.tomtom.com/traffic-stats/documentation/product-information/faq ; https://www.odette.org/news/story/publication-of-iftsta-message ; https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm . 위 표는 TAKT의 구매검수 요건 제안이며 외부 표준의 의무 조항이 아니다.

## 6. 보류 혼잡일 재생: FHWA 실제 교정 지침을 TAKT 판정으로 옮기기

### 6.1 대표일·변동성 띠·병목 동역학

[지침] FHWA, Traffic Analysis Toolbox Volume III, Guidelines for Applying Traffic Microsimulation Modeling Software, 2019 update, FHWA-HOP-18-036, April 2019, Chapters 2 and 5. https://ops.fhwa.dot.gov/publications/fhwahop18036/index.htm ; https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter2.htm ; https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm .

이 지침은 동시간대에 수집한 자료로 운용조건을 군집화하고, 실제 대표일을 선택하여 교정하도록 한다. 모든 날짜를 평균해 만든 가상 대표일은 병목 발현/회복을 흐릴 수 있다. 교정에는 통행시간/속도와 병목 성과라는 서로 다른 계측량을 사용한다. 소프트웨어 기본값만 설정한 것은 교정으로 보지 않는다. 원문은 관측 시간대별 15분 프로파일과 병목 혼잡 시점에 주목한다.

[지침의 수학적 요약] 같은 조건의 n일과 K개 시간대에서 관측 성과 c_i(k), 대표일 r의 값 c_r(k), 조건별 표준편차 s_k, 모의 대표일 결과 \tilde c_r(k)를 둔다. 예: c의 단위는 초, 혹은 속도 km/h(한 계산에서는 통일).

$$
B_{1}(k)=[c_r(k)-s_k,\ c_r(k)+s_k],
$$
$$
B_{2}(k)=[c_r(k)-1.96s_k,\ c_r(k)+1.96s_k],
$$
$$
\theta_{BDAE}=\frac{1}{n-1}\sum_{i\ne r}\frac{1}{K}\sum_{k=1}^K|c_i(k)-c_r(k)|.
$$

n>1 및 비교 시간 구간의 유효 자료가 필요하다. FHWA가 제시하는 네 가지 교정 기준은 다음과 같다.

| 기준 | 2019 FHWA 지침 수치 | 의미 |
|---|---|---|
| I | 모의 결과 95%가 약 2σ 띠 내부; 20개 미만 구간은 이탈 1개 허용 | 시간별 큰 이탈 통제 |
| II | 2/3 및 핵심 2개 구간 모두 1σ 띠 내부 | 최대 혼잡 또는 병목의 시작·해소 시간 재현 |
| III | MAE_sim ≤ θ_BDAE | 다른 관측일과 대표일의 자연스러운 차이보다 모의 오차가 과도하지 않음 |
| IV | |ME_sim| ≤ θ_BDAE/3 | 체계적 과대/과소 추정 통제 |

$$
MAE_{sim}=\frac1K\sum_k|\tilde c_r(k)-c_r(k)|,\qquad
ME_{sim}=\frac1K\sum_k(\tilde c_r(k)-c_r(k)).
$$

수식과 수치 출처: FHWA 2019 Chapter 5, Criteria I–IV, eqs.8–14, https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm . 원문의 예제 Alligator City는 12일 중 대표일 하나를 택하고 BDAE threshold 1.84분, 모의 오차 1.1분을 제시한다. 가상의 교육 예제이며 실제 밀크런의 합격 기준 숫자는 아니다. 띠는 시간별 관측 변동을 위한 교정 기준이지 분포에 무관하게 정확한 95% 확률구간이나 동시 납품 보증이 아니다.

[제안] TAKT에서도 링크 평균과 경로 Q50/Q95뿐 아니라 혼잡 시작·해소 및 지속시간을 보고하되, FHWA의 네 기준은 도로 모형의 교정 후보로만 쓴다. 교통류 용량을 내생 계산하지 않는 축약 모델은 실제 교통량 throughput 지표를 맞춘다고 주장할 수 없다. 대신 관측 병목 속도/시간/지속을 대조하고 동시 납품 위험을 별도 검사한다.

### 6.2 학습/교정/최종 보류의 재생 절차

[제안] FHWA 대표일 방식의 교정과 최종 예측 검증을 분리한다. 대표일을 적합에 사용한 뒤 그 대표일을 최종 보류라고 부르지 않는다.

1. 대상 도로망·차종·회랑·날짜를 먼저 정하고 입력 버전을 고정한다. 출발약속·시간대·휴일·교통 사건을 같은 날짜의 관측으로 연결한다.
2. 학습 기간에서 반복 운용조건과 비반복 사건을 정의하고 Q와 공통인자를 추정한다. 교정 기간에서 시간 슬롯, 변수, 인자 수를 선택한다. 교정에는 §6.1의 시간별 오류와 회랑 신뢰도를 이용한다.
3. 최종 보류 날짜는 학습·교정 모두에서 제거한다. 특히 사건·날씨가 여러 날짜에 지속되면 연속 블록을 나누어 누출을 막는다. 평상일 대표층과 혼잡 스트레스층을 구분하고 발생률 가중치를 명시한다.
4. 보류일에 같은 물리 교통장에서 모든 차량이 통행하도록 replay한다. 실제 운행/약속/도착 관측이 있으면 그것을 최우선 정답으로 사용한다. 자료가 구간 평균뿐이면 replay 결과는 proxy로 라벨링한다. 다른 정책의 경로가 관측되지 않았으면 검수 커버리지에서 제외/미지원으로 표시한다.
5. 8.6일 판은 가능하면 연속 날짜 자료를 사용하고, 독립 날짜를 이어붙였으면 실제 연속 운행이 아니라 합성 스트레스라고 표시한다. 정책은 당시 공개된 정보만 읽는다. 실제 미래 교통장은 실행기만 알고 있다.
6. 교통모형을 고정된 배차로 먼저 검수한 뒤 기존 dispatch와 후보 dispatch를 동일 외생 시나리오에서 비교한다. 실제 정책 변경이 도로 혼잡에 영향을 준다면 외생 가정을 재검토한다.

FHWA 방법의 근거: https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter2.htm ; https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm ; https://ops.fhwa.dot.gov/publications/fhwahop20042/fhwahop20042.pdf . 별도 최종 보류, 동일 주변분포 대조군, 정책 교차시험 등은 본 프로젝트의 검수 강화 제안이다.

### 6.3 기각 대상: 같은 주변분포에서 공동 지각만 비교

| 팔 | 입력 | 용도 |
|---|---|---|
| D | 기존 평균/결정론 통행시간 | 호환성과 효과 크기 진단 |
| I | 조건부 Q는 유지, 링크·교통 슬롯 간 외생 충격 독립 | 독립 가정 검수 대조 |
| F | I와 동일 Q, 시공간 공통인자 또는 학습일 벡터 표본 | 후보 |
| R | 최종 보류 날짜의 실제 관측 교통장/차량 로그 | 비교 기준; 실측 또는 proxy 구분 |

[제안] 같은 물리 링크·슬롯을 여러 트럭이 읽을 때는 두 팔 I/F 모두 해당 상태를 공유하도록 정의하고, I에서 다른 링크·슬롯의 혁신을 독립화한다. 현재 엔진이 이동 이벤트마다 새 값을 추출한다면 그 동작을 별도의 I_visit로 표시한다. 그렇지 않으면 비교에서 같은 링크의 공유 상태 효과와 회랑 효과가 동시에 달라져 원인을 분리하기 어렵다. 같은 Q의 경험표본을 조건별로 링크/시간 블록 단위 독립 재배열하는 시험도 가능하다. 단, 재배열 후 동일 주변분포 및 시간 조건을 검증하고 연속 경로의 시간 재귀는 유지한다. 독립 추출은 납품 지각 사건 자체의 독립을 뜻하지 않는다.

### 6.4 운영 허용오차는 도로 지침으로 대체하지 말 것

[제안] 보류 날짜 d, 사전 고정된 배송 기회 g(동일 조립공장·교대·필수 부품 조합의 2대 혹은 복수 차량)를 정한다. 약속 N_{dgj}, 도착 A_{dgj}, 해당 기회에서 중복 없는 배송 j를 정의한다.

$$
L_{dgj}=\mathbf1(A_{dgj}>N_{dgj}),\quad
J_{dg}=\mathbf1\left(\sum_{j\in g}L_{dgj}\ge m_g\right).
$$

두 차량 모두 지각은 m_g=2, |g|=2의 특수 경우. 시각은 동일 초 또는 틱. 관측 기간 안의 약속을 지키지 못한 운행은 미도착이라고 해서 자동으로 표본에서 제거하지 않는다. 센서 누락과 진짜 미도착은 별개로 식별한다. 관측 끝 이후 약속은 별도 미평가.

$$
\hat p_R=\frac{\sum_{d,g}w_{dg}J^R_{dg}}{\sum_{d,g}w_{dg}},\quad
\hat p_M=\frac{\sum_{d,g}w_{dg}S^{-1}\sum_{s=1}^{S}J^M_{dg,s}}{\sum_{d,g}w_{dg}},\quad
\Delta_M=\hat p_R-\hat p_M.
$$

w는 사전 고정한 기회별 가중(예: 모두 1이면 기회 수, 또는 일 균등), S는 모델 M의 해당 조건 모의 반복 수, Δ는 확률 차(0.01=1%p라는 단위 예시). M=I,F. 관측 R이 교통장 재생 proxy라면 관측 배송에 대한 검증이 아닌 proxy 비교라고 표시한다.

| 사전등록 항목 | 결정해야 할 값 |
|---|---|
| primary event | 대상 회랑, 공장, 부품 조합, 약속 기준, m_g |
| 독립 기각 오차 | 절대 허용오차 δ_abs, 필요하면 상대 허용오차 δ_rel |
| 확률 신뢰구간 | 단측 신뢰수준, 재표본화 블록 크기 및 Monte Carlo 오차 처리 |
| 검증 모집단 | 보류 날짜/연속 기간, 혼잡일 정의, 정상/혼잡층의 가중 |
| 누락/희귀 사건 | 미관측과 미도착, 유효 기회 수 및 최소 독립 날짜, 0 사건의 처리 |
| 후보 승인 | 과소추정 상한뿐 아니라 필요 시 과대추정 한계, 주변분포와 운영지표의 검수 계약 |

독립모형의 귀무가설 H0:p_R−p_I≤δ_abs, 대립 H1:p_R−p_I>δ_abs. 날짜 또는 연속 기간 단위의 짝을 함께 보존하여 산출한 단측 하한 LCB(Δ_I)>δ_abs이면 I 기각. 후보 F는 UCB(Δ_F)≤δ_abs를 충족해야 과소추정 허용 계약 통과이다. 두 방향을 모두 제한하려면 별도 등가/양측 오차 계약이 필요하다. 신뢰구간이 넓어 판정이 불가능하면 통과가 아니라 보류. 상대오차는 p_R>0인 경우에만 정의하고 희귀 사건 수가 부족하면 보류한다.

고정 δ 또는 보류 날짜 수를 외부 도로 가이드에서 그대로 가져올 근거는 not found. FHWA 2019의 95% 띠와 2/3 기준은 시간별 교통 성과의 교정 기준으로, 공동 납품 확률 5% 오차 허용을 뜻하지 않는다. 위 기각식은 기존 총론 §6의 검정 방법을 현장 구매검수 계약에 연결한 제안(통계 배경 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X025/webgpt.md ), 실무 교정의 차별 근거 https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm . 공장별 허용오차는 사전에 소유자의 승인을 받아야 하며 본 문서에서 임의로 확정하지 않았다.

## 7. 물류 장부와 현장 예외처리: 교통 검수 통과가 정책 채택은 아니다

[제안] 기존 비용과 정시율을 바꾸지 않은 교통 검수에서 동일 회랑에 늦는 트럭 수, 시간대별 동시 지각, 게이트 도착 집중도, 재고 부족으로 정지한 구간을 계측한다. 이 연결은 TAKT의 조립 구조에 관한 가설이며 특정 정책의 효과가 양/음인지 아직 측정되지 않았다.

프로젝트가 제공한 장부에서 H는 종료 틱, d_o는 작지의 납기, C_o는 완결 틱(미완결은 ∞), q_o는 수량, r_o는 단위 수량·틱당 지각 단가이다.

$$
C_{late}^{close}=\sum_{o:C_o\le H}r_o q_o(C_o-d_o)_+,\qquad
C_{late}^{accrued}=\sum_{o:d_o\le H}r_o q_o(\min(C_o,H)-d_o)_+.
$$

두 번째는 종료까지 이미 누적된 지각 진단치이지 미래 완결 비용의 추정이 아니다. 기존 장부는 첫 번째 정의이며, 미완결이 더 많은 정책에서 지각 장부가 유리하게 나타날 수 있는 의심 결함이 있다(사용자 제공 맥락 및 프로젝트 브리프; 외부 URL not found). 이번 교통 변경에서 장부를 몰래 교체하지 않고 두 지표를 진단으로 같이 표시하는 것을 제안한다.

도로 공동 지각률, 수령 완료 정시율, 사용자 정의 작지 OTIF(런 내부 납기 중 정시 완결률)는 서로 다른 KPI다. 도로 장부 검증은 독립 모델의 채택 여부를 판단하고 생산 장부는 정책 효과를 판단한다. FHWA TTTR를 작지 OTIF로 대체하지 않는다. 사업상 예외 관리의 근거는 BMW 공급망 사례 https://www.eurolog.com/en/use-cases/real-time-control-in-supply-chain-at-bmw-group/ 와 FHWA Freight Primer https://ops.fhwa.dot.gov/Publications/fhwahop16089/chp4.htm .

동일 시드라도 각 차량이 다른 시간에 출발하면 읽는 교통 상태가 달라질 수 있다. 이는 정책 효과의 일부다. 고정된 외생 world, 수요·고장·도크 스트림 분리, 사전등록된 비교와 기존 정책 판정 계약을 함께 유지한다. 이번 작업은 기존 코드 수정, 실제 짝 실험 실행 또는 비용 효과 계산을 수행하지 않았다.

## 8. 실무와 학술 방법 사이의 간극

| 쟁점 | 현장 공개 자료에서 확인한 수준 | TAKT가 추가해야 하는 것 |
|---|---|---|
| 시간 의존 | PTV 프로파일, Google 교통 옵션 같은 예측 인터페이스 | 실제 정보 수신시각과 실현 상태를 별도 유지 |
| 분포 | TomTom 구간/경로 과거 분위수와 전체 통과 옵션 | 조건부 데이터 정렬과 보류일 커버리지 검수 |
| 공동충격 | FHWA 시나리오 관리자와 실제 교통 모델의 외생 사건 조합 | 저차원 인자 또는 동기화된 날짜 블록의 동일 시드 재생 |
| 지표 | TTTR 등 공공 성과관리 지표 | 같은 회랑의 두 트럭 및 부품 묶음 공동 지각 확률 |
| 교정 | FHWA의 대표일, 변동성 띠, 병목 기준 | 완전히 분리된 최종 보류일 및 사전 허용오차 |
| 차량 궤적/물류 이벤트 | Odette·VDA 상태 교환과 벤더의 ETA/예외 업무 | 약속 시각과 실제 도착·수령·자재 가용의 연결 및 provenance |
| 정교한 의존 모형 | 벤더의 내부 추정법·실제 공장별 공통인자 계수 공개 not found | 모델별 tail 검증·지역별 계수 교정, 필요 시 교통류 연동 |

근거: https://developer.myptv.com/en/documentation/matrix-routing-api/concepts/time-dependent-matrix ; https://developers.google.com/maps/documentation/routes/traffic-model ; https://docs.tomtom.com/traffic-stats/documentation/api/route-analysis ; https://ops.fhwa.dot.gov/shrp2/products.htm ; https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm ; https://www.odette.org/news/story/publication-of-iftsta-message . 산업계 전반이 특정 알고리즘을 쓰지 않는다는 주장도 확인되지 않았다. 공개된 인터페이스가 내부 알고리즘을 공개하지 않는다는 사실과 알고리즘이 실제로 없는 것은 구분한다.

## 9. 수행 순서와 완료 조건

| 순서 | 산출물/담당 업무 | 완료 조건 |
|---|---|---|
| P0 | 지도-경로-회랑 위치 매핑 및 출처 파일; 실제/계획 시간 구분 | 방향, 길이, 차종, UTC/local, 지도 버전, 결측·라이선스 기록 |
| P1 | 기존 독립 모드 보존, 시간대 계획행렬 및 동기화 관측 재생 | 교통 단위 테스트, 도로와 도크 시간 분리 |
| P2 | 출발 조건부 Q, 날짜·회랑 공통 world 생성 | 주변분포 동일, 경로 검수 가능, 동일 시드 재현 |
| P3 | 학습/교정일 기준 교통 시계열 및 병목 회복 검수 | 교정 실패 원인과 지원 범위 기록 |
| P4 | 최종 보류 정상/혼잡일의 공동 지각 사전 계약 | I 기각 또는 보류, 후보 F 별도 승인 또는 실패 |
| P5 | 판별 현지 데이터 교정, 배차 정책 짝 실험 | OTIF와 정지/지각 비용, 미결 작지, 법규 및 각 판의 판정 계약을 별개 검수 |

단위 테스트 추가 제안: 날짜·시간대가 같은 동일 링크/회랑 상태를 서로 다른 운행이 읽는지, 도로 지도 버전이 달라질 때 잘못된 매핑을 거부하는지, 폐쇄 및 복구 이벤트의 수신시각이 의사결정에 맞게 적용되는지, 계획 ETA 갱신에도 원래 약속 기준 지각이 유지되는지, 학습과 보류 날짜의 중복을 검사하는지, 30초 이벤트 양자화가 경로 시간에 누적 편향을 만드는지, 실제/평균/예측을 잘못 섞는 API 호출을 거부하는지. 근거: FHWA 모델 교정과 대표일, PTV 트래픽 모드, DATEX II/GS1/Odette 자료 의미(위 §1, §2, §6). 완료 기준은 TAKT 설계 제안이다.

## 10. 근거의 한계와 not found

| 조사 항목 | 판정 |
|---|---|
| EU/US 관련 교통 데이터 교환·성과지표 규정 | 공개 원문 확인. FHWA 지침 및 업계 권고와 법적 규정 구분 |
| 시간 의존 계획행렬·과거 분위수·full traversal 제공 | 벤더 문서 확인. 실제 API 호출/구매/계약 검증은 미수행 |
| BMW 실무 ETA·예외 통지 | 공급업체 사례 문서 확인. 독립 성능수치 not found |
| SCDOT·FHWA 병목·ATRI 관측의 실제 수치 | 원문 텍스트/표 확인. 동일 시기·공간·분모 아님 |
| 공장별 현지 트럭 Q50, Q95, TTTR, 회랑 상관계수, 교통 지속시간, tail dependence | not found |
| VDA 4945 v3.2의 필수 필드 전체, Odette 표준 전문, ISO 17572 유료 전문 | not found/미열람. 공개 초록·발행기관 설명으로만 범위를 확인 |
| 벤더별 공동인자 추정법, 학습표본 크기, 검증된 p별 보장, 실제 판매 단가 | not found |
| FHWA NPMRDS 전체 일반 익명 접근, 타국의 연속 8.6일 플릿·회랑 원자료 | not found |
| 실제 공장 물류의 paired 공동 지각률, 시뮬레이터 기각 여부, 허용오차 수치, 필요 날짜 수 | not found. 사전등록 검수 계약과 실제 실험 필요 |
| 독립모형이 TAKT 비용을 얼마나 왜곡하는가 | not found. 교통 입력 교정과 비용 장부 진단 및 정책 비교가 선행 |

열람 범위와 장애: GitHub 기존 총론을 읽었고, seed 세 페이지를 다시 열었다. FHWA 2019 HTML, SHRP2 L04 공식 페이지와 FHWA-HOP-20-042 PDF 본문, Maryland 사례, SCDOT 계획 PDF, FHWA 2018 병목 PDF 표, ATRI Greenville PDF, DfT 공공 통계, eCFR, EUR-Lex, ISO 공개 초록, Odette 및 EUROLOG, PTV와 TomTom·Google 벤더 문서를 확인했다. PDF 화면 캡처는 FHWA L04, Maryland, SCDOT, ATRI, FHWA 병목 파일에서 요청했으나 캐시 오류로 실패했다. PDF 수치는 추출된 명시적 표/본문에 한정했으며 그래프 눈금에서 추정하지 않았다. FHWA 2018 전국 시간대 자료·ATAP 표본 등 총론 재사용 항목은 재열람하지 않은 교차 참조라고 표시했다. VDA 공식 검색 결과와 openrouteservice 제한 페이지는 직접 open 오류로 검색 색인 설명까지만 확인했다. 현지 플릿 기록·구매 데이터·지도는 다운로드하거나 실행 분석하지 않았다. 결과는 설계 검토이며 채택/검증 완료 판정이 아니다.

## 11. 주요 추가 근거 목록 (총론과 겹치지 않는 실무 중심)

| 기관/저자·연도·발행물 | URL |
|---|---|
| FHWA (2019), Traffic Analysis Toolbox III, FHWA-HOP-18-036, Ch.2,5 | https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter2.htm ; https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm |
| FHWA, SHRP2 L04, Reliability in Simulation and Planning Models | https://www.fhwa.dot.gov/goshrp2/Solutions/Reliability/L04/Reliability_in_Simulation_and_Planning_Models |
| W. Kittelson, S. Quayle, B. Nevers, Y.C. Chiu, X. Zhou, E. Nava (2022), FHWA-HOP-20-042 | https://ops.fhwa.dot.gov/publications/fhwahop20042/fhwahop20042.pdf |
| FHWA (2022), Maryland SHRP2 Case Study, FHWA-HOP-21-067 | https://ops.fhwa.dot.gov/trafficanalysistools/pdfs/CaseStudy_FHWA-HOP-21-067_MD_20230309.pdf |
| SCDOT / Cambridge Systematics et al. (2022), Statewide Freight Plan Update | https://projects.scdot.org/Multimodal/pdf/SCDOT_Freight%20Plan%20Update_2022_Final_FHWA%20Approval_3.3.23%20%28Low%20Res%29.pdf |
| FHWA, FMT National List, 2018 NPMRDS | https://ops.fhwa.dot.gov/freight/freight_analysis/mobility_trends/national_list_2018.pdf |
| ATRI (2026), Top Truck Bottlenecks, Greenville, 2025 data | https://truckingresearch.org/wp-content/uploads/2026/02/2026-bn36.pdf |
| Department for Transport (2025), England travel time measures, 2024 | https://www.gov.uk/government/statistics/travel-time-measures-for-the-strategic-road-network-and-local-a-roads-january-to-december-2024 |
| ISO 17572-1:2022, ed.3, public abstract | https://www.iso.org/standard/81955.html |
| European Commission (2022), Delegated Regulation (EU) 2022/670 | https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32022R0670 |
| DATEX II v3.4, General guideline | https://docs.datex2.eu/v3.4/general/index.html |
| GS1 EPCIS, ObjectEvent vocabulary | https://ref.gs1.org/epcis/ObjectEvent |
| Odette (2021), OM41 Transport Status Report | https://www.odette.org/news/story/publication-of-iftsta-message |
| Odette (2021), OA02 v1.0 Transport Track & Trace API | https://www.odette.org/resources/inbound-transport-track-trace-api |
| VDA (2026-10), 4945 v3.2 (공식 검색 설명만 확인) | https://www.vda.de/en/news/publications/publication/vda-4945---transport-status-report-with-edi-v-3.2-2026-10 |
| EUROLOG, BMW Connected Supply Chain case, 연도 not found | https://www.eurolog.com/en/use-cases/real-time-control-in-supply-chain-at-bmw-group/ |
| PTV Logistics, Matrix Routing / Traffic Modes | https://developer.myptv.com/en/documentation/matrix-routing-api/concepts/time-dependent-matrix ; https://developer.myptv.com/en/traffic-modes-matrix |
| Google, Routes API traffic model, 공개 문서 | https://developers.google.com/maps/documentation/routes/traffic-model |
| TomTom, Traffic Stats API, FAQ, coverage | https://docs.tomtom.com/traffic-stats/documentation/api/route-analysis ; https://docs.tomtom.com/traffic-stats/documentation/product-information/faq ; https://docs.tomtom.com/traffic-stats/documentation/product-information/market-coverage |

## 12. 최종 권고 — 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL

| TAKT에서 바꿀 것 | 지원하는 실무 원문 URL |
|---|---|
| 계획 행렬/실현 통행시간/수신시각/약속·수령 이벤트를 분리; 지도 위치 참조와 정보 시점을 고정 | https://developer.myptv.com/en/documentation/matrix-routing-api/concepts/time-dependent-matrix ; https://docs.datex2.eu/v3.4/general/index.html ; https://www.odette.org/news/story/publication-of-iftsta-message ; https://ref.gs1.org/epcis/ObjectEvent |
| 개별 링크 분위수에 추가해 실제 전 구간 통과의 경로 분포를 별도 구매·교정; 벤더 비관값을 Q95로 간주 금지 | https://docs.tomtom.com/traffic-stats/documentation/api/route-analysis ; https://docs.tomtom.com/traffic-stats/documentation/product-information/faq ; https://developers.google.com/maps/documentation/routes/traffic-model |
| 차량별 난수 대신 날짜/회랑 시나리오 관리; 동일 외생 world를 정책끼리 공유 | https://www.fhwa.dot.gov/goshrp2/Solutions/Reliability/L04/Reliability_in_Simulation_and_Planning_Models ; https://ops.fhwa.dot.gov/publications/fhwahop20042/fhwahop20042.pdf |
| TTTR의 규정 집계와 벤더 PTI를 분리, 국가/도로별로 재교정. Greenville 병목을 Spartanburg 외부 비교 후보로만 사용 | https://www.ecfr.gov/current/title-23/chapter-I/subchapter-E/part-490/subpart-F ; https://ops.fhwa.dot.gov/freight/freight_analysis/mobility_trends/national_list_2018.pdf ; https://truckingresearch.org/wp-content/uploads/2026/02/2026-bn36.pdf ; https://docs.tomtom.com/traffic-stats/documentation/product-information/market-coverage |
| 공개 평균행렬은 계획·형식 시험에만 사용; 동기화 교통장과 실제 운송 로그를 별도 확보 | https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://ritis.org/access ; https://www.odette.org/resources/inbound-transport-track-trace-api |
| 실제 혼잡일·병목 발현/회복 교정 후 완전히 별개 보류일에서 공동 지각 허용오차 초과 시 독립 기각(δ 및 검정식은 TAKT 제안) | https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter2.htm ; https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm ; https://ops.fhwa.dot.gov/publications/fhwahop20042/fhwahop20042.pdf |
