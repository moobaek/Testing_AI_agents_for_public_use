---
id: Q134-webgpt-practice
question_id: Q134
domain: logistics
source: webgpt-practice
title: 끌어당기기 통제(CONWIP · POLCA · 간반) — 운송 용량이 모자란 다단계 공급에서
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — Claude 가 이웃 연구 갈래에서 뽑음(그록 탐색은 시간 초과)
---
# Q134 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q134 보완 연구 보고서 — 운송능력이 제한된 다단계 자동차 공급망의 Pull 제어: 현장 실무·표준·벤더

조사일: 2026-11-29. Deep Research는 사용하지 않았다. 기존 일반 조사본을 GitHub에서 먼저 읽고(SHA 4692be6056b89491a0e634d4c98f039c16bf94ab, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q134/webgpt.md), 그 보고서의 생산통제 원전, Little의 법칙, 합류 네트워크 반례, 비교 시뮬레이션, 공개 학술 코드 및 기본 실험 설계는 다시 전개하지 않는다. 이번 보고서는 자동차 공급자 매뉴얼, 산업협회 권고, 상용 ERP/TMS의 실제 제어 단위, 실제 도입 사례 및 실무 검수 방법으로 보완한다.

## 0. 결론 — 상한 하나가 아니라 물류 계약, 보충 루프, 병목 보호가 함께 있어야 한다

**현장에서 실제로 사용하는 방식에 더 가까운 것은 모든 공장에 일률적인 WIP 상한을 주는 방식이 아니라, 품목·공급처·수취처별 보충 규칙과 운송 일정, 중장기 수요계획, 병목 보호 및 예외 처리를 결합하는 방식이다.** Bosch의 2024 공급자 매뉴얼은 칸반(STL/STS), 위탁재고/VMI, 발주·ROP라는 복수 보충 방식을 제시하고 공급자와 하위 공급자의 생산능력 확인을 별도로 요구한다. Wipsim의 CONWIP 실무에서는 병목 버퍼나 작업량에 따른 복수 티켓을 사용하며, Provan의 POLCA 도입 사례에서는 핵심 용접 셀의 불필요한 유휴를 막기 위해 로직을 추가했다. 이 세 근거는 카드 제한만으로 모든 문제가 해결된다는 주장을 뒷받침하지 않는다. 출처: https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf ; https://www.wipsim.fr/en/4-0-industry/conwip/ ; https://qrminstitute.org/qrm-and-polca-enable-belgian-metalworking-company-to-significantly-reduce-lead-times-and-quality-defects/

우리에게 새로 제안하는 방향은 **(1) 기존 배차를 고정한 품목별 전자칸반 및 Min–Max/VMI, (2) 전역 cap의 비교 대상인 병목 작업량 기반 다중 CONWIP, (3) POLCA의 핵심 셀 보호 규칙, (4) 차량·도크·픽업 일정에 대한 별도의 용량 검증**이다. 이는 검증할 후보이지 채택 확정 정책이 아니다. 동일 트럭 수와 동일 공개 정보에서 비용, 조립 정지, 상류의 제어 유휴, 정시율을 모두 비교해야 한다.

| 근거 구분 | 이번 조사에서 확인한 내용 | 확인되지 않은 내용 |
|---|---|---|
| 공식 표준·산업 권고 | 공급망 역량 평가, EDI 메시지, 운송 라벨, KPI 정의 및 시뮬레이션 검증의 범위 | 국제표준이 정한 CONWIP/POLCA의 범용 카드 수 또는 자동차 공장 간 WIP 상한: not found |
| 고객사 실무 규정 | Bosch 공급자 계약, 운송 예약·변경 마감, 공급능력과 보충 방식의 분리 | 해당 5개 공장의 실제 품목별 카드·안전재고 원장: not found |
| 벤더 구현 문서 | Oracle·Dynamics·SAP가 보충 루프와 카드 수/용기량을 계산·관리하는 구체 기능 | 벤더 예제값이 실제 공장의 최적값이라는 근거: not found |
| 현장 도입 사례 | Bosch/SupplyOn의 VMI, CONWIP 하이브리드·다중 루프, Provan의 병목 보호형 POLCA | 차량 수를 통제한 동일 자동차 공급망에서 세 방식의 인과효과를 비교한 공개 실측 데이터: not found |
| 본 연구의 제안 | 실제 신호와 차량의 분리, 계측, 보류판 비교 및 기각 조건 | TAKT 결과: 아직 실행하지 않음 |

출처는 이하 각 절에 전체 URL을 붙인다. 문헌 구분은 [S] 공식 표준/협회 권고, [M] OEM·부품업체의 매뉴얼, [V] 소프트웨어 제품의 문서, [F] 실제 현장에 대한 사례 보고(판매자/도입 당사자의 진술 포함), [FS] 현장 데이터 또는 요구사항을 바탕으로 한 모의시험, [P] TAKT용 제안·직접 산술·모델 정의로 한다. S/M/V는 해당 문서가 규정·지원하는 기능에 대한 근거이지 그 기능의 보편적인 경제적 우위를 입증하지 않는다.

## 1. (a) 운영 단위를 어떻게 잡을 것인가

### 1.1 품목마다 다른 보충 계약 — PFEP(Plan For Every Part)

Lean Enterprise Institute의 PFEP 정의는 품번, 치수, 일일 소비량, 사용/보관 위치, 발주 빈도, 공급자, 포장 수량·크기·중량, 공급자 이동시간을 명시하도록 설명한다. 이는 공장에 일괄적인 WIP 비율을 정하는 것과 달리 보충 단위마다 물류 조건을 관리하는 실무 자료다. 참고: Harris, Harris & Wilson (2003), Making Materials Flow, Lean Enterprise Institute, pp. 15–22를 참조하는 LEI 용어집 [S]: https://www.lean.org/lexicon-terms/plan-for-every-part/ . Doug Bartholomew(2015), LEI, Why a Plan for Every Part Is Essential to Lean Transformations는 PFEP의 변경 관리와 카드 발행 연계를 다룬다: https://www.lean.org/the-lean-post/articles/why-a-plan-for-every-part-is-essential-to-lean-transformations/

TAKT에 추가할 최소 PFEP 열은 다음과 같다. 아래는 [P]이며 PFEP 출처를 스키마로 번역한 것이다. 아직 없는 필드는 임의의 실제 공장 값으로 채우지 않는다.

| 열 | 단위/형식 | 용도 |
|---|---|---|
| part_id, supplier, destination, point_of_use | ID | 루프 경계와 수취지·사용지 구별 |
| replenishment_type | FIXED_KANBAN / SCHEDULED / EVENT / MINMAX / 기존 정책 | 방식별 독립 비교 |
| pack_qty, pack_mass, volume, footprint, stack_factor | 개/HU, kg/HU, m³/HU, m²/HU, 무차원 | 실물 적재·용기 제약 |
| demand_plan, effective_from, published_at | 개/일 또는 개/틱, 틱 | 해당 시점에 공개된 수요 계획 버전 |
| consumption_history, lead_time_history | 개/기간, 틱 | 과거 소비·실제 보충 지연 |
| pickup_calendar, receive_calendar, booking_cutoff | 틱 | 운송 일정 및 도크 제약 |
| supplier_capacity, allocated_share | 개/근무일 또는 표준시간/일, 비율 | 공급자 능력 및 다중 소싱 |
| card_count, lot_multiple, min_stock, max_stock | 장, 개, 개, 개 | 보충 수량 산정 |
| safety_days, exception_owner, reason, expires | 근무일, ID, 코드, 틱 | 예외 및 회수 |
| parameter_version, effective_tick, approved_by | 버전, 틱, ID | 재현과 감사 |

보충 시간의 정의도 계약에 넣는다. 공급자 출발시각과 조립공장이 실제 소비할 수 있는 시각을 혼동하지 않는다. Bosch의 운송 규칙은 포장 단위 및 운송 데이터와 픽업 예약을 별개로 관리한다 [M]: https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf

### 1.2 정보를 언제 아는가 — EDI는 전지적 관측이 아니다

Odette Ordering 가이드에 따르면 장기 예상수요와 확정 납품 요구를 함께 또는 별도 메시지로 전달하고, JIT/JIS 운용에서 추가 콜오프·칸반·동기화 메시지를 사용한다. 장기 예상은 통상 6–12개월이라고 설명한다. [S] https://www.odette.org/process/ordering

Odette의 공개 목록에 있는 JAIF 글로벌 메시지의 버전과 게시 시점은 다음과 같다. 구현 가이드 전문은 무료 회원가입/로그인이 요구되는 것으로 표시된다. [S] https://www.odette.org/resources/ordering ; https://www.odette.org/process/delivery ; https://www.odette.org/resources/digital-messaging

| 문서/메시지 | 확인한 버전 | TAKT 이벤트로의 대응 [P] |
|---|---|---|
| JM01 DELFOR | 2025판, 2026-02 게시, EDIFACT D.04A | 예상/확정 수요 버전 수신 |
| JM02 DELJIT | 2025판, 2026-02 게시, D.18A | 구체 공급 요청·납품 지시 |
| OM04 CALDEL | 3.0, 2022-09, DELJIT D.98B | 단기 콜오프 |
| OM05 SYNCRO | 6.0, 2022-09, DELJIT D.03A | 조립 순서와 동기화하는 공급 요청 |
| OM03 EXHAND-EXHRSP | 2.0, 2022-09 | 일정 불일치·예외 응답 |
| JM03 DESADV | 2025판, 2026-02 게시, D.20B | 출하 사실·예고 |
| JM05 RECADV | 2025판, 2026-02 게시, D.07A | 수취 결과 |
| OT10 Managing Inbound Transport with Mobile Apps | 1.0, 2020-09 | TMS와 공장 야드관리 시스템 사이의 도착 관련 정보 교환 |

