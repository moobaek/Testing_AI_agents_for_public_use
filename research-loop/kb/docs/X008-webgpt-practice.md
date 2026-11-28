---
id: X008-webgpt-practice
question_id: X008
domain: logistics
source: webgpt-practice
title: 자가차량과 긴급 외부차량 혼합
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #8 — 상시 증차보다 부족 순간에만 외부 운송력을 구매하는 것이 경제적인지 비교할 필요가 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X008 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 간헐적 자재 위기에 대한 호출형 도로 운송의 실무적 타당성: 표준, 계약, TMS 및 시장자료

- 조사일: 2026-11-28
- 대상: TAKT 자동차 인바운드 물류, 29대 보유 차량 기준판
- 판정: **실무적으로 존재하는 조달 방식이며 조건부 경제성 가설을 지지한다. 그러나 현지 긴급 차량의 실측 가용성·가격·실제 입고 성공률과 TAKT 짝 비교 결과가 없어 채택 확정은 불가하다.**
- 관점: 실제 현장의 승인, 조달, 이행, 지출, 서비스 실패, 공급망 연속성 및 데이터 계약. 수리 이론과 공개 VRP 벤치마크의 일반적인 설명은 기존 보고서와 중복하지 않고 실제 운영과 연결되는 내용만 다룬다.
- 선행 보고서: GitHub master의 기존 X008 webgpt.md를 읽고 그 출처 목록 및 §4–6의 수치·범위를 확인했다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X008/webgpt.md
- 증거 등급: [법규] 공식 법령; [표준/지침] 공인 기관 및 업계 권고; [고객 요구] 특정 고객의 계약·공급자 매뉴얼; [제품 기능] 벤더 공식 기술문서; [벤더 주장] 공급자 자체 사례·광고; [실증] 관측 거래 자료의 연구; [계산실험] 모델 계산 결과; [내부] 사용자와 프로젝트 내부 자료; [제안] TAKT 적용을 위해 새로 유도한 식·실험; [not found] 이번 조사에서 확인하지 못한 자료. 벤더의 기능 지원은 그 기능의 보편적 활용률이나 성과 입증과 다르다.

## 1. 요약: 현장에서는 무엇을 사는가

현실의 대안은 단순한 보유/외주 이분법이 아니다. 자체 보유 차량과 장기간 전용 계약 차량은 기본 용량을 확보한다. 일반 노선 계약은 계약 운임을 확보할 수 있어도 특정 시각 차량의 존재를 보증하지 않는 경우가 있으며, 스폿은 한 건에 대한 실행 조달이다. 위기 전용 예약권은 이들과 달리 일정 조건에서 실제 대응 용량을 제공한다는 약정을 구체화해야 한다. 미국의 일반 TL 계약에 관한 Acocella & Caplice(2023), Journal of Business Logistics의 분류와 Ryder의 전용 운송 상품 설명이 이러한 구분을 뒷받침한다. https://doi.org/10.1111/jbl.12333 ; https://www.ryder.com/en-us/logistics/transportation-logistics/dedicated-transportation

이번 보완 조사에서 기존 보고서에 없었던 핵심 자료는 다음과 같다.

| 새 근거 | 확인한 내용 | TAKT에서 의미하는 것 |
|---|---|---|
| VDA 4933 Part 1/3(2023) | 운송 주문과 주문 확인의 표준화 | 구매 요청과 운송 확인을 다른 이벤트로 분리 |
| Oracle OTM 25C/26B, SAP TM | 가격 입찰, 낙찰, 별도 수락, 타임아웃, 재입찰과 자원 미확보 상태 | 낙찰 시 트럭 생성·배송 성공 처리 금지 |
| HARMAN Automotive(2024), Daimler Truck NA(2025) 공급자 매뉴얼 | 긴급 운송 사전 승인과 비용 부담 주체의 구분 | 위기 예산, 승인 시각, 실제 운임을 기록 |
| CNR 프랑스 운송 원가 참조값(2025년 12월 기준) | 거리·서비스시간·운용일수의 세 부분 원가 계산 | 보유 1대의 비용과 1회 스폿 요금을 같은 회계 경계에서 비교 |
| 독일 상법 HGB §§412,415,431 | 대기비, 계약 취소 시 권리, 지연 책임 한도의 예 | 무료 취소·무료 도크 대기·라인 정지 손실의 자동 상환을 가정하지 않음 |
| 일본 국토교통성 MLIT(2024 고시) | 지속 가능한 법규 준수 운송을 위한 표준 운임 참고체계 | Mikawa 판에서 유럽 단가를 그대로 복사하지 않음 |
| Toyota–Penske(2025) | 실제 자동차 제조 현장의 전용 계약 운송 사례 | FCT와 자가 보유 사이에 전용 계약 대안이 존재 |

출처: https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06 ; https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/execution/web_tender/spot_bid_tender.htm ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/configuration/spot_bid_tenders_configurations.htm ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/6c921d2b67584ec2a2a7c0bcc8a0b8dc.html?locale=en-US&version=LATEST ; https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf ; https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD06000039.2025-01.EN.pdf ; https://www.cnr.fr/espace-standard/2 ; https://www.gesetze-im-internet.de/hgb/__412.html ; https://www.gesetze-im-internet.de/hgb/__415.html ; https://www.gesetze-im-internet.de/hgb/__431.html ; https://www.mlit.go.jp/jidosha/jidosha_tk4_000118.html ; https://www.gopenske.com/penske-logistics-recipient-of-innovation-award-from-toyota-north-america/

**권고:** 29대에 무료·즉시·무제한 외주 버튼을 추가하지 않는다. 이미 사전 승인된 협력 운송사 목록에 대해 견적·확정·실제 차량 배치·운송·입고를 모델링하는 유한 조달 레버를 실험한다. 구매의 대상은 트럭의 수가 아니라 특정 위치, 시간, 장비, 운전자와 적법한 운행 가능 시간이 결합된 운송 서비스다. [제안, 위 자료의 종합]

## 2. 계약 및 표준 관점에서의 운영 정의

### 2.1 계약 방식별 서비스 경계

| 유형 | 확보하는 대상 | 지불 구조 | 남아 있는 불확실성 | 근거 |
|---|---|---|---|---|
| Owned/private fleet, 보유 차량 | 자사 통제 차량 및 인력 | 장기 보유 고정비와 운행비 | 정비, 운전자 근무, 공차 접근, 위치, 도크 | Ryder TCO https://www.ryder.com/en-us/logistics/transportation-logistics/dedicated-transportation/total-cost-of-ownership |
| Dedicated contract carriage, 장기 전용 용차 | 합의된 운송 자원·운영 서비스 | 기간 약정, 사용량, 별도 실비 | 계약 대수의 동시 가용성, 대체차, 휴일, 초과 용량 | Ryder 상품 https://www.ryder.com/en-us/logistics/transportation-logistics/dedicated-transportation |
| Contracted lane rate, 노선 계약 | 지정 노선 운임과 거래 조건 | 건당 약정 운임 | 개별 tender의 수락·차량 가용성; 미국 일반 TL의 비구속 물량 관행 | https://doi.org/10.1111/jbl.12333 |
| Spot, 건별 스폿 | 특정 운송 건에 대한 시장 구매 | 건별 견적, 청구 부대료 | 적격 견적 미수신, 가격, 지연, 취소 | TIMOCOM https://www.timocom.co.uk/services/freight-forwarders?baid=0 ; Oracle https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/execution/web_tender/spot_bid_tender.htm |
| Dedicated emergency trip, 긴급 건별 전용차 | 특정 화물의 직접 운송 | 긴급 건별 운임 | 실제 적재차종, 준비/픽업, 지연·실패 | ACS https://www.acstimecritical.com/news-blog/keeping-a-production-line-going-with-expedited-automotive-equipment/ |
| Callable reserve, 유한 예약 호출권 | 지역·시간·차종별로 합의된 대기 용량 또는 응답 SLA | 예약료+행사료, 최소약정, 미사용 비용, 초과 요율 | 계약상 약정과 물리적 이행 사이의 차이 | [제안] take-or-pay/전용 계약 개념을 조합; https://doi.org/10.1111/jbl.12333 ; https://www.ryder.com/en-us/insights/blogs/transportation/dedicated-transportation-ultimate-guide |

Ryder의 전용 계약 상품은 차량과 운전자를 제공하고 정비·준법 등을 관리하며 용량 보장을 상품 가치로 제시한다. 그러나 공개 소개 페이지에는 Leipzig에서 30분 이내 도착하는 비상용 트럭의 수, 동시 호출 상한, 가용률 보상 조건이 없다. **not found**. 따라서 상품상의 guaranteed capacity와 실행상의 즉시 픽업은 다른 속성으로 계약에 표현해야 한다. https://www.ryder.com/en-us/logistics/transportation-logistics/dedicated-transportation

TIMOCOM은 거래 당사자가 가격과 지급 조건을 협의하며 자신은 매칭 플랫폼임을 안내한다. Trans.eu의 Direct Offers 역시 상대방이 수락한 뒤 주문 목록에 나타나는 구조를 설명한다. 즉 플랫폼 검색 결과 또는 광고된 전체 운송사 수를 호출 가능한 차량 대수로 볼 수 없다. https://www.timocom.co.uk/services/freight-forwarders?baid=0 ; https://tff.trans.eu/en/solutions/direct-offers/

### 2.2 국제 표준, 업계 지침 및 고객 요구의 적용 구분

