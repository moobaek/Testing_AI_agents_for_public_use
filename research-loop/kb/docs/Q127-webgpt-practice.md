---
id: Q127-webgpt-practice
question_id: Q127
domain: logistics
source: webgpt-practice
title: 서플라이어 파크 — 라인 옆 버퍼의 하한 · 상한과 2시간마다 다시 짜는 배송
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q127 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 자동차 공급업체 단지의 라인 공급 우선순위: 안전재고 도달시간과 차량 BOM 완결성의 현장 적용

조사일: 2026-11-29 (한국 시간). 관점: 자동차 OEM·부품 공급업체의 운영 규정, 산업 가이드라인, EDI, ERP/WMS의 구현 의미, 실제 운영 사례와 적용 가능한 계측·시험.

## 0. 결론과 조사 범위

**안전재고 도달시간(TSS)을 차량 BOM 우선순위로 일괄 교체하는 것은 현장 근거로 정당화되지 않는다. 먼저 보충계약 유형을 구분하고, 확정된 수요의 재고 부족 위험을 보호하되, 순서가 확정된 주문에 대해서는 전체 필수 부품의 가용성과 납품 순서 충족 여부를 함께 판단하는 것이 타당하다. 같은 차량에 들어가는 부품을 같은 트럭에 싣는 것은 별도의 선택이다.**

| 판단 | 현장 근거 | 근거의 한계 |
|---|---|---|
| 품목 수량 기반 보충과 주문·차량 순서 기반 공급은 구분해야 한다 | SAP Automotive의 summarized JIT call과 sequenced JIT call; Odette의 주문·재고관리 지침 | 두 방식 사이의 최적 배차 점수를 규정하지 않는다. https://help.sap.com/docs/SAP_ERP/15f6005df5a343d096f63b554e47e14a/07d5c353b677b44ce10000000a174cb4.html ; https://www.odette.org/process/ordering |
| 계약된 재고 상·하한을 지키는 것과 확정 호출에 맞춰 배송하는 것은 다른 성과 | Odette/AIAG LK03 v2.01 | 우리 작지 정시율과 납품정확도는 동일 지표가 아니다. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| 차량 순서가 필요한 경우에도 반드시 공급업체에서 차량별로 한 트럭에 묶을 필요는 없다 | BMW Leipzig의 현장 공급센터, Škoda의 창고 및 좌석 공급 사례 | 대상 품목과 공장 내 물류 구조에 한정한다. https://www.press.bmwgroup.com/usa/article/detail/T0017458EN_US/statement-by-dr-norbert-reithofer-opening-of-the-bmw-plant-leipzig-press-conference?language=en_US ; https://www.skoda-storyboard.com/en/press-releases/skoda-auto-opens-automatic-small-parts-warehouse-at-main-plant-in-mlada-boleslav/ |
| 2시간 정기 재계획이 모든 순서공급 계약에 충분하다고 볼 수 없다 | VW Autoeuropa에서 보고된 확정 순서 및 반응시간; BMW 계약의 긴급 통보 조항 | 예외 발동 방식은 TAKT의 시험 가설이다. https://www.automotivelogistics.media/sustainability/volkswagen-autoeuropa-sharpens-its-logistics-efficiency/2592351 ; https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf |
| 표준화된 TSS 대 BOM 점수의 직접 우열, 절감률, 최적 가중치 | **not found** | 공급계약과 정보 수준을 동일하게 통제한 공개 head-to-head 실험을 확보하지 못했다. |

### 0.1 기존 조사와의 역할 분담

GitHub 플러그인으로 먼저 읽은 일반 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q127/webgpt.md (읽은 파일의 blob SHA: d01036f01d25062a0011665189821cc08eef6dba). 해당 보고서는 IRP, ATO, 키팅, 최적화, 재고수지, 합성 반례, 종료 장부, 짝 비교를 이미 상세하게 다룬다. 본 보고서는 이를 반복하는 대신 **실제 납품 호출, 계약상 측정점, 확정정보와 예측정보의 구분, 벤더의 부품 가용성 검사, 실제 공장의 공급 방식과 정보갱신 주기**를 추가한다. 기존 문헌 중 Wang & Chen은 질문의 기준점으로만 사용하고, 나머지는 가능한 한 새로운 산업 자료를 사용했다.

기준 논문: Yu Wang, Feng Chen (2019), “Packed parts delivery problem of automotive inbound logistics with a supplier park”, Computers & Operations Research 101, 116–129. 중국 자동차 제조사의 공급업체 단지, 부품 포장 단위, 버퍼 상·하한, 2시간 재계획 및 단일 품목 shipment와 다품목 배송의 비교를 다룬다. 출판사 공개 설명과 기존 보고서에서 확인되는 것은 경로·운송시간의 개선이며, 동일 차량 BOM 합짐 우선이 TSS보다 낫다는 독립적인 실험은 아니다. 본 보고서에서는 원 연구의 수치나 알고리즘을 새로 확보한 것으로 취급하지 않는다. https://doi.org/10.1016/j.cor.2018.09.004 ; https://www.sciencedirect.com/science/article/abs/pii/S0305054818302430

### 0.2 증거 판정 방법 및 한계

- **표준/계약:** 산업협회가 정의하는 메시지·평가 방식, OEM이 공개한 구매·물류 계약 조건. 해당 문서 또는 계약의 적용 범위 안에서만 규범적이다. 특정 버퍼 시간이나 배차 알고리즘이 모든 OEM에 의무라고 확대하지 않는다.
- **벤더 기능:** 공식 제품 문서가 설명하는 정보모형과 동작. 소프트웨어가 그 기능을 제공한다는 증거이며, 특정 공장이 해당 모듈을 사용하거나 도입효과가 입증됐다는 증거는 아니다.
- **사례:** OEM 보도자료, 관계자 인터뷰, 산업 협업 실증 논문. 현장 수치와 그 분모·대상을 기록한다. 성공 사례의 보고 수치를 정책 간 인과효과로 바꾸지 않는다.
- **제안:** 위 근거로부터 TAKT에 구현할 정의·시험을 설계한 것이다. 산업표준 수식이나 실측 결과라고 주장하지 않는다. 외부 확인을 못 한 항목은 not found로 명시한다.

검색 범위: Odette·AIAG·VDA·UNECE·IATF, Toyota·BMW·Škoda 공식 자료, SAP·Oracle·ERPNext의 공식 문서, 부품업체의 공개 물류 매뉴얼, 자동차 물류 전문지의 관계자 인터뷰, 자동차 OEM의 실증 연구. 딥리서치 미사용. 공개 PDF 본문을 확인하고 LK03, INVRPT 및 IATF 문서의 해당 페이지 이미지를 확인했다. 일부 BMW/공급업체/Chalmers PDF는 페이지 이미지 호출이 cache miss였으나 검색으로 노출된 본문 텍스트를 활용했다. SAP Help의 일부 페이지는 직접 열기에 읽을 수 있는 본문이 없어 공식 검색 색인과 SAP Learning의 설명으로 대조했다. 유료 표준 전문, OEM 비공개 계약·실제 EDI 트래픽·실제 배차 소스는 확보하지 못했다. 아래 판정은 공개 확인 범위 내의 결론이지 업계 전체의 부존재 증명이 아니다.

TAKT 전제: 질문과 프로젝트 내부 00-PROJECT-BRIEF.md(2026-11-28, 잠정 내부 기록). 30초/틱, Leipzig 예시 24,780틱, 합산 품목별 재고, 모든 필수부품을 확보해야 배치 시작 가능, 정지비·완료시 청구 지각비·차량비·보유비, 동일 시드 비교. 내부 내용의 공개 검증 URL: not found. 본 보고서는 실제 시뮬레이션 실행 또는 엔진 코드 변경을 수행하지 않았다.

## 1. (a) 현장에서 결정하는 대상과 의사결정 시점의 정보

### 1.1 'BOM을 함께'라는 말은 현장에서 적어도 네 가지 다른 작업이다

| 작업 | 운영 단위 | 실제 의미 | TSS와의 관계 |
|---|---|---|---|
| 수량 기반 보충, Kanban, summarized JIT | 품목 × 소비 위치 × 포장 | 소진에 맞추어 여러 차량에 공통인 부품을 보충 | 품목별 재고위험 우선의 자연스러운 적용 대상 |
| 순서 기반 JIT/JIS | 호출 × 순서번호 × 부품그룹 또는 모듈 × 인도시점 | 확정된 차량 생산 순서에 맞게 필요한 부품을 공급 | 단순 재고량만으로는 올바른 순서인지 알 수 없다 |
| 작업지시 전체 부품의 가용성 검사 | 작지 × BOM × 소요일시 | 해당 작지에 모든 필수부품을 배분할 수 있는지 확인 | 다른 작지의 재고를 빼앗지 않는 완결성 검사 |
| 물리적 합짐·키팅 | 배송·트럭·용기·키트 | 같은 차량/주문의 부품을 한 적재 단위 또는 키트로 구성 | 추가 운송·분류·포장·공간 제약을 수반하는 별도 선택 |

근거: SAP ERP Automotive, JIT Inbound의 두 호출 유형 https://help.sap.com/docs/SAP_ERP/15f6005df5a343d096f63b554e47e14a/07d5c353b677b44ce10000000a174cb4.html ; SAP Learning, Operating Supply to Customer Processes in SAP Solutions – Just-in-Time/Just-in-Sequence https://learning.sap.com/courses/describing-sap-for-automotive-supply-chain-and-manufacturing/operating-supply-to-customer-processes-in-sap-solutions-just-in-time-just-in-sequence_ffa985cf-33e4-477e-a5e1-09608dcf5ed2 ; SAP S/4HANA 생산오더 가용성 검사 https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/34de0103497c4b80a7c7fbf6952ff971/28a1b1ef9dd6455ea4e86d45208fdc80.html .

이 구분은 중요하다. 차량 순서가 같은 두 호출이 동일 트럭에 실려야 한다는 의미는 아니며, 반대로 하나의 배송이 여러 차량의 공용부품을 공급하는 것도 가능하다. 이는 호출의 단위와 운송의 단위를 분리한 해석이다. SAP Learning의 설명에서도 JIT 수량·컨테이너 기반 호출과 차량 참조를 포함하는 JIS 호출을 구별하며, JIS에서 생산 자체와 후속 포장/배송의 순서화가 항상 동일 작업인 것은 아니다. https://learning.sap.com/courses/describing-sap-for-automotive-supply-chain-and-manufacturing/operating-supply-to-customer-processes-in-sap-solutions-just-in-time-just-in-sequence_ffa985cf-33e4-477e-a5e1-09608dcf5ed2

### 1.2 확정 호출은 미래 BOM 전체를 아는 것과 다르다

Odette의 ordering 설명에서 자동차 업계는 장기간 공급계약에 대해 수시 갱신되는 납품일정과 확정 호출을 이용한다. 중장기 예측은 용량·생산 계획에 활용하고 단기 확정 호출은 실행 지시로 구별한다. 자료에 언급되는 예측 범위는 통상 6~12개월이지만, 개별 공장의 확정 순서 공개 기간이 6~12개월이라는 뜻이 아니다. https://www.odette.org/process/ordering

UN/EDIFACT DELJIT(UN/CEFACT D.18A, 2018-05-04)는 배송 일정의 구체적 시간·순서를 전달하는 메시지로 설명된다. 원문 주소 직접 열기에 제한이 있었고 공개 색인의 기능 정의를 확인했다. https://service.unece.org/trade/untdid/d18a/trmd/deljit_c.htm

다음은 산업 메세지에서 착안한 TAKT 관측정보 계약(신규 제안)이다. EDI 필드의 일대일 구현 사양이 아니다.

| 데이터 | 필드 예시 | 배차에 사용할 정보 | 위험 |
|---|---|---|---|
| 중장기 예측 | forecast_id, issued_at, part, day_bucket, quantity | 소비율, 생산계획의 상·하 범위 | 아직 확정되지 않은 차량 순서나 작지를 알고 있다고 가정 |
| 확정 수량 호출 | call_id, version, issue_tick, item, quantity, required_tick, delivery_point | 필요한 개수와 납기 | 예측과 호출을 더해 이중 계상 |
| 확정 순서 호출 | sequence_ref, version, production_ref, component_group, required_tick, delivery_point | 해당 모듈·차량 참조, 순서 및 소요시점 | 동일 주문 전체 BOM이 모든 공급자에게 공개된다고 가정 |
| 출하 통지(ASN) | shipment_ref, call_ref, shipped_qty, carrier, expected_receipt | 이미 확정된 운송·배송 예측 | 출하량을 라인 실재고로 즉시 더함 |
| 입고·사용 가능 | dock_receipt_tick, inspection_release_tick, line_available_tick, usable_qty | 실제 사용할 수 있는 수량 | 공장 게이트 도착과 라인 투입 가능시점 혼동 |
| 재고 보고 | item, location, stock_qty, as_of_tick, received_tick, allocation | 현재 알려진 재고·데이터 신선도 | 과거 스냅샷을 현재 수량으로 취급 |
| 공급계약·예외 | mode, min, max, pack_qty, route_cutoff, freeze_window, escalation | 강제조건, 포장, 예외 처리 | 모든 품목에 하나의 규칙 적용 |

근거: VDA 4984 납품지시 https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 ; VDA 4985 JIT https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 ; VDA 4986 JIS https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03 ; VDA 4987 출하 통지 https://www.vda.de/en/news/publications/publication/vda-4987---despatch-advice-with-edi-v3.2-2026-10--replaces-vda-4913- ; VDA 4994 라벨 https://www.vda.de/en/news/publications/publication/vda-4994---global-transport-label-v2.0-2023-07--replaces-vda-4902- ; Odette INVRPT https://www.odette.org/uploads/resources/document/OM24_INVRPT.pdf . 실제 EDI의 필수 필드 및 코드값 전체는 각 원문과 거래당사자 구현 지침을 확인해야 한다.

관측가능 정보의 정의(제안):

$$\mathcal F_t=\{m:\operatorname{received\_tick}(m)\le t,\ \operatorname{as\_of\_tick}(m)\le t\}\cup X_t^{\mathrm{observable}}.$$

$m$은 메시지, $X_t^{\mathrm{observable}}$은 현재 관측 가능한 물리상태. 모든 시간은 30초 틱이다. 같은 호출의 버전 중 결정시점에 알려진 최신 유효 버전을 사용하며 수정·취소·확정 호출이 대체한 예측을 중복 사용하지 않는다. 로그 재생에서도 미래 수신된 메시지와 실제 미래 ETA는 노출하지 않는다. 위 공식은 거래 메시지의 역할을 TAKT용으로 형식화한 것이며 표준의 식은 아니다.

### 1.3 공급계약에 따른 위험의 종류

Odette의 inventory management 설명은 VMI/CMI와 계약된 재고수준을 다루며, 공개 INVRPT 가이드(OM24, v1 r1, 2015년 2월, p.2)는 생산공장 인근 재고, 당사자 간 합의된 생산일 기준 안전재고, 일별 재고 정보 교환의 예를 설명한다. 공급사는 소비/예측 정보와 합의 재고 수준으로 공급을 관리할 수 있다. 안전재고 일수의 일률적 값은 not found. https://www.odette.org/process/inventory-management ; https://www.odette.org/uploads/resources/document/OM24_INVRPT.pdf

현장 적용상 구분은 다음과 같다(본 보고서의 운영분류).

- VMI/min-max: 고객과 합의한 품목별 재고 범위가 책임 기준이다. 그 범위 안에서 배송 시점을 유연하게 정할 수 있는 정도는 계약에 따라 다르다.
- 수량 JIT: 지정 소요량과 인도 시점이 책임 기준이다. 안전재고는 공급자 또는 고객의 내부 운영 변수일 수 있다.
- JIS: 수량·시간 외에 지정 순서나 구성 참조의 일치가 필요하다. 수량이 충분해도 변형품이나 순서가 틀리면 해당 호출을 충족했다고 처리할 수 없다.
- 예외 상황: 확정 호출 불충족 예상, 재고 하한 위반 예상, 물류 정지 등의 경보를 정상 보충 순위와 구분하여 처리한다.

출처: https://www.odette.org/process/ordering ; https://www.odette.org/process/inventory-management ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://learning.sap.com/courses/describing-sap-for-automotive-supply-chain-and-manufacturing/operating-supply-to-customer-processes-in-sap-solutions-just-in-time-just-in-sequence_ffa985cf-33e4-477e-a5e1-09608dcf5ed2

## 2. (b) 실제 표준·가이드 및 벤더 방식

### 2.1 표준 및 산업 가이드의 적용 범위

| 발행처/문서 | 확인한 연도·버전 | 구체적으로 활용할 부분 | 이 문서로 증명할 수 없는 것 |
|---|---|---|---|
| VDA 4984 | v3.0, 2022-03 | 납품일정 데이터 교환 | TSS 우선순위 수식. https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 |
| VDA 4985 | v3.1, 2023-04 | JIT 납품 지시 | 모든 공장의 호출 간격. https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 |
| VDA 4986 | v3.0, 2022-03 | JIS 납품 지시 | 동일 차량 모든 부품의 물리적 합짐 의무. https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03 |
| VDA 4987 및 4994 | 4994 v2.0, 2023-07; 4987은 공식 게시 페이지 참조 | EDI 출하 통지, 글로벌 운송 라벨 | 출하가 곧 라인 사용 가능이라는 가정. https://www.vda.de/en/news/publications/publication/vda-4987---despatch-advice-with-edi-v3.2-2026-10--replaces-vda-4913- ; https://www.vda.de/en/news/publications/publication/vda-4994---global-transport-label-v2.0-2023-07--replaces-vda-4902- |
| Odette LA03, LA05, JM08 | VMI 2004, CMI 2005; JM08 2025판 카탈로그 | 공급계약, 재고관리와 정보교환 | 보편적 재고 일수·안전재고 우선점수. https://www.odette.org/process/inventory-management ; https://www.odette.org/resources/process |
| Odette/AIAG LK03 | v2.01, 2020-05 | 납품 성과, 재고 수준 준수, 생산 중단 KPI | 원가가 최소인 배차정책. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| AIAG/Odette Global MMOG/LE | v6 | 자재·물류 운영 성숙도 평가와 공급망 관리 | 구체적인 배차 가중치나 정기 재계획 틱 수. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline ; https://www.odette.org/mmog |
| IATF 16949:2016 Sanctioned Interpretations | 2024-11 공개본, SI19, 8.4.2.4 등 | 공급자 모니터링에서 납품일정 성과와 고객 생산 차질 등의 관점; 공급 중단 대응 관리 | 특정 재고정책·동일 BOM 묶음의 강제. https://www.iatfglobaloversight.org/wp/wp-content/uploads/2024/11/IATF-16949-SIs-Nov-2024.pdf |

IATF 문서에서 SI19는 공급자 모니터링 요구사항의 해석을 수정하며 긴급운송비를 해당 공급자 모니터링 항목에서 제거한 이유를 별도의 고객만족 항목과 연결해 설명한다. 이것은 긴급운송비를 운영에서 무시하라는 뜻이 아니다. 동일 문서 SI17/18에는 비상계획 검증 및 적절한 경우 동기화된 흐름에 관한 해석이 있다. 검토한 것은 2024-11판이며 이후 개정까지 모두 검증했다는 뜻이 아니다. https://www.iatfglobaloversight.org/wp/wp-content/uploads/2024/11/IATF-16949-SIs-Nov-2024.pdf

ISO, IEC, SEMI, VDI, ASTM, SAE에서 이 질문의 공급업체 단지 TSS 대 차량 BOM 우선순위를 수치식으로 지정한 조항: **not found**. 검색한 공개 산업 자료는 자동차 공급계약 및 물류·데이터 인터페이스에 더 직접적으로 해당하는 VDA/Odette/AIAG/IATF를 중심으로 한다. 표준 전문 전체에 대한 체계적 조항별 부존재 확인은 수행하지 못했다.

### 2.2 수량 기반 min-max와 커버리지: 실제 ERP의 정의

Oracle Fusion Cloud SCM, Inventory Management 25D, “How Min-Max Planning Replenishment Quantities Are Calculated”는 조직 또는 하위재고 위치의 설정과 cutoff를 사용하고 현재고와 주문된 공급을 합한 총 가용량을 산출하며, 설정에 따라 미결 수요를 차감한다. 총 가용량이 최소값 미만이면 목표 최대값과의 차이를 보충 수량의 기초로 삼고 주문량 한계·고정 로트 배수 등 수정자를 적용한다. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/famml/how-min-max-planning-replenishment-quantities-are-calculated.html

문서의 설명을 다음과 같이 수식으로 옮길 수 있다.

$$A_i=OH_i+OO_i-\chi_i OD_i,$$
$$Q_i^{\mathrm{base}}=\begin{cases}
M_i-A_i,& A_i<m_i,\\
0,& A_i\ge m_i .
\end{cases}$$

