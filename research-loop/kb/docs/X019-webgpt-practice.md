---
id: X019-webgpt-practice
question_id: X019
domain: simulation-evaluation
source: webgpt-practice
title: 객체 중심 물류 사건 계측
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #19 — 작지·트럭·하역 사건을 한 사건표에서 연결해 상류 배송 감소가 어느 대기에서 비롯됐는지 중복 없이 계측해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X019 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X019 후속 연구 보고서 — 자동차 인바운드 물류의 다객체 계측을 현장 표준과 운영 관행으로 검증하기

- 조사일: 2026-11-28
- 대상: TAKT 자동차 인바운드 물류 판, 물류 진단용 거꾸로 그래프, 연구 지식베이스
- 판정: **표준 기반 계측 및 대조 검증을 조건부 채택. 객체 중심 형식만으로 실제 차단의 원인 식별 또는 정책 효과가 개선된다고 판정하지 않는다.**
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X019/webgpt.md (master, 읽기 당시 blob SHA 9cc1ea13d4f74f5595ccc3e4f05ff28084a0c571). 기존 보고서의 출처 목록과 데이터·수식·사례·시험·평가 설계를 대조했다.
- 방법: 일반 웹 검색으로 자동차 산업 협회 원문, OEM EDI 지침, ERP/TMS 및 프로세스 마이닝 공식 도움말, 공공 항만 통계, 벤더 사례, 데이터 저장소를 조사했다. 소형 합성 상태 판을 Python으로 계산했다. Deep Research 미사용. 실제 TAKT 엔진 계측, 데이터 파일 다운로드·전수 실행, 상용 도구 계약/구동은 수행하지 않았다.
- 이 보고서는 기존의 OPerA/Petri net/정렬 알고리즘 중심 문헌 조사를 반복하지 않는다. 시드 논문과 OCEL 형식은 공통 접점으로만 사용하고, 새로운 산업 근거를 우선한다.

## 0. 핵심 발견: 현장이 이미 분리하는 네 가지 질문

자동차 공급망에서는 (1) 약속된 품목·수량·시간에 납품했는지, (2) 운송 실행 중 지연과 예외를 언제 통보했는지, (3) 실제 생산에 부품 부족이 영향을 주었는지, (4) 물류 서비스의 용량과 품질은 어떠했는지를 서로 다른 관리 대상으로 취급한다. 특히 Odette/AIAG의 자동차 공급망 KPI 추천문서 LK03은 납품 정확도와 생산 차질을 별도 항목으로 다룬다. SAP의 운송 주문 이벤트 API와 생산 주문 자재 가용성 검사도 운송 정차의 실적과 생산 자재 부족을 다른 기록으로 관리한다.

근거: Odette International·AIAG, 2020, Key Performance Indicators for Automotive Supply Chain Management, LK03 v2.01, §§1.3, 2.1, 2.4, 3.1, https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; SAP, Report Freight Order Event, S/4HANA Cloud Help, https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/88c1b15be15d4ecaa51e3442ad77b5ac.html ; SAP, Availability Check, https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/e9f1c0b7a068415b9359e3023d3cc9d6.html .

**우리에게 바뀌는 점:** OCEL을 먼저 도입해 자동으로 원인을 발견하겠다는 순서 대신, 산업 현장의 측정 경계와 업무 약속을 먼저 정하고, 이를 보존하는 다객체 원장을 만든 다음, 단순·개선 평탄화와 객체 중심 분석을 동일 정답에 대조한다. 현장 KPI는 해석의 기준이지 기존 비용 장부의 대체물이 아니다.

| 구분 | 확신 수준 | 이번 보고서의 판단 |
|---|---|---|
| 확립된 정의 | 공개 원문·명세 | LK03의 납품 정확도, LK02의 도착 정밀도, ERP 운송 실적 필드, OCEL 다객체 교환 |
| 공통 실무/추천 관행 | 협회·OEM 지침, 공식 제품 기능 | EDI/ASN·예약·실적·예외를 분리, 고유 업무 키, 재고 가용성 확인, KPI 합의와 정정 |
| 특정 현장 관측 | 항만 당국·협회·정부 및 사례 | 운송 대기와 화물 체류의 경계 차이, 조달 승인 개선 수치 |
| 논쟁적·미확립 | 상용 고객 사례와 방법 간 비교 | OCPM 자체의 인과 효과, 현장 일반화된 시간 절감률, 차단 분류 정확도 향상 |
| 본 연구 제안 | 프로젝트 맞춤 | 가용성 predicate 원장, 계측 비간섭, SQL 대조군, 정답 보존 조건 |
| not found | 미확인 | 실제 TAKT 계측 결과, 상용 도구의 차단 정답 비교, 표준화된 진단 개선률과 최소 시드 수 |

프로젝트 전제: 내부 00-PROJECT-BRIEF.md(2026-11-28, 5–16, 18–24행), 공개 URL not found. 30초/tick, Leipzig 실행 24,780 tick(약 8.6일), 작업 지시(작지)는 release/quantity/due를 가지며, 배치 시작에는 수요·라인 가용·필요 부품 전체의 재고가 필요하다. 재고는 (plant,item) 합산 계정으로 입고 후 lot identity가 없다. 비용 장부, OTIF, 법적 운행 제약, 외부 수요는 그대로 둔다. 내부 문서 요약은 선행 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X019/webgpt.md 에도 명시되어 있다. 내부 측정값은 잠정값이다.

## 1. 산업 표준의 적용 범위 — 무엇을 준수하고 무엇을 새로 정해야 하는가

### 1.1 표준·협회·OEM의 역할 구별

| 문서/저자·기관·연도·발행처 | 확인 범위와 현장 기능 | TAKT에 반영할 것 | 근거 URL |
|---|---|---|---|
| Odette/AIAG, 2020, LK03 v2.01, 자동차 공급망 KPI 추천 | 공개 본문 §§2.1–2.4, 3.1, Appendix A 및 페이지 이미지 확인 | 품목×약속기간별 납품 정확도와 ASN 예외, 일정변경·미완성·생산정지 분리 | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| Odette, 2007, LK02 v1.0, 운송·LSP KPI | §§3.1–3.6 본문, p.9 이미지 확인 | 합의 시간창 내 도착, 예외 통보, 적재율, 재고 차이; 분모와 계약 상대 고정 | https://www.odette.org/uploads/resources/document/LK02_Key_Performance_Indicators_for_LSPs.pdf |
| Odette/AIAG, MMOG/LE v6, 협회 공식 소개(페이지 발행일 not found) | 공급망 역량 자체평가, 개선 및 교육 도구 | 진단 운영의 책임·통제·개선 증거를 남김; 평가 체크리스트를 OCPM 알고리즘으로 간주 금지 | https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
| Odette, 2021, OA02 v1.0, Automotive Supply Chain API for Transport Track & Trace | 공식 소개·발행 안내, 기존 EDI에 REST API 보완, 용량 예약과 운송 추적 | 배차 계획·예약·운송 상태의 객체와 변경 이력을 분리 | https://www.odette.org/resources/inbound-transport-track-trace-api ; https://www.odette.org/news/story/publication-of-automotive-supply-chain-api-for-transport-t-t |
| Odette, 2020, OT10 v1.0, Managing Inbound Transport with Mobile Apps | 공식 카탈로그, 공장 YMS와 운송사 TMS의 정보 교환 | 게이트 도착·야드·정차·도크 가용성을 별도 관측 | https://www.odette.org/resources/api |
| Odette, OM41 Transport Status Report, 협회 안내(페이지 발행일 not found) | EDIFACT IFTSTA 기반 운송수단 또는 적재물의 운송 진행 상태 | 하나의 운송 이벤트가 복수 업무 객체에 관계할 수 있게 함 | https://www.odette.org/news/story/publication-of-iftsta-message |
| Volkswagen AG, VDA 4987 T2 Global DESADV, VDA 3.0/VW 4.0, 2022-11-28 인쇄판; VW 공급사 페이지에 2025-03-31 판 표시 | OEM별 EDI 적용 안내와 문서 목록, PDF 텍스트 확인; 화면 재열기 제한 | ASN 발송과 실제 출발·입고를 동일시하지 않고 계약과 버전 보존 | https://www.vwgroupsupply.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/lieferscheindaten/vda_4987___global_desadv/VDA4987T2GlobalDESADV_VDA3.0_VW4.0_EN.pdf ; https://www.vwgroup-supply.com/one-kbp-pub/en/kbp_public/information/communication_1/elelctronic_data_interchange__edi__neu/basicpage_for_general_pages__html_37.html |
| GS1 AISBL, 2022, EPCIS 2.0, Ratified Jun 2022 및 CBV 데이터 모델 | 공급망 이벤트와 발생/기록 시각, 객체 및 품목군 수량 표현 | 외부 이벤트는 source event ID로 대조; 수량 계정과 실제 식별 가능한 객체만 연계 | https://ref.gs1.org/standards/epcis/2.0.0/ ; https://ref.gs1.org/epcis/ObjectEvent |
| DCSA, Track & Trace, 공식 표준 및 참조 사이트(페이지 발행일 not found) | 컨테이너 물류 추적의 상호운용성 | shipment/transport/equipment 시점 및 계획·예상·실적 구분; 자동차 운송 자체의 법적 표준으로 전용하지 않음 | https://dcsa.org/standards/track-and-trace ; 선사 구현 예 https://api.pilship.com/?productId=91 |
| ISO, 2014, ISO 22400-1/-2, MOM KPI | 공식 초록: KPI 구성, 단위, 시간 거동 및 적용 대상 | KPI 카드를 단위·분모·경계·적용 레벨과 함께 작성 | https://www.iso.org/standard/56847.html ; https://www.iso.org/standard/54497.html |
| ISO, ISO 23247 시리즈 및 2026년 Part 5/6 | 공식 초록·공개 소개: 제조 디지털 트윈, 디지털 스레드 및 조합 | 관측 가능한 요소와 서로 다른 시스템의 상태 연결; OCPM 직접 의무는 아님 | https://www.iso.org/standard/87426.html ; https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/74/87425.html |
| IEEE, 2023, IEEE 1849-2023 XES | 공식 표준 설명, 이벤트 로그/스트림 교환 | 단일 case 뷰와의 비교·교환; OCEL과 같다고 취급하지 않음 | https://standards.ieee.org/ieee/1849/10907/ |
| OCEL 연구자 컨소시엄/RWTH, 2023/2024 명세 및 공식 형식 문서 | XML/JSON/SQLite 및 2.1의 CSV/Parquet | 다객체 원장 교환 어댑터; 원장 불변성은 별도 시험 | https://www.ocel-standard.org/specification/overview/ ; https://www.ocel-standard.org/2.0/ocel20_specification.pdf |

여기서 LK03/LK02/OA02는 산업 추천문서이고, OEM 적용 안내는 특정 거래 조건이며, ISO·IEEE 표준은 별도의 정식 표준이다. 서로를 같은 인증 근거로 부르지 않는다. ISO 22400-2의 개정안은 조사 시 공식 카탈로그상 승인 단계로 기존 2014판을 대체할 예정이며 새 판을 발행 완료로 간주하지 않았다: https://www.iso.org/standard/87563.html . ISO/IEC·SEMI·VDA·VDI·ASTM·SAE에서 **truck, tour, stop, order, stock account를 함께 쓰는 OCPM 차단 분류 알고리즘, 합류·분기 중복 제거의 통일 공식, 차량·도크 경합의 공통 시간 임계치**를 의무 규정한 자료: **not found**. 유료 ISO/IEEE 전문과 로그인 필요 자동차 기술 부속서는 전부 확보하지 못했으므로 세부 조항의 부재를 단정하지 않는다. 반도체 설비 표준을 자동차 인바운드 KPI에 강제로 적용하지 않는다.

