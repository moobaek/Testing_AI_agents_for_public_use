---
id: X013-webgpt-practice
question_id: X013
domain: logistics
source: webgpt-practice
title: 공유 부품 재고의 분리 역설
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #13 — 동일 부품을 두 조립 공장이 공유하는 경우에도 무조건 합쳐 쓰는 편이 유리한지 검증할 필요가 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X013 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X013 보완 연구 보고서 — 자동차 인바운드 공용품의 보호량·예약·재배정: 현장 실무, 표준, 벤더 관점

조사일: 2026-11-28 (KST). 조사 방식: 일반 채팅에서 직접 웹 검색, 공식 표준 카탈로그·OEM 계약 및 보고서·ERP/APS 제조 문서·공개 소스 코드 확인, 자체 수치 사례 재구성. Deep Research 미사용.

## 0. 결론 및 이 편의 독립적 기여

**조건부 가능. 실제 산업 시스템에서도 제한된 공급을 무제한 선착순으로 소비하지 않도록 보호량, 할당 그룹, 우선순위, 물량 재배정, 예약 해제, 기간 만료 및 실제 재고 이동을 구분하는 기능이 존재한다. 그러나 두 자동차 조립공장의 동일 공용 BOM 부품을 대상으로 동일 물량·차량 조건에서 물리 격리 또는 가상 전용이 총 작지 완료수를 높였다는 공개 실증은 not found.**

이번 조사로 추가 확인한 핵심은 다음과 같다.

1. Microsoft Dynamics 365 Inventory Visibility는 실물 재고를 따로 떼어 두지 않는 virtual pool에서 그룹별 quota를 만들고 할당·재할당·소비·해제를 처리한다. TAKT의 가상 전용량을 직접 설명하는 운영 선례다. 출처: https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/inventory-visibility-allocation
2. Oracle의 공급 배분은 수요 비율, 안전재고 비율, 고정 비율, 선착순을 구분한다. 다른 그룹의 공급을 가져오는 권리와 보호 비율을 설정할 수 있는 별도 기능도 있다. 다만 Oracle Order Promising의 판매 주문 계층 배분은 구성품 배분을 직접 지원하지 않는다고 명시되어 있다. 제조 작지에 적용하려면 별도 Work Order Material Availability 절차를 봐야 한다. 출처: https://docs.oracle.com/cd/E18727_01/doc.121/e13358/T309464T471624.htm ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fascp/guidelines-for-allocating-supply-in-a-hierarchy.html ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/overview-of-work-order-material-availability-workbench.html
3. Oracle의 실제 제품 매뉴얼에 **fair share가 부분 충족 수요를 늘린다**는 경고와 정확한 수치 예제가 있다. 같은 20개로 10개짜리 주문 다섯 건을 각각 4개씩 배분하면 완전 충족 주문은 0건, 선착순으로 두 주문에 10개씩 배분하면 2건이다. TAKT의 평가 단위가 완성 작지라면 이 차이는 매우 중요하다. 출처: https://docs.oracle.com/cd/E18727_01/doc.121/e13358/T309464T471624.htm
4. SAP의 배분에는 공장-품목-기간에 대한 보호, 수송 주문, 실제 배분 가능한 공급(ATD), 수송 경로 및 용량과 포장 단위의 제약이 별개로 존재한다. 따라서 보호권 이전을 차량 순간이동으로 구현해서는 안 된다. 출처: https://help.sap.com/docs/SAP_S4HANA_CLOUD/a630d57fc5004c6383e7a81efee7a8bb/9a62c143add0423c8567d6e105f9fe7d.html?locale=en-US ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/09154e4f345c46edb1d74f782be4d9bd/e95911819a524a05854c7afd07bd5876.html
5. 자동차 공급망의 MMOG/LE, VDA 기반 OEM EDI, Catena-X DCM, GS1은 서로 다른 대상(운영 역량, 거래/수송 메시지, 공급 능력 공유, 추적성)을 다룬다. 어느 것도 범용적인 공용품 분할 비율이나 서비스 개선 보장을 규정한다는 근거는 찾지 못했다. 출처: https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline ; https://volkswagen-group-business.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_onboarding/EDI_Implementation_Guideline_within_the_logistics_supply_chain_EN_V1.pdf ; https://catenax-ev.github.io/docs/Titan/standards/CX-0128-DemandandCapacityManagementDataExchange ; https://ref.gs1.org/ai/

**TAKT에 대한 판정: 도입 후보는 '실물 재고 분리'가 아니라 허브/공급원별 가상 보호량 + 작지별 예약 + 명시적 해제/제한 차용이다. 먼저 기존 공유 정책이 공용품을 완성 불가능한 작지에 묶어 두는지 계측한다. 배분 알고리즘 변경으로 해결될 경우 물리 격리는 채택하지 않는다.**

### 0.1 기존 보고서와 중복 관리

GitHub 플러그인으로 master의 기존 원문을 읽었다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X013/webgpt.md (조회 시 blob SHA da2ff4a12ccc41f72475e2fca42a7355c436eee8). 기존 편에는 Deza 등의 주기 검토 ATO 수학, Zhang/IBM 수치, Liang 학위논문, 합성 Λ/W 구조, paired-seed 평가 계약, 관련 학술 코드 등이 이미 있다. 본 편에서는 이를 재수록하지 않고 OEM/벤더의 구체 기능·예제·업무 절차로 옮긴다. SAP 보호 기능은 기존 편에서 개괄적으로 나왔으므로 여기서는 새 문서(기간 만료·DRP·IBP deployment) 및 Oracle/Microsoft/Frappe의 비교에 초점을 둔다.

출발 문헌의 재확인(학술 배경 한정):
- Antoine Deza, Kai Huang, Hongfeng Liang, Xiao Jiao Wang (2018), On component commonality for periodic review assemble-to-order systems, Annals of Operations Research 265(1), 29–46. 초록 확인: 독립 base-stock 및 FCFS, 저예산에서 동일 부품의 분리 재고가 보상과 Type-II 서비스 수준을 높일 수 있는 조건. https://ideas.repec.org/a/spr/annopr/v265y2018i1d10.1007_s10479-017-2507-2.html ; https://doi.org/10.1007/s10479-017-2507-2 . 출판 전문 공개 접근: not found.
- 동일 저자 (2020), On inventory allocation for periodic review assemble-to-order systems, Discrete Applied Mathematics 275, 29–41. 두 제품 및 임의 수 구성품에서 BOM/전용·공유 구성 문제를 연구. 출판사 링크는 403; McMaster 공식 연구자 카탈로그의 초록/서지 검색 결과로 교차 확인. https://www.sciencedirect.com/science/article/pii/S0166218X19302082 ; https://experts.mcmaster.ca/scholarly-works/1702131 ; https://doi.org/10.1016/j.dam.2019.04.004 . 전문 확인: not found.
- 학술 모형의 저예산 경계는 특정 BOM·수요·우선 배분의 결과이며, 실제 공장에 적용할 보호 비율이나 투자 한도를 지정하는 표준이 아니다. 본 편은 그 점을 전제로 한다.

근거 표기: **[표준/계약]** 해당 문서가 명시하는 범위, **[벤더 기능]** 제품 문서·코드로 확인한 기능(사용 비율 또는 효과를 입증하지 않음), **[사례]** 산업기관·OEM·벤더가 보고한 결과(인과 비교가 아닐 수 있음), **[자체 유도/제안]** 본 연구의 수식·시험 설계·수치 사례. 공개하지 않은 값은 not found. 내부 TAKT 조건은 00-PROJECT-BRIEF.md(2026-11-28, 내부 잠정 문서, 공개 URL 없음)와 사용자 질문에 근거하며 외부 실증이 아니다.

## 1. 현장에서 무엇을 같은 부품으로 보며, 무엇을 예약하는가

### 1.1 공용품 판정은 품명 매칭이 아니라 사용 권한과 물리 도달 가능성

[표준/계약] ISO 8000-115:2024는 마스터 데이터 교환에서 식별자의 소유 주체 및 사용 제한을 명확히 하는 구문·의미·해결 요구사항을 다룬다. 식별자가 같다고 모든 BOM에서 자동으로 승인된다는 규칙은 아니다. GS1의 Application Identifier 목록에서 GTIN(01), 로트(10), 일련번호(21), 물류 단위 SSCC(00), 제조사 부가 식별(240), 고객 품번(241) 등은 각각 다른 의미다. 출처: ISO (2024), ISO 8000-115:2024, https://www.iso.org/standard/88847.html ; GS1, Application Identifiers, 연도 not found(동적 레지스트리), https://ref.gs1.org/ai/

[표준/계약] 자동차 품질 요구는 고객과 적용되는 계약의 경계가 중요하다. IATF 공식 고객별 요구사항 목록에는 BMW, Volkswagen 등 각 OEM의 IATF 16949:2016 관련 CSR이 별도로 게시되어 있다. ISO 공식 카탈로그는 2026년 9월 ISO 9001:2026 발행 및 2015판 대체를 표시한다. IATF의 적용 기준과 인증 전환을 ISO 판 변경만으로 자동 확정하면 안 된다. 이번 조사에서 개별 OEM의 모든 승인·대체·출하 규정을 확보하지는 못했다. 출처: https://www.iatfglobaloversight.org/oem-requirements/customer-specific-requirements/ ; https://www.iso.org/standard/9001 ; https://committee.iso.org/standard/62085.html

[자체 제안] 공용이라는 이름을 다음 3개 gate로 세분화한다.

| Gate | 필요 조건 | 통과하지 못할 때 |
|---|---|---|
| G1 설계 공용 | BOM 버전에서 동일한 physical_item_id, 적합 revision/규격, 소요 단위가 명확 | 동일 품명이라도 별개 품목 |
| G2 사용 공용 | 양 공장 및 제품에 대해 승인된 공급원·품질상태·사용 권한·목적지 규칙 | 미승인 대체 금지; 승인된 substitute는 별도 모델 |
| G3 물류 공용 | 동일 공급원/창고/실제 접근 가능한 재고이며 적법한 이동이 가능하고 필요한 시점에 도착 가능 | 네트워크 전체 명목 수량을 공용 풀로 취급 금지 |

제품 p의 작지 o가 품목 i를 소요하는 양을 $a_{io}$ [개/제품], 허용 여부를 $e_{i\ell p}(t)\in\{0,1\}$로 두면, 위치 $\ell$에 있는 품목 i에 대해 공용 후보는 양쪽 BOM의 소요가 존재하고 $e_{i\ell A}=e_{i\ell B}=1$인 경우뿐이다. 목적지별 ETA가 작지의 필요 시간과 맞는지 별도로 검증한다. 같은 플랫폼·차종 계열·구매 그룹이라는 사실만으로 이 조건을 충족했다고 추론하지 않는다.

실제 Leipzig/Regensburg, Mlada Boleslav, Mikawa, Asan, Spartanburg의 공장 간 공용품 SKU 목록, 공장별 승인 범위, 실제 수량과 소유권/보호량, 차용 가능 계약: **not found**. TAKT 각 판의 BOM과 물류 그래프는 이번 보고서에서 실행·검사하지 않았다.

### 1.2 재고 배분, 주문 예약, 로트 추적, 법적 소유권을 분리

