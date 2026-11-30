방식: 심층 리서치(6.2 Extra High)
질문 id: MS3

# 느린 Lookahead의 판단을 빠른 규칙의 가격으로 얻는 법: 저데이터 증류·선택적 오라클·인과적 캐시 전략

## 요약과 우선순위

이 문제에서 가장 유망한 방향은 “느린 lookahead를 통째로 신경망으로 복제”하는 것이 아니다. 내부 계측이 보여준 핵심은 **한 번의 잘못된 우선순위가 조립 A/B의 기아, 병목 부품의 상보성, 종료 시점의 미완료 작지까지 연쇄적으로 바꾼다**는 점이다. 따라서 목표는 oracle의 행동 일치율(action accuracy)이 아니라 **oracle과 다른 결정을 내렸을 때 발생하는 비용 차이, 즉 decision regret를 보존하는 것**이어야 한다.

기준판의 평균 accrued cost를 100, 느린 backlog-value oracle을 77이라고 두면 oracle의 개선폭은 23이다. 아래에서 “oracle gain 회수율”은

\[
R=(100-C_{\text{student}})/23
\]

으로 정의한다. 예를 들어 student cost 81.6이면 oracle 개선폭의 80%, 79.3이면 90%, 78.15이면 95%를 회수한 것이다. 이는 **내부 결과를 정규화한 분석용 척도**이며 문헌 결과가 아니다.

첫 실험 비용 순위를 만들기 위해 임시 비용 단위 FCU(first-test cost unit)를 `엔지니어 1일 + 느린 oracle 완전-run 10개당 1`로 정의한다. 이는 비용회계가 아니라 비교용 척도다. 기존 15개 paired seed에 후보별 oracle 점수까지 이미 저장되어 있다면 실제 비용은 더 내려간다.

| 순위 | 방법 | 첫 테스트 FCU 가정 | accrued oracle-gain 회수 예측* | 속도 목표* | 기대 gain / FCU | 판단 |
|---|---:|---:|---:|---:|---:|---|
| 1 | **regret-weighted distillation + 선택적 oracle(abstention)** | 1.5–2.5 | 75–90% | 빠른 규칙의 1.2–2.0× | 매우 높음 | 가장 먼저 |
| 2 | **빠른 점수 + oracle residual surrogate** | 1–2 | 70–85% | 1.1–1.7× | 매우 높음 | 거의 동시 |
| 3 | **인과적 상태 지문 + 예외 사전/근접 memoization** | 1–2 | 55–80% | 1.0–1.4× | 높음 | 가장 비정통적 저데이터 후보 |
| 4 | **공유-prefix·budgeted rollout·limited discrepancy** | 1–2 | 65–80% | 2–6× | 높음 | 학습 없이 즉시 가능 |
| 5 | **oracle에서 symbolic index 추출** | 2–4 | 45–70% | ≈빠른 규칙 | 중간 | 설명가능성용 강함 |
| 6 | **learned VFA / ADP** | 4–8 | 55–85% | 1–3× | 중간 이하 | 15–100 run에서는 2차 |
| 7 | 일반적인 full-state neural policy cloning | 4–8 | 40–80% | 빠름 | 낮음 | 첫 선택으로 비추천 |

\*모두 **본 프로젝트에 대한 사전 예측 가설**이지 문헌 수치가 아니다. 특히 blocked-order가 증가했던 seed가 있으므로 accrued cost만 좋아지는 모델은 통과로 간주하면 안 된다.

