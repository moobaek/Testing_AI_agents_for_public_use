---
id: Q113-webgpt-practice
question_id: Q113
domain: logistics
source: webgpt-practice
title: 유한 지평 시뮬레이션의 끝 효과 — 열린 주문 · 재공 · 기말 재고를 장부에 넣는 법
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q113 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 8.6일 자동차 인바운드 물류 판의 기말 효과: 현장 인계, 납품 책임, ERP/APS와 시뮬레이션 벤더의 관점

조사일: 2026-11-29. 딥리서치 미사용. 기존 일반 조사 원문을 GitHub에서 읽고 대조했다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q113/webgpt.md (열람 blob 4e45a22bbb6251abdcff0b8f77bd96b738b752b2). 일반 조사에서 이미 다룬 동적계획법, 학술적 기말 가치함수, OR-Library, Stockpyl, 검열 및 통계적 워밍업 문헌의 재서술은 최소화하고, 아래에서는 산업계의 실제 데이터 정의, 계약과 계획 시스템의 설정, 검증 절차를 추가한다.

## 0. 결론: 현장에서 8.6일째는 일이 끝나는 날이 아니라 인계일이다

**작지를 완료한 때만 지각비를 기록하는 현행 버그를 고치되, 그것을 실제 공급사 위약금 규정으로 오인하지 말아야 한다.** 이번 시각의 핵심은 미납 의무가 다음 계획으로 넘어가고, 입고 가능 재고와 운송 중 자재와 재공을 나누며, 계획기간의 절단으로 다음 교대에 필요한 재고를 고갈시키지 않는다는 것이다.

이번 조사에서 가장 직접적인 벤더 증거는 SAP IBP 공식 문서다. Safety Days of Supply 계산이 계획기간 뒤의 수요를 보지 못하고, Maximum Days of Supply 제약이 마지막에 재고를 없애도록 유도할 수 있다고 명시한다. 해결 설정까지 제시한다. 이는 우리 문제와 거의 같은 경계 효과의 상용 소프트웨어 사례다. https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/343592b029c94595896e51477ca08505/8b905256edf5c44ee10000000a44147b.html?locale=en-us

| 근거 등급 | 관찰 | 우리 판에서의 의미 |
|---|---|---|
| 산업 협회 권고 | Odette/AIAG LK03은 납품 수량·시간뿐 아니라 이전 기간의 누적 미납/과납도 고려한다. | 기간 경계에서 미납을 지우면 안 된다. 출처: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| OEM 공개 계약 | BMW IPC 2022 §2.8, §3.1–3.7: 계약 종료와 이미 발생한 의무는 구분되며 납기·수량, 공급위기 대응, 합의된 버퍼의 관리가 중요하다. | 단순 실험 종료가 면책·작지 취소가 되지 않게 한다. 출처: https://www.bmwgroup.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf |
| 제품에서 구현된 규칙 | SAP IBP는 지연, 미납, 재고 부족과 과잉을 별개의 비용으로 설정할 수 있다. | 하나의 불투명한 기말 배수 대신 실제 비용과 관리 페널티를 분리한다. 출처: https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/574e94588a4c4a3baf55ee32473c3def.html?MDT_Attr_Appl_Models-BMforMDT=PDS+Additional+Output |
| 실무에서 쓰이는 검증 지침 | VDI 3633 Blatt 3, Blatt 7 및 Blatt 13 초안은 실험 설계, 비용 모델의 표현 범위, 데이터·모델·결과의 V&V를 다룬다. | 종료 장부도 검증 대상이며 실험 목적과 적용 한계를 사전에 문서화한다. 출처: https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-handbuch-fabrikplanung-und-betrieb-band-2-modellierung-und-simulation ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation |
| 제안·미검증 | TAKT 인계 장부, 종료 후 공통 배차, 안전재고 하한 기반 간이 평가, OEM식 보조 KPI. | 아래 반증 시험을 통과한 후 채택한다. OEM의 단일 terminal-value 공식을 직접 찾은 것은 아니다. |

증거의 한계: 실제 대상 OEM의 계약별 요율과 생산·재고 로그는 공개되어 있지 않거나 이번 조사에서 접근하지 못했다. BMW 공개 구매조건, AIAG/Odette 공개 자료, VDI/ISO 공개 카탈로그·초록, 상용 벤더 공식 매뉴얼, 공개 APS/ERP 소스와 사례 발표를 사용했다. 표준 유료 본문을 구입하지 않았다. SAP Help의 일부 페이지는 검색 색인에서 상세 본문이 확인되었지만 직접 열기 시 자바스크립트 셸만 반환되었다. 이를 본문 전부 열람한 것으로 주장하지 않는다. Odette/BMW PDF의 핵심 페이지는 텍스트와 화면으로 확인했고 일부 화면 조회는 실패했다. 실제 엔진 재실행 및 외부 데이터 재현은 하지 않았다. not found는 본 조사에서 확인하지 못했다는 뜻이다.

## 1. (a) 조작적 정의: 현장 계획, 약속, 실행, 정산의 경계를 분리

### 1.1 계획기간 끝과 공급 계약 끝은 다르다

Odette의 Ordering 설명에 따르면 생산부품은 장기 기본계약 아래 세부 납품요구가 생산계획에 맞춰 별도로 전송된다. 가까운 확정 요구와 장기 예측을 함께 전달하는 방식, 또는 둘을 별도 메시지로 보내는 방식이 존재한다. 장기 예측은 통상 6–12개월이라고 설명한다. VDA 4984 v3.0(2022-03-30, VDA 권고)은 OEM→공급사 및 공급사→하위 공급사에 전달되는 납품 일정 EDI를 대상으로 한다. 이는 납기 의무의 정보가 여러 단계에서 변경·갱신된다는 근거이지, 모든 예측 수량을 확정 주문으로 계산하라는 규정이 아니다. https://www.odette.org/process/ordering ; https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03

Microsoft Dynamics 365 Supply Chain Management의 Master plans는 coverage time fence(계획에 포함할 미래 요구), freeze time fence(이미 계획된 주문을 변경하지 않는 구간), firming time fence(계획 주문을 실제 발주·생산 주문으로 확정하는 구간)를 구별한다. 과거 요구를 master planning에서 처리한다. Oracle Fusion Supply Planning도 demand time fence 안에서는 확정 판매 주문 위주로 gross requirements를 계산하며, planning time fence 안의 조달·생산·이동 주문 변경에 제한을 둔다. 두 제품의 세부 설정은 동일하지 않다. https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/master-plans ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faupc/considerations-for-configuring-supply-plan-attributes.html

TAKT 설계 제안: 네 경계를 설정으로 나눈다.

| 경계 | 의미 | 채점에서 해서는 안 될 일 |
|---|---|---|
| H_score | 판 관측·채점 종료. Leipzig 24,780틱 | 열린 작지와 운송 중 자재를 삭제 |
| H_plan(t) | 현재 시각 t에서 배차 정책이 사용할 예측 끝 | H_score가 가까우므로 확정 요구량을 0으로 만들기 |
| H_firm(t) | 확정 주문/이미 실행에 들어간 작업 보호 범위 | 정책이 임의로 납기·수량을 변경 |
| H_follow | 인계 상태가 초래하는 비용을 평가할 별도 실행 종료 | 미해결 의무가 있는데 완전 정산되었다고 주장 |

H_score=24,780틱, 틱당 30초는 프로젝트 내부 브리프(00-PROJECT-BRIEF.md, 외부 공개 URL: not found)의 Leipzig 값이다. 약 8.604일이며 1일은 2,880틱이다(단위 변환). 위 표는 벤더 time fence 개념을 우리 엔진에 대응시킨 제안이지 동일한 ERP 규격이라고 주장하지 않는다.

### 1.2 납품 의무 및 수량의 변경 이력

BMW Group, International Terms and Conditions for the Purchase of Production Materials and Automotive Components(IPC), 2022-12-01, DID-DE-3314443: §3.1은 수량·시간을 중요한 계약 조건으로 다루며 조건과 다른 납품의 반송·거절 가능성을 규정한다. §3.2는 변경 일정의 이의 제기 기한을, §3.3–3.4는 JIT/JIS와 공급위기 통지 및 대응을 다룬다. §2.5에서는 공급사의 임의 변경이 제한되며 §2.8에서는 특정 계약 해지에도 기발생 권리·의무가 영향을 받지 않는다고 명시한다. 따라서 ‘더 늦게 처리하도록 납기 자체를 바꿔 정시율을 높이는 정책’과 실제 고객이 승인한 변경은 구분해야 한다. 출처: https://www.bmwgroup.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf

다음은 프로젝트용 최소 정보 스키마 제안이다. 품목·목적지·요구시각·요구량, 계약/주문 변경 및 ASN의 개념은 위 BMW IPC, VDA 4984, Odette Ordering 및 MMOG 용어집에 근거하며 필드 이름 자체는 TAKT용이다. https://www.odette.org/mmoghelp/en/9_mmog_glossary_v41_en.html ; https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03

