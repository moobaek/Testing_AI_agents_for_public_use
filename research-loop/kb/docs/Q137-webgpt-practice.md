---
id: Q137-webgpt-practice
question_id: Q137
domain: logistics
source: webgpt-practice
title: 매트릭스 · 유연 생산의 부품 공급 동기화(2019 – 2026)
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — Claude 가 이웃 연구 갈래에서 뽑음(그록 탐색은 시간 초과)
---
# Q137 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q137 보완 연구 — 매트릭스·유연 생산에서 부품 공급을 동기화하는 실제 운영 방식과 표준, 벤더 구현 (2019–2026)

조사 기준일: 2026-11-29. 대상: 자동차 조립·부품 생산의 AGV/AMR, 자동 견인차(tugger train), 공장 간 JIT/JIS 운송과 그 연결 인터페이스. 범위: 현장 운영·표준·제품 문서·현장 계측 사례. 학술 논문은 실제 공장 자료 또는 현장 설계 수치가 있는 경우에 한하여 사용했다. 학술 최적화 기법의 일반론은 기존 Q137 일반 조사에 맡긴다.

선행 조사 확인: GitHub master의 research-loop/results/Q137/webgpt.md를 읽고 목차와 출처 URL 목록을 대조했다. 기존 보고서의 Filz 등의 MMS 비교, 통합 MILP·ALNS, 작업 준비 AND 제약, 축약 장부 및 일반 벤치마크 설명을 이 글의 본문으로 되풀이하지 않는다. 기존 문서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q137/webgpt.md . 이번 조사는 별도 출처를 우선 사용했다. 일반 웹 검색을 영어·독일어 용어(특히 Routenzug, Just-in-Sequence, transport control, call-off, delivery accuracy)로 수행했다. 체계적 전수조사는 아니다.

**근거의 종류**: [표준/권고]는 해당 기관이 정의한 범위와 규칙, [OEM]은 제조사 자체 공개 운영 사례, [벤더]는 공급업체 기능 설명, [현장 인터뷰]는 실무자 발언을 포함한 전문매체 보도, [현장 계측+모의]는 실제 입력 측정과 개선안 시뮬레이션을 구별한 논문, [제안]은 우리 판에 대한 설계·계산·실험 제안이다. 표준이 권고하는 메시지를 지원한다는 사실과 경제적 효과가 입증되었다는 사실은 서로 다르다. 독립적으로 확인되지 않은 성과, 수치 또는 접근 조건은 **not found**로 기록한다.

## 0. 핵심 결론: 공급 동기화는 하나의 배차 점수가 아니라, 약속과 실행과 소비를 연결하는 관리 절차다

현장에서 발견되는 중요한 구조는 생산 계획을 물류 요청으로 바꾸고, 확정 요청의 변경을 통제하고, 운송 상태와 실물 인수 및 실제 사용 가능 시점을 확인하고, 생산 진행에 맞춰 재계획하는 것이다. BMW Regensburg에는 이미 소형 부품용 자동 견인차와 대형 부품용 운반 로봇을 섞어 운영하는 중앙 제어가 있고, BMW의 공급자 측 SAP TACHO/JIS 사례에는 조립 진행 편차의 주기적 전달이 있다. 표준은 이러한 연결에 필요한 메시지·배송 성과 정의를 제공한다. 특정 경제 점수의 최적성이나 고정된 최적 시간창을 제시하지는 않는다. 근거: BMW Group (2024), https://www.press.bmwgroup.com/global/article/detail/T0445860EN/intelligently-connected-factory:-bmw-group-plant-regensburg-drives-digitalisation-and-automation-of-logistics-with-cloud-based-traffic-control-system?language=en ; SAP Automotive Consulting, https://www.sap.com/documents/2025/04/a8dd5043-027f-0010-bca6-c68f7e60039b.html ; Odette/AIAG (2020), https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf .

| 현장 근거 | 확인된 사실 | 우리 판에서 새로 바뀌는 점 |
|---|---|---|
| BMW Regensburg, 2024 [OEM] | 약 50대의 자동 견인차, 140대 초과 STR, 근무일당 약 10,000건의 부품 배송을 ATS로 제어 | 차량 종류와 배달요청 유형을 분리하고, 배송 긴급도와 배차 가능성을 함께 판단 |
| SAP BMW TACHO/JIS [벤더] | 생산 진행 편차와 순서 이탈 차량 수를 15분 주기로 공유한다고 설명 | 확정 공급시각과 실제 생산진도 추정치를 별도 필드로 관리 |
| BMW Spartanburg, 2023 [현장 인터뷰] | JIS 호출 시점 3–8시간 전, 가까운 JIS 공급자의 공장 내 재고 약 3시간 | 예보·확정 호출·공장·수송중·공급자 재고를 분리 |
| Odette/AIAG LK03 v2.01, 2020 [권고] | 배송 시간과 수량을 함께 측정하며, 기준 지점과 계약 시간창을 명시 | 작지 정시율과 부품 배송정확도를 별개 KPI로 운영 |
| VDA 5050 v3.0.0, 2026 [권고] | 확정된 실행 구간과 아직 해제되지 않은 계획 구간, 주문/상태 메시지를 구별 | 이미 시작한 운송과 수정 가능한 후보 경로를 분리 |
| Audi Ingolstadt, 2022 [OEM 파일럿] | 도어 패널 모듈 조립에서 약 20% 생산성 향상을 자체 발표 | 변경 가능한 생산 경로가 있을 때만 경로-공급 재계획 실험 |
| 공개 원시 운행·생산·비용 로그 | 동일 장부의 전후 비교 및 업계 공통 합격값 **not found** | 외부 효과율 복사가 아니라 사전등록된 짝 실험으로 판단 |

출처(위 표 행 순서): https://www.press.bmwgroup.com/global/article/detail/T0445860EN/intelligently-connected-factory:-bmw-group-plant-regensburg-drives-digitalisation-and-automation-of-logistics-with-cloud-based-traffic-control-system?language=en ; https://www.sap.com/documents/2025/04/a8dd5043-027f-0010-bca6-c68f7e60039b.html ; https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://www.vda.de/en/press/press-releases/2026/260421_PM_VDA_5050_EN ; https://www.audi-mediacenter.com/en/press-releases/modular-assembly-innovative-assembly-and-logistics-concept-on-the-verge-of-mass-production-14780 .

## 1. (a) 운영 정의: 무엇을 언제 알고 결정하는가

### 1.1 공장 간 물류와 공장 내 공급의 인계 경계

다음 세 개의 결정 계층을 구분하는 것이 이 보고서의 운영 정의다.

| 계층 | 결정 대상 | 현장 근거 |
|---|---|---|
| 생산·자재 계획 | 예정 생산량, 품목·모듈별 필요 수량, 순번, 공급 지점, 확정/예보 구분 | VDA 4984/4985; Odette ordering; SAP JIT |
| 운송 실행 | 공급 요청의 차량 할당, 묶음, 출발·경유·하역, 실행중 경로 유지, 예외 재배차 | BMW ATS; VDA 5050; openTCS |
| 인수·사용 | 출하 통지, 도착, 하역, 입고, 실제 공급 위치 적치, 사용·배치 착수, 예외 처리 | SAP EWM JIT/JIS; GS1 EPCIS; LK03 |

근거: https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 ; https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 ; https://www.odette.org/process/ordering ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/ff54bc99bb274f1fb4a087901860838c.html ; https://opentcs.org/docs/7/users-guide.html ; https://ref.gs1.org/epcis/ObjectEvent ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf .

우리 판은 공장 간 트럭망이므로 AGV의 제어 프로토콜이나 실내 동선·배터리 계수를 그대로 넣는 것이 목적이 아니다. 공장마다 자재 호출을 생성·확정하고, 운행 중 변경의 허용 범위가 정의되며, 재고가 실제 사용 가능해졌을 때 확인하는 계약을 가져온다. 내부 기준: 30초/틱, Leipzig 24,780틱, 8.6일가량, 공장·품목별 집계 재고, 작지 납기, 운전자·도크 제약. 출처: 사용자 질문 및 00-PROJECT-BRIEF.md (2026-11-28), 외부 공개 URL **not found**. 이 내부 문서의 관측은 잠정적이다.

### 1.2 JIT, JIS, Kanban, VMI를 구분해야 하는 이유

[산업 관행] Toyota의 생산부품 물류 원칙은 하류가 필요한 품목과 물량을 상류에서 필요한 시점에 가져오는 pull에 기반한다. 이는 JIT의 기본 목표이지 무재고 달성을 보장하는 공식이 아니다. Toyota 공식 역사자료(2019년 이전 원칙의 배경 자료): https://www.toyota-global.com/company/history_of_toyota/75years/data/automotive_business/production/logistics/production_parts/index.html . Odette는 일반 delivery schedule 외에 call-off, Kanban, Synchro 등을 구분한다: https://www.odette.org/process/ordering .

| 모드 | 수요 표현 | 현장 실무 제어 | 우리 판 매핑 [제안] |
|---|---|---|---|
| 계획 보충 | 예보 및 확정 물량, 필요시각 | 주기별 발주계획과 수송예약 | 공급자·상류 생산계획과 적재 후보 생성 |
| 소비 기반 JIT/Kanban | 소비 또는 보충 신호 | 용기·부품별 control cycle, 부족신호 | 집계 재고+확정 입고 기반 임계량과 호출 |
| 순서 기반 JIS | 차량/제품의 특정 순번·변형·부품 묶음 | 순서 호출, 키팅/시퀀싱, 생산진도 편차 전달 | 식별 가능한 순번 또는 부품군 예약이 존재할 때만 |
| VMI | 최소·최대 재고 조건 | 공급자가 재고 관리 | 계약이 정의된 별도 보충 실험 |
| 예외/긴급 | 공급 지연·수요 급변·고장 | 재계획, 안전 완충, 대응 | 합법적 대체 운행, 부족 원인 로그 |

근거: SAP Control Cycle 및 JIT Supply to Production, https://help.sap.com/docs/SAP_ERP/e4d7eb053c62465885b669e169116aa6/c95fbd534f22b44ce10000000a174cb4.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9832125c23154a179bfa1784cdc9577a/59fee5f094854b34805bf7d2ced614f1.html ; LK03 §2.1.7, https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf .

JIS와 차량의 정차 순서는 같은 개념이 아니다. 정차 순서는 운송의 방문 순서, JIS는 생산측에서 요구하는 부품·모듈의 순서다. 우리 판에 VIN, 용기/부품 일련번호, 특정 작지에 대한 배정 및 사용 순서가 없다면 진정한 개체 단위 JIS 준수율은 **not found/측정 불가**로 표시한다. 집계재고에서 가상 수량 배분으로 구한 순서 대용 지표는 별도 이름을 사용해야 한다. 실제 순서 배송의 필요성은 BMW Regensburg 사례 및 Škoda Kvasiny 사례에서 확인된다: https://www.press.bmwgroup.com/global/article/detail/T0445860EN/intelligently-connected-factory:-bmw-group-plant-regensburg-drives-digitalisation-and-automation-of-logistics-with-cloud-based-traffic-control-system?language=en ; https://www.skoda-storyboard.com/en/press-releases/robot-delivers-just-in-sequence-parts-directly-to-the-production-line-at-the-skoda-auto-plant-in-kvasiny/ .

### 1.3 정보 계약과 시각의 종류 [제안]

SAP JIT 호출 문서는 품목, 수량, 출발·목적 저장위치, 생산 공급 구역(PSA), 요구 일시를 열거한다. 외부 공급에서는 scheduling agreement, ASN, freight order, inbound delivery를 연결하며 EWM을 쓰는 경우 공급 구역에 적치 및 재고 이동 완료가 호출 완료의 조건이라고 설명한다. 출처: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9832125c23154a179bfa1784cdc9577a/59fee5f094854b34805bf7d2ced614f1.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/ff54bc99bb274f1fb4a087901860838c.html .

이를 공장 간 판에 옮긴 최소 레코드(새 스키마 제안, SAP 또는 VDA 필드명의 직역 아님):

| 레코드 | 필수 의미 |
|---|---|
| supply_request | request_id, version, source, destination, item_id, required_qty, unit, need_at, window_start/end, released_at, status, linked_work_order(있을 때) |
| dispatch_plan | plan_id, request_ids, vehicle_id, route, planned_departure/arrival, committed_prefix, plan_version |
| execution_event | event_id, event_time, observed_at, vehicle_id, request_id, event_type, qty, location, reason |
| receipt | request_id, gate_arrival, dock_start/end, receipt_posted, available_at, accepted_qty, discrepancy_reason |
| production_progress | plant_id, plan_version, planned_start, observed_progress, revised_need_at, observed_at |
| exception | code, severity, affected_requests, action, resolved_at |

시간 t의 정책은 observed_at ≤ t인 이벤트만 사용한다. event_time ≤ t라도 아직 통지되지 않았다면 정책에 제공하지 않는다. 이를 위해 다음을 분리한다.

$$
t_{\rm event}\le t_{\rm observed},\quad
\mathcal F_t=\{e:\ t_{\rm observed}(e)\le t\}.
$$

GS1 EPCIS의 eventTime과 recordTime은 사건 발생시각과 저장소 기록시각을 구별한다. 다만 우리 observed_at(정책에 보이는 시각)은 recordTime과 반드시 같지 않다. 통지 지연을 따로 모델링할 수 있다는 설계 근거로 쓴다. GS1 (2022, EPCIS 2.0; 2023, 구현 가이드): https://ref.gs1.org/standards/epcis/2.0.0/ ; https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ ; https://ref.gs1.org/epcis/ObjectEvent .

## 2. (b) 표준·권고·벤더 문서: 어느 부분에 실제 정식 정의가 있는가

### 2.1 표준 지형도 및 적용 한계

| 문서/발행처/연도 | 확인된 역할 | 적용하지 말아야 할 해석 | 접근 및 출처 |
|---|---|---|---|
| VDA 4984 v3.0 (2022), VDA 4985 v3.1 (2023) | EDIFACT를 사용하는 공급 일정 및 JIT 요청 데이터 전달 | 요청을 어떤 순서로 최적 배차하는지 규정한다고 해석 금지 | 공식 카탈로그 및 ZIP 안내. https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 ; https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 |
| Odette/JAIF JM01 DELFOR, JM02 DELJIT, version 2025 (2026-02 발행) | 글로벌 자동차 공급 예보/JIT 지시의 EDI 구현 지침 | forecast와 firm을 무차별적으로 확정 요청으로 바꾸면 안 됨 | 로그인/무료 등록 다운로드. https://www.odette.org/resources/ordering ; https://www.odette.org/resources/joint-automotive-industry-delivery-forecast-message-2-2-2 |
| Odette/AIAG LK03 v2.01 (2020-05) | 배송정확도와 예외 목록, 평가 규칙 | 작지 정시율이나 공장 최적 정책의 합격 기준과 동일시 금지 | 공개 PDF §2.1 및 부록 A. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| AIAG/Odette MMOG/LE v6 | 자재관리·SCM 역량의 자기평가 및 개선 | 특정 AGV 스케줄러의 성과인증 아님 | 다운로드/라이선스 조건 있음. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
| VDA/VDMA/KIT VDA 5050 v3.0.0 (2026-03) | 다종 이동로봇과 중앙 제어의 주문/상태 통신 | 충돌회피 안전인증 또는 생산 동기화 목표함수 표준이 아님 | 공식 무료 문서, MIT GitHub 저장소. https://www.vda.de/en/news/publications/publication/vda-5050 ; https://github.com/VDA5050/VDA5050/releases/tag/3.0.0 |
| VDI 5586 Blatt 2 (2022-07) | 공장 내부 견인차 시스템의 계획·규모 산정 | 본문을 구하지 못한 상태에서 상세 공식·최적 주기를 추정하지 않음 | 공개 초록, 유료 본문. https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-5586-blatt-2-routenzugsysteme-planung-und-dimensionierung |
| ISO 3691-4:2023 | 무인 산업용 차량 및 시스템 안전 요구·검증 | 도로 트럭의 운전시간 규제 또는 배차 알고리즘이 아님 | 공개 초록, 유료 표준. ISO/DIS 개정안은 개발 중. https://www.iso.org/standard/83545.html ; https://committee.iso.org/standard/88615.html |
| GS1 EPCIS/CBV 2.0 (2022/2023) | 다단계 공급망의 실물·업무 이벤트 기록 | 물류 상태 메시지를 재고의 물리적 진실로 무조건 간주하지 않음 | 공개 사양·가이드. https://ref.gs1.org/standards/epcis/2.0.0/ ; https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ |

ISO 3691-4:2023은 ISO 카탈로그 기준 2023년판 발행 상태이며 차기 DIS 3판은 2026년 9월 투표 종료 단계로 표시된다. 차기 초안을 현재 확정 표준으로 취급하지 않는다. VDA 5050 3.0 발표는 2026년 4월 VDA 보도자료에서 확인되며, 표준 버전 표기는 2026년 3월이다. https://www.vda.de/en/press/press-releases/2026/260421_PM_VDA_5050_EN .

SEMI·IEC·ASTM·SAE 중 자동차 공장 내부 AGV/견인차의 생산-부품 동기화 점수 또는 동일한 비용 최적화 기준을 직접 규정한 2019–2026년 문서는 이번 조사에서 **not found**. 인접 분야 안전·제어·통신 표준을 문제에 직접 적합하다고 임의 확대하지 않았다.

### 2.2 EDI: 예보와 확정 호출, 버전 관리

Odette의 주문 프로세스 설명에는 단기 확정 물량과 통상 6–12개월의 장기 예보를 함께 보내는 경우가 제시된다. 같은 기업 내에서도 확정 지시와 예보의 전달 방식이 다를 수 있다. 출처: https://www.odette.org/process/ordering . 이 6–12개월은 조달 계획 메시지의 예시 범위이지 AGV 배차 예측 길이가 아니다.

[제안] t 시점에 보이는 마지막 유효 호출 버전 v(t)를 따로 기록한다. 필요량을 forecast와 firm으로 구분한다.

$$
v_r(t)=\max\{v:\ {\rm publishedAt}_{rv}\le t,\ {\rm valid}_{rv}=1\}.
$$

여기서 r은 공급요청, v는 증가하는 버전 번호, publishedAt은 정책에 공개된 틱, valid는 취소되지 않은 유효 버전 여부다. 구현에서는 최신 버전이 명시적 취소일 경우 활성 요청 자체를 철회하도록 별도 tombstone 상태를 둔다. 취소를 필터링하여 이전 버전을 재활성화하지 않는다. 위 식은 활성 요청 안에서만 적용한다.

권고하는 용도는 firm에 대해서만 자원 예약 및 수행 약속을 만들고 forecast는 미동결 계획의 예비 후보에만 반영하는 것이다. 종료 직전의 재계획이 과거에 기록한 공급 목표를 덮어써 실적을 개선하는 행위는 금지한다. 최초 요구시각, 마지막 유효 약속, 실제 사용 가능 시각을 함께 보존한다. 근거의 범위: VDA 4984/4985의 메시지 구분 및 LK03의 유효 호출 기준. https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 ; https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf .

### 2.3 SAP에서 확인되는 실제 계산: consumption-based JIT

[벤더 정의] SAP S/4HANA의 summarized JIT calls (소비 기반) 문서에 따르면 호출시각을 $t_c$, 보충 리드타임을 $L$, 안전시간을 $h$라고 할 때 다음이다. 모든 시간은 같은 단위로 환산한다.

수동 생성:

$$
t_{\rm demand}=t_c+L,\qquad t_{\rm supply}=t_{\rm demand}.
$$

자동 생성:

$$
t_{\rm demand}=t_c+L+h,\qquad t_{\rm supply}=t_{\rm demand}-h.
$$

수동 생성에는 위 control cycle의 안전시간을 반영하지 않는다는 설명이 붙는다. 소비 기반 방식은 PSA 안전재고를 사용하며 planned order의 요구에 직접 기반하는 방식과 구별된다. 출처: SAP Help Portal, Summarized Just-In-Time (JIT) Calls – Consumption based Planning, https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/bdb5a4723e6d4f76a65b72f1081994a1.html .