| 개념 | 현장 시스템의 관측 사례 | TAKT 의미 |
|---|---|---|
| Allocation / ring fence | 물리적 별도 적치 없이 그룹의 quota 생성, 재배정·소비 가능. Microsoft Inventory Visibility, https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/inventory-visibility-allocation | 공장별 인출 권리 |
| Soft reservation | 주문 수량을 미리 차감하여 다른 시스템의 중복 약속을 방지. Microsoft, https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/inventory-visibility-reservations | 특정 작지 예약; 물리 출고 아님 |
| Physical reservation / picking | 창고 재고를 작지로 할당·피킹·이슈; Oracle Manufacturing, https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html | 실제 이동·투입 직전 상태 |
| Stock transfer | 공급 위치와 목적지 사이에 이동 계획/수송 주문 생성. SAP IBP, https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/09154e4f345c46edb1d74f782be4d9bd/e95911819a524a05854c7afd07bd5876.html | 트럭 적재·운송·도착 이후 현장 사용 |
| Lot / serial traceability | 로트, 일련번호, SSCC는 서로 다른 실제 추적 객체. GS1, https://ref.gs1.org/ai/ ; https://support.gs1.org/support/solutions/articles/43000734289-what-is-a-logistics-unit-and-how-is-it-identified- | 실물 ID를 원래 저장할 때만 해당 추적 가능 |
| Legal title / consignment | Volkswagen EDI 가이드의 picking warehouse 특별 프로세스에는 실제 소유권 이전 지점이 따로 있다. https://volkswagen-group-business.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_onboarding/EDI_Implementation_Guideline_within_the_logistics_supply_chain_EN_V1.pdf | 가상 권리 태그와 법적 소유권을 혼동 금지 |

[자체 제안] 현재 TAKT는 입고 이후 (plant,item)별 수량을 유지하며 로트 ID가 없다. 그러므로 다음 세 가지 필드는 다른 뜻이어야 한다.

- physical_location: 실제 수량이 존재하는 위치
- allocation_group: 어느 조립공장이 수량을 인출할 권리를 갖는가
- reservation_id / work_order_id: 어떤 결정/작지와 예약량이 연결되는가

물리 로트 번호를 생성해 붙이면 과거 실물 이력이 복원되는 것이 아니다. 예약 ID는 실제 로트 번호로 표시하지 않는다. 비승인 품목이나 품질 보류 재고는 예약을 풀어도 공급 불가능하다. Microsoft Dynamics의 batch disposition 코드가 계획·예약·피킹·출하 가용 여부를 구분하는 것은 그 운영 사례다. https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/batch-disposition-codes

### 1.3 예산이 무엇인가: 제조·운송 실무의 구속 조건

[자체 제안] 다음 네 개 제약을 별도 기록한다.

| 이름 | 정의/단위 | 비교에서의 처리 |
|---|---|---|
| 초기 실물 재고 | $I_{\ell i}(0)$ [개], 운송 중 $T_{vi}(0)$ [개] | 모든 팔에 동일 위치·품목·수량 |
| 재고 투자 | $\sum_i c_i S_i\le B$ [화폐]; $c_i$ [화폐/개], $S_i$ [개] | ATO 논문 비교에 해당, TAKT에 구매 예산이 실제 없다면 대안 실험 |
| 기간 보충 상한 | $\sum_{t,i}c_i u_i(t)\le B_H$ [화폐] 또는 공급원별 $u_{it}\le K_{it}$ [개/기간] | 기존 공급 능력과 외생 입고를 변경하지 않는 1차 시험; 별도 예산 격자에서만 변경 |
| 수송 능력 | 동일 차량·용량·운전 가능 시간·도크·경로·포장 | 권리와 구분, 차용 때문에 실제 물류 능력이 늘어나지 않음 |

Oracle ASCP의 공급자→조직 fair share는 공급자 capacity가 정의되어 있고 같은 bucket에서 수요가 능력을 초과할 때 호출된다. 이는 발주액과 다른 종류의 보충 제한이다. 출처: https://docs.oracle.com/cd/E18727_01/doc.121/e13358/T309464T471624.htm

물량을 소유권으로 나누면서 재고 투자액을 두 번 세거나, 입고 수량을 늘리거나, 차용용 가상 트럭을 생성하면 비교가 무효다. 반대로 소비량이 다르면 이후 재고의 경로와 보유량은 자연스럽게 달라져야 한다. 매 틱 결과 재고까지 동일하도록 강제하지 않는다.

### 1.4 실제 업무에서 보이는 정보와 알 수 없는 정보

[표준/계약] Volkswagen AG Center for Digital Collaboration (2023), EDI Implementation Guideline, version 2.0, §3.1–3.3에서 VDA 기반 배송 지시 및 수송·발송 상태 교환을 확인할 수 있다. BMW Group의 구매 조건 2022-12-01판 §3은 배송 위치/일시/수량을 배송 일정으로 정하고, 지정된 경우 JIT/JIS 및 공급 차질 통지 의무를 설명한다. 출처: https://volkswagen-group-business.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_onboarding/EDI_Implementation_Guideline_within_the_logistics_supply_chain_EN_V1.pdf ; https://www.bmwgroup-werke.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf

[자체 제안] 할당 시점의 정보 계약:

| 상태 | 정책이 읽는 값 | 처리 |
|---|---|---|
| 확정 수요 | release가 관측된 작지, 공개된 납기·수량·BOM·확정 call-off | 정책 간 동일 |
| 미래 계획 | 실제 운영상 공개되는 forecast/release schedule, 발행·수정 시간 | 확정과 구분; 아직 발생하지 않은 미래 난수 금지 |
| 실물 | on-hand, 품질상태, 이미 피킹/운송 중 수량, 실제 도착 이벤트 | 위치 및 사용 가능 시점 고정 |
| 약속 공급 | PO/생산/수송 주문, ETA와 확정 여부 | 예약 가능 전망과 즉시 소비 가능량 구분 |
| 보호 | 그룹별 잔액, firm/soft, 만료·우선순위, donor floor | 이중 예약 금지 |
| 금지 | 미래 고장·교통·수요 난수의 실제 값, 종료 시점에서만 관측할 결과 | oracle 진단 외 온라인 사용 금지 |

SAP IBP는 deployment에서 신뢰할 수 있는 PO 등 공급 유형을 ATD로 포함할 수 있도록 선택한다. TAKT에서도 미래 공급을 계획에 사용할 수는 있지만, 아직 도착하지 않은 물량을 현장 소비 가능 재고로 더하지 않는다. https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/09154e4f345c46edb1d74f782be4d9bd/e95911819a524a05854c7afd07bd5876.html

## 2. 자동차 표준·가이드·OEM 계약: 어떤 운영 인터페이스가 정해져 있는가

### 2.1 기준별 요구 범위

| 발행 주체 / 문서 | 확인된 범위 | 이 연구에 주는 요구와 한계 | 원문 URL |
|---|---|---|---|
| AIAG + Odette, Global MMOG/LE v6 (2023) | 공급망 역량 자체평가, 공급자 계층 전파, 위기 대응, capacity planning | 부족 발생·공급 대응·책임과 수량 관리에 대한 감사 가능성. 최적 분할 비율의 수학 표준은 not found. 상세 라이선스 카탈로그 전체 열람 not found | https://www.odette.org/news/story/mmog-le-version-6-is-here-act-now ; https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
| Odette, Joint Automotive Delivery Forecast (JM01, version 2025, Feb 2026), Inventory Report (JM08, version 2025, Feb 2026) | DELFOR 및 INVRPT 교환 지침 | 수요 스냅샷과 재고 보고를 별도 버전·시각으로 저장. 공개 카탈로그만 확인, 다운로드 전문은 not found | https://www.odette.org/resources/digital-messaging |
| Odette, Key Performance Indicators for Automotive SCM (LK03 v2.01, May 2020) | MMOG/LE를 보완하는 물류 KPI 정의 안내 | OEM delivery KPI와 TAKT 작지 OTIF의 분모를 구분. 전문 수식 not found | https://www.odette.org/resources/process |
| Volkswagen AG, CDC (2023), EDI Implementation Guideline v2.0 | VDA 4984 배송 call-off, 4933 운송 주문, 4987 발송 안내, 4945 수송 상태, 4994 GTL, 4939 운송 증빙 등의 프로세스 | 주문 권리 변경과 수송 주문·실물 발송·상태 보고를 분리. VDA 각각의 전체 규격 전문 not found | https://volkswagen-group-business.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_onboarding/EDI_Implementation_Guideline_within_the_logistics_supply_chain_EN_V1.pdf |
| BMW Group, IPC, 2022-12-01 | §3 배송 일정 및 차질 통지, §4 포장·수송·문서 및 VDA 4933 기반 통지 | 임의 목적지 변경 대신 재배정 권한·승인·실제 출하 절차 보존 | https://www.bmwgroup-werke.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf |
| Catena-X CX-0128 DCM v2.3.0 (Titan 공개판, 조회 2026-11-28) | 직접 거래 상대 간 수요·능력 데이터 및 병목 비교, 중장기 최대 24개월 | 부족을 보이게 하는 데이터 표준. 내부 수요 산정·배분 알고리즘 자체는 범위 밖 | https://catenax-ev.github.io/docs/Titan/standards/CX-0128-DemandandCapacityManagementDataExchange |
| ISO, ISO 8000-115:2024 | 교환하는 마스터 데이터의 식별자 의미와 사용 제한 | 공용 후보의 동일성/승인 검증에 참고; 공용 여부를 표준만으로 선언 불가 | https://www.iso.org/standard/88847.html |
| GS1, Application Identifiers 및 물류 단위 설명 (2024 FAQ) | 품목, 로트, 일련번호, 물류 단위 식별 | 가상 예약권과 실물 추적 객체를 분리 | https://ref.gs1.org/ai/ ; https://support.gs1.org/support/solutions/articles/43000734289-what-is-a-logistics-unit-and-how-is-it-identified- |

IEC·SEMI·VDI·ASTM·SAE에 대해서는 이번 주제의 직접적인 '두 조립공장 공용 BOM 재고 보호·차용 비율/최적화' 표준 조항을 확인하지 못했다: **not found**. 자동차 관련 AIAG/Odette/VDA 기반 OEM 지침과 IATF/ISO/GS1/Catena-X를 우선했다. 이 결과는 모든 해당 기관의 유료 표준 전체를 전수 판독했다는 뜻이 아니다. 표준의 적용 계약·버전은 실제 고객 및 품목별로 확인해야 한다.

### 2.2 수요·능력 부족을 보는 공식 언어

[표준] Catena-X CX-0128의 matching 표는 요구량 $D$, 실제 계획 능력 $C_a$, 최대 가능 능력 $C_m$을 같은 기간/단위로 비교한다. 아래는 표의 운영 의미를 자체 기호로 나타낸 것이다(원문에는 세부 경우와 색상이 있다).

$$
g_a=D-C_a,\qquad g_m=D-C_m,\qquad C_a\le C_m.
$$

- $g_a\le0$: 현재 능력에서 수요 커버 가능(등호/잉여 구분).
- $g_a>0,\ g_m\le0$: 현재 계획은 부족하지만 최대 능력 내 추가 조정 여지.
- $g_m>0$: 최대 능력을 사용해도 부족.

출처: Catena-X, CX-0128 v2.3.0, https://catenax-ev.github.io/docs/Titan/standards/CX-0128-DemandandCapacityManagementDataExchange

