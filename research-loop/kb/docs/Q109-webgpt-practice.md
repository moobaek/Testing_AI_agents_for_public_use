---
id: Q109-webgpt-practice
question_id: Q109
domain: logistics
source: webgpt-practice
title: 상류 보충에 값을 매기는 재고 보호(커버리지) 점수
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q109 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q109 연구 보고서 — 결품으로 소비량이 검열된 상류 공장의 보충 운송: 현장 실무 · 표준 · 벤더

- 조사일: 2026-11-29
- 범위: TAKT 자동차 인바운드 물류, 공급사·허브 → 상류 부품 공장 → 조립 공장.
- 선행 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q109/webgpt.md (master에서 GitHub 플러그인으로 읽음, blob SHA a3fce71d0a11ef5ad3281b8fd858ca0c531f07e7).
- 차별화: 선행 보고서가 다룬 검열 우도, Kaplan–Meier, GSM, 학술 IRP, Stockpyl, SAP ERP 커버리지 및 Toyota 역사 통계의 재조사는 하지 않는다. 자동차 공급망의 거래 규약, 공급사 계약, 실제 VMI 운영, 상용 ERP의 실행 우선순위, 현업용 공개 소프트웨어에 집중한다.
- 근거 등급: [표준] 해당 규격·협회 권고의 범위 안에서 확인된 정의 또는 요건(법적 강제와 동일하지 않음); [벤더] 공개 제품 기능/계산 규칙; [계약 사례] 특정 기업 문서상 요구사항(실제 달성량 아님); [현장 사례] 특정 사업장 또는 도입 프로젝트의 자체 보고; [도출] 앞서 정의한 산식의 논리적 귀결; [제안] TAKT용 미검증 설계. not found는 이번 조사에서 해당 근거를 확인하지 못했다는 뜻이며 부재 증명은 아니다.
- 내부 전제: 사용자가 제공한 질문 및 프로젝트 브리프. Leipzig 24,780틱, 1틱 30초, 약 8.6달력일; 배치 시작의 모든 자재 동시 확보 조건; 정지·지각·차량·재고비 장부; 동시드 짝 평가. 실제 공장 수치로 해석하지 않는다. 내부 브리프와 질문에 따른 정의에는 외부 문헌 URL이 존재하지 않으며, 외부 주장과 구분한다.

## 0. 이번 시각의 결론

**현장과 표준에 가장 가까운 출발점은 '관측 소비량을 보충 수요로 사용하는 규칙'이 아니라, 발행된 요구량·미소모 요구량·입고 예정량을 연결한 품목별 재고 전망과 계약별 최소/최대 보충 범위다.** 공급 부족으로 소비량이 0이 되는 기간에도 발행된 요구량은 남아 있어야 한다. VMI에서 고객이 공유하는 계획 및 재고가 그 역할을 한다. 특히 SupplyOn의 사용자 매뉴얼은 미소모 요구량이라는 필드와 입고 예정량을 반영한 재고 전망을 명시한다. 자동차 Tier 공급사 사례에서도 미래 수요와 운송 중 수량을 함께 사용한다.

근거: SupplyOn AG (2022), AirSupply VMI Training Guide v1.7, §§2.2–2.8, 3.5.1, https://supportcenter.supplyon.com/system/files/content-public/document/9_vmi_tg_v1.7_en_r2022.pdf ; SupplyOn, Vendor Managed Inventory at Robert Bosch North America, Charleston 사례(원 발행연도 미표기, 2003년 도입 및 2005년 조사 언급), https://www.supplyon.com/img/downloads/Case_Studies/EN_Bosch_North_America_VMI_Case_Study.pdf .

이번 조사에서 선행 보고서에 추가되는 판단은 다음과 같다.

| 질문 | 현장 시각의 답 | 직접 근거 |
|---|---|---|
| 관측 소비 0을 어떻게 처리하는가? | 요구가 이미 발행됐으면 잔여 요구로 유지한다. 요구량 0과 미상은 구분한다. | https://supportcenter.supplyon.com/system/files/content-public/document/9_vmi_tg_v1.7_en_r2022.pdf ; https://catenax-ev.github.io/docs/Titan/standards/CX-0128-DemandandCapacityManagementDataExchange |
| 단계별 목표가 계약으로 존재하는가? | 그렇다. VMI min/max는 수량 또는 기간으로 계약할 수 있다. 모든 단계에 하나의 수치를 강제하는 표준은 not found. | https://www.zf.com/brazil/media/media_in_/documents/portal_de_fornecedores/cg_compras_diretas/Global-Logistics-Directive-_GLD_.pdf |
| 현장 ERP에 저렴한 우선순위 산식이 있는가? | DDMRP/priority-based planning의 net flow 대비 최대재고 백분율이 있다. 화폐가치가 아니라 순서다. | https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/priority-based-planning |
| 부족한 안전재고와 당장 필요한 작업의 우선순위가 같은가? | 반드시 같지 않다. 안전재고 공급을 실제 요구에 재할당할지 설정하는 벤더 기능이 있다. | https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/safety-stock-pegging |
| 평가를 OTIF 하나로 통일하는가? | 아니다. 고정 납품 지시의 정확도와 VMI 재고 범위 준수율은 측정 대상이 다르다. | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |

[제안] 따라서 배차기는 (1) 발행 요구의 잔량, (2) 품목·공장·재고 지점별 목표, (3) 확정 입고 ETA를 반영한 부족 위험, (4) 보충 우선순위, (5) 운송 실행 가능성과 실제 정지·지각 영향의 순서로 의사결정을 구성한다. 금액을 원하는 경우 우선순위 점수를 원화나 게임 비용 단위로 환산하지 말고, 비교 분기에서 장부 차이를 확인한다. 이것은 현장 규약과 TAKT의 목적함수를 결합한 제안이며, 이 동일 배차 방식의 공개 자동차 현장 비교 실증은 not found.

## A. 결정의 운영 정의와 당시 사용 가능한 정보

### A1. 현장에서는 물건의 이동과 요구·약속·입고를 구분한다

Volkswagen Group Material Logistics의 VDA 4984 T2, VDA 2.1 / VW 1.9 (2025, EDI Implementation Guidelines, p.3)는 납품 스케줄, JIT 지시 및 순서 납품용 총요구 예고를 구분한다. VDA의 4985 v3.1 (2023-04-18)은 완성차 제조사에서 공급사로, 공급사에서 더 상류 공급사로 JIT 지시를 전달하는 EDIFACT 권고다. Volkswagen의 2023 운송 EDI 설명은 4984 계획 → 4933T1 운송 지시 → 4987 출하 정보 → 4945 운송 상태 → 수령으로 사건을 분리한다. 즉 납품 예정량을 수요의 유일한 관측치로 쓰지 않으며, 물류 지시의 발행과 이행도 구별할 수 있다.

출처: Volkswagen Group (2025), https://www.vwgroupsupply.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/delivery_call_offs/_vda_4984___global_delfor/VDA4984_Lieferabruf_VWGroup_EN.pdf ; VDA (2023), https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 ; Volkswagen Group Logistics (2023), Change Management Logistics Service Provider EDI, https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf .

[제안] TAKT에서 배송의 단위는 출발지 o, 목적지 i, 품목 k, 수량 q, 차량 v, 사용 가능 예정시각 eta를 가진 실행 후보 a로 둔다. 결정은 이 후보의 승인, 대체 후보 승인, 보류 중 하나다. 운송 자체의 계약상 도착시각과 생산에 투입할 수 있는 시각을 분리한다. 기존 판에서는 도크 대기·하역·운전시간 제약을 그대로 둔다.

| 현장 개념 | TAKT 필드(제안) | 결정 시점 사용법 | 지원 근거 |
|---|---|---|---|
| 납품 요구/계획 | release_id, revision, published_tick, item, qty, need_tick, firm_or_forecast, cancel_status | 현재 공개된 최신 유효 버전만 사용 | https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 |
| 운송 지시·출하·상태 | transport_id, shipment_id, release_id, shipped_qty, eta_tick, status_tick | 하나의 출하를 상태마다 새 입고로 중복 계산하지 않음 | https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf |
| 수령·사용 가능 재고 | receipt_id, received_qty, dock_end_tick, usable_qty, plant_id, warehouse_role | 실재고로 전환한 수량은 운송 중에서 제거 | https://supportcenter.supplyon.com/system/files/content-public/document/9_vmi_tg_v1.7_en_r2022.pdf |
| 미소모 요구 | request_id, planned_qty, already_issued_qty, open_qty, required_tick, parent_order_id | 잔량을 보존하며 동일 반복 정지의 요구는 한 번만 생성 | https://supportcenter.supplyon.com/system/files/content-public/document/9_vmi_tg_v1.7_en_r2022.pdf |
| VMI 계약 | stage, item, site, min_cover, max_cover, unit, calendar, review_cycle, effective_from | 계약/설정 버전 기준 목표 선택 | https://www.zf.com/brazil/media/media_in_/documents/portal_de_fornecedores/cg_compras_diretas/Global-Logistics-Directive-_GLD_.pdf |
| 수요·용량 구분 | demand_status, capacity_group, shift, planned_downtime, demand_updated_at | 결품·능력 제한·진짜 무수요·미상을 구분 | https://catenax-ev.github.io/docs/Titan/standards/CX-0128-DemandandCapacityManagementDataExchange |

실제 EDI를 구현하라는 요구가 아니다. 사건과 데이터 역할을 모사하는 것이 목표다. 프로젝트 브리프상 실재고는 공장×품목 수량만 있고 로트 식별자가 없으므로 위 ID는 요구/운송 사건의 회계적 연결에 사용한다. 로트 추적이나 공급사의 실제 시스템을 구현했다고 주장하지 않는다.

### A2. 자동차의 중장기 표준: 0과 미상은 다르다

[표준] Catena-X e.V., CX-0128 Demand and Capacity Management Data Exchange v2.3.0, §4.1.2.2 및 §5.5–5.7(CX-Titan 공개 라이브러리, 개별 문서 발행연도 not found). 이 규약은 고객이 향후 품목 요구를 주 단위로 공유하고 공급사가 대응 능력을 제시하는 거래 관계를 대상으로 한다. 0 수요는 명시하고 알 수 없는 주의 수요는 생략하며, 갱신 시 데이터세트를 다시 제공한다. 데이터 모델·전송 방식의 규약이지, 각 회사의 수요 산정 알고리즘을 지정하지 않는다. 주 단위 및 권장 9개월 이상(이상적으로 24개월까지) 전망은 장기 용량 확인용이지 30초 배차의 보충일수나 보호기간이 아니다.

출처: https://catenax-ev.github.io/docs/Titan/standards/CX-0128-DemandandCapacityManagementDataExchange .

[제안] 이 규약에서 핵심만 가져온다.

- known_zero: 실제로 해당 시간에 예정 요구가 없음.
- known_positive: 작지/계획/납품 요구가 발행되었고 잔량이 양수.
- unknown: 데이터 누락, 오래된 계획, 미래 미발행. 0으로 대체하지 않음.
- censored: 실행 소비량은 계획 수요를 완전히 관측하지 못한 상태. known_positive와 공존할 수 있음.
- cancelled: 명시적인 취소/대체된 요구. 이전 발행 내역은 감사용 보존.

단위는 기준품목 수량, 시간은 달력일 또는 명시한 가동일이다. 요구계획과 공급 가능 능력은 별도로 표시한다. 공급사가 일시 정지되어 생산이 0이더라도 고객이 요구 취소를 통보하지 않았다면 발행 요구량 자체를 0으로 바꾸지 않는다. 반대로 생산 일정이 정식 변경되면 최신 버전에 따라 요구를 재배치한다. 평가용 미래 난수 또는 미발행 작지는 정책 입력에서 차단한다.

BMW Group (2025) 자체 공개 자료에서 Catena-X 데이터 교환의 조달 및 생산 적용, 2025년 4월부터 조달 과정에 등록을 포함했다는 설명을 확인했다. 이는 지정 BMW 판에 관련성이 있는 데이터 표준의 채택 근거이지, Leipzig/Regensburg/Spartanburg가 동일한 재고일수를 쓴다는 근거는 아니다. 출처: https://www.bmwgroup.com/en/news/general/2025/catena-x-connects-digital-supply-chains.html .

## B. 현업 운영의 표준·계약·벤더 계산법

### B1. IATF 16949와 MMOG/LE가 실제로 요구하는 것

[표준] IATF, IATF 16949:2016 FAQ #29, 2022년 5월, p.27은 공급 연속성을 위한 위험 분석, 비상대책, 정기적 효과 시험 및 검증을 설명한다. 안전재고는 가능한 대응책의 하나다. 조항 6.1.2.3 관련 공식 FAQ에서 공장별 보편 DOC 수치나 트럭 배차 점수 공식은 not found. 따라서 특정 재고일수를 IATF 의무라고 표시하면 안 된다. 출처: https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf .

[표준/협회 가이드] AIAG·Odette, Global Materials Management Operations Guideline/Logistics Evaluation (MMOG/LE v6, 공개 안내)은 공급망 운영 역량 자체평가 및 개선 도구다. 생산능력 계획, 하위 공급사 평가, 위기관리 등을 다루며 도구에 다운로드·라이선스 절차가 있다. 모든 질문 및 채점 규칙 전체는 이번 조사에서 열람하지 못했다. 공개 안내에서 정해진 일률적 안전재고일수·최적 배차 계수는 not found. 출처: https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline .

[표준/협회 권고] Odette, LA03 Vendor Managed Inventory v1.0 (2004-06) 및 LA05 Collaboration Managed Inventory Minimum/Maximum v1.0 (2005-09)은 각각 공급사의 min/max 운영 및 공급사-고객 공동 운영을 위한 자료다. JM08 Joint Automotive Inventory Report Message 2025판(2026-02 공개)은 INVRPT 메시지 구현 자료다. 공개 안내에서 min/max 방식의 근거는 확인했으나 LA03/LA05/JM08 전체 구현 파일을 받아 실행한 것은 아니다. 출처: https://www.odette.org/resources/inventory-management .

[조사 범위] ISO, IEC, VDI, ASTM, SAE, SEMI에서 자동차 상류 보충의 검열된 소비량을 복원하는 직접 규격, 단계별 보편 DOC 또는 재고 부족량을 화폐 배차 가치로 바꾸는 의무 공식을 확인하지 못했다(not found). 이는 이들 단체에 관련 표준이 전혀 없다는 주장이 아니다. 관련성이 낮은 반도체 규격 등을 억지 인용하지 않는다. 본 보고서의 직접 근거는 IATF의 공식 설명, AIAG/Odette, VDA, Catena-X와 공급사 운영 문서다.

### B2. 실제 상류 공급사 계약 — 수량 목표가 아니라 품목×위치×역할의 약속

[계약 사례] ZF Global Logistics Directive §§5.2–5.3은 발주, 납품 지시, JIT/JIS, Kanban, reorder point, VMI 등 서로 다른 운영 방식을 명시한다. VMI에선 고객이 제공한 MRP 자료에 따라 공급사가 재고를 관리하고 합의된 일수 범위 또는 절대 수량 범위를 지킨다. 수요·재고 정보는 매 근무일 최신 자료를 조회하도록 한다. 공개 파일의 원 발행연도는 확실히 확인하지 못했으므로 not found. 출처: https://www.zf.com/brazil/media/media_in_/documents/portal_de_fornecedores/cg_compras_diretas/Global-Logistics-Directive-_GLD_.pdf .

[계약 사례] NORMA Group, Supplier Logistics Manual v2, Appendix A3는 품목마다 공급사 소재지의 안전재고일수, 포장량, 최소 주문량, 확정 기간, 생산/자재 release 기간 및 발송 빈도를 협의하게 한다. 버전의 정확한 발행일 not found. 출처: https://www.normagroup.com/content/dam/normagroup-com/en/global/about-us/purchasing/NORMA-Group-Supplier-Logistics-Manual-v2.pdf .

[제안] 이를 TAKT의 설정 구조로 옮긴다.

| 버퍼 위치 | 보유하는 품목 | 요구량의 원천 | 보호해야 하는 시간/단위 |
|---|---|---|---|
| 허브/공급사 출고 대기 | 여러 상류에 공급하는 원재료 | 해당 고객별 보충계획 및 잔량 | 조달 및 픽업 간격, 공동 원천재고 |
| 상류 공장 투입 창고 | 원재료·구매부품 | 상류 작지의 BOM 소요 및 이후 계획 | 다음 실행 가능한 입고까지; 운송·도크·달력 |
| 상류 생산완료 창고 | 가공된 구성품 | 조립공장의 확정 요구/예고 | 가공 및 출고 가능 시간, 후속 운송 |
| 조립 공장 투입 창고 | 조립 BOM 부품 | 조립 작지/순서·교대조 계획 | 하역·투입 및 조립 시점까지 |
| 이동 중 | 이미 배정된 화물 | 출하/운송 사건 | ETA별 파이프라인; 독립 사용 가능 재고 아님 |

위 구분은 TAKT의 제안이며 실제 ZF/NORMA 공장 네트워크를 그대로 모델링한 것이 아니다. 품목이 같은 경우에도 투입재와 산출품의 재고일수의 분모·리드타임을 재설정한다. 버퍼가 없는 직접 동기 공급을 일부러 모든 단계에 새로 만들 필요는 없다. JIS의 경우 총수량이 충분해도 순서가 어긋나면 적합한 공급이 아닐 수 있으므로 순서 제약을 가진 판은 별도 필드를 유지한다. 관련 규약: https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 .

### B3. 가장 직접적인 벤더 근거: SupplyOn의 미소모 요구량과 재고 전망

[벤더] SupplyOn AG, AirSupply Training Guide for Users: VMI, v1.7, 2022-05, pp.15–19, 44–45. 항공 제조 공급망용 매뉴얼이라는 경계에 주의한다. 발행된 총요구를 갱신하기 전에도 소비를 반영해 미소모량을 계산할 수 있다. 이때 총요구에서 소비를 차감하되 음의 잔여 요구는 만들지 않고 가장 이른 요구부터 충족한다. 새 요구가 발행되면 그 요구를 기준으로 다시 계산한다. 재고 전망에는 미도착 운송 및 예정 입고를 포함한다. 출처: https://supportcenter.supplyon.com/system/files/content-public/document/9_vmi_tg_v1.7_en_r2022.pdf .

매뉴얼의 계산 원리를 수식으로 표현하면 다음과 같다.

$$
U=\max(0,G-C), \qquad P_b=P_{b-1}+A_b+R_b-U_b.
$$

