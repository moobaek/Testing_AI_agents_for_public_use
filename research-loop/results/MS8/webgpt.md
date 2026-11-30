방식: 심층 리서치(6.2 Extra High)
질문 id: MS8

# [MS8] 유한 지평 절단에 흔들리지 않는 물류 정책 평가 설계

## 결론 요약

이 프로젝트에서 가장 중요한 사실은 **정책의 실제 효과와 “컷 시점의 회계 표현”이 분리되어 있다는 것**이다. 현재 원장(current ledger)은 컷 전에 닫힌 주문에만 지각 비용을 청구하므로, 정책이 주문을 “조금 덜 늦게 만들었지만 아직 닫지는 못한” 경우 그 개선을 거의 보지 못한다. 반면 누적 원장(accrued ledger)은 열린 주문의 현재까지 누적 지각을 반영해 이 문제를 줄이지만, 컷 이후 남은 처리시간 자체는 여전히 가격에 넣지 않는다. 사용자 실험의 2개 시드 드레인 결과는 이 차이가 실제로 중요하다는 강한 예비 증거다. 다만 “약 3배 과소평가”라는 표현은 현재 제공된 집계만으로 독립 재계산할 수 없고, 시드도 2개뿐이므로 아직 검증 결과가 아니라 **예비 관찰**로 취급해야 한다.

하루 안에 채택할 설계로는 **“공통 종료 정책(common-closing policy)을 사용한 그림자 드레인(shadow drain)으로 terminal-value surrogate를 보정한 뒤, CUT 본실험에서는 surrogate만 계산하는 방식”**을 권한다. 핵심은 정책 A와 B 각각의 컷 상태 \(S_H^A,S_H^B\)에 대해, 컷 이후에는 두 정책 모두 같은 단순 종료 정책 \(\pi_c\)를 적용하여 “남은 코호트를 끝까지 닫는 비용” \(V_c(S_H)\)을 정의하는 것이다. 이후 여러 드레인 표본으로 \(V_c(S_H)\)을 값싼 상태함수 \(\hat V(S_H)\)로 회귀해 두면 CUT 점수는

\[
J_{\mathrm{CUT+TV}}(\pi)
=
C_{0:H}(\pi)
+
\hat V(S_H^\pi)
\]