이 식은 납기 역산의 보편 최적 공식이 아니라 SAP의 특정 호출 생성 규칙이다. 자동 생성에서 안전시간을 더한 뒤 공급시각에서 빼므로 동일 $t_c,L$이라면 공급시각은 여전히 $t_c+L$이다. 실질적인 조기 주문 효과가 있으려면 호출 트리거와 목표 요구시각의 의미가 함께 모델링되어야 한다.

SAP의 Plan Supply to Production 기능은 부족량을 표시하고 demand-driven 또는 consumption-based 자동 계획을 구분한다: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/1ea12f5bdce047618f0898a2665fe1b7.html?locale=en-US . Kanban Calculation은 순환 용기 수 또는 용기당 수량을 수요·파라미터로 계산한다: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/49d0972a760b4646918ce9fddb034d64/d25fbd534f22b44ce10000000a174cb4.html .

[제안] 간단한 보충 수량과 필요 용기 수의 비교 기준을 별도로 만든다. SAP가 이 식을 그대로 구현한다는 주장은 아니다.

$$
IP_i(t)=I_i(t)-R_i(t)+Q_i^{firm,in}(t)-B_i^{unreserved}(t)
$$

$$
N_i=\left\lceil \frac{\mu_i L_i+S_i}{q_i}\right\rceil,\qquad
Q_i^{call}(t)=q_i\left\lceil \frac{[N_i q_i-IP_i(t)]_+}{q_i}\right\rceil .
$$

| 기호 | 의미와 단위 |
|---|---|
| $I_i$ | 품목 i의 물리 재고, 개 |
| $R_i$ | 물리 재고 중 이미 다른 수요에 예약된 수량, 개 |
| $Q_i^{firm,in}$ | 해당 보충 주기에 귀속되어 중복되지 않은 미입고 확정 수량, 개 |
| $B_i^{unreserved}$ | 아직 예약되지 않은 미충족 확정 수요, 개 |
| $IP_i$ | 위 정의에 따른 재고 위치 대용값, 개 |
| $\mu_i$ | 관측·훈련 데이터에서 추정한 평균 소비율, 개/틱 |
| $L_i$ | 보충 신호부터 사용 가능 입고까지 리드타임, 틱 |
| $S_i$ | 안전수량, 개 |
| $q_i$ | 용기 또는 합법적 발주 단위, 개/용기 |
| $N_i$ | 계획 순환 용기 수, 용기 |
| $[x]_+$ | max(x,0) |

고정 소비율·리드타임의 단순 근사다. 예비 공급 수량이 실제 소비 가능 재고에 더해지는 것은 아니며, 수량 예약과 미충족량을 이중 차감하면 안 된다. ETA가 필요한 시점을 넘는 입고는 해당 필요시각의 가용량 예측에서 제외한다. 품목별 안전량 및 최적 용기 수의 실제 OEM 보편값은 **not found**. 자체 수요/리드타임 분포에서 정한다.

### 2.4 VDA 5050: 실행 중인 계획을 마음대로 바꾸지 않는 프로토콜

[권고] VDA 5050은 3.0에서 자율 이동로봇의 경로 공유 및 zone 개념을 확장했다. 주문의 node/edge는 실행 해제 여부를 가지고, 해제된 앞부분(base)과 미해제 뒷부분(horizon)으로 나뉜다. orderId와 orderUpdateId로 주문과 수정본을 구별한다. state, instantActions, connection, factsheet 등 통신 주제가 정의되어 있다. 출처: VDA/VDMA (2026), 공식 공지 https://www.vda.de/en/press/press-releases/2026/260421_PM_VDA_5050_EN ; 사양 §4.3, §6.1, §6.6, §6.10 https://github.com/VDA5050/VDA5050/blob/main/VDA5050_EN.md ; 버전 고정 https://github.com/VDA5050/VDA5050/releases/tag/3.0.0 .

[제안] 우리 도로 트럭의 재계획에서도 원리를 다음과 같이 차용한다.

$$
P_v(t)=P_v^{committed}(t)\mathbin{\Vert}P_v^{tentative}(t).
$$

$v$는 차량, $P$는 방문·서비스 시퀀스, $\Vert$는 연결이다. 실행이 시작된 부분은 일반적인 후보 갱신으로 수정하지 않으며, 나머지만 새로운 합법적 방문 순서로 교체한다. 도로 운송의 긴급 취소·정차·우회는 안전한 지점 및 실제 엔진 제약이 허용하는 별도 예외 전이다. AGV에서 정해진 해제 논리를 도로 안전의 법적 요건으로 인용하는 것은 부적절하다.

주문 수신, 실행 확인, 픽업, 도착, 하역·검수, 가용 입고를 단계별 상태로 분리한다. 중복 메시지는 idempotent하게 처리한다. 상태가 오래되어 관측되지 않으면 추정값과 확정값을 명시한다. 메시지의 지연·누락·재전송으로 인한 재고 또는 이중 주문 오류를 먼저 테스트한다. 스케줄러를 붙이기 전부터 가능한 검증이다.

### 2.5 실무 배차의 비교 기준: openTCS와 Open-RMF

Fraunhofer IML의 openTCS 사용자 문서 v7에는 차량·운송요청 선택을 위한 설정형 우선순위가 있다. 예로 주문의 age, deadline, deadline-at-risk, route cost와 차량의 idle/energy/route cost 등을 선택할 수 있다. 복수 운송요청을 한 차량의 순서로 묶는 order sequence도 제공한다. https://opentcs.org/docs/7/users-guide.html .

Open-RMF의 기술 안내는 dispatcher가 요청을 fleet adapter에 보내고 각 fleet이 추가 비용을 제안한 후 구성된 평가 규칙으로 선택하는 구조를 설명한다. https://osrf.github.io/ros2multirobotbook/task.html . 이는 공개된 구현 방식이지 실제 자동차 공장에 두 도구가 설치되었다는 증거가 아니다.

[제안] 기존 판의 복잡한 가치 점수에 대해 다음과 같은 실무형 비교군을 둔다. 도로 차량의 용량·운전·휴식·도크·적재 제약은 기존 검사기로 먼저 거른다.

$$
slack_r(t)=d_r-\widehat a_r(t),\qquad
risk_r(t)=\mathbf 1\{\widehat a_r(t)>d_r-h_r\}.
$$

$d_r$는 확정 공급 마감, $\widehat a_r$는 사용 가능한 시점의 ETA, $h_r$는 사전 정한 안전 여유(틱)이다. openTCS 원래 at-risk 설정과 같은 공식이라고 주장하지 않는다.

실행 후보를 lexicographic key로 정렬하는 제안:

$$
K(r,v)=(-risk_r,\ slack_r,\ \widehat c_{rv},\ releasedAt_r,\ r,\ v).
$$

$\widehat c_{rv}$는 추가 운행 비용 또는 시간 중 하나를 전 실험에서 고정하여 사용한다. 마지막 ID는 결정적 동점 처리용이다. 이 실무형 대조군의 목적은 다른 복잡한 모델이 반드시 넘어야 할 비교 기준을 제공하는 것이다. 긴급 호출만 추구하면 지속적으로 후순위가 되는 공급자가 발생할 수 있으므로 최대 대기, 유효 요청 잔량 및 후순위 기아를 계측한다. 가중치 또는 at-risk 안전 여유의 보편 최적값: **not found**.

### 2.6 견인차·AGV 규모 산정: 회전시간과 자원 포화

VDI 5586 Blatt 2의 공개 초록은 여러 하역/공급 지점을 경유하는 묶음 운반의 계획 및 dimensioning을 다룬다고 명시한다. 상세 유료 본문을 직접 확인하지 못했으므로 VDI 공식 산식은 **not found**. https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-5586-blatt-2-routenzugsysteme-planung-und-dimensionierung .

현장 설계 사례인 Kubasáková, Kubáňová, Benčo (2026), Sustainability 18(1), 538, https://doi.org/10.3390/su18010538 는 한 교대의 운행 소요시간/가용시간으로 saturation을 계산한다. 원 논문 식 (1), (2)의 차원을 일반화하면

$$
W=\sum_r n_r T_r,\qquad \rho_{\rm demand}=\frac{W}{A},\qquad
\rho_{\rm demand,\%}=100\rho_{\rm demand}.
$$

$T_r$는 투어 r의 한 회전 소요시간(분), $n_r$는 교대당 필요한 회수, $A$는 차량 한 대의 교대 가용시간(분), $W$는 필요한 차량-분이다. 초 단위 회전시간이라면 먼저 60으로 나눈다. 한 종류 차량이 모든 일을 수행할 수 있고 회전이 분할 가능한 이상적 근사에서는

$$
m_{\rm LB}=\left\lceil\frac{W}{A}\right\rceil .
$$

이 마지막 식은 우리 보고서의 필요 대수 하한이며 해당 표준의 의무 공식이 아니다. 대수별 가용시간이 다르면 $\sum_v A_v\ge W$를 확인한다. 병렬화 불가 경로, 서비스 시간창, 교대, 차량 자격, 충전/휴식, 도크, 혼잡, 고장까지 넣으면 단순 하한보다 실제 요구 대수가 커질 수 있다.

[제안] 판에서는 회전시간 $T_r=T_{\rm drive}+T_{\rm wait}+T_{\rm load}+T_{\rm unload}+T_{\rm return/reposition}+T_{\rm other}$로 서로 배타적인 상태를 합한다. 운전자 휴식 등 가용시간에서 이미 차감한 항목을 $T_{\rm other}$에 또 포함시키지 않는다. 수요 포화 $\rho_{\rm demand}$가 100%를 넘는 것은 요구량의 표현으로 가능하지만 실제 관측 이용률은 중복 집계하지 않는 한 100%를 넘지 않는다. 여유 대수의 채택 기준은 실제 장부 및 서비스 수준으로 판정한다.

## 3. 공급 동기화 지표 — 현장 기준과 우리 판의 지표를 섞지 않는다

### 3.1 Odette/AIAG의 배송 정확도: 실제 정의 [권고]

Odette/AIAG (2020), Key Performance Indicators for Automotive Supply Chain Management, LK03 v2.01, §2.1.3–2.1.7 및 Appendix A pp.20–23. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf . 원문 PDF의 p.20 산식과 p.21 예시를 화면으로도 대조했다.

