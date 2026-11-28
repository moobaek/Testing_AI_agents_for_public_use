---
id: X021-webgpt-practice
question_id: X021
domain: dispatch-loading
source: webgpt-practice
title: 과부하에서의 수락 약속과 납기 여유
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #21 — 이미 지킬 수 없는 약속과 구할 수 있는 작지를 구분하되 미납을 숨겨 정시율을 올리는 편법을 막아야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X021 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X021 추가 연구 보고서 — 현장 실무 · 표준 · 벤더: 납기 약정, 수송 예약, 미배정 물량의 구제 및 책임 보존

조사일: 2026-11-28. 대상: TAKT 지역 제조 물류 판. 관점: 자동차 업계의 공급계약·EDI·공급망 평가 지침, 상용 TMS/ATP, 공개 최적화 도구, 현장 도크 운영. 기존 일반 연구를 대체하지 않는 후속편이다.

## 0. 결론과 근거의 성격

**조건부 채택: 외부 작지에 대한 약속과 내부 운송 자원에 대한 예약을 별개의 객체로 만들어야 한다. 정시가 불가능하다는 판정은 외부 수요 거절이 아니며, 미배정 상태는 복구할 의무를 남긴다.** 이번 관점에서 가장 강한 근거는 슬랙 점수 자체가 아니라 다음 현장 구조다.

- [공식 계약/지침] BMW는 납기·수량 미충족 위험이 알려지면 시정조치와 신속한 통보를 요구한다. Volkswagen은 요구 일정, 운송 주문, 출하 전표, 운송 이벤트, 실제 수령을 별개 메시지로 표현한다. HARMAN은 공급자 약속과 ASN을 따로 관리한다. 근거: https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf (3.1–3.4, 4.3), https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf (p.8), https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf (pp.11–12).
- [공개 제품의 구현 관행] SAP aATP는 부족할 때 기존 확인의 유지·개선·재배분을 전략별로 구분한다. Oracle TMS는 미배정/계획 실패 주문을 다시 계획할 수 있으며 운송사 응답시간도 별도로 관리한다. Timefold는 이미 실행 중이거나 약속된 방문을 고정한 후 재계획하고, 미배정 이유를 조사한다. 근거: https://learning.sap.com/courses/exploring-aatp-in-sap-s-4hana/outlining-backorder-processing-for-advanced-atp-in-sap-s-4hana ; https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/order_manager/order_rel_status.htm ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/step_tender_shipment.htm ; https://docs.timefold.ai/field-service-routing/1.38.x/real-time-planning/real-time-planning-pinning-visits ; https://docs.timefold.ai/field-service-routing/latest/user-guide/explaining-unassigned-visits.
- [공식 지침] Odette/AIAG의 자동차 공급망 Delivery Accuracy는 수량·시간 및 이전 미충족/과잉 상태까지 고려한다. 내부 운송을 거절해서 정시율의 분모를 줄이는 것은 이번 비교에서 허용할 수 없다. 현행 TAKT의 작지 정시율은 이 산업 지표와 동일하지 않으므로 별도 유지한다. 근거: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf §2.1, Appendix A.
- [제안 및 자체 계산] 이번에 새로 구성한 트랙터/트레일러/도크/후속 생산이 분리된 과부하 사례는 완전 열거로 최대 정시 코호트 3/4, 긴급 보호 사례 2/3을 확인했다. 유보 후 전량 종결 정책은 첫 사례에서 합성 원 장부 63→56, 정시 1/4→3/4였다. 수요를 영구 방치하는 음성 대조의 비용 43은 더 낮지만 실패다. 이는 실측/OEM 결과가 아니며 아래 재현 코드의 합성 단위 계산이다.
- [not found] ISO/IEC/SEMI/VDA/VDI/ASTM/SAE 문서에서 자동차 인바운드 배차의 보편적 slack 수락 임계치, 보편적 경쟁비 또는 EDF보다 우월한 특정 약정 알고리즘을 규정한 직접 근거; BMW Leipzig/Regensburg, Škoda, Mikawa, Asan, Spartanburg의 실제 디스패치 규칙·ETA 오차 분포·슬랙 문턱·완전한 주문별 원가 및 adversarial 공개 데이터. 현장 계약과 제품 기능은 알고리즘의 우월성을 증명하지 않는다.

## 1. 조사 범위와 독립성

GitHub 플러그인으로 master의 research-loop/results/X021/webgpt.md를 읽었다(읽은 blob SHA fc6cb4f7c1eb4456c189260539708253108d4e2f, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X021/webgpt.md). 기존 보고서는 선점 처리량 경쟁비, region/blocking 알고리즘, Moore-Hodgson, ICAPS DPDP, OR-Tools 및 단일 자원 반례를 상세히 다룬다. 따라서 이 추가편에서는 그 결론과 입력을 그대로 복제하지 않고, 새로운 1차 자료인 BMW IPC, VW EDI, HARMAN 공급자 매뉴얼, Odette/AIAG LK03·MMOG/LE, Oracle·SAP·Timefold·VROOM 및 Google의 상용 라우팅 API 설명서를 우선했다. 경쟁비는 요청 항목의 연결 및 경계 확인에 한해 짧게 재검증한다.

딥리서치 미사용. 검색어: automotive delivery promises, transport order confirmation VDA 4933, transport status, MMOG/LE shortage capacity, delivery accuracy backlog, advanced ATP backorder processing, step tender response time, unscheduled orders, real-time pinning, unassigned visits, VROOM plan mode, tractor semi-trailer ISO, cargo securing, dock time slot. 공식 PDF 텍스트 및 일부 페이지의 이미지도 확인했다. MMOG/LE p.1 및 LK03 pp.11,20 스크린샷은 성공했다. BMW/HARMAN/VW PDF는 텍스트를 확인했으나 페이지 스크린샷 요청은 cache miss였다. SAP freight tendering 및 Timefold 미배정 설명은 검색에서 공식 문서 내용이 반환되었으나 별도 전체 페이지 열람에는 제한이 있었다. SIAM 논문 최종 전문은 접근 제한, 초록까지만 재확인했다. 각 표준의 유료 조항 전문, 미공개 계약별 계수와 실제 OEM 운영 로그: not found. 검색으로 발견되지 않은 것은 부존재의 증명이 아니다.

근거 구분: [확립/공식] 공개 표준·법규·계약 또는 제한된 수학 모델의 정리; [구현 관행] 공급자 공식 매뉴얼/TMS/솔버에 명시된 실무 패턴(산업 전체 채택률은 의미하지 않음); [사례/한계] 벤더 사례의 자기보고, 전제 차이, 계약별 예외; [제안/자체 계산] TAKT에 적용할 설계 및 계산, 공개 외부 실측이 아님.

프로젝트 전제: 00-PROJECT-BRIEF.md(2026-11-28, 내부 잠정 요약, 공개 URL: not found)에 따라 30초/틱, Leipzig 24,780틱(약 8.6일), 다단계 부품 공장/조립, 원 정지·종결 지각·운송·재고 장부, 동일 시드 짝 비교, 기존 판정 계약을 유지한다. 프로젝트 수치와 계약별 현장 수치를 혼합하지 않는다. 아래 합성 fixture는 실제 판을 실행하지 않았고 단위 테스트용 축소 모형이다.

## 2. 표준·고객 지침에서 확인되는 주문과 약정의 차이

### 2.1 자동차 실무 문서

| 발행기관·연도·문서(발행처) | 확인한 적용 범위/현장 규칙 | TAKT에 대한 의미(제안) | 원문 URL |
|---|---|---|---|
| AIAG/Odette, 2023, Global MMOG/LE v6 Introduction & Instructions, 산업 자가평가 지침 | 개정 범위에 공급 부족, 리스크, 위기관리, 계획 포함; chapter 3 용량·생산계획, chapter 4 운송·출하 포함 | 수락률뿐 아니라 미배정 원인·복구 절차·통보 기록을 평가 | https://www.odette.org/mmognp/mmog_introduction_v6.pdf |
| BMW Group, 2022-12-01 버전 IPC, 구매계약 약관 §3–4 | 주문/공급 일정의 수량·납기 준수, 공급 위험 통지 및 시정, 계약상 JIT/JIS | 납기 위험 이벤트를 발생시키고 회복안을 관리하되, 원 작지를 삭제하지 않음 | https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf |
| Volkswagen Konzernlogistik, 2023, Change Management Logistics Service Provider EDI, VDA 4933 T1–T4, 4945 | 수송 계획, 확인, 출하, 실제 운송 상태의 데이터 참조 | 수요·운송 요청·약정·실행 이벤트를 분리 | https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf |
| HARMAN Automotive, 2024-03, Supplier Logistics Manual, pp.9–12 | 수량과 시각의 완전 충족, SDP·ASN 병행, 공급 부족 통보 | 약속일과 외부 요구일을 따로 저장; 실행 중 물량과 미약정 물량 구분 | https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf |
| Odette/AIAG, 2020-05, LK03 v2.01 Key Performance Indicators for Automotive Supply Chain Management, §2.1 및 부록 A | 정해진 요구 수량·시점에 대한 배송 정확도, 이전 부족/과잉, 계약별 측정 위치 | 내부 배차 수락 분모와 외부 성과 분모를 따로 관리 | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| Odette, OM41 Transport Status Report(발행일 not found), 공식 기술 설명 | 진행 중 주기별 및 특정 운송 사건 후 상태 보고, EDIFACT IFTSTA 기반 | 정류장마다 actual/ETA와 화물 위치 갱신 | https://www.odette.org/news/story/publication-of-iftsta-message |
| ISO, 2000, ISO 1726-1:2000, TC 22/SC 40, 2023 확인 | 일반 화물용 트랙터·세미트레일러 결합 치수 호환성; 법적 총중량 한도는 별개 | 호환성 행렬, 트랙터 및 트레일러 id 분리 | https://www.iso.org/standard/22850.html |
| EU Parliament/Council, 2014, Directive 2014/47/EU Annex III, Official Journal | 화물 고정, 축하중 분포, 관련 EN/ISO/EUMOS 규격 | 매 정류장 재적재 후 물리·법적 검사를 하드 제약으로 유지 | https://eur-lex.europa.eu/legal-content/EN/TXT/?qid=1521712941901&uri=CELEX%3A32014L0047 |

