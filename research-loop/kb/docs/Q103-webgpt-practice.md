---
id: Q103-webgpt-practice
question_id: Q103
domain: logistics
source: webgpt-practice
title: 이중 공급처의 리드타임과 주문 분할
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 속도가 다른 공급처 정책 없음
---
# Q103 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 단일 품목의 정상·긴급 공급 배분 — 자동차 현장 운영, 표준, 벤더 구현 및 검증

조사 기준일: 2026-11-29. 범위: 자동차 inbound의 단일 품번 × 목적지 공장, 정상 공급(regular) 및 긴급 공급(expedited) 선택. 실제 물류·생산계획 담당자가 사용하는 데이터, 승인, 납기 및 용량 제약에 초점을 맞춘다.

## 0. 요약과 기존 보고서와의 차이

선행 보고서인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q103/webgpt.md (열람 당시 blob SHA 8d51eed222cd4f44077d21e0e8945fe8a63a01ce)를 GitHub에서 읽었다. 이미 다룬 DIP, TBS, stochastic lead-time 논문, Olist/BPI 2019의 상세 재설명은 하지 않는다. 그 보고서의 이론 결과를 현장 실행 조건으로 바꾸는 데 집중한다. 아래 식 가운데 벤더가 공개한 식은 따로 표시하고 나머지는 TAKT용 제안식으로 구분한다. 프로젝트 내부 수치는 제공된 질문과 00-PROJECT-BRIEF.md(2026-11-28, 내부 검토 노트)에 따른 것이며 독립 실측치가 아니다.

**핵심 판정: 정상 공급을 기본으로 유지하되, 부족·납기 위험에 반응하여 승인된 대체 공급 또는 긴급 운송을 한정적으로 배분할 근거가 있다. 단일 품목의 보편적인 최적 비율이나 동일 fill rate에서 비용 절감이 보장된다는 증거는 not found.**

- 확립된 요구/정의: 공급 연속성 계획, 공급자 납기 성과의 문서화, 정상·최대 용량 확인, 전자 납품일정/출하/입고 메시지. IATF 및 Odette/VDA의 적용 범위에서 확인했다. 출처: https://www.iatfglobaloversight.org/wp/wp-content/uploads/2020/08/IATF-16949-SIs-Aug-2020.pdf ; https://www.odette.org/resources/planning-and-performance ; https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03
- 문서화된 현장 관행: HARMAN은 정상 운송 조건의 변경을 사전 합의 대상으로 하며, 구매사 요청과 공급사 귀책의 긴급운송을 구분한다. 이는 긴급 배분이 새로운 공급사 발주와 반드시 동일하지 않다는 실무 근거다. 출처: https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf
- 상용 구현: Oracle ASCP의 순위·배분율·공급자별 용량 및 달력, SAP SNP의 비용 기반 공급원 결정은 실제 제품이 지원하는 모델 구조의 증거다. 특히 Oracle Fusion의 용량 초과 허용은 실제 실행 가능한 용량과 계획상의 예외를 분리해야 하는 이유다. 제품에 기능이 있다는 것과 현장에서 실제로 성과가 검증되었다는 것은 다르다. 출처: https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309472.htm ; https://help.sap.com/saphelp_scm700_ehp02/helpdata/EN/dc/3ec95360267614e10000000a174cb4/content.htm ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/fausp/automatically-evaluate-and-select-alternatives-to-meet-demand-on.html
- 권고(설계 제안): 이미 승인된 공급사·운송모드만 대상으로 정상 배분 규칙 + 결품 예상량에 대한 최소 긴급수량 + 하드 용량 + 승인 및 비용 상계 + 실제 입고 기준 검증을 먼저 구현한다. 복잡한 학술 최적화 정책을 붙이더라도 같은 제약·장부·정보 시점으로 비교해야 한다.

증거 등급: A=표준 발행기관/고객사 공식 요구·가이드, B=벤더 공식 제품 문서(지원 기능과 공개 식에 한정), C=현장 인터뷰·협회 보고(관찰/자기보고, 인과 추론 불가), D=공개 자료의 스키마/검증 한계 또는 본 보고서의 합성 예제·설계안. 등급은 본 보고서의 분류이지 원 출처의 인증 등급은 아니다.

## 1. (a) 의사결정의 운영 정의: 구매 배분과 긴급 운송을 구분한다

### 1.1 무엇을 배분하는가

| 유형 | 실제 결정 | 권한과 관측 단위 | 근거 |
|---|---|---|---|
| 정상 공급사 선정·계약 배분 | 동일 품번을 승인된 공급사 또는 공급공장에 할당 | 구매/계획 담당, 품번×입고공장×공급사×효력 기간 | Oracle ASCP R12.2 Supply Chain Plan Modeling: https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309472.htm |
| 대체 공급사 발주 | 정상 공급사의 용량 또는 납기 부족을 다른 승인 공급원으로 충당 | 발주/납품일정 라인×공급사×납기 버킷 | Oracle Fusion Supply Planning 26B: https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/fausp/automatically-evaluate-and-select-alternatives-to-meet-demand-on.html |
| 정상 공급사의 출하 긴급화 | 이미 주문한 물량의 일부/전부를 빠른 운송, 별도 차량 또는 경로로 변경 | 물류 담당, 기존 발주라인×출하 ID×운송모드×변경시각 | HARMAN 2024-06 매뉴얼 pp.15–17: https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf |
| 대체 생산·운송 능력 | 승인된 추가 교대, 장비 또는 차량의 사용 | 자원×교대/시간대×예약량 | Ford 2025 CSR §7.1.3.1 및 Odette LG11: https://www.iatfglobaloversight.org/wp/wp-content/uploads/2025/06/Ford-IATF-CSR_June-2025-Release-FINAL.pdf ; https://www.odette.org/resources/planning-and-performance |

Odette의 MMOG/LE 용어집에서는 계약된 배송 조건에 추가로 발생하는 비용을 premium freight로 정의한다. 원인은 운송방식뿐 아니라 물량·비계획 배송·지연 등이다. 그러므로 express 모드 사용률과 premium freight 발생률은 정의상 같지 않다. 출처: AIAG/Odette, Global MMOG/LE Glossary (v4.1, 웹판 연도 not found), https://www.odette.org/mmoghelp/en/9_mmog_glossary_v41_en.html

HARMAN Automotive의 2024-06-01 Rev.03(개정자 J. Zendejas, D. van Beveren)은 표준 운송 조건과의 차이를 문서화된 합의 대상으로 두고, 공급사 귀책 지연의 추가비를 공급사가 부담하는 방식 및 구매사 요청 시 품번·수량과 운송 예약을 특정하는 절차를 제시한다. 이는 해당 기업의 지침이며 개별 구매 계약에 우선하지 않는다. 출처: HARMAN Global Supply Chain Operations, Supplier Logistics Manual, pp.3,16–17, https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf

**TAKT 제안식**: 품번 i, 도착공장 p는 고정하고, 공급사 사이트 s와 운송 서비스 m∈{r,e}를 별개 차원으로 둔다. 시간 t의 신규 주문량 q_{s,m,t} [개], 이미 열린 주문의 운송 전환량 u_{s,t} [개]를 분리한다.

$$
A^{order}_s=\frac{\sum_{m,t}q_{s,m,t}}{\sum_{s',m,t}q_{s',m,t}},\qquad
A^{receipt}_s=\frac{\sum_{m,t}R_{s,m,t}}{\sum_{s',m,t}R_{s',m,t}}.
$$

$$
A^{expedite}_{ship}=\frac{\sum_{s,t}X_{s,e,t}}{\sum_{s,m,t}X_{s,m,t}}.
$$

R은 실제 양품 입고량 [개], X는 실제 출하량 [개]이다. 세 비율의 분모가 0이면 NA로 기록한다. 이미 발주한 정상 물량을 긴급 운송으로 전환한 u는 신규 주문 합계에 중복 포함하지 않는다. 계약 비율은 alpha_s, 실적 비율은 A로 별도 저장한다. 동일 품번이 두 사이트에서 공급되더라도 PPAP/품질 승인 등 적격성 여부를 시나리오 입력으로 고정한다. 이 식은 출처의 직접 공식이 아니라 Oracle의 공급원/운송방식·랭크 구분 및 HARMAN의 기존 출하 변경을 반영한 장부 정의다. 근거: https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309472.htm ; https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf

### 1.2 정보가 언제 알려지는가: 계획, 확정, 물리적 완료