### 1.2 자동차 실무에서 무엇이 "정시"인가: LK03을 원래대로 적용하는 경우

LK03 §2.1은 측정 지점을 상업적 합의/Incoterms와 연결한다. FCA/EXW 예는 출하, DAP/DDP 예는 도착을 기준으로 하며 실수량 검증·정정 가능성을 둔다. 요청량과 시각은 유효한 발주/release를 기준으로 평가하고, 일정·수량이 없는 무거래 기간은 분모에서 제외하는 예시가 있다. 이전 기간의 미납을 이번 기간에 따라잡아도 이번 기간을 정확 납품으로 바꾸지 않는 규칙이 있다. VMI는 합의 재고 min/max 범위를 점검하는 별도 방식이다. 출처: Odette/AIAG, 2020, LK03 §2.1.3–2.1.7, Appendix A, https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf .

일반 firm quantity/time 형태를 단순화하여 표기하면(기호는 본 보고서가 정의):

- i = 합의된 공급처·수취처의 품목; w = 합의된 delivery window(시간·교대·일 등); q* = 마지막 유효 요청 수량; q = 실제 수량(동일 품목의 동일 단위); b(i,w−1) = 이전 기간 누적 과납/미납(부호 있는 수량).
- U = 평가 계약상 측정 대상 (i,w) 집합. q*=0이고 실제 납품도 없으면 해당 기간은 기본 예에서 제외한다. 정정·계약 예외는 별도 판정한다.
- a(i,w)=1{수량 일치 AND 합의 시각 충족 AND 이전 과납/미납 없음}; 그 외 0.

$$DA=100\,\frac{\sum_{(i,w)\in U}a(i,w)}{|U|}\quad[\%].$$

원문의 Appendix A Figure 6 예는 두 품목 합계에서 정확 기간 3/측정 대상 7=약 43%를 제시한다. 품목 1은 2/4, 품목 2는 1/3이다. 품목 비율의 단순 평균 41.67%와 분모 합산 42.86%는 다르다(본 보고서 계산). 이 수치는 규칙 예시이지 특정 공장의 실적이나 43% 허용 목표가 아니다. 근거: LK03 p.21 Figure 6 원문 이미지, 위 URL.

프로젝트 OTIF는 판 종료 H까지 due가 도래한 작지 중 due까지 close된 비율로 유지한다.

$$OTIF_{TAKT}=100\,\frac{|\{o:due_o\in[0,H],close_o\le due_o\}|}{|\{o:due_o\in[0,H]\}|}.$$

경계 포함 규칙은 기존 코드에 맞춰 고정한다. 아직 close가 없는 작지는 분모 요건을 충족하면 실패로 남는다. LK03 DA, 운송 도착률, TAKT OTIF는 각각 품목-기간, 운송 건, 작지라는 다른 분모를 갖는다. 서로 대체하거나 평균하지 않는다. 내부 OTIF 정의 출처: 00-PROJECT-BRIEF.md 15행(공개 URL not found); 외부 비교 근거 LK03 위 URL.

### 1.3 납품 지연과 생산 차질은 이미 별개 항목이다

LK03 §2.4에는 생산 일정 변경, 생산 흐름 보류/미완성, 생산 정지의 구별이 있고, 부품 부족으로 생산할 수 없는 상황을 정지로 정의한다. 이는 납품 KPI가 악화되어도 라인이 반드시 멈추는 것은 아니라는 구분을 실무적으로 지원한다. 또한 §3.1은 당사자에게 개별 이상을 통보하고 측정 오류에 대한 정정/이의 절차를 마련하도록 권고한다. 근거: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf , pp.14–17. 우리 판의 정지비용률, 차단 tick 또는 특정 supplier에게 비용을 전액 배정하는 규칙을 LK03에서 찾지 못했다(not found).

TAKT에는 원래 장부에서 청구된 정지 여부와 별도로 shortage exposure, selected-order material block, plant production stop을 관측값으로 남긴다. 단순한 품목 부족 상태나 도크 대기가 곧 생산 정지라는 해석은 금지한다. 한 주문이 막혀도 정책이 다른 주문을 시작하면 공장 전체 생산 정지와 동일하지 않다. 실제 장부 predicate가 별도로 존재하므로 계측에서 추정하지 않고 그대로 읽는다.

## 2. 벤더 문서를 활용한 객체·이벤트 계측 명세

### 2.1 물류 TMS와 생산 ERP가 사용하는 관측 경계

SAP 공식 도움말(기업 저자 SAP, 문서의 개별 발행일 not found)에서 확인한 기능:

| 업무 / 공식 필드 | 확인 내용 | TAKT 매핑 제안 | 출처 |
|---|---|---|---|
| TransportationOrderStopUUID, TransportationOrderItemUUID | 운송 주문의 정차 및 해당 품목 참조 | tour/stop, 실제 존재하는 운송 품목 또는 수량행 | https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/88c1b15be15d4ecaa51e3442ad77b5ac.html |
| EP_ARRIVAL, EP_CHECK_IN, EP_CHECK_OUT, EP_DEPARTURE, EP_LOAD_BEGIN/END, EP_UNLOAD_BEGIN/END | 실제 운송 실행의 정차 이벤트 코드 | 도착, 진입, 서비스 시작/끝, 출발을 별개로 계측 | 같은 URL |
| TransportationOrderEventUUID, TranspOrdEvtActualDateTime, TranspOrdEvtActualDateTimeZone, TranspOrdEventIsRecalled | 이벤트 식별·실적 시각 및 취소/회수 여부 | event ID, tick/phase, 기록 시각, 정정 참조 | https://help.sap.com/docs/PRODUCT_ID/c0c54048d35849128be8e872df5bea6d/1bbd769b2a2e46ceaa8c05ab5284afbf.html |
| Freight Order Management dates/times | 요청·허용·예약·계획 시각이 별도 | earliest/latest, appointment, planned/estimated/actual 구분 | https://help.sap.com/docs/PRODUCT_ID/54cf405c9d9e4c96bf091967ea29d6a7/c46e615477e2053de10000000a441470.html |
| Production Order Availability Check | 생산 주문의 요구일 기준 구성품 가용성 검사, 수동/자동 실행 | BOM 필요수량, 현재 가용수량, 검사 시각, 검사 범위 | https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/e9f1c0b7a068415b9359e3023d3cc9d6.html |
| Missing Parts / MSPR | 부족 품목 상태가 후속 전체 가용성 검사까지 유지될 수 있음 | 검사 결과의 timestamp와 현재 물리 상태를 분리, 상태가 갱신되지 않았으면 stale | https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/25a41481f62e469ba0e61015a0d39d20/14e98d548238ed57e10000000a423f68.html |

SAP 일부 도움말은 검색 인덱스 본문으로 확인했으며 직접 열기 시 JS 껍데기 또는 cache miss였다. 모든 API 필드·버전의 실제 호환성은 not found. 위 기능이 우리 시뮬레이터에 이미 있다는 주장이 아니다. 특히 MSPR 같은 업무 상태는 마지막 검사 결과일 수 있으므로 실제 순간별 부족의 정답이 아니며, 실시간 배치 guard는 엔진에서 읽어야 한다.

### 2.2 수량 추적과 lot 금지

GS1 EPCIS의 사건 모델은 품목 단위 식별과 품목군 수량이라는 서로 다른 수준의 정보 표현을 제공한다. 발생 시각과 저장소 기록 시각도 의미가 다르다. 근거: GS1 AISBL, 2022, EPCIS Release 2.0, https://ref.gs1.org/standards/epcis/2.0.0/ ; https://ref.gs1.org/epcis/ObjectEvent . DCSA의 Track & Trace는 컨테이너 이동 정보를 표준화하고, 선사 PIL의 공개 OpenAPI 설명에는 event ID, 생성시각, eventDateTime, eventClassifierCode, equipmentReference 등 스키마 이름이 표시된다. 구체 ACT/PLN/EST 예는 Navo24 구현 문서에서도 확인했다. 근거: https://dcsa.org/standards/track-and-trace ; https://api.pilship.com/?productId=91 ; https://navo24.com/developers/reference/tracking/dcsa-events/ . 후자의 구현 예는 산업 표준 자체의 전문과 동일한 효력을 주장하지 않는다.

TAKT의 수량 회계는 아래 형태로 충분하다. 이 표는 표준 필드의 직역이 아니라 프로젝트 설계 제안이다.

| 관측 객체 | 키와 정체성 | 실제 저장할 것 | 금지 |
|---|---|---|---|
| Truck | runId+truckId | 차량 상태, 현재 적재, 실제 위치, 운행 시계, 배차 가능 여부 | 모든 tour를 같은 case로 해석 |
| Tour | runId+tourId | 배차, 계획 버전, 종료/취소, 지정 차량 | 경로명만으로 동일 tour 판단 |
| Stop | runId+tourId+stopInstanceId | 공장/야드/도크, 약속 시간창, 도착/진입/서비스/출발 | 같은 시설 재방문을 동일 stop으로 합치기 |
| Dock 또는 Pool | 실제 dockId, 없으면 plant+resourcePoolId | 가용 용량, 요청, 배정, 점유, 해제 | 실제 식별 없는 개별 슬롯의 허위 ID |
| WorkOrder | runId+orderId | release/due/qty/BOM, 선택·시작·완료 상태 | 운송 주문과 생산 작지의 혼동 |
| PlantItemStock | runId+plantId+itemId | 초기 수량, 이동별 증감, 소비량, 실제 예약 및 잔고 | **lotId 생성 금지**, 입고 물량의 가상 물리 계보 |
| Plant/Line | 실제 plantId/lineId | 수요, 설비 상태, 스케줄 선택, 배치 시작 guard | 설비 단위 없는데 가상의 라인 분석 |
| TransportRequest/Decision | 엔진에 실제 키가 있을 때만 | 요청, 후보 차량, 제약 및 결정 이유, 시점 | 선택되지 않은 후보를 실제 운송처럼 셈 |

관계는 E2O(eventId, objectId, qualifier) 및 O2O(fromId,toId,qualifier,validFrom,validTo 또는 변경 이벤트)로 구성한다. relation validity와 시각은 실제 엔진 이력에서 확인한다. 객체 유형별로 필요한 역할을 구별한다: carrier, planned_stop, visits, requests, assigned, consumes, credits, requires, considered_for, reservation. 예를 들어 입고 이벤트가 두 주문의 재검사를 유발했더라도 실제 소비를 둘에 배분했다는 의미가 아니다. 실물 lot identity 없는 곳에서 actual_lot_for 같은 관계는 금지한다.

### 2.3 사건 레코드: 사실과 약속과 판정 분리

