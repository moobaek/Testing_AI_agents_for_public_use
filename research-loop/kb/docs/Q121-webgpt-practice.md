---
id: Q121-webgpt-practice
question_id: Q121
domain: logistics
source: webgpt-practice
title: 생산 · 물류 시뮬레이션에서 옮겨 다니는 병목을 찾는 법
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q121 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 자동차 인바운드 물류의 이동 병목: 현장 실무·표준·벤더 관점

조사일: 2026-11-29 (KST). 대상: TAKT의 생산·운송 결합 이산사건 시뮬레이션. 질문: 활동기간법(APM), 화살표법, 전환점법, 민감도·쌍대가격법 중 무엇이 현장에서 실제로 쓰이고, 공통 트럭 차량군의 제약을 어떻게 식별하고 검증할 것인가?

## 0. 결론 — 논문 탐지기를 현장 운영의 판정 계약으로 바꾸기

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q121/webgpt.md (읽은 blob SHA de8cabbd2d3b361099d1e299eda40ac80ead9974)를 먼저 읽었다. 원 논문의 직렬선 비교, AGV/항만 연구, APM의 수학적 정의, 공유 자원 그래프, CRN 실험 등의 반복은 최소화한다. 이 글의 독립 기여는 자동차 산업의 실제 평가 기준, Bosch 현장 순회, 상용 DES/TMS의 상태·용량·실험 인터페이스, 공개 재현 자료의 구분, 운영자가 읽고 실행할 수 있는 진단 계약이다.

**권고: 병목 판정을 ‘현장 순회 + 상태 원인 코드 + 합법적 차량/도크 용량의 교차 실험’이라는 세 단계로 운영한다.** 현장판에는 상태와 재고에서 발견한 증상, 자원을 실제로 막고 있는 원인, 실행 가능한 레버의 비교 결과를 각각 독립 표시한다. APM은 조기 후보 탐지에 유용하지만, 특정 트럭이 오래 바쁘다는 사실을 그 트럭의 증차 가치로 번역하지 않는다. Arrow와 Turning Point는 물리적으로 직렬인 부분 구간의 관측용이다. 쌍대가격은 연속 완화에서의 희소성을 표시하고 실제 정수 배차와 다른 장부에 대해서는 개입으로 검증한다. 이는 본 보고서의 설계 제안이며 적용 완료나 인증을 뜻하지 않는다.

| 근거의 지위 | 이번 조사에서 확인한 사실 | 우리에게 의미하는 것 |
|---|---|---|
| 제정 표준 | ISO 22400-2:2014는 생산관리 KPI의 산식·단위·시간 특성을 정의한다. https://www.iso.org/standard/54497.html | 분모와 상태 매핑을 먼저 고정 |
| 산업 권고 | Odette/AIAG LK03 v2.01(2020)은 품번별 납품 정확도와 생산 차질을 구분한다. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf | 작지 정시율과 실제 물류 납품 정확도를 별도로 기록 |
| 현장 적용 보고 | Bosch의 Bottleneck Walk는 생산 상태와 버퍼 재고의 반복 관찰로 미계측 물류 공정을 찾았다. https://doi.org/10.1007/s12159-015-0127-2 | 현장형 비교 기준을 하나 더 추가 |
| 벤더 기능 | AnyLogic 차량군, FlexSim Task Executer, Siemens Plant Simulation은 자원 통계 또는 실험 기능을 제공한다. https://anylogic.help/library-reference-guides/material-handling-library/transporterfleet.html ; https://docs.flexsim.com/en/24.2/Reference/3DObjects/TaskExecuters/TaskExecuterConcepts/TaskExecuterConcepts.html ; https://www.siemens.com/en-us/products/tecnomatix/plant-simulation-software/ | 엔진 내부를 바꾸기 전에 로그 계층을 구현 |
| 법적 제약 | EU 도로운송 운전자 운전·휴식 규칙은 가용 용량의 경계이다. https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02006R0561-20241231 | 쉬는 차량을 일반 idle과 분리, 휴식 완화 금지 |
| 미확인 | 자동차 공장 간 공유 트럭군에서 네 방법의 정확도·최적 창·보편 포화 임계값·비용 절감률을 동시에 검증한 산업 표준 또는 공개 실측 데이터: **not found** | 내부 반증 실험이 필요 |

이 글의 **not found**는 공개적으로 확인 가능한 자료의 조사 범위에서 근거를 찾지 못했음을 뜻한다. 해당 방법·자료가 존재하지 않는다는 주장이 아니다. 벤더 성과 보고는 독립 현장 검증과 구분하고, 사례 수치와 설계 가정을 구분한다.

## 1. 실무에서 무엇을 결정하는가 (a)

### 1.1 운영 경계와 의사결정 장부

사용자 제공 조건 및 내부 브리프 00-PROJECT-BRIEF.md (2026-11-28, 공개 URL not found): 공장 간 부품 운송, 배차 투어, 공장의 AND BOM 조건, 30초 틱, 약 8.6일 유한 기간(Leipzig 24,780틱), 짝 시드 평가. 지명은 판의 모티프이지 실제 해당 공장의 원시 데이터라는 주장이 아니다. 내부 계측 결과는 잠정치이다.

의사결정은 다음 세 역할로 분리할 것을 제안한다.

| 역할 | 결정 | 시점에 볼 수 있는 정보 | 결과의 단위 |
|---|---|---|---|
| 생산·물류 현장 담당 | 어느 공장·품목·운송 단계에서 공급이 끊기는가 | 배치 준비 여부, 부족 품목, 실제/계획 입고, 도크 대기·입출차 | 정지 틱, 부족 수량, 사건 ID |
| 배차 담당 | 어떤 실행 가능한 차량/투어가 어떤 요청을 맡을 것인가 | 준비된 화물, 위치, 적재 공간, 차량·운전자 스케줄, 이미 예약된 작업, ETA 예측 | 요청/투어 ID, 지연 예상 틱 |
| 생산물류 설계 담당 | 증차·도크·교대·회송 정책 중 어디를 바꿀 것인가 | 기준판, 운영 비용, 시나리오와 가용 레버 | 비용 차이, 생산량, 정시율, 제약 위반 |

이 역할 분리는 SAP TM의 주문·배차·운송 모니터링·제약과 KPI 지원 기능(공급사 문서) 및 VDI 3633-1의 시뮬레이션 목적과 설계 범위에 착안했다. 실제 사용자 조직의 직무명이라는 주장은 아니다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/9c27c9535f267414e10000000a174cb4.html?locale=en-US ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals

시점 $t$에 이용 가능했던 정보만 $\mathcal F_t$라 정의한다. 미래 난수·미래 활동기간 종료·실제 미래 도착은 제외한다. 정보의 발생 시각과 관측 시각이 다를 수 있으므로 두 시각을 저장한다. 예를 들어 예정 ASN(Advance Shipping Notice)은 배송 확정의 근거가 아니며 실제 입고 확인과 분리한다. 관련 산업 근거는 Odette/AIAG LK03 §2.1–2.2, §3.1의 출하 통지와 실제 수량/시간 정보 구분이다. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

### 1.2 작지 정시율과 업계 납품 정확도는 서로 다른 KPI다

**제정 표준과 산업 권고.** ISO 22400-1:2014는 MOM KPI의 개념과 용어, ISO 22400-2:2014는 정의·산식·단위를 다룬다. ISO의 공식 페이지상 22400-2 개정판 ISO/PRF 22400-2는 승인 단계이며 아직 발행 표준이 아니다(2026-11-29 조회). https://www.iso.org/standard/56847.html ; https://www.iso.org/standard/54497.html ; https://www.iso.org/standard/87563.html

Odette와 AIAG 공동 권고 LK03(2020년 5월), §2.1.3–2.1.5, 부록 A의 납품 정확도는 합의된 품번·기간별 수량과 시간, 이전 기간의 과부족을 함께 평가한다. 출하 기준(FCA/EXW)과 도착 기준(DDP/DAP)의 측정점을 계약에 따라 선택하며, 일정이 없는 품목·기간은 조건에 따라 분모에서 제외한다. VMI는 별도 최소·최대 재고 수준의 준수 측정으로 변형한다. 식과 예제를 공개 PDF의 인쇄면 11, 20에서 확인했다. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

$$
DA = 100\frac{\sum_{(p,w)\in M} I_{p,w}^{accurate}}{|M|}.
$$

$p$는 품번(공급·수령 장소는 별도 구분), $w$는 합의된 납품 기간, $M$은 평가 대상 품번-기간 집합, $I^{accurate}$는 수량·시간·이전 기간 과부족 조건을 만족하면 1, 아니면 0. 단위 %. 분모 0은 NA로 처리하는 것이 우리 구현 제안이다. 이 식은 LK03의 기간 집계형 정의이며 시퀀스 단위 납품·VMI의 세부 변형은 별도 계약이 필요하다.

반면 우리 작지 정시율은 사용자 명세:

$$
OTIF_H=100\frac{\sum_{j:d_j\in[0,H]}\mathbf 1[C_j\le d_j]}{|\{j:d_j\in[0,H]\}|}.
$$

$j$는 작지, $d_j$ 납기 틱, $C_j$ 완료 틱(미완료는 $\infty$), $H$ 종료 틱. 기간과 작지 코호트를 정책 간 고정한다. 작업 완료를 물류 인도 완료로 대체하지 않는다. LK03와 동일 지표라고 부르지 않으며 외부 목표치를 임의 적용하지 않는다.

LK03 §2.4는 생산 차질에서 순서/계획 변경, 미완성 제품, 생산 정지를 구별한다. §3.1은 사건 통지→즉시 조치→근본 원인→효과 확인→종결의 운영 절차를 권한다. 따라서 우리 사건 테이블에 stop/held/incomplete/schedule-change를 별도 분류하고, 진단이 끝나도 개입 효과가 확인되지 않으면 해결로 표시하지 않는 것이 합리적이다. LK03의 가격표 또는 모든 공장에 적용되는 정지 1분당 비용: **not found**. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

### 1.3 손실 원인과 손실 위치를 분리하는 계약

우리 판에서 정지·지각 비용이 발생하는 공장과 개선해야 할 자원은 동일하지 않을 수 있다. 공급사에서 준비가 안 되었거나, 트럭/운전자가 부적격이거나, 수령 도크가 막혀도 조립 쪽 정지 플래그는 비슷하게 나타난다. 이는 우리 명세에서 도출한 반례다.

원 장부는 유지한다. 별도로, 납기 이후 경과 지각을 종료까지의 관측으로 비교한다. 사용자 명세상 지각료는 완료 시에만 부과되기 때문에 미완료 주문의 누락분을 보조 장부에서 드러낸다.

$$
J_{\rm accrued}=J_{\rm original}+\sum_{j:C_j>H,\ d_j<H} q_jr_j(H-d_j)_+ .
$$

$q_j$ [개]는 작지 전체 수량, $r_j$ [비용/(개·틱)]는 단가. 위 보정은 판 종료까지 release된 작지에 한정하고 release≤due, 완료 시 전체 수량 기준, 기존 장부에서 미완료 지각이 청구되지 않는 조건이다. $\max(0,H-d_j)$의 틱 경계와 기존 장부를 일치시킨다. 종료 후 미래 지연은 추정하지 않으며 원 장부를 대체하지 않는다. 이를 의무화하는 자동차 표준은 not found; 우리 명세에 대한 수학적 귀결이다. 산업적 관련성은 LK03의 backlog·납품 측정 계약 및 생산 차질의 분리이며, 지각 비용 보정식 자체가 LK03에 있다는 뜻은 아니다. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

## 2. 현장 표준·권고의 실제 적용 범위 (b)

| 발행 주체·문서 | 확인한 범위 | 적용 제안 / 확인하지 못한 범위 |
|---|---|---|
| VDI 3633:2018 용어, VDI 3633 Blatt 1:2014 기본 | 물류·물류 흐름·생산 시뮬레이션의 용어, 준비·실행·평가 지침. https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-simulation-of-systems-in-materials-handling-logistics-and-production-terms-and-definitions?cHash=5115099da1c3272df981bee73f37b662&tx_form_formframework%5Baction%5D=perform&tx_form_formframework%5Bcontroller%5D=FormFrontend ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals | 공장·차량군·상태·목적·실험 정의 통일; APM을 필수로 정한 조항 not found |
| VDI 3633 Blatt 2:2026-02 **초안** | 요구사항 명세와 발주자·수행자 간 성공 측정, 이의 제기 기간 종료. https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-2-simulation-of-systems-in-materials-handling-logistics-and-production-requirements-documentation | 요구사항과 판정 계약 문서화. 제정판이라고 부르지 않음 |
| VDI 3633 Blatt 13:2023-02 **초안** | 데이터·모델·실험·결과의 검증과 타당화. https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation | 무해한 계측, 재실행 동일성, 실제 용도에 대한 검증을 별도 문턱으로 설정. 전문 유료, 세부 준수 여부 not found |
| ISO 22400-1/2:2014, IEC 62264 연계 | 제조 운영 KPI, 작업 단위/시간 모델, 생산 주문·인원·물류 요소. https://www.iso.org/standard/54497.html ; https://www.iso.org/obp/ui/?_escaped_fragment_=iso%253Astd%253A54497%253Aen | 생산·운송·비용 분모를 구분. ISO 자체가 이동 병목 검출법을 지정한다는 근거 not found |
| AIAG/Odette MMOG/LE v6 | 공급망 자가평가 및 지속 개선, 용량 계획·위기 관리 지침. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline | 공급사 수요 초과, 외주/예비 용량을 별도 가설로 시험; 라이선스가 필요한 평가 질문 전문은 읽지 못함 |
| Odette/AIAG LK03 v2.01:2020 | 납품 수량/시간, ASN, 차질, 협력 평가. https://www.odette.org/resources/planning-and-performance ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf | 결과 보고 및 사건 종료 계약. APM 정확도 표준 아님 |
| VDA 5050 v3.0.0:2026-03-17 | 인트라로지스틱스 이동 로봇과 fleet control의 작업·상태 데이터 교환. https://www.vda.de/en/news/publications/publication/vda-5050 ; https://github.com/VDA5050/VDA5050 | 상태 인터페이스 참고. 도로 트럭에 직접 적용되는 규격은 아님 |
| SEMI E10 | 반도체 장비 RAM/이용률, 기본 상태와 사용자 정의 하위 상태의 대응. https://www.semi.org/en/Standards/CTR_031244 ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization | 상태 사전 설계 참고. 자동차 도로 차량과 SEMI 준수의 동치성 not found |
| EU Regulation (EC) 561/2006, 2024-12-31 통합본 | 운전시간·휴식의 법적 제약. https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02006R0561-20241231 | EU 판의 실행 가능 투어 제약. 비EU 판에는 그대로 전용하지 않음 |

VDI의 초록과 ISO의 공식 서지·공개 미리보기를 읽었다. 유료 전문 조항은 검증하지 않았다. 이번 질문과 직접 관련된 ASTM·SAE의 공유 차량군 이동 병목 검출 표준, VDA/VDI/ISO/IEC/SEMI에서 네 탐지기를 의무화하는 규정은 **not found**. 표준이 없다는 일반 결론은 내리지 않는다.

### 2.1 상태 분모의 실무 설계

ISO 22400-2:2014 Table 3/4의 공개 미리보기(표 본문은 표준 재판매사 공개 미리보기와 대조)에서 다음 두 산식은 KPI 이름이 같아도 분모가 다름을 보여준다.

$$
AR=\frac{\sum_i AUBT_i}{AOET},\qquad TR=\frac{PQ}{AOET}.
$$

$AUBT_i$는 주문에 투입된 작업 단위 $i$의 실제 busy 시간, $AOET$는 주문 실제 실행시간, $PQ$는 생산 수량. $AR$는 무차원(백분율 표시), 작업 단위의 동시 활동이 겹치면 100% 초과 가능. $TR$은 수량/시간이며 주문 종료 후 계산하는 주문 단위 지표다. 근거: https://www.iso.org/standard/54497.html ; https://standards.iteh.ai/catalog/standards/iso/8a9efc01-6c74-42a2-ad8f-ec19e84b48f0/iso-22400-2-2014 . 이 산식은 공유 차량군을 위한 병목 점수가 아니다.

우리 엔진에 추천하는 상호배타 상태 집계(제안)는 다음과 같다.

$$
T_v(W)=T_v^{loaded}+T_v^{empty}+T_v^{handling}+T_v^{dockwait}+T_v^{cargoWait}+T_v^{rest}+T_v^{fault}+T_v^{idle}+T_v^{other}.
$$

$W$는 관측 기간, $v$는 차량, $T$들은 차량-틱. 물리적 주상태를 하나만 선택하고 배차 예약·원인·법적 제약은 별도 플래그로 겹칠 수 있게 한다. $T_v(W)$는 차량이 시스템에 등록된 관측시간이다. 빠진 시간이 있으면 오류 또는 unknown으로 기록한다.

$$
U_{\rm occupied}=\frac{\sum_v(T_v^{loaded}+T_v^{empty}+T_v^{handling}+T_v^{dockwait}+T_v^{cargoWait})}{\sum_v T_v(W)},\quad
U_{\rm drive}=\frac{\sum_v(T_v^{loaded}+T_v^{empty})}{\sum_v T_v(W)}.
$$

별도로 $U_{\rm available}$는 사전 명시한 서비스 가능 상태들의 시간을 분모로 한다. 법정 휴식과 고장 시간을 분모에 포함하는 전체 기준과 제외하는 운영 기준을 둘 다 보여준다. 운전자 교체가 가능하다면 차량 상태가 아닌 차량-운전자 쌍의 가능 여부를 추가해야 한다. 위 식은 우리 상태 정의에 따른 지표이지 ISO 또는 SEMI 표준 식이라고 주장하지 않는다. 실제 벤더가 상태별 이용률을 사용한다는 근거: https://docs.flexsim.com/en/24.2/Reference/3DObjects/TaskExecuters/TaskExecuterConcepts/TaskExecuterConcepts.html ; https://anylogic.help/library-reference-guides/material-handling-library/transporterfleet.html ; https://www.semi.org/en/Standards/CTR_031244

상태 사건에는 최소한 resource_id, resource_type, state, reason, state_start_tick, state_end_tick, observed_tick, owner_constraint_id, request_id, order_id(알려진 경우), plant_id, item_id, policy_version, source/quality를 둔다. 실제 lot 식별자가 없는 우리 재고 시스템은 수량 할당과 물리적 로트 추적을 혼동하지 않는다. VDA 5050 v3의 공개 state.schema에는 timestamp, headerId, serialNumber, orderId, nodeStates, edgeStates, driving, actionStates, powerSupply, operatingMode, errors, safetyState 등이 있다. 이 형태는 상태 원장과 원인·작업 ID를 분리하는 선례다. 도로 트럭용으로 필요한 운전자·도크·재고 필드는 우리가 추가한다. https://github.com/VDA5050/VDA5050/blob/main/json_schemas/state.schema

### 2.2 법으로 정해진 제약은 병목 점수가 아니다

EU 561/2006 통합본 Art. 6–8을 기준으로 일반 도로 화물 운송의 운전·휴식 시간을 아래처럼 변환한다. 예외·적용 범위·차종·감시 주간의 역사까지는 별도 확인이 필요하다. https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02006R0561-20241231

| 항목 | 일반 규정 수치 | 30초 틱 환산 |
|---|---:|---:|
| 휴식 전 누적 운전 기간 | 4.5시간 | 540 |
| 통상 일일 운전 상한 | 9시간 | 1,080 |
| 제한된 일일 연장 | 10시간, 주 2회 이내 | 1,200 |
| 휴게 | 45분, 일반 분할 15분+30분 가능 | 90, 30+60 |
| 정상 일일 휴식 | 11시간 | 1,320 |
| 단축 일일 휴식 | 9시간 이상, 조건부 | 1,080 이상 |
| 주간 운전 상한 | 56시간 | 6,720 |
| 연속 2주 운전 상한 | 90시간 | 10,800 |
| 정상 주간 휴식 | 45시간 | 5,400 |

환산식 $ticks=120\times hours$는 사용자 틱 단위에서 산출. 운전 기간은 규정상 반드시 끊김 없는 물리적 주행만을 뜻하지 않는다. 기타 작업, 대기·휴식의 실제 법적 분류는 운영 규정과 일치해야 한다. 8.6일 판에 주간 상한·주간 휴식이 실제 구현되었는지, 시작 시각과 이전 기간 이력에 따른 초기 잔여시간을 반영하는지 점검해야 한다. 내부 브리프는 일부 기준의 구현을 설명하나 법규 전부를 충족하는지 독립 검증하지 않았다. 비EU 모티프 판에 대한 국가별 법규 및 적용 대상의 검증은 이 보고서의 범위 밖이다(not found로 남김).

운전자 휴식 때문에 전 차량이 정지한 상태와 모든 차량이 작업 중인 상태를 같은 포화율로 표시해서는 안 된다. 합법적인 교대 운전자 추가 또는 운송 일정 재배치의 비용 효과를 비교해야지, 휴식 시간 자체를 삭제하는 팔을 성능 개선으로 인정하지 않는다. 이 판정은 위 규정과 내부 no-new-violations 계약에 근거한 제안이다.

## 3. 방법별 현장 활용과 공유 차량군 해석 (b 계속)

### 3.1 가장 직접적인 신규 현장 근거: Bosch Bottleneck Walk

Christoph Roser, Kai Lorentzen(Robert Bosch GmbH), Jochen Deuse (2015), *Reliable shop floor bottleneck detection for flow lines through process and inventory observations: the bottleneck walk*, Logistics Research 8, article 7. 공개 전문, CC BY 4.0. https://link.springer.com/article/10.1007/s12159-015-0127-2 ; https://doi.org/10.1007/s12159-015-0127-2 . 이전 발표: Procedia CIRP 19 (2014), 63–68, https://doi.org/10.1016/j.procir.2014.05.020 .

원 논문은 전자 데이터 계측이 충분하지 않은 흐름 생산 라인을 대상으로, 공정 상태와 유한 버퍼의 재고를 따라 순회하고 방향을 판단한다. 작업 중·고장·셋업 등의 상태는 병목일 수 있고, 재료를 기다리는 공정은 상류, 반출을 기다리는 공정은 하류를 조사한다. 관찰 지점 사이 화살표가 서로 향하는 범위를 후보로 정하고 반복 순회한다. 특히 이 방법의 목적은 작은 수식의 정밀도보다 현장 작업자가 이해하고 원인 현장을 확인할 수 있는 것이다. 직렬 버퍼가 없는 복잡 생산 유형으로의 확장은 연구 과제로 남는다. https://doi.org/10.1007/s12159-015-0127-2

논문 §4.3의 경험칙을 기호화:

$$
f_b(t)=\frac{n_b(t)}{K_b},\quad
dir_b(t)=
\begin{cases}
upstream,& f_b<1/3\\
downstream,& f_b>2/3\\
unknown,& \text{otherwise}.
\end{cases}
$$

$n_b$는 버퍼 재고, $K_b>0$는 같은 수량 단위의 유한 물리 용량. 방향은 확정이 아니라 가능성이다. 중간 재고의 방향은 불명으로 남긴다. 작은 버퍼의 정수 반올림이나 변화 중인 재고에는 규칙의 신뢰성이 약해질 수 있다. 물리 용량이 없는 우리 품목 재고에 임의 $K_b$를 생성하지 않는다. 출처: https://link.springer.com/article/10.1007/s12159-015-0127-2

현장형 순회 카드(우리 적용 제안):

| 관측 | 다음 조사 지점 | 부정 조건 |
|---|---|---|
| 조립 재료 부족 | 부족 품목별 공급·입고·운송 요청 | 이미 충분한 품목 제외 |
| 공급 재고 충분, 반출 정체 | 준비된 요청의 차량 적격성, 도크 예약 | 운송 요구 자체가 아직 생성되지 않음 |
| 출발 차량 대기 | 운전자, 차량, 화물 준비, 예약 | 단순 idle을 차량 부족으로 간주하지 않음 |
| 수령지 도착 후 대기 | 야드·수령 도크·지게차 | 트럭의 busy 시간으로만 귀속 금지 |
| 다수 공급 관계가 같은 트럭군을 기다림 | 공통 차량/운전자 자원 풀 | 도크 제약과 구별해야 함 |
| 중간 상태, 상충 화살표, 순환 | 다중 후보 또는 unknown | 임의 방향 확정 금지 |

이것은 직렬 Bottleneck Walk를 도로 네트워크로 직접 일반화한 검증 결과가 아니라 상태-원인 추적의 응용 제안이다. 원 논문의 관측 규칙 및 적용 제한: https://doi.org/10.1007/s12159-015-0127-2

### 3.2 APM, Arrow, Turning Point의 실무용 요약

기존 Q121은 Roser/Nakano/Tanaka(2002), Kuo/Lim/Meerkov(1996), Li/Chang/Ni(2009)의 원 방법을 이미 설명한다. 이번에는 현장 적용 시 데이터가 어떻게 달라지는지에 집중한다. 아래 간략식은 비교 계약을 위한 것으로 새로운 업계 표준이 아니다. 원전은 필요한 부분만 재인용한다.

| 방법 | 현장 계측/결정 시점 | 간략식·출력 | 실제 공장 간 공통 트럭군 적용 |
|---|---|---|---|
| APM | 상태 시작 시각과 현재까지의 연속 활동 | $R_i(t)=t-s_i$ (활동 중), 아니면 0; $\arg\max R_i$ | 차량·도크·공급 설비의 후보. 적격성·외부 대기 분리 |
| Average APM | 완료 활동 구간의 길이와 관측 경계 | $\bar L_i=\sum_{\ell=1}^{m_i}L_{i\ell}/m_i$ | 장기 순위; 진행 중 긴 활동이 검열될 수 있음 |
| Shifting APM | 활동 구간의 실제 전체 길이와 중첩(사후) | sole/shift 시간 비율 | 사후 원인 분석만. 미래를 온라인 점수에 넣지 않음 |
| Arrow | 인접 직렬 공정의 차단·기아 시간 | $D_i=TB_i-TS_{i+1}$; 양수면 하류, 음수면 상류 | 전용 흐름 소구간; 분기·합류·공유 운송망에서는 방향 힌트 |
| Turning Point | 직렬 구간의 차단·기아, 버퍼 | $z_i=TB_i-TS_i$, $v_i=TB_i+TS_i$; 위쪽 차단 우세, 아래쪽 기아 우세, 전환점에서 $v$ 국소 최소 등 | 전환점 불성립이 곧 무병목이라는 의미가 아님 |
| Bottleneck Walk | 지금 보이는 상태와 유한 버퍼 수준 | 위 1/3, 2/3 경험칙과 상태 방향, 반복 관찰 | 공통 차량군의 대기 관계를 보여주되 원 논문의 직렬 범위를 넘으면 unknown 허용 |

$i$는 자원, $s_i$는 현재 연속 활동의 시작 틱, $R_i,L_{i\ell}$ [틱], $m_i$는 완결 구간 수, $TB_i,TS_i$는 동일 시간창에서 차단/기아 상태의 시간 비율. Arrow와 Turning Point의 완전한 경계 조건·다중 전환점 조건은 기존 원문 참조. 상태 정의와 사후/온라인 정보가 다르면 정확도를 직접 비교할 수 없다.

출처: Roser, Nakano, Tanaka (2002), Winter Simulation Conference, *Shifting bottleneck detection*, https://doi.org/10.1109/WSC.2002.1166360 ; Kuo, Lim, Meerkov (1996), Mathematical Problems in Engineering 2, 233–276, https://doi.org/10.1155/S1024123X96000348 ; Li, Chang, Ni (2009), International Journal of Production Research 47, 5019–5036, https://doi.org/10.1080/00207540701881860 ; Chang, Biller, Xiao, Liu (2010), Journal of Manufacturing Science and Engineering 132(5), https://doi.org/10.1115/1.4002562 ; Roser, Lorentzen, Deuse (2015), Logistics Research 8:7, §3.4–4, https://doi.org/10.1007/s12159-015-0127-2 .

**현장-학술 간극.** Bosch 공동저자 논문의 현장 경험에서는 상세 이벤트 데이터가 부족해 APM을 바로 쓰기 어려운 경우가 있어 순회법이 제안되었다. 우리 DES에서는 상태 계측 가능성이 상대적으로 높지만 정확한 원인 코드와 공유 용량 제약의 모델 타당성이 별도의 문제이다. 상용 제품이 자동 병목 표시를 제공한다는 사실만으로 내부 알고리즘이 특정 논문 APM이라고 판단할 근거는 not found. Arrow/Turning Point가 실제 공장 간 공유 트럭군 운용에서 채택되었다는 공개 직접 사례도 not found. https://doi.org/10.1007/s12159-015-0127-2 ; https://www.siemens.com/en-us/products/tecnomatix/plant-simulation-software/

### 3.3 DES 벤더: 제품 기능과 필요한 추가 계측

| 제품·문서 | 확인된 기능 | 우리 판의 대응 | 미확인 |
|---|---|---|---|
| Siemens Tecnomatix Plant Simulation | 자동 병목 탐지, 처리량, 설비·자원·버퍼 이용률, 비용 분석, Gantt/Sankey, 실험 관리·최적화 기능. https://www.siemens.com/en-us/products/tecnomatix/plant-simulation-software/ | 상태 타임라인 + 후보 표 + 실험 팔 관리 | 자동 탐지 내부 알고리즘, 공통 도로 트럭 정확도 not found |
| AnyLogic TransporterFleet | seize/release, 개별 차량 통계, fleet mean utilization(), numberOfIdle(), numberOfBusy(), size(), priority 정렬된 getRequests(), 선택적 귀환. https://anylogic.help/library-reference-guides/material-handling-library/transporterfleet.html | 개별 차량과 풀의 상태, 대기 요청과 회송을 분리 | 일반 busy 값만으로 경제 병목을 확정하는 근거 not found |
| FlexSim 24.2 Task Executer Concepts | 범주형 state history, 입출력·content·staytime·travel distance 통계. https://docs.flexsim.com/en/24.2/Reference/3DObjects/TaskExecuters/TaskExecuterConcepts/TaskExecuterConcepts.html | 이동·적재·하역·대기와 원인 코드, 실제 업무 단위 분모 | 자동차 공장 간 APM/Turning Point 내장 및 비교 수치 not found |
| AnyLogic Parameter variation | 고정 반복수 및 신뢰구간 기반 반복수 설정. https://anylogic.help/anylogic/experiments/parameter-variation.html?cp=0_11_3 | 여러 팔 동일 짝 시드와 미리 잠근 반복수 | 동일 시드에 대한 외생 이벤트 재현을 자동 보장한다는 근거 not found |
| SAP TM 9.6 및 S/4HANA TM | 단계별 용량, 중량·부피의 총/사용/잔여 용량, 운송 구간·차종·운송사 할당 기간 등. https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/1cd501b649cf43d48f440733a2eed171.html?version=9.6.0 ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/bc9b60757c04448bb370e7b900d6da58.html?locale=en-US&version=LATEST | 물리적 대수와 요청별 적격성, 구간/시간대 용량을 분리 | 우리 배차 비용의 듀얼 해석·정확도 not found |

벤더들은 일반적으로 상태/처리량/용량을 보여주는 운영 기능을 제공하며, 인용 문서가 직접 보장하는 것은 기능이지 병목의 인과 판정 정확도가 아니다.

AnyLogic 문서의 fleet 이용률을 수식화하면, 통계 리셋 이후 개별 차량 이용률 $u_v$의 산술평균 $\frac{1}{N}\sum_v u_v$이다. 모든 차량의 관측 기간과 분모가 같을 때만 총 busy 차량-틱/총 관측 차량-틱과 동일하다. 차량 도중 추가·제거, 교대, 정비가 있다면 분모를 명시한다. https://anylogic.help/library-reference-guides/material-handling-library/transporterfleet.html

FlexSim의 staytime은 운반 물체의 하차 시각에서 적재 시각을 뺀 시간이다. 이는 도크 체류 시간(게이트 입장→출차) 또는 전체 보충 리드타임(요청 생성→생산 사용 가능)과 다르다. 미완료 물체는 staytime의 완료 표본과 분리해 우측 검열로 남긴다. FlexSim 정의: https://docs.flexsim.com/en/24.2/Reference/3DObjects/TaskExecuters/TaskExecuterConcepts/TaskExecuterConcepts.html ; 검열 처리는 본 보고서 제안.

### 3.4 차량군의 실무 상태: 대수가 아니라 가능한 투어

SAP TM의 stage별 중량/부피 등의 용량 정보와 운송 할당(구간·운송사·기간), Google OR-Tools의 도크 시간구간 동시 용량 제약은 공통 자원이 어떤 작업과 경쟁하는지 계측해야 한다는 관련 선례다. https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/bce095b80b15433a9454e527185ea26e.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/bc9b60757c04448bb370e7b900d6da58.html?locale=en-US&version=LATEST ; https://developers.google.com/optimization/routing/cvrptw_resources

우리 요청 $d$와 차량-운전자 쌍 $v$에 대해, 현재 시점에 실행 가능한 투어가 하나라도 있으면 $e_{dv}(t)=1$로 정의한다. 검사 항목은 화물 준비(요청 측), 차량 위치·가용 적재 차원·기존 예약·운전자 법규·도크 시간창(자원 측)이다. 공급 준비 미완료 요청을 차량군 결핍 분모에 넣지 않는다. 단순 독립 요청 모델에서는 요청별 적격 수 $n_d(t)=\sum_v e_{dv}(t)$를 계산한다. 그러나 각 요청에 같은 한 대가 동시에 적격일 수 있으므로, $n_d>0$인 요청들이 모두 배차 가능하다는 결론은 잘못이다. 다중 정차와 묶음은 투어 단위 충돌 검사로 다룬다.

준비된 요청 집합 $D(t)$의 요청-틱 기준 미배차 사유 비율을 제안한다.

$$
p_c(W)=\frac{\sum_{t\in W}\sum_{d\in D(t)} \mathbf1[r(d,t)=c]}{\sum_{t\in W}|D(t)|}.
$$

$r(d,t)$는 준비되어 있으나 아직 배차/처리가 필요한 요청의 주원인(차량/운전자/위치/도크/정책/unknown 등); 동시 충돌 시 multiple 또는 명시한 주원인 규칙을 사용하고 원인별 다중 플래그는 별도 저장한다. 실제 배차되면 waiting cohort에서 제외한다. 분모 0은 NA. 이유를 임의 우선순위로 하나만 지정할 경우 우선순위 민감도를 시험한다. 이 값은 점유시간과 달리 실제 준비 요청의 시간 비중에 가깝다. 현장 차량군 병목을 확정하는 표준 임계값: not found.

도크 점유 제약의 명시적 수식은 다음과 같다(OR-Tools Cumulative의 일반화).

$$
\sum_a w_a\,\mathbf1[s_a\le t<e_a]\le C_{\rm dock}(t).
$$

$a$는 상하역 활동, $w_a$는 필요한 도크 공간 단위(단일 슬롯이면 1), $[s_a,e_a)$는 점유 틱 범위, $C_{\rm dock}(t)$는 가용 슬롯 수. 서로 다른 위치의 도크 용량을 무조건 하나로 더하지 않는다. 공식 튜토리얼은 동일 필요 공간 1과 2개 공용 슬롯을 사용한다. https://developers.google.com/optimization/routing/cvrptw_resources

운송 부하의 실무 진단에는 적재 무게, 부피, 시간, 도크, 운전자와 함께 공급선별 자재 소진 예상 시각을 별도 표시한다. 실제 예측된 소진 시각을 $\widehat t_{stockout}$, 합법 투어의 예상 자재 사용 가능 시각을 $\widehat t_{usable}$라 두면, $slack_d=\widehat t_{stockout}-\widehat t_{usable}$ [틱]이다. 음수는 특정 가정에서 자재 도착이 예상 소진보다 늦다는 경보이며, AND BOM 및 기존 예약·재고가 달라지면 재계산한다. 보편 기준 slack=몇 분이라는 실무 표준은 not found. 이 식은 제안이다.

### 3.5 민감도·듀얼을 실무 최적화 도구에서 읽는 법

**벤더가 직접 경고한 점.** Gurobi Optimizer Reference Manual의 Pi 속성은 연속 최적화의 선형 제약 듀얼이며 RHS 민감도 구간 SARHSLow/SARHSUp은 최적 기저가 유지되는 범위이다. 최소화에서 $\le$ 제약의 Pi는 비양수. Gurobi Help Center, Gwyneth Butera, 2026-02-23 갱신 문서는 MIP에 일반적인 shadow price가 정의되지 않으며 정수변수를 고정한 연속 모형의 가격도 실제 정수 선택 변화에 대해 의미가 없을 수 있다고 설명한다. 시나리오 분석을 대안으로 언급한다. https://docs.gurobi.com/projects/optimizer/en/current/reference/attributes/constraintlinear.html ; https://support.gurobi.com/hc/en-us/articles/360034305272-How-do-I-retrieve-the-dual-Pi-values-for-a-MIP-problem

최소화 연속 계획 문제 $z(b)=\min c^Tx,\ Ax\le b$에서 특정 RHS $b_g$의 변화가 허용 범위 안이고 값 함수가 해당 지점에서 미분 가능할 때 $\pi_g=\partial z/\partial b_g\le0$이다. $-\pi_g$는 단위 용량 추가에 대한 비용 절감의 국소 근사. $c$는 비용 계수, $x$는 연속 계획변수, $b_g$는 차량-틱 또는 도크-틱 등 실제 제한 단위, $\pi_g$ 단위는 비용/RHS 단위. 서로 다른 분모의 가격을 숫자만 비교하지 않는다. 활성 제약이라도 듀얼 0일 수 있고, 완화 문제와 정수 DES의 목적함수가 다르면 효과가 다르다.

$$
G^{DES}_{g,\delta}(t,h)=E[J_{\pi_0}(t,h)-J_{\pi_{g,\delta}}(t,h)\mid\mathcal F_t].
$$

$\delta$는 합법적 실제 자원 변경(예: 도크 슬롯 1개 또는 차량·운전자 한 조), $h$는 관측 길이, $J$는 동일 계약 장부. 이 값이 직접 실험으로 얻는 경제 판정량이다. 용량 변경비가 이미 $J$에 포함되면 이중 차감하지 않는다. 정수 증차, 도크 교대, 외주·예약 변경, 회송 개선은 서로 다른 시나리오다. 현장 최적화에서 LP 가격을 공장 간 트럭의 보편적인 한계비용으로 검증한 공개 사례: not found. 위 제안의 벤더 근거: https://support.gurobi.com/hc/en-us/articles/360034305272-How-do-I-retrieve-the-dual-Pi-values-for-a-MIP-problem ; https://anylogic.help/anylogic/experiments/parameter-variation.html?cp=0_11_3

## 4. 현장에서 보고된 수치와 전이 범위 (c)

아래 값은 각 자료의 사례·설정·경험치이며 한 개의 공통 모집단에 대한 통계 범위가 아니다. 실제 전후 측정인지, 모델 결과인지, 교육 예시인지 구별한다.

| 사례·발행기관 | 확인된 수치와 조건 | 우리 판의 전이 가능성 / 한계 |
|---|---|---|
| Roser, Lorentzen, Deuse (2015), Logistics Research 8:7, Bosch 공동저자 현장 경험 | 버퍼 1/3 미만·2/3 초과 방향 경험칙, 일선 관리자는 하루 2–3회 관찰 제안. 저자 경험으로 전체 병목의 30–50%가 부차적 운송 관련 공정에 존재했다고 보고, 약 2/3 사례에서 관리자 예상과 다른 위치. https://doi.org/10.1007/s12159-015-0127-2 | 도크·물류 노드를 빼먹지 말라는 강한 실무 근거. 해당 비율의 원자료·표본수/대표성 not found; 우리 트럭 병목 확률·APM 정확도에 전용 금지 |
| Hwang, Han, Kim (2024), KSII Transactions on Internet and Information Systems 18(8), 2399–2416, 한국 자동차 Tier 1 인바운드 | 혼류 ICE/EV 부품, 하역 장소 한 대, 내부 대기 공간 두 대, 초과 시 외부 도로 대기. Siemens Plant Simulation+Spotfire, 240개 시나리오, 지게차 1–3대 변화 및 배차 물류 관리 효율 80–100% 변화. https://doi.org/10.3837/tiis.2024.08.019 ; https://koreascience.kr/article/JAKO202427443337359.do | 차량·지게차/도크 처리량을 함께 모델링하고 미배정 차량 등 KPI를 시험하는 직접 유사 사례. 지게차 수에 따른 처리시간 1/n은 모델 가정으로 실제 선형 개선의 입증 아님. 원시 자료·공장 이름·APM 검출 정확도 not found |
| AnyLogic, *Transportation Optimization with AnyLogic Software for International Truck Manufacturer*, 발행연도 not found | 기존 70대·일 최대 200회 운송, swap-body 모형에서 16 tractor, 13 demountable swap body, 80 trailer 구성, 한 교대 배송, tractor downtime 3%라고 공급사가 보고; 운송비 1/9 수준이라는 모델 결과. https://www.anylogic.com/resources/case-studies/transportation-optimization-with-anylogic-software-for-international-truck-manufacturer/ | 트랙터와 적재 단위/트레일러를 분리하면 병목 위치가 바뀔 수 있다. 동일 장비 증차만 비교하는 실험으로 간주 금지. 독립 실측 검증·원 모델 공개 여부 not found |
| AnyLogic, Amazon truck yard revision, 발행연도 not found | 140개 스케줄 시나리오, 약 95% 도크 이용률을 해당 모델에서 위험 임계로 보고, 교통 정체·동시 작업 영향 분석. https://www.anylogic.com/resources/case-studies/simulation-for-transportation-network-optimization-via-truck-yard-revision/ | 95%는 해당 야드의 경보 사례이지 공통 물류 임계값이 아니다. 자동차 부품·AND BOM에 그대로 전용 금지. 원 데이터·독립 검증 not found |
| AIAG MMOG/LE 공식 안내 | 적용 공급사의 재고 최대 60%, premium freight 최대 85%, obsolete materials 최대 80% 감소라는 협회 안내 수치. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline | 성과는 최대치 보고이고 병목 방법의 효과가 아님. 모집단·대조군·기간·인과 효과 not found |
| Eurostat EU 도로화물 2024년 | 빈 차량-km 비율 전체 21.6%, 국내 25.8%, 국제 12.6%; EU 17개국 전체 15–30% 범위라는 공식 통계. https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/11732.pdf?v=1340050819735328 ; 데이터 https://ec.europa.eu/eurostat/databrowser/view/ROAD_GO_TA_DC/default/table?category=road.road_go.road_go_tot&lang=en | 빈 이동 거리의 외부 개연성 확인. 자동차 전용 밀크런이나 빈 복귀 시간 비율과 다른 모집단·분모 |
| Google OR-Tools 공식 예제 | 4차량, 2개 동시 도크, 적재/하역 각각 5분, 예제 출력 총 경로 시간 90분. https://developers.google.com/optimization/routing/cvrptw_resources | 공유 차량군과 도크 제약의 작은 재현 시험. 산업 실측치/최적성의 독립 보증 아님 |

Eurostat의 거리 지표와 내부 브리프의 시간 지표를 구별한다.

$$
E_{\rm km}=\frac{\sum_{\text{empty legs}}\ell}{\sum_{\text{all travel legs}}\ell},\qquad
E_{\rm time}=\frac{\sum_v T^{empty}_v}{\sum_v T^{chosen\ denominator}_v}.
$$

$\ell$ [km], $T$ [차량-틱]. 빈 이동의 범위(빈 복귀만 또는 모든 빈 재배치), 시간 분모(전체 등록 차량시간 또는 운행시간)까지 명시할 때만 비교할 수 있다. 출처: Eurostat 도로화물 통계의 vehicle-km 단위 설명 https://ec.europa.eu/eurostat/web/transport/information-data/road-transport ; 내부 수식은 제안.

내부 브리프의 잠정 실험: Leipzig 29대, 15짝, 강제 빈 복귀 제거, 정시율 +3.06%p [2.07,4.11], 총비용 +3.27% [-2.31,8.82], 빈 복귀 트럭시간 24.56%→약 0%, idle 차량이 0대인 틱 비율 90.35%→90.16%, 도크 대기 약 1.7배. 원시 데이터 재검산을 수행하지 않았다(내부 문서 공개 URL not found). 이 기록의 실무적 해석은 트럭 시간을 회수한 개선이 다른 자원의 대기를 늘릴 수 있다는 가설이다. 90%의 무idle과 Amazon 95% 도크 위험 경보는 동일 지표가 아니다. 위 수치만으로 차량군에서 도크로 병목이 확실히 이동했다거나 경제적 손실이 확정되었다고 판단하지 않는다.

요청된 추가 수치: 자동차 공장 간 공유 운송에 대한 APM/Arrow/Turning Point/LP 듀얼의 정확도, 검출 지연, 비용단가·오차 범위, 적합한 관측 창, 보편 이용률 경보 및 실명 공장별 원시 시간분포는 **not found**. Bosch 관찰 빈도는 사람이 순회하는 업무 관행이지 30초 시뮬레이터의 최적 샘플 주기가 아니다.

## 5. 공개 데이터·벤치마크·도구 접근 조건 (d)

| 자료·URL | 접근 및 권리 | 재현/검증에 쓸 수 있는 것 | 쓸 수 없는 것 |
|---|---|---|---|
| Bosch Bottleneck Walk, 2015 https://link.springer.com/article/10.1007/s12159-015-0127-2 | CC BY 4.0, 출처 및 변경 표시 | 공개 순회표 예시와 상태-버퍼 방향 규칙, 보류 판정 | 실제 개별 차량/공장 상태 전체 원자료 not found |
| Odette/AIAG LK03 https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf | PDF 공개 열람, 배포·상용 복제 라이선스 not found; 자체 테스트를 작성 | 납품 정확도의 예시 및 분모, backlog와 과다 납품 검증 | 실제 자동차 공급사 납품 이력·차량군 라벨 not found |
| Eurostat road_go_ta_dc https://doi.org/10.2908/road_go_ta_dc ; 데이터 https://ec.europa.eu/eurostat/databrowser/view/ROAD_GO_TA_DC/default/table?category=road.road_go.road_go_tot&lang=en | 공개 통계, 출처 표시 조건의 일반 재사용 허용 및 예외 https://ec.europa.eu/eurostat/help/copyright-notice | 유럽 거리/운송량/운행 분모별 외부 점검, 연도·국내/국제 구분 | 기업별 DES 이벤트·정답 병목 아님 |
| Eurostat road_go_ta_dctg https://ec.europa.eu/eurostat/databrowser/view/road_go_ta_dctg%24defaultview/default/table?lang=en | 같은 정책, 품목 그룹 단위 | 상품군 및 운송 특성에 따른 민감도 입력의 개연성 | 특정 부품의 운송 일정·BOM·시간창은 not found |
| VDA5050 공식 저장소 https://github.com/VDA5050/VDA5050 ; https://github.com/VDA5050/VDA5050/blob/main/json_schemas/state.schema | 저장소 MIT 표기, 버전/라이선스 고지 유지 | 상태 메시지의 JSON 구조를 참조하거나 스키마 테스트 | 도로 트럭의 법정 운전시간·실제 운송 데이터는 제공하지 않음 |
| Google OR-Tools https://github.com/google/or-tools ; https://developers.google.com/optimization/routing/cvrptw_resources | Apache-2.0 소프트웨어; 문서 및 샘플의 별도 조건 확인 | 도크 동시 제약, 시간창, 차량 경로 비교를 독립 검산 | 실제 DES 이동 병목 라벨이나 경제적 장부의 정답 아님 |
| AnyLogic TransporterFleet https://anylogic.help/library-reference-guides/material-handling-library/transporterfleet.html | 문서가 데모 모델의 실행/다운로드 방법을 안내; 상용 모델 코드 재배포 권한 not found | fleet seizure/release, busy/idle/queue 구조 비교 | 공급사 실측 모델 및 해당 트럭 사례 원자료 not found |
| VDI/ISO/SEMI/상용 DES/TMS | 표준 초록/미리보기, 공급사 공식 문서 접근; 전문/실행은 제품별 권리 | 명세 및 계측 인터페이스 참고 | 유료 표준 전문을 읽었다거나 준수 인증을 획득했다고 주장하지 않음 |

LK03 부록 A의 공개 예시에서 품번 1의 정확도는 2/4=50%, 품번 2는 1/3≈33%, 전체는 3/7≈43%이다. 예제의 수치를 그대로 현장 목표치로 쓰지 말고 계산 검산에만 사용한다. 소량 미납 후 다음 기간 추납, 과납 후 잔량 소진, 무계획 무입고 기간의 제외 같은 경계 조건을 독립 fixture로 만들어 원리의 결과를 비교한다. 출처: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf (부록 A, Figure 6).

## 6. 우리 판에서 재현 가능한 현장형 검증 (e)

**이번 조사에서는 실제 시뮬레이션을 실행하지 않았다.** 아래는 실험 제안, 모든 신규 숫자는 공개 산업 표준값이 아닌 합성 시험 설계로 표기한다. 현재 판정 계약의 비용 허용폭·OTIF 비열등 마진은 제공된 상세 수치가 없어 not found. 기존 계약에서 가져와 잠근 뒤 수행한다.

### 6.1 기준판과 판정 범위 동결

VDI 3633 Blatt 1의 시뮬레이션 연구 범위, Blatt 13 초안의 데이터/모델/결과 V&V, Blatt 2 초안의 요구사항 계약을 참고한다. https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-2-simulation-of-systems-in-materials-handling-logistics-and-production-requirements-documentation

- B0: 현재 켜진 정책을 수정하지 않은 기준판. 코드·데이터·판·정책·장부·시드·외생 사건·스냅샷 해시를 동결.
- 계측 도입 전후 같은 시드에 대해 주문 완료 시각, 재고, 트럭 경로, 비용, OTIF 및 상태 해시 동일성 검사. 달라지면 계측 무해성 실패.
- 온라인 입력은 당시 관측 정보만, 사후 결과와 테스트 분기는 separate namespace. 로그의 state start/end, 동시 사건의 순서와 틱 경계를 고정.
- 작업 단위별 재고와 운송 수량 보존, 법규 및 도크 동시 점유의 불변식을 점검한다. 기준 무개입 스냅샷 복원 결과가 일치하지 않으면 이후 검증 중단.

### 6.2 벤더 공개 예제로 독립 제약 테스트

OR-Tools 공식 예제(17개 위치 포함 depot, 4차량, 2개 도크, 적재/하역 각각 5분, 시간창 행렬 공개)의 입력과 버전을 고정한다. https://developers.google.com/optimization/routing/cvrptw_resources . 30초 틱으로 변환하면 5분=10틱이며 시간 행렬도 동일 비율을 적용한다. 원 예제의 depot loading interval과 이동 가능 시각의 의미가 우리 엔진과 동일한지 검토하고 두 모델이 다른 정의를 쓰는 경우 강제로 일치시키지 않는다.

1. 공개 예제 원 코드/데이터(별도 파일은 현재 연구 저장소에 추가하지 않음)를 실행해 문서 출력이 재현되는지 확인. 라우팅 솔버 버전 및 탐색 설정을 고정하며 해가 다르면 시간창·목적값·제약 충족부터 비교.
2. 우리 엔진에 동일한 작은 문제를 이식해 자원 도크 점유를 기록한다. 2개 슬롯에서 3대가 동시에 상하역하지 않는지 확인한다.
3. 도크를 1/2/3개로 바꾸고 차량 수는 4대로 유지. 차량 3/4/5대 시험은 도크 2개 고정. 각 팔의 운영비는 별도 보고. 공개 예제와 달리 임의 목적을 추가한 경우 별도 시험 ID를 부여.
4. 무한 버퍼·충분한 차량 등의 가정 아래에서도 수치가 다르면 모델의 시간 구간·작업 완료 의미를 조사. 경로 최적화 결과가 같아도 병목 분류는 아래 분기 검증을 통과해야 한다.

### 6.3 자체 최소 반례 — 병목이 이동하는 시점을 드러내기

다음 합성판은 각 단계가 실제로 어떤 제약을 갖는지 손계산할 수 있도록 신규 설계했다. 실제 공장의 수치가 아니다.

구성: 공급 A/B에서 준비된 운송 요청이 각각 12틱마다 1개 생성. 각각 조립 A/B로 운송(한 요청 한 단위, 순회/합적 금지), 차량이 한 왕복을 완료하면 다음 요청에 투입 가능. 초기 대기 0, 공장 요구량·재고는 공급과 고정, 모든 요청은 합법적 운행 가능하게 별도 교대 일정 설정. 전체 시나리오 720틱(6시간), 360틱(3시간)에서 정책상 신규 요청의 운송 자원 조건을 전환. 예제는 도크 제약이 운송 완료에 포함되도록 아래처럼 명시한다.

| 구간/팔 | 독립 설정(가정) | 단순 용량 상한과 검증 기대 |
|---|---|---|
| F, 0–359틱 | 차량 2대, 도크 4슬롯, 무대기 왕복 24틱(주행·기타 18 + 수령 하역 6 포함) | 요청률 1/6개/틱; 차량 최대 2/24=1/12개/틱; 도크 최대 4/6=2/3개/틱. 차량군 제약 유력 |
| D, 360–719틱 | 차량 8대, 도크 1슬롯, 수령 하역 12틱(무대기 왕복 30틱) | 차량 최대 8/30=4/15개/틱; 도크 최대 1/12개/틱; 도크 제약 유력 |
| FD | 각 구간에서 현재 가능한 차량 +1, 도크 +1, 두 레버 동시, 무개입 | 차이를 실제 재시뮬레이션으로 측정 |
| E | 충분한 대수처럼 보이지만 A에 투입 가능한 차량은 일부로 제한; B만 호환되는 차량을 추가 | A 적격 차량 부족과 일반 fleet idle 분리 |
| N | 특정 구간 준비된 요청 없음 | 미배차 비율 NA, 무수요를 포화로 분류하지 않음 |
| R | 휴식 때문에 차량이 부족한 구간, 운전자 교대 추가 팔 | 차량과 운전자 레버 분리; 휴식 삭제 금지 |

F/D의 상한은 단순 서비스 용량 계산이고 실제 전환 라벨의 증거가 아니다. 대기시간이 차량 주기에 포함되면 실현 용량은 달라지며, 360틱에 쌓인 backlog·예약은 자연스럽게 이어받는다. 전환 직후 이전 조건의 차량/도크 사용을 갑자기 취소하지 않는다. 예약 처리 규칙 및 증가/감소 적용 방법(신규 도착 요청 기준)을 fixture에 기록한다. 참조 설계의 근거는 실제 한국 인바운드의 단일 하역 위치와 외부 대기, OR-Tools 공용 도크 용량 예제이다. https://doi.org/10.3837/tiis.2024.08.019 ; https://developers.google.com/optimization/routing/cvrptw_resources

동시에 앉아 있는 트럭을 모두 active로 표시해 APM이 도크 대기를 차량 제약으로 오인하는 반례를 넣는다. 반대로 비효율적인 빈 회송은 실제 차량 용량을 소모하므로 단순히 inactive로 제외하면 안 된다. 원시 상태를 그대로 보존하고 APM 파생 상태 매핑만 교체하여 비교한다. 원시 log와 후보 분석 결과는 별도 hash를 남긴다.

### 6.4 개발·홀드아웃 및 비교 팔

기존 일반 Q121이 Leipzig 개발과 Mikawa 홀드아웃을 제안했으므로 이번 관점에서도 이를 유지(사용자의 별도 승인 없이 선택한 제안임)하여 비교 가능성을 높인다. 실측 공장 자료를 뜻하지 않는다.

개발: EU-LEIPZIG, 현재 정책 및 회송/도크/차량/운전자/공급 레버, 합성 F/D/E/N/R과 작은 공개 벤치마크. 홀드아웃: Mikawa 전체 판의 별도 잠금 시드 및 신규 운영 시나리오, 현장형 후보를 고른 뒤 최초 공개. 추가 전이: Skoda, Asan, Spartanburg. 판 데이터 자체가 팀의 다른 실험에서 이미 활용되었다면 이번 관점의 튜닝으로부터 독립한 새로운 수요·교대/도크 일정 시나리오를 잠근다. 외부 진짜 홀드아웃 실공장 자료는 not found.

| 비교 팔 | 의미 |
|---|---|
| B0 | 기존 배차 그대로 (운영 성능 기준) |
| P0 | 최대 이용률 / 긴 대기열의 단순 기준 |
| P1 | 개별 차량 및 공장 온라인 APM |
| P2 | 직렬 Arrow, Turning Point (구조 부적합은 NA) |
| P3 | 가상 Bottleneck Walk: 상태·버퍼 방향, 사유별 후보 |
| P4 | 원인/적격 차량군/도크를 포함한 APM+Walk |
| P5 | 시간대·구간별 LP 완화의 dual 후보 |
| P6 | 각 후보의 합법적 레버를 독립 실행한 분기 효과 (평가 정답, 온라인 탐지 입력 금지) |

P0–P5는 동일한 결정 시점·정보·탐지 예산·후속 레버 후보 생성·비용 제약을 사용한다. 과거 관측 창 후보로 30분·2시간·6시간(60/240/720틱)을 개발판에서만 비교하고 잠근다. 이는 논문의 표준 창이 아니다. 공장 모티프에 맞는 수요/교대 및 리드타임에 따라 선택한다. 운영자가 하루 2–3회 보던 순회를 시뮬레이션에서 자동화할 경우 상태 변화 이벤트와 주기 샘플의 결과를 별도 비교한다. 사람이 실제 현장을 순회하는 관행 근거: https://doi.org/10.1007/s12159-015-0127-2

### 6.5 짝 실험과 경제 판정

사전 고정된 독립 짝 시드(예: 개발 1001–1030, 홀드아웃 2001–2030, 표본 수는 별도 파일럿으로 확정)를 쓴다. 같은 시드라도 정책에 따라 난수 소비가 바뀌면 외생 사건 ID에 의한 난수 스트림 또는 고정 사건표를 사용한다. 재실행 결과를 실제 의사결정 시점에 보여주지 않는다. 반복 실험 기능의 실무 근거: https://anylogic.help/anylogic/experiments/parameter-variation.html?cp=0_11_3 ; 기존 보고서의 짝 난수 근거 Glasserman & Yao (1992), Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 .

의사코드(실행한 코드 아님):

    freeze(engine, input, baseline_policy, accounting, detector_versions)
    for board in development_then_locked_holdout:
        for seed in preregistered_seeds:
            base = run(board, seed, baseline_policy, telemetry=True)
            assert conservation_and_legal_constraints(base)
            for t in fixed_decision_times(base):
                state = snapshot(base, t)
                observed = restrict_to_information_available_at(t, state)
                pred = predict_each_detector(observed)
                for action in feasible_preregistered_actions(state):
                    control = replay(state, baseline_policy, same_exogenous_stream)
                    treatment = replay(state, apply(action), same_exogenous_stream)
                    write_result_pair(pred, action, control, treatment)
            report_seed_aggregated_results()

각 짝에서 $D_s=J_{s,0}-J_{s,a}$, $\bar D=N^{-1}\sum_sD_s$, $CI_{95\%}=\bar D\pm t_{0.975,N-1}s_D/\sqrt N$ (독립 시드 차이에 대한 t 구간, $s_D$는 표본 표준편차). 같은 시드 내 여러 순간을 독립 관측으로 부풀리지 않는다. 여러 판, 팔과 창 중 유리한 결과만 선택하지 않도록 사전 지정 비교 및 홀드아웃을 사용한다.

분기 결과의 레버 $a$ 효과 $G_a$와 $G^*=\max_a G_a$를 동일 비용 예산과 제약을 만족하는 후보 집합에서 비교한다. regret $=G^*-G_{\hat a}$ [비용]이며 선택하지 않은 경우 0 효과로 평가. 동률·불확실성·개입 없음의 의미를 명시한다. 비용 외 물리 개선은 $\Delta Y$ [조립 생산 수량], $\Delta Stop$ [정지 틱], $\Delta DA$ 및 $\Delta OTIF$ [%p], 종료 미완료 [작지/수량]를 별도로 둔다. 자원 추가량이 서로 다르면 총 효과와 분모별 효과를 병기하고 동일한 가치라고 비교하지 않는다.

### 6.6 운영자가 볼 결과판과 반증 기준

| 화면 필드 | 의미와 확인 |
|---|---|
| 증상 | plant/part, 결품·차질 유형, 발생/종료, 누적 정지 틱 |
| 원인 후보 | 차량군/운전자/도크/상류 생산/정책, 상태·대기 요청 근거 |
| 운영 KPI | 차량 점유·빈차 거리·도크 점유·요청 대기·품번 납품 정확도·작지 정시율 각각 분모 포함 |
| 조치 | 실제 수정 가능한 레버, 소요 비용, 합법성, 영향을 받는 자원 |
| 결과 | 기준/변경 장부, 경과 지각, 미완료, 짝 차이/CI, unknown 포함 |
| 판정 | 후보 탐지 / 개입 효과 확인 / 채택 / 미확정 / 반증을 분리 |

산업 근거: Odette/AIAG LK03의 성과·사건·근본 원인·조치 확인 프로세스와 Siemens의 분석·실험 기능. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://www.siemens.com/en-us/products/tecnomatix/plant-simulation-software/

다음은 사전등록할 반증 조건이다.

- **APM 반증:** F에서 증차가 가장 효과적인데 개별 트럭 교대 때문에 차량군을 놓치거나, D에서 도크 개선이 더 유효한데 차량만 계속 지목하는 경우. 지속적으로 유의한 열등 결과면 단독 사용 기각.
- **Walk/Arrow/Turning Point 반증:** 직렬 소구간의 상태·버퍼 방향을 잘못 구현하거나, 공유 트럭망에서 화살표가 없다는 이유만으로 물류 제약이 없다고 판정하는 경우. 직렬 적용 실패는 구현 검토, 망 적용 실패는 범위 축소. 사전에 unknown 규칙을 잠그고 coverage도 평가.
- **용량 지표 반증:** N의 무수요 구간과 E의 부적격 차량에 대해 일반 busy 기준이 동일 결론을 낸다면 해당 지표는 원인 판정용이 아니다. R에서 휴식 제거를 개선으로 추천하면 법규 실패로 즉시 기각.
- **듀얼 반증:** LP 완화의 높은 가격이 실제 가능한 정수 조치에서 낮은 이득 또는 반대 부호로 반복 나타나면 단독 배차 점수 채택 보류. fixed MIP 가격으로 대체하는 것은 해결책으로 보지 않는다. 근거 https://support.gurobi.com/hc/en-us/articles/360034305272-How-do-I-retrieve-the-dual-Pi-values-for-a-MIP-problem
- **현장 도입 반증:** P4가 잠근 홀드아웃에서 기존 P0/P1 대비 regret을 실질적으로 낮추지 못하거나, 기존 배차 정책 B0 대비 비용·OTIF·미완료·법규 판정 계약을 위반한다면 채택 보류. 불확실한 CI는 성공도 실패도 아닌 미확정. 각 방법의 후보 적중률/coverage/전환 지연/계산시간을 별도 공개. 잠금 기준을 결과 보고 바꾸지 않는다.
- **장부 반증:** 원 장부만 개선하고 경과 지각·완료 수량·정시율이 악화되는 팔은 종료 효과부터 조사. 추가 자료가 없는 비용 마진은 임의 수치로 채우지 않는다.

## 7. 근거의 한계와 실제 적용에서 주의할 점

- 읽은 자료: 기존 Q121 원문, Bosch 공동저자 공개 전문, Odette/AIAG LK03 공식 PDF(본문 및 p.11, p.15, p.20 스크린샷 확인), ISO/VDI/SEMI 발행기관의 공개 정보, FlexSim 및 OR-Tools 공식 문서 본문, Gurobi Help Center, VDA 공식 공개 스키마, AIAG 및 Eurostat 공식 공개 자료.
- AnyLogic 사례와 일부 Siemens/SAP 공식 페이지는 웹 검색의 공식 페이지 본문 색인으로 읽었으나 직접 열기에서 403/캐시/형식 오류가 있었다. 한국 Tier 1 논문은 DOI/서지 및 KoreaScience의 본문 색인을 확인했으나 직접 열기는 timeout이었다. 해당 출처에 대한 원 모델/원자료 또는 전문 전체 확인으로 과장하지 않는다. Eurostat의 수치는 공식 보고서 색인과 데이터브라우저를 참고했으며 이번 조사에서 원 표를 내려받아 재계산하지 않았다. VDI/ISO/SEMI 유료 전문과 MMOG/LE 라이선스 평가문항 전문은 읽지 못했다.
- Bosch 경험치, AnyLogic 사례 수치, AIAG 안내의 최대 개선값은 독립 검증된 일반 효과가 아니다. 실제 현장 APM/Arrow/Turning Point의 도로 공유 차량군 비교, SAE/ASTM의 관련 직접 표준, OEM별 원 로그 및 고정 마진은 not found.
- 방법의 주요 실무 간극은 데이터 해상도가 아니라 원인·적격성·비용 정의의 정확성이다. 우리의 30초 모델에 더 세밀한 실제 이벤트가 없는 경우 실제 시스템에 대한 30초 해상도 타당성은 별도 검증 대상이며, 이번에 검증하지 않았다.
- 이 보고서에서 제안한 상태 사전, 합성 F/D/E/N/R, 비교 팔, 창, 시드·홀드아웃, 계산식의 조합은 내부 구현 사실이나 이미 합의한 운영 표준이 아니라 검증 가능한 선택안이다. 실제 코드·라이선스 모델·시뮬레이션 데이터는 실행 또는 변경하지 않았다. 비교 우선순위는 현재 정책 유지와 기존 Q121의 검증 설계와의 연속성을 기준으로 결정했다.

## 8. 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 권고(기존 일반 조사 대비 추가 변경) | 지원 출처 URL |
|---|---|
| 가상 Bottleneck Walk와 도크·지게차 등 보조 물류 관측점을 비교 기준에 추가, 버퍼 중간 구간은 보류 | Roser, Lorentzen, Deuse (2015), Logistics Research: https://doi.org/10.1007/s12159-015-0127-2 |
| 작지 OTIF와 품번·기간별 납품 정확도, backlog, 생산 차질 유형을 분리하고 사건·조치·효과를 연결 | Odette/AIAG LK03: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| 상태 및 이용률 분모 사전 고정, 원시 사건과 APM 파생 상태 분리, 차량군·운전자·도크의 가능 용량 표기 | https://www.iso.org/standard/54497.html ; https://docs.flexsim.com/en/24.2/Reference/3DObjects/TaskExecuters/TaskExecuterConcepts/TaskExecuterConcepts.html ; https://anylogic.help/library-reference-guides/material-handling-library/transporterfleet.html ; https://github.com/VDA5050/VDA5050 |
| EU 법규와 초기 잔여 운전·휴식 이력을 제약으로 유지, 휴식 완화를 개선으로 금지 | https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02006R0561-20241231 |
| 회송 개선 뒤 차량군·도크·지게차를 함께 교차 시험, 95% 같은 사례 경보를 보편 기준으로 쓰지 않음 | https://doi.org/10.3837/tiis.2024.08.019 ; https://www.anylogic.com/resources/case-studies/simulation-for-transportation-network-optimization-via-truck-yard-revision/ |
| 공개 OR-Tools 도크 제약 예제로 먼저 작은 모델 검산, Eurostat 빈 거리와 내부 빈 시간 분모 분리 | https://developers.google.com/optimization/routing/cvrptw_resources ; https://github.com/google/or-tools ; https://doi.org/10.2908/road_go_ta_dc |
| 듀얼은 연속 완화의 희소성으로 표시하고 MIP/실제 DES는 정수 시나리오 개입으로 판단 | https://docs.gurobi.com/projects/optimizer/en/current/reference/attributes/constraintlinear.html ; https://support.gurobi.com/hc/en-us/articles/360034305272-How-do-I-retrieve-the-dual-Pi-values-for-a-MIP-problem |
| V&V·요구사항 계약에 맞춰 기준판·홀드아웃·반증 기준을 먼저 동결하고 채택 판정 | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation ; https://anylogic.help/anylogic/experiments/parameter-variation.html?cp=0_11_3 |