| 시점 | 사건과 저장해야 할 값 | 운영상의 의미와 출처 |
|---|---|---|
| 계획 발행 | forecast_version, issued_at, item, plant, 기간별 예상수요 | DELFOR/JIT 지침: Odette JM01/JM02 v2025(2026-02 공개), VDA 4984 v3.0(2022-03) https://www.odette.org/resources/ordering ; https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 |
| 주문/납품 일정 확정 | PO/SA line, ordered_at, requested_due, quantity, revision, firm flag | Odette OM13/OM14 v6.1(2023-12), HARMAN의 scheduling agreement 및 firm/planning zone https://www.odette.org/resources/ordering ; https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf |
| 공급자 응답 | supplier_site, promise_issued_at, promised_due, promised_qty, promise_revision | OM15 REPORD, HARMAN SDP(공급자 납품 약속) https://www.odette.org/resources/ordering ; https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf |
| 긴급 요청 및 승인 | requested_at, approved_at, reason, source/mode, quantity, payer, quote, capacity reservation | 정상 운송 이탈을 사전 승인하는 HARMAN의 절차 https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf |
| 출하 | ASN, actual_dispatch, carrier, part quantity, 당시 ETA | Odette JM03 DESADV v2025(2026-02 공개), HARMAN의 출하 통지 https://www.odette.org/resources/delivery ; https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf |
| 수령 | gate_arrival, receipt_at, accepted_qty, rejection_qty, PO/ASN 참조 | Odette JM05 RECADV v2025(2026-02 공개), OT10 inbound transport control v1.0(2020-09) https://www.odette.org/resources/delivery |

표의 영문 필드명은 TAKT 제안 스키마이며, EDI 표준의 실제 필수 세그먼트명이라고 주장하지 않는다. Odette 공개 카탈로그는 개별 지침을 로그인/무료 등록 후 내려받도록 안내하며, 이번에는 세그먼트 매핑 전체와 적합성 시험을 하지 않았다(원본 명세의 정확한 필수 필드·코드: not found). 출처: https://www.odette.org/resources/digital-messaging

결정 t에서 허용하는 정보집합 \(\mathcal F_t\)는 발행/수신 시각이 t 이하인 레코드의 버전만 포함한다. 현재 재고, 예약, 사용 가능한 승인 공급사, 계획된 수요, 최신 알려진 약속/ASN/ETA, 당일 남은 공급·운송·도크 용량 및 견적을 사용하고, 미래 실제 도착·고장·미공개 수요를 읽지 않는다. 약속의 '날짜'와 그 날짜를 약속한 '기록 시점'을 반드시 분리한다. 기존 약속이 수정되면 원본을 덮어쓰지 않고 두 버전을 모두 보존한다. 이는 EDI·SDP 운영을 DES의 비선견성 조건에 연결한 권고다. 근거: https://www.odette.org/resources/ordering ; https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf

프로젝트의 30초 tick은 물리 시계이지 모든 tick에 새 구매권한이 있다는 뜻은 아니다. 주문 release, 공급사 확정 변경, ASN 변경, 긴급 승인, 트럭 배차 기회 때 재계획한다. 기존 plant-item 통합재고에서 소비 후 원 공급사를 실제 로트처럼 복원하지 않는다. 공급원 성과는 입고까지의 기록으로 평가하고 소비에 대한 귀속이 필요하면 별도 수량 배분 장부로 표시한다. 이는 프로젝트 구조에 따른 설계 판단이며 실제 자동차 품질 추적성 준수 인증은 아니다.

## 2. (b) 산업표준·고객 지침이 지원하는 범위

| 발행기관·연도·문서(발행처) | 확인된 요구 또는 역할 | 이 질문에 없는 것 |
|---|---|---|
| IATF, IATF 16949:2016 SI 3 및 SI 19, 2017/2020, IATF Global Oversight | 외부 공급 중단 등 연속성 대비; 공급자 성과 평가·납품 일정 성과 | 최적 정상/긴급 배분율, 비용식 not found. https://www.iatfglobaloversight.org/wp/wp-content/uploads/2020/08/IATF-16949-SIs-Aug-2020.pdf |
| AIAG/Odette, MMOG/LE v6, AIAG Materials Management | 공급망 역량의 자가진단·지속개선, 용량 및 위기관리 | 공개 소개에는 단일 품목 최적 배분 수식 not found. 도구 라이선스 별도. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
| Odette, Demand Capacity Planning LA01 v1.1 (2004-04), Production Capacity Assessment Tool LG11 v1.0 (2014-06) | 수요-용량 계획의 데이터와 프로세스, 계획·실제 생산용량 확인 | 개별 품번의 최대/정상 용량 수치 not found. https://www.odette.org/resources/planning-and-performance |
| Odette, Collaborative Forecasting LG09 (2013-10), AIAG/Odette KPI LK03 v2.01(2020-05) | 고객 일정 예측 정확도 지표와 공급망 KPI 표준화 | 공개 개요에서 FAI/WTS 및 KPI 원문 계산식·세부 공차 not found. https://www.odette.org/resources/planning-and-performance |
| VDA AK KIT, VDA 4984 v3.0 (2022-03), VDA Recommendations | OEM→공급사 및 하위 공급사로 EDI 납품 일정 전송 | 조달 정책 최적화식 not found. https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 |
| Ford Motor Company, Customer-Specific Requirements for IATF-16949:2016 (2025-06-23 판) | 평균·최대 주간 능력 보고, 공급망 납기 관리와 긴급 운송비 감시 | 구체 부품별 용량 및 운임 not found. https://www.iatfglobaloversight.org/wp/wp-content/uploads/2025/06/Ford-IATF-CSR_June-2025-Release-FINAL.pdf |

중요한 표준 해석: IATF 2020-08 SI 19(2020-10 발효)의 17쪽 원본 이미지를 확인했다. §8.4.2.4에서 기존 d) 긴급 운송 발생 건수 항목은 취소선으로 삭제되어 있다. 사유는 고객 만족 §9.1.2.1에 이미 premium freight가 포함되고 내부 공급자 성과 지표의 범위가 다르기 때문이다. 따라서 IATF가 모든 공급사의 긴급운송 발생 횟수를 이 조항의 필수 최소지표로 여전히 요구한다고 인용하면 부정확하다. 반면 Ford 2025 CSR §8.4.2.4(32쪽)는 자체 기대치 100% 정시납품을 하위 공급사에도 요구하고 지연 위험의 통지 및 긴급운송비의 모니터링·최소화를 명시한다. 이는 해당 판의 고객 특수 요구로, 모든 OEM에 일괄 적용하거나 실제 달성률로 해석하지 않는다. 최신 계약 준수 판정에는 고객별 적용 판본 확인이 별도로 필요하다. 출처: https://www.iatfglobaloversight.org/wp/wp-content/uploads/2020/08/IATF-16949-SIs-Aug-2020.pdf ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2025/06/Ford-IATF-CSR_June-2025-Release-FINAL.pdf ; https://www.iatfglobaloversight.org/oem-requirements/customer-specific-requirements/

ISO 9001 자체의 구매관리 일반 원칙과 자동차의 고객별 요구를 넘어서, ISO/IEC/SEMI/VDI/ASTM/SAE의 특정 문서가 이 질문의 두 채널 최적 수량배분율, 긴급 발주 상한 또는 비용 절감률을 규정한다는 공개 원문 근거: **not found**. 이번 조사는 관련성이 직접적인 IATF/AIAG/Odette/VDA와 고객·벤더 지침 위주이며, 각 단체의 모든 유료 규격을 전수 열람한 것은 아니다.

## 3. (b) 벤더 구현과 TAKT 계산 모델

### 3.1 정상 공급원의 quota/rank와 대체 공급원

Oracle Advanced Supply Chain Planning, R12.2, Supply Chain Plan Modeling(제품 사용자 가이드, 연도 미표기)은 효력 기간, 조달 방법, 공급원 순위, 배분률, 공급사별 리드타임 및 주문수량 규칙과 운송·입고·용량 달력을 지원한다. 할당은 백분율 합계가 100%인 활성 규칙으로 구성한다. 역사적 할당을 반영하는 방식도 제공한다. 근거: https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309472.htm

Oracle Fusion Supply Planning 26B는 납기 충족을 위해 먼저 주 공급원의 앞선 버킷을 탐색하고, 부족할 때 대체 공급원을 검토하며, 그래도 불가능할 경우 용량 초과까지 제안한다. 이 최종 단계는 계획의 soft constraint 처리이지 실제 공장이나 트럭에 추가 물량을 싣는 물리적 허가가 아니다. 또한 Replenishment Planning의 동일 제품군에서도 공급분할 지원 여부가 다르므로 제품 이름만으로 모든 설정이 동일하다고 가정하지 않는다. 출처: https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/fausp/overview-of-constraint-based-supply-planning.html ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/fausp/automatically-evaluate-and-select-alternatives-to-meet-demand-on.html ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26d/faurp/assignment-sets-sourcing-rules-and-bills-of-distribution.html (마지막 문서 검색 발췌 확인, 직접 열람은 cache miss).

