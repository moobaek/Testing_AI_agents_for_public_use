---
id: Q109-webgpt-critic
question_id: Q109
domain: logistics
source: webgpt-critic
title: 상류 보충에 값을 매기는 재고 보호(커버리지) 점수
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q109 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q109 반대 증거 연구 보고서 — 결품 검열을 고쳐도 상류 보충 배차는 실패할 수 있다

- 조사일: 2026-11-29 (KST)
- 대상: TAKT 자동차 인바운드 물류 이산사건 시뮬레이터, 상류 부품 공장의 보충 우선순위 및 적재량.
- 기존 종합 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q109/webgpt.md (master에서 GitHub로 조회, blob a3fce71d0a11ef5ad3281b8fd858ca0c531f07e7). 해당 보고서의 BOM 전개, Kaplan–Meier, 보호기간, 단계별 목표, ETA, 분기비용 및 열린 작지 보정 설명은 전제로 두고 반복하지 않는다. 아래는 그 방법들이 실패하는 조건을 검토한 별도 시각이다.
- 방식: Deep Research 없이 일반 웹 검색, 출판사 공개 초록·저자 원고·기관 자료 확인. 이 보고서의 추가 핵심 논문은 기존 보고서에서 열거한 URL과 다른 문헌을 우선했다.
- 증거 등급: **확립(조건부 정리/산술)**, **수치실험(논문 안의 모형 비교, 현장 실측 아님)**, **현장 사례/준실험**, **프로젝트 제안(미실행)**, **not found(확인하지 못함)**. 반대 결론을 보여주는 비교 연구를 독립 재현 실패로 둔갑시키지 않는다.
- 범위: 프로젝트 제공 조건에서 추론한다. 해당 시뮬레이터 코드·운송 원시로그를 이번 조사에서 실행하거나 실측하지 않았다. 따라서 내부 효과 크기는 not found. 판별 마진·실험 수치 중 제안값은 사용자 승인값이 아니다.

## 0. 결론: 수요 복원, 목표 재고, 운송 가치가 각각 틀릴 수 있다

결품으로 소비율이 낮아진 현상을 보정하는 방향은 합리적이다. 그러나 아래 세 개의 가설을 독립적으로 기각할 수 있어야 한다.

| 가설 | 반대 증거 | 우리 쪽 판단 |
|---|---|---|
| 검열 기록을 충분히 모으면 잠재 수요를 정확히 복원한다 | 과거 주문량이 낮아 목표 분위수를 관측할 수 없다면 무한 표본에서도 최적 결정에 도달할 수 없는 경우가 존재한다. | 정확한 작지 정보가 있으면 계측으로 해결하되, 없으면 식별 가능성을 따로 검사한다. https://arxiv.org/html/2412.01763 |
| 정확한 평균·분산으로 단계별 base-stock을 계산하면 서비스 목표를 만족한다 | 알려진 분산과 추정된 평균의 차이, 예측오차 상관, 공급 제약 및 모델 종류가 결과를 바꾼다. | 점 추정 목표를 보장으로 취급하지 않는다. https://doi.org/10.1016/j.ejor.2016.06.035 ; https://doi.org/10.1287/opre.1070.0471 |
| 정해진 목표 재고를 가급적 빨리 전량 채우면 네트워크 운송비·정지비가 개선된다 | 유한기간 생산·배송 최적화에서 order-up-to 강제 정책의 비용비가 무한대로 커질 수 있다는 최악 사례가 있다. | 목표는 후보 생성의 참고값이며 전량 적재를 강제하지 않는다. https://doi.org/10.1016/j.cor.2011.03.002 |

핵심 권고는 **기존의 과소 소비 보정을 없애자는 것이 아니라, 보정 신뢰도를 드러내고 목표 재고 강제를 제거하며, 반대 사례에서 손실이 발생하는지를 먼저 시험하자는 것**이다. 문헌에서 증명한 소매 단일품목 정리와 자동차 복수부품 조립의 성능은 별개다. 다음의 반례 중 하나가 성립하면 해당 점수의 일반적 최적성 주장은 기각한다. 실제 전체 판에서의 유용성은 별도 성능 계약으로 판정한다.

## A. 결정·관측의 실패 경계

### A1. 같은 0 소비에도 서로 다른 네 가지 세계가 있다

프로젝트의 정의: 트럭은 허브/공급사, 상류 부품 공장, 조립 공장을 이동한다. 30초가 1틱이고, 24,780틱은 8.604166… 달력일(1일=2,880틱)이다. 조립에는 배치당 모든 필수 자재가 필요하며, 정지 비용은 자재 부족과 수요 등 해당 조건이 만족되는 매틱에 발생한다. 지각비는 기존 장부에서 완료 이벤트에만 기록된다. 이들은 사용자 제공 조건 및 프로젝트 브리프이며 독립 현장 실측이 아니다.

정의: t에서 하나의 트럭 행동 a=(출발지, 목적지, 품목별 수량, 경로, 하역 완료 예정시간)를 지금 할지, 보류하거나 다른 행동 b를 할지 결정한다. I_ik는 공장 i의 품목 k 사용 가능 재고[개], X_ik는 현재까지 확정된 입고/예약의 상태[개 및 tick], G_ik는 아직 충족되지 않은 작지 기반 자재 요구[개], Y_ik는 실제 소비[개/구간], D_ik는 독립적으로 정의한 잠재 신규 요구[개/구간], z는 라인 상태와 제품 믹스다. d^*와 미래 실현값은 평가용이지 정책 입력이 아니다.

| Y=0이 기록된 원인 | 관측의 의미 | 잘못된 보정의 방향 |
|---|---|---|
| 품목 k 자체가 부족하고 실제 대기 작지가 존재 | D나 미충족 요구가 양수일 수 있음 | 그대로 쓰면 과소 |
| 품목 k는 충분하지만 타품목이 부족 | 배치의 공동 소비가 중지됨 | k 자체 부족으로 간주하면 잘못된 위치에 재고 |
| 라인 정비·도크/설비 병목·작업자 부재 | 잠재 제품 수요와 단기 실행 가능한 생산량이 다름 | 정상 속도를 그대로 대입하면 과대 |
| 주문 취소·휴무·제품 믹스 변경으로 수요 없음 | 0이 진짜 수요 0일 수 있음 | 모든 0을 검열로 처리하면 과대 |

이는 배치 시작 규칙에서 도출한 프로젝트 분류다. 일반 소매에서도 관측 검열 표시의 유무가 학습 문제를 바꾼다는 이론 근거: Omar Besbes, Alp Muharremoglu (2013), *On Implications of Demand Censoring in the Newsvendor Problem*, Management Science 59(6), 1407–1424, https://doi.org/10.1287/mnsc.1120.1654 .

반대 관점에서는 단일 보정률 대신 적어도 다음 정보가 t에 알려져 있었는지를 기록한다.

| 데이터 | 실패를 드러내는 검사 |
|---|---|
| visible_at, order_id, operation_id, batch_id, BOM version, remaining_qty, cancellation | 미래 작지 또는 이미 완료·취소된 요구를 사용하지 않았는가 |
| blocked_reason, missing_item_set, demand_exists, line_free, shift, actual_issue | 품목 자체 부족과 타품목 부족, 실제 무수요가 구분되는가 |
| source available, committed receipt, ETA interval, dock reservation, truck legal availability | 주문되었지만 제때 입고하지 못하는 양을 즉시 가용으로 처리했는가 |
| inventory decision threshold, forecast version, prediction origin | 정책이 만든 과거 검열 경계와 미래를 모르는 예측을 구분하는가 |
| effective_capacity, downstream orders and already allocated WIP | 잠재 수요, 이번 보호기간 내 실행 가능량 및 장기 미충족량을 혼동했는가 |

제안하는 정보 구분은 다음과 같다.

$$
\mathcal F_t^{obs}\subseteq\mathcal F_t^{sim},\qquad
a_t=\pi(\mathcal F_t^{obs}).
$$

시뮬레이터 내부 상태 중 미래의 무작위 실현, 공개되지 않은 작지와 미래 장애는 제외한다. 이미 생성되어 현실의 작업자에게 공개될 계획과 사후 생성 사건을 구별한다. 계측 필드 자체가 기존 엔진에 구현되어 있는지 여부: not found.

### A2. 검열을 보정한 평균만으로는 부족하다 — 식별 불가능의 손계산

**확립(정의로부터의 반례).** 단일품목, 한 기간, 부분 충족, 추가 입고 없음의 가상 모형에서 역사적 공급한도가 A=10개이고 Y=min(D,A)라고 하자. 두 세계 D=11 및 D=100은 매번 Y=10, 결품 표시=1로 동일하게 관측된다. 무한히 많은 동일 기록으로도 둘을 구분할 수 없다.

| 세계 | 역사적 공급한도 | 관측 소비 | 잠재 요구량 | 단위비용 양수일 때 단일기간 완전정보 최적량 |
|---|---:|---:|---:|---:|
| L | 10 | 10 | 11 | 11 |
| H | 10 | 10 | 100 | 100 |

모든 수치는 논문 실측치가 아닌 반례 입력이다. 현재 공급량 10을 분모·분자로 적절히 보정하더라도 추가 요구 1과 90 중 어느 쪽인지 데이터만으로는 결정할 수 없다. 제조에서 BOM/작지 잔량이 알려져 두 세계를 분리할 수 있다면 이 반례의 정보 부족은 사라진다. 따라서 통계 추정기와 실제 요구 기록을 동일한 문제로 취급하지 않는다. 해당 비식별 문제를 일반화한 연구: Chamsi Hssaine & Sean R. Sinclair, *The Data-Driven Censored Newsvendor Problem*, arXiv:2412.01763 (최초 2024, 저자 홈페이지에 Management Science 2026으로 표기), https://arxiv.org/abs/2412.01763 ; https://arxiv.org/html/2412.01763 ; https://seanrsinclair.github.io/index.html . 출판 DOI로 검색된 https://doi.org/10.1287/mnsc.2024.09021 은 직접 열기 실패하여 아래 정리·수치 인용은 공개 원고 기준이다.