| 필드군 | 반드시 남길 값 | 이유/근거 |
|---|---|---|
| ID | runId, eventId, type, sourceSystem, sourceEventId, transactionId, revision/correctsId | SAP 이벤트 UUID와 정정, EPCIS 사건 정체성; https://help.sap.com/docs/PRODUCT_ID/c0c54048d35849128be8e872df5bea6d/1bbd769b2a2e46ceaa8c05ab5284afbf.html ; https://ref.gs1.org/standards/epcis/2.0.0/ |
| 시각 | occurredTick, enginePhase/seq, recordTick, availableTick, effectiveTick, timestampClass | 발생/기록/계획 분리; https://ref.gs1.org/epcis/ObjectEvent ; https://navo24.com/developers/reference/tracking/dcsa-events/ |
| 약속 | planRevision, requestedWindow, appointmentWindow, expectedQty, 기준 계약 | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| 운송 | 실제 gate/stop/resource 요청, 배정, load/unload, depart, 법규 guard | https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/88c1b15be15d4ecaa51e3442ad77b5ac.html ; https://www.odette.org/resources/api |
| 물량 | movementId, item, qty, unit, from/to account, before/after, actual vs planned | GS1 품목군 수량: https://ref.gs1.org/standards/epcis/2.0.0/ |
| 상태 | 체크한 order, BOM/재고, head/selected, lineFree, demand, legal, eligible vehicle count 및 reason vector | 생산 가용성 체크 개념 https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/e9f1c0b7a068415b9359e3023d3cc9d6.html ; LK03 정지 정의 |
| 장부/정답 | chargeId, type, amount, 원래 청구 조건(읽기 전용); 별도 oracleId | 내부 장부 계약, 공개 URL not found; 독립 반복 시험은 §6 |

동일 source ID를 재수신한 경우 같은 사건의 동일 버전인지 검사한다. 상충 버전은 정정 이력으로 관리한다. 독립 사건이 같은 30초 tick에 발생하면 각각 보존한다. 이벤트 ID를 시간·활동명 해시만으로 만들지 않는다. 하나의 원자적 상태 변화가 복수 객체와 연관되면 이벤트를 한 번만 적고 링크를 추가한다. 하나의 메시지가 복수 물리 변경을 묶었다면 transactionId 아래 별개 사건을 남긴다. 정정은 분석용 판본을 바꿀 수 있으나 이전 배차 시점에 알려져 있었던 상태를 덮어쓰지 않는다.

결정 당시 관측 집합을 다음처럼 정의한다(본 연구 명세):

$$X_d=\{x:availableAt(x)\preceq d,\ effectiveAt(x)\preceq d\}.$$

미래 계획의 유효시각이 미래라도 그 계획이 이미 알려져 있으면 당시의 '계획 정보'로만 별도 포함할 수 있다. 미래 실적, 최종 close, 사후 정정된 도착, oracle 차단, 실제 고장 원인을 이전 결정의 feature에 넣지 않는다. tick 길이는 내부 전제 30s; 구간은 [start,end)이며 경계에 미완료이면 H까지 노출량과 censored=true를 기록한다. 같은 tick에서 독립 사건 간 선후가 없는 경우 concurrent/unknown; 실제 순서가 있는 경우 엔진 phase를 따르며 임의 정렬로 인과관계를 추가하지 않는다.

## 3. 운영 지표의 계산 계약 — 표준 KPI와 OCPM 추가 지표

### 3.1 항만의 교훈: 측정 경계가 성과의 방향을 바꿀 수 있다

METRIS의 2011년 LA/Long Beach 이해관계자 용어 체계는 게이트 밖 queue, 게이트 내부 체류, 전체 visit을 구분한다. 미국 BTS에 제출된 2016년 업계 협회 의견서도 게이트 밖을 포함하는 총 turnaround와 변동성을 별도로 요구한다. USDOT의 RAISE 성과 측정 안내(2023)는 트럭 turn time을 게이트 입구부터 출구까지의 평균 분으로 정의한다. 즉 같은 이름을 쓰더라도 관측 범위가 다를 수 있다. 근거: Digital Geographic Research Corporation/METRIS, Port Truck Turn Time: Glossary, https://metris.us/services/turntime/TTGlossary.htm ; 업계 연합, 2016, Multi Association Letter on Port Performance Metrics to the Department of Transportation, BTS, https://www.bts.gov/archive/port_performance/Multi_Association ; US DOT, 2023-06, RAISE Performance Measurement Guidance, p.11, https://www.transportation.gov/sites/dot.gov/files/2023-06/RAISE%20Performance%20Measurement%20Guidance-%202023%20Update_0.pdf (검색 본문 확인).

정차 s의 관측 시각을 a=현장 접근/대기열 도착, g=gate-in, z=gate-out, u=서비스 개시, v=서비스 종료, p=출발이라고 하자. 시각은 tick, 차이는 tick 또는 30을 곱한 초.

$$Q_s=g-a,\quad I_s=z-g,\quad V_s=z-a=Q_s+I_s.$$

$$S_s=v-u,\quad W^{pre}_s=u-a,\quad W^{post}_s=p-v.$$

기록 순서와 실제 시설 경계를 먼저 검사한다. 실제 gate 경계가 없는 보드에서는 gate 지표를 not applicable로 표시하고 stop_arrive–service_start 등으로 계측한다. 약속 시간창 이전에 운전자가 도착해 대기한 시간은 총 체류에는 포함하지만 도크 경합으로 자동 배정하지 않는다. 계획 중도 취소, 재진입, 법적 휴식도 별도 상태다. 기간 끝에 관측 종료된 방문의 전체 실제 V는 unknown, 관측 V는 H까지로 기록한다. 완료 방문의 평균과 전체 방문의 관측 총 노출 시간을 별도로 둔다.

### 3.2 자동차 KPI의 분모 계약

Odette LK02 §3.1, 3.2, 3.4, 3.5는 운송의 도착, 픽업 차이 통보, 지각 통보, 수송기구 적재 효율을 다룬다. 목표는 원칙적으로 계약에서 정한다. §3.1의 예시에서는 약속 시간창 내 도착 990/1000=99%, 목표 예 99.9%, §3.5의 예시에서는 적재 6000/8000 m³=75%, 목표 예 85%를 사용한다. §3.4 예시에서 지각 157건 중 사전 통보 94건=약 60%, 목표 예 100%이다. 이 숫자는 예시이지 자동차 전 산업 표준 합격선이 아니다. 출처: Odette, 2007, LK02 pp.9,12,13, https://www.odette.org/uploads/resources/document/LK02_Key_Performance_Indicators_for_LSPs.pdf .

| 지표 | 식 (100을 곱하면 %) | 분모와 적용 조건 |
|---|---|---|
| Arrival precision (LK02) | n_arrival_in_window / n_arrival | 합의된 시간창을 가진 실제 shipment 도착 사건. 미도착률은 별도 |
| Pickup discrepancy alert compliance (LK02) | n_timely_alerted_discrepancy / n_discrepancy | 실제 예약량/적재량 차이가 확인된 픽업 건, 통보 시각 약속 |
| Late delivery alert compliance (LK02) | n_timely_alerted_late / n_late | 지각 건, 적시에 통보한 건; 통보 횟수 자체가 아님 |
| Filling rate (LK02) | sum actual loaded volume / sum available transport volume | 계약된 운송기구 또는 측정 구간의 m³; 중량 제한 별도 |
| Event reporting completeness (TAKT 제안) | n_observed_required / n_expected_required | 계약상 필수 사건/필드, expected 집합은 관측된 이벤트로 만들지 않음 |
| Event reporting timeliness (TAKT 제안) | n_within_reporting_window / n_expected_required | 지정된 관측-전송 기한, 누락은 실패 또는 명시적 unknown |
| TAKT order OTIF | §1.2 참조 | due-in-run 작지 |
| TAKT actual material blocking | §3.4 참조 | 관측 가능한 시작 기회 및 작지, 공장 tick 별도 |

마지막 두 event-reporting 개념의 산업 근거는 Odette/ECG, 2022, FV25 v1.0 완성차 물류 KPI로, 9개 핵심 KPI에 체류 및 이벤트 보고 완전성·적시성을 포함한다. 같은 지표를 모든 참여 OEM이 이미 같은 방식으로 쓰는 것은 아니라고 협회는 명시한다. 인바운드 계산식은 이번 보고서의 제안이며 FV25 원문 공식과 동일하다고 주장하지 않는다. https://www.odette.org/resources/key-performance-indicators-for-finished-vehicle-logistics ; https://www.ecgassociation.eu/publications-and-reports/kpis-for-finished-vehicle-logistics/ .

### 3.3 동기화, 대기, pooling을 운영 guard로 구현

이 절의 공식은 실무 원천의 시각·가용성 필드를 이용한 TAKT 진단 계약이다. OPerA의 원 정식화와 검토는 선행 보고서 참조: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X019/webgpt.md . 참고 개념은 Park, Adams, van der Aalst, 2022, ER 2022, https://doi.org/10.1007/978-3-031-17995-2_20 ; 여기서는 산업 실무에서 채집할 수 있는 조건을 우선한다.

서비스 occurrence e에 대해 필수 객체/조건의 준비 시각 집합 R_e={r_j}, 시작 s_e, 완료 c_e를 둔다. 조건이 한 번 준비된 뒤 서비스까지 유지되는 경우:

$$r_{min}=\min R_e,\quad r_{max}=\max R_e,$$
$$T_{sync}=r_{max}-r_{min},\quad T_{wait}=s_e-r_{max},\quad T_{service}=c_e-s_e.$$

$$c_e-r_{min}=T_{sync}+T_{wait}+T_{service}.$$

한 유형 g(예: 동일 작업에 필요한 자재)의 준비 시각 집합 R_eg에 대해 pooling_g=max R_eg−min R_eg, 마지막 준비 조건과의 lag_g=r_max−max R_eg를 정의한다. 단위는 tick/occurrence. 분모는 해당 조건이 실제 적용되고 모든 필요한 경계가 관측된 고유 occurrence 수 N; mean=sum/N. 한 객체만 필요한 pooling은 0, 적용되지 않는 조건은 NA, 필요한 시각이 빠진 것은 unknown. 유형별 pooling이나 lag를 모두 합쳐 전체 소요시간이라고 하지 않는다.

이 방식은 준비 조건이 철회·회수되거나 상태가 바뀌면 단일 최초 준비시각만으로 맞지 않는다. 이 경우 다음 집합 계산으로 대체한다. 서비스가 대기 중인 tick 집합 W, 조건 g의 guard 실패 tick 집합 I_g⊆W를 둔다. g 예: material, dock, vehicle, legal, appointment, dispatch_policy. 각 tick은 해당 요청/정차의 평가 대상 시간 내에 있을 때만 포함한다.

$$T_{raw,g}=|I_g|,\quad T_{known}=|\bigcup_g I_g|,\quad T_{overlap}=\sum_g|I_g|-|\bigcup_g I_g|,\quad T_{unknown}=|W|-T_{known}.$$

T_overlap은 중복 노출분의 산술이며 여러 조건의 교집합 개수와 구별된다. unknown은 충분한 이유가 관측되지 않은 잔여시간, 반드시 새로운 fault를 의미하지 않는다. 표준화된 원인 우선순위는 not found. 설명용 배분이 필요하면 모든 실패 유형의 indicator를 보존한 뒤, 한 tick에 실패한 유형 수 m(k)>0에 대해 1/m(k)씩 배정할 수 있다.

$$T_{alloc,g}=\sum_{k\in I_g}1/m(k),\qquad \sum_g T_{alloc,g}=T_{known}.$$

이는 보존형 회계 배분이지 반사실 인과효과가 아니다. 특정 원인을 제거하면 절감되는 실제 시간은 정책이 바뀐 별도 시뮬레이션에서만 검증한다. 운행 제약은 기존 엔진 규칙을 그대로 기록하며, 실제 차량 수가 0인지가 아니라 요청에 적합·합법·용량 적합한 후보 수가 0인지 평가한다.

자원 풀의 활용률(본 연구 제안):

$$U_{dock}=\frac{\sum_k occupiedSlots(k)}{\sum_k availableCapacity(k)}.$$

