---
id: Q138-webgpt-data
question_id: Q138
domain: logistics
source: webgpt-data
title: 우선순위 스케줄링의 기아 방지 — 에이징 · 최대 대기 보장
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — Claude 가 이웃 연구 갈래에서 뽑음(그록 탐색은 시간 초과)
---
# Q138 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q138. 우선순위 스케줄링의 기아 방지 — 공개 데이터 · 벤치마크 · 오픈소스 관점

## 0. 범위와 판정 원칙

이 문서는 Q138 일반 조사인 [research-loop/results/Q138/webgpt.md](https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q138/webgpt.md)를 반복하지 않고, 재사용 가능한 증거물에 한정한다. 기존 문서에서 이미 설명한 MLFQ, APQ, OCF, GPS/WFQ/DRR, RFC 2212, leximin 이론, ORTEC 계열 VRP 경진대회와 Li–Lim PDPTW 소개는 다시 설명하지 않는다. 여기서는 그 방법들을 실제로 재현하거나 반증할 수 있는 데이터, 코드, 실행 도구, 벤치마크, 라이선스와 데이터 결함을 조사한다.

판정 용어는 다음과 같다.

- **확립된 사실**: 표준 문서, 원본 데이터 설명, 논문 또는 공개 코드에서 직접 확인되는 내용.
- **일반적 실무**: 여러 도구에서 구현 가능한 패턴이지만, 특정 물류 시스템에 대한 보장은 아닌 내용.
- **논쟁/전이 가정**: OS·네트워크·HPC의 정책이나 수치를 트럭·공장으로 옮길 때 추가 검증이 필요한 내용.
- **not found**: 조사한 공개 원문에서 확인할 수 없었던 항목. 공개 저장소에 파일이 있다는 사실만으로 라이선스나 재배포 권리를 추정하지 않는다.

대상 시뮬레이터의 기준은 질문에 제공된 사양을 사용한다. 즉, 틱은 30초이고, 한 실행은 약 24,780틱(약 8.6일)이며, 공급처·부품공장·조립공장·트럭을 포함한다. 조립 배치는 필요한 모든 부품이 동시에 재고에 있어야 시작한다. 이 조건은 외부 데이터셋의 사실이 아니라 본 사례의 입력 사양이다.

**핵심 결론:** 공개 데이터로 OS/HPC/네트워크의 대기·우선순위·자원 사용 패턴을 재생하는 것은 가능하다. 그러나 다중 품목 BOM, 공급처 재고, 트럭 경로, 적재량, 운전자 휴식, 도크, 조립 배치 시작 조건을 함께 포함하면서 기아 방지 정책을 직접 검증하는 공개 자동차 물류 데이터셋은 이번 조사에서 **not found**다. 따라서 공개 데이터는 부하·도착 패턴과 기준 큐잉 동작을 보정하는 데 사용하고, 최종 보장은 TAKT 내부의 통제된 기아 유발 시나리오에서 검증해야 한다.

---

## 1. 의사결정과 기아를 측정 가능한 양으로 정의하기

### 1.1 결정 시점과 후보 행동

의사결정 시점 \(t\)에서 후보 행동 \(a\)는 트럭 \(v\)에 배송 묶음과 방문 순서를 할당하는 하나의 실행 가능한 운송 계획으로 정의한다. 후보 집합은 다음과 같다.

\[
\mathcal{A}_t=\{a:\ a\text{가 현재 상태에서 물리적·법적·운영상 실행 가능}\}
\]

운송 요청 \(i\)는 최소한 다음 속성을 가진다.

\[
i=(s_i,d_i,m_i,q_i,r_i,\delta_i)
\]

- \(s_i\): 공급처 또는 출발 공장
- \(d_i\): 수령 공장
- \(m_i\): 품목
- \(q_i\): 아직 배송되지 않은 수량
- \(r_i\): 배송 요청이 준비된 시각(ready tick)
- \(\delta_i\): 관련 작업지시의 납기 또는 내부 서비스 목표 시각

여기서 ready tick은 단순 작업지시 생성 시각과 다르다. 공급처에 출고 가능한 재고가 있고, 수령 수요 또는 유효한 보충 요청이 존재하며, 요청이 운송 후보로 올라올 수 있게 된 최초 시각으로 정의한다. 그 시점에 트럭이 없거나 경로가 막혀 있을 수 있으므로, **준비됨(ready)**과 **현재 실행 가능한 기회가 있음(feasible opportunity)**은 별도 상태로 기록한다.

이 구분은 Google Borg trace의 이벤트 정의와 직접 대응한다. Borg trace에서 SUBMIT은 스케줄러 제출, QUEUE는 배치 스케줄러가 스케줄링 비대상으로 둔 상태, ENABLE은 스케줄링 가능 상태로 전환, SCHEDULE은 실제 실행 시작이다. 따라서 대기시간을 재구성할 때 무조건 SUBMIT부터 재지 말고, 해당 작업이 실제로 스케줄링 가능해진 ENABLE부터 다음 SCHEDULE까지의 구간을 사용해야 한다. 원본 이벤트 정의: https://github.com/google/cluster-data/blob/master/clusterdata_trace_format_v3.proto

### 1.2 두 개의 시계: 달력 대기와 실행 가능 기회

요청 \(i\)의 달력 대기 나이는 다음과 같다.

\[
A_i(t)=t-r_i
\]

단위는 틱이며, 초 단위 대기는 \(30A_i(t)\)초다.

그러나 운송 시스템에서는 요청이 오래 대기해도 트럭이 없거나, 적재량이 부족하거나, 운전자 휴식·도크·경로 제약 때문에 실제로 선택할 수 없는 시점이 있을 수 있다. 이를 기아로 잘못 세지 않도록 실행 가능 기회 카운터를 따로 둔다.

\[
O_i(t_0,t_1)=
\sum_{\tau=t_0}^{t_1}
\mathbf{1}\left[
\exists a\in\mathcal{A}_{\tau}:q_i(a)>0
\right]
\]

여기서 \(q_i(a)\)는 행동 \(a\)가 요청 \(i\)에 실제로 배송하는 양이다. \(O_i\)는 요청이 준비된 뒤, 적어도 한 개의 실행 가능한 후보가 존재했던 의사결정 횟수다.

**운영상 기아(starvation)**는 다음과 같이 정의한다.

- 요청의 미배송 수량이 양수이고,
- 해당 요청을 포함할 수 있는 실행 가능 행동이 반복해서 존재했으며,
- 그 기간 동안 요청에 양의 배송량이 배정되지 않았거나,
- 사전 등록한 한계 \(G_i\)틱 또는 \(M_i\)회의 실행 가능 기회를 초과했는데도 배송되지 않은 경우.

즉, 다음 둘을 별도로 기록한다.

- 달력 대기 초과: \(A_i(t)>G_i\)
- 실행 가능 기회 초과: \(O_i(t)>M_i\)인데 배송량이 0

실행 가능 후보가 전혀 없는 기간은 기아가 아니라 **물리적 차단(blocked)**으로 기록한다. 다만 달력 대기는 계속 증가하므로, 차단 사유와 누적 대기시간은 별도 지표로 남긴다.

### 1.3 결정 시점에 사용할 수 있는 정보

각 의사결정에서 사용할 수 있는 정보는 그 시점까지 관측된 상태로 제한한다.

| 정보 | 사용 목적 |
|---|---|
| 작업지시의 release/due, 잔여 수량 | 납기와 미충족 수요 계산 |
| 품목별 BOM 및 배치 필요량 | 해당 배송이 조립 배치의 시작 가능성을 바꾸는지 계산 |
| 공급처 재고와 출고 가능량 | 실제 픽업 가능성 판단 |
| 수령 공장 재고·소비·대기 배치 | 부족 품목과 downstream 영향 판단 |
| 트럭 위치·적재량·용량·가용 시각 | 운송 후보의 물리적 실행 가능성 판단 |
| 운전자 운전·휴식 누적 상태 | 법적 운행 가능성 판단 |
| 이동시간·도크·하역·경로 제약 | 후보 경로의 실행 가능성 판단 |
| 요청별 ready tick·누적 대기·이전 서비스 | aging과 보장 서비스 상태 계산 |
| 현재 점수와 증분 장부 비용 | 보호 규칙 이후의 경제적 동률 해소 |

미래의 무작위 도착, 아직 관측되지 않은 고장, 미래 교통상황을 이미 알고 있다고 가정하지 않는다. 특히 한 배치에 여러 부품이 모두 필요하다는 사례 조건에서는 단일 품목의 즉시 가치만 보지 말고, 후보 배송이 BOM 전체의 배치 시작 가능성을 바꾸는지를 기록한다. 이 항목은 본 사례 사양에서 요구되는 상태 변수이며, 외부 HPC 데이터가 제공하지 않는 정보다.

---

## 2. 세 가지 기아 방지 규칙을 점수에 옮기는 방법

이 절은 알고리즘 일반론을 길게 반복하기보다, 공개 구현에서 확인되는 동작과 물류로 옮길 때 필요한 조건을 정리한다.

### 2.1 Aging: 대기시간에 따라 우선순위를 승격

점수가 클수록 먼저 선택된다고 정의하면, 요청 \(i\)의 유효 우선순위를 다음처럼 둘 수 있다.

\[
P_i(t)=P_i^0+\alpha_i A_i(t)
\]

- \(P_i^0\): 원래 dispatch score를 우선순위 범위로 정규화한 값
- \(A_i(t)\): ready tick부터 경과한 틱
- \(\alpha_i\): 틱당 우선순위 증가량, 단위는 점수/틱

