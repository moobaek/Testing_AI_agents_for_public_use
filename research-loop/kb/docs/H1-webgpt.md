---
id: H1-webgpt
question_id: H1
domain: logistics
source: webgpt
title: 지각 비용 가설 · 연구자료 — 지평 끝 효과 · 미완료 작업의 지각 정의 · 기간 누적 비용 · 우측 절단
origin: tools/claude-dev/v1309-late-cost-censoring-research (무백 11-28 08:41)
---
# H1 · 웹 GPT 딥리서치 원문

- 채팅: https://chatgpt.com/c/6b0a15a7-2c74-83ec-bc01-5e5b603c3fd2
- 내보내기: 2026-11-28 09:43 KST (마크다운)

---

# 유한 시뮬레이션 종료시점에서 미완료 주문의 지연비용이 사라지는 문제: OR·스케줄링·재고·시뮬레이션·생존분석 문헌의 처리법

## 핵심 결론과 이 문제의 이름

질문의 현상에 딱 하나의 보편적 표준 명칭이 붙어 있는 것은 **찾지 못했다(not found)**. 다만 서로 다른 문헌이 같은 구조를 네 가지 언어로 다룬다. 생산계획·rolling-horizon 문헌에서는 **end effect**, **end-of-horizon effect**, 또는 **truncated-horizon effect**라고 부르고, 통계에서는 완료시점이 관찰창 뒤에 남는 경우를 **right censoring**, 그 미완료 건을 아예 분석에서 빼면 **right truncation**이라고 한다. 시뮬레이션 방법론에서는 **terminating simulation의 종료조건/clean-out 문제** 또는 고정 시간 종료 때문에 아직 시스템 안에 남은 entity를 어떻게 처리하느냐의 문제로 다룬다. 완료된 작업에 대해서만 \(T_j=\max(C_j-d_j,0)\)를 계산하는 동적 job-shop 연구에서는 이를 대개 별도의 이름으로 명명하지 않고, 측정대상 job set과 run termination rule을 설계해 회피한다. Fisher, Ramdas & Zheng(2001, *Management Science*)은 짧은 planning horizon이 장기적으로 잘못된 결정을 유발하는 것을 명시적으로 “end-effects”라고 부른다. van den Heuvel & Wagelmans(2005, *Operations Research Letters*)도 “end-effect/truncated horizon effect”라는 용어를 쓴다. citeturn450872search0turn450872search2  
URLs: https://doi.org/10.1287/mnsc.47.5.679.10485 ; https://doi.org/10.1016/j.orl.2004.10.001

통계적 분류는 더 정확하다. 주문 \(j\)의 실제 완료시각을 \(C_j\), 시뮬레이션 종료를 \(H\)라 하면 관측되는 것은
\[
Y_j=\min(C_j,H),\qquad
\delta_j=I(C_j\le H).
\]
\(\delta_j=0\)인 주문은 \(C_j>H\)라는 사실만 아는 **우측 검열(right-censored)** 관측이다. Kaplan & Meier(1958, *Journal of the American Statistical Association*)가 다룬 고전적 관측형식이 바로 \(t_i=\min(T_i,L_i)\)이다. 반대로 미완료 주문을 데이터셋에서 버리고 완료 주문만 남기면 그것은 censoring을 적절히 보존한 것이 아니라 **right truncation/selection**이 된다. Kaplan & Meier의 원 논문과 NIST의 정의가 이 구분을 뒷받침한다. citeturn273449search0turn273449search2turn974921search12  
URLs: https://doi.org/10.1080/01621459.1958.10501452 ; https://www.itl.nist.gov/div898/handbook/apr/section1/apr131.htm