이 KPI의 핵심은 약정된 품목·기간·수량의 일치 여부다. FCA/EXW 계약은 공급자 출하, DDP/DAP는 고객 도착 측정점을 사용할 수 있다. 무요구·무배송 기간은 평가에서 제외하며 과거 미충족을 뒤늦게 채우는 기간을 정상 배송으로 처리하지 않는다. 평가 시간창·허용 오차와 예외 조정은 계약 조건에 의존한다. 특정 순번 ID가 존재하면 이를 사용하는 별도 평가 사례가 부록에 제시된다.

[원문의 집계 정의를 수식화] $p$는 공급자 위치-고객 위치-품목의 조합, $k$는 측정 기간이다. $Q^*_{pk}$는 확정 목표 수량, $Q_{pk}$는 측정 지점의 실제 배송량, $B_{pk}$는 기간 시작시 누적 편차(개, 과잉 양수·부족 음수)이다. 평가 대상 집합을 $\mathcal M=\{(p,k): Q^*_{pk}>0\ {\rm or}\ Q_{pk}>0\}$로 두는 무허용오차 기본형:

$$
B_{p,k+1}=B_{pk}+Q_{pk}-Q^*_{pk},
$$

$$
g_{pk}=\mathbf1\{Q_{pk}=Q^*_{pk},\ {\rm windowOK}_{pk}=1,\ B_{pk}=0\},
$$

$$
DA=100\frac{\sum_{(p,k)\in\mathcal M}g_{pk}}{|\mathcal M|}.
$$

windowOK는 약정된 출하/인수 시간 조건을 만족했다는 지시변수다. 일별 합산 기준이면 해당 일에 물량이 포함되는지 확인하고, 별도 예약 시간창이면 정확한 시각을 사용한다. $\mathcal M=\emptyset$이면 NA, 초기 누적편차를 확인할 수 없으면 임의로 0으로 만들지 않는다. 실제 계약의 tolerance와 측정 대상 조정이 있다면 별도 구현 및 버전 기록이 필요하다. 위 식은 기본형의 본 보고서 표기이며 모든 VMI/순서 배송 옵션을 포괄하지 않는다.

원문 그림 6의 검산값: 품목1 2/4=50%, 품목2 1/3≈33%, 통합 3/7≈43%. 이 값은 계산 예시이지 산업 평균이 아니다. 두 품목의 퍼센트를 단순 평균하면 원래 집계와 다를 수 있다. 그림 7의 순번 ID 방식의 합계는 26건의 기간별 기대/수령 평가 중 12건 정상으로 약 46%이며, 미배송은 완료될 때까지 기간마다 불일치로 이어질 수 있다. 역시 실측 현장 성과가 아니다. 출처 동일 PDF, pp.21–23.

VMI에 대해서는 LK03 §2.1.7의 재고 범위 평가를 따로 둔다. 측정 시각 집합 $K$에서

$$
VMI_{\rm compliant}=100\frac{\sum_{k\in K}\mathbf1\{I^{min}_k\le I_k\le I^{max}_k\}}{|K|}.
$$

$I_k$는 약정 위치의 측정 재고(개)이며 최소/최대치도 동일 단위다. 이 방식은 시간·물량이 확정된 개별 배송 KPI와 다르다. **자동차 공통 DA 98%, 99% 등 합격 임계값은 not found**; 거래처 합의를 조사하거나 우리 판의 계약을 명시할 것.

### 3.2 우리 판에 추가할 5개 측정 지점 [제안]

$$
t_{\rm release}\rightarrow t_{\rm ship}\rightarrow
t_{\rm gate}\rightarrow t_{\rm unload}\rightarrow
t_{\rm available}\rightarrow t_{\rm consume}.
$$

배송정확도는 계약이 정한 출하/인수 지점에서 측정하고, 생산 동기화는 가용 입고 또는 실제 필요품 배정 완료 시점에서 측정한다. SAP EWM에서 JIT 호출의 마지막 완료가 공급구역 적치 후가 될 수 있다는 사실이 이러한 구분의 근거다. GS1 eventTime과 recordTime을 구별하는 것도 근거다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/ff54bc99bb274f1fb4a087901860838c.html ; https://ref.gs1.org/epcis/ObjectEvent .

| KPI | 제안 산식/분모 | 해석 |
|---|---|---|
| 계약 부품 배송정확도 DA | 위 LK03 기본형; 유효 품목-기간 쌍 | 도착 수량·시각 및 이전 편차 |
| 공급 가능 시간창 준수 | $100\sum_{r\in R_H}\mathbf1\{l_r\le A_r\le u_r,\ Q_r^{usable}\ge q_r\}/|R_H|$ | $R_H$는 마감이 판 안인 확정 호출; $A_r$는 필요한 전량을 쓸 수 있게 된 틱; 미충족은 0점 |
| 필요시각 기준 완전 공급률 | $100\sum_{b\in B_H}\mathbf1\{Q_{bi}^{alloc}(n_b)\ge r_{bi}\ \forall i\}/|B_H|$ | $B_H$는 사전에 기록한 필요시각이 판 안인 배치; 실제 완료 배치만 세지 않음 |
| JIS 준수 | $100N_{\rm correct}/N_{\rm expected}$ | 올바른 ID/품목/수량/약정 순서가 확인된 예정 슬롯 수; 개체·순번이 없다면 NA, 가상 배분으로 물리 JIS를 주장하지 않음 |
| 자재 정지 시간 | $\Delta t\sum_{p,t}\mathbf1\{demand_p\land free_p\land materialBlocked_p\}$ | 공장-분 또는 공장-초; 동시 부족 부품별로 같은 정지 틱 중복 합산 금지 |
| 작지 정시율 | $100\sum_{j:d_j\le H}\mathbf1\{C_j\le d_j\}/N_{due}$ | 사용자 정의에 따른 기존 OTIF. 판의 대상 작지 집합 고정, 미완료 실패 |

$l_r,u_r$는 공급요청의 하한·상한 시각(틱), $q_r$는 요청량(개), $Q^{usable}$는 수량 배정 규칙에 의한 실제 가용량(개), $r_{bi}$는 배치 b에 필요한 부품 i 수량(개), $n_b$는 결정 전에 봉인한 필요시각(틱), $Q^{alloc}$은 다른 배치와 중복되지 않게 예약한 양, $\Delta t$=0.5분/틱. 분모 0은 NA. 마지막 두 지표는 사용자 정의와 엔진 이벤트 순서를 보존한다. $N_{due}$는 판 안에서 납기가 도래하는 대상 작지 수, $C_j=\infty$는 미완료. 재고가 물리적으로 충분하지만 아직 품질검사/하역 완료가 안 됐다면 실제 사용 가능 정의에 따라 판정한다.

공급 가능 시간창, 완전 공급률, JIS 지표는 LK03과 SAP로부터 설계 방향을 얻은 우리 판의 제안이지 해당 기관의 모든 예외를 반영한 인증용 공식은 아니다. 기존 정시율과 분모가 다르므로 하나의 이름으로 합산하지 않는다. 실제 동기화와 생산 손실 연결에는 장부가 필요하다. 근거: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9832125c23154a179bfa1784cdc9577a/59fee5f094854b34805bf7d2ced614f1.html .

### 3.3 진행 편차, 조기와 지각, 정보 지연 [제안]

SAP BMW TACHO/JIS Delivery Monitor는 SWET(목표 입고시각) 대비 실제 생산 진행의 시간 차 및 순서 이탈 차량 수 전달을 설명한다. 이 문서를 단서로, 생산 시각과 물류 시각의 오차를 서로 분리한다. https://www.sap.com/documents/2025/04/a8dd5043-027f-0010-bca6-c68f7e60039b.html .

$$
e_b(t)=\widehat n_b(t)-n_b^{contract},\quad
s_r=\widehat A_r-\widehat n_r,\quad
E_r=[l_r-A_r]_+,\quad T_r=[A_r-u_r]_+ .
$$

$e_b$는 진행 편차, $s_r$는 예상 공급-필요시각 차, $E_r,T_r$는 실제 조기 및 지각(틱). $A_r$가 미확정·미도착이면 실제 조기/지각 완료값을 억지로 산출하지 않고 아래 종료 누적 지각 및 미완료 상태로 표시한다.

또한 관측 지연 $D^{obs}=t_{\rm observed}-t_{\rm event}$, 실행 확인 지연 $D^{ack}=t_{\rm ack}-t_{\rm sent}$를 따로 기록한다. 모든 타임스탬프를 30초 틱으로 정규화하지만 원본 사건 순서를 유지한다. 사전 등록할 비교: 실제 생산 진행편차를 알고 갱신하는 정책 vs 동일한 확정 요청을 갖되 갱신하지 않는 정책. 예보를 실제 미래 상태로 바꿔 읽는 것은 허용하지 않는다.

## 4. (c) 수치 근거: 실제 운영, 현장 측정, 모의 추정의 분리

### 4.1 OEM 및 산업 현장 보고

| 출처·연도·현장 | 숫자 및 무엇을 센 것인가 | 근거 성격/전이 조건 |
|---|---|---|
| BMW Group, PressClub, Regensburg (2024-10-29) | 자동 견인차 약 50대, STR 140대 초과, 약 10,000 배송/근무일; STR 운반 부품 최대 약 1t | OEM 운영 규모. 자동 견인차는 소형 부품, STR은 더 큰 부품을 취급. 중앙 ATS가 우선순위·경로·충전 등을 관리. 전후 비용효과 및 배송별 시간 분포 **not found**. |
| Audi AG, MediaCenter, Ingolstadt (2022-07-26) | 모듈 조립 파일럿 약 20% 생산성 증가라는 자체 발표 | 도어 패널 사전조립; 가변 공정 순서와 자재 제공 및 품질 검사 결합. AGV 단독 인과효과, 신뢰구간, 전후 원시 로그 **not found**. |
| Audi, Böllinger Höfe (2021 제품/생산 자료; 후속 지역 공식 자료) | 16→36 조립 사이클, 20대의 무인 운반차가 근무일당 총 약 23km 이동한다는 설명 | 차체 운반 및 혼류 조립 규모. 공급 부품 트럭의 거리·속도·서비스율로 전이 금지. |
| Škoda Auto, Vrchlabí (2020-07-13) | CNC 부품 자동 주문과 로봇 공급 | 자동 pull 신호의 실제 구현. 운송주기, 비용 개선율 **not found**. |
| Škoda Auto, Kvasiny (2020-09-29) | 2020년 7월부터 시동용 배터리의 조립 인접 JIS 피킹 적용 | 창고에서 하던 시퀀싱을 현장 인접으로 이동. 자동차 모델/품목군 변경에 대한 경계 사례. 일반 AGV 스케줄러의 경제효과 **not found**. |
| BMW Group, Leipzig (2026) | 휴머노이드가 부품을 시퀀싱 트롤리로 분류하고 자동 견인차/STR이 장착 지점으로 운반하도록 하는 적용 구상 | 공식 도입 설명. 실제 비교 생산성·가동률 **not found**. |

