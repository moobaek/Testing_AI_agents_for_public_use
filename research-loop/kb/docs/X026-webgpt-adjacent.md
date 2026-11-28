---
id: X026-webgpt-adjacent
question_id: X026
domain: logistics
source: webgpt-adjacent
title: 도로 폐쇄와 복구의 정보 지연
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #2 — 도로가 실제로 막힌 시각과 배차자가 그 사실을 아는 시각을 구분해야 복구 전략을 공정하게 비교할 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X026 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X026 이웃 분야 · 최근 동향 연구 보고서 — 늦게 관측되는 도로 폐쇄와 재개방에서의 배차 의사결정

- 조사 기준일: 2026-11-28.
- 범위: 2021–2026년의 온라인 최적화·제어·생존 통계·기계학습·철도·항공·전력 복구·역학 감시 분야의 전이 가능한 성과. 관련 최근 교통 연구와 데이터 표준은 분야 간 연결고리로 다룬다.
- 선행 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X026/webgpt.md (master에서 읽은 blob SHA 2eeadaa17892dfb520660a4dcda62f9228e9dbc5, 660줄). 기본적인 FHWA 사고 처리 시계, 시간의존 최단경로, 생존함수, 단일 병목 기대 후회, WZDx/NOAA 스키마, 시드 짝 비교는 이미 상세히 설명되어 있으므로 본 문서는 이를 재수록하지 않는다.
- 방법: GitHub 원문 확인 후 일반 웹 검색 및 공개 원문·공식 기관 문서·출판사 초록/본문 발췌 대조. Deep Research 미사용.
- 근거 표기: **정리** = 명시한 조건 아래 수학적 결과; **관측/연구 결과** = 해당 표본 또는 연구의 결과; **기관 실무** = 공공기관 또는 공급자의 절차·명세; **전이 제안** = 프로젝트에 맞춰 이 보고서가 도출한 모형/실험, 성능 미검증; **not found** = 이번 조사에서 요구되는 자료·검증값을 찾지 못함. 원문 접근 제한은 마지막에 공개한다.

## 0. 결론 — 새로운 관점에서 바뀌는 것

일반 조사의 결론(실제 물리 상태와 보고 상태를 분리하고, 안전한 분기점에서 예상 장부를 비교한다)을 지지한다. 이웃 분야를 보면 여기에 네 가지가 추가된다.

1. **우회 여부뿐 아니라 언제 정보를 다시 확인하고 언제 행동을 확정할지를 함께 최적화한다.** 병원에서 다음 관측 시점을 선택하는 문제를 일반화한 timing-as-an-action 연구가 있다. 분기점 도달까지 기다릴 여유가 있을 때 확인은 가치가 있지만, 분기점을 놓친 후에는 뒤늦게 얻은 정보가 무용할 수 있다. Helen Zhou, Audrey Huang, Kamyar Azizzadenesheli, David Childers, Zachary Lipton (2024), AISTATS, PMLR 238:3979–3987, https://proceedings.mlr.press/v238/zhou24c.html .
2. **예지 오라클 하나와 비교하는 것을 넘어, 정보의 품질에 따라 성능이 어떻게 무너지는지를 검증한다.** 온라인 경로 문제의 learning-augmented 관점은 예측이 맞을 때의 효율성과 틀릴 때의 강건성을 구별한다. Bampis, Escoffier, Xefteris (2022), arXiv:2209.11100, https://arxiv.org/abs/2209.11100 .
3. **예측 정확도와 실제 의사결정 손실을 따로 검증한다.** 운송시간 RMSE가 작더라도 조립 결품의 중요한 임계점을 넘기는 오류는 값비싸다. Smart Predict, then Optimize의 결정 손실 개념을 프로젝트 장부에 맞춰 사용하되, 선형 목적함수용 학습 손실을 비선형 공장 시뮬레이터에 그대로 적용하지 않는다. Elmachtoub & Grigas (2022, 온라인 2021), Management Science 68(1):9–26, https://doi.org/10.1287/mnsc.2020.3922 .
4. **최종 정리된 사건 DB는 실제 과거의 정보가 아니다.** 역학의 nowcasting은 발생일과 보고일의 이차원 표를 보존하고 아직 보고되지 않은 부분의 불확실성을 추정한다. TAKT도 원천 버전의 실제 수신 기록을 남겨야 한다. CDC (2026-01-30), https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html ; Johnson 외 (2025, v2 2026), Wellcome Open Research 10:614, https://doi.org/10.12688/wellcomeopenres.25027.2 .

**배차 결론(전이 제안):** 현재 정보로 실행 가능한 우회·유지·안전 대기·재확인·적법한 재배차 후보를 만들고, 다음 비가역 결정 시각까지의 정보 가치와 전체 생산·운송비용의 조건부 분포를 비교한다. 실제 폐쇄가 끝났다는 추정만으로 진입 허가하지 않는다. 데이터가 적으면 먼저 경험적·저차원 모형과 지연 민감도 실험을 사용하고, 별도 평가에서 우수성을 보인 경우에만 복잡한 생존 ML이나 강화학습으로 교체한다.

**확인하지 못한 핵심:** 자동차 인바운드 전용 다국가 실측 경보 지연 분포, 폐쇄/재개방 각각의 현장 진실–배차 수신 쌍, 차종별 우회 가능 확률, 최적 우회 분/틱 임계값, 실제 TAKT 비용 개선량: **not found**. 이 문서는 모델 구조와 검증 방법을 제안하며 현지 보정 또는 실제 엔진 실행을 수행하지 않았다.

## 1. 공통 문제 구조 — 지연 관측을 가진 순차 결정

프로젝트 조건은 사용자 입력 및 내부 00-PROJECT-BRIEF.md에 따른다. Leipzig 판은 24,780틱, 틱당 30초, 약 8.6일이며 비용은 정지·지각·운행·재고 등으로 구성된다. 공개 문헌에서 이 내부 수치들을 검증한 것은 아니다. 시간 단위는 아래 식에서 틱 또는 분을 명시한다. CU는 프로젝트 비용 단위다.

| 인접 분야 | 숨은 상태 | 늦게 도착하는 정보 | 되돌리기 어려운 행동 | TAKT 전이 |
|---|---|---|---|---|
| 네트워크 제어/로봇 | 환경의 현재 상태 | 센서 관측·명령 적용 | 이미 발행되어 실행 중인 명령 | 오래된 메시지를 현재 상태로 직접 대입하지 않고 상태 추정 |
| 온라인 그래프 경로 | 통과 가능한 간선 | 정점 도달 시 발견, 오류 있는 예측 | 분기 지나침·불필요 이동 | 예측의 정확성/강건성 비교, 비가역 시각 기록 |
| 철도 | 서행·구간 통제와 종료 시점 | 새 통제 범위·속도 제한 | 이미 진입한 블록, 배차 확정 | 동결된 실행 접두부와 재최적화 구간 분리 |
| 항공 지상조업 | 항공기 실제 도착과 자원 점유 | ETA 변경 | 게이트·인력 확정 | 차량 도착 이후의 도크·생산 작업 연결 |
| 전력 | 정전 규모와 복구 상태 | 정전/복구 집계 | 복구 자원 배치 | 동일 폭풍의 복합 링크 위험, 사건 단위 검증 |
| 역학 | 실제 사건 발생·해결 | 보고·정정·누락 | 늦은 대응 | 발생×수신 reporting triangle, as-of 재생 |
| 의사결정 중심 ML | 비용을 결정하는 불확실 상태 | 예측 분포 | 잘못된 경로 채택 | 시간 오차 외 장부 후회 측정 |

이 표는 서로 다른 분야의 논문을 동일 구조로 대응시킨 본 연구의 분석이다. 행별 원문: https://arxiv.org/abs/2403.12309 ; https://arxiv.org/abs/2209.11100 ; https://doi.org/10.1016/j.ins.2023.03.003 ; https://doi.org/10.1016/j.jairtraman.2021.102021 ; https://doi.org/10.1109/ACCESS.2024.3509263 ; https://doi.org/10.12688/wellcomeopenres.25027.2 ; https://doi.org/10.1287/mnsc.2020.3922 .

## 2. 제어·로봇·강화학습: 관측 지연과 실행 지연의 분리

### 2.1 2021–2024년의 연구 결과

- Yann Bouteiller, Simon Ramstedt, Giovanni Beltrame, Christopher Pal, Jonathan Binas (2021), Reinforcement Learning with Random Delays, ICLR 2021, https://openreview.net/pdf/744fcf663d9a7335f90ed1ec81d97b3661166e56.pdf . 관측 및 행동 지연이 있는 환경에서 경험 궤적을 부분 재표본화하여 off-policy 다단계 가치추정을 하는 DCAC를 제안하고 지연이 추가된 MuJoCo 연속 제어에서 시험했다. 본 조사에서는 공개 초록 수준의 기여를 확인했다. 자동차 물류의 성능 수치는 not found.
- Armin Karamzade, Kyungmin Kim, Montek Kalsi, Roy Fox (2024), Reinforcement Learning from Delayed Observations via World Models, Reinforcement Learning Journal 5:2123–2139, RLC 2024, https://rlj.org/papers/karamzade2024reinforcement ; 공개 원문 https://arxiv.org/abs/2403.12309 . 관측 지연을 포함한 POMDP에서 잠재 상태와 행동 이력으로 현재 상태의 정보를 복원·예측하는 세 가지 접근을 연구했다. 연속 제어·시각 관측 실험의 일부에서 단순 world-model 기준선 대비 최대 약 250%의 정책 가치 개선을 저자가 보고했다. 이는 해당 벤치마크의 상대적 결과로 우리 판의 비용 절감률과 무관하다.

두 논문의 전이점은 RL 자체보다 **상태를 생성할 때 과거 관측 이후 실행한 행동을 빠뜨리지 않는 것**이다. 사고 알림의 지연과 배차 명령이 차량에 전달되고 다음 합법 분기점에서 실행되기까지의 지연은 별개다. 다음처럼 구분한다(설계 제안, 근거 위 두 논문).