[자체 제안] TAKT에서 이를 실무형 shortage 사유 코드로 바꾼다. 조달 부족, 출하 가능량 부족, 수송 능력 부족, 전용 부품 부족, 공용권 부족을 구분하면 권리 조정이 해소할 수 있는 범위를 찾을 수 있다. 최대 능력 자체를 초과하는 부족은 소유권을 바꿔도 실물 총량이 늘지 않는다. 주 단위/중장기 표준을 30초 실시간 제어 규칙이라고 해석하지 않는다.

### 2.3 OEM 계약에 나타나는 시간 숫자: 실무 통지 기간과 시뮬레이션 시간

[계약] BMW Group IPC 2022-12-01 §3.2의 배송 일정 변경에 대한 이의 통지 기간은 변경 적용 시점에 따라 1, 3, 10 근무일(10 근무일 이내, 11 근무일~3개월, 3개월 초과)로 구분된다. §3.4는 납기/수량 불이행의 구체적 위험을 알게 되면 시정 조치 및 지체 없는 통지를 요구한다. 출처: https://www.bmwgroup-werke.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf

이 숫자는 재고 보호량 만료 시간이나 BMW 모든 현장의 호출 주기가 아니다. 근무일은 달력 및 계약 정의가 있으므로 단순 2,880틱/일로 일괄 변환하지 않는다. 본 보고서의 정책은 8.6일 실행의 주문·운송 조건을 유지하고 실제로 계약 변경을 모델링할 경우에만 별도 인터페이스를 사용한다.

## 3. 실무 구현 기능 비교: ERP·APS·제조·창고

### 3.1 Microsoft: virtual common pool → allocation → soft reservation

[벤더 기능] Microsoft, Dynamics 365 Supply Chain Management, Inventory Visibility inventory allocation (조회 2026-11-28), https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/inventory-visibility-allocation

문서는 quota를 주문 발생 이전에도 부여할 수 있으며 실물 위치를 분리하지 않는다고 설명한다. 그룹 계층과 가상 풀을 구성하고, 실제 주문 예약과 연동할 수 있다. 제공 API의 동작 의미를 TAKT에 다음과 같이 대응한다.

| API 동작 | 본 시스템에 대응하는 이벤트 | 실물량 변경 |
|---|---|---|
| allocate | 그룹 보호량 부여 | 없음 |
| unallocate | 보호권 회수 | 없음 |
| reallocate | 다른 그룹으로 남은 권리 이전 | 없음 |
| consume | 그룹 권리를 소비 또는 작지 예약으로 전환 | 실제 피킹/소비 여부에 따라 별도 처리 |
| query | 현재 그룹 잔액 조회 | 없음 |

동일 문서에서 그룹 계층 최대 8단계를 지원한다. 이는 제품 한계이며 두 공장에 8단계 계층이 필요하다는 뜻이 아니다. 두 공장 + 공통 미배분이면 충분하다.

[벤더 기능/정확한 수치 예시] Microsoft의 예약 문서에는 AvailPhysical=70, Inbound=50, Outbound=20, SoftReservPhysical=90인 계산 예가 있다.

$$AFR=70+50-20-90=10.$$

AFR(available for reservation)은 예약 가용량 [개]이며 물리 on-hand 자체가 아니다. 이 설정에서는 10개 이내의 추가 예약 요청을 허용한다. 출처: https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/inventory-visibility-reservations

[자체 유도] TAKT는 공급 신뢰도와 위치가 중요하므로 다음 두 지표를 나눈다.

$$
ATP^{plan}_{\ell i}(t,h)=I^{eligible}_{\ell i}(t)+P_{\ell i}^{firm}(t,h)-O_{\ell i}^{firm}(t,h)-R_{\ell i}^{soft}(t,h)
$$

$$
A^{now}_{\ell i}(t)=I^{eligible}_{\ell i}(t)-R_{\ell i}^{firm}(t)-R_{\ell i}^{soft,now}(t)-G_{\ell i}(t).
$$

여기서 $h$는 계획시간창, $P^{firm}$은 시간창까지 확정적으로 약속된 입고량, $O^{firm}$은 이미 확정된 출고량, $R$은 각각 별도로 상태화된 예약, $G$는 아직 작지에 연결되지 않은 보호량이다. 각 항은 [개]. 서로 중복되는 예약/확정 출고가 있으면 반드시 한 번만 차감한다. $ATP^{plan}$은 계획상의 지표이고 $A^{now}$는 현 시점 추가 배분 가능한 실물량이다. 실제 상태에 맞춰 0 미만은 별도 부족으로 표시하고 예약을 실패 처리한다. 위 식은 Microsoft의 모든 구성을 복제한 것이 아니라 본 시뮬레이터용 제안이다.

중요한 구현 위험: Microsoft 문서의 예약 차원 설정은 여러 dimension level에서 예약을 독립적으로 취급할 수 있다고 설명한다. TAKT에서는 동일 품목의 허브 풀과 상위 가상 그룹에서 별도 차감할 경우 물량을 중복 소비하지 않도록 공통 부모의 원자적 수량 검사를 둔다. https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/inventory-visibility-reservations

### 3.2 Oracle: 공급 부족 배분과 보호량 회수

[벤더 기능] Oracle E-Business Suite R12.1, Advanced Supply Chain Planning Implementation and User's Guide, Managing Distribution Plans, Fair Share Allocation. 문서의 상세 기능에 따르면 부족한 공급은 배분 bucket에서 동일 우선순위의 수요를 두고 FCFS 또는 비율별로 배분할 수 있고, firm 수요·순위·배분 비율·포장 단위가 결과에 영향을 준다. 출처: https://docs.oracle.com/cd/E18727_01/doc.121/e13358/T309464T471624.htm

[자체 기호화] 두 공장 p의 동일 우선순위 bucket 수요량 $D_p$ 및 안전재고 목표 $S_p$가 양수라고 하자. 벤더의 비율 정의에 대응하는 식은 다음과 같다.

$$
\alpha_p^{dem}=\frac{D_p}{D_A+D_B},\qquad
\alpha_p^{ss}=\frac{S_p}{S_A+S_B}.
$$

할당 가능한 공급 $Q$개일 때 초기 배분 목표는 $\alpha_p Q$ [개]. 실제 배분 $r_p$는 정수 반올림, 수요 상한, 우선순위, lot multiple, 잔량 재배정에 따라 다르다. 분모가 0이면 비율을 계산할 수 없어 미예약 또는 별도 규칙으로 넘긴다. 고정 비율도 정의 가능하다. 이 식이 Oracle 전체 계획 엔진의 정확한 모사라는 뜻은 아니다.

매뉴얼은 운송 경로가 연결되지 않아 높은 배분 비율의 조직이 원하는 공급을 받지 못하는 사례와, 고정 주문 배수 때문에 예상하는 비율과 다른 결과가 나올 수 있는 사례를 설명한다. 공급을 나누면서 부분 충족 수요가 더 늘어나는 것도 명시한다. 공정이 모두 필요한 BOM을 한꺼번에 소비하는 TAKT에서는 이 부작용을 별도로 측정해야 한다. 동일 출처: https://docs.oracle.com/cd/E18727_01/doc.121/e13358/T309464T471624.htm

[벤더 기능] Oracle Fusion Cloud SCM 25C, Guidelines for Allocating Supply in a Hierarchy, https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fascp/guidelines-for-allocating-supply-in-a-hierarchy.html

- 계층 최대 3단계, 주 단위 공급 배분, 순위에 따른 낮은 우선순위 쪽 공급 회수 및 Stealing Protection Percentage를 제공한다.
- 동일 rank 사이 회수는 허용되지 않으며 상위 순위가 하위 순위 공급을 가져올 수 있다.
- 문서상 20개 배분 잔액에 보호율 20%를 설정하면 4개를 남기고 최대 16개를 회수할 수 있다. 100% 보호는 전체 보호다.
- configured item의 개별 구성품/자원에 대해 이 판매 주문 배분을 적용할 수 없다고 명시한다. 따라서 그 기능을 TAKT BOM 구성품의 즉시 적용 제품으로 주장하지 않는다.

[자체 유도] 동일 위치에서 A가 B의 가상 권리 $r_B$ [개] 중 일부를 빌리는 경우, 보호량 $h_B$ [개], 차용 한도 $L_{BA}$ [개/검토 창], 미차감 차용 누계 $z_{BA}$, A의 완전 키트 부족량 $d_A^{kit}$ [개]를 두고 다음처럼 제한할 수 있다.

$$
0\le b_{BA}\le \min\left\{[r_B-h_B]^+,[L_{BA}-z_{BA}]^+,d_A^{kit}\right\},
$$

$$
r_B'=r_B-b_{BA},\quad r_A'=r_A+b_{BA},\quad I_{\ell i}'=I_{\ell i}.
$$

$\left[x\right]^+=\max(x,0)$. 위 식은 판매 ATP 기능의 개념을 제조용으로 다시 설계한 것이고 Oracle 공식 알고리즘의 복사본이 아니다. donor의 이미 확정된 작지 예약, 품질 보류, 출고 확정 물량은 애초에 $r_B$에서 제외한다. 보호량 $h_B$는 해당 보호 기간 안의 공개·확정된 donor 키트 요구량 및 승인된 buffer에 근거해야 한다. 전체 차용 가능 비율을 임의의 20%로 확정하지 않는다.

두 공장 간 상호 차용은 Oracle의 단방향 rank 규칙과 다르므로 본 사례에서는 별도의 정책 P2로 명시한다. 양방향 차용의 반복·상쇄로 한도를 우회하지 않도록 방향별 또는 합계 절대 이동량을 차감한다. 빌린 권리를 다음 보충에서 갚는 경우에도 실제 추가 입고 없이 권리만 조정한다. 보호율 및 반환 조건의 현장 최적값: not found.

### 3.3 Oracle 제조 작업대: 완전 키트와 회수 가능 예약

[벤더 기능] Oracle Cloud Manufacturing 25D, Work Order Material Availability Workbench 및 Assignments. 출처: https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/overview-of-work-order-material-availability-workbench.html ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html

작지 단위로 날짜·품목·상태 등 우선순위 규칙을 만들고, 자재 가용성을 확인한 뒤 필요하면 force assign/unassign으로 조정하고, 필수 자재가 확보된 작지를 release한다. 취소 또는 일부 비핵심 자재 제외도 제품에 존재하지만 TAKT 비교에서는 외부 수요 삭제·BOM 완화로 사용하지 않는다.

문서의 shortage quantity 정의를 기호화하면

$$
s_{oi}=O_{oi}-(P_{oi}+A_{oi}-K_{oi}),
$$

$O$ = 작지 미발행 자재량(open quantity), $P$ = 우선순위 적용 후 projected available quantity, $A$ = 피킹 절차에서 이미 할당한 양, $K$ = 이미 피킹한 양, 단위는 [개]. 각 항의 시스템상 정의를 지켜야 하며 $P,A,K$를 단순 재고 세 값으로 치환할 수 없다.

문서에는 Box/Processor/Storage Unit 각 100개를 가진 M1에서 70개 작지 WO1과 40개 작지 WO2를 순위대로 할당하는 예가 있다. 첫 할당에서 WO1에 각 70개, WO2에 각 30개가 배정되어 WO2는 각 10개 부족이다. 제조 작업대는 기대 공급도 함께 보여 준다. 다만 Oracle은 제품 기능 문서이지 70/40 수치의 실제 조립공장 서비스 실측이 아니다.

[자체 유도] TAKT의 all-BOM 배치 조건에 맞는 가용성 판정은

