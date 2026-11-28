---
id: H3-webgpt
question_id: H3
domain: logistics
source: webgpt
title: 지각 비용 가설 · 시뮬레이션 — 판 끝 미완료 처리 · 강화학습 보상 설계 · 고칠 방법 다섯 가지 비교
origin: tools/claude-dev/v1309-late-cost-censoring-research (무백 11-28 08:41)
---
# H3 · 웹 GPT 딥리서치 원문

- 채팅: https://chatgpt.com/c/6b0a160a-4594-83e8-8969-67c08d37fc24
- 내보내기: 2026-11-28 09:45 KST (마크다운)

---

# 유한 시뮬레이션 지평에서 미완료 주문을 “공짜”로 만드는 문제: 명칭, 문헌 관행, 보정 설계

## 핵심 결론과 문제의 정확한 이름

귀사의 현재 원장에서는 주문 \(i\)의 완료시각을 \(C_i\), 납기일을 \(d_i\), 수량을 \(q_i\), 단위 지각비용을 \(r_i\), 시뮬레이션 종료시각을 \(H\)라 할 때 지각비용이 사실상

\[
L_i^{\text{old}}
=
q_i r_i(C_i-d_i)^+\,\mathbf 1(C_i\le H)
\]

로 정의되어 있습니다. 여기서 \(x^+=\max(x,0)\)입니다. 즉, \(C_i>H\)이거나 아직 \(C_i\)가 관측되지 않은 주문은, 이미 \(H-d_i\)만큼 늦었더라도 비용이 0입니다. 이 식은 귀사 설명으로부터 직접 도출한 것이며, 아래 문헌의 경험적 주장과 구분해야 합니다.

이 상황을 한 단어로 부르는 보편적인 표준명은 **not found**입니다. 가장 정확하게는 세 개의 서로 다른 개념을 분리해야 합니다.

첫째, **right censoring(우측 검열)** 은 완료시간이라는 time-to-event가 관측기간 종료 전에 발생하지 않아 실제 \(C_i\)를 모르는 통계적 상태를 뜻합니다. 종료시점에 완료되지 않은 주문에 대해서는 \(C_i>H\)라는 하한만 압니다. SAS의 생존분석 문서는 연구 종료 시 사건이 아직 일어나지 않은 관측치를 right-censored라고 정의하고, 검열 관측치를 단순 제외하면 편향이 생길 수 있다고 명시합니다. [SAS/STAT Survival Analysis Guide](https://support.sas.com/documentation/cdl/en/statug/63347/HTML/default/statug_introsurv_sect001.htm) citeturn988203search0

둘째, **objective truncation / horizon truncation**은 통계적 검열 그 자체가 아니라 목적함수가 \(H\) 이후 비용을 잘라 버리는 모델링 선택입니다. RL 쪽에서는 고정 시간제한이 진짜 finite-horizon task인지 단순한 계산상 truncation인지 구별해야 한다는 것이 정식으로 다뤄집니다. Pardo, Tavakoli, Levdik, Kormushev(2018, ICML)는 두 경우를 구분하지 않으면 잘못된 가치추정과 suboptimal policy가 생길 수 있다고 보였습니다. [Pardo et al., “Time Limits in Reinforcement Learning,” ICML 2018](https://proceedings.mlr.press/v80/pardo18a.html) citeturn598472search2 Gymnasium 역시 `terminated`와 `truncated`를 구분하고, 외부 time limit에 의한 truncation에서는 미래가 0이라고 처리하지 말고 bootstrap해야 한다고 문서화합니다. [Gymnasium, Handling Time Limits](https://gymnasium.farama.org/v0.26.3/tutorials/handling_time_limits/) citeturn598472search0

셋째, 귀사에서 실제로 우려하는 것은 **perverse incentive / boundary incentive / end-of-horizon artifact**입니다. 즉 “늦은 주문을 끝내면 비용이 생기고, 끝내지 않으면 비용이 사라지는” 정책 순위 왜곡입니다. 이 표현들은 문헌에서 일반적으로 쓰이는 설명적 용어이지만, 귀사의 정확한 비용식에 대해 정립된 고유명사가 있다는 근거는 **not found**입니다.

귀사의 식에서는 이 왜곡이 수학적으로 명확합니다. \(d_i<H<C_i\)인 이미 늦은 미완료 주문을 생각하면 현재 원장은 \(L_i^{old}=0\)입니다. 반면 정책을 조금 개선해 \(C_i'=H-\epsilon>d_i\)로 막 완료시키면

\[
L_i^{old}=q_i r_i(C_i'-d_i)>0.
\]

따라서 **주문을 더 빨리 완료했는데 측정된 비용은 증가할 수 있습니다.** 이것은 문헌에서 가져온 경험적 결과가 아니라 현재 원장식에서 직접 나오는 순서역전입니다.

여기서 중요한 구별이 하나 더 있습니다. 유한지평 동안 실제 발생한 지각을 적산하는 **finite-horizon accrued tardiness**는

\[
L_i^{\text{accr}}(H)
=
q_i r_i\,[\min(C_i,H)-d_i]^+ ,
\]

이고, 주문이 결국 완료될 때까지의 **full eventual tardiness**는

\[
L_i^{\infty}
=
q_i r_i(C_i-d_i)^+.
\]

미완료 주문에는 항상

\[
L_i^{\text{accr}}(H)\le L_i^{\infty}
\]

이며, 전자는 “지금까지 발생한 비용”, 후자는 “궁극적으로 발생한 총 지각비용”입니다. 두 목적함수는 다른 경제적 질문에 답합니다.

귀사의 15개 paired seed 결과도 이 구분이 중요합니다. “OTIF가 평균 +3.06%p 개선됐고, tardiness cost 평균은 상승했으며 신뢰구간은 0을 포함하고, 비용증가가 큰 seed에서 OTIF 이득이 작았다”는 패턴은 현재 원장의 경계효과와 **양립하고 메커니즘을 의심할 충분한 이유**가 있지만, 그 자체가 그 메커니즘을 입증하지는 않습니다. 동일 seed에서 “종료시 미완료·이미 지각 주문 수”, “그들의 \(H-d_i\)”, “기존 정책에서는 미완료였으나 새 정책에서는 \(H\) 직전에 완료된 주문”을 직접 분해해야 인과적 설명이 됩니다. paired design 자체는 stochastic simulation 정책 비교에 적절한 common-random-numbers 구조지만, 관찰된 상관관계만으로 어느 비용항이 차이를 만들었는지는 식별되지 않습니다.

## DES 도구와 교과서에서는 종료 시 미완료 엔터티를 어떻게 다루는가

여기서는 **도구 문서가 말하는 사실**과 **분석 목적에 관한 교과서 원칙**을 분리하는 것이 중요합니다.

Arena 계열 교재는 fixed replication length에서 종료시점에 남아 있는 entity가 자동으로 “완료된 것처럼” 통계에 들어간다고 하지 않습니다. Kelton, Sadowski, Zupick의 *Simulation with Arena*는 고정 시간에 모델을 종료하면 그 시점에 존재하는 entity들이 “abandoned”되며, 별도의 terminating condition으로 “고정시각 이후 시스템이 empty일 때 종료” 같은 조건을 구현할 수 있다고 설명합니다. [Simulation with Arena, termination discussion](https://studylib.net/doc/28137400/simulation-with-arena) citeturn414648search0 즉 소프트웨어가 자동으로 미완료 entity의 남은 flow time이나 tardiness를 완성시켜 주는 것은 아닙니다.

Simio 교재도 terminating simulation을 “관심 기간 자체가 시작·종료 규칙을 규정하는 경우”로 정의하며, steady-state 분석의 warm-up과 terminating analysis를 분리합니다. [Joines & Roberts et al., *Simio and Simulation: Modeling, Analysis, Applications*, 7th ed.](https://textbook.simio.com/SASMAA7/Simio-and-Simulation-7e.pdf) citeturn354417view0 더 직접적으로 Simio workbook의 DMV 예시는 영업은 7.5시간에 끝나지만 남은 고객은 모두 서비스하고 마지막 고객이 떠날 때 replication을 종료하는 “stop arrivals, then drain the system” 패턴을 구현합니다. [Simio Workbook, “Controlling the Simulation Replication Length”](https://textbook.simio.com/Workbook6/working-with-flow-and-capacity-the-dmv.html) citeturn414648search3turn777285search15

AnyLogic 공식 문서는 experiment에 명시적 stop time을 둘 수 있고, stop을 `Never`로 두거나 조건·프로그램으로 종료할 수도 있다고 설명합니다. [AnyLogic Help, Model time](https://anylogic.help/anylogic/experiments/model-time.html) citeturn414648search4 또한 Process Modeling Library의 `TimeMeasureStart`–`TimeMeasureEnd`는 entity가 끝 block에 도달해야 전체 time-in-system 관측값을 완성합니다. 따라서 fixed horizon에 남은 entity의 전체 체류시간이 자동 완성된다는 근거는 없습니다. [AnyLogic Help, Measuring time in system](https://anylogic.help/library-reference-guides/process-modeling-library/time-in-system.html) citeturn777285search0

Siemens Plant Simulation의 EventController는 `End`를 지정하면 그 simulation time에서 run을 끝내고, 별도의 `Statistics` 시각에서 통계를 reset하여 warm-up을 제거합니다. [Siemens, *Plant Simulation Step-by-Step*](https://www.plm.automation.siemens.com/en_us/Images/PlantSimulation_Step-By-Step_ENU_tcm1023-143387.pdf) citeturn411783search10 문서에서 “미완료 주문의 지각비용을 자동 terminal valuation한다”는 기능은 **not found**입니다. 즉 종료조건은 모델러가 정하고, unfinished-state의 경제적 의미도 모델러가 정해야 합니다.

FlexSim 공식 교재는 terminating system의 한 형태로 “480분에 arrivals를 중단하지만 시스템이 empty가 될 때까지 계속 실행”하는 예를 명시적으로 제시합니다. [Beaverstock et al., *Applied Simulation Modeling and Analysis using FlexSim*, 5th ed.](https://www.flexsim.com/wp-content/uploads/2025/07/Applied-Simulation-Modeling-and-Analysis-using-FlexSim_5th-ed.pdf) citeturn414648search8 공식 도움말 역시 stop time과 warm-up을 별도로 두며, stop 시 현재 object state 통계를 갱신하지만 pending events는 여전히 남을 수 있음을 설명합니다. [FlexSim Running Simulations](https://docs.flexsim.com/en/20.0/FlexSimUI/RunningSimulations/RunningSimulations.html) citeturn414648search5 [FlexSim command reference](https://docs.flexsim.com/en/20.1/Reference/CodingInFlexSim/CommandReference/CommandGroups.html) citeturn414648search6

교과서 수준의 원칙도 일관됩니다. Banks, Carson, Nelson, Nicol, *Discrete-Event System Simulation*은 terminating simulation에서 초기조건과 stopping event/time을 연구 목적에 맞게 명시해야 한다고 설명합니다. 같은 시스템도 “영업시간까지의 상태”가 관심이면 fixed-time terminating model이 될 수 있고, “마지막 고객까지 서비스 완료”가 관심이면 종료 event가 달라질 수 있습니다. [Banks et al., *Discrete-Event System Simulation*, 5th ed.](https://ferltz.github.io/inv_oper_2/documents/books/Discrete-Event%20System%20Simulation-Pearson%20Banks%20Carson%20%282013%29.pdf) citeturn354417view1 Law 계열의 terminating-simulation 설명에서도 종료 event는 “시스템 clean-out”, “그 이후 유용한 정보가 없음”, “관리상 지정 시점”처럼 연구목적에 의해 정해질 수 있습니다. citeturn411783search3

따라서 **확립된 원칙**은 “fixed horizon이 나쁘다”가 아니라 “측정하려는 성과가 무엇인지에 맞춰 stopping rule과 statistic definition을 같이 설계해야 한다”입니다. 반면 “모든 생산·물류 시뮬레이션은 반드시 run-until-empty여야 한다”는 주장은 문헌으로 지지되지 않습니다.

## 동적 job-shop과 dispatching 연구의 평가 프로토콜

동적 job-shop 문헌에서는 귀사의 문제를 피하는 매우 실용적인 패턴이 반복됩니다. 핵심은 **도착 스트림을 측정창과 분리하고, 성과측정 대상 cohort의 완료를 확보하는 것**입니다.

Branke, Nguyen, Pickardt, Zhang(2011, *European Journal of Operational Research*)은 Rajendran–Holthaus형 dynamic job-shop을 재현하면서 처음 500개 job을 warm-up으로 버리고 그 다음 job들의 성과를 평가하며, “first 2500 jobs 중 마지막 job이 시스템을 떠날 때” run을 끝내는 방식을 사용합니다. [Branke et al., 2011, EJOR 212(1):22–32](https://www.sciencedirect.com/science/article/pii/S0377221711000981) citeturn517590search3turn812829search4

Park, Mei, Nguyen, Chen, Zhang(2017, ACALCI 2017 proceedings)은 처음 500개 job을 warm-up에서 제외하고, 2500번째 job이 완료될 때까지 job을 계속 생성하며, **그때까지 shop floor에 도착한 모든 job을 완료한 뒤 instance를 끝낸다**고 명시합니다. [Park et al., 2017, ACALCI](https://homepages.ecs.vuw.ac.nz/~yimei/papers/acalci2017-john.pdf) citeturn588709view2 이 설계에서는 성과함수에 들어갈 job이 단지 horizon 때문에 “미완료라서 지각 0”이 되는 현상이 구조적으로 줄어듭니다.

현대 DJSS 연구에서도 warm-up 후 고정 수의 completion으로 KPI를 계산하는 관행이 계속 보입니다. 예를 들어 2025년 *Computers & Industrial Engineering*의 dynamic dispatching-rule 연구는 2500개 완료 시 simulation을 끝내고 첫 500개 완료를 tardiness 계산에서 제외합니다. citeturn517590search2 Heger–Voss 연구에서도 처음 2500개 completion을 warm-up으로 버리고 다음 10,000개 완료를 mean tardiness 계산에 사용합니다. citeturn517590search0

여기에서 **문헌상 공통 관행**은 “calendar-time horizon 안에 종료된 job만 평균 tardiness에 넣기”가 아니라, 대체로 “warm-up을 버린 뒤 번호 또는 completion window가 잘 정의된 job 집단에 대해 완료 성과를 측정”하는 것입니다. 다만 모든 DJSS 논문이 동일한 run-out 프로토콜을 쓰는 것은 아니므로 이를 보편적 표준이라고 부르면 과장입니다.

이 프로토콜의 논리는 두 가지입니다. 첫째, warm-up은 초기 empty-and-idle transient를 제거하기 위한 것이고, 둘째, 측정 대상 job의 completion outcome을 실제로 관측하여 tardiness 같은 completion-based KPI의 denominator와 objective를 정책 간 동일하게 유지하기 위한 것입니다. 전자는 simulation output-analysis 교과서의 정립된 통계 원칙이고, 후자는 job-shop benchmarking의 널리 쓰이는 실험설계 관행입니다. citeturn354417view0turn354417view1

귀사 문제와 가장 유사한 변형은 “release cutoff를 둔 cohort를 정의한 뒤, cutoff 이후 신규 release를 막고 그 cohort가 모두 끝날 때까지 drain”입니다. 이것은 **run-out period + fixed cohort**의 조합이고, 경계에서 누가 비용 계산에 들어오는지 정책이 바꾸지 못하게 합니다.

## RL dispatching·scheduling·routing에서의 reward 설계

RL에서는 문제를 단순 “통계 누락”보다 더 심각하게 봐야 합니다. 학습 agent는 reward의 빈틈을 실제 정책으로 이용할 수 있기 때문입니다. 다만 요청하신 조건에 따라, **“agent가 실제로 일부 주문을 미서비스 상태로 일부러 남겨 reward를 악용했다”는 생산·물류 RL의 문서화된 사례는 제가 확인한 1차 문헌 범위에서는 not found**입니다. 따라서 그런 empirical failure가 이미 보고되었다고 주장하지 않겠습니다.

대신 문헌은 그런 실패를 막는 reward 구조를 명시적으로 사용합니다.

Yang, Xu, Wang(2021, *Sensors*)은 dynamic permutation flowshop에서 “현재 미완료 job들이 새롭게 발생시킨 total tardiness cost”를 decision interval별 reward에 반영합니다. 논문의 설명은 reward가 WIP와 buffer에 있는 unfinished job의 새로 증가한 tardiness를 기반으로 한다는 것입니다. [Yang, Xu & Wang, 2021, *Sensors* 21(3):1019](https://www.mdpi.com/1424-8220/21/3/1019) citeturn338211search5turn603690view1 이 형태는 귀사의 수정안 1과 매우 가깝습니다. 주문이 완료됐는지와 무관하게 “한 decision interval 동안 이미 늦은 상태로 존재한 시간”이 비용으로 발생합니다.

Heo, Seo, Kim, Kim, Kim(2025, *Processes*)은 repeatable job-shop에서 pending job에 대해 **estimated tardiness**를 재계산하고, 이를 job ordering 및 cost calculation에 사용합니다. episode는 모든 job이 사라지거나 work-hour가 끝날 때 terminal이 되며 final reward를 사용합니다. [Heo et al., 2025, *Processes* 13(1):62](https://www.mdpi.com/2227-9717/13/1/62) citeturn603690view0turn588709view3 이것은 “완료 전에도 남은 작업과 예상 완료시각으로 tardiness를 추정한다”는 점에서 수정안 2의 문헌적 근거가 됩니다.

RL의 더 일반적인 이론에서는 fixed time limit을 “진짜 task horizon”인지 “학습을 위한 외부 truncation”인지 구분해야 합니다. 외부 truncation인데 terminal value를 0으로 놓으면, 시뮬레이터가 아직 가치가 남은 상태를 인위적으로 무가치하게 만드는 것입니다. Pardo et al.(2018, ICML)과 Gymnasium의 후속 API 설계가 바로 이 문제를 다룹니다. citeturn598472search2turn598472search1 귀사의 tardiness ledger는 RL value function은 아니지만, “\(H\) 이후 future consequence를 0으로 만드는 것”이라는 구조적 유사성이 있습니다.

routing RL에서도 terminal unserved penalty가 쓰입니다. 2026년 dynamic VRP insertion 정책 연구는 episode가 실패하면 failure penalty와 함께 **unserved customer당 penalty**를 마지막 decision에 부과합니다. 이 논문은 이런 penalty가 미래 customer를 위해 capacity를 남겨두도록 정책을 유도한다고 명시합니다. citeturn883747search3 따라서 “terminal state에서 미처리 수요를 0 가치로 두지 않는다”는 설계는 routing RL에도 분명한 선례가 있습니다.

다만 “terminal penalty를 얼마나 크게 해야 하는가”에는 일반적으로 정답이 없습니다. 값이 너무 작으면 unfinished work를 남기는 유인이 남고, 너무 크면 실제 운영비용보다 과도하게 service completion을 강제할 수 있습니다. 이 부분은 문제별 calibration 사항이지 확립된 보편 상수는 아닙니다.

## 동적 차량경로·당일배송과 공급망 환경의 처리 방식

dynamic routing과 same-day delivery에서는 “오늘 끝까지 처리하지 못한 주문”을 공짜로 만드는 대신 **거절·미서비스 비용**으로 명시하는 경우가 많습니다.

Klapp, Erera, Toriello(2018, *European Journal of Operational Research*)의 Dynamic Dispatch Waves Problem은 고정 길이의 하루 동안 동적으로 발생한 주문을 다루며, objective가 차량 운행비용과 **운영기간 종료 시까지 미서비스로 남은 open order의 penalty** 합입니다. 논문은 미서비스 주문이 day end까지 formal rejection되지 않더라도 마지막에 third-party outsourcing 비용으로 처리된다고 설명합니다. [Klapp, Erera & Toriello, 2018, EJOR 271(2):519–534](https://ideas.repec.org/a/eee/ejores/v271y2018i2p519-534.html) citeturn588709view1turn883747search0

같은 저자들의 request-acceptance 모델은 accepted same-day requests가 day end까지 반드시 서비스되고, denial에는 penalty가 들어가도록 formulation합니다. [Klapp, Erera & Toriello, 2020, *Transportation Research Part E* 143](https://www.sciencedirect.com/science/article/pii/S1366554520307341) citeturn883747search1 다른 online VRP 연구도 time-window violation뿐 아니라 not-served request에 penalty를 부과합니다. citeturn883747search2

dial-a-ride 계열에서도 unserved request를 objective에서 숨기기보다는 feasibility·rejection·waiting penalty로 처리하는 것이 일반적입니다. 최근 dynamic routing 연구 문헌은 Riley–Legrain–Van Hentenryck 계열의 DARP에서 “한 epoch 더 서비스되지 않을 때마다 unserved request penalty를 증가”시키는 cost-function approximation을 설명합니다. citeturn883747search6 이것은 사실상 open request의 지연을 시간에 따라 누적시키는 방식입니다.

공급망과 inventory 환경에서는 더 직접적인 선례가 있습니다. OR-Gym의 multi-echelon inventory environment는 미충족 demand/replenishment order를 backlog로 유지하며 `k`를 **unfulfilled orders에 대한 per-unit backlog cost**로 정의하고, backlog는 다음 period에 우선 처리됩니다. 즉 backlog가 남아 있는 동안 period별 상태비용에 들어갑니다. [Hubbs et al., OR-Gym inventory-management source](https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py) citeturn182317search0 OR-Gym은 Hubbs, Perez, Sarwar, Sahinidis, Grossmann, Wassick(2020)이 소개한 OR/RL benchmark library입니다. [Hubbs et al., 2020, “OR-Gym”](https://www.scienceopen.com/document?vid=7d5d55c8-a228-46bc-a4ff-8211d2e768b9) citeturn182317search2

MIT Beer Game도 backlog를 “완료됐을 때 한번” 벌금 주는 구조가 아닙니다. Sterman의 MIT 설명에서는 backlog cost가 **case당 week당** 비용으로 발생하고, inventory holding도 case당 week당 비용으로 발생합니다. [MIT Sloan/System Dynamics, Beer Game](https://web.mit.edu/jsterman/www/SDG/beergame.html) citeturn182317search6 이를 수학적으로 정리한 연구도 backlog \(B_{i,t}\)에 unit backlog cost \(ubc\)를 매 기간 적용합니다. [Mosekilde-style Beer Game mathematical model, JASSS](https://jasss.org/17/4/2.html) citeturn182317search5

반면 OR-Gym inventory environment 자체에 **episode 마지막 순간의 별도 terminal inventory/backlog salvage value가 기본으로 있다**는 근거는 해당 source에서 **not found**입니다. 핵심 보호장치는 기간별 backlog/holding accrual입니다. 일반 finite-horizon inventory control에서는 salvage/terminal value를 둘 수 있지만, 그것을 OR-Gym의 기본설계라고 말할 근거는 찾지 못했습니다.

## 자동차 물류 digital twin 관행에서 확인되는 것과 확인되지 않는 것

자동차 물류 digital twin 사례는 “unfinished order terminal valuation” 자체보다 **상태 기반 KPI와 실시간 이상 탐지·대응**에 초점을 두는 경우가 많습니다.

Hwang et al.(2024, *KSII Transactions on Internet and Information Systems*)의 자동차 tier-1 물류 digital twin 사례는 DES와 BI를 결합하고, “unassigned trucks”, delivery compliance, transit workload 같은 KPI를 실시간 dashboard에서 비교합니다. [Hwang et al., 2024, “A Digital Twin Architecture for Automotive Logistics—An Industry Case Study”](https://koreascience.kr/article/JAKO202427443337359.do) citeturn310373search0turn354417view2 이 사례에서 미완료 work-order tardiness에 어떤 terminal cost를 주는지에 대한 명시적 규칙은 **not found**입니다.

2020 Winter Simulation Conference의 shop-floor logistics digital twin 사례는 DES로 실제 제조물류를 재현하고 AGV capacity와 dispatching policy를 비교한 뒤 실환경에 적용합니다. [“Simulation-Based Digital Twin of a Complex Shop-Floor Logistics System,” WSC 2020](https://ieeexplore.ieee.org/document/9383936/) citeturn310373search9 자동차 inbound disruption 연구도 지연이 생산중단으로 전파될 수 있기 때문에 real-time monitoring과 mitigation을 핵심으로 둡니다. citeturn310373search5

따라서 자동차 digital-twin 문헌에서 확립된 것은 “현재 WIP·truck·delay 상태를 KPI와 decision support에 반영해야 한다”는 방향입니다. “run 종료 시 미완료 주문에는 반드시 특정 수식의 terminal tardiness를 부과한다”는 자동차 업계 공통 표준은 **not found**입니다.

## 귀사 원장에 대한 다섯 가지 후보 수정안 비교

### 시간당 지각비용을 open overdue order에 누적

가장 직접적인 수정은 매 simulation tick 또는 event interval \([t,t+\Delta t)\)마다 open이고 overdue인 주문에

\[
\Delta L_i
=
q_i r_i\,\mathbf 1(t>d_i,\,C_i>t)\,\Delta t
\]

를 부과하는 것입니다. 적분하면

\[
L_i^{\mathrm{accr}}(H)
=
q_i r_i[\min(C_i,H)-d_i]^+ .
\]

이 식은 귀사의 원래 “ticks late × quantity × rate”를 완료 순간 일괄 인식하는 대신, **같은 지각을 발생하면서 인식하는 방식**으로 바꾼 것입니다. 완료 주문 \(C_i\le H\)에 대해서는 기존 비용과 정확히 동일합니다.

\[
L_i^{accr}=L_i^{old}
\quad\text{if } C_i\le H.
\]

차이는 오직 종료 시 overdue-and-open 주문입니다. 따라서 기존 ledger와 구조적 호환성이 가장 높습니다.

문헌 근거도 가장 직접적입니다. Yang–Xu–Wang의 DRL scheduling은 unfinished WIP/buffer job의 “newly added tardiness cost”를 interval별로 reward에 반영하고, Beer Game과 OR-Gym은 backlog를 period별로 비용화합니다. citeturn338211search5turn182317search0turn182317search6

무엇을 깨뜨리는가? 기존 tardiness ledger가 “완료시에만 회계 인식”이라는 해석이었다면 비용발생 timing이 바뀝니다. 또한 \(H\) 이후 eventual tardiness는 여전히 계산하지 않으므로, 긴 tail이 큰 정책의 full-life-cycle cost를 완전히 평가하는 것은 아닙니다. 하지만 **fixed 8.6-day operating-window 동안 실제 누적된 lateness**를 측정하려는 목적이라면 가장 해석이 깨끗합니다.

### terminal penalty에 예상 잔여 완료시간을 포함

종료시 미완료 주문에

\[
L_i^{term}
=
q_i r_i
\left(
H-d_i+\widehat R_i(H)
\right)^+
\]

를 넣을 수 있습니다. \(\widehat R_i(H)\)는 현 상태에서 예상 remaining completion time입니다. 더 일반적으로

\[
\widehat L_i^{full}
=
q_i r_i\,
E[(C_i-d_i)^+\mid S_H]
\]

를 terminal value로 둘 수 있습니다.

이는 RL의 value-function bootstrapping과 매우 유사합니다. Pardo et al.은 외부 truncation일 때 마지막 상태의 future value를 0으로 놓지 말고 bootstrap해야 한다고 설명합니다. citeturn598472search2 Heo et al.은 pending job의 estimated tardiness를 명시적으로 계산하는 생산 scheduling 예를 제공합니다. citeturn588709view3

장점은 full eventual tardiness에 더 가까운 objective를 얻는 것입니다. 단점은 \(\widehat R_i\)가 정책 의존적이고 모델오차를 가진다는 점입니다. 예컨대 “현재 정책을 그대로 계속했을 때 remaining time”을 쓸지, “baseline continuation”을 쓸지, “optimal recovery”를 쓸지에 따라 정책 순위가 바뀔 수 있습니다. 따라서 이는 단순 회계수정이 아니라 **terminal value model을 추가하는 것**입니다.

### 신규 release를 막고 모든 released order를 끝까지 drain

cutoff \(H\)에서 신규 주문 release를 중지한 뒤 이미 release된 주문이 모두 완료될 때까지 simulation을 계속합니다. 이때 full eventual tardiness

\[
L_i=q_i r_i(C_i-d_i)^+
\]

를 모두 관측할 수 있습니다.

Simio DMV 예와 FlexSim terminating-system 예가 정확히 “arrivals stop → last entity served → stop” 구조를 보여 줍니다. citeturn414648search3turn414648search8 DJSS 연구에서 평가 대상 job들이 끝날 때까지 run을 연장하는 패턴도 동일한 논리를 사용합니다. citeturn517590search3turn588709view2

장점은 terminal estimator가 필요 없고 full completion outcome을 직접 관측한다는 것입니다. 단점은 귀사의 다른 비용항—truck wages, fuel, depreciation, inventory holding, line stoppage—도 run-out 중 계속 발생시키면 “8.6일 운영비”에서 “8.6일까지 release된 workload를 모두 청산하는 비용”으로 objective가 바뀐다는 점입니다. 반대로 tardiness만 run-out에서 세고 다른 비용을 끄면 ledger 내부의 경제적 일관성이 깨질 수 있습니다. 따라서 run-out은 매우 강력하지만 **objective의 시간범위를 재정의**합니다.

### fixed cohort를 정해 그 cohort만 평가

예를 들어 release time이 \(H-c\) 이전인 주문만 cohort \(J^\*\)로 정의하고, 각 정책에서 동일한 주문 ID를 평가합니다.

\[
J^\*=\{i:r_i^{release}\le H-c\}.
\]

그 뒤 cohort가 모두 끝날 때까지 run하거나, 적어도 cohort의 completion/tardiness를 별도 KPI로 기록합니다. DJSS의 “jobs 501–2500만 평가”와 같은 번호창 프로토콜은 이 설계의 직접적인 선례입니다. citeturn517590search6turn517590search3

장점은 정책이 horizon 근처에 어떤 job을 만들어내거나 완료시키는지에 따라 denominator가 바뀌는 문제를 줄인다는 것입니다. 특히 OTIF도

\[
OTIF^\*
=
\frac{\sum_{i\in J^\*}\mathbf 1(C_i\le d_i)}
{|J^\*|}
\]

처럼 고정 denominator로 만들 수 있습니다.

단점은 cutoff \(c\)를 정해야 하며, 운영 마지막 부분의 실제 workload를 KPI에서 제외할 수 있다는 점입니다. 따라서 cohort 분석은 “전체 8.6일 운영성과”가 아니라 “충분한 follow-up을 가진 주문집단 성과”라는 해석이 맞습니다.

### censoring-aware 통계를 ledger 옆에 병행 보고

completion time을 \(T_i=C_i-r_i^{release}\)라 하고, 종료 시 미완료면 \(T_i>H-r_i^{release}\)인 right-censored observation으로 저장할 수 있습니다. 생존분석에서는

\[
Y_i=\min(T_i,\tau_i),\qquad
\delta_i=\mathbf 1(T_i\le \tau_i)
\]

로 관측시간과 event indicator를 저장합니다. SAS 문서가 설명하듯 censoring을 단순 누락해서는 안 됩니다. citeturn988203search0

실무적으로는 ledger와 함께 최소한 다음을 내는 것이 좋습니다: 종료시 open order 수, 그중 overdue 수, open overdue quantity, accrued lateness lower bound

\[
LB_H=\sum_{i:C_i>H}q_i r_i(H-d_i)^+,
\]

그리고 completion-time Kaplan–Meier curve 또는 censoring-adjusted completion probability입니다. Kaplan–Meier 사용 자체는 표준 survival-analysis 방법입니다. citeturn988203search0turn988203search3

다만 censoring-aware 통계는 **원장의 잘못된 incentive를 고치지는 않습니다.** 단지 “왜 completion-only KPI가 이상한가”를 진단하고 투명하게 보여 줍니다. 따라서 수정안 5는 1–4 중 하나와 병행하는 보조장치이지 대체재가 아닙니다.

## 기존 ledger와의 비교 가능성, 15개 seed 감사, 권고

기존 baseline과의 비교 가능성을 지키려면 **원장을 덮어쓰지 말고 병렬 원장을 추가**하는 것이 가장 안전합니다. 각 run에서 최소 세 값을 동시에 저장하십시오.

\[
\text{Legacy tardiness}
=
\sum_i q_i r_i(C_i-d_i)^+\mathbf 1(C_i\le H),
\]

\[
\text{Accrued-to-H tardiness}
=
\sum_i q_i r_i[\min(C_i,H)-d_i]^+,
\]

\[
\text{Open overdue liability at H}
=
\sum_{i:C_i>H} q_i r_i(H-d_i)^+.
\]

세 번째 값은 정확히

\[
\text{Accrued-to-H}
-
\text{Legacy}
\]

입니다. 이 등식은 귀사의 비용정의에서 직접 도출됩니다. 따라서 새 code path를 검증하기도 쉽습니다.

기존 benchmark 보고서는 그대로 유지하되 “Legacy Total Cost”와 “Horizon-consistent Total Cost”를 동시에 보고하면 과거 실험과 완전히 연결됩니다. 새 정책을 옛 baseline과 비교할 때도 두 ledger 모두 같은 random seed에서 재계산하면 됩니다. 과거 raw event log가 남아 있어 종료시 open-order 상태를 복원할 수 있다면 baseline rerun 없이 accrued liability를 소급계산할 수 있습니다. raw event log가 없고 completion-only aggregate만 남아 있다면 그 소급복원은 **not found / 불가능**합니다. 필요한 상태정보가 원래 저장되지 않았기 때문입니다.

15 paired seeds는 원장을 바꾸지 않고도 먼저 감사할 수 있습니다. 각 seed \(s\)에 대해 기존 비용차이 \(\Delta L_s^{old}\), OTIF 차이, 그리고 각 정책 종료시의 \(N_{\text{open,late}}\), open-late quantity, \(\sum q_ir_i(H-d_i)^+\)를 추출하십시오. 특히 다음 세 집합을 따로 보십시오.

\[
A_s=\{i:\text{old policy에서 }C_i>H,\ \text{new에서 }d_i<C_i\le H\},
\]

\[
B_s=\{i:\text{두 정책 모두 }C_i>H\},
\]

\[
C_s=\{i:\text{두 정책 모두 }C_i\le H\}.
\]

현재 의심한 메커니즘이 맞다면 \(A_s\)의 주문들이 새 정책에서 **legacy tardiness를 새로 발생**시키면서 동시에 일부 주문 completion을 개선해야 합니다. 반대로 비용차이가 주로 \(C_s\)에서 발생한다면 “미완료 주문 zero penalty”는 전체 설명이 아닙니다. 이 분해는 기존 ledger를 전혀 변경하지 않고 할 수 있습니다.

“비용증가가 큰 seed일수록 OTIF 개선이 작았다”는 사실도 흥미롭지만 단독으로는 메커니즘 증명이 아닙니다. OTIF는 binary threshold statistic이고 tardiness cost는 delay magnitude×quantity×rate이므로, 한두 개 대형 late order가 비용을 크게 움직일 수 있고 OTIF는 주문 수 기준으로 거의 움직이지 않을 수 있습니다. 따라서 seed별 상관보다 **order-level transition table**이 더 직접적인 감사 증거입니다.

귀사 조건에서는 우선순위를 다음처럼 권합니다. 메인 원장은 **수정안 1: open overdue order의 지각비용을 시간별 accrual**로 바꾸는 것이 가장 덜 파괴적입니다. 완료된 주문의 비용은 기존식과 정확히 같고, 종료 시 미완료 주문만 “이미 발생한 지각”을 반영하기 때문입니다. 그 위에 **수정안 5 censoring diagnostics**를 항상 병행하십시오. 정책의 full eventual impact가 중요한 별도 benchmark에서는 **수정안 3+4**, 즉 release cutoff cohort를 정하고 신규 release를 닫은 뒤 그 cohort를 drain하여 full tardiness를 측정하는 것이 가장 강한 검증 실험입니다. terminal expected-completion penalty는 run-out이 너무 비싸거나 horizon 이후 continuation 자체를 평가해야 할 때 2차 선택이 적절합니다.

| 귀사에 대한 권고 | 근거가 되는 주된 출처 |
|---|---|
| 메인 finite-horizon ledger를 \(q_ir_i[\min(C_i,H)-d_i]^+\)로 변경 | Yang, Xu & Wang (2021, *Sensors*), unfinished-job incremental tardiness reward; OR-Gym backlog per period; MIT Beer Game backlog per week. citeturn338211search5turn182317search0turn182317search6 |
| legacy ledger는 그대로 보존하고 새 ledger를 병렬 산출 | DES 교과서의 “성과정의와 종료규칙은 연구목적에 맞춰 명시” 원칙; Banks et al. citeturn354417view1 |
| 검증용 benchmark는 cutoff 후 신규 release를 막고 cohort를 모두 완료 | Simio run-until-empty 예; FlexSim terminating-system 예; Branke et al. (2011) DJSS 프로토콜; Park et al. (2017). citeturn414648search3turn414648search8turn517590search3turn588709view2 |
| run-out이 불가능하면 terminal expected tardiness/value를 추가 | Pardo et al. (2018, ICML) truncation 시 future value bootstrap; Heo et al. (2025, *Processes*) estimated tardiness. citeturn598472search2turn588709view3 |
| OTIF와 함께 open overdue count/quantity, accrued lower bound, right-censoring-aware completion statistics를 보고 | SAS/STAT survival-analysis guidance on right censoring. citeturn988203search0 |
| 15 paired seeds는 원장 변경 전에 order-level \(A_s,B_s,C_s\) 분해로 감사 | 이 분해 자체는 귀사 ledger 식에서의 수학적 진단; common termination/cohort 설계의 문헌적 배경은 DJSS와 terminating-simulation 문헌. citeturn517590search3turn354417view1 |