| 시각 | 의미 | 계측 |
|---|---|---|
| b, r | 실제 폐쇄·차종별 재개방 | 진실 로그 전용 |
| t_obs | 센서 관측 또는 발신자가 주장하는 상태의 기준 시각 | 예정/확정/추정의 구별 |
| t_recv | 배차 정보가 사용 가능해진 시각 | 정보 나이, 수신 순서 |
| t_dec | 후보 선택 시각 | 현재 위치, 정보 해시 |
| t_cmd | 운전자/차량 시스템에 명령 도착 | 명령 지연 |
| t_exec | 실제 우회 분기 진입 또는 안전 대기 시작 | 실행 성공·불가 사유 |

비예고 사건에서 관측 나이는 $\ell=t_{dec}-t_{obs}$, 실행 지연은 $d_a=t_{exec}-t_{dec}$ [틱 또는 분]이다. 둘을 하나의 지연 상수로 합치면 알림을 제때 받았어도 분기를 지나친 경우를 식별할 수 없다. t_obs가 미래의 예정 시각인 경우는 관측 생성 시각과 예정 시각을 분리하고 음의 관측 나이로 해석하지 않는다.

### 2.2 POMDP에서 사용할 작은 belief state

(전이 제안 및 조건부 수학식.) $X_t$는 링크별 open/partial/closed, 용량, 대기열, 실제 사건 나이와 공통 재난 상태. $Z_t$는 배차자가 수신한 보고·센서·차량 관측 및 결측 정보. $u_t$는 실행된 행동이다. $I_t$는 그 시점의 정보집합, $\beta_t(x)=P(X_t=x\mid I_t)$는 확률질량 또는 밀도. 현재 시점의 예측을 다음과 같이 전이한다.

$$
\beta_{t+1}^{-}(x')=\sum_x P(x'\mid x,u_t)\beta_t(x).
$$

현재 상태에 대한 관측 $z_{t+1}$이 새로 도착한 단순한 경우:

