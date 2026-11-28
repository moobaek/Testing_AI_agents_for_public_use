---
id: Q105-webgpt
question_id: Q105
domain: logistics
source: webgpt
title: 공용기 회수 실패와 순환 재고
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 귀로 화물과 회수 용기
---
# Q105 · 웹 GPT 딥리서치 원문

- 채팅: [https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a55ff-a9c0-83e8-8504-961ef079c59c](https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a55ff-a9c0-83e8-8504-961ef079c59c)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 자동차 인바운드 폐루프 컨테이너의 필요 재고량: 근거, 모델, 데이터, 검증 설계

## 결론 요약

폐루프 컨테이너의 “필요 재고량”을 단순히 평균 일수요 × 평균 회수일수로 정하는 것은 **평균 순환재고의 1차 근사**로는 정당화할 수 있지만, 품절 위험까지 제어하는 재고결정으로는 부족합니다. Little의 법칙은 정상상태에서 평균 시스템 내 재고가 평균 흐름률과 평균 체류시간의 곱이라는 점을 보장합니다. 즉 평균 순환재고의 핵심은

\[
E[N_{\mathrm{cycle}}]=\lambda E[T_{\mathrm{cycle}}],
\]

여기서 \(\lambda\)는 단위시간당 컨테이너 투입/요구량, \(T_{\mathrm{cycle}}\)은 컨테이너가 다시 가용 상태로 돌아오기까지의 전체 순환시간입니다. Little, 1961, *Operations Research*, 9(3), 383–387, DOI https://doi.org/10.1287/opre.9.3.383. [1](https://pubsonline.informs.org/doi/fpi/10.1287/opre.9.3.383) [2](https://ideas.repec.org/a/inm/oropre/v9y1961i3p383-387.html)

자동차 RTI 문헌은 실제로 이 아이디어를 확장해 운송 중, 공급업체 내부, 고객 내부, 반환 배치 대기, 안전재고를 따로 계산합니다. Lakhmi, Sahin, Dallery(2022)는 자동차 다공급자·다고객 RTI 네트워크에서 전체 필요량을 \(Y_r=FixNeed_r+VarNeed_r+SS_r\)로 정의하고, 빈 RTI의 변동 필요량을 평균 역방향 운송중 재고와 반환 배치재고의 합으로 구성합니다. 이 논문의 모델은 물리적 RTI fleet size와 반환경로·빈도 결정을 분리하므로, 귀하 프로젝트에서 “컨테이너 수량 산정”과 “빈 컨테이너 반환 라우팅”을 별개 실험요인으로 두려는 방향과 특히 잘 맞습니다. Lakhmi, Sahin & Dallery, 2022, *Sustainability* 14(24), 16796, DOI https://doi.org/10.3390/su142416796. [3](https://www.mdpi.com/2071-1050/14/24/16796)

반면 손실, 파손·수리, 확률적 회수시간이 있으면 평균만으로는 충분하지 않습니다. Cobb(2016)는 반환율과 수리가능 비율을 확률변수로 두고, 검사·수리·신규 구매 주기와 안전재고를 함께 결정하는 RTI 재고모형을 제시했습니다. 또 별도의 2016년 연구에서는 고유 RFID 태그의 fill–return 기록으로 cycle-time 분포와 return-rate 분포를 추정하는 방법을 제시했습니다. Cobb, 2016, *Transportation Research Part E* 86, 53–68; Cobb, 2016, *International Journal of Production Research* 54(14), 4356–4367, DOI https://doi.org/10.1080/00207543.2016.1162920. [4](https://www.sciencedirect.com/science/article/pii/S1366554515301848) [5](https://ideas.repec.org/a/eee/transe/v86y2016icp53-68.html) [6](https://www.tandfonline.com/doi/full/10.1080/00207543.2016.1162920)

