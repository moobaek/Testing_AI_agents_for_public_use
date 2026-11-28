---
id: Q117-webgpt-practice
question_id: Q117
domain: logistics
source: webgpt-practice
title: 자동차 조달 물류 — 순회 집하 · 직송 · 환적이 각각 이기는 조건
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q117 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 자동차 인바운드 운송 방식 선택: 현장 계약, 운송 표준, TMS 및 실제 운영 사례

- 조사일: 2026-11-29
- 범위: 공급사 → 부품 공장 → 조립 공장의 도로 운송. 공장 내부 견인차 순회, 완성차 출하, 서비스 부품 배송은 직접 증거에서 제외하거나 명시적으로 구분한다.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q117/webgpt.md (master, blob da9214e4f5e74b0c1c82f26a42a3e948038cd938). GitHub 플러그인으로 열람했다. 이미 다룬 Bosch 최적화 논문, ADM 150 km/8 h, Klug 주기 편차, Renault ILN, DTU/PyVRP 등은 재정리하지 않고 신규 산업 지침과 운영 자료에 집중한다.
- 방법: 일반 웹 검색, 발행기관·업체 웹페이지 및 공개 PDF 확인. Deep Research 미사용. 실물 계약서와 원시 운행자료는 확보하지 못했다.
- 판정: **[표준/지침]** 발행기관 문서의 요구·권고, **[계약 사례]** 개별 업체 매뉴얼, **[업체 보고]** 사업자 자체 공개 운영 성과(독립 검증 아님), **[산업 통계]** 업계 조사, **[벤더 구현]** 제품 문서, **[도출/제안]** 본 보고서의 계산 또는 TAKT 시험 설계. not found는 이번 조사에서 확인하지 못했다는 뜻이며 존재하지 않는다는 단정이 아니다.

## 0. 현장 관점의 결론

현장은 매 순간 모든 화물을 자유롭게 합치는 문제가 아니라, **합의된 공급관계·출고 마감·집하 주기·차량과 용기 규격·도크 예약을 먼저 지키고, 예외에 대처하는 문제**로 운송을 운영한다. Toyota의 생산부품 물류 연혁, Bosch 운송 주문 교육자료, Oracle TMS의 운송 제약 설정에서 각각 계획 주기·정보 마감·실행 가능한 대안의 역할을 확인할 수 있다.
출처: https://www.toyota-global.com/company/history_of_toyota/75years/data/automotive_business/production/logistics/production_parts/index.html ; https://assets.bosch.com/media/en/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/global_transport_management_center/training-supplier-road.pdf ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/power_data/planning/logic_configuration_multistop.htm

| 운송 방식 | 현장 적용의 우선 조건 (본 조사 종합, 검증 전 가설) | 우위를 잃는 조건 | 근거 |
|---|---|---|---|
| 직송 D | 약정 빈도로 충분한 단일 관계 물량을 만들거나, 연결편을 기다리면 부족해지는 중요 화물 | 저물량의 개별 발송이 반복되어 자원·공차·도크비가 증가 | https://publikationen.bibliothek.kit.edu/1000057833/4136700 ; https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/bulk_plan_manager/bulk_plan_algorithm/cost_based_routing.htm |
| 정기 밀크런 M | 공급처가 가까우며, 시간창·물량·용기와 주기가 호환되고 반복 운행을 예약 가능 | 출고 준비 실패가 다른 방문에 전파되고 대기·추가 방문비가 절감보다 큼 | https://dc-mkt-prod.cloud.bosch.tech/us/media/media/purchasing_and_logistics_1/lhl_3-0_english_en.pdf ; https://www.smp-automotive.com/application/files/2916/6150/2186/Appendix_B_--_Logistic_Standard_07.2022.pdf |
| 크로스도킹 X | 여러 집하편을 공통 목적지/장거리 간선으로 합칠 수 있고 환적시설·연결편을 확보 | 환적·검색·분류·연결 실패·도크 혼잡 및 추가 재고의 비용이 증가 | https://carter.logisteed.com/case-study/cross-dock-expansion-japanese-oem-customer ; https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/itinerary_manager/itinerary_parameters.htm |
| 혼합 및 예외 구제 | 계약된 정기 방식에 더해 부족 위험에 대응할 승인된 특송 또는 대체 경로가 있음 | 예약 변경과 추가비가 통제되지 않거나, 구제용 자원을 무제한으로 가정 | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf ; https://www.odette.org/mmoghelp/en/9_mmog_glossary_v41_en.html |

**수치의 성격부터 구분해야 한다.** 현장 공개 자료에는 FTL 분류 기준(11 loading metres 초과, VDA 5010의 간접 확인), 업체 예약 허용 편차(±15분), 하역 개시 기준(10분 또는 30분), 하루 운송 주문 마감시각, 산업 원가, 실제 물동량과 절감 사례가 있다. 이 중 어느 것도 공장 정지 비용을 포함한 D/M/X의 보편 손익분기값은 아니다.
출처: https://publikationen.bibliothek.kit.edu/1000057833/4136700 ; https://www.smp-automotive.com/application/files/2916/6150/2186/Appendix_B_--_Logistic_Standard_07.2022.pdf ; https://assets.bosch.com/media/en/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/global_transport_management_center/training-supplier-road.pdf

## 1. (a) 실제 의사결정 단위: 계약 관계, 운송 주문, 도크, 예외

### 1.1 현장 분류와 권한

독일 자동차 산업의 VDA 5010(Standardbelieferungsformen in der Logistik der Automobilindustrie)은 Meyer(2015 학위논문, 2017 KIT Scientific Publishing 출판본)의 2.1.1절에서 P2P 직송, 권역 포워딩, 정기 밀크런의 구분으로 소개된다. 권역 포워딩에서는 운송사업자가 권역 내 물량을 집약할 수 있으므로 OEM 입장에서는 반드시 하나의 물리 경로를 지정한 것이 아니다. 밀크런은 정기적 픽업 구조이며 크로스도킹은 차량·화물의 환적 구조이다. VDA 5010 원문 공개 전문과 최신 유효 상태는 not found; 11 m 분류는 아래 3절에서 간접 근거로만 사용한다. 서지 확인: https://www.technormen.de/norm/vda-5010-1.1.1900.html ; Meyer 출판본: https://publikationen.bibliothek.kit.edu/1000057833/4136700

Toyota Motor Corporation의 공식 75년사 생산부품 물류 항목에는 1977년 일본의 복수 정차/중계 운송, 1985년 북미·유럽의 고정 일정 직접 밀크런, 1998년 북미 공동 물류, 2000년 북미 4개 중계거점 기반 cross-docking이 기록되어 있다. 이는 동일 기업도 지역 네트워크의 구조와 시점에 따라 조합을 달리했다는 운영 사례이지 개별 방식의 비용 실험은 아니다. https://www.toyota-global.com/company/history_of_toyota/75years/data/automotive_business/production/logistics/production_parts/index.html

Bosch의 2007 Supplier Logistics Manual v3.0, §3은 반복 소비·높은 납품 빈도에 일정 픽업창의 밀크런을 연결하고, pull/Kanban과 함께 운영하는 방향을 제시한다. 지역 및 해외 공급의 cross-dock과 현지 공급의 ship-to-line도 구분한다. 역사적 업체 지침이며 현재 모든 Bosch 공장의 계약으로 가정하지 않는다. https://dc-mkt-prod.cloud.bosch.tech/us/media/media/purchasing_and_logistics_1/lhl_3-0_english_en.pdf

