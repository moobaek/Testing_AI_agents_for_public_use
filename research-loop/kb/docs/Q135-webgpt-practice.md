---
id: Q135-webgpt-practice
question_id: Q135
domain: logistics
source: webgpt-practice
title: 확률적 재고 경로 문제 — 보완 품목과 차량 대수 한도
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — Claude 가 이웃 연구 갈래에서 뽑음(그록 탐색은 시간 초과)
---
# Q135 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q135 심화 보고서 — 자동차 인바운드 물류에서 확률적 재고·생산 경로 최적화를 실제로 운영하는 방법

- 조사일: 2026-11-29 (한국 시간).
- 질문: 여러 보완재 부품과 제한된 차량을 가진 확률적 재고 경로 및 생산 경로 문제에서 현장 운영 방식, 표준·가이드라인·벤더 구현, 관측 수치, 공개 검증 자산, TAKT의 반증 가능한 시험을 조사한다.
- 선행 보고서 확인: master의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q135/webgpt.md (읽은 blob SHA 9d8fcfeb673572e2974481a1ecfce56022e4ccba). 이미 IRP/PRP/ARP/ATO의 학술적 분류, 확률계획, ALNS, Renault 산업 인스턴스, Coelho/HEC/DIMACS 벤치마크, 종료 장부 및 짝 비교를 상세히 설명했다. 본문은 이를 다시 문헌 조사하지 않고, 실제 납품 계약·EDI·계획 동결·MRP/PP/DS·TMS·도크·현장 운송·납품 정확도·실행 가능한 휴리스틱의 관점에서 보완한다.
- 조사 방법: 일반 웹 검색으로 표준 발행기관, 규제기관, OEM 보도자료, 공급계약 공개 문서, 공급망 솔버 공식 도움말, 산업 사례 연구의 발행기관 원문, 오픈소스 및 데이터 라이선스를 확인했다. Deep Research 미사용.
- 증거 표시: **규범/규정** = 적용 대상이 명시된 표준·협회 권고·법령·계약 규칙(법적 강제력은 서로 다름); **제품 명세** = 벤더가 문서로 제공하는 기능, 실제 사용률이나 효과의 독립 검증 아님; **현장 보고** = 특정 사업장·기업·연구 사례의 수치, 다른 기업으로 일반화 불가; **권고/가설** = 본 보고서의 TAKT 설계 및 시험안, 아직 실행하지 않음; **not found** = 이번 조사에서 해당 조건의 공개 증거를 확인하지 못함.
- 범위: 프로젝트 브리프와 사용자 명세(24,780틱/Leipzig 약 8.6일, 1틱=30초, 보완재 동시 필요, 유한 차량, 정지·지각·운송·재고 장부, 짝 시드)를 내부 실험 조건으로 사용한다. 외부 실측으로 취급하지 않는다. 생산 순서와 차량 소유·운전자 교대는 현재 활성 엔진 규칙으로 고정하고, 별도 명시된 팔에서만 변경할 것을 가정한다. 실제 코드 감사나 시뮬레이션 실행은 하지 않았다.

## 0. 결론: 전역 확률 최적화보다 먼저 '실행 가능한 계획과 예외 복구'를 기준으로 세운다

**현장 관점의 최우선 권고는 정규 투어 + 확정/예측 수요 + BOM 부족의 하류 연결 + 사건 기반 예외 복구라는 네 층을 분리하는 것이다.** 기존 연구의 보완재 기반 결합 투어 및 확률 롤아웃은 이 구조 위에서 검증한다. 정규 투어가 항상 최선이거나, 스팟 운송이 언제나 효율적이라는 주장은 하지 않는다.

이 권고의 직접 근거는 다음과 같다.

- 자동차 공급사와 OEM 사이에서는 DELFOR, DELJIT 등으로 배송 필요량과 시점을 교환하며, 확정 지시와 미래 예측이 함께 전달되거나 별도로 관리된다. VDA 4984(2022), 4985(2023) 및 Odette 주문 가이드: https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 ; https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 ; https://www.odette.org/process/ordering
- SAP 생산계획은 BOM 단계 간 수요·입고를 연결하는 pegging과 자원/자재 가용성을 다루고, 운송계획은 차량용량과 운송 요구를 별도로 처리한다. 기존 운송계획에 신규 운송단위를 삽입하고 도착 지연을 재계획하는 기능도 문서화되어 있다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/02e4ab50135e0c0be10000000a423f68.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/4918f3521f979a72e10000000a4450e5.html?locale=en-US&state=PRODUCTION&version=2023.latest
- PTV Logistics의 Renault 고객 사례에는 정규 경로로 운송하는 흐름이 약 85%, 나머지가 스팟 운송이라는 설명이 있다. 이는 차량 비중이나 모든 OEM의 정책이 아니다. https://www.ptvlogistics.com/en-us/about/our-customers/Renault
- Odette/AIAG의 LK03은 단순 완제품 주문 정시율과 다른 부품 납품 정확도를 정의한다. VMI는 재고 범위 준수로 따로 평가할 수 있다. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

따라서 본 보고서는 실제 적용 후보로 다음 세 가지를 추가한다: (1) 최소-최대 재고 + 확정 콜오프 + 정규 경로를 갖는 강한 현장형 대조군, (2) pegging에 기초한 부족 예외 목록 + 제한 차량의 재삽입/재배정, (3) 동일한 예외 후보 및 실행 제약 하에서 평균 예측 대 확률 예측을 비교하는 검증. 하나의 SKU 부족 점수만 개선하는 실험보다, 주문 정보의 버전·정규 계획을 깨는 횟수·도크 대기·미충족 수요·차량 법규를 함께 검사해야 한다는 것이 현장 관점의 추가 결론이다.

**not found:** ISO/IEC/VDA/VDI/ASTM/SAE 등에서 확률적 다품목 보완재 IRP/PRP의 구체적인 목적함수, 30초마다 실행할 최적 배차 알고리즘, 보편적인 line-stop 요율, 최적 트럭 수, 특정 OEM의 전체 공개 BOM-재고-작지-차량-원가 데이터까지 규정한 표준은 확인되지 않았다. 아래 표준들은 정보·계약·성과측정·제약의 출처이지 최적 정책의 인증 기준이 아니다.

## 1. (a) 현장에서 무엇을 결정하며, 언제 무엇을 아는가

### 1.1 운영 단위: 공급 개념을 품목-발지-착지별로 구분

Odette의 주문 가이드는 생산부품의 장기 공급 기본계약과 실제 납품 스케줄을 분리한다. Toyota의 공식 연혁은 복수 공급자 순회 수거를 milk run으로 설명하며, 운송 포장 단위와 조달 방법의 변화도 기록한다. https://www.odette.org/process/ordering ; https://www.toyota-global.com/company/history_of_toyota/75years/data/automotive_business/production/logistics/production_parts/index.html

| 공급/운송 개념 | 현장 의사결정 | TAKT에서 필요한 정보 및 모델 구분 | 원전 |
|---|---|---|---|
| 확정 납품 지시(call-off) | 품목·수량·요청 시점에 맞춘 출하/입고 | 고정 운송요구 ID, 현재 유효한 릴리스, 납품 창 | https://www.odette.org/process/ordering |
| VMI(공급자 재고관리) | 계약 범위에 재고 유지; 보충 시점·수량은 공급자 결정 | 품목별 최소/최대, 측정 시각, 실제 가용재고, 확정 입고 | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| JIT | 생산에 맞춘 필요량과 필요 시점의 공급 | 생산 소비 일정, 요청 시각, 버퍼, 예정 도착과 지연 | https://www.toyota-global.com/company/history_of_toyota/75years/data/automotive_business/production/system/change.html |
| JIS(순서 공급) | 조립 순서에 맞추어 모듈/부품 공급 | sequence ID와 버전, 필요한 순번, 수량, 하차 및 사용 가능 시각 | https://www.skoda-storyboard.com/en/press-releases/skoda-auto-opens-automatic-small-parts-warehouse-at-main-plant-in-mlada-boleslav/ |
| 정규 밀크런 | 여러 공급처를 정기 방문하고 묶어 수거 | 노선/차량/발차 주기, 출발·귀환 또는 종료 위치, 반복 슬롯, 포장량 | https://www.toyota-global.com/company/history_of_toyota/75years/data/automotive_business/production/logistics/production_parts/index.html |
| 예외/스팟 운송 | 차질 발생 시 별도 수송력 또는 정규계획 수정 | 예외 사유, 필요 시각, 허용 차량 및 추가비, 승인/실패 기록 | https://www.ptvlogistics.com/en-us/about/our-customers/Renault |

JIT는 무조건 재고 0이라는 제약이 아니다. Toyota의 JIT 기원 문서는 부족과 과잉을 모두 피하면서 부품을 필요한 때 공급하려는 목표를 설명한다. TAKT에서 모든 공장을 같은 min/max 또는 같은 고정 밀크런으로 묶을 근거는 없다. 공급 개념은 같은 네트워크 안에서도 혼재할 수 있는 정책 파라미터로 설계한다. 출처: https://www.toyota-global.com/company/history_of_toyota/75years/text/taking_on_the_automotive_business/chapter2/section4/item5.html ; https://extra-na.continental-corporation.com/apportal/docs/auto/log_gen/gscc-v14.pdf

Continental Automotive의 GSCC(2018.14, 공개 공급계약 템플릿, 제6절)는 CMI, VMI, JIT 공급 모델을 구별한다. 과거 템플릿의 JIT는 주 3회 이상 배송, 동결기간 없음이라는 조건을 제시했다. 이는 특정 계약 템플릿의 규칙이지 현대 모든 Continental 공장이나 산업 전체의 수치가 아니다. 계약의 당사자·지역·기간·예외에 따라 별도 설정한다. https://extra-na.continental-corporation.com/apportal/docs/auto/log_gen/gscc-v14.pdf

### 1.2 표준이 규정하는 정보 교환과 평가의 경계

| 발행 주체 / 문서·연도 | 확인된 적용 범위 | 본 연구의 활용 / 적용 한계 | 원문 URL |
|---|---|---|---|
| AIAG·Odette, Global MMOG/LE v6 | 공급망 관리 역량 자가평가와 개선, 역량·생산계획·리스크 | 공급계약, 예외관리, 운송, 계측의 체크리스트. IRP 알고리즘 처방 아님 | https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
| VDA 4984 v3.0 (2022-03) | EDIFACT 기반 납품 스케줄 전송, OEM→공급자→상류 공급자 | 수요의 공개 시점·버전과 계층 전달 | https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 |
| VDA 4985 v3.1 (2023-04) | EDIFACT 기반 JIT 납품지시 전송 | 확정 지시와 계획 변경을 이벤트로 모델링 | https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 |
| Odette Joint Automotive Delivery Forecast JM01 및 JIT Instructions JM02 (v2025, 2026-02 발행) | DELFOR D.04A 및 DELJIT D.18A 메시지 구현 가이드 | 예측/확정 릴리스의 구분. 정확한 segment mapping은 등록 후 본문 확인 필요 | https://www.odette.org/resources/ordering |
| Odette OM03 EXHAND/EXHRSP, OM04 CALDEL, OM05 SYNCRO (2022) | 납품 스케줄 예외, 콜오프 및 동기화 메시지 | 예외 발생·응답·순서 납품을 기록. 세부 segment는 not found | https://www.odette.org/resources/digital-messaging |
| Odette·AIAG LK03 v2.01 (2020-05) | 공급망 납품 정확도 및 일탈의 공통 지표 | 작지 정시율과 별도 운송 KPI, VMI 적합도 | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| ISO 22400-1:2014 (2025 확인) | IEC 62264-1에서 정의한 제조운영관리 KPI의 공통 개념·구성·사용 | 생산정지 시간과 물류 운송성과의 정의·단위·집계 구분. 본문 유료 규격의 상세 수식은 not found | https://www.iso.org/standard/56847.html |
| GS1 EPCIS 2.0 계열 | 물리 공급망 사건의 가시성 데이터 교환 | 출하·입고·생산 전환 등 사건의 대상/시각/위치/업무 맥락 기록. TAKT의 실제 lot 추적 구현을 주장하지 않음 | https://www.gs1.org/standards/epcis ; https://support.gs1.org/support/solutions/articles/43000755325-what-is-electronic-product-code-information-services-epcis- |
| ASCM SCOR Digital Standard RL.1.1 | 고객 완전 주문 충족(perfect order) | 수량·시간·품질·문서 등을 결합한 상위 성과 지표; TAKT 작지 OTIF와 동치 아님 | https://scor.ascm.org/performance/reliability/RL.1.1 |

