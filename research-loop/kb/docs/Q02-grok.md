---
id: Q02-grok
question_id: Q02
domain: logistics
source: grok
title: 판 전체를 다시 돌리지 않고 확인하기 — 체크포인트 · 분기 · 갈라지는 지점 찾기
origin: 가상 A박스 확인 경로(O3 · O3a) — 이미 있는 상태 저장/복원 · 결정 차이 갈래 틀을 물류 레버에 어디까지 쓸 수 있나
---
# Q02 · 그록 원문

- 질문: 판 전체를 다시 돌리지 않고 확인하기 — 체크포인트 · 분기 · 갈라지는 지점 찾기
- 그록 id: 20261128004836-m1l4
- 저장: 2026-11-28 10:13 KST

---

시뮬레이션 복제·차분 재실행·오프폴리시 평가의 표준 문헌을 찾아, 연 페이지에서 확인된 사실만 정리하겠습니다.핵심 논문의 정의·정확성 조건·속도 수치를 원문에서 확인합니다.정립된 방법은 “영향이 없는 부분은 공유하고, 갈라진 인과만 다시 계산하면 전체 재실행과 같은 결과”이다. 가속은 그 인과가 작을 때만 보고되어 있다. 비용·OTIF를 로그나 미분으로 대체하는 절차는 확인되지 않았다.

## (a) 클로닝, 차분 시뮬레이션, what-if 분기

**정립.** Hybinette & Fujimoto, Winter Simulation Conference, 1997. 병렬 이산사건 시뮬레이션을 decision point에서 복제한다. 버전마다 virtual logical process가 있고, 상태가 갈라지기 전에는 여러 virtual process가 하나의 physical logical process에 매핑된다. 복제는 결정이 닿는 physical process에만 새 physical process를 만든다. 보수적·낙관적 프로토콜 모두에 적용한다고 적혀 있다. 공유가 유효한 조건은 그 버전의 송수신이 원본과 같아 상태가 아직 갈라지지 않은 동안이다. 연 1997년 논문에는 속도 배수가 없다.

**정립.** Hanai, Suzumura, Theodoropoulos, Perumalla, SIGSIM-PADS, 2015. Exact-differential simulation은 바뀐 시나리오와 그 영향만 다시 처리하고, 결과는 전체 재실행과 같다. “exact”는 결과 동일, “differential”은 기준과 다른 사건과 그 인과만 재처리한다는 뜻이다. 기준 실행은 처리된 사건과 중간 상태를 저장한다. 반복 실행은 변경 시점부터 영향받은 사건만 재처리한다. WSC 2015 후속 논문은 이 저장을 낙관적 병렬 이산사건 시뮬레이션과 같이 두되, global virtual time으로 로그를 지우지 않는다고 적는다.

같은 도쿄 교통 실험에서 경과 시간은 전체 시뮬레이션 대비 평균 7.26배, 최악 2.26배 짧다 (PADS 2015, IBM Research 초록). WSC 2015가 인용한 도쿄만 사례는 교차로 161,364개, 3시간, 전체 798K 사건, exact-differential 평균 61K 사건, 최악 297K 사건이다. 교차로별 변경 161,364회를 192코어로 반복한다고 가정한 추정은 전체 반복 6788시간, 순차 exact-differential 2117시간, 태스크 병렬 exact-differential cloning 675시간이다. 675시간은 순차 방식의 31.9%, 전체 반복의 9.94%이다. 이 세 시간은 복제 오버헤드를 무시하고 매 반복이 평균 사례와 같다는 가정 아래의 추정이다.

WSC 2015의 what-if scenario filtering은 결과 영향이 작은 시나리오를 미리 버린다. 출력 사건 수가 임계(filter size)보다 작게 예측되면 제외한다. 교통 사례에서 임계가 최댓값의 1/10000이어도 45% 이상이 걸러졌다. 이유는 대부분 교차로를 지나는 차량이 적기 때문이다. 저자들은 필터가 모델에 강하게 의존하고 일반적으로는 어렵다고 적는다. 물류 원장에 대한 같은 규칙은 not found.

**not found.** Ferenci 등의 updateable simulation (PADS 2002) 원문. 정확성 조건과 속도 배수는 연 페이지에 없다. Hybinette & Fujimoto, ACM TOMACS, 2001의 항공관제 속도 배수도 연 페이지에 없다.

## (b) Time Warp 체크포인트

**정립.** Jefferson, “Virtual Time”, ACM Transactions on Programming Languages and Systems, 1985. 프로세스는 상태 큐, 입력 큐, 출력 큐(항메시지)를 둔다. 더 이른 시각의 메시지가 오면 그 시각 이전의 마지막 저장 상태를 복원하고, 그 시각 이후 보낸 메시지는 항메시지로 취소한다. 논문의 단순 가정은 사건마다 상태를 저장하는 것이다. 저장 주기는 줄일 수 있고, global virtual time보다 오래된 상태가 적어도 하나는 남아야 한다. Global virtual time은 모든 지역 가상시계와, 보냈으나 아직 처리되지 않은 메시지의 송신 시각의 최솟값이다. 그보다 오래된 메시지와, 그보다 오래된 상태 중 하나를 제외한 상태는 버려도 된다.

**정립된 상태 저장 분류** (Fujimoto, Time Warp state-saving 강의 자료. 논문이 아닌 강의 슬라이드).

- Copy state saving: 사건 전에 변경 가능한 상태 전부를 복사. 상태 벡터가 작을 때 실용적.
- Incremental state saving: 사건에서 실제로 바뀐 변수와 이전 값만 기록. 롤백은 로그를 역순으로 복원. 사건마다 대부분 변수가 안 바뀌면 copy보다 효율적이라고 적힘. 배수 not found.
- Infrequent state saving: 저장 시간과 메모리는 줄고, 롤백 비용은 커진다. 되돌린 뒤 재실행 중에는 메시지 송신을 끈다.

Rönngren, Liljenstam, Ayani, PADS, 1996은 incremental state saving을 연산자 오버로딩으로 투명하게 구현한다. 수정 전에 이전 값을 백업한다.

Quaglia, Parallel Computing 27(9), 2001의 mixed state saving은 sparse state saving과 incremental state saving을 한 프로토콜에 넣고, 복구는 forward와 backward를 함께 쓴다. 파라미터를 고르면 이전 방식들이 특수 경우가 된다. 속도 배수는 연 초록에 없다.

**not found.** Time Warp 문헌에서 이름으로 정의된 “copy-on-write” 상태 저장. 갈라지기 전까지 상태를 공유하는 대응물은 Hybinette의 virtual-to-physical 매핑이다.

## (c) 궤적 발산의 한계와 검출

**IPA. 정립된 비편향 조건.** Glasserman, Operations Research, 1991, “Structural Conditions for Perturbation Analysis Derivative Estimation”. 유한 시간 성능 L에 대해 IPA 추정 dL/dθ가 비편향일 조건은

E[dL/dθ] = dE[L]/dθ.

충분 조건은 유한 시간 성능이 미분 파라미터의 한 구간에서 거의 확실히 연속인 것이다. 같은 논문은 실제 대기 시스템의 대부분이 이 충분 조건을 만족하지 않는다고 적는다.

Wardi 등, Annual Reviews in Control 45, 2018은 Cao (1985)를 인용해, 파라미터 변화가 사건 순서를 바꾸면 표본 성능이 점프할 수 있고 그러면 기대값과 미분의 교환이 실패한다고 정리한다. Glasserman (1991)의 commuting condition을 비편향의 구조 조건으로 지칭한다. commuting condition의 술어 정의 자체는 연 페이지에 not found.

라인 정지(수요가 있는데 자재가 없어 배치를 못 여는 동안 매 틱 과금)와 지연(마감 시 한 번, 늦은 틱 수 × 수량 × 단가)이 IPA로 비편향이라는 결과는 not found. 위 조건에 따르면 사건 순서가 바뀌며 비용이 점프하면 IPA는 비편향이 아니다.