[제안] TAKT 데이터의 운송 방식 태그를 두 축으로 분리한다. 집하 유형은 single-pickup / scheduled-multi-pickup / ad-hoc-multi-pickup, 환적은 none / cross-dock / storage hub이다. 관리 주체도 OEM 계획, 3PL 위임, 공급사 책임으로 따로 기록한다. 허브에 차량이 복귀하는 것과 화물이 다른 차량으로 넘어가는 것은 별개다. 공급사가 납품하는 계약에서 운송비는 부품 가격에 내재할 수 있으므로 운송 책임과 비용 부담 주체를 명시하고, 운송 최적화 전후에 총비용의 경계를 바꾸지 않는다. 이 구분의 근거는 위 Toyota/VDA/Bosch 자료와 Odette의 납품 측정점 규정이다. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

### 1.2 계획과 실행을 분리하는 정보 계약

| 층위 | 실제 확인 가능한 정보 | TAKT에서 필요한 추가 레코드 |
|---|---|---|
| 계약/노선 설정 | 승인 공급관계, 시간창, 운송조건, 빈도, 장비/요금 약정 | relation_id, mode_allowed, route_version, calendar, cost_owner |
| 운송 주문 확정 | 발행 시점의 call-off, 픽업/납품일, 출고 수량, 예약과 운송자 승인 | release_version, published_tick, committed_tick, order_id, planned_qty |
| 실행 | 운송사 위치, 지연 통보, 물량 변경, ASN, 하역 및 인수 상태 | status_event, observed_tick, event_tick, actual_qty, ETA_version |
| 예외 승인 | 지연·출고 실패·용량 초과, 대체 운송 요청과 승인 | reason_code, approval_tick, paid_premium, rescue_capacity |
| 사후 감사 | 실제 납품 및 비용, 생산 차질 | 원래 계획과 변경본, 인수 증거, 책임 및 회계 귀속 |

표는 제안이며 정보 흐름의 산업 근거: VDA, 2023-06, VDA 4933 parts 1/3 v3.1(운송 주문 및 확인): https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06 ; VDA 4987 v3.1(출하 통지): https://www.vda.de/en/news/publications/publication/vda-4987---despatch-advice-with-edi-v3.1-2023-06--replaces-vda-4913- ; Bosch 2019 TMC 교육자료: https://assets.bosch.com/media/en/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/global_transport_management_center/training-supplier-road.pdf

Bosch TMC 교육자료(2019-11-01, Routing instruction)는 별도 지시가 없을 때 픽업 전 영업일 11:00 CET까지 TMS 통보, 16:00 CET까지 운송사 배정을 설명한다. 픽업·배송 시간창은 현지 시각이고 운송 전후 예외와 통보 후 중량/부피 변경을 즉시 알리도록 한다. 이는 확정 시점 이후의 수요를 미리 알 수 없다는 모델링 근거다. https://assets.bosch.com/media/en/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/global_transport_management_center/training-supplier-road.pdf

[제안] 현재 tick t의 의사결정에는 published_tick ≤ t 및 observed_tick ≤ t인 정보만 허용한다. 계획을 덮어쓰지 않고 버전을 축적한다. ASN(출하 사전 통지)은 실제 공장 재고가 아니다. 하역·검수 완료 후 사용 가능한 물량만 공장 재고에 넣는다. 실제 공급처 지연과 그 통보 시각을 분리하여 현실적인 정보 지연을 시험한다. 이 구조는 VDA 4933/4987과 Bosch TMC 정보 프로세스에서 도출한 것이며, 특정 EDI 전문 전체를 복제한다는 뜻이 아니다.

## 2. (b) 현장 표준·지침과 원가/성과 계산법

### 2.1 규범의 종류와 효력

| 발행기관, 연도/문서 | 확인된 적용 범위 | 적용하면 안 되는 해석 | 원문 URL |
|---|---|---|---|
| VDA, 2023, 4933 part 1/3 v3.1 | 운송 주문과 운송사 확인의 표준 절차 | 모드 선택 알고리즘을 의무화하지 않음 | https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06 |
| VDA, 2023, 4987 v3.1 | 전자 출하 정보(DESADV) | ASN만으로 최종 입고 또는 생산 가용성을 보장하지 않음 | https://www.vda.de/en/news/publications/publication/vda-4987---despatch-advice-with-edi-v3.1-2023-06--replaces-vda-4913- |
| VDA, 2022, 4999 v1.1 | 종이 없는 운송 프로세스, 전자 통지 및 MMOG/LE 연계 | 물리 운송의 신뢰성을 메시지 신뢰성과 동일시하지 않음 | https://www.vda.de/dam/jcr%3A8f0be157-08d9-4250-b667-904feb6b0738/VDA-4999-T1-Papierlose-Transportprozesse-V1p1-2022-05.pdf |
| AIAG/Odette, 2023, MMOG/LE v6 | 공급망 역량 자기평가·개선, 리스크와 공급 연속성 | 특정 모드의 정량 최적성을 인증하는 규격 아님 | https://www.odette.org/mmognp/mmog_introduction_v6.pdf ; https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
| AIAG/Odette, 2020-05, LK03 v2.01 | 납품 정확도, ASN·물류 과정 편차 등 KPI | 생산 작지 정시율과 같은 지표가 아님 | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| IATF, IATF 16949:2016 FAQ 29, 2022-05 개정, §6.1.2.3 | 공급 연속성 위험 분석·대응계획·정기 검증 및 고객 요구 | 긴급 직송을 무조건 사용하도록 하거나 보편 안전재고를 지정하지 않음 | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf |
| VDI, 2022-07, 5586 Blatt 2 | 사내 견인차 기반 milk-run 시스템의 계획·규모 산정 | 공장 간 트럭의 거리·정차 횟수 기준에 직접 전용 금지 | https://www.vdi.de/en/home/vdi-standards/details/vdi-5586-blatt-2-in-plant-milk-run-systems-planning-and-dimensioning |

ISO/IEC, SEMI, ASTM, SAE 등의 문서에서 자동차 공장 간 도로 운송 D/M/X를 총비용과 라인 정지 위험으로 나누는 보편 수치 기준: not found. 범용 품질·안전·추적 규격을 근거 없이 운송 방식 최적화 표준으로 등재하지 않는다. IATF FAQ가 요구하는 것은 공급 연속성을 위한 대응책의 존재와 시험이지 특정 알고리즘의 도입이 아니다. 법정 운전시간 제약은 기존 Q117의 EU 법규 검토를 유지하되 일본·한국·미국 판에 EU 규칙을 법적 사실로 전용하지 않는다. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231

### 2.2 납품 정확도(Delivery Accuracy)와 생산 정시율을 분리

**[표준/지침]** Odette/AIAG LK03 v2.01 §2.1 및 Appendix A(pp.10–12, 20–21)의 핵심은 품목별 약정 기간의 수량과 시간 및 전 기간 이월 편차를 함께 확인하는 것이다. Incoterms/계약에 따라 FCA/EXW는 공급사 발송 측, DDP/DAP는 고객 도착 측을 기준으로 삼는 예를 제시한다. 확정 주문의 수량·시각을 대상으로 하고, Kanban·VMI·동기 납품은 정의 조정이 필요하다. 출처: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

