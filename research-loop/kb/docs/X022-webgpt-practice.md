---
id: X022-webgpt-practice
question_id: X022
domain: simulation-evaluation
source: webgpt-practice
title: 동일 틱 사건 순서의 편향
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #22 — 30초 틱에서 같은 시각의 하역과 생산 착수 순서가 배차 성능 차이로 잘못 계측되는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X022 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X022 현장 실무·표준·벤더 보고서 — 30초 동시 사건 처리 계약과 배차 정책의 검수

- 조사일: 2026-11-28 KST
- 대상: TAKT 자동차 인바운드 물류 시뮬레이터. 트럭 해제, 하역 완료, 재고 사용 가능 전환, 생산 소비, 배차가 같은 30초 틱에 존재할 때 발생할 수 있는 인공 기아·인공 차단 및 정책 효과의 순서 의존.
- 조사 방식: GitHub 플러그인으로 master의 기존 일반 조사 원문을 읽고, 일반 웹 검색으로 산업 표준의 공식 카탈로그, 구현 규격, 벤더 매뉴얼, 고객 발표, 공개 엔진의 릴리스 및 시험 문서를 조사했다. Deep Research 미사용.
- 선행 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X022/webgpt.md (조회한 blob SHA: 20fadb3da24edf7cd533b099726ece5f075aaf56). 선행 원문은 DES 형식론, ROSS/ROOT-Sim, MOOSE, DEVS, CRN 및 통계 설계를 이미 다뤘으므로 이 보고서는 현장에서 무엇을 명세하고 어떻게 검수하는지를 중심으로 보완한다. 지정 논문 3건은 구현과 연결할 때만 짧게 재확인한다.

## 0. 실무 결론

**발생할 수 있다. 동일 시드의 결과가 재현된다는 사실만으로는 공정한 정책 비교라는 결론을 내릴 수 없다.** 실제 상용 도구에는 동일 시각 사건의 FIFO/LIFO/난수 선택, 명시적 실행 순번, 조기/일반/지연 사건 단계 및 즉시 자원 재할당처럼 서로 다른 구현이 있다. AnyLogic의 엔진 문서와 ExtendSim FAQ는 그러한 선택을 명시한다. Simio에서 공개한 실무자 대상 WSC 자료는 심지어 자원 해제 직후 재할당과 조건의 주기적 재검사 차이 때문에 높은 우선순위의 제어 주체가 자원을 놓치는 사례를 설명한다. 이는 TAKT에서 해제와 배차를 서로 다른 스케줄링 메커니즘에 놓을 때 조사해야 할 구체적 결함 유형이다. 출처: https://anylogic.help/api/com/anylogic/engine/Engine.html ; https://extendsim.com/faq-modeling-techniques/875-faqtechniquestimeties ; Thomas J. Schriber, Daniel T. Brunner, Jeffrey S. Smith, 2017, Winter Simulation Conference, https://www.simio.com/case-studies/inside-discrete-event-simulation-software-how-it-works-and-why-it-matters .

더욱 중요한 현장 차이는 **하역 완료 = 생산에 사용 가능한 재고 = 트럭의 합법적 재배차 가능 시점**이라고 당연시하면 안 된다는 것이다. SAP S/4HANA에는 사용 가능한 재고와 검사 또는 보류 재고를 분리하는 업무 흐름이 있다. GS1 EPCIS는 실제 업무 사건 시각과 저장소 기록 시각을 구분한다. Siemens PLC의 과정 이미지(process image)는 한 주기 동안 일관된 입력을 보는 구현의 사례다. 이들 자료는 TAKT의 물류 현장 자체를 검증하지 않지만, 사건 시각·가시성·가용성·인계의 분리를 요구할 근거가 된다. 출처: https://help.sap.com/docs/PRODUCT_ID/91b21005dded4984bcccf4a69ae1300c/d663bd534f22b44ce10000000a174cb4.html ; https://ref.gs1.org/epcis/ObjectEvent ; https://docs.tia.siemens.cloud/r/simatic_s7_1500_et_200mp_manual_collection_enus_20/basic-information/automation-system/configuring/configuring-the-cpu/process-images-and-process-image-partitions/process-image-overview?contentId=Twk2mnJYXo45wAEK3xKlJA .

권고: (1) 현재 기준판과 장부를 변경하지 않고 봉인한다. (2) 현장 시간 계약, 자원 인계 조건, 정책의 관측 단계 및 결정 호출 주기를 명세한다. (3) 이벤트 디버거와 유사하게 결정 전후 상태를 기록하여 국소 순서만 교환한다. (4) 결정론적 동순위와 독립 난수 동순위, 단계 단위 원자 갱신을 별도 팔로 시험한다. (5) 외생 입력·법규·물리 horizon을 고정하여 짝 정책을 재실행한다. (6) 순서와 해상도에 따른 비용·정시율의 부호, 신규 차단 및 차단의 물리적 정당성을 평가한다. 이 권고는 현장 표준과 도구 구현을 우리 프로젝트에 적용한 제안이지 해당 표준이 TAKT에 특정 알고리즘을 강제한다는 뜻이 아니다.

**아직 모르는 것:** 현재 TAKT의 실제 comparator, 30초 사건 발생 빈도 및 순서별 실제 개선량, 업무별 실제 타이밍 분포, 자동차 OEM이 공통으로 채택하는 최적 틱/순서, 외부 검수에 쓰는 순서 민감도 허용치: not found. 본 조사는 엔진을 실행하지 않았고 특정 정책을 채택하거나 기각한 실제 결과를 제시하지 않는다.

## 1. 근거 수준과 대상의 고정

| 표기 | 의미 |
|---|---|
| [표준/지침] | 공식 문서 또는 공식 카탈로그의 확인 가능한 규정·범위. 전문을 열지 못한 유료 문서는 초록 범위로 제한 |
| [구현/관행] | 공급사 또는 오픈소스 유지보수자가 문서화한 기능, 제품 사례. 산업 전체에서의 채택률을 뜻하지 않음 |
| [현장 보고] | 실제 기업 또는 벤더가 발표한 적용 사례. 원시 데이터와 독립 검증이 없으면 효과의 인과성은 인정하지 않음 |
| [확립/도출] | 명시한 전제에서 수학적으로 성립하는 산식 또는 논리 |
| [제안] | 프로젝트의 새 검수 설계·합성 시험점·가상 사례. 표준 지정값이나 측정 결과가 아님 |
| [미정/논쟁] | 현장의 정보·우선권·시간 의미·모집단에 따라 해답이 달라지는 문제 |
| not found | 이번 조사에서 찾지 못함, 접근 제한 또는 해당 근거 없음. 문헌이 존재하지 않는다는 단정이 아님 |

프로젝트 조건의 출처는 사용자 과제 및 내부 00-PROJECT-BRIEF.md(2026-11-28, 5~25행; 공개 URL not found), 선행 원문이다. 내부 숫자는 검증 전이라는 표기를 유지한다.

| 고정 항목 | 값/조건 |
|---|---|
| 시간 | 30초/틱, Leipzig 24,780틱 = 743,400초 = 약 8.604일 (산술) |
| 판/외생 모집단 | EU-LEIPZIG, Regensburg, Mlada Boleslav, Mikawa, Asan, Spartanburg 등의 등록 판; 실제 배포 비중 not found |
| 생산 시작 | 수요·라인 가용·모든 BOM 구성품 충분 |
| 운송/법적 제약 | 기존 적재·운행·휴식·도크·트럭 상태 규칙; 내부 EU 모델의 법규 카운터를 물리 초로 변환하여 보존 |
| 기존 장부 | 정지, 작지 종료 시 지각, 트럭 자체비·재고·통행료 등 기존 항목 |
| 판정 계약 | 짝 시드, 상대 비용 한계, 정시율 마진, 새 법규 위반 및 신규 blocked 작지 없음; 실제 마진 not found |
| 변경 금지 | 외부 수요, 초기 상태, 운행시간·하역시간의 물리 모수, 법규, 비용 정의, 정책 정보 접근 규칙, 비교할 정책 코드 |
| 분리할 대안 | 더 미세한 시간에서의 비용 적분 방식, 실제 검사·보류 상태 추가, 배차 주기 변경, 업무 우선순위 변경, 미완료 지각 정산 변경은 각각 명시된 대안 팔 |

특히 SAP의 재고 유형을 참고하더라도 현재 합산 재고 모형에 품질 검사 시간을 몰래 넣지 않는다. 외부 법규의 정확성 검증은 별개 과제다. 비용과 OTIF가 서로 엇갈리는 다른 문제(종료 시 열린 작지 지각 비용 누락)도 X022의 주 비교에서는 현행 정의대로 둔다.

## 2. 표준·산업 지침이 실제로 요구하는 범위

### 2.1 모델 구축·실험·검증에 관한 지침

| 기관/문서(발행 연도) | 확인 범위와 현장 활용 | 근거 URL |
|---|---|---|
| VDI, VDI 3633 Blatt 1 (2014-12), Simulation of systems in materials handling, logistics and production – Fundamentals | 산업 물류·생산 시스템 시뮬레이션의 준비·수행·평가를 위한 기초 지침. 공식 초록 확인, 전문 미열람 | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals |
| VDI, VDI 3633 Blatt 3 (1997-12), Planning and evaluation of experiments | 실험의 준비가 평가 효율·신뢰도에 영향을 준다고 설명. 실험계획과 결과 평가를 연결할 직접적 물류 지침. 공식 초록 확인, 전문 미열람 | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-3-simulation-von-logistik-materialfluss-und-produktionssystemen-experimentplanung-und-auswertung-1 |
| VDI, VDI 3633 Blatt 13 (2023-02) | 데이터 확보·모델 및 실험 설계·결과 분석 전체에 대한 V&V 방법의 범위. 공식 카탈로그가 Draft로 표시하므로 확정판으로 인용하지 않음 | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation |
| NASA, NASA-STD-7009B (2024-03-05), Standard for Models and Simulations | 용도에 맞는 승인 기준을 사업에서 정의하는 공통 M&S 규범. 산업 물류에 직접 적용되는 의무표준은 아니나 검수의 구조를 참고할 수 있음. 공식 공개 페이지 | https://standards.nasa.gov/node/263 |
| NASA, NASA-HDBK-7009B (2026-02-03), implementation guide | 표준 요구의 적용 방법을 제공하는 동반 핸드북. 사건 시나리오·입력 근거·결과 신뢰도를 연결할 참고 틀. 공식 페이지 | https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 |
| IEEE, IEEE 1730-2022, DSEEP | 분산 시뮬레이션 개발·실행을 위한 상위 공학 절차. 공식 초록 확인. 단일 TAKT 엔진의 tie-break 알고리즘 표준은 아님 | https://standards.ieee.org/ieee/1730/10715/ |
| IEEE, IEEE 1730.2-2022 (2023-02-10 발행) | DSEEP에 정합하는 분산 시뮬레이션의 검증·타당성 확인·수용/인가(VV&A) 지침. 공식 초록만 확인 | https://standards.ieee.org/ieee/1730.2/7311/ |
| ISO, ISO/AWI 23247-8 | 제조 디지털 트윈 VVUQ 신규 작업 항목. 공식 페이지에서 2026-10-23 신규 과제 승인, 개발 중으로 확인. 발행 완료 표준이라고 쓰지 않음 | https://www.iso.org/standard/94858.html?browse=tc |
| ISO, ISO 23247-6:2026, Digital twin composition | 제조 디지털 트윈의 구성·상호운용에 관한 공개 초록. 모델 결합·책임 경계를 위한 참고, 동일 틱 순서에 관한 세부 조항은 not found | https://www.iso.org/standard/87426.html |

