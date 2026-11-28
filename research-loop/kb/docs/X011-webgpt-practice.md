---
id: X011-webgpt-practice
question_id: X011
domain: logistics
source: webgpt-practice
title: 생산 소로트와 이송 배치 분리
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #11 — 상류 부품을 더 빨리 공급하려면 배차 점수만 바꾸지 말고 생산 완료분의 출고 단위도 검토해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X011 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X011 현장 실무 연구 보고서 — 생산 로트를 나누면 제한된 트럭으로 조립 정지를 줄일 수 있는가?

조사일: 2026-11-28 KST. 조사 방법: 일반 웹 검색, OEM·산업협회·표준기관·ERP/TMS 벤더의 공개 문서, 자동차 운영 사례 및 공개 코드 확인, 독립 결정론적 수치 실험. Deep Research 미사용.

## 0. 요약 및 기존 조사와의 관계

**결론: 부분 완료의 조기 공개는 채택 후보이나, 부분 완료마다 즉시 발차시키는 정책은 현장 표준에 맞는 일반 해법이 아니다.** 생산 로트, 출고 승인 단위, 물류 포장 단위, 고객의 납품 약속 단위, 실제 차량 적재 단위를 분리해야 한다. 고객이 허용한 납품 시간과 수량 안에서 기존 정기 픽업 또는 합적 기회를 앞당길 수 있는가가 핵심이다. Bosch는 같은 날 같은 하차점의 합적을, ZF는 사전 합의 없는 부분·조기 납품의 제한을 명시한다. 두 회사의 문서는 개별 고객 계약의 예이며 모든 OEM의 보편 규정은 아니다. https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf ; https://strapi.zf-lifetec.com/uploads/Global_Logistics_Directive_2022_20250319_bd52a76bbf.pdf

기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X011/webgpt.md 를 GitHub로 읽었다. 해당 보고서가 다룬 학술 모형, 고전 lot streaming, 유한 운송수단, 조립 선행 관계, 29대 합성 실험과 ScheduleOpt 등의 벤치마크는 반복하지 않고, 아래에서는 **현장의 승인·포장·시간창·정기 운송·시스템 인터페이스**에 의해 무엇이 바뀌는지를 다룬다. 기존 보고서의 결론을 전제로 하되 그 보고서의 합성 실험값을 실측으로 취급하지 않는다.

| 증거 수준 | 확인 결과 |
|---|---|
| 공개 표준·업무 규칙 | 물류 단위 ID, 라벨, ASN, 고객별 출고/납품 조건은 확인. 모든 자동차 품목의 보편적인 소로트 크기는 not found. |
| 벤더 기능 | SAP의 선행 송출 및 작업 중첩, Oracle의 최소 이송량, TMS의 운송 요구와 적재계획 분리가 확인됨. 그 기능이 곧바로 도로 운송 또는 품질 승인을 보장하는 것은 아님. |
| 실제 자동차 사례 | Bosch Homburg 운송 방식 비교, 독일 OEM 정기 밀크런의 주기 자료, Renault 합적 최적화 및 물류사 사례 확인. 동일 수요·동일 트럭 수의 상류 로트 분할만의 조립 정지 개선량은 not found. |
| 이번 독립 수치 실험 | 소형망 1대, 36개 조립처가 29대의 차량을 공유하는 합성망에서 정기 픽업 주기와 물량 합적을 추가해 스윕. 조기 공개의 효과가 사라지는 경우, 비용은 낮아도 정시율이 악화되는 경우, 추가 취급으로 상류 처리능력이 감소하는 경우를 실제 계산함. |
| 실제 EU-LEIPZIG 29대 판 | 원본 실행기·입력·원시 시드·품목별 포장/품질 계약 및 단가를 실행 가능한 형태로 확보하지 못함. 실제 판 효과: not found. 채택 판정 보류. |

판에 적용할 때 가장 중요한 보수적 결정: 외부 작지 수량/납기, 초기 재고, 원래 차량 29대, 기존 법적 게이트와 장부를 그대로 유지한다. 기존 출고 조건을 어겨 가며 작은 로트를 먼저 보내지 않는다. 계약상 허용된 물량만 후보로 공개하고, 그 후보가 기존 운송편에 실리는 경우와 추가 편을 차지하는 경우를 분리해 시험한다.

프로젝트 근거(잠정 내부 측정): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-backward-graph-20261127.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md

## 1. 현장에서 말하는 로트는 무엇인가?

### 1.1 생산·품질·물류·납품 약속을 분리

다음 표의 정의와 데이터 계약은 본 연구가 제안하는 TAKT 표현이다. 외부 문서의 특정 용어를 무조건 같은 뜻으로 치환한 것이 아니다.

| 대상 | 기호 및 단위 | 현장에 대응하는 의미 | 금지할 혼동 / 출처 |
|---|---|---|---|
| 부모 생산 로트 | Q [개] | 생산 캠페인 또는 작업지시의 생산 대상 수량 | 운송 편수에 따라 생산작지를 재생성하지 않음. SAP 고정 로트 크기: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/4e30c95360267614e10000000a174cb4.html |
| 공정 이송량 | q_k [개] | 앞 작업을 끝내고 다음 작업에 인계할 수 있는 양 | Oracle의 MTQ는 제조 공정 작업 간 기능이며 도로 수송량과 동일하지 않음. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/fapsu/minimum-transfer-quantity.html |
| 품질 승인 수량 | g_k [양품 개] | 검사 또는 출고 승인 조건을 충족한 양 | 불량·보류·미가공 수량은 별도. Bosch 포장/라벨의 배치 구분: https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf |
| 물류 단위(HU) | m_i [개/용기], HU ID | 포장된 상자, 용기, 팔레트 등 | SSCC는 물류 단위 식별자, 품목별 생산지시와 같지 않음. https://www.iso.org/standard/65013.html ; https://support.gs1.org/support/solutions/articles/43000734387-why-is-the-serial-shipping-container-code-sscc-important-for-transport-logistics- |
| 납품 요청/콜오프 | D_{i,w} [개/시간창] | 품목, 장소, 약정 수량, 약정 날짜/시간 | 고객의 부분 납품 승인이 필요할 수 있음. https://strapi.zf-lifetec.com/uploads/Global_Logistics_Directive_2022_20250319_bd52a76bbf.pdf |
| 차량 운송 배치 | x_{v,e,i} [개/차량 구간] | 한 적재계획에 포함한 여러 포장 단위 | 소로트 1개=트럭 1대 출발이라는 강제 매핑 금지. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/5d2cfb81c2d0440dae3a925940816449.html |
| 조립 배치 | b [완제품 개/착수] | 조립 설비가 한 번에 생산하는 수량 | 차량 포장 크기에 맞춰 조립 설비 배치나 BOM을 임의 변경하지 않음. 내부 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |

### 1.2 타임스탬프: 물리 완료와 운송 정보의 경계

모든 시각은 30초 틱으로 기록하고, 자료를 변환할 때 원래 타임존과 단위를 보존한다. 실물과 정보 사건을 분리하는 제안이다.

| 사건 | 의미 | 배차에 반영하는 방식 |
|---|---|---|
| production_start, production_complete | 기계에서 가공 착수/완료 | 완료 전에는 예측값만 |
| inspection_release | 양품·출고 가능 판정 | hold/reject는 사용 가능 수량에서 제외 |
| packed, handling_unit_identified | 포장 규격 충족, ID 및 라벨 발행 | 완성된 HU만 후보 |
| ship_eligible | 가공·품질·포장·고객 조건 충족 | 실제 배차의 가용 수량 |
| transport_order_booked | 차량/슬롯 요청 또는 예약 | 예약 수량은 별도 차감 |
| pickup_complete | 실제 적재 인계 | source 재고에서 정확히 한 번 차감 |
| ASN_sent | 실제 선적을 통지 | 아직 생산 예정인 수량을 ASN 선적으로 만들지 않음 |
| arrival, goods_receipt, receipt_release | 물리 도착, 입고, 사용 가능 승인 | 조립에 필요한 조건 충족 시 재고 사용 |
| assembly_start, parent_order_close | BOM 착수, 부모 작지 전체 완료 | 기존 장부/정시율 분모 유지 |

근거: Bosch Supplier Logistics Manual v6 (2024-04), §§1.3, 3.1, 4.1–4.2, EDI/ASN·포장·운송 요구 사항 https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf ; VDA 4987 DESADV https://www.vda.de/en/news/publications/publication/vda-4987---despatch-advice-with-edi-v3.2-2026-10--replaces-vda-4913- ; Odette Track & Trace https://www.odette.org/resources/track-and-trace . 위 사건명은 제안이며 표준 문서의 필드명을 그대로 인용한 것이 아니다.

부분 완료를 배차가 보는 수량으로 바꾸는 식(자체 유도):

$$
R^{phys}_{jk}=\max(C_{jk},G_{jk},P_{jk}),\qquad \sum_k q_{jk}=Q_j.
$$

C=가공완료, G=품질 승인, P=포장 승인 시각 [틱]. 검사 배치가 부모 로트 전체에 묶이면 G_{jk}는 부모 검사 종료보다 빠를 수 없다. 작업자의 조기 완료 예상 정보는 ETA 필드에만 둔다.

$$
A_{pi}(t)=\sum_{u\in HU_{pi}}g_u\,1[R^{phys}_u\le t] - Res_{pi}(t)- Pick_{pi}(t)- Other_{pi}(t).
$$

A는 공장 p 품목 i의 출고 후보 양품 [개], Res는 실제 적재 전 유효 예약 [개], Pick은 누적 실제 인계 [개], Other는 기타 출고/폐기 등 상호 배타적 누적 차감 [개]. 물리 입고를 이미 재고에 반영했다면 이 식은 적격 수량 필터이지 추가 생산 입고가 아니다. 예약 취소는 예약을 복구하고, 적재 때 예약에서 Pick으로 옮긴다. 현재 재고가 품목별 숫자 하나뿐인 상태에서는 HU 물리 추적을 구현했다고 주장하지 말고 원천 작지와 수량 배분을 따로 기록한다. 내부 현재 상태 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

### 1.3 ERP의 부분 완료 기능: 구현은 존재하지만 그 경계가 좁다

| 벤더·공개 문서 | 문서가 실제 제공하는 기능 | TAKT에서 직접 전용하면 생기는 오류 |
|---|---|---|
| Oracle Fusion Cloud SCM 26B, Minimum Transfer Quantity | 공정 간 최소 이송량, 주문량 100·배치 10·이송량 20의 예에서는 20씩 5회 이송. variable basis 작업과 fixed basis 작업의 적용 차이, 비활성화 시 순차 처리. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/fapsu/minimum-transfer-quantity.html | 20개가 완성되었다고 실제 트럭이 항상 가용하거나 납품이 허용되는 것이 아님 |
| Oracle Fusion Cloud 24B/24C 릴리스 노트 | 제조 스케줄 중첩 지원 범위 및 외주 작업 제한, 계획 기능의 적용 맥락. https://docs.oracle.com/en/cloud/saas/readiness/scm/24b/mfg24b/24B-mfg-wn-f31688.htm ; https://docs.oracle.com/en/cloud/saas/readiness/scm/24c/mfg24c/24C-mfg-wn-f33377.htm | unconstrained planning의 시작/완료를 유한 트럭으로 실현 가능한 일정으로 읽지 않음 |
| Oracle E-Business Suite R12.1, WIP scheduling | MTQ=30, 주문 100의 경우 30·30·40 예. 라우팅 내 작업 중첩을 스케줄링. https://docs.oracle.com/cd/E18727_01/doc.121/e15190/T473792T475172.htm | 30·30·40과 30·30·30·10이 항상 동등한 승인/포장 정책이라고 가정 금지 |
| SAP ERP 6.0 EHP8, Overlapping | required/optional overlapping, flow manufacturing, 최소 중첩 시간 및 minimum send-ahead quantity. https://help.sap.com/docs/SAP_ERP/11d857142dba4f27bfbe3c7ce446444b/3586b6535fe6b74ce10000000a174cb4.html ; https://help.sap.com/docs/SAP_ERP/bfece09273bd474d82fdd97bae070c25/eb01b753128eb44ce10000000a174cb4.html | 생산공정 앞뒤 중첩 파라미터만으로 고객 출고 제한이나 이동 자원을 대체할 수 없음 |
| SAP S/4HANA, Fixed Lot Size 및 Transport Lot Size | 포장/생산 고정 로트와 운송 구간의 최소·최대 물량 제약. 운송계획에서 분할하거나 설정에 따라 수량을 조정할 수 있음. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/4e30c95360267614e10000000a174cb4.html ; https://help.sap.com/docs/PRODUCT_ID/f899ce30af9044299d573ea30b533f1c/67d3b8b2cfb94dd7be9347f172b3ee99.html | 본 실험에서 외부 수요 증가·소멸·임의 주문 반올림은 금지 |
| SAP TM, Capacity and Requirements/Load Planning | 운송 요구(freight unit 등)와 용량·freight order·적재계획의 구별. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/5d2cfb81c2d0440dae3a925940816449.html | 생산완료 소로트마다 별도 차량 자원을 반드시 소모한다고 설정하지 않음 |

SAP 문서는 공식 검색 색인에서 해당 내용을 확인했다. 일부 직접 페이지는 JS 렌더링 제한으로 전체 본문을 확보하지 못했다. Oracle 공식 문서는 공개 본문을 확인했다. ERP 기능의 존재는 효과의 실증이 아니다. ERP의 SKU별 설정값, 실제 운영 빈도와 활성화 비율: not found.

**권고:** 공정 중첩 기능은 공장 내 생산 모델의 레버, 물류 단위 승인·가용화는 공장 출고 모델의 레버, 실제 운송 합적은 배차 모델의 레버로 둔다. 세 기능을 한 옵션으로 묶지 않는다.

## 2. 산업 표준·OEM 지침: 소로트 크기의 하한보다 더 중요한 것은 허용 단위

### 2.1 표준 및 지침의 적용 범위

| 기관·연도·문서 | 공개 자료에서 확인한 내용 | 이 질문에서의 적용 |
|---|---|---|
| ISO 15394:2017, Packaging — Bar code and two-dimensional symbols for shipping, transport and receiving labels | 운송 단위의 식별 및 바코드 라벨, 공개 표준 소개 | https://www.iso.org/standard/65013.html ; q의 보편 하한은 not found |
| ISO/IEC 17360:2023, Automatic identification and data capture techniques — Supply chain applications of RFID | 상품/포장/운송 단위 및 회수 가능한 물류 자산에 대한 RFID 공급망 적용, 공개 소개 | https://www.iso.org/standard/83586.html ; 실제 차량 용량 또는 주문 분할 기준은 별도 |
| GS1, SSCC 공식 지원 문서 | 18자리 물류 단위 식별 번호 | https://support.gs1.org/support/solutions/articles/43000734387-why-is-the-serial-shipping-container-code-sscc-important-for-transport-logistics- ; 포장 단위와 부모 작지 ID를 분리 |
| VDA KLT system | 자동차용 소형 적재 용기 체계 | https://www.vda.de/en/news/publications/publication/small-load-carrier--klt--system ; KLT 규격과 실제 SKU별 입수량 구별 |
| VDA 4994 v2.0, 2023-07 | Global Transport Label, VDA 4902 대체 | https://www.vda.de/en/news/publications/publication/vda-4994---global-transport-label-v2.0-2023-07--replaces-vda-4902- ; 이송 용기의 식별·라벨 |
| VDA 4987 v3.2, 제목상 2026-10 | EDI DESADV, VDA 4913 대체. 웹페이지의 일반 게시일 표기와 제목의 버전 날짜가 다르므로 버전명 기준으로 인용 | https://www.vda.de/en/news/publications/publication/vda-4987---despatch-advice-with-edi-v3.2-2026-10--replaces-vda-4913- ; 실제 선적 통지 |
| Odette LL08 v2.4, 2026-08 (공개 목록) | 자동차 물류 라벨 가이드 | https://www.odette.org/process/labelling ; 고객·운송사 인터페이스 |
| Odette LR06 (2019), OA02 (2021), 공식 목록 | 운송 추적과 이벤트 표준화 | https://www.odette.org/resources/track-and-trace ; 픽업·도착·상태 기록 |
| AIAG/Odette Global MMOG/LE, 공식 안내 | 자동차 공급망 자가평가 및 운영 능력 개선 프레임워크 | https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline ; https://www.odette.org/mmog/ ; 승인, 거래처 계약, 자재관리 절차 확인. 구체 수치 요구는 전체 유료 본문 미확보 |

ISO/IEC 표준의 공개 설명을 확인한 것이며 구매 제한된 전문을 검토했다는 뜻은 아니다. VDI·ASTM·SAE·SEMI를 포함하여 본 질문에 곧바로 적용할 수 있는 자동차 공정 로트와 도로 이송 로트의 보편적인 숫자 하한 또는 최적 분할 규칙은 **not found**. 포장 규격을 조사했다고 생산 최소 배치 크기를 아는 것은 아니다. 품목별 안전, 공정, 검사, 포장 사양과 고객 계약이 필요하다. 위 자료는 물류 데이터와 현장 제약의 설계 근거이지 lot streaming 효과의 직접 증거가 아니다.

### 2.2 Bosch: 조기 가용화와 합적은 양립해야 한다

Robert Bosch GmbH, Supplier Logistics Manual, version 6, April 2024, 공개 PDF. §§1.3, 2.1–2.2, 3.1, 4.1–4.2, 10. https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf

- §1.3: 출하/픽업 후 ASN을 전송하고 물류 단위의 식별 및 포장 구조를 연결한다.
- §2.1–2.2: Kanban, VMI/위탁 재고 등 운영 방식을 규정한다. 생산 승인 4주 및 자재 승인 8주의 일반적 예는 생산계획상의 허용 범위이며 현재 출고 가능 완제품의 양과 다른 개념이다. MOQ의 예외는 합의가 필요하다.
- §3.1: 포장을 사전 승인받고 로트·개정·유통기한 등 구분이 필요한 단위는 섞지 않는다. 서로 다른 포장 단위를 상위 운송 단위로 결합할 수 있는 경우와 혼합 팔레트의 승인 요건을 구분한다.
- §4.1.1: 같은 날 같은 하차점으로 보낼 화물을 묶는다. FCA에서는 지정 운송사·방법을 준수한다.
- §4.1.3 및 §10: 운송 주문과 컷오프를 관리한다. 전일 11시 마감 예는 해당 정의에 따른 것으로 전체 지역·노선에 일괄 적용하지 않는다.
- §4.2: 출하 문서의 주문/콜오프, 품목, 수량, 물류 단위 및 배치 관련 정보.

숫자: 해당 매뉴얼의 포장 요구에는 북미 외 상위 적재 단위 총중량 최대 1,050 kg, 북미 907 kg, 수작업 취급 포장 최대 15 kg(현지 법적 제한 고려)이 나온다. 이는 포장 단위 요구이며 트럭 payload나 각 SKU의 최소 생산량이 아니다. 자료 접근: 본문과 일부 페이지 이미지 확인.

현장 함의: 하나의 생산 로트에서 5개의 승인 용기가 나오더라도 기존 픽업 편에 모두 또는 일부 합적하면 반드시 5개의 추가 차량을 쓰지는 않는다. 반대로 승인·포장 규격을 지키더라도 고객이 부분 납품을 허용하지 않으면 조립처로 먼저 배송할 수 없다.

### 2.3 ZF: 가용하다고 보내면 계약을 위반할 수 있다

ZF Global Logistics Directive, 2022, §§5.3–5.4 및 VMI 관련 부분. https://strapi.zf-lifetec.com/uploads/Global_Logistics_Directive_2022_20250319_bd52a76bbf.pdf

수량 초과·조기·지연·부분 납품에는 수령 공장 사전 승인 조건이 있으며, 위반 화물은 거절/반송될 수 있다. 가장 작은 포장 단위를 초과하는 MOQ를 받아들이지 않는다는 조건이 있다. VMI 재고 범위는 합의 대상이다. 본문 색인 확인; PDF 페이지 이미지 호출은 실패했으므로 전체 원문 조항의 최신 계약 적용 여부는 not found.

여기서 다음 두 개의 실험을 구별한다.

1. 공장 내에서 양품 소로트를 먼저 공개하되 고객 납품은 기존 시간·수량으로 유지한다.
2. 고객이 명시적으로 허용한 경우에 한하여 약정 시간창 안의 부분 납품을 한다.

2를 1의 당연한 귀결로 보지 않는다. 고객 승인이 없는 SKU/노선은 조기 출고 후보 실험에서 제외하거나 기존 gate만 유지한다. 모든 납품을 허용하는 합성망 결과는 계약 변경이 없는 실제 판의 결과가 아니다.

### 2.4 Toyota·BMW·Škoda: 자동차 JIT의 의미와 숫자 해석

| 자료 | 확인된 운영 | 수치의 정확한 해석 |
|---|---|---|
| Toyota 공식 TPS, Toyota Systems Kanban | 필요한 물량을 필요한 때에 생산·공급하는 pull, 적정 사전 재고와 보충 정보. Kanban으로 어디에 언제 얼마가 필요한지 전달. https://global.toyota/en/company/vision-and-philosophy/production-system/?region=japan ; https://www.toyotasystems.com/en/product-service/special/kanban/ ; https://www.toyota-global.com/company/history_of_toyota/75years/data/automotive_business/production/logistics/production_parts/index.html | 생산된 개별 단품마다 즉시 도로 운송한다는 근거는 not found. 미카와 SKU별 용기 입수/주기 not found |
| BMW Group, 2025, Leipzig/Regensburg electric truck 사례 | 공장 물류의 전동 트럭 활용 https://www.bmwgroup.com/en/news/general/2025/new-electric-trucks.html | 구체적 로트 분할 대조, 29대 판과 동일한 차량·노선 자료 not found |
| BMW Group Plant Spartanburg 공식 공장 소개 | 600개 이상 공급사, 일 약 1,300 truckloads, 약 700만 부품/일 등 운영 규모 https://www.bmwgroup-werke.com/spartanburg/en.html | truckloads/day는 트럭 대수가 아니다. 수송 품목과 구간별 용량·횟수 및 소로트 효과 not found |
| Škoda 공식 부품 창고 사례 | 1,944 공급사, 일 약 200대 트럭 처리 용량, 전동 구내 운반차 148대, 3교대의 서비스 부품 창고 사례 https://www.skoda-storyboard.com/en/corporate-life/360-tour-of-the-huge-skoda-parts-warehouse/ | 서비스 부품 시설의 수치. Mladá Boleslav 조립라인 인바운드 생산 로트의 설정값으로 전용 금지 |
| Hyundai Asan | 해당 판의 생산·포장·출고·노선별 허용 소로트 데이터 | not found. 실제 판의 숫자를 OEM 명칭만으로 유추하지 않음 |