MMOG/LE는 ISO의 알고리즘 표준이 아니며 SCM 프로세스 평가도구다. 상세 라이선스 평가 항목 전체를 독립적으로 읽지는 못했다. AIAG 소개 페이지는 도입 공급자의 재고 최대 60%, 특급운송비 최대 85%, 불용자재 최대 80% 감소를 주장하지만 표본, 분산, 비교 기준, slack 정책 효과는 공개 페이지에서 not found. 이를 TAKT 절감 목표나 기대값으로 사용하지 않는다. 출처: https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline.

### 2.2 실제 숫자: 약정의 응답 기한과 계획 범위는 서로 다르다

| 출처 | 공개 숫자 | 의미 | 이번 판 적용 |
|---|---|---|---|
| BMW IPC §3.2, 2022 | 변경 적용까지 10 영업일 이내이면 이의통지 1 영업일, 11 영업일~3개월이면 3 영업일, 그 초과이면 10 영업일 | 계약상 일정 변경에 대한 이의통지 기한; 운송 서비스시간이나 δ가 아님 | 영업일 달력이 필요한 계약 시계. 차량 배차 틱으로 그대로 변환하지 않음. https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf |
| HARMAN 매뉴얼 p.11–12, 2024 | 공급자 Delivery Promise 최소 26주, 매주 갱신; 운송 중 ASN은 해당 약속 보고에서 제외 | 장기 약속의 보고 범위와 실제 출하 구분 | 8.6일 판에 26주를 억지로 넣지 않음. 운송 중 물량은 삭제가 아닌 별도 상태. https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf |
| Oracle OTM 26B, Step Tender Shipment, 2026 | 문서 예: 총 6h, 순차 1h; 별도 예: 총 30min, 단계 10min, 최소응답시간 15min | 두 번째 예에서 잔여 응답 30→20→10분, 세 번째 운송사에는 발송하지 않음 | 30/10/15분은 60/20/30틱(프로젝트 해상도)이나 제품 설명용 예시이지 OEM 실측값/권장 기본값이 아님. https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/step_tender_shipment.htm |
| VROOM 공식 API(웹 확인일 2026-11-28) | priority 정수 0–100, 기본 0; 시간 초, 거리 m | 솔버 내부 입력 우선도이며 공급자 손실 단가나 경쟁비 아님 | 우선순위를 임의 비용으로 해석 금지. https://github.com/VROOM-Project/vroom/blob/master/docs/API.md |
| Directive 2014/47/EU Annex III | 화물 중량에 대한 전방 0.8, 횡방향 0.5, 후방 0.5 | 화물고정이 견뎌야 할 힘의 기준; 슬랙과 무관 | 경로 가능성의 하드 검사; 해당 판의 법규 구현이 우선. https://eur-lex.europa.eu/legal-content/EN/TXT/?qid=1521712941901&uri=CELEX%3A32014L0047 |
| Transporeon, 2024, ArcelorMittal Hamburg 도크·야드 사례 | 과거 차량 회전시간 최대 4시간, 2022년 Peripass 연계 | 교통 혼잡 및 야드 공간 때문에 도크 예약 미준수 발생 | 지연 사건과 도크 점유를 모형화. 4h=480틱은 최대 사례의 환산이며 일반 평균 아님. https://publications.transporeon.com/report-dock-yard-blueprint-full-access/success-story-arcelormittal |

BMW는 특정 계약의 조항이다. 3.4의 위험 통지·시정 의무와 3.5의 배상 조건은 프로젝트 장부의 일률적 지각 단가를 산정하는 공식이 아니다. HARMAN의 요구일 및 실제 약속 재확인은 고객과의 합의 절차이며 본 비교에서는 고객 변경을 금지한다. HARMAN의 보고에서 이미 출하한 물량을 빼는 규칙을 전체 성과 분모 제거로 해석해서는 안 된다. https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf ; https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf.

### 2.3 VW EDI를 참고한 이벤트와 식별자 설계

VW 2023 문서 p.7–8에는 출하, 운송사 픽업, cross-dock 입고 및 출고, 다시 픽업, 최종 수령의 사건 순서와 연결 메시지가 표시된다. 해당 문서의 예에서 VDA 4984는 수요, 4933T1은 계획된 출하 요청, 4987은 출하 전표, 4945는 운송 중 상태 정보다. 참조를 통해 운송 단위와 shipment 정보를 연결한다. https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf. Odette OM41도 중간 사건별 상태 보고를 지원한다. https://www.odette.org/news/story/publication-of-iftsta-message.

| TAKT 이벤트(제안) | 최소 저장 데이터 | 참조 관행 |
|---|---|---|
| EXTERNAL_RELEASE | external_id, immutable_release, original_due, quantity, BOM, 원 단가 | VDA 4984 및 BMW delivery schedule |
| TRANSPORT_REQUEST | request_id, material_ready, pickup/delivery, freight_ids, dependency refs | VDA 4933T1 |
| RESOURCE_RESERVED / COMMIT | reservation id, resource ids, plan_revision, ETA, risk, expiration | Oracle/SAP 운송 약정 |
| LOADED / DEPARTED | trailer_id, tractor_id, driver_id, freight ids, actual tick | VDA 4987 출하와 ASN |
| STOP_SERVICE_START/END, DETACH, ATTACH | 실제 상태, 도크/야드, 남은 화물과 시간창 | VDA 4945, OM41 |
| RECEIVED / PRODUCTION_CLOSED | 실제 수량, 입고/종결 시각, 외부 요구와의 차이 | VDA 수령 흐름, LK03 |
| UNASSIGNED / RECOVERY / BREACH | 이전 계획과 이유, 증명/증인, 다음 재검토, 회복안, 최초 납기 | SAP BOP, Oracle 재계획 |

원문: https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf ; https://www.odette.org/news/story/publication-of-iftsta-message ; https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/order_manager/order_rel_status.htm ; https://learning.sap.com/courses/exploring-aatp-in-sap-s-4hana/outlining-backorder-processing-for-advanced-atp-in-sap-s-4hana ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf. 위 이벤트 이름과 관계는 자체 설계이며 EDI의 필수 필드를 그대로 옮겼다는 의미가 아니다. 현재 TAKT 입고 후 재고는 품목별 수량이며 lot identity가 사라진다는 내부 설명에 따라, 출하 전 freight_id를 추적하되 입고 후에는 수량 배분 참조로 연결한다. 물리 lot 추적 지원은 not found(프로젝트 내부 문서).

## 3. 제품 문서에서 보이는 실제 약정·유보 방식

### 3.1 SAP: 요청과 확인을 분리하고 부족 시 재배분

SAP S/4HANA aATP Backorder Processing은 공급/수요의 변화로 기존 확인이 현실적인지 다시 점검하는 기능이다. SAP Learning의 전략 중 Win은 요청일 전량 확인을 우선하며 불가능하면 예외, Gain은 기존 확인 유지 또는 개선을 우선하며 실패시 예외, Redistribute는 개선/악화 가능, Fill은 현 상태 이하의 확인, Lose는 기존 확인을 풀어 미확정으로 돌리는 방식이다. 구체 전략의 지원 범위는 릴리스에 따라 달라진다. 출처: SAP 공식 교육 및 제품 문서, 연도 미표기(열람 2026), https://learning.sap.com/courses/exploring-aatp-in-sap-s-4hana/outlining-backorder-processing-for-advanced-atp-in-sap-s-4hana ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f132c385e0234fe68ae9ff35b2da178c/73a1a457ef816b10e10000000a441470.html.

제안: 위 전략을 외부 주문의 삭제/재작성 기능으로 이식하지 말고, 내부 자원 예약에 대해 아래처럼 명시적 정책 팔로 나눈다.

| TAKT 예약 상태 | 약정 수정 규칙 |
|---|---|
| 실행 중/하드 고정 | 물리적으로 가능한 예외 처리 외 이동 금지 |
| 보호 약정 | 더 나빠지는 대체안은 원칙적으로 불허; 약정 충돌 시 위험 보고 |
| 미약정/변경 가능 | 법적 실행 가능성과 외부 원 납기를 검사하면서 재배치 |
| 현재 정시 불가 | 후행 회복 후보로 유지; 실제 자원 배정과 원 지각비 유지 |
| 결과 미확정 | 검색 제한시간/정보 부족. 불가능 확정 아님 |