| 원장 | 결정 시점 t에 제공할 정보 | 이후 결과/감사에만 사용 |
|---|---|---|
| 주문/납품 일정 | parent_order_id, item, ship_to, release_tick, promised_due, firm/forecast, schedule_revision, qty, 승인된 변경과 변경시각 | 최종 실제 납품·완료, 지연 사유 |
| 물류 | 실제 출발, ASN 수량, 차량 위치, 예상 도착, 도크, 적재량, 운전·휴식 남은 시간 | 미래 실제 도착, 하역 및 입고 검사 결과 |
| 생산 | BOM, 예약량, 실제 가용재고, 진행 중 배치, 잔여 공정시간, 교대 달력 | 미래 고장/수율 실현, 완료 |
| 기말 인계 | 시작부터 누적 납품/미납, 가용재고와 격리 재고, 확정 예정 입고, 잔여 작업 및 비용 계정 | H 이후 평가의 결과; 정책에 미래 실현값 제공 금지 |

발주·납품 일정이 시뮬레이터 내부 작지와 1대1이라는 증거는 없다. 지금 프로젝트 OTIF는 작지의 완전 완료 기준이다. 트럭 출발, 고객 도착, 하역·사용 가능화, 공장 작지 완료를 서로 다른 이벤트로 보존하되 공급사 계약이 없는 내부 작지에 OEM 계약을 강제로 적용하지 않는다.

## 2. (b) 현장 지표의 표준: 미납 이월과 납품 정확도

### 2.1 Odette/AIAG LK03의 결정적인 차이

Odette International Ltd 및 Automotive Industry Action Group(2020-05), Key Performance Indicators for Automotive Supply Chain Management, LK03 v2.01, §2.1 및 Appendix A. 이 권고는 거래 당사자(동일 기업의 두 공장 포함) 사이의 SCM 지표를 대상으로 하고 내부 재고·원가 및 운송사업자 지표 전체를 대신하지 않는다. 합의된 확정 수량 및 시각을 대상으로 납품을 평가하며, 실제 측정점은 계약에 따라 출발 또는 도착일 수 있다. 이전 기간의 과소·과다 납품을 이월해 평가하고, 미납을 뒤늦게 해소한 기간도 정확 납품으로 회복 처리하지 않는다. 요구도 납품도 없는 기간은 평가하지 않는 예외가 있다. VMI에서는 납품 일정 대신 합의된 min/max 재고 범위 충족 여부를 사용할 수 있다. 원문 §2.1.3–2.1.7, pp.10–12: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

다음 수식은 그 원칙을 우리 로그에 적용한 간단한 구현이다. LK03의 모든 예외·허용오차·평가 규칙을 재현했다고 주장하지 않는다.

품목 k, 고객 노드 n, 납품 시간 버킷 b에 대해:

$$
Z_{nkb}=Z_{nk,b-1}+D_{nkb}-Y_{nkb},
\qquad
B_{nkb}=\max(0,Z_{nkb}),
\qquad
E_{nkb}=\max(0,-Z_{nkb}).
$$

- D: 해당 버킷에서 확정된 납품요구 수량(개).
- Y: 해당 버킷에서 계약상 측정점으로 실제 인정한 납품 수량(개).
- Z: 시작 누적 편차를 포함한 순미납(개). 양수는 부족, 음수는 과납.
- B, E: 각각 누적 순부족과 순과납(개). 별개 작지의 미완료 수량과는 구별된다.
- b: 하루·교대·시간 등 실제 납품 일정의 버킷. 틱은 계산 단위일 뿐 계약 평가 주기와 같을 필요가 없다.
- Z의 리셋은 합의된 cumulative start date 또는 정당한 정정 이벤트에만 허용한다. 임의 관측 종료에서는 이월한다.

MMOG/LE Glossary의 Cum-Based System은 누적 출하·입고 수량을 이용해 순소요량과 납기초과 수량을 계산하는 시스템으로 설명한다. https://www.odette.org/mmoghelp/en/9_mmog_glossary_v41_en.html

정확 납품의 단순화된 보조 지표:

$$
A_{nkb}={\bf1}\{Y_{nkb}=D_{nkb},\
\text{time\_condition}_{nkb},\ Z_{nk,b-1}=0\},
\qquad
DA=100\,\frac{\sum_{(n,k,b)\in\mathcal M}A_{nkb}}{|\mathcal M|}.
$$

M은 계약상 측정 대상인 품목·노드·시간 구간의 집합이다. 요구와 납품 모두 0인 구간을 제외하고, 허용오차·외생 일정 변경·측정점·합의된 예외를 적용한다. 분모가 0이면 NA. 이 식은 LK03 §2.1.4–2.1.6의 조건을 단순화한 TAKT 보조 지표 제안이다. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

합성 검증 예시(실측 아님): 한 부품에 첫째 및 둘째 교대에서 각각 10개가 필요하고 초기 편차가 0이다.

| 정책 | 1교대 실제 | 1교대 B | 2교대 실제 | 2교대 B | 두 교대 DA(위 단순식) |
|---|---:|---:|---:|---:|---:|
| 제때 공급 | 10 | 0 | 10 | 0 | 100% |
| 후속 교대에 만회 | 0 | 10 | 20 | 0 | 0% |
| 다음 판으로 넘김 | 0 | 10 | 0 | 20 | 0% |

마지막 두 정책은 두 번째 교대까지의 정확 납품 비율만 같을 수 있지만 인계할 미납 수량이 다르다. 따라서 DA, 원래 작지 OTIF, 기말 B를 동시에 기록한다. 누적 순미납은 미래 납품 요구와 과납을 상계할 수 있어 주문별 지각과 같지 않으므로 결코 작지 원장을 대체하지 않는다.

### 2.2 IATF 및 Ford: 공급 실패, 정지, 긴급 운임의 병행 감시

IATF 16949:2016의 공급사 모니터링 관련 sanctioned interpretation(SI 19, 2022-05 공개본)은 납품 일정 실적과 수령 공장에서의 교란 등을 다룬다. SI의 premium freight 항목 변경 사유도 있으므로 이전 개정본의 모든 항목을 현재의 절대 요구로 읽지 않는다. https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf

Ford Motor Company(2026), Customer-Specific Requirements for IATF 16949:2016, effective 2026-11-09, SCCAF 프로그램용, §8.4.2.4 p.31은 하위 공급망의 정시 납품 목표 100%, 지연·위험 통지, 지연으로 인한 긴급 운임 최소화에 관한 요구·권고를 명시한다. Ford 요구이며 다른 OEM의 수치로 전용할 수 없다. https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/11/Ford-IATF-CSR_Nov-2026-SCCAF.pdf ; 개정 안내: https://www.iatfglobaloversight.org/news/11-november-2026-ford-iatf-and-ppap-csrs-have-been-updated/

AIAG/Odette Global MMOG/LE는 공급망 역량 평가 도구이며 VDA QMC도 이를 공통 공급망 평가·개선 및 벤치마킹 절차로 소개한다. 평가 도구와 실제 성과 KPI는 구분된다. 이 도구가 단일 지각·정지 비용률을 정한다는 근거는 not found. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline ; https://vda-qmc.de/en/education/960-global-mmog-le/ ; https://www.odette.org/process/planning-and-performance

우리 판에서 긴급 복구 시 평가할 항목은 정지 틱, 정상 배송과 긴급 수송의 증분 비용, 잔여 미납, 미완성 차량/제품 수량, 계획 수정 횟수다. 정지비와 지각비를 동시에 경제 비용으로 합산하는 것은 현행 계약 유지에 필요한 선택이지만, 이미 동일 손실을 대변하는 요율이라면 중복 계산 위험을 문서화해야 한다. LK03 §2.4는 생산계획 변경, 미완성 제품 및 라인 정지 등 별도의 영향 지표를 둔다. 내부 비용 및 보상 중복의 실제 범위와 OEM별 비용 단가: not found. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

## 3. (b) SAP IBP: 실제 상용 계획 시스템의 지각·미납·재고 페널티

### 3.1 지연과 미납은 별개 설정이다

SAP Integrated Business Planning, 온라인 제품 문서 Cost Rules(동적 문서, 고정 발행연도 not found)는 order-based optimizer의 비용 설정에 다음을 구별한다.

| 비용 설정 | 문서의 단위 | 실무적 차이 |
|---|---|---|
| Inventory holding | 단위/일 | 실제 재고가 있는 기간 |
| Safety stock violation | 안전재고 미달 단위/일 | 공급위험 억제 |
| Maximum stock violation | 상한 초과 단위/일 | 과잉·저장능력 관리 |
| Transportation | 운송 단위별 및 고정비 | 수량과 이동 조치 |
| Late delivery | 단위/지각 일수 | 늦었으나 공급된 수량 |
| Non-delivery | 미납 단위 | 공급하지 못하는 의무 |

SAP는 이 Cost Rules의 값이 통화 가격이 아니라 상대적 계획 비용일 수 있음을 명시한다. 출처: https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/574e94588a4c4a3baf55ee32473c3def.html?MDT_Attr_Appl_Models-BMforMDT=PDS+Additional+Output

Time-series-based supply planning의 Late Delivery 문서에서는 기본적으로 다음 기간으로 미납을 이전하지 않아 lost sales로 다룰 수 있고, 최대 지각 허용 기간 및 관련 비용 key figure를 지정하여 이월을 허용하는 방식이 제공된다. 따라서 실제 시스템도 설정을 검토하지 않으면 미납 누락 또는 다른 계약 해석이 일어날 수 있다. 출처: https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/65934c564a9ff81ae10000000a441470.html

이를 참고한 TAKT의 평가 장부 분리 제안:

$$
J_{\rm reported}(H)=C_{\rm idle}+C_{\rm fleet}+C_{\rm hold}+C_{\rm other}+A_{\rm late}(0,H).
$$

$$
J_{\rm planning}(H)=J_{\rm reported}(H)+P_{\rm unserved}(H)+P_{\rm stock}(H)+P_{\rm other}(H).
$$

- 첫 번째는 기존 경제 비용 항목과 H까지 발생한 지각비 A_late의 합.
- 두 번째의 P는 약속 위반 및 재고 목표를 유도하는 계획 페널티. 통화와 게임 비용단위, 임의 가중치 여부를 반드시 표시한다.
- 실제 인계 비용으로 후속 실행 J_follow를 사용하는 경우 같은 미납·미달 효과의 P를 다시 경제 비용처럼 합산하지 않는다.
- 계약상 H에서 납품 포기/취소를 실제로 확정하는 경우에만 non-delivery/lost sale의 독립 비용을 계산한다. H가 관측 절단이면 미완료를 포기로 간주하지 않는다.

현행 q_i 고정의 작지 전체 가중 계약을 그대로 유지하고 H까지의 열린 작지 지각분을 별도 정산하면, 초기 미납이 없을 때 다음의 정확한 차이가 된다(일반 조사에서 이미 증명한 항등식이므로 요약만 한다).

$$
A_{\rm late}(0,H)-C_{\rm legacy,late}(H)
=\sum_{i:\,\mathrm{open\ at}\ H}p_i q_i\max(0,H-d_i).
$$

p_i: 비용단위/(개·틱), q_i: 주문량(개), d_i: 납기(틱). 초기 미납은 시작 이전 발생분을 빼고 이번 구간만 기록한다. SAP의 단위별 일수 비용을 그대로 이식하면 부분 완료에 따라 지각 가중이 감소하는 다른 계약이 될 수 있으므로, 기존 전체 작지 계약 수정과 분리한다. 근거: 위 프로젝트 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q113/webgpt.md 및 SAP 비용 규칙. 단일 OEM의 실제 틱별 지각비가 이 형태라는 근거는 not found.

### 3.2 SAP 문서가 직접 지적하는 기말 재고 고갈

SAP IBP Stock and Buffer Stock Key Figures(online help, 문서 연도 not found)의 두 경고:

1. Safety Days of Supply가 미래 요구를 포괄해야 하지만 그 범위가 계획기간 이후로 넘어가면 optimizer가 그 부분을 자른다. 마지막 날 다음의 필요한 수량은 보통 안전재고 key figure SAFETYSTOCKTS의 명시 수량으로 반영하는 해결법을 제시한다.
2. Maximum Days of Supply도 같은 절단을 겪으며 마지막에 미래 요구가 없으므로 계획이 재고를 소진시키도록 유도될 수 있다. 문서는 마지막 기간의 이 key figure를 비우거나 MAXSTOCK 수량을 사용하는 방법을 설명한다. 일부 휴리스틱의 마지막 target/safety 설정 또한 0이 되는 동작을 설명한다. 출처: https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/343592b029c94595896e51477ca08505/8b905256edf5c44ee10000000a44147b.html?locale=en-us

TAKT에서는 다음 운송·생산 가능 시점까지의 요구량으로 기말 인계에 필요한 최소 재고를 계산하는 후보를 둔다. 이는 벤더 동작을 참고한 프로젝트 정의다.

$$
I^{\rm need}_{nk}(H,u)
=\sum_{\tau=H}^{u-1}D^{\rm known}_{nk\tau},
\qquad
I^{\rm eff}_{nk}(H,u)=I^{\rm usable}_{nk}(H)+
\sum_{j:\ H<\widehat a_j\le u}\widehat q^{\rm usable}_{jnk}.
$$

$$
G_{nk}(H,u)=\max\{0,\ I^{\rm need}_{nk}(H,u)-I^{\rm eff}_{nk}(H,u)\}.
$$

- u: H 후 특정 미래 시점(틱), H 이후 보충 가능시각·생산 달력에 맞춰 선택.
- D_known: H에 알려진 계획 요구(개/틱). 실제 미래 난수 수요가 아니다.
- I_usable: 사용 가능하며 다른 확정 용도에 중복 배분되지 않은 현재 재고(개).
- a_hat, q_hat: 입고 예상시각 및 해당 노드에 실제 사용 가능할 것으로 추정한 예정 수량.
- G: 시점 u까지의 부족 수량(개).
- 중간 시점 재고 고갈을 놓치지 않도록 H부터 보충·생산 가능한 구간의 여러 u에서 검사한다. 이후 입고가 앞선 시각의 부족을 소급 해소하지 못한다.

검사한 모든 시점의 G를 단순 합산해 손실 비용으로 만들지 않는다. 동일 물량이 여러 시점·여러 BOM 단계에 중복 잡힐 수 있다. 단가 없이 우선 물리 상태 지표를 만들고 실제 tail에서 보정한다. 더 엄격한 가용 재고 모형과 비교한다. 특히 현 브리프에 따르면 stock은 공장×품목별 숫자이며 입고 후 lot identity가 없으므로 주문별 정확한 물리 lot 추적을 꾸며내면 안 된다. 배분 장부를 쓰되 배분 규칙을 고정하고 물리 lot와 구분한다(내부 브리프, 공개 URL: not found).

예컨대 다음 교대 필요량 100개, 종료 시 현재 가용 40개, 그 교대 뒤 도착 예정 60개면 그 교대 전에 검사한 G는 60개다. 모든 운송 중 물량을 종료재고에 가산하면 잘못 0개가 된다. 합성 검증 사례이며 수치는 표준 추천값이 아니다.

### 3.3 재고 위반 계산, 벌점 중복, 시간의 단위

SAP IBP Location Product Key Figures의 공식 예제는 재고 목표가 매 기간 6, 예상 재고가 차례로 8, 6, 5, 0, 위반 단가가 2인 경우 비용이 0, 0, 2, 12로 합계 14임을 보인다. 이 값은 실제 기업의 측정 요율이 아니라 설명용 데이터다. 문서는 Safety Stock과 별도 periods-of-supply 조건의 위반 벌점이 각각 부과될 수 있다는 점도 설명한다. https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/83f01bf1eefc42e3a96d92662e242866.html

동일 의미의 식(우리 표기):

$$
P_{\rm stock}=\sum_{b,n,k}
\left[\lambda^-_{nkb}(S_{nkb}-I_{nkb})^+
+\lambda^+_{nkb}(I_{nkb}-M_{nkb})^+\right].
$$

b는 계획 기간, S/M은 안전/최대 재고(개), I는 기말 예상재고(개), lambda는 비용단위/개/버킷, x^+=max(0,x). 한 번의 기말 부족금과 일별 위반 비용은 다른 차원을 가진다. 예를 들어 일 단가를 틱당 단가로 선형 환산하기로 계약했다면 2,880으로 나눈다. 작업일 단가는 교대 달력에 맞춘 실제 포함 틱으로 변환해야 한다. SAP의 비용을 사용자 프로젝트의 화폐 단가로 그대로 복사할 근거는 없다.

현장 JIT에서는 과잉도 문제가 되므로 안전재고를 무한히 쌓으면 우수하다는 점수도 피해야 한다. Toyota Motor Corporation, 75 Years of Toyota(2012, 공식 기업사), Production Parts Logistics는 후공정 필요량에 맞춘 pull 수송으로 과잉 생산을 줄이는 원칙을 설명한다. 모든 재고를 H=8.6일에 없애라는 뜻은 아니다. https://www.toyota-global.com/company/history_of_toyota/75years/data/automotive_business/production/logistics/production_parts/index.html

## 4. (b) 재공품, 운송 중 재고 및 잔존가치: ERP와 운영비의 차이

### 4.1 생산 완료 이전 WIP의 소멸을 금지