## B. 표준 방법의 실패와 성립 범위

### B1. 검열 우도나 Kaplan–Meier는 관측되지 않은 꼬리를 마술처럼 복원하지 못한다

**확립(명시된 모형의 조건부 결과).** Hssaine & Sinclair의 공개 원고 §2–3은 오프라인의 외생적·고정된 과거 주문량, 독립 동일분포 수요, 주문량과 수요의 독립, 한 기간 newsvendor 비용을 가정한다. q는 주문량[개], D는 수요[개], b는 미충족 1개 비용, h는 잔량 1개 비용(둘 다 비용/개), G는 D의 누적분포, λ는 역사적 최대 주문량, M은 최적 주문량에 대한 알려진 상계(허용 주문량의 상한, 개)다. x^+=max(x,0).

$$
C_G(q)=E_G[b(D-q)^++h(q-D)^+],\qquad
\rho={b\over b+h},\qquad
q^*_G=\inf\{q:G(q)\ge\rho\}.
$$

관측 가능 경계 λ 미만에서만 같은 분포들을 모은 집합과 minimax regret은 다음과 같다.

$$
\mathcal P(\lambda;G)=\{F\in\mathcal G:F(x)=G(x)\ \forall x<\lambda\},
$$

$$
\Delta=\inf_{0\le q\le M}\sup_{F\in\mathcal P(\lambda;G)}
[C_F(q)-C_F(q_F^*)].
$$

이 논문의 분포 클래스 및 상한 조건 아래, p=G(λ−)=Pr(D<λ)라 할 때 정리 3.4는 다음과 같은 경계를 준다.

- p≥ρ이면 Δ=0이고 관측 가능한 분위수로 최적 결정이 가능하다.
- p<ρ이고 M>λ이면 Δ>0으로 최악 분포에서 피할 수 없는 손실이 남는다. 이때 원고의 minimax 해 및 손실:

$$
q^\Delta={bM+h\lambda-(b+h)pM\over (b+h)(1-p)},
$$

$$
\Delta={h[b-(b+h)p](M-\lambda)\over(b+h)(1-p)}.
$$

p는 무차원, q와 λ,M은 개, Δ는 한 기간 비용이다. M=λ일 때의 퇴화 경우와 분포 클래스 가정을 확인해야 한다. q^Δ를 자동차 부품 보충량으로 바로 대입하라는 뜻이 아니다. 해당 비용은 미충족 개수에 선형인데, 우리 장부의 정지비는 시간·공동 BOM·후속 운송에 의해 결정되고 지각비는 작지 수량×시간이다. 따라서 우리 프로젝트의 b/h를 정지비율 54% 또는 지각비율 32%로 대체하는 것은 단위부터 맞지 않는다. 출처: Hssaine & Sinclair, 위 원고 식 (1)–(9), 정리 3.4 및 따름정리 3.5, https://arxiv.org/html/2412.01763 .

**수치실험의 반대 방향도 중요하다.** 같은 연구의 §6.3은 식별이 가능한 경우 KM 또는 censored SAA가 강건 RCN 계열보다 나은 경우를 보여 준다. b=3,9,49, h=1의 조건에서 식별된 품목은 각각 83%, 66%, 49%였다. 식별 불가이면서 b=49일 때 KM·censored SAA의 평균 초과 regret(불가피한 Δ를 제외)이 26 이상, RCN 계열은 1.89였다. 반면 식별 가능한 품목에서 KM/censored SAA의 평균 regret은 1.3 이하였고 RCN은 더 컸다. 이것은 해당 연구의 소매 자료 전처리와 가정에 따른 비용 척도이지 자동차 공장의 비용이나 개선율이 아니다. 특히 높은 결품비 때문에 오히려 더 높은 분위수가 필요해지고 식별이 어려워질 수 있다는 점이 중요하다. 원고 §6.3.3, Figure 10: https://arxiv.org/html/2412.01763 .

**검열 표시의 가치와 한계.** Besbes & Muharremoglu (2013)는 수요의 연속형/이산형 여부에 따라 탐색의 필요성이 달라지며, 이산형에서 미충족 판매 발생 표시가 추가로 있으면 적극 탐색 필요성이 크게 줄어드는 조건을 분석한다. 이는 왜 작지 단위 결품 표시를 남겨야 하는지 지지하지만, 모든 품목의 미충족량 자체를 알 수 있다는 보장은 아니다. https://doi.org/10.1287/mnsc.1120.1654 .

**새로운 반대 증거(연구 원고).** Rachitesh Kumar & Omar Mouchtaki (2026), *What is the Value of Censored Data? An Exact Analysis for the Data-driven Newsvendor*, SSRN/arXiv 사전공개, https://ssrn.com/abstract=6244838 ; https://arxiv.org/abs/2602.16842 . 여러 검열 경계에 대한 유한 표본 regret 분석으로, 일부 높은 재고 수준에서 의도적인 관측 기회를 마련하면 KM의 최악 보장이 개선되는 조건을 제시한다. 저자 원고의 주장이지 별도 자동차 실증은 아니며 전문 HTML 열기 404로 상세 정리 독립 확인은 not found. 이 원고에서 언급한 개선 최대치 등을 현장 효과로 인용하지 않는다.

**프로젝트 반증 검사.** 모든 표본이 결품이거나 보려는 분위수 이전의 실수요를 관측한 표본이 극히 적으면 추정기의 꼬리값을 '정확'으로 반환하지 않는다. `known_from_orders`, `identified_from_data`, `model_extrapolated`, `not_identified`를 별도 상태로 둔다. λ는 단일 소매 모형의 역사적 주문 상한이지 자동차 공장의 최대 현재고라고 단순 치환할 수 없다. 타부품 및 설비 조건이 포함된 유효 관측 경계를 정의할 수 없는 품목은 해당 정리 적용 자체가 not found로 처리한다. 실제 생산을 일부러 멈추거나 무분별하게 재고를 쌓는 탐색 대신 독립적으로 생성한 시뮬레이션 요구를 평가자에게만 공개해 검증한다.

### B2. 노출시간 보정의 선택편향 — '정상 가동할 때의 평균'은 미래 요구 평균이 아니다

**확립(조건부 기대값 항등식).** E=1을 해당 기간에 모든 필수 투입품이 공급되어 요구량 D가 정확히 관측 가능한 상태라고 하자. p_e=Pr(E=1). 동일 상태 z 안에서도

$$
E[D|E=1,z]-E[D|z]={\operatorname{Cov}(D,E|z)\over P(E=1|z)}
$$

이다. 이는 E가 0/1일 때 직접 유도된다. 따라서 정상 노출만 모은 평균의 편향 부호는 고정되지 않는다. 수요가 큰 날 더 자주 결품이면 음의 공분산이고 과소추정; 계획 증산 구간에 재고를 우선 할당하여 그때만 관측된다면 양의 공분산이고 과대추정도 가능하다. P(E=1|z)=0인 층은 해당 평균으로 식별할 수 없다. 관측 결품 여부와 데이터 정보량이 결정에 영향을 준다는 관련 근거: https://doi.org/10.1287/mnsc.1120.1654 ; https://arxiv.org/html/2412.01763 . 항등식은 본 보고서의 도출이다.

인공 사례(1기간 단위, 모든 숫자는 설계): 수요 10개인 5기간은 전량 공급, 수요 50개인 5기간은 타부품 부족으로 생산 0. 정상 노출 보정은 10개/기간, 진짜 전체 평균은 30개/기간이다. 반대로 수요 50인 기간만 공급한다면 정상 노출 평균 50이고 전체 평균 30이다. 상태 분할을 추가해도 고수요 상태가 전부 검열되면 표본을 더 모으는 것만으로 해결되지 않는다.

**실패의 진단:** 보정이 개선되어도 이는 실제 소비 예측에만 좋은 것인지 독립 자재 요구 예측에 좋은 것인지 구분한다. 기존 dispatch가 만든 노출 표본을 같은 정책에서 계속 얻는 것이 더 나은 정책의 반사실 수요까지 대표한다는 보장은 not found. 타부품 결품을 단일품목의 right-censoring(실제 소비가 min(D,I))으로 처리하는 모형은 구조적으로 틀릴 수 있다. BOM이 있어도 동일 재료의 여러 제품 선택과 우선순위가 바뀌면 그 시점의 '실행할 생산'은 내생적이다.

### B3. 안전재고의 고전적 제곱근 법칙은 수요를 바르게 복원한 뒤에도 실패한다

**확립 및 수치실험.** Dennis Prak, Ruud Teunter, Aris Syntetos (2017), *On the calculation of safety stocks when demand is forecasted*, European Journal of Operational Research 256(2), 454–461. https://doi.org/10.1016/j.ejor.2016.06.035 ; 저자 원고 https://orca.cardiff.ac.uk/id/eprint/92130/1/OnTheCalculationOfSafetyStocks.pdf . 수요 자체가 iid여도 공통으로 추정한 수요 평균의 오차가 미래 각 기간에 중첩되므로 리드타임 전체 예측오차를 단기 예측오차 분산의 합으로 계산하면 잘못된다는 결과다.

독립 과거 n개 관측으로 평균 \hat\mu를 계산하고 미래 L기간의 수요 D_j가 동일한 iid 분포(평균 μ, 분산 σ²)를 따른다는 단순한 경우를 생각하자. n,L은 기간 수, D_j는 개/기간, σ²는 해당 기간의 수요량 분산[개²]이다. e_j=D_j-\hat\mu, \operatorname{Var}(\hat\mu)=σ²/n.

$$
\operatorname{Var}\!\left(\sum_{j=1}^{L}e_j\right)
=\sum_j\operatorname{Var}(e_j)+2\sum_{j<k}\operatorname{Cov}(e_j,e_k)
=L\sigma^2+{L^2\sigma^2\over n}.
$$