SAP SCM 7.0 EHP2 SNP Source Determination은 조달/생산/운송의 대체 공급원과 비용 및 시간별 quota 위반 벌점을 사용한다. 외부 조달 계약 자체의 신규 주문 생성에는 명시적 제한이 있어 모델링된 운송 lane과 계약상의 실행 가능성을 구분해야 한다. SAP IBP Order-Based Supply Optimizer 교육 자료 역시 납기·미납·조달·운송비 및 공급·lot size·lead time 제약을 다루지만 allocation을 제약으로 취급하지 않는다고 설명한다. 따라서 quota 강제 여부는 제품·엔진별로 다르다. 출처: https://help.sap.com/saphelp_scm700_ehp02/helpdata/EN/dc/3ec95360267614e10000000a174cb4/content.htm ; https://learning.sap.com/courses/mastering-sap-ibp-for-response-and-supply-order-based-planning/overview-of-order-based-supply-optimizer_f58c618f-93a8-4bed-98ef-e6a80d894334 (교육 페이지 검색 발췌, 직접 열람 cache miss).

TAKT에서는 계약 기간의 목표량 비중 alpha_s를 hard constraint로 할지 soft penalty로 할지 계약별로 설정한다. 허용 오차를 delta_s [비율]로 정의한 경우 다음은 구현 가능한 예시이지 SAP/Oracle의 내부 최적화식 공개본이 아니다.

$$
Q=\sum_s Q_s,\quad Q_s=\sum_{m,t}q_{s,m,t},\quad
P^{quota}=\sum_s\gamma_s[|Q_s-\alpha_sQ|-\delta_s Q]^+.
$$

gamma_s [비용단위/개], [x]^+=max(0,x). Q가 0인 기간에는 quota KPI를 NA로 둔다. 최소 구매량, lot multiple, 공급중지 상태, 품질 승인과 유효기간은 별도 검사한다. 해당 계약기간이 8.6일보다 길면 이전 누계 및 남은 약정량도 시작 상태에 넣고, run 내 배분율만으로 월간 계약 위반이라고 판정하지 않는다. 설계의 근거: 위 Oracle ASCP 및 SAP SNP 문서.

### 3.2 리드타임: 평균, 분산, 약속오차를 따로 측정

공급원 s, 모드 m, 목적지 p, 관측된 주문라인 j에 대해 아래를 정의한다(프로젝트 식). 주문 시각 o_j, 최초 확정 약속 a_j, 현재 시점에서 알려진 약속 a_j(t), 실제 최초 입고 b_j^first, 주문량 전량의 양품 입고 b_j^full을 별도 저장한다.

$$
L_j=b_j^{full}-o_j,\quad
E^{promise}_j=b_j^{full}-a_j,\quad
L_j=L_j^{prepare}+L_j^{transport}+L_j^{receiving}.
$$

각 항 [시간 또는 tick], E는 양수=지연. 분할 입고는 누적 양품 수령량이 주문량을 처음 충족한 시각을 full receipt로 하며, 취소 또는 미완료는 full receipt가 없다. 약속이 픽업 기준인 계약은 납품 기준으로 환산하거나 별도 분류하고 정의가 확인되지 않으면 not found로 둔다. 모드별 지연 관측의 표본수, 평균, 표준편차, 중앙값, P90/P95, 완료 비율, 취소 비율을 같이 공개한다. \(\Delta L_{50}=\mathrm{median}(L_r)-\mathrm{median}(L_e)\) 및 \(\Delta L_{90}=Q_{0.90}(L_r)-Q_{0.90}(L_e)\)를 보고한다. 이를 단위나 경로가 다른 공급원에 그대로 복제하지 않는다. 근거: HARMAN SDP와 ASN, https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf ; Oracle NetSuite full receipt 정의, https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/article_0702045810.html

현재 열린 주문의 잔여 리드타임은 전체 주문의 무조건부 평균으로 대신하지 않는다. 가장 단순한 추정은 동일 source/mode/경로의 과거 기록에서 현재까지 도착하지 않은 조건과 관측 상태가 비슷한 주문만 모아, 남은 기간의 입고확률 \(\widehat F_{j,t}(u)=P(b_j\le t+u\mid \mathcal F_t)\)를 경험적으로 추정하는 것이다. 미입고 주문을 제외하여 분포를 낙관시키지 않도록 별도 censoring 플래그를 남기고, 우측검열 생존 추정 또는 충분히 추적한 성숙 코호트를 사용한다. 이는 본 보고서의 추정 설계안이지 특정 자동차사 사용 알고리즘의 확인이 아니다. 실시간 모드별 잔여시간 분포 공개 실측: not found. 운영 근거: https://www.odette.org/resources/delivery ; https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032

### 3.3 수요변동을 반영하는 벤더 공개식: 안전재고와 재주문점

Oracle NetSuite, Inventory Optimization Calculations (제품 도움말, 발행연도 not found)는 item-location의 일별 수요 및 inbound full-receipt 이력으로 안전재고를 계산하는 식을 공개한다. 아래는 그 식을 기호로 표기한 것이다.

$$
\bar D=\frac{1}{n_d}\sum_{k=1}^{n_d}D_k,\quad
\sigma_D=\sqrt{\frac{1}{n_d}\sum_{k=1}^{n_d}(D_k-\bar D)^2},
$$

$$
\bar L=\frac{1}{n_L}\sum_{j=1}^{n_L}L_j,\quad
\sigma_L=\sqrt{\frac{1}{n_L}\sum_{j=1}^{n_L}(L_j-\bar L)^2}.
$$

$$
\sigma_{DL}=\sqrt{\bar L\sigma_D^2+\bar D^2\sigma_L^2},\quad
SS=\lceil z_{\alpha}\sigma_{DL}\rceil,\quad
ROP=\lceil SS+\bar L\bar D\rceil.
$$

여기서 D_k는 k번째 일 버킷의 수요 [개/일 버킷], L_j는 달력 일수 [일 버킷 수], n_d는 수요 이력 달력 일수(무수요일을 0 포함), n_L은 적격 리드타임 관측수, z_alpha는 표준정규 분위수, SS/ROP는 품목 기본 단위 [개]. 식의 일수는 일별 독립 수요를 합산하는 기간 수로 해석한다. 임의의 초 단위 속도와 일 단위 분산을 섞지 않는다. NetSuite 공개식의 분모는 n으로 표본 불편분산(n−1)과 다르다. 최소 3개의 적격 리드타임이 없으면 계산하지 않으며 음수 리드타임은 제외한다. 정규 근사이므로 간헐적/강한 계절성/비대칭 수요에 한계가 있다. source: https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/article_0702045810.html

이 식은 독립적인 일별 수요와 랜덤한 리드타임 기간 합의 분산으로 설명할 수 있으나, 수요 급증과 혼잡이 동시에 발생하거나 수요 자기상관이 큰 경우는 독립 가정이 성립하지 않을 수 있다. 특히 z에 넣는 서비스 확률은 정규 분포 분위수에 대한 목표치이며, TAKT의 수량 fill rate나 WO OTIF와 수학적으로 같은 값은 아니다. NetSuite가 item-location 단위로 계산한다는 사실은 source/mode별 분리 추정도 자동 지원한다는 의미가 아니다. 두 공급원별 적용은 이 보고서의 확장 제안이다. 출처: 위 NetSuite 도움말.

SAP IBP Inventory FAQ는 수요 변동 그 자체와 forecast error를 구분하고 과거 예측오차 CV를 재고계획의 입력으로 설명한다. 별도 SAP IBP 2611 도움말은 공급 변동 안전재고를 lead time 변동 및 수요와 연결한다. TAKT도 확정 work order와 예측의 차이만을 수요 불확실성으로 넣고 이미 확정된 물량을 두 번 안전재고로 더하지 않는다. 출처: https://help.sap.com/docs/SUPPORT_CONTENT/scm/3354621703.html (검색 발췌 확인, 직접 열람은 본문 미반환); https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/6766605312514d3d991ebb3a277f4bba.html?q=forecast+consumption+mode

### 3.4 실제 가능한 긴급 물량: capacity/booking/approval

Ford의 2025-06 CSR §3.3–3.5 및 §7.1.3.1은 APPC(평균 구매부품 용량 [개/주])와 MPPC(최대 구매부품 용량) 보고에 CAR(Capacity Analysis Report)을 사용하게 하고 공용장비일 경우 shared-loading을 반영하도록 요구한다. 요구수준 APW는 5일 운영 패턴, MPW는 6일 패턴을 기준으로 한다. 이것은 최대 능력이 평균의 120%라는 명시 규정이 아니다. 시간당 생산율·교대·수율·공용 부하가 변하기 때문이다. 출처: Ford Motor Company(2025), CSR pp.6,14, https://www.iatfglobaloversight.org/wp/wp-content/uploads/2025/06/Ford-IATF-CSR_June-2025-Release-FINAL.pdf

다음은 TAKT 하드 제약 제안이다.

$$
\sum_m q_{s,m,t}\le K^{new}_{s,t},\quad
0\le u_{s,t}\le Q^{convertible}_{s,t},\quad
X_{s,r,t}+X_{s,e,t}\le G^{ready}_{s,t}.
$$

$$
X_{s,e,t}\le K^{reserved}_{s,e,t},\quad
\sum_{s,m}w_i X_{s,m,v,t}\le W^{free}_{v,t},\quad
\sum_{s,m}v_i X_{s,m,v,t}\le V^{free}_{v,t}.
$$

K_new는 해당 주문 슬롯에서 신규 약속 가능한 수량, Q_convertible은 이미 열린 아직 출하되지 않은 전환 가능 수량, G_ready는 해당 슬롯에 실제 출하 가능한 양품, K_reserved는 실제 확보된 긴급 서비스 슬롯 [개/해당 버킷]. v는 차량 식별자(아래 v_i는 품목 체적 [m³/개]), w_i [kg/개], W_free [kg], V_free [m³]. 차량별 탑재량을 X로 배정하고 동일 팔레트/재고를 중복 배정하지 않는다. 출하 제약은 실제 배차/픽업 이벤트에 검사하고 발주 제약과 혼동하지 않는다. 공용 공급 라인은 다른 품목의 선점 부하를 차감하며 동일 공급사 두 모드에 독립적인 생산량을 만들지 않는다. 도크 시간대, 포장 단위, 휴무일, 운전자 법정 휴식/가용차량은 프로젝트 엔진의 제약을 그대로 적용한다. 긴급 예약·초과근무의 비용/확정 시점도 기록한다. 용량 모자라면 capacity_exception을 발행하고 미충족으로 남긴다. 근거: Ford의 shared-loading 및 능력 확인, Oracle 계획과 실행 차이, HARMAN 승인 절차. https://www.iatfglobaloversight.org/wp/wp-content/uploads/2025/06/Ford-IATF-CSR_June-2025-Release-FINAL.pdf ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/fausp/overview-of-constraint-based-supply-planning.html ; https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf

### 3.5 실무형 정책 P: shortage-to-promise/exception

새로 제안하는 비교 후보는 벤더의 공개 알고리즘을 복제한 것이 아니다. rank와 약속, 공급 능력, 최소 긴급 배분 원칙의 투명한 조합이다.

1. 정상 계획을 최신 firm demand와 forecast 버전에서 작성한다. 먼저 정상 재고·기발주·주 공급원의 승인 가능한 예약을 검토하고 부족분의 납기를 peg한다.
2. 평가 horizon u별 누적 필요량 D_t(u) [개], 기존 미충족량 B_t [개], 가용재고 I_t [개], 현재 정상/기확정 긴급 파이프라인의 미래 입고 R_t(u)를 추정한다. 확정·예약·출하를 이중으로 세지 않는다.
3. 훈련기간의 조건부 시나리오 표본 \(\omega\)에서 누적 결품 위험을 산출한다. 긴급 주문이 도착하기 이전의 결품은 이 주문이 예방할 수 없으므로 별도 예외로 남긴다.

$$
Z_t^{(\omega)}(u)=[B_t+D_t^{(\omega)}(u)-I_t-R_t^{(\omega)}(u)]^+.
$$

$$
N_t=\max_{u\in\mathcal U_t}Q_\eta(Z_t(u)),\quad
q^{e,\mathrm{trial}}_t=\min(K^{e,\mathrm{available}}_t,\operatorname{roundLot}(N_t)).
$$

eta는 훈련으로 선택하는 위험 분위수(실제 fill rate 목표와 별개), U_t는 긴급 도착 가능 이후 정상 공급이 회복되기 전의 필요 납기 집합, roundLot는 포장/최소주문 제약을 만족하는 올림 함수다. lot 올림 후 capacity를 넘으면 불가능한 lot를 만들지 않고 가장 큰 적격 lot로 내리거나 예외 처리한다. 재예약하는 경우 정상 출하에서 같은 양을 빼고 전체 주문 수량을 유지한다. 긴급 리드타임도 확률적이면 N_t는 후보 생성용이며, 실제 시나리오 도착을 사용해 재검증한다.

4. 후보 e=0, 적격 최소 lot, N_t 근처와 예약 가능한 상한을 동일 시작상태에서 실행/평가한다. 기한 내 수량서비스가 목표보다 낮은 후보는 우선 제거한다. 동일 서비스 조건이라면 전역 장부 증가/감소가 가장 나은 후보를 선택한다. 차량·도크 공유와 조립 BOM 상보성 때문에 단일품목 결품을 줄인다고 전역 라인정지 비용이 반드시 줄지는 않는다.
5. 위험이 확인되어도 승인·재고·차량이 없으면 주문의 미래 정보를 조작하지 않고 담당자에게 예외와 대안(다음 정상 슬롯, 수량 축소, 승인된 대체 사이트, 일정 조정)을 제시한다.

위 식은 부족량과 ETA를 쓰는 실행 후보이며 학술적 최적성은 주장하지 않는다. 정보 및 제약 선택의 현장 근거: https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309472.htm ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/fausp/automatically-evaluate-and-select-alternatives-to-meet-demand-on.html ; https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf

## 4. (c) 실무 수치와 전이 가능 범위

아래는 출처의 숫자와 단위에 한정한다. 30초 tick 환산은 본 보고서의 산술로 1시간=120 ticks, 1일=2,880 ticks이다. 출처의 날짜, 품목 범위, 서비스 정의가 다르면 동일 파라미터로 사용하지 않는다.

| 수치(관측/설정 단위) | 조건과 해석 | 우리 판에 적용 가능한 범위 | 출처 |
|---|---|---|---|
| 100% 정시납품 기대 | Ford 2025 CSR의 하위 공급망 목표, 달성 실측치 아님; 정확한 해당 고객 계약의 시간 공차는 별도 | 목표 입력 후보이며 FR_Q=100% 또는 WO OTIF=100%와 자동 동일시 금지 | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2025/06/Ford-IATF-CSR_June-2025-Release-FINAL.pdf |
| 5일/6일 운영 주간 | Ford APW/MPW에 대응하는 정상·최대 능력 패턴, 능력 단위는 개/주 | 주간 정상/최대 계약과 교대 달력의 분리 구조; 20% 추가용량 보장 아님 | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2025/06/Ford-IATF-CSR_June-2025-Release-FINAL.pdf |
| 약 26주 이상, 주간 갱신 | HARMAN SDP 최소 기간과 갱신 주기; 운송 중 ASN 물량을 SDP에서 제외 | 8.6일 밖의 주문 약속·초기 pipeline 보유, 확정/예측 구분. 우리 보드의 물리 LT 숫자는 아님 | https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf |
| 70 kg 경계, 개별 carton 32 kg 이하 | HARMAN 부담 정상화물의 parcel/TMS 경로 조건; 문서는 >70 kg 및 <70 kg를 명시, 정확히 70 kg 적용은 not found | mode별 중량/포장·승인 제한의 존재 근거, 승용차 부품 전체의 규칙으로 복제 금지 | https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf |
| 약 3시간(360 ticks) 공장재고; call-off 3–8시간(360–960 ticks) 전; 약 18시간(2,160 ticks) E2E 커버리지 | BMW Spartanburg JIS, 현장 인터뷰(2023), 근거리 약 30 miles(50 km) 이내 사례. 트럭에 포함된 재고와 공급사 재고 포함 여부에 주의 | Spartanburg 근거리 JIS 초기 커버리지 시나리오 참고; 해외 긴급공급 리드타임·일반 JIT로 전이 금지 | Christopher Ludwig(2023-08-21), Automotive Logistics, https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| JIT 공급사 최대 500 miles, 하루치까지 JIT 물량 입고 | 같은 BMW 기사에서 설명한 별도 JIT 흐름(트레일러 야드 포함) | JIS/JIT 구분, 장거리/야드 재고 별도 상태 | Christopher Ludwig(2023), Automotive Logistics, https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| 90%→z=1.28, 95%→1.65, 98%→2.05, 99%→2.33, 99.99%→3.72; 최소 3개 LT | NetSuite 제품이 명시한 정규 분위수 예 및 데이터 최소치 | 후보 안전재고 출발값. n=3이면 정밀한 tail 검증이 가능하다는 뜻 아님; 실제 fill rate는 따로 시험 | https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/article_0702045810.html |
| 재고 15–60% 감소, premium freight 비용 85% 감소, 불용재고 80% 감소라는 보고 | AIAG MMOG/LE 소개, 공동 저자 Terry Onica의 실무자 발언. 대조군·표본·기간·원시 장부 not found | 관리체계 개선 가능성의 약한 실무 신호. 두 공급원 배분의 인과효과나 예상 개선치로 사용 금지 | https://www.aiag.org/collaboration-hub/spotlights---successes/s-s-full-story/lists/success-detail/global-mmog-le-work-group |

