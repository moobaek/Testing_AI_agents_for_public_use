---
id: L104-webgpt
question_id: L104
domain: dispatch-loading
source: webgpt
title: 드롭 트레일러 교환에서 견인차와 트레일러 수의 균형
origin: platform_all/factory_automation_mvp_web/claude/research-remaining-optimizations-20261109.md — 교환 거점·미리 적재 조건이 실제판에 없음
---
# L104 · 웹 GPT 딥리서치 원문

- 채팅: [https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a56e6-fe2c-83ec-bedb-f3dc4bf75359](https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a56e6-fe2c-83ec-bedb-f3dc4bf75359)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 트랙터 플릿과 트레일러 풀을 별도로 산정해야 하는 근거

## 범위, 가정, 증거의 강도

이 검토에서 **트랙터(동력 자원)**와 **세미트레일러/트레일러(비동력 적재·대기 자원)**는 별도 자산으로 본다. FMCSA는 truck tractor를 “주로 다른 차량을 견인하도록 설계·사용되는 자주식 상용차”, trailer를 “다른 자동차에 의해 견인되도록 설계된 자동차”로 별도 정의한다. 따라서 자산의 물리적 역할부터 동일하지 않다. **[확립된 정의]** (<https://ai.fmcsa.dot.gov/RegistrationStatistics/Glossary.aspx>)  
Source URL: https://ai.fmcsa.dot.gov/RegistrationStatistics/Glossary.aspx

또한 FHWA의 화물 용어집은 **pool/drop trailer**를 시설에서 preloading을 위해 대기시키는 trailer로, **drop**을 운전자가 trailer를 시설에 내려놓아 loading/unloading이 가능하게 하는 행위로, **live load**를 운전자가 trailer와 함께 loading/unloading을 기다리는 방식으로 구분한다. 이 정의 자체가 “tractor의 운행시간”과 “trailer의 적재·대기시간”이 서로 다른 자원 점유시간을 가질 수 있음을 뜻한다. **[확립된 정의·일반 관행]** (<https://ops.fhwa.dot.gov/freight/FPD/glossary/index.htm>)  
Source URL: https://ops.fhwa.dot.gov/freight/FPD/glossary/index.htm

이 보고서는 사용자가 제시한 TAKT의 30초 tick, Leipzig 24,780-tick run 및 다른 보드 이름을 **내부·잠정 맥락**으로만 취급하며 외부 근거로 사용하지 않는다. 업로드된 프로젝트 문서 검색도 시도했으나 이번 실행에서 검색 서비스 오류가 발생했으므로, 아래의 외부 문헌 근거와 내부 실험 설계를 의도적으로 분리한다.

핵심 결론은 다음과 같다. **트레일러가 loading/unloading/preloading/dwell 중에도 tractor가 다른 trailer를 견인할 수 있는 운영에서는, tractor 수요를 결정하는 시간척도와 trailer 수요를 결정하는 시간척도가 다르기 때문에 두 수량을 독립적인 상태변수와 의사결정변수로 모델링해야 한다.** drop-and-hook이 tractor/driver의 loading 대기를 줄일 수 있다는 FHWA 관찰, trailer 재배치를 tractor schedule과 별도 단계에서 다루는 현대 drayage 연구, 그리고 별도 trailer pool 자체를 최적화한 초기 LTL 연구가 이 결론을 뒷받침한다. **[확립된 연구 결과]** (<https://ops.fhwa.dot.gov/freight/publications/eval_mc_industry/index.htm>; <https://www.sciencedirect.com/science/article/pii/S0377221721005567>; <https://trid.trb.org/View/479165>)  
Source URLs:  
https://ops.fhwa.dot.gov/freight/publications/eval_mc_industry/index.htm  
https://doi.org/10.1016/j.ejor.2021.06.040  
https://trid.trb.org/View/479165

반면 **“정답인 trailers:tractors = 3:1” 같은 보편 비율은 근거가 없다.** 특정 연구에서 1:3.31 또는 1:2.59가 산출되었지만 이는 특정 네트워크, time windows, working-hour assumptions, 수요 패턴 및 모델 구조의 결과다. 이를 보편 표준으로 이전해서는 안 된다. **[조건부 연구 결과; 보편화는 부적절]** (<https://onlinelibrary.wiley.com/doi/10.1155/2022/3017196>; <https://www.mdpi.com/journal/mathematics/special_issues/AI_Data_Contr>)  
Source URLs:  
https://doi.org/10.1155/2022/3017196  
https://doi.org/10.3390/math13172881

## 결정량의 운영 정의와 관측 단위

### 별도 trailer-pool sizing의 정의

TAKT에 적합한 운영적 정의는 다음과 같다.

\[
P_T^\star
=
\min \{P_T:\Pr(\text{all required trailer assignments feasible under policy }\pi)\ge 1-\alpha\}
\]

여기서 \(P_T^\star\)는 필요한 trailer pool 수량 [trailers], \(P_T\)는 후보 trailer 개수 [trailers], \(\pi\)는 dispatch/preload/reposition 정책, \(\alpha\)는 허용 서비스 실패확률이다. 확률 제약을 사용하지 않는 deterministic replay에서는 단순히 “모든 예정 task를 물리·시간 제약 위반 없이 수행시키는 최소 trailer 수”로 정의하면 된다. 이 정의 자체는 본 보고서의 **권고 metric**이며 특정 문헌에서 그대로 인용한 문장은 아니다.

대응하는 tractor quantity는 별도로

\[
P_K^\star
=
\min\{P_K:\text{tractor schedules satisfy all movement/time constraints}\}
\]

로 둔다. 2022년 drop-and-pull 연구는 각 semitrailer movement를 time-window가 있는 service task로 두고 tractor routing을 최적화하여 tractor 수를 결정했으며, trailer 수와 tractor 수를 별도 개수로 취급했다. **[확립된 모델링 선례]** (<https://onlinelibrary.wiley.com/doi/10.1155/2022/3017196>)  
Source URL: https://doi.org/10.1155/2022/3017196

2022년 container-drayage-with-trailer-reposition 연구는 더 직접적이다. 첫 단계에서 tractor schedules를 만들고, 둘째 단계에서 각 trailer depot에 충분한 trailer가 있도록 trailer repositioning을 결정한다. 즉 **tractor service capacity와 trailer inventory sufficiency를 서로 다른 문제로 분해**한다. **[확립된 연구 결과]** (<https://www.sciencedirect.com/science/article/pii/S0377221721005567>; <https://www.sciencedirect.com/science/article/abs/pii/S0377221721005567>)  
Source URL: https://doi.org/10.1016/j.ejor.2021.06.040

### 관측 단위

최소 관측 단위는 “vehicle trip”보다 작아야 한다. 권장 관측 단위는 **asset-state interval + discrete event**이다. 즉 한 행이 “한 tractor–trailer 조합의 한 trip”이 아니라, `tractor_id`, `trailer_id`, `freight_id`, `location_id`, `event_time`, `event_type`이 독립적으로 기록되는 이벤트다. 이 구분이 필요한 이유는 trailer가 고객에서 남아 unloading되는 동안 tractor는 떠날 수 있기 때문이다. 2022년 drop-and-pull 연구도 trailer를 고객 B에 남겨 unloading하고 tractor는 다른 loaded trailer를 hook하거나 단독으로 출발할 수 있는 프로세스를 명시한다. **[확립된 운영 모델]** (<https://onlinelibrary.wiley.com/doi/10.1155/2022/3017196>)  
Source URL: https://doi.org/10.1155/2022/3017196

권장 이벤트 스키마는 다음과 같다.

| 필드 | 의미 | 단위 |
|---|---|---|
| `event_time` | 상태변경 시각 | s 또는 30-s tick |
| `location_id` | plant/hub/dock/yard | categorical |
| `tractor_id` | 동력차 고유 ID | ID |
| `trailer_id` | trailer 고유 ID | ID |
| `freight_id` | load/order/handling unit ID | ID |
| `event_type` | arrive, uncouple, couple, preload_start, load_ready, depart, unload_start, unload_end, reposition 등 | categorical |
| `known_at_time` | 실제 dispatch 시점에 알려졌는지 | Boolean |
| `cause_code` | trailer unavailable, dock, driver, freight, legal, maintenance, congestion, other | categorical |
| `weight_after` | stop 처리 후 trailer freight mass | kg |
| `volume_after` | stop 처리 후 freight volume | m³ |
| `earliest/latest` | pickup/delivery window | timestamp |
| `censored` | 관측 종료 때문에 wait/dwell이 완료되지 않았는지 | Boolean |

상용 WMS 데이터 모델에서도 tractor ID와 trailer ID를 별도 필드로 관리하는 예가 있으나, 이는 공개 운영 데이터셋이 아니라 제품 데이터 모델 예시이므로 **검증 자료가 아니라 스키마 관행의 보조 근거**로만 봐야 한다. **[일반적인 데이터 모델 관행]** (<https://uat-wms.rfl-apac.com/wms_ubywmsap/Tablefiles/en_us/datamodeldefinitions/TRANSPORT_UNIT_TRANSACTION/TRANSPORT_UNIT_TRANSACTION.html>)  
Source URL: https://uat-wms.rfl-apac.com/wms_ubywmsap/Tablefiles/en_us/datamodeldefinitions/TRANSPORT_UNIT_TRANSACTION/TRANSPORT_UNIT_TRANSACTION.html

### 의사결정 시점의 정보

시뮬레이터에서는 완전한 미래정보를 dispatch policy에 주면 안 된다. 시각 \(t\)의 admissible information set을

\[
\mathcal I_t=
\{\text{events with timestamp}\le t,\;
\text{orders released by }t,\;
\text{announced appointments},\;
\text{current asset states}\}
\]

로 고정하는 것이 권고된다. 미래 실제 dwell, 미래 지연 또는 아직 공개되지 않은 freight order를 \(\mathcal I_t\)에 넣으면 look-ahead bias가 생긴다. 불확실한 request-arrival과 time window를 실시간으로 처리하는 drayage 연구도 요청이 도착한 뒤 정보가 공개되는 dynamic formulation을 사용한다. **[확립된 동적 모델링 원칙의 적용]** (<https://www.sciencedirect.com/science/article/pii/S0191261522001692>)  
Source URL: https://www.sciencedirect.com/science/article/pii/S0191261522001692

## 프리로딩, dwell imbalance, exchange timing을 다루는 방법

### trailer inventory conservation

별도 trailer pool의 가장 기본적인 식은 node-time inventory balance이다.

\[
I_{n,t+\Delta}
=
I_{n,t}
+A_{n,t}
+R^{in}_{n,t}
-D_{n,t}
-R^{out}_{n,t}
\]

여기서 \(I_{n,t}\)는 시각 \(t\)에 위치 \(n\)에서 **사용 가능한** trailer 수 [trailers], \(A_{n,t}\)는 해당 interval에 task completion으로 available 상태가 된 trailer 수, \(D_{n,t}\)는 새 loaded/preload task에 점유된 trailer 수, \(R^{in/out}_{n,t}\)는 empty reposition inflow/outflow다. 이 식은 본 보고서가 권고하는 보존식이며, time-space network를 통한 empty-equipment balancing은 운송 최적화 문헌의 표준적 접근이다. **[확립된 방법]** (<https://www.sciencedirect.com/science/article/pii/S0968090X22003163>; <https://ageconsearch.umn.edu/record/317150/files/agecon-jtrf-0013.pdf>)  
Source URLs:  
https://doi.org/10.1016/j.trc.2022.103903  
https://ageconsearch.umn.edu/record/317150/files/agecon-jtrf-0013.pdf

reposition을 허용하지 않는 deterministic node의 최소 초기 trailer stock은 cumulative deficit로 계산할 수 있다.

\[
I_{n,0}^{\min}
=
\max_{\tau\in[0,H]}
\left[
\sum_{t\le\tau}D_{n,t}
-
\sum_{t\le\tau}A_{n,t}
\right]_+
\]

단위는 trailers이고, \(H\)는 planning horizon이다. 이는 재고보존식에서 직접 얻는 accounting lower bound이며 별도의 경험적 “산업비율”이 아니다.

### preloading과 dwell

trailer \(r\)의 한 cycle 동안 점유시간을

\[
W_r=
t^{ready}_{r,next}-t^{available}_{r,prev}
\]

[days/trailer-cycle]로 정의한다. preloading을 시작한 순간부터 trailer가 다른 freight에 쓸 수 없다면 그 시간도 \(W_r\)에 포함한다. FHWA가 pool/drop trailers를 “preloading purposes”로 staging한다고 명시하므로 preload는 tractor 점유시간이 아니라 trailer inventory 점유시간으로 잡는 것이 운영적으로 타당하다. **[확립된 정의 → 모델링 권고]** (<https://ops.fhwa.dot.gov/freight/FPD/glossary/index.htm>)  
Source URL: https://ops.fhwa.dot.gov/freight/FPD/glossary/index.htm

정상상태의 첫 sanity check에는 Little의 법칙을 사용할 수 있다.

\[
L=\lambda W
\]

여기서 \(L\)은 평균 점유 trailer 수 [trailers], \(\lambda\)는 완료 trailer cycles 또는 moves의 유효 처리율 [moves/day], \(W\)는 평균 trailer cycle/dwell time [days/move]이다. Little의 1961년 증명은 finite means 및 stationary 조건 아래 \(L=\lambda W\)를 제시한다. **[확립된 정리]** (<https://pubsonline.informs.org/doi/abs/10.1287/opre.9.3.383?journalCode=opre>)  
Source URL: https://doi.org/10.1287/opre.9.3.383

따라서 trailer가 평균 2일 점유되고 하루 20 moves가 필요하면 평균 in-process inventory는 40 trailers라는 계산 구조가 성립하지만, **이 40이라는 예제는 설명용 산술일 뿐 경험적 권장량이 아니다.** peak protection, imbalance 및 service-level safety stock은 별도로 추가해야 한다.

### dwell imbalance

총 trailer dwell이 같아도 특정 plant에 empty trailer가 몰리고 다른 plant가 고갈될 수 있다. 따라서 전역 평균보다 node별 cumulative deficit과 empty reposition lead time을 함께 본다. empty-resource repositioning 연구는 공간적 불균형 때문에 미래 demand를 대비한 empty moves가 필요하며 time-expanded network와 rolling horizon을 사용한다. **[확립된 연구 결과]** (<https://www.sciencedirect.com/science/article/pii/S0968090X22003163>)  
Source URL: https://doi.org/10.1016/j.trc.2022.103903

container drayage 연구에서도 trailer가 pickup 위치에 제공되고 delivery 위치에 남을 수 있어 tractor schedule 후 별도로 trailer sufficiency/reposition을 계산한다. 이것이 TAKT에서 plant별 trailer imbalance를 별도 상태로 갖는 가장 직접적인 문헌 선례다. **[확립된 연구 결과]** (<https://www.sciencedirect.com/science/article/abs/pii/S0377221721005567>)  
Source URL: https://doi.org/10.1016/j.ejor.2021.06.040

### exchange timing과 wait attribution

tractor \(k\)가 시각 \(a_k\)에 도착하고 후보 trailer \(r\)가 시각 \(q_r\)에 freight-ready이면 trailer 때문에 생긴 순수 wait는 다른 병목이 없다는 counterfactual 아래

\[
W^{trailer}_{kr}
=
\max(0,q_r-a_k)
\]

이다. 하지만 실제 시뮬레이터에서는 dock, driver, freight, legal/HoS 등이 동시에 blocking할 수 있으므로 단순히 `depart-arrive` 전체를 trailer wait로 넣으면 안 된다.

권장 causally-exclusive metric은

\[
W^{trailer}
=
\int
1[
\text{tractor ready}
\land
\text{driver/legal ready}
\land
\text{dock/process ready}
\land
\text{freight ready}
\land
\neg\text{eligible trailer available}
]dt .
\]

즉 **다른 모든 필요조건이 충족된 상태에서 trailer availability만 false인 시간**만 trailer wait다. FHWA 자료는 실제 truck-end delay가 loading, unloading, waiting-to-load, waiting-to-unload 등 여러 원인으로 구성됨을 보여주므로 원인 분리가 필요하다. **[확립된 관찰 → metric 권고]** (<https://ops.fhwa.dot.gov/freight/publications/eval_mc_industry/index.htm>)  
Source URL: https://ops.fhwa.dot.gov/freight/publications/eval_mc_industry/index.htm

2022년 tractor-routing 연구는 time-window보다 일찍 도착하면 기다리는 조건을 두고 tractor waiting cost를 별도 비용항으로 모델링했으나, coupling/drop time은 무시했다. 따라서 그 연구를 TAKT에 직접 복제할 경우 exchange duration을 반드시 추가해야 한다. **[확립된 모델 세부사항; 이전 시 주의]** (<https://onlinelibrary.wiley.com/doi/10.1155/2022/3017196>)  
Source URL: https://doi.org/10.1155/2022/3017196

## 수치 범위와 이전 가능성

FHWA가 인용한 1999 Dry Van Drivers Survey에서는 trip end에서 waiting/loading/unloading 합계가 평균 3시간을 넘었고, drop-and-hook 표에서 waiting-to-load 1.8 h, loading 1.0 h, waiting-to-unload 1.7 h, unloading 1.3 h가 보고되었다. 같은 FHWA 보고서는 한 대형 LTL carrier가 drop 15분, hook 15분을 정책으로 사용했다고 기록한다. 이는 **역사적·미국 trucking 맥락의 값**으로, 현재 자동차 inbound plant의 교환시간 분포에 직접 이식해서는 안 된다. **[과거 실증/산업 관행; 이전성 제한]** (<https://ops.fhwa.dot.gov/freight/publications/eval_mc_industry/index.htm>)  
Source URL: https://ops.fhwa.dot.gov/freight/publications/eval_mc_industry/index.htm

2022년 중국 drop-and-pull 사례에서는 기존 51 tractors에서 최적화 후 22 tractors, tractor:trailer가 약 1:1.43에서 1:3.31로 바뀌었고, 평균 tractor distance가 약 329.1 km에서 603.2 km로 증가했으며 총비용이 18.7% 감소했다. 그러나 이 모델은 empty semitrailer scheduling을 제외하고, coupling/drop time을 무시하고, homogeneous tractor/trailer와 smooth traffic을 가정했다. 따라서 **1:3.31은 일반적 sizing ratio가 아니라 해당 case/model output**이다. **[조건부 사례 결과]** (<https://onlinelibrary.wiley.com/doi/10.1155/2022/3017196>)  
Source URL: https://doi.org/10.1155/2022/3017196

2025년 highway-port simulation 연구에서는 조건에 따라 required tractors가 최대 61%, operating cost가 최대 21% 감소하고 tractor:semitrailer가 1:1.10에서 1:2.59로 변했다. 이 역시 networked highway-port simulation과 tractor working-hour assumptions에 의존하므로 automotive inbound logistics의 empirical ratio로 간주할 수 없다. **[시뮬레이션 결과; 조건부]** (<https://www.mdpi.com/journal/mathematics/special_issues/AI_Data_Contr>)  
Source URL: https://doi.org/10.3390/math13172881

영국 Longer Semi-Trailer trial의 2017 survey에서는 응답 operator 중 22개사가 trailer 자체 GPS를 사용했고 668 LST, 1,600,923 legs에 해당했으며, 별도의 22개 operator는 tractor GPS에 trailer reference를 연결해 300 LST, 628,770 legs를 추적했다. 반면 61 operators, 454 LST는 tractor GPS는 있었지만 trailer ID와 연결할 수 없었다. 이 수치는 **GPS linkage practice의 관측치**이지 fleet-sizing ratio가 아니다. **[공공 실증 관측]** (<https://assets.publishing.service.gov.uk/media/600474aae90e0763a48c0376/lst-trial-annual-report-2017_document.pdf>)  
Source URL: https://assets.publishing.service.gov.uk/media/600474aae90e0763a48c0376/lst-trial-annual-report-2017_document.pdf

같은 영국 trial은 raw GPS가 일반적으로 연구팀에 제공되지 않았고, 이후 운영자의 raw submissions도 commercially sensitive로 유지되어 제3자에게 공개되지 않았다고 명시한다. 따라서 이 자료는 “tractor/trailer identity를 따로 갖는 실제 운영 자료가 존재한다”는 검증에는 유용하지만 **공개 event-history replay benchmark로는 사용할 수 없다.** **[확립된 접근 제한]** (<https://assets.publishing.service.gov.uk/media/600474aae90e0763a48c0376/lst-trial-annual-report-2017_document.pdf>; <https://assets.publishing.service.gov.uk/media/5f44e435e90e0752a489b45b/Evaluation-Longer-Semi-Trailer-Trial-Annual-Report-2018-Update.pdf>)  
Source URLs:  
https://assets.publishing.service.gov.uk/media/600474aae90e0763a48c0376/lst-trial-annual-report-2017_document.pdf  
https://assets.publishing.service.gov.uk/media/5f44e435e90e0752a489b45b/Evaluation-Longer-Semi-Trailer-Trial-Annual-Report-2018-Update.pdf

따라서 **공개 문헌에서 자동차 inbound logistics에 보편 적용할 수 있는 trailer:tractor ratio 범위는 not found.** 발견된 1:1.10–1:2.59 및 1:1.43–1:3.31은 각각 특정 simulation/case study의 전후 값이지 산업 표준 범위가 아니다. (<https://www.mdpi.com/journal/mathematics/special_issues/AI_Data_Contr>; <https://onlinelibrary.wiley.com/doi/10.1155/2022/3017196>)

## 공개 검증자료와 증거 공백

공개적으로 다운로드 가능한 **TTRP benchmark instances**는 Juan G. Villegas의 연구 사이트에서 제공된다. 이 benchmark는 truck과 trailer를 별도 fleet resource로 두는 알고리즘 검증에는 적합하지만, 실제 timestamped tractor/trailer/freight event history가 아니라 synthetic/benchmark routing instances다. 따라서 empirical replay validation과 구분해야 한다. **[공개 synthetic benchmark]** (<https://juangvillegas.com/download/>; <https://www.sciencedirect.com/science/article/pii/S0305054800000563>)  
Source URLs:  
https://juangvillegas.com/download/  
https://doi.org/10.1016/S0305-0548(00)00056-3

시간창과 trailer를 함께 다루는 공개 연구 benchmark도 있다. pickup-and-delivery-with-time-windows-and-trailers 연구는 Li–Lim/Solomon 계열을 확장한 인스턴스를 만들어 lorry/trailer capacity 및 time-window insertion feasibility를 평가했다. 이는 TAKT의 **stop 후 capacity/time feasibility regression test**에 유용하지만 역시 실제 tractor/trailer event telemetry가 아니다. **[공개·합성 benchmark 계열]** (<https://link.springer.com/article/10.1007/s10100-020-00690-w>)  
Source URL: https://link.springer.com/article/10.1007/s10100-020-00690-w

TTRP with time windows 연구도 truck과 trailer가 decouple될 수 있는 benchmark를 사용하며 일부 50·100-customer instances의 optimum을 제공한다. 이는 알고리즘 correctness test에는 강하지만 preload/dwell realism이나 separate freight identity 검증에는 약하다. **[공개 최적화 benchmark]** (<https://www.sciencedirect.com/science/article/pii/S0305054817300266>)  
Source URL: https://doi.org/10.1016/j.cor.2017.01.020

DT-DISPO는 31,352 trips, 2 forwarders, 285 days, 120 trucks의 real-world heavy-commercial-vehicle trip data를 제공하며 dispatch 알고리즘 연구에 유용하지만, 검색된 공개 schema에는 separate trailer event history가 포함되지 않는다. 그러므로 tractor utilization baseline에는 쓸 수 있어도 trailer-pool validation에는 충분하지 않다. **[공개 empirical data, 그러나 요구조건 불충족]** (<https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/>)  
Source URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/

영국 LST trial은 company trailer ID, VIN, journey legs 및 일부 trailer-linked GPS를 수집했지만 원 raw data를 외부 공개하지 않는다. 따라서 **공개 접근 가능한, 실제 운송에서 tractor_id + trailer_id + freight/load_id + timestamped coupling/uncoupling histories를 모두 포함하는 대규모 empirical dataset은 이번 검색에서 not found.** (<https://assets.publishing.service.gov.uk/media/5f44e435e90e0752a489b45b/Evaluation-Longer-Semi-Trailer-Trial-Annual-Report-2018-Update.pdf>; <https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/450031/longer-semi-trailer-trial-annual-report-2014-1.pdf>)  
Source URLs:  
https://assets.publishing.service.gov.uk/media/5f44e435e90e0752a489b45b/Evaluation-Longer-Semi-Trailer-Trial-Annual-Report-2018-Update.pdf  
https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/450031/longer-semi-trailer-trial-annual-report-2014-1.pdf

또한 공개 benchmark 중 **실제 freight identity가 trailer identity와 독립적으로 연속 추적되고, 각 stop의 loading/unloading event가 timestamped이며, tractor coupling history까지 모두 포함된 데이터**도 이번 검색에서는 **not found**다. 이는 TAKT validation library에서 “public empirical validation”과 “synthetic/reconstructed validation”을 반드시 별도 label로 유지해야 하는 이유다.

## TAKT용 재현 가능한 replay와 반증 실험

권장 replay는 동일한 demand realization과 동일 random seed를 두 정책에 적용한다. baseline은 **coupled-resource policy**, 즉 trailer를 사실상 tractor와 1:1로 묶고 preload/drop-and-hook의 자원분리를 허용하지 않는 모델이다. treatment는 **separate-pool policy**, 즉 tractor, trailer, freight를 각각 고유 ID와 state machine으로 추적하고 coupling/uncoupling을 허용하는 모델이다. tractor와 trailer를 분리한 최적화 자체는 문헌에 확립된 선례가 있지만 이 특정 A/B protocol은 TAKT를 위한 권고다. (<https://www.sciencedirect.com/science/article/abs/pii/S0377221721005567>; <https://www.mdpi.com/2305-6290/7/4/101>)  
Source URLs:  
https://doi.org/10.1016/j.ejor.2021.06.040  
https://doi.org/10.3390/logistics7040101

첫 번째 primary metric은 **tractors waiting for a trailer**다.

\[
TW_T=
\frac{\sum_k W^{trailer}_k}
{\sum_k H^{eligible}_k}
\]

여기서 분자는 모든 tractor가 “다른 조건은 충족됐으나 eligible trailer만 없어” 기다린 시간 [tractor-hours], 분모는 tractor가 dispatch-eligible 상태였던 총 시간 [tractor-hours]이다. 별도로 count metric도 보고한다.

\[
P^{wait}_T=
\frac{\#\{\text{dispatch attempts blocked only by trailer}\}}
{\#\{\text{all dispatch attempts}\}}
\]

이렇게 해야 dock/driver/freight/legal waits가 trailer shortage로 오염되지 않는다.

두 번째 primary metric은 **trailer-days per move**다.

\[
TDM=
\frac{\sum_r \text{observed trailer occupied-days}_r}
{N_{\text{completed moves}}}
\]

단위는 trailer-days/move, 분모는 완료된 freight/trailer moves다. observation-window 종료 시 아직 cycle이 끝나지 않은 trailer는 우측 censoring으로 표시해야 하며, 단순히 마지막 시각에서 잘라 평균에 넣는 방식은 금지하는 것이 좋다. censoring된 cycle을 제외한 complete-case estimate와 관측 종료까지의 lower-bound estimate를 둘 다 보고하는 것이 재현 가능하다.

이 metric은 Little의 법칙과 연결된다.

\[
\bar L=
\lambda \times TDM
\]

단, 동일한 move 정의와 안정된 분석창을 사용해야 한다. \(\bar L\)은 평균 점유 trailers, \(\lambda\)는 moves/day, \(TDM\)은 trailer-days/move다. **[확립된 수학적 관계에 기반한 적용]** (<https://pubsonline.informs.org/doi/abs/10.1287/opre.9.3.383?journalCode=opre>)  
Source URL: https://doi.org/10.1287/opre.9.3.383

각 stop 직후에는 최소한 다음의 replay invariant를 다시 검사한다.

\[
0\le M_{r,s}\le Q^M_r,
\qquad
0\le V_{r,s}\le Q^V_r
\]

여기서 \(M_{r,s}\)는 stop \(s\) 직후 trailer \(r\) 안 freight mass [kg], \(Q^M_r\)는 trailer mass capacity [kg], \(V_{r,s}\)는 occupied volume [m³], \(Q^V_r\)는 volume capacity [m³]다.

pickup \(p_j\)와 delivery \(d_j\)에 대해서는

\[
t(p_j)\le t(d_j)
\]

를 강제하고, stop \(i\)의 time window \([e_i,l_i]\)에는

\[
e_i\le t^{service}_i\le l_i
\]

를 적용한다. trailer-capacity와 time-window insertion feasibility를 함께 검사하는 선례가 pickup-and-delivery-with-trailers 문헌에 있다. **[확립된 feasibility-check 구조]** (<https://link.springer.com/article/10.1007/s10100-020-00690-w>)  
Source URL: https://link.springer.com/article/10.1007/s10100-020-00690-w

추가로 identity invariant를 둔다.

\[
\sum_r 1[\text{freight }j\text{ on }r]\le1,\qquad
\sum_k1[k\text{ coupled to }r]\le1
\]

단일 trailer가 동시에 두 tractor와 결합되거나 동일 freight가 동시에 두 trailer에 존재하는 replay는 즉시 infeasible 처리한다. 이 식들은 물리적 상태보존을 위한 TAKT 권고식이다.

### baseline, held-out case, invalidation criterion

재현 가능한 최소 프로토콜은 다음과 같다.

1. **Calibration/base case:** 공개 TTRP/TTRPTW benchmark 중 한 instance family 또는 TAKT Leipzig 내부 case를 선택하되, 내부 case는 “synthetic/internal validation”으로 label한다. 공개 benchmark URL은 https://juangvillegas.com/download/ 이다. (<https://juangvillegas.com/download/>)
2. 동일 demand/event stream에 baseline과 separate-pool policy를 **paired identical seeds**로 실행한다.
3. trailer pool \(P_T\)를 한 개씩 줄이거나 늘리면서 `TW_T`, `TDM`, OTIF, total cost, blocked work orders, legal violations를 기록한다.
4. **Held-out case:** calibration에 사용하지 않은 board 또는 TTRPTW instance class를 그대로 적용한다. 예를 들어 clustered instance에서 calibration했다면 random-spatial/time-window class를 hold-out으로 둔다. TTRPTW benchmark에 geographically clustered/random 및 restrictive/less-restrictive time-window 구조가 존재하는 것은 공개 문헌에 명시된다. **[공개 benchmark 구조]** (<https://link.springer.com/article/10.1007/s10100-020-00690-w>)  
   Source URL: https://link.springer.com/article/10.1007/s10100-020-00690-w
5. judge contract는 run 전에 고정한다. 예를 들면 “same OTIF/legal feasibility를 유지하면서 tractors-waiting-for-trailer 감소 및 trailer-days/move 악화 없음”처럼 방향을 preregister한다. 구체적인 threshold는 프로젝트 목적에 따라 정해야 하며 외부 표준값은 **not found**다.

제안한 분리 sizing 방법을 **무효화할 outcome**도 명확히 잡아야 한다. held-out case에서 별도 trailer sizing이 coupled baseline보다 같은 OTIF/법규/blocked-work 조건에서 `TW_T`를 줄이지 못하거나, trailer pool을 늘려도 trailer-specific waits가 감소하지 않거나, 개선이 사실상 dock·driver·freight wait의 재분류 때문에 생긴 것으로 나타나면 trailer-pool model의 추가 복잡성을 정당화하지 못한다. 또한 calibration에서 선택된 \(P_T^\star\)가 held-out imbalance/dwell regime에서 반복적으로 shortage를 일으키면 “평균 dwell 기반 sizing만으로 충분하다”는 가설은 기각해야 한다.

## 권고와 근거 매핑

| 권고 | 근거 상태 | 지원 source URL |
|---|---|---|
| tractor 수와 trailer pool 수를 별도 decision variable로 둔다 | 확립된 모델링 선례 | https://doi.org/10.1016/j.ejor.2021.06.040 ; https://doi.org/10.1155/2022/3017196 |
| preload/drop trailer는 tractor가 아닌 trailer inventory를 점유하도록 모델링한다 | 공식 정의 + 일반 관행 | https://ops.fhwa.dot.gov/freight/FPD/glossary/index.htm |
| node-time trailer inventory balance와 cumulative deficit을 sizing의 핵심으로 사용한다 | 확립된 time-space/empty-reposition 방법 | https://doi.org/10.1016/j.trc.2022.103903 ; https://ageconsearch.umn.edu/record/317150/files/agecon-jtrf-0013.pdf |
| 평균 trailer inventory sanity check에 \(L=\lambda W\)를 사용한다 | 확립된 정리 | https://doi.org/10.1287/opre.9.3.383 |
| universal trailer:tractor ratio를 사용하지 않는다 | 특정 사례별 비율이 크게 조건 의존 | https://doi.org/10.1155/2022/3017196 ; https://doi.org/10.3390/math13172881 |
| tractor wait를 trailer/dock/driver/freight/legal 원인으로 배타적으로 분류한다 | FHWA의 실제 wait 구성 관찰에 기반한 권고 | https://ops.fhwa.dot.gov/freight/publications/eval_mc_industry/index.htm |
| `trailer-days/move`를 별도 KPI로 사용한다 | Little’s Law에서 유도한 프로젝트 metric | https://doi.org/10.1287/opre.9.3.383 |
| tractor_id, trailer_id, freight_id를 분리한 이벤트 replay를 유지한다 | 분리 운영 모델 및 실제 tracking practice 지원 | https://doi.org/10.1016/j.ejor.2021.06.040 ; https://assets.publishing.service.gov.uk/media/600474aae90e0763a48c0376/lst-trial-annual-report-2017_document.pdf |
| 각 stop 후 mass/volume, pickup-before-delivery, time-window feasibility를 다시 검사한다 | pickup-delivery-with-trailers benchmark 방법 지원 | https://link.springer.com/article/10.1007/s10100-020-00690-w |
| synthetic benchmark와 public empirical validation을 별도 label로 관리한다 | TTRP benchmark는 synthetic이고 LST raw data는 confidential | https://juangvillegas.com/download/ ; https://assets.publishing.service.gov.uk/media/5f44e435e90e0752a489b45b/Evaluation-Longer-Semi-Trailer-Trial-Annual-Report-2018-Update.pdf |
| held-out board/instance에서 paired-seed baseline 비교를 수행한다 | 공개 benchmark family가 다양한 geography/time-window 구조 제공 | https://link.springer.com/article/10.1007/s10100-020-00690-w |
| 공개 real-world tractor+trailer+freight timestamp event history를 primary validation으로 사용한다 | **not found** — 요구조건을 모두 충족하는 공개 dataset을 이번 검색에서 찾지 못함 | 영국 trial의 비공개 근거: https://assets.publishing.service.gov.uk/media/5f44e435e90e0752a489b45b/Evaluation-Longer-Semi-Trailer-Trial-Annual-Report-2018-Update.pdf ; truck-only 대체자료: https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ |
