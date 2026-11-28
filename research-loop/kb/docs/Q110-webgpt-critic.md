---
id: Q110-webgpt-critic
question_id: Q110
domain: logistics
source: webgpt-critic
title: 트럭 시간 · 단계별 재고의 쌍대가격(유량 LP)으로 배차 점수 만들기
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q110 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q110 비판적 연구 보고서 — 그림자가격이 맞아도 배차가 틀리는 조건

조사일: 2026-11-29 (한국 시간). 대상: 자동차 다단계 인바운드 물류 시뮬레이터 TAKT. 연구 관점: 반대 증거, 무효 결과, 알려진 오용, 가정 위반, 반증 시험. 실제 TAKT 엔진 실행 보고서가 아니다.

## 0. 결론: 가격은 회계적 사실이 아니라 반증 가능한 모델의 출력이다

**권고: 단일 LP 쌍대가격을 배차의 확정적인 우선순위나 증차의 가격으로 쓰지 않는다. 우선 계측 전용으로 도입하고, 방향별 민감도·정수 실행 가능성·불확실성·장부 말단을 각각 검증한 뒤, 고정 가격/무가격 정책과 제한된 재시뮬레이션을 이기지 못하면 제어용 가격을 폐기한다.**

이것은 LP 쌍대성에 대한 반론이 아니다. 쌍대성은 정해진 완화 문제 안에서 성립한다. 그러나 ① 그 완화의 목적값, ② 실제 이산 엔진에서 자원 한 단위를 더 주었을 때의 가치, ③ 그 값을 이용해 행동을 바꾼 정책의 성과는 서로 다른 검증 대상이다.

| 반대 증거 | 실제 확인 결과 | 우리 사례에서 반증할 주장 |
|---|---|---|
| 축퇴된 LP의 dual 오용 | 최적 dual 값과 방향별 실제 한계가격이 일치하지 않을 수 있음 | 솔버가 반환한 숫자 하나가 부품의 유일한 가치다 |
| 재최적화의 역효과 | 축퇴된 수익관리 모형에서 매번 재계획이 고정 정책보다 손해인 반례 | 더 자주 가격을 바꾸면 항상 좋아진다 |
| 계획창 연장의 무효 결과 | 동적·확률적 재고경로 실험에서 창 연장이 비용을 개선하지 못함 | 길게 보면 무조건 좋은 배차가 나온다 |
| 부품 공용화의 역전 | 리드타임 및 배분 규칙에 따라 정수 재고 투자 증가 가능 | 한 단계의 재고 효율 개선은 조립에 항상 이롭다 |
| 정수 모형과 완화의 괴리 | 재고경로 문제에서 formulation 강화 및 입력 순서가 제한시간 내 하한 품질에 영향을 줌 | LP가 잘 풀렸으므로 실제 투어도 잘 풀렸다 |
| 시간 집계 오류 | 일중 수요·고갈을 구분한 재고경로 연구에서 기간 단위 모형 대비 큰 개선 보고 | 같은 기간의 총공급·총수요가 맞으면 충분하다 |

각 행의 원출처: Aucamp & Steinberg (1982) https://doi.org/10.1057/jors.1982.118 ; Ho (2000) https://doi.org/10.3233/INF-2000-11406 ; Bumpensanti & Wang (2020) https://doi.org/10.1287/mnsc.2019.3365 ; Coelho, Cordeau & Laporte (2014) https://doi.org/10.1016/j.cor.2014.07.001 ; Song & Zhao (2009) https://doi.org/10.1287/msom.1080.0235 ; Coelho & Laporte (2014) https://doi.org/10.1016/j.ijpe.2013.11.019 ; Alarcon Ortega et al. (2024) https://doi.org/10.1016/j.cor.2023.106503 .

### 0.1 기존 일반 보고서와 차이 및 자료 접근

GitHub master의 기존 Q110 일반 보고서(확인한 blob SHA a2b36b182676072a6fe273808282ab50f133132d)를 읽었다. 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q110/webgpt.md . 그 보고서의 기본 네트워크 LP, ADP, bid price, ATO, 유한차분, 일반적인 A/B 설계를 재전재하지 않는다. 본 문서는 기존 보고서에서 이미 인용한 문헌보다 새로운 반대 근거를 우선하며, 원 보고서의 결론을 시험 대상으로 취급한다.

검색어: true shadow prices degeneracy, re-solving worse revenue management, degenerate deterministic LP regret, dynamic stochastic inventory routing longer planning horizon, commonality counterexample ATO, inventory routing input ordering LP, schedule nervousness, intra-day inventory depletion, benchmark replication. 출판사 및 대학 기록, 저자 공개 작업논문, arXiv, CIRRELT, 공식 소프트웨어 저장소를 확인했다. Bumpensanti & Wang의 공개 원고 Figure 3과 Ho의 논문 표지를 페이지 이미지로 확인했다. CIRRELT 작업논문의 수치 표와 Song & Zhao의 공개 원고는 텍스트 추출로 확인했다(해당 표의 이미지 요청은 실패). 일부 출판사 본문은 403/캐시 오류로 초록·기관 기록만 확인 가능했다. 작업논문과 최종판은 동일한 수치라고 가정하지 않는다. 전수조사나 독립 재현 실험은 수행하지 않았다.

표기: [정리] 수학적 조건 아래 확립된 결과, [반례] 특정 조건에서 성립하지 않는 명제, [보고] 문헌의 계산·시뮬레이션 결과, [제안] 본 연구에서 만든 검증 방법, [미확인] not found. 문헌의 계산실험은 실제 자동차 공장 현장 실측과 구별한다. 아래의 CU는 시뮬레이터 비용단위이며 예제의 숫자는 모두 인위적으로 정한 것이다. 과제에서 제공한 장부·시간 조건은 외부 연구 결과로 인용하지 않는다.

## 1. (a) 가격이 가리키는 대상과 숨은 정보 가정

### 1.1 서로 대체할 수 없는 네 가지 가격

결정 시각 t에 현재 알고 있는 상태를 s, 공개 정보 집합을 F_t, 합법적·물리적으로 실행 가능한 첫 행동을 a, 고정 후속 정책을 P, 미래 외생 사건을 W라고 하자. 비용은 낮을수록 좋다. 다음의 네 값을 같은 이름으로 부르는 것부터 금지한다.

| 수량 | 엄밀한 조작 | 단위 | 잘못된 해석 |
|---|---|---|---|
| LP 자원시간 가격 | 같은 연속 LP의 특정 시간 예산 RHS를 미소 증가 | CU/truck-hour | 실제 증차 가치 |
| LP 단계 재고 가격 | 위치·품목·가용시각이 동일한 재고 RHS를 미소 증가 | CU/part | 해당 부품의 영구적 고유 가치 |
| 이산 자원 추가 가치 | 동일 상태·외생 사건에서 실제 합법적인 운송 가능량/포장단위 추가 | CU/개입 또는 CU/hour | 단일 LP 미분값과 반드시 같다 |
| 배차의 행동 가치 | 첫 행동만 변경하고 후속 정책을 동일하게 유지한 기대 비용차 | CU/행동 | 자원가격×사용량만으로 완전히 설명됨 |

[제안] 마지막 두 수량의 기준은 각각 다음과 같이 정의한다.

$$
M_P(s,e)=E[C_P(s,W)-C_P(s\oplus e,W)\mid F_t],
$$

$$
Q_P(s,a_0)-Q_P(s,a)=
E[C(s,a_0,P,W)-C(s,a,P,W)\mid F_t].
$$

e는 합법적으로 실행 가능한 구체적인 자원 개입이다. C는 사전에 정한 동일 종료 및 비용 장부에서 계산한다. 첫 식에서 e를 얻는 조달 직접비를 포함할지 고정한다. 두 식은 최적 정책의 가치가 아니라 고정한 후속 정책의 조건부 가치이다. 정책 P를 바꾸거나 종료점을 다르게 잡으면 서로 다른 수량이다. LP의 미분이 방향·활성 제약에 의존하는 근거: Ho (2000), Informatica 11(4), 421–434, https://doi.org/10.3233/INF-2000-11406 .

### 1.2 의사결정 시점의 정보 계약

[제안] 다음은 예측·정보 누출·실행성 가정을 고의로 깨뜨리는 시험용 목록이다. 이미 출발한 차량과 예약된 도크는 되돌릴 수 없는 상태로 고정한다. 출발하지 않은 투어도 취소 비용 및 확정 여부를 구별한다.

| 정보 | F_t에 허용되는 것 | 금지하거나 검증할 것 |
|---|---|---|
| 작지·BOM | 현재 공개된 수량, 릴리스와 납기, 배치 원단위, 설비 상태 | 미래 난수에서 생성될 작지, 비공개 미래 설비 고장 |
| 차량 | 위치, 적재, 잔여 합법 운전/근무 시간, 확정 예약, 관측 ETA | 다음 운행의 실제 랜덤 주행시간, 모든 차량시간의 완전 교환 가능성 |
| 재고 | 실제 가용량, 이미 예약된 양, 도착 예정, 시점별 도크 상태 | 공급사 총재고를 조립공장 현재 재고처럼 취급 |
| 미래 | 예측 모델 버전, 예측 생성 시각, 분포/상관/시나리오 | 실제 미래 경로를 입력한 perfect foresight를 온라인 정책 성과로 발표 |
| 비용 | 정지·지각·직접비 정의, 물리 단위와 종료 처리 | 가격을 실제 지급비로 더하거나 두 번 차감 |

