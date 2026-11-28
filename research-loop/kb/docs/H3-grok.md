---
id: H3-grok
question_id: H3
domain: logistics
source: grok
title: 지각 비용 가설 · 시뮬레이션 — 판 끝 미완료 처리 · 강화학습 보상 설계 · 고칠 방법 다섯 가지 비교
origin: tools/claude-dev/v1309-late-cost-censoring-research (무백 11-28 08:41)
---
# H3 · 그록 원문

- 질문: 지각 비용 가설 · 시뮬레이션 — 판 끝 미완료 처리 · 강화학습 보상 설계 · 고칠 방법 다섯 가지 비교
- 그록 id: 20261127234314-bwme
- 저장: 2026-11-28 09:13 KST

---

미완료 주문·작업의 평가 방식을 시뮬레이션, 디스패칭, 강화학습 문헌에서 확인하겠습니다. 연 페이지의 사실만 적겠습니다.핵심 문헌의 실험 설계와 비용 정의를 원문에서 확인합니다.미완료 주문을 지연비 0으로 두는 처리는, 동적 잡샵 문헌에서 **censored data**(검열된 데이터)로 불립니다. 8.6일로 끊는 런 자체는 Law가 말하는 **관리가 길이를 정한 종료형 시뮬레이션**입니다. 이 두 가지는 다른 문제입니다.

## 확정된 사실

**지연의 정의와 기간 합.** 연 페이지에서 Pinedo식 \(T_j=\max(0,C_j-d_j)\) 원문은 찾지 못했습니다. 질문의 원장 정의만으로 다음이 성립합니다. 주문이 시각 \(C\le H\)에 닫히면, 납기 이후 완료 전까지 **매 틱 \(수량\times단가\)**를 더한 합은, 틱 경계를 지금의 “늦은 틱 수”와 같게 잡으면, 닫는 순간에 한 번 부과하는 \((\text{늦은 틱})\times수량\times단가\)와 같습니다. \(C>H\)이면 그 합은 \(\max(0,H-d)\times수량\times단가\)이고, 완료 시각이 없어 참 지연은 더 큽니다.

**(a) 도구·교과서.** Law(WSC 2007, Law 2007의 4·9장에 기초, Banks et al. 2005를 같은 주제로 인용)는 런 길이를 정하는 사건이 있으면 종료형, 없으면 비종료형으로 나눕니다. 종료 사건은 (1) 시스템이 비워짐, (2) 그 이후에는 쓸 정보가 없음, (3) 관리가 지정. 은행 예: 9–17시 입장 고객을, 문이 닫힌 뒤에도 마지막 고객이 끝날 때까지 서비스하고, 그 사건이 \(E=\{\)8시간 경과 **그리고** 시스템이 빔\(\}\)입니다. 종료형의 초기조건은 실제 시스템과 같아야 합니다. Banks 교과서 본문은 열리지 않았습니다.

Rossetti, *Simulation Modeling and Arena* 5장: Arena에서 웜업 시각이 되면 **통계 카운터를 지웁니다.** 대기시간 같은 tally는 관측이 생겨야 기록되고, 대기열 길이 같은 time-persistent는 그 값이 유지되는 시간으로 평균을 냅니다. 웜업은 초기 편향 제거이지, 종료 시각에 남은 개체의 완료시각을 만들어 주지는 않습니다. Simio 워크북 6판 11장도 같습니다. 초기화 편향의 처리로 (1) 무시, (2) 초기에 개체를 채움, (3) 웜업 후 통계 삭제. 경험 규칙으로 웜업은 런 길이의 10–20% 이하, 런 길이는 웜업의 약 10배. 이 비율은 그 교재의 경험 규칙입니다. AnyLogic·Plant Simulation·FlexSim 공식 문서와 Arena 제조사 매뉴얼은 이번에 열리지 않았습니다.