단위는 slot-tick/slot-tick. 폐쇄로 capacity=0인 구간을 별도 노출하고 분모가 0이면 NA. 차량도 eligibleTruckCount와 busyTruckCount를 따로 기록한다. 차량 경합 요청의 비율은 eligible candidate count=0인 유효 요청 기회/전체 평가 가능한 요청 기회, 대기 노출량은 request-tick, 차량 실제 유휴는 truck-tick이다. request-tick과 truck-tick의 합을 비용으로 쓰지 않는다. 현장 경계 근거: https://metris.us/services/turntime/TTGlossary.htm ; https://www.odette.org/resources/api ; https://www.odette.org/news/story/publication-of-automotive-supply-chain-api-for-transport-t-t . 이 공식의 TAKT 적합성은 실제 guard 계측 후 검증한다.

### 3.4 실제 작지 차단과 장부상 정지

품목 i의 현재 사용 가능한 재고 A_pi(k), 주문 o의 배치 요구량 R_oi(k)를 동일 단위로 읽는다. 예약이 실제 엔진에 존재하면 정확한 가용성 계산을 기록하되 존재하지 않으면 새로 예약 로직을 만들지 않는다.

$$M_o(k)=\prod_{i\in BOM(o)}1\{A_{p(o)i}(k)\ge R_{oi}(k)\}.$$

단순 부족 노출과 실제 차단을 분리한다. D_o=수요/릴리스 충족, E_o=실제 시작 후보(정책이 평가한 대상), L_o=라인 및 설비 가용, G_o=나머지 비자재 필수 제약 충족. 모두 해당 tick의 guard 평가 값이다.

$$X_o^{short}(k)=1\{D_o=1,\ o\text{ 아직 시작하지 않음},\ M_o=0\},$$
$$B_o(k)=1\{D_o E_o L_o G_o=1,\ M_o=0\}.$$

여기서 B는 **자재만 준비되면 그 시점에 실제 시작 자격이 있는 평가 대상의 자재 차단**이다. 자재 부족과 다른 제약이 동시에 실패하면 raw vector에는 둘 다 남기고 B의 단독 차단과는 구별한다. E가 정책상 임의로 선택된 후보만 뜻하는지, 우선 후보 전부인지 사전 명세하고 결과에서 변경하지 않는다. 실제 엔진이 자재 확인 전에 다른 조건을 short-circuit하면 미평가 조건은 unknown으로 두고, 읽기 전용 진단 평가를 안전하게 할 수 있는지 검증한다.

$$T_o^B=\sum_{k=0}^{H-1} B_o(k),\quad n_{blocked}=|\{o:T_o^B>0\}|.$$

T_o^B는 order-tick, n_blocked는 unique order. 별도로 plant-tick 정지 지표를 engine no-start와 실제 정지 장부 chargeId로 대조한다. 공장의 여러 작지가 동일 tick에 막히더라도 그 공장의 1 tick 정지를 여러 번 청구하지 않는다. 작업 지연 비용은 기존 close 시각 규칙 그대로 유지한다. 열린 작지 지각비용의 현재 의심되는 문제도 이번 분석에서 수리하지 않는다. 근거: Odette/AIAG 2020 LK03 §2.4 https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; SAP Missing Parts https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/25a41481f62e469ba0e61015a0d39d20/14e98d548238ed57e10000000a423f68.html ; 내부 00-PROJECT-BRIEF.md 8,11–16,22–24행(공개 URL not found). 식은 기존 엔진의 정확한 장부 구현을 대신하지 않는 진단 제안이다.

### 3.5 수렴·발산·정합성: 제품 기능보다 집계 계약이 먼저다

| 집계 | 분모/키 | 예 |
|---|---|---|
| 실제 이벤트 수 | unique eventId | 한 하역은 truck, dock, order, stock에서 조회해도 하나 |
| 객체 참여 수 | unique (eventId,objectId) 또는 역할별 triple | 하나의 하역에 여러 주문이 관련되면 참여는 복수 |
| 작업 전이 빈도 | unique (preEventId,nextEventId,objectId) | stop이나 order 생애주기 내에서만 의미 있는 인접 관계 |
| 실제 수량 | unique (movementId,item,from/to leg) | 수량은 관계 테이블에서 합치지 않음 |
| 비용 | unique ledger chargeId | 대기 상태와 장부 event를 중복 합산 금지 |
| 경과시간 | 실제 object/operation ID별 반개구간 | 공장 stop 시간과 차량 기다린 시간은 합산 금지 |

F_c는 객체 유형 c에 평탄화한 행 집합, m_c(e)는 event e에 관련된 해당 유형의 유일 객체 수라고 한다.

$$|F_c|=\sum_e m_c(e)=|E|-Z_c+D_c,\quad Z_c=\sum_e1\{m_c(e)=0\},\quad D_c=\sum_e\max(0,m_c(e)-1).$$

Z는 해당 뷰에 안 보이는 사건 수, D는 수렴으로 늘어난 행 수. D/(|E|−Z)는 보이는 실제 사건당 초과행 비율, Z/|E|는 결손률. 동일 eventId로 dedup할 수 있는 경우 평탄화도 사건 수를 복구할 수 있다. 발산은 truck-case가 반복 투어를 하나의 흐름으로 연결하는 문제다. 같은 tick에 독립적으로 발생한 사건을 동일하다고 dedup하지 않고, 서로 다른 stop/order의 이벤트에 임의 인과 간선을 만들지 않는다. 근거: Wil M. P. van der Aalst, 2023, Mathematics 11(12) 2691, https://www.mdpi.com/2227-7390/11/12/2691 (검색 본문 확인, 직접 열기 429; 선행 보고서는 기관 사본으로 검증).

적합성(conformance)의 첫 단계는 발견 모델의 예쁜 그림이 아니라 명시적 guard 검사이다. 규칙 r의 평가 가능한 고유 기회 집합 U_r, 위반 집합 V_r, 알 수 없는 집합 Z_r를 두면

$$Compliance_r=1-|V_r|/|U_r|,\quad Coverage_r=|U_r|/(|U_r|+|Z_r|).$$

해당 규칙에 적용 불가능한 사건은 분모에 포함하지 않는다. 예: dock occupancy≤capacity, 운송 수량 balance, 재고 사용량≤가용량, 한 stop의 service_start 이전 end 금지, 합법 운행 guard, 계획 시각이 실제로 잘못 사용되지 않음. 위반 로그는 발생 사건 ID로 역추적하고, 실제 장부의 법규 위반 집계와 별도로 비교한다. OCPN/정렬 점수는 이 검사들을 보조할 수 있지만 그 자체가 물리량 또는 법규 보존 증명은 아니다.

## 4. 항만과 조달 현장에서 얻는 정량 근거

### 4.1 항만: 차량과 화물의 시간이 서로 다르다

| 자료(저자/연도/발행처) | 보고된 수치 및 경계 | 해석·제한 | URL |
|---|---|---|---|
| Natasha Villa, 2024-03, PMSA, Feb 2024 San Pedro Bay dwell | 지역 트럭 반출 화물 평균 2.82일, 철도 반출 6.26일; 장기 체류 비중 각각 5.9%,45.9%로 보고(원문 표현은 five or more와 more than five 혼용) | 트럭이 항만에 2.82일 기다린 뜻이 아니다. 화물 체류시간을 반출 방식별로 구분. 개별 관측 분모와 CI not found | https://www.pmsaship.com/maritime-insights-blog/san-pedro-bay-port-dwell-time-february-2024 |
| Natasha Villa, 2026-01-27, PMSA, Dec 2025 | truck-bound cargo 2.47일 vs Dec 2024 3.11일; rail-bound 5.14일 vs 6.53일 | 산술 차이 −0.64일, −1.39일. 전년 동월 변화이지 OCPM 도입 효과가 아님 | https://www.pmsaship.com/maritime-insights-blog/san-pedro-bay-ports-container-dwell-times-for-december-2025 |
| METRIS/Digital Geographic Research Corporation, 약 2014, Diagnosing Port Performance: Truck Turn Time from GPS | 반올림한 약 20분 외부 queue +40분 내부 = 약 60분 방문; 2시간 초과 방문 2011년 14%, 글의 이후 시점 20–25% 보고 | GPS 사례, 저자도 운전자 의도 식별의 한계를 설명. 직접 열기 실패, 검색 본문 수준; 오래된 특정 항만 수치를 목표로 복제 금지 | https://www.metris.dgrc.ca/services/turntime/diagnosing-performance/ |
| Port of Los Angeles, 2021, Tariff No.4 §23 | truck turn-time 인센티브에서 in-gate/out-gate와 월평균, 분기 기준판을 정의 | 같은 항만 내 기준선 비교의 실제 운영 예. 검색된 원문 정의 기준, 법적 적용 여부는 별도 | https://kentico.portoflosangeles.org/getmedia/dad7f52e-336d-43a6-8b88-1479913ed22e/SEC23 |
| Voyage Control, Yusen Terminals LA 사례, 발행 연도 명시 not found | 벤더 검색 본문에서 주간 83→55분(−34%), 야간 95→75분(−21%), 전체 평균 −19분 주장 | 예약 시스템 사례이지 OCPM 단독 실험 아님. 기간·건수·통제군·CI not found, 직접 페이지 접근 cache miss; 낮은 증거 등급 | https://www.voyagecontrol.com/casestudies/yti-port-of-los-angeles |
| World Bank/S&P Global, CPPI 공식 안내(2025 자료판) | 선박의 대기 및 접안 포함 항만 체류를 평가 | 선박 단위 지표와 트럭/화물/작지 단위 지표의 혼동 방지; 순위는 진단용 | https://www.worldbank.org/en/topic/transport/publication/cppi |
| US BTS, 2024, Port Performance Annual Report | 당시 연방 지표에는 트럭의 빈 컨테이너 반납 및 적재 컨테이너 수령 소요시간의 전국 일관 측정이 빠져 있다고 지적 | 관측 경계 공백은 실제 산업에도 존재. 당시 보고서이지 2026년 모든 통계 부재의 증거 아님 | https://www.bts.gov/sites/bts.dot.gov/files/2024-01/2024%20Port%20Performance%20Annual%20Report.pdf |

두 PMSA 보도자료는 협회 운영 통계이며 원시 방문·선택·검열 데이터를 확보하지 않았다. METRIS의 20+40분은 반올림한 사례 관측, 예약 사례의 전후 차이는 고객/벤더 자체 보고다. 법적 제약을 완화하거나 특정 시간 지연을 특정 업체의 책임으로 기계적으로 배분할 근거로 쓰지 않는다.

실무적 교훈: (a) 같은 이름의 시간 지표를 비교할 때 시작·끝·조기 도착 포함 여부를 확인; (b) 전체 평균뿐 아니라 P50/P90/P95, long-tail 비율 및 실제 분모를 저장; (c) 차량·정차·화물·주문 코호트를 혼합하지 않기; (d) 시간대, 운송 형태, gate/dock 용량, 외부 교통을 층으로 보고. 위 항만 통계는 이를 채택할 동기를 주는 사례이지 공장별 목표 수치가 아니다.

### 4.2 조달: 공급사 실무 데이터와 벤더 성과 수치

