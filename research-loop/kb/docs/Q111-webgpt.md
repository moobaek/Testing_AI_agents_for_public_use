---
id: Q111-webgpt
question_id: Q111
domain: logistics
source: webgpt
title: 공용 차량 물류 시뮬레이션의 교착 · 우선순위 기아 탐지와 예방
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q111 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q111 연구 보고서 — 공유 트럭·도크 물류에서 교착, 활락, 우선순위 기아의 검출·예방과 신규 차단 작지 판정

조사일: 2026-11-28. 범위: 다공장 자동차 인바운드 물류의 유한 기간 이산사건 시뮬레이션. 일반 웹 검색으로 원 논문, 저자 공개본, 공식 소프트웨어 문서 및 공개 벤치마크를 대조했다. 딥리서치는 사용하지 않았다.

## 0. 결론 및 연구의 판정 범위

**권고: 단일 무진행 시간 임계값을 사용하지 말고, (1) 자원 할당·해제 의존 그래프와 자원 수량 검사, (2) 의미 있는 진전의 반복 실패 검사, (3) 실제 배차 가능 기회 대비 우선순위에 의한 추월 계수, (4) 주문별 기준판 대응 및 종료 시 검열을 분리하라.** 이를 기존 배차 점수의 외부 안전 계층으로 먼저 계측하고, 검증 후 예약·진입 제한과 공정성 제약을 도입한다. 이는 본 연구의 설계 권고이며 TAKT에서 이미 검증됐다는 뜻이 아니다. 이론적 근거: Coffman et al. (1971), https://doi.org/10.1145/356586.356588 ; Holt (1972), https://doi.org/10.1145/356603.356607 ; Lamport (1994), https://lamport.org/pubs/lamport-actions.pdf ; SPIN 공식 문서 https://spinroot.com/spin/Man/progress.html .

- **확립된 결과:** 정해진 자원 모델에서 교착의 존재 여부는 대기 관계 및 환원 가능성으로 분석할 수 있다. 교착 없음과 개별 작지의 언젠가 서비스됨은 다른 성질이다. 약한 공정성과 강한 공정성의 차이를 명시해야 한다. https://doi.org/10.1145/356603.356607 ; https://lamport.org/pubs/lamport-actions.pdf
- **공학적 관행의 사례:** 도로 교통의 정지 시간 경보, 차량 통행 구역 예약, 우선순위 큐, 생산라인의 결품·막힘 상태 계측이 존재한다. 이들 중 시간 경보만으로 영구 교착을 입증할 수 없다. https://eclipse.dev/sumo/docs/Simulation/Why_Vehicles_are_teleporting.html ; https://opentcs.org/docs/6/user/opentcs-users-guide.html ; https://simpy.readthedocs.io/en/latest/topical_guides/resources.html ; https://link.springer.com/article/10.1007/s12159-015-0127-2
- **조건부/논쟁적:** 가장 많은 상태를 허용하는 제어기가 가장 높은 처리량이나 최저 비용을 낸다는 주장은 일반화할 수 없다. Petri net의 비교 모의실험에서도 시간 성능과 논리적 허용성이 일치하지 않았다. https://doi.org/10.1155/2015/537893
- **not found:** 질문에 열거된 BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg를 동시에 포괄하고, 공유 차량·도크 점유, 의존관계, 작지별 기회 및 차단 정답 라벨까지 공개하는 데이터셋; 해당 자동차 공장 네트워크에 직접 보정 가능한 교착 시간, 우선순위 기아 횟수, aging 계수의 실측 범위. 따라서 이 보고서는 수치를 임의로 추정하지 않는다.

### 0.1 내부 전제와 공개 근거의 분리

질문 및 프로젝트 브리프에서 제공한 설정: 1틱 = 30초, 한 판 약 8.6일, Leipzig의 한 판 24,780틱, 트럭과 도크 공유, 각 공장은 작업 지시(작지) 및 부품 재고를 보유하고 배치 생산은 필요한 부품 모두가 확보되어야 시작한다. 정책 비교는 같은 시드의 짝 비교. 기존 정지 비용은 결품 때문에 생산을 시작할 수 없는 틱에, 지각 비용은 작지 완료 시에만 부과한다. 종료 시 미완료 작지의 지각 비용이 0인 결함 의심이 있으며, 판정 계약에는 신규 차단 작지가 없어야 한다는 조건이 있다. 이것들은 내부 제공 정보로서 외부 공장 측정값이 아니다. 근거: 사용자 Q111 문맥 및 프로젝트 00-PROJECT-BRIEF.md(2026-11-28; 공개 URL not found). 공개 저장소에 내부 브리프의 상세 원문이나 별도 파일은 복제하지 않는다.

가정: 실제 도로는 링크별 소요시간을 추상화했을 수 있다. 차량·도크·야드·완충공간 중 엔진이 실제로 표현하는 자원만 그래프에 넣는다. 차량 호환성, 운전자 휴식, 예약 해제, 수요 도착은 모델에 구현된 규칙으로 취급한다. 아래에서 도크가 다른 자원을 기다리며 점유될 수 있다는 설명은 가능한 테스트 모형이지 현재 엔진이 반드시 그렇게 동작한다는 진술이 아니다. 코드 및 이벤트 로그의 실제 구현은 이 조사에서 실행·검증하지 않았다.

## 1. (a) 관측 대상, 의사결정 시점 및 운영 정의

### 1.1 용어와 상태를 분리한다

Coffman, Elphick, Shoshani (1971), “System Deadlocks”, ACM Computing Surveys 3(2), 67–78의 교착 모델과 Oracle의 동시성 공식 튜토리얼을 물류에 대응시킨다. 제조라인의 결품/출구 막힘 용어는 Roser et al.의 정의를 따른다. https://doi.org/10.1145/356586.356588 ; https://docs.oracle.com/javase/tutorial/essential/concurrency/starvelive.html ; https://doi.org/10.1007/s12159-015-0127-2

| 상태 | TAKT에서의 운영 정의(제안) | 관측되는 예 | 구별해야 할 상태 |
|---|---|---|---|
| DEADLOCK_CONFIRMED (교착) | 미완료 의무가 있는 집합 안에서 모든 허용 해제 경로가 닫혀, 모델이 허용하는 정상 전이만으로 해당 진전을 만들 수 없음이 증명됨 | 도크를 점유한 작업이 차량을 기다리고, 그 차량은 해당 도크 해제를 기다리며 대체 수단도 없음 | 유한한 도크 대기, 미래 휴식 종료 |
| DEADLOCK_SUSPECT | 대기 순환 또는 환원 실패가 있으나 외부 도착·대체 자원·해제 이벤트의 가능성을 배제 못함 | 복수 도크 중 다른 도크의 해제 시각 불명 | 확정 교착 |
| LIVELOCK_SUSPECT (활락/라이브락) | 허용된 행동이 반복되나 대상 작업의 유효한 마일스톤이 전진하지 않음 | 서로 양보하며 재배차·재예약·취소를 반복 | 단순 이동, 실제 하역, 정상 재계획 |
| PRIORITY_STARVATION_SUSPECT (우선순위 기아) | 물리적으로 실행 가능한 기회가 반복되는데 경쟁 작업에 자원이 배정되고 대상 작업은 진전하지 않음 | 조립공장 긴급 주문만 계속 선택되어 상류 보충이 배제됨 | 재고 없음·호환 차량 없음·수용 공간 없음 |
| MATERIAL_STARVED (결품 대기) | 생산할 수요와 가동 가능 라인이 있으나 필요한 부품이 부족함 | 조립 부품 A는 있으나 B가 없음 | 우선순위 기아와 동일하지 않음 |
| OUTPUT_BLOCKED (출구 막힘) | 가공/하역 완료품을 내보낼 공간 또는 후속 서비스가 없어 자원을 놓지 못함 | 야드 가득 참 | 원재료 결품 |
| RESOURCE_WAIT (정상 자원 대기) | 지금은 필요한 자원이 없지만 정상 해제 경로 또는 대체 후보가 존재함 | 예정된 하역 종료 대기 | 영구 교착 |
| SLOW_PROGRESS (느린 진전) | 유효한 물류·생산 진전이 발생하거나 정상 처리 중이며, 소요시간이 사전 설정한 조건부 기준보다 큼 | 장거리 운송, 합법적 휴식 포함 여행 | 무진행 자체 |
| POLICY_WAIT (정책 대기) | 물리적으로 가능하지만 정책이 의도적으로 보류하며 정상 해제 조건이 설명됨 | 안전예약, 공정성 예약, 밀크런 출발 조건 | 단순 결품, 또는 영구 무서비스 |
| UNKNOWN / CENSORED | 정보 부족 또는 관측 종료로 결론을 낼 수 없음 | 종료 때 미완료, 미래 도착 미확정 | 완료 및 교착으로 간주하지 않음 |

표의 라벨은 본 연구의 인터페이스 제안이다. 동일 작지에 여러 원인 플래그가 겹칠 수 있으므로 원인과 증상은 독립 필드로 보관한다. 예를 들어 상류 우선순위 기아가 조립 결품을 유발할 수 있다. 생산에서 blocking/starving의 방향성 근거: https://link.springer.com/article/10.1007/s12159-015-0127-2 . 동시성의 생존성(liveness) 근거: https://lamport.org/pubs/lamport-actions.pdf .

### 1.2 정보 집합과 시간

의사결정 시각을 정수 틱 $t$로 하고 상태 $x_t$, 이미 공개된 외생 사건과 확정 예약을 포함하는 정보 집합을 $\mathcal I_t$로 둔다. 의사결정 $a_t=\pi(\mathcal I_t)$는 이 시점까지 알려진 정보만 사용한다. 엔진이 내부적으로 보유한 미래 RNG 결과, 실제 미래 도착 시각, 비교 팔의 미래 상태는 정책 입력으로 쓰지 않는다. 사후 정답 판정에는 전체 기록을 쓸 수 있지만 정책과 분리한다. 온라인 작업 도착 모델의 근거: Ma et al. (2017), https://jiaoyangli.me/files/2017-AAMAS.pdf . 이하 식은 TAKT용 운영 정의다.