**CRN. 정립.** Glasserman & Yao, Management Science 38(6), 1992.

Var[f(X) − g(Y)] = Var[f(X)] + Var[g(Y)] − 2 Cov[f(X), g(Y)].

같은 난수은 공분산을 양수로 만들어 차이의 분산을 줄이려는 방법이다. 두 시스템을 모두 실행한다. 재실행을 생략하지 않는다. 분산 감소가 증명되는 범위는 제한적이라고 논문이 밝힌다. 보장은 사건 시각의 단조성·연속성에서 나오며, 상태 순서가 아니라 사건 시각에 조건을 둔다. 사건 순서 변경의 효과를 제한할 때 보장이 성립한다. 순서 변경이 크면 그 보장은 적용되지 않는다. 같은 시드로 짝을 지어 비교하는 현재 절차는 이 용도와 맞다.

**Trajectory splitting. 정립되었으나 용도가 다르다.** Glasserman, Heidelberger, Zajic, Shahabuddin, Winter Simulation Conference, 1996. 희귀 사건 확률용이다. 중첩 사건 A ⊃ A_k ⊃ … ⊃ A_1에 대해 I = P(A) = P_1…P_k. 경로가 임계에 가까워지면 사본을 만든다. 단순 베르누이 설정에서 추정량 I_k는 비편향, E[I_k] = P_1…P_k. 효율은 n_i가 1/P_i 근처일 때 2차 모멘트가 가능한 최적 속도로 줄어드는 경우로 정리된다. 두 정책 궤적의 발산을 한정하거나 검출하는 용도는 not found.

## (d) 서로게이트와 off-policy evaluation

**정립.** Jiang & Li, ICML, 2016 (arXiv:1511.03722). 행동 정책 π_0의 궤적으로 목표 정책 π_1의 가치를 추정한다.

ρ_t = π_1(a_t|s_t) / π_0(a_t|s_t), ρ_{1:t} = ∏_{t'=1}^{t} ρ_{t'}.

궤적 importance sampling: V_IS = ρ_{1:H} · Σ_{t=1}^{H} γ^{t-1} r_t.

단계별 재귀: V_step-IS^{0} = 0, V_step-IS^{H+1-t} = ρ_t (r_t + γ V_step-IS^{H-t}).

Doubly robust:

V_DR^{0} = 0,

V_DR^{H+1-t} = V̂(s_t) + ρ_t (r_t + γ V_DR^{H-t} − Q̂(s_t, a_t)).

정리 1: V_DR은 v^{π_1,H}의 비편향 추정이고, 분산은 오차 Δ = Q̂ − Q에 의존한다. Q̂ ≡ 0이면 step-IS와 같다. 비편향이려면 평가에 쓰는 표본과 π_1이 독립이고, 보상 추정 R̂도 그 표본과 독립이어야 한다. ρ를 데이터로 추정할 때 “doubly robust”는 보상 함수족 또는 성향 함수족 중 하나만 올바르면 점근적으로 비편향이라는 뜻이다.

실패 조건으로 논문이 적은 것: 회귀 모형은 함수 근사 오차를 데이터로 정량하기 어렵다. Importance sampling은 horizon이 길면 분산이 커 쓸모없어질 수 있다. 최악 경우 필요 데이터는 horizon에 지수적이다 (논문이 Li et al., 2015를 인용). Q̂가 정확해도 보상·전이 무작위성에서 오는 분산은 줄지 않는다. 전이 P̂를 참 P로 두면 생기는 편향은 ε V_max Σ_{t=1}^{H} γ^t 이하이다. ε = max ‖P̂(·|s,a) − P(·|s,a)‖_1.

**정립.** Dudík, Erhan, Langford, Li, Statistical Science, 2014 (DOI 10.1214/14-STS500). 문맥적 밴딧. Direct method는 보상 모형이 틀리면 편향이 크고, inverse propensity score (Horvitz & Thompson, 1952)는 과거 정책과 평가 정책이 다르면 분산이 크다. Doubly robust는 보상 모형 또는 과거 정책 모형 중 하나가 좋으면 가치 추정이 정확하다고 증명한다고 초록이 말한다. 일관성은 필수가 아니라고 적는다.