VDA/Odette 가이드는 기업 간 통신의 의미를 맞추고, MMOG/LE는 업무역량을 평가하며, ISO 22400은 제조운영 지표의 정의 틀을 제공한다. 세 종류 모두 수리적 IRP의 특정 휴리스틱을 지정한다고 해석해서는 안 된다. SEMI·SAE·ASTM·VDI에서 이 질문과 동일한 자동차 인바운드의 확률적 재고-생산-차량 공동 최적화 규범: not found. 범위가 다른 설비 표준을 억지로 포함하지 않았다.

### 1.3 관측된 자동차 OEM 계획의 시간 구조

Jonsson, Öhlin, Shurrab, Bystedt, Muhammad, Verendel (2024), “What are the root causes of material delivery schedule inaccuracy in supply chains?”, International Journal of Operations & Production Management, 44(13), 34–68. OEM 현장 담당자와 연구자가 함께 수행한 혼합방법 사례 연구. DOI https://doi.org/10.1108/IJOPM-12-2022-0806 ; 대학 공개 원문 https://research.chalmers.se/publication/539509/file/539509_Fulltext.pdf

| 사례에서 관측된 값 | 단위/범위 | 전이 조건 |
|---|---|---|
| 10개 조립공장 | 해당 OEM의 전 세계 사업장 | 조사 기업의 규모이지 TAKT 차량수 아님 |
| 60주 MRP 계획 지평, 매일 갱신 | 일 단위 계획 버킷 | 8.6일 평가 기간과 다르다. 장기 예측 입력과 단기 평가를 분리 |
| 다음 2일 콜오프 동결 | 해당 사례의 firm call-off 수량 | 다른 OEM·품목의 공통 기준 아님 |
| 2일 인바운드 safety lead time | 해당 기업의 계획 버퍼 | 실제 모든 트럭 운송시간에 2일을 더하지 않는다 |
| 차량 주문 확정 3~4주 전, 조립순서 고정 2주 | 제품 구성/생산 일정 | 제품 확정과 공급자별 순소요 확정을 혼동 금지 |
| 2017~2019년 약 1,650만 스케줄 기록, 약 63만 그룹 | 부품번호·납품 주소·납품 주별 그룹 | 트럭 경로·실제 도착·원가 행 수가 아니다 |

표의 수치 원문: 위 논문 §3.2 https://research.chalmers.se/publication/539509/file/539509_Fulltext.pdf . 사례의 결과는 제품 복잡도·계획 단계에 따라 계획오차 영향이 달라짐을 보고했다. 이를 이유로 TAKT에서 실제 미래의 모든 작지를 알고 있거나 반대로 모든 미래 수요를 동일한 독립 난수로 가정하지 않는다. 실제 원본 거래 데이터 다운로드 및 라이선스: not found. 논문 자체는 CC BY 4.0 (출판사 https://doi.org/10.1108/IJOPM-12-2022-0806), 원자료의 라이선스와 별개다.

Odette는 중장기 수요 전망의 한 예로 통상 6~12개월을 언급한다. 이것 역시 모든 차량 배차의 계산 지평이나 동결기간이 아니다. https://www.odette.org/process/ordering

### 1.4 TAKT에 넣을 상태 계약(제안)

최적화 요청의 입력은 항상 특정 시점 t에 저장된 공개 상태 스냅숏이어야 한다. 아래는 표준의 취지를 반영한 프로젝트용 최소 데이터 계약으로, 표준 메시지 스키마 자체는 아니다.

| 객체 | 권고 필드와 단위 | 갱신 주체/사건 |
|---|---|---|
| requirement | req_id, part, plant, quantity[개], requested_window[tick], release_tick, revision, status=forecast/firm/cancelled, supply_mode, sequence_id(optional) | 구매/생산계획의 릴리스 |
| supply | source, part, usable_on_hand[개], reservations[개], expected_receipt_qty[개], available_tick, estimate_version, confidence | 공급공장 완료/재고, 운송계획 |
| order/BOM | work_order_id, product, due_tick, remaining_qty, BOM version, batch size, predecessor operation | 생산계획, 실제 작업 |
| freight_unit | shipment_id, part, quantity, container_type/count, mass[kg], space[m³ 또는 팔레트 위치], earliest_pickup, delivery_window, status | 보충 요청 생성/승인 |
| vehicle/driver | vehicle_id, driver_id 또는 고정 배정 식별자, position, available_tick, load, legal counters, shift, committed_stops | 이동·상하차·휴식 |
| dock | site, slot, capacity[동시 처리 차량 수], service duration, reservation_id, gate_arrival_tick, unload_done_tick | 게이트·도크 일정 |
| event | event_id, occurred_tick, known_tick, object_id, site, event_type, source_id, before/after, revision | 실제 발생과 정보 도달을 분리 |

정당화: VDA/EDI의 납품지시, SAP pegging의 요구-공급 관계, SAP TM의 처리자원 제약 및 GS1의 사건 가시성. https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/02e4ab50135e0c0be10000000a423f68.html ; https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/c5e165f3a1974bbdafa35108c2689c76.html ; https://support.gs1.org/support/solutions/articles/43000755325-what-is-electronic-product-code-information-services-epcis-

확률적 계획에서 known_tick ≤ t인 정보만 사용한다. 미래 예측은 현 시점에 공개된 버전만 허용한다. 실제 공급 완료가 아직 발생하지 않았으면 예정 입고이지 물리적 재고가 아니다. 이전 콜오프 버전은 덮어쓰지 않고 이력으로 남기되 중복 확정 요구로 합산하지 않는다. TAKT에는 입고 후 실물 lot 식별이 없으므로 pegging ID는 수량 할당·계획 추적 ID이지 개별 부품의 물리 계보가 아니다. 이는 본 프로젝트 제약 및 제안이며 표준 적합성 인증이 아니다.

## 2. (b) 현장형 표준 방법 및 모형

### 2.1 최소-최대 보충: 반드시 비교할 강한 기준선

Oracle Fusion Cloud SCM Inventory Management 25D의 “How Min-Max Planning Replenishment Quantities Are Calculated”는 물리재고에 유효 입고를 더하고, net demand 옵션에 따라 미충족 수요를 차감한 뒤 최소치보다 낮으면 최대치까지 보충하는 규칙을 제공한다. 주문 최소/최대 및 고정 배수를 적용한다. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/famml/how-min-max-planning-replenishment-quantities-are-calculated.html

동일 문서의 순소요 차감형을 TAKT 변수로 표현하면:

$$
A_{ip}(t)=I^{net}_{ip}(t)+O_{ip}(t;c_s)-D_{ip}^{open}(t;c_d).
$$

$$
q^*_{ip}(t)=
\begin{cases}
U_{ip}-A_{ip}(t),& A_{ip}(t)<L_{ip},\\
0,& A_{ip}(t)\ge L_{ip}.
\end{cases}
$$

| 변수 | 정의와 단위 |
|---|---|
| i,p,t | 공장, 품목, 현재 틱 |
| I^{net} | 해당 범위에서 보충계획에 포함 가능한 물리 재고[개], 사용 불가품 제외 |
| O(t;c_s) | 공급 컷오프 c_s까지 정책이 포함하는 공개된 미입고 공급량[개] |
| D^{open}(t;c_d) | 수요 컷오프 c_d까지 포함하는 미충족 수요량[개] |
| L,U | 품목-공장별 최소/최대 재고 위치 기준[개], 0≤L≤U |
| q* | 주문 제안량[개]; 실제 운송 확정량과 구별 |

Oracle에는 수요 차감을 하지 않는 옵션도 있으므로 A의 정의를 실험마다 명시한다. 동일 예약을 I^{net}과 D에서 중복 차감하지 않는다. 확정 납품의 부족을 계산하는 데 소비율 대신 버전된 주문·BOM 계획을 사용할 수 있다. 포장 단위 b_p[개/상자]를 별도 둔 제안 구현:

$$
q=b_p n,\quad n\in\mathbb Z_{\ge0},\quad
q_{\min}\le q\le q_{\max}\quad(q>0).
$$

$$
q=\arg\min_{q\in\mathcal Q_{ip}(t)}|q-q^*_{ip}(t)|.
$$

여기서 허용 집합 Q에는 실제 보충 허가량, 공급 가능 수량, 창고 상한, 포장배수 제약을 넣는다. 위 argmin과 동점 처리(작은 양 우선)는 TAKT 제안이며 Oracle의 내부 순서 복제 아님. q*>0인데 집합이 비어 있으면 예외 목록에 남긴다. 차량 부족 때문에 계획을 승인하지 못한 요청을 삭제하지 않는다. 이동 중 수량은 A에는 포함 가능하나 배치 시작 가능량에는 포함하지 않는다.

Oracle의 문서 예제는 재고 25, 입고 예정 50, 미충족 90, 최소 100, 최대 500인 경우 수요 차감형 A=-15, 보충 제안 515를 제시한다. 수요 차감 없는 경우에는 A=75, 제안 425이다. 이는 설명용 숫자이지 실제 공장 재고 수준이 아니다. 위 URL로 단위시험에 사용할 수 있다.

**현장적 차이:** 보충량을 만드는 규칙과 차량에 싣는 규칙을 분리한다. VMI 품목에 min/max를 쓰고 확정 지시 품목은 유효 콜오프를 요청 생성의 기준으로 쓴다. 조립에 필요한 부품의 동시 도착과 공유 차량 경쟁은 이 단순 기준선에서 별도로 해결해야 한다. 근거: LK03 §2.1.7 및 Oracle min-max, 위 출처.

### 2.2 BOM 연결: MRP/pegging/가용성 점검

SAP S/4HANA PP/DS(2025 FPS01/FPS02 공식 문서)는 재고 및 예정 입고를 요구에 배정해 BOM 단계 간 연결을 추적하고, 지연·자재 부족을 표시하며 상세 생산계획에서 자원·부품 가용성을 고려한다고 명시한다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/02e4ab50135e0c0be10000000a423f68.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/4133c95360267614e10000000a174cb4-1590.html

SAP는 pegging과 순소요 계산을 구분한다. 순소요 계산은 부족을 찾아 공급 제안을 만들고, pegging은 이미 있는 수요와 공급을 연결한다. 동적 pegging은 가용 시점 및 요구 순서를 고려한다. https://help.sap.com/docs/PRODUCT_ID/f899ce30af9044299d573ea30b533f1c/892ac95360267614e10000000a174cb4.html?locale=en-US&state=PRODUCTION&version=latest

TAKT 제안: 작지 o의 다음 배치가 부품 p를 b_{op}[개/배치] 필요로 할 때, k번째 공급 이벤트 r의 q_r[개] 중 o에 계획상 할당되는 수량을 a_{rop}[개]로 기록한다. 공급 가능 예상 시각 e_r, 작지의 희망 생산개시 시각 s_o를 별도로 둔다.

$$
0\le a_{rop}\le q_r,\qquad
\sum_{o:p(o,r)=p} a_{rop}\le q_r .
$$