원래 점수 범위가 유한하고 \(P_i^0\in[P_{\min},P_{\max}]\)라면, 새로 도착한 요청과 비교할 때 다음 조건은 오래된 요청이 새 요청보다 우선하도록 만드는 순위 조건이다.

\[
\alpha G\ge P_{\max}-P_{\min}
\]

이는 **새로 도착한 요청을 추월할 수 있는 순위 조건**이지, 배송 완료 시각의 무조건적인 상한은 아니다. 이미 앞에 쌓인 작업의 총 서비스량, 트럭 가용성, 적재량, 운전자 휴식, 경로 차단, 도크 용량이 제한되지 않으면 실제 완료시간을 보장하지 못한다. 원래 점수가 value/time처럼 범위가 정해지지 않은 값이면 그대로 \(\alpha A_i\)를 더하지 말고, 정규화하거나 hard-age override를 사용해야 한다.

계단식 승격은 우선순위 클래스가 작을수록 높은 구현에서 다음처럼 쓸 수 있다.

\[
c_i(t)=\max\left(0,\ c_i^0-\left\lfloor
\frac{A_i(t)}{G}
\right\rfloor\right)
\]

Ciw의 공개 문서는 대기 중인 고객의 클래스를 일정 시간 후 변경하는 기능을 예시로 든다. 문서 예시의 승격 시점은 1.5 시뮬레이션 시간 단위다. 이는 코드 동작을 보여주는 임의의 예시값이지, 자동차 물류에서 권장되는 대기시간이나 검증된 수치가 아니다. Ciw 문서: https://ciw.readthedocs.io/en/latest/Guides/CustomerClasses/change-class-while-queueing.html

**전이 조건과 실패 조건**

- ready tick은 불변 이벤트 기록에서 가져와야 한다. 요청이 재큐잉되거나 분할되었다는 이유로 나이를 0으로 초기화하면 aging 보장이 무너진다.
- 나이는 요청이 실제 운송 후보로 올라올 수 있는 최초 시각부터 재야 한다. 공급처 재고가 아직 없었던 기간을 운송 정책의 기아로 세면 안 된다.
- 원래 점수 범위가 유한하거나 hard-age override가 있어야 한다.
- 실행 가능한 서비스 용량이 양수여야 한다.
- 앞선 작업량이 무한히 쌓이거나, 높은 우선순위의 도착률이 처리 용량을 계속 초과하거나, 요청이 영구히 실행 불가능하면 aging만으로 배송을 보장할 수 없다.
- 연속 점수 aging을 구현할 때는 매 dispatch 시점에 나이를 재계산해야 한다. 요청 생성 시점에 계산한 고정 priority key만 큐에 넣으면 동적 aging이 아니다.

### 2.2 Guaranteed service: 바쁜 동안 최소 서비스량을 예약

네트워크의 Guaranteed Service는 트래픽을 토큰 버킷 \((r,b)\)으로 규정하고, 예약 서비스율 \(R\)을 할당한다. 여기서 \(r\)은 지속 유입률, \(b\)는 버스트 크기, \(R\)은 예약 서비스율이다. 단일 서비스 요소의 큐잉 지연 상한은 다음 형태로 표현된다.

\[
D_q\le \frac{b}{R}+\frac{C}{R}+D,\qquad R\ge r
\]

- \(r\): 토큰 버킷 지속 유입률, 바이트/초
- \(b\): 버스트 크기, 바이트
- \(R\): 예약 서비스율, 바이트/초
- \(C\): 유체 서비스 모델에서 벗어나는 rate-dependent 오차, 바이트
- \(D\): rate-independent 오차, 초
- \(D_q\): 최대 큐잉 지연, 초

RFC 2212는 이 보장이 admission control과 트래픽 적합성(policing)을 전제로 하며, 경로의 모든 서비스 요소가 보장을 지원하거나 적절히 모방해야 한다고 설명한다. 이 보장은 평균 지연을 낮춘다는 약속이 아니라 최대 큐잉 지연을 제한하는 방식이다. 원문: https://www.rfc-editor.org/rfc/rfc2212

물류로 옮길 때 바이트를 그대로 쓰면 안 된다. 예를 들어 그룹 \(g\)를 공급처-품목 레인으로 정하고, 서비스 단위를 팔레트 상당량 또는 유효 트럭-분으로 정의할 수 있다.

\[
S_g(u,v)\ge R_g\,[E_g(u,v)-T_g]^+
\]

- \(S_g(u,v)\): 구간 \([u,v]\)에서 그룹 \(g\)가 받은 서비스량
- \(R_g\): 실행 가능 기회 기준 예약 서비스율
- \(E_g(u,v)\): 그 구간에서 그룹 \(g\)가 실제로 운송 후보가 될 수 있었던 누적 서비스 기회량
- \(T_g\): 초기 지연 허용량
- \([x]^+=\max(0,x)\)

이 식은 RFC의 서비스 곡선을 운송의 불규칙한 실행 가능 기회에 맞게 바꾼 **제안된 물류 지표**이지 RFC가 트럭 운송에 대해 보증한 공식은 아니다. 달력시간 대신 실행 가능 기회를 쓰는 이유는 운전자 휴식, 트럭 위치, 도크, 공급처 재고 때문에 매 틱마다 서비스가 가능한 것이 아니기 때문이다.

네트워크의 strict priority는 높은 우선순위 트래픽이 출력 링크를 계속 점유하면 낮은 우선순위 큐가 굶을 수 있다. INET의 PriorityScheduler 문서는 이 문제를 명시하고, 높은 우선순위 트래픽을 출력 데이터율의 일부로 제한하는 방식을 설명한다. 이는 물류에서는 고우선순위 레인의 최대 점유량을 제한하고 나머지 유효 용량을 낮은 점수 레인에 예약하는 형태로 옮길 수 있다. 문서: https://inet.omnetpp.org/docs/users-guide/ch-queueing.html

예약률을 정할 때는 용량 검사를 해야 한다.

\[
\sum_g R_g \le C_{\mathrm{effective}}
\]

여기서 \(C_{\mathrm{effective}}\)는 법적 운행시간, 차량 용량, 도크, 공급처 재고와 경로 제약을 반영한 실제 서비스 용량이다. 예약률 합계가 이를 넘으면 보장 자체가 불가능하므로, 이는 스케줄러의 기아가 아니라 **서비스 계약의 과예약(admission failure)**으로 분류해야 한다.

### 2.3 Lexicographic max-min: 가장 덜 서비스받은 그룹부터 개선

그룹 \(g\)의 요구 서비스량을 \(D_g\), 관측된 서비스량을 \(S_g\)라고 하면 만족도를 다음처럼 정규화할 수 있다.

\[
x_g=\min\left(1,\frac{S_g}{D_g}\right)
\]

모든 그룹의 만족도를 오름차순으로 정렬한다.

\[
x_{(1)}\le x_{(2)}\le\cdots\le x_{(G)}
\]

그 다음 정렬된 벡터를 사전식으로 최대화한다.

\[
\mathbf{x}^*=
\operatorname{lexmax}_{\mathbf{x}\in\mathcal{X}}
\operatorname{sort}_{\uparrow}(\mathbf{x})
\]

- \(\mathcal{X}\): 현재 트럭·경로·재고·운전자·도크 제약을 만족하는 서비스 배분 집합
- \(G\): 비교하는 공급처/품목 그룹 수
- \(D_g\): 해당 평가 창에서 그룹 \(g\)가 요구한 서비스량
- \(S_g\): 그룹 \(g\)가 실제로 받은 서비스량

이 방식은 최악의 서비스 만족도를 먼저 개선하고, 그 값이 같으면 두 번째로 낮은 그룹을 개선한다. Radunovic와 Le Boudec의 논문은 max-min 및 min-max fairness의 통합 틀과 가능한 할당 집합에 따른 존재 조건을 다룬다. 참고: R. Radunovic and J.-Y. Le Boudec, 2007, “A Unified Framework for Max-Min and Min-Max Fairness,” IEEE/ACM Transactions on Networking 15(5), 1073–1083. https://doi.org/10.1109/TNET.2007.896231

물류에서는 그룹 단위 leximin만으로 개별 요청의 기아를 보장하지 못한다. 한 공급처 그룹 안에 요청이 여러 개 있으면 그룹 평균 서비스는 좋아도 특정 요청 하나가 계속 밀릴 수 있다. 따라서 **그룹별 서비스 바닥 + 요청별 최대 나이**를 함께 써야 한다. 또한 트럭 경로 후보는 이산적이고 비볼록한 집합이므로, 연속 자원 배분 이론의 결과를 그대로 적용하지 말고 실제 유한 후보 집합에서 정책을 비교해야 한다.

### 2.4 점수에 적용할 하이브리드 보호 규칙

추천 구조는 점수에 aging 보너스를 무조건 더하는 것이 아니라, 기존 점수보다 먼저 실행되는 보호 단계다.

1. 현재 상태에서 실행 가능한 후보 \(\mathcal{A}_t\)를 만든다.
2. 잔여 수량이 있고 실행 가능한 후보가 존재하는 요청만 eligible 집합에 넣는다.
3. \(A_i\ge G_i\) 또는 \(O_i\ge M_i\)인 요청을 보호 집합으로 만든다.
4. 보호 요청이 있으면 보호 요청에 양의 배송량을 주는 후보들 중 정규화 서비스 부족분을 leximin으로 개선하는 후보를 선택한다.
5. 서비스 바닥이 깨진 그룹이 있으면 그 그룹의 부족분을 먼저 복구한다.
6. 보호 조건이 없을 때만 기존 dispatch score를 그대로 사용한다.
7. 동일한 보호 결과를 내는 후보 사이에서는 기존의 정지 비용 + 지각 비용 증분 장부를 동률 해소 기준으로 사용한다.
8. 실행 가능한 후보가 없으면 기아로 기록하지 않고 차단 사유를 남긴다. 나이와 차단 시간은 계속 계측한다.