$$
G_o(t)=\mathbf1\{\text{작지 release 및 라인 조건 충족}\}
       \prod_{i:a_{io}>0}\mathbf1\{A^{use}_{oi}(t)\ge a_{io} n_o^{batch}\}.
$$

여기서 $A^{use}_{oi}$는 해당 작지가 현재 위치에서 합법적으로 사용할 수 있는 부품량, $n_o^{batch}$는 기존 배치 수량이다. 단위 [개] 및 [제품]. 실제 작지 종료는 전체 작업 완료 이벤트로 집계하며 한 배치 성공과 작지 전체 완료를 동일시하지 않는다. 어떤 필수 부품도 제외하지 않는다. 기존 엔진이 부분 배치를 허용하지 않으면 배치 분할도 금지한다.

### 3.4 SAP DRP·IBP: 보호, 기한, 공장 배분 및 물류 실행의 분리

[벤더 기능] SAP S/4HANA Cloud, Manage Supply Protection (2608 표기 검색 결과, 조회 2026-11-28). 공장과 자재 조합을 중심으로 그룹을 서로 보호하는 수평 보호 및 낮은 우선 그룹에 대한 수직 보호를 조합하고, stock transport order에도 보호 대상을 정의한다. https://help.sap.com/docs/SAP_S4HANA_CLOUD/a630d57fc5004c6383e7a81efee7a8bb/9a62c143add0423c8567d6e105f9fe7d.html?locale=en-US

SAP의 Defining Time Buckets 문서는 요청 납기 또는 자재 필요일을 기준으로 보호 bucket을 정하고, 해당 기간이 지나면 사용되지 않은 보호가 만료되는 방식을 설명한다. https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/963701d4c4f948f988625fa4e2460a41.html

[벤더 기능/수치 예제] SAP S/4HANA on-premise Distribution Resource Planning, 2025 FPS01, Example of a Deployment Run Using Fair Share Distribution. 수요가 ATD를 초과할 때 수요 비율(A rule) 또는 목표재고 대비 충족률 평준화(B rule) 예제가 제시되어 있다. 출처: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7d9b296b529e4ef7baba080cf81124ec/5267b65334e6b54ce10000000a174cb4.html

이를 직접 계산하면

$$
N_p=OH_p+IT_p-SO_p,\qquad D_p=S_p^{target}-N_p,\qquad \rho_p=N_p/S_p^{target}.
$$

$N_p$ = projected net [개], $OH$ = on-hand, $IT$ = in-transit, $SO$ = sales orders, $D$ = 목표 대비 부족량, $\rho$ = 무차원 비율(표시는 %). 원문 표의 순재고 값과 일치하는 부호로 위 식을 정리했다.

| DC | 원문 순재고 | 목표재고 | 부족량 | 배분 전 목표 충족률 | 원문 B-rule 배분 | 배분 후 목표 충족률 |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 1,750 | 2,800 | 1,050 | 62.5% | 60 | 64.6% |
| 2 | 3,000 | 3,950 | 950 | 75.9% | 0 | 75.9% |
| 3 | 1,000 | 3,000 | 2,000 | 33.3% | 940 | 64.7% |
| 합계 | 5,750 | 9,750 | 4,000 | — | 1,000 | — |

DC3의 마지막 비율은 $(1000+940)/3000=64.666\ldots\%$; 원문 검색표는 64.6%로 표시한다. 위 표는 원문 배분량을 유지하고 산술 반올림값 64.7%를 별도 명시한 것이다. DC2는 부족량이 존재해도 현 상태의 목표 충족률이 더 높으므로 추가 배분을 받지 않는다. ATD/총부족 = 1,000/4,000 = 0.25. 이는 **벤더 예제의 공급 부족 정도이지 실공장 예산 임계값이 아니다.**

[자체 유도] 같은 목표 충족률 목적을 간단하게 표현하면 공장별 추가 배분 $x_p$에 대해

$$
\max \lambda,\quad N_p+x_p\ge \lambda S_p^{target},\quad 0\le x_p\le[D_p]^+,\quad \sum_p x_p\le Q.
$$

이 max-min 식은 예제의 평준화 의도를 나타내는 단순화된 모형이며 SAP 전체 DRP 알고리즘은 아니다. 실제 포장 및 정수 단위, 우선순위와 transportation lanes 제약이 필요하다. 또한 부품 목표 충족률을 동일하게 만든 결과가 작지 OTIF 최대가 아닐 수 있다.

[벤더 기능] SAP Integrated Business Planning Order-Based Planning의 fair share는 수요 충족률 및 재고 위반·보유 비용을 별도 설정할 수 있다. 수요의 늦은 충족량에 대한 fair share 미지원, 연속 최적화의 비정수 결과 가능성 등을 문서가 명시한다. 출처: https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/09154e4f345c46edb1d74f782be4d9bd/8e1bfe4076ef410c8a285b3a7cc029c1.html

SAP IBP deployment는 우선순위 기반 유한 휴리스틱과 비용 기반 최적화, 실제 ATD 공급 종류를 구분한다. 기존 SAP SCM deployment optimizer 문서도 수송·저장 용량과 수송 lot size를 고려한다고 설명한다. https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/09154e4f345c46edb1d74f782be4d9bd/e95911819a524a05854c7afd07bd5876.html ; https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/5632d7cbffa04b21be22106e9a212038/4d734426b08e1465e10000000a15822b.html

[주의] 일부 SAP Help Portal 문서는 검색 인덱스의 공식 문서 본문 발췌를 확보했으나 직접 open에서 빈 페이지/캐시 오류가 발생했다. 확인한 해당 발췌 이상의 상세 로직·수식은 not found. 이 불확실성을 숨기지 않는다.

### 3.5 공개 소프트웨어 구현: Frappe ERPNext

[벤더/코드] Frappe, ERPNext 문서의 Stock Reservation for Work Order 및 Production Plan은 version 16 기능이라고 설명한다. source warehouse에서 작지의 재고를 예약하고, 다른 작지로 이동할 때는 예약을 해제·재설정하며, 제조용 실제 재고이동과 함께 WIP 창고의 예약 상태를 바꾼다. 출처: https://docs.frappe.io/erpnext/stock-reservation-for-work-order ; https://docs.frappe.io/erpnext/stock-reservation-for-production-plan

공개 코드: https://github.com/frappe/erpnext/blob/develop/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py

위 develop 파일을 열어 Stock Reservation Entry의 제출/취소 시 voucher 및 bin 집계 업데이트, Work Order/Production Plan에 대한 예약량 연결, 수량 및 batch/serial 검증 경로를 확인했다. 코드에 나타나는 활성 voucher 예약 잔량의 집계는 다음처럼 표현할 수 있다(수식 재기술, 소스와 동일한 의미의 필드).

$$
R_{\mathrm{voucher}}=\sum_{\text{active reservation entries}}
  (reserved\_qty-delivered\_qty-transferred\_qty-consumed\_qty).
$$

코드가 어떤 voucher/이동 상태에서 각각의 항을 사용하느냐는 구현에 따라 다르므로 TAKT에서 위 값을 무조건 적용하여 한 이동을 두 번 차감하지 않는다. 이 저장소는 실제 ERP 예약 기능의 공개 참고이지 Deza의 ATO 연구 인스턴스 또는 원 알고리즘이 아니다. develop의 정확한 commit SHA 고정 및 프로그램 실행/라이선스 검토: not found / 미수행. 바로 코드를 복사하는 대신 상태 전이와 테스트 사례의 참고로 사용한다.

실물 이동 및 생산 완료의 구분: Frappe Stock Entry Purpose 가이드는 제조용 자재 이동과 Manufacture 재고 차감을 분리한다. https://docs.frappe.io/erpnext/stock-entry-purpose

### 3.6 다섯 가지 운영 방식의 비교

| 정책 | 유지하는 권리 | 재배정 시점 | 장점 후보 | 부작용/반례 | 실무 근거 |
|---|---|---|---|---|---|
| P0 현행 공유 | 별도 공장권 없음 | 기존 순위 결정 | 자유로운 자원 사용 | 앞선 큰 청구 또는 불완전 키트가 뒤의 완성 가능 작지를 막을 수 있음(가설) | Oracle ASCP FCFS 문서 https://docs.oracle.com/cd/E18727_01/doc.121/e13358/T309464T471624.htm |
| P1 가상 고정 전용 | 그룹 quota | 기간 종료/정해진 해제만 | 한 공장이 전체 공용량을 잡는 현상 방지 | 다른 공장에 필요한 물량이 미사용으로 남을 수 있음 | Microsoft https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/inventory-visibility-allocation |
| P2 보호 + 제한 차용 | 그룹 quota와 donor 하한 | firm 제외, 부족/키트 확인 후 재배정 | 보호와 유연성 병행 | 지나친 회수, 잘못된 forecast, 추가 수송·처리 시간 | Oracle https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fascp/guidelines-for-allocating-supply-in-a-hierarchy.html ; Frappe https://docs.frappe.io/erpnext/stock-reservation-for-work-order |
| P3 개선 공유 | 권리 없이 전체 실물 가용, 기존 firm 존중 | 작지 완성 가능성 및 기존 장부 한계효과 | 분리 이득을 더 좋은 공유로 설명할 수 있는지 검정 | 계산 비용 및 미래 정보 제한 | Oracle 제조 작업대 https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/overview-of-work-order-material-availability-workbench.html |
| P4 실물 earmarking | 물리 구획/실제 목적지 | 실제 작업·운송 승인 및 도착 | 운영상 확실한 구획 관리 후보 | 추가 취급과 이송, stranded stock | SAP deployment https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/09154e4f345c46edb1d74f782be4d9bd/e95911819a524a05854c7afd07bd5876.html ; GS1 https://ref.gs1.org/ai/ |

표의 장점과 부작용 열은 검정할 가설 및 자체 추론이다. 공급 그룹 기능의 존재만으로 P1~P4의 인과적 우위를 주장하지 않는다.

## 4. 공개 현장 숫자와 산업 사례: 무엇을 실측으로 사용할 수 있는가

### 4.1 숫자의 종류를 구분한 조사표

| 출처 (발행자/연도/venue) | 확인 수치 | 의미 및 적용 제한 | URL |
|---|---|---|---|
| AIAG, MMOG/LE 소개, 조회 2026 | 공급자 사례에서 최대 재고 60%, premium freight 85%, obsolete materials 80% 감소라고 소개 | 협회가 제시한 최대 개선 사례, 표본·대조군·공용품 분리 기여분 not found. TAKT의 기대 절감률로 사용 금지 | https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
| Odette, MMOG/LE v6 팀 소개 (2023년 이후 행사, 페이지 정확한 날짜 not found), Odette Newsroom | 약 12,000 생산 사이트가 v6 사용한다고 보고 | 평가 도구 보급 규모, 보호량 정책의 보급률 아님 | https://www.odette.org/news/story/odette-awards-recognise-outstanding-contributions-to-the-automotive-supply-chain |
| BMW Manufacturing, Phil DiIanni (2022-09-29), PressClub USA | Spartanburg LCX 약 100만 ft², 약 1억 USD 투자, 외부 창고 2개를 1개로 통합 | 실제 물리 통합 사례. 공용품 통제된 분할 시험 및 OTIF 개선분 not found. 오히려 물리 분리를 보편적 개선으로 단정할 수 없는 사례 | https://www.press.bmwgroup.com/usa/article/detail/T0404223EN_US/bmw-manufacturing-opens-new-logistics-center |
| BMW 현장 관리자 인터뷰, Automotive Logistics (2023), Material mission impossible | JIS: 공장 약 3시간, 호출 3–8시간 전, 운송 중 1–2시간분, 평균 end-to-end 약 18시간분, 10일 BOM package를 매일 갱신 | 현장 기사 기반 직접 인터뷰, 개별 공용 SKU의 표준 보호량 아님. 해당 plant/JIS 방식의 시간척도 | https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| SAP Automotive Consulting Solution (2025 URL 게시), BMW TACHO / JIS Delivery Monitor | 생산진척 메시지 15분마다 | 공급업체가 BMW와 사용 방식을 정하는 진척 정보; 배분 최적화 주기라는 증거 not found | https://www.sap.com/documents/2025/04/a8dd5043-027f-0010-bca6-c68f7e60039b.html |
| Toyota Motor Corporation, 75 Years of Toyota, TPS 전개, 2012년 역사 자료 | 전 공장 kanban 1963년; 공급업체 회수에 1965년까지 확대 | 실제 필요한 품목/수량/시간/위치에 맞춘 pull 운영 역사. 공용품 분할 실험의 수치 not found | https://www.toyota-global.com/company/history_of_toyota/75years/text/entering_the_automotive_business/chapter1/section4/item4.html |
| Volkswagen Group, 2022 Annual Report, Procurement | 공급 차질 대응 task force를 통해 차량 손실 최소화 보고 | 부품 확보와 차질 대응의 존재, 보호율 및 동일 물량 대조 시험 결과 not found | https://annualreport2022.volkswagenag.com/group-management-report/sustainable-value-enhancement/procurement.html |
| Blue Yonder, Honda Trading Asia 고객 사례 (도입 2020-09 시작, 페이지 발행일 not found) | 재고 15% 감소, 긴급조달 비용 98% 감소, 3,000만 USD 은행대출 해소라고 보고 | 자동차 부품 거래/공급계획의 복합 개선, 기존 수작업을 예측·재고 최적화로 교체. 공용품 분리만의 효과 및 정확한 서비스 향상 pp, 같은 예산/차량 대조군 not found | https://blueyonder.com/customers/honda-trading-asia |
| Blue Yonder, Southeast Toyota Distributors 고객 사례, 발행일 not found | 과잉 재고 10% 감소, 초기 68,000개 부품 계획 | 서비스부품 유통 및 시스템 전환, 조립공장의 ATO 작지와 다른 모집단 | https://blueyonder.com/customers/southeast-toyota-distributors |
| Siemens Digital Industries Software, Process Preparation 블로그 (2022-07-19) | 유럽 익명 Tier 1 공장의 주간 계획을 부족 상황에서 일별로 조정; 일부 수량 생산/출하 보고 | 벤더 현장 방문 보고, 수치 성과·공장명·대조군 not found | https://blogs.sw.siemens.com/process-preparation/2022/07/19/what-do-supply-chain-challenges-mean-for-intralogistics/ |
| Adrian Hamins-Puertolas, Maria D. Tito (2026-09-28), Federal Reserve FEDS Notes | 미국 light vehicle 생산 2021년 3분기 2020Q4 대비 20% 하락, 2021–22 누적 반사실 대비 200만 대 이상 부족. MCU lead time 약 15→30주 | 희소 칩의 고가 차량 우선 재배분이 제품 mix·수익을 지켰으나 총생산 확대에 큰 영향을 주지 못했다는 분석. 본 연구의 직접 인과 검증은 아님; 공식 검색 본문 발췌만 확인(직접 열기 캐시 오류) | https://www.federalreserve.gov/econres/notes/feds-notes/when-the-chips-went-down-motor-vehicle-production-and-the-2021-2022-semiconductor-shortages-20260928.html |

마지막 행은 이 질문의 중요한 부정적 경계와 연결된다. 비싼 제품을 더 완성하도록 우선 배분하면 보상이 커질 수 있어도 완성 제품 수가 증가한다는 보장은 없다. TAKT의 주된 목적함수는 기존 비용 장부와 작지 정시율이므로 매출/마진 최대화로 목적을 교체하지 않는다.

### 4.2 현장 시간척도를 우리 판의 tick으로 변환

[자체 계산] 1틱=30초=1/120시간이므로 $n_{\mathrm{tick}}=120h$ (h는 시간). 아래 환산은 위 BMW 현장 인터뷰 및 SAP 자료의 숫자를 산술적으로 변환한 것이다. 실제 보드에 보정값을 채택한 것은 아니다.

| 관측 보고 값 | TAKT 환산 | 검토할 사용처 | 출처 |
|---|---:|---|---|
| JIS 생산진척 메시지 15분 | 30틱 | 정보 업데이트 주기 감도 | https://www.sap.com/documents/2025/04/a8dd5043-027f-0010-bca6-c68f7e60039b.html |
| 공장 내 3시간분 | 360틱 | 특정 JIS 부품 buffer의 감도 | https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| call-off 3–8시간 전 | 360–960틱 | 보호 창의 실험 후보 | 동일 원문 https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| 운송 중 1–2시간분 | 120–240틱 | 출고/도착 분리, 실재고 아닌 pipeline | 동일 원문 https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| end-to-end 18시간분 | 2,160틱 | 공급망 위치별 coverage 계측 후보 | 동일 원문 https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| 10일 BOM package horizon | 28,800틱 | 24,780틱 Leipzig 실행보다 긴 계획 정보의 외부 관측 여부 | 동일 원문 https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |

coverage를 시간으로 표현하려면 부품 i에 대해 소비율 $r_{ip}$ [개/시간]을 명시하고 $h_{ip}=I_{ip}/r_{ip}$ [시간]로 계산한다(자체 정의). $r_{ip}=0$이면 미정/N/A로 처리한다. 주문/생산 속도가 변하는 경우 실제 미래 확정 수요의 누적량을 사용한 time-to-shortage를 별도 보고한다. 모든 부품의 보호창을 18시간으로 고정할 근거는 not found.

### 4.3 실제 공급 예산 및 서비스 개선 수치의 조사 결과

질문의 직접 목표에 대한 증거 등급:

| 필요한 수치 | 조사 결과 |
|---|---|
| 두 실제 자동차 조립공장 간 동일 승인 공용품, 동일 공급 투자 예산의 분리 우세 범위 | not found |
| 물리 재고/차량/외부 주문이 동일한 실제 현장 분리 vs 공유의 작지 OTIF·완료수 | not found |
| 실제 차용 보호율·상한·만료시간의 업계 최적 범위 | not found. Oracle의 20%, 100%는 기능 설명용 예제 |
| 보호량 때문에 남은 재고, 추가 이동 시간/비용의 공개 A/B 실증 | not found |
| 실제 저예산 범위의 수치 | 학술 결과는 기존 webgpt.md에 존재하나 현장 실증으로 전환 불가; 이번 편에서 별도 OEM 수치 not found |
| 부정적 사례 | Oracle 공식 매뉴얼의 부분 충족 증가와 경로/lot-size 제약; 희소 칩의 고마진 우선순위가 총량 개선을 보장하지 않는 Federal Reserve 분석; 분리의 직접 OEM 실패 실험은 not found |
| 기업 차원의 재고·긴급운송 개선 숫자 | Honda Trading Asia, AIAG 등 위 표 참조. 여러 개입의 복합 성과로서 공용품 분할 효과를 분리할 수 없음 |

결론적으로 벤더 매뉴얼 수치·산업 보고 수치·학술 실험 수치는 같은 종류의 자료가 아니다. 실무 사례에서 수치가 없다고 임의의 5%·10% 개선을 채워 넣지 않는다.

## 5. 실무 예제를 이용한 재현 및 반례

### 5.1 공개 원본과 코드의 상태

| 자료 | 접근 및 활용 범위 | 출처 |
|---|---|---|
| Deza et al. 2018/2020 원 실험 전체 데이터/실행 코드 | 이번 조사에서 새로운 공개 원본 not found. 기존 보고서의 공개 학위논문 및 ATO 연구 코드 링크는 중복 수집하지 않음 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X013/webgpt.md ; https://ideas.repec.org/a/spr/annopr/v265y2018i1d10.1007_s10479-017-2507-2.html |
| Oracle ASCP shortage allocation | 정확한 문서 예제 확보; 실행 엔진 소스 및 실 고객 원자료 not found | https://docs.oracle.com/cd/E18727_01/doc.121/e13358/T309464T471624.htm |
| Oracle Manufacturing Work Order Material Availability | 100개/70개/40개 작지 자재 가용성 예제 공개; 실제 OEM 사례 아님 | https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html |
| SAP DRP 3 DC deployment 예제 | 표로 재현 가능; 엔진 원 코드 not found | https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7d9b296b529e4ef7baba080cf81124ec/5267b65334e6b54ce10000000a174cb4.html |
| Microsoft Inventory Visibility | API 계약, 계산 예제; 실제 백엔드 원 코드 not found | https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/inventory-visibility-allocation |
| ERPNext Stock Reservation Entry | 실제 오픈소스 예약 로직, 제조 문서; ATO 최적화 benchmark는 아님 | https://github.com/frappe/erpnext/blob/develop/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py ; https://docs.frappe.io/erpnext/stock-reservation-for-work-order |
| BMW/VW/Toyota/Hyundai/Škoda의 실제 원시 BOM·재고·차용·출하·작지 종료 로그 | not found | 위 OEM 공개 자료에는 해당 비교 데이터가 없음 |

따라서 다음 숫자는 공개 매뉴얼의 숫자를 재해석하거나 명확히 표시한 합성 회귀시험으로 사용한다. 실제 업체 인스턴스라고 부르지 않는다.

### 5.2 실무 반례 F1: 물량 충족률과 완전 주문 충족률이 충돌

Oracle ASCP 매뉴얼의 예시: 동일 우선순위의 10개 주문/예측 다섯 건, 가용 공급 20개. 문서에서 균등 fair share는 각각 4개, FCFS는 두 건에 각각 10개를 공급한다. 출처: https://docs.oracle.com/cd/E18727_01/doc.121/e13358/T309464T471624.htm

[자체 재계산] 설명을 위한 fixture에서는 모두 실제 주문이고, 모든 주문이 이번 창 안에 납기이며, 다른 필수품과 라인이 준비되었다고 둔다. 원문의 forecast를 실제 주문으로 해석하는 것은 실무 반례를 만들기 위한 가정이다.

| 정책 | 주문별 할당량 | 합계 할당 | 수량 충족률 | 완전 충족 주문수 | 주문 충족률 |
|---|---|---:|---:|---:|---:|
| FCFS | 10,10,0,0,0 | 20 | 40% | 2 | 40% |
| 균등 fair share | 4,4,4,4,4 | 20 | 40% | 0 | 0% |

$$
F_{qty}=\frac{\sum_o\min(q_o,x_o)}{\sum_o q_o},\qquad
F_{order}=\frac{\sum_o\mathbf1\{x_o\ge q_o\}}{N}.
$$

$q_o=10$ [개], $x_o$는 해당 주문에 가용한 수량 [개], $N=5$ 주문. 실제 TAKT에서는 물류 할당을 받은 것만으로 조립 완료는 아니다. fixture의 경우 모든 자재가 모이면 지연 없이 완료된다고 가정했고, 따라서 $F_{order}$가 그 fixture의 완료율이다. Oracle 예제의 문서화된 경고를 작지 모델과 결합한 반례이지 Oracle에서 실제 OTIF가 40pp 하락했다고 보고된 것은 아니다.

