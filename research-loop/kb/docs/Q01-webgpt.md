---
id: Q01-webgpt
question_id: Q01
domain: logistics
source: webgpt
title: 차가 하차지에 머물 때 상하차 자리 혼잡 — 빈 복귀를 없애도 가용 차가 안 느는 이유
origin: 복귀 선택 실험(v1305) — 빈 복귀 점유 24.56%p 가 사라졌는데 가용 0대 틱은 90.35% → 90.16%, 상하차 자리 대기 약 1.7배
---
# Q01 · 웹 GPT 딥리서치 원문

- 채팅: https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1b78-0918-83ec-83c8-7a78f7f28ca1
- 내보내기: 2026-11-28 10:1x KST (마크다운)

---

# 자동차 인바운드 물류에서 “빈 복귀 제거 후 도크 대기 증가” 패턴의 해석

## 결론 요약

귀 실험의 패턴은 문헌과 상당히 일관됩니다. 다만 **“트럭이 병목이었다가 도크가 병목으로 바뀌었다”라고 현재 집계치만으로 단정할 수는 없습니다.** 문헌이 더 강하게 지지하는 해석은, 강제 depot 복귀를 없애면 차량의 비생산 이동이 줄어 차량이 더 빨리 다음 작업에 투입될 수 있고, 그 결과 **도크로 들어오는 유효 도착률과 방문 횟수가 증가하여 대기·혼잡이 다른 자원으로 전이될 수 있다**는 것입니다. 자동차 물류 연구는 실제로 밀크런의 시간창, cross-dock 처리능력, dock-door 배정, 트럭 도착 스케줄을 별개의 핵심 제약으로 다룹니다. Wirth & Emde의 자동차 공장 연구는 도어 배정과 시간창 관리가 구내 혼잡에 큰 영향을 준다고 보고하며, 실제 자동차 공장에서는 다수의 트럭이 먼저 주차장에서 기다린 뒤 도크로 호출되는 운영이 흔하다고 기술합니다. citeturn215919search0turn215919search6  
[Wirth & Emde, 2018, *Computers & Industrial Engineering*, DOI](https://doi.org/10.1016/j.cie.2018.09.023)

귀 결과에서 특히 중요한 것은 세 수치의 조합입니다. **빈 복귀 시간 −24.6 percentage points, trips +18%, dock wait 약 1.7×, zero-idle-fleet 약 90% 유지**라는 조합은 “24.6%p가 자유로운 여유 용량으로 변했다”는 뜻이 아닙니다. 차량이 빈 복귀 대신 추가 운송과 도크 대기에 사용되었을 수 있기 때문입니다. 즉 `zero idle trucks`는 productive utilization이 아니라 단지 fleet availability가 거의 항상 0이라는 상태지표입니다. 차량시간을 `loaded travel + empty reposition + dock queue + dock service + material-wait + idle`로 분해해야만 생산적 활용 증가 여부를 알 수 있습니다. 이는 아래의 이벤트로그 검증으로 직접 판별할 수 있습니다.

또한 upstream component plant deliveries가 +26%~+172%로 크게 증가했으나 assembly deliveries가 +9%~+10%에 그친 것은 **가까운 ready load를 계속 잡는 정책이 네트워크 중간 단계의 움직임을 많이 생성하면서 최종 조립에 필요한 동시 부품 가용성을 같은 비율로 개선하지 못하는 현상**과 양립합니다. 동적 fleet-management 문헌은 바로 이 때문에 현재 비용 또는 거리만 최소화하는 myopic assignment보다 미래 수요와 차량 위치의 가치를 반영하는 정책이 더 우수할 수 있음을 반복해서 보여줍니다. 그러나 귀 집계치만으로 이것이 실제 원인이라고 확정할 수는 없습니다. citeturn465233search2turn465233search0turn465233search5

가장 먼저 할 일은 트럭 수를 더 늘리거나 도크 수를 더 늘리는 것이 아니라, **모든 truck-trip에 대해 “왜 이 운송이 선택되었는가”와 “선택 당시 downstream assembly shortage risk가 얼마였는가”를 기록하고, truck/dock/material-readiness 세 자원의 상태시간을 동시에 분해하는 것**입니다. 그 뒤 동일 seed의 paired interventions로 `+truck`, `+dock`, `perfect material readiness`, `look-ahead dispatcher`를 각각 단독 적용하면 어느 자원이 실제 marginal constraint인지 거의 직접 판별할 수 있습니다.

## 폐쇄형 밀크런, open tour, continuous dispatch와 삼각운송

### 서로 다른 네 개념을 구분해야 한다

표준 Vehicle Routing Problem에서는 각 vehicle route가 depot에서 시작하고 depot으로 돌아옵니다. 반면 **Open Vehicle Routing Problem(OVRP)** 은 마지막 고객 서비스 후 depot 복귀가 요구되지 않는 문제입니다. Sariklis & Powell은 OVRP를 이 차이로 정의합니다. citeturn772243search0turn772243search6  
Sariklis, D. & Powell, S. (2000), “A heuristic method for the open vehicle routing problem,” *Journal of the Operational Research Society* 51(5). [DOI](https://doi.org/10.1057/palgrave.jors.2600924)

하지만 귀 정책은 순수 OVRP와도 다릅니다. 귀 정책은 “route가 마지막 노드에서 끝난다”에서 멈추지 않고, **그 위치를 다음 의사결정 시점의 차량 상태로 넘겨 다음 ready load를 즉시 잡는 rolling continuous dispatch**입니다. OVRP는 보통 한 계획기간 내의 route termination 조건이고, continuous dispatch는 차량 위치가 다음 작업의 초기조건이 되는 동적 자원배분 문제입니다. Powell의 truckload dynamic-assignment 연구가 후자에 더 직접적입니다. citeturn465233search2turn465233search10  
Powell, W.B. (1996), “A Stochastic Formulation of the Dynamic Assignment Problem, with an Application to Truckload Motor Carriers,” *Transportation Science* 30(3), 195–219. [DOI](https://doi.org/10.1287/trsc.30.3.195)  
Yang, J., Jaillet, P. & Mahmassani, H. (2004), “Real-Time Multivehicle Truckload Pickup and Delivery Problems,” *Transportation Science*. [DOI](https://doi.org/10.1287/trsc.1030.0068)

**삼각운송/triangular dispatch 또는 backhaul**은 또 다른 개념입니다. 이는 outbound 또는 inbound leg를 완료한 뒤 원래 depot으로 공차 복귀하는 대신 다른 화물을 연결하여 삼각형 또는 다각형의 laden movement를 만드는 운영입니다. 반면 milk run은 여러 supplier/customer를 정해진 회차에 묶는 consolidation concept입니다. 따라서 “depot return을 없앴다”를 곧바로 “milk run을 open VRP로 바꿨다”라고 부르면 정확하지 않습니다.

### 자동차 산업에서 확인되는 실제 운영

자동차 인바운드에서 정기적 milk run은 확립된 관행입니다. Toyota의 공식 역사자료는 유럽과 북미 조달에서 **direct milk run을 표준 방식으로 채택**했다고 설명하며, 지역 supplier들을 정해진 schedule에 따라 순회 수거한다고 기록합니다. citeturn193186search2  
Toyota Motor Corporation, *75 Years of Toyota — Production Parts Logistics*: [Toyota 공식 자료](https://www.toyota-global.com/company/history_of_toyota/75years/data/automotive_business/production/logistics/production_parts/index.html)

유럽 자동차 업계의 직접 연구인 Meyer & Amberg는 공급자 milk run이 **round-trip milk run**일 수도 있고, 마지막 supplier 이후 LSP가 제3자 return freight를 확보하는 **open-tour milk run**일 수도 있다고 명시합니다. 즉 업계·연구 모두 depot 복귀가 불가피한 물리 법칙이 아니라 network-design choice로 취급합니다. citeturn779817search0turn757671search0  
Meyer, A. & Amberg, B. (2017), “Transport concept selection considering supplier milk runs – An integrated model and a case study from the automotive industry,” *Transportation Research Part E* 104. [DOI](https://doi.org/10.1016/j.tre.2017.07.004)

반면 실무 milk run은 종종 고정 round trip입니다. 독일 자동차 OEM 실데이터를 이용한 동기화 연구에서는 trucks가 OEM 인근 cross-dock에서 출발하여 supplier를 순회하고 다시 OEM cross-dock으로 돌아오는 구조이며, pickup·cross-docking 시간이 중앙 transport-planning system에 맞춰져 있습니다. 관측된 한 milk run의 계획주기는 7.85 h, 실측 평균 7.81 h, 표준편차 0.80 h였습니다. citeturn757671search1turn215919search6  
“Synchronization and stability in automotive transportation networks,” 2022, *Naval Research Logistics*. [DOI 페이지](https://onlinelibrary.wiley.com/doi/10.1002/nav.22089)

따라서 문헌상 **확립된 것**은 “closed loop와 open tour 모두 실제 가능한 설계”라는 점입니다. 반면 **open/continuous dispatch가 자동차 공장에서 empty kilometres를 X% 줄이는 대신 dock queue를 Y% 늘린다는 일반적인 수치 법칙은 not found**입니다. 특히 동일 자동차 네트워크에서 두 정책을 paired experimental design으로 비교하면서 empty km와 dock waiting을 함께 보고한 직접 연구는 이번 조사에서 찾지 못했습니다.

### 왜 공차 감소와 trip 증가가 동시에 가능한가

공차 복귀가 사라지면 한 차량이 unit time당 더 많은 service opportunities를 만날 수 있습니다. 이는 **empty distance 자체가 생산적 throughput으로 자동 변환된다는 뜻이 아니라**, dispatchable vehicle-hours가 추가로 생성된다는 뜻입니다. 그 시간이 실제로는 추가 loaded trip, shorter reposition, queueing 또는 dock service로 재배분됩니다. 동적 truckload 문제에서 차량은 반복적으로 load와 매칭되며, future load forecast를 고려하지 않은 경우 현재 위치에 유리한 작업을 과도하게 선택할 수 있습니다. citeturn465233search2turn465233search11

그러므로 귀 실험에서 trips +18%와 dock wait 1.7×는 공차 회수분의 상당 부분이 **추가 방문 빈도와 도크 점유·대기**로 흡수되었다는 가설과 일치합니다. 하지만 “empty-return truck time 24.6%p 제거”를 “empty kilometres 24.6% 감소”로 바꾸어 말해서는 안 됩니다. 시간 비중에는 거리뿐 아니라 주행속도, 이동구간 길이, 차량 상태분류 방식이 들어가기 때문입니다. 귀가 명시한 것처럼 이 둘은 별도 KPI로 보고해야 합니다.

## 도크 대기, detention과 appointment system

### queueing 관점에서 병목 전이가 왜 자연스러운가

도크 \(j\)에 \(c_j\)개의 동일 서버가 있고 평균 트럭 도착률이 \(\lambda_j\), 평균 service time이 \(E[S_j]\)라면 가장 기본적인 offered load는

\[
\rho_j=\frac{\lambda_j E[S_j]}{c_j}.
\]

\(\rho\)가 1에 접근하면 평균 대기가 비선형적으로 증가합니다. 일반적인 G/G/1 heavy-traffic 근사인 Kingman 식은

\[
E[W_q]\approx
\frac{c_a^2+c_s^2}{2}
\frac{\rho}{1-\rho}
E[S]
\]

로 쓸 수 있습니다. \(c_a\)와 \(c_s\)는 각각 interarrival time과 service time의 coefficient of variation입니다. 핵심은 **arrival variability, service variability, utilization 중 어느 하나라도 증가하면 대기가 커지고, 특히 \(\rho/(1-\rho)\) 항 때문에 포화 근처에서 매우 민감해진다**는 것입니다. citeturn418098search0turn418098search3  
Kingman, J.F.C. (1961), “The single server queue in heavy traffic,” *Proceedings of the Cambridge Philosophical Society* 57(4), 902–904. [DOI](https://doi.org/10.1017/S0305004100036094)

복수 도크는 GI/G/m이 더 적절하며, Whitt의 다중-server 근사도 arrival/service variability가 동일 service level에서 허용 가능한 utilization을 낮춘다는 결론을 제공합니다. citeturn418098search6turn418098search7  
Whitt, W. (1993), “Approximations for the GI/G/m Queue,” *Production and Operations Management* 2(2), 114–161. [DOI](https://doi.org/10.1111/j.1937-5956.1993.tb00094.x)

귀 실험의 +18% trips가 같은 도크군으로 유입되는 visit rate를 대략 18% 높였다고 가정하면, service capacity가 불변일 때 \(\rho\) 역시 같은 방향으로 증가합니다. 이것은 실제 추정이 아니라 단순 sensitivity illustration이지만, 예를 들어 \(\rho=0.75\)에서 18% 증가하면 0.885이고,

\[
\frac{0.885/(1-0.885)}{0.75/(1-0.75)}
\approx 2.57.
\]

즉 variability가 전혀 변하지 않아도 heavy-traffic 대기항은 약 2.6배가 될 수 있습니다. 따라서 실측 1.7× dock waiting은 queueing 관점에서 전혀 이상한 크기가 아닙니다. 다만 실제 \(\rho\), \(c_a\), \(c_s\)를 계산하지 않고 이 예를 귀 시스템의 인과추정으로 사용하면 안 됩니다.

Little의 법칙도 유용합니다.

\[
L=\lambda W.
\]

평균 queue population \(L_q\), arrival rate \(\lambda\), mean waiting \(W_q\) 중 둘을 event log에서 측정하면 셋째를 cross-check할 수 있습니다. citeturn416309search0  
Little, J.D.C. (1961), “A Proof for the Queuing Formula: \(L=\lambda W\),” *Operations Research* 9(3), 383–387. [DOI](https://doi.org/10.1287/opre.9.3.383)

### 자동차 공장에서는 도크 시간창이 실제 제어변수다

Wirth & Emde의 자동차 조립공장 연구는 carriers에게 며칠 전에 time window를 부여하고, 당일 truck이 gate에 도착하면 dock이 비어 있지 않을 경우 intermediate parking lot에서 기다리게 한 뒤 control center가 호출하는 실제 운영을 기술합니다. 연구는 **door assignment와 time-window management가 on-premises congestion에 큰 영향을 미친다**고 보고합니다. 같은 논문이 인용한 독일 산업조사에서는 물류사업자 응답자의 절반 이상이 산업 창고에서 평균 60분을 넘는 대기를 경험한다고 답했고, 일부 응답군에서는 평균 2시간 초과 대기도 보고되었습니다. 이 수치는 독일 조사사례이지 자동차 전 산업의 보편적 기준은 아닙니다. citeturn215919search0

항만 분야이지만 이론적으로 transferable한 truck-appointment 연구에서는 appointment quota를 시간대별 service capacity에 맞춰 arrival peaks를 평탄화하는 것이 핵심입니다. Chen 등은 non-stationary \(M(t)/E_k/c(t)\) queue를 이용해 static/dynamic terminal appointment system을 설계했고, Phan & Kim은 time-window별 예상 queue/system time을 trucking company에 되먹임하여 arrivals를 조정하는 구조를 제시했습니다. 자동차 공장과 port terminal의 작업은 동일하지 않지만, **“자유로운 truck dispatch가 동일 시간대에 arrivals를 몰아넣으면 appointment/slot control이 없을 때 queue가 증가한다”는 queueing mechanism은 직접 transferable**합니다. citeturn779817search6turn779817search7turn582674search4  
Chen et al. (2013), *International Journal of Production Economics* 146(2), 694–703.  
Phan, M.-H. & Kim, K.H. (2015), “Negotiating truck arrival times among trucking companies and a container terminal,” *Transportation Research Part E*. [DOI](https://doi.org/10.1016/j.tre.2015.01.004)

### detention의 수치 기준

미국 FMCSA의 실측 연구에서는 업계에서 detention을 흔히 **loading/unloading 시작·완료에 통상 허용되는 2 h를 초과한 대기**로 정의한다고 보고합니다. 조사 데이터에서 detention은 약 **10 stops 중 1 stop**, 초과 detention의 평균은 **1.4 h**, 따라서 해당 detention stop의 총 loading/unloading 체류는 평균 약 **3.4 h**였습니다. 이 수치는 미국 commercial trucking 전반의 자료이며 자동차 전용 benchmark가 아닙니다. citeturn582674search2turn582674search3  
Dunn, N.J., Hickman, J.S., Soccolich, S. & Hanowski, R.J. (2014), FMCSA Report FMCSA-RRR-13-060. [미 교통부 보고서](https://rosap.ntl.bts.gov/view/dot/193)

따라서 귀 모델에서 “dock wait가 1.7×”만 기록하면 부족합니다. 최소한 **per-visit mean, median, p90, p95, p99, 그리고 total truck-hours of waiting**을 모두 봐야 합니다. trip count가 18% 증가했으므로 total wait가 증가한 것과 per-visit congestion이 증가한 것은 서로 다른 현상입니다.

## nearest-ready-load, 차량 군집화와 위치가치

### myopic assignment가 왜 upstream을 과도하게 섬길 수 있는가

동적 truckload assignment의 고전적 결과는 “현재 가장 싼 assignment”와 “미래에 좋은 위치를 남기는 assignment”가 동일하지 않다는 것입니다. Powell은 실시간 truckload load-matching에서 future load forecasts를 포함한 stochastic dynamic model이 표준 myopic model보다 우수하다는 수치실험을 보고했습니다. citeturn465233search2  
Powell (1996), *Transportation Science*. [DOI](https://doi.org/10.1287/trsc.30.3.195)

Godfrey & Powell은 reusable vehicle의 미래가치를 value-function approximation으로 표현했고, stochastic instances에서 deterministic rolling-horizon 방식보다 유의하게 좋은 해를 얻었다고 보고했습니다. citeturn465233search0  
Godfrey, G.A. & Powell, W.B. (2002), “An Adaptive Dynamic Programming Algorithm for Dynamic Fleet Management, I,” *Transportation Science* 36(1), 21–39. [DOI](https://doi.org/10.1287/trsc.36.1.21.570)

Schneider National의 6,000명 이상 driver를 모델링한 사례에서도 단순히 현재 assignment를 최적화하는 것만으로는 부족했고, **각 location에 있는 driver resource의 marginal future value**가 모델의 핵심 출력 중 하나였습니다. citeturn465233search5  
Simão, H.P. et al. (2009), “An Approximate Dynamic Programming Algorithm for Large-Scale Fleet Management: A Case Application,” *Transportation Science* 43(2), 178–197. [DOI](https://doi.org/10.1287/trsc.1080.0238)

따라서 “idle truck이 nearest ready load를 잡는다”는 규칙은 차량을 **현재 ready-load density가 높은 지역으로 흡수**할 수 있습니다. 귀 실험에서 upstream deliveries가 assembly deliveries보다 훨씬 빠르게 증가한 것은 이 메커니즘과 **consistent**하지만, 그것을 증명하지는 않습니다. 특히 upstream node의 작업 생성률, 평균 거리, service time, material-ready probability가 다르면 같은 현상이 단순 구조적 결과로도 생길 수 있습니다.

### bunching은 거리문제만이 아니다

여기서 bunching은 동일 또는 인접 노드에 여러 차량이 비슷한 시점에 몰리는 현상으로 정의하는 것이 유용합니다. dynamic nearest-neighbor 계열 연구에서도 단순 closest/nearest assignment를 개선하기 위해 **proactive deployment와 reassignment**를 사용하며, future call distribution을 고려한 배치가 성능을 개선할 수 있음을 보입니다. citeturn465233search9

서비스 네트워크 분야이지만 직접적인 transferable evidence로, Drent, Olde Keizer & Van Houtum은 **closest-idle-first**보다 dynamic dispatch 및 proactive repositioning이 대규모 실험에서 크게 우수할 수 있음을 보고했습니다. 이 논문은 최대 56% 수준의 비용 개선 사례를 보고하지만, 이는 service-engineer network 결과이므로 자동차 truck fleet에 그대로 숫자를 이전해서는 안 됩니다. citeturn779817search10  
Drent, C., Olde Keizer, M. & van Houtum, G.-J. (2020), “Dynamic dispatching and repositioning policies for fast-response service networks,” *European Journal of Operational Research*. [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0377221720301326)

### 귀 시스템에 적합한 dispatch score

nearest-ready-load 대신 최소한 다음과 같은 score를 비교할 가치가 있습니다.

\[
\text{score}(v,\ell)=
-\alpha\,t_{\text{deadhead}}
-\beta\,E[W_{\text{dock}}]
-\gamma\,t_{\text{service}}
+\delta\,\text{downstream-criticality}
+\eta\,\text{due-date urgency}
+\theta\,V(\text{vehicle ending position})
\]

여기서 마지막 항 \(V(\cdot)\)가 문헌의 **value of resource position**에 대응합니다. citeturn465233search0turn465233search5

귀 모델에서는 `downstream-criticality`를 단순 order quantity가 아니라 assembly feasibility와 연결하는 편이 더 타당합니다. 예를 들어 component \(k\)의 arrival이 가장 부족한 assembly BOM requirement를 해소할 경우 높은 score를 주고, 이미 과잉인 upstream buffer를 더 채우는 작업은 낮게 평가할 수 있습니다. 이것은 문헌의 직접적인 자동차 표준 공식이 아니라 귀 assembly synchronization 구조에 맞춘 실험적 정책 제안입니다.

실증적으로는 다음 네 정책을 동일 seed로 비교하면 원인을 구분하기 좋습니다: `nearest ready`, `earliest due`, `assembly-critical slack`, `rolling-horizon/value-position`. Yang, Jaillet & Mahmassani의 real-time truckload 연구는 local heuristics와 repeated reoptimization을 직접 비교했고, 새 reoptimization policy가 다양한 traffic intensity와 advance-information 조건에서 일관되게 더 좋았습니다. citeturn465233search10turn465233search11

## drop-and-hook, trailer pool과 yard buffer

### 핵심 아이디어는 tractor와 dock service를 분리하는 것

drop-and-hook에서는 tractor가 trailer를 dock service가 끝날 때까지 들고 기다리지 않고, loaded trailer를 떼어 놓고 다른 trailer를 hook해 떠날 수 있습니다. 미국 FHWA의 commercial-carrier 연구는 drop-and-hook가 standard pickup/delivery보다 tractor/driver의 현장 점유시간을 줄이는 방식이라고 설명합니다. 조사에 참여한 한 대형 LTL carrier는 내부 기준으로 drop 15분, hook 15분을 사용했다고 보고했습니다. 이는 보편적 SLA가 아니라 한 운영사의 사례입니다. citeturn779817search11  
FHWA, *Evaluation of U.S. Commercial Motor Carrier Industry Challenges and Opportunities*: [FHWA](https://ops.fhwa.dot.gov/freight/publications/eval_mc_industry/index.htm)

자동차에서는 이와 매우 유사한 구조가 실제 사용됩니다. BMW Spartanburg의 운영 설명에 따르면 JIT parts 일부는 trailer 단위로 yard에 보관되어 **“warehouse on wheels”** 역할을 하고, 필요 시 trailer가 dock으로 호출됩니다. 즉 tractor arrival time과 actual unloading time이 yard buffer에 의해 분리됩니다. citeturn193186search5  
BMW Spartanburg industry case, *Automotive Logistics*, 2023: [기사](https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032)

Spartanburg는 과거에도 하루 약 740 truck arrivals, 그중 약 400 JIT/JIS loads를 처리하는 것으로 보고되었으며, trailer call-off를 이용해 yard에서 dock으로 이동시키는 운영이 기술되어 있습니다. 이 수치는 당시 공장상황에 대한 industry report이지 현재의 보편 benchmark는 아닙니다. citeturn193186search6

Toyota 계열의 lean inbound practice에서도 receiving schedule의 변동을 trailer yard가 흡수하는 방식을 실무적으로 사용해 왔다는 사례가 있습니다. 다만 해당 자료는 전직 실무자의 industry guidance이므로 peer-reviewed evidence와 동일한 수준으로 보아서는 안 됩니다. citeturn215919search9

### 귀 simulation에서의 의미

drop-and-hook를 넣으면 truck state와 trailer state를 분리해야 합니다.

현재 모델이

\[
\text{truck arrives}\rightarrow \text{queue}\rightarrow
\text{dock service}\rightarrow\text{truck leaves}
\]

라면 drop-and-hook는

\[
\text{tractor arrives}\rightarrow
\text{drop trailer}\rightarrow
\text{tractor leaves}
\]

와

\[
\text{trailer yard}\rightarrow
\text{dock service}\rightarrow
\text{empty/loaded trailer pool}
\]

의 두 흐름으로 분리됩니다.

그러면 “dock congestion 자체”가 사라지는 것이 아니라 **dock congestion이 tractor-hours를 소비하지 않게 되는 효과**가 생깁니다. 따라서 KPI도 `tractor waiting`, `trailer dwell`, `yard occupancy`, `dock queue`, `yard-tractor moves`로 분리해야 합니다. trailer pool 크기의 일반적 자동차 표준 공식은 **not found**입니다. 인터넷에서 통용되는 `daily turns × dwell days × buffer factor` 같은 경험식은 존재하지만, authoritative automotive standard로 확인되지 않아 여기서는 권고 수치로 사용하지 않습니다.

## 이벤트로그로 실제 병목을 판별하는 방법

### 먼저 상태시간을 완전히 분해해야 한다

트럭 \(v\)마다 전체 run horizon \(T\)에 대해 다음 상태의 시작·종료 timestamp를 기록하십시오.

\[
T=
T_{\rm loaded}
+T_{\rm empty}
+T_{\rm dockQueue}
+T_{\rm dockService}
+T_{\rm materialWait}
+T_{\rm idle}
+\text{other}.
\]

fleet 전체에 대해 각 상태시간을 합산한 뒤 fleet-hours로 나누면 state fraction을 얻습니다. 여기서 `zero idle trucks ≈90%`는 단지 어떤 시점에 available idle truck이 하나도 없었던 시간 비율일 뿐이며, `loaded utilization`이나 `productive utilization`과 동일하지 않습니다.

도크 \(j\)에서는 다음을 계산하십시오.

\[
U_j=
\frac{\text{busy dock-server time}}
{c_jT},
\qquad
\lambda_j=
\frac{N_{\rm visits,j}}{T},
\qquad
E[S_j]=
\frac{\text{total dock service time}}{N_{\rm visits,j}},
\]

그리고

\[
\rho_j=\frac{\lambda_jE[S_j]}{c_j}.
\]

arrival inter-time CV \(c_a\), service-time CV \(c_s\), queue length, \(W_q\) p50/p90/p95/p99를 함께 계산해야 합니다. Whitt의 GI/G/m 결과가 보여주듯 평균 utilization만으로는 variability-driven congestion을 포착할 수 없습니다. citeturn418098search6turn418098search7

### active-period 방식도 함께 쓰는 것이 좋다

Roser, Nakano & Tanaka의 **Average Active Period / Shifting Bottleneck** 계열 방법은 DES 또는 shop-floor log에서 각 resource가 다른 자원 때문에 기다리지 않고 active 상태를 지속한 구간을 사용해 bottleneck을 탐지합니다. 2001년 방법은 평균 uninterrupted active period가 가장 긴 machine을 bottleneck 후보로 두며, 2002년 shifting-bottleneck 방법은 시간에 따라 어느 resource가 momentary bottleneck인지 추적합니다. citeturn582674search0turn582674search9turn416309search1  
Roser, C., Nakano, M. & Tanaka, M. (2001), “A Practical Bottleneck Detection Method,” *Proceedings of the Winter Simulation Conference*, pp. 949–953.  
Roser, C., Nakano, M. & Tanaka, M. (2002), “Shifting Bottleneck Detection,” *Proceedings of the Winter Simulation Conference*. [논문 preprint](https://www.allaboutlean.com/wp-content/uploads/2015/02/2002_WSC-Shifting-Bottleneck-Detection-Preprint.pdf)

다만 귀 시스템에서는 machine의 “active”를 그대로 적용하면 안 됩니다. 예를 들어 truck이 dock queue에 있는 것은 truck resource 관점에서는 occupied이지만 throughput-producing active는 아닙니다. 따라서 resource별로 active definition을 명확히 만들어야 합니다. 이 때문에 단순 utilization 최고값과 active-period bottleneck을 둘 다 보고, 서로 불일치하는 경우 원인을 확인하는 것이 좋습니다.

### 가장 강한 증거는 paired intervention의 marginal response다

현재 aggregate에서 병목을 추론하기보다 동일 random seed의 paired runs로 다음 개입을 하나씩 적용하십시오.

- `+1 truck`, `+2 trucks` 또는 fleet capacity +5~10%.
- 특정 high-queue node의 `+1 dock` 또는 dock service time −10%.
- material-ready delay를 0으로 만드는 “perfect readiness” counterfactual.
- nearest-ready 대신 downstream-critical look-ahead dispatch.
- trailer decoupling/drop-and-hook.
- 가능하면 dock appointment로 arrival smoothing만 적용하되 총 service capacity는 그대로 유지.

판단 기준은 각 intervention의

\[
\Delta \text{OTIF},\quad
\Delta \text{line-stop ticks},\quad
\Delta \text{closed tardiness},
\quad
\Delta \text{assembly completions},
\quad
\Delta \text{truck/dock queue hours}
\]

입니다.

예를 들어 `+truck`의 marginal effect가 거의 0인데 `+dock`이 line stops와 assembly lateness를 크게 낮추면 dock constraint 가설이 강해집니다. 반대로 `+dock`도 효과가 작고 perfect-readiness intervention이 크면 material availability가 핵심입니다. 이 방식은 “utilization 90%니까 truck bottleneck” 같은 단일 proxy보다 훨씬 falsifiable합니다.

### upstream 증가가 실제 가치인지 확인하는 로그

귀 사례에서는 각 load dispatch 순간에 다음 필드를 추가하는 것이 특히 중요합니다.

`truck_id, current_node, candidate_loads, chosen_load, deadhead_time, expected_dock_wait, cargo/component, destination, material_ready_time, order_due_time, assembly_BOM_shortage_before, assembly_BOM_shortage_after_if_delivered, downstream_slack, inventory_at_origin, inventory_at_destination`.

그 뒤 delivery를 세 종류로 분류하십시오.

1. **assembly-enabling delivery**: 그 부품 도착으로 특정 assembly batch가 처음 feasible해진 경우.
2. **assembly-critical but not immediately enabling**: 부족한 BOM component의 coverage를 증가시킨 경우.
3. **non-critical repositioning of inventory**: 이미 해당 component가 충분한 node에 추가 재고를 이동한 경우.

만약 stay-after-tour에서 +18% trips 대부분이 3번이고, upstream inventory/visits만 증가하며 1번의 증가가 미미하면 nearest-load over-serving 가설이 지지됩니다. 반대로 assembly-enabling loads도 비슷한 비율로 늘었지만 assembly dock/service capacity가 막혀 있다면 dock constraint 가설이 더 강해집니다.

## 귀 결과에 대한 구체적 해석과 실험 우선순위

현재 결과에서 가장 강하게 말할 수 있는 것은 다음입니다. **강제 empty return은 실제로 매우 큰 vehicle-time tax였고, 이를 제거하자 네트워크가 더 많은 물류작업을 수행했다. 그러나 추가 vehicle opportunity의 상당 부분이 최종 assembly throughput보다 upstream movement와 dock interactions로 변환되었다.** 이 해석은 문헌과 일치하지만, truck bottleneck → dock bottleneck의 인과전환 자체는 아직 검증되지 않았습니다. 자동차 연구는 regular milk runs와 scheduled cross-docks가 goods-receipt workload를 예측 가능하게 만드는 장점을 강조하고, 반대로 synchronization이 깨지면 cross-dock time window가 어긋나 downstream transport가 지연될 수 있다고 보고합니다. citeturn757671search1turn215919search6

귀 provisional result인 OTIF +3.06 percentage points와 total cost +3.27%의 방향 불일치는 특히 유의해야 합니다. 현재 ledger에서 horizon 종료 시 미완료 order에 tardiness가 0이라면,

\[
C_{\rm tardiness}
=
\sum_{i:\,\text{closed}}
r_i\,q_i\,\max(0,C_i-d_i)
\]

만 계산하고

\[
i:\ C_i>T
\]

인 미완료 order는 사실상 \(0\)을 받는 구조입니다. 그러면 horizon 말기에 매우 늦은 order가 오히려 닫히지 않음으로써 tardiness ledger에서 사라질 수 있습니다. 이는 사용자 제공 정의로부터 직접 따르는 수학적 결과이며 외부 가정이 아닙니다. 따라서 정책 비교에서 cost와 OTIF가 horizon boundary에 민감할 수 있습니다.

최소한 별도의 censoring-aware outcome을 추가하는 것이 좋습니다.

\[
L_i(T)=q_i\max(0,T-d_i)
\]

를 unfinished order의 **lower-bound lateness exposure**로 기록하고, 이를 공식 비용에 당장 넣지 않더라도 diagnostic으로 보고하십시오. 또 `orders due before T-H_guard`만을 대상으로 OTIF를 재계산하는 guard-window sensitivity와, run horizon을 연장한 paired experiment를 같이 보는 편이 좋습니다. 이 값에 적절한 공식 penalty rate를 얼마로 해야 하는지에 대한 자동차 표준은 **not found**이므로 임의 추정해서는 안 됩니다.

가장 먼저 측정할 변수는 총 다섯 가지입니다. 첫째, truck state fractions를 loaded/empty/queue/service/material-wait/idle로 분리하십시오. 둘째, 각 dock의 \(\rho,\lambda,E[S],c_a,c_s,W_q\) 분포를 구하십시오. 셋째, dispatch 당시 candidate-load set과 chosen-load의 assembly-criticality를 기록하십시오. 넷째, node별 inventory coverage와 `material ready → pickup` delay를 측정하십시오. 다섯째, 각 추가 trip이 assembly-feasibility를 실제로 앞당겼는지를 추적하십시오. 이 다섯 항목이면 현재 관찰한 24.6%p/18%/1.7×/+26~172% 패턴의 대부분을 원인별로 분해할 수 있습니다.

| 귀 사례에 대한 권고 | 근거 |
|---|---|
| 강제 depot-return 제거는 유지하되, 이것을 곧바로 “open VRP 최적화”라고 부르지 말고 rolling continuous dispatch로 모델링 | Sariklis & Powell (2000) OVRP 정의; Powell (1996) dynamic assignment citeturn772243search0turn465233search2 |
| empty truck **time**과 empty **km**를 별도 KPI로 유지 | OVRP/automotive milk-run 문헌은 주로 route distance·transport concept를 다루며 두 지표는 동일하지 않음 citeturn757671search0turn772243search8 |
| 가장 먼저 dock별 \(\lambda,E[S],\rho,c_a,c_s,W_q\)를 계산 | Kingman heavy-traffic, Whitt GI/G/m; utilization과 variability가 queue를 비선형 확대 citeturn418098search0turn418098search6 |
| total dock wait와 per-visit wait를 반드시 분리 | trips +18%이므로 aggregate wait와 visit-level congestion은 다른 현상; Little \(L=\lambda W\)로 교차검증 citeturn416309search0 |
| nearest-ready를 assembly-critical/look-ahead/value-of-position 정책과 paired 비교 | Powell (1996), Godfrey & Powell (2002), Simão et al. (2009) citeturn465233search2turn465233search0turn465233search5 |
| dock arrival smoothing/time-slot 정책을 별도 intervention으로 시험 | 자동차 공장 time-window/dock scheduling과 terminal appointment 문헌 citeturn215919search0turn779817search6 |
| `+truck`, `+dock`, `perfect readiness`, `look-ahead`를 동일 seed로 각각 단독 개입해 marginal response 비교 | DES bottleneck detection은 resource state와 shifting bottleneck을 시간별로 보는 것이 적절 citeturn582674search9turn416309search1 |
| dock 대기가 tractor-hours를 잡아먹는다면 drop-and-hook/trailer-yard 버퍼를 시험 | FHWA drop-and-hook 생산성 자료; BMW Spartanburg의 “warehouse on wheels” 운영 citeturn779817search11turn193186search5 |
| upstream trip 증가가 assembly 가치로 이어졌는지 `assembly-enabling delivery`를 별도 계수 | dynamic fleet literature는 현재거리보다 future-resource/value 정보를 고려해야 함 citeturn465233search0turn465233search5 |
| horizon 종료 미완료 주문에 대해 별도 lateness exposure와 guard-window OTIF를 보고 | 현재 ledger 정의상 unfinished orders의 tardiness가 0이므로 정책 비교에 right-edge bias 가능; 적정 penalty rate의 외부 표준은 **not found** |