TAKT에서는 메시지의 사건 발생 시각 event_tick과 시스템에서 볼 수 있게 된 시각 observed_tick을 별도 기록한다. 정책의 입력은 observed_tick ≤ 현재 틱인 신호와 현재까지 공개된 계획만으로 구성한다. 예측 ETA와 실제 도착시각을 분리한다. 메시지 ID와 개정 번호로 중복·역순 전달을 검출한다. 하나의 콜오프를 수정한 경우 옛 콜오프를 신규 주문으로 더하지 않는다. 실제 필드 필수 여부·메시지 상세 세그먼트는 접근한 목록만으로 검증되지 않았으므로 not found; 위 대응은 EDIFACT 규격 구현 적합성을 주장하는 것이 아니다.

이 요구가 중요한 이유는 실제 현장에서의 관측 범위 때문이다. Anne Meyer, Suad Sejdovic, Katharina Glock, Matthias Bender, Natalja Kleiner & Dominik Riemer (2018), A disruption management system for automotive inbound networks: concepts and challenges, EURO Journal on Transportation and Logistics 7, 25–56 (온라인 2017), Bosch·ZF·Geis와 ProveIT 현장 시험을 보고했다. 운송사와 공장은 상대의 버퍼에 대한 정보가 제한되고, Homburg의 기존 milk-run에서는 현장 전화나 운전자 보고에 의존하는 정보가 있었다. [F/FS] https://doi.org/10.1007/s13676-017-0108-5 ; 공개 본문 https://publikationen.bibliothek.kit.edu/1000164428/151679865

따라서 [P] 동일 정책이라도 full-observation(현재의 모든 물리 상태를 공유하는 상한 성능)과 message-observation(실제 현장에 대응하는 공개 정보) 모드를 구분한다. 어떤 방식에만 미래 실현 수요나 모든 공급자의 실제 버퍼를 주면 비교가 공정하지 않다. 둘 다 동일한 추정 도착시간과 불확실성을 사용한다.

### 1.3 카드, 실물, 운송 예약 및 작지를 분리

SAP ERP 6.0 EHP8의 Control Cycle은 공급원과 수요처의 관계, 카드 수와 카드당 수량, 보충 전략 및 상태 관리를 설정한다. 상태 변경에 따른 확인 처리에서 목표량과 실제 확인량을 구별할 수 있다. [V] https://help.sap.com/docs/SAP_ERP/e4d7eb053c62465885b669e169116aa6/c95fbd534f22b44ce10000000a174cb4.html ; https://help.sap.com/docs/SAP_ERP/e4d7eb053c62465885b669e169116aa6/c476bd534f22b44ce10000000a174cb4.html

이에 따라 [P] 4개의 원장을 제안한다.

| 원장 | 식별 키 | 무엇을 뜻하는가 | 무엇을 뜻하지 않는가 |
|---|---|---|---|
| 수요/작지 | order_id | 외생 수요·납기·수량 | 승인된 생산만의 집합이 아님 |
| 칸반/승인 | loop_id, card_id, issue_seq | 보충 또는 작업 승인과 반환 | 실제 자재 수량·트럭 예약 아님 |
| 취급 단위(HU)/물량 | HU_id 또는 quantity_allocation_id, item_id | 실물·가상 용기 수량의 현재 위치 | 기존 엔진에서 제공하지 않는 물리 로트 추적을 보장하지 않음 |
| 운송 | shipment_id, booking_id, trip_id | 예약·적재·이동·수취 사건 | 카드가 반환됐다는 뜻이 아님 |

자동차 표준 라벨은 HU 식별 및 ASN 대조에 유용하다. VDA 4994는 2023-07의 2.0판이 VDA 4902를 대체한다고 공식 페이지에 명시하며, ZF는 자체 전환 과정에서 기존 라벨을 사용하는 현장도 있음을 설명한다. [S/M] https://www.vda.de/en/news/publications/publication/vda-4994---global-transport-label-v2.0-2023-07--replaces-vda-4902- ; https://www.zf.com/site/supplierboard/de/ebusiness/digital_communication_types/zf_standard_labels/zf_standard_labels.html

VW Group 공급자 EDI 페이지는 2022-07-01부터 VDA 4939 v3.1 이상 및 VDA 4994를 요구하는 정책과 2025-03-31자 VDA 4987 ASN 가이드를 제시한다. [M] https://www.vwgroup-supply.net/one-kbp-pub/en/kbp_public/information/communication_1/elelctronic_data_interchange__edi__neu/basicpage_for_general_pages__html_30.html . 다만 당사 공장에 적용되는 계약별 예외 및 현행 전체 전문은 not found. 라벨 표준 그 자체가 카드 수나 WIP 제어를 규정하는 것은 아니다.

## 2. 산업표준·지침에서 확인되는 것과 그렇지 않은 것

| 기관·문서·연도 | 공개 확인 범위 및 접근조건 | 연구와의 연결 |
|---|---|---|
| AIAG/Odette Global MMOG/LE v6 | 공급망 관리 역량 자체 평가 도구, Full/Basic 프로파일, IATF 16949 목표와 연계. 라이선스 필요 | 공급능력·가시성·예외관리·정시 납품 체계를 감사. WIP 상한 계산 알고리즘 아님. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline ; https://www.odette.org/mmog |
| ZF 공급자 MMOG/LE 운영 지침 | v6.0 Basic 영문 제출, 등록 및 라이선스 안내 | 실무에서 평가 도구 사용의 직접 사례. https://www.zf.com/site/supplierboard/en/shipping_requirements/mmog__le/mmog_le.html |
| AIAG/Odette LK03, Key Performance Indicators for Automotive Supply Chain Management, v2.01(2020-05) | 공통 KPI 권고, 등록 후 다운로드. 공개 개요 확인 | 고객과 공급자의 평가 정의를 맞춘다. 해당 KPI의 상세 산식과 허용 오차 전문은 이번 조사에서 not found. https://www.odette.org/resources/key-performance-indicators-for-automotive-supply-chain-management |
| VDA 4994 v2.0(2023-07) | GTL 산업 권고, 공개 소개 및 ZIP 제공 | 취급단위와 ASN 연결. https://www.vda.de/en/news/publications/publication/vda-4994---global-transport-label-v2.0-2023-07--replaces-vda-4902- |
| ISO 22400-2:2014 | 제조운영관리 KPI의 산식, 요소, 시간 특성, 단위 및 적용 범위에 관한 공식 개요. 전문 접근 제한 | 공장 단위 KPI의 메타데이터 정리. 공장 간 경제/물류 KPI를 모두 이 표준의 산식으로 부를 수 없다. https://www.iso.org/standard/54497.html |
| ISO/PRF 22400-2(2026) | 2판 개발 중·승인 단계로 표시됨. 초안 소개 확인 | 최종 표준으로 선인용하지 않는다. https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/75/87563.html ; 범위 구별은 https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A22400%3A-2%3Adis%3Aed-2%3Av1%3Aen |
| VDI 3633 Blatt 1, 2014-12 | 물류·자재흐름·생산 시뮬레이션의 기초와 준비/실행/평가; 공개 초록, 전문 유료 | 기준판·실험 결과의 문서화. https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals |
| VDI 3633 Blatt 13, 2023-02 초안 | 데이터·모델·결과의 정확성과 연구 목적 적합성을 검증/확인하는 방법을 다룸. 조회 페이지가 Draft로 표시 | 데이터 수불/모델/결과를 별도로 검증하는 구조. 최종 발행판 및 상세 절차 not found. https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation |
| VDI 3633 Blatt 2, 2026-02 초안 | 시뮬레이션 의뢰/수행 요건 및 성공 측정의 문서화를 설명. Draft로 표시 | 사전등록한 판정 계약에 대한 실무 참조. https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-2-simulation-of-systems-in-materials-handling-logistics-and-production-requirements-documentation |

주의: 협회가 해당 도구를 업계 표준으로 부르는 것과 ISO 국제표준에 규정되어 있다는 것은 다르다. MMOG/LE·IATF·VDI·ISO의 전문 조항에 특정 카드 수, 안전계수, 수송차 대수가 강제된다는 근거는 not found. IEC 62264는 ISO 22400의 설비/작업 단위 문맥에서 언급되지만 독자적으로 차량 제한 CONWIP/POLCA 산정식을 정한다는 근거는 not found. SEMI·ASTM·SAE에 이 질문의 자동차 공장 간 세 Pull 방식의 수치적 WIP 상한을 정하는 직접 규정도 이번 공개 검색에서 not found. 따라서 억지로 관계없는 표준 번호를 채택 근거로 만들지 않는다.

## 3. (b) 벤더가 제공하는 계산과 결정 규칙 — 실제 구현의 차이

### 3.1 SAP PP-KAB: 계산과 운용 승인을 분리

SAP S/4HANA 2025 FPS02(2026-10)의 Kanban Calculation 문서는 컨트롤 사이클의 카드 수와 용기당 보충량 중 하나를 수요 및 입력 파라미터로 계산하며 수요 변동에 따라 정기적으로 재검토하도록 안내한다. [V] https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/49d0972a760b4646918ce9fddb034d64/d25fbd534f22b44ce10000000a174cb4.html

SAP S/4HANA 2025 FPS01(2026-02)의 Performing and Checking the Kanban Calculation 문서는 장기계획/MRP 데이터 선택, 변경 제안 생성, 계산 결과 검토 및 채택, 부하 재계산과 오류 로그를 구분한다. [V] https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/49d0972a760b4646918ce9fddb034d64/085fbd534f22b44ce10000000a174cb4.html

공개 SAP ERP 6.0 EHP8 Formulas for Kanban Calculation 페이지에서는 식이 이미지로 제공되어 정확한 식의 전 항을 텍스트로 확인하지 못했다. 따라서 SAP 식의 계수·반올림 정확 규칙은 not found. https://help.sap.com/docs/SAP_ERP/e4d7eb053c62465885b669e169116aa6/e75fbd534f22b44ce10000000a174cb4.html

TAKT 변경점 [P]: 카드 계산기와 실제 runtime 발급기를 분리한다. 예를 들어 매일의 과거 소비량과 현재 공개 계획으로 새 카드 수를 제안하되, 사전 승인된 날짜에만 버전을 바꾸고 변경 전 카드의 반환을 기다린다. 실재고나 이미 예약한 운송을 소급 삭제하지 않는다. 정적 K와 주기적으로 조정되는 K(t)를 다른 실험 팔로 둔다. SAP 자체의 실제 내부 계산 결과를 재현한다는 의미는 아니다.