실무의 핵심은 JIT/JIS를 재고 0 또는 트럭 무한대로 해석하지 않는 것이다. 필요한 순서와 합의된 시간창, 공급 빈도, 포장 단위, 운송 편성의 결합이 필요하다. Toyota의 pull와 Bosch/ZF 계약 규칙의 조합이 이 설계 방향을 지지한다. JIS의 세부 서열·완충 수치는 품목별 계약 없이 보편화할 수 없다.

## 3. 현장에서 정시라는 것은 무엇인가? 기존 장부와 외부 KPI의 차이

AIAG/Odette, KPIs for Automotive Supply Chain Management, LK03 v2.01, 2020-05, §§2.1.4–2.1.5 및 Appendix A. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf . 공개 본문과 부록 페이지 이미지를 확인했다.

이 지침의 delivery accuracy는 품목 및 합의된 시간 기간을 기준으로 실제 양과 시간을 비교한다. 과납, 미납 및 이전 미납분을 뒤늦게 충족하는 문제를 구분하며, 요구도 납품도 없는 기간은 분모에서 제외한다. 공급방식 및 인코텀즈에 따라 측정 위치가 달라질 수 있다. 부록의 계산 예에서 품목별 50%, 33%가 나오고 전체가 3/7, 즉 약 43%가 되는 것은 분모가 다르기 때문이다. 간단한 백분율 평균으로 바꾸면 안 된다.

$$
DA_{ext}=100\,\frac{N_{\text{정확한 품목·납품 기간}}}{N_{\text{평가 대상 품목·납품 기간}}}.
$$

정확한 평가 대상/기간 선정은 해당 지침과 실제 계약 정의를 따른다. 이 식의 외부 DA는 내부 OTIF와 별개다.

$$
OTIF_{TAKT}=100\,\frac{\#\{j:d_j\in[0,H],\ C_j\le d_j\}}{\#\{j:d_j\in[0,H]\}}.
$$

H=24,780틱, C_j=부모 작지 완료 시각, d_j=부모 작지 납기. 끝까지 안 닫힌 작지는 분자에 들어가지 않는다. 정확한 H의 포함 경계는 원 엔진 코드를 그대로 따르며 위 표기는 사용자 제공 정의의 표현이다. 내부 근거 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

| 지표 | 분모 | 이번 비교에서의 역할 |
|---|---|---|
| 기존 정시율 | H 안에 납기 도래한 부모 작지 수 | 변경 금지 |
| 외부 납품 정확도 | 품목×약정 납품 기간 | 보조 진단; 계약이 존재할 때 계산 |
| 생산 정지 | 수요 있고 재료 부족인 공장×틱 | 기존 장부 그대로 |
| 차량 적재율 | 실제 구간별 용량에 대한 적재량 | 질량·부피·슬롯 각각 표시 |
| 공급 예외 | 미납·과납·품질 보류·ASN 오류 | 기존 계약 위반을 감시, OTIF 분모에 합치지 않음 |

LSP 평가와 운영 성과 표준의 별도 자료: Odette LK02 공식 목록 https://www.odette.org/resources/planning-and-performance . AIAG의 MMOG/LE 공개 소개에 나오는 재고·premium freight 감소의 큰 상한 수치는 프로그램 홍보 효과이며 소로트 정책 단독 효과와 모집단 정의가 불명확하므로 본 연구의 계수로 사용하지 않았다. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline

## 4. 공개 운영 사례와 유한 운송의 정량적 함의

### 4.1 현장 데이터가 있는 연구·업계 사례

| 출처 (저자·연도·게재처) | 확인한 운영 수치/결과 | 이 질문과의 관계 및 한계 |
|---|---|---|
| Florian Klug, 2023 (온라인 2022), Naval Research Logistics 70(2), 165–183, Synchronization and stability in automotive transportation networks | 독일 OEM 사례, 공급사 4곳의 밀크런, 운송사 pool 12개 밀크런. Table 2의 계획 주기 7.85 h, 실측 평균 7.81 h, 표준편차 0.8 h. 모형상의 동기화 안정 한계 10.8%, 약 51분의 주기 편차. | 실제 운송 주기와 분산의 규모를 제공. 이론적 안정 한계를 실제 조립 정지 임계값으로 일반화 금지. https://doi.org/10.1002/nav.22089 ; https://www.econstor.eu/bitstream/10419/287872/1/NAV_NAV22089.pdf |
| Anne Meyer & Boris Amberg, 2018, Transportation Research Part E 113, 147–169, Bosch Homburg의 운송 계획 사례 | 대부분의 발송이 0.5 t 미만인 맥락에서 직접운송·지역운송·밀크런을 비교. 일부 밀크런은 용량 50% 미만에서도 경제적일 수 있음. | 무조건 만차까지 기다리는 기준도 일반적으로 최적이라는 증거 없음. 정확한 최적 lot size와 정지비 절감률 not found. https://doi.org/10.1016/j.tre.2017.07.004 ; https://www.sciencedirect.com/science/article/abs/pii/S136655451631002X |
| Christian Serrano, Xavier Delorme, Alexandre Dolgui, 2021, CIRP Journal of Manufacturing Science and Technology 33, 71–81 | Renault 해외 공급 통합 네트워크 사례: 실제 자료 기반 offline 비용 약 13% 절감, 초기 운영 inbound 운송비 약 20% 감소 보고. | 합적 계획의 운영 가치. 생산 소로트 단독 효과나 같은 29대 고정 대조 아님. 정지·정시율 원표 not found. https://doi.org/10.1016/j.cirpj.2021.02.007 ; https://www.sciencedirect.com/science/article/pii/S1755581721000274 |
| Carter Express / LOGISTEED, Tier One Supplier Shared Milkrun Success, 게시일 2014-03-10 (후속 갱신 시점 not found), 벤더 사례 | 여러 자동차 고객/공급망의 공유 밀크런과 더 잦은 작은 배송. 2년 $3M 절감 보증, 첫 9개월에 달성, 첫 2년 $7.5M, 6년 $16.9M 절감이라는 자체 보고. | 벤더 마케팅 사례, 익명 고객, 원장 및 대조군 not found. 분할 자체 효과와 인과·조립 정지비는 검증 불가. https://carter.logisteed.com/case-study/tier-one-supplier-shared-milkrun-success |

Meyer–Amberg 및 Serrano 등의 출판사 직접 원문 페이지는 접근 제약이 있어 검색 색인의 출판사 초록/발췌를 확인했다. Klug는 공개 저자 논문 본문과 표의 텍스트를 확인했으나 페이지 이미지 요청은 cache miss. 인용한 숫자는 공개된 측정/보고 범위 내에 한정한다. 원시 운송 로그나 실험 재실행은 하지 않았다.

Klug의 정기운송 주기를 우리 틱으로 단순 환산하면:

$$
T_{plan}=7.85\times120=942\ \text{ticks},\quad
\bar T=7.81\times120=937.2\ \text{ticks},\quad
s_T=0.8\times120=96\ \text{ticks}.
$$

10.8% × 7.85h = 0.8478h ≈ 50.9분 ≈ 102틱. 원 논문의 모형에서 도출된 동기화 한계이지 자동차 업계 전반의 허용 지각시간, 운행시간 또는 출고 창구의 표준은 아니다. 위 값은 계산 단위 변환이며 표준편차가 96틱이라는 이유로 엔진의 모든 운송 시간이 정규분포를 따른다고 가정하지 않는다. https://doi.org/10.1002/nav.22089

### 4.2 사용자가 준 세 seed 논문: 이번 보고서에서의 역할

기존 조사에서 이미 학술적으로 다루었다. 이번에는 실제 현장 이식에 필요한 증거만 확인한다. 세 ScienceDirect 직접 URL은 접근 거절로 전문 및 숫자 원표 미확보. DOI/초록 등 공개 색인을 확인했다.

| seed | 확인된 범위 | 현장 한계 |
|---|---|---|
| Hao Wang, Tao Peng, Xinyu Li, Junke He, Weipeng Liu, Renzhong Tang, 2025, Computers & Industrial Engineering, doi:10.1016/j.cie.2024.110790 | 유한 운송 자원이 lot-streaming의 makespan 이득을 상쇄할 수 있다는 현장형 가구 작업장 연구 | 가구 내부 운반과 OEM 도로 inbound는 같지 않음. 해당 정량 사례 원표 및 정확한 이득 소멸 수치 not found. https://www.sciencedirect.com/science/article/abs/pii/S0360835224009124 ; https://doi.org/10.1016/j.cie.2024.110790 |
| Cheng, Tang & Zhang, 2024, Engineering Applications of Artificial Intelligence 130, 107729 | 공정 로트 분할과 배치 운송을 함께 결정하는 문제 | 개별 운송 배치를 별도 최적화할 실무적 동기. 자동차 HU, 고객 콜오프 및 법 규칙까지 적용한 데이터 not found. https://www.sciencedirect.com/science/article/pii/S0952197623019139 ; https://doi.org/10.1016/j.engappai.2023.107729 ; https://ouci.dntb.gov.ua/en/works/4NBNee84/ |
| Rohaninejad & Hanzálek, 2023, International Journal of Production Economics 263, 108958 | 다단계 생산의 물량·선행 관계 및 lot sizing/scheduling 관련 연구 | 실제 운송편의 법적 제약과 포장 승인 데이터는 별도. 자동차 도로망에서 직접 검증된 분할 효과 not found. https://www.sciencedirect.com/science/article/pii/S0925527323001901 ; https://doi.org/10.1016/j.ijpe.2023.108958 ; https://ideas.repec.org/a/eee/proeco/v263y2023ics0925527323001901.html |

**증거의 빈칸:** 유한한 실제 자동차 운송 차량 수를 고정한 상태에서 상류의 공정 로트는 유지하고 이송 소로트 크기만 바꾸어 makespan이 얼마나 상쇄되었는지, 동일 외부 수요·정지 장부로 평가한 공개 paired 사례는 not found. 유사한 업체의 절감률을 끌어와 그 빈칸을 채우지 않는다.

## 5. 현장 조건을 포함한 수식 — 출고 후보와 운송편을 분리

이 절은 위 표준·벤더·사례에 맞춘 TAKT용 자체 정식화다. 기호와 수식이 특정 표준의 규범 수식이라는 주장은 아니다. 기반: Oracle MTQ https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/fapsu/minimum-transfer-quantity.html ; Bosch 물류 매뉴얼 https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf ; ZF 물류 지침 https://strapi.zf-lifetec.com/uploads/Global_Logistics_Directive_2022_20250319_bd52a76bbf.pdf ; SAP TM https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/5d2cfb81c2d0440dae3a925940816449.html .

### 5.1 허용되는 q와 upstream capacity

$$
q_{jk}=m_i n_{jk},\quad n_{jk}\in\mathbb Z_{>0},\quad
\sum_kq_{jk}=Q_j,\quad q_{jk}\in\mathcal Q_{i,\text{approved}}.
$$

m_i=포장 단위당 양품 개수, n=포장 개수, Q=부모 생산 로트 수량, q=분할 수량. 나머지 물량은 승인된 잔량 용기일 때만 허용. 불량과 재작업이 있다면 투입량, 양품, 폐기, 재작업 물량을 따로 보존한다.

한 설비의 연속 생산 캠페인의 단순화:

$$
C_{j,k}=r_j+s_j+p_i\sum_{\ell=1}^{k}q_{j,\ell}+(k-1)h_i,\quad
T_{up}=s_j+p_iQ_j+(n-1)h_i,\quad
\mu_{up}=Q_j/T_{up}.
$$

r=캠페인 착수 [틱], s=최초 셋업 [틱], p=단위 처리시간 [틱/개], h=추가 소로트 분리를 위한 기계 점유시간 [틱], n=분할수. h는 포장 비용 전체가 아니라 기계가 실제로 멈추는 부분만이다. 독립 포장 자원은 별도 점유구간으로 모델링하고 기계가 계속 처리한다면 h=0일 수 있다. 동일 품목 연속 생산 중 품목 교체 셋업을 매 소로트에 강제로 적용하지 않는다. 반대로 전체 배치 열처리나 전체 승인 등 물리적 불가분 공정에는 선형 pQ 모형을 적용하지 않는다.

셋업이 순서 의존적이면 직전 로트 a와 다음 로트 b의 같은 설비 시작시간에 S_b≥C_a+s_{ab}를 적용하고 기계·작업자·금형·검사·포장 자원의 겹침을 제한한다. 독립 기계 수와 품목 전환 순서가 바뀌면 별도 실험 팔이다.

실제 Leipzig의 SKU별 s,p,h, 포장 단위별 검사 및 용기 회수 시간: not found. 이를 수치 추정하여 운영 기본값을 변경하지 않는다.

### 5.2 release gate와 정기 픽업의 결합

F: 전체 승인 뒤 공개. I: 승인된 부분부터 공개.

$$
R^F_{jk}=\max_\ell R^{phys}_{j\ell},\quad R^I_{jk}=R^{phys}_{jk}.
$$

같은 물리 공정 완료열에서 gate만 바꾸는 비교를 추가해야 생산 자체의 변화를 제거할 수 있다.

정기 픽업 시각이 \phi+wW (w는 정수)이고 컷오프가 픽업보다 b_c [틱] 앞이면, 혼잡 없는 최초 편의 출발 가능 시각:

$$
E(R)=\phi+W\left\lceil (R+b_c-\phi)/W\right\rceil.
$$

W=픽업 간격 [틱], \phi=위상 [틱], b_c=예약 및 준비 마감 여유 [틱]. 실제 P는 운송 가능 자원과 고객 약정에 의해 더 늦어질 수 있다. 휴일이나 불연속 시간창은 정수 격자 대신 실제 슬롯 목록을 사용한다.

$$
P_{jk}=\min\{u\in\mathcal W_{\text{pickup}}:u\ge R_{jk}+b_c,\ \text{차량·도크·계약 적격}\}.
$$

동일한 픽업 슬롯으로 올림되면 E(R^F)=E(R^I)이다. 이 경우 순수 gate 조기 공개는 운송 도착을 앞당기지 못한다. 슬롯이 달라져도 추가 차를 쓰면서 다른 노선에 결품을 초래하면 순효과가 음수가 될 수 있다. 이것이 정기운송이 있는 현장에서의 첫 반증 조건이다.

예(가정): \phi=0, W=120, b_c=10틱. R^I=131, R^F=210이면 둘 다 240틱 픽업(각각 141과 220을 120 단위로 올림). R^I=100, R^F=210이면 120과 240픽업, 최초 120틱 이득 가능. 이 숫자는 OEM 측정값이 아니라 위 식의 산술 예시다.

### 5.3 운송 배치와 계약

물류 단위 u를 차량 v의 운송 구간 e에 싣는다면 y_{uve}∈{0,1}. 각 물류 단위의 총중량 w_u [kg], 부피 v_u [m³], 슬롯 l_u [개] 및 차량 구간 한도를 둔다.

$$
\sum_u w_uy_{uve}\le W_v,\quad
\sum_u v_uy_{uve}\le V_v,\quad
\sum_u l_uy_{uve}\le L_v.
$$

회수 용기·팔레트의 실제 적재도 동일 구간에 포함한다. 법정 총중량·축중은 별도이며 적재 가능 중량과 같지 않다. 차량 종류, 출발지, 목적지, 적재 순서, 적층·혼합 조건, 회수 용기 가용수량을 계약에 맞게 제한한다. 같은 운송 편에 여러 HU를 실을 수 있고, 한 생산 로트가 여러 편으로 운송되는 경우도 있다. 도크 용량 D_p개, 점유구간 [a_\ell,b_\ell):

$$
\sum_\ell1[a_\ell\le t<b_\ell]\le D_p.
$$

인바운드 수량 x_{i,w}와 고객 콜오프 D_{i,w}: 계약이 부분·조기 납품을 허용하지 않으면 해당 시간창의 허용 출고 조합을 원래 납품 요청 그대로 유지한다. 허용한다면 승인된 부분 x의 합이 원래 D이고, 과납·납기 이동·임의로 추가된 주문은 금지한다. 품질/포장/납품 승인 실패는 추가 비용을 내면 무시할 수 있는 soft penalty가 아니라 해당 비교의 hard constraint로 둔다.

근거: https://strapi.zf-lifetec.com/uploads/Global_Logistics_Directive_2022_20250319_bd52a76bbf.pdf ; https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf .

### 5.4 차량의 빈 복귀·휴게·시간 비용

한 운송 편의 완료와 다음 편의 착수 사이에 실제 차량 위치에서 공차 재배치, 운전자 상태 및 필요한 휴게를 넣는다. 출발지로 빈 복귀하는 기준 정책은 X011 비교에서 고정한다. 생산 분할을 시험하면서 빈 복귀를 풀어주는 것은 별도의 레버다.

$$
T_v^{occ}=T_v^{load}+T_v^{loaded}+T_v^{unload}+T_v^{empty}+T_v^{queue}+T_v^{break/rest}
$$

각 항의 단위는 틱이며 동일 활동을 이중 합산하지 않도록 서로 배타적 상태 또는 명시적인 중첩표를 사용한다. 차량 29대의 전역 시간 총량 29H는 필요조건일 뿐 시간대·노선·도크별 병목을 보장하지 않는다.

EU Regulation (EC) No 561/2006, Articles 6–8, https://eur-lex.europa.eu/eli/reg/2006/561/oj/eng ; European Commission https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en . 기본 일반규칙 4.5h 연속 운전 뒤 45분 휴게, 통상 9h 일일 운전, 정규 11h 일일 휴식, 주간 56h 및 두 연속 주 90h 운전 한도를 기준으로 환산하면 각각 540, 90, 1,080, 1,320, 6,720, 10,800틱이다. 예외 및 분할 휴식, 주간 휴식 등 전체 법 조항을 이 여섯 숫자로 대체할 수 없다. 다른 국가 판에는 현지 법 및 기존 판 모델이 적용된다. 내부 코드가 법과 다른 부분은 기존 팔에서도 그대로 유지하고 별도 검수 사항으로 보고한다(법규를 무시해도 된다는 뜻은 아니다). https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md

### 5.5 BOM이 완성될 때만 얻는 효과

$$
K_a(t)=\min_{i:\beta_{ai}>0}\lfloor I_{ai}^{usable}(t)/\beta_{ai}\rfloor .
$$

I=조립처의 승인된 가용 재고 [부품 개], \beta=완제품 한 개당 소요 부품 개수, K=생산할 수 있는 완제품 개수. K≥b이고 설비가 비었으며 수요가 있을 때 조립 배치 b 착수. 조립에 필요한 수량은 부분마다 따로 맞추며 다른 부품이 아직 부족하면 먼저 온 부품만으로 정지 시간을 줄이지 못한다.

$$
\delta_i(t)=\max(0,\beta_{ai}b-I_{ai}^{usable}(t)),\quad
q^{need}_i=m_i\lceil\delta_i/m_i\rceil.
$$

q_need는 현재 한 배치를 시작하기 위한 포장 단위 반올림 예시이지 수요 변경 허가가 아니다. q_need만큼 준비하더라도 나머지 부모 주문 잔량, 기존 계약, 차량 적재를 위반하면 안 된다. 수량 보존은 다음 식의 모든 항을 같은 물리 단위로 기록한다.

$$
I_{pi}(t+1)=I_{pi}(t)+Y_{pi}(t)+U_{pi}(t)-X_{pi}(t)-\sum_a\beta_{ai}b_aN_a^{start}(t)-W_{pi}(t).
$$

Y=양품 생산 입고, U=입고 승인, X=상차 인계, W=기타 인출, N_start=해당 틱 착수 배치 수. 생산 전 재고의 감소, 수송 중 재고, 폐기 등은 네트워크 보존에서 함께 검사한다. 같은 공장·품목의 재고 풀 모델을 유지하며 물리적 추적이 없는 상태에서 특정 주문에 물리 로트가 귀속되었다고 주장하지 않는다. 근거: 기존 실제 BOM 조건 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 5.6 장부와 손익분기

현 장부의 표기(원 코드 의미가 우선):

$$
J=J_{stop}+J_{late}+J_{truck}+J_{hold}+J_{other},
$$

$$
J_{stop}=\sum_p c^s_p\sum_{t=0}^{H-1}1[\text{원래 정지 조건}],\quad
J_{late}=\sum_{j:\ C_j\le H}c^l_jQ_j\max(0,C_j-d_j).
$$

c^s=G/(공장·틱), c^l=G/(개·틱), Q=부모 작지 수량. J_truck에는 기존 임금·감가·연료·마모 등이 들어간다. 실제 항목 구분을 유지하며 새로운 취급비 항을 무단 추가하거나 이미 반영된 임금을 두 번 계산하지 않는다. 셋업 시간으로 기계가 정지할 경우 현 장부 내 처리되는 부분과 상류 생산 능력 감소를 구분한다. 새로운 검사/포장 비용 단가를 넣는 것은 명시적 대안 장부에서만 한다.

정지 절감 S=J_stop^F−J_stop^I, 지각 절감 L=J_late^F−J_late^I, 증분 운송·재고·기타 비용 D=ΔJ_truck+ΔJ_hold+ΔJ_other이면 경제적 필요조건:

$$
S+L>D,\quad \mu_{up}^I\ge\mu_{up}^F
$$

및 기존 판정 계약의 OTIF·법·blocked·수량 제약 충족. 다른 노선 정지와 지각은 반드시 S,L의 전체 네트워크 합에 포함한다. 추가 차량시간의 기회비용을 추정해 후보 순위에 쓸 수는 있으나 이미 그 시간 때문에 생긴 실제 지각과 정지를 원 장부에서 이중 계산하지 않는다.

수치 손익분기 예(§6 합성 단가 사용, 실측 아님): 왕복 운전 60틱, 0.5 G/운전틱, 회당 2 G이면 직접 증분 32 G. 정지 100 G/틱만 절약한다면 0.32틱, 이산 시간으로 최소 1틱 절감이 필요하다. 그러나 그 편이 다른 120개 주문을 30틱 늦춰 기존 장부가 5 G/(개·틱)라면 추가 지각비 18,000 G. 120틱 정지를 아낀 12,000 G로는 상쇄 불가하고 다른 항 변화가 0이라도 (18,000+32)/100=180.32틱, 최소 181틱 절감이 필요하다. 이 예시의 요율·비용은 연구자가 선택한 합성 단가이다. 실제 OEM 임금·연료·차량의 한계 비용 및 이 임계값: not found.

내부 보고의 2.16 G/트럭틱은 29→40대 평균 회피 비용으로 기록된 값이며 29대 지점의 순간 그림자가격은 아니다. 추가 운송을 자동 정당화할 단가로 사용하지 않는다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-backward-graph-20261127.md

유한 지평에서 미종료 지각 작지 비용이 0인 의심 결함은 원 장부와 별도의 진단으로 다음을 함께 제시한다.

$$
J_{open,accrued}(H)=\sum_{j:C_j>H\ \text{또는 미완료}}c^l_jQ_j\max(0,H-d_j).
$$

이는 H까지 이미 발생한 지각의 진단 하한(부모 주문 전량 기준의 기존 단가 관례)이며 완료 시점까지의 진짜 미래 비용은 아니다. 기존 평가 장부 변경은 승인된 별도 실험만. 내부 근거 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

## 6. 독립 실행 — 정기 픽업/합적이 있는 작은 네트워크와 29대 합성망

### 6.1 실험 경계와 고정 조건

기존 보고서의 합성망과 다른 점: 이미 완성된 물량이라도 정기 픽업 간격 W에 맞춰 공개 후보를 배차하며, 같은 조립처로 향하는 A/B를 함께 적재할 수 있다. 29대 합성망은 36개 조립처가 동일 차량 pool을 경쟁한다. 동일 목적지의 두 품목은 한 상차 거점에 있다고 가정한다. 원래 판의 실제 다중 상차 경로는 복제하지 않는다.

**이번 독립 모형은 실제 EU-LEIPZIG가 아니다.** 공개 OEM 숫자를 흉내 내기 위해 요율·경로·수요를 추정하지 않았다. 다음은 전부 실험 가정이다. 소형망과 합성망 각각에서 기준 팔 대비 수요·수량·납기·트럭·장부·시간표를 고정했다. 합성 SKU는 부분 납품이 사전 승인된 것으로 선언했다. 승인되지 않은 경우에는 full gate 및 계약을 그대로 사용해야 한다.

| 입력 | 소형망 | 29대 공유 합성망 |
|---|---:|---:|
| H, 틱 | 1,440 | 24,780 |
| 차량 수 | 1 | 29 |
| 조립처 수 | 1 | 36 |
| 작지 공개 | day 0 시작 | day 0,1,2,3,4,7,8의 각 시작 |
| 부모 작지 개수 | 1 | 252 |
| 부모 작지 크기 | 120 | 120 (총 30,240 완제품 개) |
| BOM | A=1, B=1 | 동일 |
| 공정 로트 A·B | 각각 120 | 동일 |
| 최초 셋업 A/B | 12 / 8틱 | 동일 |
| 단위 가공 A/B | 2 / 1틱/개 | 동일 |
| 추가 기계 점유 h | 0,6틱/추가 소로트 | 동일 |
| 승인 포장 가정 | 20개/용기 | 동일 |
| q 후보 | 120,60,40,20 | 동일 |
| 조립 배치/시간 | 20개/40틱 | 동일 |
| 부모 작지 납기 | 공개+600틱 | 동일 |
| 트럭 적재 한도 | A+B 합계 240개 | 동일 (동일 크기·무게 단위라는 가정) |
| 편도 L | 30,90,180틱 | 동일 |
| 픽업 주기 W | 60,120,240틱 및 480틱 반증 | 동일 |
| 상하차 | 6틱+6틱 | 동일 |
| 차량 복귀 | 운송 후 공차 원거점 복귀 | 동일 |
| 초기 재고 | 0 | 0 |

1일 2,880틱. 운전자 1명/차량, 매 운행일 1,440틱의 고정 duty window(12h), 운행일 사이 최소 12h 휴식, day 5–6 비운행. 왕복 실제 운전 2L, 편 점유시간 2L+12. 운전 연속 한도 540, 하루 1,080틱; 필요한 경우 직전 편 종료 후 90틱 이상 무업무 구간에서 휴게가 확보된 차만 사용. 주간 5일/2일 근무이므로 주간 운전 최대 45h/18h, 합계 최대 63h. day 4 duty 종료부터 day 7 시작은 60h. 이전 주·이후 주와 무관한 고정 실험 일정 및 휴게 조건 가정이다. 이 단순 모형은 타코그래프, 모든 법적 예외 및 작업시간·국경 법률의 완전 인증이 아니다. 법 기준 출처 https://eur-lex.europa.eu/eli/reg/2006/561/oj/eng . 실제 판에 이 단순 운전자 모델을 덮어쓰지 않는다.

모든 상류 입력 재료는 충분하고, 상류별 전용 기계가 있으며, 충분한 도크와 포장 승인 즉시 완료를 가정한다. 외부 공급사·공장간 이질 차량과 실제 payload(kg, m³, 축중), 다중 상차 구간, 예약 컷오프/실제 품질 hold는 미모형. 포장 단위 20은 실제 KLT 입수량을 추정한 것이 아니다. 정기 픽업 시각에 가용 차량 중 pending 수량이 많은 목적지를 먼저 선택하고 같은 목적지의 A/B를 가능한 한 쌍으로 합적한다. 남는 공간에는 한 품목의 승인 물량을 싣는다. 차량 한 대는 한 편에 한 조립처를 방문한다. 임의 화물 포기 없음; 미완료는 H에 남아 기록.

합성 장부:

$$
J=100\,T_{stop}+5\sum_{closed}120\max(0,C-d)+0.5FH+0.5T_{drive}+2N_{trip}+0.02A_{stock}.
$$

F=차량 수, H=틱, T_drive=총 운전틱, N_trip=실제 편수, A_stock=상류 및 조립 재고의 시간적분 [개·틱]. 0.5FH는 고정 임금/감가 proxy, 0.5T_drive는 주행 비용 proxy, 2N_trip는 회당 비용 proxy, 0.02는 재고 단가 proxy. 상류 자재 부족 정지는 합성 입력상 0이며 조립의 정지만 발생한다. 원 장부 구조와 종료 지각 규칙을 따라가지만 실제 판의 단가·각 비용 항목·운전자/화물·초기 재고를 복제한 것은 아니다. 수송 중 재고비는 이번 합성 장부에서 0으로 고정했다. 실제 비교에서는 기존 항목을 그대로 보존한다. 각 경우 같은 수요·법적 제약·단가를 고정한다.

코드는 Python으로 실제 실행했다. 각 판 규모에서 L×W 9개 조건, 조건당 q120/h0 및 q60/40/20 각각 h0·h6 = 63개 실행, 합계 126개 기본 실행 결과. 별도의 W480와 같은 물리 완료의 full gate 대조도 실행했다. 결정론적이며 무작위성·신뢰구간은 없다. 실제 paired seed 측정값으로 해석하지 않는다. 아래 표의 출처는 본 보고서 §7의 직접 실행 코드와 명시된 가정이며 외부 출판물 수치가 아니다.

### 6.2 h=0 기본 스윕 — Δ 총비용 G (부분 공개−기준)

표의 기준은 같은 L,W에서 q120 전체 공개. 음수는 합성 장부 절감이다. q120은 물리적으로 한 로트이므로 gate 선택이 동일하다.

| L/W [틱] | 소형 기준 J | q60 ΔJ | q40 ΔJ | q20 ΔJ |
|---|---:|---:|---:|---:|
| 30/60 | 36,021 | -6,040 | -12,256 | -16,440 |
| 30/120 | 67,509 | -37,528 | -41,840 | -45,832 |
| 30/240 | 152,085 | -84,648 | -112,736 | -117,960 |
| 90/60 | 151,917 | -42,072 | -84,288 | -112,568 |
| 90/120 | 194,205 | -84,360 | -140,928 | -140,856 |
| 90/240 | 194,205 | -84,648 | -112,736 | -140,760 |
| 180/60 | 384,249 | -42,072 | -84,288 | -112,760 |
| 180/120 | 426,537 | -84,360 | -141,312 | -141,240 |
| 180/240 | 426,537 | -85,224 | -113,504 | -141,720 |

| L/W [틱] | 29대 기준 J | q60 ΔJ | q40 ΔJ | q20 ΔJ |
|---|---:|---:|---:|---:|
| 30/60 | 12,868,568 | -1,450,736 | -5,690,608 | -6,541,136 |
| 30/120 | 21,332,744 | -9,914,912 | -13,609,904 | -14,477,120 |
| 30/240 | 46,790,120 | -17,201,184 | -22,908,928 | -25,092,480 |
| 90/60 | 46,744,844 | -10,602,144 | -21,240,576 | -26,987,296 |
| 90/120 | 57,401,420 | -21,258,720 | -32,757,312 | -32,739,168 |
| 90/240 | 57,401,420 | -17,201,184 | -22,908,928 | -28,603,680 |
| 180/60 | 157,723,563 | -7,640,421 | -65,387,593 | -71,182,697 |
| 180/120 | 165,419,979 | -15,336,837 | -25,356,441 | -25,338,818 |
| 180/240 | 165,419,979 | -14,970,161 | -19,937,366 | -24,893,148 |

단순 비용표만 보면 h=0의 기본 격자에서 모든 작은 q가 유리하다. 그러나 이는 **실험 설계가 명시적으로 정기편 대기와 높은 정지/지각 단가를 둔 합성 시나리오**이므로 일반성 증거가 아니다. 특히 일부 대조에서는 조립처 완료가 지평 뒤로 밀리는 문제가 있다. 다음 표를 함께 봐야 한다.

### 6.3 finite transport — 29대가 경쟁할 때 비용과 정시율은 분리된다

L=30, W=60, h=0 조건의 상세 출력. 정시는 부모 작지 252개를 분모로 한 정시 건수다. 적재율은 합성 단위의 전체 적재량/(240×운송 편수), 실제 차량 kg 적재율 아님.

| q | 정지 공장틱 | 지각비 G | 운송 편수 | 적재율 | 완료/정시 | 총 J G | 운송 점유 트럭틱 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 120 | 92,064 | 2,998,800 | 455 | 0.554 | 252/203 | 12,868,568 | 32,760 |
| 60 | 82,824 | 2,469,600 | 658 | 0.383 | 252/154 | 11,417,832 | 47,376 |
| 40 | 65,744 | 0 | 658 | 0.383 | 252/252 | 7,177,960 | 47,376 |
| 20 | 57,624 | 0 | 658 | 0.383 | 252/252 | 6,327,432 | 47,376 |

q60은 기준보다 정지와 지각비, 총비용을 줄였지만 정시율은 203/252=80.56%에서 154/252=61.11%로 약 19.44%p 하락. 203편 추가, 점유 14,616트럭틱 증가. 비용 하나만 기준이면 채택할 수 있는 결과가 되지만 기존 OTIF 제약을 유지한다면 불합격 또는 판정 계약에 따른 보류이다. q40·20은 같은 합성 설정에서 개선되었다. q를 더 작게 하는 것이 단조로운 개선을 보장하지 않는다. 같은 29대, 같은 수요, 같은 정기편을 공유하기 때문에 물량 우선순위와 출고 위상 차이가 발생한다.

장거리 조건 L=180, W=60에서는 q120 및 q60의 완료 작지가 245/252, q40과 q20은 252/252이다. L=180, W=120 또는 240에서는 모든 기본 q가 245/252 완료이며 정시 0건. 낮은 비용만으로 이 조건을 통과시키지 않는다. 미완료가 존재하는 판은 원 장부의 미종료 지각 누락도 검사해야 한다.

### 6.4 같은 슬롯 반례 — release를 앞당겨도 운송 이득이 0

L=30, W=480틱(4h), h=0. same physical split gate 대조를 실행했다.

| 판 | q / gate | 정지 공장틱 | 편수 | 완료/정시 | 총 J |
|---|---|---:|---:|---:|---:|
| 소형 | 120 / full | 522 | 1 | 1/0 | 152,053 |
| 소형 | 20 / full | 522 | 1 | 1/0 | 152,413 |
| 소형 | 20 / immediate | 522 | 1 | 1/0 | 152,413 |
| 29대 | 120 / full | 155,064 | 252 | 252/0 | 55,072,072 |
| 29대 | 20 / full | 155,064 | 252 | 252/0 | 55,162,792 |
| 29대 | 20 / immediate | 155,064 | 252 | 252/0 | 55,162,792 |

q20의 same-physical full vs immediate가 정확히 동일: 픽업 슬롯 이전에 모든 물량이 끝나므로 조기 공개로 실제 공급이 빨라지지 않았다. q120과 비교하면 q20은 앞서 완료한 상류 재고 적분이 커져 소형 +360 G, 공유망 +90,720 G. 이 차이는 모형이 부분 물리 완료 시점에 재고 보유를 기록하고 unsplit은 전량 완료에 기록하기 때문이다. **원 엔진에서 실제로 부분 완성품을 재고가 아닌 WIP로 부과하는 방식이라면 이 비용 차이를 그대로 쓰면 안 된다.** gate만의 순효과는 두 경우 0이다. 따라서 무조건 조기 공개가 조립 정지를 줄인다는 가설을 반증했다. 현장 정기 픽업/마감 조건에 해당하는 중요한 반례다.

### 6.5 상류 능력 저하 반례 — 비용이 좋아도 기각

L=30,W=60, q20, h=6의 상세 gate 대조:

| 판 | 비교 | 정지 공장틱 | 완료/정시 | J G |
|---|---|---:|---:|---:|
| 소형 | full gate | 342 | 1/1 | 36,309 |
| 소형 | immediate | 222 | 1/1 | 23,605 |
| 29대 | full gate | 92,064 | 252/203 | 12,941,144 |
| 29대 | immediate | 65,744 | 252/252 | 7,143,912 |

단, A 캠페인은 q120 기준 s+pQ=252틱에서 q20/h6일 때 282틱으로 증가. B는 128→158틱. 명목 능력 비율은 각각 252/282=89.36%, 128/158=81.01%, 즉 약 10.64%, 18.99% 감소한다. 따라서 실제로 기계가 추가 h만큼 점유된다면 본 과제의 엄격한 상류 능력 조건에 의해 기각한다. 같은 이유로 h6의 모든 분할 q<120은 이 단순 모형에서 처리능력 감소가 있다. 여유 설비 덕에 총 생산량이 그대로인 것만으로 능력 저하가 없다고 판정하지 않는다. h가 독립 검사·포장 자원의 작업이고 기계가 정지하지 않는 경우는 별도 자원 모형에서 h_machine=0으로 검증해야 한다.

### 6.6 실험 판정

- 존재성: 합성망에서 양품 공개와 정기편 합적의 결합으로 조립 재료 부족 정지를 줄일 수 있다.
- 반증 1: 같은 정기편에 실리는 경우 효과 0; 물리 완료 시점에 재고비가 다르면 총비용은 오히려 증가할 수 있음.
- 반증 2: 유한 차량 경쟁으로 비용 감소와 정시율 악화가 동시에 발생.
- 반증 3: 추가 취급이 기계를 점유하면 정지비 절약이 있더라도 상류 능력 조건 불합격.
- 비단조성: 작은 q가 항상 큰 q보다 나은 것은 아님. 정기편 간격과 시간 위상, 다른 부품의 동시 필요성, 합적 및 고객 승인 조건에 의존한다.
- 실제 29대 판에서 확인한 것은 아님. 독립 결정론적 모형은 작지 수량·차량 제약·단가를 고정했지만 실제 노선·입력·법 구현·도크·외부 수요를 복원하지 못했다. 실제 paired seed·장부 효과: not found.

## 7. 재현 코드 — 위 합성 스윕을 실행한 독립 Python

외부 패키지 불필요. 코드의 cap은 가상 균질 단위이고 실제 kg/축중 검증을 뜻하지 않는다. vehicles는 매 운행일 고정 휴식 계획에서 시작한다. 도크 경쟁 없음, 예약 컷오프 0, 고객이 부분 납품을 허용한다고 가정. 한 운송 편은 전체 왕복을 H 및 duty 안에 마쳐야 배차한다. 마지막 부분의 조립이 H 이후에 끝나면 미완료로 남는다. pending에 쌓인 수량을 폐기하지 않는다. assert는 적재 단위와 일부 물질수지/재고 비음성을 검사한다. 기존 엔진에 사용할 코드가 아니라 연구 실험의 재현 코드이다.

~~~python
from collections import defaultdict

H = 24780
DAY = 2880
DAYS = (0, 1, 2, 3, 4, 7, 8)
Q, B, CAP, P = 120, 20, 240, 40

def run(N, F, days, H, q, h, L, W, gate):
    prod = defaultdict(list)
    ready = defaultdict(list)
    deliveries = defaultdict(list)
    picks = defaultdict(list)
    for d in days:
        for j in range(N):
            for i, (s, p) in enumerate(((12, 2), (8, 1))):
                cs = [d*DAY+s+(k+1)*q*p+k*h for k in range(Q//q)]
                for c in cs:
                    prod[j,i].append((c,q))
                    ready[j,i].append((cs[-1] if gate else c,q))

    pending, ptr = defaultdict(int), defaultdict(int)
    trips = drive = busy = missed = payload = 0
    for d in days:
        # (free time, daily driving, continuous driving)
        vs = [(d*DAY, 0, 0)] * F
        for t in range(d*DAY, d*DAY+1440, W):
            if t >= H:
                break
            for key, es in ready.items():
                while ptr[key] < len(es) and es[ptr[key]][0] <= t:
                    pending[key] += es[ptr[key]][1]
                    ptr[key] += 1
            eligible = []
            for v, (e, dd, cc) in enumerate(vs):
                if (e <= t and dd+2*L <= 1080
                        and t+2*L+12 <= min(d*DAY+1440,H)):
                    if cc+2*L <= 540:
                        eligible.append((v,dd,cc))
                    elif t-e >= 90:
                        eligible.append((v,dd,0))
            # Largest pending quantity first, then destination ID.
            lanes = sorted(
                (j for j in range(N) if pending[j,0]+pending[j,1] > 0),
                key=lambda j: (-(pending[j,0]+pending[j,1]),j))
            missed += max(0,len(lanes)-len(eligible))
            for j, (v,dd,cc) in zip(lanes,eligible):
                a,b = pending[j,0],pending[j,1]
                pair = min(a,b,CAP//2)
                z = [pair,pair]
                left = CAP-2*pair
                for i,u in enumerate((a,b)):
                    take = min(u-z[i],left)
                    z[i] += take
                    left -= take
                assert sum(z) <= CAP and all(x%20 == 0 for x in z)
                for i,x in enumerate(z):
                    if x:
                        pending[j,i] -= x
                        picks[j,i].append((t+6,x))
                        deliveries[j,i].append((t+L+12,x))
                vs[v] = (t+2*L+12,dd+2*L,cc+2*L)
                trips += 1
                drive += 2*L
                busy += 2*L+12
                payload += sum(z)

    idle = late = done = ot = hold = 0
    produced = consumed = delivered = last = 0
    for j in range(N):
        cursor = 0
        av, ix = [0,0], [0,0]
        es = [deliveries[j,i] for i in range(2)]
        cons = defaultdict(list)
        for d in days:
            t,n = max(cursor,d*DAY),0
            while t < H and n < Q:
                for i in range(2):
                    while ix[i] < len(es[i]) and es[i][ix[i]][0] <= t:
                        av[i] += es[i][ix[i]][1]
                        ix[i] += 1
                if min(av) >= B:
                    for i in range(2):
                        av[i] -= B
                        cons[i].append((t,B))
                    n += B
                    t += P
                else:
                    nxt = min([H]+[es[i][ix[i]][0] for i in range(2)
                                  if ix[i] < len(es[i])])
                    assert nxt > t
                    idle += nxt-t
                    t = nxt
            cursor = t
            if n == Q and t <= H:
                done += 1
                ot += t <= d*DAY+600
                late += max(0,t-(d*DAY+600))*Q*5
                last = max(last,t)
        for i in range(2):
            ar = lambda e: sum(x*max(0,H-t) for t,x in e)
            hs = ar(prod[j,i])-ar(picks[j,i])
            hd = ar(deliveries[j,i])-ar(cons[i])
            assert hs >= 0 and hd >= 0
            hold += hs+hd
            produced += sum(x for t,x in prod[j,i] if t <= H)
            consumed += sum(x for t,x in cons[i])
            delivered += sum(x for t,x in deliveries[j,i] if t <= H)
    assert consumed <= delivered <= produced
    own = F*H*.5+drive*.5+trips*2
    total = 100*idle+late+own+.02*hold
    return (idle,late,trips,round(payload/(CAP*trips),3) if trips else 0,
            done,ot,round(total),busy,missed,produced-consumed,last)

for name,N,F,days,T in (
    ("small",1,1,(0,),1440),
    ("29synthetic",36,29,DAYS,H),
):
    print(name)
    # Results: idle, late, trips, fill, done, OT, total,
    # occupied, missed-window lane count, remaining units,
    # last closed tick, delta total, delta idle.
    for L in (30,90,180):
        for W in (60,120,240):
            base = run(N,F,days,T,120,0,L,W,True)
            for q in (120,60,40,20):
                for h in (0,6):
                    if q == 120 and h:
                        continue
                    x = run(N,F,days,T,q,h,L,W,False)
                    print(L,W,q,h,*x,x[6]-base[6],x[0]-base[0])
    for q,h,L,W,gate in (
        (120,0,30,480,True),
        (20,0,30,480,True),
        (20,0,30,480,False),
        (20,6,30,60,True),
        (20,6,30,60,False),
    ):
        print("gate",q,h,L,W,gate,run(N,F,days,T,q,h,L,W,gate))
~~~

위에서 missed는 각 정기 슬롯에서 가용 운송 차수보다 후보 목적지가 많은 횟수의 누적 초과분이지 누락 납품 건수나 고유 미배송 주문 건수가 아니다. remaining은 생산−조립 소비 부품의 합이다. Cmax 대용으로 마지막 완료 시각을 반환하지만 미완료가 하나라도 있을 때 전체 makespan을 의미하지 않는다. 코드의 보존 assert는 집계 검증이며 원래 판에서는 SKU별 각 사건의 보존·음수 금지·차량별 상태까지 강화해야 한다.

## 8. 공개 데이터와 solver/simulation 코드 — 현장 적용 전 독립 검증

기존 보고서의 ScheduleOpt/ALSP/FJS는 재소개하지 않고 보완 자료 위주로 선정했다. 공개 인스턴스는 실제 OEM 납품 계약이나 법적 도로 운송 데이터가 아니므로 별도의 층을 시험하는 데만 사용한다.

| 공개 자원 / 저자·연도 | 확인한 내용 | 적용 범위와 제한 |
|---|---|---|
| Reijnen, van Straaten, Bukhsh, Zhang, 2023, arXiv:2308.12794, Job Shop Scheduling Benchmark: Environments and Instances | TU/e 저장소의 data/fajsp 디렉터리를 GitHub API로 확인. 공개 인스턴스 및 scheduling 코드. https://arxiv.org/abs/2308.12794 ; https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances ; https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances/tree/main/data/fajsp | 유연 조립 선행 관계 및 machine assignment 테스트. 실제 도로 수송·콜오프·운전자 법·부분 포장 조건 포함 여부는 not found |
| Yunusoğlu & Yıldız, 2023, Journal of Industrial and Production Engineering 연구의 공개 데이터 | 논문 DOI 및 데이터 저장소 DOI 확인. https://doi.org/10.1080/23302674.2023.2221072 ; https://doi.org/10.17632/bp9yrg9bkj.1 | 기존 보고서 논문을 실제 공개 자료 찾기 관점에서 보완. 데이터 전체 다운로드 및 독립 solver 실행은 이번 범위 밖 |
| Leon Lan & Joost Berkhout, 2025, PyJobShop: Python library for constraint programming scheduling, arXiv:2502.13483 | 공개 Python 라이브러리, 선행관계·설비·셋업 및 스케줄링 제약 지원. https://arxiv.org/abs/2502.13483 ; https://github.com/PyJobShop/PyJobShop ; https://pyjobshop.org/stable/ | 상류·조립 선행의 해 검증용. 자동으로 OEM 품질 승인·화물 추적이나 EU 운전시간을 구현하는 것은 아님 |
| Google OR-Tools, 공식 routing/VRPTW 문서 | 차량 용량, 시간창의 라우팅 예제. https://developers.google.com/optimization/routing/vrptw ; https://developers.google.com/optimization/routing | 동일 외부 수요에서 가능한 운송 편을 확인할 보조 solver. 선택 방문/누락 페널티를 이용해 수요를 버리는 옵션은 금지; 실제 법 제약과 차량 활동 필요 |
| 이번 독립 DES | §7, 표준 라이브러리만 사용한 정기 픽업 모델 | 현장형 반례 재현. 원 엔진 검증 아님 |

이 조합으로 먼저 ① 조립 DAG, ② 기계 점유와 허용 q, ③ 고객 납품 시간창과 운송 합적, ④ 원 DES의 정책·장부 순서로 각기 독립 검증한다. 생산 solver가 준 최적 makespan을 전체 법적 도로망에서 달성할 수 있다고 가정하지 않는다. 실제 공개 자동차 공장·트럭·품질·주문·출고 이벤트가 모두 연결된 동일 형식의 벤치마크: not found. 본 보고서에서 외부 벤치마크 solver를 실제 실행한 결과: not found.

## 9. 실제 29대 판에 적용하기 위한 현장형 시험 및 반증 계약

### 9.1 원래 자료와 의사결정 제약

프로젝트 내부 자료(잠정): 한 판 H=24,780틱, 차량 29대, 15 seed 짝의 복귀 선택 실험에서 가용 차량 0대의 틱 비율 약 90%, 빈 복귀 24.56%p 제거 후에도 거의 변하지 않았음. 정시율 +3.06%p, 비용 방향 미상. 도크 대기 증가. 복귀 선택 레버 기본값은 현행 복귀 유지로 결정된 상태. 원시 데이터 일부는 사용자의 Mac/SSD에만 있다고 체크리스트에 기록되어 있음. 전체 판 약 54초/회, 비용 효과의 분산이 커서 더 많은 짝이 필요할 수 있다는 내부 추정이 있다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md

위 내부 수치를 실험으로 재현하지 않았다. GitHub 저장소 master의 기존 X011 보고서와 공개된 내부 요약, 체크리스트를 확인했으나 실제 실행 가능한 판·원시 시드·기준판 해시·품목별 승인 집합·법 규칙 전체·비용 및 정시율 계약 원문은 not found. 실제 판 전체 스윕은 수행하지 않았다. 기존 보고서에서도 이 한계를 명시한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X011/webgpt.md

따라서 본 절은 **실제 실행 계획**이며 실행된 §6과 분리한다. 이 커밋에서는 엔진/기준판/다른 파일을 바꾸지 않는다.

### 9.2 추가할 현장 계측(행동 변경 없음)

| 자료 | 실측해야 하는 필드 | 이유 |
|---|---|---|
| 생산 공정 | 원 생산 로트/작지 ID, 품목, 공정/설비, 가공 시작/부분 종료, 물리 종료, 셋업/분리 점유, 처리량, reject | 실제 분할이 기계 점유에 영향을 주는지 |
| 품질·포장 | 검사 완료/보류/승인 시각, 승인 q, 용기 규격 m_i, HU, 무게·부피·슬롯, 혼합 허용, 회수 용기 | 유효 q와 출고 가능량 |
| 고객 콜오프 | 원 요청 ID, SKU, 원 수량/납기, Incoterm, 약정 장소/시간창, 부분/조기 납품 승인 | 실제 split을 허용하는지 |
| 출고/수송 | release, 예약/취소, 계획 cutoff, 픽업·적재·ASN·도착·입고 승인, 편 ID, 정기편 ID, 실제 포장 조합 | 조기 공개가 실제 운송을 앞당기는지 |
| 차량 | truckId, driverId(구현 범위 내), 노선/구간, 공차/적재 주행, 도크/대기, 휴게/휴식, 차량 구간 적재량 | 추가 편이 기존 업무를 밀어내는지 |
| 조립 | 부족 BOM 품목 전체, 최초 BOM 충족틱, 배치 착수/완료, 부모 작지 닫힘, 미완료 잔량 | 먼저 온 부분이 실제 정지를 막았는지 |

내부 계측 변경이 기준판 해시를 깨지 않도록 별도 관측 출력을 사용한다는 기존 결정 보존. 실제 로트 추적이 없는 재고에 새 HU ID를 곧바로 물리적 인과 사실로 주장하지 않고 수량 배분 또는 관측 사건으로 표시. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md . 표의 외부 근거: VDA 4994 https://www.vda.de/en/news/publications/publication/vda-4994---global-transport-label-v2.0-2023-07--replaces-vda-4902- ; Odette https://www.odette.org/resources/track-and-trace ; ZF https://strapi.zf-lifetec.com/uploads/Global_Logistics_Directive_2022_20250319_bd52a76bbf.pdf .

### 9.3 실험 팔 — 무엇을 유지하고 무엇만 바꾸는가

| 팔 | 공정 | 물류 가용화 | 운송·납품 |
|---|---|---|---|
| A, sealed baseline | 현행 생산 로트/작지 | 현행 | 기존 배차/빈 복귀/법/장부 |
| A2, 물리 대조 | 동일한 Q 안에 승인된 q 완료 사건과 측정 h | 전체 gate | 기존 배차 및 계약 |
| B1, 가용화만 | A2와 동일 | 승인된 부분부터 후보 공개 | 기존 운송편/계약/우선순위 그대로 |
| B2, 합적 실험 | A2와 동일 | B1과 동일 | 허용된 정기편 및 같은 목적지 합적을 별도 정책으로 시험 |
| B3, 급행 반증 | A2와 동일 | B1과 동일 | 승인되고 법적으로 가능한 범위에서 부분마다 추가 편을 우선 요청; 자원 부족이면 실제 지연. 계약 위반 불허 |
| C, 공정 분할 | 실제 생산 캠페인/셋업 변경 | 별도 | 기존 및 별도 실험 계약. B1에 몰래 포함하지 않음 |

실험 전 원래 baseline에서 정기편이 없는 경우 W를 새로 강제하는 것은 B2의 별도 정책이며 B1의 gate-only 변경에 넣지 않는다. 실제 판의 기존 배차가 합적을 이미 한다면 B1은 그대로 사용하고 B2는 합적 후보 공개의 다른 계약으로 명시한다.

A→A2는 물리 분리의 시간·보유 비용, A2→B1은 release의 순효과, B1→B2는 합적 정책의 차이, B3는 추가 급행편의 외부효과를 보여준다. 원래 공급사와 조립 수요, 납기, 작지 개수, 초기 재고, 차량 수, 품목/BOM, 비용률, 법적 게이트는 모든 팔에서 고정한다.

### 9.4 스윕 후보의 생성과 실행

실제 q 후보는 승인된 집합에서만 만든다.

$$
\mathcal Q_i^{feasible}=\{q: q\in m_i\mathbb Z_{>0},\ 
q\le Q_i,\ q \text{ 독립 검사·출고 가능},\ 
q \text{ 승인 납품·차량 제약 충족}\}.
$$

여기에 남는 총량의 합이 Q가 되는 조합만 사용한다. 포장 단위 20, q120/60/40/20 같은 §6 수치는 합성 실험에만 유효하며 실제 OEM 설정으로 복사하지 않는다. 다음 스윕 표에서 실측/승인 데이터가 없는 축은 not found로 표시하고 실제 팔 실행 금지.

| 축 | 작은 망 | 실제 29대 판에서의 생성 규칙 |
|---|---|---|
| q | 120,60,40,20 (가정) | 승인된 q 집합, full lot 대조 포함 |
| 기계 분리 추가 h | 0,6틱 (가정) | 실제 기계 점유 계측의 하한/중앙/상한; 0은 독립 처리 입증 시만 |
| 포장/검사 자원 | 즉시 승인 가정 | 자원별 실측 점유·큐·불가분 검사 배치 |
| 왕복·상하차 | L30/90/180; 상하차 6+6 (가정) | 원 판 도로·법·차량·도크 그대로; 측정된 시간 변동을 양 팔 동일하게 주입 |
| 정기편 | W60/120/240/480 (가정) | 실제 픽업·예약 마감/약정 창구; 신규 정기편은 독립 팔 |
| 계약 | 부분 승인 가정 | 고객 승인 없는 품목은 full gate 및 기존 납품 |
| 수요·차량·법·장부 | 각 합성망에서 고정 | H=24,780; 29대; 동일 seed·입력·원 장부·법 유지 |

1단계: 계측-only를 원 실행과 동일 seed로 대조해 원 장부/상태/수요가 같음을 검사한다. 2단계: 최소 네트워크에서 같은 슬롯, 한 부품만 부족, 추가 트럭 없음, 도크 부족, 휴게 때문에 픽업 놓침, 다른 목적지의 주문 밀림, 지평 종료 미완료를 재현한다. 3단계: 실제 판의 허용된 q 후보를 생성한다. 4단계: 탐색용 seed와 검증용 seed를 사전 분리한다. 외부 수요와 도로 난수는 가능한 경우 같은 키별 스트림 또는 고정 입력으로 묶는다. 같은 seed라도 코드 분기에서 난수 소비 순서가 바뀌는지를 검수한다. 검증은 전체 H 재실행. 기존 15짝 계약이 있는 경우 그것을 그대로 사용하고 필요한 추가 짝 수는 사전 계약으로 정한다. 기존 내부 50–70짝 추정은 현재 특정 변동에 관한 추정이며 이번 X011의 확정 표본수가 아니다.

### 9.5 측정·반증 기준

짝 s에 대해 원 장부의 기준 B와 후보 I의 차이:

$$
\Delta J_s=J_{I,s}-J_{B,s},\quad
\Delta O_s=OTIF_{I,s}-OTIF_{B,s},\quad
\Delta T_s=T_{stop,I,s}-T_{stop,B,s}.
$$

기존 계약의 분모·relative cost bound·OTIF margin 및 paired CI 방법을 그대로 사용한다. 정확한 수치 margin: not found. 선행 허용/수량 보존/법/품질/신규 blocked 등 hard gate는 별도 위반 카운트로 기록한다. 평균 비용으로 계약 위반을 상쇄하지 않는다.

**판정 체크리스트(제안, 기존 계약을 완화하지 않음):**

1. 외부 수요, 부모 작지 및 납기, BOM, 차량 수, 초기 상태 또는 비용률이 달라지면 비교 무효. 법적 위반, 무승인 부분/조기 납품, 수량 불일치, 초과 적재, 음수 재고, 신규 blocked 발생 시 기각.
2. A2→B1에서 승인된 q의 조기 공개가 실제 픽업/입고/BOM 최초 충족을 앞당기지 않으면 메커니즘 미확인. 더 많은 조기 공개만으로 성공 판정하지 않는다.
3. 원 장부의 전체 네트워크 정지·지각 절감이 추가 운송 및 재고 비용을 상쇄하지 못하면 기각. 다른 공장 지연까지 합친다.
4. 상류 유효 능력·부모 캠페인 시간·동일 수요에서 upstream 작지 처리와 정시 성능을 확인한다. 기계 점유가 늘어 능력이 저하된다면 과제의 엄격 조건에서 기각. 현재 여유가 크다는 이유로 무시하지 않는다.
5. 원 정시율의 비열등 및 원 비용 판정 계약을 모두 만족해야 한다. §6의 q60처럼 비용이 내려도 정시율이 악화되는 결과를 성공으로 간주하지 않는다.
6. H에서 미완료 부모 작지, 미납 수량, 수송 중 재고, 원 지각비 누락 진단을 함께 보고한다. 미종료가 늘어 낮아진 원 비용은 성과로 인정하지 않는다.
7. 새 정책을 도입하기 전 원 배차 정책으로 같은 수요를 처리하는 것이 가능한지, 승인 q가 어떤 기존 편을 대체하고 다른 어떤 편을 미루었는지 사건으로 연결한다. 증거가 부족하면 채택 보류.

기존 체크리스트가 계측과 실제 장부 차이 기반 배차 평가를 우선시한다는 점에 맞춘 제안이다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

## 10. 현장과 학계의 차이 및 최종 해석

| 학술 lot streaming에서 편리한 가정 | 현장 표준/벤더가 추가하는 구별 | TAKT의 대응 |
|---|---|---|
| 공정 완료 즉시 다음 작업 시작 가능 | 품질·포장 및 수령 승인이 필요할 수 있음 | C와 R을 분리 |
| 소로트마다 이송 | 같은 목적지의 승인 화물을 함께 보내는 운송 요구가 존재 | 소로트/편의 many-to-many 배정 |
| q는 연속값 또는 자유 정수 | 승인 포장 정수배, 혼합 제한, 납품 요청 | 승인 집합만 스윕 |
| 이송시간은 고정, 항상 사용 가능 | 예약 마감·정기 픽업·운전자·도크·법·차량 자원 | slot과 activity interval 제약 |
| 평균 makespan 최소 | 고객 납품 정확도, 정시율, 기존 원가, 실물 예외 | 원 장부 및 원 분모 유지, 외부 KPI 보조 |
| 생산 및 수송 스케줄 함께 최적화 | ERP의 공정 중첩과 TMS의 차량 편성은 다른 인터페이스 | 원천 데이터와 사건 ID로 연결 |

근거: SAP https://help.sap.com/docs/SAP_ERP/11d857142dba4f27bfbe3c7ce446444b/3586b6535fe6b74ce10000000a174cb4.html ; Oracle https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/fapsu/minimum-transfer-quantity.html ; Bosch https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf ; ZF https://strapi.zf-lifetec.com/uploads/Global_Logistics_Directive_2022_20250319_bd52a76bbf.pdf ; Odette/AIAG https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; 유한 수송 연구 https://doi.org/10.1016/j.cie.2024.110790 .

정립된 것은 ERP의 이송량/작업 중첩 기능, 표준의 식별·통지, 고객 지침의 합적 및 납품 조건이 실제로 존재한다는 점이다. 조건부 운영 성과(합적 비용 절감 등)에는 실제 자료가 있지만, 분할만의 독립 효과와 최적 q는 검증되지 않았다. 업체 지침은 해당 공급계약의 적용을 확인해야 하며 모든 자동차 회사에 똑같이 적용되는 국제법이 아니다.

**not found 목록:** 실제 5개 OEM 판의 SKU별 공정 로트 및 허용 HU 입수, 승인 검사 배치 및 시간, 고객 계약상 부분 납품 허용 집합, 현지 실제 차량 payload·차종·도크·시간창, 실제 X011 짝 실행 데이터·비용률·판정 margin, 유한 자동차 운송과 분할을 동시에 관측한 동일 수요 정지비 사례, 지정 seed 논문 전체 원표, 실제 29대 판의 개선량. 이 보고서는 발견하지 못한 자료를 유사 공장의 규모나 벤더 홍보 수치로 대체하지 않았다. PDF 전문/페이지 이미지 일부와 SAP 직접 렌더링 접근이 제한되었다. 본문·검색 색인·공개 초록으로 확인한 범위만 기록했다. 공개 코드 저장소 존재를 확인했지만 해당 외부 solver를 실행하지는 않았다.

**채택 판정:** 실제 29대 판에서의 채택은 보류. 다음 단계는 기존 계측에 출고 가능 단위와 계약 승인, 정기 픽업 슬롯, 추가 편으로 밀려난 화물을 넣고, 동일 물리 분할의 full-gate/immediate-gate 짝을 시험하는 것이다. 이번 직접 스윕은 독립된 29대 합성망이며 실제 정책 개선률의 예측치가 아니다. h>0으로 상류 능력이 줄어드는 분할과 실제 공급을 앞당기지 못하는 분할을 우선 걸러낸다.

## 11. 이번 관점이 우리 사례에서 바꾸는 것 → 근거 URL

| 권고 | 직접 지지하는 출처 |
|---|---|
| 생산 캠페인, 승인된 공정 이송량, 포장 HU, 고객 납품, 실제 차량 편을 별개로 유지 | Oracle https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/fapsu/minimum-transfer-quantity.html ; SAP https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/5d2cfb81c2d0440dae3a925940816449.html ; ISO https://www.iso.org/standard/65013.html |
| 고객 승인 없는 조기/부분 납품 금지; 승인 포장 정수배 q만 시험 | ZF https://strapi.zf-lifetec.com/uploads/Global_Logistics_Directive_2022_20250319_bd52a76bbf.pdf ; VDA https://www.vda.de/en/news/publications/publication/small-load-carrier--klt--system |
| 승인 부분은 공개하되 같은 목적지 정기편 합적 및 픽업 컷오프를 먼저 검사 | Bosch https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf ; Klug https://doi.org/10.1002/nav.22089 ; Meyer & Amberg https://doi.org/10.1016/j.tre.2017.07.004 ; 본 보고서 §6.4 직접 반례 |
| 부모 작지 OTIF를 유지하고 납품 시간창 정확도는 별도 진단 | AIAG/Odette LK03 https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; 내부 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| 차량 수·빈 복귀·법·원 장부를 고정하고 전체 비용 및 정시율로 판단; 신규 상류 능력 저하 기각 | EU https://eur-lex.europa.eu/eli/reg/2006/561/oj/eng ; Wang et al. https://doi.org/10.1016/j.cie.2024.110790 ; 본 보고서 §6.3–6.5 반례 |
| FAJSP와 solver로 기계/선행/운송 시간창을 별도 시험한 뒤 실제 DES를 재실행 | TU/e https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances/tree/main/data/fajsp ; PyJobShop https://pyjobshop.org/stable/ ; OR-Tools https://developers.google.com/optimization/routing/vrptw |
| 실제 판에서 먼저 계측: release→픽업→BOM 충족 및 밀려난 편, 미완료 지각 누락을 연결하고 검증용 paired seed로 계약 판정 | VDA https://www.vda.de/en/news/publications/publication/vda-4987---despatch-advice-with-edi-v3.2-2026-10--replaces-vda-4913- ; Odette https://www.odette.org/resources/track-and-trace ; 내부 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; 실제 판 결과 not found |