- G: 유효한 발행 총요구 수량 [개].
- C: 그 발행 내역에 대응해 이미 소모한 수량 [개].
- U: 미소모 수량 [개]; 실제 시스템에서는 앞선 날짜부터 소비를 배분하고 버킷별 U를 계산한다.
- P_b: 버킷 b 종료의 예측 재고 [개], 직전 P 또는 마지막 장부 실재고에서 시작.
- A_b: 버킷 b에 도착하는 운송 중 수량 [개].
- R_b: 아직 운송 중으로 분류되지 않은 해당 버킷의 계획 입고 [개]. A_b와 중복 금지.

[도출] 결품으로 C=0이면 U=G다. 이미 발행한 요구 G=100인 자재를 공장 정지 때문에 한 개도 쓰지 못했다면 남은 요구는 100이지 0이 아니다. 반대로 C=100이면 그 요구의 잔량은 0이다. 이는 위 산식의 인공 예시이며 실제 기업 관측치는 아니다.

[제안] TAKT는 다음 차이를 엄격히 구현한다.

1. 총요구는 작지/BOM의 신규 자재 요청 또는 공급 요구의 명시적 버전에서 가져온다. 이미 실재고를 차감한 소비를 다시 미래 소요로 차감하지 않도록 요구 ID에 충족 수량을 연결한다.
2. 잔여 요구는 각 버킷의 필요시각에 그대로 남긴다. 이미 연체된 잔량은 t의 overdue bucket으로 이동시켜 최초 버킷에서 한 번 차감한다. 계획 변경·취소·대체도 명시적으로 반영한다.
3. 현재고 I와 계획 입고 전망은 다르다. 운송 계획은 운송 지시/출하/입고로 상태 전이하며 새 ID로 수량을 다시 생성하지 않는다. 특히 확정되지 않은 R을 물리적 공급으로 간주하지 않는다. 확정 입고만 사용한 전망과 후보 입고를 가정한 전망을 별도로 계산한다.
4. 부족 때문에 계획 전체가 지연될 때 단순히 실제 생산일로 옮긴 새 계획을 분모로 쓰면 원래 미충족 요구가 사라질 수 있다. 원래 요청 납기, 최신 실행 예상, 잔량을 함께 유지한다.

자동차에 대한 직접 보강 근거: ZF Supplier Board의 VMI 안내는 위탁재고 운영 공급사에 SupplyOn을 통한 현재 재고와 계획 생산 정보 접근을 제공한다고 설명한다. 항공 매뉴얼의 모든 UI 및 수식이 ZF의 제품 구성에 동일하다고 주장하지는 않는다. 출처: https://www.zf.com/site/supplierboard/en/ebusiness/digital_communication_types/vendor_managed_inventory/vendor_managed_inventory.html .

### B4. DOC/DOH — 과거 출고율보다 전방 소요율, 기간 단위를 먼저 맞춘다

[벤더] Oracle Fusion Cloud SCM Replenishment Planning 25D, How Safety Stock Is Calculated는 item-location 단위 안전재고일수 계산을 지원한다. Oracle의 문서상 일평균 요구량 30개/일, 안전재고일수 3일이면 안전재고 90개라는 예시가 있다. 이는 안전재고량이며 총 base-stock 또는 입고 후 모든 재고의 목표와 동일한 숫자가 아니다. 출처: https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faurp/how-safety-stock-is-calculated-in-oracle-replenishment-planning.html .

[제안] 전방 요구량 기반 일평균은 다음과 같이 명시한다.

$$
\lambda_{ik}(t;W)=\frac{\sum_{b\in W}d^{new}_{ik,b|t}}{W_{\rm days}},
\quad DOC^{onhand}_{ik}=\frac{I_{ik}}{\lambda_{ik}},\quad
SS_{ik}=\lambda_{ik}H^{ss}_{ik}.
$$

i: 공장/재고지점, k: 품목, d_new: 결정 시점 t에 알려진 해당 버킷의 신규 요구량 [개], W_days: 전망 기간 [일], I: 사용 가능 재고 [개], lambda: 개/일, H^ss: 안전재고 목표일수 [일], SS: 안전재고 [개]. 이미 기한이 지난 U는 신규율에 다시 넣지 않고 순흐름 및 부족 전망에서 한 번 차감한다. 잔량이 미래 계획 일부에 이미 포함되어 있으면 그 중복을 제거한다.

[제안] min/max가 명시된 계약에서는 min과 max 각각에 커버리지 일수를 적용할 수 있다. 예를 들어 M=lambda×H_min, S=lambda×H_max. 이를 모든 기업의 정의라고 주장하지 않는다. DDMRP는 별도의 버퍼 공식(다음 절)을 사용한다. 수요가 시간에 따라 급변할 경우 고정 lambda의 DOC와 날짜별 재고 전망을 병행하고, 첫 부족 일자를 사용한다. lambda가 0이고 정말 미래 요구가 없으면 DOC는 NA/no-demand, 미처리 요구가 있으면 backlog alert, 미상이라면 unknown으로 표시한다. 0으로 나누거나 epsilon을 더해 임의의 긴 커버리지를 만들지 않는다.

TAKT 단위: 달력일 2,880틱; 시간 120틱. 가동일은 교대조·근무일 캘린더에 따라 정의해야 한다. 5가동일과 5달력일을 동일 취급하지 않는다. 판 밖 미래가 미상이면 고정 분모 8.6일에 0 수요를 덧붙이지 않는다. 계약상 목표가 판보다 긴 경우 판 내 수요로만 강제 축소하지 않고, 공개 계획으로 계산 가능한 범위와 불확실성을 표시한다. 단위 변환은 프로젝트 전제에 의한 계산이다.

### B5. 상용 ERP가 제공하는 두 가지 서로 다른 과거 소비 처리

[벤더] Microsoft Dynamics 365 Supply Chain Management, Safety stock journal (온라인 제품 문서)는 과거 출고 기반 최소 수량 제안을 생성하고 사용자가 수정·검토·게시할 수 있게 한다. Min/Max 용 최소 수량과 예측 기반 inventory-plan용 최소 수량은 용도가 다르다. 출처: https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/safety-stock-journal .

[벤더] Judi Zietsman (2025-05-26), Netstock IBP Help Center, IBP - Measures for Demand Planning은 실적 이력과 통계 예측에 들어가는 보정 이력을 분리한다. 재고 부족에 의한 판매 감소를 보정 대상 사건으로 취급하며 수동 수정도 가능하다. 출처: https://intercom.help/netstockibp/en/articles/9235044-ibp-measures-for-demand-planning .

[해석] 실제 출고율 기반 제안도 상용 기능에 존재한다. 그러므로 모든 현장이 검열을 자동 보정한다는 주장은 성립하지 않는다. 반대로 검열이 문제라는 점이 학계에만 존재하는 것도 아니다. Netstock 문서에는 조정 수단이 있으나, 공급사 공장의 잠재 생산 요구 복원에 대한 독립 정확도, 표준 회귀모형 또는 우월성 수치는 not found. 소매 판매 보정을 제조 공장의 공동 결품 구조에 그대로 사용하지 않는다.

[제안] 데이터 출처 우선순위를 frozen plan/firm release → 최신 전방 계획 → 정상 상태의 보정 이력 → 정보 부족 표시 순으로 둔다. 실제 요구량을 알고 있으면 통계적으로 추정하지 않는다. 과거와 전방의 혼합을 허용하더라도 결품 때문에 과거 실적이 감소한 구간은 플래그로 관리한다. 어떤 보정이 들어갔는지 이유·계획 버전·수동 수정자·적용 기간을 저장한다.

### B6. DDMRP를 상류 버퍼 크기의 실무 비교 방법으로 사용

[벤더] Microsoft Dynamics 365 Supply Chain Management, DDMRP Buffer profile and levels 및 Demand-driven planning (2026년 공개 제품 문서)은 분리점 품목에 ADU와 decoupled lead time을 이용한 버퍼를 적용한다. 일반 품목은 MRP로 계획할 수 있다. 문서에 나타난 계산을 동일 기호로 재표현하면 아래와 같다. 출처: https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-buffer-profile-and-levels ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-planning .

$$
Y=\lambda L_d,\quad
R_b=\lambda L_d f_L,\quad R_s=R_b f_V,\quad R=R_b+R_s,
$$

$$
G=\max(MOQ,\lambda O_c,\lambda L_d f_L).
$$

$$
M=R,\quad RP=R+Y,\quad S=R+Y+G.
$$

- Y: 노랑 영역, R_b/R_s/R: 빨강 기본/안전/전체 영역, G: 초록 영역, M/RP/S: 최소/재주문점/최대 [개].
- lambda=ADU [개/일]; L_d: decoupled lead time [일] (분리점이 항상 공급 가능한 상태를 전제로 산정하는 시간); O_c: 주문 주기 [일]; MOQ: 최소 주문량 [개].
- f_L, f_V: 리드타임 및 변동성 계수 [무차원].

벤더는 과거, 전방, 혼합 ADU를 지원한다. 주의할 점은 Microsoft의 과거 ADU 트랜잭션 범위가 물리적 소비만이 아니라 여러 발주·예약 상태까지 포함한다는 것이다. 따라서 이를 TAKT에서 단순한 실소모 누계와 동일시하지 않는다. 상류 분리점 자체가 자주 고갈되면 L_d의 전제가 깨질 수 있다. 실제 도크/차량/상류 생산 제약을 고려한 실행 리드타임은 별도 측정한다.