재고경로에서 수요가 순차 공개되고 예측을 이용하는 온라인 가정과 정태 문제를 구분한 출처: Coelho et al. (2014), Computers & Operations Research 52, 55–67, https://doi.org/10.1016/j.cor.2014.07.001 . 수익관리에서 미래를 아는 hindsight optimum과 실제 비예견 정책을 구분한 출처: Bumpensanti & Wang (2020), Management Science 66(7), 2993–3009, https://arxiv.org/pdf/1802.06192 (§2 및 §3).

## 2. (b) 표준 방법을 공격하는 수학적 반례

### 2.1 축퇴: 최적해가 유일해도 최적 가격은 여러 개다

[정리] 동일한 A,c를 가진 최소화 LP를

$$
V(b)=\min_{x\ge0}\{c^\top x:Ax\ge b\}
=\max_{y\in Y} b^\top y,\quad Y=\{y\ge0:A^\top y\le c\}
$$

로 표현한다. 차량시간 상한은 부호를 바꿔 이 형식에 넣을 수 있다. 유한 최적값 및 방향별로 국소 실행 가능성을 가정한다. 최적 dual 집합을

$$
Y^*(b)=\{y\in Y:b^\top y=V(b)\}
$$

라 하자. 값함수는 convex piecewise linear이며 해당 점의 최적 dual은 subgradient이다. 그러므로 임의의 최적 dual y*에 대해

$$
V(b+d)\ge V(b)+y^{*\top}d.
$$

실제 RHS 변화로 정확히 표현된 같은 LP에서 예측 절감액 -y*^T d는 실제 절감액의 상계가 된다. 그러나 새로운 후보가 목적계수·제약행·행렬·정수 실행성을 바꾸면 이 상계를 그대로 적용할 수 없다.

유한 방향미분이 존재하는 방향에서는

$$
V'(b;d)=\lim_{\epsilon\downarrow0}
\frac{V(b+\epsilon d)-V(b)}{\epsilon}
=\max_{y\in Y^*(b)}y^\top d.
$$

[정리의 응용] 동일 좌표의 증가와 감소 가격이 다를 수 있다. 추가 공급 상한 B를 갖는 최소비용 LP로 다시 쓰면 해당 상한의 승수 lambda>=0이고, 가격 후보 구간은 최적 dual 집합에서 해당 lambda를 최소·최대화하여 구한다. 공급을 늘리는 방향의 비용 절감 미분은 최소 lambda, 공급을 줄이는 방향의 비용 증가 미분은 최대 lambda에 대응한다. 비유일한 점에서 좌표별 최소값들을 모아도 일반적으로 하나의 동시에 실현 가능한 최적 dual 벡터가 아니다.

D. C. Aucamp & D. I. Steinberg (1982), The Computation of Shadow Prices in Linear Programming, Journal of the Operational Research Society 33(6), 557–565, https://doi.org/10.1057/jors.1982.118 ; 저자들의 선행 기술보고서 (1979), Washington University WUCS-79-11, https://repository.library.washu.edu/cse_research/870/ . James K. Ho (2000), Computing True Shadow Prices in Linear Programming, Informatica 11(4), 421–434, https://doi.org/10.3233/INF-2000-11406 ; 공개 PDF https://journals.sagepub.com/doi/pdf/10.3233/INF-2000-11406 . 두 연구 모두 LP 소프트웨어의 최적 dual을 무조건 경제적 한계가치로 읽는 문제를 지적한다. 위 방향미분 및 상계 식은 이 쌍대 표현으로부터 본 보고서에서 유도한 것이다. 현대 특정 솔버에서 이 문제가 실제 TAKT 가격 오류를 발생시킨 사례: not found.

#### 반례 A: 이미 부품 한 쌍이 있는 조립공장

[자체 반례] 완제품 1개에 A와 B 각각 1개가 필요하고, 추가 완제품마다 100 CU의 손실을 피한다고 가정한다. 수요 상한은 10개로 충분히 크다. 최대 회피손실 F는

$$
F(A,B)=100\min(A,B,10).
$$

기준 A=B=1에서 한계가격을 계산하면 dual은 p_A+p_B=100, p_A,p_B>=0인 모든 조합이 가능하다.

| 개입 | 실제 회피손실 증가 [CU] | p_A=100,p_B=0으로 예측 [CU] |
|---|---:|---:|
| A만 1개 추가 | 0 | 100 |
| B만 1개 추가 | 0 | 0 |
| A와 B 각각 1개 추가 | 100 | 100 |
| A 1개 제거 | -100 | -100 |
| B 1개 제거 | -100 | 0 |

p_A=p_B=50으로 평활화해도 각 단독 추가의 0을 재현하지 못한다. 각 부품 단독 증가의 참값 0을 별도로 추정한 뒤 합산하면 공동 개입 100을 놓친다. 여기서 dual이 틀린 것은 아니다. 동일 점에서 서로 다른 방향의 가치가 다르다는 것이다. 독립적으로 교정한 부품가격의 합이 모든 투어 조합을 평가할 수 있다는 주장은 이 반례로 기각된다. 이론 출처: Ho (2000) https://doi.org/10.3233/INF-2000-11406 ; 자체 계산.

[제안] 공동 배송 상호작용을

$$
J(A,B)=G(A+B)-G(A)-G(B)
$$

로 기록한다. G는 동일 기준에서의 회피비용 증가 [CU]. J가 양수면 해당 개입에 상보성이, 음수면 공유 병목 등의 대체효과가 있다. 양/음 모두 가능하고 가산 점수의 오차로 바로 측정된다. ATO 공용품 재고에 배분 규칙이 중요하다는 외부 근거: Song & Zhao (2009) https://doi.org/10.1287/msom.1080.0235 .

### 2.2 유체 완화가 정수 배치의 문턱을 없애는 문제

[자체 반례] 유일한 트럭 투어는 연속해서 2시간 필요하다. 현재 가용 예산 B=1시간이다. 투어를 끝내면 100 CU 정지 손실을 피하며 직접비는 이 예제에서 0. 완화에서 x를 투어 완료량, 정수 모형에서는 실제 완료 여부로 둔다.

$$
V_{LP}(B)=\min\{100(1-x): 2x\le B,\ 0\le x\le1\},
$$

$$
V_{IP}(B)=\min\{100(1-x):2x\le B,\ x\in\{0,1\}\}.
$$

| B [truck-hour] | LP 비용 [CU] | 이산 비용 [CU] |
|---:|---:|---:|
| 0 | 100 | 100 |
| 1 | 50 | 100 |
| 1.5 | 25 | 100 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |

B=1에서 LP 가격은 50 CU/hour. 실제 추가 0.5시간의 가치는 0 CU, 추가 1시간의 가치는 100 CU다. 따라서 실제 한계 가격은 개입 크기에 따라 0과 100을 오간다. LP 목적값의 정수 하한 성질이 실제 자원가치의 하한 또는 상한까지 보장하지는 않는다. 예제의 50,100은 실측 범위가 아니다.

정수 제약이 LP의 민감도 해석을 깨뜨리는 실제 재고경로 모형 근거: Coelho & Laporte (2014), Improved solutions for inventory-routing problems through valid inequalities and input ordering, International Journal of Production Economics 155, 391–397, https://doi.org/10.1016/j.ijpe.2013.11.019 . 기존 보고서와 중복하지만 MILP dual에 관한 권위 있는 구현 경고: https://support.gurobi.com/hc/en-us/articles/360034305272-How-do-I-retrieve-the-dual-Pi-values-for-a-MIP-problem .

같은 문제는 최소 상하차 단위, 최소 배치 크기, 전량 완료해야 닫히는 작지, 도크의 점유구간, 운전자의 휴식 문턱에서도 검증해야 한다. 이는 TAKT 구조에서 도출한 위험 가설이다.

### 2.3 트럭시간의 완전 대체 가능성 반례

[자체 반례] 출발지 S에서 납기 전 연속 2시간이 필요하다. 상태 X: S에 트럭 1대가 2시간 이용 가능. 상태 Y: S에 각각 1시간씩 이용 가능한 트럭 2대, 도중 화물 교체 불가. 총 truck-hour는 모두 2이지만 X에서만 투어가 가능하다. 나머지 1시간이 다른 지역에 있다면 더 명백하다. 따라서 총시간 상한의 multiplier만으로 상태 X와 Y의 차이를 구별할 수 없다.

[제안] 시간의 실제 상품 정의를 구체화한다. origin, earliest departure, latest completion, 차량/기사 상태, 적재 능력, 도크 및 합법적 운행 여부를 포함하고, 동일한 1시간의 증분에도 위치·연속성에 따라 다른 상품 ID를 사용한다. 아무 데서나 쓸 수 있는 시간 상한을 늘린 것은 임금·감가상각을 포함하는 실제 차량 계약과 다르다. 30초 틱의 가격을 시간으로 환산하려면 같은 자원에 대해 120을 곱하지만, 트럭 대수의 가치에는 그대로 적용하지 않는다.

운송 가능 시간 및 차량 시공간 상태의 모델 필요성에 대한 선행 근거(기존 보고서와 중복, 연결에만 사용): Powell (1986), Transportation Science 20(2), 117–129, https://doi.org/10.1287/trsc.20.2.117 . 공개 VRP 구현에서 차량별 용량·운행시간·다중 depot·reload를 서로 다른 제약으로 제공하는 근거: https://pyvrp.org/stable/ .

### 2.4 기대값 유체 모델: 평균 공급은 동시에 도착한 공급이 아니다

[자체 반례] 다음 시점에 조립 1개를 완성해야 한다. 확률 1/2로 A=2,B=0이 도착하고, 확률 1/2로 A=0,B=2가 도착한다. 평균 입력은 A=B=1이므로 평균 LP는 1개 조립 가능하다고 평가한다. 실제 두 시나리오에서는 모두 0개이다.