$$
\beta_{t+1}(x')=
\frac{P(z_{t+1}\mid x')\beta_{t+1}^{-}(x')}
{\sum_y P(z_{t+1}\mid y)\beta_{t+1}^{-}(y)}.
$$

연속 상태면 합 대신 적분이다. 늦게 받은 $Z_s$ ($s<t$)에는 위 두 번째 식을 현재 $X_t$에 곧바로 적용하지 않는다. 시각 $s$의 상태 가설 또는 상태 궤적을 재가중하고, 이후 실제 실행 행동과 이미 수신된 관측을 포함하여 $t$까지 다시 전파한다. 입자 방식이라면 $X_{0:t}^{(m)}$의 기존 가중치에 해당 지연 관측의 조건부 likelihood를 곱하고 정규화할 수 있다. 도착/미도착 자체가 정보인 경우 보고 도착과 누락의 확률까지 joint likelihood에 넣고 같은 메시지를 두 번 사용하지 않는다. 논문은 세계 모형과 지연 POMDP를 연구했으며 위 식 및 도로별 구현은 본 연구의 유도다. https://arxiv.org/abs/2403.12309 .

상태 이력 전체를 모든 트럭에 복제하는 대신 사건별 가설(시작·현 상태·예상 복구·보고 지연·우회 위험)을 공용으로 보존하고, 차량 위치·도크·재고는 별도 현재 상태에서 읽는 것이 최초 구현 후보이다. 단, 사건이 상호 독립이라는 가정은 하지 않는다. 지연 메시지 재처리로 과거에 이미 실행된 배차까지 바꾸어서는 안 된다. 수정되는 것은 현재 믿음이며 과거 행동은 immutable이다.

### 2.3 관측 시점 자체를 행동으로 — 선택권 가치

Zhou 외(2024), Timing as an Action: Learning When to Observe and Act, AISTATS, https://proceedings.mlr.press/v238/zhou24c.html . 관측이 비용을 갖고 그때까지 행동을 유지해야 하는 문제를 모형화했다. 의료의 다음 방문 시점을 예로 사용한다. 탭уляр 이론과 모형 기반 구조를 다룬 연구이지 도로 분기점의 최적 경보 확인 간격을 측정한 연구는 아니다.

TAKT에 맞춰 $b_j$를 트럭 $j$의 다음 비가역적 선택 시각(마지막 합법 우회 분기점 예상 도달 시각), $d$를 확인·통신·계산·실행에 필요한 시간, $q$를 확인 행동이라고 둔다. 재확인이 해당 분기에서 효과를 가질 필요조건은

$$
t+d\le b_j
$$

이다. $b_j$와 $d$가 확률변수라면 $P(t+d\le b_j\mid I_t)$를 평가하고 실제 통행·통제 상태는 별도 안전 게이트에서 확인한다. 확인에 성공하더라도 제때 적용 가능하지 않을 수 있다.

고정된 행동 가능 집합 $A$, 손실 $J(a,X)$ [CU], 지금 얻는 추가 신호 $Y$의 무료 완전한 즉시 접근을 가정할 때 표본 정보의 기대가치(EVSI)를 다음처럼 정의한다(경제학의 선택권 구조를 이용한 본 연구 유도).

$$
EVSI= \min_{a\in A} E[J(a,X)\mid I_t]
-E_{Y\mid I_t}\left[\min_{a\in A}E[J(a,X)\mid I_t,Y]\right]\ge0.
$$

신호가 추가되어도 무시할 수 있는 동일 행동 집합이 유지되므로 부등식이 성립한다. 지연·통신비·대기·분기 상실이 있는 실제 확인에는 그대로 성립하지 않는다. 확인 행동을 $a=q$로 하여

$$
Q_q=E[c_q+g_{t:t+d}+\min_{a\in A_{t+d}} E[J_{t+d}(a,X)\mid I_{t+d}]\mid I_t]
$$

를 지금 유지/우회의 총비용과 비교한다. $c_q$는 확인 자체의 비용, $g$는 그동안의 운행·정지·연체 등 증가량, $J_{t+d}$는 이후 비용이다. 이미 선택권이 사라지는 경우 $A_{t+d}$에서 제거한다. 동일 비용을 이중 계산하지 않는다. 신호 없이도 상태 변화나 자연스러운 새 경보가 도착할 수 있으므로 실제 확인의 효과를 계산할 때에는 같은 미래 자연 경보를 허용한 무확인 기준선을 사용한다.

**합성 수치 예(실측 아님):** 현시점 두 상태의 확률이 각각 0.5, 유지 비용 0/30 CU, 우회 비용 두 상태 모두 10 CU라면 지금 최선은 우회(10 CU). 완벽한 무료 즉시 확인의 기대비용은 5 CU이므로 EVSI=5 CU. 확인 비용과 추가 대기비 합계가 3 CU이고 두 행동이 남아 있으면 기대비용 8 CU, 확인이 유리하다. 반대로 확인 후 우회 선택권이 사라져 유지밖에 못 하면 15+3=18 CU이므로 지금 우회가 낫다. 이 예는 확인 비용보다 **선택권 상실**이 중요할 수 있음을 보이는 단위시험이다.

최초 구현에서는 값비싼 외부 센서 호출을 실제로 사용하지 않아도 된다. 합성 신호 도착, 다음 분기 도달, 명령 전달 시각의 조합으로 반례를 검증한다. 확인 비용·신호 정확도·통신 시간의 현지 실측: not found.

## 3. 온라인 경로와 예측의 강건성 — 맞을 때 좋고 틀릴 때도 버티는 정책

### 3.1 Canadian Traveller Problem과 시간 그래프

Evripidis Bampis, Bruno Escoffier, Michalis Xefteris (2022), Canadian Traveller Problem with Predictions, arXiv:2209.11100, https://arxiv.org/abs/2209.11100 . 정적 가중 그래프에서 최대 k개의 간선이 통과 불가하고 여행자는 해당 간선에 도달해서야 이를 알게 된다. 사전 예측은 오류가 있을 수 있다. 연구는 예측이 맞을 때의 consistency와 틀릴 때의 robustness 사이의 경쟁비 trade-off를 분석한다. 이번 조사에서 정식 출판 venue를 확정하지 못해 공개 preprint로 표시한다.

Thomas Bellitto, Johanne Cohen, Bruno Escoffier, Minh-Hang Nguyen, Mikael Rabie (2024), Canadian Traveller Problems in Temporal Graphs, arXiv:2407.16491, https://arxiv.org/abs/2407.16491 . 시간 그래프에서 간선 끝점에 도달하면 차단을 알 수 있는 경우와 간선이 등장할 시점에만 알 수 있는 경우를 구분하며, 문제 변형에 따른 계산 복잡도의 차이를 보인다. 이 또한 공개 preprint로 확인했으며 정식 게재 venue는 not found. 논문의 게임/시간 간선 정의는 프로젝트의 확률적 재개방·배차 경보와 동일하지 않다.

전이 제안: 시간 확장 그래프의 정점은 $(v,k,\rho)$, 여기서 $v$는 위치, $k$는 30초 틱, $\rho$는 운전시간·휴식·적재 등 실행 상태다. 실제 여행 간선은 $(v,k,\rho)\rightarrow(w,k+\tau_e(k,\omega),\rho')$, 안전한 장소의 대기 간선은 $(v,k,\rho)\rightarrow(v,k+1,\rho')$이다. $\tau_e$는 틱으로 환산한 통과 시간, $\omega$는 숨은 실제 사건 시나리오이다. 정책은 $\omega$의 미래 간선을 보지 않고 $I_k$에 조건부인 가능한 시나리오를 사용한다. 그래프의 시간확장을 전체 판·전 차량에 적용하기보다 해당 트럭의 분기 주변과 짧은 탐색 구간에 국한할 수 있다. 이것은 구현 선택이며 최적성·속도 보장은 not found.

### 3.2 예측 오류에 대한 정책 성능 곡선

문헌의 경쟁비 개념에서 착안한다. 양의 순수 경로 비용 $C$가 있고 동일 물리·시작 조건의 완전 정보 최적값 $C^*(\omega)>0$이면

$$
CR(\pi,\omega)=C(\pi,\omega)/C^*(\omega).
$$

이 비율의 최악값을 보는 online competitive analysis는 유용한 이론적 관점이다. 다만 TAKT는 결품·작지·다차량이 결합하고, 실제 오라클을 최적으로 풀었다는 보장이 없으며, 장부 차이가 0 또는 음수가 될 수 있다. 따라서 비율을 프로젝트 전체 비용 차이의 보편 보증으로 주장하지 않는다. 근거: https://arxiv.org/abs/2209.11100 .

대신 동일 외생 시나리오에서 실행 가능한 후보군에 대한 regret를 다음처럼 쓴다.

$$
R(a,\omega)=J(a,\omega)-\min_{v\in A_t}J(v,\omega), \quad
E[R\mid I_t]=E[J(a,\omega)\mid I_t]-E[\min_v J(v,\omega)\mid I_t].
$$

각 $v$ 이후의 후속 정책은 사전 고정한다. 이때 우변 둘째 항은 사후의 후보 중 최선이지 글로벌 최적 배차가 아니다. 최적하지 않은 휴리스틱 오라클을 사용한 전체 정책 비교는 음의 차이도 가능하며, 이를 무조건 0으로 자르면 평가를 왜곡한다. 비가역 분기 전에 사용 가능했던 후보군을 보존해야 나중에 실행 불가능한 우회를 사후 최선으로 간주하지 않는다.

| 예측 품질 조작 | 실험의 질문 | 기록 |
|---|---|---|
| 실제와 잘 맞는 확률 예측 | 정상 조건에서의 efficiency/consistency | 현재 배차 대비 장부·OTIF |
| 개방 시각을 낙관/비관 방향으로 왜곡 | 편향에 얼마나 강한가 | regret, 분기 상실, 불필요 우회 |
| 무작위로 경보 제거 | 정보가 없는 상태의 행동 | unknown 비율·fallback 비용 |
| 같은 사건의 여러 출처를 동시에 늦춤 | 공통 장애에 강한가 | 동일 폭풍/관제 장애별 손실 |
| 일부 우회가 실제로 통과 불가 | 잘못된 지도/상태 예측의 효과 | 실제 안전 게이트 차단, 적법한 대기 |
| 과도하게 정확한 미래 개방 예측 | 오라클과 현실 정책의 간격 | 사후 비교용 정보가치, 누수 점검 |

정책을 판단할 때 일률적인 최악 상황만 가정하면 지나치게 긴 우회가 나올 수 있다. 반대로 예측 정확성이 높은 사건만 모으면 과도하게 낙관적이다. 예측 오류 크기별 결과를 제시하고 실측 자료로 각 오류의 확률을 알 수 없으면 전체 기대 효과를 단정하지 않는다. Bampis 외의 trade-off를 확률적 공장 문제에 적용한 실험 제안이다.

## 4. 철도·항공·경제학: 결정을 동결하고 재계획하는 시점 및 비용

### 4.1 철도의 rolling horizon

Sairong Peng, Xin Yang, Shuxin Ding, Jianjun Wu, Huijun Sun (2023), A dynamic rescheduling and speed management approach for high-speed trains with uncertain time-delay, Information Sciences 632:201–220, https://doi.org/10.1016/j.ins.2023.03.003 . 일시적인 속도 제한(TSR)의 구간·속도·시작/종료가 변하는 상황에서 MILP와 rolling-horizon 방법을 사용해 새로 발견한 장애 정보를 반영하며 운행 시각과 속도 제어를 재계획한다. 베이징–톈진 도시간 고속철도 자료 기반 수치 실험을 보고했다. 공개 본문 발췌에 근거하며 상세 계산시간·정량 개선의 독립 재현은 not found.

TAKT 전이 제안: 이미 실행된 경로/현재 진행 간선을 잠그고 다음 합법적인 분기 이후만 다시 계산한다. 배차계획의 동결구간 $F_t$와 계획구간 $L_t$를 구별하고, 실제 다음 선택에 필요한 시간 안에만 재계획한다. 후보 $\pi$의 미래 행동을 $u_{t:t+L_t}$로 두고 다음과 같은 축약 모델을 사용할 수 있다.

$$
\min_{u_{t:t+L_t}} E\left[\sum_{k=t}^{t+L_t-1}g_k+\widehat V(S_{t+L_t})\mid I_t\right],
\quad u_k=u_k^{locked}\ (k\in F_t).
$$

$g_k$는 CU/틱의 비용 증가량, $\widehat V$는 탐색 종료 이후 비용 근사 [CU], $S$는 상태. 고정된 시간길이만큼 전부 실행하지 않고 다음 결정에 해당하는 접두부를 실행한 뒤 정보가 갱신되면 다시 계산한다. 실제 사건 종료가 아닌 실제 수신 정보·현장 확인으로만 관제상의 종료를 판단한다. 법적 제약, 통과 가능성, 운전시간·도크·기존 화물 약속은 hard constraint로 둔다. 철도 블록 점유나 승객 쾌적성 목적함수를 트럭 비용계수로 변환하는 것은 불가하다.

### 4.2 항공 지상조업: 도착은 최종 서비스가 아니다

Jan Evler, Ehsan Asadi, Henning Preis, Hartmut Fricke (2021), Airline ground operations: Optimal schedule recovery with uncertain arrival times, Journal of Air Transport Management 92:102021, https://doi.org/10.1016/j.jairtraman.2021.102021 ; TRB 서지 https://trid.trb.org/View/1770119 . Frankfurt Airport 아침 혼잡시간의 20개 항공기 turnaround 사례에서 불확실한 도착 시각을 고려하고, 주기적으로 게이트 배정·우선순위·후속 작업·연결 유지 여부를 최적화하는 연구다. 저자들은 해당 사례의 복구 옵션 선택이 높은 불확실성에도 비교적 안정적이었다고 보고했다. 공장 도크의 보편적인 안정성 증거는 아니다.

우리 문제에서는 ETA 하나만 빠르게 하는 대신 공급사 상차, 공장 도크, 하역, 필수 자재 동시 보유, 생산 작업을 연결한 소규모 제약 스케줄러가 필요할 수 있다. 작업 $i$의 최조 배치 가능 시각의 단순 하한은

$$
B_i(a)\ge \max\{r_i,\ f_{line,i},\ \max_{m\in M_i}t_{available,m}(a)\}.
$$

$r_i$는 작업 release 틱, $f_{line,i}$는 생산라인의 가용 틱, $M_i$는 필요 품목 집합, $t_{available,m}$은 하역 완료 및 선행 소비까지 고려한 해당 수량의 가용 틱이다. 이 식은 프로젝트의 배치 전제에서 도출한 하한이며 미래 다른 작업의 우선순위·재고경쟁·대체 배차를 생략하면 실제 시작은 더 늦을 수 있다.

따라서 빨리 도착하는 트럭의 운송시간 개선을 정지 비용 개선으로 자동 승격하지 않는다. 도크 재배정, 부품 우선순위, 우회하지 않는 다른 차량의 재배차를 실제 후보로 넣을 수 있다. Frankfurt 연구의 항공편 슬롯·승객 연결 시간, 사례에서의 안정성 결과 자체는 수입하지 않는다.

### 4.3 Smart Predict, then Optimize와 공장 장부 후회

Adam N. Elmachtoub, Paul Grigas (2022; 2021-03-12 온라인), Smart “Predict, then Optimize”, Management Science 68(1):9–26, https://doi.org/10.1287/mnsc.2020.3922 . 예측값을 이용한 최적화가 실제 비용에서 얼마나 손해를 일으키는지 측정하는 SPO loss와 학습 가능한 convex surrogate SPO+를 제안한다. 논문의 기본 구조는 목적함수가 비용벡터에 선형인 최적화이다.

수학적 기본형: $w^*(c)\in\arg\min_{w\in S}c^\top w$, 실제 비용벡터 $c$, 예측 비용벡터 $\hat c$일 때

$$
\ell_{SPO}(\hat c,c)=c^\top w^*(\hat c)-c^\top w^*(c).
$$

논문 이론은 해당 목적·제약 구조와 조건 아래 적용된다. TAKT의 불연속 생산 배치, 관측 지연, 복합 정책·종료 시 장부 편향을 가진 시뮬레이터의 loss가 자동으로 convex인 것은 아니다.

**전이 제안:** 모델 A가 복구 시간 MAE에서 모델 B보다 좋더라도, 아래 평가에서 B가 더 좋을 수 있다. 사전 고정한 후보 정책군 $\Pi$, 에피소드 $j$의 참 물리 시나리오 $\omega_j$, 시각 $t$ 정보로 선택한 행동 $a_{\hat f,j}$에 대해

$$
L_{decision}(\hat f)=\frac1n\sum_{j=1}^n
\left[J(a_{\hat f,j},\omega_j)-\min_{a\in A_j}J(a,\omega_j)\right].
$$

$J$는 동일 후속 정책·조건 아래 계산한 CU 장부, $n$은 비교 가능한 결정 에피소드 수. 같은 폭풍에서 발생한 여러 결정은 독립 표본으로 세지 않는다. 최종 판정은 시드 단위 전체 비용·OTIF·법적 제약과 병행한다. 예측 단계는 재개방 확률의 calibration 및 잔여시간 분포 평가를 유지한다. 손실을 직접 최소화하는 학습은 별도 데이터 분리 및 일반화 검증 후 고려한다.

예시(합성): 부품이 고갈되기 직전인 차량의 도착을 5분 낙관하면 10틱의 추가 정지를 만들 수 있고, 충분한 재고가 있는 차량에서 동일한 오차는 정지를 만들지 않을 수 있다. 정확한 비용은 프로젝트 $c_{idle}$ 및 동시 필요부품 상태에 달려 있다. 이 사례는 오차의 크기만으로 배차 품질을 판정할 수 없다는 논리적 예이다.

기존 작지 종료시 지각 장부가 미완료 연체를 누락하는 결함 후보는 일반 조사 §3.2에 제안한 누적 보조 장부를 별도로 사용한다. 그 장부가 미완료를 남기는 정책에 유리할 수 있으므로, 이 문제를 해결하거나 보조 장부·미완료·OTIF를 판정에 포함하기 전에는 decision-focused 학습을 채택하지 않는다. 실제 결함 여부와 수정 효과: not found.

## 5. 통계·의료: 동적 생존 예측, 검열, 불확실성 교정

### 5.1 실제 재개방 hazard를 조건부로 갱신하는 방법

기본 생존함수와 조건부 잔여시간은 일반 조사 §2를 전제한다. 최근 연구가 추가하는 것은 예측 시점마다 변하는 공변량의 사용 및 분포 자체의 교정이다.

Kieran Kalair, Colm Connaughton (2021), Dynamic and Interpretable Hazard-Based Models of Traffic Incident Durations, Frontiers in Future Transportation 2:669015, https://doi.org/10.3389/ffutr.2021.669015 ; 공개 원문 https://www.frontiersin.org/journals/future-transportation/articles/10.3389/ffutr.2021.669015/full . 임상 생존분석의 Match-Net/landmarking 기법을 영국 M25 교통의 정상 회복시간 예측으로 옮겼다. 2017-09~2018-09 기록, 훈련 4,415건(그중 1,324건은 ML 조기 종료 판단용 홀드아웃), 별도 검증 2,011건, 속도·유량 등 1분 자료를 사용했다. 연구 표 5의 60분 이상 사건 기준, sliding-window log-normal 모형의 MAPE는 static 37.416%, 실제 기간의 50% 시점 갱신 예측에서 21.576%였다. 저자는 정상 교통의 기준선 정의 및 더 넓은 지역 일반화가 별도 문제임을 설명한다.

**중요한 제한:** 위 평가는 사건 총길이의 사후 백분율을 기준으로 결과를 나눈 것이다. 운영자가 실제 종료를 안다는 뜻이 아니다. 우리 평가에서 '사건의 중간 지점이므로 재평가'는 미래정보 누수다. 재평가 시각은 수신 후 1/5/15분 등 사전 지정된 landmark 또는 실제 메시지 도착/분기점으로만 정하고, 사후 백분율 집계는 진단 표로 분리한다. 영국의 1분 관측을 30초로 보간해도 새로운 관측을 얻은 것으로 간주하지 않는다.

Eui-Jin Kim, Min-Ji Kang, Shin Hyoung Park (2025, 온라인 2024-02-12), Deep survival analysis model for incident clearance time prediction, Journal of Intelligent Transportation Systems 29(3):305–318, https://doi.org/10.1080/15472450.2024.2315126 ; 저자 소속대학 레코드 https://pure.uos.ac.kr/en/publications/deep-survival-analysis-model-for-incident-clearance-time-predicti/ . 한국 고속도로의 2014–2019 사건을 대상으로 multi-task deep neural network로 생존함수를 예측한 연구이며, 기준 hazard-based 모형 대비 MAPE 29.7% 개선을 보고했다(상대 개선, 29.7%p로 해석하지 않음). 공개 초록에서 확인한 범위다. 아산 공장 도로의 배차자가 그 시점에 알고 있는 피처로 동일한 성능을 달성했다는 증거: not found.

**전이 제안(작은 모형):** 사고 유형 z, 지역 b, 차종 v, 결정 시점 landmark l의 as-of 피처 $x_l$를 이용해 이산 잔여 hazard를 추정한다.

$$
p_j(x_l)=P(R\in(j-1,j]\Delta\mid R>(j-1)\Delta,I_l, \text{실제 폐쇄 중}),
\quad \Delta=0.5\ {\rm min}.
$$

$$
S_l(m\Delta)=\prod_{j=1}^{m}(1-p_j(x_l)),\qquad
E[R\mid I_l,\text{폐쇄 중}]=\Delta\sum_{m=0}^{\infty}S_l(m\Delta)
$$

마지막 등식은 $R$이 양의 정수 틱 격자 위에 있을 때의 정확한 꼬리합이며 연속 시간에서는 적분 근사로 사용한다. $p_j$는 무차원이고 $R$은 분이다. 실제 폐쇄 여부가 확정되지 않은 경우 $P(X_l=\text{closed}\mid I_l)$와 이미 개방된 상태의 잔류 정체 분포를 섞는다. 다중 개방·재폐쇄는 단일 사건 생존함수만으로 표현하지 않는다.

생존확률의 단조성을 보장하기 위해 $p_j\in[0,1]$의 hazard 출력에서 곱으로 생존함수를 구성하는 방법이 있다. 초기에는 사건 유형·차단 정도·경과시간의 구간별 경험 hazard를 쓰고, 필요하면 regularized logistic hazard 또는 random survival forest로 갱신한다. landmark의 각 학습 행은 한 사건에서 반복 생성되므로 훈련·검증 분리는 사건/재난 episode로 한다. 모델은 진실 레이블에 대해 학습하더라도 입력은 항상 당시 수신 피처만 사용한다.

### 5.2 검열과 분포 교정: 의료의 conformal survival

Emmanuel Candès, Lihua Lei, Zhimei Ren (2023), Conformalized survival analysis, Journal of the Royal Statistical Society Series B 85(1):24–45, https://doi.org/10.1093/jrsssb/qkac004 ; 원문 https://academic.oup.com/jrsssb/article/85/1/24/7008653 . 생존시간 예측 알고리즘 위에 covariate-dependent 하측 예측한계를 구성한다. Type I 우측 검열, i.i.d. 및 완전 외생 검열 조건에서는 유한 표본 주변 포괄률을 보장하며, 조건부 독립 검열에서는 추정 품질에 따른 근사적 이중 강건성을 논한다. 검열 시각이 모든 관측 대상에 알려져 있다는 연구의 설정에 유의한다.

사건별 실제 복구 시간 $T$, 검열 시각 $C$, 관측값 $\widetilde T=\min(T,C)$, 종료가 관측되었는지 나타내는 $\delta=1\{T\le C\}$. 하측 예측한계 $\widehat L(x)$는 연구 조건하에서

$$
P(T_{new}\ge \widehat L(X_{new}))\ge1-\alpha
$$

의 주변적 coverage를 목표로 한다. 이 결과는 개별 사건/도시마다 해당 확률이 보장된다는 뜻이 아니다. 도로 복구에는 긴 지연의 상측 한계도 중요하지만, 이 논문의 하측 한계를 자동으로 상측 안전 보장으로 바꾸면 안 된다. **우리 판에 대한 분포 자유 상측 보장(누락·정보성 검열·지역 이동 포함): not found.**

실제 폐쇄 종료를 현장 정답으로 알지 못하고 두 번의 관측 사이에서만 알 수 있다면 interval censoring이다. 마지막 확인 폐쇄가 시각 L, 처음 확인 개방이 U일 때 단일 전이 가정하의 likelihood는 $P(L<T\le U)=S(L)-S(U)$이다. 우측 검열은 $S(C)$이다. 여기서 확인 시각 자체가 발신자의 지연 보고라면 그 시각은 실제 물리 경계의 보증이 아니며 별도의 관측 모형이 필요하다. 단순 독립 검열 가정을 입증하지 못하면 위 보장 정리를 가져오지 않는다. 참고: Candès 외의 검열 가정 및 논의, https://doi.org/10.1093/jrsssb/qkac004 .

### 5.3 2026년 한국 연구에서 보이는 실시간 분류의 함정

Yu Lu, Younshik Chung (2026-04-13), Feature Selection and BPNN Optimization Using RIME Algorithm for Freeway Crash Clearance Time Prediction, IET Intelligent Transport Systems 20(1):e70211, https://doi.org/10.1049/itr2.70211 . 한국 고속도로 2018–2022 충돌 데이터 28,530건을 사용했고 clearance time 평균 45.57분, 표준편차 42.05분을 보고한다. 34분을 경계로 관측된 지속시간 집단을 나누어 피처 선택·예측을 비교했다. 저자도 이 절단이 최적 운영 threshold를 찾은 것은 아니라고 제한하며 연구 데이터는 공유하지 않는다고 명시했다. 공개 출판사 §4, §5.3, §6 발췌 확인.

**전이 제안:** 34분은 68틱이지만 우회 발령 임계값이 아니다. 실제 장기/단기 결과를 미리 아는 방식으로 예측기를 선택하면 누수다. 유사한 분할을 시도한다면 현재 피처로 $\pi(x)=P(T>34\mid x)$를 추정하는 gate와 두 조건부 분포를 사용하거나, 애초 단일 생존함수를 예측한다. 이미 실제 종료가 확인되기 전에는 최종 그룹을 읽지 않는다. 논문 평가의 세부 온라인 게이팅 구현이 프로젝트 조건에 부합하는지와 이에 따른 현장 성능은 not found. 위 문제는 연구를 부정하는 것이 아니라 해당 방법을 다른 결정 문제에 옮길 때의 조건이다.

## 6. 최근 사건 지속시간 및 보고 지연 실측 — 미국 수치의 이식 경계

선행 조사에는 2011 NCHRP 유형별 RCT, 2004 Texas 사건 등록 기간, 2022 TDOT-Waze 시간차가 이미 있다. 본 절은 새로운 최근 연구를 추가하며 측정 대상이 다른 수치를 혼합하지 않는다.

| 새 근거 (저자/연도/venue) | 모집단/기간 | 보고된 관측 | 측정 대상과 한계 | URL |
|---|---|---|---|---|
| Xun Xie, Gen Li, Lan Wu, Shuxin Du (2024), Sensors 24(22):7225 | 중국 항저우 G2504 약 23km, 2019–2021, 사건 2,927건 | 지속시간 1분~18시간48분, 평균 32.95분, SD 53.59분 | 연구 정의의 incident duration; 전면 트럭 폐쇄기간·경보 전달시간 아님 | https://doi.org/10.3390/s24227225 |
| Xie 외(2024), 동일 논문의 CART rule 4 | 동일 연구의 복합 피처 leaf | 평균 73.9분, SD 95.3분 | 차로·전복/접촉·차종·심각도 등 복합 조건에 따른 그룹, 단일 사고 종류의 일반 평균 아님; 해당 leaf의 독립 표본수 not found | https://www.mdpi.com/1424-8220/24/22/7225 |
| Lu & Chung (2026), IET Intelligent Transport Systems | 한국 고속도로 2018–2022 충돌 28,530건 | 평균 45.57분, SD 42.05분 | crash clearance, 실제 차종별 전면 차단과 다름; 데이터 비공유 | https://doi.org/10.1049/itr2.70211 |
| Yuandong Liu, Nima Hoseinzadeh, Yangsong Gu, Lee D. Han, Candace Brakewood, Zhihua Zhang (2024, 온라인 2023), Transportation Research Record 2678(4) | Tennessee 2018–2021 Waze 대 기관 사건 기록 비교 | 평균적으로 충돌의 55%에서 Waze 보고가 먼저였음; 충돌 위치 절대차 평균 0.40mi, 정차차량 0.29mi | 보고원 간 선후 및 위치차이지 실제 폐쇄/수신 시각 오차의 절대 분포가 아님. 교통량, 지속시간, 위치에 따라 매칭률 변화 | https://doi.org/10.1177/03611981231185144 |
| Kalair & Connaughton (2021), Frontiers in Future Transportation | 영국 M25 한 방향의 사건 및 센서 | 동적 예측 연구 §5.1–5.5 | 정상 교통 회복을 명시적으로 별도 레이블화, 전면 폐쇄 시간 통계는 not found | https://doi.org/10.3389/ffutr.2021.669015 |

항저우 논문의 §4에서는 해당 도로에서 대형 차량이 주로 이용하는 차로의 폐쇄, 전복, 고장, 구조대 접근을 방해하는 도로 병목 등이 여러 변수와 상호작용하는 그룹을 보고한다. 이것은 통제 종료에 영향을 주는 피처 선택의 근거이지 인과적 효과량이나 다른 국가로 이식할 모수는 아니다. 공개 본문 발췌 및 PubMed 서지: https://pubmed.ncbi.nlm.nih.gov/39599001/ ; https://www.mdpi.com/1424-8220/24/22/7225 .

### 6.1 클래스별 경보 지연: 찾은 것과 찾지 못한 것

| 사건 클래스 | 이번 관점에서 추가로 확보한 증거 | 실제 폐쇄→배차 수신 및 실제 재개방→배차 수신 분포 |
|---|---|---|
| 충돌 | Tennessee에서 Waze/기관 보고 선후가 사건·기간에 따라 변함; 한국 clearance 기술통계 | not found |
| 고장/정차 차량 | Tennessee 위치차 및 매칭 누락 분석; 항저우 고장 피처와 복합 그룹 | not found |
| 전복/대형차/차로 차단 | 항저우 CART의 조건별 지속시간, 지역 차로 사용 및 구조 접근성 | not found |
| 차량 화재/위험물/교량 손상 | 새 2021–2026 자료에서 실제 차종별 차단시간과 동시 경보 이력의 충분한 독립 표본 | not found |
| 공사 | CWZ/WZDx 표준과 버전 이력, 실제 현장 검증 로그는 별도 필요 | not found |
| 침수/폭풍/눈·얼음 | 전력 복구와 같은 episode 기반 모델의 구조, 도로별 실제 폐쇄/개방은 독립 검증 필요 | not found |

근거: https://doi.org/10.1177/03611981231185144 ; https://doi.org/10.3390/s24227225 ; https://doi.org/10.1049/itr2.70211 ; https://www.ite.org/technical-resources/standards/cwz/ ; https://doi.org/10.1109/ACCESS.2024.3509263 . 기존 조사에 있는 유형별 미국 RCT 값은 그 문서를 참조한다. 충돌에 관한 55%를 다른 사건 종류에 확대 적용하거나, 45.57분을 91틱짜리 실제 폐쇄 사건으로 입력하지 않는다.

Waze 공급자 명세의 추가 주의점: Waze for Cities는 지정 영역·파트너 계약에 따라 보고 피드를 제공하며 공급자 문서는 active Alerts에서 완전한 사건 생명주기 state machine을 유지하지 않는다고 설명한다. 사용자는 발생 지점에 있을 때 또는 지난 뒤 최대 30분 이내 보고할 수 있다는 기능 설명이 있다. 이는 실제 경보 지연이 0–30분 균등이라는 증거도 아니고, 모든 사건이 30분 이내 들어온다는 보장도 아니다. 파트너별 실제 접근·누락·종료 매칭은 not found. 기관 실무/공급자 공식 명세 발췌: https://support.google.com/waze/partners/answer/13458165?hl=en .

### 6.2 다국가 이전을 위한 부분 풀링

전이 제안: 미국과 다른 지역에서 동일한 사고 정의·피처의 측정 체계를 정렬했다는 조건 아래, 실제 차종별 재개방의 이산 hazard 모형을

$$
\operatorname{logit}(p_{b,z,j})=\alpha_{z,j}+\beta^\top x+\gamma_b+\xi_{b,z}
$$

로 둘 수 있다. $b$는 판/지역, $z$는 사건군, $j$는 경과 구간, $x$는 그때까지 수신된 상태·도로·차종 정보. $\gamma_b,\xi_{b,z}$는 지역 및 지역×유형 효과. 모수는 무차원이며 표본이 충분한 경우 정규화/계층적 추정으로 공유할 수 있다. 보고 지연 분포는 별도 지역×출처 효과를 사용하며 물리 복구와 동일 모수로 합치지 않는다. 대상 지역 자료가 없으면 지역 효과의 불확실성을 확대하거나 'not found'로 유지한다. 유사한 통계 구조의 동적 교통 생존 연구: https://doi.org/10.3389/ffutr.2021.669015 ; 지역 변동의 관측: https://doi.org/10.1177/03611981231185144 ; 재난 간 일반화 한계: https://doi.org/10.1109/ACCESS.2024.3509263 .

| 판 | 전이 우선순위(제안) | 전이 금지/검증 |
|---|---|---|
| Spartanburg | 미국 사건 분류·보고원 비교 설계, WZDx/CWZ 공급 이력 | Tennessee/전국 수치를 SC 특정 공급 경로로 확정 금지 |
| Leipzig/Regensburg | 시간·차종·출처 정렬, 철도 rolling horizon의 계획 구조 | 미국 사고 처리 체계와 트럭 우회 통행 규칙의 동일성 가정 금지 |
| Mladá Boleslav | 구조적 모형 및 현지 피드의 versioned 수신 | 독일/미국 갱신 주기나 사고율을 체코 수치로 복제 금지 |
| Mikawa | 차로·구간·대체 경로가 같은 재난에 노출되는 구조 | 미국 고속도로의 복구 시간과 일본 현지 공장 연결로 동질성 가정 금지 |
| Asan | 한국 고속도로 2025/2026 연구를 현지 피처 설계의 후보로 사용 | 한국 전국 고속도로의 평균을 아산의 지방도·공장 입구에 직접 대입 금지 |

각 판의 공식 현지 정보원 URL과 갱신주기 조사는 선행 문서 §5.4에 있다. 이 표는 수치 이전에 관한 판정 제안이며 개별 공장의 실제 운영을 확인한 결과가 아니다. 평가 시 지역별 보정(훈련) 및 사건/지역 holdout, 미관측 지역에 대한 신뢰구간의 변화, 우회 차량 제약의 지도 검증을 별도 시행한다.

## 7. 전력·재난·역학: 여러 도로가 함께 막히고 보고도 함께 늦어지는 경우

### 7.1 전력 복구의 공간적 계층과 95% 복구

Nicholas Willems, Bandana Kar, Samuel Levinson, Benjamin Turner, John Brewer, Marija Prica (2024), Probabilistic Restoration Modeling of Wide-Area Power Outage, IEEE Access 12:184431–184441, https://doi.org/10.1109/ACCESS.2024.3509263 ; 연구기관 공식 요약 https://research-hub.nlr.gov/en/publications/probabilistic-restoration-modeling-of-wide-area-power-outage/ . 미국 남동부의 다섯 허리케인(Irma, Michael, Harvey, Laura, Zeta)에 대해 영향을 받은 고객의 95% 전력 복구시간을 예측하는 일곱 모델을 비교했다. 초기 정전 규모·공간 분포가 강한 예측 변수였고, 단순 로그선형 모형이 더 복잡한 모형과 비슷한 성능을 보여 선택되었다. 조정 R² 전체 0.6730, 사건별 Harvey 0.4006~Zeta 0.8636을 보고했다. 이 결과는 복구시간 분포의 이종성과 단순 기준모형의 가치를 보여 주지만, 전력 고객 복구시간을 도로 링크 재개방 분포로 바꾸어 쓸 수 없다.

TAKT의 공통 사건 잠재 변수 $U$를 이용한 위험 모형(전이 제안):

$$
P(X_1,\dots,X_m\mid I_t)=
\int P(X_1,\dots,X_m\mid U,I_t)\,p(U\mid I_t)\,dU .
$$

$U$는 공유 폭풍·지역 대응 자원·관제 데이터 장애 등을 대표한다. 같은 episode 내부에서 독립 조건부 가정을 채택할 때만 $P(X_1,\dots,X_m\mid U,I_t)=\prod_iP(X_i\mid U,I_t)$를 사용한다. 그것도 잔차 상관을 검증한 뒤이다. 주변 개방확률을 그냥 곱하는 모형과 episode 공통 표본을 비교한다. 예를 들어 합성 상태에서 확률 0.1인 공통 재난이 두 링크를 동시에 닫고 그 외에는 둘 다 열리면, 두 링크 동시 폐쇄는 0.1이지 주변확률의 곱 0.01이 아니다. 숫자는 반례용이며 실측 상관은 not found.

전력 분야의 복구율 개념을 물류에 옮기더라도 링크 개수보다 공급량이나 경로 가용성의 가중치를 명시한다. 재난 전 기준 $w_e$를 고정하고 $v_e(t)$를 차종별 통과 가용 0/1로 두면

$$
A_w(t)=\frac{\sum_{e}w_ev_e(t)}{\sum_{e}w_e}
$$

는 가중 가용률(무차원)이다. $t_{95}=\inf\{t:A_w(t)\ge0.95\}$는 합성 복구 지표다. 95%라는 전력 연구의 기준을 도로 안전 합격 기준으로 채택하지 않는다. 이 지표는 재폐쇄나 병목 중요성을 가릴 수 있으므로 OD 연결성, 생산 결품, 위험 기간 이후 재하락, 트럭 제한 및 지연 꼬리를 같이 본다. 전력 연구가 제공하는 것은 복구의 집계 및 사건 간 검증 접근이다.

### 7.2 역학 보고 삼각형: 데이터가 없는 것이 사건이 없는 것은 아니다

Kaitlyn E. Johnson, Maria L. Tang, Emily Tyszka, Laura Jones, Barbora Nemcova, Daniel Wolffram, Rosa Ergas, Nicholas G. Reich, Sebastian Funk, Jonathon Mellor, Johannes Bracher (2025-11-05 초판, 2026-02-14 v2), Baseline nowcasting methods for handling delays in epidemiological data, Wellcome Open Research 10:614, https://doi.org/10.12688/wellcomeopenres.25027.2 ; 공개 원문/발췌 https://pmc.ncbi.nlm.nih.gov/articles/PMC13005074/ . 보고 시각별 이력을 이용해 누락된 최근 사건 수를 추정하고 기준 모형 및 R 패키지 baselinenowcast를 개발했다. 독일 COVID-19 및 영국 norovirus 사례에 적용하였다. CDC도 2026년 공식 방법 소개에서 입원일과 보고일을 함께 보유한 자료로 최근 입원 통계의 지연을 보정하고, 과거 버전이 덮어써지는 것을 문제로 지적한다. https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html .

(전이 제안) 비예고 사건의 실제 발생 또는 개방 확인 시각 구간 $s$, 처음 배차 수신까지의 지연 구간 $\ell\ge0$, 종류 $z$에 대해 $n_{s,\ell,z}$를 관측 건수로 둔다. 시각 $t$에는 $s+\ell\le t$인 칸만 관측된다. 아래 표는 30초 틱으로 만든 구조 예이며 숫자 자체를 추정하지 않는다.

| 참 사건 틱 | 0틱 지연 | 1틱 | 2틱 | 3틱 이상 |
|---|---|---|---|---|
| t-3 | 관측 | 관측 | 관측 | 일부만 관측 |
| t-2 | 관측 | 관측 | 관측 | 미래 미관측 |
| t-1 | 관측 | 관측 | 미래 미관측 | 미래 미관측 |
| t | 관측 | 미래 미관측 | 미래 미관측 | 미래 미관측 |

보고 삼각형은 미래 칸을 0건으로 채우지 않는다. 별도의 현장 진실 원장이 있는 완전한 과거 cohort에서 보고 지연 $L_z$의 CDF $F_z(\ell)$와 누락 질량을 추정한다. 단순한 예로 해당 cohort의 실제 사건 중 유한시간 내 수신확률이 $F_z(t-s)>0$이고 분류·시간 구간에서 동질성이 성립한다면

$$
\widehat N_{s,z}(t)=\frac{\sum_{\ell=0}^{t-s}n_{s,\ell,z}}{\widehat F_z(t-s)}.
$$

이는 관측 가능한 집계 건수의 기대값 $E[n^{obs}\mid N]=NF$에 따른 간단 보정이며 정확한 개별 링크 상태, 정책이 믿어도 되는 사건 시각을 생성하는 식이 아니다. $F=0$이면 식은 정의되지 않고, $F$가 아주 작으면 불확실성이 크다. 소수 보고·변하는 요일/장애·영구 누락은 별도 처리가 필요하다. 실제 미보고 사건의 모집단이나 확인된 물리 사건 시각이 없으면 최종 보고건수 기준의 delay와 절대 탐지율을 식별할 수 없다. 공사처럼 사전 발령이 있는 경우는 음의 선행시간을 별도 표로 기록한다.

핵심은 폐쇄 발생과 개방 각각의 삼각형 및 출처/지역별 버전을 따로 보관하는 것이다. 과거 보고 시각을 사후 수정된 사건 시작으로 소급해서 덮지 않는다. 도로별 현재 믿음은 §2의 상태 추정, 지역별 놓친 사건 수는 이 절의 nowcast로 분리한다.

## 8. 공개 자료의 최근 표준 변화와 as-of 데이터셋

### 8.1 WZDx 이후 CWZ (2021–2026)

사용자 seed https://ops.fhwa.dot.gov/wz/wzdx/ 는 직접 열어 확인했다. 2021년 v4.0 변화 및 WZDx의 상호운용 목적이 명시되어 있다. 후속 USDOT 공식 페이지 https://www.transportation.gov/av/data/wzdx (2024-04-30 갱신)는 2023년 2월의 v4.2 및 ITE/AASHTO/NEMA/SAE 표준화 전환을 설명한다.

ITE의 Connected Work Zone 표준 버전 이력(기관 문서, 검색으로 확인한 원문 발췌)에는 2025-02-28 Recommended Standard, 2025-10-29 테스트 문서, 2026-01-22 검증 보고서, 2026-10-26 공개 참조 구현 데모가 게시되었다고 표시된다. 갱신 표의 명칭과 일자를 사용하며 최신 모든 실제 피드가 이 버전으로 전환했다는 주장 아님. https://www.ite.org/technical-resources/standards/cwz/ .

**새로운 권고:** 단일 WZDx v4.2 전용 파서가 아니라 원천 버전별 adapter, 이벤트 원문 immutable hash, 검증 상태/차로 제한/계획과 확인/수신 시각을 공통 인터페이스로 바꾸는 계약 시험을 둔다. WZDx와 CWZ를 동시에 registry에서 취급하므로 입력 버전이 변경되면 fixture로 재검증한다. 실제 CWZ 스키마별 구현 호환성 및 전체 도로 커버리지: not found.

USDOT 공식 registry와 정부 카탈로그는 피드가 교체·제거될 수 있고 일부에 API key가 필요하다고 설명한다. 23개 주의 2019-10~2024-08 중 피드 운영 일부 기간에 대한 archive는 raw JSON/GeoJSON과 사건별 갱신 묶음이 있으며 신청 접근이다. 선행 조사와 중복되는 이 수치는 새 연구의 as-of 재생 가능성 평가에 필요한 전제여서 예외적으로 재확인했다. https://data.transportation.gov/Roadways-and-Bridges/Work-Zone-Data-Feed-Registry/69qe-yiui ; https://catalog.data.gov/dataset/work-zone-data-exchange-wzdx-feed-registry . 원시 스냅샷에 정확한 수집 시각·누락 기록이 얼마나 보존되는지, Spartanburg 구간의 연속 coverage: not found. archive 신청/다운로드는 이 보고서에서 수행하지 않았다.

### 8.2 NOAA storm-event는 공통 사건의 후보 목록이지 경보 원장 아님

요청한 https://www.ncei.noaa.gov/access/storm-events-database/?id=1000232 은 다시 직접 접근했으나 cache miss였다. 이 ID의 장소, 유형, 시간, 개별 도로 통제 및 경보: **not found**. 일반 조사에서 확인한 bulk 및 FAQ 경로 https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/ ; https://www.ncei.noaa.gov/access/storm-events-database/faq 를 근거 목록으로 보존한다. 이번에는 FAQ 직접 재열람도 cache miss였으므로 거기에 기재된 발행 지연의 정확한 일수는 새로 확인했다고 하지 않는다.

역학적 reporting triangle과 전력 복구 episode 개념을 접목하면 기상 DB의 사후 기록으로 물리 진실 후보군을 정하고, 운행일 당시 받은 실제 DOT/511/차량 경보 이력은 별도 정보 재생 자료로 관리해야 한다. 최종 NOAA 파일이 있더라도 경보가 그 당시 발송·전달되었다고 소급하지 않는다. 이 전이 제안의 근거: https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html ; https://doi.org/10.1109/ACCESS.2024.3509263 .

### 8.3 공공 자료를 판에 넣기 전에 작성할 coverage manifest

| 열 (제안) | 정확한 의미 | 계산/결측 |
|---|---|---|
| provider, schema_version, feed_id | 원천 식별 | 버전 변환 실패 별도 |
| requested_at, received_at, response_status, raw_hash | 수집 로그 | 실패도 삭제하지 않음 |
| coverage_valid_from/to | 해당 피드가 관측 가능한 기간 | 미확인 기간 not found |
| valid_link_ids, direction, class | 실제 피드 범위와 트럭용 지도 대응 | 미대응 unknown |
| truth_episode_id, physical_start/end | 독립 확인된 차단 사건 | 불명은 null, 범위는 interval |
| message_effective_time, created_time, update_time | 발신자 시계 | 실제 수신과 분리 |
| received_revision_sequence | 수정·삭제·재출현 기록 | 마지막 스냅샷으로 덮지 않음 |
| public_access, license, credentials_required | 접근 및 사용 조건 | 계약/권한 필요 여부 기록 |

공간 포괄률은 사전에 고정한 대상 링크 집합 $E_B$ 중 피드가 지원한다고 검증된 링크 집합 $E_F$의 길이 가중 비율로 정의할 수 있다.

$$
C_{space}=\frac{\sum_{e\in E_B\cap E_F}l_e}{\sum_{e\in E_B}l_e}.
$$

$l_e$는 km이며 피드에 사건 하나가 나타난 것만으로 해당 링크의 모든 사건을 포함한다고 볼 수 없다. 시간 수집 성공률은 $N_{success}/N_{scheduled}$, 실제 사건 탐지율은 독립 확인된 사건 중 허용된 시간창 안에 매칭된 사건 수 / 독립 확인된 대상 사건 수다. 서로 다른 분모를 갖는다. 공간 범위·수집 성공·탐지의 세 축을 함께 보고한다. 매칭의 공간/시간 허용오차는 사전 정하고, 오차 자체도 보고한다. Tennessee 위치차가 0.4mi라는 사실을 링크 매칭 허용 반경의 최적값으로 사용하지 않는다. 표준·지역 포괄과 실측 차이의 근거: https://data.transportation.gov/Roadways-and-Bridges/Work-Zone-Data-Feed-Registry/69qe-yiui ; https://doi.org/10.1177/03611981231185144 .

## 9. 재생 검증 — 새로운 정보/제어 실험과 늦은 도착 꼬리

### 9.1 일반 조사에 추가할 실험 팔과 요인

일반 조사의 O(예지), Z(지연 없음, 미래는 모름), F(지연 관측), R(즉시 회복 물리 가정) 등은 유지한다. 새로운 비교는 다음의 부분집합을 같은 사건·시드에 적용한다. 모든 팔의 행동 안전 제약은 동일하다. 표는 문헌에서 착안한 실험 제안이고 아직 실행하지 않았다.

| 팔/요인 | 고정·변경 사항 | 검증 목적 |
|---|---|---|
| M: 최신 메시지만 사용 | F와 물리·관측 동일, 과거 메시지/행동 이력 미사용 | 지연 정보의 현재 상태 오해 |
| B: belief 갱신 | 지연 상태 추정, 동일 행동 선택기 | 관측 처리의 순효과 |
| Q: 선택적 재확인 | B + 재확인/다음 분기 타이밍 | 정보가치 대 분기 상실 |
| H: 계획 동결+rolling horizon | B와 동일 belief, 실행 확정 접두부 보존 및 재계획 | 재계획과 실행 지연의 효과 |
| P: 예측 MAE 우수 모형 | 동일 최적화기 사용 | 예측 오차의 효과 |
| D: 결정 손실로 선택한 모형 | 별도 holdout에서 예측기만 변경 | 실제 장부 및 꼬리 효과 |
| V: 최종 수정본 재생 | 사후 수정 정보만 과거로 소급, 진단 전용 | retrospective leakage의 크기 |
| E: 독립 사건 가정 | 같은 주변 분포의 독립 표본 | 공통 재난 위험을 과소평가하는지 |

팔을 모두 한번에 묶어 바꾸지 말고 M→B→Q, B→H, P↔D처럼 한 요인씩 비교한다. V는 실제 정책 후보가 아니며, 성능이 좋아도 채택 불가. Z는 현재 물리 상태의 즉시 관측과 미래 개방시간 오라클을 구별한다. E와 실제 상관 사건의 비교는 물리 시나리오 자체도 다를 수 있으므로 조건부 모델 민감도 실험으로 분류하며 순수 정책 효과와 구분한다.

근거: https://arxiv.org/abs/2403.12309 ; https://proceedings.mlr.press/v238/zhou24c.html ; https://doi.org/10.1016/j.ins.2023.03.003 ; https://doi.org/10.1287/mnsc.2020.3922 ; https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html ; https://doi.org/10.1109/ACCESS.2024.3509263 .

### 9.2 지연을 주입하는 2차원 이상 시계

외생 진실 사건의 물리 시작·부분 개방·완전 개방·잔류 정체를 고정한다. 관측 지연 $d_o$, 배차 명령 지연 $d_a$를 독립 조작하고, 공통 정보원 장애 조건에서는 상관을 주입한다. 일반 조사 §6.3의 지연 수준을 그대로 재사용할 수 있으며 신규 추가 수준은 별도 사전 등록한다. 30초 틱의 경계인 알림이 분기 바로 전/같은 틱/직후에 도착한 경우의 이벤트 우선순위도 명시한다. 실측 지연 분포를 찾지 못했으므로 실험 수준에 확률을 임의 부여하여 실측 기대 효과를 보고하지 않는다.

새로운 반증 픽스처(모두 합성):

| ID | 구성 | 불합격 조건 |
|---|---|---|
| ADJ-01 | 현재까지 동일한 보고/행동, 미래 물리 사건 종료만 변경 | 신규 관측 전 선택 또는 믿음이 변함 |
| ADJ-02 | 늦게 도착한 과거 관측 이후 실제 이동한 두 행동 이력을 달리함 | belief가 현재 위치/실행 이력을 무시함 |
| ADJ-03 | 경보는 분기 전에 받지만 명령 실행은 분기 뒤 | 지나친 분기로 순간 이동하거나 우회를 성공 처리 |
| ADJ-04 | 무료 즉시 확인과 선택권 상실을 동반한 확인의 합성 2상태 예 | §2.3의 10/8/18 CU 비교와 불일치 |
| ADJ-05 | 갱신을 삭제한 뒤 최신 사건이 사라짐 | 미관측과 실제 개방을 같은 상태로 취급 |
| ADJ-06 | 동일 final DB, 서로 다른 as-of 보고 이력 | 정보 팔이 사후 수정본을 소급 사용 |
| ADJ-07 | 공동 폭풍 하의 두 링크 동시 폐쇄 | joint 0.1을 주변확률 곱 0.01로 계산하는 합성 반례 실패 |
| ADJ-08 | 두 차량의 ETA 오차는 동일, 한 쪽만 필수 부품 부족 | 두 차량의 정책 가치가 무조건 같다는 판단 |
| ADJ-09 | 학습 피처에 최종 '34분 초과' 그룹을 추가한 대조군 | 실운영 후보에 미래 그룹 레이블 전달 |
| ADJ-10 | 1분 단위 피드가 들어오는 사이에 30초 틱 실행 | 보간/미수신 값을 새로운 실측으로 오인 |
| ADJ-11 | 개방 직후 남은 대기열과 회복 속도의 별도 센서 검증 | 물리 개방을 정상 속도 복귀로 고정 |
| ADJ-12 | 탐색 종료 때 연체 작지 미완료, 이후 동일 조건으로 진행 | 종료 작지 누락이 성능 개선으로 기록되거나 미래 drain이 정책 입력에 섞임 |

ADJ-01~10은 인접 분야의 새로운 구조 검증을 위한 추가/확장 픽스처이고 ADJ-11~12는 기존 연구의 핵심 반증을 인접 분야의 evaluation에 연결한다. 정량적 통과 여부는 not found. 출처: §2~§8 및 선행 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X026/webgpt.md).