귀하의 OTIF와 tardiness ledger 사이의 비대칭은 특히 중요하다. due date가 \(d_j\le H\)인 주문에 대해 “due date까지 완료했는가”라는 binary outcome은 종료시점 \(H\)에서 이미 완전히 알려져 있다. 미완료 주문도 \(d_j<H<C_j\)이면 **on-time이 아님이 확정**되어 있기 때문이다. 반면 eventual tardiness \(T_j=\max(C_j-d_j,0)\)는 \(C_j\)가 아직 관찰되지 않아 우측 검열되어 있다. 따라서 현재 ledger는 OTIF에서는 미완료 주문을 실패로 세면서, tardiness에서는 동일 주문을 0으로 세는 서로 다른 estimand를 혼합한다. 스케줄링의 표준 tardiness 정의는 \(T_j=\max(C_j-d_j,0)\)이며 완료시각 \(C_j\)를 필요로 한다. Pinedo의 표준 교재와 동적 job-shop 문헌의 survey가 이 정의를 사용한다. citeturn911212search0turn911212search6  
URL: https://doi.org/10.1007/978-3-319-26580-3

**가장 중요한 구분은 “무엇을 추정하려는가”이다.** 문헌상 세 estimand는 동일하지 않다.

\[
\text{finite-horizon accrued cost}
\neq
\text{eventual total tardiness}
\neq
\text{terminal continuation value}.
\]

첫 번째는 \(0\)부터 \(H\)까지 실제로 누적된 비용, 두 번째는 각 주문이 언젠가 완료될 때까지의 최종 tardiness, 세 번째는 \(H\) 이후 상태가 미래에 낳을 비용의 가치이다. finite-horizon objective에 continuation value를 붙이는 것은 rolling-horizon/finite-horizon 최적화에서 정석적인 구조이고, 단순히 \(H\)에서 잘라 미래 영향을 0으로 만드는 것은 end effect를 유발할 수 있다. Baker & Peterson(1979, *Management Science*)은 rolling schedule에서 terminal conditions가 성능을 크게 개선할 수 있음을 보였고, Lee & Denardo(1986, *Mathematics of Operations Research*)는 finite planning horizon으로 인한 error를 미래 정보의 가치와 연결해 분석했다. citeturn990108view0turn990108view1  
URLs: https://doi.org/10.1287/mnsc.25.4.341 ; https://doi.org/10.1287/moor.11.3.423

## 유한·rolling horizon의 terminal condition과 end effect

**확립된 결과.** Rolling-horizon 계획에서는 horizon 끝의 재고·backlog·setup 상태를 무가치하다고 두면 마지막 몇 기간의 결정이 왜곡될 수 있다. Fisher, Ramdas & Zheng(2001)은 dynamic lot sizing에서 종료재고 \(I_T\)에 가치 \(V(I_T)\)를 부여하여 end effect를 완화하는 방법을 제안했고, 짧은 horizon에서 “ending inventory를 0으로 유도”하는 관행이 장기 setup cost 또는 stockout을 악화시킬 수 있음을 보였다. 목적함수 구조는 개념적으로
\[
\min_\pi E\left[\sum_{t=0}^{H-1} c(X_t,A_t)+V_H(X_H)\right]
\]
이며 \(V_H\)가 terminal/salvage/continuation value이다. citeturn450872search0  
URL: https://doi.org/10.1287/mnsc.47.5.679.10485

Baker & Peterson(1979)은 rolling schedule을 “여러 기간 문제를 풀고 첫 기간 결정만 실행한 뒤 다시 푸는” 절차로 정의하며, 그들의 quadratic model에서는 horizon을 늘리면 성능이 단조 개선되고 terminal conditions가 rolling schedule 성능을 크게 개선할 수 있다고 분석했다. Lee & Denardo(1986)는 dynamic lot-size model에서 horizon truncation error에 대한 bound를 도출했으며, bound가 크면 더 먼 미래 demand forecast를 포함해 horizon을 늘리는 것이 가치가 있을 수 있다고 제시한다. 이 두 결과는 “끝 상태를 공짜로 취급하지 말라”는 일반 원리의 강한 이론적 근거다. citeturn990108view0turn990108view1  
URLs: https://doi.org/10.1287/mnsc.25.4.341 ; https://doi.org/10.1287/moor.11.3.423