[제안] 검수 산출물을 VDI의 물류 실험계획 틀과 IEEE/NASA의 V&V 관점에 맞춰 분리한다. 요구 명세(업무 시점·관측 계약), 확인 시험(수량·자원·시간의 보존 및 인과), 타당성 확인(현장 데이터와 비교), 적용 범위/불확실성(판, 수요, 원인, 순서, 해상도), 결과 승인(기존 판정 계약)을 서로 다른 문서·증거 레코드로 남긴다. 특정 표준 준수를 주장하기 전에 전문의 적용 범위와 실제 조항을 검토해야 한다. 위 각 출처는 해당 지침의 존재와 범위를 뒷받침하며 이 검수 산출물의 구체 필드를 직접 강제하지 않는다.

VDI 3633의 해당 문서에서 자동차 인바운드 물류의 트럭 해제→하역→생산→배차 순서를 강제하는 조항, ISO/IEC/SEMI/VDA/ASTM/SAE에서 30초 틱의 동일 사건에 대한 보편적 priority·tie RNG·최소 실험 반복수·최대 허용 편향을 직접 정한 공개 표준: **not found**. 관련 표준군의 유료 전문 전수 확인은 하지 못했으며, 존재하지 않는다는 뜻이 아니다.

### 2.2 동일 시각과 자원 인계를 표현하는 실제 규격

| 자료 | 확인된 설계 관행 | TAKT에서 바꿀 사항(제안) |
|---|---|---|
| GS1 EPCIS 2.0 계열, 2022, ObjectEvent | eventTime은 사건 발생에 대한 기록 주체의 주장 시각, recordTime은 저장소 기록 시각이며 물리 사건 자체의 시각이 아님 | 물리 발생, 관측, 저장, 실행 틱을 분리. 레코드 입력순이 물리적 우선권이라는 가정 금지 |
| GS1 EPCIS/CBV Implementation Guideline 2.0, 2023 | 지속시간이 있는 업무 단계의 시각은 소비 응용의 목적에 맞게 정해야 하며 종료 시점이 보통 적합하다고 설명 | 하역 시작/완료, 사용 가능 전환, 배차 관측의 각 정의와 근거 문서 기록 |
| VDA 5050 v3.0.0, VDA, 2026-03-17 | 모바일 로봇과 중앙 제어 간 작업·상태 데이터 교환 인터페이스 | 차량 상태의 명시적 인계라는 참고만 사용. 도로 트럭 법규 또는 DES 우선순위 표준으로 확대 해석하지 않음 |
| Modelica Association Project FMI, FMI 3.0.2, 2024-11-27, §5.1.1 | Scheduled Execution에서 같은 시각에 여러 Clock이 활성화되면 priority로 분할 모델의 활성화 순서를 정한다. 각 FMU의 priority는 지역적이고 FMU 사이 관계는 importer가 해결 | 단일 모듈의 실행 우선순위와 시스템 전체 업무 인과 분리. 인계 계약을 중앙에서 명세 |
| Siemens, SIMATIC S7-1200 STEP 7 V21, 2025-11 | 일반 주기 실행의 출력 이미지 반영, 입력 이미지 읽기, 프로그램 실행 순서와 직접 I/O 예외를 설명 | 읽기 스냅숏과 write/commit을 분리하는 설계의 실제 제어 사례. 30초 주기의 정당화는 아님 |

각 출처: https://ref.gs1.org/epcis/ObjectEvent ; https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ ; https://www.vda.de/en/news/publications/publication/vda-5050 ; https://fmi-standard.org/docs/3.0.2/ ; https://docs.tia.siemens.cloud/r/en-us/v21/functional-description-of-s7-1200-cpus-s7-1200/memory-areas-s7-1200/system-memory-s7-1200/process-image-input/output-s7-1200/updating-the-process-images-s7-1200?contentId=NKOc88YFrV9vBu9CJOUqWA .

이 중 FMI는 동시 사건을 어떻게 스케줄링할지 구체적으로 다루는 산업 구현 규격이라는 점에서 특히 유용하다. 다만 FMI Scheduled Execution의 CPU 작업 우선순위와 차량·재고를 두고 경쟁하는 업무 우선순위는 별개다. FMI의 수 밀리초 주기 예시는 자동차 물류의 권고 시간 해상도가 아니다. PLC 또한 직접 I/O 등의 예외가 있으므로 모든 물리 사건을 무조건 스냅숏에 넣는 보편 규칙으로 읽어서는 안 된다.

## 3. 벤더는 동시 사건을 어떻게 다루는가

### 3.1 엔진 스케줄링과 모델 업무 규칙은 서로 다른 층이다

| 도구/출처 | 확인된 구현·운영 방식 | 실무 판단 |
|---|---|---|
| AnyLogic, Engine API (발행일 미표기) | EVENT_SELECTION_FIFO(등록 순서), LIFO(역순), RANDOM(난수). 난수 모드가 더 느리고 기본 엔진 RNG를 이용한다는 API 설명. API 페이지 내 FIFO 기본이라는 필드 설명과 setter의 8.6 이후 LIFO 기본 설명이 서로 달라 보임 | 기본값 추정 금지. 정확한 빌드와 설정값, 실제 실행 순서를 로그에 남겨 검수. RANDOM을 켜는 것만으로 외생 난수 분리가 보장되지 않음 |
| AnyLogic, Discrete Event modeling 도움말 | 같은 시각의 사건은 내부 순서로 직렬화되며 결과가 내부 구현에 의존하지 않도록 모델을 작성하라는 안내 | 순서 비의존의 우선 검수와 명시적 순서 가설이 적합 |
| ExtendSim, Modeling Techniques FAQ | simulation order가 낮은 블록부터 같은 시각 사건을 처리하도록 Custom Simulation Order 설정 가능 | 순번 오름/내림을 민감도 팔로 실험 가능. 블록 순번 자체를 현장 우선권으로 해석하지 않음 |
| Simio, Schriber 등(2017, WSC) | Future Event Heap에서 현재 시각 사건을 Current Event List로 옮겨 early/normal/late 유형에 따라 처리. 해제 후 자원 대기열의 순위 규칙에 따라 재할당 | 현재 시각 안에서도 완료/해제, 후보 선정, 재할당, 계측 사이 실행 규칙을 계약으로 분리 |
| Arena/AutoMod/ExtendSim/Simio/ProModel 등, Schriber 등(2017, WSC) | 조건 재검사 시점 및 자원 해제 때의 관련 대기(related waiting)와 폴링 대기(polled waiting)의 차이 | release callback과 주기적 dispatch callback이 서로 다른 경로로 실행되는지 반드시 점검 |
| FlexSim, Object API v24.2 | 복수 stop request의 ID/priority로 서로 다른 상태 요구가 충돌할 때 표시 상태의 우선권 처리 가능 | 고장·휴식·하역 등의 상태를 마지막 호출 하나로 덮어쓰지 말고 복수 차단 사유와 해제 조건을 유지. 이 API는 전역 이벤트 동순위 규칙이 아님 |

출처: https://anylogic.help/api/com/anylogic/engine/Engine.html ; https://anylogic.help/anylogic/statecharts/discrete-event-modeling-concept.html ; https://extendsim.com/faq-modeling-techniques/875-faqtechniquestimeties ; https://www.simio.com/case-studies/inside-discrete-event-simulation-software-how-it-works-and-why-it-matters ; https://docs.flexsim.com/en/24.2/Reference/CodingInFlexSim/FlexScriptAPIReference/Tree/Object.html .

AnyLogic 공식 도움말 본문 직접 열기는 403이었고 검색 색인에 표시된 공식 API/도움말 내용을 확인했다. 이 때문에 버전별 기본값은 확정하지 않는다. Siemens Plant Simulation의 세부 동일 시각 comparator, FlexSim의 전역 이벤트 동순위 RNG 분리 보장, Arena/AutoMod 최신 버전의 정확한 tie-break 순번은 이번 공개 조사에서 not found. 2017년 자료를 최신 버전의 확정 동작으로 간주하지 않는다.

### 3.2 직접적인 실무 반례: 우선순위가 높아도 자원 할당을 놓칠 수 있다

Thomas J. Schriber (University of Michigan), Daniel T. Brunner (Dan Brunner Associates), Jeffrey S. Smith (Auburn University), 2017 WSC, Inside Discrete-Event Simulation Software: How It Works and Why It Matters, §6.4~6.6. 공급사 Simio가 공개한 전문 HTML: https://www.simio.com/case-studies/inside-discrete-event-simulation-software-how-it-works-and-why-it-matters .

[문헌/실무] §6.5의 mixed-mode waiting 사례는 한 자원을 다수 주체가 기다리고, 별도의 제어 주체는 근무상태·대기 수·자원 가용의 복합 조건을 기다리는 상황이다. Arena/AutoMod에서 자원이 해제될 때 대기 주체가 선택되는 단계가 폴링 방식 제어 조건의 점검보다 앞서므로 제어 주체의 높은 우선순위가 무시될 수 있다고 설명한다. ExtendSim의 관련 상태 변경 메시지, Simio의 Released/Off-Shift add-on process 등 다른 접근도 소개한다. §6.4에서는 특정 시각을 포함한 복합 대기 조건이 별도 시간 사건으로 등록되지 않으면 정확한 시각보다 늦게 감지될 수 있음을 지적한다. §6.6은 인터랙티브 실행·사건 리스트·대기 리스트를 이용한 검증을 설명한다. 실제 비용 차이와 빈도는 이 자료에서 not found.