### 9.3 도착 꼬리: 예측 구간과 실제 결과의 별도 채점

기존 조사에서 제안한 p95/p99 및 미완료 지표를 유지하면서, 사전 지정한 늦은 도착 초과 수준 $u$ [분]에 대해 다음을 추가한다. $A_j$는 예정 출발 기준 실제 도착, $D_j$는 그 차량의 사전 납품 약속 시각, $L_j=(A_j-D_j)^+$는 도착 지각 [분]이다. 기준과 후보에서 동일 정의·분모를 사용한다. 관측 종료 시 미도착은 삭제하지 않고 검열 또는 최소 확인된 지각으로 표시한다.

$$
S_L(u)=P(L_j>u),\quad
\widehat S_L(u)=\frac{\sum_{j=1}^{n}\mathbf1\{L_j>u\}}{n}
$$

완전 추적된 고정 cohort일 때의 경험 초과비율이다. 우측 검열이 있으면 $L_j>u$ 여부가 확정된 경우와 불명인 경우를 구분하고, 독립 검열을 뒷받침할 자료가 있을 때만 생존 추정을 적용한다. 불명 비율이 큰 u에서는 not found 또는 식별 가능한 상하한을 보고한다. 꼬리 회복 차이 $S_{L,F}(u)-S_{L,Z}(u)$를 사건별로 비교하고 장시간 복구의 빈도가 낮으면 오차 막대를 생략하지 않는다.