SAP S/4HANA Cloud Product Cost by Order, Work in Process (WIP) Capitalization(버전 2608.500 공개 문서)은 미완료 제조 주문을 실제 차변 비용과 입고 대변 가치의 차이로 평가하는 방법을 설명한다. 완성 수량이 입고되면 제조 주문 계정의 일부가 정리된다. 이전 기간의 WIP를 완료 시 다시 비용으로 단순 가산하지 않는다. https://help.sap.com/docs/SAP_S4HANA_CLOUD/4032610758dc437089f0c28320eec93f/265226628667455c9b30e98fe5978917.html?version=2608.500 ; https://help.sap.com/docs/SAP_ERP/4808e98a72a54bb48612befba5ead85b/ebfe8c53d7d8ec23e10000000a174cb4.html?locale=en-US&state=PRODUCTION&version=6.17.latest

$$
WIP^{\rm book}_i=\mathrm{Debits}_i-\mathrm{Credits}_i.
$$

위 차이는 적용 대상인 미완료 제조 주문의 회계상 가치(통화 단위)이며 상태, 정산 및 예약금 처리 조건이 있다. WIP의 미래 경제적 편익, 완성 가치, 즉시 가용 수량, 남은 공정비용과 동일하지 않다. SAP 공식 WIP 예시에서 최초 발생 원가 2,400 USD, 부분 입고 1,200 USD이면 첫 기간 WIP는 1,200 USD로 설명한다. 이것은 회계 교육 예제이지 자동차 제조 원가 측정치가 아니다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/5e23dc8fe9be4fd496f8ab556667ea05/8be3d7531a4d414de10000000a174cb4.html?q=CJZ8

공개 ERPNext Work Order와 Stock Entry 문서는 자재를 WIP 창고로 이동하는 수량, 소비된 수량, 완성품 창고로 가는 입고, 스크랩 창고를 구별한다. 재공 상태의 자재는 아직 완성품이 아니다. https://docs.frappe.io/erpnext/work-order ; https://docs.frappe.io/erpnext/stock-entry

TAKT 물리 장부에서 다음 사건을 별도로 보존한다(설계 제안):

| 사건 | 감소 계정 | 증가 계정 | 관측 종료 후 |
|---|---|---|---|
| 출하/적재 | 발지 가용 또는 예약재고 | 차량 적재/운송 중 | 도착·하역·입고까지 이월 |
| 입고 확인 | 차량 적재/입고 대기 | 착지 가용 또는 검사대기 | 실제 가용화 시각 유지 |
| 배치 시작 | 자재 가용/예약 | WIP 또는 BOM 소비 흐름 | 남은 공정·설비 점유와 함께 이월 |
| 배치 종료 | WIP | 완료품/스크랩 및 실제 공정 변환 | 완료 수량과 주문 상태 갱신 |
| 내부 이동 취소 | 원래 이동 상태 | 적법한 반환/재배분/취소 사유 | 삭제로 표현하지 않음 |

품목별 위치 단위 수량은 다음과 같이 재조정할 수 있다. frePPLe Inventory Report가 제시하는 기간 수량 항등식의 TAKT 확장이다. https://frepple.com/docs/current/user-interface/plan-analysis/inventory-report.html

$$
I_{nk}(b+1)=I_{nk}(b)+R_{nkb}+P_{nkb}-U_{nkb}-S_{nkb}-X_{nkb}+Adj_{nkb}.
$$

R 입고, P 해당 품목 생산 입고, U 공정 투입·소비, S 출하, X 폐기, Adj 부호 있는 실사/정정(모두 개). 각 사건은 한 번만 반영한다. 상위 품목을 생산하는 BOM 변환 전후 단위가 다르므로 전 품목 단순 개수 합을 보존 법칙으로 검사하지 않는다. 구성품별 소비·완성 및 스크랩의 관계를 검사한다.

frePPLe Inventory Report에서는 현재 버킷의 시작·종료 재고, WIP 제조 주문, 운송 중 distribution order, 구매 발주 중인 물량, 판매 주문/예측 backlog를 구별한다. 시작 재고는 직전 기간의 종료 재고이며 일반적으로 기간 말 재고를 초기화하지 않는다. 참고: https://frepple.com/docs/current/user-interface/plan-analysis/inventory-report.html ; https://frepple.com/docs/current/user-interface/plan-analysis/forecast-report.html

### 4.2 잔존가치가 실제로 필요한 상황: 생산 종료·사양 변경

BMW IPC §2.4는 구매자의 변경으로 양산에서 더 쓰지 못하게 된 일부 완성·반제품 및 원재료에 대해, 합의된 조건과 대체 사용 불가능 여부에 따라 실제 발생비를 보전하는 조항이 있다. 납품 일정이 변경 요구 수령 후 1개월 안에 있는 물량 또는 구매자가 서면 요청한 버퍼 재고 등 조건이 붙는다. 실제 폐기·유휴 자산 정산은 계약 이벤트이며 임의의 실험 종료와 같지 않다. MMOG/LE glossary에서 balance out은 품목 생산 중단 전 최종 소요량, salvage는 재작업·재사용·재활용 등의 처분 개념으로 설명된다. https://www.bmwgroup.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf ; https://www.odette.org/mmoghelp/en/9_mmog_glossary_v41_en.html

기존 일반 조사가 인용한 IAS 2의 재고 가치 평가와 운영 평가의 차이는 유지하되 이번에는 계약 및 ERP의 상태 중심으로 확장한다. https://www.ifrs.org/issued-standards/list-of-standards/ias-2-inventories/

| 실제 평가 목적 | 기말 처리 |
|---|---|
| 정상 계속운영 | 재고와 WIP를 가용성/시각/품목·노드로 인계한다. 폐기나 매각을 자동 가정하지 않는다. |
| 다음 교대 운영 인계 | 확정수요, 예상 입고, 부족/과잉, 예약 및 검사대기, 처리해야 할 작업, 차량 법규 상태를 기록한다. |
| 실제 EOP·품번 전환 | 남은 확정 요구, 서비스 부품 의무, 대체 사용 가능성, 실제 폐기·운반·재작업 비용, 고객과 합의한 보전금을 분리한다. |
| 폐쇄 및 청산 | 매각, 반환, 폐기 등 실제 정책에 따른 순회수액과 잔여 계약 비용을 적용한다. |

실제 처분이 지정된 경우의 후보 식:

$$
V^{\rm disposal}(H)=\sum_\ell
(q_\ell v_\ell-c_\ell^{\rm dispose}-c_\ell^{\rm rework}-c_\ell^{\rm transport})
$$

ell은 각 처분 물량/자산, q는 수량, v는 계약상 실현 가능한 단위 회수액, c는 서로 중복되지 않는 비용(비용단위). 평가 목적에서 필요한 경우 V를 비용에서 차감하고 남은 주문 책임을 별도 가산한다. 실제 회수액, 비용의 범위, OEM별 salvage율, 특정 차종의 불용화율: not found. 100% 재고 원가를 회수액으로 계산하거나 미래 사용과 처분 수익을 동시에 인정하지 않는다. 식은 현장 계약 원칙을 토대로 작성한 구현 제안이다.

### 4.3 BMW의 지연 배상과 TAKT 지각비는 다르다

BMW IPC §3.5의 손해배상은 공급 의무 위반 및 관련 귀책·준거법에 조건이 붙고, lost profit 청구에 관해서는 납기 초과 10일 초과 또는 §3.4 의무 위반이라는 문언이 있다. 이것은 모든 손해가 처음 10일 동안 면제된다는 규정이 아니며 모든 BMW 공급계약에 같은 금액이 발생한다는 뜻도 아니다. §3.7은 합의된 버퍼 또는 공급 위기에서 월간 또는 구매자가 정하는 합리적 주기로 재고 수준을 알려야 한다고 한다. https://www.bmwgroup.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf

10일이라는 숫자는 우리 판의 8.6일보다 길다. 그러므로 8.6일짜리 실험에서 손해배상 사건이 관측되지 않는 것과 실제 공급 리스크가 없다는 판단을 동일시해서는 안 된다. 이 비교는 프로젝트 길이와 공개 계약 문언의 단위 비교이지, 모든 작지의 계약이 BMW의 해당 구매조건이라는 주장이 아니다. 실제 계약 청구 장부를 추가하려면 법적 조건과 손해 실측치를 별도 검증해야 한다. 운영 지각비 p_i는 현재 시뮬레이터의 평가 요율로 남겨 둔다.

## 5. (b) 워밍업·쿨다운과 종료 버튼의 실무적 사용

VDI(독일기술자협회) 3633 시리즈에는 Blatt 3(1997-12, Experimentplanung und -auswertung), Blatt 7(2001-03, Kostensimulation), Blatt 12(2020-07, Simulation und Optimierung), Blatt 13(2023-02 공개 확인본은 초안, Verifizierung und Validierung)이 있다. 공개 카탈로그 및 초록이 확인한 범위에서 실험 계획과 비용 모델 범위, 목적 적합성 검증이 중요하다. 이 자료에 특정 자동차 판에 대한 정해진 예열 길이·기말 페널티 단가가 있는지는 유료 본문 미확인으로 not found. https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-handbuch-fabrikplanung-und-betrieb-band-2-modellierung-und-simulation ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-3-simulation-von-logistik-materialfluss-und-produktionssystemen-experimentplanung-und-auswertung-1 ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-7-simulation-von-logistik-materialfluss-und-produktionssystemen-kostensimulation ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation

ISO 22400-1:2014(2025 재확인), ISO/TC 184/SC 5, 산업 중립 MOM KPI의 개념·용어·구성 프레임워크를 제공한다. 그 공개 초록이 우리 게임의 종료 비용률을 정하지는 않는다. ISO/IEC/SEMI/ASTM/SAE에서 본 문제의 자동차 유한기간 terminal charge/쿨다운 일수를 정한 직접적인 조항: not found. 전체 표준의 부재를 증명한 것은 아니다. https://www.iso.org/standard/56847.html

| 벤더 기능 | 공개 문서에서 확인한 동작 | 적용 |
|---|---|---|
| FlexSim 20.0 Running Simulations | 정해진 stop time에 도달해도 후속 이벤트가 있으면 실행을 재개할 수 있다. Warmup 종료 후 통계 초기화를 지원한다. | 상태를 초기화하는 것과 성과 통계를 초기화하는 것을 분리. https://docs.flexsim.com/en/20.0/FlexSimUI/RunningSimulations/RunningSimulations.html |
| FlexSim Experimenter 20.2/24.2 | stop/run time, warmup 및 반복 수, performance measure를 설정한다. 20.2 설명은 Run Time−Warmup Time의 구간에 대한 통계 수집을 명시한다. | H가 관측 기간이면 warmup과 별도 매개변수. https://docs.flexsim.com/en/20.2/Reference/Tools/ExperimenterOptimizer/ExperimenterOptimizer.html ; https://docs.flexsim.com/en/24.2/GettingData/AdvancedDataGathering/RunningJobs/RunningJobs.html |
| AnyLogic Model Time / Simulation | 종료 시간·달력 날짜 및 고정 seed를 지정할 수 있다. | H, 교대 시작, seed와 스냅샷 ID를 실험 입력에 명시. https://anylogic.help/anylogic/experiments/model-time.html ; https://anylogic.help/anylogic/experiments/simulation-experiment.html |
| AnyLogic Optimization | 종료 시 목적함수가 의미 있고 통계가 대표적이어야 한다는 지침을 설명한다. | 단지 Stop Time이 도래했다고 비용 평가 완료로 해석하지 않는다. https://anylogic.help/anylogic/experiments/optimization.html |

벤더의 기능은 일반적 권고이지 자동으로 TAKT의 사용자 정의 비용·코호트·미납을 정산하는 기능이라는 증거가 아니다. FlexSim의 일부 구버전 도움말은 legacy 안내로 전환되었으며 AnyLogic Optimization 본문은 직접 열기에서 403이었으나 검색 결과에 공개 설명이 확인됐다. 정확한 벤더별 사용자 정의 비용 reset callback 구현과 성능은 not found.

TAKT의 실험 유형별 기본안(연구 제안):

| 목적 | 초기 조건 | 관측 종료 이후 |
|---|---|---|
| 실제 특정 주간/교대 재현 | 현장 스냅샷 또는 봉인된 공통 초기 상태; 그 시점부터 발생한 비용 포함 | 동일한 확정 의무를 다음 구간으로 이월, 인계 평가 |
| 평상 운영 정책 비교 | 이전 교대부터 공통 정책으로 워밍업하고 H의 시작에 계측만 reset. 다른 정책 비교는 동일 초기 상태 또는 목적에 따른 각 정책 정상 초기 분포를 구분 | 동일 후속 수요/교대 지속, 공통 정책 인계 비교 및 각자 정책 지속 검증 |
| 특정 주문 코호트 납기 평가 | 주문 cohort의 release 및 due 고정 | 필요하면 완료까지 drain하되 신규 수요 차단 여부와 후속 비용을 명시 |
| 실제 종료/폐쇄 | 폐쇄 시나리오 및 계약 이벤트 명시 | 처분/반환·잔존 계약 의무 실제 처리 |

마지막 두 행을 혼동하지 않는다. 정상 운영을 평가하는데 H에서 모든 신규 수요를 끊고 남은 주문만 처리하면 후속 트럭과 설비의 경합이 없어져 실제 인계 가치를 과대평가할 수 있다. 이는 프로젝트 제약에서 도출되는 가설이며, 실제 수요 지속 tail과 고정 코호트 drain을 나란히 비교하여 반증한다. 정확한 warmup/cooldown 최적 길이는 대상 판 실험이 필요하며 not found.

## 6. (c) 현장에서 보고된 수치: 실제 적용 숫자와 데모값의 구분

다음은 새로운 출처에서 확인한 숫자다. 회계 단가가 아닌 time fence, 계약 조건, 계획 가중치, 현장 규모의 사례가 많다.

| 항목 | 공개 숫자 | 조건 및 전이 한계 | 근거 URL |
|---|---|---|---|
| 자동차 EDI 예측 범위 | 통상 6–12개월 | 확정 납품 일정과 예측의 결합 방식에 대한 설명; 8.6일 평가 길이를 직접 정하지 않는다. | https://www.odette.org/process/ordering |
| BMW IPC §3.2 일정 변경 이의 기간 | 변경 효력이 10 작업일 이내이면 1 작업일, 11 작업일~3개월이면 3 작업일, 그 이상이면 10 작업일 | 공급 조건의 변경 처리; dispatch lookahead 추천 길이 아님. | https://www.bmwgroup.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf |
| BMW IPC §3.5 및 §3.7 | lost profit 관련 10일 초과 또는 별도 의무 위반 조건; 버퍼 통지 월간 또는 별도 지정 | 금액·실제 판 위약금은 미공개. | https://www.bmwgroup.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf |
| Ford SCCAF CSR | 정시 납품 목표 100% | OEM 및 적용 프로그램 특정 요구. 실제 OTIF 달성률과 다르다. | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/11/Ford-IATF-CSR_Nov-2026-SCCAF.pdf |
| Oracle Fusion Order Promising 25D | 공급/수요 past-due 고려기간 10–90일, 벤더가 대부분 구현에서 관찰했다고 보고 | 주문 약속 계산에 대한 설정 사례이지 실제 계약 의무의 만료가 아님. 빈 설정이면 이미 납기가 지난 요구를 무시할 수 있음. | https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/fascp/past-due-supply-and-demand-considerations.html |
| SAP IBP Generated Costs in Optimization | demand prioritization 기본 non-delivery weight 1,000, late-delivery weight 50; 계획 첫 기간 할인 0%, 마지막 10%, 중간 선형 | 상대 비용 가중치 및 조기 요구 우선 로직. 1,000/50=20이므로 20일분 비용과 유사하다고 단정하면 안 된다(단위·가중·부분 납품·우선순위 확인 필요). | https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/1d2a25023e954409b0b5624bcafdba95.html?q=service+level+prediction |
| SAP Safety Days of Supply 달력 예시 | 5 작업일/주에서 5일의 요구는 통상 7달력일에 걸칠 수 있음 | 주말·공휴일 및 교대 달력에 따른 예시. 주 7일 운영에 직접 전이 불가. | https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/343592b029c94595896e51477ca08505/8b905256edf5c44ee10000000a44147b.html?locale=en-us |
| SAP 재고 하한 위반 예제 | 목표 6, 단가 2, 4기간 합계 14 | 합성 예제. 단위 시험용으로 적합하며 비용 보정값은 아님. | https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/83f01bf1eefc42e3a96d92662e242866.html |
| BMW Regensburg 현장 | 57초/차량, 작업일 최대 1,400대, 약 50 무인 견인차 및 140 이상 운반 로봇, 약 10,000회 부품 운반/작업일 | 공장 내 JIT/JIS 공급 규모. 공장 간 트럭 수, 공장별 정지 요율과 동일시 불가. | https://www.press.bmwgroup.com/global/article/detail/T0445860EN/intelligently-connected-factory:-bmw-group-plant-regensburg-drives-digitalisation-and-automation-of-logistics-with-cloud-based-traffic-control-system?language=en |
| Ashok Leyland 계획 사례 | 12주 수요 주기, 4개 공장/6개 조립 라인, 600 초과 구성 변형, 60 초과 주요 외부 조달 부품/aggregate | 상용차의 MPS 계획 최적화; 독립 현장 데이터나 DES tail 정답지는 아님. | https://blogs.sw.siemens.com/tecnomatix/better-planning-and-logistics-optimization-with-plant-simulation/ |

SAP의 Generated Costs 공식 문서에 나온 일반 수요의 우선순위 비용 생성식은 다음과 같다(동일 의미의 표기):

$$
c_j=w\left(1+\frac{1}{\mathrm{priority}_j+1}\right).
$$