반면 고정 평균인 것처럼 계산하면 Lσ², 1기간 예측 MSE만 더하면 Lσ²(1+1/n)이다. L>1에서 두 방법 모두 공통 평균의 오차를 놓친다. 이 식은 해당 논문의 논리를 단순 표본평균 모형으로 다시 유도한 것이다. 정상·iid 및 일정 L의 가정이 깨지는 경우 위 보정 계수도 일반적으로 맞지 않는다.

예시(인공 값): L=4, n=8이면 정확 분산 6σ², 단순 수요분산법 4σ², 단기 MSE법 4.5σ². 동일 정규 분위수 배수를 사용한다면 정확 안전재고/단순 안전재고의 비는 sqrt(6/4)≈1.225이다. 이는 22.5% 증가라는 산술이지 현장 권장치가 아니다.

논문 Fig. 1의 수치: 정규수요 μ=10(추정 대상), σ=2(알려짐), L=4, 목표 cycle service 95%, 1,000,000회 반복 설정에서 8개의 과거 관측으로 SMA를 계산하면 단기 MSE 접근은 약 92%, 수요분산법은 약 89% 서비스였다. 초록은 안전재고가 최대 30% 낮거나 서비스 수준이 목표보다 최대 10% 낮을 수 있다고 보고한다. 수치의 조건은 위 논문이며 해당 수치를 TAKT 정시율 pp에 대입할 수 없다. https://orca.cardiff.ac.uk/id/eprint/92130/1/OnTheCalculationOfSafetyStocks.pdf .

추가 연구: M. Zied Babai, Dai Yong, Li Qinyun, Aris Syntetos & Wang Xun (2022), *Forecasting of lead-time demand variance: Implications for safety stock calculations*, European Journal of Operational Research 296(3), 846–861, https://doi.org/10.1016/j.ejor.2021.04.017 . 확률적 리드타임·자기상관 수요를 모형화하여 양의 자기상관에서 고전식의 열등성을 비교한다(공개 초록 확인). 반대로 평균·분산을 실제로 알고 미래 수요 오차가 독립이고 일정한 리드타임이라면 Lσ²는 정확하다. 그러므로 모든 품목에 30% 일괄 가산하는 것도 틀린 규칙이다.

**우리 실험:** 30초 틱 수가 많다고 독립 수요 표본이 많다고 주장하지 않는다. 한 배치가 반복해서 막힌 틱은 같은 사건의 연속이다. 보호기간에 해당하는 예측 시작점 t에서 실제 합계와 예측 합계의 오차를 직접 계산한다. 같은 주문·교대조·판을 중복해서 독립 표본으로 취급하지 않고 시드/작지 블록별로 요약한다. 직접 예측오차 분포와 위 단순식을 나란히 평가하고, 보류판의 분위수 도달률이 맞지 않으면 고정 z-score 방식을 기각한다.

### B4. Base-stock은 계산하기 쉬운 정책이지, 모든 동학에서 최적 정책은 아니다

**반대 이론 및 수치실험.**

- Paul Zipkin (2008), *Old and New Methods for Lost-Sales Inventory Systems*, Operations Research 56(5), 1256–1263, https://doi.org/10.1287/opre.1070.0471 . 양의 고정 리드타임과 확률 수요·유실수요를 가진 이산기간 문제의 휴리스틱 비교에서 표준 base-stock이 나쁜 성능을 보였다는 논문이다. 개별 수치표 원문 접근은 not found, 따라서 특정 비용 증가율은 인용하지 않는다.
- Søren Glud Johansen (2001), *Pure and modified base-stock policies for the lost sales inventory system with negligible set-up costs and constant lead times*, International Journal of Production Economics 71, 391–399, https://doi.org/10.1016/S0925-5273(00)00136-5 . 일정 리드타임, Poisson 수요, 유실수요 사례에서 pure policy 대신 연속 발주 사이 최소 시간 제한을 둔 수정 정책이 개선될 수 있음을 비교한다.
- Ganesh Janakiraman & Robin O. Roundy (2004), *Lost-Sales Problems with Stochastic Lead Times: Convexity Results for Base-Stock Policies*, Operations Research 52(5), 795–803, https://doi.org/10.1287/opre.1040.0130 . 주문 순서 역전이 없는 리드타임 과정에서 S에 대한 비용의 볼록성을 증명하지만 이 정책 클래스가 일반 전체 최적이 아님을 명시한다. 즉 S를 잘 최적화했다는 것과 정책 구조의 최적성은 다르다.
- 반대 방향의 조건: Shilin Yuan, Jiameng Lyu, Jinxing Xie & Yuan Zhou (2024), *Asymptotic optimality of base-stock policies for lost-sales inventory systems with stochastic lead times*, Operations Research Letters 57, 107196, https://doi.org/10.1016/j.orl.2024.107196 . 해당 모형에서 개당 유실 패널티/보유비 비율이 커질수록 최적 base-stock 비용/전역 최적 비용이 1로 수렴하는 결과다. 큰 비용비를 가정한 점근 결과이며, 어느 유한 비용비에서 우리 장부에 적용 가능한지: not found.

우리 제조 판에서 unmet work는 영구적으로 사라지는 소매 lost sales와 달리 대기하다가 처리될 수 있다. 위 결과는 base-stock을 무조건 버릴 이유가 아니라, 보류량·배치·파이프라인 시간·정지 시간의 비용 구조를 바꾸면 최적성 정리가 따라오지 않는다는 경고다. 결정 t의 재고 포지션 P=I+O-B[개]와 목표 S[개]에서 q=(S-P)^+를 자동 결정하면 남아 있는 입고들의 서로 다른 ETA나 다른 필수 품목 부족을 모두 하나의 수량에 압축한다. 최적 S를 추정하는 것만으로 이 정보 손실은 없어지지 않는다. 관련 구체적 연구: R.M. Hill (2007), *Continuous-review, lost-sales inventory models with Poisson demand, a fixed lead time and no fixed order cost*, European Journal of Operational Research 176(2), 956–963, https://doi.org/10.1016/j.ejor.2005.10.027 .

### B5. 재고 목표를 반드시 채우는 Order-up-to 규칙에 대한 직접 반례

**확립(조건부 최악 사례).** Claudia Archetti, Luca Bertazzi, Giuseppe Paletta, Maria Grazia Speranza (2011), *Analysis of the maximum level policy in a production-distribution system*, Computers & Operations Research 38(12), 1731–1746, https://doi.org/10.1016/j.cor.2011.03.002 ; 저자 학회 자료 https://www.uv.es/route2011/Archetti.pdf . 논문은 생산시설에서 여러 수요지로 유한기간 차량 배송을 수행하며 생산·재고·경로 비용을 최소화한다. 수요는 알려진 시변 수요, 차량 용량 및 각 수요지 재고 한도가 존재한다.

방문 시 사용 가능 재고 I, 최대 허용량 S라 하면:

$$
\text{OU: }q=S-I,\quad
\text{ML: }0\le q\le S-I.
$$

OU(order-up-to)에서는 방문할 때 반드시 최대치까지 채우지만 ML(maximum-level)에서는 제한 아래 부분배송을 허용한다. 둘 다 동일 방문·재고·차량 제약을 만족하도록 비교한다. ML의 가능해 집합은 OU를 포함하므로 최소 비용에 대해 C^*_{ML}≤C^*_{OU}다. 연구가 보인 더 강한 결과는 해당 생산배송 문제의 worst case에서 C^*_{OU}/C^*_{ML}이 무한대로 커질 수 있다는 것이다(양의 분모 비용 사례). 평균적으로 무한한 손실이 발생한다는 뜻은 아니다. 논문의 최악 사례와 우리 시뮬레이터의 실제 손실 크기를 구분한다. 위 DOI 및 저자 자료 1절.

**우리의 구체 반례(인공 입력):** 한 트럭의 동일 경로 적재 한도가 10개, 상류 A의 부족 목표 10개, 조립 B의 긴급 부족 1개. A의 재료는 다른 부품 부족으로 평가 구간 내 사용 불가이고 B는 1개만 오면 즉시 배치 시작한다. A에 10개를 전량 채우면 B에 실을 자리가 없다. A 9+B 1을 허용하면 B 정지를 줄이고 A 목표 부족 1만 남긴다. A 소비가 복원되어 목표가 정확하더라도 전량 채우기 제약은 잘못될 수 있다. 단위가 다른 품목이면 차량의 질량/부피/팔레트 환산을 적용한다. 이 예에서 정확한 절감액은 B의 정지 단가와 시간, 운송 비용의 설정에서 산출해야 하며 현장 값은 not found.

반대 조건: 적재 용량이 충분하고 다른 방문을 밀어내지 않으며 이후 추가 공급이 확실히 더 비싸고 과잉보유 비용이 작다면 큰 배송이 더 나을 수 있다. 이는 위 논문이 ML 가능해 안에 OU가 포함된다는 사실과 일치한다. OU를 금지할 필요도 없다. 목표를 정책 제약이 아니라 상한 또는 소프트 패널티로 두고 수량 후보를 비교하자는 제안이다.

### B6. 다단계 목표 모델의 비교 결과는 일치하지 않는다 — 작은 차이, 큰 차이, 반대 승자

**수치실험의 상충(독립 재현 실패는 아님).**

| 연구 | 비교 환경 | 보고된 결과 | 반대 증거로 읽는 법 |
|---|---|---|---|
| Steffen Klosterhalfen & Stefan Minner (2010), International Journal of Logistics Research and Applications 13(2), 99–120, *Safety stock optimisation in distribution systems: A comparison of two competing approaches* | 2단계 유통망, stochastic-service vs guaranteed-service | 두 접근 비용차는 최대 4% 정도, 내부 창고 서비스 수준이 우수성의 지표 | 복잡한 모델 도입의 효과가 작을 수 있음; GSM은 중간 유연성 비용·큰 처리시간·높은 소매 서비스의 특정 조건에서 우세 | 
| Niels De Smet, El-Houssaine Aghezzaf & Bram Desmet (2019), International Journal of Production Research 57(13), 4148–4165 | 창고 1개·소매 2개, 확률 리드타임, 설치재고 (R,Q), 주문·보유·유연성 비용 | GSM이 사례의 80% 초과에서 SSM보다 우수, 평균 총비용 개선 약 10% | 모형 변경으로 차이가 커지며 모든 사례에서 우수하다는 뜻은 아님 |