**표준적인 대응책은 하나가 아니라 세 계열**이다. 첫째 terminal value/terminal penalty를 둔다. 둘째 look-ahead horizon을 실제 평가 horizon보다 더 길게 둔다. 셋째 terminal inventory/backlog constraint를 둔다. van den Heuvel & Wagelmans(2005)는 rolling-horizon lot sizing에서 end effect를 명시적으로 다루며 미래 demand 정보의 사용을 비교하고, Ghate & Smith(2009, *Manufacturing & Service Operations Management*)는 backlogging을 허용하는 infinite-horizon production problem에서 finite-horizon truncation과 minimum forecast horizon을 분석한다. 따라서 “8.6일까지만 계산하고 \(H\) 이후 WIP/backlog 가치가 0”인 평가는 rolling-horizon 관점에서는 전형적인 terminal-value omission이다. citeturn450872search2turn450872search6  
URLs: https://doi.org/10.1016/j.orl.2004.10.001 ; https://doi.org/10.1287/msom.1080.0218

귀하의 경우 finite-horizon cost를 진짜 estimand로 삼는다면 \(H\) 이후의 **실제 미래 tardiness 전부**를 억지로 넣는 것은 오히려 estimand를 바꾼다. 대신 \(0\!:\!H\) 동안 누적된 late backlog 비용을 정확히 기록하고, 정책이 \(H\) 이후에도 계속 운영될 경제적 가치까지 비교하려면 별도의 \(V_H(X_H)\)를 붙이는 것이 문헌 구조와 맞는다. “terminal penalty를 얼마로 해야 하는가”에 대한 보편적 수치는 **not found**이며, 이는 모델의 경제적 비용구조나 근사 continuation value에 따라 달라진다. Fisher et al.이 바로 ending-state valuation을 모델링 문제로 취급한다. citeturn450872search0

## 미완료 작업과 tardiness objective

**확립된 정의.** 스케줄링에서 job \(j\)의 lateness와 tardiness는
\[
L_j=C_j-d_j,\qquad
T_j=\max(C_j-d_j,0),
\]
weighted total tardiness는
\[
\sum_j w_jT_j
\]
로 정의된다. 여기서 \(C_j\)는 job이 시스템을 떠나는 완료시각이다. 따라서 \(H\)에서 미완료인 job에는 “진짜 \(T_j=0\)”가 정의되는 것이 아니라, **아직 \(C_j\)를 관측하지 못했다**고 보는 것이 수학적으로 자연스럽다. Pinedo의 표준 scheduling 교재와 dynamic scheduling survey가 이 정의를 사용한다. citeturn911212search0turn911212search6  
URL: https://doi.org/10.1007/978-3-319-26580-3

동적 job-shop 연구에서 흔한 실험설계는 calendar-time \(H\)에서 completed jobs만 자르는 것보다, **정해진 수의 완료 job을 모은 뒤 그 집합을 평가**하는 것이다. 예를 들어 Nguyen et al. 계열의 automated dispatching-rule 연구는 warm-up 후 기록할 job collection \(\mathbb C\)를 정하고 그 job들의 \(C_j\), flowtime, tardiness를 계산하며, 관련 연구는 “warm-up 500 jobs 후 다음 2,000 completed jobs” 같은 방식을 사용한다. 또 일부 동적 job-shop simulation은 2,200 jobs가 완료될 때 종료하고 앞 200 completed jobs를 warm-up으로 버린다. 이 설계는 “긴 job이 horizon에 걸려서 아예 metric에서 사라지는” calendar cutoff 문제를 피하려는 실무적 방법이지만, steady-state completed-job sampling 자체가 모든 목적에 보편적으로 올바른 것은 아니다. citeturn911212search8turn686181search9

또 다른 직접적인 설계는 **도착을 멈춘 뒤 모두 완료할 때까지 run-out**하는 것이다. 동적 job-shop DSS 연구의 한 예는 5,000 orders를 생성한 뒤 “all orders were produced”될 때 run을 끝내며, 같은 주문을 각 rule에 주어 one-to-one comparison을 했다. 이것은 eventual tardiness를 알고 싶은 경우에 논리적으로 가장 깨끗한 방법이다. 다만 arrivals를 멈춘 뒤 시스템이 비워지는 구간은 정상 운영보다 부하가 낮아지므로, 그 run-out 구간에서 새 arrivals에 대한 운영 KPI까지 계산해서는 안 된다. citeturn686181search5turn597666search8

