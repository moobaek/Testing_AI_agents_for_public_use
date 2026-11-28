---
id: Q03-webgpt-practice
question_id: Q03
domain: logistics
source: webgpt-practice
title: 섞이는 재고에서 흐름 잇기 — 어느 입고가 어느 완성으로 갔는지 배분하는 방법
origin: 계측(v1306) T1 — 공장 재고가 품목별 숫자 하나라 로트를 ID 로 못 잇고, 실제 증감 순서에 따른 수량 배분으로 잇기로 함
---
# Q03 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 혼합 재고의 입고별 하류 귀속: 자동차 현장 실무·표준·ERP/MES/APS 벤더 관점

조사 기준일: 2026-11-29 (한국 시간). 기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q03/webgpt.md 를 GitHub에서 읽었다. 그 보고서의 물리적 로트 불식별성, FIFO/LIFO/비례 배분, OCEL, Shapley와 반사실의 일반 이론은 재조사 대상으로 삼지 않고, 이를 실제 공급업체 요구사항과 상용 시스템이 어떻게 구현하거나 제한하는지 검증했다. 특히 SAP Documentary Batch, 실제 goods movement 기반 where-used, Oracle WMS의 혼합·분할, Catena-X의 as-built 계보, ISCC의 장부 배분, 벤더의 what-if 기능을 추가 근거로 사용했다. Deep Research 도구는 사용하지 않았다.

## 1. 결론 및 판정 범위

**가장 가까운 현업 설계는 SAP의 Documentary Batch(문서용 배치)와 실제 입출고 전표를 분리하는 방식이다.** SAP ERP 6.0 EHP8의 설명에서는 자동차·소비재 산업을 적용 대상으로 들고, 재고를 배치별로 유지하지 않으면서 추적에 필요한 배치 정보를 별도로 기록할 수 있도록 한다. 그러나 구별 가능한 실물 배치의 라벨 등은 여전히 전제다. 또한 수량을 문서용 배치에 자동 분배하지 않으며, 설정에 따라 분배 수량을 검증한다. 따라서 TAKT에서 입고 ID를 가상 층으로 만들어 사후 FIFO로 연결하는 것은 이 기능을 그대로 재현하는 것이 아니라 **그 설계 패턴을 차용한 장부 모형**이다. 출처: SAP SE, SAP ERP 6.0 EHP8, *Documentary Batches (LO-BM)*, *Enter Documentary Batches* (웹 문서, 발행연도 미표기), https://help.sap.com/docs/SAP_ERP/3db8848948314edeabbea684714e1055/24ffb753128eb44ce10000000a174cb4.html ; https://help.sap.com/docs/SAP_ERP/3db8848948314edeabbea684714e1055/30ffb753128eb44ce10000000a174cb4.html

우리 제품에는 다음 구분이 필요하다.

| 층 | 사용 목적 | 이 층이 보장하는 것 | 보장하지 않는 것 |
|---|---|---|---|
| 계획 페깅 (planned pegging) | 앞으로 어떤 공급이 어떤 수요를 충족할지 조회 | 특정 계획 버전에서의 예약·배정 | 실제 소비, 공급 제거 효과 |
| 실행 사실 (posted/observed movement) | 입고·소비·생산·이송·작지 종료 재생 | 기록된 실제 수량 및 사건 | 기록되지 않은 물리적 출처 |
| 수량 배분 (allocated provenance) | 입고별 하류 배치·작지 수량과 지각 상태 조회 | 선언한 규칙에 맞는 보존 가능한 귀속 | 실물 로트, 실제 원인, 비용 절감액 |
| 잠재 영향 집합 (possible genealogy) | 여러 배분에서 가능한 영향 범위 확인 | 정의한 불확실성·흐름 제약 아래의 후보 | 모든 후보가 실제 소비됐다는 사실 |
| 반사실 가치 (counterfactual value) | 배차·입고 개입의 가치 판정 | 지정 개입과 모델 조건에서의 차이 | 현장 실측 효과 또는 규칙 독립적인 물리적 계보 |

위 표는 본 조사에서 제안하는 TAKT의 데이터 계약이다. 산업 선례는 SAP S/4HANA PP/DS 계획 페깅과 물류 전표의 구분, Oracle WMS lot genealogy, Catena-X CX-0127의 식별된 실물 관계, Oracle 공급 계획 비교 기능이다. 출처: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/02e4ab50135e0c0be10000000a423f68.html ; https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/64feb753128eb44ce10000000a174cb4.html?profile=20037263 ; https://docs.oracle.com/cd/E26401_01/doc.122/e48828/T210618T210698.htm ; https://catenax-ev.github.io/docs/standards/CX-0127-IndustryCorePartInstance ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/fausp/how-you-compare-supply-plans-and-orders.html

판정 표시: [표준] 공개 표준·규격에서 확인한 범위, [벤더] 기능 문서에 명시된 동작(설치·설정·버전 의존), [고객 요구] 특정 공급망의 계약적 요구, [사례] 협회·벤더가 발표한 결과(독립 검증과 구별), [제안/도출] 프로젝트에 적용할 설계 또는 수학적 도출, [not found] 조사 범위 내 직접 근거를 찾지 못함. 표준의 제목·초록만 열람한 경우 세부 조항까지 확인한 것으로 간주하지 않는다. 본 보고서는 인증 적합성 판정이 아니다.

프로젝트 조건: 공장·품목마다 단일 재고값, 30초/틱, 약 8.6일, Leipzig 예시 24,780틱, 모든 BOM 투입품이 갖춰져야 배치 시작 가능, 비용은 정지·지각·차량·재고 등으로 구성. 작지 종료 시에만 지각 비용을 계상하며 비교 실험은 동일 시드의 짝 비교. 프로젝트 내부 자료 00-PROJECT-BRIEF.md(2026-11-28) 및 질문에 제공된 정의에 따르며 공개 산업 수치가 아니다. 실제 BMW·Škoda·Toyota·Hyundai 시스템의 데이터 및 설정과 동일하다는 가정은 하지 않는다.

## 2. 자동차 업계: 로트와 출고 순서가 왜 필요한가

### 2.1 IATF, AIAG, Odette의 요구 목적

| 문헌·발행 주체/연도·판 | 공개 확인 범위 | TAKT에 적용할 것 | 출처 |
|---|---|---|---|
| IATF 16949:2016, 자동차 품질경영시스템, 8.5.2 및 8.5.2.1 | 고객 요구사항은 OEM마다 별도 게시되며 IATF 공식 목록에 BMW 2021년 4월판, VW 2022년 3월판이 있다. 최신 IATF 규범 전문은 공식 공개 경로에서 not found. | 품질·안전 추적과 물류 KPI용 장부를 혼동하지 않음. OEM별 요구와 추적 범위를 설정으로 분리 | https://www.iatfglobaloversight.org/oem-requirements/customer-specific-requirements/ |
| AIAG CQI-28, AIAG Traceability Guideline, 1판, 2021년 12월 | AIAG 공개 소개에서 자체평가 양식과 추적성 모의훈련(Traceability Fire Drill), 사례 수록 확인. 유료 본문의 정확한 점검 문항·시간 한계는 not found. | 특정 입고에서 하류를 찾는 정방향 시험과 불량·지각 작지에서 상류를 찾는 역방향 시험을 별도 수행 | https://www.aiag.org/training-and-resources/manuals/details/CQI-28 ; https://www.aiag.org/training-and-resources/manuals |
| Odette LG04, Traceability of Vehicle Components, v1.0, 2006-03 | 자동차 다단계 부품 추적을 위한 표준화된 업무 절차 | delivery line과 part/batch 식별자를 서로 다른 객체로 설계 | https://www.odette.org/process/track-and-trace |
| Odette LG05, Unique Parts Identification, v3.0, 2021-07 | 개별 부품 식별 코드 및 부품 이력 접근; 안전 관련 부품 적용 | 물리 ID가 있어야 할 부품은 실제 모델 확장 필요 | https://www.odette.org/resources/track-and-trace |
| Odette OA02, Automotive Supply Chain API for Transport Track & Trace, v1.0, 2021-09; OM41 IFTSTA, v2.2, 2026-02 | 운송 상황의 REST API·EDI 메시지 | 도착·하역·가용화·소비 시점을 하나로 합치지 않음 | https://www.odette.org/process/track-and-trace |
| ISO/IEC 19987:2024, EPCIS 제3판 | GS1 EPCIS v2.0에 따른 가시성 이벤트 교환 | 실행 사실과 사후 산출 관계 구분 | https://committee.iso.org/standard/85557.html |

[해석] 품질 추적은 문제 발생 시 의심품의 범위를 특정하고 격리·리콜·조사를 수행하는 데 쓰인다. 모든 의심 대상에게 원인 또는 경제적 책임을 나누는 절차가 아니다. AIAG CQI-28의 자체평가/모의훈련과 Catena-X의 품질 알림 규격이 그러한 실무 목적을 뒷받침한다. 출처: https://www.aiag.org/training-and-resources/manuals/details/CQI-28 ; https://catenax-ev.github.io/docs/standards/CX-0125-TraceabilityUseCase