| 필요한 상태·이벤트 | 기록값 및 단위 |
|---|---|
| 작지 | 고정 ID, 공장, 품목/제품, release tick $r_i$, due tick $d_i$, 요청 수량 $q_i$ [개], 잔량, 완료 tick $C_i$ 또는 null |
| 재고 | 공장×품목별 실재고와 예약량 [개], 유효 배치 BOM 요구량 [개], 확정 입고와 출고 |
| 차량 | 차량 ID, 위치, 적재·잔여 용량 [개 또는 kg 등 엔진 단위], 운송 단계, 보유 자원, 예정 도착/해제 틱, 운전·휴식 제약 |
| 도크/야드 | 자원 ID 및 자원 종류, 용량 [슬롯], 점유자, 큐, 예약창과 만료, 호환성 |
| 후보 배차 | 비교에 실제로 들어온 후보뿐 아니라 정책 점수와 무관하게 물리·법적으로 가능했던 후보, 누락·탈락 사유, 안전성 판정, 선택 ID, 우선순위 |
| 의미 있는 진전 | 실제 상차/하차, 재고 입고, 필요한 부품 부족량의 해소, 생산 배치의 시작/완료, 작지의 실질 완료 및 자원 해제 |
| 원인·증거 | blocked_on 자원/전이 ID, 의존 집합, AND/OR 조건, 최초 차단 틱, 마지막 유효 진전 틱, 예정된 독립 해제 사건, 상태 해시 및 버전 |

가능 집합을 두 층으로 분리한다. $F_i(t)$는 점수·우선순위와 독립적으로 물리적·법적으로 가능하고 즉시 실행할 수 있는 행동 집합이다. $S_i(t)\subseteq F_i(t)$는 교착 예방·예약 등 안전 제약까지 통과한 집합이다. $E_i(t)=1[|F_i(t)|>0]$, $E_i^{safe}(t)=1[|S_i(t)|>0]$. 우선순위 기아의 주 지표는 $E_i^{safe}$를 사용하되 안전 필터에 장기간 걸리는 현상도 별도 집계한다. 후보 생성기가 상위 N개만 제시하거나 불리한 공장을 사전에 제외하면 기회를 0으로 숨길 수 있으므로, 감사 시에는 생성기 밖의 가능 후보도 열거한다. 공정성의 enabled 개념 근거: https://lamport.org/pubs/lamport-actions.pdf .

### 1.3 단계의 유효 진전과 최초 차단

작지의 각 단계 $k$에 도달·완료 이벤트를 둔다. 예: 요청 생성 → 적합 자원 할당 → 상차 → 운송 → 하차/입고 → 생산 소비 가능 → 생산/작지 완료. 실제로 존재하는 단계만 적용한다. 운송 거리 감소와 서비스 남은 시간 감소는 정상 진행의 보조 지표이되, 단순 재예약·배차 시도는 최종 진전으로 세지 않는다.

$P_i(t)$를 실제 완료·납품 등 취소로 역전되지 않는 마일스톤을 기록한 벡터(개수 및 완료 이벤트)로 두고, 공장 $p$의 품목 $j$ 부족량을 다음처럼 기록한다.

$$
D_{pj}(t)=\max(0,b_{pj}(t)-I^{usable}_{pj}(t)).
$$

$b_{pj}$는 다음 실행 가능한 배치 요구량, $I^{usable}_{pj}$는 해당 배치에 실제 사용 가능한 재고 [개]. 여러 부품이 필요한 조립에서는 $D_{pj}=0$이 모든 필수 $j$에 대해 성립해야 자재 게이트를 통과한다. 예약 재고를 빼는 규칙을 명시하여 이중 배분을 피한다. 하나의 부품이 감소해도 전체 배치가 아직 시작할 수 없을 수 있으므로 부족량 개선과 주문 단계 완료를 따로 기록한다. 프로젝트는 재고를 품목별 총량으로 관리한다는 내부 전제가 있으므로 특정 트럭의 물량을 특정 작지에 연결할 때 물리적 로트 추적이라고 주장하지 않고 결정론적인 수량 배분/귀속임을 표시한다(내부 URL not found). 제조 단계/버퍼 관측의 외부 근거: https://doi.org/10.1007/s12159-015-0127-2 .

차단 에피소드 시작 시각 $b_i$는 수요가 유효하고 다음 단계가 필요하지만 필요한 전이를 실제로 할 수 없는 첫 틱 또는 명시적으로 실행 가능함에도 보류된 첫 기회로 한다. 두 종류를 섞지 말고 physical_block_start와 policy_wait_start로 별도 기록한다. 차단 조건이 해소되면 에피소드를 닫고, 다시 발생하면 새 에피소드를 만든다. 열린 에피소드 길이는 $t-b_i$ [틱]이고 사건 종료 때 우측 검열 표시를 붙인다. 30을 곱하면 초가 된다. 단일 스냅샷의 no-progress를 교착으로 부르지 않는다.

## 2. (b) 표준 검출 및 예방 방법

### 2.1 자원 할당 그래프, 대기 그래프와 다중 용량

**확립:** Coffman 등의 네 필요조건(상호배제, 점유하면서 대기, 비선점, 순환대기)을 확인한다. 단일 인스턴스·고정된 필수 요청·독립 해제가 없는 자원 모델에서는 순환이 교착 증거가 된다. 복수 인스턴스와 OR 대체 경로가 있으면 단순 순환은 충분하지 않다. Holt의 자원 그래프 이론은 재사용 자원과 소모성 자원을 구분한다. 원문: https://uobdv.github.io/Design-Verification/Supplementary/System_Deadlocks-Four_necessary_and_sufficient_conditions_for_deadlock.pdf ; https://turing.cs.hbg.psu.edu/comp512.papers/Holt-72.pdf .

자원 할당 그래프 $G_R=(V_P\cup V_R,E)$에서 $P_i\to R_j$는 작업 $i$가 자원 $j$를 요구, $R_j\to P_k$는 $k$가 그 자원 단위를 점유함을 표시한다. 대기 그래프 $G_W$는 $P_i\to P_k$를 이용해 실제 해제가 필요한 점유자를 연결한다. 단일 슬롯 그래프의 순환 검사는 DFS 또는 SCC로 한다. 복수 슬롯인 도크, 여러 호환 차량이 있는 경우 집합 또는 수량으로 표현한다. 물류 자원 예:

| 객체 | 올바른 모델 표현 | 주의 |
|---|---|---|
| 트럭, 도크, 야드 슬롯 | 재사용 자원, 용량 정수 및 호환성 | 서로 대체 불가능한 트럭을 단일 풀로 잘못 합치지 않음 |
| 부품 재고 | 소모성 수량·생산/입고 전이 | 사용하면 자동 해제되는 차량처럼 환원하지 않음 |
| 운전 가능 시간·휴식 | 시간 제약/유한 해제 이벤트 | 휴식 종료를 기다리는 차량을 영구 교착으로 판정하지 않음 |
| 차량 도착/하역 완료 | 예정 전이와 전제조건 | 이벤트가 큐에 존재해도 실제 실행 가능한지 검사 |
| 예약 | 실행을 막는 권한 또는 잠금으로 별도 계측 | 실제 차량·도크 점유와 중복 집계 금지 |

**수량 환원 검사:** 자원 유형 수 $m$, 진행 주체 수 $n$이라 하고 $K_j$는 재사용 자원 총용량, $A_{ij}$는 현재 점유량, $R_{ij}$는 현재 요청량(모두 단위 수), $V_j=K_j-\sum_i A_{ij}$는 잔여량이다. 현재 요청을 만족하면 정상 완료 후 점유 자원을 반환할 수 있다는 폐쇄형 모델을 전제로 다음 반복을 수행한다.

$$
W\gets V,\qquad
R_{i\cdot}\le W \Rightarrow W\gets W+A_{i\cdot},\quad i\text{를 환원 처리}.
$$

비교는 원소별이다. 남은 점유 주체가 환원 불가하면 교착 코어 후보이며, 그 코어를 기다리는 비점유 작지는 피해자로 표시한다. 환원은 가상의 가능 순서이지 실제 실행 순서를 변경하는 동작이 아니다. Holt (1972), §12 Algorithm 3은 wait count와 정렬된 요청 목록을 써서 $O(mn)$의 환원 검사를 제시했다. 단순 반복 구현은 최악 $O(mn^2)$가 될 수 있다. https://turing.cs.hbg.psu.edu/comp512.papers/Holt-72.pdf .

**실패하는 단순 판정의 예(합성):** 도크 D의 용량 2, 차량 V의 용량 1. 작업 A가 V를 보유하며 D 한 슬롯을 요청한다. B가 D 한 슬롯을 보유하며 V를 요청한다. 나머지 D 슬롯을 C가 보유하고 있으나 현재 요청 0이며 5틱 뒤 독립 하역 완료로 풀린다. 그래프에는 A↔B처럼 보이는 순환이 있지만 C를 먼저 환원하면 D의 여유가 1이 되고 A→B 순서가 존재한다. 이때 영구 교착 판정은 틀리다. C가 없고 D 용량이 1이며 A와 B에 해제·대체 경로가 없으면 교착이다. 근거: 위 Holt 모델의 직접 구성 예이며 현장 사례가 아니다.

다중 호환성에 대해 OR 후보 중 하나만 충족하면 되는 요청과, 모든 자원이 필요한 AND 요청을 구분한다. 단일 슬롯 SCC 후보를 찾은 다음 OR 대체 가능성, 용량, 독립 해제 전이를 검토한다. 일반적인 이질적 자원과 BOM 생산을 단순 환원식으로 처리하면 정확성 보장이 없다. 작은 부분망의 허용 전이 도달성 검사 또는 보수적 UNKNOWN이 필요하다. 참고: Holt §8–13, https://doi.org/10.1145/356603.356607 .

### 2.2 시간 의존성과 유한 관측: 신규 차단과 느린 주문

다음 상태에 도달할 수 있는 전이를 $T_i(x_t)$, 정상 해제 이벤트의 집합을 $L_t$라고 하자. 각 이벤트 $e\in L_t$의 실행 조건과 예정 시각을 검사한다. 독립적으로 진행하는 정상 하역 종료·차량 휴식 종료가 현재 코어를 풀 수 있으면 확정 교착을 해제한다. 반대로 도크 해제 이벤트가 차량 도착에 조건부인데 그 차량이 같은 도크에 막혀 있다면 해제 이벤트가 있다고 해서 교착을 배제할 수 없다. 전체 엔진에 미래 사건이 있더라도 그 사건이 코어의 진행과 무관하면 국소 교착일 수 있다. Holt의 영구 차단 개념을 시간 전이 모델에 적용한 설계 제안이다. https://turing.cs.hbg.psu.edu/comp512.papers/Holt-72.pdf .

