방식: 심층 리서치(6.2 Extra High)
질문 id: MS4

# 자동 디스패치 규칙 발견을 위한 심층 연구: GP 하이퍼휴리스틱에서 FunSearch·EoH·ReEvo·AlphaEvolve까지, 그리고 TAKT의 하룻밤 탐색 설계

## 결론 요약

문헌에서 가장 중요한 메시지는 “복잡한 규칙을 많이 평가하라”가 아니다. **비싼 확률적 시뮬레이터에서는 후보당 정밀도를 낮추고, 후보 수와 세대 수를 늘리며, 공통난수와 별도 검증으로 잡음을 통제하는 방식이 이미 오래전 GP 문헌에서 성공했다.** Hildebrandt 계열의 동적 job-shop 연구는 한 세대의 모든 후보를 동일한 난수 조건에서 비교하고, 다음 세대에서는 seed를 바꾸는 방식이 한 seed에 오래 과적합하는 것보다 낫다고 보고했다. 특히 population 1,000, 전체 200,000 simulator replications라는 고정 예산에서 **후보 fitness를 단 1 replication으로 평가하고 200세대까지 가는 설정이 더 많은 replication을 후보 하나에 쓰는 설정보다 좋았다.** 최종 후보만 200 independent replications로 재평가했다. 흥미롭게도 이 논문에서도 due-date 정보를 추가하면 성능이 나빠졌고, 제한적 lookahead가 좋아졌다. 이는 귀사의 EDD/overdue guard 실패와 backlog-value 성공과 방향이 놀랍도록 닮았다. [S01]

후속 semiconductor dispatch 연구에서는 population 500, 60 generations, 총 **30,000 simulations**을 쓰고, 한 individual당 한 stochastic replication만 사용하되 generation마다 seed를 변경하고 같은 generation 안에서는 common random numbers(CRN)를 유지했다. 최종 성능은 optimization 중 사용하지 않은 **별도의 30 problem instances**에서 측정했다. 즉, “1 후보 × 여러 seed”를 한 평가로 세는 것이 아니라 실제 simulator execution을 예산 단위로 본다. 이 설계는 귀사의 1분/board 환경과 직접적으로 맞닿는다. [S02] [S03]

LLM 프로그램 탐색에서는 계산 철학이 달라졌다. FunSearch는 15 LLM samplers와 약 150 CPU evaluators를 비동기 운용하고 island population을 사용했으며, 매 4시간 성적이 낮은 절반의 island를 재시드했다. FunSearch 논문 자체는 모든 태스크에 대해 “총 후보 프로그램 수/instance evaluation 수”를 일관되게 표로 공개하지 않았고, EoH 논문은 FunSearch의 online bin-packing 실험을 약 **100만 LLM queries** 규모로 기술한다. EoH는 이를 약 **2,000 queries** 수준으로 줄이면서 online bin packing에서 평균 lower-bound gap을 First Fit 4.51%, Best Fit 4.13%, FunSearch 2.23%에서 **1.18%**까지 낮췄다. [S04] [S05]

ReEvo는 더 공격적으로 sample efficiency를 겨냥했다. 공식 설정은 GPT-3.5-Turbo, population 10, initial generation 30, **maximum 100 heuristic evaluations**, crossover 1, mutation 0.5이고, 비교 실험은 세 번 반복했다. ReEvo는 TSP200에서 KGLS의 optimality gap을 0.284%에서 0.216%로 줄였고, TSP1000에서 POMO의 gap을 약 52.1%에서 29.1%로, LEHD의 약 3.17%를 약 3%로 낮췄다. 저자들은 100-evaluation regime을 넘어서 성능이 어떻게 스케일하는지는 입증하지 않았다고 명시한다. [S06] [S07] [S08] [S09]

AlphaEvolve는 귀사에 가장 가까운 산업 사례를 제공한다. Google은 Borg scheduler의 machine-ranking heuristic을 simulator에서 진화시킨 뒤 **unseen recent workload dataset**에서 확인하고 실제 fleet에 배포했으며, 평균 약 **0.7%의 fleet-wide compute resource를 회수**했다고 보고한다. 다만 AlphaEvolve white paper는 FunSearch/EoH처럼 전체 candidate count나 총 evaluator budget을 고정 숫자로 공개하지 않는다. 대신 evaluation cascade, multi-score evaluation, MAP-Elites/island 계열 database, 비동기 파이프라인을 사용하고, 개별 candidate 평가에 필요하면 약 **100 compute-hours**를 병렬로 투입할 수 있다고 설명한다. 따라서 AlphaEvolve에서 가져올 것은 “거대한 후보 예산”이 아니라 **feasibility-by-construction, staged evaluator, multi-score, archive diversity, unseen test**다. [S10] [S11] [S12]

TAKT에 대한 결론은 명확하다. **하룻밤에는 AlphaEvolve 전체를 흉내 내지 말고, 2010년대 stochastic-GP의 racing 원칙과 ReEvo/FunSearch의 프로그램 생성·다양성 메커니즘을 결합해야 한다.** 12시간 직렬 예산이면 이론상 720 board-minutes지만, compilation·LLM·logging·비정상 느린 run·drain 검증을 위해 약 155분을 떼고 **약 535회의 정상 1분 board 실행**만 예산으로 잡는 것이 안전하다. 그 정도면 약 280개의 서로 다른 프로그램을 1-seed screening하고, 상위 50개를 3 seeds, 상위 15개를 9 seeds, 최종 5개를 10 validation seeds에서 확인한 뒤, 한 규칙만 sealed 15-seed test에 한 번 평가할 수 있다. 이 수치는 “candidate 280개”가 아니라 실제로 약 **535 simulator runs**임을 강조한다.

## 문헌에서 보고된 GP 기반 자동 규칙 발견