예측 분위수 $q_\tau$에 대한 pinball loss(설계 지표의 수학 정의):

$$
\ell_\tau(y,q_\tau)=(\tau-\mathbf1\{y<q_\tau\})(y-q_\tau),
\qquad \tau\in(0,1).
$$

$y$와 $q_\tau$는 분 또는 틱, 손실도 같은 단위다. 예측 구간의 실제 포함 여부는 $\mathbf1\{l_j\le y_j\le u_j\}$이다. 구간 평균 폭 및 nominal coverage와 실제 coverage를 함께 보여 준다. 검열되지 않은 표본만으로 전체 모집단의 정확도를 보장하지 않는다. 동적 생존 연구는 Brier score/C-index/점오차를 별도 비교하며, conformal 생존 문헌은 검열과 예측한계의 조건을 제시한다. https://doi.org/10.3389/ffutr.2021.669015 ; https://doi.org/10.1093/jrsssb/qkac004 .

**반증 해석:** F의 꼬리가 Z/O보다 더 나쁘다는 것만으로 기존 코드가 예지적임을 증명하지 못한다. 예지성은 동일 정보 접두부 테스트로 논리적으로 판정한다. 물리 즉시회복 모형의 현실 부적합은 개방 확인과 독립 센서 회복 또는 개별 통과 기록을 대조해야 판정할 수 있다. 합성 잔류 대기열 실험은 두 모형이 구별 가능하다는 것만 입증한다. 특정 수치의 현장 꼬리 적합 허용 오차는 not found.