| 문서 (발행자/연도) | 확인 가능한 범위 | 실무 모델 적용 / 과도한 해석 방지 |
|---|---|---|
| IATF 16949:2016 §6.1.2.3, FAQ 29(2022년 5월 개정, p.27) | 공급 연속성 위험과 대체 조치, 이해관계자 통지, 정기 시험 및 유효성 검증 | 예약 용량/협력사 확보뿐 아니라 실제 위기 대응 훈련을 검증. 특정 트럭 대수·가격은 요구하지 않음. https://iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf |
| AIAG & Odette MMOG/LE v6 | 자동차 공급망 역량 자체평가; 용량 계획·위기 관리 포함 | 조달 레버를 위험 관리와 지속 개선의 한 부분으로 관리. 전체 유료 평가항목의 구체 점수·항목번호는 not found. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
| Odette LK03 v2.01(2020년 5월), Key Performance Indicators for Automotive Supply Chain Management | OEM/협력사 공급망 KPI 공통화 | 운송사 KPI와 공장 작지 정시율의 분모를 명시; 전체 정의의 수치 기준은 not found. https://www.odette.org/resources/planning-and-performance |
| Odette LG10 v1.0(2014년 6월), Supply Chain Risk Management | 공급망 위험의 식별·측정·관리 지침 | 공동 경색을 포함한 비상조달 시나리오. https://www.odette.org/resources/planning-and-performance |
| VDA 4933 Parts 1 and 3 v3.1(2023년 6월 29일) | 자재 운송 주문 및 확인 절차 | 주문 ID와 확인 ID, 응답 시각 연계. ZIP 내 전체 세그먼트는 이번 조사에서 확인하지 못했으며 정식 EDI 호환 구현을 선언하지 않음. https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06 |
| GS1 EPCIS 2.0 | 공급망 개체의 실물 사건을 시간·위치·업무 맥락과 연결 | 운송 중/입고 실적 추적을 주문 확인과 분리. https://www.gs1.org/standards/epcis ; https://support.gs1.org/support/solutions/articles/43000755325-what-is-electronic-product-code-information-services-epcis- |
| ISO 22301:2019 및 2024 개정 | 사업 연속성 관리 체계; 2026 CD는 개정 진행 중인 초안으로 확인 | 비상 조달 레버는 복구 목표와 시험을 갖춰야 한다는 일반 참조; 2026 초안을 발효 표준으로 취급하지 않음. https://www.iso.org/standard/93606.html |

[not found] ISO, IEC, SEMI, VDI, ASTM, SAE 또는 VDA의 공개 규격에서 자동차 인바운드 위기용 29대 기준 보유/스폿 최적 혼합, 분 단위 의무 차량 도착시간, 유럽 공통 콜아웃 운임 또는 수락률 목표를 직접 규정한 문서. 반도체 공정 규격을 본 도로 물류의 조달 성능 표준으로 억지 적용하지 않는다.

IATF의 위험 관리 요구는 대체수단의 효과성 검증이지 특정 조달 방식의 선택 명령이 아니다. MMOG/LE의 premium freight 용어집은 계약된 납품 외에 발생하는 추가 비용에 해당하는 것으로 설명한다. 따라서 모든 외주 운임을 premium freight라고 부르면 안 된다. 정기 계약 운송과 정상적인 스폿 구매, 기존 서비스 수준을 높인 긴급 운송을 별도로 태그한다. 출처: https://www.odette.org/mmoghelp/en/9_mmog_glossary_v41_en.html

### 2.3 자동차 OEM/Tier 1의 긴급 운송 승인 및 비용 책임

[고객 요구] HARMAN Automotive, Global Supply Chain Operations, Supplier Logistics Manual(2024-03), pp.15–16. HARMAN 부담의 일반 운송에서 70kg 초과 화물은 TMS를 통한 예약과 지정 운송사 통보 절차를 설명한다. 일반 운송 서비스 수준·모드·경로에서 벗어나는 경우 공장 자재 담당자와 공급자 간 사전 합의 및 기록이 필요하다. 공급자 책임의 지연은 공급자가 긴급운송 비용을 부담하며 추적 가능성을 제공한다. 반대로 정상 주문을 준수한 공급자에 대한 HARMAN의 긴급 요청은 별도 승인 흐름이다. 이 70kg 기준은 HARMAN의 일반 운송 채널 구분으로, TAKT 차량의 용량 기준이나 다른 OEM 공통 규정이 아니다. https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf

[고객 요구] Daimler Truck North America, Doing Business with Daimler Truck North America LLC(01.2025 Rev.2), §13.6 p.72. DTNA가 부담하는 프리미엄 운송은 발송 전 승인, 지정 운송 방식/운송사 및 추적 정보가 요구된다. 공급자 납기 지연에 따른 긴급 운송의 증가 비용은 공급자에게 청구될 수 있다. https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD06000039.2025-01.EN.pdf

[제안] 경제성 실험은 통합 네트워크 총원가 관점을 기본으로 한다. 공장 A가 공급사 B에게 비용을 chargeback하면 동일 네트워크 내에서는 비용의 부담자가 바뀌는 것이지 실제 외부 운임이 사라지는 것이 아니다. 기존 ledger를 바꾸지 않으며 별도로 cost_owner, cause_owner, authorization_id, gross_external_charge, chargeback_amount, paid_by를 기록한다. 외부 법인으로 비용을 이전하여 개선되는 OEM 회계 관점은 명시한 별도의 대안만 허용한다. 실제 청구 계약이 제공되지 않았으므로 자동 상환액은 0이 아니라 미확정(not found)으로 기록하고 주시험의 총원가에서 임의 차감하지 않는다.

## 3. TMS 벤더가 이미 구현한 실행 단계: 정보와 실패를 분리

### 3.1 RFQ와 낙찰은 실제 차량 확정과 다르다

[제품 기능] SAP TM은 RFQ 기반 운송사 견적과 직접 운송 주문을 구분한다. 견적 접수 후 화주 평가·낙찰이 있으며, 가격 또는 날짜 수정 가능 여부와 회신 기한은 설정한다. Broadcast tendering에서는 먼저 적격 견적을 채택하거나 기한까지 모아 최저 가격을 선택하는 등 구성이 가능하고, 적격 견적이 없으면 다음 단계로 진행한다. 출처: SAP S/4HANA TM 2025 FPS01(2026), Freight Tendering 및 Broadcast Tendering; SAP TM 9.6 FPS02, Acceptance or Rejection of a Freight Request for Quotation. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/6c921d2b67584ec2a2a7c0bcc8a0b8dc.html?locale=en-US&version=LATEST ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/d1664fd54c02405a967d6784a2ae5ec7.html ; https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/d245838d236a40e6a8d52b60f365dab7.html

[제품 기능] Oracle Transportation Management 26B의 Spot Bid Tenders Configuration은 입찰 마감시 조정 운임 기준으로 선택하고 무응답이면 자원 미확보 상태로 처리한다. 25C Spot Bid Tender와 24A 릴리스 문서는 낙찰 운송사가 후속 tender를 거절하거나 기한을 넘긴 경우에 다음 공급자로 넘어갈지, 미확보로 종료할지 설정하는 기능을 설명한다. https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/configuration/spot_bid_tenders_configurations.htm ; https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/execution/web_tender/spot_bid_tender.htm ; https://docs.oracle.com/en/cloud/saas/readiness/logistics/24a/otm24a/24A-otm-wn-f30499.htm

**실무적 시사점:** 이 문서들은 최저가 낙찰 자체가 차량 확보가 아님을 직접 보여준다. 이것은 단순 연구용 가정이 아니라 상용 시스템이 지원하는 업무 상태다. 제품별 고객 실제 설정값 및 사용 비율은 not found.

### 3.2 TAKT의 계약/실물 상태 기계 (신규 설계 제안)

| 상태 | 그 순간 확보한 정보 | 다음 상태/실패 분기 | 차량 및 비용 |
|---|---|---|---|
| NEED | 알려진 재고, 작지, 차종, 희망시간, 품목·수량 | 자재담당 승인 또는 일반 배차 | 외부 차량 없음 |
| AUTHORIZED | 예산 상한, 승인권자, 허용 운송사 | RFQ / direct tender | 계약상 요청료가 있으면 기록 |
| RFQ_OPEN | 견적 요청 시각, 마감, 허용 변경 범위 | quote, reject, timeout | 물리적 운송 슬롯은 확정되지 않음 |
| QUOTED | 실제 수신한 가격·유효기간·제안 날짜 | award 또는 withdraw/expire | 견적 자체는 입고·차량 확보 아님 |
| AWARDED | 선택된 조건·운송사 | confirm / decline / timeout | 확정되지 않은 경우 재조달 |
| CONFIRMED | 실제 배정 조건, 계약 성립 시각, 예정 장비 | 배차 / carrier cancel / shipper cancel | 약정 용량 차감, 지급 의무 발생 여부 |
| EN_ROUTE_TO_PICKUP | 차량 위치, 운전자 상태, ETA | 픽업 도착 / no-show | 공차 접근과 운전자 시간 소비 |
| AT_PICKUP / LOADED | 실제 도크·적재 검수 | 출발 / 준비 실패 / 부분 적재 | 출발 재고 감소 및 운송중 증가 |
| IN_TRANSIT | 운송중 화물, 트럭, 실제 이동 | 도착 / 고장 / 지연 | 슬롯 점유 및 시간·법규 제약 |
| AT_DELIVERY / RECEIVED | 하역과 입고 확정 수량 | 정상 완료 / 일부 미입고 | 실제 입고 후에만 재고 증가 |
| CANCELLED / FAILED | 사유·주체·확정 이후 여부 | 원래 요청 재개 또는 기존 차량 대기 | 실패 지출 및 남은 작지 유지 |
| INVOICE_OPEN / SETTLED | 최종 청구·부대료·지급 근거 | 지급/분쟁 | 기존 장부에 실제 의무 귀속 |

주문 상태 기계는 SAP/Oracle/VDA를 참조한 TAKT 자체 제안이며 실제 표준 메시지 코드를 그대로 재현한다는 뜻은 아니다. 운송 물리 이벤트는 EPCIS의 사건 데이터 개념을 참조한다. 근거: https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/execution/web_tender/spot_bid_tender.htm ; https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06 ; https://www.gs1.org/standards/epcis

공차 접근은 외부 운송사가 부담하는 시간이지만 차량을 순간 생성시키면 안 된다. 외부에 실제 발생한 연료·인건비는 운임에 포함되어 있다면 통합 ledger에서 다시 차량 자가 비용으로 더하지 않는다. [제안]

### 3.3 어떤 시점의 가격을 사용할 것인가

시각 t의 정보집합을 $\mathcal F_t$라 한다. 당시 알려진 계약 운임, 도착한 견적, 만료시각, 응답 대기 및 자재 계획만 이용한다. [제안]

