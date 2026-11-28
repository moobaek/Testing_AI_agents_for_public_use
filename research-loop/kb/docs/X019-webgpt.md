---
id: X019-webgpt
question_id: X019
domain: simulation-evaluation
source: webgpt
title: 객체 중심 물류 사건 계측
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #19 — 작지·트럭·하역 사건을 한 사건표에서 연결해 상류 배송 감소가 어느 대기에서 비롯됐는지 중복 없이 계측해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X019 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X019 연구 보고서 — 객체 중심 프로세스 마이닝으로 물류 대기·자재 준비·차량 경합·실제 작지 차단을 분리할 수 있는가

- 조사일: 2026-11-28
- 대상: TAKT 자동차 인바운드 물류 이산사건 시뮬레이터, 연구 지식베이스 및 거꾸로 그래프의 계측 계층
- 연구 판정: **조건부 채택 권고(계측 및 검증 단계). 정책 성능 개선이나 실제 공장 진단 정확도 개선은 아직 미입증.**
- 방법: 일반 웹 검색으로 시드 자료, 저자 원문, 공개 표준, 논문, 데이터 저장소, 구현 문서를 조사하고 소규모 결정론적 합성 이벤트 판을 계산했다. 딥리서치 도구는 사용하지 않았다. 검색은 체계적 문헌고찰의 전수 검색이 아니며, 원문 접근에 실패한 항목은 별도로 표시한다.

## 0. 결론 및 적용 범위

**가능하다. 단, OCEL(Object-Centric Event Log)은 동일 이벤트의 정체성과 다대다 관계를 보존하는 표현법이지, 관측되지 않은 자재 준비시각, 물리적 자재 계보, 선택 정책, 도크 가용성 또는 인과적 차단 원인을 자동 복구하는 방법은 아니다.**

객체 중심 분석을 채택할 이유는 트럭·투어·정차·도크·작지·재고 계정의 생애주기가 하나의 이벤트를 공유하면서도 서로 다르기 때문이다. 한 번의 하역을 작지별로 복제하면 실제 하역 횟수와 입고량이 부풀 수 있고, 한 트럭의 여러 투어를 하나의 순서로 합치면 서로 다른 주문의 활동이 잘못 연결될 수 있다. 이는 van der Aalst의 수렴(convergence), 발산(divergence), 선택한 케이스에 속하지 않는 이벤트의 결손(deficiency) 문제에 대응한다. 근거: Wil M. P. van der Aalst, 2023, Mathematics 11(12), 2691, Object-Centric Process Mining: Unraveling the Fabric of Real Processes, https://doi.org/10.3390/math11122691 ; 저자 소속 기관 원문 https://publications.rwth-aachen.de/record/961617/files/961617.pdf .

본 보고서의 구체적 제안은 다음 세 층을 분리하는 것이다.

1. **관측 사실층:** 하나의 물리/업무 상태 변화에는 하나의 불변 이벤트 ID. 공유 관계, 수량, 시각, 상태 전이를 별도 구조로 보존.
2. **진단층:** 객체별 대기와 준비, 동시 제약, 실제 배치 시작 불능, 장부상 정지를 독립 지표로 산출. 동일 사건을 여러 객체에서 조회해도 전체 사건 수와 장부를 중복 집계하지 않음.
3. **평가층:** 동일 실행 기록에서 평탄화와 객체 중심 분석을 짝지어 비교하고, 실제 정책 개선은 별도 실험으로 평가. 배치·트럭·이벤트 행은 독립 반복 표본이 아님.

첫 번째와 두 번째의 다객체 성능 모델에 대한 문헌 근거: Alessandro Berti 외, OCEL 2.0 Specification, 2023-10-16, RWTH Aachen 기술 표준 문서, 2024 arXiv 공개, https://www.ocel-standard.org/2.0/ocel20_specification.pdf ; Gyunam Park, Jan Niklas Adams, Wil M. P. van der Aalst, 2022, ER 2022, pp. 281–292, OPerA: Object-Centric Performance Analysis, https://doi.org/10.1007/978-3-031-17995-2_20 ; https://arxiv.org/abs/2204.10662 . 세 번째의 독립 반복 분석 근거: Averill M. Law, 2023, Winter Simulation Conference, Design and Analysis of Simulation Experiments Using Three Simple Statistical Formulas, https://www.informs-sim.org/wsc23papers/124.pdf .

### 0.1 근거 등급과 프로젝트 전제

| 구분 | 뜻 | 이 연구에서의 사례 |
|---|---|---|
| 확립(정의·수학적 결과) | 명시적 데이터 모델과 가정에서 검증 가능 | OCEL 관계 표현, 이벤트 ID 집합으로 중복 제거, OPerA 시간 분해 |
| 문헌 사례 관측 | 특정 데이터·시스템에서 보고된 결과 | 실제 조달 로그의 수렴 문제와 업무량 상관 |
| 일반 실무/구현 선택 | 재현성·감사 가능성을 위한 본 연구 권고 | OCEL 2.0 SQLite, 상태 스냅숏, 반개구간, 버전 고정 |
| 가설·논쟁적 해석 | 현 판에서 추가 시험 필요 | 도크 경합의 정지비용 기여, 진단으로 정책 성능 개선 |
| not found | 요청된 증거를 조사 중 확인하지 못함 | 동일 자동차 인바운드 판에서의 OCPM 대 평탄화 무작위 비교 |

프로젝트 내부 제공 자료: 00-PROJECT-BRIEF.md, 2026-11-28, 5–16행, 18–24행, 26–34행. 외부 공개 URL은 not found(내부 자료이므로 가상의 URL을 만들지 않음). 이 자료에서 제시한 30초/tick, Leipzig 24,780 tick(약 8.6일), 공장별 품목 합산 재고, 투어 묶음 배차, 기존 법규/비용/정시율 정의 및 짝지은 비교를 프로젝트 전제로 사용한다. 내부 수치는 잠정 측정값이지 공개 논문에서 입증된 사실이 아니다.

중요하게도 공장 재고는 (plant,item)의 수량 계정이고 입고 후 개별 물질 lot 식별자가 없다. 실제 코드의 도크 개별 ID 존재 여부, 상세 이벤트 훅과 비용 청구 조건의 구현 버전: **not found(이번 조사에서 실제 TAKT 실행 코드를 검증하지 않음)**. 따라서 아래 계측 명세는 구현 제안이다. 내부 자료의 정지비용 기술에는 일반적인 배치 시작 불능과 자재 부족 조건이 함께 나타나므로, 정확한 비용 predicate는 코드에서 읽어 별도 기록하며 본 보고서가 비용 규칙을 재정의하지 않는다.

### 0.2 시드 자료의 확인 결과

| 시드 | 확인 결과 | 직접 확인 URL |
|---|---|---|
| Mathematics 11(12) 2691 | 2023년 OCPM 튜토리얼 논문. MDPI 직접 열기는 429였으나 RWTH 저장소 저자 논문 PDF 본문을 열어 확인 | https://www.mdpi.com/2227-7390/11/12/2691 ; https://publications.rwth-aachen.de/record/961617/files/961617.pdf |
| Zenodo 8289900 | Knopp·Graves 2023, 컨테이너 물류 CPN 합성 OCEL, v1 | https://zenodo.org/records/8289900 |
| Data in Brief S2352340924008692 | Prasetyo 외 2024, 실제 항만의 컨테이너 중심 다관점 로그. ScienceDirect 직접 접근 403, 기관 서지와 공개 논문 사본, Table 1 이미지 확인 | https://www.sciencedirect.com/science/article/pii/S2352340924008692 ; https://doi.org/10.1016/j.dib.2024.110906 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11424786/ ; https://lbeifits.wordpress.com/wp-content/uploads/2025/01/hanung-nindito-prasetyo-vol-57.pdf |

---

## 1. 객체 식별자, 이벤트·관계, 관측 가능성

### 1.1 정규 이벤트 원장

OCEL 2.0에서는 이벤트와 객체에 ID가 있고, 이벤트 유형·발생 시각, 이벤트-객체(E2O), 객체-객체(O2O) 관계의 qualifier, 시간에 따른 객체 속성 변화를 표현한다. JSON/XML/SQLite 교환이 가능하다. 이는 연구자 컨소시엄의 공개 형식 명세이며 ISO 인증을 뜻하지 않는다. 근거: Berti, Koren, Adams, Park, Knopp, Graves, Rafiei, Liß, Tacke Genannt Unterberg, Zhang, Schwanen, Pegoraro, van der Aalst, 2023/2024, OCEL 2.0 Specification, https://www.ocel-standard.org/2.0/ocel20_specification.pdf ; https://arxiv.org/abs/2403.01975 .

TAKT 제안 모델:

$$L=(E,O,\tau,a,t,R_{EO},R_{OO},A_E,A_O).$$

- $E$: 중복 없는 이벤트 ID 집합. $O$: 중복 없는 객체 ID 집합.
- $\tau:O\to Types$: 객체 유형, $a:E\to Activities$: 활동명, $t:E\to Time$: 발생시각.
- $R_{EO}\subseteq E\times O\times Q$: 역할 있는 이벤트-객체 관계.
- $R_{OO}\subseteq O\times O\times Q$: 역할 있는 객체-객체 관계.
- $A_E$: 이벤트 속성, $A_O$: 시간별 객체 속성.
- $Q$: qualifier 집합. 시간 제약은 명시적 이벤트 또는 별도 유효기간 테이블로 관리한다. O2O를 단순 정적 연결로 내보낼 때 과거 배차 시점에 미래 연결이 있었던 것으로 해석하면 안 된다.

이 식은 OCEL 구조를 TAKT에 맞춰 단순화한 명세이지 OCEL 표준의 기호를 그대로 재인용한 것은 아니다. 스키마 근거: https://www.ocel-standard.org/2.0/ocel20_specification.pdf ; https://www.ocel-standard.org/specification/formats/json/ .

### 1.2 식별자와 객체별 관측 계약

| 객체 유형 | 권장 고유 키(실행 범위) | 생애주기 및 관측 | 금지·주의 |
|---|---|---|---|
| Run | boardId, scenarioId, seed, policyId, engineVersion, runId | 실행 시작/종료, 초기 상태, 외부 수요 테이프 해시 | seed만으로 실행 ID 대체 금지 |
| Truck | runId:truckId | 가용, 배차, 운행, 정차, 서비스, 휴식, 복귀; 적재량과 합법 운행시계 | 동일 차량의 여러 투어를 하나의 주문으로 취급하지 않음 |
| Tour | runId:tourId | 계획, 확정, 개정, 종료/취소 | 같은 루트를 반복한다고 같은 tourId 사용 금지 |
| Stop | runId:tourId:stopInstanceId | 도착, 대기, 서비스 개시/종료, 출발 | 같은 공장 재방문은 별도 stop; 순번 변경과 ID 구분 |
| Dock / DockPool | runId:plantId:dockId 또는 poolId | 요청, 할당, 점유, 해제, 용량 변경 | 실제 도크 ID가 없으면 pool만 사용; 가상 도크를 실측처럼 생성 금지 |
| Order(작지) | runId:orderId | release, due, 후보 선정, 배치 시작, 부분완료, close/cancel | 주문서와 생산 배치·운송 요청을 혼동하지 않음 |
| PlantItemStock | runId:plantId:itemId | 초기고, 입고/출고/소비, 보정, 예약(존재할 때), 수량과 단위 | **lotId 금지**, 모든 입고를 특정 작지의 물리적 lot로 연결 금지 |
| Plant/Line | runId:plantId(:lineId) | 수요, 설비 가용, 생산 슬롯, actual start, idle charge | 라인이 관측되지 않으면 plant 해상도 유지 |
| Batch/Transfer/Decision | 실제 엔진에 존재하는 ID 또는 이벤트 참조 | 상태 변화/선택이 실제 발생했을 때만 구별 | 독립 물질 lot를 대체하는 합성 ID로 사용 금지 |