핵심 권고는 **“학생이 확실할 때만 학생을 믿고, 중요한 애매한 상태만 느린 oracle에 보낸다”**는 구조다. 이는 단순한 classifier보다 훨씬 이 문제에 잘 맞는다. 2025년 제조 dispatching 연구에서는 pairwise imitation은 정확하지만 느렸고, listwise ranking과 pairwise 단계를 조합한 3단계 방식이 pairwise-only보다 **20–25배 빠르면서 최고 dispatch accuracy를 유지**했다고 보고했다. 이는 “모든 후보를 정밀 비교하지 말고 싸게 거른 뒤 어려운 비교만 정밀하게 한다”는 설계를 직접 지지한다. 다만 그 논문의 지표는 귀사의 accrued logistics ledger가 아니므로 성능 수치를 그대로 이전하면 안 된다.  (출처: <https://www.sciencedirect.com/science/article/abs/pii/S0360835225004516>)  
DOI: https://doi.org/10.1016/j.cie.2025.111305

## 문헌이 실제로 말해 주는 것

### Elevator control이 주는 가장 중요한 교훈

Crites와 Barto의 고전 elevator group-control 연구는 연속시간에 가까운 discrete-event system, 불완전 관측, 여러 자원이 하나의 전역 목적을 공유하는 환경에서 신경망 기반 RL/ADP를 사용했다. 네 대의 elevator controller는 **60,000시간의 시뮬레이션을 학습**했고 당시 100-MIPS workstation에서 학습에 **4일**이 걸렸다. 즉 큰 계산을 offline으로 넘기고 실행 시에는 action-value approximation만 평가하는 구조였다.  (출처: <https://www.clear.rice.edu/comp540/papers/elev.pdf#page=1>)

성능은 단순 heuristic보다 좋았다. down-peak/down-only에서 가장 좋은 RL controller의 평균 대기시간은 14.7초, 비교 search-based ESA는 15.1초였고, up/down traffic에서는 RL 16.9초 대 FIM 17.9초였다. 두 배의 up traffic에서도 RL은 약 18.6–18.8초, FIM은 20.8초였다.  (출처: <https://www.clear.rice.edu/comp540/papers/elev.pdf>; <https://www.clear.rice.edu/comp540/papers/elev.pdf#page=1>) 다만 논문은 오늘날 의미의 **inference latency 대 search latency 배율을 보고하지 않았다**. 따라서 “RL이 몇 배 빠르다”는 수치를 이 논문에서 끌어내면 안 된다. 또한 학습된 controller가 훈련과 다른 traffic에서도 비교적 잘 일반화했지만, 실제 차량 logistics의 time-window·cargo feasibility와는 구조가 다르다.  (출처: <https://www.clear.rice.edu/comp540/papers/elev.pdf#page=1>)  
DOI: https://doi.org/10.1023/A:1007518724497

이 연구보다 더 직접적으로 귀사 문제와 연결되는 역사적 대목도 있다. 논문은 당시 elevator 산업에서 **비싼 search/receding-horizon controller가 매 event마다 재계획해 계산량이 크다**고 설명하는 한편, Mitsubishi 계열의 한 접근은 simulated annealing이 conventional controller와 다르게 판단하는 사례를 분석해 fuzzy rules로 옮겼다고 정리한다. 즉 “느린 optimizer의 discrepancy만 규칙으로 추출한다”는 발상은 적어도 elevator-control 역사에서도 나타난 패턴이다.  (출처: <https://www.clear.rice.edu/comp540/papers/elev.pdf#page=1>)

2026년의 elevator dispatch 연구도 imitation pretraining 뒤 PPO refinement를 쓰며, action의 영향이 실제로 끝나는 시점까지 reward를 정렬하는 “direct-effect interval”을 제안했다. 저자들은 imitation이 RL-from-scratch보다 sample efficiency를 높였고 여러 traffic pattern에서 benchmark rule보다 평균 및 긴 대기시간을 개선했다고 보고한다. 중요한 연결점은 **decision event 직후의 신호보다 action의 실제 효과가 실현된 구간을 학습 표적으로 삼아야 한다**는 것이다. 귀사의 경우 이는 트럭 출발 직후가 아니라 “그 운송이 막힘/조립 batch/후속 replenishment를 실제로 바꾼 구간”에 대응한다.  (출처: <https://doi.org/10.1145/3790252>)  
DOI: https://doi.org/10.1145/3790252

### Job-shop imitation과 rule discovery

Ingimundardottir와 Runarsson은 job-shop에서 MIP가 만든 선호 데이터를 imitation해 dispatch rule을 학습했다. 이 연구의 핵심은 단순 behavior cloning이 아니라 **post-decision state 간 preference learning**이며, 학습된 policy가 실제로 방문하는 상태 분포를 반영하도록 active imitation/DAgger 식으로 데이터를 갱신해야 한다고 강조한다. 또한 scheduling step별 데이터 불균형을 보정했다.  (출처: <https://econpapers.repec.org/article/sprjsched/v_3a21_3ay_3a2018_3ai_3a4_3ad_3a10.1007_5fs10951-017-0534-0.htm>; <https://iris.hi.is/en/publications/discovering-dispatching-rules-from-data-using-imitation-learning-/>)  
DOI: https://doi.org/10.1007/s10951-017-0534-0

이는 귀사에서 매우 중요하다. oracle trajectory에서 “oracle이 선택한 bundle”만 저장한 chosen-action-only 로그는 **2등 후보가 0.01만큼 나쁜지 10,000만큼 나쁜지 구분할 수 없다**. 그러므로 정책 증류용 핵심 데이터는 class label이 아니라 후보별 \(Q_{\text{oracle}}\), 최소한 top-k score gap 또는 one-step deviation regret여야 한다. 이 결론은 위 preference-learning 문헌과 DAgger의 distribution-shift 문제에서 직접 동기가 나온다. DAgger는 expert 상태만 복제하면 작은 오류가 누적되어 learner가 전혀 훈련받지 않은 상태로 이동할 수 있음을 다루기 위해 learner가 실제 방문하는 상태에 expert label을 추가한다.  (출처: <https://www.alphaxiv.org/te/abs/1011.0686>; <https://www.ieee-ras.org/ras-university/?ras_page=docs%2Fchap12_learning%2FLfD.html>)

최근 KAIST의 graph-based job-shop dispatcher도 imitation learning을 실시간 dispatcher에 사용하고, 학습 후에는 simulator 없이 dispatch를 수행할 수 있다고 보고한다. 최대 20 machines·300 jobs의 benchmark와 dynamic arrival/breakdown/stochastic processing-time 환경에서 평가됐다. 그러나 due-date 목적과 sequence-dependent constraint 등은 향후 과제로 명시되어 있으므로 귀사의 due/tardiness·법적 운전시간·다단 component complementarity에 바로 대응하는 증거는 아니다.  (출처: <https://pure.kaist.ac.kr/en/publications/graph-based-imitation-learning-for-real-time-job-shop-dispatcher-2/>)  
DOI: https://doi.org/10.1109/TASE.2024.3486919

일반적인 policy distillation에서도 teacher의 hard argmax만 복사하기보다 soft action values를 보존하는 것이 핵심이다. Rusu 등은 Atari에서 teacher DQN을 student로 증류하면서 **최대 15배 더 작은 네트워크를 성능 저하 없이** 만들었다고 보고했다. 이 수치는 게임 환경의 network-size compression이지 귀사 dispatch runtime 배율은 아니다. 그래도 “score gap을 버리지 말고 soft teacher information을 학습하라”는 원칙은 직접 관련이 있다.  (출처: <https://arxiv.org/abs/1511.06295>)  
URL: https://arxiv.org/abs/1511.06295

### Vehicle routing과 ADP/rollout

Secomandi의 stochastic-demand VRP rollout은 기존 a-priori policy를 base policy로 삼아 sequential one-step improvement를 수행했고, 초기 solution 품질에 따라 평균 **1–4% 개선**을 “reasonable computational effort”로 얻었다. 다만 논문 초록은 정확한 online milliseconds나 speedup ratio를 주지 않는다. 따라서 이것은 “짧은 rollout으로 base heuristic을 일관되게 개선할 수 있다”는 증거이지 귀사의 51분을 1분으로 줄일 수 있다는 직접 증거는 아니다.  (출처: <https://pubsonline.informs.org/doi/abs/10.1287/opre.49.5.796.10608?journalCode=opre>)  
DOI: https://doi.org/10.1287/opre.49.5.796.10608

Ulmer 등의 dynamic VRP 연구는 offline value-function approximation과 online rollout을 결합해 **full-detail online simulation과 coarse offline VFA 사이의 계산/품질 절충**을 노렸다. 저자들은 deterministic base rule을 사용한 VFA-rollout에 policy-improvement 성질을 제시하고, offline/online hybrid가 real-time 계산 부담을 낮추며 anticipatory quality를 높일 수 있음을 보였다. 공개 abstract에는 귀사의 비교에 직접 쓸 수 있는 per-decision speed ratio가 없으므로 이를 수치화해서 인용해서는 안 된다.  (출처: <https://doi.org/10.1007/s10100-018-0588-x?urlappend=%3Futm_source%3Dresearchgate.net%26utm_medium%3Darticle>; <https://pubsonline.informs.org/doi/abs/10.1287/trsc.2017.0767?journalCode=trsc>)  
DOI: https://doi.org/10.1287/trsc.2017.0767  
DOI: https://doi.org/10.1007/s10100-018-0588-x

Surrogate-assisted dynamic job-shop 연구에서는 simulation-based fitness evaluation을 surrogate로 pre-screening해 전체 계산비용을 **최대 70% 감소**시켰다. 이것은 online dispatcher 자체를 70% 빠르게 했다는 결과가 아니라 **candidate evaluation/search 단계의 simulation 비용**을 줄인 결과다. 귀사의 backlog-value candidate rollout surrogate에는 오히려 이 구분이 정확히 맞는다.  (출처: <https://www.sciencedirect.com/science/article/pii/S0957417422013550>)  
DOI: https://doi.org/10.1016/j.eswa.2022.118194

2026년 dynamic job-shop surrogate 연구는 여러 supervised model을 simulator 대체물로 비교하고 random forest가 simulation output 예측에서 \(R^2=0.91\)을 얻었다고 보고했다. 하지만 simulator 전체 output의 regression과 “최적 후보의 순서를 보존”하는 것은 다른 문제다. 귀사에서는 RMSE보다 **top-1 regret, pairwise inversion, high-gap mistake rate**가 훨씬 중요한 평가척도다.  (출처: <https://www.sciencedirect.com/science/article/pii/S2772662225001250>)  
DOI: https://doi.org/10.1016/j.dajour.2025.100669

## 여섯 가지 후보를 귀사 문제에 맞게 바꾸면

### Regret-weighted imitation / policy distillation

**가설.** 모든 oracle 결정을 동일하게 복제하지 않고, “잘못 고르면 비용 차이가 큰 후보쌍”에 학습 가중치를 집중하면 15–100개의 독립 run만으로도 oracle gain의 대부분을 회수할 수 있다.

메커니즘은 classification 대신 **pairwise 또는 listwise ranking**이다. 각 decision state \(s\)에서 feasible candidate \(a_i\)에 대해 oracle rollout score \(Q_o(s,a_i)\)를 저장하고, 후보 \(i,j\)의 loss weight를 \(|Q_o(s,a_i)-Q_o(s,a_j)|\) 또는 clipped/log 변환한 regret로 둔다. 즉 거의 동점인 후보를 틀리는 것은 거의 벌주지 않고, A/B 기아를 갈라 놓는 큰-gap mistake는 강하게 벌준다. Job-shop imitation에서 preference-learning과 distribution-aware data collection이 효과적이라는 선행 근거가 있고, manufacturing dispatch imitation에서 pairwise/listwise hybrid가 speed-accuracy tradeoff를 크게 개선한 사례가 있다.  (출처: <https://econpapers.repec.org/article/sprjsched/v_3a21_3ay_3a2018_3ai_3a4_3ad_3a10.1007_5fs10951-017-0534-0.htm>; <https://iris.hi.is/en/publications/discovering-dispatching-rules-from-data-using-imitation-learning-/>; <https://www.sciencedirect.com/science/article/abs/pii/S0360835225004516>)

이 설정이 특히 맞는 이유는 due-date tie-break가 15/15에서 악화된 사실 때문이다. 즉 “동점처럼 보이는 것”을 due date로 강제 정렬하는 것보다 **oracle 자신이 보인 score gap을 보존**하는 편이 낫다. 또 A/B starvation 사례는 action class accuracy가 95%여도 나머지 5%가 모두 B starvation 결정이면 실패할 수 있음을 뜻한다.

가장 싼 첫 테스트는 새 simulator training이 아니다. 기존 oracle run에서 후보별 score가 남아 있다면 상태당 top 3–5 후보만 뽑아 logistic regression, LightGBM류 또는 작은 MLP를 **run 단위 split**으로 학습하고, top-1 accuracy 외에 weighted regret를 측정한다. 후보별 oracle score가 저장되지 않았다면 3–5 paired seed만 재실행해 top-k 점수만 계측한다.

**수치 예측 가설:** 15–30 oracle runs에서 accrued index 81–84, 즉 oracle gain의 70–83% 회수; 50–100 runs면 79.5–82, 즉 약 78–89% 회수. 추론비는 fast baseline의 1.1–1.5배를 목표로 한다. **Kill criterion:** held-out seed에서 weighted regret가 fast baseline 대비 50% 이상 줄지 않거나, closed-loop accrued cost가 85를 넘거나, blocked work order가 baseline 대비 새로 생기면 폐기한다.

### Selective oracle: 학생이 모르겠을 때만 느리게 생각하기

**가설.** oracle gain의 대부분은 전체 decision의 작은 부분에서 발생하므로, student가 확신하는 85–95%는 즉시 처리하고 나머지만 원래 backlog-value rollout으로 보내면 거의 oracle 수준을 낮은 평균 비용으로 얻을 수 있다.

student는 각 상태에서 top-1/top-2 predicted regret gap, ensemble disagreement, conformal uncertainty 같은 위험도를 낸다. 위험도가 낮으면 student action, 높으면 oracle action을 쓴다. 이것은 2025 job-dispatching의 빠른 listwise stage와 느린 pairwise stage를 조합한 구조와 유사한 계산 원리다. 해당 연구에서는 3-stage 방식이 pairwise-only 대비 20–25배 빨랐으면서 최선의 dispatch accuracy를 유지했다.  (출처: <https://www.sciencedirect.com/science/article/abs/pii/S0360835225004516>)

귀사에서 이 방식이 특히 강한 이유는 **oracle을 완전히 없앨 필요가 없기 때문**이다. backlog-value가 4–51분/run이고 fast run이 약 1분이면, oracle을 decision의 5%만 호출해도 단순 비례가 성립하는 범위에서는 평균 계산량이 크게 떨어질 여지가 있다. 다만 rollout 비용이 state마다 심하게 다를 수 있으므로 실제 runtime은 반드시 p50/p95/p99로 계측해야 한다.

첫 테스트는 학습조차 필요 없다. 기존 fast score와 oracle score가 모두 있는 decision에서 `|best oracle – second oracle|`, fast/oracle disagreement, candidate 수, A/B backlog imbalance를 조합해 “oracle을 호출할 가치가 큰 decision”의 oracle gain concentration curve를 그린다. 예를 들어 가장 위험한 10% decision만 oracle choice로 바꿀 때 offline decision-regret의 몇 %가 사라지는지 계산한다.

**수치 예측 가설:** oracle 호출률 5–15%에서 accrued index 79–82.5, 즉 gain 76–91% 회수; 전체 run wall-clock p50 1.5–4분, p95 3–10분을 1차 목표로 잡는다. **Kill criterion:** oracle 호출률 20% 아래에서 weighted regret의 70%를 제거하지 못하거나, closed-loop에서 cost 83 이하를 못 얻으면 최우선 전략에서 내린다.

### Learned value function / ADP

**가설.** lookahead의 “후속 trip으로 생길 미래 backlog cost”를 직접 value function \(V(s')\)로 근사하면 매 candidate마다 전체 rollout을 하지 않고 `즉시비용 + V(post-decision state)`로 평가할 수 있다.

이것은 elevator RL의 action-value approximation과 dynamic VRP의 offline VFA + online rollout 구조에 가장 가깝다. Crites–Barto는 큰 학습비용을 offline으로 치르고 runtime에는 learned values를 사용했고, Ulmer 등은 VFA와 rollout을 결합해 계산/anticipation 절충을 만들었다.  (출처: <https://www.clear.rice.edu/comp540/papers/elev.pdf#page=1>; <https://doi.org/10.1007/s10100-018-0588-x?urlappend=%3Futm_source%3Dresearchgate.net%26utm_medium%3Darticle>; <https://pubsonline.informs.org/doi/abs/10.1287/trsc.2017.0767?journalCode=trsc>)

하지만 이 프로젝트에서 **처음부터 full-state VFA를 학습하는 것은 1순위가 아니다**. 15–100 runs는 독립 trajectory 수로는 작고, 한 run 안의 수천 decision은 강하게 상관되어 있다. 특히 global coupling 때문에 early policy deviation 후에는 state distribution이 빨리 달라진다. Job-shop imitation 문헌이 강조하듯 learner-induced distribution을 보지 않은 offline 모델은 deployment 상태에서 깨질 수 있다.  (출처: <https://econpapers.repec.org/article/sprjsched/v_3a21_3ay_3a2018_3ai_3a4_3ad_3a10.1007_5fs10951-017-0534-0.htm>; <https://iris.hi.is/en/publications/discovering-dispatching-rules-from-data-using-imitation-learning-/>; <https://www.alphaxiv.org/te/abs/1011.0686>; <https://www.ieee-ras.org/ras-university/?ras_page=docs%2Fchap12_learning%2FLfD.html>)

따라서 가장 싼 테스트는 \(V(s)\) 전체가 아니라 **oracle rollout의 잔여 비용 residual**만 학습하는 것이다. post-decision feature에는 최소한 plant별 “다음 batch를 막는 부족 component 집합”, 각 부족분의 earliest feasible arrival, truck availability/rest-clock histogram, A/B open-order pressure, horizon remainder를 넣는다.

**수치 예측 가설:** 15 runs에서는 accrued 84–88, 50–100 runs에서는 81–85; 즉 초기에는 distillation보다 낮지만 데이터가 늘면 따라잡을 수 있다. **Kill criterion:** run-held-out value ranking의 Kendall/Spearman 자체보다 실제 top-action regret가 fast baseline 대비 40% 이상 감소하지 않거나, learner roll-in 5 seed에서 error가 두 배 이상 증가하면 중단한다.

### Rollout-cost surrogate / fast-score residual

**가설.** oracle의 절대 총비용을 예측하지 말고 **fast score가 틀리는 양만 예측**하면 훨씬 적은 데이터로 충분하다.

구체적으로

\[
\hat Q(s,a)=Q_{\text{fast}}(s,a)+\hat r(s,a)
\]

로 놓고 \(r=Q_{\text{oracle}}-Q_{\text{fast}}\)만 학습한다. 이것은 control variate와 같은 생각이다. fast baseline이 이미 대부분의 흔한 상태에서 합리적인 ordering을 제공한다면 ML은 “상보성”, “후속 assembly가 열리는 시점”, “A/B starvation”, “운전시간의 국소 shadow cost” 같은 baseline의 systematic miss만 배운다.

Surrogate-assisted scheduling 문헌은 expensive simulation evaluation을 대체하거나 pre-screening하는 것이 가능하고, 특정 연구에서는 search 계산비용을 최대 70% 줄였다. 하지만 그 수치는 candidate rollout의 online latency가 아니라 evolutionary fitness evaluation 비용 감소다.  (출처: <https://www.sciencedirect.com/science/article/pii/S0957417422013550>)

가장 싼 테스트는 5–15 oracle runs의 candidate table에 대해 linear/GAM, small gradient-boosted tree, shallow neural net을 비교하는 것이다. 목적함수는 MSE가 아니라 `pairwise regret-weighted logistic loss`로 둔다.

**수치 예측 가설:** accrued 81–84, gain 70–83% 회수, fast 대비 latency 1.1–1.7배. 특히 데이터가 15 runs뿐일 때 full VFA보다 낫다고 예상한다. **Kill criterion:** residual model이 raw oracle-Q regression보다 held-out weighted regret에서 개선이 없거나, A/B starvation-related decisions의 error rate가 20% 이상이면 폐기한다.

### Memoization / state similarity

**가설.** 정확히 같은 simulator state는 거의 반복되지 않지만, oracle의 판단에 필요한 **인과적으로 압축된 상태**는 반복된다.

일반 hash로 `(stocks, trucks, orders, clocks...)`를 저장하면 cache hit가 거의 없을 가능성이 높다. 대신 state key를 “결정에 실제 영향을 주는 병목 구조”로 만든다. 예를 들면 `다음 assembly batch별 missing-component mask`, `각 missing component까지의 최소 ETA bucket`, `A/B pressure ratio`, `idle/soon-free truck count`, `legal-driving-time buckets`, `remaining horizon bucket`이다. 이 key가 같거나 가까우면 과거 oracle의 top candidate ordering 또는 correction vector를 재사용한다.

이는 ADP의 state aggregation과 같은 일반 원리를 쓰지만, Ulmer 계열 연구가 지적하듯 VFA의 aggregation은 full state detail을 잃는 tradeoff가 있다. 따라서 cache에는 단순 nearest-neighbor action이 아니라 **confidence와 exception condition**을 같이 저장해야 한다.  (출처: <https://doi.org/10.1007/s10100-018-0588-x?urlappend=%3Futm_source%3Dresearchgate.net%26utm_medium%3Darticle>; <https://pubsonline.informs.org/doi/pdf/10.1287/trsc.2017.0767>)

첫 테스트는 완전히 로그 기반이다. oracle log 상태를 압축 key로 바꾸고 leave-one-run-out nearest-neighbor retrieval을 했을 때 top action과 weighted regret가 얼마나 재현되는지만 본다.

**수치 예측 가설:** 15 runs에서도 exact/near cache coverage 25–50%, covered subset에서 oracle decision-regret 80–95% 제거, 전체 accrued 83–87. **Kill criterion:** 다른 seed에서 useful hit rate가 20% 미만이거나, “hit” 상태의 95th-percentile regret가 fast baseline보다 나쁘면 버린다.

### Budgeted rollout / limited discrepancy / prefix sharing

**가설.** 모든 후보를 끝까지 rollout하는 대신 “fast policy가 가장 틀릴 가능성이 높은 몇 후보와 몇 단계”에만 계산을 쓰면 학습 없이 oracle gain 상당 부분을 유지할 수 있다.

방법은 세 가지를 합치는 것이 좋다. 첫째 fast score 상위 \(k\)개만 full oracle 평가한다. 둘째 follow-on trip tree에서 fast baseline에서 벗어나는 횟수를 1–2회로 제한한다. 셋째 candidate rollout들이 공통으로 지나가는 future simulation prefix/suffix를 공유하거나 state save/restore로 재사용한다. Rollout은 base heuristic을 one-step 또는 제한된 lookahead로 개선하는 전통적 ADP 방법이며, stochastic VRP에서도 base policy 대비 개선이 보고되었다.  (출처: <https://pubsonline.informs.org/doi/abs/10.1287/opre.49.5.796.10608?journalCode=opre>; <https://asu.elsevierpure.com/en/publications/rollout-algorithms-an-overview/>)

귀사는 이미 save/restore와 copy-on-write branch가 있으므로 이 방법은 ML보다 구현 리스크가 낮다. 다만 global coupling 때문에 긴 horizon suffix의 재사용은 위험하다. 따라서 캐시 가능한 것은 “공통 prefix가 정확히 동일한 동안”에 한정해야 한다.

가장 싼 테스트는 단일 switch다. `top-k = 2,3,5`와 rollout depth/horizon 25%, 50%를 기존 15 paired seeds에서 돌린다. 별도 training data가 필요 없다.

**수치 예측 가설:** top-3 + 30–50% lookahead에서 accrued 82–85, oracle gain 65–78% 회수, runtime 2–6분/run. **Kill criterion:** 5 seed pilot에서 runtime 6분 이상이면서 accrued 85 아래로 못 내려가거나, top-k pruning 때문에 oracle-best가 후보군에서 빠지는 decision이 weighted 기준 10%를 넘으면 중단한다.

### Symbolic rule extraction

**가설.** oracle의 판단을 인간이 읽을 수 있는 10–20항짜리 priority index로 근사할 수 있지만, “전체 oracle”이 아니라 **oracle과 fast baseline이 불일치하는 영역**만 규칙으로 설명해야 한다.

Genetic programming으로 dispatching rule을 자동 생성하는 job-shop 연구들은 simple rule보다 composite symbolic rules가 강할 수 있음을 오래 전부터 보여줬고, 최근 연구들은 feature selection을 결합해 해석 가능한 rule을 만들었다. 예를 들어 energy-aware dynamic job-shop 연구는 제안 GP가 다른 GP 기반 best rule들보다 여러 목적에서 평균 약 11.6–15.4% 개선됐다고 보고했다. 이는 oracle distillation 성능 수치가 아니라 symbolic dispatch-rule search 자체의 가능성을 보여주는 결과다.  (출처: <https://pubmed.ncbi.nlm.nih.gov/37236998/>; <https://www.sciencedirect.com/science/article/pii/S0360835207002008>)  
DOI: https://doi.org/10.1016/j.cie.2007.08.008  
URL: https://www.nature.com/articles/s41598-023-34951-w

귀사에서 후보 formula는 due date를 넣더라도 단독 항으로 강하게 쓰면 안 된다. 오히려 `missing assembly complement count`, `time-to-unblock`, `B/A starvation pressure`, `truck-time legality margin`, `open-order accrued slope`, `horizon censoring risk`의 비선형 조합이 유력하다.

가장 싼 테스트는 symbolic regression으로 oracle residual ranking을 fit하고 complexity penalty를 거는 것이다. 식을 12–20 nodes 정도로 제한해 사람이 inspection할 수 있게 한다.

**수치 예측 가설:** accrued 85–90, oracle gain 43–65% 회수, 실행시간은 사실상 baseline과 동일. **Kill criterion:** 10–15항 이하 식에서 gain 회수 50% 미만이거나 A/B end-open imbalance가 baseline보다 악화되면 “운영 정책”이 아니라 “oracle 설명 도구”로만 남긴다.

## 가장 비정통적인 저데이터 제안: 인과적 병목 지문 + 압축된 oracle 예외 사전

제가 15–100 logged runs라는 제약 아래 가장 먼저 moonshot으로 시험할 것은 큰 neural network가 아니라 **“causal bottleneck fingerprint + exception dictionary”**다.

핵심 가설은 이렇다. 귀사의 느린 oracle이 비싼 이유는 전체 미래를 계산하기 때문이지만, 실제로 fast rule과 다르게 행동해야 하는 이유는 소수의 구조적 사건으로 압축될 가능성이 높다. 예컨대 “A의 다음 batch는 이미 4/5 component가 있고 마지막 하나가 이 trip이면 열리지만 B에는 같은 트럭 class가 2시간 안에 없어진다”, “이 lot은 직접 value가 낮지만 두 단계 뒤 높은 stoppage slope를 제거한다”, “overdue order는 사실상 회복 불가능하고 다른 chain의 marginal rescue value가 더 크다” 같은 패턴이다.

이를 graph/hypergraph 관점으로 표현한다. 조립 batch를 hyperedge, 필요한 component를 incident node, 현재 stock과 inbound trip을 supply edge로 두고, 각 후보 delivery가 **어느 hyperedge를 언제 완성시키는지** 계산한다. 여기에 truck availability/legal-rest node를 붙인다. 그리고 oracle-versus-fast discrepancy가 발생한 상태만 사전에 저장한다. 저장 항목은 전체 simulator state가 아니라 다음과 같은 작은 서명이다: bottleneck hyperedge depth, missing-count vector, earliest completion delta, A/B normalized starvation pressure, candidate’s marginal completion count, truck scarcity bucket, horizon bucket, oracle-fast score difference.

새 decision에서는 먼저 fast rule을 실행한다. 지문이 과거 “oracle correction” cluster와 충분히 가까울 때만 correction rule을 적용하고, confidence가 낮으면 fast rule 또는 selective oracle로 되돌아간다. 즉 **oracle 전체를 학습하지 않고 oracle의 예외만 학습한다.**

이 접근은 몇 가지 이유로 low-data에 강할 수 있다. 데이터 대부분을 차지하는 “oracle과 fast가 같은 쉬운 상태”를 모델링할 필요가 없고, plant/component identity 대신 causal role로 canonicalize하면 서로 다른 시드에서 같은 구조를 공유할 수 있으며, A/B starvation 같이 드문 catastrophic event를 별도 prototype으로 보존할 수 있다. 이는 ADP의 state aggregation과 imitation의 discrepancy learning을 결합한 형태지만, 제가 제안하는 특정 hypergraph fingerprint와 exception dictionary 조합은 **문헌에서 이 자동차 inbound 문제에 검증된 결과가 아니라 명백한 추측/설계 제안**이다.

가장 싼 테스트는 simulator를 한 번도 새로 돌리지 않아도 된다. 기존 로그에서 oracle과 fast가 선택을 달리한 decision을 추출해 원인을 위 feature로 재표현하고, leave-one-seed-out 1-NN 또는 작은 decision tree가 oracle correction direction을 얼마나 복원하는지 본다. 다만 oracle 후보별 점수가 없는 chosen-action-only 로그라면 이 실험은 “action match”밖에 못 보고 regret를 계산할 수 없으므로, 최소 3–5 seed에 top-k candidate oracle score를 추가 계측해야 한다.

**수치 예측 가설:** 전체 decision 중 oracle/fast meaningful-disagreement가 5–20%이고, 그중 50–70%가 20–50개의 prototype으로 압축된다면 accrued cost 81.5–85, 즉 oracle gain 65–80% 회수 가능성이 있다고 본다. runtime은 baseline의 1.05–1.3배가 목표다. **Kill criterion:** held-out run에서 prototype coverage가 30% 미만이거나, matched prototype의 high-regret error가 10%를 넘거나, 50개 prototype을 넘겨도 weighted regret의 절반을 설명하지 못하면 버린다.

이 아이디어의 더 과감한 변형은 **“counterfactual adjoint”**다. simulator를 전부 재실행하지 않고 한 delivery의 지연이 downstream batch-start와 accrued tardiness slope에 미치는 민감도를 backward dependency graph로 전파한다. continuous physics의 adjoint처럼 정확한 미분은 아니지만, discrete event의 piecewise causal chain에서 “이 delivery가 1 tick 늦을 때 어떤 ledger slope가 활성화되는가”를 로그에서 역추적한다. 그렇게 만든 sensitivity를 fast score에 correction term으로 붙인다. 이는 현재 프로젝트의 “거꾸로 그래프” 철학과도 맞는다. 다만 discontinuity와 truck competition 때문에 global derivative는 존재하지 않을 수 있어, 처음에는 **local one-event sensitivity**로만 써야 한다.

## 실험 설계와 로그 계약

이 연구에서 가장 큰 통계적 함정은 “15 runs × 수천 decision = 수만 training samples”라고 생각하는 것이다. 실제 독립 표본의 단위는 훨씬 15 runs에 가깝고, 같은 run 내 decision들은 강하게 serially correlated하다. 그러므로 random decision split을 하면 seed leakage가 발생해 성능이 심하게 부풀 수 있다. Imitation literature가 지적하는 learner-induced distribution shift까지 고려하면 반드시 **run/seed 단위 held-out + closed-loop replay**가 필요하다.  (출처: <https://econpapers.repec.org/article/sprjsched/v_3a21_3ay_3a2018_3ai_3a4_3ad_3a10.1007_5fs10951-017-0534-0.htm>; <https://iris.hi.is/en/publications/discovering-dispatching-rules-from-data-using-imitation-learning-/>; <https://www.alphaxiv.org/te/abs/1011.0686>; <https://www.ieee-ras.org/ras-university/?ras_page=docs%2Fchap12_learning%2FLfD.html>)

향후 oracle 계측은 최소한 decision마다 다음을 남기는 것이 좋다: state-id와 seed/run-id, decision tick, free truck과 legal-driving/rest state, 모든 feasible candidate bundle의 canonical ID, fast score, oracle score 또는 top-k oracle score, oracle rollout depth와 계산시간, immediate ledger delta, predicted downstream backlog/tardiness components, 선택 action, top-1/top-2 score gap, A/B별 raw-material wait summary, next-batch missing-component mask/count, open orders와 accrued lateness slope, end-horizon distance, blocked-work marker. 후보가 infeasible이면 **모델이 배우기 전에 action set에서 제거**하고 infeasibility reason을 기록해야 한다. 현재 ALNS가 time window/undelivered cargo 때문에 candidate를 한 번도 선택하지 못하는 문제를 학습 scorer에게 넘기면 scorer가 feasibility까지 암묵적으로 배워야 하므로 샘플 낭비가 심하다.

첫 실험은 세 단계로 충분하다. Stage A는 **pure offline diagnostic**으로, oracle-fast disagreement가 전체 oracle gain의 어디에 집중되어 있는지 찾는다. Stage B는 learner를 decision-diff/replay에 넣어 “oracle trajectory의 상태”에서만 평가한다. Stage C가 진짜 판정이며, learner가 스스로 만든 상태분포에서 15개 이상 새로운 paired seed로 closed-loop 전체 simulation을 돌린다. DAgger류 연구가 바로 이 B→C 차이가 sequential imitation에서 위험함을 지적한다.  (출처: <https://www.alphaxiv.org/te/abs/1011.0686>; <https://www.ieee-ras.org/ras-university/?ras_page=docs%2Fchap12_learning%2FLfD.html>)

판정 지표는 accrued ledger와 current ledger를 반드시 분리한다. 1차 목적은 accrued cost이며, current ledger는 non-inferiority로 본다. 함께 봐야 할 것은 OTIF, blocked work orders, A/B별 raw material wait, 종료 시 open order 수, line-stoppage, legality violation, truck cost, inventory cost다. runtime은 평균이 아니라 **per-decision p50/p95/p99, oracle fallback rate, end-to-end run wall-clock**을 모두 남긴다. Training compute는 별도로 기록하고 `training cost / expected production runs`로 amortization한다.

가장 중요한 gate는 “oracle imitation accuracy”가 아니다. 권하는 순서는 `closed-loop accrued cost → blocked/legality → current-ledger noninferiority → A/B starvation tails → runtime`이다. Oracle 자체도 blocked order를 2 seed에서 증가시켰고 최적성 하한을 모른다. 그러므로 student가 oracle을 100% 복제하는 것이 반드시 목표는 아니다. 오히려 learner가 oracle의 rare bad choice를 제거해 teacher보다 좋아질 가능성도 있다. Structured prediction 문헌에서도 learner가 rollout teacher보다 더 나은 policy를 학습할 수 있는 조건이 연구되어 있다.  (출처: <https://proceedings.mlr.press/v37/changb15.pdf#page=4>)

## 실행 결론과 중단 기준

현재 증거만으로는 “ADP를 크게 만들어 학습하자”보다 **oracle 계산을 어디에 쓸지 선택하는 문제**가 먼저다. 가장 높은 기대값은 `fast baseline + regret-weighted residual ranker + abstention`이다. 이 조합은 fast policy를 control variate처럼 유지하고, oracle이 실제로 큰 차이를 만든 예외만 학습하며, learner가 불확실한 상태에서는 원래 oracle을 호출한다. 문헌상으로도 offline 학습과 online rollout의 hybrid, pairwise/listwise staged dispatching, active imitation이 각각 이 방향을 지지한다.  (출처: <https://doi.org/10.1007/s10100-018-0588-x?urlappend=%3Futm_source%3Dresearchgate.net%26utm_medium%3Darticle>; <https://pubsonline.informs.org/doi/abs/10.1287/trsc.2017.0767?journalCode=trsc>; <https://www.sciencedirect.com/science/article/abs/pii/S0360835225004516>; <https://econpapers.repec.org/article/sprjsched/v_3a21_3ay_3a2018_3ai_3a4_3ad_3a10.1007_5fs10951-017-0534-0.htm>; <https://iris.hi.is/en/publications/discovering-dispatching-rules-from-data-using-imitation-learning-/>)

실험 성공선을 미리 정한다면 첫 milestone은 **15 held-out paired seed에서 accrued index ≤82, 즉 oracle gain ≥78% 회수**, current ledger가 baseline 대비 +2% 이내, blocked work orders 신규 증가 0, legal violation 신규 증가 0, A/B 어느 한쪽의 end-open orders 또는 raw-material wait p95가 baseline 대비 25% 이상 악화되지 않음, end-to-end runtime p95 ≤5분으로 잡겠다. 이는 문헌값이 아니라 내부 의사결정을 위한 제안이다.

두 번째 milestone은 selective oracle 비율을 10% 아래로 낮추면서 accrued ≤81, 즉 약 83% 이상 회수하는 것이다. 반대로 30–50 oracle runs 뒤에도 cost가 85를 넘고, oracle fallback이 20%를 넘거나, rare starvation state에서 high-regret error가 반복된다면 “learned policy” 방향을 더 키우지 않고 **budgeted rollout + causal exception dictionary** 쪽으로 자원을 옮기는 것이 합리적이다.

마지막으로, 현재의 31-term ALNS objective가 좋은 candidate를 못 고르는 문제가 아니라 **candidate 자체가 infeasible**하다는 내부 결과는 별도의 blocker다. learned scorer, VFA, surrogate, symbolic index 어느 것도 infeasible route를 좋은 route로 만들 수 없다. 따라서 ALNS는 scoring 연구와 분리해, hard feasibility-preserving neighborhood 또는 repair invariant가 먼저 성립한 뒤 다시 비교해야 한다. 그렇지 않으면 “oracle을 싸게 만드는 연구”와 “route generator를 고치는 연구”가 섞여 결과 해석이 불가능해진다.