### 9.4 짝 비교의 불확실성 및 정보 가치의 상한

정책별 각 시드의 결과 $J_{\pi,s}$를 동일 외생 사고·날씨·수요·정보 지연 난수로 생성하고, 내생 대기열·도크 혼잡은 다시 계산한다. 비교는 독립 시드 단위로 $D_s=J_{new,s}-J_{base,s}$를 사용한다. 서로 다른 사건/트럭의 반복 관측을 독립 시드로 세지 않는다. paired mean $\bar D$ 및 seed 단위 재표집 불확실성을 제공한다. 사전에 고정한 정책 레버/분석 계획 및 기존 판정 계약(OTIF, 비용, 법규, blocked 작지)을 따른다.

정보를 추가로 얻을 수 있는 정책군 $\Pi_{full}$이 정보가 적은 정책군 $\Pi_{late}$를 포함하고, 실제 물리 및 비용이 같으며, 모두 같은 안전/법 제약을 준수하고 정확히 최적화한다면

$$
\inf_{\pi\in\Pi_{full}} E[J_\pi]\le
\inf_{\pi\in\Pi_{late}} E[J_\pi].
$$

정보가 많은 정책은 정보를 무시할 수 있으므로 성립하는 집합 포함의 정리이다. 실제 휴리스틱에는 최적성 보장이 없어서 정보 추가가 오히려 나쁜 행동을 유발할 수 있다. 동일 물리 조건의 Z/O 결과와 F 결과가 역전되면 구현, 탐색 예산, 판단 기준을 먼저 확인하고 정리 자체의 위반이라 주장하지 않는다. 예지 정보의 가치 추정은 정책집합을 통제한 평가용으로만 사용한다. 정보가치/예측 강건성 접근의 근거: https://proceedings.mlr.press/v238/zhou24c.html ; https://arxiv.org/abs/2209.11100 .