귀하의 현재 규칙
\[
\text{cost}_j=
I(C_j\le H)\,q_jr_j\max(C_j-d_j,0)
\]
은 scheduling literature의 \(\sum w_jT_j\)도 아니고, finite-horizon accrued tardiness도 아니다. 이미 늦은 채 \(H\)에 남은 주문을 0으로 만드는 **completion-contingent truncated objective**다. 이 정확한 식을 표준 objective로 추천하는 scheduling 문헌은 **not found**다. 완료된 job만으로 평균 tardiness를 계산하는 연구는 있으나, 그것을 “미완료 job의 tardiness가 0”이라는 경제적 비용 정의로 정당화하는 근거는 찾지 못했다. citeturn911212search6turn686181search3

## backorder·backlog의 시간누적 비용과 completion-based tardiness

재고이론에서 backorder 비용은 오랫동안 두 종류로 구분돼 왔다. 하나는 stockout incident당 또는 unit short당 비용이고, 다른 하나는 **unit × time**에 비례하는 비용이다. Hadley & Whitin(1961, *Management Science*, “A Family of Inventory Models”)은 stockout cost가 fixed cost per unit out of stock과 “time out of stock에 비례하는 variable cost”를 함께 가질 수 있는 모형을 분석했다. 현대 inventory notation에서도 \(b\)를 dollars per unit per unit time의 backorder rate로 두고 비용률을 \(bB(t)\)로 쓰는 것이 표준적이다. citeturn346430search2turn346430search0  
URL: https://doi.org/10.1287/mnsc.7.4.351

귀하의 문제와 직접 연결되는 sample-path identity가 있다. 주문 \(j\)의 수량을 \(q_j\), due date를 \(d_j\), 완료시각을 \(C_j\), 단위·시간당 penalty rate를 \(b_j\)라 하고 늦은 미완료 backlog를
\[
B_{\text{late}}(t)=\sum_j q_j I(d_j<t<C_j)
\]
라 두면, 모든 주문이 최종 완료될 때까지 적분할 경우
\[
\int_0^\infty\sum_j b_jq_j I(d_j<t<C_j)\,dt
=
\sum_j b_jq_j(C_j-d_j)^+
=
\sum_j b_jq_jT_j .
\]
이 등식은 새로운 경험적 주장이라기보다 indicator integral의 직접적인 수학적 전개다. inventory/queueing에서 “area under number-in-system/backlog curve = accumulated waiting time”이라는 같은 sample-path 원리가 Little’s Law의 기하학적 증명에 쓰이며, inventory theory는 backorder cost를 \(b\times\) average backlog로 표현한다. citeturn346430search9turn346430search1

이 항등식의 유한 horizon 버전은
\[
C^{\text{accrued}}_H
=
\int_0^H\sum_jb_jq_j I(d_j<t<C_j)\,dt
=
\sum_jb_jq_j\bigl[\min(C_j,H)-d_j\bigr]^+.
\]
따라서 \(H\)에서 아직 open이지만 이미 due date를 지난 주문은
\[
b_jq_j(H-d_j)
\]
만큼의 **이미 누적된 비용**을 갖는다. 이 metric은 귀하가 지적한 “unfinished orders look free” 현상에 면역이다. 왜냐하면 completion event가 발생해야만 비용을 인식하는 것이 아니라 late backlog가 존재하는 매 시간 비용이 누적되기 때문이다. inventory literature의 linear backorder cost가 바로 이 형태이며, Gavish & Graves(1980, *Operations Research*)도 linear holding cost와 linear backorder cost의 continuous-review production/inventory model을 사용한다. citeturn346430search3turn346430search1  
URL: https://doi.org/10.1287/opre.28.5.1228

다만 **등가성은 조건부**다. \(b_jq_jT_j\)라는 최종 tardiness penalty가 정말로 “늦은 매 시간 선형으로 누적되는 손해”라면 시간누적 backlog cost와 eventual completion-based tardiness는 모든 주문이 끝난 뒤 정확히 같다. 반대로 실제 계약이 “완료 순간에만 특정 비선형 벌금”, fixed late fee, grace period, cap, nonlinear escalation 등을 부과한다면 일반적인 equivalence는 성립하지 않는다. Hadley–Whitin이 fixed-per-stockout와 time-proportional shortage cost를 별개 구성요소로 둔 이유도 이 경제적 차이 때문이다. citeturn346430search2turn346430search8

따라서 **귀하의 비용률이 이미 \((ticks\ late)\times quantity\times unit\ rate\)로 선형**이라면 가장 자연스러운 finite-horizon ledger는 completion 때 한 번 몰아 찍는 대신 매 tick 또는 적분형으로 late backlog cost를 accrue하는 것이다. 이것은 최종까지 run-out했을 때 기존 completion-based formula와 수학적으로 같은 총액을 주면서, \(H\)에서 잘린 경우에는 이미 발생한 lateness를 0으로 만들지 않는다. 이 결론은 위 항등식에서 직접 도출한 것이며, 특정 논문이 귀하의 정확한 automotive simulation ledger를 제안했다는 의미는 아니다. citeturn346430search2turn346430search9

## right censoring, Kaplan–Meier와 restricted mean

eventual completion time 또는 flow time이 관심대상이라면, \(H\)에 남은 주문은 통계적으로 right-censored data다. Kaplan–Meier estimator는 각 event time에서 risk set을 이용해 survival function
\[
S(t)=P(T>t)
\]
을 비모수적으로 추정하며, censoring이 있는 경우에도 censored observations를 버리지 않는다. Kaplan & Meier(1958)의 product-limit estimator가 표준 출발점이다. citeturn273449search0turn273449search3  
URL: https://doi.org/10.1080/01621459.1958.10501452

시뮬레이션 문헌에도 censored simulation output을 명시적으로 다룬 연구가 있다. Kleijnen, Vonk Noordegraaf & Nielen(2001, *Proceedings of the Winter Simulation Conference*)은 fixed-time horizon 안에서 event가 발생하지 않아 output이 censored 되는 simulation을 다루며, censored continuous output에 naive OLS를 쓰면 bias가 생길 수 있다고 설명하고 logit, Tobit, survival-analysis 계열을 대안으로 논의한다. 이는 “시뮬레이션 output도 censoring 문제를 가질 수 있다”는 직접적인 simulation-methodology 근거다. citeturn990108view2turn562390view0  
URL: https://informs-sim.org/wsc01papers/063.PDF

평균 completion/flow time을 horizon 안에서만 비교하려면 **restricted mean survival time(RMST)**가 특히 자연스럽다:
\[
\operatorname{RMST}(\tau)
=
E[\min(T,\tau)]
=
\int_0^\tau S(u)\,du.
\]
이는 \(\tau\)까지 survival curve 아래 면적이며, censoring이 있는 time-to-event 자료에서 명확한 finite-window estimand다. 반대로 “eventual unrestricted mean”은 tail이 충분히 관찰되지 않으면 비모수적으로 안정적으로 추정할 수 없다. RMST는 그 문제를 피하기 위해 \(\tau\)를 사전에 정한다. citeturn605954search5turn605954search10

귀하의 tardiness에는 completion time보다 **late-duration**을 survival variable로 잡는 방식도 가능하다. 예를 들어
\[
D_j=(C_j-d_j)^+
\]
이고 \(C_j>H>d_j\)이면 \(D_j>H-d_j\)라는 우측검열 정보가 있다. 하지만 due dates, release times, order quantities, product classes가 서로 다르고 time-varying congestion이 존재하면 단순 pooled KM가 iid homogeneous sample이라는 해석은 약해질 수 있다. censoring-aware estimator가 자동으로 operational comparability를 보장하는 것은 아니다. 특히 정책별로 completion dynamics가 달라지고 release-time cohort가 섞이면 stratification, covariate adjustment, fixed cohort 같은 설계가 필요하다. Kaplan–Meier의 고전적 정당화도 event time과 censoring mechanism의 적절한 독립성 조건을 전제로 한다. citeturn273449search7turn617437search3

중요하게도 **survival analysis는 finite-horizon cost ledger의 필수 수정법이 아니다**. 비용이 “\(H\)까지 실제 누적된 비용”이면 \(\sum bq[\min(C,H)-d]^+\)는 완전히 관찰된 quantity라 censoring correction이 필요 없다. survival analysis는 “\(H\) 뒤의 eventual completion time이나 eventual tardiness distribution”을 추론하려 할 때 필요하다. 이 구분은 RMST의 정의와 finite-horizon accrued-cost identity에서 직접 나온다. citeturn605954search10turn346430search1