| 사례(기관, 연도, 발행처) | 공개 관측/주장 | 확인된 적용 교훈 / 미확인 | URL |
|---|---|---|---|
| Boudewijn van Dongen, 2019, BPI Challenge 2019, 4TU.ResearchData/ICPM | 실제 구매 문서 76,349, 품목 case 251,734, event rows 1,595,923, 활동 42종, 사용자 627명 | 품목과 문서라는 서로 다른 분모, 3-way/2-way/consignment 등 처리 유형별 적합성. 2018년 자료. 공유 사건의 원래 전역 ID 및 차단 정답 not found | https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/ ; https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 |
| Accenture/Celonis, 고객 사례(발행연도 not found) | 요청→주문 cycle time 50% 개선, 송장 승인시간 30% 감소, 연환산 운전자본 효과 3500만 USD 주장 | 업무 프로세스 관측·조치의 사례. case 구성, CI, OCPM 단독 효과 not found | https://www.celonis.com/solutions/stories/accenture-purchase-to-pay-process-mining |
| Siemens/Celonis, 고객 사례(발행연도 not found) | P2P 직접재료 발주 승인자 수 50% 감소 보고 | 재료 주문 업무의 병목과 승인 단계 관측 사례. 물류·재고 차단 성능 비교 not found | https://www.celonis.com/solutions/stories/siemens-inventory-management |
| AstraZeneca/Celonis, 고객 사례(공식 페이지 날짜 not found, 2025-06-26 커뮤니티 소개 확인) | 제조소 26곳, 16개국 공급망에서 기존 브랜드별 case 모델에서 OCPM으로 전환 | 다객체 기반 재사용 모델로 확장하는 산업 사례. 동일 업무에서 OCPM 대 기존 모델의 MAE·대기·비용 정량 인과 비교 not found | https://www.celonis.com/solutions/stories/astrazeneca-inventory-management ; https://community.celonis.com/community-connect-73/customer-spotlight-astrazeneca-celonis-5458 |
| Northwestern Medicine/Celonis, 고객 사례(발행연도 not found) | 자동 처리 PO 38,000건 이상 증가, 수동 PO량 약 9% 감소, 재작업 13% 감소 주장 | 조달 처리 흐름의 운영 수치; 모집단 변화, 통제군, 상세 CI 및 OCPM 순효과 not found | https://www.celonis.com/solutions/stories/northwestern-medicine-procurement |
| AIAG/Odette, MMOG/LE 공식 소개(v6) | 도입 공급사의 재고 최대 60%, 긴급운송비 최대 85%, 진부화 자재 최대 80% 감소 사례 주장 | 최대 보고치, 평균/표본·대조군 not found. 역량평가 프로그램이지 OCPM 실험 아님 | https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |

BPI 공개 실제 자료의 품목 case 수/구매 문서 수는 251734/76349≈3.30, 이벤트 행/품목 case는 1595923/251734≈6.34(자체 산술). 이는 다수 품목이 문서 하나에 속한다는 규모의 예이지 공유 이벤트가 정확히 3.30배 중복됐다는 관측이 아니다. 조달 로그에는 금액·품목·문서별 다양한 처리 계약이 있어 단일 case 뷰도 유용하다. 실제 산업 도입 사례들이 공개한 숫자는 주로 업무처리시간·절감액·처리량이지, 차량/도크/재고 차단의 독립 정답과 대조한 분류 정확도가 아니다.

기존 일반 보고서의 Berti 등의 실제 조달 논문은 이미 분석되었으므로 수치 반복을 생략한다. 해당 논문의 발견(문서 중복, 업무량과 처리시간)은 위 산업 근거와 정합하지만 우리 정책에 대해 인과성을 주지 않는다: Berti, Jessen, Park, Rafiei, van der Aalst, 2023 online/2025 권호, International Journal of Data Science and Analytics, https://link.springer.com/article/10.1007/s41060-023-00427-3 .

## 5. 산업 구현 경로, 데이터와 도구

### 5.1 상용 제품이 실제로 선택한 절충

SAP Signavio 공식 문서에는 객체 기반 데이터 준비층과 case scope 기반 분석층의 분리가 있다. 객체 키와 관계를 먼저 만들고 여러 관점의 case log를 생성할 수 있으며, case scope run 자체는 case-centric event log를 생성한다고 명시한다. 기존 case 기반 파이프라인은 관점이 바뀌면 SQL 변환 재작성이 필요하다는 설명이 있다. 즉 현장 구현에서 **객체 모델과 단일 case 뷰는 배타적이지 않다.** 출처: SAP, Onboarding and Data Integration Guide, https://help.sap.com/docs/signavio-process-intelligence/onboarding-and-data-integration-guide/getting-started-with-object-based-data-modeling ; https://help.sap.com/docs/signavio-process-intelligence/onboarding-and-data-integration-guide/case-scope-run-outcome ; https://help.sap.com/docs/signavio-process-intelligence/onboarding-and-data-integration-guide/data-configuration-in-case-based-pipelines . 일부 페이지는 직접 열기 JS 제한, 공식 검색 본문 확인.

Celonis의 구버전 PQL 문서는 COUNT(DISTINCT table.column)을 제공하며 NULL을 집계에서 제외한다. PyCelonis 2.11.1 튜토리얼은 전통 활동 테이블 중심 데이터 모델과 1:N 관계를 설명한다. 이를 전체 최신 OCPM 데이터 모델이라고 주장하지 않는다. 한 관계의 join이 무엇을 중복시키는지 직접 검증할 필요가 있다는 교훈이다. 출처: Celonis, PQL 4.7 docs https://my.celonis.com/pql47/en/count-distinct ; Celonis, PyCelonis 2.11.1 Data Model – Advanced https://celonis.github.io/pycelonis/2.11.1/tutorials/executed/02_data_integration/04_data_model_advanced/ . 최신 Celonis 전용 OCPM schema와 정확한 중복 회피 집계 함수의 공개 버전별 실행 검증: not found.

실무 설계 권고: 정규 원장을 저장한 뒤 동일 원장에서 truck/tour/stop/order/stock 뷰와 OCEL을 동시에 생성한다. 차이의 원인이 형식인지 관측 가능한 guard의 추가인지 비교하기 위해 정보량을 고정한다. 단순 flat은 빠른 확인·기존 대시보드·독립 대조용으로 유지한다.

SQL 개념 예제(본 보고서 제안, 실제 컬럼명 미검증):

~~~sql
-- 사건 수는 사실 테이블에서 셈
SELECT activity, COUNT(*) FROM event
GROUP BY activity;

-- 역할 중복을 제거한 주문 참여 건수
SELECT COUNT(*) FROM (
  SELECT DISTINCT eo.event_id, eo.object_id
  FROM event_object eo
  JOIN object o ON o.object_id = eo.object_id
  WHERE o.object_type = 'WorkOrder'
) AS participation;

-- qty 값 자체에 DISTINCT를 걸지 말 것:
-- 다른 이동의 동일 수량은 별개이다.
SELECT item_id, SUM(qty) FROM movement
WHERE direction = 'receipt'
GROUP BY item_id;
~~~

event는 primary key runId:eventId, movement는 물량행 고유 키를 가진다는 전제다. 서로 다른 run을 같은 eventId로 병합하지 않는다. 합산 단위가 같고 동일 품목인 경우만 qty를 합산하며, 모든 품목의 물량을 하나로 합치지 않는다. ledger도 chargeId primary key에서 합계한다. 일반 관계 및 표준 교환 근거: https://www.ocel-standard.org/specification/overview/ ; 위 SAP·Celonis 문서.

### 5.2 공개 데이터 및 실제 이용 목적

세 시드 재확인:
- van der Aalst, 2023, Mathematics 11(12) 2691, https://www.mdpi.com/2227-7390/11/12/2691 : 검색 본문 확보, 직접 페이지 429. 선행 보고서는 기관 원문 https://publications.rwth-aachen.de/record/961617/files/961617.pdf 를 열었다.
- Knopp·Graves, 2023, Zenodo, https://zenodo.org/records/8289900 : 직접 레코드 확인, 공개 합성 자료. 원본 파일 미실행.
- Prasetyo 외, 2024, Data in Brief 57, 110906, https://www.sciencedirect.com/science/article/pii/S2352340924008692 : 403, PMC 대체 페이지 CAPTCHA. 선행 보고서에서 DOI/저자 사본을 확인한 자료라는 점만 사용하며 이번 회차 독립 원문 수치 재검증은 not found. 대체 URL https://doi.org/10.1016/j.dib.2024.110906 ; https://lbeifits.wordpress.com/wp-content/uploads/2025/01/hanung-nindito-prasetyo-vol-57.pdf .

| 데이터(저자/기관/연도/발행처) | 형식·규모·용도 | 한계 및 URL |
|---|---|---|
| Container Logistics OCEL v1, Benedikt Knopp·Nina Graves, 2023, Zenodo/RWTH | CPN Tools 합성, 35,761 events, 14,013 objects, 14 event/7 object types, SQLite 및 CPN ZIP | 예약과 재예약·차량·컨테이너·handling unit 관계의 교환 시험; 실공장 통계 아님. https://zenodo.org/records/8289900 |
| Data of dwelling time process at container terminal, Hanung Nindito Prasetyo, Riyanarto Sarno, Dedy Rahman Wijaya, Raden Budiraharjo, Indra Waspada, Kelly Rossa Sungkono, 2024, Data in Brief | 실제 항만 방문 case 기반 다관점 로그; 측정 경계 및 시간 분포의 단일 case 대조 | 원문 접근 제한, 기존 보고서 수치 재검증 미실행. 실제 공유 event ID와 작지 guard 정답 not found. https://doi.org/10.1016/j.dib.2024.110906 ; 데이터 https://data.mendeley.com/datasets/yvp2b4rtp3/1 |
| BPI Challenge 2019, Boudewijn van Dongen, 2019, 4TU/ICPM | 실제 P2P, XES, CC BY 4.0 표시; 품목 case와 문서 ID의 층별 집계 시험 | 원래 multi-object 사건 정체성의 복원 보장 없음. https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 ; https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/ |
| BTS ATRI Freight Mobility Initiative, US DOT BTS, 2025, ROSA P | 관측 GPS 기반 미국 county-to-county travel time, 분위수와 빈도 통계 | 노선 시간 대조, 원시 공장·도크·재고·order 사건 로그는 아님. https://rosap.ntl.bts.gov/view/dot/85073 ; https://www.bts.gov/newsroom/bts-unveils-new-statistical-program-trucking-and-freight-mobility |
| US BTS Port Performance Freight Statistics, 2026 공식 사이트 | 항만 capacity/throughput, 선박 시간·컨테이너 통계 대시보드 | 집계 KPI의 경계와 분모 검토; OCEL 아님. https://www.bts.gov/ports |
| OCEL 공식 공개 컬렉션 | P2P, order management, inventory 등 파서 회귀 후보 | 공개 형식 예제이지 실제 차량 차단 oracle은 아님. https://www.ocel-standard.org/event-logs/overview/ |

Zenodo v1 파일 레코드에 명시된 ContainerLogistics.sqlite는 7.5 MB, MD5 e071930b4495d314b00af1636d7373a0이고 logistics.zip은 30.6 kB, MD5 e4eaf619ee581bd8be2cd5b0363389c1이다. 이는 저장소가 표시하는 해시이며 로컬 재검산한 해시가 아니다. 후속 버전 존재 표시가 있어 실험은 명시적으로 버전·파일 해시를 고정할 것을 권고한다. https://zenodo.org/records/8289900 .

실제 자동차 OEM의 트럭·투어·도크·작지·공장재고 다객체 원장과 정답 차단 tick을 함께 가진 공개 데이터: not found. 특히 항만 집계자료의 이용 가능성은 개인 차량 raw GPS나 입고·주문 관계 데이터의 공개 가능성을 뜻하지 않는다.

### 5.3 도구 및 검증 순서