**교훈: 공장별 사용량·재고 서비스율을 평준화해도 작지 완료율은 악화될 수 있다. 배분량 KPI만으로 실험을 통과시키면 안 된다.**

### 5.3 F2: 두 제품·두 검토 기간, 고정 실물량에서 가상 전용의 이득

[자체 재구성] Oracle 제조 작업대의 우선순위 배정/부분 가용과 Microsoft의 가상 quota를 바탕으로 만든 최소 재현 사례. 출처의 기능 배경: https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/inventory-visibility-allocation

두 제품 A, B의 BOM은 각각 C+U_A, C+U_B, 제품 단위당 각 1개이다. 시작 시 공통 공급원 C가 Q개, A 전용 U_A 0개, B 전용 U_B 2개. 작지 A1~A4와 B1~B2가 t=0에 알려지고 모두 납기는 t=1 종료다. t=1 직전에 U_A 2개가 입고되고 더 이상의 전용 부품 입고는 없다. 두 제품의 라인/물류 용량은 6개를 모두 처리할 만큼 충분하다고 가정한다. 이 toy에서는 위치 공유가 가능하고 이동 시간이 시험창보다 짧다; 실제 TAKT 트럭 물류 실행을 생략한 메커니즘 시험이다.

P0은 순수한 무제한 접근 자체가 아니라 **앞선 작지의 미완전 키트에도 C를 먼저 예약하고 검토 창 내 회수하지 않는 공유+FCFS 예약**이다. A가 먼저 4개까지 예약한 뒤 B가 남는 C를 예약한다. P1은 사전에 균등 보호량 A=ceil(Q/2), B=floor(Q/2), 창 내 회수 없음이다. C의 투자 단가를 1이라는 합성 값으로 두어 Q와 예산 B의 수치가 같다. 모든 비교에서 실물 Q, 같은 외부 작지, 같은 U_A/U_B 입고를 유지한다.

$$
V_0(Q)=\min\{2,\min(4,Q)\}+\min\{2,[Q-4]^+\},
$$
$$
V_1(Q)=\min\{2,\lceil Q/2\rceil\}+\min\{2,\lfloor Q/2\rfloor\}.
$$

$V$는 종료 시 완전 완료 작지 수 [건], 각 작지는 제품 1개이다. 스크립트로 Q=0..6을 열거하여 확인했다.

| C 가용량 Q | P0 공유+고정 FCFS 예약 완료 | P1 사전 전용 완료 | 차이 P1−P0 | P0 기말 C 잔량 | P1 기말 C 잔량 |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 1 | 1 | 0 | 0 | 0 |
| 2 | 2 | 2 | 0 | 0 | 0 |
| 3 | 2 | 3 | +1 | 1 | 0 |
| 4 | 2 | 4 | +2 | 2 | 0 |
| 5 | 3 | 4 | +1 | 2 | 1 |
| 6 | 4 | 4 | 0 | 2 | 2 |

공급 Q=4에서 두 팔을 구체적으로 비교하면 P0 A2/B0 완료(2/6=33.3%), P1 A2/B2 완료(4/6=66.7%), +2건·+33.3pp이다. P0이 잡아 둔 C 2개가 다른 완성 가능 주문을 막았고 P1에서는 C가 모두 소비되므로 권리 때문에 stranded가 남지 않는다. Q=6에서는 두 정책이 같은 4건을 완료하며 C 2개는 전용품 부족의 remnant다. Q=5에서 남는 P1의 1개도 총 완성 가능 수요가 4건이라서 더 완료할 수 없다.

이 결과는 특정 저예산 구간에 대한 구성 반례(정수 Q=3,4,5)이지 업계 일반 임계값이 아니다. 핵심은 P0의 미완전 키트 예약을 비효율적으로 고정한 가정이다. 기존 TAKT가 그런 동작을 하지 않거나 키트 준비 상태에서 즉시 회수하면 이 사례의 이득이 사라진다. P3는 t=1의 실제 가용성에 따라 두 쪽을 배분하여 Q=4에서 P1과 같은 4건을 달성한다. 이는 재고의 물리 분리가 필요한 이유가 아님을 보여 준다.

### 5.4 F3: 같은 전용권이 반대로 손실을 만드는 사례 및 제한 차용

[자체 재구성] F2와 동일 BOM·Q=4·A1~A4/B1~B2 및 납기. 단, 별도 환경으로 U_A=4개가 t=1까지 준비되고 U_B=0개가 유지되며 B 주문은 여전히 외부 수요로 남아 있다. 환경이 달라졌음을 명시하고 그 환경 내부에서만 같은 초기 재고/입고를 비교한다. t=1까지 B의 추가 공급 약속이 없다는 사실은 정책에 공개되며 미래의 숨은 난수를 사용하지 않는다.

| 정책 | 최종 C 권리/소비 | 완료수 A/B | 완전 완료 | 기말 C | 해석 |
|---|---|---|---:|---:|---|
| P0 FCFS | A4 / B0 | 4 / 0 | 4 | 0 | 공유가 유리 |
| P1 고정 2:2 | A2 / B0 소비 | 2 / 0 | 2 | 2 | B권리로 stranded |
| P2 차용 상한 1, B 보호하한 1 | B→A 1 | 3 / 0 | 3 | 1 | 부분 회복, 보호 부담 |
| P2 차용 상한 2, B 보호하한 0 | B→A 2 | 4 / 0 | 4 | 0 | 공유와 동일 |
| P3 키트 준비 공유 | A4 | 4 / 0 | 4 | 0 | 사전 전용 불필요 |

보호 비율은 직접 실무 검증 값이 아니라 toy 설정이다. B의 전용품이 차용 직후 실제 입고되는 별도 환경도 만들어야 한다. 같은 알고리즘이 B의 유효 firm 약속 및 이동시간을 보고 하한을 유지할 수 있는지 확인한다. 결과를 알고 나서 B의 하한을 0으로 정하는 사후 최적화는 금지한다.

실물 소유권 태그를 추가해도 가능한 선택의 집합은 늘어나지 않는다. 같은 시간, 동일 접근 정보, 같은 물류·법규, 비용함수, 재고 및 예약의 모방 가능 조건이라면 $\Pi_E\subseteq\Pi_P^{flex}$이고 다음 관계가 성립한다(자체 증명: 유연 공유 정책이 전용을 그대로 선택할 수 있기 때문).

$$
\min_{\pi\in\Pi_P^{flex}}J(\pi)\le \min_{\pi\in\Pi_E}J(\pi).
$$

유연 공유의 최적값이 나쁘지 않다는 이 관계는 현행 P0의 성과에 대한 보장이 아니다. 전용 권리로 정보, 권한, 실제 처리비용, 물리 제약이 달라지면 정책집합이 달라진다. 그런 경우 차이를 별도 실험으로 분리한다.

### 5.5 F4: 공용품이 없는 음성대조

[자체 재구성] A의 BOM은 C_A+U_A, B는 C_B+U_B로 변경한다. C_A와 C_B는 다른 승인 품목이며 상호 대체 금지다. C_A=C_B=2개, U_A=U_B=2개, 양쪽 작지 각 2건(제품 1개), 운송 조건과 공개 수요 동일. P0/P1/P2/P3의 예상 완료수는 A=2, B=2, C_A=C_B=0 잔량, 차용 이벤트 0, 공용권 부여 이벤트 0이다. 초기 품목 벡터를 동일하게 유지하며 공용 여부만 별개의 fixture에서 구성한다. NC에서 정책의 권리 코드가 작지 순위나 난수 흐름을 바꾸면 구현 오류다.

추가 NC: C라는 동일 품목은 있지만 A→B 수송 경로가 금지되거나 도착 시간이 필요 시점을 넘는 경우. 이미 존재하는 정상 공급은 유지하되 차용으로 이동한 것으로 기록하지 않는다. 이때 on-hand 수량 합이 동일하다는 이유로 공유 완료가 늘면 물류 제약 위반이다.

### 5.6 최소 실행 가능 재현 코드

아래는 F2와 F3의 자체 작성 Python 3 코드다. 원본 벤더 소스가 아니며, 위와 같이 F2는 이번 채팅의 JavaScript 정수 열거로 수치 확인했다. 전체 Python 코드를 TAKT에 연결하거나 실제 판을 구동하지 않았다. 벤더 문서의 부분 충족 경고에서 착안한 회귀 테스트다. 코드와 표는 동일 실물량 보존을 검사한다.

~~~python
def f2(q):
    # A1..A4 claim first. A has only 2 complete kits by the end.
    r_a = min(4, q)
    r_b = min(2, max(0, q-r_a))
    p0 = min(2, r_a) + min(2, r_b)
    ea = (q+1)//2
    eb = q-ea
    p1 = min(2, ea) + min(2, eb)
    assert 0 <= p0 <= q and 0 <= p1 <= q
    return q, p0, p1, q-p0, q-p1

rows = [f2(q) for q in range(7)]
assert [r[1] for r in rows] == [0,1,2,2,2,3,4]
assert [r[2] for r in rows] == [0,1,2,3,4,4,4]

def f3(cap, donor_floor):
    q = 4
    a, b = 2, 2
    loan = min(max(0, b-donor_floor), cap, 4-a)
    a += loan
    b -= loan
    assert a+b == q
    # A can finish four; B has no private component.
    completed = min(4, a)
    return completed, q-completed

assert f3(0,2) == (2,2)
assert f3(1,1) == (3,1)
assert f3(2,0) == (4,0)
for row in rows:
    print(row)
~~~

기본적인 주문완료 조건과 수량 소진만 검증한다. 이 모델의 시각 단위는 검토 기간 2개이며 30초씩 실제 차량·정지 비용을 평가하는 판이 아니다. 실제 지각/정지비용의 numeric 결과는 not found.

## 6. 현장 절차를 TAKT에 접목하는 작은 구현 설계

### 6.1 재고 보호권의 상태 머신

[자체 제안] Microsoft 가상 풀/재할당, Oracle 제조 작지 force unassign, Frappe 창고 이동 및 SAP 기간 만료의 실제 기능을 최소 설계로 조합한다. 근거: https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/inventory-visibility-allocation ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html ; https://docs.frappe.io/erpnext/stock-reservation-for-work-order ; https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/963701d4c4f948f988625fa4e2460a41.html

| 상태 | 뜻 | 다음 이벤트 |
|---|---|---|
| FREE | 실물 사용 가능, 미배분 | protect / reserve |
| PROTECTED(p) | 공장 p에 배정된 잔량, 아직 작지에 미연결 | reserve / expire / reallocate |
| RESERVED(o) | 작지에 연결된 예약량 | release / commit shipment / local consume |
| COMMITTED | 실제 출고 계획 확정, 취소 불가/제한 | load / 승인된 취소 |
| IN_TRANSIT | 실제 차량에 적재된 물량 | unload |
| AT_DESTINATION | 목적지 입고, 기존 상태/권리 규칙 반영 | consume 또는 승인된 재이동 |
| CONSUMED | 배치에 투입 | 기존 생산 로직 |

상태는 물리 재고와 권리 상태의 직교 조합으로 구현할 수 있다. 표를 실물 재고를 매번 복사하는 7개 저장소로 구현할 필요는 없다. 동일 실물에 여러 권리 계층이 있는 경우 leaf 권리 합으로 부모 물량을 한 번만 집계한다.

공용 재고 보존:

$$
I^{usable}_{\ell i}=F_{\ell i}+\sum_p G_{\ell ip}+\sum_o R_{\ell io}+\sum_v M_{\ell iv}^{committed}
$$

