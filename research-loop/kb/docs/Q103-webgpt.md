---
id: Q103-webgpt
question_id: Q103
domain: logistics
source: webgpt
title: 이중 공급처의 리드타임과 주문 분할
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 속도가 다른 공급처 정책 없음
---
# Q103 · 웹 GPT 딥리서치 원문

- 채팅: [https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a55be-23c4-83ee-91ee-710f80217aaf](https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a55be-23c4-83ee-91ee-710f80217aaf)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 단일 품목의 regular–expedited 공급 배분: 근거, 적용 한계, 검증 프로토콜

## 결론과 증거 수준

단일 품목에 대해 **저비용·장리드타임 regular 채널과 고비용·단리드타임 expedited 채널을 동시에 운영할 근거는 강하다.** 다만 그 근거는 크게 두 종류다. 첫째, 정기검토(single-stage, single-item) 재고모형에서 두 채널을 상태에 따라 함께 쓰면 단일조달보다 비용을 줄일 수 있다는 이론·수치결과가 있다. Veeraraghavan & Scheller-Wolf(2008, *Operations Research*, DOI `https://doi.org/10.1287/opre.1080.0552`)의 dual-index policy(DIP)는 고정된 서로 다른 리드타임과 백오더를 가정한 실험에서 대부분의 사례에서 동적계획 최적해의 약 1–2% 이내였고, 최선의 단일조달보다 최대 약 50% 낮은 비용을 보였다. 이 논문은 regular 및 expedited 양쪽에 용량제약도 허용한다. [1](#source-1) [2](#source-2) [3](#source-3)

둘째, **regular에는 비교적 안정적인 base 물량을 주고 expedited는 surge만 흡수**하게 하는 tailored base-surge(TBS)가 장리드타임 채널의 주문변동을 억제하면서 빠른 채널을 예외 처리에 쓰는 단순 정책으로 분석되어 왔다. Allon & Van Mieghem(2010, *Management Science* 56(1):110–124, DOI `https://doi.org/10.1287/mnsc.1090.1099`)은 이를 high-tech 기업의 China–Mexico 사례에서 동기화했고, Janakiraman, Seshadri & Sheopuri(2015, *Management Science* 61(7):1547–1561, DOI `https://doi.org/10.1287/mnsc.2014.1971`)는 regular 리드타임이 길어질수록 최적 TBS와 완전 최적정책 사이의 비용차가 크게 줄어드는 수치결과를 보였다. [4](#source-4) [5](#source-5)

여기서 **확립된 것**은 “주어진 모형 가정 아래 두 채널의 비용·리드타임 차이를 상태의존적으로 이용하는 정책이 효율적일 수 있다”는 점이다. **확립되지 않은 것**은 “자동차 inbound logistics에서도 regular/expedited의 최적 배분율이 75/25다” 같은 보편적 수치다. Allon–Van Mieghem의 약 75% slow-source 배분은 한 산업사례와 그 모형에서 나온 출발점이지 자동차 공급사의 보편적 경험법칙이 아니다. 또한 “두 공급업체”와 “한 공급업체의 normal/express 두 운송모드”는 재고수학상 비슷하게 표현할 수 있지만, 실제로는 용량상관, 장애상관, 계약비용과 품질리스크가 달라 **경험적으로 같은 문제라고 볼 근거는 없다.** [4](#source-4) [6](#source-6)

귀하의 시뮬레이션에는 TBS보다 **capacity-aware DIP 또는 그 시뮬레이션 최적화 변형을 1차 후보**로 두는 것이 더 직접적이다. 이유는 트럭·도크·공급용량이 실제 제약이고, 8.6일의 짧은 유한수평에서 매 의사결정마다 파이프라인 정보가 중요하기 때문이다. TBS는 해석성과 안정성이 좋으므로 비교용 단순 정책으로 남기는 편이 적절하다. 이 권고는 자동차에 대한 실증적 우월성 주장이 아니라, Veeraraghavan–Scheller-Wolf의 용량제약 모형과 귀하가 제공한 모델구조를 연결한 설계 판단이다. [1](#source-1) [4](#source-4)

## 의사결정의 운영 정의와 관측 단위

이 연구에서 “allocation”을 장기 계약비중 하나로 정의하기보다, **단일 품목 \(i\), 목적지 plant \(p\), 의사결정시점 \(t\)마다 새로 발주할 수량을 regular와 expedited 사이에 나누는 것**으로 정의하는 편이 문헌과 시뮬레이터 모두에 맞는다. 즉 결정변수는
\[
q^r_t\ge0,\qquad q^e_t\ge0,
\]
이고 총 신규 발주량은 \(q_t=q^r_t+q^e_t\), 사후적으로 측정하는 regular allocation은
\[
A_r=\frac{\sum_t q_t^r}{\sum_t(q_t^r+q_t^e)}
\]
이다. Allon–Van Mieghem이 “strategic allocation”이라 부른 것은 평균 주문률의 소스별 배분이며, TBS에서는 slow source가 일정률로 base demand를 받고 fast source가 동적으로 surge를 담당한다. [4](#source-4)

**관측 단위는 `(item, destination plant, decision epoch)`**로 두는 것이 안전하다. 30초 tick 자체를 매번 발주기회로 해석하면 문헌의 periodic review 한 기간을 30초로 잘못 대응시키게 된다. 문헌의 “period”는 주문결정을 할 수 있는 검토주기이므로, 귀하의 구현에서는 PO release, replenishment ranking, tour construction 또는 truck-dispatch 직전처럼 실제 행동이 가능한 이벤트를 decision epoch로 삼아야 한다. DIP의 원 논문도 각 period 시작 시 expedited를 먼저 결정하고 그다음 regular 주문을 결정한 뒤, 도착과 수요가 발생하는 명시적 event order를 사용한다. [1](#source-1) [7](#source-7)

결정시점에 허용할 정보는 **그 시점까지 실제로 관측된 것만**이어야 한다. 최소 상태는 현재 순재고 \(I_t\), 각 채널에 이미 발주된 파이프라인과 예상도착시점, 현재 backlog/미충족 필요량, regular·expedited의 사용 가능한 잔여용량, 이미 알려진 work-order release/due 정보, 현재 truck/dock 상태다. 미래 seed에서만 알 수 있는 실제 travel time, future demand shock, 미래 차량고장 등은 사용하면 안 된다. 주문 추적 정보의 가치 자체가 최근 연구대상이며, Song, Xiao & Zhang(2025, *Operations Research* 73(6):2867–2885, DOI `https://doi.org/10.1287/opre.2022.0401`)은 불확실한 lead time하에서 full order-tracking 정보를 이용하면 정책구조가 달라지고, backlogging과 lost sales 모두에서 추적정보가 성능가치를 갖는다고 보였다. [8](#source-8)

귀하의 plant stock이 receipt 이후 `(plant,item)` 한 숫자로 합쳐지고 물리 lot identity가 사라진다는 조건에서는 **“어느 supplier의 물량이 어느 work order를 채웠다”라는 사후 attribution을 물리적 사실로 취급해서는 안 된다.** source allocation의 관측대상은 PO/dispatch 시점의 발주량과 실제 source별 physical receipt이어야 하고, 소비 이후의 source별 귀속은 별도 bookkeeping 변수로만 기록해야 한다. 이 구분은 문헌의 주문채널 상태변수와도 일치한다. DIP는 outstanding orders를 채널별로 추적하지, 소비된 on-hand unit의 공급원 identity를 유지하지 않는다. [1](#source-1)

## 리드타임 차이·수요변동·expedited 용량을 다루는 표준 방법

가장 직접적인 기준은 Veeraraghavan & Scheller-Wolf의 **dual-index order-up-to policy**다. \(l_r>l_e\)를 regular와 expedited lead time, \(z_r,z_e\)를 두 order-up-to level이라 하면, expedited inventory position \(IP_t^e\)는 “현재 재고 + expedited horizon 안에 도착하는 파이프라인”, regular inventory position \(IP_t^r\)는 “현재 재고 + regular horizon 안의 전체 파이프라인”이다. 논문은 두 위치를 별도로 추적하고 먼저 expedited shortage를 채운 뒤 regular 위치를 더 높은 목표로 복원한다. 용량을 \(k^e,k^r\)라 두면 구현용 표현은
\[
q_t^e=\min\{k_t^e,[z_e-IP_t^e]^+\},
\]
\[
q_t^r=\min\{k_t^r,[z_r-(IP_t^r+q_t^e)]^+\},
\]
이며 \([x]^+=\max(x,0)\)이다. 원 논문의 정확한 event ordering에는 regular pipeline이 expedited information horizon으로 진입하면서 생기는 “overshoot” 항이 포함된다. [1](#source-1)

이 정책의 중요한 점은 **lead-time spread \(l_r-l_e\)**를 단순 평균리드타임 하나로 압축하지 않는다는 것이다. 빠른 주문은 짧은 horizon의 위험을, regular 주문은 더 긴 horizon의 위험을 본다. 수요변동은 각 horizon 동안의 demand distribution을 통해 target level과 shortage/holding trade-off에 들어가고, capacity는 \(k^e,k^r\)로 직접 절단된다. 원 논문은 stationary stochastic demand, fixed lead times, backorders, linear holding/penalty cost를 기본으로 하며 capacity-constrained 실험도 제시한다. 따라서 귀하의 line-stop 비용이나 “WO가 닫힐 때 한 번만 계산되는 지각비용”까지 이론적 최적성이 그대로 전이되는 것은 아니다. [1](#source-1) [2](#source-2) [3](#source-3)

단순한 비교대안은 **TBS**다. regular 주문량을 매 decision period 상수 \(\mu_r\)로 두고,
\[
q_t^r=\mu_r,
\qquad
q_t^e=[S-IP_t^e]^+
\]
처럼 expedited만 재고상태에 반응시킨다. Allon–Van Mieghem은 장기적으로 cheap source에 대부분의 base 물량을 주되 fast source capacity를 \(\sqrt{\lambda}\) 차수로 유지하는 heavy-traffic 근사를 도출했고, 예방적(preventive) regime에서 slow-source의 scaled slack에 대한 단순 근사
\[
\hat\mu_p=\sigma\sqrt{\frac{h}{2\Delta c}}
\]
를 제시했다. 여기서 \(\sigma\)는 통합된 수요·slow-source 변동성 규모, \(h\)는 단위 보유비용, \(\Delta c\)는 fast와 slow의 비용차다. 총 slow-source 배분의 근사는
\[
\mu_C^*\approx \lambda-\hat\mu_C^*\sqrt{\lambda}
\gtrsim
\lambda-\sigma\sqrt{\frac{h\lambda}{2\Delta c}}
\]
로 표현된다. 이 식은 큰 규모·Brownian 근사와 해당 비용구조 아래의 출발값이지 귀하의 8.6일 DES에 그대로 넣을 calibration formula는 아니다. [4](#source-4)

**실제 lead-time이 확률적**이라면 고정 \(l_r,l_e\) DIP만으로는 불충분하다. Song, Xiao, Zhang & Zipkin(2021, *Operations Research* 70(4):2421–2438, DOI `https://doi.org/10.1287/opre.2021.2124`)은 congestion/disruption 때문에 replenishment lead time이 stochastic인 multisource·expediting system을 다루며 real-time upstream supply information을 이용하는 정책군을 제시했다. Song, Xiao, Zhang & Zipkin(2017, *Operations Research* 65(2):379–395, DOI `https://doi.org/10.1287/opre.2016.1557`)도 normal source를 tandem queue로 모델링하여 endogenous stochastic lead time을 다뤘다. 따라서 귀하의 truck congestion, dock wait, driver-rest 제약 때문에 주문별 실제 lead time 분산이 크다면 **평균 리드타임만 fitting하기보다 outstanding shipment의 위치·잔여시간·queue state를 상태로 쓰는 simulation-optimized policy**가 문헌상 더 근접하다. [9](#source-9) [6](#source-6)

수요·lead-time variability가 모두 있는 단순 safety-stock식 하나로 이 문제를 해결하는 것은 근거가 약하다. Ramasesh(1991, *Engineering Costs and Production Economics* 21(1):59–68, DOI `https://doi.org/10.1016/0167-188X(91)90019-X`)는 stochastic lead time에서 split sourcing이 effective lead-time variability를 줄일 수 있음을 분석했고, Abginehchi & Zanjirani Farahani(2010, *Applied Mathematical Modelling* 34(5):1311–1328, DOI `https://doi.org/10.1016/j.apm.2009.08.021`)는 single-item multiple-supplier \(s,Q\) 모형에서 supplier lead times를 random variable로 두었다. 다만 이들은 귀하의 truck-level dispatch와 assembly synchronization을 직접 모델링한 것이 아니므로, lead-time spread를 추정하는 참고모형이지 automotive calibration 근거는 아니다. [10](#source-10) [11](#source-11) [12](#source-12) [13](#source-13)

## 보고된 수치와 전이 가능한 조건

Allon & Van Mieghem의 실제 동기 사례에서는 China plant의 order lead time이 Mexico보다 **5–10배 길었고**, 일부 제품의 월수요 coefficient of variation이 **최대 1.25**였다. practice-based validation에서 월수요는 **5,000–67,000 units**, 월수요 CV는 **0.05–1.25**였고, 그 데이터에 맞춘 TBS simulation에서 Brownian allocation prescription의 상대 allocation error는 최적 TBS 대비 **1.4% 미만**, square-root prescription은 **3.4–9.3%**였다. 또한 그 논문은 nearshore에 추가 운송리드타임을 넣은 시험에서 약 **1주 이하**의 nearshore transportation lead time 영역에서 근사가 견고했다고 보고했다. 이 수치는 무선통신부품 제조사 사례이며 자동차 JIT inbound의 공급리드타임·비용·서비스 수준으로 직접 이전해서는 안 된다. [4](#source-4)

동일 논문의 컨설팅 사례는 slow-source allocation **0%, 25%, 50%, 75%, 100%**를 시뮬레이션했고 두 대표 SKU에서 최소비용이 대략 75% slow-source 부근에 나타났다. 논문 자체도 이를 “starting point”로 설명하고 제품별 demand/supply 특성으로 조정해야 한다고 명시한다. 따라서 “75/25”는 **공통 실무 관행이라고 일반화할 근거는 없으며**, 귀하의 후보 grid에 50/75/90% 같은 base share를 넣을 동기는 되지만 사전 최적값으로 고정할 근거는 아니다. [4](#source-4)

Janakiraman, Seshadri & Sheopuri의 computational test bed에서는 emergency lead time을 0으로 놓았을 때 최적 TBS의 최적정책 대비 평균 cost gap이 regular lead time **2 periods에서 21%**, **7 periods에서 3.5%**로 감소했다. 이는 “slow와 fast의 lead-time 차이가 커질수록 TBS가 더 경쟁력 있을 수 있다”는 수치근거지만, 기간의 물리단위나 자동차 공급망 실적치가 아니라 모형상 period다. [5](#source-5)

Veeraraghavan & Scheller-Wolf의 base numerical case는 \(h=5\), \(c_r=100\), \(c_e=110\), backlog penalty \(p=495\), \(d\sim U[0,4]\), \(l_e=0\), \(l_r=2\)였다. 그 조건에서 DIP는 최적 DP 비용보다 모든 tested expediting costs에서 약 **3% 이내**, service-level sweep에서는 대체로 **1% 이내이고 최악 약 2%**였으며, 전체 실험군에서는 single sourcing 대비 절감이 **최대 약 50%**였다. 이 결과가 전이되려면 적어도 backordering이 허용되고, cost가 선형 holding/shortage/order 비용에 가깝고, source별 lead-time/capacity를 비교적 명확히 정의할 수 있어야 한다. 귀하의 all-components-required batch start와 line-stoppage ledger는 이 조건보다 강한 complementarity를 만들므로 숫자 자체는 transfer하지 않는 것이 맞다. [1](#source-1) [2](#source-2) [3](#source-3)

따라서 귀하의 보드에서 외부문헌에서 직접 가져와도 되는 것은 **방향과 정책형태**다. 즉 “cheap/slow를 base, fast/expensive를 shortage protection에 쓰라”, “lead-time horizon을 분리해 보라”, “expedited capacity를 명시적으로 제약하라”, “order tracking을 쓰라”는 전이가 합리적이다. 반면 **slow-source 배분율, target stock, expedite premium threshold의 숫자**는 보드의 자체 paired simulation에서 재추정해야 한다. [1](#source-1) [6](#source-6)

## 공개 검증용 timestamp 자료와 한계

**필요조건을 모두 만족하는 공개자료—단일 품목, source ID, order timestamp, supplier-promised timestamp, physical receipt timestamp, regular/expedited mode, expedited capacity와 비용—는 이번에 확인한 공개자료 중에서는 `not found`이다.** 따라서 실제 공개데이터로 “regular-versus-expedited allocation의 비용 우월성”을 완전히 재실행했다고 주장해서는 안 된다. 아래 자료들은 lead-time 분포와 promise reliability 검증에는 쓸 수 있지만 정책비용 검증에는 부족하다. [14](#source-14) [15](#source-15) [16](#source-16)

가장 깨끗한 timestamp proxy는 **Olist Brazilian E-Commerce Public Dataset**이다. 공식 Kaggle data card는 약 100,000개의 2016–2018 실제 상거래 주문, 복수 seller, anonymized commercial data, delivery-performance 정보를 제공하고 라이선스를 **CC BY-NC-SA 4.0**으로 명시한다. 공개 schema에는 `order_purchase_timestamp`, `order_estimated_delivery_date`, `order_delivered_customer_date`가 있으며 order-item의 `seller_id`와 연결할 수 있어 `(seller, order, promise, actual receipt)` 형태의 lead-time/reliability 연구가 가능하다. 공식 소스는 `https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce`이다. [15](#source-15) [16](#source-16) [17](#source-17) [18](#source-18)

그러나 Olist는 **supplier→factory inbound가 아니라 seller→consumer e-commerce fulfillment**다. `order_estimated_delivery_date`는 고객에게 제시된 예상 배송일이지 공급업체의 ASN/PO-confirmed due date가 아니며, `seller_id`는 source supplier의 proxy는 될 수 있어도 regular/expedited transport mode 또는 supplier capacity를 나타내지 않는다. 따라서 이 자료로 검증할 수 있는 것은 source별 lead-time empirical distribution, promise-error distribution, tail quantiles 같은 입력모형이며, 자동차 공급원 선택정책의 cost benefit은 아니다. Olist 공식 설명 자체가 seller들이 고객에게 직접 출하하고 고객 배송·예상배송일 성능을 분석할 수 있는 e-commerce dataset이라고 설명한다. [15](#source-15) [16](#source-16)

두 번째는 **BPI Challenge 2019**, Boudewijn van Dongen(2019), 4TU ResearchData/TU Eindhoven, DOI `https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1`이다. 이는 네덜란드계 다국적 coatings/paints 기업의 60개 안팎 subsidiary 구매프로세스에서 나온 real purchase-to-pay event log로, **76,349 purchase documents, 251,734 line items, 1,595,923 events, 42 activities**를 포함한다. 각 case에는 anonymized `Vendor`, source system, PO/item IDs가 있고 이벤트에는 `Create Purchase Order Item`, `Receive Order Confirmation`, `Record Goods Receipt`, `Change Delivery Date` 등이 있으므로 PO creation과 goods-receipt event timestamp를 source/vendor별로 연구할 수 있다. [14](#source-14) [19](#source-19) [20](#source-20)

BPI 2019의 한계는 더 중요하다. 한 PO item에 **여러 goods-receipt message**가 있을 수 있고, 물류서비스에는 수백 건의 receipt event도 가능하며, vendor/company IDs와 금액은 anonymized다. 또한 공개 데이터 설명에는 event `Change Delivery Date`와 `Receive Order Confirmation`은 있지만 **일관된 item-level “promised receipt timestamp” 필드의 의미와 원래 supplier promise 여부가 명시되어 있지 않다**. 따라서 해당 XES payload를 직접 schema-audit하기 전에는 promise timestamp가 있다고 간주하면 안 된다. primary catalog page에서 이 데이터셋의 구체적 Creative Commons license 문구는 이번 조사에서 **not found**였고, 공개 DOI와 데이터 접근 가능성은 확인된다. [21](#source-21) [22](#source-22) [14](#source-14)

따라서 공개자료의 가장 방어 가능한 용도는 **Olist로 source별 promise-error/lead-time distribution fitting**, **BPI 2019로 PO→goods-receipt event structure와 vendor heterogeneity sanity check**를 하는 것이다. 두 자료 모두 expedited mode/capacity가 직접 관측되지 않으므로, “fast source capacity”를 공개데이터에서 추정했다고 말하면 안 된다. [14](#source-14) [15](#source-15) [16](#source-16)

## 귀하의 보드에서의 재현 가능한 고정-fill-rate 비교

실험의 baseline은 먼저 단일-item **regular-only order-up-to**로 고정하는 것이 가장 해석하기 쉽다. 동일 item/location에서 \(q_t^e=0\)으로 두고 \(S_r\) 또는 reorder target만 훈련 seed에서 조정한다. 두 번째 baseline으로 현재 production policy가 이미 있다면 그것을 sealed baseline으로 유지한다. 후보정책은 capacity-aware DIP, 그리고 더 단순한 TBS다. DIP의 튜닝변수는 \((z_e,z_r)\)와 필요한 경우 expedite-capacity reservation \(k^e\); TBS의 튜닝변수는 regular base rate \(\mu_r\), emergency target \(S_e\), capacity limit \(k^e\)다. DIP와 TBS의 문헌상 정의는 각각 Veeraraghavan–Scheller-Wolf와 Allon–Van Mieghem에 직접 대응한다. [1](#source-1) [4](#source-4)

**quantity fill rate와 work-order OTIF는 별도로 보고해야 한다.** ASCM SCOR는 fill rate를 정해진 기간에 예정된 물량 중 실제로 충족된 물량의 비율로 정의하고, ASCM 설명은 fill rate가 volumetric service measure인 반면 cycle/service-type 지표는 stockout 발생빈도에 더 가깝다고 구분한다. 귀하의 평가에서는 single item의 수량서비스를
\[
FR_Q
=
\frac{\sum_{j\in\mathcal E} q_{j,\mathrm{served\ by\ required\ time}}}
{\sum_{j\in\mathcal E}q_j}
\]
로 별도 정의하되, 이것이 ASCM의 일반적 fill-rate 개념을 보드의 due-time 기준에 맞춰 operationalize한 **프로젝트 정의**임을 명시하는 것이 좋다. 반면 현재 OTIF는 due-inside-run work order 중 due까지 닫힌 order의 비율이므로 order-level all-or-nothing 지표다. [23](#source-23) [24](#source-24) [25](#source-25) [26](#source-26)

“cost per delivered unit”은 source-attribution에 의존하지 않도록 물리 흐름으로 계산해야 한다. single-item balance를 이용해 수평 내 실제 소비량을
\[
U_{\mathrm{cons}}
=
I_0+\sum_{t\le H}R_t-I_H
\]
로 두면 \(R_t\)는 해당 plant의 physical receipt, \(I_0,I_H\)는 시작·종료 stock이다. 그러면
\[
CPU=
\frac{C_H+C_{\mathrm{terminal}}}{U_{\mathrm{cons}}}
\]
로 비교할 수 있다. 이렇게 하면 lot identity가 사라진 뒤 “regular 물량이 어느 WO에 쓰였는가”라는 임의 attribution이 denominator에 들어가지 않는다. 단, \(FR_Q\)가 사전 정한 허용 band—예를 들어 baseline과 통계적으로 동등한 band—를 만족하는 정책끼리만 CPU를 비교해야 한다. 이 식은 귀하의 물질수지에서 바로 도출되는 프로젝트 지표이며 외부 경험값을 사용하지 않는다.

현재 ledger의 **open-at-horizon tardiness=0** 문제는 배분정책 비교를 뒤집을 수 있다. 이를 최소한으로 고치는 정확한 truncation은 WO \(j\)에 대해
\[
C^{late}_{j,H}
=
r_jq_j
\big[\min(C_j,H)-d_j\big]^+
\]
로 두되, \(C_j\)가 horizon 안에 없으면 \(\min(C_j,H)=H\)로 두는 것이다. 즉 늦은 WO가 horizon에서 아직 open이어도 \(d_j\) 이후 \(H\)까지 누적된 lateness는 부과한다. 이 방식은 “닫힌 순간에 과거 lateness를 한 번에 붙이는” 현재 회계와, 동일 horizon까지의 누적지각을 대수적으로 일치시켜 **완료한 정책만 더 큰 tardiness를 먹는 역전**을 제거한다. 다만 이것은 \(H\) 이후 future lateness를 평가하지 않으므로 최종 정책선택에는 별도의 terminal continuation이 필요하다.

가장 재현성이 높은 terminal 처리는 임의 salvage coefficient를 억지로 정하는 대신 **accounting tail**을 붙이는 것이다. \(H\)에서 신규 평가대상 demand와 신규 discretionary PO release를 중단하고, 이미 열린 work order와 이미 발주된 pipeline을 동일 물리규칙으로 drain해 모두 결산한다. 본 run의 service denominator에는 원래 \(H\)까지 due인 demand만 넣고, tail은 오직 backlog, pipeline, terminal inventory와 tardiness 비용을 결산하는 데 쓴다. 이렇게 하면 horizon 직전에 늦은 주문을 일부러 미완료로 남기는 정책이나 과도한 pipeline을 horizon 밖으로 밀어내는 정책의 이점이 줄어든다. 이는 귀하의 유한수평 구조에 대한 실험설계 권고이며, 문헌의 무한수평 steady-state cost와 직접 같은 통계량이라고 주장해서는 안 된다.

튜닝과 평가는 분리해야 한다. training seed set에서 각 정책의 \((z_e,z_r,k^e)\) 또는 \((\mu_r,S_e,k^e)\)를 **고정 \(FR_Q\) 목표**를 만족하는 영역에서 CPU 최소화하도록 선택하고, 그 후 전혀 사용하지 않은 held-out seed set에서 파라미터를 고정한 채 baseline과 paired comparison을 한다. 공통난수(common random numbers)는 두 정책에 같은 random input streams를 주는 비교기법이며, Glasserman & Yao(1992, *Management Science* 38(6):884–908, DOI `https://doi.org/10.1287/mnsc.38.6.884`)는 차이 추정량의 분산
\[
\operatorname{Var}(Y_A-Y_B)
=
\operatorname{Var}(Y_A)+\operatorname{Var}(Y_B)
-2\operatorname{Cov}(Y_A,Y_B)
\]
를 통해 positive covariance가 variance reduction을 주는 조건을 분석했다. 다만 Wright & Ramsay(1979)는 inventory simulation에서도 CRN이 항상 분산을 줄이는 것은 아니라고 보여 주므로, paired difference 자체의 empirical variance를 반드시 확인해야 한다. [27](#source-27) [28](#source-28) [29](#source-29) [30](#source-30)

held-out 판정량은 seed \(s\)별
\[
\Delta CPU_s=CPU^{candidate}_s-CPU^{baseline}_s,
\qquad
\Delta FR_s=FR^{candidate}_{Q,s}-FR^{baseline}_{Q,s}
\]
와 기존의 \(\Delta OTIF_s\), legal violations, blocked work orders를 함께 저장하면 된다. 핵심 추정치는 \(\overline{\Delta CPU}\)와 paired confidence interval이다. 동일 seed input을 쓰는 것이 실험적으로 공정한 비교라는 CRN의 장점은 있으나, globally coupled dispatch policy가 일찍 diverge하는 시스템에서는 event-to-event 완전 동기화를 기대해서는 안 된다. 그 경우에도 “seed pair”는 유지하되 random streams를 source별로 분리해 demand, travel, breakdown 등 같은 종류의 불확실성이 양 arm에서 같은 stream을 쓰게 하는 것이 좋다. L’Ecuyer et al.(2002, *Operations Research* 50(6):1073–1075, DOI `https://doi.org/10.1287/opre.50.6.1073.358`)은 독립 stream/substream 구조가 simulation synchronization과 independent replication에 쓰인다고 설명한다. [27](#source-27) [28](#source-28) [31](#source-31) [32](#source-32)

**제안한 방법을 무효화하는 결과**도 사전에 써 두는 것이 중요하다. 첫째, held-out에서 candidate가 baseline과 같은 \(FR_Q\) band를 유지하지 못하면 “낮은 CPU”는 서비스저하로 산 값이므로 무효다. 둘째, CPU 우위가 terminal correction/accounting tail을 넣으면 사라지거나 부호가 바뀌면 기존 우위는 horizon censoring artifact다. 셋째, expedite capacity를 현실적으로 제한하면 DIP/TBS 우위가 사라지면 “unconstrained fast source”에 의존한 결과다. 넷째, held-out seeds에서 평균 \(\Delta CPU<0\)가 재현되지 않거나 사전 judging contract의 OTIF·legal·blocked-work-order 조건을 통과하지 못하면 채택근거가 없다. 다섯째, lead-time distribution을 훈련기간 밖의 source 또는 board에 적용했을 때 calibration error가 크게 증가하면 외부전이 주장은 무효다. 이 무효화 기준은 문헌의 특정 숫자가 아니라 귀하의 pre-registered paired simulation 구조에서 직접 도출되는 검증규칙이다.

이번 조사에서는 public data만으로 regular/expedited 정책의 **비용 per delivered unit at a fixed fill rate를 완전히 실행한 비교는 `not found`**이다. Olist에는 정책별 procurement/expedite capacity·cost가 없고 BPI 2019에도 명확한 expedited mode/capacity가 없다. 따라서 위 절차는 **제안된 재현 프로토콜**이며, 공개데이터로 이미 실행·검증된 자동차 supplier-allocation experiment라고 표현해서는 안 된다. [14](#source-14) [15](#source-15) [16](#source-16)

## 귀하의 경우에 대한 권고 요약

| 권고 | supporting source |
|---|---|
| 단일 품목 정책의 1차 후보를 capacity-aware dual-index로 두고 TBS를 단순 benchmark로 둔다. | Veeraraghavan & Scheller-Wolf, 2008, *Operations Research*, `https://doi.org/10.1287/opre.1080.0552`; Allon & Van Mieghem, 2010, *Management Science*, `https://doi.org/10.1287/mnsc.1090.1099` [4](#source-4) [2](#source-2) [3](#source-3) |
| allocation은 `(item, plant, decision epoch)`의 \(q_t^r,q_t^e\)로 정의하고 physical receipt를 source별로 기록한다. | Veeraraghavan & Scheller-Wolf의 두 inventory-position/order-channel 정의. [1](#source-1) |
| lead time은 평균 하나가 아니라 regular/expedited horizon과 outstanding-order tracking으로 반영한다. | Song et al., 2021, `https://doi.org/10.1287/opre.2021.2124`; Song, Xiao & Zhang, 2025, `https://doi.org/10.1287/opre.2022.0401` [6](#source-6) [8](#source-8) |
| 외부문헌의 75/25 같은 allocation 숫자는 자동차 calibration으로 쓰지 말고 후보값으로만 쓴다. | Allon & Van Mieghem의 단일 practice case와 sensitivity 결과. [4](#source-4) |
| quantity fill rate와 WO-level OTIF를 분리하고 고정 fill rate에서 CPU를 비교한다. | ASCM SCOR fill-rate 정의 및 volumetric service-level 구분. [23](#source-23) [24](#source-24) [25](#source-25) [26](#source-26) |
| open-at-horizon WO에는 최소한 horizon까지 발생한 lateness를 부과하고 pipeline/backlog/inventory를 accounting tail로 결산한다. | 귀하가 제공한 ledger 구조에서의 직접적인 censoring 보정; 외부 자동차 calibration 값 사용 없음. |
| seed-paired held-out 평가를 유지하되 CRN의 실제 paired variance를 확인한다. | Glasserman & Yao, 1992, `https://doi.org/10.1287/mnsc.38.6.884`; Wright & Ramsay, 1979, `https://doi.org/10.1287/mnsc.25.7.649` [27](#source-27) [28](#source-28) [29](#source-29) [30](#source-30) |
| 공개자료는 Olist/BPI 2019를 lead-time·promise/receipt sanity check에만 쓰고 실제 automotive expedite calibration이라고 주장하지 않는다. | Olist official Kaggle dataset; van Dongen, BPI Challenge 2019, 4TU/TUe. [14](#source-14) [15](#source-15) [16](#source-16) |

## 출처 URL (원문 인용 링크)

1. <a id="source-1"></a><https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/1-Now-or-Later-Dual-Index.pdf>
2. <a id="source-2"></a><https://pubsonline.informs.org/doi/10.1287/opre.1080.0552>
3. <a id="source-3"></a><https://pubsonline.informs.org/doi/10.1287/opre.1080.0552?utm_source=chatgpt.com>
4. <a id="source-4"></a><https://faculty.wharton.upenn.edu/wp-content/uploads/2016/10/12-Allon-Global-Dual-Sourcing-Tailored-Based-Surge.pdf>
5. <a id="source-5"></a><https://pubsonline.informs.org/doi/10.1287/mnsc.2014.1971>
6. <a id="source-6"></a><https://pubsonline.informs.org/doi/10.1287/opre.2021.2124>
7. <a id="source-7"></a><https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/1-Now-or-Later-Dual-Index.pdf?utm_source=chatgpt.com>
8. <a id="source-8"></a><https://pubsonline.informs.org/doi/10.1287/opre.2022.0401>
9. <a id="source-9"></a><https://pubsonline.informs.org/doi/10.1287/opre.2016.1557>
10. <a id="source-10"></a><https://www.sciencedirect.com/science/article/pii/0167188X9190019X>
11. <a id="source-11"></a><https://www.sciencedirect.com/science/article/pii/0167188X9190019X?utm_source=chatgpt.com>
12. <a id="source-12"></a><https://www.sciencedirect.com/science/article/pii/S0307904X09002595>
13. <a id="source-13"></a><https://www.sciencedirect.com/science/article/pii/S0307904X09002595?utm_source=chatgpt.com>
14. <a id="source-14"></a><https://research.tue.nl/p/en/datasets/bpi-challenge-2019>
15. <a id="source-15"></a><https://www.kaggle.com/olistbr/brazilian-ecommerce>
16. <a id="source-16"></a><https://www.kaggle.com/olistbr/brazilian-ecommerce?utm_source=chatgpt.com>
17. <a id="source-17"></a><https://www.kaggle.com/olistbr/brazilian-ecommerce/home/>
18. <a id="source-18"></a><https://www.kaggle.com/olistbr/brazilian-ecommerce/home/?utm_source=chatgpt.com>
19. <a id="source-19"></a><https://www.tf-pm.org/competitions-awards/bpi-challenge/2019>
20. <a id="source-20"></a><https://www.tf-pm.org/competitions-awards/bpi-challenge/2019?utm_source=chatgpt.com>
21. <a id="source-21"></a><https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/>
22. <a id="source-22"></a><https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/?utm_source=chatgpt.com>
23. <a id="source-23"></a><https://scor.ascm.org/performance/reliability/RL.3.1>
24. <a id="source-24"></a><https://scor.ascm.org/performance/reliability/RL.3.1?utm_source=chatgpt.com>
25. <a id="source-25"></a><https://www.ascm.org/ascm-insights/safety-stock-a-contingency-plan-to-keep-supply-chains-flying-high/>
26. <a id="source-26"></a><https://www.ascm.org/ascm-insights/safety-stock-a-contingency-plan-to-keep-supply-chains-flying-high/?utm_source=chatgpt.com>
27. <a id="source-27"></a><https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf>
28. <a id="source-28"></a><https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf?utm_source=chatgpt.com>
29. <a id="source-29"></a><https://pubsonline.informs.org/doi/abs/10.1287/mnsc.25.7.649?journalCode=mnsc>
30. <a id="source-30"></a><https://pubsonline.informs.org/doi/abs/10.1287/mnsc.25.7.649?journalCode=mnsc&utm_source=chatgpt.com>
31. <a id="source-31"></a><https://pubsonline.informs.org/doi/10.1287/opre.50.6.1073.358>
32. <a id="source-32"></a><https://pubsonline.informs.org/doi/10.1287/opre.50.6.1073.358?utm_source=chatgpt.com>
