---
id: X003-webgpt-adjacent
question_id: X003
domain: dispatch-loading
source: webgpt-adjacent
title: 예약 보장형 백필 배차
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #3 — 상류 보충을 무조건 먼저 보내지 않고도 이미 약속한 운송 기회를 보존할 수 있는지 검증해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X003 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X003 보완 연구보고서 — 보호 약속을 가진 비선점 자원 배분: 2021–2026년의 이웃 분야와 물류판 전이

- 조사일: 2026-11-28 (KST)
- 관점: 운영연구, 제어·교란 복구, 통계·기계학습, 의료 운영, 경제학 및 공개 운송 자료. HPC 일반 역사와 기본 모형은 기존 보고서에 맡긴다.
- 선행 보고서: master의 research-loop/results/X003/webgpt.md (읽은 blob SHA 9cc33b89c593ad308d11c5643d4936e74c9c21f4), https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X003/webgpt.md .
- 방법: GitHub 플러그인으로 기존 원문 및 내부 과제 확인, 일반 채팅의 웹 검색으로 출판사·학회·저자 공개본·운영 문서 교차 확인. 독립 축소 시험을 Python으로 실제 실행. Deep Research 미사용.
- 판정 표시: [확립] 명시된 가정의 정리/수학적 귀결, [관행] 공식 구현, [실증] 해당 데이터와 비교 조건에서만 성립한 결과, [쟁점] 전이 또는 성능 보장에 제한이 있는 주장, [제안] 이 보고서의 설계, [합성] 직접 만든 시험값. not found = 이번 조사에서 확인하지 못한 증거.
- 결론 등급: **조건부 연구 가치 있음 / 실제 29대 판 채택은 미판정.** 실제 게임 엔진을 실행하지 않았고, 축소 시험은 비용과 OTIF를 대신하지 않는다.

## 0. 이번 관점이 추가하는 핵심

1. 기존 보고서는 보호 시작 시각과 예약 달력의 기본 불변식을 제안했다. 이번 연구는 이를 단순한 차량 예약이 아니라 **여러 이질 자원의 공동 미래 상태가 안전 집합 안에 남아 있는지 검사하는 문제**로 확장한다. 동일 자원을 여러 약속에 각각 가능한 것으로 세는 오류는 단순 대수 검사로 잡을 수 없다. 2023년 자원 동기화 운송 모형은 차량 경로와 공용 상하차 자원 간의 의존성을 명시한다. https://doi.org/10.1016/j.cor.2022.106118
2. HPC의 2022년 실제 운영 경험은 평균 예측의 정확도 향상이 시작 약속의 보호를 보장하지 않는다는 직접 증거다. 과소예측으로 soft walltime이 늘어나면서 기존 예약이 무효가 되고 상위 작업이 지연되었다. 이후 보수적 최근 이력 추정이 동일 replay에서 과소추정을 줄였다. https://jsspp.org/papers22/3.pdf
3. 수술실 연구에서 예비 용량과 대기 환자 사용을 함께 설계하는 방식은 이미 확정한 상류 투어에 대해 유효한 실행 기회를 보유하면서 다른 트럭을 쓰려는 목적과 닮았다. 다만 응급 수술을 위한 통계적 용량 확보와 특정 투어의 원출발 약속은 다르다. https://doi.org/10.1007/s12063-020-00172-x
4. 최근 강건 운송 연구에서는 불확실성의 크기와 동시 발생 범위를 통제하여 실행불능 위험과 추가 운송비를 함께 비교한다. 가장 큰 의미는 비용 증가 없는 무위험 정책이 항상 존재한다고 가정하지 않는 점이다. https://doi.org/10.1016/j.ejtl.2022.100099 ; https://doi.org/10.1016/j.ejor.2026.03.031
5. 새로운 29대 합성 시험에서 정확 예측일 때 모든 보호 약속을 공동 검사한 C만 두 약속을 동시에 충족했다. 그러나 일반 투어의 마감 위반 수는 늘었으며, 과소추정 및 공통 지연에는 C도 실패했다. 따라서 **보호 약속만 개선되었다고 채택하면 안 된다.** 아래 §8의 결과는 본 보고서 직접 실행값이고 실제 자동차 판의 성과가 아니다.

## 1. 연구 범위·비중복 원칙·내부 고정 조건

기존 원문은 Lifka(1995), Mu'alem & Feitelson(2001), Tsafrir 등(2007), Srinivasan 등(2002), Slurm, PWA, Batsim, 2019년 CQR, 2026년 Malabanan과 Kumar 연구 및 29대 축소 실험을 이미 다루었다. 이번에는 해당 원리/수치의 전사를 최소화하고 새 문헌과 차별되는 시험을 중심으로 삼는다. 세 seed URL은 요구에 따라 재확인하되 원문 재접속 실패는 그대로 표시한다. 기존 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X003/webgpt.md

| 동결 항목 | 조건 | 근거 |
|---|---|---|
| 실험 판 | EU-LEIPZIG 우선, 차량 29대, 24,780틱, 1틱 30초 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/X003-scout-dispatch-threads-03.md |
| 실험 정책 | 기존 판의 투어 후보 생성·배차 점수·빈 복귀 선택 유지; 예약 검사만 변경 | [제안], 현행 상태 참고 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md |
| 회계 | 정지, 닫힌 작지 지각, 차량 자체 비용, 재고·기타 비용 및 계수와 부과시점 불변 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| 법·물리 | 기존 운전·휴식·적재·도크·화물 권리 조건을 완화하지 않음 | 위 내부 요약; EU 운전 규칙 원문 https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| 실험 계약 | 외생 수요 동일, 시드 짝, 비용/OTIF 관문 및 새 막힘 금지 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q122-guardrail-metrics-acceptance.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q115-crn-under-reordered-events.md |
| 미확인 | 실험 계약의 구체 비용·OTIF 허용치, 실제 분리 트레일러 데이터, 실시간 결정 예산, 원시 29대 X003 결과 | not found. Q122는 질문이지 계약 수치 문서가 아니다. |

[제안] 상류 투어란 실제 생산/운송 그래프에 근거한 기존 분류의 적격 운송 요청이다. 고객/생산계획이 이미 요구한 시작 마감과 내부 예상 earliest start를 구별한다. 이번 신규 보고서에서 재고 목표, 도크 정책, 수요, 차량 수, 장부를 변경할 권한은 가정하지 않는다. 보호 대상의 정의를 바꾸는 실험도 별도 대안이다.

## 2. 이웃 분야 ①: 운영연구의 시간·적재·공유 자원 동기화

### 2.1 시간창 하나와 실행 가능한 공동 시간표의 차이

[실증/방법] Luciana Melchiori, Graciela Nasini, Jorge M. Montagna, Gabriela Corsano (2023), *Resources synchronization in a full truckload pickup and delivery problem: An exact approach*, Computers & Operations Research 151, 106118. https://doi.org/10.1016/j.cor.2022.106118 ; https://www.sciencedirect.com/science/article/pii/S0305054822003483 . 출판사 색인에 노출된 본문·저자 기여 및 초록 확인, 직접 접속은 차단됨. 이 연구는 배분·경로·제한된 상하차 자원의 시간 동기화를 ILP로 함께 다루고 개별 차량 경로를 독립적으로 해결할 수 없는 이유를 보여준다. 모형은 동질차량의 unpaired full truckload 일일 계획이다. 트레일러 스왑, 다품목 혼재, 자동차 BOM 및 법정 운전휴식이 포함된다는 근거는 not found.

[제안] TAKT에서는 기존의 물리·운송 검사기를 교체하지 않고 다음 집합을 추가한다.

- 자원 r: 트랙터 T, 트레일러 R, 운전자 D, 도크 K, 화물 권리 F. 각 자원은 ID를 가지며 서로 다른 상태를 갖는다. 운전자가 트랙터에 고정된 현행 판이면 그 제약을 그대로 둔다.
- 상태 x_r(t): 위치·결합·가용 여부·화물 상태·운전자 잔여시간. 자원별 점유 기간은 같을 필요가 없다. 적재 트레일러가 도크에서 대기할 때 트랙터가 독립 이동 가능하다는 것은 기존 판에서 분리 운행이 허용될 때만 적용한다.
- 실행 대안 a ∈ A_j: 투어 j를 실제 시작하고 모든 정차를 완료할 수 있는 자원 조합과 시간별 상태 전이의 증명(witness). 복수 대안은 OR 관계이며 모두 예약하는 것이 아니다.
- 약속 P_j^0: 발행 때 고정한 최신 허용 출발 틱. 현재 예측 Ŝ_j, 새 복구 목표 P_j^v, 실제 S_j와 별도 필드다.
- 자원 달력 C_r: 반개구간 [시작, 종료), 소유자, 자원 상태·확정 여부. 실제 가용은 실측 완료 이벤트로 결정한다.

이 명세는 Melchiori 등(2023)의 자원 동기화 개념과 Slurm의 자원별 시간 예약을 조합한 제안이다. https://doi.org/10.1016/j.cor.2022.106118 ; https://slurm.schedmd.com/reservations.html

### 2.2 정차 이후 상태 갱신: 잔량이 같아도 차량의 다음 능력은 다르다

[제안/수학적 정의] 정차 k에서 품목 m의 탑재 수량 q_{km}, 픽업 p_{km}, 하차 d_{km}는 품목별 수량 단위. 이전 정차 종료 B_{k-1}, 도착 A_k, 서비스 시작 L_k, 서비스 종료 B_k, 시간창 시작 e_k, 종료 l_k, 운전 τ_k, 필수 중간 휴식 b_k, 서비스 h_k는 모두 틱이다.

$$
q_{km}^{+}=q_{km}^{-}+p_{km}-d_{km}, \qquad q_{km}^{+}\ge 0.
$$

$$
A_k=B_{k-1}+\tau_k+b_k,\quad L_k=\max(A_k,e_k,K_k^{free}),\quad B_k=L_k+h_k.
$$

K_k^{free}는 다른 차량/예약의 도크 종료를 반영한 다음 가능한 서비스 틱이다. 시간창이 서비스 시작 기준이면 L_k≤l_k, 종료 기준이면 B_k≤l_k. 계획과 실제 모두 정차 후 적재, 개별 축하중·고정·접근성·화물 선행관계를 기존 검사기로 확인한다. 총 질량과 체적의 단위는 kg, m³이며, 합계 제약만으로 실제 적재 가능하다고 간주하지 않는다. 실제 차종별 물리 보정치와 축하중 데이터: not found. 위 재귀는 자원 동기화 및 확률적 PDP 연구로부터 구성한 본 연구의 단순화다. https://doi.org/10.1016/j.cor.2022.106118 ; https://doi.org/10.1016/j.ejtl.2022.100099

잔여 운전 가능량은 다음 휴식 전에 허용되는 운전 틱으로 계산한다. 현 판의 연속·일 운전 한계 540 및 1080틱을 그대로 사용한다면

$$
R_d(t)=\max(0,\min(540-c_d(t),1080-a_d(t))).
$$

c_d, a_d는 각각 현재 연속/일 누적 운전 틱. 이동 외의 작업시간, 주·2주 한계, 예외, 휴식 인정은 현행 판정기로 처리한다. 예측된 반환시각을 넘었다고 트럭을 강제로 정지시키거나 법정 휴식을 운전 가능 시간으로 바꾸지 않는다. 내부 값: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; 법령의 근거 https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ .

핵심은 투어가 끝나면 차량 1대를 반환한다는 단순 모델 대신, 각 정차 전후에서 서로 다른 자원이 언제, 어디에서, 어떤 상태로 반환되는지를 검사하는 것이다. 화물 상태를 운송 중에는 개별 식별하더라도 공장 재고에 입고된 후 실제 로트 식별이 남아 있다는 가정은 하지 않는다. 기존 내부 재고 모델 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md

### 2.3 가장 이른 실현가능 시작: 독립 min이 아니라 공동 witness

[제안/유도] t 현재 틱, r_j 요청 release, a 대안에 필요한 준비 작업과 이동 및 상태 전이가 완료되어야 실제 출발 가능하다. F(j,a,s|x,C,U)=1이면 시각 s에서 출발한 j의 경로가 불확실성 집합 U 내의 경로·법·물리·공용 자원 제약과 기존 달력에 부합한다고 정의한다.

$$
E_j(x,C)=\min_{a\in A_j}\min\{s\in\mathbb Z:s\ge\max(t,r_j),\ F(j,a,s|x,C,U)=1\}.
$$

집합이 비면 E_j=+∞. 각 자원이 단순 독립 가용일 때만 준비완료 시각들의 max가 출발의 후보 하한이다. 이동·공동 자원·후속 상태를 모르면 이 하한은 예약 증명이 아니다.

보호 대상 J와 후보 b가 주어졌을 때 S_j≤P_j^0인 공동 시간표가 존재하는지 검사한다. 대안 선택 변수 z_{jas}∈{0,1}에 대해:

$$
\sum_{a,s\le P_j^0} z_{jas}=1\quad(j\in J),
$$
$$
\sum_{j,a,s} o_{jasr}(u)z_{jas}+o^{running}_r(u)+o^b_r(u)\le cap_r(u)\quad(\forall r,u).
$$

여기서 o는 해당 시나리오에서 자원 r을 틱 u에 점유하는 단위 수, cap_r(u)는 자원 용량(개 또는 슬롯 수). 상태연결·화물 중복 금지·휴식·물리 제약도 별도로 붙인다. 도크 슬롯이 두 개면 cap=2, 트랙터 ID 하나의 용량은 1이다. 종료 상태가 다음 작업의 시작 상태를 충족하는 제약을 빠뜨리지 않는다. 모든 미래 시나리오의 상태 전이를 표현하기 어렵다면 고정 대안의 보수적 상한과 공통 witness를 우선 사용한다.

[확립: 수학적 반례] 같은 시각 P에 시작해야 하는 두 투어 U1, U2와 트랙터 A,B가 있다. U1은 A 또는 B, U2는 B만 가능하다. A를 백필에 주어 P에 사용할 수 없게 하면 각각 독립적으로 U1→B, U2→B가 가능하지만 두 투어를 동시에 시작할 수 없다. 양쪽이 각각 E≤P라고 해서 공동 E≤P를 의미하지 않는다. 일반화하면 동시에 시작할 투어 집합 W에 대해 호환 차량의 합집합 N(W)가 |N(W)|≥|W|를 만족해야 한다(단순 이분 매칭의 필요충분 조건, Hall). 이 조건은 트레일러와 도크가 추가로 함께 요구되는 문제에서는 필요조건일 뿐 충분하지 않다. 본 예시는 §8에서 실제 코드로 시험한다. 운영연구 근거와 구현 참고: https://doi.org/10.1016/j.cor.2022.106118 ; https://developers.google.com/optimization/assignment/assignment_cp (OR-Tools 할당 문서, 구현 후보 URL이며 이번 직접 접속은 하지 않음).

[제안] 각 백필 결정 전후의 invariant는 다음과 같다.

$$
G(x,C,J)=\mathbf{1}\{\exists \text{ joint feasible witness for all original promises in }J\}.
$$

기존 G=1이면 b 수락 후 G'=1을 강제한다. 계산 시간 부족/정보 부족으로 G'를 입증하지 못하면 fail-closed(그 후보만 보류)한다. 이미 G=0이면 더 밀리지 않도록 영향을 차단하고 복구 모드로 전환한다. 원약속 P^0를 재계산하여 뒤로 미루는 방식으로 G를 참으로 바꾸지 않는다. 보호 집합은 A=∅, B=우선 보호 한 건, C=모든 이미 발행된 보호 상류 약속으로 한다. C는 모든 일반 작업을 예약하는 고전적 conservative 전체 대기열과 구별하여 선택적 conservative라 부른다. 다른 자원을 쓰는 후보는 여전히 허용한다. 근거: https://slurm.schedmd.com/sched_config.html ; https://doi.org/10.1016/j.cor.2022.106118

## 3. 이웃 분야 ②: 강건·확률적 차량 경로 연구의 최근 정량 증거

### 3.1 각 정차의 서비스 수준과 투어/전체의 서비스 수준을 분리

[실증] Zheyu Wang, Maged Dessouky, Tom Van Woensel, Petros Ioannou (2023), *Pickup and delivery problem with hard time windows considering stochastic and time-dependent travel times*, EURO Journal on Transportation and Logistics 12, 100099. DOI https://doi.org/10.1016/j.ejtl.2022.100099 ; 대학 보관 출판본 https://pure.tue.nl/ws/files/261904882/1_s2.0_S2192437622000243_main.pdf . 본문 Tables 3–6 및 실험 설명 확인. 이 연구는 개별 노드와 전체 서비스 성공 확률을 구분하고 시간 의존 확률적 이동·서비스를 고려한다. 아래는 원표의 선택된 값이다.

| 노드 수 | 이동시간 변동계수 cv | 시간창 폭(논문 모형 시간 단위) | 요구 전체 성공률 | 차량 수 | 논문 비용 단위 | 모의 전체 성공률 |
|---:|---:|---:|---:|---:|---:|---:|
| 60 | 0.3 | 80 | 0.60 | 5 | 51124.92 | 78.3% |
| 60 | 0.3 | 80 | 0.90 | 5 | 51174.49 | 98.7% |
| 50 | 0.3 | 80 | 0.60 | 4 | 40980.69 | 79.6% |
| 50 | 0.3 | 80 | 0.90 | 5 | 50997.64 | 99.5% |
| 60 | 0.4 | 80 | 0.80 / 0.90 | not solved | not found | not found |

출처: 위 Wang 등 2023, Table 3, Table 4, Table 5. cv는 표준편차/평균의 무차원 비. 시간창의 판 틱 환산 및 통화 단위의 독립 확인은 not found; 원 모형 수치를 게임 비용 단위로 바꾸지 않았다. 마지막 두 경우는 저자의 모형에서 높은 전체 서비스 수준을 달성할 수 없다고 보고한 경우다. 모든 가능한 실제 운송에 대한 수학적 불가능 정리로 확대하지 않는다. 50-node 예에서 비용 변화는 (50997.64/40980.69−1)×100≈24.44%로, 차량이 추가된 조건이다. 우리 실험은 29대 고정이라 차량 증가 해법을 그대로 전이할 수 없다.

[제안] 정차 성공률 p_k, 약속별 성공률 p_j 및 전체 동시 성공률 p_all을 별도 수집한다.

$$
p_k=\Pr(L_k\le l_k),\quad
p_j=\Pr(S_j\le P_j^0),\quad
p_{all}=\Pr(\bigcap_{j\in J}\{S_j\le P_j^0\}).
$$

단위는 확률. 모의 추정량은 각 지표의 성공 횟수/해당 고정 시험 횟수. 예를 들어 독립적인 10개 사건이 각각 95%라면 전부 성공할 확률은 0.95^{10}≈59.87%이다(설명용 산술). 실제 도크 지연은 의존할 수 있어 곱셈을 가정하지 않는다. 개별 서비스, 전체 약속, 작업지시 OTIF는 분모와 이벤트가 다르다. 위 논문은 이 구분의 근거이며 해당 수치의 우리 판 전이는 아니다.

### 3.2 불확실성 예산과 Price of Robustness

[실증] Alex Abreu, Maria Battarra, Luciano Costa, Pedro Munari (2026), *The robust pickup and delivery problem with time windows*, European Journal of Operational Research, DOI https://doi.org/10.1016/j.ejor.2026.03.031 ; 2025-01-15 공개 초고 https://optimization-online.org/wp-content/uploads/2025/01/preprint_the_robust_pdptw.pdf ; 저자 공개 페이지 https://optimization-online.org/2025/01/the-robust-pickup-and-delivery-problem-with-time-windows/ . 2026 출판사 전문 직접 열람 실패, 아래 수치는 명시적으로 2025 초고 §5/Table 7에서 확인한 값이다. 최종 출판판의 동일 수치 여부 not found.

초고는 10,15,20 requests의 336개 instance와 각 해당 해에 대한 10,000회 Monte Carlo에서 수요/시간 변동을 비교한다. 변동 크기는 10%,20%,30%, 가정한 구간의 균등 표본. 서로 다른 조합에 대한 결과의 전체 요약은 아래와 같다.

| 정책/불확실성 예산 Γ | 평균 실행불능 위험 Risk | 평균 추가 경로비 PoR |
|---|---:|---:|
| 결정론적 | 약 32% | 기준 |
| 1 | 3% 미만 | 약 7% |
| 5 | 모의 표본에서 0%로 보고 | 약 13% |

출처: 위 2025 초고 §5의 Table 7 전후 본문. 0%는 유한 표본/가정 분포의 결과로 실제 확률이 0이라는 정리가 아니다. 구간 독립·분포의 실제 자동차 판 적합성, 강건 해의 실제 29대 비용 not found. 수요 불확실성 자체를 기존 판 실험에서 추가하면 동치 비교가 깨지므로, 우리 기본 비교에는 수요 오차를 도입하지 않는다.

[제안/유도] 한 투어의 지연 가능 구성요소 i를 nominal d̄_i [틱], 양의 최대 편차 δ_i [틱], 정규화 편차 z_i∈[0,1]로 둔다.

$$
\mathcal U_\Gamma=\{d_i=\bar d_i+\delta_i z_i,\ 0\le z_i\le1,\ \sum_i z_i\le\Gamma\}.
$$

$$
D_\Gamma=\max_{d\in\mathcal U_\Gamma}\sum_i d_i
=\sum_i\bar d_i+\sum_{i=1}^{\lfloor\Gamma\rfloor}\delta_{(i)}
+(\Gamma-\lfloor\Gamma\rfloor)\delta_{(\lfloor\Gamma\rfloor+1)}.
$$

δ_(i)는 큰 순서, 마지막 항은 Γ가 정수/전 항목 포함이면 0, Γ∈[0,n] 무차원. 단순 가산 모델에서 성립하는 산술적 최댓값이다. 시간창 대기, 운전자 휴식 경계, 도크 교란, 도로의 출발시간 의존에서는 재귀적 전체 시나리오를 계산해야 한다. 예: nominal 8+4+6=18틱, δ=(2,5,3)틱이면 Γ=1은 23틱, Γ=2는 26틱, 모두는 28틱. 합성 계산 예이지 실측 계수 아님. Γ가 probability를 의미한다고 하지 않는다. 근거: Abreu 등 위 논문 및 Metz 등 아래 논문.

가격 지표:

$$
PoR=100(C^{route}_{robust}-C^{route}_{det})/C^{route}_{det},
\qquad Risk=\frac{\#\text{infeasible replays}}{\#\text{all replays}}.
$$

PoR은 %이며 C^{route}는 해당 논문의 운송비 단위. 우리 판의 총장부와 다르다. 우리에게 필요한 것은 실제 C_total 변화, 신규 막힘, OTIF, 약속 위반의 동시 보고다. 평균 PoR 7%를 비용 허용치로 이식하지 않는다.

### 3.3 고객의 약속 창 자체를 좁히는 문제

[실증] Lukas Metz, Petra Mutzel, Tim Niemann, Lukas Schürmann, Sebastian Stiller, Andreas M. Tillmann (2024), *Delay-resistant robust vehicle routing with heterogeneous time windows*, Computers & Operations Research 164, 106553. https://doi.org/10.1016/j.cor.2024.106553 ; 공개 초고 https://optimization-online.org/wp-content/uploads/2023/07/VRPHTW.pdf ; 코드/자료 https://github.com/TimNiemann/RVRP-HTW . 출판사 색인과 저자 초고에서 목적함수·실험 설명 확인. 독일 물류사의 배송 지역 기반 문제에서 여행·서비스시간의 예산형 불확실성 및 고객별 약속 창을 다루며, 적은 추가 이동시간으로 지연을 줄인다는 결과를 보고한다. 정확한 최종판 수치 표의 대조는 not found. 원문 설명의 solver 제한은 instance당 3600초이며 이는 30초짜리 게임 틱 안에 풀 수 있다는 증거가 아니다.

[제안] 우리 판은 이미 약속한 P^0를 바꾸지 않는다. 약속 시점 자체를 결정하는 신설 레버는 별도 팔 D에서만 실험할 수 있다. 예를 들어 P를 늦추면 miss가 줄어들 수 있지만, 이 경우 외부 서비스 계약의 수정이다. 선택적 conservative를 구현할 때 강건 경로 최적화 전체를 도입할 필요는 없으며 우선 후보별 기존 경로 검사기 + 영향을 받는 예약의 지역적 공동 할당으로 시작한다.

[실증/추가 OR] Yu Zhang, Zhenzhen Zhang, Andrew Lim, Melvyn Sim (2021), *Robust Data-Driven Vehicle Routing with Time Windows*, Operations Research 69(2), 469–485, https://doi.org/10.1287/opre.2020.2043 . 공개 초록에서 Wasserstein 모호성에 기반한 지연 위험 지표와 비용 제한 아래의 최적화, 표본외 평가를 확인했다. 위험 측정은 늦을 확률뿐 아니라 늦는 크기도 고려한다. 출판판 전문 수치 not found. 전이할 것은 누적 지연의 크기와 극단값을 따로 측정하는 원리이며, 해당 위험함수의 화폐 단가나 운송비 목적함수를 기존 장부에 더하지 않는다.

## 4. 이웃 분야 ③: 수술실, 철도·제어, 경제학 — 예약 이후의 실제 교란 처리

### 4.1 수술실의 대기 작업 사용: 예비 용량은 고정 비율일 필요가 없다

[실증/연구범위] Yao Xiao, Reena Yoogalingam (2021), *Reserved capacity policies for operating room scheduling*, Operations Management Research 14, 107–122, https://link.springer.com/article/10.1007/s12063-020-00172-x . 출판사 초록 직접 확인. 세 병원 경험 자료 기반으로 응급환자 예약 용량, 대기환자의 이용 가능성, 수술 시간 변동성을 simulation optimization으로 평가한다. 전문이 구독 제한이어서 예비 용량의 최적 비율/비용 감소율 not found.

Macarena Azar, Rodrigo A. Carrasco, Susana Mondschein (2022), *Dealing with uncertain surgery times in operating room scheduling*, European Journal of Operational Research 299(1), 377–394, https://doi.org/10.1016/j.ejor.2021.09.010 ; 저자 페이지 https://www.raxlab.science/publication/carrasco-2021-ors-ejor/ . 저자 페이지와 출판사 초록 확인. 수술별 길이의 불확실성을 chance constraints로 시간 인덱스 모형에 넣고, 활용률과 초과근무의 절충을 연구한다. 정확한 수술별 비용 절감 수치 not found.

[제안] 응급실의 future class capacity와 특정 투어의 hard promise를 구별한다.

| 의료에서 대응되는 문제 | TAKT에 전이 | 전이하지 않는 것 |
|---|---|---|
| 응급환자용 예비 용량 | 미래 외생 요청 불확실성을 별도 위험 분석 | 기존 미발행 미래 주문을 모든 경우 확정 약속이라고 간주 |
| standby 환자 | 재고·법·물리가 허용하는 다른 투어의 후보 풀 | 환자 대기/응급 우선순위의 금전 환산 |
| 수술 시간·수술실·인력 | 트랙터·트레일러·운전자 및 도크의 공동 가용 | 수술실과 차량의 완전한 동질성 |
| 이용률과 초과근무 | 생산 운행/유휴와 기존 비용/법 위반 동시 보고 | 법 위반을 허용하는 초과근무 가격 |

근거: 위 두 연구. 위의 전이는 본 보고서 가설이지 자동차 산업 적용 사실이 아니다. 예약 이전 빈 시간 w(틱), 일반 후보의 준비·이동·후속 복귀 필요시간 Y(틱)일 때 단순 단일 자원 승인 조건은 Q_{1−α}(Y|현재 정보)≤w. 다중 자원에서는 §2의 공동 G 검사가 추가되어야 한다. 고정 예비 트럭 k대를 떼어놓는 방식은 대조용 별도 팔 D_stock이며 C의 대체 정의가 아니다.

### 4.2 철도의 rolling horizon과 복구: 이미 한 행동은 변경하지 않는다

[실증/방법] Haonan Yang, Xuze Ye, Haoyang Huo, Yuhua Yang, Shaoquan Ni (2026), *Robust rescheduling of train timetables and maintenance windows considering uncertain disruption duration: a generalized branch-and-Benders-cut approach*, Transportation Research Part C, https://doi.org/10.1016/j.trc.2026.105781 ; https://www.sciencedirect.com/science/article/pii/S0968090X2600269X . 출판사 색인 초록 및 저자 기여문 확인, 직접 DOI 열람 실패. 교란 길이의 불완전한 분포 정보를 다루는 rolling-horizon 재계획 및 유지보수 시간창 조정 연구. 수치·현장 실배치 여부 not found.

[제안/제어 관점] 매 이벤트에서 새 계획을 계산하더라도 실행 시작된 투어와 최초 발행 약속은 고정한다. x(t) 실제 상태, u(t) 지금 선택할 후보, w(t) 외생 교란, x(t+1)=f(x(t),u(t),w(t)). 보호 집합 J(t)의 가능한 미래 상태 집합을 다음처럼 정의한다.

$$
\mathcal K_t(J)=\{x:\exists\text{ admissible continuation satisfying all }P_j^0,\ j\in J\}.
$$

상태 전이와 달력의 검증을 함께 만족하는 후보만 수락한다. 확정적 보장이라면 모든 w∈U에 대해 다음 상태가 K_{t+1} 안에 남도록 하는 충분조건이 필요하다. 재계획에 쓸 정보는 그 시점에 관측 가능해야 하므로, 더 강한 동적 강건 표현은

$$
\exists \pi\text{ causal},\quad \forall \omega\in\mathcal U:\ G(\pi,\omega)=1
$$

이다. 시나리오별 미래를 미리 아는 최적 계획이 각각 존재한다(∀ω∃plan)는 실제 실행할 인과적 정책의 존재(∃π∀ω)보다 약하다. [수학적 구분] 같은 초기 상태에서 서로 다른 미래가 처음 행동을 다르게 요구할 수 있기 때문이다. 따라서 oracle로 모든 시나리오를 사후 복구할 수 있다고 해서 실제 사전 보장이 되는 것은 아니다.

현실적 알고리즘: 첫 단계는 기존 후보와 한 개의 공통 보수 witness를 고정하여 검사. 두 번째 단계에서 보호 자원 교체를 허용하되 이미 진행 중인 조치, 화물 인계 가능성, 휴식 및 마감을 변경하지 않는다. 확정 witness 없이 동적 재계획이 언제나 구해줄 것이라고 가정하지 않는다. 철도 연구의 전이 원리이며 해당 철도 최적화 모델의 원식을 재현한 것은 아니다. https://doi.org/10.1016/j.trc.2026.105781

### 4.3 놓친 예약의 사후 처리: 계획 복구와 원약속 이행을 분리

[제안] 상태를 ISSUED → AT_RISK → STARTED_ON_TIME 또는 MISSED → RECOVERED로 기록한다. MISSED는 영구 이벤트이며 재예약은 새 버전이다. 늦은 원인으로 과거 백필, 이전 실행 오차, 외생 화물 미준비, 도크 교란, 법정 휴식, 차량 고장, 오래된 스냅샷 등을 구분하고 필요 시 복수 태깅. 실행 중에 실제 자원 반환의 확인을 기다린다. 다음 가능한 합법 조합을 탐색하되 다른 보호 약속을 지우지 않는다.

교란 예측이 바뀌면 먼저 기존 witness에서 영향을 받는 자원과 약속을 표시하고, 해당 자원에 대한 추가 백필을 금지한다. 대체 운전/트레일러 조합이 이미 판에서 허용되는 경우만 탐색한다. 신규 split/relay는 별도 실험이다. 원래 마감 시각으로부터 지난 지연 L_j(t)=max(0,t−P_j^0) [틱]과 실제 출발 지연 S_j−P_j^0를 나눠 기록한다. 회복 지연이 0이 아닌 한 최초 miss는 실패다. 출처의 전이 근거: https://jsspp.org/papers22/3.pdf ; https://doi.org/10.1016/j.trc.2026.105781

### 4.4 경제학: 가용 차량 한 대의 가치는 남은 자원에 따라 다르다

[확립: 해당 모형에서의 정리] Vineet Goyal, Garud Iyengar, Rajan Udwani (2025), *Asymptotically Optimal Competitive Ratio for Online Allocation of Reusable Resources*, Operations Research 73(4), 1897–1915, https://pubsonline.informs.org/doi/10.1287/opre.2021.0695 . 출판사 초록 직접 열람. 사용 시간이 확률적으로 주어지는 재사용 자원에 대한 온라인 할당에서, 알려진 독립 사용시간 분포와 자원별 큰 초기 용량이라는 조건에서 (1−1/e)-competitive 알고리즘을 제시한다. 저자가 비교한 greedy의 기존 보장은 0.5다. 수학적으로 1−1/e≈0.6321. 이 값은 우리 판 비용 절감률, 29대 보장률, 고정 예약 준수율이 아니다.

competitive ratio의 전형적 의미는 최대화 보상 문제에서 알고리즘의 기대 보상/미래 요청 정보를 가진 비교 기준 보상. 구체 적대 입력과 기대의 범위는 해당 논문의 설정을 따른다. 자동차판에는 이질적 자원 조합, 위치, 공급망 상호작용, 고정 약속, 비용 최소화가 있어 이 정리를 그대로 적용할 수 없다.

[제안] 동일한 비용 점수 후보라도 대체 가능한 호환 차량 수, 남은 운전시간, 트레일러 위치, 보호 시작 여유가 적을수록 보전 가치가 커질 수 있다. 이를 계산하기 위해 다음 진단을 별도로 기록한다.

$$
n_j(t)=\#\{\text{jointly usable alternatives for }j\},\quad
\sigma_j(t)=P_j^0-E_j(t).
$$

n은 중복 제거한 대안 수, σ는 틱. 서로 같은 희소 트레일러를 요구하는 대안을 여러 개로 센다고 실제 병렬 용량이 늘지 않으므로 §2 공동 검사가 필수다. 경제적 shadow price는 기존 장부에 더하지 않는다. 기존 배차 점수의 순위 변경 및 희소 자원 페널티는 본 A/B/C 뒤의 별도 실험. 근거: 위 재사용 자원 연구 및 https://doi.org/10.1016/j.cor.2022.106118 .

## 5. 이웃 분야 ④: 통계·ML의 시간 예측 — 평균 대신 위험과 변화에 적응

### 5.1 운영계와 예측계의 분리: 최근 HPC 실제 실패

[관행/실증] Václav Chlumský, Dalibor Klusáček (JSSPP 2022 발표, proceedings 연구 기록 2023), *Improving Accuracy of Walltime Estimates in PBS Professional using Soft Walltimes*. 저자 학회 공개 전문 https://jsspp.org/papers22/3.pdf ; 연구 기록 https://starfos.tacr.cz/en/vysledky-vyzkumu/RIV%2F63839172%3A_____%2F23%3A10133549 . PBS는 soft walltime을 예약과 백필의 예측에 사용하지만 사용자 hard limit와 구분한다. soft를 초과한 경우 상향 갱신되므로 계산된 우선 작업 시작 시각이 밀릴 수 있다. 동일 67K job replay에서 저자가 보고한 결과는 다음과 같다.

| 추정기 | 과소추정 작업 / replay 작업 | 의미 |
|---|---:|---|
| v1 최근 평균 | 40% 초과 | 실제 시스템에서 예약 무효 및 상위 작업 지연 발생 |
| v2 v1 +15분 | 약 31% | 변동이 큰 사용자에 여전히 취약 |
| v3 최근 15개 완료 작업의 상대 이용 최대 +15분 | 12% 미만 | 대신 과대예측 증가 |

출처: 위 PDF §2, §3.1 및 Algorithm 2. v3은 hard walltime H_new에 대해 u=min(H_new, H_new max_i(D_i/H_i)+900초) 형태다. D_i는 실측 실행초, H_i는 기존 요청 walltime초. 900초 및 15개는 연구자 운영 설정이며 자동차 표준값이 아니다. 우리 판에는 실제 트럭을 종료시키는 hard limit가 없으므로 min(H_new,...)를 이식하지 않는다.

별도 실제 운영 전후 자료는 2021년 1–8월 935,724 jobs 및 2021년 10월부터 4개월 351,853 jobs(soft walltime이 기록된 254,663 jobs)로 서로 다른 workload다. 저자도 전후 인과 비교의 한계를 명시했다(§4). 평균 오차 감소가 원약속 보장이라는 주장, 또는 우리 트럭의 동일 성능 수치는 not found.

[실증] Salah Zrigui, Raphael Y. de Camargo, Arnaud Legrand, Denis Trystram (2022), *Improving the performance of batch schedulers using online job runtime classification*, Journal of Parallel and Distributed Computing 164, 83–95, https://doi.org/10.1016/j.jpdc.2022.01.003 ; https://www.sciencedirect.com/science/article/abs/pii/S0743731522000090 . 출판사 초록에서 7개 trace, 소/대 작업 분류 precision 78–89%를 확인했다. 잘못 분류한 작은 작업을 kill하는 safeguard가 포함된 결과는 비선점 운송에 전이하지 않는다. 이 연구에서의 precision은 분류 지표이지 예약 마감 보호율이 아니다. 최종 전문 표의 독립 대조 not found.

[실증] Hang Cui, Keichi Takahashi, Yoichi Shimomura, Hiroyuki Takizawa (2024, JSSPP/LNCS, 40–59), *Clustering Based Job Runtime Prediction for Backfilling Using Classification*, https://doi.org/10.1007/978-3-031-74430-3_3 ; 저자 소속 학회 포스터 요약 https://sighpc.ipsj.or.jp/HPCAsia2024/posters.html . 분류된 그룹별 평균+2표준편차를 사용한 추정 방법 및 CQSim 평가가 보고되었다. 2σ를 곧바로 95% 한쪽 상한으로 간주하지 않는다. 실측 분포의 꼬리 및 선택 편향에 따라 다르다. 동일 자료의 정확한 FIFO 대비 감소율은 not found.

[실증] Jiheon Choi, Sangyoon Oh (2026-03-25), *UARP: uncertainty-aware runtime prediction for preventing scheduler termination under Wallclock constraints in HPC*, Journal of Supercomputing 82, article 292. 전문 직접 열람 https://link.springer.com/article/10.1007/s11227-026-08422-8 . 4개 운영 시스템 trace 비교에서 저자가 보고한 기존 점예측 실패는 33–64%, UARP 성공률은 92–99%, 활용률은 EASY와 1–2% 내의 차이(논문 초록 표현; %p로 단정하지 않음). 99분위수에 작업별 잔차 불확실성 여유를 더하는 방식이다. §5.4는 makespan 및 평균 slowdown 증가 가능성도 논의한다. 이 성공은 timeout에 의한 작업 종료를 피하는 척도이며 P_j^0 보장과 다르다. 우리 판에 필요한 것은 강제 종료 없이 실제 자원 해제를 관측하고 원약속 위반을 평가하는 절차다.

### 5.2 추정 손실의 비대칭성과 예측 창

[제안/통계 정의] Y≥0은 현재 관측부터 보호 투어가 실제 사용할 수 있는 상태로 복귀하는 데 필요한 잔여 틱. 여기에는 종결 위치 보정·도크·결합·필수 휴식을 포함한다. 예상 q에 대한 pinball loss:

$$
\rho_\tau(Y-q)=(Y-q)\left(\tau-\mathbf 1\{Y-q<0\}\right).
$$

τ=1−α는 목표 분위수(무차원), loss 단위는 틱. 적절한 조건에서 기대 loss의 최소화는 τ분위수 추정과 대응한다. 예측오차가 양/음인 경우 같은 절대오차라도 예약 기회의 손실이 다르므로 MSE/MAE가 단독 채택 지표가 되어서는 안 된다. 근거: Choi & Oh (2026) 위 URL. 고정 점예측 d̂ 대비 상한 u=ceil(max(0,q_τ+보정 여유)) [틱]으로 계산한다. 현재 투어의 남은 소요는 경과 시간을 조건으로 업데이트한다.

$$
u(t)=\lceil Q_{1-\alpha}(D-a\mid D>a,\mathcal F_t)\rceil,
$$

a는 이미 경과한 틱, F_t는 그 시점 관측 정보. 실제 완료를 예측이 대체하지 않는다. 후보 b가 보호 자원과 겹치는 구간에 대해 (종료 후 재배치·필수 휴식까지 포함한) 예측 상한 u가 빈 창 W 이하인 경우만 승인하는 것은 필요 조건이다. 다른 자원과 여러 약속의 공동 조건은 여전히 §2에서 검사한다. 출처의 전이 근거: https://jsspp.org/papers22/3.pdf ; https://link.springer.com/article/10.1007/s11227-026-08422-8 .

### 5.3 2021–2024 온라인 conformal의 변화

[확립: 정해진 알고리즘의 보장 범위] Isaac Gibbs, Emmanuel Candès (2021), *Adaptive Conformal Inference Under Distribution Shift*, NeurIPS 34, https://papers.nips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html . 분포가 변하는 순차 예측에서 장기간 오류 빈도를 제어하는 적응형 방법을 제안한다. 고정 α의 split conformal과 달리 실측 실패를 다음 예측 크기 조절에 반영한다.

[실증/이론] Margaux Zaffran, Olivier Feron, Yannig Goude, Julie Josse, Aymeric Dieuleveut (2022), *Adaptive Conformal Predictions for Time Series*, ICML, PMLR 162, 25834–25866, https://proceedings.mlr.press/v162/zaffran22a.html . 시계열에 대한 ACI의 학습률 및 expert aggregation 방법을 연구했다. Isaac Gibbs, Emmanuel J. Candès (2024), *Conformal Inference for Online Prediction with Arbitrary Distribution Shifts*, JMLR 25(162), 1–36, https://jmlr.org/beta/papers/v25/22-1218.html . 국소 시간 구간의 regret 및 분포 이동에 따라 조절되는 step size를 연구한다. 주식 변동성과 감염 사례 실험을 자동차 이동시간의 정확도로 외삽하지 않는다.

[제안/단측 적용 유도] 완료가 실제 관측된 투어 n의 상한 초과 표시 e_n=1{Y_n>u_n}. 목표 초과율 α_*∈(0,1), 학습률 η>0에 대해 적응 변수 α_n을 다음처럼 갱신하는 ACI형 실험을 고려한다.

$$
\alpha_{n+1}=\alpha_n+\eta(\alpha_*-e_n).
$$

α,η,e는 무차원. 오버런이면 e=1이고 α 감소 → 상위 분위수 증가 → 더 보수적인 상한으로 움직이는 방향이다. 경계 처리(α<0 또는 α>1), 지연 라벨, 미완료·동일 시드 순서를 명시한다. 단순 투영/클리핑을 추가하면 원 논문의 유한시간 보장과 같다고 주장하지 않는다. 저자 알고리즘과 달리 우리 제안은 단측, 지연 라벨, 선택된 후보에 적용한다. 이 확률 보정의 정확한 구현·성능은 별도 시험 전까지 not found.

장기 평균 초과율 목표는 다음 5분 또는 현재의 특정 보호 투어에 대한 조건부 안전 보장이 아니다. 이 차이는 교란 중 약속을 지키는 것이 중요한 물류판에서 결정적이다. 새 노선, 교대, 도크 혼잡의 regime 별 calibration과 held-out 시드 확인을 별도로 한다. 결측/검열 투어를 단순 삭제하면 상한이 낙관적으로 변할 수 있어 진행 중인 투어의 경과 시간을 잔여시간 정보로 사용한다. 근거: 위 ACI 논문들과 PBS 실제 경험.

### 5.4 공통 교란과 확률 보장의 한계

[수학적 유도/제안] R개의 관련 사건에 대하여 각 초과 위험 Pr(E_i)≤α_i를 실제로 확보했다면 Pr(∪E_i)≤Σα_i. 이는 독립을 가정하지 않는 상한이나 각 사건의 α가 검증되었다는 전제에 의존한다. 한 결정에서 α=0.05를 정했다고 한 판 전체의 5% 위험이 되는 것은 아니다. 이미 발행된 보호 집합의 공동 시작 실패에 대한 위험을 직접 추정하는 방법과 개별 위험 예산을 비교한다.

상한의 calibration 지표:

$$
\widehat{cov}=\frac{1}{n}\sum_{i=1}^n{\bf1}(Y_i\le u_i),\quad
b=\frac{1}{n}\sum_i(\widehat Y_i-Y_i),\quad
\overline{excess}=\frac{1}{n}\sum_i\max(0,Y_i-u_i).
$$

cov는 비율, bias와 excess는 틱; 분모 n은 사전에 고정한 완료 및 평가 가능한 사례(미완료는 별도 검열). 단순 보정은 실행되지 않은 후보의 Y를 알 수 없기 때문에 정책 선택편향에 취약하다. 시드 단위로 짝지은 공통 shadow replay를 별도로 구축한다. 초과 건수가 0인 n개의 독립 시험에서도 단측 95% 이항 정확 상한은 1−0.05^{1/n}이다(Pr(X=0|p)=(1−p)^n를 풀어 유도). n=30이면 약 9.50%, n=100이면 약 2.95%. 실제 투어의 의존성이 있으면 이 독립 계산을 그대로 적용하지 말고 판/날짜 블록으로 평가한다. 이는 합성 산술 예시, 운영 허용치가 아님. 근거: 위 통계 논문의 장기/국소 coverage 구분 및 내부 짝 실험 원칙 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q115-crn-under-reordered-events.md .

## 6. 최근 HPC의 직접 비교 및 Slurm 확인 — 일반 보고서와 연결되는 부분만

### 6.1 FIFO 대비 이익과 예약 제한 실패

seed 2026 논문 Don Harl C. Malabanan, *Backfilling explains most scheduling gains, while prediction benefits are Trace-Dependent*, Array, article 101374, 2026년 12월 권호 표시(조사일 현재 출판사 검색 색인에 노출, 원문 open cache miss). https://www.sciencedirect.com/science/article/pii/S2590005626006971 ; https://doi.org/10.1016/j.array.2026.101374 . 기존 일반 보고서에서 이미 상세 수치 검토했으므로 여기서는 다른 관점의 해석만 더한다. 검색 노출된 Table/본문의 trace replay에서 64 hosts의 strict FIFO 평균 JCT 5994.61분과 비예약 Backfill_FIFO 670.76분의 상대 감소는 약 88.81%다. 과소예측의 예약 창 축소 때문에 한 건 보호 EASY는 120/64 hosts에서 비예약 백필을 이긴 비율이 각각 1.7% 및 0%로 보고된다. 615 hosts에서는 정책 차이가 없었다. 이 세 값은 출판사 색인 확인 범위이며 직접 전문 검증 not found. JCT = 완료−제출(분), 평균은 평가 작업 수 분모. 예약의 존재가 FIFO 대비 이득의 보편적인 크기를 보장하지 않으며, 비예약 백필의 이득을 EASY의 이득으로 바꾸어 인용하면 안 된다.

이 seed를 보충하는 신규 증거는 §5의 PBS 2022 현장 예약 무효, UARP 2026 안전-활용 절충이다. 과도한 예비량은 실제 필요한 자원이 아닌 분류/풀 제한에 의해서도 기회를 잃게 한다는 PBS의 운영 관찰을 확인했다(같은 원문 §3.3). 최신 연구에서 정확한 C=모든 예약과 A=무예약을 비교한 자동차 업계의 동일 29대 운영 원시 데이터, 비용/OTIF gain, 편향별 성능: not found. 선행 보고서의 기존 FIFO 및 EASY/conservative 실증 표는 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X003/webgpt.md 에 보존한다.

### 6.2 Slurm 공식 구현과 우리에게 새로 중요한 설정

2026-11-28에 두 공식 seed 직접 열람: SchedMD https://slurm.schedmd.com/sched_config.html ; https://slurm.schedmd.com/reservations.html . 공식 문서에는 backfill scheduler가 고우선순위 작업의 예상 시작을 지연하지 않는 경우 낮은 우선순위 작업을 시작한다고 설명한다. 실제 고객 계약의 확정 보장과 자동 expected start는 별개다.

| 구현 요소 | 공식 문서 내용 | 우리 판에서 바꿀 점 |
|---|---|---|
| bf_one_resv_per_job | 여러 partition에서 한 작업이 중복 예약하지 않도록 제한; 가장 이른 partition 시작을 보장하지 못할 수 있음; 기본 비활성 | 한 투어의 A/B 대안을 AND처럼 모두 잠그지 않음. 공동 witness 중 실제 하나만 확정 |
| bf_resolution | 백필 계획 시간 해상도 기본 60초 | 기존 30초 틱에 맞춰 상한은 올림. 60초의 임의 반올림으로 약속을 잃지 않음 |
| bf_max_job_test | 한 주기의 검사 작업 기본 100 | 후보 전수와 검사 상한의 결과 차이를 기록. 검증 못한 후보는 안전하다고 하지 않음 |
| bf_continue | lock 해제 후 새 요청을 무시하고 계속할 수 있음 | 달력 버전 불일치 시 원자적 재검증; stale 상태에서 출발 금지 |
| advanced reservation | 지정 주체/자원/기간의 관리 예약. 정확한 종료 예측이 어려운 gang scheduler와 비호환으로 설명 | 비선점 투어의 종료 불확실성은 강제 종료 없이 따로 처리 |

표의 공식 기본값은 해당 문서에 표시된 값으로, TAKT의 설정값이 아니다. 소스 위치 https://github.com/SchedMD/slurm/blob/master/src/plugins/sched/backfill/backfill.c ; https://github.com/SchedMD/slurm ; 설정 https://slurm.schedmd.com/slurm.conf.html . 기존 보고서에서 코드 위치 확인했으며 이번 코드 특정 릴리스 및 내부 함수 수준 재검증 not found. Slurm의 강제 종료·preemption·gang scheduling은 물류판에 이식하지 않는다. 물류에서는 자원 ID에 위치·운전자·물리 상태가 달라지고 동시에 확보해야 한다.

### 6.3 최근 공개 자료 및 재현 도구

| 자료/코드 | 확인된 범위 | 적용/한계 | 원 URL |
|---|---|---|---|
| Klusáček & Chlumský, JSSPP 2024 (proceedings 공개 연도 표기에 차이 있음), *Real-Life HPC Workload Trace Featuring Refined Job Runtime Estimates* | JSSPP MetaCentrum 2023 로그, 1천만 건 초과, SWF-like, soft walltimes 포함 | 원요청/예측/실제 시간의 차이, 과소·과대추정. 다운로드/헤더 필드 전수 확인 및 라이선스 전문 not found | https://jsspp.org/workload/index.php?page=meta23 ; https://doi.org/10.1007/978-3-031-74430-3_1 |
| Chlumský & Klusáček JSSPP 2022 CERIT 로그 | soft walltimes 운영 전후 두 로그를 학회에서 제공 | 동일 trace replay로 재검증, 실제 전후 두 workload는 다름 | https://jsspp.org/workload/ ; https://jsspp.org/papers22/3.pdf |
| JSSPP 2026 Frontier / CERIT Kubernetes | archive에 2024–2025 Frontier 및 2025 Kubernetes 로그 항목 존재 | 최근 자원 혼잡과 예측오차 스트레스의 후보; 원자료 내용/정확한 저자 목록·재배포 조건 not found | https://www.jsspp.org/workload/ |
| Batsim/Batsched | 기존 원문이 확인한 공개 HPC simulator/scheduler | 기존 자료 재사용, 우리 상태 모델의 독립 oracle이 아님 | https://github.com/oar-team/batsim ; https://github.com/oar-team/batsched |
| RVRP-HTW | Metz 등 공개 코드·자료 위치, 저자 논문 data availability | 불확실 시간창/강건 비용 사례. 다운로드/빌드/라이선스 확인 not found | https://github.com/TimNiemann/RVRP-HTW ; https://doi.org/10.1016/j.cor.2024.106553 |
| Amazon last mile | 아래 §7 | stop/package 분리 및 정차 순서 자료, 트레일러 분리 아님 | https://registry.opendata.aws/amazon-last-mile-challenges/ |
| Gibbs–Candès 2024 | JMLR 공개 논문 페이지에 저자 code 링크 | drift 보정 replay 후보, 실제 설치/라이선스 점검 not found | https://jmlr.org/beta/papers/v25/22-1218.html |

자료 사용 시 원 다운로드의 날짜, 라이선스, 해시, 원 필드 단위, 제외 이유 및 실제 duration을 얼마나 관측할 수 있는지 먼저 동결한다. 실제 대수 29의 자동차 trace를 HPC로부터 얻었다고 주장하지 않는다.

## 7. 운송 자료 라이브러리: 물리 적재 검증과 시간 검증을 다른 층으로

[실증/공개 자료] Daniel Merchán, Jatin Arora, Julian Pachon, Karthik Konduri, Matthias Winkenbach, Steven Parks, Joseph Noszek (2022 온라인), *2021 Amazon Last Mile Routing Research Challenge: Data Set*, Transportation Science, https://doi.org/10.1287/trsc.2022.1173 ; 출판사 https://pubsonline.informs.org/doi/10.1287/trsc.2022.1173 ; 공개 데이터 https://registry.opendata.aws/amazon-last-mile-challenges/ . 2018년 미국 5개 대도시의 역사 경로 9,184개(학습 6,112, 평가 3,072). route, stop, package를 구분하며 차량 체적용량(cm³), 운행 순서, 추정 구간시간(초), 배송창, 예정 서비스(초), 패키지 치수(cm)를 포함한다. AWS 공개 자료는 CC BY-NC 4.0 조건이며 게임의 상업적 사용/재배포를 자동 허용하지 않는다. 자료 자체를 이 커밋에 포함하지 않았다.

[제안] 다음과 같이 데이터에서 시험할 수 있는 명제를 구분한다.

| 시험 명제 | 사용할 자료 및 한계 |
|---|---|
| route-stop-package 관계와 단위 변환 | Amazon 데이터 구조. https://pubsonline.informs.org/doi/10.1287/trsc.2022.1173 |
| 각 stop의 배송 순서 및 적재 체적 감소 | Amazon 순서·치수·capacity. 실제 축하중/고정/배치 상태는 not found |
| 배송 시간창과 이동 추정 | Amazon 제공 평균 travel time 및 planned service. 실제 실시간 정차별 잔여 duration의 독립 검증으로는 부족 |
| 픽업/배송 선행관계, 경로 시간 확률 | Wang 등 2023 모형 및 Abreu 등 2026 모형, https://doi.org/10.1016/j.ejtl.2022.100099 ; https://doi.org/10.1016/j.ejor.2026.03.031 |
| 트랙터–트레일러–운전자–freight 독립 이력 및 stop별 실차 축하중 paired before/after | not found. 기존 판에서 합성 상태 전이 fixture를 만들고 외부 실측을 나중에 독립 검증 |
| 여러 트럭의 제한 도크 충돌 | Melchiori 등 2023 자원 동기화 모형, https://doi.org/10.1016/j.cor.2022.106118 |
| 재예약 후 원약속 추적 | PBS soft walltime의 예측/실제 분리 참고, https://jsspp.org/papers22/3.pdf ; 자동차 데이터 자체는 not found |

차량 이동의 사례와 물리 실차 적재 증거를 혼합하지 않는다. 이 보고서가 확보한 공개 원자료는 데이터 위치·논문 구조 정보이며 raw 파일 전수 다운로드나 실측 교정은 하지 않았다. 시험 라이브러리 최소 데이터 필드는 tractorId, trailerId, driverId, shipmentId, stopId, issue tick, original promise, actual start, 각 자원 actual release, 정차 전후 q와 법·물리 검사 결과, 상태 전이 version이다.

## 8. 새 합성 29대 공동 자원·재배치 시험 — 실행한 결과

### 8.1 기존 축소 실험과 차이 및 고정 조건

[합성] 기존 보고서의 단순 3대 활성 fixture를 반복하는 대신 29대 전부가 작업을 수행하는 작은 결합 제약 예를 만든다. 25대는 서로 독립적인 10틱 투어를 0,10,20틱에 시작해 75건을 동일하게 완료하고, 나머지 4대 T0~T3는 5개의 일반 투어와 2개의 상류 약속을 두고 경쟁한다. 29대 모두 포함하지만 실제 판의 공장, 수요, 장부를 모사하지 않는다. 30틱=15분의 짧은 시험, 하나의 공동 약속 시점 P=12틱(6분). T0~T3 운전자는 각각 고정 D0~D3, 잔여 합법 운전·휴식 조건과 모든 별도 적재 물리가 충족된 경우로 가정한다. 실제 EU 제약을 생략한 축소 모델을 완전한 판 검증으로 사용하지 않는다. 자원은 트랙터, 운전자, 트레일러를 따로 점유한다. 일반 투어 종료 후 트랙터/운전자만 추가 복귀가 필요한 경우를 설정하고 트레일러는 작업 종료에 반환된다. 이는 위치 호환성의 축약이다.

| 투어 | 허용 트랙터 | 트레일러 | 작업시간(틱) | 트랙터/운전자만 추가 준비(틱) | release/마감 |
|---|---|---|---:|---:|---|
| N1 | T0 | Z | 10 | 4 | 0 / 완료≤15 |
| N2 | T1 | Y | 6 | 3 | 0 / 완료≤15 |
| N3 | T2 | V | 20 | 0 | 0 / 완료≤25 |
| N4 | T3 | X | 15 | 0 | 0 / 완료≤18 |
| N5 | T3 | W | 5 | 0 | 0 / 완료≤12 |
| U1 | T0 또는 T1 | X | 4 | 0 | 12 / 출발≤12 |
| U2 | T1만 | Y | 4 | 0 | 12 / 출발≤12 |

상류 U1/U2 시작 약속은 0틱에 공통 shadow 기준으로 이미 주어졌고, 12틱보다 이른 실행은 허용하지 않는다. N 후보 순서 고정(N1→N2→N3→N4→N5), t=0에서 첫 스캔. 이후 12틱부터 매틱 실제 가용 자원 기준으로 U1/U2를 최대 동시 시작(동률 시 U1 우선), 두 상류 투어가 모두 시작된 뒤 남은 N을 실행한다. 0~11틱 사이 재스캔은 생략한 고정 fixture이므로 이 선택은 실제 dispatch 최적화가 아니다.

A: 보호 없음. B: U1만 보호. C: U1/U2 공동 보호. t=0에서 후보를 넣어 예측 달력을 갱신하되 보호 집합에 대해 중복 자원이 없는 대안 배정이 존재하는 경우만 수락한다. 아래 오차는 일반 투어 작업시간에만 적용하며 준비시간은 정확. exact는 참값, under는 nominal×0.6의 올림, over는 nominal×1.8의 올림, shock는 nominal 예측 그대로 N2 실제 +6틱. 예측 오류와 실제 시간 충격을 구분하며 같은 mode 내 모든 팔에서 실제 시간이 동일하다. 수치와 고정 조건은 본 연구의 직접 합성 설계; 산업 실측치가 아니다. 개념 근거: https://doi.org/10.1016/j.cor.2022.106118 ; https://jsspp.org/papers22/3.pdf

### 8.2 실제 실행값

| 오차 mode | 팔 | U1 시작 | U2 시작 | 원약속 miss / 2 | 일반 완료마감 miss / 5 | 지평 내 완료 / 82 |
|---|---|---:|---:|---:|---:|---:|
| exact | A | 15 | 12 | 1 | 1 | 82 |
| exact | B | 12 | 16 | 1 | 1 | 81 |
| exact | C | 12 | 12 | 0 | 2 | 81 |
| under | A | 15 | 12 | 1 | 1 | 82 |
| under | B | 15 | 12 | 1 | 1 | 82 |
| under | C | 15 | 12 | 1 | 1 | 82 |
| over | A | 15 | 12 | 1 | 1 | 82 |
| over | B | 12 | 16 | 1 | 2 | 81 |
| over | C | 12 | 12 | 0 | 3 | 81 |
| shock | A | 15 | 15 | 2 | 1 | 82 |
| shock | B | 14 | 15 | 2 | 1 | 81 |
| shock | C | 12 | 15 | 1 | 2 | 81 |

출처: 아래 표준 Python 코드 실행. 보호 약속 miss는 실제 시작이 P보다 늦거나 미시작한 수, 분모는 항상 2. 일반 완료마감 miss는 완료가 자체 마감보다 늦거나 미완료, 분모 5. 전체 완료 분모 75+5+2=82개의 고정 작업. 전체 완료는 작지 OTIF가 아니며 신규 막힘도 아니다.

exact A에서 N4가 X를 15틱까지 잡아 U1을 막는다. B는 N4를 거절하여 U1을 T1에 시작할 수 있지만 U2도 T1이 필요하므로 16틱까지 기다린다. C는 N1을 거절해 T0를 확보하고 N4를 거절해 X를 확보한다. T2의 N3는 C에서도 수락된다. 이는 자원 고정 비율을 떼어놓지 않아도 비충돌 차량이 생산적으로 사용될 수 있음을 보여준다. 하지만 C에서 일반 N1/N4가 마감 초과하며 A의 N5는 마감을 초과한다. C가 일반 주문을 더 늦게 만든다는 경고다.

under에서는 C가 N1/N4를 승인하여 예약을 놓친다. over에서는 C가 실제 안전했던 N2까지 거절하고 일반 마감 위반이 증가한다. shock의 C는 T0로 U1을 지키지만 T1의 N2가 늦게 반환되어 U2를 놓친다. 이 모형은 예약 위반이 한 건이라도 발생 가능한 비선점 현실에서 예측만으로 확정 보장을 주장할 수 없다는 반례다.

**판정:** 정확 상한 조건에서는 C의 joint invariant가 통과, B는 모든 상류 약속 보호 요구를 충족하지 못함. 오차 스트레스에서는 C도 무조건 보장 주장 반증. 축소 시험의 일반 마감 위반 증가로 실제 비용/OTIF 계약 검증의 필요성이 강화되었다. 실제 29대 판의 총비용, OTIF, 새 blocked order 수, 법 위반 및 물리 위반: not found. 이 합성 시험에는 실제 장부/생산 경로가 없다.

### 8.3 실행 재현 코드 (Python 표준 라이브러리)

아래 코드는 외부 자료 없이 12개 팔×조건을 재현한다. 실험 목적상 background 25대의 완료 수는 독립적인 고정 작업의 산술값으로 합산하며 개별 이벤트를 실행하는 것은 T0~T3에 한한다.

~~~python
from itertools import product
from math import ceil

H, P = 30, 12
# truck, trailer, tour time, tractor/driver-only reposition, deadline
N = {
    "N1": (0, "Z", 10, 4, 15),
    "N2": (1, "Y", 6, 3, 15),
    "N3": (2, "V", 20, 0, 25),
    "N4": (3, "X", 15, 0, 18),
    "N5": (3, "W", 5, 0, 12),
}
U = {"U1": ((0, 1), "X"), "U2": ((1,), "Y")}

def keys(a, b):
    return ("T" + str(a), "D" + str(a), "R" + b)

def feasible(cal, protected):
    for xs in product(*[U[u][0] for u in protected]):
        groups = [keys(a, U[u][1]) for u, a in zip(protected, xs)]
        flat = [k for group in groups for k in group]
        if len(flat) == len(set(flat)) and all(cal.get(k, 0) <= P for k in flat):
            return True
    return False

def run(arm, mode):
    busy, predicted, started, done = {}, {}, {}, {}
    rejected = []
    protected = {"A": (), "B": ("U1",), "C": ("U1", "U2")}[arm]

    def available(ks, t):
        return all(busy.get(k, 0) <= t for k in ks)

    def launch(j, a, b, t, d, rep):
        ks = keys(a, b)
        assert available(ks, t)
        busy.update(dict(zip(ks, (t+d+rep, t+d+rep, t+d))))
        started[j], done[j] = t, t+d

    for j, (a, b, d, rep, due) in N.items():
        ks = keys(a, b)
        if not available(ks, 0):
            continue
        actual = d + (6 if mode == "shock" and j == "N2" else 0)
        pred = {"exact": d, "under": ceil(d*.6), "over": ceil(d*1.8),
                "shock": d}[mode]
        draft = predicted | dict(zip(ks, (pred+rep, pred+rep, pred)))
        if not feasible(draft, protected):
            rejected.append(j)
            continue
        launch(j, a, b, 0, actual, rep)
        predicted = draft

    for t in range(P, H):
        waiting = [u for u in U if u not in started]
        best, score = (), (-1,)
        for choices in product(*[(None,) + U[u][0] for u in waiting]):
            active = tuple((u, a) for u, a in zip(waiting, choices)
                           if a is not None)
            flat = [k for u, a in active for k in keys(a, U[u][1])]
            if len(flat) != len(set(flat)) or not available(flat, t):
                continue
            s = (len(active), int(any(u == "U1" for u, a in active)))
            if s > score:
                best, score = active, s
        for u, a in best:
            launch(u, a, U[u][1], t, 4, 0)
        if any(u not in started for u in U):
            continue
        for j, (a, b, d, rep, due) in N.items():
            if j not in started and available(keys(a, b), t):
                launch(j, a, b, t, d+(6 if mode == "shock" and j == "N2" else 0), rep)

    missed = sum(started.get(u, H) > P for u in U)
    ordinary_miss = sum(done.get(j, H+1) > N[j][-1] for j in N)
    complete = 75 + sum(v <= H for v in done.values())
    print(mode, arm, started.get("U1"), started.get("U2"),
          missed, ordinary_miss, complete, ",".join(rejected) or "-")

for mode in ("exact", "under", "over", "shock"):
    for arm in "ABC":
        run(arm, mode)
~~~

코드의 dict union 때문에 Python 3.9 이상이 필요하다. t=0에 즉시 시작하는 N만 평가하고 12 이후 실제 시작을 스캔하는 축소 모형임을 재차 명시한다. 이 결과를 실제 8.6일 게임에서의 효과로 해석하면 안 된다.

### 8.4 다음 단위시험: stop 이후 상태/자원 귀속 검증

| 시험 | 입력(합성) | 기대 판정 |
|---|---|---|
| 트랙터는 해제, 트레일러는 미해제 | T0 즉시 가용, X는 15틱까지 다른 도크에 점유, U1 P=12 | U1 불가능, 차량 대수만 보면 안 됨 |
| 트레일러 해제, 트랙터 위치 불일치 | X가 도크 반환, T0 10틱 완료 + 4틱 재배치 | P=12에는 T0 불가능 |
| 화물 선행관계 | 픽업 미완료 shipment에 배송 예약 | 거절 |
| 중간 하차 후 적재 불안정 | 기존 검사기가 특정 정차 후 하중/고정 위반 반환 | 경로 거절, 출발 전 검사 및 정차 후 재검사 |
| 운전자 휴식 충돌 | 500틱 연속 운전, 백필 30틱, 보호 첫 구간 20틱 | 550>540이므로 휴식/합법 대체 필요. 현행 법 상태에 위배되면 거절 |
| 여러 예약의 단일 대안 공유 | U1/U2가 T1에만 공동 도달 | 개별 검사 통과 가능, 공동 검사는 실패 |
| 불확실한 도크 | 두 후보가 공유 도크의 같은 미래 슬롯을 요구 | 도크 용량 1이면 거절 또는 다른 witness |
| stale calendar | 검증 직후 다른 투어가 자원 점유 | version mismatch, 재검증 |

위 사례는 직접 제안한 fixture이고 §8.2 실행표에 포함되지 않은 항목은 아직 미실행. 물리·시간 동기화 근거 https://doi.org/10.1016/j.cor.2022.106118 ; 법적 근거 https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; 판의 내부 한계 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

## 9. 실제 29대 판 실험 — 사전등록·반증 설계

### 9.1 기존 장부 보존 및 같은 수요

A=현재 무예약 정책, B=원약속 보호 한 건, C=모든 이미 약속한 상류 보호. 기존 후보·점수·회계·정차·법·물리 검사와 외생 주문 생성은 동일하다. B/C에서 같은 결정을 놓고 평가할 때 보호 집합만 바꾼다. 정확 oracle은 진단 팔 E_oracle이고 제품 후보가 아니다. fixed-stock guard, 시간창 변경, 추가 트럭, split/relay, 가격 페널티는 별도 팔이고 주 비교에 합치지 않는다.

모든 팔이 같은 seed s, 초기 상태 hash, 외부 수요 tape, 기존 코드 SHA, 법·물리 설정 hash를 사용한다. 사건 순서에 따라 전역 난수가 달라질 수 있기 때문에 외생 난수를 요청 ID·시간·이벤트 유형 등의 안정된 키로 고정하는 검사를 추가한다. 정책이 유발한 도크 대기와 생산 결과는 당연히 달라질 수 있다; 이를 외생 tape로 강제 동일화하면 안 된다. 근거: 내부 과제 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q115-crn-under-reordered-events.md .

실험 변수는 예측만 바꾸는 E_pred와 실제 세계의 공통 교란 E_world를 구분한다.

| 조건(제안) | 예측/실제 세계 변경 | 시험 목표 |
|---|---|---|
| E0 | 현행 추정기 및 공통 실제 판 | 제품 후보 |
| E1 | 상한/오차가 모두 정확한 합성 및 oracle 진단 | joint feasibility와 구현 자체 |
| E2 | 예측만 ×0.6, ×0.8 | 편향된 과소추정과 stale release |
| E3 | 예측만 ×1.2, ×1.8 | 과보호, 예약 유휴, 일반 작지 손해 |
| E4 | 공통 외생 교란 tape에서 도크 또는 도로 지연 블록 | 같은 실제 shock, 세 팔 동치 유지 |
| E5 | 최근 이력 분위수 및 동적 보정 vs 고정 패딩 | 위험-기회 균형 |
| E6 | 공동 Γ=0,1,2 등 예산형 스트레스 | 불확실성 형태의 민감도 |
| E7 | 특정 희소 트레일러/운전자 불가가 모든 팔에 공통 | 호환 그래프/복구 |

제안한 배수/Γ/블록은 실측 계수나 법적 허용치가 아니다. 실제 Leipzig 추정오차, 도크·노선별 지연 상관, 최적 α 및 Γ는 not found. 2022 PBS의 과소예측 실패, 2026 강건 PDP와 2024 온라인 보정에서 이런 종류의 시험을 도출했다. https://jsspp.org/papers22/3.pdf ; https://doi.org/10.1016/j.ejor.2026.03.031 ; https://jmlr.org/beta/papers/v25/22-1218.html .

### 9.2 기존 장부·지표의 정확한 분모

G는 게임 비용 단위, t는 틱, 작지 o의 수량 Q_o, due d_o, 실제 종료 c_o, 단위 지각 단가 λ_o [G/(수량·틱)]. 기존 엔진에서 부과하는 항을 그대로 둔다.

$$
C_{late}=\sum_{o:\,closed\ within\ horizon}\lambda_o Q_o\max(0,c_o-d_o),
$$

$$
C_{stop}=\sum_{p,t}c_p(t)\mathbf1\{\text{기존 판의 정지 판정}\},
\qquad C_{total}=C_{late}+C_{stop}+C_{truck}+C_{holding}+C_{other}.
$$

c_p(t)는 기존 정지 단가 G/틱, C_truck에는 기존 차량 비용 항. C_other는 실제 기존 장부의 기타 항이다. 구체 정지 조건은 기존 엔진 그대로. 기존 OTIF는 지평 내 납기 작지 중 실제 정시 종료 비율:

$$
OTIF=\frac{\#\{o:d_o\in H,\ closed,\ c_o\le d_o\}}{\#\{o:d_o\in H\}}.
$$

H는 기존 관측 구간(정확한 경계 포함 여부는 코드 정의대로), 비율 무차원. 내부 출처 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

지평 끝 미완료 작지의 지각비가 장부에 포함되지 않는 기존 의심은 백필 도입으로 고치지 않는다. 별도의 진단 L_H=Σ_{open,d_o≤H}λ_oQ_o(H−d_o) [G]와 open-overdue 건수는 기록하되 C_total에 더하지 않는다. 기존 장부는 여전히 공식 채택 관문. 보조 회계 대안은 별도 보고. 근거 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

### 9.3 계약 지표: 보장·경제성·새 막힘의 독립 관문

| 지표 | 정의 / 분모 |
|---|---|
| 공통 원약속 위반 | M/N, N은 정책과 무관한 공통 적격 요청 중 P^0가 관측 지평 내인 수; M은 P^0까지 미시작·늦게 시작한 수 |
| 발행률 | 실제 발행한 보호 약속 수 / 공통 적격 요청 수. 적격이 없으면 N/A |
| joint witness failure | 수락 직후 G'=0인 결정 수 / 검사 및 수락한 결정 수 |
| lateness severity | max(0,S_j−P_j^0) 틱, 미시작은 지평까지의 하한을 따로 표시 |
| 예약 유휴율 | 예약에 의해 가용 후보가 거절되어 유휴한 truck-ticks / (29×H) |
| 생산 운행률 | 화물 운송 주행 truck-ticks / (29×H), 대기/휴식/공차와 분리 |
| 자원별 점유 | 각각 tractor-, trailer-, driver-ticks / 해당 유형 총 관측 가능 resource-ticks |
| 새 막힘 | 같은 시드에서 B_P(s)\B_A(s), 기존 blocked-order ID 정의 그대로 |
| 물리·법 | 기존 검사기의 신규 위반 수. 빈 로그를 무위반의 증거로 오인하지 않음 |
| 예측 coverage/폭 | §5.4의 정의, 회복 불가능한 오류 및 일반 예약 거절과 같이 보고 |
| 비용/OTIF | §9.2의 기존 분모·부과 방식, 전후 동일 |

위 정의는 본 연구의 계측 제안이며 기존 blocked/판정 계약 출처 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q122-guardrail-metrics-acceptance.md ; 기존 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X003/webgpt.md .

A는 실제 예약을 발행하지 않으므로 B/C와 같은 N의 shadow promise를 계측한다. B의 보호 한 건은 실제 보호 범위가 좁음을 따로 공개한다. 재예약, 취소, 후보 제거, 원약속 늦추기, 지평 밖 이동으로 분모를 줄이지 않는다. 관측 N=0이면 해당 비율 N/A. 외생 취소와 정책 취소를 구분하고 이유를 남긴다.

### 9.4 통계·반증

시드 i에서 P∈{B,C}에 대하여 d_i^C=(C_{P,i}−C_{A,i})/C_{A,i}, d_i^O=100(OTIF_{P,i}−OTIF_{A,i}), d_i^M=M_{P,i}−M_{A,i}. 단위는 상대비율, %p, 건수. 분모 C_A=0은 기존 계약의 처리 방식이 없으면 N/A. B−C도 같은 시드로 비교한다. 표본 재추출은 seed 단위로 수행하며 동일 판 내 수천 투어를 독립 n으로 세지 않는다. 초기 15짝은 재현성/분산 예비에 쓰고 보정과 held-out confirmatory seed를 나눈다. 정확한 필요 짝 수는 실제 분산/효과 크기/계약을 확인하기 전에는 not found. 기존 Q122와 Q115의 원칙을 준수하며 계약의 구체 숫자를 만들지 않는다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q122-guardrail-metrics-acceptance.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q115-crn-under-reordered-events.md

채택 가설 H: 보호 시작 약속 위반이 감소하며 기존 비용·OTIF·새 막힘·법·물리 판정 계약 모두 통과한다. 다음은 반증/보류 조건이다.

1. 정확 상한 및 가용 상태가 모두 성립한 시험에서 G'가 깨지거나 P^0까지 보호 투어가 출발하지 않음 → 구현/보장 반증.
2. 불확실성 허용 범위 안의 시험에서 원약속 보호 목표를 위반함 → 강건성 주장의 반증. 허용 범위 바깥 오차도 실제 miss로 계상. 위험 예산의 보장과 사건 실측을 혼동하지 않음.
3. 원약속 miss를 줄였지만 기존 상대 비용 상한·OTIF 비열등 관문을 통과하지 못함 → 채택 가설 반증. 신뢰구간이 넓어 관문 통과 여부가 미정이면 미판정.
4. 새 blocked order가 발생하거나 기존 법·물리 검사 위반이 신규 발생함 → 기존 계약에 따라 거절.
5. 공통 적격 요청을 사후 변경·삭제하거나, 원약속을 늦추거나, 수요·장부·차량 대수·법 규칙을 변경 → 비교 무효.
6. 예약 검사 지연 때문에 결정 budget을 초과하거나 stale witness로 수락 → 성능/안전 실패. 실제 budget 수치 not found.

실제 29대 판 결과 입력 양식:

| 팔 | 공통 miss/분모 | 실제 발행 miss/분모 | Δ 비용 및 CI | Δ OTIF 및 CI | 새 막힘 ID/시드 | 신규 위반 | 채택 |
|---|---|---|---|---|---|---|---|
| A | not found | N/A | 기준 | 기준 | 기준 | 기준 | 미실행 |
| B | not found | not found | not found | not found | not found | not found | 미판정 |
| C | not found | not found | not found | not found | not found | not found | 미판정 |

§8 실행값은 위 표의 빈칸에 옮기지 않는다.

## 10. 전이 우선순위 및 구현 경계

[제안] 첫 구현은 세 단계가 좋다. (i) 계측 전용: 기존 배차를 바꾸지 않고 P^0 및 후보가 joint witness를 깨는지를 shadow 모드로 기록. (ii) C/B를 동일 candidate score의 feasibility filter로 붙여 작은 fixture와 기존 원판에서 비교. (iii) 검증 후에만 추정기나 새로운 score를 개선한다. 외부 OR solver 및 ML을 먼저 붙여 후보의 평가 목적을 바꾸면 예약 효과를 분리할 수 없다.

권장 검사 흐름: 기존 물리/운전/화물 검사 → 영향 자원과 약속 집합 조회 → 후보 임시 삽입 → joint allocation 및 시간/상태 검사 → 달력 version 원자 검증 → 실제 출발. 실행 중 모든 stop과 resource release에서 상태 재검사. 예약 위반 발생 시 복구 및 원약속 감사. 기존 장부에 예약 벌점을 추가하지 않는다. Slurm/PBS의 설정과 자원 동기화 연구를 참고했으며 프로젝트 파일 또는 실행 코드를 수정하지 않았다. https://slurm.schedmd.com/sched_config.html ; https://jsspp.org/papers22/3.pdf ; https://doi.org/10.1016/j.cor.2022.106118

| 전이 여부 | 항목 | 이유/원출처 |
|---|---|---|
| 바로 단위시험 | 자원별 달력, 한 투어 한 witness, 원약속 보존, 부분 해제 | https://slurm.schedmd.com/sched_config.html ; https://doi.org/10.1016/j.cor.2022.106118 |
| 보수적으로 시험 | 확률적 duration과 Γ-robust, drift calibration | https://doi.org/10.1016/j.ejtl.2022.100099 ; https://doi.org/10.1016/j.ejor.2026.03.031 ; https://jmlr.org/beta/papers/v25/22-1218.html |
| 진단만 | oracle/경제학 희소 가치, 의료 예비 용량 | https://doi.org/10.1287/opre.2021.0695 ; https://doi.org/10.1007/s12063-020-00172-x |
| 전이 금지 | 작업 kill, 실제 미래 duration 이용, 법 완화, 신규 차량 투입을 같은 팔의 효과로 표시 | https://jsspp.org/papers22/3.pdf ; https://doi.org/10.1016/j.ejtl.2022.100099 ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| 나중 별도 실험 | 약속 가격, 예약 마감 재정의, 새로운 도크 정책, split/relay | 내부 기존 계약 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q122-guardrail-metrics-acceptance.md |

## 11. 조사 한계와 미확인 증거

- 기존 X003 원문은 GitHub 플러그인으로 확인했다. 새 보고서에서 일반 HPC 역사·기존 축소 결과를 반복하지 않으려고 문헌·시험을 차별화했다.
- 논문 출판사 접근 제한: Wang(2023)은 대학 출판본 텍스트, Abreu(2026)는 2025 공개 초고 텍스트, Metz(2024)는 공개 초고와 색인 본문, PBS(2022)는 학회 공개 본문을 읽었다. PDF 페이지 스크린샷을 시도했으며 PBS 첫 페이지는 확인, 나머지 세 PDF는 cache miss였다. Wang 표/Abreu 초고 표의 수치는 추출 본문에 의존한다.
- Melchiori(2023), Yang(2026), 수술실 두 연구, Zhang(2021), 분류 및 일부 최근 HPC 연구는 공개 초록/색인 및 서지 중심이다. 해당 원문 전체 수치, 최종판 표, 실배치 증거를 확인하지 못한 곳은 not found로 표시했다.
- Malabanan seed는 검색 인덱스에 노출된 출판사 원문 일부를 확인했으나 직접 open 실패. 2026년 12월 표시는 향후 권호 표기이며 조사일 전에 검색에 노출되었다는 점만 확인했다. 정확한 전체 원문 및 재현 코드 릴리스 not found. Slurm 두 문서는 직접 확인했다.
- 실제 자동차 상류 예약의 독립 현장 실험, 실차 트랙터/트레일러/화물·stop의 paired state 데이터, 실제 판 예측오차 분포, 29대 A/B/C 비용·OTIF·새 blocked orders, 기존 수치화된 판정 계약 및 실시간 처리 제한: not found.
- 공개 코드의 설치·실행 및 원자료 다운로드/해시 확인을 하지 않았다. 실제 사용 전에 라이선스와 접근 조건 확인이 필요하다.
- 직접 실행한 축소 모형은 Python 12개 조합이며, 25대의 독립 작업은 산술 합산하고 실제 이벤트는 4대에 한정했다. 일반 마감은 실제 작지가 아니다. 임의 결정한 P=12, H=30, 오차배수, 준비시간, 재스캔 시점과 자원 호환성은 반례를 위한 합성 설계다.
- 본 연구의 실제 판 채택 결론은 미판정. 엔진을 변경하거나 원 장부·법적 규칙·외부 수요를 변경하지 않았다.

## 12. 최종: 이웃 분야·최근 동향이 우리 판의 결정을 바꾸는 점 → 출처

| 바뀌는 결정 | 직접 지지하는 출처 URL |
|---|---|
| 차량 대수 가드 대신 트랙터·트레일러·운전자·도크·화물의 공동 witness를 보존하고 정차마다 재검사 | https://doi.org/10.1016/j.cor.2022.106118 ; https://slurm.schedmd.com/sched_config.html |
| 보호 한 건과 복수 공동 보호를 구분하고, 대안 중 하나만 확정하며 원약속 불변 | https://slurm.schedmd.com/sched_config.html ; https://slurm.schedmd.com/reservations.html |
| 개별 분위수뿐 아니라 전체 약속 실패확률 및 동시 지연의 강건 예산을 계측 | https://doi.org/10.1016/j.ejtl.2022.100099 ; https://doi.org/10.1016/j.ejor.2026.03.031 ; https://optimization-online.org/wp-content/uploads/2025/01/preprint_the_robust_pdptw.pdf |
| 평균 오차 감소보다 과소추정, 초과 크기, 실제 예약 무효를 우선 검증; 예측으로 차량을 강제 종료하지 않음 | https://jsspp.org/papers22/3.pdf ; https://link.springer.com/article/10.1007/s11227-026-08422-8 |
| 온라인 적응 보정은 미래를 알지 못하는 상태에서 시험, 장기 coverage를 개별 약속 보장으로 오인하지 않음 | https://papers.nips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://proceedings.mlr.press/v162/zaffran22a.html ; https://jmlr.org/beta/papers/v25/22-1218.html |
| 놓친 예약은 원마감 감사와 재계획을 분리; 대체 자원/복구가 기존 법·물리 제약을 지켜야 함 | https://doi.org/10.1016/j.trc.2026.105781 ; https://jsspp.org/papers22/3.pdf |
| 예비 용량과 대기 후보를 함께 평가하되 약속 변경 및 차량 추가는 별도 팔 | https://doi.org/10.1007/s12063-020-00172-x ; https://doi.org/10.1016/j.ejor.2021.09.010 ; https://doi.org/10.1016/j.ejtl.2022.100099 |
| 희소하고 재사용 가능한 자원의 가치는 별도 진단; 경쟁비율·shadow price를 장부에 옮기지 않음 | https://doi.org/10.1287/opre.2021.0695 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| HPC 최근 trace와 운송 route/stop/package 사례를 분리하여 재현하고 사용 조건 확인 | https://jsspp.org/workload/index.php?page=meta23 ; https://www.jsspp.org/workload/ ; https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://github.com/TimNiemann/RVRP-HTW |
| 29대 동일 수요의 A/B/C 비교에서 정확·과대·과소·공통 충격 모두 검사하고 비용·OTIF·새 막힘 계약을 동시에 통과한 경우만 채택 | 본 보고서 §8–9의 합성 실행/제안; https://jsspp.org/papers22/3.pdf ; https://www.sciencedirect.com/science/article/pii/S2590005626006971 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q122-guardrail-metrics-acceptance.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q115-crn-under-reordered-events.md |