두 조건을 명확히 구분한다.

$$
\operatorname{ReachProgress}_i(x_t)=\exists x'\in\operatorname{Reach}_{legal}(x_t): P_i(x')>P_i(x_t).
$$

$>$는 해당 작지의 진전 벡터에 정의된 최소 한 개의 실질 마일스톤 증가를 의미한다. 완전하고 유한한 전이 모델에서 이 명제가 거짓이면 그 진전은 정상 행동으로 불가능하다. 다만 불가능성의 원인이 순환 자원점유가 아니라 영구 공급 중단·라우팅 불능일 수도 있어 원인 분류를 별도로 한다. 유한 탐색 깊이에서 경로를 찾지 못한 것은 증명이 아니며 UNKNOWN이다. 향후 외부 도착을 무제한으로 고려하면 정확한 판정은 모델링 가정에 좌우된다.

사전 정한 조건(노선, 공장, 주문 종류, 시간대, 휴식, 도크 상태, 배치 단계) $z$별 기준판의 정상 에피소드 길이 분포를 $F_{0,k}(w\mid z)$라 두고 조건부 분위수 $\theta_k(z)=F^{-1}_{0,k}(1-\alpha\mid z)$를 경보 임계값으로 활용할 수 있다. $w,\theta$는 틱, $\alpha$는 허용 초과율(미리 지정할 무차원 값)이다. 임계값은 훈련 시드의 정상 사례만으로 고정하며 장기 미완료의 검열을 버리고 계산하면 편향될 수 있다. 표본이 희박하면 통합 계층 또는 UNKNOWN으로 표시한다. 해당 식은 **제안된 진단 방식**이지 공장 실측 보편 임계값이 아니다. 유사한 구현 관행은 SUMO 공식 문서의 정지 시간 경보이며, SUMO의 값 자체는 이전하지 않는다. https://eclipse.dev/sumo/docs/Simulation/Why_Vehicles_are_teleporting.html .

운영 결론: 이제 막 차단된 작지는 차단 원인 전이가 닫힌 첫 틱에 표시한다. 아직 오래 기다리지 않아도 구조상 교착일 수 있다. 반대로 느린 작지는 처리 중이거나 예정된 합법적 해제 경로가 있고 경보 한계만 넘긴 경우다. 둘을 단일 지연 시간으로 판단하지 않는다.

### 2.3 활락: 반복하는 상태와 진행하지 않는 의무

Oracle의 설명은 활락에서 주체들이 서로 대응하면서 활동은 계속하되 목적을 이루지 못한다는 점을 구분한다. https://docs.oracle.com/javase/tutorial/essential/concurrency/starvelive.html . SPIN의 progress label은 무한 실행에서 의미 있는 진전 상태를 계속 방문하는지 검사하고 non-progress cycle을 찾는다. https://spinroot.com/spin/Man/progress.html .

정형 검증에서 관심 작업이 영원히 미완료로 남는 경로에 대해 $\Diamond\Box(\neg progress_i\land pending_i)$와 같은 속성을 검사한다. $\Diamond$는 언젠가, $\Box$는 항상이다. 활락과 단순 정지를 구별하기 위해 실제 비정체 전이(재시도, 재배차 등)가 반복된다는 조건을 별도로 요구한다. 일반 finite trace에는 무한 반복의 확정 증거가 없으므로 경보와 증명을 구분한다.

온라인 검출 제안: 각 활성 의무 집합 $U$에 대해 다음의 상태 서명을 만든다.

$$
h_U(t)=hash(\text{위치, 보유/요청 자원, 예약, 잔량, 의무, 정책 내부 상태, 관련 타이머}).
$$

시간 자체의 증가 때문에 동일 서명이 절대 나오지 않는 문제를 피하되, 남은 휴식·다음 외생 해제·재시도 횟수 등 전이에 영향을 주는 상태를 제거해서는 안 된다. 해시 같음은 원 상태 비교로 확인한다. 두 시점 $t_1<t_2$에서 같은 관심 집합 서명이 반복되고 그 사이 정상적인 완료/입고/필요 부품 확보 등의 유효 진전이 없으며 재예약·취소·실행된 행동 수가 양수이면 LIVELOCK_SUSPECT로 표시한다. 미래 해제가 없는 결정론적 완전 상태가 반복되면 주기 증거가 될 수 있다. 난수·미래 외생 사건 또는 생략한 상태가 있으면 증명으로 승격하지 않는다. 사전에 정한 관측창 및 반복 횟수의 현장 보정값: not found.

예방 권고: 예약 소유자를 한 명으로 고정, 결정론적 tie-break(작지 ID 등), 이미 상차된 작업을 우선 완료시키는 commitment, 되돌림 시 합법적으로 해제할 자원과 장소를 명시, 비용 차이가 작다는 이유의 왕복 재계획 억제, 반복 실패 시 중앙 안전 조정으로 이관. 랜덤 backoff나 cooldown은 휴리스틱일 뿐 일반적인 활락·기아 제거의 증명은 아니다. 설계 근거: progress와 fairness 검증 https://spinroot.com/spin/Man/progress.html ; https://lamport.org/pubs/lamport-actions.pdf ; 예약의 실제 적용 사례 https://opentcs.org/docs/6/user/opentcs-users-guide.html .

### 2.4 우선순위 기아: 실제 서비스 기회와 대기 나이

Lamport, Leslie (1994), “The Temporal Logic of Actions”, ACM Transactions on Programming Languages and Systems 16(3), 872–923. 저자 원문 §5.3 식 (17),(18): https://lamport.org/pubs/lamport-actions.pdf ; https://doi.org/10.1145/177492.177726 .

약한 공정성(WF)은 어떤 전이가 계속 가능하면 언젠가 실행됨을, 강한 공정성(SF)은 전이가 무한히 자주 가능하면 결국 계속 실행됨을 요구하는 성질이다. 해당 작지가 일회성 완료를 하면 더 이상 enabled가 아니므로 아래 식과 모순되지 않는다.

$$
WF_i = \Box\Diamond execute_i\ \lor\ \Box\Diamond\neg enabled_i,
$$

$$
SF_i = \Box\Diamond execute_i\ \lor\ \Diamond\Box\neg enabled_i.
$$

공유 도크나 트럭의 가용성이 순간적으로 발생하는 경우 약한 공정성만으로 특정 대기 작업의 서비스가 보장되지 않을 수 있다. 따라서 시계상의 대기 시간만이 아니라 의사결정 기회를 계측한다. https://lamport.org/pubs/lamport-actions.pdf .

다음 식은 프로젝트 전용 제안이다. $\mathcal D$는 자원 배정이 실제로 이루어지는 개별 의사결정 이벤트(동일 틱 내 순서 포함), $\delta$는 그 이벤트, $s_i(\delta)\in\{0,1\}$는 대상 작지가 해당 서비스 기회를 받은 여부다. $g_i(\delta)=1$은 그 이벤트에서 같은 병목 자원을 다른 경쟁 작지에 실제 배정했으며 대상도 안전·물리적으로 실행 가능했음을 뜻한다. 독립된 차량이나 자원을 쓰는 선택은 대상의 추월로 세지 않는다.

$$
O_i(t)=\sum_{\delta\le t} E_i^{safe}(\delta),\qquad
B_i(t)=\sum_{\delta\le t} E_i^{safe}(\delta)g_i(\delta)(1-s_i(\delta)).
$$

$O_i$는 평가된 가능 배정 기회 수, $B_i$는 경쟁 배정에 의한 우회/추월 기회 수이다. 다중 자원 배정은 이벤트를 분리하되 한 작지의 같은 경쟁 기회를 중복 세지 않는다. 마지막 유효 서비스 이후의 연속 추월 계수 $b_i^{run}$도 별도 보관하고 진짜 서비스가 이뤄졌을 때만 초기화한다. 기아 경보는 연속 추월과 대기 시간, 경쟁 작업의 실질 진전을 함께 사용한다. 추월이 원인인지 안전제약이 원인인지 결정 로그에 남긴다. 현재 정책이 자의적으로 계산하는 후보 목록을 enabled의 정의로 쓰지 않는다. 기아와 단순 대기의 개념 근거: https://docs.oracle.com/javase/tutorial/essential/concurrency/starvelive.html ; openTCS 구버전의 공정성 제한 https://opentcs.org/docs/4/user/opentcs-users-guide.html (서로 다른 크기의 자원 묶음 요청에서 작은 요청에 밀릴 수 있음을 명시).

**예방 1 — aging(시간/기회에 따른 우선순위 승격).** 기준 점수가 클수록 우선인 경우, 정규화한 점수 $u_i(t)$에 아래와 같이 보정한다.

$$
u_i^{aged}(t)=u_i(t)+\beta\,a_i(t),
$$

$$
a_i(t)=\sum_{\delta\le t} E_i^{safe}(\delta)(1-s_i(\delta))
$$

여기서 $a_i$는 마지막 유효 서비스 이후 기회 수(합은 해당 에피소드에 한정), $\beta$는 점수/기회. 시간을 사용하면 $a_i$는 틱, $\beta$는 점수/틱이다. 프로젝트는 서로 다른 점수의 단위를 정규화하거나 같은 단위로 변환해야 한다. 고정된 보상 점수 범위가 없거나 aging을 상한에서 잘라 버리면 이 식만으로 무기아를 보장하지 않는다. 모든 대기 작업의 aging이 같이 증가할 수도 있어 단독 점수 가산이 충분조건은 아니다. 이 식은 본 연구의 후보 정책이다. 직접 이전 가능한 $\beta$ 실측 범위: not found. 이론적 목적 근거: https://lamport.org/pubs/lamport-actions.pdf .