출처: 2010 https://doi.org/10.1080/13675560903557866 ; 기관 서지/접근 https://orbilu.uni.lu/handle/10993/30924 . 2019 https://doi.org/10.1080/00207543.2018.1518606 ; https://www.tandfonline.com/doi/full/10.1080/00207543.2018.1518606 . 두 논문의 비교 조건이 달라 재현 실패를 입증하지 않는다. 2010의 4%와 2019의 10%는 평균과 최댓값의 차이도 있으므로 직접 빼지 않는다.

GSM에서 약속 서비스 시간이나 리드타임을 확정적으로 취급하는 경우와 SSM의 확률적 서비스 가정은 다르다. 우리의 가용 차량, 하역 대기, 법정 휴식, 생산 부족으로 ETA가 달라지는 상태에서 창고 내부 서비스 보장이 현실화되는지 측정해야 한다. 정확한 다단계 조립·차량 법규·틱별 정지비·유한판 종료 장부가 모두 동일한 비교: not found.

### B7. MRP/BOM 요구량은 좋은 계측원이나, 잘못된 계획을 그대로 상류에 확산할 수도 있다

**실제 연구의 부정적 결과.** Joseph D. Blackburn, Dean H. Kropp & Robert A. Millen (1986), *A Comparison of Strategies to Dampen Nervousness in MRP Systems*, Management Science 32(4), 413–429, https://doi.org/10.1287/mnsc.32.4.413 . 롤링 계획기간 및 로트 크기로 인해 발생하는 계획 불안정성에 대해 다섯 전략을 시뮬레이션 비교했다. 원인이 롤링 계획기간에 따른 결정 변화일 때 안전재고 및 lot-for-lot 방식이 비용 효율적이지 않았고, 계획 동결·변경비용 전략이 대부분 조건에서 우세했다. 수요 또는 공급의 확률적 불확실성이 일으키는 불안정성은 이 연구의 해당 비교 범위에서 제외되었다. 즉 계획이 흔들리는 상황에 재고만 더 넣는 처방은 실패할 수 있다.

Hau L. Lee, V. Padmanabhan & Seungjin Whang (1997), *Information Distortion in a Supply Chain: The Bullwhip Effect*, Management Science 43(4), 546–558, https://doi.org/10.1287/mnsc.43.4.546 . 주문을 상류 수요 신호로 사용하는 과정에서 수요 신호 처리, 공급 부족 시 주문 전략, 묶음 주문, 가격 변동 등이 증폭을 만들 수 있음을 분석했다. 본 프로젝트의 실제 불휩 계수는 not found.

단계 i에서 기간별 신규 순발주량 Q_i, 독립 하류 실제 외생 요구 D를 같은 제품 환산 단위·같은 기간으로 비교할 때 다음을 진단량으로 제안한다.

$$
BW_i={\operatorname{Var}(Q_i)\over\operatorname{Var}(D)}.
$$

BW>1은 분산 증폭이다. Q_i와 D가 동일 단위가 되도록 BOM 및 산출수율을 환산하고 Var(D)=0이면 비율은 NA, 분자 분산 자체를 보고한다. 보충 lot 크기 또는 선행 수요 때문에 증폭이 정당할 수 있어 이것만으로 실패를 선언하지 않는다.

인공 사례: 조립에 순 20개가 필요한데 재고 부족 때문에 이미 20개짜리 상류 작지를 열어두었다. 다음 틱에 BOM 전개기가 동일한 20개를 또 신규 요구로 올리면 상류의 잠재 요구가 40개로 부풀려진다. 이는 수요가 검열된 문제가 아니라 중복된 발주·계획 신호 문제다. 반대로 신규 수요가 실제로 20개 추가 발행되었다면 40개가 맞다. request_id 및 계획 버전을 보존하지 않으면 두 경우를 구별할 수 없다.

**반대 조건:** 신규 독립 작지가 고정되어 있고 BOM이 정확하며 공급 배분도 확정되어 있다면 gross requirements의 기록은 소비 기반 복원보다 직접적이다. 하지만 그것은 무조건 이번 보호기간 안에 소비할 양이라는 뜻은 아니다. 장기 미충족량과 실행가능량을 구분해야 한다. 프로젝트 제안: 현재 사용 가능 자재, 다른 자재 도착, 설비 가용시간, 이미 확정된 후속 생산계획을 반영한 reachable quantity를 별도로 계산한다. 계획 변경 허용 여부 및 비용을 정책별로 동일하게 둔다.

### B8. 리드타임을 관측해 계속 목표를 올리는 방식도 불안정할 수 있다

**수치실험.** B. Selçuk, J.C. Fransoo & A.G. de Kok (2006), *The effect of updating lead times on the performance of hierarchical planning systems*, International Journal of Production Economics 104(2), 427–440, https://doi.org/10.1016/j.ijpe.2005.04.005 . 상류 job shop, 최종 flow shop인 계층적 생산계획에서 최근 정보로 계획 리드타임을 자주 업데이트할 때 특정 조건에서 통제 불능의 길고 불규칙한 리드타임이 나타났다는 결과다. 모든 실시간 업데이트가 나쁘다는 뜻은 아니다. 트럭 도크에 그대로 적용한 비교는 not found.

TAKT에서 생각할 수 있는 닫힌 고리(검증할 가설): 도크 대기 증가 → 최근 보충 L 증가 → 목표 S 증가 → 추가 차량/큰 주문 → 도크 대기 증가. 단순히 다음 기간 L을 독립 외생 입력으로 뽑으면 이 양의 피드백을 제거해 버린다. 설명을 위한 대수적 모형:

$$
S_{n+1}=\hat\mu\, L_n,\qquad
L_{n+1}=L_0+g(S_{n+1}).
$$

n은 업데이트 순번, \hat\mu는 고정 잠재 소비량[개/기간], L은 기간 수, g는 재고 목표에 따른 추가 대기[기간]. 고정점 부근에서 반복 사상의 미분 절댓값 |\hat\mu g'(S)|>1이면 작은 변동이 선형화에서 증폭될 수 있다. 이는 단순 가상 모형의 안정성 조건이지 논문 식이나 TAKT 계측 계수가 아니다. g'를 측정하기 전에는 안정성 보장을 주장할 수 없다.

시험: 기존 자원 제약을 그대로 두고 목표 재계산을 즉시, 주기적, 동결/변경비용 방식으로 비교한다. ETA 예측 정확도만 보지 말고 실제 도크 대기, 추가 여행, 미충족 시간, 목표량 변경횟수 및 비용을 함께 기록한다. 목표 상승 때문에 병목이 더 악화된다면 목표 갱신을 느리게 하거나 운송 한계가치를 사용한다. 지연시간을 더 크게 잡으면 안전하다는 주장은 이 반례 조건에서 기각된다.

## C. 경제적 가치 함수에 대한 반증

### C1. 재고 일수는 가치의 단위가 아니다

**프로젝트 정의 및 산술.** 시점 t에서 추정 소비율 \hat d_i>0[개/일], 가용재고 I_i[개]일 때 DOC_i=I_i/\hat d_i[일], 목표 d_i^{target}[일]이라 하면 목표 부족량 g_i=(d_i^{target}\hat d_i-I_i)^+[개]이다. 단일 후보 배송 q_i[개]가 줄이는 목표 부족량은 min(q_i,g_i)[개]. 품목 간 개수 자체의 합은 차량 부피도 화폐도 아니다. \hat d_i=0일 때 DOC를 0이나 무한으로 강제해 일반 숫자와 비교하지 말고, 확인된 무수요와 미식별을 다른 상태로 반환한다.

반례 1(복원 성공, 점수 실패): A는 1일 목표 부족 100개, B는 1일 목표 부족 1개, A의 BOM 상대품목은 구간 안에 들어오지 않고 B는 그 1개가 없어서 조립이 정지 중이다. 두 공장이 같은 날 소비하더라도 A의 100개가 B의 1개보다 네트워크 절감 가치가 크다는 보장은 없다. 반례 2(평균 성공, 타이밍 실패): 동일 총요구 10개/일과 재고 5개인 공장 두 곳 중 A의 10개 배치는 지금, B의 10개 배치는 하루 뒤에 시작한다. DOC는 동일한 0.5일이지만 현재 부족의 긴급성은 다르다. 예정 입고 및 실제 작지 시작시간이 필요하다. 관련 문헌의 조건부 결과 및 비유: https://doi.org/10.1016/j.cor.2011.03.002 ; https://doi.org/10.1287/opre.1070.0471 .

### C2. '다음 배송 하나'의 가치는 다른 행동과 분리되지 않는다

후보 a를 추가할 때 같은 이후 정책과 외생 사건을 기준으로 한 가치(제안 정의):

$$
V_H(a|x)=E[C_H(\text{hold}|x)-C_H(a|x)\mid\mathcal F_t^{obs}].
$$

H는 평가 종료 또는 남은 길이[tick, 구현에서 일관되게 지정], x는 스냅샷, C_H는 모든 공장·운송·재고·발생 지각을 포함한 비용[비용 단위]이다. 실제 가용 트럭이 다른 유익한 일을 할 수 있으므로 hold가 무조건 적절한 대안은 아니다. 선택 후보 b와 비교하는 V_H(a;b)=E[C_H(b)-C_H(a)]도 저장한다. 다음의 상호작용은 수식에서 직접 도출한다.

$$
\Gamma(a,b)=V_H(a\cup b)-V_H(a)-V_H(b).
$$

| 인공 예 | V(a) | V(b) | V(a∪b) | Γ | 의미 |
|---|---:|---:|---:|---:|---|
| A와 B 한 개씩 필요한 완전 키트, 둘 다 없고 비용 100 절약; 배송 비용 무시 | 0 | 0 | 100 | +100 | 상류 한 건씩 top-K 하면 모두 탈락 |
| 두 트럭이 동일 부족 1개를 메우는 대체 배송, 비용 100 절약; 배송 비용 무시 | 100 | 100 | 100 | −100 | 각 배송의 가치 합산은 이중 계산 |