### 2.2 실제 공급업체 품질 매뉴얼: FIFO를 요구할 때 뜻하는 것

두 공개 공급업체 매뉴얼에서 중요한 구별을 찾았다.

| 고객/자료 | 실제 요구 또는 지표 | 적용 범위 및 한계 |
|---|---|---|
| Flex-N-Gate, Global Supplier Quality Requirements Manual, 문서 CPUM.00001, v19, §1.7 (발행일 표지 확인 not found) | 제조 일자와 교대조 단위 추적, FIFO 의무, 추적 정보 회신 24시간, 추적 대상 로트의 생산 시간 범위를 8시간 또는 최대 하루로 제한하도록 지향. 긴 생산 구간인 원자재는 추가 추적 조치. | 특정 고객의 공급업체 요구. 모든 OEM에 동일하게 적용되지 않음. https://flex-n-gate.com/wp-content/uploads/2025/01/CPUM.00001-Global-Supplier-Quality-Requirements-Manual-v19.pdf |
| Modules & Polymer Products (MPP), Global Supplier Manual, rev.28, 2025-08-01, §9.7, p.34 | 포장 단위에 배치번호·날짜 코드 부여, 생산 순서대로 납품하도록 재고·보관 FIFO 준수, 공급업체·교대조·생산라인·검사기록·구매부품 및 출하번호의 연결 | FIFO는 실물 운영과 추적 절차의 요구. 라벨 없이 재고를 소급 배분해 실제 출처라고 인정한다는 문구는 not found. https://www.smp-automotive.com/download_file/view/51454/3989 |

[고객 요구] 이 두 예는 FIFO가 단순한 연구상의 가정만은 아니라는 강한 근거다. 다만 지침에서 의미하는 FIFO는 **운영자가 실제 재고·생산 로트를 정해진 순서대로 출고하는 절차**다. TAKT의 수량이 동일한 다른 실물 출고를 소급해서 FIFO였다고 증명하는 근거가 아니다.

[제안/도출] 30초/틱으로 환산하면 8시간=960틱, 24시간=2,880틱이다. 그러나 앞의 24시간은 품질 추적 정보 회신의 실시간 SLA이지 게임의 배송 납기 또는 재시뮬레이션 시간 제한이 아니다. 추적 모의훈련을 설계할 때만 별개 요구로 참고한다. 공급업체 문서의 PDF 본문은 검색 및 텍스트 추출로 읽었으나 이미지 페이지 열기는 cache miss로 실패했다. 따라서 이미지와 레이아웃의 독립 대조는 하지 못했다. 실제 각 판의 FIFO 준수율, 공장별 로트 시간 창, 보존 기간, 실제 추적 소요시간은 not found.

## 3. APS/MRP: 계획 페깅과 실행 장부를 별개로 둔다

### 3.1 SAP APO 및 S/4HANA PP/DS의 실무 동작

[벤더] SAP S/4HANA PP/DS, 2025 FPS01(2026-02) 문서는 동적 페깅이 계획이 바뀌면 기존 링크를 삭제·재생성하는 반면, 사용자가 수동으로 고정한 관계는 유지한다고 설명한다. 계획 실행에 의해 자동 생성된 고정 관계는 이후 계획 실행에서 변경될 수 있다는 예외가 중요하다. 따라서 'fixed'를 영구 불변 실제 원장이라는 뜻으로 사용해서는 안 된다. 출처: SAP SE, *Pegging*, https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/02e4ab50135e0c0be10000000a423f68.html

SAP APO의 고정 페깅은 약속된 납기와 여러 BOM 층의 계획을 안정화하는 데 쓰인다. 실제 재고 예약·출고와 동일한 것인지는 별도 실행 연계가 필요하다. 출처: SAP SE, *Fixed Pegging*, https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/d8a0d82aa9c041028502c8c175143205/a262af505f369e04e10000000a441470.html

[벤더] SAP 2025 FPS02(2026-10)의 Pegging Strategy는 수요 및 공급을 배정하는 시간 순서 자체를 전략으로 둔다. 또한 2025 FPS01의 FIFO Procedure는 MRP 순소요 계산에 관한 것으로, 날짜가 미래인 확정 입고도 요구에 배정될 수 있다. 물리적으로 소비할 수 없었던 미래 입고가 계획상의 늦은 공급으로 연결되는 것은 정당한 계획 분석이다. 그러나 실제 과거 소비의 출처로 미래 입고를 연결하는 것은 TAKT에서 허용할 수 없다. 출처: https://help.sap.com/docs/PRODUCT_ID/f899ce30af9044299d573ea30b533f1c/892ac95360267614e10000000a174cb4.html?locale=en-US&state=PRODUCTION&version=latest ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/302fc95360267614e10000000a174cb4.html

[벤더] SAP의 고정 페깅 생성 휴리스틱 SAP_PP_019 문서는 정확히 같은 수량끼리 연결하는 것을 보장하지 않는다고 설명한다. 문서의 예시: 같은 날짜인 수요 100개씩 두 건, 공급 100개와 70개가 있을 때, 수요 100개가 반드시 공급 100개와 일대일로 연결되는 것이 아니라 분할 연결될 수 있다. 총 수요 200개, 총 공급 170개이므로 부족 30개라는 사실은 링크 선택과 무관하다. 휴리스틱 및 BAdI로 전략을 바꿀 수도 있다. 출처: SAP SE, *SAP_PP_019 Creation of Fixed Pegging Relationships*, 2025 FPS01, https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/402ac95360267614e10000000a174cb4.html

[벤더] SAP Missing Parts Information System 2026은 PP/DS 페깅을 분석 기반으로 사용한다. 따라서 다단계 수요를 거슬러 올라가 부족을 찾는 화면을 만드는 것은 산업적으로 익숙한 기능이다. 하지만 공급 한 건의 실제 경제적 기여액을 그 링크만으로 식별하는 기능이라고 문서가 주장하지 않는다. 출처: https://help.sap.com/docs/SCMCSFIS/7b2d9831ee1143c898bd70cf3cb15ed6/2d2e37a8730d101482c996ba0f331646.html

[제안] 계획 버전 v의 공급→수요 수량을 P(v,d,o)라고 하고, 실행 장부에서 계산한 입고→소비 수량을 A(m,d,c)라고 하자. m은 배분 방법, d는 공급/입고 ID, o는 수요 ID, c는 실제 소비 이벤트 ID다. P와 A는 서로 다른 테이블·관계 이름으로 둔다. 계획 수립 시각, 계획 버전, 공급 예정/확정 구분, 수요 예정일, 배정 수량, 고정 방식(수동/자동), 전략 ID를 P에 둔다. A는 원시 실행 로그의 해시와 배분 버전을 참조한다. 계획이 없어도 A는 계산할 수 있어야 한다.

실무 화면의 예도 명확하다. SAP DS planning board는 동적·고정 관계를 서로 다른 색의 연결선으로 표현한다. TAKT는 동일하게 보일 필요는 없으나 계획/실행/배분/반사실을 링크 속성과 범례로 구분해야 한다. 출처: SAP SE, *Displaying Pegging Relationships Between Orders*, 2025 FPS02, https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/f44dc95360267614e10000000a174cb4.html

### 3.2 다른 벤더: FIFO 예약, LIFO 예약, 원가 마감의 차이

Microsoft Dynamics 365 Supply Chain Management의 예약 정책은 입고 날짜에 따른 FIFO 예약을 제공한다. 또한 출하일 역산 옵션에서는 특정 조건의 발주 재고에 LIFO 예약을 적용한다. 실제 예약을 할 수 있는 시점도 스케줄/생산 시작 등으로 설정할 수 있다. 이는 FIFO/LIFO가 제품 기능이라는 증거이지 무기명 실물의 과거 소비가 그런 방식으로 일어났음을 증명하는 것이 아니다. 출처: Microsoft, *Reserve inventory quantities* (웹 문서), https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/reserve-inventory-quantities

동 제품의 inventory close는 재고 출고 거래와 입고 거래를 평가 방법에 따라 정산하며, FIFO/LIFO/가중평균과 별도로 명시적 marking을 두어 특정 입·출고 거래의 원가를 연결할 수 있다. 여기서 출고 원가는 재고 평가의 값이지 납기 지각 비용의 인과 기여도는 아니다. 출처: Microsoft, *Inventory costing FAQ*, https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/inventory-costing-faq

| 실무 개념 | 데이터에서 확인할 대상 | TAKT에 권장하는 분리 |
|---|---|---|
| 예약/페깅 | 수요·공급·가용일·배정 수량 | planned_pegging |
| 물리/실행 소비 | 실제 거래 또는 수집된 실물 로트 | stock_event, observed_lot_id (있는 경우만) |
| 거래 원가 정산 | 원가를 이전한 입·출고 관계 | 재고 원가 장부와 별도 |
| 사후 배분 | 규칙으로 연결한 공급과 실행 소비 | quantity_allocation |
| 가치 판정 | 기준 대비 변경한 공급·계획의 영향 | counterfactual_experiment |

위 분리는 SAP 및 Microsoft 제품 기능을 바탕으로 한 TAKT 설계 제안이다. 우리 판에서 계획 페깅을 직접 구현할 필요가 있는지는 별도 결정 사항이다.

## 4. MES/ERP/WMS: 단일 재고값과 계보를 양립시키는 구체적인 방법

### 4.1 SAP Documentary Batch — 직접 적용할 만한 선례와 제한

[벤더] SAP ERP 6.0 EHP8은 문서용 배치로 보통 배치 관리에서 제공하는 모든 기능을 지원하지 않는다. 배치별 재고 가용성 검사 및 배치별 품질 검사 등이 불가능하고, 통상적인 배치 결정 기능도 제공하지 않는다. 실제로 배치가 식별 가능해야 하는 제약이 있다. SAP ERP 문서는 문서용 배치를 여러 개 한 거래 항목에 기록하는 방식 및 수량 검사 옵션을 제공하되, 수량 자동 분할을 제공하지 않는다. EWM 7.0.1 문서에서도 재고 미관리 문서용 배치를 입고 전 또는 창고 작업 확인 과정에서 기록하여 ERP로 추적하는 패턴을 확인했다. 출처: https://help.sap.com/docs/SAP_ERP/3db8848948314edeabbea684714e1055/24ffb753128eb44ce10000000a174cb4.html ; https://help.sap.com/docs/SAP_ERP/3db8848948314edeabbea684714e1055/30ffb753128eb44ce10000000a174cb4.html ; https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/dc8e3ce481cc493aad2145b99e6c53eb/95cbcb53ad377114e10000000a174cb4.html?version=7.0.1

SAP S/4HANA 2025 FPS01의 생산 확인에서는 문서용 배치 입력이 필요한 자재의 배치 번호를 확인 시점에 기록하며, 성공적으로 입출고 전기가 이뤄지면 임시 관계가 실제 사용기록으로 바뀐다. 따라서 계획 링크와 전표 링크를 구별할 수 있다. 출처: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/4eb099dbc8a6435c9b36a854a7e05522/36ffb753128eb44ce10000000a174cb4.html

[제안] TAKT에서는 stock(plant,item)의 실행 모델을 그대로 두되 가상 입고 층을 분석 데이터에만 유지한다. 생산 직전 어떤 실물 라벨을 스캔한 것과 같은 증거는 없으므로 source_kind=synthetic_delivery_layer, evidence_kind=inferred_allocation을 붙인다. 실물 추적이 목표로 추가되면 스캔/식별 데이터를 수집하는 별도 설계로 전환한다. SAP documentary batch 적합성이나 인증을 주장하지 않는다.

### 4.2 SAP Batch Where-Used의 명시된 한계

[벤더] SAP S/4HANA Cloud Public Edition의 Batch Where-Used List는 성공한 입출고 전기와 역전기 데이터로 배치 사용 기록을 만든다. 계획된 이동은 별도 임시 링크로 표시할 수 있다. 배치 관리가 전제이고, 한 생산오더에 산출 배치가 여러 개이면 해당 오더의 투입/산출 배치를 합산하여 개별 생산회차를 식별하지 못할 수 있다. 해당 Cloud 버전은 공장 간/저장위치 간 이송 전기를 이 목록의 범위에 포함하지 않는다고도 명시한다. 출처: SAP SE, *Batch Where-Used List*, Cloud 2608 표기 문서, https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/64feb753128eb44ce10000000a174cb4.html?profile=20037263

[제안] TAKT가 작지 ID만 기록해서는 SAP의 해당 집계 수준과 같은 모호성에 빠진다. batch_instance_id와 실제 입출고 라인, 생산 완료 ID를 별개로 둬야 한다. 공장간 배송이 핵심인 TAKT는 이송에서 출처를 끊어서는 안 된다. truck movement에 수량 이동을 직접 연결하며 실제 입고량, 미하역·손실·기말 운송 중 재고를 별도 기록한다. 계보 검색이 주문 단위로만 가능하다면 주문의 전체 후보군을 표시하고 특정 생산회차를 단정하지 않는다.

### 4.3 Oracle WMS 및 제조 모듈: 섞으면 새 계보가 필요하다

Oracle Warehouse Management Implementation Guide, E-Business Suite R12.2, *Lot and Serial Control*은 실제 작업별 처리 예를 제공한다. 공급자로부터 동일 로트의 종이 롤 다섯 개를 받으면 각각을 서브로트로 분할할 수 있다. 저장조·사일로에서 각 로트를 더 이상 구별할 수 없게 되면 putaway 과정에서 로트 병합을 할 수 있다. 생산 출고에서는 원자재 로트를 배치/작업오더에 연결하고, 생산 완료 후에는 교대조별로 산출품을 서브로트로 나누는 예를 든다. 이 기능의 genealogy는 split/merge/translate 거래를 따라간다. 출처: Oracle, https://docs.oracle.com/cd/E26401_01/doc.122/e48828/T210618T210698.htm

Oracle Fusion Cloud Manufacturing 25D의 genealogy도 로트 제어·일련번호 대상의 재고거래, 작업오더 작업 및 자재 거래를 수집·검색한다. 이는 품질 문제에서 영향을 받을 수 있는 관련 품목을 찾는 기능이다. 완벽하게 혼합된 재고에서 실제 각 로트의 산출별 비율을 알아내는 내장 표준 알고리즘은 확인하지 못했다. 출처: https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/overview-of-tracing-product-genealogy.html

Oracle 26D Product Genealogy Workspace의 제품 릴리스 문서는 소비된 수량, 로트, 남은 재고, 예약, 작업오더, 검사 및 설비 조건을 모아서 조사하는 기능을 설명한다. 문서의 기능 설명이지 정확한 인과 추론 성능 검증은 아니다. 특히 예약된 물량과 이미 소비한 물량을 화면에서 별도로 보이는 실무 패턴을 참고할 수 있다. 출처: https://docs.oracle.com/en/cloud/saas/readiness/scm/26d/mfg26d/26D-mfg-wn-f44543.htm

Microsoft Dynamics 365의 item tracing은 item number와 tracking dimension(배치/일련번호 등)을 요구한다. 또한 추적 결과는 조회 시점의 스냅샷이며 회사 범위를 넘는 경우 별도 조회가 필요하다는 한계가 있다. 수량의 매스밸런스 확인에는 거래 데이터를 내보내는 기능도 안내한다. 출처: Microsoft, https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/trace-items-raw-materials-inventory-production-sales

[제안] 이 사례들에서 얻는 원칙은 세 가지다. (i) 구분할 수 없는 실물 병합은 부모→병합 로트로 표현하고 새 로트의 여러 부모를 기록, (ii) 정확한 하류 분할 비율은 측정 또는 선언한 배분 규칙이 있을 때만 제시, (iii) 어디까지가 확인된 사용이고 어디부터 잠재적 관련인지 표시. 이 패턴으로 실제 관찰된 ID와 계산된 ID를 뒤섞지 않는다.

## 5. 데이터 표준: GS1 EPCIS와 ISA-95/IEC 62264, Catena-X

### 5.1 EPCIS: 사건, 기록 시각, 오류와 정정

[표준] ISO/IEC 19987:2024는 GS1 EPCIS v2.0의 국제표준 판이다. GS1 EPCIS 문서 §7.4.5(공개 파일 표지에는 Release 2.0, ratified June 2022)에서 TransformationEvent는 투입품과 산출품의 인스턴스 또는 클래스 단위 수량 목록을 제공하며 동일 transformationID의 여러 이벤트를 연계할 수 있다. 특정 투입품이 각 산출품에 기여했을 가능성을 나타내지만 개별 기여 수량을 강제하지 않는다. 출처: https://committee.iso.org/standard/85557.html ; https://ref.gs1.org/standards/epcis/2.0.1/ ; https://ref.gs1.org/epcis/TransformationEvent

[표준] 특히 §7.4.1.2, p.76의 오류 선언은 기존 사건을 덮어쓰지 않고 기존 주장에 대한 오류와 정정 연결을 나타낸다. GS1의 Linked Data 모델에서는 eventTime과 recordTime을 구별하며, source/destination·readPoint 등의 업무 맥락을 표현할 수 있다. 출처: https://ref.gs1.org/standards/epcis/2.0.1/ ; https://ref.gs1.org/epcis/ObjectEvent

[제안] 우리 tick은 발생 시각이며 별도로 ingest_time을 보존한다. 원장 행은 변경하지 않고 취소 및 보정 이벤트와 원본 참조를 추가한다. GS1의 오류 선언은 기존 ID 재사용에 대한 특별 규칙이 있으므로, TAKT의 일반 이벤트 ID는 고유하게 두고 correction_of로 참조하는 내부 방식을 GS1 자체와 동일하다고 주장하지 않는다. 미래에 외부 EPCIS로 내보낼 때만 해당 매핑을 정의한다.

### 5.2 ISA-95와 IEC 62264: lot/sublot의 구체적인 필드

[표준 범위 및 공개 companion specification] ISA-95 material 모델의 산업 구현 예로 OPC Foundation의 OPC-10030, *OPC UA Common Object Model: ISA-95*, §4.2.4 및 §8.4를 직접 확인했다. 자재의 정의, 자재 로트의 고유 식별, 서브로트(추적 해상도 세분), 로트와 서브로트의 구성 관계, Quantity, StorageLocation, Status 등의 표현이 있다. 물리/논리 assembly 관계와 영구/일시 관계를 구분하는 필드도 있다. 예로 한 로트의 드럼별 이력을 별도 서브로트로 추적한다. 이 문서는 ISA-95의 공개 OPC UA 표현이며 ISA-95 원문과 동치라고 단정하지 않는다. 출처: OPC Foundation, OPC-10030 §4.2.4, §8.4, https://reference.opcfoundation.org/specs/OPC-10030/4.2.4 ; https://reference.opcfoundation.org/specs/OPC-10030/8.4 ; https://reference.opcfoundation.org/specs/OPC-10030/full

ISO 위원회 카탈로그에서는 IEC 62264-2:2026 및 IEC 62264-4:2015를 확인했고, 62264-2:2015는 철회 표기다. 그러므로 기존 일반 조사에서 언급한 ANSI/ISA-95 판과 IEC 판을 그대로 일치시키지 않는다. 최신 IEC/ANSI 원문 전체의 로트 조항과 공장 재고를 사후 FIFO로 배분하도록 요구하는 문구는 not found. 출처: https://committee.iso.org/committee/54192/x/catalogue/

| 모델 | 프로젝트 대응 | 주의점 |
|---|---|---|
| MaterialDefinition | item_id, UOM, BOM 관련 버전 | 품목 정의이지 입고 건이 아님 |
| MaterialLot | 실제 lot_id가 있는 경우 해당 로트 | delivery_id를 물리 로트로 위장하지 않음 |
| MaterialSublot | 실물 식별 가능 단위 또는 명시적 논리 그룹 | 가상 층과 실물 서브로트를 구별 |
| Material Actual/Requirement | 배치 실제 투입량 / 계획 소요량 | 두 수량 차이 및 대체 투입 기록 |
| AssembledFromLot 등 | 로트/배치 변환 계보 | 관계의 종류와 증거가 필요 |

출처: https://reference.opcfoundation.org/specs/OPC-10030/full ; https://reference.opcfoundation.org/specs/OPC-10031-4/4 (기존 일반 조사에서 사용한 공개 companion specification의 요구/실적 모델).

### 5.3 Catena-X: 자동차의 as-built와 as-planned를 분리하는 모델

[산업 표준] Catena-X CX-0127 Industry Core: Part Instance 2.0.2는 SerialPart, Batch 및 실제 조립된 부품의 선행·후행 관계에 관한 디지털 트윈 모델을 제공한다. SingleLevelBomAsBuilt v3.0.0의 JSON 예에는 childItems의 Catena-X ID, quantity(value, unit), businessPartner 등이 있다. 표준 예시는 일련 부품 1 piece, 배치 자재 5 kilogram이라는 데이터 표현 예시를 제시한다. 실제 공장의 통계 수치는 아니다. 반대 방향 탐색은 SingleLevelUsageAsBuilt가 담당한다. 하류 부품 정보를 알지 못하면 고객만 제공하는 경우도 설명한다. 출처: Catena-X Automotive Network e.V., CX-0127 v2.0.2, §3.2/3.4/3.5, https://catenax-ev.github.io/docs/standards/CX-0127-IndustryCorePartInstance ; 기계 판독 모델 https://github.com/eclipse-tractusx/sldt-semantic-models/blob/main/io.catenax.single_level_bom_as_built/3.0.0/SingleLevelBomAsBuilt.ttl

CX-0125 Traceability Use Case v2.3.1은 위 Industry Core 모델을 활용하고, 기본적으로 거래 상대방의 전후 단계 데이터 접근을 전제로 한다. 품질 조사·품질 알림·차단 정보를 부품 인스턴스/로트와 연계한다. 출처: https://catenax-ev.github.io/docs/standards/CX-0125-TraceabilityUseCase

[제안] TAKT 거꾸로 그래프의 하류→상류 쿼리와 반대 방향 쿼리를 모두 만들고, 각 간선마다 input_item, quantity, unit, evidence_kind를 둔다. 실제 배치 변환 사실은 as_executed, 출처 배분은 as_allocated로 구별한다. Catena-X의 as-built 명칭은 실물 인스턴스에 적용되는 의미가 있으므로 계산된 링크를 아무 표시 없이 as-built라고 내보내지 않는다. 하류 정보의 누락은 missing/unknown으로 남긴다.

[사례] Catena-X가 공개한 BMW Group·Bosch·DENSO 품질관리 적용 사례에서는 필드 데이터를 공유해 문제 발견이 평균 4개월 빨라졌고, 카메라 관련 잠재 영향 차량의 범위를 140만 대에서 14대로 좁힌 사례 및 첫 부품 연동 5주, 기존 공급자 추가 부품 2주 사례를 보고했다. 협회가 공개한 특정 사례이며 조사 자료의 표본 및 독립적인 평가 방법은 not found. 이를 TAKT의 FIFO 효과, 지각비용 절감률이나 성능 목표로 일반화하지 않는다. 이 사례는 계보·품질·운영 증거를 결합해 의심 범위를 좁히는 목적을 보여 준다. 출처: Catena-X, *Driving quality together: how OEMs and suppliers transform quality management with Catena-X*, 게시일 not found, https://catena-x.net/success-stories/quality-management/

## 6. FIFO/LIFO/비례 배분 및 산업 매스밸런스: 동일한 숫자와 다른 의미

### 6.1 현장 규칙 선택과 수량 배분 수식

[제안/도출] 프로젝트의 사실 장부에서 어떤 소비 c 바로 전까지 가용화된 출처 d의 잔량을 r_d (단위: 해당 품목의 ea 또는 kg), 소비를 x_c, 총량을 S=Σr_d라 하자. 0≤x_c≤S일 때만 실행한다.

- FIFO: 입고 가용화 사건의 (tick, seq) 오름차순으로 순회하며 a_dc=min(r_d, x_c-Σ_{이전 출처} a_dc).
- LIFO: 같은 순서를 역순으로 적용한다.
- 비례/완전혼합 장부: a_dc=x_c r_d/S (S>0). S=0이면 양의 소비는 오류다.
- 세 방식 모두 처리 뒤 r_d←r_d−a_dc, Σ_d a_dc=x_c, r_d≥0을 확인한다.
- 잔량은 한 품목의 단위로만 계산한다. 부분 수량은 장부상 추정 분율이며 개별 부품의 소수 개가 실제 소비됐다고 말하지 않는다. 정수 배분이 필요하다면 명시한 결정적 반올림/나머지 배분 규칙을 쓴다.

FIFO의 실무 사용 근거: https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/reserve-inventory-quantities ; https://flex-n-gate.com/wp-content/uploads/2025/01/CPUM.00001-Global-Supplier-Quality-Requirements-Manual-v19.pdf . LIFO의 실무 사용 근거는 예약·정산 문맥으로 제한한다: https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/inventory-costing-faq . 비례 완전혼합은 본 프로젝트의 모델 가정으로서, 자동차 완성품 부품 창고의 실측 혼합률은 not found.

### 6.2 ISO 22095-2와 ISCC PLUS: 속성 장부는 실물 원산지의 분율이 아니다

[표준] ISO 22095-2:2026 (2026-01), *Chain of custody — Part 2: Requirements and guidelines for mass balance* 공개 초록은 공간·시간 경계, 변환계수, 이동평균 비율법, 크레딧법 및 표시를 다룬다. 규범 전문에서 자동차 입고별 지각 비용 배분 규칙을 확인한 바 없다. 출처: https://www.iso.org/standard/84427.html

[산업 인증 규칙] ISCC System GmbH, ISCC PLUS 203-2 Chain of Custody v1.1, 2025-11-13 시행, pp.16~17 및 attribution determined by mass 부분은 혼합물의 인증 특성을 장부로 관리하는 방식을 구체화한다. 이동평균 비율은 정해진 기간의 인증 입력 비율을 산출에 적용하고 크레딧 방식에서는 해당 규칙과 손실을 고려해 인증 입력에서 크레딧을 산출에 배정한다. 같은 물리 탱크/배관에 서로 다른 인증 상태의 재료를 저장하는 경우도 포함한다. 출처: https://www.iscc-system.org/wp-content/uploads/2025/11/ISCC_PLUS_203-2_Chain-of-Custody_v1.1.pdf ; ISCC의 설명 https://iscc-system.org/mass-balance-and-attribution-understanding-the-difference/

문서의 질량 기반 변환계수를 퍼센트 대신 무차원 분율로 정리하면 다음과 같다(표기 혼동을 피하기 위해 CF의 두 표현을 구별).

$$CF_{\%}=100\frac{A_o}{A_i},\quad f=\frac{CF_{\%}}{100},\quad A_{cr}=f A_{CI}.$$

A_i=기간·공정 경계의 전체 투입 질량, A_o=전체 산출 질량(모두 kg 또는 t), A_CI=인증 투입 질량, A_cr=귀속 가능한 크레딧의 질량. 단순 저장에서 손실/변환이 없을 경우 f=1이다. 이 식은 해당 인증 체계의 질량 경계의 식이며 각기 다른 단위의 자동차 BOM에 일괄 적용해서는 안 된다. 출처: ISCC PLUS 203-2 v1.1, https://www.iscc-system.org/wp-content/uploads/2025/11/ISCC_PLUS_203-2_Chain-of-Custody_v1.1.pdf

[제안/도출 예] 변환 손실이 없는 재료 100kg(속성 X) + 100kg(기타)을 혼합하고 100kg씩 두 제품을 만든다고 가정한다. 완전혼합 모델이면 두 제품의 X 추정량은 각각 50kg이다. 단순 크레딧 배분 사고실험에서는 경계·가용성 등 해당 규칙이 허용할 때 한 제품에 X 100kg의 속성 장부를 귀속시키는 형태도 생각할 수 있다. 후자의 숫자는 실물의 X 분자량을 측정했다는 뜻이 아니다. 이 예는 ISCC 인증 적합성을 주장하는 사례가 아니라 두 개념을 구별하는 설명이다.

TAKT는 재고가 완전히 혼합됐음을 물리적으로 모형화하지 않았다. 따라서 기본 FIFO를 "추적성 표준"이라 부르지 말고 "선언한 수량 배분 규칙"이라 부른다. 비례는 "완전혼합 가정의 분율 배분"으로 명명하며, ISO 22095 인증 매스밸런스와 동치라고 부르지 않는다.

### 6.3 수량이 보존돼도 결론이 달라지는 사례

[제안/도출] 다음은 실측이 아닌 감사 시험용 정수 사례다. 동일 품목의 기초 재고 O=20개, D1=30개, D2=50개가 모두 먼저 가용해지고, B1이 40개 소비해 작지 W1(정시), B2가 30개 소비해 W2(지각 60틱)를 만든다. B1 이후 B2 전까지 다른 사건 없음. 단순히 소비 1개가 동일 작지의 귀속 단위 1개라고 가정한 예다.

| 규칙 | B1 소비 40 (O/D1/D2) | B2 소비 30 (O/D1/D2) | 기말 잔량 30 (O/D1/D2) | D2→W2 귀속 |
|---|---|---|---|---|
| FIFO | 20/20/0 | 0/10/20 | 0/0/30 | 20개 |
| LIFO | 0/0/40 | 0/20/10 | 20/10/0 | 10개 |
| 비례 | 8/12/20 | 6/9/15 | 6/9/15 | 15개 |

모든 규칙에서 초기/입고 100, 소비 70, 잔량 30이며 작지 W1, W2의 종료와 지각은 고정이다. W2가 30개, 지각 60틱, 단가 u=1 비용단위/(개·틱)라고 하면 W2 지각비용은 1,800이다. 이를 W2의 소비 귀속 분율로 단순 분할하면 D2에 표시되는 숫자는 FIFO 1,200, LIFO 600, 비례 900이다. 이 차이는 계정 규칙의 산물이며 비용을 피할 수 있었던 액수가 아니다. 전체 1,800은 변하지 않는다. 이 비용 분할 방식은 현장 표준에서 발견한 공식이 아니라 **본 프로젝트의 선택적 회계 표시 예**다. 서로 다른 BOM 자재별로 각각 100%를 배정하면 중복 집계되므로 별도의 자재 간 정규화가 없다면 비용 분할 자체를 하지 않는 편이 낫다.

배분 선택에 따른 가능 범위도 제시할 수 있다. 이 예에서 다른 모든 출처는 합 50개이고 D2는 50개다. B1 40개, B2 30개만 요구되고 기말 잔량 30개가 허용되므로, B2로 배정할 D2의 수량은 최소 0개에서 최대 30개까지 모두 가능하다. FIFO·LIFO·비례 결과는 각각 그 안에 있는 세 가지 값일 뿐이다. 일반적인 여러 사건에서는 도착 순서 및 잔량 제약을 넣은 선형계획법으로 min/max를 구하는 옵션을 설계할 수 있다. 이는 산업 표준 규정이 아니라 본 프로젝트의 보수적 후보 범위 계산 제안이다.

## 7. Object-centric process mining: 현장에서는 어떻게 저장하고 조회하는가

### 7.1 OCEL과 벤더 활용의 실제 수준

[공개 형식] OCEL 2.0 공식 사이트 및 SQLite 스키마는 event, object, event_object, object_object, 각각의 타입별 속성 테이블을 제공한다. event_object와 object_object는 qualifier로 관계 역할을 지정할 수 있다. 기본 관계 테이블에는 간선별 물량 필드가 없다. 출처: OCEL 2.0 프로젝트, *Object-Centric Event Log 2.0*, https://www.ocel-standard.org/ ; https://ocel-standard.org/specification/formats/sqlite/

[벤더] Celonis의 OCPM 설명은 한 사건이 여러 주문·주문 항목·생산오더와 관계를 맺을 수 있어 단일 case로 펴는 과정에서의 convergence/divergence 문제를 줄이는 데 초점을 맞춘다. 그러나 객체 관계 자체가 물리 출처나 원인을 알려 준다는 내용은 아니다. 출처: Celonis, *What is object-centric process mining?*, 날짜 not found, https://www.celonis.com/blog/what-is-object-centric-process-mining-ocpm

[사례] BMW의 Celonis 활용에 관한 벤더 발표(2023년 Celosphere 발표 인용)는 2016년 이후 프로세스 마이닝 도입 및 객체 중심 방식의 추가 확산 계획을 소개한다. MAHLE의 벤더 발표는 거점 전체에서 최대 20% 재고 감소를 보고한다. 구체적으로 특정 입고의 지각 비용을 Shapley로 계산한 실제 운영 사례나 공개 원시 로그는 not found. 수치는 홍보 사례의 결과이며 TAKT의 성과 목표로 전용할 수 없다. 출처: https://www.celonis.com/solutions/stories/bmw-citizen-developers ; https://www.celonis.com/solutions/stories/mahle-inventory-management

### 7.2 수렴·발산을 다루는 우리 로그 예

[제안] 다음은 OCEL을 모방한 내부 테이블(공식 포맷 확장과 구별)이다.

| 사건 | 관련 객체와 역할 | 원장 처리 |
|---|---|---|
| unload D1 | delivery_line=D1; truck=T7; plant=P; stock_pool=P:A | 실제 가용 입고 +30개 |
| start B1 | batch=B1; stock_pool=P:A; stock_pool=P:B; work_order=W1 | 소비 라인별 부호 수량; 배치 시작은 단일 사건 |
| finish B1 | batch=B1; produced_lot=PB1 | 양품/폐기/생산량 및 BOM |
| split output | PB1; work_order=W1; work_order=W2 | 배치→작지의 수량 관계 별도 |
| close W2 | work_order=W2 | 종료 이벤트 및 지각비용 1회 |
| transfer | shipment_line; source_pool; destination_pool | 적재/하역 및 운송 중 잔고, 유일한 transfer_id |

Convergence: 한 batch start가 복수 자재에 동시에 연결되므로 자재별 trace에 같은 사건이 보이더라도 사건 ID 기준 한 번만 센다. Divergence: 하나의 주문에 여러 배치가 연결되는 경우 각각의 batch start를 다른 사건 ID로 유지한다. 이는 물리적인 합류·분기 그 자체를 증명하는 것이 아니라 여러 객체가 얽힌 사건을 평탄화할 때의 오류를 막는 데이터 모델이다.

관계별 수량이 필요한 경우 내부 quantity_allocation 테이블에 from_layer_id, to_issue_event_line_id, quantity, uom, method, allocation_version을 두고 OCEL E2O에서는 필요 시 allocation 객체를 통해 연계하거나 별도 분석 데이터로 유지한다. 표준 OCEL export를 할 경우 그 표준 스키마를 변경했다고 주장하지 않는다. 관계가 여럿이어도 비용 이벤트의 기본키는 하나여야 한다.

공개 검증 자료: OCEL 프로젝트는 물류, 주문관리, 생산 등 예제 로그를 배포한다. 특히 Logistics는 시뮬레이션 자료로 운송·주문·관련 문서들의 다객체 관계를 제공한다. 실제 완성차 인바운드 운영의 공급 건별 지각비용 실측 로그는 아니다. https://www.ocel-standard.org/event-logs/simulations/logistics/ ; https://www.ocel-standard.org/event-logs/overview/ . 우선 스키마 변환 및 쿼리 검증용으로 사용 가능하며, TAKT 입고·소비 보존식의 실물 정확도 검증 자료로는 부적절하다.

## 8. 인과 가치와 상용 what-if 분석: 계획 조회만으로는 비용을 알 수 없다

### 8.1 벤더의 운영 판단 방식

[벤더] Oracle Fusion Cloud Supply Planning 25D에는 공급자 지연, 품목 처리 리드타임 10일→7일, 자원 가용 45시간/주 등의 가정으로 변경 시나리오를 검토하는 기능이 있다. 숫자는 문서의 가상 예시이지 현장 기본값이 아니다. 기존 데이터 재수집 없이 계획을 편집해 임시 상황을 검토할 수 있고, 계획 지표와 주문 단위 결과를 각각 기준 계획과 비교할 수 있다. 출처: Oracle, *Simulations in Supply Planning*, *How You Compare Supply Plans and Orders*, https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/fausp/simulations-in-supply-planning.html ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/fausp/how-you-compare-supply-plans-and-orders.html

Oracle ASCP R12.2 가이드 역시 주문 우선순위를 바꾸어 늦은 주문을 당긴 결과 다른 주문이 밀리는지 비교하는 예시를 제시한다. 특정 주문의 국소 개선과 시스템 전체 개선을 구별하는 직접적인 실무 선례다. 출처: https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309475.htm ; https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309473.htm

AnyLogic Compare Runs 문서는 고정 시드로 재현 가능한 실험을 설정할 수 있음을 설명하고 anyLogistix 비교 실험은 확률 변수 시나리오의 반복 실험을 지원한다. 검색 결과의 공개 설명은 확인했으나 직접 열기는 각각 cache miss/403으로 실패했다. 정확한 공통 난수 결합 방식이나 필요한 반복 수의 공장 표준은 not found. 출처: https://www.anylogic.help/anylogic/experiments/compare-runs-experiment.html ; https://anylogistix.help/experiments/comparison.html ; https://anylogistix.help/examples/sim-what-if-comparison.html

[정리] 계획 엔진의 페깅은 분석할 공급/수요 후보를 찾는 데 쓰고, 실제 경제 효과는 변경 시나리오를 평가해야 한다. TAKT의 DES를 사용하는 제안은 위 제품의 계획 비교와 유사한 업무 흐름이지 Oracle의 APS와 TAKT DES가 동일한 알고리즘이라는 주장이 아니다.

### 8.2 우리 모델에서 실행할 반사실 실험의 계약

[제안/도출] h=종료 틱, U_s=시드 s의 외생 입력, π=배차/생산 정책. 기준 비용을 C_h(base,π,U_s), 개입된 비용을 C_h(I_d,π,U_s)로 두고

$$V_{d,s}^{I}=C_h(I_d,\pi,U_s)-C_h(base,\pi,U_s).$$

양수이면 기준 시나리오에서 그 입고/배차가 해당 대안 대비 비용을 줄인 것이다. 단위는 비용단위. 평균은 동일한 시드 집합의 짝 차이 평균이며, 기준과 대안의 별도 평균만 보고 끝내지 않는다.

| 개입 | 실제 변경 | 해석/제약 |
|---|---|---|
| remove_receipt | 입고 수량을 없앰 | 차량/재고 출처 측 제약을 명시. 사라진 물량의 처리도 기록 |
| delay_receipt(k) | 가용화 시점을 k틱 늦춤 | 적재·하역·도크 및 후속 운행과 일관되게 변경할지 계약 |
| hold_dispatch | 배차 결정을 보류 | 트럭과 다른 배송의 대체 행동까지 포함 가능 |
| reroute | 대체 가능한 실제 경로/목적지 변경 | 운전시간·공급/수요·도크 제약 포함 |
| reoptimize | 개입 후 허용된 재계획 적용 | 현재 정책 고정 실험과 다른 estimand |

π를 고정한다는 것은 정책 코드와 매개변수를 고정한다는 뜻이다. 상태가 달라져 이후 결정이 달라지는 것은 허용된 정책 반응이다. 실행된 모든 이후 결정을 그대로 고정하는 open-loop 실험과 구별하고, 그 방식은 실행 불능 상태를 만들 수 있으므로 별도로 표시한다. 미래 배송 목록을 기준 실행에서 가져와 임의로 제거하는 실험은 물량 및 자원 보존을 검증해야 한다. 특히 '입고 한 건'을 대상으로 한 질문과 '배차 결정'의 효과 질문을 섞지 않는다.

동일 seed는 우리 실험 설계의 필요 조건으로 삼되, 사건 발생 순서가 달라져 공유 RNG 소비 순서가 달라지면 의미상 같은 외생 사건에 서로 다른 난수가 할당될 수 있다. 이는 난수 상태를 순차 소비하는 구현에서의 논리적 가능성이다. 가능하면 수요 발생·주행 교란 등을 외생 사건 키/스트림으로 분리하고, 개입 이전 상태·정책 및 외생 입력의 일치 여부를 비교한다. 특정 TAKT 구현에서 이미 보장되는지는 코드 검증이 없으므로 not found.

### 8.3 보완재 조립의 가치: Shapley를 언제 쓰는가

[정의] 기존 일반 보고서에서 소개한 Lloyd S. Shapley(1953), *A Value for n-Person Games*, Contributions to the Theory of Games II, Princeton University Press, DOI 10.1515/9781400881970-018의 협력게임 공식을 실제 개입 시나리오의 집계에만 사용한다. https://doi.org/10.1515/9781400881970-018

$$\phi_i=\sum_{S\subseteq N\setminus\{i\}}\frac{|S|!(|N|-|S|-1)!}{|N|!}[v(S\cup\{i\})-v(S)],\qquad \sum_i\phi_i=v(N)-v(\varnothing).$$

N은 개입 후보 입고 또는 배차의 집합, S는 포함된 후보의 부분집합, v(S)는 기준 외생 수요·공통 정책에서 해당 조합을 실행해 얻은 비용 절감(비용단위) 또는 명시한 성과 지표다. 집합 밖의 배송을 어떻게 처리하는지는 별도 개입 계약을 정의한다.

[벤더 경고] SHAP의 공개 문서에는 Eleanor Dillon, Jacob LaRiviere, Scott Lundberg, Jonathan Roth, Vasilis Syrgkanis 등이 예측모형 설명과 인과 효과를 구별할 것을 설명한다. 일반 예측 SHAP 값은 관찰된 입력의 예측 기여도를 설명할 뿐 개입 효과를 보장하지 않는다. 본 프로젝트의 Shapley는 시뮬레이션 개입으로 정의된 coalition value에 대한 분담과 구별해야 한다. 출처: SHAP 공식 문서, *Be careful when interpreting predictive models in search of causal insights*, 발행연도 not found, https://shap.readthedocs.io/en/latest/example_notebooks/overviews/Be%20careful%20when%20interpreting%20predictive%20models%20in%20search%20of%20causal%20insights.html

[제안/도출] 두 부품 A,B가 모두 있어야 생산하는 배치에서 두 배송의 공동 가치가 120, 각각 단독 가치는 0이라 가정하면, full-minus-one의 손실은 각각 120인 반면 Shapley 분담액은 60씩이다. 이것은 비용단위의 배분이며 투입 수량의 50%가 아니다. 원시 remove-one 결과가 중복되는 것이 오류는 아니다. 공동 가치에 대해 가산적인 분담을 요청했을 때만 Shapley를 출력한다.

정확 계산에는 일반적으로 최대 2^n개 조합의 값이 필요하다(기준 포함; 다른 조합에서 결과 공유가 가능한 경우 별도). 예를 들어 후보 10개이면 최대 1,024조합, 20개면 1,048,576조합이다. 이는 조합 수 계산이지 실제 운영 소요 시간 측정치가 아니다. 본 프로젝트의 상태 저장/복원·copy-on-write 기반 분기(내부 brief)를 활용할 수 있지만 전역 결합이 일찍 갈라지는 경우에도 정확할 것이라고 단정하지 않는다. 추천 절차는 (1) 부족·BOM·배분 후보군으로 조사 범위 좁힘, (2) 해당 후보 및 예상 대체 입고에 명시적 반사실 실험, (3) 비가산성/상호작용 확인 후 필요한 작은 후보집합에서 Shapley 또는 순열 표본 추정, (4) 중요 결과의 전체 재실행 확인이다. 전체 후보 Shapley를 표준 운영 KPI로 강제하지 않는다. FIFO에 0개 배정된 입고가 중요할 수 있으므로 FIFO 링크만으로 실험 대상 제외 금지.

[not found] 검토한 SAP/Oracle/자동차 표준 및 산업 사례에서 실제 개별 트럭 입고의 하류 작지 지각 비용을 Shapley로 분해하는 공통 산업 규칙, 채택률, 계산 시간 SLA, 재현 가능한 공개 완성차 인바운드 벤치마크는 찾지 못했다. 개입형 Shapley는 연구·고급 시뮬레이션 기능으로 제안하며, 현업 의무 규범으로 제시하지 않는다.

### 8.4 유한 판의 비용 장부와 귀속의 위험

[프로젝트 정의/도출] 비용식은 정지 비용 C_stop=Σ_{p,t} r_p I_{p,t}, 작지 지각 C_late=Σ_{o:close_o≤h} q_o u_o max(0,close_o−due_o)이다. I_{p,t}는 엔진이 해당 공장·틱을 자재부족 정지로 실제 판정한 지시자, r_p는 비용/틱, q_o는 작지 수량, u_o는 비용/(개·틱). 비용이 가산되는 단위와 대상은 실제 엔진의 부과 규칙을 따른다. 정시율 분모는 판 안에 납기가 오는 작지 수이고 분자는 그중 납기까지 종료된 작지 수다. 이는 프로젝트가 명시한 OTIF이며 일반 업계 모든 OTIF 정의와 동치라고 주장하지 않는다.

종료하지 않은 늦은 작지가 지각 0원으로 기록되는 현 장부에서는 입고를 제거한 팔이 늦게 완료한 기준팔보다 지각비용이 낮아지는 일이 가능하다. 이는 배분 오류가 아니라 목적 함수 문제다. 아래는 장부 변경을 검토하기 위한 보조 지표이며 원래 평가 계약을 몰래 교체하지 않는다.

$$C^{accrued}_{late}(h)=\sum_{o:released_o\le h} q_o u_o\max(0,\min(close_o,h)-due_o).$$

미종료면 close_o=+∞로 놓는다. 전체 주문 수량에 지각률을 적용하는 기존 계약과 일관되는 형태이며, 부분 납품량 기준 지각비용을 원한다면 별도 정의가 필요하다. 원래 비용과 누적 지각을 함께 저장하고, 미종료 수·기말 잔량·due cohort·정시율·정지 비용을 동시에 비교한다. 본 식은 내부 정의로부터 도출한 제안이며 자동차 업계의 단일 표준식이라는 근거는 not found. 반사실의 비용 가치도 어떤 장부를 사용했는지 지정해야 한다.

## 9. 최소 계측·감사 계약: 무엇을 반드시 기록해야 하는가

### 9.1 실행 기록과 사후 기록의 최소 구조

아래는 실무 근거를 TAKT에 적용한 제안이다. 관련 표준은 EPCIS의 이벤트·수량·정정, ISA-95의 material model, Catena-X의 수량/부품 관계이며 SAP의 전기와 where-used 연계도 참고했다. 각 표준이 아래 모든 필드를 의무화한다는 뜻은 아니다.

| 테이블/그레인 | 최소 필드 | 반드시 보존하는 이유 |
|---|---|---|
| run_manifest, 실행당 1행 | run_id, board_id, seed, policy_version, engine_commit, scenario_hash, tick_seconds, horizon, schema_version, initial_state_hash | 동일 원장/시나리오 재실행 여부 확인 |
| stock_event_line, 실제 변경 한 행 | event_id, line_id, tick, seq, plant_id, item_id, qty_signed, uom, stock_before, stock_after, event_type, ref_id, reason, ingest_time | 실제 변동 순서와 잔고의 독립 재생 |
| delivery_line, 입고 예정/실제 건 | delivery_id, line_id, truck_id, trip_id, source, destination, item, planned_qty, loaded_qty, unloaded_qty, available_tick, transfer_id, physical_lot_id nullable | 배송·품목·하역·가용화를 구별 |
| batch_instance, 배치 한 회 | batch_id, plant_id, start_tick/seq, finish_tick/seq, recipe_or_BOM_version, actual input/output refs, good_qty, scrap_qty, uom | 소비·변환·양품 산출 대응 |
| batch_order_assignment, 배치/작지 연결 | batch_id, order_id, assigned_qty, uom, assignment_event_id | 실제 부분 충족 기록; 누락이면 unknown |
| work_order | order_id, release_tick, due_tick, quantity, status, close_tick nullable, completed_qty, unit_rate | 지각 비용과 정시율 재현 |
| shortage_event, 정지 또는 대기 판정 | event_id, tick/seq, plant, batch/order context if known, demand_exists, line_free, required vector, available vector, missing vector, charged_cost_event_id | 단순 소비 연결과 정지 원인 후보를 분리 |
| ledger_event, 비용 항목 1건 | cost_event_id, tick, amount, rate, rate_unit, cost_type, charged_object_id, formula_version | 중복 비용 방지, 기준 장부 재현 |
| allocation_run 및 allocation_edge | source_run_hash, method/version, parameters, layer_id, issue_line_id, qty, uom, residual, rounding_rule, evidence_kind | 계산 관계이며 사실 로그와 독립 |
| experiment | base_run_id, arm_run_id, paired_seed, intervention_id/target, intervention semantics, RNG contract, policy contract, metric_version, delta, validity | 개입 효과 및 조건 감사 |

근거: https://ref.gs1.org/standards/epcis/2.0.1/ ; https://reference.opcfoundation.org/specs/OPC-10030/8.4 ; https://catenax-ev.github.io/docs/standards/CX-0127-IndustryCorePartInstance ; https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/64feb753128eb44ce10000000a174cb4.html?profile=20037263 ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/fausp/how-you-compare-supply-plans-and-orders.html

별도 설계사항: 모든 stock 변동에 대해 같은 tick 내부의 실제 실행 seq를 남겨야 한다. 30초 시각만 같은 수량 변동의 순서를 정의하지 못한다. 여러 자재가 한 배치에서 원자적으로 차감된다면 transaction_group_id를 남기고 배치 전체의 사전 상태·사후 상태를 재생할 수 있어야 한다. 비용·시뮬레이션 로직을 바꾸지 않고 instrumentation만 넣는 것이 첫 단계다. 이벤트 직전·직후의 상태와 대조하여 로그 누락을 찾는다.

### 9.2 수량 보존과 범위 검증

[수학적 도출/제안] p,i별 signed change Δ_e의 누적으로

$$S_{p,i,k}=S_{p,i,0}+\sum_{e\le k}\Delta_e,\qquad \epsilon_{p,i,k}=S^{engine}_{p,i,k}-S_{p,i,k}.$$

품목의 단위에서 모든 중간 시점의 ε=0 및 재고 비음수(현 엔진이 허용하는 상태에 한함)를 검사한다. 부동소수점인 경우 단위·표현에 맞는 오차 한계를 사전 정의하되 공개 산업 공통 tolerance 값은 not found. 정수 부품 재고는 정확히 0을 요구할 수 있다. 기초 재고를 OPENING_SOURCE로 기록하고 기말 잔량을 보존한다.

$$\forall c:\sum_d a_{dc}=x_c,\qquad \forall d:\sum_c a_{dc}+r_d=q_d,\qquad a_{dc}\ge 0.$$

여기서 d는 해당 풀의 모든 양의 원천(기초재고·입고·생산산출·적법한 보정), c는 해당 풀에서 발생한 모든 차감(소비·이송·폐기·적법한 보정), r_d는 잔존량이다. 이 식은 각 풀 내부의 직접 배분층에서 검사하며 서로 다른 공정 단계의 물량을 중복 합산하지 않는다. 시간 조건 a_dc=0 if available_order(d)>issue_order(c)를 반드시 검사한다. 차감 시점의 잔량을 넘지 않는다. 계획 페깅은 이 조건의 대상이 아니다.

동일 품목 이송은 적재-하역 간 재고를 차량 운송 중 풀에 두어

$$Q_{\rm loaded}=Q_{\rm received}+Q_{\rm loss}+Q_{\rm still\ in\ transit}$$

를 개별 이송 기준으로 검증한다(반품이나 목적지 변경이 있으면 대응 항 추가). 변환에서는 서로 다른 품목 개수를 단순 합산해 보존시키지 않는다. BOM의 투입·실제 양품·스크랩·재작업 관계를 기록하고 해당 모델의 변환식과 대조한다. 질량을 실제로 모델링하는 경우에만 별도의 질량 보존 검사를 적용한다.

배치→작지 연결을 z_bo, 배치 양품량 G_b, 작지 실제 충족량 F_o라 하면,

$$0\le z_{bo},\quad \sum_o z_{bo}\le G_b,\quad \sum_b z_{bo}=F_o.$$

남은 양품의 재고/판매/폐기를 별도 기록한다. 소비품이 완성품과 다른 단위를 가질 때는 BOM 계수 또는 별도 산출별 귀속 계약이 필요하다. 하나의 입고 10개가 중간 생산과 최종 작지에서 각각 나타나더라도 공급 20개로 집계하면 안 된다.