**예방 2 — 유한 추월 한계와 단계별 서비스 보장.** 기준 점수보다 높은 우선순위의 보호 계층을 만들고, 사전 등록한 추월 한계 $K$에 도달한 안전한 작업의 다음 서비스 기회에서는 가장 오래 보호된 작업을 먼저 처리한다. 동점은 고정 ID 순서로 푼다. 작업이 복수 자원 묶음을 요구할 경우, 모든 자원이 동시에 비지 않는 문제가 생기므로 예약 또는 작은 요청의 일시 진입 제한으로 큰 묶음의 자원 해제를 모은다. 서로 경쟁하는 유한한 보호 작업 수, 각각의 서비스 상한, 반복 가능한 실행 기회, 외생 공급/법적 제약에 의한 무기한 중단 없음이 필요하다. 이 조건에서 FIFO 보호 큐는 무한 추월을 막는 방향으로 검증할 수 있다. 그러나 임의의 네트워크에서 $K$만 정하면 절대 지연 상한이 성립한다는 근거는 없다.

예를 들어 독립적으로 완료되는 단일 공유 자원, 보호 작업이 진입할 때 앞에 $n_0$개 존재, 신규 작업은 추월 불가, 각 서비스 및 해제에 최대 $s_{\max}$틱, 현재 서비스의 잔여 최대 $s_{\max}$틱이라면 보호 큐 진입 후 서비스 시작은 $(n_0+1)s_{\max}$틱 이내라는 보수적 상한을 직접 얻는다. 이것은 가정에 따른 산술적 유도이고 실측값이 아니다. 멀티도크·차량 조합·휴식·재고 의존이 있으면 그 가정을 재검증한다. 공정성 이론 및 실제 스케줄러의 한계 근거: https://lamport.org/pubs/lamport-actions.pdf ; https://opentcs.org/docs/4/user/opentcs-users-guide.html .

**예방 3 — 단계/공장별 예약.** 보호 대상을 상류와 조립 사이의 고정 우선순위가 아니라 실측 가능한 부족량·기회·잔량으로 정의하고, 장기 미서비스 단계가 다음 안전한 서비스 기회를 얻도록 한다. 총 서비스량만으로 공정성을 판정하지 않는다. 가령 서로 다른 이동거리를 가진 공장에는 단순 배송 횟수 대신 적합 차량의 서비스 시간, 공장별 실제 요구량 대비 배송, 개별 작지의 기회와 대기를 같이 기록한다. 높은 조립 우선순위로 상류 부품 생산이 고갈될 수 있는지 포함해 검증한다. 정량적 공장별 최소 점유율의 검증된 공통값: not found. 공정성 근거: https://lamport.org/pubs/lamport-actions.pdf .

### 2.5 교착 예방: 자원 순서, 안전 상태, 입구/출구 예약

Coffman et al. (1971)과 Holt (1972)의 구분을 적용한다. 예방은 교착의 필요조건 중 하나를 구조상 제거하며, 회피는 배정 후보의 후속 안전성을 점검한다. 검출 후 복구는 이미 교착이 생긴 상태에서 안전한 해제·재배차·취소를 한다. https://doi.org/10.1145/356586.356588 ; https://doi.org/10.1145/356603.356607 .

| 방법 | 구현 제안 | 한계/보장 범위 |
|---|---|---|
| 전역 자원 순서 | 비교 가능한 자원에 순서를 부여하고 이미 점유한 것보다 낮은 순서의 자원 요청 금지 | 모든 점유·요청이 순서를 따르면 순환대기 방지. 실제 도로 노선·생산 흐름에 맞지 않을 수 있음 |
| 묶음 원자 할당 | 트럭과 필요한 즉시 도크/출구 슬롯을 모두 얻거나 아무것도 점유하지 않음 | 점유 대기를 줄이나 먼 거리 운송 중 과도한 도크 예약을 피해야 함 |
| 예약/진입 안전검사 | 접근 통로 진입 또는 상차 전에 하역/대피 경로의 가용성을 확인 | 예약 소유자·만료·취소가 실제 물리적 점유와 일치해야 함 |
| 안전 상태 검사(은행가 방식) | 후보 할당 후 잔여 요구량을 환원하여 완료 순서가 존재하는지 확인 | 최대 요구량과 반환 가정이 맞는 재사용 자원에 한함 |
| 회복 | 가능한 예약 취소, 우회·대피, 합법적 하차/차량 전환 | 물리 불가능한 순간 이동, 운전 법규 위반, 적재물 삭제 금지 |

은행가 방식에서 최대 요구량 $M_{ij}$ [슬롯/대], 잔여 요구량 $N_{ij}=M_{ij}-A_{ij}$를 둔다. 후보 요청 $q_{ij}$가 현재 잔여량과 최대 요구량 범위 안에서 가능하면 가상으로 $V'=V-q_i$, $A'_i=A_i+q_i$, $N'_i=N_i-q_i$로 바꾼 뒤, $N'_{k\cdot}\le W$인 작업을 골라 $W\gets W+A'_{k\cdot}$로 환원한다. 전부 환원 가능한 순서가 있으면 안전 상태로 인정한다. Unsafe는 미래의 교착 가능성이 있다는 뜻이지 현재 교착이라는 뜻이 아니다. 예약이 불확실하고 수요가 계속 들어오거나 부품이 소모되는 공정에서는 최대 claim을 선언한 작은 작업 구간에만 적용한다. Holt §13, https://turing.cs.hbg.psu.edu/comp512.papers/Holt-72.pdf .

openTCS 개발자 공식 사용자 가이드 6.x의 구역 제어는 단일 차량 전용 구역과 동일 방향 전용 구역을 제공하며 다수 자원을 집합으로 검사한다. 도크 입구·야드의 좁은 통로 및 대피 지점과 실제 공유 자원에 한정해 적용할 수 있다. 4.x 문서는 큰 묶음 요청이 계속 작은 요청에 밀릴 수 있음을 명시하므로 교착 방지와 기아 방지를 별도 계층으로 둔다. https://opentcs.org/docs/6/user/opentcs-users-guide.html ; https://opentcs.org/docs/4/user/opentcs-users-guide.html .

### 2.6 제조 Petri net과 도달성 검증

Tadao Murata (1989), “Petri nets: Properties, analysis and applications”, Proceedings of the IEEE 77(4), 541–580, https://doi.org/10.1109/5.24143 . J. Ezpeleta, J. M. Colom, J. Martínez (1995), “A Petri net based deadlock prevention policy for flexible manufacturing systems”, IEEE Transactions on Robotics and Automation 11(2), 173–184, https://doi.org/10.1109/70.370500 . 저자 서지: https://webdiis.unizar.es/~ezpeleta/doku.php?id=publicaciones ; 초록: https://www2.informatik.uni-hamburg.de/tgi/pnbib/e/ezpeleta_j7.html .

기본 모형을 $PN=(P,T,Pre,Post,M_0)$로 둔다. $P$는 장소, $T$는 전이, $Pre,Post$는 토큰 입력/출력 행렬 [토큰/전이], $M$은 현재 마킹 [토큰], $C=Post-Pre$는 접속 행렬이다.

$$
M\ge Pre_{\cdot,\tau}\ \Rightarrow\ \tau\text{ enabled},\qquad
M'=M+C_{\cdot,\tau}.
$$

자원 토큰 합과 다른 불변량은 $y^\top C=0 \Rightarrow y^\top M=y^\top M_0$으로 검증한다($y$는 장소별 가중치). 예를 들어 자유 도크 + 점유 도크 = 총 도크. 작업 완료·차량 점유·재고 소비를 별개의 장소·전이로 모델링한다. 사이펀 $S\subseteq P$는 $\!{}^{\bullet}S\subseteq S^{\bullet}$를 만족하는 집합, 즉 $S$에 토큰을 공급하는 모든 전이가 $S$에서 토큰을 소비하기도 한다. 따라서 비어 버린 사이펀은 외부 공급 전이를 모델에 추가하지 않는 한 다시 토큰을 얻지 못한다. 제어 장소를 통해 중요 사이펀의 마킹을 보존하는 접근은 특정 제조 자원 net 클래스에서 성립한다. 일반 제조 net에서는 사이펀 하나에 토큰을 남겨 둔다고 모든 종류의 교착·기아가 제거되는 것은 아니다. 근거: Ezpeleta et al. 위 원문 서지/초록 및 2015년 비교 연구 https://doi.org/10.1155/2015/537893 .

C.-C. Lee, J. T. Lin (1995), “Deadlock prediction and avoidance based on Petri nets for zone-control automated guided vehicle systems”, International Journal of Production Research 33(12), 3249–3265, https://doi.org/10.1080/00207549508904872 . 차량의 공유 통행 구역 및 버퍼를 교착 자원으로 보고 현재 및 예상 상태에 기반해 진입을 제어하는 연구다. 원 출판사 초록 확인, 상세 수치·전체 검증 조건은 not found(전문 확인 제한).

도달성 그래프는 소형 재현판에서 독립 oracle로 구축한다. 종료 가능한 모든 작업의 완료 상태를 목표로, 정상/통제 가능 전이만 열거하고 진행 불능 상태 및 무진행 순환을 판별한다. 환경이 일방적으로 고장·도착을 지연하는 경우 통제 가능한 전이와 불가능한 전이를 구분한다. 전체 도시 간 대형 판을 전수 열거하는 비용은 검증하지 못했다. 전수 탐색의 크기 문제 및 제어기 비교 근거: E. Abouel Nasr, A. M. El-Tamimi, A. Al-Ahmari, H. Kaid (2015), “Comparison and Evaluation of Deadlock Prevention Methods for Different Size Automated Manufacturing Systems”, Mathematical Problems in Engineering, Article 537893, https://doi.org/10.1155/2015/537893 .

### 2.7 MAPD(다중 에이전트 픽업·배송)와 안전 대피 지점

Hang Ma, Jiaoyang Li, T. K. Satish Kumar, Sven Koenig (2017), “Lifelong Multi-Agent Path Finding for Online Pickup and Delivery Tasks”, AAMAS, 837–845, 저자 PDF https://jiaoyangli.me/files/2017-AAMAS.pdf ; https://arxiv.org/abs/1705.10868 . 논문은 작업 도착이 온라인인 상황에 대해 Token Passing(TP) 및 Task Swaps(TPTS)를 제시한다.

논문의 well-formed 조건은 (i) 총 작업 수 유한, (ii) 작업을 수행하지 않을 때 정차할 수 있는 비작업 endpoint 수가 에이전트 수 이상, (iii) 임의의 두 endpoint를 다른 endpoint를 통과하지 않고 연결하는 경로의 존재이다. 이 조건에서 논문 알고리즘은 모든 작업이 완료되는 것을 보장한다. 작업이 무한히 도착하는 경우까지 모든 작업 완료를 보장한다는 뜻이 아니다. https://jiaoyangli.me/files/2017-AAMAS.pdf .

물류 적용 아이디어는 대피 공간, 공유 도크 입구를 영구 정차 장소로 쓰지 않기, 도크·차량 경로 예약 충돌 검사다. 다만 도시간 주행시간, 정차 휴식 규칙, 유한 재고·조립 BOM·도크 서비스, 이질적 차량을 가진 TAKT의 전역 최적 배차가 MAPD 정리로 보장되지는 않는다.

Jiaoyang Li, Andrew Tinka, Scott Kiesel, Joseph W. Durham, T. K. Satish Kumar, Sven Koenig (2021), “Lifelong Multi-Agent Path Finding in Large-Scale Warehouses”, Proceedings of the AAAI Conference on Artificial Intelligence 35(13), 11272–11281, https://doi.org/10.1609/aaai.v35i13.17344 . Rolling-Horizon Collision Resolution은 정해진 창 안의 경로 충돌을 해소하고 주기적으로 재계획한다. 창 밖의 충돌과 특정 작지 무기한 대기까지 자동으로 배제한다는 결론은 내리지 않는다.

## 3. (c) 발표된 수치와 이전 조건

아래 숫자는 원문에 기록된 사례·설정이지 우리 시스템의 표준 매개변수가 아니다. 현장 검출 민감도와 범용 임계값은 별도로 조사했으나 직접 대응 수치는 not found.

| 출처 / 결과 | 수치 및 단위 | 측정·실험 조건 | TAKT로의 이전성 |
|---|---|---|---|
| DLR/Eclipse SUMO 공식 gridlock 경보 | 속도 0.1 m/s 미만, 기본 대기 300초, 예약 정차는 제외. 300초는 우리 시간 단위로 10틱(산술 변환) | 교차로 앞 차량의 현미경 교통 모델, 초과 시 teleport 정책 | 정지 경보·사유 분리 아이디어만 이전; 트럭 운송·하역·휴식의 교착 기준으로 10틱 적용 금지. https://eclipse.dev/sumo/docs/Simulation/Why_Vehicles_are_teleporting.html |
| Roser, Lorentzen, Deuse (2015), Logistics Research 8:7 | 20개 초과 라인; 공정 10–30개, 사이클 2초–15분. 대략 1/3~2/3 재고율 사이에서는 병목 방향 판정을 유보하는 경험적 규칙 | 직렬 흐름·유한 버퍼를 관찰한 현장 연구 | 상태 분류와 방향 추적에 유용. 버퍼 비율을 교착 임계값으로 해석 금지. https://link.springer.com/article/10.1007/s12159-015-0127-2 |
| Ma et al. (2017), AAMAS 표 1 | 소형 21×35 격자, 10–50 에이전트, 0.2–10 작업/타임스텝 조건. 일부 실행에서 TPTS 평균 서비스시간은 TP보다 최대 약 42% 낮음 | 정해진 창고 지도, 온라인 픽업·배송, 원 논문의 작업 발생 조건 | 단위 격자 시간은 30초 틱과 다름. 자동차 물류의 비용 개선율로 사용 금지. https://jiaoyangli.me/files/2017-AAMAS.pdf |
| Ma et al. (2017), 그림 6–7 | 대형 81×81 격자, 100–500 에이전트, 1,000 작업, 50 작업/스텝. TP의 평균 서비스시간 284.24–463.25 스텝, 계산시간 90.83–6,121.06 ms/스텝(표의 양끝 범위) | 에이전트 수를 변화시킨 모의 창고; 계산시간은 해당 실행 환경에 한정 | 부하·스케일별 성능 시험 참고. 200 에이전트 수치는 그림 7의 538.22 ms와 본문 500 ms 미만 표현이 불일치하므로 표 수치를 우선하고 차이를 기록. https://jiaoyangli.me/files/2017-AAMAS.pdf |
| Li et al. (2021), AAAI | 최대 1,000 에이전트(지도 빈 셀의 38.9%)의 모의 창고 결과 | RHCR 및 여러 창 기반 solver 평가 | 통행 갈등 테스트 규모 사례. 공유 도크·자동차 공장 전체의 무기아 정리나 추천 차량 수 아님. https://doi.org/10.1609/aaai.v35i13.17344 |
| Abouel Nasr et al. (2015), Mathematical Problems in Engineering | 4개 제조 사례, 24 모의 시간 단위. 적용 방법에서 자원 가동률 50% 이하, 여러 자원 20% 미만 | MATLAB timed Petri net 비교 연구, 물리 시간 환산 및 TAKT 대응 없음 | 교착 예방과 경제성이 다른 평가 차원이라는 반례. https://doi.org/10.1155/2015/537893 |
| 공유 트럭·도크 교착 사건의 실제 평균/분산, 자동차 인바운드의 우선순위 기아 비율, 적정 경보 시간, 최대 추월 횟수, aging 계수 | not found | 위 다섯 자동차 지역과 동일 조건 및 라벨을 갖춘 공개 실측 자료 not found | 훈련판에서만 보정하고 홀드아웃에서 검증. 외부 수치 채택 금지 |

추가 주의: Roser 등의 방향 추적 규칙은 병목 위치 후보를 찾는 도구이지 영구 차단이나 priority starvation의 판정기가 아니다. Abouel Nasr 등의 수치는 특정 제어기와 시뮬레이션에 대한 비교이고 최대 허용성 대 처리량에 관한 일반 정리가 아니다. 위 두 논문의 상세 조건: https://link.springer.com/article/10.1007/s12159-015-0127-2 ; https://doi.org/10.1155/2015/537893 .

## 4. (d) 공개 데이터, 구현 및 이용 조건

| 자원 | 제공 범위와 사용 방법 | 접근·라이선스 및 제한 |
|---|---|---|
| Moving AI MAPF benchmark | 지도와 시작/목표 좌표, 창고 지도와 병목 통로. 에이전트를 늘리며 해결 가능성을 비교. https://movingai.com/benchmarks/mapf.html | 공개 다운로드. 페이지는 연구 인용을 요청함. 데이터 전체의 명시적 상업 재배포 라이선스는 not found; 실제 도크 예약/작지/재고 데이터 아님 |
| RHCR 연구 코드 | KIVA/SORTING 시나리오, 창 기반 경로 계획, 시드 옵션. https://github.com/Jiaoyang-Li/RHCR/blob/master/README.md | USC Research License: 교육·연구·비영리 용도의 사용·수정·배포가 조건부 허용, 상업 사용은 별도 허락. https://github.com/Jiaoyang-Li/RHCR/blob/master/license.md . MIT로 간주 금지 |
| openTCS | 차량·경로 자원·구역 예약 및 배차 구현 참고. https://github.com/openTCS/opentcs ; https://opentcs.org/docs/6/user/opentcs-users-guide.html | 저장소의 원 소스는 MIT, 원 자산·문서는 CC-BY-4.0 등 파일별 복수 라이선스. 저장소의 개별 REUSE.toml/고지 확인. 자체 교착·기아 보장으로 오해 금지 |
| Eclipse SUMO | 도로 정지, 혼잡 원인 및 gridlock 경보·교통 시나리오. https://eclipse.dev/sumo/docs/Simulation/Why_Vehicles_are_teleporting.html ; https://eclipse.dev/sumo/docs/Simulation/Output/Summary.html | EPL-2.0 및 조건에 따른 GPL-2.0-or-later secondary license. https://eclipse.dev/sumo/docs/Downloads.html . 모델 내 teleport는 실물 자원 보존을 요구하는 TAKT에서는 기본 허용하지 않음 |
| SimPy | 공유 Resource, PriorityResource, PreemptiveResource, Store, Container의 예제. https://simpy.readthedocs.io/en/latest/topical_guides/resources.html | 문서는 공개 열람. 이번 확인에서 배포본의 정확한 라이선스 조항 원문은 not found; 코드 통합 시 해당 버전 LICENSE 재확인. 테스트용 공유 자원 대기 구현 참고 |
| SPIN | progress label 및 non-progress cycle 검사. https://spinroot.com/spin/Man/progress.html | 문서 공개. 설치 버전별 코드 배포 조건은 이번 조사에서 not found. 소형 상태 모델의 정형 검증용, 실제 대형 판의 자동 검증 결과는 없음 |
| 원 연구 자료 | Ma et al. 저자 논문(https://jiaoyangli.me/files/2017-AAMAS.pdf), Roser et al. 공개 논문(https://link.springer.com/article/10.1007/s12159-015-0127-2), Holt 공개 원문(https://turing.cs.hbg.psu.edu/comp512.papers/Holt-72.pdf) | Ma 원문 저작권은 IFAAMAS, Roser는 CC-BY-4.0, Holt 원문 고지 확인. 논문 열람 가능 여부와 구현/데이터 라이선스는 별개 |
| 질문의 실제 자동차 인바운드 공장별 라벨 데이터 | 작지 ID, 차량/도크 예약·점유, 모든 배차 후보, 거절 사유, 교착/활락/기아 정답, 종료 때 잔량 | not found. 직접적인 공개 검증 벤치마크 대신 아래 합성 oracle과 봉인판을 사용해야 함 |

Moving AI는 기본적으로 one-shot MAPF 지도/시나리오를 제공하므로 연속 픽업·배송과 다공장 수요는 별도로 생성해야 한다. 논문이나 코드를 다운로드할 수 있다는 사실만으로 자동차 회사의 실측자료를 재현했다고 주장하지 않는다.

## 5. TAKT 구현안 — 계측 우선, 안전 필터, 공정성 제어

### 5.1 엔진 내부 동작을 변경하지 않는 1차 계측

틱마다 전체 그래프를 다시 만들 필요가 없도록 자원 요청·배정·해제, 도착·재고 변화, 예약 취소·만료, 단계 변경 이벤트마다 영향을 받는 컴포넌트를 갱신한다. 동일 틱에 이벤트가 여럿이면 엔진의 순서와 안정된 시점(모든 확정 해제가 반영된 후)을 보존한다. 순간적인 중간 상태의 가짜 교착을 피한다. Holt §12의 요청 중심 환원 검사 근거: https://turing.cs.hbg.psu.edu/comp512.papers/Holt-72.pdf . 아래 구조는 제안이다.

    on_decision(t, decision_id):
        observe committed state and known scheduled releases
        enumerate physically/legal feasible actions, without priority pruning
        record feasible / safety-feasible / selected candidates and reasons
        update per-order opportunity and bypass counters
        update wait dependencies, AND/OR alternatives and capacities
        if circular dependency or irreducible component:
            test independent release, capacity and legal alternatives
            emit CONFIRMED only with a valid structural proof
            otherwise emit SUSPECT or UNKNOWN
        update semantic progress and repeated-state witnesses
        record affected stage, root candidate, witness, start tick
        do not change dispatch behavior in observation arm

로그에 최소 orderId, stageId, tick, eventSeq, resourceId, holderId, requestedUnits, alternativeSet, releaseEvent, releaseCondition, physicalFeasible, safetyFeasible, rejectedReason, score, selected, lastProgressTick, waitEpisodeId, proofType, witnessHash, censorFlag를 보존한다. 구조적 검출 결과는 그래프·환원 잔여집합·해제 검사·스냅샷 해시를 근거 카드로 연결한다.

소형 상태 oracle은 감독기와 별개의 구현으로 만든다. 감독기가 스스로 정답을 생성하면 결함이 함께 숨어들 수 있다. 실제 엔진의 기능과 누락 상태를 확인해야 하므로 계측이 비정상적으로 모든 주문을 UNKNOWN으로 판정하거나 후보를 빠뜨리는 경우도 실패로 본다.

### 5.2 2차 정책: 기존 경제 점수에 앞서는 제약

정책의 선택을 다음과 같이 구조화한다.

$$
a_t\in\arg\max_{a\in\mathcal A_{\mathrm{safe,fair}}(x_t)} V_{\mathrm{economic}}(a,t).
$$

$\mathcal A_{\mathrm{safe,fair}}$는 실제 이동/수송/법적 제약을 만족하고 증명 가능한 교착을 유발하지 않으며 보호된 서비스 의무를 침해하지 않는 후보 집합이다. $V_{\mathrm{economic}}$는 현재 배차의 경제 점수(비용 감소량 등), 동일 단위를 사용한다. 안전/공정성 의무가 서로 충돌하면 명시적으로 UNKNOWN 또는 INFEASIBLE을 보고하며 안전을 임의로 위반하지 않는다. 근거: Holt의 안전 배정 https://doi.org/10.1145/356603.356607 ; Lamport의 공정성 https://lamport.org/pubs/lamport-actions.pdf .

도크의 장거리 사전 점유를 필수로 만들지 말고 계획 예약창과 실제 물리 점유를 분리한다. 만료 때 아직 차량이 실제 도크를 쓰고 있다면 자동으로 해제하지 않는다. 야드가 실제 모델에 없다면 가상의 대피 공간을 만들지 말고 해당 테스트를 별도 모형에서만 수행한다. 위험한 순환이 검출되면 실제로 가능한 해제를 찾은 다음에만 재배차한다.

### 5.3 주문 단위의 신규 차단 판정 계약

"신규 차단 없음"을 단순히 총 차단 건수가 늘지 않는다는 조건으로 두면 피해 주문이 바뀌어도 통과할 수 있다. 제안: 시드 $s$에서 양 팔의 공통 외생 작지 집합을 $\mathcal J_s$로 고정한다(동일 release·due·quantity·제품·공장). 내부적으로 생성 순서가 달라지는 ID에 의존하지 않는다. 후보의 차단 진단은 기준판과 독립적으로 동일한 규칙을 적용한다.

$Z_i^a(H)=1$을 정책 팔 $a$에서 종료시 $H$까지 확정 교착에 노출됐거나 사전 등록한 구조적/서비스 기회 차단 위반을 경험한 작지의 플래그로 정의하되 원인별 플래그를 따로 보관한다. 의심 상태는 확정과 섞지 않는다. $U_i^a(H)=1$은 종료 시 미완료 여부이다.

$$
NewBlocked_s=\sum_{i\in\mathcal J_s}1[Z_i^1(H)=1\land Z_i^0(H)=0],
$$

$$
NewOpen_s=\sum_{i\in\mathcal J_s}1[U_i^1(H)=1\land U_i^0(H)=0],
$$

$$
ResolvedBlocked_s=\sum_{i\in\mathcal J_s}1[Z_i^0(H)=1\land Z_i^1(H)=0].
$$

각각 단위는 작지 수이다. 차단률은 이를 $|\mathcal J_s|$로 나누고 100을 곱해 퍼센트로 표시한다. 원인별 결과도 표시한다. $NewBlocked=0$은 기준판보다 새로 영구/정의상 차단된 작지가 없어야 한다는 보호 계약의 구현 후보이다. $NewOpen$은 차단 여부와 다르며 느린 작업이나 종료 직전 릴리스가 포함될 수 있으므로 무조건 교착으로 해석하지 않는다. 기준판도 차단됐던 작지의 지연 증가를 놓치지 않도록 각 작지의 최대 대기 길이, 연속 추월, 누적 차단 틱을 짝 비교한다. 후보 때문에 공통 외생 ID를 대응시키지 못하면 그 작지의 신규 차단 판정은 UNKNOWN이며 삭제하거나 성공으로 세지 않는다. 물리적으로 불가능한 작지는 양 팔 공통 제한으로 따로 집계한다. 이 계약은 본 연구 제안으로 표준 문헌에 동일한 지표가 존재한다는 근거는 not found.

시점별 비교가 필요한 경우 동일 시드·동일 작지의 각 차단 에피소드를 단계, 원인, 겹치는 구간으로 연결한다. 종료 시 한 번만 비교하면 일시적 차단 후 해소된 사건을 놓칠 수 있으므로 episode-level 통계와 ever-blocked 통계를 동시에 제공한다.

### 5.4 경제 장부와 정시율의 검열 문제

내부 장부의 종료 시 미완료 비용 누락 가능성을 확인하는 보조 지표를 함께 둔다. $H$ [틱]는 고정 관측 종료, $C_i$는 완료 틱(미완료는 $+\infty$), $q_i$는 작지 수량 [개], $c_i$는 지각 단가 [비용단위/(틱·개)]라 하자. 기존 장부는 질문에서 주어진 대로

$$
L_{\mathrm{close}}(H)=\sum_{i:C_i\le H}c_i q_i(C_i-d_i)^+,\qquad (x)^+=\max(0,x).
$$

같은 모델에서 종료까지 누적된 지각의 보조 관측값은 (지각 단가가 작지 전체 수량에 부과되는 원래 계약을 유지할 때)

$$
L_{\mathrm{accrued}}(H)=\sum_{i:r_i\le H}c_iq_i(\min(C_i,H)-d_i)^+.
$$

전제: $r_i\le d_i$, 일단 릴리스된 작지는 취소하지 않으며 작지 단위의 요율을 쓴다. 미완료의 미래 지각 비용은 이 식에도 포함되지 않는다. 부분 완료 수량별 계약이면 별도 적분이 필요하다. 이 식은 사용자 장부 정의에서 직접 유도한 제안이며 실제 비용 계약을 임의 수정하지 않는다.

원래 정의에 따른 정시율은

$$
OTIF(H)=\frac{\sum_{i:0\le d_i\le H}1[C_i\le d_i]}{\#\{i:0\le d_i\le H\}}.
$$

이것은 사용자의 작지 단위 정의를 유지한 것이며, 수량 충족 조건은 실제 작지 완료 정의에 의존한다. 분모가 0이면 NA. 완료 시각 누락 작지는 분자 0, 분모 포함이다. 지각 비용 보조값, 미완료 수/수량, 지각 중 미완료 수, 공장별 차단 지표를 함께 제시한다. 동일 종료 때 전체 대기 길이 분포를 그릴 때 미완료를 완료처럼 넣지 않고 검열/하한을 표시한다. 기존 장부와 보조 장부의 순위가 반전되면 경제 채택을 보류하고 장부 결함을 먼저 검토한다.

## 6. (e) 재현 실험 설계와 반증 조건

모든 수치는 이 절에서 **사전등록 후보 실험 설정**이다. 실험은 아직 수행하지 않았으며 실제 정책 성과, 교착률, 민감도, 필요한 시드 수는 not found. 설계 근거는 Holt의 환원, SPIN의 진전 속성, Lamport의 공정성, Glasserman–Yao의 공통 난수법이다. https://turing.cs.hbg.psu.edu/comp512.papers/Holt-72.pdf ; https://spinroot.com/spin/Man/progress.html ; https://lamport.org/pubs/lamport-actions.pdf ; https://doi.org/10.1287/mnsc.38.6.884 .

### 6.1 단위·합성 정답판

아래 합성 시나리오는 시간 단위 1틱=30초, 초기 상태 tick 0, 명시되지 않은 외생 사건 없음, 실제 엔진이 지원하는 자원만 사용하는 독립 fixture로 구성한다. 각 표의 값은 시험을 반복하기 위한 인공 입력으로 발표된 현장 수치가 아니다. 실행 전에 전이 규칙과 oracle을 고정한다.

| ID | 입력 및 사건 순서 | 기대 판정 / 반증 |
|---|---|---|
| D1 단일 자원 순환 | 트럭 T 1대, 도크 D 1슬롯. tick 0에 작업 A가 T 점유, B가 D 점유. tick 1에 A는 D, B는 T 요청. 서로 독립 해제 없음 | tick 1 안정 상태에서 확정 교착. 미검출이면 detector 실패 |
| D2 다중 자원 순환 반례 | D 2슬롯, A는 T 점유 후 D 요구, B는 D 한 슬롯 점유 후 T 요구, C는 나머지 D 점유. C는 독립적으로 tick 5에 D 해제. A가 D를 얻으면 1틱 뒤 T/D 반환, B도 이후 완료 | D1과 비슷한 순환이나 정상 탈출 존재. 확정 교착으로 표시하면 오탐. 안전하지 않다는 이유 없이 해제를 막으면 예방기 과잉 제약 |
| D3 대체 차량 | D 한 슬롯 보유한 B는 T1 또는 T2 중 한 대 필요. A가 T1 보유, D 요청. T2가 자유이며 B 호환. B가 T2를 얻으면 1틱 뒤 D 해제 | OR 경로 존재. T1의 대기 순환만 보고 확정 교착하면 실패 |
| D4 조건부 해제 사건 | D1과 동일하되 tick 5 해제 이벤트가 D를 기다리는 T의 서비스 완료에 종속. 독립 해제 없음 | 이벤트 큐가 비어 있지 않더라도 D1과 동일 교착. 이벤트 존재만으로 정상 대기 판정하면 실패 |
| D5 국소 교착 | D1 컴포넌트와 자원을 공유하지 않는 C 공장이 매 2틱마다 완료 | 전역 처리량이 양수여도 A/B 교착 검출. 전역 무진행만 보는 방법 실패 |
| L1 활락 | 서로 충돌한 예약을 매 틱 동시에 취소·재시도하는 결정론적 두 작업, 항상 동일한 초기 예약 상태로 돌아옴. 외생 해제 없음, 물량 진전 0 | 반복 상태 증거, 활락 검출. 의미 없는 재예약을 진전으로 세거나 단순 교착과만 동일 처리하면 실패 |
| L2 정상 재계획 | L1과 같되 한쪽이 예약 소유권을 유지해 tick 3 상차, tick 5 하차. 소요시간·상태 변화 있음 | 짧은 재시도 경보는 가능하나 영구 활락 확정은 오탐 |
| S1 우선순위 추월 | 공유 자원 1개, 서비스 1틱. 낮은 우선순위 상류 L은 tick 0부터 대기, 높은 우선순위 H_t가 tick 0…19마다 1건 도착. 매 배정에서 L도 가능. 시험 종료 tick 20 | 기준 엄격 우선순위에서는 L의 추월 기회 20, 서비스 0. 무한 기아의 확정이 아니라 유한 기아 관측. 예시 K=3인 보호 정책은 3회 추월 후 다음 안전한 경쟁 기회에서 L에 배정되어야 함(다른 보호 작업 없음) |
| S2 물리 불가 대기 | S1과 동일 수요이나 L의 유일한 호환 차량은 tick 10까지 합법적 휴식, 나머지는 호환 불가 | tick 10 전 L의 실제 기회와 추월은 0. 해당 기간을 우선순위 기아로 계수하면 실패 |
| S3 자원 묶음 기아 | 큰 요청 L이 도크 D1, D2를 함께 필요로 함. 소요시간 2틱의 작은 요청이 D1, D2를 번갈아 점유하도록 설정, 각 단일 슬롯은 반복 해제되지만 둘은 동시에 비지 않음. 보호 L용 두 슬롯 예약 허용 | 안전 기회 0이라도 묶음 제약 대기를 따로 노출. 단일 자원 aging만으로 해결됐다고 주장하면 실패. 보호 예약으로 이후 동시 가용성을 만들되 점유 중인 자원을 강제로 풀지 않음 |
| T1 느린 정상 주문 | 차량이 40틱 이동 중, 도크는 10틱 뒤 해제, 경로와 운전 제약 합법, 실제 도착 tick 40 이후 하역 진행 | 임의 10틱 시간 제한으로 교착 확정하면 실패. ETA는 알려진 조건부 정보와 실제 미래값을 구분 |
| T2 관측 종료 검열 | due tick 12, 종료 tick 20, 작지 1은 tick 18에 완료, 작지 2는 종료 때 미완료이나 정상 해제 tick 22로 예약되어 있음 | 작지 2를 확정 교착으로 표시하면 실패. 단위당 비용률이 1, 수량이 각각 1이면 기존 지각 6, 보조 지각 14. 실제 지각 최종값은 아직 미확정 |
| T3 BOM 결품 | 조립에 A,B 각 1개 필요, A 입고 tick 1, B 입고 tick 5. 독립 정상 도착. 라인 비어 있음 | A만 입고된 시점은 진전이나 조립은 결품. 교착·priority starvation을 추정하지 않음 |
| N1 신규 차단 교환 | 기준판에서 작지 X 차단, Y 완료. 후보에서 X 완료, Y 확정 차단. 총 차단 1건으로 동일 | NewBlocked=1, ResolvedBlocked=1. 총 차단 수만으로 통과하면 실패 |

D1–D5는 Holt 환원의 최소 반례, L1–L2는 SPIN 진전 속성의 모사, S1–S3은 공정성의 운영화, T/N은 내부 계약 검증이다. 관련 출처: https://doi.org/10.1145/356603.356607 ; https://spinroot.com/spin/Man/progress.html ; https://lamport.org/pubs/lamport-actions.pdf ; https://opentcs.org/docs/4/user/opentcs-users-guide.html .

### 6.2 독립 판정 oracle와 지표

소형판은 가능한 사건 순서·배차를 전수 열거해 정상적인 진행 경로가 존재하는지 검사한다. 구조상 비순환이지만 공급 불가능한 사례를 따로 만들어 oracle이 진짜 자원 교착과 구별하도록 한다. 활락은 미완료 의무가 있는 상태에서의 비진전 순환과 합법적 미래 해제를 확인한다. 합성 정답과 운영 경보의 이름을 구별한다.

확정 라벨별로 $TP,FP,FN,TN$은 사전 등록한 관측 단위(에피소드 또는 작지)의 분류 개수이다.

$$
Precision=\frac{TP}{TP+FP},\quad
Recall=\frac{TP}{TP+FN},\quad
FPR=\frac{FP}{FP+TN}.
$$

분모가 0이면 NA. 위 수식은 분류율의 정의이며 실제 성능 수치를 예측하지 않는다. 검출 시간 지연은 $\ell_i=t_{alarm,i}-t_{onset,i}$ [틱]이며, 동일 틱 안정 상태에서의 검출을 기대한 D1 등에서 0틱으로 테스트한다. 모든 종료 미완료는 censored로 분리해 경보율과 확정률을 같이 내며, UNKNOWN도 분모 밖으로 몰래 제거하지 않고 별도 coverage(판정된 단위 수/대상 수)를 산출한다. 확정 교착 라벨이 있는 합성 테스트는 한 건의 오탐 또는 미탐도 실패다. 큰 판의 실제 교착에 관한 완전한 독립 정답은 not found이므로 수동 증거 검토 및 제한된 스냅샷 도달성 검사를 사용하고 결과를 일반 정확도로 과장하지 않는다.

### 6.3 짝 비교, 학습/홀드아웃과 통제 팔

주요 정책 팔은 다음과 같이 미리 고정한다.

| 팔 | 정책 | 목적 |
|---|---|---|
| B0 | 현재 켜져 있는 배차와 장부, 원래 로그 | 봉인 기준판 |
| B1 | B0 + 계측만 (모든 제어 off) | 계측의 비침습성 검증 |
| B2 | B1 + 구조적 안전 필터·필요한 예약 | 교착 예방의 순 효과 |
| B3 | B2 + 보호 큐/aging 및 묶음 대기 보호 | 우선순위 기아 예방의 추가 효과 |
| B4 (별도 민감도) | 단순 대기시간 경보/고정 우선순위 또는 FIFO 대조군 | 시간 경보 오탐과 안전·공정성 제어 효과 비교 |

기준판은 Leipzig, 훈련 시드는 예시 0–14의 15개, 같은 판 내부 미사용 홀드아웃 시드는 예시 100–114, 교차 판 홀드아웃은 Škoda와 Hyundai(또는 아직 전혀 튜닝에 사용하지 않은 실제 판 ID)로 설정한다. 이것은 연구자의 실험 선택이며 15짝이 충분하다고 보장하는 수치가 아니다. 홀드아웃 판의 데이터/설정이 이미 정책 최적화에 쓰였으면 미사용 판이나 별도 보류 부하 시나리오를 사전 확정한다. 확정한 판·시드에서 정책을 보정하지 않는다. 기존 프로젝트의 판정 계약에서 요구하는 차량 수, 운전 제약, 초기재고, 작업 발생 계획을 그대로 고정한다.

스트레스 요인은 실제 엔진의 도크 슬롯 감소, 호환 차량 제한, 특정 상류의 보충 수요 집중, 예정된 휴식 겹침, 합법적인 입고 지연 및 조립 부품 동시 필요성, yard/버퍼 용량 제약(존재할 때)으로 둔다. 가용 용량을 임의 비현실적인 절대값으로 설정하지 말고 현재 판 설정에 대한 변화 실험과 D1~N1 합성 실험을 구분한다. 기아·교착 증거를 얻기 위한 의도적 과부하는 정상 운영의 경제 평가와 분리한다.

각 팔에서 같은 외생 작업 ID, 수량, 도착, 고장 시나리오 및 시간 분포를 사전에 생성하거나 (seed, event type, entity ID, occurrence index)로 분리된 공통 난수 스트림을 사용한다. 같은 seed 숫자만 넣었더라도 정책에 따라 난수 소비 순서가 바뀌면 같은 외생 사건이 대응되지 않을 수 있다. Glasserman, Paul & David D. Yao (1992), “Some Guidelines and Guarantees for Common Random Numbers”, Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 의 분산 감소 원리:

$$
Var(Y_1-Y_0)=Var(Y_1)+Var(Y_0)-2Cov(Y_1,Y_0).
$$

공통 난수는 공분산이 양수일 때 차이의 분산을 줄이는 방향이다. 모든 경우의 분산 감소를 보장하지 않는다.

B0/B1은 동일 결정·이벤트·재고·비용 해시가 같아야 한다(계측 전용 이벤트 제외). 다르면 감시기부터 수정한다. 실험 파일에 simulator commit, config hash, policy hash, seed, RNG schema, horizon, event order, oracle version을 보존한다. 실제 엔진에서 재현한 결과는 이 보고서에서는 not found.

### 6.4 종료·비용·공정성 측정

각 판별·정책별로 다음 항목을 기록한다. 모든 비율은 분모를 명시하고 활성 작업이 없는 경우 NA로 둔다. 비용 장부의 검열 수정은 정책 실험과 섞지 않고 보조 지표로 함께 산출한다.

| 측정 | 정의/단위 |
|---|---|
| 확정 교착 | 코어 에피소드 수; 영향 작지 수; 코어 지속 틱; 복구 횟수와 수단 |
| 활락 | 무진행 반복 경보 수, 확인된 순환 증거, 반복 틱; stage별 |
| 우선순위 기아 | 보호 한계 위반 에피소드 수; $B_i$, 최대 연속 추월; stage별 |
| 공정성 기회 | $O_i$ 및 $B_i/O_i$ (기회 없는 작지는 NA); 안전필터 거절 사유·기회 생성 누락 별도 |
| 결품/출구 막힘 시간 | 해당 상태 틱 합, 분모는 공장별 생산 수요 있고 가동 가능한 틱 합(중복 원인 별도) |
| 작업 지연 | 완료 작지 서비스 시간 $C_i-r_i$ [틱]; 미완료는 $H-r_i$ 이상의 우측 검열로 따로 보고; 최대/상위 분위수와 분모 |
| 신규 차단·미완료 | $NewBlocked_s,NewOpen_s,ResolvedBlocked_s$, 양 팔 공통 주문 분모 |
| 총 비용 | 기존 $C_{total}$ 및 $L_{\mathrm{accrued}}$로 대체한 별도 보조 총 비용; 단위는 기존 장부 단위 |
| 정시율 | 공통 due 집합 중 정시 완료 비율, 차이 percentage points |
| 물리·법적 유효성 | 적재/재고 보존 위반, 도크/차량 초과 배정, 운전자 위반, 비물리적 teleport/삭제 수 |
| 실행 성능 | 이벤트당 검사 wall-clock ms, 최대 및 분위수, 추가 메모리, 전체 실행 시간, 판정 coverage |

각 seed의 차이를 $d_s=Y_{1,s}-Y_{0,s}$, 평균 $\bar d=n^{-1}\sum_s d_s$, $s_d^2=(n-1)^{-1}\sum_s(d_s-\bar d)^2$라 할 때, 짝별 독립성과 차이의 적절한 분포 가정 하에서 양측 95% t 신뢰구간을

$$
\bar d\pm t_{n-1,0.975}\frac{s_d}{\sqrt n}
$$

으로 계산한다. NIST/SEMATECH e-Handbook, “Analysis of paired observations”, https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm . 틱이나 한 판 내 작지를 독립 반복으로 간주하지 않는다. 심하게 치우친 이산 사건 수는 seed별 차이와 원자료도 보여 주고 t 가정이 부적합하면 seed 단위 비모수 방법을 별도 사전등록한다. 0사건 관측을 영구 무발생의 증명으로 보고하지 않는다.

상대 비용을 쓸 때 $d_s=100(C_{1,s}-C_{0,s})/C_{0,s}$ [%]는 기준 비용이 양수일 경우만 정의한다. 정시율 차이는 $100(OTIF_{1,s}-OTIF_{0,s})$ [percentage points]. 여러 판을 합칠 때 주문수 가중인지 판별 동등 가중인지 사전에 고정한다. 기존 판정 계약에 상대 비용 한계 및 정시율 허용 폭이 있다는 내부 정보는 있으나 구체 값은 제공되지 않았다(not found). 임의로 합격 수치를 정하지 않는다.

### 6.5 무엇이 나오면 방법을 폐기하거나 수정해야 하는가

**검출 방법 반증:** 독립 oracle의 D1/D4/D5를 놓치거나 D2/D3/T1처럼 독립 탈출 경로가 있는 사례를 확정 교착으로 판정한다면 구조적 검출기의 적용 범위에서 실패다. L1을 정상 진행으로 오인하거나 L2를 확정 활락이라 하면 진전 정의/서명이 잘못됐다. S1의 실제 추월을 누락하거나 S2에서 기회가 없는데 기아라고 하면 후보 가능성 또는 원인 기록이 잘못됐다. S3에서 보호 묶음 문제를 감추면 공정성 계층이 불완전하다.

**예방 방법 반증:** 확정 교착을 새로 도입하거나 보호 계층이 법적으로 가능한 서비스 기회를 반복해서 놓치거나 N1에서 다른 작지에 피해를 전가하면 채택하지 않는다. 합법적 해제 없이 물량·차량을 삭제해서 지표를 개선한 경우도 실패다. 보호 큐가 보호 자체 때문에 다른 작지를 무기한 막는 반례가 발견되면 수정이 필요하다. 안전 보장과 기아 보장은 각각 확인한다.

**경제적 적용 반증:** 홀드아웃에서 신규 차단 금지 계약을 위반하거나 기존 상대 비용/정시율 계약에 미달하면 현재 정책보다 낫다는 주장에 실패한다. 기존 장부만 개선되고 누적 지각·미완료가 악화되는 경우는 장부 결함을 해소하기 전 경제 우월 판정 불가. 평균이 개선돼도 개별 공장의 피해와 안전 위반이 있는지 별도 판단한다. 불확실한 결과는 채택도 기각도 아닌 추가 검증 필요로 둔다.

**외적 타당성 한계:** 창고 격자의 solver가 성공해도 BMW·Škoda·Toyota·Hyundai 네트워크에서 성공한다는 보장이 없다. 정상 부하와 과부하, 실제 차종 호환성, 근무시간, 도크 서비스, 재고 및 release 계획을 따로 검증한다. 실제 공장 검출 정답·현장 임계값은 not found. 출처: https://jiaoyangli.me/files/2017-AAMAS.pdf ; https://doi.org/10.1609/aaai.v35i13.17344 ; https://doi.org/10.1155/2015/537893 .

## 7. 문헌 확인 수준 및 남은 공백

검색 범위는 deadlock resource graph/reduction, manufacturing FMS Petri net/siphon, AGV zone control, lifelong MAPD, blocking/starvation bottleneck, SPIN/fairness, open-source resource scheduling, 자동차 인바운드 truck dock benchmark, paired simulation이다. 논문 저자 공개 PDF(Coffman, Holt, Lamport, Ma) 및 출판사 HTML(Roser)을 열어 내용을 확인했고 Ma의 표 1과 본문, Coffman의 조건을 페이지 화면으로 확인했다. Holt와 Lamport의 페이지 스크린샷은 웹 접근 오류였으나 열람 가능한 텍스트 원문으로 해당 절을 검토했다. Ezpeleta/Lee와 RHCR AAAI 논문에 대해서는 출판사 초록/서지 또는 저자 서지를 이용했으며 전체 정리의 세부 조건이나 미확인 표를 추정하지 않았다. 2015년 Petri 비교 논문은 출판사 검색 결과에서 본문 및 결론을 읽었으나 별도 페이지 열기는 403 오류였다. openTCS 가이드도 직접 열기 제한이 있어 공식 검색 색인 본문과 저장소를 대조했다. RHCR의 연구 라이선스는 저장소의 라이선스 본문을 확인했다. 공개 접근과 재배포 허락을 동일하게 해석하지 않았다.

중요 미확인 사항: (i) 현재 TAKT가 도크 점유와 차량의 복수 대체 조건을 실제로 어떻게 표현하는지, (ii) 현재 배차 정책에 안전 필터가 이미 있는지, (iii) 모든 작지의 실제 가능 기회를 추적할 수 있는지, (iv) 원래 판단 계약의 수치 허용 폭, (v) 실제 공장별 독립 정답 데이터, (vi) 기아 임계값과 계수의 현장 보정, (vii) 전체 판에서의 정확성 및 계산시간. 모두 not found 또는 미실행이다. 위 실험 설정 및 설계 레이블은 질문에 답하기 위해 연구자가 제안한 것으로 사용자가 확정한 값은 아니다.

## 8. 우리 사례의 권고 → 근거 URL

| 권고 | 지지 근거(원문 또는 공식 문서) |
|---|---|
| 단순 대기시간 대신 실제 자원 대기·할당 그래프 및 다중 용량 환원 | Coffman et al. (1971) https://doi.org/10.1145/356586.356588 ; Holt (1972) https://turing.cs.hbg.psu.edu/comp512.papers/Holt-72.pdf |
| 정상 해제·OR 대체 경로 검사 후에만 교착 확정; 소형 도달성 oracle | Holt (1972) https://doi.org/10.1145/356603.356607 ; Murata (1989) https://doi.org/10.1109/5.24143 |
| 결품·출구 막힘·느린 정상 작업 분리; 경보 임계값은 현지 보정 | Roser et al. (2015) https://link.springer.com/article/10.1007/s12159-015-0127-2 ; SUMO https://eclipse.dev/sumo/docs/Simulation/Why_Vehicles_are_teleporting.html |
| 의미 있는 단계 진전과 비진전 순환 추적 | SPIN https://spinroot.com/spin/Man/progress.html ; Oracle https://docs.oracle.com/javase/tutorial/essential/concurrency/starvelive.html |
| 실제 가능 기회 및 추월 계수; 보호 큐·묶음 예약 검증 | Lamport (1994) https://lamport.org/pubs/lamport-actions.pdf ; openTCS https://opentcs.org/docs/4/user/opentcs-users-guide.html |
| 안전 배정·도크/야드 예약·제한된 자원 순서 도입 | Holt (1972) https://doi.org/10.1145/356603.356607 ; Lee & Lin (1995) https://doi.org/10.1080/00207549508904872 ; openTCS https://opentcs.org/docs/6/user/opentcs-users-guide.html |
| 작은 제조 자원망의 Petri net 제어, 전체 판 경제성은 별도 검증 | Ezpeleta et al. (1995) https://doi.org/10.1109/70.370500 ; Abouel Nasr et al. (2015) https://doi.org/10.1155/2015/537893 |
| 공개 경로 벤치마크·대피 endpoint 활용, 자동차 물류로 수치 직접 이전 금지 | Ma et al. (2017) https://jiaoyangli.me/files/2017-AAMAS.pdf ; Li et al. (2021) https://doi.org/10.1609/aaai.v35i13.17344 ; Moving AI https://movingai.com/benchmarks/mapf.html |
| 동일 시드·공통 외생 작지·짝별 차이, 신규 피해 작지와 종료 검열 별도 계측 | Glasserman & Yao (1992) https://doi.org/10.1287/mnsc.38.6.884 ; NIST https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm ; 신규 차단 및 종료 장부 식은 사용자 계약에서 유도한 본 연구 제안(동일 지표 외부 표준 not found) |