따라서 귀하 시뮬레이터에서 권할 수 있는 방법은 **물리적 stock sizing을 먼저 고정하고, 그 뒤 return routing을 최적화하는 2단 구조**입니다. stock sizing의 기준량은 실제 또는 합성 태그 이벤트에서 추정한 전체 회전시간 분포, 손실률, 수리시간 분포를 이용해 정하고, 반환경로 정책은 그 고정 fleet 아래에서 빈 컨테이너-km와 shortage를 비교합니다. 이는 문헌에서 확립된 원리와 프로젝트용 실험설계를 구분한 제안입니다. [3](https://www.mdpi.com/2071-1050/14/24/16796) [4](https://www.sciencedirect.com/science/article/pii/S1366554515301848)

## 의사결정의 정확한 정의와 관측 단위

### 확립된 정의

RTI fleet sizing 문헌에서 의사결정량은 보통 특정 RTI 종류 \(r\)에 대해 네트워크에 존재해야 하는 **물리적 RTI 개수**입니다. Lakhmi et al.은 \(Stock_r\)를 “loaded 및 empty RTI를 모두 포함한 네트워크 내 총 RTI 수량”으로, \(Y_r\)를 해당 RTI 종류를 운용하는 데 필요한 총 RTI 재고로 정의하고 다음 조건을 둡니다. [3](https://www.mdpi.com/2071-1050/14/24/16796)

\[
Y_r = FixNeed_r + VarNeed_r + SS_r,
\]

\[
Y_r \le Stock_r.
\]

여기서 \(FixNeed_r\)는 forward flow를 위한 고정 필요량, \(VarNeed_r\)는 reverse empty flow 운용에 필요한 변동 필요량, \(SS_r\)는 매우 단기 변동성을 흡수하기 위한 안전재고입니다. 이 논문에서는 fleet size 자체는 중기 의사결정이고, 단기 문제에서는 이미 고정된 값으로 취급합니다. 즉 “컨테이너 몇 개를 보유할 것인가”와 “그 컨테이너를 어느 고객에서 어느 공급업체로 얼마나 자주 되돌릴 것인가”가 서로 다른 의사결정 계층입니다. [3](https://www.mdpi.com/2071-1050/14/24/16796)

귀하 사례에 맞춘 **권장 관측 단위**는 `(lane, container_type, physical_container_id, event_time)`입니다. 그러나 현재 plant stock이 `(plant,item)` 단위의 수량일 뿐이고 입고 후 lot identity가 사라진다는 점은 material lot tracking과 container tracking을 분리해서 다뤄야 한다는 뜻입니다. Odette의 자동차 RFID 권고는 RTI 자체에 전역적으로 고유한 container ID를 부여하고, empty/full 상태와 storage 입출고, customer/supplier 간 이동을 읽도록 설계되어 있습니다. 따라서 물류용 container identity를 도입한다고 해서 부품 lot identity까지 보존할 필요는 없습니다. Odette International, 2011, *RFID in Supply Chain Container Management*, LR01 v2.1. [7](https://www.odette.org/uploads/resources/document/LR01_RFID_in_SC_Container_Management_2021-06-29-140634_fmum.pdf)

Odette가 요구하는 관측은 full RTI의 출고, empty RTI의 수취, empty warehouse 입·출고, customer→shipper→supplier 단계의 이동 등이며, unique container ID와 시간·장소 정보가 결합되면 각 컨테이너의 실제 dwell 및 loop time을 복원할 수 있습니다. Odette는 supplier empty-storage inventory를 “container type + location” 또는 “container type + customer” 수준으로 관리하는 예도 제시합니다. [7](https://www.odette.org/uploads/resources/document/LR01_RFID_in_SC_Container_Management_2021-06-29-140634_fmum.pdf)

### 결정 시점에 사용 가능한 정보

stock sizing 시점에는 미래 사건을 사용하면 안 됩니다. 최소 정보집합을

\[
\mathcal I_t=
\{N^{empty}_{i,r}(t),N^{full}_{i,r}(t),N^{transit}_{\ell,r}(t),
N^{repair}_{r}(t),
\text{past event history},\text{known orders/schedule}\}
\]

처럼 두는 것이 적절합니다. 여기서 각 \(N\)은 시점 \(t\)까지 실제로 확인된 상태이고, 과거 event history에서만 dwell/return/loss/repair 분포를 추정합니다. Odette 표준은 물리적 이동 시점의 tag read와 backend/EDI 계획정보를 구분하며, EDI는 물리적 이동보다 앞서 계획정보를 제공한다고 설명합니다. 따라서 귀하 시뮬레이션에서도 “실제로 현재 위치가 확인된 컨테이너”와 “미래 예정 물동량”을 별도 상태변수로 유지하는 것이 표준 관행과 일치합니다. [7](https://www.odette.org/uploads/resources/document/LR01_RFID_in_SC_Container_Management_2021-06-29-140634_fmum.pdf)

**프로젝트용 제안:** lane별 stock decision을 “해당 lane에 할당할 수 있는 동일 type의 물리 컨테이너 수 \(F_{\ell r}\)”로 정의하되, pooled RTI라면 실제 의사결정 단위는 lane이 아니라 pool일 수 있습니다. Lakhmi et al.에서 pool RTI는 여러 supplier/customer 사이를 공유하고 dedicated RTI는 특정 supplier에 귀속되므로, pool 상황에서 lane별 fleet을 독립적으로 최적화하면 pooling 효과를 인위적으로 없앨 수 있습니다. [3](https://www.mdpi.com/2071-1050/14/24/16796)

## 손실·수리·dwell 분포를 포함하는 방법

### 평균 순환재고: Little의 법칙

정상상태 평균량의 가장 투명한 출발점은

\[
B_r=\lambda_r E[T_r]
\]

입니다. \(B_r\)는 평균적으로 loop 안에 묶여 있는 컨테이너 수, \(\lambda_r\)는 시간당 컨테이너 요구/출고율, \(T_r\)는 가용상태를 떠나 다시 가용상태로 돌아올 때까지의 cycle time입니다. Little의 원 논문은 \(L=\lambda W\)를 일반적인 queueing process에 대해 증명했습니다. [1](https://pubsonline.informs.org/doi/fpi/10.1287/opre.9.3.383) [2](https://ideas.repec.org/a/inm/oropre/v9y1961i3p383-387.html)

자동차 RTI 모델에서는 이를 세부구간으로 쪼갤 수 있습니다.

\[
T_r =
T^{sup\_dwell}_r+
T^{forward}_r+
T^{customer\_dwell}_r+
T^{empty\_wait}_r+
T^{reverse}_r+
T^{inspect/repair}_r.
\]

Lakhmi et al.은 공급업체 내부 시간 \(LF_k\), loaded transport lead time \(LFU_{kj}\), 고객 내부 시간 \(LU_j\), empty reverse transport lead time \(LUF_{jk}\)를 별도 파라미터로 두며, 평균 reverse in-transit inventory를 \(LUF_{jk}X_{jkr}\)로 계산합니다. [3](https://www.mdpi.com/2071-1050/14/24/16796)

그들의 빈 RTI 변동 필요량은

\[
VarNeed_r
=
\sum_{j,k} LUF_{jk}X_{jkr}
+
\sum_{j,k}Q_{jkr},
\]

입니다. 첫 항은 평균 빈 RTI 운송중 재고, 둘째 항은 반환 배치를 형성하며 대기하는 평균량입니다. 이 식은 “반환 빈도를 낮춰 full truck을 만들면 운송비는 줄지만 더 큰 RTI 재고가 필요하다”는 물리적 trade-off를 명시적으로 표현합니다. [3](https://www.mdpi.com/2071-1050/14/24/16796)

### 확률적 dwell 및 수요

Na, Sim & Lee(2019)는 단일 supplier–assembler 자동차 폐루프에서 일별 수요 \(D_t\), 일별 가용 RTI \(I_t\), 반환량 \(R_t\), 회수 lead time \(L_t\)를 두고

\[
Q_t^r=\min(D_t,I_t),
\]

\[
Q_t^e=\max(D_t-Q_t^r,0),
\]

\[
I_t=I_{t-1}+R_{t-1}-Q_{t-1}^r
\]

로 가용 수량과 shortage 대체용 disposable packaging을 모델링합니다. 이 논문은 수요와 lead-time 양쪽의 변동성이 fleet 투자량을 바꾸므로 deterministic cycle-time만 쓰는 방식이 불충분함을 시뮬레이션으로 보여줍니다. Na, Sim & Lee, 2019, *Sustainability* 11(23), 6579, DOI https://doi.org/10.3390/su11236579. [8](https://www.mdpi.com/2071-1050/11/23/6579)

Vanga & Venkateswaran(2020)은 reusable article fleet sizing을 stochastic demand와 turnaround time 하에서 lost-sales 및 back-order 양쪽으로 분석했습니다. 그들의 중요한 결과는 모델 조건하에서 fleet size가 turnaround-time의 **평균에는 의존하지만 분산에는 직접 의존하지 않고**, demand variance에는 유의하게 민감하다는 것입니다. 이는 모든 시스템에 대한 일반법칙이 아니라 해당 확률모형의 결과이므로, 귀하처럼 batch blocking과 finite horizon이 있는 DES에서 그대로 가정하면 안 됩니다. Vanga & Venkateswaran, 2020, *European Journal of Operational Research* 285(2), 566–582, DOI https://doi.org/10.1016/j.ejor.2020.02.004. [9](https://www.sciencedirect.com/science/article/pii/S0377221720301223) [10](https://www.sciencedirect.com/science/article/abs/pii/S0377221720301223)

### 손실과 수리

Cobb(2016)의 RTI 재고모형은 반환되는 비율과 반환품 중 수리가능 비율을 확률적으로 모델링하고, inspection·repair·new purchase를 결합합니다. cycle length는 expected return rate와 repairable percentage의 함수이고, 이 두 비율의 변동성은 필요한 safety stock에 영향을 줍니다. 따라서 귀하 DES에서는 컨테이너가 “가용 → 사용중 → 반환중 → 검사 → 수리 → 가용”을 순환하되 별도 absorbing `lost/scrapped` 상태를 갖는 방식이 문헌의 구조와 맞습니다. Cobb, 2016, *Transportation Research Part E* 86, 53–68. [4](https://www.sciencedirect.com/science/article/pii/S1366554515301848) [5](https://ideas.repec.org/a/eee/transe/v86y2016icp53-68.html)

프로젝트용 최소 상태모형은 다음처럼 둘 수 있습니다.

\[
F_{t+1}
=
F_t
-\text{loss}_t
-\text{scrap}_t
+\text{replacement}_t,
\]

\[
A_{t+1}
=
A_t-\text{issues}_t+\text{goodReturns}_t+\text{repairsCompleted}_t,
\]

여기서 \(F_t\)는 살아 있는 물리적 fleet, \(A_t\)는 즉시 사용가능한 수량입니다. loss는 재고가 단순히 “늦는 것”과 구별해야 합니다. RFID 관측에서 장기 미회수 컨테이너를 loss로 선언하려면 관측창 종료 때문에 아직 귀환하지 않은 개체와 구분해야 하며, 이는 censoring 문제입니다. Cobb의 RFID 연구도 long-cycle container를 보정하면서 cycle-time 및 return-rate 분포를 추정합니다. [11](https://www.researchgate.net/publication/298918812_Estimating_cycle_time_and_return_rate_distributions_for_returnable_transport_items) [6](https://www.tandfonline.com/doi/full/10.1080/00207543.2016.1162920)

### finite horizon의 censoring

8.6일 정도의 finite run에서 run 종료 시 아직 순환중인 컨테이너를 “손실”이나 매우 긴 dwell로 처리하면 분포가 편향됩니다. 통계적으로는 이것이 right censoring이며, Kaplan–Meier의 product-limit estimator는 관측종료 전에 event가 발생하지 않은 개체를 censoring으로 포함해 생존분포 \(S(t)=P(T>t)\)를 비모수 추정합니다. Kaplan & Meier, 1958, *Journal of the American Statistical Association* 53(282), 457–481, DOI https://doi.org/10.1080/01621459.1958.10501452. [12](https://www.tandfonline.com/doi/abs/10.1080/01621459.1958.10501452) [13](https://jhanley.biostat.mcgill.ca/bios601/SurvivalAnalysis/KaplanMeier1958.pdf)

따라서 cycle-time 경험분포를 단순히 “run 내 귀환한 컨테이너만”으로 계산하지 말고, run 종료 시 in-flight/at-customer/repair 상태인 컨테이너를 right-censored observation으로 보존해야 합니다. 동일한 이유로 귀하가 의심하는 horizon-end open order의 tardiness 0 처리도 terminal artifact를 만들 수 있으므로, 컨테이너 stock calibration 목적함수에서 closed-order tardiness만 최소화하는 것은 피하는 것이 좋습니다. Kaplan–Meier가 직접 tardiness 비용 문제를 해결하는 것은 아니지만, finite observation window로 인한 시간분포 bias를 다루는 표준 방법이라는 점은 확립되어 있습니다. [12](https://www.tandfonline.com/doi/abs/10.1080/01621459.1958.10501452)

## 보고된 수치와 전이 가능성

Na et al.(2019)의 실제 미국 자동차 supply-chain 입력에서 reusable container 가격은 USD 1,000/개, expendable container는 USD 40/개, reusable holding cost는 USD 0.09/개·일, 평균 일수요는 800개, 평균 return time은 10일이었습니다. 실험에서는 수요와 return-time CV를 각각 0.1, 0.2, 0.3으로 바꾸고, 운용기간을 2–5년, initial fleet를 1,700–2,200개로 25개 간격으로 조사했습니다. 3년 운용이고 두 CV가 모두 20%인 한 시나리오의 최적치는 1,975개였습니다. [8](https://www.mdpi.com/2071-1050/11/23/6579)

이 값은 **귀하 모델의 합리적 초기값으로 직접 이식하면 안 됩니다.** 해당 연구는 단일 supplier–single assembler, single product, dedicated ownership, no container loss, temporary shortage 때 disposable packaging이 항상 사용 가능, 같은 날 나간 package가 같은 날 함께 돌아오는 단순화, 일별 수요 정규분포를 전제로 합니다. 평균 10일 return time은 귀하의 약 8.6일 run보다도 길기 때문에, 동일한 temporal scale을 그대로 쓰면 한 run 안에서 full loop가 완결되지 않는 컨테이너가 많을 수 있습니다. [8](https://www.mdpi.com/2071-1050/11/23/6579)

따라서 이 논문의 **전이 가능한 것은 1,975라는 숫자가 아니라 실험 변수의 구조**입니다. 즉 fleet size를 수요율, return-time 분포, 운영기간, shortage 대체비용과 함께 sensitivity analysis해야 한다는 점이 전이 가능합니다. [8](https://www.mdpi.com/2071-1050/11/23/6579)

Lakhmi et al.(2022)의 자동차 산업 case에서는 pool RTI의 단기 반환 최적화로 사용 트럭 수 30%, 트럭당 평균 이동거리 20% 감소를 보고했고, dedicated와 pool RTI를 공동계획했을 때 transport cost 약 9% 개선을 보고했습니다. 그러나 논문 자체가 추가 회사·다른 demand/release/fleet-size 자료로 결론을 확인해야 한다고 명시하며, 원 데이터는 corresponding author에게 “reasonable request”로 제공되는 조건이어서 독립적인 완전재현 자료가 아닙니다. [3](https://www.mdpi.com/2071-1050/14/24/16796)

또한 이 결과의 거리 지표는 **트럭 이동거리**이지 container-km가 아닙니다. 귀하 실험에서 empty-container kilometreage를 측정하려면 다음처럼 별도 정의하는 것이 맞습니다.

\[
EKM
=
\sum_{\text{empty movements }m}
n_m\,d_m,
\]

여기서 \(n_m\)은 movement \(m\)에 실린 빈 컨테이너 수, \(d_m\)은 그 movement의 실제 거리(km)입니다. 트럭 한 대가 빈 컨테이너 1개를 싣든 100개를 싣든 truck-km는 같지만 EKM은 100배 차이날 수 있으므로 두 지표는 동일하지 않습니다. Lakhmi et al.도 truck capacity와 empty RTI 수량을 별도 변수로 모델링합니다. [3](https://www.mdpi.com/2071-1050/14/24/16796)

## 공개 tagged return-loop 검증자료와 데이터 공백

### 사용할 수 있는 공개 자료

가장 직접적인 공개 **방법론적 검증자료**는 Cobb(2016)입니다. 이 논문은 uniquely tagged RTI의 fill과 return을 추적해 backward fill-to-fill cycle time의 확률밀도를 추정하고, 그 분포에서 return observation window를 만든 뒤 production lot별 return rate distribution을 추정합니다. 일부만 RFID-tagged인 fleet에서도 tagged fraction을 추정하고 partial tagging 오차를 분석합니다. 다만 검증 가능한 공개 페이지에서는 underlying event-level raw data의 공개 다운로드를 찾지 못했습니다. 논문 자체는 Taylor & Francis를 통해 접근되며, 원 raw tag event dataset의 공개 라이선스는 **not found**입니다. [6](https://www.tandfonline.com/doi/full/10.1080/00207543.2016.1162920) [11](https://www.researchgate.net/publication/298918812_Estimating_cycle_time_and_return_rate_distributions_for_returnable_transport_items)

자동차 산업에서 공개적으로 접근 가능한 가장 유용한 event-schema 자료는 Odette International의 *RFID in Supply Chain Container Management*입니다. 이 권고는 container별 globally unique ID, tag read at empty receipt, full outbound, empty-storage arrival/departure, shipping, internal transfer, repair/disposal status 등을 정의합니다. 이는 관측 스키마 검증에는 매우 유용하지만 실제 tagged return-loop observation dataset은 아닙니다. 문서는 공개 PDF로 열람 가능하지만 Odette 저작권 자료이며 open-data license는 표시되지 않습니다. [7](https://www.odette.org/uploads/resources/document/LR01_RFID_in_SC_Container_Management_2021-06-29-140634_fmum.pdf)

ISO 17364는 RFID의 RTI layer를 정의하고 RTI 식별용 data protocol을 규정하는 국제표준입니다. 공개 검색 페이지에서 표준의 범위와 RTI용 RFID 데이터 계층은 확인할 수 있으나 전체 표준 본문은 상업적 접근 조건이며, 역시 observation dataset은 아닙니다. [14](https://standards.theiteh.com/catalog/standards/iso/e44bdb21-b2a8-475a-83ca-74e17d57a886/iso-17364-2009) [15](https://standards.iteh.ai/catalog/standards/iso/e44bdb21-b2a8-475a-83ca-74e17d57a886/iso-17364-2009)

Giubilato, Zhang & Alfieri(2019)는 실제 자동차 returnable-container supply network를 RFID 기반 DES로 연구했으며 IFAC-PapersOnLine 52(13), 325–330에 발표했습니다. 그러나 검색한 공개 자료에서 event-level 산업 원자료의 공개 저장소·라이선스는 **not found**입니다. DOI는 https://doi.org/10.1016/j.ifacol.2019.11.127 입니다. [16](https://www.sciencedirect.com/science/article/abs/pii/S2405896319310754) [17](https://www.researchgate.net/publication/338160609_Automotive_Returnable_Container_Management_with_RFIDA_Simulation_Approach)

### 공개 원시 관측자료에 대한 결론

이번 검색에서 **자동차 inbound RTI에 대해 개별 container ID, 시간, 출발·도착 location, full/empty 상태, repair/loss 상태를 포함한 공개 event-level return-loop dataset은 not found**입니다. 검색된 Zenodo/Mendeley RFID 공개자료들은 parcel tracking이나 일반 RFID signal/read 실험자료였고, 자동차 returnable-container closed loop validation이라는 조건을 충족하지 않았습니다. 예를 들어 DUTR는 300개 UHF tag의 RF transmission dataset이지만 물류 cycle data가 아닙니다. [18](https://zenodo.org/records/18417198) [19](https://data.mendeley.com/datasets/3gb2v3sfv5/1)

따라서 재현성 관점에서 가장 현실적인 방법은 Odette/ISO event semantics를 따르는 **synthetic or instrumented tagged-event log**를 시뮬레이터에서 생성하고, Cobb 방식으로 cycle/return 분포를 다시 추정해 ground truth와 비교하는 것입니다. 이것은 공개 실측 benchmark를 대체하는 완전한 외부검증은 아니므로 “internal reproducibility test”로 라벨링해야 합니다. Cobb와 Odette는 각각 추정법과 이벤트 식별체계를 근거로 제공하지만, 귀하 시뮬레이터 자체가 외부 현실성을 증명하는 것은 아닙니다. [6](https://www.tandfonline.com/doi/full/10.1080/00207543.2016.1162920) [7](https://www.odette.org/uploads/resources/document/LR01_RFID_in_SC_Container_Management_2021-06-29-140634_fmum.pdf)

## 귀하 프로젝트용 재현 가능한 비교 설계

다음은 **문헌에서 확립된 숫자가 아니라 제안하는 실험 프로토콜**입니다. stock sizing과 routing을 분리하고, paired seeds 및 기존 judging contract를 유지하도록 설계했습니다.

**Baseline A — deterministic cycle-stock.** 각 `(container_type, closed-loop pool 또는 dedicated lane)`에 대해 calibration sample에서 평균 issue rate \(\hat\lambda\)와 평균 관측 cycle time \(\hat\mu_T\)를 구해

\[
F_A=\left\lceil \hat\lambda \hat\mu_T \right\rceil
\]

로 초기 fleet를 정합니다. 이는 Little의 법칙 기반 평균량일 뿐 safety stock가 없으므로 “낮은 서비스 수준 baseline”으로 명시해야 합니다. [1](https://pubsonline.informs.org/doi/fpi/10.1287/opre.9.3.383)

**Proposed B — distribution-aware fleet.** tagged event log에서 cycle-time survival distribution을 추정하되 horizon에서 반환되지 않은 개체는 right-censored로 처리합니다. loss는 별도 상태로 추정하고 repair 대상이면 repair-time 분포를 cycle에 포함합니다. fleet \(F\)를 후보 그리드로 바꾸며 simulation에서 shortage probability 또는 shortage container-ticks가 사전 지정된 service criterion을 만족하는 최소 \(F\)를 선택합니다. distributional estimation은 Cobb의 RTI tagging 방법과 Kaplan–Meier censoring 원칙, loss/repair treatment는 Cobb inventory model을 근거로 합니다. [4](https://www.sciencedirect.com/science/article/pii/S1366554515301848) [6](https://www.tandfonline.com/doi/full/10.1080/00207543.2016.1162920) [12](https://www.tandfonline.com/doi/abs/10.1080/01621459.1958.10501452)

컨테이너 shortage 지표는 다음처럼 물질 shortage와 분리하는 것이 좋습니다.

\[
CS_t =
\max\{0,D^{container}_t-A^{container}_t\},
\]

\[
CS_{\mathrm{ticks}}=\sum_t\mathbf 1(CS_t>0),
\]

\[
CS_{\mathrm{units}}=\sum_t CS_t.
\]

이때 plant material stock 부족으로 batch가 못 뜬 경우와 “material은 있지만 포장용 컨테이너가 없어서 출하/packing이 막힌 경우”를 별도 reason code로 기록해야 합니다. 그렇지 않으면 container stock sizing의 효과를 현재 line-stoppage ledger와 인과적으로 분리할 수 없습니다.

routing 비교에서는 fleet를 **동일한 \(F\)로 고정**하고 두 정책만 바꿉니다. 예를 들어 R0는 현재 return routing, R1은 shortage-aware empty-container return입니다. 이렇게 해야 “더 많은 컨테이너를 샀기 때문에 shortage가 줄었다”와 “같은 fleet를 더 잘 돌려 shortage가 줄었다”를 구별할 수 있습니다. RTI literature 역시 중기 fleet-size와 단기 empty-flow/frequency optimization을 분리합니다. [3](https://www.mdpi.com/2071-1050/14/24/16796)

빈 컨테이너 운송량은 truck-km가 아니라

\[
EKM=\sum_m n^{empty}_m d_m
\]

을 1차 지표로 기록하고, truck-km는 보조지표로 함께 보존하십시오. 또한 loaded container-km도 별도 기록하면 어떤 정책이 단순히 empty legs를 loaded legs로 재분류했는지 확인할 수 있습니다.

평가의 주요 paired outcomes는 `(container-shortage units, container-shortage ticks, empty-container km, truck-km, total cost, OTIF)`가 되어야 합니다. total cost와 OTIF는 기존 judging contract를 그대로 적용하고, 컨테이너 정책이 기존 line-stoppage나 tardiness 계산의 horizon artifact를 이용하지 못하게 terminal open orders를 별도 보고하십시오. finite run에서 귀환하지 않은 컨테이너도 loss로 처리하지 말고 `in-flight-at-censor`로 기록합니다. censoring을 별도 표시해야 한다는 통계적 근거는 Kaplan–Meier 방법에 있습니다. [12](https://www.tandfonline.com/doi/abs/10.1080/01621459.1958.10501452)

**held-out case**는 하나의 완전한 board를 tuning에서 제외하는 것이 가장 강한 시험입니다. 예를 들어 Leipzig에서 분포 추정과 hyperparameter 선정, 다른 board들에서 calibration check를 하고, Regensburg 같은 한 board를 최종 hold-out으로 고정하는 식입니다. 어느 특정 board를 hold-out으로 선택할지는 문헌의 사실이 아니라 실험설계 선택입니다. 중요한 것은 hold-out의 container-demand, loop distance, supplier count, cycle-time distribution을 tuning에 쓰지 않는 것입니다.

paired seed \(s\)마다

\[
\Delta CS_s=CS_{B,s}-CS_{A,s},
\]

\[
\Delta EKM_s=EKM_{B,s}-EKM_{A,s}
\]

를 기록하고, 평균뿐 아니라 paired distribution을 보고하는 것이 좋습니다. 물리적 fleet가 다른 stock-sizing 비교에서는 \(F_A\)와 \(F_B\) 차이도 반드시 함께 보고해야 합니다. 그렇지 않으면 shortage 개선이 fleet 증대 때문인지 추정방법 때문인지 판단할 수 없습니다.

### 무엇이 제안 방법을 기각하게 만드는가

다음 결과가 hold-out에서 나오면 distribution-aware sizing을 지지하는 가설은 **반증된 것으로 취급**하는 것이 적절합니다. 같은 또는 더 큰 fleet를 사용했는데도 baseline보다 shortage가 감소하지 않거나, shortage 감소가 있더라도 empty-container km가 사전 허용범위를 넘게 증가하거나, 기존 judging contract의 total-cost bound·OTIF margin·legal constraints·blocked-order 조건을 위반하면 방법을 채택하지 않습니다. 특히 training/calibration board에서만 shortage가 줄고 held-out board에서는 효과가 사라지면, 추정한 dwell/loss/repair 분포가 board 간 전이되지 않는다는 증거입니다.

또 하나의 강한 기각조건은 tagged-log에서 추정한 cycle-time distribution으로 시뮬레이션한 return counts가 held-out tagged observations의 return-time/shortage 패턴을 재현하지 못하는 경우입니다. Cobb 방식이 실제 tagged cycle-time과 return-rate distribution을 예측에 사용하는 것이 핵심이므로, 그 중간 검증을 통과하지 못하면 fleet-size 결과가 우연한 cost tuning일 가능성을 배제하기 어렵습니다. [6](https://www.tandfonline.com/doi/full/10.1080/00207543.2016.1162920)

현재 가장 큰 blocker는 공개 자동차 RTI 원시 tagged-loop dataset 부재입니다. 따라서 외부 검증과 내부 simulator-validation을 동일하게 표현하면 안 됩니다. 또 현재 프로젝트 brief의 material inventory가 aggregate `(plant,item)` 수준이므로, 개별 container ID를 추가할 때 material lot identity를 새로 만들 필요는 없지만, “어느 container가 어느 시점에 full/empty/repair/in-transit였는가”는 별도 entity state로 구현해야 합니다. Odette의 자동차 RTI tracking 구조가 바로 이 분리를 지원합니다. [7](https://www.odette.org/uploads/resources/document/LR01_RFID_in_SC_Container_Management_2021-06-29-140634_fmum.pdf)

## 근거 수준과 최종 권고

**확립된 것:** 평균 순환재고는 throughput × 평균 cycle time이라는 Little의 법칙으로 설명할 수 있고, 자동차 RTI 문헌은 운송중·내부 dwell·반환 배치·safety stock을 합산해 fleet 필요량을 구성합니다. stochastic demand/return time, loss, repair가 fleet 필요량에 영향을 준다는 모델과 실증적 case-study 문헌도 존재합니다. [1](https://pubsonline.informs.org/doi/fpi/10.1287/opre.9.3.383) [3](https://www.mdpi.com/2071-1050/14/24/16796) [4](https://www.sciencedirect.com/science/article/pii/S1366554515301848)

**조건부로 확립된 것:** RFID/tag event를 이용해 individual RTI cycle-time과 return-rate distribution을 추정할 수 있으며, automotive industry 표준은 이를 위한 unique ID와 movement-event structure를 제공합니다. 다만 공개 automotive raw benchmark는 확인되지 않았습니다. [6](https://www.tandfonline.com/doi/full/10.1080/00207543.2016.1162920) [7](https://www.odette.org/uploads/resources/document/LR01_RFID_in_SC_Container_Management_2021-06-29-140634_fmum.pdf)

**논쟁적이거나 일반화 불가한 것:** 특정 safety-stock 비율, 특정 loss allowance, 특정 “며칠분 컨테이너” 규칙은 보편값으로 확인되지 않았습니다. Lakhmi et al.조차 safety stock을 경험적 fraction으로 두며 부족이 많으면 조정한다고 명시합니다. 따라서 귀하 시뮬레이터에서 예를 들어 “평균의 20%” 같은 수치를 쓰려면 문헌값이 아니라 pre-registered experimental choice로 표기해야 합니다. [3](https://www.mdpi.com/2071-1050/14/24/16796)

| 귀하 사례에 대한 권고 | 지원 근거 |
|---|---|
| 물리 fleet size와 empty-return routing을 서로 다른 의사결정으로 분리 | Lakhmi, Sahin & Dallery (2022), 자동차 RTI에서 mid-term fleet sizing과 short-term routing/frequency를 분리. [3](https://www.mdpi.com/2071-1050/14/24/16796) |
| baseline은 \(F=\lceil\lambda E[T]\rceil\)로 두되 safety-stock 없는 단순 baseline이라고 명시 | Little (1961), \(L=\lambda W\). [1](https://pubsonline.informs.org/doi/fpi/10.1287/opre.9.3.383) |
| 실제 채택 후보는 dwell, repair, loss와 stochastic return을 포함한 distribution-aware sizing | Cobb (2016), stochastic returns·repair·purchase·safety stock; Cobb (2016) RFID cycle/return distributions. [4](https://www.sciencedirect.com/science/article/pii/S1366554515301848) [6](https://www.tandfonline.com/doi/full/10.1080/00207543.2016.1162920) |
| 8.6일 finite horizon에서 미귀환 컨테이너를 loss로 세지 말고 right-censored 처리 | Kaplan & Meier (1958), incomplete/right-censored observations. [12](https://www.tandfonline.com/doi/abs/10.1080/01621459.1958.10501452) |
| material lot identity와 container identity를 분리하고 RTI별 unique ID/event log만 추가 | Odette International (2011), automotive RTI unique-ID 및 movement-event 표준. [7](https://www.odette.org/uploads/resources/document/LR01_RFID_in_SC_Container_Management_2021-06-29-140634_fmum.pdf) |
| 성능 비교는 shortage와 **empty-container km**를 함께 보고하고 truck-km와 구분 | Lakhmi et al.은 RTI quantity, truck capacity, truck distance를 별도 모델링하여 fleet–transport trade-off를 명시. [3](https://www.mdpi.com/2071-1050/14/24/16796) |
| tuning에 쓰지 않은 완전한 board를 hold-out으로 두고 paired seeds로 검증 | 이는 본 프로젝트를 위한 실험설계 제안; 외부 automotive raw tagged benchmark는 이번 조사에서 **not found**. Cobb의 tagged-return 방법이 관측 검증의 근거. [6](https://www.tandfonline.com/doi/full/10.1080/00207543.2016.1162920) |