여기서 r은 특정 품목·장소에 해당하는 공급 이벤트이므로 같은 수량을 여러 작지에 할당하지 않는다. o의 다음 배치에 필요한 품목 집합 P_o와 현재 할당 가용재고 i_{op}를 사용하여 부족 예상량:

$$
B_{op}(u)=\left[b_{op}-i_{op}-\sum_{r:e_r\le u}a_{rop}\right]^+,
\qquad
u_o=\inf\{u:B_{op}(u)=0,\ \forall p\in P_o\}.
$$

u_o는 알려진 일정대로 모든 필요한 부품이 마련될 것으로 예상되는 최초 시각[틱]. 해당 부품을 다른 배치가 소비하지 않도록 예약 일관성이 있어야 하며, 라인 가용성·이전 공정·셋업은 별도 조건이다. 끝까지 부품이 모이지 않으면 u_o=∞로 예외 표시한다. 생산 시간 L_o[틱]가 별도로 있을 때 s_o+L_o가 납기를 넘는지는 다른 위험 신호다. 이 수식은 SAP의 내부 수식이 아니라, 문서화된 pegging과 부족 알림을 TAKT에 대응한 제안이다.

상류 지연의 전파는 의존 그래프로 나타낸다. 원재료의 부족으로 중간품 작지가 늦어지면 그 출고 공급 이벤트 e_r가 변경되고, 해당 이벤트에 pegging된 하류 작지의 u_o가 다시 계산된다. 변경이 닿는 연결을 따라 갱신하며, 루프가 있으면 시간 확장 그래프나 생산 선후관계 검증을 사용한다. 공통 재고 경쟁 때문에 단순 그래프 전파만으로 실제 비용을 정확히 알 수 없으므로 최종 선택은 전체 엔진으로 검사한다.

예외 순위의 값싼 지표(제안):

$$
S_o=d_o-L_o-u_o,\qquad
R_o=\Pr\{u_o+L_o>d_o\mid\mathcal F_t\}.
$$

d_o는 납기, L_o는 해당 작지의 계획상 남은 생산시간(고정 시간 가정 또는 예상치), S_o는 납기 여유[틱], R_o는 공개 정보 기반 지각 위험[0~1]. 한 배치만 평가하는 경우 그 배치의 완료 목표를 명시하며, 전체 작지 납기와 섞지 않는다. S_o가 낮다고 곧바로 배차 확정하지 말고 결합 부품의 도착을 동시에 확인한다. 모든 필요한 부품을 마련할 수 있는 마지막 배송이 중요해지는 상태가 존재한다.

### 2.3 안전재고와 안전시간: 확률성은 어느 층에 넣는가

SAP IBP Inventory Optimization(2605/2611 공식 제품 설명)은 수요·공급 불확실성, 리드타임, 비용, 서비스 목표를 고려해 다단계 네트워크의 재고 목표를 제안한다. SKU-위치별 안전재고 및 파이프라인/사이클 재고와 물리재고를 구별한다. https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/252c83bbf8184915a56d4cdd0917ef06/cdbbdf46dc8d4212b97d0255f0af93a9.html ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/8fce80549f42054ee10000000a423f68.html?locale=en-US

벤더 FAQ는 관측 수요 변동 그 자체와 예측오차를 구분하며, 수요 예측이 정확하면 동일한 수요 변동에서도 권장 안전재고가 작아질 수 있음을 설명한다. https://help.sap.com/docs/SUPPORT_CONTENT/scm/3354621703.html

SAP PP/DS의 시간 버퍼는 선행 작업/자재의 가용시점과 후속 요구시점 사이에 여유를 두어 예상하지 못한 지연에 대응한다. https://help.sap.com/docs/PRODUCT_ID/f899ce30af9044299d573ea30b533f1c/9b4ec95360267614e10000000a174cb4.html

이를 바탕으로 제안하는 비모수적 후보 생성식(벤더 공식 알고리즘을 복원한 것이 아님):

$$
e_{ip}(t,h)=D^{real}_{ip}(t,t+h)-\widehat D^{(t)}_{ip}(t,t+h).
$$

$$
SS_{ip}(h,\alpha)=\max\{0,\widehat F^{-1}_{e_{ip}(h)}(\alpha)\}.
$$

D는 잠재 수요/확정 필요량[개], h는 커버할 리드타임과 보충 검토 간격[틱], e는 당시 예측 버전과 나중 실현의 차이[개], alpha는 실험에서 지정하는 목표 분위수, F 역함수는 개발 데이터의 경험적 분위수다. 생산이 정지해 소비가 없었던 틱의 실현 소비를 잠재 수요로 대체하지 않는다. h가 변하는 시나리오에서는 리드타임 수요의 결합 분포에서 산출한다. 생산-공급-운송 오차가 상관되면 SKU별 독립 표본 대신 동일 외생 충격을 공동 표집한다.

안전시간은 별개:

$$
B^{time}_{lane}(\alpha)=\max\{0,\widehat F^{-1}_{T^{actual}-T^{plan}}(\alpha)\}.
$$

T는 해당 lane·시간대·서비스 유형의 계획 및 실제 리드타임[틱]. 이 값은 임의로 실제 운송시간을 연장하는 상수가 아니라 계획에서 확보할 여유다. 확률 분위수는 설정/개발 데이터에서 정하고 held-out에서는 변경 금지. 수요오차와 도착지연에 대한 동일 위험을 안전재고와 안전시간 및 목적함수에서 중복 비용 처리하지 않도록 민감도 분석한다.

단품목 서비스 확률과 키트 서비스 확률을 혼동하면 안 된다. 합성 예: 필요한 두 부품의 가용 확률이 각각 0.95이고 독립이면 함께 가용할 확률은 0.95²=0.9025다. 독립이 아니면 이 값은 적용되지 않는다. 필요한 것은 실제 BOM과 예상 공급/수요를 공동 재생하여 얻은 다음 배치의 전체 부품 충족 확률이다. 0.95는 실험 설명용 값이며 산업 표준값이 아니다. 실제 특정 공장의 최적 서비스 분위수, 안전재고 개수, 공급 상관계수: not found.

### 2.4 운송 최적화: 생산계획과 차량 계획을 연결하되 실행제약을 위반하지 않는다

SAP TM 9.6 FPS02, “Constraints for VSR Optimization”은 차량 적재한도, 상하차 처리자원과 운영시간, 호환성 등을 하드 제약으로 두고 요청일시의 이탈은 비용을 부과하는 소프트 제약으로 표현할 수 있다고 설명한다. https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/c5e165f3a1974bbdafa35108c2689c76.html

SAP TM “VSR Optimization”은 운송요구를 현재 운송계획에 단계적으로 삽입한 뒤 차량 배정을 바꾸거나 방문순서를 수정해 개선하고, 종료 시 발견한 최선해를 반환하는 절차를 기술한다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/4a5a56e958b14204b9d9a65fed58ea6f.html?locale=en-USstate%3DPRODUCTIONversion%3D1809.000

SAP TM Incremental Planning(2023)은 기존 freight document에 신규 freight unit을 수용할 수 있는지 검사하는 증분계획 기능을 제공한다. 지연 실행 시 자원에 대해 forward scheduling을 수행하고, 다른 자원/운송과의 충돌을 별도로 해결하는 절차도 문서화한다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/4918f3521f979a72e10000000a4450e5.html?locale=en-US&state=PRODUCTION&version=2023.latest ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/08af42c5f7ad455d81500e5f1d5a9f82.html

SAP PP Optimizer는 생산·구매·분배, 생산/재고/수송비, 부족 안전재고와 지연 페널티를 포괄하는 비용기반 계획 기능을 설명한다. 그러나 이는 공개 제품 명세이지 30초 단위 자동차 BOM·실제 운전자 교대·확률적 차량투어의 공동 최적성을 인증하는 자료가 아니다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/11c99d0841f24ee4a2c6f4411929ee1f.html

실행 가능한 후보를 만드는 기본식(본 보고서의 단순 운송계획 표현, SAP 비공개 내부식 아님):

$$
a_j\ge d_i+\tau_{ijv},\quad
s_j\ge\max(a_j,e_j),\quad d_j=s_j+h_j.
$$

a_j: 게이트 도착, s_j: 서비스 시작, d_j: 서비스 종료·출발 가능 시각, e_j: 서비스 최조 허용 시각, h_j: 상하차 서비스 소요시간, tau: 도로 이동시간, 모두 틱. 여러 도크 예약이 경합하면 s_j는 해당 처리자원의 실제 해제 시각도 만족한다.

$$
\sum_{v} \mathbf 1\{s_{vj}\le u<d_{vj}\}\le m_j(u),
\qquad
0\le l_{vp}(u),\qquad
\sum_p w_p l_{vp}(u)\le Q_v^{mass}.
$$

m_j(u)는 시각 u의 가용 도크 수, l_{vp}는 적재수량[개], w_p는 단위 중량[kg/개], Q는 적재한도[kg]. 부피/팔레트 위치와 포장·차종 호환성도 같은 방식으로 별도 검사한다. 승용차 적재나 소형부품 창고의 처리량을 도로 트럭 용량으로 대체할 수 없다. 차량별 주행·휴식 법규는 별도 시계가 필요하다(3.3절).

부품 p의 운송요구 k가 확정창 [E_k,L_k]를 가질 때, 실제 계약의 측정점(출하/입고)에 해당하는 T_k에 대해 제안되는 단순 소프트 비용:

$$
c_k^{window}=\gamma_k^-[E_k-T_k]^++\gamma_k^+[T_k-L_k]^+ .
$$

gamma는 비용단위/틱이다. 기존 TAKT 작지 지각은 별도 원장부이므로 위 비용을 도입하려면 실제 계약 요율의 존재를 확인하고 별도 팔에서 실험한다. 기존 지각 비용을 임의로 이중 부과하지 않는다. 운송 납기와 조립 완료 납기가 서로 다른 의미임을 구분한다. T_k가 미서비스인 경우 0 비용으로 처리하지 않고 미서비스 목록/별도 모델 목적의 유한 페널티와 종료 상태를 기록한다. 고객 계약별 gamma: not found.

### 2.5 규모가 커질 때: 정규 루트 삽입과 국소 수정

OR-Tools 공식 Routing Options는 초기해 전략으로 savings, cheapest insertion, cheapest arc 등을, 후속 국소탐색으로 guided local search, tabu search 등을, 탐색 종료 조건으로 시간 또는 해 개수 제한을 제공한다. https://developers.google.com/optimization/routing/routing_options

표준적인 거리 기반 savings의 간단한 표현(단일 동일 허브의 두 개별 왕복을 결합하는 경우):

$$
S_{ij}=c_{i0}+c_{0j}-c_{ij}.
$$

c는 구간의 비용[비용단위]이며 0은 허브. 방향·차종에 따라 달라질 수 있다. i 방문 투어의 마지막과 j 방문 투어의 첫 노드를 연결한다는 가정에서 허브 복귀/재출발 구간을 없앴을 때 절약되는 비용을 도출한 것이다. 다른 제약, 운송시간, 키트 가치 또는 서비스 비용은 이 식에 없다. Clarke & Wright (1964), “Scheduling of Vehicles from a Central Depot to a Number of Delivery Points”, Operations Research 12, 568–581; OR-Tools 문서 내 원 논문 서지 https://developers.google.com/optimization/routing/routing_options . 원 논문의 독립적인 본문 재검토는 하지 않았다.

삽입 비용도 동일한 원리:

$$
\Delta c(i,k,j)=c_{ik}+c_{kj}-c_{ij}.
$$

k는 삽입할 방문. 이미 고정된 방문을 옮길 수 있는지, 추가 서비스시간과 지연이 이후 방문 및 하류 BOM에 어떤 영향을 주는지 계산해야 한다. 같은 차량에 pickup 및 delivery를 넣을 때는 순서, 모든 구간의 적재량을 확인한다. 여러 건의 순회운송에는 중간 허브·상하차·정규 루트 종료위치를 유지한 후보가 필요하다. 거리 이득이 양수라는 이유로 강제 복귀를 일괄 제거하지 않는다.