| 도구 | 확인 범위 | 우리 사용 계획 | URL |
|---|---|---|---|
| OCEL 2.0 JSON/XML/SQLite | 공식 교환 형식, 2.1은 CSV/Parquet 추가 소개 | 2.0 SQLite 고정, exporter round-trip | https://www.ocel-standard.org/specification/overview/ ; https://www.ocel-standard.org/2.0/ocel20-schema-json.json ; https://www.ocel-standard.org/2.0/ocel20-schema-xml.xsd ; https://www.ocel-standard.org/2.0/ocel20-schema-relational.pdf |
| PM4Py, 공개 코드 Python | OCEL 1/2 읽기 및 객체 중심 처리 공식 페이지 | 독립 파서·DFG·flat 비교 | https://www.ocel-standard.org/tool-support/libraries/pm4py/ ; https://github.com/process-intelligence-solutions/pm4py |
| OCPA, Adams/Park/van der Aalst, 2022 Software Impacts | 공개 라이브러리 | 성능·객체 중심 검사 비교 후보 | https://github.com/ocpm/ocpa ; https://doi.org/10.1016/j.simpa.2022.100438 |
| OCPM JS, RWTH 공식 도구 목록 | 브라우저 기반 공개 도구 | 합성 이벤트 뷰·수동 리뷰; 회사 자료 외부 업로드 금지 | https://www.ocel-standard.org/tool-support/software/ocpm/ |
| ProM OCELStandard | 공식 플러그인 지원 안내 | 별도 import/discovery 대조 | https://www.ocel-standard.org/tool-support/software/ocpm_prom/ |
| SAP Signavio / Celonis | 상용 공식 도움말, 위 §5.1 | 업무 데이터 모델과 시각화의 설계 참고, 상용 의존 없이 구현 | https://help.sap.com/docs/signavio-process-intelligence/onboarding-and-data-integration-guide/getting-started-with-object-based-data-modeling ; https://www.celonis.com/solutions/stories/astrazeneca-inventory-management |

공개 코드 존재와 상업적 사용 가능 라이선스·설치·기능 보장은 다르다. 이번 조사에서는 정확한 버전별 라이선스 검사, 오프라인 설치, 원본 파일로 import/export 또는 full-board 시간/메모리 벤치마크를 실행하지 않았다(not found). 도구가 지원하는 성능 분석과 실제 물리 정답이 일치하는지 별도의 시험이 필요하다.

## 6. 소형판 계측 검산 — 현장 시간 경계와 동시 발생을 포함

### 6.1 소형 합성판 명세

기존 일반 보고서의 합성 검산을 그대로 재사용하지 않고, 이번에는 조기 도착, 유효 요청 이후 자재 준비, 도크 경합의 중첩, 서로 다른 공장의 동일 tick 입고, 미선택 부족 작지, 종료 시 열린 작지를 추가했다. 이는 **이번 채팅의 독립적인 합성 상태 재생**이다. 실제 TAKT 코드·장부를 실행한 것은 아니며 외부 실측 자료가 아니다. 내부 프로젝트의 30초/tick를 그대로 사용하고 소형 horizon H=20 tick=10분으로 가정한다. source facility S, assembly P와 Q, 차량 T1/T2, S의 1개 도크. 실제 엔진의 물리 gate 존재는 가정하지 않는다. 여행과 서비스 시간이 짧은 것은 단위 검산 편의를 위한 임의 선택이지 실공장 주기 보정값이 아니다.

| source stop | 도착 | 유효 예약/요청 | 물량 준비 | 서비스 시작 | 서비스 끝 | 대기 원인 |
|---|---:|---:|---:|---:|---:|---|
| S1(T1,U1) | 1 | 2 | 4 | 5 | 7 | 조기 1, 자재 2, 설명되지 않은 잔여 1 |
| S2(T2,U2) | 3 | 5 | 6 | 7 | 9 | 조기 2, 자재 [5,6), 도크 [5,7) |

T1은 S 서비스 [5,7), T2는 [7,9). 같은 tick 7의 도크 해제 및 다음 점유는 중복 점유로 판단하지 않는다. 출발 후 T1/T2는 별도 공장 P/Q로 간다. t=11에 P로 A4,B2와 Q로 D2가 각각 입고된다. 같은 tick, 같은 활동명, **두 다른 실제 이벤트** E11P/E11Q이다. P의 입고는 O1/O2의 재검사에 관계하지만 두 주문의 물리 lot를 의미하지 않는다. 세 번째 운송 요청 R3은 t=8부터 유효하고 적합한 두 차량이 모두 투어 수행 중이며 t=11 T1이 해제된 뒤 배정되는 별도 진단 예로 설정한다. 따라서 이 예의 vehicle contention은 [8,11) 3 request-tick이다. 이 R3 구간은 지정 조건의 산술값이며 아래 재고 재생 코드에서 운행을 실행한 것은 아니다. 법규를 실제 테스트했다는 주장을 하지 않는다.

| 작지 | 공장 | release | 요구량 | 실제 시작/완료 | 해석 |
|---|---|---:|---|---|---|
| O1 | P | 3 | A2,B1 | 11/14 | 선택 후보이고 자재 부족, [3,11) 차단 |
| O2 | P | 4 | A2,B1 | 14/17 | 이전 주문 우선 및 라인 점유로 대기; [4,11) 단순 부족 노출은 있으나 실제 차단 0 |
| O3 | Q | 9 | D1 | 11/14 | [9,11) 차단 |
| O4 | P | 12 | C1 | H까지 미시작/미완료 | 라인이 자유로운 [17,20)만 실제 차단; 검열 |

초기 재고는 모두 0. 같은 tick에는 입고→상태 관측→현재 후보 검사→소비/시작으로 처리한다. 각 공장 FIFO head 선택은 이 검산의 고정 가정으로, 실제 TAKT 정책을 의미하지 않는다. 공장별 종료 재고는 P:A0,B0,C0, Q:D1. 총 입고량 8개, 소비 7개, 잔여 1개(여기서는 모두 동일 개수 단위라는 가정에서만 총합 사용).

### 6.2 재생과 분석 결과

Python에서 위 명세를 행과 집합으로 만들고, 매 tick에 재고를 증가·감소시켜 FIFO head와 busy_until로 실제 시작 guard를 계산했다. 정답 duration은 사전에 [8,0,2,3]으로 선언하고 재생 값과 일치하는지 assert했다.

| 비교팔 | E11P/E11Q 사건과 물량 | 주문 차단 추정 |
|---|---|---|
| F0 단순 주문 평탄화 | 입고 3행/14개로 합계 | release부터 시작 또는 H까지 전부 차단 |
| F1 ID dedup + 계정 부족 노출 | 2사건/8개 복구 | 모든 미시작 작지의 재고 부족 tick, head/line 정보 없이 판정 |
| OC guard 기반 | 2사건/8개 보존 | 객체 관계 및 head/line/BOM 상태 재생 |
| F2 정보량을 맞춘 개선 flat/관계형 SQL | 동일 eventId와 guard 보존 시 2사건/8개 | 동일 guard predicate로 계산하면 OC와 동치. 이번 검산에서는 같은 계산값을 재사용한 논리 대조이며 독립 SQL/툴 실행은 미실행 |

실행 결과:

| 지표 | 정답 | F0 | F1 | OC | F2 동치 대조 |
|---|---:|---:|---:|---:|---:|
| E11P/E11Q 실제 입고 사건 수 | 2 | 3 | 2 | 2 | 2 |
| 입고 A/B/D 개수 합 | 8 | 14 | 8 | 8 | 8 |
| O1 차단 tick | 8 | 8 | 8 | 8 | 8 |
| O2 차단 tick | 0 | 10 | 7 | 0 | 0 |
| O3 차단 tick | 2 | 2 | 2 | 2 | 2 |
| O4 관측 차단 tick | 3 | 8 | 8 | 3 | 3 |
| 주문 duration MAE (tick/order) | 0 | 3.75 | 3.00 | 0 | 0 |
| TP/FP/FN | — | 3/1/0 | 3/1/0 | 3/0/0 | 3/0/0 |
| F1-score | — | 6/7≈0.857 | 6/7≈0.857 | 1 | 1 |

F0의 잘못된 물량은 (4+2)×2+2=14개, 실제는 8개. 활동명과 tick으로 잘못 dedup하면 E11P와 E11Q를 하나로 병합하여 사건 수 1이 된다. 고유 키로만 제거하는 시험이 필수다. F1은 재고 부족 노출을 제대로 세더라도 선택·라인 제약을 모르면 O2를 오진하고 O4의 차단 시간을 과대 추정한다. 정답의 13 order-tick과 공장별 정지시간은 서로 다른 물리 단위이며 실제 장부 비용으로 대체하지 않는다.

대기 구간 검산:

| stop | 총 사전 대기 | 조기 도착 | 유효 요청 후 대기 W | 자재 raw | 도크 raw | 겹침 | 알려진 union | 잔여 unknown | 서비스 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| S1 | 4 | 1 | 3 | 2 | 0 | 0 | 2 | 1 | 2 |
| S2 | 4 | 2 | 2 | 1 | 2 | 1 | 2 | 0 | 2 |
| 합계(stop-tick) | 8 | 3 | 5 | 3 | 2 | 1 | 4 | 1 | 4 |

S2의 raw 자재+도크=3 tick이지만 실제 유효 대기는 2 tick이다. 1 tick 동시 원인을 각각 0.5 tick 배분하면 자재 0.5, 도크 1.5의 회계값이 되며 실제 원인 제거 효과라고 해석하면 안 된다. S1/S2 총 사전 대기 8 stop-tick은 4분의 차량별 누적 노출이며, 전체 시간축 합집합 [1,7)은 6 tick=3분이다. 소형판 S 도크의 [0,20) 용량 1을 가정하면 점유 합 4/20=20%이다. 이 값들도 합성판 산술이지 실공장 수치가 아니다.

재현 핵심 코드(표준 Python, 이번 계산과 같은 로직):

~~~python
from collections import defaultdict
H = 20
orders = {
    "O1": (3, 11, "P", {"A":2,"B":1}),
    "O2": (4, 14, "P", {"A":2,"B":1}),
    "O3": (9, 11, "Q", {"D":1}),
    "O4": (12,H,  "P", {"C":1}),
}
receipts = [
    ("E11P",11,"P",{"A":4,"B":2},["O1","O2"]),
    ("E11Q",11,"Q",{"D":2},["O3"]),
]
flat = [(eid,k,p,q,o) for eid,k,p,q,os in receipts for o in os]
assert len(flat) == 3 and len(receipts) == 2
assert sum(sum(q.values()) for _,_,_,q,_ in flat) == 14
assert sum(sum(q.values()) for _,_,_,q,_ in receipts) == 8
assert len({(k,"receipt") for _,k,*_ in receipts}) == 1

stock, shortage, actual = defaultdict(int), defaultdict(int), defaultdict(int)
starts = {11:["O1","O3"], 14:["O2"]}
finish = {"O1":14,"O2":17,"O3":14}
busy_until, started = defaultdict(int), set()
for k in range(H):
    for eid,t,p,q,os in receipts:
        if k == t:
            for i,v in q.items(): stock[p,i] += v
    for o,(r,s,p,req) in orders.items():
        if r <= k and o not in started and any(stock[p,i]<v for i,v in req.items()):
            shortage[o] += 1
    for p in ("P","Q"):
        if k < busy_until[p]: continue
        eligible = [o for o,(r,s,pp,req) in orders.items()
                    if pp == p and r <= k and o not in started]
        if not eligible: continue
        o = min(eligible, key=lambda o:orders[o][0])
        req = orders[o][3]
        if any(stock[p,i]<v for i,v in req.items()):
            actual[o] += 1
        else:
            assert o in starts.get(k,[])
            started.add(o)
            busy_until[p] = finish[o]
            for i,v in req.items(): stock[p,i] -= v

truth = {"O1":8,"O2":0,"O3":2,"O4":3}
assert {o:actual[o] for o in orders} == truth
f0 = {o:s-r for o,(r,s,*_) in orders.items()}
f1 = {o:shortage[o] for o in orders}
for name,d in [("F0",f0),("F1",f1),("OC",actual)]:
    tp = sum(truth[o]>0 and d[o]>0 for o in orders)
    fp = sum(truth[o]==0 and d[o]>0 for o in orders)
    fn = sum(truth[o]>0 and d[o]==0 for o in orders)
    mae = sum(abs(d[o]-truth[o]) for o in orders)/len(orders)
    print(name, mae, tp, fp, fn, 2*tp/(2*tp+fp+fn))
for name,a,r,m,s,e in [("S1",1,2,4,5,7),("S2",3,5,6,7,9)]:
    W = set(range(r,s))
    M = set(range(r,min(m,s)))
    D = W & set(range(5,7)) if name=="S2" else set()
    print(name, r-a,len(W),len(M),len(D),len(M&D),len(M|D),len(W-(M|D)),e-s)
~~~

근거의 성격: 자체 합성 명세·계산. 산업 경계 출처는 METRIS https://metris.us/services/turntime/TTGlossary.htm ; LK03 https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; SAP 운송 이벤트 https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/88c1b15be15d4ecaa51e3442ad77b5ac.html . 이 출처들이 합성판 숫자를 보고한 것은 아니다.

### 6.3 실제 엔진에서 반증하는 절차

1. 기존 장부와 정책을 봉인한 소형 board fixture에서 read-only hook을 추가. 엔진 상태·원장과 exporter의 결과를 별도로 수집한다. 관측 guard는 진단 모델의 입력, oracle은 테스트 harness에서 독립 정답으로 만든다.
2. 소형판에 동일 tick 서로 다른 receipt, 같은 receipt의 복수 order 재검사, 부분 입고, 재배차, 준비 철회, 용량 2 이상의 pool, 합법 휴식, 계획 취소/정정, 종료 미완료를 포함한다.
3. F0/F1/F2/OC는 같은 입력과 동일 eligible 분모로 비교한다. F2는 동일 원장 정보량으로 별도 SQL/코드 구현한다. OC의 그래프 전용 기능과 F2의 관계형 복구를 구별한다. oracle 열은 학습/판정 입력에서 제외한다.
4. 계측 OFF/ON에 동일 초기 상태·외부 수요·정책·난수 테이프를 사용한다. ledger entry(정지, 지각, 차량, 재고 등), OTIF, 법규 위반, 원래 blocked 지표, 상태 해시, 외부수요 해시가 같아야 한다. 성능 overhead는 별도 측정.
5. 시간·사건·물량 보존에 성공한 다음, 실제 여러 board와 seed의 holdout에서 F2 대비 진단 오차 개선을 평가한다. 개선이 없으면 “객체 중심 방식이 진단 정확도를 더 높인다”는 주장 기각/불확실. 다만 데이터 모델 재사용 편의라는 별도 주장은 실제 작업량으로 시험할 수 있다.

보존 조건(정수량/tick의 결정론 fixture에서 허용오차 0은 연구 제안):

$$q_{pi}(H)=q_{pi}(0)+\sum In_{pi}-\sum Out_{pi}-\sum Consume_{pi}+\sum Adjust_{pi}.$$
$$\sum_g T_{alloc,g}=|\bigcup_g I_g|,\quad |E_{canonical}|=|\mathrm{distinct}(eventId)|.$$

실수량이면 엔진 정밀도에 맞는 사전 허용오차를 지정한다. 입고 총량을 원래 장부에서 읽어야 하며 많은 E2O 관계가 있다는 이유로 중복을 허용하지 않는다. 형식 round-trip에서 qualifier·시각·단위·정정 참조 소실도 실패 조건이다. 실제 TAKT hook 경로, 정확한 guard 및 독립 oracle 작성, 계측 전후 비용/법적 판정 검증: **not found / 미실행**. F2의 독립 SQL 구현, 실제 엔진 분석 성능 및 도구 benchmark 역시 미실행이다.

## 7. 실무 평가와 지식베이스 — baseline 공유와 희귀 고장

### 7.1 운영 KPI의 모집단 vs 연구 실험의 모집단

현장에서는 월간 운송/납품과 합의 시간창 같은 운영 분모를 먼저 정의한다(LK02 §3.1, LK03 Appendix A). AnyLogic의 실험 공식 도움말에서는 확률 모델의 반복 실행, fixed/varying replication 및 신뢰수준·오차 목표를 제공한다. NIST/SEMATECH e-Handbook은 자연스럽게 짝지어진 측정의 차이를 분석하는 공식을 제시한다. 근거: https://www.odette.org/uploads/resources/document/LK02_Key_Performance_Indicators_for_LSPs.pdf ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; AnyLogic, Parameter variation experiment, https://anylogic.help/anylogic/experiments/parameter-variation.html ; NIST/SEMATECH, e-Handbook of Statistical Methods §7.3.1.1, https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm .

프로젝트에 적용하는 계약:
- 배포 모집단 = board × 외부 수요·공급 realization × 운송 제약/고장 분포 × horizon × 정책 사용 조건. 현재 실제 각 보드의 배포 가중치와 원인별 자연 발생 빈도는 not found.
- 관측 단위 = 고유 event/stop/order/plant-item/tick, 지표별 분모를 유지.
- 독립 통계 단위 = 동일 외생 realization으로 짝지은 독립 seed block(여러 팔을 모두 함께 묶음). 동일 판의 수천 이벤트·같은 장부·같은 baseline 재사용·동일 고장 주입의 여러 후보는 독립 반복이 아님.
- 정상 데이터, 희귀 고장 강조 데이터, 합성 adversarial fixture를 별도 층으로 유지. 인위적인 과대표집을 실제 배포 빈도와 동일시하지 않음.
- 실제 시뮬레이터 외생 난수 원천별 stream/tape를 확인한다. 동일 seed 문자열이 외생 수요의 동일 실현을 보장한다고 무조건 간주하지 않는다.

### 7.2 진단 효과의 공식과 반복 계약

한 실행에서 oracle과 예측의 고유 대상 집합 U를 고정하고, 차단 여부의 true positive, false positive, false negative를 각각 TP,FP,FN이라 하자. unknown은 별도로 기록한다.

$$Precision=TP/(TP+FP),\quad Recall=TP/(TP+FN),\quad F1=2TP/(2TP+FP+FN).$$
$$MAE=\frac{\sum_{o\in U^*}|\widehat T_o^B-T_o^B|}{|U^*|}.$$

U*는 양쪽 duration이 평가 가능한 주문 집합. MAE 단위 tick/order, coverage=|U*|/|U|. 차단 여부 unknown을 잘못 제거해 F1이 높아지지 않도록 미판정 수와 worst/best-case 민감도를 함께 보고한다. 분모 0은 NA.

주 지표(제안): F2 대비 OC의 blocked duration MAE 감소. 보조 지표: order classification F1/recall, 차량·정차 대기시간 오차, coverage, 모델 재작성·계측 유지비용. hard gate: 사건·수량·시간·장부·법규·수요 보존. 정책 변경과 진단 변경의 비용 효과는 별도 실험으로 관리한다.

고정 층 h, 독립 block j의 짝 차이 d_hj=MAE_F2−MAE_OC (양수 개선). 각 block에서 한 차이를 만든다.

$$\bar d_h=n_h^{-1}\sum_j d_{hj},\quad s_h^2=(n_h-1)^{-1}\sum_j(d_{hj}-\bar d_h)^2.$$
$$CI_h=\bar d_h\pm t_{1-\alpha/2,n_h-1}\,s_h/\sqrt{n_h}.$$

단위 tick/order, n_h는 독립 반복 블록 수. t 근사는 짝 차이의 독립성과 적절한 분포 가정에서 사용한다. NIST/SEMATECH 공식 출처: https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm ; https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm . 0이 포함되면 개선 방향이 불확실한 것이지 자동 동등성 입증이 아니다. 최소 의미 있는 개선 폭과 비열등성 margin은 사용자가 판정 계약에서 정한다. AnyLogic의 고정 또는 가변 반복 수 UI를 참고할 수 있으나 반복 수·중단 규칙은 별도 사전 선언해야 한다. 가능한 신뢰수준 선택지는 공식 Java API에 80,90,95,98,99,99.9%가 열거되어 있다. 이는 사용자 선택 옵션이지 연구 표준 의무 또는 현재 실험 신뢰수준이 아니다: https://anylogic.help/api/com/anylogic/engine/ExperimentParamVariation.html . 보편적인 최소 seed 수는 not found.

baseline B를 여러 정책 A,C가 공유하면 동일 baseline 불확실성이 들어간다. 다음 식은 공분산의 대수적 전개:

$$Cov(Y_A-Y_B,Y_C-Y_B)=Cov(Y_A,Y_C)-Cov(Y_A,Y_B)-Cov(Y_B,Y_C)+Var(Y_B).$$

모든 비교팔의 metric을 seed block 벡터로 묶고, 필요한 경우 block 단위 bootstrap 및 사전 등록한 다중 비교 조정을 적용한다. 개별 정책 대 baseline 차이의 CI를 각각 발표할 수는 있지만 서로 독립이라 가정해 다시 합치지 않는다. 동일 seed로 평가한 고장/시나리오 사이의 의존성도 블록에 유지한다. 기존 선행 보고서의 상세 통계 참고: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X019/webgpt.md ; NIST paired analysis 위 URL.

희귀 원인 층 h의 배포 비중 π_h가 독립적으로 알려져 있으면

$$\widehat\Delta_{deploy}=\sum_h\pi_h\bar d_h,\quad \sum_h\pi_h=1,$$
$$\widehat{Var}(\widehat\Delta_{deploy})=\sum_h\pi_h^2s_h^2/n_h$$

(독립 층 가정; 공유 seed 또는 불확실한 π는 공분산/추가 불확실성 포함). 이 식은 본 연구의 가중 평균과 독립 평균 분산의 산술이다. π를 모르면 균등 층 평균, 표본 구성비 평균, 층별 결과를 따로 표시하고 배포 평균이라고 부르지 않는다. 예시: 드문 고장 1% 가정에서 성능 개선 20pp, 일반 99%에서 0pp이면 배포 가중 개선 0.2pp이나, 시험 데이터를 50:50으로 구성하면 표본 평균 10pp이다. 이는 가정값 산술 예이지 프로젝트 고장률이 아니다. 운영 평가의 층별 분모·고유 기준은 §1.2 및 LK03, 반복 공식은 NIST 위 자료 참고. 실제 고장 분포와 판별 가중치는 not found.

### 7.3 비용 장부 보존과 정책 비교

F0/F1/F2/OC는 같은 운행을 설명하는 서로 다른 읽기 방법이므로 기존 실제 장부가 달라져서는 안 된다. 기존 cost ledger를 합산하는 식을 변경하지 않고, 오직 chargeId별 귀속과 설명을 보존한다. 정책 A/B 비교로 넘어가는 경우에만 새 정책팔을 만들며 같은 외부 수요·기존 비용률·법적 제약·기존 OTIF·horizon·초기 상태를 사용한다.

$$\Delta C_j=C_{baseline,j}-C_{new,j},\quad \Delta OTIF_j=OTIF_{new,j}-OTIF_{baseline,j}.$$