출처(표 순서): https://www.press.bmwgroup.com/global/article/detail/T0445860EN/intelligently-connected-factory:-bmw-group-plant-regensburg-drives-digitalisation-and-automation-of-logistics-with-cloud-based-traffic-control-system?language=en ; https://www.audi-mediacenter.com/en/press-releases/modular-assembly-innovative-assembly-and-logistics-concept-on-the-verge-of-mass-production-14780 ; https://www.audi.com/en/emotive-design-and-revolutionary-technologythe-audi-e-tron-gt-quattro-and-the-audi-rs-e-tron-gt-2021-13655/craftsmanship-meets-the-smart-factory-13792 ; https://www.audi.co.nz/en/stories/design/smart-craftsmanship/ ; https://www.skoda-storyboard.com/en/press-releases/skoda-auto-vrchlabi-plant-launches-automated-ordering-and-supply-of-parts-for-cnc-processing-lines/ ; https://www.skoda-storyboard.com/en/press-releases/robot-delivers-just-in-sequence-parts-directly-to-the-production-line-at-the-skoda-auto-plant-in-kvasiny/ ; https://www.bmwgroup.com/en/news/general/2026/humanoid-robot-in-leipzig.html .

Audi의 가변 작업 순서 파일럿은 부품 공급 및 제품 이동과 작업장 경로를 함께 관리하는 현장 근거다. 다만 우리 판에서는 공장의 생산 경로가 고정이라면 이를 임의로 변경하지 않는다. 20%는 우리 총비용 절감률도, 일반적인 물류 성과 범위도 아니다.

범위 이전의 Mladá Boleslav 참고: Škoda 2018-11-13 공개 자료에 소형 용기 저장능력 71,000개, 입·출고 각각 최대 580용기/h 및 JIS 공급이 있다. 2019–2026 범위 밖이므로 현재 실제 운행량이나 처리율로 편입하지 않는다. https://www.skoda-storyboard.com/en/press-releases/skoda-auto-opens-automatic-small-parts-warehouse-at-main-plant-in-mlada-boleslav/ .

### 4.2 공장 간 운송에 더 직접 관련된 수치: BMW Spartanburg 및 TACHO

Christopher Ludwig (2023-08-21), Automotive Logistics, 'Material mission impossible: digital control of BMW’s inbound logistics'. BMW 물류 관리 책임자 인터뷰를 포함한 전문지 현장 보고. https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 .

| 측정 또는 운영량 | 보도 수치 | 30초 틱으로 단순 환산 [산술] |
|---|---:|---:|
| JIS BOM 주문 계획의 범위 | 10일, 매일 갱신 | 28,800틱 범위, 2,880틱 갱신 |
| 특정 JIS 부품 호출-라인 공급 | 3–8시간 | 360–960틱 |
| 가까운 JIS 공급자 대상으로 공장 내 재고 | 약 3시간, 거리 약 30mi/50km 이내 | 360틱 상당 소비량 |
| 트럭 내 재고 | 약 1–2시간 소비량 | 120–240틱 상당 소비량 |
| 공급자 포함 JIS end-to-end coverage | 평균적으로 약 18시간 기대 | 2,160틱 상당 소비량 |
| 다른 JIT 공급자 거리 | 최대 약 500mi | 거리이므로 틱 직접 환산 금지 |
| JIT 당일 반입 | 최대 하루 소비량 | 2,880틱 상당 소비량 |

위 시간 및 거리는 모두 동일한 분모가 아니다. 3시간은 현장 커버리지, 3–8시간은 부품 호출에서 필요한 시점까지의 범위, 18시간은 공급망 여러 위치의 재고 커버리지 기대값이다. 단순 합산이나 공장 내 재고 18시간 설정은 금지한다. 실제 보도는 부품군별로 호출·시퀀싱 방식이 다르고, JIT의 경우 트레일러를 재고 위치로 활용한다는 점을 보여 준다. 공장 규모 및 수요율이 다른 판으로 시간창과 수량을 일괄 복사하지 않는다.

SAP Automotive Consulting Solution의 BMW TACHO/JIS Delivery Monitor 공개 페이지(사이트 문서 경로 2025/04; 문서 자체의 최초 발행연도 **not found**)는 15분마다 실제 생산진도의 편차와 순서 이탈 차량 수를 공급자에 전달한다고 설명한다. 환산하면 30틱이다. https://www.sap.com/documents/2025/04/a8dd5043-027f-0010-bca6-c68f7e60039b.html .

15분은 정보 갱신 주기이며 차량 배차 최적화 간격 또는 납기 허용오차 15분이라는 의미가 아니다. 우리 판의 약 8.6일 지평보다 10일 BOM 예보 범위가 더 길 수 있다는 점은 중요한 설계 차이: 시뮬레이션 끝 이후의 예보는 관측 가능한 입력일 경우에만 사용할 수 있으며 실제 미래 난수를 정책에 노출하지 않는다.

[제안] 소비율이 안정적인 품목에 대하여 다음의 시간 커버리지 대용값을 사용한다.

$$
Cov_i^{site}(t)=\frac{I_i^{usable}(t)}{\widehat\mu_i(t)},\qquad
Cov_i^{e2e}(t)=\frac{I_i^{site}+I_i^{transit}+I_i^{supplier}}{\widehat\mu_i(t)} .
$$

재고 단위 개, 예상 소비율 개/틱, 커버리지 틱. e2e 분자의 세 재고는 같은 부품/수요에 대해 중복되지 않도록 정의한다. 공급자 재고가 모두 해당 공장에 할당 가능하다고 가정하지 않는다. 소비율이 0이면 NA(양의 재고를 무한 커버리지로 출력해도 별도 코드), 고변동 수요에서는 현재 비율 대신 시변 누적 예측수요와 비교한다. 수송중 커버리지와 실제 현장 가용은 절대 혼합하지 않는다.

### 4.3 실제 운송 자료에 기반한 문헌: 현장 계측을 어떻게 사용했는가

**Florian Klug (2023, 온라인 최초 2022-11-24), Naval Research Logistics 70(2), 165–183, 'Synchronization and stability in automotive transportation networks'.** https://doi.org/10.1002/nav.22089 ; https://onlinelibrary.wiley.com/doi/10.1002/nav.22089 . 자동차 운송 실측 시계열을 바탕으로 한 분석에서 지역 JIS 공급자를 OEM 조립공장 50km 이내로 한정했고, 자료의 최소 확인 배송 간격은 19분, 시각 해상도는 분 단위다. 논문은 결합 진동자(Kuramoto 계열)로 주기·위상·지연을 분석한다. 이번 보고서는 수학 모형 일반론이 아니라 실측 운행 간격과 조건에 주목한다. 19분은 표본의 최소값이지 권고 주기가 아니다. 30초 틱에서는 38틱에 해당한다. 공개 원시 자료는 개인정보·윤리상 제약으로 제공되지 않으며 교신저자 요청 방식이라고 명시된다. 우리 비용/작지 OTIF에 대한 동일 비교 결과는 **not found**. 직접 전문 열기는 403으로 실패했고 출판사 색인 내용 및 초록·데이터 설명을 확인했다.

**Miriam Pekarčíková, Marek Kliment, Jana Kronová, Peter Trebuňa, Anton Hovana (2025), Applied Sciences 15(16), 9102, 'Simulation-Based Optimization of Material Supply in Automotive Production Using RTLS Data'.** https://doi.org/10.3390/app15169102 ; https://www.mdpi.com/2076-3417/15/16/9102 ; 서지 https://www.mdpi.com/2076-3417/15/16/9102/notes .

자동차용 댐퍼 관련 네 개 생산라인의 Kanban 공급에 두 견인차 세트(각 2–3 cage)가 쓰인 사례다. RTLS 및 시간연구를 이용해 적재, 하역, 스캔, 운행시간, 배송 무게 등을 계측했고 Tecnomatix Plant Simulation으로 개선안을 검토했다. 다음 수치는 표 1–3 및 §3.3의 공개 색인 본문에 있다. 직접 열기 제한(HTTP 429)으로 별도 원시 파일을 확인하지 못했다.

| 지표 | 실제 수집 상태 | 모의 개선안 또는 설계 목표 | 분류 |
|---|---:|---:|---|
| 견인차 충돌 건수/월 | 9 | 0 | 실제 관측 vs 모의안 |
| 생산능력, units/production line (표의 시간 분모 상세 **not found**) | 825 | 950; 계획 이상값 1200 | 실제와 모의 출력 비교 |
| 적재시간 | 평균 118.54분, SD 11.38분 | 평균 102.44분, SD 6.73분 | 실제 vs 모의 |
| 생산홀 견인차 체류/이동시간 (표 3) | <44분 | <20분 | 표의 상한 표기 비교, 평균으로 간주 금지 |
| Kanban 보충시간 (표 3) | <1.32분 | <2분 | 방향 해석 주의; 표 자체로 개선 확정 불가 |

