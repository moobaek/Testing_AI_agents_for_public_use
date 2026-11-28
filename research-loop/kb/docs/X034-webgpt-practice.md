---
id: X034-webgpt-practice
question_id: X034
domain: factory-sim
source: webgpt-practice
title: 재진입 팹의 공정 대기시간 제한
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #11 — 단순 생산량 최적화가 공정 사이 허용 대기시간 위반으로 수율을 떨어뜨리는 상황을 모델링해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X034 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X034 — 반도체 팹의 공정 간 시간 제한: 현장 실무·표준·벤더 관점

조사 기준일: 2026-11-28. 일반 웹 검색 및 GitHub 플러그인 사용. Deep Research 미사용.

## 0. 이 보고서가 기존 조사에 추가하는 것

기존 X034 일반 보고서(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X034/webgpt.md, 조회 blob SHA add4d8ad5572ec39f5e6f8ef738cf66afa95975f)를 먼저 읽었다. 기존 보고서는 SMT2020의 CQT 연구 수치, PySCFabSim 소스와 LVHM 경로 직접 집계, 확률적 터널 방출, 재작업과 비용을 포함한 holdout 시험을 이미 폭넓게 다룬다. 따라서 이 편에서는 해당 논문·표를 다시 전사하지 않고, **현장에 설치할 수 있는 MES/APS의 계약, 표준화된 사건 계측, 품질 처분의 권한, 반도체 업체가 공개한 설계 및 수치, 벤더 PoC의 증거 한계**를 보강한다. 사용자 지정 세 종자 자료는 다시 확인했다.

**핵심 판정:** TAKT의 Q-time은 센서 이상 점수나 단일 납기 페널티가 아니라, 제품·공정 방문·품질 규격 버전에 귀속된 실행 계약이어야 한다. 스케줄러의 방출 허가, MES의 품질 격리·처분, 설비의 실제 처리 사건, 회계상의 재작업·폐기·가용량 손실을 별도 계층으로 둔다. 특히 위반 수만 줄이는 release gate를 도입하지 말고, 입구에서 막힌 WIP와 실제 양품 수요 충족을 함께 검증한다. 근거: SEMI E157의 레시피 실행 사건(https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking), Oracle WIP의 처분 및 자원 원가 거래(https://docs.oracle.com/cd/E26401_01/doc.122/e48905/T228107T228116.htm), INFICON의 입구 대기 및 재작업 계측 제안(https://www.inficon.com/en/news/fab-tradeoffs-higher-cycle-time-for-higher-yield).

이 문서의 증거 구분:

| 등급 | 뜻 | 판정에 사용하는 방법 |
|---|---|---|
| S | 표준 발행기관의 공개 범위·정의·상태 | 인터페이스·KPI·품질관리 체계 설계 근거. 제품별 허용 시간까지 표준화되었다는 뜻은 아님 |
| P | 제조사가 공개한 제품 취급 사양 | 해당 재료, 제품, 환경, 시작·종료 사건에 한정 |
| V | 공급사 문서·고객 사례 | 실제 구현 기능 또는 제안 관행의 근거. 홍보 수치 및 PoC는 독립 실적과 구분 |
| D | 제조사/벤더 특허의 공개 실시예 | 현장에서 고려하는 설계의 증거. 실제 설치 여부, 공정 승인 규격, 성능은 별도 |
| T | 공개 벤치마크·산업 데이터를 이용한 사례 | 데이터 형식/검증 범위의 근거. 실제 원시 trace 공개 여부는 별도 |
| R | 본 보고서의 TAKT 적용안·수학적 도출 | 외부 표준의 의무사항이나 구현 완료 사실이 아님 |

TAKT/AMS의 12단계 지도, 62개 고정 순간, 81개 채점 대상, 59/65→14/71→8/71→7/71→0/81, 설비 top-1 16/92, 직접 유지보수 성공 5/5, 평가 약 79초 및 120초 예산은 사용자 제공 내부 수치이다. 공개 독립 근거 URL: not found. Q-time 예방은 이 진단 성능을 자동으로 올려 주는 알고리즘이 아니며 별도 검증한다.

## 1. 표준이 정해 주는 것과 정해 주지 않는 것

### 1.1 설비, MES, 품질, APS의 경계

| 발행기관·문서 | 확인한 공개 범위 | TAKT에서 대응할 객체/기능(제안) |
|---|---|---|
| IEC 62264-3:2016, Enterprise-control system integration — Part 3 | 기업의 계획 기능과 공정 제어 사이에 있는 제조운영 활동 모델 | 생산계획·실행·품질·자원 활동을 분리. APS 제안을 MES 허가와 혼동하지 않음. https://webstore.iec.ch/en/publication/33511 |
| SEMI GEM300, E40 / E87 / E90 / E94, SEMI 공식 2021년 12월 튜토리얼 | 레시피 및 처리 실행, 캐리어의 반입·반출, 설비 내부 웨이퍼 추적, 캐리어 기반 작업제어 | 실제 process job, control job, carrier, substrate를 구분하고 설비/운반/로트 상태를 연결. https://www.semi.org/en/standards-watch-2021Dec/gem300-tutorial-overview |
| SEMI E157-1125, Module and Substrate Process Tracking | 공정 모듈 또는 처리 위치에서 레시피 시작·종료 및 레시피 단계 단위 사건, 공정 job·레시피·기판 식별 문맥 | MES track-in/out 외에 실제 recipe_start/end와 substep 이벤트를 보존. https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking |
| SEMI E148-0222, Time Synchronization and Definition of the TS-Clock Object | 동기화된 설비/공장 컴퓨터 시계, TS-Clock 및 동기화 상태, NTPv4 | 서로 다른 설비 이벤트 시각의 출처와 동기화 상태를 보존. https://store-us.semi.org/products/e14800-semi-e148-specification-for-time-synchronization-and-definition-of-the-ts-clock-object |
| SEMI E116, Equipment Performance Tracking | 설비·모듈 상태, 상태 전환, 지속시간 및 blocked reason을 호스트로 보고 | 고장/PM/자재대기/차단 등의 원인을 로트 시간 링크와 조인. https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking |
| SEMI E10, RAM and Utilization / SEMI E79-0422, Equipment Productivity | 가동 신뢰성·가용성·유지보수 및 생산성/OEE 관련 지표 | 정상 처리, 설비 비가동, 재작업이 차지한 시간 및 배치 활용도를 각각 계측. https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity |
| SEMI E35, Cost of Ownership (COO) | 설비 관련 단위 생산 비용; 실제 입력값 우선; 전체 COO는 수율 손실 및 기밀 데이터와 연관 | 폐기, 재작업, 소모품, 비용 발생 자원을 분리하고 독립적인 실제 원가계수 확보. https://store-us.semi.org/products/e03500-semi-e35-guide-to-calculate-cost-of-ownership-coo-metrics-for-semiconductor-manufacturing-equipment |
| SEMI E124-1107 (Reapproved 0313), OFE | 제품 믹스를 고려한 팹 수준 생산 효율 지침. 판매 페이지에서 Inactive로 명시되며 사용 가능하다고 설명. 비용 및 자산 이용률은 범위 밖 | 믹스가 다를 때 단순 lot 수 비교 금지; 생산 효율과 원가를 별도로 평가. https://store-us.semi.org/products/e12400-semi-e124-guide-for-definition-and-calculation-of-overall-factory-efficiency-ofe-and-other-associated-factory-level-productivity-metrics |
| ISO 22400-1:2014 / -2:2014 | 제조운영 KPI의 용어·구성·공식·시간·단위·측정 대상. Part 2는 공개 페이지에서 개정 예정, 2판 PRF는 아직 개발 단계 | 위반율·양품률·배치 활용률 등에 분모/기간/단위를 정의하고 버전 관리. https://www.iso.org/standard/56847.html ; https://www.iso.org/standard/54497.html ; https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/75/87563.html?browse=tc |
| ISO 9001:2026, Quality management systems — Requirements | ISO 공식 발행 상태에서 2026년 9월 6판 발행, 2015판 철회 확인 | 부적합품 관리·품질 승인·책임을 운영 모델과 구별하여 설계. 새 판의 상세 처분 조항 전문은 not found(이번 조사에서는 공개 발행 정보까지만 확인). https://www.iso.org/standard/9001 ; https://www.iso.org/standard/62085.html |

주의: 위 표준의 유료 전문을 구매하거나 인증 적합성을 심사하지 않았다. 공개 초록/범위로 확인한 사항만 표준의 내용으로 표현했다. SEMI E90/E40 등의 개별 전문에 정의된 정확한 메시지 번호, mandatory/optional 요건, OEM별 지원 수준: not found. ISO 9001의 2015판 조항 번호를 검증하지 않은 채 새 2026판에 그대로 적용하지 않는다. VDA·VDI·ASTM·SAE 및 SEMI에서 TAKT 12개 공정의 범용적인 max inter-operation Q-time 값을 일괄 지정하는 공개 규격: not found. 이 목록은 전 표준 카탈로그에 그러한 규격이 절대 없다는 주장이 아니다.

### 1.2 MES의 lot 이동 시각은 실제 반응의 시작/종료와 항상 같다고 가정하지 않는다

SEMI의 2023년 개정 활동 문서 Doc 7139는 E90과 E40을 함께 사용하는 공장에서 job 종료 시 호스트가 개별 기판 상태를 확인하는 실무와, 일부 공장의 E90 사건 추적 미실시 또는 일부 설비의 기능 부족을 설명한다(https://downloads.semi.org/web/wstdsbal.nsf/18a679096dfd445188256d35007d447d/f275eaea47a3df5788258a0d00319f06%21OpenDocument). 이 문서는 개정 활동 근거이지 강제 조항 자체가 아니다. E157의 공개 범위는 실제 레시피 실행과 기판 문맥을 더 세밀하게 계측할 수 있음을 보여준다(https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking).

TAKT에서는 지도상의 Clean/Coat/Exposure 등의 이름을 그대로 품질 시간 링크의 endpoint로 사용하지 않는다. 동일 설비군 재진입 시 방문 번호와 레시피 판본을 붙이며, 배치의 일부 웨이퍼가 앞뒤로 처리되는 경우에는 스펙에 따라 로트 또는 기판 단위의 사건을 저장한다. 예를 들어 '노광 구역 출발'과 '노광 레시피 종료', '현상 설비 도착'과 '현상 레시피 시작'은 서로 다른 사건으로 등록한다. 사용자 12단계 지도에 post-exposure bake, furnace 등의 상세 공정이 없으면 내부 하위 공정으로 정의하거나 미모델링으로 표시한다. 물리적으로 동일하다는 가정은 하지 않는다.

| 시간 사건(제안 명칭) | 의미 | Q-time에 사용하는 조건 |
|---|---|---|
| MES_TRACK_IN / OUT | MES 거래의 시각 | 승인된 스펙이 이를 시작/종료로 정의했을 때 |
| RECIPE_START / END | 실제 레시피의 실행 시작/종료 | 설비의 물리적 처리 시각이 필요한 경우 |
| SUBSTRATE_STEP_START / END | 개별 기판·모듈·레시피 단계 사건 | 순차 가공·혼합 배치 등에서 lot 수준 사건이 충분하지 않을 때 |
| CARRIER_OPEN / SEAL, STORAGE_ENTER / EXIT | 포장 개방/밀봉 및 보존 환경 전환 | 해당 재료의 승인된 노출·보존 규칙에 한정 |
| RESERVATION, DISPATCH_COMMAND | 미래 작업 계획/명령 | 실제 처리 완료 또는 시작의 대용으로 쓰지 않음 |
| HOLD_ENTER / EXIT, DISPOSITION | 품질 상태 변경·승인 | 물리적 시간 리셋은 별도 규정이 존재할 때만 |

위 표는 R이며 SEMI E157/E148, GEM300 및 제조사 보관 사양(Nexperia UM90001, https://assets.nexperia.com/documents/user-manual/UM90001.pdf)을 토대로 정한 내부 사건 명칭이다. 특정 E157 표준 이벤트 이름을 그대로 옮긴 것이 아니다.

시각의 오차도 관리한다. 서로 다른 설비의 관측 시작·종료를 각각 $A^*, E^*$, 실제 시각을 $A,E$, 최대 절대시각 오차를 $u_A,u_E$ [s]로 제한할 수 있다면 다음은 대수적 상계이다.

$$\Delta^*=E^*-A^*,\qquad |(E-A)-\Delta^*|\le u_A+u_E.$$

$$\Delta^*+u_A+u_E\le Q \Rightarrow \text{확실한 준수},\quad
\Delta^*-u_A-u_E>Q\Rightarrow\text{확실한 위반}.$$

중간이면 증거 불확실로 표기하고 품질 규정에 따라 판단한다. $Q$는 규격 시간[s]이다. 허용된 실제 시각 오차 값은 not found. 이 공식은 E148의 동기화 개념을 적용한 R이며 표준 본문의 공식이 아니다(https://store-us.semi.org/products/e14800-semi-e148-specification-for-time-synchronization-and-definition-of-the-ts-clock-object). 시뮬레이션에서는 가상 시계가 정확하더라도, 산업 trace를 수입할 때 source timestamp, ingest timestamp, synchronization status를 분리한다. 물리 사건과 데이터 수신 지연을 혼동하지 않는다.

## 2. 현장 품질 처분: 단순한 Boolean violation 이후가 본체다

### 2.1 엔지니어링 보류(품질)와 투입 보류(계획)

Oracle E-Business Suite Release 12.2의 Work in Process User's Guide, Shop Floor Control은 이동·상태·품질·자원 비용 거래, reject/repair와 scrap을 각각 관리한다. 불합격품 이동 시에도 자원비와 overhead가 부과될 수 있다. SAP Manufacturing Execution 15.5의 Routing and Child Tables는 부적합 경로, 원래 작업 또는 다른 작업으로의 복귀, 반복 제한, 재작업 시간 표시 및 hold 상태를 제공한다(https://docs.oracle.com/cd/E26401_01/doc.122/e48905/T228107T228116.htm ; https://help.sap.com/docs/SAP_MANUFACTURING_EXECUTION/e1adc70af32241619335c8768a892edb/66fa5f0e9e244efc9096ef6eb06bc0ba.html?locale=zh-CNversion%3D15.4). SAP 페이지는 검색에서 공개 문서 표를 확인했으나 본문 재개방은 빈 페이지였으며 세부 구현의 근거 등급을 낮춘다. 두 문서는 일반 제조 MES 기능 근거이며 특정 웨이퍼 공장의 Q-time 처분 SOP는 아니다.

INFICON의 Jennifer Robinson, Fab Trade-Offs: Higher Cycle Time for Higher Yield, 기술 뉴스레터/웹 아티클은 Q-time 위반 전 입구에서 기다리는 생산 손실을 계측하고, 시간 위반을 재작업 reason으로 별도 분류할 것을 제안한다. 특히 Block-Q(차단된 Q sequence 관련 대기), 설비 대기 원인 분류를 제시한다. 출처: https://www.inficon.com/en/news/fab-tradeoffs-higher-cycle-time-for-higher-yield . 이것이 현장 측면에서 기존 보고서에 추가할 핵심이다. 입구 게이트로 위반이 사라져도 설비 기아, 대기, 미충족 수요가 증가할 수 있다.

권고 상태 모델(R): 생산 상태, 시간 링크 상태, 품질 상태를 직교시키고 AMS에 각각 전달한다.

| 생산 상태 | 품질 상태 | 링크 상태 | 허용 동작 |
|---|---|---|---|
| GATE_WAIT | eligible | inactive 또는 다른 링크 active | 입구 방출 계획 재평가. 이미 active인 타 링크는 계속 계산 |
| READY / PROCESSING / TRANSPORT | eligible | active | 예약·배치·가공. 이미 확정된 규격 위반 시 다음 거래 제어 |
| WAIT / PROCESSING | quarantine_requested 또는 hold | violated 또는 다른 링크 active | 승인되지 않은 다음 정상 경로 진입 금지. 진행 중 공정은 안전한 종료/중지 절차에 따름 |
| WAIT_FOR_REVIEW | engineering_hold | violated 기록 보존 | 엔지니어의 판단, 검사, 보존 환경 이동 |
| REWORK | rework_authorized | attempt별 새 링크, 이전 위반 보존 | 승인된 복구 레시피·검사·횟수 제한; 실제 자원 할당 |
| WAIT / READY | concession_authorized | 위반 기록 보존 | 적용 범위 및 승인 근거가 있는 경우에만 정상/변경 경로로 복귀 |
| TERMINATED | scrap | 종결 사유와 이력 유지 | 물량 차감 및 비용 마감, 다시 dispatch하지 않음 |

engineering hold는 물리적 열화의 정지 버튼이 아니다. 제품별로 검증된 보존 조건 또는 재처리 후 복구를 명세할 수 있으나, 단순히 MES 상태를 hold로 바꾸었다는 이유로 시계가 멈추지 않도록 한다. hold 진입 때 active links를 일괄 삭제하는 정책은 금지한다. 근거의 실무적 방향: https://www.inficon.com/en/news/fab-tradeoffs-higher-cycle-time-for-higher-yield ; https://assets.nexperia.com/documents/user-manual/UM90001.pdf . 실제 양산에서의 시계 일시중지 조건, 엔지니어별 승인 권한, 재작업 횟수 및 성공률: not found.

### 2.2 로트/웨이퍼 처분 레코드 및 승인 책임

아래는 TAKT에 추가할 R 스키마이다. 근거: SEMI E40/E90/E94 공식 튜토리얼, E157의 레시피 사건, Oracle WIP의 거래와 비용, IEC 62264-3의 운영활동 구분. URL: https://www.semi.org/en/standards-watch-2021Dec/gem300-tutorial-overview ; https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking ; https://docs.oracle.com/cd/E26401_01/doc.122/e48905/T228107T228116.htm ; https://webstore.iec.ch/en/publication/33511 .

| 객체 | 필수 필드/권한 |
|---|---|
| QualifiedTimeLink | product, route_version, layer, recipe_version, anchor_visit/event, target_visit/event, Q_s, warning_s, environment_class, effective_from/to, disposition_policy_id, spec_owner, evidence_url, approval |
| LotExecution | lot_id, parent_lot_id, substrate_ids/quantity, carrier_id, operation_visit_id, attempt_id, process_job_id, equipment/module_id |
| Event | immutable event_id, physical_timestamp, recorded_timestamp, source, source_event_id, clock_quality, quantity, cause_code |
| Hold | lot_id, violation_ids, reason, authority, hold_started, hold_ended, review_result |
| Disposition | disposition_id, lot/substrate scope, reason, approved_by, evidence_ref, rework_route/recipe, reset_eligibility, required_inspection, final quantity |
| CostTransaction | event_id, lot/attempt, resource_id, material/energy/inspection/handling, machine_time_s, currency, cost_basis_id |
| ReleaseDecision | candidate, planned target times, active and prospective links, reservation IDs, predicted slack, risk uncertainty, rejection reason, as_of_timestamp, policy_version |

공정 엔지니어가 Q-time 규격과 가능한 재작업 경로를 승인하고, 품질 권한자는 실제 부적합 처분, 스케줄러는 허가된 선택지 안에서 방출과 우선순위를 결정하도록 책임을 설정하는 것이 본 보고서의 설계 선택이다. 무조건 사람만 승인해야 한다는 뜻은 아니며, 사전에 승인된 자동 처분 규칙은 감사 가능한 범위에서 실행할 수 있다. AMS는 Q-time 한계를 정책 최적화 중 임의로 늘리거나, 보류품을 정상으로 내보내거나, 재작업을 거치지 않고 attempt를 갱신해서는 안 된다. 특채(사용 승인)가 발생해도 최초 위반 통계는 지우지 않는다. 기판 일부만 폐기되는 경우에는 lot 전체 폐기로 집계하지 않도록 수량 보존 및 genealogy를 검증한다. 권한별 실제 산업 매트릭스: not found.

### 2.3 모의 엔진의 위반 타이머

링크 $h$의 승인 시간 $Q_h$[s], 실제 기준 사건 $A_h$[s], 대상 사건 $E_h$[s]라 두면

$$D_h=A_h+Q_h,\quad R_h(t)=D_h-t,\quad V_h=\mathbf 1(E_h>D_h).$$

동일한 방문의 시작 $S_j$, 종료 $C_j$, 실제 가공시간 $p_j$, 필수 이동시간 $d_j$에 대해

$$C_j=S_j+p_j,\quad S_{j+1}\ge C_j+d_j,\quad E_h-A_h\le Q_h.$$

마지막 식은 준수 조건이지 시뮬레이션에서 위반 자체가 불가능하다는 뜻이 아니다. 만료 시 대상 사건이 존재하지 않으면 즉시 해당 링크의 위반을 계상한다. $E_h=D_h$이면 준수하는 경계 규칙을 사용한다(프로젝트 R 기본값; 실제 규격의 엄격/포함 부등호는 필드로 둠). 대상 시각 없이 scrap된 경우에도 앞선 만료는 기록한다. 로트의 재진입·재작업 때마다 별도 방문/attempt ID를 사용하고 두 제약이 중첩되어도 독립적으로 만료시킨다. 각 링크가 시작 전이면 clock은 미발동이고, 방출 시 새 링크의 예상 시간은 예측값이다. Flexciton이 설명하는 중첩 time link의 현장 문제 및 E157의 레시피 시작/종료가 근거이다(https://flexciton.com/blog-news/flexcitons-software-trial-at-renesas-fab-tackles-one-of-the-most-complex-aspects-of-fab-scheduling ; https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking). 이 공식의 정확한 변수명과 경계처리는 R이다.

## 3. 실무의 방출 통제: safety WIP → 작업량 → 실제 용량 예약

### 3.1 TSMC 공개 특허의 실무적 저비용 기준선

Liang-Kai Huang, Span Lu, Ren-Chyi You, Kuang-Huan Hsu (2003), 미국 등록특허 US6647307B1, Method for controlling queue time constraints in a fabrication facility, 원 출원인 TSMC, 2003-11-11 공개. https://patents.google.com/patent/US6647307B1/en . 이는 저널 논문이 아니라 제조사 특허이며 등록은 실제 팹에서 성능 검증을 뜻하지 않는다.

특허 Eq. (1)은 두 설비군 $a_1,a_2$ 사이의 safety WIP를 다음처럼 정의한다.

$$SW(a_1,a_2)=\lambda(a_2)QT(a_1,a_2).$$

- $\lambda$: 하류 유효 처리율 [wafer/h] 또는 [lot/h].
- $QT$: 허용 시간 [h].
- $SW$: 해당 단위의 허용 재공량.
- $Q_i$: 구간 내부에 있는 제품 $i$의 재공량; 허용시간과 처리율이 제품에 따라 다르면 단순 개수 제한은 부정확해진다.

특허 Eq. (2), (3)은 Multiple Processing Demand Time(MPDT)을 제품별 재공량과 용량으로 합산한다.

$$MPDT(a_1,a_j)=\sum_i\frac{Q_i(a_1,a_j)}{\lambda_i(a_j)}.$$

단위는 [h]. 특허는 MPDT가 제품별 허용시간보다 작을 때 방출 후보로 보고 복수 하류 구간에도 비교를 확대한다. 가용 설비가 5대에서 4대로 감소하면 동일 속도 조건에서 해당 용량도 5×WPH에서 4×WPH로 조정하는 예를 설명한다(같은 URL, 설명 및 Tables 2–3). Table 2의 기술별 aggregate tolerance 예시 15, 17, 21과 MPDT=18에서는 앞의 두 기술은 방출하지 않는다고 설명한다. 이 숫자는 특허의 가상 기술별 계산 예이며 공정 시간의 단위를 독립 확인한 생산 spec 값은 아니다. Table 3은 WIP·용량의 추가 계산 사례다.

TAKT 구현(R)은 이 식을 **첫 번째 필터**로 쓴다. 단일 고정량 임계값 대신 후보 투입 후 용량을 평가한다. 실제 가공 중인 작업의 잔여시간, 다른 제품의 유입, 자격 제한, 셋업, 배치 최소량, 운반 시간, PM 및 수리 상태를 더하지 않으면 위반 보장이 성립하지 않는다. 특히 동일 설비군이 여러 제품에서 공유되는 경우 설비별 용량을 중복 계상하지 않는다. 특허의 평균 작업량 기준을 실측 위반 확률과 동일시하지 않는다.

### 3.2 예약은 약속이지 보증이 아니다

FabTime/INFICON, Managing Time Constraints between Process Steps in Wafer Fabs, 공급사 실무 기술 글(기존 보고서에도 인용된 자료로, 여기서는 예약과 WIP hours 해석만 추가). https://www.inficon.com/en/news/managing-time-constraints-between-process-steps-in-wafer-fabs . 이 글은 상류 공정의 착수를 하류 설비 가용성·WIP에 따라 통제하고, 하류 작업 목록에 예약 슬롯을 둘 수 있지만 실제 로트가 제때 도착한다는 보장은 아니라고 설명한다.

TAKT에서는 candidate lot이 아니라 candidate release plan(어떤 방문·설비·예상 시간·다른 lot에게 양보할 자원)을 평가한다. 현재 시점 $t$에서 알고 있는 것은 이미 발생한 anchor, 실제 잔여시간, 현재 큐/처리상태, 설비 자격, 이미 승인된 PM 및 예약이다. 미래 고장, 미래 실제 도착, 랜덤 가공시간은 알 수 없다. 따라서 예약에는 expiry와 충돌 해제 사유를 붙인다.

경량 계획 계산안(R):

$$B_m(t,d)=\int_t^d c_m(u)\,du - b_m(t,d).$$

$c_m(u)$는 시각 $u$의 가용 설비 수[대], $b_m$은 이미 진행되거나 예약된 가공/셋업에 필요한 설비시간[대·h], $B_m$은 추가 사용할 수 있는 용량[대·h], $t,d$는 [h]. 특정 작업의 $w_{im}$[대·h]를 예약할 때 $w_{im}\le B_m(t,d)$는 단순 필요조건이다. 여러 기계가 병렬 사용될 수 없는 배치, 개별 기계의 자격 및 예약의 시간 배치가 있으면 이 조건만으로 충분하지 않다. 동시에 여러 시간 링크가 걸린 후보는 각 경로와 기계 단위로 검사하고, 다른 lot의 예약이 사라지는 부작용을 비용에 반영한다. 실제 fab의 예약 계약 및 가용 용량 산출법은 제조사별로 다르며 not found. 설계 방향은 TSMC 특허와 FabTime 예약 설명을 따른다.

### 3.3 예측 위험은 실측 위반과 별개의 데이터

현재 관측 $X_t$, 방출 선택 $a$, 목표 사건까지 남은 확률 시간 $T_h$[s], 실제 잔여 $R_h(t)$에 대해

$$p_h(t,a)=P(T_h>R_h(t)\mid X_t,a).$$

아직 미발동이면 $P(E_h-A_h>Q_h\mid X_t,a)$를 예측한다. 예측분포의 $\widehat F_{h,t,a}$가 있으면 $\widehat p_h=1-\widehat F_{h,t,a}(R_h(t))$. 여러 링크는 공통 고장과 공통 자원 때문에 연관될 수 있으므로 결합 시나리오를 쓰거나 합집합 상계 $\min(1,\sum_h\widehat p_h)$를 쓴다. 확률식은 R 정의이며 현장 제조사에서 승인된 risk tolerance의 공개 수치: not found.

현장의 실제 로그로 검증하는 방법(R)은 제품/레이어/하류 설비군/부하/보류 이유별로 동일한 조건의 관측을 만들고, 위반율을 $v/n$ (관측 가능한 판정 중 위반 $v$, 총 $n$)로 보고하는 것이다. 이때 선택된 방출 lot에 대한 자료만 있으면 과거에 방출하지 않은 lot을 방출했을 때의 위험은 관측되지 않는다. 과거 로그의 낮은 위반율을 정책 변경 후 그대로 적용하지 않는다. 이 문제를 명확하게 보여 주는 제조 실무 자료는 https://www.inficon.com/en/news/fab-tradeoffs-higher-cycle-time-for-higher-yield (입구 대기가 가려지는 문제)와 산업 event log의 시간분포 모델 사례 https://doi.org/10.1007/s10845-025-02572-x 이다.

### 3.4 실제 APS가 제안하는 제약·목적함수와 TAKT의 차이

Dionysios Xenos, Ioannis Konstantelos, Ruaridh Williamson (2023), Flexciton Ltd, WIPO PCT 공개 WO2023111526A1, Optimisation-based scheduling method and system for a plurality of manufacturing machines. https://patents.google.com/patent/WO2023111526A1/en . 문서 [093]–[104]는 Q-time 위반과 위반 크기, 배치 비용, 큐시간, 납기를 여러 목표로 처리하며, 일부 위반이 불가피할 때 스케줄 목적함수에 큰 페널티를 두는 soft 제약을 설명한다. 또한 clean/furnace 배치 비용의 상대 가중치 예시와, 해 생성 2–3분 및 개선 2–3분이라는 실시예 계산 시간을 공개한다. 이는 특허에 기재된 설계 예이고 독립 런타임 벤치마크가 아니다. [097]의 납기 조건은 기준보다 늦은 lot 수를 악화시키지 않는 hard constraint이다. 현장 경제성을 표현하기 위한 상대 가중치 예로 clean 1, cheaper furnace 5, expensive furnace 10을 들지만 실제 통화 단가 또는 보편적 비용 비율은 아니다.

주의: **스케줄러의 soft 제약과 품질 시스템의 hard interlock은 모순이 아니다.** 스케줄러는 현실적으로 피할 수 없는 위반을 예측하여 가능한 최소 손실 처분을 선택할 수 있다. 하지만 실제 초과 lot이 품질 승인을 거치지 않은 채 정상 경로를 진행하도록 허용하면 안 된다. 본 보고서의 R 목적함수는 다음과 같이 나눈다.

$$J_{\rm plan}=\sum_h w_h \widehat V_h+\sum_m c_m^{batch}N_m^{batch}+c_W\sum_i\widehat W_i,\qquad \widehat N_{\rm late}\le N_{\rm late,base}+\delta_{\rm late}.$$

$w_h$는 계획상의 위반 페널티[비용 단위/건], $c_m^{batch}$[비용 단위/배치], $c_W$[비용 단위/lot·h], $\widehat W_i$[h], $N$은 건수. 모형에 이용할 실제 통화 비용은 별도 원장과 연결한다. 이 식은 특허의 목적을 단순화한 R이며 특허의 정확한 수식을 옮긴 것이 아니다. 계획 페널티는 경제 원장에서 실제 재작업·폐기 손실과 중복 부과하지 않는다.

## 4. 현장 수치: 무엇을 실제 규격으로 쓸 수 있는가

### 4.1 공개 전공정 사례와 제조사 특허의 시간 숫자

| 자료/발행 주체 | 시간 또는 조건 | 증거 분류·사용상의 제한 |
|---|---|---|
| TSMC, Huang 외 4인(총 4명), 2003, US6647307B1 | Table 2에서 제품 기술별 Q tolerance 및 누적 허용시간이 다름 | D, 기술별 방출 필터 예. 가상 기술명이며 해당 제품의 양산 레시피·시간 단위/실측 불량률 not found. https://patents.google.com/patent/US6647307B1/en |
| US20190172712A1, Cleaning method, 2019 공개 | native oxide 제거→실리콘 식각→에피 증착 관련 chamber 간 queue time 실시예 1–12 h, 예로 2–3 h 또는 8–12 h; 진공/불활성 환경 관련 설명 | D, 특허 검색 공개 설명에서 확인. 본문 재개방 실패, 독립 양산 spec으로 사용 금지. https://patents.google.com/patent/US20190172712A1/en |
| US20180269081A1, System and method for status-dependent controlling of a substrate ambient in microprocessing, 2018 공개 | SiON gate dielectric의 전기적 등가 두께 변화 설명(Fig.4)에 최소 1 h, 최대 10 h의 예가 나옴 | D, 특정 기술과 물성, 환경 제어의 실시예. 검색 공개 설명을 확인했으나 본문 재개방 실패; 일반 clean/coat 등에 적용 금지. https://patents.google.com/patent/US20180269081A1/en |
| Nexperia, UM90001 Rev.1.0, 2018-03-05, §8.2 | wafer/bare die 저장에 18–24°C, 건조 공기/질소 등 조건, RH 60% 미만에서 특정 backside 예외를 제외한 3년, FFC 제품 6개월 | P, 실제 제조사 공개 취급·보관 사양. **전공정 inter-operation Q-time이 아니라** 보관 기간. https://assets.nexperia.com/documents/user-manual/UM90001.pdf |
| PySCFabSim SMT2020 LVHM | 기존 보고서가 집계한 1–24 h | T, 공개 모델 설정. 기존 보고서 표를 재전사하지 않음. https://github.com/prosysscience/PySCFabSim-release/tree/master/datasets/SMT2020_LVHM |

표의 특허는 기술 방향과 수치의 존재를 확인하는 데만 쓴다. 실제 양산의 Clean→Coat, Coat→DUV, DUV→PEB, Develop→Etch, Etch→Metrology, Dicing→Die Attach, Die Attach→Wire Bond, Wire Bond→Mold 등의 제품·layer·레시피별 max Q-time, 경고시간, 재작업 허용횟수 및 성공률: **not found**. 공개 모델 숫자를 이 빈칸에 넣는 대신 synthetic/benchmark/provisional/qualified를 구분한다.

### 4.2 제조사가 실제로 공개한 유사 시계: 후공정 보관 및 개봉 노출

Nexperia B.V. (2018), Store and transport requirements, UM90001 Rev.1.0, §8–10, Table 2. https://assets.nexperia.com/documents/user-manual/UM90001.pdf . p.6 표를 PDF 이미지로도 대조했다. 아래는 공개 제조사 규격의 일부이며, JEDEC 표준 원문 전체를 옮긴 것이 아니다. 대상은 밀봉/개봉 후 부품 또는 중간제품의 취급이다.

| 제품 MSL | 조건 | Floor life(개봉→납땜) |
|---|---|---:|
| 3 | 30°C, RH ≤60% | 168 h |
| 4 | 같은 조건 | 72 h |
| 5 | 같은 조건 | 48 h |
| 5a | 같은 조건 | 24 h |
| 6 | 같은 조건 및 제조사 제한 | 고객 사용 전 bake 후 6 h 내 사용 |

같은 제조사 문서는 부분 로트가 사용될 때 남은 부품을 개봉 후 1시간 내 재밀봉 또는 안전 저장하도록 하고, bake-to-seal 한계를 넘기면 다시 bake하도록 명시한다. 일반 wafer/bare die는 별도로 산화 방지를 위한 dry packing 규칙이 있다. 출처: 위 UM90001, p.6. 이 숫자는 Nexperia 문서의 제품군 조건이며, 다른 제품이나 공장에 동일 적용할 근거는 아니다. 해당 문서가 참조하는 IPC/JEDEC J-STD-033C의 완전한 최신판 원문/변경사항: not found.

TAKT에 주는 교훈(R)은 한 종류의 wall-clock만 모든 재료에 강제하면 안 된다는 점이다. 보관 환경의 승인된 전환, 개방 상태의 누적 노출 및 복구 처리 등의 시간 정의가 따로 필요할 수 있다. 일반화된 모델은 조건별로 다음처럼 작성할 수 있다.

$$X(t)=\int_{A}^{t}r(z(u))\,du.$$

$z$는 환경 상태, $r$은 해당 제품의 검증된 상대 노출률[무차원], $X$는 등가 노출시간[s]. 일정 조건에서 $r=1$이면 일반 경과시계이다. 승인된 사양에 정지/감속이 명시되지 않으면 $r=0$ 등을 추정하지 않는다. 실제 제품별 $r(T,RH,\mathrm{carrier})$ 보정 곡선: not found. 해당 식은 Nexperia 규격의 수분 확산 공식이 아니라 조건부 보존 시간의 모델링 제안이다.

## 5. 벤더 성능: PoC와 실제 양산 KPI를 분리

### 5.1 Renesas diffusion area — Q-time과 배치 사이의 상충을 직접 보여 주는 사례

Flexciton/FabTime, Seamless Data Integration and Streamlined Scheduling Implementation at a Renesas Electronics Wafer Fab, 공급사 case study, Fig.3 p.4(발행일은 PDF에서 확인되지 않음). 원문: https://3890323.fs1.hubspotusercontent-na1.net/hubfs/3890323/New%20Site%20Resources/FXN_FabTime1_Case_Study.pdf . Flexciton (2025-07-07), 공급사 Software Trial 기사: https://flexciton.com/blog-news/flexcitons-software-trial-at-renesas-fab-tackles-one-of-the-most-complex-aspects-of-fab-scheduling . 2025-06-23 사례 설명 페이지: https://flexciton.com/resources/renesas-electronics-case-study .

| 측정 항목 | 기존 대비 정규화(기존=1.00) | 상대 변화 |
|---|---:|---:|
| Timelink violations | 0.71 | -29% |
| Number of batches | 0.78 | -22% |
| Queue time | 0.89 | -11% |

출처: 위 case study Fig.3, PDF 이미지 확인. 이것은 Renesas 미국 팹의 diffusion 환경을 모사하는 공급사 PoC의 기대 개선치이다. 초기 문서는 이후 live trial을 추진했다고 명시한다. 2026년 3월의 공급사 홍보 문구는 같은 성과를 deployment 예로 기술하고 batching efficiency 개선 22%라고 부르지만, 원 Fig.3의 정의는 **배치 수 22% 감소**다. 원자료를 우선하며, 배치당 평균 wafer가 22% 늘었다거나 생산 원가가 22% 줄었다고 해석하지 않는다. 2026년 글: https://flexciton.com/blog-news/solving-the-queue-timer-conundrum .

KPI 해석: 위반 수의 상대 감소 29%는 위반율 29 percentage points 감소와 다르다. 초기 절대 위반 수·위반율의 분모·통계 신뢰구간·동일 제품 믹스 조건·실제 재작업 투입량·폐기·양품 처리량·비용: not found. 이후 장기 생산 로그로 위 수치가 독립 검증되었다는 공개 자료: not found. 따라서 TAKT의 목표 개선율을 29%로 강제하지 않는다. 이것은 산업 적용 동기를 주는 V 사례이다.

### 5.2 후공정 bumping 및 운영 규모

Flexciton의 2026-03-31, Solving the Queue Timer Conundrum, 공급사 글은 이름이 공개되지 않은 advanced packaging(bumping) 시설의 경쟁 PoC에서 QTimer 위반 6% 감소, super hot lot OTD 30% 개선, 주요 고객 OTD 28% 개선을 보고한다. 같은 글은 planner의 전형적인 계획 구간 1–4주, 재계산 30분 간격 및 단일 최적화의 규모 100,000개 이상 lot, 4,000대 이상 기계, 1,000개 이상 제품을 주장한다. https://flexciton.com/blog-news/solving-the-queue-timer-conundrum .

위 숫자는 벤더 자체 설명으로 기준 OTD, relative/percentage-point 정의의 상세, 독립 검증·하드웨어·재작업 원가·공개 trace: not found. 후공정에도 QTimer를 관리하는 사례가 있다는 근거로만 사용한다. TAKT의 120초 의사결정 제한에 그대로 적용 가능한 계산 방법이라는 증거는 없다. 특히 벤더가 heuristic이 QTimer를 해결할 수 없다고 단정하는 주장은 독립 비교 없이 받아들이지 않는다. 단순한 게이트/예약도 작은 시스템에서는 유효할 수 있으므로 보류 믹스로 비교해야 한다.

### 5.3 벤더 성능 수치를 우리 실험에 맞추는 법

현장 KPI 표에서는 목표별 원자료 단위를 고정한다(R).

$$I_{\rm red}=1-\frac{N_{\rm violation,B}}{N_{\rm violation,A}},\quad
p_{\rm violation}=\frac{N_{\rm violation}}{N_{\rm adjudicated}},\quad
\Delta p=p_A-p_B.$$

$I_{\rm red}$는 기준 위반 수가 0이 아닐 때 상대 개선율, $\Delta p$는 절대 비율 변화이며 percentage points로 나타낼 때 100을 곱한다. 분모가 0이면 정의 불가로 기록. 양 정책에서 투입 코호트나 판정 건수가 달라지면 함께 표시한다.

$$\eta_m^{batch}=\frac{\sum_b q_{mb}}{\sum_b K_{mb}}$$

$q_{mb}$는 실제 배치 b의 wafer 또는 lot 수, $K_{mb}$는 해당 배치에 허용된 용량(같은 단위), 합계는 설비군 $m$의 관측 배치 전체. 단순 batch 수 감소를 $\eta$ 개선으로 바꾸지 않는다. $\eta$는 본 연구의 측정 정의이며 SEMI E79의 공식 자체가 아니다. 근거 방향: SEMI E79/E124의 생산성 및 믹스 관점, Renesas 원표의 서로 다른 세 KPI. https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity ; https://store-us.semi.org/products/e12400-semi-e124-guide-for-definition-and-calculation-of-overall-factory-efficiency-ofe-and-other-associated-factory-level-productivity-metrics ; 위 Renesas case study PDF URL.

## 6. 공개 인스턴스와 산업 trace: 서로 대체할 수 없다

사용자가 지정한 3개 자료를 확인하였다. 코드를 실행하거나 원본 Excel을 전부 재파싱한 것이 아니다.

| 자료 | 확인 내용 및 사용 목적 | 실제 양산 검증에 남는 문제 |
|---|---|---|
| Denny Kopp, Michael Hassoun, Adar Kalir, Lars Mönch (2020), IEEE Transactions on Semiconductor Manufacturing 33(4), 522–531, SMT2020 | 공개 HVLM/LVHM 및 각 engineering-lot 추가 모형. 제품 믹스·공유 설비·재진입 검증. https://cris.bgu.ac.il/en/publications/smt2020-a-semiconductor-manufacturing-testbed-3/ ; https://doi.org/10.1109/TSM.2020.3001933 | 실제 lot 이동/hold 승인 이력 및 품질 처분 데이터 아님 |
| Benjamin Kovács 등 (2022, ASMC, DOI 10.1109/ASMC54647.2022.9792520), PySCFabSim | GitHub README(master)는 SMT2020 및 FIFO/CR 재현 스크립트 제공. 개발자 문서는 재진입, batch, rework/inspection 및 dedication 지원 설명. https://github.com/prosysscience/PySCFabSim-release ; https://prosysscience.github.io/PySCFabSim-release/ ; https://doi.org/10.1109/ASMC54647.2022.9792520 | 기존 일반 보고서가 발견한 단일 CQT clock, deadline 및 disposition 콜백의 정적 결함 후보를 실행 검증해야 함. 이 편에서 재실행하지 않음. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X034/webgpt.md |
| Kwanwoo Lee, Siyong Song, Daesoon Chang, Sangchul Park, SMAT2022, README 제목 WSC 2023 | main README 직접 조회: SMT2020+AMHS, 4개 XLSX 모형, rail/bay/port/vehicle/ZCU 등 데이터. Windows PINOKIO demo 및 브라우저 viewer 명시. https://github.com/kwoo-lee/SMAT2022/blob/main/README.md | README의 8개 시트라고 하는 문장과 9개 항목 목록이 불일치하므로 importer 검증 대상. 제조사 실제 AMHS trace, 별도 동료심사 DOI not found |
| LogiFabSim 개발 저장소, 공개 README | PySCFabSim에 운반 모형을 연결하고 SMT2020과 SMAT2022를 각각 생산·물류 입력으로 사용. 혼잡에 따른 동적 transport penalty 실험 설명. https://tlscm.mw.tu-dresden.de/scm/repo/git/LogiFabSim/code/sources/da2032c9bd0289fc8b9b8c7831cb81f8096439b4/README.md/ | 새로운 보조 후보. 실제 CQT 처분/시간 정확성, 산업 trace 및 실행 재현 not found. 코드 실행 안 함 |

engineering lot은 연구/공정개발 lot 범주이고, engineering hold와 같은 상태가 아니다. SMT2020 저자 기관 공개 초록은 engineering lot을 포함한 추가 모델을 설명한다(위 SMT2020 URL). 운영자는 두 상태를 분리해서 지표로 표시하도록 한다(R).

### 6.1 산업 trace가 존재한다는 증거와 공개된 데이터의 범위

| 산업 사례(저자·연도·venue) | 공개된 데이터 내용 | 원시 자료/처분 범위 |
|---|---|---|
| Sebastian Behrendt, Thomas Altenmüller, Marvin Carl May, Andreas Kuhnle, Gisela Lanza (2025 온라인, 2026 권호), Real-to-sim: automatic simulation model generation for a digital twin in semiconductor manufacturing, Journal of Intelligent Manufacturing 37,829–848 | 실제 생산 lot 추적과 resource tracking and control(RTC)을 결합. Tables 1–2가 사건·설비 상태 예시를 제공; 운반 사건 일부 누락 및 보간 필요, 재작업 lot은 모델에서 별도 부하로 고려. https://doi.org/10.1007/s10845-025-02572-x | 데이터 공개 조항에서 기밀 때문에 상세 원시 자료 비공개라고 명시. Q-time 처분 연결 전체 trace not found |
| Patrick C. Deenen, Jeroen Middelhuis, Alp Akcay, Ivo J. B. F. Adan (2023 온라인, 2024 권호), Data-driven aggregate modeling of a semiconductor wafer fab to predict WIP levels and cycle time distributions, Flexible Services and Manufacturing Journal 36,567–596 | §4.1: MES의 8개월 자료, 약 12,000개 lot, 340개 제품 유형, lot당 평균 work area 방문 53회; §4.3에 훈련/테스트 기간 성능 차이 사례. https://link.springer.com/article/10.1007/s10696-023-09501-1 | work area 도착/출발의 집계 모델을 Q-time endpoint의 정확한 실제 처리로 대체 불가. 원시 trace 다운로드 및 초과→처분 자료 not found |
| Renesas diffusion area, Flexciton/FabTime 공급사 사례 | MES 데이터→분석 DB→최적화→운영 화면을 연결하는 구성 및 PoC 요약 결과. https://3890323.fs1.hubspotusercontent-na1.net/hubfs/3890323/New%20Site%20Resources/FXN_FabTime1_Case_Study.pdf | 기초 MES schema 상세, lot별 max queue time, 비용·재작업 trace not found |

Deenen 연구가 훈련/시험을 시간 순서로 비교한 방식은 최신 용량·제품 믹스 변화에 따라 과거의 파라미터가 맞지 않을 수 있음을 검증하는 사례이다. 단, 해당 연구는 Q-time-aware FIFO 대조 시험이 아니다. Behrendt 연구의 데이터 누락 문제는 TAKT가 산업 데이터의 transport delay를 무조건 0으로 채우면 안 된다는 직접적인 실무 근거다. 위 두 연구의 새로운 산업 자료 설명에만 범위를 제한하였다. 학술 알고리즘 비교는 기존 조사에 맡긴다.

### 6.2 실제 trace 수집 요청서(R)

실제 고객 팹 검증 시 아래 최소 데이터가 있어야 한다. 근거는 SEMI E157/E116, 산업 trace 연구 및 Oracle WIP의 비용 거래다(https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking ; https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking ; https://doi.org/10.1007/s10845-025-02572-x ; https://docs.oracle.com/cd/E26401_01/doc.122/e48905/T228107T228116.htm).

| 파일/테이블 | 데이터 |
|---|---|
| spec_versions | 익명화 제품/레이어/경로, Q-time endpoint, 환경, 허용시간, 적용 기간, 변경 승인 |
| lot_events | lot/substrate ID, 방문/attempt, 물리 및 MES 시각, 설비, 캐리어, 실제 수량 |
| resource_events | 자격·레시피, processing/standby/down/PM, blocked reason, 상태 지속시간 |
| transport_events | 실제 출발·도착, port/AMHS 요청·할당·완료, 누락 여부 |
| hold_dispositions | 위반 링크, 초과량, hold reason, 검사, 재작업/폐기/특채 승인, 복구 결과 |
| costs_and_demand | 수요/납기, 양품·폐기·재작업 양, 재료비/자원시간/가용량, 실제 원가 기준 |

특히 초과한 lot만 추출하면 위반 확률 분모를 계산하지 못하고, 정상적으로 방출되지 않은 lot을 버리면 release gate가 생산성을 희생한 사실을 놓친다. 데이터 스냅숏의 시각과 출처, 제품 믹스, spec revision을 함께 고정한다. 데이터가 없는 셀은 0이 아니라 UNKNOWN과 not found로 표시한다. 유효하지 않은 시각·중복·뒤늦게 입력된 이벤트·분할된 lot·강제 보류를 사전 검사한다.

## 7. 처리량과 비용: 현장 원장에 맞춘 판정 계약

### 7.1 위반 감소가 capacity 개선과 같은 뜻은 아니다

SEMI E35의 직접 입력값 우선 및 수율 손실 고려, Oracle WIP의 reject/rework/scrap 거래, INFICON의 입구 대기 비용 계측을 근거로 다음 R 원장을 제안한다. URL: https://store-us.semi.org/products/e03500-semi-e35-guide-to-calculate-cost-of-ownership-coo-metrics-for-semiconductor-manufacturing-equipment ; https://docs.oracle.com/cd/E26401_01/doc.122/e48905/T228107T228116.htm ; https://www.inficon.com/en/news/fab-tradeoffs-higher-cycle-time-for-higher-yield .

관측 기간 $H$[h], 수요 코호트의 투입 웨이퍼 수 $N_{\rm offered}$, 입구 보류 $N_{\rm gate}$, 미완료 재공 $N_{\rm WIP}$, 최종 양품 $N_g$, 폐기 $N_s$라 정의한다. 다른 정상 외부 반출 상태가 없는 닫힌 코호트라면

$$N_{\rm offered}=N_{\rm gate}+N_{\rm WIP}+N_g+N_s,\quad TH_g=N_g/H\quad[\mathrm{wafer/h}].$$

초기 재공은 명시적으로 포함/제외하고 분할·합병 후 개별 웨이퍼 물량으로 검산한다. 같은 웨이퍼의 재작업은 다시 offered로 계산하지 않는다. 소량 부분 폐기 또는 추가 외부 처리 상태가 있으면 보존식에 별도 항을 추가한다.

자원군 $m$의 기간 내 실제 가용 장비시간 $A_m$[machine·h], 정상 생산에 사용하는 시간 $B_m$, 추가 재작업 $R_m$, 검사/셋업 등 기타 시간 $O_m$ 및 실제 대기 $I_m$을 서로 배타적으로 분류하면

$$A_m=B_m+R_m+O_m+I_m,\quad U_m^{rw}=R_m/A_m.$$

가용시간 정의에서 이미 제외한 PM·고장을 중복 차감하지 않는다. 생산/재작업은 서로 다른 거래 유형이지만 동일 설비의 자원을 소모한다. 모든 시간의 기초 원장은 보존하고 E10/E79 대응 지표는 승인된 정의를 확보한 후 별도 생성한다. 위 식은 SEMI 표준의 OEE 공식이 아닌 R 자원 시간 보존식이다.

단일 병목군에서 정상 웨이퍼당 해당 자원의 평균 점유시간 $b$[machine·h/wafer], 투입 웨이퍼당 재작업 추가 점유 $r$[machine·h/wafer], 최종 폐기율 $s$[무차원], 시간당 가용 자원 $a$[machine·h/h]를 가정한 장기 용량 상계 예:

$$TH_g\le\frac{a(1-s)}{b+r},\qquad
L_{\rm cap}=1-\frac{b(1-s)}{b+r}.$$

$L_{\rm cap}$은 같은 가용시간에서 폐기와 재작업이 없는 이상 기준 $a/b$ 대비 해당 단순 상계의 상대 손실이다. 입력당 정상 점유시간이 폐기품을 포함해 정의되고 다른 자원·수요·셋업·배치 제약이 없다는 가정이다. 배치/다중 병목·부분 폐기·변경 믹스에서 실제 throughput의 등식으로 사용하지 않는다. R의 대수적 도출이다. 실제 팹의 $b,r,s$ 값: not found.

실험용 수치 예(임의 입력이 아닌 공식의 단위 검산을 위한 순수 합성 예): $b=1$ machine·h/wafer, $r=0.25$ machine·h/wafer, $s=0.05$라 하면 상계의 기준 대비 비율은 $0.95/1.25=0.76$. 상대 손실 24%는 다른 장비나 정책 성능을 의미하지 않는다. 위반률 0이라는 숫자로 이 손실을 숨길 수 없도록 한다.

### 7.2 직접 비용, 기회비용 및 잠재 비용을 구분

$$
J= C_{\rm normal}+C_{\rm rework}+C_{\rm inspection}
+C_{\rm scrap}+C_{\rm hold/storage}+C_{\rm delay}+C_{\rm terminal}.
$$

각 비용은 같은 통화/기준 기간. $C_{\rm rework}$에는 재작업 자원·추가 소모품·에너지·운반 등을 실제 발생 이벤트에서 기록한다. $C_{\rm scrap}$에는 손실 물량의 합의된 valuation을 사용한다. 이미 원장에 반영한 누적 재료/처리 비용을 scrap valuation에 다시 더하지 않도록 회계 관점(증분 비용 또는 완전 원가)을 사전 명시한다. 가용량 감소는 양품 throughput에서 평가하고, 별도 기회비용 $\sum_m\pi_m R_m$ ($\pi_m$[통화/machine·h])을 경제성에 더한다면 이미 손실 매출/양품 이익 감소로 반영된 비용과 중복하지 않는다. $C_{\rm terminal}$은 고정 지평에서 끝나지 않은 hold/rework/미방출과 실제 수요 충족 의무의 잔존 부담으로 정의한다.

비용 원장에 위반 1건당 계획 penalty를 추가하더라도 이를 실제 폐기 비용의 대용 또는 중복 비용으로 만들지 않는다. SEMI E35는 전체 COO에 기밀 데이터 및 yield loss가 관계한다고 설명한다(https://store-us.semi.org/products/e03500-semi-e35-guide-to-calculate-cost-of-ownership-coo-metrics-for-semiconductor-manufacturing-equipment). 실제 공장 원가계수, 시간당 병목 기회비용 및 재작업 후 수율: not found. 비용을 임의 추정하지 않으며, 연구용 민감도는 단위가 명확한 합성 입력으로 표시한다.

## 8. 검증: 제품 믹스를 보류하고, 비용을 켰을 때 개선이 사라지면 채택하지 않는다

기존 X034의 A/B/C/D 구조를 재사용하되 이 편에서는 현장 배포의 순서와 증거 승인에 집중한다. 해당 기존 연구: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X034/webgpt.md . 새로운 실무 근거는 TSMC 작업량 필터, INFICON의 Block-Q 및 Renesas PoC, 실제 산업 trace의 누락·시간 변화이다(https://patents.google.com/patent/US6647307B1/en ; https://www.inficon.com/en/news/fab-tradeoffs-higher-cycle-time-for-higher-yield ; https://flexciton.com/blog-news/flexcitons-software-trial-at-renesas-fab-tackles-one-of-the-most-complex-aspects-of-fab-scheduling ; https://doi.org/10.1007/s10845-025-02572-x ; https://link.springer.com/article/10.1007/s10696-023-09501-1).

### 8.1 시험 단계와 제어 변수

| 단계(R) | 실행 및 판정 |
|---|---|
| FAT (factory acceptance test에 해당하는 모의 기능 검증) | start/end, 복수 제약, 정확한 만료, 레시피 버전, 동시 사건, 시각 오차, split/merge, hold·rework·scrap, 복원 후 이력, 비용·수량 보존 단위 시험 |
| 데이터 수입 검사 | SMT2020과 PySCFabSim의 제약 데이터 수·단위·endpoint 확인. SMAT2022의 이동 및 혼잡 부하 포함 여부 확인. 파일·코드 SHA 동결 |
| Shadow run | 기존 FIFO를 바꾸지 않고 gate 제안·예상 대기·실제 결과만 계측; 사건 당시 볼 수 있었던 정보로만 예측. 이 단계의 결과는 인과적 비용절감이 아님 |
| Paired simulation | 같은 외부 수요·초기 WIP·고장·PM 및 공통 품질 규칙으로 아래 A/B/C/D 비교. 정책에 따라 실제 발생한 재작업은 달라지게 둠 |
| Holdout | 개발 믹스와 별도로 통째로 제외한 LVHM/HVLM/engineering-lot 및 변경 수요 믹스, 배치 적합성·설비 자격 변화. 고정 설정을 재조정하지 않고 평가 |
| 경제 검증 | 위반 표시만 켠 진단 모형과 실제 처분/용량/원가를 켠 최종 모형 모두 실행. 양품·WIP·제조원가 및 위반 개선을 함께 평가 |
| 현장 승인 | 실제 MES/품질 자료를 얻어 검증할 때에만 해당 제품의 qualified spec을 승인하고 원장·권한 인터페이스를 검수. 이번 조사에서는 실행/승인하지 않음 |

A: ordinary FIFO — 공통 자격·품질·배치 규칙 아래 대기열 진입 순서. 신규 release gate 없음.
B: queue-time-aware release + 같은 FIFO dispatch — safety WIP/MPDT 및 하류 예약 기반 방출.
C: A와 동일 방출 + queue-time-aware dispatch — 활성 링크의 잔여 slack을 반영.
D: B와 C를 결합.

비교군 A도 초과 후 품질 처분은 동일하다. B의 방출 후보가 미래 실제 고장 정보를 알면 안 된다. 품질 사양과 처분 규칙은 모든 arm에서 동결한다. 실제 사양을 변경하여 위반을 줄인 것은 방출 제어 효과가 아니다. 외생 난수는 자원·사건 키 기반으로 일치시키고, 분기로 추가되는 재작업은 해당 정책의 결과로 남긴다. 이 세부 사항은 R 판정 설계이다.

### 8.2 고정 분모·현장 운영비를 함께 보는 표

| 지표 | 분모/단위 및 필요한 이유 |
|---|---|
| 위반률 | 위반된 link attempt / 판정 가능한 link attempt. 만료된 미완료 포함, 미발동과 censored 별도 |
| 고정 수요 기준 최초 위반 | 한 번 이상 최초시도 위반한 lot / 전체 제약 대상 offered lot; 미방출·미판정 수도 반드시 같이 |
| Gate 차단 | gate에서 대기한 lot·h, 미방출 웨이퍼, downstream starvation machine·h; 위반 감소가 입구 병목 이전인지 확인 |
| 재작업 | 고유 lot, 추가 attempt, wafer, machine·h, 추가 소모품 및 검사 비용 |
| 폐기 | 폐기 웨이퍼 / offered wafer, 폐기 단계별 valuation |
| Good throughput | 최종 양품 인도 wafer/H [wafer/h]; 단순 가공 완료와 구별 |
| 전체 CT·납기 | 외부 수요 도착→양품 인도까지 시간, gate 포함; due cohort on-time 및 기한 경과 backlog |
| 배치·가용량 | 정상·재작업·셋업·검사·대기 시간, 배치 capacity utilization 및 tool group별 가용시간 |
| 경제성 | 전체 증분 비용, 양품당 비용(양품 0이면 정의 불가), terminal 부담 |

특히 INFICON의 Block-Q를 lot 차단 시간 코드로, E116의 blocked reason 취지를 설비 기아/차단 원인 코드로 연결한다. 계획중인 도착을 실제 도착으로, 예약을 실제 처리시간으로 세지 않는다. 출처: https://www.inficon.com/en/news/fab-tradeoffs-higher-cycle-time-for-higher-yield ; https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking . 이 표의 수식과 분모는 R 정의이며 ISO 22400의 정확한 원문 KPI를 인용한 것은 아니다.

### 8.3 최종 기각 조건

동일 제품 믹스와 seed pair $s$에 대해 $d_V=V_A-V_B$, $d_G=TH_{g,B}-TH_{g,A}$, $d_J=J_B-J_A$, $d_T=CT_B-CT_A$로 둔다. $V$는 사전등록한 위반율, $TH_g$는 양품 처리율, $J$는 경제 장부, $CT$는 gate를 포함한 전체 시간. paired mean과 표준오차는 $\bar d=n^{-1}\sum_s d_s$, $SE=s_d/\sqrt n$. 독립 짝과 적절한 근사 가정에서 CI는 $\bar d\pm t_{1-\alpha/2,n-1}SE$. 비율 자료 및 희귀사건은 짝 단위 재표본화 등 사전등록한 추론법을 쓴다. 단순히 각 lot을 독립 반복으로 세지 않는다. 이는 R 통계 계약으로서 실제 TAKT 실행 결과가 아니다.

채택 조건은 사용자 요구에 맞추어 다음처럼 설정한다. $\epsilon_V$는 최소 의미 있는 위반율 개선, $\delta_G,\delta_J,\delta_T$는 양품 처리량/비용/시간의 비열등 한계이며 실제 한계 값은 사용자 승인 전 not found.

- 최소 위반 개선: $LCB(d_V)>\epsilon_V$.
- 양품 비열등: $LCB(d_G)\ge-\delta_G$.
- 비용 비열등: $UCB(d_J)\le\delta_J$ (목표가 순비용 절감이면 $UCB(d_J)<0$).
- CT/납기 비열등: $UCB(d_T)\le\delta_T$, 미방출/미완료/정시 충족도 추가 판정.
- 모든 필수 holdout 믹스에서 품질/경제/용량 계약을 만족하며 spec·처분 권한·시계·물량 불변성을 통과할 것.

위반 표지만 계산한 모드에서 좋아졌더라도, 재작업·폐기·검사·공유 자원·입구 기아·종료 잔량을 실제로 계산했을 때 위반 개선이 사라지거나 경제성·양품 계약이 실패하면 **기각 또는 채택 보류**한다. 신뢰구간이 너무 넓으면 개선 입증 실패로 보류하고 추가 실험과 명확히 구별한다. NEVER_RELEASE를 음성 대조군으로 사용하면 미방출을 누락한 지표를 탐지할 수 있다. 실제 paired holdout 실험, 표본 수 산정용 pilot 분산 및 원가 민감도 결과: not found.

## 9. AMS와 TAKT의 연결: 예측할 필요 없는 것은 직접 계측한다

기존 AMS는 sensor PCA 및 계층적 원인 순위를 사용하지만, Q-time 위반은 명확한 시간 사건으로 계산할 수 있다. 이 모듈을 sensor anomaly 점수의 역추정에 의존시키지 않는다. R 제안의 산업 근거는 E157/E116 계측과 TSMC의 저비용 방출 제어다. https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking ; https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking ; https://patents.google.com/patent/US6647307B1/en .

| AMS 단계 | 현장에 맞춘 변경(R) |
|---|---|
| 운영상태·정보간격 | 활성 링크, 가장 가까운 deadline, 예약 만료, 설비 상태변경을 사건 기반으로 감시; PCA 주기에만 의존하지 않음 |
| 패턴·대표센서 | Q-time 위반과 물리 센서 이상을 각각 측정. Q-time 자체는 계측값으로 유지 |
| 순위·fishbone | 링크의 방문·경쟁 자원, PM/고장, AMHS 지연, batch incompatibility, quality hold, 승인되지 않은 작업 등의 사건과 연결 |
| 확률 나무 | 미래 위반확률, 실제 초과 발생, 조건부 재작업 가능성 및 성공률을 다른 값으로 저장 |
| 최적 관리 경로 | 품질 승인 여부와 가용 자원에 따라 가능한 release/예약/자격 대체/배치 크기/이동 우선순위/유지보수만 후보로 |
| 레버·실행 | 엔지니어의 시간 사양 자체나 허가되지 않은 품질 특채는 레버 아님. 이미 승인된 maintenance 중복 금지 |
| 최종 해결 | 위반 예방 및 경제적 손실 방지 여부를 별도 채점. 사건이 스스로 끝난 경우는 action/hold 짝으로 효과 검증 |

사용자가 제공한 79초 평가 및 120초 제한을 고려하여, 각 후보의 전 팹 재실행을 기본 규칙으로 선택하지 않았다. (1) 현재 사건·deadline으로 규칙 검사, (2) MPDT/예약/가용량 모델로 안전하지 않은 후보 제거, (3) 남은 후보를 제한된 계산예산 안에서 평가, (4) 최종 판단은 실제 가능 자원과 비용 포함의 순서로 한다. 후보 수를 임의의 상수로 정하지 않고 계측된 실행시간과 리스크에 따라 정한다. 이 접근으로 기존 AMS 0/81 해결률을 어느 정도 높일 수 있는지는 not found; 기존 문제와 분리해 시험할 것.

## 10. 증거의 빈칸과 구현 우선순위

이번 작업의 한계: 기존 보고서와 세 종자 링크를 읽고, 표준 공식 카탈로그, 제조사 특허, 제조사 보관 규격, MES 문서, 공급사 현장 사례 및 산업 trace 기반 논문을 추가 검토했다. Renesas PoC 도표 및 Nexperia p.6을 PDF 스크린샷으로 직접 확인했다. E148/E157 등 표준은 공개 목적·범위와 판본까지 검토했고 유료 전문은 접근하지 않았다. ISO 9001은 공식 최신 발행 상태만 확인했다. 일부 공정 특허 및 SAP 문서는 검색 본문 발췌를 확인했으나 재개방 실패 또는 빈 페이지였으므로 그 제한을 각 항목에 표시했다. SMT2020/PySCFabSim/SMAT2022 실제 재실행과 TAKT의 성능 실험은 하지 않았다. 위 숫자와 표는 공개 원문 또는 표시된 R 정의이지 새로운 실측 결과가 아니다.

중요하게 남은 not found:
- TAKT 대상 12단계의 실제 양산 제품·레이어별 시간 한계 및 경고값, clock 일시중지/재시작 승인 조건.
- 엔지니어링 보류의 실제 권한 규정, 재작업 경로와 횟수 상한, 복구 성공률, 폐기 valuation, 시간당 병목 손실.
- 공개 trace에서 lot별 Q-time 규격·실제 만료·hold·재작업·scrap·양품 및 원가를 연결한 완전한 파일.
- Renesas와 익명 bumping 시설의 독립적인 장기 배포 후 비교 원시 자료 및 비용/수율 효과.
- TAKT 보류 믹스의 실제 FIFO 대비 위반률·양품량·재작업 비용·CI, 실제 운영에서의 위험 허용치.

구현 순서(R)는 ① 사건·규격 버전·품질 처분 원장 → ② 설비·기판 추적 및 시간 보존 테스트 → ③ safety WIP/MPDT 기반 방출과 Block-Q 계측 → ④ 예약·위험 예측 및 재작업 용량 장부 → ⑤ 공개 팹 데이터와 미사용 제품 믹스의 paired 실험 → ⑥ 현장 실제 규격·처분·원가 데이터로 승인이다. 먼저 최적화가 아닌 **계측과 처분의 정확성**을 입증하는 이유는 위반이 줄었더라도 생산을 멈추거나 재작업을 공짜로 처리하면 게임 점수만 개선되기 때문이다. 근거: https://www.inficon.com/en/news/fab-tradeoffs-higher-cycle-time-for-higher-yield ; https://docs.oracle.com/cd/E26401_01/doc.122/e48905/T228107T228116.htm ; https://store-us.semi.org/products/e03500-semi-e35-guide-to-calculate-cost-of-ownership-coo-metrics-for-semiconductor-manufacturing-equipment .

## 11. 최종 표 — 이 시각이 우리 경우에 바꾸는 것 → 지원 근거

| 우리 경우의 권고 | 지원 원문 URL |
|---|---|
| 로트·기판·방문·레시피 버전별 실제 공정 사건에서 Q-time을 시작/종료하고 시각 동기화 품질 저장 | https://www.semi.org/en/standards-watch-2021Dec/gem300-tutorial-overview ; https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking ; https://store-us.semi.org/products/e14800-semi-e148-specification-for-time-synchronization-and-definition-of-the-ts-clock-object |
| MES 품질 hold·승인·재작업/폐기와 APS release gate를 분리; 위반 이력 불변 | https://webstore.iec.ch/en/publication/33511 ; https://docs.oracle.com/cd/E26401_01/doc.122/e48905/T228107T228116.htm |
| 79초 전체 재실행에 앞서 제품별 MPDT·하류 용량·예약으로 방출 후보 걸러내기 | https://patents.google.com/patent/US6647307B1/en ; https://www.inficon.com/en/news/managing-time-constraints-between-process-steps-in-wafer-fabs |
| 입구 차단과 downstream 기아를 명시 계측; 재작업 capacity 및 실제 원가 부과 | https://www.inficon.com/en/news/fab-tradeoffs-higher-cycle-time-for-higher-yield ; https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking ; https://store-us.semi.org/products/e03500-semi-e35-guide-to-calculate-cost-of-ownership-coo-metrics-for-semiconductor-manufacturing-equipment |
| 실제 제품 보존 조건을 별도 시계로 표현하고 공개 특허·벤치마크 숫자를 양산 승인 시간으로 전용하지 않음 | https://assets.nexperia.com/documents/user-manual/UM90001.pdf ; https://patents.google.com/patent/US20190172712A1/en ; https://github.com/prosysscience/PySCFabSim-release |
| Renesas PoC 29% 위반 감소 등을 기대값으로만 참고; 배치·큐시간·양품 및 비용 별도 | https://3890323.fs1.hubspotusercontent-na1.net/hubfs/3890323/New%20Site%20Resources/FXN_FabTime1_Case_Study.pdf ; https://flexciton.com/blog-news/flexcitons-software-trial-at-renesas-fab-tackles-one-of-the-most-complex-aspects-of-fab-scheduling |
| SMT2020/PySCFabSim/SMAT2022를 제품 믹스와 AMHS 시험에 활용하고, 실제 MES와 RTC trace를 별도 검증 | https://cris.bgu.ac.il/en/publications/smt2020-a-semiconductor-manufacturing-testbed-3/ ; https://github.com/prosysscience/PySCFabSim-release ; https://github.com/kwoo-lee/SMAT2022/blob/main/README.md ; https://doi.org/10.1007/s10845-025-02572-x |
| holdout 믹스에서 FIFO/게이트 비교, 품질·양품·원가·미방출의 공동 판정; 실제 처분 켜면 효과 소멸 시 기각 | https://link.springer.com/article/10.1007/s10696-023-09501-1 ; https://patents.google.com/patent/WO2023111526A1/en ; https://www.iso.org/standard/54497.html ; https://store-us.semi.org/products/e12400-semi-e124-guide-for-definition-and-calculation-of-overall-factory-efficiency-ofe-and-other-associated-factory-level-productivity-metrics |