$$
E[\min(A,B,1)]=0\ne\min(E[A],E[B],1)=1.
$$

다른 분포로 (A,B)=(0,0),(2,2)를 각각 확률 1/2로 주면 주변 분포와 평균은 동일하지만 실제 기대 조립수는 0.5이다. 독립 SKU 예측의 평균과 분산만으로는 공동 공급 도착의 확률을 결정할 수 없다.

같은 A,c에서 확률적인 RHS b의 convex LP 비용 V(b)에 대해서는 Jensen 부등식으로

$$
V(E[b])\le E[V(b)]
$$

이다(기댓값 및 실행 가능성 조건). 고정된 완화의 평균 입력 비용은 그 완화의 평균 비용보다 낙관적일 수 있다. 도착시간에 따라 행렬 A가 달라지거나 비예견 제약이 있는 다단계 모형에 이 부등식을 무조건 옮기지는 않는다. 위 반례 및 식은 자체 계산/유도다. 평균 입력 LP의 반복 최적화가 자동으로 확률적 최적 제어가 되지 않는다는 실질적 근거: Bumpensanti & Wang (2020) https://doi.org/10.1287/mnsc.2019.3365 . 공동 가용성이 리드타임·배분에 따라 달라진다는 근거: Song & Zhao (2009) https://doi.org/10.1287/msom.1080.0235 .

### 2.5 시점 집계와 정지비의 잘못된 대리 목적

[자체 반례] 길이 60틱인 한 LP 구간에 필수 부품 1개가 59틱째 도착한다고 하자. 수요는 0틱에 있고 라인은 비어 있다. 구간 전체 순공급=순소비로 기록하면 기간 부족량 0이 된다. 하지만 도착 전에는 배치를 시작하지 못하며, 틱의 이벤트 순서가 도착 후 시작이라면 0~58틱의 59틱 동안 재료 부족 정지비가 발생한다. 입고가 구간 맨 처음 발생한 다른 시나리오와 총공급·총수요가 같아도 장부는 다르다.

또한 필요 100개인 배치의 부족량이 1개인 상태와 99개인 상태는 실제로 둘 다 시작 불가다. 1개 부족 상태에 마지막 1개를 공급하면 즉시 정지 해소가 가능하지만, 99개 부족 상태에 1개를 공급해도 정지 상태는 그대로다. 선형 shortage penalty가 1개당 동일 회피비를 붙이면 구분하지 못한다. 이때 정지 이벤트는

$$
l_{it}=\mathbf1\{\text{demand}_{it}>0,\ \text{line free}_{it},\
\exists k:I_{ikt}<a_{ik}b_i\}
$$

로 정의한다. a는 단위 제품당 부품 수, b_i는 배치 제품 수, I는 실제 가용 재고. 정지비는 sum_{i,t} c_i^stop l_it, c_i^stop 단위 CU/tick. 실제 엔진이 이와 다른 이벤트 조건을 사용한다면 엔진 정의를 우선한다.

외부의 시간 집계 반대 근거: Emilio J. Alarcon Ortega, Sebastian Malicki, Karl F. Dörner & Stefan Minner (2024), Stochastic inventory routing with dynamic demands and intra-day depletion, Computers & Operations Research 163, 106503, https://doi.org/10.1016/j.cor.2023.106503 ; 기관 기록 https://ucrisportal.univie.ac.at/en/publications/stochastic-inventory-routing-with-dynamic-demands-and-intra-day-d/ . 일중 고갈을 모델링한 재고경로 연구로, 정지 틱·정수 BOM을 동일하게 검증한 논문은 아니다.

### 2.6 가격을 두 번 차감하는 구조적 오용

[제안] 동일 후보 a를 강제한 LP 전체 최소비용을 V_a, 기준 후보 강제 LP를 V_0라 하면 G_LP=V_0-V_a에는 해당 목적함수·제약 내의 기회비용이 이미 반영되어 있다. 동일한 최적화 문제에서 G_LP에 동일 자원시간 dual×사용량을 다시 차감하면 같은 기회비용을 중복 적용할 수 있다. 다른 방식인 reduced cost는 특정 목적함수·행 정의와 별도 bound까지 포함하여 해석해야 한다.

반대로 후보의 직접 운송비만 차감하고 미래 차량 위치의 가치를 빼먹으면 시간 예산은 충분하지만 다음 운송이 불가능한 후보를 선호할 수 있다. 두 접근을 섞지 않고, 가격 점수와 forced reoptimization 점수를 서로 다른 실험 팔로 유지한다. 이 절은 쌍대정의의 응용 및 자체 설계 가설이다. 근거: Ho (2000) https://doi.org/10.3233/INF-2000-11406 ; 기존 일반 보고서 §3.6 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q110/webgpt.md .

## 3. (b,c) 논문에서 실제로 보고한 부정적·무효 결과

### 3.1 더 자주 풀면 손실이 줄어든다는 명제의 직접 반례

William L. Cooper (2002), Asymptotic Behavior of an Allocation Policy for Revenue Management, Operations Research 50(4), 720–727, https://doi.org/10.1287/opre.50.4.720.2855 ; 연구자 소속기관 기록 https://experts.umn.edu/en/publications/asymptotic-behavior-of-an-allocation-policy-for-revenue-managemen/ .

[반례] 결정론적 LP에서 얻은 배분 정책을 확률적 환경에서 분석하면서, 예약 진행 중 배분 갱신이 기대수익을 낮출 수 있음을 보였다. 이 연구의 출판사/기관 초록에서 확인한 범위의 주장이다. 상세 수치표 및 자동차에 직접 대응하는 복제 자료: not found.

Pornpawee Bumpensanti & He Wang (2020), A Re-Solving Heuristic with Uniformly Bounded Loss for Network Revenue Management, Management Science 66(7), 2993–3009, https://doi.org/10.1287/mnsc.2019.3365 ; 공개 저자 원고 v3(2018), https://arxiv.org/abs/1802.06192 및 https://arxiv.org/pdf/1802.06192 .

[정리/반례] 요청 도착을 기대값으로 치환한 DLP의 단순 반복 해법은 최악의 축퇴 사례에서 재계획을 하지 않는 방법과 같은 차수의 수익 손실을 보일 수 있다. 저자들의 DLP는 다음 형식이다(기호 재정의).

$$
\max_{0\le x_j\le\alpha_j}\sum_j r_jx_j,\qquad
\sum_j a_{\ell j}x_j\le B_\ell/T.
$$

x_j=단위 시간당 수락량, alpha_j=요청 도착률, r_j=수락 시 수익, a_lj=요청당 자원 소비량, B_l=전체 가용량, T=기간. 매 재계획에서 B_l/T를 잔여용량/잔여기간으로 교체한다. 저자들이 비교한 FR(frequent re-solving)은 DLP 해에 의한 확률 수락, SPA(static probabilistic allocation)는 처음에만 최적화한다. 이는 raw dual로 결정론적 투어를 순위화하는 TAKT와 동일 알고리즘은 아니지만, 평균 완화의 반복 갱신 자체가 우월성을 보장하지 않는 반례다.

공개 원고 §3.1, Figure 3의 재현 조건: 한 자원, 두 요청 유형, 각각 Poisson rate 1, 요청마다 자원 1단위 소비, B=T, T=500,1000,...,5000, 1,000 sample paths. LP 최적해는 x=(1,0)으로 유일하나 축퇴되어 있다. 저자들은 최적 온라인 정책 대신 미래 전체를 아는 hindsight optimum에 대한 평균 regret을 그림에 사용했다.

| 비교 조건 | FR vs SPA 결과 | 해석 |
|---|---|---|
| r1=2, r2=1 | FR의 수익손실이 낮음 | 빈 용량 활용이 이로운 조건 |
| r1=5, r2=1 | FR의 수익손실이 높음 | 고가치 요청을 위해 용량을 남기는 단순 정책이 더 유리 |
| 일반 축퇴 사례 | 빈번한 갱신의 최악 손실 차수가 제곱근 수준에서 줄지 않을 수 있음 | 더 빠른 재계획을 보증 수단으로 볼 수 없음 |
| 비축퇴 조건 | 문헌에 O(1) 손실 보장이 존재 | 축퇴와 구별할 것 |

그림의 정확한 원시 regret 데이터 값: not found; 도표를 임의 숫자로 판독해 인용하지 않았다. 저자들이 분석한 비예견 수락·고정 소모 자원·정해진 도착률의 스케일링 전제가 필요하다. 트럭은 재사용되고 조립은 필수 부품 묶음을 소비하므로 O(sqrt(T)), O(1)을 TAKT의 틱 수에 대입하여 CU를 추정해서는 안 된다.

긍정 결과의 범위를 확인하기 위한 비교 문헌: Stefanus Jasin & Sunil Kumar (2012), A Re-Solving Heuristic with Bounded Revenue Loss for Network Revenue Management with Customer Choice, Mathematics of Operations Research 37(2), 313–345, https://doi.org/10.1287/moor.1120.0537 . Bumpensanti & Wang의 원고 §3 및 §4는 비축퇴 가정의 역할을 명시하며, 선택 시점의 재계획과 수락확률 threshold를 결합한 IRT에 대해 별도의 상수 regret 보장을 제시한다. 이것은 기존 정리를 틀렸다고 한 독립 복제 실패가 아니라 적용 조건 바깥의 반례다.