**(b) 동적 잡샵.** Rossner, Holthaus, Kelton 원고: 관심은 정상상태입니다. 20개 반복, 빈 샵에서 시작해 도착 순서대로 번호를 매기고, **2,001–62,000번 주문만 통계**에 넣습니다. 샵은 그 뒤에도 계속 투입되어 **64,000번째 완료**까지 갑니다. 목적은 Conway(1965)의 **censored data**를 피하는 것입니다. 웜업은 Welch 그림으로 보고, 반복 수는 Law and Kelton(1984)의 최소 약 10회를 따릅니다. Conway 1965 원문과 Banks 본문은 열리지 않았습니다. 이 프로토콜은 그 원고에 적힌 실행 절차이고, 모든 논문의 공통 수치(500/2000 등)는 확인하지 못했습니다.

**(c) 강화학습 스케줄링.** Zhang et al., arXiv:2010.12367 (2020): 보상 \(R(s_t,a_t)=H(s_t)-H(s_{t+1})\). \(H\)는 메이크스팬 하한이고, 미스케줄 공정의 완료시각 하한 \(C_{LB}\)를 상태에 넣습니다. 종료는 모든 disjunctive arc의 방향이 정해진 때, 즉 **스케줄이 완성된 때**입니다. \(\gamma=1\)이면 누적 보상 \(=H(s_0)-C_{\max}\). Tang et al., arXiv:2605.22773 (2026): 에피소드는 **모든 공정이 끝날 때** 끝나고, 보상 차이를 합하면 \(-C(s_T)\)입니다. 대상은 도착시각만 무작위인 **유한 작업 집합**입니다. 고정 시계에 남은 작업을 0점으로 두는 설계는 이 두 논문에서 찾지 못했습니다. “지각 주문을 끝내지 않도록 배운 에이전트” 사례는 찾지 못했습니다. 가까운 기록은 Hubbs et al. OR-Gym PDF입니다. 한 환경에서는 과부하가 에피소드를 끝내므로, **그 벌점이 작으면 에이전트가 에피소드를 일찍 끝내게** 되어 벌점을 충분히 크게 둬야 한다고 적습니다. 재고 환경에서는 마지막에 남은 재고가 소멸하고 보유비가 커서, 학습 정책이 **에피소드 말미 발주를 줄입니다.**

**(d) 동적 배차·DARP.** Ropke and Pisinger 기술보고서(파일명 기준, 연도는 페이지에서 확인 못 함): 목적식은 \(\alpha\times\)주행거리 \(+\ \beta\times\)(차량에 배정되지 않은 요청 수). 미배정은 **가상 request bank**에 둡니다. 실험의 \(\beta\)는 종료 시 bank가 비도록 크게 잡았습니다. Schulz and Pfeiffer, arXiv:2208.00805 (2022)는 Ropke and Pisinger(2006)의 request bank 벌점을 그렇게 요약하고, 자신들의 DARP에서는 기각 변수 \(Y_i\)에 \(\Phi q_i\)를 더합니다. \(\Phi=\sum_{i\in P} q_i\frac{l_{i+n}-e_i-t_{i,i+n}}{t_{i,i+n}}+1\)로, 기각이 없는 최악의 배정보다 크게 잡아 **기각이 적은 해가 항상 우선**입니다. Sultana et al., AAMAS ALA 워크숍 2021 (arXiv:2102.12088): 종료 보상은 **충족률**(서비스한 고객 / 전체 고객)이고, 전원이 서비스되거나 더 서비스할 수 없을 때까지 진행합니다. Garces, Bhattacharya, Gil, Bertsekas, arXiv:2211.14983 (2022): 유한 구간 \(N\)에서 단계 비용 \(g_k=|\bar r_k|\), 즉 **아직 배정되지 않은 요청 수**를 매 시각 더합니다.

**(e) 재고·공급망.** 맥주게임 진행 지침(System Dynamics Society PDF): 재고 보유 \(\$0.50\)/케이스/주, 백로그 \(\$1.00\)/케이스/주. 비용은 주차별 재고·백로그를 게임 전기간 합산합니다. 약 36주에 멈추되, **50주까지 계속되는 것처럼 두어 종료 직전 행동을 피합니다.** OR-Gym `inventory_management.py`(Perez, Hubbs, Sarwar가 파일 주석에 있음)와 Hubbs et al. PDF: 미충족은 기간마다 단가 \(k\)로 빠지거나(백로그) 상실됩니다. 기간 보상은 할인 이익 \(P=a^{n}\sum(pS-(r\,RR+kU+h\,II))\), \(U\)는 그 기간 미충족량입니다. 기본 30기간. **마지막 기간에 남은 재고는 소멸**합니다. 백로그의 별도 종료 평가액은 찾지 못했습니다.

**(f) 자동차 물류 디지털 트윈**에서 미완료 작업지시의 지연비를 어떻게 넣는지: **not found.**

## 다섯 수정

| 수정 | 닫힌 주문 | 깨지는 것 | 근거 수준 |
|---|---|---|---|
| (1) 납기 지난 미완료 주문에 매 틱 \(수량\times단가\) | 옛 일시 부과와 합이 같음. \(H\)에 열린 주문은 \(\max(0,H-d)\times수량\times단가\). 그 시각 이전에 끝내면 지연비는 이 값 이하 | \(H\) 이후 잔여 지연은 그대로 0. 일시 부과를 **유지한 채 더하면** 완료 주문이 두 번 계산됨. 총액은 검열분만큼 오르므로 옛 평균과 직접 비교 불가 | 질문의 원장 정의에서 나온 항등. 같은 구조가 Garces et al.의 미처리 건수 합, 맥주게임·OR-Gym의 기간별 백로그 |
| (2) 종료 시 잔여완료 추정으로 일시 벌점 | 완료분은 옛 식 유지 가능 | 추정이 틀리면 정책 순위가 움직임. 정책을 가리지 않는 추정은 잔여가 긴 정책을 덜 벌함. 이 물류 원장에 대한 검증된 추정 공식은 **not found**. Zhang et al.의 \(C_{LB}\)는 스케줄을 끝까지 만드는 MDP 안의 하한 | 추정 종료벌점 자체는 not found |
| (3) 신규 투입 중단 후 전부 닫힐 때까지 | 검열은 사라짐 | 런 길이가 정책에 따라 달라지고 임금·연료·보유비가 그 구간만큼 붙음. 도착이 끊긴 샵은 Rossner et al.이 통계에서 피하려는 끝 구간. Law의 “비울 때까지”는 **8.6일 비용과 다른 추정량** | Law 2007의 두 종료 사건. Rossner et al.은 투입을 유지 |
| (4) 절단 시각 이전 코호트만, 그 주문이 끝날 때까지 샵 유지 | 코호트 안에서는 검열 없음. 샵 부하가 유지됨 | 묻는 질문이 고정 8.6일 총비용에서, 번호 창의 정상상태 성능으로 바뀜. 창 밖 주문과 연장 구간의 트럭비는 원 지표에 없음 | Rossner, Holthaus, Kelton이 쓴 절차. Conway 1965는 인용만 확인 |
| (5) 검열 건수·이미 쌓인 지각 틱을 원장 옆에 보고 | 옛 원장 숫자 유지 | 순위 지표가 옛 원장이면, 늦게 닫지 않을 유인은 남음 | 해석용. 의사결정 지표를 고치는 절차는 연 페이지에 없음 |

**베이스라인.** (1)을 **일시 부과 대신** 쓰면, \(C\le H\)인 주문의 지연비는 시드별로 옛 값과 같습니다. 15쌍의 차이는 \(H\)에 열려 있던 주문에서만 새로 생깁니다. 같은 시드(같은 궤적이 있으면 재계산, 없으면 같은 시드로 재실행)에서 **옛 원장과 새 원장을 둘 다** 내고, 두 평균을 한 추정량처럼 빼지 않으면 됩니다. (3)(4)는 궤적이 달라져 옛 원장 숫자와 대응하지 않습니다.

| 이 사례에 대한 권고 | 근거 |
|---|---|
| 8.6일 종료는 유지하고, 지연비는 납기 후 미완료 틱마다 \(수량\times단가\)로 바꿔 일시 부과를 대체한다. 같은 15시드에서 옛·새 원장을 같이 보고, 납기가 런 안에 있는데 \(H\)에 열린 주문 수와 그때까지 쌓인 틱을 붙인다. 런아웃·코호트 연장은 주 원장으로 쓰지 않는다. 잔여시간 추정 종료벌점은 감도 분석만. | Law, WSC 2007 (관리가 정한 종료와 “비움”은 다른 사건). Rossner, Holthaus, Kelton (검열을 피하려고 코호트를 끝까지 관찰, 정상상태용). Garces et al., arXiv:2211.14983 (미처리 요청을 매 단계 비용). 맥주게임 지침 (주별 백로그, 종료를 숨김). Hubbs et al. OR-Gym (기간별 미충족 비용, 말미 재고 가치 0이 정책을 바꿈) |

출처:
Averill M. Law, Statistical analysis of simulation output data: the practical state of the art, Winter Simulation Conference 2007 — https://www.informs-sim.org/wsc07papers/009.pdf
Rossetti, Simulation Modeling and Arena, Chapter 5 — https://rossetti.github.io/RossettiArenaBook/05-Chapter5.html
Simulation Modeling with Simio: A Workbook, 6th ed., Chapter 11 — https://textbook.simio.com/Workbook6/simulation-output-analysis.html
Philipp H. Rossner, Oliver Holthaus, W. David Kelton, Forecasting Waiting Times in Dynamic Stochastic Systems — https://homepages.uc.edu/~keltonwd/Paper-ForecastingWaitingTimes.pdf
Cong Zhang, Wen Song, Zhiguang Cao, Jie Zhang, Puay Siew Tan, Xu Chi, Learning to Dispatch for Job Shop Scheduling via Deep Reinforcement Learning, arXiv:2010.12367 (2020) — https://arxiv.org/html/2010.12367
Yu Tang, Muhammad Zakwan, Efe C. Balta, John Lygeros, Alisa Rupenyan, Deep Reinforcement Learning for Flexible Job Shop Scheduling with Random Job Arrivals, arXiv:2605.22773 (2026) — https://arxiv.org/html/2605.22773v1
Nazneen N Sultana, Vinita Baniwal, Ansuma Basumatary, Piyush Mittal, Supratim Ghosh, Harshad Khadilkar, Fast Approximate Solutions using Reinforcement Learning for Dynamic Capacitated Vehicle Routing with Time Windows, AAMAS ALA Workshop 2021 — https://arxiv.org/pdf/2102.12088
Daniel Garces, Sushmita Bhattacharya, Stephanie Gil, Dimitri Bertsekas, Multiagent Reinforcement Learning for Autonomous Routing and Pickup Problem with Adaptation to Variable Demand, arXiv:2211.14983 (2022) — https://ar5iv.labs.arxiv.org/html/2211.14983
Stefan Ropke, David Pisinger, A unified heuristic for a large class of Vehicle Routing Problems with Backhauls (technical report) — https://backend.orbit.dtu.dk/ws/portalfiles/portal/3155117/A%20unified%20heuristic%20for%20a%20large%20class%20of%20Vehicle%20Routing%20Problems%20with%20Backhauls_TechRep_Ropke_Pisinger.pdf
Arne Schulz, Christian Pfeiffer, A Branch-and-Cut algorithm for an urban dial-a-ride problem, arXiv:2208.00805 (2022) — https://ar5iv.labs.arxiv.org/html/2208.00805
Beer Game instructions, System Dynamics Society — https://systemdynamics.org/wp-content/uploads/2020/12/BEER-GAME-INSTRUCTIONS.pdf
Hubbs et al., OR-Gym — https://egon.cheme.cmu.edu/Papers/Hubbs_or_gym_9_11.pdf
OR-Gym inventory_management.py — https://raw.githubusercontent.com/hubbs5/or-gym/master/or_gym/envs/supply_chain/inventory_management.py
