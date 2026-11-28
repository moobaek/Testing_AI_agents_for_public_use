---
id: F03-webgpt
question_id: F03
domain: factory-sim
source: webgpt
title: 소모품 — 진짜 수명은 숨어 있고 증상만 보일 때 교체 정책
origin: AMS 소모품 사건 — 5건 중 4건은 이미 승인된 정비 주문이 있어 걸 조치가 없음 · 수명 Weibull β≈3 으로 현실화
---
# F03 · 웹 GPT 딥리서치 원문

- 채팅: [https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1c15-79b0-83ee-bda6-1b913c79655f](https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1c15-79b0-83ee-bda6-1b913c79655f)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 반도체 소모품의 불완전 관측하 교체·진단 정책: TAKT/AMS에 맞는 연구 정리

## 핵심 결론

**확립된 이론 쪽의 결론은 비교적 명확하다.** 소모품 수명이 개체별로 크게 달라지고, 실제 열화상태가 usage counter가 아니라 공정 증상으로만 부분적으로 관측된다면, “N회 사용 후 무조건 교체” 같은 고정 사용량 정책은 기준선으로는 유용하지만 일반적으로 충분한 정책은 아니다. 고전적 age replacement는 수명분포만 알고 상태신호가 없을 때의 합리적 기준이고, delay-time 모델은 “결함이 생긴 뒤 고장까지 관측 가능한 잠복기간”이 있을 때 검사주기를 최적화하며, POMDP는 실제 열화상태가 숨겨져 있고 센서가 불완전할 때 Bayesian belief 자체를 상태로 삼아 교체·검사·대기를 최적화한다. degradation signal로 RUL을 추정할 수 있다면 condition/RUL threshold 정책이 자연스럽다. Barlow & Hunter의 고전적 age-replacement, Christer–Waller의 delay-time 모델, Ohnishi–Kawai–Mine과 후속 POMDP 문헌이 이 구조를 뒷받침한다. [1](https://pubsonline.informs.org/doi/10.1287/opre.8.1.90) [2](https://www.tandfonline.com/doi/abs/10.1057/jors.1984.80) [3](https://www.sciencedirect.com/science/article/abs/pii/S0377221786800145) [4](https://www.sciencedirect.com/science/article/pii/S2405896322011831)  
Barlow & Hunter (1960), *Operations Research* 8(1):90–100, https://doi.org/10.1287/opre.8.1.90 ; Christer & Waller (1984), *Journal of the Operational Research Society* 35:401–406, https://doi.org/10.1057/jors.1984.80 ; Ohnishi, Kawai & Mine (1986), *European Journal of Operational Research* 27:117–128.

**TAKT의 경우에는 “usage cap + symptom-based belief + opportunistic replacement”의 하이브리드가 가장 잘 맞는다.** 구체적으로는 usage counter를 prior로 쓰고, AMS가 만든 공정증상에서 소모품 열화확률 또는 RUL 분포를 갱신하며, 정기 PM이 가까우면 교체 threshold를 낮추고, PM이 멀면 더 높은 확신 또는 더 짧은 RUL을 요구하는 정책이다. scheduled/unscheduled maintenance opportunity가 있을 때 최적 control limit이 “다음 scheduled opportunity까지 남은 시간”의 함수가 된다는 연구가 있고, 이는 TAKT에서 이미 승인된 maintenance order를 별도의 decision context로 취급해야 함을 직접 지지한다. [5](https://link.springer.com/article/10.1007/s11134-019-09627-w) [6](https://ideas.repec.org/a/eee/proeco/v193y2017icp365-380.html) [7](https://research.tue.nl/p/en/research-outputs/condition-based-maintenance-at-both-scheduled-and-unscheduled-opp)

반대로, **“Weibull shape≈3이 반도체 소모품 전반의 실측 산업값”이라는 근거는 찾지 못했다.** 공개 논문을 조사한 범위에서 focus/edge ring, CMP pad/conditioner, dicing blade, bonding capillary, probe card/test socket 각각에 대해 다수 개체의 실제 교체수명을 추적해 Weibull 또는 lognormal 파라미터와 confidence interval까지 공개한 population life-distribution 자료는 **not found**였다. 따라서 TAKT의 β≈3은 사용자가 지정한 대로 내부 simulation assumption으로 유지하되, 실제장비용 도구로 전환할 때는 fab별 censored life data로 재추정해야 한다. 공개문헌에는 대신 “500 h”, “수십만~100만 bond”, “10^5–10^6 touchdowns”, 특정 pad의 “16–20 h” 같은 권고치·단일 endurance 시험·wear-rate 자료가 주로 존재한다. [8](https://swb.skku.edu/_res/pnpl/etc/2017-6.pdf) [9](https://ewh.ieee.org/r10/malaysia/cpmt/IEMT2014/Technical%20Paper/oral%20paper/IEMT2014-P044.pdf) [10](https://www.mdpi.com/2674-0729/5/3/18) [11](https://www.mdpi.com/2076-3417/11/8/3521)

## 교체정책의 이론적 기반

### Age replacement와 고정 usage limit

수명 \(T\)의 생존함수를 \(S(t)=P(T>t)\), 고장누적분포를 \(F(t)=1-S(t)\), 예방교체비용을 \(C_P\), 고장 후 교체비용을 \(C_F\)라 하자. 고장 전이면 사용연령 \(\tau\)에서 교체하는 고전적 age-replacement 정책의 장기 평균비용률은 renewal-reward 정리에 의해

\[
g(\tau)=
\frac{
C_P S(\tau)+C_F F(\tau)
}{
E[\min(T,\tau)]
}
=
\frac{
C_P S(\tau)+C_F F(\tau)
}{
\int_0^\tau S(u)\,du
}.
\]

최적 age limit은 \(\tau^*=\arg\min_\tau g(\tau)\)이다. 이것은 사실상 “최적화된 usage limit”이며, 상태센서가 없을 때의 가장 중요한 benchmark다. Barlow & Hunter는 renewal theory로 이 계열의 예방교체 정책과 최소비용 조건을 정립했다. [1](https://pubsonline.informs.org/doi/10.1287/opre.8.1.90)

TAKT 내부 가정처럼 Weibull 수명을 사용한다면

\[
S(t)=\exp[-(t/\eta)^\beta],
\qquad
h(t)=\frac{\beta}{\eta}\left(\frac{t}{\eta}\right)^{\beta-1}.
\]

따라서 \(\beta>1\)이면 hazard가 사용량과 함께 증가한다. β≈3은 그러한 increasing-hazard wear-out regime을 시뮬레이션한다는 뜻이지만, 앞서 말했듯 β≈3 자체는 공개 반도체 소모품 전체에서 확인된 산업공통값이 아니다. Barlow–Hunter형 age policy가 특히 적합한 것은 상태신호가 없거나 신호가 lifetime heterogeneity에 관한 정보를 거의 추가하지 못할 때다. [1](https://pubsonline.informs.org/doi/10.1287/opre.8.1.90)

### Delay-time 모델

Delay-time 접근은 정상 상태에서 **detectable defect state**가 발생한 뒤 실제 failure까지 \(H\)라는 delay time이 존재한다고 가정한다. 정기검사가 이 기간 안에 들어오면 예방조치가 가능하고, 그렇지 않으면 고장으로 진행한다. Christer & Waller는 산업설비 inspection maintenance를 이 틀로 모델링했다. 따라서 “소모품 자체는 직접 보이지 않지만 etch uniformity drift, bond-quality degradation 같은 증상이 먼저 나타난 뒤 실제 불량으로 넘어간다”는 상황에는 매우 자연스러운 모델이다. [2](https://www.tandfonline.com/doi/abs/10.1057/jors.1984.80)

검사간격을 \(\Delta\)라 하고 defect 발생시점에서 다음 검사까지 남은 시간이 정상상태에서 대략 \(U\sim\mathrm{Uniform}(0,\Delta)\)라고 두는 단순 periodic-inspection 근사에서는, defect가 inspection 전에 failure로 넘어갈 확률을

\[
P(H<U)
=
\frac{1}{\Delta}\int_0^\Delta F_H(u)\,du
\]

로 쓸 수 있다. 따라서 검사 빈도가 높아질수록 놓치는 defect는 줄지만 inspection cost는 증가하고, 최적 \(\Delta\)는 failure cost, inspection cost, delay-time 분포의 trade-off에서 나온다. 이 “결함발생→잠복→고장” 구조 자체는 확립되어 있지만, 각 반도체 소모품의 \(H\) 분포에 대한 공개 표준값은 **not found**다. [2](https://www.tandfonline.com/doi/abs/10.1057/jors.1984.80)

### POMDP: TAKT 상황에 가장 직접적인 이론

소모품의 진짜 상태 \(s_t\)가 숨겨져 있고 AMS가 보는 신호 \(o_t\)만 noisy하게 상태를 반영한다면, belief

\[
b_t(s)=P(s_t=s\mid o_{0:t},a_{0:t-1})
\]

를 유지하는 POMDP가 표준적인 수학적 표현이다. action \(a_t\) 후 observation \(o_{t+1}\)을 받으면 Bayesian update는

\[
b_{t+1}(s')
=
\frac{
O(o_{t+1}\mid s',a_t)
\sum_s P(s'\mid s,a_t)b_t(s)
}{
\sum_{\tilde s}
O(o_{t+1}\mid \tilde s,a_t)
\sum_sP(\tilde s\mid s,a_t)b_t(s)
}.
\]

무한할인비용 문제의 Bellman 식은

\[
V(b)=
\min_a
\left[
c(b,a)+
\gamma\sum_o P(o\mid b,a)V(\tau(b,a,o))
\right].
\]

Ohnishi, Kawai & Mine은 incomplete state information 하 inspection/replacement를 POMDP로 다뤘고, Maillart 및 후속 연구들은 condition monitoring과 obvious failure를 함께 다루며 threshold/control-limit 구조가 나타나는 경우를 보였다. 최근 연구도 imperfect monitoring에서 inspection, preventive maintenance, corrective maintenance를 하나의 POMDP로 최적화한다. [3](https://www.sciencedirect.com/science/article/abs/pii/S0377221786800145) [12](https://www.tandfonline.com/doi/full/10.1080/074081791009059) [4](https://www.sciencedirect.com/science/article/pii/S2405896322011831) [13](https://www.sciencedirect.com/science/article/pii/S0377221723003867)

이 모델이 고정 usage limit보다 이길 여지는 명확하다. 두 동일 usage-counter 소모품이 서로 다른 symptom history를 보일 때 posterior failure risk가 달라진다면, age-only 정책은 이 정보를 버리지만 POMDP/CBM은 이용한다. 반대로 신호의 sensitivity/specificity가 낮거나 inspection/monitoring 비용이 크고 \(P(T\mid\text{signal})\)이 \(P(T\mid age)\)와 거의 같다면 condition information의 경제적 가치가 작아 age policy가 충분할 수 있다. 실제 POMDP 문헌은 inspection accuracy와 상태확률에 따른 control limit 구조를 제시하며, 테스트 sensitivity/specificity 자체를 maintenance decision과 함께 최적화한 연구도 있다. [14](https://journals.sagepub.com/doi/10.1177/1748007810395667) [4](https://www.sciencedirect.com/science/article/pii/S2405896322011831)

### RUL 기반 predictive replacement

ISO 13381-1은 prognostics를 관측된 상태·증상으로 미래 condition과 remaining life를 예측하는 과정으로 다루며, 2025판이 현재 일반지침이다. degradation process \(X(t)\)와 failure threshold \(L\)를 쓸 경우 first-passage failure time은

\[
T_f=\inf\{u\ge t:X(u)\ge L\},
\]

그리고 시점 \(t\)의 조건부 RUL은

\[
R_t=T_f-t\mid \mathcal Y_t
\]

이다. 여기서 \(\mathcal Y_t\)는 지금까지의 sensor/metrology history다. noisy monotonic degradation에는 gamma process와 filtering/MCMC를 이용한 RUL 추정이 대표적인 확립 방법이다. [15](https://www.iso.org/standard/88029.html?browse=ics) [16](https://www.sciencedirect.com/science/article/pii/S0951832015003683)  
ISO 13381-1:2025, https://www.iso.org/standard/88029.html ; Le Son, Fouladirad & Barros (2016), *Reliability Engineering & System Safety* 149:76–87, https://doi.org/10.1016/j.ress.2015.12.016.

반도체 batch manufacturing에 gamma-process 기반 prognostics를 적용해 health indicator에서 RUL distribution과 confidence interval을 계산한 연구도 존재한다. 그러나 이것이 focus ring, blade, capillary 같은 특정 consumable의 실제 population RUL을 검증한 것은 아니다. “process degradation prognosis가 가능하다”와 “소모품별 RUL model이 field-validated됐다”는 구분해야 한다. [17](https://www.sciencedirect.com/science/article/pii/S095915241630138X)

## 반도체 소모품의 공개 수명·변동성 데이터

공개 자료의 가장 중요한 한계는 **대부분 ‘수명분포’가 아니라 특정 recipe/material에서의 endurance 또는 wear-rate 시험**이라는 점이다. 따라서 아래 값들을 TAKT의 Weibull 파라미터로 직접 치환해서는 안 된다. 각각을 “population distribution”, “nominal recommendation”, “wear measurement”, “single-condition endurance”로 분리해야 한다.

| 소모품 | 공개된 정량자료 | 자료의 성격 | 실제 life distribution |
|---|---|---|---|
| Focus/edge ring | 한 연구는 누적 etch time이 **500 h 이상**이면 focus ring을 교체한다고 기술; erosion이 wafer-edge sheath와 profile을 바꿈. [8](https://swb.skku.edu/_res/pnpl/etc/2017-6.pdf) [18](https://cpseg.eecs.umich.edu/pub/articles/JVSTA_39_063002_2021.pdf) | 공정상 교환 기준/재료·erosion 연구 | **not found** |
| CMP pad | Son & Lee 실험에서 conventional conditioning은 **12 h 이후 MRR 급락**, **16 h에서 groove 소진·wafer break**; 새 conditioning 방식은 **20 h까지 사용**, pad cut rate 43.4 vs 22.2 μm/h. [11](https://www.mdpi.com/2076-3417/11/8/3521) | 단일 실험조건 endurance + wear rate | **not found** |
| CMP conditioner | conditioner wear가 cut-rate 감소와 lifetime을 좌우하며, 20–40 h accelerated/conditioning 시험들이 보고됨. [19](https://www.cambridge.org/core/journals/mrs-online-proceedings-library-archive/article/abs/cmp-active-diamond-characterization-and-conditioner-wear/C8A545B8D686A177B24E0DD0C070F283) [20](https://www.sciencedirect.com/science/article/pii/S0043164817303149) [21](https://ptacts.uspto.gov/ptacts/public-informations/petitions/1555299/download-documents?artifactId=WuKELbONd_6gALcgUj31jdqtzl3mt1pfN01ijJKB_klRUkxIOSBGpxM) | accelerated wear test | **not found** |
| Dicing blade | silicon dicing에서 dicing force가 커질수록 **blade wear rate와 edge chipping이 함께 증가**한다는 실험이 보고됨. [22](https://www.jstage.jst.go.jp/article/kikaic1979/65/630/65_630_801/_article/-char/en) | wear/chipping relation | **not found** |
| Bonding capillary | IEMT 연구는 material/condition에 따라 tool life가 **수십만 bonds에서 >1 million bonds**까지 달라진다고 기술; 한 자동 cleaning 사례는 **0.8 M → 7 M bonds**. [9](https://ewh.ieee.org/r10/malaysia/cpmt/IEMT2014/Technical%20Paper/oral%20paper/IEMT2014-P044.pdf) | application/endurance study, population distribution 아님 | **not found** |
| Heavy-wire bonding tool | tungsten-carbide tool은 약 **100k bonds**에서 EoL; 다른 tool은 **500k bonds**까지 큰 degradation 없이 진행된 단일 비교시험이 있음. [23](https://www.hunstig.net/pub/2016_Broekelmann_et_al._-_Wear_optimized_consumables_for_copper_wire_bonding.pdf) | comparative endurance test | **not found** |
| Probe card / probe pins | 반복 touchdown으로 debris와 oxide가 쌓여 contact resistance가 변함; 일부 문헌은 tens-to-hundreds-thousands cycles, 최신 정리에서는 10^5–10^6 touchdowns 범위를 논의. [24](https://www.sciencedirect.com/science/article/pii/S0026271406003015) [25](https://www.sciencedirect.com/science/article/pii/S0026271408000541) [10](https://www.mdpi.com/2674-0729/5/3/18) | contact endurance / review | **not found** |
| Test socket | 반복 insertion으로 oxidation, abrasion, compression 및 contact wear가 진행되고 contact resistance가 lifetime criterion이 됨; 2026 rubber-socket 연구는 **50,000-cycle** cyclic compression 시험을 수행. [26](https://patents.google.com/patent/US20230143660A1/en) [27](https://kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART003358439) | single-condition endurance | **not found** |

Focus ring에 대해 더 강하게 말할 수 있는 것은 **wear→process symptom의 물리적 연결**이다. Kushner 그룹의 plasma simulation/analysis는 focus-ring erosion과 dielectric property가 sheath voltage, ion flux, incidence-angle skew에 영향을 준다고 보였고, 별도의 wafer-edge etch 연구는 ring erosion 때문에 edge-profile tilt와 nonuniformity가 변한다는 것을 실험적으로 조사했다. 이것은 “ring wear가 edge symptom을 낸다”는 근거이지 “ring의 failure life가 Weibull(β=…)이다”라는 근거가 아니다. [28](https://www.osti.gov/pages/biblio/1980702) [29](https://pmc.ncbi.nlm.nih.gov/articles/PMC9699281/)  
관련 논문: Kushner 연구진, “Erosion of focus rings in capacitively coupled plasma etching reactors,” *Journal of Vacuum Science & Technology A* 39 (2021), https://doi.org/10.1116/6.0001238 계열 공개본; “Characterization of an Etch Profile at a Wafer Edge in Capacitively Coupled Plasma,” *Nanomaterials* 12, 3963 (2022), https://doi.org/10.3390/nano12223963.

CMP는 공개 정량자료가 더 낫다. Son & Lee의 200-mm SiO₂ CMP 실험에서 conventional conditioner 조건은 pad cut rate가 43.4 μm/h였고, MRR가 16 h 동안 401.3→221.0 nm/min으로 약 44.9% 감소했으며 12 h 이후 감소가 급격해졌다. 개선된 conditioning에서는 pad cut rate가 22.2 μm/h, MRR가 387.7→359.0 nm/min으로 약 7.4% 감소했고 WIWNU는 20 h까지 약 3% 이내를 유지했다. 하지만 이것도 두 population의 lifetime distribution이 아니라 **한 equipment/recipe에서의 controlled marathon test**다. [11](https://www.mdpi.com/2076-3417/11/8/3521)  
Son & Lee (2021), *Applied Sciences* 11:3521, https://doi.org/10.3390/app11083521.

Capillary 쪽은 수명범위 자체가 process-dependent임이 명시적으로 보고되어 있다. IEMT 2014 연구는 tool life를 “bond quality가 unacceptable해지기 전 최대 bond count”로 정의하고 재료와 bonding condition에 따라 몇십만에서 100만 bonds 이상까지 변한다고 기술한다. 그 논문의 800k→7M bonds 사례는 cleaning intervention의 효과이지 모집단 분포나 baseline Weibull scale이 아니다. [9](https://ewh.ieee.org/r10/malaysia/cpmt/IEMT2014/Technical%20Paper/oral%20paper/IEMT2014-P044.pdf)

Probe/test socket에서도 마찬가지다. 반복 접촉이 tip wear, oxide/debris accumulation, contact resistance instability를 만든다는 근거는 강하지만, 제조 fab에서 socket별 실제 retirement time을 수천 개 추적한 공개 lifetime distribution은 **not found**다. 따라서 TAKT에서 probe/socket 소모품의 latent life variance를 만들려면 공개자료는 symptom model calibration에 쓰고 lifetime-distribution 파라미터는 내부/고객 fleet data로 식별하는 것이 타당하다. [24](https://www.sciencedirect.com/science/article/pii/S0026271406003015) [30](https://www.sciencedirect.com/science/article/abs/pii/S0026271408000541)

## 어떤 센서 증상이 소모품 마모를 나타내는가

### Etch focus/edge ring

**확립된 process symptom:** focus-ring erosion은 wafer-edge sheath geometry를 바꾸고 ion angular distribution 및 edge etch profile을 변화시킬 수 있다. 따라서 edge/center etch-rate ratio, edge CD/profile tilt, near-edge uniformity와 같은 공간적 residual은 ring wear의 좋은 health indicator 후보다. [28](https://www.osti.gov/pages/biblio/1980702) [29](https://pmc.ncbi.nlm.nih.gov/articles/PMC9699281/)

**하지만 causal identification은 별개다.** 동일한 edge-profile drift는 RF matching, gas flow, chamber seasoning, wafer temperature 등 다른 원인에서도 발생할 수 있으므로 “edge profile drift가 보이면 ring이 원인”은 검증된 일대일 진단규칙이 아니다. 공개 연구는 ring geometry/erosion과 edge plasma/profile 사이의 causal mechanism을 지지하지만, production fault classifier의 sensitivity/specificity까지 보장하지 않는다. [31](https://pmc.ncbi.nlm.nih.gov/articles/PMC8199536/) [32](https://xplorestaging.ieee.org/document/10643189/)

Plasma etch VM은 꽤 성숙한 편이다. plasma-impedance measurement로 electron density와 etch rate를 실시간 추정해 control에 사용한 연구가 있으며, 실제 industrial etch chamber data에서 windowed Gaussian-process VM이 여러 maintenance event와 수천 wafer에 걸쳐 etch-rate 추정을 수행한 연구도 있다. 또 plasma-information 기반 VM으로 etch depth, bowing CD, edge-center CD를 예측한 실험도 있다. 이것은 **process outcome virtual metrology의 검증**이지 focus-ring RUL의 검증은 아니다. [33](https://www.sciencedirect.com/science/article/abs/pii/S0959152412000157) [34](https://mural.maynoothuniversity.ie/id/eprint/3560/) [31](https://pmc.ncbi.nlm.nih.gov/articles/PMC8199536/)  
Ringwood 연구진, *IEEE Transactions on Semiconductor Manufacturing* 25(1), 2012; 관련 공개본은 Maynooth University repository에 있다. Plasma-information VM 연구는 2021 공개논문으로 확인된다.

### CMP pad와 conditioner

Pad glazing/asperity loss와 conditioner wear는 MRR decay, WIWNU 변화, pad thickness/profile, friction/contact 특성에 나타난다. Son & Lee 실험은 pad wear가 심해질수록 MRR가 급격히 감소하고 WIWNU가 증가하는 데이터를 제공하며, conditioner literature는 active diamond의 wear가 pad cut-rate 저하와 연결됨을 보여준다. 따라서 TAKT에서는 pad health indicator로 MRR residual, WIWNU, pad-thickness profile, friction/torque/temperature 및 conditioning history를 묶는 것이 문헌과 일치한다. [11](https://www.mdpi.com/2076-3417/11/8/3521) [19](https://www.cambridge.org/core/journals/mrs-online-proceedings-library-archive/article/abs/cmp-active-diamond-characterization-and-conditioner-wear/C8A545B8D686A177B24E0DD0C070F283) [20](https://www.sciencedirect.com/science/article/pii/S0043164817303149)

CMP virtual metrology의 목표변수로 **average MRR**는 널리 연구되어 있다. Gaussian-process 기반 VM, JIT-reference/particle-filter 기반 adaptive VM, 그리고 최근 physics-augmented VM이 CMP MRR를 동적으로 예측하며 uncertainty나 data drift까지 다룬다. 하지만 이들 논문이 “pad의 남은 수명”을 직접 검증했다고 볼 수는 없다. AMS에서는 VM residual—예를 들어 \(\widehat{MRR}_{healthy}-MRR_{observed}\)—을 pad/conditioner belief update의 observation feature로 쓰고, 별도 RUL calibration을 해야 한다. [35](https://www.sciencedirect.com/science/article/pii/S016636151931108X) [36](https://www.sciencedirect.com/science/article/pii/S0263224120308757) [37](https://www.sciencedirect.com/science/article/pii/S2213846325002093)

### Dicing blade

Dicing blade wear와 edge chipping은 실험적으로 연결된다. 일본기계학회 논문은 dicing force가 증가할수록 wafer chipping과 blade wear rate가 모두 증가한다고 보고했고, 최신 SiC dicing 실험은 cut depth/load가 증가하면 spindle current가 증가하고 top-side chipping도 커지는 것을 관찰했다. 따라서 spindle current, force, vibration, chipping width/area, kerf/sidewall roughness는 blade-health signal 후보로 근거가 있다. [22](https://www.jstage.jst.go.jp/article/kikaic1979/65/630/65_630_801/_article/-char/en) [38](https://pmc.ncbi.nlm.nih.gov/articles/PMC12943408/)

다만 “chipping size가 blade wear를 독립적으로 식별한다”는 것은 과도한 해석이다. chipping은 feed, blade grit, spindle speed, wafer material, tape support, coolant 등의 영향을 함께 받는다. 2026년 blade-damage 진단 연구는 vibration time/frequency features로 blade state를 분류하지만 한 saw, 한 sensor location 등의 제한을 스스로 인정한다. 따라서 TAKT에서는 dicing 품질 residual을 단독 cause label이 아니라 multivariate likelihood로 써야 한다. [39](https://www.sciencedirect.com/science/article/pii/S0263224126029143)

### Bonding capillary

Capillary tip buildup과 wear는 stitch/wedge bond quality를 악화시키며, IEMT 연구에서는 touchdown 증가에 따라 wedge pull이 저하되고 capillary face의 buildup이 증가한다고 보고한다. 다른 heavy-wire 연구에서도 tool EoL 부근에서 shear value, tool touchdown, bond-foot geometry 및 machine monitoring signal이 변했다. 따라서 bond shear/pull, NSOP/NSOL assist rate, ultrasonic generator electrical signature, impact/contact-force signal은 capillary health features로 문헌 근거가 있다. [9](https://ewh.ieee.org/r10/malaysia/cpmt/IEMT2014/Technical%20Paper/oral%20paper/IEMT2014-P044.pdf) [23](https://www.hunstig.net/pub/2016_Broekelmann_et_al._-_Wear_optimized_consumables_for_copper_wire_bonding.pdf) [40](https://www.sciencedirect.com/science/article/pii/S0888327010003158) [41](https://www.sciencedirect.com/science/article/pii/S0967066107001529)

여기서도 bond shear 저하가 곧 capillary wear의 고유 signature는 아니다. force, ultrasonic power, time, pad metallurgy, temperature가 bond strength를 함께 결정한다. 따라서 AMS의 fishbone/probability tree가 이들 competing cause를 조건부로 분리해야 한다. [41](https://www.sciencedirect.com/science/article/pii/S0967066107001529) [42](https://pure.seoultech.ac.kr/en/publications/enhancement-of-cu-wire-bondability-by-increasing-the-surface-roug/)

### Probe card와 test socket

Probe/testing contacts에서는 **contact resistance와 contact force**가 가장 직접적인 health signals다. 반복 touchdown은 probe tip의 Al debris/oxide accumulation과 wear를 일으켜 contact resistance의 magnitude와 stability를 변화시킨다. Package-test pogo pins에서도 tip wear와 oxide가 failure mechanism으로 보고됐다. 따라서 contact-resistance mean/variance, intermittent-open rate, required overdrive/force, site-to-site resistance spread가 적합한 health features다. [24](https://www.sciencedirect.com/science/article/pii/S0026271406003015) [30](https://www.sciencedirect.com/science/article/abs/pii/S0026271408000541)

이 신호는 다른 소모품보다 상태와 물리적으로 가깝기 때문에 CBM 적용성이 상대적으로 높지만, DUT pad contamination과 alignment/planarity도 같은 신호를 만들 수 있다. 그러므로 resistance drift 자체는 degradation indicator로는 강하지만, socket/probe causal attribution에는 별도 evidence가 필요하다. [43](https://www.tek.com/en/documents/whitepaper/probe-card-tutorial) [44](https://www.tek.com/ko/documents/whitepaper/probe-card-tutorial)

## Scheduled maintenance와 이미 승인된 작업의 처리

Opportunistic-maintenance 문헌의 핵심은 “지금 고칠지”가 오직 condition만의 함수가 아니라 **다음 planned opportunity까지 남은 시간과 setup/downtime cost**의 함수라는 것이다. scheduled opportunity에서 preventive replacement 비용이 더 낮다면, 동일한 degradation level에서도 PM 직전에는 교체를 기다리고, PM 직후에는 더 높은 risk까지 기다리거나 반대로 다음 PM까지 너무 길면 즉시 교체하는 time-dependent control limit이 최적이 될 수 있다. 이 구조는 semi-Markov/MDP 연구에서 직접 도출되어 있다. [5](https://link.springer.com/article/10.1007/s11134-019-09627-w) [7](https://research.tue.nl/p/en/research-outputs/condition-based-maintenance-at-both-scheduled-and-unscheduled-opp)

이를 간단히 쓰면 현재 belief \(b\), 다음 PM까지 시간 \(d\)에 대해

\[
a^*(b,d)
=
\arg\min_{a\in
\{\text{wait, replace now, replace at PM}\}}
Q(b,d,a).
\]

실무적으로는 “PM까지 기다리는 기대비용”과 “지금 교체하는 비용”을 비교하면 된다. 예를 들어

\[
EC_{\text{wait}}
=
P(T_f<d\mid \mathcal Y_t)\,C_F
+
E[C_Q\mid \mathcal Y_t,d]
+
C_{P,\mathrm{sched}}\,
P(T_f\ge d\mid\mathcal Y_t),
\]

\[
EC_{\text{now}}
=
C_{P,\mathrm{now}}+C_{\mathrm{setup,now}}.
\]

여기서 \(C_Q\)는 PM 전까지 발생할 quality/yield loss다. \(EC_{\text{now}}<EC_{\text{wait}}\)이면 즉시교체, 반대면 scheduled replacement가 합리적이다. 이 비용구조와 “scheduled opportunity가 더 싼 maintenance opportunity”라는 발상은 established literature와 일치하지만, 정확한 TAKT 비용식 자체는 **권장 모델**이지 업계표준 식은 아니다. [7](https://research.tue.nl/p/en/research-outputs/condition-based-maintenance-at-both-scheduled-and-unscheduled-opp) [45](https://www.sciencedirect.com/science/article/abs/pii/S0951832016306202)

TAKT의 “이미 maintenance order가 승인되어 lever가 없다”는 문제에는 scoring을 네 개로 나누는 것이 적합하다. **이 네 항목을 함께 쓰는 반도체 업계 표준 scoring scheme은 not found**이므로 아래는 명시적으로 권장안이다.

\[
\text{Diagnosis correctness}
=
I(\hat c=c_{\text{true}})
\]

\[
\text{Incremental action value}
=
J(\pi_{\text{existing}})
-
J(\pi_{\text{existing}}+\hat a)
\]

\[
\text{Physical clearance}
=
I(\text{fault state removed})
\]

\[
\text{Economic outcome}
=
J(\pi_{\text{existing}})-J(\pi_{\text{executed}})
\]

여기서 \(\pi_{\text{existing}}\)은 이미 승인된 maintenance schedule이다. 이 구분은 maintenance-opportunity literature의 “action의 경제적 가치는 기존 scheduled opportunity와의 비교에서 평가해야 한다”는 원칙과 일관된다. 따라서 AMS가 true cause를 맞혔지만 이미 같은 교체작업이 승인되어 있다면 **diagnosis는 credit**, **incremental lever value는 0**, 이후 실제 실행되면 **physical clearance는 별도 credit**, 그리고 baseline schedule 대비 손익으로 **economic outcome을 별도 평가**하는 것이 TAKT에는 가장 해석 가능하다. 이 scoring 자체는 제안이며 established standard가 아니다. [5](https://link.springer.com/article/10.1007/s11134-019-09627-w) [6](https://ideas.repec.org/a/eee/proeco/v193y2017icp365-380.html)

이 구분은 현재 내부 결과와도 잘 맞는다. 이미 승인된 작업이 있는 소모품 사건을 “추천 가능한 lever가 없었다”는 이유로 diagnosis failure로 처리하면 root-cause layer와 action layer를 뒤섞게 된다. 반대로 maintenance가 어차피 예정돼 있었다면 해당 추천이 “문제를 해결했다”고 경제적 credit을 전부 받는 것도 counterfactual baseline을 무시한다. 이 부분은 TAKT 설계 권고이며 공개 표준은 **not found**다.

## 경제성과 TAKT에 권장하는 정책군

교체의 경제문제는 “남은 물리적 수명을 최대한 쓰는 것”이 아니라 **조기교체 비용과 failure/quality-loss 비용의 기대값을 최소화하는 것**이다. Age replacement는 \(C_P\)와 \(C_F\)의 균형을 직접 최적화하고, condition-based models는 degradation threshold와 inspection schedule을 함께 최적화하며, opportunistic models는 setup/downtime saving을 추가한다. [1](https://pubsonline.informs.org/doi/10.1287/opre.8.1.90) [46](https://www.sciencedirect.com/science/article/pii/S095183200100148X) [6](https://ideas.repec.org/a/eee/proeco/v193y2017icp365-380.html)

TAKT에서 가장 실용적인 one-step rule은 posterior failure probability 또는 RUL quantile에 cost threshold를 거는 것이다. 예를 들어 다음 decision horizon \(H\) 내 failure 확률을

\[
p_H=P(T_f\le t+H\mid\mathcal Y_t)
\]

라고 하면,

\[
\text{Replace now if}\quad
p_H C_F
+
E[C_Q(H)\mid \mathcal Y_t]
>
C_P^{\mathrm{eff}},
\]

로 둘 수 있다. scheduled PM이 있으면

\[
C_P^{\mathrm{eff}}
=
C_{P,\mathrm{part}}
+
C_{\mathrm{incremental\ downtime}},
\]

이고 이미 PM order가 있어 incremental downtime이 거의 없다면 threshold가 낮아져 opportunistic replacement가 더 매력적이다. 이 형태의 정확한 inequality는 TAKT용 **권장 decision rule**이지만, 기대비용 최소화와 opportunity-specific cost를 쓰는 원리는 확립된 maintenance-optimization 문헌에 기반한다. [5](https://link.springer.com/article/10.1007/s11134-019-09627-w) [7](https://research.tue.nl/p/en/research-outputs/condition-based-maintenance-at-both-scheduled-and-unscheduled-opp)

RUL을 직접 쓰려면 deterministic point estimate보다 uncertainty-aware criterion이 낫다. 예를 들어

\[
P(R_t<d_{\text{PM}}\mid \mathcal Y_t)>\alpha
\]

이면 PM 전 failure 위험이 높다고 판단하고 즉시교체를 검토하며, 그렇지 않으면 기존 PM에 묶는다. 또는 lower RUL quantile

\[
q_{\alpha}(R_t)<d_{\text{PM}}
\]

를 intervention criterion으로 쓸 수 있다. RUL distribution과 confidence interval을 의사결정에 쓰는 것은 prognostics 문헌과 부합하며, exact \(\alpha\)는 failure/yield cost에서 calibration해야 한다. [16](https://www.sciencedirect.com/science/article/pii/S0951832015003683) [17](https://www.sciencedirect.com/science/article/pii/S095915241630138X)

AMS 구조에는 다음 정책가족이 가장 자연스럽다. **usage counter는 prior**, information-interval/PCA/ranking/fishbone 결과는 observation likelihood를 구성하고, probability tree는 \(P(\text{consumable}=c,\,X_t=x\mid \text{signals})\)를 생성하며, optimal-management path는 즉시교체·추가검사·다음 PM에 묶기·계속운전을 비용최소화한다. 이 방식은 “top 5 station” 같은 hard-coded 후보를 쓰지 않고 analysis 자체가 equipment와 lever를 생성해야 한다는 프로젝트 원칙과도 일치한다.

특히 79초 what-if 때문에 한 candidate밖에 못 평가하는 현재 구조에서는 exhaustive action search보다 **belief ranking 후 analytic pre-screening**이 효과적이다. 예를 들어 expensive simulation 전에

\[
EVSI(a)
\approx
\text{expected avoided failure/quality cost}
-
\text{incremental maintenance cost}
\]

또는 위 \(EC_{\text{wait}}-EC_{\text{now}}\)을 계산해 음수/거의 0인 lever를 제거하고, simulation은 상위 posterior-action 하나 또는 아주 소수에만 쓴다. 이 정확한 TAKT 계산방식은 연구에서 직접 나온 표준은 아니지만, POMDP/CBM이 expensive action evaluation을 belief와 cost-to-go로 압축한다는 이론적 방향과 일치한다. [4](https://www.sciencedirect.com/science/article/pii/S2405896322011831) [13](https://www.sciencedirect.com/science/article/pii/S0377221723003867)

마지막으로 **VM prediction accuracy와 RUL validation을 반드시 분리**해야 한다. etch-rate VM이 RMSE가 낮다고 focus-ring RUL model이 검증된 것은 아니고, CMP MRR VM이 drift를 잘 추적한다고 pad의 remaining life calibration이 검증된 것도 아니다. 실제 RUL system이라면 최소한 consumable identity별 start/end timestamps, censored removals, removal reason, usage exposure, process recipe, observed symptoms, intervention history를 축적하고, calibration·Brier/log score 또는 coverage를 RUL horizon별로 평가해야 한다. 공개 반도체 literature에서 소모품별 대규모 field-RUL validation benchmark는 **not found**다. [15](https://www.iso.org/standard/88029.html?browse=ics) [34](https://mural.maynoothuniversity.ie/id/eprint/3560/) [35](https://www.sciencedirect.com/science/article/pii/S016636151931108X)

## TAKT에 대한 최종 권고

| 우리 경우의 권고 | 뒷받침 근거 |
|---|---|
| 고정 usage limit을 폐기하지 말고 **age/usage policy를 baseline prior·safety cap**으로 유지 | Barlow & Hunter (1960), age-replacement renewal-cost model. [1](https://pubsonline.informs.org/doi/10.1287/opre.8.1.90) |
| 핵심 정책은 **usage + symptom belief의 POMDP/CBM**으로 전환 | Ohnishi et al. (1986); imperfect-monitoring POMDP maintenance. [3](https://www.sciencedirect.com/science/article/abs/pii/S0377221786800145) [4](https://www.sciencedirect.com/science/article/pii/S2405896322011831) |
| 소모품별 health index에는 process-specific symptom을 사용: ring→edge etch/profile, pad→MRR/WIWNU, blade→chipping/force/current, capillary→shear/pull/assist, socket→contact resistance | Etch-ring, CMP, dicing, bonding, probe/contact 실험문헌. [29](https://pmc.ncbi.nlm.nih.gov/articles/PMC9699281/) [11](https://www.mdpi.com/2076-3417/11/8/3521) [22](https://www.jstage.jst.go.jp/article/kikaic1979/65/630/65_630_801/_article/-char/en) [9](https://ewh.ieee.org/r10/malaysia/cpmt/IEMT2014/Technical%20Paper/oral%20paper/IEMT2014-P044.pdf) [24](https://www.sciencedirect.com/science/article/pii/S0026271406003015) |
| VM output을 곧바로 “원인”이나 “RUL”로 간주하지 말고 **observation likelihood**로 사용 | Etch/CMP VM은 process output 예측을 검증했지 consumable RUL을 검증한 것이 아님. [34](https://mural.maynoothuniversity.ie/id/eprint/3560/) [35](https://www.sciencedirect.com/science/article/pii/S016636151931108X) |
| 다음 PM까지 시간에 따라 replacement threshold를 바꾸는 **opportunistic control-limit policy** 채택 | Scheduled/unscheduled opportunity에서 time-dependent threshold가 최적이 될 수 있음. [5](https://link.springer.com/article/10.1007/s11134-019-09627-w) [7](https://research.tue.nl/p/en/research-outputs/condition-based-maintenance-at-both-scheduled-and-unscheduled-opp) |
| 승인된 maintenance order가 있으면 **진단 정답 / incremental action value / physical clearance / 경제성과**를 분리해 채점 | Opportunity-maintenance 경제논리에는 부합하나 이 4분할 scoring 자체는 **제안**, 직접적인 표준은 **not found**. [5](https://link.springer.com/article/10.1007/s11134-019-09627-w) [6](https://ideas.repec.org/a/eee/proeco/v193y2017icp365-380.html) |
| 공개 life 숫자는 Weibull 파라미터로 사용하지 말고 **nominal/endurance/wear data**로만 사용; 실제 \(\beta,\eta\)는 fab별 censored fleet data로 추정 | 공개 자료에서 focus ring·CMP pad·blade·capillary·probe/socket의 population life distribution은 **not found**; 공개자료는 500 h, 16–20 h, 10^5–10^6 cycles 등의 단일/권고값이 중심. [8](https://swb.skku.edu/_res/pnpl/etc/2017-6.pdf) [11](https://www.mdpi.com/2076-3417/11/8/3521) [9](https://ewh.ieee.org/r10/malaysia/cpmt/IEMT2014/Technical%20Paper/oral%20paper/IEMT2014-P044.pdf) [10](https://www.mdpi.com/2674-0729/5/3/18) |
| expensive what-if 전에 posterior risk와 expected incremental cost로 후보를 선별하고 simulation은 소수 action에 집중 | POMDP/CBM은 belief와 cost-to-go 기반 sequential decision을 최적화함. [4](https://www.sciencedirect.com/science/article/pii/S2405896322011831) [13](https://www.sciencedirect.com/science/article/pii/S0377221723003867) |

## 출처 (전체 URL)

1. Optimum Preventive Maintenance Policies — https://pubsonline.informs.org/doi/10.1287/opre.8.1.90
2. Delay Time Models of Industrial Inspection Maintenance Problems — https://www.tandfonline.com/doi/abs/10.1057/jors.1984.80
3. An optimal inspection and replacement policy under incomplete state information — https://www.sciencedirect.com/science/article/abs/pii/S0377221786800145
4. Maintenance Planning under Imperfect Monitoring: an Efficient POMDP Model Using Interpolated Value Function — https://www.sciencedirect.com/science/article/pii/S2405896322011831
5. Condition-based maintenance policies under imperfect maintenance at scheduled and unscheduled opportunities — https://link.springer.com/article/10.1007/s11134-019-09627-w
6. A condition-based maintenance model for a single component in a system with scheduled and unscheduled downs — https://ideas.repec.org/a/eee/proeco/v193y2017icp365-380.html
7. Condition-based maintenance at both scheduled and unscheduled opportunities — https://research.tue.nl/p/en/research-outputs/condition-based-maintenance-at-both-scheduled-and-unscheduled-opp
8. 05_09NNL01-2296.dvi (Effect of Structure and Material Variation of Focus Ring for Enhanced Etch Resistance) — https://swb.skku.edu/_res/pnpl/etc/2017-6.pdf
9. Next Level of Productivity through Capillary Life Extension with Automatic Capillary Cleaning — https://ewh.ieee.org/r10/malaysia/cpmt/IEMT2014/Technical%20Paper/oral%20paper/IEMT2014-P044.pdf
10. Probe Card Technologies in Advanced Semiconductor Testing for Wide Band Gap Devices — https://www.mdpi.com/2674-0729/5/3/18
11. Contact-Area-Changeable CMP Conditioning for Enhancing Pad Lifetime — https://www.mdpi.com/2076-3417/11/8/3521
12. Maintenance policies for systems with condition monitoring and obvious failures — https://www.tandfonline.com/doi/full/10.1080/074081791009059
13. Partially observable Markov decision process-based optimal maintenance planning with time-dependent observations — https://www.sciencedirect.com/science/article/pii/S0377221723003867
14. Selecting test sensitivity and specificity parameters to optimally maintain a degrading system — https://journals.sagepub.com/doi/10.1177/1748007810395667
15. ISO 13381-1:2025 - Condition monitoring and diagnostics of machine systems — Prognostics — Part 1: General guidelines and requirements — https://www.iso.org/standard/88029.html?browse=ics
16. Remaining useful lifetime estimation and noisy gamma deterioration process — https://www.sciencedirect.com/science/article/pii/S0951832015003683
17. Fault prognosis for batch production based on percentile measure and gamma process: Application to semiconductor manufacturing — https://www.sciencedirect.com/science/article/pii/S095915241630138X
18. Erosion of focus rings in capacitively coupled plasma etching reactors (University of Michigan PDF) — https://cpseg.eecs.umich.edu/pub/articles/JVSTA_39_063002_2021.pdf
19. CMP Active Diamond Characterization and Conditioner Wear — https://www.cambridge.org/core/journals/mrs-online-proceedings-library-archive/article/abs/cmp-active-diamond-characterization-and-conditioner-wear/C8A545B8D686A177B24E0DD0C070F283
20. Investigation of the pad-conditioning performance deterioration in the chemical mechanical polishing process — https://www.sciencedirect.com/science/article/pii/S0043164817303149
21. M.Y. Tsai et al. / Diamond & Related Materials 23 (2012) 144–149 — 148 — https://ptacts.uspto.gov/ptacts/public-informations/petitions/1555299/download-documents?artifactId=WuKELbONd_6gALcgUj31jdqtzl3mt1pfN01ijJKB_klRUkxIOSBGpxM
22. Blade Wear and Wafer Chipping in Dicing Processes — https://www.jstage.jst.go.jp/article/kikaic1979/65/630/65_630_801/_article/-char/en
23. Wear optimized consumables for copper wire bonding (Proceedings of CIPS) — https://www.hunstig.net/pub/2016_Broekelmann_et_al._-_Wear_optimized_consumables_for_copper_wire_bonding.pdf
24. Measurement and analysis of contact resistance in wafer probe testing — https://www.sciencedirect.com/science/article/pii/S0026271406003015
25. Failure analysis of contact probe pins for SnPb and Sn applications — https://www.sciencedirect.com/science/article/pii/S0026271408000541
26. Test socket for semiconductor integrated circuits — https://patents.google.com/patent/US20230143660A1/en
27. A Comparative Study on Performance Characteristics of Rubber Sockets with Same Diameter and Reduced Diameter Structure — https://kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART003358439
28. Erosion of focus rings in capacitively coupled plasma etching reactors (OSTI) — https://www.osti.gov/pages/biblio/1980702
29. Characterization of an Etch Profile at a Wafer Edge in Capacitively Coupled Plasma — https://pmc.ncbi.nlm.nih.gov/articles/PMC9699281/
30. Failure analysis of contact probe pins for SnPb and Sn applications (abstract) — https://www.sciencedirect.com/science/article/abs/pii/S0026271408000541
31. Development of Virtual Metrology Using Plasma Information Variables to Predict Si Etch Profile Processed by SF6/O2/Ar Capacitively Coupled Plasma — https://pmc.ncbi.nlm.nih.gov/articles/PMC8199536/
32. Application of Plasma Information-Based Virtual Metrology (PI-VM) for Etching in C₄F₈/Ar/O₂ Plasma — https://xplorestaging.ieee.org/document/10643189/
33. Real-time virtual metrology and control for plasma etch — https://www.sciencedirect.com/science/article/abs/pii/S0959152412000157
34. Global and Local Virtual Metrology Models for a Plasma Etch Process — https://mural.maynoothuniversity.ie/id/eprint/3560/
35. A virtual metrology method with prediction uncertainty based on Gaussian process for chemical mechanical planarization — https://www.sciencedirect.com/science/article/pii/S016636151931108X
36. Adaptive virtual metrology method based on Just-in-time reference and particle filter for semiconductor manufacturing — https://www.sciencedirect.com/science/article/pii/S0263224120308757
37. Augmented physics-based virtual metrology for chemical–mechanical planarization in semiconductor manufacturing — https://www.sciencedirect.com/science/article/pii/S2213846325002093
38. Processing Characteristics of Ultra-Precision Cutting of 4H-SiC Wafers by Dicing Blade — https://pmc.ncbi.nlm.nih.gov/articles/PMC12943408/
39. Fault diagnosis of wafer dicing blades based on bidirectional cross-attention in time-frequency domain — https://www.sciencedirect.com/science/article/pii/S0263224126029143
40. Wire bonding quality monitoring via refining process of electrical signal from ultrasonic generator — https://www.sciencedirect.com/science/article/pii/S0888327010003158
41. An impact force compensation algorithm based on a piezo force sensor for wire bonding processes — https://www.sciencedirect.com/science/article/pii/S0967066107001529
42. Enhancement of Cu wire bondability by increasing the surface roughness of capillary — https://pure.seoultech.ac.kr/en/publications/enhancement-of-cu-wire-bondability-by-increasing-the-surface-roug/
43. Probe Card Tutorial | Tektronix (English) — https://www.tek.com/en/documents/whitepaper/probe-card-tutorial
44. Probe Card Tutorial | Tektronix (한국어) — https://www.tek.com/ko/documents/whitepaper/probe-card-tutorial
45. A study of postponed replacement in a delay time model — https://www.sciencedirect.com/science/article/abs/pii/S0951832016306202
46. A condition-based maintenance policy for stochastically deteriorating systems — https://www.sciencedirect.com/science/article/pii/S095183200100148X