### 3.2 Oracle E-Business Suite R12.2 — 빈 용기 한 개가 빠지는 모델

Oracle MRP User's Guide, Kanban Planning, EBS R12.2, 기업 작성 기술문서(개별 발행일 표기 not found). 공개 HTML에 기본 계산식이 명시된다. [V] https://docs.oracle.com/cd/E26401_01/doc.122/e48795/T478564T479304.htm

$$
(C-1)S=D A(L+SSD)
$$

- C: 카드 수 [장].
- S: 칸반 용기 수량 [개/장].
- D: 평균 일 수요 [개/근무일].
- A: 해당 공급 경로/수요처 배분 비율 [0–1], UI의 백분율을 환산.
- L: 보충 소요 [일].
- SSD: 안전재고 일수 [일].

원문은 안정적인 수요에 특히 적합하다고 설명하고, 용기 크기를 계산할 경우 MOQ와 로트 배수를 추가 고려한다. 동일 출처에서 BOM 전개, 부품 수율, 계획 비율, 계획 기간의 근무일을 이용한 평균 수요 산정도 설명한다. 수량 단위와 근무일·달력일 차이를 확인해야 한다.

TAKT에서 카드 수를 정수로 계산하는 보수적 변형 [P]은 다음과 같다(Oracle의 비공개 프로그램 반올림 규칙이라고 주장하지 않음).

$$
K_{\mathrm{O}}=\max\left(1,1+\left\lceil \frac{\widehat D A(\widehat L+SSD)}{S}\right\rceil\right).
$$

양의 수요 루프만 대상이며 비활성 루프는 별도 처리한다. C−1은 한 용기가 비어 보충을 기다릴 때 나머지 카드의 물량으로 수요를 지탱한다는 해석에 대응한다. 실제 보충이 지연될 경우 보장되는 서비스 수준은 별개다.

간단한 산술 검산 [P]: D=120개/일, A=0.5, L=0.5일, SSD=0.25일, S=10개/용기라면 보호해야 할 수량은 45개, K_O=6장. 이는 실측 범위가 아니라 단위 테스트다. 단순히 45/10을 올림한 5장을 쓰는 구현과 차이가 있다.

Oracle 예시에서 MOQ=50인데 계산값 40이면 50으로, 로트 배수 15까지 설정되면 60으로 조정된다(용기량 계산 모드). 이 예는 운송 포장 배수에 따른 비용/수량 불연속을 보여 주지만 특정 자동차 부품의 포장 기준은 아니다. Oracle는 Flow Manufacturing 라이선스가 필요함을 명시한다. 공개 문서를 읽을 수 있다는 것과 소프트웨어의 자유 이용은 다르다. 출처: 위 Oracle 가이드.

### 3.3 Microsoft Dynamics 365 SCM — fixed / scheduled / event를 구분한다

Microsoft Learn, Lean manufacturing overview 및 예제 문서(2024년 업데이트). 고정 수량 칸반, 계획 칸반, 사건 기반 칸반을 서로 다르게 운영하며 후자는 BOM·재고 최소값 등의 소스와 연결할 수 있다. 제조용과 이송용 규칙 또한 별도로 제공한다. [V] https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/lean-manufacturing-overview ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/tasks/create-fixed-quantity-kanban-rule-manufacturing ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/tasks/create-bom-line-event-kanban-rule

Microsoft Learn(2024-08-26) Add a kanban quantity calculation policy to a kanban rule에는 USMF 데모의 실제 표시 예제가 있다.

$$
K_{\mathrm{display}}=\frac{\overline D L \times 2.00}{S}+1.
$$

일반화한 가설 [P]은 K=ceil(D L(1+s)/S)+K_extra; 원문 예에서는 안전계수 s=1, 추가 카드 K_extra=1, 수요 계산의 과거·미래 창 각각 30일을 입력한다. 정확한 모든 반올림/예외 구현은 not found. 원문에 표시된 2.00 및 +1은 교육용 입력값에 대한 계산 결과이지 권장 안전계수나 산업 최적값이 아니다. [V] https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/tasks/add-kanban-quantity-calculation-policy-kanban-rule

다른 USMF 이송 예제는 리드타임 60분, 한 카드당 5개, 활성 카드 2장, 목적지 가득 찬 카드 경보 하한 1장·상한 2장이다. [V] https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/tasks/create-withdrawal-kanban-rule . 최소 재고 사건 칸반 교육 예제는 200개 미만을 보충 사건으로 사용한다. [V] https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/tasks/create-kanban-rule-minimum-stock-event

TAKT 변환 [P]: 60분=120틱, 활성 2×5=10개 승인 단위. 두 빈 용기에 대한 재보충은 2개의 활성 카드 안에서 관리하되, 도착하여 사용 가능한 재고를 늘리는 것은 실제 입고 처리 사건만 허용한다. 가득 찬 카드 수가 1 미만이면 경보일 뿐 차량 배차 또는 카드 추가 발급을 자동 보장하지 않게 한다. 동일 사용 수요에서 fixed, scheduled, BOM-event를 비교하면 단순 소비 신호와 예상 조립수요 신호의 차이를 분리할 수 있다.

### 3.4 Min–Max/VMI: 엄격한 카드 cap과는 다른 비교 후보

Bosch/SupplyOn의 Charleston 사례에서 사용되는 방식은 입고·현재고·운송 중 수량·최소/최대 수준을 함께 보고 보충량을 결정하는 VMI이다. [F/V] https://www.supplyon.com/en/customers/case-study-bosch-vendor-managed-inventory/

공급망 연구에 이 방식을 추가할 때 재고 위치(inventory position)를 다음과 같이 정의한다 [P]. 동일 물량이 미출하 승인량과 운송 중에 중복 포함되지 않아야 한다.

$$
IP_{jk}(t)=I_{jk}^{usable}(t)+X_{jk}^{inbound}(t)+Q_{jk}^{approved,not\ shipped}(t)-B_{jk}^{unfilled}(t).
$$

j: 수취처, k: 품목; 모든 항은 개. B는 현재고에서 아직 차감하지 않은 미충족·예약 수요만 포함한다. 예상 계획의 사용 범위는 따로 정한다. 실재고와 달리 IP는 음수가 될 수 있다.

$$
R_{jk}(t)=
\begin{cases}
m_{jk}\left\lceil \frac{\max(0,U_{jk}-IP_{jk}(t))}{m_{jk}}\right\rceil, & IP_{jk}(t)<L_{jk}\\
0, & \text{otherwise}.
\end{cases}
$$

L,U는 보충 하한과 목표 상한 [개], m은 최소 포장 배수 [개], R은 신규 요청량 [개]. 이것은 [P] 단순 order-up-to 규칙으로 엄격한 실물재고 상한이 아니다. Odoo 19.0의 공개 문서도 예상 재고가 하한보다 떨어지면 보충을 발생시키고 포장 배수에 따라 목표 최대값을 넘을 수 있음을 보여 준다. [V] https://www.odoo.com/documentation/19.0/applications/inventory_and_mrp/inventory/warehouses_storage/replenishment/reordering_rules.html

산술 예 [P]: IP=8, L=10, U=40, m=6이면 주문량 36, 주문 후 위치는 44. U를 절대로 넘을 수 없는 하드 cap이라고 간주하면 4개 차이가 생긴다. 실제 저장 공간을 넘길 수는 없으므로 별도의 입고 예약·물리 수용 검사가 필요하다. Odoo 18과 19 문서의 배수 예제가 반올림 방향을 다르게 설명하므로 구현 시 버전을 고정한다. 18 문서 https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/inventory/warehouses_storage/replenishment/reordering_rules.html . 실제 코드와 실행 결과를 본 연구에서 대조한 것은 아니다.

### 3.5 CONWIP: 작업 수 대신 병목 부하·겹치는 루프

Wipsim의 CONWIP 컨설팅 FAQ는 MRP가 품목과 수량을 계획하고 CONWIP가 작업장 투입을 조절하는 결합, 경로별 복수 작업, 병목 버퍼 및 무거운 작지에 여러 티켓을 배정하는 실무를 설명한다. [V] https://www.wipsim.fr/en/4-0-industry/conwip/

여기서 얻는 새 시험 후보 [P]는 병목 부하로 정규화한 티켓이다.

$$
w_o=\max(1,\lceil \widehat h_o/h_0\rceil),\quad W_\ell=\sum_{o\in active(\ell)}w_o,\quad W_\ell+w_o\le K_\ell.
$$

h_o: 미리 알려진 대표 병목의 해당 작지 표준 작업시간[틱], h_0: 1장당 표준 작업시간[틱/장], w_o: 필요한 티켓 수[장], K_l: 루프 l의 승인 한도[장]. 차량이 병목이면 표준 점유시간도 별도 차원으로 계측하되 실제 도로 대기를 미리 알고 가중치로 넣지는 않는다. 루프를 중첩할 경우 동일 작지가 공유 자원에 주는 물리 부하는 한 번만 계산한다. 카드 회수는 등록된 루프 완료 이벤트에서만 한다. 기존 보고서의 전역 CONWIP 팔을 그대로 두고 부하 기반·다중 루프 후보를 추가한다. 공식 벤더 수식이나 표준화된 양자값은 not found; 위 식은 공개 기능 설명의 자체 구현이다.

실제 운영 측면에서 새로 확인한 구체 사례는 NTN Europe Argonay의 double-loop CONWIP이다. 500개 초과의 다양한 활성 품번을 갖는 항공용 정밀 베어링 생산 현장에서 두 루프가 자원을 공유하여 큐 크기와 시각관리 임계치를 시뮬레이션으로 함께 조정했다. [F/V] https://www.wipsim.fr/en/ntn-europe-wipsim-optimization-of-flow-and-lead-times-mes-industry-4-0/ . NTN은 자동차 부품업체이기도 하지만 이 공개 사례의 대상 공장은 항공 분야라는 점이 중요하다. 최적 카드 수와 차량 제약은 공개되지 않았다.