GP 하이퍼휴리스틱의 가장 유용한 고전 사례는 stochastic dynamic job shop이다. Hildebrandt, Heger, Scholz-Reiter는 population 1,000을 사용하고 전체 예산을 **200,000 stochastic simulation replications**로 고정했다. 후보별 replication 수를 1, 2, 5, 10으로 바꾸면 세대 수는 대략 200, 100, 40, 20으로 바뀐다. 같은 generation 내 모든 individual은 CRN으로 동일한 shop-floor realization을 보게 했고, 한 seed를 GP run 전체에 고정하는 경우와 generation마다 새 seed를 사용하는 경우를 비교했다. 결론은 **한 evaluation당 1 replication + generation마다 seed 변경**이 가장 효율적이었다. 한 seed를 계속 쓰면서 1–2 replications만 평가하면 그 realization에 과적합하는 현상이 나타났다. [S01]

이 연구는 search와 final estimation을 명확히 분리했다. GP 중에는 매우 싼 noisy fitness를 사용하고, 각 generation의 best individual만 **200 independent replications**로 별도 평가했다. 계산 환경은 8-core, 3 GHz Xeon이었다. 그 결과 evolved “genSeed-1rep” rule은 강한 수작업 benchmark인 `2PT+WINQ+NPT` 대비 평균 flow-time ratio 0.9219, 즉 약 **7.8% 개선**을 보였고, 제한적 future-job lookahead를 허용한 규칙은 0.9147, 즉 약 **8.5% 개선**이었다. 반면 due-date terminals를 추가한 실험은 최종 평균이 오히려 나빠졌다고 보고된다. [S01]

이 결과를 귀사에 그대로 일반화할 수는 없지만, 구조적 유사성은 중요하다. 문헌의 시스템도 stochastic DES이고, 후보 규칙은 실시간 dispatch priority를 내며, 정확한 fitness를 얻으려면 반복 simulation이 필요했다. 특히 “due-date 정보를 넣는 것이 자동으로 도움이 되지 않는다”는 실험 결과는 귀사의 EDD tie-break와 overdue guard 실패를 놀라울 정도로 닮았다. 반대로 제한적 lookahead가 유효했다는 점은 backlog-value의 15/15 seed 승리와 같은 방향이다. 이것은 인과적 증명이 아니라 **독립적인 분야에서 동일한 실패·성공 패턴이 나타난 것**으로 해석하는 것이 적절하다. [S01]

더 현실적인 semiconductor fab 연구에서는 population 500, 60 generations, **30,000 simulation evaluations**를 썼다. individual fitness는 한 stochastic replication으로 평가하고 generation마다 seed를 바꾸며, 한 generation 안에서는 CRN을 사용했다. 따라서 optimization run당 60개의 stochastic problem instances가 사용되었다. 보고된 최종 성능은 전혀 다른 **30 instances**에서 평균하여 training realization에 대한 과적합을 분리했다. [S02] [S03]

또 다른 semiconductor 연구는 work-center-specific rule sets를 생성하면서 세 hyper-heuristic을 각각 20회 실행했고, 최종 비교는 **50 simulation replications**, 각 simulation은 6년이며 첫 1년은 warm-up으로 제외했다. 여기서도 CRN을 사용했다. 저자들은 single evolved rule보다 work-center별 rule set을 만드는 two-stage search가 낮은 mean weighted tardiness를 보였고, 운영 조건 변경에도 상당한 robustness를 보고했다. 이 문헌은 귀사의 “A는 살리고 B는 굶기는” 문제에 특히 관련된다. 하나의 global scalar priority가 모든 plant에서 동일한 trade-off를 강요하는 대신, **동일한 구조를 공유하되 plant-state에 따라 다른 effective rule이 나오도록 하는 것**이 자연스러운 방향이다. [S13] [S14]

차량 쪽에서도 automatic dispatch rule discovery가 실증돼 있다. 2023년 dynamic VRP 연구는 population 500, **25,000 fitness evaluations**, 30 independent GP runs를 사용하고 training/test instance를 분리했다. 동적 CVRP의 50% unrevealed-request 조건에서 nearest-neighbor의 distance 4280.2에 대해 best evolved rule은 4099.2로 약 **4.2% 감소**했고, median은 4274.1로 거의 동률이었다. 즉, “GP를 한 번 돌리면 당연히 큰 승리”가 아니라 **search variance가 상당하다.** VRPTW에서는 dynamic 50%에서 earliest-first 3393.9에 비해 GP median 3246.0으로 약 **4.4%**, best 3051.5로 약 **10.1%** 낮은 distance를 보였다. urgent-first는 훨씬 나빴다. 저자들은 evolution 자체는 수시간 걸릴 수 있지만 발견된 priority function의 online execution은 매우 빠르다고 강조한다. [S15]

최근 dynamic job-shop GP 연구에서도 train/test 분리가 일반적이다. 예를 들어 energy-aware DJSS 연구는 18 training scenarios를 각각 한 번씩 사용해 search하고, test는 27 scenarios × **20 replications**로 평가했다. 즉, 비싼 search 단계와 정확한 post-selection estimation을 구분하는 패턴이 반복된다. [S16]

요약하면 GP 문헌의 가장 중요한 overfitting control은 복잡한 regularizer가 아니다. **같은 generation 안에서는 CRN, generation 사이에서는 stochastic realization 교체, cheap noisy training fitness, unseen instances/seeds에서 최종 재평가, rule complexity 제한, 그리고 지나치게 긴 evolution이 test performance를 떨어뜨리는지 직접 확인하는 것**이다. Dynamic VRP 논문도 25,000 evaluations가 그 데이터에서 효율적이었고 너무 긴 evolution은 learning-set overfit 가능성을 높인다고 명시했다. [S15]

## LLM 기반 프로그램 탐색: 실제 예산과 일반화 통제