이 설계는 기존 경제 점수를 없애지 않는다. 점수만으로 영구히 밀릴 수 있는 요청을 보호한 다음, 보호된 후보 안에서 기존 경제 목적을 최적화한다.

---

## 3. 공개 데이터셋: 실제 대기·우선순위·부하 기록

### 3.1 Google Borg ClusterData 2011

**접근·규모·라이선스**

- 원본: https://github.com/google/cluster-data/blob/master/ClusterData2011_2.md
- 2011년 5월의 Borg 클러스터 기록이다. 데이터 README는 29일·약 12.5k 머신으로 설명하지만, Tirmazi et al.의 비교 표는 30일·12.6k 머신으로 보고한다. 이 source-level 차이는 조용히 하나로 합치지 말고, 실제 내려받은 release의 행·시각 범위를 기준으로 기록한다.
- 압축 데이터 크기는 약 41GB다.
- 데이터와 문서는 CC BY 라이선스로 공개되어 있고, 다운로드 전에 Google의 관련 mailing list 가입과 사유 입력이 요구된다.
- 원본 설명의 우선순위는 0~11이라고 쓰여 있고 큰 숫자가 더 중요하다고 설명하지만, 같은 문단에서 12를 monitoring priority라고도 적는다. 따라서 우선순위 값 범위에는 문서 내부 불일치가 있다. 원본을 내려받아 실제 값 분포를 확인해야 한다.

**검증 가능한 것**

- 작업/태스크의 도착·대기·실행 이벤트와 우선순위 값의 관계
- 29일의 실제 클러스터 부하에서 높은 우선순위와 낮은 우선순위의 대기 차이
- 우선순위 클래스별 작업량과 자원 사용량 분포

**알려진 결함과 한계**

- 디스크 시간 비율 데이터는 모니터링 시스템 변경 때문에 처음 약 14일에만 존재한다.
- trace에 포함되지 않은 머신에서 주로 실행된 일부 작업은 의도적으로 제외되었다. 포함된 머신의 task-seconds 기준 영향은 약 0.003%라고 원본이 보고한다.
- 약 70개 작업은 job event는 있지만 task event가 없다. 원본은 대부분 태스크가 비활성화된 상태였기 때문일 수 있다고 설명한다.
- task event의 약 0.013%, job event의 약 0.0008%에 missing info가 있고, scheduling event 기록은 0.05% 미만, resource usage 측정은 1% 미만이 누락된 것으로 추정한다.
- 일부 CPI/MAI 측정은 하드웨어에서 가능한 범위를 벗어나며, 원본은 측정 시스템 버그를 원인으로 든다.
- 자동차 물류의 트럭·품목·BOM·납기·도크는 없다.

원본의 알려진 이상치와 수치는 데이터 설명에 직접 기재되어 있다: https://github.com/google/cluster-data/blob/master/ClusterData2011_2.md

### 3.2 Google Borg ClusterData 2019 — 가장 유용한 우선순위 이벤트 자료

**접근·규모·라이선스**

- 데이터 설명: https://github.com/google/cluster-data/blob/master/ClusterData2019.md
- 이벤트 스키마: https://github.com/google/cluster-data/blob/master/clusterdata_trace_format_v3.proto
- Muhammad Tirmazi, Adam Barker, Nan Deng, Md E. Haque, Zhijing Gene Qin, Steven Hand, Mor Harchol-Balter, John Wilkes, 2020, “Borg: the next generation,” Proceedings of EuroSys ’20. https://doi.org/10.1145/3342195.3387517
- 2019년 5월 31일간, 8개 Borg cell, 약 96.4k 머신, priority value 0~450을 포함한다. 작업 의존성, batch queueing, vertical scaling 등 2011 trace에 없던 기능도 기록한다.
- 압축 크기는 약 2.4 TiB다. BigQuery 기반으로 접근한다.
- 원본 데이터와 문서는 CC BY 4.0 조건을 명시한다. 접근에는 관련 mailing list 절차가 있다.

**기아 분석에 유용한 이벤트 의미**

- SUBMIT: 스케줄러에 제출
- QUEUE: 배치 스케줄러가 현재 스케줄링 비대상으로 표시
- ENABLE: 스케줄링 가능 상태로 전환
- SCHEDULE: 실행 시작
- EVICT: 높은 우선순위 작업 또는 자원 overcommit 때문에 실행 해제
- FAIL: 실패에 따른 실행 해제
- FINISH: 정상 완료
- KILL: 사용자 취소 또는 의존 작업 종료에 따른 취소
- LOST: 데이터 누락으로 종료 시각/원인을 식별할 수 없는 상태
- UPDATE_PENDING: 대기 중 priority 또는 자원 요구량 변경
- UPDATE_RUNNING: 실행 중 변경

이 정의는 이벤트 스키마의 주석에 직접 있다: https://github.com/google/cluster-data/blob/master/clusterdata_trace_format_v3.proto

따라서 다음 지표를 재구성할 수 있다.

\[
W_i=t_{\mathrm{SCHEDULE},i}-t_{\mathrm{ENABLE},i}
\]

단, QUEUE/ENABLE 전환이 여러 번 발생하면 최초 SUBMIT부터 단순히 한 번 빼지 말고, 각 eligible episode를 분리해야 한다. UPDATE_PENDING은 대기 중 요구량이나 scheduling class가 바뀌었음을 뜻하므로 상태 변경으로 기록해야 한다. EVICT는 높은 priority뿐 아니라 자원 overcommit도 원인이므로, 이를 곧바로 낮은 priority 작업의 기아로 분류하면 안 된다. LOST는 정상 완료로 간주하면 안 된다.

**중요한 스키마 구분**

2019 trace의 scheduling_class는 머신에서 실행될 때의 CPU latency sensitivity이며, cluster-level scheduling priority와 동일하지 않다. 스키마 주석이 두 값을 명시적으로 구분한다. priority 필드와 scheduling_class 필드를 하나의 우선순위 변수로 합치면 잘못된 분석이 된다. 원본: https://github.com/google/cluster-data/blob/master/clusterdata_trace_format_v3.proto

**논문에서 확인되는 부하 특성**

Tirmazi et al.은 상위 1% 작업이 전체 자원의 99% 이상을 소비하는 극단적 heavy-tail과 클러스터 간 큰 차이를 보고한다. 이는 한두 개의 평균 부하 시나리오로 정책을 평가하지 말고, 소수의 대형 작업과 다수의 작은 작업이 섞인 분포를 포함해야 한다는 근거다. 다만 이 수치는 데이터센터 컴퓨팅의 결과이지 트럭 운송의 권장 파라미터가 아니다. 논문: https://doi.org/10.1145/3342195.3387517

**한계**

- 2.4 TiB 규모와 BigQuery 접근 비용·환경이 부담이다.
- 원본 논문은 end-user data, data access, storage access pattern을 포함하지 않는다고 설명한다.
- 이 데이터는 스케줄링 이벤트를 제공하지만, 모든 내부 정책 판단 사유나 대체 후보 행동을 제공하지 않는다.
- 작업 의존성과 자원 overcommit을 포함하지만, 자동차 BOM과 공급처 재고를 대체하지 못한다.
- 공개 논문은 2011과 2019 trace의 우선순위 값 범위가 각각 0~11, 0~450임을 비교한다. 서로 다른 trace의 숫자를 같은 점수 척도로 직접 비교하지 않는다.

### 3.3 Google Cluster_ML_Ready — 재현용 요약 패키지

- 저장소: https://github.com/dshahmirzad/Cluster_ML_Ready
- 저장소 라이선스: MIT. 원본 Google trace 데이터의 라이선스는 별도로 CC BY 4.0이므로, MIT가 원본 데이터 권리를 대체하지 않는다.
- README는 Google 2019의 8개 클러스터, 14,126개 Parquet chunk, 원본 instance_events 약 163GB를 대상으로 파일별 이벤트 수를 정리했다고 설명한다.
- 공개 패키지는 개별 작업 이벤트를 모두 제공하는 데이터셋이 아니라, 파일 단위 이벤트 수와 집계 요약을 재현하기 위한 보조 자료다.
- 저장소에 포함된 요약 파일의 전체 크기는 README에서 **not found**다.

**가능한 검증:** 클러스터/파일별 SUBMIT, QUEUE, ENABLE, SCHEDULE 등의 이벤트 규모가 어떻게 달라지는지, 파일 분할과 집계 결과가 일치하는지 확인할 수 있다.

**불가능한 검증:** 개별 요청의 정확한 대기시간, 요청별 priority와 서비스 결과, 특정 요청의 연속 미서비스 횟수는 파일별 집계만으로 재구성할 수 없다. 기아율의 직접 계산 자료로 쓰면 안 된다.

### 3.4 Alibaba Cluster Trace v2018 — 의존성과 자원 변동을 보는 보조 자료