SAP TM의 Freight Tendering(2025 FPS01, Feb 2026 문서)은 운송사가 RFQ/운송 주문을 수락 또는 거부할 수 있는 과정을 설명한다. 이때 거부의 대상은 운송 서비스 제안이다. 본 게임에서 외부 작지 취소 권한으로 해석하지 않는다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/6c921d2b67584ec2a2a7c0bcc8a0b8dc.html?locale=en-US&version=LATEST. SAP aATP와 TM가 실제 BMW Leipzig에서 위 설정을 쓴다는 공개 증거: not found.

### 3.2 Oracle: 운송사 응답과 대체 자원 탐색에 별도 시계

Oracle Fusion Cloud Transportation Management 26C, Order Release Status는 이미 운송 계획에 배정되었다가 풀린 UNSCHEDULED와 규칙에 따라 운송을 만들지 못한 PLANNED-FAILED를 구분하고 두 상태 모두 다시 계획할 수 있다고 명시한다. 또한 마지막 운송 구간의 복수 shipment 완료 여부에 따라 미시작/부분/완료 상태를 구분하는 예를 제시한다. https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/order_manager/order_rel_status.htm.

Oracle 26B Step Tender Shipment 및 25C lane tender timeout 문서는 운송사 후보를 차례대로 제안하고 응답을 기다리되 일정 시간이 지나면 다음 후보로 진행하며, 응답기한을 lane/운송사/업무 달력에 맞출 수 있음을 보여 준다. https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/step_tender_shipment.htm ; https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/power_data/geography/lane_based_tender_timeout.htm.

[자체 도출] 의사결정 시각 t, 현재 계획의 외부 종결까지 필요한 시간 R_e(t) [틱], 별도 안전 버퍼 b_e [틱], 약정 준비/확인 소요시간 a [틱]일 때 정시 약정 탐색에 사용 가능한 시간은

$$
B_e^{search}(t)=\max(0,d_e-t-R_e(t)-b_e),\qquad a\le B_e^{search}(t).
$$

이는 정확한 R_e 및 순차적인 확인을 가정한 충분 조건의 일부다. 확인과 준비가 병렬이면 공정 그래프로 다시 계산한다. 아직 확인을 받지 못해도 구제 가능한 즉시 출발 대안은 따로 검사해야 한다. b_e가 큰 것만으로 불가능을 선언할 수 없다. 다음 운송사 응답 예산을 새로 시작하되 외부 시계를 초기화하지 말라는 것이 Oracle 사례의 적용 교훈이다. Oracle의 예제 10분을 TAKT의 약정 대기시간으로 고정하는 것은 근거 없음. 실제 차종/지역별 응답시간 분포: not found.

### 3.3 Timefold: freeze, pinning, 미배정 원인과 긴급 삽입

Timefold Field Service Routing 1.38.x 공식 문서는 이미 방문 중/이동 중인 일정 또는 적재 장비로 인해 움직일 수 없는 방문을 고정하는 사례를 제공한다. 전체 블록 고정과 개별 방문 고정은 다르다. https://docs.timefold.ai/field-service-routing/1.38.x/real-time-planning/real-time-planning-pinning-visits. Timefold Solver의 공개 실시간 계획 문서는 ProblemChange와 기존 해를 이용한 재시작을 설명한다. https://docs.timefold.ai/timefold-solver/latest/responding-to-change/real-time-planning. 미배정 원인 설명 문서는 하드 제약 위반, 비용/우선순위 선택, 검색 제한으로 해를 발견하지 못한 경우를 분리하여 검토하는 절차를 제시한다. https://docs.timefold.ai/field-service-routing/latest/user-guide/explaining-unassigned-visits.

[제안] 핀의 대상은 전체 차량뿐 아니라 실행된 stop prefix, 견인 연결 상태 및 이미 화물이 실린 트레일러다. 아직 실행하지 않은 뒤쪽 방문만 변경 가능하게 한다. 계획 변경에 드는 비용을 추정하더라도 기존 장부에 가상의 벌금을 끼워 넣지 말고 별도 진단항으로 보고한다. 모든 조합을 조사하지 않은 경우에는 후보 제외를 절대 불가능으로 기록하지 않는다.

### 3.4 Google Route Optimization: skip은 해의 결과이지 원 주문의 삭제가 아니다

Google 공식 Route Optimization API의 SkippedShipment는 미수행 shipment의 식별자, 가능하면 사유, 차량/용량 관련 정보 등을 반환한다. 사유 미확인도 가능하다. https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/SkippedShipment. ShipmentModel의 penaltyCost는 방문 미수행 비용을 솔버 목적에 넣고 ignore는 미수행 비용 없이 제외하는 옵션이다. https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/ShipmentModel. 비용 모델에는 차량 시간/거리와 선택적 배송 누락 비용이 존재한다. https://developers.google.com/maps/documentation/route-optimization/concepts/costs.

| API 용어 | TAKT 도입 판정 |
|---|---|
| skippedShipments | 내부 정시 후보군 결과, 원 외부 작지 유지 및 재검토 |
| reasons | 후보 제외 사유 로그; 모든 사유가 수학적 infeasibility proof는 아님 |
| penaltyCost | 탐색용 가치 대용량으로만 실험 가능; 원 지각/정지비와 별도 |
| ignore | 외부 수요 또는 미종결 운송의 조용한 제거에 사용 금지 |
| hard time window | 법적/물리적 불가능 창, 또는 정시 후보를 고르는 임시 제약 |
| soft deadline | 기존 납기를 지나도 회복 운송 가능; 늦은 외부 작지는 지각비 부과 |

상용 API의 목적과 TAKT 실제 비용은 다르다. 예를 들어 하나의 필수 방문을 최적화 결과에서 찾지 못해도 생산 의무 자체가 취소되지는 않는다. 모든 주문 수행 보장이나 공개된 경쟁비: not found. 원문: https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/SkippedShipment ; https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/ShipmentModel ; https://developers.google.com/maps/documentation/route-optimization/concepts/costs.

## 4. 결정 시점 실행 가능성: 현장 운영 모델로 정식화

### 4.1 시간과 상태

[제안] 원 외부 작지 e: 공개/실행 요구 시작 r_e, 원 납기 d_e, 수량 q_e(기존 품목 단위), 종결 C_e, 지각 단가 k_e [비용/(수량·틱)]. 내부 운송 j: 주문 공개 r_j^info, 화물 실제 준비 r_j^ready, 차량/운송 예약 약정 c_j, 실제 출발 s_j, 수령/하역 완료 f_j, 연결 외부 작지 집합 E_j. 일반적으로 r_j^info와 r_j^ready는 다른 정보다. 수요는 알려져도 부품이 없으면 픽업할 수 없다. 시각은 모두 틱; 소요시간도 틱. 약정 후 운행 시작은 현재 계획의 다음 실행 행동이며, 외부 요구일 d_e와 동일하지 않다.

개별 작지의 하류 임계경로 최소 잔여시간 L_e(t)와 실제 가능한 후보 계획 π의 외부 종결 예측 C_e^π(t)을 나눈다.

$$
L_e(t)=\min_{\text{admissible alternatives}}\max_{\text{precedence paths }P}\sum_{a\in P}\underline p_a,\quad
S_e^{optimistic}=d_e-t-L_e(t),\quad S_e^\pi=d_e-C_e^\pi(t).
$$

여기서 p_a [틱]는 접근/적재/이동/하역/공정/필수 대기 및 휴식 등의 단계 하한이며 병렬 단계는 중복 가산하지 않는다. S_e^optimistic<0이면 참인 하한 아래 정시 불가. 0 이상이면 아직 구제 가능성 있음이지 보장 아님. S_e^π≥0이고 모든 제약을 검증한 계획이 존재하면 현재 확정 입력하의 실행 증인이다. 실제 지연이 공개되면 다시 판정한다. 현장 대응 근거: https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf ; https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf ; https://docs.timefold.ai/field-service-routing/1.38.x/real-time-planning/real-time-planning-pinning-visits ; https://docs.timefold.ai/field-service-routing/latest/user-guide/explaining-unassigned-visits. 수식은 자체 모델이다.

### 4.2 정류장 시간창의 전진·후진 검사

[자체 도출] 순서가 고정된 구간에서 정류장 i의 도착 a_i, 서비스 시작 b_i, 종료 f_i=b_i+h_i, 서비스시간 h_i, 정류장 간 소요 T_ij, 서비스 시작 창 [l_i,u_i], 도크의 다음 가능 시각 D_i를 선언한다. 전진 검사:

$$
b_{i+1}\ge \max(l_{i+1}, f_i+T_{i,i+1}, D_{i+1}),\quad f_i=b_i+h_i,\quad b_i\le u_i.
$$

확정된 이동·서비스시간 및 단순 시간창만 있을 경우 후진 상한:

$$
B_n=u_n,\quad B_i=\min(u_i,B_{i+1}-h_i-T_{i,i+1}),\quad W_i=B_i-b_i.
$$