LK03 Appendix A의 산식을 기호로 옮기면:

$$
DA=100\frac{\sum_{i,k\in E} a_{ik}}{|E|}\quad [\%].
$$

- i: 특정 공급사–수신처의 품목 번호; k: 계약상 측정 기간(일·교대·시간 등); E: 평가 대상 (i,k)의 집합.
- a_{ik}=1은 해당 기간의 실제 수량이 유효 계획과 합치하고 약정 시간이 맞으며 기간 시작 시 미충족/과잉 이월이 없는 경우, 아니면 0.
- 합의한 수량·시간 허용 범위나 분쟁 조정이 있으면 계약 규칙을 적용한다. 주문도 실제 납품도 없는 기간은 분모에서 제외한다. E가 비면 NA.
- 동일 수량을 늦게 몰아서 납품해 잔량을 해소해도 원래 기간의 실패가 지워지지 않는다. ASN 수량과 실입고 차이는 정정 가능하므로 두 값을 보존한다.

**[도출/제안]** TAKT의 작지 정시율은 기존대로 유지한다.

$$
OTIF_H=100\frac{\#\{j:0\le d_j<H,\ c_j\le d_j\}}{\#\{j:0\le d_j<H\}}.
$$

여기서 d_j와 c_j는 작지의 납기 및 전량 완료 tick, H는 판 종료 경계, 미완료 c_j=∞. 엔진의 포함 규칙과 일치시키고 공통 외생 작지 코호트를 사용한다. 기존 내부 지표이므로 LK03 인증 지표라고 부르지 않는다. 내부 브리프 공개 URL: not found.

예를 들어 운송이 정시라도 다른 BOM 부품 부족으로 작지가 늦을 수 있고, 조립 전 완충재고가 충분하면 납품 실패에도 작지가 정시 완료될 수 있다. 두 지표를 함께 보아야 원인을 구별한다(모형 논리). LK03의 생산 차질은 선택적 추가 편차 항목이므로 납품 KPI와 생산 정지의 결합을 강제하지 않는다. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

### 2.3 프랑스 CNR의 실제 운송 원가 산식: 거리 + 서비스시간 + 차량 점유일

Comité National Routier(CNR), Enquête longue distance 2025, 2026-06 발행, Annex 2는 운송 작업을 km·운전자 서비스시간·차량 배정일수의 삼항식으로 계산한다. 통행료를 별도 실제 지출로 더하는 표현은 다음과 같다.

$$
C_{\rm trip}=CK\,D+CC\,h+CJ\,n+P_{\rm toll}.
$$

| 기호 | 단위/정의 |
|---|---|
| CK | €/km, 통행료를 제외한 거리 원가 |
| D | km, 적재 운행·접근 공차·복귀 공차 포함 전체 이동 |
| CC | €/h, 운전자 서비스 시간 원가 |
| h | h, 운전과 작업 등 서비스시간 |
| CJ | €/day, 차량 보유/배정 및 구조비 일 단가 |
| n | day, 해당 업무에 배정된 차량 일수 |
| P_toll | €, 실제 통행료; CK에 통행료가 포함되면 다시 더하지 않음 |

2025년 12월 경제조건의 프랑스 장거리 차량 예시는 CK=0.474 €/km(통행료 제외), CC=28.23 €/h, CJ=216.07 €/day이다. 같은 300 km 운송 및 20 t 화물에서 예시 1a(총 350 km, 7.7 h, 0.77일 배정)는 561.64 €, 예시 1b(총 360 km, 10.2 h, 1일 배정)는 686.66 €로 산정되었다. 두 예시 통행료는 12 €, 상하차 합계는 3시간이다. 28.08 €/t와 34.33 €/t의 차이는 거리뿐 아니라 운전시간·공차·배정시간의 효과이다. 이는 CNR이 제공하는 계산 사례이지 동일 실물 운행의 전후 실험이 아니다. 출처: CNR(2026), Enquête longue distance 2025, p.39, https://www.cnr.fr/download/file/publications/CNR%20-%20Enqu%C3%AAte%20longue%20distance%20-%202025.pdf

[도출] 원가 차이는 해당 두 예시에서 125.02 €, 약 22.26%다. 추가 1시간 서비스시간의 직접 비용은 28.23 €이고 30초당 28.23/120=0.23525 €이나 차량 배정일수와 통행료 등 다른 원가의 변화는 별도다. 이 값들은 프랑스의 영업용 장거리 조합차량에 관한 수치로 독일 소형 단거리 밀크런 또는 TAKT의 CU를 유로로 환산하는 단가가 아니다. 실험용 단가를 신설하지 말고 기존 장부 구성 항목을 대조한다.

미국 ATRI 2026 Analysis of the Operational Costs of Trucking(2026-07-15 공식 발표)은 2025년 평균 $2.336/mile, 연료 제외 $1.854/mile을 보고했다. 2025년 발표의 2024년 값은 $2.260/mile, 연료 제외 $1.779/mile이다. 이는 일반 미국 영업용 트럭 원가이지 자동차 부품 운송 계약가·라인 정지비가 아니다. 출처: https://truckingresearch.org/2026/07/new-atri-report-details-accelerating-costs-and-low-profitability-despite-cuts/ ; https://truckingresearch.org/2025/07/new-atri-report-shows-trucking-profitability-severly-squeezed-by-high-costs-low-rates/?trk=article-ssr-frontend-pulse_little-text-block

### 2.4 계약 원가와 물리 원가의 차이: 공동 운송과 특송

Carter LOGISTEED의 Tier One Supplier Shared Milkrun Success(2014년 개시 사례)는 타 고객 화물을 함께 수송하고, 고객 부담액을 전체 화물 중 해당 고객 중량 비율로 나누는 split-bill 방식을 설명한다. 이를 단순화하면

$$
C_k^{\rm bill}=C_{\rm route}^{\rm bill}\frac{W_k}{\sum_m W_m}.
$$

k는 화주, W는 운송물 중량[kg], C는 요금[통화]. 분모는 양수인 공동 적재 중량이다. 이는 해당 회사의 보고된 청구 방식의 수식화이며 전 업계 공통 규칙이 아니다. 부피가 먼저 포화되는 경우, 별도 부가 요금 및 고객별 직접 비용 배부식은 not found. https://carter.logisteed.com/case-study/tier-one-supplier-shared-milkrun-success

[제안] TAKT에서 외부 화주가 없는 자체 차량 네트워크라면 청구 배부율을 물리 원가 절감으로 보지 않는다. 동일 차량 운행의 총 연료·임금·감가상각은 한 번만 기록한다. 타 고객의 물량과 계약 보조가 실제 입력으로 주어지지 않으면 무료 backhaul/합배송을 생성하지 않는다.

Odette MMOG/LE 용어집은 premium freight를 계약 운송에 추가되는 비용으로 정의한다. 방식뿐 아니라 수량·계획 외 발송·지연 등으로 발생할 수 있다. https://www.odette.org/mmoghelp/en/9_mmog_glossary_v41_en.html

[제안] 구제 특송의 결정은 승인·가용성 필터 후, 원래 계획 유지 N과 긴급 계획 E의 비교로 한다.

$$
\Delta_{\rm rescue}=E[C^*(N)-C^*(E)\mid {\cal I}_t].
$$

C*는 동일 경계에서 운송·정지·지각·재고·환적을 포함한 비용[CU], I_t는 결정 당시 관측 정보. Δ_rescue>0이면 경제적으로 구제 후보가 유리하며 법규·도크·차량 가용성 및 서비스 제약을 동시에 만족해야 한다. 이미 존재하는 내부 차량비에 특송 청구액을 중복 더하지 않는다. 외부 특송을 실제 구매하는 경우는 별도 비용과 외부 자원 한도를 명시한다. 생산 연속성 시험은 IATF FAQ 29 근거: https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf

### 2.5 운영 계약을 포함한 손익분기점

[도출] 같은 배송요청 집합과 평가창에서 직접비 절감액을 S_{D,a}=C_tr,D−C_tr,a, 추가 비운송 비용을 K_{D,a}=ΔC_hand+ΔC_hold+ΔC_stop+ΔC_late+ΔC_other라 두면, a∈{M,X,MX}의 총비용이 D보다 낮아지는 조건은

$$
S_{D,a}>K_{D,a}.
$$

모든 값은 CU, Δ는 a−D이고 비용이 줄면 음수이다. 단, 시간창·인수량·운전자·용량 등 강제 계약 조건을 위반하는 대안은 경제 비교 전에 불가 판정한다. 예측 값과 사후 실제 비용을 혼합하지 않는다. CNR 원가 분해와 LK03 계약 KPI, Oracle 제약의 조합으로 도출한 식이며 수치가 산업 표준인 것은 아니다.
https://www.cnr.fr/download/file/publications/CNR%20-%20Enqu%C3%AAte%20longue%20distance%20-%202025.pdf ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/power_data/planning/logic_configuration_multistop.htm

단일 부족 부품이 정지를 지배하고 그 사이 수요·라인 가용성이 유지되며 다른 부품이 모두 있다면, 추가 정지비는 g·([A_a−B]_+−[A_D−B]_+)로 근사할 수 있다. g[CU/tick]는 정지비율, A[ tick ]는 실제 사용 가능 예상 시각, B[tick]는 부족 시작 예상 시각이다. 여러 BOM이 동시에 부족한 경우 이 식을 품목별로 합산하면 중복이 생긴다. 실제 판의 plant-ticks 차이로 평가해야 한다. 현장 원가와 실제 생산 영향의 연결은 본 보고서 제안이며 범용 OEM 정지비 단가: not found.

## 3. (c) 신규 현장 수치: 무엇이 진짜 임계값인가

| 출처·시점·성격 | 확인 수치 | 정확한 적용 조건 및 해석 |
|---|---|---|
| VDA 5010 간접 인용, Anne Meyer, 2017, KIT Scientific Publishing, §2.1.1 [분류 지침] https://publikationen.bibliothek.kit.edu/1000057833/4136700 | FTL >11 loading metres, LTL <11 loading metres | 직송/혼재를 구분하는 운송 분류. 원문 전문·현재 적용·정확히 11 m의 처리 not found. 비용/정지 손익분기점은 아님. |
| Motherson SMP Logistics Standard rev14, 2022-07-25, §6.7–6.9 [계약 사례] https://www.smp-automotive.com/application/files/2916/6150/2186/Appendix_B_--_Logistic_Standard_07.2022.pdf | 도크 예약 ±15분; 시간창 도구 없으면 상·하차 30분 안에 시작; Synchrosupply 예약이면 10분 안에 시작 | 예약 위반 불만 제기 및 대기비 책임. ±15분=±30 tick, 10분=20 tick, 30분=60 tick. 작업 완료시간이나 안전재고 시간과 동일하지 않음. |
| Bosch TMC, 2019, supplier training [업체 프로세스] https://assets.bosch.com/media/en/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/global_transport_management_center/training-supplier-road.pdf | 픽업 전 영업일 11:00 CET 통보, 16:00 CET 배정 | 예외 지시 가능. 지역 시각 달력과 영업일 처리 필요. 모든 요청을 언제든 재계획할 수 있다는 모델과 구분. |
| April Terreri, 2004-01, Inbound Logistics, Driving Efficiencies in Automotive Logistics [3PL 관계자 인터뷰] https://www.inboundlogistics.com/articles/driving-efficiencies-in-automotive-logistics/ | Toyota의 북미 3PL VASCOR 운행 평가: 일정 15분 이내; 약 한 달치 밀크런 노선 계획 | 오래된 운영 사례, 현행 Toyota Mikawa 기준 아님. 15분=30 ticks. 독립된 라인 정지 및 비용 자료 not found. |
| CNR, 2026-06, 2025 조사 [업계 조사·계산 예시] https://www.cnr.fr/download/file/publications/CNR%20-%20Enqu%C3%AAte%20longue%20distance%20-%202025.pdf | 0.474 €/km, 28.23 €/h, 216.07 €/day; 2025 평균 원가 1.6101 €/km | 프랑스 장거리 차량, 2025년 12월 비용. 평균 원가와 추가 경로의 한계 원가를 구별. |
| ATRI, 2026-07, Operational Costs of Trucking [산업 통계] https://truckingresearch.org/2026/07/new-atri-report-details-accelerating-costs-and-low-profitability-despite-cuts/ | $2.336/mile(2025), 연료 제외 $1.854/mile | 미국 평균. 미국 Spartanburg 판의 참고 단가 검토에 한정, 계약 운임이나 독일 요율 아님. |
| Carter LOGISTEED, 2014 개시 Tier 1 공동 밀크런 [업체 보고] https://carter.logisteed.com/case-study/tier-one-supplier-shared-milkrun-success | 첫 9개월 $3M 절감, 첫 2년 $7.5M, 6년 $16.9M | 서로 다른 운송사 통합과 타 화주 공동수송, 매주 노선 최적화 및 split-bill 포함. 원래 총운송비와 정지비·통제군 not found. 단일 밀크런 도입 효과로 분리 불가. |
| Carter LOGISTEED, 일본계 OEM cross-dock 증설, 2020-01 완료 [업체 보고] https://carter.logisteed.com/case-study/cross-dock-expansion-japanese-oem-customer | 입·출고 각 약 80 routes/day; 증설 40,000 ft², 도크 50개, 주차 100면, 인력 26명 추가. 주 1,550 BOL, 7,000 skids, ASN 자동 대조 92% | 8% 예외는 BOL 처리 건 기준. 허브를 물리 자원·정보 검증으로 모델링해야 한다는 사례. 별도 공동 노선 프로젝트의 연 $1.2M 이상은 당시 전망, 증설 실적이나 정지비 절감 아님. |
| AIAG MMOG/LE work group, Terry Onica 설명 [업체/협회 경험 보고] https://www.aiag.org/collaboration-hub/spotlights---successes/s-s-full-story/lists/success-detail/global-mmog-le-work-group | 재고 15–60%, premium freight 85%, 진부화 재고 80% 감소 사례 언급 | MMOG/LE 도입 전반의 자체 보고. 모드 선택 임계값이 아니며 조사 표본·기준 기간·인과 추정 not found. |
| Škoda Auto, 2018-11, Mladá Boleslav 자동 소형부품 창고 [OEM 공개] https://www.skoda-storyboard.com/en/press-releases/skoda-auto-opens-automatic-small-parts-warehouse-at-main-plant-in-mlada-boleslav/ | 71,000 SLC 저장, 시간당 최대 입고 580 SLC, 출고 580 SLC, 약 €8M 투자 | 공장 내부 창고 및 JIS 공급의 설계 수치. 공장 간 cross-dock 서비스율로 대입 금지. 창고와 환적장·라인 사용 가능 시점의 분리 근거. |

### 3.1 loading metre를 실제 차량 규격과 연결

[제안/기하학적 도출] 바닥 면적만으로 환산하는 단순 모델에서는 ldm=A_floor/w_ref, A_floor[m²]는 점유 바닥 면적, w_ref[m]는 사용 차량의 기준 유효 폭이다. 차량 적재율의 길이 기준은 u_L=ldm/L_usable이며, L_usable[m]은 해당 차량의 유효 적재 길이이다. 이 계산은 적층 가능성, 랙 방향, 축중, 간격·형상 제약을 반영하지 못한다. 11 m라는 외부 분류 수치를 모든 차량에 적용하지 않고, 차종별 병목 용량(중량, 용적, 바닥면적, 랙 슬롯)을 모두 체크한다. VDA 5010 원문 loading metre 계산 상세: not found. 간접 분류 출처: https://publikationen.bibliothek.kit.edu/1000057833/4136700

### 3.2 크로스도킹의 숫자는 처리 능력과 연결 실패를 뜻한다

Carter의 증설 사례는 물리적 도크 및 주차, 작업 인원과 ASN 대조 프로세스를 동시에 바꾼 것이다. 따라서 80편/일, 50개 도크의 비율만으로 한 도크의 처리시간을 역산하면 안 된다. 증설 전 기존 도크 수, 실제 가동시간, 차종별 하역 시간, 입·출고 도크 공유 여부와 물동량의 시간 분포가 공개되지 않았기 때문이다. https://carter.logisteed.com/case-study/cross-dock-expansion-japanese-oem-customer

[제안] 허브의 작업 완료 후 적재 가능 시각 U와 연결편 적재 마감 F를 따로 두고, miss=1(U>F)로 계측한다. 연결편이 실패하면 다음 가능한 편의 대기 또는 승인된 우회 비용을 발생시킨다. ASN 불일치는 물리적 파손·분실과 구별해 검수·확인에 걸리는 시간 및 인력 상태를 모델링한다. 8%를 모든 허브의 고정 분실 확률로 사용하는 것은 금지한다. 실제 체류 분포와 건당 처리 비용, 연결 실패 후 복구 시간: not found.

### 3.3 보편 최적 경계값 확인 결과

| 요구된 실증 임계값 | 판정 |
|---|---|
| 거리(km), 공급사 수, 일일 팔레트/톤 수만으로 D/M/X 중 최소 총비용을 정하는 공개 자동차 산업 표준 | not found |
| 최소 적재율 또는 고정 최대 우회율(%)의 정지비 포함 검증 | not found |
| 동일한 자동차 공장 조건에서 세 방식의 실제 라인 정지 시간·정지비를 통제한 현장 비교 | not found |
| BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg의 개별 노선·운임·출고창·BOM·정지비·허브 체류 실측 원시 자료 | not found |
| 국내 자동차 업체의 공개된 긴급 특송 승인 임계 비용과 대기 손실 단가 | not found |
| 업계 공통 도크 대기 허용시간 및 입고 준비 서비스시간 분포 | not found; 개별 계약 수치만 확인 |

## 4. (b,d) 벤더 구현: 최적화 기능을 어떻게 활용하는가

### 4.1 Oracle Transportation Management (OTM)

Oracle OTM 25c Bulk Plan Cost Based Routing은 유사 출발지/수신지·겹치는 시간창 등을 기준으로 주문을 묶고, 적용 가능한 itinerary(운송 계획 틀)에 연결하며 비용을 비교한다. Pool-crossdock 및 multi-leg 구분, direct 후보, 중량/주문 건수에 의한 순위, 허브 선택과 최소 하역시간 설정을 제공한다. 문서에 따르면 구체 cost-based routing에는 단일 itinerary당 cross-dock 1곳 등의 한계가 있으므로 이를 임의 환적 네트워크 전역 최적화로 오인하지 않는다.
출처: Oracle, OTM 25c product help, https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/bulk_plan_manager/bulk_plan_algorithm/cost_based_routing.htm

| OTM 26b 기능 | TAKT 대응 | 유의점 |
|---|---|---|
| MAXIMUM PICKUP/DELIVERY STOPS ALLOWED, itinerary constraints | 계약/노선별 최대 방문 수 | 문서의 5와 10은 더 강한 제약을 선택하는 설명용 예시일 뿐 적정 정차수 아님 |
| MINIMUM STOPOFF WEIGHT/VOLUME | 아주 적은 화물을 위해 별도 방문하는 조건 | 값은 계약에 따름, 보편 수치 not found |
| MULTISTOP OUT OF ROUTE DISTANCE PCT TOLERANCE | 첫 정차–마지막 정차 직행 대비 우회 비율 | 직송 여러 대의 비용 절감 지표와 다름 |
| MULTISTOP MAXIMUM NUMBER OF SEQUENCES | 정차 순서 탐색 예산 | 문서 기본값 10. 최적 정차수나 현장 경제 임계값이 아님 |
| CAPTURE MULTISTOP SAVINGS MATRIX | 합배송 검토·탈락 기록 | 문서의 기본 진단 표시 50개는 탐색 완전성 보장이 아님 |
| CHECK EQUIPMENT CAPACITY IN SEQUENCING | 적재/하역 순서별 용량 검사 | 문서상 해당 조기 검사 옵션 기본 false; 이 옵션을 끄더라도 TAKT 최종 실행 가능성 검사 생략 금지 |

출처: Oracle, OTM 26b product help, https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/power_data/planning/logic_configuration_multistop.htm

문서에 기초한 우회율 정의:

$$
r_{\rm detour}=\frac{D_{\rm all\ stops}-D_{\rm first,last}}{D_{\rm first,last}}.
$$

D는 km; 직행거리가 양수일 때만 계산한다. 0거리 또는 회귀 경로는 절대 우회거리/별도 비교 경계로 처리한다. 제한값은 itinerary와 계약에 따라 둔다. 경제 손익분기식에는 공차 및 실제 전체 운행비를 쓰고, 이 우회율은 후보 필터와 계측에만 쓴다. 출처: 위 Oracle 26b 문서.

### 4.2 SAP TM / Google Route Optimization / 오픈소스 VROOM

| 제품/공개 문서 | 현장 모델의 관찰 | TAKT 적용 한계 |
|---|---|---|
| SAP TM 9.6 FPS02, Creation and Editing of Freight Units https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/2e86e6dc652b4f4aa4ac39c2d88595ca.html | 운송 요청을 freight unit으로 만들고 분할/병합. 지나치게 작은 단위는 계획 계산을 어렵게 할 수 있음 | 큰 묶음이 항상 적절하지 않으며 중요 BOM 부품/시간창 차이를 잃으면 안 됨 |
| SAP S/4HANA TM 2025 FPS02, 제품 개요 https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/9c27c9535f267414e10000000a174cb4.html?locale=en-US | 주문·운송 단위·운송 주문·운송사 선택·운임·실행 모니터링의 분리 | 실제 제품/라이선스 필요. OEM의 정지비 최소화 알고리즘 공개 not found |
| Google Route Optimization API, Time windows https://developers.google.com/maps/documentation/route-optimization/concepts/time-windows ; https://developers.google.com/maps/documentation/route-optimization/time-windows | 시간창을 방문 시작에 적용; 강제창 위반 시 미할당 가능, 선호창은 위반 비용 부여 | 방문 시작과 하역 완료를 혼동하지 않고, 미할당 요청은 엔진에서 보존 및 비용 계상 |
| VROOM Project, 공개 README https://github.com/vroom-project/vroom | BSD-2-Clause, C++ 기반 CVRP/VRPTW/PDPTW, 다차원 용량, 서비스시간, 작업창, 기술요건, 휴식, 차량별 시작/종료 위치 | 동일 route의 pickup/delivery 모델. 차량 간 환적·출고 확정·생산 연속성·전체 법규는 외부 DES 검증 필요 |

[제안] freight unit은 실제 픽업/납품 가능한 최소 운송 단위(표준 용기 또는 랙)로 만들고, 동일 품목·수신처·시간창·취급 조건일 때 묶는다. 크로스도킹은 선행 입고 완료와 후행 출고의 연결을 별도 강제한다. 상용 제품의 일반 운송비 목적함수를 TAKT 생산 손실의 대리 지표로 착각하지 않는다.

## 5. (d) 공개 재현 자료 및 접근 조건

| 자료 | 확인된 접근 조건 | 재현 가능 범위 |
|---|---|---|
| VDA 4933 및 4987 공식 배포 페이지 | 무료 열람 가능한 설명과 ZIP 제공 표시; 파일별 세부 재배포 조건 not found | 메시지의 업무 역할 검증. EDI 전문 구현·버전 검증은 해당 파일 이용조건 확인 필요. https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06 ; https://www.vda.de/en/news/publications/publication/vda-4987---despatch-advice-with-edi-v3.1-2023-06--replaces-vda-4913- |
| AIAG/Odette LK03 v2.01 (2020) | 공개 PDF 열람 가능, 오픈소스/CC 재배포 허가는 확인되지 않음 | Appendix A의 예시를 바탕으로 KPI 단위 테스트를 직접 재작성. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| AIAG/Odette MMOG/LE v6 | 소개/지침 공개, 전체 평가 도구는 라이선스 방식 | 공급연속성 체크리스트의 참고. 전체 평가 질문 복제 금지. https://www.odette.org/mmognp/mmog_introduction_v6.pdf ; https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
| CNR 2025 조사(2026) | 공개 PDF; 원시 기업 응답 및 데이터 재배포 허가 not found | 원가식과 계산 사례, 공차·대기·시간 변화 확인. https://www.cnr.fr/download/file/publications/CNR%20-%20Enqu%C3%AAte%20longue%20distance%20-%202025.pdf |
| ATRI Operational Costs of Trucking | 보도자료 및 보고서 안내 공개, 원시 차량별 자료 및 재배포 조건 not found | 미국 운송비 집계 비교. https://truckingresearch.org/about-atri/atri-research/operational-costs-of-trucking/ |
| VROOM | 공개 코드 BSD-2-Clause, 저작권/라이선스 유지. 프리미엄 API 별도 | 도로 경로 후보·시간창·용량·서비스시간 테스트; 버전 및 자체 거리행렬 고정. https://github.com/vroom-project/vroom |
| Oracle/SAP/Google 제품 문서 | 공개 읽기, 상용 제품 사용·API 과금·계약은 별개 | 입력·제약·진단 설계 참조, 엔진 내 구현은 독립 개발. https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/bulk_plan_manager/bulk_plan_algorithm/cost_based_routing.htm ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/9c27c9535f267414e10000000a174cb4.html?locale=en-US ; https://developers.google.com/maps/documentation/route-optimization/time-windows |
| Toyota, Bosch, SMP, Carter 현장 사례 | 공개 웹/PDF, 공개 원시 운행 로그/계약 라이선스 not found | 사례 구조 재현 및 개별 계약 가정의 스트레스 테스트. 3절 각 URL 참조 |

기존 보고서의 DTU cross-docking 인스턴스(CC BY 4.0)와 PyVRP는 유지할 수 있으나 여기서는 추가 후보인 VROOM 및 실무 KPI·원가 벤치마크에 집중한다. 실제 OEM의 생산 정지 원시 자료와 연결된 공통 공개 실측 벤치마크는 not found.

## 6. (e) TAKT 재현 시험: 현장 운영 제약을 넣었을 때도 이기는가?

이 절은 [제안]이다. 아직 코드 수정 또는 실험 실행을 하지 않았다. 기존 Q117의 공통난수/기말 지각 보정/전판 검증 계획을 유지하고, 현장 관점의 추가 검증만 설계한다. 프로젝트 제공 30초/tick, Leipzig 24,780 ticks, 잠정 정지비 비중 약 54%, 지각비 32%는 내부 수치(00-PROJECT-BRIEF.md, 공개 URL: not found). 기존 장부의 종료 미완료 지각 누락은 비용 우위의 교란요인으로 취급한다.

### 6.1 팔 및 실험 층위

| 팔 | 내용 | 분리하려는 효과 |
|---|---|---|
| P0 | 현재 봉인된 배차 정책 및 기존 제약 그대로 | 기존 기준판 |
| P1-D | P0 자원에 공통 계약 시간창·출고확정·검수 제약을 넣고 직송 정상 정책 | 현장 제약하 직송 기준 |
| P1-M | P1-D와 동일 조건, 계약 정기 밀크런 집하만 정상 정책 | 정기성/합배송 |
| P1-X | 동일 조건, 허브 경유 정상 정책. 실제 허브 및 후행편만 허용 | 환적과 공통 간선 |
| P2 | P1의 동일 입력에서 D/M/X/MX를 관계별로 선정; 출고 확정 후 허용된 예외만 변경 | 실무형 혼합 |
| P3 | P2에서 승인된 구제 특송을 비활성화; 정상 경로 재계획은 동일 | 구제의 별도 기여 |
| P4 | P2와 같은 정상·구제 후보를 허용하되 운송비/시간창만으로 선택 | TMS형 비용 계획 대비 생산 영향 반영 효과 |
| P5 (선택) | 기존 Q117의 자유로운 동적 후보 선정에 P2의 계약 제약 추가 | 자유 계획과 실행 가능 계획의 차이 |

P0→P1/P2의 비교는 계약 현실화 효과까지 포함하며, P1-D/M/X→P2는 제약이 동일한 정책 효과만 비교한다. 불가능한 방식/관계는 N/A 또는 명시적 미처리로 남긴다. 모든 팔에 동일한 외부 자원과 비용으로 예외 운송을 허용하는 실험과 P3 예외 제거 실험을 구분한다. 허브가 없는 판은 허브가 있는 동일 자원 조건의 별도 시험을 만들거나 X를 N/A 처리한다. 연구 근거: https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/bulk_plan_manager/bulk_plan_algorithm/cost_based_routing.htm ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf

### 6.2 데이터 분할과 스트레스

개발판은 EU-LEIPZIG 및 Škoda, 완전히 미사용 판은 기존 보고서와 같이 Toyota Mikawa 및 BMW Spartanburg(추가 확인 Hyundai Asan)로 봉인한다. 실제 과거 사용 여부는 저장된 실험 manifest로 검사하고 이미 본 경우 새로운 판 변형/시드 구간을 지정한다. 시드 쌍은 개발 1001–1030, 확인 2001–2030을 초기 제안으로 하되 기존 실행과 중복 금지. 이는 산업 표본수가 아닌 설계 선택이다. 본 실험의 기본 단가를 CNR/ATRI로 덮지 않는다.

| 시험 축 | 설정/스트레스(합성값이면 명시) | 판정 |
|---|---|---|
| 예약 편차 | ±15 min(30 ticks) 및 합성 ±5/±30 min; 실제 계약 없을 때만 민감도 | 방문 시작/도착 허용 여부 및 대기 로그 검증 |
| 도크 개시 | 10/30 min(20/60 ticks)의 계약 사례를 각각 적용; 서비스 완료시간은 별도 설정 | 예약으로 대기가 감소하더라도 작업시간을 0으로 하지 않음 |
| 출고 마감 | Bosch 예시의 전 영업일 11:00/16:00 프로세스를 별도 시나리오로 구현 | 마감 이후 주문의 사전 계획 유출이 없음 |
| 물리 적재 | 실제 차종의 유효 길이·중량·부피·용기 슬롯; VDA 간접 11 ldm 분류는 비교용 태그 | 작은 적재율에서도 총비용이 낮으면 채택 가능 |
| 정보 오류 | ASN 예외 없음 vs 8% BOL 예외(해당 사례 모티프) vs 합성 16%; 예외 시 처리시간/자원은 독립 입력 | 예외와 분실 구분, 과소/과잉 계상 금지 |
| 허브 연결 | 기존 편성, 한 연결편 누락, 도크 한 곳 정지, 작업 지연 | 출고 마감 누락·체류·재배차 및 구제 발생 검증 |
| 특송 | 승인된 내부차량 대안 vs 공통 유료 외부 자원 한도; 불가 시 그대로 부족 | 긴급 비용 및 정지·지각 절감의 손익 |
| 원가 구조 | 기존 장부와 CNR 방식에 대응하는 거리/시간/배정비 구성비의 합성 변동 | 이중 계상 제거 후 어느 모드가 역전되는지 평가 |

수치 출처: SMP https://www.smp-automotive.com/application/files/2916/6150/2186/Appendix_B_--_Logistic_Standard_07.2022.pdf ; Bosch https://assets.bosch.com/media/en/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/global_transport_management_center/training-supplier-road.pdf ; Meyer의 VDA 간접 인용 https://publikationen.bibliothek.kit.edu/1000057833/4136700 ; Carter https://carter.logisteed.com/case-study/cross-dock-expansion-japanese-oem-customer ; CNR https://www.cnr.fr/download/file/publications/CNR%20-%20Enqu%C3%AAte%20longue%20distance%20-%202025.pdf

합성 수준은 실제 발생 확률 또는 공장 계약의 추정이 아니다. 개발판에서 실험 후 파라미터를 봉인하고 확인판의 결과로 튜닝하지 않는다.

### 6.3 최소 계측과 수치 검증

- 운송 요청: original plan version, current approved version, publication/observation time, ASN quantity, actual receipt quantity, contractual delivery window, measurement point.
- 노선 실행: planned/actual pickup, gate arrival, dock start/end, sort end, next loading cutoff, actual release/departure, unloading complete, stock available, missed connection, exception reason.
- 원가: total/loaded/empty km, driver service tick, assigned vehicle tick, fuel, wages, depreciation, toll, dock/hub processing, premium freight incremental CU, cost owner, invoice vs physical cost.
- 생산: shortage interval 및 동시에 부족한 BOM, 원래 정지 장부·지각 장부, 기말 미완료 누적 지각, 공장별 plant-ticks, 기존 OTIF, LK03 방식 DA 및 측정 분모.
- Manifest: engine commit, board hash, seed/event tape hash, initial state hash, contract config hash, cost definition, solver/version, runtime, arm, errors. 외생 난수는 이벤트 키 또는 사전 tape로 정책과 독립시킨다.

[제안] 재현을 위해 아래 단위 fixture를 고정한다. 수치는 합성값이다. CNR 예외적으로 공개 사례 자체를 기대값으로 둔다.

| ID | 입력 | 기대 결과 |
|---|---|---|
| F1 | 동일 품목 100개씩 3기간 주문, 실제 100/50/150, 초기 이월 0, 시각 적합 | DA=1/3=33.33%; 3기간 누적 수량 300/300이어도 마지막 기간이 정시 수량 정확으로 바뀌지 않음 |
| F2 | 창 100–120 ticks, 119 도크 작업 시작, 하역 완료 140, 부족 130 | 시작 창 충족, 실제 10 tick 부족 가능; 기존 OTIF와 DA를 별도 계산 |
| F3 | U=80, 후행편 마감 F=79 | 환적 연결 실패. 다음 편/구제 없으면 허브 재고에 잔류 |
| F4 | ASN 100, 실제 수신 95 | 95만 실제 사용 가능, ASN 편차 5개, 허위 재고 0 |
| F5 | 60 CU 정기 운송, 특송 110 CU(대체이며 원래 운송은 취소/미발생), 회피 정지비 70 CU | 다른 비용이 같고 모두 가용하면 특송이 20 CU 유리. 이미 지출된 원가가 있으면 sunk 비용 별도 반영 |
| F6 | CNR p.39 예시 1a 및 1b의 거리, 시간, 일수, 통행료 | 각각 약 561.64 €, 686.66 €(표시된 반올림 단가와 실제 정밀도에 따른 센트 차이 허용); 원가 중복 금지 |
| F7 | 허브 ASN 예외 8건/100 BOL, 실제 모든 화물 존재 | 검수 예외율 8%, 분실률 0. 정확한 검수 시간은 별도 입력 |
| F8 | 같은 현재 확정 주문, 서로 다른 미래 수정 주문/교통 tape | 현재 의사결정 동일(정책 난수 동일 가정); 변경이 관측된 후에만 다르게 선택 |
| F9 | H=100, 작지 due=90, 5개, 2 CU/(개·tick), 미완료 vs tick 100 완료 | 두 팔의 H까지 누적 지각 100 CU, 기존 close-only 장부 차이는 별도 표시 |

F1 근거 LK03 §2.1.5 및 Appendix A: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; F2/F3는 계약창과 연결 모형의 논리 검증: https://developers.google.com/maps/documentation/route-optimization/concepts/time-windows ; https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/bulk_plan_manager/bulk_plan_algorithm/cost_based_routing.htm ; F4 VDA 4987 및 LK03; F5 IATF FAQ와 MMOG 용어집; F6 CNR 위 원문; F7 Carter 위 사례; F8 Bosch TMC 위 원문; F9 기존 Q117의 내부 장부 보정. F1–F9는 본 보고서의 재현용 fixture이지 실측 자료가 아니다.

### 6.4 결과 판정과 반증

시드별 원래 총비용과 보정 총비용을 산출한다. 지각을 완료 시만 계상하는 현 장부에 종료까지 열린 연체 작지의 비용을 추가한다. 완료분의 이중 계상 금지.

$$
C^*_H=C^{old}_H+\sum_{j:\,c_j>H,\ r_j\le H}q_j\rho_j[H-d_j]_+ + C_{\rm new,unbooked}.
$$

q[개], ρ[CU/(개·tick)], r,d,c,H[tick]; 마지막 항은 실제 신규 환적·특송 등 기존에 계상되지 않은 항목만 [CU]. 초기 이월 작지와 경계는 기존 보고서 정의에 맞춘다. 사후 미래 손실을 추측하여 더하지 않는다. 기말 재고·미완료량을 별도 보고한다. [도출; 내부 장부 구조]

시드 s에서 D_s=C*_{P2,s}−C*_{P1-D,s} 등 사전 지정된 비교를 사용하고, 같은 외생 난수 테이프에서 평균차와 paired 95% 신뢰구간을 보고한다. 비교 단위는 시드 쌍이지 틱/운송 주문 개수가 아니다. 기존 Q117의 비용 상한, OTIF 비열화 마진, 신규 법규 위반/blocked 작지 금지의 판정 계약을 그대로 적용한다. 실제 계약 마진 수치 not found; 확인 전에 봉인하고 없으면 0 마진을 엄격한 임시 제안으로 표시한다. 보조 지표로 LK03 DA, 특송 발생/추가비, 도크 대기, missed connections, 최대 및 상위 분위 정지 plant-ticks를 기록한다. 여러 비교의 신뢰수준은 주 비교와 탐색을 구분한다.

반증/기각 기준:

1. 원래 자유 계획에서는 절감되지만 시간창·출고 확정·허브 자원 적용 후 절감이 사라지거나 생산 손실이 악화되면 그 방식의 실무 이전 가설은 기각 또는 미입증이다.
2. 확인판에서 P2가 P1-D/M/X 중 사전 지정 비교군보다 보정 비용이 유의하게 열위이거나, OTIF/정지 비열화 마진을 위반하면 해당 적용범위의 혼합 우위 주장을 기각한다. 신뢰구간이 넓으면 불확정이지 성공이 아니다.
3. P4가 P2보다 같거나 낫고 생산 영향 고려의 계산·운영 비용도 정당화하지 못한다면 추가 평가의 실용적 우위는 미입증이다. 통계적 열위가 확인되면 해당 조건에서 기각한다.
4. 특송을 제거한 P3에서 손실이 늘지 않거나 오히려 보정 비용이 개선되는 조건이라면 그 구제 레버의 사용 필요성을 재검토한다.
5. 단위 fixture 실패, 미할당 요청의 소실, 예약 변경으로 실패 분모 삭제, 용량·운전 규칙 위반, 미래정보 사용, 허브 무료 처리, 기말 미완료 숨김, 타 화주 무료 수송, 원가 이중계상이 있으면 결과는 무효다.
6. 사례 수치(±15분, 11 ldm 등)를 사용한 기준이 held-out 판에서 우위를 확보하지 못하면 그 수치의 이전 가설만 기각한다. 원 업체 계약이나 분류의 유효성을 반증한 것이 아니다.

## 7. 현장과 학술 모형의 간극 및 조사 한계

[확인] 표준은 계약·정보·품질·공급 연속성의 일관성을, TMS는 가능한 경로와 비용의 계획을 지원한다. 계약 창, 출고 마감, 정차 제약, 도크 개시 기준, 원가 분해 및 예외 대응은 구체적인 모델 입력이다. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/power_data/planning/logic_configuration_multistop.htm ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf

[사례에 국한] 공동 수송, 통합 3PL, 도크 증설과 자동 ASN 대조의 개선 사례는 실제 운영 보고이지만 선택 편향·비용 경계·물량 변화 등의 통제는 확인되지 않았다. 업체별 절감액을 합산하거나 TAKT 기대 절감률로 설정하지 않는다. https://carter.logisteed.com/case-study/tier-one-supplier-shared-milkrun-success ; https://carter.logisteed.com/case-study/cross-dock-expansion-japanese-oem-customer

[간극에 대한 판단] 모든 배송 요청과 비용을 처음부터 정확하게 아는 최적화 문제는 현장의 변경·책임·계약 승인·검수·대기 정보를 놓치기 쉽다. 반대로 현장 TMS에서 제공하는 단순 거리·적재율·운송비 선별만으로는 TAKT의 BOM 결합과 라인 정지비가 충분히 평가되지 않을 수 있다. 두 주장은 이 자료들의 구조에 기반한 연구 가설이며, 상용 엔진의 내부 구현 전체를 확인한 결론이 아니다. 실무 제약을 만족하는 후보 생성과 생산 영향을 포함한 독립 DES 판정의 조합을 검증할 것을 권고한다.

[열람 한계] LK03 p.11/20과 IATF FAQ p.27은 페이지 이미지까지 확인했다. SMP, Bosch TMC, KIT VDA 간접 자료와 CNR p.39의 페이지 캡처는 캐시 오류로 실패했으나 텍스트/표 추출을 확인했다. 다른 PDF 검색 자료(MMOG/LE 소개, 구 Bosch 매뉴얼, VDA 4999)는 발행기관 검색 발췌 범위의 확인으로 제한했다. ATRI 2026의 상세 페이지 직접 열기는 403이어서 공식 검색 발췌와 보고서 안내를 사용했다. VDA 5010 원문 전문과 계약 유효판, 각 OEM의 실제 운송 원시 로그, 실제 코드 및 특송 비용 단가는 확인하지 못했다. 사용자 미확정 팔 구성·시드 구간·합성 스트레스·마진·시간 경계·원가 귀속은 사전등록 때 합의할 설계 선택이며 실험 수행 결과가 아니다.

## 8. 이 관점이 우리 사례에서 바꾸는 것 → 근거

| TAKT 권고 | 지원 출처 URL |
|---|---|
| 운송 요청에 공개/확정 시각, 버전, 계약창, 출고/확인 이벤트를 도입 | https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06 ; https://assets.bosch.com/media/en/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/global_transport_management_center/training-supplier-road.pdf |
| 기존 작지 OTIF를 유지하면서 운송 납품 정확도와 ASN 편차 별도 계측 | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| 11 loading metres는 분류 후보로만 쓰고 차종별 용량·실제 원가로 판정 | https://publikationen.bibliothek.kit.edu/1000057833/4136700 ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/power_data/planning/logic_configuration_multistop.htm |
| 도크 예약·대기·개시·완료를 분리하고 허브 환적과 정보 예외를 유한 자원으로 구현 | https://www.smp-automotive.com/application/files/2916/6150/2186/Appendix_B_--_Logistic_Standard_07.2022.pdf ; https://carter.logisteed.com/case-study/cross-dock-expansion-japanese-oem-customer |
| 운송비를 거리·서비스시간·차량 배정으로 대조하고 운임과 자체 원가 중복 방지 | https://www.cnr.fr/download/file/publications/CNR%20-%20Enqu%C3%AAte%20longue%20distance%20-%202025.pdf ; https://carter.logisteed.com/case-study/tier-one-supplier-shared-milkrun-success |
| 계약 정상 방식과 승인된 특송을 분리하고 구제 실패까지 시험 | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf ; https://www.odette.org/mmoghelp/en/9_mmog_glossary_v41_en.html |
| Oracle식 후보·제약·진단을 참조하고 VROOM은 경로 생성기로만 활용, 생산 손실은 별도 DES 평가 | https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/bulk_plan_manager/bulk_plan_algorithm/cost_based_routing.htm ; https://github.com/vroom-project/vroom |