| 단계 | 가격 데이터의 성격 | 정책에서 사용 |
|---|---|---|
| 요청 전 | 노선 계약, 공개 참고 지수, 이전 거래, 사전 승인 상한 | 예측/계약에 한정 |
| 견적 단계 | 공급자 제출 단가와 적용 조건, 유효시각 | 해당 시점에만 확정된 정보 |
| 낙찰·수락 | 선택된 가격, 별도 조항 및 시간창 | 약정 비용/의무 |
| 이행 | 예상하지 못했던 대기, 취소, 추가 작업 | 실제 발생 시 원인 및 금액 기록 |
| 청구 | 실제 최종 지급액 | 사후 비교 및 보정; 과거 정책에 유출 금지 |

SAP의 가격/날짜 협상 기능과 Oracle의 입찰화면에서 확인되는 운임·픽업·배송 시간 필드가 이 구분을 지지한다. https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/d245838d236a40e6a8d52b60f365dab7.html ; https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/execution/web_tender/spot_bid_tender.htm

### 3.4 위기 대응 시간의 정확한 정의

[제안] RFQ 요청 t_0, 첫 견적 t_q, 낙찰 t_a, 확정 t_c, 실제 픽업 도착 t_p, 상차종료 t_l, 하차 도착 t_d, 검수/입고 t_u, 희망 픽업 t_p* 및 생산 필요시각 t_n을 모두 기록한다. 단위는 tick, 실제 외부 거래자료는 UTC 타임스탬프와 현지 시간대로 보존한다.

$$
L_{\rm book}=t_p^*-t_0,\quad L_{\rm quote}=t_q-t_0,\quad
L_{\rm confirm}=t_c-t_0,\quad
L_{\rm ready}=t_u-t_0.
$$

$$
L_{\rm ready}=(t_q-t_0)+(t_a-t_q)+(t_c-t_a)
+(t_p-t_c)+(t_l-t_p)+(t_d-t_l)+(t_u-t_d).
$$

각 항은 각각 견적 대기, 선정, 확정, 차량 접근, 픽업 현장, 주행, 입고 현장을 의미한다. RFQ 없는 직접 계약에서는 해당 단계를 생략하거나 동일 시각으로 둔다. 타임아웃/미확정에는 t_c를 가공해 넣지 않는다. [제안, SAP/Oracle 업무 흐름을 기반으로 구성]

Oracle의 순차 step tender 방식은 선호 운송사부터 요청하되 단계 타이머가 끝나면 다른 후보에도 요청할 수 있다. 늦게 회신한 운송사가 항상 선택되는 것은 아니다. 또한 운영 시간 달력과 응답 타임아웃을 연계하는 기능을 설명한다. 현장 호출 시간은 단순 평균뿐 아니라 요청 시각, 야간/휴일 여부, 종료 기한에 조건화한다. https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/shipment_manager/step_tender_shipment.htm ; https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/execution/web_tender/configure_online_book_and_tender.htm

[not found] 대상 5개 공장과 일치하는 적격 중량 트럭의 RFQ 회신, 확정, 픽업 및 자재 사용 가능까지의 각 분포와 실제 SLA 달성률. 사업자의 빠른 배차 광고를 이 값으로 대신하지 않는다.

## 4. 원가, 취소, 정체 및 법적 위험: 실제 숫자가 있는 곳

### 4.1 프랑스 Comité national routier(CNR)의 원가 3요소

[공식 업계 원가 참고] CNR, Longue distance ensemble articulé – Gazole, 2025년 12월 경제조건 원가표; Régional ensemble articulé – Gazole, 2024년 12월 경제조건 원가표. https://www.cnr.fr/espace-standard/2 ; https://www.cnr.fr/espace-standard/3?page=2

$$
C_{\rm operation}=CK\,d+CC\,h+CJ\,j.
$$

d는 해당 운송에 필요한 실제 총 주행거리(km; 적재·접근·공차 포함), h는 운전자 서비스시간(h; 운전 및 다른 작업시간), j는 차량 사용 운용일수(day); CK는 EUR/km, CC는 EUR/h, CJ는 EUR/운용일이다. 이 식은 배분된 운송 원가이며 유상 운임 그 자체나 추가 차량의 단기 한계원가가 아니다.

| 항목 | 프랑스 장거리 디젤 연결차량, 2025-12 | 프랑스 지역 연결차량, 2024-12 | 단위 |
|---|---:|---:|---|
| CK (통행료 포함) | 0.572 | 0.571 | EUR/km |
| CK (통행료 제외) | 0.474 | 0.496 | EUR/km |
| CC | 28.23 | 23.60 | EUR/서비스시간 |
| CJ (차량 및 구조비) | 216.07 | 214.89 | EUR/운용일 |
| 연간 전체 운송 원가 | 170,802 | 153,932 | EUR/차량·연 |

출처: 위 CNR 원가표의 Recomposition des coûts / Formule trinôme. 지역 차량 표의 날짜는 직접 열린 HTML의 2024년 12월을 사용했다. 검색 색인의 2025년 12월 값과 섞지 않았다.

장거리표의 CK는 연료·타이어·정비·통행료의 단위거리 비용을 합한 것이다. 별도 차량 고정비와 구조 간접비도 원가에 포함된다. 예시로 운송 총거리 200km, 서비스시간 5h, 차량 사용 1일인 가상의 지역 운송에 대해 0.571×200+23.60×5+214.89=447.09 EUR이다. [계산 예시] 이 값은 지역차량 2024년 12월의 평균 배분 원가 사례이며 실제 Leipzig 견적은 아니다. 견적이 447.09보다 싸다는 이유만으로 위기를 외주화하면 안 된다. 기존 차량의 일부 고정비는 이미 지출한 비용이며 위기에서 보유 차량을 다른 일에 쓸 기회가 있고, 외주 실패시 정지비가 달라지기 때문이다. [제안]

특히 CJ는 운용일당 배분 비용이다. 8.6일의 달력기간에 CJ를 그대로 곱해서 증차비를 확정하지 않는다. 자가 보유의 임금/감가/자본/구조비는 실제 달력기간 귀속 기준과 기존 장부를 먼저 대사한다. CNR의 비용 구성은 누락항목 탐색용이지 현재 TAKT 장부를 교체하는 명령이 아니다.

### 4.2 일본 표준 운임과 지역별 외삽 한계

[정부 지침] 일본 국토교통성(MLIT), 2024-03-22 고시 제209호의 표준 운임 안내는 운전자의 노동조건과 적법한 지속 가능 운송을 지원하는 교섭 참고 운임이라는 취지를 설명한다. 실제 체결가격이나 긴급 구매 보장이 아니다. https://www.mlit.go.jp/jidosha/jidosha_tk4_000118.html

[제안] Mikawa는 해당 지역의 실제 운임표, 거리제/시간제, 차량 클래스, 하역/대기/할증 계약을 적용할 수 있도록 원 단위 데이터를 저장한다. 이번 조사에서 판의 OD별 실제 긴급 FTL 체결가격·부대료·수락률은 not found. Asan 및 Spartanburg 역시 현지 계약 원시자료 not found. 프랑스 CNR과 일본 MLIT의 공개 표준/원가 자료는 비용 구조와 합리성 점검을 위한 외부 기준이지 공장별 시장 파라미터가 아니다.

### 4.3 독일 계약상 취소와 대기, 지연 책임

[법규] 독일 HGB §415는 발송인에 의한 운송계약 종료시 운송인이 조건에 따라 약정운임 등에서 절감한 비용을 조정한 금액 또는 약정운임의 1/3을 청구할 수 있는 규정을 둔다. 운송인 위험영역 사유 등에 관한 예외도 있다. https://www.gesetze-im-internet.de/hgb/__415.html

[법규] HGB §412(3)은 계약상 또는 운송인 위험영역 밖 이유로 적정 상하차 시간을 넘겨 대기하면 적정 대기 보수(Standgeld)를 받을 수 있는 근거를 둔다. https://www.gesetze-im-internet.de/hgb/__412.html

[법규] HGB §431(3)의 배송기한 초과 책임한도는 운임의 3배다. 실제 청구 성립, 예외 및 다른 준거법은 별도 검토가 필요하다. 이는 라인 정지 손실이 자동으로 전액 상환되지 않는다는 중요한 경고다. https://www.gesetze-im-internet.de/hgb/__431.html

국제 도로 운송에서는 적용 요건에 따라 CMR 등 다른 법률 체계가 관여할 수 있다. 이 보고서에서 모든 국경간·국내 계약의 법률 적용관계를 확정하지 않는다. https://unece.org/DAM/trans/conventn/cmr_e.pdf

[제안] 운임의 구성 예시는 다음과 같다. 이는 계약별 항목을 모은 모형이지 위 법 조항이 이 선형식을 요구하는 것은 아니다.

$$
P^{\rm invoice}=P_{\rm base}+P_{\rm fuel}+P_{\rm toll}
+P_{\rm waiting}+P_{\rm extra}+P_{\rm cancellation}.
$$

성공 운송과 취소 운송에서 청구항목은 계약대로 다르게 적용한다. 예를 들어 계약이 대기시간 선형 과금인 경우 $P_{\rm waiting}=r_w[h_{\rm wait}-h_0]_+$이고, r_w는 EUR/h, h_0는 계약상 기본 제공 대기시간(h)이다. 취소료는 해당 법령 및 실제 계약의 조건과 귀책에 따라 별도 결정하며 일괄 1/3로 강제 설정하지 않는다. 비용 단위 변환, VAT 처리 및 통합 비용 귀속은 기존 장부 규칙에 맞춘다. 대상 공급자의 대기 무료시간, 시간당 청구액 및 취소 발생률은 not found.

### 4.4 외부 운전자가 준법 제약을 면제받지 않는다

[법규] EU Regulation (EC) 561/2006의 운전·휴식 규정은 해당 도로 운송에 적용된다. 출처: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A02006R0561-20241231 ; https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en

[내부] 프로젝트 요약의 EU 모델은 연속주행 540틱, 일주행 1,080틱, 휴식 90틱, 일휴식 1,320틱을 사용한다(30초/틱). 이는 모델 현재 제약이며 모든 법령 예외/주간 제한을 포괄한다는 증명은 아니다. 내부 파일 00-PROJECT-BRIEF.md, 공개 URL 없음. 본 실험에서는 기존 법적 제약을 동등 적용한다.

[정부 지침] 미국 FMCSA의 화물 운전자 기본 HOS는 10시간 연속 비번 이후 최대 11시간 운전, 14시간 연속 근무창 및 누적 8시간 운전 후 30분 휴식 규정(예외 별도)을 안내한다. https://www.fmcsa.dot.gov/regulations/hours-service/summary-hours-service-regulations

[제안] Spartanburg 판에서 미국 규정으로 교체하려면 그것은 기존 EU식 모델과 별도의 사전 승인 실험이다. 외주 팔에만 더 느슨한 법규를 적용하지 않는다. 일본·한국의 판별 준법 규칙에 관한 별도 법률 적합성 검증은 이번 조사 범위에서 완료하지 못했다(not found). 외부 운송자 최초 투입시 잔여 운전/휴식시간이 알려지지 않으면 공급자별 실제 가용 시작 상태를 조건부 입력하고, 무조건 새 운전자 1명으로 간주하지 않는다.

## 5. 사례와 숫자의 검증: 무엇이 입증되었고 무엇이 아닌가

### 5.1 DB Schenker의 실제 화물 기반 입찰 지원 (시드 논문 재확인)

Ghilas, Veaceslav; Hedtke, Ivo; Weise, Joachim; Van Woensel, Tom (2022), “Spot market versus full charter fleet: Decision support for full truck load tenders”, EURO Journal on Decision Processes 10, 100022. 세 저자의 소속은 Schenker AG Global Data Strategy & Analytics, 공동 저자는 Eindhoven University of Technology이다. 출판사 직접 접근은 403이었으나 대학의 출판 최종 PDF 및 arXiv 서지를 확인했다. https://www.sciencedirect.com/science/article/pii/S2193943822000115 ; https://doi.org/10.1016/j.ejdp.2022.100022 ; https://research.tue.nl/files/209017621/1_s2.0_S2193943822000115_main.pdf ; https://arxiv.org/abs/2110.15388

[계산실험] 선행 X008 보고서가 표 7~9 및 전체 벤치마크를 이미 정리했으므로 대표 사례만 표시한다. 아래 단위는 월간 요청의 운송원가 백만 EUR; 공장 생산손실을 포함하지 않는다. 절감률은 공개 반올림 숫자의 재계산이다.

| 사례 | 전량 전용차 비용 | 전량 스폿 비용 | 혼합 비용 | 혼합에서 전용차 처리 요청 비중 | 혼합의 전량 스폿 대비 절감 |
|---|---:|---:|---:|---:|---:|
| 고객 1 고수요 | 14.22 | 12.43 | 12.18 | 6.9% | 2.01% |
| 고객 2 고수요 | 1.57 | 1.50 | 1.36 | 41.1% | 9.33% |
| 고객 2 평균수요 | 1.71 | 1.50 | 1.38 | 35.4% | 8.00% |

출처: https://research.tue.nl/files/209017621/1_s2.0_S2193943822000115_main.pdf §5.2, 표 9. 평균수요 월은 논문 본문 서술과 반올림 집계의 재계산에 차이가 있음을 선행 보고서에서 이미 지적했다. 원인 not found; 본문을 정정하지 않는다.

운송만의 절감률은 $100(C_{\rm all\ spot}-C_{\rm mix})/C_{\rm all\ spot}$이다. 전량 전용차가 모든 다섯 사례에서 전량 스폿보다 불리하고 최대 약 16% 불리하다는 원문의 설명은 상시 자원 확대의 부정적 사례다. 반대로 고객 1의 혼합 절감이 약 2%에 그치는 결과는 혼합이 큰 이익을 항상 주지 않음을 나타낸다. 논문 §5.2.2는 외주 용량을 이론상 무한으로 설명한다. 실제 긴급 요청시의 거절·응답 지연·동시 배차 실패 및 자재 BOM 기반 정지 절감은 검증하지 않았다. https://doi.org/10.1016/j.ejdp.2022.100022

실무의 차이: DB Schenker의 고객 화물에 대한 운송 입찰 원가 모델과 공장이 이미 자재 부족으로 멈추기 직전의 출동 요청은 의사결정 시간, 정보, 목적함수가 다르다. 논문의 기본 스폿 단가 1.75/1.40/1.15 EUR/km와 전용차 1.06 EUR/km는 해당 연구의 거리구간 가정이다. 선행 보고서에 정리된 값이며 현재 시장 보정값으로 사용하지 않는다. https://research.tue.nl/files/209017621/1_s2.0_S2193943822000115_main.pdf

### 5.2 실제 트럭로드 조달 거래 연구의 부정적 근거

Acocella, Angela & Caplice, Chris(2023), Journal of Business Logistics, “Research on truckload transportation procurement: A review, framework, and future research agenda.” 미국 일반 TL에서 운임 약정과 물량/용량 약정이 분리될 수 있으며 백업 조달에 따른 9–35% 증가 비용을 기존 관측 연구로 인용한다. https://onlinelibrary.wiley.com/doi/10.1111/jbl.12333 ; https://bpb-us-e1.wpmucdn.com/sites.mit.edu/dist/5/2080/files/2023/04/jbl_2023_caplice_acocella_truckload_trans_procurement.pdf (p.4 확인).

| 자료 | 수치·정확한 분모 | 현장 의미 |
|---|---|---|
| Acocella, Caplice & Sheffi(2020), Transportation Research Part E 142,102073, Table 3 | 미국 주 운송사 평균 주간 PAR: 2016-04-15~2017-04-14 공급 여유기 81.9%, 2017-10-01~2018-09-30 부족기 68.5%. 전체 수락화물의 평균 주간 CPL USD 1,155.9 → 1,420.7 | 수락이 낮아지는 국면에 운송 단가도 높아진다. CPL은 주 운송사만이 아니라 백업·스폿까지 수락된 linehaul 가격 포함. https://sheffi.mit.edu/sites/sheffi.mit.edu/files/2021-01/Acocella_Sheffi_Publication%202020.pdf ; https://doi.org/10.1016/j.tre.2020.102073 |
| Scott, Alex; Parker, Chris; Craighead, Christopher W.(2017, 온라인 2016), Transportation Science 51(4),1086–1101 | 미국 대형 화주 거래자료의 평균 스폿 가격이 계약 운임 대비 약 62% 높음 | 기본 계약 운송의 거절이 일어나면 실제 지불비용이 상승할 수 있음. 스폿 성공률이나 유럽 긴급 운임은 아님. https://pubsonline.informs.org/doi/abs/10.1287/trsc.2016.0677 |
| Acocella et al.(2020)의 실증 연구 | 과거 시장국면의 호혜적 가격/거래 행동이 이후 공급 경색기의 수락률을 보존한다는 기대에 제한적인 지지 | 단순히 협력사 계약기간이 길다는 이유로 비상시 수락확률을 1로 두지 않는다. https://www.sciencedirect.com/science/article/pii/S1366554520307249 |

정확한 주 운송사 수락률 정의는 논문 식 (4)의 특정 화주·운송사·노선·주에 대한 accepted loads/offered loads이다. 화주가 낸 최초 긴급 요청 전체에서 기한 내 실제 자재입고한 비율과 다르다. 분모를 바꾸어 68.5%를 콜아웃 성공 확률로 쓰지 않는다. 출처: https://sheffi.mit.edu/sites/sheffi.mit.edu/files/2021-01/Acocella_Sheffi_Publication%202020.pdf

### 5.3 추가로 찾은 벤더/업계 사례와 숫자의 증거 수준

| 발행기관·연도/자료 | 공개 수치 또는 관측 | 한계 및 판정 |
|---|---|---|
| AIAG MMOG/LE 공식 소개, v6 안내 | 도입 사례에서 premium freight 비용 최대 85% 감소, 재고 최대 60% 감소 등을 소개 | [업계 주장] 평가체계 전반 도입의 상한 사례. 차량 호출 도입으로 비용 85% 감소한다는 뜻 아님. 기저값·표본·독립 대조군 not found. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
| Penske Logistics, Move Ahead Staff(2025), Toyota North America Manufacturing Innovation Award | 전용 계약 운송 성과로 수상; Alabama, Indiana, Ontario 공장 지원 | [벤더 사례] 자동차 전용 용차 실사용 근거. 대수, 절감액, 응급 출동시간, 소유 차량 대비 절감률 not found. Mikawa Toyota의 계약으로 외삽 금지. https://www.gopenske.com/penske-logistics-recipient-of-innovation-award-from-toyota-north-america/ |
| Transporeon, Amway freight procurement case study(웹 사례, 연도 not found) | 전체 운송비 8% 감소, 일부 노선 25% 초과 감소, 견적 수집/분석 업무 200시간 초과 절약 | [벤더 주장] 디지털 전략 입찰·분석 개선의 결과. 자동차 응급 트럭 예약 또는 29대 대체효과가 아님. https://www.transporeon.com/en_US/community/case-studies/amway |
| Transporeon, The Road Ahead 보고서(2024년경 공개, p.34), Anheuser-Busch 2021 pilot | 45일 동안 화물을 무작위로 기존/자동 조달에 절반씩 할당했다고 보고; 스폿 운임 10% 이상 감소; 예외 처리 인력 3~5명에서 1명 | [벤더 보고] 조달 프로세스 개선의 상대적으로 유용한 비교 설계. 실제 무작위 배정 원자료, 지연/노쇼, 공장 정지 및 전체 TCO not found. https://engage.transporeon.com/rs/307-ROC-257/images/Transporeon_Report_The-Road-Ahead.pdf?version=0 |
| Ryder, dedicated transportation 공식 안내 | 최대 25% network savings를 광고 | [벤더 주장] 전용 네트워크·라우팅 등 복합 개선, 보장된 효과 아님. 이 수치를 증차 절감률 또는 콜아웃 단가로 사용 금지. https://www.ryder.com/en-us/logistics/transportation-logistics/dedicated-transportation |
| ACS Time Critical(2022년 2월 사례) | Wisconsin→South Carolina, 53ft dry van, 830mile, 60상자. 날씨 때문에 20상자를 항공으로 변경해 생산 지속을 지원했다고 보고 | [벤더 사례] 도로 긴급 운송에 차질이 생겨 일부 항공으로 전환한 부정적 사건. 순수 트럭 팔의 성공 증거로 사용 금지. 절감액, 도로만으로의 도착시간, 실패 분모 not found. https://www.acstimecritical.com/news-blog/keeping-a-production-line-going-with-expedited-automotive-equipment/ |
| QLOGIX, 자동차 JIT 세 공장 사례(게시 연도 not found) | 배차 결정 15분, 전용차 2대, door-to-door 14시간, 정지 0건을 보고 | [벤더 주장/검색 색인] 슬로바키아→독일·프랑스 사례. 15분은 실제 픽업까지의 보장이 아니며 독립 검증·전체 실패 분모 not found. 직접 페이지 열기 실패로 신뢰등급 낮춤. https://www.qlogix.cz/case-studies/automotive/ |

의도적으로 성공 사례뿐 아니라 실패 및 비용 증가 사례를 함께 보존한다. ACS는 도로 수단으로 계획을 끝까지 지킬 수 없었던 사례다. 비행기/온보드 courier를 사용한 위기 회피를 도로 차량만 존재하는 현재 판의 성과로 산입하지 않는다. 운송 모드 전환은 별도 대안 실험이다. DTNA/HARMAN의 사전 승인 및 청구 흐름과 마찬가지로 현장에서는 구매·운영·생산 손실 회피를 분리해 관리해야 한다. [제안]

## 6. 실무 중심 두 단계 make-or-buy 및 recourse 모형

아래 식은 본 보고서의 **제안 모델**이다. DB Schenker 비용최적화, Acocella–Caplice의 전략/실행 구분, SAP/Oracle의 실행 조달 및 CNR 원가 구조를 참조했으나 어떤 표준이 이 식을 정한 것은 아니다. https://doi.org/10.1016/j.ejdp.2022.100022 ; https://doi.org/10.1111/jbl.12333 ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/configuration/spot_bid_tenders_configurations.htm ; https://www.cnr.fr/espace-standard/2

### 6.1 첫 번째 단계: 차량 보유 및 대기 서비스 약정

$k$는 29대 기준 추가 보유 대수, $m_z$는 지역 z에서 예약한 전용/호출 슬롯 수, $F_H$는 비교기간에 귀속한 보유 1대 고정비(비용단위/대/기간), $R_z(m_z)$는 해당 계약 예약료·최소약정 비용, $G_H$는 실제 플랫폼 구독 및 증분 구매 관리비 중 비교기간에 귀속할 금액이다. 기존 비용과 중복하지 않는다. $\omega$는 공통 외생 수요, 공급 및 시장상태 경로, $\pi$는 관측 정보만 쓰는 정책이다.

$$
\min_{k,m,\pi}\ (29+k)F_H+\sum_z R_z(m_z)+G_H+
\mathbb E_\omega[Q(k,m,\pi;\omega)].
$$

$Q$는 기존 보유 변동비, 실제 외주 운임, 정지·마감 지각·재고 등 기존 항목의 합이다. $G_H$는 증분 실제비용만 추가하며 기존 장부의 구매 관리비 누락 여부를 확인하고, 없던 별도 비용 계정을 더하는 분석은 회계 대안으로 명시한다. 원래 증차 장부의 비용 기준과 같게 설정한다. 1단계에는 미래 실현 수요나 시장 공급이 공개되지 않는다.

### 6.2 두 번째 단계: 실행 중 조달·물리 재배치

화물 r, 후보 공급자 i, 요청 시각 t에 대해 $b_{rit}$=요청, $a_{rit}$=유효한 응답 및 적격 견적, $w_{rit}$=낙찰, $c_{rit}$=확정 수락, $s_{rit}$=운송 시작, $u_{rit}$=실제 완료 여부(모두 이진)를 정의한다. 이는 사건 시간에 따라 0→1로 변하는 이력 변수로 취급한다. 요청이 없는 상태에서 뒤 사건을 발생시키지 않는다.

$$
0\le u_{rit}\le s_{rit}\le c_{rit}\le w_{rit}\le a_{rit}\le b_{rit}.
$$

직접 tender는 견적/낙찰 상태를 합칠 수 있지만 확정 및 실물 운송은 남긴다. 거절·취소·타임아웃은 별도 결과 변수와 재요청 이력으로 남기며 이 식의 이력은 이미 발생한 사건을 지우지 않는다. 화물 한 건의 동시 확정은 원칙적으로 하나(부분 분할은 별도 child shipment로 수량 보존)이다.

지역/차종별 외부 실제 가용 용량 $K_z(t,\omega)$, 해당 지역의 점유 예약 및 시장 슬롯 집합 $\mathcal V_z(t)$에 대하여:

$$
\sum_{v\in\mathcal V_z(t)}\mathbf1\{v\ \mathrm{committed\ or\ busy}\}
\le K_z(t,\omega).
$$

상기 K는 이미 확보된 외부 운송 슬롯과 새로 배정 가능한 실제 용량을 함께 나타내는 총 동시 한도다. 공급이 감소하는 경우 이미 확정된 차량이 사라지지 않도록 기존 점유와 신규 공급을 따로 관리하고 별도 취소 사건을 발생시킨다. 예약 m_z는 계약상 상한이지 모든 순간의 적법·물리적 공급을 1로 보장하는 확률 파라미터가 아니다. 중복 broker가 동일 실차를 제안한 경우 같은 차량/slot ID로 중복 제거한다.

지출 항목은 기존 장부에 신규 구매 지출을 정당하게 연결한다.

$$
C_{\rm buy}=\sum_{\text{actual bookings}}\!
 (P^{\rm invoice}+P^{\rm committed\ unpaid})
 +\sum_{\text{unbooked attempts}} f_{\rm attempt}.
$$

$P^{\rm committed\ unpaid}$는 별도 미지급 의무를 뜻하며 동일 송장의 이중계상 방지를 위해 지급/미지급 잔액의 서로소 금액으로 구현한다. $f_{\rm attempt}$는 실제 계약상 요청비가 있을 때만 포함한다. 예약료와 이미 포함된 부대료를 다시 더하지 않는다. 거절된 요청이 무료일 수도 있으나 지연 노출은 존재한다. [제안]

### 6.3 기한 내 유효 입고 확률은 조건부 연쇄로 추정

다음 사건을 한 요청의 동일 화물에 정의한다. Q=기한 내 적격 견적, W=낙찰, A=확정, N=취소/노쇼 없이 픽업, D=필요시각까지 실제 입고 및 필요한 수량 충족. 조건 X에는 지역, 차종, 희망시간, 운임, 알려진 시장상태, 도크 특성, 운전자 상태를 포함한다.

$$
p_{\rm effective}(X)=
P(Q|X)P(W|Q,X)P(A|W,Q,X)
P(N|A,W,Q,X)P(D|N,A,W,Q,X).
$$

이는 연쇄법칙이며 독립 가정이 아니다. 한 요청에 여러 운송사 제안이 있을 때 Q는 해당 요청의 적격 견적 존재, W는 그중 선택 완료로 정의한다. 재입찰이 있으면 실제 정책의 전체 요청 단위로 다시 추정한다. 승리한 견적만 가지고 p를 추정하지 않는다. Oracle의 후속 수락/타임아웃, HARMAN의 입고 추적 요구 및 VDA 주문확인 구분을 기반으로 한 설계다. https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/execution/web_tender/spot_bid_tender.htm ; https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf ; https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06

두 운송사를 조회했을 때 $1-(1-p_1)(1-p_2)$는 같은 시간 기한 안에 각 성공 사건이 독립인 특별한 경우의 적어도 하나 성공 확률이다. 공통 시장 경색, 동일 실차의 중복 공급, 두 번째 요청으로 인한 시간 소비가 있으면 이 값을 그대로 사용할 수 없다. [제안]

### 6.4 언제 급행 입찰을 종료하고 확정할 것인가

현재 $t$, 필요 시각 예측 $\hat t_n$, 남은 시간 $S=\hat t_n-t$ (tick), 남은 실행시간의 분포 $L_{\rm remain}$을 계산한다. [제안] 기한 목표를 $\beta$로 둔 경우 실행 제약의 진단식은 다음과 같다.

$$
P(L_{\rm remain}\le S,\ \mathrm{material\ received}\mid\mathcal F_t)\ge\beta.
$$

$\beta$는 현장 서비스 목표 또는 기존 판정 계약에서 정한 값이며 본 조사에서 보편 숫자는 not found. 필요시각을 넘은 배송도 여전히 정지·지각 비용을 낮출 수 있으므로 이 식은 기한 내 서비스 목표의 진단이며 모든 늦은 호출을 무조건 금지하는 규칙은 아니다.

선착순 적격 견적과 마감까지 최저가 선택을 비교할 때 다음 목적을 사용한다.

$$
\min_\pi\ \mathbb E[P_{\rm invoice}+C_{\rm delay}+C_{\rm retry}\mid\mathcal F_t].
$$

$C_{\rm delay}$는 실제 모델의 정지·마감 지각 등 기존 장부에 나타나는 비용차이지 신규 임의 SLA 벌금이 아니다. $C_{\rm retry}$에는 재요청비가 있을 경우 그 금액만 직접 산입한다. 지연 손실을 이미 기존 $Q$에 넣었으면 목적함수의 분해로만 사용하고 두 번 더하지 않는다. Oracle의 최저 조정비용 선택, SAP의 선착순/마감 선택은 구현 후보를 제공한다. 이들의 내부 비용함수가 TAKT와 같다고 주장하지 않는다. https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/configuration/spot_bid_tenders_configurations.htm ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/d1664fd54c02405a967d6784a2ae5ec7.html

### 6.5 상시 증차 대비 손익분기 및 실무 견적 상한

$C_A$는 29+k대 보유 팔, $C_B$는 29대+유한 호출 팔의 총비용. 두 팔에서 같은 외생 수요와 정책 평가 경계를 적용한다. 공통 기저 고정비를 제외하면

$$
\mathbb E[C_B-C_A]=-k F_H + R + 
\mathbb E[C_{\rm buy}+V_B-V_A+J_B-J_A],
$$

R은 증분 예약료 등 계약 고정비, V는 보유 차량 가동비 및 동일 항목의 다른 운영비, J는 기존 정지·마감 지각·재고비이다. R에 속한 비용은 C_buy에서 제외한다.

따라서 비교 팔에 대하여 필요한 호출비 예산의 경계는

$$
\mathbb E[C_{\rm buy}]<
kF_H-R+\mathbb E[V_A-V_B+J_A-J_B].
$$

우변이 음수라면 양의 호출비를 지불하는 현재 정책은 경제적이지 않다. 다만 호출 정책/가용성에 따라 J와 V가 달라지므로 이것은 고정된 정책·시장조건의 비교식이지 가격의 외생 상수 한도가 아니다.

단일 위기를 분리해서 보기 위한 축약 진단에서, 호출 안 했을 때의 손실 $J_0$, 적기 성공 때 잔여손실 $J_1$, 실패 또는 지연 때 손실 $J_f$, 유효 성공률 p, 성공시 운임 $P_s$, 실패시 기대비 $P_f$, 시도비 f 및 할당 예약료 r을 둔다. 모두 기존 장부의 동일 비용단위로 정의한다.

$$
E_{\rm call}=r+f+p(P_s+J_1)+(1-p)(P_f+J_f).
$$

호출이 무조치보다 유리하려면 $E_{\rm call}<J_0$. p>0에 대해 최대 성공 운임은

$$
P_s^{\max}=
\frac{J_0-r-f-(1-p)(P_f+J_f)}{p}-J_1.
$$

이 식의 실무적 의미는 가격뿐 아니라 실패한 경우에도 이미 소요된 시간 및 운송비를 포함해 견적 수락 한도를 설정한다는 것이다. 다품목 동시 부족이나 도크 경합이 있으면 개별 위기의 손실을 단순 합산하지 않고 전체 판 시뮬레이션으로 계산한다. 이 식은 상시 증차와의 실제 짝 비교를 대체하지 않는다.

## 7. 실무 수치로 보정할 데이터와 공개 테스트 자료

### 7.1 공개 시장정보의 수준별 사용 가능성

| 자료 | 확인 가능한 정보 | 사용/결측 |
|---|---|---|
| CNR 프랑스 원가 참조 및 Excel 다운로드 안내 | 원가 구성, 기준 거리/시간/일수 단가 | 비용 대사; Leipzig 현지 콜아웃 체결가격 not found. https://www.cnr.fr/espace-standard/2 |
| 일본 MLIT 표준 운임 | 2024 고시, 협상 참고 운임 및 관련 산정 안내 | Mikawa 비용 구조 확인; 실제 spot/charter 가격 및 수락 not found. https://www.mlit.go.jp/jidosha/jidosha_tk4_000118.html |
| TIMOCOM Transport Barometer | 유럽의 화물 및 적재 공간 게시 공급/수요 지표; 2025 Q4 독일 국내 화물 오퍼가 전년 동기 대비 6% 증가했다고 보고 | [플랫폼 자체 보고] 게시 화물 수 변화이지 수락률 아님; 동일 차량의 실제 가용수·응급 주문 분모 없음. https://www.timocom.co.uk/company/newsroom/transport-barometer-q4-2025-strong-domestic-markets-827326 |
| Trans.eu freight exchange | 플랫폼은 일평균 약 250,000건의 화물 및 차량 오퍼와 월 400,000건 초과의 messenger 거래를 소개 | [벤더 광고] 서로 다른 기간 및 집계; 이를 나누어 수락률을 만들 수 없음. 지역별 중복 없는 차량 수, 실패 거래 원자료 not found. https://www.trans.eu/en/freightexchange/ |
| Eurostat 도로화물 통계 | 톤, tonne-km, vehicle-km, trip 수; 국내/국제/cabotage 구분 | 시장 규모, 도로 수송량의 외부 타당성 검사; 분기 집계는 분 단위 응급 호출을 나타내지 않음. https://ec.europa.eu/eurostat/web/transport/information-data/road-transport |
| Upply/Ti/IRU 유럽 운임 지수 | 계약·스폿 시장의 분기 동향 | 기존 보고서가 이미 수치 조사; 가격수준 비율이나 실제 긴급 호출 운임으로 변환하지 않음. https://www.iru.org/intelligence/strategic/documents/european-road-freight-rate-development-benchmark-q3-2025 |
| DAT 및 SONAR | 사업자 집계 및 계약/스폿 거래·tender 지표 | 기존 보고서 참조; 지역·시각별 요청/실패/청구/실제 입고의 공개 결합 데이터 not found. https://www.dat.com/company/news-events/news-releases/dat-iq-surpasses-1-trillion-in-freight-transaction-data ; https://www.freightwaves.com/news/sonar-releases-new-tender-data-sonar-truckload-volume-index-stvi-and-sonar-truckload-rejection-index-stri |

공개 지수의 계약과 스폿 수치가 비슷해도 특정 공장 또는 차종의 당일 가격과 수락률이 비슷하다는 뜻은 아니다. 플랫폼 게시량도 공급 또는 수요의 신호일 뿐 물리적 동시 용량 K가 아니다. [제안, 위 자료의 분모 차이에서 유도]

### 7.2 공개 변환 벤치마크와 코드: 검증 가능한 부분

| 자료 | 공개 접근 경로 | 실제 용도와 한계 |
|---|---|---|
| DB Schenker FCT/spot 실험 | https://research.tue.nl/files/209017621/1_s2.0_S2193943822000115_main.pdf §5.1 및 표 4~5 | 기존 보고서의 Gehring–Homberger VRPTW→픽업·배송 쌍 변환 절차 활용; DB Schenker 원시 화물·완성 변환 파일·동일 ALNS 코드 공개 다운로드 not found |
| Gehring–Homberger 원본 | https://www.sintef.no/projectweb/top/vrptw/homberger-benchmark/ | 좌표/시간창의 정적 재현. 논문 변환과 완전 일치하는 파일은 별도 확인 필요 |
| Li–Lim PDPTW | https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ | 픽업-배송 선후, 동일 차량, 시간창 제약 검사 |
| VROOM, 오픈소스 경로 최적화 | https://github.com/VROOM-Project/vroom ; https://github.com/VROOM-Project/vroom/blob/master/docs/API.md | shipments의 pickup/delivery, amount, skills, 서비스시간과 시간창, 차량 capacity, 운전자 break 등을 입력할 수 있음. API 계약을 참조한 물리 배차 경계 시험. 법률 준수를 완전 자동 보증하지 않음 |
| OR-Tools pickup-delivery | https://developers.google.com/optimization/routing/pickup_delivery | 기존 보고서에 있던 대체 검증 도구. 위탁 성공을 노드 삭제로 표현하지 않음 |
| CATS 경매 벤치마크 | https://www.cs.ubc.ca/~kevinlb/CATS/ ; https://github.com/kevinlb1/CATS | 조합입찰 인스턴스 생성, 실제 운송 수락·취소·가격의 보정자료는 아님 |

기존 보고서의 DB Schenker 변환 핵심(원 노드의 절반씩 짝짓기, 거리/시간창 스케일 조정, 운영시간과 거리구간 요율)은 논문 §5.1에 있다. 변환 벤치마크에서 평균 스폿 대비 혼합 개선이 clustered 약 0.5%, random/RC 약 0.2%인 작은 결과도 이미 확인됐다. 출처: https://research.tue.nl/files/209017621/1_s2.0_S2193943822000115_main.pdf . 이 테스트는 운송 배차 계산의 회귀 시험이지 실제 시장 가용성 시험이 아니다.

추가 제안: 상용 TMS와 유사한 JSON event fixtures를 제작하여 VROOM/OR-Tools의 정적 적재·시간창 검사를 물리 모듈에 교차 적용한다. 동적 콜아웃은 해당 엔진이 아니라 조달 모듈에 남긴다. 완전히 공개된 자동차 긴급 조달 데이터셋으로서 전체 요청·실패·차량 가용·실제 입고·청구가 연결된 자료는 not found.

### 7.3 실제 조달 계약서 및 운송 실적 수집 항목

[제안] 수락 확률을 단순 설문으로 받기보다는 계약/견적/운행 로그를 연결한 사건 단위 자료를 요청한다. 공급자와 화주가 동일 주문 ID 및 품목/수량을 공유할 수 있도록 VDA 주문확인과 GS1 사건 모델을 참고하되 TAKT 스키마로 명확히 정의한다.

| 자료 그룹 | 필수 항목 | 요청해야 하는 이유 |
|---|---|---|
| 서비스 계약 | 지역, 차종·차량 총중량·트레일러, 단독/혼적, 최소 약정, 호출 상한, 대기료, 초과요율, 변경/취소, 제공 시간대, 책임 제한, 대체 운송사 | 전용 용량 및 실패 비용의 구분 |
| 요청/승인 | original_shipment_id, authorization, 필요 부품·수량, 수송 준비시각, 요청시각, 희망 픽업/납품, 가격 상한, 비용 귀속 | 사전 정보 및 분모 확정 |
| 모든 RFQ/응답 | carrier_id, RFQ ID, quote ID, 제출 가격·화폐·유효기간, 거절 사유, 무응답, 후보 중복, 낙찰 시각 | 누락 및 선택 편향 방지 |
| 확정/실차 | 확정/취소/노쇼, actual vehicle ID, 배정 지역, 실제 가용시각, 적법 운행잔여시간, 다른 고객에게 이미 약속한 자원 | K의 정의·중복 배정 방지 |
| 실행/입고 | 픽업 및 도크 도착, 상차/하차 시작·끝, 이동거리, 수량, 실제 입고시각, 부분배송·손상·대체조치 | true effective availability 및 정지/지각 연결 |
| 가격/청구 | invoice ID, 기본운임, 유류/통행료, 대기/추가요금, 취소료, 예약료, 지급/미지급, chargeback | full cost 대사 |
| 시장/수요 | 공통 경색 상태, 동일 지역·시간대 동시 요청수/거절수, 비상 사유, 원래 작지 ID | 상관·동시 공급 부족 평가 |

근거: https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06 ; https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/execution/web_tender/spot_bid_tender.htm ; https://www.gs1.org/standards/epcis ; https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf ; https://www.gesetze-im-internet.de/hgb/__412.html ; https://www.gesetze-im-internet.de/hgb/__415.html

현장 KPI 정의(제안, Odette LK03의 실제 유료 KPI 식이라고 주장하지 않는다):

$$
p_Q=\frac{\#\{\mathrm{eligible\ requests\ with\ valid\ quote}\}}{\#\{\mathrm{eligible\ requests}\}},\quad
p_A=\frac{\#\{\mathrm{confirmed\ awards}\}}{\#\{\mathrm{awards}\}}.
$$

$$
p_U=\frac{\#\{\mathrm{original\ shipments\ received\ in\ required\ quantity\ by}\ t_n\}}
{\#\{\mathrm{eligible\ original\ shipments\ requested}\}},\quad
p_{\rm cancel}=\frac{\#\{\mathrm{carrier\ cancellations\ after\ confirmation}\}}{\#\{\mathrm{confirmed\ bookings}\}}.
$$

기간 말 아직 회신 또는 입고가 안 된 건은 censoring/미확정으로 명시하고 성공 분모에서 몰래 제외하지 않는다. 원래 화물 기준 p_U와 각 tender 시도 기준 p_A를 구분한다. 재요청으로 실패한 최초 시도를 삭제하지 않는다. 완료건만으로 지연 분포를 보고하지 말고 타임아웃 및 미완료 수를 함께 제시한다. 공급자별 시장 경색·시간대·차종 및 거리 구간으로 분리하고 미관측 조합은 not found.

## 8. 우리 판의 29대+유한 호출 vs 29+k대 증차: 판정 가능한 현장 시험

### 8.1 고정 장부와 비교기간

[내부] Leipzig H=24,780 tick, $\Delta t=30$초, H/2,880=8.60417일. 현재 정지 비용과 마감 지각 비용을 보존한다. 프로젝트 내부 brief의 잠정 측정으로 정지 비용 약 54%, 지각 비용 약 32%, 29→40대 트럭 시간 평균 가치 2.16 비용단위/(트럭·틱), 증차 순효과의 불확실성 구간은 0을 포함한다. 외부 연구결과가 아니며 이번에 재계산하지 않았다. 출처: 사용자 질문 및 00-PROJECT-BRIEF.md(2026-11-28, 공개 URL 없음); 기존 X008 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X008/webgpt.md

고정 ledger의 명시(사용자 정의로부터):

$$
J_{\rm fixed}=\sum_{t,p} c^{\rm stop}_p I_{pt}
+\sum_{j:T_j\le H} w_j q_j[T_j-d_j]_+
+C_{\rm own}+C_{\rm other}+C_{\rm buy}.
$$

I는 기존 엔진의 자재부족 정지 판정, c_stop 단위는 비용/틱, q_j는 작지 수량, w_j 단위는 비용/(개·틱), d_j 및 T_j는 납기/마감틱이다. C_other는 기존 재고/기타 비용을 중복 없이 포함한다. C_buy는 새로 실제 발생한 외부 구매비를 포함하는 연결항목이다. 신규 회계 기준/임의 위약금/공장 정지 단가 변경을 주시험에 넣지 않는다.

$$
OTIF_H=\frac{\#\{j:d_j\in[0,H],\ T_j\le d_j,\ \mathrm{closed}\}}
{\#\{j:d_j\in[0,H]\}}.
$$

분모는 기존 작지 전체이며 외부 요청의 transport OTIF와 다르다. 종료시각 경계는 기존 구현과 동일하게 고정한다.

### 8.2 팔의 설계

| 팔 | 보유 | 외부 | 현실성 및 시험 역할 |
|---|---:|---|---|
| A0 | 29 | 없음 | 기존 기준판 그대로 |
| Ak | 29+k, k=1..11 | 없음 | 상시 증차 비용-서비스 경계 |
| Bs | 29 | 유한 K, RFQ/spot | 순수 실행 구매 |
| Br | 29 | 예약 m, 호출료/최소약정 | 사전 확보 용량의 경제성 |
| Bd | 29 | 기간 전용차 m | 계약 전용과 실제 보유의 비용 비교; 단순 spot이 아님 |
| Bmix | 29+k | 제한 예약/스폿 | 별도 혼합 대안 |
| Z | 29 | 0대 또는 전량 거절 | 실패 상태에서 수요, 재고, 장부가 사라지지 않는지 검사 |
| O | 29 | 유한 슬롯, 즉시·확정·무실패 | 가용성 한계 진단만; 실제 채택 비교에서 제외 |

k 범위 및 팔 구성은 기존 29→40대 범위를 참고한 연구자 제안이다. 동시 콜아웃 상한 K=0,1,2,4 등의 값은 기능 검증용 가정이고 실측으로 보정될 때까지 시장의 현실적 공급대수로 표기하지 않는다. 예약 옵션의 계약이 불가능한 지역은 현실 가능집합에서 제외한다.

초기 재고·생산설비·작지·수요·공급 충격·트럭 운행규칙·도크 제약·경로 제약·기존 배차 엔진은 공통으로 유지한다. 외부 차량에게 무상 도크 우선권, 무료 초과근무, 순간이동을 부여하지 않는다. 별도 정책 개선이 필요하면 양쪽에 공통 적용하고 다른 실험으로 구분한다. 실차의 타사 업무를 반영한 공급 프로세스를 외생 변수로 둔다. [제안]

### 8.3 비용 동등성은 고정비와 실제 호출 지출의 비교

1. 현행 장부의 각 보유 차량에 대해 기간 고정비 F_H와 운행비 V를 회계적으로 분해한다. 연 단위 구입가를 8.6일 실험에 한꺼번에 청구하지 않고 기존 회계 기간 배분을 사용한다.
2. 예약 계약에는 최소 약정·기간비와 사용비를 각각 반영한다. 8.6일 실험 밖의 계약 의무가 있는 경우 별도 장기 경제성 비교에서 유지한다. 일별 배분만으로 실제 계약을 일회성으로 구매할 수 있다고 가정하지 않는다.
3. Ak 증차와 Bs/Br에 같은 추가 조달/운송 예산을 사전 부여하는 비교와, 실제 총비용–정시율 Pareto 경계를 비교하는 시험을 모두 준비한다. 전자는 예산 제약을 넘는 호출을 승인하지 않고 나머지 화물/수요는 남긴다. 후자는 실제 지출을 모두 포함한다.
4. 지급 단위 변환 규칙이 제공되지 않은 현재는 EUR, JPY, USD, KRW를 비용단위로 임의 환산하지 않는다. 상대 비용 진단용으로 $P/P_{\rm max}$를 써 볼 수 있지만 실제 운임 분포가 아니다.
5. 다른 차량의 배차 변화, 도크 정체, 공급사 생산부족, 재고 holding 변화도 J,V에 남긴다. 단일 위기 해소의 가치를 전체 모델에서 재평가한다.

실무 원가 누락 점검: CNR 3요소 및 Ryder TCO, 고객의 긴급 승인 문서 참조. https://www.cnr.fr/espace-standard/2 ; https://www.ryder.com/en-us/logistics/transportation-logistics/dedicated-transportation/total-cost-of-ownership ; https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf

### 8.4 실험 가정과 현실 데이터의 경계

| 변수 | 진단용 스트레스(실측 아님) | 실제 현실 영역을 설정할 자료 |
|---|---|---|
| 적격 견적 및 확정 | 전량 거절→확정 가능한 영역 전체 | 동일 지역/차종의 모든 RFQ 및 회신 이력 |
| p_effective | 0,0.25,0.5,0.75,1 등 민감도 격자(제안) | 원 요청 전체 기준 기한 내 실제 입고 |
| K | 0,1,2,4 등의 유한 정수 | 겹치는 차량ID 제거, 계약상 가용성 및 동시 점유 로그 |
| 가격 | 견적 상한 대비 상대 비율 | 확정 견적+실제 청구·취소·예약료 |
| 리드타임 | 필요시각 전/동일/후, 과도한 경색 | 실제 회신, 도착, 상하차 시각의 조건부 결합 분포 |
| 가격-공급 상관 | 독립, 공동 경색, 동시 다품목 요청 | 같은 지역·시각의 수요/공급/거절/가격 |
| 운송사 취소 | 취소 없음/확정후 취소/회신 지연 시나리오 | 책임 및 비용 조건과 실제 취소로그 |

시장 관측치 없이 위 격자를 현실 범위로 부르지 않는다. 미국 PAR 및 스폿 프리미엄, 유럽 시장 지수는 스트레스 방향을 뒷받침하지만 직접 값으로 보정하지 않는다. Acocella et al. 2020 및 Scott et al. 2017: https://doi.org/10.1016/j.tre.2020.102073 ; https://doi.org/10.1287/trsc.2016.0677

### 8.5 짝 비교, 통계 및 실패 감사

같은 시드 번호만 갖는 것으로 충분하지 않다. 공통 외생 수요와 공급·시장 충격의 경로를 고정하고 난수 소비가 달라져도 원래 demand ID, 품목, 수량, 납기가 동일한지 해시를 검사한다. 외부 공급은 Bs/Br 등에서 공통으로 관측 가능한 시장 프로세스로 생성한다. 각 정책의 관측정보 외에 미래 충격을 알려주지 않는다. [제안; 기존 보고서의 짝 비교 계획 참조 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X008/webgpt.md]

$$
D_i=C_{B,i}-C_{A_k,i},\quad \bar D=\frac1n\sum_iD_i,\quad
s_D^2=\frac{1}{n-1}\sum_i(D_i-\bar D)^2,\quad
CI=\bar D\pm t_{1-\alpha/2,n-1}\frac{s_D}{\sqrt n}.
$$

기존 판정 계약에 정해진 상대비용 경계 및 OTIF 마진을 따른다. 그 정확한 승인 수치와 새 실행의 표준편차는 not found. 위 식은 짝별 차이 평균에 대한 통상적 t 구간의 정의이며 적절한 독립 반복·분포 조건하에서 사용한다. 비대칭 비용 및 드문 실패는 짝 단위 재표집과 실패 꼬리 통계로 별도 제시한다. 탐색·정책 학습 시드와 확인 시드를 분리하고 다중 비교를 고려한다. 통계 절차의 선행 근거는 기존 보고서의 Clark(1990) Winter Simulation Conference https://informs-sim.org/wsc90papers/1990_0066.pdf 및 Law(2004) WSC https://www.informs-sim.org/wsc04papers/009.pdf .

| 감사 항목 | 적격 조건 |
|---|---|
| 외생 수요 | 모든 팔 작지 ID/수량/납기가 동일 |
| 정지 및 지각 | 기존 정지/마감 지각 산식과 단가 고정 |
| 구매 비용 | 견적/수락/취소/실제 지급 및 잔액 대사 |
| 실제 운송 | 적재·차량 위치·재고·운송중 재고 보존 |
| 도크/법규 | 신규 법적 위반 없음, 외부 차량에도 동일 제약 |
| 숨은 실패 | no-show, rejected, timeout, 미확정, 미입고, 새 blocked 작지 및 지각 미완료를 기록 |
| 종료 경계 | 미지급 외부 약정 및 운송중 화물이 사라지지 않음 |
| 재조달 | 하나의 화물에 여러 업체가 입찰해도 실제 계약/실차를 중복 할당하지 않음 |

현재 장부는 작지가 마감될 때만 지각 비용을 청구한다. 감사 지표로

$$
C_{\rm open,accrued}(H)=\sum_{\rm open\ at\ H} w_j q_j[H-d_j]_+
$$

를 별도 표시한다. 이를 기존 ledger에 합친 말기 보정은 명시적 대안 시험으로만 수행한다. 새 외주 실패로 작지가 끝나지 않아 장부의 지각 비용이 내려갔다면 주판정을 통과했다고 결론내리지 않는다. 출처: 사용자 정의 및 내부 brief; 위 식은 감사용 도출식.

### 8.6 반증 가능 조건 및 결과표

현실 영역 $\mathcal R$을 실제 지역별 계약·견적·실패 포함 이행 데이터로 지지되는 가격/수락/리드타임/유한 용량의 집합으로 사전 정의한다. 현재는 $\mathcal R$의 정확한 범위 not found.

- 채택 후보: 확인 시드에서 현실 영역의 호출정책이 적격 보유 증차 팔보다 실제 고정 장부 비용을 낮추고 기존 정시율 마진, 신규 법위반·blocked 작지 금지 및 숨은 미완료 감사를 동시에 통과한다.
- 해당 영역 내 반증: 충분히 검증된 모든 적격 호출정책이 기존 판정 경계를 넘기지 못하며, 요구 수락/실제 입고율이 현실 가능 범위를 벗어나거나 지불가능 운임이 관측 가능한 운임보다 낮은 것이 확인된다. 무유의 결과만으로 반증 선언하지 않는다.
- 보류: 실제 자료가 없거나 실험의 불확실성이 결론 경계를 가로지른다. 이상적인 즉시 호출 팔의 승리를 실제 호출 팔의 승리로 대체하지 않는다.
- 무효: 외부 운송 신청 순간 물자 생성/작지 마감, 미지급료 소멸, 불법 운송, 수요 제거, 무한 외주, 타임아웃 무시, 미래 정보 사용.

| 비교 | 짝 수 | 총비용 차이와 구간 | OTIF 차이 | 신규 실패 및 법규 | 판정 |
|---|---|---|---|---|---|
| 29대 vs 29+k | 이번 신규실행 not found | not found | not found | not found | 미실행 |
| 29+k vs 29+유한 spot | not found | not found | not found | not found | 미실행 |
| 29+k vs 29+예약 호출 | not found | not found | not found | not found | 미실행 |
| 29+k vs 29+전용 계약 | not found | not found | not found | not found | 미실행 |
| 공통 시장 경색 | not found | not found | not found | not found | 미실행 |

이 보고서는 코드 변경이나 시뮬레이션 실행 결과가 아니며 사례별 성능 개선량을 추정해 채우지 않는다.

## 9. 현장과 학술 방법의 간극: 무엇을 먼저 개발할 것인가

| 학술/정적 계산에서 간소화하기 쉬운 요소 | 실무 자료에서 확인한 구조 | 우선 구현 |
|---|---|---|
| 운송사에 화물 할당=외주 완료 | SAP/Oracle에서 견적·낙찰·확정 별개 | 조달 상태 기계 및 거절/재입찰 |
| 단일 알려진 외주 운임 | 협상 가능한 가격/날짜, 대기료·취소료 | 견적 정보 시간 및 invoice 대사 |
| 외주 공급 무한 | 주문 및 자원 미확보, 지역/장비 제약 | 유한 slot, 중복 공급 제거 |
| 비용은 거리×단가 | CNR 거리/서비스시간/운용일, 전용 계약의 고정·사용료 | 동일 비용 경계 |
| 긴급 운송 자유 선택 | 고객 사전 승인 및 비용 귀속 | 승인 이벤트/예산 |
| 운송 성공이면 생산 성공 | 실제 필요한 수량이 입고되어 BOM 조건을 채워야 함 | 물리 재고 및 공장 정지 연결 |
| 사례의 성공율을 복사 | 벤더 성공담에 전체 실패 분모가 없음 | 전체 요청 로그, 독립 확인 |

근거: https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/execution/web_tender/spot_bid_tender.htm ; https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/d245838d236a40e6a8d52b60f365dab7.html ; https://www.cnr.fr/espace-standard/2 ; https://www.gesetze-im-internet.de/hgb/__412.html ; https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf ; https://research.tue.nl/files/209017621/1_s2.0_S2193943822000115_main.pdf ; 사용자 기존 BOM/장부 정의. 표의 구현 순서는 제안이다.

권고 구현 순서: (1) 기존 29대/증차의 고정·가동비와 위기별 필요 부품·가능 시간창 계측; (2) 승인/RFQ/확정/운송/실패 상태 계약; (3) 실차·운전자·도크·재고 보존 테스트; (4) K=0·전량 거절·가격 만료·동시 마지막 슬롯의 경쟁·확정 후 취소·부분 입고·종료 미지급 회귀; (5) 현지 운송사/4PL 계약 및 실패 포함 실적을 수집하여 현실 영역을 보정; (6) 짝 시험 및 판정 계약 적용. 이 순서는 비상대응 수단의 검증을 요구하는 IATF FAQ 29와 실제 TMS 실패 처리를 참고한 설계다. https://iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf ; https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/execution/web_tender/spot_bid_tender.htm

## 10. 조사 한계와 확인 수준

- 선행 X008 GitHub 파일을 확인했으며, 시드 논문의 출판사 URL은 접근 제한(403)으로 대학 공개 원문을 사용했다. DB Schenker 표 9 및 Acocella 등의 PDF 본문을 읽었으며 DB Schenker의 표 페이지 이미지 요청은 캐시 실패했다. Acocella & Caplice 리뷰 p.4, IATF FAQ p.27의 페이지 이미지는 확인했다. HARMAN/DTNA PDF의 텍스트 및 관련 절을 확인했지만 페이지 이미지 요청은 캐시 실패했다. PDF 자료의 일부 벤더 보고서는 검색 색인 발췌를 사용했다. 표/숫자가 색인에만 보이는 경우 독립 검증으로 승격하지 않았다.
- SAP 일부 공식 페이지는 직접 열면 텍스트가 비어 있어 검색 결과의 해당 공식 문서 본문을 사용했다. Oracle 공식 문서는 직접 열어 확인했다. TIMOCOM/Trans.eu 일부 페이지, ACS, QLOGIX 및 HGB §415는 직접 열기 실패 또는 타임아웃이 있어 공식 사이트의 검색 색인에서 확인한 범위만 사용했다. 이들 사례의 전체 원문 및 독립 실적 검증은 not found.
- MMOG/LE v6 전체 평가항목, Odette LK03 전체 KPI 세부 정의 및 VDA 4933 ZIP 내부 메시지 구성의 완전 검증은 not found. 표준 준수 인증을 주장하지 않는다.
- DB Schenker의 정확한 ALNS 코드·변환 결과 파일, 자동차 공장 현지 호출 계약의 수락·취소·가격·시간의 공개 결합 자료, 실제 동시 가용성, 대상 판별 실제 운임의 환산법, 현행 판정 계약 수치 및 신규 짝 비교 결과는 not found.
- 본문 모델의 승인 이벤트, 비용 구분, 슬롯, 조건부 확률, 가격 상한, 실험 팔·격자 등은 실무 증거를 바탕으로 한 연구자 제안이다. 현장 실측값이나 사용자 승인 사항으로 취급하지 않는다. 국제·국내 도로법과 운전자 규칙은 본 비교에서 기존 법적 제약을 유지하며 지역별 변경은 별도로 검증해야 한다.
- 공급자 사례의 개선 수치는 홍보성 자체 보고가 섞여 있으며 서로 다른 비용 경계/기간/분모를 가진다. 이들을 합산하거나 평균하여 TAKT의 성능 기대치로 사용하지 않는다. 결론은 '실제 조달 옵션이 존재하므로 검증할 가치가 있다'까지다.

## 11. 이 관점이 우리 사례에서 바꾸는 것 → 출처

| 변경 권고 | 지지 근거(전체 URL) |
|---|---|
| 29대+호출은 사전 승인된 유한 외부 조달 모듈로 구현하고 낙찰과 배차 확정을 분리 | https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06 ; https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/execution/web_tender/spot_bid_tender.htm |
| 회신·거절·취소·타임아웃·실차 이동·입고·청구 상태를 빠짐없이 남기기 | https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/configuration/spot_bid_tenders_configurations.htm ; https://www.gs1.org/standards/epcis ; https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf |
| 보유 고정비와 호출료의 전체 비용을 대사하고, 대기·취소비·비용 책임을 누락하지 않기 | https://www.cnr.fr/espace-standard/2 ; https://www.gesetze-im-internet.de/hgb/__412.html ; https://www.gesetze-im-internet.de/hgb/__415.html ; https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD06000039.2025-01.EN.pdf |
| 예약 전용권과 일반 노선 계약, 단건 스폿을 별도 팔로 평가 | https://doi.org/10.1111/jbl.12333 ; https://www.ryder.com/en-us/logistics/transportation-logistics/dedicated-transportation ; https://www.gopenske.com/penske-logistics-recipient-of-innovation-award-from-toyota-north-america/ |
| 가격·수락·동시 가용·실제 기한 내 입고를 현지 실측으로 보정; 공급경색 반례 포함 | https://doi.org/10.1016/j.tre.2020.102073 ; https://doi.org/10.1287/trsc.2016.0677 ; https://www.timocom.co.uk/company/newsroom/transport-barometer-q4-2025-strong-domestic-markets-827326 |
| 공개 정적 벤치마크/코드로 물리 검증하고 시장 및 생산 손실은 별도 계측 | https://research.tue.nl/files/209017621/1_s2.0_S2193943822000115_main.pdf ; https://github.com/VROOM-Project/vroom/blob/master/docs/API.md ; https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ |
| 기존 장부·외생 수요·법규를 유지하는 짝 시험에서 현실 영역의 개선점이 없으면 기각; 데이터 없으면 보류 | https://iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf ; https://doi.org/10.1016/j.ejdp.2022.100022 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X008/webgpt.md ; 사용자 기존 판정 계약 |