실제로 필요한데 공개 실측 범위를 확보하지 못한 값:

| 입력 | 정확한 필요한 단위/분모 | 판정 |
|---|---|---|
| regular/expedited 계약 배분율 | 동일 품번/공장/기간의 발주량 대비 채널별 발주량 % | 자동차 산업 보편 범위 not found |
| 정규/긴급 리드타임과 spread | 공급사별 주문→최초·전량 양품입고 시간 분포, 시간/주문 또는 일/주문, P50/P90/P95 | Leipzig/Regensburg, Mlada Boleslav, Mikawa, Asan, Spartanburg의 동일품목 두 채널 원시 분포 not found |
| 긴급 능력 | 확보된 여유 생산 개/교대, 긴급 출하 개/시간 버킷, 차량/슬롯 및 적재량 | 위 공장별 계약·예약 데이터 not found |
| 긴급 추가비 | 정상 동등수량 운송 대비 추가 비용 [EUR/ship, EUR/개 등] 및 승인·대기 고정비 | 비교 가능한 자동차 실제 운임 분포 not found |
| 예측오차 및 지연 상관 | firm zone 밖 품번별 forecast error CV, 정상/긴급 채널 혼잡의 공동분포 | 각 보드 대상 자료 not found |
| 고정 수량서비스에서 총비용 개선 | 동일 품목·동일 fill-rate·같은 비용 경계의 CPU 차이 | 위 OEM에서 원시 paired 검증 자료 not found |

이 결측 목록은 이 조사에서 찾지 못했다는 뜻이지 데이터가 존재하지 않는다는 단정이 아니다. BMW 인터뷰는 특히 판 모델과 직접 연결되는 현장 근거지만 개별 공급원별 분포 또는 정확한 긴급 발주 수량을 공개하지 않는다. AIAG 개선 보고 역시 비교의 조건을 제공하지 않는다. 위 출처들을 파라미터의 확정값보다 시나리오 구조 및 계측의 근거로 사용한다.

## 5. (d) 공개 검증 자료: 발주, 약속, 수령 시각

### 5.1 기존 보고서 밖에서 찾은 운영 자료

| 자료와 제공 주체 | 가능한 날짜와 source | 접근 조건·한계 및 판정 |
|---|---|---|
| USAID, Supply Chain Shipment Pricing Data (카탈로그 issue 2018-11-12, modified 2017-07-15), USAID Data Services / AmeriGEOSS | 제3자 공개 스키마에서 Vendor, Manufacturing Site, PO Sent to Vendor Date, Scheduled Delivery Date, Delivered to Client Date, Delivery Recorded Date, Shipment Mode, Line Item Quantity, Freight Cost 확인 | 공개 카탈로그: https://data.amerigeoss.org/dataset/supply-chain-shipment-pricing-data ; 원 landing https://data.usaid.gov/d/a3rc-nmf6 는 이번 열람 실패. 구 원본 CSV https://www.usaid.gov/opengov/developer/datasets/SCMS_Delivery_History_Dataset_20150929.csv 는 404. 제3자 스키마 https://github.com/aarshg28/Supply-Chain-Analysis ; 공개 CSV 미러 https://github.com/jrcinco/supply-chain-shipment-price-data/blob/master/SCMS_Delivery_History_Dataset.csv 존재 확인, GitHub 파일 읽기에서 본문은 빈 응답. 공식 데이터 payload 검증 not found. |
| Microsoft, Wide World Importers (SQL Server 샘플, Microsoft Learn/SQL samples, 제품 문서 연도 미표기) | PurchaseOrders, PurchaseOrderLines, Supplier/StockItem, expected/actual lead-time 분석용 구매 fact, 창고 입고 transaction 모델 | 가상의 도매업체이며 실제 조달 이력 아님. 공식 설치·다운로드 https://learn.microsoft.com/en-us/sql/samples/wide-world-importers-oltp-install-configure?view=sql-server-ver17 ; 설명 https://learn.microsoft.com/en-us/sql/samples/wide-world-importers-what-is?view=sql-server-ver17 ; OLAP 구매 fact https://learn.microsoft.com/en-us/sql/samples/wide-world-importers-dw-database-catalog?view=sql-server-ver17 ; 스키마 일부 https://github.com/microsoft/sql-server-samples/blob/master/samples/databases/wide-world-importers/wwi-app/wwwroot/OData.yaml . 샘플 라이선스는 공식 설명의 링크에 따르며 DB를 직접 설치/검증하지 않았다. 공급자 확정 약속 이력·긴급 capacity·동일 품목 대체공급 인과 검증 not found. |

USAID의 관측자료는 보건 상품의 국제 조달/배송으로 자동차 inbound와 다르다. Scheduled Delivery Date가 공급사의 최초 확정 약속인지, 구매자가 지정한 요청일인지, 배송 후 수정된 날짜인지 구분하는 원본 데이터 사전은 not found. Delivered to Client Date 역시 최종 고객 수령의 근사이며 자동차 공장에 양품이 가용해진 시간과 다르다. Shipment Mode는 air/ocean/truck 등 운송방식이지 승인된 regular/expedited 정책 라벨이 아니다. 예약 여유용량, 미발주 수요 및 대체 가능한 공급원, 채널별 긴급 증분비용을 모두 관측하는 자료도 not found. 공식 카탈로그 자체가 개별 제품·국가의 비용 및 리드타임에 대한 결론은 부정확할 수 있음을 경고한다. 근거: https://data.amerigeoss.org/dataset/supply-chain-shipment-pricing-data ; https://github.com/aarshg28/Supply-Chain-Analysis