이 값은 가상의 비용과 필요량에서 직접 계산한 것으로 논문 실측 아님. 양의/음의 상호작용이 함께 가능하면 단일 후보의 양의 가치를 우선하는 greedy에 일반적인 보장이 자동 생기지 않는다. 차량 배분 제약과 부분배송에 대한 이론적 반례는 https://doi.org/10.1016/j.cor.2011.03.002 에서 제공한다. 자동차 물류의 대체 제한에 관한 현장 준실험은 아래 C4에 적었다.

**기각 기준:** DOC를 후보 생성에 사용한다 해도, top-K 후보에서 최종적으로 가장 좋은 완전 키트 또는 작은 부분배송이 일관되게 누락된다면 뒤의 분기비용 평가가 아무리 정확해도 그 후보 필터는 실패다. 전 후보를 평가 가능한 축소판에서 필터 recall 및 regret을 먼저 검사한다. 프로젝트 브리프에는 상류 가치가 하류에서 나타나며 전역 분기가 일찍 갈라진다는 잠정 관측이 있다. 이는 공개 독립 실측이 아니다.

### C3. 끝에서 정지하는 유한판과 끝까지 완료시키는 정책의 순위는 바뀔 수 있다

프로젝트 제공 장부에서 열린 작업은 지각비를 아직 기록하지 않는다. 닫히는 시각 c_o, 납기 d_o, 수량 Q_o, 단가 r_o[비용/(개·tick)], 판 종료 T라 하자. c_o=∞는 미완료 표기다.

$$
C^{close}_{late}(T)=\sum_{o:c_o\le T}r_oQ_o(c_o-d_o)^+,\quad
C^{acc}_{late}(T)=\sum_o r_oQ_o(\min(c_o,T)-d_o)^+.
$$

후자는 미완료의 T까지 발생분을 포함한다. 단, 해당 작지가 T 이전에 존재했고 납기 정의가 올바르며, 취소/부분 완료/미출시를 어떻게 처리할지 확정되어야 한다. 현재 장부 정의에서 도출한 제안식으로 별도 외부 실증은 not found. T 이후의 향후 비용 전부를 청구하는 식이 아니므로 말기 상태의 가치가 완전히 해결되지는 않는다.

예시(인공): 동일 Q=r=1, d=10, T=20. 정책 A는 15에 완료하여 5, B는 계속 미완료여서 기존 장부 0, 발생분 장부 10이다. 이 때문에 성능 순위가 지각비 회계에 의해 뒤집힌다. 재고가 늘어난 채 끝나는 배송 또는 뒤늦게 효력이 생길 배송도 종료 시각에 따라 달라진다. 원 장부 및 발생분 장부, T 이후 동일 공개 수요 규칙으로 연장한 민감도, 말기 미완료 수량·재고를 동시에 저장한다. 연장실험을 기본 판의 평가와 섞지 않고 별도 평가로 보고한다.

### C4. 자동차 현장 반대 사례 — 안전재고만으로 해결할 수 없는 구조적 공급 충격

- Hirofumi Matsuo (2015), *Implications of the Tohoku earthquake for Toyota's coordination mechanism: Supply chain disruption of automotive semiconductors*, International Journal of Production Economics 161, 217–227. 2011년 지진 당시 Renesas의 자동차 MCU가 1차 공급사를 거쳐 Toyota로 공급되던 사례에서 지진 전 생산량으로 회복하는 데 약 3개월 걸린 이유를 분석하고 핵심 부품 공급의 직접적인 조정 기능 필요성을 논의했다. 출처 https://doi.org/10.1016/j.ijpe.2014.07.010 ; Kobe University accepted manuscript https://da.lib.kobe-u.ac.jp/da/kernel/90003501/90003501.pdf .
- Toshihiro Nishiguchi & Alexandre Beaudet (1998), *The Toyota Group and the Aisin Fire*, MIT Sloan Management Review. 1997년 단일 공급 부품의 생산 충격과 적은 재고에도 대체 생산을 조직하여 조립공장이 약 이틀의 정지 후 다시 열었다는 사례. 출처 https://shop.sloanreview.mit.edu/store/the-toyota-group-and-the-aisin-fire . 접근 가능한 저자/출판사 사례 요약을 근거로 했으며 재고일수 원자료는 not found. 두 사례는 JIT의 취약성뿐 아니라 대체 능력이 반대 방향의 결과를 만들 수 있음을 보여준다. 재고만으로 두 사건의 회복 차이를 인과적으로 설명할 수 없다.
- Christoph E. Boehm, Aaron Flaaen & Nitya Pandalai-Nayar (2019), *Input Linkages and the Transmission of Shocks: Firm-Level Evidence from the 2011 Tohoku Earthquake*, Review of Economics and Statistics 101(1), 60–75. 일본산 중간재에 의존한 미국 내 일본계 기업 자료와 지진 충격을 이용한 연구에서 수입 감소와 생산 감소가 대체로 비슷한 폭이었고 투입재 대체성이 낮다는 결론을 제시했다. 미 Census 공개 연구 원고/요약 https://www.census.gov/library/working-papers/2015/adrm/ces-wp-15-28.html ; 저자 출판 목록 https://www.christopheboehm.com/research . 이 결과는 자동차 특정 판의 BOM 계수나 최적 재고일수를 제시하지 않는다.

**TAKT에서의 경계:** 상류에 공급할 원자재가 아예 없거나 생산능력이 장기간 사라진 경우, 더 높은 DOC 목표를 적용해도 실물 출하가 불가능하다. 대체 공급처·대체품·복구 능력은 배차 정책과 별개로 허용 행동 공간에 들어가야 한다. 그런 행동이 엔진에 없다면 최적화 대상 밖의 제약으로 보고한다. 8.6일 판에 3개월 현장 복구 시간을 목표일수로 이식할 근거는 not found.

## D. 수치 근거, 적용 가능성, 공개 재현 자원

### D1. 문헌에 나온 수치만 분리하여 정리

| 출처 및 수치 | 조건·분모 | 이 판에 이전 가능한 것 | 이전 금지 |
|---|---|---|---|
| Hssaine & Sinclair 원고 §6.3: b=3/9/49, h=1에서 식별 가능 품목 83/66/49%; 고비용·미식별에서 평균 초과 regret 26 이상 vs 1.89 | 전처리한 소매 product-store, 한 기간 비용; 절대 regret에서 Δ 차감 | 관측경계/목표 분위수와 강건화의 상호작용이라는 실험 축 | 자동차 원가율 및 효과 크기; https://arxiv.org/html/2412.01763 |
| Prak et al. 2017: 목표 95%가 92% 또는 89%, 8표본 | 정규수요, L=4, 알려진 σ=2, SMA; cycle service | 단기 오차 합산에 대한 검증 | 우리 OTIF pp나 재고 가산율; https://doi.org/10.1016/j.ejor.2016.06.035 |
| Klosterhalfen & Minner 2010: 비용차 최대 4% | 2단계 유통 모형 | 복잡 모델의 소효과 가능성 | 전역 개선 보장; https://doi.org/10.1080/13675560903557866 |
| De Smet et al. 2019: GSM 우세 사례 >80%, 평균 비용 개선 약 10% | 창고 1, 소매 2, (R,Q), stochastic lead times | 배치 및 리드타임 모형의 민감도 | 동일 성능의 보장; https://doi.org/10.1080/00207543.2018.1518606 |
| Archetti et al. 2011: 최악 비용비 무한대로 증가 가능 | OU와 ML 최적화, 제한된 차량·생산배송 문제 | 전량 보충 강제의 이론적 위험 | 현장 평균 손실률; https://doi.org/10.1016/j.cor.2011.03.002 |
| Matsuo 2015 약 3개월, Nishiguchi & Beaudet 1998 약 2일 | 서로 다른 실제 공급망 충격의 회복 또는 정지 기간 | 공급망 복구능력·대체 가능성의 차이 | 최적 DOC, 두 사례의 직접 인과 비교; https://doi.org/10.1016/j.ijpe.2014.07.010 ; https://shop.sloanreview.mit.edu/store/the-toyota-group-and-the-aisin-fire |

지정된 Leipzig/Regensburg, Škoda Mladá Boleslav, Mikawa Toyota, Asan, Spartanburg 각각에서 **결품 검열 보정기 도입 전후의 상류 공장별 최적 목표일수, 단계별 base-stock의 성과 및 실제 실패율을 paired 원자료로 공개한 자료**: not found. 또한 모든 현장 비교를 단일 숫자로 정리한 독립 메타분석/실패 복제 연구도 not found. 수치 공백을 임의 추정으로 채우지 않는다.

### D2. 공개 데이터와 코드의 함정