$OH_i$: 문서상 집계 범위의 현재고, $OO_i$: 포함 대상 주문된 공급, $OD_i$: 포함 대상 미결 수요, 모두 개. $\chi_i\in\{0,1\}$: 미결 수요 차감 설정의 축약 표현. $m_i,M_i$: 최소/최대 설정 개수, $Q_i^{\mathrm{base}}$: 로트 수정 전 주문 개수. 실제 제품에는 세부 공급/수요 포함 옵션이 있으므로 이 축약식만으로 전체 Oracle 동작을 복제했다고 보지 않는다. Oracle 문서의 max는 min-max 계획 목표이며 시간별 물리적 버퍼 용량을 자동으로 보장하는 것과 별개다. 출처: 위 Oracle 공식 문서.

SAP의 stock days' supply와 receipt days' supply 관련 문서는 재고만 고려하는 경우와 미래 입고를 포함하는 경우를 구분하며 입고의 포함 범위를 달리할 수 있다. 문서에 등장하는 하루 이하 커버리지 및 조달 리드타임과의 비교는 경보 설정의 예이며 보편적 자동차 안전재고 기준이 아니다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/fe39e10a9a864a8f8dc9537704f0fa13/2f53ba53422bb54ce10000000a174cb4.html?locale=en-US ; https://help.sap.com/docs/PRODUCT_ID/0bad972d62de4005822fdcbce98f8748/97484d507008937de10000000a44176d.html

따라서 TAKT에서는 기존 보고서의 TSS를 유지하되, 아래 세 예측을 같은 결정을 위한 서로 다른 정보 범위로 산출할 것을 제안한다.

$$\widehat I_i^{(k)}(t+h)=I_i(t)-D_i(t,t+h)+R_i^{(k)}(t,t+h),\quad k=0,1,2.$$
$$\tau_i^{(k)}(L)=\inf\{h\in[0,H]:\widehat I_i^{(k)}(t+h)\le L_i\}.$$

$I_i(t)$는 사용 가능한 실재고 개수, $D_i$는 관측정보로 만든 누적 예정 소비 개수, $R_i^{(0)}=0$, $R_i^{(1)}$은 확정된 운송의 누적 사용 가능 예정 입고, $R_i^{(2)}$는 비확정 예정 공급을 포함한 예측. $L_i$는 안전재고 하한 개수, $H$는 예측 틱 수, $\tau$는 틱 단위. 집합이 비면 범위 내 미도달. 실제 부족 발생은 안전재고 도달과 별도로 소비 이벤트 직전에 필요량과 사용 가능량을 비교한다. 동일 입고를 둘 이상의 $R_i$에서 하나의 예측 안에 중복 합산하지 않는다. 로트·실제 상한·다른 확정 배분을 동시에 확인한다.

이는 SAP의 커버리지 구분과 Oracle의 집계 규칙을 참고한 **TAKT 제안식**이며 SAP 내부 커버리지 알고리즘의 동일 구현이라고 주장하지 않는다. 채택 전에 확정운송 ETA를 이용한 예측($k=1$)과 낙관적 계획공급 포함($k=2$)의 오판 사례를 기록한다. 실제 재고 보고의 timestamp와 물리 입고 시점도 구분한다. 출처: 위 SAP·Oracle 문서 및 https://www.odette.org/uploads/resources/document/OM24_INVRPT.pdf .

### 2.3 시간 기준의 공급신호와 긴급성

SAP S/4HANA JIT replenishment 문서는 consumption-based와 demand-driven의 경우를 구분한다. consumption-based 자동 생성 예에서는 재고보충 리드타임 $R$과 safety time $S$를 적용하여 수요시각을 현재+$R+S$, 공급시각을 현재+$R$으로 산정하고, 수동 생성에서는 안전시간을 별도로 적용하지 않는 경우를 설명한다. demand-driven에서는 계획된 소요시각과 safety time을 이용한다. 내부 보충의 긴급 플래그와 시각 변경 규칙도 별도로 설명한다. 이 동작은 문서의 설정·버전·내부 보충 조건 내에서 해석해야 한다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/bdb5a4723e6d4f76a65b72f1081994a1.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/99275ff9becf4f8fad682ed8e7f94417.html

이를 배차의 시간적 여유로 재구성한다(제안).

$$s_{ir}=d_i^{\mathrm{use}}-S_i^{\mathrm{time}}-t-\ell_{ir}(t).$$

$d_i^{\mathrm{use}}$: 첫 관련 확정 수요의 사용 요구시각(틱); $S_i^{\mathrm{time}}$: 합의한 시간 완충(틱); $\ell_{ir}$: 해당 경로를 선택한 시점부터 사용 가능까지의 예상 리드타임(틱). 값이 음수면 보호된 소요시각을 충족하기 어려운 후보이다. 여기서 $S_i^{\mathrm{time}}$은 개수로 표시하는 안전재고와 단위가 다르다. 포장·실제 운행·도크 대기·하역·공급자의 준비 완료시각을 반영하지 않고 도로주행시간만 넣으면 다른 의미의 점수가 된다.

비정기 경보의 근거는 공급 계약의 조기 통보 및 SAP 내부 보충의 긴급성 사례이다. 아래 실험에서는 정기 재계획 240틱과 별개로 '다음 정기 결정 전까지 기다리면 확정 호출이 불가능해짐'을 예외 후보로 기록한다. 예외 권한을 특정 정책에만 주지 않는다. https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf ; 위 SAP 문서.

### 2.4 BOM 우선의 현장적 대응물: 부품 가용성 검사와 배분 순서

SAP 생산오더의 전체 부품 가용성 검사 문서는 여러 오더를 정렬된 작업목록으로 처리하고 부족 부품을 판별하는 방식을 설명한다. 앞서 검사된 오더에 확정 수량이 배분될 수 있기 때문에 검사 순서가 중요하다. 재검사 또는 기존 확정의 초기화 여부, 확인 범위 등은 시스템 설정과 절차에 의존한다. 생산오더의 부족량 및 확정 관련 정보도 공식 문서에 나타난다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/34de0103497c4b80a7c7fbf6952ff971/28a1b1ef9dd6455ea4e86d45208fdc80.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/34de0103497c4b80a7c7fbf6952ff971/e402b753128eb44ce10000000a174cb4.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/fe39e10a9a864a8f8dc9537704f0fa13/47adce5314894208e10000000a174cb4.html

또한 SAP의 production supply 기능은 생산 소요량과 부족 수량을 공급 요청으로 연결하며 control cycle은 공급원·소비 위치 및 보충 방식과 연계된다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/1ea12f5bdce047618f0898a2665fe1b7.html?locale=en-US ; https://help.sap.com/docs/SAP_ERP/15f6005df5a343d096f63b554e47e14a/b9efc353b677b44ce10000000a174cb4.html

여기서 현장과 이론의 접점은 '동일 차량의 부품을 모은다'가 아니라 **정렬된 생산 수요가 전체 부품을 확보할 수 있는지를 보면서 제한된 공용부품을 한 번만 배분한다**는 것이다. 이것을 운송 후보 평가에 가져오되 ERP 가용성 검사 자체가 트럭 배차 최적화라는 주장은 하지 않는다.

TAKT의 순서 고정 작지에 대한 비교용 가상 배분(신규 제안):

$$q_{ij}=a_{ij}b_j,\quad
z_j=\mathbf1\{\forall i:q_{ij}\le V_i(u_j)\},$$
$$V_i(u_j)\leftarrow V_i(u_j)-z_jq_{ij}.$$

$j$는 현재 공개된 배치 또는 작지, $a_{ij}$는 제품 한 개당 부품 $i$ 소요수량(개/제품), $b_j$는 배치 제품수, $q_{ij}$는 배치별 소요 개수, $V_i(u_j)$는 확정된 입고와 선행 배분 후 $u_j$까지 사용 가능한 수량(개), $z_j$는 전체 부품의 가용성 여부. 엄격한 순서에서는 앞선 배치가 부족하여 시작할 수 없을 때 같은 라인의 후속 배치를 가상 시작 처리하지 않는다. 순서 변경이 허용된 별도 실험에서는 실제 엔진의 작업규칙으로 진행한다. 공유재고를 이용하는 복수 라인에는 기존 예약·실제 시작순서와 같은 공통 규칙을 적용한다.

전체 필수부품이 이미 각각 충분하거나 합법적으로 배분된 상태라면 해당 작지에 대한 추가 배송의 한계 완결 이익은 0이다. 반대로 두 가지 부품이 동시에 부족할 경우에는 두 배송을 함께 평가해야 의미가 나타날 수 있다. 이것은 위 제안식에서 도출되는 수학적 성질이며 실측 개선 효과는 아니다. SAP가 위 식을 사용한다거나 현장 운송 시스템이 이 식으로 운영된다는 증거는 not found.

JIS 참조가 있는 경우에는 별도 검사:

$$z_j^{\mathrm{JIS}}=z_j\mathbf1\{\text{필수 순서·구성 참조가 일치하고 사용시점 전 도착}\}.$$

이때 순서 불일치인지, 양적 부족인지, 하역 대기인지 분리하여 이유를 기록한다. 합산재고만 갖는 현재 TAKT에서는 첫 번째 $z_j$를 구현할 수 있지만 실제 VIN/순서 라벨을 잃은 재고로 두 번째 $z_j^{\mathrm{JIS}}$를 검증할 수 없다. 따라서 첫 단계는 순서가 공개된 작업목록을 이용한 논리적 수량배분이며 JIS 실물 추적 시뮬레이션이라는 명칭을 붙이지 않는다. JIS 호출 근거: https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03 ; https://learning.sap.com/courses/describing-sap-for-automotive-supply-chain-and-manufacturing/operating-supply-to-customer-processes-in-sap-solutions-just-in-time-just-in-sequence_ffa985cf-33e4-477e-a5e1-09608dcf5ed2

### 2.5 포장·배송 단위와 계약상의 물리 제약

Röchling Automotive, Global Supplier Logistics Manual, Rev.02 (2024-12), §§5.05–5.09는 품목별 용기 구성, 포장단위, 납품 시점 및 예외합의, JIT/JIS의 별도 합의 등 실제 거래조건의 예를 제공한다. 서로 다른 품목을 동일 용기에 섞지 않는 요구와 한 트럭이 복수의 적법한 용기를 적재하는 것은 다르다. 포장보다 작은 예외수량이나 납품창의 예외도 서면합의 범위에서 해석해야 한다. https://www.roechling.com/fileadmin/downloads/Roechling_Automotive/Purchasing/RA_Global_Supplier_Logistics_Manual_DE_EN.pdf