접근 및 라이선스 감사: 카탈로그 accessLevel은 public이지만 license 필드는 CC BY-ND 4.0 법문(http://creativecommons.org/licenses/by-nd/4.0/legalcode), rights 설명은 CC-BY라고 되어 서로 일치하지 않는다. 최신 원본 권리조건 확인 전 원자료 또는 변형 데이터의 재배포는 하지 않는다. 발견한 일부 2차 분석의 출처 설명(https://github.com/LIKHITCH19/supply-chain-delivery-analytics/blob/main/data/SOURCE.md)은 Mendeley https://data.mendeley.com/datasets/8gx2fvg2k6/5 를 SCMS로 지목하나 직접 열어 보니 Fabian Constante, Fernando Silva, António Pereira(2019-03-12)의 **DataCo SMART SUPPLY CHAIN FOR BIG DATA ANALYSIS**, DOI https://doi.org/10.17632/8gx2fvg2k6.5 (의류·스포츠·전자상품 데이터)였다. 서로 다른 자료의 라이선스 및 기록 수를 SCMS에 옮기지 않는다. 이번 보고서에서는 SCMS 원시 파일의 건수, 기간별 성과, 리드타임 및 운임 분포를 직접 계산하지 않았다. 정확한 원본 접근/재사용 조건 확정: not found.

따라서 1차 자료로 인정할 수 있는 것은 USAID 발행 메타데이터와 공개 설명이고, 스키마는 2차 확인이다. 원본 접근이 확보되면 산업 간 timestamp 파이프라인 검증에는 사용할 수 있으나 자동차 모드별 실제 계수 교정에는 사용하지 않는다. WWI는 파서/SQL 및 상태 불변식 검사용으로만 쓴다. 기존 보고서의 Olist/BPI가 가진 모드·용량 결손을 이 자료들이 완전히 해결하는 것은 아니다.

### 5.2 실제 현장 데이터 반출 시 최소 스키마와 검증 절차

| 테이블 | 최소 키와 관측값 | 반드시 검증할 내용 |
|---|---|---|
| order_revision | order_line_id, revision, supplier_site, item, destination, order_created_at, effective_at, received_message_at, ordered_qty, requested_due | 수정 전/후 이력, 한 시점 한 유효버전, 취소 및 잔여 |
| promise_revision | order_line_id, revision, promised_qty, promised_due, recorded_at | 최초 약속과 최신 약속 분리, 과거 시점 재구성 |
| shipment | shipment_id, order_line_id, ASN, dispatch_at, mode, quantity, origin, approval_id | 하나의 발주 여러 출하 및 한 출하 여러 PO line 처리 |
| receipt | receipt_id, shipment_id, accepted_qty, rejected_qty, arrived_at, available_at, posting_at | 물리적 입고/검사 완료와 ERP 전기시간 구분, 정정분 처리 |
| capacity_quote | supplier_site, item/mode, slot, valid_at, approved, residual_units, reserved_units, price, surcharge, payer | 결정 당시 확보된 능력/운임, 예약 충돌, mode별 구분 |
| demand_snapshot | plant, item, wo_id, version_at, required_at, required_qty, firm | 수요 미충족 상태를 포함하고 소비량만으로 수요를 대체하지 않음 |

테이블은 TAKT 제안, 원 EDI 구조의 완전한 구현 아님. 각 필드는 HARMAN SDP/ASN 및 긴급승인, Odette 주문·응답·입고의 분리, Ford 능력 보고에 근거한다. 출처: https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf ; https://www.odette.org/resources/ordering ; https://www.odette.org/resources/delivery ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2025/06/Ford-IATF-CSR_June-2025-Release-FINAL.pdf

재현 절차: 원자료 버전·hash·권리조건·시간대·단위 변환표를 고정 → PO line/ASN/receipt를 수량으로 연결 → 최초 약속 및 수정 시점을 재구성 → 중복 및 역전시간 오류·결측률 보고 → 완료 cohort와 open/cancel cohort를 분리 → source×item×plant×mode별 기간순 분할 → 훈련분포와 holdout의 P50/P90, 납기오차, 확률 보정 오차를 비교한다. 일자만 있는 자료는 30초 단위 정확도를 주장하지 않으며 시각을 임의 보간하지 않는다. 실제 source 선택 로그만으로 반사실적 대체 공급원의 가용량을 추론하지 않고, capacity_quote와 대체 승인 목록을 별도 요구한다. 이러한 실측용 전체 조합 공개본은 **not found**. 현재 데이터 입력 사양·검증 프로토콜 제안이다.

## 6. (e) 같은 수량 fill rate에서 비용/인도 단위 비교

### 6.1 지표 계약: service와 cost denominator의 혼동을 제거한다

기존 프로젝트 OTIF는 평가기간에 due인 작지 중 제때 완료된 작지 비율이다. 이 이름을 유지하되 single-item 자재의 수량 충족률이나 공급자 정시 납품률과 구분한다. 공급자 지침에 따라 요구납기와 수량을 함께 관리한다는 근거: https://www.odette.org/resources/planning-and-performance ; https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf

본 프로젝트의 제안 정의: 평가기간 [0,H] 내 자재 필요시각 d_j를 가진 고정된 필요 cohort J, 요구량 D_j [개], 그 필요시각까지 실제로 할당 가능한 양품 수량 F_j [개]를 사용한다. 후속 지연 충족은 당일 fill을 소급해서 바꾸지 않는다.

$$
FR_Q=\frac{\sum_{j\in J}F_j}{\sum_{j\in J}D_j},\quad 0\le F_j\le D_j.
$$

F_j를 산출할 때 납기순·동률 고정 규칙으로 재고를 중복 할당하지 않도록 전용 가상 예약 장부를 둔다. BOM의 다른 품목이 모자라서 생산이 멈추더라도 이 자재 자체의 적시 가용성은 별도 관측한다. 생산량이 줄어 실제 소비가 감소한 경우에도 분모의 원래 필요량은 그대로 유지한다. FR_Q는 본 연구의 수량·요구시간 정의, Ford/Odette의 원문 KPI와 동일하다고 주장하지 않는다. J는 정책에 따라 줄이지 않고 수요 trace에서 정한다. 수량 분모 0은 NA.

추가 지표: 공급자 PO due cohort에서 약속일까지 전량 수령된 주문라인 수/그때까지 due인 주문라인 수, 공급원별 수령수량 및 지연오차, 운송서비스별 긴급 물량·건수와 발생 원인. 발주량을 denominator로 쓰면 미입고 주문의 착시가 생기므로 실제 인도수량을 별도로 기록한다.

$$
U_{\rm delivered}=\sum_{j\in J}U_j^{\rm delivered}
$$

여기서 U_j^delivered [개]는 동일 필요 cohort에 평가기간 또는 사전 고정한 결산 tail까지 실제로 충족한 수량(최대 D_j)이며, 품목별 물리 양품입고량과 가용 시작재고를 사용해 위와 같은 고정 배분 순서로 회계상 대응한다. 물리 입고량 자체 U_receipt도 따로 보고한다. 시작재고는 공통이어야 하며 U_delivered에는 시작재고에서 제공한 서비스도 포함되므로 **demand-delivered**와 supplier-received의 의미가 다르다는 것을 명시한다. 엄밀한 공급사 수령 단가 \(CPU_{\rm receipt}=C^{supplier+transport}/U_{\rm receipt}\)와 서비스 비용 \(CPU_{\rm served}=C_{\rm total}/U_{\rm delivered}\)를 모두 산출한다. 계획 주문량이나 단순 누적 반입량으로 과잉반입을 보상하지 않는다.

총비용(프로젝트 장부 확장 제안):

$$
C_{\rm eval}=C_{\rm existing}+C_{\rm premium}^{incremental}
+C_{\rm reserve}+C_{\rm procurement}^{incremental}
+C_{\rm terminal}^{adjustment}.
$$

비용 단위는 프로젝트 cost unit으로 통일한다. 구매단가 차이가 기존 장부에 없고 두 공급원의 원가가 실제 다를 때에만 증분 조달비를 추가한다. 긴급 차량 임금/연료가 기존 장부에 이미 포함되어 있으면 premium 견적 전액을 또 더하지 않는다. 기존 정상 운송 대비 추가 외부비 및 별도 예약비만 더한다. 공급사 부담 chargeback은 OEM 지출 관점의 원가와 전체 네트워크의 실제 자원 비용에서 각각 처리해, 비용을 업체로 이전했음을 비용 절감이라고 오인하지 않는다. 근거: HARMAN의 귀책별 긴급비용 처리 https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf ; SAP SNP 비용 기반 결정 https://help.sap.com/saphelp_scm700_ehp02/helpdata/EN/dc/3ec95360267614e10000000a174cb4/content.htm

유한수평 조정은 선행 보고서의 지각 누적 보정을 그대로 참조하되, 실제 입고를 요구하는 검증에서 끝나지 않은 물량이 사라지면 안 된다. 현재 종료 시 미완료 WO 지각 비용 0인 기존 장부와 함께 아래 수정 장부도 보고한다.

$$
C_{\rm late}^{H}=\sum_j q_j r_j[\min(T_j,H)-d_j]^+,
$$

T_j는 실제 완료 tick(미완료=무한), d_j due tick, q_j 작지수량, r_j [cost/(개·tick)]. 기존 close-only 지각 항을 이 식으로 **대체**하며 더하지 않는다. H 이후의 tail에서는 이미 부과한 지각을 제외한 증분만 계산한다. H에 평가대상 신규 수요를 중단하고 열린 주문·작지의 청산 규칙(공통 정상/긴급 예약 허용 범위, 비용 발생, 최대 tail, 미청산 처리)을 사전 명시한다. 공통 초기재고·종료재고·파이프라인 자산 및 의무를 표시하며 미청산 비용의 처리 불가 시 결과는 판정 보류다. 이 장부식의 근거는 내부 질문에서 제공된 비용 정의 및 선행 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q103/webgpt.md 이며 외부 업체의 비용식은 아니다.

### 6.2 실제 실행한 최소 산술 회귀시험(합성)

아래는 본 보고서 작성 시 동일한 소형 시간버킷 시뮬레이션을 실행하여 계산한 **합성 단위시험**이다. 임의값이며 산업실측/TAKT 본 엔진 결과가 아니다. 테스트의 목적은 수량서비스를 고정할 때 비교와 무효판정을 어떻게 구현하는지 보여주는 것이다.

- 단일 품목, 초기재고 0, t=0에 두 개의 확정 필요량(합 10개)을 알고 각각 2일과 4일에 요구한다. 신규 주문 합 10개. 긴급 도착은 1일, 정상 공급자의 t=0 약속은 3일. 모든 팔의 실제 도착시간은 동일 케이스별로 지정.
- 정상 단가 1, 긴급 단가 3 [가상 비용/개], 일말 보유비 0.1 [가상 비용/개·일], 긴급 상한 6개, 정상 상한 10개, 부족분은 다음 입고 시 납기 지난 수요 먼저 충당한다. 5일까지 모두 청산. 예제를 단순하게 하기 위해 라인정지·지각·차량별 비용은 0으로 둔다(실제 엔진에서는 포함).
- B0 정상만 주문, B1 고정 분할(긴급 6, 정상 4), P 결품 예상 최소 긴급 배분(2일 필요량만 긴급). 훈련 두 사례의 최대 선행 필요량 6개로 B1의 고정 긴급량을 정한다. P는 동일한 확정 필요량만 활용한다. holdout은 변경하지 않는다.
- 훈련 1은 2일 필요 4개, 훈련 2는 6개; 정상 실제 3일 도착. 정상 홀드아웃은 2일 필요 5개, 4일에 나머지 5개; 정상 실제 도착 4일. 지연 홀드아웃은 동일한 관측 정보지만 정상 실제 도착 5일이다. 지연 여부를 사전에 정책이 알 수 없다.
- 각 일에 입고 → 기존 backlog 충족 → 해당일 신규 수요 충족 → 잔여재고 보유비의 순서로 처리한다. 5일 종료 총 인도량은 모든 케이스에서 10개. 표의 C는 구매+보유비, CPU=C/10이며 일정 내 FR_Q가 100%인 팔끼리만 비용 비교한다.

| 케이스 | 팔 | 정상/긴급 발주(개) | 정시 충족(개/10개) | 재고 개·일 | C | CPU |
|---|---|---:|---:|---:|---:|---:|
| 훈련 1 | B0 | 10/0 | 6/10 | 6 | 10.6 | 1.06 |
| 훈련 1 | B1 | 4/6 | 10/10 | 14 | 23.4 | 2.34 |
| 훈련 1 | P | 6/4 | 10/10 | 10 | 19.0 | 1.90 |
| 훈련 2 | B0 | 10/0 | 4/10 | 4 | 10.4 | 1.04 |
| 훈련 2 | B1 | 4/6 | 10/10 | 10 | 23.0 | 2.30 |
| 훈련 2 | P | 4/6 | 10/10 | 10 | 23.0 | 2.30 |
| 홀드아웃 정상 | B0 | 10/0 | 5/10 | 0 | 10.0 | 1.00 |
| 홀드아웃 정상 | B1 | 4/6 | 10/10 | 8 | 22.8 | 2.28 |
| 홀드아웃 정상 | P | 5/5 | 10/10 | 5 | 20.5 | 2.05 |
| 홀드아웃 지연 | B0 | 10/0 | 0/10 | 0 | 10.0 | 1.00 |
| 홀드아웃 지연 | B1 | 4/6 | 6/10 | 8 | 22.8 | 2.28 |
| 홀드아웃 지연 | P | 5/5 | 5/10 | 5 | 20.5 | 2.05 |

재현 코드(JavaScript, 외부 패키지 없음; 1일 버킷으로 단순화):

~~~js
const cases=[["train1",4,3],["train2",6,3],
             ["holdout-normal",5,4],["holdout-delay",5,5]];
function sim(d1,rday,e){
  const r=10-e;
  let inv=0,backlog=0,ontime=0,received=0,invdays=0;
  for(let t=1;t<=5;t++){
    const rec=(t===1?e:0)+(t===rday?r:0);
    inv+=rec; received+=rec;
    const old=Math.min(inv,backlog);
    inv-=old; backlog-=old;
    const d=t===2?d1:t===4?10-d1:0;
    const n=Math.min(inv,d);
    ontime+=n; inv-=n; backlog+=d-n;
    if(t<5) invdays+=inv;
  }
  const cost=r+3*e+0.1*invdays;
  return {r,e,FR:ontime/10,invdays,cost,CPU:cost/received,backlog};
}
for(const [name,d1,rday] of cases)
  for(const [policy,e] of [["B0",0],["B1",6],["P",d1]])
    console.log(name,policy,sim(d1,rday,e));
~~~

정상 홀드아웃에서 B1과 P는 모두 100% 정시 수량충족, CPU는 각각 2.28과 2.05로 P가 0.23 비용단위/개 낮다. B0는 100%에 실패하므로 싼 비용만으로 우위를 주장할 수 없다. 지연 홀드아웃에서 P는 50%, B1은 60%로 모두 목표를 실패한다. 즉 P는 공급자 약속이 깨지면 취약하고, 이 결과는 수요만 보며 예외수량을 줄이는 정책을 그대로 채택하지 말아야 한다는 반례다. 예제의 안전계수를 산업 수치로 보고하지 않는다. 실제 시험에서는 수요변동·실제 리드타임 분포·예약·교대·도크·장부를 포함해야 한다.

### 6.3 TAKT에서의 본시험 사전 등록 계획

| 항목 | 고정 조건 / 비교 설계 |
|---|---|
| 입력 | item/location 하나를 먼저 택하되 전체 네트워크 물류·BOM·차량/도크 경쟁은 활성. Leipzig 24,780 ticks, 30s/tick(제공 브리프); 타 판은 자체 horizon 명시. |
| 팔 | B0 regular-only (가능한 FR 영역을 확인하는 진단), B1 현재 운영 정책 sealed, B2 계약 rank/quota + 확보 긴급용량의 단순 예외처리, P=3.5절 위험/용량/비용 인식형 예외처리. 선행 보고서의 DIP/TBS는 같은 제약을 부여한 추가 비교팔로 사용할 수 있다. |
| 파라미터 | 사전 고정한 공급 승인 목록, 실제 포장, 약속 변동, 출하·입고 달력, 비용 경계; 후보만 eta, buffer, reservation을 훈련에서 조정한다. 가격/용량을 모르면 현실값으로 확정하지 않고 stress grid로 명시. |
| 서비스 매칭 | FR 목표 f*와 동등 허용폭 epsilon을 소유자 판정 계약으로 먼저 정하고 훈련에서 각 정책의 parameter grid/Pareto frontier를 생성. 보간은 설명용; 실제 실행한 설정만 검증. 매칭 불가한 팔은 비용 순위에서 제외하고 infeasible 보고. |
| 난수 | board/version, 초기 재고·열린 발주, 수요·travel·고장·공급능력 난수 입력을 고정. seed pair별 공유 외생 trace 또는 동일한 entity/시간 키의 random streams로 정책 분기 후 draw 순서 교란을 완화. |
| 훈련/홀드아웃 | 제안: Leipzig 및 Spartanburg의 훈련 seed와 별개 seed 검증, 추가로 Mikawa 또는 Asan 한 판을 완전히 미사용 holdout으로 봉인. 사전 공통 용량 단위와 source 승인 조건이 충족되어야 한다. 어느 판/품번이 가능한지 원 데이터 not found; 선택은 실제 데이터 확보 후 판정 전에 고정. |
| 반복 수 | seed 15짝의 과거 내부 사례는 있었지만 이 정책의 검정력 근거 아님. 훈련 pilot의 paired variance와 필요한 효과 크기로 평가 n을 사전 확정. 임의 예: seed IDs 1–30/1001–1030는 시드 분리 예시이지 업계 권장 반복 수 아님. |
| 비용 경계 | 기존 장부/수정 지각 장부/결산 tail 및 순 입고·수요충족을 함께 저장. 긴급 자원비·공급자 비용·회수금의 관점 명시, 같은 cost unit과 단위 환산. |
| 결과 | source/mode별 발주·출하·입고·예약량, capacity_exception/approval 실패, P50/P90 리드타임·약속오차, FR_Q, 기존 WO OTIF, 정지 tick, WO 지각비, blocked/legal violations, 단위 비용 및 재고/파이프라인. |

이 표의 기준은 이 보고서가 제안한 실험 설계이며 실제 결과가 아니다. 산업 근거는 Oracle의 rank/capacity/대체원 구조(https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309472.htm), HARMAN의 약속 및 긴급 승인(https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf), BMW의 다단계 물량 가시화(https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032)이고 seed-pair/종료장부는 기존 프로젝트 및 선행 보고서의 평가 원칙이다.

각 holdout seed k에서 \(FR^P_k-FR^B_k\), \(CPU^P_k-CPU^B_k\), \(\Delta OTIF_k\) 및 위반을 기록한다. 주 추정량으로 팔별 aggregate ratio \(\sum C_k/\sum U_k\)와 seed-pair별 CPU 차이 평균을 둘 다 보고하되 서로 다른 통계량임을 명시하고 primary를 미리 선택한다. 분모 0인 run은 제외해서 성과를 올리지 말고 failure로 별도 판정한다. paired bootstrap을 쓸 경우 seed pair 단위로 함께 복원 추출하고 신뢰구간을 구한다. FR은 사전 지정한 동등 구간에 있어야 하고 비용 개선 상한이 0 또는 합의한 개선폭 미만인지, OTIF·법적 위반·blocked WO 제약이 충족되는지 확인한다. FR 목표와 equivalence margin, 비용 효과 크기의 자동차 공통 표준값은 not found. 신뢰구간이 넓어 판정이 불가하면 무효/효과 미확정과 실제 효과가 없음을 구별한다.

### 6.4 어떤 결과가 후보를 무효화하는가

| 사전 반증 조건 | 판정 및 조치 |
|---|---|
| 같은 FR_Q 목표 및 허용폭에서 P가 baseline보다 비싸거나 비용차 우위가 재현되지 않음 | 비용 절감 가설 기각 또는 증거 부족. 서비스 수준이 낮은 경우는 비용 비교 자체를 무효 처리. |
| 납기/수량 정의를 제대로 고정하거나 open order와 terminal cost를 포함하자 우위 소멸 | KPI/유한수평 장부 artifact. 채택 금지. |
| 긴급 용량을 실제 확보 가능한 슬롯으로 제한하면 후보가 서비스 불가 | 가상 초과용량에 의존; 실제 공급 제한 안에서 재설계. |
| 공급사·운송 전환 시 같은 물량이 중복 주문·입고되거나 전용 아닌 공유 생산능력을 이중계산 | 물질수지 위반; 모든 성능 비교 무효. |
| 구매/공급사 비용을 상계 전후 나눠 보면 단순 비용 이전이며 전역 정지·지각·차량 비용이 악화 | OEM 비용 감소와 전체 시스템 비용 감소 주장을 분리. |
| holdout 공급사/판에서 promise error·lead-time tail·수요 급증이 학습 범위를 넘어 서비스 악화 | 전이 주장을 기각하거나 범위를 훈련 판에 한정. 위험 추정기 재검증. |
| 같은 품목은 적시 입고되었으나 다른 필수 부품 결품 때문에 전역 장부·OTIF 악화 | 단품 최적과 전체 라인 최적의 불일치. TAKT 기존 판정 계약으로 채택 여부 판단. |

## 7. 실무와 학술 방법 사이의 간극 및 구현 순서

| 선행 학술 보고서의 추상화 | 현장 문서가 추가하는 조건 | TAKT에서 변경할 점 |
|---|---|---|
| regular/expedited라는 두 독립 채널 | 같은 supplier의 운송 전환 및 구매 승인/귀책 구분 | source, transport mode, purchase release, upgrade를 별개 엔티티로 모델링. 출처 https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf |
| 알려진 리드타임·수요분포 | forecast revision, supplier promise, ASN, receipt의 시점별 이력 | \(\mathcal F_t\)만 사용하고 공급원/모드별 분포와 약속오차 분리. 출처 https://www.odette.org/resources/ordering ; https://www.odette.org/resources/delivery |
| 용량은 단순 상수 | 계약 정상/최대 주간능력, 공용설비·교대·실제예약 | 두 채널 공용 능력 중복 차단, 초과 계획은 예외. 출처 https://www.iatfglobaloversight.org/wp/wp-content/uploads/2025/06/Ford-IATF-CSR_June-2025-Release-FINAL.pdf ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/fausp/overview-of-constraint-based-supply-planning.html |
| 하나의 holding/shortage 비용 | 운송 증분비, 구매 귀책, 승인·예약 및 실제 라인 리스크 | 결산 장부 보정·비용 경계와 chargeback 분리. 출처 https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf |
| 정규 안전재고로 위험 완화 | 예측오차, 간헐적 수요와 서비스 지표 차이 | 안전재고식은 시작점, 실제 서비스는 DES로 조정. 출처 https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/article_0702045810.html |
| 평균 배분율로 성능 설명 | 물량/납기/일정 변경/긴급 비용을 별도로 추적 | 고정 FR_Q와 전역 OTIF의 별도 판정. 출처 https://www.odette.org/resources/planning-and-performance |

구현 우선순위 제안: (1) 동작 변경 없는 event instrumentation/물량수지 검사, (2) 계약/출하전환/예약 하드 제약, (3) 현재 정책과 단순 rank/quota baseline의 고정 서비스 비교, (4) 확률적 리드타임 및 결품 예외 정책, (5) held-out 판과 스트레스 검증. 학술적 DIP/TBS를 먼저 넣기보다 측정·용량·공급약속이 신뢰 가능한지부터 판정한다. 이는 실무 관점의 설계 판단으로 어떤 특정 공급 정책이 더 싸다는 검증 완료 선언이 아니다.

## 8. 조사 한계

- IATF SI의 취소선과 Ford CSR의 용량 정의는 원문 페이지 이미지도 확인했다. HARMAN 2024-06은 PDF 본문을 직접 열어 읽었으나 일부 페이지 이미지 요청은 cache miss였으며 텍스트를 근거로 사용했다. 일부 벤더 페이지는 검색 결과만 읽을 수 있어 해당 문서에 근거한 판단을 제한했다. MMOG/LE 및 Odette 세부 원문 전수 열람/라이선스 취득은 하지 않았다.
- 자동차 동일 품목의 실제 regular/expedited source별 timestamp·확정 약속·가격·가용 capacity 원시데이터, 공장별 정책 비교 실측, 보편적 최적 배분비율은 not found. 공개 SCMS는 자료 후보이고 원본 접근과 라이선스의 불일치가 확인되어 수치 계산에 쓰지 않았다. WWI는 합성/소프트웨어 검증용이다.
- 6.2절은 실제 계산한 합성 회귀 예제이고 6.3절 TAKT 실험은 제안 단계다. 레포의 시뮬레이터 실행, 데이터 반출, 파라미터 추정, 실측 비교는 수행하지 않았다. fill-rate 목표 및 정책 우월성의 비용 margin을 대신 확정하지 않았다. 정확한 계약과 데이터 없이 실제 공장 보정값을 꾸며 넣지 않았다.
- 이 보고서는 일반 웹 조사와 GitHub 읽기/쓰기만 사용했다. 원 보고서의 학술 성과는 재검증하지 않았다. 날짜와 발행기관은 확인 가능한 자료의 판본 또는 원문 표기를 사용했으며 명시 연도를 찾지 못한 경우 not found로 표시했다.

## 9. 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 변경/권고 | 근거 URL |
|---|---|
| 구매 공급원 비율과 기존 주문 긴급운송 전환을 별개로 만들고 승인·귀책을 계측 | https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf ; https://www.odette.org/mmoghelp/en/9_mmog_glossary_v41_en.html |
| 납품일정·약속 버전·ASN·실제 양품 수령을 분리하고 미래정보 누출 금지 | https://www.odette.org/resources/ordering ; https://www.odette.org/resources/delivery ; https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 |
| 정상/최대 능력과 실제 공용능력·긴급 예약을 명시하고 부족 시 예외를 표시 | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2025/06/Ford-IATF-CSR_June-2025-Release-FINAL.pdf ; https://www.odette.org/resources/planning-and-performance ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/fausp/overview-of-constraint-based-supply-planning.html |
| rank/quota+예외 처리 baseline을 추가하고 안전재고 공개식을 후보 초기화에만 활용 | https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309472.htm ; https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/article_0702045810.html |
| Spartanburg JIS의 시간 단위 현장 관측을 제한된 시나리오로만 참고, 다른 판은 별도 측정 | https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| 긴급 운송 KPI와 법정/물리 제약을 유지하되 IATF SI 삭제 항목과 OEM 계약을 혼동하지 않음 | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2020/08/IATF-16949-SIs-Aug-2020.pdf ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2025/06/Ford-IATF-CSR_June-2025-Release-FINAL.pdf |
| 공개 데이터로 계측 스키마를 검사하고 실제 자동차 계수 검증은 별도 요구 | https://data.amerigeoss.org/dataset/supply-chain-shipment-pricing-data ; https://learn.microsoft.com/en-us/sql/samples/wide-world-importers-what-is?view=sql-server-ver17 |
| 고정 fill rate·완전 결산·홀드아웃에서 CPU를 검증하고 미충족 팔은 순위 제외 | https://www.odette.org/resources/planning-and-performance ; https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q103/webgpt.md (실험식과 반증 조건은 TAKT 제안) |