이 표는 프로젝트 내부 자료와 OCEL의 개체 ID·관계 개념에 근거한 설계 제안이다. 프로젝트 근거: 00-PROJECT-BRIEF.md 5–16, 23–24행(공개 URL not found). 형식 근거: https://www.ocel-standard.org/2.0/ocel20_specification.pdf .

### 1.3 이벤트와 역할 관계

| 활동(대표 훅) | 연결 객체와 qualifier 예시 | 추가 속성 |
|---|---|---|
| demand_release | order:released, plant:requires | releaseTick, dueTick, orderQty, BOM revision |
| dispatch_decide | truck:selected, tour:planned, stop:planned, stock:observed, order:considered | decisionId, 후보/선정/거절 이유, 관측 상태 hash |
| tour_assign/revise/cancel | truck:carrier, tour:assigned, stop:affected | 계획 버전, effectiveTick, 변경 전후 |
| stop_arrive / depart | truck:carrier, tour:execution, stop:visit, plant:location | 도착·출발 tick, phase |
| dock_request / grant / release | truck:requester, stop:visit, dock:resource | queue entry, capacity, 점유 상태, 선택 이유 |
| pickup_ready / not_ready | stock:source, stop:pickup_request | 요구 수량, 가용 수량, 준비 predicate, 조건 변화 |
| load_start/end | truck:carrier, stop:visit, dock:service, stock:source | operationId, item별 실제 수량, 적재 전후 |
| unload_start/end / receipt | truck:carrier, stop:visit, dock:service, stock:destination | transferId, item별 수량, 실제 물량 변화 |
| batch_check / start / end | order:checked, plant/line:executor, stock:required/consumed | 수요·라인·재고·선정·법규 조건 벡터, BOM 수량 |
| order_close | order:closed, plant:executor | 누적완료수량, lateTicks, 기존 장부 entryId |
| legal_break_start/end | truck:driver_state | 기존 합법 운행시계와 규칙 검증 값 |
| ledger_post | 해당 원인 객체(실제 확인 가능할 때), chargeId | 원장 항목, 금액, tick, chargeType, 통화/비용 단위 |

위 활동은 새 엔진 기능이 아니라 이미 존재하는 상태 전이의 읽기 전용 계측 후보이다. 한 엔진 트랜잭션이 도크 해제와 재고 입고를 함께 수행하면 하나의 공유 상태 변화에 한 ID, 서로 독립 상태 변화라면 같은 tick이라도 각각의 ID와 parent transaction ID를 준다. receipt 이벤트와 ledger_post를 둘 다 기록해도 동일 비용 entryId를 두 번 합산하지 않는다. 단순히 시간과 활동명이 같다는 이유로 이벤트를 합치지 않는다. 설계 근거: https://www.ocel-standard.org/2.0/ocel20_specification.pdf ; https://doi.org/10.3390/math11122691 .

관계 예: truck → tour (assigned), tour → stop (contains), stop → plant (visits), stop → dock (assigned), order → stock (requires). 재배차는 관계의 유효시점, 계획 버전, 변경 이벤트로 기록한다. 재고 계정과 작지의 requires 관계는 BOM 요구이지 실제 물질 lot 소비 계보가 아니다. 주문-입고 관계는 엔진에 실제로 존재하는 계획상 배분/예약 참조가 있는 경우만 기록하고 planned_recipient, reserved_for, actual_consumer를 분리한다. 예약이 없다면 receipt의 작지 연결 자체를 생략하고 재고 계정의 상태와 BOM을 통해 부족 해소를 진단한다.

### 1.4 시간, 동시 사건 및 정보 누설 방지

TAKT 시간 계약(제안):

- engineTick $k$ (정수), $\Delta=30$ s/tick, 상대시간 $t=k\Delta$.
- 명시적 phase 또는 engineSeq로 동일 tick의 커밋된 상태 변경 순서를 보존. 시뮬레이터가 서로 독립인 동일 tick 사건에 대해 임의 인과관계를 만들지 않는다. 알려진 선후관계만 precedence edge로 저장한다.
- 구간은 $[s,e)$로 정의한다. 같은 tick 해제 후 할당 시 이중 점유 시간이 생기지 않는다. OCEL timestamp에는 선언된 epoch + tick 변환을 사용하고 이 값이 실제 달력시각이라고 주장하지 않는다.
- 활동 시작/종료는 operationId로 연결. 하나의 사건은 하나의 timestamp를 갖는 OCEL 기본 형식을 유지하되 start/end 역할 이벤트 또는 검증 가능한 시작/종료 속성을 사용한다. duration은 차이에서 계산한다.
- 관측시각(occurredAt), 엔진 기록/이용가능시각(availableAt), 계획유효시각(effectiveAt)을 분리. 결측은 unknown, 추정은 estimated와 추정 버전을 표시한다.
- 초기 상태와 종료 상태를 고정하고 진행 중인 구간은 $H$까지 관측된 시간과 rightCensored flag로 표시한다. 왼쪽 절단은 초기 상태의 알려진 시작시점 여부를 별도 표시한다. 폐쇄된 사건만 분석하면 긴 대기를 체계적으로 누락할 수 있으므로 완료 코호트는 보조 지표다.

동일 tick의 이벤트 순서, 구간 규칙, 결정시점 검증은 이 연구의 제안이며 외부에서 TAKT에 대해 실증된 규칙은 아니다. OCEL 시간 속성과 관계 근거: https://www.ocel-standard.org/2.0/ocel20_specification.pdf . 실제 조달 연구에서도 일 단위와 초 단위 timestamp 혼재 및 논리 순서 보정을 보고했다. 보정시각을 실제 정밀한 대기시간으로 간주하지 말라는 것이 본 연구의 적용 교훈이다. 근거: Berti 외, 2023 online/2025 권호, https://link.springer.com/article/10.1007/s41060-023-00427-3 , Section 4.

| 결정 당시 사용 가능(as-of $d$) | 사후 분석에만 사용 |
|---|---|
| 현재 재고/예약, 현재 적재, 관측된 가용 차량·도크, 현재 운행시계 | 미래 실제 입고·완료·도착·지각 시각 |
| 그때 알려진 release/due/BOM/계획 ETA와 정책 버전 | 최종적으로 어떤 작지가 닫혔는지, 실제 전체 대기구간 |
| 당시 계산한 후보 점수와 거절 이유 | 미래 이벤트를 사용한 경로 복원, 반사실 시뮬레이션의 결과 |
| 공개되어 있던 고장/센서 상태 | 주입 고장 정답, 미래 고장 위치·수명, oracle 차단 레이블 |

$$X(d)=\{x: availableAt(x)\preceq d\}.$$

사후 그래프가 운송→입고→재고 충분→생산 시작 연결을 표시하는 것은 가능하지만 이 연결을 배차시점 특징으로 재사용할 때는 위 조건을 검사해야 한다. 미래에 입고된 특정 부품이 어떤 물리 lot로 소비되었는지 또는 실제 원인임을 OCPM만으로 복원하는 증거: **not found**.

---

## 2. 객체 중심 시간·수량·경합·차단 지표의 수식

### 2.1 평탄화와 수렴·발산의 명시적 처리

van der Aalst(2023, Mathematics)는 한 케이스 유형에 모든 활동을 투영할 때 생기는 수렴과 발산, 다관점 OCED의 필요성을 형식화했다. https://doi.org/10.3390/math11122691 ; https://publications.rwth-aachen.de/record/961617/files/961617.pdf .

선택 객체 유형 $c$에 대해 qualifier를 무시하고 유일 객체 수를 셀 때

$$m_c(e)=|\{o:\tau(o)=c,\exists q:(e,o,q)\in R_{EO}\}|.$$

$$F_c=\{(e,o):\tau(o)=c,\exists q:(e,o,q)\in R_{EO}\},\quad |F_c|=\sum_{e\in E}m_c(e).$$

$$E_c=\{e:m_c(e)>0\},\qquad D_c=\sum_e\max(0,m_c(e)-1),\qquad Z_c=|\{e:m_c(e)=0\}|.$$

따라서 $|F_c|=|E|-Z_c+D_c$. 수렴 중복률 $D_c/|E_c|$ 및 결손률 $Z_c/|E|$를 분모와 함께 기록한다. 분모가 0이면 NA. 이벤트 $e$가 두 qualifier로 같은 객체에 연결되어도 $(e,o)$ 투영은 하나다. 전체 이벤트 수는 $|E|$, 개체 참여 수는 $|F_c|$로 서로 다른 지표다.

발산은 단순한 반복 자체가 문제가 아니라 같은 case에 섞인 서로 다른 객체 생애주기의 순차관계를 실제 의존관계로 오해하는 문제다. 예를 들어 T1의 두 정차가 서로 다른 작지에 속하면 truck-case의 연속 활동 두 개가 주문 의존성을 의미하지 않는다. 객체별 전이 $D_o$는 의미상 알려진 즉시 선행 상태/이벤트 쌍으로만 만들고, OC-DFG 간선별로 다음 세 빈도를 따로 제공한다(본 연구 정의).

$$n_{\rm pair}(a,b,c)=|\{(e,f,o): (e,f)\in D_o,\ a(e)=a,\ a(f)=b,\tau(o)=c\}|.$$

$$n_{\rm eventpair}=|\{(e,f):\exists o\text{ satisfying the preceding conditions}\}|,\quad n_{\rm object}=|\{o:\exists e,f\text{ satisfying them}\}|.$$

첫 번째는 관계 발생 수, 두 번째는 고유 이벤트 쌍 수, 세 번째는 고유 객체 수다. 동일 시각에 선후 정보가 없으면 임의 순서 대신 concurrent/unknown으로 두고 분모에서 제외한 건수와 비율을 표시한다. F_c에서 원본 eventId를 보존한 경우 단순 횟수의 중복 제거는 가능하다. 그러나 누락된 객체·관계·상태가 없어지는 것은 해결되지 않는다. 평탄화를 전면 금지할 이유는 없으며, 순수 트럭 가동시간처럼 단일 객체 중심 질문에는 오히려 간단한 검증 기준으로 적합하다. 근거: https://doi.org/10.3390/math11122691 ; https://arxiv.org/abs/2204.10662 .

### 2.2 OPerA의 시간 분해

Park, Adams, van der Aalst, 2022, ER 2022, OPerA: Object-Centric Performance Analysis, Section 4.2, https://arxiv.org/abs/2204.10662 ; https://doi.org/10.1007/978-3-031-17995-2_20 . 이 연구는 객체 중심 Petri net(OCPN)의 토큰 방문을 로그에 대응시켜 개별 활동 발생의 시작·완료·선행 토큰 준비시각을 정의한다. TAKT에서는 엔진에서 명시적으로 관측되는 준비 사건으로 같은 형태의 계산을 우선 적용하고 모델 재생에 의한 추정은 별도로 표시한다.

활동 occurrence $e$의 시작 $s_e$, 종료 $c_e$, 필요한 선행 토큰/준비 조건의 방문 시작시각 집합 $T_e=\{r_{ej}\}$를 둔다. 단위는 tick이며 초는 30을 곱한다. 준비 상태가 시작까지 지속되고 선행 조건이 빠짐없이 알려져 있을 때 $r_{\min}=\min T_e$, $r_{\max}=\max T_e\le s_e\le c_e$.

| 지표 | 식 | 해석 |
|---|---|---|
| synchronization time | $S_e=r_{\max}-r_{\min}$ | 최초 준비부터 마지막 준비까지 |
| waiting time | $W_e=s_e-r_{\max}$ | 모든 전제 충족 후 실제 시작까지 |
| service time | $V_e=c_e-s_e$ | 실제 서비스 구간 |
| sojourn time | $J_e=c_e-r_{\max}=W_e+V_e$ | 마지막 준비 이후 체류 |
| flow time | $F_e=c_e-r_{\min}=S_e+W_e+V_e$ | 최초 준비 이후 전체 |
| pooling time, 유형 $c$ | $P_{e,c}=\max T_{e,c}-\min T_{e,c}$ | 같은 유형의 필수 선행 객체 준비시각 차이 |
| lagging time, 유형 $c$ | $L_{e,c}=[\max T_{e,\neg c}-\min T_{e,c}]_+$ | 해당 유형이 먼저 준비된 뒤 타 유형이 늦은 정도 |

여기서 $[z]_+=\max(0,z)$, $T_{e,c}$는 유형 $c$에 해당하는 필수 방문시각의 집합이다. lagging은 OPerA Section 4.2의 형식식을 사용한다. 빈 집합은 NA; 하나뿐인 pool은 0이나 다객체 pooling 모집단에 포함하는지 미리 정한다. pooling과 lagging은 서로 겹치는 시간 요약이므로 종류별 값을 무조건 합해 synchronization으로 만들지 않는다. 이 지표들은 필수 전제가 무엇인지에 의존하고, 관련된 모든 객체를 무조건 선행 토큰으로 간주하지 않는다. OPerA의 경고대로 불완전한 로그와 부정확한 재생 모델은 오측정을 만들 수 있다. 출처: https://arxiv.org/abs/2204.10662 .

활동 a의 평균은 해당 지표가 정의된 고유 occurrence 집합 $E^*_a$에서 $\bar W_a=\sum_{e\in E^*_a}W_e/|E^*_a|$. 함께 p50/p95, 표본 수, 전체 해당 occurrence 수, 누락률, 검열 수를 표기한다. 동일 이벤트를 객체 수만큼 복제해서 평균내지 않는다. 객체별 노출 시간은 별도 목적일 때만 event-object 분모로 산출한다. 평균·분위수 정의 및 독립 반복 분석 근거: https://arxiv.org/abs/2204.10662 ; https://www.informs-sim.org/wsc23papers/124.pdf .

준비 상태가 중간에 철회될 수 있는 현실적 판에서는 최초 ready 시각의 최대가 실제 동시 준비시각과 다를 수 있다. 따라서 $g_j(k)$를 전제 j의 현재 충족 여부(0/1)로 두고 $G_e(k)=\prod_j g_j(k)$로 모든 조건의 동시 충족을 판정한다. $G_e(k)=1$이었던 구간, 철회 횟수, 시작까지 유지된 최종 준비시각을 별도 기록한다. 최초 준비시각 기반 식의 지속성 조건이 깨진 경우 OPerA 단순식만으로 대기 분류하지 않는다. 이는 프로젝트용 보강 정의다.

### 2.3 운송과 자재 준비의 구분

정차 $s$에 대해 관측 도착 $a_s$, 도크/서비스 개시 $b_s$, 종료 $c_s$, 출발 $d_s$를 둔다. 시간의 단위는 tick.

$$Dwell_s=d_s-a_s,\quad PreService_s=b_s-a_s,\quad Service_s=c_s-b_s,\quad PostService_s=d_s-c_s.$$

한 stop에 여러 서비스 구간이 있는 경우 서비스 시간은 실제 구간 합집합의 길이를 사용하고 그 사이의 대기를 따로 계산한다. 운행 leg는 이전 출발에서 다음 도착까지이며 주행 상태와 휴식/중간 정차를 상태로 분리한다. 출발-도착 차이가 순수 주행시간이라는 가정을 하지 않는다. release부터 최초 배차까지, 배차부터 pickup, 운행, 도착 이후 도크 대기를 서로 다른 구간으로 관리한다.

단계별 준비:
- 픽업 준비: 실제 출고 가능 재고 $A_{p,i}(k)$ 및 pickup 요청 $u_{s,i}$를 비교하여 $M_s(k)=\mathbf1[\forall i, A_{p,i}(k)\ge u_{s,i}]$. 재고 예약이 없으면 물리 재고/엔진의 실제 출고 가능 predicate 사용.
- 하역 준비: 트럭 도착, 실제 적재량, 시설의 수령 가능 조건을 별도 관측. 출발지 자재 준비와 목적지 라인 자재 충족은 다른 전제다.
- 도크 준비: 요청의 eligibility, 사용 가능한 호환 도크 수, 이미 예약된 용량, 큐 순서를 기록. 도크가 단순히 점유 중이라는 사실만으로 이 요청의 실제 원인이라고 하지 않는다.
- 차량 준비: 후보 차량별 적재 여력, 투어 호환성, 접근 가능성, 근무 및 법적 조건을 실제 배차시점에서 판정. 단순 idle truck 수는 합법적·적합 차량 수와 다를 수 있다.

항만 체류시간의 외부 정의 및 단계 관측 사례: Prasetyo 외, 2024, Data in Brief 57, 110906, https://doi.org/10.1016/j.dib.2024.110906 . 위 세분화는 해당 논문의 수치/기준을 TAKT에 그대로 적용한 것이 아니라, OPerA 시간분해와 현재 프로젝트 의미론에 기반한 새로운 계측 제안이다. https://arxiv.org/abs/2204.10662 .

### 2.4 동시 제약과 차량 경합

대기 episode $j$의 관측 범위 $I_j=[a_j,b_j)\cap[0,H)$와 tick별 제약 플래그 $u_{j,m}(k)$를 정의한다. $m$은 material, dock, compatible_vehicle, legal_rest, scheduling/other, unknown 등의 유형이다. raw flag는 여러 개가 동시에 1일 수 있다.

$$W_{j,m}^{raw}=\Delta\sum_{k\in I_j}u_{j,m}(k),\quad W_j^{union}=\Delta\sum_{k\in I_j}\mathbf1[\sum_m u_{j,m}(k)>0].$$

$$W_{j,m,n}^{overlap}=\Delta\sum_{k\in I_j}u_{j,m}(k)u_{j,n}(k).$$

단위는 초/episode. 일반적으로 raw 제약시간의 합은 합집합 시간보다 클 수 있다. 물리 대기시간을 보존하기 위한 선택적 배분:
- 미리 고정한 우선순위에 따라 모든 tick을 하나의 exclusive label에 할당하거나,
- 동시 제약 수 $K_j(k)=\sum_m u_{j,m}(k)>0$에 대해 $w_{j,m}=u_{j,m}/K_j$로 나눈다.
- $K=0$이면 unknown 또는 별도의 observed all-ready waiting으로 분류한다.

$$\sum_m W_{j,m}^{exclusive}+W_{j,all-ready}+W_{j,unknown}=\Delta |I_j|.$$

우선순위 혹은 분수 가중은 회계적 배분이지 물리적 인과 효과가 아니다. 동시 제약 원자료를 항상 유지한다. 본 연구의 소형 판에서는 자재가 미준비인 구간을 material-first로 배분하며 자재 준비 이후에 도크를 기다린 구간을 dock contention으로 부른다. 독립적인 다른 우선순위로도 보조 결과를 제공할 수 있다.

차량 대기(운송 요청 관점)를 정의할 때 $A_j(k)$는 해당 요청에 적합하고 법적으로 가용하며 배차 가능성이 실제 관측되는 차량 집합. $K_j^{veh}(k)=|A_j(k)|$. 차량 없음은 $K_j^{veh}=0$이지만, 이미 트럭이 할당된 정차의 도크 대기와 다른 분모로 계산한다. 후보 차량이 모두 다른 투어에 점유된 경우와 적재·법규 불일치로 후보가 없는 경우를 구분한다. 요청이 material-ready 및 release 상태인지 별도 유지한다. 활성 요청의 동시 집합으로부터 차량 후보가 중첩되는 경우, 단순 합산 대신 요청-차량 이분 그래프에서 동시 할당 가능 수를 계산할 수 있다. 복잡한 용량/투어 묶음 제약은 실제 스케줄러의 feasible set으로 검증해야 한다.

도크/트럭 이용률 제안:

$$U_{\rm dock}=\frac{\sum_k\sum_d occupied_d(k)}{\sum_k\sum_d capacity_d(k)},\quad U_{\rm truck,drive}=\frac{\sum_k\sum_v\mathbf1[drive_v(k)]}{\sum_k\sum_v observed_v(k)}.$$

분모는 각각 가용 설비-slot-tick(용량의 의미와 영업시간 명시), 관측 차량-tick이다. 실제 점유는 dockId 또는 pool의 점유 수를 한 번만 센다. 운송 요청 시간, 차량 시간, 도크 점유 시간, 주문 차단 시간은 차원이 서로 다르다. 동일 30초를 각기 두 객체가 겪으면 두 객체-틱은 유효하지만 세계의 경과시간 60초를 뜻하지 않는다. 이 절의 수식은 원자료의 집합/지시함수에서 유도한 프로젝트 정의다. 관련 선행 성능 모델: https://arxiv.org/abs/2204.10662 ; 다객체/관계 의미론: https://www.ocel-standard.org/2.0/ocel20_specification.pdf .

### 2.5 실제 차단 주문과 공장 정지의 분리

주문 $o$의 활성 수요 $D_o(k)$, 실제 시작 후보(선정된 주문 또는 허용된 시작 후보) $E_o(k)$, 다른 시작 조건 충족 $F_o(k)$, BOM 배치 요구량 $b_{o,i}(k)$, 출고 가능한 재고 $A_{p,i}(k)$로부터

$$\sigma_{o,i}(k)=[b_{o,i}(k)-A_{p,i}(k)]_+,\qquad M_o(k)=\mathbf1[\forall i:\sigma_{o,i}(k)=0].$$

$$B_o^{material}(k)=D_o(k)E_o(k)F_o(k)(1-M_o(k)).$$

$D,E,F,M,B$는 0/1. $b,A,\sigma$는 품목별 개수/질량 등 엔진의 일관된 기본 단위. $F_o$에는 line free 등 비자재 전제가 들어가며, 선택되지 않은 주문을 actual blocked로 판정하지 않는다. 여러 후보가 존재하는 경우 엔진이 실제 선택 또는 feasible evaluation한 후보 집합과 선택 규칙을 따로 저장한다. 전체 작지별 잠재 부족 $P_o(k)=D_o(k)(1-M_o(k))$도 유용하지만, actual blocking $B_o$와 같은 것이 아니다. 관측되지 않은 $E$ 또는 $F$는 unknown이며 0으로 간주하지 않는다.

$$B_{p}^{mat}(k)=\mathbf1[\exists o\in O_p:B_o^{material}(k)=1]$$

이것은 제안하는 공장 수준의 자재 차단 진단이다. 여러 독립 라인이 있고 라인별 차단을 측정할 때에는 라인 ID와 분모를 별도로 둔다. 공장 정지 장부 $I_p^{ledger}(k)$는 기존 엔진이 실제 청구한 플래그로 별도 유지한다. 위 $B_p^{mat}$가 $I_p^{ledger}$와 언제나 같다고 가정하지 않는다. 기존 정지비용은 기존 코드의 chargeId와 비용률 $c_p(k)$로만 합산한다.

$$C_{\rm idle}^{existing}=\sum_{p,k} c_p(k) I_p^{ledger}(k).$$

진단의 주문 차단 시간과 주문 차단률:
$$T_o^{blocked}=\Delta\sum_{k=0}^{H-1}B_o^{material}(k),\quad
R_{\rm blocked}=\frac{|\{o:T_o^{blocked}>0\}|}{|O_{\rm eligible}|}.$$

