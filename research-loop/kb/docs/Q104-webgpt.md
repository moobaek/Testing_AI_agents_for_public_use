---
id: Q104-webgpt
question_id: Q104
domain: logistics
source: webgpt
title: 순회 검토와 연속 검토의 재고 기준
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 주기 검토 정책 선택지 없음
---
# Q104 · 웹 GPT 딥리서치 원문

- 채팅: [https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a55f2-84b0-83ee-abb8-3d9aa3a5b4f9](https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a55f2-84b0-83ee-abb8-3d9aa3a5b4f9)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 공급자가 주기적으로만 주문을 받는 경우의 재주문 규칙: 근거, 한계, 검증 설계

## 결론과 증거의 강도

가장 강한 문헌 근거는 **“주문 가능 시점이 이산적이면, 그 시점의 재고포지션(inventory position)을 기준으로 다음 주문 기회와 그 주문의 도착까지를 포함한 보호기간(protection period)을 커버한다”**는 원칙이다. 고전적 periodic-review 계열에서는 고정 간격 \(R\)과 조달 리드타임 \(L\)이 있을 때 보호기간이 \(R+L\)이 된다. 재고포지션은 보통 `on-hand + outstanding orders − backorders`로 정의되며, 주기적 검토에서는 연속검토보다 다음 주문 기회까지 기다려야 하므로 \(R+L\) 동안의 수요 불확실성을 보호해야 한다. 이 정의와 논리는 Hadley & Whitin(1963), Axsäter(2015), Silver, Pyke & Thomas(2017)의 표준 재고이론과 일치한다. [1](https://studylib.net/doc/27115851/inventory-control---pdfdrive--)[2](https://link.springer.com/book/10.1007/978-3-319-15729-0)[3](https://www.routledge.com/Inventory-and-Production-Management-in-Supply-Chains-Fourth-Edition/Silver-Pyke-Thomas/p/book/9781466558618?PageSpeed=noscript)  
URLs: https://books.google.com/books/about/Analysis_of_inventory_systems.html?id=TZk8AAAAIAAJ ; https://link.springer.com/book/10.1007/978-3-319-15729-0 ; https://www.routledge.com/Inventory-and-Production-Management-in-Supply-Chains-Fourth-Edition/Silver-Pyke-Thomas/p/book/9781466558618

다만 이것은 **단일품목 또는 특정 다단계 구조에 대한 분석적 근거**이지, 귀하의 자동차 inbound network에서 periodic reorder가 전역 최적이라는 증거는 아니다. 예를 들어 Zheng & Federgruen(1991, *Operations Research*)은 periodic/continuous review의 \((s,S)\) 최적정책 계산법을 제시하지만 단일 재고 시스템의 비용구조에 관한 결과이고, Huh & Janakiraman(2012, *Operations Research*)의 batch-ordering 최적성도 serial multiechelon, nested batch sizes, 특정 수요과정이라는 조건 아래의 결과다. 트럭·도크·동시 BOM 부족·라인정지비가 결합된 귀하의 네트워크에 이 최적성 결과를 그대로 옮길 근거는 **not found**다. [4](https://pubsonline.informs.org/doi/10.1287/opre.39.4.654)[5](https://pubsonline.informs.org/doi/10.1287/opre.1120.1060)  
URLs: https://pubsonline.informs.org/doi/10.1287/opre.39.4.654 ; https://pubsonline.informs.org/doi/10.1287/opre.1120.1060

따라서 권고는 **주문수락 캘린더를 정책의 의사결정 epoch로 명시한 \(R,s,nQ\) 또는 order-up-to 규칙을 “후보 정책”으로 구현하고, 보호기간 \(R+L\)을 무시하는 동일구조 baseline과 paired-seed로 비교**하는 것이다. 이는 문헌이 지지하는 구조를 쓰되, 네트워크 수준의 우월성은 실험으로만 판정하겠다는 접근이다. 귀하가 제공한 terminal tardiness ledger 의심 때문에, 총비용만으로는 정책을 판단하지 말고 stockout/review-cycle과 unit-days-held를 별도 물리지표로 함께 봐야 한다.

## 의사결정량, 관측단위와 의사결정 시점의 정보

귀하의 경우 “periodic review”라는 표현보다 **periodic order-acceptance**를 먼저 정의하는 것이 정확하다. 공급자가 주문을 받을 수 있는 시점을
\[
A=\{a_0,a_1,\ldots\}
\]
라 하고, \(a_k\)에서만 신규 replenishment order를 생성할 수 있게 한다. 재고를 물리적으로 언제 관측하는지, 트럭이 언제 dispatch되는지, 주문이 언제 실제 입고되는지는 별도 사건이다. 표준 periodic-review 이론이 “review epoch”와 “ordering epoch”를 같은 것으로 두는 경우가 많지만, 핵심 의사결정은 해당 epoch에서의 재고포지션이다. Axsäter는 재고포지션을
\[
IP(t)=OH(t)+OO(t)-BO(t)
\]
로 정의한다. 여기서 \(OH\)는 on-hand, \(OO\)는 이미 주문했지만 미도착인 수량, \(BO\)는 미충족 backorder다. 귀하의 simulator가 backorder 수량을 재고상태에 저장하지 않는다면 \(BO=0\)으로 억지 해석하기보다, **simulator의 실제 state semantics에 맞춰 \(IP=OH+OO-\text{committed/reserved}\)**를 명시해야 한다. [1](https://studylib.net/doc/27115851/inventory-control---pdfdrive--)[6](https://research.tue.nl/files/121040626/wp_336.pdf)  
URLs: https://link.springer.com/book/10.1007/978-3-319-15729-0 ; https://research.tue.nl/files/121040626/wp_336.pdf

관측단위는 **plant × item × order-acceptance epoch**로 두는 것이 재현 가능하다. 즉 한 행은 \((p,i,a_k)\)이며, 최소한 `on_hand`, `outstanding_qty`, 각 outstanding order의 현재 ETA 또는 알려진 lead-time state, 다음 주문수락시점 \(a_{k+1}\), 주문배수 \(Q_i\), 그리고 그 시점까지 공개된 수요정보를 보존한다. 이것은 문헌에서 \((R,s,nQ)\) 정책이 review epoch의 inventory position을 기준으로 작동한다는 정의와 대응한다. Van Donselaar & Broekmeulen은 “review moment에서 inventory position이 \(s\) 아래로 내려가면, 최소 정수배 case-pack을 주문하여 position을 \(s\) 이상으로 올린다”고 정의한다. [6](https://research.tue.nl/files/121040626/wp_336.pdf)[7](https://ieomsociety.org/ieom_2015/papers/653.pdf)  
URLs: https://research.tue.nl/files/121040626/wp_336.pdf ; https://ieomsociety.org/ieom_2015/papers/653.pdf

의사결정시점 정보는 엄격하게 동결해야 한다. 허용할 정보는 \(a_k\)까지 실제 발생한 소비·입고·주문, 이미 발행된 work order, 정책이 원래 볼 수 있도록 설계된 일정/forecast, 알려진 supplier calendar와 주문배수, 그리고 과거 데이터로 추정된 lead-time 분포다. 반대로 미래 seed에서 실현될 dock delay, 미래 random travel time, 아직 release되지 않았고 정책에 공개되지 않은 work order, 미래 실제 소비량을 threshold 계산에 쓰면 information leakage다. 이 부분은 재고이론의 정리라기보다 귀하의 실험설계에서 필요한 **제안된 통제규칙**이다.

## 보호기간, 검토간격과 주문배수를 반영하는 방법

고정 주문수락 간격 \(R\), 고정 lead time \(L\)일 때 표준 보호기간은
\[
P=R+L.
\]
이유는 현재 epoch에서 주문하지 않거나 충분히 주문하지 않았을 경우, 다음 발주가 가능한 시점은 \(R\) 뒤이고 그 발주분이 들어오는 데 다시 \(L\)이 필요하기 때문이다. Axsäter의 설명도 continuous review에서는 \(L\), periodic review에서는 \(R+L\) 동안의 수요변동을 보호해야 한다고 명시한다. [1](https://studylib.net/doc/27115851/inventory-control---pdfdrive--)  
URL: https://link.springer.com/book/10.1007/978-3-319-15729-0

주문수락 간격이 불규칙하면 고정 \(R\) 대신
\[
\Delta_k=a_{k+1}-a_k
\]
를 쓰고, 다음 주문의 lead time이 \(L_{k+1}\)이라면 의사결정 \(k\)의 자연스러운 보호기간은
\[
P_k=\Delta_k+L_{k+1}
\]
로 일반화할 수 있다. 이것은 \(R+L\) 논리의 캘린더 버전이며, literature의 정리를 그대로 인용한 식이라기보다 귀하의 비균등 주문수락 캘린더에 대한 직접적인 일반화다. 실제 lead time이 확률적이면 단일 평균을 넣기보다 \(D_{P_k}\), 즉 “다음 수급 가능 시점까지의 수요분포”를 empirical/simulation distribution으로 구성하는 편이 더 정합적이다.

고정 review interval에서 order-up-to 정책의 기본형은
\[
q_k=[S-IP(a_k)]^+,
\qquad [x]^+=\max(x,0).
\]
cycle-service target \(\alpha\)를 쓰면
\[
S=F^{-1}_{D_{R+L}}(\alpha)
\]
로 두는 것이 자연스럽다. 만약 보호기간 수요가 정규분포
\[
D_{R+L}\sim N(\mu_{R+L},\sigma^2_{R+L})
\]
라면
\[
S=\mu_{R+L}+z_\alpha\sigma_{R+L}
\]
이다. 이는 periodic order-up-to/base-stock 시스템의 표준 형태다. Silver & Bischak(2011, *Omega*)과 Zhang & Zhang(2007, *Operations Research Letters*)은 periodic-review base-stock의 fill-rate 계산을 다루며, 단순 근사가 목표 fill rate를 과도하게 달성할 수 있음을 지적한다. [8](https://www.sciencedirect.com/science/article/abs/pii/S016763770600099X)[9](https://www.sciencedirect.com/science/article/pii/S0305048310001015)  
URLs: https://www.sciencedirect.com/science/article/abs/pii/S016763770600099X ; https://www.sciencedirect.com/science/article/pii/S0305048310001015

fill rate \(\beta\)를 직접 목표로 하는 periodic base-stock의 표준식 가운데 하나는
\[
\beta
=
1-\frac{
E[(D_{L+R}-S)^+]-E[(D_L-S)^+]
}{
E[D_R]
}.
\]
여기서 \(D_x\)는 길이 \(x\) 동안의 수요, \(S\)는 base-stock level이다. 이 식은 backordering 형태의 single-stage periodic-review 문헌에서 사용되는 정확/표준 표현이며, lost-sales나 귀하의 joint-BOM line-start 구조에는 그대로 동일한 의미를 갖지 않는다. [10](https://www.sciencedirect.com/science/article/pii/S0169207020300169)[9](https://www.sciencedirect.com/science/article/pii/S0305048310001015)  
URLs: https://www.sciencedirect.com/science/article/pii/S0169207020300169 ; https://www.sciencedirect.com/science/article/pii/S0305048310001015

공급자가 \(Q\) 단위로만 받는다면 가장 직접적인 반올림은
\[
q_k=
Q\left\lceil
\frac{[S-IP(a_k)]^+}{Q}
\right\rceil.
\]
이 방식은 주문 후 \(IP\)를 \(S\) 이상으로 올리되 overshoot가 \(Q\) 미만이 되도록 한다. \((R,s,nQ)\) 방식에서는
\[
q_k=
\begin{cases}
0,&IP(a_k)\ge s,\\[4pt]
Q\left\lceil\frac{s-IP(a_k)}{Q}\right\rceil,&IP(a_k)<s,
\end{cases}
\]
이고, Van Donselaar & Broekmeulen의 lost-sales periodic model은
\[
s=\mu(L+R)+SS
\]
형태로 reorder level을 설정하며 case-pack의 정수배를 주문한다. Hadley & Whitin의 초기 periodic-review batch 모델과 이후 \((R,s,nQ)\) 문헌도 정수배 주문구조를 명시한다. [6](https://research.tue.nl/files/121040626/wp_336.pdf)[11](https://pubsonline.informs.org/doi/10.1287/mnsc.7.4.351)[12](https://www.sciencedirect.com/science/article/abs/pii/S0377221705004595)  
URLs: https://research.tue.nl/files/121040626/wp_336.pdf ; https://pubsonline.informs.org/doi/10.1287/mnsc.7.4.351 ; https://www.sciencedirect.com/science/article/abs/pii/S0377221705004595

여기서 **확립된 것**은 보호기간과 inventory-position 논리, 그리고 \((s,S)\), base-stock, \((R,s,nQ)\)의 분석구조다. **조건부로 확립된 것**은 특정 비용·수요·lead-time 가정 아래의 최적성이다. **귀하의 네트워크에 대해 아직 입증되지 않은 것**은 plant-item별 독립 threshold가 line-stoppage+tardiness+truck cost를 전역 최소화한다는 주장이다. 특히 assembly가 여러 component를 동시에 요구하고 운송자원과 dock가 공유되므로, 단일-item 재고비용의 개선이 전체 ledger 개선으로 이어진다는 보장은 **not found**다. Huh & Janakiraman의 multiechelon batch 최적성조차 serial structure와 nested batch sizes 같은 제한된 조건에 의존한다. [5](https://pubsonline.informs.org/doi/10.1287/opre.1120.1060)  
URL: https://pubsonline.informs.org/doi/10.1287/opre.1120.1060

## 보고된 수치 범위와 귀하의 사례로의 이전 가능성

가장 유용한 수치 검증은 Karel H. van Donselaar와 Rob A.C.M. Broekmeulen의 2013년 *International Journal of Production Economics* 논문이다. 이들은 periodic-review, positive lead time, stochastic discrete demand, fixed case-pack, lost sales의 \((R,s,nQ)\) 시스템을 다뤘다. 초기 실험은 12,544개 simulation experiment를 포함했고, safety stock을 0부터 1단위씩 올려 fill rate 99%를 넘을 때까지 평가하여 실제 실험 범위가 51.3%에서 99.95% fill rate까지 포함되었다. 각 설정은 최소 10회 replication, 350 warm-up periods, 7,000 measurement periods였고 fill-rate 95% CI 절대정밀도 ±0.002를 목표로 했다. [6](https://research.tue.nl/files/121040626/wp_336.pdf)  
URL: https://research.tue.nl/files/121040626/wp_336.pdf

같은 연구의 별도 test bed는 100개의 무작위 inventory system에서 평균수요 \(\mu\)를 1–10 units/period, variance-to-mean ratio를 0.1–10, case-pack factor를 \(0.1\)–\(10\) 범위로 두어 \(Q=\lceil a\mu\rceil\), lead time을 1–20 periods의 이산 균일분포, review period를 1–2 periods로 생성했다. 3,130개 simulation experiment에서 새 fill-rate approximation의 평균 오차는 0.28 percentage point, 오차의 표준편차는 0.45 percentage point였다. 이것은 **예측식의 정확도 범위**이지 정책 자체의 비용개선률이 아니다. [6](https://research.tue.nl/files/121040626/wp_336.pdf)[13](https://research.tue.nl/nl/publications/determination-of-safety-stocks-in-a-lost-sales-inventory-system-w-2/)  
URLs: https://research.tue.nl/files/121040626/wp_336.pdf ; https://doi.org/10.1016/j.ijpe.2011.05.020

이 결과의 이전 조건은 중요하다. 해당 연구는 single-echelon, discrete stochastic demand, lost sales, fixed case-pack, periodic review를 전제로 한다. 저자들은 lost-sales를 단순 backorder로 근사하면 target fill rate가 95% 이상이어도 큰 오차가 생길 수 있고, 특히 lead time이 길거나 demand uncertainty가 낮거나 평균적으로 outstanding order가 하나 이상일 때 문제가 커진다고 보고했다. 따라서 귀하의 simulator에서 부족수요가 실제로 소멸하지 않고 work order가 계속 남아 있다면 lost-sales 수치 오차 0.28%를 직접 적용해서는 안 된다. [13](https://research.tue.nl/nl/publications/determination-of-safety-stocks-in-a-lost-sales-inventory-system-w-2/)[14](https://www.sciencedirect.com/science/article/abs/pii/S0925527311002374)  
URLs: https://research.tue.nl/en/publications/determination-of-safety-stocks-in-a-lost-sales-inventory-system-w-2/ ; https://www.sciencedirect.com/science/article/abs/pii/S0925527311002374

자동차 inbound network에 대해 “적정 safety stock은 평균수요의 며칠분”, “주문배수 대비 평균수요의 권장비”, “몇 review cycles 안에 stockout가 몇 회면 정상” 같은 공개 empirical range를 신뢰할 만한 1차 출처에서 확인한 결과는 **not found**다. 따라서 위 논문의 1–10 units/period나 lead time 1–20 periods를 귀하의 30초 tick 시스템의 실제 parameter range로 변환해서 쓰는 것은 근거 없는 extrapolation이 된다.

## 공개 검증 데이터: 실제로 무엇이 있고 무엇이 없는가

“날짜가 있는 inventory position”과 “동일 프로세스의 fill/fulfilment record”를 동시에 제공하는 공개 real-world dataset은, 이번 조사에서 **not found**다. 가까운 자료들은 있지만 각각 핵심 변수가 하나씩 빠진다.

Mendeley Data의 **Retail Transactions and Stocks Data**는 2026년 4월 27일 공개되었고, 실제 retail business의 일별 transaction-level sales와 on-hand stock을 40개 storefront, 2,326 SKU 표본으로 제공한다고 기술되어 있다. 라이선스는 CC BY 4.0이다. 그러나 공개 landing page에는 customer demand attempt, unfilled quantity, backorder, order fill quantity, stockout flag 또는 replenishment order/lead-time가 명시되어 있지 않다. 따라서 “dated inventory + observed sales”는 있지만 “fill record”를 직접 확인할 수 있는 자료로는 부족하다. 특히 stockout 시 관측 sales가 latent demand보다 작아지는 demand censoring을 배제할 수 없다. [15](https://data.mendeley.com/datasets/27x8mjm8k4/1)  
URL: https://data.mendeley.com/datasets/27x8mjm8k4/1

**DataCo SMART SUPPLY CHAIN**은 Constante, Silva & Pereira가 2019년 Mendeley Data에 공개한 CC BY 4.0 자료이며, order date, shipping date, order-item quantity, order status, scheduled/actual shipping days, delivery status를 포함한다. 또한 `Product Status`는 제품 가용/비가용의 이진 상태로 설명된다. 그러나 날짜별 on-hand quantity 또는 inventory position history는 없다. 따라서 fulfilment 측은 강하지만 dated quantitative inventory position 측은 충족하지 못한다. [16](https://data.mendeley.com/datasets/8gx2fvg2k6/5)[17](https://data.mendeley.com/datasets/8gx2fvg2k6/1/files/29dc7b05-dda6-4834-8354-5b5cc44430df)  
URLs: https://data.mendeley.com/datasets/8gx2fvg2k6/5 ; https://data.mendeley.com/datasets/8gx2fvg2k6/1/files/29dc7b05-dda6-4834-8354-5b5cc44430df

**Order Picking Dataset from a Warehouse of a Footwear Manufacturing Company**는 실제 제조업 WMS에서 SQL로 추출한 product, storage location, stock quantity, customer order, picking-wave 자료를 제공하며 CC BY 4.0이다. 2025년 *Data in Brief* 설명은 실제 WMS stock levels와 picking orders를 명시하지만, picking-wave traceability에는 continuous timestamp/continuous tracking이 없다고 명시한다. 따라서 real-world stock과 fulfilment activity가 함께 있기는 하지만, periodic reorder 정책을 검증할 수 있는 “시간축 inventory-position trajectory + 주문충족 결과”로는 충분하지 않다. [18](https://data.mendeley.com/datasets/pf2w725pw3/1)[19](https://pmc.ncbi.nlm.nih.gov/articles/PMC12269467/)  
URLs: https://data.mendeley.com/datasets/pf2w725pw3/1 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12269467/

UCI의 **Stock Keeping Units** 자료는 2,279 SKU와 2017-02-06~2018-02-13 구간의 aggregate outbound, outbound-order count 등을 제공하고 CC BY 4.0이지만, 일별 inventory trajectory와 order-level fill record가 없으므로 이 목적에는 사용할 수 없다. [20](https://archive.ics.uci.edu/dataset/585/stock%2Bkeeping%2Bunits)  
URL: https://archive.ics.uci.edu/dataset/585/stock%2Bkeeping%2Bunits

따라서 공개데이터를 써야 한다면 역할을 분리하는 것이 안전하다. Retail Transactions and Stocks Data는 **dated stock/sales consistency test**, DataCo는 **order-to-shipment fulfilment timing test**, footwear WMS는 **실제 제조 warehouse 구조·stock/picking plausibility test**로 쓸 수 있다. 이들을 서로 join하여 하나의 empirical reorder-validation dataset처럼 취급해서는 안 된다. 반대로 synthetic dataset은 코드 pipeline과 metric implementation 검증에는 쓸 수 있지만 empirical evidence로 세면 안 된다. 이 구분은 특히 귀하가 요청한 “real data vs synthetic/reconstructible inventory” 원칙에 필요하다. [21](https://zenodo.org/records/21977737)[22](https://zenodo.org/records/20551017)  
URLs: https://zenodo.org/records/21977737 ; https://zenodo.org/records/20551017

## 재현 가능한 비교: stockouts/review-cycle과 unit-days held

귀하의 simulator에서는 문헌식 자체의 우월성을 주장하지 말고 다음처럼 **한 가지 요소만 바꾸는 paired comparison**을 권한다. Baseline은 동일한 주문배수와 동일한 service target을 쓰되 보호기간을 lead time만으로 계산한다:
\[
S^{(0)}_i=F^{-1}_{D_{L_i}}(\alpha_i),
\quad
q^{(0)}_{ik}
=
Q_i
\left\lceil
\frac{[S^{(0)}_i-IP_i(a_k)]^+}{Q_i}
\right\rceil.
\]
제안 정책은
\[
S^{(1)}_{ik}=F^{-1}_{D_{\Delta_k+L_i}}(\alpha_i),
\quad
q^{(1)}_{ik}
=
Q_i
\left\lceil
\frac{[S^{(1)}_{ik}-IP_i(a_k)]^+}{Q_i}
\right\rceil.
\]
두 정책의 유일한 설계차이는 protection period의 \(\Delta_k\) 포함 여부다. 따라서 성능 차이가 난다면 “periodic acceptance를 보호기간에 포함하는 것이 중요하다”는 가설을 직접 시험할 수 있다. 표준 periodic-review 이론이 \(R+L\)을 요구한다는 점은 확립되어 있지만, 귀하의 coupled simulator에서 그 차이가 net benefit을 만드는지는 이 실험이 결정해야 한다. [1](https://studylib.net/doc/27115851/inventory-control---pdfdrive--)[6](https://research.tue.nl/files/121040626/wp_336.pdf)  
URLs: https://link.springer.com/book/10.1007/978-3-319-15729-0 ; https://research.tue.nl/files/121040626/wp_336.pdf

`stockouts per review cycle`의 분모는 반드시 사전에 고정한다. full cycle \(C_{ik}=[a_k,a_{k+1})\)가 simulation horizon 안에 완전히 들어오는 plant-item-cycle만 primary denominator에 넣고, 첫 acceptance 이전의 left partial cycle과 horizon에서 잘린 right partial cycle은 primary rate에서 제외하여 별도로 보고한다. item stockout event는 “해당 item에 실제 수요가 발생했을 때 on-hand로 전량 충족할 수 없는 상태로 처음 진입하는 사건”으로 세고, 같은 부족 상태가 여러 tick 지속되어도 event는 1회로 센다. 반면 plant material-shortage episode는 “plant에 생산수요가 있으나 하나 이상의 required component 부족 때문에 batch를 시작하지 못하는 상태”의 false→true 전환으로 정의한다. 전자는 item-level replenishment KPI, 후자는 귀하의 BOM-coupled production KPI이므로 혼합하지 않는다. 이 정의는 **제안된 실험규약**이다.

Primary stockout metric은
\[
SO/RC=
\frac{
\sum_{i,k} N^{stockout}_{ik}
}{
\sum_{i,k}1\{C_{ik}\text{ is complete}\}
}.
\]
추가로 item별 ratio를 먼저 계산한 뒤 동일가중 평균한 macro version도 같이 보고하면 고빈도 SKU가 전체 결과를 지배하는지 확인할 수 있다. 이 두 denominator를 사전에 구분하지 않으면 정책이 주문주기가 짧은 SKU에서만 좋아져도 전체 평균이 크게 개선된 것처럼 보일 수 있다.

`unit-days held`는 on-hand의 시간적분으로 정의한다. 1 tick이 30초이므로 하루는 2,880 ticks이고,
\[
UDH
=
\sum_{p,i,t}
OH_{p,i,t}
\frac{30}{86400}
=
\frac{1}{2880}
\sum_{p,i,t}OH_{p,i,t}.
\]
재고가 tick 사이에 piecewise-constant라면 이 합은 정확한 discrete-time integral이다. on-order는 포함하지 않고 physical on-hand만 포함하며, 귀하의 simulator에 lot identity가 없다는 점 때문에 FIFO/age-weighted holding은 여기서 계산하지 않는다. 이 정의 역시 **제안된 물리지표**다.

고정 split은 다음처럼 두는 것이 재현성이 높다. threshold/service-target 선택과 구현 검증은 Leipzig에서만 수행하고, **BMW Spartanburg board를 held-out board로 사전 지정**한다. 나머지 board는 secondary transfer check로만 보고, held-out 결과를 본 뒤 parameter를 다시 조정하지 않는다. 모든 정책 비교는 동일 seed 쌍을 사용한다. 이 held-out 선택은 문헌의 표준이 아니라 이번 답변에서 임의로 고정한 실험 결정이며, 특정 board가 “가장 대표적”이라는 주장은 하지 않는다.

실행 가능한 의사코드는 다음과 같다.

```text
for board in BOARDS:
    for seed in FIXED_SEEDS:
        for policy in {LEAD_ONLY_BASELINE, PROTECTION_PERIOD}:
            reset(board, seed)

            for tick t:
                observe current simulator state

                if t is supplier_acceptance_epoch a_k:
                    for each eligible plant-item i:
                        IP = on_hand[i] + outstanding_qty[i] - committed_qty[i]

                        if policy == LEAD_ONLY_BASELINE:
                            P = lead_time_known_at(t, i)
                        else:
                            P = (next_acceptance(i,t) - t) + lead_time_for_next_order(i,t)

                        S = pre_registered_quantile_or_forecast_demand(i, t, P)
                        q = Q[i] * ceil(max(0, S - IP) / Q[i])

                        place_order(i, q)   # only if q > 0

                log on_hand, requests, batch-block causes, arrivals, orders

            compute:
                stockout_events_per_complete_review_cycle
                material_shortage_episodes
                unit_days_held
                existing total_cost
                existing OTIF
                closed/open WO counts
                terminal open-WO exposure
```

미래 수요를 추정할 때는 training board의 전체 미래 sequence를 사용하지 말고, 각 \(a_k\)에서 그때까지 공개된 자료만 사용해야 한다. 공개 retail dataset에서도 observed sales는 stockout 때문에 latent demand가 censor될 수 있으므로, stockout period의 sales를 그대로 “true demand”로 적합하는 것은 위험하다. lost-sales 문헌이 backorder와 lost-sales의 차이를 별도 모델링하는 이유도 이 점과 연결된다. [14](https://www.sciencedirect.com/science/article/abs/pii/S0925527311002374)[6](https://research.tue.nl/files/121040626/wp_336.pdf)  
URLs: https://www.sciencedirect.com/science/article/abs/pii/S0925527311002374 ; https://research.tue.nl/files/121040626/wp_336.pdf

이 방법을 **무효화하는 결과**도 사전 정의해야 한다. 가장 직접적인 falsification criterion은 held-out Spartanburg에서 protection-period 정책이 baseline보다 `stockouts per complete review cycle`을 낮추지 못하면서 `unit-days held`는 증가하는 경우다. 더 엄격하게는 stockout가 줄더라도 plant material-shortage episodes, line-stoppage ticks, blocked work orders 또는 OTIF가 악화된다면 단일-item reorder 개선이 coupled network 개선으로 전이되지 않은 것이므로 정책 채택 근거가 약해진다. 또한 귀하가 의심하는 terminal tardiness accounting 때문에 total cost가 좋아져도 open-WO count/exposure가 악화되면 그 결과는 ledger artifact 가능성이 있으므로 별도 판정을 받아야 한다. 이 invalidation rule은 **제안된 pre-registration 규칙**이며 문헌의 경험치가 아니다.

## 권고와 근거

| 우리 사례에 대한 권고 | 지지 출처 |
|---|---|
| supplier order-acceptance epoch를 의사결정 시점으로 고정하고 inventory position을 사용 | Hadley & Whitin (1963); Axsäter (2015). [23](https://books.google.com/books/about/Analysis_of_inventory_systems.html?hl=en&id=TZk8AAAAIAAJ)[2](https://link.springer.com/book/10.1007/978-3-319-15729-0) https://books.google.com/books/about/Analysis_of_inventory_systems.html?id=TZk8AAAAIAAJ ; https://link.springer.com/book/10.1007/978-3-319-15729-0 |
| 보호기간을 고정간격이면 \(R+L\), 불규칙 캘린더이면 다음 주문기회까지의 간격+lead time으로 처리 | Axsäter (2015); Silver, Pyke & Thomas (2017). [1](https://studylib.net/doc/27115851/inventory-control---pdfdrive--)[3](https://www.routledge.com/Inventory-and-Production-Management-in-Supply-Chains-Fourth-Edition/Silver-Pyke-Thomas/p/book/9781466558618?PageSpeed=noscript) https://link.springer.com/book/10.1007/978-3-319-15729-0 ; https://www.routledge.com/Inventory-and-Production-Management-in-Supply-Chains-Fourth-Edition/Silver-Pyke-Thomas/p/book/9781466558618 |
| 주문배수는 \(Q\lceil(S-IP)^+/Q\rceil\) 또는 \((R,s,nQ)\)의 최소 정수배 주문으로 구현 | Van Donselaar & Broekmeulen (2013, *IJPE*); Hadley & Whitin (1961, *Management Science*). [6](https://research.tue.nl/files/121040626/wp_336.pdf)[11](https://pubsonline.informs.org/doi/10.1287/mnsc.7.4.351) https://doi.org/10.1016/j.ijpe.2011.05.020 ; https://pubsonline.informs.org/doi/10.1287/mnsc.7.4.351 |
| 문헌의 0.28 pp fill-rate approximation error를 자동차 네트워크 성능으로 전이하지 말 것 | Van Donselaar & Broekmeulen test bed는 single-echelon lost-sales 조건. [6](https://research.tue.nl/files/121040626/wp_336.pdf) https://research.tue.nl/files/121040626/wp_336.pdf |
| 공개 real-world “dated inventory position + fill record” 공동 데이터는 현재 검증용으로 쓰지 말 것: **not found** | Mendeley Retail Stocks는 fill record 부족, DataCo는 quantity inventory history 부족, footwear WMS는 연속 inventory trajectory 부족. [15](https://data.mendeley.com/datasets/27x8mjm8k4/1)[17](https://data.mendeley.com/datasets/8gx2fvg2k6/1/files/29dc7b05-dda6-4834-8354-5b5cc44430df)[19](https://pmc.ncbi.nlm.nih.gov/articles/PMC12269467/) https://data.mendeley.com/datasets/27x8mjm8k4/1 ; https://data.mendeley.com/datasets/8gx2fvg2k6/5 ; https://data.mendeley.com/datasets/pf2w725pw3/1 |
| 실제 채택 판단은 paired seeds에서 protection-period vs lead-time-only baseline을 비교하고 `stockouts/complete review cycle`과 `unit-days held`를 함께 판단 | periodic protection-period 이론은 Axsäter 및 표준 재고문헌이 지지하지만, coupled automotive network의 우월성은 직접 실험으로 검증해야 함. [1](https://studylib.net/doc/27115851/inventory-control---pdfdrive--)[5](https://pubsonline.informs.org/doi/10.1287/opre.1120.1060) https://link.springer.com/book/10.1007/978-3-319-15729-0 ; https://pubsonline.informs.org/doi/10.1287/opre.1120.1060 |
