---
id: X003-webgpt
question_id: X003
domain: dispatch-loading
source: webgpt
title: 예약 보장형 백필 배차
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #3 — 상류 보충을 무조건 먼저 보내지 않고도 이미 약속한 운송 기회를 보존할 수 있는지 검증해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X003 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X003 연구보고서 — 예약 보장형 백필 배차: EASY·보수적 예약의 물류판 적용

- 조사 기준일: 2026-11-28 (KST)
- 대상: TAKT 지역 제조 네트워크, EU-LEIPZIG 우선, 29대 고정.
- 연구 질문: 상류 보충 투어를 항상 우선 배차하지 않아도, 이미 약속한 출발 기회를 지키면서 다른 트럭을 생산적으로 사용할 수 있는가?
- 결론 상태: **조건부 타당 / 알고리즘 원리와 축소 반례 검증 / 실제 판 채택 미판정.**
- 방법: 일반 채팅에서 웹 검색, 원논문·저자 공개본·공식 구현 문서·공개 자료 아카이브 대조, 연결 GitHub의 내부 연구 맥락 읽기 및 독립적인 작은 틱 모형 실행. Deep Research 미사용. 실제 게임 엔진 실행·29대 기준판 전체 비용 재계측은 수행하지 못했다.
- 표기: [확립]은 수학적 조건 아래의 성질 또는 원문에 명시된 사실, [관행]은 공식 운영 문서/기존 구현, [실증]은 특정 논문의 표·실험(외삽 금지), [쟁점]은 조건 의존·상충 증거, [제안/가정]은 이 연구에서 도출한 물류판 설계. not found는 이번 조사에서 확인하지 못한 자료/수치이다. 내부 보고서는 잠정 측정이며 논문 증거가 아니다.

## 0. 요약 및 채택 판단

1. EASY(aggressive backfilling)는 대기열 선두 한 작업의 예약 시작만 보호한다. Conservative backfilling은 각 대기 작업에 대해 이미 확보한 시작 시각을 넘기지 않는 경우에만 순서를 앞당긴다. 전자는 다른 대기 작업을 밀어낼 수 있다. [확립: Lifka 1995; Feitelson & Mu'alem Weil 1998; Mu'alem & Feitelson 2001] https://doi.org/10.1007/3-540-60153-8_35 ; https://www.cs.umd.edu/~hollings/cs818z/s99/papers/feitelson.pdf ; https://doi.org/10.1109/71.932708
2. 물류에서 필요한 것은 트럭 대수의 고정 비율을 떼어놓는 것이 아니라, **특정 상류 투어의 최신 허용 출발 틱과 그것을 실행할 수 있는 트랙터·트레일러·운전자·적재/화물·정차 경로의 시간표**를 보호하는 것이다. 다른 후보는 그 시간표를 훼손하지 않을 때 현재 배차 점수 순으로 실행한다. [제안: HPC 예약 원리 + 차량경로·운전자 일정 통합의 응용] https://slurm.schedmd.com/sched_config.html ; https://doi.org/10.1287/trsc.2016.0678
3. HPC의 전통적 보장은 walltime 상한을 실제로 적용하는 조건에 의존한다. 트럭은 예상 시간을 초과했다고 중간에 강제 종료할 수 없으므로, 확정적 상한 안에서의 불변식과 확률적 보장, 실제 약속 위반을 별도로 측정해야 한다. [확립/제안] Tsafrir, Etsion & Feitelson (2007), https://dants.github.io/papers/Pred07TPDS.pdf
4. 비용/정시율 이득은 자동으로 따라오지 않는다. 예약을 늘리면 불필요한 유휴, 일반 주문 대기, 독점 가능한 트레일러·도크의 잠김이 생길 수 있다. 29대 모형 예제에서는 한 건 보호가 다른 상류 약속을 지키지 못하고, 전체 보호도 큰 시간 초과에 실패했다(§7). 실제 판 비용과 OTIF 개선 수치는 not found.
5. 권고: 기존 배차 로직 앞에 예약 검사기를 둔 계측 전용 단계 → 한 건 보호(EASY) → 모든 *이미 약속한 상류 투어* 보호(선택적 conservative) 순으로 비교한다. 세 팔 모두 동일한 외생 수요, 기준 코드·장부·법적 제한·물리 모델·시드·판정 계약을 유지한다. 어느 팔도 아직 배포/채택하지 않는다.

## 1. 프로젝트 경계와 질문의 의미

### 1.1 내부 사실과 외부 문헌 분리

| 항목 | 프로젝트에서 주어진 내용 | 적용상 주의 / 출처 |
|---|---|---|
| 판 | 공급처·상류 부품공장·조립공장·허브, 투어 묶음과 보충 순위 | 내부 요약 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| 시간 | 1틱 30초, Leipzig 24,780틱 ≈ 8.60일 | 위 내부 요약. 예약은 정수 틱, 종료 시각 미포함 구간으로 통일한다. |
| 대수 | 실험 팔 모두 29대 | X003 요청 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/X003-scout-dispatch-threads-03.md |
| 운전자 | 기존 EU 운전·휴식 제한을 구현(연속 운전 540틱, 일 운전 1,080틱, 휴식 90틱, 일 휴식 1,320틱) | 내부 요약 URL 위와 동일. 완전한 실제 법령 준수 여부는 별도 검증. |
| 장부 | 정지 비용, 닫힌 작지 지각 비용, 차량 임금/연료/감가/마모/자본, 보관비 등 기존 항 | 내부 요약 URL 위와 동일. 항목·계수·시점 변경 금지. |
| 이미 관찰된 문제 | 29대 빈 복귀 제거 시 OTIF +3.06%p [2.07,4.11], 비용 +3.27% [-2.31,8.82], 판정 계약 v2 미충족(새 막힘 시드 9263·9270 포함); 가용 0대 틱 비율 90.35% → 90.16%; 도크 대기 증가 | 내부 15짝 잠정 결과, 백필링의 효과가 아님. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md |
| 기존 기본값 | 빈 복귀 유지 및 판정 보류; 우선 계측 | 내부 결정 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md |

상류 투어는 조립에 필요한 부품·원재료를 상류 생산 공정에 공급하거나 상류 산출물을 다음 생산 노드로 운송하는 계획으로 정의한다. 실제 판의 상류 여부는 생산 BOM·운송 간선·공장 역할을 사용해 판정하며, 행선지 이름을 하드코딩하지 않는다. [제안] 상류 투어가 다수 존재해도 각 투어를 보호해야 할지는 별도 서비스 약속 또는 이미 발행된 운송 요청에 의해 결정된다. 재고 부족량을 높게 가중하는 것은 예약이 아니다.

**중요한 범위 제한:** 접근한 master의 연구 문서에는 비교 전후 원시 판 이벤트 및 이 기능의 29대 실행 결과가 포함되지 않았다. 내부 체크리스트는 원시 자료 일부가 로컬 SSD에 있음을 명시한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md . 실제 후보 생성기/제약 검사기/장부를 실행 가능한 형태로 가져오지 못했으므로 §7은 명시적 가상의 29대 시험, §8은 실제 판 사전등록 프로토콜이다.

### 1.2 용어 대응표

| HPC 개념 | 물류 대응 | 유추의 한계 |
|---|---|---|
| Job | 수송 투어, 남은 정차 목록까지 포함 | 한 투어의 화물·운전자·트레일러 상태가 변함 |
| Processor/node | 트랙터, 트레일러, 운전자 각각 | 동질 노드로 환원 불가; 위치, 궁합, 잔여 운전시간 고려 |
| Resource requirement | 자원 집합 및 사용 구간 | 도크와 화물도 시점별 공동 제약 |
| Queue head | 현재 우선순위상 첫 보호 대상 상류 투어 | 단일 FIFO 대신 기존 점수·확정 요청 순서를 명시 |
| Walltime | 이동·대기·상하차·연결·휴식·다음 투어 준비시간 | 예측과 법적 상한은 다른 개념; 초과 시 강제 중단 금지 |
| Backfill window | 예약 이전 빈 시간 또는 예약과 자원 집합이 겹치지 않는 실행 기회 | 종료 위치/적재/운전시간이 미래 예약에 적합해야 함 |
| Reservation | 시작 마감과 실행 가능한 자원/상태 시간표 | 단순 도크 예약·재고 안전선과 다름 |
| Expected start | 계획상 가능한 시작 | 보장된 시작과 다른 필드, 새 추정치로 원약속 덮어쓰기 금지 |

외부 근거: Lifka (1995), JSSPP, LNCS 949, pp.295–303, https://doi.org/10.1007/3-540-60153-8_35 ; Feitelson & Mu'alem Weil (1998), IPPS/SPDP proceedings, https://www.cs.umd.edu/~hollings/cs818z/s99/papers/feitelson.pdf ; SchedMD 공식 https://slurm.schedmd.com/sched_config.html ; Goel & Irnich (2017 권호, 2016 온라인), Transportation Science 51(2), 737–754, https://doi.org/10.1287/trsc.2016.0678 . 표의 물류 대응은 본 연구 제안이다.

### 1.3 재고 보호·도크 약속·투어 약속의 차이

- 최소재고 가드: 예측 재고 I_{p,m}(u)가 기준 S_{p,m} 미만인 때 경보/우선순위를 올린다. I 단위는 개·kg 등 해당 품목 단위. 특정 차량의 미래 사용 가능 여부를 보장하지 않는다. 예를 들어 재고가 많아도 이미 14:00에 예약한 상류 투어는 지켜야 할 수 있고, 재고가 적어도 호환 가능한 차량이 없으면 허위 예약이다.
- 도크 예약: 공장 p의 하역 자원 d를 [a,b) 동안 확보한다. 트랙터나 운전자가 도크에 도달할 수 있다는 보장은 아니다. 반대로 투어 예약만 있고 도크 용량이 부족하면 실제 출발이나 도착·서비스가 어긋날 수 있다.
- 보호 시작 약속: 특정 투어 j에 대해 공표한 최신 시작 P_j까지 실제로 실행을 시작할 수 있는 차량/운전자/트레일러/화물 경로의 공동 실현가능성을 유지한다. 선택적인 도크 예약과 결합한다.
- 기존 안전재고 가드는 그대로 둘 수 있다. 예약이 이를 대체하지 않는다. 재고·도크·차량의 서로 다른 원인 코드를 남긴다.