**정립.** Liu, Li, Tang, Zhou, NeurIPS, 2018. 궤적 가중치

w_{0:T} = ∏_{t=0}^{T} π(a_t|s_t) / π_0(a_t|s_t).

분산은 T에 대해 지수적으로 커질 수 있다. 무한 horizon에서는 importance sampling 추정량의 분산이 무한할 수 있다. 이를 curse of horizon이라 부른다. 그들의 대안은 궤적 전체가 아니라 정상 상태 방문 분포의 밀도비에 importance sampling을 적용한다. 밀도비 추정이 틀릴 때의 편향 크기는 이 페이지에 not found.

약 8.6일, 30초 스텝은 약 2.5×10^4 스텝이다 (8.6 × 86400 / 30). 이 길이는 위 논문들이 곱가중치가 실패한다고 적은 장기 horizon에 해당한다.

**not found.** 물류 또는 대기 시뮬레이터의 로그된 런만으로 정책 변경의 비용·OTIF를 추정하는 검증된 counterfactual 절차. 한 파라미터 변경을 메타모델만으로 원장과 같게 인증하는 결과도 not found.

## (e) 디지털 트윈에서 부분 재시뮬레이션으로 거르는 기준

**not found.** 제조·물류 디지털 트윈이 “이 파라미터는 부분 재시뮬레이션으로 걸러도 된다”를 정하는 표준.

**정립된 가장 가까운 방법.** Kleijnen, Bettonvil, Persson, 2006, Screening 서적 장. Sequential bifurcation으로 이산사건 시뮬레이션의 많은 인자 중 중요한 것을 고른다. Ericsson 스웨덴 공장의 공급망 이산사건 모델 3개, 인자 92개, 21개 수준 조합을 각 5반복. 가장 복잡한 모델에서 중요한 인자 11개로 줄였다. 주효과의 방향을 알고, 응답을 1차·2차 다항으로 둔다는 가정이 논의된다. 이것은 전체 시뮬레이션 관측이다. 부분 재시뮬레이션이 아니다.

WSC 2015의 필터는 교통에서 영향 사건이 거의 없는 시나리오를 버리며, 저자들이 모델 종속이고 일반적으로 어렵다고 적었다.

## 약 55개 레버에 적용할 분류

아래는 위 조건의 적용이다. 55개 레버에 대해 출판된 규칙은 아니다. 레버마다, 같은 시드에서 순서대로 적용한다.

1. **확정, 재실행 없음.** decision-diff가 구간 끝까지 결정 불일치 0건. 원장은 기준과 같다. 근거는 exact-differential의 결과 동일 조건과, 갈라지기 전 상태 공유이다.
2. **t\*에서 체크포인트 분기 후 인과만 재처리.** 첫 불일치 틱이 t\*이고, 변경이 특정 공정의 사건 추가·삭제 또는 그 공정의 사건 시각·목적지에 머문다. 공유 상태를 t\*까지 유지하고 갈라진 사건만 재처리하면 전체 재실행과 같다. 보고된 가속은 영향이 작을 때이며, 도쿄 교통은 평균 7.26배, 최악 2.26배, 재처리 사건은 평균 61K/798K, 최악 297K/798K이다. 라인 정지나 공장 간 자재처럼 영향이 일찍 전역으로 퍼지면 논문이 전제한 “작은 부분만 영향”이 깨진다. 그때는 이 분기를 멈추고 같은 시드로 전체를 다시 실행한다. “영향 비율이 얼마 이하이면 중단”이라는 일반 임계는 not found.
3. **원장 대체 금지.** IPA, importance sampling, doubly robust, 기준 로그만으로 맞춘 메타모델로 라인 정지·지연·OTIF를 대체하지 않는다. IPA는 순서 변경으로 비용이 점프하면 비편향이 아니고, importance sampling과 doubly robust는 이 horizon에서 분산이 지수적으로 커지는 실패 조건에 들어간다. 물류 시뮬레이터에서의 대체 성공 사례는 not found.
4. **2에서 떨어진 레버만 전체 paired 런으로 스크리닝.** 같은 난수로 두 정책을 모두 실행해 차이를 비교한다 (Glasserman & Yao). 그 런으로 sequential bifurcation을 적용해, 효과 방향을 아는 레버 가운데 소수만 남긴 뒤 정밀 비교한다 (Kleijnen, Bettonvil, Persson). 부분 재시뮬레이션 스크리닝이 아니다.

| 우리 경우 권고 | 근거 |
| --- | --- |
| 결정이 끝까지 같으면 원장 동일로 확정하고 재실행하지 않음 | Hanai et al., SIGSIM-PADS 2015. Hybinette & Fujimoto, WSC 1997 |
| 국소 인과만 t\*에서 분기 재처리. 전역으로 일찍 퍼지면 같은 시드로 전체 재실행 | 위 논문의 “작은 부분만 영향” 전제. 도쿄 평균 7.26배, 최악 2.26배 |
| IPA·importance sampling·doubly robust로 라인 정지, 지연, OTIF를 대체하지 않음 | Glasserman, Operations Research, 1991. Jiang & Li, ICML, 2016. Liu et al., NeurIPS, 2018 |
| 남은 레버는 같은 난수 paired 전체 런과 sequential bifurcation으로 소수만 정밀 비교 | Glasserman & Yao, Management Science, 1992. Kleijnen, Bettonvil, Persson, 2006 |

출처:
Cloning: A Novel Method for Interactive Parallel Simulation
https://www.informs-sim.org/wsc97papers/0444.PDF
Towards Large-Scale What-If Traffic Simulation with Exact-Differential Simulation
https://www.informs-sim.org/wsc15papers/064.pdf
Exact-differential large-scale traffic simulation
https://research.ibm.com/publications/exact-differential-large-scale-traffic-simulation
Virtual Time (Jefferson 1985, PDF)
https://masters.donntu.ru/2012/fknt/vorotnikova/library/virtual_time.pdf
Virtual time (ACM DL 시작 페이지)
https://dlnext.acm.org/doi/epdf/10.1145/3916.3988
Time Warp State Saving and Simultaneous Events (Fujimoto slides)
https://sigsim.acm.org/mskr/Courseware/Fujimoto/Slides/FujimotoSlides-14-TimeWarpStateSaving.pdf
Transparent Incremental State Saving in Time Warp Parallel Discrete Event Simulation
https://hal.science/hal-00691810v1/preview/PADS96.pdf
A checkpointing–recovery scheme for Time Warp parallel simulation
https://www.sciencedirect.com/science/article/abs/pii/S0167819101000813
A checkpointing-recovery scheme for Time Warp parallel simulation (IRIS)
https://iris.uniroma1.it/handle/11573/102974
Some Guidelines and Guarantees for Common Random Numbers
https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf
Structural Conditions for Perturbation Analysis Derivative Estimation
https://business.columbia.edu/sites/default/files-efs/pubfiles/4253/glasserman_structural_conditions.pdf
Perturbation analysis review (Wardi et al., Annual Reviews in Control, 2018)
https://people.bu.edu/cgc/Published/ARC2018_PA.pdf
Splitting for Rare Event Simulation: Analysis of Simple Cases
https://www.informs-sim.org/wsc96papers/040.pdf
Doubly Robust Off-policy Value Evaluation for Reinforcement Learning
https://arxiv.org/html/1511.03722v2
Doubly Robust Policy Evaluation and Optimization
https://arxiv.org/html/1503.02834
Breaking the Curse of Horizon: Infinite-Horizon Off-Policy Estimation
https://ar5iv.labs.arxiv.org/html/1810.12429
Screening for the Important Factors in Large Discrete-Event Simulation Models: Sequential Bifurcation and Its Applications
https://link.springer.com/chapter/10.1007/0-387-28014-6_13
