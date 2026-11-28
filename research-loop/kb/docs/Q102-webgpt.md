---
id: Q102-webgpt
question_id: Q102
domain: logistics
source: webgpt
title: 주문 배치가 상류 변동을 키우는 조건
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 하류 주문 묶음 정책 없음
---
# Q102 · 웹 GPT 딥리서치 원문

- 채팅: [https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a55b0-bb78-83ee-8fe0-1b766a547fef](https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a55b0-bb78-83ee-8fe0-1b766a547fef)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 주문 배수(order multiple)가 수요 변동성을 증폭한다는 근거와 TAKT 검증 설계

## 결론 요약

주문 배수 \(Q\)가 수요 변동을 상류 주문으로 증폭시킬 수 있다는 근거는 충분히 있다. 다만 문헌이 지지하는 명제는 **“주문을 고정 배수로 반올림하면 언제나, 모든 시간척도에서, 주문분산이 더 커진다”**가 아니다. 더 정확한 명제는 다음과 같다. 고정 주문배수나 \((r,nQ)\) 같은 보충 규칙은 미세 시간척도에서 주문을 0과 큰 점프의 혼합으로 만들어 변동성을 만들 수 있고, 일정한 조건에서는 단위수 기준 주문 프로세스의 분산이 수요 프로세스보다 크다. 그러나 그 크기는 수요의 자기상관, 관측창 길이, 리뷰 주기, 주문 위상, 다수 주문자의 동기화 여부, 재고·백로그 경계상태에 크게 좌우된다. Lee, Padmanabhan & Whang은 주문배치를 bullwhip의 네 가지 고전적 원인 중 하나로 제시했고, Potter & Disney는 **“고정 배수로만 주문”**하는 경우를 직접 분석했으며, Noblesse et al.은 연속검토 \((r,nQ)\) 정책에서 관측 간격별 단위 주문 프로세스의 분산증폭을 엄밀하게 도출했다. <https://www.sciencedirect.com/science/article/pii/S092552730500037X> <https://ideas.repec.org/a/eee/ejores/v236y2014i2p534-547.html>  
주요 원전: Lee, Padmanabhan & Whang (1997), *Management Science* 43(4), 546–558, DOI `https://doi.org/10.1287/mnsc.43.4.546`; Potter & Disney (2006), *International Journal of Production Economics* 104(2), 408–418, DOI `https://doi.org/10.1016/j.ijpe.2004.10.018`; Noblesse, Boute, Lambrecht & Van Houdt (2014), *European Journal of Operational Research* 236(2), 534–547, DOI `https://doi.org/10.1016/j.ejor.2014.01.058`. <https://www.sciencedirect.com/science/article/pii/S092552730500037X> <https://ideas.repec.org/a/eee/ejores/v236y2014i2p534-547.html>

반대로, **배치가 항상 분산을 증가시킨다는 보편 명제는 성립하지 않는다.** Noblesse et al.은 개별 양(positive order size)만 비교하면 주문 크기의 분산이 수요 크기보다 커질 수도 작아질 수도 있다고 보였다. Cachon의 다수 소매점·정기 주문 모형에서는 주문 간격, 배치 크기, 그리고 소매점 간 주문시점 균형이 서로 상호작용하며, 특정 조건에서는 더 큰 배치가 공급자가 보는 총 주문분산을 오히려 낮출 수 있다. 따라서 TAKT에서는 “order multiple”을 리뷰주기 batching, 트럭 consolidation, 생산 lot, 실제 shipment와 분리해서 검증해야 한다. <https://ideas.repec.org/a/eee/ejores/v236y2014i2p534-547.html> <https://pubsonline.informs.org/doi/abs/10.1287/mnsc.45.6.843?journalCode=mnsc> <https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Cachon_ms_demvar.pdf>

이 프로젝트에 가장 방어적인 검증량은 한 개의 bullwhip 숫자가 아니라, **동일한 downstream demand stream에 대해 여러 집계간격 \(\Delta\)에서 계산한 분산비 곡선**
\[
B(\Delta)=
\frac{\operatorname{Var}(O^{(\Delta)})}
{\operatorname{Var}(D^{(\Delta)})}
\]
이다. Chen & Lee와 Yao, Duan & Huo가 강조하듯 시간·제품·위치 집계는 측정된 bullwhip을 크게 바꾸며, 너무 거친 집계는 운영적으로 중요한 단기 증폭을 숨길 수 있다. <https://onlinelibrary.wiley.com/doi/abs/10.1002/joom.1090> <https://doi.org/10.1002/joom.1090?urlappend=%3Futm_source%3Dresearchgate.net%26utm_medium%3Darticle>

## 무엇을 실제로 “주문 배수 효과”라고 측정할 것인가

### 의사결정 변수와 관측 단위

TAKT에서 검증해야 할 의사결정량은 **차량 적재량이나 생산 batch가 아니라, 보충 의사결정 시점에 상류에 발행되는 주문량** \(O_t\)이다. 고정 주문배수 \(Q\)의 가장 직접적인 운영 정의는

\[
O_t \in \{0,Q,2Q,3Q,\ldots\}.
\]

연속검토 \((r,nQ)\) 정책의 표준 정의에서는 inventory position이 재주문점 \(r\)에 도달하거나 그 아래로 내려가면, inventory position을 \(r\)보다 높게 만드는 **가장 작은 \(Q\)의 정수배수**를 주문한다. Noblesse et al.은 바로 이 정의로 주문 프로세스를 분석한다. <https://ideas.repec.org/a/eee/ejores/v236y2014i2p534-547.html> <https://www.sciencedirect.com/science/article/abs/pii/S0377221714000976>

따라서 각 주문 이벤트의 최소 기록은 다음 상태를 **주문 결정 직전**에 보존해야 한다.

- 결정 시각 \(t\);
- downstream 요구량 또는 소비 사건 \(D_t\);
- inventory position \(IP_t\), 즉 적절한 정의에 따른 on-hand + on-order − backlog;
- 주문배수 \(Q\);
- 계산된 비제약 목표주문량 \(x_t\);
- 실제 발행 주문량 \(O_t\);
- 그 결정에 당시 실제로 알려져 있던 forecast, due order, backlog 및 pipeline 정보.

이 중 \(x_t\)와 \(O_t\)를 같이 남기는 이유는 “수요 변동 → replenishment controller → 배수 반올림”을 분해하기 위해서다. Lee et al.이 구분한 demand-signal processing, order batching, ration gaming 등의 원인이 동일한 \(O_t\)에 동시에 섞일 수 있으므로, 단순히 주문분산이 크다는 사실만으로 배수 효과를 인과적으로 식별할 수는 없다. <https://www.sciencedirect.com/science/article/pii/S092552730500037X>

Potter & Disney의 분석은 이 점에서 질문과 매우 직접적으로 맞는다. 그들은 주문이 **고정 batch size의 배수로만 허용되는 경우**를 deterministic 및 stochastic demand에서 분석하고, 반올림 자체가 출력 주문의 분산을 만들 수 있음을 보였다. 일정한 평균 수요 \(\mu\)와 배수 \(b\)에서 그들의 결정론적 식은

\[
\sigma_O^2=
\bigl(b-\operatorname{mod}[\mu,b]\bigr)
\operatorname{mod}[\mu,b].
\]

\(r=\mu\bmod b\)라 두면
\[
\sigma_O^2=r(b-r).
\]

즉 \(\mu\)가 \(b\)의 정확한 배수이면 분산은 0이고, 그렇지 않으면 일정한 downstream demand조차 0이 아닌 주문분산으로 변환될 수 있다. 단위는 **(품목단위)\(^2\)/의사결정기간**에 대응한다. 원래 demand variance가 0이므로 이 경우 \(\operatorname{Var}(O)/\operatorname{Var}(D)\)는 **정의되지 않는다**. 이를 “무한대 bullwhip”이라고 숫자로 바꾸면 안 된다. Potter & Disney (2006), DOI `https://doi.org/10.1016/j.ijpe.2004.10.018`. <https://www.academia.edu/24299928/Bullwhip_and_batching_An_exploration> <https://www.sciencedirect.com/science/article/pii/S092552730500037X>

이 내부 시뮬레이션에서는 식별대상을 더 엄격히 제한하는 것이 좋다. 사용자가 제공한 현재 구현 설명상 생산은 batch로 소비되고, dispatch는 tour bundle 규칙을 쓰며, stock은 plant-item당 하나의 수량으로 합쳐진다. 따라서 다음 네 가지는 **order multiple과 별도 변수**로 다뤄야 한다: 생산 batch size, 정기 review period, truck consolidation/route bundling, 실제 shipment quantity. 이들을 주문배수로 부르면 문헌의 \(Q\)와 다른 메커니즘을 같은 이름으로 측정하게 된다.

### 결정 시점에 허용되는 정보

관측 자료에서 인과 방향을 보존하려면 \(O_t\)를 생성할 때 이용된 정보집합을

\[
\mathcal I_t=
\{D_s,\ IP_s,\text{pipeline}_s,\text{backlog}_s,
\text{forecast}_s,\ldots:s\le t\}
\]

처럼 명시하는 것이 좋다. 미래 수요나 이후 발생한 재고부족을 설명변수로 소급 사용하면 정책 효과와 결과가 섞인다. 이는 특히 사용자 시뮬레이션처럼 work order의 release tick와 due tick가 별도로 존재하고, 주문·운송·소비가 이산 사건으로 이어지는 환경에서 중요하다. 표준 bullwhip 연구들도 주문을 당시의 재고정책 및 수요정보로 생성된 상류 신호로 정의한다. <https://ideas.repec.org/a/eee/ejores/v236y2014i2p534-547.html> <https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Cachon_ms_demvar.pdf>

## 배칭·자기상관·달력 집계를 구분하는 방법

### 기본 분산비

가장 널리 쓰이는 정보-flow bullwhip 측정량은 같은 시간간격에서의 주문량과 수요량 분산비다.

\[
B=
\frac{\operatorname{Var}(O_t)}
     {\operatorname{Var}(D_t)}.
\]