출처: https://www.mdpi.com/2076-3417/15/16/9102 . 논문은 Kanban 보충시간 개선을 서술하지만 표의 상한 표현만으로 그 지표의 개선량을 계산할 수 없다. 실제 상태 대비 시뮬레이션 개선안이지 개선 후 독립 현장 실측이 아니다. 825→950의 단순 변화는 약 +15.15%이나 표의 생산량 집계기간 및 검증된 생산성 정의 없이 우리 장부 효과로 번역하지 않는다. 실제/모의 평균 적재시간 차이는 16.10분(약 13.58% 감소)의 산술 비교다. 실제 도입 후 장기 검증 수치 및 재현용 이벤트 원시 자료 **not found**. 논문은 CC BY 4.0, 데이터 이용가능성은 'No applicable'로 표시한다. https://creativecommons.org/licenses/by/4.0/ .

**Iveta Kubasáková, Jaroslava Kubáňová, Dominik Benčo (2026), Sustainability 18(1), 538, 'The Implementation of Automated Guided Vehicles to Logistics Processes in a Production Company—Case Study'.** https://doi.org/10.3390/su18010538 ; https://www.mdpi.com/2071-1050/18/1/538 . 현장 운반 작업을 대상으로 AGV 유형 및 대수의 포화 분석을 제시한다. 대표 계산은 다음과 같다(원문의 초 단위 회전시간을 그대로 사용; 나머지는 산술 환산).

| 사례 | 시간/회 | 교대 회수 | 가용시간 | 필요한 차량-분 | 포화율 |
|---|---:|---:|---:|---:|---:|
| Front Wall/Front Partition | 974.04초 | 26 | 440분 | 422.08 | 95.93% |
| Front Weight | 1447.02초 | 24 | 440분 | 578.81 | 131.55% |
| 별도 운반 사례 | 871.76초 | 28 | 440분 | 406.82 | 92.46% |

이는 선택된 운반과 AGV 배치의 설계상 요구 포화이지 독립 실측 차량 이용률이나 업계 목표값이 아니다. 92.46% 및 95.93%에서 고장·혼잡·시간창을 넣어도 한 대가 충분하다는 보장은 없고 131.55%에서는 한 대의 명목 가용시간 자체가 부족하다. 원문은 경우별 인력 및 차체 변경 조건도 지적한다. 본문 직접 열기는 429, 출판사 색인된 공식·수치 및 데이터 이용조건을 확인했다. 데이터는 논문에 포함되며 추가 문의는 저자에게 합리적 요청을 하도록 안내한다. 기계 판독 원시 이벤트 로그의 다운로드 **not found**.

### 4.4 수치의 전이 허용 범위 및 찾지 못한 값

| 값의 유형 | 사용할 수 있는 방식 | 사용하면 안 되는 방식 |
|---|---|---|
| 15분 진행 메시지 주기 | 정보 갱신의 스트레스 시험 점 | 모든 생산 현장의 최적 배차 틱 |
| 3–8시간 호출 범위 | JIS 유사 품목의 계획 지평 민감도 후보 | 모든 JIT·장거리 부품의 고정 리드타임 |
| 3시간/18시간 커버리지 | 위치별 재고를 분리한 보충 실험 참고 | 재고 합산 중복, 모든 품목에 동일 안전량 |
| 19분 관측 간격 | 지역 셔틀 실측 주기의 사례 | 자동차 공통 하한 또는 최적 시간창 |
| 92–132% 수준 포화 계산 사례 | 회전시간 기반 명목 필요대수 계산 검산 | AGV 또는 트럭 목표 이용률 범위 |
| OEM 파일럿 생산성 약 +20% | 가변 조립의 가능성 근거 | 운송 비용 -20%, OTIF +20%p 보장 |
| 실제 수집 상태 vs 개선 모의안 | 계측→보정→예측 검증 절차 | 개선 이후의 실제 공장 성과 |

수치 출처: https://www.sap.com/documents/2025/04/a8dd5043-027f-0010-bca6-c68f7e60039b.html ; https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 ; https://doi.org/10.1002/nav.22089 ; https://doi.org/10.3390/su18010538 ; https://www.audi-mediacenter.com/en/press-releases/modular-assembly-innovative-assembly-and-logistics-concept-on-the-verge-of-mass-production-14780 ; https://doi.org/10.3390/app15169102 .

**not found**: 해당 다섯 자동차 판에 대한 실측 자재 정지 비용 단가, 작지 지각 단가, 차량 주행/대기 시간 분포 및 대응하는 정지·납기 장부의 공개 전후 자료; 실제 시스템별 dispatch 우선순위 가중치, 예약 동결구간 길이, 특정 JIS 허용오차, 보편적인 안전재고 수준, AGV/tugger 동기화 업계 표준 합격률; Mikawa 및 Hyundai Asan의 직접 대응 2019–2026 배차·순서 공급 공개 원시 자료. 부족한 외부 수치는 보정하지 않고 내부 측정으로 돌린다.

## 5. (d) 공개 검증 자료, 구현, 접근 조건

기존 Q137이 학술 스케줄링·일반 라우팅 벤치마크를 조사했으므로 여기서는 현장 제어 및 이벤트 인터페이스의 회귀시험에 활용 가능한 자료를 추가한다.

| 자료 | 무엇을 받을 수 있는가 | 조건·한계 | URL |
|---|---|---|---|
| VDA5050 3.0.0 | 명세, JSON schema, 변경 이력 | MIT로 표시된 공개 repo; 공식 VDA 문서가 우선. 실제 운행 로그는 없음 | https://github.com/VDA5050/VDA5050 ; https://github.com/VDA5050/VDA5050/releases/tag/3.0.0 ; https://www.vda.de/en/news/publications/publication/vda-5050 |
| openTCS (Fraunhofer IML) | 차량·운송요청·경로·제어 커널, loopback 모의, 사용자/개발자 가이드 | 7.5.0(2026-08-17) 다운로드 확인. 소스 MIT, 원본 문서/자산 CC BY 4.0, 일부 구성 CC0 및 제3자 라이선스는 파일별 확인 | https://www.opentcs.org/en/download.html ; https://github.com/openTCS/opentcs/blob/master/README.adoc ; https://opentcs.org/docs/7/users-guide.html |
| Open-RMF | 다종 fleet adapter, task/dispatcher 인터페이스 | rmf_fleet_adapter ROS 패키지 Apache-2.0. 전체 의존 패키지 별도 확인. 자동차 공급망 성과 데이터는 아님 | https://index.ros.org/p/rmf_fleet_adapter/ ; https://osrf.github.io/ros2multirobotbook/task.html |
| LK03 부록 A | 배송 정확도 계산 예시, 순번별 예외 사례 | 공개 PDF, 산업 권고. 재배포 라이선스 **not found**; 구현 검산용으로 직접 계산 | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| Odette JM01/JM02 | 자동차 EDI implementation guideline | 무료 등록/로그인 필요; 다운로드 본문의 전체 필드·라이선스 **not found** | https://www.odette.org/resources/ordering |
| GS1 EPCIS 2.0 | 공개 이벤트 사양과 연결 데이터 모델·가이드 | 사양 사용; 데이터셋/실제 OEM 이벤트는 아님. 재배포 조건은 해당 문서 저작권 별도 확인 | https://ref.gs1.org/standards/epcis/2.0.0/ ; https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ ; https://ref.gs1.org/epcis/ObjectEvent |
| Klug (2023) 운송 자료 | 실제 운송 시계열에 관한 논문 | 원시 자료 교신저자 요청, 공개 다운로드 불가 | https://doi.org/10.1002/nav.22089 |
| Pekarčíková et al. (2025), Kubasáková et al. (2026) | 논문 내 계측·설계 수치 | 원시 기록 공개 파일 **not found**. 후자는 합리적 문의 가능 | https://doi.org/10.3390/app15169102 ; https://doi.org/10.3390/su18010538 |
| SAP JIT, BMW TACHO | 실제 제어 기능 설명 | 도움말·상담 문서 공개; 상용 제품, 생산 로직 소스·실운영 데이터 공개 **not found** | https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/bdb5a4723e6d4f76a65b72f1081994a1.html ; https://www.sap.com/documents/2025/04/a8dd5043-027f-0010-bca6-c68f7e60039b.html |

오픈소스 사용 우선순위는 전체 서버 설치보다 프로토콜 검증/작은 실행 샘플 → 배차 비교 기준 → 필요시에 어댑터 구현이다. 전체 차량 제어 프레임워크가 우리의 도로 물류를 그대로 재현한다고 주장하지 않는다. 이번 조사에서는 코드를 다운로드하여 빌드·실행하거나 실제 엔진과 연결하지 않았다.

## 6. (e) 재현 가능한 실무형 검증: 공급 호출과 실행 경계가 실제 효과를 내는가

여기서 제안하는 실험은 기존 Q137 일반 조사에 있는 배치 AND 제약/축약 장부 탐색 실험과 목적이 다르다. 현장형 호출, 갱신, 관측 지연, 실행 동결, 측정지점이 추가 가치가 있는지를 고립시킨다. 아래의 모든 파라미터는 **새 실험 설계 제안**이며 산업 표준의 의무값이 아니다. 내부 공식 판정 계약과 충돌하면 그 계약을 우선한다.

### 6.1 먼저 검산: 실제 구현 계약을 시험한다

| 테스트 | 입력(합성, 지정 단위) | 기대 결과 또는 무효화 조건 |
|---|---|---|
| T1 LK03 | 원문 그림 6의 품목-기간 입력을 직접 재구성 | 2/4, 1/3, 전체 3/7 재현. 무요구·무배송 기간 제외, 밀린 배송을 정상 처리하면 실패 |
| T2 입고 지점 | 요청 마감 20틱, gate=19, available=23, 수량 충족 | gate 기준 계약이면 정시일 수 있지만 실제 생산 공급은 3틱 늦음. 둘을 같게 세면 실패 |
| T3 분할 공급 | 요청량 10, 마감까지 6개, 이후 4개 | 전량 필요 조건에서는 마감 시 실패; 물량과 건수 지표를 구별 |
| T4 변경 메시지 | v0 목표 30, v1 목표 40, v1을 동일하게 재전송 | 새 요청 두 건을 만들지 않으며 과거 실적을 덮어쓰지 않음 |
| T5 취소 | 최신 메시지가 취소, 이전 버전은 활성 | 새 배차를 하지 않고 이전 버전이 되살아나면 실패 |
| T6 관측 지연 | 발생 10틱, 정책 통지 14틱 | 11틱 정책에서 미관측 사건 이용 금지 |
| T7 동결 | 차량이 이동 중이고 뒤에 미확정 정차 둘 | 앞부분은 유지하며 나머지 합법적 변경만 허용; 순간이동/중복 하역 금지 |
| T8 종료 | $H=10,d=5,q=2,k=1$, 정책 A는 9틱에 닫고 B는 미완료 | 원 장부 지각 8 vs 0, 누적 지각 8 vs 10. 미완료가 비용 절감만 만드는 판정을 차단 |
| T9 순서 식별 | 두 부품이 집계 재고로 합쳐져 개체 식별 상실 | 실제 JIS 정확도 NA; 가상 순서 대용 지표 명시 |
| T10 용량 | 가용 440분, 필요 578.81 차량-분 | 명목 하한 2대. 실제 가동률 131.55%라고 출력하면 실패 |
| T11 no-op | 공급 호출 및 KPI 계측만 추가, 기존 정책 변경 없음 | 기존 이벤트/비용 해시가 일치해야 함 |
| T12 예외 | 도크가 만석, 운전자가 휴식시간을 채워야 함, 우선 공급 요청 발생 | 제약을 건너뛰지 않고 안전하게 대기/대체; 신규 법 위반은 실패 |