### 3.6 POLCA: 핵심 셀의 조기 유휴를 별도로 보호하는 방식

Pascal Pollet(Sirris) & Ben Proesmans(PROVAN) (2018), Slashing lead times in Belgium with QRM & POLCA, ISE Magazine 2018-11, QRM Institute 재게시. 금속가공 하청회사 Provan은 다양한 경로·작업량 때문에 전자 POLCA를 선택했고, 인력이 부족한 핵심 용접 셀이 불필요하게 굶지 않도록 PROPOS 소프트웨어에 추가 로직을 요청했다. [F] https://qrminstitute.org/qrm-and-polca-enable-belgian-metalworking-company-to-significantly-reduce-lead-times-and-quality-defects/

또 다른 산업 사례: Nico Vandaele, Inneke Van Nieuwenhuyse, Diederik Claerhout & Rony Cremmery (2008), Load-Based POLCA: An Integrated Material Control System for Multiproduct, Multimachine Job Shops, Manufacturing & Service Operations Management 10(2), 181–197. Dana의 Spicer Off-Highway 금속가공 현장에 전자 LB-POLCA를 구현한 사례를 다룬다. 부하 기반 허용량과 일정 허가를 구분한다. 공개 초록 확인; 원문에 기초한 현장 카드 수와 성과 수치 not found. [F/FS] https://doi.org/10.1287/msom.1070.0174 ; https://pubsonline.informs.org/doi/abs/10.1287/msom.1070.0174

TAKT에서 검증할 보호 규칙 [P]은 다음과 같이 단순화한다. 이것이 PROPOS 제품의 실제 비공개 로직은 아니다.

- 정상 POLCA: 상위 계획에서 승인일이 된 작지만, 다음 셀 방향에 필요한 카드가 있을 때 투입.
- 보호 신호: 특정 핵심 공장 i에 대해 현재 실행 가능한 승인 작업의 표준시간 합 A_i(t) [틱]을 계산한다. H_i [틱]보다 낮을 경우 조기 유휴 위험 경보를 표시한다.
- 해당 경보가 있더라도 카드 발급 전 기존 정상 카드 재배분과 기한 내 반송·수취 확인으로 해결되는지 본다. 다음으로 조립 BOM의 부족 분기를 검사한다.
- 정상 카드가 없고 사전등록한 예외가 필요하면 루프별 추가 승인 E_l 이내에서 한정된 예외 카드를 발급한다. 현재 운송·공정·재고의 물리 가능성을 위반하지 않는다. 예외가 사용된 기간, 이유 및 반환을 기록한다.

$$
A_i(t)=\sum_{o\in\mathcal E_i(t)}\widehat p_{io},\qquad
risk_i(t)=\mathbf1\{A_i(t)<H_i\}.
$$

E_i는 현 시점 자재·선행작업·승인이 확인된 실행 가능 작업 집합, p_io는 i에서의 표준작업 틱. H_i의 실제 Provan 값과 유효한 범용 임계치는 not found. [P] 테스트에서는 훈련판의 관측 가능한 보충시간에 비례한 보호시간과 0(보호 없음)을 비교한다. 경보만 발생시키는 팔과 예외 카드를 발급하는 팔을 나눠 효과를 구분한다.

공장 간 POLCA에 보다 직접적인 현장 기반 연구도 존재한다. Maico Roris Severino & Moacir Godinho Filho (2019), POLCA system for supply chain management: simulation in the automotive industry, Journal of Intelligent Manufacturing 30(3), 1271–1289, 자동차 대시보드 공급자와 완성차 업체의 흐름에 POLCA/EDI/JIS 결합을 현장조사 후 모의시험으로 평가했다. [FS] 공급 유지와 재고 감소 가능성을 보고했으나 실제 배치 도입 실측이 아니다. 수치·상세 데이터 전문은 접근 제한으로 not found. https://doi.org/10.1007/s10845-017-1323-5 ; https://ideas.repec.org/a/spr/joinma/v30y2019i3d10.1007_s10845-017-1323-5

## 4. 운송능력 부족과 카드 부족을 현장에서 어떻게 다루는가

### 4.1 Bosch: 공급 승인과 운송 계획은 별도이며 계획 창도 다르다

Bosch, Supplier Logistics Manual v6.0, C/SCL-PP, April 2024, pp. 7–9, 17–18, 21, [M] 공개 원문(PDF, 주요 페이지 화면 확인): https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf

확인한 핵심은 다음과 같다. ① 칸반을 선호 방식으로 제시하지만 VMI·ROP·발주 등도 사용한다. ② 생산 및 자재 확보 승인 창은 일반적으로 각각 4주, 8주이며 그 이후는 비구속적 예상값이다. ③ TMS에 운송 요청을 사전 등록하고 합의된 마감 뒤 변경은 협의가 필요하다. ④ 해당 TMS 운용의 소량 화물(LTL/LCL) 픽업·하역 가능 창은 08:00–16:00이며 FTL/milk-run은 합의한다. ⑤ 이미 운송 중인 물량의 도착일은 일반적으로 변경하지 않는다. 별도 계약 예외가 있으므로 유럽 전체의 보편 시간 규칙은 아니다.

이로부터 [P] 8.6일짜리 TAKT의 주요 차이가 생긴다. 4주/8주 계획 자체를 한 판에서 새롭게 학습할 수 없다. 이미 확보한 자재·초기 재고·예약 운송을 초기 상태로 제공하고, 장기 수요는 계획으로만 공개할 수 있게 한다. 계획에 포함된 수요라고 해서 미래의 실제 주문 생성/운송 난수를 알게 해서는 안 된다. 카드와 TMS 예약은 다음처럼 나눈다.

$$
t^{ready}_{r}=\max(t^{card}_{r},t^{material}_{r},t^{booking}_{r}),
$$

$$
t^{depart}_{r}=\inf\{t\ge t^{ready}_{r}: F_r(t)=1,\ Dock_r(t)=1,\ Calendar_r(t)=1,\ Legal_r(t)=1\}.
$$

r은 배송 요청, 각 t는 현재 실제 사건 또는 이후 실현된 시각[틱], F는 실제 차량·적재 가능, Dock은 상차 자원 가용, Calendar는 계약 시간창, Legal은 현재 엔진 운행/휴식 제약. 이것은 사건 기록의 정의이며 의사결정 시점에 미래 t를 정확히 계산할 수 있다는 뜻이 아니다. t가 아직 실현되지 않았다면 미래 예측과 실제값을 분리한다. 카드 승인 시간과 픽업 마감 이후 예외 변경은 별도로 기록한다.

### 4.2 실제 공장 간 밀크런의 운영 구조와 관측 한계

Meyer et al. (2018), EURO Journal on Transportation and Logistics 7, 25–56, pp. 28–30, 52–53의 ProveIT 현장 시험에는 Bosch Homburg에서 전자칸반을 사용해 공급자와의 교환을 통제하고, 수개월 유효한 전술적 순회 일정에 따라 운전자가 매일 배송/수거하는 형태가 나온다. 시험 대상 순회는 각각 7곳과 2곳이었다. ZF/Geis 사례는 픽업 전날 운송 주문을 전달하고 이후 통합 계획을 만든다. 독일 내 area forwarding은 통상 계약상 2일 운송시간 사례를 설명한다. [F] https://doi.org/10.1007/s13676-017-0108-5 ; https://publikationen.bibliothek.kit.edu/1000164428/151679865

이 논문은 정시배송 요청과 실제 생산 중단 위험을 구별하여 단계별 완화 조치를 설계한다. 기사/공급자/공장 간 버퍼 가시성은 제한되므로 경로 지연의 크기만으로 긴급 운송을 판단하면 불필요한 비용이 발생할 수 있다는 관찰이다. [F/FS] 동일 출처. 시험의 일부 시뮬레이션 수치를 카드 효과로 전용하지 않는다.

[P] 따라서 기존 TAKT의 동적 순회 배차를 유지한 팔과, 별도로 고정 밀크런 창/픽업 마감만 추가한 팔을 비교한다. 공장 간 카드 방식의 순효과를 확인할 때는 차량수와 경로 선택 규칙을 함께 바꾸지 않는다. 카드가 항상 남아 있는데 배차가 불가능하면 카드 증설로 해결되지 않는다는 진단을 가능하게 한다.

### 4.3 운송 부하의 단위와 현실적인 feasibility 검사

Bosch의 운송 사전 통지는 포장별 총중량, 바깥 치수, 적재 적층 정보를 요구한다. 해당 5개 판의 실제 적재 한도는 not found. 출처: https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf

[P] 차량 v에 이미 적재된 HU 집합 L_v와 새 HU 후보 h에 대해 다음 필요조건을 확인한다.

$$
\sum_{h\in L_v}m_h\le M_v,\qquad
\sum_{h\in L_v}v_h\le V_v,\qquad
slots(L_v)\le S_v.
$$

m_h [kg], v_h [m³], M_v [kg], V_v [m³], S_v [적재 위치 또는 표준 팔레트 슬롯], slots는 포장 배치·적층 조건의 함수다. 이 조건들이 만족되어도 차량 적재 형상·중심·순서가 물리적으로 가능함을 자동 보장하지 않는다. TAKT 엔진에서 현재 지원하는 적재 차원만 실제 제약으로 사용하고 나머지는 미지원으로 남긴다.

훈련판에서 예약 가능한 차량시간에 대한 요구량을 다음 보조 진단으로 정규화한다 [P].

$$
\rho_{\mathrm{fleet}}([a,b))=
\frac{\sum_{r\in\mathcal D_{a,b}}\widehat T_r^{exclusive}}{\sum_v A_v([a,b))}.
$$