[제안] 위 개념의 외부 유사 근거는 시간 창·차량 경로(Solomon, 1987, Operations Research 35(2), 254–265, https://doi.org/10.1287/opre.35.2.254 )와 HPC 자원 시간 예약(SchedMD, https://slurm.schedmd.com/reservations.html )이다. 자동차 상류 투어에 대한 EASY 직접 현장 실험 또는 표준 시작 약속 정의: not found.

## 2. 상태·약속·예약 달력의 데이터 정의

[제안] 시간 t는 현재 정수 틱, Δ=30초. H=24,780틱. 모든 구간은 [a,b)로 정의하여 b에 자원을 재사용할 수 있도록 한다. 동일 틱 내 완료·자원 해제·법적 휴식 종료 → 새로 도래한 약속/요청 → 보호 투어 실행 → 나머지 후보 배차 순서로 고정한다. 기존 엔진 동작이 다르면 순서 변경 실험을 별도 팔로 분리한다.

| 자료형 | 최소 필드 및 단위 |
|---|---|
| Tractor | tractorId, 현재 위치/노선 및 진행률, 연결 trailerId, 가용시각, 정비/고장 상태, 견인/중량 적합성 |
| Trailer | trailerId, 위치, 연결 여부, 형식·용량(m³, kg, 팔레트), 공차·축 제한·적재 순서, 적재 화물 식별자 |
| Driver | driverId, 위치, 차량 배정, 연속/일/주/2주 운전 틱(해당 판에서 모델링된 범위), 마지막 휴식 완료, 다음 휴식 제한, 남은 합법 근무 |
| Freight | shipmentId, 품목·수량/중량/체적, 출발지/행선지, release tick, pickup/delivery 선행관계, 소유/예약 수량, 상태 |
| Stop | stopId, 시설, pickup/delivery, 시간창 [e,l], 서비스 예측, 도크 요구, 선행 조건, 적재변화 |
| Tour | tourId, 원 주문/운송 요청 ID, ordered stop list, 기존 점수, earliest release r_j, 실제 시작 S_j, 계획 시작, 보호 마감 P_j, 종료 상태 예측/실측 |
| Promise | promiseId, tourId, issue tick, originalP, currentP(새 버전), 허용자원, 준비/실행/복구 구간, 시간예측 모델 버전, risk budget, status, reason |
| Calendar | resourceId, resourceType, begin/end tick, owner, claimType(running/protected/tentative), stateBefore/stateAfter, version |
| Event | 시드, tick, 후보/결정 ID, 인과적 관측값, old/new calendar, 수락/거절 이유, 예상/실제 시작·종료, 법적/물리 검사 결과 |

상태가 공유되는 경우 같은 DB/시뮬레이션 스냅샷 버전에서 원자적으로 갱신한다. 현 트럭 한 대가 하나의 결합체로만 모델링되어 있다면 현재 엔진의 복합 truck ID를 그대로 사용하되, 독립 트레일러·운전자에 대한 추가 효과를 이미 검증했다고 주장하지 않는다.

### 2.1 약속과 일정의 차이

- r_j: 투어 j의 실행이 외부 수요/화물 준비 때문에 처음 허용되는 시각(틱).
- P_j^0: 약속 최초 발행 시에 동결한 최신 시작 허용 틱. 재계산 후의 P_j^v는 버전별 기록.
- S_j: 실제 첫 출발(현재 엔진이 정의한 첫 운행 시작)의 이벤트 틱. 빈 트랙터 재배치 시작을 임의로 S_j로 세지 않는다. 차량 준비 시작과 첫 픽업 도착 및 첫 서비스 시작을 별도 저장한다.
- D_j: 실제 비선점 투어가 점유하는 틱, 필요한 준비/후속 복구는 별도 포함.
- X_j(t): 사용 가능한 자원 조합 및 종결 상태. 보호에 필요한 이동·대기·서비스·휴식이 빠지지 않는다.

약속은 (1) 고객/생산 요구로 이미 확정된 최신 출발 시각 또는 (2) 현재 관측으로 최초 실현가능 시작을 계산하여 발행한 일정 약속으로 구분한다. 외부 고정 마감이 실현 불가능하면 INFEASIBLE_AT_ISSUE로 기록하고, 뒤로 늦춘 새 약속으로 기존 실패를 숨기지 않는다. 일정 약속은 조기 실행 가능 시 당길 수 있지만 기존 P_j^0는 불변 감사 필드이다. 실제 준비가 안 되어도 원약속 도래 실패는 원인별로 남긴다.

[관행] Slurm의 자동 backfill expected start와 관리자 advance reservation은 서로 다른 기능이다. 전자는 대기 작업의 실행 예상 시간/자원을 계산하며, 후자는 정해진 시간 구간에 지정 사용자/계정 등만 특정 자원을 쓰도록 설정한다. https://slurm.schedmd.com/sched_config.html ; https://slurm.schedmd.com/reservations.html . 물류판은 이 구분을 모방하되, 외부로 공표한 P^0를 자동 예상 start와 혼동하지 않는다.

## 3. 정차별 실현가능성 검사

### 3.1 시간·화물 상태 전이

경로의 정차를 k=1,...,K_j라 하고, 정차 k-1 종료 B_{k-1}, 구간 운행 τ_k, 도크/시간창 대기 w_k, 처리 h_k, 법정 휴식 또는 필요한 기타 중간 시간 b_k를 틱 단위로 둔다. 최초 B_0=s는 준비가 완료되어 실제 투어 출발 가능한 시각이다. 휴식이 운행 전/중/후 어디에 위치하는지는 운전자 상태기계에서 결정한다. 도크가 확정된 경우의 예시 재귀:

$$ A_k=B_{k-1}+\tau_k+b_k,\qquad
L_k=\max(A_k,e_k,dockReady_k),\quad
w_k=L_k-A_k,\qquad B_k=L_k+h_k.$$

시간창이 서비스 시작 기준이면 L_k≤l_k, 완료 기준이면 B_k≤l_k. 각 정차에서 화물 픽업·하차가 선행 관계 및 현 재고/권리에 맞아야 한다. 전·후 적재 수량 벡터 q:

$$q_{k,m}^{+}=q_{k,m}^{-}+p_{k,m}-d_{k,m},\qquad q_{k,m}^{+}\ge 0.$$

p,d는 해당 정차 픽업·배송 수량(품목 m 단위); 후속 주행 구간에서 질량 M_k=Σ_m m_m q_{k,m} [kg], 체적 V_k=Σ_m v_m q_{k,m} [m³] 및 공간 배치, 위험물 궁합, 하차 접근성, 트랙터·트레일러 조합, 개별 축 하중을 검사한다. 부피 합은 필요조건일 뿐 충분조건이 아니므로 기존 적재 배치 검사기를 호출한다.

정차에서 일부를 내린 후 하중분포가 달라질 수 있음을 시험하기 위해, 단순 정적 2지점 지지 모델을 독립 작은 시험으로 둔다. 지지점 간 거리 L [m], 각 화물 질량 m_i [kg], 위치 x_i [m], 중력가속도 g [m/s²], 트레일러 자체 질량/중심도 포함하면:

$$R_B={g\over L}\sum_i m_i x_i,\qquad R_A=g\sum_i m_i-R_B.$$

반력 R_A,R_B 단위 N. 실제 세미트레일러의 킹핀/축군 반력과 트랙터 축 배분은 구조 및 제조사 데이터로 검증해야 하며, 위 식은 두 지지점 이상화 모형의 정적 평형에서 유도한 시험용 식이다. 실차 법정 축 한계·특정 차종 보정값: not found; 기존 판 모델 변경 금지. 반력이나 적재 안전 조건이 깨지면 투어 개시 자체를 금지하고, 실행 중 불확실성이 발생하면 안전한 장소에서 기존 예외 프로토콜을 호출한다. 규정 참고: EU Council Directive 96/53/EC(차량 중량·치수) https://eur-lex.europa.eu/eli/dir/1996/53/oj ; EU Directive 2014/47/EU Annex III(화물 고정 검사) https://eur-lex.europa.eu/eli/dir/2014/47/oj . 이번 조사에서 이 두 규정의 차종별 상세 수치 대조는 하지 않았으며 수치를 채택하지 않는다.

시간창/운전 일정 근거: Solomon (1987), Operations Research 35(2), 254–265, https://doi.org/10.1287/opre.35.2.254 ; Goel (2010), Transportation Science 44(4), 429–441, https://doi.org/10.1287/trsc.1100.0330 ; Goel & Irnich (2017), Transportation Science 51(2), 737–754, https://doi.org/10.1287/trsc.2016.0678 . 식은 본 연구에서 기존 판에 맞춰 제안한 전이의 예이며 원논문 식을 그대로 복사한 것이 아니다.

### 3.2 잔여 운전시간은 잔여 투어시간과 다르다

현재 운전자 d의 연속 누적 운전 c_d(t), 일 누적 운전 a_d(t), 기존 판 한계 C=540, A=1,080(틱)이라면 다음 합법적 휴식 전 허용 운전량은

$$R_d(t)=\max(0,\min(C-c_d(t), A-a_d(t))) .$$

운전 구간 길이만 R과 비교한다. 일 휴식 시점/시간, 연속운전 리셋, 기타 작업시간은 상태기계에서 별도 처리한다. 상하차가 곧 휴식이 된다고 가정하지 않는다. 90틱=45분, 1,320틱=11시간. 공식 규정 561/2006 제6–8조는 보통 일 9시간, 일정 조건 아래 일 10시간 주 2회, 주 56시간/2주 90시간, 4.5시간 뒤 45분 휴식(조건부 분할), 매 24시간 내 일 휴식 등을 다룬다. https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ . 법의 예외를 추가 구현했다고 가정하지 않고 기존 판의 판정 함수를 고정한다. 주/2주 이력 누락 여부와 타국 판 법령 범위는 별도 조사; 해당 코드 상세 not found.

백필 후보가 물리적으로 반환되어도 다음 약속을 운행할 법적 잔여가 없다면 예약을 침해한다. 예: [합성] 현재 연속운전 500틱, 백필 운전 30틱 후 연속운전 530틱, 보호 투어 첫 운행 20틱. 530+20>540이므로 90틱 휴식 또는 적법한 대체 운전자가 필요하다. 빈 시간표 계산만으로 수락할 수 없다. 이는 규칙과 숫자에서 직접 계산한 반례이다. 법적 근거 위 URL, 판 설정 내부 요약 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 3.3 자원 분리와 회귀시험

| 합성 사례 | 올바른 판정 | 계측할 구성요소 |
|---|---|---|
| 트랙터 가용, 호환 트레일러가 다른 곳에 잠김 | 즉시 출발 불가; 대체 조합/도달 가능한 시각 검색 | tractorId, trailerId, coupling/reposition |
| 트레일러가 도크에 있고 트랙터는 다른 투어 중 | 독립 트레일러 확보만으로 시작 약속을 내지 않음 | dock, trailer, tractor 달력 |
| 전체 질량 한계 이하이나 중간 하차 뒤 특정 축/안전 조건 위반 | 해당 정차 뒤 경로 거절 | stop별 q, 반력, 적재검사 이유 |
| 배송한 뒤에 같은 화물을 픽업하는 순서 | 거절 | shipmentId, 선행 제약 |
| 트럭 자체는 돌아왔지만 운전자 휴식 미완료 | 재배차 금지 | 운전자 상태기계 |
| 백필 종료 위치가 보호 픽업과 멂 | 재배치/휴식을 포함한 다음 시작으로 비교 | terminal location, deadhead ticks |
| 두 예약이 같은 트레일러를 요구 | 동시에 약속 불가(대체 실현가능 조합이 있을 때만) | 자원별 중첩·매칭 |
| 상류 물품 준비가 약속보다 늦음 | 시작 실패 기록; 백필 기인/외생 기인 구분 | ready tick, 원약속, 원인 |

모두 본 연구가 제시한 합성 입력·정답이다. 실차 검증 데이터 not found. 제약 유형의 근거: 시간창 https://doi.org/10.1287/opre.35.2.254 ; 운전 일정 https://doi.org/10.1287/trsc.1100.0330 ; 자원 독점 https://slurm.schedmd.com/reservations.html .

## 4. 가장 이른 실현가능 시작과 예약 불변식

### 4.1 단순 HPC 식

동질 자원 총 N개, 각 running/이미 예약된 j의 자원 요구 n_j, 시작 s_j, 상한 길이 u_j를 가정. 이들의 자원 점유는

$$ F(x)=N-\sum_j n_j\,{\bf1}\{s_j\le x<s_j+u_j\}. $$

새 작업 i의 시작 후보는

$$ E_i=\min\{s\ge \max(t,r_i): \min_{x\in[s,s+u_i)}F(x)\ge n_i\}. $$

단위: F,n은 자원 개수, s,t,x,u,r은 틱. 후보 경계는 기존 일정의 시작/완료, release 시간이다. [확립, 원리] Feitelson & Mu'alem Weil (1998), §2의 시간-프로세서 프로파일, https://www.cs.umd.edu/~hollings/cs818z/s99/papers/feitelson.pdf ; SchedMD https://slurm.schedmd.com/sched_config.html . 위 식은 시간-자원 프로파일의 이산형 재서술이다.

### 4.2 위치와 이질 자원을 포함하는 일반화

트랙터 a, 트레일러 l, 운전자 d 등의 조합 z=(a,l,d)와 정차별 계획 π. 자원 r의 용량 C_r(x), 기존 점유 O_r(x), 후보가 요구하는 단위량 b_{jr}(x;s,z,π). 차량 및 운전자처럼 독점 자원의 C_r=1, 도크는 해당 시설의 서버 수. 여기에 실제 상태 전이 T를 정의한다.

$$ O_r(x)+b_{jr}(x;s,z,\pi)\le C_r(x) \qquad\forall r,x. $$

$$ E_j(t;\mathcal C,X)=\min_{s,z,\pi}\{s\in\mathbb Z:
s\ge \max(t,r_j),\ {\rm feasible}(X,\mathcal C,j,s,z,\pi)=1\}. $$

feasible는 아래를 모두 만족할 때만 1:

- 이전 점유 이후 위치 도달, 연결·분리, 준비 시간 및 현재 적재 상태.
- 모든 정차의 시간창, 수량·질량·공간·축·고정, 픽업-하차 선행 제약.
- 잔여 운전시간과 휴식, 법/정비/도로 제약.
- 자원 시간 구간 비중첩 및 화물 수량 이중 약속 방지(기존 가용재고의 약속 기록과 실제 픽업 차감 구분).
- 이어지는 예약이 요구하는 위치, 조합, 잔여 근무, 화물 상태에 복귀 가능.

E=+∞이면 찾지 못한 것이므로 예약 미발행(외부 마감은 미충족 가능 상태). 틱 정렬을 지키는 최소값을 보려면 위치 도달/휴식 종료/시간창 개방/도크 슬롯/출고 준비 등의 경계와 지연 변수를 포함해야 한다. 단순히 기존 투어 종료 시각만 훑으면 놓칠 수 있다. 작은 판에서는 29대에 대해 후보 조합×틱/구간 스캔 + 기존 경로검사를 우선 검토한다. 최적 경로 탐색까지 확장하는 것은 별도 과제이다. [제안] Goel & Irnich https://doi.org/10.1287/trsc.2016.0678 ; Slurm 프로파일 https://slurm.schedmd.com/sched_config.html .

한 차량이 다른 투어를 마치고 보호 투어에 연결되는 충분조건은 다음과 같이 간단하게 쓸 수 있다.

$$ A_{b\to j}(t,z)=t+u_b(t,z)+u_{\rm reposition}(b,j,z)+u_{\rm prepare}(j,z)+u_{\rm legalRest}(b,j,z),\quad A_{b\to j}\le P_j^0.$$

u_b: 백필 점유 상한 틱; 나머지는 순차적인 재배치·준비·법적 휴식 상한 틱. 휴식과 기타 작업이 합법적으로 겹치면 상태기계의 실제 일정으로 중복을 제거한다. 이미 u_b에 포함된 시간을 또 더하지 않는다. 다른 조합이 j에 할당되고 자원·도크·화물 간섭도 없으면 A_{b→j} 비교가 불필요하다. 예약된 j의 후속 일정까지 검증해야 한다.

### 4.3 불변식(핵심)

P(t)는 시점 t까지 약속한 미시작 투어의 집합. \mathcal C는 현재 달력, \mathcal C'는 백필 수락 후 달력. X는 현재/미래 계획 상태를 나타낸다. G는 P 전체를 실행할 **하나의 공동 실현가능 일정**의 존재 여부(각 예약의 독립 가능성의 합이 아니다).

$$
G(\mathcal C,X,\mathcal P)=
{\bf1}\{\exists(s_j,z_j,\pi_j)_{j\in\mathcal P}:
r_j\le s_j\le P_j^0,\ {\rm all\ constraints\ jointly\ feasible}\}.
$$

안전한 수락 조건:

$$ {\rm accept}(b)=1\iff {\rm feasible}(b,t)=1\ \land\
G(\mathcal C',X',\mathcal P_{\rm protected})=1. $$

예약별 배정이 고정된 단순 버전에서는 기존 각 자원의 예약 구간 및 준비/종결 상태를 보존하는 것으로 이 조건을 만족시킨다. 유연 배정은 대체 자원 전부의 공동 재매칭을 증명하고 원자적으로 커밋할 때만 허용한다. 두 투어가 각각 동일한 대체 차량 하나로 가능해도 동시에 불가능한 반례를 검사한다.

[수학적 유도] 초기에 G=1, 각 수락/재배정 후 G=1, 실행이 계획 상한/외생 제약과 일치, 실제 시각에 예약 투어를 지체 없이 실행한다면 귀납적으로 각 P_j^0를 만족하는 일정이 유지된다. 각 예약을 필요시 더 앞당겨도 나머지 예약이 공동 가능해야 한다. 불변식은 주어진 상한 아래 *일정상* 약속 보호이며, 실제 확률적 이동시간·화물 준비·고장에 대한 무조건 보장이 아니다. 근거 원리 https://www.cs.umd.edu/~hollings/cs818z/s99/papers/feitelson.pdf ; https://doi.org/10.1109/71.932708 ; https://dants.github.io/papers/Pred07TPDS.pdf .

### 4.4 세 정책을 구별할 것

| 팔 | 보호 집합 | 배차 및 실패 성격 |
|---|---|---|
| A 기존 무예약 | ∅ | 기존 투어 점수 및 물리·법적 검사만. 예약 기준 평가용 shadow promise는 기록하되 배차에 사용하지 않음 |
| B EASY형 | 최우선 미시작 상류 약속 한 건 | 다른 후보가 그 약속을 침해하지 않는 한 실행. 다른 이미 알려진 상류 마감은 지켜지지 않을 수 있음. 보호 대상을 미래로 옮기며 원약속 삭제 금지 |
| C 보수적 보호 달력 | 이미 발행한 모든 상류 약속 | 공동 일정과 상태 보존이 수락 조건. 아직 약속하지 않은 일반 투어는 기존 순위로 평가. 전 대기 작업을 예약하는 고전적 conservative와 정확히 같지 않음 |
| D 선택 분석(별도) | 전 대기 투어 또는 K개 | C와 구분. 보호 범위 확대의 유휴/공정성 민감도; 본 기본 3팔에는 포함 안 함 |
| FIFO 진단(별도) | 선두 이후 막으면 기다림 | HPC 비교용; A를 FIFO라고 부르지 않음. A는 현재 판의 정책 |

B의 약속을 실제로 하나만 발행하면 발행률이 낮아져 겉보기 위반률을 낮출 수 있다. 따라서 외부 마감 또는 공통 shadow cohort를 세 팔에서 별도로 평가하고, 실제 발행 수/거절 수도 함께 공개한다. 이미 여러 건을 공표한 환경에서 B는 안전 정책으로 인정할 수 없으며 C가 필요하다. 보호할 대상을 선택하는 룰(기존 상류 후보의 확정 상태·요청 시각·고정 tie break)은 결과를 보기 전에 고정한다. 아직 공개되지 않은 미래 작지 정보를 미리 보는 것은 금지한다.

## 5. 불확실 시간, 여유와 missed reservation

### 5.1 조건부 잔여시간과 여유의 산정

비선점이라는 뜻은 투어 시작 후 평가 점수 때문에 임의 취소하지 않는다는 것이다. 안전·법적 강제 중단 및 고장 예외는 기존 규칙 그대로. 현재 관측 \mathcal F_t에는 현 위치, 서비스 단계, 이미 소비한 시간, 잔여 운전량, 대기열 길이, 시간대/노선/날씨·정비 등 실제로 이용 가능한 특성만 포함한다.

완료에 필요한 총 준비 포함 잔여 랜덤시간 Y_b(틱)를 조건부 분위수로 추정한다.

$$ u_b(\mathcal F_t,\alpha_b)=\lceil Q_{1-\alpha_b}(Y_b\mid\mathcal F_t)\rceil,\qquad
M_b=u_b-\widehat Y_b. $$

\widehat Y_b는 기존 점추정(틱), M_b는 여유 틱, α_b는 허용 초과확률(무차원). M이 음수면 더 작은 계획을 허용할 근거를 별도 선언하거나 보수적으로 max(0,M) 적용. 시작 전에 관측할 수 있는 특성으로만 예측한다. 단일 평균+정률 패딩 대신 잔차의 편향, 꼬리, 부하별 차이를 계측한다.

이미 elapsed=a틱 운행한 후보의 잔여시간은

$$ Q_{1-\alpha}(D-a\mid D>a,\mathcal F_t), $$

이지 단순 Q(D)-a가 아니다. 예측 종료가 과거인데도 달력에 자원 해제가 된 것으로 표시하면 안 된다. 실제 release는 반드시 완료 이벤트에 의해 발생한다.

상류 시작 약속을 막는 위험 사건을 \mathcal E_k={Y_k>u_k}라 하고, 각 초과 위험을 α_k 이하로 검증했다면

$$ \Pr(\bigcup_k\mathcal E_k)\le \sum_k\alpha_k. $$

독립성 가정 없이 합집합 상한을 이용할 수 있다. 이것은 모든 관련 구간이 상한 내이면 G가 성립한다는 조건에서의 상한이다. 공유 도크 혼잡, 날씨, 고장 등으로 여러 지연이 함께 발생할 때 전체 경로의 준비 포함 Y를 직접 표본화하거나 위험 예산을 분배한다. 예를 들어 전체 5% 위험 예산을 10개 필수 구간에 균등 배분하면 각 α=0.005(99.5 분위수). 여러 구간 P95를 단순 합하거나 매 배차 P95를 사용해 한 판 전체 95% 보장이라고 해서는 안 된다. 이 수치는 설계 예시이지 산업 표준이 아니다.

[제안/수학적 근거] Romano, Patterson & Candès (2019), Conformalized Quantile Regression, NeurIPS 32, https://proceedings.neurips.cc/paper_files/paper/2019/hash/5103c3584b063c431bd1268e9b5e76fb-Abstract.html ; Tsafrir et al. (2007) https://dants.github.io/papers/Pred07TPDS.pdf .

### 5.2 보정, 예측편향, 실제 확률 보장의 한계

시간 순서로 학습/보정/시험 세트를 분리한다. 예측 residual e_i=Y_i-\widehat Y_i (틱). 보정 표본 n개를 정렬하여 k=ceil((n+1)(1-α)), k≤n이면 e_(k)를 상한 보정치로 사용한다. k>n이면 유한 상한을 보정 데이터만으로 제시할 수 없으므로 +∞ 또는 검증된 물리적 보수 상한으로 처리한다. 상한은 ceil(max(0,\widehat Y+e_(k)))틱. 이는 단측 split-conformal 형태의 제안이다. 교환가능성 조건 아래의 주변(marginal) 커버리지이지 모든 상태/노선별 조건부 보장이나 동적인 선별된 예약에 대한 동시 보장이 아니다. 시계열 의존, 정책 변화, 꼬리 표본 부족에서는 검증이 추가 필요하다. 근거: Romano et al. NeurIPS 2019 위 URL.

다음 진단을 별도 기록한다.

$$ {\rm bias}={1\over n}\sum_i(\widehat Y_i-Y_i),\quad
{\rm MAE}={1\over n}\sum_i|\widehat Y_i-Y_i|,\quad
\widehat{\rm coverage}={1\over n}\sum_i{\bf1}\{Y_i\le u_i\}. $$

각각 틱·틱·비율. 결정에서 고려한 모든 후보의 반사실 실제 Y는 관측 불가능하므로, 실행된 후보의 커버리지와 별도 고정 replay/검증표의 커버리지를 구분한다. 결정 전 정보만으로 분포를 보정하며, 실제 미래 소요시간을 사용하는 oracle은 오류 원인 분해에만 사용한다. 백필 수락 후 선택편향이 생길 수 있다. 실제 Leipzig 유형별 분위수, 동적 도크 대기 분포, 필요한 최적 α·여유시간: not found.

### 5.3 약속 미이행 정책

1. 실행 중 정차/완료/고장/휴식 상태 변경 이벤트마다 달력과 G를 재검사한다. 원래 P_j^0를 유지한다.
2. 현재 예측 종료가 예약에 닿기 전에 위험 플래그를 발행하고 해당 자원을 사용하는 추가 백필을 차단한다. 남은 실제 점유를 0으로 가정하지 않는다.
3. 합법적 대체 트랙터·운전자·트레일러 조합과 재배치, 기존 정책이 허용하는 안전한 투어 분할/인계를 검색한다. 새로운 개입은 별도 실험으로 분리; 배차 보호 때문에 운전·물리 제약을 완화하지 않는다.
4. P_j^0 시점까지 출발 못 했으면 MISSED를 불변 이벤트로 남긴다. 원인은 earlier_backfill, prior_running_overrun, freight_not_ready, dock_delay, driver_rest, incompatible_vehicle, breakdown, infeasible_at_issue, scheduler_stale 등으로 다중 태깅. 재예약 P_j^v를 발행해도 원래 miss는 지우지 않는다.
5. 복구 순서는 미이행 보호 요청의 원약속/기존 우선순위 기준으로 정하되, 다른 원약속과 법적·물리 조건을 여전히 검사한다. 불가능한 경우 원약속 침해 및 영향 범위를 외부에 기록한다.
6. 지평 이후 출발이 예정된 원약속은 우측 절단으로 표시한다. 지평 안에 P_j^0가 있는 미시작 투어는 miss이다. 외생적 취소는 별도 분모/원인으로 보고하며 정책 취소를 성과로 세지 않는다.

HPC에서는 사용자 walltime과 내부 예측을 분리하고 오차가 드러날 때 예측을 수정하는 연구가 있다(Tsafrir, Etsion, Feitelson, 2007, IEEE TPDS 18(6), 789–803, https://doi.org/10.1109/TPDS.2007.70606 ; 저자 본문 https://dants.github.io/papers/Pred07TPDS.pdf ). 물류에서 위 방식은 예측 업데이트와 원약속 감사의 분리로 전이한 것이다. HPC에서 작업을 kill하는 방식은 전이하지 않는다.

## 6. 외부 실증 문헌과 수치: FIFO 이득, 예측 실패, 예약 제한

### 6.1 연구 계보와 확립/쟁점

| 저자·연도·발표처 | 직접 확인한 핵심 내용 | 출처 |
|---|---|---|
| David A. Lifka, 1995, JSSPP/LNCS 949, 295–303, The ANL/IBM SP scheduling system | EASY의 초기 시스템 연구. 원문 서지 및 Argonne 자료 기록 확인; 이번에 전체 원문 수치 확인 not found | https://doi.org/10.1007/3-540-60153-8_35 ; https://digital.library.unt.edu/ark:/67531/metadc792831/ |
| Dror G. Feitelson, Ahuva Mu'alem Weil, 1998, IPPS/SPDP, Utilization and Predictability in Scheduling the IBM SP2 with Backfilling | 선두 보호와 전 대기 예약 비교, KTH/IUCC trace, bounded slowdown 표 | https://www.cs.umd.edu/~hollings/cs818z/s99/papers/feitelson.pdf |
| Ahuva Mu'alem, Dror G. Feitelson, 2001, IEEE TPDS 12(6), 529–543 | workload별 상대 성능 차이, 실행시간 과대추정의 역설. 대학 저장소 초록 확인, 2001판 전문 표 독립 열람 not found. 1998 표를 2001 표로 인용하지 않음 | https://doi.org/10.1109/71.932708 ; https://cris.huji.ac.il/en/publications/utilization-predictability-workloads-and-user-runtime-estimates-i/ |
| Srividya Srinivasan, Rajkumar Kettimuthu, Vijay Subramani, P. Sadayappan, 2002, JSSPP, LNCS 2537, 55–71, Selective Reservation Strategies for Backfill Job Scheduling | 작업 길이·폭별 효과가 다르고, 예약 선택의 이득을 trace에서 제시. 저자 공개 PDF 확인 | https://doi.org/10.1007/3-540-36180-4_4 ; https://www.mcs.anl.gov/~kettimut/publications/jsspp02.pdf |
| Dan Tsafrir, Yoav Etsion, Dror G. Feitelson, 2007, IEEE TPDS 18(6), 789–803 | 예측과 강제 종료 시간을 분리; 과소예측 수정, 과대추정의 우선순위 교란·heel-and-toe 현상 설명 | https://doi.org/10.1109/TPDS.2007.70606 ; https://dants.github.io/papers/Pred07TPDS.pdf |
| D.G. Feitelson, D. Tsafrir, D. Krakov, 2014, JPDC 74(10), 2967–2982 | Parallel Workloads Archive의 데이터 품질 및 정제 방법의 필요 | https://doi.org/10.1016/j.jpdc.2014.06.013 ; https://www.sciencedirect.com/science/article/pii/S0743731514001154 |
| Vinish Kumar, 2026-04-14, Research Square v1(미동료심사 preprint) | 공개 trace 3종의 FIFO/EASY 비교 및 공정성 제약 역효과; 아래 표에 별도 신뢰등급으로 인용 | https://doi.org/10.21203/rs.3.rs-9372280/v1 ; https://assets-eu.researchsquare.com/files/rs-9372280/v1_covered_344ea5d9-c9d0-4317-aa51-77f976aa0a24.pdf?c=1776245188 |
| Don Harl C. Malabanan, 2026, Array, article 101374(2026년 12월 권호 예정 표시) | seed 논문. 19개 클러스터 크기, Alibaba/Helios 교차 비교. 검색 인덱스에 노출된 저자·DOI·§5–6·표3 일부 확인. 직접 페이지 open은 cache miss로 전문 독립 확인 not found | https://doi.org/10.1016/j.array.2026.101374 ; https://www.sciencedirect.com/science/article/pii/S2590005626006971 |

[확립] 미래 자원 해제가 상한 안에 있고 자원 요구가 충족된다는 전제에서 예약은 시작 마감의 불필요한 침해를 막을 수 있다. [쟁점] 어떤 예약 깊이가 평균 대기·공정성·자원 활용을 가장 좋게 하는지, 어떤 편향이 성능에 유리한지는 workload 및 평가 기준에 따라 다르다. Srinivasan et al.은 작업 크기/길이별 차이를 보였고, 2001 연구의 과대추정 결과에 대해 2007 연구는 예측오차와 스케줄러의 짧은 작업 선호 효과를 분리했다. 근거 위 논문 URL들. 이것을 자동차의 비용 절감률로 외삽할 수 없다.

### 6.2 비교 지표 정의

HPC의 작업 j 제출 a_j, 시작 s_j, 완료 f_j, 실제 길이 d_j=f_j-s_j를 같은 단위(초 또는 분)로 두면:

$$ W_j=s_j-a_j,\quad JCT_j=f_j-a_j,\quad
\overline W={1\over n}\sum_{j=1}^n W_j,\quad
BS_j=\max\left(1,{W_j+d_j\over\max(d_j,\tau_0)}\right). $$

BS는 무차원 bounded slowdown, τ_0는 저자의 최소 길이 cutoff. 각 연구의 τ_0/분모를 유지하고 평균·P95 JCT의 단위는 표별로 기록한다. 활용률은 관측 구간 [T_0,T_1]에 대해 총 사용 자원시간/(자원 총수×관측 길이); 단위가 같아 무차원. 개선률은 낮을수록 좋은 지표 M의 경우 (M_FIFO-M_policy)/M_FIFO×100%. 문헌의 HPC 비용·대기 지표는 판의 정지비용/OTIF와 다르다. 근거: Feitelson & Mu'alem Weil 1998 https://www.cs.umd.edu/~hollings/cs818z/s99/papers/feitelson.pdf ; Tsafrir et al. 2007 https://dants.github.io/papers/Pred07TPDS.pdf .

### 6.3 FIFO 대비 정량 수치: seed GPU 논문

Malabanan 2026, Array, https://www.sciencedirect.com/science/article/pii/S2590005626006971 ; https://doi.org/10.1016/j.array.2026.101374 . 공개 검색 결과로 확인한 표 3의 120 hosts 조건(300 job-level bootstrap 복제의 보고 평균, 시뮬레이션) 중 3개 정책을 비교한다. JCT 단위 분.

| 정책 | 평균 JCT | P95 JCT | makespan(분) | 평균 GPU 활용률 | 평균 JCT FIFO 대비 감소(본 계산) |
|---|---:|---:|---:|---:|---:|
| strict FIFO | 217.61 | 832.21 | 9478.0 | 27.66% | 기준 |
| Backfill_FIFO (선두 보호 없음) | 141.58 | 605.31 | 9340.8 | 28.28% | 약 34.94% |
| EASY_Backfill (선두 한 건 예약) | 215.26 | 831.84 | 9478.0 | 27.66% | 약 1.08% |

동 논문 §6.2 검색 노출 수치: Backfill_FIFO−FIFO 평균 JCT 차이 120 hosts −76.0분, 95% CI [−932.2,0.0], 97% 복제에서 개선; 64 hosts −3134.5분, CI [−5589.8,−484.1], 99.7% 복제에서 개선. tenant-level block bootstrap에서는 승률이 각각 70.0%, 90.3%로 낮아졌다고 보고한다. 120/64 hosts는 실제 운영 규모 아래 인위적으로 자원 경합을 조성한 시뮬레이션 조건이다. 전체 615 hosts에서는 비교 정책 차이가 없었으며, 64 hosts 미만에서는 일부 작업이 배치 불가능하다는 본문 설명이 있다. EASY는 FIFO를 이긴 복제가 120/64 hosts 각각 85.7%, 92.7%였으나 Backfill_FIFO를 이긴 비율은 1.7%, 0%라고 보고한다.

**실패 메커니즘:** 검색에 노출된 원문은 120 hosts의 선두 차단 상황에서 실행 중 작업의 예측 종료 초과로 예약 창이 축소되어 EASY가 소수 후보만 수락했다고 설명한다. 참 duration을 대신 넣은 진단에서는 기회가 회복되었다는 설명도 있다. 독립적 재현은 하지 못했고 원문 직접 접속 실패이므로 위 수치는 검색 인덱스에서 노출된 출판사 원문 일부에 한정한 잠정 인용이다. 64 hosts의 전체 표 3 값, 모든 원데이터/재현 코드 정확한 태그는 not found. DOI 및 저자·권호 표시는 검색으로 확인. 저자 표현의 EASY는 한 건 보호라는 의미이며, 전 대기 작업 예약인 고전적 conservative와 동일하지 않다.

**물류 전이:** 비예약이 평균 대기에서 크게 이겼다는 결과만으로 채택하면 본 질문의 약속 보호 목적을 놓친다. 평균 개선과 원약속 침해를 동시에 측정해야 한다. 포화도/작업폭/예측 편향 조건을 보고한다. 자원 부족으로 실행 불가능한 일을 제거해 평균을 좋게 보이는 것을 금지한다.

### 6.4 별도 공개 실증: FIFO vs EASY (preprint, 근거 제한)

Kumar (2026), Research Square v1, Table III, https://doi.org/10.21203/rs.3.rs-9372280/v1 ; 저자 공개 PDF https://assets-eu.researchsquare.com/files/rs-9372280/v1_covered_344ea5d9-c9d0-4317-aa51-77f976aa0a24.pdf?c=1776245188 . 각 5,000-job 부분 trace를 시간순 3,000 학습/2,000 평가로 나눈 조건, CERIT grid 128 processors / MetaCentrum 2013 28 / CERIT soft-wall 96. 아래 Mean wait는 SWF 기반 원표 수치(시간 단위 초로 해석하되 표 헤더에 단위 명시가 없어 절대 단위 독립 확인은 not found); 개선률은 같은 열의 비율이므로 단위와 무관하다.

| trace | FIFO 평균 대기 | EASY requested | 감소율(재계산) | FIFO→EASY 활용률 |
|---|---:|---:|---:|---:|
| CERIT grid | 526966 | 355758 | 32.49% | 35.6%→48.6% |
| MetaCentrum 2013 | 3087926 | 1920220 | 37.81% | 73.2%→92.8% |
| CERIT soft-wall | 2557 | 2557 | 0% | 19.9%→19.9% |

같은 논문에서 kNN EASY의 CERIT grid 평균 대기 224061, MetaCentrum 1558913(각 FIFO 대비 보고 감소 57.5%, 49.5%), 공정성 제한의 gradient-boost 정책 466057, 2455106. 제약 없는 gradient-boost 정책보다 공정성 제한이 대기를 증가시켰으며 저자 자체 fairness-gap 목표는 개선하지 못했다고 결론 내렸다. 이것은 미동료심사 연구의 특정 모형 결과이고, 법적 규제·약속이 있는 물류판에서 유사한 이득을 기대할 실측 근거는 아니다. 낮은 활용의 조건에서 차이가 없다는 음성 결과도 보존한다.

[관행, 수치의 한계] Adaptive Computing의 Maui 공식 설명은 전형적 큰 시스템에서 backfill 사용 시 활용률 약 20% 개선, 작은/짧은 작업 중 90% 이상 backfilled인 경우가 흔하다고 서술한다. 이는 사이트별 차이, 분모 및 표본이 제시되지 않은 운영 설명이므로 퍼센트포인트로 읽거나 일반적 실험 효과로 채택하지 않는다. https://docs.adaptivecomputing.com/maui/8.2backfill.php . 같은 문서는 예약 깊이를 늘리면 우선순위 보호가 강화되지만 백필 유연성이 줄 수 있음을 명시한다.

### 6.5 EASY 대 conservative, 과대추정의 역설

Feitelson & Mu'alem Weil (1998), Table 3, KTH 전체 trace. https://www.cs.umd.edu/~hollings/cs818z/s99/papers/feitelson.pdf . 실제 길이 d에 대한 합성 추정 범위 [d, f·d]에서 f를 변경한 비교. 평균 bounded slowdown(작을수록 좋음, 무차원).

| f(과대 추정 허용 배수) | EASY | conservative |
|---:|---:|---:|
| 1(완전 추정) | 62 | 61 |
| 4 | 57 | 53 |
| 11 | 51 | 44 |
| 31 | 57 | 45 |
| 101 | 62 | 57 |
| 301 | 59 | 52 |
| 실제 사용자 추정 | 81 | 84 |

KTH 월별 표 2에서도 예를 들어 10월 EASY 93 / conservative 76, 12월 86 / 124로 방향이 달라진다. 모든 값은 위 1998 공개본 표이며 2001 확장판의 표가 아니다. 과대추정이 무조건 좋다는 뜻은 아니다. 실제 사용자 추정의 분포와 합성 상한 범위가 다르고, 평균 지표가 예약 정확성을 측정하지 않는다. Mu'alem & Feitelson (2001) 초록은 workload 의존과 과대추정 결과를 명시한다. https://doi.org/10.1109/71.932708 . Srinivasan et al. (2002)의 selective reservation 연구는 짧고 넓은 작업과 길고 좁은 작업의 결과가 다를 수 있음을 trace로 조사한다. https://www.mcs.anl.gov/~kettimut/publications/jsspp02.pdf . 따라서 일부 예약만 하는 방식이 유망할 수 있지만 이미 공표한 약속을 취소하는 것을 뜻하지 않는다.

### 6.6 편향, 예약 제한, 의사 지연의 실제 실패

Tsafrir et al. (2007), IEEE TPDS 18(6), 789–803, https://dants.github.io/papers/Pred07TPDS.pdf ; https://doi.org/10.1109/TPDS.2007.70606 . 저자 공개본 Table 10: 실제 사용자 추정을 두 배로 쓰는 X2와 EASY 비교(heel-and-toe, 이미 계산된 가장 이른 시작이 밀리는 현상). 예약을 받은 대기 작업 중 밀린 비율과 stall time(분) 예:

| trace | 밀림 비율 EASY→X2 | stall time EASY→X2(분) |
|---|---|---|
| SDSC | 7.2%→11% | 91→137 |
| CTC | 9.1%→11% | 35→50 |
| KTH | 7.0%→11% | 51→107 |
| BLUE | 9.2%→12% | 54→118 |

저자 Table 10 요약: 평균 상대적 밀림 비율 +39%, stall time +80%, 밀림 횟수 +24%. 이는 원래 확정한 walltime 기반 P를 직접 위반했다는 숫자가 아니라 더 이른 실행 기회가 뒤로 밀리는 현상의 지표라는 구분이 중요하다. 본문 §5의 논점은 추정치 확대가 짧은 작업을 더 우대하는 스케줄러 조작이 될 수 있다는 것이다. 예측 수정과 시스템 예측 결합은 해당 논문의 KTH slowdown에서 최대 28% 개선이라고 기술한다. 작업이 아직 끝나지 않은 경우 예측을 갱신하고 기존 kill limit와 분리한 연구이며, 물류에는 kill limit 자체를 적용하지 않는다. 원자료로 동일 결과를 재실행하지 않았음.

| 실패 모드 | 외부 증거 | 물류판에서 검사할 것 |
|---|---|---|
| 과소추정으로 현재 종료 시각이 과거가 되어 예약 창 축소 또는 예약 초과 | Tsafrir et al. 2007 및 Malabanan 2026 잠정 인용 | running 자원은 완료 이벤트 전 해제 금지, 조건부 잔여시간 |
| 과대추정으로 유휴 증가·우선순위의 숨은 변경 | Feitelson & Mu'alem 1998/2001, Tsafrir 2007 | 과대추정 스트레스, 후보 거절/유휴, 원약속 및 조기 기회 구분 |
| 예약 깊이가 커져 백필 기회 감소 | Maui 공식 https://docs.adaptivecomputing.com/maui/8.2backfill.php ; Srinivasan et al. 2002 https://www.mcs.anl.gov/~kettimut/publications/jsspp02.pdf | B/C 차이, 호환 자원 중복 예약, 실제 실행·비용/OTIF |
| 자원 시간표가 너무 낙관적 또는 엄격하여 다른 약속/작업을 막음 | Slurm 공식은 동일 job의 복수 partition 예약이 다른 작업을 방해할 수 있다고 설명 https://slurm.schedmd.com/sched_config.html | 대체 조합 여러 개를 동시에 점유하지 않기, 실현가능 공동 할당 |
| 자원 부족으로 작업 자체가 실행 불가 | Malabanan 2026 seed 검색 노출 §5.3 | impossible 요청을 제거한 분모 조작 금지; infeasible-at-issue 별도 |

**검색 한계:** Lifka 1995 원문에서 직접 FIFO 대비 정확한 전체 utilization 표, 2001판의 전 표, 실제 자동차 인바운드 29대의 예약형 backfill 비용/정시율 효과, 예약 위반 허용률의 자동차 표준값은 not found. 해당 항목을 근거 없는 업계 평균으로 채우지 않았다.

## 7. Slurm 구현과 공개 scheduler 자료

### 7.1 Slurm 공식 문서에서 확인

SchedMD, Scheduling Configuration Guide(상시 갱신 문서; 특정 릴리스 연도는 이번 페이지에서 확인하지 않음), https://slurm.schedmd.com/sched_config.html . strict priority 기본 시도와 별도의 backfill plugin, 실행 중 작업과 상위 대기 작업의 예상 시작을 고려하는 방식. 예약으로 예정된 노드를 Planned 상태로 표시하고 squeue --start로 예상 시간을 볼 수 있다. 다음 값은 조회한 문서의 기본값이지 모든 버전/사이트 공통이 아니다.

| 설정 | 문서상 값/동작 | 물류판 대응(제안) |
|---|---|---|
| SchedulerType | sched/backfill 또는 sched/builtin | 예약 검사 on/off 독립 스위치 |
| bf_interval | 기본 30초 | 기존 1틱=30초와 우연히 일치. 그대로 모방할 필요 없음 |
| bf_resolution | 기본 60초 | 판에서는 1틱 해상도를 기본으로 시험 |
| bf_max_job_test | 기본 100 | 후보 탐색 상한을 계측하되 상한 때문에 예약 검사를 생략하지 않기 |
| bf_max_time | 기본 bf_interval | 계산 시간 초과 시 안전하게 후보를 거절/기존 예약 유지 |
| bf_one_resv_per_job | 기본 비활성 | 하나의 투어에 실행하지 않을 대체 조합을 동시에 예약하지 않는 정책 검토 |
| OverTimeLimit | 초과 실행에 대한 설정 | 물류의 강제 종료로 변환 금지 |
| bf_window 등 | 상세 설정 매뉴얼 참조 | 예약 시야 제한은 설정값 기록, 이미 발행한 원약속은 창 밖으로 나갔다고 폐기 금지 |

출처 https://slurm.schedmd.com/sched_config.html ; https://slurm.schedmd.com/slurm.conf.html . Slurm의 현재 expected start는 계속 재평가되는 추정이며 모든 미래의 사용자 외부 약속을 무조건 보장한다는 의미가 아니다. Administrator reservation은 사용자·QOS·계정 등에 자원과 기간을 묶는 별도 기능이다. https://slurm.schedmd.com/reservations.html .

### 7.2 소스 코드 위치

| 저장소/파일 | 열람 및 사용 범위 |
|---|---|
| https://github.com/SchedMD/slurm | Slurm 공식 소스. GPL 계열; 라이선스 검토 후 코드 재사용, 원리 재구현을 우선. |
| https://github.com/SchedMD/slurm/blob/master/src/plugins/sched/backfill/backfill.c | 공개 코드에서 node_space_map_t 관련 타입, _attempt_backfill, _add_reservation, _test_resv_overlap, _try_sched, _start_job 선언 등을 확인. 시간/노드 프로파일의 개념과 인터페이스 참고. |
| https://github.com/SchedMD/slurm/blob/master/doc/html/sched_config.shtml | 공식 스케줄링 문서의 소스 |
| https://github.com/SchedMD/slurm/blob/master/README.md | 프로젝트 구조와 GPL 고지 |
| https://docs.adaptivecomputing.com/maui/7.1.4reservationpolicies.php | Maui의 priority 예약과 RESERVATIONDEPTH |
| https://docs.adaptivecomputing.com/maui/8.2backfill.php | 예약 창·다양한 백필 선택 알고리즘 |

[한계] 웹에서 master 구현 페이지 및 관련 선언을 읽었다. 전체 함수 내부와 특정 release SHA를 체크아웃하여 컴파일·테스트하지 않았다. 실제 재현 시 태그/commit, 설정 및 테스트 로그를 동결하라. Slurm 소스의 알고리즘이 공간/운전자 제약을 이미 해결한다는 의미가 아니다.

### 7.3 공개 trace와 시뮬레이터

| 자료 | 데이터/코드 및 용도 | 접근 상태/URL |
|---|---|---|
| Parallel Workloads Archive (PWA) | HPC 제출·대기·실행·자원 요구·요청 시간 등 Standard Workload Format(SWF) 기반. CTC-SP2, KTH-SP2, SDSC 등 historical trace로 예측편향 및 예약 실험 | 원 사이트 직접 접속 timeout, 아카이브 존재와 구조는 저자 논문 및 목록에서 확인. https://www.cs.huji.ac.il/labs/parallel/workload/ ; https://doi.org/10.1016/j.jpdc.2014.06.013 ; https://hpc-job-scheduling-repo.github.io/workloads/ |
| JSSPP workload archive | MetaCentrum 2013/2023, CERIT, soft-walltime 등 공개 목록 | 공식 목록 열람 https://www.jsspp.org/workload/ ; https://jsspp.org/workload/ |
| Batsim | scheduling policy와 simulation 실행 분리; HPC 실험 틀 | 공식 코드 https://github.com/oar-team/batsim (LGPL-3.0 표시); Dutot, Mercier, Poquet, Richard, 2017, JSSPP proceedings LNCS, 178–197, https://doi.org/10.1007/978-3-319-61756-5_10 |
| batsched | Batsim scheduler 구현. 튜토리얼에 batsched -v easy_bf 명령 | https://github.com/oar-team/batsched ; https://batsim.readthedocs.io/en/latest/tuto-first-simulation/tuto.html ; https://batsim.readthedocs.io/en/latest/tuto-sched-implem/tuto.html |
| Alibaba Lingjun 2023 | seed 논문 데이터 출처. GPU 실 workload, 예측오차·포화도 시험 | https://github.com/alibaba/alibaba-lingjun-dataset-2023 ; 논문 출처 https://doi.org/10.1016/j.array.2026.101374 |
| 29대 Leipzig 실시간 trace | 트랙터·트레일러·운전자·정차별 상태와 비용·작지 | 공개 원시 데이터/실행 가능한 스냅샷 not found. 내부 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md |

재현 절차(제안): SWF에서 실제 run time은 실행부에서만 사용하고 requested time 또는 학습 예측은 의사결정부에 제공한다. 요청/제출 시간 단위, -1 등 결측, 실패 상태, 원 trace와 정제 trace 차이, 라이선스·체크섬을 기록한다. 기존 wait time을 정책 결과로 그대로 입력하지 않는다. 원논문의 데이터 품질 경고: Feitelson, Tsafrir & Krakov 2014, JPDC 74(10), 2967–2982 https://doi.org/10.1016/j.jpdc.2014.06.013 . 각 trace의 구체적인 재배포 라이선스와 batsched의 특정 conservative 구현/명령, 실제 실행 결과는 이번 조사에서 not found. Batsim은 HPC 알고리즘 단위시험의 교차 검증용이지 물류 비용 엔진 대체물이 아니다.

## 8. 동일한 합성 29대 시나리오 비교 — 실행 결과와 반례

아래는 실제 게임이 아닌 **이 답변에서 작성·실행한 결정론적 Python 틱 테스트**이다. 외부 실측 수치가 아니라 명시한 가정과 재현 코드의 산출물. 목적은 예약 불변식의 차이 및 오차 초과 시 실패의 직접 확인이다.

### 8.1 입력 고정

시간 0~100틱(50분), 29대. V01–V26은 전체 시험 구간에 다른 변경 불가능한 일정/비가용 상태로 고정(법적으로 허용된 상태라는 가정; 100틱 동안 운전한다는 의미 아님), V27–V29만 가용. 자원 궁합 때문에 각 행은 지정된 차량으로만 실행 가능. 출발/종료 위치 동일, 별도 도크 경합 없음, 충분한 잔여 합법 운전시간, 모든 화물은 지정 시각 준비, 실제 점유는 U는 5틱 고정, B는 ceil(f × 명목)틱. 일반 투어 B1~B4는 t=0 공개, U1/U2는 t=0 이미 알려진 확정 미래 요청이며 실행 가능 시각/공통 원마감은 각각 10,20틱. U가 release된 뒤에는 세 팔 모두 기존 순위를 U1,U2,B1,B2,B3,B4로 고정한다. 예약 시 실제 길이는 보이지 않고 명목 및 안전 계수만 알려진다. A/B/C는 동일한 실제 지속시간과 release를 사용.

| 투어 | 차량 | release / 보호 평가 마감 | 명목 점유(틱) | 유형 |
|---|---|---:|---:|---|
| U1 | V27 | 10 / 10 | 5 | 상류 |
| U2 | V28 | 20 / 20 | 5 | 상류 |
| B1 | V27 | 0 / 해당 없음 | 8 | 기타 |
| B2 | V28 | 0 / 해당 없음 | 28 | 기타 |
| B3 | V29 | 0 / 해당 없음 | 30 | 기타 |
| B4 | V28 | 0 / 해당 없음 | 12 | 기타 |

A: no reservation, B: 아직 시작하지 않은 상류 선두만 보호, C: 미시작 상류 두 건 모두 보호. m=1(점추정) 또는 m=1.5(시험 안전계수, 분위수 추정값 아님). B 후보 수락 시 t+ceil(m·d)≤해당 차량의 보호 시작 마감. 이미 늦은 U는 현재 차량이 끝날 때 우선 출발. 모형에는 분리 가능한 트레일러·도크·재고·법 제약 복합성은 없음; §3.3 시험으로 확장해야 함.

### 8.2 실행 결과

각 셀은 U1,U2 실제 시작 틱 / 두 약속 중 miss 건수. miss=S>P, equality 허용. f는 실제 길이 배율이며 모든 B에 동일 적용되어 공통 충격도 모사한다.

| 실제 f | A 무예약 | B m=1 | C m=1 | B m=1.5 | C m=1.5 |
|---:|---|---|---|---|---|
| 0.75(실제 25% 짧음) | 10,21 / 1 | 10,21 / 1 | 10,20 / 0 | 10,21 / 1 | 10,20 / 0 |
| 1.0(정확) | 10,28 / 1 | 10,28 / 1 | 10,20 / 0 | 10,28 / 1 | 10,20 / 0 |
| 1.5(실제 50% 김) | 12,42 / 2 | 12,42 / 2 | 12,20 / 1 | 10,42 / 1 | 10,20 / 0 |
| 2.0(실제 100% 김) | 16,56 / 2 | 16,56 / 2 | 16,24 / 2 | 10,56 / 1 | 10,24 / 1 |

모든 20개 조합은 100틱 안에 6개 시험 투어를 완료했다. t=0에 시작한 기타 투어 수는 A, B m=1, C m=1에서 모두 3; B/C m=1.5에서 2이다. C의 3건은 B2 대신 B4를 사용하며 B3는 예약 자원과 독립이므로 모든 팔에서 바로 시작한다. m=1.5에서는 B1을 약속 전에 넣지 않고 나중에 실행한다. 표와 숫자는 직접 실행한 아래 코드에서 얻었다.

**해석:** 정확 예측에서 C가 U2를 보호하면서도 다른 차량을 사용한다. B는 U1만 보호하므로 다른 공통 마감 U2를 밀어내며, 해당 마감은 B가 실제로 한 건만 발행한 약속에 포함되지 않았을 수 있다는 사실도 따로 집계해야 한다. m=1.5는 f=1.5의 C에서 두 약속을 모두 지키나 f=2.0에서 U2 miss가 발생한다. 따라서 이 여유는 무조건 보장이 아니다. 이 작은 시험에서 B는 A와 같은 결과가 나오는 경우가 많은데, 선두 U1과 경쟁하는 B1의 명목 8틱이 10틱 빈 창에 들어가기 때문이다. 후보 거절의 무의미한 개선을 증거로 포장하지 않는다.

총비용, 기존 OTIF, 새 막힌 작지, 전체 가용/운행/도크 비중의 실제 29대 판 수치: not found. 합성 투어 6건 완료율을 생산 작지 OTIF로 변환하거나 26대에 가상의 장부 값을 넣지 않는다. 이 모형은 §3.3의 복합 자원 물리 검사와 §9의 실제 채택 비교를 대체하지 않는다.

### 8.3 재현 코드 (Python 표준 라이브러리)

~~~python
from math import ceil

# (id, eligible truck, release, nominal duration)
jobs = [
    ('U1',27,10,5), ('U2',28,20,5),
    ('B1',27,0,8), ('B2',28,0,28),
    ('B3',29,0,30), ('B4',28,0,12)
]
# 26 other trucks are fixed unavailable in this 100-tick fixture.
def replay(f, policy, margin, H=100):
    free = {v: 0 for v in (27,28,29)}
    starts, ends = {}, {}
    for t in range(H):
        for j,v,r,d in jobs:
            if j in starts or r > t or free[v] > t:
                continue
            pending = [x for x in jobs[:2] if x[0] not in starts]
            protected = [] if policy == 'A' else (
                pending[:1] if policy == 'B' else pending
            )
            if j.startswith('B') and any(
                v == pv and t + ceil(margin*d) > pr
                for _,pv,pr,_ in protected
            ):
                continue
            starts[j] = t
            free[v] = t + (d if j.startswith('U') else ceil(f*d))
            ends[j] = free[v]
    missed = sum(starts.get(j, float('inf')) > r
                 for j,v,r,d in jobs[:2])
    early_other = sum(starts.get(j,-1) == 0 for j,v,r,d in jobs[2:])
    completed = sum(e <= H for e in ends.values())
    return starts.get('U1'), starts.get('U2'), missed, early_other, completed

for f in (.75,1,1.5,2):
    for policy, margin in [('A',1),('B',1),('C',1),('B',1.5),('C',1.5)]:
        print(f, policy, margin, replay(f, policy, margin))
~~~

### 8.4 추가 필수 테스트의 정답(실행 전)

| ID | 조건 | 기대 결과 |
|---|---|---|
| R1 | 두 투어가 동일한 마감에 각각 같은 호환 대체 차량 하나뿐 | G=0, 동시 약속 금지 |
| R2 | B가 시간상 끝나지만 다음 픽업으로 재배치하면 P 초과 | B 거절 |
| R3 | 연속/일 잔여운전이 부족해 휴식 삽입 시 P 초과 | B 거절 또는 합법 대체 조합 |
| R4 | B는 시간상 길어도 다른 트랙터/트레일러/도크/화물에 독립 | 허용 |
| R5 | 빈 창 끝과 완료가 같은 틱 | [a,b) 및 event tie break에 따라 허용 |
| R6 | 두 스레드가 같은 슬롯 검사·수락 | 원자 버전 검증으로 한 개만 수락 |
| R7 | 실행 중 B가 overrun | 실제 해제 전 자원 사용 금지, 원약속 miss 기록 및 복구 |
| R8 | 외부 화물 지연/고장으로 약속 미충족 | 원약속 유지, 원인 분리, 조용한 deadline 연장 금지 |
| R9 | 제1정차 적법·제2정차에서 과적/축/시간창 위반 | 투어 거절, stopId·원인 기록 |
| R10 | H 안 due인 투어 미시작 | miss에 포함, H 이후는 절단으로 별도 |
| R11 | 상위 두 투어가 개별 가능하지만 공동 불가 | 공동 G=0 |
| R12 | 예약 갱신이 먼저 약속을 삭제하고 새 약속 생성 | 불변식/감사 테스트 실패 |

위 표는 계획한 테스트이고 수행 완료를 주장하지 않는다. R5와 시간 초과/선두 보호 차이의 단순한 형태만 §8.3에서 실행하였다.

## 9. 실제 29대 판의 사전등록 비교 계획

### 9.1 실험 팔, 동결, 데이터 확보

대상 판 EU-LEIPZIG, H=24,780틱, Δ=30초, 29대. A/B/C는 §4.4 정의. 기본 복귀 정책 유지. 동일한 초기 재고, 공장 용량/BOM/작지 release·due·quantity, 경로/도크/트레일러/트랙터/운전자 규칙, 수요, 차량/물류 비용 계수, 랜덤 환경, 법적 검사, 기존 배차 랭킹, 시뮬레이터 버전. 차이는 예약 검사와 그 보호 깊이뿐이다. 내부 기준 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

사전 계측 단계: 동일 해시와 동일 시드에서 로깅만 추가한 팔이 기존 사건·장부를 바꾸지 않는지 확인한다. 보호 요청(고객/생산 확정 또는 미리 정의된 공통 요청 이벤트) 목록과 P^0 설정 룰, 취소 정책을 freeze한다. 비교를 위해 동일한 외생 deadline 또는 동일한 기준 관측 checkpoint에서 만든 공통 shadow promise를 사용한다. 전체 판에서 내생 투어 묶음이 서로 달라지면, 원 운송 요청/수량/정차 기반 안정 ID로 대응한다. 매칭 실패분을 누락하지 말고 공통 요청 수준의 실행 기회/서비스 평가를 함께 한다. 외생과 내생 요청은 분리. baseline 미래 실행을 읽어 예약 대상에 넣지 않는다.

난수: 같은 시드만으로 사건 순서가 달라져도 같은 난수가 보장된다고 가정하지 않는다. 외생 수요/고장은 사전에 고정 tape 또는 안정된 (seed, process, entity, event-index) keyed stream을 사용하고, 정책으로 달라진 내생 도크 대기 자체는 강제로 맞추지 않는다. 이미 구현된 RNG를 바꾸어야 한다면 모든 팔에 동일 적용 후 기존 기준판 동치 검증, 별도 버전 명시. 프로젝트 짝 실험 방식 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; 정책 변경시 분기와 난수 문제의 별도 연구 과제 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q115-crn-under-reordered-events.md . 본 연구는 keyed-stream 설계 제안이지 현재 코드의 기능 확인이 아니다.

### 9.2 시간오차 스트레스 매트릭스

실제 실행 시간 D는 팔 간 공통 환경 모델 그대로 둔다. 추정기만 바꾸는 기본 스트레스는 \hat D_b=ceil(max(1,(1+b)\hat D_0)), b∈{−0.50,−0.25,0,+0.25,+0.50,+1.00}. 기존 시간 예측을 사용하고 실제 시간을 사후에 대입하는 oracle은 별도 진단. 분포 기반 α∈{0.10,0.05,0.01}는 시험 레버 후보(규범 아님). 보정 표본이 부족하면 해당 상한을 not found로 처리한다. 시간 초과가 발생하는 실제 환경 자체를 변경하는 별도 강건성 시험은 양 팔/세 팔 모두 동일하게 적용하고 baseline과 별도 표로 기록한다.

| 스트레스 | 적용 | 목적 |
|---|---|---|
| E0 기존 추정 | 실제 baseline 예측기 그대로 | 주 채택 판정 |
| E1 과소/과대 편향 b | 예측만 바꿈. 같은 실제 환경 | 시간 상한 위반·불필요한 예약 유휴 |
| E2 조건부 잔차 | 독립 calibration 후 α 스윕, route/time/load 구간별 커버리지 | 실제 분위수 여유 |
| E3 heavy tail / 공통 충격 | 실제 이동·도크 시간에 동일 충격 tape를 사용(별도 alternative environment). 예: +50%, +100% duration 시나리오 | 연쇄 miss, 공동 실패. 수치는 연구용 선택 |
| E4 외생 화물 준비·고장 | 별도 공통 이벤트 tape | 원인 태그·복구·안전 |
| E5 낮은 부하와 피크 | 기준 수요를 바꾸는 별도 외생 시나리오에서 동일 29대 유지 | 효율과 예약 강도 조건 |
| E6 보호 깊이 | A=0, B=1, C=모든 이미 약속된 상류; D=K 또는 전체 대기는 별도 | 예약 효과 분리 |

HPC 문헌에서 workload 의존성과 bias 중요성을 보았기 때문에 위 방향을 고른 것이며 수치 자체는 사전 실험 제안이다. https://doi.org/10.1109/71.932708 ; https://dants.github.io/papers/Pred07TPDS.pdf ; https://www.sciencedirect.com/science/article/pii/S2590005626006971 .

### 9.3 장부·OTIF 보존

기존 장부를 공식 판정으로 유지한다. 작지 o의 종료 c_o, due d_o, 수량 Q_o [품목 단위], 지각 단가 λ_o [G/(수량·틱)]. 기존 지각비:

$$ C_{\rm late}=\sum_{o:\,c_o\le H,\;{\rm closed}}\lambda_oQ_o\max(0,c_o-d_o). $$

정지비 C_stop=Σ_{p,t} k_p(t) I_{p,t}^{idle}, 여기서 k_p(t) [G/틱]는 기존 장부가 부과하는 단가, I는 기존 정지 판정의 지시자. 실제 부과 조건은 기존 엔진 그대로 두고 계측으로 확인한다.

$$ C_{\rm total}=C_{\rm stop}+C_{\rm late}+C_{\rm wages}+C_{\rm fuel}+C_{\rm depreciation}+C_{\rm wear}+C_{\rm capital}+C_{\rm holding}+C_{\rm other}. $$

G는 게임 비용 단위, C_other는 기존 통행료/숙박 등 실제 항목. 새로운 예약 위반 벌금, 유휴 가상의 기회 비용, 상류 납기 페널티를 C_total에 더하지 않는다.

$$ {\rm OTIF}={\sum_{o:\,0\le d_o\le H}{\bf1}\{o\ {\rm closed},c_o\le d_o\}\over \#\{o:0\le d_o\le H\}}. $$

기존 horizon 경계 포함 정의가 코드와 다르면 코드의 원정의를 채택하고 로그에 기록. 내부 출처 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

중요: 지평 끝 미완료 작지는 기존 지각 장부에서 비용 0일 수 있다(내부에서 의심/확인 중). 따라서 개선 정책이 더 많은 늦은 작지를 닫아서 비용 증가처럼 보일 수 있다. 이 연구에서 장부를 고치지 않고 open-overdue 수와 별도 진단 L_H=Σ_{o:open,d_o≤H} λ_o Q_o max(0,H-d_o)를 기록한다. L_H는 G 단위의 이미 경과한 잠재 지각액이지 기존 총비용의 일부가 아니다. C_total+L_H는 명시된 보조 대안 분석으로만 표시하고 채택 계약을 몰래 바꾸지 않는다. 근거: 내부 점검 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

### 9.4 약속, 생산성, 안전 및 새 막힘 지표

| 지표 | 정의 / 분모 | 판정 역할 |
|---|---|---|
| 발행률 | 발행된 고유 보호 요청 수 / 공통 적격 요청 수 | 낮은 발행으로 miss 회피 방지 |
| 원약속 미이행률 | M/N, N=#공통 적격 원약속 중 P^0≤H, M=Σ1{S>P^0 또는 미시작} | A의 shadow target도 포함한 공통 결과 |
| 실발행 위반률 | 실제 발행된 원약속만 분모로 동일 계산 | B의 보호 범위와 C의 차이 |
| 시작 지연 | max(0,S_j-P_j^0) 틱, 미시작은 H까지 경과한 하한 및 별도 표시 | 평균/중앙/P95/최대; 미시작 제외 편향 금지 |
| 예약 위협/침해 | 수락 직후 G=0인 사건 수; 실행상 miss와 구분 | 한 건이라도 구현 실패 |
| 예약으로 인한 거절 | 예약 검사만 실패한 후보/물리·법적으로 즉시 가능했던 비보호 후보 수 | 유휴의 원인 |
| 차량 이용률 | Σ 실제 점유 truck-ticks/(29×H). 기존 세부 상태 합과 중복 없는 분류를 함께 공개 | 생산성 해석; 높은 점유가 좋은 것은 아님 |
| 생산 운행률 | 화물 운반 주행 truck-ticks/(29×H) | 빈 운행·대기·휴식·유휴와 분리 |
| 예약 유휴 | 가용하지만 보호 검사 때문에 거절되어 유휴인 vehicle ticks/(29×H) | 과보호 진단 |
| 트랙터/트레일러/운전자 이용률 | 유형별 점유 시간 / 해당 유형의 총 관측 가능 resource-time | 유형별 자원 기여/병목 |
| 상류 완료·수량 | 상류 request ID별 실제 픽업·하차·수량·납품 시각 | 단순 투어 수를 생산 완료로 오인 금지 |
| 새 막힘 | 같은 시드에서 기준판이 막히지 않았으나 대안에서 막힌 고유 작지 ID의 집합차 B_P(s)\\B_A(s) | 기존 판정 계약의 blocked 정의 그대로, 한 건도 허용하지 않음 |
| 법적/물리 위반 | 기존 검사에서 위반 판정한 신규 사건 및 기존 사건 대비 | 제로 톨러런스; 확인 불가도 기록 |
| cost/OTIF | §9.3 기존 정의 | 채택의 외부 관문 |

N=0이면 비율 not applicable(0%라고 적지 않음). 고유 요청의 정의/취소/부분납품/중복 투어를 사전등록. 외생 취소는 포함/제외 두 정의를 보고, 정책 취소는 실패에서 제외 금지. 선두 보호 B는 다른 공통 마감을 위반하지 않는다는 주장에 대해 명시적으로 검증 대상. 비용·OTIF·새 막힘의 판정 근거는 내부 계약 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q122-guardrail-metrics-acceptance.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md . 나머지 지표 정의는 본 연구의 제안이다.

### 9.5 짝 실험과 불확실성

내부에서 이미 9256–9270 시드 15짝(복귀 선택 실험)을 사용했다. 이들은 재현/계측 예비에 쓰고 최종 판단은 새로 동결한 held-out 시드로 한다. 15짝으로 비용 방향을 확정하지 않는다. 내부 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/math-third-batch-review-20261128.md . 별도 실험에 대한 내부 51–66짝 등의 추정치를 이번 X003의 검정력으로 그대로 재사용하지 않는다.

시드 i의 대안 P와 A에 대해

$$
d_i^C={C_{P,i}-C_{A,i}\over C_{A,i}},\quad
d_i^O=100(OTIF_{P,i}-OTIF_{A,i}),\quad
d_i^M=M_{P,i}-M_{A,i}.
$$

d^C는 상대 비용차(무차원; 보고 시 ×100%), d^O는 %p, d^M는 건. 비용 분모가 0이면 원 계약의 대체 정의를 사용하거나 해당 비율 not applicable. 평균 대비와 짝 신뢰구간을 시드 단위 재표본(bootstrap) 또는 사전 지정 짝 t-interval로 산출한다. 단일 투어를 독립 반복으로 간주하지 않는다. 표본분산 s_d², 실질 효과 δ를 사전 정의하면 정규근사 예비 표본수:

$$ n\approx \left[{(z_{1-\alpha_*}+z_{1-\beta_*})s_d\over\delta}\right]^2 .$$

α_*는 단측 오류 확률, β_*는 제2종 오류 확률, δ는 평가 지표 단위; 실제 분포와 사전 판정 계약에 맞게 검정력 재검토. 이 식은 설계용 정상 근사이며 효과 크기와 분산을 관측한 뒤 동결한다. 여러 비교/α 레버는 선별과 확인을 분리한다. 보조 참고: NIST Engineering Statistics Handbook의 평균 신뢰구간 https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm (참고 경로, 이번 직접 열람은 하지 않음); 내부 짝수 연구 과제 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q04-paired-replication-count.md .

주 결과는 A–B, A–C, B–C의 같은 시드 차이. 위 비용 상대차는 이 연구가 제안한 표시식이며 실제 계약이 총합 비율/다른 방법을 명시하면 기존 방법을 우선한다. 비용, OTIF, 신규 막힘, 법적 위반, 약속 수를 모두 내고 본문/요약이 같아야 한다.

### 9.6 반증 규칙(사전 판정 계약)

기존 v2의 비용 상한 δ_C 및 OTIF 비열등 한계 δ_O의 정확한 숫자: 접근한 내부 보고서에서 확인되지 않음(not found). 기존 정식 판정 파일/사용자 결정에서 읽어 동결할 것. 임의로 0%나 특정 %를 실제 판정 계약이라고 선언하지 않는다. 보수적 참고 판정식은 UCB(d^C)≤δ_C, LCB(d^O)≥−δ_O. UCB/LCB는 사전 지정 신뢰구간 경계, δ_C는 상대 비용 단위, δ_O는 %p. 실제 계약의 엄격한 시드별 조건 등은 추가 적용한다.

아래 중 하나면 해당 방식의 채택 가설을 반증한다.

- 계획 상한이 모두 성립하는 시험에서 약속 P^0를 백필로 밀거나 G 불변식 실패.
- 실제 E0 및 사전 선언한 오차 스트레스에서 미이행률이 적격 기준에서 개선되지 않거나, 미리 정한 신뢰 수준/강건성 목표에 미달. 확률 보장의 경우 모든 개별 miss를 숨기지 않고 위험 예산·커버리지 검증 실패를 명시. 정확 상한 모드의 보장 실패와 확률 모드의 상한 초과 실패는 구분한다.
- 상류 miss 감소를 얻었지만 기존 비용 상한/OTIF 관문을 통과하지 못함. 불확실 구간이면 미판정/보류이지 개선 주장 아님.
- 신규 blocked work order, 신규 법/물리 위반 발생 또는 외생 수요/장부/제약 변경으로 비교 동치가 깨짐.
- 약속 발행을 줄이거나 P^0를 늦추거나 지평 밖으로 이동시켜 수치만 개선; 일반 주문의 새 막힘을 숨김.
- 예약 검사 계산시간 때문에 기존 의사결정 budget을 위반하거나 이벤트가 누락됨. 실시간 한계 수치는 현재 코드/판정 계약에서 읽음(not found).

세 팔 비교표의 실제 판 입력용 빈 양식:

| 팔 | n짝 | 공통 miss/분모 | 실발행 miss/분모 | Δ비용[CI] | ΔOTIF[CI] | 신규 막힘 ID/시드 | 신규 법/물리 위반 | 판정 |
|---|---:|---|---|---|---|---|---|---|
| A | not found | not found | 해당 없음(실발행 0) | 기준 | 기준 | 기준 | 기준 | 미실행 |
| B | not found | not found | not found | not found | not found | not found | not found | 미판정 |
| C | not found | not found | not found | not found | not found | not found | not found | 미판정 |

## 10. 구현 제안 및 계측 명세

기존 dispatch candidate generator/score는 유지한다. 새로운 계산기는 아래처럼 호출될 수 있다(의사코드, 실제 파일명 또는 API가 확인된 것은 아님).

~~~text
on_event(snapshot):
    read current tractor/trailer/driver/freight/stop states
    release only actually completed resource intervals
    update conditional remaining duration estimates
    log endangered promises and retain original deadline
    service feasible due protected tours in existing priority order
    choose protected set according to experiment arm
    build / validate joint calendar witness
    for candidate in existing dispatch rank:
        if not existing_legal_physical_route_checker(candidate):
            log reject with existing reason
            continue
        draft = insert_candidate_with_duration_bound_and_terminal_state(candidate)
        if not jointly_preserves_all_protected_promises(draft):
            log reservation reject + affected promise IDs
            continue
        atomically commit draft if snapshot version still matches
        start candidate via existing execution path
    on every stop:
        recheck remaining physical/duty/route and affected calendar
    on promised deadline:
        append miss if not started; never overwrite original deadline
~~~

예약 없는 A에서는 동일 경로를 호출하되 보호 집합 ∅이며 기존 동작·장부·시드 재현을 먼저 확인한다. 스캔 중 계산 budget이 부족하면 검증 못한 후보를 수락하지 말고 reason=calendar_budget 기록한다. 계산시간/후보수 상한은 단위 ms/틱과 함께 계측한다. 이는 Slurm 구현의 시간 프로파일/예상 시작 및 일정 검증 개념을 차용한 설계이다. https://slurm.schedmd.com/sched_config.html ; https://github.com/SchedMD/slurm/blob/master/src/plugins/sched/backfill/backfill.c .

최소 로그:
- promise_issued, promise_rejected, promise_risk, promise_started, promise_missed, promise_recovered, original_deadline, predicted_start_before/after, protected_set_id, calendar_version
- candidate_considered, candidate_rejected(reason), backfill_admitted, witness resource IDs, planned intervals, prep/drive/dock/rest/reposition duration, predicted bound
- tour_started, stop_arrived, pickup/delivery_start/end, load_before/after, actual resource_free, driver_state before/after, delay reason
- order_released, production_blocked/unblocked, order_closed, ledger delta, terminal open-overdue
- baseline matched seed, demand tape hash, initial state hash, config hash, code SHA, predictor version and calibration data hash

각 이벤트의 원인을 상류→생산→장부 계보로 연결할 때 기존 재고가 품목별 수량만 가지고 로트 정체성이 사라진다는 제한을 인정한다. shipmentId는 운송 중 화물 식별이며, 재고 투입 후 실제 로트 계보가 있다고 주장하지 않는다. 필요하면 물리적 로트와 구분한 수량 배분 계측을 사용한다. 내부 근거 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

## 11. 조사 한계 및 미확인 사항

| 요청 사항 | 결과 |
|---|---|
| Slurm 두 seed 문서 | 직접 열람 확인 |
| 2026 Array seed 논문 | 출판사 검색 노출로 DOI/저자/표3 일부·결과 확인, 직접 open 두 차례 cache miss. 전체 원문·정확한 릴리스 코드 not found |
| 1998/2007 저자 공개 논문 | PDF 본문 텍스트 확인, 웹 PDF 페이지 스크린샷 일부 cache miss. 표 원문 텍스트로 인용 |
| Srinivasan 2002 | 저자 PDF와 첫 페이지 이미지 확인, 일부 표의 정확한 전 수치 not found |
| Lifka 1995·Mu'alem 2001 | 서지·초록 확인, 2001판 전 표 독립 확인 not found |
| PWA 원 URL | 직접 열람 timeout, 저자 논문/목록으로 확인. trace 다운로드/해시 및 재배포 조건 not found |
| 실제 29대 X003 A/B/C 비용·OTIF | not found, 실행하지 않음. 기존 원시 판·엔진에 대한 실행 접근/예약 패치가 확인되지 않음 |
| 실제 트레일러 독립 풀·축 모델·도크 상태와 잔여 운전시간 데이터 | not found. 기존 물리/법 검사를 유지하고 새 제약은 별도 검증 |
| 기존 정확한 v2 비용상한·OTIF 마진 | not found. 원 계약 확인 전 채택 불가 |
| 실무에 보편적인 α·마진, 상류 약속 허용 지연 | not found |
| 29대 축소 예제 | 이번 연구에서 실행 완료(20개 조합). 물류 원판 성능 검증은 아님 |
| 임의로 결정한 사항 | 보호의 정의를 최초 최신 출발 틱, [a,b) 구간, common shadow cohort, 3팔과 별도 robust stress로 제안. 실제 의사결정·수요·법·장부는 수정하지 않음 |

## 12. 권고–출처 대응표 (최종)

| ID | 권고 및 적용 조건 | 지지하는 원자료 URL (전체) | 근거 성격 / 현재 판정 |
|---|---|---|---|
| R01 | 이미 약속한 상류 출발의 원마감 P^0를 동결하고 달력에서 보호 | https://www.cs.umd.edu/~hollings/cs818z/s99/papers/feitelson.pdf ; https://doi.org/10.1109/71.932708 | HPC 확립 원리의 전이, 조건부 |
| R02 | A=무예약, B=선두 하나, C=모든 이미 약속한 상류 보호를 동일 29대에서 비교 | https://doi.org/10.1109/71.932708 ; https://www.mcs.anl.gov/~kettimut/publications/jsspp02.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/X003-scout-dispatch-threads-03.md | 문헌 비교+내부 요청; 실제 실험 필요 |
| R03 | 예약과 도크·재고 가드를 분리, 예약은 자원/시간/상태 공동 일정 | https://slurm.schedmd.com/reservations.html ; https://slurm.schedmd.com/sched_config.html ; https://doi.org/10.1287/opre.35.2.254 | 공식 구현+제안 |
| R04 | 트랙터/트레일러/운전자/화물/정차별 자원을 별도 검사, 종료 위치와 다음 준비를 포함 | https://doi.org/10.1287/trsc.2016.0678 ; https://doi.org/10.1287/trsc.1100.0330 ; https://slurm.schedmd.com/reservations.html | 기존 경로/운전 연구의 일반화, 구현 미검증 |
| R05 | 법적 잔여운전·휴식을 매 정차 검사하고 예상 종료 초과로 강제 운행/종료하지 않음 | https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://doi.org/10.1287/trsc.1100.0330 ; https://dants.github.io/papers/Pred07TPDS.pdf | 법/예측의 분리 |
| R06 | 전후 적재 상태, pickup-before-delivery, 축/고정 등 기존 물리 검사 유지 | https://doi.org/10.1287/opre.35.2.254 ; https://eur-lex.europa.eu/eli/dir/1996/53/oj ; https://eur-lex.europa.eu/eli/dir/2014/47/oj | 제안; 구체 차종 수치 not found |
| R07 | 잔여시간 조건부 분위수·보정 및 공동 위험 예산, oracle 분리 | https://proceedings.neurips.cc/paper_files/paper/2019/hash/5103c3584b063c431bd1268e9b5e76fb-Abstract.html ; https://dants.github.io/papers/Pred07TPDS.pdf | 통계 원리의 응용; 실제 α not found |
| R08 | 과대/과소추정, 예측 초과 및 원약속 복구·miss 기록 | https://www.cs.umd.edu/~hollings/cs818z/s99/papers/feitelson.pdf ; https://doi.org/10.1109/TPDS.2007.70606 ; https://doi.org/10.1016/j.array.2026.101374 | 실증(마지막은 원문 열람 제한) |
| R09 | 예약 깊이의 비용·일반 작업 기회·유휴를 함께 평가 | https://docs.adaptivecomputing.com/maui/8.2backfill.php ; https://doi.org/10.1007/3-540-36180-4_4 ; https://doi.org/10.21203/rs.3.rs-9372280/v1 | 공식 설명·학회·preprint 구분 |
| R10 | Slurm의 자원 시간 프로파일/겹침 검사 참고, 복수 자원 약속은 원자적으로 검증 | https://github.com/SchedMD/slurm/blob/master/src/plugins/sched/backfill/backfill.c ; https://slurm.schedmd.com/sched_config.html ; https://slurm.schedmd.com/slurm.conf.html | 코드 위치 확인, 재구현 제안 |
| R11 | PWA/JSSPP/Batsim으로 HPC 단위시험, trace 정제·라이선스·해시 기록 | https://doi.org/10.1016/j.jpdc.2014.06.013 ; https://www.cs.huji.ac.il/labs/parallel/workload/ ; https://www.jsspp.org/workload/ ; https://github.com/oar-team/batsim ; https://github.com/oar-team/batsched ; https://batsim.readthedocs.io/en/latest/tuto-first-simulation/tuto.html | 공개 자료 확인, 원시 trace 미실행 |
| R12 | 기존 비용·OTIF·법·수요 그대로, 지평 미완료 지각액은 보조 진단만 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md | 내부 기존 계약, 변경 금지 |
| R13 | 같은 시드, 공통 요청 분모, 신규 막힘·법 위반 제로, 기존 비용/OTIF 계약으로 반증 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q122-guardrail-metrics-acceptance.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/math-third-batch-review-20261128.md | 내부 잠정 계측/판정 원칙; 임계값 not found |
| R14 | 합성 29대 반례부터 실행하여 원약속 보존과 오차 초과 실패를 시험 | 본 보고서 §8 재현 코드; 근거 원리 https://www.cs.umd.edu/~hollings/cs818z/s99/papers/feitelson.pdf ; https://dants.github.io/papers/Pred07TPDS.pdf | 독립 축소 시험 실행, 실제 판 비용/OTIF 미검증 |

**최종 판정:** 예약 보장형 백필은 기존 배차 점수의 대체 목적함수가 아니라, 이미 약속한 미래 실행 기회를 보존하는 **실현가능성 관문**으로 연구할 가치가 있다. 선두 한 건만 보호하는 EASY는 여러 상류 약속에 대한 계약을 보장하지 못한다. 모든 이미 확정된 상류 약속을 보호하는 달력이 질문에 더 직접 부합하지만, 예측오차·과예약·법적/물리적 제약 때문에 실패할 수 있다. 본 연구에서 실제 판 채택 증거는 not found. §9의 29대 동일 시드 비교에서 기존 비용·OTIF 계약과 신규 막힘/위반 조건을 동시에 만족하는 경우에만 채택할 수 있다.
