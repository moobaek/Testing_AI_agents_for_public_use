---
id: Q107-webgpt-practice
question_id: Q107
domain: logistics
source: webgpt-practice
title: 항만 야드 압력과 공장 소진 위험을 함께 보는 호출 규칙
origin: platform_all/factory_automation_mvp_web/claude/handoff-v813-real-board-fable-20261108.md — 야드를 늘리면 공장 정지가 늘어난 메타모픽 위반
---
# Q107 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 항만 반출 순서의 실무 근거: 공장별 자재 고갈 위험과 야드 운영을 연결하는 방법

조사일: 2026-11-29. 대상: TAKT 자동차 인바운드 물류 판. 이 보고서는 동일 질문의 **현장 실무·표준·벤더 관점**에 한정한다.

## 0. 요약 및 기존 조사와의 관계

기존 원문을 master에서 직접 읽었다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q107/webgpt.md (열람 시 blob SHA: 47f2577d8902d5ec4d0e5b47099dc1b94eb1ae15). 해당 원문은 IRP/VMI, 학술적 truck appointment/yard optimization, CRN 및 공개 벤치마크를 이미 다룬다. 여기서는 그 논문들을 재조사하거나 효과 수치를 반복하지 않고, 운영자가 실제로 어떤 정보를 보고 어떤 제약을 지키며 판단하는지에 집중한다.

**결론: 고갈시간이 다른 공장에 항만 컨테이너를 차등 반출하는 정책을 실험할 충분한 실무적 구조 근거가 있다. 다만 고갈시간 순 반출이 최적이라는 표준이나, 그 정책의 자동차 항만-공장 간 공개 실증 효과는 not found다.**

가장 직접적인 신규 증거는 다음 네 가지다.

1. **자동차 자재 통제:** BMW Spartanburg의 자재·운송 통제 담당자 인터뷰에는 부품군별 시간당 소비 추적, 재고·운송 중 재고의 가시화, 핵심 부품 및 중요 공장에 대한 공급 우선순위, 공장 간 공급 이전의 생산·재고 영향 시뮬레이션이 소개된다. 이는 이 문제와 가까운 실제 운영 사례다. 그러나 특정 항만 반출 알고리즘이나 정책별 정지시간은 공개하지 않았다. Christopher Ludwig, 2023-08-21, *Automotive Logistics*, BMW 담당자 인터뷰: https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032
2. **ERP에 구현된 고갈 경보:** SAP S/4HANA MRP에는 현재 재고만의 커버리지와 예상 입고를 포함한 커버리지를 별도로 계산하는 기능이 있다. 확실한 입고만을 포함하는 설정도 가능하다. 이는 전량 재고를 단순 합산하지 말아야 한다는 구현 근거다. SAP, *Stock Days' Supply and Receipt Days' Supply*: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/fe39e10a9a864a8f8dc9537704f0fa13/2f53ba53422bb54ce10000000a174cb4.html?locale=en-US
3. **항만 반출의 실행 조건:** Rotterdam Portbase와 APM Terminals의 업무 문서는 컨테이너 존재, 세관·서류·터미널 상태, 반출 권한 및 사전 통지·예약을 구별한다. 공장 긴급도가 높더라도 이 조건을 우회할 수 없다. https://support.portbase.com/hc/en-gb/articles/32493593538450-Implementing-the-Cargo-Controller-Import-API ; https://www.portofrotterdam.com/en/services/online-tools/port-community-system ; https://www2.apmterminals.com/en/algeciras/e-tools/truck-appointment-system
4. **두 성과 축의 분리:** Odette/AIAG LK03은 공급망 납품 정확도와 자재 부족에 따른 생산 차질을 구분한다. World Bank의 터미널 운영 가이드는 야드 점유, 체류, 게이트 및 장비 병목을 구분한다. 따라서 공장 정지와 항만 overflow를 동시에 독립 계측하는 것이 적절하다. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://documents1.worldbank.org/curated/en/099103026152033883/pdf/P509479-2ec7a9c5-9ed5-4252-ab11-a2f60747db87.pdf

권장 구현은 **(1) 실행 가능 여부 필터 → (2) 확정 입고 기준 재고 커버리지와 입고 가능 시각의 차이 → (3) 배치 시작에 대한 실제 기여 확인 → (4) 야드·차량·도크 제약 아래 반출 또는 보류 → (5) 예외 기록과 재평가**다. 이 순서는 조사 자료를 종합한 TAKT 설계안이지 외부 표준에 명시된 단일 알고리즘이 아니다.

## 1. 증거 등급, 범위 및 자료 접근

| 구분 | 이 보고서에서 뜻하는 것 | 사용 방법 |
|---|---|---|
| 표준·공식 권고 | ISO 식별 체계, VDA/AIAG/Odette 메시지와 KPI, DCSA 이벤트 등 | 데이터·측정 계약에 사용; 최적 배차의 증명은 아님 |
| 운영 규칙·법 | 항만 반출 자격·예약, 지역 운전자 규정, 계약 요율 | 해당 사업장·국가·계약에서만 실행 가능성 및 비용 제약 |
| 벤더 기능 | SAP 커버리지·부족 경보, Portbase API | 구현 가능한 업무 흐름의 증거; 기능 존재가 고객 전원의 사용 증거는 아님 |
| 사례·산업 보고 | BMW 인터뷰, SC Ports 운영 발표, PMSA 집계 | 조건부 규모·현실성 비교; 정책의 인과효과로 전용 금지 |
| 제안·미검증 | TAKT 점수식, 실험 임계값, DWSM, 합성 검산 | 내부 실험 대상으로 표시하고 별도 판정 |

조사는 일반 웹 검색 및 공개 원문/공식 검색 색인의 확인으로 수행했다. 기준 문서와 중복되는 학술 연구는 제외했다. 일부 SAP/APM 원문 재열람 요청은 cache miss 또는 503으로 실패해 공개 공식 검색 발췌에만 의존했다. World Bank PDF는 텍스트 및 도표 추출을 읽었으나 페이지 스크린샷은 cache miss로 실패했다. 따라서 세부 수치나 조문을 원문에서 독립 확인하지 못한 것은 제한을 명시했다. ISO 원문 유료 범위와 계약 비공개 자료는 확인하지 못했다. 정량적인 인과 검증, API 로그인·실제 데이터 다운로드·시뮬레이터 실행은 수행하지 않았다. 출처의 조직명·발행연도(확인 가능할 때)·자료 종류 및 URL을 표기했다. 이번 자료는 학술논문이 아닌 실무 문서가 중심이므로 저널 게재지 대신 발행 기관·문서명 또는 산업 매체를 명시했다.

프로젝트 전제: 1틱=30초, Leipzig 기준 24,780틱(12,390분, 약 8.604일), 자동차 부품을 배치 소비하며 한 부품이라도 부족하면 배치 시작 불가. 공장 재고는 현재 plant×item 수량이고 입고 후 로트의 물리적 동일성은 보존하지 않는다는 내부 brief를 사용한다. 판별 실항만·철도·실시간 데이터 피드 구현 여부는 확인하지 않았으므로, 아래 이벤트 스키마는 제안이다. 실제 해상항이 없는 판은 허브 야드를 동일 개념의 대체 경계로 보고, 실제 항만의 수치가 검증되었다고 주장하지 않는다.

## 2. (a) 의사결정의 현장 정의와 관측 단위

### 2.1 release는 하나의 사건이 아니다

DCSA의 Track & Trace는 적·하역, 게이트 출입, 인수·인계 등 컨테이너 운송 이벤트의 공통 의미를 정의한다. Rotterdam의 Portbase에서는 상업적 release와 사전 통지, 터미널 pickup 상태 확인이 분리된다. Maasvlakte II 주요 터미널에 전자 사전 통지가 요구되는 사례가 명시되어 있다. 출처: DCSA, *Track & Trace standard*, https://dcsa.org/standards/track-and-trace ; Port of Rotterdam, 2021, *Port Community System*, https://www.portofrotterdam.com/en/services/online-tools/port-community-system ; Portbase, *Implementing the Cargo Controller Import API*, https://support.portbase.com/hc/en-gb/articles/32493593538450-Implementing-the-Cargo-Controller-Import-API

TAKT에 권장하는 상태기계는 다음과 같다. 코드명은 내부 제안이며 DCSA의 공식 이벤트 코드라고 주장하지 않는다.

| 상태/이벤트 | 관측되는 실제 의미 | 야드 점유 감소? | 공장 가용 재고 증가? |
|---|---|---|---|
| DISCHARGED | 선박 또는 철도에서 하역 | 아니오; 야드 반입 시 증가 | 아니오 |
| READY | 필요한 세관·서류·상업·터미널 승인 및 물리 상태 충족 | 아니오 | 아니오 |
| SLOT_RESERVED | 운송자·반출 슬롯 예약 | 아니오 | 아니오 |
| DISPATCH_COMMITTED | 정책이 배차 확정; 예약과 자원 할당 | 아니오 | 아니오 |
| LIFTED / GATE_OUT | 적재 및 실제 통제구역 반출 | 실제 정의된 야드 경계를 벗어난 때 1회 감소 | 아니오 |
| PLANT_ARRIVAL | 공장 도착, 하역 대기 가능 | 이미 감소 | 아니오 |
| RECEIVED / USABLE | 검수·하역·불출 가능 재고 반영 | 변화 없음 | 해당 item 수량 증가 |
| EMPTY_RETURN | 빈 컨테이너 반환 | 별도 빈 장비 야드의 점유에 영향 | 아니오 |

원칙: 적재되어도 경계 안에 있으면 점유 해제를 앞당기지 않고, 트럭 도착만으로 공장 소비 가능 재고를 늘리지 않는다. 경계를 컨테이너 스택으로 할지 전체 터미널로 할지 먼저 선언한다. 야드와 게이트 사이 버퍼를 별도로 모델링한다면 둘을 각각 계측한다. 근거 구조: https://dcsa.org/standards/track-and-trace ; https://support.portbase.com/hc/en-gb/articles/32493593538450-Implementing-the-Cargo-Controller-Import-API

### 2.2 관측 단위 및 식별

행동 단위는 (container_id, decision_tick, destination, truck_id, slot_id)이며 실제 반출은 컨테이너 한 개의 상태 전이로 기록한다. 컨테이너가 여러 품목을 가진 경우 화물 목록은 (container_id, plant_id, item_id, quantity, uom) 관계로 분리한다. 목적지가 이미 계약으로 정해진 컨테이너는 임의로 변경하지 않는다. 공장 간 재배분은 소유권·운송 계약·품목 호환·수령 공장 승인까지 갖춘 별도 행동으로 정의한다.

ISO 6346:2026(ISO/TC 104/SC 4, 2026-11, edition 5)는 컨테이너 ID 및 크기·유형 표시 체계를 규정한다. 직전 2022판도 별도 기록이 있으며 기존 표시를 전부 바꿔야 하는 것은 아니다. 공개 초록은 확인했으나 세부 원문은 유료다. 이 표준은 내부 부품 명세나 배차 우선순위를 규정하지 않는다. https://www.iso.org/standard/6346 ; https://www.iso.org/standard/83558.html

### 2.3 decision-time 정보 계약

| 정보 | 관측 단위·단위 | 이용 시점 및 권장 출처 |
|---|---|---|
| 품목 재고·차감예약·격리 | 공장×품목, 부품 개수 또는 일관된 UOM | ERP/WMS/MES 현재 스냅샷; Odette INVRPT, SAP 커버리지 https://www.odette.org/resources/inventory-management ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/fe39e10a9a864a8f8dc9537704f0fa13/2f53ba53422bb54ce10000000a174cb4.html?locale=en-US |
| 확정 소요와 예정 소요 | 공장×품목×요구일시, 수량 | VDA 4984 납품 지시와 내부 확정 생산계획; 구분하여 저장 https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 |
| 출하·입고 예정 | 출하 ID/컨테이너×품목×ETA, 수량, 신뢰 분류 | ASN/DESADV와 TMS; 이미 운송 중인지 구분 https://www.vda.de/en/news/publications/publication/vda-4987---despatch-advice-with-edi-v3.1-2023-06--replaces-vda-4913- |
| 물리 가용·승인·권한 | 컨테이너, Boolean/unknown, 거절 사유 | Portbase 상태와 터미널 확인 https://support.portbase.com/hc/en-gb/articles/32493593538450-Implementing-the-Cargo-Controller-Import-API |
| 위치·체류·예측 반출 가능 시각 | 컨테이너×야드 블록, 시각·TEU | DCSA/TOS 및 예약 https://dcsa.org/standards/track-and-trace |
| 도크·게이트·장비·차량 가용 | 슬롯×시설, 처리량/시간 및 자원 개수 | TOS/TMS/도크 캘린더 https://www2.apmterminals.com/en/algeciras/e-tools/truck-appointment-system |
| 마지막 무료 일자 | 컨테이너×계약, 현지 날짜·통화 | 선사 인증 화면; 반출 가능과 비용은 별도 https://www.maersk.com/support/faqs/access-demurrage-and-detention-details |

실제 사건시각 event_time, 시스템에 도착한 observed_at, 계획 버전 및 예측값 생성시각을 구분한다. 의사결정 t는 observed_at <= t인 값만 읽는다. 미래 실현 수요·운송시간·실제 입고를 미리 아는 정책은 별도 oracle 상한으로만 허용한다. 정보 누락은 0이나 승인 true로 치환하지 않고 unknown으로 저장한다. Portbase API는 최신 상태 전체를 webhook으로 보내고 수신자가 앞선 상태와 비교하도록 안내한다. 따라서 원본 스냅샷과 상태 변화 기록을 모두 보존하는 것이 좋다. https://support.portbase.com/hc/en-gb/articles/32493593538450-Implementing-the-Cargo-Controller-Import-API

## 3. (b) 실제 표준·운영 지침이 지지하는 방법

### 3.1 자동차 실무: 정보 교환, 커버리지, 공급 부족 예외 관리

| 조직·연도·자료 | 확인된 범위 | TAKT에 옮길 사항 / 명시되지 않은 것 |
|---|---|---|
| AIAG/Odette, MMOG/LE v6, 자동차 공급망 자가평가 | 공급망 역량·개선, 위기관리·용량 계획 등. IATF 16949 목표와 정합 | 부족 사전경보, 대응 이력, 가용 용량 확인. 특정 반출 순서/시간 기준 not found. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline ; https://www.odette.org/mmog |
| Odette, LA03 v1.0 (2004-06) 및 LA05 v1.0 (2005-09), VMI/CMI | 계약된 최소·최대 재고를 활용한 보충 | 공장·품목별 min/max를 데이터로 두고 동일한 모든 공장 기준을 강제하지 않음. https://www.odette.org/resources/inventory-management |
| Odette, JM08 v2025 (2026-02 공개), INVRPT | 재고 변동·잔량 교환의 표준 메시지 | 품목 잔량 스냅샷·변동 이벤트. 실제 고객 재고 이력 공개는 아님. https://www.odette.org/resources/inventory-management |
| VDA 4984 v3.0 (2022-03), EDI 권고 | OEM과 공급업체 및 하위 공급업체의 납품계획 전달 | 소요 수량·요구 시각과 변경 버전. 미래 실현 수요와 다름. https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 |
| VDA 4987 v3.1 (2023-06, 페이지 공개 2023-07), EDI 권고 | DESADV 출하 사전 통지 | 예상 입고 및 운송 중 재고를 출하 단위로 추적. 실제 공장 입고와 구분. https://www.vda.de/en/news/publications/publication/vda-4987---despatch-advice-with-edi-v3.1-2023-06--replaces-vda-4913- |
| Odette/AIAG LK03 v2.01 (2020-05), 자동차 SCM KPI | 납품의 시간·수량 정확도 및 생산 차질 분리 | 물류 납품 KPI와 작업지시 정시율 및 공장 정지의 분리. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| ISO 28000:2022, 보안경영시스템 | 공급망 관련 보안 관리 요구사항 | 권한 없는 반출 방지라는 보안 원칙. 긴급도 공식은 아님. https://www.iso.org/standard/79612.html |
| DCSA, Track & Trace | 컨테이너 물류 이벤트 표준화 | 출하·하역·gate-out 실제 시각의 일관된 상태 모델. 부품 재고가 자동으로 연계되는 것은 아님. https://dcsa.org/standards/track-and-trace |

IEC, SEMI, ASTM, SAE, VDI에서 자동차 항만의 공장별 고갈시간 순 반출과 야드 점유의 결합 정책을 직접 규정한 공개 문서: **not found**. 비슷한 제목의 일반 안전·물류 규격을 이 질문의 성능 근거로 억지로 인용하지 않았다.

### 3.2 SAP의 coverage를 30초 해상도로 변환

SAP의 stock days' supply는 현재 공장 재고가 소요를 충족할 기간이며, receipt days' supply는 입고까지 반영한다. 계획 입고 중 확실한 범주만 포함하거나 범위를 넓힐 수 있다. SAP는 재고 부족 경보 기준을 제품별로 설정할 수 있고, 긴급도 판단의 예로 1일 미만 커버리지와 계획 리드타임보다 짧은 입고 포함 커버리지를 설명한다. 이것은 SAP 문서의 예시이지 OEM 산업 공통 기준이 아니다. SAP, *Calculation of Days' Supply* 및 *Stock Days' Supply and Receipt Days' Supply*: https://help.sap.com/docs/PRODUCT_ID/0bad972d62de4005822fdcbce98f8748/97484d507008937de10000000a44176d.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/fe39e10a9a864a8f8dc9537704f0fa13/2f53ba53422bb54ce10000000a174cb4.html?locale=en-US

아래 식은 SAP의 업무 정의를 TAKT 이벤트에 적용한 자체 모델이며, SAP 제품 내부 코드와 동일하다고 주장하지 않는다.

시점 t에서 향후 u틱의 확정 소요를 $d_{pi}(t+j|t)$ [개/틱], 현재 사용 가능한 재고를 $I_{pi}(t)$ [개], t에서 알고 있는 입고 이벤트를 $r^{(k)}_{pi}(t+j|t)$ [개/틱]라 한다. k는 0(현 재고만, 모든 r=0), 1(확정 입고만), 2(확정+기타 계획 입고)다. 이미 예약된 후보 c는 검토하는 분기에서 중복 계상하지 않는다. 재고에서 이미 차감된 예약은 소요에 다시 더하지 않는다.

$$
B^{(k)}_{pi}(u|t)=I_{pi}(t)+\sum_{j=1}^{u} r^{(k)}_{pi}(t+j|t)-\sum_{j=1}^{u}d_{pi}(t+j|t)
$$

$$
D^{(k)}_{pi}(t)=\inf\{u\ge 0:B^{(k)}_{pi}(u|t)<0\}.
$$

B는 **계획 충족 잔량**으로 음수가 가능하고 실제 물리 재고와 다르다. 동일 틱 입고-소비의 순서는 엔진의 이벤트 우선순위와 동일하게 계산하고, t의 미충족 배치가 이미 있으면 D=0으로 판정한다. 해당 품목 소요가 없으면 D=무한 또는 탐색창 내 미발생으로 별도 표시한다. 관측 종료 이후까지 부족하지 않을 때 정확한 무한으로 단정하지 않고 right-censored라고 표시한다. 상수 소비율 $v_{pi}>0$ [개/분]이고 예정 입고가 없으며 배치 양자화가 무시되는 경우에만 $D=I/v$ [분]이라는 간단한 근사가 성립한다.

공장별 생산 캘린더, 휴일, 모델 믹스 및 BOM을 사용할 수 있으면 working days 대신 30초 단위 실제 계획 소요를 사용한다. SAP Intraday Supply는 첫 부족일의 부분 충족을 반영한 지표도 제공한다. 이것은 틱 정밀도가 필요한 TAKT를 지지하는 기능적 사례다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e296651f454c4284ade361292c633d69/d7ae72ec7d98446b94ae3a7e01f62177.html?q=MFS&version=2022.000

**중요:** SAP의 days' supply를 달력일 24시간으로 일괄 환산하면 working days의 의미가 왜곡된다. 공장 A의 잔량 500개와 공장 B의 100개를 비교할 때 소비율·BOM·휴일이 다르면 어느 쪽이 더 긴급한지 수량만으로 알 수 없다. 확정 입고와 계획 입고의 격차도 별도 경보가 되어야 한다.

### 3.3 공급 부족 시 배분과 수동 대응의 증거

Continental의 공개 공급망 조건 문서 GSCC v14는 예측되는 자재 부족에 대해 대응 및 사전 통지, 여러 Continental 사업장이 관련된 경우 가용량 배분을 조정하는 책임자와 도구, 긴급 배송의 운송 상세 가시화를 요구하는 문서다. 공개 검색 발췌 범위에서 확인했으며 PDF 세부 조항은 독립 원문 이미지 확인을 하지 못했다. 출처: Continental, *Global Supply Chain Conditions*, template v14, §8, https://extra-na.continental-corporation.com/apportal/docs/auto/log_gen/gscc-v14.pdf

즉 자동차 현장의 배분은 모든 발송 가능 물량을 일률적으로 먼저 보내는 문제라기보다, 자재 가용성과 고객 사업장 영향을 확인하고 예외 대응을 하는 문제다. 다만 Continental 또는 BMW의 우선순위 점수식·부족시간 가중치 및 항만 운영자에 대한 구속력은 **not found**.

BMW의 사례에서 주목할 점은 공장별 부품 소비 추적과 핵심 부품의 공급 이전 시 생산 영향을 검토한다는 것이다. 이로부터 TAKT에는 단순 고갈 순위뿐 아니라 **배치 시작 가능 여부를 검사하는 교정 항목**을 넣는 것을 권고한다. 단일 부품을 배송하더라도 다른 필수 부품이 부족하면 배치는 시작하지 못하기 때문이다(프로젝트 모델 전제). 출처: Ludwig, 2023, *Automotive Logistics*, https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032

## 4. (b) 항만의 반출 제약 및 결합 규칙

### 4.1 자격·시간 슬롯과 실행 가능성

Portbase는 컨테이너 존재 여부, 세관, 수입 서류, 터미널 상태의 네 가지 pickup 검사 및 거절 사유와 plannedVisit 정보를 안내한다. APM Terminals Algeciras의 공식 예약 FAQ 발췌에도 운송사·터미널·세관 hold 또는 미하역 상태에서 예약이 불가능하다는 조건이 있다. https://support.portbase.com/hc/en-gb/articles/32493593538450-Implementing-the-Cargo-Controller-Import-API ; https://www2.apmterminals.com/en/algeciras/e-tools/truck-appointment-system

내부 제안:

$$
E_{cvs}(t)=P_c(t)C_c(t)M_c(t)T_c(t)A_{cv}(t)F_{vs}(t)R_{cp}(s),
\quad x_{cvs}(t)\le E_{cvs}(t).
$$

각 0/1 항은 c 컨테이너의 물리 존재 P, 세관 C, 수입 서류 M, 터미널 및 상업 release T, 지정 운송자 권한 A, 차량/장비·법규 충족 F, 목적지 수령 가능 R을 뜻한다. unknown은 확정 반출에서 0으로 다루되 결측과 명시적 거절을 별도 기록한다. 미래 예약이 가능한 항만이라면 물리적 게이트 반출에 대한 E와 사전 슬롯 예약에 대한 E를 별도로 정의한다.

$$
\sum_{v,s} x_{cvs}\le1,\quad
\sum_{c,v}x_{cvs}\le K_s,\quad
\sum_{c,s:\tau\in J_{cvs}}x_{cvs}\le1\quad(\forall v,\tau).
$$

K_s는 슬롯 s에서 남은 반출 서비스 수 [컨테이너/슬롯], J는 차량의 점유 시간 구간(적재·이동·하역·다음 가용까지)이다. 실제 multi-stop 차량에서는 마지막 제약을 tour별 차량 점유로 바꾼다. 차량 중량·부피·장비 호환성과 공장 receiving window도 동일 제약에서 검사한다. 공장 재고가 최대치에 가까우면 도착 예정 시점의 저장 용량을 확인한다. 한 슬롯에서 여러 후보를 고를 때 먼저 선택한 차량·도크·입고 예약을 후속 후보에 즉시 반영한다.

EU 판에는 Regulation (EC) No 561/2006의 실제 적용 범위에서 운전시간 및 휴식 제약을 지켜야 한다. 4.5시간 운전 이후 45분 휴식(예외 및 분할 규정 존재), 일일 운전 기본 9시간 및 제한된 10시간 연장, 주 56시간/2주 90시간 등의 조항이 있다. 출처: European Parliament and Council, 2006, EUR-Lex consolidated 2024-12-31, Art. 6–8: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 . 30초 틱에서는 기본 4.5시간=540틱, 45분=90틱, 9시간=1,080틱이다. 이는 단위 변환이지 전 규정의 구현 검증 결과가 아니다. 미국·일본·한국 판에 동일 EU 규칙을 자동 이전하지 않는다.

### 4.2 야드의 정적 저장량과 동적 처리량은 다른 수치다

World Bank, 2026, *Container Terminal Performance Improvement Guide: Improving Spatial and Operating Efficiency at Container Terminals*, Chapter 4, Fig. 15–16 및 Table 6은 터미널 용량을 선석·크레인·야드·장비·인력·게이트의 병목으로 보고, 야드 설계 및 체류시간의 관계를 예시로 제시한다. https://documents1.worldbank.org/curated/en/099103026152033883/pdf/P509479-2ec7a9c5-9ed5-4252-ab11-a2f60747db87.pdf

가이드 Fig.16의 예제 숫자와 일치하도록 괄호를 명확히 한 동적 연간 야드 용량 근사는 다음과 같다.

$$
Q_Y=\frac{G h e\cdot365}{\bar d\,f}.
$$

G: 20ft 환산 ground slot 수 [TEU/단층]; h: 운영 적층 높이 [층]; e: operational stacking efficiency [무차원]; d-bar: 평균 체류 [일]; f: 피크 보정 [무차원]. Q_Y: 연간 처리 가능 규모 [TEU/년], 순간 최대 점유 [TEU]와 다르다. 수치 예시는 G=2,600, h=5, e=0.85, d-bar=5.25일, f=1.25, Q_Y 약 614,590 TEU/년이다. 이는 가이드의 가상 설계 예시이지 특정 터미널의 실측값이 아니다. 해당 PDF 화면 재검증은 실패했으므로 도표 텍스트 추출 기준이다.

TAKT의 이벤트 계측은 별도 보존식이 필요하다. b는 야드 블록, c의 점유 환산량은 $a_c$ [TEU 또는 명시된 동일 슬롯 단위]다.

$$
Y_b(t+1)=Y_b(t)+A_b(t)-G_b(t)+M_b^{in}(t)-M_b^{out}(t),
\qquad U_b(t)=Y_b(t)/K_b^{op}(t).
$$

A는 실제 외부 반입, G는 실제 경계 이탈, M은 내부 이동(각각 TEU/틱), K^op는 운영상 사용 가능한 정적 공간 [TEU]. 전체 야드에서는 내부 이동이 상쇄된다. 예약만으로 G를 증가시키지 않는다. 20ft와 40ft 혼재 시 컨테이너 개수와 TEU 점유를 함께 기록하고 TEU 기준에서 호환 불가 블록, 위험물·리퍼 위치 등 실제 제약을 따로 관리한다. 정적 최대 $K_b^{phys}$와 혼잡 관리용 운영 한계 $K_b^{op}$를 분리하고 $K_b^{op}\le K_b^{phys}$로 둔다. 이 구분은 위 가이드의 정적/동적 용량 및 운영 제약 설명을 우리 모델로 재정의한 것이며 특정 항만이 이 수식을 그대로 쓴다는 증거는 없다.

$$
Y_b(t)\le K_b^{phys}(t).
$$

물리 한계를 넘으면 버퍼/하역 보류/게이트 앞 대기로 상태를 전환하고 소실시키지 않는다. 운영 한계 초과는 overflow KPI로 기록한다. 단순한 임계율 하나로 장비 접근성, rehandle, 게이트 처리능력을 대체하지 않는다. 전체 평균 점유가 낮아도 특정 블록이 막히는지 확인한다.

### 4.3 리드타임: 예약 시점에서 공장 사용 가능까지

$$
\widehat L_{cvs}=\widehat W_{slot}+\widehat W_{yard}+\widehat T_{retrieve}+\widehat T_{gate}+\widehat T_{road}+\widehat T_{rest}+\widehat W_{dock}+\widehat T_{unload}+\widehat T_{quality}.
$$

모든 항은 분 또는 틱 중 한 단위로 통일한다. 이미 차량이 움직이고 있거나 예약이 시작되었다면 남은 시간만을 사용한다. W_slot은 현재에서 예약 서비스 가능까지; W_yard 및 T_retrieve는 서비스 대기·적재, T_gate는 통제구역 이탈까지, T_road와 T_rest는 이동·휴식, W_dock/T_unload/T_quality는 수령·가용화이다. 시뮬레이터가 품질검수 지연을 생략한다면 T_quality=0을 **모델 가정**으로 밝히고 실측값이라고 하지 않는다. 여러 과정이 겹치는 경우 이 합산식 대신 이벤트의 실제 critical path를 사용한다.

리드타임 분포를 직접 수집한다면 $L_c=t_{usable}-t_{commit}$, $W_c=t_{gateout}-t_{discharge}$, $L^{road+receiving}=t_{usable}-t_{gateout}$를 분 단위로 별도 측정한다. 항만 체류 평균을 모든 차량의 주행시간에 더하는 오류를 피한다.

Greer 사례처럼 rail cutoff가 시간표에 종속되는 경우에는 다음 가능한 출발/도착 시각을 조회하는 함수가 상수 리드타임보다 적절하다. 예를 들어 SC Ports가 공표한 Charleston 월요일 13시 cutoff→Greer 화요일 08시 availability는 일정표상 19시간이며, 토요일 12시 cutoff→월요일 12시는 48시간이다. 실제 선박 하역에서 공장 사용 가능까지의 시간이 아니고 지정 철도 서비스에만 적용된다. https://scspa.com/facilities/inland-port-greer/

### 4.4 권고 정책: 부족 예방 + 야드 위험 + 계약기한

다음은 **산업 표준이 아닌 재현 가능한 제안**이다. 원문의 slack 정책에 실무적 실행 조건과 예외 관리가 추가된다.

1. 현재 상태에서 E=1인 후보만 실행 가능 집합으로 만든다. 예약 불가능·서류 미완비·권한 오류는 별도 예외 대기열에 남긴다.
2. 각 품목의 D^(0), D^(1), D^(2)를 계산하고 D^(1)을 기본 긴급도에, D^(0)/D^(2)를 민감도·경보에 사용한다. 컨테이너의 공급분이 실제 부족 품목을 해소하는지 확인한다.
3. 후보 도착까지의 여유시간 $S_{cvs}=0.5D^{(1)}_{pc}-\widehat L_{cvs}$ [분]를 계산한다. 여기서 D_pc는 컨테이너에 포함된 실제 필요한 품목 중 가장 이른 부족까지의 틱이다. 소요 없는 품목은 제외한다. 아직 다른 필수 부품이 부족해 배치를 못 열면 해당 공급의 단독 효과가 작아질 수 있으므로 배치 검사 또는 묶음 후보 평가를 추가한다.
4. 안전시간 m_pi [분]을 설정한 경우 $S'_{cvs}=S_{cvs}-m_{pi}$로 사용한다. m은 학습 판 또는 실제 오차 로그에 의해 결정하고 held-out을 보기 전에 고정한다. 표준 안전시간 수치: not found.
5. 현재까지 예약된 반출·반입의 예측으로 $\widehat Y_b(t+u|t)$와 운영 한계 초과 가능성을 계산한다. 계획된 게이트 이탈 전까지 공간이 비지 않는다는 사실을 반영한다.
6. 계약상 마지막 무료 일자(LFD)와 현재 예상 반출 시각을 비교한다. 임박 비용은 수량 고갈과 별도 신호다. 위험도나 시간 제약을 이유로 hold를 무시하지 않는다.
7. 슬롯과 차량이 남을 때 우선순위를 다시 계산한다. 모든 배치 효과가 작고 반출이 공장 저장·운송 능력을 낭비하면 hold도 가능하다. 단, 야드 위험 또는 무료기간 만료를 같은 판단에 반영한다.

좀 더 명시적인 스코어를 원하면 짧은 예측창 H_r에서 다음을 계산한다.

$$
V_{cvs}=\Delta DWSM_{cvs}+\lambda_Y\Delta O^{area}_{cvs}+\lambda_F\Delta F_{cvs}-\lambda_T\Delta T_{cvs}.
$$

각 delta는 hold 대비 release의 예방한 부족 가중분, 예방한 초과 TEU·분, 예방한 계약 요금, 추가 차량 점유분이다. lambda_Y [가중분/(TEU·분)], lambda_F [가중분/통화], lambda_T [가중분/차량분]을 맞춘다. 비용으로 비교하려면 모두 통화 단위로 변환해 별도 목적함수로 사용해야 한다. 계수 및 최적 예측창·스코어는 **not found**. 처음부터 임의의 큰 가중치로 부족보다 항만을 우선하지 말고, 물리 제약을 만족한 후보 내에서 shortage slack과 예상 운영 한계 위반을 함께 기록한 뒤 사전 지정된 정책을 비교한다.

실무와 학술의 차이: 계획상 최적 해를 내더라도 권한, 변경 가능한 예약, 수령 도크, 계약상 목적지 등이 허용하지 않으면 실행 불가다. 또한 현장 담당자는 경보와 대응계획을 사용하며, 모든 공급을 항상 최적화하는 것으로 확인되지 않았다. 해당 구현의 지지 근거: SAP 커버리지 https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/fe39e10a9a864a8f8dc9537704f0fa13/2f53ba53422bb54ce10000000a174cb4.html?locale=en-US ; Portbase https://support.portbase.com/hc/en-gb/articles/32493593538450-Implementing-the-Cargo-Controller-Import-API ; BMW 사례 https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032

### 4.5 Demurrage와 detention은 별도 장부

Maersk 미국 수입 안내는 허용 무료기간 종료 후 터미널·CY 체류에 따른 demurrage와 선사 장비 사용에 따른 detention을 구별한다. Greer 등 내륙항의 요율 적용에 대한 설명도 있다. 인증된 당사자가 B/L에 따른 free days, last free date 및 픽업·반납 장소를 조회할 수 있다. https://www.maersk.com/local-information/north-america/united-states-of-america/import ; https://www.maersk.com/support/faqs/access-demurrage-and-detention-details

$C_{dem,c}=\sum_{j\in\mathcal D_c}r_{dem,c}(j)$, $C_{det,c}=\sum_{j\in\mathcal E_c}r_{det,c}(j)$, 여기서 요율은 계약의 적용 일자별 통화/컨테이너/일, 집합은 무료기간과 지역 영업일 규칙을 적용한 실제 청구 대상 날짜다. 시뮬레이터 비용 단위가 통화가 아니라면 변환율을 정하지 않고 별도 현장 계측으로 둔다. 비용 예측과 실제 계약 청구는 분리한다. 요율 적용 기간·화물 종류·지역·계약이 맞지 않는 숫자를 공통 penalty로 쓰지 않는다. 구체적인 자동차 OEM별 계약 요율 및 demurrage 예산: **not found**. 기존 장부에는 사용자가 명시한 정지, 지각, 차량비, 재고비가 있으므로 이번 정책 실험에서 일방적으로 추가하지 않고 별도 진단비로 먼저 보고한다.

## 5. (c) 현장 수치와 이전 조건

### 5.1 BMW Spartanburg와 Greer: 생산 쪽과 항만 쪽을 구분한 자료

SC Ports 공식 발표(2022-11-18)는 BMW Manufacturing을 2013년 개장한 Greer 내륙항의 첫 고객으로 명시한다. 이 연결은 사례 선택을 정당화하지만 특정 BMW 컨테이너와 특정 생산 주문을 연결하는 키는 공개되지 않았다. 2026년 SC Ports 발표와 시설 안내는 철도 운행 및 야드 운영 조건을 보고한다. https://scspa.com/news/sc-ports-drives-economic-growth-in-the-upstate/ ; https://scspa.com/news/inland-port-greer-is-proven-model-for-short-haul-intermodal/ ; https://scspa.com/facilities/inland-port-greer/

| 수치 | 관측 단위·분모 및 조건 | TAKT 이전 판단 | 원출처 |
|---|---|---|---|
| 약 3시간 | BMW Spartanburg 근거리 JIS 공급의 공장 내 재고 커버리지, 부품군별 실제 재고·소비 기반. 공급업체 약 50km 이내 사례 | 360틱 환산은 가능. 원양 수입부품이나 다른 공장 목표 재고로 직접 이전 금지 | Christopher Ludwig, 2023, *Automotive Logistics*, https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| 3–8시간 | 특정 부품 call-off에서 line-side 공급까지의 시간 범위, 같은 JIS 사례 | 360–960틱. 항만 반출 리드타임이 아님 | 같은 인터뷰 https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| 약 18시간 | 순서 공급 부품의 평균 end-to-end 커버리지 목표; 공급업체·운송 재고 포함 | 물리적 공장 재고와 동일하지 않으므로 위치별로 따로 계상 | 같은 인터뷰 https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| 최대 약 1일분 | JIT 공급의 일일 반입 규모 사례; 트레일러 야드·운송 중 재고 가시화 | 공장 저장 및 도크까지의 분리 상태; SKU별 일일 소요 확인 없이 절대 수량 환산 금지 | 같은 인터뷰 https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| 주 6일 철도, 게이트 24/7 | Charleston–Greer 지정 overnight 철도와 Greer 반입/반출 게이트 | 시간표·주말 제약, 게이트와 철도 캘린더 분리. 트럭 전용 판에 철도 시간을 강제하지 않음 | SC Ports, 시설 안내 https://scspa.com/facilities/inland-port-greer/ |
| 약 11분 turn time | Greer, 2026-04-28 항만 당국 발표; 세부 표본·분포·시계 시작점 not found | 짧은 게이트 서비스 실무 사례; 22틱은 단위 변환일 뿐, 확정 서비스시간 또는 공장 수령까지 시간 아님 | SC Ports, 2026, https://scspa.com/news/inland-port-greer-is-proven-model-for-short-haul-intermodal/ |
| 약 20만 rail moves (2025), 연 30만 rail lift capacity (확장 후), 야드 cargo capacity 50% 증가 | Greer 전체 고객의 연간 처리·설비 용량; BMW 전용 물량 아님 | 설비 확장과 저장/처리 규모 차이를 설명. 순간 야드 저장 TEU 또는 특정 시간 슬롯 수로 나누어 직접 환산 불가 | SC Ports, 2026, https://scspa.com/news/inland-port-greer-is-proven-model-for-short-haul-intermodal/ |

BMW 관련 수치는 2023년 산업 매체의 자재통제 책임자 인터뷰 기반이며, 표본 규모·부품별 분포 및 이후 변경은 확인되지 않았다. 수입 해상항과 직접 연결된 단일 배차 알고리즘의 효과가 아니라 local JIS/JIT와 global allocation을 설명하는 사례로만 사용한다. Greer의 성과도 운영기관 자기보고로 인과 비교군이 없다.

### 5.2 다른 항만 및 ERP·예약의 숫자

| 수치 | 원래 분모·조건 | 이전 조건 / 금지 | 출처 |
|---|---|---|---|
| 트럭 2.60일(2026-05), 2.59일(2026-04), 2.95일(2025-05) | San Pedro Bay 해상터미널의 local truck-bound cargo 평균 체류; 월별 집계 | 2.59–2.95일은 세 관측 월의 평균 범위이지 개별 분포나 보장값 아님 | Natasha Villa, 2026-06-18, PMSA, https://www.pmsaship.com/maritime-insights-blog/san-pedro-bay-ports-container-dwell-times-for-may-2026 |
| 철도 5.16일(2026-05), 5.06일(2026-04), 4.70일(2025-05) | 동일 출처의 rail-destined cargo 평균 체류 | truck dwell과 혼합 금지; 철도 지연 스트레스의 규모 참고 | PMSA, 같은 자료 https://www.pmsaship.com/maritime-insights-blog/san-pedro-bay-ports-container-dwell-times-for-may-2026 |
| 남은 슬롯 0–10% 빨강, 11–75% 주황, 76–100% 초록 | APM Algeciras 예약 화면의 해당 시간 슬롯 서비스 잔여량 비율 | 표시 분모가 슬롯 수용량이지 야드 점유나 선박 처리량이 아님; 해당 터미널 UI 문서 발췌 | APM Terminals, https://www2.apmterminals.com/en/algeciras/e-tools/truck-appointment-system |
| 커버리지 1일 미만 | SAP 예시의 생산용 원자재 부족 위험 경보 | 산업 표준 임계값 아님; 공장별 캘린더·리드타임 적용 | SAP, https://help.sap.com/docs/PRODUCT_ID/0bad972d62de4005822fdcbce98f8748/97484d507008937de10000000a44176d.html |
| 175–300 ground slots/ha, 운영 적층 효율 0.70–0.85 | World Bank 가이드의 RS/SC/ASC/RTG 운영 방식별 설계 가정; RTG 예시 포함 | 장비·토지·운영 구역이 유사할 때 용량 계산의 민감도. e=0.85는 보편 85% 점유 상한이 아님 | World Bank, 2026, Ch.4 Fig.16/Table 6, https://documents1.worldbank.org/curated/en/099103026152033883/pdf/P509479-2ec7a9c5-9ed5-4252-ab11-a2f60747db87.pdf |
| 연간 게이트 1개 레인당 처리량 예시 40 또는 80 moves/시간 (90초 또는 45초/건) | 위 가이드의 가상 in/out gate 처리시간 계산; 연간 수치가 아니라 시간당 서비스율 | 3틱 또는 1.5틱/건. 실제 장비 사이클과 틱 양자화 차이 확인 필요 | World Bank, 2026, Fig.16, 위 URL https://documents1.worldbank.org/curated/en/099103026152033883/pdf/P509479-2ec7a9c5-9ed5-4252-ab11-a2f60747db87.pdf |

마지막 행의 처리율은 시간당·레인당이며 연간 throughput과 혼동해서는 안 된다. 45초가 1.5틱이면 매번 2틱으로 반올림하는 대신 event time을 고해상도로 보존하거나, 명시적인 양자화 모델을 적용해 평균 서비스율을 점검한다.

다음 수치는 공개 원자료에서 **not found**: (i) Leipzig/Regensburg, Mlada Boleslav, Mikawa, Asan의 자동차 공장별 해상 컨테이너 재고 고갈 커버리지 분포, (ii) 각 사업장의 항만 yard block별 운영 점유 경보 및 실제 capacity, (iii) 반출 우선순위 변경 전후 같은 조건에서의 line-stop·OTIF·overflow 효과, (iv) 각 OEM의 긴급 선적 비용이나 품목별 재고 부족 금액 계수, (v) 공장별 예약시간과 실제 사용 가능 입고의 연결 분포, (vi) 국제적으로 통용되는 고갈 여유시간 경보 임계값. 따라서 모델 입력에는 직접 측정/판 설정/합성 스트레스의 세 종류 라벨을 붙이고 섞지 않는다.

## 6. (d) 공개 검증 자료 — 항만과 공장 이력의 교집합은 없다

요구한 공개 검증 자료의 엄격한 조건은 컨테이너 ID, 항만 점유·반출 시각, 실제 목적지·품목·수량, 같은 기간의 공장 사용 가능 재고와 생산 소요, 정책 결정 당시 가용 정보까지 연결할 수 있는 것이다. 일반 웹 검색에서 이 조건을 충족하는 실제 자동차 공급망 공개 자료는 **not found**. 이는 자료가 세상에 없다는 단정이 아니며, 조사 범위의 결론이다.

| 자료/발행자 | 시간 및 관측 단위 | 접근 조건 | 검증 가능한 범위와 부족한 필드 |
|---|---|---|---|
| Port of Los Angeles Cargo Operations Dashboard | 2021년까지 소급 가능한 일부 시계열, 영업일 업데이트, import dwell 구간(0–4, 5–8, 9+일), 빈 컨테이너, 트럭 활동 | 공개 웹 서비스; 일부 데이터는 무료 등록 필요. 원자료 재배포·API 전체 접근 권한 not found | 항만 집계·분포 경향 검증. 개별 공장 BOM·재고 없음. https://portoflosangeles.org/business/operations?trk=public_post_comment-text |
| Port Optimizer Control Tower (LA) | 포트 단위 실제/과거 화물 추세, truck/rail dwell, turn time, 3주 전망 | 무료 가입 안내. 개별 화물 및 API 권한, 공개 다운로드 데이터셋 라이선스는 not found; 로그인 실행 안 함 | 예상 유입/게이트 계측 구조. 목적지 공장 실재고와 연결 불가. https://tower.portoptimizer.com/ |
| PMSA San Pedro Bay Monthly Dwell | 월 단위 평균 truck/rail inbound laden dwell | 공개 기사 및 집계 차트; 명시적 오픈 데이터 라이선스 not found | 체류시간 규모 및 월별 변화. 원시 yard/plant event, overflow 횟수 없음. https://www.pmsaship.com/dwell-times-main |
| SC Ports Inland Port Greer | 시설 시간표·장비·연간 rail lift 규모 | 공개 운영 안내 및 보도자료. 화물별 Go!Port 조회의 권한·재배포 라이선스 not found | 스케줄 현실성. BMW 재고의 동일 시각 기록 없음. https://scspa.com/facilities/inland-port-greer/ ; https://scspa.com/news/inland-port-greer-is-proven-model-for-short-haul-intermodal/ |
| BMW Spartanburg, Ludwig 2023 인터뷰 | 부품군 JIS/JIT 커버리지와 운영 구조, 일부 평균·범위 | 공개 산업 기사, 기사 저작권 적용. 원시 이벤트·재고 접근 not found | 공장 커버리지의 조건부 현실성. 동일 시각의 Greer container ID 및 실제 입고·소비 기록 없음. https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| Portbase Cargo Controller Import API 문서 | 컨테이너×B/L×상태 업데이트, planned/actual visit 필드 | 문서는 공개, 운영 추적은 B/L·컨테이너 식별 및 서비스 권한/유료 거래 관련. 공개 학습 데이터가 아님 | 이벤트·hold·수령 상태의 스키마 설계. 공장 재고 미제공. https://support.portbase.com/hc/en-gb/articles/32493593538450-Implementing-the-Cargo-Controller-Import-API |
| Odette INVRPT / VDA 4984·4987 / DCSA T&T | 데이터 교환 규격 | 공개 소개·다운로드/등록 또는 별도 조건. 실거래 데이터 공개와는 다름 | 데이터 조인 구조 및 상호운용성 검증. 실제 동일 delivery window 이력 없음. https://www.odette.org/resources/inventory-management ; https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 ; https://www.vda.de/en/news/publications/publication/vda-4987---despatch-advice-with-edi-v3.1-2023-06--replaces-vda-4913- ; https://dcsa.org/standards/track-and-trace |

따라서 공장 쪽 인터뷰와 항만 쪽 발표를 조합해 동기화된 실제 데이터셋인 것처럼 간주하면 안 된다. 기존 webgpt.md의 학술 벤치마크는 이미 조사되어 중복 열거하지 않는다. 이번 보고서의 실무 자료는 **부분 현실성 검증 및 데이터 계약의 참고**로만 사용한다.

### 6.1 향후 익명화 자료를 확보한다면

실제 업체와 협력할 때 최소 다음 테이블을 확보하도록 제안한다.

| 테이블 | 기본키와 필수 컬럼 |
|---|---|
| container_events | container_token, facility_token, event_type, event_time, observed_at, block_id, size_teu, reason_code |
| cargo_manifest | container_token, delivery_token, plant_token, item_token, quantity, unit |
| plant_stock_events | plant_token, item_token, event_time, observed_at, delta, stock_after, reason, delivery_token(입고 시) |
| plant_demand | plant_token, order_token, item_token, scheduled_due, required_qty, version_time, BOM_version |
| appointments | slot_token, facility_token, start, end, capacity, reserved, cancelled, truck_token, container_token, observed_at |
| decisions | run/decision_id, t, eligible_set, stock_snapshot_id, lead_estimate, predicted_yard, chosen_action, reason, policy_version |

컨테이너 번호와 B/L, 업체·차량의 실명은 가명화하고 시간 동기화와 연결 가능한 키만 남긴다. 거래 계약의 접근 및 사용·재배포 허가를 확보한다. 부분 입고를 하나로 합치지 않고 이벤트 수량 보존을 검사한다. 실제 공장 소비 시 로트 추적이 없는 TAKT에서는 manifest의 입고 연결까지만 보증하며 특정 컨테이너가 특정 완성품에 소비되었다고 추정하지 않는다. 필요한 표준 구조는 Portbase 및 Odette 메시지에 근거하지만 이 스키마 자체는 내부 제안이다. https://support.portbase.com/hc/en-gb/articles/32493593538450-Implementing-the-Cargo-Controller-Import-API ; https://www.odette.org/resources/inventory-management

## 7. (e) 재현 가능한 비교: overflow 및 demand-weighted shortage minutes

### 7.1 KPI 계약

Odette/AIAG, LK03 v2.01, §2.1 및 §2.4, Fig.4(2020)은 납품 정확도를 요구 수량과 납기 조건에 연결하며 생산 차질로 생산계획 수정, 미완성 단위, 자재 부족 생산 중단을 다룬다. 즉 실제 물류 납품과 생산 결과를 구별해야 한다. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

우리의 OTIF는 사용자가 정의한 작업지시 종료 정시율로 유지하되, 공급업체 납품 정확도와 동일한 KPI라고 주장하지 않는다.

$$
OTIF_{WO}=\frac{\#\{o:0\le d_o<H,\ o\text{ closed by }d_o\}}{\#\{o:0\le d_o<H\}}.
$$

d_o는 작업지시 납기 틱, H는 종료 틱. 분모 0은 NA로 처리하고 정확한 포함 경계는 기존 구현과 동일하도록 고정한다. 물류 KPI를 추가할 때는 계약상 측정 지점과 약속 수량·시간 허용창을 별도 선언하고, 작업지시의 완료와 공급자 납품을 혼동하지 않는다.

**야드 overflow (내부 정의).** 시간 간격 Δ=0.5분, 고정 운영 한계 K^op_b를 사용하는 블록별 점유 Y_b(n) [TEU], 초기 상태 Y_b(-1) 기록. 시간 변동 한계이면 모든 식의 K를 K_b(n)로 바꾸고 직전 한계 또한 K_b(n−1)로 비교한다.

$$
E_b=\sum_{n=0}^{H-1}\mathbf 1[Y_b(n)>K_b^{op}\land Y_b(n-1)\le K_b^{op}].
$$

$$
M_b=\Delta\sum_{n=0}^{H-1}\mathbf 1[Y_b(n)>K_b^{op}],
\qquad A_b=\Delta\sum_{n=0}^{H-1}\max(0,Y_b(n)-K_b^{op}).
$$

E_b는 운영 한계로의 신규 진입 횟수 [건], M_b는 초과 지속분 [분], A_b는 초과량 적분 [TEU·분]. 시작부터 초과한 경우 별도 initial_overflow로 기록하고 초기 사건을 임의로 새로 만들지 않는다. 각 블록 합계와 전체 야드 기준을 모두 보고한다. 같은 시점 다중 블록 초과는 sum(E_b)와 any-block overflow에서 의미가 다르다. 물리 한계 위반은 guardrail이고, 아예 초과를 허용하지 않는 모델이면 gate/선박/외부 버퍼 입장 거절 횟수와 대기분이 필수 대체 지표다. 자료 근거의 범위는 World Bank 가이드의 야드 utilization과 용량별 병목·체류 측정이며 위 초과 지표 공식 자체의 표준화 근거는 **not found**. https://documents1.worldbank.org/curated/en/099103026152033883/pdf/P509479-2ec7a9c5-9ed5-4252-ab11-a2f60747db87.pdf

**수요가중 자재부족분(DWSM, 내부 정의).** 공장/생산라인 p의 사전 계획된 목표 생산률을 $v_p(n)$ [완제품/분], 비교 기준률을 고정 $v_*>0$ [완제품/분]로 둔다. $w_p(n)=v_p(n)/v_*$는 무차원 수요 가중치이다. 품종별 수량이 비교 불가능하면 명시된 공통 등가 생산단위(또는 사전 합의된 무차원 사업 중요도)를 사용하고 결과를 가중치별로 분리한다. 실현 생산량이나 정책에 따라 누적된 backlog를 가중치로 사용하면 멈춘 생산라인의 가중치가 작아지거나 밀린 주문에 반복 가중을 줄 수 있어 금지한다.

$B_p(n)=1$인 경우: 실제 수요/작업 대기 및 생산 가능 상태(라인이 새 배치를 시작할 수 있음)는 충족하나 필수 BOM 자재가 부족하여 시작하지 못한 틱. 라인이 원래 정지·정비 중이거나 다른 배치 생산 중인 틱은 별도 원인으로 기록한다. 복수 품목 부족이어도 라인당 같은 틱은 한 번만 센다.

$$
DWSM=\Delta\sum_{p,n}w_p(n)B_p(n)\quad[\text{가중분}],
\qquad SM=\Delta\sum_{p,n}B_p(n)\quad[\text{라인·분}].
$$

$$
DWSR=\frac{DWSM}{\Delta\sum_{p,n}w_p(n)\mathbf 1[\text{외생 계획상 생산시간}]}.
$$

DWSR은 무차원, 0–1 범위(분자 B도 동일 외생 계획 생산시간 범위로 제한)이며 분모 0이면 NA다. 야간 미계획 생산이나 정책으로 변경된 생산계획이 있다면 원래 계획 기준과 실제 운영 기준을 따로 보고한다. 가중치를 v_p [완제품/분] 자체로 쓰면 합계는 등가 생산수량에 해당하며 가중분이라고 부르지 않는다. 이는 지표 차원의 명시적 정의다. 실물 손실수량과 같다는 주장은 하지 않는다. 표준 DWSM 공식·가중치: **not found**. Odette/AIAG의 생산 중단 업무 정의와 내부 30초 tick 모델을 연결한 제안이다. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

동시에 기존 총비용·정시율·차량 법규·작업 차단을 보존한다. 종료 시 미완료 지각 주문이 지각비를 아직 지불하지 않는 내부 장부 한계 때문에 $C_{late,open}(H)=\sum_{o\,open}\max(0,H-d_o)q_or_o$를 별도 진단한다. q_o는 주문량, r_o는 cost unit/(개·틱). 기존 장부의 승패 규칙을 임의 변경하지 않는다. 미완료 물량과 종료 야드 잔량·미도착 물량도 함께 보고한다. 지각·정지의 공식 비용과 별도의 DWSM을 이중으로 총비용에 더하지 않는다.

### 7.2 비교 팔과 사전 등록

| 팔 | 정책 | 무엇이 분리되는가 |
|---|---|---|
| A0 | 실제 현재 배차·반출 정책을 동결(기존 기준판) | 실제 제품 대비 증분 |
| A1 | 가능한 후보 중 ready 시각이 가장 오래된 순서(동률 container_id), 예약/권한/물리 제약 동일 | 단순 운영 기준 대조군; 모든 현장의 실제 정책이라는 주장은 아님 |
| A2 | 같은 실행 조건에서 현 재고 커버리지 D^(0) 가장 짧은 것 우선 | 공급 긴급도의 기여 |
| A3 | 확정 입고 D^(1), release-to-usable lead time 및 BOM 가능성, 예상 야드 초과 및 LFD 상태를 반영 | 이번 제안. 세부 가중치·예측창은 학습판에서 동결 |
| A4 (선택) | A3에서 BOM 평가만 제거 또는 yard 우선순위만 제거; 다른 조건 동일 | 두 요소의 독립 기여 및 상호작용 진단 |

A0가 이미 재고 인식 규칙을 쓰면 A1을 실제 기준판과 혼동하지 않는다. A0의 슬롯/권한 모델이 다르면 A0-legacy와 A0-constraint-aligned를 구분해 구조 차이와 정책 차이를 분리한다. 예외를 제외한 기본 물리 엔진, BOM, 수요, 선박/허브 유입, 초기재고, 차량 수, 법규, 도크 스케줄, 관측·수령 타이밍, 종료시간을 같게 한다. 평가에 사용할 seed 리스트 및 해시·정책 코드 커밋을 실행 전 기록한다. 난수는 가능하면 수요/컨테이너 서비스/차량 이동 등의 외생 과정과 안정적 ID 기준으로 분리해 서로 다른 행동 순서에 따른 난수 소비 밀림을 막는다.

**held-out 제안:** Leipzig/Regensburg, Mlada Boleslav, Mikawa, Asan에서 A3 파라미터와 결측 처리·동률규칙을 고정하고 Spartanburg 판을 held-out으로 지정한다. BMW/Greer 자료는 시나리오 현실성에 관한 외부 사전 정보로만 사용하고 Spartanburg 시험 결과를 보고 규칙을 조정하지 않는다. 실제 판에 Greer/항만 이벤트가 없으면 별도 가상 확장판 또는 허브 대체 경계라고 표시한다. 이때 실제 사업장 검증이라는 주장은 불가하다. 이후 모든 판 leave-one-board-out은 반복 조사로 진행할 수 있으나 첫 held-out 실패를 숨기지 않는다. 시드 수는 기존 내부 계약을 우선 적용하고 부족하면 독립 pilot으로 분산을 추정한 후 고정한다. 기존 연구처럼 15쌍을 사용할 수 있지만 충분한 검정력이라는 근거는 없으므로 신뢰구간을 같이 표시한다.

주 비교는 A3–A0 (실제품), 보조 A3–A1과 A3–A2 (메커니즘)이다. seed s의 $\delta_s^M=M_{A3,s}-M_{A0,s}$ 및 평균 $\overline\delta^M=n^{-1}\sum_s\delta_s^M$를 비용·DWSM·overflow 각 지표에 사용한다. 독립 seed쌍과 차이 평균에 t 구간을 쓰는 경우

$$
\overline\delta^M\pm t_{n-1,0.975}\frac{s_\delta}{\sqrt n}.
$$

희귀 overflow가 대다수 0이면 개별 쌍 및 동률·악화·개선 쌍수도 보고하고 정규성 가정이 맞지 않는 경우 사전 고정된 paired resampling을 보조로 사용한다. 실제 추정치는 실험 전 not found다. 이 통계 설계는 내부 실험 제안이며 일반 보고서의 학술 문헌을 반복하지 않는다.

### 7.3 손계산 가능 검산 케이스 (실측 아님)

아래 수치는 오직 구현 단위 테스트를 위한 **합성 입력**이다. 항만/공장의 실제 수치로 이전 금지. 한 야드, 두 공장, 각 컨테이너 1TEU, 운영 한계 2TEU, 물리 한계 3TEU. 초기 A/B 두 컨테이너가 ready, A가 먼저 ready였다. 예약 가능한 두 출발 결정 시각은 0분 및 60분이며 어느 후보든 결정 10분 뒤 gate-out, 40분 뒤 usable이다. 공장 A는 120분, B는 25분에 최초 부족; 두 컨테이너가 도착하면 각 부족이 즉시 해소되고 종료까지 충분하다. 다른 필수품목은 항상 가용, 가중치 w_A=1, w_B=2. 배경 컨테이너 C가 5분에 야드 진입하고 130분에 이미 확정된 별도 수단으로 반출되며 실험 대상 아님. 종료 180분, 두 공장 모두 외생 계획 생산시간 전체에 수요 있음. 경계는 반개구간 [0,180)이다.

| 지표 | A1 오래된 순 A→B | A3 고갈·리드타임 우선 B→A |
|---|---:|---:|
| 첫 gate-out / 두 번째 gate-out | 10 / 70분 | 10 / 70분 |
| A usable / B usable | 40 / 100분 | 100 / 40분 |
| A 자재 부족 | 0분 | 0분 |
| B 자재 부족 | 75분(150틱) | 15분(30틱) |
| DWSM | 150 가중분 | 30 가중분 |
| DWSR (분모 540 가중분) | 150/540 | 30/540 |
| 운영 한계 초과 | 1건, 5분, 5 TEU·분 | 1건, 5분, 5 TEU·분 |
| 물리 한계 초과 | 0 | 0 |

검산: t=5에 Y=3, t=10에 Y=2. 어느 컨테이너를 첫 번째로 빼든 야드 점유 경로는 동일하므로 부족만 개선된다. B의 최초 slack은 25−40=−15분, A는 120−40=80분이다. 이 장난감 사례의 120 가중분 차이는 외부 실증 효과가 아니다. 테스트에서는 예약 시점에 Y를 즉시 1 줄이면 초과 5분이 사라지는 오류를 잡아야 한다. C를 hard limit=2로 바꾼 별도 검산에서는 C의 진입 실패·대기를 기록하고 물리 위반을 허용하지 않는다. B의 승인 상태가 false인 대조에서는 A3도 B를 반출하지 못해야 한다. 또 B의 다른 BOM 필수품목이 100분까지 가용하지 않으면 B 컨테이너를 40분에 보내는 효과가 사라지는 반례를 넣는다. 이는 고갈 slack 단독이 항상 충분하지 않음을 검증한다.

### 7.4 스트레스, 반증 및 도입 판정

사전 고정 스트레스 축: (a) 동시에 다수 하역, (b) 단일 블록 접근 제한, (c) 세관/문서 지연과 정보 지연, (d) 슬롯 포화 및 공장 도크 대기, (e) 빠른 소모 공장과 느린 소모 공장, (f) 긴 리드타임이 짧은 커버리지보다 길어 이미 늦은 경우, (g) 보완 BOM 부품 부족, (h) hold/release 지연·예측 ETA 오차, (i) horizon 직전 주문 및 야드 잔류. 학습판의 실제 분포가 없으면 합성 입력임을 표시하고 스트레스 값 목록을 결과 전에 동결한다. 외부 수치를 제각각 끌어와 실제 분포로 합성하지 않는다.

**실패 및 무효 조건:**

- 물리 capacity, 승인, 중량, 도크 및 적용 법규를 위반하거나 예약을 중복 할당하는 경우는 즉시 무효.
- A3가 held-out에서 DWSM을 유의하게 줄이지 못하면 산업 도입 근거는 불충분. 차이 신뢰구간이 0을 걸치면 개선 입증 실패이지 반드시 해롭다는 증명은 아니다. 신뢰구간이 양의 영역이면 악화 증거다.
- yard overflow의 진입, 지속, 초과량 중 어느 하나가 사전 등록 허용 한계를 넘으면 DWSM이 개선되어도 도입하지 않는다. 초기 포화 또는 hard cap 때문에 overflow 0인 경우 차단·외부 대기 지표까지 검사한다.
- 기존 판정 계약의 상대 비용·OTIF·법규·차단 작업 기준을 통과하지 못하면 채택하지 않는다. 구체 허용 마진을 이 보고서에서 임의 확정하지 않는다. 안전한 최초 진단에서는 마진 0의 방향성과 paired CI를 표시하되 최종 판정은 기존 계약대로 한다.
- 종료 시 open-late 수량 증가, 야드나 도로에 재고를 밀어내는 효과가 개선으로 위장되면 실패로 판정한다. 부족시간이 줄어도 다른 공장만 손해 보는 경우 공장별 paired 차이 및 worst plant를 확인한다.
- A2와 A3의 결과가 거의 같으면 복잡한 현장 제약은 타당하더라도 추가 score가 주는 효과는 입증되지 않는다. 반대로 A3가 A1보다 좋더라도 A0보다 좋지 않으면 실제품 대체 근거는 없다.

요약 출력은 각 판·seed·팔에 대해 H, initial/end yard TEU, release/hold/blocked counts, overflow E/M/A, gate refusal/wait, DWSM/DWSR/SM, 공장별 부족 발생, OTIF 분자·분모, 총비용, 종료 open-late qty/cost, 법규 위반, 예상·실제 release-to-usable 오차 및 컴퓨팅 시간이다. 개선률의 분모가 0인 경우 절대 차이만 보고한다. 이 보고서는 프로토콜 및 검산만 작성한 것이고 TAKT 실제 실행·정량 개선 결과는 **not found**.

## 8. 현장과 학술의 간극 및 도입 순서

학술적 최적화 모델을 현장에 옮길 때 가장 큰 간극은 식 자체보다 행동 가능한 정보의 분해다. ERP의 계획 재고와 실물 재고, ASN과 검수 완료, 상업 release와 게이트 반출, yard capacity와 예약 서비스율, JIS의 line-side 커버리지와 원양 수입 전체 리드타임을 섞으면 우선순위가 잘못될 수 있다. 위 SAP, Portbase, DCSA, World Bank, BMW 사례는 각각 이 분해의 근거를 제공하지만, 모두 합친 단일 optimizer의 공개 성능을 제공하지 않는다.

권고 구현 순서:

- M1 계측만: 야드 실제 반입/반출, readiness/hold, 슬롯, 물류 lead time, D^(0/1/2), BOM 부족, 가용 재고 변동과 종료 잔량. 기존 정책 변경 없음.
- M2 구조 검사: 보존식, 반출 권한, 타임스탬프·버전, 예약 중복, blocked/overflow 계측 및 합성 검산.
- M3 정책 실험: A0/A1/A2/A3, 사전 고정 seed, 동일 엔진과 실현 외생 사건, 학습·held-out 구분.
- M4 실제 검증: 가명화된 동기화 데이터가 확보되면 외부 정확도 판정. 확보 이전까지 외부 검증 완료나 실제 OEM 성과 재현이라고 표시하지 않는다.

실무적 신뢰 수준: 정보 항목과 제약 구조는 높음; 현장 사례의 보고된 조건부 수치는 중간(공식 운영 발표 또는 담당자 인터뷰); TAKT의 특정 가중치·우선순위 우월성은 미검증. 본문에 사용한 공개 자료 가운데 표준의 전체 본문에 접근하지 못한 경우는 확인한 공개 범위로 한정했다. 본문 숫자는 프로젝트 가정, 외부 출처의 값, 계산으로 환산한 값, 합성 검산을 분명히 구분했다.

## 9. 이 관점이 우리 사례에서 바꾸는 것 → 근거

| 권고 (TAKT) | 지지하는 실무 출처 |
|---|---|
| 승인·예약·배차·실제 gate-out·공장 usable 상태를 나누고 yard를 실제 반출에서만 차감 | DCSA Track & Trace https://dcsa.org/standards/track-and-trace ; Portbase API https://support.portbase.com/hc/en-gb/articles/32493593538450-Implementing-the-Cargo-Controller-Import-API |
| 재고만/확정입고/계획입고의 세 가지 커버리지와 정보 시각을 기록 | SAP https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/fe39e10a9a864a8f8dc9537704f0fa13/2f53ba53422bb54ce10000000a174cb4.html?locale=en-US ; Odette https://www.odette.org/resources/inventory-management |
| 소요·ASN·실물 입고와 공장별 재고의 연결 키를 신설 | VDA 4984 https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 ; VDA 4987 https://www.vda.de/en/news/publications/publication/vda-4987---despatch-advice-with-edi-v3.1-2023-06--replaces-vda-4913- |
| 공장별 고갈·BOM·재배분 영향을 우선 판단하되 효과를 별도 시험 | BMW 담당자 인터뷰, Ludwig 2023 https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| 야드 정적 TEU, 동적 처리량, 슬롯·장비·도크 병목을 분리 | World Bank 2026 https://documents1.worldbank.org/curated/en/099103026152033883/pdf/P509479-2ec7a9c5-9ed5-4252-ab11-a2f60747db87.pdf ; APM https://www2.apmterminals.com/en/algeciras/e-tools/truck-appointment-system |
| Spartanburg held-out에서 철도·게이트 달력 조건을 구분(실제 철도를 모델링할 경우) | SC Ports https://scspa.com/facilities/inland-port-greer/ ; https://scspa.com/news/inland-port-greer-is-proven-model-for-short-haul-intermodal/ |
| 납품 정확도와 생산 중단을 분리하고 DWSM·overflow를 별도 사전 등록, 실패 기준을 명시 | Odette/AIAG LK03, 2020 https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; World Bank 2026 https://documents1.worldbank.org/curated/en/099103026152033883/pdf/P509479-2ec7a9c5-9ed5-4252-ab11-a2f60747db87.pdf |
| 항만 집계와 공장 재고를 동기화한 공개 검증으로 과대 주장하지 않음 | LA Dashboard https://portoflosangeles.org/business/operations?trk=public_post_comment-text ; PMSA https://www.pmsaship.com/dwell-times-main ; 동일 delivery window의 연결된 실제 원자료: **not found** |