## terminating·steady-state simulation, run-out과 fixed cohort

Law(2023, *Winter Simulation Conference*)는 terminating simulation을 사전에 정의된 자연스러운 event \(E\)가 run length를 정하는 simulation으로 정의한다. \(E\)는 system이 “cleaned out”되는 시점일 수 있으며, 영업시간이 끝난 뒤 마지막 고객까지 서비스하고 종료하는 예를 명시한다. 반대로 non-terminating simulation은 장기 정상상태가 관심이며 자연스러운 종료 event가 없다. citeturn990108view3turn562390view1  
URL: https://www.informs-sim.org/wsc23papers/124.pdf

따라서 귀하의 8.6일이 “실제 계획/평가 기간 그 자체”라면 terminating finite-horizon experiment로 볼 수 있고, 그때 \(H\)의 시스템 상태가 performance measure 일부여야 한다. 반면 자동차 inbound logistics가 실제로는 계속 운영되는 시스템이고 8.6일은 계산 편의를 위한 window라면, methodological framing은 steady-state/long-run experiment에 더 가깝다. 제조시스템은 종종 steady-state simulation으로 다뤄지고 warm-up과 충분한 run length가 요구된다는 점은 Winter Simulation Conference output-analysis literature에서 반복적으로 강조된다. citeturn597666search7turn990108view3

**run-out/cool-down**은 arrivals 또는 평가대상 cohort 유입을 끊고 이미 들어온 entity가 끝날 때까지 simulation을 계속 돌리는 방식이다. Law의 “8시간 경과 + 시스템 empty” 종료조건이 가장 권위 있는 일반형이다. 교통·공급망 simulation 문헌에서는 “cool down”이라는 명칭도 쓰지만, 용어 자체는 simulation 전 분야에서 엄밀히 표준화돼 있지는 않다. 한 공급망 simulation 연구는 warm-up, reference, cool-down period를 두고 reference-period 물품이 모두 시스템을 나갈 때까지 cool-down을 수행해 비교 가능성을 확보한다. “cool-down”을 보편적 공식 용어로 규정한 고전 표준은 **not found**다. citeturn597666search8turn316193search0

귀하에게 가장 깔끔한 cohort design은 예를 들어 cutoff \(A<H\)를 정하고, \(r_j\le A\)인 주문만 평가 cohort로 고정한 뒤 \(A\) 이후 신규 평가 cohort 유입을 중단하거나, 전체 simulation은 계속하더라도 해당 cohort가 충분히 완료될 때까지 추적하는 것이다. 이렇게 하면 policy A와 B가 동일한 주문 cohort를 비교하고 horizon 말미의 “완료할 시간이 적었던 주문” 구성이 달라지는 문제를 줄인다. “fixed cohort”라는 정확한 명칭을 dynamic job-shop 표준문헌에서 보편적 용어로 사용한 사례는 **not found**지만, 동일 주문을 각 rule에 주고 모두 완료할 때까지 run하는 실험은 실제 scheduling 연구에 존재한다. citeturn686181search5turn597666search8

다만 run-out은 **어떤 KPI를 계산하느냐**가 중요하다. arrivals를 멈추면 run-out 구간의 congestion이 비정상적으로 감소하므로 그 구간의 truck utilization, queue length, plant starvation 같은 정상운영 KPI를 그대로 평균내면 다른 종류의 bias를 만들 수 있다. 반면 cutoff 이전에 발생한 cohort의 완료시각과 eventual tardiness를 회수하기 위해 run-out을 쓰는 것은 terminating-study 논리와 일치한다. 즉 “관찰 기간은 \(0\!:\!A\), 완료 추적 기간은 그 이후”로 역할을 분리해야 한다. Law의 clean-out terminating example이 이 설계 원리를 뒷받침한다. citeturn990108view3

## common random numbers, paired comparison과 censored outcome