$O_{\rm eligible}$은 판 안에서 시작 자격과 관측이 한 번 이상 있었던 작지 고유 ID 집합. 이미 열려 있던 주문과 판 안에서 신규 release된 주문은 별도 층으로 제공하고, due-in-horizon OTIF의 분모와 혼용하지 않는다. 전체 release 코호트에서 한 번도 후보가 되지 않은 작지 비율도 보고한다. 후보 관측 미비로 판단 불가인 작지는 unknown으로 분리하고 비율을 제공한다.

물류 귀속은 더 제한적이다. 하역 직후 부족이 해소되어 실제 시작되었다고 관측되면 '재고 제약 해소와 시간적으로 일치'라고 표현한다. 하역을 앞당겼을 때 실제 정지 비용이 얼마나 감소하는지, 여러 품목이 동시에 부족할 때 무엇이 가장 효과적인지를 알려면 기존 엔진의 동일 상태에서 합법적 반사실 분기를 실행해야 한다. 그래프 상 경로와 상관만으로 원인·정책 효과가 확정되지 않는다. 근거와 한계: https://arxiv.org/abs/2204.10662 ; https://link.springer.com/article/10.1007/s41060-023-00427-3 . TAKT actual blocked predicate의 외부 실증: not found.

### 2.6 재고 및 비용 보존

품목별 재고 계정 $X_{p,i}$의 변화는 커밋된 원자 상태변화 순서대로 검증한다.

$$X_{p,i}(k^+)=X_{p,i}(k^-)+Q_{p,i}^{in}(k)-Q_{p,i}^{out}(k)-Q_{p,i}^{consume}(k)+Q_{p,i}^{produce}(k)+Q_{p,i}^{adjust}(k).$$

수량 단위는 품목마다 명시하고 서로 다른 품목의 개수를 무의미하게 더하지 않는다. 트럭 화물도 품목별 전후 잔액을 같은 방식으로 추적한다. 계정→트럭 transfer는 source delta와 truck delta를, truck→계정 transfer는 truck delta와 destination delta를 합친다. 시스템 경계를 통과하는 외부 공급, 생산 변환, 폐기, 조정 등은 각각 기록한다. 합산 시 transferId 단위로 중복을 제거하고 다품목인 경우 (transferId,itemId) 또는 실제 엔진 원자 movementId를 기본키로 한다. 이벤트-객체 join 뒤 수량 SUM은 금지. 명시적 계획 배분이 있다면 배분 총량이 물량을 초과하지 않도록 검사하되 실제 물리 lot 추적이라고 부르지 않는다.

기존 비용과 서비스 지표(프로젝트 내부 전제, 00-PROJECT-BRIEF.md 11–16행, 외부 URL not found):

$$C^{existing}=C_{\rm idle}+C_{\rm late}+C_{\rm truck}+C_{\rm inventory}+\cdots$$

$$C_{\rm late}=\sum_{o:\,close_o\le H}q_o\,r_o\,[close_o-due_o]_+.$$

$q_o$는 작지 수량, $r_o$는 기존 단위수량-tick당 비용률, close/due는 tick. 실제 코드의 horizon 경계 포함 여부를 재현하고 변경하지 않는다. 판 종료 때 열린 작지가 지각비용 0인 기존 의심 사항은 별도 연구 대상이다. 현재 연구에서는 이를 수정하거나 분석 편의로 비용을 재계산하지 않는다.

$$OTIF=\frac{|\{o:due_o\in run,\ close_o\le due_o\}|}{|\{o:due_o\in run\}|}.$$

due가 판 안에 있는 작지 중 아직 닫히지 않은 작지는 기존 정의상 분자에 들어가지 않는다. 비용 장부는 고유 chargeId 집합에서 합산하며, 진단용 원인배분 금액을 원장에 추가하지 않는다. 비용/OTIF/법 위반/외부수요가 계측 ON/OFF에서 완전히 동일해야 하는 것이 계측 채택의 선행 조건이다.

### 2.7 적합성(conformance) 검증

발견 모델은 OC-DFG로 가볍게 시작하고, 의미론적 검증은 실제 엔진 명세로 만든 OCPN 또는 상태기계/guard로 시행한다. 동일 데이터로 모델을 학습하여 fitness만 높인 결과를 정답 검증으로 간주하지 않는다. van der Aalst, 2023, Mathematics, Section 5.2는 객체 관계 카디널리티와 행동 기반 검사를 설명한다: https://doi.org/10.3390/math11122691 . Lukas Liß, Jan Niklas Adams, Wil M. P. van der Aalst, 2023, ER 2023, pp. 201–219, Object-Centric Alignments, https://doi.org/10.1007/978-3-031-47262-6_11 ; https://arxiv.org/abs/2305.05113 는 객체 간 의존성을 고려하는 정렬을 제안하고 계산량의 급격한 증가를 보고한다. 전 판을 하나의 거대 정렬로 분석하는 성능 보증은 not found.

권고 체크:
- lifecycle: release→실제 시작→close, 정차 도착→서비스→출발, 동일 트럭의 상호 배타적 상태.
- cardinality: 단일 truck의 단일 실행 투어 할당(엔진 의미론이 그러한 경우), 도크 용량, 동일 이벤트/객체/역할 키의 유일성.
- quantity/guard: 적재 용량, 재고 음수 금지(엔진 규칙에 따른 예외 명시), BOM 부족 상태에서 batch start 금지, 기존 법적 운행 한도.
- synchronization: 서비스 전제와 객체 결합이 실제 유효시점에 존재하는가.
- data quality: 누락 ID, 참조 무결성, 미해결 동시순서, time-censoring, 상태 불일치.

규칙 r의 적합률을 다음과 같이 사전 정의한다.

$$Conf_r=\frac{N_{pass,r}}{N_{pass,r}+N_{fail,r}},\qquad Coverage_r=\frac{N_{pass,r}+N_{fail,r}}{N_{applicable,r}}.$$

$N_{applicable}=N_{pass}+N_{fail}+N_{unknown}$. 적용 기회(유일 eventId, stopId, truck-tick 등)는 규칙마다 선언한다. 분모가 0이면 NA. 규칙 위반이 없더라도 coverage가 낮으면 합격으로 볼 수 없다. 이벤트-객체 정렬의 경우 모형-로그 불일치 비용은 $\min_{\gamma\in Align(L,M)}\sum_{m\in\gamma}c(m)$로 계산할 수 있다. 단위 비용, 정렬 범위, 객체 ID 매칭, 타임아웃 및 제외 건수를 명시한다. 이는 정렬의 일반적 비용 개념을 이용한 설계이며 특정 논문의 fitness 정규화 식이라고 주장하지 않는다. 관련 연구: https://arxiv.org/abs/2305.05113 .

---

## 3. 항만·조달 사례에서 가져올 수 있는 정량적 교훈

### 3.1 실제 항만 체류시간 — 데이터 논문

Hanung Nindito Prasetyo, Riyanarto Sarno, Dedy Rahman Wijaya, Raden Budiraharjo, Indra Waspada, Kelly Rossa Sungkono, 2024, Data in Brief 57, article 110906. Data of dwelling time process at container terminal: Multi-perspective based dataset. https://doi.org/10.1016/j.dib.2024.110906 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11424786/ ; 저자 논문 사본 https://lbeifits.wordpress.com/wp-content/uploads/2025/01/hanung-nindito-prasetyo-vol-57.pdf .

| 항목 | 논문 보고값 또는 본 보고서 산술 |
|---|---|
| 관측 기간 | 2021년 7–9월, 3개월 |
| 이벤트 수 | 952,069 |
| 케이스 수 | 95,648 |
| 활동 유형 / 속성 | 20 / 12 |
| 활동 유형별 최소·최대 빈도 | 18 / 95,648 |
| 케이스당 평균 행 수(본 보고서 계산) | 952,069 / 95,648 ≈ 9.954 |
| 체류시간 경계 | 선박에서 컨테이너를 내려놓는 시점부터 항만 터미널 출문까지 |

수치 출처: 논문 Specifications Table, Section 3 Table 1(원문 PDF p.3 이미지 확인). https://lbeifits.wordpress.com/wp-content/uploads/2025/01/hanung-nindito-prasetyo-vol-57.pdf . 데이터: https://data.mendeley.com/datasets/yvp2b4rtp3/1 .

논문 Fig. 6에 제공된 한 케이스의 예시 timestamp를 계산하면 2021-07-07 17:32 DISCHARGE에서 2021-07-08 23:45 TRUCK_OUT까지 30시간 13분이고, TRUCK_IN 23:21부터 TRUCK_OUT 23:45까지 24분이다. 이는 그림에 표시된 시각 간격의 산술 예이며 전체 평균이나 순수 트럭 대기시간이 아니다. 하역 준비, 작업 서비스, 문서 승인, 트럭 도착의 서로 다른 기준점을 분리해야 한다는 교훈을 준다. https://lbeifits.wordpress.com/wp-content/uploads/2025/01/hanung-nindito-prasetyo-vol-57.pdf , Fig. 6.

중요한 한계: 이 자료의 기본 Case_ID는 컨테이너/해당 방문 중심이고, Yard_Block·yard slot·role 같은 속성은 관측되지만 논문이 완전한 다객체 트럭·운송·작지·도크의 개체 ID와 E2O 연결을 보장하지 않는다. role은 작업자 고유 ID와 동치가 아니다. 따라서 컨테이너 방문 간 동일 트럭 식별, 공유 도크 이벤트 ID 복구, 실제 물리 차단 정답을 이 자료만으로 확보할 수 있다는 증거는 **not found**. 정량적 OCPM 대 flat 진단 개선률 역시 **not found**. 논문 자체는 데이터 기술 연구다.

### 3.2 다른 항만 연구 — 실제 사례에서의 한계

| 문헌 | 관측 내용 | 적용 교훈/한계 |
|---|---|---|
| Bambang Jokonowo, Riyanarto Sarno, Siti Rochimah, 2019, ICTS, pp.103–108, Extracting Audit Trail Data of Port Container Terminal for Process Mining | 동부 인도네시아 항만 사례 4곳 관찰, 현대 항만 1곳의 수입 컨테이너 dwell-time KPI 추출 적용 | 데이터 추출과 측정 경계의 중요성. OCPM 정확도 비교나 시간 절감 수치는 not found. 기관 초록 확인, 논문 전문 검증 아님. https://doi.org/10.1109/ICTS.2019.8850984 ; https://scholar.its.ac.id/en/publications/extracting-audit-trail-data-of-port-container-terminal-for-proces/ |
| Yongjae Lee, Kikun Park, Hyunjae Lee, Jongpyo Son, Seonhwan Kim, Hyerim Bae, 2024, Maritime Transport Research 7, 100116 | 부산 컨테이너 터미널 이벤트로 이상 사례와 XAI를 분석하고 주요 요인 6개(온도, 중량, 항차, 블록, 선사, 양하월)를 보고 | 진단은 외생 조건·공간·시기와 층화해 비교할 필요. 객체 중심 비교나 무작위 처치 효과가 아니며 본 조사에서 전문 직접 접근 403, 확인한 근거는 출판사 검색 초록 및 대학 서지. https://doi.org/10.1016/j.martra.2024.100116 ; https://scholar2.pusan.ac.kr/en/resources/01a1937b-97f8-7dd3-8586-5a70b5139ed6 |

두 번째 논문의 6개 요인이나 첫 번째 논문의 4개 사례를 TAKT의 차량 경합 효과 크기 또는 목표 성능으로 차용하지 않는다.

### 3.3 실제 조달 사례 — 다대다 연결의 중요성

Alessandro Berti, Urszula Jessen, Gyunam Park, Majid Rafiei, Wil M. P. van der Aalst, 2023-07-16 online, 2025년 권호, International Journal of Data Science and Analytics 20, 475–497, Analyzing interconnected processes: using object-centric process mining to analyze procurement processes. https://link.springer.com/article/10.1007/s41060-023-00427-3 .

원문 Sections 4, 5, 8–10의 비교 결과:

| 관측 결과 | 해석 |
|---|---|
| 구매 요청 문서가 여러 구매 주문과 연결되어 전통 추출의 구매 요청 수가 실제 고유 문서 수보다 크게 계산됨 | TAKT에서 하나의 receipt가 두 작지에 연결된 경우와 동일한 종류의 수렴 위험. 정확한 과대계수는 not found |
| 결제 취소/reversal을 반영하지 못한 전통 추출이 E2E 시간 왜곡 | 최초/최종 이벤트 선정, 취소와 변경의 정체성 추적 필요 |
| 업무량(열린 문서 수)과 처리시간의 상관계수 0.89 | 경합과 처리시간의 관계를 분석할 동기. 인과 추정값 또는 비용개선율이 아님 |
| 변경 활동 150회 이상인 구매 주문, 20개 초과 주문과 연결된 송장 식별 | 다중 관계가 이상처럼 보일 수 있으므로 정상 대량 연결/변경도 도메인 확인 |
| 예시 추출시간 구매요청 약 10초, 송장 품목 약 95초 | 데이터 추출/관계 생성 비용을 측정해야 하나 TAKT의 처리시간 목표로 가져오지 않음 |

위 수치 및 사례 출처: https://link.springer.com/article/10.1007/s41060-023-00427-3 , Section 8, Fig.13, Table 7. 연구는 실제 개선 조치를 논의했으나 통제 실험에 의한 정량적 사후 비용 절감률 또는 정확도 향상률은 본 조사에서 **not found**. 사례의 교훈은 OCPM 진단을 구조화할 근거이지 개선 규모의 보장값이 아니다.

또한 원문 Section 5는 연결성분 기반으로 데이터 일부를 선택하고 진행 중인 사례를 필터링하는 방법을 사용한다. TAKT에서 truck와 stock account가 재사용되면 하나의 연결성분이 여러 투어나 많은 주문을 연결할 수 있다. 따라서 전 판 연결성분을 독립 실험 표본으로 간주하지 말고, 분석의 의미 단위(정차/투어/작지)와 통계 단위(독립 판/seed block)를 분리해야 한다. 미완료 주문 제외는 진단 보조 분석에서만 명시적 코호트로 허용하며 기존 장부와 OTIF에서 제거하지 않는다. 근거: https://link.springer.com/article/10.1007/s41060-023-00427-3 ; https://www.informs-sim.org/wsc23papers/124.pdf .

### 3.4 OPerA의 실제 금융 사례 — 평탄화 오류의 정량적 예

Park·Adams·van der Aalst, 2022, ER 2022, Section 5.2, https://arxiv.org/abs/2204.10662 .

저자 사례에서 전통 케이스 중심 분석으로는 Send 활동이 1,799개 신청에서 반복된 것으로 보였으나 실제로는 개별 offer당 한 번 실행되는 활동이었다(92 offer는 생략). Send sojourn time도 약 2일 23시간으로 나타난 값과 객체 중심에서 약 15분으로 나타난 값이 크게 달랐다. 이는 평탄화에 의해 서비스 대상 객체와 시간의 의미가 바뀌는 구체적인 사례다. 다만 자동차 물류의 차단 분류 정확도를 검증한 것이 아니다. 연구의 모델 의존성 및 불완전 로그 한계도 같이 고려해야 한다. https://arxiv.org/abs/2204.10662 .

### 3.5 근거 판정

확립: ID가 보존된 다객체 데이터는 평탄화 수렴의 중복을 명시적으로 셀 수 있으며 준비 조건의 시간 관계를 표현할 수 있다.

실증된 사례: 특정 조달 및 금융 로그에서 단일 케이스 선택이 문서 수·처리시간을 왜곡한다는 비교 결과가 있다.

미입증: 자동차 인바운드 물류에서 OCPM을 사용했을 때 정지비용, OTIF, 실제 blocked-order 정답 정확도가 일정 비율만큼 개선된다는 외부 근거는 **not found**. 항만 dwell time과 자동차 조립 자재 부족은 다른 물리·업무 과정이다.

근거 URL: https://doi.org/10.3390/math11122691 ; https://arxiv.org/abs/2204.10662 ; https://link.springer.com/article/10.1007/s41060-023-00427-3 ; https://doi.org/10.1016/j.dib.2024.110906 .

---

## 4. 공개 OCEL 데이터·스키마·오픈 도구

### 4.1 데이터셋 후보

| 자료(저자/연도/발행처) | 규모·형식·성격(확인 범위) | TAKT 사용 및 한계 | URL |
|---|---|---|---|
| Container Logistics Object-centric Event Log, Benedikt Knopp·Nina Graves, 2023, Zenodo v1 | 35,761 이벤트, 14 이벤트 유형, 14,013 객체, 7 객체 유형. CPN Tools 합성, SQLite 및 CPN 모델 | 다객체 동시 관계, 용량 예약, 컨테이너 재예약, 고유 ID 검증. 실제 자동차 수치 아님 | https://zenodo.org/records/8289900 ; https://www.ocel-standard.org/event-logs/simulations/logistics/ |
| 같은 물류 로그 v2 | Zenodo 검색 레코드 확인, 직접 열기 429. v1과 데이터 차이·해시 미검증 | 버전 고정. v2를 사용하면 파일 자체 검증 필요 | https://zenodo.org/records/8428084 |
| Event Log Dwelling Time Dataset, Hanung Nindito Prasetyo·Riyanarto Sarno·Kelly Rossa Sungkono·Indra Waspada·Raden Budiraharjo, 2023, Mendeley Data v1 | 익명화 xlsx 23.8 MB, CC BY 4.0(데이터 저장소 표시), 실제 컨테이너 단일 케이스 로그. 논문 2024 별도 저자목록 | 단일 케이스 dwell-time 기준, 단계별 시간/결측 검증. 데이터셋 원파일을 이번 조사에서 전수 재계산하지 않음 | https://data.mendeley.com/datasets/yvp2b4rtp3/1 ; https://doi.org/10.1016/j.dib.2024.110906 |
| 동일 dwell-time 자료 v2 | v1 저장소에 2024-06-26 최신판 표시. v2 접근 시간 초과 | 세부 컬럼 변경·수량·라이선스: not found | https://data.mendeley.com/datasets/yvp2b4rtp3/2 |
| Procure-to-Pay, Order Management, Inventory Management, Hinge Production, OCEL 공식 컬렉션 | 시뮬레이션 자료를 포함한 형식별 공식 목록. Order Management 예제 21,008 이벤트, 10,840 객체, 11/6 유형 | 물류 외 여러 객체·상태·관계 파서 회귀검증에 적합. 실측 ground truth라고 가정하지 않음 | https://www.ocel-standard.org/event-logs/overview/ ; https://www.ocel-standard.org/tool-support/examples/order-management/ |
| Collection of Object-Centric Event Logs, Alessandro Berti, 2026, Zenodo | JSON 및 SQLite 예제 컬렉션(P2P/O2C/transfer order 포함) | 작은 형식 호환성 시험. 상세 진단 정답은 not found | https://zenodo.org/records/18333927 ; https://zenodo.org/records/18334009 |
| IoT-Enriched OCEL Dataset for the Cargo Pickup Process at a Major Chinese Port, Jia Wei 외, 2026 Zenodo | 검색 레코드와 관련 저자 GitHub README 확인. 관련 저장소는 전통 및 IoT 포함 CPN 합성 로그를 설명 | 비동기 센서·동기 업무 사건 시험 후보. Zenodo 파일 직접 열기 cache miss, 이 레코드와 저장소의 정확한 파일 대응·표본 수·실측 여부 독립 확인 not found. 실측 성능 근거로 사용하지 않음 | https://zenodo.org/records/22019684 ; https://github.com/JennyJiaW/OCELs_CargoPickup |

Knopp·Graves 2023 로그에서 실제로 명시한 객체는 Container, Customer Order, Transport Document, Truck, Forklift, Vehicle, Handling Unit의 일곱 유형이다. 이 데이터는 주문과 운송문서, 운송 차량 예약, 컨테이너의 탑재 및 재예약 등 다양한 qualifier가 있어 TAKT의 관계 내보내기 검증에 유용하다. 다만 컨테이너/handling unit이라는 실체를 TAKT 합산 재고의 가상 lot로 전용할 근거는 없다. 데이터와 CPN 설명: https://zenodo.org/records/8289900 .

### 4.2 표준과 스키마

| 문서 | 직접 URL |
|---|---|
| OCEL 2.0 명세(2023-10-16 고정 버전) | https://www.ocel-standard.org/2.0/ocel20_specification.pdf |
| JSON schema | https://www.ocel-standard.org/2.0/ocel20-schema-json.json |
| XML XSD | https://www.ocel-standard.org/2.0/ocel20-schema-xml.xsd |
| SQLite relational schema | https://www.ocel-standard.org/2.0/ocel20-schema-relational.pdf |
| JSON 형식 안내 | https://www.ocel-standard.org/specification/formats/json/ |
| XML 형식 안내 | https://www.ocel-standard.org/specification/formats/xml/ |
| 공식 명세 개요 | https://www.ocel-standard.org/specification/overview/ |

공식 개요는 OCEL 2.1 CSV 및 번들 CSV/Parquet 개정을 안내한다. 본 연구는 비교 재현성을 위해 우선 2.0 SQLite를 고정하고 필요 시 JSON 왕복을 검증하도록 제안한다. 2.1 지원 버전과 모든 툴 간 상호 운용성을 실측하지 않았다. https://www.ocel-standard.org/specification/overview/ .

권장 저장 계층은 raw events, event_object, object, object_attribute_history, object_relation(validity 별도), movement, ledger, oracle(별도 접근 통제)로 구성하고 외부 공유는 표준 SQLite/JSON exporter로 수행한다. OCEL 스키마 통과만으로 quantity/장부 무결성이 보장되지 않으므로 도메인 검사를 추가한다.

### 4.3 구현 도구

| 도구/저자 | 문서에서 확인한 기능 | 권고 사용 및 주의 | URL |
|---|---|---|---|
| PM4Py, Python 공개 코드 | OCEL 2.0 read/export; OC-DFG, OCPN, 객체 그래프, flatten 등 | 첫 파서·집계·회귀 테스트. same timestamp merge/drop 계열 API를 무조건 호출하지 말 것. 설치 버전/라이선스 및 특정 기능 실제 구동은 미검증 | https://www.ocel-standard.org/tool-support/libraries/pm4py/ ; https://github.com/process-intelligence-solutions/pm4py/blob/release/docs/source/api.rst |
| OCPA, Jan Niklas Adams·Gyunam Park·Wil M. P. van der Aalst, 2022, Software Impacts, 100438 | OCEL 관리, 객체 중심 발견, fitness/precision, 성능, 제약 분석 | OPerA 계열 성능 분석 교차검증. 지원 OCEL importer와 qualifier 보존 여부를 버전별 테스트 | https://github.com/ocpm/ocpa ; https://doi.org/10.1016/j.simpa.2022.100438 |
| OCPM(JS), Alessandro Berti | OC-DFG/OCPN, 시각화, 선언적 검사, 통계 분석 | 연구원 수동 확인. 웹 도구에 사내 원본을 업로드하는 대신 로컬/합성 데이터 검증. 실제 소스 라이선스 및 배포 형태 별도 확인 | https://www.ocpm.info/ ; https://www.ocpm.info/ocel_demo.html |
| ProM OCELStandard | 공식 페이지에서 OCEL 1.0/2.0 JSON/XML/SQLite 및 발견·필터 지원 안내 | 독립 파서/시각화 기준 | https://www.ocel-standard.org/tool-support/software/ocpm_prom/ |
| Object-Centric Alignments 구현(논문 공개) | 객체 의존성 포함 정렬 | 작은 실행 조각에서 검사, 큰 범위 타임아웃/제외율 기록 | https://arxiv.org/abs/2305.05113 |

