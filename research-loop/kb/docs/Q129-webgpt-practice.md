---
id: Q129-webgpt-practice
question_id: Q129
domain: logistics
source: webgpt-practice
title: 야드 · 도크 순서 시스템 — 슬롯 준수와 라인 커버 중 무엇이 먼저인가
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q129 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q129 · 현장 실무 · 표준 · 벤더
## 야드·도크 시퀀싱 시스템은 무엇을 보고 하역 우선순위를 정하며, 현장에서는 어떤 효과가 측정되는가?

- 조사 기준일: 2026-11-29
- 조사 범위: 자동차·제조 현장의 야드/도크 운영, VDI/VDA/AIAG/Odette 및 관련 ISO·IEC·SEMI 자료, OEM 물류요건, 상용 YMS/TSM 벤더 문서, 현장 사례·산업 보고서, 공개 데이터·오픈소스.
- 선행 문서: 같은 저장소의 \`research-loop/results/Q129/webgpt.md\`를 먼저 읽었다. 그 문서의 일반적인 학술 알고리즘 조사와 이미 다룬 사례를 반복하지 않도록, 이 문서는 표준·현장 규칙·벤더 기능·실측 결과에 집중한다. INFORM의 북미 자동차 제조사 사례는 질문에서 지정한 자료이므로, 그 자료는 우선순위 입력을 확인하는 용도로만 다시 다룬다.
- 판정 태그:
  - **표준/공식 정의**: 표준기관·정부·OEM의 공개 문서에서 직접 확인한 사항.
  - **현장 사례**: 기업 또는 솔루션 벤더가 공개한 도입 전후 수치. 독립 검증·표본·측정 구간이 공개되지 않으면 그 한계를 함께 표시한다.
  - **일반 관행**: 여러 제품·사례에서 반복 확인되는 운영 방식이나 필드.
  - **제안/모델링**: 이 시뮬레이터에 적용하기 위한 정의·식. 표준이나 벤더의 공개 알고리즘이라고 주장하지 않는다.
  - **not found**: 공개 자료에서 정의·수치·가중치·데이터를 찾지 못한 항목.

## 0. 핵심 결론

1. **공통으로 공개된 하역 우선순위 공식은 찾지 못했다.** 슬롯 정시성, 실제 도착/ETA, 적재물의 생산 긴급도를 함께 쓰는 제품과 현장 사례는 있지만, 이를 하나의 가중합으로 계산하는 표준식·보편 가중치·임계값은 **not found**다. [S01][S17][S18][S20][S21][S23]
2. 현장에서 확인되는 입력은 세 종류로 분리된다.
   - **예약/슬롯 정보**: 예약 시간창, 슬롯 용량, 정시 도착 여부, 지각·조기 도착, 예약 변경.
   - **실제 야드 상태**: ETA, 게이트 체크인, 도크 점유, 램프 가용성, 현재 대기열, 직원·지게차·취급 장비.
   - **화물·생산 우선도**: 선적 통지의 품목·수량, JIT/JIS 호출·사용일, 개별 화물 우선순위, 고객 영향, 긴급 출하 여부.
   INFORM은 북미 자동차 제조사 사례에서 예약 슬롯·현재 도착시각·램프 활용률·인력·개별 적재물 우선도를 언급한다. SAP와 Oracle은 각각 야드 작업 큐와 예약 충돌 처리의 별도 우선순위를 문서화한다. [S17][S18][S19][S20][S21]
3. **라인 커버리지는 표준화된 YMS 필드나 공개된 벤더 공식이 아니다.** 자동차 OEM의 JIS/시퀀스 지시에는 차대·부품·수량·시퀀스·라인 세트·사용일 같은 정보가 들어가지만, “이 트럭이 몇 분의 라인 커버리지를 늘리는가”를 계산하는 공개 표준식은 **not found**다. [S08][S09]
4. 가장 직접적인 운영 지침은 VDI 3636 Yard Management다. 다만 공개 범위는 트럭 도착·출발, 야드 계획·통제, 자원 배치 쪽이며, 자재 입고·내부 자재공급 자체를 우선순위 알고리즘으로 표준화하지 않는다. [S01]
5. 현장 수치는 개선 가능성을 보여주지만, 예약 시스템만의 효과로 분리하기 어렵다. 일본 자동차 부품 공장 사례는 대기시간 76% 감소를 보고했지만 도크를 5개에서 7개로 늘리고 예약제를 함께 도입했다. Transporeon의 타 업종 사례도 대기시간·처리시간 개선을 보고하지만, 제조·철강·식품·소비재의 설비·화물·노동 조건이 다르다. [S16][S23]
6. 이 시뮬레이터에는 **예약 계획 → 게이트 도착 → 도크 배정 → 하역 실행**을 별도 결정으로 모델링하고, 라인 커버리지는 ERP/MES·BOM·재고·ASN을 결합해 계산하는 것이 타당하다. 우선순위는 먼저 안전·도크 적합성·인력/지게차 제약을 통과시키고, 그 다음 생산 위험·슬롯 약속·대기 노화(ageing)를 순서대로 적용하는 투명한 계층형 규칙으로 시작할 것을 권한다. 이 규칙은 현장 문서에서 관찰한 입력을 모델링한 제안이지, INFORM·SAP·Oracle의 비공개 알고리즘을 역설계한 결과가 아니다.

---

## 1. 운영상 무엇을 결정하는가?

### 1.1 “하역 우선순위”는 하나의 결정이 아니다

야드·도크 제품에서 적어도 세 가지 의사결정을 구분해야 한다.

| 결정 | 결정 시점 | 질문 | 대표 입력 |
|---|---|---|---|
| 예약/슬롯 배정 | 트럭 출발 전 또는 운송계획 시 | 어느 시간대에 어느 도크/램프를 예약할 것인가? | 요청 시간, 예상 도착, 화물 종류, 도크·작업자·지게차 용량 |
| 게이트 이후 야드/도크 배정 | 실제 체크인 또는 ETA 갱신 시 | 대기 트럭 중 무엇을 어느 도크로 보낼 것인가? | 실제 도착, 예약 이탈, 현재 도크 점유, 트레일러/화물 적합성, 작업자·장비 |
| 하역 작업 디스패치 | 도크·인력·장비가 작업 가능해질 때 | 지금 시작할 작업은 무엇인가? | 생산 긴급도, 적재물 우선도, 대기시간, 준비 상태, 하역시간, 도크 적합성 |

VDI 3636은 트럭의 도착·출발을 계획하고 통제하는 Yard Management 시스템을 다룬다. Transporeon은 슬롯 예약, ETA, 체크인, 동적 재예약, 도크·램프·자원 배치를 연결한다. INFORM의 자동차 제조사 사례도 예약 계획과 실제 트럭·트레일러 이동을 함께 관리한다고 설명한다. 따라서 예약 배정 규칙을 실제 하역 큐의 규칙과 동일시하면 안 된다. [S01][S17][S23]

### 1.2 결정 시점에 관측할 데이터

아래는 현장 시스템 문서에서 확인되는 정보와 이 시뮬레이터에 필요한 정보의 매핑이다.

| 데이터 영역 | 결정 시점에 사용할 필드 | 출처/현장 근거 | 시뮬레이터에서의 의미 |
|---|---|---|---|
| 예약 | 예약 ID, 예약 시작·종료, 예약 도크/램프, 예약 상태, 예약 변경 이력 | Oracle Dock Scheduling, SAP Yard Logistics, Transporeon TSM [S19][S20][S21][S23] | 약속된 도착시간과 용량 예약 |
| 도착 | ETA, GPS/운송사 갱신, 게이트 도착, 체크인 시각, 야드 진입 시각 | INFORM, Transporeon, 일본 MLIT 측정 정의 [S17][S23][S14] | 아직 도착하지 않은 트럭과 이미 대기 중인 트럭 구분 |
| 도크/야드 | 도크·램프 가용성, 현재 점유, 대기열, 트레일러 위치, 체크포인트/도크 도착 상태 | SAP Yard Logistics, Transporeon [S19][S23] | 실제 작업 가능한 도크와 대기 공간 |
| 취급 자원 | 작업자, 지게차, 운전 가능 인력, 취급 장비, 작업 유형, 작업 예상시간 | INFORM, Transporeon [S17][S23] | 하역이 가능한 자원 조합과 처리시간 |
| 운송/화물 | 운송사, 트레일러 유형, 품목번호, 수량, 포장단위, 중량, 팔레트/박스 수, 배치·일련번호 | Volvo CVA Delivery Manual, VDA EDI 메시지 [S04][S05][S09] | 어떤 부품이 어느 공장으로 오는지 확인 |
| 생산·자재 | DELFOR/DELJIT 호출, JIS 순서, 사용일, 라인 세트, 작업지시 due/release, BOM, 가용재고, 확정 입고 | Volvo KEP7, VDA 메시지 구조 [S04][S08] | 하역을 늦췄을 때 라인/작업지시에 미치는 영향 |
| 업무 우선도 | 개별 적재물 우선순위, 긴급 출하, 고객 영향, carrier KPI | INFORM, Knauf/Barilla/Meno20 등 사례 [S17][S23] | 생산·고객 영향과 계약상 우선권 |
| 제약 | 위험물·온도·중량·차량/도크 호환성, 안전·운전자 휴식, 작업 가능 시간 | VDI Yard Management, 운송/현장 운영 문서 [S01][S23] | 우선순위 점수보다 먼저 적용할 하드 제약 |

**결정 시점 정보 원칙:** 시각 \(t\)에서 의사결정을 내린다면, 입력은 \(t\)까지 시스템이 실제로 알 수 있었던 정보의 스냅샷이어야 한다. 미래의 실제 도착시각·실제 하역 완료시각을 우선순위 계산에 넣으면 예측 정책이 아니라 미래정보를 사용한 오라클 정책이 된다. ETA는 그 시점의 예측값으로 기록하고, 실제 게이트/도크 이벤트가 발생하면 새 상태로 갱신한다. 이는 본 보고서의 모델링 제안이다.

### 1.3 시간 이벤트를 분리해서 기록해야 한다

트럭 \(i\)에 대해 다음 시각을 별도로 기록한다.

- \(b_i^s,b_i^e\): 예약 시간창의 시작·종료 시각.
- \(\widehat{g}_i(t)\): 시각 \(t\)에서의 예상 게이트 도착시각(ETA).
- \(g_i\): 실제 게이트 도착 또는 체크인 시각.
- \(d_i\): 실제 도크 진입 시각.
- \(u_i\): 실제 하역 시작 시각.
- \(v_i\): 실제 하역 종료 시각.
- \(x_i\): 게이트/시설 이탈 시각.

이벤트를 합치지 않으면 다음 지표를 분리할 수 있다.

\[
\text{Gate-to-gate dwell}_i=x_i-g_i
\]

\[
\text{Physical wait}_i=u_i-g_i
\]

\[
\text{Dock service}_i=v_i-u_i
\]

\[
\text{Post-unload yard/exit time}_i=x_i-v_i
\]

실제 게이트 대기와 예약보다 일찍 도착해서 기다린 시간은 구분해야 한다. 일본 국토교통성의 공식 산정 지침은 도착시각·시간대 지시가 없으면 도착/체크인부터 하역 시작까지, 지시된 시간보다 일찍 도착하면 지시된 시간부터 하역 시작까지를荷待ち시간으로 계산한다. [S14]

### 1.4 슬롯 정시성, 공급 납품 정밀도, OTIF는 다른 지표다

- **슬롯 정시성(slot adherence)**: 트럭이 자신에게 배정된 예약 시간창에 맞춰 게이트에 도착했는가?
- **공급 납품 정밀도(dispatch/delivery precision)**: 공급업체가 호출된 날짜와 수량에 맞게 납품했는가? Volvo의 공급업체 지침은 날짜와 수량이 모두 맞는 납품을 정밀 납품으로 본다. [S08][S09]
- **시뮬레이터 OTIF**: 사용자가 정의한 것처럼 run 안에 due가 도래한 작업지시 중 due date까지 완료된 비율이다. 이는 트럭의 예약 정시 도착률이나 공급업체 납품 정밀도와 동일하지 않다.

세 지표를 하나로 합치면, 예약을 지킨 트럭이 실제 생산에 도움이 되었는지, 공급업체가 납품 날짜를 지켰는지, 작업지시가 제때 완료되었는지를 구분할 수 없다.

---

## 2. 표준·가이드라인에서 실제로 규정하는 것

### 2.1 VDI 3636 — Yard Management

**가장 직접적으로 관련되는 지침**은 VDI 3636, *Planungs- und Leitsysteme zur Disposition und Steuerung von Lkw-An- und Auslieferungsprozessen – Yard Management*다. VDI의 공개 설명은 트럭 도착·출발 프로세스의 계획과 통제, 야드 관리 시스템을 다룬다. 시스템 지원 범위는 수동 운영부터 수학적 최적화까지다. [S01]

공개 설명에서 확인되는 실무 범위는 다음과 같다.

- 트럭 도착·출발의 사전 계획과 실시간 통제.
- 게이트·야드·도크/램프의 흐름과 혼잡 관리.
- 트럭과 운송단위의 위치·상태 파악.
- 도크·작업자·취급 장비 등 자원 활용과 시간대별 부하 평준화.
- 단순한 수동 배정부터 수학적 최적화까지의 시스템 지원.

중요한 경계가 있다. 공개 지침 설명은 자재의 입고·출고 처리 자체와 내부 자재 공급 조직을 Yard Management 지침의 핵심 범위에서 제외한다. 따라서 VDI 3636을 “라인 커버리지에 따라 부품 트럭을 정렬하라는 표준”으로 인용하면 안 된다. 이 지침은 야드 운영·자원 배정의 근거로 사용하고, 생산 긴급도는 MES/ERP와 연결하는 별도 정책으로 다뤄야 한다. [S01]

**판본 주의:** VDI의 공개 상세 페이지에는 2021-09 판본 표기가 남아 있지만, VDI 카탈로그 목록에는 2025-09 표기가 나타난다. 공개 페이지 간 판본 표기가 일치하지 않아 현재 구매해야 할 최종 판본 날짜는 **not found**다. 구매·감사 문서에는 VDI에 최신 판본을 확인해야 한다. [S01]

### 2.2 VDI 4400 — 조달물류 KPI

VDI 4400 Blatt 1은 조달물류(Logistikkennzahlen für die Beschaffung)의 성과 측정과 비교를 다룬다. 공개 목차·소개에서 확인되는 지표 영역에는 납품 신뢰성, 납품일 신뢰성, 납품일 편차, 수량 신뢰성, 입고 처리시간 및 그 변동이 포함된다. 이는 공급업체·조달 프로세스의 성과를 측정하는 데 유용하지만, 도크의 실시간 하역 순서나 슬롯 우선순위를 지정하는 표준은 아니다. [S02]

VDI 4400의 전체 본문은 유료다. 공개 목차에는 지표의 정의·목적·데이터 출처·산정 규칙을 다루는 구조가 보이지만, 공개 자료만으로 각 지표의 정확한 분자·분모·예외 규칙을 확인할 수는 없다. 이 세부 공식은 공개 범위에서 **not found**다. [S02]

VDI 4490은 입고부터 출고까지 운영물류의 KPI를 다루는 관련 지침이다. 공개 카탈로그만으로 도크 우선순위 알고리즘이나 구체적 슬롯 허용오차를 확인할 수는 없다. [S03]

### 2.3 VDA EDI — 수요·JIT 호출·선적 통지의 데이터 기반

VDA 4901의 자동차산업 데이터 교환 개요는 자동차 공급망에서 사용하는 EDI 메시지의 역할을 구분한다. 관련 메시지 흐름은 다음과 같다. [S04]

| 메시지 | 의미 | 하역 우선순위와의 관계 |
|---|---|---|
| DELFOR / VDA 4984 | 납품 일정·수요 예측 | 향후 수요와 공급 일정의 기반 |
| DELJIT / VDA 4986 | JIT/JIS 호출·단기 납품 지시 | 생산 순서·사용 시점과 연결될 수 있는 정보 |
| DESADV / VDA 4987 | 출하/선적 통지 | 실제 발송 품목·수량·포장·출하 정보를 확인하는 기반 |
| RECADV | 입고 확인 | 실제 수령·불일치 확인에 사용 |

VDA는 2026-10 표기 VDA 4987 V3.2를 공개했으며, 해당 문서는 기존 VDA 4913을 대체한다고 명시한다. VDA 4987은 **Despatch Advice(출하 통지)** 데이터 교환 문서이지, 어느 트럭을 먼저 하역해야 하는지 정하는 도크 우선순위 규칙이 아니다. [S05]

실무적 의미는 분명하다. 야드 시스템은 예약·ETA만으로 화물의 생산상 가치를 알 수 없다. ASN/DESADV의 품목·수량을 DELFOR/DELJIT 또는 MES의 생산 요구·사용일과 연결해야 한다. 하지만 이 연결 결과를 “라인 커버리지 점수”로 만드는 공식은 VDA 메시지 표준에 정의되어 있지 않다. **not found**. [S04][S05]

### 2.4 AIAG/Odette MMOG/LE 및 AIAG M-8-2

AIAG/Odette MMOG/LE은 자동차 공급망의 자재관리·물류 운영 프로세스를 평가하는 가이드라인/평가 체계다. 공개 소개는 공급망 계획, 운영, 고객·공급업체 인터페이스, 물류 성과 관리의 평가 목적을 설명한다. V6가 공개적으로 안내되는 현행 버전이지만, 공개 소개만으로 특정 도크에서 슬롯·도착·라인 커버리지에 부여해야 하는 수치 가중치는 확인할 수 없다. [S06]

AIAG M-8-2, *Key Performance Indicators for Automotive Supply Chain*은 자동차 공급망 KPI 권고 자료다. 공개 상품 소개는 공급업체 납품 성과를 포함한 KPI 사용 목적을 설명하지만, 전체 KPI 산식과 도크 우선순위 공식은 공개되지 않는다. 세부 산식·도크 점수는 **not found**. [S07]

### 2.5 Volvo OEM 물류요건 — 실제 공급업체 성과와 JIS 정보

Volvo Group의 KEP 7 물류요건은 공급업체가 지켜야 할 납품·EDI·시퀀스 납품 규칙을 설명한다. 공개 문서에는 납품 정밀도(Dispatch Precision)의 목표 100%와, 최근 6개월 기준 85% 미만일 때 신규 사업 배정에 불이익이 발생할 수 있다는 공급업체 성과 기준이 기재되어 있다. 이 수치는 **공급업체의 납품 정밀도**에 관한 기준이며, 도크 예약 슬롯 정시율의 허용오차가 아니다. [S08]

Volvo CVA Delivery Manual은 납품일과 수량이 고객 호출과 일치하는 납품을 Dispatch Precision으로 판단하는 방식을 설명한다. 공개 설명을 식으로 다시 쓰면 다음과 같다.

\[
DP(\%)=
100\times
\frac{\text{호출 날짜와 수량이 모두 맞는 납품 건수}}
{\text{평가 대상 전체 납품 건수}}
\]

분모를 “평가 대상 전체 납품 건수”로 쓴 것은 공개 문장의 운영상 재표현이다. 세부 예외·부분 납품·분모 처리 규칙은 공급업체 포털/전체 계약 문서에 있을 수 있으나, 공개 PDF만으로는 **not found**다. [S09]

Volvo KEP 7의 시퀀스 납품 관련 정보에는 차대/차량 번호, 부품 정보, 수량, 일련번호, 라인 세트 번호, 회전/순서 번호, 사용일 등이 포함된다. 이 정보는 “어떤 화물이 어떤 생산 순서와 사용 시점에 필요한가”를 파악할 수 있는 실제 자동차 공급망 데이터의 예다. 다만 이 문서 역시 도크 큐에서 몇 점을 더할지 정하지 않는다. [S08]

Volvo CVA Delivery Manual에는 누락 부품으로 인한 생산 라인 정지와 분당 생산 손실을 공급업체 책임 비용으로 취급하는 항목도 나타난다. 이는 자동차 공급망에서 라인 정지의 경제적 중요성을 보여주는 계약/품질 관행이지만, 하역 우선순위의 계산식은 아니다. [S09]

### 2.6 ISO·IEC·SEMI·ASTM·SAE의 경계

| 문서/기관 | 공개 범위에서 확인되는 역할 | 도크 하역 우선순위 |
|---|---|---|
| ISO 22400-1/-2 | 제조운영관리(MOM)의 KPI 프레임워크와 지표 정의 | 외부 트럭 야드 우선순위 규정은 아님 [S10] |
| IEC 62264 | 기업 계획/물류와 제조운영관리·제어 시스템 간 통합 모델 | 하역 큐 점수나 슬롯 가중치 규정은 아님 [S11] |
| SEMI E87 | 반도체 장비·캐리어 관리, 장비 포트에서의 캐리어 이동·상태 | 도로 트럭·자동차 공장 도크와 다른 범위 [S12] |
| ASTM | 공개 검색에서 자동차 공장 트럭의 슬롯·도크 하역 우선순위를 직접 규정하는 표준 **not found** | not found |
| SAE | 공개 검색에서 자동차 공장 트럭의 슬롯·도크 하역 우선순위를 직접 규정하는 표준 **not found** | not found |

ISO 22400은 제조운영관리 KPI를 표준화하는 데 유용하고, IEC 62264는 기업·제조운영·제어 계층 간 데이터 통합을 설명한다. 둘 다 야드 시스템에 재고·생산 데이터를 전달하는 아키텍처의 배경은 될 수 있지만, “정시 슬롯 트럭과 라인 커버리지 20분인 트럭 중 무엇을 먼저 내릴 것인가”를 규정하지 않는다. [S10][S11]

SEMI E87은 반도체 장비의 Carrier Management 표준이다. 웨이퍼 캐리어·장비 포트의 관리 문제이지, 자동차 공장 외부에서 도로 트럭을 어느 도크에 먼저 배정할지 정하는 표준이 아니다. [S12]

### 2.7 일본 물류효율화법 — 대기시간의 공식 측정 규칙

일본 국토교통성의 물류효율화법 포털은 운송 1회 기준 대기·하역 등 시간의 목표를 2시간 이내, 1회 인수인계마다 원칙적으로 1시간 이내로 설정한다. 이는 모든 산업·국가에 적용되는 도크 예약 허용오차가 아니라 일본의 운송·하역 효율화 목표다. [S13]

공식 FAQ의 대기시간 산정은 예약시간과 실제 도착의 관계를 명시한다. 일본 국토교통성의 별도 가이드라인은 예약 시스템을 단순 설치하는 데 그치지 말고, 운송사 배송 일정에 맞춘 예약시간 조정·예약률 향상, 물량에 맞는 하역 공간, 지게차·작업자 배치를 함께 하라고 안내한다. [S14][S36]

1. 도착시각/시간대 지시가 없으면, 트럭이 집하·배송 장소 또는 주변 장소에 도착한 시각(도착 후 즉시 접수하면 접수시각)부터 하역 시작까지다.
2. 도착 지시가 있고 트럭이 지시된 시간창보다 일찍 도착하면, 실제 도착시각이 아니라 **지시된 시간창의 시작**부터 하역 시작까지다.
3. 지시된 시간창 안에 도착하면 실제 도착/접수시각부터 하역 시작까지다.
4. 지시된 시간창 종료 후 도착하면 실제 도착/접수시각부터 하역 시작까지다. 다만 운송사·운전자 사정으로 지시시각을 넘겨 발생한 대기나 휴식시간은 산정에서 제외하는 규칙이 있다.

하역 등 시간은 하역·검품·포장·입출고·분류·라벨 부착 등 운전 외 부대업무의 시작부터 종료까지로 정의한다. 따라서 물리적 게이트 대기와 정부 보고용 대기시간을 같은 변수로 저장하지 말고, 필요하면 별도 산정해야 한다. [S14]

일본 정부의 2026-07-10 발표는 2025년 4~8월의 통상기 대표 운행을 조사했고, 1회 운행당 평균 대기·하역 등 시간은 2시간 2분이었다. 세부 평균은 대기 1시간, 하역 48분, 부대작업 14분이며, 2025년 조사 표본은 315건이다. 조사 대상은 실제 운송을 하는 일반 화물 자동차 운송사업자이며, 이는 자동차 공장만의 수치가 아니다. 2024년도 조사 대비 1시간 16분 감소했다고 발표했지만, 조사 시기와 표본이 연도별로 달라 동일 운송을 추적한 패널 비교로 보아서는 안 된다. [S15]

시뮬레이터의 30초 틱으로 환산하면 1시간은 120틱, 2시간은 240틱, 2시간 2분은 244틱이다. 일본 보드의 외부 기준 비교에는 사용할 수 있지만, 독일·미국·한국 보드의 법적 기준으로 그대로 복사하면 안 된다.

### 2.8 일본 정부의 예약 시스템 도입 지침

일본 국토교통성은 예약 접수 시스템을 단순 도입하는 것만으로 충분하지 않으며, 관계 운송사의 배송 일정에 맞춘 예약시간 조정과 예약 이용률 향상으로 실제 대기시간을 줄여야 한다고 명시한다. 또한 물량에 맞는 하역 공간 확장, 지게차·작업자 배치를 함께 권고한다. 이는 MD Logis 사례에서 도크 수 증설과 예약제를 함께 적용한 이유와 일치한다. [S36]

---

## 3. 벤더 문서에서 확인되는 실제 우선순위 입력

### 3.1 INFORM SYNCROSUPPLY — 자동차 제조사 사례

질문에서 지정한 INFORM의 북미 자동차 제조사 사례는 야드와 공장 내부 트레일러 이동을 함께 다룬다. 공개 설명에서 확인되는 입력·운영 요소는 다음과 같다. [S17]

- 예약된 시간 슬롯.
- 현재 트럭 도착시각/도착 예측.
- 램프 활용률과 현재 점유.
- 가용 직원·인력.
- 지게차 등 취급 장비 가용성.
- 개별 적재물/운송의 우선순위.
- 도착 지연이나 램프 점유 변화에 따른 계획 조정.
- 외부 트럭의 도착·하역과 공장 내부 트레일러 이동을 구분하고, 내부 운송 주문을 내부 운전자에게 배정하는 운영.

이 자료가 보여주는 것은 “예약시간만 보고 FIFO를 한다”는 단순 방식이 아니라는 점이다. 예약과 현재 상태, 자원, 개별 화물 우선도가 함께 입력된다. 그러나 공개 사례에는 다음이 없다.

- 각 입력의 정확한 가중치.
- 슬롯 정시성·실제 도착·적재물 우선도의 상대 순위.
- 라인 커버리지의 정의 또는 계산식.
- 목적함수와 제약식의 전체 목록.
- 북미 자동차 제조사 현장의 도입 전후 대기시간·라인 정지·OTIF 수치.

따라서 이 사례의 측정 효과는 공개 자료에서 **not found**다. “AI 최적화”라는 제품 설명을 특정 가중합이나 최적성 보장으로 바꾸어 해석해서는 안 된다. [S17]

INFORM의 2026년 일반 도크 스케줄링 안내도 예약 슬롯을 실제 운영에 연결하고, 실시간 상태·ETA·관련 사업자 간 정보 공유를 개선하는 방향을 설명한다. 다만 이 자료 역시 공개 가중치나 라인 커버리지 산식을 제시하지 않는다. [S18]

### 3.2 SAP Yard Logistics — 야드 작업 큐의 우선순위

SAP Yard Logistics 문서는 야드 작업 큐를 구성하고, 큐에 들어간 작업을 우선순위에 따라 처리하는 기능을 설명한다. 공개 문서의 큐 분류에는 작업 활동 유형과 출발/도착 저장유형 등의 조건이 사용되고, 작업 우선순위에는 계획 시작시각(Planned Start Date)이 쓰인다. [S19]

이것은 중요한 구분을 보여준다.

- SAP의 **야드 작업 큐 우선순위**는 작업 실행·처리 순서를 정하는 기능이다.
- 이것만으로 특정 트럭의 적재물이 생산라인을 몇 분 지탱하는지 계산하지 않는다.
- 생산 우선순위를 쓰려면 별도 ERP/MES·물류 데이터와 작업/운송 주문을 연결해야 한다.

SAP Yard Logistics는 트럭/운송단위의 상태도 구분한다. 공개 문서에서 예약/계획, 체크포인트 도착, 도크 도착, 도크 출발 등의 상태를 구별하므로, 단일 “arrival time”으로 모든 이벤트를 대체하면 야드 대기와 도크 체류를 구분할 수 없다. [S19]

### 3.3 Oracle Transportation Management — 예약 충돌과 슬롯 선택

Oracle Dock Scheduling 문서는 예약 가능 시간과 자원 용량을 계획하는 기능을 설명한다.

- 예약에 사용되는 도크/자원에는 활동시간(Activity Time)과 슬롯 시간 간격(Slot Time Interval)을 설정할 수 있다.
- 시스템은 작업/정차의 활동시간과 슬롯 간격을 사용해 예약이 차지할 슬롯 수를 결정한다.
- Appointment Priority를 사용하도록 설정한 경우, 시간창 내에 가능한 예약을 만들 수 없을 때 낮은 우선순위 예약을 밀어내거나 재예약하는 방식으로 예약 충돌을 처리할 수 있다.
- 이 우선순위는 예약 계획의 충돌 해소 기능이다. 공개 문서만으로 실제 게이트 도착 이후 하역 실행 큐가 같은 순서로 처리된다고 볼 수 없다. [S20][S21]

Oracle의 예약 옵션 표시에는 예약 날짜, 상시 예약 여부, 도어 선호도, 시간, 그룹 ID, 자원 ID 등 예약 후보를 정렬하는 기준이 문서화되어 있다. 이는 **예약 후보 선택 순서**이지, 라인 정지 위험을 고려한 하역 우선순위라고 해석해서는 안 된다. [S21]

Oracle의 Appointment Start Time Tolerance 속성은 0~59분 범위에서 설정되며, 슬롯 시간 간격의 절반을 넘지 않도록 제한하는 설정을 문서화한다. 이 값은 예약 옵션을 찾을 때 이미 시작된 슬롯을 허용하는 제품 설정이다. 모든 산업의 “정시 도착 허용오차”나 권장 기준이 아니다. [S22]

### 3.4 Transporeon Time Slot Management — 자원 용량과 운송 데이터

Transporeon의 Dock Delays 보고서는 TSM의 운영을 다음처럼 설명한다. [S23]

- 예약 시간대별 트럭 도착을 분산한다.
- 정확한 ETA와 운전자 체크인을 관리한다.
- 도크·램프 가용성과 작업에 배정된 자원을 관리한다.
- 운송 데이터, 선적 데이터, 하역 요구, 자원 가용성으로 필요한 작업시간을 정한다.
- 계획된 시간과 실제 진행상태를 맞추고, 필요하면 동적으로 재예약한다.
- 고객/운영자가 정의한 업무 규칙과 용량을 적용한다.

공개 사례에서 우선도 기준도 일부 확인된다.

- Barilla는 운송사 KPI가 좋은 운송사를 우선할 수 있다고 설명한다.
- Meno20은 판매점(POS)에 긴급 납품이 필요한 선적을 우선할 수 있다고 설명한다.
- ArcelorMittal은 더 나은 적재 계획과 시퀀싱을 통해 대기시간을 줄였다고 설명한다.

따라서 실제 우선도는 생산 긴급도 하나만이 아니라 운송사 성과·고객 영향·긴급 납품·시간 약속 등 기업이 정한 비즈니스 규칙을 포함할 수 있다. [S23]

### 3.5 실무 입력의 정리

| 입력 | 현장 사용 근거 | 우선순위에서의 역할 | 표준 가중치 |
|---|---|---|---|
| 슬롯 정시성 | INFORM, Oracle, Transporeon, 일본 MLIT 측정 규칙 [S14][S17][S20][S23] | 예약 약속·공정성·도크 계획 준수, 지각/조기 도착 처리 | not found |
| 실제 게이트 도착/ETA | INFORM, Transporeon, SAP 상태 이벤트 [S17][S19][S23] | 도착 전 ETA 기반 계획, 도착 후 실제 대기열 관리 | not found |
| 라인 커버리지/자재 긴급도 | INFORM의 개별 적재물 우선도, Volvo JIS 사용일·시퀀스 필드 [S08][S17] | 생산중단 또는 작업지시 착수 가능성의 대리 변수 | 공개 계산식 not found |
| 도크/램프 적합성 | VDI, SAP, Oracle, Transporeon [S01][S19][S20][S23] | 불가능한 작업을 제외하는 하드 제약 | 점수보다 제약으로 적용 |
| 인력·지게차·취급 자원 | INFORM, Transporeon [S17][S23] | 실제 하역 가능성과 처리시간 산정 | not found |
| 운송사 KPI | Barilla 사례 [S23] | 운송사 서비스 성과/예약 준수에 따른 차등 처리 | not found |
| 고객·긴급 납품 영향 | Meno20 사례 [S23] | 고객 품절/긴급 배송 등 서비스 우선도 | not found |

**핵심:** 공개 문서에서는 슬롯·ETA·자원 가용성은 구체적인 시스템 필드로 확인되지만, “라인 커버리지”는 대개 개별 적재물 우선도·JIT/JIS 사용일·고객 영향 같은 사업 규칙으로 나타난다. 라인 커버리지의 시간 단위 정의, 산식, 상대 가중치는 **not found**다.

---

## 4. 현장 보고 수치와 이전 가능한 범위

### 4.1 일본 자동차 부품 제조공장: 예약제와 도크 증설

MDロジス의 2026-08-17 공식 게시물은 자동차 부품 제조공장에 대한 예약식 트럭 접수 도입 사례를 보고한다. [S16]

| 공개된 항목 | 수치/상태 |
|---|---:|
| 도입 전 도크 | 5개 |
| 도입 후 도크 | 7개 |
| 피크 도착 | 30분당 6.1대 |
| 도입 전 평균 대기 | 17분 |
| 평균 상하차 작업 | 18분 |
| 예약 대상 비율 | 95% |
| 공장 직접 예약 | 40% |
| 공급업체 예약 | 60% |
| 월간 사무 작업 절감 | 약 200시간 |
| 보고된 대기시간 개선 | 76% 감소 |

이 사례의 운영상 중요한 점은 기존의 선착순 중심 접수에서 예약제로 전환하고, 공급업체가 직접 예약하는 차량도 예약 범위에 포함했다는 것이다. 예약률이 95%까지 올라가면 도착 시각의 변동을 도크 용량에 맞춰 평준화할 수 있다. [S16]

**전이 한계:**

- 도크를 5개에서 7개로 늘리는 물리적 용량 변경과 예약 시스템 도입이 함께 이뤄졌다. 따라서 76%를 예약 알고리즘 단독 효과로 볼 수 없다.
- 도입 후 절대 평균 대기시간은 공개 자료에서 **not found**다.
- 76% 감소의 정확한 표본 기간, 표본 수, 대기시간 분모/측정 이벤트 경계는 공개 자료에서 **not found**다.
- 라인 커버리지에 따른 우선순위 점수나 하역 큐 가중치는 보고되지 않았다.

이 사례는 자동차 부품 공장에서 예약 커버리지와 물리적 도크 용량이 함께 중요하다는 증거로는 유용하지만, 생산 긴급도 알고리즘의 검증 자료는 아니다. [S16]

### 4.2 Transporeon 사례 — 철강·소비재·식품

Transporeon의 Dock Delays 자료는 TSM 고객 사례를 제시한다. 이 자료는 솔루션 벤더가 발행한 사례집이므로, 독립 감사된 비교실험이 아니라 **벤더 보고 성과**로 분류한다. 일부 사례는 회사명·표본·측정기간을 공개하지 않는다. [S23]

| 기업/업종 | 공개된 결과 | 우선순위/운영 요소 | 전이 한계 |
|---|---|---|---|
| ArcelorMittal Hamburg, 철강 | 대기시간 30% 감소, 리드타임 90분 미만, 다른 Transporeon 제품과 함께 연간 €120,000 비용 절감, 연간 최대 460시간 업무 절감 | 적재 계획·시퀀싱, 운전자 SMS, 셀프 등록, 문서처리 간소화 | 비용·인력효과는 TSM 외 다른 제품과 함께 보고됨 |
| Essity, 헬스케어/소비재 | 대기시간 20% 감소, 평균 턴어라운드 10~15% 개선 | 게이트 프로세스와 성과 추적 개선 | 기준 기간·표본 수·절대 대기시간 not found |
| 익명 철강 생산자 | 60분 미만 처리 비율 34%→70%, 3시간 초과 비율 40% 초과→4%, 백로그 제거 | 시간대별 트럭 도착을 고르게 배분 | 회사명, 표본 수, 측정 기간 not found; 내부 연구 자료를 인용 |
| Meno20, 냉장·냉동 물류 | 평균 2~4시간 대기에서 40분 조금 넘는 수준으로 감소 | 판매점 긴급 납품(POS) 선적 우선 처리, 창고·인력 용량 계획 | 식품 콜드체인·유통 허브이므로 자동차 공장과 작업 조건이 다름 |
| Barilla, 식품 | 체선/대기 관련 비용 20% 감소 | KPI가 좋은 운송사를 우선할 수 있음 | 비용 감소를 도크 큐 알고리즘 단독 효과로 분리할 수 없음 |
| Pfeifer, 목재/건축자재 | 차량당 처리시간 최대 30분 감소 | 06:00~16:00 시간대에 도착을 분산, 운송 일정 디지털화 | 건축 현장 납기·하역 조건으로 자동차 공장에 직접 적용 불가 |

출처는 Transporeon, *Dock Delays: The true costs and how to cut them*, 고객 사례와 익명 고객의 내부 연구를 인용한 벤더 보고서다. [S23]

여기서 시뮬레이터에 가져올 수 있는 것은 개선율 자체보다 **측정할 이벤트와 입력**이다.

- 예약률, 슬롯 정시 도착률, ETA 오차.
- 시간대별 도착 분포와 도크별 백로그.
- 도크/램프별 가동률.
- 대기시간과 하역시간을 분리한 분포.
- 작업자·지게차 가용성과 유휴시간.
- 긴급 고객/생산 목적의 예외 우선순위.
- 운송사별 예약 준수와 정시성.

### 4.3 일본 전국 운송시간 기준과 현장 사례의 차이

일본 국토교통성의 2025년도 조사에서 1회 운행당 대기·하역 등 시간은 2시간 2분이었다. 세부 평균은 대기 1시간, 하역 48분, 부대작업 14분이다. 이 수치는 도크 앞 대기만을 뜻하지 않고, 운행당 대기·하역·부대작업의 합이다. [S15]

일본 정책 목표는 1회 운행당 대기·하역 등 2시간 이내, 1회 인수인계마다 원칙적으로 1시간 이내다. 현장 KPI로 사용할 때는 도크 대기 \(u_i-g_i\)와 하역 \(v_i-u_i\), 부대작업을 따로 기록해야 정부 지표와 비교할 수 있다. [S13][S14]

### 4.4 수치 전이 판단

| 관측된 수치 | 우리 모델에 사용할 수 있는 방식 | 그대로 복사하면 안 되는 이유 |
|---|---|---|
| 자동차 부품공장 대기 76% 감소 [S16] | 예약률·도크 수·도착 피크를 포함한 스트레스 시나리오 | 도크 증설과 예약제의 효과가 분리되지 않음 |
| ArcelorMittal 대기 30% 감소 [S23] | 도크/램프 계획과 운전자 체크인 개선의 비교 참고 | TSM 외 다른 제품의 영향이 포함됨 |
| Essity 대기 20% 감소 [S23] | 게이트 프로세스·성과 추적의 효과 범위 참고 | 표본·측정기간·절대값이 공개되지 않음 |
| Meno20 2~4시간→40분 조금 넘음 [S23] | 긴급 납품 우선도와 예약 평준화의 스트레스 비교 | 콜드체인 유통 허브, 자동차 생산과 다른 서비스 시간 |
| 익명 철강 60분 미만 34%→70% [S23] | 체류시간 분포의 꼬리 개선을 측정할 참고 | 회사·표본·기간·이벤트 경계가 not found |
| 일본 1회 운행당 2시간 2분 [S15] | 일본 보드의 운행/대기+하역 기준 비교 | 공장 도크 대기만의 평균이 아님 |

따라서 공개된 20~76%를 우리 시뮬레이터의 예상 개선율로 쓰면 안 된다. 우리 모델은 도크 수, 도착 분포, 작업자·지게차, 하역시간, JIT/JIS, 생산 소비량, 운송거리와 run horizon이 다르다. 위 수치는 **현장 운영의 방향성과 스트레스 조건**으로만 사용해야 한다.

---

## 5. 표준식이 없는 부분을 위한 운영 정의와 모델 식

이 절의 식은 표준·벤더가 공개한 공통 공식이 아니라, 관측 가능한 현장 이벤트를 시뮬레이터에서 재현하기 위한 제안이다.

### 5.1 슬롯 정시성

트럭 \(i\)의 예약 시간창을 \([b_i^s,b_i^e]\), 실제 게이트 도착시각을 \(g_i\), 조기·지각 허용오차를 각각 \(\delta_E,\delta_L\)라 하자.

\[
SA_\delta =
\frac{
\sum_{i\in \mathcal B}
\mathbf{1}
\left[
b_i^s-\delta_E \le g_i \le b_i^e+\delta_L
\right]
}{
|\mathcal B|
}
\]

- \(SA_\delta\): 슬롯 정시 도착률, 무차원 비율 또는 %.
- \(\mathcal B\): 예약이 있고 실제 도착 여부를 확인할 수 있는 트럭 집합.
- \(b_i^s,b_i^e,g_i,\delta_E,\delta_L\): 분 또는 틱.
- 예약이 없는 트럭은 이 분모에 넣지 말고 별도 “비예약 도착률”로 기록한다.
- 허용오차는 공장/계약 정책으로 설정한다. 전 산업 공통값은 **not found**다.

Oracle의 0~59분 예약 시작 허용 설정은 특정 예약 후보 탐색 기능의 구성값이지, 위 식의 보편적인 \(\delta_E,\delta_L\) 표준값이 아니다. [S22]

### 5.2 대기·하역·체류 지표

물리적 대기시간은 다음과 같이 정의한다.

\[
W_i^{physical}=u_i-g_i
\]

예약시간보다 일찍 도착한 경우의 계획 대기시간은 다음과 같다.

\[
W_i^{scheduled}=\max(0,b_i^s-g_i)
\]

예약 시작 이후의 추가 대기시간은 다음과 같이 나눌 수 있다.

\[
W_i^{queue}=u_i-\max(g_i,b_i^s)
\]

단, \(u_i\)가 \(g_i\) 또는 \(b_i^s\)보다 앞서는 비정상 이벤트는 데이터 오류로 처리해야 한다. 위 분해는 물리적 대기와 예약 때문에 기다린 시간을 분리하기 위한 시뮬레이터 정의다.

일본 정부 보고용 산정과 비교하려면 \(W_i^{MLIT}\)를 별도로 계산한다.

\[
W_i^{MLIT}=
u_i-\begin{cases}
g_i^{check}, & \text{시간 지시 없음}\\
b_i^s, & g_i<b_i^s\\
g_i^{check}, & b_i^s\le g_i\le b_i^e\\
g_i^{check}, & g_i>b_i^e
\end{cases}
\]

여기서 \(g_i^{check}\)는 도착 후 즉시 접수한 경우 접수시각이다. 운송사/운전자 사정으로 지시시간을 넘겨 발생한 대기, 휴식시간 등 일본 공식 예외는 별도 플래그로 제외한다. 이 식은 일본 MLIT FAQ의 문장을 수식으로 옮긴 것이다. [S14]

하역 서비스 시간과 시설 체류시간은 각각 다음과 같다.

\[
P_i=v_i-u_i
\]

\[
D_i=x_i-g_i
\]

- \(P_i\): 실제 하역·취급 서비스 시간.
- \(D_i\): 게이트 진입부터 시설 이탈까지의 체류시간.
- 모든 시간은 분 또는 30초 틱으로 통일한다.

### 5.3 도크·작업자·지게차의 용량 제약

트럭 \(i\)가 도크 \(d\)를 사용하는지 나타내는 이진변수를 \(x_{id}\), 도크 진입·하역 시작을 \(u_i\), 하역시간을 \(P_i\), 도크 수를 \(m\)이라 하자.

\[
\sum_{d\in D_i}x_{id}=1
\]

여기서 \(D_i\)는 트럭·화물과 호환되는 도크 집합이다. 위험물·온도·차량 유형·중량·하역 방식이 맞지 않는 도크는 \(D_i\)에서 제외한다.

자원 \(r\)의 시각 \(t\) 가용 용량을 \(C_r(t)\), 작업 \(i\)가 요구하는 자원량을 \(a_{ir}\)라 하면,

\[
\sum_{i:\,u_i\le t<v_i} a_{ir}\le C_r(t)
\]

로 표현할 수 있다. \(r\)은 지게차, 하역 작업자, 도크, 특수 장비 등이 될 수 있다. Transporeon과 INFORM은 도크·램프·작업자·지게차·자원 가용성을 함께 계획하는 기능을 설명한다. [S17][S23]

슬롯 간격을 \(\Delta\), 예상 작업시간을 \(P_i\)라 할 때, 슬롯 점유 수를 \(\lceil P_i/\Delta\rceil\)로 두는 것은 자연스러운 이산화 모델이다. Oracle은 활동시간과 슬롯 간격을 사용해 예약이 차지할 슬롯 수를 결정한다고 설명하지만, 정확한 내부 반올림 구현식은 공개 문서에서 **not found**다. 따라서 위 ceiling 식은 우리 모델의 명시적 가정으로 기록한다. [S20]

### 5.4 라인 커버리지: 표준이 아니라 MES/ERP에서 계산할 파생 변수

라인 커버리지를 단순히 “트럭에 실린 수량”으로 정의하면 생산상 긴급도를 반영하지 못한다. 부품 \(k\)의 현재 재고와 확정 입고, 예정 소비를 사용해야 한다.

- \(I_{pk}(t)\): 공장 \(p\)에서 시각 \(t\)에 사용 가능한 품목 \(k\) 재고(개/박스/팔레트 중 하나로 통일).
- \(D_{pk}(t,t+h)\): \(t\)부터 \(t+h\)까지의 예정 소비량(동일 수량 단위).
- \(R_{pk}^{firm,-i}(t,t+h)\): 후보 트럭 \(i\)를 제외한 확정 입고량.
- \(q_{ik}\): 트럭 \(i\)에 실린 품목 \(k\)의 수량.
- \(\widehat{a}_i(t)\): 트럭 \(i\)의 화물이 공장 재고로 실제 사용 가능해질 것으로 예상되는 시각. ETA + 대기 예상 + 하역 예상 + 입고 처리시간을 포함한다.

후보 트럭 \(i\)를 제외한 품목 \(k\)의 예상 품절시각은 다음과 같이 정의할 수 있다.

\[
T_{pk}^{short,-i}(t)=
\inf\left\{
h\ge0:
I_{pk}(t)+R_{pk}^{firm,-i}(t,t+h)-D_{pk}(t,t+h)<0
\right\}
\]

후보 트럭이 실재고로 사용 가능해질 때까지의 품절 여유(slack)는 다음과 같다.

\[
\sigma_i(t)=
\min_{k:q_{ik}>0}
\left[
T_{pk}^{short,-i}(t)-(\widehat{a}_i(t)-t)
\right]
\]

- \(\sigma_i>0\): 후보 화물이 사용 가능해지기 전까지 예측 품절은 발생하지 않는다.
- \(\sigma_i\approx0\): 화물 사용 가능 시각과 품절 예상시각이 근접해 긴급하다.
- \(\sigma_i<0\): 화물이 사용 가능해지기 전에 품절이 예상된다. 이미 늦은 상태일 수 있으므로, 이 트럭을 먼저 내리는 것만으로 해결되는지 다른 대체 입고/생산 대안도 확인해야 한다.
- 단위는 분 또는 틱이다.

그러나 이 식은 품목별 위험만 본다. 사용자의 공장은 모든 필수 부품이 준비되어야 배치를 시작하므로, 작업지시 단위의 “배치 잠금 해제” 효과도 계산해야 한다.

작업지시 \(w\)의 필수 BOM 부품 집합을 \(K_w\), 품목 \(k\)에 필요한 수량을 \(B_{wk}\), 후보 트럭 \(i\) 하역 후 시각 \(t'\)의 가용재고를 \(I_{pk}^{+i}(t')\)라 하면,

\[
Ready_w^{+i}(t')=
\prod_{k\in K_w}
\mathbf{1}\left[I_{pk}^{+i}(t')\ge B_{wk}\right]
\]

\[
Unlock_i(t)=
\sum_{w\in W_{due}}
Q_w
\cdot
\mathbf{1}\left[
Ready_w^{+i}=1
\land
Ready_w^{-i}=0
\right]
\]

- \(Ready_w^{+i}\): 트럭 \(i\)를 하역한 뒤 작업지시 \(w\)가 시작 가능한지 여부.
- \(Ready_w^{-i}\): 후보 트럭을 제외했을 때 작업지시 \(w\)가 시작 가능한지 여부.
- \(Q_w\): 작업지시 수량.
- \(Unlock_i\): 후보 트럭이 실제로 새로 시작 가능하게 만드는 작업지시 수량.

이 정의는 사용자의 “모든 필수 부품이 있어야 배치가 시작된다”는 시뮬레이터 규칙에 맞춘 제안이다. 표준·벤더 문서에서 동일한 라인 커버리지 공식은 **not found**다. Volvo JIS 필드와 VDA EDI는 이 계산에 필요한 품목·수량·사용일·시퀀스 데이터를 제공할 수 있지만, 계산 자체는 MES/ERP 재고·BOM·생산계획이 필요하다. [S04][S05][S08]

### 5.5 권장 우선순위: 가중합보다 계층형 규칙부터

공개 벤더 문서에는 입력 목록은 있으나 정확한 가중치가 없다. 처음부터 다음과 같은 임의 가중합을 쓰는 것은 권하지 않는다.

\[
Score_i=w_1SA_i+w_2ETA_i+w_3Coverage_i+\cdots
\]

가중치 \(w_j\)의 현장 표준값은 **not found**이고, 각 입력의 단위와 의미도 다르다.

대신 아래와 같은 계층형 우선순위로 시작하는 편이 감사와 재현이 쉽다.

1. **하드 제약 필터:** 도크 호환성, 안전·위험물, 트레일러 유형, 작업자·지게차, 운전자 근무·휴식, 하역 준비상태.
2. **생산 위험:** 하역 후 품절을 막거나 due 작업지시의 배치를 새로 시작 가능하게 만드는 적재물 우선.
3. **예약 약속:** 슬롯 안에 도착한 예약 트럭을 약속된 시간창에서 지나치게 밀어내지 않음. 지각·조기 도착은 별도 예외 정책으로 처리.
4. **대기 노화(ageing):** 같은 생산 긴급도·예약 상태라면 오래 기다린 트럭을 우선해 기아(starvation)를 방지.
5. **도크 적합/작업 효율:** 남은 작업시간, 도크 호환성, 작업자·지게차의 연속 사용 가능성을 이용해 동률을 해소.

예외 처리에는 반드시 이유 코드를 남긴다. 예: “라인 정지 위험”, “JIS 사용일 임박”, “도크 적합성”, “예약 지각”, “안전 제약”, “긴급 고객 출하”. 우선순위가 슬롯 약속을 위반하거나 정시 트럭을 밀어냈다면 그 이유를 사후 평가할 수 있어야 한다.

---

## 6. 현장 관행과 학술 모델의 차이

이 문서는 현장 관점이므로 학술 문헌은 현장 운영과 모델 가정의 차이를 설명하는 데만 사용한다.

### 6.1 현장 방문 기반 연구

Ladier와 Alpan(2016)은 *Cross-docking operations: Current research versus industry practice*, **Omega 62**, 145–162에서 크로스도킹 현장 방문·실무자 인터뷰를 통해 연구 모델과 산업 관행 사이의 차이를 다뤘다. 이 연구의 중요성은 현장에 존재하는 도크·인력·운송사·물류흐름의 운영 세부가 학술 모델에서 단순화되기 쉽다는 점을 직접 조사했다는 데 있다. [S24]

이 논문은 자동차 공장 전체의 야드 우선순위 표준을 제시하지 않는다. 다만 실제 운영에서 쓰는 제약과 모델의 범위를 구분해야 한다는 근거다.

### 6.2 학술 모델의 대표 목적

- Boysen, Briskorn, Tschöke(2013), “Truck scheduling in cross-docking terminals with fixed outbound departures,” **OR Spectrum 35**, 479–504. 고정된 출발시간을 가진 아웃바운드 트럭에 화물을 제때 전달하도록 인바운드 트럭을 배정·스케줄링한다. 핵심 목적은 출발시간을 놓치는 화물의 손실/지연을 줄이는 것이다. [S25]
- Ladier와 Alpan(2018), “Crossdock truck scheduling with time windows: earliness, tardiness and storage policies,” **Journal of Intelligent Manufacturing 29**, 569–583. 예약/요청 시간창보다 일찍 또는 늦게 도착하는 트럭과 보관 정책을 고려한다. [S26]
- Fabry 외(2022), “The complexity of flow time minimization in cross-docking with asymmetric handover relations,” **Operations Research Letters 50**, 50–56. 비대칭 인계 관계가 있는 크로스도킹에서 품목의 체류/흐름시간 최소화 문제의 복잡도를 다룬다. [S27]
- Ojha와 Erera(2025), “Cross-Dock Trailer Scheduling with Workforce Constraints: A Dynamic Discretization Discovery Approach,” **Transportation Science 59(1)**, 165–186. 인바운드 트레일러의 도크 배정과 작업자 팀 제약을 고려해 아웃바운드 트레일러의 목표 적재 due date 지연을 최소화한다. 논문은 실제 대형 L자형 크로스도크를 대표하는 180대 트레일러·44개 하역 도크·57개 적재 도크 규모의 사례를 설명한다. [S28]

이 문헌의 목적함수는 크로스도킹의 출발 지연, 체류시간, 보관, 운송사 불만족, 인력/도크 제약에 초점을 둔다. 사용자의 자동차 부품 공장 시뮬레이터와 다른 점은 다음과 같다.

| 항목 | 전형적 도크/크로스도크 스케줄링 | 사용자 시뮬레이터 |
|---|---|---|
| 핵심 흐름 | 인바운드 트럭에서 아웃바운드 트럭/보관으로 이동 | 공급업체·부품공장·조립공장 사이의 부품 운송 |
| 작업 완료 기준 | 화물이 출발 트럭/보관으로 인계됨 | 모든 필수 부품이 있어야 생산 배치 시작 |
| 긴급도 | 아웃바운드 출발 due, 저장·체류시간, 운송사 시간창 | 품목별 재고, BOM, 작업지시 due, 라인 정지 위험 |
| 비용 | 대기·체류·보관·운송사 불만족 등 | 라인 정지, 작업지시 지각, 트럭·연료·감가·재고 비용 |
| 입력 | 트럭 도착, 도크, 작업자, 화물 인계 관계 | 위 입력 + 생산소비·작업지시·부품 수량·라인 커버리지 |
| 시간 | 분 단위 스케줄/시간창 | 30초 틱, 8.6일 유한 horizon |

따라서 학술 도크 스케줄링 모델을 그대로 복사하면, “한 부품이 도착했지만 다른 BOM 부품이 없어 배치를 시작할 수 없는 상태”를 놓칠 수 있다. 반대로 현장 벤더의 “load priority” 필드만 복사하면 그 값이 실제로 라인 정지를 막는지 검증할 수 없다. 생산·재고 모델과 도크 운영 모델을 연결해야 한다.

---

## 7. 공개 데이터·벤치마크·오픈소스

### 7.1 공개 벤치마크

| 자원 | 제공 내용 | 접근·라이선스 | 사용자 모델에 적합한 범위 |
|---|---|---|---|
| Ojha & Erera, Cross-Dock Trailer Scheduling with Workforce Constraints 데이터 | 인바운드 트레일러 도착, 하역 도크, 처리시간, 적재 도크/아웃바운드 due, 화물 관계를 가진 크로스도크 벤치마크 | Zenodo 공개 데이터. 공개 다운로드 가능한 Zenodo record. 640개 인스턴스는 확인되지만 재사용 라이선스는 접근 가능한 레코드 메타데이터에서 not found [S28][S29] | 작업자·도크·시간창 스케줄링 테스트. 자동차 BOM/재고/라인소비 데이터는 아님 |
| Melián-Bastista 외, New benchmark instances for the Cross-Dock Door Assignment Problem | 8~50개 출발지/목적지, 4~30개 인바운드/아웃바운드 도크, 흐름 밀도 25/35/50/75%, 도크 용량 여유 5~30%의 인스턴스 | Mendeley Data, DOI 10.17632/grr4c9wn2k.1, CC BY 4.0 [S30] | 도크 배정·용량·거리/흐름 조합 검증. 실제 도착·라인 커버리지 데이터는 아님 |
| APM Terminals API Store | 컨테이너 이벤트, 예약 시간창, 게이트 인, 적재시간 등 항만 이벤트 API | 무료 90일 시험, 계정/API 키·Sandbox 필요. 공개 원시 데이터셋은 아님 [S33] | 예약/게이트/처리 이벤트 스키마 참고. 자동차 공장 데이터가 아님 |

공개 자동차 OEM의 실제 야드 로그(예약·ETA·게이트 인·도크 인·하역 시작/종료·ASN 품목/수량·MES 재고/생산 소비를 연결한 데이터셋)는 **not found**다. 공개 크로스도크 벤치마크는 도크·작업자·시간창 알고리즘을 검증하는 데 쓸 수 있지만, 자동차 라인 정지 위험을 검증하려면 사용자 시뮬레이터의 BOM/작업지시/재고 모델이 필요하다.

### 7.2 오픈소스 스케줄링 구현

**PyJobShop**는 Python 제약 프로그래밍 기반 스케줄링 라이브러리다. 단일·병렬 기계, 하이브리드 플로우숍, 잡숍, 유연 잡숍, 재생/소모 자원, release date, deadline, due date, sequence-dependent setup, blocking, break, optional task, precedence constraint 등을 지원한다. 목적함수에는 makespan, total flow time, tardy job 수, total tardiness, total earliness 등이 포함된다. 저장소는 MIT 라이선스를 표시한다. [S31]

PyJobShop는 Yard Management System이 아니다. 하지만 도크를 병렬 기계, 작업자를 재생 자원, 지게차를 별도 자원, 예약시간을 release/window 제약, 하역을 작업으로 모델링하는 실험용 솔버로 활용할 수 있다. 라인 커버리지·BOM 배치 가능성은 별도 시뮬레이터/제약으로 연결해야 한다.

PyJobShop 관련 논문은 Lan과 Berkhout(2025), “PyJobShop: Solving scheduling problems with constraint programming in Python,” arXiv:2502.13483이다. [S32]

**오픈소스 YMS 자체**(자동차 공장 도로 트럭 예약·게이트·도크·라인 커버리지 우선순위까지 통합한 즉시 사용 가능한 오픈소스 제품)는 공개 검색에서 **not found**다. 공개된 것은 범용 스케줄링 솔버/라이브러리이지, 자동차용 YMS 패키지가 아니다.

---

## 8. 사용자 시뮬레이터를 위한 재현 가능한 검증

### 8.1 검증 질문과 가설

검증할 질문은 “라인 커버리지·슬롯 정시성·실제 도착을 함께 쓰는 하역 정책이, FCFS 또는 예약시간 우선 정책보다 총비용을 낮추고 OTIF를 유지하는가?”다.

- H1: 예약 슬롯만으로 도착을 평준화하면 게이트/도크 대기와 백로그가 줄어든다.
- H2: 예약/도착 정보에 라인 커버리지·배치 잠금 해제 정보를 더하면 라인 정지비용이 추가로 줄어든다.
- H3: 라인 긴급도만 우선하면 정시 예약 차량을 반복적으로 밀어내거나 일부 트럭을 기아 상태로 만들 수 있으므로, 슬롯 약속과 대기 노화가 필요하다.
- H4: 개선은 도크·인력·지게차가 실제 병목일 때와 도착이 시간대에 집중될 때 더 크게 나타날 수 있다. 도크가 충분하고 도착이 균등하면 우선순위 알고리즘의 추가 이득은 작을 수 있다.

### 8.2 비교군

동일한 보드·동일한 난수 시드·동일한 운송량·도크 수·하역시간·작업자/지게차 용량을 사용한다.

| 실험 팔 | 정책 | 목적 |
|---|---|---|
| A — FCFS 기준선 | 게이트 도착시각이 빠른 트럭부터, 도크 적합성만 적용 | 선착순의 기준 성능 |
| B — 슬롯 기준선 | 예약 시간창과 실제 도착을 사용하고, 슬롯 약속/예약 우선 후 대기 노화 적용 | 현장 TSM에 가까운 예약 운영 효과 분리 |
| C — 제안 정책 | 하드 제약 → 라인 커버리지/배치 잠금 해제 → 슬롯 약속 → 대기 노화 → 도크 적합성/작업시간 | 생산 긴급도의 추가 가치 측정 |
| D — 절제 실험(ablation) | C에서 라인 커버리지 제거 | 라인 커버리지 자체의 한계효과 확인 |
| E — 절제 실험(ablation) | C에서 슬롯 요소 제거 | 슬롯 약속의 한계효과 확인 |

B는 단순 FCFS와 C를 비교하기 전에 반드시 필요하다. 예약 슬롯만으로 생기는 이득과 생산 긴급도 정보를 더해 생기는 이득을 분리할 수 있기 때문이다.

### 8.3 정보 누출 방지

각 결정 시점에 저장한 입력 스냅샷만 사용한다.

- 예약 계획: 예약 생성 시점에 알 수 있는 요청·용량·운송 계획.
- 도착 전: 그 시점의 ETA 예측값, 실제 GPS/운송사 갱신.
- 게이트 이후: 실제 체크인, 현재 대기열, 도크 상태.
- 하역 시작 전: 화물 manifest/ASN, MES 재고, 확정 입고, 작업지시/BOM, 예상 하역시간, 인력·지게차.
- 하역 시작 후: 실제 하역시간은 결과 측정에만 사용하고, 이미 내린 결정을 소급해 바꾸는 입력으로 사용하지 않는다.

미래의 실제 도착시각, 실제 하역 완료시각, 아직 발생하지 않은 생산 소비량을 사전에 알고 있는 것처럼 쓰면 안 된다. ETA와 실제 도착은 별도 필드로 저장한다.

### 8.4 학습·검증·홀드아웃 구성

1. **개발 보드:** EU-LEIPZIG에서 기준선과 C의 규칙을 개발한다. 파라미터는 개발용 시드만으로 선택한다.
2. **홀드아웃 보드:** Toyota-area Mikawa를 홀드아웃으로 둔다. 단, 이 보드에 JIS/시퀀스 속성이 실제로 모델링되어 있는 경우에만 이 선택이 적절하다. 그렇지 않으면 시퀀스/사용일 정보가 가장 많은 다른 보드를 홀드아웃으로 선택한다.
3. 홀드아웃 보드의 시드는 정책 선택·가중치 조정에 사용하지 않는다. 정책을 고정한 뒤에만 평가한다.
4. 홀드아웃 도전 시나리오에는 도착 피크, 한 도크의 일시적 사용불가, 지각한 고긴급 트럭과 정시에 도착한 저긴급 트럭의 충돌을 포함한다.
5. MD Logis 사례의 30분당 6.1대 도착, 5개 도크, 95% 예약률은 실제 자동차 부품 공장 사례의 스트레스 참고점으로 사용할 수 있다. 사용자 보드의 도크 수가 다르면 절대 숫자를 복사하지 말고 도크 수 대비 도착률과 예약률을 맞춰 스케일링한다. [S16]

### 8.5 평가 지표

**주 지표**

- 총비용.
- 라인 정지비용.
- 작업지시 지각비용.
- OTIF.

**야드 운영 지표**

- 슬롯 정시 도착률 \(SA_\delta\).
- 평균/중앙값/P90/P95 물리적 대기시간.
- 평균/중앙값/P90/P95 게이트-게이트 체류시간.
- 도크별 가동률과 대기열 길이.
- 작업자·지게차 가동률/유휴시간.
- 시간대별 도착 분포와 예약 이행률.
- 라인 정지 위험을 막은 트럭 수, 새로 시작 가능해진 작업지시 수.
- 긴급도 예외로 슬롯 약속을 어긴 횟수와 이유 코드.
- 기아 상태로 장시간 기다린 트럭 수.

### 8.6 통계 비교

같은 시드 \(s\)에서 정책 비용 차이를 계산한다.

\[
d_s=C_{C,s}-C_{B,s}
\]

\[
\bar d=\frac{1}{n}\sum_{s=1}^{n}d_s
\]

여기서 \(C_{C,s}\)는 제안 정책, \(C_{B,s}\)는 슬롯 기준선의 비용이다. \(\bar d<0\)이면 제안 정책이 평균적으로 비용을 낮춘다. 동일 시드 짝 비교를 사용하고, 짝 차이의 표준편차 \(s_d\)를 이용해 평균 차이와 신뢰구간을 보고한다.

\[
SE(\bar d)=\frac{s_d}{\sqrt n}
\]

\[
CI_{95\%}=\bar d\pm t_{n-1,0.975}\frac{s_d}{\sqrt n}
\]

고정된 “정답 시드 수”를 표준이라고 주장할 근거는 **not found**다. 초기 파일럿의 짝 차이 분산과 검출하려는 최소 효과를 사용해 표본 수를 사전 산정한다. 기존에 15쌍만 있다면 파일럿으로 보고, 신뢰구간이 넓으면 추가 시드를 실행한다. VDI 3633의 실험계획·평가 지침은 시뮬레이션 실험 설계의 참고가 될 수 있다. [S34]

### 8.7 방법을 무효로 판정할 조건

다음 중 하나라도 발생하면 제안 정책은 성공으로 판정하지 않는다.

1. **홀드아웃 실패:** 개발 보드에서만 좋아지고 홀드아웃 보드에서 총비용 또는 라인 정지비용이 개선되지 않거나 악화된다.
2. **라인 커버리지의 무가치:** C가 B보다 낫지 않고, 라인 커버리지를 제거한 D와 차이가 없다면 라인 커버리지 계산을 유지할 근거가 없다.
3. **슬롯 약속의 파괴:** 라인 긴급도를 이유로 정시 예약 트럭을 반복적으로 밀어내고, OTIF/대기/계약 지표가 사전 허용 한계를 넘게 악화된다.
4. **기아 발생:** 비긴급 트럭이 계속 밀려 새로운 장기 대기·미완료 작업을 만든다.
5. **비용 전가:** 게이트 대기만 줄이고 라인 정지비용·지각비용·총비용이 증가한다.
6. **정보 누출:** 실제 미래 ETA·실제 하역시간을 의사결정 전에 사용해야만 이득이 나타난다.
7. **제약 위반:** 도크 적합성·안전·운전자 휴식·기존 법규 제약 위반이 생긴다.
8. **평가 불안정:** 짝 시드 차이의 신뢰구간이 사전 판정 계약의 비용 한계/OTIF 허용 마진을 통과하지 못한다.

평가 계약은 사용자의 기존 판정 방식(상대 비용 한계, OTIF 마진, 신규 법규 위반 없음, 신규 blocked work order 없음)을 그대로 적용한다. 우선순위 정책을 바꿨다는 이유로 판정 기준까지 사후 변경하지 않는다.

### 8.8 권장 이벤트 로그

최소한 다음 이벤트를 모든 트럭에 남긴다.

| 이벤트 | 필수 필드 |
|---|---|
| 예약 생성/변경 | truck_id, appointment_id, slot_start, slot_end, dock_id, 예약 변경 사유, 생성 tick |
| ETA 갱신 | truck_id, eta, 갱신 tick, ETA source |
| 게이트 도착/체크인 | truck_id, gate_arrival_tick, checkin_tick |
| 도크 배정 | truck_id, dock_id, dispatch_tick, 선택 사유 코드, 경쟁 후보 |
| 도크 진입 | truck_id, dock_arrival_tick |
| 하역 시작/종료 | unload_start_tick, unload_end_tick, 실제 처리 수량 |
| 자원 배정 | worker_id/type, forklift_id/type, resource_start/end |
| 생산 영향 | plant_id, item_id, manifest_qty, stock_before, confirmed_receipts, forecast_consumption, due work orders unlocked |
| 예외 | priority_override, override_reason, displaced_truck_id |

이 로그가 있어야 “정시 도착을 우선했기 때문인지”, “라인 커버리지 때문에 우선했는지”, “도크/지게차가 없어서 못 내렸는지”를 사후 분리할 수 있다.

---

## 9. 이 관점에서 우리 사례에 권하는 구현 순서

1. **세 시각을 분리한다:** 예약 시간창, ETA/실제 게이트 도착, 실제 도크/하역 시작. 물리적 대기와 법정/계약상 대기 지표도 구분한다. [S14][S19][S23]
2. **슬롯 배정과 하역 큐를 분리한다:** 슬롯은 도착 흐름과 자원 용량을 평준화하고, 하역 큐는 현재 생산 위험과 현장 자원을 반영한다. [S01][S20][S23]
3. **ASN/EDI와 MES를 연결한다:** VDA 4987 출하 통지의 품목·수량을 VDA 4984/4986 수요·JIT/JIS 호출, 재고, BOM, 작업지시 due와 연결한다. [S04][S05][S08]
4. **라인 커버리지는 파생값으로 계산한다:** 부품별 품절 여유와 작업지시의 배치 잠금 해제를 함께 계산한다. 표준식이 아니라 시뮬레이터의 명시적 정책으로 버전 관리한다.
5. **우선순위는 계층형으로 시작한다:** 하드 제약 → 생산 위험 → 슬롯 약속 → 대기 노화 → 도크/작업시간 동률 해소. 가중합은 충분한 실험 데이터가 쌓인 뒤에만 검토한다.
6. **현장 수치를 그대로 성과 목표로 쓰지 않는다:** MD Logis 76%, Transporeon 20~30% 등의 수치는 비교 참고·스트레스 조건으로만 사용하고, 사용자 보드에서 동일 이벤트 정의로 새로 측정한다. 예약제만으로 개선된다고 가정하지 말고, 도착 시간대 분산·예약률·도크 용량·인력/지게차 배치를 함께 실험한다. [S16][S23][S36]
7. **B(예약만)와 C(예약+라인 커버리지)를 반드시 비교한다:** 라인 커버리지의 추가 가치가 검증되지 않으면 복잡도를 늘리지 않는다.

---

## 10. 출처 목록 — 본문 [Sxx] 연결

**표준·정부·OEM**

- [S01] VDI, VDI 3636, *Planungs- und Leitsysteme zur Disposition und Steuerung von Lkw-An- und Auslieferungsprozessen – Yard Management*. VDI 공식 안내: https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-3636-planungs-und-leitsysteme-zur-disposition-und-steuerung-von-lkw-an-und-auslieferungsprozessen-yard-management
- [S02] VDI, VDI 4400 Blatt 1, *Logistikkennzahlen für die Beschaffung*. VDI 공식 안내 및 공개 목차: https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-4400-blatt-1-logistikkennzahlen-fuer-die-beschaffung
- [S03] VDI, VDI 4490, *Kennzahlen für die operative Logistik*. VDI 카탈로그: https://www.vdi.de/mitgliedschaft/vdi-richtlinien
- [S04] VDA, 2019, *VDA 4901 – Datenaustausch in der Automobilindustrie*, V1.0: https://www.vda.de/dam/jcr%3A1803f0ea-5d37-475a-91a3-04cb9451badc/VDA%204901%20DE%20-%20Datenaustausch%20in%20der%20Automobilindustrie%20-%20V1.0%20-%202019-12.pdf
- [S05] VDA, 2026-10, *VDA 4987 – Despatch Advice with EDI V3.2 (replaces VDA 4913)*: https://www.vda.de/en/news/publications/publication/vda-4987---despatch-advice-with-edi-v3.2-2026-10--replaces-vda-4913-
- [S06] AIAG/Odette, *MMOG/LE – Global Materials Management Operations Guideline*: https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/(mmog-le)-global-materials-management-operations-guideline
- [S07] AIAG, *M-8-2 – Key Performance Indicators for Automotive Supply Chain*: https://www.aiag.org/training-and-resources/manuals/details/M-8
- [S08] Volvo Group, *KEP 7 Logistics Requirements*: https://www.volvogroup.com/content/dam/volvo-group/markets/master/suppliers/Logistics-requirements-KEP7.pdf
- [S09] Volvo Group, *CVA Delivery Manual – North America*: https://www.edi.volvogroup.com/content/dam/volvo-group/markets/edi/specifications-and-guidelines/transport-label-and-packaging/cva-delivery-manual-na.PDF
- [S10] ISO, ISO 22400-1:2014, *Overview, concepts and terminology*: https://www.iso.org/standard/56847.html ; ISO 22400-2:2014, *Definitions and descriptions of KPIs*: https://www.iso.org/standard/54497.html
- [S11] IEC, IEC 62264-1, *Enterprise-control system integration – Part 1: Models and terminology*: https://webstore.iec.ch/en/publication/6675
- [S12] SEMI, SEMI E87, *Specification for Carrier Management (CM)*: https://store-us.semi.org/products/e08700-semi-e87-specification-for-carrier-management-cm
- [S13] 일본 국토교통성, 개정 물류효율화법 이해 포털/목표 안내: https://www.revised-logistics-act-portal.mlit.go.jp/
- [S14] 일본 국토교통성, FAQ/용어 정의 — 荷待ち時間·荷役等時間의 산정: https://www.revised-logistics-act-portal.mlit.go.jp/faq/
- [S15] 일본 국토교통성, 2026-07-10, 「トラックドライバーの１運行当たりの平均拘束時間に関する調査結果の公表」(2025년 4~8월 조사): https://www.mlit.go.jp/report/press/tokatsu02_hh_000084.html

**벤더·현장 사례**

- [S16] MDロジス 공식 note, 2026-08-17, 자동차 부품 제조공장 예약식 트럭 접수 사례: https://note.com/mdlogis_official/n/nbdf6eb2faa55
- [S17] INFORM, *SYNCROSUPPLY at automotive manufacturer in North America*: https://www.inform-software.com/en/news/syncrosupply/SYNCROSUPPLY-at-automotive-manufacturer-in-North-America
- [S18] INFORM, *Reduce Costs and Improve Turnaround Time with Smarter Dock Scheduling* (2026): https://www.inform-software.com/en/blog/logistics/reduce-costs-and-improve-turnaround-time-with-smarter-dock-scheduling
- [S19] SAP Help Portal, SAP Yard Logistics — Queue Management: https://help.sap.com/docs/SAP_YARD_LOGISTICS/6b743a3f2b1a4cf3a2b8941d22a4b5c2/cd39b755369b6030e10000000a441470.html ; Yard Logistics process/status documentation: https://help.sap.com/docs/SAP_YARD_LOGISTICS/6b743a3f2b1a4cf3a2b8941d22a4b5c2/85234eb85d2a48c7b4c364d14450193b.html
- [S20] Oracle Transportation Management 26B, Resource configuration / Dock Scheduling: https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/location_manager/resource.htm
- [S21] Oracle Transportation Management 26B, Appointment Scheduling — Show Options: https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/warehouse_flow_mgmt/shedule_appointment_show_options.htm
- [S22] Oracle Transportation Management 26B, Appointment properties and start-time tolerance: https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/properties/glog/appointment.property.htm
- [S23] Transporeon, *Dock Delays: The true costs and how to cut them*, 고객 사례·TSM 운영·익명 내부 연구 인용 PDF: https://engage.transporeon.com/rs/307-ROC-257/images/TSM_Dock-Delays_E-book.pdf
- [S33] APM Terminals API Store, 예약·게이트·컨테이너 이벤트 API 및 90일 무료 시험 안내: https://developer.apmterminals.com/

- [S36] 일본 국토교통성, 물류효율화법 관련 사업자 판단기준·실천 가이드(예약시간을 운송사 일정에 맞춰 조정하고, 하역 공간·지게차·작업자를 물량에 맞게 배치하라는 안내): https://www.mlit.go.jp/policy/shingikai/content/001765055.pdf ; 일본 국토교통성 지방운輸局, 물류효율화 노력의무 안내: https://wwwtb.mlit.go.jp/hokushin/ishikawa/unsoujigyou/2025/20251121_01.pdf

**학술 참고 — 현장과 학술 모델의 차이 설명에만 사용**

- [S24] A.-L. Ladier & G. Alpan (2016), “Cross-docking operations: Current research versus industry practice,” *Omega*, 62, 145–162. DOI: https://doi.org/10.1016/j.omega.2015.09.006
- [S25] N. Boysen, D. Briskorn & M. Tschöke (2013), “Truck scheduling in cross-docking terminals with fixed outbound departures,” *OR Spectrum*, 35, 479–504. DOI: https://doi.org/10.1007/s00291-012-0298-6
- [S26] A.-L. Ladier & G. Alpan (2018), “Crossdock truck scheduling with time windows: earliness, tardiness and storage policies,” *Journal of Intelligent Manufacturing*, 29, 569–583. DOI: https://doi.org/10.1007/s10845-015-1117-6
- [S27] D. Fabry et al. (2022), “The complexity of flow time minimization in cross-docking with asymmetric handover relations,” *Operations Research Letters*, 50, 50–56. DOI: https://doi.org/10.1016/j.orl.2021.11.003
- [S28] R. Ojha & A. Erera (2025), “Cross-Dock Trailer Scheduling with Workforce Constraints: A Dynamic Discretization Discovery Approach,” *Transportation Science*, 59(1), 165–186. DOI: https://doi.org/10.1287/trsc.2023.0406
- [S29] Ojha & Erera, cross-dock trailer scheduling supplementary benchmark data, Zenodo record 13999430 (640 instances; 공개 다운로드 확인, 재사용 라이선스는 접근 가능한 메타데이터에서 not found): https://zenodo.org/records/13999430
- [S30] B. Melián-Batista, F. Ángel-Bello, V. Dhanwani-Dhanwani, C. Expósito-Izquierdo & J. M. Moreno-Vega (2023), *New benchmark instances for the Cross-Dock Door Assignment Problem*, Mendeley Data, DOI 10.17632/grr4c9wn2k.1, CC BY 4.0: https://data.mendeley.com/datasets/grr4c9wn2k/1
- [S31] PyJobShop, open-source repository and MIT license: https://github.com/PyJobShop/PyJobShop
- [S32] L. Lan & J. Berkhout (2025), “PyJobShop: Solving scheduling problems with constraint programming in Python,” arXiv:2502.13483: https://arxiv.org/abs/2502.13483

**시뮬레이션 실험 참고**

- [S34] VDI, VDI 3633 Blatt 3, *Simulation von Logistik-, Materialfluss- und Produktionssystemen – Experimentplanung und Auswertung*: https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-3633-blatt-3-simulation-von-logistik-materialfluss-und-produktionssystemen-experimentplanung-und-auswertung-1
- [S35] VDI, VDI 3633 Blatt 7, *Simulation von Logistik-, Materialfluss- und Produktionssystemen – Kostensimulation*: https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-3633-blatt-7-simulation-von-logistik-materialfluss-und-produktionssystemen-kostensimulation

---

## 11. 이 관점이 우리 사례에 바꾸는 것

| 우리 사례에 대한 권고 | 근거 출처 |
|---|---|
| 슬롯 정시성·ETA·실제 게이트 도착을 별도 변수로 기록 | VDI 3636, SAP Yard Logistics, Oracle Dock Scheduling [S01][S19][S20][S21] |
| 예약 계획과 실제 하역 큐를 별도 의사결정으로 구현 | VDI 3636, Transporeon TSM [S01][S23] |
| 라인 커버리지는 표준 점수가 아니라 BOM·재고·확정 입고·작업지시에서 계산하는 파생값으로 구현 | VDA EDI, Volvo KEP7 JIS/사용일 필드 [S04][S05][S08] |
| 생산 긴급도는 작업지시의 배치 잠금 해제와 품절 여유로 검증 | Volvo JIS 데이터, INFORM의 개별 적재물 우선도 [S08][S17] |
| 도크·인력·지게차는 우선순위 점수보다 먼저 통과해야 할 하드 제약으로 처리 | VDI 3636, INFORM, Transporeon [S01][S17][S23] |
| 일본 보드는 MLIT 기준에 맞춰 물리적 대기와 공식 산정 대기를 분리 | 일본 국토교통성 FAQ·기본 목표 [S13][S14] |
| 76% 또는 20~30% 개선을 목표값으로 복사하지 말고, 동일 이벤트 정의로 자체 측정 | MDロジス 및 Transporeon 고객 사례의 개입 혼합·측정 한계 [S16][S23] |
| FCFS·슬롯 전용·슬롯+라인 커버리지 3단계 비교와 홀드아웃 보드 평가 | VDI 3633 실험계획 지침 및 공개 도크/작업자 벤치마크 [S28][S29][S30][S34] |
| 예약 시스템만 도입하지 않고 슬롯을 운송사 일정·실제 용량에 맞게 조정 | 일본 국토교통성의 물류효율화 가이드 [S36] |

| 라인 커버리지의 추가 효과가 없으면 복잡도를 제거 | 공개된 벤더 가중치/공식이 not found인 점과 자체 절제 실험 [S17][S20][S21] |

**최종 판단:** 현장 실무는 예약시간과 실제 도착만 보는 FIFO에서 벗어나, 도크·작업자·지게차·운송사·화물 우선도·고객/생산 긴급도를 함께 관리하는 방향이다. 그러나 공개된 표준이나 벤더 자료에는 슬롯 정시성·실제 도착·라인 커버리지를 결합한 보편 공식이 없다. 우리 시뮬레이터의 차별점은 라인 커버리지를 단순한 임의 우선순위가 아니라, 실제 BOM 충족·작업지시 착수·라인 정지비용의 변화로 연결해 독립적으로 검증하는 데 두는 것이 맞다.