## 10. 2021–2026 동향의 종합 및 구현 채택 순서

| 시기 | 추가 연구/변화 | 전이 판단 | 출처 |
|---|---|---|---|
| 2021 | 무작위 지연 RL, 임상 기법을 교통 회복시간에 적용, 항공 복구 스케줄 | 상태·행동 이력과 landmark, 연결 작업 구조를 우선 도입 | https://openreview.net/pdf/744fcf663d9a7335f90ed1ec81d97b3661166e56.pdf ; https://doi.org/10.3389/ffutr.2021.669015 ; https://doi.org/10.1016/j.jairtraman.2021.102021 |
| 2022 | SPO 및 예측 오류를 가진 온라인 경로 | 장부 후회, 정확성/강건성 평가 | https://doi.org/10.1287/mnsc.2020.3922 ; https://arxiv.org/abs/2209.11100 |
| 2023 | 검열 생존 conformal, 철도 동적 계획, WZDx 4.2 | 교정 가정 검사, 동결/재계획, 버전 인식 | https://doi.org/10.1093/jrsssb/qkac004 ; https://doi.org/10.1016/j.ins.2023.03.003 ; https://www.transportation.gov/av/data/wzdx |
| 2024 | 지연 POMDP world models, timing-as-an-action, 시간 그래프 CTP, 재난 전력 복구, 미국·중국 사건 분석 | 재확인과 분기, 공동 위험, 현지 피처 검증 | https://arxiv.org/abs/2403.12309 ; https://proceedings.mlr.press/v238/zhou24c.html ; https://arxiv.org/abs/2407.16491 ; https://doi.org/10.1109/ACCESS.2024.3509263 ; https://doi.org/10.1177/03611981231185144 ; https://doi.org/10.3390/s24227225 |
| 2025 | 한국 deep survival 정식 게재, CWZ 권고 표준 | 한국 지역 피처 후보, 버전별 표준 파서 | https://doi.org/10.1080/15472450.2024.2315126 ; https://www.ite.org/technical-resources/standards/cwz/ |
| 2026 | 역학 nowcasting 기준 모형 v2 및 CDC 설명, 한국 clearance 연구, CWZ 검증 및 데모 | as-of 이력, 결과기반 그룹 누수 점검, 테스트 계약 | https://doi.org/10.12688/wellcomeopenres.25027.2 ; https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html ; https://doi.org/10.1049/itr2.70211 ; https://www.ite.org/technical-resources/standards/cwz/ |