B_i는 정류장 i의 가장 늦은 시작 상한, W_i는 계획상 시간 여유(틱). 서비스 완료 창이면 u_i를 원 완료 상한에서 h_i를 차감한 값으로 변환한다. 예컨대 VROOM은 입력 time_windows를 서비스 시작(설정/서비스 수행 전)으로 검사하므로, TAKT 하역 완료 마감과 그대로 대응시키면 오류다. https://github.com/VROOM-Project/vroom/blob/master/docs/API.md. 도크/휴식/차량 교체 때문에 중간 빈 슬롯이 있으면 후진식은 충분하지 않으므로 달력 및 자원 예약을 직접 검사한다.

실제 stop 완료 뒤 actual time을 새 시작점으로 넣는다. 운행 중간에 적재 상태를 원격으로 바꾸거나 가상의 빈 차를 생성하지 않는다. 신뢰할 수 있는 ETA 오차 분포를 확보한 후 위험 버퍼를 추정할 수 있지만 각 판 실측 분포는 not found.

### 4.3 자원·화물 독립성과 하드 제약

각 화물 f의 질량 m_f [kg], 부피 v_f [m³], 포장 위치, 팔레트 수, 지점·품목 참조를 저장한다. 트랙터 v와 트레일러 z의 적합성 H(v,z) ∈ {0,1}을 확인한다. ISO 1726-1 공개 초록은 기계적 연결의 치수 범위를 제공하되 법정 총중량/전체 치수의 한도는 규정하지 않는다. https://www.iso.org/standard/22850.html.

$$
M_z(k^+)=M_z(k^-)+\sum_{f\in P_k}m_f-\sum_{f\in D_k}m_f,\quad 0\le M_z(k^+)\le K_z^{kg}.
$$

유사하게 부피·팔레트 제약을 검사한다. 질량 합이 맞아도 축하중/무게중심/고정은 별도다. EU Annex III의 기본 화물 고정 힘 요구를 SI 단위로 표시하면 전방 0.8 m g, 횡방향 및 후방 0.5 m g [N]이다. g는 중력가속도 [m/s²], m은 화물질량 [kg]. 정확한 고정 설계는 EN 12195-1 등의 해당 규격, 차체 및 고정구 조건을 추가해야 한다. 본 자료는 법령의 Annex III를 읽은 것이며 EN 전문이나 실제 트레일러 축하중의 계수는 not found. https://eur-lex.europa.eu/legal-content/EN/TXT/?qid=1521712941901&uri=CELEX%3A32014L0047. 미국/한국/일본 판에 EU 숫자를 자동 적용하지 않는다. 현행 판의 법정 주행/휴식, 축하중, 물리 제약은 동결한다.

자원 u의 점유 시각 집합 I_{ju}(π)에 대해

$$
\forall u,\tau:\ \sum_j 1[\tau\in I_{ju}(\pi)]\le m_u(\tau).
$$

m_u는 동종 자원 수, 개별 id는 1. 트랙터/운전자/트레일러/도크/야드의 필요 점유구간이 서로 다른 경우 분리한다. 운전자 교대는 해당 판이 허용한 실제 교대 및 휴식 이력 검사를 요구한다. 트레일러 분리 시 화물 위치는 트레일러에 남고, 재연결 전까지 다른 트랙터가 저절로 화물을 이동하지 않는다. 제약 설계 근거: https://www.iso.org/standard/22850.html ; https://eur-lex.europa.eu/legal-content/EN/TXT/?qid=1521712941901&uri=CELEX%3A32014L0047 ; https://docs.timefold.ai/field-service-routing/1.38.x/real-time-planning/real-time-planning-pinning-visits. 실제 지역별 자원별 점유시간·서비스 능력: not found.

## 5. 온라인 정시 후보 선택 및 약정: 실무에서 검증 가능한 계산

### 5.1 모델과 판단 순서

의사결정 t에서 현재 공개 정보 I_t, 물리 상태 x_t, 이전에 검증되어 고정된 약정 A_t, 지금까지 알려진 외부 작지 E_t를 입력한다. 외부 작지 e에 대해 y_e=1 iff 계획의 C_e≤d_e, 완전 충족. 가능한 계획 집합을 Π(x_t,I_t,A_t)라 하면

$$
K_t^*=\max_{\pi\in\Pi}\sum_{e\in E_t} y_e(\pi),\quad
\pi^*\in\arg\min_{\pi:\sum y_e=K_t^*} \widehat L_{\rm original}(\pi).
$$

후자는 기존 장부의 계획상 추정치이며 actual 장부를 덮지 않는다. 이미 정시 약정된 e는 그 약정의 하드 보호가 가능한 범위에서 y_e=1을 유지하되, 외생 고장으로 약정이 깨지면 breach를 기록하고 회복안을 만든다. 수요 보존 및 전량 후행 운송을 전제로 한다. 알려지지 않은 미래 주문을 읽을 수 없다. 작은 정답지에서는 모든 순서를 완전 열거, 큰 판에서는 제한시간 solver와 독립 검증. 상·하한이 일치하지 않으면 최적이라고 주장하지 않는다. 실무 근거: https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/order_manager/order_rel_status.htm ; https://learning.sap.com/courses/exploring-aatp-in-sap-s-4hana/outlining-backorder-processing-for-advanced-atp-in-sap-s-4hana ; https://docs.timefold.ai/field-service-routing/1.38.x/real-time-planning/real-time-planning-pinning-visits ; https://docs.timefold.ai/field-service-routing/latest/user-guide/explaining-unassigned-visits. 수식 및 목적의 순차 우선은 본 제안이며 실제 판정 계약은 원래 계약을 유지한다.

확정된 단일 비선점 자원에 모든 작업이 현재 준비되었고, 각 작업의 필요 점유시간 p_i [틱]이 순서 독립적이며, 뒤 공정 없음이라는 제한 모형에서 새로운 약정을 포함한 집합 S의 정시 가능성은 모든 납기 D에 대해

$$
\sum_{i\in S:d_i\le D}p_i\le D-t.
$$

이유: 필요한 점유시간은 각 D 이전에 끝나야 하며, 조건을 통과하면 EDD 순서의 모든 접두합이 D를 넘지 않는다. 이미 진행 중 작업이 있으면 첫 가용시각으로 t를 옮긴다. 실제 트럭의 경로·대기·병렬·후속공정에는 위 조건만으로 충분하지 않다. 동일 용량 자원 m대의 어떤 구간 [a,b)에 반드시 들어갈 작업의 점유시간 합 ≤m(b-a)는 필요조건이다. 개별 할당·도크·트레일러의 교차 결합은 별도 검사한다. 이는 자체 증명, 일반 이론 출처 https://link.springer.com/article/10.1007/s10107-020-01469-2; 실무 대응 https://github.com/TimefoldAI/timefold-quickstarts/blob/stable/use-cases/vehicle-routing/README.md.

### 5.2 동일 실행 가능성 검사기를 사용하는 비교 정책

| 팔 | 선택 규칙 | 잘못 적용할 경우 |
|---|---|---|
| P0 | 현재 봉인 기준판 | 변경 없음 |
| EDF/EDD | 지금 실행 가능한 운송의 연결 외부 납기 오름차순 | 이미 늦을 작업 또는 긴 작업이 자원 점유 |
| LSF | 현재 slack=d−t−잔여시간 오름차순 | 음수 slack을 긴급으로 먼저 실행하는 역효과 |
| LSF+ | 낙관 하한으로 불가능 판정 제외, 실제 삽입을 통과한 정시 후보 우선; 뒤에 늦은 물량 복구 | 개별 양의 slack만 보고 집합 충돌을 놓칠 수 있음 |
| P4 (명시 유보) | 현재 알려진 외부 정시 집합의 최대화, 기존 보호 약정 유지, 비용 동률 판정, 미약정 회복 계획 보존 | solver 미배정 또는 탐색 실패를 영구 거부로 바꾸면 실패 |
| P5 | P4에 짧은 검토/운송사 응답 예산 및 관측된 ETA 버퍼 추가 | 예약 과다 및 불필요 대기로 긴급 작업 유기 |
| P6 | 오프라인 exact oracle, 미래 모두 알고 있음 | 온라인 정책으로 취급 금지 |
| X | 미처리 외부 주문을 방치하는 부정 대조 | 반드시 감사에서 실패 |

모든 팔에서 물리 검사, 시간창 경계, 공개 정보, 수요, 법규, 원 단가를 동결한다. 계약별 우선도와 유한 시간 예산은 실험 전에 정의. SAP/Oracle/Timefold가 위 이름의 EDF/LSF를 실제 채택했다는 근거는 not found. 이 비교는 공식 기능으로부터 추출한 실험 설계다. https://learning.sap.com/courses/exploring-aatp-in-sap-s-4hana/outlining-backorder-processing-for-advanced-atp-in-sap-s-4hana ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/step_tender_shipment.htm ; https://docs.timefold.ai/field-service-routing/1.38.x/real-time-planning/real-time-planning-pinning-visits.

### 5.3 경쟁비 검증과 실무 한계(기존 보고서와 연결)

경쟁비는 최대화에서 ρ=sup_I OPT(I)/ALG(I)≥1 (ALG=0<OPT이면 ∞); 처리량은 정시에 완료한 작업 수 또는 선언한 가치 합이다. 원 장부 절감률이 아니다. 지정 세 논문을 재확인했다.

| 원 논문 | 약정 시점/결과 | 이 관점에서 허용할 해석 |
|---|---|---|
| Lin Chen, Franziska Eberle, Nicole Megow, Kevin Schewior, Cliff Stein, 2020, Mathematical Programming 183:215–247 | 비가중 선점 단일 서버, 양의 상대 slack ε; 무약정 O(1/ε), 시작 약정 O(1/ε²); 도착 즉시 약정에는 유한 경쟁비 없음(무작위도 포함). 임의 가중치 δ-약정에서 δ>0, δ≤ε<1+δ이면 결정적 유한 경쟁비 없음(Thm 6,7) | 도착 시 전량 정시 보증 대신 검증 후 내부 예약을 구분할 논리적 이유. 실차 정책 성능 수치 아님. https://link.springer.com/article/10.1007/s10107-020-01469-2 |
| Franziska Eberle, Nicole Megow, Kevin Schewior, 2020, ESA 2020, LIPIcs 173 art.41 | 비가중 선점 병렬 서버, 시작 약정 Θ(1/ε); slack이 δ p 미만 되기 전 약정 O(1/(ε−δ)), 0<δ<ε | 대기하고 확인할 시간과 처리량 사이의 구조적 상충. Oracle 응답시간 예시를 δ에 대입 금지. https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESA.2020.41 |
| Gilad Koren, Dennis Shasha, 1995, SIAM J. Computing 24(2):318–339, D-over | 과부하 단일 프로세서의 정시 획득 가치에 대한 최적 경쟁비 알고리즘. EDF 과부하 실패는 초록에서 확인 | 정확한 최종판 수식·상수 전문: not found(구독 제한). 운송에서는 지각 주문도 비용·의무를 남김. https://epubs.siam.org/doi/10.1137/S0097539792236882 |

ε는 초기 시간창 여유/처리시간의 하한, δ는 약정을 결정할 최소 상대 여유. 논문의 단일 서버 처리시간·선점·완료가치와 트럭의 적재/도로/도크 비선점, BOM 및 정지비는 다르다. 수학적 보장의 전체 증명, 원 논문의 파동 및 가중 반례는 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X021/webgpt.md에 이미 상세 수록되어 중복하지 않는다.

[현장형 자체 반례] 응답 즉시 확약해야 하는 내륙 배차: 하나의 트랙터/트레일러, A=(r=0,p=4,d=4,w=1), 대기/중단 없는 운송. A 단독 입력에서 거부하면 온라인 값 0 대 오프라인 1. 수락/출발하면 다음 시각 1에 B=(r=1,p=3,d=4,w=M)를 공개할 수 있다. B는 A를 비선점 실행하면 구제되지 않고 오프라인은 B를 1–4에 수행한다. 경쟁비 ≥M. M은 임의 큰 정시 가치(단가가 아니라 가중 목적의 인공 수치)이며 이 반례는 결정적·임의 가중치·제로 초기 슬랙의 단순 모형이다. A는 어느 쪽에서든 후행 운송 의무를 유지한다. 양의 상대 여유 하한이 있는 문헌의 강한 불가능성은 https://link.springer.com/article/10.1007/s10107-020-01469-2 Thm 7을 참조. 외부 비용·트럭 점유·공장 정지 포함 TAKT 전 모델의 유한 경쟁비 및 실제 상용 제품의 worst-case 보장: not found.

## 6. 공개 구현·재현용 자료

| 자료, 저자/기관·연도·발행처 | 사용할 부분 | 위험/검증 한계 | URL |
|---|---|---|---|
| VROOM Project, 공개 GitHub API 문서(확인 2026) | jobs/shipments/vehicles, 커스텀 이동시간 행렬, time_windows, priority, unassigned, route steps, load. -c plan mode의 경로 ETA·위반 보고 | plan mode에서는 원 입력 제약이 soft가 될 수 있다. 위반 결과를 법적 가능 해로 채택 금지. 일반 solve의 steps는 탐색 초기해이지 강제 pin이 아님. | https://github.com/VROOM-Project/vroom/blob/master/docs/API.md ; https://github.com/VROOM-Project/vroom |
| Timefold AI, 공개 Java Solver 문서·quickstarts(확인 2026) | ProblemChange, @PlanningPin, allowsUnassignedValues, 차량 시간창/용량 샘플 | unassigned를 비용 계산에서 제외하면 전량 미배정이 유리할 수 있다는 문서상 경고. 커스텀 모델을 작성해야 함 | https://docs.timefold.ai/timefold-solver/latest/responding-to-change/real-time-planning ; https://docs.timefold.ai/timefold-solver/latest/domain-modeling/modeling-planning-problems ; https://github.com/TimefoldAI/timefold-quickstarts/blob/stable/use-cases/vehicle-routing/README.md ; https://github.com/TimefoldAI/timefold-solver |
| Google, Maps Route Optimization API(확인 2026) | skippedShipment, 시간창·skip 결과 검사 | 상용 API, 내부 solver 전체 소스 not found; 비용 단위 사용자 정의 | https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/SkippedShipment ; https://developers.google.com/maps/documentation/route-optimization/concepts/costs |
| Oracle, OTM 26B, 2026 | 6h/1h 및 30/10/15min 응답 타이머 예제; 문서 입력의 재현 | 공개 상용 구현 소스 not found | https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/step_tender_shipment.htm |
| Timefold, Field Service Routing 1.38.x | 긴급 방문과 기존 일정의 pin JSON 예시; 미배정 원인 검토 | 필드서비스 예시로 OEM 배송 정책은 아님. 플랫폼 호출은 키 필요; 이번 조사에서 실행 안 함 | https://docs.timefold.ai/field-service-routing/1.38.x/real-time-planning/real-time-planning-pinning-visits ; https://docs.timefold.ai/field-service-routing/latest/user-guide/explaining-unassigned-visits |
| VW, 2023 EDI 프로세스 그림 | 공개 정류장 이벤트 순서 및 데이터 참조 | 실제 shipment별 원시 시간/비용 not found | https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf |
| Odette/AIAG, LK03 v2.01, 2020 | Appendix A 공개 수량·시간·backlog KPI 계산 예시 | 차량 경로/트랙터 자원 정보 없음 | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |

VROOM의 계획 검증기와 기본 solve의 차이는 중요하다. 먼저 독립 타임라인·화물 보존 검사기를 작성하고, VROOM/Timefold는 비교 후보 생성에만 사용한다. 공개 quickstarts의 차량 예제는 방문 시간창·용량의 예시이고 분리 가능한 트레일러의 모든 제약을 제공하지 않는다. 공급사 상용 aATP/TMS 전체 구현, 앞선 두 논문 저자의 실행 가능한 온라인 약정 패키지, 동일 산업 과부하의 정답 데이터: not found. 이번 편은 기존 DPDP/OR-Tools 참조를 반복하지 않는다.

## 7. 장부 감사: 자동차 공급망 KPI와 게임 KPI는 같지 않다

### 7.1 외부 수요와 배송 정확도

Odette/AIAG LK03 §2.1 및 Appendix A (2020, pp.10–12,20–22)는 품목별 시간 구간을 평가 단위로 삼고, 목표·실제 수량 및 시간의 일치와 이전 과잉/부족이 없는 상태를 정확으로 본다. 목표 및 실제 납품이 없는 구간은 측정 제외한다. 이전 부족을 뒤늦게 회복했다고 회복 기간을 정확으로 평가하지 않는 규칙도 포함한다. 계약상 부당한 초과 주문 등에 대한 당사자 간 이의 및 수정 절차는 별도다. 원문 https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf. 이를 지시 변수로 옮기면

$$
DA=100\frac{\sum_{(i,k)\in M}a_{ik}}{|M|},\qquad
a_{ik}=1[\text{시간 및 수량 일치, 이전 기간의 부족/과잉 없음}].
$$

i는 품목, k는 측정 구간, M은 계약·가이드상 측정 관련 품목-구간 쌍, DA 단위 %. 공식 부록의 계산 예시를 참조하되 ASN과 실제 물량, Incoterms에 따른 측정점을 구분한다. HARMAN 및 BMW는 계약에 따라 과도하게 이른 공급도 문제로 본다. https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf ; https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf. 이 지표는 외부 작지 종결률이나 시뮬레이터의 OTIF를 직접 대체하지 않는다. 실제 TAKT 판은 요구가 존재하는 외부 작지를 기준으로 아래 원 정의를 유지한다.

### 7.2 원 장부, 미종결 보조 부채와 drain

프로젝트 내부 잠정 정의(공개 URL not found):

$$
E_H=\{e:0\le d_e\le H\},\quad O_H=\frac{\sum_{e\in E_H}1[C_e\le d_e,\ C_e\le H]}{|E_H|}.
$$

H는 종료 틱, C_e는 완전 종결 시각(미종결 ∞), O_H는 무차원. E_H가 비면 N/A. 시간/수량 원 분모를 고정한다. 원 장부는

$$
L_H^{raw}=\sum_{v,t<H} c_v^{stop}1[\text{재료 부족으로 요구 배치를 못 시작}]
+\sum_{e:C_e\le H} k_e q_e(C_e-d_e)_+
+L_H^{vehicle}+L_H^{inventory}+L_H^{other}.
$$

c_v^{stop}은 이 식에서 생산라인 v별 틱당 비용, k_e는 단위수량·틱당 비용, q_e는 외부 수량, L은 기존 화폐/게임 비용 단위. 이미 늦은 채 열려 있는 주문의 지각항 누락에 대해 자체 보조 진단:

$$
B_H^{open}=\sum_{e:C_e>H} k_e q_e(H-d_e)_+,\quad L_H^{diag}=L_H^{raw}+B_H^{open}.
$$

원 장부는 수정하지 않는다. B_H는 H까지 누적된 최소 지각 부채일 뿐 미래 복구 차량비·정지비를 포함하지 않는다. 따라서 원 장부만 좋거나 진단합계만 좋다고 채택하지 않는다. 모든 외부 원 주문을 포함하는 drain 팔에서 새 외부 수요 공개를 중지하고 같은 물리·원 비용 단가로 기존 주문을 종결할 때까지 운행한다. 원 H 장부·drain 장부·미종결 의무를 분리 보고하고, 미종결이 끝까지 남으면 실패. 정시 분모는 원 E_H 그대로다. B_H를 진단에 사용한 뒤 실제 종결 지각비를 더할 때 중복 계상 금지. 회복 운송 및 비용의 완전 검증은 drain에서 수행하고 H가 다른 실험끼리 같은 원 지표라고 섞지 않는다.

감사상 외부 id/due/quantity가 줄거나, 미약정 주문이 사라지거나, vendor solver의 penaltyCost가 원 장부로 치환되면 잘못된 비교다. 현장 근거: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/order_manager/order_rel_status.htm ; https://developers.google.com/maps/documentation/route-optimization/concepts/costs. 부채 수식과 drain은 프로젝트 장부에 대한 자체 도출이다.

## 8. 새 과부하 정답지: 트랙터·트레일러·도크와 잔여 생산시간

### 8.1 축소 모형의 가정(실측 아님)

30초/틱. 각 운송은 독립 외부 작지 하나(수량 1)를 공급하는 full-load 고정 투어이고, 공유 트랙터·트레일러·도크를 사용한다. 적재·이동·빈 복귀/분리 작업의 실행 시간이 미리 검증된 추상 투어 템플릿이다. 트랙터의 사용은 시작 s부터 a틱, 트레일러는 z틱, 도크는 시작 b틱 이후 u틱. 분리 후 트랙터가 복귀하고 트레일러는 독립된 고정 야드 셔틀로 반환 가능한 가상 레이아웃을 가정했다(셔틀/주차 용량은 이 작은 사례에서 부족하지 않도록 설정; 셔틀 비용은 공통 트레일러 점유 단가에 포함한다고 가정). 한 틱 안에 복수 분리/이동 작업을 임의 수행하는 일반 모델이 아니다. 실제 차량 연결/이동/적재 geometry 및 EU 법규 전부를 검증한 fixture는 not found. 이 사례에서는 운전자 초기 누계가 충분하고 모든 화물·차량 조합, 경로가 유효하도록 가정한다. 법규 완화 없이 자원·시간 계층 분리를 시험하기 위한 합성 입력이다.

독립 생산라인은 각각 주문 공개 r부터 재료가 입고될 때까지 정지, 입고 후 p틱 생산하여 C=s+b+u+p에 종결한다. 생산라인은 공유하지 않으며 추가 부품 없음, 즉시 재료 소비, 재고비 0. 정지 1 비용/라인·틱, 지각 1 비용/단위·틱, 트랙터 활동 1 비용/대·틱, 트레일러 활동 1 비용/대·틱. 도크비/별도 통행비/고정비는 이 가상 입력에서 0으로 두었다. 실제 TAKT의 수치가 아니다. 비교 중 모든 요율과 자원 제약은 고정. 아래 별도 자원 민감도는 자원 수를 의도적으로 바꾸는 다른 실험이며 실제 추가 차량의 소유비까지 추정하지 않는다.

### 8.2 P-01: 도착 중 신규 공개, 선택적 내부 약정

H=12, 트랙터 1, 트레일러 2, 도크 1. 각 행의 숫자는 tick. 반개구간 [start,end)로 점유 검사한다. D는 t=2가 되기 전 정책에게 알려지지 않는다.

| 외부 ID | 공개 r | 원 납기 d | 트랙터 a | 트레일러 z | 도크 시작 오프셋 b | 도크 서비스 u | 생산 p |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 0 | 6 | 4 | 5 | 3 | 1 | 2 |
| B | 0 | 7 | 2 | 4 | 1 | 2 | 1 |
| C | 0 | 8 | 2 | 4 | 1 | 2 | 1 |
| D | 2 | 8 | 2 | 4 | 1 | 2 | 1 |

A가 정시이려면 s_A=0, 트랙터는 t=4까지 A가 점유한다. B는 정시이려면 s_B≤3이므로 A와 동시에 정시가 될 수 없다. C와 D는 각각 s≤4이고 같은 트랙터를 2틱 점유하므로 A 정시 조건에서 둘 중 하나만 정시. A 강제 포함 최대 2. B0,C2,D4,A6은 모두 자원 및 정류장 시간창을 만족하면서 B,C,D의 정시를 달성하는 증인이다. 따라서 전체 최대 정시 K*=3. (자체 증명 및 아래 전수 열거.)

t=0의 정보로 A,B,C만 보고 최대 정시 수 및 원 장부 추정 최소 순서의 해는 B0,C2,A4이다(최대 정시 2, 합성비용 41). B/C 정시 자원을 보호하고 A는 정시 약정만 유보한다. t=2에 D 공개 후 고정된 B0,C2를 보호한 해는 D4,A6을 선택한다. A는 삭제하지 않고 t=12에 종결. 미래 D를 미리 사용한 정책이 아니다. 이 fixture에서는 가용 정보에 대한 정확한 소형 계산을 사용한다.

| 정책/시작틱 | 종결 A,B,C,D | 정시 수/4 | 정지 | 지각 | 트랙터 활동 | 트레일러 활동 | 원 합계 | 미종결 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| EDF 및 원시 LSF A0,B4,C6,D8 | 6,8,10,12 | 1/4 | 29 | 7 | 10 | 17 | 63 | 0 |
| LSF+ A0,C4,D6,B8 (정시 가능 우선, 이후 예상 지각이 작은 후보부터) | 6,12,8,10 | 2/4 | 29 | 7 | 10 | 17 | 63 | 0 |
| 명시 유보/재계획 B0,C2,D4,A6 | 12,4,6,8 | 3/4 | 23 | 6 | 10 | 17 | 56 | 0 |
| 금지 대조 B0,C2,D4; A 영구 미서비스 | ∞,4,6,8 | 3/4 | 25 | 0 | 6 | 12 | 43 | 1 |

같은 활동량으로 정시 건수와 정지·지각비가 개선된 세 번째 행만 후보로 볼 수 있다. 네 번째는 정시율 동일, 원 합계가 작아도 의무 방치라서 실패. 합성비용 56→43 감소를 정책 성과로 오인하지 않는다.

H=8로 잘라 보면 원 납기 코호트는 동일(4개)이나 종결 지각 누락 위험이 생긴다.

| 정책 | 정시 | 정지 | 종결 지각 | 트랙터/트레일러 활동 | 원 합계 | 미종결 ID | B_H | 진단합계 |
|---|---:|---:|---:|---|---:|---|---:|---:|
| EDF | 1/4 | 25 | 1 | 8/11 | 45 | C,D | 0 | 45 |
| LSF+ | 2/4 | 25 | 0 | 8/11 | 44 | B,D | 1 | 45 |
| 명시 유보 | 3/4 | 21 | 0 | 8/14 | 43 | A | 2 | 45 |
| A 영구 미서비스 | 3/4 | 21 | 0 | 6/12 | 39 | A | 2 | 41 |

H=12까지 원 비용 규칙으로 drain해야 56의 유효한 전체 비용을 얻는다. 영구 미서비스 팔은 drain을 완료하지 못하며 H=12에서도 B_H=6, 진단 49로 56보다 작다. 최소 지각 부채를 부과하는 것만으로도 부정 대조를 막을 수 없다는 것을 보여준다. 수치: 본 보고서 자체 생성 데이터 및 Python 검산(§8.5). 외부 데이터 URL not found; 동기 근거 https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/order_manager/order_rel_status.htm ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/SkippedShipment.

### 8.3 P-02: 트랙터/트레일러/도크의 한계 기여를 분리

세 외부 작지 X,Y,Z 모두 r=0,d=6,a=2,z=4,b=1,u=2,p=1. H=12. 정시 시작 창은 0~2틱이다. 고정된 기본 용량에서 모든 주문을 최종 처리한다. 다른 자원만 추가했을 때의 차이는 별도 민감도 실험.

| 트랙터 | 트레일러 | 도크 | 최대 정시/3 | 증인 시작틱(X,Y,Z) | 전량 종결 원 비용(합성 활동비) |
|---:|---:|---:|---:|---|---:|
| 1 | 1 | 1 | 1/3 | 0,4,8 | 47 |
| 2 | 1 | 1 | 1/3 | 0,4,8 | 47 |
| 1 | 2 | 1 | 2/3 | 0,2,4 | 35 |
| 2 | 2 | 1 | 2/3 | 0,2,4 | 35 |
| 2 | 2 | 2 | 2/3 | 0,0,4 | 33 |
| 2 | 3 | 2 | 3/3 | 0,0,2 | 29 |
| 1 | 3 | 2 | 2/3 | 0,2,4 | 35 |

세 정시 후보가 모두 0~2에 시작하려면 길이 4의 트레일러 점유가 공통 시각 2에서 겹치므로 최소 트레일러 3대 필요. 트랙터 1대이면 0~2에 길이 2짜리 시작 최대 2개. 도크 1개도 같은 길이 2 서비스로 최대 2개. 이 사례의 한계 기여는 다른 자원 수에 의존하며 평균 차량시간 단가로 대체할 수 없다. K*(v,z,m)에서 자원별 추가 효과 Δ_v K=K*(v+1,z,m)−K*(v,z,m), Δ_z K=K*(v,z+1,m)−K*(v,z,m). 자원 추가비/고정비는 실제 판의 원 장부에 추가 적용해야 하며 표 비용을 실제 차량 증차 수익으로 해석하지 않는다. 수치는 자체 열거, 표준 근거 https://www.iso.org/standard/22850.html ; https://eur-lex.europa.eu/legal-content/EN/TXT/?qid=1521712941901&uri=CELEX%3A32014L0047.

### 8.4 P-03: 긴급 작업 유기 및 정류장 재검사

P-02와 같은 투어, 자원 1/2/1. J만 d=4, X,Y는 d=6, r=0. J의 초기 slack은 0이고 s_J=0이면 정시. 최대 정시 2/3. J0,X2,Y4는 J와 X를 정시 완료하며 정지 15, 지각 2, 활동 18, 원 합계 35. 양의 슬랙만 약정하여 X0,Y2,J4를 선택하면 정시 2/3이지만 정지 15, 지각 4, 활동 18, 합계 37. 따라서 긴급 작지가 정시 가능한데 같은 최대 정시율의 비용 우월한 대안을 버리는 문턱 정책은 반증된다. 수치: 자체 열거(§8.5).

추가 이벤트형 assertion(자체 설계, 이번 Python에서 미실행):

| ID | 입력/실행 경계 | 기대 결과 |
|---|---|---|
| R1 | P-01 B0의 도크 예약 [1,3)에 실제 종료가 1틱 늦어짐; C2의 원 예약 [3,5)와 충돌 | C의 시작/ETA를 다시 계산하고 약정 위반 여부 남김, 원 납기 불변 |
| R2 | 상차 후 트레일러 중량 8/10, 다음 픽업 +3, 뒤 배송 −4 (가상 중량 단위) | 합계 마지막에는 유효해 보여도 두 번째 픽업 직후 11/10으로 불가; 순서 변경 또는 적법 분할 필요 |
| R3 | 트랙터 반환이 완료되었지만 기존 트레일러가 도크에서 하역 중 | 같은 트레일러의 동시 재예약 불가; 빈 호환 트레일러가 실제 있어야 새 투어 |
| R4 | VROOM 시작 시간창은 충족하나 하역 완료는 외부 납기 후 | 정시 완료로 세면 안 됨 |
| R5 | 도크 대기/휴식으로 예약이 깨짐, 검색 시간 초과 | UNKNOWN 또는 확정된 실패 이유 구분; 외부 작지 보존 |

근거 모델: https://www.odette.org/news/story/publication-of-iftsta-message ; https://docs.timefold.ai/field-service-routing/1.38.x/real-time-planning/real-time-planning-pinning-visits ; https://github.com/VROOM-Project/vroom/blob/master/docs/API.md ; https://www.iso.org/standard/22850.html ; https://eur-lex.europa.eu/legal-content/EN/TXT/?qid=1521712941901&uri=CELEX%3A32014L0047. 실물 정류장 geometry 및 지역별 실제 입력 정답지: not found.

### 8.5 재현 코드 — Python 3, 표준 라이브러리

이번 편에서 Python으로 실제로 아래 계산과 동등한 완전 열거를 실행했다. 고정 투어의 시작시각을 정수 전수 탐색하며, 전량 종결 및 자원 반환이 H 이내인 계획 중 최대 정시 수, 이후 합성 원 비용 최소를 구한다. 모든 작은 사례에 전량 drain 가능 해가 있으며, 늦은 작업을 H 이후에 두는 대신 이 범위에서 전량 종결 조건을 둔 것이다. P-01의 수학적 상한 증명은 더 긴 drain을 허용해도 동일하다. 무한 미서비스는 별도 음성 대조로 evaluate에 전달한다. 실제 TAKT 엔진/상용 솔버를 돌린 것은 아니다.

~~~python
from itertools import product
from math import inf

# value = (r,d,a,z,b,u,p), tick
P = {
    'A': (0,6,4,5,3,1,2),
    'B': (0,7,2,4,1,2,1),
    'C': (0,8,2,4,1,2,1),
    'D': (2,8,2,4,1,2,1),
}

def evaluate(J,S,H=12,caps=(1,2,1)):
    use = [[0]*H for _ in caps]
    stop = late = debt = 0
    C = {}
    for j,(r,d,a,z,b,u,p) in J.items():
        if j not in S:
            C[j] = inf
            stop += max(0,H-r)
            debt += max(0,H-d)
            continue
        s = S[j]
        assert s >= r
        for k,begin,end in ((0,s,s+a),(1,s,s+z),(2,s+b,s+b+u)):
            for t in range(begin,min(H,end)):
                use[k][t] += 1
        ready = s+b+u
        C[j] = ready+p
        stop += max(0,min(ready,H)-r)
        if C[j] <= H:
            late += max(0,C[j]-d)
        else:
            debt += max(0,H-d)
    if any(max(u,default=0)>cap for u,cap in zip(use,caps)):
        return None
    on = sum(C[j] <= min(H,v[1]) for j,v in J.items() if 0<=v[1]<=H)
    busy = [sum(u) for u in use]
    raw = stop+late+busy[0]+busy[1]
    return on,raw,stop,late,busy,debt,C

def oracle(J,H=12,caps=(1,2,1),fixed=None,force=None):
    fixed = fixed or {}
    names = list(J)
    starts = [
        [fixed[j]] if j in fixed else range(r,H-max(a,z,b+u+p)+1)
        for j,(r,d,a,z,b,u,p) in J.items()
    ]
    best = None
    for ss in product(*starts):
        S = dict(zip(names,ss))
        x = evaluate(J,S,H,caps)
        if x is None: continue
        if force is not None and x[-1][force]>J[force][1]:
            continue
        key = (-x[0],x[1],ss)
        if best is None or key<best[0]:
            best = (key,S,x)
    return best

plans = {
    'EDF': dict(A=0,B=4,C=6,D=8),
    'LSF+': dict(A=0,C=4,D=6,B=8),
    'defer': dict(B=0,C=2,D=4,A=6),
    'skip': dict(B=0,C=2,D=4)
}
for H in (8,12):
    for name,S in plans.items():
        print(H,name,evaluate(P,S,H))
assert oracle(P)[2][:2] == (3,56)
assert oracle(P,force='A')[2][0] == 2
known0 = {j:v for j,v in P.items() if v[0]==0}
assert oracle(known0)[1] == dict(A=4,B=0,C=2)
assert oracle(P,fixed={'B':0,'C':2})[1] == plans['defer']
Q = {j:(0,6,2,4,1,2,1) for j in 'XYZ'}
for cap,expected in [
    ((1,1,1),(1,47)),((2,1,1),(1,47)),
    ((1,2,1),(2,35)),((2,2,1),(2,35)),
    ((2,2,2),(2,33)),((2,3,2),(3,29)),
    ((1,3,2),(2,35))
]:
    result = oracle(Q,caps=cap)
    assert result[2][:2] == expected
    print(cap,result)
U = {'J':(0,4,2,4,1,2,1),'X':Q['X'],'Y':Q['Y']}
assert oracle(U)[2][:2] == (2,35)
assert oracle(U,force='J')[2][:2] == (2,35)
assert evaluate(U,dict(X=0,Y=2,J=4))[:2] == (2,37)
~~~

위의 최종 코드 블록은 실행했던 동일 열거식의 문서용 정리(함수 이름, force 필터 등 정리)이며 문서에 삽입한 텍스트 그대로를 별도로 다시 실행한 것은 아니다. 정시 상·하한 및 비용 수치의 검산은 수행했다. 고정된 시작시각 템플릿 및 독립 생산라인 전제의 fixture이지 경로 검색기의 완전 검증은 아니다.

## 9. 구현·운영 절차와 현장 검증 계약

### 9.1 최소 변경으로 도입하는 방식

첫 단계는 배차 행위를 바꾸지 않는 계측이다. 원 수요 테이블과 요청·약정·실행·회복 사건을 연결한다. decision_id, 공개정보 hash, 실제 stop 시각, 자원 점유, freight id, 예상 완료와 하한, 약정 상태, 차이 이유, solver budget, 물리 검증 결과, 다음 재평가, 실제 원 장부 항목을 저장한다.

다음 그림자 비교에서 기존 배차와 별개로 가능한 정시 후보 및 실패 사유를 계산한다. 제안한 결정 절차:

~~~text
on_release_or_stop_or_delay_or_resource_change():
    keep immutable external demand
    read actual tractor, trailer, driver, dock, freight, inventory
    freeze started segments and protected commitments
    compute optimistic remaining path per external order
    inspect every candidate legal insertion, including urgent zero-slack
    distinguish PROVEN_LATE, CONFLICT, SEARCH_UNKNOWN, FEASIBLE_WITNESS
    reserve resources only for validated commitments
    keep deferred loads in recovery queue with owner and revisit condition
    check every stop's actual inventory, coupling, timing and limits
    if commitment at risk: raise breach/at-risk event, try legal alternatives
    close external orders only under existing production completion logic
    evaluate original ledger and separately report open-debt and drain
~~~

증인 검사에서 신규 외부 주문을 살리기 위해 이미 보호한 주문을 몰래 위반하면 실패. 늦은 물량 재계획은 새로운 긴급 주문과 함께 반복 수행한다. 물류 제안과 수요 변경은 구분. 출처: https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf ; https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf ; https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/order_manager/order_rel_status.htm ; https://docs.timefold.ai/field-service-routing/1.38.x/real-time-planning/real-time-planning-pinning-visits ; https://docs.timefold.ai/field-service-routing/latest/user-guide/explaining-unassigned-visits. 의사코드는 자체 제안.

### 9.2 실측으로 보정할 값과 현장 숫자의 부재

| 계측 대상 | 정의·단위 | 공개 근거 및 부족 |
|---|---|---|
| ETA error | actual stop finish−predicted stop finish [틱], 계획 생성시각·lane·차종·시프트별 | 실측 분포 및 P90/P95 not found. 상태 사건의 공개 표준 https://www.odette.org/news/story/publication-of-iftsta-message |
| tender latency | 확정 또는 거부 시각−운송 제안 시각 [틱] | 문서 예시는 확인; 실제 분포 not found. https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/step_tender_shipment.htm ; https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/power_data/geography/lane_based_tender_timeout.htm |
| yard/dock turn time | gate-out−gate-in [틱], 대기/서비스 분리 | ArcelorMittal 사례 최대 4h; 자동차 각 판 실측 not found. https://publications.transporeon.com/report-dock-yard-blueprint-full-access/success-story-arcelormittal ; https://www.transporeon.com/en/platform/dock-yard-management-hub/carrier |
| promise reliability | 원래 약정 대상 중 원 약정에 맞춰 실제 완료한 건수 / 원 약정 건수 | 자체 정의, 양자의 수요/수락 분모 분리. OEM 수치 not found. https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf ; https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/order_manager/order_rel_status.htm |
| deferred recovery | 유보 후 실제 종결 건수/유보 외부 작지 고유 id 수; 유보 지속시간은 최초 유보~재약정/완료 | 자체 진단, 실측 not found. https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/order_manager/order_rel_status.htm |
| false infeasible | 불가능 확정이라고 분류했으나 독립 exact oracle에서 실제 가능했던 건수/판정한 불가능 건수 | 작은 정답지 전수 조사. 상용 솔버 오판율 not found. https://docs.timefold.ai/field-service-routing/latest/user-guide/explaining-unassigned-visits |
| urgent abandonment | 최대 정시 수 및 원 비용을 악화시키지 않고 포함 가능한 긴급 작지를 사전 이유 없이 유보한 수/그러한 긴급 작지 수 | 자체 진단, P-03. 상용/OEM 기준 not found. https://docs.timefold.ai/field-service-routing/1.38.x/real-time-planning/real-time-planning-pinning-visits |

각 비율에서 분모 0은 N/A; 중복 유보 이벤트를 같은 작지 여러 건으로 세지 않는다. 버퍼는 실제 ETA 오차 자료로 교차검증하여 후보를 정하고, 실제 검증 없이 δ, 고정 10분, 상용 priority 100 같은 수치를 보편 임계값으로 사용하지 않는다.

### 9.3 짝 비교 및 반증

외부 수요·납기·BOM·시드·도로/도크/적재/운전자 법규·현행 비용·계산 예산·물리 행동의 의미를 동일하게 동결한다. 현행 프로젝트 판정 계약의 비용·OTIF·법규·신규 blocked order 기준(정량 상세 not found)을 그대로 적용하고 바꾸지 않는다. 동일 시드에서 외생 사건이 정책별 RNG 호출 차이로 바뀌지 않는지 별도 검사한다. 기존 계약이 통과해야 하며 이번 보고서의 최대 정시 수 목표는 정책 후보 선택/정답지 확인용이지 새로운 합격 기준이 아니다.

반증 조건:
- 외부 주문 삭제, original_due 변경, 수량 감소, 비용 계정 누락, 또는 분모 감소.
- 같은 최대 정시 수와 같거나 더 나은 비용으로 긴급 작지를 구제할 수 있는데 불필요하게 유보(P-03).
- solver timeout·미배정을 물리 불가능 증명으로 처리.
- 약정·실행 중인 트레일러/운전자 및 적재/도크 상태를 무시하는 재배정.
- 미종결 비용만 회피하여 개선, 또는 회복 팔에서 미처리 주문이 잔존(P-01 부정 대조).
- hard 법적/물리 제약을 soft 비용으로 바꿔서 정시 개선; 변경 대안은 별도 팔.
- 아직 공개되지 않은 release를 읽거나 원래 고객의 요구일을 재설정하여 개선.
- 비용 개선이 실제 외부 의무의 종결이 아니라 운송 공급자 확인 건수 또는 내부 skip 감소만 반영.

벤더 사례의 절감률이나 논문 경쟁비로 판정 기준을 대체하지 않는다. 실무와 연구의 핵심 간극은 정시의 최적화 문제가 아니라 약정의 변경 책임, 수요 잔존, 물리 자원과 비용의 보존까지 필요하다는 점이다. 공식 근거: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf ; https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/order_manager/order_rel_status.htm ; https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/ShipmentModel ; https://docs.timefold.ai/field-service-routing/1.38.x/real-time-planning/real-time-planning-pinning-visits ; https://link.springer.com/article/10.1007/s10107-020-01469-2.

## 10. 이 관점에서 무엇을 바꾸는가 — 최종 권고·근거 URL 대응표

| ID | 우리 경우의 변경 사항 | 판정 | 출처(전체 URL) |
|---|---|---|---|
| P-R1 | 외부 작지와 내부 운송 주문/확인/출하/수령 객체 분리 | 채택 권고 | https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf ; https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf |
| P-R2 | 정시 불가 예상의 신속한 경보, 시정·회복 의무 유지 | 채택 권고 | https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf ; https://www.odette.org/mmognp/mmog_introduction_v6.pdf |
| P-R3 | 보호 약정과 재배분 가능한 내부 예약 분리, 미배정 재검토 | 채택 권고 | https://learning.sap.com/courses/exploring-aatp-in-sap-s-4hana/outlining-backorder-processing-for-advanced-atp-in-sap-s-4hana ; https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/order_manager/order_rel_status.htm |
| P-R4 | 응답기한과 단계별 대체 자원 탐색, 원 due 시계 불변 | 실험 권고, 응답 수치 현장 보정 not found | https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/step_tender_shipment.htm ; https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/power_data/geography/lane_based_tender_timeout.htm |
| P-R5 | 정류장 actual 이벤트 후 재검사·실행 prefix pin | 채택 권고 | https://www.odette.org/news/story/publication-of-iftsta-message ; https://docs.timefold.ai/field-service-routing/1.38.x/real-time-planning/real-time-planning-pinning-visits |
| P-R6 | 트랙터/트레일러/화물/도크별 호환성과 점유, 축하중·고정 하드 제약 | 채택 권고 | https://www.iso.org/standard/22850.html ; https://eur-lex.europa.eu/legal-content/EN/TXT/?qid=1521712941901&uri=CELEX%3A32014L0047 |
| P-R7 | unassigned 원인/UNKNOWN 구분, 공개 도구로 후보 생성 | 채택 권고 | https://docs.timefold.ai/field-service-routing/latest/user-guide/explaining-unassigned-visits ; https://docs.timefold.ai/timefold-solver/latest/domain-modeling/modeling-planning-problems ; https://github.com/VROOM-Project/vroom/blob/master/docs/API.md ; https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/SkippedShipment |
| P-R8 | 외부 납기 코호트 고정, 원 장부+별도 미종결 부채+전량 drain | 채택 권고, 실제 개선 검증 전 | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/order_manager/order_rel_status.htm ; https://developers.google.com/maps/documentation/route-optimization/concepts/costs ; 프로젝트 내부 00-PROJECT-BRIEF.md(공개 URL not found) |
| P-R9 | P-01~03 합성 정답지, 자원 민감도, 긴급 유기 및 숨은 거절 음성 대조 | Python 전수 열거 확인; 실제 판 미실행 | 본 보고서 §8(자체 생성, 외부 URL not found); https://github.com/TimefoldAI/timefold-quickstarts/blob/stable/use-cases/vehicle-routing/README.md ; https://www.iso.org/standard/22850.html ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| P-R10 | 경쟁비는 이론 모델에서만 인용, 현장 δ·정시율 보증 수치 이식 금지 | 직접 이식 보류 | https://link.springer.com/article/10.1007/s10107-020-01469-2 ; https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESA.2020.41 ; https://epubs.siam.org/doi/10.1137/S0097539792236882 |