- 원본: https://github.com/alibaba/clusterdata/blob/master/cluster-trace-v2018/trace_2018.md
- 4,000대 머신과 8일간의 Alibaba production cluster trace다.
- 6개 테이블을 제공하며 batch_instance, batch_task, container_meta, container_usage, machine_meta, machine_usage 등이 포함된다.
- 원본 문서는 단일 압축본 약 48~49GB, 압축 해제 후 약 280GB 규모를 설명한다. 단일 통합 압축본과 개별 테이블 압축본은 대체 다운로드 방식이므로 둘을 합산해 두 번 내려받지 않는다.
- 원본 저장소에 별도 LICENSE 파일은 확인되지 않았고, trace 문서에서 명시적 데이터 라이선스는 **not found**다. 공개 다운로드가 가능하다는 사실만으로 상업적 재배포 권리를 추정하지 않는다.

**검증 가능한 것**

- batch task의 의존 관계와 DAG 형태
- 컨테이너·머신의 CPU 및 메모리 사용 패턴
- batch workload와 online container workload의 혼합
- resource request와 actual usage 사이의 차이

**알려진 데이터 품질 주의**

- 사용량 값은 0~100 범위로 정규화되어 있고, -1 또는 101은 잘못된 값/유효하지 않은 측정으로 설명된다.
- timestamp 0은 trace 범위 밖의 값을 의미할 수 있으므로 일반적인 실제 시각으로 해석하지 않는다.
- task_name에 포함된 정보로 task dependency를 재구성하는 방식이 문서화되어 있다.
- 문서는 known issues를 비워 두었지만, 이는 독립적인 데이터 품질 검증을 의미하지 않는다.
- 명시적인 priority class와 작업별 due date는 이 trace 설명에서 **not found**다.

따라서 이 자료는 BOM과 유사한 선후행 의존성을 가진 작업량을 만들거나 자원 사용 변동을 스트레스 테스트하는 데는 유용하지만, aging이나 priority starvation을 직접 검증하는 데이터셋은 아니다.

### 3.5 Alibaba GPU Cluster Trace 2026 — 우선순위 클래스가 있는 최신 자료

- 논문: Suyi Li, Lingyun Yang, Haoxuan Yu, Sheng Yao, Tianyuan Wu, Xiaoxiao Jiang, Hanfeng Lu, Kangjin Wang, Chenhao Wang, Shenglin Xu, Lun Wang, Qingyang Duan, Shenghao Liang, Xiu Lin, Meng Zhang, Wenchao Wu, Yinghao Yu, Guodong Yang, Liping Zhang, Wei Wang, 2026, “Heterogeneity at Hyperscale: Characterization and Scheduling of Large Production AI Clusters at Alibaba,” 20th USENIX Symposium on Operating Systems Design and Implementation (OSDI ’26), pp. 2187–2203. https://www.usenix.org/conference/osdi26/presentation/li-suyi
- 저장소: https://github.com/alibaba/clusterdata/tree/master/cluster-trace-gpu-v2026
- 데이터 다운로드 설명: https://github.com/alibaba/clusterdata/blob/master/cluster-trace-gpu-v2026/docs/data_download.md
- 스키마: https://github.com/alibaba/clusterdata/blob/master/cluster-trace-gpu-v2026/docs/schema.md

**규모와 접근**

6개월 trace이며, 155,410개 GPU, 37,707대 서버, 81개 부서의 workload를 포함한다. 데이터 설명의 압축 파일 크기는 다음과 같다.

| 테이블 | 압축 파일 크기 |
|---|---:|
| pod_hourly | 351,803,513,445 bytes |
| server_hourly | 3,080,121,387 bytes |
| network_hourly | 203,904,100 bytes |
| job_execution_summary | 1,188,295,031 bytes |
| 합계 | 356,275,833,963 bytes, 약 356.3 GB |

pod_hourly는 185일 범위를 다루지만 network_hourly는 day 109~115의 7일만 제공된다. 데이터 라이선스는 저장소 root의 LICENSE 및 해당 trace 문서에서 **not found**다. 따라서 재사용 전에 Alibaba에 데이터 이용 조건을 확인해야 한다.

**우선순위와 대기 필드**

스키마는 priority_class를 HP, LP, Other로 나눈다. HP는 guaranteed-resource workload, LP는 유연한 여유 용량을 활용하는 낮은 우선순위 workload로 설명된다. pod_hourly에는 state_public, schedule_delay_sec, ready_delay_sec 등이 있다. 원본 스키마: https://github.com/alibaba/clusterdata/blob/master/cluster-trace-gpu-v2026/docs/schema.md

**가능한 검증**

- HP/LP/Other별 스케줄링 지연 분포 비교
- 낮은 우선순위 작업이 높은 우선순위 부하가 커질 때 어떤 지연을 겪는지 비교
- 자원 이질성과 fragmentation이 실제 실행 가능 용량에 미치는 영향 확인
- 고우선순위 보장과 낮은 우선순위 opportunistic capacity 사용의 차이 확인

**한계와 결함**

- pod_hourly는 시간별 스냅샷이다. 매 스케줄러 결정 시점의 전체 후보 행동과 선택 이유를 기록한 이벤트 로그가 아니다.
- schedule_delay_sec와 ready_delay_sec 필드는 존재하지만, 스키마 설명만으로는 모든 필드의 정확한 시작·종료 이벤트 정의를 재구성하기 어렵다. 세부 의미는 **not found**다.
- ID는 익명화된 해시이며, workload_id는 source owner/workload metadata가 없는 경우 null일 수 있다.
- priority는 HP/LP/Other 세 단계다. 더 세밀한 우선순위 서열을 재구성할 수 없다.
- 네트워크 자료는 전체 6개월이 아니라 7일만 포함한다.
- 이 데이터는 GPU cluster scheduling의 자료이지 자동차 공급망 데이터가 아니다.

이 자료는 이번 조사에서 **낮은 우선순위 작업의 실제 지연 분포를 관찰할 수 있는 가장 직접적인 최신 공개 자료 중 하나**지만, 정책을 바꿔가며 같은 입력을 재생하는 완전한 counterfactual benchmark는 아니다.

### 3.6 Parallel Workloads Archive(PWA) — 대기시간 자료지만 제출 시각을 맹신하면 안 됨

- 아카이브: https://www.cs.huji.ac.il/labs/parallel/workload/
- 데이터 품질 분석 논문: Dror G. Feitelson, Dan Tsafrir, Shlomi Krakov, 2014, “Experience with using the Parallel Workloads Archive,” Journal of Parallel and Distributed Computing 74(4), 2967–2982. https://dants.github.io/papers/pwaexp-jpdc-2014.pdf
- 여러 HPC 시스템의 실제 job log를 Standard Workload Format(SWF) 등으로 제공한다. 기록 기간은 1990년대부터 2012년 전후까지이며, 시스템별 job 수와 로그 완전성이 다르다.
- KTH SP2 로그는 28,489 jobs, SHARCNET 로그는 1,195,242 jobs 등 시스템별 규모 차이가 크다.
- 데이터 라이선스는 아카이브 설명과 논문에서 **not found**다.

**검증 가능한 것**

- 제출, 시작, 종료, 대기시간, 실행시간, 사용 프로세서 수 등 HPC job queue의 장기 분포
- 사용자별·시스템별 대기시간의 편차
- 긴 꼬리의 실행시간과 대기시간을 가진 작업의 스트레스 입력

**결정적인 데이터 결함**

Feitelson et al.은 KTH SP2의 관리자가 작업의 우선순위를 높이기 위해 로그의 제출 시각을 조작한 사례를 보고한다. 즉, 로그의 submit timestamp가 실제 사용자 요청 시각이나 실제 queue-entry 시각과 일치하지 않을 수 있다. 이 로그에서 제출 시각을 그대로 aging의 시작점으로 쓰면 잘못된 우선순위 상승을 만들 수 있다.

논문은 또한 시스템별 로그 정의, 시스템 구성 변경, 누락 값, 음수 대기시간, 사용자 행동의 편향 등 여러 문제를 설명한다. 모든 PWA trace가 같은 결함을 갖는 것은 아니지만, 각 trace의 시스템 설명과 정제 과정을 개별 확인해야 한다.

**TAKT 적용:** ready tick은 사용자가 기록한 생성 시각이 아니라, 공급처 재고와 운송 후보 조건이 실제로 충족된 불변 이벤트로 계측한다. 요청 timestamp 변경·재전송·분할 이력을 보존하고, 원래 ready tick을 덮어쓰지 않는다.

### 3.7 Grid Workloads Archive GWA-T-10 — 큐잉 부하와 실행시간 꼬리

- 데이터셋: https://gwa.ewi.tudelft.nl/datasets/gwa-t-10
- 논문: Alexandru Iosup, Hui Li, Mathieu Jan, Shanny Anoep, Catalin Dumitrescu, Lex Wolters, Dick H.J. Epema, 2008, “The Grid Workloads Archive,” Future Generation Computer Systems 24(7), 672–686. 데이터셋/아카이브 설명: https://gwa.ewi.tudelft.nl/
- GWA-T-10은 약 1년간 10개 사이트, 6,828 CPUs, 약 1.2 million jobs를 기록한 trace로 설명된다.
- 평균 도착률은 약 127 jobs/hour이며, 평균 실행시간은 31,964초, 표준편차는 117,088초로 보고된다. 실행시간 분포의 긴 꼬리를 스트레스 테스트하는 데 유용하다.
- GWF 형식 약 15MB, SQLite 버전 약 18MB로 공개된다. 데이터 사용 시 acknowledgment/citation이 요구된다.
- 별도의 명시적 데이터 라이선스는 **not found**다.

**가능한 검증:** 도착률 변화, 긴 실행시간, 큐 대기시간, 사용자별 부하, queue identifier의 영향을 분석할 수 있다.

**불가능한 검증:** 공개 GWF 필드의 QueueID는 사이트별 큐 식별자이지 모든 사이트에 공통인 우선순위 척도가 아니다. 작업의 due date와 자동차 공급망의 BOM·운송 경로는 없다. 따라서 priority aging의 직접 정답지로 사용할 수 없다.

### 3.8 MAWI Traffic Archive — 네트워크 패킷 도착 패턴

- 아카이브: https://mawi.wide.ad.jp/mawi/
- FAQ: https://mawi.wide.ad.jp/mawi/faq.html
- 논문: Kenjiro Cho, Koushirou Mitsuya, Akira Kato, 2000, “Traffic Data Repository at the WIDE Project,” USENIX 2000 FREENIX Track.
- daily packet trace를 공개한다. 파일별 크기와 통일된 전체 데이터 크기는 FAQ에서 **not found**다. 명시적인 오픈 데이터 라이선스도 **not found**다. 원본은 연구 목적의 접근을 설명하며, 비익명화 자료는 별도 연구 요청이 필요하다고 밝힌다.

**가능한 검증**

- 패킷 도착 burst와 packet size 분포를 네트워크 큐에 재생
- strict priority, WRR, rate policing 구현의 부하 스트레스
- 높은 우선순위 입력이 지속될 때 낮은 우선순위 큐의 대기시간이 어떻게 변하는지 실험

**알려진 측정 한계**

- FAQ는 router port mirroring과 일반 PC/NIC 캡처 때문에 패킷이 누락될 수 있다고 설명한다.
- NTP 기반 timestamp는 보통 sub-millisecond 수준이나 congestion 시 더 나빠질 수 있다.
- 비대칭 라우팅 때문에 한 방향 패킷만 보일 수 있다.
- 연구용 ICMP probing이 trace의 주소·패킷 분포를 크게 바꿀 수 있다.
- daily trace의 익명화 매핑은 해당 trace 안에서만 일관되며, DITL 자료는 별도 범위를 갖는다.
- 2023년 samplepoint-F에 10Gbps BBIX 링크가 추가되어, 서로 다른 연도의 traffic mix를 동일한 네트워크 구성으로 간주하면 안 된다.

MAWI는 네트워크 입력 부하 자료이지 스케줄러의 priority label, queue state, 대기시간, 서비스 결정 기록이 아니다. 따라서 arrival trace 재생용으로만 사용한다.

### 3.9 Solomon 및 Homberger–Gehring VRPTW 인스턴스

- Solomon 원 논문: Marius M. Solomon, 1987, “Algorithms for the Vehicle Routing and Scheduling Problems with Time Window Constraints,” Operations Research 35(2), 254–265. https://doi.org/10.1287/opre.35.2.254
- Homberger, Jörg, and Hermann Gehring, 1999, “Two Evolutionary Metaheuristics for the Vehicle Routing Problem with Time Windows,” INFOR 37(3), 297–318. https://doi.org/10.1080/03155986.1999.11732386. 이 논문은 문헌의 58개 문제(100~417 customers)를 실험했다고 보고한다. 따라서 이 논문의 58개 테스트 문제와 DIMACS에서 사용하는 356개 Solomon/Homberger–Gehring benchmark corpus를 동일한 파일 묶음으로 간주하면 안 된다.
- SINTEF Solomon benchmark page: https://www.sintef.no/projectweb/top/vrptw/100-customers/
- SINTEF 1000-customer page: https://www.sintef.no/projectweb/top/vrptw/1000-customers/
- Solomon benchmark는 100 customers의 고전적 VRPTW instance 56개를 포함하며, C1/C2/R1/R2/RC1/RC2 계열의 시간창·좌표·수요·서비스시간을 사용한다.
- Homberger–Gehring 확장 benchmark는 100~1000 customer 규모를 포함한다. 1000-customer 페이지는 6개 계열에 각 10개, 즉 60개 instance를 제공한다. DIMACS 2021 VRPTW Challenge는 Solomon 및 Homberger–Gehring 계열을 포함한 356개 instance를 사용한다.
- 공개 instance의 파일 크기와 각 원본 데이터의 명시적 라이선스는 SINTEF 페이지에서 **not found**다.

**가능한 검증**

- 차량 용량, 고객 시간창, 경로 길이, 서비스시간을 만족하는지
- 후보 route generator의 계산 정확도와 확장성
- static route optimization의 기준 성능

**불가능한 검증**

- 온라인으로 새 요청이 들어오는 상황의 starvation
- 저점수 공급처가 반복적으로 밀리는지
- 여러 품목이 동시에 있어야 배치가 시작되는 BOM 제약
- 공급처 재고, 중간 공장, 트럭 운전자 휴식, 도크 큐, 실제 생산 정지 비용

**알려진 benchmark 비교 주의:** SINTEF는 일부 기존 best-known solution이 낮은 수치 정밀도로 인해 잘못된 비용을 보였다고 설명한다. 또한 일부 exact method는 차량 수 최소화 후 거리 최소화가 아니라 거리만 최소화하는 목적을 사용한다. 따라서 Solomon/Homberger의 숫자를 비교할 때는 거리 반올림, 정밀도, 목적함수를 함께 고정해야 한다. SINTEF 설명: https://www.sintef.no/projectweb/top/vrptw/

---

## 4. 오픈소스 구현과 재현 도구

### 4.1 Linux sched_ext — OS 스케줄러 구현 참고

- 커널 문서: https://docs.kernel.org/scheduler/sched-ext.html
- 예제 소스: https://github.com/torvalds/linux/tree/master/tools/sched_ext
- scx_qmap: https://github.com/torvalds/linux/blob/master/tools/sched_ext/scx_qmap.bpf.c
- scx_simple: https://github.com/torvalds/linux/blob/master/tools/sched_ext/scx_simple.bpf.c
- 커널 소스는 GPL-2.0 계열 라이선스다. 개별 파일의 SPDX header를 확인해야 한다.

scx_qmap 예제는 다섯 개 FIFO queue를 두고 높은 큐에 더 많은 dispatch를 주는 예제다. scx_simple은 FIFO 또는 virtual-time 기반 간단한 동작을 보여준다. 이 예제들은 aging 정책 자체를 제공하는 것이 아니라, 커널 실행 큐의 우선순위 구조를 실험할 수 있는 코드다.

**TAKT에 유용한 점:** 낮은 우선순위 요청이 계속 밀리는 CPU scheduler 실험을 실제 커널에서 재현하고, queue promotion 또는 wait-time-based promotion을 직접 추가할 수 있다.

**한계:** 커널 runnable task는 CPU 실행시간을 경쟁하지만, 트럭 운송은 여러 자원과 경로를 동시에 점유한다. 커널 코드를 트럭 dispatch score로 직접 옮기면 안 된다. 이 자료는 OS scheduler의 큐·계측·실행 실험 참고용이다.

### 4.2 Ciw — queueing network와 aging 기준 모델

- 저장소: https://github.com/CiwPython/Ciw
- 라이선스: MIT. https://github.com/CiwPython/Ciw/blob/master/LICENSE.txt
- 문서: https://ciw.readthedocs.io/
- priority class 변경 예시: https://ciw.readthedocs.io/en/latest/Guides/CustomerClasses/change-class-while-queueing.html
- 시뮬레이션 실무 문서: https://ciw.readthedocs.io/en/latest/Background/simulationpractice.html
- 논문: Geraint Palmer, Vincent A. Knight, Paul Harper, Asyl Hawa, 2019, “Ciw: An open source discrete event simulation library,” Journal of Simulation 13(1), 68–82. https://doi.org/10.1080/17477778.2018.1473909

Ciw는 다중 고객 클래스와 queueing network를 구성할 수 있고, 대기 중 class change를 이용해 단계형 aging을 구현할 수 있다. custom service discipline을 사용하면 현재 시각과 대기 고객 속성으로 우선순위를 재계산하는 방식도 구현할 수 있다.

문서 예시는 낮은 우선순위 클래스가 1.5 time units 대기하면 높은 우선순위 클래스로 바뀌는 형태다. 이 값은 기능 예시이며, 자동차 물류에서 쓸 수 있는 실측 임계값은 **not found**다.

Ciw는 단일 병목 큐와 소규모 queueing network에서 다음을 확인하는 독립 기준 모델로 추천한다.

- strict priority에서 낮은 클래스가 얼마나 오래 기다리는지
- 대기 중 클래스 승격이 실제로 queue order를 바꾸는지
- 같은 random seed로 정책 간 대기시간 차이를 재현하는지
- run 종료 시 아직 대기/서비스 중인 고객을 어떻게 계측하는지

Ciw의 simulation practice 문서는 반복 실행, warm-up, 종료 시점에 아직 완료되지 않은 고객 기록의 처리 등을 다룬다. TAKT의 finite horizon에서도 완료된 주문만 집계하지 말고, 종료 시점의 open request를 censored observation으로 남겨야 한다.

### 4.3 INET / OMNeT++ — 네트워크 priority와 WRR 기준 구현

- INET 문서: https://inet.omnetpp.org/docs/users-guide/ch-queueing.html
- PriorityScheduler source: https://github.com/inet-framework/inet/blob/master/src/inet/queueing/scheduler/PriorityScheduler.ned
- WrrScheduler source: https://github.com/inet-framework/inet/blob/master/src/inet/queueing/scheduler/WrrScheduler.ned
- INET 코드의 라이선스 헤더는 LGPL-3.0-or-later를 사용한다.
- OMNeT++ 라이선스: https://omnetpp.org/intro/license

INET의 PriorityScheduler는 가장 높은 priority의 비어 있지 않은 입력을 우선 선택한다. 문서는 낮은 우선순위 큐가 starvation될 수 있음을 명시한다. 높은 priority 입력을 출력 링크 용량의 일부로 rate limit하는 방식도 설명한다.

WrrScheduler 예시는 weight 3:2:1을 사용한다. 문서는 패킷 크기가 같을 때 대역폭 비율도 3:2:1이 된다고 설명한다. 이 전제는 중요하다. 트럭의 운송량·운행시간·경로 길이가 서로 다르면 stop count 또는 delivery count를 WRR weight로 쓰는 것은 실제 서비스량의 비율을 보장하지 않는다. 물류에서는 pallet-equivalent, truck-minute, 유효 운송 용량 등 비교 가능한 서비스 단위를 먼저 정해야 한다.

**라이선스 주의:** INET 코드의 LGPL과 OMNeT++ 실행 기반의 라이선스는 별개다. OMNeT++의 Academic Public License는 비상업적 학술 이용 조건을 포함하며, 상업적 사용에는 별도 상업 라이선스가 필요할 수 있다. TAKT 상업 제품에 넣을 경우 INET 코드 라이선스만 보고 결정하지 말고 OMNeT++ 조건까지 검토해야 한다.

### 4.4 PyVRP — route feasibility와 route cost 기준

- 코드: https://github.com/PyVRP/PyVRP
- 라이선스: MIT. https://github.com/PyVRP/PyVRP/blob/main/LICENSE
- benchmark 문서: https://pyvrp.org/setup/benchmarks.html
- instance repository: https://github.com/PyVRP/Instances
- 논문: Niels A. Wouda, Leon Lan, Wouter Kool, 2024, “PyVRP: a high-performance VRP solver package,” INFORMS Journal on Computing 36(4), 943–955. https://doi.org/10.1287/ijoc.2023.0055

PyVRP는 vehicle capacity, time windows, heterogeneous fleet 등 정적 VRP/VRPTW 제약을 가진 route optimization 기준으로 사용할 수 있다. 다만 open-source core의 기능과 Enterprise 기능을 구분해야 한다. driver break/HOS 자동 계획과 fairness constraints는 Enterprise 기능으로 표시되어 있으므로, 오픈소스 버전만으로 TAKT의 운전자 휴식 법규와 저점수 요청 기아를 완전히 검증할 수 있다고 가정하면 안 된다. 기능 구분: https://pyvrp.org/

PyVRP benchmark 페이지는 best-known solution 대비 평균 gap을 10 seeds로 보고한다. 2026-01-15의 v0.13.0 결과는 CVRP 0.31%, VRPTW 0.63%, PCVRPTW 0.16%, MDVRPTW 0.69%, VRPB 0.55%, HFVRP 0.53%, MTVRPTWR 0.33%다. 이 값은 route optimization의 기준 성능이지, starvation metric이 아니다. 출처: https://pyvrp.org/setup/benchmarks.html

**재현성 관련 주의**

- v0.13.0에서 MDVRPTW benchmark stopping criterion을 1시간으로 변경했다. 이전 버전의 수치와 직접 비교하면 안 된다.
- PCVRPTW는 v0.7.0 이전 parsing error 때문에 과거 결과가 잘못되어 수정되었다.
- Google OR-Tools 비교는 seed를 설정할 인터페이스가 없어 1 seed 결과만 보고한다. PyVRP의 10-seed 평균과 직접 동등 비교하면 안 된다.
- best-known solution은 갱신될 수 있으므로 benchmark 버전과 BKS snapshot을 함께 고정해야 한다.

### 4.5 재현 패키지의 역할 구분

| 패키지/도구 | 재사용 목적 | 라이선스·크기 | 검증하지 못하는 것 |
|---|---|---|---|
| Ciw | priority queue와 class aging의 독립 DES 기준 | MIT 코드, 패키지 크기 not found | 트럭 경로·BOM·운전자 법규 |
| INET | strict priority, WRR, rate policing 비교 | INET LGPL-3.0-or-later; OMNeT++ 비상업 라이선스 주의 | 자동차 운송의 다중 자원 제약 |
| Linux sched_ext | OS runnable queue의 실제 실행 동작 | Linux 커널 GPL-2.0 계열 | 생산·물류 의미의 delivery fairness |
| PyVRP | 정적 route feasibility와 비용 비교 | MIT core; benchmark instance의 개별 원본 라이선스는 별도 확인 | 온라인 queue starvation |
| Cluster_ML_Ready | Google trace 이벤트 규모 요약 재현 | MIT 코드; 원본 Google data는 CC BY 4.0; 패키지 총 크기 not found | 요청별 대기시간과 정책 반사실 |
| PyVRP Bench | seed·runtime·BKS를 고정한 solver benchmark | 공개 코드; 저장소의 명시적 LICENSE는 not found | priority aging·service guarantee |

---

## 5. 공개 벤치마크와 경진대회

### 5.1 DIMACS 2021 Vehicle Routing Problem with Time Windows Challenge

- 공식 challenge: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/vrp-with-time-windows
- 규칙 PDF: https://dimacs.rutgers.edu/files/8516/3848/0275/VRPTW_Competition_Rules.pdf
- controller 코드: https://github.com/laser-ufpb/VRPTWController
- 356개의 기존 VRPTW instance를 포함하며, Solomon 및 Homberger–Gehring 계열의 정적 시간창 문제를 사용한다. Phase 2에서는 depot 위치를 바꾼 300개의 새로운 instance를 추가한다.
- 인스턴스는 고객 수에 따라 1,800초, 3,600초, 7,200초 등의 시간 제한을 사용한다.
- 이 challenge의 목적은 최대 차량 수 제약 아래 총 이동거리를 최소화하는 정적 VRPTW다. SINTEF의 일부 BKS 표처럼 차량 수 최소화 후 거리 최소화를 하는 계층적 목적과 다르므로 점수를 직접 비교하지 않는다.
- challenge의 거리 계산은 Euclidean distance를 소수점 첫째 자리까지 내림하는 규칙을 사용한다. 원본 Solomon/Homberger 구현과 정밀도 차이를 통제해야 한다.
- 데이터와 controller는 공개되어 있지만, instance 및 controller의 명시적 재배포 라이선스는 이번 조사에서 **not found**다.

Challenge의 primal integral은 시간에 따른 incumbent solution 품질을 평가한다. 다음과 같이 쓸 수 있다.

\[
PI=100\left[
\frac{
\sum_{i=1}^{n}v_{i-1}(t_i-t_{i-1})
+v_n(T-t_n)
}{
T\cdot BKS
}-1
\right]
\]

- \(T\): solver 시간 제한
- \(t_i\): i번째 개선 해를 찾은 시각
- \(v_i\): 시각 \(t_i\) 이후 incumbent objective
- \(BKS\): best-known solution
- 초기 incumbent 값은 challenge 규칙에 정의된 초기 상한을 사용한다.

이 지표는 제한 시간 안에서 얼마나 빨리 좋은 route를 찾는지를 평가한다. 낮은 priority 요청이 얼마나 오래 기다리는지, 모든 공급처 레인이 최소 서비스를 받는지, BOM 부족으로 생산이 멈추는지는 평가하지 않는다.

### 5.2 경진대회로 확인되는 것과 확인되지 않는 것

| 항목 | DIMACS VRPTW | TAKT의 기아 방지 |
|---|---|---|
| 정적 고객 시간창 | 검증 가능 | 일부 전이 가능 |
| 차량 용량·경로 거리 | 검증 가능 | 일부 전이 가능 |
| 제한 시간 내 route 품질 | primal integral로 검증 | 정책 실행시간 비교에 참고 |
| 온라인 요청 도착 | 기본 benchmark에는 없음 | 핵심 |
| 요청별 priority·age | starvation score 없음 | 핵심 |
| BOM의 all-components gate | 없음 | 핵심 |
| 공급처 재고와 다중 공장 | 없음 | 핵심 |
| 운전자 휴식·법규 | benchmark 기본 제약과 다름 | 핵심 |
| max wait / starvation rate | scoring 항목 아님 | 핵심 |

이번 조사 범위에서 **aging·guaranteed service·leximin을 낮은 우선순위 운송 요청의 starvation rate로 직접 평가하는 공개 경진대회는 not found**다. 기존 Q138 일반 조사에 이미 소개된 ORTEC/NeurIPS VRP 대회는 이번 자료 관점에서 반복하지 않는다.

---

## 6. 수치와 전이 가능성

| 공개 근거 | 보고된 수치 | 무엇에 쓸 수 있나 | TAKT로 직접 옮길 수 없는 이유 |
|---|---|---|---|
| Google Borg 2011 | 데이터 README 29일·약 12.5k machines, Borg 논문 표 30일·12.6k machines, 41GB compressed, priority 0–11이라고 기재하면서 12 monitoring도 언급 | priority·대기 이벤트 분석 | priority range 문서 불일치, 트럭 제약 없음 |
| Google Borg 2019 | 31일, 8 cells, 96.4k machines, priority 0–450, 2.4TiB | 우선순위별 queue wait와 heavy-tail 부하 | 데이터센터 자원 배치와 트럭 운송은 서비스 단위가 다름 |
| Alibaba GPU 2026 | 6개월, 155,410 GPUs, 37,707 servers, HP/LP/Other, 약 356.3GB 압축 파일 합계 | HP/LP 대기 차이와 자원 이질성 | hourly snapshot 중심, 정책 결정 로그가 아님 |
| Alibaba trace 2018 | 4,000 machines, 8일, 약 48–49GB compressed, 약 280GB extracted | 의존성·자원 변동 | 명시적 priority label not found |
| GWA-T10 | 10 sites, 6,828 CPUs, 약 1.2M jobs, 평균 127 jobs/hour, 평균 runtime 31,964초, 표준편차 117,088초 | 긴 꼬리의 대기·실행시간 스트레스 | 보편적 priority semantics와 due date 없음 |
| PWA | 시스템별 약 28k~1.2M jobs 규모 사례, 1990s~2012 로그 | 장기 queue wait 분포 | submit timestamp 조작 사례와 시스템별 로그 정의 |
| Ciw class change 예시 | 1.5 simulation time units 후 class promotion | 구현 동작 테스트 | 실측 물류 임계값이 아님 |
| INET WRR 예시 | weight 3:2:1 | 동일 크기 packet의 서비스 비율 | 트럭 route/시간/적재량은 동일 크기가 아님 |
| DIMACS 2021 | 356 static instances, phase 2에 300 new instances | route feasibility와 anytime route quality | starvation objective 없음 |
| PyVRP v0.13.0 | 10 seeds, VRPTW average gap 0.63% 등 | solver regression test | route optimality gap은 기아율이 아님 |

**수치 결론**

- 공개 자료에서 자동차 inbound logistics의 aging slope \(\alpha\), max age \(G\), service floor \(R_g\)에 대한 검증된 보편 범위는 **not found**다.
- Ciw의 1.5 time units와 INET의 3:2:1은 문서 예시값이다. 운영 파라미터로 전용하면 안 된다.
- RFC 2212의 \(r,b,R,C,D\)는 네트워크 패킷 단위다. 숫자 범위는 네트워크 표현 범위이지 트럭 서비스율의 추천 범위가 아니다.
- Google/Alibaba의 priority value는 각 시스템 내부 의미를 가진다. 숫자값 자체를 TAKT score에 넣지 말고, priority class별 workload와 대기시간 분포를 부하 생성에 사용한다.

---

## 7. TAKT에서 재현할 검증 실험

### 7.1 실험 질문

“기존 dispatch score가 낮은 상류 공급처 요청을 반복해서 밀어내는 상황에서, 보호 규칙이 실행 가능한 요청의 무서비스 연속 구간을 제한하면서 총비용과 OTIF 판정 계약을 유지하는가?”

### 7.2 기준선과 비교군

같은 초기 상태, 같은 random seed, 같은 차량·재고·생산 입력을 사용해 paired run을 수행한다.

| 팔 | 정책 | 목적 |
|---|---|---|
| A0 | 현재 dispatch score, starvation guard 없음 | 기준선 |
| A1 | 기존 score + continuous aging | 단순 aging의 효과 |
| A2 | hard max-age override | 순위 보너스가 아닌 강제 보호 |
| A3 | group guaranteed-service floor | 공급처/품목 레인별 최소 서비스 |
| A4 | leximin service deficit | 가장 덜 서비스받은 레인부터 개선 |
| A5 | max-age + service floor + leximin, 기존 score는 마지막 동률 해소 | 권장 하이브리드 |
| A6 | strict priority negative control | 높은 priority 부하가 낮은 priority를 밀어내는 현상 재현 |

A0는 현재 운영 정책을 그대로 사용한다. A6은 생산 정책 후보가 아니라, strict priority starvation을 유발할 수 있는 음성 대조군이다.

### 7.3 기아를 유발하는 통제 시나리오

한 조립공장과 두 공급처를 둔다.

- 공급처 X는 멀리 있고, 낮은 value/time 점수를 받는 희소 부품을 공급한다.
- 공급처 Y는 가까우며, 높은 점수를 받는 빈번한 부품을 공급한다.
- 조립 배치는 X와 Y의 부품을 모두 요구한다.
- Y는 반복적으로 수요가 생기며, X는 낮은 점수 때문에 dispatch 후보에서 계속 밀리도록 arrival pattern을 만든다.
- X는 공급처 재고가 있고, 매 \(K\)회 dispatch opportunity 안에 적어도 하나의 합법적 route 후보가 존재하도록 설정한다.
- 트럭 용량, 운전자 휴식, 도크, 경로 시간은 모든 후보가 실제로 지킬 수 있도록 명시한다.

이 시나리오에서 X가 물리적으로 불가능한 것이 아니라, score 때문에 선택되지 않는다는 것을 candidate log로 입증해야 한다. A0가 X를 계속 미루지 않는다면 해당 시나리오는 starvation stress test로 성립하지 않으므로 arrival mix 또는 점수 분포를 사전 등록된 범위 안에서 조정한다.

### 7.4 학습/조정 케이스와 held-out 케이스

- 정책 조정: EU-LEIPZIG 보드와 사전 지정한 seed 집합.
- held-out: BMW Spartanburg 보드. 이 보드는 threshold·weight 조정에 사용하지 않는다.
- held-out 보드에서도 동일한 rare-part bottleneck을 구성하고, 공급처·거리·트럭 가용성·작업 도착을 고정한 뒤 정책만 바꾼다.
- Google Borg 2019와 Alibaba GPU 2026의 priority mix는 bursty high-priority workload를 만드는 보조 입력으로 사용할 수 있다. 이 자료의 priority 값을 TAKT의 원점수로 복사하지 않는다.
- GWA/PWA는 긴 대기·실행시간 꼬리의 보조 분포로 사용할 수 있지만, PWA submit timestamp 조작 사례 때문에 ready tick은 내부 이벤트 계측으로 생성한다.
- Solomon/Homberger/DIMACS는 route feasibility 회귀 테스트에만 사용한다.

### 7.5 계측 항목

각 dispatch decision마다 다음을 기록한다.

- 모든 후보 행동과 feasible/infeasible 판정
- infeasible인 경우 차단 이유: source stock, truck capacity, driver rest, route, dock, delivery window 등
- 후보별로 배송 가능한 요청 ID와 수량
- 요청별 ready tick, 달력 age, feasible opportunity count
- 기존 score, age-adjusted score, service deficit, guard 발동 여부
- 선택된 행동과 선택되지 않은 보호 요청
- 배치 시작 가능 여부, line-stoppage ticks, work-order close/due 상태
- 운송비, 재고 보유비, 정지 비용, 지각 비용, OTIF
- 실행 종료 시점의 미완료 요청 수량과 age

요청 분할이나 재큐잉이 발생해도 최초 ready tick과 원래 request ID를 보존한다. 부분 배송은 누적 서비스량에 더하고, 요청을 새 요청으로 바꾸어 age를 초기화하지 않는다.

### 7.6 판정 지표

최소한 다음을 계산한다.

\[
W_{\max}=\max_i(t_{\mathrm{first\ service},i}-r_i)
\]

\[
O_{\max}=\max_i\{\text{연속으로 서비스받지 못한 feasible opportunity 수}\}
\]

\[
\mathrm{StarvationRate}=
\frac{
\#\{\text{eligible 요청 중 }A_i>G_i\text{ 또는 }O_i>M_i\}
}{
\#\{\text{평가 대상 eligible 요청}\}
}
\]

그룹 서비스율은 다음과 같이 계산한다.

\[
R_g^{\mathrm{observed}}=
\frac{\text{그룹 }g\text{가 받은 서비스 단위}}
{\text{그룹 }g\text{의 eligible opportunity 단위}}
\]

단위는 실험 전에 고정한다. 트럭 수, delivery stop 수, 팔레트 수, truck-minute를 섞어 하나의 서비스량으로 취급하지 않는다.

경제적 판정은 총비용과 OTIF를 함께 본다. 기아를 줄이더라도 기존 판정 계약의 상대 비용 한계, OTIF margin, 법적 위반 금지, 신규 blocked work order 금지를 만족하지 못하면 운영 후보로 채택하지 않는다.

### 7.7 방법을 무효화하는 결과

다음 중 하나라도 발생하면 해당 guard의 보장 주장을 무효로 판정한다.

1. **실행 가능한 저점수 요청이 사전 등록한 \(G_i\)틱 또는 \(M_i\)회 opportunity를 넘도록 배송되지 않는다.** 이는 기아 방지 자체의 실패다.
2. 어떤 backlogged group이 사전 등록한 service floor를 충족하지 못한다.
3. Leipzig에서만 통과하고 held-out Spartanburg에서 실패한다. 이는 정책이 보드에 과적합되었음을 뜻한다.
4. 기아율은 낮아졌지만 총비용 또는 OTIF가 기존 판정 계약을 위반한다.
5. 운전자 휴식·운행 법규 위반이나 신규 blocked work order가 발생한다.
6. 서비스 floor의 합이 실제 유효 용량보다 커서 모든 요청에 대한 보장이 물리적으로 불가능한데도 정책이 이를 가능하다고 표시한다.

특히 1번은 정책 자체의 무효화 조건이고, 4~5번은 경제·법규 관점에서 운영 채택을 무효화하는 조건이다.

### 7.8 finite horizon과 censored request

실행 종료 시점에 열려 있는 요청을 지각 비용 0으로 간주하면, 오래 대기한 요청을 완료하지 않는 정책이 좋아 보일 수 있다. 따라서 종료 시점의 open request는 완료된 요청과 분리해 right-censored record로 기록한다.

- 종료 시점 age
- 잔여 수량
- ready tick
- feasible opportunity count
- 차단 사유
- 아직 발생하지 않은 close-time tardiness

Ciw simulation practice 문서가 설명하는 종료 시점 미완료 고객 기록 처리와 같은 원칙을 적용한다: https://ciw.readthedocs.io/en/latest/Background/simulationpractice.html

---

## 8. 최종 권고: 공개 증거가 바꾸는 설계 결정

| TAKT에 대한 권고 | 이유 | 지원 출처 |
|---|---|---|
| ready tick과 feasible opportunity를 분리해 계측 | Borg의 ENABLE과 QUEUE는 제출과 실행 가능 상태가 다름 | https://github.com/google/cluster-data/blob/master/clusterdata_trace_format_v3.proto |
| PWA submit timestamp를 그대로 aging 시작점으로 쓰지 않음 | 실제 HPC 로그에서 priority 향상을 위한 제출 시각 조작 사례가 보고됨 | https://dants.github.io/papers/pwaexp-jpdc-2014.pdf |
| raw dispatch score에 age bonus만 더하지 말고 hard max-age guard를 둠 | aging의 순위 개선과 실제 서비스 보장은 다름 | https://ciw.readthedocs.io/en/latest/Guides/CustomerClasses/change-class-while-queueing.html |
| 그룹별 service floor를 admission control과 함께 둠 | Guaranteed Service는 예약률과 입력률 조건, 경로 요소, 지연 오차를 전제로 함 | https://www.rfc-editor.org/rfc/rfc2212 |
| WRR weight를 delivery stop 수로 정의하지 않음 | INET의 3:2:1 예시는 동일 크기 packet에서 대역폭 비율이 성립 | https://inet.omnetpp.org/docs/users-guide/ch-queueing.html |
| group leximin과 request-level age를 함께 사용 | 그룹 평균만으로 개별 요청 starvation을 막지 못함 | https://doi.org/10.1109/TNET.2007.896231 |
| Ciw를 단일 병목 queue의 독립 기준 모델로 사용 | 공개 MIT DES 구현에 priority class change와 custom discipline이 있음 | https://github.com/CiwPython/Ciw |
| INET는 연구용 네트워크 기준으로 사용하고 라이선스를 별도 검토 | INET LGPL과 OMNeT++ Academic Public License는 별도 | https://omnetpp.org/intro/license |
| PyVRP와 DIMACS는 route feasibility 회귀 테스트로만 사용 | 정적 VRPTW의 route 품질은 온라인 starvation과 다른 목표 | https://pyvrp.org/setup/benchmarks.html |
| 공개 trace로 alpha·max-age·service floor 수치를 복사하지 않음 | 공개 데이터의 단위와 서비스 구조가 트럭 물류와 다름 | https://github.com/alibaba/clusterdata/tree/master/cluster-trace-gpu-v2026 |

### 최종 판단

1. **우선 재사용할 공개 자료:** Google Borg 2019, Alibaba GPU Cluster Trace 2026, GWA-T10.
2. **대기시간의 신뢰성 검토에 사용할 자료:** PWA. 특히 submit timestamp를 신뢰하지 않는 계측 원칙을 가져온다.
3. **네트워크/OS 구현 참고:** INET의 strict priority와 WRR, Linux sched_ext, Ciw의 class change.
4. **운송 경로 회귀 테스트:** Solomon/Homberger–Gehring, DIMACS, PyVRP.
5. **TAKT에 적용할 규칙:** 요청별 hard max-age + 공급처/품목 그룹별 최소 서비스 + leximin 부족분 개선을 먼저 적용하고, 기존 경제 dispatch score는 마지막 동률 해소 기준으로 둔다.
6. **수치:** 자동차 inbound logistics에 대한 검증된 aging slope, 최대 대기 틱, 그룹별 최소 서비스율은 공개 자료에서 **not found**다. 이 값들은 Leipzig 조정 케이스와 Spartanburg held-out 케이스에서 내부 실험으로 정해야 한다.

---

## 9. 주요 원문과 공개 자료 URL

아래 URL은 본문에서 사용한 원본 데이터·논문·코드·라이선스 설명이다.

### 우선순위 및 클러스터 workload

- Google ClusterData 2011: https://github.com/google/cluster-data/blob/master/ClusterData2011_2.md
- Google ClusterData 2019: https://github.com/google/cluster-data/blob/master/ClusterData2019.md
- Google v3 trace schema: https://github.com/google/cluster-data/blob/master/clusterdata_trace_format_v3.proto
- Tirmazi et al., 2020, EuroSys ’20: https://doi.org/10.1145/3342195.3387517
- Google Cluster_ML_Ready: https://github.com/dshahmirzad/Cluster_ML_Ready
- Google data license: https://creativecommons.org/licenses/by/4.0/
- Alibaba Cluster Trace v2018: https://github.com/alibaba/clusterdata/blob/master/cluster-trace-v2018/trace_2018.md
- Alibaba GPU Cluster Trace 2026: https://github.com/alibaba/clusterdata/tree/master/cluster-trace-gpu-v2026
- Alibaba GPU data download: https://github.com/alibaba/clusterdata/blob/master/cluster-trace-gpu-v2026/docs/data_download.md
- Alibaba GPU schema: https://github.com/alibaba/clusterdata/blob/master/cluster-trace-gpu-v2026/docs/schema.md
- Li et al., 2026, OSDI ’26: https://www.usenix.org/conference/osdi26/presentation/li-suyi

### HPC workload archives와 네트워크 trace

- Parallel Workloads Archive: https://www.cs.huji.ac.il/labs/parallel/workload/
- Feitelson, Tsafrir, Krakov, 2014, JPDC: https://dants.github.io/papers/pwaexp-jpdc-2014.pdf
- Grid Workloads Archive: https://gwa.ewi.tudelft.nl/
- GWA-T-10: https://gwa.ewi.tudelft.nl/datasets/gwa-t-10
- Iosup, Alexandru; Li, Hui; Jan, Mathieu; Anoep, Shanny; Dumitrescu, Catalin; Wolters, Lex; Epema, Dick H. J., 2008, Future Generation Computer Systems 24(7), 672–686: https://doi.org/10.1016/j.future.2008.02.003
- MAWI Traffic Archive: https://mawi.wide.ad.jp/mawi/
- MAWI FAQ: https://mawi.wide.ad.jp/mawi/faq.html

### Queueing, OS, networking implementations

- Ciw source: https://github.com/CiwPython/Ciw
- Ciw MIT license: https://github.com/CiwPython/Ciw/blob/master/LICENSE.txt
- Ciw documentation: https://ciw.readthedocs.io/
- Ciw class change while queueing: https://ciw.readthedocs.io/en/latest/Guides/CustomerClasses/change-class-while-queueing.html
- Ciw simulation practice: https://ciw.readthedocs.io/en/latest/Background/simulationpractice.html
- Palmer et al., 2019, Journal of Simulation: https://doi.org/10.1080/17477778.2018.1473909
- INET queueing documentation: https://inet.omnetpp.org/docs/users-guide/ch-queueing.html
- INET PriorityScheduler: https://github.com/inet-framework/inet/blob/master/src/inet/queueing/scheduler/PriorityScheduler.ned
- INET WrrScheduler: https://github.com/inet-framework/inet/blob/master/src/inet/queueing/scheduler/WrrScheduler.ned
- OMNeT++ license: https://omnetpp.org/intro/license
- Linux sched_ext documentation: https://docs.kernel.org/scheduler/sched-ext.html
- Linux sched_ext examples: https://github.com/torvalds/linux/tree/master/tools/sched_ext
- Linux scx_qmap: https://github.com/torvalds/linux/blob/master/tools/sched_ext/scx_qmap.bpf.c
- Linux scx_simple: https://github.com/torvalds/linux/blob/master/tools/sched_ext/scx_simple.bpf.c
- RFC 2212: https://www.rfc-editor.org/rfc/rfc2212
- Radunovic and Le Boudec, 2007, IEEE/ACM Transactions on Networking: https://doi.org/10.1109/TNET.2007.896231

### VRPTW benchmark, competition, solver

- Solomon, 1987, Operations Research: https://doi.org/10.1287/opre.35.2.254
- Homberger and Gehring, 1999, INFOR 37(3), 297–318: https://doi.org/10.1080/03155986.1999.11732386
- SINTEF Solomon instances: https://www.sintef.no/projectweb/top/vrptw/100-customers/
- SINTEF 1000-customer instances: https://www.sintef.no/projectweb/top/vrptw/1000-customers/
- SINTEF VRPTW benchmark overview: https://www.sintef.no/projectweb/top/vrptw/
- DIMACS VRPTW Challenge: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/vrp-with-time-windows
- DIMACS rules: https://dimacs.rutgers.edu/files/8516/3848/0275/VRPTW_Competition_Rules.pdf
- DIMACS controller: https://github.com/laser-ufpb/VRPTWController
- PyVRP source: https://github.com/PyVRP/PyVRP
- PyVRP license: https://github.com/PyVRP/PyVRP/blob/main/LICENSE
- PyVRP benchmark documentation: https://pyvrp.org/setup/benchmarks.html
- PyVRP instances: https://github.com/PyVRP/Instances
- Wouda, Lan, Kool, 2024, INFORMS Journal on Computing: https://doi.org/10.1287/ijoc.2023.0055

### 내부 프로젝트 기준

- Q138 일반 조사(이번 보고서에서 반복하지 않은 방법론 개요): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q138/webgpt.md
- 본 보고서의 TAKT 틱, horizon, BOM gate, dispatch score 및 평가 조건은 질문에 제공된 사례 사양을 사용했다. 외부 데이터셋의 실측 사실로 간주하지 않는다.