추가 후보: Dawei Chen, Christina Imdahl, David Lai, Tom Van Woensel (2026, DOI 2025), A reinforcement learning approach for the dynamic vehicle routing and scheduling problem with stochastic request times and time-dependent, stochastic travel times, Transportation Research Part C 182:105387, https://doi.org/10.1016/j.trc.2025.105387 . 출판사 초록/하이라이트에서 확률적인 요청과 시간의존 확률 통행시간을 동시에 다루고 출발/경로를 동적으로 최적화한다는 기여를 확인했다. 늦은 폐쇄/재개방 메시지, 법적 대형트럭 우회, 조립 공장 장부를 동일하게 검증했다는 증거는 not found. RL을 최초 선택으로 삼지 않을 이유다.

**최초 구현 제안:**

- 1단계 관측 계약: 실제 사건/관측/명령/실행의 시계를 분리, CWZ/WZDx/현지 관제 adapter, 미래정보 차단. ADJ-01/03/05/06/09/10을 먼저 통과시킨다.
- 2단계 작은 예측기: 조건부 경험 hazard와 실제 종료 및 정상화의 별도 분포, 지연 관측으로 상태 가설을 갱신한다. episode 공유를 넣고 검열·미보고를 구별한다.
- 3단계 후보 비교기: 유지·우회·안전 대기·재확인·다른 차량 재배차를 결정 가능 시점 내에서 비교. 장부 증가량과 분기 상실을 포함하고 이전에 실행된 부분은 동결한다.
- 4단계 홀드아웃: 먼저 합성 해석해, 다음 실제 as-of 자료·현장 교통 상태, 마지막 각 판의 시드 짝 실험. 원 장부와 지각 보조 장부/미완료·정시율·꼬리를 함께 채점한다.
- 5단계 승격 조건: 간단 기준 모형 대비 예측 교정과 결정 손실, 전체 판 계약을 동시에 만족할 때만 복잡한 ML을 도입한다. 필요한 표본 크기·위험 가중치·계산 예산·허용 개선 기준은 사용자가 아직 지정하지 않아 not found.

이 순서는 이웃 분야에서 확인한 원칙을 프로젝트에 맞춰 설계자가 제안한 우선순위이다. 특정 알고리즘의 현장 우월성이나 2026년 시점 모든 최신 논문을 망라했다는 주장이 아니다.

## 11. 조사 한계 및 미확인 사항

- 선행 원문 전체의 제목·구조·출처 목록과 주요 본문을 GitHub 플러그인으로 확인했다. 같은 문헌을 가능한 한 반복하지 않았으며 WZDx seed, registry, NOAA seed 및 선행 결과를 연결하는 부분만 중복했다.
- Kalair–Connaughton, Candès–Lei–Ren, Karamzade 외, Bampis 외, Bellitto 외의 공개 HTML/arXiv 본문 및 CDC, FHWA, USDOT 페이지를 직접 열었다. Liu 외는 출판사 초록/데이터 가용성 문구, 전력 연구는 연구기관 공식 초록을 확인했다. Kim 외, Lu–Chung, Xie 외, Peng 외, Evler 외, Chen 외, Johnson 외, ITE CWZ 및 Waze 일부 페이지는 직접 재열람 시 403/429/cache miss 또는 CAPTCHA였으나 검색에서 반환된 저자/출판사/기관의 원문 발췌 및 가능한 독립 서지를 사용했다. 보지 못한 표·계수는 추정하지 않았다. DCAC PDF는 초록의 기여만 활용했고 PDF 표·그림을 분석하지 않았다.
- NOAA seed ID=1000232의 직접 접근은 실패했다. 해당 사건 상세, 원시 피드의 과거 스냅샷 실제 수집 주기, 독립 정답 자료, Spartanburg 등 개별 판의 링크별 coverage: not found.
- 차종별 전면 통제 및 유형별 실제 발생→경보, 개방→경보의 절대 분포·상관·미수신율·대형 트럭 우회 성공확률: not found. 최근 한국/중국 관측값은 clearance 또는 incident duration이며 목표 레이블과 다르다.
- 전력·항공·철도·RL 벤치마크의 비용 절감/성능 결과는 해당 영역의 결과일 뿐 프로젝트 비용 개선량으로 인용하지 않는다.
- 공개 원시 자료의 통계 재적합, 실제 TAKT 코드 분석/판 실행, 예측기 교정, 실제 실험 통과 및 최적 임계값 판정은 수행하지 않았다.
- 별도 지정이 없어 선택한 항목: belief state/메시지 지연 likelihood, 확인 비용 식, 시간 확장 및 동결구간, decision regret의 후보 기준, 계층 hazard, 보고 삼각형, coverage 지표, 합성 픽스처 및 실험 팔. 모두 검증할 설계 제안이며 기존 판정 계약·현행 정책을 변경하는 실행 지시가 아니다.
- 최근 논문을 넓게 탐색했지만 체계적 전수 메타분석은 아니며 특정 보고의 정식 venue나 현지 계수가 확인되지 않으면 not found로 남겼다.

## 12. 최종 — 이웃 분야 관점이 우리 판에서 바꾸는 것 → 근거

| 이 관점에서 추가하는 권고 | 지지 출처 URL |
|---|---|
| 수신 지연뿐 아니라 명령 실행 지연, 실행 행동 이력, 지연 관측의 현재 belief 갱신을 분리 | https://arxiv.org/abs/2403.12309 ; https://openreview.net/pdf/744fcf663d9a7335f90ed1ec81d97b3661166e56.pdf |
| 다음 합법 분기까지 남은 선택권을 기준으로 확인 시점/대기/우회를 함께 선택 | https://proceedings.mlr.press/v238/zhou24c.html |
| 예측이 틀릴 때도 강건한 온라인 정책을 평가하고 사후 최선은 비교용으로만 사용 | https://arxiv.org/abs/2209.11100 ; https://arxiv.org/abs/2407.16491 |
| 실행된 접두부를 동결하고 새 통제 정보에 맞춰 rolling-horizon 재계획 | https://doi.org/10.1016/j.ins.2023.03.003 |
| 도착시간 개선을 도크·필수 부품·후속 생산 비용으로 연결해 판단 | https://doi.org/10.1016/j.jairtraman.2021.102021 ; https://doi.org/10.1287/mnsc.2020.3922 |
| 의료 생존분석처럼 수신 시점의 정보로 동적 hazard를 갱신하고 검열/포괄률을 별도 검증 | https://doi.org/10.3389/ffutr.2021.669015 ; https://doi.org/10.1080/15472450.2024.2315126 ; https://doi.org/10.1093/jrsssb/qkac004 |
| 한국/중국·미국 수치는 피처·시나리오 설계의 참고로만 사용, 최종 지속시간 그룹을 미래 입력으로 쓰지 않음 | https://doi.org/10.1049/itr2.70211 ; https://doi.org/10.3390/s24227225 ; https://doi.org/10.1177/03611981231185144 |
| 폭풍 episode의 공통 위험 및 지역 holdout을 시험하고 복구를 단일 평균으로 표현하지 않음 | https://doi.org/10.1109/ACCESS.2024.3509263 |
| 발생×수신 reporting triangle을 보존하고 as-of 재생과 최종 정정본의 차이를 별도 평가 | https://doi.org/10.12688/wellcomeopenres.25027.2 ; https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html |
| WZDx/CWZ 표준 버전별 계약 시험 및 피드 커버리지·수집 성공·사건 탐지의 분모를 구분 | https://www.transportation.gov/av/data/wzdx ; https://www.ite.org/technical-resources/standards/cwz/ ; https://data.transportation.gov/Roadways-and-Bridges/Work-Zone-Data-Feed-Registry/69qe-yiui |
| NOAA 기상 사건을 실제 도로 통제 또는 실시간 경보로 동일시하지 않고 별도 관측 원장으로 연결 | https://www.ncei.noaa.gov/access/storm-events-database/?id=1000232 (직접 접근 실패, not found) ; https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/ ; https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html |
| 지연·실행·복구 모형을 각각 반증하고 늦은 도착 꼬리 및 장부 후회로 승격 판정 | https://arxiv.org/abs/2403.12309 ; https://doi.org/10.3389/ffutr.2021.669015 ; https://doi.org/10.1287/mnsc.2020.3922 |