\(B>1\)이면 주문이 downstream demand보다 분산 기준으로 증폭되었다. 다만 Chen & Lee는 bullwhip 측정이 시간 단위와 집계 수준에 민감하며, 그 자체가 재고비용·서비스 수준을 충분히 설명하지 못한다고 분석했다. Chen & Lee (2012), “Bullwhip Effect Measurement and Its Implications,” *Operations Research* 60(4):771–784, DOI `https://doi.org/10.1287/opre.1120.1074`. <https://onlinelibrary.wiley.com/doi/abs/10.1002/joom.1090>

연속검토에서는 “한 주문 이벤트의 크기”보다 **고정 길이 관측창 안에 주문된 총 단위수**를 비교하는 것이 TAKT에 더 적합하다. Noblesse et al.은 길이 \(t\)의 구간에서

\[
M_B(t)=\text{interval }t\text{ 동안 요구된 총 units},
\]
\[
N_B(t)=\text{interval }t\text{ 동안 주문된 총 units}
\]

로 두고

\[
B(t)=
\frac{\operatorname{Var}[N_B(t)]}
{\operatorname{Var}[M_B(t)]}
\]

를 분석한다. 그들의 compound-Poisson demand, continuous-review \((r,nQ)\), backlog 조건에서는 이 단위수 기준 분산비가 \(1\) 이상이고, 관측창이 길어지면 \(1\)로 수렴한다. 또한 큰 \(Q\)에서는 batching parameter가 증폭을 키우지만 작은 \(Q\) 영역에서는 관계가 매끄럽거나 단조롭지 않을 수 있다. Noblesse et al. (2014), DOI `https://doi.org/10.1016/j.ejor.2014.01.058`. <https://ideas.repec.org/a/eee/ejores/v236y2014i2p534-547.html>

### 자기상관을 무시하면 안 되는 이유

고정 길이 \(\Delta\)로 집계할 때
\[
X^{(\Delta)}_k
=\sum_{j=1}^{\Delta}X_{(k-1)\Delta+j}.
\]

약정상성 과정 \(X_t\)의 자기공분산을
\[
\gamma(h)=\operatorname{Cov}(X_t,X_{t+h})
\]
라 하면 합의 분산은 정확히

\[
\operatorname{Var}\!\left(
\sum_{j=1}^{\Delta}X_j
\right)
=
\Delta\gamma(0)
+
2\sum_{h=1}^{\Delta-1}
(\Delta-h)\gamma(h).
\]

따라서 같은 tick-level variance라도 양의 자기상관이 강하면 긴 창의 demand variance가 빠르게 증가하며, 결과적으로 \(B(\Delta)\)의 모양이 iid demand와 달라진다. 그러므로 “tick 단위 variance만 일치시킨 synthetic demand”는 유효한 hold-out이 아니다. 수요의 ACF 또는 적어도 여러 lag의 autocovariance도 맞춰야 한다.

Potter & Disney의 특정 반올림 모형에서 주문 실현값의 순서 재배열 자체는 그 실현값들의 무조건부 분산을 바꾸지 않는다는 관찰이 있으나, 이를 “자기상관은 bullwhip에 중요하지 않다”는 일반 명제로 확대해서는 안 된다. 집계된 합의 분산은 위 식처럼 autocovariance에 직접 의존한다. Potter & Disney도 그 주장을 자신들의 batching 설정에 한정한다. <https://citeseerx.ist.psu.edu/document?doi=0b64425d1433924c62be6de9be1ec5333bada266&repid=rep1&type=pdf>

### 달력 집계와 리뷰주기 batching은 다른 것

분석자가 30초 데이터를 15분으로 합치는 **calendar aggregation**은 정책이 아니다. 반면 “매 15분마다만 주문 가능”이라는 review period는 실제 결정규칙이다. 두 효과를 혼동하면 분석자가 만든 집계가 시스템의 batching 효과처럼 보일 수 있다.

Cachon의 scheduled-ordering 정책은 실제 review interval \(T\)와 fixed batch \(Q_r\)를 모두 포함하며, 여러 소매점의 주문시점을 balanced, synchronized, random으로 구분한다. 이 모형에서는 공급자가 보는 aggregate demand variance가 batch size와 ordering interval의 상호작용에 따라 달라지며, 특정 balanced multi-retailer 조건에서 더 큰 batch 또는 더 긴 interval이 오히려 supplier variance를 낮출 수 있다. 즉 “주문 배수 증가 ⇒ aggregate supplier variance 증가”는 일반 정리가 아니다. Cachon (1999), *Management Science* 45(6):843–856, DOI `https://doi.org/10.1287/mnsc.45.6.843`. <https://pubsonline.informs.org/doi/abs/10.1287/mnsc.45.6.843?journalCode=mnsc> <https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Cachon_ms_demvar.pdf>

이 때문에 TAKT에서는 적어도 다음 곡선을 고정된 원시 이벤트에서 다시 계산해야 한다.

\[
B(\Delta)
=
\frac{
\operatorname{Var}\left[
\sum_{t\in W_k(\Delta)}O_t
\right]}
{
\operatorname{Var}\left[
\sum_{t\in W_k(\Delta)}D_t
\right]
},
\qquad
\Delta \in
\{1,10,30,60,120,240,480,960\}\text{ ticks}.
\]

현재 tick가 30초이므로 이는 각각 30초, 5분, 15분, 30분, 1시간, 2시간, 4시간, 8시간이다. 이 시간변환은 사용자가 제공한 시뮬레이션 정의에서 직접 나온 것이며 외부 실증 근거가 아니다.

### 0 수요와 분모 처리

어떤 \(\Delta\)에서
\[
\operatorname{Var}(D^{(\Delta)})=0
\]
이면 \(B(\Delta)\)는 **undefined**로 기록해야 한다. 작은 \(\epsilon\)을 분모에 더해 숫자를 만드는 것은 원래 정의가 아니며, 특히 일정한 takt consumption이나 짧은 finite horizon에서는 큰 왜곡을 만들 수 있다. 이 경우 함께 보고할 수 있는 비율이 아닌 보조량은

\[
\Delta V(\Delta)
=
\operatorname{Var}(O^{(\Delta)})
-
\operatorname{Var}(D^{(\Delta)})
\]

이다. Potter & Disney의 일정 수요 예제가 바로 “주문분산은 양수인데 demand variance가 0”일 수 있음을 보여준다. <https://www.academia.edu/24299928/Bullwhip_and_batching_An_exploration>

## 수치적으로 어느 정도의 증폭이 보고되었는가

문헌의 숫자는 **분모, 시간척도, 자료 종류가 서로 달라 직접 교환해서 쓰면 안 된다.** Yao, Duan & Huo는 여러 기존 실증연구를 비교하면서 aggregation에 따라 bullwhip 추정치가 크게 달라짐을 보였다. 그 논문은 *Journal of Operations Management* 67(1):5–30에 실렸으며 DOI는 `https://doi.org/10.1002/joom.1090`이다. <https://onlinelibrary.wiley.com/doi/abs/10.1002/joom.1090> <https://doi.org/10.1002/joom.1090?urlappend=%3Futm_source%3Dresearchgate.net%26utm_medium%3Darticle>

Yao et al.이 정리한 기존 연구 중 Chen & Lee의 유럽 소매 SKU 자료는 주별 분산비가 약 **1.31–3.04**, 2주 집계에서 **1.25–2.68**, 4주 집계에서 **1.08–2.03**으로 보고되었다. 이 패턴은 시간 집계가 거칠어질수록 측정되는 증폭이 작아질 수 있다는 점을 보여주는 실증 예다. 그러나 이는 특정 소매자료의 결과이지 자동차 부품 주문배수에 곧바로 대입할 calibration 범위는 아니다. Yao, Duan & Huo (2021), DOI `https://doi.org/10.1002/joom.1090`. <https://onlinelibrary.wiley.com/doi/pdf/10.1002/joom.1090> <https://onlinelibrary.wiley.com/doi/abs/10.1002/joom.1090>

Bray & Mendelson의 자동차 연구는 1985–2013년 자동차 모델별 생산과 판매를 분석해 대부분의 모델에서 생산이 판매보다 더 변동적이며 평균 variance ratio가 약 **2.20**이라고 보고한다. 그러나 이 연구의 상류 변수는 replenishment order가 아니라 **production**이므로, TAKT의 order multiple \(Q\)를 정당화하는 수치로 직접 사용할 수 없다. 이 자료는 “자동차 산업에도 variability amplification은 실제로 관찰된다”는 외적 맥락만 제공한다. Bray & Mendelson (2015), “Production Smoothing and the Bullwhip Effect,” *Manufacturing & Service Operations Management* 17(2):208–220, DOI `https://doi.org/10.1287/msom.2014.0513`. 이 논문의 서지사항은 Yao et al.의 참고문헌에도 확인된다. <https://onlinelibrary.wiley.com/doi/abs/10.1002/joom.1090>

보다 직접적인 grocery supply-chain 자료에서 Bray, Yao, Duan & Huo는 3,251개 제품, 1,370일, 단일 공급자와 73개 매장의 거래자료로 bullwhip과 ration gaming을 분석했다. 연구는 store-to-DC orders와 DC-to-store shipments를 실제 변수로 포함하고 있으며, ration gaming이 bullwhip 측정을 약 **6–19%** 높인다고 추정했다. 저자들은 동시에 관측된 큰 bullwhip의 상당 부분이 order batching에서 나온다고 설명한다. 그러나 이는 배수 \(Q\)만을 무작위로 변화시킨 실험이 아니므로 “\(Q\)가 X배 커지면 variance가 Y배 된다”는 구조적 탄력성으로 옮길 수 없다. Bray, Yao, Duan & Huo (2019), *Operations Research* 67(2):453–467, DOI `https://doi.org/10.1287/opre.2018.1774`. <https://pubsonline.informs.org/doi/10.1287/opre.2018.1774> <https://www.kellogg.northwestern.edu/faculty/bray/doc/marcello/ration.pdf>

그 자료의 보충문서에 따르면 product-day 관측에는 판매량, 도·소매 가격, 매장 및 DC 시작재고, **store-to-DC order**, **DC-to-store shipment**가 함께 있다. 따라서 변수 구성 자체는 TAKT 검증에 매우 적합한 형태다. 다만 공개 논문과 appendix를 찾을 수 있었을 뿐, 이 연구에 사용된 거래 raw data를 일반 사용자가 내려받아 재현할 수 있는 공개 저장소는 **not found**다. <https://www.kellogg.northwestern.edu/faculty/bray/doc/marcello/appendix_marcello.pdf>

Potter & Disney의 결정론적 식은 transfer 조건을 가장 명확히 보여준다. 예를 들어 \(Q=b\)와 평균수요 \(\mu\) 사이의 나머지
\[
r=\mu\bmod b
\]
가 핵심이므로, 같은 \(Q\)라도 \(\mu/Q\)의 위상에 따라 출력분산이 0에서 최대에 가까운 값까지 달라진다. 따라서 문헌에서 나온 특정 variance ratio를 TAKT의 part 번호에 복사하는 것은 정당화되지 않는다. 실제 \(Q\), 평균 흐름, 수요 자기상관, review mechanism과 주문 초기위상을 사용해 직접 산출해야 한다. <https://www.academia.edu/24299928/Bullwhip_and_batching_An_exploration>

## 공개 검증자료의 현실적인 선택지

### 관측된 real-world paired sales–orders 자료

제가 찾은 범위에서 다음 조건을 동시에 만족하는 공개 raw dataset은 **not found**다.

> 동일 제품 × 동일 echelon pair × 동일 시간축에서, downstream 실제 sales/demand와 upstream 실제 replenishment orders를 모두 포함하고, 공개적으로 재배포·재분석 가능한 관측자료.

이 결론은 “그런 데이터가 존재하지 않는다”는 뜻이 아니라, 이번 조사에서 재현 가능한 공개 원자료를 확인하지 못했다는 뜻이다. bullwhip의 대표 실증연구 대부분은 기업 소유 거래자료를 사용한다. 예를 들어 Yao et al.은 대형 슈퍼마켓 체인의 71개 매장과 DC, 487개 fast-moving products에 대해 214일간 POS sales, daily inventory, store orders를 분석하지만, 실제 고객수요는 stockout 때문에 완전히 관측되지 않아 demand를 보정해야 한다. 논문은 공개되어 있으나 원 raw data의 일반 공개 다운로드 조건은 **not found**다. Yao, Duan & Huo (2021), DOI `https://doi.org/10.1002/joom.1090`. <https://doi.org/10.1002/joom.1090?urlappend=%3Futm_source%3Dresearchgate.net%26utm_medium%3Darticle> <https://onlinelibrary.wiley.com/doi/abs/10.1002/joom.1090>

이 stockout 문제는 TAKT에서 매우 중요한 경고다. POS sales는
\[
\text{sales}_t = \min(\text{latent demand}_t,\text{available stock}_t)
\]
와 같은 censoring을 받을 수 있으므로, 재고부족이 잦으면 sales variance를 true demand variance의 대용으로 쓰는 순간 bullwhip 분모가 왜곡될 수 있다. Yao et al.이 실제 demand를 직접 관측하지 못해 이를 별도로 다룬 이유가 바로 이 문제다. <https://doi.org/10.1002/joom.1090?urlappend=%3Futm_source%3Dresearchgate.net%26utm_medium%3Darticle>

Bray et al.의 grocery 자료 역시 orders와 shipments, sales를 같은 product-day 수준에서 가지고 있어 변수 구조상 좋은 benchmark지만, raw 거래자료는 공개 다운로드 자료로 확인되지 않았다. 따라서 그것을 “public validation dataset”이라고 부르면 안 된다. 공개된 것은 논문과 supplement다. <https://pubsonline.informs.org/doi/10.1287/opre.2018.1774> <https://www.kellogg.northwestern.edu/faculty/bray/doc/marcello/appendix_marcello.pdf>

### 공개 synthetic material

공개 재현성 테스트용으로는 Joseph N. Cohen의 **Supply Chain Simulator**가 있다. 이는 Beer Distribution Game을 독립 구현한 synthetic/classroom simulator이며 코드와 인터페이스는 **CC0 1.0 Universal**로 공개되어 있어 복사·수정·재사용할 수 있다. 다만 산업 관측자료가 아니므로 외적 타당성 검증에는 사용할 수 없고, 계산 코드와 데이터 파이프라인의 mechanics를 확인하는 용도로만 적합하다. 저장소: `https://github.com/jncohen/supply-chain-simulation`. <https://github.com/jncohen/supply-chain-simulation>

따라서 권장 validation hierarchy는 다음과 같다. **첫째**, synthetic open data로 aggregation 및 variance-ratio 코드가 알려진 구조에서 맞는지 확인한다. **둘째**, TAKT 자체에서 matched downstream-demand/upstream-order 로그를 생성해 내부 구조적 검증을 한다. **셋째**, 공개문헌의 empirical magnitudes와 방향성만 외부 sanity check로 사용한다. 공개 real paired dataset을 찾지 못한 상태에서 M5 같은 sales-only dataset이나 일반 shipment dataset을 대체재로 쓰는 것은 사용자가 요구한 “paired sales and upstream orders” 검증이 아니다.

## TAKT에서 재현 가능한 비교 설계

### Null control과 주문배수 변환

order multiple 자체만 격리하려면 같은 downstream demand path \(D_t\)를 두 정책에 그대로 넣고 다른 모든 결정요인을 제거한 최소 실험을 먼저 두는 것이 좋다.

누적수요를
\[
C_t=\sum_{s=1}^{t}D_s
\]
라 하고 주문 위상 \(\phi\in\{0,\ldots,Q-1\}\)를 둔다. 순수 배수 반올림 주문을

\[
O_t(Q,\phi)
=
Q\left[
\left\lfloor\frac{C_t+\phi}{Q}\right\rfloor
-
\left\lfloor\frac{C_{t-1}+\phi}{Q}\right\rfloor
\right]
\]

로 정의할 수 있다.

\(Q=1\)이면 정확히
\[
O_t=D_t
\]
이므로 모든 정의 가능한 집계간격에서
\[
B(\Delta)=1
\]
이라는 **exact null control**을 얻는다. \(Q>1\)에서는 다른 forecast, trucking, lead-time, production lot effect 없이 order multiple만 들어간다. 이 구성은 기존 논문의 특정 정책을 그대로 복제한 것이 아니라, Potter & Disney가 연구한 fixed-multiple mechanism을 TAKT용으로 최소화한 재현 실험 설계다. 외부 문헌의 결과로 가장하는 것이 아니라 별도 시뮬레이션 검증으로 취급해야 한다. Potter & Disney의 fixed-multiple 설정은 이 분리의 이론적 근거를 제공한다. <https://www.sciencedirect.com/science/article/pii/S092552730500037X>

### 실제로 실행한 비교 예

이 보고서를 위해 위 정의를 사용해 작은 재현 실험을 실제로 실행했다. 이는 **출판된 실증결과가 아니라 방법 검증용 synthetic calculation**이다. horizon은 내부 Leipzig 길이와 맞춰 24,780 ticks, \(Q=8\)로 두었다. 개발 baseline은 tick당 평균 0.2 unit의 iid Poisson demand, held-out은 동일한 장기평균을 갖되 두 상태를 오가는 Markov-modulated Poisson demand로 두어 양의 시간상관을 만들었다. 주문 초기위상 \(\phi=0,\ldots,7\) 전체를 계산해 중앙값과 범위를 함께 보았다.

| 집계간격 | 시간 | iid baseline \(B(\Delta)\), 위상 중앙값 | 상관 held-out \(B(\Delta)\), 위상 중앙값 |
|---:|---:|---:|---:|
| 1 tick | 30초 | 7.854 | 6.173 |
| 10 | 5분 | 5.929 | 1.989 |
| 30 | 15분 | 2.753 | 1.293 |
| 60 | 30분 | 1.841 | 1.110 |
| 120 | 1시간 | 1.400 | 1.046 |
| 240 | 2시간 | 1.195 | 1.020 |
| 480 | 4시간 | 1.109 | 1.008 |
| 960 | 8시간 | 1.042 | 0.997 |

이 결과는 논문의 효과크기 추정치가 아니라 중요한 측정현상을 확인하는 smoke test다. 동일한 \(Q=8\)이라도 demand autocorrelation이 있으면 denominator의 aggregated variance가 빨리 커져 \(B(\Delta)\)가 1에 훨씬 빨리 접근한다. 이것은 Noblesse et al.의 “긴 관측 interval에서 amplification이 작아진다”는 해석 및 Yao et al.의 aggregation sensitivity와 방향이 일치한다. <https://ideas.repec.org/a/eee/ejores/v236y2014i2p534-547.html> <https://doi.org/10.1002/joom.1090?urlappend=%3Futm_source%3Dresearchgate.net%26utm_medium%3Darticle>

위상 민감도도 무시할 수 없다. iid case의 \(B(480)\)은 위상에 따라 약 0.974–1.236, held-out의 \(B(960)\)은 약 0.955–1.064였다. 따라서 horizon이 짧은 경우 하나의 arbitrary phase와 하나의 calendar boundary로 계산한 coarse-scale ratio가 1보다 조금 작거나 큰 것은 강한 증거가 아니다. 이것은 위 synthetic run에서 나온 내부 계산결과이지 문헌 숫자가 아니다.

### 본 시뮬레이션에 적용할 사전등록 절차

각 plant-item에 대해 동일 seed의 demand events를 저장하고, order-multiple 정책만 달리한 matched trace를 만든다. 가능하다면 \(Q=1\) 또는 “rounding off”가 구조적으로 허용되지 않을 경우 **현재 controller의 pre-rounding quantity \(x_t\)**를 counterfactual baseline으로 사용한다.

각 run마다 미리 정한 \(\Delta\)에서
\[
D_{k,\Delta}=\sum_{t\in W_{k,\Delta}}D_t,
\qquad
O_{k,\Delta}=\sum_{t\in W_{k,\Delta}}O_t
\]

를 만들고

\[
B_{s,Q}(\Delta)
=
\frac{\widehat{\operatorname{Var}}_k(O_{k,\Delta})}
     {\widehat{\operatorname{Var}}_k(D_{k,\Delta})}
\]

를 seed \(s\)마다 계산한다. 정책 비교는 raw ratio들을 서로 독립 표본으로 취급하는 대신 동일 seed에서

\[
\Delta B_s(\Delta)
=
B_{s,Q>1}(\Delta)-B_{s,Q=1}(\Delta)
\]

를 비교하는 것이 현재 프로젝트의 paired-seed 실험원칙과 일치한다.