| 자료 | 접근 조건 | 무엇을 반증할 수 있는가 | 무엇을 입증 못 하는가 |
|---|---|---|---|
| Hssaine & Sinclair 저자 공개 원고 https://arxiv.org/html/2412.01763 | 무료 열람, 알고리즘·정리·수치실험 설명; 독립 공개 코드 저장소 및 코드 라이선스 not found | 역사적 공급 상한을 조절한 인공 검열에서 식별가능/불가능의 경계와 RCN/KM 비교 재현 | 실제 자동차 수요, 역사적 임계치가 내생적인 제조 네트워크 |
| FreshRetailNet-50K https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K ; https://arxiv.org/abs/2505.16319 | 공개 데이터 카드, CC BY 4.0 표기(기존 종합 보고서에서도 사용); 원 배포 조건을 다시 확인하고 출처 표시 | 소매 결품 표시와 검열 강도에 따른 방법 실패. 진짜 수요가 관측되는 구간에 추가 인공 검열 가능 | 실제 결품구간의 유실 잠재수요 전량, 제조 BOM·차량. Hssaine & Sinclair는 일부 시점의 재고를 추정하고 당일 첫 결품일을 제외하는 등 전처리를 수행하므로 원재고 실측과 동일하지 않다. https://arxiv.org/html/2412.01763 §6.3.1 |
| M5 Forecasting Accuracy https://www.kaggle.com/c/m5-forecasting-accuracy/data | 계정 및 대회 규칙 동의, license: Subject to Competition Rules. 재배포 권한 별도 검토 | 달력/가격/실판매 시계열 예측의 오류 및 인공 검열 검증 | 제공 파일의 sales는 수요 정답이 아니다. 자료 목록에 재고/미충족 수요 정답이 없으므로 결품 여부를 0 판매로 판정해 복원기 검증 금지 |
| Archetti et al. 2011 저자 학회 자료 https://www.uv.es/route2011/Archetti.pdf ; https://doi.org/10.1016/j.cor.2011.03.002 | 학회 PDF 공개, 저널 접근 조건 별도. 이 논문의 독립 코드·정확한 전체 instance 파일 및 재배포 라이선스 not found | OU/ML의 정책 가능해 포함과 최악 사례의 작은 구현 검사 | TAKT 전체의 확률적 공급망 결과 |
| Google OR-Tools https://github.com/google/or-tools ; https://developers.google.com/optimization/routing | Apache-2.0, 공개 소스. 라이선스 고지 준수 | 작은 유한기간 integer model에서 OU vs ML, 차량 적재량·운송시간 제약 비교. 최적성 증명/갭을 기록 | 일반 VRP 해를 곧바로 전역 생산-재고 최적해로 해석 금지. 모든 생산/BOM/재고 제약을 직접 모델링해야 하며 공식 안내도 큰 VRP에서 최적성 미보장을 명시 |
| Matsuo 저자 원고 https://da.lib.kobe-u.ac.jp/da/kernel/90003501/90003501.pdf | CC BY-NC-ND 4.0 https://creativecommons.org/licenses/by-nc-nd/4.0/ ; 공개 읽기 가능, 별도 원시로그 not found | 공급 구조 및 대체/복구 시나리오의 설계 참고 | 원시 자동차 부품·공장 일일 요구/입고 재현 |

기존 보고서가 언급한 Stockpyl, IRP 인스턴스, FreshRetailNet은 반복 소개하지 않는다. 이번 보고서에서는 공개 자료에서 **관측 판매를 잠재 수요 정답으로 사용하는 잘못**을 경계한다. FreshRetailNet을 사용한 Hssaine & Sinclair §6.3은 시간별 결품 표시에서 일초(하루 시작 시점) 재고를 복원하며, 일부 초기 결품일을 제거하고 결품 없는 날의 재고 수준도 추정한다. 따라서 실제 재고 관측 없이 만들어진 임계치와 원천 수요는 독립 검증이 필요하다. Hssaine & Sinclair의 무작위 train/test 분할도 시간 순서가 있는 제조 판의 held-out 시간 분할을 대체하지 못한다. 공식 M5 파일 명세와 저자 원고 §6.3: 위 URL. 파일 다운로드나 재현 실행은 이번 조사에서 하지 않았다.

### D3. 독립 소형 반례용 표준 라이브러리 코드

아래 코드는 본 보고서 작성자가 설계한 자체 fixture이고 외부 코드 인용이 아니다. 원문의 프로그램과 완전히 동일한 복제가 아니다. Python 3 표준 라이브러리만 필요하며 입력이 전부 공개된 손계산 검증이다. 실제 엔진의 배차 모듈이 같은 성질을 만족해야 한다. 이 보고서에서 코드를 실행하거나 저장소에 별도 코드 파일을 올리지는 않았다.

    # test 1: identical censored observation, incompatible true optima
    def obs(d, a):
        return (min(d, a), int(d > a))
    assert obs(11, 10) == obs(100, 10)
    def cost(d, q, b=9, h=1):
        return b * max(d-q, 0) + h * max(q-d, 0)
    opt_l = min(range(101), key=lambda q: cost(11, q))
    opt_h = min(range(101), key=lambda q: cost(100, q))
    assert (opt_l, opt_h) == (11, 100)
    assert not any(cost(11,q)==0 and cost(100,q)==0 for q in range(101))

    # test 2: same aggregate truck capacity, optional partial refill dominates
    # A has no reachable production, B saves 100 cost units if supplied 1.
    # Identical trip cost omitted from both arms.
    feasible = [(a,b) for a in range(11) for b in range(2)
                if a+b <= 10]
    def total(a,b):
        return 100 * int(b == 0)
    ou = [(a,b) for a,b in feasible if a == 10] # forced A refill
    assert min(total(a,b) for a,b in ou) == 100
    assert min(total(a,b) for a,b in feasible) == 0
    assert (9,1) in feasible

    # test 3: independent scoring fails to represent a joint kit
    def savings(a,b):
        return 100 * int(a >= 1 and b >= 1)
    assert savings(1,0) == savings(0,1) == 0
    assert savings(1,1) == 100

OU arm의 제한은 A를 방문하여 전량 채우기로 이미 결정한 상태를 나타낸다. 방문 자체를 자유롭게 선택할 수 있는 일반 OU 최적화의 무한 비용비 정리를 이 코드로 증명했다고 주장하지 않는다. 이 소형 검증의 목적은 현행 배차에서 그 제약을 강제하는 구현이 부분배송을 누락할 수 있음을 검출하는 것이다. 이론적 일반 결과는 Archetti et al. https://doi.org/10.1016/j.cor.2011.03.002 .

## E. 우리 시뮬레이터에 대한 적대적 재현 실험 — 실패하도록 설계한 보류판

이 절 전체는 실행 결과가 아니라 구체적 실험 제안이다. 실험 팔 및 난수·문턱값은 연구자가 제안한 기본 설계이며 기존 사용자 판정 계약이 있으면 실험 전 계약을 우선한다. 실험이 아직 수행되지 않았으므로 효과 크기·신뢰구간·실행시간은 not found. 기존 종합 보고서의 테스트를 그대로 재작성하지 않고 다음의 추가 반례들을 넣는다.

### E1. 실험의 세 층과 비교 팔

독립된 가설 세 개: H1=수요 복원이 정확하다; H2=단계별 커버리지로 좋은 후보를 놓치지 않는다; H3=그 방법을 사용한 배차가 비용/서비스를 개선한다. H1 성립이 H2·H3를 논리적으로 함의하지 않는다. H1 실패가 반드시 H3 실패를 뜻하는 것도 아니다(잘못된 평균이라도 급한 공장 선택에 우연히 도움이 될 수 있다).

| 팔 | 정책의 차이 | 의도 |
|---|---|---|
| C0 | 현재 배포 정책을 그대로 봉인 | 실제 기준판. 기존 설정과 코드 hash 기록 |
| C1 | 최근 실소비 기반 DOC, 동일 후보/차량 제약 | 단순 관측치 baseline |
| C2 | C1의 분모만 작지·BOM·검열 보정으로 변경 | 보정의 인과적 효과 분리 |
| C3 | C2 + 단계별 목표 및 방문 시 최대치까지 강제 | OU 실패를 유도하는 시험용 팔 |
| C4 | C3와 동일 목표 및 후보 예산, 상한 아래 부분배송 허용 | ML/OU 효과 분리 |
| C5 | C4 + 비식별 표시 및 저/고 시나리오, 다른 부품·생산능력·후속 운송 확인 | 미식별 처리와 공동가용성 검사 |
| C6 | 목표 기반 후보 필터를 사용하지 않는 직접 비용/긴급 납기 후보 비교; 같은 실행 예산 | DOC 필터가 오히려 성능을 막는지 검사 |
| O | 평가자만 실제 잠재 요구와 모든 작은 후보를 읽는 oracle | 정보/후보/평가 오차 구분, 실제 정책으로 배포 금지 |

C3는 고의로 약한 대안이므로 C4의 우위만으로 채택하지 않는다. 실제 제품 승격은 C0 및 사전 선택한 강한 C6 등의 비교를 요구한다. H1 검증을 위해 같은 독립 외생 작지와 시점별 공개정보를 갖는 작은 인공판을 만들고, H3 검증에는 내생적 후속 생산/운송을 그대로 허용한다.

### E2. 적대적 조건 매트릭스

각 숫자는 개발/보류 실험의 제안 레벨일 뿐 현장 적정값 아님. 먼저 각각 단독, 그 다음 아래 상호작용을 검사한다. 전체 factorial을 한 번에 과대하게 설계하지 않는다.

| 시험 ID | 인위적 조건 | 실패할 방법/예상 반대 결과 | 측정 |
|---|---|---|---|
| F1 | 유효 역사적 공급 상한 λ를 완전정보 목표 q*의 0.5/1/1.5배로 제한; 같은 미래 독립 요구 | 관측경계 아래에서 KM/점추정이 과도한 신뢰로 반환; q* 이하 꼬리 불확실성 | 식별 상태, 보류 요구량 오차, regret. 원고 실험의 축에 착안 https://arxiv.org/html/2412.01763 |
| F2 | 전체 소비 0인 두 상황: 타부품 결품 vs 실제 휴무/취소. 제3의 상황은 장기간 설비 비가동 | 0을 무조건 복원하면 가짜 요구/트럭 낭비; 실소비 고집은 진짜 결품에서 실패 | 허위 신규 요구량, 미복원 요구량, 차량비 |
| F3 | 평균은 동일하고 예측오차 상관/교대조 믹스 변경; 보호기간 오차를 일별·배치별로 평가 | 독립 분산 가정의 과소 안전재고; 반대로 재고 일괄 가산의 과대 | 분위수 보정, cycle service, 실제 정시율. https://doi.org/10.1016/j.ejor.2016.06.035 |
| F4 | 같은 상류/조립 배송 후보에 차량 용량이 둘을 동시에 OU로 충족 못하도록 구성 | 목표 전량 채우기가 작은 긴급 배송을 밀어냄 | C3 vs C4 비용, 누락된 조립 배치, 차량 회전. https://doi.org/10.1016/j.cor.2011.03.002 |
| F5 | 필수 보완부품 미입고, 두 보완품목 공동 배송, 중복 대체 배송을 각각 구성 | 개별 점수 합 또는 단독 top-K 누락 | Γ 부호, bundle 후보 recall, regret |
| F6 | 상류 계획 재계산 주기/목표 갱신 주기 변화; 잦은 리스케줄과 동결 대조 | 요구량 전개→과잉발주 및 대기 증가 | 계획 수정수, BW, 도크 대기와 유효 L. https://doi.org/10.1287/mnsc.32.4.413 ; https://doi.org/10.1016/j.ijpe.2005.04.005 |
| F7 | 가용 차량이 많은 경우 vs 부족한 경우, 동일 외생 수요와 법규 | 공급 부족 시 배송 가치 부호 뒤집힘; 평균 차량 시간 단가 고정이 실패 | 대안 배송 기회비용, 공급사 재고, 정지비 |
| F8 | 공급 자체 중단 vs 배송만 지연, 대체 공급 허용 여부를 분리 | 재고 목표를 높여도 공급 부재를 해결 못함 | 회복시간, 미충족량, 실제 배송 가능한 행동 수. https://doi.org/10.1016/j.ijpe.2014.07.010 |
| F9 | 판 종료 근접 시점에서 아직 효력 없는 상류 배송과 즉시 조립 공급 비교; 별도 1일·2일 연장 민감도 | 기존 장부의 미완료 무과금 또는 짧은 탐색 때문에 가치 부호 변화 | 원/발생분 비용, 말기 재고, 열린 작업, 연장 평가 |
| F10 | 충분한 재고와 알려진 수요, 여유 차량, 보완품 존재, ETA 일정인 깨끗한 상황 | 복잡한 보정이 불필요할 수 있음; 간단한 DOC/OU의 반대 우세 확인 | 비용·계산시간, 추가 정보의 가치 |

특히 F1×F7(식별불가와 차량 희소), F4×F5(부분배송과 보완재), F6×F7(목표 피드백과 도크 혼잡), F8×F9(공급 불능과 종료)가 중요하다. F1의 λ/q*를 알 수 있는 것은 정답을 평가자가 생성하는 인공 실험에 한한다. 실 정책은 q*를 볼 수 없다. 실제 제조 데이터에서 노출 경계가 없으면 F1 정리 적용 불가라고 기록한다.

### E3. 보류판·시드·비선견성

- 개발: EU-LEIPZIG와 인공 축소판, 제안 시드 1–20. 기존 실험과 겹치면 미사용 시드 namespace로 사전에 바꾼다. 모든 정책 조정, 목표 범위, 후보 선정 규칙은 여기까지만.
- 1차 보류: 동일 Leipzig 모델에서 시드 101–140 및 개발에 사용하지 않은 수요 믹스/병목 배치. 2차 외부 보류: Asan과 Spartanburg에서 같은 시드 집합을 적용하되 판별로 별도 분석. 이후 Škoda, Mikawa 및 Regensburg 전이 검사는 결과를 사전에 알고 튜닝했다면 새 독립 holdout을 확보한다. 판 이름·시드 범위는 연구자 제안값, 필요한 표본수는 not found이며 목표 최소 검출효과 및 개발판 짝 차이 분산으로 사전 산정한다.
- 공통 초기상태, 배차 가능 시간, 비용율, 법규, 수요 공개 시점, 차량수, 계산 예산을 봉인한다. 동일 시드라도 분기 후 이벤트 호출 순서가 달라질 수 있어 외생 수요·운송 장애의 난수 키를 사건 종류/개체/독립 외생 이벤트 번호에 결부한다. 후보 행동 때문에 사건 자체가 생성되는 경우에는 공통 외생 충격과 내생 사건을 구분하며 동일 결과를 강제하지 않는다. 두 정책 비교에 공통 난수를 사용할 때의 조건은 기존 조사에도 등장한 Glasserman & Yao (1992), Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 . 이번에는 공통 시드가 곧 같은 외생 실현이라는 가정을 반증한다.
- 오프라인 추정 데이터에는 평가 시점 이후 주문·입고·미래 시드 금지. 시계열 예측을 무작위 틱 분할하지 말고 시점 및 사건 ID 단위로 분리한다. 과거에 사용한 판정 계약 마진 및 시드 중복 여부를 확인하지 못했으므로 실제 배치 전에 계약을 명시한다.

### E4. 기각할 지표의 정확한 정의

**정보 복원층.** 평가용 독립 신규 요구 d_j^*, 추정 \hat d_j, j=공장×품목×시간버킷. 실제 수요를 안다는 근거가 없으면 \hat d가 d^*에 가깝다고 보고하지 않는다. 품목 단위가 동일한 그룹에서 다음과 같이 계산한다.

$$
\text{Bias}={\sum_j(\hat d_j-d_j^*)\over\sum_j d_j^*},\quad
\text{WAPE}={\sum_j|\hat d_j-d_j^*|\over\sum_j d_j^*}.
$$