T1 출처: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf . T10 입력 출처: https://doi.org/10.3390/su18010538 . T2–T7,T9의 구조적 근거: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/ff54bc99bb274f1fb4a087901860838c.html ; https://github.com/VDA5050/VDA5050/blob/main/VDA5050_EN.md ; https://ref.gs1.org/epcis/ObjectEvent . 나머지 값 및 판정은 자체 합성 시험이다.

### 6.2 정책 팔 (arm) 및 기준판

| 팔 | 내용 | 비교 의도 |
|---|---|---|
| P0 | 현재 배포된 tour bundle + replenishment ranking 정책 봉인 | 진짜 기준판 |
| P0-log | 같은 정책, 공급 호출/ETA/가용입고 및 KPI 계측만 추가 | 행동 불변성 |
| P1 | 소비 기반 고정 보충 주기 또는 기존 허용 주기 순회 + 부족량 호출 | 현장형 단순 대조군 |
| P2 | P1의 호출을 차량별 합법적 후보에 할당, ETA 기반 at-risk/마감 우선 및 경로비 동점 처리 | 실무형 설정 우선순위 효과 |
| P3 | P2 + 예보/확정 호출 분리, 진행 갱신에 따른 미확정 계획 재정렬 | 생산 정보 동기화의 증분 |
| P4 | P3 + 실행 동결 및 지연된 실제 상태 확인; 계획 변경 비용·운송 제약 점검 | 운영 가능성 및 상태 경계 효과 |
| P5 (별도) | P4에 기존 일반 보고서의 축약 장부/조합 후보 점수를 결합 | 현장형 P4에 비해 추가 알고리즘 가치가 있는지 |

P0와 P0-log의 해시가 불일치하면 경제 실험을 하지 않는다. P1~P4의 기존 법적·물리 제약은 동일하게 유지하며 일부 팔에서만 비현실적 실행 취소를 허용하지 않는다. P4의 실행 동결은 P2/P3에서 합법적으로 허용된 계획 변경 가운데 추가적인 운영 안정성 제약을 비교하는 의미다. 공장 간 판의 기존 엔진이 이미 제공하는 실행 동결은 모든 팔에서 유지한다. 모든 팔의 운송 가능한 품목, 실제 생산 경로, 도크, 차량 대수, 초기 재고, 수요, 비용 단가를 고정한다. 결과를 보고 좋은 팔만 고르는 방식은 금지한다.

공급요청의 생성 규칙은 공장·품목별 기존 필요수량을 이용하고, 필요에 따라 포장단위만 정의한다. 현재 엔진에 호출 레코드가 없더라도 계측으로 재구성한 가상 호출부터 사용한다. 물리 로트 ID를 생성한 것처럼 주장하지 않는다.

### 6.3 현장 수치를 참고한 민감도 및 홀드아웃

아래는 제안 실험 격자이며 실제 판 설정을 조사하여 확정하기 전까지 적용값이 아니다.

| 인자 | 훈련 단계 제안 | 현장 근거/주의 |
|---|---|---|
| 진행 정보 갱신 | 이벤트 기반, 30틱, 120틱 | 30틱은 SAP TACHO 15분 환산, 120틱은 스트레스용 선택값 |
| 예측 필요시각 범위 | 360틱, 960틱 및 해당 판 경로의 보정된 누적 리드타임 분위수 | Spartanburg JIS 3–8시간 참고; 장거리 수송에는 분포 보정 필요 |
| 커버리지 | 현장 재고 기준 0/360틱 상당량 또는 기존 재고의 합법적 가상 임계량 | 360틱은 가까운 JIS 공급자의 약 3시간 참고. 초기 물리 재고 변경과 보충 트리거 변경은 분리 |
| 상태 통지 지연 | 0틱, 2틱, 30틱의 합성 입력 | 시험값일 뿐 산업 통신 성능값 **not found** |
| 생산 진도 변경 | 기존 외생 변화 이벤트; 별도 합성 케이스에서 +30틱/-30틱 | 관측 시각 이후 반영. 값은 자체 스트레스 정의 |
| 안전시간/순회 간격 | 훈련판의 사용가능 ETA 오차와 차량 회전시간 분포로 선택 | 최적 안전시간 또는 일정한 투어 간격은 **not found** |

현장 수치 출처: https://www.sap.com/documents/2025/04/a8dd5043-027f-0010-bca6-c68f7e60039b.html ; https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 .

훈련판은 Leipzig/Regensburg 모델, 제안 seed 41001–41020, 사전 검증 동일 판 42001–42020. 최종 홀드아웃은 Spartanburg 모델의 이번 정책 튜닝에 사용하지 않은 판 설정과 43001–43030. 일반 조사에서 제안한 Škoda 홀드아웃과 별도의 현장형 비교를 위해 Spartanburg를 택했다. 이 값은 사전등록 후보 ID이며 실제 저장소의 seed 충돌·판 사용 이력은 확인하지 않았다. 이미 Spartanburg가 이번 정책의 튜닝에 사용되었다면 결과를 열기 전에 Mikawa/Asan/Škoda 중 미사용 판을 확정한다. Spartanburg 관련 공개 운영 수치는 메커니즘 선택의 참고일 뿐 홀드아웃 판의 출력 튜닝에 쓰지 않는다. 동일 seed라도 정책 난수와 외생 사건 스트림을 분리하고 가능한 한 사건 ID에 고정하여 비교한다. 30짝이 충분한 검정력을 보장한다는 주장은 하지 않는다.

제안 manifest:

~~~yaml
experiment: Q137-practice-sync
engine_commit: REQUIRED
board_hash: REQUIRED
ledger_version: REQUIRED
event_order_version: REQUIRED
request_schema_version: REQUIRED
observation_model_version: REQUIRED
policy_hash: REQUIRED
rng_stream_version: REQUIRED
tick_seconds: 30
horizon_ticks: BOARD_DEFAULT
baseline: DEPLOYED_POLICY_FROZEN
arms: [P0, P0-log, P1, P2, P3, P4]
train_board: LEIPZIG
train_seed_ids: "41001..41020"
validation_seed_ids: "42001..42020"
heldout_board: SPARTANBURG_UNTUNED_CONFIG
heldout_seed_ids: "43001..43030"
frozen_final_candidate: REQUIRED
measurement_boundary: AVAILABLE_AFTER_UNLOAD_OR_ENGINE_EQUIVALENT
delivery_accuracy_contract: REQUIRED
decision_budget: REQUIRED
judging_contract_hash: REQUIRED
~~~

### 6.4 실행 순서 및 추적 로그

~~~text
initialize paired arms with frozen board, external inputs and initial stock
for each decision event until H:
    expose only messages observed by current_tick
    validate request versions and deduplicate call-off/ASN events
    generate firm requirements from selected planning/consumption rule
    update tentative ETA/need times only when update is available
    retain committed transport and executed physical stock movements
    generate legal vehicle-tour candidates using the unchanged validator
    rank candidate according to frozen arm, record decision and timing
    on failure/timeout use predefined legal baseline fallback
    process actual shipment, gate, dock, unload, accepted and available events
    log material use, blocked production and work-order closure
at H:
    export all due work orders, open obligations and delivery periods
    compute original and accumulated tardiness, separate KPIs, constraint violations
    compare paired differences within board
~~~

최소 로그는 supply_request_id/version/created_at/observed_at/firm_or_forecast, item/qty/source/destination/need_at/window, dispatch_plan_id/committed_prefix/vehicle_id/route, event_time/observed_at, shipment/gate/unload/available timestamps, available_qty, allocation_rule_id, actual_start, actual_close, decision_runtime, fallback_reason, constraint_violation, request_revision_count, failed_delivery_reason이다.

모든 타임스탬프가 동일하고 기록 순서만 다를 때를 대비해 event_sequence와 event_order_version도 저장한다. 동일 seed의 서로 다른 팔에서 요청 생성량 자체가 달라지는 경우 DA를 단독 최종 승자 선정에 쓰지 않고, 공통 외생 작지와 사전에 기록한 필요 이벤트를 대상으로 한 지표도 계산한다. 호출을 줄여 분모를 줄이는 정책이 이기는 것을 막는다.

### 6.5 장부·정시율·진행 동기화의 판정

우리 내부 지각 장부의 종료 문제는 기존 Q137에도 지적되어 있다. 정책 비교에 영향을 주므로 새 실험에서도 간략히 정리한다. 내부 측정의 근거는 사용자 질문 및 00-PROJECT-BRIEF.md, 공개 URL **not found**. 아래 수식은 주어진 정의에서 계산한 진단이며 Odette 등 외부 표준이 정한 장부가 아니다.

$$
J_{\rm orig}=\sum_{p,t}c^{stop}_p \mathbf1\{blocked_{pt}\}
+\sum_{j:C_j\le H}k_jq_j[C_j-d_j]_++J_{\rm other}.
$$

$$
J_{\rm accrued}=J_{\rm orig}+
\sum_{j:C_j>H}k_jq_j[H-d_j]_+ .
$$