aggregation window는 반드시 같은 경계로 자르고, 마지막에 완전하지 않은 window는 버리거나 사전에 정한 별도 규칙으로 처리한다. 서로 다른 정책에서 창 수가 달라지게 해서는 안 된다. 약 8.6일밖에 되지 않는 horizon에서는 8시간 또는 1일 단위로 갈수록 관측 window 수가 급격히 줄어 분산 추정이 불안정해진다. 따라서 30초–2시간 구간을 주 검증범위로 사전등록하고 4–8시간은 robustness로 보는 편이 더 타당하다. 이 후자의 범위 선택은 본 시뮬레이션의 짧은 horizon을 고려한 연구설계 판단이지 외부 표준은 아니다.

finite horizon에서는 시작 inventory position, backlog, pipeline order와 종료시 같은 상태를 함께 저장해야 한다. 특히 terminal backlog가 남은 정책과 그렇지 않은 정책을 동일하게 “누적 주문량”으로 비교하면 경계에서 flow conservation이 깨질 수 있다. 사용자 설명상의 “run 종료 시 open order의 tardiness가 0”이라는 잠정 ledger 문제도 경제평가에서 별도 보정해야 한다. 이는 variance amplification의 존재 여부에는 직접 필요한 조건이 아니지만, “\(Q\) 감소가 total cost를 개선한다”는 후속 결론에는 치명적인 censoring이 될 수 있다.

### 무엇이 이 방법을 반증하는가

이 접근은 반증 가능해야 한다. 다음 결과가 나오면 “주문배수가 TAKT에서 관측된 증폭의 주요 원인”이라는 가설을 기각하거나 최소한 약화해야 한다.

첫째, 동일 demand stream과 동일 controller 상태에서 \(Q>1\)만 켜는데도, fine-scale \(B(\Delta)\)가 \(Q=1\)보다 일관되게 높아지지 않고 그 차이가 seed 및 주문위상 변화보다 작다면 fixed-multiple mechanism은 실질적인 원인이 아니다. 이는 문헌상으로도 가능한 결과다. Noblesse et al.은 주문 크기 분산 자체가 항상 증폭되는 것은 아니라고 하고, Cachon은 시스템 집계수준에서 batching 효과의 방향이 정책 구조에 의존함을 보인다. <https://ideas.repec.org/a/eee/ejores/v236y2014i2p534-547.html> <https://pubsonline.informs.org/doi/abs/10.1287/mnsc.45.6.843?journalCode=mnsc>

둘째, calendar origin을 몇 tick씩 이동하거나 \(\phi\)를 phase-average했을 때 효과가 사라지면, 발견한 차이는 order multiple이라기보다 **window-boundary artifact**일 가능성이 높다.

셋째, 분석에 사용한 “order”가 실제 replenishment decision이 아니라 truck shipment, route bundle, 생산 lot 또는 plant consumption batch로 밝혀지면 이 검증은 질문 자체를 측정하지 않은 것이다.

넷째, 주요 \(\Delta\)에서 \(\operatorname{Var}(D_\Delta)=0\)이면 variance ratio 방식은 그 구간에서 검증 불가능하다. 그 구간은 “효과 없음”이 아니라 **undefined**로 처리해야 한다.

다섯째, 개발 iid case에서만 증폭되고 실제 수요와 비슷한 autocorrelation을 갖는 held-out demand에서는 효과가 seed·phase 불확실성과 구별되지 않으면, iid calibration을 실제 TAKT에 transfer해서는 안 된다.

마지막으로 **variance amplification 검증과 경제적 편익 검증은 별도 가설**이다. \(B(\Delta)>1\)을 확실히 보여도 \(Q\)를 줄이면 트럭 출발 횟수, 운전자 임금, 연료비, 적재효율, 재고, line-stop 위험이 동시에 변할 수 있다. Chen & Lee는 bullwhip 숫자만으로 비용효과를 판단하는 데 한계가 있음을 강조하고, Cachon은 batching/scheduling 변경이 variance와 total supply-chain cost를 서로 다른 방식으로 움직일 수 있음을 보여준다. 따라서 경제적 채택 여부는 현재 프로젝트의 paired identical-seed total-cost/OTIF judging contract로 별도 판정해야 한다. <https://onlinelibrary.wiley.com/doi/abs/10.1002/joom.1090> <https://pubsonline.informs.org/doi/abs/10.1287/mnsc.45.6.843?journalCode=mnsc>

## 근거의 강도와 TAKT에 대한 권고

**확립된 것.** 주문 batching은 고전적 bullwhip 원인 중 하나이며, fixed order multiple만으로도 변동이 생성될 수 있다. 연속검토 \((r,nQ)\)에서는 일정한 확률모형 아래 unit-through-window 주문분산이 downstream demand보다 커지고, 관측간격이 길어지면 그 증폭이 약화된다. 실증자료에서도 sales보다 orders/shipments가 훨씬 더 변동적인 사례가 다수 보고되어 있다. <https://www.sciencedirect.com/science/article/pii/S092552730500037X> <https://ideas.repec.org/a/eee/ejores/v236y2014i2p534-547.html> <https://pubsonline.informs.org/doi/10.1287/opre.2018.1774>

**조건부·논쟁적인 것.** “배수가 클수록 언제나 bullwhip이 더 크다”, “주문량 분산은 항상 demand-size 분산보다 크다”, “하나의 월간 variance ratio가 운영 bullwhip을 대표한다”는 주장은 일반적으로 성립하지 않는다. 주문자 수와 주문시점 정렬, 리뷰주기, demand autocorrelation, 관측창 및 측정대상에 따라 방향이나 크기가 달라질 수 있다. <https://ideas.repec.org/a/eee/ejores/v236y2014i2p534-547.html> <https://pubsonline.informs.org/doi/abs/10.1287/mnsc.45.6.843?journalCode=mnsc> <https://doi.org/10.1002/joom.1090?urlappend=%3Futm_source%3Dresearchgate.net%26utm_medium%3Darticle>

**현재 공개 증거의 공백.** 자동차 inbound logistics에서 동일 part/echelon/time 수준의 observed downstream demand와 actual upstream replenishment orders, 그리고 실제 order multiple \(Q\)까지 공개된 raw dataset은 이번 조사에서 **not found**다. 공개 자동차 연구는 production–sales 수준, 공개 grocery 연구는 논문 및 summary는 있으나 기업 raw data가 비공개인 경우가 많다. 따라서 TAKT의 \(Q\) 자체에 대한 수치 calibration은 외부 평균을 이식하기보다 내부 matched traces로 해야 한다. Bray & Mendelson의 자동차 연구와 Bray et al./Yao et al.의 grocery 연구는 방향성·측정법의 외적 비교자료로만 쓰는 것이 타당하다. <https://onlinelibrary.wiley.com/doi/abs/10.1002/joom.1090> <https://pubsonline.informs.org/doi/10.1287/opre.2018.1774> <https://doi.org/10.1002/joom.1090?urlappend=%3Futm_source%3Dresearchgate.net%26utm_medium%3Darticle>

| 우리 경우의 권고 | 근거가 되는 출처 |
|---|---|
| `order multiple`을 replenishment decision의 \(Q\)로만 정의하고 production batch·review batching·truck consolidation·shipment와 분리 | Potter & Disney (2006), DOI `https://doi.org/10.1016/j.ijpe.2004.10.018`; Noblesse et al. (2014), DOI `https://doi.org/10.1016/j.ejor.2014.01.058` <https://www.sciencedirect.com/science/article/pii/S092552730500037X> <https://ideas.repec.org/a/eee/ejores/v236y2014i2p534-547.html> |
| 단일 bullwhip 값 대신 \(B(\Delta)=Var(O_\Delta)/Var(D_\Delta)\)를 30초–수시간의 여러 \(\Delta\)에서 보고 | Noblesse et al. (2014); Chen & Lee (2012), DOI `https://doi.org/10.1287/opre.1120.1074`; Yao et al. (2021), DOI `https://doi.org/10.1002/joom.1090` <https://ideas.repec.org/a/eee/ejores/v236y2014i2p534-547.html> <https://onlinelibrary.wiley.com/doi/abs/10.1002/joom.1090> |
| \(Q=1\) 또는 pre-rounding order를 null control로 하고 동일 demand stream·seed로 paired 비교 | Potter & Disney (2006)의 fixed-multiple mechanism; 프로젝트의 paired-seed 원칙과 결합 <https://www.sciencedirect.com/science/article/pii/S092552730500037X> |
| demand autocorrelation을 보존한 held-out case를 반드시 추가 | aggregation 결과가 autocovariance와 관측간격에 의존하며 empirical bullwhip도 aggregation-sensitive함 <https://doi.org/10.1002/joom.1090?urlappend=%3Futm_source%3Dresearchgate.net%26utm_medium%3Darticle> <https://ideas.repec.org/a/eee/ejores/v236y2014i2p534-547.html> |
| 분모 variance가 0이면 ratio를 `undefined`로 두고 \(\Delta Var\)를 보조 보고 | Potter & Disney의 deterministic-demand 사례에서 주문분산이 0이 아닐 수 있음 <https://www.academia.edu/24299928/Bullwhip_and_batching_An_exploration> |
| 시작/종료 inventory position·backlog·pipeline을 기록하고 incomplete terminal windows를 사전 규칙으로 처리 | continuous-review order process는 inventory position과 backlog 상태에 의해 정의됨; 짧은 horizon에서는 경계가 관측 flow를 왜곡할 수 있음 <https://ideas.repec.org/a/eee/ejores/v236y2014i2p534-547.html> <https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Cachon_ms_demvar.pdf> |
| 공개 synthetic 자료는 계산 검증에만 사용하고 empirical calibration으로 취급하지 않음 | Cohen Supply Chain Simulator는 CC0 synthetic classroom implementation임 <https://github.com/jncohen/supply-chain-simulation> |
| \(B>1\) 검증과 cost/OTIF 개선 검증을 분리하고, 경제효과는 현재 paired-seed judging contract로 별도 판정 | Chen & Lee (2012); Cachon (1999) <https://onlinelibrary.wiley.com/doi/abs/10.1002/joom.1090> <https://pubsonline.informs.org/doi/abs/10.1287/mnsc.45.6.843?journalCode=mnsc> |