Kongsberg Automotive, Supplier Logistics Manual (2015-02), §§5.3, 6.3–6.4에는 계약·납품일정·용량 문제에 대한 통보와 안전재고 합의 예가 있다. https://www.kongsbergautomotive.com/globalassets/productsservices/for-suppliers/supplier_logistics_manual_february_2015.pdf

BMW Group International Terms and Conditions for the Purchase of Production Materials and Automotive Components (2022-12-01판), §§3.3, 3.4, 3.7 등은 납품 위험의 통보와 합의된 버퍼/중요 재고의 관리 등 공급자의 계약 의무를 설명한다. 공급 중단 비용 관련 조항이 있더라도 전 세계 공장의 공통 30초당 라인정지 비용표가 아니다. https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf

제안: 후보 배송의 포장 개수 $n_{ir}$는 정수, 포장당 개수 $p_i$, 포장당 부피 $v_i$라 하고,

$$Q_{ir}=p_i n_{ir},\qquad \sum_i v_i n_{ir}\le V_r.$$

$Q_{ir}$는 경로 $r$의 부품 $i$ 배송수량(개), $V_r$는 차량의 사용 가능 적재부피. 중량·적재 공간 배치·공급지 가용량·현실의 배송창·버퍼 상한·운행 법규는 별도 동일 제약으로 남긴다. 부분 포장 허용은 품목별 계약 데이터가 있는 경우에만 모형에 추가한다. 수식은 TAKT 후보 생성의 예시로, 위 업체 매뉴얼의 계약상 조건을 구현 가능한 형태로 옮긴 것이며 실제 업체의 최적화식은 아니다.

### 2.6 현장 KPI와 우리 정시율을 분리할 것

Odette/AIAG, “Key Performance Indicators for Automotive Supply Chain Management”, LK03 v2.01 (2020-05), §§2.1.2–2.1.7 및 Appendix A는 거래 당사자가 합의한 측정점에서 납품의 시간과 수량을 평가하는 방법을 제시한다. 해당 품목·측정 기간별 정확한 납품, 분모에 포함되는 기간, 허용 오차, 이전 과부족의 처리 등 가이드의 상세 정의가 중요하다. 인코텀즈/계약에 따라 출하 측 또는 도착 측에서 평가할 수 있으며, 이는 라인 투입시점과 같다고 가정할 수 없다. VMI의 경우 고정된 납기·수량 대신 합의된 재고 상·하한을 지정 시점에 평가하는 별도 방식이 적합하다. 생산 차질 지표도 별도로 다룬다(§2.4). https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

납품 정확도 기본 구조를 해당 가이드에 따라 표현하면,

$$DA=100\frac{\sum_{(i,w)\in E}\mathbf1\{\mathrm{accurate}_{iw}\}}{|E|}.$$

$i$: 평가 품목, $w$: 합의된 기간 또는 측정 단위, $E$: 해당 평가에 포함되는 품목-기간 집합. $\mathrm{accurate}_{iw}$는 가이드 및 당사자 계약의 납기, 수량, 이전 과부족 등 조건을 모두 충족할 때 참. 수요 목표도 배송도 없는 경우 등 가이드에 따른 제외 조건을 적용해야 하며 허용오차를 임의로 만들지 않는다. 위 표현은 원문 정의의 수학적 요약이다. 상세 예는 Appendix A를 확인한다.

VMI 계측을 TAKT용으로 추가할 경우(제안식):

$$VMI_{\mathrm{ok}}=100\frac{\sum_{(i,t)\in E_V}\mathbf1\{L_i(t)\le I_i(t)\le U_i(t)\}}{|E_V|},$$
$$B_{\mathrm{under}}=\sum_{i,t}[L_i(t)-I_i(t)]_+\Delta t.$$

$E_V$는 합의된 스냅샷 집합, $I_i,L_i,U_i$는 개, $\Delta t=1$틱 또는 30초, $B_{\mathrm{under}}$의 단위는 개·틱 또는 개·초로 명시한다. 전자는 현장 스냅샷 평가의 모사, 후자는 우리 내부 연속 위반량의 보조계측이다. 스냅샷 사이에 발생한 결품을 전자만으로 놓칠 수 있으므로 둘을 따로 표시한다.

우리 작지 정시율:

$$OTIF_{\rm TAKT}=100\frac{|\{j\in J_T:C_j\le d_j\}|}{|J_T|},\quad J_T=\{j:t_0\le d_j\le T\}.$$

$d_j$는 납기, $C_j$는 실제 종료 틱(미완료는 무한대로 처리), $T$는 실행 종료 틱. 우리 분모는 실행 내 납기인 작지로 고정하며 납품호출·SKU·배송시간창의 수가 아니다. 분모가 0이면 NA. 이는 사용자 제공 정의의 수학적 표현이다.

추가 JIS 계측(제안): 확정 순서 호출 코호트에 대해 참조·순서·수량·시간의 일치를 모두 충족한 비율을 별도 집계한다. 수정·취소의 적용 규칙을 사전 고정한다. 실제 VIN·라벨을 모사하지 않는 판에서는 JIS 순서정확도는 미측정(NA)으로 남긴다. LK03의 배송 지표와 우리의 작지 정시율을 합산하거나 대체하지 않는다. 출처: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03 .

## 3. (c) 실제 수치와 이전 조건: 현장 운영은 2시간 단일 시간축이 아니다

### 3.1 공개 사례의 수치

아래 표는 각 문서가 설명하는 수치를 옮긴 것이다. 생산량, 부품 채택률, 물리 창고의 처리능력, 고정 순서 공개 시간 및 계약 응답시간을 하나의 리드타임 범위로 합치지 않는다.

| 출처(발행자·연도·매체) | 보고된 수치/운영조건 | 우리 판으로 옮길 때 주의 |
|---|---|---|
| Wang & Chen (2019), Computers & Operations Research 101, 116–129 | 공급업체 단지에서 2시간마다 재계획 | 240틱으로 환산 가능. JIS 일반 의무 아님. https://doi.org/10.1016/j.cor.2018.09.004 |
| Volkswagen Autoeuropa, Hans-Christian Holbein 인터뷰, Automotive Logistics | 최종 조립 약 1.5시간 전 순서 확정, 공급자가 모듈 생산에 대응하는 창 1.5–3시간, 공급업체 입지의 일반적 거리 10–15 km 이내, 해당 현장 가장 먼 공급자 약 4 km라고 설명 | 180–360틱은 보고된 대응 시간이지 트럭 주행시간이 아님. 기사에서 언급한 입지/품목에 한정. Leipzig 등의 파라미터로 직접 이식 금지. https://www.automotivelogistics.media/sustainability/volkswagen-autoeuropa-sharpens-its-logistics-efficiency/2592351 |
| BMW Leipzig, BMW Group 개소 보도자료(2005-05-13), Norbert Reithofer; BMW Group media information(2008), p.51 | 현장 공급센터에서 콕핏·좌석을 생산 순서에 맞게 직접 공급. 2008 자료는 부품 공급량 약 10,000 m³/일 및 JIT/JIS 약 80%를 설명 | 역사적 사례이며 최신 공장 운영값이 아님. 80%의 상세 분모·계산방식 not found. SKU 비율이나 트럭 운행 비율로 환산 금지. https://www.press.bmwgroup.com/usa/article/detail/T0017458EN_US/statement-by-dr-norbert-reithofer-opening-of-the-bmw-plant-leipzig-press-conference?language=en_US ; https://www.press.bmwgroup.com/global/article/attachment/T0081773EN/123532 |
| Škoda Auto, Mladá Boleslav 자동 소형부품 창고 보도자료(2018-11-13) | 2,000 m², 소형 적재용기 71,000개 보관, 시간당 최대 580개 저장 및 최대 580개 피킹, 생산 순서에 따른 공급 | 창고 용기 처리능력이며 공장 간 트럭 처리율이 아니다. 두 최대치를 동시에 실현한다고 가정하지 않는다. https://www.skoda-storyboard.com/en/press-releases/skoda-auto-opens-automatic-small-parts-warehouse-at-main-plant-in-mlada-boleslav/ |
| Jiří Cee 인터뷰(2015), Automotive Logistics, “Skoda: simply clever logistics” | 일부 고물량 체코 공급업체 5–10 km, 다수 25 km 이내; 좌석 공급은 현장 및 5 km 지점 사례; 루마니아산 하네스 약 970 km의 장거리 사례 | 품목·공급망별 이질성의 증거. 거리 분포의 확률모수, 주행 평균, 시드별 난수는 not found. https://www.automotivelogistics.media/supply-chain/skoda-simply-clever-logistics/211927 |
| Toyota Manufacturing UK 관계자 인터뷰(2016), Automotive Logistics | 특정 순서공급 업체의 배송 최대 30회/일 사례 | 특정 영국 공장의 일별 배송 횟수이다. Toyota Mikawa 공장의 실측, 24시간 균등 운행, 전 품목의 주기를 뜻하지 않는다. https://www.automotivelogistics.media/plant-logistics/binding-ambition-at-toyota-manufacturing-uk/202915 |
| Kongsberg Automotive, Supplier Logistics Manual (2015-02), §§5.3, 6.3–6.4 | 공급 제약 관련 24시간 내 통보, 안정적 생산 일정의 주간 변동 ±15% 범위 예 및 별도 합의 | 특정 업체의 계약/계획 조건. 교통의 응답시간 또는 안전재고 목표가 아님. https://www.kongsbergautomotive.com/globalassets/productsservices/for-suppliers/supplier_logistics_manual_february_2015.pdf |
| Odette, Ordering; INVRPT OM24 (2015-02) | 통상 6–12개월 예측 일정; 일별 재고정보 교환 사례; 합의 생산일 기준 최소 재고 | 예측기간과 확정 순서공개 기간은 별개. 보편적인 x일 안전재고 값은 not found. https://www.odette.org/process/ordering ; https://www.odette.org/uploads/resources/document/OM24_INVRPT.pdf |

Toyota의 공식 Toyota Production System 설명은 필요한 것을 필요한 때에 필요한 만큼 만들고 옮기며, 사전에 필요한 최소량의 부품을 마련하고 후공정 소비를 보충하는 방식을 설명한다. 이는 재고를 무조건 0으로 두는 방식이 아니며 최소량의 공통 수치는 제공하지 않는다. Toyota Mikawa 판의 최소재고·배송주기·실제 VIN 순서 동시자료는 not found. https://global.toyota/en/company/vision-and-philosophy/production-system/?region=japan ; https://global.toyota/en/company/plant-tours/production-system/

### 3.2 BMW/Škoda 사례가 의미하는 '함께'의 실제 위치

Leipzig 개소 당시 공식 설명에서 일부 모듈은 공장 내 공급센터에서 순서에 맞추어 조립되고 컨베이어를 통해 조립라인으로 공급되었다. Škoda는 자동 소형부품 창고에서 생산순서에 맞는 공급을 설명하며, Cee의 인터뷰에는 좌석 공급을 공장 내부에서 결합하는 사례도 있다. https://www.press.bmwgroup.com/usa/article/detail/T0017458EN_US/statement-by-dr-norbert-reithofer-opening-of-the-bmw-plant-leipzig-press-conference?language=en_US ; https://www.skoda-storyboard.com/en/press-releases/skoda-auto-opens-automatic-small-parts-warehouse-at-main-plant-in-mlada-boleslav/ ; https://www.automotivelogistics.media/supply-chain/skoda-simply-clever-logistics/211927

현장 시스템 경계가 중요한 이유는 다음 세 결정을 서로 분리할 수 있기 때문이다.

1. 공급업체 → 공장/공급센터 간의 품목 운송 및 합짐.
2. 창고 → 라인 사이에서 순서화·분류·모듈 준비.
3. 실제 조립 작지에 대한 부품 할당 및 배치 시작.

현재 TAKT의 공장 간 트럭 모델이 2번을 별도 모사하지 않는다면 1번에서 모든 차량 BOM의 부품을 한 트럭에 싣게 하는 것은 공장 내 순서화의 대체 실험이지 실제 JIS를 충실히 재현한 것이 아니다. 물리 순서화 없이도 공용부품의 논리적 완결성을 배차에 반영할 수 있다. 이 판단은 위 OEM 사례 및 현재 엔진의 합산재고 전제에서 도출한 설계 해석이다.

### 3.3 중요한 새 실증 연구: 글로벌 OEM의 납품일정 품질과 부품 변형

Patrik Jonsson, Johan Öhlin, Hafez Shurrab, Johan Bystedt, Azam Sheikh Muhammad, Vilhelm Verendel (2024), International Journal of Operations & Production Management, 44(13), 34–68. DOI: https://doi.org/10.1108/IJOPM-12-2022-0806 ; Chalmers 기관 공개 전문: https://research.chalmers.se/publication/539509/file/539509_Fulltext.pdf .

이 연구는 자동차 제조사의 글로벌 공급망에서 실제 납품일정 정보를 분석한 산업 협업 연구로, 특정 TSS/BOM 배차점수를 비교한 논문은 아니다. 사례의 생산공장 이름을 저자의 소속으로부터 추정하지 않는다. 공개 원문에서 확인되는 운영조건:

| 사례 수치 | 해석 |
|---|---|
| 글로벌 10개 생산공장 | 단일 공급업체 단지보다 넓은 공급망 |
| 60주 일별 버킷 MRP 일정, 일별 갱신 | 장기 예측의 존재와 단기 실행정보의 확정은 별개 |
| 다음 2일의 호출이 동결되는 방식, 2일의 안전 리드타임 | 공장의 생산 순서가 2일 전에 모두 확정된다는 뜻이 아님 |
| 주문 확인 3–4주 | 공급자의 준비와 단기 확정 호출 사이의 다른 시간축 |
| 64%가 일별 픽업, 나머지도 적어도 주별 픽업 | 사례의 공급 패턴 비율이지 배차 간격의 분 단위 분포가 아님 |
| 12%의 운송이 1주보다 길게 걸리는 사례 | 공급단지의 단거리 배송과 구별해야 함 |
| 57%의 품목 take rate가 5% 미만, 86%가 20% 미만 | 선택 사양/저빈도 부품이 많다는 사례적 수치. 모든 자동차 BOM의 보편적인 비율은 아님 |

출처: 위 Jonsson et al. (2024) 논문 사례 설명 및 분석. 본문 텍스트와 기관 원문을 확인했으나 PDF 페이지 이미지 호출은 cache miss였다. 위 수치의 재현용 원시 거래자료 공개 다운로드는 not found.

이 연구는 저빈도 품목 및 납품 일정 정확도와 관계있는 요인을 분석한다. 픽업 빈도와 일정 부정확성이 관련되는 사례도 있으나, 픽업을 늘리면 정확도가 반드시 낮아진다는 보편적인 인과 법칙으로 해석할 수 없다. 공급주기와 변형품 사용률, 공급망 조건이 함께 영향을 미칠 수 있기 때문이다. https://doi.org/10.1108/IJOPM-12-2022-0806

TAKT에서 이를 계측하는 별도 정의(제안):

$$TR_i(W)=100\frac{\sum_{j\in W}\mathbf1\{a_{ij}>0\}}{|W|}.$$

$W$는 공개된 차량 구성 또는 평가대상 차량의 고정 코호트, $a_{ij}$는 차량 $j$의 품목 $i$ 소요 개수. $TR_i$는 차량 중 해당 품목을 요구하는 비율(%). 제품당 부품 개수 자체와 다르다. 실제 엔진이 배치만 모사하면 배치 수가 아니라 차량 생산수량으로 가중하여 계산하고 동일 차종 배치라고 가정할 수 있는지를 확인한다. 분모 0은 NA. 이 지표로 공용 고채택률 품목과 선택 사양 저채택률 품목을 계층화할 수 있다. 보고된 5%, 20%는 실증 사례의 구간을 참고한 실험 분류점으로만 사용하며 전체 판의 생성 비율을 강제로 57%, 86%로 맞추지 않는다.

**현장과 이론의 중요한 간극:** 이미 확정된 전체 BOM과 일정으로 계산한 TSS·완결성은 실무에서 이용할 수 있는 확정정보 창과 일치하지 않을 수 있다. 미래 정보가 부정확하면 정교한 완결성 점수도 잘못된 차량에 공용재고를 예약할 수 있다. 이 위험은 위 실증 연구에서 다룬 일정 품질과 SAP의 확정 수량·작업목록 개념을 결합한 우리 검증 가설이다. 실제 두 배차정책 간 이 위험의 크기: not found. https://doi.org/10.1108/IJOPM-12-2022-0806 ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/34de0103497c4b80a7c7fbf6952ff971/28a1b1ef9dd6455ea4e86d45208fdc80.html

### 3.4 2시간 주기와 확정 순서의 충돌: 단위 환산 및 합성 사례

30초/틱인 우리 엔진에서 2시간=240틱, 1.5시간=180틱, 3시간=360틱이다. 실제 VW 사례의 반응시간이 모든 공장의 주문 확정 창이라는 뜻은 아니다. 다만 180~360틱 규모의 정보 공개 창이 240틱의 정기 결정 사이에 끼어들 가능성을 시험할 이유는 제공한다. https://www.automotivelogistics.media/sustainability/volkswagen-autoeuropa-sharpens-its-logistics-efficiency/2592351

다음은 문헌 실측이 아니라 **단위 시험용 합성 반례**이다.

| 사건 | 틱 |
|---|---:|
| 정기 재계획 실행 | 0 |
| 긴급 확정 호출을 처음 수신 | 1 |
| 해당 부품 사용 요구 | 180 |
| 후보 배송의 예측 사용 가능 리드타임(가정) | 60 |
| 마지막 가능한 출발(180−60) | 120 |
| 다음 정기 재계획 | 240 |

$t=1$에서 즉시 결정하면 $1+60=61\le180$이고 다음 정기 재계획까지 기다리면 $240+60=300>180$이다. 이 반례에서는 TSS나 BOM 점수의 우열과 무관하게 의사결정 시점 때문에 실패한다. 따라서 240틱 재계획을 모든 비교 팔에 공통 적용하는 본 비교와, 예외 경보 발동을 공통 허용하는 별도 절제 실험을 구분한다. 실제 발동 빈도, 배송 리드타임 60틱의 현실성, 비용 개선율은 모두 not found. 수치 선택은 반례를 만들기 위한 가정이다.

### 3.5 직접 이전 가능한 것과 이전할 수 없는 것

| 수치 종류 | 이전 판정 |
|---|---|
| 30초 시간 단위, 2시간=240틱 | 질문의 엔진 규칙이므로 적용 |
| 수량별 하한·상한, 차량별 포장·배송창 | 구조는 이전 가능. 실제 값은 계약·판 데이터 필요 |
| JIS 1.5–3시간 대응 창, 2일 동결 호출 | 현실의 서로 다른 유형을 반영한 민감도 시나리오로만 사용 |
| 창고 580용기/시간, BMW JIT/JIS 80% | 해당 사례의 물리적 능력·운영 비율; 우리 도로망의 처리율이나 정책 효과로 직접 이전 불가 |
| BMW Leipzig/Regensburg, Škoda, Toyota Mikawa, Hyundai Asan, BMW Spartanburg의 실제 SKU별 안전재고·버퍼 용량·순서 동결 길이·라인별 비용률 | not found (같은 기간과 같은 시스템 경계로 수집한 공개 자료 기준) |
| TSS와 BOM 우선의 총비용/정시율 개선폭 및 확률분포, 최적 임계값·가중치 | not found |

출처: §3.1–3.3의 사례 및 https://www.odette.org/process/inventory-management ; https://doi.org/10.1016/j.cor.2018.09.004 . 이전 판정은 본 보고서의 설계상 판단이다.

## 4. (d) 공개 자료, 접근 조건과 재현 방법

### 4.1 표준·제품 문서는 어떤 종류의 벤치마크가 되는가

| 자료 | 접근·사용 조건 | TAKT에서 재현할 항목 | 재현할 수 없는 것 |
|---|---|---|---|
| Odette/AIAG LK03 v2.01 | 공개 PDF 열람. 재배포 라이선스 not found | 납품 지표의 분모·측정점·허용범위, VMI 준수율의 계산 사례 | 실측 차량 BOM, 배차 trace. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| Odette OM24 INVRPT | 공개 PDF 열람; 공개본의 상세 재배포 허가 not found | 재고의 정보 교환, 보고와 확정 공급을 구분하는 인터페이스 | 공급자별 실제 재고 값. https://www.odette.org/uploads/resources/document/OM24_INVRPT.pdf |
| VDA 4984/4985/4986/4994 | 공식 페이지 및 배포 자료 안내 확인. 각 ZIP·스키마 전문과 재사용 라이선스 별도 확인 필요 | Forecast/JIT/JIS/라벨 인터페이스의 독립된 테스트 fixture 설계 | OEM 실사용 메시지 집합과 호출 trace. https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 ; https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 ; https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03 ; https://www.vda.de/en/news/publications/publication/vda-4994---global-transport-label-v2.0-2023-07--replaces-vda-4902- |
| Global MMOG/LE v6 | 평가 제품 안내는 공개, 정식 평가 이용은 라이선스 조건 확인 | 업무 프로세스·공급망 성숙도 검토 | 수치 배차 벤치마크. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline ; https://www.odette.org/mmog |
| Oracle/SAP 공식 도움말 | 문서 열람 가능 범위; 제품 구현 소스 오픈소스 라이선스 not found | min-max, coverage, 가용성/확정 수량, 긴급 경보에 대한 black-box 비교 사례 | 소스 기반 OEM 배차 복제. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/famml/how-min-max-planning-replenishment-quantities-are-calculated.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/34de0103497c4b80a7c7fbf6952ff971/28a1b1ef9dd6455ea4e86d45208fdc80.html |
| Jonsson et al. (2024) | 논문 공개, 출판사 CC BY 4.0; 원시 EDI·거래자료의 공개 라이선스 not found | 일정갱신·품목 take-rate 계층·공급주기의 사례적 스트레스 조건 | 실제 10개 공장 데이터 재현. https://doi.org/10.1108/IJOPM-12-2022-0806 ; https://research.chalmers.se/publication/539509/file/539509_Fulltext.pdf |
| ERPNext / Frappe | 소스 GPL-3.0; 문서는 공식 공개 | 품목 발주점, projected stock, BOM 전개·소요량 차감, 생산용 재고 예약의 의미 | 자동차 단지 배차 솔버 또는 TSS/BOM 성능 검증 자료. https://github.com/frappe/erpnext |

표준 문서를 읽을 수 있다는 것이 원문·스키마를 우리 공개 저장소에 복제할 권리를 의미하지 않는다. 실제 사용 조건을 별도 확인하고, 원문에서 영감을 받은 독자적인 최소 테스트 데이터만 생성하는 방법을 권고한다. GPL-3.0 코드 통합을 검토할 경우 의무 범위를 별도 판단한다. ERPNext 전체를 TAKT에 도입하거나 코드 복사할 필요는 없다. 이는 접근·개발 범위를 제한하기 위한 제안이다.

### 4.2 추가 오픈소스 후보: ERPNext

기존 일반 보고서의 IRP 인스턴스와 CP-SAT 대신, 이번 조사에서는 실무 자재관리의 데이터 흐름을 확인할 수 있는 ERPNext를 추가한다.

Frappe ERPNext 공식 문서:
- 자동 자재 요청 생성(발주점과 예상재고): https://docs.frappe.io/erpnext/auto-creation-of-material-request
- Production Plan(BOM 전개, 자재 요청, 동일 BOM 및 하위 조립의 통합 등): https://docs.frappe.io/erpnext/production-plan
- Material Request(요청과 주문 및 실제 입고 상태를 구별): https://docs.frappe.io/erpnext/material-request
- Stock Reservation for Production Plan(문서에서 설명하는 생산계획 예약 기능): https://docs.frappe.io/erpnext/stock-reservation-for-production-plan
- Production Plan Visualizer(부족 자재 가시화): https://docs.frappe.io/erpnext/production-plan-visualizer
- 코드와 라이선스: https://github.com/frappe/erpnext

공식 Production Plan의 예와 같은 단순 netting의 수학적 형태는

$$N_i=[G_i-P_i]_+.$$

$G_i$는 BOM 전개 총 소요량(개), $P_i$는 해당 계획·설정에서 사용 가능한 projected quantity(개), $N_i$는 순 필요량(개). 예컨대 총 소요 100개, 예상 가용 70개이면 차이는 30개다. 실제 자재 요청량은 구매 단위·반올림·포함 옵션 등의 영향을 받을 수 있다. 문서의 계산 예를 단순화한 식이다. 위 공식 문서와 코드 저장소를 확인했으나 로컬 실행이나 특정 release의 소스 함수 단위 추적은 수행하지 않았다.

TAKT용 검증 fixture로 다음 세 경우를 추천한다: (1) 총 소요에서 사용 가능량을 한 번만 차감, (2) 동일 부품의 복수 BOM 소요를 합치되 동일 재고를 중복 예약하지 않음, (3) 출하 요청 상태와 실제 입고 상태를 구분. 이는 업무 의미의 일치성을 검증하며 실제 OEM 배차 효과를 검증하지 않는다.

### 4.3 공개 실측 데이터의 결정적 결손

직접적인 데이터셋이라면 최소한 다음이 시간축을 공유해야 한다: 차량/작지별 BOM·순서와 공개 시각, 변경/취소된 납품 호출, 공급지·라인 버퍼 재고와 상하한, 포장량, 출하·게이트·하역·사용가능시각, 트럭 경로 및 적재, 정지·완료·납기 사건. 그리고 재사용 조건이 명시되어야 한다.

지정 OEM/공장에 대해 이 조건을 만족하는 공개 다운로드: **not found**. Wang & Chen 원 연구의 원시 배차·BOM trace와 재사용 라이선스: **not found**. TSS 및 동일 차량 BOM 우선의 동일한 초기조건·호출·자원·비용의 실제 비교 결과: **not found**. 논문, EDI 메시지 규격, 창고 보도자료는 이런 원시 trace를 대체하지 않는다.

따라서 다음은 시뮬레이션에서 생성하되 실제 거래 기록으로 명명하지 않는 것을 권고한다.

| 합성 데이터 항목 | 최소 구성 |
|---|---|
| 공급계약 | contract_id, mode, part, point, valid_from, lower, upper, pack_qty, delivery_window, freeze_rule |
| 메시지 원장 | message_id, ref, type, version, issue_tick, receive_tick, replace_ref, cancel_flag, firm_flag, payload_hash |
| 배분 원장 | work_order_id, batch, item, required_qty, assigned_qty, assignment_tick, policy, virtual_or_binding |
| 물류 이벤트 | trip_id, call_ref, item, quantity, planned_eta, actual_gate_tick, actual_usable_tick, status |
| 판정 원장 | decision_tick, observable_hash, candidate_id, policy, contract_mode, shortage_cause, predicted_ready_gain, actual outcome |

위 필드명은 표준 EDI 필드명이 아니라 내부 제안이다. 출처/설계 근거: https://www.odette.org/process/ordering ; https://www.odette.org/uploads/resources/document/OM24_INVRPT.pdf ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/34de0103497c4b80a7c7fbf6952ff971/28a1b1ef9dd6455ea4e86d45208fdc80.html .

## 5. (e) TAKT 재현 시험 — 현장 정보와 계약을 고정하여 우선순위만 비교

기존 일반 보고서의 짝 비교·보정 장부·시드 계획은 유지한다. 이번 실험은 새로운 최적화기 개발이 아니라 실무 조건의 유무가 우선순위 선택을 얼마나 바꾸는지 확인한다. 모든 팔이 같은 후보·정보공개·재계획 시간·물리 제약을 갖는 것이 핵심이다.

### 5.1 기준판 및 비교 팔

| 팔 | 정책 | 무엇을 비교하는가 |
|---|---|---|
| P0 | 현행 TAKT 배차 규칙 그대로 | 실제 전환 효과. 기존 재계획 주기도 그대로 기록 |
| P1 | 기존 일반 보고서의 TSS 기준팔, 확정 입고만 이용한 위험 순위 | 수량 기반 보충 기준 |
| P2 | 동일 후보군의 공개 확정 작지별 BOM 가용성 증가 순위 | 주문 완결성만 추가한 효과. 실물 차량별 합짐 강제 없음 |
| P3 | 계약별 보충·확정 호출의 위험 보호 후 BOM 가용성 증가, 동일 후보군 | 이번 현장 관점의 핵심 제안 |
| P3-E | P3과 동일 점수, 별도 긴급 결정 허용 | 주기와 정보창의 충돌 완화. P1-E, P2-E도 함께 평가 |
| 진단 O | 오프라인 소형 사례의 같은 관측정보를 사용한 완전열거 | 선택된 후보 순위 오류 탐지. 미래를 안 오라클과 별도 표시 |

P1–P3 기본은 240틱 주기. 계약이 안전재고 상·하한을 실제로 강제하는 경우 그 조건은 모든 팔에 공통으로 적용한다. 하한을 경보로 취급하는 판도 모든 팔에서 동일하게 설정한다. 물리 용량, 트럭 운행 및 휴식, 공급 가능 수량 등 하드 제약은 모든 팔에 동일하다. 긴급결정 시험의 호출 발동 조건·허용 계산시간·후보 생성·트럭 가용성은 P1-E/P2-E/P3-E에서 동일하다. 본 팔 구분은 SAP의 보충/가용성·Odette의 계약별 지표 및 BMW의 긴급 통보 개념에서 착안한 실험 제안이며 벤더 검증 수치는 아니다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/99275ff9becf4f8fad682ed8e7f94417.html ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf

### 5.2 P3의 간결한 운영 규칙

복잡한 임의 가중치 대신 동일 관측상태에서 후보의 위험과 완결 기여를 사전등록한 순서로 비교한다.

$$r^*=\mathop{\mathrm{lex\,argmin}}_{r\in\mathcal R_t}
\big(V_{\mathrm{firm}}(r),\,V_{\mathrm{min}}(r),\,-G_{\mathrm{ready}}(r),\,C_{\mathrm{extra}}(r),\,id(r)\big).$$

정의(모두 우리 제안):

- $\mathcal R_t$: 현재 이용 가능한 합법 후보 또는 합법 공동 후보 집합. hold(아무것도 하지 않음) 포함. 동일 생성기 사용.
- $V_{\mathrm{firm}}$: 관측 가능한 확정 호출 중 후보 실행 후 사용시점까지 충족 불가능한 호출 수. 확정 수량/참조·순서(추적 가능할 때)를 포함하고 이미 물리적으로 불가능한 호출은 별도 원인 코드로 분리한다.
- $V_{\mathrm{min}}$: 정한 동일 예측창 안에서 계약상 최소값을 위반하는 개·틱 합계 또는 계약별 정해진 공통 지표. 평가대상과 단위는 실험 전 동결. 강제 하한 자체가 infeasible이면 해당 상태를 표기하고 동일 복구 규칙 사용.
- $G_{\mathrm{ready}}$: hold 대비 실제 작업순서와 가상 배분 규칙에서 추가로 시작 가능한 배치 수(배치).
- $C_{\mathrm{extra}}$: 후보의 예측 추가 운송비(cost unit). 주 점수와 동률일 때만 사용.
- $id(r)$: 결정론적 최종 동률 규칙.

이 식은 계약별 위험을 앞에 놓은 **검증용 lexicographic 정책**이다. 이 순서가 경제적으로 최적이라는 근거는 not found. 한 개의 이미 놓친 호출을 회복하는 데 과도한 자원을 쓰거나 안전재고 보존을 위해 실제 라인 정지를 길게 만드는 반례가 존재할 수 있다. 기존의 정지+지각 축약 장부 한계차를 사용하는 대안 P3-cost는 별도 후보로 사전등록하고, P3 실패 후 동일 홀드아웃을 보며 즉흥적으로 튜닝하지 않는다. 현장의 데이터 및 KPI의 구조가 근거이지 위 우선순위의 효과를 검증한 표준은 아니다. https://www.odette.org/process/inventory-management ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/34de0103497c4b80a7c7fbf6952ff971/28a1b1ef9dd6455ea4e86d45208fdc80.html .

P3의 동작 예시(의사코드):

    정기 결정 또는 공통 예외 이벤트:
      결정시점에 수신한 유효 메시지와 재고만 읽음
      확정 수요와 미확정 예측의 중복을 제거
      기존 확정 운송/실물 예약을 보존
      동일한 합법 후보 및 hold를 생성
      각 후보:
        계약모드에 맞는 확정 호출 위험/상하한 확인
        사용 가능 ETA 기준 가상 BOM 배분
        엄격한 생산 순서 및 공유재고 경쟁 반영
        위험·완결·비용을 기록
      고정 정책으로 선택하고 실제 배차만 확정
      가상 배분을 실재고 예약으로 잘못 저장하지 않음
      다음 실제 사건에서 물리 상태와 지표 갱신

긴급 경보 조건(제안):

$$t_{\mathrm{next}}+\ell_{\min}(t)>d^{\mathrm{use}}-S^{\mathrm{time}},$$

여기서 $t_{\mathrm{next}}$는 다음 정기 결정 틱, $\ell_{\min}$은 현재 관측정보에서 가능한 가장 짧은 합법 경로의 예상 사용 가능 리드타임(틱), 우변은 보호된 확정 사용 요구시각. 현재 즉시 배차 가능 여부도 별도로 검사한다. 경로가 하나도 없으면 불가능 위험을 기록하며 점수를 무한 반복해서 계산하지 않는다. 사건/호출 버전별 발동을 중복 제거한다. 단순 현재 ETA를 다음 결정 시점에도 유지한다고 가정한 선별 조건이므로 실제 다음 시점 가용성을 완전히 예측한다고 해석하지 않는다.

### 5.3 사전등록한 정보·계약 스트레스 조건

| ID | 설계 | 확인할 가설 |
|---|---|---|
| I0 | 모든 팔에 같은 완전한 예정 순서(합성, 연구 논문형) | 알고리즘 자체의 기본 성능 |
| I1 | 확정 호출만 공개, 이후 수요는 집계 forecast | 실제 공개 제약에서 P2/P3의 이익이 유지되는가 |
| I2 | I1에 순서 수정·취소·지연 수신을 합성 | 미래를 아는 오류와 중복 예약 없이 처리되는가 |
| C0 | 모든 품목을 동일 min-max 계약(연구 통제 조건) | 동일 계약 내 순위 효과 |
| C1 | 공용품은 min-max/JIT, 일부 순서공급품은 확정 호출 정보 포함(합성) | 계약별 위험의 구분이 추가 가치를 가지는가 |
| H0/H1 | 정기 240틱만 / 공통 예외 발동 | 정보 창과 의사결정 간격의 상호작용 |
| R0/R1 | 확정 입고만 / 미확정 계획공급 포함 | 낙관적 ETA·입고예측에 대한 의존성 |
| M0/M1 | 일반적 공용품 / 저채택률 옵션품의 구성 변화 | take rate에 따라 완결성 점수 오차가 달라지는가 |

I2의 수정률·지연 분포는 실제 OEM 데이터가 없으므로 임의 숫자를 문헌값으로 쓰지 않는다. 초기 실험에서는 단일 수정·단일 지연·단일 취소라는 결정론적 사건을 먼저 넣고, 판에서 외생 분포를 고정하기 전에는 성능 추정을 하지 않는다. 계약 정보가 없는 현행 판에서 C1을 실제 OEM 공급계약으로 명명하지 않는다.

실증 자료의 반응시간 180–360틱, 사례의 2일 동결(5,760틱), 저채택률 구간 5%, 20%는 서로 다른 독립적인 스트레스 조건의 참고이며 한 공장에서 함께 관측한 값이 아니다. 출처: https://www.automotivelogistics.media/sustainability/volkswagen-autoeuropa-sharpens-its-logistics-efficiency/2592351 ; https://doi.org/10.1108/IJOPM-12-2022-0806 . 기간 환산은 30초/틱 기준이다.

### 5.4 현장 특화 단위 테스트 및 예상 결과

| 시험 | 입력(합성) | 통과 조건 |
|---|---|---|
| M01 min-max | min=10, max=20, OH=8, OO=5, OD=4, 차감 활성 | Oracle 기본식 총 가용 9, 수정 전 보충 11. OD 차감 비활성은 13이므로 발주 없음. 실제 포장 수정은 별도 |
| M02 출하와 입고 | ASN 수신 시 10개, 사용 가능 입고는 이후 틱 | ASN만으로 실제 배치 시작이 발생하지 않음 |
| M03 예상 공급의 이중 계산 | 같은 shipment_ref가 두 메시지에 포함 | 확정 입고에 1회만 반영 |
| M04 순서 변경 | 확정 호출 v1, 결정 뒤 v2 수신 | 이전 결정에는 v1만, 다음 결정에는 최신 유효 v2. 미래 정보 누설 없음 |
| M05 취소 | 예측 10개를 대체하는 확정 10개, 이후 취소 | 예측과 확정 20개로 중복 계산하지 않고 취소 처리 규칙 적용 |
| M06 공유재고 | 공용부품 1개, 두 작지 각각 1개 필요 | 가상 배분의 완결 작지는 최대 1개 |
| M07 참조 불일치 | JIS 요청과 배송 개수는 같으나 구성/순서 참조가 다름 | JIS 지원 판에서 수량 충족과 순서 충족 구분; 현재 합산재고 판은 해당 지표 NA |
| M08 측정점 | 게이트 도착은 납기 내, 라인 사용 가능은 납기 후 | 계약상 도착지표와 실제 조립 정지 지표가 다르게 산출될 수 있음 |
| M09 포장 | 부족 수량 3개, pack 4개, 상한 여유 3개 | 부분포장 계약이 없으면 과적재/상한 위반으로 보충 금지; 예외 계약이 있으면 별도 처리 |
| M10 2시간 경계 | §3.4의 틱 1, 180, 60, 240 | 기본 주기에서는 늦고 예외 결정으로는 도달 가능한 상황이 식별됨 |
| M11 재고 스냅샷 | 두 평가 시각에는 정상, 사이에 하한 위반 | VMI 준수와 전틱 위반량이 다른 값임을 확인 |
| M12 예약과 물리 상태 | 평가 중 생성한 가상 예약 후 후보 미선택 | 실제 사용가능량 변경 없음 |
| M13 데이터 신선도 | 동일 물리 상태, 관측 메시지 수신 지연 | 동일 관측 prefix에서 동일 결정; 정책에 미래/비공개 재고 누설 없음 |
| M14 종료 경계 | 납기 경과 미완료 작지 | 분모 포함 및 보정 지각비 산출 |

M01의 예는 실제 Oracle 공식 min-max 식에서 산출한 합성 수치이다. 나머지도 시험용 명세이며 실행 결과 not found. 근거: https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/famml/how-min-max-planning-replenishment-quantities-are-calculated.html ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03 ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/34de0103497c4b80a7c7fbf6952ff971/28a1b1ef9dd6455ea4e86d45208fdc80.html .

### 5.5 홀드아웃 및 짝 비교

기존 일반 보고서가 제안한 계획을 보존하여 이 보고서에서 새로 seed 범위를 발명하지 않는다.

| 구분 | 판 및 시드 |
|---|---|
| 개발·단위시험 | EU-LEIPZIG, 1001–1015 |
| 동일 판 독립 검정 | EU-LEIPZIG, 2001–2030 |
| 구조 홀드아웃 | Toyota-area Mikawa, BMW Spartanburg, 각각 3001–3030 |
| 후속 독립 확인 후보 | Škoda 및 Hyundai Asan; 튜닝 완료 후 별도 판정 |

위 범위는 기존 보고서에서 연구자가 제안한 값이며 사용자가 승인한 값이나 충분한 검정력이 보장된 표본 수가 아니다. 원 보고서 URL: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q127/webgpt.md .

각 판·시드·스트레스 조건에서 정책만 바뀌도록 초기상태와 외생 수요/교통/정보 공개 trace, 메시지 버전, 생산 순서를 공통 고정한다. 난수 호출 순서가 바뀌어도 외생 사건의 내용이 바뀌지 않는지 확인한다. 실험 설정·코드 해시·후보 생성·실행 제한시간을 기록한다. 주 비교는 기존 제안과 같은 P3 대 P1, 실제 도입 비교는 P3 대 P0. P3-E 대 P3는 재계획 예외 효과로 별도 평가하고 P3-E와 P1-E를 비교해야 예외 발동을 제외한 순위 차이를 알 수 있다.

홀드아웃에서 정보 부족이 실제 구조적으로 다른 경우 그 사실을 공개하고, 결과를 본 뒤 계약 모드와 예측 창을 변경하지 않는다. 두 홀드아웃을 pooled 평균 하나로 숨기지 않고 판별 결과를 기록한다. 이 설계는 기존 보고서의 짝 비교를 따른 것이다. 공장 실제 운영조건을 측정한 실험이 아니다.

### 5.6 판정 장부 및 현장식 실패 정의

우리 장부에서 종료 때 미완료인 작지는 지각비를 청구하지 않는 문제가 잠정 보고되었다. 기존 보고서와 동일하게 원 장부를 유지하고 평가용 발생 지각비를 병행 계산한다.

$$C_{\mathrm{adj}}=C_{\mathrm{old}}+
\sum_{j:\,\mathrm{open\ at}\ T}\lambda_j Q_j[T-d_j]_+.$$