D_ab는 해당 구간에 공급 필요가 등록된 실제/공개 요청을 중복 제거해 구성; T_exclusive는 기준 배차의 번들링 가정하에서 배송 그룹이 필요로 하는 상차·이동·하역 차량 점유시간 추정[차량·틱], A_v는 가동 가능 차량시간[틱]이다. ρ>1이면 **그 점유시간 추정과 번들링 가정에서** 수요를 다 감당하지 못한다는 필요 진단이다. 더 나은 합짐이 가능하면 요구량이 변할 수 있고, ρ≤1이라도 지역·도크·시점에 따라 공급 실패가 발생할 수 있다. 현장 표준 utilization threshold로 주장하지 않는다.

정책 개선은 여유차량을 새로 만든 것으로 기록하지 않는다. 고정 밀크런 운송주기를 줄이려면 왕복시간·배차 편성·도크 또는 차량 수를 따로 바꾸는 실험이 필요하다.

## 5. (c) 수치 근거와 전이 조건

### 5.1 운영·계약 파라미터 및 제품 데모

서로 다른 단위와 의미를 한 범위로 합치지 않았다. 아래 값은 확인한 문서의 예시 또는 특정 계약·사례 조건이다.

| 출처 | 수치 | 의미와 전이 제한 |
|---|---|---|
| Bosch 공급자 매뉴얼 v6.0(2024) | 생산 확보 4주, 자재 확보 8주 | 계약상 계획/승인 창, 보충 리드타임이나 안전재고 일수가 아님. 8.6일 판보다 길다. https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf |
| 동일 매뉴얼 §4.1.3 | LTL/LCL 08–16시 | 특정 TMS 공급자 가용 창. 매일 16시간 차량 유휴라는 뜻이 아니며 달력·FTL 별도 적용. https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf |
| Meyer et al.(2018), 실제 사례 | 순회 7개·2개 사이트, 일일 순회 / 독일 area forwarding 약 2일 계약 | 일일 운송 및 지역별 통합 운송의 운영 차이; 전체 5판의 LT로 사용 불가. https://doi.org/10.1007/s13676-017-0108-5 |
| Oracle EBS R12.2, 교육 예시 | MOQ 50, 배수 15, 계산량 40 → 60 | 용기량 계산의 불연속 검산. 실제 자동차 포장 수량 not found. https://docs.oracle.com/cd/E26401_01/doc.122/e48795/T478564T479304.htm |
| Dynamics 365, USMF 이송 예시 | 60분, 5개/카드, 2장, 경보 1–2장 | 데모 데이터. 120틱으로 변환 가능한 단위 테스트. https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/tasks/create-withdrawal-kanban-rule |
| Dynamics 365, USMF 산정 예시 | s=1, 추가 1장, 과거/미래 각 30일 | 계산기의 예제일 뿐 권장 안전계수 아님. 8.6일 평가창을 수요추정창으로 그대로 사용하면 다른 조건이 된다. https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/tasks/add-kanban-quantity-calculation-policy-kanban-rule |
| Odoo 19.0 데모 | 포장 배수 6, min=10, max=40, IP=8 → 36개 주문 | 산술·버전별 구현 검산. 실물 cap을 자동 보장하지 않음. https://www.odoo.com/documentation/19.0/applications/inventory_and_mrp/inventory/warehouses_storage/replenishment/reordering_rules.html |

30초/틱의 달력시간 변환은 1시간=120틱, 1달력일=2,880틱이다 [P 산술]. 단, ERP의 일 단위가 근무일일 수 있고 운송 달력·작업교대와 다르므로 D와 L의 분모를 같은 시계로 통일한다. 특정 회사의 운영 일수를 달력 틱으로 무조건 환산하지 않는다.

### 5.2 실제 도입 및 현장 기반 수치

다음은 서로 다른 조건의 도입 결과다. 전후 비교, 판매자 홍보 또는 모의시험을 무작위 비교 실험과 혼동하지 않는다. 모든 사례에서 제한된 차량 수를 독립 요인으로 통제한 효과는 not found.

| 현장/출처 | 보고된 수치 및 방식 | 해석·제약 |
|---|---|---|
| Bosch Charleston, SupplyOn 고객 사례(게시 연도 not found; 2003년 시작·2005년 내부 연구 언급) [F/V] | 공급자 완제품 1–3일 확보, 주 단위에서 일 단위 출하로 전환; 2,000개 초과 품번/175 공급자. 담당자는 일일 재고 30% 감소, premium freight 70% 초과 감소라고 보고. | VMI/WebEDI와 물류 계획 통합의 효과이며 엄격 칸반 cap만의 효과 아님. 원시 재고·비용 분모·비교군 not found. https://www.supplyon.com/en/customers/case-study-bosch-vendor-managed-inventory/ |
| Leonardo, Sereno, da Silva, Sampaio, Massote & Simões(2017), Journal of Manufacturing Technology Management 28(6), 714–736 [F] | 밸브 제어 전기기계 부품 MTO 현장의 하이브리드 Kanban-CONWIP 도입, 재고회전율 38% 증가 및 사이클시간 감소 보고. | 실제 전후 실험이라고 명시하나 단일 사례. 절대 회전율·상류 starvation·수송 제약 수치 not found. 공개 초록 확인. https://doi.org/10.1108/JMTM-03-2016-0043 ; https://www.sciencedirect.com/science/article/pii/S1741038X17000530 |
| Wipsim/NTN Europe, 2024-06-13 [F/V] | double-loop CONWIP, 구면 롤러 루프 리드타임 3개월 내 절반; 조립 라인 OTD 100%라고 보고. | 항공용 베어링 현장의 시각관리·공유자원 큐 재설계 포함. OTD 기간/분모와 카드 수 not found. 자동차 도로 운송 사례가 아님. https://www.wipsim.fr/en/ntn-europe-wipsim-optimization-of-flow-and-lead-times-mes-industry-4-0/ |
| Wipsim/AGCEI, 2024-10-24 [F/V] | 변압기 MTO/소량생산, 6개월 내 서비스율 60% → 90% | CONWIP+경로 작업 개선+SmartWip의 결합. 개별 효과나 차량 운행 제약 없음. https://www.wipsim.fr/en/agcei-planification-pilotage-atelier-conwip/ |
| Pollet & Proesmans(2018), ISE Magazine [F] | 난로당 130부품, 기존 배치 60, 초기 레이저부터 검사까지 약 4주. 도입 후 핵심 셀의 유휴를 막는 기능 추가. | 다품종 금속가공 조립 흐름의 운영 실증. 핵심 셀 보호가 없을 때의 비교군·실제 임계치 not found. https://qrminstitute.org/qrm-and-polca-enable-belgian-metalworking-company-to-significantly-reduce-lead-times-and-quality-defects/ |
| Severino & Godinho Filho(2019), Journal of Intelligent Manufacturing 30(3), 1271–1289 [FS] | 자동차 대시보드 공급자 POLCA/EDI/JIS, 공급 유지 및 재고 감소 가능성 | 현장 기반 시뮬레이션; 실제 도입 전후 카드·재고·효과 크기 not found. https://doi.org/10.1007/s10845-017-1323-5 |
| Güngörer(2010), Middle East Technical University 석사논문, A conwip application in an electronics company [F] | 전자제품 회사 파일럿 라인에서 처리율을 유지하며 WIP를 유의하게 낮췄다고 보고 | 공개 대학 저장소 초록 확인; 수치 효과와 통계 표를 직접 확인하지 못해 not found. https://open.metu.edu.tr/handle/11511/19419 |

이 사례들 중 가장 직접적인 자동차 인바운드 근거는 Bosch Charleston과 Meyer et al.의 Homburg/ZF/Geis 사례다. 첫째는 보충·운송 통합의 도입 사례이고 둘째는 실제 물류 구조·관측/예외 관리 근거다. 둘 모두 순수 cap 효과의 통제된 비교는 아니다. 나머지 현장 사례는 제어 방법의 구현 가능성 또는 공장 내 합류·병목 보호의 근거로만 사용한다.

### 5.3 왜 현장 성공 수치를 우리 실험의 목표치로 옮기지 않는가

회전율, WIP, 리드타임, OTD, 정시율, 총비용은 다른 지표다. 예를 들어 AGCEI의 60%→90%는 공개된 서비스율 기준 +30%p의 산술 차이이며 우리의 정시 작지 비율 +30%p를 보장하지 않는다. Wipsim NTN 사례의 100% OTD도 고객 작지 전체 분모인지 조립 라인 납품 묶음 기준인지 not found. (출처 위 사례 URL.) 실무 사례의 기간은 수개월 이상이며, TAKT는 24,780틱이라는 종료형 판이므로 초기 재고 및 미완료 작지의 영향을 더 명시적으로 처리해야 한다 [P, 프로젝트 제공 정보].

실제 카드 수/안전재고는 반복 수요, 조달 거리, 공급자 MOQ, HU 용량, 캘린더, SKU 수, 수요·운송 변동, 생산/도크 이용률, 공정별 배치량, 조립 BOM 구조 및 보충 루프 정의를 일치시킨 뒤 검증한다. 근거: PFEP https://www.lean.org/lexicon-terms/plan-for-every-part/ ; Oracle R12.2 https://docs.oracle.com/cd/E26401_01/doc.122/e48795/T478564T479304.htm ; Bosch https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf . 모든 적용 조건에 일치하는 5개 판 실측 분포, 공통 최적 α, POLCA 예외율, CONWIP 티켓 수, 차량 용량 대비 최적 WIP 비율은 not found.

## 6. (d) 공개 데이터·제품·재현 가능한 검산 자료

기존 일반 조사본의 simulatte, Stockpyl 등은 중복 나열하지 않는다. 이번에는 현업 소프트웨어 동작과 데이터 계약을 검산할 수 있는 추가 자원만 정리한다.