**TAKT 대응 가설:** 차량이 일을 끝낼 때 기존 예약/대기 작업이 해제 callback에서 즉시 새 작업을 얻는데, 후보 배차 정책은 그 후 고정 틱의 controller에서 실행된다면, 배차 점수를 개선해도 후보 집합 자체가 사라진다. 반대 순서이면 후보 정책에 숨은 우선권이 생길 수 있다. 그러므로 비교 계약에는 queue priority 뿐 아니라 **후보 요청 등록 단계, 해제 즉시 재할당 여부, 대기 재검사 시점**을 넣어야 한다. 이것은 실제 TAKT에서 발견한 버그라는 주장이 아니라 위 자료에 기반한 시험 가설이다.

## 4. 자동차 물류 현장 자료에서 무엇을 얻을 수 있는가

### 4.1 Mahindra & Mahindra: 차량 추적 로그 기반 하역·도크·대기 모델

Nehanth Geetha, Mahindra & Mahindra Auto Digital Centre, 2025, The AnyLogic Conference, 발표 제목 Optimization of Inbound Truck TAT at Mahindra & Mahindra Plants. 공개 발표 자료: https://www.anylogic.com/upload/pdf/alc-2025/Mahindra%20and%20Mahindra%20-%20Optimization%20of%20Inbound%20Truck%20Turnaround%20Time%20at%20Mahindra%20and%20Mahindra%20Plants.pdf .

[현장 보고] 발표는 VTS(차량 추적 시스템)에서 입·출 시각을 얻어 하역 시간을 구성하며, 도크가 차 있으면 안팎 주차 버퍼에서 대기하고, 트롤리 이동 및 제한 구역을 함께 모델링한다. 도크 점유 상태를 기준으로 대기를 계산하고 동시 트롤리 발생도 고려한다. 아래 수치는 해당 기업 발표의 모델 입력/보고값이지 업계 평균이 아니다.

| 발표에서 확인한 항목 | 수치/정의 | 해석 제한 |
|---|---|---|
| 구내 트럭 속도 가정 | 직선 5 km/h, 곡선 2 km/h | 해당 모델의 입력 가정 |
| 트롤리 속도 가정 | 직선 4 km/h, 곡선 2 km/h | 다른 공장으로 전용 금지 |
| 예시 트롤리 반복 간격 | 8, 35, 65, 72, 12분 | 표에 나타난 서로 다른 트롤리 종류의 예 |
| 결과 발표 | 자재 가용성 약 10% 개선, 대기시간 약 30% 감소, 도크 간 이용률 표준편차 약 20% 감소 | 발표자 보고; 상대/절대 효과의 정확한 분모, 실험 반복수, CI, 순서 민감도 not found |
| 시간 자료 | 실제 VTS의 IN/Dept IN/Dept OUT 및 모형 출력의 입출 시각·대기·TTAT | 입력 표 일부는 분 단위 표시, 모형 출력 표에는 초 단위 표시. 원본 계측 정밀도와 실제 clock synchronization 오차는 not found |

원문 발표의 Assumptions, Input Data, Model Logic, Results 항목에서 확인했다. 위 표의 숫자는 해당 PDF 텍스트 추출 내용과 도표 설명에 근거하며 PDF 그림 screenshot 요청은 Cache miss로 실패했다. 그래프의 추가 값을 추정하지 않았다.

[제안] 우리도 실제 차량 추적에서 최소한 gate in, dock in, unload completion, dock out, gate out을 분리하고, WMS/MES의 재고 사용 승인과 생산 배치 시작 시각을 별도로 연결할 필요가 있다. 위 발표처럼 도크 대기·TAT·자재 가용을 동시에 봐야 한다. 그러나 그 자료는 시각의 처리 순서만 바꾼 실험이나 30초 민감도 실험을 공개하지 않았다. 따라서 약 10/30/20%를 X022의 효과 크기로 사용할 수 없다.

### 4.2 다른 산업 적용 사례: 혼잡과 milk run 계획

| 사례(기관/연도/발표 경로) | 관측된 목적·보고값 | X022에 대한 증거 한계 |
|---|---|---|
| Jae Yong Lee, Amazon Transportation Services, 2023 AnyLogic Conference, 벤더 사례 | 트럭 야드의 도크 이용·주차·입구 대기. 벤더 요약은 도크 이용률이 약 95%에 접근하고 일정 실행 48시간 후 입구 대기가 크게 증가하는 모형 사례를 소개 | 실제 차량 순서 편향 검증이 아님; 모델 파일·짝 시드·CI not found |
| MASMEC/Siemens Digital Industries Software, 발행일 not found, 고객 사례 | milk run 정류장·빈도, 자원 활용 및 생산 일정 분석을 Plant Simulation에서 수행. 고객 보고는 프로젝트 수익성 65% 및 생산시간 17% 개선 | 시뮬레이션과 VR·업무 계획 개선을 포함한 통합 사례로, 동시 사건 의미의 독립 효과가 아님; 기준 분모·CI·tie 정책 not found |

출처: https://www.anylogic.com/resources/case-studies/simulation-for-transportation-network-optimization-via-truck-yard-revision/ (공식 검색 색인 확인, 직접 open 403); https://resources.sw.siemens.com/en-US/case-study-masmec/ (공식 고객 사례 본문 확인).

[현장-학술 간극] 현장 발표가 KPI/레이아웃/도크 운영/스케줄 개선을 설명한다고 해서 미세 사건 순서를 검증했다고 볼 수 없다. 반대로 합성 네트워크에서 순서 편향이 입증되었다고 특정 공장에서도 반드시 비용 절감 부호가 반전된다는 결론을 내릴 수 없다. 위 고객 사례 3건에서 현재 질문의 고정 행동·고정 외생 입력·동일 시각 순열 실험의 공개 원시 데이터는 **not found**. 특히 Leipzig/Regensburg, Škoda Mlada Boleslav, Mikawa, Asan, Spartanburg의 개별 도크/ERP 사건 원시 로그 및 30초 스케줄러 규칙도 not found.

## 5. 현장 사건 계약: 실제 시각·기록 시각·가용 시각·관측 시각

### 5.1 시각과 업무 상태의 분리

GS1 EPCIS의 eventTime/recordTime 구분과 SAP goods receipt의 재고 상태 구분을 바탕으로 다음을 제안한다. SAP의 S/4HANA (2025 FPS01/02, 2026 제품 문서)는 조건부 수령, 품질 검사 및 사용 가능한 재고에 대한 구분을 제공한다. 출처: https://ref.gs1.org/epcis/ObjectEvent ; https://help.sap.com/docs/PRODUCT_ID/91b21005dded4984bcccf4a69ae1300c/d663bd534f22b44ce10000000a174cb4.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/2bc3ee8d1c83404e8cf62418640004f2/2514c453f57eb44ce10000000a174cb4.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/c7894a248ca14f74aca67f97528e5ad7/d76c3834dbdd42cb9c906be4d7aea4e5.html?locale=en-US&state=PRODUCTION&version=2025.001 .

| 시각 | 의미 | 단위/근거 |
|---|---|---|
| t_phys | 물리 사건 발생/완료 | 초; 센서 또는 현장 업무 승인 |
| t_avail | 재고·트럭·도크가 모델의 규칙상 사용 가능해진 시각 | 초; SOP 또는 기존 엔진의 업무 의미 |
| t_visible | 배차/생산 결정에 입력으로 실제 제공된 시각 | 초; 의사결정 인터페이스 또는 로그 |
| t_record | 저장소/로그 수록 | 초; 감사용. 물리 선후의 대체가 아님 |
| k | 양자화된 엔진 틱 | 정수 틱; 규칙과 시간 원점 명시 |
| p | 같은 시각의 논리 단계 | 무차원; causal parents와 phase 명세 |

이상적 계측에서 실제 사건이 결정에 공개되려면 해당 정보의 발생 및 전달이 먼저 있어야 한다. 각 클록이 동기화되지 않으면 타임스탬프 수치가 역전될 수도 있으므로, 실제로 선후가 확정된 것과 단순 기록상 순서를 구분한다. GS1 센서 데이터에 대해 동기화 프로토콜 사용을 권고하는 설명: https://ref.gs1.org/epcis/SensorReport . 실제 TAKT 입력의 클록 오차와 타임스탬프 정밀도는 not found.

[도출] 이벤트 e의 보정된 물리 시간 추정값을 t_e [s], 오차 상한을 ε_e [s]로 가정하면 가능한 시간 구간은 I_e=[t_e−ε_e,t_e+ε_e]이다. 시간만으로 e가 f보다 엄격히 앞선다고 확정할 충분조건은

$$t_e+\epsilon_e < t_f-\epsilon_f.$$

겹치는 구간은 반드시 동시라는 뜻이 아니라 시간 계측만으로 엄격한 순서를 확정하지 못한다는 뜻이다. 업무 인과나 자원 인계 증거가 있으면 그것을 추가한다. ε_e는 실제 로그의 동기화/해상도 검증에서 구하며 보편 수치 not found. 이 부등식은 구간의 산술적 정의에서 도출한 검사다.

30초 틱에서 floor 사용을 가정한 예:

$$k_e=\lfloor (t_e-t_0)/\Delta\rfloor,\quad \Delta=30\ {\rm s/tick}.$$

t_0는 초 단위 시간 원점, Δ는 틱의 물리 길이. 같은 k는 같은 양자화 구간일 뿐 실제 동시를 뜻하지 않는다. ceil/round 또는 소요시간 누적이면 별도 규칙을 명세한다. 실제 엔진의 rounding 방식 not found.

### 5.2 네 가지 사건 사이의 필수 간선과 현장 증빙

| 사건 경계 | 강제해야 하는 선행 조건의 예 | 비교불가능 또는 계약 미정의 예 | 현장 증빙 후보 |
|---|---|---|---|
| 하역 완료 U → 재고 가용 G | 해당 물량의 하역 및 기존 사용 가능 승인 완료 | 독립 도크·품목의 완료; 품질/창고 상태 경계가 모델에 없는 경우 | 도크 이벤트, WMS 입고/사용 가능 전환 |
| G → 배치 예약/소비 B | 배치가 그 물량을 실제로 사용하려면 승인된 상태가 먼저 확정 | 물리적으로 G와 생산 검사 중 어느 것이 먼저인지 불명; 독립 BOM | MES 생산 시작·BOM 소비, WMS 상태 |
| 도크/트럭 해제 R → 배차 commit D | D가 그 트럭을 쓰려면 해제 및 기존 법적 운행 가능 조건 충족 | 동일 틱에 다른 트럭 해제; 배차 request 관측이 해제 전인지 후인지 미정 | 차량 작업 종료, 운행 카운터, TMS dispatch command |
| R → 도크/차량 재할당 | 해당 자원이 동시에 두 예약을 받지 않아야 함 | 대기 차량의 우선권이 실제 FIFO/예약/긴급 순위인지 미정 | 예약 원장, 대기열 등록·재할당 기록 |
| 생산 종료 → 다음 작지 시작 | 같은 라인의 점유 해제 및 모든 BOM 검증 | 다른 라인의 독립 시작, 공유 재고 경쟁 | MES 라인 상태·작지 원장 |

출처 및 제안 근거: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/2bc3ee8d1c83404e8cf62418640004f2/2514c453f57eb44ce10000000a174cb4.html ; https://www.simio.com/case-studies/inside-discrete-event-simulation-software-how-it-works-and-why-it-matters ; https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ . 표의 구체 업무 간선은 TAKT를 위한 가설이며 BMW 등 특정 OEM의 확인된 SOP가 아니다.

핵심: release가 먼저라고 무조건 dispatch request를 강제해서는 안 된다. 정해진 관측 시점에서 아직 해제 정보를 알 수 없다면 제외가 정상이다. 반대로 가용성이 이미 참인데 내부 callback 순서 때문에 가용 차량·재고가 숨겨진다면 결함 후보다. 이 구분에 근거한 현장 검수 없이는 두 현상을 데이터만으로 단정할 수 없다.

## 6. 구현 후보의 실무 계약

### 6.1 부분순서와 허용 순서

[도출] 동일 틱에 처리할 사건 집합 E_k, 필수 인과 간선 관계 ≺를 둔다. 허용 순서 집합은

$$\mathcal L_k=\{\sigma:\sigma\text{ is a permutation of }E_k,\ e\prec f\Rightarrow\sigma^{-1}(e)<\sigma^{-1}(f)\}.$$

간선은 실제 선행 거래, 엄격한 물리 시각, 업무·법적 선행조건으로만 정한다. 동시 생성된 후속 사건을 포함하고 선행 사건이 처리된 사건만 선택 가능하도록 한다. 비교불가능(e∥f)과 서로 교환 가능하다는 뜻은 다르다. 완전 상태 S에서 두 순서의 전이 F_e,F_f에 대해

$$F_f(F_e(S))=F_e(F_f(S))$$

이면 그 상태에서 교환 가능하다. 미래 사건, 장부, RNG 키 배정, 예약 및 관측도 S에 포함한다. 동일 물리 상태를 기대하는 독립 사건에 대한 검사에서 불일치가 생기면 숨은 공유 상태·재할당·계측 순서를 찾는다. 이 방식의 실무적 근거는 FMI에서 지역 priority와 연결된 모델의 계산 순서를 구분하는 규칙 및 ExtendSim의 사용자 지정 순서, Simio의 단계 구분이다. 출처: https://fmi-standard.org/docs/3.0.2/ ; https://extendsim.com/faq-modeling-techniques/875-faqtechniquestimeties ; https://www.simio.com/case-studies/inside-discrete-event-simulation-software-how-it-works-and-why-it-matters .

### 6.2 결정론적·난수 동순위의 비교

| 팔 | 구현 원리 | 목적/주의 |
|---|---|---|
| P0 | 기존 엔진 그대로 | 이전 기준판과 일치하는지 확인 |
| P1 | 업무 인과/명시 priority → 안정 ID | 재현 가능한 새 기준. ID 크기와 업무 우선권이 동일하다고 가정하지 않음 |
| P2 | P1과 동일 간선, 동급 준비 사건의 ID 역순 또는 등록순 변형 | 임의 구현 순서가 결과에 영향을 주는지 반증 |
| P3 | 동일 간선, 독립 tie RNG에 의한 순서 | 정해진 스트레스 분포 아래 민감도 평가. 실제 순서 분포의 추정이라고 하지 않음 |
| P4 | 단계 원자 갱신 및 명시적 관측 계약 | 업무적으로 동일한 가용성 경계에서 중간 상태 관측을 방지. 기존 의미와 달라질 경우 별도 의미론 대안 |
| P5 | 동일한 업무 의미 및 결정 호출 주기, 더 미세한 틱 | 양자화 민감도 확인 |

P0~P5는 제안한 검수 팔이다. AnyLogic의 FIFO/LIFO/RANDOM 및 ExtendSim 사용자 순번 기능이 구현 비교의 산업 선례다. 독립 RNG에 대한 보다 직접적인 오픈소스 선례는 ROSS 릴리스 8.0.0(2022-07-11)의 core/model RNG 분리이다. https://anylogic.help/api/com/anylogic/engine/Engine.html ; https://extendsim.com/faq-modeling-techniques/875-faqtechniquestimeties ; https://ross-org.github.io/announcement/release-8.0.0.html .

각 이벤트의 난수 동순위는, 예를 들어

$$u_e=G(K_{\rm tie},id_e), \qquad K_{\rm tie}\ \text{separate from}\ K_{\rm exo}, K_{\rm policy}.$$

G는 안정 ID에 대응하는 의사난수 생성기, u_e는 무차원 순위, K는 각 도메인의 실험 키이다. 난수 값의 소비 순서가 바뀌어도 물리 운행·수요·고장 난수 표가 바뀌지 않아야 한다. 같은 의미의 사건끼리만 양 정책의 tie key를 매칭하며 정책이 생성하는 고유 사건은 고유 키를 부여한다. 모든 사건에 같은 난수 키를 주는 방식은 제외한다. 전체 위상 정렬의 균일 표본이 필요하다면 정확한 표본 방법을 명세해야 한다. 준비 집합에서 무작위로 하나씩 선택하는 방법은 일반 DAG에서 모든 선형 확장에 동일 확률을 보장하지 않는다. 그러므로 P3 분포를 '준비 사건의 동급 무작위 선택'으로 적고, 완전 균일 분포인 척하지 않는다. 실무 근거: https://ross-org.github.io/announcement/release-8.0.0.html ; https://arxiv.org/abs/2105.00069 .

**CRN과 tie RNG의 역할이 다르다.** 공통 난수(CRN)는 정책 간 동일 외생 변동을 대응시키기 위한 실험 기법이다. 순서 난수는 모델이 정의하지 않은 동급 사건 순서를 바꿔 민감도를 검사하는 기법이다. 동일 seed라는 이름뿐 아니라 (시나리오, 외생 원인, 객체, 발생 차수 또는 물리 시각) 키별로 잠재 입력을 대응시켜야 한다. 정책이 달라져 실제 이용된 사건이 달라져도 미리 부여한 잠재 외생 값은 변하지 않게 한다. AnyLogic 기본 엔진 RNG를 이용한 RANDOM 모드만으로 이 분리가 구현되는 것은 아니므로 독립 스트림 또는 사전 생성 입력을 검증해야 한다. https://anylogic.help/api/com/anylogic/engine/Engine.html ; https://ross-org.github.io/announcement/release-8.0.0.html .

### 6.3 단계 갱신 및 결정 스냅숏

[제안] 업무적으로 같은 경계에서 가용성이 확정되는 사건들을 묶어 다음 논리 단계를 검토한다. PLC 과정 이미지와 FMI scheduled partition, Simio의 현재 사건 목록의 선례를 차용한 것이며 엔진 전체를 PLC로 바꾸는 제안은 아니다. 출처: https://docs.tia.siemens.cloud/r/en-us/v21/functional-description-of-s7-1200-cpus-s7-1200/memory-areas-s7-1200/system-memory-s7-1200/process-image-input/output-s7-1200/updating-the-process-images-s7-1200?contentId=NKOc88YFrV9vBu9CJOUqWA ; https://fmi-standard.org/docs/3.0.2/ ; https://www.simio.com/case-studies/inside-discrete-event-simulation-software-how-it-works-and-why-it-matters .

| 단계 | 실행 내용 | 실패 방지 |
|---|---|---|
| 0 | 계약상 이미 유효한 외생 입력·종료 사건 수집 | 미래 사건을 조기에 당기지 않음 |
| 1 | 유효한 하역·재고 승인·도크 및 트럭 해제의 원자 거래 commit | 중복 수령·미승인 재고 사용·불법 해제 금지 |
| 2 | 동일 계약의 read-only snapshot 발행; 기존 결정 호출 시각이면 후보 생성 | 정책별 callback 순서에 따라 일부 완료 상태만 읽는 문제 방지 |
| 3 | 물류·생산 의도 집합을 기존 업무 priority/예약 규칙 아래 검증 및 충돌 해결 | 공유 재고/차량/도크 이중 사용 금지 |
| 4 | 승인된 작업 commit, 같은 시각에 생성되는 자식 사건을 별도 microstep으로 처리 | 인과 위반·영지연 순환 방지 |
| 5 | 기존 비용 관측 시점과 장부 정의에 따라 1회 계측 | 정지비·지각비의 중복 부과 방지 |

단계 1의 상태에서 관측하도록 결정하는 것 자체가 현행 정책이 전혀 다른 관측 경계를 썼다면 모델 의미의 변경이다. 이 경우 P4를 단순 구현 최적화라고 부르지 않고 P0과 별도로 평가한다. 실제 시스템의 dispatch cutoff가 해제 전이라면 해당 cutoff를 보존한다. 모든 정책의 관측 규칙과 호출 빈도를 동일하게 유지하지만 이전 행동으로 달라진 각 정책의 실제 상태는 같도록 강요하지 않는다.

[도출] 재고 i의 초기 사용 가능 수량 I_i^− [개], 해당 경계에서 승인된 수령량 R_i [개], 배치 j의 1회 BOM 수량 b_ij [개/배치], 승인된 배치 수 x_j [배치]에 대해

$$I_i^+=I_i^-+R_i-\sum_j b_{ij}x_j\ge0.$$

x_j는 음이 아닌 정수이며 수요·라인 제약 및 예약 계약을 함께 충족해야 한다. 차량 v에 대해 배차 후보 a의 승인 지시자 y_va∈{0,1}, 법적·물리적으로 가용한 차량 지시자 A_v∈{0,1}라 하면

$$\sum_a y_{va}\le A_v.$$

도크 d의 지속 점유 수와 승인된 신규 점유의 합은 C_d [도크 슬롯] 이하이어야 한다. 이 식은 물량 및 자원 보존 조건이지 신규 최적화 정책을 선정하는 목적함수가 아니다. 해결기의 우선권·비용·정책 정보 접근을 변경하면 별도의 대안 팔이다.

## 7. 공개 DES 구현, 동시 사건 벤치마크와 성능

### 7.1 지정 seed 3건: 현장 채택과 연결되는 짧은 교차 확인

| 자료 | 실무상 확인 결과 | 근거와 접근 수준 |
|---|---|---|
| Neil McGlohon, Christopher D. Carothers, 2021 WSC, Toward Unbiased Deterministic Total Orderings of Parallel Simulations with Simultaneous Events | 모델과 순서 RNG를 분리하면 모델 seed를 바꾸지 않고 순서별 결과 탐색 가능. 후술 ROSS 릴리스에서 제품화된 동작을 확인 | IEEE 페이지는 제목 중심, 저자 arXiv 초록 확인: https://ieeexplore.ieee.org/abstract/document/9715459 ; https://arxiv.org/abs/2105.00069 ; 선행 원문에서 공개 학회 원문 확인 https://informs-sim.org/wsc21papers/005.pdf |
| Andrea Piccione, Alessandro Pellegrini, 2023 IEEE/ACM DS-RT, Practical Tie Breaking for Parallel/Distributed Simulations | 모델 지원이 없을 때 payload 비트 비교로 결정론 및 순차/병렬의 순서 일치를 확보하는 접근. 성능 감소의 원인으로 사건 큐 관리를 보고. 무작위 순서 표본이나 물리 우선권을 보증하지 않음 | IEEE direct Cache miss, 저자 초록·서지 확인: https://ieeexplore.ieee.org/abstract/document/10305602 ; https://www.alessandropellegrini.it/publications/Pic23c.html ; 공개 전문 https://www.alessandropellegrini.it/publications/Pic23c.pdf (선행 원문) |
| John M. Carboni, 2019, Air Force Institute of Technology 석사논문, The Effect of Modeling Simultaneous Events on Simulation Results | AFSIM이라는 실제 국방용 DES 패키지와 Classic DEVS/PythonPDEVS를 조사한 산업 인접 사례. 명시적 사건 선택이 결과에 중요할 수 있다고 보고 | 기관 초록 확인: https://scholar.afit.edu/etd/2249/ ; 전문/수치·원본 모델 not found |

선행 원문의 수치와 이론을 다시 길게 복제하지 않는다. 위 3건에서 얻을 현장 요점은 동일 사건 재현, 비교불가능 순서 탐색, 엔진/모델 수준 우선순위 및 성능비를 별도 검증하는 것이다. 이 조사에서는 seed 전문을 새로 모두 읽었다고 주장하지 않는다.

### 7.2 새로 발견한 ROSS 유지보수 사례: 최신보다 버전 고정·검증이 중요하다

Elkin Cruz, ROSS Release 8.1.0, 2025-07-23, 공식 릴리스 안내: https://ross-org.github.io/announcement/release-8.1.0.html . 해당 안내는 tie-breaker random generator 버그 수정(165d42d)과 GVT를 부동소수점 단일값이 아닌 tie signature로 계산하도록 한 수정(4f6144b)을 명시하고, 해당 기제가 활성화된 병렬 낙관 실행의 결정론을 주장한다. 따라서 v8.0.0의 기능을 보았다는 이유만으로 모든 과거 버전이 동일하게 재현된다고 가정하지 않는다. GitHub 릴리스 직접 열기는 Cache miss였으며 수정사항은 유지보수자 릴리스 노트에 한정한 확인이다. 공개 저장소: https://github.com/ROSS-org/ROSS .

Caitlin Ross, ROSS Simulation Engine Metrics Descriptions, 2018-02-08: https://ross-org.github.io/instrumentation/sim-engine-metrics.html . 이벤트 처리 수·rollback 수·queue size·event_ties 등을 실제 엔진 계측 지표로 제공하는 문서다. TAKT는 순차 엔진이라도 같은 개념으로 이벤트 및 tie 수를 별도로 로그에 기록할 수 있다. ROSS의 event_ties가 PE에서 검출된 tie라는 정의를 그대로 물류의 '재고·도크 충돌률'과 같다고 해석하지 않는다.

Elkin Cruz, 2025-07-22, Checking Reverse Handler, 공식 디버깅 안내: https://ross-org.github.io/feature/checking-reverse-handler.html . 순차 rollback 검사 모드는 사건 처리 → 되돌림 → 재처리를 하고 상태와 난수 생성기를 비교한다. 공개 설명의 성능비는 적어도 100% 실행시간 증가, PHOLD에서는 원래의 약 2.8배다. 이는 복원 검사 모드의 오버헤드이지 동순위 알고리즘만의 비용이나 TAKT의 성능 예측이 아니다. 해당 문서는 검색 색인 확인, direct open Cache miss. 우리에게 필요한 실무 교훈은 체크포인트 복원·난수 복원의 정확성을 먼저 확인하고 이러한 고비용 검사를 일반 운영 실행과 구분하는 것이다.

[제안/도출] 체크포인트 복원 R과 실행 F에 대해, 저장 상태 S에서

$$H(R(F_e(S)))=H(S),\quad H(F_e(R(F_e(S))))=H(F_e(S))$$

를 확인한다. H는 물리 상태, 미래 사건, 예약, 장부, 결정에 필요한 RNG 상태의 정규화 해시. 실제 R은 snapshot restore 또는 올바른 역전이이다. 의미 있는 상태만 비교하고, 의도적으로 변경하지 않는 감사 로그의 실행시각/실험 ID 같은 비결정론 메타데이터는 비교 대상에서 분리한다. 해시 충돌 가능성을 고려해 실패 witness에는 원 데이터 차이도 남긴다. 이는 ROSS 검사 원리를 TAKT 복원에 적용한 설계다.

### 7.3 추가 공개 엔진과 재현 가능한 성능 벤치마크

| 구현/자료 | 공개 위치와 검증 가능 범위 | 실제 이용 방법 |
|---|---|---|
| ROSS core/PHOLD | https://github.com/ROSS-org/ROSS ; https://github.com/ROSS-org/ROSS/tree/v8.0.0/models/phold ; https://ross-org.github.io/ROSS-docs/docs/html/structtw__event__sig.html | 공개 코드·event signature 문서. PHOLD를 low-tie 성능 대조군, 별도 고밀도 동시 사건 합성 모형을 스트레스군으로 설정 |
| ROSS v8.1.0 검사 기능 | https://ross-org.github.io/announcement/release-8.1.0.html ; https://ross-org.github.io/feature/checking-reverse-handler.html | 정확한 버전과 활성화 옵션 고정. rollback 상태/RNG 확인과 운영 성능은 분리 |
| SimulationEverywhere/devstone | https://github.com/SimulationEverywhere/devstone | 공개 README가 Cadmium/CDBoost/aDEVS와 LI·HI·HO·HOmod 구조의 비교 runner 및 명령 예를 설명. BSD 2-clause 표기(각 엔진의 자체 라이선스 별도) |
| Cadmium | https://github.com/SimulationEverywhere/cadmium | C++ PDEVS 구현; typed ports, compile-time validation, 기본 단일 스레드 모형. 저장소 example, test 확인 |
| Cadmium 2 | https://github.com/SimulationEverywhere/cadmium_v2 | C++17 object-oriented PDEVS; include/cadmium, example, test 디렉터리 확인. v1과 다른 구현이며 README에 개발 중이라는 안내 |
| adevs | https://github.com/smiz/adevs | DEVS C++ 라이브러리. examples, include/adevs, test 및 README의 make와 meson 테스트 절차 확인 |
| PythonPDEVS 및 xDEVS | https://msdl.uantwerpen.be/documentation/PythonPDEVS/ ; https://github.com/iscar-ucm/xdevs.py | 기존 원문이 확인한 교차 검증 후보 |
| Event-Ties 및 Event-Ties-Stress 원본 | https://arxiv.org/abs/2105.00069 ; https://informs-sim.org/wsc21papers/005.pdf | 연구자가 발표한 시험 모형. ROSS 공식 공개 전용 실행 코드 위치는 not found. 논문 기반 합성 재구성으로 시험할 수 있으나 원본 재현과 구분 |

DEVStone README의 실행 예(실행하지 않음):

    devstone --simulator=cadmium --version=HEAD \
             --kind=LI --width=100 --depth=5 \
             --ext-cycles=100 --int-cycles=100 \
             --event-list=events_list.in --output=devstone.out

숫자 100,5,100,100은 upstream README 예시값이지 동시 사건 시험의 최적 부하가 아니다. 실제 사용 때 HEAD를 고정 SHA로 바꾸고 동일 event-list 및 툴체인을 기록한다. 위 URL: https://github.com/SimulationEverywhere/devstone .

[문헌 성능 사례, 새로운 비교 자료] Román Cárdenas, Kevin Henares, Patricia Arroba, José L. Risco-Martín, Gabriel A. Wainer, 2022, The DEVStone Metric: Performance Analysis of DEVS Simulation Engines, ACM Transactions on Modeling and Computer Simulation 32(3), Article 21, DOI 10.1145/3543849, https://doi.org/10.1145/3543849 ; 저자 기관 공개 PDF https://cell-devs-02.sce.carleton.ca/publications/2022/CHARW22/The%20DEVStone%20Metric_compressed.pdf . Table 3은 12개 선정 모델의 합산 실행시간에 기반한 비교를 제공한다. 아래는 30개 표본의 t 기반 95% CI를 포함한 보고값(평균 ± 반폭)이다. 실행 환경은 Ubuntu 18.04, Intel Core i7-9700, RAM 64 GB, 순차 단일 프로세서. PDF 본문 텍스트와 Table 3을 확인했고 screenshot은 Cache miss였다.

| 엔진(연구의 버전) | seconds/DEVStone | DEVStones/min |
|---|---:|---:|
| adevs | 2.831 ± 0.002 | 21.194 ± 0.014 |
| Cadmium | 76.359 ± 0.081 | 0.786 ± 0.001 |
| PyPDEVS | 126.534 ± 0.147 | 0.474 ± 0.001 |
| PyPDEVS (min) | 30.330 ± 0.031 | 1.978 ± 0.002 |
| xDEVS (C++) | 7.763 ± 0.002 | 7.729 ± 0.002 |
| xDEVS (Java) | 6.074 ± 0.020 | 9.879 ± 0.032 |
| xDEVS (Python) | 72.720 ± 0.127 | 0.825 ± 0.001 |
| xDEVS (Python, chained) | 46.838 ± 0.106 | 1.281 ± 0.003 |

DEVStone 처리율을 단순화하면 T가 해당 12개 모델 집합 실행에 필요한 wall seconds일 때

$$V_{\rm DS}=60/T\quad[\text{DEVStone suites/min}].$$

논문에서 사용한 평균·반폭 산출 및 모델 집합은 원문을 따른다. 이 비교는 엔진의 전체 실행 성능이고 동순위 무작위화만의 비용이 아니다. 현재 TAKT나 현재 Cadmium 2의 성능으로 일반화할 수 없다. 현장 검수에는 **정확성 시험과 성능 시험의 분리**, 엔진/언어/데이터구조/빌드/실행환경 명시가 특히 중요하다.

### 7.4 실제 숫자를 기록할 성능 계약

벤더 AnyLogic의 RANDOM이 결정론적 선택보다 느리다는 설명은 정성적이며 정확한 비율은 not found. ROSS의 약 2.8배는 상태·난수 복원 디버깅 모드의 PHOLD 측정, DEVStone 표는 전체 엔진의 처리율이다. 30초 자동차 물류에서 tie 알고리즘만의 overhead는 not found.

[제안] 동일 물리 horizon과 저장 옵션에서 기준 실행시간 W_0 [wall s], 실험 팔 W [wall s], commit된 사건 수 N_c [사건]를 기록하고

$$\text{overhead}=100(W-W_0)/W_0\ [\%],\qquad \text{throughput}=N_c/W\ [\text{events/s}].$$

N_c에 rollback·실패 재시도 등 미커밋 사건을 섞지 않고 별도 수를 기록한다. memory peak [bytes], queue 최고 길이 [사건], 비교기 호출 [회], 충돌 해소 횟수 [회], log bytes, snapshot bytes, restore wall s, 정렬·예약·정책 계산 wall s를 별도로 수집한다. 성능 실행에서는 동일 로깅 설정·하드웨어·빌드를 고정하며 디버깅 팔과 운영 팔을 구분한다. 근거: https://ross-org.github.io/instrumentation/sim-engine-metrics.html ; https://ross-org.github.io/feature/checking-reverse-handler.html ; https://doi.org/10.1145/3543849 .

## 8. TAKT에 적용할 현장 검수 시나리오

### 8.1 먼저 계측만 추가: 실제로 어떤 문제가 존재하는지 찾는다

필수 로그(제안):

| 필드 | 감사 목적 |
|---|---|
| run_id, scenario_id, external_seed, tie_seed, policy_id, resolution_seconds, semantics_version, comparator_version | 결과의 동일성 및 비교 범위 |
| event_id, causal_parent_ids, tick, microstep, t_phys, t_avail, t_visible, t_record, time_uncertainty | 발생·가용·관측·기록 시각 및 인과의 증거 |
| entity_ids, read_keys, write_keys, resource_claims, before_hash, after_hash | 공유 자원·순서 민감성, 중복 예약 탐지 |
| snapshot_id, decision_id, candidate_set_hash, selected_action, commit_result, reject_reason | 정책 정보의 동일 계약 및 실제 행동 |
| ledger_delta_by_component, legal_counters, blocked_work_ids, retry_cause, retry_time | 최초 불일치가 비용 및 제약에 전파되는 과정 |

GS1의 시간·업무 의미, Simio의 사건 리스트 기반 디버깅, ROSS instrumentation을 적용한 제안이다. 출처: https://ref.gs1.org/epcis/ObjectEvent ; https://www.simio.com/case-studies/inside-discrete-event-simulation-software-how-it-works-and-why-it-matters ; https://ross-org.github.io/instrumentation/sim-engine-metrics.html .

계측 전후 기준판의 최종 상태·기존 장부·난수 대응·정시율 동일성을 확인한다. 비용/정시율 차이가 있으면 먼저 계측의 부수 효과를 조사한다. 현재 로그 제공 여부 및 발생 건수 not found.

### 8.2 실제 엔진에서 실행할 국소 반증 시험

| 시험 | 고정 입력 및 예상 확인 |
|---|---|
| W1 입고-생산 | 초기 재고 X=0, 필요 X=1, 해당 경계에서 사용 승인되는 입고 X=1, 생산 시작 검사. 승인 시점에 비추어 성공/대기의 정확성 확인 |
| W2 하역과 보류 | 동일 틱에 하역 완료했지만 기존 계약상 사용 승인되지 않은 물량. 단순 입고 우선 방식이 잘못 조기 소비하지 않는지 확인. 현재 모형에 해당 상태가 없으면 합성 별도 팔 |
| W3 트럭 해제-배차 | 가용 트럭 0에서 합법적인 해제 1대와 결정 관측을 같은 경계에 둔다. 정해진 관측 계약의 후보 집합 및 1대 이하 승인 확인 |
| W4 도크 해제-즉시 재할당 | 도크 1슬롯, 대기 2대, 별도 controller 요청. 예약/실제 우선권과 immediate related waiting/폴링의 차이를 구분 |
| W5 공유 BOM | 독립 입고 2개와 경쟁 생산 2개. 총 재고 보존, 원자 예약, 부분 BOM 소비 금지 |
| W6 시간 경계 법규 | 휴식 완료 또는 운전시간 한계가 배차와 겹치는 경우. 기존 법규 경계의 비교 연산과 재검증 보존 |
| W7 zero-delay 자식 | 자원 해제→상태 승인→재배차 자식 사건과 독립 입고를 섞음. 인과 위반 0, 끝없는 같은 시각 재시도는 오류 |
| W8 종료 경계 | 작지 완료·마감·horizon·비용 기록이 같은 시각. 기존 장부 및 OTIF의 포함 경계 확인 |
| W9 기록시각 바뀜 | 물리/업무 사건 동일, 저장 순서·ID만 역전. 업무 의미 불변 사건의 결과가 바뀌는지 확인 |
| W10 COW 복원 | 같은 체크포인트 복원 후 같은 실행, 또 다른 허용 순서 실행. 동일 순서는 의미 해시 일치, 다른 순서의 최초 분기 근거 기록 |

W1~W10의 숫자는 최소 합성 반례 설계다. 근거: SAP 수령 상태 구분 https://help.sap.com/docs/PRODUCT_ID/91b21005dded4984bcccf4a69ae1300c/d663bd534f22b44ce10000000a174cb4.html ; Simio mixed-mode waiting https://www.simio.com/case-studies/inside-discrete-event-simulation-software-how-it-works-and-why-it-matters ; GS1 eventTime/recordTime https://ref.gs1.org/epcis/ObjectEvent ; ROSS 복원 검사 https://ross-org.github.io/feature/checking-reverse-handler.html .

외생 사건과 의사결정은 봉인된 테이프로 고정한다. 즉, 동일 시작 상태, 동일 작업·수요·차량·운행시간·고장 잠재값, 동일 결정의 의미상 ID와 행동 payload를 사용한다. 비교불가능 사건 사이만 순서를 교환한다. 어떤 행동이 바뀐 상태에서는 불가능하면 억지 실행하지 않고 infeasible/reject witness를 기록한다. 이후 행동 재계산은 이 국소 시험에서는 금지하고 별도 전체 실험에서만 허용한다. 합법적 순서까지 바꿔 인과를 위반하는 시험은 '스트레스'로 분리해도 정책 비교 근거가 될 수 없다.

예를 들어 W1에서 U가 그 경계에서 이미 사용할 수 있는 재고로 전환하는 업무 계약이면 U→B 경로에서 비용 0, B→U 경로에서 기존 정지 비용 c [비용단위/라인/30초 틱]가 추가로 발생하는 가상 반례가 가능하다. B가 그 전에 의도적으로 관측한 계약이면 대기는 정상이다. 이 가상 1틱 차이를 실제 프로젝트의 인공 기아 비율로 사용하지 않는다.

### 8.3 전체 짝 정책 실험: P0~P5의 교차 설계

국소에서 최초 분기를 확보한 뒤에는 각 정책이 자신의 상태에 맞춰 결정을 새로 계산하도록 전체 실행한다. 아래 절차의 근거는 벤더의 parameter variation/replication, 동순위 모드 및 ROSS RNG 분리다. https://anylogic.help/anylogic/experiments/parameter-variation.html ; https://extendsim.com/faq-modeling-techniques/875-faqtechniquestimeties ; https://ross-org.github.io/announcement/release-8.0.0.html .

    freeze(manifest, external_latent_inputs, horizon, ledger, legal_rules)
    validate_checkpoint_restore_and_baseline_replay()
    for scenario_stratum in declared_population:
        for independent_seed in preregistered_seeds:
            for order_mode_and_resolution in declared_arms:
                for tie_key in declared_order_samples:
                    run(A, same_external_latent_inputs, order_mode_and_resolution, tie_key)
                    run(B, same_external_latent_inputs, order_mode_and_resolution, tie_key)
                    save_pair_with_trace_and_contract()
    aggregate_by_independent_seed_and_population_stratum()

시간 해상도 30/15/5/1초는 선행 원문의 실험점 제안을 유지한다. 실제로 안전한 최소 해상도가 아니라 반증용 후보이며 공개 산업 표준 추천값은 not found.

Leipzig 기준 물리 horizon 743,400초를 그대로 두면 틱 수는 각각 24,780/49,560/148,680/743,400개(산술 도출). 주기적 배차 호출 간격은 기존과 동일한 물리 초를 유지한다. 1초마다 배차를 다시 허용한다면 순서 시험이 아니라 정책의 추가 행동 기회라는 별도 실험이다. 기존 30초 장부 관측과 동일한 물리 경계에서 수치를 관측하는 'ledger-preserving' 주 비교를 먼저 실행한다. 더 정확한 실시간 비용 적분은 'ledger-resolution alternative'로 구별한다.

정지 단가 c_30 [비용단위/라인/30초]와 동일한 시간 비례 단가를 가정하는 보조 팔이라면

$$c_\Delta=c_{30}\Delta/30,\quad C_{\rm idle,\Delta}=\sum_{\ell,k}c_\Delta\,B_{\ell,k},$$

B는 기존 의미의 기아/차단 지시자, ℓ은 라인, k는 미세 틱이다. 이는 시간 비례 장부를 별도 식으로 구현할 때의 환산이고 기존 장부 경계 샘플링과 동일하다고 가정하지 않는다. 지각 단가도 원래 30초당 수량 단가 r_30이라면 시간 비례 팔에서는 r_Δ=r_30 Δ/30으로 환산하거나, 정확한 초 지각을 30초 환산 단위로 계산한다. 원래 반올림·경계 규칙을 그대로 따르는 주 비교에서 이 대안을 혼합하지 않는다. 운행·휴식 카운터의 기존 물리 초도 고정한다.

## 9. KPI, 배포 모집단과 독립 표본 단위

### 9.1 현장 지표와 엔진 결함 지표를 함께 보고하되 합산하지 않는다

[제안/정의] 프로젝트 기존 비용을 C, 정시율을 O라 한다.

$$C=C_{\rm idle}+C_{\rm late}+C_{\rm truck}+C_{\rm inventory}+\cdots,$$
$$C_{\rm late}=\sum_{j:\,closed\ within\ run}q_j r_j\max(0,k_{close,j}-k_{due,j}),$$
$$O=\frac{\#\{j:due_j\ within\ run,\ closed_j\le due_j\}}{\#\{j:due_j\ within\ run\}}.$$

q_j [개 또는 프로젝트 수량 단위], r_j [비용단위/수량/30초 틱], k는 기존 30초 틱, O는 무차원(×100이면 %). due 집합 분모 0이면 NA로 표시하며 100% 성공으로 대체하지 않는다. 기존 horizon 포함·반올림 규칙과 열린 작지의 지각 0 처리도 주 비교에서 그대로 유지한다. 근거: 사용자 과제 및 프로젝트 brief(공개 URL not found), 선행 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X022/webgpt.md .

| 진단 KPI(정의 제안) | 산식/분모/단위 | 목적 |
|---|---|---|
| 도크 TAT | t_dock_out−t_dock_in [s/truck visit] | 해제 지연 전파 확인 |
| 야드 대기 | 해당 방문의 실제 대기 누적 시간 [s/truck visit] | 배차와 도크 경쟁 구분 |
| 도크 이용률 U_d | 점유 슬롯·시간 합 / (가용 슬롯·관측시간), 무차원 | 분모는 계약상 관측 horizon 및 가용 슬롯; 예정 폐쇄 처리 규칙 명시 |
| 동시 틱 비율 T | # 동일 틱 사건이 2개 이상인 틱 / # 전체 틱 | 물리 충돌의 상한적 진단, 사건이 있는 틱 분모와 혼용 금지 |
| 경쟁 틱 비율 K | # 비교불가능한 사건 사이 실제 공유 자원/읽기쓰기 경쟁을 가진 틱 / # 전체 틱 | 단순 동시와 업무 경쟁 구분 |
| 인공 기아 | 계약상 이미 사용 가능한 충분한 BOM과 가용 라인·수요가 있는데 임의 처리 순서로만 실패한 라인×초 누적 | 동일 시작·행동·외생 입력의 국소 반사실을 근거로 계산; 실시간 관측 불명은 order-sensitive로 분류 |
| 인공 차량 차단 | 계약상 가용인데 임의 순서만으로 후보에서 사라진 고유 (결정,차량) 쌍 수 / 비교 가능한 (결정,차량) 쌍 수 | 업무 인계와 배차 callback 점검 |
| 신규 blocked 작지 | 후보 blocked ID 집합에서 기준 blocked ID 집합을 뺀 크기 및 구체 ID [건] | 기존 판정 계약의 fail 항목, 일시 재시도와 구분 |
| 미완료 backlog | 열린 작지 건수 및 수량, 그중 마감 경과 건수 및 수량 | 현행 장부의 별도 진단. 장부에 더하지 않음 |

현장 TAT·이용률·대기 지표의 근거: Mahindra 2025 발표 https://www.anylogic.com/upload/pdf/alc-2025/Mahindra%20and%20Mahindra%20-%20Optimization%20of%20Inbound%20Truck%20Turnaround%20Time%20at%20Mahindra%20and%20Mahindra%20Plants.pdf . 사건 계측 근거: https://ross-org.github.io/instrumentation/sim-engine-metrics.html . 표의 정확한 산식/분모와 인공 기아·차단 지표는 프로젝트 제안이며 벤더 수치와 동일 지표라고 주장하지 않는다.

### 9.2 반복 실험의 벤더 관행과 한계

AnyLogic 공식 parameter variation 도움말은 고정 반복수 및 최소/최대 반복수·신뢰수준·오차 기준을 사용하는 가변 반복 옵션을 제공한다. FlexSim의 과거 19.2 Experimenter 도움말 검색 색인은 5개 시나리오에 각각 30회 반복하고 시나리오 사이 대응 난수 스트림을 공유하는 예를 보여준다. 직접 열기에서는 legacy 안내로 전환되므로 이것을 최신 FlexSim의 규범이나 권장 최소 n으로 보지 않는다. 출처: https://anylogic.help/anylogic/experiments/parameter-variation.html ; https://docs.flexsim.com/en/19.2/GettingData/AdvancedDataGathering/KeyConceptsExperiments/KeyConceptsExperiments.html ; https://docs.flexsim.com/en/23.2/Reference/Tools/Experimenter/Experimenter.html .

실무 적용: 시나리오별 평균 출력 CI가 제공된다는 사실과 **짝 개선량**의 CI는 다르다. 반복수 30은 예시이고 TAKT의 적정 반복수는 기준판 차이의 분산과 판정 마진이 있어야 산출된다. 적정 n, 실제 배포 분포, 시드별 paired raw observations: not found. 기존 기준판 재사용을 독립 반복수 증가로 세거나 희귀 고장 stress suite를 실제 배포 빈도로 해석하지 않는다.

### 9.3 짝 개선량과 민감도의 표시

[도출/제안] h는 배포 층(판×부하×고장 유형 등), s는 독립 외생 입력/시드 블록, r은 순서 스트레스 시드, Δ는 해상도. A가 기존, B가 후보.

$$D^C_{hsr\Delta}=C_A-C_B\ [\text{cost units}],\qquad D^O_{hsr\Delta}=100(O_B-O_A)\ [\text{pp}].$$

양수는 각각 비용 및 정시율 개선. 상대 비용 개선은 C_A>0일 때 100(C_A−C_B)/C_A [%]. 비용 비율의 평균인지 평균 비용의 비율인지 사전에 정한다. 같은 s에서 조사한 순서 집합 R에 대해

$$S_{hs\Delta}=\max_{r\in R}D^C_{hsr\Delta}-\min_{r\in R}D^C_{hsr\Delta},$$
$$F_{hs\Delta}=\mathbf 1[\min_{r\in R}D^C<0<\max_{r\in R}D^C],$$
$$p^-_{hs\Delta}=\#\{r\in R:D^C_{hsr\Delta}<0\}/|R|.$$

S는 비용 범위, F는 부호 반전 지시자, p^-는 관찰 순서의 악화 비율. 전수 탐색이 아니면 min/max는 표본 극값이며 p^-는 명시한 순서 분포에서의 결과이지 실제 운송 현장에서 악화할 확률이 아니다. 실질적 마진과 수치 오차는 계약에서 미리 지정한다. 해상도 효과는 같은 외생 블록의 순서 평균 차이로 비교한다.

$$J_{hs}(\Delta)=\overline D_{hs\Delta}-\overline D_{hs,30s}.$$

순서표가 달라 직접 r을 대응시키기 힘든 경우에도 외생 s는 대응시킨다. 실험계획 및 반복의 출처: https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-3-simulation-von-logistik-materialfluss-und-produktionssystemen-experimentplanung-und-auswertung-1 ; https://anylogic.help/anylogic/experiments/parameter-variation.html ; https://arxiv.org/abs/2105.00069 . 산식 자체는 제안/도출이다.

### 9.4 독립 단위, 층 가중, 공유 기준판

새 순서 시드 여러 개, 시간 틱, 트럭, 작지, 한 run에 삽입한 여러 고장을 독립적인 정책 반복으로 세지 않는다. 독립적으로 생성된 외생 입력 블록이 기본 분석 단위다. 같은 시드가 여러 판 또는 여러 정책에 공통 사용되면 그 묶음을 재표집 단위로 보존한다.

$$Z_{hs}=\frac1{m_{hs}}\sum_{r=1}^{m_{hs}}D_{hsr},\quad \bar Z_h=\frac1{n_h}\sum_{s=1}^{n_h}Z_{hs},$$
$$s_h^2=\frac1{n_h-1}\sum_s(Z_{hs}-\bar Z_h)^2,\quad CI_h=\bar Z_h\pm t_{1-\alpha/2,n_h-1}s_h/\sqrt{n_h}.$$

m_hs는 해당 독립 블록에서 반복한 순서 수, n_h는 층 내 독립 블록 수, s_h²는 블록 차이의 표본분산, α는 오류율. 정규 근사/독립 블록 전제하의 t 신뢰구간이며 n_h<2이면 분산 추정 불가. 표본 수가 작거나 분포가 비대칭이면 블록 단위 bootstrap을 보조로 사용하되 과도한 정밀성을 주장하지 않는다. 확인적 시험은 파일럿에서 구한 독립 차이의 분산과 기존 마진으로 계획한다. 근거(선행 원문이 사용한 통계 지침 재참조): NIST/SEMATECH e-Handbook, https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm .

층별 배포 가중치 w_h(무차원, 합 1)를 신뢰할 자료에서 얻을 수 있고 층이 독립이라면

$$\hat\theta=\sum_h w_h\bar Z_h,\qquad \widehat{Var}(\hat\theta)=\sum_h w_h^2s_h^2/n_h.$$

w_h를 실제 배포에서 얻지 못하면 층별 결과 및 동일 가중 벤치마크를 표시하고 현실 평균을 보고하지 않는다. 같은 외생 블록을 여러 층에 공통 적용하면 공분산을 포함하거나 블록의 가중 합을 먼저 산출한다. 근거: Penn State STAT 506 https://online.stat.psu.edu/stat506/Lesson06 . 여기서 외생 블록과 순서 스트레스는 실제 모집단의 선택 방식과 별개로 각각 정의한다.

A를 공통 기준으로 쓰는 복수 후보 B_1,B_2의 차이는 동일 기준판을 공유하므로 상관이 생길 수 있다.

$$Cov(A-B_1,A-B_2)=Var(A)-Cov(A,B_2)-Cov(B_1,A)+Cov(B_1,B_2).$$

공분산 선형성으로 도출. 독립 seed block별 모든 팔 결과를 함께 저장하고, 공동 확인 판정에 필요한 복수 비교의 오류율을 사전에 관리한다. 예컨대 확인 비교가 m개면 Bonferroni α/m을 쓸 수 있으나 실제 중요 마진·가족 정의는 사전 등록한다. 독립군 Dunnett을 paired 자료에 무조건 적용하지 않는다. 참고: SciPy Dunnett assumptions https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.dunnett.html ; NIST https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm . 이 통계 설계는 선행 원문의 방법을 유지하면서 벤더 실험 도구의 반복 기능과 구분한 것이다.

## 10. 현장 승인과 반증의 판정

### 10.1 주장과 증거가 서로 다른 경우를 명시한다

| 관찰 | 판정(제안) |
|---|---|
| 동일 상태, 동일 업무 인과, 동일 행동·외생 입력인데 의미상 독립 사건의 순서만 바꾸어 결과 불일치 | 엔진/모델 의미론 결함 후보. 최초 divergence 보존. 개선 승격 보류 |
| 해제/사용 승인이 이미 유효한 관측 경계에서 임의 순서로만 새 차단 발생 | 인공 차단 또는 인공 기아 확인. 기존 no-new-blocked/no-new-violation 조건에서 fail |
| 업무 순서 자체가 아직 불명 | order-sensitive. 인공 기아 확정 금지. 현장 데이터·SOP 없으면 두 계약을 별도 팔로 표시 |
| 허용 순서에서 개선 부호가 반전 | '순서에 무관한 개선' 주장 반증. 단 분포 평균 우위는 별도 검증 문제 |
| 30초에서만 방향/마진 충족, 더 미세한 틱에서 반전 | 기존 시간 해상도에 조건부인 개선. 양자화 또는 관측 규칙의 원인 검토 |
| 개선 방향이 유지되나 통계 마진 미충족 | 증거 불충분. 우월성·동등성 선언 금지 |
| 법규·장부·수요·의사결정 cadence를 변경함 | 동순위 비교가 아니라 별도 명시 대안. 주 비교와 혼합 금지 |
| 기존 판정 계약, 순서/해상도 검사, 독립 짝 CI 및 모집단 명세가 모두 충족 | 검사 범위 내에서 승격 후보. 현장 배포 전체 보증 아님 |

NASA-STD-7009B가 용도에 맞게 수용 기준을 정하도록 한 공학 틀과 Simio/ROSS의 사건 처리 문제 및 ROSS 순서 스트레스 원리를 우리 판정 계약에 적용한 규칙이다. 출처: https://standards.nasa.gov/node/263 ; https://www.simio.com/case-studies/inside-discrete-event-simulation-software-how-it-works-and-why-it-matters ; https://arxiv.org/abs/2105.00069 .

현재 비용 비열등성 마진 δ_C [%], 정시율 마진 δ_O [pp]가 있다면 L_C=100(C_B−C_A)/C_A의 상측 신뢰한계가 δ_C 이하이고 D^O의 하측 신뢰한계가 −δ_O 이상인지 기존 계약으로 확인한다. 우월성을 주장하는 경우 해당 우월성 마진을 별도로 명시한다. 법적·blocked 조건은 이 통계 마진으로 상쇄하지 않는다. 실제 δ_C, δ_O 수치 not found; 임의로 대체하지 않는다.

### 10.2 운영 승인 증거 카드

[제안] 각 개선 주장별로 다음 정보를 지식 베이스에 보존한다.

| 필드 묶음 | 저장 내용 |
|---|---|
| 요구·현장 근거 | claim ID, SOP/표준 URL 및 판본, 실제 현장 데이터 출처/측정 정밀도/권한, 적용 대상 판 |
| 의미론 | 엔진 빌드 SHA, priority/phase, rounding, decision cadence, snapshot visibility, 업무 인과 그래프 hash |
| 비교 설계 | 정책 버전, sealed baseline ID, 외생/정책/tie RNG manifest, 해상도, horizon, ledger/legal hash, 변경 사항 |
| 표본과 추정 | 배포 모집단, 가중치의 출처 또는 not found, 독립 단위, 층별 n, 순서 반복수, CI·분모·단위·확인적 비교 가족 |
| 반증 | 최초 분기 checkpoint와 두 실행 로그, fixed-action tape hash, infeasible 원인, sign-flip witness, 신규 blocked/법규 위반 |
| 승인 | 기존 마진, 비용·정시율 결과와 CI, robustness/validation/verification 별도 판단, 미해결·승인자 |

근거: https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation ; https://standards.nasa.gov/node/263 ; https://standards.ieee.org/ieee/1730.2/7311/ ; https://ref.gs1.org/epcis/ObjectEvent . 카드 형식은 TAKT 제안이다.

## 11. 확인된 것, 관행, 논쟁, 미확인 사항의 최종 구분

| 질문 | 판정 |
|---|---|
| 동일 시각 직렬화/동순위 처리의 순서에 따라 결과가 달라질 수 있는가 | 확립된 문제. 벤더 문서 및 실무자 WSC의 구체 사례, 지정 연구의 구현 근거 있음 |
| 결정론적 순서가 필요하고 유용한가 | 재현·디버깅에 유용한 구현 관행. 업무의 물리 우선권이나 평균 개선의 보증은 아님 |
| 난수 동순위가 보편적으로 공정한가 | 미정/논쟁. 실제 업무 분포·허용 순서의 정의 필요. 독립 tie RNG와 CRN은 별개의 역할 |
| 원자 갱신을 쓰면 언제나 올바른가 | 아님. 실제 관측 cutoff와 우선권을 바꾸면 모델 의미 변경. SAP/FMI/PLC는 경계 분리의 선례일 뿐 |
| 현실 물류 사례의 개선 수치가 X022 효과인가 | 아님. Mahindra/Amazon/MASMEC의 공개 자료는 동순위만 바꾼 대조실험을 공개하지 않음 |
| 현재 TAKT에서 순서 편향이 실제 발생하는가 | not found. 엔진·실행 로그·짝 결과 미확인 |
| 실제 적용 가능한 보편 안전 해상도, tie 분포, 허용 성능비, 정확한 표본수 | not found |
| 구체적 OEM의 현장 SOP/공개 고해상도 순서 로그 | not found |
| ROSS 전용 Event-Ties 및 Stress 원본 빌드·실행, Carboni 전체 모델·수치 | not found |
| 표준 전문 조항에 의한 직접 준수 판정 | not found. VDI/IEEE/ISO의 일부는 공식 초록/카탈로그만 읽음 |
| 실제 코드 이식 및 엔진 실험 결과 | 수행하지 않음. 공개 경로·공식 설명 및 검수 프로토콜까지 |

조사 한계: 일반 웹 검색이며 체계적 전수 검토가 아니다. 공식 검색 색인과 직접 열람 결과가 다를 때 이를 명시했다. AnyLogic 직접 열람 403, Amazon 사례 직접 열람 403, ROSS 8.1.0/복원 검사 direct open Cache miss, IEEE 지정 페이지 일부 접근 제한 및 AFIT 전문 not found. Mahindra와 DEVStone PDF는 텍스트 및 표/도표 설명으로 확인했고 screenshot 요청은 실패했다. 제조사별 현장 규칙 및 실제 성능 수치, 프로젝트 배포 분포를 확인하지 못했으므로 새 시간 경계·단계 순서·시드 수·샘플링 방법·승인 범위는 명시된 제안이다. 원래 기준판·정책·장부·법규·수요를 수정하지 않았다.

## 12. 현장 관점이 기존 일반 조사에 더해 바꾸는 것 → 출처

| 권고 | 우리 사례에서 달라지는 점 | 출처 URL |
|---|---|---|
| R-P01. V&V와 승인 계약 분리 | 실제 업무 명세/구현 검사/현장 타당성/정책 효과의 증거를 별도 레코드로 저장 | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation ; https://standards.nasa.gov/node/263 ; https://standards.ieee.org/ieee/1730.2/7311/ |
| R-P02. 발생·가용·관측·기록 시각 분리 | 도크 기록의 등록순을 인과로 보지 않고 실제 상태 인계와 관측 cutoff 확인 | https://ref.gs1.org/epcis/ObjectEvent ; https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ |
| R-P03. 하역과 사용 가능 재고 구분 | 입고 우선으로 무조건 바꾸지 말고 실제 승인 경계에 대한 근거 확보. 신규 검사/보류는 대안 팔 | https://help.sap.com/docs/PRODUCT_ID/91b21005dded4984bcccf4a69ae1300c/d663bd534f22b44ce10000000a174cb4.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/2bc3ee8d1c83404e8cf62418640004f2/2514c453f57eb44ce10000000a174cb4.html |
| R-P04. 동순위 모드·버전 봉인 | FIFO/LIFO/사용자 우선순위/난수 모드의 실제 설정과 행동 비교. 기본값 추정 금지 | https://anylogic.help/api/com/anylogic/engine/Engine.html ; https://extendsim.com/faq-modeling-techniques/875-faqtechniquestimeties |
| R-P05. 즉시 재할당/폴링 경쟁 검사 | 점수 순위가 높아도 dispatch callback이 늦으면 자원 기회를 잃는 mixed-mode waiting 반례 시험 | https://www.simio.com/case-studies/inside-discrete-event-simulation-software-how-it-works-and-why-it-matters |
| R-P06. 결정 스냅숏 및 원자 인계 | 관측과 commit 분리, 지역적 priority와 전역 인과 분리, 주기·cutoff 보존 | https://fmi-standard.org/docs/3.0.2/ ; https://docs.tia.siemens.cloud/r/en-us/v21/functional-description-of-s7-1200-cpus-s7-1200/memory-areas-s7-1200/system-memory-s7-1200/process-image-input/output-s7-1200/updating-the-process-images-s7-1200?contentId=NKOc88YFrV9vBu9CJOUqWA |
| R-P07. 현장 타당성 확보 | VTS/TMS·WMS·MES의 도크, 사용 승인, 배치 시작 시각을 연결하고 TAT·대기·자재 가용을 비교 | https://www.anylogic.com/upload/pdf/alc-2025/Mahindra%20and%20Mahindra%20-%20Optimization%20of%20Inbound%20Truck%20Turnaround%20Time%20at%20Mahindra%20and%20Mahindra%20Plants.pdf ; https://ref.gs1.org/epcis/ObjectEvent |
| R-P08. 별도 순서 RNG 및 복원 검증 | CRN과 tie seed 분리, 같은 결정 고정 후 허용 순서만 변경, 정확한 엔진 버전/복원 상태 검증 | https://ross-org.github.io/announcement/release-8.0.0.html ; https://ross-org.github.io/announcement/release-8.1.0.html ; https://ross-org.github.io/feature/checking-reverse-handler.html |
| R-P09. 정확성과 성능을 따로 시험 | PHOLD·공개 DEVS runner와 실제 물류 미세 반례를 분리. 벤더/논문 수치를 TAKT에 전용하지 않음 | https://github.com/SimulationEverywhere/devstone ; https://github.com/smiz/adevs ; https://github.com/SimulationEverywhere/cadmium_v2 ; https://doi.org/10.1145/3543849 |
| R-P10. 반복수와 모집단을 별도 명세 | 고정·가변 반복 도구는 실행 편의. 짝 차이 CI·층별 독립 블록·공유 기준판·배포 가중치는 별도 계약 | https://anylogic.help/anylogic/experiments/parameter-variation.html ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-3-simulation-von-logistik-materialfluss-und-produktionssystemen-experimentplanung-und-auswertung-1 ; https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm ; https://online.stat.psu.edu/stat506/Lesson06 |
| R-P11. 조건부 주장과 반증 | 동순위·미세 틱에서 부호 반전은 순서 불변 주장 반증, 임의 순서의 신규 차단은 안전 승격 fail. 외생 수요·현행 장부·법규 고정 | https://arxiv.org/abs/2105.00069 ; https://www.simio.com/case-studies/inside-discrete-event-simulation-software-how-it-works-and-why-it-matters ; https://standards.nasa.gov/node/263 ; 프로젝트 내부 계약(공개 URL not found) |