로 계산할 수 있다. 이때 누적 원장에 이미 들어간 열린 주문의 과거 지각분을 terminal value에 다시 넣으면 안 된다. terminal value는 **컷 이후 추가로 발생할 비용만** 예측해야 한다. 이 구조는 terminal value가 cost-to-go를 근사한다는 동적계획법의 해석과 정확히 맞는다. ([출처](https://pubsonline.informs.org/doi/10.1287/mnsc.35.6.675) · [출처](https://pubsonline.informs.org/doi/abs/10.1287/opre.2015.1425))

제가 하루짜리 판정 규칙으로 미리 등록할 패턴은 다음이다. 15개 짝 시드에서 backlog-value가 기준판보다 낮은 \(J_{\mathrm{CUT+TV}}\)를 **최소 12/15**, 평균 상대개선 **≥15%**, 그리고 A/B 어느 한쪽의 열린 작지·blocked work order·OTIF가 사전 판정 계약을 새로 위반하지 않으면 “효과가 컷 인공물일 가능성은 낮다”고 본다. 동시에 소수의 실제 드레인 검증 시드에서 \(J_{\mathrm{CUT+TV}}\)가 드레인 정책 순위를 **같은 방향으로 100% 맞추고**, 두 정책 간 차이의 크기를 대략 **±25% 이내**로 재현해야 한다. 이 숫자는 문헌의 정리가 아니라 **이 프로젝트를 위한 제안된 kill threshold**다.

## 무엇을 추정하는지 먼저 분리해야 한다

여기서는 서로 다른 네 개의 estimand가 섞이기 쉽다. 첫째는 “지금까지의 코호트를 각 정책이 끝까지 자기 방식대로 처리했을 때의 총비용”이다. 이는 policy-specific continuation,

\[
C_{0:H}^\pi + V_\pi(S_H^\pi)
\]

이다. 둘째는 “컷까지 각 정책을 쓰되, 컷 이후에는 모두 같은 종료 정책으로 닫을 때의 비용”인

\[
C_{0:H}^\pi + V_c(S_H^\pi)
\]

이다. 이것은 컷 시점에 어떤 상태를 남겼는지를 비교하는 **공통 terminal valuation**이다. 둘은 같은 질문이 아니다.

셋째는 주문이 계속 도착하는 시스템에서의 장기 평균비용

\[
g_\pi
=
\lim_{T\to\infty}
\frac{1}{T}
E_\pi[C(0,T)]
\]

이고, 넷째는 주/일/교대 등 달력 위상이 반복되는 경우의 **periodic steady-state 평균**이다. 주기적 도착 시스템에서는 단순한 “시간에 무관한 stationary distribution”이 아니라 달력 위상을 상태에 포함한 periodic steady state가 자연스러운 대상이다. 실제로 주기적 도착률을 갖는 queueing system에서는 위상별 주기 정상분포를 따로 정의하는 것이 표준적인 접근이다. ([출처](https://pubsonline.informs.org/doi/abs/10.1287/ijoc.2017.0766) · [출처](https://engagedscholarship.csuohio.edu/scimath_facpub/351/))

이 구분 때문에 “드레인-to-empty”와 “steady-state batch means”는 서로 대체재가 아니다. 전자는 **한 코호트의 끝까지 비용**을 측정하고, 후자는 **계속 도착하는 시스템의 단위시간 평균 성능**을 측정한다. 둘 다 필요하지만 질문이 다르다.

## 출처에서 확립된 이론과 이 프로젝트에 대한 해석

Terminal value를 쓰는 발상 자체는 정통 동적계획법이다. 유한 지평을 인위적으로 끊을 때 terminal state에 cost-to-go 근사치를 붙이면, 컷 이후를 무시하는 편향을 줄일 수 있다. 대규모 상태공간에서는 값함수를 시뮬레이션과 근사모형으로 추정하는 approximate dynamic programming이 이 문제를 다룬다. ([출처](https://pubsonline.informs.org/doi/10.1287/mnsc.35.6.675) · [출처](https://pubsonline.informs.org/doi/abs/10.1287/opre.2015.1425))

Steady-state simulation에서는 초기 transient가 큰 경우 단순 긴 run의 평균만으로는 신뢰구간이 잘못될 수 있으며, stationarity 진단과 충분한 run length가 중요하다. Heidelberger–Welch는 초기 transient가 강할 때 이를 검사하지 않으면 추정이 불안정해질 수 있음을 보여 주었다. ([출처](https://pubsonline.informs.org/doi/abs/10.1287/opre.31.6.1109?download=true&journalCode=opre)) Batch means는 정상 상태 평균과 그 불확실성을 추정하는 고전적 방법이며, batch가 충분히 길어져 상관이 약해질 때 정규근사와 신뢰구간이 정당화된다. ([출처](https://pubsonline.informs.org/doi/10.1287/ijoc.13.4.277.9737) · [출처](https://pubsonline.informs.org/doi/abs/10.1287/moor.19.2.494?journalCode=moor))

Regenerative simulation은 진짜 regeneration point가 존재하면 강력하다. 하지만 핵심 조건은 “그 시점 이후의 미래가 이전 과거와 독립이고 동일 분포로 다시 시작되는가”이다. 단순히 backlog가 0이거나 트럭이 모두 idle이라는 이유만으로 regeneration이라고 부르면 안 된다. 운전·휴게시간 clock, 운전자 상태, 공장 line 상태, 달력 위상, residual service/travel times, inventory 상태까지 포함한 **전체 Markov state**가 갱신되어야 한다. 문헌도 discrete-event model에서 실제 regenerative boundary를 찾는 것이 가장 어려운 문제 중 하나라고 지적한다. ([출처](https://web.stanford.edu/~glynn/papers/1993/GI93.html) · [출처](https://web.stanford.edu/~glynn/papers/2001/HendersonG01a.html))

Potential-based reward shaping도 제한적으로만 적용해야 한다. Ng, Harada, Russell의 정리는 할인 MDP에서 shaping term이

\[
F(s,a,s')=\gamma\Phi(s')-\Phi(s)
\]

형태이면 무한 지평 목적의 optimal-policy invariance를 보장한다. ([출처](https://people.eecs.berkeley.edu/~pabbeel/cs287-fa09/readings/NgHaradaRussell-shaping-ICML1999.pdf#page=1) · [출처](https://people.eecs.berkeley.edu/~pabbeel/cs287-fa09/readings/NgHaradaRussell-shaping-ICML1999.pdf#page=2)) 그러나 이를 “아무 finite CUT에서도 정책 순위가 무조건 보존된다”로 읽으면 틀린다. 유한 궤적에서는 shaping sum이 망원합으로 사라지지 않고 **terminal endpoint \(\Phi(S_H)\)** 를 남긴다. terminal potential을 동일하게 고정하거나 올바른 boundary condition을 적용하지 않으면 CUT 정책 순위가 바뀔 수 있다. 평균보상 문제에서도 bounded potential의 경계항은 \(T\)로 나누면 장기적으로 사라질 수 있지만, 짧은 판에서는 그대로 남는다. 따라서 이 프로젝트에서는 PBRS를 “평가 보정법”이라기보다 **terminal-value 계산을 회계적으로 일관되게 만드는 sanity check**로 쓰는 편이 안전하다. ([출처](https://people.eecs.berkeley.edu/~pabbeel/cs287-fa09/readings/NgHaradaRussell-shaping-ICML1999.pdf#page=1) · [출처](https://people.eecs.berkeley.edu/~pabbeel/cs287-fa09/readings/NgHaradaRussell-shaping-ICML1999.pdf#page=2))

Common random numbers는 두 정책 비교의 분산을 줄이는 고전적 방법이다. 동일한 외생 randomness를 대응시켜 두 시스템 차이의 변동성을 낮추는 방식이며, 시뮬레이션 효율 개선 문헌에서 정책 비교의 대표적 기법으로 다뤄진다. ([출처](https://web.stanford.edu/~glynn/papers/1994/G94c.html) · [출처](https://web.stanford.edu/~glynn/papers/1992/LEcuyerGirouxG92.html)) 다만 여기서는 dispatcher 결정이 달라지면서 이벤트 순서가 빠르게 갈라지므로, “RNG 호출 순서가 같은 것”이 아니라 **주문 ID·공급자·travel-leg·고장/수요 shock 같은 외생 사건 ID에 random draw를 고정**해야 공정한 counterfactual pairing이 된다. 이것은 이 프로젝트에 대한 제안이며 문헌 정리를 그대로 적용한 것은 아니다.

## 후보 설계의 우선순위

아래 순위는 **예상 이득 ÷ 첫 테스트 비용** 기준이며, 수치 예측과 kill criterion은 모두 사전등록용 가설이지 기존 증거가 아니다.

|순위|설계|한 문장 가설|예상 첫 테스트 비용|제안 예측|
|---|---|---|---|---|
|1|공통-closing terminal-value surrogate|CUT 상태의 “남은 코호트 비용”만 잘 가격하면 드레인 순위 대부분을 복원한다|매우 낮음~낮음|드레인 순위 90%+ 일치|
|2|동일 종료규칙 shadow drain|정책별 tail policy를 없애면 컷 상태 품질 자체를 직접 비교할 수 있다|낮음|기준판 대비 backlog-value 우위 20–35%|
|3|주기 위상 고정 paired batch-means|계속 도착 환경에서도 우위가 유지되면 코호트 특수성이 아니다|중간|장기평균 비용 10–25% 개선|
|4|외생-event counterfactual replay|정책 차이의 variance 대부분을 외생 noise에서 제거할 수 있다|중간|짝차이 표준오차 30–60% 감소|
|5|무작위 horizon debiasing|긴 tail의 편향을 드물게 긴 연장run으로 무편향화할 수 있다|중간~높음|고정 컷보다 tail bias 감소|
|6|진짜 regeneration estimator|전체 state renewal이 존재한다면 가장 깨끗한 장기평균 estimator가 된다|높음/불확실|regen cycle CV가 충분히 낮을 때만 승산|

### 공통-closing terminal-value surrogate

**가설.** backlog-value가 남기는 컷 상태는 기준판보다 “실제로 청산하기 쉬운 상태”이며, terminal cost-to-go를 붙이면 CUT에서도 드레인과 같은 순위가 나타난다.

**메커니즘.** 과거 비용과 미래 비용을 분리한다. 이미 accrued ledger에 포함된 컷 이전 지각은 그대로 두고, 모델은 \(H\) 이후에 새로 발생하는 비용만 예측한다. 후보 feature는 열린 작지별 잔여량, 현재 lateness, 필요 item 부족량, 각 plant별 shortage-weighted backlog, 트럭 위치·잔여 duty clock, A/B별 raw-material truck-wait, line 상태, stranded cargo, inventory cover, 공급자별 미회수량이다. terminal value는 이들로부터 공통 종료정책의 추가 비용을 예측한다.

**왜 여기서 특히 유망한가.** 현재 원장은 닫힌 주문만 보므로 backlog-value의 효과를 늦게 인식한다. accrued ledger는 열린 주문의 과거 lateness까지만 보므로 tail duration을 놓친다. 사용자 드레인 관찰은 바로 이 missing cost-to-go가 크다는 방향과 맞는다.

**가장 싼 테스트.** 이미 수행한 드레인 run에서 컷 시점 state snapshot과 컷 이후 추가 비용을 뽑아 선형/Huber/ridge 회귀 세 개만 교차검증한다. 시드 단위 leave-one-seed-out으로 순위 예측만 본다. 코드를 거의 안 건드리고 로그로 가능하다.

**수치 예측.** 추가 tail cost의 cross-validated \(R^2\)가 **0.6 이상**, 기준판–backlog-value의 드레인 차이 부호를 **≥90%** 맞출 것으로 예측한다.

**Kill.** \(R^2<0.3\), 또는 정책 차이 부호 일치율 <75%, 또는 feature에 policy ID를 넣었을 때만 성능이 올라가면 이 surrogate는 폐기한다. 마지막 조건은 estimator가 상태가 아니라 정책명 자체를 학습하는 누출을 막기 위한 것이다.

### 동일 종료규칙 shadow drain

**가설.** 정책이 컷 직전까지 만든 상태만 비교하고 싶다면, 이후의 행동을 동일한 closing policy로 강제하는 것이 가장 직접적인 terminal valuation이다.

**메커니즘.** 두 정책 모두 \(t=H\)까지 원래 정책으로 운행한 뒤, \(H\) 이후 신규 주문 release를 끄고 동일한 deterministic closing dispatcher \(\pi_c\)로 모든 released work를 닫는다. 이때 종료는 “open WO=0”만 보면 부족하다. undelivered cargo, released-but-not-started work, plant 내부 stock/line state 등 프로젝트의 비용상 책임이 남아 있지 않다는 조건을 정의해야 한다.

**왜 유망한가.** policy-specific drain은 “좋은 CUT state”와 “좋은 tail dispatcher”가 섞인다. common closing은 그 혼합을 제거한다. 특히 ALNS처럼 infeasible candidate가 존재하는 프로젝트에서는 tail policy 품질 차이가 큰 오염원이 될 수 있다.

**첫 테스트.** 이미 있는 drain-to-empty 스위치 뒤에 policy selector 한 줄만 추가해 두 정책의 \(H\) 이후 dispatcher를 baseline closing rule로 통일한다.

**수치 예측.** backlog-value의 평균 개선폭이 기존 accrued의 23%보다 크고, preliminary policy-specific drain의 25–38%와 같은 방향에 있을 것으로 예상한다. 숫자 가설 범위는 **20–35%**다.

**Kill.** 10개 이상 paired seed에서 우위가 60% 미만이거나, improvement가 policy-specific drain과 부호가 자주 다르면 “좋은 컷 상태” 가설은 버린다.

### 주기 위상 고정 paired batch-means

**가설.** 주문 release를 계속 반복해도 backlog-value의 우위가 유지된다면 효과는 한 코호트의 끝점 구조가 아니라 지속적인 congestion-management 개선이다.

**메커니즘.** 72시간 release pattern이 실제 반복 주기라면 이를 무한 반복하고, calendar phase를 상태에 포함한다. 주기적 queue는 “위상별 steady state”가 자연스러운 객체이므로, 매 batch를 동일 calendar phase에서 시작/끝나게 하면 weekday/shift mix 차이로 정책을 오염시키지 않는다. 주기 queue 문헌은 time-varying periodic arrivals에서도 asymptotic periodic distribution을 명시적으로 다룬다. ([출처](https://pubsonline.informs.org/doi/abs/10.1287/ijoc.2017.0766) · [출처](https://engagedscholarship.csuohio.edu/scimath_facpub/351/))

Warm-up 뒤 긴 run을 같은 길이의 phase-aligned batch로 나눠 단위시간 총비용, A/B line stoppage, tardiness accrual rate, 열린 주문 수, blocked order rate를 추정한다. Batch-means 신뢰구간은 batch들이 충분히 길어 상관이 약해져야 의미가 있다. ([출처](https://pubsonline.informs.org/doi/10.1287/ijoc.13.4.277.9737) · [출처](https://pubsonline.informs.org/doi/abs/10.1287/moor.19.2.494?journalCode=moor))

**왜 여기서 중요한가.** A를 구하고 B를 굶기는 value-density 규칙 사례는 총비용 하나만 안정돼 보여도 subsystem drift가 숨을 수 있음을 보여준다. 따라서 steady state에서는 총비용뿐 아니라 A/B backlog drift 자체가 stationary인지 봐야 한다.

**첫 테스트.** 기존 release generator를 “72시간 끝에서 stop”이 아니라 “phase modulo 8640”로 한 번 반복시키고, 먼저 10–20 cycle짜리 probe를 2개 seed에 돌린다.

**수치 예측.** 안정한 경우 warm-up 후 backlog slope의 절댓값이 cycle당 평균 release량의 **1% 미만**, backlog-value의 paired long-run mean cost가 baseline보다 **10–25% 낮음**을 예측한다.

**Kill.** 어느 정책이든 total backlog가 cycle마다 선형 증가하거나, A/B 한쪽의 open-order slope가 양의 값으로 지속되면 steady-state 평균을 보고하지 않는다. 그 경우 이는 “성능이 나쁨”보다 먼저 **해당 load에서 안정하지 않음**을 뜻한다.

### 외생-event counterfactual replay

**가설.** 동일 주문과 동일 외생 shock을 entity ID 단위로 고정하면 정책 차이 추정의 표준오차를 크게 줄일 수 있다.

**메커니즘.** CRN의 이점은 두 시스템 결과를 양의 상관으로 만들어 차이의 variance를 낮추는 데 있다. 문헌상 common random numbers는 stochastic systems 비교의 대표적 variance-reduction technique이다. ([출처](https://web.stanford.edu/~glynn/papers/1994/G94c.html) · [출처](https://web.stanford.edu/~glynn/papers/1992/LEcuyerGirouxG92.html))

하지만 “난수 스트림 번호를 공유”하는 수준은 decision divergence 이후 깨진다. 따라서 order \(i\)의 quantity shock, supplier \(j\)의 process time, road leg \(k\)의 travel shock처럼 **원인이 같은 외생 draw**를 key로 저장해야 한다. 정책이 어떤 순서로 이벤트를 호출하든 동일 key는 동일 draw를 받는다.

**왜 유망한가.** 현재 copy-on-write branch와 decision-diff가 있어도 globally coupled change는 일찍 갈라진다. 그러므로 replay는 trajectory 자체를 맞추려 하기보다 exogenous uncertainty identity를 맞추는 쪽이 더 타당하다.

**첫 테스트.** 이미 event log에 deterministic seed/key 정보가 있다면 재시뮬레이션 없이 “몇 %의 외생 사건이 실제로 동일 draw와 대응되었는가”를 검사한다.

**수치 예측.** 제대로 keying하면 paired difference의 표준오차가 독립 seed 대비 **30–60% 감소**할 것으로 가설을 둔다.

**Kill.** 표준오차 감소가 10% 미만이거나, policy가 외생 draw의 정의 자체를 바꾸는 endogenous selection을 많이 일으키면 우선순위를 낮춘다.

### 무작위 horizon debiasing

**가설.** 모든 판을 끝까지 drain하지 않고 소수 판만 확률적으로 아주 길게 연장하면 tail truncation bias를 통제할 수 있다.

**메커니즘.** Rhee–Glynn 계열 방법은 점점 정밀한 근사들의 차이를 random truncation으로 가중해 bias를 제거하는 아이디어를 제공한다. ([출처](https://web.stanford.edu/~glynn/papers/2015/RheeG15.html) · [출처](https://pubsonline.informs.org/doi/abs/10.1287/opre.2015.1404?journalCode=opre)) Infinite-horizon cumulative discounted cost에도 randomized unbiased estimator가 연구되어 있다. ([출처](https://www.sciencedirect.com/science/article/abs/pii/S0377221720303052) · [출처](https://www.sciencedirect.com/science/article/pii/S0377221720303052))

이 프로젝트에 그대로 이론을 가져오면 안 된다. 현재 목적은 discount가 없는 cohort drain 또는 long-run average이므로 추가 조건이 필요하다. 다만 “모든 seed를 긴 epilogue로 돌리지 말고 1,2,4,8일 extension의 incremental tail cost를 확률적으로 샘플링”하는 실험 설계는 가치가 있다.

**첫 테스트.** 과거 drain log에서 1일, 2일, 4일 extension별 incremental residual cost decay를 측정한다.

**수치 예측.** residual incremental cost가 extension doubling마다 **절반 이하**로 감소한다면 random-horizon estimator가 계산 효율상 이득을 줄 가능성이 있다.

**Kill.** tail increment가 heavy-tailed이거나 decay가 느려 estimated variance가 full drain보다 커지면 즉시 폐기한다.

### 진짜 regenerative estimator

**가설.** 전체 시스템 state가 반복적으로 동일 renewal state에 돌아간다면 regeneration cycle 단위 평균이 가장 깨끗한 steady-state estimator가 될 수 있다.

**메커니즘.** regenerative method는 cycle rewards와 cycle lengths로 long-run mean을 추정하고, 적절한 조건에서 CLT와 variance estimation이 성립한다. ([출처](https://web.stanford.edu/~glynn/papers/1993/GI93.html) · [출처](https://web.stanford.edu/~glynn/papers/2001/HendersonG01a.html))

**왜 여기서는 의심스러운가.** 29대 트럭의 위치와 duty clock, EU rest 상태, supplier/plant state, calendar phase, inventory가 모두 동시에 재생되어야 한다. “system empty”가 자주 있더라도 전체 상태는 대개 같지 않을 가능성이 높다. 문헌도 복잡한 DES에서 regeneration boundary 식별 자체가 어려운 문제라고 강조한다. ([출처](https://web.stanford.edu/~glynn/papers/2001/HendersonG01a.html))

**첫 테스트.** 로그에서 “open WO=0” 시점들을 모아 truck location, duty counters, line states, inventory, calendar phase가 실제로 반복되는지 hash 비교한다.

**수치 예측.** 완전 동일 full-state regeneration은 **거의 0회**일 가능성이 높다고 본다.

**Kill.** 20+ 장기 cycle 동안 usable regeneration이 5회 미만이면 실무 평가법으로 버리고 batch means로 간다.

## 하루 안에 채택할 프로토콜

권장안은 **공통-closing terminal-value 교정 프로토콜**이다. 이유는 새 steady-state 인프라를 완성하지 않아도 되고, 기존 CUT 실험과 drain 기능을 그대로 이용하며, 바로 현재의 핵심 불확실성—“CUT 원장이 true tail cost를 얼마나 잘 대표하느냐”—을 겨냥하기 때문이다.

첫 단계는 terminal target을 정확히 정의하는 것이다. 컷 \(H=24{,}780\)에서 이미 발생한 비용은 \(C_{0:H}\)로 고정하고, terminal target \(Y_H\)는 공통 closing policy로 \(H\) 이후 발생하는 **추가 비용만** 둔다.

\[
Y_H =
C_{H:\tau}^{\pi_c},
\]

여기서 \(\tau\)는 사전 정의된 “책임이 모두 소멸한 종료상태”다. 누적 지각 원장에 \(0:H\) 구간 lateness가 이미 들어 있으므로 \(Y_H\)에 그 구간을 다시 넣지 않는다. 이 한 줄이 double counting 방지의 핵심이다.

둘째, 오늘 가능한 최소 calibration set을 만든다. baseline과 backlog-value 각각에 대해 4–8개 paired seed만 공통 closing으로 drain한다. 기존 2개 policy-specific drain seed는 참고자료로 남기되 calibration target과 섞지 않는다. 공통 closing이 아니라 각 정책이 계속 dispatch한 결과는 \(V_\pi\)이고, 여기서 필요한 것은 \(V_c\)이기 때문이다.

셋째, feature는 복잡한 ML보다 해석 가능한 10–20개 상태량으로 제한한다. 특히 총 open order만 쓰지 말고 A/B를 분리한다. 최소한 `late-open cost mass`, `remaining quantity`, `missing-component weighted work`, `A open`, `B open`, `A/B raw-material truck wait`, `blocked WO`, `truck availability next 1h/4h`, `inventory cover`, `stranded cargo`, `EU duty/rest debt`를 넣는다. 이 설계는 value-density 규칙처럼 A를 살리고 B를 굶기는 상태를 terminal model이 놓치지 않게 한다.

넷째, terminal model은 ridge와 Huber 두 개만 돌리고 leave-one-seed-out으로 평가한다. 정책 ID는 feature에서 제외한다. 같은 physical state가 policy 이름에 따라 다른 값을 받으면 common terminal valuation이 아니기 때문이다.

다섯째, 15개 기존 CUT seed를 전부

\[
\widehat J_\pi
=
C_{0:H}^{\text{accrued},\pi}
+
\widehat V_c(S_H^\pi)
\]

로 다시 점수화한다. 여기서 \(C_{0:H}^{\text{accrued}}\)를 쓰는 이유는 closed/open 주문의 **이미 발생한** lateness를 모두 포함시키고, \(\widehat V_c\)는 오직 미래 증가분을 담당하게 하기 위해서다.

여섯째, 독립 판정용으로 calibration에 쓰지 않은 2–4개 seed를 실제 common-closing drain한다. 이것이 surrogate의 out-of-sample 검증이다. CRN은 정책별로 같은 exogenous seed를 유지하고, 가능하면 entity-key 방식으로 고정한다. CRN 자체는 stochastic comparison의 분산을 낮추는 잘 확립된 기법이다. ([출처](https://web.stanford.edu/~glynn/papers/1994/G94c.html) · [출처](https://web.stanford.edu/~glynn/papers/1992/LEcuyerGirouxG92.html))

“gain이 real”이라고 부를 패턴은 세 겹이어야 한다. CUT+terminal 점수에서 backlog-value가 대부분의 paired seed에서 이기고, 실제 common-closing drain에서도 같은 seed 쌍의 부호가 유지되며, A/B starvation·blocked work·OTIF 중 독립 guardrail이 악화되지 않아야 한다. 단순히 평균 총비용 하나만 낮아지는 것은 충분하지 않다.

반대로 **즉시 중단할 패턴**은 terminal model이 정책 간 순위를 잘못 맞추거나, improvement가 거의 전부 B의 backlog를 tail 밖으로 밀어서 생기거나, 새로운 blocked orders 또는 legal infeasibility가 생기는 경우다. 이 경우 “더 나은 terminal estimator”를 만들 문제가 아니라 정책 자체가 실제로 좋지 않을 가능성을 먼저 의심해야 한다.

## 계속 도착하는 주문으로의 본 검증

하루짜리 프로토콜 뒤 최종 검증은 **phase-aligned paired batch-means steady-state experiment**로 가는 것이 가장 타당하다. Regeneration은 full-state renewal을 확인한 경우에만 승격한다.

Release process가 72시간짜리 패턴을 갖는다면 이를 그대로 반복한다. 이 경우 시간 \(t \bmod 8640\)을 상태 일부로 보고 periodic steady state를 목표로 한다. Periodic queueing 문헌에서도 주기적 도착률에서는 위상에 따른 asymptotic periodic distribution을 다룬다. ([출처](https://pubsonline.informs.org/doi/abs/10.1287/ijoc.2017.0766) · [출처](https://engagedscholarship.csuohio.edu/scimath_facpub/351/))

초기 10–20 cycle에서 먼저 안정성을 본다. 총 backlog, A backlog, B backlog, unfinished quantity, duty/rest debt, inventory mass의 cycle-end 추세를 회귀해 drift를 확인한다. 어떤 정책이 backlog를 계속 쌓는다면 그 정책에는 finite steady-state average가 있다고 가정하면 안 된다. 초기 transient가 충분히 사라졌는지 확인하지 않은 짧은 run의 steady-state CI는 신뢰하기 어렵다는 점은 고전적 output-analysis 결과와도 일치한다. ([출처](https://pubsonline.informs.org/doi/abs/10.1287/opre.31.6.1109?download=true&journalCode=opre))

안정성이 확인된 뒤 동일 phase 길이, 예컨대 3일 또는 6일 단위 batch를 만든다. Batch size는 lag-1 correlation이 충분히 낮아질 때까지 늘리고, 정책 간에는 같은 exogenous seed stream을 쓴다. Batch-means의 이론은 batch size가 커질수록 batch means가 근사적으로 독립 정규형태에 접근한다는 데 기반한다. ([출처](https://pubsonline.informs.org/doi/10.1287/ijoc.13.4.277.9737) · [출처](https://pubsonline.informs.org/doi/abs/10.1287/moor.19.2.494?journalCode=moor))

최종 estimand는 “작지당 비용”보다 우선 **simulated time당 평균 총비용**을 두는 것을 권한다. 정책이 throughput을 바꿀 수 있기 때문에 completed-order denominator는 정책이 스스로 분모를 바꾸는 문제가 있다. 보조지표로 주문당 비용, OTIF, A/B stoppage rate, tardiness accrual rate, open-WO distribution을 함께 본다.

효과가 진짜라면 다음 패턴이 나와야 한다. 첫째, warm-up 이후 backlog drift가 두 정책 모두 0 근처다. 둘째, paired batch별 비용차가 특정 calendar phase에만 몰리지 않는다. 셋째, backlog-value의 평균 비용우위가 대다수 batch와 seed에서 같은 방향이다. 넷째, A와 B 중 하나의 backlog distribution이 지속적으로 오른쪽으로 이동하지 않는다. 다섯째, fleet 44에서도 개선이 유지되거나 커진다는 기존 예비 관찰과 방향이 모순되지 않는다. 이 마지막 항목은 “fleet과 rule이 보완재”라는 가설을 장기 도착 환경에서도 재검증하는 것이다.

제안 사전등록 수치는 장기 평균비용 **≥10% 개선**, 95% paired CI가 0 아래, A/B 각각 cycle-end backlog slope가 통계적으로 0과 양립, blocked-work 신규 악화 없음이다. 이는 문헌상의 보편 threshold가 아니라 이 프로젝트용 판단선이다.

## 최종 권고와 의사결정 기준

가장 먼저 할 일은 PBRS도, regeneration도, 복잡한 steady-state infrastructure도 아니다. **공통-closing tail cost를 terminal value로 학습하는 작은 실험**이 현재 가장 높은 정보/비용 비율을 갖는다. Dynamic-programming 관점에서 terminal cost-to-go를 붙이는 것은 정당한 구조이고, 이 프로젝트에서는 이미 drain 기능과 state snapshot이 있어 구현부담이 작다. ([출처](https://pubsonline.informs.org/doi/10.1287/mnsc.35.6.675) · [출처](https://pubsonline.informs.org/doi/abs/10.1287/opre.2015.1425))

그 다음 단계는 continuous arrivals를 반복해 **calendar-phase-aligned batch means**로 장기 평균비용을 측정하는 것이다. Batch means와 초기 transient 진단은 steady-state simulation의 확립된 도구이고, periodic arrivals는 phase를 상태에 포함해 다루는 것이 자연스럽다. ([출처](https://pubsonline.informs.org/doi/abs/10.1287/opre.31.6.1109?download=true&journalCode=opre) · [출처](https://pubsonline.informs.org/doi/10.1287/ijoc.13.4.277.9737) · [출처](https://pubsonline.informs.org/doi/abs/10.1287/ijoc.2017.0766)) Regeneration은 전체 상태 renewal이 실제로 관측될 때만 사용해야 한다. ([출처](https://web.stanford.edu/~glynn/papers/1993/GI93.html) · [출처](https://web.stanford.edu/~glynn/papers/2001/HendersonG01a.html))

Potential-based shaping은 이 평가 문제의 해결책으로 과장하면 안 된다. 올바른 조건에서 무한지평 optimal-policy invariance를 제공하지만, finite truncated trajectory에서는 terminal potential이 남으므로 CUT 순위 보존을 무조건 보장하지 않는다. ([출처](https://people.eecs.berkeley.edu/~pabbeel/cs287-fa09/readings/NgHaradaRussell-shaping-ICML1999.pdf#page=1) · [출처](https://people.eecs.berkeley.edu/~pabbeel/cs287-fa09/readings/NgHaradaRussell-shaping-ICML1999.pdf#page=2)) 오히려 이 프로젝트에서는 “terminal correction이 망원합 구조를 깨지 않는가”를 검사하는 수학적 도구로 쓰는 편이 적절하다.

최종적으로 “backlog-value gain이 진짜”라고 판정할 가장 설득력 있는 패턴은 **세 평가가 같은 방향을 가리키는 것**이다. 즉, CUT+terminal surrogate가 backlog-value 승리를 예측하고, out-of-sample common-closing drain이 이를 확인하며, continuous-arrival periodic steady-state의 paired batch means에서도 시간당 평균비용이 낮다. 여기에 A/B starvation, blocked work, OTIF, 법적 제약이 동시에 통과하면 finite-horizon artifact라는 설명은 상당히 약해진다. 반대로 이 세 층 중 두 번째나 세 번째에서 부호가 뒤집히면, 현재 accrued-ledger 승리는 tail-state valuation이 아니라 코호트 구조·calendar phase·불안정 backlog 중 하나에 의존했을 가능성이 크다.

## 출처 URL 목록

- <https://pubsonline.informs.org/doi/10.1287/mnsc.35.6.675>
- <https://pubsonline.informs.org/doi/abs/10.1287/opre.2015.1425>
- <https://pubsonline.informs.org/doi/abs/10.1287/ijoc.2017.0766>
- <https://engagedscholarship.csuohio.edu/scimath_facpub/351/>
- <https://pubsonline.informs.org/doi/abs/10.1287/opre.31.6.1109?download=true&journalCode=opre>
- <https://pubsonline.informs.org/doi/10.1287/ijoc.13.4.277.9737>
- <https://pubsonline.informs.org/doi/abs/10.1287/moor.19.2.494?journalCode=moor>
- <https://web.stanford.edu/~glynn/papers/1993/GI93.html>
- <https://web.stanford.edu/~glynn/papers/2001/HendersonG01a.html>
- <https://people.eecs.berkeley.edu/~pabbeel/cs287-fa09/readings/NgHaradaRussell-shaping-ICML1999.pdf#page=1>
- <https://people.eecs.berkeley.edu/~pabbeel/cs287-fa09/readings/NgHaradaRussell-shaping-ICML1999.pdf#page=2>
- <https://web.stanford.edu/~glynn/papers/1994/G94c.html>
- <https://web.stanford.edu/~glynn/papers/1992/LEcuyerGirouxG92.html>
- <https://web.stanford.edu/~glynn/papers/2015/RheeG15.html>
- <https://pubsonline.informs.org/doi/abs/10.1287/opre.2015.1404?journalCode=opre>
- <https://www.sciencedirect.com/science/article/abs/pii/S0377221720303052>
- <https://www.sciencedirect.com/science/article/pii/S0377221720303052>