| 자원 | 접근 조건 및 실제 내용 | 활용 및 한계 |
|---|---|---|
| Oracle EBS R12.2 Kanban Planning | 공개 HTML, 실제 기능은 Flow Manufacturing 라이선스 | 식과 MOQ/배수, 계획 수요 전개 검산. 운영 코드/생산 로그 아님. https://docs.oracle.com/cd/E26401_01/doc.122/e48795/T478564T479304.htm |
| Dynamics 365 USMF 예제 | 공개 설명 문서(로그인 요구 안내가 표시될 수 있음), 제품 실행 환경은 별도 | 이송 카드 2장×5개, 60분, 경보 예제를 단위 테스트로 사용. 실제 USMF 전체 데이터와 재배포 허가 not found. https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/tasks/create-withdrawal-kanban-rule |
| SAP PP-KAB | 공개 기능 소개, 상용 실행 환경 | 변경 제안/채택 단계와 확인량 관리. SAP의 전체 공식/실행 벤치마크 not found. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/49d0972a760b4646918ce9fddb034d64/d25fbd534f22b44ce10000000a174cb4.html |
| Odoo Community 19.0 | 공개 코드; 저장소 LICENSE에서 GNU LGPL v3 확인(동봉 구성요소는 개별 조건 확인) | Min–Max 보충 규칙의 구현 비교. 공장 간 CONWIP/POLCA 구현으로 간주하지 않음. https://github.com/odoo/odoo/blob/19.0/LICENSE ; https://github.com/odoo/odoo/blob/19.0/addons/stock/models/stock_orderpoint.py ; https://www.odoo.com/documentation/19.0/applications/inventory_and_mrp/inventory/warehouses_storage/replenishment/reordering_rules.html |
| Odette JM01/02/03/05, OT10 | 카탈로그 공개, 구현 가이드 등록/로그인 후 무료 다운로드 안내. 상업 데이터 재배포 허가와는 별개 | 시점·메시지 테스트 자료 설계. 실제 다단계 운송 이력 아님. https://www.odette.org/resources/digital-messaging |
| Bosch Supplier Logistics Manual | 회사 공식 공개 PDF, 문서 열람 가능 | 출하/픽업/도크/승인 계약의 모형. 실제 공급자의 수요·재고·운송 원장 제공하지 않음. https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf |
| ProveIT 현장 사례 | 대학 저장소 공개 논문; 현장 원시데이터와 재사용 라이선스 확인 not found | 7/2곳 밀크런 구조, 일정·지연·관측의 벤치마크 설계 참고. 전체 원시 로그를 얻었다고 주장하지 않음. https://publikationen.bibliothek.kit.edu/1000164428/151679865 |
| WipSim/SmartWip 및 PROPOS | 컨설팅/상용 솔루션의 공개 소개와 고객 사례. 공개 소스코드 및 실행 라이선스 조건 not found | 다중 루프·작업량 티켓·병목 보호의 요구사항 참고. 내부 알고리즘을 복제한 것으로 표시하지 않음. https://www.wipsim.fr/en/4-0-industry/conwip/ ; https://qrminstitute.org/qrm-and-polca-enable-belgian-metalworking-company-to-significantly-reduce-lead-times-and-quality-defects/ |

직접 사용할 수 있는 완성차 5개 네트워크의 실제 PFEP, EDI 로그, 카드 발급·반환 로그, 차량·도크 이력, 작지 납기를 일대일 연결한 공개 데이터셋: not found. 독립 오픈소스의 전자 POLCA 완제품과 공장 간 운송 제약이 결합된 인증 벤치마크: not found. 위 자원으로 계산·사건 의미를 테스트하는 것은 가능하지만 상용 구현과의 완전한 동등성이나 실제 BMW/Škoda/Toyota/Hyundai의 운용을 입증하는 것은 아니다.

## 7. (e) TAKT에서 실행할 실무형 검증안

이 절은 기존 일반 조사본의 공통 짝 비교·WIP cap sweep을 대체하지 않고, 그 실험에 추가하는 현장 요인 검증이다. 사용자가 제공한 프로젝트 브리프(00-PROJECT-BRIEF.md, 2026-11-28; 공개 URL 없음) 및 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q134/webgpt.md 를 내부 전제로 한다. Leipzig 24,780틱, 30초/틱, 29대 기준 등은 내부 조건으로 외부 사례에서 얻은 숫자가 아니다. 정확한 현행 소스코드와 실행 로그는 이번 작업에서 확인하지 않았다. 아래 설정값은 모두 [P], 새 채택 계약의 확정값이 아니다.

### 7.1 현장 관점의 가설

H1: 품목별 보충 신호와 계획 수요를 함께 사용하는 방식은 전역 cap만 사용하는 방식에 비해 조립의 부족 분기에 공급을 집중할 수 있다. 단, 예약·운송 여유가 충분해야 한다. 근거 동기: Bosch 복수 보충 방식 및 SupplyOn 사례 https://www.supplyon.com/en/customers/case-study-bosch-vendor-managed-inventory/

H2: 병목의 부하 기반 티켓 및 다중 루프는 서로 다른 크기의 작지를 단순 개수로 세는 전역 CONWIP보다 병목 조기 유휴를 줄일 수 있다. 반면 공유 차량에서 편중이 커지면 반대 결과도 가능하다. 근거 동기: https://www.wipsim.fr/en/4-0-industry/conwip/ ; https://www.wipsim.fr/en/ntn-europe-wipsim-optimization-of-flow-and-lead-times-mes-industry-4-0/

H3: 핵심 셀 보호는 엄격 POLCA의 조기 유휴를 줄일 수 있지만, 부족하지 않은 품목의 선행 생산이나 특송을 증가시키면 총비용이 악화될 수 있다. 근거 동기: https://qrminstitute.org/qrm-and-polca-enable-belgian-metalworking-company-to-significantly-reduce-lead-times-and-quality-defects/

H4: 차량 수와 일일 서비스 일정이 고정되면 소비 기반 칸반의 짧은 신호 주기만으로는 실제 보충시간을 줄일 수 없다. 대기 감소/배송 재배분이 가능하면 개선할 수 있다. 근거 동기: Meyer et al.(2018), https://doi.org/10.1007/s13676-017-0108-5 . 모든 가설은 아직 미검증이다.

### 7.2 실험 팔과 대조군

| ID | 바꾸는 것 | 고정/분리해야 할 것 |
|---|---|---|
| B0 | 현재 봉인 기준판 | 비용·배차·생산·초기상태 보존 |
| B0-log | 현장형 이벤트 및 이유 로그만 추가 | B0와 상태/비용 결과 정확 일치 |
| C0 / P0 | 기존 일반 조사본의 전역 CONWIP / 엄격 POLCA | 같은 상위 계획, 배차, 물리 제약 |
| K-O | Oracle형 고정 칸반 계산 초기화 | 소비 발급/반환 시점과 용기량 고정 |
| K-D | Dynamics형 고정 칸반, 동일 수요/시간 입력 | 카드 산정의 추가 안전수량 차이만 비교 |
| K-evt | BOM/최소재고 사건 기반 보충 | 이 방식은 fixed와 WIP 경계가 다름. 새 요청 중복 방지 |
| V | 품목·수취지별 Min–Max/VMI | 카드 무제한이라는 뜻 아님; IP 수불과 물리 한도 유지 |
| C-load | C0의 티켓 단위를 병목 부하로 정규화 | 대표 병목과 표준시간을 훈련에서 잠금 |
| C-multi | C-load를 공급 분기 또는 병목 중심 다중 루프로 분리 | 공동 차량/도크를 같은 자원으로 유지 |
| P-protect | P0+핵심 셀 조기 유휴 경보 및 제한 예외 | 경보만 있는 팔과 예외 승인 팔 구별 |
| T-calendar | B0에 합의된 픽업/도크 창 추가 | 모든 보충 팔의 공통 비교축으로 적용 |
| T-message | B0 또는 같은 정책의 메시지 관측 모드 | 미래 정보 차단. 명목 동일 상태의 전지적 정책과 분리 |

한번에 전 조합을 완전 교차하면 비효율적이므로, 1차로 B0-log와 벤더 계산·예외 규칙의 단위 테스트, 2차로 정상 차량에서 각 후보의 cap·비용 frontier, 3차로 차량/달력/관측 스트레스와의 상호작용을 검사한다. 기존 후보와 새 후보의 파라미터 자유도를 맞춘다. 예를 들어 같은 실현 WIP 또는 같은 초기 승인 물량 수준의 교차 비교도 제공하여 단순히 안전재고를 더 줬기 때문에 좋아지는 효과를 분리한다.

### 7.3 구체적 재현 계획과 선택 규칙

- 기본 훈련·보류판 분할과 시드 집합은 기존 Q134 일반 조사본과 호환되게 한다. 튜닝: Leipzig/Regensburg 및 Mlada Boleslav, 134001–134015. 보류: Mikawa, 134101–134130; Asan과 Spartanburg는 추가 독립 확인. 과거 이 판에서 이미 동일 방법을 최적화했다면 새로운 시나리오를 사전 봉인해야 한다.
- 공통 차량 수 F0, floor(0.8 F0), ceil(1.2 F0), 최소 1대. Leipzig의 F0=29면 23,29,35대. 이는 실험 설정이고 실제 회사의 차량 대수는 아니다. 법정 휴식·물리 제약 및 기존 비용률은 그대로 둔다.
- 훈련판에서 실제 보충신호→사용 가능 입고의 LT를 품목별로 구한다. 완료 요청만 보면 검열되므로 종료 미완료 요청 수와 현재 연령을 같이 보고한다. 표본 부족이면 별도 warm history나 더 긴 훈련판으로 보충하고, held-out 실제 미래 LT로 초기 상한을 맞추지 않는다.
- 카드 초기값의 배수: 0.5, 0.75, 1, 1.25, 1.5, 2, 비활성. Oracle형 추가 1장, Dynamics형 추가 안전수량은 각각 명시; 해당 제품의 데모 s=1을 기본 채택하지 않고 동일 후보군의 민감도로만 시험한다. SSD와 s를 함께 늘려 이중 안전수량을 만들지 않도록 기록한다.
- Min–Max V는 cap 단위 대신 보충 하한/상한을 같은 PFEP 소비율·보호시간으로 초기화한다. [P] L=ceil(D×보호시간), U=L+1회 표준 보충량; 범위 비교 시 U/L만 조절하되 실제 카드 cap과 같다고 부르지 않는다. D는 동일 기간/단위의 사전 추정값. MOQ 및 배수 동일.
- P-protect: 핵심 셀은 훈련판의 조립 정지에 연결된 중요 분기/실제 병목 기록으로 결정. 안전 카드 한도 0, 1 또는 일반 조사본의 사전등록 후보만 사용. 전역 고정 '상위 N개'나 보류판 결과를 이용해 대상을 결정하지 않는다.
- 고정 운송 창: 기본판 원래 시간창을 우선 사용. 새 실험에서 예시 LTL 08:00–16:00을 합성 스트레스 조건으로만 적용. 해당 판 계약 자료가 없으면 실제 조건 재현이라고 부르지 않는다. 일정 스냅샷 해시와 예약 마감 값을 로그에 포함한다.
- 정보 스트레스: 관측 지연 없음과 120틱(1시간) 지연을 비교; 이 숫자는 연구자가 만든 스트레스 값이지 실측 범위가 아니다. 원래 엔진이 비동기 메시지를 지원하지 않으면 synthetic delivery queue를 구현할 때 기존 물리 이벤트는 건드리지 않는다.
- 모든 팔의 평가 기간, 외생 수요, 수요 정보 공개 시점, 초기 물량, 초기 차량 상태, 현재 배차 우선순위, 시드 스트림을 동일하게 유지. 보류판에서 비용/OTIF를 보고 K 또는 예외 범위를 다시 조절하면 보류판 자격이 사라진다.