비용 단위와 정시율 percentage points를 각각 사용한다. 비율 비용절감은 기준 비용이 양수일 때만 정의하며 run별 상대 변화 평균과 총비용 비율의 차이를 명시한다. 프로젝트 기존 판정 계약(상대비용 상한, OTIF margin, 새로운 법규 위반 없음, 새로운 blocked order 없음)을 유지한다. 원장 비용 predicate가 확실하지 않으므로 기존 코드 읽기와 비교가 선행되어야 한다. 외부 근거: NIST https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm ; AnyLogic https://anylogic.help/anylogic/experiments/parameter-variation.html ; 내부 00-PROJECT-BRIEF.md 11–16행(공개 URL not found).

### 7.4 지식베이스의 실무형 KPI/주장 카드

| 필드 | 필수 정보 |
|---|---|
| claim / status | 가설, 검산 통과, 실제 엔진 통과, 불확실, 반증, 철회 |
| standard/version | 근거 문서·조항·측정 계약·적용하지 않는 범위·원 URL |
| target population | board/scenario/horizon, 외부 수요·고장 분포, 가중치 또는 unknown |
| metric contract | numerator, denominator, time boundary, unit, event/object key, NA/unknown/censor |
| decision validity | 발생/기록/유효시각, 결정 당시 snapshot, plan revision |
| raw provenance | engineVersion, runId, eventSchemaVersion, eventHash, demandHash, ledgerHash, oracleHash |
| independent unit | seed block, baselineId, 공유 팔/층, 외생 난수 검증 |
| effect/uncertainty | effect definition, n blocks, subgroup counts, estimate, CI, method, multiplicity |
| dispute/correction | 원 이벤트 ID, 정정 ID, 원인 코드, 변경 이력, 반증 로그 |
| guardrails | 비용·법규·외부 수요·수량·시간 보존 및 unknown coverage |
| operational action | 담당자, 검토 상태, 개선 조치와 별도 정책시험 ID |

현장의 KPI 합의와 정정에 대한 LK03, KPI 설명 단위에 대한 ISO 22400 및 독립 반복 NIST를 결합한 제안이지 하나의 기존 표준 schema를 그대로 옮긴 것이 아니다. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://www.iso.org/standard/54497.html ; https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm .

## 8. 실무와 학술 방법의 간극, 채택 경로

| 학술/기술 방향 | 실무에서 확인한 방향 | 우리 결론 |
|---|---|---|
| 이벤트-객체 그래프 전체를 분석 | 자동차 EDI/TMS는 계약, 상태, 업무 식별자를 우선 | 엔진 source ID와 상태 hook 먼저 |
| 모델에서 synchronization/waiting/pooling 추론 | 항만은 측정 가능한 경계, 계약과 예외를 먼저 합의 | 직접 guard 시각 계산 우선, 추론치는 별도 |
| OCPN 정렬 기반 적합성 | LK02/LK03은 납품·예외·품질/정지의 관리 지표 | guard별 규칙과 적용 분모가 먼저, model score는 보조 |
| 객체 중심 vs flat의 성능 비교 | SAP는 객체 기반 준비 후에도 case scope를 제공 | F2 관계형 대조 유지 |
| 그래프 상관과 패턴 발견 | 벤더 사례는 업무 효과·절감액을 중심으로 보고 | 통제 실험과 독립 반복 없으면 효과 과대해석 금지 |
| 데이터셋 재생 | 실제 원시 주문·차량·재고의 공동 공개가 제한적 | 공개 OCEL은 파서/회귀, 실제 정답은 우리 엔진 fixture |
| 논문에서 공통 알고리즘 | ISO/협회 문서는 KPI 경계·계약·측정 책임을 강조 | 도메인별 판정 계약과 데이터 소유권 우선 |

출처: LK02/LK03 https://www.odette.org/uploads/resources/document/LK02_Key_Performance_Indicators_for_LSPs.pdf ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; SAP Signavio https://help.sap.com/docs/signavio-process-intelligence/onboarding-and-data-integration-guide/case-scope-run-outcome ; METRIS https://metris.us/services/turntime/TTGlossary.htm ; Celonis 사례 https://www.celonis.com/solutions/stories/astrazeneca-inventory-management ; ISO https://www.iso.org/standard/54497.html . 학술 부분은 기존 일반 보고서 참조.

권고 구현 순서(현재 소스 코드를 변경하라는 지시가 아니라 연구 제안):
1. 원래 엔진의 transport·stock·batch·ledger 경계 목록과 ID 사전을 작성한다. 실제 hook에 없는 관측은 not found/unknown으로 표시.
2. read-only event/movement/relationship/guard 원장을 구현하고 결정시점 상태와 사후 정답을 분리한다. 가상의 lot는 만들지 않는다.
3. §6의 adversarial fixture를 실제 엔진 harness에 이식하고 모든 conservation 및 ON/OFF guardrail을 검증한다.
4. 외부 OCEL 2.0 SQLite 및 실제 dwell-time/XES 자료에서 형식·시간 경계·집계 테스트. 고유 ID와 단위를 검증하고 추출 정책을 버전 고정한다.
5. F0/F1/F2/OC를 같은 holdout에 독립 구현으로 비교하고 독립 시드 block별 효과, 불확실성 및 유지비용을 측정한다.
6. 실제 진단 이득이 확인된 이후에만 배차 레버 적용을 별도 정책 실험으로 등록한다.

채택 판단: 현재 **계측 명세 및 데이터 모델 설계는 찬성**, 합성 산술 검산은 통과. 실제 엔진에 대해 차단 정확도·실행시간 개선·원장 무결성이 입증되었다는 주장에는 반대/보류. F2가 동일 정보를 보존하면 진단 결과가 동일할 수 있음이 이번 대조에서 드러났다. 이 경우 OCPM의 독립적 정확도 개선 주장은 기각해야 하며, 재사용 모델·관계 탐색 비용 감소 등의 별도 목표를 검증할 수 있다.

### 8.1 not found와 조사 한계

| 근거 공백 | 상태 |
|---|---|
| 공개 OEM 자료에서 자동차 인바운드 차량/도크/작지/재고 공동 이벤트와 정답 blocking | not found |
| 동일 현장, 동일 관측정보의 F2 대 OC 비교에서 차단 오차·CI·비용 개선 | not found |
| ISO/IEC/SEMI/VDA/VDI/ASTM/SAE의 해당 문제 공통 강제 기준 및 최소 임계치 | not found; 유료 전문 미확보 |
| Odette OA02/OT10 기술 부속서 필드별 전수 검사, OEM별 EDI 적용 버전 전체 | not found; 공식 소개/일부 OEM 원문 확인 |
| 항만·벤더 사례의 원시 분모, 전후 표본 구성·통제군·CI | 해당 사례별 not found 표시 |
| SAP 및 기타 JS/접근제한 페이지의 직접 본문 | 일부 검색 색인 본문에 한정; 일부 문서 판번호·날짜 not found |
| 시드 MDPI/ScienceDirect 직접 재열기 | 429/403, PMC CAPTCHA; 선행 보고서에서 확인한 대체 원문과 명시적으로 구분 |
| 모든 데이터 파일 다운로드·해시 재검산 및 도구/라이선스 구동 | not found / 미실행 |
| 실제 TAKT engine hook, 독립 SQL F2, oracle 분리 및 실제 판 재현 | not found / 미실행; Python 합성 상태 재생만 실시 |
| 배포 모집단 가중치, fault 빈도, 최소 반복 수, 효과 margin | not found / 사용자 판정 계약 필요 |
| 비용/OTIF 및 합법 제약 개선 | 이 보고서는 진단 계측 비교, 실제 정책효과 not found |

## 9. 최종 권고 매핑 — 현장 실무·표준·벤더 관점이 우리 사례를 바꾸는 점

| 변경할 것 | 출처(원문/공식 URL) |
|---|---|
| 납품 정확도·ASN·생산 정지를 별개 KPI로 유지하고 기존 OTIF/장부와 분모 분리 | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| 운송 시간창, 예외 통보, 적재율을 계약 단위로 정의; 예시 목표를 전 산업 목표로 사용 금지 | https://www.odette.org/uploads/resources/document/LK02_Key_Performance_Indicators_for_LSPs.pdf |
| 투어·정차·이벤트 키와 실제 운송 시작/끝, 계획/실적/정정 시각 계측 | https://help.sap.com/docs/SAP_S4HANA_CLOUD/588780cab2774a7ab9fffca3a7f919fe/88c1b15be15d4ecaa51e3442ad77b5ac.html ; https://help.sap.com/docs/PRODUCT_ID/c0c54048d35849128be8e872df5bea6d/1bbd769b2a2e46ceaa8c05ab5284afbf.html ; https://www.odette.org/resources/inbound-transport-track-trace-api |
| 출하/ASN/수취·품목 수량을 구분하고, 존재하지 않는 lot 식별자 금지 | https://www.vwgroupsupply.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/lieferscheindaten/vda_4987___global_desadv/VDA4987T2GlobalDESADV_VDA3.0_VW4.0_EN.pdf ; https://ref.gs1.org/standards/epcis/2.0.0/ |
| 예약 전 대기, gate 밖/안, 도크 점유 및 차량 경합을 별도 구간과 분모로 집계 | https://metris.us/services/turntime/TTGlossary.htm ; https://www.bts.gov/archive/port_performance/Multi_Association ; https://www.odette.org/resources/api |
| raw 동시 부족/경합과 실제 head·line·BOM 차단을 구별하고 unknown 표시 | https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/e9f1c0b7a068415b9359e3023d3cc9d6.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/25a41481f62e469ba0e61015a0d39d20/14e98d548238ed57e10000000a423f68.html ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| 재고·이벤트·charge ID 보존형 원장, 객체 기반 준비 + 평탄화 뷰 대조(F2) | https://www.ocel-standard.org/specification/overview/ ; https://help.sap.com/docs/signavio-process-intelligence/onboarding-and-data-integration-guide/getting-started-with-object-based-data-modeling ; https://help.sap.com/docs/signavio-process-intelligence/onboarding-and-data-integration-guide/case-scope-run-outcome ; https://my.celonis.com/pql47/en/count-distinct |
| 항만 KPI의 tail·측정경계 차이와 조달 성과의 비인과성 명시 | https://www.pmsaship.com/maritime-insights-blog/san-pedro-bay-port-dwell-time-february-2024 ; https://www.celonis.com/solutions/stories/accenture-purchase-to-pay-process-mining ; https://www.celonis.com/solutions/stories/astrazeneca-inventory-management |
| 공개 데이터는 도구/파서 및 경계 검증에 사용; 실제 차단 oracle로 전용 금지 | https://zenodo.org/records/8289900 ; https://doi.org/10.1016/j.dib.2024.110906 ; https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 ; https://www.ocel-standard.org/tool-support/libraries/pm4py/ |
| 동시 사건·공유 입고·미선택 주문·검열 fixture에서 먼저 반증; F2 동치 시 정확도 우위 기각 | 본 보고서 §6 자체 계산; 산업 경계 https://metris.us/services/turntime/TTGlossary.htm ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; 객체 형식 https://www.ocel-standard.org/specification/overview/ |
| 독립 seed block, paired CI, baseline 공유 및 고장 과대표집의 모집단 가중치 명시 | https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm ; https://anylogic.help/anylogic/experiments/parameter-variation.html ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| 진단 변경은 기존 비용 장부·법규·외부수요를 건드리지 않고, 정책 변경만 별도 시험 | 내부 프로젝트 계약(공개 URL not found); https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm ; https://anylogic.help/anylogic/experiments/parameter-variation.html |