Common random numbers(CRN)은 두 정책에 동일한 stochastic inputs를 정렬해 **차이의 분산을 줄이기 위한** variance-reduction 기법이다. Glasserman & Yao(1992, *Management Science*)는 CRN의 효율성이 두 시스템 response의 monotonicity와 dependence 구조에 달려 있음을 분석했고, Nelson & Matejcik(1995, *Management Science*)은 CRN을 이용한 simulation multiple-comparison/selection 절차를 제시했다. CRN은 comparison을 더 정밀하게 만들 수 있지만, 잘못 정의된 performance measure의 bias를 없애지는 않는다. citeturn273449search9turn273449search6  
URLs: https://doi.org/10.1287/mnsc.38.6.884 ; https://doi.org/10.1287/mnsc.41.12.1935

따라서 15개 seed pair에서
\[
\Delta_i=Y_{i,\text{new}}-Y_{i,\text{base}}
\]
를 만들어 paired mean과 paired CI를 쓰는 것은 일반적인 CRN 분석과 부합하지만, \(Y\) 자체가 “완료된 tardy orders만 비용 인식”이라는 censoring-sensitive quantity라면 \(\Delta_i\) 역시 그 estimand의 문제를 그대로 상속한다. Kleijnen et al.은 censored simulation output에서 ordinary regression analysis가 bias를 낼 수 있고 CRN이 likelihood/dependence를 추가로 바꾼다고 명시한다. citeturn273449search6turn990108view2

completion time 자체를 정책 간 paired censored outcome으로 비교하려면 **pair dependence를 보존하는 survival method**가 필요하다. Su et al.(2010, *Computational Statistics & Data Analysis*)은 paired right-censored data에서 \(X_{ik}=\min(T_{ik},C_{ik})\)와 censoring indicator를 사용하면서 within-pair correlation을 반영한 Kaplan–Meier 기반 비교법을 개발했다. Jung et al. 계열의 paired survival work도 integrated Kaplan–Meier difference와 paired covariance를 명시적으로 처리한다. 독립 두 표본용 standard error를 그대로 쓰면 paired dependence를 무시하게 된다. citeturn617437search3turn617437search2  
URL: https://doi.org/10.1016/j.csda.2010.10.001

귀하의 CRN에는 중요한 추가 장점이 있다. 같은 seed에서 같은 demand/order realization을 생성할 수 있다면 **order ID별 matched cohort**를 유지해 \(C_j^A\)와 \(C_j^B\)를 같은 주문 단위로 대응시키는 것이 가능하다. 다만 한 정책에서는 주문이 완료되고 다른 정책에서는 \(H\)에 censored일 수 있으므로 단순한 paired difference \(C_j^A-C_j^B\)는 일부 pair에서 관측되지 않는다. censored paired-data 문헌은 이런 경우를 위한 별도 test/estimator가 필요함을 보여준다. “CRN + ordinary paired t-test on completed orders only”가 censoring을 자동 교정한다는 근거는 **not found**다. citeturn605954search8turn617437search0

마지막으로 귀하가 관찰한 “cost increase가 큰 seed에서 OTIF gain이 작다”는 패턴은 현재 accounting rule과 일관될 수는 있지만, 그 패턴만으로 causal mechanism이 증명되지는 않는다. 정확히 이 automotive dispatch setting에서 그러한 seed-level negative association을 이 horizon artifact의 진단검사로 정립한 문헌은 **not found**다. 적절한 검증은 동일 15 seeds에 대해 현재 ledger, accrued-backlog ledger, 그리고 run-out eventual-tardiness ledger를 나란히 재계산해 \(\Delta\)의 부호와 rank ordering이 어떻게 달라지는지 보는 것이다. CRN literature가 정당화하는 것은 matched stochastic comparison이지 관찰된 상관관계의 인과해석이 아니다. citeturn273449search9turn273449search6

## 귀하의 사례에서 무엇이 “표준적 수정”인가

문헌 전체를 종합하면 **가장 표준적인 수정은 estimand에 맞게 종료조건과 terminal accounting을 명시적으로 바꾸는 것**이다. 단 하나의 universal fix는 없다. 그러나 귀하처럼 penalty가 선형 \((ticks\ late)\times quantity\times rate\)이고 8.6일의 finite-horizon operating cost를 평가하려는 경우에는, 완료시점 일괄 인식 대신 **late backlog의 시간누적 비용을 \(H\)까지 매 tick 인식**하는 것이 가장 직접적이고 문헌적으로도 가장 잘 정당화된다. 이때
\[
C_H^{late}
=\sum_j r_jq_j[\min(C_j,H)-d_j]^+
\]
를 쓰면 완료 job은 기존 비용과 같고, \(H\)에 open인 late job도 이미 발생한 lateness를 정확히 반영한다. 이것은 inventory의 per-unit-per-time backorder cost와 정확히 같은 구조다. citeturn346430search2turn346430search1

eventual total tardiness가 별도 KPI라면 가장 표준적인 simulation-design fix는 **fixed cohort + run-out/clean-out**이다. 예를 들어 due date 또는 release date가 cutoff 이전인 주문을 cohort로 고정하고 그 cohort가 모두 끝날 때까지 simulation을 연장하여 \(C_j\)를 실제로 관찰한다. 이후 tardiness는 표준식 \(\sum q_jr_j(C_j-d_j)^+\)로 계산한다. 이 KPI를 finite-horizon ledger와 합치지 말고 별도로 보고하는 것이 estimand를 명확히 한다. Law의 terminating/clean-out framework와 scheduling의 standard \(T_j\) 정의가 이 접근을 지지한다. citeturn990108view3turn911212search6

8.6일이 단순한 computational window이고 실제 시스템은 지속 운영된다면, 추가로 terminal value 또는 더 긴 look-ahead/rolling horizon을 적용해 \(H\)의 backlog·inventory·truck position을 미래비용 관점에서 평가하는 것이 표준적인 planning remedy다. 단순 terminal penalty의 계수를 임의로 정하는 것은 표준이 아니며, continuation value의 경제적 의미 또는 sufficiently long horizon에 대한 sensitivity analysis가 필요하다. citeturn450872search0turn990108view1

survival-analysis/KM/RMST는 **보조적 통계 fix**다. eventual completion/flow-time distribution을 finite observation window에서 추정해야 할 때 유용하지만, late backlog가 실제로 매 tick 비용을 발생시키는 경제모형이라면 censoring-aware survival estimator보다 먼저 ledger 자체를 accrued-cost 방식으로 고치는 것이 맞다. censoring을 무시한 completed-only mean은 피해야 한다. citeturn273449search0turn605954search10

| 귀하의 사례에 대한 권고 | supporting source |
|---|---|
| **주 cost ledger:** late open order에도 \(H\)까지 \(q_jr_j(H-d_j)^+\)를 누적. 즉 per-unit-per-time late-backlog cost로 변경 | Hadley & Whitin (1961), *Management Science*; Gavish & Graves (1980), *Operations Research* citeturn346430search2turn346430search3 |
| **eventual tardiness KPI:** 동일 cohort를 정하고 run-out하여 모두 완료시킨 뒤 \(T_j=(C_j-d_j)^+\) 계산 | Pinedo, *Scheduling*; Law (2023), WSC terminating/clean-out framework citeturn911212search0turn990108view3 |
| **rolling/continuous operation:** \(H\)의 backlog·inventory·fleet state에 terminal/continuation value를 두거나 look-ahead를 연장 | Baker & Peterson (1979); Fisher, Ramdas & Zheng (2001); Lee & Denardo (1986) citeturn990108view0turn450872search0turn990108view1 |
| **완료시간/flow-time 통계:** 미완료 주문을 0 또는 삭제하지 말고 right-censored로 기록; 필요 시 KM/RMST 사용 | Kaplan & Meier (1958); RMST 정의 citeturn273449search0turn605954search10 |
| **CRN paired analysis:** 동일 seeds는 유지하되, censored completion outcomes에는 paired-censoring-aware 방법 사용; completed-only paired t-test는 피함 | Glasserman & Yao (1992); Su et al. (2010) citeturn273449search9turn617437search3 |
| **현재 OTIF와 tardiness cost를 함께 해석:** OTIF는 due-date가 \(H\) 이전인 주문의 on-time status가 이미 알려진 반면 eventual tardiness는 censored이므로, 두 metric의 accounting horizon을 맞춰야 함 | Pinedo tardiness definition; Kaplan–Meier censoring framework citeturn911212search0turn273449search0 |