사전등록 결과에는 코드 SHA, 판 설정과 초기 스냅샷 해시, 품목별 PFEP·캘린더 버전, 카드 모델/반올림·상태기계 버전, 예외 조건, 시드, 비교 후보, 원장/분석 스크립트 및 판정 계약을 포함한다. 검증 목표·데이터·모델·실험·결과의 분리라는 VDI 방향을 참조하지만 위 계획 자체는 VDI 인증 절차가 아니다. https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation

### 7.4 현장식 원인 계측: 재료가 없어서 굶었나, 카드 때문에 굶었나

일일 운영 화면에서 공장/품목/루프별 현재 사용가능 재고, 승인된 미출고, 운송 중, 카드 회수 지연, 출발 예약, ETA, 부족 시각, 경보 이유 및 예외 승인 기록을 같은 시각 기준으로 보여 준다 [P]. 실제 현장의 물류정보 연결 동기: https://www.odette.org/process/delivery ; https://www.supplyon.com/en/customers/case-study-bosch-vendor-managed-inventory/

상태 판정 우선순위를 미리 고정한다. 아래 지표는 엔진의 실제 이벤트에서 산출하며 여러 원인이 중복되면 원인 플래그와 상호배타 주원인을 각각 기록한다.

| 이유 | 운영적 정의와 분모 |
|---|---|
| 재료 부족 유휴 | 수요 존재·라인 가용 틱 중 필수 BOM 부족으로 시작 불가한 틱 / 수요 존재·라인 가용 틱 |
| 제어 유휴 | 외생적으로 적격인 작업·라인 가용·실물 충분한 틱 중 카드/승인만으로 시작 불가 / 그 적격 틱 |
| 예약 대기 | 승인되고 출고 가능한 배송이 있으나 운송 시간창/예약 마감 때문에 배차 불가한 틱 / 그 적격 배송 대기 틱 |
| 차량 부족 | 위 배송이 일정상 출발 가능하나 가용차량·적재·운행 휴식 조건 때문에 불가 / 출발 적격 배송 대기 틱 |
| 도크 대기 | 차량 도착부터 서비스 시작까지의 경과 틱, 평균·분위수; 상차/하차 구분 |
| 메시지 지연 | observed_tick−event_tick [틱]; 메시지 종류별 |
| 반복 오류 | 중복 발급, 이미 반환된 카드의 재반환, ASN과 수취 수량 불일치 / 해당 메시지 또는 카드 사건 수 |
| 특수 운송 | 예외 배송 건수, 실제 추가 차량시간·연료 등 현재 원장에 존재하는 비용; 미모델링 계약 수수료는 별도 미측정 |

특히 승인 전 외생 수요를 삭제하지 않는다. 제어 유휴를 기존 자재부족 정지 비용에 임의로 더하지 않고, 비용 외 별도 진단 지표로 기록한다. 제조운영 KPI와 자동차 공급자 KPI를 다른 정의로 관리하는 근거: https://www.iso.org/standard/54497.html ; https://www.odette.org/resources/key-performance-indicators-for-automotive-supply-chain-management

공급자 성과 지표도 보조로 만든다 [P]. 예를 들어 납품별 목표 수량 q_r, 계약상 허용 시간창 [a_r,b_r], 실제 사용 가능 입고량 Q_r^{acc}(b_r)를 사용하여

$$
DeliveryIF_r=\mathbf1\{Q_r^{acc}(b_r)\ge q_r\},
\qquad DeliveryOT_r=\mathbf1\{\text{계약의 입고시각 조건 충족}\}.
$$

$$
DeliveryOTIF=\frac{\sum_{r\in\mathcal R_H} DeliveryOT_r\,DeliveryIF_r}{|\mathcal R_H|}.
$$

R_H는 같은 평가 기간에 납기가 속하는 배송 요구 집합. 미완료는 실패로 포함한다. 이 식은 공급자 운영 보조지표의 제안이며 LK03 전문의 공식 정의를 확인하지 못했으므로 Odette 표준 산식이라 부르지 않는다. 부분 납품 허용, 조기 납품 허용, 계약 창, 수량 허용오차는 실제 계약별로 명시한다. 사용자 제공 작지 정시율을 이 배송 OTIF로 교체하지 않는다.

### 7.5 종료형 비용과 채택 조건

우리 시스템에서 H까지 완료한 작지만 지각비용을 내므로 cap으로 미완료 작지를 늘린 정책이 장부상 유리해질 수 있다. 이는 제공된 장부의 정의에서 직접 도출된다. 원래 장부와 작지 코호트를 그대로 유지하고 일반 보고서의 공통 누적 지각비용 보정도 적용한다. [P] H 종료까지 실제로 발생한 지각만 비교한다. 과거부터 미결인 작지의 시작 이전 채무는 차감한다.

$$
C^{late}_{closed}=\sum_{o:C_o\le H}q_ou_o(C_o-d_o)^+,
$$

$$
C^{late}_{window}=\sum_{o:r_o\le H}q_ou_o\big[(\min(C_o,H)-d_o)^+-(\max(r_o,0)-d_o)^+\big].
$$

위 두 번째 식은 공개 이후/창 시작 이후 지각만 계상하는 버전이며 초기 납기·release 조건을 확인해 공통 적용한다. C_o=∞인 열린 작지는 min(C_o,H)=H, q_o [개], u_o [비용/(개·틱)], d_o,r_o,H [틱], x^+=max(x,0). 입력의 release≤min(C,H) 전제, r_o는 제어 승인 시간이 아니라 외생 공개시각. 정상적으로 r_o≤d_o이면 창 시작 전 채무 외 차이가 없다. 기존 기준의 정확한 초기 채무 처리에 맞추어 잠근다.

$$
C^*=C_{\rm ledger}-C^{late}_{closed}+C^{late}_{window}.
$$

기존 장부가 창 시작 전 누적 지각을 별도 기록했다면 교체 범위를 일치시켜야 한다. 이는 새 비용 절감 행동이 아니라 모든 팔에 동일 적용하는 비교 보정이다. 사용자 정의 OTIF는 종료까지 납기가 속한 외생 작지 중 납기에 맞춰 완료한 비율이고, 미승인·미완료 작지 모두 분모에 남긴다. 분모 0은 NA. 종료 직전 미완료 수량과 지각 연령도 제공한다. 조립·상류의 유휴 원인 및 비용을 분리하고 특수 운송 비용이 장부에 없으면 미측정으로 표시한다.

짝 시드 s마다 [P] 다음 차이를 기록한다.

$$
\Delta_s^C=100(C_s^{*,arm}-C_s^{*,B0})/C_s^{*,B0},\quad
\Delta_s^O=100(OTIF_s^{arm}-OTIF_s^{B0}).
$$

비용 차이 [%], 정시율 차이 [%p]. 기준 비용 0은 절대 차이. 일반 보고서의 독립 짝 차이 평균과 95% 구간을 그대로 활용한다. 새로운 후보가 많으므로 훈련에서 각 방식의 단일 후보 또는 사전등록된 비교만 확증 단계에 올린다. 기존 판정 계약이 우선이고 그것을 확보하지 못하면 기존 보고서가 제안한 임시 계약(비용차이 상한 ≤0%, OTIF 차이 하한 ≥−1%p, 신규 법규 위반·교착 0)을 연구용으로만 사용한다. 비용 우위는 상한 <0%, 경계 교차는 보류다. 이 수치는 산업표준이 아니며 사용자 승인/기존 계약 확인이 필요하다.

### 7.6 어떤 결과라면 실패인가

| 후보 가설 | 반증/채택 실패 조건 |
|---|---|
| 품목별 fixed kanban이 균형을 개선 | 고정 차량, 동일 초기 물량과 비교한 held-out에서 조립 정지 또는 overdue-open가 늘고 승인 제어 유휴가 악화하며 비용/OTIF 계약 실패. 같은 카드 수라도 보충 지연으로 부족하다면 고정 카드 설정의 유효 범위 실패 |
| VMI 또는 BOM-event가 카드보다 유연 | 실제 부족 BOM/완성 키트가 개선되지 않고 더 많은 재고·특수 운송·비용만 발생. 중복 요청으로 IP가 부풀려지면 구현 오류로 재시험 |
| 부하 기반 다중 CONWIP가 단순 전역 cap보다 병목 보호 | 병목의 실행 가능 작업량이 감소하거나 공유 차량을 한 루프가 점유해 다른 분기가 굶고, 보류판 계약 실패. 부하 가중치가 수요정보를 앞서 보지 않는지 검사 |
| POLCA 보호 예외가 조기 유휴를 줄임 | 안전 카드가 사실상 무한 발급되거나 반환되지 않음, 조기 유휴 감소가 없거나 조립 서비스 악화, 신규 교착, 또는 장부 보정 후 비용 이점 없음 |
| 물류 제약과의 공존 | 실제 차량/도크/캘린더 위반 또는 새 법규 위반 1건 이상이면 해당 구현 기각. 차량이 부족한 조건에서 서비스율 급락이면 적용 가능 용량 범위를 제한 |
| 관측 제약에 대한 견고성 | 전지적 관측 팔에서만 성공하고 실제 메시지 시점 팔에서 실패하면 현장 적용 주장 기각. 다만 이상적 상한 성능은 별도 보고 |
| 경제 효과 | 종료 미완료를 0원 처리한 기존 장부에서만 이득이면 비용 개선 주장 기각 |