w는 late 또는 non-delivery weight, priority_j는 segment의 순위다. 계획 시작부터 마지막 기간까지의 선형 할인 역시 적용한다. 이를 우리 판의 현금 비용이나 물리적 지각 비용으로 채택하면 종료 근처 주문의 비용 가중이 달라지는 또 다른 설계 선택이다. 도입을 권고하지 않는다. 근거: https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/1d2a25023e954409b0b5624bcafdba95.html?q=service+level+prediction

Oracle의 관찰(10–90일)을 “오래된 주문은 삭제 가능”으로 해석하지 않는다. 설정한 조회 범위 밖의 과거 수요를 계획에서 제외하는 제품 동작이 있으므로, 계획 엔진이 무시하는 주문과 기업이 여전히 부담하는 주문을 별도의 원장으로 관리할 필요가 있다는 반면교사로 사용한다.

### 6.1 사례 발표의 근거 강도

- Saskia Graser/BMW Group(2024-10-29, BMW PressClub Global), Regensburg ATS 공개 사례. 부품 전달 우선순위·순서 및 차량 배치·충전 등이 실제 운영에 영향을 주는 사례다. 기말 재고 보정식이나 비용률은 공개되지 않았다. https://www.press.bmwgroup.com/global/article/detail/T0445860EN/intelligently-connected-factory:-bmw-group-plant-regensburg-drives-digitalisation-and-automation-of-logistics-with-cloud-based-traffic-control-system?language=en
- Mike Rouman(2021-11-18, Siemens Tecnomatix blog, Realize LIVE 2021 고객 발표 요약), Ashok Leyland의 MPS Optimizer. 여러 공장·제품·부품·용량을 고려하는 12주 계획 사례이며 8.6일의 트럭 배차 최적화와 평가 목적이 다르다. https://blogs.sw.siemens.com/tecnomatix/better-planning-and-logistics-optimization-with-plant-simulation/
- Toyota Motor Corporation(2012, 기업사 75 Years of Toyota), production parts logistics. 생산용 자재의 당겨오기와 필요한 시각/수량의 동기화 관행을 기록한다. https://www.toyota-global.com/company/history_of_toyota/75years/data/automotive_business/production/logistics/production_parts/index.html
- AIAG MMOG/LE 소개 페이지의 도입 성과 주장으로 재고 최대 60%, premium freight 최대 85%, 불용 자재 최대 80% 감소가 제시된다. 최대치의 사례·표본 및 비교 기준이 충분히 공개된 독립 연구는 not found. 기말 장부 변경의 효과 추정치로 쓰지 않는다. https://www-clyde.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline

### 6.2 이번 질문에서 필요한 실제 수치 중 확보하지 못한 것

| 찾으려 한 측정치 | 결과 |
|---|---|
| Leipzig/Regensburg/Škoda/Mikawa/Asan/Spartanburg 실제 작지당 지각비 및 라인 정지 분당 비용, 중복손실 산정 기준 | not found |
| 품번·공장·계절·요일별 안전재고와 정상 기말 재고, 실제 계약 min/max 범위 | not found |
| 운송 중 자재의 시간별 실제 하역/입고 리드타임 분포 및 잔여 도크 비용 | not found |
| WIP의 미완료 배치별 잔여 시간·완료 원가 및 불용/매각 회수율 | not found |
| 자동차 공급망에 보편 적용되는 기말 cost multiplier 및 warmup/cooldown 권장 일수 | not found |
| 각 대상 공장의 장부 마감 직전 및 직후 이어지는 실제 주문별 데이터와 배차 정책 비교 결과 | not found |

벤더의 default와 설명 예제, 공급 계약의 특정 날짜, 실제 공장 운영 규모, 사용자 프로젝트의 실험 결과를 분리한다. 서로 다른 자료의 비용 숫자를 결합하여 추정하지 않는다.

## 7. (d) 공개 구현·데이터·접근 조건

| 자료 | 획득 및 접근 조건 | 활용과 한계 |
|---|---|---|
| frePPLe Community Edition | 공개 소스, MIT(저작권·허가문 유지); 상용 Enterprise 기능 별도. https://github.com/frePPLe/frepple ; https://github.com/frePPLe/frepple/blob/master/COPYING | 재고·backlog·MO/PO/DO의 구분과 계획일 이월의 상호 검증. DES 트럭 배차의 정답지는 아니다. |
| frePPLe manufacturing_demo | 공개 매뉴얼에 포장된 제조 데모 및 load 명령 제공. https://frepple.com/docs/current/examples/manufacturing_demo.html ; https://github.com/frePPLe/frepple/blob/master/doc/command-reference.rst | 테이블/의자 생산, 다단계 BOM, 공장→창고→2개 점포. 소프트웨어 제공 예제이며 실제 OEM 자료 아님. 개별 데이터 재배포 조건은 해당 fixture의 저작권 확인. |
| ERPNext | 공개 ERP 소스 GPL-3.0; 문서 공개. https://github.com/frappe/erpnext ; https://github.com/frappe/erpnext/blob/develop/license.txt ; https://docs.frappe.io/erpnext/work-order | WIP 투입·소비·완료를 독립 사건으로 두는 데이터 설계 참고. 직접 코드 통합은 라이선스 준수 필요. |
| Odette LK03 | 공개 PDF 열람; 저작권 보호, 원문 자유 재배포 허가 아님. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf | Appendix A의 설명용 납품 정확도 예제를 내부 단위 시험에 참조. 재현 코호트는 자체 생성하며 원문 복제 배포하지 않음. |
| VDA 4984 v3.0 | 공개 소개 및 ZIP 링크. https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 | 메시지 경계/일정 데이터 교환의 참고. ZIP 세부 라이선스와 실제 OEM 거래 로그 미확인. |
| Odette XML 지침 OM45/OM46 | 편차 보고와 납품 정확도 보고 메시지, 무료 지침 접근 안내. https://www.odette.org/news/story/xml-message-to-exchange-kpis | KPI 출력 교환 모델 참고. 등록 또는 이용 조건 확인, 원문 전체 재배포는 허가 확인. |
| SAP/Oracle 제품 도움말 | 문서 공개 열람, 상용 소프트웨어 자체는 오픈소스 아님. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/fascp/past-due-supply-and-demand-considerations.html ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/343592b029c94595896e51477ca08505/8b905256edf5c44ee10000000a44147b.html?locale=en-us | 설정 동작·반례 참고. SAP optimizer 코드와 실제 계수 미공개. |
| OEM 실제 기말 인계 로그·판별 benchmark | not found | 공개 현장 사례 발표는 운영 규모와 적용 방식의 참고이며 원시 주문-트럭-재고-비용 연결 로그가 아님. |

재현 가능한 공개 APS 시험의 절차(이번 조사에서는 실행하지 않았다):

~~~bash
# 별도 테스트 인스턴스, 동일 release/tag로 고정
frepplectl loaddata manufacturing_demo
~~~

명령 근거: https://github.com/frePPLe/frepple/blob/master/doc/command-reference.rst . 실제 버전에 맞는 설치 및 라이선스 조건을 확인한다. 실행한 다음 동일 데이터에서 제약 계획을 생성하고 Inventory Report의 각 버킷 시작/종료, MO/PO/DO, backlog를 export하여 두 버킷을 이어 붙인 결과를 검산한다. 데이터가 없는 별도 테스트 인스턴스에서 실행하고 운영 데이터에 로드하지 않는다. 비교 목적은 재고와 미납의 이월·분류 검증이지 두 솔버의 최적해 일치가 아니다.

## 8. (e) TAKT 적용: 현장 인계 계약과 재현·반증 실험

### 8.1 도입 전 계측 계약

내부 브리프 기준 Leipzig H=24,780틱, 트럭 29대, 15짝 기존 빈 복귀 제거 실험은 잠정 결과다. 정시율 차이 +3.06%p, 총비용 차이 +3.27%이며 총비용 방향은 미확정이라고 적혀 있다. 내부 자료(00-PROJECT-BRIEF.md, 공개 URL: not found). 기존 일반 조사에서 원인 및 짝 비교를 다루었으므로 여기서는 독립된 인계/표준 검증을 추가한다. 본 보고서가 기존 실험을 실제로 다시 돌린 것은 아니다.

정지·지각·운송·재고·기타 실현 비용 외에 다음 인계표를 도입한다. 인계표의 구분은 SAP와 frePPLe의 계획 및 실제 상태 분리, Odette 미납 이월, ERPNext WIP 처리에서 영감을 얻었으며 필드명은 본 연구 제안이다. https://frepple.com/docs/current/user-interface/plan-analysis/inventory-report.html ; https://docs.frappe.io/erpnext/work-order ; https://www.odette.org/mmoghelp/en/9_mmog_glossary_v41_en.html ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/343592b029c94595896e51477ca08505/8b905256edf5c44ee10000000a44147b.html?locale=en-us