도구의 공개 코드/문서 존재와 실제 우리 엔진에서의 호환성은 다르다. 패키지를 설치해 실물 데이터 파일을 모두 구동한 결과, 라이선스 전수 검토, 전체 판에서의 메모리/실행시간 벤치마크: **not found**. 공개 프로세스 마이닝 데이터는 parser 회귀검증용으로 사용하고, 물리량·차단 정확도와 비용 개선은 TAKT에서 별도 검증한다.

---

## 5. 소형 계측판과 평탄화 비교 — 합성 이벤트 검산 수행

### 5.1 시험의 지위 및 실험 팔

이 절은 공개 데이터의 실측 결과가 아니라 이 채팅에서 만든 결정론적 합성판의 검산이다. 실제 TAKT 저장소의 엔진에 계측 훅을 추가하거나 시뮬레이터를 실행하지 않았다. 따라서 실제 구현 완료 및 성능 합격을 주장하지 않는다. 소형 판의 수치·정답은 아래 명시된 시험 명세 자체에서 유도한다.

다음 실험 팔을 구분한다.

| 팔 | 데이터·알고리즘 | 목적 |
|---|---|---|
| O: 기존 엔진 계측 OFF | 동일 초기상태/수요/시드/정책, 기존 장부 | 무변경 확인 기준 |
| I: 계측 ON | 원래 엔진 동작 그대로, 상태/이벤트 읽기 전용 기록 | O와 state/ledger/legal/demand hash 대조 |
| F0: 순진한 평탄화 | I에서 주문·트럭·정차 중 하나의 case를 선택; 공유 이벤트는 케이스마다 복제, 단순 시간차 진단 | 기존 단일 케이스 위험 드러내기 |
| F1: 강화 평탄화 | 같은 관측 자료의 single-case view, 원본 eventId로 집계 dedup, 실제 비교 가능한 속성 허용 | 약한 기준만 이기는 것을 방지 |
| OC: 객체 중심 | 같은 원장, E2O/O2O·재고 상태·operation episode·동시 제약 분석 | 다객체 진단과 보존 확인 |
| Oracle | 엔진 내부 실제 guard/선정·상태 전이, 별도 저장 | 정확도 기준, 분석 팔 입력에서 격리 |

합성 검산은 F0 vs OC의 계산 및 ID 보존 확인까지 수행했고, F1의 eventId dedup으로 회복할 수 있는 값은 산술 확인했다. 실제 O/I와 F1 전체 진단·OC 도구 실행은 후속 구현 사항이다. 특히 F1이 모든 관측 관계와 재고 상태를 관계형 join으로 재구성하면 OC와 동등해질 수 있다. 그런 경우 객체 중심 형식이 수학적으로 우월하다고 주장하지 않고 유지보수·감사성의 실익만 별도로 평가한다.

### 5.2 합성판: 상태와 이벤트

tick=30초, H=16 ticks를 시험 경계로 설정. 소스 U, 조립 P, 도크 DU·DP 각 용량 1, 트럭 T1/T2, 투어 V1/V2, 정차 S1(T1,U), S2(T2,U), S3(T1,P). T2는 추적 대상 X/Y 물량과 무관한 도크 작업을 한다. T1과 T2는 동일 tick에 DU에 도착하며 사전 고정 순서로 T2가 우선 할당된다. 법규 제약은 기존 규칙을 바꾸지 않으며 이 짧은 합성 사례에서는 신규 위반을 구성하지 않는다. 실제 법규 검사 결과는 엔진 실행 전에는 not found.

P 초기 X=1, Y=0. U 초기 X=0. T1 초기 X 화물=0. O1/O2는 tick3에 release. O1은 X 2개와 Y 1개, O2는 X 1개를 필요로 한다. 각 1배치, 서비스 길이 2 tick. O1을 먼저 시작하는 FIFO head-only 정책을 시험 전 가정으로 고정한다. O1은 tick14 due, O2는 tick15 due(기존 장부의 일반 예시; 실제 프로젝트 due 생성 규칙 아님). tick4에 U에 X2 외부 준비, tick5에 P에 Y1 외부 입고. T1은 U에서 X2를 적재, P로 운송해 입고한다. O1/O2는 실제 입고의 계획상 수혜 참조로만 연결하며 물리 lot 배분은 없다. O1은 실제로 P 계정에서 X2/Y1을, O2는 X1을 소비한다.

| eventId | tick | 활동 | 주요 관계/상태 변화 |
|---|---:|---|---|
| e01 | 2 | arrive | T1,V1,S1,DU |
| e02 | 2 | arrive | T2,V2,S2,DU — e01과 다른 사건 |
| e03 | 2 | dock_start | T2,S2,DU 점유 시작 |
| e04 | 3 | release | O1,P |
| e05 | 3 | release | O2,P |
| e06 | 4 | source_ready | U:X +2, T1의 픽업 요청 준비됨 |
| e07 | 5 | Y_receipt | P:Y +1 |
| e08 | 6 | dock_end | T2,S2,DU 해제 |
| e09 | 6 | dock_start | T1,S1,DU 할당 |
| e10 | 8 | pickup_end | T1,S1,DU 해제, U:X -2, T1:X +2 |
| e11 | 8 | depart | T1,V1,S1 |
| e12 | 10 | arrive | T1,V1,S3,DP |
| e13 | 10 | dock_start | T1,S3,DP |
| e14 | 11 | unload_end | T1,S3,DP, P:X +2, T1:X -2, DP 해제; O1/O2 planned_recipient |
| e15 | 11 | batch_start | O1,P, P:X -2, P:Y -1 |
| e16 | 13 | order_close | O1,P, 라인 해제 |
| e17 | 13 | batch_start | O2,P, P:X -1 |
| e18 | 15 | order_close | O2,P, 라인 해제 |

tick 내부 e08→e09, e14→e15, e16→e17은 엔진이 제공한 커밋 순서로 처리한다. e01/e02는 같은 tick/활동/도크를 공유해도 별도의 arrival이다. 정답 파일에 미리 적은 상태 의미: O1은 [3,11)에서 head이고 라인이 비어 있으나 재고 부족, O2는 O1을 앞질러 시작할 수 없고 X1 자체는 충분; [11,13)에는 라인 점유 상태. 따라서 O2는 자재 부족으로 인한 실제 차단이 아니다.

### 5.3 정답 수작업 계산과 실행 검산 결과

합성 상태 변화와 관계를 JavaScript로 순회하여 eventId 수, 주문/트럭 투영 수, 고유 입고량, 준비·경합 구간, 재고 수지를 계산했다. 다음 표는 계산 결과이며 외부 문헌 수치가 아니다. 개념 근거: https://doi.org/10.3390/math11122691 ; https://arxiv.org/abs/2204.10662 .

| 비교 항목 | ground truth | F0 결과 | OC/고유 ID 검산 결과 |
|---|---:|---:|---:|
| 전체 이벤트 | 18 | 주문 투영 8행(서로 다른 ID 7개), 트럭 직접 투영 10행 | 18 |
| e01/e02 동시 도착 수 | 2 | 활동·tick만 dedup하면 1로 잘못 합칠 수 있음 | 2 유지 |
| 공유 입고 e14 횟수 | 1 | 주문별 2행 | 1 |
| P:X 입고 수량 | 2개 | join SUM 시 4개 | 2개 |
| T1 U 도착~서비스 시작 | 4 tick | 4 tick을 모두 도크 대기로 명명 | 4 tick 총대기 |
| material-first 자재 준비 대기 | 2 tick | 구분하지 못함 | 2 tick |
| 준비 후 도크 경합 | 2 tick | 4 tick | 2 tick |
| raw 도크 점유로 인한 경합 가능 구간 | 4 tick | raw와 exclusive 혼동 | 4 tick(자재와 중첩 2 tick) |
| T1 U synchronization(도착2, 자재4, 도크6) | 4 tick | 준비 요인 분리 못함 | 4 tick |
| 마지막 전제 준비 후 서비스 시작 대기 | 0 tick | 단순 도착 기준 4 tick과 혼동 | 0 tick |
| 도크 서비스 점유 합계 DU+DP | 7 dock-tick | 주문 합산값은 전체 점유의 분모가 아님 | 7 dock-tick |
| O1 실제 자재 차단 | 8 tick | release→공유 receipt 기준 8 tick | 8 tick |
| O2 실제 자재 차단 | 0 tick | release→공유 receipt 기준 8 tick | 0 tick |
| 실제 차단 주문 수 | 1/2 | 2/2 | 1/2 |
| 최종 U:X/P:X/P:Y/T1:X | 각각 0 | 중복 입고 합계로 재고 복원하면 오류 | 각각 0 |

참고로 tick 단위 결과는 각각 30을 곱해 초로 변환한다. T1 사전 대기 4 tick=120초, exclusive 자재와 도크 경합 각 60초, O1 차단 8 tick=240초. 예제의 장부상 idle은 실제 코드에서 자재 차단과 일치하는 predicate일 때 8 plant-tick이 된다. 엔진의 비용률은 정하지 않았고 실제 비용 원장을 실행하지 않았으므로 금액은 not found. 예제의 정시율은 지정 due에서 두 작지가 모두 제때 완료되어 2/2이지만 이 값은 정책 효과가 아닌 구성한 예제의 산술이다.

이 시험에서 F0 차단 예측은 O1/O2를 모두 양성으로 분류한다. 따라서 TP=1, FP=1, TN=0, FN=0, precision=1/2, recall=1, F1=2/3. OC 상태 predicate 결과 TP=1, FP=0, TN=1, FN=0, precision=recall=F1=1이다. 관측 2개 주문의 단순 예제에서 나온 값이므로 신뢰구간이나 전체 판 일반화 근거는 아니다. blocked-duration MAE는 F0=(|8−8|+|8−0|)/2=4 tick/order, OC=0 tick/order. 이 비교의 F0는 명시적으로 정의된 순진한 규칙이며 일반적인 모든 전통 마이닝 도구의 한계를 증명하지 않는다.

### 5.4 재현 절차 및 구현 검증

의사코드(시험 명세, 실제 엔진 코드 아님):

    initialize P.X=1, P.Y=0, U.X=0, T1.X=0
    for tick in [0,H):
        replay committed events of tick in actual phase order
        on source_ready: U.X += 2
        on Y_receipt: P.Y += 1
        on pickup_end: U.X -= 2; T1.X += 2
        on unload_end: T1.X -= 2; P.X += 2
        on batch_start: consume actual BOM from P stock
        on order_close: free line
        validate nonnegative balances and event IDs
        evaluate head selection, line free, material predicate
        track pre-service missing-material and raw dock flags
    flatten_by_order: one row per unique (eventId,orderId)
    flatten_by_truck: one row per unique (eventId,truckId)
    sum original receipt by unique event/transfer/item
    sum flat receipt copies; compare to unique amount
    compare predicted blocked intervals to oracle

실행한 검산에서 18개 이벤트, 주문 flat 8행/고유 7개, 트럭 flat 10행, e14의 주문 복제 수 2, 물리 입고 2 vs 순진 합산 4, raw 도크 경합 4와 중첩 2, exclusive 자재/도크 각 2, 도크 서비스 7, 최종 추적 재고 0을 얻었다. 소형 판의 oracle은 미리 기술한 시간 구간과 BOM에서 독립적으로 읽어 비교하는 방식이다. 단, 코드 실행의 실제 엔진 guard hook과 독립 계측 파이프라인을 사용한 블라인드 시험은 아직 수행하지 않았다. 본 절의 양성 결과는 식과 원자료 설계의 일관성 검산이지 OCPM 패키지 성능 검증이 아니다.

### 5.5 다음 시험의 반증 조건

| 시험 | 주입/관찰해야 할 내용 | 사전 실패 판정 |
|---|---|---|
| identity | 같은 timestamp/activity의 서로 다른 도착, 공유 하역, 투어 반복 방문 | 하나라도 다른 사건을 병합하거나 원본 ID를 잃음 |
| quantity | 여러 작지와 연계된 입고, 분할 입고·부분 완료·품목 전환 | 원장 또는 재고 흐름 차이가 0이 아님(실수 사용 시 선언한 엔진 정밀도 초과) |
| duration | 동시 대기·준비 철회·도크 슬롯 2개·법적 휴식·동시 해제/할당 | 반개구간 합, 점유 시간 또는 정답 대기 불일치; tick 정수에서는 0 tick 오차 요구 |
| blocking | 라인 점유, 미선택 주문, 물량 충분, 여러 BOM 부족, head 전환, H까지 미완료 | 실제 차단과 잠재 부족/단순 지각의 혼동 |
| conformance | 잘못된 도크 중복 점유, 재고 부족 시작, 고아 이벤트 참조 등을 복제 로그에서 인위적으로 생성 | 알려진 위반 누락 또는 정상 동시 사건 위반 오판; 실제 실행 변경 금지 |
| censoring | H 경계에 진행 중 pickup/도크 대기/열린 작지 | 미완료를 제거하거나 0시간으로 기록, due-in-horizon 분모 변경 |
| no leakage | 같은 시점의 미래 정보가 다른 두 실행 분기 | 미래 완료·실제 oracle이 의사결정 특징에 포함됨 |
| noninterference | 계측 ON/OFF, 동일 외부수요·정책·초기상태 | 비용 항목, OTIF, blocked 기존 지표, 법규 위반, 상태 hash 중 하나라도 비허용 차이 |
| comparative validity | F0, F1, OC를 동일 oracle과 동일 eligible 집합에 대조 | 보존은 되더라도 F1보다 진단 개선이 없음: 개선 주장 기각 또는 불확실 판정 |

실제 엔진에서 소형 결정론 판을 통과한 뒤 Leipzig의 봉인 기준판으로 확대한다. 한 차단 원인만 있는 판뿐 아니라 합류/분기와 복수 제약, 드라이버 휴식과 재고가 동시에 부족한 상황, upstream 공급과 assembly demand의 경쟁, 투어 개정, 취소, 검열, dock capacity 변경을 포함한다. 법적 제약을 꺼서 결과를 좋게 만드는 것을 금지한다. 합성 주입 판은 정상 운영 데이터와 분리하고 비교 팔 사이에는 동일한 주입·수요·비용 조건을 둔다. 근거 방법: https://arxiv.org/abs/2204.10662 ; https://arxiv.org/abs/2305.05113 ; https://www.informs-sim.org/wsc23papers/124.pdf .

---

## 6. 배치 실험 설계와 지식베이스에 기록할 불확실성

### 6.1 배포 모집단과 독립 단위

대상은 사전 정의된 자동차 인바운드 판/시나리오에서 실행되는 정상 및 장애 운영의 분포다. Leipzig/Regensburg, Skoda, Mikawa, Asan, Spartanburg는 내부 프로젝트의 판 목록이지 실제 해당 공장의 무작위 표본이 아니다(내부 00-PROJECT-BRIEF.md 5–9행, 공개 URL not found). 물량·장애·법규·차량 수의 배포 확률과 각 판 가중치: **not found**. 이를 지정하지 않으면 대표 운영 전체 개선률을 말할 수 없고, 판별 조건부 결과와 사전 등록한 동일 가중 판 평균을 별도로 표기한다.

독립 반복은 원칙적으로 독립 난수 스트림으로 구동한 판 실행의 짝/블록이다. 한 판의 수천 이벤트, 한 트럭의 여러 투어, 한 작지의 여러 tick, 한 장애 시점의 여러 후보는 같은 실행 안의 의존 관측이다. 여러 시나리오가 하나의 난수 realization/seed block을 공유하면 그 묶음 전체를 클러스터로 보존한다. 한 baseline을 여러 팔이 재사용하는 경우 각 차이의 불확실성은 서로 독립이 아니다. Law, 2023, WSC, https://www.informs-sim.org/wsc23papers/124.pdf ; finite horizon CRN 비교 참고 https://doi.org/10.1109/WSC.1990.129543 (1990 WSC, 서지/초록 수준 확인).

### 6.2 진단 성능의 측정 계약

작지 분류 기준: 정답 대상 $U$는 사전 선정한 시작 후보 관측/검증 가능한 고유 주문의 집합이며, 판 종료 미완료도 정의에 맞으면 포함한다. 실제 차단 여부 $y_o$, 예측 $\hat y_o$는 0/1. 미판정은 unknown로 별도 남긴다.

$$Precision=\frac{TP}{TP+FP},\quad Recall=\frac{TP}{TP+FN},\quad F1=\frac{2TP}{2TP+FP+FN}.$$

$$MAE_{\rm order}=\frac{\sum_{o\in U^*}|\hat T_o-T_o|}{|U^*|},\qquad IoU_{\rm interval}=\frac{|I_{\rm pred}\cap I_{\rm true}|}{|I_{\rm pred}\cup I_{\rm true}|}.$$

$U^*$는 정답과 예측 duration 모두 평가 가능한 집합. tick 또는 초 단위를 명시한다. interval IoU에서 양쪽 공집합은 별도 true-negative로 처리하거나 사전 약속한 규칙으로 표시한다. duration 오류는 양성과 음성 모두 포함한 주문 평균, 실제 차단된 양성군 평균을 각각 제공한다. 차량/정차/도크 대기 MAE는 주문과 분모를 섞지 않는다. multi-label raw 제약의 경우 유형별 precision/recall과 unknown coverage를 보고한다. 각 분모가 0이면 NA이지 0점이 아니다. 이 지표 정의는 본 시험 계약으로 명시하는 산술식이다.

Primary outcome 예: paired blocked-duration MAE 감소, 보조: blocked-order F1 증가·class별 recall·coverage, guardrail: identity/quantity/duration exactness 및 장부·법규·수요 불변성. 성공 허용 최소 차이 $\delta$ 및 신뢰수준은 사전 등록하고, 합성판의 정확 보존은 별도 hard gate. 실운영에서 허용할 $\delta$의 공개 표준값: not found. 여기서 임의로 채택 점수를 정하지 않는다.

### 6.3 짝지은 추정, baseline 재사용, 희귀 장애 과대표집

고정 시나리오/층 $h$, 독립 seed block $j=1,\ldots,n_h$, 같은 I의 로그를 분석한 flat F1과 OC의 성능 지표 $Y$를 두고, 작을수록 좋은 지표에는 $d_{hj}=Y_{F1,hj}-Y_{OC,hj}$를 사용한다. 클수록 좋은 지표는 부호를 반대로 정의한다. 단위는 해당 지표의 단위(MAE tick/order, F1 percentage points 등).

$$\bar d_h=\frac1{n_h}\sum_j d_{hj},\quad s_h^2=\frac1{n_h-1}\sum_j(d_{hj}-\bar d_h)^2.$$

독립 짝 차이 및 적절한 t 근사 가정에서

$$CI_h=\bar d_h\pm t_{n_h-1,1-\alpha/2}\frac{s_h}{\sqrt{n_h}}.$$

같은 baseline $B$를 정책 A/C가 재사용하면 $d_A=Y_A-Y_B$, $d_C=Y_C-Y_B$이며
$$Cov(d_A,d_C)=Cov(Y_A,Y_C)-Cov(Y_A,Y_B)-Cov(Y_B,Y_C)+Var(Y_B).$$

따라서 A와 C 비교를 별도의 독립 실험인 것처럼 분석하지 않는다. 같은 seed block에서 모든 팔의 벡터를 함께 보존하여 joint bootstrap/paired contrast를 사용하고, 사전 등록한 다중 비교군에는 familywise 보정(예: Bonferroni $\alpha/m$) 또는 명시된 다른 절차를 적용한다. 작은 표본에서 매우 비정규적인 F1/비율은 원시 분자·분모와 seed block bootstrap 민감도를 함께 보고하고, 불확실성 계산에서 이벤트 행을 독립 bootstrap하지 않는다.

희귀 원인 과대표집에서는 층 $h$의 실제 배포 비중 $\pi_h$를 별도로 선언한다. 독립 층에서의 배포 평균 변화와 추정 분산:

$$\widehat{\Delta}_{pop}=\sum_h\pi_h\bar d_h,\quad \sum_h\pi_h=1,\qquad
\widehat{Var}(\widehat{\Delta}_{pop})=\sum_h\pi_h^2\frac{s_h^2}{n_h}.$$

층 간 seed 공유 시 공분산 항을 추가하거나 전체 seed block을 함께 재표집한다. 유한 모집단 비복원 추출이면 해당 설계의 finite population correction을 적용할 수 있지만 독립 simulation replications에서는 위 무한/확률모집단 형태를 사용한다. $\pi_h$ 미상인 경우 희귀 장애 별 성능, macro 균등 평균, 샘플 구성비 가중 결과를 분리해 보고하고 배포 전체 효과라고 부르지 않는다. 일반 층화 평균/분산 근거: Penn State STAT 506, Lesson 6, https://online.stat.psu.edu/stat506/Lesson06 (검색 결과의 공식 확인, 직접 페이지 접근 502). 독립 반복 및 다중 성과 비교: Law, 2023, WSC, https://www.informs-sim.org/wsc23papers/124.pdf .

분모가 판별로 변하는 비율은 estimand를 구별한다: run-macro는 각 판의 비율 평균, order-micro는 가중 분자 합/분모 합. 실제 배포 목표가 전체 주문 단위이면 분자·분모 합의 비율을 seed 블록 단위 재표집으로 분석한다. rare-event 검증용 고장 종류를 균등하게 주입했더라도 실제 장애 빈도가 균등하다고 가정하지 않는다. 필요한 반복 수는 pilot에서 짝 차이 분산을 추정하고 원하는 half-width를 정해 계획하며, 모든 판에 보편적으로 적용되는 최소 seed 수는 **not found**.

### 6.4 정책 효과와 진단 효과는 별도

이 연구에서 F1과 OC는 같은 실행 로그를 분석한다. 따라서 원래 총비용·OTIF는 동일해야 한다. 계측 형식만 바꾸고 장부가 낮아졌다면 정책 성능 개선이 아니라 집계 오류 또는 비간섭 실패를 의심한다. 진단 결과를 이용한 배차 정책 자체의 변경은 새로운 실험 팔 P1으로 등록한다. 그때는 봉인 기준판 P0, 동일 외부 수요와 초기 상태, 동일 법적 제약, 같은 비용률, 동일 난수 스트림(외부수요·고장 등 원천별), 같은 horizon을 사용한다. 단순 seed 일치 외에도 정책 분기로 난수 호출 순서가 바뀌어 외생 난수 실현이 달라지지 않았는지 검사한다. CRN과 반복 비교 근거: https://www.informs-sim.org/wsc23papers/124.pdf ; https://doi.org/10.1109/WSC.1990.129543 .

실제 비용 개선은 예컨대 $\Delta C_j=C_{P0,j}-C_{P1,j}$ (양수 개선, 기존 cost unit), OTIF 변화 $\Delta OTIF_j=OTIF_{P1,j}-OTIF_{P0,j}$, 기존 legal violation 수와 기존 blocked-order 변화로 분리해 판정한다. 상대 비용 개선은 $\Delta C_j/C_{P0,j}$로 정의할 경우 분모 양수 조건과 ratio-of-means와의 차이를 명시한다. 사전 판정 계약의 relative cost bound, OTIF margin, no new legal violations, no new blocked work orders를 그대로 보존한다. 장부 변경, 가상의 lot 추적 기능, 법규 완화, 외부수요 변경은 별도 식별된 대안으로만 시험한다.

### 6.5 지식베이스에 저장할 주장 레코드

| 필드 | 내용 |
|---|---|
| claimId / status | proposed / verified_fixture / verified_engine / rejected / inconclusive |
| population | 보드, 외부 demand, 장애 종류와 발생분포, 기간, 모집단 가중치 |
| estimand | 예: seed-paired MAE difference, order-micro blocked precision |
| measurement | 분자/분모/단위, 누락/검열, raw/exclusive 여부 |
| independentUnit | seed block / independent scenario draw; baselineRunId와 dependency group |
| data provenance | engineVersion, policyId, eventSchemaVersion, logHash, demandHash, oracleHash |
| treatment/control | OFF/ON, F0/F1/OC, 또는 별도 정책 팔 |
| uncertainty | n independent blocks, stratum counts, mean, SE/CI, method, multiplicity |
| guardrail | identity, duration, quantity, cost ledger, legality, external demand hash |
| sources | 주장마다 논문/표준/데이터 원 URL 및 section, 자체 검산은 재현 명세 |
| counterevidence | 실패 seed, unknown coverage, 원인 모호성, negative controls, 제한사항 |
| decision-time | 사용 가능한 데이터 snapshot과 학습/시험 분리 |
| retrospective | oracle/후행시각, 재현 분석 버전, 결과 판정 |

이 스키마는 본 연구 제안이다. 데이터 관계 근거 https://www.ocel-standard.org/2.0/ocel20_specification.pdf ; 평가 근거 https://www.informs-sim.org/wsc23papers/124.pdf .

---

## 7. 개발 권고와 채택/기각 판정

순서:
1. READ ONLY 계측 계약을 구현해 기존 장부·법적 제약·외부 수요를 변경하지 않음. 전체 엔진 이벤트 ID와 객체의 scoped key, 실제 관측되는 재고 계정 및 상태 전이를 보존.
2. 5절 소형 합성판을 실제 엔진 test harness에 이식하여 oracle 분리, 동시 사건/중복/수량/시간 hard gate 수행. 계측 ON/OFF 해시가 일치해야 다음 단계 진입.
3. OCEL 2.0 SQLite/JSON round-trip과 공개 합성 컨테이너 OCEL 파서 테스트; dwell-time 자료는 단일 케이스 기준으로만 활용. eventId와 qualifier, 시간 정밀도, 단위, 수량 보존 검사.
4. 동일 로그를 F0/F1/OC로 분석. OPerA 형태의 명시적 readiness 시간분해와 raw/exclusive 제약, 실제 head/line/BOM guard 기반 차단 판정 비교. 데이터가 부족하면 unknown 반환.
5. 실제 독립 seed block에 대해 보드/장애 종류별 진단 성능 및 불확실성을 등록. F1보다 개선되지 않으면 진단 개선 주장 기각/불확실. 형식 이점과 성능 이점을 분리.
6. 진단 성능이 통과한 후에만 배차 레버 변경 시험. 동일 외생조건·기존 장부·법규·판정 계약 유지.

채택 hard gate: ID, 수량, 동일 시간 구간, 원장 비간섭을 보존한다. 결정론 시험에서는 exact tick과 고유 count 차이 0을 목표로 한다. 실제 판에서 진단 개선이라는 claim은 사전 정의한 차이의 구간과 실제 독립 표본 수를 보고하고 판정한다. 근거가 약하면 '보류'이지 '효과 없음 확정'이 아니다.

현재 판정:
- OCEL 데이터 모델 채택 후보: **찬성**.
- 관측 가능 guard와 물량 전이를 추가하는 계측: **찬성, 실제 엔진 구현 시험 필요**.
- 합성판의 수렴 중복 제거와 시간 분해: **검산 통과**.
- 실제 TAKT 엔진에서 수량·시간·장부·법규·수요 불변성: **not found / 미실행**.
- F1 대비 실제 blocked-order 진단 정확도 개선 및 통계적 확신: **not found / 미실행**.
- 자동차 물류 정책의 비용/OTIF 개선: **not found / 미입증**.

### 7.1 남은 근거 공백과 조사 한계

| 요청된 근거 | 현재 상태 |
|---|---|
| 실측 자동차 인바운드 다객체 로그와 차량/도크/주문/재고 계정 ground truth 모두 공개 | not found |
| OCPM과 개선된 flat 분석을 동일 실제 물류 로그에서 차단 정답으로 검증한 정량 결과 | not found |
| 인과적으로 특정 운송 요청/경합이 주문 차단을 유발했다는 직접 비교 | not found |
| 단일 case 항만 자료에 없는 공유 event ID나 물리 lot의 원상 복원 방법 | not found |
| 해당 판의 현행 엔진 도크 identity, 정확한 ledger predicate, hook 경로와 성능 overhead | not found |
| 외부 실제 장애 종류 및 보드의 배포 가중치 | not found |
| 공개 데이터 파일들의 전수 해시/실행 및 도구 버전·라이선스·상호호환성 실측 | not found |
| 접근 제한 | MDPI, ScienceDirect 직접 열기 실패는 저자/기관 사본으로 시드 논문을 확인. Zenodo v2, Mendeley v2, 중국 항만 Zenodo 레코드의 상세 접근 실패는 명시. 부산/EXTOS 추가 항만 연구는 초록·기관 자료에 한정 |
| 합성판과 실제 엔진 | 합성 이벤트의 계산은 이 채팅에서 수행했으나 실제 엔진 계측 및 실행은 하지 않음; 실제 엔진 판정으로 전용 금지 |

이 보고서는 OCPM이 모든 차단 원인을 찾아준다는 마케팅 주장을 받아들이지 않는다. 관측되지 않은 선행 조건은 unknown, 상관관계는 상관, 수량 배분은 회계, 정책 효과는 통제된 비교로만 판단한다.

## 8. 권고별 근거 URL 최종 매핑

| 권고 ID | 권고 | 근거의 성격 | 원문/공식 자료 URL |
|---|---|---|---|
| R01 | 단일 eventId와 여러 E2O/O2O 역할 보존 | 형식 명세·수렴/발산 이론 | https://www.ocel-standard.org/2.0/ocel20_specification.pdf ; https://doi.org/10.3390/math11122691 |
| R02 | truck/tour/stop/order/dock/plant-item account의 scope ID, 물리 lot 금지 | 표준 구조 + 내부 재고 제약(공개 URL not found) | https://www.ocel-standard.org/2.0/ocel20_specification.pdf ; https://www.ocel-standard.org/specification/formats/json/ |
| R03 | 동시 사건과 상태 변화 기록, as-of 결정 정보 분리 | 표준 및 timestamp 사례; 구현 제안 | https://www.ocel-standard.org/2.0/ocel20_specification.pdf ; https://link.springer.com/article/10.1007/s41060-023-00427-3 |
| R04 | OPerA synchronization/waiting/service/pooling/lagging 분해 | ER 2022 정식 논문 | https://doi.org/10.1007/978-3-031-17995-2_20 ; https://arxiv.org/abs/2204.10662 |
| R05 | raw 동시 제약과 보존형 exclusive 대기 분리; 물리 인과효과로 해석하지 않기 | OPerA 시간 모델에서 유도한 TAKT 정의 | https://arxiv.org/abs/2204.10662 ; https://doi.org/10.3390/math11122691 |
| R06 | 차량 가용성·도크 점유·자재 준비와 실제 주문 차단 분리 | 다객체 모델 기반 설계; 실제 TAKT guard 검증 필요 | https://arxiv.org/abs/2204.10662 ; https://zenodo.org/records/8289900 |
| R07 | 고유 transfer/item·chargeId로 물량/장부 집계 | 집합 기반 보존 및 내부 장부 제약 | https://doi.org/10.3390/math11122691 ; https://www.ocel-standard.org/2.0/ocel20_specification.pdf |
| R08 | flat F0/F1과 OC를 같은 로그에서 비교; 원본 ID dedup 기준 포함 | 조달·금융 실제 사례와 합성 검산 | https://link.springer.com/article/10.1007/s41060-023-00427-3 ; https://arxiv.org/abs/2204.10662 |
| R09 | 항만 dwell 자료로 시간 경계/검열 테스트, OCPM 정답으로 오인 금지 | 실제 데이터 논문·저장소 | https://doi.org/10.1016/j.dib.2024.110906 ; https://data.mendeley.com/datasets/yvp2b4rtp3/1 |
| R10 | 합성 container OCEL와 CPN으로 다대다 관계·파서 테스트 | 공개 합성 데이터 | https://zenodo.org/records/8289900 ; https://www.ocel-standard.org/event-logs/simulations/logistics/ |
| R11 | OCEL 2.0 SQLite/JSON/XML 스키마 고정 및 round-trip | 공식 표준·검증 스키마 | https://www.ocel-standard.org/2.0/ocel20_specification.pdf ; https://www.ocel-standard.org/2.0/ocel20-schema-relational.pdf ; https://www.ocel-standard.org/2.0/ocel20-schema-json.json ; https://www.ocel-standard.org/2.0/ocel20-schema-xml.xsd |
| R12 | PM4Py/OCPA/ProM로 독립 파서 및 발견·성능 검증 | 공개 구현 문서·Software Impacts | https://github.com/process-intelligence-solutions/pm4py/blob/release/docs/source/api.rst ; https://github.com/ocpm/ocpa ; https://doi.org/10.1016/j.simpa.2022.100438 ; https://www.ocel-standard.org/tool-support/software/ocpm_prom/ |
| R13 | 정합성·정렬은 규칙별 적용 분모, unknown, 시간 제한 포함 | 객체 중심 적합성 이론·구현 | https://doi.org/10.3390/math11122691 ; https://doi.org/10.1007/978-3-031-47262-6_11 ; https://arxiv.org/abs/2305.05113 |
| R14 | 독립 seed block 짝지은 비교, baseline 재사용 공분산, 다중 비교 보정 | 시뮬레이션 출력 분석; 수학적 공분산 유도 | https://www.informs-sim.org/wsc23papers/124.pdf ; https://doi.org/10.1109/WSC.1990.129543 |
| R15 | rare fault 과대표집의 배포 가중치 및 층별 불확실성 | 층화 표본 이론 + 프로젝트 가중치 미상 | https://online.stat.psu.edu/stat506/Lesson06 ; https://www.informs-sim.org/wsc23papers/124.pdf |
| R16 | 실제 엔진 소형판과 holdout에서 identity/duration/quantity/진단 반증, 계측 ON/OFF 비간섭 | 본 연구 검산·제안; 실제 엔진 증거 not found | https://doi.org/10.3390/math11122691 ; https://arxiv.org/abs/2204.10662 ; https://www.informs-sim.org/wsc23papers/124.pdf |
| R17 | 진단 변화와 정책 효과 별도; 기존 장부·법규·외부수요 불변 | 프로젝트 판정 계약(내부 URL not found), 독립 반복 비교 | https://www.informs-sim.org/wsc23papers/124.pdf ; https://doi.org/10.1109/WSC.1990.129543 |