$C_j=\infty$는 미완료, $k_j$는 비용/(제품 개·틱), $q_j$는 작지 수량(제품 개), $d_j$와 $H$는 틱, $J_{\rm other}$는 차량·재고 등 기존 장부의 나머지 항목(비용단위)이다. $blocked_{pt}$는 엔진의 실제 정지 비용 과금 조건이다. 원 장부를 무단 수정하지 않고 두 버전을 함께 계산한다. 누적 지각은 종료까지 발생한 지각이고 종료 이후 완결 비용을 보장하지 않는다. 종료 미완료량 및 남은 부족품도 별도 표시한다.

동일 판·seed 짝 s마다 다음 차이를 산출한다.

$$
D_s^C=100(J_s^{P}-J_s^{P0})/J_s^{P0},\qquad
D_s^O=OTIF_s^{P}-OTIF_s^{P0}.
$$

비용은 상대 %, OTIF는 %p. $J^{P0}=0$이면 절대차 병기/비율 NA. 짝 평균과 95% CI, seed별 차이, 중위수 및 극단 사례를 병기한다. 신뢰구간은 독립 seed 짝의 차이에 대해 계산한다. 일반적인 짝 t CI의 공식 및 조건은 이미 일반 Q137에서 다루었으므로 반복하지 않는다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q137/webgpt.md . 기존 방법 근거(NIST, 기존 조사와 필요한 중복): https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm .

| 판정 항목 | 사전 제안(기존 사용자 승인 계약 우선) |
|---|---|
| 경제성 | 누적 보정 장부 기준 비용 상대차의 95% CI 상한 <0%, 또는 사전 계약된 허용 비용 한계 |
| 작지 정시율 | 95% CI 하한 ≥0%p, 또는 사전 계약된 비열등 마진 |
| 동기화 메커니즘 | 공통 필요 이벤트에 대한 가용 시간창/완전 공급률, 자재 정지 시간의 변화와 원인 로그 |
| 운영 제약 | 신규 법 위반, 음수 재고, 불가능한 차량/도크 할당, 신규 blocked 작지 0 |
| 상태 일관성 | T1~T12 통과, 통지 지연·중복·취소·동결·종료 오류 0 |
| 실행성 | 기준에 대해 동일 계산 예산, p50/p95/p99 실행시간 및 타임아웃/대체 정책 비율 보고 |
| 과잉 재고 | 공장/품목 및 수송중/현장 재고·초과재고, 과잉 조기공급 시간 및 비용 각각 보고 |

위 0%와 0%p는 보수적인 연구자 선택이며 외부 권고값이 아니다. 이미 비용/정시율 마진이 확정되어 있으면 해당 계약을 사전에 적용한다. 신뢰구간이 넓어 합격하지 못한 것은 개선 미입증으로 표시한다. 반대 방향 효과가 명확할 때만 악화 근거로 판정한다. 시험은 실제 실행하지 않았으며 현재 성과 수치 **not found**.

### 6.6 방법을 무효화하는 관측

- 회귀 반증: 동일 실행을 재현하지 못하거나, 과거 약속을 수정해 DA만 높이거나, 주문·입고 중복/미도착 재고 선반영이 발생하면 공급 동기화의 구현으로 인정하지 않는다.
- 정보 반증: 관측시각을 통제한 뒤 P3이 P2보다 시간창·재료 정지 또는 장부를 개선하지 못하면 생산 진행 갱신의 유효성이 해당 판에서 입증되지 않은 것이다. 결과를 보고 통지주기만 반복적으로 조정하지 않는다.
- 경제 반증: 배송정확도/정시율 상승에도 전체 장부가 명백히 악화하면 그 메커니즘은 서비스 개선으로만 보고 경제정책 채택은 거부한다.
- 순서 반증: 필요한 부품 수량은 충족하지만 실제 순번이 맞지 않거나 순번 자체를 확인할 수 없다면 JIS 성공이라고 부르지 않는다.
- 운영 반증: 실행 중 경로의 취소를 허용할 때만 이기거나 현실적 운송·도크 제약하에서 계산 제한을 자주 넘는다면 구현의 현실성 가설을 기각한다.
- 전이 반증: 훈련판에서 성공해도 동결된 Spartanburg 또는 사전 확정 대체 판에서 계약을 만족하지 못하면 다른 판으로의 보편 전이는 미입증이다.
- 종료 반증: 미완료 작지를 남겨 원 지각 장부만 낮춘 경우, 누적 보정 장부와 종료 잔여를 기준으로 채택 근거를 무효화한다.

현장형 제어의 설계 출처: https://opentcs.org/docs/7/users-guide.html ; https://www.sap.com/documents/2025/04/a8dd5043-027f-0010-bca6-c68f7e60039b.html ; https://github.com/VDA5050/VDA5050/blob/main/VDA5050_EN.md ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf . 구체적 반증 조건은 이번 연구의 제안이다.

## 7. 현장과 학술의 간극, 확인 한계

| 학술 문제에서 간편하게 둘 수 있는 조건 | 실제 제어에서 추가로 다뤄야 하는 것 | 근거/판단 |
|---|---|---|
| 모든 수요·납기가 미리 확정 | 예보/확정/수정/취소 및 전달 지연 | Odette/VDA 메시지, SAP TACHO: https://www.odette.org/process/ordering ; https://www.sap.com/documents/2025/04/a8dd5043-027f-0010-bca6-c68f7e60039b.html |
| 도착하면 즉시 사용 | gate, 하역, 검사, 적치 및 회계상 입고 경계 | SAP EWM: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/ff54bc99bb274f1fb4a087901860838c.html |
| 후보 계획을 언제나 바꿀 수 있음 | 이미 확정된 실행 구간, 예외 처리, 상태 확인 | VDA 5050: https://github.com/VDA5050/VDA5050/blob/main/VDA5050_EN.md |
| 전체 차량이 동일 | 차량 유형과 취급 품목·적재 조건, 교대/충전·차량 자격 | BMW ATS: https://www.press.bmwgroup.com/global/article/detail/T0445860EN/intelligently-connected-factory:-bmw-group-plant-regensburg-drives-digitalisation-and-automation-of-logistics-with-cloud-based-traffic-control-system?language=en |
| 실제 운영시간은 고정 상수 | 현장 관측·RTLS로 이동, 상하차, 스캔, 혼잡 등을 나눠 측정 | Pekarčíková et al. 2025: https://doi.org/10.3390/app15169102 |
| 납기율 하나로 서비스 표현 | 품목-기간 정확도, 순번 일치, 물리 가용, 생산 정시율을 분리 | LK03: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |

위 간극은 본 조사에서 확인한 운영 구조로부터의 비교이며 모든 학술 연구가 위 조건을 가정한다는 주장이 아니다. 공급 관련 표준 중 안전·통신·평가·자재관리 권고는 각기 다른 문제를 해결한다. 동일 표준군을 모두 채택하더라도 정책이 최적화되거나 법적 적합성이 보장되지 않는다.

접근 및 검증 한계: 일반 조사 파일을 읽었으며 본문 출력 길이 제한 때문에 전체 출처 목록과 목차를 별도 재조회하여 중복을 확인했다. LK03 원문 및 해당 부록 화면, BMW·Audi·Škoda·SAP의 공식 웹 설명과 공개된 VDA 5050 명세를 확인했다. 일부 SAP 페이지는 색인 본문만 읽을 수 있었고, MDPI 두 논문은 직접 열기 429, Klug 논문은 403으로 출판사 색인된 내용·서지 및 데이터 설명을 사용했다. openTCS v7 가이드 직접 열기 502, 공식 다운로드 및 색인 가이드로 확인했다. VDI/ISO의 상세 유료 본문과 Odette 등록이 필요한 구현 지침 전체는 미열람이다. 외부 사례의 수치를 제조사 독립 감사 결과로 검증하지 않았다. 외부 표준의 보편적인 정지·지각 단가와 성능 합격 범위는 **not found**. 자료 공개 여부와 실제 데이터의 접근/재배포 권한을 구별했다. 선택한 홀드아웃, 테스트 seed, 시간격자, 0% 판정 기준 및 제안 KPI는 사용자가 직접 승인한 값이 아니며 기존 판의 실제 코드·설정·실행으로 검증하지 않았다. Deep Research 도구를 사용하지 않았다.

## 8. 최종 권고 — 이번 관점이 우리 판에서 바꾸는 것 → 근거 URL

| 우리 판에 대한 권고 | 출처 |
|---|---|
| 부품 공급요청의 예보·확정·취소·수정 버전과 관측시각을 구분 | https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 ; https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 ; https://ref.gs1.org/epcis/ObjectEvent |
| ETA와 생산 필요시각을 별도로 갱신하고 생산 진행 편차 전달의 효과를 실험 | https://www.sap.com/documents/2025/04/a8dd5043-027f-0010-bca6-c68f7e60039b.html ; https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| 도착·하역·실제 가용 입고를 구분하고 LK03 부품 배송 정확도를 작지 OTIF와 별도로 검산 | https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/ff54bc99bb274f1fb4a087901860838c.html ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| 실무형 마감/위험/경로비 대조군을 먼저 세우고 이미 실행한 경로와 미확정 계획을 분리 | https://opentcs.org/docs/7/users-guide.html ; https://github.com/VDA5050/VDA5050/releases/tag/3.0.0 |
| 물리 재고와 수송중·공급자 재고를 분리하고 품목별 보충 주기를 측정 | https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/49d0972a760b4646918ce9fddb034d64/d25fbd534f22b44ce10000000a174cb4.html ; https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| 차량-시간 하한은 설계 검산에만 쓰고 적재/대기/도크 및 실제 자재 정지·비용을 함께 비교 | https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-5586-blatt-2-routenzugsysteme-planung-und-dimensionierung ; https://doi.org/10.3390/su18010538 ; https://doi.org/10.3390/app15169102 |
| OEM·벤더 수치를 성과 보증으로 삼지 말고 조건을 명시한 홀드아웃 짝 실험으로 검증 | https://www.audi-mediacenter.com/en/press-releases/modular-assembly-innovative-assembly-and-logistics-concept-on-the-verge-of-mass-production-14780 ; https://doi.org/10.1002/nav.22089 ; https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm |
