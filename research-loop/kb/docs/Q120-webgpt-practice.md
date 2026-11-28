---
id: Q120-webgpt-practice
question_id: Q120
domain: logistics
source: webgpt-practice
title: 조립 가능 수량(clear-to-build) · 짝 맞춘 세트 지표와 짝 안 맞는 재고
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q120 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q120. 상보 부품의 Clear-to-Build·Matched-Set 가용성과 불균형 재고 관리
## 현장 실무 · 표준 · 벤더 관점

- 조사 기준일: 2026-11-29
- 조사 범위: 자동차 제조사의 자재관리·생산물류 실무, 산업 표준·가이드, ERP/MES/APS 벤더 문서, OEM 및 공급자 사례
- 대상 시스템: 30초 틱, 약 8.6일 유한 지평의 자동차 inbound logistics 이산사건 시뮬레이터
- 판정 구분:
  - **확립된 사실**: 표준·공식 가이드·공식 제품 문서·OEM이 공개한 운영 사실로 확인됨
  - **현장 관행**: 벤더 기능이나 개별 사례에서 확인되지만 모든 제조사의 공통 규칙이라고 할 수 없음
  - **논쟁·불확실**: 홍보성 최대치, 익명 사례, 정의·분모가 불완전한 수치
  - **not found**: 공개 자료에서 정의·수치·구현을 확인하지 못함

---

## 1. 요약과 핵심 결론

### 1.1 결론

1. 자동차 업계에는 자재관리 프로세스를 평가하는 AIAG/Odette MMOG/LE, VDA 6.8, VDI 4400-2 등의 기준이 있다. 이들은 재고 정확도, 생산오더 시작 시 자재 가용성, 납품 정확도, 공급 차질, 최소·최대 재고, 병목 대응을 다룬다. 그러나 공개적으로 확인한 범위에서 모든 자동차 제조사가 공통으로 적용하는 단일한 **Clear-to-Build(CTB) 공식**이나 **BOM matched-set imbalance 공식**은 찾지 못했다. **not found**: 업계 공통의 완전한 matched-set 산식. [S02][S04][S06][S10]

2. CTB에 가장 가까운 공개 지표는 VDI 4400-2의 생산물류 KPI인 **Availability on the Planned Starting Date(계획 시작일 가용성, PLV 1a)**다. Martin Fekár의 2019년 TU Wien 졸업논문은 이를 생산오더 단위의 시작 가능 비율로 재현한다. [S06][S07][S09]

3. 현장 재고 불균형의 실무적 계측은 VDA 6.8이 가장 구체적이다. 재고 차이를 보관 위치 수, 부품 수량, 부품 가치로 조사하고, 수요 없는 자재, 재고 보유일수, 공급자 납기, 미납 주문, 재고 수준, 최소·최대 재고, 시스템 재고와 실물 재고의 일치를 관리한다. 다만 이 지표들은 **재고관리 프로세스와 재고 정확도**를 다루며, BOM 상보성에 따른 완전한 키트 수를 직접 계산하는 공식은 아니다. [S04]

4. Odette/AIAG LK03은 공급자 성과를 고객-공급자 사이의 부품번호별 납품 정확도로 측정한다. 정확했던 측정 기간 수를 관련 측정 기간 수로 나누며, 납품 수량·시각·위치·참조번호와 JIS sequence number를 반영할 수 있다. 생산 차질은 보류 제품, 미완성 제품, 자재 부족으로 인한 라인 정지로 계측한다. 그러나 일반적인 LK03 범위에는 고객 공장 내부 재고 수준이 포함되지 않는다. [S10]

5. 실제 ERP는 단순히 “창고에 재고가 있는가?”만 표시하지 않는다. Oracle Fusion Cloud Manufacturing 26D의 Material Availability Assignments는 생산오더 우선순위 규칙, 가용-거래 가능 재고, 예상 가용량, 미출고 수량, 할당량, 피킹량, 예상 공급, 대체품, 강제 할당/해제를 사용해 오더별 완전·부분·불가 상태를 만든다. 이는 전역 최적화 알고리즘이 아니라 **우선순위 규칙과 자재 할당 워크벤치**라는 점이 중요하다. [S18][S19]

6. 자동차 현장에서는 JIT와 JIS가 서로 다른 문제다. JIT는 필요한 시점에 자재가 도착하는 시간 동기화이고, JIS는 특정 차량·생산 순서에 맞는 변형 부품이 올바른 순서로 도착하는 순서 동기화다. BMW Regensburg와 Škoda Mladá Boleslav의 공개 사례는 sequence와 line-side delivery의 중요성을 보여주지만, 공개된 숫자는 물류 처리 규모이지 matched-set KPI의 벤치마크가 아니다. [S23][S24]

7. 따라서 TAKT에서는 아래 네 상태를 분리해야 한다.
   - **Hard CTB**: 계획 시작 시점에 모든 필수 BOM 부품이 해당 위치에 실물로 있고, 사용 가능하며, 다른 오더에 이미 예약되지 않은 상태
   - **Projected CTB**: 계획 시작 시점까지 확정된 입고가 도착한다고 가정하면 모든 부품이 준비될 상태
   - **Kit-complete**: 해당 오더의 수량만큼 완전한 부품 세트가 실제로 피킹·키팅되어 있는 상태
   - **JIS-ready**: 완전한 세트가 해당 차량/오더 sequence와 시간 슬롯에 맞게 라인에 투입될 수 있는 상태

   이 네 가지를 하나의 Boolean 값으로 합치면 ETA 위험, 재고 중복 할당, sequence 불일치를 감추게 된다. 이 구분은 표준의 공식 용어를 그대로 옮긴 것이 아니라, VDI·VDA·Odette·Oracle의 서로 다른 현장 개념을 TAKT에 적용하기 위한 설계 권고다. [S04][S10][S18][S23][S24]

### 1.2 이번 보고서가 기존 일반 조사와 다른 점

기존 research-loop/results/Q120/webgpt.md는 CTB/RTB의 일반 정의, Oracle/SAP 기능, 공통 부품의 다중 매칭·할당, Toyota JIT/Kanban, 알고리즘·오픈소스 연구를 다뤘다. 이 보고서는 그 내용을 반복하지 않고, VDI 생산물류 KPI, VDA 6.8 현장 감사 항목, Odette/AIAG 공급자 KPI, 자동차 EDI 메시지, OEM의 실제 JIS 운영 사례, 벤더의 자재 할당 절차에 집중한다. 기존 연구·알고리즘 비교는 동반 보고서를 참조한다. [S01]

---

## 2. 현장에서 의사결정하는 양과 시점

### 2.1 생산오더 단위와 차량 순서 단위는 다르다

실무적으로는 최소한 다음 네 가지 객체를 구분해야 한다.

| 객체 | 실무 질문 | 주된 단위 | 주된 판단 시점 |
|---|---|---|---|
| 부품 가용성 | 이 부품을 지금 해당 공정/공장에 쓸 수 있는가? | 부품번호 × 위치 × 재고상태 | MRP/자재 할당/피킹 |
| 생산오더 CTB | 이 오더의 필수 부품을 계획 시작 시점에 모두 확보하는가? | 생산오더 × BOM 개정 × 시작 시각 | 오더 생성·계획·릴리스 |
| Matched set / kit | 이 오더 수량만큼 완전한 부품 조합을 만들 수 있는가? | 오더 수량 × BOM 구성 | 키팅·라인 공급 전 |
| JIS readiness | 특정 차량/오더에 맞는 부품이 정해진 순서·시간 슬롯에 도착하는가? | VIN/RAN/sequence × 부품 × 시간 슬롯 | 출하·운송·라인 투입 |

생산오더의 모든 부품이 창고에 있더라도 이미 다른 오더에 예약되어 있거나, 품질 보류 상태이거나, 잘못된 위치에 있으면 실제 CTB가 아니다. 반대로 아직 실물 입고가 되지 않았더라도 확정된 ASN과 운송 ETA가 계획 시작 전에 도착한다면 “Projected CTB”로는 표시할 수 있다. 이 둘을 분리하는 것은 Oracle의 available-to-transact/projected available/allocated/picked 구분 및 VDA의 재고 상태·물류 흐름 관리와 일치한다. [S04][S18]

### 2.2 의사결정 시점에 사용할 수 있는 정보

**오더·제품 정보**
- 생산오더 번호, 제품/차종/변형, 수량, release tick, planned start, due tick
- BOM 개정과 유효 기간, 부품번호, 단위 변환, 오더별 부품 소요량
- 고객·납품처·오더 우선순위, 생산 순서, JIS sequence/RAN/VIN 참조번호
- 대체품 허용 여부와 대체품의 사용 승인 상태

**재고 정보**
- 부품번호별 현재고와 nettable/available-to-transact 수량
- 공장·창고·PSA·도크·라인사이드 등 실제 위치
- 예약량, 할당량, 피킹량, staging 수량, 이미 소비된 수량
- 품질 보류, 격리, 차단, 만료, 폐기 예정, 수요 없는 재고
- 로트/취급단위/운송단위 ID와 재고 이동 이벤트

**공급·운송 정보**
- 구매요청, 확정 PO, 공장 간 이송, 생산오더 등 예상 공급 문서
- 공급자 call-off, DELFOR/DELJIT 일정, ASN/DESADV, 입고 통지 RECADV
- 운송 중 위치·상태, 계획 ETA와 실제 ETA, 도착 예정 도크/시간 슬롯
- 공급자 납기, backlog, 공급자 재고와 고객 위탁재고/VMI 정보
- 각 공급 정보가 forecast인지 firm release인지, ASN 확정인지, 운송 중인지 구분하는 신뢰도/확정 상태

Odette의 자동차 EDI 자료에는 납품 일정(DELFOR), JIT 납품 지시(DELJIT), 출하 통지(DESADV), 입고 통지(RECADV), 재고 보고(INVRPT), 운송 상태(IFTSTA) 메시지가 각각 존재한다. 따라서 시뮬레이터에서도 forecast, firm call-off, ASN, 실제 출하, 실제 도착을 같은 “예정 입고” 값으로 뭉개지 않는 편이 현장 정보 흐름에 가깝다. [S12][S33]