[벤더가 전하는 DDI 권고] f_L은 긴/중간/짧은 리드타임에 각각 0.20–0.40 / 0.41–0.60 / 0.61–1.00, f_V는 낮은/중간/높은 변동성에 동일 숫자 범위를 쓰는 가이드를 소개한다. 이 값은 DDI 방식의 설정 범위이며 신뢰구간, 서비스확률 또는 실제 자동차 공장 계측치가 아니다. 각 공장의 길고 짧음을 나누는 보편적 일수 기준 not found. 출처: https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-buffer-profile-and-levels .

[도출/인공 시험] 정상 신규 요구 100개/가동일, L_d=2가동일, f_L=f_V=0.5, O_c=1가동일, MOQ=50개라고 가정하면 Y=200, R_b=100, R_s=50, R=150, G=100, RP=350, S=450개다. 단위는 모두 개. 만일 잘못된 분모로 lambda=20을 사용하면 Y=40, R=30, G=50, RP=70, S=120개로 축소된다. 요구율이 80% 작아졌다고 실제 필요성이 그만큼 줄어든 것은 아니다. MOQ 때문에 모든 영역이 같은 비율로 감소하지 않는 것도 확인할 수 있다. 이는 인공 산식 검증값이며 권고 재고가 아니다.

### B7. 상용 우선순위와 운송 가치의 차이

[벤더] Microsoft Dynamics 365, Priority-based planning, net flow 및 최대재고 비율 방식. 출처: https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/priority-based-planning .

$$
N=I+O-D_q,\qquad
q^{req}=S-N\quad\text{if }N<RP,
$$

$$
p=100\max(0,N/S),\qquad S>0.
$$

I=현재고 [개], O=미수령 확정 공급 [개], D_q=qualified demand [개], S=최대재고, RP=재주문점 [개], p=계획 우선순위(작을수록 긴급, 음수이면 0 처리). 유효하게 생성된 보충 주문에서는 N<RP≤S이므로 p≤100이다. 일반 priority planning의 D_q는 지정 planning time fence의 순요구로 해석되며 DDMRP의 D_q는 과거 연체 요구, 당일 요구, 규정상 미래 수요 급증을 합친 값이다. 두 설정을 혼합하지 않는다. DDMRP의 설명: https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-planning .

[제안] TAKT의 비교 팔에서는 미충족 firm release를 D_q의 overdue 성분으로 넣고 당일 요구, 계약상 고정한 미래 급증 규칙을 반영한다. 추가 요청량 q_req가 있어도 운송 후보의 실제 q는 원천재고, 남은 적재량, 포장 배수, 수령 능력으로 제한한다. p=0이더라도 필요량 규모, 상류 가공 시간, 도크·운송 제약 및 공동 자재 여부에 따라 다른 배차가 우선될 수 있다. p는 무차원 지표다. 동일 p가 동일 돈 절감이나 동일 위험을 뜻하지 않는다.

[벤더] Dynamics 365의 strict safety stock pegging 설정은 실제 요구로 안전재고용 공급을 재배정할지 결정한다. 일반 재할당과 엄격 예약 두 모드가 있으며 해당 기능은 10.0.36 이상 조건이 명시된다. 출처: https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/safety-stock-pegging .

[제안] TAKT에서 즉시 생산 재개가 가능한 실제 요구와 목표 재고만 미달한 수요는 다른 색/상태로 표시한다. 안전재고를 무조건 실제 요구보다 앞에 배치하지 않는다. 예외적으로 비상대책으로 보호된 재고가 있다면 별도의 명시적 계약 레버로 처리하고 경합 상황을 평가한다. 다음 세 가지를 분리한다.

- 계획 긴급도: 재주문 조건 및 p.
- 실행 위험: 실제 사용 가능 시각의 예측 부족, 타품목 동시 부족, 원천 재고, 차량 경합.
- 경제적 가치: 해당 차량을 선택할 때의 대체 계획 대비 예상 전체 장부 절감.

## C. 현장에서 쓰인 수치, 적용 조건과 공백

### C1. 수치 원장 — 사례의 조건을 떼어내지 않는다

| 조직/자료 (발행 정보) | 확인된 수치 | 수치가 가리키는 것 | 이전 조건·한계 | 원문 URL |
|---|---|---|---|---|
| Robert Bosch North America / SupplyOn, Charleston 사례(2003년 도입, 2005년 조사 언급, 자료 발행연도 not found) | 공급사 소재지 완제품 1–3일; 일부 지역 주간에서 일간 배송으로 전환 | BPS의 보충 흐름을 지원하는 공급사 산출품 재고와 배송 빈도 | 상류 투입재 또는 조립 라인사이드 재고가 아님. 교대조 및 통과시간 정의가 동일할 때만 비교 가능 | https://www.supplyon.com/en/customers/case-study-bosch-vendor-managed-inventory/ |
| OPmobility Lighting, Supplier Logistics Manual LSM-SCM-420 rev.06 (2024-05-21), §2.9, p.10 | 완제품 1주=5 DOH, 원재료 최소 1주; 완제품 DOH는 향후 2개월 고객 전망 기준 | 협의 가능한 안전재고 계약 기본 규칙 | 해당 Lighting 사업군 공급사 요구이며 실제 평균이나 최적치 아님. 공개 기업 서버 PDF이지만 문서에 내부용 표기가 있어 수치와 의미만 요약 | https://www.opmobility.com/wp-content/uploads/2024/07/lsm-scm-420-supplier-logistics-manual-20240521.pdf |
| ZF, Global Logistics Directive §4, p.5 (연도 not found) | 1주 내 ±10%, 2주 내 ±20% 능력 유연성 | 연간 수량 전망 대비 수요 변화 대응 조건 | 안전재고일수와 다름. 휴일 추가 작업·추가 능력으로도 충족 가능. 실제 지역 계약 확인 필요 | https://www.zf.com/brazil/media/media_in_/documents/portal_de_fornecedores/cg_compras_diretas/Global-Logistics-Directive-_GLD_.pdf |
| Kongsberg Automotive Group, Supplier Logistics Manual (2015-02), §§6.1–6.5, p.5 | 제약 확인 후 24시간 내 알림, 안정기 주간 ±15% 스케줄 변화 대응; 일반적으로 최대 2교대/일·5일/주에서 계약 능력 충족 | 생산 유연성 및 공급사 능력 합의 | 안전재고 세부 값은 별도 계약, 보편 15% 안전계수로 해석 금지 | https://www.kongsbergautomotive.com/globalassets/productsservices/for-suppliers/supplier_logistics_manual_february_2015.pdf |
| Microsoft Dynamics 365 DDMRP (2026 온라인 문서) | f_L, f_V 각각 0.20–1.00 범위, 세부 3분류는 B6 참조 | 설정용 무차원 경험적 계수 | 실측 통계 분포나 서비스 목표치 아님 | https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-buffer-profile-and-levels |
| Catena-X CX-0128 v2.3.0, §5.5 | 최소 9개월 전망 권장, 이상적으로 24개월까지; 주 버킷 | 회사 간 중장기 요구 교환 범위 | 재고 보유 기간·당일 배차 주기가 아님 | https://catenax-ev.github.io/docs/Titan/standards/CX-0128-DemandandCapacityManagementDataExchange |
| Oracle Fusion 25D | 30개/일×3일=90개 | 제품 문서의 안전재고 계산 예시 | 실제 자동차 운영 수치 아님 | https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faurp/how-safety-stock-is-calculated-in-oracle-replenishment-planning.html |

[결론] 위 1–3일과 5가동일은 서로 다른 위치/고객 계약/목표다. 이를 합쳐 자동차 공급망 보편 안전재고 범위 1–5일이라고 선언할 수 없다. 같은 공장 네트워크의 stage별 설치재고 및 base-stock을 모두 측정한 공개 실증자료는 not found. 숫자는 서로 다른 감도 시험 조건의 출발점으로만 쓸 수 있고, 무상으로 초기재고를 늘리라는 처방이 아니다.

### C2. 도입 효과: 공급망을 연결해서 관리했을 때의 사례이지 알고리즘 효과의 분리 실험은 아니다

[현장 사례] SupplyOn, Vendor Managed Inventory at Robert Bosch North America, Charleston(프로젝트 관리자 Nayak Ullal의 발언 포함). 보고서에는 2,000개 이상의 생산부품, 175개 공급사, 매일 재고 갱신 및 배송수량 검토, 운송 중 추적, 3PL의 집하 및 적재 협업이 언급된다. 같은 사례에서 일일 재고 수준 30% 감소, 프리미엄 운송비 70% 초과 감소가 도입 효과로 자체 보고된다. 재고 수량인지 금액인지에 대한 상세 원자료, 정확한 비교 기간, 대조군, 통계적 신뢰구간은 not found. 공급사·VMI·출하 및 3PL 운영 변경이 함께 일어났기 때문에 이 숫자를 단일 배차 점수의 효과로 사용하지 않는다. 출처: https://www.supplyon.com/img/downloads/Case_Studies/EN_Bosch_North_America_VMI_Case_Study.pdf .

[현장 사례] Demand Driven Institute, Demand Driven Case Studies, Michelin 항목은 2016년 4분기 ISL 평균 89.3%에서 2017년 첫 4개월 98.6% 및 재고 10% 감소를 프로젝트 관계자 인용으로 소개한다. 해당 페이지에서 ISL 분모·검열 상태별 실적·트럭 제약·대조군은 not found. DDI 이해관계자의 사례 모음이라는 점과 타이어 제조 맥락을 고려한다. 출처: https://www.demanddriveninstitute.com/case-studies .

[업계 보고] AIAG의 MMOG/LE 소개 페이지는 도입 공급사의 최대 재고 60%, 프리미엄 운송 85%, 불용 자재 80% 감소를 소개한다. 이는 최대 사례에 대한 협회 안내이지 대표 표본의 평균 또는 재현 가능한 효과 크기가 아니다. 해당 표본·비교 설계·공장별 비용분해는 not found. 출처: https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline .

### C3. TAKT 지정 판별 공개 확인 결과

| 판 | 이번 조사에서 새로 확인한 근거 | 아직 없는 정보 |
|---|---|---|
| BMW Leipzig/Regensburg 및 Spartanburg | BMW Group의 Catena-X 관련 공식 자료: https://www.bmwgroup.com/en/news/general/2025/catena-x-connects-digital-supply-chains.html | 공장별 원재료/부품 버퍼, firm release, 결품 전후 일별 소비 및 실제 보충 목표·배차 점수: not found |
| Škoda Mladá Boleslav | VW Group 물류 지시 규약은 참여 브랜드/거점에 적용되는 공통 자료: https://www.vwgroupsupply.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/delivery_call_offs/_vda_4984___global_delfor/VDA4984_Lieferabruf_VWGroup_EN.pdf | 해당 사업장의 품목별 적용 여부와 목표값 원자료: not found |
| Toyota Mikawa | 기존 일반 조사에서 다룬 TPS·Kanban 문헌과 중복하지 않음 | 이번 관점에서 독립 확인한 현행 품목별 목표, 결품 요구 복원 규칙: not found |
| Hyundai Asan | 이번 조사 범위에서 직접 적용 가능한 공개 운영 문서 확보 실패 | 동일: not found |

[제안] 따라서 특정 기업의 이름에 근거 없이 실제 안전재고 수치를 배정하지 않는다. 각 판의 기설정 목표는 보존하고 신규 레버를 실험한다. 지정 OEM 전체에 동일 공급사 정책이 강제된다는 결론도 내리지 않는다.

## D. 현장 기준으로 평가한다면 무엇이 달라지는가

### D1. Odette/AIAG LK03의 delivery accuracy와 VMI KPI

[표준] Odette/AIAG (2020-05), Key Performance Indicators for Automotive Supply Chain Management, LK03 v2.01, §§2.1.2–2.1.7 및 Appendix A, pp.10–12, 20–21. 공개 원문과 페이지 이미지를 확인했다. 문서는 확정 수량 및 시각 지시의 배송 정확도를 품목·측정기간 단위로 다룬다. 앞선 기간의 미납/초과납품이 남아 있으면 따라잡는 기간을 정확한 납품으로 바로 처리하지 않는다. 발행 요구와 납품이 모두 없는 기간은 해당 지표에서 제외한다. 계약상 인도조건에 맞춰 측정 경계를 잡는다.

$$
DA[\%]=100\frac{\text{정확 판정을 받은 품목별 측정 기간 수}}
{\text{측정 대상인 전체 품목별 기간 수}}.
$$

VMI의 경우 납품시각·수량 대신 합의한 시점의 재고가 min/max 범위 안에 있는지를 판정하는 변형을 제시한다. 예를 들어 일말 재고를 측정한다면 범위 내 재고 횟수를 측정 횟수로 나눈다. 원문: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf . 자유 열람 가능한 협회 공개 PDF이며 저작권을 유지하고 필요한 의미만 재서술한다.

[제안] TAKT에서는 다음을 함께 기록한다. 특히 8.6일 판에서 일말 샘플만 보면 일중에 발생한 짧은 정지를 놓칠 수 있으므로, 계약 KPI와 연속 틱 위험 KPI는 별개로 둔다.

| 지표 | 정확한 분모/판정 | 목적 |
|---|---|---|
| 기존 프로젝트 정시율 | 판 안 납기 대상 작지 중 납기 내 완료한 수/대상 작지 수; 열린 작지도 분모에 포함 | 기존 판정 계약 유지 |
| LK03 방식 납품 정확도 | 확정 요구 기반의 평가 가능 품목×납품 시간창 | 트럭·공급 서비스 품질 |
| VMI 준수율 | 합의한 측정 시점의 품목×재고지점 수 중 M≤I≤S인 관측 수 | 버퍼 운영 계약 |
| 결품 위험 노출 | 관측 가능한 해당 가동 틱에서 수요 존재·라인 가용·자재 부족 상태가 차지하는 비율 | 일말 지표가 숨기는 생산 영향 |
| 과다 재고 노출 | 품목별 평가 기간 동안 (I-S)^+의 적분 [개·틱] | 목표 채우기의 부작용 |
| 요구 미충족 | 고유 request_id별 남은 요구 [개], 기한별 집계 | 실제 필요량이 소비 검열로 사라졌는지 확인 |

마지막 세 지표는 TAKT 제안으로 LK03 공식 항목이라고 주장하지 않는다. 분모 0이면 NA로 표시한다. 실험에서는 firm call-off 대상과 VMI 대상을 구분해 같은 납품을 이중으로 성공 횟수에 합산하지 않는다. 원문 근거: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf .

### D2. 배차기 설계: 현업형 후보 평가와 화폐 평가를 분리

[제안] 매틱 모든 버퍼를 다시 최적화하기보다는 계획 갱신과 사건 기반 배차를 나눈다. 실제 계획 갱신 주기, 주간/일간 납품 빈도, 보충 점검 시점은 현장 계약 및 판에 맞춰 설정한다. Microsoft 문서는 DDMRP 계획을 통상 하루에 한 번 실행하는 예를 제시하지만 TAKT는 차량 가용·입고·도크 해제 및 새 요구 발생 시점에 실행 우선순위를 갱신하도록 제안한다. 출처: https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-planning .

빠른 판단을 위한 타임라인을 먼저 만든다. 확정 공급만 반영한 기본 전망은 P^0_b, 후보 배송을 더한 전망은 P^a_b라고 둔다. 기존 입고의 앞당김이면 새 입고를 추가하는 것이 아니라 기존 ETA에서 수량을 빼고 새 ETA로 이동한다. 미래 총요구의 잔량을 버킷별로 한 번씩 차감한다. P는 음수가 될 수 있는 장부상 전망이지 물리 재고가 아니다.

$$
\tau^{crit}_{ik}(a)=\min\{b:P^a_{ik,b}<0\}.
$$

최초 예상 미충족 버킷 tau는 없으면 horizon 내 미관측 표시, 단위는 틱 또는 시간이다. 최소 재고 미달의 시작은 P<M으로 별개 계산한다. 예측 음수가 아직 배치 불능이나 정확한 정지시간이라는 뜻은 아니다. 해당 배치의 다른 품목, 생산능력 및 실제 스케줄 확인이 필요하다.

후보의 추가 특징(현업 점수의 보조로 설계; 표준 공식 아님):

$$
G_{\rm relief}(a)=
\sum_{b\in W}
\big[(M_b-P^0_b)^+-(M_b-P^a_b)^+\big]\Delta b.
$$

G_relief는 최소 기준 아래 부족 면적 감소 [개·틱], Δb는 버킷 길이 [틱]. 품목별로 계산한다. 품목 수량 단위가 다르면 그대로 합산하지 않는다. M=0으로 하면 예상 미충족 면적을 비교할 수 있다. 이 점수와 p는 서로 보완하는 특징으로 쓰되, G_relief에 임의 비용계수를 곱해 라인 정지비라고 보고하지 않는다.

가공품 j의 다음 배치에 대한 완전 자재 가능량은 인공 상한으로

$$
K_j(b)=\min_{k:b_{kj}>0}\left\lfloor I_{ik}^{available}(b)/b_{kj}\right\rfloor
$$

로 점검할 수 있다. b_kj는 산출품 1단위당 투입량 [k개/j개], K_j는 완전 조합 가능 산출품 수 [j개]. 배치 크기, 경합하는 다른 작지, 가공 시간, 후속 운송의 제약 때문에 실제 생산량은 이보다 작을 수 있다. 실제 수령 후보가 단독으로 K를 증가시키지 않아도 다른 예정 입고나 묶음 배차와 합치면 가치가 생길 수 있다. 이 식은 프로젝트의 모든 부품 동시 요구 조건에서 도출한 상한이지 현장 표준이 아니다.

경제적 평가의 최소 규약:

$$
V(a|s,t)=E[C_{hold}(t,T)-C_a(t,T)\mid \mathcal F_t].
$$

C는 기존 장부 또는 별도로 지정한 수정 장부 전체 [비용 단위]; 동일 후속 정책, 동일 초기 상태와 외생 조건을 사용하고 비교 가능한 대체안(대기 또는 다른 배송)을 명시한다. 이미 C에 포함된 운송비·재고비를 한 번 더 차감하지 않는다. 짧은 평가기간을 쓰면 상류 생산 및 후속 이동 이전에 가치가 0으로 잘릴 수 있으므로 긴 분기 또는 미평가 표시를 사용한다. 이 비용 차분은 기존 프로젝트 문제에서 정의한 설계이며 외부 자동차 회사의 동일 계산 방식 채택: not found. 관련 실무 근거는 계획 입고의 가상 변경 기능을 제공하는 SupplyOn 매뉴얼(§2.4, §3.5)이다: https://supportcenter.supplyon.com/system/files/content-public/document/9_vmi_tg_v1.7_en_r2022.pdf .

### D3. 학술 모형과 실무의 간극

| 항목 | 현장 문서가 실제 보여 주는 방식 | 간극 및 우리 판단 |
|---|---|---|
| 수요 데이터 | 지시·계획 및 미소모 잔량을 통신하고 필요 시 예측 이력을 보정 | 공개된 요구량이 있으면 검열 우도보다 직접 원장이 낫다는 실험 가설. 요구가 없을 때만 통계 보정 비교 | 
| 목표 선정 | 품목별 min/max 계약, DDMRP의 경험적 계수 | 다단계 전역 최적화의 해가 자동으로 산출된다고 보장하지 않음 |
| 우선순위 | 순흐름의 최대재고 대비 비율, 급증 규칙 및 계획 공급 | 차량 운송경로 및 화폐 가치와 다름. 공동 결품 및 시간에 따라 재평가 |
| 안전재고 | 실제 요구에 재배정할지 설정 가능 | 모든 보호 버퍼를 항상 우선시하면 고객 납기와 충돌 가능 |
| 증거 | 공급사 규정, 도입 사례 자체 실적 | 짧은 유한기간·동일시드 비용 검증, 반례 및 외부 판 전이 증거는 not found |

위 표의 현장 기능 근거: https://supportcenter.supplyon.com/system/files/content-public/document/9_vmi_tg_v1.7_en_r2022.pdf ; https://intercom.help/netstockibp/en/articles/9235044-ibp-measures-for-demand-planning ; https://www.zf.com/brazil/media/media_in_/documents/portal_de_fornecedores/cg_compras_diretas/Global-Logistics-Directive-_GLD_.pdf ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/priority-based-planning ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/safety-stock-pegging . 학술 일반론은 선행 보고서에 위임하고 이번 시각에서 개별 논문의 수렴 정리를 다시 증명하지 않는다.

## E. 공개 데이터, 구현 및 이용 조건

| 자료·기관 | 실제 이용 가능한 내용 | 접근/사용 조건 | 검증할 부분 및 한계 |
|---|---|---|---|
| AIAG/Odette LK03 v2.01 | 납품 정확도 정의 및 부록의 계산 예 | 공개 PDF, 저작권 문서; 원문 재배포 권한은 별개 | 시간창/분모, backlog 반례 검증. 공장 실측 아님. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| SupplyOn AG AirSupply VMI v1.7 (2022) | 발행 요구·소비·미소모량·입고의 사례 표 및 재고 전망 UI | 공개 교육 PDF, 상용 서비스 및 저작권; API/고객 원자료 접근 권한 not found | 잔량 차감과 입고 상태 전이 검산. 항공 교육자료이므로 자동차 배차 성능 증거 아님. https://supportcenter.supplyon.com/system/files/content-public/document/9_vmi_tg_v1.7_en_r2022.pdf |
| Microsoft Dynamics 365 DDMRP | ADU, 버퍼, 계획 우선순위 계산 예 | 온라인 제품 문서 공개; ERP 실행 환경은 상용 제품 조건 필요 | 공식 산식 단위 검산. 사용 실적 원자료 아님. https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-buffer-profile-and-levels ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-planning |
| Catena-X CX-0128 v2.3.0 | 요구량·용량 구조, API와 버전별 필드 검증 규칙; 공개 스키마 URL 제공 | 표준은 공개 읽기 가능. 실제 회사 데이터 교환은 거래 관계와 데이터 거버넌스 계약 필요; 예제/스키마 재배포 세부 라이선스 확인은 미완료 | 0/미상, 갱신, 기간, 단위 검증; 배차용 실측 로그 아님. https://catenax-ev.github.io/docs/Titan/standards/CX-0128-DemandandCapacityManagementDataExchange ; 표준 문서가 지시하는 스키마 https://github.com/eclipse-tractusx/sldt-semantic-models/blob/main/io.catenax.week_based_material_demand/3.0.1/gen/WeekBasedMaterialDemand-schema.json |
| Frappe ERPNext | 창고별 projected qty, Material Request 자동 보충, 생산 예약 필드, 재주문 관련 Python 테스트 | GPL-3.0 공개 코드, 배포/결합 시 해당 라이선스 조건 검토. develop 브랜치는 변경 가능하므로 실행 시 커밋 SHA 고정 | 실재고/요청/계획/발주/예약 분리와 보충 이벤트 테스트. 전체 자동차 배차기는 아님. https://github.com/frappe/erpnext ; https://github.com/frappe/erpnext/blob/develop/license.txt ; https://github.com/frappe/erpnext/blob/develop/erpnext/stock/doctype/bin/bin.py ; https://github.com/frappe/erpnext/blob/develop/erpnext/stock/doctype/stock_entry/test_stock_entry.py |
| 지정 OEM·Tier1/Tier2 연속 운송 및 요구 데이터 | 요구/실소비/결품 여부/입고 ETA/자재별 목표/작지 납기/비용이 같은 표본에 있는 데이터 | not found | 독립적인 자동차 실증 벤치마크 부족. 공개 지침의 사례와 자체 합성 판을 분리한다. |

Frappe의 문서상 projected quantity를 우리 기호로 표현하면 I + 계획 생산입고 + 요청된 입고 + 발주 입고 − 판매 예약 − 생산 예약 − 외주 예약 − 생산계획 예약이다. 생산계획을 실제 작지로 전환할 때 같은 원재료 요구를 이중 예약하지 않는 흐름이 중요하다. 공식 문서와 소스의 계산 부분을 함께 확인했다. 출처: https://docs.frappe.io/erpnext/projected-quantity ; https://docs.frappe.io/erpnext/auto-creation-of-material-request ; https://github.com/frappe/erpnext/blob/develop/erpnext/stock/doctype/bin/bin.py .

[제안] 참고 구현에는 입고 예정이 아직 확정되지 않은 요청까지 더하는 projected quantity도 존재한다. TAKT의 실행 배차에서 그런 수량을 확정 입고로 간주하면 위험하므로 계획 보기와 실행 보기를 구분한다. 공개 코드의 복사나 라이브러리 결합 없이 데이터 계약과 검증 예시만 독자적으로 구현하는 것이 이번 제안이다. 소스 코드를 다운로드해 테스트를 실제 실행한 것은 아니다. 벤더 및 공급사 문서에 수록된 표를 현실 실측 데이터로 둔갑시키지 않는다.

## F. 재현 실험 — 이 시각을 독립적으로 반증하기

### F1. 검증할 가설과 비교 팔

목적은 DDMRP 브랜드 도입이나 특정 공급사 목표의 재현이 아니라, 현재의 배차 정책이 결품 때문에 상류 필요량을 낮게 평가하는지, 그리고 현장형 신호를 추가했을 때 전역 비용과 서비스가 개선되는지 판정하는 것이다. 아래 전부는 프로젝트용 미실행 제안이다.

| 팔 | 변경점 | 고정/의미 |
|---|---|---|
| P0 | 현재 실제 활성 배차 규칙 | 기준판. 현재 설정·코드·목표를 봉인 |
| P1 | 관측 실소비율 기반 DOC + 동일한 min/max 및 동일 보충 정렬 규칙 | 단순 과거 실적 기반 비교. 현재 정책이 정확히 이 방식이면 P0과 동일 가능 |
| P2 | P1에서 분모만 발행 신규 요구·공개 전망으로 교체, 미소모 요구 별도 차감 | 검열 신호의 영향을 분리 |
| P3 | P2에서 버퍼별 RP/S를 DDMRP 식으로 바꾸고 p 순위 적용 | 실제 ERP 방식의 계획 우선순위 비교 |
| P4 | P3에 ETA 기반 실제 미충족 및 완전 자재 조건 점검 적용, 실제 요구와 순수 안전재고 요청 구분 | 실행 위험과 버퍼 경쟁 검증 |
| P5 | P4 후보로 제한하고 동일 예산에서 기존 부분 재실행을 사용해 do/hold 또는 실행 가능한 대체 배차의 전역 장부 차이로 최종 선정 | DOC가 후보 생성에만 쓰이고 화폐 비교가 독립적으로 작동하는지 평가 |

비교 팔의 세부 구현은 앞 절의 공개 계산법을 검증하려는 제안으로, Dynamics/SupplyOn 제품과 동일 엔진임을 주장하지 않는다. P3의 ADU는 P2와 같은 신규 요구 추정값을 쓴다. 목표 변화와 순위 변화가 함께 있으므로 P3을 추가 분해해 P3a(기존 목표 고정 + p 정렬) 및 P3b(DDMRP 목표 + P2 정렬)를 개발판에서 한 번 검증하면 기여 분리를 도울 수 있다. 현장 사례의 일수를 적용하는 감도 실험은 별도의 레버로 분리하고 P2의 분모 비교에서는 목표일수를 고정한다.

### F2. 독립 검증용 인공 fixture

모든 표 숫자는 직접 구성한 시험 입력이고 현장 측정치가 아니다. 기대값은 B절 산식과 사용자 제공 배치 규칙에서 계산한다.

| 테스트 | 입력 | 기대 결과 / 기각 조건 |
|---|---|---|
| F01 잔여 수요 | 발행 100, 실제 소모 0; 모든 틱에 결품 | 미소모 100. 0 수요 또는 정지 틱 수×100으로 바꾸면 실패 |
| F02 정상/미상 구별 | 실제 소비 0이며 발행 0인 휴일 vs 발행 데이터 누락 vs 발행 100인 결품 | 각각 known_zero, unknown, known_positive+censored. 모두 0으로 채우면 실패 |
| F03 요구 재발행 | 기존 발행 100 중 20 사용, 새 버전이 남은 필요 70으로 명시 변경 | 잔량 70. 기존 80에 70을 더하거나 새 70에서 과거 20을 다시 빼면 실패 |
| F04 상태 전이 | 계획 입고 40 → 출하 40 → 실제 수령 40 | 같은 40이 계획·운송·현재고에 동시에 더해지지 않음 |
| F05 ETA | 현재고 20, 틱당 신규 10(다음 틱부터), t+6에 입고 60; 입고 후 소비 | t+3에 첫 부족. 총 재고포지션 80만 보고 t+6까지 부족 없음으로 표시하면 실패 |
| F06 버퍼 공식 | B6의 인공 입력 lambda=100, L_d=2, f_L=f_V=0.5, O_c=1, MOQ=50 | M=150, RP=350, S=450. 단위·구역 중첩 오류가 있으면 실패 |
| F07 우선순위 공식 | I=100,O=50,D_q=90, RP=350,S=450 | N=60, 주문 390, p=13.333…; 실제 트럭 적재 가능량이 200이면 배송 후보 q≤200 |
| F08 음수 우선순위 | I=0,O=0,D_q=60,S=450 | N=−60, p=0, 제안 주문 510; 510개 입고를 이미 받은 것으로 보면 실패 |
| F09 실제 요구 경합 | A는 안전재고만 부족하고 B는 단독 보충으로 확정 작지 재개 가능. 차량 1대, 도착 가능성·비용 동일하다고 설정 | 안전재고의 순위보다 실제 작업 부족을 평가하는 후보가 존재해야 함; A를 기계적으로 강제하면 P4 설계 실패 |
| F10 공동 결품 | 한 배치에 A/B 각각 1개 필요. A=1,B=0. A 추가 10 vs B 추가 1 | B 후보만 즉시 완전 조합 증가 1. A 추가가 즉시 정지 해소 10으로 기록되면 실패 |
| F11 KPI | M=10,S=20; 합의 시점 재고 5,15,25,15; 같은 동안 일부 틱 정지 | VMI 준수 2/4=50%, 틱별 정지율은 별도. 분모를 배송 수로 계산하면 실패 |
| F12 가동일 | 5가동일의 캘린더에 휴무 2일 존재 | 5가동일과 5달력일을 구분. 달력 정보 없이 동일 수치로 처리하면 실패 |
| F13 원천 경합 | 공급사 동일 품목 10개, 2개 후보 각각 10개 필요 | 동시에 20개 약속 금지 |
| F14 종료 효과 | 납기 100, 종료 200, 수량·단가 1; 완료 150 vs 미완료 | 기존 장부 지각 50 vs 0, 발생분 지각 50 vs 100. 미완료를 더 싼 정책으로 오인하는 효과를 별도 표시 |
| F15 미래 누출 | 요구 100은 t+50에서 최초 공개. t에서 정책 호출 | 정책 입력의 당시 버전엔 100이 없어야 함. 평가 원장에는 정답으로 남길 수 있음 |
| F16 계획 비교 | 후보 배송을 기존 t+50에서 t+20으로 당김 | t+20 한 번만 입고. t+50에 같은 화물 재입고하면 실패 |

F01–F04의 실무 유사성: https://supportcenter.supplyon.com/system/files/content-public/document/9_vmi_tg_v1.7_en_r2022.pdf ; F02 및 F15의 데이터 의미 근거: https://catenax-ev.github.io/docs/Titan/standards/CX-0128-DemandandCapacityManagementDataExchange ; F06–F08: https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-buffer-profile-and-levels ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/priority-based-planning ; F11: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf . 나머지는 프로젝트 정의에서 도출한 반례다.

### F3. 기준판·보류판·수치 감도 및 실험 재현 규약

[제안] 기준판은 EU-LEIPZIG, 보류판은 Hyundai Asan으로 미리 선택한다. 지역·운송 구조가 다른 환경을 의도한 선정이며 해당 판의 실제 데이터가 연구자가 확인됐다는 뜻은 아니다. 개발 시드는 10001–10015, 봉인 Leipzig 보류 시드는 20001–20015, Asan 보류 시드는 30001–30015를 제안한다. 이미 프로젝트에 봉인된 시드가 있다면 그 계약을 우선하고 사전에 기록한다. 시드 15짝은 설계상 시작 크기이지 충분한 통계 검정력이 확보되었다는 뜻이 아니다. 효과 분산 및 필요한 표본 수는 not found(실험 전). 후속 외부 판을 모두 테스트할 경우 목록과 주 비교를 미리 정한다.

공통 초기 상태, 수요 공개 시각, 차량 수, 배차 가능 시간, 운전 규정, 도크 용량, BOM, 생산능력, 단가, 계획 업데이트 주기, RNG 외생 사건 매핑, 코드 및 판 해시를 봉인한다. 외생 사건을 키 기반 난수로 대응시켜 정책이 난수 호출 수를 바꾼 효과와 실제 정책 효과를 구분한다. 초기재고를 정책별 목표에 맞춰 공짜로 늘리지 않는다.

감도 시험은 공급사 사례 수치를 조건부 참조로만 사용한다.

- 상류 산출품의 1/2/3일 가정(Charleston 사례 참조): 가동일/달력일 기준을 미리 정하고 실제 계약 추정값으로 표시하지 않음.
- 5가동일 보호 설정(OPmobility 계약 사례 참조): 원재료와 완제품의 재고 역할을 구분하고 서로 다른 목표가 전역 네트워크에 미치는 영향을 시험.
- f_L/f_V는 문서 범위에서 개발판 저/중/고 예시를 정함. 예: 0.3/0.5/0.8. 이는 실험용 대표값이며 각 공장에 적합한 계측치는 not found.
- 원래 보충/갱신 주기 vs 1가동일 계획 검토: 일간은 현장 사례/벤더 설명에 있는 주기이나 TAKT 차량 디스패치의 30초 시간 해상도 자체를 변경하지 않음.
- 입고 지연, 공급사 생산중단, 다른 필수 부품 결품, 진짜 무수요, 미래 계획 변경의 고정 fixture를 만든다. 원래 시드판의 자연적 결품과 인위적 결품을 별개 집계한다.

지원하는 사례 URL: https://www.supplyon.com/en/customers/case-study-bosch-vendor-managed-inventory/ ; https://www.opmobility.com/wp-content/uploads/2024/07/lsm-scm-420-supplier-logistics-manual-20240521.pdf ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-buffer-profile-and-levels . 구체적인 시드와 시험 선택은 승인 전 연구 설계값이다.

### F4. 관측량 및 채택 기준

주 평가에는 프로젝트의 총비용 및 기존 정시율 판정 계약을 그대로 사용하되, 알려진 종료 지각 비용 검열 때문에 열린 작업의 발생분을 포함한 별도 장부를 같이 계산한다.

$$
C^{acc}_{late}(T)=\sum_{o:d_o\le T}
r_o Q_o\,[\min(c_o,T)-d_o]^+,
$$

d_o: 납기 [틱], c_o: 완료 시점 [틱], 미완료는 +∞로 처리, Q_o: 작지 수량 [개], r_o: 지각 단가 [비용/(개·틱)]. 종료 시점까지 발생한 비용만 뜻하며 이후 남은 지각비까지 예측한 것은 아니다. 같은 작지의 완료 시 지각 비용에 이것을 중복 더하지 않고 원래 항목을 대체하는 그림자 장부를 만든다. 사용자 문제의 장부 정의를 바탕으로 도출한 평가식이고 외부 기업 표준으로 주장하지 않는다.

짝 효과를 시드 s별로 계산한다.

$$
\Delta C_s=(C_{new,s}-C_{P0,s})/C_{P0,s},\quad
\Delta O_s=100(OTIF_{new,s}-OTIF_{P0,s}).
$$

C_P0>0일 때 상대 비용을 계산하고 아니면 절대 차이를 병기한다. OTIF 단위는 비율 0–1이고 ΔO는 percentage point. 표준오차는 시드 짝 간 표준편차를 sqrt(n)으로 나누며, 주 지표와 비교 팔을 사전 지정한다. 기존 프로젝트 짝 판정 계약의 허용 마진은 제공되지 않았으므로 값을 발명하지 않는다. n이 작거나 분포가 비대칭이면 짝별 결과 및 구간 민감도를 함께 보고한다. 선행 조사에 짝 통계의 방법 근거가 정리돼 있다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q109/webgpt.md .

| 평가 항목 | 판정 방법 |
|---|---|
| 요구 신호 | 발행 요구와 소모 차이가 결품 시 살아있는지, 취소 및 0 수요는 정확히 처리하는지 |
| 보충 우선순위 | 후보별 p, 실제 첫 부족, 단독/묶음 완전 자재, 가용시간 기록; 대체 운송에 대한 국소 순위 regret 측정 |
| 재고 목표 | VMI 준수율 및 과다 재고 노출, 상류 투입/산출 및 조립 구분 |
| 경제·서비스 | 원 장부와 발생분 지각 장부, 정지비 분해, 정시율, 미완료 작지, 차량비와 재고비 |
| 안전·운영 | 법규 위반, 수령 능력/적재/원천재고 위반, 새 차단 작지, 배차 계산시간 |

**기각 및 보류 기준(사전등록 제안).**

1. 보존, 0/미상 구별, 공동 자재, 비선견성 fixture 하나라도 실패하면 구현을 기각한다.
2. P2가 P1 대비 결품 구간의 미충족 신규 요구 복원 오차를 줄이지 못하거나 취소/진짜 무수요를 지속적으로 양의 수요로 만드는 경우, 해당 검열 보정 방식을 기각한다. 단, 외생 계획 정답이 없는 실제 내생 요구에서 정확도를 직접 계산할 수 있다고 주장하지 않는다.
3. P3이 더 높은 버퍼 준수율을 얻더라도 P2보다 비용·정시율이 계약 밖으로 악화하거나 차량을 무의미하게 안전재고에 집중시키면 DDMRP 점수를 배차의 단독 목표로 사용하는 방안을 기각한다.
4. P4/P5가 원 장부에서는 유리하지만 발생 지각 장부에서 개선이 사라지면 종료 검열 인공효과로 분리하고 채택을 보류한다.
5. Leipzig 보류판만 통과하고 Asan 보류판에서 계약을 위반하면 공통 정책의 전이 가설을 기각한다. 해당 판에서만 유효할 가능성은 별도 기록한다.
6. 비용 및 정시율의 짝 불확실성 구간이 사전등록 비열등 경계를 가로지르면 불충분으로 표시한다. 두 지표 중 한쪽의 개선만으로 통과시키지 않는다. 안전·법규와 신규 차단 작지 조건도 기존 계약대로 평가한다.

실제 수치 결과, 통과 여부, 보류판 효과, 계산시간 개선: not found(본 조사에서 시뮬레이터 실행 안 함).

### F5. 구현·재현에 남길 최소 자료

    at_plan_update(t):
        accept_only_visible_release_revisions()
        reconcile_unique_open_material_requirements()
        update_adU_from_new_forward_requirements()
        choose_stage_item_contract_and_buffers()

    at_dispatch_event(t):
        read_physical_stock_and_unique_committed_receipts()
        project_unconsumed_requirements_by_due_bucket()
        classify_unknown_zero_backlog_and_stock_alerts()
        calculate_net_flow_and_priority_for_buffered_items()
        generate_feasible_replenishment_and_alternative_actions()
        check_eta_and_joint_material_availability()
        rank_candidates_with_frozen_rule()
        if branch_budget_enabled:
            evaluate_same_state_ledger_difference_for_finalists()
        reserve_only_the_selected_shipment()
        record_data_version_and_decision_reason()

이 의사코드는 독자적인 TAKT 제안이며 ERPNext 또는 Microsoft의 소스 코드를 복제한 것이 아니다.

| 재현 파일/로그 역할 | 최소 열(실제 파일 생성은 이번 보고서 범위 아님) |
|---|---|
| demand_release | id/revision/published_tick/required_tick/new_qty/open_qty/cancelled/consumed |
| inventory_projection | plant/item/stage/bucket/actual_qty/committed_inbound/planned_candidate_inbound/open_demand/projected |
| buffer_policy | config_version/site/item/calendar/ADU_source/L_d/M/RP/S/f_L/f_V/order_cycle |
| priority_decision | snapshot/action/qty/ETA/priority/buffer_gap/first_shortage/joint_feasibility/source_stock |
| shipment_events | shipment_id/quantity/status/visibility_time/supersedes/received |
| pair_results | board/seed/arm/original_cost/accrued_late_cost/OTIF_num/den/DA_num/den/VMI_num/den/violations/compute_time |
| preregistration | baseline_hash/policy_hash/seed_split/budget/primary_comparison/margins/falsification_rules |

정상 상태 데이터 수집 및 판정 결과는 다른 팔과 동일 방식으로 기록한다. 목표 설정의 신뢰도를 데이터 출처 및 버전과 함께 표시한다. 실무 참고 근거: https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf .

## G. 근거의 경계 및 조사 한계

- 확립된 정의/규약: 자동차 VMI의 min/max 합의 및 별도 성과 측정, 요구·운송·수령의 구분, Catena-X의 명시적 0과 미상 구분, IATF의 연속공급 비상계획 및 검증. 이들의 권한은 각각 협회 권고/교환규약/품질경영 요구의 범위다. 출처: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://catenax-ev.github.io/docs/Titan/standards/CX-0128-DemandandCapacityManagementDataExchange ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf .
- 확인된 상용 기능: 미소모량, 계획 입고를 포함한 재고 전망, ADU 산정 방식 선택, min/max, 우선순위 및 안전재고 예약. 제품 기능의 존재를 실제 산업 전반의 보급률이나 성능 입증으로 해석하지 않는다. 출처: https://supportcenter.supplyon.com/system/files/content-public/document/9_vmi_tg_v1.7_en_r2022.pdf ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/coverage-settings ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/priority-based-planning .
- 실무 사례: Bosch, OPmobility, ZF, Kongsberg 등의 서로 다른 계약/운영 수치 및 DDI 사례. 전역 비교의 동일 기준·검열 보정 성능·현행 5개 지정 판의 수치는 not found. 자료의 계약 요구와 실제 달성, 제품 계산 예와 공장 실적, 최대 홍보효과와 일반적인 효과를 구분했다. 원문 링크는 C절 표 참조.
- 이번 연구에서 개인적으로 결정한 범위: 실제 수요 우선, DDMRP를 비교 팔로만 도입, 시간 경계와 KPI의 분리, 보호된 재고 예외 처리, 개발/보류 시드 및 Asan 보류판 선택, 발생분 지각 그림자 장부. 이 결정은 제안이며 사용자가 확정한 제품 사양이 아니다.
- 접근의 한계: 선행 보고서는 GitHub 플러그인으로 읽고 목차·출처를 추출해 중복을 줄였다. LK03과 VW 4984, IATF FAQ의 관련 PDF 페이지 이미지는 확인했다. OPmobility, ZF, NORMA, Kongsberg, SupplyOn 및 VW 운송 EDI 일부 PDF는 공개 텍스트를 읽었으나 페이지 이미지 호출은 캐시 오류로 실패했다. OPmobility의 실제 이미지 내 예시 표는 검증하지 못했으므로 본문에 명시된 계약 기준만 사용했다. 일부 Microsoft Learn 페이지는 도구에서 인증 안내와 함께 문서 본문을 제공했다. 전체 유료/등록 기반 표준과 실제 기업 ERP를 열거나 인증받아 실행하지 않았다. Catena-X 스키마 직접 다운로드/실행 및 ERPNext 코드 실행도 하지 않았다. 공개 라이선스가 확인된 코드와 저작권이 있는 문서의 재사용 조건을 구분한다.
- 검증 한계: 업체 원시 데이터나 실제 물류 비용 장부의 대조 실험은 확보하지 못했다. 지정 저장소의 시뮬레이터 코드는 수정·실행하지 않았다. 검증 절차와 인공 반례는 결과가 아니라 테스트 설계다. 특정 보충 계수나 개선률을 사실로 채택하지 않는다.

## H. 이 시각이 우리 사례에서 바꾸는 것 — 최종 권고

| 우리 사례의 변경 | 지원하는 출처 URL |
|---|---|
| 1. 실소비와 발행 요구 잔량을 분리해 0 소비가 0 요구로 기록되는 경로를 제거한다. | https://supportcenter.supplyon.com/system/files/content-public/document/9_vmi_tg_v1.7_en_r2022.pdf ; https://catenax-ev.github.io/docs/Titan/standards/CX-0128-DemandandCapacityManagementDataExchange |
| 2. 상류 투입재·산출품·조립 버퍼의 품목별 min/max 및 시간 단위를 계약처럼 버전 관리한다. | https://www.zf.com/brazil/media/media_in_/documents/portal_de_fornecedores/cg_compras_diretas/Global-Logistics-Directive-_GLD_.pdf ; https://www.normagroup.com/content/dam/normagroup-com/en/global/about-us/purchasing/NORMA-Group-Supplier-Logistics-Manual-v2.pdf |
| 3. DDMRP 전방 ADU와 net flow/max를 값싼 비교 우선순위로 시험하되 화폐 가치로 쓰지 않는다. | https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-buffer-profile-and-levels ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/priority-based-planning |
| 4. 운송 확정·출하·수령을 고유 사건으로 연결하고 실제 작업 부족과 안전재고 보충을 구분한다. | https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/safety-stock-pegging |
| 5. 표준 납품 정확도와 VMI 범위 준수율을 기존 작지 정시율·정지비와 분리 계측한다. | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| 6. 현장 계약의 1–3일, 5가동일은 위치·분모를 명시한 감도 조건으로만 쓰고 보류판에서 반증한다. | https://www.supplyon.com/en/customers/case-study-bosch-vendor-managed-inventory/ ; https://www.opmobility.com/wp-content/uploads/2024/07/lsm-scm-420-supplier-logistics-manual-20240521.pdf ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf |
| 7. 공개 ERPNext 및 VMI 교육 사례로 원장/계산의 단위 테스트를 수행한 뒤 실제 배차 경제성을 별도 짝 실험으로 검증한다. | https://docs.frappe.io/erpnext/projected-quantity ; https://github.com/frappe/erpnext/blob/develop/erpnext/stock/doctype/bin/bin.py ; https://supportcenter.supplyon.com/system/files/content-public/document/9_vmi_tg_v1.7_en_r2022.pdf |