[제안] TAKT에서 고가치 조립라인에 희소 시간·부품을 비축하는 B0 규칙과, 매 의사결정 갱신 가격이 빈 용량을 상류 보충에 풀어버리는 D 팔을 동일 수요에서 비교한다. 가격이 낮은 일에 조금씩 소진된 차량시간 때문에 고비용 라인의 필수 부품 묶음을 놓치는지 계측한다. 역으로 고가치 수요가 거의 오지 않는 경우에는 비축이 과도해 가격 정책이 이길 수 있다. 둘 모두 실패 가능성을 가진다.

### 3.2 더 긴 창과 더 복잡한 예측이 이롭지 않았던 재고경로 실험

Leandro C. Coelho, Jean-François Cordeau & Gilbert Laporte (2014), Heuristics for dynamic and stochastic inventory-routing, Computers & Operations Research 52, 55–67, https://doi.org/10.1016/j.cor.2014.07.001 ; 대학 기록 https://researchportal.bath.ac.uk/en/publications/heuristics-for-dynamic-and-stochastic-inventory-routing/ . 선행 공개 작업논문: Dynamic and Stochastic Inventory-Routing, CIRRELT-2012-37, https://www.cirrelt.ca/documentstravail/cirrelt-2012-37.pdf .

[보고] 최종 논문 초록은 예측 정보를 활용할 수 있으나 계산시간이 증가하며, 더 긴 롤링 호라이즌이 해를 개선하지 못한다는 결과를 명시한다. 작업논문 §5.3.5 Table 7의 구체 수치는 다음과 같다. 기준은 OU(order-up-to) 정책, 원래 예측/ALNS 창 3기간, 변경 6기간, 표준 합성 데이터의 일부 인스턴스이다.

| 고객 수 n | 횡적 재고 이동 없음: 비용 증가율 | 횡적 이동 허용: 비용 증가율 |
|---|---:|---:|
| n<50 | +0.25% | +0.09% |
| 50<=n<=100 | +0.22% | +0.16% |
| 평균 | +0.24% | +0.12% |

작업논문은 계산시간도 대략 2배라고 설명한다. 또한 §5.3.1에서 일부 큰 사례는 proactive 정책이 reactive보다 나빴고, 비교에 사용한 경로 최적화 알고리즘 품질이 달랐음을 가능한 이유로 제시한다. 따라서 이 결과를 정보의 가치가 음수라는 일반 정리로 읽어서는 안 된다. 같은 입력에서 실제 알고리즘·예산·해 품질을 분리하지 못하면 계획창 길이 자체의 순수 효과를 식별할 수 없다.

[제안] TAKT에서 계획창 H와 가격 갱신 간격 R을 독립적으로 조절한다. 각 H에 동일 계산시간을 주는 실사용 시험과, 각 H의 최적화 허용오차를 동일하게 맞추는 모형 시험을 모두 한다. 둘의 결과가 갈리면 모형의 품질과 예산의 문제를 분리한다. 긴 창이 도움이 되는 리드타임과 시나리오를 별도로 명시한다.

수치 출처는 위 CIRRELT 작업논문 Table 7이며 최종 저널 표의 동일 수치를 확인하지 못했다. 표를 독립 실행해 복제한 결과: not found.

### 3.3 부품을 공용화하면 재고가 항상 줄어든다는 명제의 반례

Jing-Sheng Song & Yao Zhao (2009), The Value of Component Commonality in a Dynamic Inventory System with Lead Times, Manufacturing & Service Operations Management 11(3), 493–508 (online 2008), https://doi.org/10.1287/msom.1080.0235 ; 대학 기록 https://scholars.duke.edu/publication/799602 ; 2008-06-23 저자 원고 https://citeseerx.ist.psu.edu/document?doi=15dbf8d84254816d529ec103c5197c4b90692b46&repid=rep1&type=pdf .

[보고/반례] 양의 리드타임과 독립 부품 base-stock replenishment 및 배분 규칙이 있는 ATO에서, 공용화가 특정 기존 규칙 하에서 재고 이익을 항상 주지 않는다. 전용 부품 보충의 동기화가 공용 부품 사용으로 달라질 수 있다.

공개 원고 §4.3 Table 3에는 서로 다른 리드타임과 수요율을 가진 MFIFO 사례가 있다. 두 제품 각각 목표 즉시충족률 90%, 요청률 (1,2), 전용부품 리드타임 (7,2), 대체될/공용 부품 리드타임 10, 단위 재고 투자계수 (10,10,1).

| 시스템 | base-stock 설정 | 제품 1/2 충족률 | 투자 비용 [원고 계수 단위] |
|---|---|---|---:|
| NC(비공용) | (11,18), (8,28) | 90.00%,90.85% | 236 |
| C(공용) | (11,8,47) | 90.06%,94.77% | 237 |
| 공용이지만 기존 전용 수량 합 사용 | (11,8,46) | 89.99%,94.69% | 236 |

비용 236,237은 제시된 원고의 base-stock과 단위계수를 곱해 직접 계산한 값이다. 공용화 투자 절감률 (236-237)/236×100=-0.4237...%, 원고 표의 -0.42%와 일치한다. 충족률 89.99%는 목표를 근소하게 밑돌지만 정수 재고 한 단위 추가가 필요해 비용 우위가 뒤집힌다. 이 충족률은 우리 작지 납기 완료 OTIF와 다른 지표이다. 저자들도 반례의 손실 규모가 작고 드문 경우라고 설명하며 모든 공용화가 나쁘다고 주장하지 않는다.

추가 근거: Yingdong Lu, Jing-Sheng Song & Yao Zhao (2010), No-Holdback Allocation Rules for Continuous-Time Assemble-to-Order Systems, Operations Research 58(3), 691–705, https://doi.org/10.1287/opre.1090.0785 . 모든 부품을 즉시 완성품으로 연결할 수 있을 때만 공용부품을 할당하는 no-holdback(NHB) 규칙이 특정 지표와 비용·제품 구조에서 다른 규칙보다 우월함을 보인다. Jim (Junmin) Shi & Yao Zhao (2014), Component commonality under no-holdback allocation rules, Operations Research Letters 42(6–7), 409–413, https://doi.org/10.1016/j.orl.2014.06.001 . NHB 하에서도 재고와 백오더 감소가 평균비용 감소를 일반적으로 보장하지 않으며 비용 대칭 조건이 중요하다고 보고한다(출판사 초록 확인).

[제안] 공용부품을 한 조립라인이 먼저 예약해 놓고 다른 필수 부품이 늦게 들어오는 상태와, 그 공용부품을 즉시 완제품을 만들 수 있는 다른 라인에 넘기는 상태를 비교한다. 가격이 높은 공용 SKU라고 해서 무조건 그 SKU를 먼저 운송하는 것과, 즉시 완성 가능한 키트 기준 배분을 분리한다. 긴 리드타임 및 높은 정지비가 있는 라인을 무시하는 무조건 NHB도 반증 대상이다. 저자들의 90% 또는 -0.42%를 TAKT에 이식하지 않는다.

### 3.4 재고경로 LP의 하한과 실제 정수 해는 다른 품질 척도

Leandro C. Coelho & Gilbert Laporte (2014), Improved solutions for inventory-routing problems through valid inequalities and input ordering, International Journal of Production Economics 155, 391–397, https://doi.org/10.1016/j.ijpe.2013.11.019 ; 출판사 초록 및 본문 일부 https://www.sciencedirect.com/science/article/pii/S0925527313005343 .

[보고] 저자들은 용량·수요를 이용한 valid inequalities 및 입력 데이터 순서를 연구했다. 공개된 결과에서 작은 벤치마크군의 미해결 249개 중 98개 lower bound 개선, 96개 기존 최선해 개선, 11개 최적성 증명; 더 큰 군의 미해결 63개 중 32개 lower bound 개선, 20개 최선해 개선, 3개 최적성 증명을 보고했다. 입력 순서에 따라 제한된 계산시간 내 얻는 LP relaxation 기반 하한 품질에도 차이가 날 수 있음을 밝혔다. 이 숫자는 각각 별도 집계이고 상호배타적인 분류가 아니다.

같은 완전한 수학적 LP의 정확한 최적 목적값이 단순 변수 순서 변경으로 달라진다는 뜻은 아니다. 모형 표현, 분기·컷, 제한시간, 정수 대칭성 등의 영향과 dual의 비유일성을 분리해야 한다. 공개 논문에서 TAKT에 해당하는 fleet-hour dual 오차 분포는 not found.

[제안] 동등한 행/변수 순서 permutation, 중복행 제거, 단위 스케일 변경, 서로 다른 유효 부등식의 formulation을 비교한다. 정확한 최적값이 허용오차 이내인데 실제 선택 후보가 바뀌는 경우에는 값함수의 비유일 dual/수치 허용오차/타이브레이크를 조사한다. 실제 목적이 악화되는지까지 보지 않고 단순한 dual 차이만으로 버그라고 판정하지 않는다.

### 3.5 재계획 자체가 현장 변경 비용을 만든다

Joseph D. Blackburn, Dean H. Kropp & Robert A. Millen (1986), A Comparison of Strategies to Dampen Nervousness in MRP Systems, Management Science 32(4), 413–429, https://doi.org/10.1287/mnsc.32.4.413 . V. Sridharan, William L. Berry & V. Udayabhanu (1987), Freezing the Master Production Schedule Under Rolling Planning Horizons, Management Science 33(9), 1137–1149, https://doi.org/10.1287/mnsc.33.9.1137 .

[보고] 전자의 다단계 MRP 실험에서는 계획창과 lot-sizing으로 발생하는 주문 불안정에 대해 안전재고나 lot-for-lot가 비용효율적이지 않았고, 많은 조건에서 변경 비용 부과 또는 일정 동결이 상대적으로 유리했다. 수요·공급·리드타임 불확실성 자체는 그 실험의 대상이 아니었다. 후자의 연구는 일정 일부를 동결하는 비용과 안정성 간 절충을 실험하여 해당 설정에서 계획창의 최대 50%를 동결했을 때 생산·재고 비용 영향이 작았다고 보고했다. 이 값은 트럭 투어 동결 비율의 권고값이 아니다. 두 연구의 출판사 초록 근거이며 상세 실험 표 독립 재현: not found.

[제안] 변경 횟수만으로 비용을 추정하지 않는다. 기존 배차의 취소, 도크 재예약, 실제 추가 주행, 상하차 준비 변경 등 엔진에서 확인되는 사건을 기록한다. 확정 투어의 실행 불가 취소는 금지하며, 미확정 후보만 대상으로 다음과 같은 대리 목적을 시험할 수 있다.

$$
C_{plan}'=C_{plan}+\kappa\sum_{a\in A_t}|z_{a,t}-z^{old}_{a,t}|.
$$

z는 이전 계획과 현재 계획의 동일 행동 ID 선택 여부, kappa는 CU/change의 모델 계수. 변경이 실제 비용이 아니라 순수 안정화 penalty라면 평가 장부에 넣지 않는다. kappa의 자동차 인바운드 실측 범위: not found. 재계획을 적게 해도 되는 경우와 고장 등 이벤트 시 반드시 즉시 갱신할 경우를 별도 분류한다.

### 3.6 기간 집계로 잃은 정보는 더 자주 LP를 풀어도 복구되지 않는다

Alarcon Ortega, Malicki, Dörner & Minner (2024), 위 §2.5, Computers & Operations Research 163, 106503, https://doi.org/10.1016/j.cor.2023.106503 .

[보고] 일중 수요 및 고갈, 배송 시각을 명시한 모형을 기간 전체로 집계한 계획과 비교할 때 저자들은 20% 초과 비용 절감 사례를 보고했다. 소매 등의 실제 상황을 기반으로 구성한 인스턴스에 대한 결과이며 자동차 상보 BOM, 정지 비용, 30초 틱의 직접 측정은 아니다. 상세 자료·정확한 조건별 절감률 원자료: not found. 따라서 20%를 TAKT 기대 절감률로 쓰지 않는다. 이 연구의 반대 의미는 거친 시간 집계가 중요한 비용을 놓칠 수 있다는 것이다.

### 3.7 반대 증거를 무한 확대하지 않기 위한 대조 문헌

Daniel Adelman (2004), A Price-Directed Approach to Stochastic Inventory/Routing, Operations Research 52(4), 499–514, https://doi.org/10.1287/opre.1040.0114 . 특정 확률적 재고경로 모형에서 LP로 운송비를 배분하고 경로를 생성하는 price-directed 정책이 문헌 비교정책을 이긴 계산실험이 보고되어 있다. 출판사 초록 확인. 이는 가격 정책이 언제나 실패한다는 주장에 대한 반례이다. 단, 무한할인기간, 분리가능 가치함수 근사, 그 연구의 경로·수요 조건과 유한 TAKT 조립 장부는 다르다. 이 연구의 자동차 네트워크 현장 복제 및 실패율: not found.

정리하면 우호적인 결과와 부정적인 결과는 서로 모순이라기보다 가정·정책·문제 규모·정보·평가 기준이 다르다. 특히 독립 재현 실패와 저자 스스로 제시한 이론 반례, 비교 실험의 무효 결과를 구별해야 한다. 자동차 다단계 BOM+재사용 트럭+정지/작지 지각 장부를 통합한 정책의 공개 독립 복제 실패 논문: not found. 이는 성공 증거도 아니다.

## 4. (c) 수치 전이 금지표와 실패하는 영역

| 문헌 | 확인한 수치 또는 차수 | 성립 조건 | TAKT에 전이하면 안 되는 것 |
|---|---|---|---|
| Bumpensanti & Wang 2020, 공개 원고 Figure 3 | 1,000 경로, T=500~5,000, 보상비 2:1과 5:1에서 우열 역전; 일반 최악 제곱근 차수 | 한 자원, Poisson 각 rate 1, 비가역 수락, B=T | 8.6일의 CU/hour 가격이나 regret 금액 |
| Coelho et al. 2014, 2012 작업논문 Table 7 | 3→6 기간, 평균 +0.24%/+0.12% | OU, ALNS, 합성 IRP 일부; 횡적 이동 여부 | 자동차 LP 계획창을 3기간으로 고정 |
| Song & Zhao 2009, 2008 원고 Table 3 | 투자 절감 -0.42%, 충족률 89.99% 문턱 | 비동일 리드타임, MFIFO, 목표 90%, 정수 base-stock | 공용 부품의 가격은 항상 음수 또는 정확한 손실률 |
| Coelho & Laporte 2014 | 249/63 미해결 사례의 lower bound 등 개선 | 특정 IRP formulation 및 solver 실험 | 우리 LP-IP gap이나 실시간 계산시간 |
| Sridharan et al. 1987 | 해당 실험에서 계획창 최대 50% 동결의 비용 영향 작음 | MPS 일정 동결 모형 | 투어 50% 동결 정책 |
| Alarcon Ortega et al. 2024 | 일중 모형의 20% 초과 절감 사례 | 확률적 재고경로, 배송·소매수요 시간대 | 자동차 라인 정지비 절감 추정치 |

출처(각 행 순서): https://arxiv.org/pdf/1802.06192 ; https://www.cirrelt.ca/documentstravail/cirrelt-2012-37.pdf ; https://citeseerx.ist.psu.edu/document?doi=15dbf8d84254816d529ec103c5197c4b90692b46&repid=rep1&type=pdf ; https://doi.org/10.1016/j.ijpe.2013.11.019 ; https://doi.org/10.1287/mnsc.33.9.1137 ; https://doi.org/10.1016/j.cor.2023.106503 .

[미확인] BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Mikawa, Hyundai Asan, Spartanburg의 실제 운영 데이터를 사용해 공개된 CU/truck-hour, EUR/truck-hour, SKU/공장/시점별 EUR/part shadow price 분포: not found. 논문에서 공통으로 쓸 수 있는 실패 임계 적재율, fleet 크기, 도크 포화도, BOM 깊이, 계획창 길이, 확률 변동계수: not found. 서로 다른 단위의 운송요금·임금·수익·모형 손실비율은 그림자가격의 실측 범위를 대체할 수 없다.

[제안] 우리 가격 범위는 부품별/위치별/시간별/개입별로 단독 재실행하여 다음과 같이 생성한다. 가격의 중앙값 하나가 아니라 p10/p50/p90, 방향별 차이, 동일 상태에서 공동개입 차이, 영가격 비중, 불가능 개입 비중을 기록한다. 아래 실험 전에는 해당 분포가 존재한다고 주장하지 않는다.

## 5. (d) 공개 벤치마크와 재현 가능성의 경계

| 자료 및 접근 조건 | 재현할 수 있는 것 | 재현하지 못하는 것 |
|---|---|---|
| Bumpensanti & Wang 저자 원고 https://arxiv.org/abs/1802.06192 , PDF https://arxiv.org/pdf/1802.06192 ; 무료 열람, 논문/코드 재배포 허가는 별도 | 두 요청 유형 Poisson, SPA/FR 우열 역전, threshold 비교를 직접 구현 | 저자 원시 경로·난수·정확한 그림 원자료의 공개 재현 패키지: not found |
| Coelho et al. CIRRELT https://www.cirrelt.ca/documentstravail/cirrelt-2012-37.pdf ; 무료 PDF 열람, 저작권 표시 있음. 기존 보고서에서도 소개한 연구자 IRP 자료 https://www.leandro-coelho.com/instances/stochastic-and-dynamic-inventory-routing/ ; 파일 다운로드 제공, 명시적 재배포 허가 범위는 not found | 동적 IRP 및 H 변화, 서비스 수준과 수요 예측의 영향 | 자동차 BOM·도크·운전시간·작지 비용 통합; 저자 실행환경 및 정확한 재현 seed: not found |
| Song & Zhao 저자 원고 https://citeseerx.ist.psu.edu/document?doi=15dbf8d84254816d529ec103c5197c4b90692b46&repid=rep1&type=pdf ; 공개 열람, 코드 라이선스 not found | Table 3의 이산 base-stock 투자와 제품 충족률 문턱 | 다단계 트럭 재사용을 포함한 정책 재현 |
| Coelho & Laporte 벤치마크와 해 https://www.leandro-coelho.com/instances/inventory-routing/ ; 연구자 제공 다운로드, 이용·재배포 라이선스 not found | 동일 데이터에서 정수 하한/상한과 유효 부등식 비교 | 실측 공장 원자료 및 동시부품 공급 |
| PyVRP https://github.com/PyVRP/PyVRP ; MIT https://github.com/PyVRP/PyVRP/blob/main/LICENSE.md ; 공개 문서 https://pyvrp.org/stable/ | 후보 투어의 실제 정수 경로 비교, 차량·시간창·다중 depot 등 | BOM·정지 및 지각 장부; EU/US 자동 휴식 계획 등 문서상 Enterprise 기능은 공개판으로 동일하게 재현된다고 가정할 수 없음 |
| PyVRP Instances https://github.com/PyVRP/Instances ; 공개 저장소, MIT 표시(개별 원자료 권리는 별도 확인) | VRP 문제 및 best-known solution 비교 | 동적 인바운드 정책의 비용 우월성; best-known 값이 증명된 최적값이라는 보장 |
| 본 보고서 §6의 합성 예제 | 별도 비공개 데이터 없이 수학적 실패 조건 검증 | 현실적 발생 빈도, 산업별 가격 수준 |

공개 다운로드 가능함과 오픈소스 라이선스가 있음은 다르다. 벤치마크의 best-known solution(BKS)은 정수 최적성 증명을 대신하지 않는다. PyVRP는 경로 부분모형의 독립 비교 수단이지 LP dual 산출기 또는 TAKT의 완전한 대체 엔진이 아니다. PyVRP가 본 연구의 특정 부품 운송 모형을 지원하는지 실행 검증하지 않았다. 위 라이선스 및 지원범위는 각 저장소/공식 문서에서 확인했다.

## 6. (e) 반증을 목적으로 한 재현 실험

### 6.1 가장 먼저 고쳐야 할 독립 오류: 실제 지각 장부

[과제 정의에서 도출] 평가 종료 T, 작지 o의 납기 d_o, 완료 틱 c_o, 원수량 q_o, 단가 r_o [CU/(part·tick)]라 두자. 미완료의 c_o=+infinity라 하면 원래 종료 시 청구 비용은

$$
L_{\mathrm{old}}(T)=\sum_o\mathbf1\{c_o\le T\}r_oq_o(c_o-d_o)_+.
$$

모든 작지가 납기 이전에 릴리스되며 전량 완료 시 닫힌다는 조건에서 현재까지 발생한 지각비의 대안은

$$
L_{\mathrm{accrued}}(T)=\sum_o r_oq_o(\min(c_o,T)-d_o)_+.
$$

따라서 그 차이는

$$
L_{\mathrm{accrued}}-L_{\mathrm{old}}
=\sum_{o:c_o>T}r_oq_o(T-d_o)_+.
$$

릴리스 시각이 납기보다 늦을 수 있거나 부분완료 비용이 따로 있는 경우에는 원래 업무 정의에 맞게 시작점을 조정하고 q_o를 원수량으로 쓰는지 잔량으로 쓰는지 판정 계약에서 먼저 정해야 한다. 원래 비용 정의와 다른 잔량 가중식을 조용히 대체하지 않는다. 누적형은 T 이후에 발생할 모든 미래 지각까지 포함하지는 않는다.

[자체 반례] 납기 10, 종료 20, q=1, r=10. 정책 A는 틱 19에 완료하므로 원 장부 90, 정책 B는 종료까지 미완료이므로 원 장부 0. 누적 지각 A=90,B=100. 다른 비용이 같다면 순위가 역전된다. 이 결과는 과제의 비용 정의에서 유도한 것으로 외부 통계가 아니다.

[제안] 내부 LP 장부는 계획의 목적, 실제 원 장부는 호환성 비교, 누적 교정 장부는 연구 판정으로 분리한다. LP가 잘못된 원 장부를 더 정확히 최적화해도 연구 성과로 받아들이지 않는다. 계획창 말단 t+H와 실제 종료 T는 별개다. 계획창 이후의 계속 가치와 실제 종료에서 이미 발생한 미결비용을 이중 계상하지 않는다.

### 6.2 무자료 단위시험: 정확히 재현되어야 하는 반례

다음은 자체 합성 시험이다. 예제는 설명을 위해 선택한 수치이지 관측값이 아니다. 표의 실패 유형은 Ho (2000) https://doi.org/10.3233/INF-2000-11406 , Song & Zhao (2009) https://doi.org/10.1287/msom.1080.0235 , Bumpensanti & Wang (2020) https://arxiv.org/pdf/1802.06192 및 Alarcon Ortega et al. (2024) https://doi.org/10.1016/j.cor.2023.106503 의 한계에 대응한다.

| ID | 고정 상태 | 예상 실패 결과 | 통과 조건 |
|---|---|---|---|
| U1 | §2.1 A=B=1 | 단일 dual로 양 방향·양 부품 가치 동시에 예측 불가 | 방향별/공동 변화를 정확히 구분 |
| U2 | §2.2 2시간 필수 투어, B=1 | 0.5시간 추가 LP 절감 25, 이산 절감 0 | 실행 불가/정수 gap 표시 |
| U3 | §2.3 연속 vs 분절 차량시간 | 같은 2 truck-hour에서 다른 실현 가능 투어 수 | 시공간/연속시간 검사 |
| U4 | §2.4 두 공급 시나리오 | 평균 조립 1, 기대 실제 조립 0 | 공동 도착 시나리오 보존 |
| U5 | §2.5 구간 내부 늦은 입고 | 순물량 동일, 정지 틱 다름 | 실제 도착 전 소비 금지 |
| U6 | §6.1 종료 미결 | 원 장부와 교정 장부 정책 순위 역전 | 양 장부 산출 |
| U7 | 동일 LP 행 순서/단위/중복행 변경 | 목적값 동일, 가격 분배 변화 가능 | 최적값·후보 재평가 불변 또는 합리적 tie 처리 |
| U8 | 공용부품 1개, 두 라인 중 한쪽만 키트 완비 | 예약 정책이 즉시 생산을 막을 수 있음 | 즉시 조립 및 미래 고비용 라인 보호 간 절충 비교 |

단순 합성 사례의 재현 코드(Python 3, 표준 라이브러리만, 엔진 호출 없음). 아래 코드는 제시한 식을 구현한 것이다. 이 채팅에서 코드 실행을 한 것은 아니다.

~~~python
from fractions import Fraction as F

def benefit(a, b):
    return 100 * min(a, b, 10)

base = benefit(1, 1)
g_a = benefit(2, 1) - base
g_b = benefit(1, 2) - base
g_ab = benefit(2, 2) - base
assert (g_a, g_b, g_ab, g_ab-g_a-g_b) == (0, 0, 100, 100)

def lp_cost(h):
    return 100 * (1-min(F(1), h/2))
def ip_cost(h):
    return 0 if h >= 2 else 100

assert lp_cost(F(1))-lp_cost(F(3,2)) == 25
assert ip_cost(F(1))-ip_cost(F(3,2)) == 0
assert ip_cost(F(1))-ip_cost(F(2)) == 100

def max_trip(available):
    return int(any(h >= 2 for h in available))
assert max_trip([2]) == 1 and max_trip([1,1]) == 0
assert sum([2]) == sum([1,1])

scenarios = [(2,0), (0,2)]
other = [(0,0), (2,2)]
def expected_output(samples):
    return sum(min(a,b,1) for a,b in samples)/len(samples)
assert expected_output(scenarios) == 0
assert expected_output(other) == .5
assert min(sum(a for a,b in scenarios)/2,
           sum(b for a,b in scenarios)/2, 1) == 1

def idle_ticks(arrival, horizon):
    return sum(t < arrival for t in range(horizon))
assert idle_ticks(59,60) == 59
assert idle_ticks(0,60) == 0

def late(completion, due=10, end=20, rate=10):
    old = 0 if completion is None or completion > end else rate*max(0,completion-due)
    acc = rate*max(0, min(end, completion if completion is not None else end)-due)
    return old, acc
assert late(19) == (90,90)
assert late(None) == (0,100)
~~~

U7은 실제 사용 솔버에서 동일 LP를 여러 순서로 풀어야 하며 U8은 엔진의 예약·할당 이벤트 의미에 의존하므로 위 단순 코드에서 통과했다고 주장하지 않는다.

### 6.3 문헌 반례의 별도 복제 과제

[제안] Bumpensanti & Wang의 Figure 3을 원고 조건으로 먼저 독립 재현한다. 두 독립 Poisson 도착 과정, T=500,1000,...,5000, 총용량 T, seed마다 공통 외생 도착 시각 및 요청 종류. SPA는 유형1만 수락하고 FR은 각 정수 시간 시작에 잔여 용량/기간 b를 사용한다. 유형1 목표 수락률 x1=min(1,b), 유형2 x2=min(1,max(0,b-1)). 단일 자원이라 두 유형의 도착률이 1이면 DLP의 목표율이 확률 수락값이 된다. 각 요청 수락 시 잔여용량을 감소시키며 0이면 거절한다.

hindsight 수익은 경로별 타입1 총도착 n1과 타입2 총도착 n2에 대해, r1>=r2라 할 때

$$
R_{\rm HO}=r_1\min(n_1,T)+r_2\min(n_2,\max(T-n_1,0)).
$$

평균 regret은 1,000개 경로에서 mean(R_HO-R_policy). 정책의 자체 확률수락 난수와 외생 도착 난수는 별도 스트림에 둔다. 공개 원고 §3.1 및 Figure 3: https://arxiv.org/pdf/1802.06192 . 연구에서 기대하는 것은 r1=2일 때 FR의 상대 개선, r1=5일 때 FR의 상대 악화가 관찰되는 것이다. 미관측이면 도착 생성, 시간 순서, 수락 규칙, 초기 자원 및 측정 분모를 점검하고 그 결과도 공개한다. 이는 정책의 우열 역전을 재현할 뿐 우리 운송 문제와 같지 않다.

### 6.4 엔진 통합 시험: 비교 정책을 강한 기준과 약한 기준으로 분리

기존 일반 보고서의 B0/D1/D2를 그대로 채택하는 대신, 가격의 존재와 가격을 다시 푸는 빈도, 후보 재평가가 실제로 기여했는지를 분리한다.

| 팔 | 배차 정책 | 반증되는 가설 |
|---|---|---|
| B0 | 현재 켜진 투어/보충 정책, 완전히 동결 | 기존 정책이 약하다는 추측 |
| B-kit | 단순 조립 키트 완비·납기 여유·실행 가능 투어를 이용한 무가격 후보순위, 개발에서 잠금 | 가격 없이 상보성과 우선순위만 고려해도 같은 효과인지 |
| D-static | 동일 LP에서 처음/사전 고정 사건에만 가격 산출, 현재 실행성 재검사 | 계속 갱신이 필요한지 |
| D-freq | 동일 LP의 매 배차 이벤트 가격 갱신 | 빈번한 재계획이 더 좋은지 |
| D-guard | D-freq + 방향별 가격 불확실성, 공동 키트 보호, 확정 투어 동결 | 단일 가격의 실패를 제어할 수 있는지 |
| R-LP | 가격 점수 없이 가능한 후보의 forced LP do/hold 비용차를 직접 순위화 | dual이 실제로 후보 계산을 절약하는지 |
| R-DES | 같은 후보의 상태 복제 후 실제 엔진 do/hold, 동일 정보 예측과 제한시간 | 근사 점수의 장점이 있는지 |
| O-small | 축소된 상태에서 완전 탐색 또는 MILP로 정수 참조 | LP 완화 오차와 후속 heuristic 오차 구별 |

B-kit은 새로운 생산 정책이 아니라 독립적인 강한 비교 기준이다. 예를 들어 후보가 납기 이전에 만들 수 있게 하는 완비 키트 수와 현재 재고·확정 입고에 근거한 부족 해소 시간을 사전 정의한 순서로 정렬한다. 키트가 전부 마련되지 않은 경우를 완전히 버리지 않고 상류 필수 공급 및 다중 후보 묶음을 동일 후보 생성기에 포함한다. B0와 B-kit의 차이는 따로 보고한다. 모든 팔은 같은 후보 집합, 같은 예측정보, 같은 첫 행동 제약을 공유해야 한다. 기존 정책 특유의 후보 생성기를 강제로 삭제해 기준을 약화시킨 실험은 별도로 표시한다.

D-guard에서 가격이 불안정할 때는 단일 scalar로 확정하지 않는다. 동일 LP에서 admissible dual들의 점수 최소·최대 구간을 구하거나 대표 방향 유한차분으로 대체한다. 가격 범위가 겹치거나 공동부품 문턱에 걸리면 forced LP 또는 DES 평가로 보낸다. 양 극단의 정수 행동을 모두 참조할 수 없는 경우에는 현재 기준 정책으로 복귀한다.

### 6.5 사전 고정한 스트레스 축

[제안] 사용자가 공식 판정 계약의 수치·허용 계산시간을 이번 질문에서 주지 않았으므로 다음 수준은 시험 설계의 예시이다. 개발 결과로 고를 수 있는 것은 개발판 내의 세부 모형뿐이며 홀드아웃 결과를 보고 고치지 않는다.

| 축 | 대조 조건 | 실패를 관측할 수 있는 결과 |
|---|---|---|
| 부족 구조 | 단일 부족 / 동시에 2개 필수 SKU 부족 / 공용 SKU 경쟁 | 단독 가격이 유효 묶음을 누락, regret 상승 |
| 시간의 연속성 | 같은 총 차량시간에서 위치/운전 가능 연속구간 다르게 배치 | 총시간 값은 같으나 실제 출발 가능량 차이 |
| 변동성·상관 | 동일 평균/주변 분포의 독립, 양의 상관, 음의 상관 공급; 예측 오류 | 평균 LP가 조립 가능량을 과대평가 |
| 비용 비대칭 | 조립 정지비가 낮음/높음, 상류 요청의 기회비용 낮음/높음 | 가격 갱신이 고비용 라인의 미래 용량을 잠식 |
| 시계열 집계 | 정확한 30초 기준과 10/30/60틱 집계 예시 | 배송 전 조립 가능으로 잘못 평가 |
| 계획창 H | 관측 상류→조립 누적 리드타임 기준 짧음/중간/김 | 짧은 창의 말단 무시 또는 긴 창의 예측오류/계산비용 |
| 갱신 R | 매 배차, 정해진 사건, 고정 간격/정책 | 더 많은 LP 호출이 성과를 높이지 않음 |
| 도크·저장 | 여유/병목 조건, legal vehicle 상태 고정 | 증차 효과가 도크 대기·재고 혼잡으로 이동 |
| 평가 말단 | 종료 전 납기 몰림/균등 납기, 실제 종료 이후 동일 drain | 원 장부만 좋아짐 |

각 스트레스에서 바꾸려는 구조 외의 입력·정책은 고정한다. 비용비율과 변동계수의 산업 표준 최적 수준은 not found. 스트레스는 실제 공장 데이터로 주장하지 않는다. 원고의 단순 수익관리 r1/r2=2/5는 §6.3에서만 그대로 재현하고 자동차 비용 단가로 전이하지 않는다.

### 6.6 개발, 동일판 확인, 미사용 지도 홀드아웃

| 집합 | 고정 규칙 |
|---|---|
| unit | U1~U8의 합성 상태 및 §6.3 문헌 사례 |
| 개발 | Leipzig/Regensburg 모사판. 예시 seed 11041001~11041020, LP 모형, 후보 tie-break, H/R와 계산 예산 선택 |
| 동일판 확인 | Leipzig, 예시 11042001~11042030. 설정 잠금 뒤 개발시드와 분리 |
| 주 홀드아웃 | Hyundai Asan 모사판, 예시 11043001~11043030. 모델/정책/단가 매핑 규칙 잠금 |
| 스트레스 홀드아웃 | Spartanburg 또는 다른 미사용 판, 예시 11044001~11044030. 공동 부족, 상관, 도크 병목 및 비용 비대칭을 사전에 확정 |

seed 번호와 표본 수는 제안이며 실제 사용 이력은 확인하지 않았다. 기존 다른 실험에 이미 쓰인 seed이면 실행 전에 비중복 목록으로 대체·동결한다. 실제 통계적 검정력은 분산 추정 후 개발 자료에서 계산하여 사전등록한다. n=30이 충분하다고 가정하지 않는다. 주 홀드아웃 지도 자체를 기존 조사에서 이미 학습·조정에 사용했다면 미사용 구조/새 조합을 홀드아웃으로 다시 지정하되 그 변경을 평가 전에 기록한다.

각 seed의 외생 작지 및 교란 스트림은 의미가 같은 이벤트 ID로 고정한다. 정책별로 난수 호출 수가 달라질 수 있으므로 동일 초기 seed 문자열만으로 완전한 공통난수라고 주장하지 않는다. 계획창별 오라클(미래 전체를 아는 분석용)은 별도 레이블로 표시한다. 공통난수의 조건부 이점에 대한 기존 보고서의 참조 문헌: Glasserman & Yao (1992), Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 .

### 6.7 각 실패를 독립적으로 계량하기

(1) LP 내부 방향 오차. b는 원 RHS, d는 실제로 표현 가능한 개입 벡터, epsilon은 크기 조절 스칼라.

$$
E_{\mathrm{lin}}(d,\epsilon)=
[V(b+\epsilon d)-V(b)]-\epsilon y^\top d.
$$

정준형이 §2.1과 같으면 E_lin>=0(정확한 최적화 및 동일 행렬·비용 조건). 음의 값이 수치 허용오차를 넘으면 부호/스케일/모형 변경 또는 솔버 오류를 먼저 조사한다. 1틱, 한 포장, 실제 투어, 공동 부품의 d를 별도로 두고 물리적으로 불가능한 d는 NA로 표시한다. 최적 dual 구간은 최적 dual 목적값을 허용오차 내로 고정하고 각 가격 또는 점수의 최솟값과 최댓값을 다시 최적화하여 구한다. 행 중복이 있으면 개별 가격 범위가 과도하거나 비유계일 수 있으므로 실제 행동 방향의 점수 범위도 확인한다. 근거: Ho (2000) https://doi.org/10.3233/INF-2000-11406 .

(2) LP 완화 격차. 동일 목적함수와 정보, 정수 문제의 연속 완화가 진정한 포함관계일 때

$$
g=C^*_{IP}-C^*_{LP}\ge0.
$$

두 값을 정확히 풀지 못했다면 참 gap 대신 인증된 lower bound L과 실행 가능한 upper bound U, U-L [CU]를 보고한다. 이 수치를 실제 엔진의 비용 차이라고 부르지 않는다. 출처: Coelho & Laporte (2014) https://doi.org/10.1016/j.ijpe.2013.11.019 .

(3) 공동부품 누락. 고정 스냅샷 s의 동일 실행 가능 후보 집합 A(s), 기준 hold, 고정 후속 정책 P에서 실제 반사실 기대 절감 G_sim(a)를 계산한다. 아래 지표는 자체 제안이다.

$$
FN_{\mathrm{bundle}}=
\frac{\#\{a:\ a\text{는 공동 부족 해소 후보},\
G_{\rm sim}(a)>\epsilon_C,\ a\text{가 가격 필터로 탈락}\}}
{\#\{a:\ a\text{는 공동 부족 해소 후보},\ G_{\rm sim}(a)>\epsilon_C\}}.
$$

epsilon_C는 사전 정의한 CU 허용오차. 분모 0이면 NA. 재시뮬레이션은 전체 후보로 한다. 선택 후보와 실제 최선 후보만 비교하면 선택편향이 생긴다.

$$
Regret_A(s)=\max_{a\in A(s)}G_{\rm sim}(a)-G_{\rm sim}(\hat a).
$$

같은 제한 후보 집합 안의 regret일 뿐 전역 최적 정책 대비 손실은 아니다. 단독/공동 상호작용 J의 부호·규모별로 regret을 집계한다.

(4) 가격의 변화와 계획 불안정. 동일한 물리 자원·시간 라벨로 정렬하고

$$
TV_\lambda=\sum_{t=1}^K|\lambda_t-\lambda_{t-1}|,
$$

$$
Churn=\frac{\sum_t\#\{\text{변경된 미확정 행동 ID}\}}{\sum_t\#\{\text{비교 가능한 이전 계획 행동 ID}\}}.
$$

가격 변화는 CU/hour 또는 CU/part별로 별도 합산하며 서로 다른 단위를 섞지 않는다. Churn은 분모 0이면 NA, 같은 행동의 수량 변경을 별도 정의한다. 값이 크다고 비용 악화를 단정하지 않고 실제 취소·대기·차량주행과 짝 비용을 함께 본다. 근거: Blackburn et al. (1986) https://doi.org/10.1287/mnsc.32.4.413 .

(5) 계산 예산의 효과. 각 팔에 동일 CPU/시간 예산을 부여한 주 비교와 충분한 해 품질까지 푸는 보조 비교를 구별한다. LP 호출 횟수, per-decision wall time p50/p95, timeouts, fallback 비율, 실제 실행 불가능 후보 비율을 기록한다. 각 비율의 분모는 해당 결정을 내린 전체 이벤트 또는 평가 후보 수로 명시한다. 계산시간이 다른 알고리즘에서 계획창 길이와 알고리즘 해 품질을 혼동한 위험의 근거: Coelho et al. (2014) https://doi.org/10.1016/j.cor.2014.07.001 .

### 6.8 전체 판에서 판정할 최종 결과

[과제 정의/제안] 동일 외생 수요 cohort O_T={o:0<=d_o<=T}, 미완료 c_o=infinity. 주문이 전량 닫힌 것을 완료로 간주한다. 정시율 OTIF=sum 1{c_o<=d_o}/|O_T|. cohort가 비면 NA. 정책 때문에 작지가 생성되지 않은 경우도 공통 외생 수요 cohort에서 누락하지 않는다.

짝 s의 수정 총비용을 C^D_s,C^B_s라 하고, baseline이 양수일 때 상대비용차를

$$
d_s=100(C^D_s-C^B_s)/C^B_s
$$

로 계산한다. 평균 d_s와 절대 CU 차이, OTIF pp 차이, 미결 및 지각 미결 작지의 건/수량, 누적 정지틱, 직접비 및 보유비, 법규 위반, 도크 대기 및 계산 예산을 함께 보고한다. 각 seed pair를 독립 반복 단위로 삼으며 틱이나 여러 작지를 독립 표본으로 쪼개 유의성을 부풀리지 않는다. 독립 짝 및 근사 정규 조건에서 평균차 신뢰구간은

$$
\bar d\ \pm\ t_{n-1,0.975}\frac{s_d}{\sqrt n}.
$$

그 조건이 타당하지 않으면 사전 지정한 seed-pair bootstrap 등으로 분석하고, 탐색적 병목별 결과는 주 검정과 구분한다. 귀무/불확실성의 해석은 0을 포함하면 우월성 미입증, 유해함의 적극적 증거는 별도라는 것이다. 동등성을 주장하려면 경제적 허용폭 안에 충분히 좁은 구간이 들어와야 한다. 공식 판정 계약의 비용·OTIF 허용폭: not found.

**핵심 반증 조건(사전등록 예시)**

| 주장 | 반증 또는 채택 기각 조건 | 결정 |
|---|---|---|
| dual은 실제 자원의 가치다 | U1~U3에서 물리적 perturbation을 구분하지 못함; held-out 실제 효과의 순위/방향 오류가 무가격 기준보다 큼 | CU/hour 절대값을 사용하지 않고 진단 전용 또는 제거 |
| LP 강제 후보 재평가는 충분하다 | R-LP에서 정수 실행성 검사를 통과한 후보도 R-DES 기준 regret가 B-kit보다 크거나 공동 부족 상태에서 반복적으로 악화 | 더 강한 완화/정수 모델 또는 DES 우선 |
| 자주 푸는 것이 좋다 | 동일 예산·예측정보의 주 비교에서 D-freq가 D-static보다 교정비용과 서비스에서 명확히 악화 | 이벤트별 가격 갱신 제거/완화 |
| 가격이 필수다 | D-guard가 B-kit 또는 R-LP보다 경제적 우위를 입증 못함 | 가격 제어 도입 보류. 동등성·계산 절감 효과가 있으면 별도 평가 |
| 보편적으로 전이한다 | 개발판에서 우위, 잠금된 Asan/스트레스 홀드아웃에서 비용 악화 또는 OTIF/차단 조건 위반 | 보편 정책 주장 기각, 범위 제한 |
| 총비용 절감 | 원 장부만 감소하고 누적 장부/미결 상태에서 악화 | 장부 착시로 판정, 성과 무효 |
| 운영 가능하다 | 새 법규 위반, 중복재고, 실행 불가능한 투어 강제, 허용 계산시간 위반 | 채택 기각 |

잠정적인 비용 우월성 검정 예시: 주 홀드아웃에서 D-guard 대 사전 지정 B0의 교정 상대비용 평균 95% CI 상한 <0, 정시율 차이의 95% CI 하한 >= 사전등록 비열등성 하한, 신규 법규 위반 없음, 차단 작지 계약 위반 없음. 이어 B-kit 및 D-static 비교는 미리 주/보조 여부 및 다중 비교 처리 방식을 정한다. 실제 실행 결과를 보고 허용폭을 바꾸지 않는다. 위 문턱은 제안이지 확정된 TAKT 계약이 아니다. 우위 미입증은 개선 효과가 없다는 증명과 다르다. 명백한 안전/실행성 위반은 통계적 유의성 없이도 정책 실패로 기록한다.

## 7. 최종 판정과 적용 순서

[제안] 가격의 효용을 입증할 책임은 새 정책 쪽에 둔다. 완화 내부 최적성과 실제 운영 가치를 분리한 실험이 없으면 LP 가격은 병목 진단 참고값으로만 표시한다. 가장 먼저 U1~U8 및 말단 지각 오류를 검사하고, 그 다음 현행 정책과 무가격 키트 기준을 봉인한다. 그 이후 축퇴·가격 부호·정수성과 갱신 빈도의 계측을 거쳐 동일 판 및 미사용 지도에서 실제 비용/OTIF를 비교한다. 비열등성이나 계산 절감만 있으면 그 한정된 용도를 따로 평가한다. D-guard까지 실패하면 복잡한 가격 정책을 계속 확장하는 대신 무가격 기준 혹은 제한된 엔진 what-if를 유지하는 것도 정당한 결론이다.

문헌의 숫자는 원 연구 설정에만 귀속된다. 원문 접근이 제한된 자료는 초록 수준으로 사용했으며, 공개 작업논문 표의 시각 대조 실패를 앞서 명시했다. 자료·코드·원시 난수·현장 통합 독립 복제·실제 가격 범위가 없는 곳은 not found로 남겼다. 기존 보고서는 읽었지만 엔진 소스 및 실험 이력을 감사하거나 실제 실행을 수행한 것은 아니다. 합성 반례와 설계한 임계 수준은 독자적으로 선택한 제안이다.

## 8. 이 관점이 우리 사례의 결정을 바꾸는 점 → 근거

| 무엇을 바꿀 것인가 | 근거 원문 URL |
|---|---|
| raw dual을 확정 가격으로 쓰지 않고 방향별 민감도·최적 dual 범위·공동 개입을 기록 | https://doi.org/10.1057/jors.1982.118 ; https://doi.org/10.3233/INF-2000-11406 |
| 빈번한 재계획에 기본 우위를 주지 말고 고정 가격·비축·무가격 기준을 비교 | https://doi.org/10.1287/opre.50.4.720.2855 ; https://doi.org/10.1287/mnsc.2019.3365 |
| 계획창 H와 갱신 R을 독립적으로 실험, 계산시간 동일 비교와 해 품질 비교 분리 | https://doi.org/10.1016/j.cor.2014.07.001 ; https://www.cirrelt.ca/documentstravail/cirrelt-2012-37.pdf |
| 공용부품과 상보부품 배분을 키트·납기·리드타임 기준으로 시험 | https://doi.org/10.1287/msom.1080.0235 ; https://doi.org/10.1287/opre.1090.0785 ; https://doi.org/10.1016/j.orl.2014.06.001 |
| 정수 투어·배치·합법 가용시간 및 LP-IP 차이를 독립적으로 검사 | https://doi.org/10.1016/j.ijpe.2013.11.019 ; https://github.com/PyVRP/PyVRP |
| 구간 평균이 실제 부족틱을 지우지 않도록 이벤트 순서와 공동 공급 불확실성을 보존 | https://doi.org/10.1016/j.cor.2023.106503 ; https://doi.org/10.1287/mnsc.2019.3365 |
| 확정 행동과 변경 비용을 관리하고 가격 출렁임의 실제 비용을 평가 | https://doi.org/10.1287/mnsc.32.4.413 ; https://doi.org/10.1287/mnsc.33.9.1137 |
| 원 장부와 누적 교정 장부를 함께 평가하고 미결 작지를 은닉한 절감은 기각 | 과제의 비용식에서 유도(외부 실측 not found); 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q110/webgpt.md |
| 가격 접근 자체를 선험적으로 부정하지 않고 동일 정보·짝·홀드아웃으로 판정 | https://doi.org/10.1287/opre.1040.0114 ; https://doi.org/10.1287/mnsc.38.6.884 |