분모 0이면 NA로 표시하고 양의 허위 예측량 합계를 별도 보고한다. \hat D의 구간 [l_j,u_j]에 대해 유효 관측에서 포함률 (# l_j≤d_j^*≤u_j)/(검증 가능한 j 수), 평균 구간폭(개)을 같이 기록한다. 폭을 무한히 키워 포함률만 달성하는 것은 성공이 아니다. 미식별 표시 비율(미식별 j/전체 검증 대상 j) 및 실제로 관측경계가 목표 아래인데 identified로 표시한 횟수를 따로 계산한다.

**후보/선택층.** 축소판에서 공통 feasible 집합 A_t, 후보필터 K_t⊂A_t, 동일 시점·공통 continuation으로 평가한 값 V_t(a)를 얻는다. 최대값 동점은 모두 정답으로 둔다. hold가 가능하면 A_t에 포함한다.

$$
Recall_{best}={1\over N_t}\sum_t1[\operatorname{argmax}_{a\in A_t}V_t(a)\cap K_t\ne\varnothing],
$$

$$
R^{filter}_t=\max_{a\in A_t}V_t(a)-\max_{a\in K_t}V_t(a),\quad
R^{select}_t=\max_{a\in K_t}V_t(a)-V_t(a^{chosen}_t).
$$

N_t는 봉인한 평가 스냅샷 수, recall은 무차원, regret은 비용 단위. 두 regret의 합이 전체 후보 최선 대비 실제 선택의 비용 손실이다. 전체 탐색 가능한 소형판에서만 exact regret이라고 표기하고 큰 판에서 후보 일부만 비교하면 비교 후보 내 regret으로 표기한다. 후보의 실제 물류 제약 위반은 값이 높은 후보에서 제외하되 별도 집계한다. 동일 예산 하의 C6가 DOC보다 큰 후보 recall을 갖는지 검증한다.

**전역층.** r은 독립 시드 짝, X_r=(C_{candidate,r}-C_{baseline,r})/C_{baseline,r}(기준 비용이 양수일 때), Y_r=100(OTIF_candidate,r−OTIF_baseline,r). 비용 감소가 음, 정시율 증가가 양이다. OTIF 분모는 해당 판 안에 납기를 가진 공통 외생 작지 cohort, 미완료는 실패다(프로젝트 정의). 외생 cohort가 없는 경우 비율 NA; 내생 작지 OTIF는 따로 보고한다.

$$
CI_X=\bar X\pm t_{0.975,n-1}s_X/\sqrt n,\qquad
CI_Y=\bar Y\pm t_{0.975,n-1}s_Y/\sqrt n.
$$

n은 시드 짝 수, s는 짝 차이 표본 표준편차다. n개 차이의 독립성과 t 구간 사용 조건을 점검하고, 비대칭이 크면 시드 단위 bootstrap 민감도 및 모든 원시 짝을 보존한다. 틱·배송·작지를 독립 반복처럼 사용하지 않는다. 현장 비교 연구의 %는 아래 실험의 기각 문턱이 아니다. 새 법규 위반, 차단된 작업, dock wait, 실제 리드타임, 기존/수정 장부, 실행시간, 상류/조립 정지시간을 같이 기록한다.

### E5. 사전등록한 반증 및 채택 계약

| 검사 | 반증 또는 실패 | 보류/통과의 해석 |
|---|---|---|
| 식별 (F1, F2) | 관측 동등한 세계에서 근거 없이 서로 다른 '정확' 수요를 복원했다고 주장, 또는 미식별 상태를 표시하지 않음; 반복 요구/취소가 이중 계산됨 | 정확한 직접 요구 기록이 있으면 해당 fixture의 비식별에서 벗어남. 통계 모델만으로는 보류 |
| 정확도 (C2 vs C1) | 독립 holdout에서 사전 지정 결품층 WAPE가 악화되거나 진짜 무수요에서 지속적인 가짜 요구 | 개선이 통계적으로 불확실하면 보류, 데이터 계측부터 수정 |
| 후보 누락 (F4,F5) | 단순 DOC filter에서 전체 최선 키트/부분배송이 누락되는 결정론 fixture 하나라도 발견 | 일반 최적성 기각. 필터를 휴리스틱으로 제한; 보류판에서 실제 필터 regret 분포 평가 |
| OU 강제 (C3 vs C4) | 동일 가능자원에서 C3가 실현 가능한 좋은 부분배송을 금지; 비용 증가 확인 | 목표량은 선택 후보일 뿐 강제 금지 |
| 예측 분산 (F3) | 목표 cycle service가 지속 미달하고 오차의 기간 공분산이 누락된 모형이 그 원인 | 분산 모델 기각. 독립/알려진 분포의 F10에서는 단순식을 유지 가능 |
| 동학 (F6,F7) | 목표 증가가 차량/도크 혼잡을 증폭하고 총비용·OTIF를 악화 | 주기/동결/변경비용 또는 직접 비용 대안 평가 |
| 성능 (C5 vs C0 및 C6) | 사전 계약의 비용 허용치 δ_C보다 비용차 CI 하한이 큼 또는 OTIF 마진 δ_O보다 OTIF 차 CI 상한이 낮음, 신규 법규 위반/금지 차단 발생 | 비용 CI 상한≤δ_C 및 OTIF CI 하한≥−δ_O와 안전 제약을 동시에 충족하고 사전 지정한 실질 개선도 있으면 채택 후보. 구간이 경계 양쪽에 걸치면 불확실이지 성공/실패 확증 아님 |
| 외부 보류/종료 (F8,F9) | 개발판에서만 승리, 외부 보류판에서 악화; 원 장부에서만 이득이 나고 열린 작지 보정/연장에서 이득 소실 | 범용 정책 승격 금지; 적용 범위를 좁히거나 회계 민감도를 공개 |

δ_C(상대 비용 허용치), δ_O(pp 허용치), 실질 개선 최소폭은 실험 전에 기존 승인 계약에서 읽는다. 해당 값은 이번 조사에서 not found. 기존 계약이 없다면 검토용으로 두 비열등 마진 0, 신규 법규 위반 0, 새 영구 차단 0을 제안하지만 승인값이 아니다. 비용의 작은 차이를 유의미한 실질 개선으로 간주할 최소폭 역시 사전등록해야 한다. 많은 팔·시나리오에서 사후에 가장 좋은 결과만 골라내지 않고 C5 vs C0를 주 비교로, C4 vs C3 등은 기전 확인용 사전 대비로 구분한다. 개선 없음(신뢰구간이 넓은 경우)과 악화 확증을 서로 다르게 보고한다.

### E6. 적용 후에도 남겨야 할 감시 필드 및 정책 중지 조건

제안 인터페이스:

    demand_estimate = {
      known_orders_qty, reachable_qty_in_window, observed_qty,
      lower_qty, upper_qty, source, censor_status, visibility_cutoff,
      forecast_origin, training_snapshot_hash
    }
    target = {
      stage, item, effective_window_ticks, target_qty, confidence,
      projected_stockout_tick, committed_receipt_ids,
      joint_bom_status, status
    }
    candidate = {
      action_id, alternatives, truck, quantities, eta_interval,
      feasible, target_gap_change, other_items_displaced,
      joint_candidate_ids, score_interval, score_reason
    }

정책의 보수적 처리 제안:

1. 식별되지 않은 요구를 0으로 만들지 않고 low/high 두 개 이상의 공개 가정 시나리오로 보낸다. 그 두 시나리오만으로 전체 분포의 상·하계를 증명했다고 하지 않는다.
2. 목표는 후보들의 선별/상한으로만 사용하며 부분배송, 다른 공장 방문, 공동키트, 보류를 허용한다. 가용 차량의 법규와 실물 재고는 하드 제약.
3. 서로 다른 수요/ETA 가정에서 후보 순위가 바뀌면 불확실로 표시하고 동일 계산 예산에서 가장 중요한 경쟁 후보를 분기로 평가한다. 강건 점수의 보수성 때문에 C6나 간단한 정책이 우수할 수 있는 F10도 평가한다.
4. 공급 불능·대체품 없음·보호기간 내 생산 불능이면 보충 가치의 가정이 깨졌다는 경고를 출력한다. 긴 시야의 미평가를 영구 가치 0으로 처리하지 않는다.
5. 초기 시험에서 통과한 상태군만 활성화한다. 배포 후 허위 요구, 상위 후보 누락, 과도한 목표 갱신·정지 및 원가 악화가 계약을 넘으면 기존 C0로 되돌리는 레버를 둔다.

이 인터페이스와 중지 조건은 프로젝트 제안이며 기존 엔진에서 동작하는 구현 여부는 not found.

## F. 근거의 성격 및 조사 한계

| 성격 | 확인된 내용 |
|---|---|
| 조건부 정리 | 오프라인 검열 자료의 관측가능 경계·최악 regret(Hssaine & Sinclair); 특정 생산배송 문제의 OU/ML 최악 비용비(Archetti et al.); 수요 평균 추정에 따른 보호기간 예측오차 공분산(Prak et al.); 특정 lost-sales에서 최적 base-stock의 점근 조건(Yuan et al.). 각각 위 DOI 및 저자 원고 참조. |
| 논문 내 수치실험·비교 | MRP 계획 불안정, 빈번한 계획 L 갱신의 역효과, GSM/SSM의 효과 차이. 모든 조건에 대한 재현 실패로 해석하지 않는다. https://doi.org/10.1287/mnsc.32.4.413 ; https://doi.org/10.1016/j.ijpe.2005.04.005 ; https://doi.org/10.1080/13675560903557866 ; https://doi.org/10.1080/00207543.2018.1518606 |
| 현장 사례·준실험 | 자동차 부품 공급 중단과 대체/복구 역량, 낮은 투입 대체성. https://doi.org/10.1016/j.ijpe.2014.07.010 ; https://shop.sloanreview.mit.edu/store/the-toyota-group-and-the-aisin-fire ; https://www.census.gov/library/working-papers/2015/adrm/ces-wp-15-28.html |
| 독립 재현 실패 | 같은 OEM/같은 시뮬레이터에서 제안한 검열 보정+DOC+단계별 목표 정책을 동일 조건으로 재현하여 실패했다는 공개 연구: not found. 비교 연구와 이론적 반례는 있지만 동일 조건의 직접 반증은 이번 보고서에서 제안하는 실험을 해야 한다. |
| 구현 및 내부 성과 | 엔진·로그 실행 및 소형 fixture 실행 미수행. 성능·법규·마진 검증 not found. |

접근상의 제한: Hssaine & Sinclair의 arXiv HTML 원고에서 정리 3.4, 가정, §6.3 비교 수치를 확인했고 저자 홈페이지에서 저널 표기를 확인했다. 출판 DOI 직접 열기는 실패했다. Prak et al.의 대학 저장소 원고와 수치 예제 본문은 확인했으나 웹 페이지 이미지 확인은 캐시 오류로 실패했다. Archetti et al.의 저자 학회 PDF 본문과 출판사 초록은 확인했으나 PDF 이미지 조회·저널 전문 열기는 실패했다. Matsuo의 대학 저장소 원고와 첫 페이지 이미지는 열어 확인했다. 일부 Elsevier/INFORMS/Taylor & Francis 자료는 출판사 검색에서 제공된 초록·저자 기관의 공개 서지만 이용 가능했다. Kumar & Mouchtaki의 2026 연구는 SSRN/arXiv 공개 초록까지만 확인했다. 다운로드한 원자료 또는 코드를 실행하여 수치를 독립 재현하지 않았다. M5 및 공개 데이터의 추가 사용 시 배포처의 실제 이용 조건을 확인해야 한다.

연구자가 결정한 사항: OU와 ML을 강제로 구분한 대조 팔, 목표 기반 필터가 없는 C6, 10개 적대 조건, 제안 시드 분할, 연장 판, 0 비열등 마진 예시와 fixture 수치는 이 시각의 반증 실험을 구체화하기 위한 선택이다. 기존 설정값이나 실제 검증 성과로 해석하지 않는다. 조사 결과는 보충의 경제적 가치를 연구하는 것이지 지정된 자동차 기업의 실제 운영 정책을 평가한 것이 아니다.

## G. 이 시각이 우리 프로젝트에서 바꾸는 것 → 지원 출처

| 우리 사례에 대한 변화/권고 | 지원 출처 URL |
|---|---|
| 검열 보정 결과에 관측 경계·식별 여부를 붙인다. 높은 목표 분위수가 관측 밖이면 확정 수요로 반환 금지. | https://arxiv.org/html/2412.01763 ; https://doi.org/10.1287/mnsc.1120.1654 |
| 정상 생산 노출 평균이 참값이라는 가정을 검증하고, 타부품 결품/진짜 무수요/설비 비가동을 분리한다. | https://doi.org/10.1287/mnsc.1120.1654 ; https://arxiv.org/html/2412.01763 (선택편향 항등식은 자체 도출) |
| 보호기간의 예측오차 전체 분포를 검증한다. 표본 부족과 공통 평균오차를 무시한 안전재고 계산을 기본값으로 확정하지 않는다. | https://doi.org/10.1016/j.ejor.2016.06.035 ; https://doi.org/10.1016/j.ejor.2021.04.017 |
| 목표량 계산이 정확해도 방문 시 전량 채우기를 강제하지 않는다. 부분배송·대체 행동·공동 키트를 비교한다. | https://doi.org/10.1016/j.cor.2011.03.002 ; https://www.uv.es/route2011/Archetti.pdf |
| base-stock의 보편 최적성을 주장하지 않고, 반대로 단순 정책이 충분한 조건도 시험한다. | https://doi.org/10.1287/opre.1070.0471 ; https://doi.org/10.1016/j.orl.2024.107196 |
| 단계별 목표 모델을 고르는 데 GSM/SSM의 모형 의존적 비용 차이를 반영한다. | https://doi.org/10.1080/13675560903557866 ; https://doi.org/10.1080/00207543.2018.1518606 |
| 롤링 BOM 발주 및 L 갱신의 증폭을 계측하며 동결/변경비용 대안도 비교한다. | https://doi.org/10.1287/mnsc.32.4.413 ; https://doi.org/10.1287/mnsc.43.4.546 ; https://doi.org/10.1016/j.ijpe.2005.04.005 |
| 공급 자체의 부재·대체 생산·복구 제약은 단순 목표 재고로 해결하지 못한다. | https://doi.org/10.1016/j.ijpe.2014.07.010 ; https://shop.sloanreview.mit.edu/store/the-toyota-group-and-the-aisin-fire ; https://www.census.gov/library/working-papers/2015/adrm/ces-wp-15-28.html |
| 공개 판매 자료를 잠재 수요 정답으로 사용하지 않고 인공 검열 및 독립 작지로 복원기를 검증한다. | https://www.kaggle.com/c/m5-forecasting-accuracy/data ; https://arxiv.org/html/2412.01763 |
| 보류판에서 C0와 강한 대안 C6를 이기지 못하거나 후보 필터 regret 및 종료 장부 문제가 드러나면 승격하지 않는다. | https://doi.org/10.1287/mnsc.38.6.884 ; https://doi.org/10.1016/j.cor.2011.03.002 ; 판정 계약과 발생 지각식은 프로젝트 제안이며 직접 외부 검증 not found |