비용 감사에서는 cost_event_id로 중복 제거한 Σamount가 엔진 장부와 일치해야 하고, 정지 tick의 실제 비용 판정 및 작지 종료 비용 건수를 확인한다. "부족 부품 A와 B가 동시에 발생"했다는 로그에서 동일 정지 비용을 두 부품에 각각 전액 합산하면 중복이다. 가산적 비용분담이 필요할 때만 별도 가중치 또는 개입 기반 분담을 만든다.

출처에 대한 구분: 위 수식은 회계·수학의 보존 조건과 프로젝트 정의로부터 도출한 테스트 계약이다. EPCIS 자체에는 본 프로젝트의 잔량 오차 테스트를 규정하지 않는다. 산업 선례로 GS1 변환 입력·출력 및 오류 선언(https://ref.gs1.org/standards/epcis/2.0.1/), SAP 문서용 배치 분배 수량 검사(https://help.sap.com/docs/SAP_ERP/3db8848948314edeabbea684714e1055/30ffb753128eb44ce10000000a174cb4.html), Oracle 병합·분할 거래(https://docs.oracle.com/cd/E26401_01/doc.122/e48828/T210618T210698.htm)를 참고한다.

### 9.3 현장 모의훈련 개념을 차용한 수락 시험

| 시험 | 통과 기준(제안) |
|---|---|
| 비침습성 | 같은 시드에서 계측 OFF/ON의 배차·생산·종료·비용·최종 상태 일치. 계측 때문에 RNG 호출 순서가 바뀌지 않음 |
| 동일 tick 역순 | 입고·소비 순서를 뒤집은 합성 로그에서 모호함 없이 재생; 불가능 소비는 거부 |
| 초기/종료 재고 | 기초 원천 및 기말 잔량 포함, 누락 출처를 첫 배송에 붙이지 않음 |
| 정정 | 원본 거래 보존, 보정/역전기 재생, 중복 ID/이중 계상 검출 |
| 병합/분할/이송 | 입력·산출 및 차량 재고 포함, 양품→작지 여러 건의 수량 대조 |
| 순방향 fire drill | 특정 배송 ID의 모든 배분 경로를 조회, 실측/배분 표시 및 영향 범위 |
| 역방향 fire drill | 작지 또는 배치에서 공급 후보 추출, 모든 링크가 실제/계산/잠재 중 무엇인지 명시 |
| 다중 방식 | FIFO/LIFO/비례 결과가 달라도 각 보존식 통과 및 실제 생산/비용 불변 |
| 반사실 | no-op 개입은 기준과 동일. 대체 공급이 있는 삭제, A·B 보완재, 미완료 작지, 재배차 상호작용을 합성 시험 |
| 결과 재현 | 같은 raw hash+allocation version에서 결정적으로 동일. 버전 변경은 새 결과로 기록 |

근거와 한계: AIAG CQI-28의 fire drill 및 자체평가를 본따 만든 시험이며 위 항목 자체가 CQI-28의 공식 체크리스트는 아니다. https://www.aiag.org/training-and-resources/manuals/details/CQI-28 . 시험 통과의 실제 증거는 아직 not found(이번 작업은 문헌 조사이며 코드를 수정·실행하지 않았다).

## 10. 산업과 학술 사이의 차이, 이번 조사에서 확인하지 못한 사항

현장 구현의 우선순위는 대개 해당 기능 문서에서 확인할 수 있는 **식별·거래·예약·정산·조사·시나리오 비교**다. 예측과 인과 분담은 별도 문제다. 본 조사 범위에서 MRP 페깅 자체가 물리적 계보를 복원하거나 FIFO의 지각비용 귀속을 인과 추정으로 보장하는 공통 표준은 발견하지 못했다. 상용 제품 사례는 기능이 있다는 증거이며 사용률과 실측 정확도까지 보장하지 않는다.

| 조사한 질문 | 판정 |
|---|---|
| ISO/IEC·GS1/ISA-95/IEC 62264·Catena-X의 일률적 물리 FIFO/LIFO/비례 배분 의무 | not found. 특정 고객의 물리 FIFO 운영 요구는 확인 |
| SEMI, ASTM, SAE, VDI/VDA 개별 규격에서 자동차 scalar stock의 특정 입고→작지 지각 비용을 배분하는 공식 | not found. IATF/AIAG/Odette 등 직접 관련 공개 자료에 초점을 맞춤. 각 표준의 전수 검색/유료 본문 완독은 아님 |
| IATF/CQI-28 최신 유료 전문의 정확한 의무 항목과 실제 판별 기준, 모든 OEM 공통 수치 | not found. 공식 안내 및 개별 고객 자료만 확인 |
| BMW Leipzig/Regensburg/Spartanburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan 각 공장의 입고별 FIFO 준수율·공장별 소급 할당 전략·실제 SAP 설정 | not found |
| 완성차 공장의 실측 개별 입고→생산 배치→작지→지각 비용 원시 데이터 및 실제 Shapley 적용 성능 | not found |
| 해당 물류 상황의 표준 재시뮬레이션 횟수·권장 seed 수·허용 분기 비용·공통 경제적 기여도 분담 규칙 | not found |
| 일반화 가능한 추적성 투자 ROI·정지시간 절감 계수 | not found. 협회/벤더 사례 수치는 목적·조건이 달라 외삽하지 않음 |

검증의 제약: 기존 보고서와 중복되는 핵심 표준은 질문의 필수 범위를 충족하는 데 필요한 만큼만 다시 설명했다. 주요 벤더 문서는 공식 웹 검색이 제공한 본문을 읽었고, 일부 SAP Help 직접 열기는 동적 페이지 때문에 본문이 비어 있었다. GS1 EPCIS의 관련 페이지(76, 93), ISCC 문서의 16쪽은 이미지도 확인했다. Flex-N-Gate와 MPP PDF의 이미지 확인은 실패했으나 본문은 검색/추출로 확인했다. AnyLogic/anyLogistix는 검색 결과 본문 외 직접 열기 제한이 있었다. 유료 규격의 비공개 조항은 추정하지 않았다. ISO/IEC 판본과 각 벤더 문서는 조사에서 확인한 버전만 명시하였다.

## 11. 이 시각이 우리 사례에서 바꾸는 것 — 권고와 근거

| 우리 사례의 변경 권고 | 직접 뒷받침하는 출처 |
|---|---|
| 재고 엔진은 scalar로 유지하고 관측 로그와 가상 배분을 분리한다. 실제 로트 추적을 주장하지 않는다. | SAP Documentary Batches: https://help.sap.com/docs/SAP_ERP/3db8848948314edeabbea684714e1055/24ffb753128eb44ce10000000a174cb4.html |
| 계획 페깅과 실행 계보를 별도 버전·간선으로 유지한다. 미래 입고는 계획에만 연결하고 실제 과거 소비에는 연결하지 않는다. | SAP PP/DS https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/02e4ab50135e0c0be10000000a423f68.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/302fc95360267614e10000000a174cb4.html |
| FIFO를 해석 가능한 장부 기본값으로 두고 LIFO·비례 및 필요한 경우 가능한 배분 범위를 비교한다. 물리 FIFO 요구와 회계 관행의 차이를 표시한다. | https://flex-n-gate.com/wp-content/uploads/2025/01/CPUM.00001-Global-Supplier-Quality-Requirements-Manual-v19.pdf ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/reserve-inventory-quantities ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/inventory-costing-faq |
| 속성 크레딧과 물리 혼합 비율을 구별하고, 단위/경계/손실을 기록한다. | https://www.iso.org/standard/84427.html ; https://www.iscc-system.org/wp-content/uploads/2025/11/ISCC_PLUS_203-2_Chain-of-Custody_v1.1.pdf |
| 생산회차·이송·작지 할당을 기록해 합류/분기를 보존하고, 정·역방향 계보를 구현한다. | https://docs.oracle.com/cd/E26401_01/doc.122/e48828/T210618T210698.htm ; https://catenax-ev.github.io/docs/standards/CX-0127-IndustryCorePartInstance ; https://reference.opcfoundation.org/specs/OPC-10030/8.4 |
| OCEL은 관계 탐색/표준 내보내기에 활용하되 수량 간선과 비용 행은 별도 관리한다. | https://ocel-standard.org/specification/formats/sqlite/ ; https://www.celonis.com/blog/what-is-object-centric-process-mining-ocpm |
| 부족 해소 가치에는 동일 외생 입력에서의 명시적 개입과 기준 비교를 적용한다. 상호작용 분담이 필요할 때만 Shapley를 추가하고 종료 편향을 표시한다. | https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/fausp/simulations-in-supply-planning.html ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/fausp/how-you-compare-supply-plans-and-orders.html ; https://doi.org/10.1515/9781400881970-018 ; 프로젝트 평가 장부 정의 |
| 수량 검사·불변 원장·정정·추적 모의훈련을 수락 조건으로 둔다. | https://help.sap.com/docs/SAP_ERP/3db8848948314edeabbea684714e1055/30ffb753128eb44ce10000000a174cb4.html ; https://ref.gs1.org/standards/epcis/2.0.1/ ; https://www.aiag.org/training-and-resources/manuals/details/CQI-28 |