FunSearch의 핵심은 LLM 자체가 아니라 **frozen generator + executable evaluator + island diversity**다. 논문 구현은 보통 15 samplers와 150 CPU evaluators를 비동기 운용했고, prompt는 같은 island에서 보통 k=2 programs를 뽑아 만들었다. 4시간마다 성적이 가장 나쁜 절반의 islands를 폐기하고 survivor의 best program으로 재시드했다. 이는 한 lineage가 evaluator loophole을 발견해 전체 search를 점령하는 것을 늦추는 다양성 장치다. [S17] [S04]

Online bin packing에서는 OR1 규모와 같은 크기의 generated instances로 heuristic을 진화시킨 뒤 OR1–OR4에 테스트했다. FunSearch heuristic은 excess-bin fraction을 Best Fit 대비 OR1에서 5.81%→5.30%, OR2 6.06%→4.19%, OR3 5.37%→3.11%, OR4 4.94%→2.47%로 낮췄다. Weibull 100k에서는 Best Fit 3.79%에 비해 0.03%였다. 즉, training보다 훨씬 큰 instance로 size shift를 해도 성능이 유지되었다. [S17]

하지만 FunSearch의 search budget 보고는 귀사처럼 “몇 simulator runs였는가”를 복원하기 어렵다. 논문은 distributed worker counts와 procedure는 명시하지만, 태스크별 총 candidate-program 수와 모든 instance evaluations를 하나의 표로 제공하지 않는다. EoH 논문은 FunSearch의 budget을 대략 **100만 LLM queries**로 기술한다. 따라서 TAKT 계획에서는 FunSearch의 “100만”을 목표로 삼아서는 안 된다. 귀사의 bottleneck은 LLM token이 아니라 1분짜리 simulator board다. [S05]

EoH는 이 sample-efficiency 문제를 직접 겨냥한다. 각 heuristic을 자연어 “thought”와 executable code의 쌍으로 표현하고, 여러 evolutionary prompt operators가 둘을 함께 변이한다. Online bin-packing 주 실험은 population 20, 20 generations 수준이며 대략 **2,000 LLM queries**를 사용했다. Training fitness는 capacity 100, size 5,000인 Weibull instances에서 계산하고, 이후 capacity 100–500과 size 1k/5k/10k 조합으로 generalization을 확인했다. [S18] [S05]

결과는 주목할 만하다. 15개의 capacity×size test settings에서 평균 lower-bound gap은 First Fit 4.51%, Best Fit 4.13%, FunSearch 2.23%, EoH **1.18%**였다. 같은 부록에서 비교된 EoC는 training distribution에는 맞지만 다른 capacities에서 심하게 무너져 평균 60.27% gap을 보였고, 저자들은 이를 명시적으로 overfitting이라고 설명했다. 이 사례는 귀사에서 “15 seeds에 과적합한 초강력 Leipzig rule”을 발견하는 것이 얼마나 위험한지를 잘 보여준다. [S05]

ReEvo는 search budget을 더 명확하게 제한한다. 공식 설정은 population 10, initial generation 30, maximum **100 heuristic evaluations**이고, crossover rate 1, mutation rate 0.5다. 저자들은 5개 combinatorial domains의 black-box ACO heuristic search에서 EoH보다 빠르게 개선되는 곡선을 보고했고 각 설정은 세 번 반복했다. 동시에 “실험은 100 shots로 제한했으며 더 큰 budget에서 동일한 결론이 유지된다고 보장하지 않는다”고 명시한다. [S06] [S09]

ReEvo에서 귀사에 가져올 요소는 reflection 자체보다 **pairwise relative feedback**이다. “후보 A와 B 중 왜 A가 나았는가”를 evaluator 통계와 함께 LLM에 돌려주는 구조는 raw total cost 숫자 하나보다 훨씬 유용하다. 예를 들어 “A는 accrued -9%였지만 B open orders +42%, B raw-material truck wait +68%” 같은 상대 설명은 LLM이 “global value density는 plant starvation externality를 못 본다”는 구조를 발견하게 할 가능성이 높다. ReEvo의 TSP 결과에서도 KGLS gap이 0.284%→0.216%로 줄었고, POMO TSP1000은 52.11%→29.08%로 크게 개선됐다. [S07] [S08]

AlphaEvolve는 프로그램 search를 산업 시스템으로 확장했다. evaluator cascade, multiple scores, MAP-Elites와 island 모델에서 영감을 받은 archive, full-file mutations, 크고 작은 LLM의 혼합, 비동기 evaluation을 사용한다. 저자들은 evaluator를 병렬화하면 한 candidate당 약 **100 compute-hours** 수준의 평가도 실용적일 수 있다고 말하지만, 전체 search에 사용한 후보 수나 총 compute-hours는 공개하지 않았다. Ablation은 세 independent seeds를 사용해 evolution, context, meta-prompts, full-file evolution, larger model mix가 각각 기여한다고 보고한다. [S19] [S11]

가장 관련성 높은 AlphaEvolve 사례는 Google Borg다. 후보 heuristic은 이미 schedulable하다고 판정된 machine들만 ranking하므로 **feasibility가 구조적으로 보장**된다. historical workload snapshots를 simulator input으로 사용해 진화시킨 뒤 **unseen recent workloads**에서 검증하고 production에 배포했으며, 실제 fleet에서 평균 약 0.7% stranded compute를 회수했다고 보고했다. 이것은 귀사의 ALNS가 time window와 undelivered cargo 때문에 후보를 전혀 선택하지 못하는 상황에 정확히 반대되는 설계다. **검색기가 route feasibility를 발명하게 두지 말고, feasible action generator는 엔진이 책임지고 프로그램은 그 집합의 순위만 매기게 해야 한다.** [S10] [S12]

## TAKT용 하룻밤 자동 탐색 설계

권장 search object는 “완전한 route program”이 아니라 매우 작은 **typed priority program**이다. simulator가 현재 법적으로·물리적으로 가능한 bundle만 생성하고, 진화된 함수는 `score(feasible_bundle, released_state) -> scalar`만 반환한다. 차량 rest, time window, cargo capacity, 이미 적재된 cargo의 delivery obligation은 candidate program이 우회할 수 없는 엔진-side hard constraint로 남겨야 한다. 이는 Borg에서 AlphaEvolve heuristic이 feasible machines만 rank한 것과 같은 원리다. [S10]