Oracle의 26D 문서는 자재 가용성 계산에 포함할 오더의 날짜 기준, 시간 범위, 오더 상태, 오더 유형·하위 유형, 부품 공급 유형, WIP 제조 부품 포함 여부를 규칙으로 설정하도록 한다. 기본 시간 범위 48시간은 Oracle 설정의 기본값이지 업계 표준 시간 범위가 아니다. [S19]

### 2.3 우선순위는 하나의 점수보다 명시적인 순서 규칙이 안전하다

공개 표준과 벤더 문서에서 확인되는 현장 패턴은 다음과 같다.

1. 고객이 지정한 JIS sequence 또는 확정 생산 순서가 있으면 이를 하드 제약으로 취급한다.
2. 그 다음 생산오더 우선순위, planned start, due date, 고객/납품처 등 기업이 정의한 규칙으로 자재 할당 순서를 정한다.
3. 부족 자재가 있는 오더는 예상 공급을 확인하고, 완전한 필수 자재가 없는 오더는 hold 또는 shortage 상태로 둔다.
4. 상위 우선순위 오더에 자재가 부족하면 하위 우선순위 오더에 할당된 재고를 재배분할 수 있다. 이때 영향을 받는 오더와 재할당 내역을 미리 보여주는 기능이 실무적으로 유용하다.
5. 필수 부품이 아닌 소모품/비임계 자재를 가용성 확인에서 제외할 수는 있지만, 이는 공정상 정말로 생산을 막지 않는 자재일 때만 허용해야 한다.

Oracle은 rule sequence와 force assign/unassign을 제공하고, VDA 6.8은 우선순위 주문 및 병목 관리를 요구하며, BMW Regensburg의 내부 물류는 차량 순서에 맞는 부품과 운송 우선순위를 다룬다. 하지만 어떤 회사에나 적용되는 보편적인 가중치 공식은 공개 자료에서 찾지 못했다. **not found**: 업계 공통 priority score 공식. [S04][S18][S19][S23]

---

## 3. 산업 표준·가이드에서 확인되는 방법

### 3.1 AIAG/Odette MMOG/LE Version 6

MMOG/LE(Global Materials Management Operations Guideline/Logistics Evaluation)는 자동차 공급망의 자재관리·물류 운영을 평가하고 개선하는 AIAG/Odette 공동 도구다. 현장에서는 공급자 자체 평가, 고객 요구 대응, 다단계 공급망의 물류 역량 확인에 쓰인다. 전체 평가와 Basic 평가 프로파일이 있으며, 전체 평가 도구는 Odette의 MMOG/LE NP 플랫폼 라이선스를 통해 제공된다. [S02][S03]

이번 질문과 관련해 MMOG/LE가 제공하는 것은 **프로세스 평가의 공통 언어**다. 생산계획, 고객·공급자 인터페이스, 재고, 추적성, 비상 대응, 지속적 개선이 평가 대상이 된다. 하지만 공개 자료에서 생산오더의 모든 BOM 부품을 한꺼번에 검사하는 CTB 산식이나 잉여 부품을 완전한 세트로 환산하는 수식을 확인하지 못했다. **not found**: MMOG/LE의 공식 matched-set 수식. [S02][S03]

AIAG의 MMOG/LE 소개 페이지는 적용 효과로 재고 최대 60% 감소, premium freight 최대 85% 감소, obsolete material 최대 80% 감소 같은 상한 수치를 제시한다. 이는 AIAG가 소개하는 잠재 효과 또는 보고된 최대치이지, 통제된 표본·기간·산식·기준선을 갖춘 보편적 벤치마크로 제시된 값은 아니다. 실제 목표값으로 사용하면 안 된다. [S02]

**적용 판단**: TAKT에서는 MMOG/LE를 수치 목표로 쓰기보다, 재고 데이터 정확성·공급자 일정·비상 대응·변경 관리가 누락되지 않았는지 점검하는 프로세스 체크리스트로 쓰는 것이 적절하다.

### 3.2 VDA 6.8 Process Audit Supply Chain

VDA 6.8은 공급망 프로세스를 평가하는 VDA QMC의 물류 프로세스 감사 지침이다. 구매 물류, 운송, 사내 물류, 고객 물류 등 공급망 프로세스를 다루며, VDA QMC는 Global MMOG/LE와 내용상 비교 가능하도록 MMOG/LE 요구사항을 고려했다고 설명한다. 공식 PDF 표지에는 초판 May 2024로, VDA QMC 2025년 3월 뉴스레터에는 초판 December 2024로 표시되어 발행 시점 표기에 차이가 있다. 본 보고서는 문서 내용은 공식 PDF를 기준으로 하되 날짜 표기 차이는 미해결로 기록한다. [S04][S05]

**직접 관련된 감사 항목**

| VDA 6.8 항목 | 공개 문서에서 확인되는 실무 요구 | CTB/불균형 재고와의 관계 |
|---|---|---|
| L4.2.3 재고·공급 불일치 분석 | 재고 차이의 원인을 보관 위치 수, 부품 수량, 부품 가치 측면에서 분석 | 재고 불일치를 위치·수량·금액으로 분해 |
| L4.2.4 에스컬레이션 | 지연·재고 차이·공급 부족에 대한 에스컬레이션과 병목 대응 | 부족 부품을 조기에 올리고 대체 조치 |
| L4.2.5 생산계획/일정 | 계획 순서와 공급 병목을 고려한 생산계획·공급 일정 | 오더 시작 가능 시점과 공급 계획을 연결 |
| L4.5.1 지표 관리 | 유통기한, 수요 없는 자재, 재고 보유일수, 공급자 납기, backlog, 재고 수준 등을 모니터링 | 초과·노후·부족 재고를 함께 감시 |
| L6.2.4 격리 재고 | 격리/보류 재고를 재고관리하고 사용 가능 재고에서 제외 | 품질 보류를 CTB에서 제외 |
| L6.2.6 사내 물류·재고 | 물류 흐름의 투명성, 재고의 실물·시스템 일치, 이동의 직접 기록, 우선순위 주문, 병목 관리, 재고 수준·보충 리드타임·최소/최대 재고 | Hard CTB 계산의 재고 상태·위치·예약 데이터 요구 |

위 항목은 VDA 6.8의 프로세스 요구사항이지, 하나의 숫자 KPI로 자동 계산되는 규격이 아니다. 예를 들어 L4.2.3은 재고 차이를 위치·수량·가치로 분석하라고 하지만, 재고 정확도를 99.5%로 맞추라는 보편적인 임계값이나 matched-set imbalance 분모를 지정하지 않는다. [S04]

VDA 6.8은 TAKT의 재고 모델에 특히 중요한 원칙을 준다. “창고 재고 숫자”만 보지 말고 실제 위치, 사용 가능/보류 상태, 시스템과 실물의 일치, 이동 이벤트가 기록되었는지 확인해야 한다. 현재 프로젝트 브리프의 재고 모델은 공장·부품별 단일 수량이며 입고 후 lot identity가 없다고 기록되어 있으므로, 이 구조만으로는 보류·로트·라인사이드 위치·오더 예약에 따른 실사용 가능 재고를 구분할 수 없다. 이 점은 공개 표준이 요구하는 관리 수준과의 차이다. [S04]

### 3.3 VDI 4400-2: 생산물류 KPI

VDI 4400-2는 생산 물류 지표를 정의하는 VDI 지침이다. 공개 목차에서 다음 지표가 확인된다.

- PLV 1a: 계획 시작일의 가용성(Availability on the planned starting date)
- PLV 1b: 투입 자재의 최소 재고 준수
- PLL 1a: 납품 신뢰성
- PLL 1b: 창고 재고 범위/밴드 준수
- PLL 2: 납품일 신뢰성
- PLL 3: 납품 수량 신뢰성
- 재고 회전 관련 지표

VDI 4400-2는 이 질문에 가장 직접적으로 대응하는 생산물류 KPI 체계를 제공하지만, 전체 지침과 상세 정의서는 유료다. 공개 목차만으로 모든 분자·분모와 데이터 수집 규칙을 검증할 수는 없다. [S06][S07]

Fekár(2019)는 VDI 4400-2를 참조해 계획 시작일 가용성을 다음과 같이 재현한다.

\[
APSD = \frac{SPO}{PO}\times100\%
\]

- APSD: Availability on the Planned Starting Date, 계획 시작일 가용성(%)
- SPO: Number of Startable Production Orders, 계획된 시점에 필요한 재고를 확보해 제때 시작할 수 있었던 생산오더 수(orders)
- PO: Number of Production Orders, 측정 기간의 전체 생산오더 수(orders)

이 지표는 **생산오더 단위**다. 부품별 재고 정확도나 재고 금액을 대신하지 않는다. 한 오더에 필요한 모든 필수 부품이 시작 시점에 확보되었는지를 평가하는 데 적합하다. 다만 Fekár의 자료는 VDI 원문 자체가 아니라 TU Wien 파일럿 공장의 디지털 트윈 KPI 대시보드 졸업논문이다. 따라서 공식 VDI 원문과 동일한 세부 계산 규칙이라고 단정하지 않는다. [S07][S09]

Fekár 논문은 재고가 최소·최대 범위 안에 있었던 날짜의 비율을 다음과 같이 재현한다.

\[
WBC = \frac{DWI}{T_{days}}\times100\%
\]

- WBC: Within Bandwidth Compliance, 재고 밴드 준수율(%)
- DWI: Days Within Inventory Limits, 측정 기간 중 재고가 정의된 최소·최대 범위 안에 있었던 날짜 수(days)
- \(T_{days}\): 측정 기간의 전체 달력 일수(days)

WBC는 재고가 과도하거나 부족한 상태로 오래 머무르는지를 보는 지표다. BOM 상보성에 따른 완전 세트 수를 직접 계산하지는 않는다. [S07][S09]

VDI 4490은 입고부터 출고까지 창고 운영을 위한 약 350개의 물류 KPI를 다루는 별도 지침이다. 창고 생산성·품질·서비스·재고 지표의 후보 목록을 찾는 데 유용하지만, 공개 페이지에서는 전체 지표의 상세 산식과 분모를 확인할 수 없다. **not found**: 공개 자료에서 확인 가능한 VDI 4490의 완전한 matched-set 공식. [S08]

### 3.4 Odette/AIAG LK03: 자동차 공급망 KPI

Odette/AIAG의 LK03, *Key Performance Indicators for Automotive Supply Chain Management*, Version 2.01은 자동차 공급망의 고객-공급자 관계에서 KPI를 정의한다. OEM-공급자, tier 간 공급, 동일 기업의 서로 다른 공장 간 납품에도 적용할 수 있다. 다만 고객 공장 내부의 재고 수준과 내부 물류 지표는 일반적인 공급자 KPI 범위에서 제외된다. [S10]

**납품 정확도(Delivery Accuracy)**

\[
DA = \frac{N_{accurate}}{N_{relevant}}\times100\%
\]

- \(DA\): 납품 정확도(%)
- \(N_{accurate}\): 요구된 수량과 요구 시각에 맞게 납품된 측정 기간 수(periods)
- \(N_{relevant}\): 고객의 납품 요구가 있어 평가 대상이 되는 전체 측정 기간 수(periods)

측정 기간은 실제 고객-공급자 운영 방식에 따라 시간, 교대, 일, 주 단위로 설정할 수 있다. 고객이 sequence number, 시간 슬롯, 납품 위치 또는 참조번호를 요구하면 이 정보도 정확도 판단에 포함할 수 있다. 수량이나 시각이 틀리거나 sequence가 잘못된 납품은 정확한 납품으로 보지 않는다. 미납 backlog가 남아 있으면 해당 미납 기간도 정확하지 않은 기간으로 취급한다. [S10]

이 KPI는 공급자 납품 성과를 비교하는 데 유용하지만, “현재 공장에 완전한 BOM 세트가 몇 개 있는가?”를 답하지는 않는다. 부품별 납품 정확도가 높아도 A부품은 많이 도착하고 B부품은 늦게 도착하면 조립 라인에서는 완전 세트가 부족할 수 있다. 즉, 공급자별·부품별 납품 KPI와 생산오더별 CTB KPI는 별도로 보아야 한다. [S10]

**생산 차질(Production Disruptions)**

LK03은 자재 부족으로 인한 생산 차질을 다음과 같은 관찰값으로 다룬다.

- 자재 부족으로 보류된 제품 수량
- 특정 부품번호 부족으로 미완성 상태인 제품 수량
- 자재 부족으로 발생한 라인 정지 건수/상황

LK03은 이 항목을 공급자 scorecard에 포함할 수 있도록 제시하지만, 모든 기업에 적용되는 단일한 차질 비용 산식이나 모든 항목을 합친 표준 composite score를 강제하지 않는다. **not found**: LK03의 보편적인 생산 차질 비용 공식. [S10]

**VMI 예외**

VMI는 일반적인 납품 정확도 대신 정해진 관찰 시점에서 재고가 정의된 최소·최대 수준 안에 있는지 평가할 수 있다. 최소·최대는 정적 또는 동적으로 정할 수 있다. 이는 고객 공장 내부 재고를 직접 KPI 범위에 넣지 않는 LK03의 일반 범위와 구별되는 VMI 운영 예외다. [S10][S11]

LK03에는 scorecard의 예시 가중치로 납품 정확도 40%, ASN 30%, 자재 취급 15%, 생산 차질 10%, 공급자 협력 5%가 제시된다. 이는 한 가지 scorecard 예시이지 자동차 업계 전체가 따라야 하는 강제 가중치가 아니다. [S10]

### 3.5 ISO 22400과 IEC 62264

ISO 22400-2:2014는 제조운영관리(MOM)의 KPI 정의·설명을 다룬다. 공개 초록은 KPI를 공식, 구성 요소, 시간 거동, 단위/차원, 사용자 그룹, 생산 방법론 등으로 설명한다고 밝힌다. 장비 관련 KPI는 IEC 62264의 work unit 개념과 연결된다. 이 표준은 KPI의 정의 구조를 정리하는 데 유용하지만, 공개 초록에서 자동차의 BOM matched-set 또는 CTB 산식을 확인하지 못했다. [S14]

2026-11-24 기준 ISO/PRF 22400-2는 FDIS 등록/공식 승인 단계(50.00)에 있고, 아직 발행된 국제표준이 아니다. 기존 ISO 22400-2:2014를 대체할 예정이므로, 새 버전이 발행되기 전까지는 기존판과 개정 진행 상태를 구분해서 기록해야 한다. [S15]

IEC 62264-2:2026은 2026년 3월 발행된 3판으로, 제조운영(Level 3)과 기업 시스템(Level 4) 사이의 정보 교환 객체·속성 모델을 다룬다. 이번 판에는 operations event, operations record, operations location 모델 등이 포함된다. CTB 공식이나 재고 최적화 알고리즘을 정의하는 문서는 아니지만, TAKT에서 자재 이동·상태 변경·생산오더 이벤트를 ERP/MES 데이터 모델과 연결할 때 참조할 수 있다. [S16]

### 3.6 SEMI, SAE, ASTM 및 유사 표준

SEMI E32-0997 Material Movement Management(MMM)는 반도체 공장 내 보관 위치와 공정 위치 사이의 자동 자재 이동, 이송 장비 동작, 메시지 서비스를 다룬다. 현재 SEMI 카탈로그에서는 Inactive 상태지만 계속 사용할 수 있다고 표시한다. 회원 가격은 USD 148, 비회원 가격은 USD 193이다. 이 표준은 **자재 이동 통신**에는 관련되지만 자동차 inbound logistics의 BOM matched-set CTB나 재고 불균형 KPI를 정의하지 않는다. [S17]

SAE와 ASTM의 공개 카탈로그를 대상으로 자동차 제조의 clear-to-build, 상보 BOM matched-set, 불균형 부품 재고에 직접 적용되는 표준 산식을 찾지 못했다. **not found**: 공개적으로 확인 가능한 SAE/ASTM의 직접 CTB 또는 matched-set imbalance 표준. 이는 두 기관에 관련 표준이 전혀 없다는 뜻이 아니라, 이번 질문에 직접 대응하는 공개 자료를 확인하지 못했다는 뜻이다. [S28][S29]

---

## 4. 벤더 제품에서 확인되는 실제 자재 가용성 계산

### 4.1 Oracle Fusion Cloud Manufacturing 26D

Oracle 26D는 Material Availability Assignments 워크벤치에서 생산오더를 우선순위 순서로 정렬하고, 부족한 자재를 더 높은 우선순위 오더에 할당하거나, 부족 오더를 hold 상태로 둘 수 있게 한다. 우선순위 규칙에는 품목, 고객, 날짜, 오더 상태, 오더 유형, 공급 유형 등이 들어간다. [S18][S19]

**Oracle의 수량 정의**

- Available-to-Transact Quantity: nettable 상태의 하위 재고 위치에서 거래 가능한 현재고
- Projected Available Quantity: 설정된 생산오더 우선순위에 따라 계산된 예상 가용량
- Open Quantity: 생산오더의 최종 조립/생산에 대해 아직 출고되지 않은 부품 수량
- Allocated Quantity: 생산오더 작업을 위한 이동 요청이 만들어질 때 피킹 프로세스에서 할당된 수량
- Picked Quantity: 피킹 확정 후 생산오더로 직접 출고되었거나 staging 위치로 이동된 수량
- Expected Supplies: 구매요청, 구매오더, 공장 간 이송, transfer order, 생산오더 등에서 예상되는 공급 [S18]

Oracle의 공개 산식은 다음과 같다.

\[
Shortage = Open - (ProjectedAvailable + Allocated - Picked)
\]

- Shortage: 해당 부품의 부족 수량(parts)
- Open: 아직 출고되지 않은 필요 수량(parts)
- ProjectedAvailable: 오더 우선순위에 따라 계산된 예상 가용 수량(parts)
- Allocated: 피킹 과정에서 오더에 할당된 수량(parts)
- Picked: 이미 피킹 확정된 수량(parts)

이 식은 Oracle 26D 문서에 적힌 식이다. 이전 Oracle 문서 버전에는 부호가 다른 shortage 식이 검색되므로, 실제 구현 시에는 사용 중인 버전의 문서를 기준으로 해야 한다. [S18]

Oracle은 모든 부품이 완전히 할당되었는지, 일부만 할당되었는지, 전혀 할당되지 않았는지를 오더 단위로 표시한다. 대체품을 고려한 가용성 계산, 예상 공급 확인, force assign/force unassign, 자재가 충분한 오더의 release, 부족 오더의 hold를 지원한다. 강제 할당은 하위 우선순위 오더의 할당을 해제해 상위 우선순위 오더에 재배분할 수 있으며, 영향을 받는 오더의 변화를 미리 볼 수 있다. [S18][S19]

Oracle의 48시간 time span은 설정 기본값이다. 이 값은 사용자가 정하는 planning fence이며, 자동차 업계의 공통 규격이나 모든 공급망에 적합한 숫자가 아니다. [S19]

**TAKT에 주는 의미**: 오더별 availability를 계산할 때 현재고만 사용하지 말고, open/allocated/picked/expected supply를 구분해야 한다. 또한 오더 우선순위에 따라 자재를 한 번만 할당해야 한다. 독립적으로 오더별 CTB를 계산하고 같은 재고를 여러 오더에 중복 사용하면 안 된다.

### 4.2 Odette의 VMI/CMI Min/Max

Odette의 VMI 권고는 공급자가 고객 현장 또는 인근 창고의 재고를 최소·최대 범위 안에서 관리하는 운영 모델을 설명한다. CMI Min/Max는 고객과 공급자가 재고 가시성을 공유해 소비량·예상 수요에 맞춰 보충하는 협업 모델이다. Odette는 이 방식으로 과잉 재고, 노후 재고, 공간 점유, premium freight, 라인 정지, 불필요한 일정 변경을 함께 줄이는 방향을 설명한다. [S11][S13]

CMI Min/Max 문서가 강조하는 것은 단순한 min/max 숫자 자체가 아니라, 고객의 재고와 일일 소비량, 공급자의 생산 계획, 예측 정보가 공유되어야 한다는 점이다. 공급자가 수요·소비 데이터를 볼 수 있어야 재고 상한을 낮추거나 잠재적인 부족을 조기에 발견할 수 있다. 이 방식의 구체적인 Min/Max 계산식과 업계 공통 목표 재고일수는 공개 자료에서 확인하지 못했다. **not found**: Odette의 보편적인 Min/Max 산식 또는 공통 재고일수. [S13]

### 4.3 Odette EDI·라벨·추적성

Odette의 공개 자료에서 자동차 공급망에 필요한 데이터 교환은 다음과 같이 구분된다.

| 메시지/식별자 | 실무 목적 | CTB/재고관리에서 필요한 정보 |
|---|---|---|
| DELFOR | 자동차 납품 일정/forecast | 부품번호별 계획 수요·일정 |
| DELJIT | JIT 납품 지시 | 단기 공급 시점·수량 |
| DESADV | 출하 통지/ASN | 실제 출하 수량·포장단위·참조번호 |
| RECADV | 입고 통지 | 실제 입고 수량·시간·차이 |
| INVRPT | 재고 보고 | 현재고·재고 이동·재고 잔액 |
| IFTSTA | 운송 상태 | 운송 중 상태·ETA 업데이트 |
| UPI | Unique Part Identity | 개별 구성품의 고유 식별과 이력 연결 |
| LL08 / VDA 4994 GTL | Global Transport Label | 운송/포장 단위 식별, 바코드·2D 코드 |

Odette의 Inventory Report(INVRPT)는 재고 이동과 재고 잔액 정보를 공급망 파트너 사이에서 자동으로 교환해 MRP 시스템을 동기화하는 목적을 갖는다. VMI/위탁재고, 고객 인근 공급자 창고, 3PL 관리 창고 등의 시나리오가 포함된다. [S11][S12][S33][S34]

Odette UPI는 각 특정 구성품에 고유 식별자를 부여해 부품 이력을 연결하는 방식이다. Global Transport Label(LL08)은 포장/운송 단위를 식별하며 VDA 4994와 연계된다. Odette는 CSV 입력으로 Global Transport Label PDF를 생성하는 Windows/Linux 도구를 무료 제공한다. 이 도구는 무료 바이너리/앱이지 공개 소스코드라는 뜻은 아니다. [S31][S32]

TAKT에 필요한 최소 식별 수준은 모든 부품을 개별 serial로 추적하는 것만을 의미하지 않는다. 시뮬레이터 목적에 따라 운송단위/포장단위 ID, 부품번호, lot/batch, 위치, 상태를 연결하면 된다. 안전·추적성 요구가 있는 부품만 UPI와 같은 개별 부품 수준 추적을 적용하는 단계적 설계가 적절하다. 이는 표준의 강제 요구가 아니라 시뮬레이션 모델링 권고다. [S31][S32]

---

## 5. 상보 부품의 matched-set과 불균형 재고를 계산하는 방법

### 5.1 표준 지표와 시뮬레이터 지표를 분리

현장 표준은 다음 세 계층을 각각 측정한다.

| 계층 | 지표 | 무엇을 측정하는가 | 부족한 점 |
|---|---|---|---|
| 생산오더 | APSD/계획 시작일 가용성 | 계획 시점에 시작할 수 있었던 오더 비율 | 부품별 잉여·부족의 금액을 직접 설명하지 않음 |
| 공급자 | Delivery Accuracy | 부품별 요구 수량·시각에 맞게 납품된 기간 비율 | 공장 내부 BOM 세트 완성도를 직접 측정하지 않음 |
| 창고/재고 | 재고 차이, 재고 밴드 준수, 재고 보유일수 | 시스템-실물 차이, min/max 이탈, 과잉·부족·노후 재고 | 상보 BOM 기준 완전 세트 수를 직접 측정하지 않음 |

따라서 TAKT에는 위 세 지표를 유지하면서 별도의 matched-set 지표를 추가하는 편이 좋다. 재고 정확도와 BOM 균형은 서로 다른 문제다. 재고 수량이 100% 정확해도 A부품이 12개, B부품이 4개, C부품이 12개라면 A/B/C가 1개씩 필요한 제품의 완전 세트는 4개뿐이다. [S04][S07][S09][S10]

### 5.2 오더 단위 matched-set 계산

단일 제품 변형 또는 단일 생산오더 \(j\)에 대해 다음을 정의한다.

- \(i\): BOM 부품 인덱스
- \(A_i(t)\): 시점 \(t\)에서 해당 오더에 쓸 수 있는 부품 \(i\)의 수량(parts)
- \(b_{ij}\): 제품 1개당 부품 \(i\)의 BOM 소요량(parts/product)
- \(q_j\): 생산오더 수량(products)
- \(K_j(t)\): 현재 재고로 만들 수 있는 완전한 제품 세트 수(products)

\[
K_j(t)=\min_{i\in BOM_j}\left\lfloor\frac{A_i(t)}{b_{ij}}\right\rfloor
\]

오더의 완전 세트 준비 수량은 다음과 같다.

\[
ReadyQty_j(t)=\min(q_j,K_j(t))
\]

Hard CTB는 다음과 같이 정의할 수 있다.

\[
HardCTB_j(t)=
\begin{cases}
1 & K_j(t)\ge q_j\\
0 & K_j(t)<q_j
\end{cases}
\]

이 계산은 각 부품의 재고를 제품 수량 기준으로 환산한 다음 가장 적은 부품이 전체 세트 수를 결정한다는 뜻이다. 평균 재고나 부품별 수량의 합을 사용하면 상보성이 사라진다.

**중요한 제한**: 위 식은 한 오더/한 제품 변형에 대한 진단식이다. 여러 변형의 BOM이 같은 공통 부품을 공유하면 오더별로 독립 계산한 \(K_j\)를 합산해서는 안 된다. 공통 재고를 여러 오더가 동시에 사용한다고 중복 계산하기 때문이다. 다중 변형·다중 오더의 전역 할당은 기존 일반 조사 research-loop/results/Q120/webgpt.md에서 다룬 다중 매칭/할당 방법을 참조한다. [S01]

### 5.3 한 제품 변형의 unmatched inventory

한 변형에 대해 완전 세트 \(K\)개를 만든 후 남는 부품 수량을 unmatched surplus로 정의한다.

\[
K=\left\lfloor\min_i\frac{A_i}{b_i}\right\rfloor
\]

\[
U_i=A_i-b_iK
\]

- \(U_i\): 완전 세트 \(K\)개를 만든 뒤 남은 부품 \(i\)의 unmatched 수량(parts)
- \(c_i\): 부품 \(i\)의 단위 재고 가치(currency/part)

\[
V_U=\sum_i c_iU_i
\]

- \(V_U\): unmatched inventory value(currency)

\[
R_U=\frac{V_U}{\sum_i c_iA_i}
\]

- \(R_U\): unmatched inventory value ratio(%)

이 지표는 단일 제품 변형의 재고 균형을 보는 프로젝트 제안 지표이며 VDA/VDI/AIAG의 공식 산식이 아니다. 분모는 해당 변형에 배정할 수 있는 사용 가능 재고 가치로 제한해야 한다. 품질 보류·만료·다른 오더 예약 재고는 \(A_i\)에서 제외한다.

### 5.4 Hard CTB와 Projected CTB

TAKT에서 다음 두 수량을 별도로 계산할 것을 권고한다.

\[
A_i^{hard}(t)=OnHandNettable_i(t)-ReservedToOtherOrders_i(t)
\]

- OnHandNettable: 현재 위치에서 실제 거래/사용 가능한 실물 재고(parts)
- ReservedToOtherOrders: 다른 오더에 이미 할당되어 이 오더가 사용할 수 없는 수량(parts)

\[
A_i^{projected}(t,s)=A_i^{hard}(t)+FirmReceipts_i(t,s)-PlannedConsumption_i(t,s)
\]

- \(s\): 오더의 계획 시작 시각
- FirmReceipts: 계획 시작 시각 \(s\) 이전에 도착할 것으로 확정된 공급(parts)
- PlannedConsumption: \(t\)부터 \(s\)까지 다른 오더가 소비할 예정인 수량(parts)

\[
K_j^{hard}(t)=\min_i\left\lfloor\frac{A_i^{hard}(t)}{b_{ij}}\right\rfloor
\]

\[
K_j^{projected}(t,s)=\min_i\left\lfloor\frac{A_i^{projected}(t,s)}{b_{ij}}\right\rfloor
\]

- Hard CTB는 실물 재고만으로 판단한다.
- Projected CTB는 firm inbound/확정 ASN/운송 ETA가 계획 시작 전에 도착한다는 조건부 전망이다.
- 단순 forecast나 공급자 미확정 약속은 Hard CTB에 포함하지 않는다.
- ETA가 변경되면 Projected CTB를 즉시 다시 계산한다.

이 분리는 Oracle의 현재고·예상 가용량·예상 공급 구분과 Odette의 출하/운송/입고 메시지 흐름을 TAKT에 적용한 설계 제안이다. [S12][S18][S19]

### 5.5 JIS readiness는 별도 지표

JIS 부품은 “부품이 충분한가?”뿐 아니라 “정확한 차량/오더의 순서에 맞는가?”를 확인해야 한다. 따라서 JIS-ready는 다음 조건을 모두 만족할 때만 참으로 둔다.

- 필수 부품의 수량이 충분하다.
- 부품의 제품 변형/옵션/engineering revision이 해당 오더와 맞는다.
- 부품이 해당 VIN/RAN/sequence에 연결되어 있다.
- 지정된 시간 슬롯 또는 line-side delivery window에 맞춰 도착한다.
- sequence 앞뒤의 오더와 뒤섞이지 않는다.

LK03은 sequence number와 시간 슬롯을 납품 정확도에 반영할 수 있고, BMW Regensburg는 차량별 순서에 맞춘 부품 공급을 설명한다. 따라서 **Hard CTB=true**이면서 **JISReady=false**인 상태가 실제로 가능하다. [S10][S23]

---

## 6. 공개된 현장 사례와 실제 숫자

### 6.1 BMW Group Plant Regensburg: sequence와 내부 운송 우선순위

BMW의 2024년 공개 자료는 Regensburg 공장의 물류에 약 50개의 tugger train, 140대 이상의 자율 운송 로봇, 하루 약 10,000건의 부품 운송/공급 작업이 투입된다고 설명한다. 차량은 약 57초마다 생산 라인에서 나오며, 특정 차량에 맞춘 부품은 조립 순서에 맞춰 라인에 공급되어야 한다. BMW는 클라우드 기반 교통 제어 시스템이 물류 작업을 조정하고 운송 우선순위를 고려한다고 설명한다. [S23]

이 사례가 보여주는 현장 원칙은 다음과 같다.

- 단순히 창고에 부품이 있는 것만으로 충분하지 않다.
- 차량별 부품 변형과 조립 순서를 맞춰야 한다.
- line-side 공급이 끊기면 생산에 직접 영향을 준다.
- 운송 우선순위와 내부 물류 가시성이 필요하다.

그러나 10,000건/일, 50개 tugger train, 140대 로봇은 BMW Regensburg의 특정 설비 규모다. TAKT의 다른 공장·차량 수·도로망·도크 구조에 그대로 옮길 수 있는 matched-set 목표값은 아니다. **not found**: BMW가 공개한 matched-set availability 비율, unbalanced stock 가치, CTB 공식. [S23]

### 6.2 Škoda Mladá Boleslav: 자동 소형부품 창고와 JIS 공급

Škoda의 Mladá Boleslav 본공장은 약 2,000m² 규모의 자동 소형부품 창고를 운영하며, 약 71,000개의 small-load carrier(SLC)를 보관하고 시간당 최대 약 580개의 SLC를 입고/출고 처리할 수 있다고 공개했다. 이 설비는 생산 라인에 부품을 공급하는 물류 자동화의 일부다. [S24]

이 사례는 고빈도 소형 부품의 저장·피킹·라인 공급을 자동화하는 실무 규모를 보여준다. 하지만 71,000 SLC와 580 SLC/hour는 창고 처리량이지, 제품당 완전 세트 수나 재고 불균형률이 아니다. 공개 자료에서 Mladá Boleslav의 matched-set KPI, CTB 산식, 불균형 재고 비용은 **not found**다. [S24]

### 6.3 QAD 자동차 유리 제조사 사례: 원자재 재고와 데이터 정확도

QAD의 자동차 유리 제조사 사례는 고객 요구에 따라 MMOG/LE Level A를 달성하고, 공급자 일정과 생산계획의 연결, EDI, 재고 관리 프로세스를 개선한 사례다. QAD는 다음 수치를 공개한다.

- 원자재 재고 약 60% 감소
- aftermarket 제품군의 재고 정확도 99.98%(금액 기준)
- 월 구매오더 처리량 약 100건에서 5건으로 감소

이 수치는 특정 익명 자동차 유리 제조사의 공급자 일정·계획·EDI 개선 사례다. 99.98%는 전체 부품 개수 기준이 아니라 aftermarket 제품군의 **금액 기준**으로 소개되어 있다. 측정 기간과 독립 감사 여부는 공개 페이지에서 확인하지 못했다. 따라서 이를 일반 자동차 공장의 재고 정확도 목표로 옮기면 안 된다. [S20]

### 6.4 QAD Metalsa 사례: 다공장 재고 정확도

QAD의 Metalsa 사례는 200개 제조/운영 위치에서 재고 정확도를 높이고, 주간 재고 신뢰도를 약 99% 수준으로 개선했으며, 원자재 사용량을 약 20% 줄였다고 소개한다. 이는 다수 위치의 재고 데이터와 물류 프로세스를 정리한 벤더 고객 사례다. 공개 페이지는 원자재 사용량 감소와 재고 신뢰도 개선을 설명하지만, matched-set 수량이나 CTB 성과를 별도로 공개하지 않는다. [S21]

### 6.5 QAD Tier-1 자동차 공급자 사례: 장기 일정과 예측 신뢰도

QAD의 Tier-1 자동차 공급자 사례는 장기 생산/납품 계획 데이터와 공급자 일정 정보를 시스템에서 관리하는 사례다. QAD는 80주 수준의 release demand 정보를 다루는 상황을 설명하며, 공급자가 데이터 신뢰를 갖지 못하면 장기 forecast를 짧은 기간만 믿으려는 문제가 생긴다고 설명한다. 이는 한 고객 사례의 설명이지 자동차 업계의 보편적인 80주 firm horizon이나 8주 forecast 기준이 아니다. [S22]

### 6.6 AIAG의 MMOG/LE 효과 수치

AIAG는 MMOG/LE 도입 효과로 재고 최대 60%, premium freight 최대 85%, obsolete material 최대 80% 감소를 소개한다. 이는 “up to” 형식의 상한 홍보 수치이며, 표본 수·업종별 분포·기준선·기간·비용 정의가 공개 페이지에서 충분히 확인되지 않는다. QAD 사례의 60% 재고 감소와 숫자가 겹치더라도 동일한 데이터나 독립적인 검증으로 볼 수 없다. [S02][S20]

### 6.7 수치의 전이 가능성 요약

| 공개 수치 | 출처/조건 | 우리 시뮬레이터에 전이할 수 있는 것 | 전이하면 안 되는 것 |
|---|---|---|---|
| BMW Regensburg 하루 약 10,000건, 50 tugger trains, 140+ robots | 특정 공장 내부 물류 | JIS·내부 운송 우선순위·line-side 공급의 중요성 | 우리 공장의 트럭 수·배송률 목표 |
| Škoda Mladá Boleslav 71,000 SLC, 약 580 SLC/hour | 자동 소형부품 창고 | 저장·피킹 처리량을 별도 KPI로 봐야 함 | matched-set 비율로 해석 |
| QAD 자동차 유리 사례 원자재 재고 -60% | 익명 제조사, 계획/EDI 개선; 측정 기간 미공개 | 데이터 통합과 일정 동기화가 재고 감축에 기여할 수 있음 | 60%를 기본 기대치로 사용 |
| QAD aftermarket 정확도 99.98% | 금액 기준, 특정 제품군 | 정확도 분모가 수량인지 금액인지 명시해야 함 | 전체 재고의 수량 정확도로 해석 |
| Metalsa 약 99% 재고 신뢰도, 200 locations | 다공장 고객 사례 | 위치별 재고 정확도 계측 필요 | 모든 자동차 제조사의 표준 목표로 사용 |
| Oracle 48h time span | Oracle 26D 기본 설정 | planning fence를 명시적 설정으로 둘 것 | 업계 공통 48시간 기준 |
| MMOG/LE 최대 60/85/80% 감소 | AIAG 소개 페이지의 최대 효과 | 개선 여지에 대한 참고 | 검증된 평균/중앙값/인과 효과로 사용 |

공개 자료에서 보편적인 CTB 목표율, unmatched stock ratio 목표, 자동차 공통 safety stock days, BOM 세트별 최소/최대 재고 숫자는 **not found**다.

---

## 7. 현장에서 불균형 재고를 줄이는 운영 패턴

### 7.1 재고 정확도부터 확보

VDA 6.8은 시스템 재고와 실물 재고의 일치, 이동의 직접 기록, 재고 차이 원인 분석을 요구한다. Odette는 재고 이동과 잔액을 EDI로 공유해 MRP를 동기화하는 방식을 제시한다. 따라서 먼저 다음을 구분해야 한다.

- 시스템 수량과 실물 수량의 차이
- 재고가 있는 위치와 실제 사용할 위치의 차이
- 정상 사용 가능 재고와 품질 보류/격리 재고의 차이
- 이미 다른 오더에 예약된 수량과 아직 할당되지 않은 수량의 차이
- 물리적으로 창고에 있는 재고와 운송 중 재고의 차이

재고 정확도가 낮은 상태에서 CTB를 계산하면 “없는 재고로 시작 가능” 또는 “있는 재고를 부족으로 판단”하는 오류가 생긴다. [S04][S11][S12]

### 7.2 min/max와 VMI/CMI

VMI/CMI는 부품번호별 재고 수준을 최소·최대 범위와 비교하고, 공급자와 고객이 재고·소비·예측 정보를 공유해 보충한다. 재고가 상한을 초과하면 과잉·노후·공간 비용이 커지고, 하한 아래로 내려가면 premium freight, 생산 차질, 일정 변경 위험이 커진다. [S11][S13]

TAKT에서는 다음을 따로 기록하는 것이 좋다.

- 현재 재고가 min/max 범위 안에 있는지
- 범위를 벗어난 날짜/틱 수
- min 아래에 머문 시간과 max 위에 머문 시간
- 재고가 범위를 벗어난 원인(공급 지연, 수요 변동, 과잉 입고, BOM 변경)
- 상보 BOM의 병목 부품과 비병목 부품이 각각 얼마나 초과/부족했는지

VDI 4400-2의 inventory bandwidth compliance는 재고 밴드 준수율을 추적하는 후보 KPI다. 다만 밴드 준수율이 높다고 완전 세트 가용성이 반드시 높아지는 것은 아니다. 모든 부품의 min/max가 각각 지켜져도 서로 다른 소비 속도와 BOM 소요량 때문에 세트 불균형이 발생할 수 있다. [S06][S07][S09]

### 7.3 수요 없는 재고·노후 재고를 별도 관리

VDA 6.8은 수요 없는 자재, 재고 보유일수, 유통기한, 공급자 납기, backlog, 재고 수준을 지표로 관리하도록 한다. 이 항목을 matched-set 분석과 결합하면 다음을 구별할 수 있다.

- 지금 생산오더에 쓰일 수 있는 유효 재고
- BOM 변경으로 수요가 사라진 재고
- 특정 옵션/차종에만 쓰이는 변형 전용 재고
- 공통 부품이지만 특정 위치에 잘못 배치된 재고
- 품질/유통기한 문제로 실제 사용 불가한 재고

과잉 재고를 단순히 총량으로 줄이면 병목 부품의 안전 재고까지 함께 줄일 수 있다. 따라서 unmatched inventory value와 bottleneck part shortage를 같이 보아야 한다. [S04][S13]

### 7.4 공급자 일정과 실제 운송 이벤트를 연결

DELFOR/DELJIT 일정만 있고 실제 출하·운송·입고 이벤트가 늦게 반영되면 Projected CTB가 오래된 ETA를 믿게 된다. DESADV, IFTSTA, RECADV, INVRPT를 이용해 예정·출하·운송·입고·재고 잔액을 연결하는 것이 중요하다. Odette는 이 메시지들을 자동차 공급망의 표준 데이터 교환 자료로 제공한다. [S12][S33]

### 7.5 JIS sequence와 kit completeness를 분리

BMW와 Škoda 사례에서 보듯 부품이 라인에 도착하는 순서와 위치도 중요하다. 따라서 창고에서 완전한 키트를 만들 수 있는지와, 그 키트가 특정 차량/오더 sequence에 맞게 라인에 도착하는지를 별도 계측해야 한다. 완전한 키트가 있어도 sequence가 뒤섞이면 JIS 공급 성과는 실패할 수 있다. [S23][S24]

---

## 8. 현장 실무와 학술 방법의 차이

### 8.1 현장 표준·벤더가 실제로 강제하는 것

공개된 표준·벤더 자료에서 반복되는 운영 방식은 다음과 같다.

- BOM/생산오더별 자재 요구량을 확인한다.
- 사용 가능 재고와 예약/할당/피킹 수량을 구분한다.
- 우선순위 규칙으로 어떤 오더에 부족 자재를 배정할지 정한다.
- 부족 오더는 hold하거나 예상 공급을 확인한다.
- 공급자 납품 정확도와 생산 차질을 부품번호·기간 단위로 추적한다.
- 재고 차이는 위치·수량·금액으로 분석한다.
- min/max와 VMI/CMI로 공급자와 고객의 재고를 동기화한다.
- JIS에서는 차량/오더 sequence와 line-side 도착 순서를 관리한다.

이것은 프로세스·데이터·예외 처리의 표준화에 가깝다. 모든 자재를 한꺼번에 놓고 전체 생산오더의 완전 세트 수를 최대로 하는 전역 최적화가 현장 표준의 필수 산식으로 제시되지는 않는다. [S04][S10][S18][S19]

### 8.2 학술적 매칭·최적화와의 차이

학술 연구는 상보 부품, 공통 부품, 재고 배분, 여러 생산오더의 동시 할당, 수요·납기 불확실성, 비용 목적함수 등을 한 모델로 다루는 데 강점이 있다. 기존 일반 조사 research-loop/results/Q120/webgpt.md에서 이 알고리즘·문헌·오픈소스 계열을 다뤘으므로 여기서는 반복하지 않는다. [S01]

현장 제품은 대체로 다음에 더 가까운 형태를 제공한다.

- 우선순위 규칙
- 시간 범위/time fence
- 오더별 완전/부분/불가 상태
- shortage list
- 예상 공급
- force assign/unassign
- 대체품
- release/hold
- 재고 차이와 공급자 KPI

이 방식은 ERP/MES 운영자에게 설명하기 쉽고, 기존 MRP·피킹·ASN 프로세스와 연결하기 쉽다. 반면 공통 부품을 여러 제품 변형에 어떻게 나누는 것이 전체 라인 정지·지각 비용을 최소화하는지에 대한 전역 최적성을 보장하지 않는다. Oracle 26D 문서도 우선순위 규칙과 수동 강제 할당을 제공하지만, 모든 BOM과 모든 운송 계획을 동시에 최적화한다고 주장하지 않는다. [S18][S19]

### 8.3 실무-학술 간극

| 주제 | 현장 표준/벤더에서 확인되는 관행 | 학술 모델이 추가할 수 있는 것 | TAKT의 주의점 |
|---|---|---|---|
| CTB | 오더별 가용/부분/불가, 계획 시작일 가용성 | 여러 오더의 동시 완전 세트 최적화 | Hard/Projected CTB를 분리 |
| 재고 불균형 | 위치·수량·가치 차이, min/max, 재고 보유일수 | BOM 기준 unmatched stock/value | 재고 정확도와 세트 균형을 혼동하지 않음 |
| 우선순위 | JIS sequence, 오더 우선순위, due/start, 고객 | 전체 비용·지연 위험·공통 부품 기회비용 | 현장 우선순위를 먼저 하드 제약으로 모델링 |
| 공급 불확실성 | forecast, call-off, ASN, ETA, 입고 이벤트 | 확률적 도착·서비스 수준·강건 최적화 | forecast를 확정 입고로 취급하지 않음 |
| 성과 측정 | DA, APSD, 차질 건수, 재고 밴드 준수 | 총비용·OTIF·미완료 오더까지 포함한 실험 | 단일 KPI가 다른 KPI를 희생시키는지 확인 |

핵심 간극은 알고리즘의 복잡성보다 **현장 데이터 상태의 정확성**이다. lot/위치/예약/품질 상태/sequence/ETA가 불완전하면 정교한 최적화도 잘못된 재고를 기준으로 계산한다. 반대로 데이터가 충분해도 우선순위 규칙만 사용하면 공통 부품의 전역 배분이 최적이라는 보장은 없다. [S04][S18][S19]

---

## 9. 공개 데이터·벤치마크·오픈소스와 접근 조건

### 9.1 공개적으로 사용할 수 있는 자료

| 자료 | 공개 범위 | 접근 조건 | 실제로 제공하는 것 |
|---|---|---|---|
| VDA 6.8 | 공식 PDF | VDA QMC 공식 다운로드 링크에서 열람 가능; 저작권은 유지 | 공급망 프로세스 감사 항목 |
| MMOG/LE | 소개/설명 자료 | 전체 평가 플랫폼은 사이트 라이선스; Odette 안내서 기준 EUR 110/site/3 years | 자재관리 평가 프로세스 |
| Odette LK03 | KPI 가이드 | Odette 회원가입 후 무료 다운로드 | 자동차 공급자 KPI 정의와 예시 |
| Odette EDI/Inventory resources | 메시지 설명·가이드 | 일부 자료는 무료 로그인/등록 다운로드 | DELFOR/DELJIT/DESADV/RECADV/INVRPT/IFTSTA 등 데이터 흐름 |
| VDI 4400-2 | 표준 목차·카탈로그 | 전문 유료 | 생산물류 KPI 이름과 상세 정의 |
| VDI 4490 | 카탈로그/요약 | 전문 유료 | 창고 운영 KPI 카탈로그 |
| Fekár(2019) 졸업논문 | 전체 PDF | Open Access, In Copyright | TU Wien 파일럿 공장 디지털 트윈 KPI 대시보드와 VDI KPI 재현 |
| QAD 사례 | 웹 사례 | 공개 열람 | 익명 고객의 집계 수치, raw data 없음 |
| BMW/Škoda 사례 | OEM 보도자료 | 공개 열람 | 물류 설비 규모·운영 방식, BOM 이벤트 데이터 없음 |

[S04][S03][S10][S12][S06][S08][S09][S20][S21][S23][S24]

### 9.2 오픈소스 구현

기존 일반 조사 research-loop/results/Q120/webgpt.md가 Stockpyl, OR-Tools, ERPNext 및 관련 공개 데이터/문제를 이미 다루므로 이 보고서는 같은 구현 목록을 다시 설명하지 않는다. 이번 현장 실무 관점에서 추가로 확인한 것은 **자동차 OEM의 실제 BOM·재고·ASN·JIS 이벤트를 넣어 CTB와 unmatched inventory를 끝까지 계산하는 공개 오픈소스 제품 구현은 not found**라는 점이다. [S01]

Odette의 GTL Generator는 Windows/Linux에서 무료로 쓸 수 있는 라벨 생성 도구지만 공개 소스코드 프로젝트로 확인되지는 않았다. 이는 부품·포장단위 식별을 테스트하는 도구이지, CTB/재고 최적화 엔진은 아니다. [S31][S32]

### 9.3 공개 데이터의 한계

이번 조사에서 공개적으로 확인한 OEM 자료는 물류 규모와 운영 방식에 대한 집계 설명이다. 부품번호별 재고 시계열, lot/위치, BOM revision, 생산오더, due date, ASN/ETA, 실제 입고, line-stop 이벤트를 결합한 익명화 원시 데이터셋은 찾지 못했다. **not found**: BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg의 matched-set/CTB 이벤트 원시 데이터 공개본. [S23][S24]

따라서 공개 벤치마크로는 표준 KPI 정의와 synthetic stress test를 활용하고, 실제 수치 보정은 프로젝트 내부 시뮬레이션 로그나 고객이 허용한 익명 운영 데이터로 해야 한다.

---

## 10. TAKT용 재현 가능한 검증안

### 10.1 검증 목적

검증할 가설은 다음 두 가지다.

- H1: 부품별 재고량을 독립적으로 확인하는 것보다, BOM 수량을 기준으로 완전 세트 수를 계산하면 생산오더의 실제 시작 가능 수량을 더 정확하게 예측한다.
- H2: 예약/할당/품질 보류/확정 입고를 구분하면 동일한 재고를 여러 오더가 동시에 사용할 수 있다고 판단하는 오류를 제거하고, line-stop과 지각을 줄일 수 있다.

이 실험은 VDI 4400-2의 계획 시작일 가용성, Odette LK03의 납품 정확도/생산 차질, VDA 6.8의 재고 차이 분석을 함께 기록한다. 시뮬레이션 실험의 요구사항·검증·실험 계획 문서화에는 VDI 3633-2(2026 draft)와 VDI 3633-3의 실험 계획·평가 범위를 참고할 수 있다. [S04][S07][S10][S25][S26]

### 10.2 Baseline B0

기존 TAKT 동작을 바꾸지 않고 기준선으로 고정한다.

- 공장·부품번호별 현재 재고 수량
- 생산 배치는 수요가 있고 라인이 비어 있으며 모든 필수 구성품이 재고에 있을 때만 시작
- 현재 dispatch/replenishment/production priority 정책 유지
- 재고 lot identity, 별도 품질 상태, CTB reservation ledger를 새로 추가하지 않음
- 비용은 현재의 line-stoppage, tardiness, truck wages/fuel/depreciation, inventory holding 정의를 그대로 사용
- OTIF는 기존 정의대로 run horizon 안에 due인 오더 중 due date까지 닫힌 비율

이는 사용자 제공 프로젝트 명세를 기준선으로 한 것이다. 기존 평가 장부나 정책을 실험 도중 변경하지 않는다.

### 10.3 Treatment T1

새 정책을 한 번에 모두 켜지 말고, 먼저 계측을 추가한 뒤 정책 변경을 분리한다.

**T1-A: 계측만 추가**
- 부품별 available-to-transact, reserved, allocated, picked, quality-hold, in-transit을 별도 기록
- 오더별 BOM revision과 planned start 기준 Hard CTB/Projected CTB 계산
- 완전 세트 수 \(K_j\), unmatched surplus \(U_i\), unmatched value \(V_U\) 기록
- 실제 batch start 직전의 예측 상태와 실제 사용된 부품을 대조
- dispatch 정책은 B0와 동일하게 유지

**T1-B: 우선순위 추가**
- JIS sequence가 있으면 sequence를 우선 제약으로 사용
- sequence가 없으면 기존 오더 우선순위와 planned start/due 순서를 명시적 tie-break로 사용
- 자재 할당은 오더별로 원자적으로 수행해 같은 부품을 여러 오더에 중복 예약하지 않음
- 확정되지 않은 forecast는 Hard CTB에 포함하지 않고 Projected CTB에만 반영
- 부족 오더는 shortage 상태로 표시하고, 예상 공급·ETA가 갱신되면 재계산

T1-A와 T1-B를 분리하면 계측 오류와 정책 개선 효과를 구분할 수 있다.

### 10.4 결정론적 held-out fixture

아래 값은 산업 벤치마크가 아니라 수식과 예약 동작을 확인하기 위한 **합성 테스트 입력**이다.

**제품·오더**

| 오더 | 제품 변형 | 수량 | BOM(제품 1개당) | sequence | due tick |
|---|---|---:|---|---:|---:|
| O1 | Variant X | 4 | A=1, B=1, C=1 | 1 | 120 |
| O2 | Variant Y | 4 | A=1, B=1, D=1 | 2 | 180 |

**시점 0 재고와 입고**

| 부품 | 현재 사용 가능 재고 | O1 필요량 | O2 필요량 |
|---|---:|---:|---:|
| A | 8 | 4 | 4 |
| B | 4 | 4 | 4 |
| C | 4 | 4 | 0 |
| D | 4 | 0 | 4 |

- B=4는 O1과 O2가 공유하는 상보 부품이다.
- 각 오더를 독립적으로 검사하면 O1은 4세트, O2도 4세트가 가능한 것처럼 보일 수 있다.
- 그러나 두 오더의 총 필요 B는 8이고 실제 B는 4이므로 시점 0에 동시에 Hard CTB인 완전 세트는 총 4개뿐이다.
- O1은 sequence 1이므로 B 4개를 우선 할당한다.
- O2는 시점 0에서 Hard CTB가 아니며, B의 추가 입고가 실제로 확인될 때까지 shortage 상태다.
- B=4의 firm ASN ETA는 tick 60으로 입력하되, held-out disruption에서는 실제 도착을 tick 240으로 지연시킨다.
- 30초/tick 기준 tick 240은 2시간, O2 due tick 180은 1시간 30분이므로 O2는 입고 지연 때문에 due 이후에야 완전 세트를 확보한다.

**기대 결과**

1. O1의 Hard CTB 수량은 4, O2의 Hard CTB 수량은 0이어야 한다.
2. O1과 O2를 동시에 각각 4세트 Hard CTB로 표시하면 동일한 B 재고를 중복 계산한 것이므로 실패다.
3. tick 60 ETA는 Projected CTB 정보로만 표시한다. 실제 입고가 tick 240으로 늦어지면 Projected CTB도 즉시 낮춰야 한다.
4. O1이 A4/B4/C4를 사용하면 남는 A4와 D4는 O2용 unmatched inventory가 된다. B가 실제 도착하기 전에는 완전 세트가 아니다.
5. tick 240에 B4가 실제 입고되면 O2는 A4/B4/D4를 사용해 4세트를 만들 수 있다.

### 10.5 Held-out simulation case

결정론적 fixture를 통과한 뒤, 정책을 조정한 board와 다른 board 또는 다른 BOM 제품군을 held-out으로 봉인한다. 예를 들어 개발/튜닝은 Leipzig 계열에서 수행하고, Škoda Mladá Boleslav board의 별도 제품 변형·공급자 지연 패턴은 파라미터 조정에 사용하지 않는다. 보드 선택은 실제 프로젝트 데이터와 실험 예산에 맞춰 사전 등록한다.

- B0와 T1은 동일한 random seed를 쓴다.
- 제안 실험 규모는 개발 보드와 held-out 보드 각각 30개 seed pair다. 이는 표준에서 요구하는 숫자가 아니라 프로젝트 실험 설계 제안이다.
- seed 목록, BOM, 수량, 납기, 공급 지연, 비용, OTIF 정의, acceptance margin을 실행 전에 봉인한다.
- T1-A로 먼저 계측의 정확도를 확인한 뒤, T1-B의 우선순위 변경 효과를 비교한다.
- 30개 pair로 결론이 불확실하면 사전 정의한 규칙에 따라 seed pair를 추가하고, 결과를 본 뒤 임의로 시드를 선택하지 않는다.

### 10.6 기록할 결과

| 지표 | 정의/단위 | 목적 |
|---|---|---|
| APSD | 계획 시작일에 시작 가능한 오더 수 / 전체 계획 오더 수 ×100% | 생산오더 readiness |
| Hard CTB false positive | Hard CTB로 표시했지만 시작 시점에 필수 부품이 부족한 오더 수 | 가장 중요한 모델 오류 |
| Projected CTB calibration | projected ready로 예측한 공급 중 계획 시점 전에 실제 도착한 비율 | ETA 신뢰도 |
| Matched-set ready quantity | BOM 기준 완전 세트 수(products) | 실제 조립 가능 수량 |
| Unmatched inventory value | 완전 세트 배정 후 남는 사용 가능 재고 가치(currency) | 상보 부품 불균형 |
| Inventory bandwidth compliance | min/max 안에 있었던 날짜/관찰점 비율 | 재고 밴드 준수 |
| Delivery Accuracy | LK03 방식의 부품번호별 정확 납품 기간 비율 | 공급자 성과 |
| Production disruptions | 자재 부족 보류·미완성·라인 정지 건수/수량 | 현장 차질 |
| Total cost | 현재 비용 장부(currency) | 경제성 |
| OTIF | run 내 due인 오더 중 due date까지 닫힌 비율(%) | 납기 성과 |

### 10.7 방법을 무효화하는 결과

다음 중 하나라도 발생하면 해당 방법 또는 구현을 무효로 판단한다.

**즉시 무효**
- O1/O2처럼 같은 재고를 공유하는 오더가 동시에 같은 부품 수량을 중복 예약한다.
- 필수 부품 하나라도 부족한데 Hard CTB=true가 된다.
- ASN/ETA만 있고 실물 입고가 되지 않았는데 Hard CTB=true가 된다.
- 품질 보류·격리·만료·다른 오더 예약 수량이 사용 가능 재고에 포함된다.
- JIS sequence가 지정된 오더의 순서가 임의로 바뀐다.

**경제성 무효**
- matched-set 지표는 좋아졌지만 총비용이 프로젝트의 사전 등록된 상대 비용 한계를 넘어서 악화된다.
- OTIF가 사전 등록된 허용 마진보다 악화된다.
- 새로운 법규 위반이나 신규 blocked work order가 생긴다.
- held-out board에서 APSD/불균형 재고 개선이 재현되지 않고, line-stop·tardiness·OTIF도 개선되지 않는다.

**해석상 무효**
- unmatched inventory value가 감소했지만 완전 세트 수, APSD, 실제 생산 시작 가능 수량이 증가하지 않는다. 이 경우 단순히 재고를 소비했거나 다른 위치로 이동했을 뿐, 생산 준비성이 개선된 것이 아니다.
- projected CTB의 예측 실패가 반복되는데도 ETA confidence나 risk 상태를 분리하지 않는다.
- 재고 데이터가 부족한 상태에서 결과를 “현장 CTB 정확도”로 주장한다.

프로젝트의 기존 judging contract에 비용 bound, OTIF margin, 법규 위반, 신규 blocked order 기준이 이미 있다면 그 값을 그대로 사용하고, 실험 결과를 본 뒤 한계를 바꾸지 않는다.

---

## 11. TAKT에 대한 최종 권고

1. **CTB를 오더 단위로 정의한다.** VDI 4400-2의 planned-start availability를 핵심 KPI 후보로 사용하되, Hard CTB와 Projected CTB를 분리한다. [S06][S07][S09]

2. **BOM 기준 완전 세트 수를 추가한다.** 부품별 재고의 합이나 평균이 아니라 \(K_j=\min_i\lfloor A_i/b_{ij}\rfloor\)로 계산한다. 이 식은 프로젝트 제안식이며 공식 산업표준 산식이 아니다. [S07][S09]

3. **재고 정확도와 unmatched inventory를 별도 측정한다.** VDA 6.8 방식으로 위치·수량·가치 차이를 계측하고, 별도로 BOM 완전 세트 후 남는 부품의 unmatched value를 계산한다. [S04]

4. **공급자 성과는 LK03로 따로 측정한다.** 부품번호·측정 기간·요구 수량·요구 시각을 기준으로 Delivery Accuracy를 계산하고, 생산 차질을 보류·미완성·라인 정지로 기록한다. [S10]

5. **예약과 상태를 명시적으로 모델링한다.** Oracle 26D의 available-to-transact/projected available/open/allocated/picked 구분을 참조하고, 같은 재고가 여러 오더에 중복 할당되지 않도록 한다. [S18][S19]

6. **EDI/추적성 이벤트를 연결한다.** DELFOR/DELJIT, DESADV, RECADV, INVRPT, IFTSTA와 운송단위 라벨/UPI를 사용해 계획·출하·운송·입고·재고 이벤트를 분리한다. [S12][S31][S32][S33]

7. **JIS-ready를 CTB와 분리한다.** sequence/차량 참조번호와 시간 슬롯이 맞지 않으면 완전 세트가 있어도 JIS-ready가 아니다. [S10][S23][S24]

8. **공개 수치를 목표로 쓰지 않는다.** AIAG 최대 효과, QAD 고객 사례, BMW/Škoda 설비 규모는 전이 조건이 다르다. TAKT의 목표값은 paired-seed 시뮬레이션과 held-out board에서 검증한다. [S02][S20][S21][S23][S24]

---

## 12. 참고 자료와 전체 URL

아래의 S 번호는 본문 문장·표에 연결된 출처다. 표준은 기관/버전/발행연도를, 논문·졸업논문은 저자/연도/발행처를, 벤더·OEM 자료는 공개 주체와 사례 성격을 표시했다.

| ID | 저자/기관 · 연도 · 자료 | 접근/주의 | 전체 URL |
|---|---|---|---|
| S01 | 기존 프로젝트 일반 조사, Q120 webgpt.md, 2026 | 본 보고서가 반복하지 않은 일반 조사 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q120/webgpt.md |
| S02 | AIAG, MMOG/LE Global Materials Management Operations Guideline/Logistics Evaluation, Version 6 자료/제품 페이지 | 소개 페이지 공개, 전체 평가 도구는 라이선스 | https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
| S03 | Odette, Deploying MMOG/LE / MMOG/LE NP 안내 | 평가 도구의 사이트 라이선스 안내 | https://www.odette.org/uploads/initiatives/mmog_deploying_mmogle.pdf |
| S04 | VDA QMC, VDA 6.8 Process Audit Supply Chain, 공식 PDF, 2024 | 공식 PDF; 저작권 보호 | https://vda-qmc.de/wp-content/uploads/2024/05/VDA-6.8-Yellow-Volume_2024-05-30.pdf |
| S05 | VDA QMC, Newsletter 03/2025, VDA 6.8 초판 표기 | PDF 표지 May 2024와 newsletter December 2024의 발행 표기 차이 | https://vda-qmc.de/wp-content/uploads/2025/03/2025-VDA-QMC_Newsletter.pdf |
| S06 | VDI, VDI 4400 Blatt 2, Logistic Indicators for Production, 2004 | 표준 전문 유료 | https://www.vdi.de/en/home/vdi-standards/details/vdi-4400-blatt-2-logistic-indicators-for-production |
| S07 | VDI, VDI 4400 Blatt 2 Inhaltsverzeichnis/목차 PDF | 공개 목차; 상세 정의서·전체 표준은 별도 | https://www.vdi.de/fileadmin/pages/vdi_de/redakteure/richtlinien/inhaltsverzeichnisse/9555935.pdf |
| S08 | VDI, VDI 4490, Operational Logistics Key Figures from Goods Receiving to Dispatch, 2007 | 전체 지표 전문 유료 | https://www.vdi.de/en/home/vdi-standards/details/vdi-4490-operational-logistics-key-figures-from-goods-receiving-to-dispatch |
| S09 | Fekár, M. (2019), *Development of a personalized real-time KPI dashboard based on a digital twin in the TU Wien industry 4.0 pilot factory*, Diploma Thesis, Technische Universität Wien, reposiTUm, DOI: 10.34726/hss.2019.57904 | Open Access, In Copyright; peer-reviewed journal paper가 아닌 졸업논문 | https://repositum.tuwien.at/handle/20.500.12708/10470 |
| S10 | Odette/AIAG, LK03 *Key Performance Indicators for Automotive Supply Chain Management*, Version 2.01, 2020 | Odette 계정 등록 후 다운로드 | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| S11 | Odette, Inventory Management including VMI, process guidance | 공개 설명; 일부 가이드 로그인/등록 다운로드 | https://www.odette.org/process/inventory-management |
| S12 | Odette, Process Resources, 자동차 공급망 EDI·운영 가이드 목록 | 무료 등록 다운로드가 필요한 자료 포함 | https://www.odette.org/resources/process |
| S13 | Odette/AIAG, *Collaboration Managed Inventory (CMI) Minimum/Maximum*, LA05 | 공개 PDF; 2005 권고 자료 | https://www.odette.org/uploads/resources/document/LA05_Collaboration_Managed_Inventory.pdf |
| S14 | ISO, ISO 22400-2:2014, KPIs for Manufacturing Operations Management — Part 2 | 표준 전문 유료 | https://www.iso.org/standard/54497.html |
| S15 | ISO, ISO/PRF 22400-2, Edition 2, 2026, FDIS approval stage | 2026-11-24 기준 stage 50.00, 아직 발행 전 | https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/75/87563.html?browse=tc |
| S16 | IEC, IEC 62264-2:2026, Edition 3, 2026-03-06 | 표준 전문 유료; 공개 초록·제품 정보 확인 가능 | https://webstore.iec.ch/en/publication/75127 |
| S17 | SEMI, SEMI E32-0997 Material Movement Management (MMM) | Inactive이나 계속 사용할 수 있다고 SEMI가 표시; 유료, member USD 148/non-member USD 193 | https://store-us.semi.org/products/e03200-semi-e32-material-movement-management-mmm |
| S18 | Oracle, *How You Manage Work Order Material Availability Assignments*, Fusion Cloud SCM 26D | 공개 벤더 제품 문서; 소프트웨어 자체는 상용 | https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26d/faumf/how-you-manage-work-order-material-availability-assignments.html |
| S19 | Oracle, *How Work Order Material Availability Rules and Assignments Work Together*, Fusion Cloud SCM 26D | 공개 벤더 제품 문서; 48h는 설정 기본값 | https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26d/faumf/how-work-order-material-availability-rules-and-assignments-work.html |
| S20 | QAD, Automotive Glass Manufacturer inventory-control case study | 벤더 고객 사례; 고객 익명, 원시 데이터·측정 기간 미공개 | https://www.qad.com/case-studies/automotive-glass-manufacturer |
| S21 | QAD, Metalsa case study | 벤더 고객 사례; 집계 결과, 원시 이벤트 데이터 미공개 | https://www.qad.com/case-studies/metalsa |
| S22 | QAD, Tier-1 Automotive Supplier case study | 벤더 고객 사례; 장기 schedule 데이터 사례, 업계 공통 horizon 아님 | https://www.qad.com/case-studies/tier-1-automotive-supplier |
| S23 | BMW Group PressClub, BMW Group Plant Regensburg logistics digitalisation/automation, 2024 | OEM 공식 보도자료; 특정 공장 규모 | https://www.press.bmwgroup.com/global/article/detail/T0445860EN/intelligently-connected-factory%3A-bmw-group-plant-regensburg-drives-digitalisation-and-automation-of-logistics-with-cloud-based-traffic-control-system |
| S24 | Škoda Storyboard, Automatic Small Parts Warehouse at Mladá Boleslav, 2018 | OEM 공식 보도자료; 창고 설비 규모 | https://www.skoda-storyboard.com/en/press-releases/skoda-auto-opens-automatic-small-parts-warehouse-at-main-plant-in-mlada-boleslav/ |
| S25 | VDI, VDI 3633 Blatt 2, Simulation of Systems in Materials Handling, Logistics and Production — Requirements Documentation, 2026 draft | 초안; 최종 발행 표준과 구분 | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-2-simulation-of-systems-in-materials-handling-logistics-and-production-requirements-documentation |
| S26 | VDI, VDI 3633 Blatt 3, Simulation of Systems in Materials Handling, Logistics and Production — Planning and Evaluation of Experiments | 실험 계획·평가 관련 지침 | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-3-simulation-of-systems-in-materials-handling-logistics-and-production-planning-and-evaluation-of-experiments |
| S28 | SAE International, Standards catalogue | 이번 조사에서 직접 CTB/matched-set 산식은 not found | https://www.sae.org/standards |
| S29 | ASTM International, Standards catalogue | 이번 조사에서 직접 CTB/matched-set 산식은 not found | https://www.astm.org/standards.html |
| S31 | Odette, Unique Parts Identification, LG05 Version 3.0, 2021 | 구성품별 고유 식별 권고; PDF 다운로드 | https://www.odette.org/uploads/resources/document/LG05_Unique_Part_Identification_v3.pdf |
| S32 | Odette, Labelling / Global Transport Label, LL08 VDA 4994 | LL08 Version 2.4, 2026-08; GTL Generator는 Windows/Linux 무료 앱 | https://www.odette.org/process/labelling |
| S33 | Odette, Digital Messaging Resources | 자동차 공급망 EDI 메시지 목록과 버전 | https://www.odette.org/resources/digital-messaging |
| S34 | Odette, INVRPT Inventory Report, OM24 Version V1.R1, 2015 | 이전 공개 가이드; 최신 JM08 Version 2025와 구분 | https://www.odette.org/uploads/resources/document/OM24_INVRPT.pdf |

---

## 13. 최종 요약: 이 관점이 TAKT에 바꾸는 것

| 이 관점이 우리 사례에 바꾸는 것 | 근거 출처 |
|---|---|
| CTB를 부품별 Boolean이 아니라 생산오더별 Hard CTB/Projected CTB로 나눈다. | VDI 4400-2, Fekár 2019 [S06][S07][S09] |
| BOM 기준 완전 세트 수와 unmatched inventory value를 별도 계측한다. 공식 표준 산식이 아니라 프로젝트 지표로 표시한다. | VDI 4400-2의 계획 시작일 가용성, VDA 6.8 재고 차이 분석 [S04][S07] |
| 재고를 위치·수량·가치·상태로 기록하고 실물과 시스템 수량을 대조한다. | VDA 6.8 L4.2.3, L6.2.6 [S04] |
| 공급자 납품 정확도는 부품번호·기간·요구 수량·요구 시각 기준으로 계산한다. | Odette/AIAG LK03 [S10] |
| 자재 부족으로 인한 보류·미완성·라인 정지를 별도 기록한다. | Odette/AIAG LK03 [S10] |
| 예약·할당·피킹·예상 공급을 분리하고, 같은 재고가 여러 오더에 중복 할당되지 않게 한다. | Oracle Fusion Cloud SCM 26D [S18][S19] |
| JIS sequence/시간 슬롯을 CTB와 별도의 readiness 조건으로 둔다. | LK03, BMW Regensburg, Škoda Mladá Boleslav [S10][S23][S24] |
| EDI 일정·ASN·운송 상태·입고·재고 보고를 연결해 ETA와 실제 재고를 분리한다. | Odette DELFOR/DELJIT/DESADV/RECADV/INVRPT/IFTSTA 자료 [S11][S12][S33][S34] |
| Min/Max와 VMI/CMI를 재고 상·하한 및 공급자 협업의 운영 패턴으로 참고하되, 수치를 업계 공통값으로 가정하지 않는다. | Odette VMI/CMI, VDA 6.8 [S04][S11][S13] |
| BMW·Škoda·QAD의 공개 숫자는 전이 가능한 목표값이 아니라 사례별 규모·효과로만 사용한다. | BMW, Škoda, QAD 사례 [S20][S21][S22][S23][S24] |
| Held-out board와 동일 seed pair로 검증하고, false-positive CTB·중복 할당·비용·OTIF 악화를 무효화 조건으로 사전 등록한다. | VDI 3633 실험 계획/요구사항 문서 [S25][S26] |

**최종 판단**: 현장 표준은 “완전 세트 최적화 알고리즘”을 제공하기보다 재고 정확도, 생산오더 시작 준비, 공급자 납품 정확도, 차질·에스컬레이션, min/max, 추적성을 표준화한다. TAKT는 이 실무 KPI를 그대로 재현하면서, 그 사이의 공백인 **BOM matched-set 수량과 unmatched inventory value**를 명시적인 프로젝트 지표로 추가하는 것이 가장 타당하다.