$\lambda_j$는 cost unit/(개·틱), $Q_j$는 현행 장부의 작지 수량, $T,d_j$는 틱. 실행 시작부터 존재한 지각과 종료 경계는 기존 보고서의 회계 규칙을 동일하게 적용한다. 원 장부 수정이 아니라 동일 사건 로그에서 평가용 비용을 추가 산출하는 제안. 외부 현장 회계의 의무 규칙이라는 근거는 not found. 출처: 사용자 제공 장부 정의 및 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q127/webgpt.md .

각 판의 동일 시드에 대해

$$D_s^C=100(C_{\mathrm{adj},P,s}-C_{\mathrm{adj},B,s})/C_{\mathrm{adj},B,s},$$
$$D_s^O=OTIF_{P,s}-OTIF_{B,s}.$$

비용차는 %, 정시율 차는 위에서 백분율로 정의했으므로 pp. 기준 비용 0인 경우 상대차 NA 및 절대차를 별도 출력한다. 짝차이 신뢰구간, 허용폭, 다중 비교 규칙은 기존 보고서의 계획을 재사용한다. 구체적인 도입 판정 계약 수치 전문: not found. 사전 확인 없이는 임의 허용률을 넣어 합격을 선언하지 않는다.

현장 계약 지표를 추가한다.

| 지표 | 정의·단위 | 실패의 의미 |
|---|---|---|
| 확정 호출 배송 정확도 | §2.6 DA, %, 평가대상·측정점·허용범위 동결 | 양이나 시간이 틀린 배송 증가 |
| 순서 참조 정확도 | 추적 가능 JIS 코호트의 정확 참조·순서·수량·시간 충족률, % | 실물 순서 공급의 실패; 추적 없으면 NA |
| VMI 준수율 | §2.6 $VMI_{\rm ok}$, %, 지정 스냅샷 | 재고계약 위반 |
| 재고 위반량 | 개·틱 | 스냅샷이 가리는 하한 위험 |
| 데이터 신선도 | decision_tick − as_of_tick, 틱 | 오래된 관측에 의한 잘못된 의사결정 |
| 응답 여유시간 | §2.3 $s_{ir}$, 틱 | 재계획·운송 리드타임 불충분 |
| 완결성 예측 실현 | 추가 시작 가능 예측과 실제 시작 차, 배치; 별도 실제 정지·지각비 | 가용성 모델과 조립 병목의 불일치 |
| 긴급운송 | 긴급 발동 횟수·트럭-틱 및 실제 기존 비용분류, cost unit | 공급 안정성의 비용 전이 |
| 법규/물리 제약/신규 막힌 작지 | 기존 판정 계약의 사건 건수 | 경제적 이익으로 상쇄하면 안 되는 제약 |

근거: 납품·VMI·생산차질 측정 https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; 공급자 모니터링 https://www.iatfglobaloversight.org/wp/wp-content/uploads/2024/11/IATF-16949-SIs-Nov-2024.pdf ; JIS https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03 . 세부 분모와 시간단위는 TAKT용 제안이다.

### 5.7 반증 조건(성능 우위와 도입 비열등을 분리)

| 관찰 | 판정 |
|---|---|
| P3가 I0에서는 이기지만 I1/I2 홀드아웃에서 비용·정시율 허용폭을 위반 | 현재 정보창을 사용하는 현장 이식 가설 반증. 미래 정보에 의존한 개선으로 보아야 함 |
| 동일한 후보·시간 제약에서 P2/P3가 공유재고를 중복 배분하거나 순서 오류를 숨김 | 구현 무효. 장부 개선 수치가 있어도 채택하지 않음 |
| VMI 계약 또는 확정 납품의 허용 위반을 추가로 발생시킴 | 해당 계약 조건에 따라 탈락. 모든 품목에서 하한이 하드 제약이라는 뜻은 아님 |
| P3에서 완결성 예측은 개선되나 보정 비용·실제 정지·정시율이 나빠짐 | 완결 점수가 엔진의 경제적 목적과 일치한다는 가설에 반하는 증거 |
| P3-E만 유리하고 같은 예외 권한을 준 P1-E와 차이가 사라짐 | 주된 효과는 의사결정 빈도 개선일 가능성. BOM 점수 효과를 주장하지 않음 |
| P3가 원 장부에서는 유리하지만 보정 장부에서는 반대 | 종료 미완료 작지 편향을 점검. 원 장부만으로 우위 선언 불가 |
| 새 법규 위반, 물리 상한 위반, 계약상 금지된 새 blocked work order | 사전 정의한 강제 조건에 따른 탈락 |
| 짝차이 구간이 허용폭 양쪽에 걸침 | 불확정; 동등·우월·열등 중 하나를 임의 단정하지 않음 |

경제효과 판정의 정확한 형태: 상대비용 허용 증가폭 $\delta_C$, 정시율 허용 감소폭 $\delta_O$를 현행 판정 계약에서 취하며, 짝차이 구간 상한 $U_C\le\delta_C$ 및 하한 $L_O\ge-\delta_O$를 비열등 후보의 기본 조건으로 한다. 반대로 $L_C>\delta_C$ 또는 $U_O<-\delta_O$이면 사전 가설에 반하는 증거. 의미 있는 비용 우위는 미리 정한 최소 개선폭에 대한 더 엄격한 판정을 사용한다. 실제 허용폭과 수행 결과는 not found. 이 절은 기존 일반 보고서의 판정 계약을 재사용한 프로젝트 설계이다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q127/webgpt.md

## 6. 현장 관점의 최종 판정

현업의 공통적인 구조는 '개별 품목 보충을 없애고 차량 전체를 같이 운반'하는 것이 아니다. 공급모드마다 계약상 보충 신호와 측정 지점이 다르고, 차량의 순서가 중요해지는 경우에도 물류망의 여러 지점에서 순서화·공용재고 배분을 수행할 수 있다. (근거: https://www.odette.org/process/ordering ; https://www.odette.org/process/inventory-management ; https://www.press.bmwgroup.com/usa/article/detail/T0017458EN_US/statement-by-dr-norbert-reithofer-opening-of-the-bmw-plant-leipzig-press-conference?language=en_US ; https://learning.sap.com/courses/describing-sap-for-automotive-supply-chain-and-manufacturing/operating-supply-to-customer-processes-in-sap-solutions-just-in-time-just-in-sequence_ffa985cf-33e4-477e-a5e1-09608dcf5ed2 .)

따라서 TAKT에서는 1차로 현재 수량 합산재고를 유지하고, 2차로 확정 호출·품목별 보충 계약·관측 시점·사용 가능 ETA를 공통 정보 계약으로 추가하여 비교하고, 3차로 공개된 확정 작지의 가용성 검사를 우선순위에 시험 적용한다. 물리적 JIS나 키팅이 필요한 경우에는 라벨·모듈·순서 추적 및 현장 순서화 위치를 별도 모형으로 구현해야 한다. 이 개발 순서는 본 보고서의 판단이며 사용자 승인 또는 성능 입증 결과가 아니다.

**not found 총괄:** 실제 대상 OEM별 SKU 안전재고, 정확한 동결/반응 시간 분포, 실측 BOM·호출·재고·트럭·정지의 결합 데이터 및 라이선스, 원 연구의 공개 구현, TSS 대 BOM 우선의 직접적인 산업 head-to-head 수치, 보편적 표준 우선순위 공식, 최적 보충/완결 가중치, 우리 판의 실제 효과·합격 허용률. 공개한 벤더 문서는 운영 의미의 증거이지 성능의 증거가 아니다.

### 최종 요약: 이 관점이 우리 사례에서 바꾸는 것 → 출처

| 우리 사례에서 바꿀 것 | 지지하는 원문·공식 출처 |
|---|---|
| 전 품목 단일 점수 대신 min-max/JIT/JIS 공급계약 모드를 명시하고 동일 계약조건에서 순위만 비교 | Odette https://www.odette.org/process/inventory-management ; https://www.odette.org/process/ordering ; SAP https://help.sap.com/docs/SAP_ERP/15f6005df5a343d096f63b554e47e14a/07d5c353b677b44ce10000000a174cb4.html |
| 확정 호출·예측·출하·사용 가능 입고·메시지 버전을 구분하여 미래 정보 누설 및 중복 공급 제거 | VDA https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 ; https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03 ; Odette https://www.odette.org/uploads/resources/document/OM24_INVRPT.pdf ; Jonsson et al. (2024) https://doi.org/10.1108/IJOPM-12-2022-0806 |
| 확정 입고를 포함한 TSS/커버리지와 작지 전체 필수부품 가용성 검사를 같이 계측하되 가상 배분과 실제 예약을 분리 | SAP https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/fe39e10a9a864a8f8dc9537704f0fa13/2f53ba53422bb54ce10000000a174cb4.html?locale=en-US ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/34de0103497c4b80a7c7fbf6952ff971/28a1b1ef9dd6455ea4e86d45208fdc80.html |
| 동일 차량의 모든 부품을 한 트럭에 넣는 것을 필수로 두지 말고 공장 내부 순서화와 외부 합짐을 분리 | BMW https://www.press.bmwgroup.com/usa/article/detail/T0017458EN_US/statement-by-dr-norbert-reithofer-opening-of-the-bmw-plant-leipzig-press-conference?language=en_US ; Škoda https://www.skoda-storyboard.com/en/press-releases/skoda-auto-opens-automatic-small-parts-warehouse-at-main-plant-in-mlada-boleslav/ |
| 240틱 기본 결정과 공통 예외 발동을 분리 검증; 짧은 확정 순서창을 별도 스트레스 조건으로 설정 | Volkswagen Autoeuropa https://www.automotivelogistics.media/sustainability/volkswagen-autoeuropa-sharpens-its-logistics-efficiency/2592351 ; SAP https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/99275ff9becf4f8fad682ed8e7f94417.html |
| 작지 OTIF 외에 납품 정확도·VMI 준수율·생산차질을 구분하고 계약상의 측정점 기록 | Odette/AIAG LK03 https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; IATF https://www.iatfglobaloversight.org/wp/wp-content/uploads/2024/11/IATF-16949-SIs-Nov-2024.pdf |
| ERP min-max와 BOM 예약의 의미를 합성 fixture로 검증한 후 홀드아웃 배차 시험 | Oracle https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/famml/how-min-max-planning-replenishment-quantities-are-calculated.html ; ERPNext https://docs.frappe.io/erpnext/production-plan ; https://github.com/frappe/erpnext ; 기존 연구 설계 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q127/webgpt.md |