| 계정/기록 | 종료 인계 필드 및 단위 | 경계 검사 |
|---|---|---|
| 원주문 | id, release, original_due, agreed_due, revision, q, remaining, complete/partial/cancel, 변경 승인 | 동일 주문 ID, 분모, 승인된 변경과 취소 사유 보존 |
| 미납 | 누적 순부족/과납(개), 납기초과 미완료(건·개), 발생 지각비(비용단위) | H 전후 정산 누락/중복 없음 |
| 재고 | plant×item의 가용, 예약, 격리, 부족, 목표/상한(개) | 다음 교대에서 쓸 수 있는 시각과 일치 |
| WIP | 배치, BOM 투입/소비, 잔여 공정, 예상 완료, 완성품 입고(개·틱) | 완성 이전 WIP를 완제품으로 인정하지 않음 |
| 운송 | truck, origin, destination, load, ETA, dock state, 잔여 법규 시간 | 운송 중 자재를 출발지와 도착지에 이중 계상하지 않음 |
| 비용 | 실제 발생/가정된 관리 페널티/실제 후속/종료시 미결 의무를 별도 키로 | 비용단위와 화폐·기간당 단가 혼동 방지 |
| 실험 | board, seed, state/event hash, H, warmup, tail, boundary_event_rule, policy_version, cohort | 동일 초기 상태와 외생 입력, 종료 이벤트 우선순위 명시 |

### 8.2 현장 단위 테스트: 벤더 예제, 독립 반례

다음 숫자는 SAP 문서 예제 1건을 제외하고 우리용 합성 시험이다. 평가 단위와 지표를 독립 검산한다.

| Test | 입력 | 기대 결과 및 판정 |
|---|---|---|
| PRACT-01 누적 미납 | 수요 (10,10), 납품 (0,20), 초기 편차 0 | B=(10,0), LK03 단순식 정확 납품 0/2. 기존 작지 OTIF와 분리 |
| PRACT-02 기말 미납 | 수요 (10,10), 납품 (0,0) | H에서 B=20, 다음 계획으로 20 이월; 마지막 기간의 비용이 0이라는 이유로 우수 판정 금지 |
| PRACT-03 목표 위반 | SAP 설명 예제: 목표 6, 예상재고 (8,6,5,0), 단가 2 | 벌점 (0,0,2,12), 합계 14. 비용 데이터와 실제 화폐 요율 분리 |
| PRACT-04 마지막 safety days | H 다음 교대 수요 100, H 가용 40, 도착 예정 60이 교대 뒤 | 조기 가용 부족 60. 도착 예정만으로 제때 공급 판정 금지 |
| PRACT-05 WIP와 재고 | 시작 자재 10, 모두 WIP로 이동, 아직 완제품 0 | 자재 창고 0, WIP 10, 완성품 0. H가 배치 완료를 발생시키면 실패 |
| PRACT-06 종료 재개 | H까지 실행→스냅샷→동일 상태로 재개 | 연속 실행과 상태·이벤트·장부 동일(관측 기능 이외 차이 없음) |
| PRACT-07 예열 reset | 동일 스냅샷에서 누적 통계만 0으로 설정 | 물리 재고·운송 중·미납·차량 휴식 상태는 변하지 않으며 지각 이월분의 과거 비용은 중복 부과하지 않음 |
| PRACT-08 계획 조회 기간 | 유효 미납 작지가 계획 lookback 밖으로 이동 | 계획 화면에서는 필터 가능, 미납 원장에서는 유지; 계약상 취소 전 삭제 금지 |
| PRACT-09 정당한 EOP | 명시적 생산종료·보전 조건·서비스부품 수요를 넣은 별도 판 | 실제 회수액/폐기비 및 미결 의무를 각각 계산. 정상운영 판에 자동 적용 금지 |
| PRACT-10 조기/지연 납품 | 계약 납품 측정점이 다른 동일 출발·도착 사건 | FCA/EXW형 출발 KPI와 DDP/DAP형 도착 KPI는 구별, 생산 작지 완료는 그대로 |

PRACT-01/02/10의 원칙: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf . PRACT-03/04: https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/83f01bf1eefc42e3a96d92662e242866.html ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/343592b029c94595896e51477ca08505/8b905256edf5c44ee10000000a44147b.html?locale=en-us . PRACT-05: https://docs.frappe.io/erpnext/work-order . PRACT-06/07: https://docs.flexsim.com/en/20.0/FlexSimUI/RunningSimulations/RunningSimulations.html . PRACT-08: https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/fascp/past-due-supply-and-demand-considerations.html . PRACT-09: https://www.bmwgroup.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf .

독립적인 최소 Python 3.9 테스트 예시(아직 TAKT나 frePPLe 환경에서 실행하지 않았다):

~~~python
def cumulative_variance(demand, delivery, opening=0):
    assert len(demand) == len(delivery)
    z = opening
    out = []
    for d, y in zip(demand, delivery):
        assert d >= 0 and y >= 0
        # This fixture assumes the actual deliveries belong to this time bucket.
        accurate = None if d == y == 0 else (d == y and z == 0)
        z += d - y
        out.append((max(z, 0), max(-z, 0), accurate))
    return out, z

assert cumulative_variance([10, 10], [10, 10])[0] == [
    (0, 0, True), (0, 0, True)]
assert cumulative_variance([10, 10], [0, 20])[0] == [
    (10, 0, False), (0, 0, False)]
a, carry = cumulative_variance([10], [0])
b, after = cumulative_variance([10], [20], opening=carry)
assert a + b == cumulative_variance([10, 10], [0, 20])[0]
assert after == 0
assert cumulative_variance([0], [0], opening=10) == ([(10, 0, None)], 10)

def stock_violation(targets, projected, rates):
    assert len(targets) == len(projected) == len(rates)
    return sum(max(t - i, 0) * r
               for t, i, r in zip(targets, projected, rates))

assert stock_violation([6]*4, [8,6,5,0], [2]*4) == 14

def coverage_gap(usable, demand_by_check, arrivals, checkpoint):
    # arrivals: (available_time, quantity), not truck departure.
    received = sum(q for t, q in arrivals if t <= checkpoint)
    return max(demand_by_check - usable - received, 0)

assert coverage_gap(40, 100, [(2, 60)], 1) == 60
assert coverage_gap(40, 100, [(2, 60)], 2) == 0
~~~

위 코드는 단일 품목/측정점, 허용오차 없음, 정정·취소 없음이라는 단순화된 시험이다. 여러 공급원의 납품 할당, 부분 수량, BOM, 품질, 실제 시간 측정은 실제 엔진의 통합 시험에서 추가한다.

### 8.3 기준, 후보, 독립 보류판

기존 일반 보고서의 시드 분리와 공통 후속 정책 실험을 유지하고 중복 측정 대신 다음 현장 조건을 추가한다. 구체적인 실험 계약은 연구자 제안이며 승인 전이다. VDI 3633의 비용 모델 및 검증 지침에 따라 검증 목표와 데이터를 버전 관리한다. https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-7-simulation-von-logistik-materialfluss-und-produktionssystemen-kostensimulation ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation

- 기준: EU-LEIPZIG, 현재 강제 빈 복귀 및 기존 dispatch, 29대, 24,780틱. 현재 법규, 교대, 발주 입력, 비용률 고정.
- 후보: 빈 복귀 제거(머무름). 동일 경로 로그에서 기존 장부와 발생주의 장부를 비교하는 단계에서는 정책 동작을 변경하지 않는다.
- B1: 발생주의 장부 + 현장 인계표. 경제 비용에 임의 기말 벌점 없음.
- B2: B1 + SAP식 기말 하한/상한을 참고한 부족/과잉 보조 지표. H 이후 알려진 확정 요구와 보충 리드타임 사용. 계수는 개발 시드에서 보정하기 전에는 경제 비용으로 합하지 않음.
- B3: B1 + 공통 실제 후속 실행. 정상 공급 수요가 계속되는 방식과 고정 코호트 drain을 분리하고 후속 시작 상태의 효과를 확인한다. 각 정책 지속 실행도 별도 확인.
- 개발용은 기존 일반 조사와 같은 Leipzig 개발 시드 분할을 사용한다. 해당 일반 보고서의 개발 10001–10030/보류 20001–20030/Škoda 30001–30030은 사전 제안 숫자이며, 실사용 이력이 겹치지 않는지 확인한다. 이번 시각에서는 추가로 Mikawa를 공장 외 보류판으로 사전 선택하고 그 판의 새로운 미사용 시드를 별도 등록한다. 30짝은 시작값일 뿐 충분한 검정력이라는 근거는 없다. 다른 보고서 결과를 이미 보고 있다면 보류로 세지 않는다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q113/webgpt.md