각 항은 중복 없는 물리 수량의 상태 분할 [개]. 이미 실제 적재된 물량은 $I$에 없고 $T_{vi}$로 이동한다. 품질 보류 등 비가용량은 따로 분리한다. $G$는 그룹 quota의 아직 미예약 잔액, $R$은 작지 예약, $M$은 출고 확정 후 아직 적재되지 않은 수량이다. 예약된 작지를 적재할 때 $R$ 또는 $M$에서 해당 양을 한 번 차감한다.

공급원별 실제 재고 수불의 일반 형태:

$$
I_{\ell i}(t+1)=I_{\ell i}(t)+in_{\ell i}(t)+prod_{\ell i}(t)-out_{\ell i}(t)-use_{\ell i}(t)-scrap_{\ell i}(t).
$$

권리 변경 이벤트는 이 수불의 입출고가 아니다. 네트워크 실물 보존, 중복 차감, 음수 및 배치 BOM 일치 테스트를 모두 기존 물리 상태에 대해 수행한다.

### 6.2 재배정 워크플로와 책임 코드

[자체 제안] 현장 제조 작업대의 운영 순서(우선순위→부족조회→자재 재배정→release/hold)를 시뮬레이터 결정 로그로 구현한다. 출처: https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/overview-of-work-order-material-availability-workbench.html

1. 배분 검토 시각에 공용 eligibility 및 현재 공개 수요 스냅샷을 확인한다.
2. 부족한 작지의 나머지 필수품과 라인·수송 가능성을 확인한다. 모든 SKU를 채울 수 있는 후보를 우선 표시한다.
3. 기존 확정 출고, 품질 보류, donor의 firm 작지 및 보호 하한을 제외한다.
4. 공급원에 있는 미사용 권리라면 명시적 reallocate를 기록한다. 다른 공장에 있는 실제 물량이면 transfer 후보를 만들고 차용만으로 목적지 재고를 올리지 않는다.
5. 같은 차량과 법규 아래 후보 운송을 확정한다. 승인 불가 시 이유코드를 남긴다.
6. 입고·소비·예약 회수·만료를 각각 기록한다. 미완료 외부 작지는 삭제하지 않는다.

권장 사유 코드(설계안): NO_COMMON_SKU, REVISION_NOT_APPROVED, QUALITY_HOLD, NO_DONOR_SURPLUS, DONOR_FIRM_DEMAND, LOAN_CAP, KIT_OTHER_PART_MISSING, NO_LEGAL_ROUTE, ETA_AFTER_NEED, NO_TRUCK_CAPACITY, PROTECTION_EXPIRED, REASSIGNED, CONSUMED. 각 이벤트에 tick, review_id, item, origin, destination, donor, receiver, work_order_id, quantity, 이전/이후 권리, 실물 상태, policy_id를 남긴다. 수량 권리의 감사 추적이며 실물 로트 이력이라고 표시하지 않는다.

### 6.3 실제 이동: 언제 차용을 허용할 것인가

[자체 제안] B 위치에서 A로 실물을 보내야 한다면 $b_{BA}$의 권리 상한뿐 아니라 동일 fleet에서 실행 가능한 $x_{B\to A,i,v}(t)$ [개]가 있어야 한다.

$$
0\le\sum_v x_{B\to A,i,v}(t)\le\min\{b_{BA}, I_{Bi}^{eligible}(t)\},
$$
$$
\sum_i volume_i\,x_{B\to A,i,v}(t)\le cap_v^{remaining}(t),
$$
$$
\mathrm{arrival}_{B\to A,v}(t)\ge t+\mathrm{load\_time}+\mathrm{travel\_time}+\mathrm{unload\_time}.
$$

부피 [m³/개], 차량 가용 용적 [m³], 시간 [틱]. 실제 엔진에 중량/도크/포장/도로/법정 휴식 조건이 있다면 함께 적용한다. 위 도착 시간은 하한이며 대기·휴식 등은 추가된다. 도착 후에만 현장 재고로 사용할 수 있다. 목적지 납기보다 늦는 이송도 기존 장부상 유리할 가능성은 있지만 on-time을 달성한다고 표시하지 않는다. 실제 비용을 그대로 계상한다.

유럽 판의 법적 근거는 Regulation (EC) No 561/2006 Arts. 6–8, https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ . 내부 brief의 연속운전 540틱, 일일 운전 1080틱, 휴게 90틱, 일일 휴식 1320틱은 기존 구현 값이다. 예외, 주간 한도, 특별 규정 등 전체 법령 검증은 별도 과제다. 북미·한국·일본 판 역시 기존 적용 법규를 바꾸지 않는다.

## 7. 동일 물량·차량 실험의 현장형 판정 계약

### 7.1 실험 설계

[자체 제안] 기준 P0은 현재 실제 코드의 공유 방식 그대로이다. P0이 FCFS라고 사전에 단정하지 않는다. P1은 공용품의 그룹 보호만 바꾼다. P2는 P1+제한 차용, P3는 firm 예약 및 법규를 유지하면서 완전 키트 우선으로 배분하는 개선 공유, P4는 물리 적치/경로를 바꾸는 별도 대안 실험이다. NC는 공용품 없음 또는 접근 경로 없음이다.

| 통제 대상 | 1차 순수 권리 실험 |
|---|---|
| 초기 상태 | 동일 판, 허브/공장/품목별 실물 재고, 차량과 진행 중 배송, 운전시간 카운터, WIP |
| 외부 수요 | release, 수량, 납기, BOM, 작업지 ID 동일. 주문 hold는 지각/미완료 분모에서 삭제하지 않음 |
| 보충 | 같은 외생 입고/공급 능력 및 품목별 초기량. 공급원 생산이 내생적이면 외생 tape의 소규모 메커니즘 시험과 실제 end-to-end 시험을 분리 |
| 물류 | 같은 차량 수·종류·용량·경로·도크·운전 규칙, 운송량·사용량은 정책 결과 |
| 비용 | 정지·지각·트럭·재고 등 현재 장부의 산식·단가 유지 |
| 기간 | Leipzig 24,780틱, 30초/틱; 동일 시작·종료 |
| 정보 | 동일 관측 시각의 수요·공급·ETA, 미래 난수 값은 제외 |
| 정책 선택 | 학습용 시드에서 quota/하한/차용 한도 및 검토창 사전 확정. 홀드아웃 짝 시드에서 평가 |

제안된 검토창은 BMW TACHO의 30틱 정보 갱신을 감도 후보로, JIS 360–960틱의 시간 규모는 보호 창 후보로 사용할 수 있다. 해당 수치는 특정 현장 정보이고 채택 기준은 not found. 모든 팔에 동일 관측/계산 기회를 주고 시뮬레이터가 실제로 실행할 수 있는 주기를 측정한 뒤 결정한다. SAP의 week bucket을 그대로 쓰면 8.6일 판에 너무 적은 검토 기회가 생길 수 있다는 것은 이 연구의 설계 판단이다.

2차 보충 제약 실험: 기준 $B_0$를 프로젝트에서 정의한 뒤 예컨대 $B/B_0=0.6,0.8,1,1.2$를 사전 등록할 수 있다. 이 숫자는 실무 실측값이 아니라 **임의 실험 격자**다. 각 예산 내부에서 동일 SKU별 초기량·외생 공급 능력·fleet으로 비교한다. 예산 정의 자체가 없으면 공급량 상한 변경이라는 명시적 대안 실험이다. 같은 예산으로 품목 믹스까지 최적화하는 실험은 별도의 질문이다.

### 7.2 기존 장부를 바꾸지 않는 비용/서비스 정의

내부 TAKT 조건(사용자 질문 및 00-PROJECT-BRIEF.md; 공개 URL 없음):

$$
J_{old}=C_{idle}+C_{late,closed}+C_{truck}+C_{hold}+C_{other},
$$

$$
C_{idle}=\sum_{t=0}^{H-1}\sum_p r_{p,t}^{idle}\,\mathbf1\{\text{기존 엔진의 자재부족 정지 조건}\},
$$

$$
C_{late,closed}=\sum_{o:f_o\le H}q_o r_o^{late}[f_o-d_o]^+.
$$

$H$ 종료 틱, $f_o$ 실제 종료 틱(미완료 미정), $d_o$ 납기 틱, $q_o$ 작지 수량 [제품 개], $r_o^{late}$ [화폐/(틱·제품 개)], $r_{p,t}^{idle}$ [화폐/틱]. 엔진의 실제 정지 조건과 집계 경계를 유지한다.

$$
\mathcal D_H=\{o:\text{기존 실행기간 내 due가 도래한 작지}\},\qquad
OTIF_H=\frac{\sum_{o\in\mathcal D_H}\mathbf1\{f_o\text{ 존재},\,f_o\le d_o\}}{|\mathcal D_H|}.
$$

분모가 0이면 N/A. 미완료 작지를 분모에서 지우지 않는다. 수량 fill rate 및 부품 배분률은 별도 지표일 뿐 OTIF 대체가 아니다. 실제 기업의 MMOG/LE LK03 KPI 전문 수식은 이번에 확보되지 않았으므로 이 정의를 업계 표준 OTIF라고 선언하지 않는다.

기말 미완료 비용 편향을 확인하기 위한 진단(원 장부 변경 아님):

$$
C^{LB}_{open}(H)=\sum_{o:\mathrm{open\ at\ }H,\,d_o<H}q_or_o^{late}(H-d_o),
$$

$$
J_{diag}=J_{old}+C^{LB}_{open}(H).
$$

현재 장부에서 기말 미완료 지각 작지에 지각비용이 0인 문제를 감시한다. $C^{LB}_{open}$은 앞으로 종결될 경우의 최소 누적 지각 추정에 해당하며 실제 미래 종결비용이 아니다. 비용만 좋아지고 완료수·미완료가 악화되면 채택하지 않는다. 실제 재고가 있는데 보호권 때문에 조립 못한 경우 원 장부 조건을 임의 변경하지 말고 별도 원인 코드를 기록한다.

### 7.3 공용권으로 묶인 재고와 단순 부족의 분리

[자체 제안] 모든 shortage에 대해 다음 이유를 구분한다. 기존 보고서에서 정의한 remnant/stranded 개념을 현장 WMS/APS의 상태와 연계한 것이다.

| 유형 | 판단 기준 | 권리 변경으로 해소 가능? |
|---|---|---|
| 물리 부족 | 접근 가능한 승인 실물량 부족 | 아니오 |
| 키트 부족 | C는 있으나 다른 필수 부품 부족 | 현재는 아니오 |
| 수송 부족 | C가 다른 위치에 있고 시간/법적 경로가 부족 | 권리만으로 불가 |
| 권리 부족 | 동일 실물·정보·법규에서 예약권만 해제하면 완성 가능 | 가능 |
| 정당 보호 | 보호창 내 donor의 실제 확정 수요를 지키기 위해 보유 | trade-off, 반드시 stranded는 아님 |
| 미사용 보호권 | donor가 보호창 안에 쓰지 않은 권리로, receiver 완성 가능 작지를 막음 | 회수/차용 후보 |

검토시점 $t$에서 동일 물리 상태·공개 정보·운송/라인 한도를 유지한 작은 키트 할당 문제를 푼다. 권리 제한 적용/해제 시 최대로 완성 가능한 작지 수를 $K_R(t)$, $K_F(t)$라 두면

$$
\Delta K_{right}(t)=K_F(t)-K_R(t)\ge0.
$$

$\sum_t\Delta K_{right}(t)$는 [작지·검토회수]이며 동일 작지를 여러 번 셀 수 있다. 실제 고유 작업지 수를 별도로 집계한다. 검토 시각 사이 길이가 다르면 $\sum_t\Delta K_{right}(t)\Delta t$ [작지·시간]으로 계산한다. 보호로 가용했던 실물량 중 donor가 보호 창 안에 쓰지 않았고 상대의 합법적 완성 키트를 막은 양을 $Z_{\ell i}(t)$로 정의하고, 중복되지 않게 최대 매칭 후 $\sum_{t,\ell,i} Z_{\ell i}(t)\Delta t$ [개·시간]을 보고한다. 실제 사용 여부는 사후 진단으로만 활용하고 정책 결정에는 미래 실현값을 노출하지 않는다.

권리 부족의 수량 진단은 Oracle의 material availability/force assignment 및 Microsoft의 allocation balance에 대응하는 본 연구 제안이다. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/inventory-visibility-allocation

### 7.4 짝 시드 및 반증

기존 판정 계약을 우선한다. 실제 허용 총비용·OTIF 마진과 필요한 시드 수는 이번 조사에서 not found. 다음은 보조 지표로 사전 등록하는 설계이다. 각 짝 s에서 $\Delta J_s=J_{s,P}-J_{s,P0}$, $\Delta O_s=OTIF_{s,P}-OTIF_{s,P0}$, $\Delta N_s=N^{closed}_{s,P}-N^{closed}_{s,P0}$를 기록한다. 독립적인 짝 차이에 대해 평균 및 표준오차는 $\bar\Delta=\sum_s\Delta_s/n$, $SE=\sqrt{\sum_s(\Delta_s-\bar\Delta)^2/(n(n-1))}$이다. 기존 연구의 시드 계약을 그대로 읽어 적용하고 외생 난수의 이벤트별 흐름을 유지한다. 예산별/판별 비교가 늘어날수록 사전 판정 및 홀드아웃을 사용한다. 동일 시드 문자열이 같은 외부 난수 이벤트를 보장하지 않을 수 있어 입력 로그도 비교한다(설계 제안; 기존 보고서의 paired 연구 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X013/webgpt.md).

| 결과 | 판정 |
|---|---|
| P1/P2의 완료수 증가, 기존 비용·정시율 계약 통과, 신규 법규 위반/blocked 작지 없음, 회피 가능 stranded 증가 없음 | 해당 예산/판에서 후보 채택 |
| P1/P2의 총완료 개선을 P3가 재현 | 기존 공유 배분 규칙의 문제; 물리 격리 우위 증거 아님 |
| P2가 P1보다 높은 완료수와 낮은 stranded | 제한 차용의 이점 지지 |
| 공장 한쪽 서비스만 개선, 전체 완료수 증가 없음, 다른 쪽 부족 증가 | 재분배에 불과; 핵심 가설 기각 또는 별도 형평성 목적 |
| 권리 때문에 실물 재고를 묶고 완성 가능한 작지가 막힘 | P1/P2 부작용; 해당 설정 기각 |
| 기존 장부만 개선, 종료시 미완료/기말 지각 진단 악화 | 장부 편향; 채택 금지 |
| 공용품 없음 NC에서 차용·권리 부여·성과 차이 발생 | 구현 오류, 비교 무효 |
| 불가능한 운송·BOM 불일치·외부수요/물량 변조 | 비교 무효 |
| 공용 경쟁 충분히 있는 조건에서 충분한 정밀도로 유의미한 완료 개선을 배제 | 해당 판·예산 가설 반증 |
| 표본이 부족하거나 차이 구간이 넓음 | 미결, 성능 개선이라고 발표 금지 |

운영 실무에서 공장 서비스 보장을 목표로 할 수는 있으나, 기존 장부·작지 완료를 보존하는 사용자 질문에서는 이를 독립 목적함수로 바꾸지 않는다.

## 8. 실무와 학술 사이의 차이, 연구 공백 및 우선순위

| 축 | 주기검토 ATO 논문(기존 보고서) | 조사된 산업 시스템의 특징 | TAKT의 연결 방법 |
|---|---|---|---|
| 시간 | 일정 review와 lead time, 즉시 조립 등의 가정 | call-off/ETA/피킹/수송/작지 release, 여러 계획 시간창 | 30초 물리 시간과 예약 검토 시간 분리 |
| 공용성 | BOM matrix에서 동일 component | 품목-공장-위치-사용 권한-품질 차원 | 승인된 공용 교집합, 실제 도달 가능성 |
| 보충 | base-stock 투자 예산 | supplier capacity, 확정 발주, ATD, 안전재고, 수송 lot | 재고투자·실물량·fleet 제약을 별도 명시 |
| 배분 | FCFS, 최적 구성 및 보상 | 보호그룹, 순위, 수동 예외 승인, 만료·재배정 | P0/P1/P2/P3의 좁은 변경으로 비교 |
| 서비스 | Type-II 수량 서비스/보상 | 재고 충족률·공급 계획 KPI·완전/부분 자재 가용 표시 | 작지 OTIF·완료수 및 정지비와 별도 |
| 실물 분리 | 모형의 동일 component를 다른 재고로 모델 | 실물 창고 위치, 수송 주문, 물류 단위 및 추적 상태 | 가상 rights와 물리 이동을 다른 사건으로 모델 |
| 실행 데이터 | 표본 수요/리드타임 | 거래 데이터와 재고 수불, 보호·공급 로그 | 이벤트 상태 스냅샷 및 원인 코드 |

학술 배경 출처: Deza et al. (2018), Annals of Operations Research, https://doi.org/10.1007/s10479-017-2507-2 ; 기존 편 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X013/webgpt.md . 산업 근거: Oracle ASCP https://docs.oracle.com/cd/E18727_01/doc.121/e13358/T309464T471624.htm ; Oracle Manufacturing https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/overview-of-work-order-material-availability-workbench.html ; Microsoft https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/inventory-visibility-allocation ; SAP deployment https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/09154e4f345c46edb1d74f782be4d9bd/e95911819a524a05854c7afd07bd5876.html ; Volkswagen EDI https://volkswagen-group-business.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_onboarding/EDI_Implementation_Guideline_within_the_logistics_supply_chain_EN_V1.pdf . 연결 방법 열은 자체 제안이다.

**확립된 내용:** 특정 ERP의 할당/재할당/보호/예약 기능과 제조 작지의 부분 부족 관리 기능이 공식 자료에 명시되어 있고, 실제 자동차 산업에는 공급 차질 통지와 계획·운송·재고 정보 교환 규정/관행이 존재한다. 출처는 §2–3에 제시했다.

**실무 사례/일반화 제한:** 제조사/벤더가 보고한 계획·물류 혁신 성과와 실제 운용 시간척도는 존재하지만 개별 공용품 분리 정책의 통제된 성과와는 다르다. 업체 소개의 '최대' 개선 수치 및 비용 개선은 인과 검증에 쓸 수 없다. 출처는 §4의 표.

**가설/논쟁적 지점:** 그룹 보호가 주문완료와 서비스에 유리한지는 기존 순위, 수요와 키트 준비의 상관, 공급 경로, 재배정 속도에 따라 달라진다. F1–F4는 가능성과 반례를 보이는 자체 예제다. 물리 분리 자체가 항상 좋다는 주장은 지지되지 않는다.

**확인하지 못한 항목 및 결정한 범위:** (1) 두 실공장의 공용품 승인 및 실제 재고/운송/예약 로그, 구매 예산 임계값, 동일 조건의 직접 대조 성과, 업계 대표 보호율, Deza 원 전체 인스턴스/코드의 신규 공개 위치: not found. (2) 유료 MMOG/LE 전체 카탈로그, 개별 VDA·IATF·ISO 전문 조항을 전수 확인하지 못했다. (3) BMW/VW PDF 본문 텍스트는 열람했으나 관련 페이지 screenshot 요청이 캐시 오류로 실패하여 페이지 시각 검증은 not found. (4) 일부 SAP·Siemens·Fed 페이지는 검색 인덱스의 공식 발췌를 읽었지만 직접 페이지 열기가 실패했다. (5) 본 보고서는 사용자 요청에 따라 학술 반복을 줄이고 자동차 OEM·공급망 표준·벤더의 운영 기능을 우선했다. 실제 TAKT 코드를 수정하지 않았고 실제 판을 실행하지 않았다. 예시 보호량, 예산 격자, 상태·이벤트·판정 지표는 본 연구의 제안이다.

**실행 순서의 권고:** 공용 SKU와 경합을 먼저 계측하고, 보호/차용을 작은 회귀시험에서 검증한 다음, 기존 장부·법규·외부수요를 그대로 둔 짝 시드 실험을 수행한다. 현장 시스템의 유사 기능 존재는 개발할 이유를 설명하지만 채택 판정을 대신하지 않는다.

## 9. 이 관점이 우리 사례에서 바꾸는 것 → 근거 URL

| TAKT 권고 | 직접 지지하는 원문 URL |
|---|---|
| 공용 BOM 승인, 위치·품질·실물 추적 ID와 가상 배분권을 분리 | https://www.iso.org/standard/88847.html ; https://ref.gs1.org/ai/ ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/batch-disposition-codes |
| 가상 공용 풀 및 그룹 보호량, 재배정/소비/해제를 별도 원장으로 구현 | https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/inventory-visibility-allocation ; https://docs.frappe.io/erpnext/stock-reservation-for-work-order |
| firm/soft와 보호 기간을 분리하고 donor 하한·차용 상한 적용; 벤더의 예시 20%를 최적값으로 사용하지 않음 | https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fascp/guidelines-for-allocating-supply-in-a-hierarchy.html ; https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/963701d4c4f948f988625fa4e2460a41.html |
| 부품 fill rate가 아닌 완전 키트 및 작지 완료수로 평가; 부분 충족의 반례를 회귀 테스트 | https://docs.oracle.com/cd/E18727_01/doc.121/e13358/T309464T471624.htm ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/overview-of-work-order-material-availability-workbench.html |
| 가상 권리 재배정과 실제 stock transfer를 분리하고 동일 fleet·합법 경로 보존 | https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/09154e4f345c46edb1d74f782be4d9bd/e95911819a524a05854c7afd07bd5876.html ; https://volkswagen-group-business.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_onboarding/EDI_Implementation_Guideline_within_the_logistics_supply_chain_EN_V1.pdf ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| 외생 주문과 공급 약속 버전, 부족 사유와 예상 도착을 기록; 실제 입고와 약속 공급 구분 | https://www.odette.org/resources/digital-messaging ; https://catenax-ev.github.io/docs/Titan/standards/CX-0128-DemandandCapacityManagementDataExchange ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/inventory-visibility-reservations |
| BMW 현장 시간척도를 감도 후보로만 사용, 특정 실공장 보호량이나 보편적 비율로 단정하지 않음 | https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 ; https://www.sap.com/documents/2025/04/a8dd5043-027f-0010-bca6-c68f7e60039b.html |
| 같은 실물 재고·차량·수요·기존 장부의 P0/P1/P2/P3와 NC에서 반증; 실공장 분리 우위 수치는 not found | https://docs.oracle.com/cd/E18727_01/doc.121/e13358/T309464T471624.htm ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html ; 본 보고서 §5–7 자체 유도; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X013/webgpt.md |