추천하는 현장형 알고리즘(프로젝트 설계; 벤더 구현을 복제한다는 주장 아님):

1. 공급 개념별로 현재 유효한 요구를 만들고(콜오프 또는 min/max), 계획상 예약을 중복하지 않는다.
2. 확정 정규 경로를 현재 차량의 상태에서 실행 가능하게 연장한다. 이미 실행한 부분, 적재한 화물, 동결 슬롯을 고정한다. 미실행 부분도 계약상 바꿀 수 없으면 고정한다.
3. pegging의 부족 위험과 예상 소진으로 예외 목록을 만든다. 같은 작지의 부족 부품을 묶어 후보를 만든다.
4. 현재 유휴/가용 예정 차량을 한정하여 기존 투어에 삽입, 다른 차량에 재배정, 방문 교환, 대기, 머무름, 필요시 신규 예외 투어를 생성한다. 외부 수송을 허용하지 않는 유한 차량 실험에서는 스팟도 동일 fleet의 가능한 수송력만 사용한다.
5. 하드 제약을 통과한 후보에 한해 간단한 삽입/부족 평가로 줄인 뒤 기존 연구의 반사실적 비용 평가를 수행한다. 생산능력·차량·공유 도크·공급재고의 충돌을 포함한다.
6. 계획을 확정할 때마다 이전 계획 버전과 변경 사유를 기록하고, 계산 예산이 끝나면 마지막으로 검증한 실행 가능 계획으로 fallback한다. 신규 예외를 해결할 수 없으면 정상 계획을 무너뜨리지 말고 미처리 예외로 기록한다.
7. 차량 해제/신규 릴리스/ETA 급변/도크 마감 등 사건을 트리거로 재평가한다. 정상 시에는 정규 계획을 지속한다. 틱마다 엔진은 진행되지만 틱마다 전체 네트워크를 재최적화할 필요는 없다. 최적 호출 빈도의 실측값은 not found.

근거의 범위: SAP VSR의 삽입·변경·증분계획 및 실행지연 대응, OR-Tools의 제한된 탐색, Toyota의 milk run, Renault의 정규/스팟 운영을 결합한 제안. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/4a5a56e958b14204b9d9a65fed58ea6f.html?locale=en-USstate%3DPRODUCTIONversion%3D1809.000 ; https://developers.google.com/optimization/routing/routing_options ; https://www.ptvlogistics.com/en-us/about/our-customers/Renault ; https://www.toyota-global.com/company/history_of_toyota/75years/data/automotive_business/production/logistics/production_parts/index.html

### 2.6 실행 안정성을 비용 또는 제약으로 분리

계획의 잦은 변경과 비용 절감 간 trade-off를 검증하기 위해, 미실행 요구 중 이전 확정 계획에서 수정 가능한 집합 M_t를 둔다. 아래는 TAKT에서 새로 계측할 지표이며 산업 표준 공식이 아니다.

$$
Churn_t=
\frac{\sum_{k\in M_t}\mathbf 1\{\text{차량 또는 방문 순번 또는 약속 슬롯 변경}\}}
{|M_t|}.
$$

분모 0이면 NA. 슬롯 비교 허용오차를 사전에 설정하며, 단순 ETA 오차와 의도적으로 재계획한 변경을 구분한다. 변경 불가한 요구를 바꾼 것은 churn가 아니라 하드 위반이다. 정규계획 고정 실험에서 정규 운송이 나쁜 경우에는 갱신 가능한 다음 시점에 구조 자체를 재설계할 수 있지만, 진행 중의 약속을 은밀히 바꿔서는 안 된다.

제안하는 예외 선택 목적:

$$
J(a)=E[C^{future}(a)\mid\mathcal F_t]+\lambda N_{change}(a).
$$

C^{future}는 동일 계획 지평/후속정책에서 보정된 정지·지각·운송·재고비의 미래 발생분[비용단위], N_change는 변경된 약속 단위 수[건], lambda는 비용단위/건이다. lambda의 현장 실측값은 not found. 처음에는 lambda=0으로 놓고 churn를 독립 KPI로 보고한 뒤, 실제 변경 업무비를 추정할 수 있을 때만 비용으로 도입한다. 동결이 강하면 hard constraint로 유지한다. SAP 증분계획 및 OEM 계획오차 연구가 실행 안정성을 별도 검증할 근거이며, 위 목적함수의 우월성을 입증한 것은 아니다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/4918f3521f979a72e10000000a4450e5.html?locale=en-US&state=PRODUCTION&version=2023.latest ; https://doi.org/10.1108/IJOPM-12-2022-0806

## 3. (c) 실제 수치와 운영 조건

### 3.1 자동차 물류 사례: 수치 자체보다 분모를 보존

| 출처 / 관측 유형 | 공개 숫자 | 조건 및 TAKT에서 사용할 방식 |
|---|---|---|
| PTV Logistics, Renault 고객 사례(페이지 발행일 not found) | 보유 재고 최대 24시간, 지연 허용 최대 30분, 4시간 초과 지연이 라인 정지로 이어질 수 있음 | 해당 공급망의 설명. 보편적인 결품 임계값이나 선형 정지비 아님. 지연 시나리오/시간 창의 사례 수준 |
| 같은 Renault 사례 | 운송 흐름의 약 85% 정규 경로, 나머지 spot transport | 흐름의 비중. 차량 85%를 고정배차해야 한다는 뜻 아님. 정규 경로 + 예외 복구 실험의 근거 |
| BMW Group PressClub, Barbara Haubner (2024-10-18), Leipzig 전기 부품 운송 | 트럭 2대, 물류센터-고전압 배터리 생산동 왕복 8km, 하루 최대 12회 왕복 | 특정 공장 내부/인근 셔틀. 전체 Leipzig 공급망의 차량수·거리·빈도 아님. 반복 단거리 셔틀의 검증 사례 |
| Škoda AUTO (2020-10-22), Mladá Boleslav 게이트 관련 AI 파일럿 | 하루 약 2,200대의 트럭 도착과 입장 전 주차 대기 언급 | 보도자료의 전체 도착 규모. 차량 대수인지 방문 건수인지 중복 차량 식별 불명; 동시 차량수·도크 수·대기시간 분포로 사용 금지 |
| Škoda AUTO (2018-11-13), Mladá Boleslav 소형부품 자동창고 | 2,000m², SLC 보관 71,000개, 입고 최대 580 SLC/h 및 출고 피킹 최대 580 SLC/h | 소형부품 창고/피킹 처리 능력. 완성차 생산능력·도로 트럭 처리량 아님. 별도 공정 병목의 증거 |
| Continental Automotive GSCC (2018.14, §3) | 납품 신뢰성 목표 100% | 과거 계약상의 목표, 실적 또는 TAKT의 작지 OTIF 목표로 직접 전이 불가 |
| AIAG MMOG/LE 소개 | 보고된 최대 개선: 재고 60%, 긴급운송비 85%, 진부화 자재 80% 감소 | 협회가 발표한 상한 사례, 모집단/기간/기준조건 상세 not found. 알고리즘 개선 기대치나 확률로 채택 금지 |

행별 원전:
- Renault / PTV: https://www.ptvlogistics.com/en-us/about/our-customers/Renault
- BMW: https://www.press.bmwgroup.com/global/article/detail/T0445733EN/lower-emissions-transport%3A-electric-trucks-for-electric-components?language=en
- Škoda 게이트: https://www.skoda-storyboard.com/en/press-releases/skoda-fablab-tests-and-optimises-image-analysis-technology-as-part-of-an-ai-pilot-project/
- Škoda 자동창고: https://www.skoda-storyboard.com/en/press-releases/skoda-auto-opens-automatic-small-parts-warehouse-at-main-plant-in-mlada-boleslav/
- Continental: https://extra-na.continental-corporation.com/apportal/docs/auto/log_gen/gscc-v14.pdf
- AIAG: https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline

PTV Renault 자료는 drop-and-swap 운송 운영, 현장 대기 및 운송시간/비용 비교를 사례로 설명한다. 정량적 운송비·대기 개선율, 차량/기사 수, 원 데이터, 계산 시간, 대조군 배차 알고리즘은 not found. 제품 공급자의 성공 사례이므로 독립 시험으로 취급하지 않는다. BMW와 Škoda 자료는 OEM 직접 발표이지만 제약조건이 명확한 개별 시설/운송에 관한 수치일 뿐 전체 공급망 최적화 실험은 아니다. Toyota Mikawa, Hyundai Asan, BMW Spartanburg에 대해 동일 범위의 부품별 재고·수요·보충 주기·도크 대기 분포·정지/지각 요율의 공개 원자료: not found.

### 3.2 숫자가 실제로 모델을 바꾸는 지점

30초 틱에서 30분=60틱, 4시간=480틱, 24시간=2,880틱, 2일=5,760틱이다(사용자 틱 정의로 환산; 시간 수치의 원천은 위 Renault 사례 및 Jonsson 등). 이 환산값을 사례의 stress profile로 시험할 수 있다. 예를 들어 60틱 ETA 변경이 어떤 부품의 결품까지 남은 시간보다 큰 경우 재계획을 트리거하는 실험을 만들 수 있다. 하지만 480틱 지연이면 반드시 모든 공장의 라인이 멈춘다는 규칙을 도입해서는 안 된다. 실제 배치의 재고 상태·수요·라인 가용성으로 정지를 계산해야 한다.

자동화 소형부품 창고의 SLC/h 단위를 단순히 틱당 유체 흐름으로 나누면 실제 로봇의 이산 처리/동시 작업을 잃는다. 창고 데이터가 확보되면 처리율뿐 아니라 용기 단위, 서비스시간 분포, 가용 자원수 및 물류 단계별 대기 상태를 입력해야 한다. BMW의 8km 왕복을 모든 지역의 길이로 설정할 이유도 없다. 위 두 OEM 원문 참고.

도크 대기 문제는 프로젝트 브리프의 강제 빈 복귀 제거 결과(잠정, 내부)와 직접 연결된다. 빈 복귀 시간은 크게 줄었지만 대기가 증가했고, 총비용 방향이 불명확했다. 이 결과에 Renault의 drop-and-swap 사례나 Škoda 게이트 사례가 같은 효과 크기를 보장하지 않는다. 다만 노선 주행거리 절감과 물류 거점 대기를 별도로 계측해야 한다는 운영적 근거가 된다. https://www.ptvlogistics.com/en-us/about/our-customers/Renault ; https://www.skoda-storyboard.com/en/press-releases/skoda-fablab-tests-and-optimises-image-analysis-technology-as-part-of-an-ai-pilot-project/

### 3.3 차량 수는 운전자 가용시간과 별도: 국가별 하드 제약

8.6일 평가라면 하루 제한 외에 누적 제한도 초기 상태에서 이어져야 한다. 다음은 일반 화물운송에서 참고할 대표 규정 일부이며 실제 법규 전수 구현이나 면제·예외 판단이 아니다. 같은 규칙을 모든 나라 판에 적용하면 해당 국가의 실무 재현이라고 할 수 없다. 비교의 공정성을 위해 현 활성 법규를 1차 실험에서 양쪽 팔 동일하게 유지하고, 지역별 규칙의 추가는 별도 버전/실험으로 한다.

| 관할 | 일반 규칙의 일부 | 30초 틱 환산(시간값×120) | 적용 출처 |
|---|---|---|---|
| EU | 4.5시간 운전 후 45분 휴식(일반 화물, 규정상 분할 가능), 일 운전 9시간(주 2회 10시간까지), 정상 일 휴식 11시간, 주 56시간, 연속 두 주 90시간 | 540/90, 1,080/1,200, 1,320, 6,720, 10,800틱 | Regulation (EC) 561/2006 arts. 6–8, 2024-12-31 통합본 https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02006R0561-20241231 |
| 미국 | 화물 운전자 10시간 연속 off-duty 후 최대 11시간 운전, 14시간 창, 누적 8시간 운전 후 30분 비운전 중단, 7/8일 60/70시간 on-duty 제한 | 1,200/1,320/1,680/960/60/7,200/8,400틱 | FMCSA, Summary of HOS Regulations https://www.fmcsa.dot.gov/regulations/hours-service/summary-hours-service-regulations |
| 일본 | 2024-04 이후 개선기준 고시: 연속 운전 4시간 한도(일반 기준, 총 30분의 중단 요건); 2일 평균 일 9시간, 2주 평균 주 44시간; 일 휴식 원칙 11시간 확보 노력, 9시간 미만 금지(예외 존재) | 480/60, 평균 1,080/5,280, 1,320/1,080틱 | 후생노동성 공식 안내 https://driver-roudou-jikan.mhlw.go.jp/truck/notice |
| 한국 | 화물자동차 운수사업법 시행규칙 제21조 제23호, 2시간 연속 운전 후 15분 이상 휴게(열거된 예외에서 1시간 연장 및 30분 휴게) | 240/30틱(예외 별도) | 2026-06-30 시행본 https://law.go.kr/lsLinkCommonInfo.do?lsJoLnkSeq=1019758137 |

해당 적용대상(차량 중량, 사업 형태, 도로 공용/사업장 내 운행, 교대, 면제)을 먼저 확인한다. EU의 주 휴식 및 분할/감축·보상 규칙, 미국 sleeper berth·short haul 등, 일본의 예외와 구속시간 제한, 한국의 전체 관련 법령은 표의 단순 상한으로 대체할 수 없다. 모든 판의 실제 적용/면제: not found. EU 통합본의 이후 수정 여부와 예외 적용을 실배포 전에 별도 법률 검토한다.

운전·다른 업무·대기·휴게의 시간을 별도 로그로 나누고 도크 대기가 자동으로 법정 휴식이 된다고 가정하지 않는다. 대기 상태가 해당 규정의 휴게 정의를 만족하는지 명시해야 한다. 운전자 ID가 없는 기존 시뮬레이터에서 1차적으로 고정 차량-운전자 대응을 가정하면 차량 교대를 통한 시간 초기화는 금지한다. 이후 교대가 필요하면 운전자와 차량을 두 자원으로 명시적으로 모델링한다. 근거는 각 관할의 공식 규정/지침이고 프로젝트 구현안은 제안이다.

### 3.4 실제 범위가 없는 숫자는 추정하지 않는다

| 필요한 파라미터/효과 | 판정 | 필요한 자료 |
|---|---|---|
| 특정 판의 부품별 재고 하한/상한, 실제 BOM 수량·공급계약 | not found | 운영 중인 공장·품목별 마스터/계약 |
| OEM 정지비 [EUR/분 또는 비용단위/틱], 작지 지각비 [EUR/(개·분)]의 비교 가능한 실제 요율 | not found | 원가 산정 범위(손실 생산/재작업/인건비 등), 계약 및 비용 장부 |
| 전체 인바운드 1일 실제 출발·도착·하차 시각과 도크 대기 분위수 | not found | 게이트/도크 로그, 운송 실행 데이터 |
| 고정 fleet에서 보완재 결합 배차의 보정 총비용 감소율 | not found | 같은 네트워크·수요·차량·기간의 대조 시험 |
| 상용 솔버의 TAKT 30초 틱/8.6일 운행에서 계산시간·정확도 | not found | 고정 입력과 하드웨어, API/라이선스, 실행 결과 |
| 일반 정규/스팟 비율, 안전시간, JIT 재고시간의 산업 모집단 분포 | not found | 대표성 있는 산업 자료 및 동일 정의 |
| 다른 공장·국가에 전이 가능한 서비스/최적 버퍼·도크 수 | not found | 보류 판 교정 및 독립 검증 |
| drop-and-swap에 필요한 실제 트레일러 수·장치·운영비 | not found | 트랙터와 트레일러별 자원 및 교체 시간 |

이 표는 관측 자료가 없다는 이유로 평균값을 만들지 않겠다는 범위 선언이다. 기존 프로젝트 요율을 실험 기준으로 쓸 수 있으나 실제 기업 표준값이라 주장하면 안 된다.

## 4. 현장 표준의 KPI: 기존 장부와 별도로 검증할 것

### 4.1 Odette/AIAG LK03 납품 정확도

LK03 v2.01(2020), §2.1 및 부록 A는 부품번호와 납품 약속 시간 구간별로 수량 및 시각 일치를 검사하며, 구간 시작 시 이전 미납/과납 잔량이 있는 경우도 고려한다. 거래조건에 따라 공급자 출하 또는 고객 도착이 측정점이 될 수 있다. 기준 문서는 JIT/순서나 VMI 등에는 적합한 수정이 필요함을 명시한다. 공식 PDF(본문 10~12쪽, 부록 20~21쪽; 스크린샷으로 11, 12, 20, 21쪽 대조): https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

기호로 재작성한 기본 구간 방식(별도 계약 허용오차와 순서 판정이 없는 경우):

$$
B_{p,j}=B_{p,j-1}+q^{actual}_{p,j}-q^{target}_{p,j}.
$$

$$
OK_{p,j}=\mathbf 1\{q^{actual}_{p,j}=q^{target}_{p,j},
\ T_{p,j}\text{ 적합},\ B_{p,j-1}=0\}.
$$

$$
DA=100\frac{\sum_{(p,j)\in\mathcal M}OK_{p,j}}{|\mathcal M|}\ [\%].
$$

p는 공급자-수령처별 부품번호, j는 계약된 측정구간, q는 수량[개], B는 직전 누적 과납(양수)/미납(음수)[개], T는 합의된 출하 또는 도착 측정시점에서의 시간 적합 여부, M은 측정 대상 품목-구간 집합이다. 요청도 실제 납품도 0인 구간은 M에서 제외한다. 계약상 허용오차, 유효 콜오프의 기준, 데이터 정정 및 고객-공급자 간 예외 합의가 있는 경우 각각 별도 적용한다. 부록 예제는 두 품목에서 적합 3구간/측정대상 7구간=약 43%인 예를 보인다. 이 수치는 표준 설명용 예제이지 업계 실적이 아니다. 부록의 예제 파일/기대값을 독립 단위시험으로 사용할 수 있다.

VMI는 동일한 납품 수량·시각 방식으로 측정하지 않고, 합의된 측정시각 집합 V에서 재고가 동적 또는 정적 범위 안에 있는지를 검사할 수 있다. LK03 §2.1.7을 수식화:

$$
VMI_{ok}=100\frac{\sum_{(i,p,t)\in\mathcal V}
\mathbf 1\{L_{ip}(t)\le I_{ip}(t)\le U_{ip}(t)\}}
{|\mathcal V|}\ [\%].
$$

이는 샘플 시점의 범위 준수율이다. 하루 말 점검만으로는 하루 중 정지 발생을 포착할 수 없으므로 TAKT는 틱 정지 비용도 그대로 유지한다. 두 지표를 동일 분모로 평균 내지 않는다.

**실무적 결론:** 기한이 지나서 이전 미납을 메우는 배송은 구간 방식에서는 그 구간이 적합으로 평가되지 않을 수 있다. 반면 생산 작지의 종료 여부와 지각비는 다른 회계 사건이다. 늦은 운송을 안 한 것처럼 기록하는 것이 좋은 성과가 되어서는 안 된다. 이 결론은 LK03의 평가 정의와 사용자 장부의 논리적 차이에서 나온다.

### 4.2 ASCM Perfect Order와 TAKT 정시율의 차이

ASCM SCOR Digital Standard RL.1.1은 주문의 제품/수량, 납기·장소·고객, 문서 및 상태가 모두 충족되는 완전 주문의 비율을 정의한다. https://scor.ascm.org/performance/reliability/RL.1.1

$$
POF=100\frac{\#\{\text{모든 주문 라인과 관련 기준을 충족한 주문}\}}{\#\{\text{평가 대상 주문}\}}.
$$

TAKT의 사용자 정의 작지 정시율은:

$$
OTIF_{work}=100\frac{\#\{o:d_o\in[0,H],C_o\le d_o\}}{\#\{o:d_o\in[0,H]\}}.
$$

실제 엔진의 시작/종료 경계의 포함 규칙은 동결한다. C_o는 완료시각(미완료 +∞), d_o는 due tick, H는 종료시각이다. 완료시 전량 충족하는지 확인하는 기존 엔진 규칙에 따르며, 제품 상태나 납품문서는 포함하지 않는 작지 정시율로 부른다. 납품 정확도, 작업 정시율, POF는 같은 지표가 아니다. SCOR 적합 판정을 주장하지 않는다.

### 4.3 유한 종료시각과 비용 장부(원형 보존)

프로젝트 장부의 원 지각비는 완료 작지에 대해서만 지급된다. 기존 보고서가 이미 상세히 설명했으므로 이번에는 운영 장부의 구분만 추가한다.

$$
C_{late}^{raw}(H)=\sum_{o:C_o\le H}\rho_oQ_o[C_o-d_o]^+,
$$

$$
C_{late}^{open}(H)=\sum_{o:C_o>H}\rho_oQ_o[H-d_o]^+ .
$$

C는 종료시각, Q는 사용자 장부의 작지 전체 수량[개], rho는 비용단위/(개·틱). 종료 시각까지 드러난 유효 작지에 대한 합이며, 원 장부와 동일한 요율 및 동일한 작지 수량 정의를 사용한다. 일부만 처리된 작지에서 잔량 기반 다른 회계모형을 쓰려면 별도 실험으로 해야 한다. 보정 총비용:

$$
C_{accrued}=C_{raw}+C_{late}^{open}(H).
$$

이 보정은 원 장부의 평가기간 내 발생 지각을 비교하기 위해 사용자 정의에서 도출한 식이지, Odette나 SAP가 이 공식을 자동차 회계 기준으로 요구한다는 의미가 아니다. 미래 지각, 종료 후에 발생할 운송/재고비까지 보상하는 모형도 아니다. 종료 시점의 잔여 작업을 동일한 후속정책으로 재생하는 평가도 보조로 둔다.

별도 계측할 운영 KPI(모두 TAKT 제안, 해당 외부 문서와 동일 지표를 주장하지 않음):

| KPI | 분자 / 분모 또는 단위 | 평가상 역할 |
|---|---|---|
| 작지 정시율 | 기한 내 완료 작지 / 기한이 평가구간 내인 작지 | 기존 사용자 KPI 보존 |
| 부품 납품 정확도 | 적합 품목-구간 / 측정 대상 품목-구간 | LK03 방식 별도 구현 |
| VMI 준수율 | 범위 내 재고 점검 / 계약된 재고 점검 | VMI 품목만 |
| 키트 충족률 | 요구시 모든 부품이 사용 가능했던 생산 개시 기회 / 물리적 라인 가용 및 생산수요가 있던 평가 기회 | 실제 부족 관측, 틱/배치 선택 사전등록 |
| 결품 정지 | 재료부족 정지틱×30초; 비용은 원장부 | 이유별 분리, 이중 계산 금지 |
| 종료 미납 | 기한 경과 미완료 작지 수, 작지 잔여 수량, 발생 지각비 | 종료 경계 확인 |
| 빈 주행 비중 | 무적재 주행틱 / 전체 주행틱 | 원래 분모가 차량 총 가용틱이면 별도로 병기 |
| 도크 대기 | 도착→서비스 시작의 실제 시간[틱] 및 p50/p95/p99, 서비스 완료와 구별 | 현장 병목 |
| fleet 포화 | 가용 차량 0대인 틱 / 관측틱 | 차량 부족 여부, 계획시간별 분포 |
| 예외 비중 | 정규계획 밖의 운송 요구/배송 단위 수 / 전체 동일 단위 수 | Renault 흐름 비중과의 정의 차이 명시 |
| 계획 churn | 변경된 수정 가능 운송요구 / 수정 가능 운송요구 | 실행 안정성 |
| timeout/fallback | 제한 초과 호출 수 / 전체 호출 수; wall-clock ms | 실시간 적용성 |

현장 사례의 대기/운송 흐름 구분 근거: https://www.ptvlogistics.com/en-us/about/our-customers/Renault ; KPI 체계의 근거: https://www.iso.org/standard/56847.html ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf . 나머지 KPI의 정확한 프로젝트 분모는 위 제안이다. 각각 분모가 0이면 NA로 둔다. 평균 비율을 비교할 때 분자·분모 원자료도 저장한다.

## 5. (d) 공개 구현, 표준 접근 및 실무형 벤치마크

### 5.1 즉시 재현 가능한 도구와 데이터

| 자산 / 제공자 | 공개 범위 및 접근 조건 | 검증할 수 있는 부분 | 검증할 수 없는 부분 |
|---|---|---|---|
| Google OR-Tools Routing, Apache-2.0 | 코드 https://github.com/google/or-tools ; 라이선스 https://github.com/google/or-tools/blob/stable/LICENSE ; 검색 제한/전략 https://developers.google.com/optimization/routing/routing_options ; 누적 차원 https://developers.google.com/optimization/routing/dimensions | 시간·적재 차원, 탐색 시간제한, 삽입/국소탐색 후보 생성 | BOM 재고-생산과 확률 장부를 자동 포함하지 않음 |
| PyVRP, Applied Routing 및 기여자 | 공개 코드 https://github.com/PyVRP/PyVRP ; MIT https://github.com/PyVRP/PyVRP/blob/main/LICENSE.md ; 문서 https://pyvrp.org/stable/ | 차종별 용량·비용·운영기간, 시간 창, 복수 depot, 재적재 등 rich VRP(버전별 기능 검증 필요) | 자동 법규 휴식 계획 등 일부 기능은 문서에서 Enterprise로 표시. 전체 자동차 공장·작지 비용모형 아님 |
| Oracle Inventory 25D min-max | 공개 도움말과 숫자 예제 https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/famml/how-min-max-planning-replenishment-quantities-are-calculated.html ; 실제 상용 제품 이용 계약 필요 | A=I+O-D, 보충량·포장단위 모듈 단위시험 | 데이터나 알고리즘 전체 소스, 차량 경로 not found |
| SAP PP/DS 및 TM | 공식 Help Portal 공개 문서; 제품 소스/실행권은 별개. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/02e4ab50135e0c0be10000000a423f68.html ; https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/c5e165f3a1974bbdafa35108c2689c76.html | 실제 제품 인터페이스의 개념과 하드/소프트 구분 | 비공개 최적화 내부 알고리즘·전체 비용 표준 인스턴스 not found |
| Odette/AIAG LK03 | 공개 PDF https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; 무상 제공 안내 https://www.odette.org/news/story/key-performance-indicators-for-automotive-supply-chain-management-now-avail | 부록의 납품 정확도 계산 및 VMI 규칙 단위시험 | 기업 실측 거래 자료나 자유 재배포 권리 아님 |
| VDA 4984·4985, Odette JM01·JM02 | VDA 다운로드 목록, Odette 등록/로그인 후 무료 다운로드 표시. https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 ; https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 ; https://www.odette.org/resources/ordering | EDI 메시지 버전, 확정 수요 및 JIT 정보 계약 | 세부 데이터 재배포 권한·실제 OEM의 릴리스 로그 not found |
| AIAG/Odette MMOG/LE | 라이선스/다운로드/교육 방식은 공식 페이지 https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline | 조직의 계획·리스크·평가 절차 참고 | 도구 라이선스가 무료 데이터/오픈소스라는 뜻 아님 |
| Amazon Last Mile Routing Research Challenge | AWS 공개 S3. CC BY-NC 4.0, https://registry.opendata.aws/amazon-last-mile-challenges/ ; 데이터 구조 https://github.com/MIT-CAVE/rc-cli/blob/main/templates/data_structures.md | 실세계 도착/방문 순서 데이터의 구조, travel matrix·서비스시간·시간창 입력 회귀시험 | 자동차 부품 BOM·정지/지각·다기간 재고·공유 고정 fleet 최적화의 검증 불가 |
| Renault 다품목 산업 IRP 공개 자료(선행 보고서 확인용) | https://zenodo.org/records/8177237 ; https://github.com/LouisBouvier/InventoryRoutingLNS.jl ; 접근/라이선스는 기존 일반 조사 참조 및 재확인 필요 | 실제 산업형 다품목 경로·수량·다기간 이동의 입력 검증 | TAKT 전체 보완재/작지 비용의 대체 데이터 아님 |

OR-Tools의 공식 검색 상태는 해를 찾은 경우, 시간 제한에 도달한 경우, 불가능성을 증명한 경우 등을 구분한다. 단지 timeout이 발생했다는 것을 infeasible 또는 최적이라고 기록하지 않는다. C++/Python 등 버전은 실제 설치 후 고정하고, 기존 TS 엔진에는 입력/출력 및 검증 API를 얇게 연결한다. 두 솔버를 모두 채택할 필요는 없으며 운영 라이선스와 빌드 시간을 별도로 비교한다. 출처: https://developers.google.com/optimization/routing/routing_options ; https://pyvrp.org/stable/

### 5.2 실운행 데이터의 활용 경계 — Amazon 사례

Daniel Merchán, Jatin Arora, Julian Pachon, Karthik Konduri, Matthias Winkenbach, Steven Parks, Joseph Noszek (2022), “2021 Amazon Last Mile Routing Research Challenge: Data Set”, Transportation Science, DOI https://doi.org/10.1287/trsc.2022.1173 ; Amazon 연구팀 소개 https://www.amazon.science/publications/2021-amazon-last-mile-routing-research-challenge-data-set .

2018년 미국 5개 대도시에서 운전자들이 수행한 9,184개 역사적 경로의 익명화된 route/stop/package 정보다. 공개 학습 6,112, 평가 3,072 인스턴스의 구분 및 서비스시간, 이동시간, 시간 창 등의 설명: https://www.math.uwaterloo.ca/tsp/amz/data.html . AWS 원전에서 CC BY-NC 4.0을 확인했다. https://registry.opendata.aws/amazon-last-mile-challenges/

비상업적 연구 사용에 한하여 조건을 확인한 뒤 다운로드하는 예:

~~~sh
aws s3 sync --no-sign-request s3://amazon-last-mile-challenges/almrrc2021/ ./almrrc2021/
~~~

명령 출처: University of Waterloo TSP 페이지 https://www.math.uwaterloo.ca/tsp/amz/data.html . 본 조사에서 파일을 실제 내려받아 실행하지 않았다. 상업적 게임/제품 학습·배포에 사용할 권한이 있다고 해석하지 않는다. 필요한 경우 권리자 별도 허가를 받아야 한다.

이 데이터는 배차 모델의 거리 외에 방문 서비스시간, 기존 운전자 선택, 시간 창 등의 입력이 어떻게 기록되는지 시험하는 보조 자산이다. 택배 배송의 차량 수나 주행시간 분포를 자동차 인바운드에 이식하지 않는다. 연구 문제의 구조와 비슷한 부분에만 활용한다.

### 5.3 공개 표준 예제를 먼저 자동 회귀 시험으로 전환

현장형 계층 테스트는 다음과 같이 한다.

| 레벨 | 테스트 입력 | 기대 출력/증거 |
|---|---|---|
| P0 | Oracle min-max 예제 | 수요 차감 여부에 따른 515/425, 제안량과 실물 입고량 구분. 위 공식 예제 |
| P1 | Odette LK03 부록 A 예제 | 합산 3/7 적합(표시 약 43%); 공란 구간 제외; 지연 보충과 과납 처리. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| P2 | 자체 합성 DELFOR/DELJIT 릴리스 갱신 이벤트 | 신규 버전·취소를 적용하되 과거 예측 스냅숏 불변. 향후 지시를 조기 노출하지 않음. VDA 4984/4985 참고 |
| P3 | 작은 VRP/TMS 합성 예제 | 유한 fleet, 고정 방문, 창, 도크 중복, 적재 제약. OR-Tools 및 PyVRP 문서 참고 |
| P4 | 자동차 산업 인스턴스 (기존 Q135 Renault 데이터) | 복수 품목 운송·재고·다기간 이동 검증, 새 실무형 어댑터의 적합성. 기존 보고서 URL |
| P5 | 자체 작지·BOM·종료 장부 결합 합성판 및 봉인된 held-out 판 | 실제 정지/작지/비용·법규·fallback·예외 계획을 동시에 검증 |

모든 레벨을 통과해도 실제 BMW, Toyota, Škoda, Hyundai 공장의 계획에 대한 교정/검증으로 인정할 수 없다. 공개 벤치마크는 재현 시험이며, 외부 현장 검증에는 실제 입력과 측정된 결과가 필요하다.

## 6. (e) TAKT 적용: 재현 가능한 대조 실험 및 반증

### 6.1 질문을 정책 비교로 제한

학술적 기존 보고서에는 단일 품목 우선순위, BOM 후보, 결합 투어, 확률 rollout, ALNS 비교가 이미 있다. 이번 시각에서는 아래 두 질문을 별도로 검증한다.

- H-P1: 강한 현장 기준인 정규 투어 + 확정 요구/min-max + 실행 제약 위에서, pegging과 결합 부품 부족에 기반한 예외 배차를 추가하면 비용 또는 서비스가 개선되고 기존 약속과 법규를 지킨다.
- H-P2: 동일한 예외 후보·실행 제약·계산 예산에서 확률 예측이 평균/점 예측보다 나은 의사결정을 내리는가.
- H-P3: 기존 동적 배차보다 정규 계획과 예외 복구를 분리하는 방식이 계획 churn를 낮추며 보정 비용 및 작지 정시율을 악화시키지 않는가.
- H-P4: 현장형 계측(콜오프 시점·약속·도크 및 상류 pegging)을 사용하면 빈 주행 절감이 실제 개선인지 단순히 대기로 전환된 것인지 구분할 수 있는가.

이는 실험 전 가설이며 우월성의 근거가 이미 있다는 주장 아님. 표준 출처는 업무 계약과 지표 정의를 뒷받침하고, 실험 결과만 정책 개선을 입증할 수 있다.

### 6.2 기준판과 실험 팔

| 팔 | 정책 | 고정 항목 / 비교의 의미 |
|---|---|---|
| P-B0 | 현재 활성 tour bundle + replenishment ranking (원 기준판) | 생산 제어·차량수·법규·엔진·난수·원 장부 동일 |
| P-B1 | 고정 정규 경로 + firm call-off, VMI min-max, 가장 빠른 가용/납기 창 우선 삽입 | 강한 실무 기준선. 개발판에서 규칙 및 주기 조정 후 봉인 |
| P-B2 | P-B1 + ETA·도크·차량 가용 예외 대응, 단일 품목 부족 순서 | 예외 재계획 자체의 효과 |
| P-B3 | P-B2 + 상류/하류 pegging, 보완재 결합 부족 및 투어 후보; 평균 예측으로 제한 fleet 공동 선택 | BOM/작지 위험의 효과 |
| P-B4 | P-B3와 동일한 후보·제약을 사용, 계획 시나리오로 기대 비용 평가 | 확률 판단의 추가 가치 |
| P-B5 | P-B4에서 동결 가능한 구간과 수정 허용 구간을 구분하고, 미실행 정규 계획의 재삽입/교환 허용 | 정규계획 안정성-효율성 절충 |

P-B1의 정규 경로는 개발 데이터와 기존 경로 설정에서 만들며 held-out의 미래 수요/지연을 보지 않는다. 85%를 억지로 고정하지 않는다. P-B2~5 모두 유한 fleet을 동일하게 유지하고 spot에 외부 차량을 몰래 추가하지 않는다. 외부 조달이 필요한 실제 비상 운송 모델은 별도 실험에서 명시적 외부 비용과 fleet 계약을 넣는다. 조립 순서 변경을 할 수 없는 현 상태라면 모든 팔 동일한 생산정책으로 유지한다.

P-B3/B4에 같은 후보군을 넘겨 비교할 때, 한 쪽에 더 많은 후보 평가 횟수나 하드웨어를 허용하지 않는다. 동일 시간 예산이지만 확률 평가가 시간이 더 들 수 있으므로, 고정 후보집합을 이용한 선택 비교와 동일 wall-clock에서 얻는 end-to-end 비교를 모두 기록한다. 시간 예산이 정해져 있지 않다면 개발 실험에서 실제 정책 호출 허용시간을 측정 후 사전등록하며, 외부에서 산업 표준 시간값을 찾지 못했으므로 not found.

### 6.3 시간창·정보 갱신·도크 충돌을 검사하는 합성 단위시험

기존 일반 보고서의 단순 보완재 toy를 반복하지 않고, 이번에는 계획/정보 계약을 검사한다. 아래는 모두 작성자가 만든 합성 입력으로 실제 공장 수치가 아니다.

| fixture | 입력과 사건 | 기대 결과 |
|---|---|---|
| F1 릴리스 개정 | p에 대해 t=0 예측 10개, t=2 firm 6개, t=4 firm 8개로 변경, t=6 취소; 각 개정의 known_tick=발행틱 | t=1에 10개는 예측, t=3에 6개 firm, t=5에 8개 firm(6+8 아님), t≥6은 취소. 미래 개정은 앞 시점에 보이지 않음 |
| F2 VMI 계획과 생산 | 현재 재고 2개, 미입고 확정 8개(ETA 10틱), 당장 배치 필요 3개. min=4, max=12, open demand=3 | net A=7이므로 min-max상 신규 제안 없음. t<10에 다른 도착이 없고 예약 중복 없으면 3개 배치 개시는 불가. 재고계획 가용량과 물리재고를 구분 |
| F3 측정점 | 확정 납품창 종료 t=10, 공급자 출하 t=9, 고객 도착 t=11, 하차 완료 t=12 | 출하 기준 적합, 도착 기준 지연, 실제 생산 투입은 t=12 이전 금지(가정한 사건 순서) |
| F4 도크/정규 계획 | 도크 1개, 두 트럭 t=4 도착, 서비스 각각 3틱, A의 슬롯 먼저 고정 | A 서비스 [4,7), B [7,10) 이상. B의 적재를 즉시 사용 가능 재고로 기록하면 실패. 동일 도크 중복 예약 금지 |
| F5 취소 및 고정 적재 | 운송 중인 트럭의 요구가 취소됨 | 수량이 사라지면 실패. 합법적 회송/대체 수령/보관 중 허용되는 물리 행동 또는 명시적 미해결 |
| F6 법규 경계 | EU 단순 540 운전틱 한도에서 이미 530틱 운전한 기사, 다음 운행 20틱, 휴식 없음 | 연속 운전 한도 초과 후보 거절. 근무 초기 상태와 누적 시간을 이어야 함 |
| F7 VMI 및 DA 구분 | VMI 최소/최대 [5,10], 3개 고정 측정시점 재고 4,7,12 | VMI 1/3 적합. 계약상 배송지시가 없다면 LK03 일반 납품 정확도 분모를 만들어내지 않음 |
| F8 정규계획 삽입 | 새 요청 k를 넣으려는 두 후보 중 하나가 확정 방문을 이동, 다른 하나는 확정 방문 그대로 유지하고 예외 요청을 늦춤 | 첫 후보는 하드 불가(동결 상태), 두 번째는 지연 기록. 비용이 싸다는 이유로 첫 후보를 허용하지 않음 |

F1/F3/F7은 Odette/VDA 개념의 프로젝트 구현, F2는 Oracle 예제의 변형, F4/F8은 SAP TM 제약의 변형, F6은 EU 기본 조건의 단위시험이다. 근거 URL: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/famml/how-min-max-planning-replenishment-quantities-are-calculated.html ; https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/c5e165f3a1974bbdafa35108c2689c76.html ; https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02006R0561-20241231

F3의 actual arrival 기준은 계약이 그 측정점을 선택한 경우에만 해당한다. F6은 이미 연속 운전 누적값을 알고 있는 단순 사례이며 분할 휴식/면제 등은 별도 시험이다. F2의 min/max는 후보 정책의 실패가 아니라 단품목 보충만으로는 지금 생산을 지키기 어렵다는 대조군의 의도된 특성이다.

### 6.4 개발·검증·held-out 분리

- 개발판: Leipzig/Regensburg. 기존 활성 판과 과거 튜닝 이력을 확인 후 정규 루트, min/max 설정, 계획 예외 트리거, 후보 제한 및 시간예산을 결정.
- 1차 held-out: Mlada Boleslav의 아직 정책 튜닝에 사용하지 않은 네트워크/수요 변형을 우선 봉인한다. 동일 EU 법규를 두 팔에서 공유하고, 도크 경쟁의 영향을 볼 수 있는 시험으로 제안한다. 단순히 이름이 다른 기존 판을 사용했다고 진정한 held-out이 되지 않는다.
- 2차 외부검증: Mikawa, Asan, Spartanburg에서 각각 미사용 변형과 시드를 사용한다. 지역별 법규 개선은 별도 팔로 진행한다. 기존 일반 보고서는 Mikawa를 주 held-out으로 제안했으므로, 이번 변경은 현장 도크/규칙 가설을 분리하기 위한 작성자 제안일 뿐이며 이미 봉인된 판정 계약이 있다면 그 계약을 우선한다.
- 테스트 manifest에 코드 commit, board hash, 초기 재고·WIP·작지·동결 계획·법규 상태, 정책 설정, EDI/forecast 공개 이력, 각 외생 시드 스트림의 버전, 장부 버전, 하드웨어, wall-clock 예산과 fallback을 기록한다.
- 같은 외생 입력/사건 ID를 짝으로 맞추고 실제 미래 평가 난수는 정책의 계획용 시나리오 RNG에서 격리한다. 사건 순서가 달라질 때 같은 시드 문자열만으로 공통 외생 사건이 같다는 보장은 없으므로 공급 차질·수요 개정·공통 이동 지연 등의 독립 스트림을 비교 전에 검증한다.
- 새 시드 예시: Q135-PRACTICE-dev/001~030, valid/001~030, heldout/001~030. 문자열이 실제 엔진의 시드 형식과 다르면 정수 ID로 매핑해 manifest에 기록하고 과거 사용 여부를 검사한다. 30쌍은 초기 제안이며 필요한 검정력은 파일럿 분산 및 사용자 판정 계약에서 결정한다. 실제 기존 시드 ID·보류판 이력 not found.

### 6.5 실무형 stress profile

| 요인 | 시험 수준 (실험 설정 제안, 실측 범위 아님) | 이유/출처 |
|---|---|---|
| firm horizon | 현재판의 공개 시점, 0/12/24/48시간의 합성 고정창 | 자동차 실제 동결창의 존재와 사례 2일; https://doi.org/10.1108/IJOPM-12-2022-0806 |
| 정규계획 | 원래 정규 투어, 예외만 허용, 수정 허용 범위 확장 | Renault 정규/스팟 병행; https://www.ptvlogistics.com/en-us/about/our-customers/Renault |
| ETA 충격 | 0/30분/4시간 지연을 선정 lane에 주입, 분포 추정치 아님 | Renault 문서에서 사례의 허용/정지 가능 시간; https://www.ptvlogistics.com/en-us/about/our-customers/Renault |
| 도크 | 기본 용량, 한 공유 도크 서비스시간 1.5배, 일시 폐쇄 | Škoda의 대기 사례와 TM 처리자원; https://www.skoda-storyboard.com/en/press-releases/skoda-fablab-tests-and-optimises-image-analysis-technology-as-part-of-an-ai-pilot-project/ ; https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/c5e165f3a1974bbdafa35108c2689c76.html |
| 운송 공급력 | 현재 M대, floor(0.9M), floor(0.75M)(최소 1), 같은 비교에서는 동일 차량수 | 유한 차량 경합 가설; 수치 자체는 작성자 제안 |
| forecast 개정 | 무개정, 경험적 오차, 동시 부족 충격; 실현 시점/공개시점 분리 | EDI/계획오차 사례; https://www.odette.org/process/ordering ; https://doi.org/10.1108/IJOPM-12-2022-0806 |
| 포장량 | 현 마스터, 합성 고정 배수, 차량 중량과 부피 동시 제약 | Oracle 포장 주문배수 제약 및 TM 용량; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/famml/how-min-max-planning-replenishment-quantities-are-calculated.html |
| 계획 재실행 | 사건 기반, 15/30/60분 타이머 보조, 동결 구간 고정 | SAP 실행지연 대응 및 증분계획; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/08af42c5f7ad455d81500e5f1d5a9f82.html |

각 요인을 우선 하나씩 변화시키고 사전에 정한 일부 조합을 시험한다. 30분 또는 4시간의 shock를 실제 발생 확률로 취급하지 않는다. 오차를 주입할 때는 최종 수요·공급의 비음수와 변경 계약을 만족하도록 생성한다. 정규 경로 스케줄이 없으면 개발판에서 구성해 별도 기준선을 만들고, 현행 정책과의 비교에서 불리하도록 일부러 느슨하게 만들지 않는다.

### 6.6 결과 기록 및 채택/실패 기준

시드 s에서 비용·정시율의 짝 차이:

$$
\Delta C_s=C_{accrued,s}^{new}-C_{accrued,s}^{baseline},\qquad
r_s=100\Delta C_s/C_{accrued,s}^{baseline}.
$$

$$
\Delta O_s=OTIF_{work,s}^{new}-OTIF_{work,s}^{baseline}\quad[\mathrm{pp}].
$$

OTIF_work는 이미 0~100% 단위로 정의했으므로 위 차이에 100을 다시 곱하지 않는다. 기준 비용이 0이면 상대차는 NA. 독립 시드 짝들의 평균 및 표준오차를 계산한다:

$$
\bar X=\frac1n\sum_sX_s,\quad
SE=\sqrt{\frac{\sum_s(X_s-\bar X)^2}{n(n-1)}},\quad
CI=\bar X\pm t_{1-\alpha/2,n-1}SE.
$$

여기서 X는 r 또는 Delta O 등의 짝별 차이, n은 독립 시드쌍 수, alpha는 사전 정한 오류율이다. 시드 짝의 독립성과 차이의 분포 조건을 점검한다. 통계법은 기존 Q135 일반 보고서의 NIST 짝 비교 출처와 일치: https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm . 동일 엔진의 24,780개 틱을 독립 표본으로 삼지 않는다.

채택 기준은 프로젝트의 이미 동결된 판정 계약(비용 한계, 정시율 margin, 신규 법규위반 0, 신규 blocked 작지 0)을 최우선 적용한다. 수치 한계가 아직 동결되지 않았다면 예시로 기존 일반 보고서의 상대 비용 비열등 +1%, 정시율 비열등 -0.5pp, 양측 95% CI, 최소 하나의 우월성 조건을 그대로 비교 기준 후보로 둔다. 이 값들은 산업 표준이 아니며 변경 결정권은 프로젝트에 있다. 다중 비교를 할 경우 주 비교를 먼저 고정하고 보조 결과를 별도 표시한다. P-B0 vs P-B4는 현행 대비 효과, P-B1 vs P-B3는 현장 기본 대비 보완재 예외 효과, P-B3 vs P-B4는 확률 평가 효과의 주된 진단으로 사용한다.

**반증 또는 채택 금지:**
- F1~F8의 하드 계약 실패, 미래 실현 입력 노출, 자재 보존·도크 중복·차량 중복·법규 위반, 동결 콜오프 불법 변경 발생.
- held-out의 보정 비용이 허용범위를 명확히 초과하거나 정시율이 비열등 한계보다 명확히 낮아지는 경우. CI가 경계를 가로지르면 미입증이며 반증과 구분.
- 정규 노선의 변경량을 줄이는 대신 기한 경과 미완료 작지가 늘고 프로젝트 계약을 실패하는 경우. 정규 비율만 높았다는 이유로 합격 금지.
- P-B3와 같은 후보 및 제약의 P-B4가 동일 계산 예산에서 손해를 보거나 반복적으로 fallback 때문에 서비스/계산 계약을 실패한다면 확률 롤아웃 도입의 추가 가치가 반증되거나 미입증된다.
- 원 비용만 낮아지고 보정 비용·종료 미납·동일 후속정책 평가에서 손해가 확인되면 종료 장부 착시 가능성을 보고한다.
- 무단 스팟 차량 추가, 운전자 휴식 초기화, 예정 입고를 실물 재고로 쓴 결과는 비용이 개선돼도 무효다.
- P-B1 자체가 현재 활성 정책보다 약해도 P-B1 대비만 개선됐다고 상용 현장 수준을 넘었다고 주장하지 않는다. P-B0와의 독립 비교가 필수다.

기록 파일 스키마 예시(프로젝트 제안):

~~~text
run_manifest:
  board_hash, code_commit, arm, paired_seed,
  rng_stream_versions, horizon_ticks, active_ledger_version,
  frozen_plan_hash, release_snapshot_hash, fleet_count,
  driver_rule_version, planning_budget_ms, solver_version

decision_log:
  tick, known_until_tick, previous_plan_version, plan_version,
  release_id, requirement_version, candidate_ids, chosen_candidate,
  frozen_constraint_ok, route_feasibility_ok, predicted_cost,
  scenario_count, solve_time_ms, fallback_reason

execution_log:
  event_id, tick, shipment_id, work_order_id, item_id,
  vehicle_id, dock_id, planned_slot, gate_arrival, service_start,
  unload_done, quantity, hold_reason, legal_state

run_metrics:
  raw_cost, accrued_cost, closed_late_cost, open_late_cost,
  stop_ticks, work_OTIF_num, work_OTIF_den, delivery_accuracy_num,
  delivery_accuracy_den, vmi_num, vmi_den, dock_wait_p95_ticks,
  empty_drive_ticks, drive_ticks, exception_count, all_shipments,
  churn_num, churn_den, blocked_orders, violations, timeout_count,
  decision_count, p95_solve_ms, p99_solve_ms
~~~

여러 공급자가 같은 부품을 공급하면 part ID 외에 lane/공급자 ID를 구분한다. 동일 부품의 후속 물리 lot 추적을 가정하지 않으며 shipment/work order 연결은 계획·수량 할당 기록이다. 전체 로그와 집계를 같은 사건 기록에서 재산출할 수 있어야 한다.

## 7. 실무와 학술 모형 간 간극 및 구현 순서

| 학술 모형의 이상화/논점 | 현장 문서와 사례에서 확인되는 차이 | TAKT의 설계 결정 |
|---|---|---|
| 수요 벡터를 기간 시작에 준다 | 확정 지시·예측의 시점과 버전, 계약이 다름. VDA 4984/4985 및 OEM 사례 | 릴리스 이력과 known_tick을 첫 번째 계약으로 |
| 다품목 배송량을 독립 결정 | 조립용 모듈·생산 스케줄·BOM 연결이 업무의 핵심. SAP pegging과 Odette | 다품목=보완재라는 가정 금지. 작지별 공동 충족 및 상류 전파 |
| 반복적으로 전체 계획을 다시 최적화 | 정규 경로와 예외, 기존 운송계획의 증분 수정. Renault와 SAP TM | 고정 prefix 및 예외 재삽입, churn 기록 |
| 단일 목적 비용, 동종 차량 | 차량·처리자원·운영시간 및 지연 페널티 구분. SAP TM 및 국가 법령 | 법규·자원 제약을 하드, 납기 및 비용을 정의된 소프트로 |
| 수송 거리 최적화 | 현장 게이트 대기·도크·정지 위험도 함께 문제. Škoda 및 Renault 사례 | 적재, 대기, 하차 완료, 정지 장부를 함께 계측 |
| 주문 충족률이 하나 | LK03 배송 정확도·VMI·SCOR 완전주문은 서로 다른 분모 | 기존 작지 정시율과 납품/재고 서비스 KPI 분리 |
| 공개 코드/데이터에서 충분한 검증 | 표준은 알고리즘을 인증하지 않고 산업 데이터는 일부 제약만 포함 | 레벨별 회귀 테스트 → 봉인 판 → 실제 현장 로그 검증 |

원전: https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 ; https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 ; https://doi.org/10.1108/IJOPM-12-2022-0806 ; https://www.odette.org/process/ordering ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/02e4ab50135e0c0be10000000a423f68.html ; https://www.ptvlogistics.com/en-us/about/our-customers/Renault ; https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/c5e165f3a1974bbdafa35108c2689c76.html ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://scor.ascm.org/performance/reliability/RL.1.1 ; https://www.skoda-storyboard.com/en/press-releases/skoda-fablab-tests-and-optimises-image-analysis-technology-as-part-of-an-ai-pilot-project/ .

구현 우선순위(작성자 권고):
1. 계측만 추가하여 계획 및 실제 사건, 납품 계약과 작지, 종료 미납·정지 이유, 도크와 운전자 시계를 분리한다. 기준판의 행동과 원 장부는 바꾸지 않는다.
2. Oracle min/max 및 LK03 부록 예제, 합성 F1~F8을 단위시험으로 통과시킨다.
3. 현장형 정규/예외 기준 P-B1/P-B2 및 현재 기준 P-B0를 봉인한다.
4. pegging의 부족 연결과 보완재 투어 P-B3, 확률 평가 P-B4를 각각 짝 시험한다. 실제 효과가 없으면 복잡한 알고리즘으로 확대하지 않는다.
5. 특정 임계값이나 fleet 구성의 최적화를 주장하려면 실제 판에서 비용과 서비스의 근거를 얻고 held-out을 통과시킨다. 지역 법규와 JIS, 포장, 트레일러 교체의 상세 모형은 실측/계약이 확보된 것부터 별도 추가한다.

**확립된 부분:** 협회·표준 및 제품 문서에서 확인된 납품정보 교환, KPI 분모, VMI 기준, 보충량 규칙, pegging, 처리자원·적재 제약, 증분 운송계획의 존재. 위 각 절의 원전이 이를 뒷받침한다.

**실무 사례지만 일반화 불가:** 특정 OEM의 계획 동결 기간·재고 시간·정규 운송 비율·단거리 셔틀·게이트 대기, AIAG 소개의 최대 개선율. 사례 범위와 수치 정의를 3절에 명기했다. 제품 기능 문서의 최적화/감소 주장을 독립 실험의 효과 크기로 간주하지 않는다.

**검증 가설:** 정규 경로+예외 배차+보완재 위험의 우월성, 시간 버퍼·동결창의 최적값, 확률 평가의 추가 가치, 실제 비용/정시율 개선. 위 연구의 범위에서 TAKT 직접 실험 결과는 not found.

**조사 한계 및 결정 공개:** 선행 파일 전체를 GitHub로 불러와 제목/URL 목록과 주요 내용을 확인했으며 중복 문헌 조사를 의도적으로 줄였다. 일부 SAP Help Portal은 직접 open에서 본문 표시가 비어 검색에 노출된 공식 문서 텍스트로 제한했다. Continental 공개 PDF의 텍스트는 확인했으나 페이지 스크린샷은 cache miss로 실패했다. Jonsson 등의 출판사 직접 열기는 실패하여 대학 원문 §3.2와 출판사 검색 결과 및 일부 페이지 이미지로 확인했다(해당 페이지 이미지 요청 일부 실패). 등록형 EDI ZIP 내부 전체, ISO 규격 유료 원문, MMOG/LE 전체 질문지 및 실제 계약 세부, 상용 최적화 구현은 확인하지 못했다. 실제 데이터/벤치마크 다운로드, 솔버 설치/실행, 독립 원가 검증은 하지 않았다. 따라서 이 보고서는 현장 실증 결과가 아니라 실무 자료를 근거로 한 구체적 검증 설계다. 국가별 휴식 예외의 전수 적용도 검증되지 않았다. P-B 팔 구분, 주 held-out, 시드 예시, stress 수준, churn, 보정 장부 및 시간예산 설정은 작성자가 제안한 사항이며 승인된 현장 정책은 아니다. 기존 판정 계약을 변경하지 않는다.

## 8. 현장 관점이 TAKT에 바꾸는 것 → 지원 원전

| 우리 사례에 대한 변경 권고 | 지원 출처 및 한계 |
|---|---|
| 작지/수요의 공개 시점·개정·firm/forecast를 별도 상태로 관리 | VDA 4984/4985 https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 ; https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 ; OEM 사례 Jonsson 등 (2024) https://doi.org/10.1108/IJOPM-12-2022-0806 |
| VMI min-max + 콜오프 + 정규 밀크런을 강한 기준판으로 추가 | Oracle https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/famml/how-min-max-planning-replenishment-quantities-are-calculated.html ; Toyota https://www.toyota-global.com/company/history_of_toyota/75years/data/automotive_business/production/logistics/production_parts/index.html ; LK03 https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| 부품 부족을 BOM pegging과 결합 도착으로 계산하고 안전재고·시간 버퍼는 예측오차로 설정 | SAP PP/DS https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/02e4ab50135e0c0be10000000a423f68.html ; SAP IBP https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/252c83bbf8184915a56d4cdd0917ef06/cdbbdf46dc8d4212b97d0255f0af93a9.html ; TAKT의 실제 계수 not found |
| 정규 경로와 예외 복구 분리, 유한 fleet의 삽입/교환/대기, 기존 약속 고정 | Renault 사례 https://www.ptvlogistics.com/en-us/about/our-customers/Renault ; SAP 증분계획 https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/4918f3521f979a72e10000000a4450e5.html?locale=en-US&state=PRODUCTION&version=2023.latest ; OR-Tools https://developers.google.com/optimization/routing/routing_options |
| 실제 게이트·도크·하차완료·공간/중량 제약 및 법규 하드 검사 | Škoda https://www.skoda-storyboard.com/en/press-releases/skoda-fablab-tests-and-optimises-image-analysis-technology-as-part-of-an-ai-pilot-project/ ; SAP TM https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/c5e165f3a1974bbdafa35108c2689c76.html ; EU https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02006R0561-20241231 ; 미국 https://www.fmcsa.dot.gov/regulations/hours-service/summary-hours-service-regulations ; 일본 https://driver-roudou-jikan.mhlw.go.jp/truck/notice ; 한국 https://law.go.kr/lsLinkCommonInfo.do?lsJoLnkSeq=1019758137 |
| 작지 정시율·종료 미납·납품 정확도·VMI를 구분하고 보정 장부 병기 | LK03 https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; SCOR https://scor.ascm.org/performance/reliability/RL.1.1 ; 보정식은 프로젝트 명세에서 도출, 외부 동일 장부 not found |
| 공개 솔버/실운행 자료는 제한된 모듈 테스트에 사용, held-out 짝 결과로 판단 | OR-Tools https://github.com/google/or-tools/blob/stable/LICENSE ; PyVRP https://github.com/PyVRP/PyVRP/blob/main/LICENSE.md ; AWS CC BY-NC 데이터 https://registry.opendata.aws/amazon-last-mile-challenges/ ; 기존 IRP 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q135/webgpt.md ; 테스트 임계값은 프로젝트 사전등록 |
