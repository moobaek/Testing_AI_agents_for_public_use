---
id: X026-webgpt-practice
question_id: X026
domain: logistics
source: webgpt-practice
title: 도로 폐쇄와 복구의 정보 지연
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #2 — 도로가 실제로 막힌 시각과 배차자가 그 사실을 아는 시각을 구분해야 복구 전략을 공정하게 비교할 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X026 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

## 1. 결론과 조사 범위

**배차 변경의 실무 기준은 사고 발생 자체가 아니라, 의사결정 시점에 수신·확인된 정보로 추정한 기존 경로의 잔여 위험과, 아직 진입 가능한 합법적 우회 경로의 총비용을 비교하는 것이다.** 사고 발생, 통제 확인, 정보 발행, 수신, 경로 변경 승인, 운전자 전달, 실제 분기, 도로 개방, 정상 교통 회복을 별개의 사건으로 다루어야 한다. 이는 본 연구의 설계 권고이며, FHWA의 관제·우회 지침, HERE의 시간 의존 트럭 경로 명세, TomTom의 경로 재계획 인터페이스 및 자동차 물류 가시성 사례를 결합한 것이다. 고정된 세계 공통 우회 임계시간을 규정하는 산업표준은 이번 조사에서 **not found**.

근거:
- https://ops-dr.fhwa.dot.gov/publications/fhwahop20064/chap2.htm
- https://ops.fhwa.dot.gov/publications/fhwahop08056/40.htm
- https://docs.here.com/routing/docs/routing-v8-time-dependent-routing
- https://docs.here.com/routing/docs/routing-v8-truck-routing
- https://docs.tomtom.com/navigation/android/guides/navigation/continuous-replanning
- https://www.eurolog.com/en/use-cases/real-time-control-in-supply-chain-at-bmw-group/

### 1.1 기존 조사와의 관계

기존 일반 조사인 X026 webgpt.md(master, 조회한 blob SHA 2eeadaa17892dfb520660a4dcda62f9228e9dbc5)를 먼저 읽었다. 기존 보고서의 학술적 최단경로·생존분석, NCHRP/Texas 사고 지속시간, WZDx 및 기상 자료 개요, 짝지은 실험의 수학적 일반론을 반복하기보다는 이번 보고서에서 다음을 추가한다: 미국 법정 정보 제공 기준의 정확한 시계, CAD–교통관제센터(TMC) 통합 단계, 유럽 DATEX II, GS1 EPCIS 사건 시각, 상용 교통·트럭 경로 API의 실제 필드와 제약, 견인 계약의 작업 단계, 관제 실측, BMW 및 자동차 부품 공급망 예외 관리 사례.

기존 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X026/webgpt.md

조사 방식: 일반 채팅에서 웹 검색 및 원문 확인, 2026-11-28. Deep Research 미사용. 아래에서는 **규정/명세**, **실무 관측**, **벤더 설명**, **제안/가정**, **not found**를 구별한다. 벤더의 제품 설명·고객 사례는 기능 확인 자료이며, 독립적으로 검증된 효과 크기로 간주하지 않는다. PDF에서 본문 텍스트를 확인했으나 페이지 이미지 조회에 실패한 자료와 직접 열람이 제한된 자료는 마지막 절에 명시한다.

사용자가 제공한 시뮬레이션 조건: 자동차 공급사–부품공장–조립공장 운송, 30초/틱, 유한 기간 약 8.6일, 결품에 따른 라인정지비·작업지시 종료 시 지각비·운송 및 재고비, 기한 도래 작업지시의 정시 종료율, 동일 시드 정책 비교. 이는 외부 자료의 주장이나 표준의 정의가 아니라 우리 실험의 전제다.

## 2. 실제 폐쇄와 보고 폐쇄: 규정과 현장 시계

### 2.1 미국 23 CFR 511.309의 시간 기준

미국 교통부/FHWA, Real-Time System Management Information Program, 23 CFR §511.309, 2010년 제정 규칙 및 현행 eCFR 조문. 원문: https://www.ecfr.gov/current/title-23/chapter-I/subchapter-F/part-511/subpart-C/section-511.309

| 정보 유형 | 대도시권 이외 | 대도시권 | 시간 계산 시작점 |
|---|---:|---:|---|
| 공사로 인한 도로/차로 통제 정보 | 20분 = 40틱 | 10분 = 20틱 | 조문상 폐쇄 시각, 대도시권 조문은 폐쇄 또는 재개방 시각 |
| 도로/차로를 차단하는 돌발사건 정보 | 20분 = 40틱 | 10분 = 20틱 | 돌발사건 확인(verification) |
| 악천후에 의한 위험 도로 상태 | 20분 = 40틱 | 20분 = 40틱 | 상태 관측(observation) |
| 대도시권 제한접근도로 통행시간 정보 | 해당 조항 적용대상 아님 | 10분 = 20틱 | 통행시간 계산(calculation) |

동 조문은 제공 정보의 설계 정확도 85%, 정보 가용성 90%를 명시하며, 보고 시한보다 짧은 간헐적·단기 공사 폐쇄는 폐쇄 보고 요건에서 제외한다. 이것은 사건별 탐지 민감도 85%, 모든 실제 사고의 보고율 90%, 또는 발생→운전자 경보의 p90이 20분이라는 뜻이 아니다. 규정은 적용 대상 시스템의 정보 제공 요건이지 전 세계 모든 도로 또는 사유 공장 진입로의 SLA가 아니다. 출처는 위 eCFR 조문 전체.

**우리 경우의 함의:** 10분/20분을 확인 이후의 정보 제공 지연 스트레스 기준점으로 사용하는 것은 타당하지만, 물리 사고 발생부터 확인까지의 지연, 발행→배차 수신, 배차→운전자 전달을 별도로 둬야 한다. 돌발사건의 실제 개방→개방 경보 분포를 위 조문의 10/20분과 동일시할 근거는 **not found**.

### 2.2 FHWA 관제 실무: 경찰·소방 CAD와 TMC의 연결

FHWA, Integrating Computer-Aided Dispatch Data with Traffic Management Centers, FHWA-HOP-20-064, Chapter 2. https://ops-dr.fhwa.dot.gov/publications/fhwahop20064/chap2.htm

| 통합 수준 | 실제 업무 형태(요약) | 시뮬레이터에서 생기는 지연 |
|---|---|---|
| 1 | 전화·이메일·무전 등 수동 연락 | 기관 간 전달 대기, 담당자 수동 확인 |
| 2 | CAD 정보의 조회와 수동 재입력 | 화면 조회 및 관제 사건 생성 |
| 3 | 알림 또는 데이터 연동과 관제 담당자 확인/처리 | 자동 알림 후 검토·승인 |
| 4 | 시스템 통합을 통한 사건 정보 공유 | 통합 시스템 갱신·확인 및 발행 |

보고서는 자동 생성되는 출동·현장 도착 시각 등과 별도로 도로 차단 및 차로 개방이 수동 기록될 수 있음을 설명한다. 따라서 사고 개시와 종료의 정보지연을 동일한 분포로 고정하는 것은 실무 구조에 맞지 않는다. Oregon 사례에서 CAD 통합 이후 대응 시간 30%, 사고 지속시간 38% 감소가 보고되지만, 이는 현장 대응까지 바뀐 시스템 통합 사례이지 배차 경보 지연만 독립적으로 변경한 인과 실험이 아니다. 출처: https://ops-dr.fhwa.dot.gov/publications/fhwahop20064/chap2.htm ; https://ops.fhwa.dot.gov/publications/fhwahop20064/chap1.htm

FHWA, Best Practices for Road Condition Reporting Systems, FHWA-HOP-14-023, Chapter 3, Oregon 사례는 신고 이후 10분 이내 일반 대중에게 전파된 사건의 비율을 계측하고, Florida 사례는 통보·확인·현장 대응·도로 개방·사고 종료 등을 별도로 계측한다. 출처: https://ops.fhwa.dot.gov/publications/fhwahop14023/chap3.htm

### 2.3 유럽의 데이터 교환: DATEX II

European Commission, Commission Delegated Regulation (EU) 2022/670, 2022-02-02, real-time traffic information services, 특히 Articles 7, 9–11. 도로 이용 상태 데이터의 교환, 수정, 갱신, 적시성, 이용 가능성 등을 다루고 DATEX II(EN 16157, CEN/TS 16157 및 그 후속판)를 명시한다. 단일한 발생→운전자 통지 10분/20분 기준이 모든 유형에 적용된다는 근거는 **not found**. 법령 검색 결과에서 조문을 확인했으나 직접 재열람에 제한이 있었다. 원문: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32022R0670 ; https://eur-lex.europa.eu/eli/reg_del/2022/670

DATEX II 공식 구현 문서, Situation Publication 및 v2/v3 변환 가이드:
- https://docs.datex2.eu/levels/mastering/situation/
- https://docs.datex2.eu/v3.6/levels/mastering/situation/
- https://docs.datex2.eu/user-guide/Conversionv2_v3/

| DATEX II 개념 | 운영 의미 | 우리 구현에서 구분할 값 |
|---|---|---|
| Situation / SituationRecord | 하나의 상황에 여러 기록 가능 | episode_id와 record_id 분리 |
| Record 식별자/버전 | 수정된 정보의 식별 | source_id, version, supersedes |
| 생성/관측/버전 관련 시각 | 관측과 데이터 갱신을 서로 다른 시각으로 취급 | observed_at, created_at, version_at |
| overallStartTime / overallEndTime | 유효 기간의 시작과 종료, 종료는 없을 수 있음 | predicted/declared validity와 actual closure 분리 |
| validity status, 예외 기간, overrunning | 단순 시작·종료 외 활성/중단 상태 및 일정 변경 | 상태 전이와 예정 일정 수정 |
| probabilityOfOccurrence | 예정 사건 발생 가능성 관련 명세 | 분류값 그대로 보존, 검증된 확률분포와 혼용 금지 |

버전에 따라 필드 위치·명칭·필수 여부가 달라지므로 v2.3과 v3 프로파일의 매핑을 별도 관리한다. 예측된 미래 상황이 시작시각에 도달했다는 사실만으로 실제 발효가 확인되었다고 처리하지 않는다. 근거: 위 DATEX II 공식 문서.

Leipzig/Regensburg와 Mladá Boleslav 판에서 미국 WZDx의 JSON 필드를 그대로 강제하기보다는 DATEX II 어댑터를 두고 내부 의미 모델로 변환하는 것이 적절하다. 특정 독일·체코 피드의 실제 지연, 도로별 커버리지 및 아카이브 접근 권한은 **not found**.

### 2.4 물류 데이터의 시간 구분: GS1 EPCIS

GS1 EPCIS 2.0 / CBV 2.0, ObjectEvent 공식 정의는 eventTime을 포착 애플리케이션이 사건이 발생했다고 주장하는 시각으로, recordTime을 저장소가 사건을 기록한 시각으로 구분한다. errorDeclaration은 과거 기록의 오류 선언에 활용할 수 있다. 이것은 자동차 운송 사건의 기록도 물리적 진실과 데이터 기록을 분리해야 한다는 좋은 실무 선례다. EPCIS가 도로 교통 통제 자체를 정의한다는 뜻은 아니다.

원문: https://ref.gs1.org/epcis/ObjectEvent ; https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/

### 2.5 제안: 공통 사건 계약과 정보 인과성

아래는 외부 표준의 필수 스키마가 아니라 위 규정·명세와 관제 자료를 종합한 내부 설계안이다.

| 필드 | 의미 | 배차 정책에 공개 |
|---|---|---|
| actual_incident_at | 실제 물리 사고 시작 | 아니오, 정답·평가 전용 |
| actual_block_at | 실제 방향/차로/차종별 통제 시작 | 물리 엔진만 직접 사용 |
| actual_reopen_at | 실제 통행 재개 | 물리 엔진만 직접 사용 |
| actual_recovered_at | 통상 속도 또는 용량 회복 | 물리 엔진·검증 전용 |
| source_observed_at | 원천이 관측한 시각 | 메시지에 있는 경우 |
| source_verified_at | 기관 확인 시각 | 메시지에 있는 경우 |
| source_created_at, version_at | 생성 및 갱신 시각 | 수신 후 공개 |
| valid_from, valid_to | 보고·예정된 유효 기간 | 수신 후 공개; 확정과 구별 |
| published_at, received_at | 발행 및 수신 시각 | 수신 이후 |
| dispatch_decided_at, sent_at | 판단 및 전송 시각 | 해당 시점 이후 |
| driver_received_at, acknowledged_at | 운전자 수신 및 확인 | 해당 시점 이후 |
| maneuver_at | 실제 우회 진입 | 차량 상태 |
| geometry, direction, vehicle_scope | 위치·방향·차량 제한 | 보고된 값과 물리 정답 분리 |
| source_id, event_id, version, confidence_class | 출처·식별·버전·원천 분류 | 수신 이후 |

실제 발생에서 수신까지의 지연을 계측할 수 있는 경우:

$$
L_{\mathrm{close}}=t_{\mathrm{received}}-t_{\mathrm{actual\,block}}
=(t_{\mathrm{verified}}-t_{\mathrm{actual\,block}})
+(t_{\mathrm{published}}-t_{\mathrm{verified}})
+(t_{\mathrm{received}}-t_{\mathrm{published}})
$$

단위: 분 또는 초. 개방 지연은 별도로 L_open = t_open_received - t_actual_reopen. 예정 공사의 사전 통보는 음의 차이를 가질 수 있으며 돌발사건의 사후 지연과 합산하지 않는다. 원천 시계 동기화 여부를 기록한다. 어떤 중간 시각이 없는 경우 전체 또는 부분 구간만 계측하고 다른 시각을 대입해 실측값을 만들지 않는다.

틱 변환은 원점 t0와 단위 초를 사용하여 k_receive = ceil((t_received - t0)/30). 틱 안에서 같은 시각의 사건을 처리할 때도 수신 전 판단에 새 메시지를 사용하지 못하도록 이벤트 순서를 고정한다.

시점 t의 정보집합 I_t = {m : received_at(m) ≤ t} ∪ 당시까지 차량 자체 관측 ∪ 당시 생산·재고 상태. 정책은 I_t와 독립 난수에만 의존한다. 실제 미래 개방시각을 정책에 전달하지 않는다. 뒤늦은 과거 사건 정정은 과거 배차 결정을 다시 작성하지 않고 수신 시점 이후의 믿음만 수정한다.

## 3. 상용 벤더: 무엇을 실제로 제공하는가

### 3.1 교통 사건 API의 실제 필드

| 벤더/명세 | 확인한 기능 | 구현상 함정 |
|---|---|---|
| HERE Traffic API v7 Incidents | startTime/endTime, entryTime, roadClosed, originalId, criticality | 유효기간과 시스템 입력시간을 실제 통제 시작과 동일시하지 말 것. 갱신 시 id가 바뀔 수 있어 originalId 및 원천 버전 추적. criticality는 표시 목적 분류이지 재개방 확률 아님 |
| TomTom Traffic API Incident Details v5 | startTime/endTime, lastReportTime, numberOfReports, timeValidity, roadClosed/laneClosed 등의 유형, delay | delay는 자유류 대비 지연 초이며 폐쇄 사건의 잔여 폐쇄시간이 아님. 없는 delay를 0으로 대입 금지 |
| TomTom Orbis Maps Traffic Incidents v2 | delayInSeconds, lengthInMeters 등 버전별 명시적 필드 | 구 API 필드와 스키마 호환을 가정하지 말 것 |
| TomTom Intermediate Traffic Incident Service DATEX II | 최신 상황 스냅샷, delta 미제공 | 아카이브에 전체 스냅샷과 수신시간 보존 필요. 삭제·누락·조회 실패와 실제 개방을 구분 |

원문:
- HERE: https://docs.here.com/traffic-api/docs/incidents-here-traffic-api-v7-concepts
- TomTom v5: https://docs.tomtom.com/traffic-api/documentation/tomtom-maps/v1/traffic-incidents/incident-details
- Orbis: https://docs.tomtom.com/traffic-api/documentation/tomtom-orbis-maps/v2/traffic-incidents/incident-details
- DATEX II 서비스: https://docs.tomtom.com/intermediate-traffic-service/documentation/endpoint-documentation/tomtom-traffic-incidents-intermediate-service-datex-ii

이들 명세에서 사고별 실제 발생→API 갱신 지연 분포, 실제 개방→API 삭제 지연 분포, 예측 endTime의 보정오차 분포, 조건부 재개방 hazard의 모수는 **not found**. 따라서 API에서 받은 endTime을 확정된 실제 개방시각으로 처리하면 안 된다.

### 3.2 시간 의존 경로와 트럭의 합법적 우회

HERE Routing API v8: 출발/도착 시각을 지정하여 여정상의 시간 의존 정보와 통행 제한을 고려한다. departureTime=any의 계획 모드와 시간 의존 계산 모드를 구별한다. 트럭 라우팅에서는 차량 높이·폭·길이·중량·축하중 및 위험물 관련 옵션 등을 지정할 수 있으며, 많은 옵션이 미지정 시 0 또는 none으로 취급될 수 있다. 또한 경로 응답에 restriction violation 등 중요 notice가 포함될 수 있다. 경로가 반환됐다는 사실 자체가 모든 트럭 제약 충족의 보증은 아니다.

원문:
- https://docs.here.com/routing/docs/routing-v8-time-dependent-routing
- https://docs.here.com/routing/docs/routing-v8-traffic-in-routing
- https://docs.here.com/routing/docs/routing-v8-truck-routing
- https://docs.here.com/routing/docs/routing-v8-vehicle-properties
- https://docs.here.com/routing/docs/routing-v8-notice

Google Routes API는 TRAFFIC_UNAWARE, TRAFFIC_AWARE, TRAFFIC_AWARE_OPTIMAL의 비용·응답 지연·교통 고려 간 차이를 명시한다. 교통 미고려 경로는 일시 폐쇄 도로를 포함할 수 있으며, 출발시각에 따른 교통 예측이 지원된다. 일반 차량 경로 API를 대형 트럭 합법성 검증기로 간주할 근거는 없다. 원문: https://developers.google.com/maps/documentation/routes/config_trade_offs

FHWA, Alternate Route Handbook, FHWA-HOP-08-056, Chapter 4는 우회 선정에서 높이·중량·폭·회전, 교차로 신호, 도로 용량과 혼잡, 노면, 부대시설 등을 검토한다. FHWA의 사고 대응 지침은 장시간 완전 폐쇄에 대한 사전 계획 우회의 중요성을 설명한다. 원문: https://ops.fhwa.dot.gov/publications/fhwahop08056/40.htm ; https://ops.fhwa.dot.gov/publications/fhwahop10014/s4.htm

따라서 우회 가능 여부는 지도상 연결성만으로 판단하지 않는다. 제안하는 하드 게이트:

$$
F(p,v,t)=F_{\mathrm{access}}F_{\mathrm{vehicle}}F_{\mathrm{turn}}F_{\mathrm{driver}}F_{\mathrm{branch}}
$$

각 요소는 0 또는 1이다. p는 경로, v는 실제 차량, t는 판단 시각. 도로·차량 규격, 합법 회전·진입, 운전자 근무 제약, 실행 가능한 분기점이 모두 충족되어야 F=1. 제약을 알 수 없는 경우에는 unknown으로 별도 분류하고 안전성이 확인된 후보와 동일 취급하지 않는다. 실제 법정 규칙·차량 속성은 판별 데이터로 입력해야 한다. 수치화된 모든 지역의 합법 경로 커버리지는 **not found**.

### 3.3 제안과 전환은 다른 사건: TomTom SDK

TomTom Maps and Navigation SDK for Android, Continuous replanning, 문서 v2.3.1 확인. 원문: https://docs.tomtom.com/navigation/android/guides/navigation/continuous-replanning

| 제공 개념 | 설명 | TAKT 실험 대응 |
|---|---|---|
| Route refresh | 현재 경로 ETA 등 갱신 | 경로 유지 상태에서도 예상 도착 갱신 |
| Automatic | 대안이 자동 수락될 수 있음 | 자동 전환 정책 |
| Manual | 명시적 선택 또는 운전자의 대안 경로 진입으로 수락 | 승인·실행 지연을 갖는 정책 |
| UnreachableOnly | 기존 경로가 도달 불가한 경우 자동 변경 | 강제 우회에 한정한 비교군 |
| 대안 경로의 분기 | 제안은 분기 전까지 유효하며 상황 변화에 따라 이점이 감소할 수 있음 | 분기시각 이후 만료, 재평가 |
| 제한/차단 | 대안의 차량 제한이나 차단에 따라 경로 유효성이 변함 | 제안 후에도 검증, 취소 |

벤더의 내부 대안 탐색 휴리스틱, 경제적 전환비, 산업용 공통 절감시간 임계값은 **not found**. 위 제품 문서는 재계획 이벤트 구조의 근거이지 해당 업체의 알고리즘을 복제할 수 있다는 근거가 아니다.

제안 상태기계:
RECEIVED → VALIDATED → PROPOSED → APPROVED → SENT → ACKNOWLEDGED → EXECUTED.
별도 종료 상태: REJECTED, EXPIRED, SUPERSEDED, NO_FEASIBLE_DETOUR.

t_d를 운전자 수신시각, ell을 수신부터 안전한 기동 준비까지의 소요시간, t_f를 해당 우회로의 마지막 가능한 분기 통과시각이라 하면:

$$
t_d+\ell\le t_f
$$

를 만족해야 해당 제안을 실제 실행할 수 있다. 계산 시간이 충분해도 이 조건을 만족하지 못하면 만료 처리한다. ell은 실제 시스템에서 측정할 값이며 일률적인 산업 기본값은 **not found**. 분기를 지난 뒤 차량을 직전 노드로 순간이동하거나, 도달하지 못한 우회로로 이미 통행한 것처럼 계산하는 모델은 반증 대상이다.

## 4. 실무 수치: 사건 지속시간과 경보 지연의 정의를 먼저 구별

### 4.1 관제 실측: Virginia DOT 2025 운영 보고

Virginia Department of Transportation, 2025 Operations Performance Annual Report, Statewide, pp.5–6, 2025 관측연도. 보고서에 Joshua Byrd, Gabrielle Ring, Paul Szatkowski가 작성/검토진으로 기재됨. 원문: https://www.vdot.virginia.gov/media/vdotvirginiagov/about/divisions/traffic-operations-division/2025-Operations-Performance-Annual-Report---acc091126.pdf

| 모집단 | 건수 | 지표 | 관측치 | 30초 틱 |
|---|---:|---|---:|---:|
| 충돌 및 고장차 사건, 갓길 포함 | 122,427 | ICT 중앙값 | 22분 | 44 |
| 최소 한 차로에 영향 준 사건 | 19,671 | RCT 중앙값 | 32분 | 64 |
| 위 RCT 대상 | 19,671 | 30분 미만 | 49% | 60틱 미만 |
| 위 RCT 대상 | 19,671 | 90분 미만 | 90% | 180틱 미만 |

ICT(incident clearance time)와 RCT(roadway clearance time)는 별도 지표다. 차로 영향이 있었다는 의미가 모든 방향·차종의 완전 폐쇄라는 의미는 아니다. 보고서에는 2024-12-19~2025-01-02 자료 누락도 명시된다. 이 관측은 고속도로 관제 실적이며 특정 자동차 공장의 인바운드 지연 분포가 아니다.

예시로 이 보고서의 반올림된 누적비율만 사용하면:

$$
P(T_{\rm RCT}\ge90\mid T_{\rm RCT}\ge30)
\simeq\frac{1-0.90}{1-0.49}=0.196
$$

즉 30분 이상 RCT가 지속된 사건 집단 중 90분 이상인 비율은 보고된 비율로부터 약 19.6%로 계산된다. 이는 파생 계산이며 실제 도로 완전 폐쇄의 재개방 확률도, 정확한 개별 hazard도 아니다.

### 4.2 상용차 고장과 중대 사고: Georgia DOT TRIP

Georgia Department of Transportation, Georgia TIM Program Newsletter, Q1 2026, p.5, TRIP Stall Activation. 원문: https://www.dot.ga.gov/DriveSmart/SafetyOperation/Documents/TIME/2026_Q1_Georgia_TIM_Program_Newsletter.pdf

| 분류 | 실무 관측 | 시계와 주의사항 |
|---|---:|---|
| TRIP Stall Activation: 상용차 기계 고장/정차 | 2025년 5월 시행 이후 96건, 평균 차로 개방 시간이 15분을 조금 초과 | Notice to Proceed(NTP) 이후, 즉 작업 허가 후 소요 |
| 2025 Full TRIP: 중대 복구 | 평균 41분 | 프로그램의 차로 개방 지표, 발생→정보 수신 지연과 다름 |

견인 차량 호출, 현장 도착, 작업 허가, 복구 완료의 단계가 존재하므로 경미한 상용차 기계 고장과 복잡한 사고 복구는 동일한 확률변수로 압축하지 않는다. 해당 프로그램의 p95/p99, 분류별 전체 발생→완전 재개방 지속시간, 개방 정보 발행 지연은 **not found**.

### 4.3 Florida DOT RISC: 견인 SLA와 실제 결과는 다르다

Florida Department of Transportation, Rapid Incident Scene Clearance (RISC), FY 2010/2011 Annual Report, August 2011, pp.9–10, Figure 5. 원문: https://www.fdot.gov/docs/default-source/traffic/traf_incident/pdf/2010_2011AnnualRISCReportFINAL.pdf ; 현행 프로그램 설명 https://fdot.gov/traffic/cvotim/tim/risc

| 단계 | 보고 평균(분) | 30초 틱 환산 | 계약 목표 또는 범위 |
|---|---:|---:|---|
| Activation | 18.4 | 36.8 | 1분 미만~88분 |
| Arrival | 46.5 | 93 | 60분 이내 도착 목표 |
| Notice to Proceed 대기 | 13.1 | 26.2 | 작업 허가 이전 |
| Clearance | 57.3 | 114.6 | NTP 이후 90분 목표, 실제 범위 6~189분 |
| 합계 | 135.3 | 270.6 | 보고 단계 평균 합, 프로그램 모집단 |

오래된 특정 주의 중대 사고 프로그램 관측이다. 일반 차량 고장이나 모든 도로 사건에 적용하지 않는다. 계약상 90분은 실제 clearance의 상한이 아님을 189분 관측이 보여준다. 표의 틱 소수는 평균을 단위 변환한 것이며 개별 사건의 정수 틱 샘플이 아니다. 견인업체 도착과 실제 폐쇄 지속시간, 사고 개방 경보의 지연 분포는 **not found**.

### 4.4 경보 공급원의 시간차: Waze 대 DOT

Pack, M.; Ivanov, N.; Bauer, J.; Birriel, E. (2019), Considerations of Current and Emerging Transportation Management Center Data, FHWA-HOP-18-084, FHWA report. https://ops.fhwa.dot.gov/publications/fhwahop18084/index.htm

USDOT ITS Deployment Evaluation, 2020-B01437, 2020-02-25, I-95 Corridor Coalition 비교 사례 요약. https://www.itskrs.its.dot.gov/2020-b01437

| CA/FL/VA 사례 분류 | Waze의 DOT 대비 평균 선행시간 | Waze 사건 중 ATMS에 포함된 비율 | 선행시간 틱 |
|---|---:|---:|---:|
| 고속도로/램프 충돌 | 3분 | 40% | 6 |
| 주요/보조 도로 충돌 | 3분 | 12% | 6 |
| 고속도로/램프 고장차 | 14분 | 37% | 28 |
| 주요/보조 도로 고장차 | 16분 | 4% | 32 |

이 비교는 서로 다른 보고원의 상대적 시각차와 교집합이다. 실제 발생시각 기준의 절대 경보 지연이 아니며, ATMS와 Waze 모두 모든 실제 사건을 포착한다는 뜻도 아니다. ATMS 포함비율의 분모는 해당 Waze 사건이지 전체 실제 사건이 아니다.

FHWA, Every Day Counts News, 2025-04-21, Florida SunGuide 비교: 1년간 33만 건 이상 CAD 경보와 17만 건 이상 Waze 경보, 6천 건 이상 매칭 사건을 비교하였다. 충돌 탐지에서는 전반적으로 CAD가 효과적이었으나 심야·작은 도시권·일부 농촌 또는 유료도로 상황에서 Waze가 더 빠른 사례가 있었다. 즉 하나의 제보 채널을 모든 시간과 지역에서 무조건 선행하는 것으로 고정하지 않는다. 원문: https://www.fhwa.dot.gov/innovation/everydaycounts/edcnews/20250421.cfm

실무적인 수집 전략: 동일 사건의 관제·제보·차량 자체 관측을 버전과 원천을 보존하면서 연결하고, 첫 보고·확인 보고·통제 해제 보고를 구분한다. 동일 사건의 지연과 중복이 상관될 수 있으므로 독립적인 임의 샘플이라고 가정하기 전에 검증해야 한다.

### 4.5 대규모 기상 피해: 수일·수개월 장애와 예방 통제

South Carolina DOT, Hurricane Helene 복구 보도자료, 2024년 및 2025-09-26 후속 보도자료. 900개를 넘는 도로·교량이 폐쇄되었고, 859개가 재개방되었다는 집계가 보고된다. Upstate 지역은 362개의 주 관리 도로 폐쇄 중 340개 재개방을 보고했다. 1년 경과 후 자료에서는 폐쇄 지점의 99%가 완전히 재개방된 것으로 보고되었다. 이것은 도로별 최초 폐쇄·부분 개방·완전 개방 시계열이 아니며, 8.6일 이내 재개방확률을 계산할 수 있는 자료도 아니다.

원문: https://www.scdot.org/inside/SCDOTPress/2024/SCDOT-FHWA-Helene-Road-Update.html ; https://www.scdot.org/inside/SCDOTPress/2025/scdot-hosts-ceremony-at-jones-gap-state-park-in-greenville-count.html

일본 국토교통성(MLIT), 2026-09-16 발표는 침수 위험 지하차도의 사전 통행규제 대상을 전국 7개소에서 22개소로 확대한다고 설명한다. 이는 실제 침수 피해가 발생하기 전에 도로가 예방적으로 통제될 수 있는 실무 사례다. 미카와 대상 도로의 동일 조치 여부는 **not found**. 원문: https://www.mlit.go.jp/report/press/road01_hh_002147.html

### 4.6 정리: 무엇을 모델 파라미터로 사용해도 되는가

| 사건 종류 | 이번에 확인된 정량 근거 | 직접 전용 불가능한 것 |
|---|---|---|
| 일반 충돌/고장 및 차로 영향 | VDOT RCT 중앙값 32분, 30분 미만 49%, 90분 미만 90% | 실제 전면폐쇄 지속시간 분포 |
| 상용차 기계 고장 | GDOT NTP 이후 약 15분 초과 평균, 96건 | 신고~개방 전체 분포 |
| 중대 견인 복구 | GDOT Full TRIP 평균 41분, FDOT 작업 후 평균 57.3분 | 모든 사고의 복구시간, 모든 지역의 견인 SLA |
| 사고 정보 | DOT/Waze 평균 상대 선행 3/14/16분 | 실제 발생→보고 및 개방→보고의 절대 분포 |
| 공사·돌발·기상 정보 제공 | 23 CFR 10/20분 기준 | 실제 달성률 및 개별 운전자 지연 |
| 광역 기상·피해 | SCDOT 다중 도로 장기 복구, 일본 예방 통제 | 구간별 확률 및 hazard |

출처는 4.1~4.5 및 2.1 원문. 한국·일본·독일·체코·미국의 동등한 모집단에서 실제 통제 및 수신 이력이 연결된 비교 데이터, 사건 등급별 경보 지연 p50/p90/p95/p99, 개방 정보 지연 실측 분포는 **not found**. 이 빈칸을 추정값으로 채우지 않는다.

## 5. 지연 경보 아래 시간 의존 경로·조건부 개방·우회 후회

다음 수식은 기존 보고서의 이론을 실무 사건 계약에 연결하기 위해 제시하는 우리 모델의 정의/수학적 도출이다. 벤더의 실제 내부 수식이라고 주장하지 않는다. 입력 의미의 근거는 HERE 시간 의존 경로·트럭 제약 및 TomTom 재계획 명세, FHWA 관제 단계다.
https://docs.here.com/routing/docs/routing-v8-time-dependent-routing
https://docs.here.com/routing/docs/routing-v8-truck-routing
https://docs.tomtom.com/navigation/android/guides/navigation/continuous-replanning
https://ops-dr.fhwa.dot.gov/publications/fhwahop20064/chap2.htm

### 5.1 경로 통행시간과 대기

방향성 그래프 G=(V,E), 경로 p=(e1,...,en), 출발시간 t0, 차량 v, 물리 상태 표본 omega. 시간 의존 통행시간 tau_e(t,v,omega)는 분 단위다.

$$
t_i=t_{i-1}+\tau_{e_i}(t_{i-1},v,\omega),
\qquad T_p=t_n-t_0
$$

실제 링크 진입 가능 조건은 물리 상태에서 검증한다. 진입 불가능하고 안전한 대기가 허용되면 개방까지 기다리고 이후의 대기열 영향을 받는다. 안전 대기 불가이면 해당 진입 행동을 제거한다. 고정 속도라면 링크 길이 d_e(km), 속도 u_e(km/h)에 대해 이동시간은 60 d_e/u_e 분이다. u_e=0을 그대로 나누지 않고 통제 상태로 처리한다. 경로 서비스 ETA에 이미 혼잡 지연이 포함되어 있으면 자체 대기열 지연을 다시 가산하지 않도록 비용 경계를 정한다.

폐쇄가 해제된 시각에 대기열 Q(대), 유입률 lambda 및 처리율 mu(대/분)가 일정하다는 단순 가정에서는:

$$
t_{\rm drain}=\frac{Q}{\mu-\lambda},\qquad \mu>\lambda .
$$

유입률이 처리율 이상이면 이 가정 아래 유한 해소시간을 보장하지 않는다. 실제 회복은 시간변동·차로 개방·차량 혼합에 따라 달라진다. FHWA TIM의 개방·사건 제거·정상 흐름 회복 구별이 근거이며, 수식은 유량 보존에서 도출한 단순 모델이다.
https://ops.fhwa.dot.gov/publications/fhwahop15007/chapter1.htm
https://ops.fhwa.dot.gov/publications/fhwahop19035/ch4.htm

### 5.2 작업 단계별 조건부 재개방 위험률

D=실제 통제 지속시간(분), a=현재까지의 경과시간(분), z=사건 유형 및 확인된 작업 단계, x=도로·차량·기상 등의 당시 관측 특성. 생존함수와 hazard 정의:

$$
S_z(a\mid x)=P(D>a\mid z,x),\qquad
h_z(a\mid x)=-\frac{d}{da}\log S_z(a\mid x)
$$

h의 단위는 1/분. 폐쇄가 실제로 a분까지 지속된 것이 알려졌을 경우, 다음 Delta분 동안 개방할 조건부 확률은:

$$
p_{\mathrm{open}}(a,\Delta)=1-\frac{S_z(a+\Delta\mid x)}{S_z(a\mid x)}
$$

한 틱에서는 Delta=0.5분이다. 작업 상태의 구분은 발생·신고·확인·대응차 출동·도착·NTP·차로 개방·완전 개방으로 구성하되, 시점 t에서 수신된 정보만 공변량에 넣는다. 미래의 NTP 또는 실제 개방시각을 특징으로 넣지 않는다. FDOT/GDOT 프로그램에서 개방 작업의 조건부 시간 분포와 이전 단계 분포를 각각 수집해야 한다는 실무 근거가 나온다. 출처: https://www.fdot.gov/docs/default-source/traffic/traf_incident/pdf/2010_2011AnnualRISCReportFINAL.pdf ; https://www.dot.ga.gov/DriveSmart/SafetyOperation/Documents/TIME/2026_Q1_Georgia_TIM_Program_Newsletter.pdf

### 5.3 오래된 폐쇄 메시지가 계속 보이는 경우

단순한 경우에 실제 통제 지속시간 D와 개방 알림 지연 L≥0이 있고, 통제 시작이 정확히 알려져 있으며 현재까지 개방 알림이 도착하지 않았다고 하자. 알림 누락이 없다는 가정이면:

$$
P(D>a\mid D+L>a)=\frac{S(a)}{P(D+L>a)}.
$$

이는 실제로 아직 폐쇄일 확률이며, 보고상 폐쇄와 같지 않다. D와 L의 독립을 자동 가정하지 않는다. 영구 누락, 중복 보고, 시작시각 불확실성, 예정 통제는 더 일반적인 관측 모형으로 확장한다. 실제 공급원별 공동분포는 **not found**. 이 수식의 역할은 늦은 재개방 메시지의 구조를 표현하는 것이지 지금 즉시 통과 가능하다는 보증이 아니다.

### 5.4 기대 우회 후회와 공장 위험

A=우회, B=기존 경로 유지/허용된 대기. J_a(omega)는 시나리오 omega에서 정책 a의 평가 대상 비용, K_a는 이미 J에 포함되지 않은 전환비·승인비 등이다. J_a*=J_a+K_a. 가능한 행동 집합은 위의 F 게이트와 안전 대기를 반영한다.

$$
R(a\mid I_t)=E[J_a^*-\min_b J_b^*\mid I_t].
$$

두 행동만 비교하면:

$$
R(A)=E[(J_A^*-J_B^*)^+\mid I_t],\qquad
R(B)=E[(J_B^*-J_A^*)^+\mid I_t].
$$

비용의 단위는 장부의 비용 단위이며 x^+=max(x,0). 위험중립 기준에서는 A가 합법·실행 가능하고 E[J_B-J_A|I_t]>K_A-K_B이면 A를 선택한다. 사후 최소비용은 검증용 후회 계산에만 쓰며 실제 결정 시점에 알려주지 않는다.

단순 ETA 절감은 공장 위험 전체를 포착하지 못한다. 부품 j의 현재재고 I_j, 시간 u까지의 예상 입고 Q_j(u), 계획소요 D_j(u)에 대해 예상 첫 부족 시각의 예는:

$$
t_{{\rm short},j}=\inf\{u:I_j+Q_j(u)-D_j(u)<0\}.
$$

이는 예상 재고수지의 정의다. 실제 라인 정지비는 생산 엔진에서 모든 필요 부품, 설비 상태 및 작업지시를 반영하여 계측한다. 부품별 위험을 단순 합산해 같은 라인정지를 중복 청구하지 않는다.

합성 계산 예(실측 아님): 기존 경로의 잔여 소요시간이 20분(확률 0.6), 80분(확률 0.4), 합법 우회가 35분, 전환비 환산 3분이면 기존의 기대시간은 44분, 우회 일반화 시간은 38분이다. 기대후회는 우회 0.6×(38−20)=10.8분, 유지 0.4×(80−38)=16.8분이다. 위험중립 기준에서는 우회가 유리하다. 그러나 분기점이 이미 지나갔다면 우회는 선택 불가이며, 부품의 부족 시각이 매우 임박했다면 단순 기대시간이 아니라 정지비와 지각 꼬리 위험으로 비교한다. 확률과 시간은 설명용 가정으로만 선정했다.

산업계가 적용하는 공통 후회함수 또는 최적 우회 임계값은 **not found**.

## 6. 공개 데이터: WZDx/CWZ 및 NOAA Storm Events

### 6.1 FHWA WZDx와 차세대 CWZ

사용자 지정 출발점: https://ops.fhwa.dot.gov/wz/wzdx/ — 확인. WZDx는 도로 관리기관 등의 공사·관련 도로정보 공유를 위한 자발적 표준화 사업이며, 돌발사건 전체를 전수 기록하는 통합 국가 사고 DB로 간주하지 않는다. v4 계열은 공사 외 도로 제한과 관련 정보의 표현도 확대한다.

Connected Work Zones(CWZ) 표준 작업은 AASHTO, ITE, NEMA 등이 참여하는 표준화 흐름이다. ITE 공개 목록에서 2024년 12월 구현 가이드·표준, 2025-02-28 recommended standard 및 2026-01-22 verification/validation 보고서 항목을 확인했다. ITE 페이지 직접 열람에는 403 제한이 있어 검색 표시 및 ARC-IT 설명으로 교차 확인했다. 세부 유료/제한 명세 전체를 읽었다고 주장하지 않는다. 원문: https://www.ite.org/technical-resources/standards/cwz/ ; https://arc-it.org/html/standards/standard1594.html

### 6.2 실제 데이터 접근과 시간 커버리지

USDOT Work Zone Data Feed Registry:
https://data.transportation.gov/Roadways-and-Bridges/Work-Zone-Data-Feed-Registry/69qe-yiui

USDOT Work Zone Data Initiative Partnership:
https://data.transportation.gov/stories/s/Work-Zone-Data-Initiative-Partnership/jixs-h7uw/

USDOT ITS JPO Data Portal sandbox 아카이브 처리 설명:
https://github.com/usdot-its-jpo-data-portal/sandbox/blob/master/README.md

| 항목 | 확인한 제공 범위 | 제한 |
|---|---|---|
| Registry | 피드 제공처, URL, 버전 등 탐색 메타데이터 | 등록 도로만 관측; 모든 피드 무료·무인증 접근을 보장하지 않음 |
| 과거 자료 | 23개 주 관련 자료, 2019-10~2024-08 범위에서 이용 가능한 부분 기간, 원시 또는 가공 자료 접근 절차 | 모든 주·날짜의 연속 관측이 아님 |
| WZDx/CWZ 버전 | 서로 다른 버전의 데이터 | 버전 변환 및 필수 필드 검증 필요 |
| Sandbox 원시 수집 | 파일명 등에 수집 UTC 시각 timeRetrieved | 발행·수신·실제 사건 시각은 다를 수 있음 |
| 준가공 | 변화 전후 스냅샷 등의 처리 | 중간 메시지 손실 및 저장 주기 고려 |

아카이브 관련 수치는 기존 조사와 공통되는 최소 재확인 내용이다. 이번 추가점은 CWZ 전환과 실제 수집 시각을 보존하는 재생 방식이다. 파일별 정확한 수집 간격, Spartanburg 특정 운송 링크의 연속 이력, 수집 서비스의 SLA 및 각 버전별 실도로 검증 정확도는 **not found**. 이번에 아카이브를 일괄 내려받거나 실제 API 폴링을 실행하지는 않았다.

이전 성공 조회 t_prev에는 사건이 없고 다음 성공 조회 t_next에는 사건이 있는 경우, 정상 조회·같은 범위라는 조건 아래 **피드에 나타난 시각**은 (t_prev,t_next]의 구간검열로 저장한다. 실제 폐쇄 시각은 이 구간의 대상이 아니다. 피드에서 사라졌을 때 역시 실제 개방의 정답으로 간주하지 않고 조회 실패, 피드 범위 변경, 만료, 식별자 변경, 정상 종료를 구분한다. 주기적 스냅샷에서 폐쇄와 재개방 보고가 한 폴링 사이에 모두 발생할 수 있으므로 중간 상태 누락을 따로 시험한다.

### 6.3 NOAA Storm Events: 기상 사건과 도로 사건의 분리

사용자 지정 사건 페이지 https://www.ncei.noaa.gov/access/storm-events-database/?id=1000232 는 직접 열람 실패(cache miss), 해당 ID의 유형·시간·위치·피해 상세는 **not found**. 해당 사건이 존재하지 않는다는 판정은 하지 않았다. bulk CSV를 내려받아 ID를 대조하지 못했다.

NOAA/NCEI 공식 FAQ: https://www.ncei.noaa.gov/access/storm-events-database/faq
원시 파일: https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/

FAQ는 데이터가 통상 해당 월 종료 후 75~90일 정도 지나 추가되는 사후 정리 자료임을 설명한다. 모든 기상현상 또는 모든 도로 통제가 기록되는 것은 아니고, 카운티/예보구역 및 대표 위치와 특정 도로 링크의 공간 정밀도는 다르다. 타 기관 제공 정보의 검증 수준도 유의해야 한다. 따라서 Storm Events의 사건 시작·종료를 링크의 폐쇄·재개방 정답으로 복사하지 않으며, 사후 기록을 당시 실시간 배차 경보로 노출하지 않는다.

권장 결합: 기상 episode로 관련 링크의 후보를 좁힘 → DOT/교통관제의 실제 통제 기록으로 확인 → 방향/차로/차종별 시작·부분 개방·완전 개방 → 당시 수신 메시지 별도 연결. 확증 없이 공간적으로 교차한 링크는 확정 폐쇄가 아니라 잠재 노출로 표시한다. 한 폭풍에 의한 다중 링크 장애를 독립적으로 샘플링하지 않는 시나리오도 포함한다(SCDOT Helene 집계 참조).
https://www.scdot.org/inside/SCDOTPress/2024/SCDOT-FHWA-Helene-Road-Update.html

## 7. 지역별 전용: 미국의 수치는 언제 쓸 수 있는가

| 판 | 우선 조사할 실무 원천 | 전용 판단 |
|---|---|---|
| BMW Spartanburg | SCDOT 및 미국 규정, WZDx/CWZ | 동일 적용대상과 관제 방식·차종·도로 등급이 확인된 경우만 미국 관측의 후보 prior |
| BMW Leipzig / Regensburg | EU 2022/670, DATEX II | 사건 계약·버전 의미는 전용, 미국 지속시간/지연 수치는 스트레스 시나리오 참고만 |
| Škoda Mladá Boleslav | EU 2022/670, DATEX II | 프로파일과 실제 관리도로 범위 확인 후 보정 |
| Toyota Mikawa | 일본 MLIT 도로방재 정보 | 예방 통제, 도로 통행 가능 상태와 기상 이력 분리 |
| Hyundai Asan | 경찰청 UTIC 돌발정보 등 | 국내 링크·시간·방향 및 차량 규제 의미 확인, 수신 로그 직접 계측 |

원문:
- SCDOT: https://www.scdot.org/inside/SCDOTPress/2024/SCDOT-FHWA-Helene-Road-Update.html
- WZDx: https://ops.fhwa.dot.gov/wz/wzdx/
- EU: https://eur-lex.europa.eu/eli/reg_del/2022/670
- DATEX II: https://docs.datex2.eu/levels/mastering/situation/
- MLIT: https://www.mlit.go.jp/road/bosai/bosai.html
- UTIC: https://www.utic.go.kr/guide/utisRefIncident.do (기존 조사에서 확인한 국내 원천)

지역별 전용 조건(제안): ① 모집단과 사건 분류 동일, ② RCT/ICT/물리 폐쇄 시계 동일, ③ 도로·차종·통행 규칙 비교, ④ 관제·견인 계약과 대응 자원 비교, ⑤ 보고원 커버리지·시계·갱신 방식 확인, ⑥ 혼잡 및 기상 노출 비교, ⑦ 현지 홀드아웃에서 검증. 하나라도 불명확하면 수치의 보정값 승격을 보류한다. 모든 판의 정확한 현지 사고 발생률, 도로별 actual/report 매칭 데이터 및 재개방 hazard는 **not found**.

## 8. 자동차 인바운드 실무와 학술 방법의 간극

### 8.1 공급망 가시성과 예외 처리 사례

| 기관/업체 및 자료 | 실제 설명된 업무 | 이번 질문에서 활용 |
|---|---|---|
| EURO-LOG, BMW Group 사례(연도 not found), Connected Supply Chain | B2B 정보 연결, ETA, 수량·출발·도착 지연 알림, 중요 사건의 수동 개입 | 모든 경보를 자동 우회시키지 않고 공장/작지 영향에 따라 예외 처리 |
| Penske Logistics, 익명 Tier 1 자동차 공급사 사례(연도 not found) | 52개 공장·3,000개 공급사 사례, 픽업/배송과 주문 정보 추적, 노동계획 지원 | 차량 ETA뿐 아니라 납품과 생산 작업계획의 연결 |
| project44, Automotive Solutions(연도 not found) | 예측 ETA, 영향받는 주문 및 안전재고 시간창 파악, 긴급 운송 지원 | 라인 정지 위험을 고려한 우회 승인 우선순위 |
| AIAG, Leveraging Risk Assessment in the Automotive Supply Chain(블로그, 게시 연도 정확 확인 not found) | MMOG/LE 관련 지역 위험평가, 담당자·연락처와 비상계획의 검토 및 시험 | 경로/통신 장애 시험을 사전 계획에 포함 |

벤더 사례 원문:
https://www.eurolog.com/en/use-cases/real-time-control-in-supply-chain-at-bmw-group/
https://www.penskelogistics.com/insights/case-studies/automotive-case-study/
https://www.project44.com/industries/automotive/
https://blog.aiag.org/leveraging-risk-assessment-in-the-automotive-supply-chain

BMW가 개별 Leipzig·Regensburg·Spartanburg 공장에서 사용하는 우회 임계시간, 실제 라인정지 단가, 사용 API의 보정오차, 배차 승인 지연 분포는 **not found**. 위 사례를 특정 판의 실제 정책으로 복제하지 않는다.

### 8.2 규범의 한계

이번 조사에서 직접 관련된 실무 규범은 FHWA 교통정보 규정, EU 교통정보 규정과 DATEX II, WZDx/CWZ, GS1 EPCIS 등의 시간·교환 명세다. ISO, IEC, SEMI, VDA, VDI, ASTM, SAE에서 지연된 도로 통제 정보에 대한 자동차 인바운드 배차의 고정 최적 우회 임계시간을 명시한 원문은 **not found**. AIAG 자료에서 비상계획의 실무 필요성을 확인하였으나, AIAG/VDA의 비공개 평가 매뉴얼 전체를 읽거나 세부 요구사항 충족을 판정한 것은 아니다.

| 쟁점 | 연구/수학의 역할 | 확인된 실무 구현 관점 |
|---|---|---|
| 시간 의존 최단경로 | 도착시각에 따른 비용의 비교 | HERE 출발/도착 시각, 차량 옵션, notice |
| 조건부 개방 확률 | 불확실한 잔여시간 표현 | 관제·견인 단계별 기록, 벤더의 확정되지 않은 종료시각 |
| 최적 행동 | 기대 장부 및 위험 최소화 | TomTom 자동/수동/도달불가 전환, 승인·운전자 실행 |
| 물류 평가 | 주문 및 라인정지의 비용화 | EURO-LOG·project44 등 ETA/주문/재고 예외 관리 |
| 정보 신뢰성 | 관측 모형·검열 처리 | DATEX II 버전·시각, GS1 발생/기록 시각, 실제 수집 로그 |

출처: https://docs.here.com/routing/docs/routing-v8-time-dependent-routing ; https://docs.here.com/routing/docs/routing-v8-notice ; https://docs.tomtom.com/navigation/android/guides/navigation/continuous-replanning ; https://docs.datex2.eu/levels/mastering/situation/ ; https://ref.gs1.org/epcis/ObjectEvent ; https://www.eurolog.com/en/use-cases/real-time-control-in-supply-chain-at-bmw-group/ ; https://www.project44.com/industries/automotive/

## 9. 검증 설계: 경보 지연을 의도적으로 가하고 늦은 도착 꼬리로 반증

아래는 이번 자료를 기반으로 구성한 제안이며, 실제 TAKT 실행 결과가 아니다.

### 9.1 재생 입력과 지연축

물리 장애 테이프와 정보 테이프를 분리한다. 동일 외생 시드에서 공급·수요·사고 실제 위치/시각/지속시간을 고정하고, 관제/전송/승인 지연을 변화시킨다. 정책 결과로 발생하는 차량 대기열은 정책에 따라 달라지게 둔다. 기상 episode 단위의 다중 링크 장애를 포함한다.

| 시험 | 설정 예 | 값의 지위 |
|---|---|---|
| 발생 및 개방 완전 동시 통지 | 각 0틱 | 이상적 비교군, 실측 아님 |
| 확인 이후 정보 제공 지연 | 20틱 및 40틱 | 미국 §511.309의 10/20분 기준을 스트레스점으로 사용 |
| 채널 사이 상대 지연 | 6/28/32틱 | 3/14/16분 비교자료에 근거한 시험점, 절대 지연 추정 아님 |
| 수신→판단→승인→운전자 전달 | 실제 측정 예정, 또는 0/1/10틱 합성 | 실측 not found, 사용자 승인 전 운영 기본값 아님 |
| 폐쇄 통보와 개방 통보의 비대칭 | 양쪽 지연 별도 조합, 한쪽 누락 포함 | 관제 단계 차이에 기초한 합성 시험 |
| 분기 기한 | t_d+ell이 t_f 직전/동일/직후 | 경계값 검증 |
| 공사·기상 사전 통보 | 예고 후 연기/취소/실제 시작 | 예정과 실제 분리 검증 |
| 견인 단계와 장기 폐쇄 | NTP 전후 정보, 판 종료 이후 개방 | FDOT/GDOT 및 SCDOT 사례로 구조 검증 |
| 정정·역순·누락 | 같은 사건 버전 뒤바뀜, 오류 선언, 조회 실패 | 정보 인과성 시험 |

출처: https://www.ecfr.gov/current/title-23/chapter-I/subchapter-F/part-511/subpart-C/section-511.309 ; https://www.itskrs.its.dot.gov/2020-b01437 ; https://ops-dr.fhwa.dot.gov/publications/fhwahop20064/chap2.htm ; https://docs.tomtom.com/navigation/android/guides/navigation/continuous-replanning ; https://www.fdot.gov/docs/default-source/traffic/traf_incident/pdf/2010_2011AnnualRISCReportFINAL.pdf ; https://www.scdot.org/inside/SCDOTPress/2024/SCDOT-FHWA-Helene-Road-Update.html ; https://ref.gs1.org/epcis/ObjectEvent

실제 수신 이력이 있다면 실제 received_at을 보존하고 추가 지연을 별도 필드로 부여한다. 원천 보고의 의미나 version_at을 조작하지 않는다. 모든 피드의 지연 분포를 독립이라고 가정하지 않는다.

### 9.2 실험군 및 반증 계약

| 실험군 | 설명 |
|---|---|
| B | 현행 배차 정책, 동일 물리 장애 및 관측 지연 |
| U | 도달불가/차단일 때만 실행 가능한 우회 |
| M | 제안·비용 판정·승인·수신을 거치는 수동형 |
| A | 예외 위험과 합법성을 만족하는 자동형 |
| Z | 물리 상태 변화 순간 즉시 알림, 미래는 모름 |
| O | 미래 실제 개방을 아는 oracle; 진단용에 한정 |
| R | 재개방 즉시 정상 통행으로 회복시키는 잘못된 물리 가정; 반증 대조군 |

O와 Z의 차이는 미래 정보이고, Z와 B/M/A의 차이는 관측 지연이다. R은 물리 모형 자체를 변경하므로 지연 정책의 개선 효과로 해석하지 않는다. U/M/A의 이름은 벤더의 실제 내부 알고리즘을 재현한다는 의미가 아니다.

반증 1 — 미래 정보 누수: 두 사건 테이프의 시점 t까지 수신 정보, 실제 차량 상태, 배차 난수 상태가 완전히 같고 미래 개방시각만 다른 경우, t의 행동 및 예측은 같아야 한다. 다르면 정책이 미래 정답을 읽었거나 난수·상태가 누출된 것이다.

반증 2 — 경보 지연과 분기 기한: 같은 실제 장애에서 메시지만 늦춰 마지막 분기를 넘기게 한다. 동일한 우회가 계속 성공했다면 정보 수신이나 공간 상태가 무시된 것이다. 가능한 새 분기에서의 재계획은 허용하되 기존 제안의 소급 실행은 금지한다.

반증 3 — 즉시 회복: 실제 개방 후 대기열을 재생한 군과 즉시 자유류를 적용한 R군을 비교한다. 합성 큐의 보존식 위반은 즉시 실패이며, 독립 관측의 개방 이후 통행량·속도·도착 꼬리를 R군이 지속적으로 과소 재현하면 즉시 회복 가정을 기각한다. 실제 관측이 없으면 논리·합성 반증만 가능하며 현장 적합성 검증은 아직 미완료다.

반증 4 — 오래된 메시지 및 누락: 피드가 일시 사라지는 경우, 오래된 폐쇄 버전이 새 개방 버전 뒤에 들어오는 경우, 예정 endTime에 도달했으나 통제가 계속되는 경우를 삽입한다. 마지막 수신 메시지나 물리적 정답을 무조건 덮어쓰는지 검증한다.

### 9.3 현장에서 수집할 지표와 분모

| 지표 | 정의 또는 분모 | 판정 용도 |
|---|---|---|
| 경보 지연 | 실제 폐쇄→최초 수신, 실제 개방→최초 개방 수신을 각각 계측 | 분포 p50/p90/p95/p99, 누락률 |
| 실행 가능한 경보율 | 기한 내 합법적 우회 제안이 전달된 노출 운송 건수 / 전체 노출 운송 건수 | 수신되지 않은 건도 분모에 포함 |
| 제안 만료율 | 분기 전 실행되지 못한 만료 제안 수 / 전체 제안 수 | 승인·수신 지연 |
| 위험한 경로율 | 차량·통행·운전자 제약 위반 경로 실행 수 / 전체 실행 수 | 허용되지 않은 행동 0건을 검증 |
| 물리 정상화 시간 | 정상화 시각 − 실제 개방 시각 | 즉시 회복 가정 반증 |
| 도착 지연 | 실제 도착 − 사전 정의된 약속 도착 시각 | p90/p95/p99 및 꼬리 초과율 |
| 미도착 | 종료까지 도착하지 않은 수 | 검열 및 생존편향 방지 |
| 작업지시 결과 | 납기 도래 대상의 정시 종료율, 지각·미종료 수 | 현행 장부와 연결 |

분모가 0인 비율은 undefined로 기록한다. 모든 정책에서 같은 분모 정의를 사용하고 노출량 자체가 정책에 의해 변하는 지표는 조건부/무조건 결과를 함께 제시한다. 표본이 부족한 p99를 정밀한 수치로 확정하지 않는다.

### 9.4 유한 기간 비용의 검열

사용자 제공 장부에서 작업지시 j의 납기 d_j, 수량 q_j, 지각 단가 r_j(비용/수량/틱), 종료시각 C_j, 판 종료 H(틱)라 하면:

$$
J_{\mathrm{late,closed}}(H)
=\sum_{j:C_j\le H}q_j r_j(C_j-d_j)^+.
$$

미종료 작업지시를 판 종료 시점까지 지연된 것으로 보아 추가로 병렬 보고할 하한 보조지표는:

$$
J_{\mathrm{late,accrued}}(H)
=\sum_{j:d_j\le H}q_j r_j(\min(C_j,H)-d_j)^+,
\qquad C_j=\infty\quad\text{if unfinished}.
$$

이것은 사용자 장부에서 도출한 제안이며 공식 장부의 변경을 확정하지 않는다. 완료되지 않으면 원래 장부의 지각비가 발생하지 않는 구조가 정책 비교에서 지각 꼬리를 가릴 수 있으므로 보조 누적비용, 미종료 수, 도착시간 검열을 같이 보고한다.

프로젝트의 정시율 정의:

$$
OTIF=\frac{\#\{j:0\le d_j\le H,\ C_j\le d_j\}}
{\#\{j:0\le d_j\le H\}}.
$$

이는 사용자 정의의 작업지시 기준 정시율이다. 외부 공급망의 in-full 측정 규칙을 자동 적용한 지표가 아니다. 장부에는 기존의 라인정지비, 지각비, 트럭 임금·연료·감가, 재고유지비를 유지하며 경로 전환비 중 이미 계산된 비용은 중복 부과하지 않는다.

같은 시드의 정책별 비용 차이 Delta J_s=J_{A,s}-J_{B,s}, 정시율 차이 및 미도착 차이를 산출한다. 시드/판 단위의 짝지은 분석과 사건군별 결과를 분리한다. 현행 판정 계약의 허용 비용 변화·정시율 마진·불법 경로·blocked 작업지시 검증을 보존한다. 승인되지 않은 새로운 가중치·위험 허용기준을 확정하지 않는다.

## 10. 조사 한계, 미확인 및 적용 우선순위

- 기존 보고서는 읽었고 일반 연구의 수학적·자료 개요는 이번 실무 근거에 필요한 범위만 재사용했다.
- 두 seed 중 FHWA WZDx는 확인했다. NOAA 지정 ID=1000232 원문은 cache miss로 확인 실패했으며 bulk 자료 대조도 하지 못했다. 해당 사건 상세 not found.
- VDOT, GDOT, FDOT PDF는 검색 및 원문 텍스트에서 필요한 수치를 확인했으나 페이지 이미지 조회에 실패했다. 표/도표의 시각적 원문 대조가 완료되지 않았으므로 해당 숫자의 본격적인 모델 보정값 채택 전에 원본 PDF를 재확인해야 한다.
- EU 법령 직접 재열람과 ITE CWZ 페이지 접근에 제한이 있어 공식 검색 표시 및 관련 구현 문서로 확인했다. 제한된 전체 표준 전문을 검토한 것으로 표시하지 않았다.
- 실제 벤더 API 호출, WZDx 아카이브 대량 수집, 해당 공장의 배차기록 조사, TAKT 시뮬레이션 실행은 하지 않았다. 지역별 최적 우회 임계값, 사건별 절대 개방 경보 지연 및 검증된 hazard 계수는 not found.
- 경로 하드 게이트, 상태기계, 지연의 합성 시험점, 후회 수식, 보조 장부, 실험군은 우리 사례에 맞추어 본 조사자가 선택한 설계안이다. 규정이나 벤더의 내부 정책을 그대로 옮긴 것이 아니다.
- 우선순위 제안: P0 물리/관측 시간과 버전 분리 및 정보 누수 검증 → P1 차량 제약·분기·승인과 도착 꼬리 계측 → P2 실제 사건 로그 수집 및 지역별 hazard/지연 보정 → P3 정책의 동일 시드 평가. 실측 이전에는 고정 분 단위 임계값을 운영 레버 기본값으로 승격하지 않는다.

## 11. 우리 사례에서 바뀌는 것 → 출처

| 변경 권고 | 근거 원문 |
|---|---|
| 실제 발생, 확인, 발행, 수신, 개방을 각각 기록하고 10/20분은 확인 이후 스트레스 기준으로만 사용 | https://www.ecfr.gov/current/title-23/chapter-I/subchapter-F/part-511/subpart-C/section-511.309 ; https://ops-dr.fhwa.dot.gov/publications/fhwahop20064/chap2.htm |
| 버전·관측·유효기간·저장시각을 갖춘 내부 정보 계약으로 통합 | https://docs.datex2.eu/levels/mastering/situation/ ; https://ref.gs1.org/epcis/ObjectEvent |
| 모든 우회에 차량 제약 및 notice 검사, 분기 기한과 실제 수락을 적용 | https://docs.here.com/routing/docs/routing-v8-truck-routing ; https://docs.here.com/routing/docs/routing-v8-notice ; https://docs.tomtom.com/navigation/android/guides/navigation/continuous-replanning |
| 개방 위험은 사건 종류와 견인·작업 단계별로 보정하고 계약 목표를 실제 상한으로 사용하지 않음 | https://www.dot.ga.gov/DriveSmart/SafetyOperation/Documents/TIME/2026_Q1_Georgia_TIM_Program_Newsletter.pdf ; https://www.fdot.gov/docs/default-source/traffic/traf_incident/pdf/2010_2011AnnualRISCReportFINAL.pdf |
| 교통정보 채널별 상대 선행과 실제 절대 지연을 분리 | https://www.itskrs.its.dot.gov/2020-b01437 ; https://www.fhwa.dot.gov/innovation/everydaycounts/edcnews/20250421.cfm |
| WZDx/CWZ 스냅샷 및 수집시각을 저장하고, NOAA 사후 자료는 실시간 경보로 쓰지 않음 | https://data.transportation.gov/Roadways-and-Bridges/Work-Zone-Data-Feed-Registry/69qe-yiui ; https://github.com/usdot-its-jpo-data-portal/sandbox/blob/master/README.md ; https://www.ncei.noaa.gov/access/storm-events-database/faq |
| 기상 종료, 도로 개방, 정상화 분리 및 장기·다중 링크 장애를 재생 | https://www.scdot.org/inside/SCDOTPress/2024/SCDOT-FHWA-Helene-Road-Update.html ; https://ops.fhwa.dot.gov/publications/fhwahop15007/chapter1.htm |
| ETA뿐 아니라 작업지시/부품 부족 및 공장 손실로 우회 우선순위를 결정 | https://www.eurolog.com/en/use-cases/real-time-control-in-supply-chain-at-bmw-group/ ; https://www.project44.com/industries/automotive/ |
| 현지 검증 전 미국 수치를 다른 판의 운영 기본값으로 확정하지 않음 | https://www.vdot.virginia.gov/media/vdotvirginiagov/about/divisions/traffic-operations-division/2025-Operations-Performance-Annual-Report---acc091126.pdf ; https://eur-lex.europa.eu/eli/reg_del/2022/670 ; https://www.mlit.go.jp/road/bosai/bosai.html |