새로운 현장 스트레스 케이스를 외생 입력으로 사전 고정한다. (i) H 직후 큰 확정 소요와 긴 보충 리드타임, (ii) H 직전 도크 대기 및 검사 미완료, (iii) 제품 사양 변경으로 실제 고객이 승인한 일부 주문 취소, (iv) 교대/주말의 보충 불가. 각각 정상운영과 실제 EOP/변경을 구별한다. 출발·도착 측정점의 차이도 별도 케이스에서 검증한다. 숫자 및 스트레스 강도는 외부에서 확인하지 못했으므로 프로젝트의 기존 수요·달력·리드타임 분포와 독립 측정에서 선택한다. 합성 스트레스는 실측이라고 표시하지 않는다.

공통 외생 입력은 같은 seed만이 아니라 각 주문 원장, 사건 stream 및 초기 상태의 hash로 확인한다. H 직전과 직후로 평가 경계를 이동해 정책 순위의 절단 민감도를 확인한다. 후속 기간은 기존 일반 조사 K 격자를 재사용하되 실제 마지막 경합 및 다음 교대를 커버하는지를 따로 기록한다. 종료 시 여전히 미결이면 미결이라고 표시한다.

### 8.4 무엇이 실패인가

다음은 표준의 인증 문턱이 아니라 이번 연구의 명시적 반증 조건이다.

| 반증 조건 | 실패 시 조치 |
|---|---|
| 같은 주문을 의도적으로 H+1에 넘겨서 실질적 비용 절감 없이도 유리한 것으로 판정된다. | A_late와 후속 평가의 경계·상태 정산을 반려한다. |
| 기준과 후보에 동일 외생 주문을 주었는데 정책 변경으로 due 코호트나 원래 수량이 바뀐다. | 먼저 주문 의무 로그의 무결성부터 복구한다. 승인된 실제 변경만 별도 처리한다. |
| 마지막에 재고를 빼는 정책이 다음 교대의 정지·운송 및 지각 비용까지 포함하면 더 나쁜데 B2가 더 좋다고 판정한다. | 기말 coverage 또는 단가 근사 실패; B3 후속 실행 우선으로 복귀한다. |
| 재고·WIP·운송 중 자재의 물리 균형이 깨지거나 H에서 완성품이 생성된다. | 기말 가치 평가 이전에 모델 자체 반려. |
| 모든 잔여 의무가 해결되지 않았는데 추가 실행의 마지막 값만 정답이라고 표기한다. | 평가 보류·K 연장·남은 의무 및 보수적 범위 보고. |
| 보류판에서 동일 부품/다른 보충시간, 확정 수요 이동 또는 차종 전환에 대한 근사가 사전 경제 마진을 넘게 틀린다. | 일반화 실패, 보정 범위와 적용 조건을 재설정. |
| 실제 비용과 관리 페널티, 후속 실제 비용을 중복 더하거나 회계 reset이 기존 물리 실행을 바꾼다. | 비용 계정 및 계측 버그 수정 전 정책 승인 불가. |

비용 우열은 각 짝 j의 차이 Delta_j=J_candidate,j−J_baseline,j를 사용하며, 음수가 후보에 유리하다. 기존 일반 조사에서 지정한 신뢰구간과 사전 승인 계약(비용 마진, OTIF, 법규·교착)을 그대로 사용한다. 현재 승인 마진 숫자는 not found. 재고 목표만 좋아지고 서비스가 악화된 결과는 자동으로 채택하지 않는다. 반대로 실제로 더 경제적이고 의무도 충족하는 유예까지 기계적으로 금지하지 않는다.

## 9. 실무와 학술 방법 간의 간극, 도입 순서

| 학술적인 단순화 | 확인된 산업 구현의 추가 복잡성 | 우리 적용 |
|---|---|---|
| 하나의 가중 지각 목적함수 | 납기·수량 정확도, 누적 과부족, 계약·측정점·변경 이력 | 현행 지각식의 정확한 보정 뒤 서비스 지표를 병행. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| 단일 기말 가치 | time fence 및 안전/상한 재고 설정, 마지막 기간 절단, lost sales/backorder 옵션 | H를 계획 끝과 분리하고 설정에 따른 기말 소진을 시험. https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/343592b029c94595896e51477ca08505/8b905256edf5c44ee10000000a44147b.html?locale=en-us ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/master-plans |
| WIP/재고의 단일 수량 또는 가치 | 제조 주문 상태, 실제 원가, 공정 입고, 운송 중 공급, 예약 및 물리 위치 | 상태 원장과 비용 원장을 분리, 이중계상 검사. https://docs.frappe.io/erpnext/work-order ; https://frepple.com/docs/current/user-interface/plan-analysis/inventory-report.html |
| 단순 salvage 수치 | EOP/사양 변경/대체 사용 및 계약 보전 조건 | 계속운영의 재고에 처분 수익을 부여하지 않음. https://www.bmwgroup.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf |
| 이론적으로 충분한 종료 가치 | 상용 DES에서는 stop time, warmup, 통계와 실행 상태에 대한 실험 설정, 사용자 지표의 정의 | 장부와 모델의 목적 적합성 및 재현성 검증. https://docs.flexsim.com/en/20.0/FlexSimUI/RunningSimulations/RunningSimulations.html ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation |

우선순위는 (1) 실제 발생비 누락 정정 및 원주문 불변 이월, (2) EDI/ERP식 인계 상태 및 서비스 KPI 계측, (3) 정상 운영 후속 평가와 실제 폐쇄 평가 분리, (4) 독립 시드·판의 반증시험, (5) 필요시 검증된 근사 종료 페널티 채택이다. 이 순서는 연구자의 제안이지 OEM이나 VDI가 특정 구현 순서를 승인한 것이 아니다.

조사 한계 및 미결 결정: SAP의 일부 벤더 페이지와 frePPLe 세부 문서는 직접 열기 시 JS 셸 또는 cache miss였으며 검색 색인의 공식 페이지 본문을 사용했다. Ford PDF 화면 캡처와 Odette 일부 페이지 캡처는 실패했지만 관련 본문 추출 및 Odette 핵심 규칙 화면을 확인했다. VDI는 공개 메타데이터·초록, ISO는 공개 카탈로그 범위로 제한했다. 상용 제품 기능 전체와 실제 설치 설정, 대상 OEM의 원시 로그, 비용률 및 계약별 세부 내용은 접근하지 못했다. 표준 준수를 인증한 것이 아니며, 실제 구현·성능·검증 결과는 not found. 기존 일반 조사 이외의 신규 근거를 중심으로 했고 IAS 2 및 그 보고서 자체는 문맥 연결을 위해 제한적으로 재인용했다.

## 10. 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL

| 우리 사례의 변경 권고 | 직접 근거 |
|---|---|
| Q113-P1. 작지 미납을 관측 종료에서 없애지 말고 누적 원장에 이월한다. 늦은 만회가 원래 정시 실패를 소급 취소하지 않게 한다. | Odette/AIAG LK03 2020 §2.1, https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://www.odette.org/mmoghelp/en/9_mmog_glossary_v41_en.html |
| Q113-P2. 늦음·미납·안전재고 부족·과잉의 계정 및 화폐/관리 페널티를 명시적으로 분리한다. | SAP Cost Rules, https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/574e94588a4c4a3baf55ee32473c3def.html?MDT_Attr_Appl_Models-BMforMDT=PDS+Additional+Output |
| Q113-P3. 기말 재고 고갈을 막기 위해 H 뒤 확정수요와 가용화 시각을 사용하며 days-of-supply 절단 효과를 시험한다. | SAP Stock and Buffer Stock Key Figures, https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/343592b029c94595896e51477ca08505/8b905256edf5c44ee10000000a44147b.html?locale=en-us |
| Q113-P4. 확정 주문·예측·계획 변경 제한 및 평가 기간을 나누고 오래된 의무를 원장에서 유지한다. | VDA 4984, https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 ; Microsoft, https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/master-plans ; Oracle, https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/fascp/past-due-supply-and-demand-considerations.html |
| Q113-P5. 가용재고/WIP/운송 중을 분리하고 실제 EOP 때만 계약 기반 처분가치를 적용한다. | ERPNext, https://docs.frappe.io/erpnext/work-order ; frePPLe, https://frepple.com/docs/current/user-interface/plan-analysis/inventory-report.html ; BMW IPC 2022, https://www.bmwgroup.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf |
| Q113-P6. 워밍업 통계 reset과 상태 보존·후속 실행을 분리하고 데이터/비용/결과를 반증한다. | FlexSim, https://docs.flexsim.com/en/20.0/FlexSimUI/RunningSimulations/RunningSimulations.html ; VDI 3633 Blatt 13 초안, https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation |
| Q113-P7. 공개 APS/ERP로 인계 항등식·재공 구분을 독립 검증하며 OEM 기밀 요율을 벤더 예제에서 추정하지 않는다. | frePPLe MIT, https://github.com/frePPLe/frepple/blob/master/COPYING ; 제조 데모, https://frepple.com/docs/current/examples/manufacturing_demo.html ; ERPNext GPL-3.0, https://github.com/frappe/erpnext/blob/develop/license.txt |