문법은 처음부터 작게 제한하는 편이 낫다. 허용 연산은 `+`, `-`, `*`, protected division, `min`, `max`, `clip`, `abs`, `log1p(max(x,0))`, 한두 개의 `if_gt` 정도로 충분하다. AST depth 8 이하, node 40 이하, loop/recursion/stateful memory/file access/random-number access 금지로 시작한다. GP vehicle-routing 연구도 산술·조건 연산과 현재-state terminals만으로 매우 빠른 online rule을 만들었다. [S15]

노출할 terminals는 다음 여섯 계층으로 구성하는 것이 좋다. 첫째 **backlog**: released open quantity, released accrued lateness liability, destination downstream work quantity, bundle이 없을 때 한 truck-cycle 동안 추가로 쌓일 지각비용의 cheap estimate. 둘째 **recoverable slack**: absolute due tick이 아니라 `due - now - estimated remaining physical lead time`; 단, negative slack를 단순 우선순위로 쓰지 말고 `hopelessness`, `recoverable lateness`, `lateness slope`처럼 분해한다. 셋째 **per-plant starvation**: current line-stop indicator, starvation age, current stop-cost rate, missing-component count, waiting released downstream orders, raw-material wait-to-truck percentile. 넷째 **component complementarity**: delivery 후 즉시 시작 가능한 batches, “last missing component” indicator, required set의 coverage fraction 변화, co-component inventory coverage. 다섯째 **fleet slack/congestion**: idle-truck count, next-free-truck p10/p50 time, destination/corridor에 이미 committed된 trucks, dock queue, expected empty reposition. 여섯째 **lookahead proxy**: 실제 4–51분 backlog-value 대신 teacher가 예측한 `Δ delayed work if defer one cycle`, `Δ accrued cost proxy`, teacher rank percentile을 terminal로 준다.

중요한 것은 **plant identity A/B를 terminal로 주지 않는 것**이다. 대신 destination plant의 상태와 전체 plant 분포 속 percentile을 주는 것이 낫다. 그러면 search는 “B에는 특별 대우” 같은 board-specific hack이 아니라 “현재 가장 심하게 starvation 위험이 높은 plant를 보호한다”는 일반 규칙을 만들 수 있다. 이는 다른 board로 이전할 때도 훨씬 안전하다. 이 부분은 문헌 사실이 아니라 본 설계 제안이다.

반대로 absolute tick, `horizon-now`, 주문-release schedule, 아직 release되지 않은 주문, seed ID, board test 결과, 파일 이름, random stream state는 terminal에서 제거해야 한다. Due 정보를 쓰더라도 released work의 **relative physical slack**만 허용한다. 고전 GP 연구도 absolute time 대신 현재시점에 상대적인 값으로 terminal을 정의해 simulation-length 변화에 강하게 만들려고 했다. [S01]

Fitness는 single scalar total cost만 주지 않는 편이 좋다. AlphaEvolve는 multiple scores가 target metric 자체도 개선할 수 있다고 보고한다. TAKT에서는 evaluator가 최소한 `paired accrued-cost delta`, `paired current-ledger delta`, `A starvation`, `B starvation`, `open orders by plant`, `blocked work orders`, `truck cost`, `legal violations`, `runtime`, `AST complexity`를 반환하게 한다. Search archive는 accrued-cost를 주목표로 하되, legal violation과 undelivered cargo는 hard reject, blocked work order 신규 발생도 현재 judging contract대로 hard reject로 두는 것이 좋다. [S11]

제가 권하는 robust search score는 후보 \(h\), seed \(s\)에 대해 먼저 baseline-relative paired delta
\[
d_s(h)=\frac{C^{accrued}_{h,s}-C^{accrued}_{base,s}}{C^{accrued}_{base,s}}
\]
를 계산하고, 3 seed 이상부터는 단순 평균 대신
\[
S(h)=\bar d +0.5\,SE(d)+0.25\,CVaR_{worst\,1/3}(d)
\]
를 최소화하는 것이다. 계수 0.5와 0.25는 문헌값이 아니라 사전등록용 제안이다. 목적은 큰 평균 승리보다 “한두 seed에서 B를 붕괴시키는 rule”을 자동으로 불리하게 만드는 것이다. Current ledger는 primary score에 직접 혼합하지 말고 `mean current delta > +3%` 같은 guardrail 또는 archive descriptor로 두는 편이 낫다. 그렇지 않으면 current ledger의 finite-horizon 결함을 search가 다시 악용할 수 있다.

CRN은 **정책이 event order를 바꾸더라도 exogenous randomness가 동일하게 유지되는 경우에만** 사용해야 한다. 예를 들어 demand, travel-time disturbance, breakdown 등을 별도 RNG stream 또는 pre-generated exogenous tape로 분리해 policy가 random-draw 순서를 바꾸지 못하게 해야 한다. 현재 RNG가 하나의 global stream이고 정책 변경으로 event count/order가 달라져 이후 draw가 모두 어긋난다면, 같은 integer seed를 썼다고 CRN이라고 부르면 안 된다. 그 경우 baseline과 후보는 단지 “nominally paired”일 뿐이며, variance reduction을 기대해서는 안 된다. 고전 GP 문헌에서 CRN이 효과적이었던 것은 같은 stochastic scenario를 individual들이 실제로 공유했기 때문이다. [S01] [S02]

12시간을 정확히 720 machine-minutes로 놓으면 다음이 현실적이다. compilation, LLM generation, archive bookkeeping, failed programs, logging에 약 70분, 예상보다 느린 seeds와 drain checks에 약 85분을 reserve하고 **565 normal-board-minute**를 상한으로 잡는다. 그중 약 535만 계획에 선할당하고 30분은 emergency reserve로 남긴다. Search 단계는 280 unique programs × 1 rotating training seed = 280 runs, 상위 50개 × 추가 2 seeds = 100, 상위 15개 × 추가 6 seeds = 90, 여기까지 470 runs다. 그 뒤 **프로그램 생성을 완전히 freeze**하고 상위 5개를 untouched validation seeds 10개에서 50 runs, validation으로 하나를 선택한 뒤 그 한 후보를 sealed test 15 seeds에서 단 한 번 15 runs 평가한다. 합계 **535 board runs**다.

이 구조에서 “평가 280개”라고 보고해서는 안 된다. 실제 비용은 535 simulator executions다. GP와 ReEvo 문헌에서 evaluation count를 읽을 때도 동일한 구분이 필요하다. ReEvo의 100 evaluations는 heuristic candidates 수준이지만 각 heuristic 내부 optimizer/instance evaluation은 별개일 수 있고, FunSearch도 LLM query 수와 evaluator executions가 동일한 단위가 아니다. [S06] [S04]

Validation/test seed는 기존 15개 judging seeds를 재활용하지 않는 것이 이상적이다. 이미 수십 개 수작업 규칙이 그 15 seed 결과를 보고 설계되었다면, 그 seed들은 사실상 “개발 데이터”다. Overnight experiment에서는 새로운 train pool, new validation pool, sealed test pool을 생성해야 한다. 다른 boards와 44-truck condition은 search fitness에는 넣지 않고, 최종 선택 후 **OOD audit**로만 쓰는 편이 29-truck Leipzig objective와 robustness를 구분하기 쉽다.

## 유한 horizon 악용, teacher distillation, 그리고 floor 문제

가장 위험한 reward hack은 “24,780 이후로 문제를 밀어내는 것”이다. accrued ledger는 open-order lateness를 보정하지만, horizon 뒤의 future line stoppage, truck congestion, unfinished transport obligations까지 완전한 terminal value로 바꾸지는 못한다. 따라서 absolute clock를 감추는 것만으로 충분하지 않다.

첫 번째 방어선은 **policy-blind horizon randomization**이다. candidate가 종료시점을 볼 수 없게 한 상태에서 train seeds마다 scoring cut을 예를 들어 22,000–27,000 ticks 범위에서 숨겨진 방식으로 흔들 수 있다. release cohort는 동일하게 8,640 ticks까지만 생성하고, evaluator만 다른 cut에서 accrued ledger와 terminal backlog liability를 읽는다. 이 방법의 목적은 정확한 미래비용 계산이 아니라 “특정 24,780 직전에 truck을 잘못 보내면 이득” 같은 hack의 적합도를 무너뜨리는 것이다. 이는 본 프로젝트 제안이며 문헌에서 TAKT에 대해 입증된 것은 아니다.

두 번째 방어선은 **terminal debt**다. 종료 시점의 open orders뿐 아니라 `released downstream work × minimum remaining physical lead time`, missing components, loaded-but-undelivered cargo, plant starvation state, 각 truck의 next-availability를 이용해 tail liability를 추정한다. 이 terminal value는 절대 horizon을 입력으로 받지 않아야 한다. 특히 loaded cargo를 horizon 밖으로 밀어버리는 rule이 이득을 보지 못하도록 cargo debt는 hard accounting으로 처리하는 편이 좋다.

세 번째 방어선은 **최종 후보 actual drain**이다. 이미 두 seed에서 drain-to-empty로 backlog-value의 승리가 오히려 커졌으므로, 이 simulator는 drain 검증이 매우 가치가 높다. Overnight budget에는 느린 drain runtime이 불확실하므로 85분 reserve 일부를 사용해 최종 champion과 baseline을 같은 2–3 seeds에서 drain-to-empty로 돌린다. 이 결과는 search를 다시 시작하는 데 쓰지 않고, “finite-horizon hack 여부”를 판정하는 release gate로만 사용한다.

backlog-value 자체를 매 candidate마다 실행하는 것은 불가능하므로 **teacher distillation**을 적극 권한다. 현재 slow rule의 기존 run에서 decision context와 후보 bundle별 backlog-value score가 이미 로그에 있다면 새 simulation 없이 pairwise dataset을 만들 수 있다. 입력은 `bundle sent now`와 `defer one likely cycle` 사이의 차이를 나타내는 cheap features로 구성하고, target은 teacher의 ranking 또는 score difference다. Linear/ridge, shallow tree, symbolic regression 같은 1ms 이하 모델을 먼저 맞춰 Spearman rank correlation과 top-k recall을 본다. Teacher가 실제로 중요한 것은 절대 value가 아니라 “후보 간 순위”이므로 pairwise ranking loss가 적절하다.

로그에 teacher score가 없다면 slow backlog-value를 모든 decision에 다시 실행하지 말고, 기존 두세 run에서 stratified decision states만 골라 counterfactual label을 만든다. 특히 A/B starvation이 갈리는 state, zero-idle-truck 상태, last-missing-component delivery, negative slack가 큰 but hopeless order를 과표집한다. 그 surrogate output을 하나의 terminal로 GP/LLM program search에 노출한다. 그러면 search는 teacher를 그대로 모방할 수도 있고, plant-balance와 fleet-slack term으로 teacher의 약점을 교정할 수도 있다.

“29 trucks에서 가능한 최저 cost”는 현재 전혀 알려지지 않았다. 자동 search가 30% 개선해도 그것은 **best known feasible policy**이지 floor가 아니다. 이를 혼동하면 안 된다. Floor를 추정하려면 dispatch search와 별도로 relaxation을 만들어야 한다. 예를 들어 truck integrality·rest sequencing 일부를 완화한 perfect-information transportation lower bound, 또는 각 component delivery에 shadow price를 부여한 Lagrangian relaxation으로 “물리적으로 아무리 잘 보내도 최소 얼마의 stoppage/tardiness가 남는가”를 계산할 수 있다. 이런 lower bound가 없으면 “remaining gap” 자체를 정의할 수 없다.

## 문샷 후보: 기대 개선 ÷ 첫 테스트 비용 순위

아래 수치는 모두 **제 사전 예측이며 문헌의 TAKT 결과가 아니다.** “근거” 열의 문헌은 메커니즘의 출처일 뿐, TAKT에서의 효과크기를 보장하지 않는다.

| 순위 | 아이디어 | 한 문장 가설 | 메커니즘과 이 환경에서 이길 이유 | 가장 싼 첫 테스트 | 숫자 예측 | Kill criterion |
|---|---|---|---|---|---|---|
| 1 | **backlog-value teacher의 압축 증류** | 느린 lookahead가 보는 핵심 순위정보의 대부분은 10–20개 local features로 압축 가능하다. | 이미 slow teacher가 accrued cost를 15/15 seeds에서 평균 23% 낮췄으므로, search 문제를 “좋은 원리 발견”에서 “teacher의 결정경계를 값싸게 근사+교정”으로 바꾼다. EoH/FunSearch 모두 작은 priority function을 진화시키는 방식이 잘 작동했다. [S17] [S05] | 기존 teacher 로그에서 candidate-pair rank dataset 생성; simulation 0회 가능. 그 후 3 paired seeds. | teacher 대비 cost gain의 **60–80% 보존**, 즉 baseline 대비 accrued **-12%~-18%**, runtime ≤1.2분 | 로그 holdout에서 Spearman <0.55 또는 teacher top-3 recall <0.65; 5 paired seeds에서 accrued gain <5%면 폐기 |
| 2 | **Backpressure/MaxWeight식 plant debt** | “가장 값비싼 lot”이 아니라 upstream→downstream의 **queue-pressure 차이**가 큰 물류 이동을 보내면 A/B starvation 붕괴를 막을 수 있다. | 통신망의 MaxWeight/backpressure는 queue differential을 이용해 constrained network의 throughput/stability를 제어한다. TAKT에서는 plant별 `starvation debt × downstream work - upstream/service congestion`을 만들어 bundle priority에 넣는다. A를 살리다 B를 굶긴 value-density 실패에 정면 대응한다. [S20] [S21] | 새 route 없이 score term 하나 추가; 3 paired seeds | accrued **-6%~-12%**, B open orders baseline 대비 증가 없이 A 개선 유지 | 5 seeds에서 worst-plant open orders가 baseline보다 >10% 증가하거나 accrued 개선 <3% |
| 3 | **Component-complementarity shadow price** | 한 부품의 “가치”는 단가가 아니라 그것이 마지막 missing component가 되어 unlock하는 batch 수의 비선형 함수다. | 귀사의 batch는 모든 components가 있어야 시작하므로 additive value density가 구조적으로 잘못된 objective다. `enabled_batches`, missing-set 감소, co-component coverage를 terminal로 주고 symbolic program이 AND-complementarity를 학습하게 한다. | 기존 event log에서 “delivery 직후 batch start” conditional lift 계산 후 단일 switch | accrued **-5%~-10%**, assembly stoppage **-8%~-15%** | delivery가 last-missing-component일 때 실제 near-term start probability가 일반 delivery보다 <1.5×이거나 5-seed cost gain <3% |
| 4 | **Repulsive fleet / anti-herding dispatch** | 좋은 요청에 truck을 더 보내는 대신 이미 truck이 몰린 corridor·plant에는 인위적 “반발력”을 주면 self-created congestion을 줄일 수 있다. | particle repulsion/negative feedback처럼 `committed trucks + dock queue + next-arrival density`를 priority에서 빼준다. value-density가 B raw-material truck wait를 3배로 만든 현상은 local priority가 fleet externality를 못 본다는 신호다. | 기존 로그에서 destination별 simultaneous commitments와 subsequent wait의 상관 확인; 그 뒤 한 penalty switch | accrued **-3%~-7%**, dock/raw-material wait p90 **-15%~-30%** | congestion proxy와 future wait 상관 <0.2 또는 penalty가 truck utilization을 >3pp 악화시키면서 cost gain <2% |
| 5 | **Lyapunov drift-plus-penalty형 starvation potential** | 즉시 cost가 아니라 “다음 몇 truck cycles 동안 starvation potential이 증가하는가”를 최소화하면 hopeless late order 추격을 피할 수 있다. | Lyapunov drift-plus-penalty는 stochastic network에서 current penalty와 queue growth를 동시에 제어한다. TAKT에서는 \(L=\sum_p w_p\,starvationDebt_p^2\)를 두고 bundle이 한 cycle 뒤 예상 \(\Delta L\)를 얼마나 줄이는지 cheap approximation한다. [S22] [S23] | 미래 simulation 없이 current debt와 ETA만으로 one-step drift proxy 계산 | accrued **-4%~-9%**, seed-to-seed worst-case 개선 | 5 seeds에서 mean gain <3% 또는 current ledger >+5% 악화 |
| 6 | **Truck option-value 보존** | 모든 free truck을 즉시 “좋아 보이는” trip에 쓰지 않고 일부를 가변성이 큰 상태에서 의도적으로 idle/near-hub reserve로 남기는 것이 총비용을 낮출 수 있다. | real-options식으로 flexible resource를 소모하는 데 가격을 매긴다. 29 trucks에서 slack 자체가 막대한 가치가 있다는 발견을 정책 안에서 근사한다. `next-free quantile`, spatial coverage, critical-plant response ETA`가 나쁘면 marginal trip에 높은 hurdle을 부과한다. | “한 대 reserve 허용” 또는 score threshold switch 하나 | accrued **-2%~-7%**, tail seed에서 큰 개선 가능 | 총 truck idle이 +5pp 이상 늘고 accrued improvement <2%; 또는 line stop이 5 seeds 중 3개 이상 증가 |
| 7 | **Adversarial cut-invariant evolution** | rule을 한 horizon에서 잘하게 만들지 말고 evaluator가 숨겨진 여러 cut에서 최악 성능을 평가하면 finite-horizon reward hacking을 거의 제거할 수 있다. | EoH의 EoC 사례처럼 narrow training distribution은 극심한 overfit이 가능하다. 여러 hidden cuts·train seeds를 archive dimension으로 두면 특정 24,780 지점을 이용하는 program은 선택되지 않는다. [S05] | 기존 full log에서 3 virtual cuts의 accrued/tail score를 재계산할 수 있으면 simulation 0회 | test mean gain 자체는 **+2~6 percentage points** 정도만 기대하지만 train→test reversal 확률 절반 이하 | fixed-cut champion과 robust champion이 sealed validation에서 차이 <1pp이고 drain 결과도 동일하면 복잡도 때문에 제거 |

이 중 두 번째의 이론적 transplant는 꽤 비정통적이지만 강한 메커니즘을 가진다. Tassiulas–Ephremides 계열의 MaxWeight/backpressure는 constrained queueing network에서 queue 상태에 따라 service allocation을 결정해 stability region을 달성하는 정책군을 만들었다. TAKT가 통신망은 아니므로 theorem을 가져올 수는 없지만, “A의 절대 가치가 높은가?”가 아니라 “A와 B 사이의 backlog pressure 불균형을 이번 truck이 얼마나 줄이는가?”라는 관점은 value-density의 A/B starvation failure를 정확히 겨냥한다. 원문: https://drum.lib.umd.edu/items/571fda52-aefb-4497-9a2d-69d8c7c907b9 [S20]

다섯 번째 역시 통신·queueing control에서 온 이식이다. Drift-plus-penalty는 즉시 penalty만 최소화하면 queue가 폭발하는 문제를 피하기 위해 Lyapunov potential의 증가까지 같이 본다. TAKT에서는 “현재 가장 늦은 order”보다 “이번 결정을 하면 어느 plant의 material debt가 제곱으로 커지는가”를 보는 방식으로 바꿀 수 있다. 원문 계열: https://arxiv.org/abs/1008.3519 [S21]

특히 첫 세 아이디어는 별개가 아니라 한 프로그램 안에서 공존하게 하는 것이 좋다. 제가 예상하는 최고 규칙 형태는 `distilled backlog value + plant backpressure × complementarity - fleet congestion price`처럼 보일 가능성이 높다. 이것은 사람이 계수를 직접 튜닝하라는 뜻이 아니라, **그 primitives를 search space에 넣고 GP/LLM이 수식과 조건을 발견하게 하라**는 의미다.

## 사전등록할 overnight 판정 계약과 중단 조건

Overnight search를 시작하기 전에 핵심 숫자를 고정해야 한다. Primary endpoint는 sealed test의 **accrued ledger paired relative cost**다. 후보가 baseline 대비 최소 **8% mean reduction**, 15 test seeds 중 최소 **11 wins**, 신규 legal violation 0, 신규 blocked work order 0을 만족하면 “자동발견 성공”으로 선언하는 것을 권한다. 8%는 backlog-value의 23%보다 충분히 낮아 cheap surrogate에게 현실적인 목표를 주면서, 1–3% 수준의 search noise를 실질 개선으로 오인하지 않기 위한 제안치다.

Secondary hypothesis는 `current ledger mean ≤ baseline +3%`, `worst plant open orders ≤ baseline +15%`, `rule runtime ≤ baseline ×1.2`, `drain-to-empty 2–3 seeds에서 accrued/current 일치 후 baseline보다 모두 낮음`으로 두는 것이 좋다. 이 수치는 문헌 표준이 아니라 본 프로젝트용 preregistration proposal이다.

Search 자체의 kill criterion도 필요하다. 200 training-board runs를 소비한 시점에 incumbent가 cached baseline 대비 paired accrued **5%조차 개선하지 못하면**, 그날 밤 나머지 예산을 같은 grammar에 태우지 말고 grammar/feature set failure로 판정한다. 반대로 training에서 15% 이상 이기는데 validation 첫 5 seeds에서 0% 이하라면 전형적인 overfit으로 보고 candidate lineage 전체를 archive에서 격리한다. EoH 부록에서 training distribution에 맞춘 EoC가 다른 capacities에서 극단적으로 무너진 사례는 이런 guard의 필요성을 잘 보여준다. [S05]

ALNS와 같은 full-route search는 이번 overnight에는 끄는 것이 낫다. 현재 candidate tours가 infeasible해서 한 번도 채택되지 않는다면 objective 31항을 더 정교하게 만드는 것이 bottleneck이 아니다. 먼저 AlphaEvolve/Borg 방식처럼 **feasible action set을 simulator가 생성하고 search는 ranking만 하게** 만들어 feasibility failure mode를 제거해야 한다. 그 뒤에 route repair를 다시 열어도 된다. [S10]

또한 44 trucks와 backlog-value가 상호대체가 아니라 상호보완적으로 작동했다는 내부 관찰 때문에, “fleet slack primitive가 발견되면 29-truck rule에서만 쓰이는 artifact인지”를 따로 확인해야 한다. Final champion을 고른 뒤 44-truck 2–3 seeds와 opening-stock +1 day 2–3 seeds를 **feedback 없는 audit**로 돌려, rule gain이 slack가 커지면 사라지는지 아니면 유지·증가하는지 본다. 유지되면 정책이 capacity shortage를 단순 모방하는 것이 아니라 진짜 coordination inefficiency를 제거하고 있다는 강한 증거가 된다.

마지막으로, 자동 탐색 결과를 “29 trucks의 최적해”라고 부르면 안 된다. GP, FunSearch, EoH, ReEvo, AlphaEvolve가 제공하는 것은 모두 **best found policy**, 또는 알려진 comparator보다 나은 heuristic이다. Hyper-heuristic search가 lower bound를 주지는 않는다. 귀사의 “29-truck floor” 질문은 별도 relaxed optimization/oracle 연구가 필요하다.

## 문헌 원문과 재현에 중요한 링크

GP stochastic job-shop의 핵심 예산·CRN·overfitting 실험은 Hildebrandt 등의 GECCO 연구에서 확인할 수 있다. 원문 PDF: https://human-competitive.org/sites/default/files/hildebrandt-paper.pdf . Population 1,000, 200,000 replications, one-replication-per-evaluation, generation별 seed 교체와 200-rep final evaluation이 핵심이다. [S01]

Large-scale semiconductor dispatch GP의 원문은 Winter Simulation Conference 자료다: https://www.informs-sim.org/wsc14papers/includes/files/232.pdf . 30,000 simulations, population 500, 60 generations, generation 내부 CRN, generation 간 seed 변경, 별도 30 test instances가 보고된다. [S02]

Dynamic VRP GP 연구는 https://www.mdpi.com/1999-4893/16/6/285 에 공개되어 있다. Population 500, 25,000 evaluations, 30 runs, separate learning/test instances 및 dynamic CVRP/VRPTW 비교가 모두 본문에 표로 있다. [S15]

FunSearch의 Nature 원문은 https://www.nature.com/articles/s41586-023-06924-6 이며 공개 구현은 https://github.com/google-deepmind/funsearch 이다. 15 samplers, 150 CPU evaluators, island evolution, OR-Library→larger-instance generalization 결과가 보고된다. [S04] [S24]

EoH의 ICML 원문은 https://proceedings.mlr.press/v235/liu24bs.html 이고 코드 저장소는 https://github.com/FeiLiu36/EoH 이다. Online bin packing에서 약 2,000 queries, 평균 gap 1.18%, FunSearch 2.23%, Best Fit 4.13%이며, 부록은 narrow-distribution overfit 사례를 명시한다. [S25] [S05] [S26]

ReEvo의 NeurIPS 원문은 https://proceedings.neurips.cc/paper_files/paper/2024/hash/4ced59d480e07d290b6f29fc8798f195-Abstract.html , 코드 저장소는 https://github.com/ai4co/reevo 이다. Maximum 100 heuristic evaluations, population 10, reflection 기반 evolutionary search와 black-box tests가 핵심이다. [S27] [S28]

AlphaEvolve white paper는 https://arxiv.org/abs/2506.13131 , DeepMind 산업 사례 설명은 https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/ , 공개 repository는 https://github.com/google-deepmind/alphaevolve 이다. Borg scheduling 사례에서 unseen workload validation과 실제 0.7% fleet-wide compute recovery가 보고되며, 전체 search 후보 수와 총 compute budget은 공개되지 않았다. [S29] [S12] [S30]

## 인용 출처 주소 전체 (원문 인용 링크)

[S01]: <https://human-competitive.org/sites/default/files/hildebrandt-paper.pdf#page=5>
[S02]: <https://www.informs-sim.org/wsc14papers/includes/files/232.pdf#page=6>
[S03]: <https://www.researchgate.net/publication/277132227_Large-scale_simulation-based_optimization_of_semiconductor_dispatching_rules>
[S04]: <https://www.nature.com/articles/s41586-023-06924-6>
[S05]: <https://raw.githubusercontent.com/mlresearch/v235/main/assets/liu24bs/liu24bs.pdf#page=16>
[S06]: <https://proceedings.neurips.cc/paper_files/paper/2024/file/4ced59d480e07d290b6f29fc8798f195-Paper-Conference.pdf#page=26>
[S07]: <https://proceedings.neurips.cc/paper_files/paper/2024/file/4ced59d480e07d290b6f29fc8798f195-Paper-Conference.pdf#page=5>
[S08]: <https://proceedings.neurips.cc/paper_files/paper/2024/file/4ced59d480e07d290b6f29fc8798f195-Paper-Conference.pdf#page=8>
[S09]: <https://proceedings.neurips.cc/paper_files/paper/2024/file/4ced59d480e07d290b6f29fc8798f195-Paper-Conference.pdf#page=9>
[S10]: <https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/AlphaEvolve.pdf?_bhlid=c296e56488cce54f5251650f6b93708529efb78c#page=14>
[S11]: <https://www.rivista.ai/wp-content/uploads/2026/03/2506.13131v1.pdf#page=8>
[S12]: <https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/>
[S13]: <https://www.sciencedirect.com/science/article/pii/S0925527312004574>
[S14]: <https://www.sciencedirect.com/science/article/abs/pii/S0925527312004574>
[S15]: <https://www.mdpi.com/1999-4893/16/6/285>
[S16]: <https://pmc.ncbi.nlm.nih.gov/articles/PMC10219999/>
[S17]: <https://pmc.ncbi.nlm.nih.gov/articles/PMC10794145/>
[S18]: <https://www.chapterpal.com/s/nvg6yhy5/evolution-of-heuristics-towards-efficient-automatic-algorithm-design-using-large-language-model>
[S19]: <https://huggingface.co/buckets/nielsr/arxiv-chandra-ocr-full-markdown-20260406/tree/2506/2506.13131.md>
[S20]: <https://drum.lib.umd.edu/items/571fda52-aefb-4497-9a2d-69d8c7c907b9>
[S21]: <https://arxiv.org/abs/1008.3519>
[S22]: <https://ee.usc.edu/stochastic-nets/docs/renewal-systems-asilomar2010.pdf#page=1>
[S23]: <https://www.scilit.com/publications/b2b5bfc97c561a502e3d45f8c07d5a25>
[S24]: <https://github.com/google-deepmind/funsearch>
[S25]: <https://proceedings.mlr.press/v235/liu24bs.html>
[S26]: <https://github.com/FeiLiu36/EoH>
[S27]: <https://proceedings.neurips.cc/paper_files/paper/2024/hash/4ced59d480e07d290b6f29fc8798f195-Abstract.html>
[S28]: <https://github.com/ai4co/reevo>
[S29]: <https://doi.org/10.48550/arXiv.2506.13131>
[S30]: <https://github.com/google-deepmind/alphaevolve>