신규 제어 유휴가 일부 늘더라도 조립 성능과 총비용이 개선되고 판정 계약을 충족하면 상류 비병목의 국소 가동률 하락만으로 기각하지 않는다. 반대로 병목/조립이 굶으면 단순한 평균 WIP 감소를 성공으로 보지 않는다. 이것이 Q134 질문에 대한 실무적인 판단 규칙이다.

### 7.7 실무 동작 단위 테스트 — 새 자료에서 얻은 검산 벡터

| 테스트 | 입력 | 기대 동작 |
|---|---|---|
| Oracle 기본 산식 | D=120, A=.5, L=.5, SSD=.25, S=10 | 본 보고서 보수적 반올림 K=6, 단위 동일 확인 |
| Oracle MOQ/배수 | 원계산 용기량 40, MOQ 50, 배수 15 | 용기량 60, 카드 수 산정 모드와 구별 |
| Dynamics 이송 | 2장, 각 5개, 60분 | 카드별 요청/반환 중복 불가, 120틱 시간 단위 변환, 경보와 발급 분리 |
| Odoo식 Min–Max | IP=8, L=10, U=40, m=6 | 36개 주문; IP=44. 실물 보관 cap과 별도 |
| 이벤트 재전송 | 동일 call-off id/version 두 번 | 수요/카드 한 번만 승인 |
| 콜오프 수정 | 수량 10의 요청이 출하 전 6으로 개정 | 새 주문 16으로 증가하지 않음. 이미 출발한 수량은 강제로 삭제하지 않음 |
| ASN 수취차이 | 출하 통지 5, 실제 수취 4 | 현물재고 4 증가, 1의 차이 및 예외 기록 |
| 차량 가용성 | 정상 카드 존재, 차량 가용 0 | 출하하지 않으며 카드 부족이 아닌 차량 대기 기록 |
| 시간창 | 픽업 계약 08–16, 현재 창 밖 | 별도 예외 없이 픽업 시작 불가 |
| 병목 보호 | 정상 카드 부족, 핵심 셀 위험, 예외 한도 1 | 허용 조건이 모두 맞으면 예외 최대 1장, 물리 불가능이면 0장 |
| 보류판 정보 | 현재 관측까지 동일하고 이후 난수만 다름 | 현재 정책의 결정과 카드 수 동일 |
| 종료 미결 | H>d, 미완료, 외생 공개 r≤d | 원래 지각비용 0, 누적 보정 q×u×(H−d) (d≥0인 예) |

Oracle 예제: https://docs.oracle.com/cd/E26401_01/doc.122/e48795/T478564T479304.htm ; Dynamics: https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/tasks/create-withdrawal-kanban-rule ; Odoo: https://www.odoo.com/documentation/19.0/applications/inventory_and_mrp/inventory/warehouses_storage/replenishment/reordering_rules.html ; 메시지 및 운송 동작의 근거: https://www.odette.org/process/ordering ; https://www.odette.org/process/delivery ; https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf . 수치와 기대 결과 중 실제 문서 예시 아닌 부분은 모두 자체 테스트 설정이다. 기존 일반 보고서의 물량·카드 보존, 합류 BOM, 미래정보 금지, 비활성 동일성 테스트를 함께 사용한다.

## 8. 실무와 학술 방법 사이의 간극 및 불확실성

| 학술 모형에서 흔히 단순화하는 항목(기존 조사본 대비) | 이번 현장 자료가 보여 준 차이 | TAKT에 미치는 영향 |
|---|---|---|
| 동일한 작업 크기/고정 카드 | Wipsim 및 전자 POLCA 사례의 작업량별 승인 | 병목 표준시간 기반 티켓의 독립 시험 |
| 동일한 모든 수요 신호 | ERP에서 계획·고정·BOM/재고 사건 방식이 구별됨 | 보충 신호와 전역 작지 승인 분리 |
| 모든 작업장/차량 상태의 즉시 가시성 | ProveIT 실사례의 상대 버퍼·운송 진행 정보 제한 | observed_tick 및 정보 지연 실험 |
| 연속적이고 가역적인 운송 결정 | Bosch의 픽업 예약, 변경 마감과 이미 출발한 물량 관리 | 카드 승인과 TMS 예약을 분리 |
| 균일 SKU·한 가지 보충 방식 | PFEP 및 Bosch 계약별 보충 방식 | 품목/수취처/운송 경로별 프로파일 |
| 최적 평균 WIP 또는 리드타임 | KPI·계약 적합성·납품 신뢰성·예외 감사 | 서비스, 정지, 비용과 제어 유휴 동시 평가 |

각 행의 근거는 각각 https://www.wipsim.fr/en/4-0-industry/conwip/ ; https://qrminstitute.org/qrm-and-polca-enable-belgian-metalworking-company-to-significantly-reduce-lead-times-and-quality-defects/ ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/lean-manufacturing-overview ; https://doi.org/10.1007/s13676-017-0108-5 ; https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf ; https://www.lean.org/lexicon-terms/plan-for-every-part/ ; https://www.odette.org/process/planning-and-performance . 이는 기존 보고서의 추상화와 이번 사례를 비교한 것이며 모든 학술 연구가 이러한 현실 요소를 누락한다는 주장이 아니다.

이번 조사로 확실해진 것은 이러한 운영 구성요소의 존재다. **특정 방법의 비용 절감률이나 범용 안전계수는 확립되지 않았다.** vendor-reported 성공 사례에는 선택 편향이 있을 수 있고 전후에 계획 도구, 조직, 배치 및 흐름을 함께 바꿔 카드 제어만의 기여를 분리할 수 없다. 병목 보호를 포함한 POLCA 도입은 실제 운영에서 starvation을 문제로 인식한다는 직접 근거지만, 제어 유휴 증가율 및 보호 로직 없는 반사실 데이터는 not found.

검색은 독일 자동차 공급자 지침, 국제 자동차 협회 메시지, 일본식 PFEP와 북미 Bosch 사례, 유럽 산업 시뮬레이션/소프트웨어 및 공개 실무 사례에 집중했다. 모든 표준의 유료/등록 후 전문까지 검토한 것은 아니다. SAP의 일부 페이지는 텍스트 재열람이 되지 않았고, ASCM 사례 페이지 403 및 VW EDI 일부 페이지 재열람 cache miss, Odoo 19 문서 재열람 timeout, ProveIT PDF 페이지 스크린샷 cache miss가 발생했다. 관련 주장에는 확보된 공식 검색 문서 본문 또는 읽은 추출 원문만 사용하고 확인 못한 수치·규칙은 not found로 표기했다. Bosch PDF는 본문과 관련 페이지 화면을 확인했다. Leonardo et al. 및 Severino/Godinho Filho 사례 등 전문 접근이 불가능한 논문은 공개 초록 수준으로 구별했다. 5개 공장 자체 실제 운영 데이터나 TAKT 실행 결과를 새로 확보한 것은 아니다.

결론적으로 먼저 현장형 보충/운송 원장과 사전 관측 정보의 검증을 통과시키고, 기존 cap 실험 위에 벤더 방식의 보충 계산과 병목 보호를 별도 팔로 추가한다. 현장 사례의 도입 효과를 그대로 기대 절감률로 설정하지 않는다.

## 9. 이 시각이 우리 경우에 바꾸는 것 → 근거

| 우리 경우의 변경 권고 | 근거 URL |
|---|---|
| 전역 상한만 시험하지 말고 품목·공급자·수취처별 PFEP 및 보충 규칙을 설정 | https://www.lean.org/lexicon-terms/plan-for-every-part/ ; https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf |
| 카드와 용기량 산정 시 Oracle의 C−1, Dynamics의 추가 안전량, 포장/배수의 차이를 후보로 검산 | https://docs.oracle.com/cd/E26401_01/doc.122/e48795/T478564T479304.htm ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/tasks/add-kanban-quantity-calculation-policy-kanban-rule |
| 고정 칸반과 BOM-event, Min–Max/VMI를 구분해 비교 | https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/lean-manufacturing-overview ; https://www.supplyon.com/en/customers/case-study-bosch-vendor-managed-inventory/ |
| CONWIP의 병목 부하 기반 티켓·다중 루프 및 공유 운송능력을 따로 평가 | https://www.wipsim.fr/en/4-0-industry/conwip/ ; https://www.wipsim.fr/en/ntn-europe-wipsim-optimization-of-flow-and-lead-times-mes-industry-4-0/ |
| POLCA의 핵심 셀 굶김 경보와 유한 예외 승인 팔 추가 | https://qrminstitute.org/qrm-and-polca-enable-belgian-metalworking-company-to-significantly-reduce-lead-times-and-quality-defects/ ; https://doi.org/10.1287/msom.1070.0174 |
| 픽업 예약, 시간창, ASN/실입고, 관측 지연을 분리하고 동일 차량으로 검증 | https://www.odette.org/process/delivery ; https://doi.org/10.1007/s13676-017-0108-5 ; https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf |
| 공급자 납품 KPI와 작지 정시율을 구분, 비용·종료 미결·제어 유휴 함께 검수 | https://www.odette.org/resources/key-performance-indicators-for-automotive-supply-chain-management ; https://www.iso.org/standard/54497.html ; 종료 장부 보정은 프로젝트 정의에서 도출 |
| 데이터/모델/결과 검증 및 보류판·기각 조건을 사전등록; 현장 수치 직접 전이 금지 | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation |
