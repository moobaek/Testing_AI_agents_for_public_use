---
id: Q109-webgpt-adjacent
question_id: Q109
domain: logistics
source: webgpt-adjacent
title: 상류 보충에 값을 매기는 재고 보호(커버리지) 점수
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q109 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 결품으로 검열된 소비를 넘어: 인접 분야의 정보 식별·보충 제어·한계 가치 학습

조사 기준일: 2026-11-29. 대상: TAKT 자동차 인바운드 물류. Deep Research 미사용.

## 0. 이 보고서의 범위와 결론

기존 총론인 [Q109 webgpt.md](https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q109/webgpt.md) (읽은 master 파일의 blob SHA: a3fce71d0a11ef5ad3281b8fd858ca0c531f07e7)를 선행 지식으로 삼는다. 해당 보고서에서 이미 다룬 MRP/BOM 전개, 단순 검열 우도, Kaplan–Meier, 전통적인 다단계 base-stock/GSM, JIT, IRP, Stockpyl, FreshRetailNet 원 데이터 소개는 다시 조사·요약하지 않는다. 이번에는 2021–2026년 연구와 의료·전력·소매·제어·경제학·기계학습의 유사 문제에서 새로 가져올 수 있는 설계만 다룬다. 오래된 보건 물류 지침은 현대 연구가 해결하려는 문제의 독립적인 실무 선례로 예외적으로 포함한다.

판정 표기: **확립** = 명시된 모델 가정하의 수학적 결과 또는 직접 확인된 공식 정의; **실증** = 특정 연구의 데이터/실험에 한정한 결과; **실무** = 기관의 운영·계측 지침; **초고** = 아직 동료심사 확정 여부를 확인하지 못한 연구; **제안** = TAKT용 설계로 아직 검증하지 않음. not found는 이번 조사에서 찾지 못했다는 뜻이며 존재하지 않는다는 뜻이 아니다.

핵심 결론은 **검열을 제거하는 것과 배송의 경제적 가치를 알아내는 것은 별개의 문제**라는 것이다. 2026년 Qin, Simchi-Levi & Zhu의 초고는 일부 조건에서 검열 관측만으로 보충의 상대적 우열은 복구되지만 부족 비용의 절대값은 식별되지 않는다는 결과를 제공한다(https://arxiv.org/abs/2609.37380). Hssaine & Sinclair의 연구는 충분한 재고를 보유한 이력이 없으면 관측을 무한히 추가해도 최적 보충량을 배우지 못하는 경우가 있음을 보인다(https://arxiv.org/abs/2412.01763 ; https://doi.org/10.1287/mnsc.2024.09021). 두 연구의 가정은 TAKT 전체를 포괄하지 않지만, 정보가 없는 상태에서 재고일수나 배송 절감액을 확정하는 것이 위험하다는 설계 원칙을 제공한다.

따라서 총론의 요구량 기반 DOC 및 do-versus-hold 구조에 다음 네 가지를 추가할 것을 제안한다.

| 이번 관점에서 추가되는 것 | 무엇이 달라지는가 | 독립 근거 |
|---|---|---|
| 식별 가능 영역(coverage certificate) | 목표 재고량이 과거 자료가 뒷받침하는 범위 안인지 먼저 판정한다. | https://arxiv.org/abs/2412.01763 ; https://arxiv.org/abs/2609.39397 |
| 의료의 숨은 대기 수요와 전력의 미공급량 | 이미 접수된 작지, 아직 나타나지 않은 종속 요구, 실제 공급 실패를 별개 장부로 관리한다. | https://publications.parliament.uk/pa/cm5803/cmselect/cmpubacc/729/report.html ; https://www.csir.co.za/media-hub/media-room/csir-releases-statistics-on-power-generation-in-south-africa-for-2024 |
| 경제적 이동계획 및 강건한 보충 | 특정 DOC 하나가 아니라 공급 불확실성 시나리오 아래 공동 배송의 기회비용을 평가한다. | https://doi.org/10.1016/j.eswa.2022.117156 ; https://doi.org/10.1016/j.ejor.2026.05.001 |
| 결정 중심 ML과 제약이 포함된 학습 | 수요 예측 정확도만이 아니라 차량 선택 후 regret·법규·미처리 작지를 검증한다. | https://doi.org/10.1287/mnsc.2020.3922 ; https://arxiv.org/abs/2112.02215 |

외부 문헌으로 검증된 TAKT의 목표 재고일수, 실질 비용 절감률, 최적 ML 구조: **not found**. 지금 제시할 알고리즘과 실험은 독립적인 검증 가설이며 실행 결과가 아니다.

## 1. (a) 의사결정과 정보: 관측되지 않은 요구의 종류부터 분리

### 1.1 이번 편의 관측 단위

프로젝트 제공 정의: 시간 간격 30초, Leipzig 예시 24,780틱, 약 8.604일(24,780/2,880). 상류 생산의 모든 투입 부품이 준비된 경우만 배치 시작이 가능하며, 작지가 미처리 상태로 남을 수 있다. 정지 비용은 조건을 만족하는 틱마다, 지각 비용은 완료 시에 청구된다. 이는 프로젝트 설명이지 각 OEM의 실제 운영 데이터가 아니다. 배차·장부의 기본 정의는 기존 총론에 따른다(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q109/webgpt.md).

이번 관점에서는 배차 시각 t, 공장 i, 품목 k, 생산품 j, 후보 a=(차량, 출발지, 목적지, 수량 벡터, 실제 사용 가능 예정시각 eta)를 고정한다. 동일 후보의 경제 가치란 동일 상태에서 이 후보를 선택했을 때와 실제 경쟁 대안(다른 배송 또는 보류)을 선택했을 때의 미래 전체 비용 차이다. 여기서 결정 시점에 알 수 없는 자료를 별도 평가용 정보로 구분한다.

| 정보 | 기호·단위 | 배차 시 이용 |
|---|---|---|
| 이미 공개된 신규 작업 요구량·예약 잔량 | G_ik, B_ik [개] | 사용 |
| 실제 투입 소비량, 생산 시도 및 차단 원인 | C_ik [개], flag | 과거/현재만 사용 |
| 동일 배치에 필요한 나머지 투입품과 할당 | BOM, kit mask | 사용 |
| 공개된 주문 도착 시각 및 예측 분포, 현재 가용 수량 | A_ik(u), I_ik [개] | 사용 |
| 차량/도크/하역/운전·휴식 제약 및 대안 | feasible(a) | 사용 |
| 생산능력과 작업 달력 | K_i(u) [배치/기간] | 당시 알려진 것만 사용 |
| 아직 공개되지 않은 작업 및 미래 난수 | D*, omega | 학습·평가의 별도 정답/시나리오, 현재 정책에는 금지 |
| 후보 선택 확률, 입력 버전, 선택 가능한 후보 목록 | propensity, snapshot hash | 이후 실험 감사용 |

이 표는 제안이며, 특징 변수와 역사적 관측을 활용하는 Ding et al.(2024), M&SOM 26(3), 1157–1172(https://doi.org/10.1287/msom.2021.0135) 및 조합 제약을 포함한 Harsha et al.(2021)의 구조(https://arxiv.org/abs/2112.02215)에서 동기를 얻었다.

잠재 요구는 세 종류로 나눈다. (1) **이미 등록된 미처리 요구**: 작지/계획에 있으나 생산되지 않았음. 직접 계측이 우선. (2) **아직 발행되지 않은 요구**: 하류 완제품 부족이 있어 상류 생산이 필요할 가능성이 있지만 상류 작지의 발행 조건이 충족되지 않음. 계획 시나리오와 상류 생산 리드타임으로 추정. (3) **반사실적 추가 요구**: 공급이 충분했다면 다른 믹스·순서·추가 주문이 가능했을 수 있음. 정책에 따라 바뀌므로 하나의 확정된 과거 수요로 복원하지 않음. 숨은 의뢰와 등록된 대기열을 구분한 NHS 의회 보고서가 이 분류의 실무적 유사 사례다(https://publications.parliament.uk/pa/cm5803/cmselect/cmpubacc/729/report.html). TAKT의 실제 숨은 요구 종류별 규모: not found.

### 1.2 경제학의 내생적 관측, 통계학의 부분 식별

단일 품목·단일 기간의 모형에서 판매/소비 관측을 Y=min(D,A)라 두자. D는 잠재 수요, A는 해당 기간의 충족 한도, 단위는 모두 개이다. 다음은 이 정의에서 직접 도출된다.

- D가 정확하게 관측되는 조건: Y<A.
- Y=A이면 D≥A라는 정보만 있는 경우가 있다.
- A=0이고 Y=0인 관측은 그 자체로 수요가 없다는 증거가 아니다.

일반적인 결측치와 다른 점은 A가 이전 배차 정책과 공급 결정으로 정해지고, 그 결정은 과거 Y를 반영한다는 점이다. 간단한 피드백 구조는 다음과 같다.

    past consumption -> forecast -> dispatch -> availability -> actual consumption
                        latent requirements --------------------^

이 문제를 관측 결과에만 회귀하는 것은 정책이 만든 공급 제약과 수요 변화를 혼동할 수 있다. Chen(2021), *Production and Operations Management* 30(5), 1365–1385는 변화하는 유실판매 수요를 판매만으로 학습할 때 능동적 재고 탐색의 필요성을 다룬다(https://doi.org/10.1111/poms.13326). 인과적 가격결정에서도 품절된 수요와 가격·특징·재고를 함께 기록하는 문제가 연구되었다(2025, M&SOM, https://doi.org/10.1287/msom.2024.1061; 가격 자체의 인과 모형은 우리 배차에 적용하지 않는다).

**제안: 부분 식별 구간.** 관측과 생산계획으로부터 정당화할 수 있는 수요 하한 d_L 및 상한 d_U를 저장한다. 상한은 사전 공개된 총수요 상한·승인된 계획·정의된 보호기간 내 가능한 생산 요청 등 실제로 잠재 요구를 제한하는 조건에서만 사용한다. 공급능력 상한이 잠재 주문의 상한이라는 보장은 없다. 상한이 입증되지 않으면 +∞ 또는 unknown으로 두며 임의의 최대치를 쓰지 않는다.

단일 단순 보호기간에 d_L>0인 평균 일 요구량 구간 [mu_L,mu_U]와 현재고 I가 주어지면:

$$
DOC \in [I/\mu_U,\ I/\mu_L].
$$

단위는 일. mu_U=∞이면 하한은 0의 극한값, mu_L=0이면 상한은 무한 또는 분모 미정(0/0은 NA)이다. 이는 역수의 단조성에 의한 산술 결과이지 실측 보충 권장치가 아니다. 이미 잡힌 backlog 및 ETA를 처리하려면 날짜별 재고 투영을 별도로 사용한다. 공장 전체의 단일 평균이나 재고가 충분한 품목의 0 소비를 단일 품목 검열로 치환하면 안 된다. 공동 BOM 차단은 다변수 사건이므로 그 배치의 생산 시도·차단 마스크·공개된 요구로 하한을 결정한다.

## 2. (b) 2021–2026년 OR·통계의 진전: 검열을 어느 정도 풀 수 있는가

### 2.1 Hssaine & Sinclair: 부족한 정보는 표본 수만 늘려도 복원되지 않는다

Chamsi Hssaine, Sean R. Sinclair, *The Data-Driven Censored Newsvendor Problem*, 2024 공개 원고, 2026 Management Science(저자 논문 목록에서 출판연도 확인). 원문 https://arxiv.org/abs/2412.01763 ; DOI https://doi.org/10.1287/mnsc.2024.09021 ; 저자 https://seanrsinclair.github.io/sinclair-papers.html .

**확립(해당 모형):** 과거 최대 주문량이 관측 경계를 결정하는 단일 기간 newsvendor의 문제에서, 경계 이하의 수요 분포는 동일하지만 경계를 초과하는 꼬리가 다른 분포들이 동일한 검열 자료를 만들 수 있다. 논문은 분포적 강건 regret으로 회복 가능/불가능 영역 및 근최적 유한표본 알고리즘을 분석한다. 관측으로 결정에 필요한 꼬리를 볼 수 없는 영역에서 표본을 무한히 늘려도 사라지지 않는 regret 하한이 존재한다.

우리 문제의 개념적 재구성: x를 후보 base-stock 수량[개], p를 부족 비용[비용/개], h를 초과 재고 비용[비용/개]으로 둔 단일 기간 모형에서

$$
g_F(x)=\mathbb E_F[h(x-D)^+ +p(D-x)^+],\qquad
q_F^*=\inf\{x:F(x)\ge p/(p+h)\}.
$$

여기서 z^+=max(z,0), F는 D의 CDF이다. p,h>0인 통상적인 newsvendor의 분위수 공식이다. 관측 지원 범위 b 아래에서는 F를 알 수 있어도 b 이상 꼬리를 알 수 없다면, 분포 후보 집합 P_b를 그 관측과 양립하는 분포로 둔다. 논문 접근과 같은 형태의 목적은

$$
\min_x\sup_{F\in\mathcal P_b}
\{g_F(x)-\min_y g_F(y)\}.
$$

최악 비용 자체가 아니라 각 분포에서 가장 좋은 결정과 비교한 최악 후회량이다. 분포의 지지집합, 허용 주문량, 비용 조건은 정의되어야 하며 무한 꼬리에서 목적의 유한성을 자동 가정하지 않는다.

**반례(본 보고서의 인공 숫자)**: 과거 A가 항상 20이고 관측 Y가 항상 20이라고 하자. 실제 D가 항상 25인 세계와 항상 100인 세계 모두 관측은 같다. h=p=1이면 최적 주문량은 각각 25와 100. 관측을 백만 번 반복해도 어느 세계인지 식별되지 않는다. 이 사례에서 x∈[25,100]만 허용하는 minimax-regret 주문은 62.5로 두 세계의 최대 절대오차 37.5를 같게 한다(정수라면 62 또는 63). 이 숫자는 실제 공장 수요나 논문의 실증 수치가 아니다.

**전이:** DOC 산정에 사용한 수요 분위수가 자료의 관측 지원 범위를 벗어나면 confidence=unknown 표시, 직접 계측 또는 실험으로 돌아갈 것. 목표 S를 높이면 항상 경제적으로 유리하다는 결론은 전이되지 않는다. TAKT는 유실판매가 아니라 밀린 작지, 배치 보완성, 다수 차량, 공급·후속 생산 리드타임을 갖기 때문이다.

### 2.2 2026년 9월의 두 연구: 결정의 학습과 비용의 식별은 다르다

**초고 1.** Hanzhang Qin, David Simchi-Levi, Ruihao Zhu, *Information Limits of Multistage Inventory Control: Learning, Valuation, and Censoring*, arXiv 2609.37380 (2026-09-29), https://arxiv.org/abs/2609.37380 . 정식 학술지 게재 여부 not found.

이 연구는 독립·유계 수요, 선형 보유·부족비, 주문비와 리드타임이 0인 유한기간 모형을 대상으로 한다. 완전 관측에서도 총기대비용의 고정 가산오차를 기준으로 비정상 수요의 정책 학습은 최악의 경우 기간 수 H에 대해 세제곱 규모의 스칼라 관측이 필요하다. 정상 수요는 정책 학습의 제곱 차수 개선을 허용하지만 초기 물려받은 재고의 가치 산정은 여전히 더 어려울 수 있다. 이는 판의 24,780틱을 독립 수요 표본으로 간주하면 된다는 뜻이 아니다.

논문의 Proposition 5.5의 핵심 등식(기호를 설명하기 위해 일부 이름 변경): 기간 t의 안전한 절단 경계 a_t, W_t=min(D_t,a_t), 기간 부족 단가 p_t, 시작 재고 x, 경계 안에서 실행하는 정책 pi, 기대 비용 V. 논문의 carry-safe coverage와 조건부 비정보성 검열 조건이 성립하면,

$$
V_{t,D}^{\pi}(x)-V_{t,W}^{\pi}(x)
=\kappa_t,\qquad
\kappa_t=\sum_{s=t}^{H}p_s\mathbb E[D_s-W_s].
$$

따라서 동일 조건에서 두 정책의 비용차에서는 kappa_t가 상쇄된다. 단위는 비용. 절대값 V는 숨은 꼬리의 비용만큼 달라질 수 있다. a_t는 단순 매 시점 최대 판매량이 아니다. 재고 이월에 의해 이후의 지원 영역을 벗어나지 않는 조건을 논문 Theorem 5.3에서 요구한다. 원문 §5.2–5.3: https://arxiv.org/abs/2609.37380 .

**TAKT에는 등식을 그대로 적용하지 않는다.** 배송을 보류하면 하류 생산이 미뤄지고, 주문 발행·도크·차량 경로까지 달라질 수 있으므로 kappa가 모든 정책에 공통이라는 보장이 없다. 하지만 평가기를 두 수준으로 분리하는 근거가 된다.

- 순위 인증: 같은 정보 구간의 다양한 잠재 수요 세계에서 a가 b보다 유리한가.
- 금액 인증: 정지·지각·보유·운송을 포함한 절감액 범위를 실제로 알 수 있는가.

순위가 유지되어도 금액을 확정하지 않는다. 반대로 가치 차이의 부호까지 바뀌는 경우에는 그 결정을 정보 부족으로 표시한다.

**초고 2.** Yuxuan Han, Xiaoyu Fan, Jiawei Zhang, Zhengyuan Zhou, *Towards Optimal Inventory Control under Censored Demand: A Biased Sample-Average Approximation Approach*, arXiv 2609.39397 (2026-09-30), https://arxiv.org/abs/2609.39397 . 정식 학술지 게재 여부 not found.

검열 관측 중 조사 수량 j에 대해 주문수준 y_n>j였던 표본만 사용한다. 논문 식 (5.1)의 정수 수요 표현을 따르되, 표본 수가 0인 곳은 아래 구현에서 별도 표시한다.

$$
n_j=\sum_{n=1}^{N}\mathbf 1(y_n>j),\qquad
\widetilde F(j)=
\frac{\sum_{n=1}^{N}\mathbf 1(y_n>j,\ \bar d_n\le j)}{n_j}\quad(n_j>0).
$$

y_n은 관측 한도, bar d_n=min(y_n,d_n)는 검열 관측, j는 수량[개], n_j는 적격 표본 수[건]. 표본이 0인 경우 논문의 추정기 정의는 1을 쓰지만, 우리 진단에서는 그 숫자를 진짜 CDF 관측으로 해석하지 않고 not identified로 표시한다. 해당 모형은 이전 이력에 대해 한도가 예측가능하고 조건부 수요 분포가 고정되어야 한다. 연구는 CDF를 한쪽으로 편향시켜 자료가 부족한 큰 주문 영역을 피하는 offline SAA 및 필요한 정보를 얻는 online SAA를 분석한다.

**제안:** 공장×품목×단계×제품 믹스 상태별로 관측 지원 표를 둔다. x 수준마다 qualified_count(x), uncertainty, missing_reason을 기록한다. 하나의 판에서 같은 결품으로 연속된 틱은 독립 반복이 아니다. 미래 계획과 실제 수요의 조건부 분포가 같은지 확인하지 못하면 위 비율은 단지 관측 지원 진단으로 사용한다. 다중 부품 중 한 부품의 재고가 x 이상이라고 해서 수요 관측 자격을 부여하지 않는다.

### 2.3 변화하는 수요, 특성 기반 수축, 불확실 공급

| 연구와 출판 | 확립된 결과/연구 기여 | TAKT의 전이 판단 |
|---|---|---|
| Boxiao Chen (2021), Production and Operations Management 30(5), 1365–1385, https://doi.org/10.1111/poms.13326 | 유실판매와 O(log H) 수준의 수요분포 변화에서 능동적 탐색, Ω(√H) 수렴률 하한의 연구 | 교대/제품 믹스 변화에 재고 부족으로 관측이 끊긴 상황은 변화 검출과 결품 검출을 분리. 8.6일 내 운영 중 탐색으로 모든 분포를 학습한다는 보장 없음. |
| Gábor Lugosi, Mihalis G. Markakis, Gergely Neu (2023 온라인 공개), INFORMS Journal on Optimization, https://doi.org/10.1287/ijoo.2022.0017 | 독립·정상성을 가정하지 않는 반복 newsvendor에서 비용 추정과 tracking regret 연구 | 정적인 평균 DOC 대신 변화 구간별 보충 정책을 비교. 고정 행동집합 및 논문 비용구조의 보장이 자동차 조합 배차에는 없음. |
| Jingying Ding, Woonghee Tim Huh, Ying Rong (2024), M&SOM 26(3), 1157–1172, https://doi.org/10.1287/msom.2021.0135 | 특징 기반 적응과 동적 수축. 가정하에 기간 평균 기대 regret의 차수 O(log H/H)(부패성), O(1/√H)(비부패성) | 작지·계획·믹스라는 외부 특징을 소비 이력과 함께 활용. 상태가 희소하면 공통 모형과 개별 상태 추정을 수축 결합. 이론 차수를 판의 성과로 예측 금지. |
| Boxiao Chen, Jiashuo Jiang, Jiawei Zhang, Zhengyuan Zhou (2024), Management Science 70(12), 8631–8646, https://doi.org/10.1287/mnsc.2022.02476 | 유실판매, 공급 및 수요 미지, 고정 리드타임 L의 모형에서 active elimination 학습, L≥Ω(log H)일 때 총 regret의 soft-O(L+√H) 보장 | 주문량과 실제 수령량이 다를 때 공급 실패도 계측. 임의 ETA·운전자·도크가 있는 TAKT에 수학적 보장 전이 불가. |

H는 각 문헌이 정의하는 이산 의사결정 기간 수(틱 수와 동의어가 아님), regret은 비교 정책에 대한 기대 비용 차로 논문에 따라 누적/평균이 다르다. 차수는 효과율이 아니다.

**TAKT용 작은 수축 모형(제안):**

$$
\widehat\mu_z=w_z\widehat\mu_{z,local}+(1-w_z)\widehat\mu_{z,plan},
\qquad w_z=\frac{n_z}{n_z+\lambda}.
$$

z는 공장/품목/제품 믹스/작업 상태, mu는 계획 가동 시간 또는 달력일에 맞춘 요구율[개/일], n_z는 적격 독립 관측 단위의 수[건], lambda는 검증으로 정하는 양의 수축 강도[건]. n_z=0이면 계획 기반 값에 의존하고 추정 등급을 표시한다. 이 식은 Ding 등의 정확한 알고리즘이 아니라 수축 아이디어를 이용한 작은 비교 팔이다. 계획도 없고 관측도 없다면 not found. 품목 간 공통률은 BOM·배치·단위를 맞춘 경우에만 공유한다. 수축 강도 숫자, 적정 관측 창 길이: TAKT에 대한 외부 근거 not found.

탐색은 실제 공장에 임의 과잉 배송을 하는 것이 아니라 훈련판에서 충분히 공급된 별도 실험, 공개 요구 기록, 인공 마스킹으로 수행한다. 실험용 high-stock 상태는 재고 투자와 보유비를 별도로 기록하고 실제 평가의 무료 초기 재고 변경으로 사용하지 않는다.

### 2.4 분포적으로 강건한 주문과 최악 regret

Junfei Lei, Michael R. Wagner (2026), *Data-driven distributionally robust newsvendor models with censored demand*, European Journal of Operational Research 334(3), 910–923, 2026-11-01; DOI https://doi.org/10.1016/j.ejor.2026.05.001 ; 저자 공개 원문 https://faculty.washington.edu/mrwagner/LW26.pdf .

**확립(해당 모형):** 검열 판매량의 1·2차 모멘트에 대한 신뢰구간으로 분포 불확실성 집합을 만든다. 가능한 판매 모멘트 조합과 잠재 수요 분포의 정합성을 검사한다. 복수 검열 경계 모형은 SDP로 계산할 수 있다. 논문의 단일 기간·단일 품목 결과를 우리 차량망의 증명으로 사용하지 않는다.

직접 구현할 작은 대안은 결정 시 알 수 있는 수요 시나리오 집합 W를 준비하는 것이다. 각 omega는 공개 작지, 상류 추가 요구, 후속 운송 지연, 차량 가용성에 관해 관측과 양립해야 한다. V_a(omega)는 경쟁 대안 대비 비용 절감액[비용], 양수가 개선이다.

$$
V_a^-=\min_{\omega\in W} V_a(\omega),\quad
V_a^+=\max_{\omega\in W} V_a(\omega),\quad
R_a=\max_{\omega\in W}[\max_{b\in\mathcal A_t} V_b(\omega)-V_a(\omega)].
$$

비용 자체의 최악값을 최소화하는 것과 각 시나리오의 최선 행동 대비 regret을 최소화하는 것은 서로 다르다. 이는 위 2.1의 목표와 Lei & Wagner의 강건화 방향을 차용한 TAKT 제안이며, 유한 시나리오 밖까지 보장하지 않는다. V_a^- >0이면 등록한 시나리오에서는 개선, V_a^+<0이면 등록한 시나리오에서는 악화, 범위가 0을 포함하면 결론 불확실. 숫자는 시나리오 선택과 모델 신뢰도에 종속된다. worst-case 규칙이 지나치게 보수적이면 사전 지정한 확률 분포의 기대값 및 risk 결과를 별개로 보고한다.

## 3. 다른 산업의 직접 선례

### 3.1 공중보건 공급망: 재고가 없어 투약 못 한 달을 정상 수요로 사용하지 않는다

**실무:** USAID | DELIVER PROJECT, Task Order 1 (2011), *The Logistics Handbook*, 2판, §3 Assessing stock status. 공식 사업 지침 공개본 https://log.logcluster.org/sites/default/files/2024-05/USAID%20-%20Logistics%20Handbook.pdf .

보건용 물자의 재고 개월수는 가용 재고를 평균 월 소비량으로 나눈다. 일반적인 안정 프로그램에서 결품, 비정상 배분 또는 보고 오류가 있는 달을 제외하고 정상 기록 3개월을 모아 추정하는 절차가 제시된다. 계절성 또는 확대 중인 사업에서는 다른 정상 시설, 추세, 목표 등을 참고하고 보정 근거를 남긴다. 즉 결품 달의 0 소비를 0 의료 필요량으로 해석하지 않는 운영 규칙이 있다.

단위 재정의:

$$
AMC=\frac{\sum_{m\in \mathrm{eligible}} C_m}{n_{\mathrm{eligible}}},\quad
MOS=I/AMC.
$$

C_m은 해당 월에 지급된 단위 수[개], AMC는 개/월, MOS는 월. 교체 가능한 정상 기간이라는 가정이 있다. 우리 제안은 월 대신 제품 믹스가 유사한 계획 작업 버킷을 사용한다. 3개월을 8.6일 시뮬레이터의 고정 창으로 이전하지 않는다. 결품 보정은 과거 실제 지급 장부를 덮어쓰는 일이 아니며 별도 예측 레이어이다.

TAKT에서 한 부품이 부족해 전체 배치가 차단되면 정상 기간을 구하는 조건은 해당 품목의 재고 유무가 아니라 배치 전체의 생산 가능 조건이다. 한편 수요 없는 정비·휴일은 보건의 휴진과 유사하게 별도 분류한다. 실제로 우리 공장의 보호기간이나 일수를 의료기관의 MOS 관행에서 도출할 수 없다(not found).

### 3.2 의료 대기열: 나타나지 않은 환자와 등록되어 기다리는 환자는 서로 다르다

**실증/공식 감사:** UK National Audit Office(2022-11-17), *Managing NHS backlogs and waiting times in England*, HC 799, §§3.7, 3.22–3.23, https://www.nao.org.uk/wp-content/uploads/2022/11/managing-NHS-backlogs-and-waiting-times-in-England-Report.pdf ; House of Commons Public Accounts Committee(2023-03-01), https://publications.parliament.uk/pa/cm5803/cmselect/cmpubacc/729/report.html .

2021년 9월부터 2022년 8월까지 등록 대기 규모는 580만에서 700만으로 증가했다. 2020년 3월–2021년 9월 기간의 누락 elective 의뢰 추정은 760만–910만이었다. 2022년 감사 당시 누락 환자의 복귀 비율 및 시점은 불확실했다. 감사 보고서의 수치는 경로(pathway)를 세는 방식이며 반드시 고유 환자 수가 아니다. 두 숫자는 서로 다른 관측 경계와 기간을 갖기 때문에 단순 합하여 특정 시점의 환자 수라고 주장해서는 안 된다.

NHS England의 RTT 공개통계는 신규 의뢰 경로, 완료 경로, 월말 미완료 경로를 별개로 제공한다. https://www.england.nhs.uk/statistics/statistical-work-areas/rtt-waiting-times/ ; https://www.england.nhs.uk/statistics/statistical-work-areas/rtt-waiting-times/rtt-data-2025-26/ .

**TAKT의 직접 적용(제안):** B_t를 등록된 미처리 작지 수량, A_t를 새로 공개된 작지 수량, F_t를 해당 기간 종료 처리 수량, K_t를 취소/변경에 따른 제거량으로 정의하면

$$
B_{t+1}=B_t+A_t-F_t-K_t.
$$

모두 같은 품목의 개 또는 작업 건수 중 하나로 통일한다. 생산량과 작지 건수를 섞지 않는다. 아직 발행되지 않은 요구 U_t는 B_t에 바로 합산하지 않고 계획 시나리오로 별도 관리한다. 동일 작지가 여러 틱 대기하는 것은 여러 건이 아니다. 일정 기간 실제 완료가 감소하더라도 B가 늘어나면 수요가 감소했다고 판정하지 않는다.

의료에서의 취소, 치료 필요도의 변동, 환자의 귀환 확률은 실제 제조 작지의 이월/취소 규칙과 다르다. 병원 환자의 윤리적 우선순위 및 위험을 차량 비용단가와 바꿔 쓸 수 없다. 이 사례의 숫자는 숨은 수요와 등록 잔량이 다르다는 증거이지 자동차 수요 상향 배율이 아니다.

### 3.3 전력계통: 실제 공급량과 미공급량을 동시에 관측하고 공급 확충의 가치를 측정한다

**공식 실무/실증:** 남아프리카 CSIR, 2024년 발전 통계 보고(2025년 공개 페이지), https://www.csir.co.za/media-hub/media-room/csir-releases-statistics-on-power-generation-in-south-africa-for-2024 . 2023년 대비 2024년 Eskom 연평균 에너지 가용계수(EAF) 55%→60%, Eskom 전력 수요는 민간 발전능력 증가 등으로 평균 3% 감소했다고 설명한다. 즉 실제 전력 수요의 감소는 공급 불능만의 함수가 아니다. 공장의 정지 중 소비 감소 역시 계획 감산, 외부 수요 변동, 공급 실패를 분리할 필요가 있다는 유사성이다.

전력의 미공급 지표는 규모와 시간의 양쪽을 보존한다. 일반적인 미공급 에너지 개념의 TAKT용 유사 지표를 다음처럼 제안한다(공식 전력 부문 보고의 방향 참고, https://www.csir.co.za/sites/default/files/Documents/Utility%20Statistics%20Report_Jan%202025_Final.pdf ; https://www.csir.co.za/media-hub/media-room/csir-releases-statistics-on-power-generation-in-south-africa-for-2024).

$$
N_{stop}=\sum_t\mathbf 1(\text{작지 존재, 라인 가용, 자재 차단}),
\quad
Q_{miss}=\sum_t [d_t^{new}-f_t^{new}]^+.
$$

N_stop 단위는 틱(시간은 30 N_stop 초), Q_miss 단위는 개, f_t^new는 그 시각의 신규 요구 중 정해진 서비스 시점까지 충족된 양이다. Q_miss는 고정 신규 cohort를 한 번씩 세는 미충족량으로, 나중에 회복된 양도 최초 서비스 시점의 부족으로 기록한다. 추가로

$$
A_B=\sum_t B_t\Delta t,\quad \Delta t=30\ {\rm s}
$$

는 미처리 수량의 시간적분[개·초]이다. 예를 들어 같은 10개가 100틱 밀리면 Q_miss=10개(한 번), A_B=30,000개·초일 수 있다. 서로 다른 지표이며 현재 비용에 모두 가산하지 않는다.

기존 정지 비용은 작지·라인·자재 차단 상태의 단가 합이다. Q_miss와 A_B는 원인·회복능력을 검증하는 보조 측정이다. 정지 틱에만 고정 단가를 매기는 공장과 MWh 기반 전력 공급 신뢰성 평가는 동일하지 않다. 전력 사용자의 시간별 중단 비용을 자동차 비용 단가로 전용할 수 없다. 전력의 구체적 손실 계수 또는 EUE 수치를 TAKT에 대응시킬 독립 자료: not found.

### 3.4 혈액 및 자전거 공유: 같은 부족률이라도 단계·자원의 가치가 다르다

**실증:** Yuan Xu, Joseph Szmerekovsky (2023), *The impact of transshipment on an integrated platelet supply chain: A multi-stage stochastic programming approach*, Computers & Industrial Engineering 108991, https://doi.org/10.1016/j.cie.2023.108991 . 여러 기간의 중앙집중 혈소판 네트워크, 병원 간 이송, 유효기간 및 환자 종류를 함께 최적화한다. 접근 가능한 출판사 요약에서 이송의 장점과 다단계 모델 비교를 확인했다. 개별 병원별 원시 재고 또는 수치 범위는 not found.

**실증:** Niels van der Laan, Ruud H. Teunter, Ward Romeijnders, Onur A. Kilic (2022), *The data-driven newsvendor problem: Achieving on-target service-levels using distributionally robust chance-constrained optimization*, International Journal of Production Economics 249, 108509, https://doi.org/10.1016/j.ijpe.2022.108509 . 수요/서비스 제약을 학습하는 데이터 기반 접근이 작은 자료에서 목표 서비스 수준 미달을 보일 수 있고, 연구는 강건 확률제약을 모의 및 자전거 공유의 일별 이용·날씨·계절 정보에서 평가한다. 논문은 직접 TAKT 또는 검열된 BOM 제조를 검증하지 않았다.

전이할 것은 품목·위치·시간대별 위험, 이송 선택과 경쟁 자원, 목표 서비스의 보류 검증이다. 혈액의 유효기간·ABO 대체 관계와 자전거의 반납은 일반 부품의 조립 보완관계와 다르다. 서로 다른 재료의 DOC를 무차원화해 단순 평균하여 이송을 선택하는 근거는 제공하지 않는다.

## 4. 제어·경제학: 상태 추정기와 이동계획, 차량의 기회비용

### 4.1 Economic MPC로 보충 목표를 닫힌 고리로 만들기

Hongyu Qian, Haifeng Guo, Baiqing Sun, Ye Wang (2022), *Integrated inventory and transportation management with stochastic demands: A scenario-based economic model predictive control approach*, Expert Systems with Applications 202, 117156, https://doi.org/10.1016/j.eswa.2022.117156 . 출판사 공개 초록/하이라이트 수준에서 확률적 수요의 시나리오 기반 재고·운송 통합 경제 MPC와 위험 조건을 확인했다. 논문의 전체 제약식 및 수치 실험은 열람 제한으로 not found. 아래 식은 그 방법의 일반 구조에 맞춘 TAKT 제안이지 원 논문의 식을 옮긴 것이 아니다.

시각 t의 상태 s_t=(가용 재고, 예정 입고, 미처리 작지, 차단 마스크, 차량, 도크), 후보 행동 a_t, 외생 시나리오 omega, 상태 전이 f, 보호기간 H_t를 사용한다.

$$
s_{u+1}=f(s_u,a_u,\omega_u),\qquad
\min_{\pi}\mathbb E_{\omega}\left[
\sum_{u=t}^{t+H_t-1} c(s_u,a_u,\omega_u)
+\Phi(s_{t+H_t})
\right]
$$

제약: 차량 적재, 원천 재고, 출발/사용 가능 ETA, 운전/휴식, 도크, BOM 동시가용성, 후속 가공과 납기. c는 기존 장부와 같은 비용 단위/기간이며 Phi는 이동계획 끝 이후 남은 backlog·재고의 비용 근사[비용]. 실제 최초 행동만 실행하고 새 상태가 관측되면 재계산한다. 시나리오마다 미래 정보를 보고 현재 행동을 달리 선택하는 방식(완전 선견)과 구분한다.

우리에게 중요한 H_t는 단지 차량의 첫 도착까지가 아니다. 상류 재료가 입고된 후 부품 가공 및 조립까지 전달될 수 있는 시간도 필요하다. H_t를 결정할 때 경로별 알려진 리드타임 분포를 사용하고, 그 기간이 실제 판 끝을 넘는 경우 두 가지 결과를 분리한다: (1) 판 내부 회피 비용, (2) 판 밖 가치 미평가/잔존 위험. 판 이후의 비용을 임의로 기존 장부에 더하지 않는다. 기존 총론의 종료 지각 보정과 병행하고 정책 개선처럼 보고하지 않는다.

### 4.2 재고 부족을 위험량으로 바꾸는 가벼운 후보 평가기

물자 가용량의 투영(제안): omega에서 후보 a가 선택되었을 때 시각 u까지 이미 확정된 공급과 계획 신규 요구의 차를 X_ik^a(u,omega)라 한다. 시작 재고에서 기존 미처리 요구를 한 번 차감하고, 이미 확정된 입고는 가용 시각에만 더하며, 신규 요구를 뺀다. 이 X는 물리적 음수 재고가 아니라 순요구 투영 잔고이다.

$$
M_{ik}^a(\omega)=\sum_{u=t}^{t+H_t-1}
[-X_{ik}^a(u,\omega)]^+\Delta t.
$$

M은 부족 수량의 시간 적분[개·일]으로, 여기서 Delta t=1/2,880일. 기존 확정 입고의 가속은 원래 ETA의 입고를 제거하여 중복 방지한다. 지각한 작지가 실제로 처리되지 못해 이후 요구가 달라지는 효과는 이 1차 투영이 완전히 표현하지 못한다.

각 단계별로 서비스 위험과 target shortfall을 사용하되, 단계 간 물자 단위와 보유·부족 비용을 임의 합산하지 않는다. M 감소는 후보의 지역적 위험 완화 특징일 뿐 경제적 절감액이 아니다. BOM 키트·가공·후속 차량 경로를 통해 실제 조립 정지비 감소가 발생하는지 두 번째 평가에서 확인한다. 이 형태의 추정기와 손실 비교를 설계할 근거: https://doi.org/10.1016/j.eswa.2022.117156 ; https://arxiv.org/abs/2609.37380 .

### 4.3 경제학의 한계 가치와 가격 신호: 재고 목표의 부족량은 돈이 아니다

배송 a와 b가 모두 가능하지만 같은 차량을 요구한다면, a를 선택하는 실제 기회비용은 b를 실행하지 못함에 따른 손실이다. 다음 정의는 단일 스냅샷의 경쟁 행동 및 전체 장부에서 직접 도출된다.

$$
V(a\mid b,s_t)=
\mathbb E[C_b-C_a\mid\mathcal F_t].
$$

C는 공통 평가기간의 네트워크 비용. 단위는 비용. 두 후보가 같은 원천 재고·도크·차량을 사용하거나 서로 보완적이면 각 후보의 독립 가치를 합쳐도 묶음 가치와 같다는 보장이 없다. 따라서 V(a,b|hold)도 별도 확인한다.

복수 배송을 정하는 빠른 선형화 근사의 예:

$$
\max_{z\in\{0,1\}^{m}} \sum_a v_a z_a,\quad
\sum_a q_{ar}z_a\le b_r\quad(\forall r).
$$

z는 후보 선택, q_ar는 후보가 쓰는 자원 r의 수량(차량틱, 도크틱, 원천 품목 개 등 자원별 단위), b_r는 해당 용량, v_a는 후보의 근사 비용 절감액. 이완 LP에서 자원 제약의 dual은 해당 용량을 한 단위 늘릴 때 근사 목적의 국소 변화[비용/자원 단위]를 제공할 수 있다. 정수 문제에서는 이 값이 실제 한계 절감액과 반드시 일치하지 않는다. BOM 결합은 상호작용 항을 갖거나 배송 묶음 후보로 표현한다. 적절한 차량틱 가격 및 도크 비용은 실제 장부와 제약 변화 실험 없이는 not found.

이 구조를 뒷받침하는 2021년 Harsha et al.의 PARL은 신경망의 가치 근사와 정수계획/SAA를 결합하여 상태에 따라 바뀌는 행동 제약을 처리한다. NeurIPS 2021 워크숍 기록 https://research.ibm.com/publications/math-programming-based-reinforcement-learning-for-multi-echelon-inventory-management ; 원문 https://arxiv.org/abs/2112.02215 . 이 연구를 근거로 차량·도크 법규를 모델 출력에 대한 사후 벌점이 아닌 하드 제약으로 유지하는 방안을 제안한다. 논문이 TAKT의 운전 법규를 검증한 것은 아니다.

## 5. ML: 예측 점수 대신 배차 결정 품질을 검증하는 최근 방향

### 5.1 Decision-focused learning

Adam N. Elmachtoub, Paul Grigas (2021 온라인/2022 권호), *Smart “Predict, then Optimize”*, Management Science 68(1), 9–26, https://doi.org/10.1287/mnsc.2020.3922 ; 공개 저자 원고 https://arxiv.org/abs/1710.08005 . 선형 목적을 가진 최적화 문제에서 예측값으로 고른 행동의 실제 의사결정 손실(SPO)을 학습 대상으로 삼고, 계산 가능한 SPO+ 대리 손실을 제시한다.

$$
w^*(c)=\arg\min_{w\in\mathcal W}c^\top w,\qquad
\ell_{SPO}(\hat c,c)=c^\top w^*(\hat c)-c^\top w^*(c).
$$

w는 가능한 결정 벡터, c는 실제 비용 계수, hat c는 예측 계수. 곱의 단위는 비용. 동점 규칙을 고정한다. TAKT처럼 검열 수요와 다중 BOM으로 비용이 비선형이면 원 논문의 보장은 그대로 적용되지 않는다.

**작은 전이(제안):** 실제 후보 목록을 고정한 분기 실행의 비용 벡터로부터 다음을 평가한다.

$$
Regret(t)=C_{\hat a}(t)-\min_{a\in\mathcal A_t} C_a(t).
$$

후보별 cost label은 동일 후속 정책과 외생 시나리오로 실행한다. 평가 시 공개된 정보의 기대비용 대신 실현 비용을 사용할 경우 이는 사후 후보 oracle에 대한 진단으로만 표시한다. 실제 정책은 미래 정답을 사용할 수 없다. 예측 MAE 감소가 regret 감소를 보장하지 않는다. 모델이 낮은 우선순위의 다량 부품 수요를 정확히 예측하고, 한 개 결핍으로 조립을 막는 부품을 틀리면 그 효과는 반대일 수 있다(제안 모형으로부터의 반례).

Bo Tang, Elias B. Khalil (2024), *PyEPO: a PyTorch-based end-to-end predict-then-optimize library for linear and integer programming*, Mathematical Programming Computation, https://doi.org/10.1007/s12532-024-00255-x ; 구현 https://github.com/khalil-research/PyEPO . 훈련 데이터를 생성할 수 있고 후보 가치의 조합 선택 문제를 선형/정수 목적 근사로 구성한 경우 비교 실험에 유용하다. 전체 이산사건 엔진을 미분가능하게 재작성할 필요는 없다. 먼저 후보별 표본을 회귀·순위 모델로 평가하고, 근사 오차 때문에 실제 비용 순위가 얼마나 바뀌는지를 검증한다.

### 5.2 단계별 안전재고를 직접 학습하는 강화학습의 실증과 제약

Kevin Geevers, Lotte van Hezewijk, Martijn R. K. Mes (2023 온라인, 2024 권호), *Multi-echelon inventory optimization using deep reinforcement learning*, Central European Journal of Operations Research 32, 653–683, https://doi.org/10.1007/s10100-023-00872-2 . 공개 HTML 원문 결과: PPO로 선형·분기형·일반형 네트워크의 보유 및 backorder 비용을 각각 비교하였다. 특히 일반형 제조 기반 사례에서 모든 창고가 아니라 하류 연결이 많은 한 창고에 재고를 집중하는 행동이 나왔고, 저자 스스로 현실 제약에 따라 실행 불가능할 수 있음을 명시한다. 구체적 성과와 시간은 §6 표에 정리한다.

이것은 각 단계에 똑같은 목표 서비스 수준이나 DOC를 강제할 이유가 없음을 뒷받침하는 **특정 모형의 실증**이다. 다만 우리 공장에서 각 단계의 결품이 생산 중단으로 직접 비용을 발생시키므로 창고의 낮은 fill rate를 곧바로 허용하면 안 된다. 재고 배치의 유연성과 단일 창고 집중의 복원력 위험을 별도 평가한다. 논문 비용의 단위 및 보류 평가 방식은 우리 8.6일 장부와 다르다.

Xianliang Yang, Zhihao Liu, Wei Jiang, Chuheng Zhang, Li Zhao, Lei Song, Jiang Bian (2023), *A Versatile Multi-Agent Reinforcement Learning Benchmark for Inventory Management*, arXiv:2306.07542, https://arxiv.org/abs/2306.07542 ; 코드 https://github.com/VictorYXL/ReplenishmentEnv . 다단계·다품목 재고 환경의 규모, 협력·경쟁·일반화·강건성을 평가하며 base-stock과 (s,S) 및 MARL을 비교한다. 정식 venue 확인: not found(이 보고서는 공개 원고를 인용). 이 사례의 기본 환경은 재고 보충이며 우리 조립 BOM, 트럭/도크/휴식 시간, 검열 소비의 공동 원인까지 검증하는 대체판이 아니다.

**권고(제안):** RL이 필요하더라도 차량 경로 전체를 처음부터 학습시키지 않고, 공장·단계별 보충 보호기간/목표 분위수/후보 우선순위의 잔차 정책을 학습시킨다. 행동 필터와 최종 제약 판정은 기존 엔진이 소유한다. 훈련 및 추론에 사용하는 feature는 당시 공개된 작지·ETA만 허용한다. 기존 기준 정책과 보류판에서 동일 계산 시간 및 동일 후보 생성 예산으로 비교한다. 외부 수치로 RL 승격을 결정하지 않는다.

## 6. (c) 문헌에서 실제로 보고한 수치와 이전 가능 조건

다음 수치는 출처에서 확인한 특정 실험/행정 보고 값이다. 우리 자동차 판의 목표치, 개선률의 사전 기대치가 아니다. 출처마다 분모와 기준이 다르다.

| 출처 | 실제 보고한 숫자/조건 | 단위·분모 및 전이 여부 |
|---|---|---|
| USAID DELIVER (2011), §3, https://log.logcluster.org/sites/default/files/2024-05/USAID%20-%20Logistics%20Handbook.pdf | 일반 정상 자료 3개월 | 월별 소비 평균 산정 창. 오래된 실무 선례. 안정적 프로그램 조건; 자동차 3개월/3일 목표로 전이 불가. |
| UK NAO (2022), https://www.nao.org.uk/wp-content/uploads/2022/11/managing-NHS-backlogs-and-waiting-times-in-England-Report.pdf | 누락 의뢰 추정 760만–910만(2020-03~2021-09), 등록 대기 580만→700만(2021-09~2022-08) | elective referral/pathway 추정 및 별도 대기열 규모. 숨은 양/기록 잔량을 구분하는 구조만 이전. |
| CSIR(2024년 전력 통계), https://www.csir.co.za/media-hub/media-room/csir-releases-statistics-on-power-generation-in-south-africa-for-2024 | EAF 55%→60%, Eskom 전력 수요 평균 3% 감소 | 발전 자원 가용성 및 공급자 수요 통계. 자동차 수요/정지 계수로 환산 불가. |
| Ding et al.(2024), https://doi.org/10.1287/msom.2021.0135 | 평균 기대 regret O(log H/H), O(1/√H) | 부패성·비부패성의 이론적 수렴 차수. H는 해당 모델의 기간 수. 경험적 비용 절감률이 아님. |
| Chen et al.(2024), https://doi.org/10.1287/mnsc.2022.02476 | soft-O(L+√H), L≥Ω(log H) | 해당 모델의 누적 regret 보장. 공급함수·리드타임·유실판매 조건. TAKT의 차량 리드타임으로 보장 불가. |
| Geevers et al.(2024), https://doi.org/10.1007/s10100-023-00872-2 | 기준 대비 비용 16.4%·11.3%·6.6% 감소(선형/분기/일반형); 일반형 기준 처음 하회까지 22,000 iterations, 약 2.5시간; fill-rate 평가 100기간 중 초기 50 제외; 목표 98% | 비용은 논문의 보유·backorder 비용. 98%는 해당 사례의 fill-rate 요구로 OTIF 아님. 실제 계산 시간도 하드웨어·실험에 종속. 보류판 목표로 복제 금지. |
| Harsha et al.(2021 공개 원고), https://arxiv.org/abs/2112.02215 | 비교 알고리즘 대비 설정별 평균 개선 최대 14.7% 보고 | 논문의 장기 할인보상 및 비교 설정에 한정. 2021 워크숍 소개 페이지의 개선 수치와 비교 기준/버전이 달라 직접 합성하지 않음. https://research.ibm.com/publications/math-programming-based-reinforcement-learning-for-multi-echelon-inventory-management |
| Lei & Wagner (2026), https://doi.org/10.1016/j.ejor.2026.05.001 ; https://faculty.washington.edu/mrwagner/LW26.pdf | 단일 기간 수치 예: 정규 수요 평균 100, 표준편차 20, 판매가격 2/원가 1, 최적 주문 100, 초기 150; bootstrap 재표집 10,000회, 반복 100회 | 인공 newsvendor 예. 단위/가격은 예제 수량·화폐 단위. 초기 재고 1.5배를 TAKT 정책으로 전이하지 않음. |
| Qin et al.(2026 초고), https://arxiv.org/abs/2609.37380 | 고정 가산오차하 비정상 수요 최악의 세제곱/정상 정책 학습 제곱 차수 | H에 대한 이론적 스칼라 표본 복잡도. 틱을 독립 표본으로 세거나 실제 필요 시드 수로 바꾸면 안 됨. |

다음 수치 요청은 근거 부족으로 남긴다.

| TAKT에 필요한 실측 수치 | 결과 |
|---|---|
| BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Mikawa, Hyundai Asan, Spartanburg의 품목×상류/조립 단계별 결품 보정 DOC 목표 | not found |
| 공개 연구에서 동일 30초 tick·약 8.6일 horizon·동일 정지/완료 지각 장부를 사용한 개선률 | not found |
| 타 부품 결품에 의해 관측이 검열된 상류 소비에 대한 현장 복원 오차 및 최적 shrinkage 계수 | not found |
| 검열 강도에 따른 최적 시뮬레이터 정책의 최소 학습 기간, 적정 시드 개수, 후보 평가 예산 | not found |
| DOC(일)와 공급망 경제적 한계 가치의 공통 변환율 | not found; 비용단가·공동가용성·차량 제약이 필요 |

## 7. (d) 공개 데이터, 코드, 접근 조건 및 어떤 요소를 검증할 것인가

기존 총론에서 조사한 Stockpyl, IRP 인스턴스, FreshRetailNet 원본을 새 기여처럼 다시 나열하지 않는다. 아래는 별도 분야의 비교 자원이다. 공개 열람/다운로드 페이지는 확인했으나 파일 전체 다운로드·설치·실행은 수행하지 않았다.

| 자료 | 확인한 내용·접근 조건 | 검증 가능한 것 / 불가능한 것 |
|---|---|---|
| NHS England RTT, https://www.england.nhs.uk/statistics/statistical-work-areas/rtt-waiting-times/rtt-data-2025-26/ 및 https://www.england.nhs.uk/statistics/statistical-work-areas/rtt-waiting-times/rtt-data-2026-27/ | 월별 신규·완료·미완료 경로 XLSX 및 전체 CSV ZIP 링크 공개. NHS England 웹 정보의 OGL 재사용 정책(제3자 권리 제외) https://www.england.nhs.uk/terms-and-conditions-2/ | 미완료 상태/대기기간 장부 테스트. 누락 의뢰의 개인별 실제 정답은 아님. |
| MABIM, https://github.com/VictorYXL/ReplenishmentEnv | Apache-2.0 표시, Python 환경·config·CSV SKU 자료·BS_static, BS_dynamic, sS_static, sS_hindsight 예시. README는 MARL 훈련 Linux 테스트 명시. 각 상업 데이터 재배포 권리는 별도 확인 필요. | 재고 정책·다품목/규모 전이, 미래를 사용하는 hindsight와 운영 정책 분리. 트럭·조립 검열 모델 검증 불가. |
| PyEPO, https://github.com/khalil-research/PyEPO ; https://khalil-research.github.io/PyEPO | MIT 표시. Python 라이브러리, 선형/정수 최적화 backend. 사용 solver의 라이선스 별도; README는 라이선스가 필요 없는 solver 선택지도 설명. | 후보 선택 regret, 비용 계수 예측 손실. 실제 숨은 수요 복원·시뮬레이션 장부는 제공하지 않음. |
| Elmachtoub/Grigas 실험 코드, https://github.com/paulgrigas/SmartPredictThenOptimize | 공개 Julia 1.5.0 환경 설명, 최적화 oracle·훈련·평가 코드. 명시적 재사용 라이선스 이번 조사 not found; 공개 열람을 수정/재배포 허가로 해석하지 않음. | SPO 실험의 방법 비교. 자동차 데이터 아님. |
| Lei/Wagner의 사용 데이터, https://www.kaggle.com/c/demand-forecasting-kernels-only ; 원문 https://faculty.washington.edu/mrwagner/LW26.pdf | 저자는 원 소매 데이터를 검열 없는 수요로 가정한 뒤 인공 검열. Kaggle 접속/다운로드·데이터 사용 조건 세부 확인 not found. | 같은 원 데이터에 여러 검열 한도를 만들어 식별성 평가. 실제 결품의 숨은 정답을 직접 측정한 데이터가 아님. |
| 2026년 검열 SAA 및 정보 한계 원고, https://arxiv.org/abs/2609.39397 ; https://arxiv.org/abs/2609.37380 | 공개 원고 접근. 공식 실행 코드와 데이터 라이선스 not found. | 지원범위와 반례의 단위 시험을 독립 작성. 복잡한 공장망에 대한 재현 성능은 없음. |

### 7.1 외부 코드로부터 독립적으로 만들 최소 fixture

아래는 본 보고서의 검증용 작은 인공 데이터이며 공개 논문이나 OEM의 실측 데이터가 아니다.

| fixture | 관측 입력 | 평가 정답 / 기대 결과 |
|---|---|---|
| S0: 숨은 꼬리 | 판매 20, 한도 20인 관측만 N회 | D=25와 D=100 두 세계 모두 가능. 점추정이 하나로 확정되면 실패. |
| S1: 적격 관측 | (한도,관측)=(10,10),(30,15),(30,25),(5,5), 조사 수준 j=20 | j에서 적격 표본 n_j=2, 경험 CDF=1/2. 나머지 두 관측은 적격 아님. |
| S2: 공동 검열 | A 100개, B 0개, 제품 1개당 A/B 각 1개, 공개된 신규 작지 20개 | A도 실제 소비 0이나 요구 20. A 재고만을 기준으로 j에 대한 정확 관측 플래그를 켜면 실패. |
| S3: 숨은 큐와 취소 | 기존 미처리 10, 신규 5, 완료 4, 취소 2 | 동일 단위 잔량 9. 아직 발행되지 않은 가상 작지는 별도. |
| S4: 목표 일수 구간 | I=20개, 적격 잠재 평균 [10,40]개/일 | DOC 범위 [0.5,2]일; 미래 ETA/잔량 반영 전의 산술 확인. |
| S5: 경제 우선순위 역전 | a의 시나리오 가치 (10,-10), b의 (2,2), 동일 차량, hold=0 | 단순 동일 확률 평균은 a 0, b 2. 최악 regret은 a 12, b 8, hold 10. a의 가치 부호 불확실. |
| S6: 장거리 후속 전달 | 상류 도착 20틱 뒤, 가공 60틱, 후속운송 40틱 | H=50에서 즉시 조립 가치는 없음. H≥120에서 후속가치 평가 가능(다른 조건 충족 시); 전역 가치 0으로 단정 금지. |
| S7: 제약 경쟁 | 동일 차량 슬롯 1, a/b 각각 사용량 1, 두 가치 양수 | 둘 다 동시에 채택 불가. 이완 LP의 가격과 실제 조합 해가 다른 경우 표시. |
| S8: forecast regret | 실제 후보 비용 (5,9), 모델1 추정 (4,8), 모델2 추정 (7,6) | 모델1은 후보1, regret=0; 모델2 후보2, regret=4. 순위 손실이 별도 기록되어야 한다. |

S1은 Han et al. 식 (5.1) 동기, S0은 Hssaine & Sinclair 동기, S5/S8은 강건 regret과 SPO 동기다. 근거 https://arxiv.org/abs/2609.39397 ; https://arxiv.org/abs/2412.01763 ; https://arxiv.org/abs/1710.08005 . 나머지 수치는 설계용 산술 반례다.

## 8. (e) TAKT에서 재현 가능한 검증: 총론과 다른 세 개의 반증 가능한 가설

실험은 코드 수정/실행 없이 계획으로만 제시한다. 기존 총론의 요구량 복원, 원 장부·수정 장부, 공통 작지 OTIF 정의, 비선견성, 짝 재실행 등을 전제하고 중복 설계 대신 **식별성, 이동계획, 결정 학습의 추가 검증**에 집중한다.

### 8.1 가설, 기준 팔 및 통제

H1(정보): 동일 공급 차단 이력이라도 직접 요구/특징 및 관측 지원 정보가 있으면 수요와 목표 재고의 식별 오류를 줄인다. H2(제어): 도착·가공·후속운송의 시간과 불확실성을 고려하면 고정 단계별 DOC 부족을 직접 점수화하는 것보다 장부의 선택 regret이 작아진다. H3(ML): 동일한 계산 예산에서 배차 손실을 학습한 후보 우선순위가 예측오차 중심 모델보다 유리한 실제 결정을 만든다. 각각의 근거 및 전이는 §2, 4, 5(https://arxiv.org/abs/2412.01763 ; https://doi.org/10.1016/j.eswa.2022.117156 ; https://doi.org/10.1287/mnsc.2020.3922)이다.

| 팔 | 유일한 변화 | 검증 목적 |
|---|---|---|
| A0 | 현재 실제 배차 정책 그대로 봉인 | 전체 승격 기준 |
| A1 | 기존 총론의 요구량/단계별 보호기간 추정, 지역 부족 및 ETA의 규칙 기반 후보 점수(아직 미구현이라면 구현 후 동결) | 강한 단순 baseline; 다른 인접 방법은 이것보다 좋아야 함 |
| A2 | A1 + 지원 범위/구간/계획-관측 수축; 미식별 플래그 | H1. 동일 후보·차량 제약으로 정보 효과 분리 |
| A3 | A2 + 경쟁 후보의 시나리오 이동계획 및 유한 horizon regret | H2. 후보 목록과 평가예산 동결 |
| A4a | A3와 동일 특징/학습 자료/모델 크기에서 수요 예측 오차 기반 학습 | H3 비교 기준 |
| A4b | A4a와 동일하고 후보 가치 또는 decision-regret 목적만 변경 | H3 비교 |
| O | 모든 후보를 충분히 길게 재실행한 평가 전용 사후 oracle | 실제 알고리즘 아님. 후보 생성의 한계/근사의 한계를 구분 |

A1은 A0의 원래 구현이라고 가정하지 않는다. A0를 실제 켜져 있는 기준판에서 읽고, A1을 새 통제 팔로 선언한다. A3에서 시나리오 수와 계산 시간 예산이 증가한다면 A2도 동일 시간 한도의 후보 평가 baseline을 별도 보고하여 공정 비교한다. 기존 판정 계약의 마진을 읽을 수 없는 경우 사용자 승인 전 신규 배포 판단은 하지 않는다.

### 8.2 데이터 분리 및 독립 시드

아래 숫자는 실행을 구체화하기 위한 **제안값**, 문헌에서 보장한 표본 크기나 사용자 승인값이 아니다.

- 개발: EU-LEIPZIG에서 외생 시드 11001–11030을 사용해 계측 및 훈련, 12001–12015로 검증 및 모든 파라미터 동결.
- 동일 판 보류: Leipzig 시드 13001–13030, 초기 조건은 A0 봉인판과 동일.
- 구조 보류: Hyundai Asan 판을 사전에 하나 고정, 시드 14001–14030. 가능하면 Mikawa 및 Spartanburg도 탐색이 아닌 별도 15001–15030, 16001–16030 평가로 사용. 코드/판 ID 실제 존재·사용가능 여부 미확인; 해당 판이 없다면 이름을 조용히 바꾸지 않고 미실행 보고.
- 다른 판과 훈련 시드에서 동일 초기재고·작지 생성 규칙·차량 수·운전 제약·비용율·도크를 기준과 모든 팔에 공통 적용한다.
- 각 판/시드의 외생 수요·고장·운송 오차는 사건 ID 기반 난수 스트림으로 저장한다. 서로 다른 행동 순서가 난수 스트림을 소비하는 순서를 바꾸지 않게 설계하고 no-op 분기가 같은지 검증한다.

실험 시작 전에 seed split, 코드 해시, 판 해시, 각 팔의 config, 후보 예산, 비용 및 OTIF 비열등 마진, 주 비교를 봉인한다. 30쌍은 검정력 보장이 아니다. 훈련판 차이의 분산 s_d와 기존 계약의 탐지할 최소 개선 delta로 필요한 수를 별도 산정할 수 있다(정규 근사에 따른 설계식):

$$
n\approx \left[\frac{(z_{1-\alpha/2}+z_{1-\beta})s_d}{\delta}\right]^2.
$$

alpha는 양측 오류확률, beta는 제2종 오류, z는 표준정규 분위수; s_d와 delta는 같은 비용 또는 percentage-point 단위. pilot에서만 계산하고 보류 결과를 보고 n을 늘리거나 마진을 바꾸지 않는다. 정확한 n과 효과크기 not found. 기존 총론의 CRN/짝 분석을 그대로 적용한다(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q109/webgpt.md).

### 8.3 검열 실험: 수요 복원의 식별성과 실패 영역

독립 생성한 고정 작지 스케줄 D*를 먼저 충분히 공급된 시뮬레이션 fixture에서 기록한다. 이 자료에 인공 검열을 적용하여 대조한다. 개발 단계에서 검열 강도 수준을 다음처럼 정의한다(설계값): 신규 요구 기회 기준 0%, 25%, 50%, 75%의 기회를 차단하거나 일부 품목의 공급 한도를 줄인다. 목표 비율과 실현 비율은 다르므로 둘 다 기록하고 작업 기회 수를 분모로 한다. 타품목 결품, 자기품목 결품, 진짜 무수요, 정상 가동을 별도 층화한다. 정상 구간에서 뽑은 원래 관측을 숨기면 마스킹 검증 정답으로 사용 가능하나 실제 결품 구간의 반사실 수요가 직접 관측되었다고 주장하지 않는다.

$$
Bias=\frac{\sum(\hat d-d^*)}{\sum d^*},\qquad
WAPE=\frac{\sum|\hat d-d^*|}{\sum d^*},\qquad
C_{\mathrm{int}}=\frac{1}{N}\sum_{n=1}^{N}\mathbf1(d_n^*\in[L_n,U_n]).
$$

합은 동일 SKU 단위의 고정 요구 cohort, N은 평가 가능한 예측 구간 수. 총 d*=0이면 WAPE/Bias NA와 허위 양의 요구량 별도. 다른 단위는 품목별 계산 후 macro 집계. 구간 포함률과 함께 유한 구간의 평균 폭[개], unbounded/unknown 비율을 보고한다. 전구간 [0,∞]를 내면 포함률 100%가 되므로 그것만 성능으로 보고하지 않는다. coverage certificate 통과 영역과 미통과 영역을 분리하고, 미통과를 숫자 오류의 은폐로 쓰지 못하게 coverage rate도 기록한다.

실제 네트워크에서는 상류 신규 작지 발행이 정책에 따라 달라질 수 있으므로 동일 고정 D*를 강제하지 않는다. 공통 외생 최종 고객 주문 cohort 및 전체 장부로 평가하고 새로 생성된 내부 작지 및 대기열을 따로 본다. 이는 NHS 대기열의 신규/완료/미완료 구분과 검열 연구에서의 정보 지원 개념을 적용한 설계다(https://www.england.nhs.uk/statistics/statistical-work-areas/rtt-waiting-times/ ; https://arxiv.org/abs/2609.39397).

### 8.4 가치·순위 검증과 지평선 민감도

각 개발판과 보류판에서 후보가 실제 경쟁하는 배차 시점들을 사전 규칙(예: 일정 사건 ID 해시, 결품/비결품 층화)으로 추출한다. 미래 결과를 보고 고르지 않는다. 스냅샷 복제본에서 모든 선택 가능한 후보를 계산 예산 내 평가하되 누락 후보 수를 보고한다. hold만이 아닌 실제 차선 후보도 포함한다. 동일 후속 정책을 사용한 여러 외생 미래 시나리오에서 가치의 범위와 순위를 기록한다. 평가용 실현 경로를 정책에 숨긴다.

실현 사후 regret 이외에 고정된 정보로 실행 가능한 정책의 시나리오 평균비용 regret을 별개 산정한다. 최선 후보를 미래를 보고 시나리오마다 고르는 사후 oracle은 성능 상한 진단이지 정책 baseline이 아니다.

보호기간을 측정한 후보의 입고·가공·다음 운송 리드타임에 따라 동결한다. 짧은 H(첫 입고/생산 전까지만), 전체 후속 경로를 포함한 H, 남은 판 전체 horizon을 비교하되 어떤 경우도 판 내부 비용과 판 밖 추정치를 섞지 않는다. 상류 전달 지연으로 짧은 H에서 모든 상류 후보 가치가 0이 된다면 짧은 가치 근사기의 한계를 인정한다. H가 늘면서 후보 순위가 자주 바뀌면 최종 점수로 채택하지 않는다.

원 지각 장부 외에 판 종료까지 열린 작지의 발생 지각을 포함하는 비교용 보정 장부를 보존한다. 원 장부의 완료시 과금 구조는 실험 팔 사이에서 몰래 바꾸지 않는다. 보정 장부는 총론과 동일한 평가 규약에 따라 별도 계산한다. 단순 외부 newsvendor 보상에 맞추기 위해 정지·지각·차량 장부를 변경하지 않는다.

### 8.5 성과와 반증 기준

한 독립 짝 r의 비용 차 X_r=C_new,r−C_base,r, OTIF 차 O_r=100(OTIF_new,r−OTIF_base,r), 각각의 짝 표본 평균과 표준편차를 계산한다. 기존 계약을 따라 95% 짝 t 구간 또는 사전 지정 시드쌍 bootstrap 민감도 분석을 사용한다. 비용과 OTIF 개선 방향이 다르면 하나만 골라 보고하지 않는다. 총론의 판정 계약/짝 통계 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q109/webgpt.md . 지표의 평가 단위는 틱이 아니라 독립 시드 짝이다.

| 가설/계층 | 기각 또는 승격 금지 조건 |
|---|---|
| 정보 식별 H1 | 고정 인공 반례에서 동일 검열 관측을 갖는 다른 수요 세계를 확정 구분했다고 주장, 공동 검열 플래그 실패, 미래 누출이 있으면 구현 기각. 보류에서 A2의 검열층 Bias/WAPE 개선이 없거나 과도한 과대추정·무한 구간만 보고하면 H1의 실용성 반증. |
| 이동계획 H2 | A3의 후보 regret이 A2보다 보류 사례에서 악화되거나, 좁은 계획 지평선이 상류 가치와 비용을 구조적으로 무시하거나, 동일 계산 예산에서 이득이 없으면 후보 최종 선정기로 승격 금지. |
| 의사결정 중심 학습 H3 | A4b가 A4a보다 보류판에서 실제 후보 선택 regret 또는 전체 경제/서비스 계약을 개선하지 못하면 결정 중심 학습 추가의 이득 미입증. 비용 순위 정확도만으로 채택하지 않음. |
| 경제·서비스 | 주 비교에서 보정 비용 차 CI의 하한이 승인 마진을 초과하거나 OTIF 차 CI의 상한이 허용 손실 아래면 실패. 구간이 판정선을 넘나들면 보류. 원 장부에서만 개선되면 종료 검열 효과 조사. |
| 제약/정합성 | 새 법규 위반, 허용되지 않은 blocked 작지, 재고/차량 중복, 잘못된 후보 실행, 재현 불일치가 발생하면 경제 지표 개선과 무관하게 승격 금지(기존 계약 준수). |
| 전이 | Leipzig만 개선하고 Asan 보류판의 계약에 실패하면 범용 단계별 재고 정책 가설 반증; 현지 튜닝과 구분. |
| 계산 | 운영 배차의 기존 예산 초과, 계산 시간에 맞춰 후보를 줄였을 때 유익한 상류 후보의 체계적 누락이 있으면 배포 거부. |

불확실성은 실패를 숨기기 위한 말이 아니다. 식별되지 않은 값, 실험의 부호가 바뀐 값, 통계 구간이 판정선을 넘는 값을 각각 저장한다. 실제 비용 개선률/OTIF 변화/최적 목표일수는 아직 **not found**(실험 미수행).

### 8.6 구현 인터페이스와 의사코드

다음은 신규 구현의 인터페이스 제안이다. 실제 저장소 엔진 코드는 이번 작업에서 열어 확인하거나 수정하지 않았다.

    dispatch(t, state, visible, frozen_config):
        req = get_visible_deduplicated_requirements(visible)
        observations = get_past_consumption_and_joint_block_masks(state)
        support = assess_qualified_observations(req, observations)
        uncertainty = demand_bounds_or_conditioned_scenarios(req, support)
        target = stage_protection_targets(uncertainty, visible_known_etas)
        candidates = enumerate_feasible_actions(state, target, include_hold=True)
        features = project_joint_material_shortage(candidates, uncertainty)
        finalists = choose_under_fixed_budget(features)
        for action in finalists:
            action.value_interval = compare_alternatives_in_scenarios(action, state)
            action.regret = scenario_regret_with_common_reference(action)
        chosen = select_feasible_action_using_frozen_rule(finalists)
        log_information_certificate_and_cost_uncertainty(chosen, support, uncertainty)
        reserve_source_stock_and_truck_once(chosen)
        return chosen

권장 감사 필드: demandSource, requestId, exposureMask, targetQuantity, qualifiedCountByThreshold, censoringBoundary, lower/upperDemand, dataVersion, unknownReason, scenarioSetVersion, baselineAction, etaToAssemblyDistribution, costInterval, rankStability, solverFeasible, candidateBudget, actualAction, propensity(탐색 정책이면), pairedRunId. 이들은 새로운 사용자 설정을 확정한 것이 아니라 설계 후보이다. 현재 단일 재고 수치만을 유지하는 프로젝트 특성상 물리적 lot identity가 있는 것처럼 추적하지 않고 요구/공급 배분 ID는 회계적 대응으로 사용한다.

## 9. 확립, 실증, 가정, 접근 한계

**확립(조건부):** 검열된 수요 자료에는 부분 식별 한계가 있으며, 제한된 정보 지원으로도 의사결정을 학습할 수 있는 경우와 그렇지 않은 경우가 존재한다. 단일 기간 regret, 다기간 비용 분해 및 학습 하한은 각각 논문 가정에 국한된다. https://arxiv.org/abs/2412.01763 ; https://arxiv.org/abs/2609.37380 ; https://arxiv.org/abs/2609.39397 (후자 두 편은 2026년 초고).

**실무/실증:** 의료는 소비량에 결품 영향을 반영하고, 의료 대기 통계는 신규·완료·미완료의 경계를 보존한다. 전력의 실제 공급/가용성/공급자 수요의 변화는 별도 측정된다. 특정 다단계 재고 RL의 비용 개선은 실증되었으나 차량 경로와 BOM 검열은 다른 문제다. https://log.logcluster.org/sites/default/files/2024-05/USAID%20-%20Logistics%20Handbook.pdf ; https://www.england.nhs.uk/statistics/statistical-work-areas/rtt-waiting-times/ ; https://www.csir.co.za/media-hub/media-room/csir-releases-statistics-on-power-generation-in-south-africa-for-2024 ; https://doi.org/10.1007/s10100-023-00872-2 .

**전이하지 않을 주장:** 유실판매 꼬리 비용이 모든 정책에서 일정하다는 가정, 장기 수렴률의 단기 자동차 판 전이, 재고 집중에 따른 외부 연구의 절감률, 임의의 고정 수요 상한·서비스 목표·탐색 수량의 전이. 각각 근거가 없는 TAKT 확장은 not found. 초기 공급이 충분한 데이터가 있어도 미래 수요·공급의 상태 변동이 다르면 지원 조건을 재검사해야 한다.

**접근 한계와 작성자의 선택:** 기존 GitHub 총론의 본문 및 전체 절·출처 목록을 읽어 중복을 줄였다. 2026년 arXiv HTML 원문 및 저자 공개 Lei/Wagner PDF 텍스트, Geevers 등의 공개 HTML 논문, MABIM 원고/저장소, NHS·CSIR 기관 페이지를 열어 확인했다. 일부 학술 출판사에서는 초록/하이라이트까지만 접근되었으며 Qian의 원문 상세 수식, 자전거 공유/혈액 논문 상세 수치는 확인하지 못했다. USAID, Lei/Wagner, NAO PDF는 본문 텍스트를 확인했으나 페이지 스크린샷 호출은 캐시 오류로 실패했다. 2026년 두 9월 초고의 최종 출판 및 독립 재현 여부는 확인되지 않았다. Hssaine & Sinclair의 2026 Management Science 표기는 저자의 논문 목록 및 DOI에 근거하며 원고와 최종본의 변경 내용은 확인하지 못했다. 자료 및 코드를 내려받아 실제 실행하지 않았고 TAKT의 실제 정책/판정 계약/실험 로그는 직접 읽지 않았다. 보고서의 인공 숫자, 실험 팔, 시드 범위, 마스킹 강도, 보류판 선정, 구간형 평가와 1차 근사기는 작성자가 재현성과 반증을 위해 제안한 선택이며 기존 승인 설정이 아니다. 실측 개선 효과를 주장하지 않는다.

## 10. 이번 관점이 우리 사례에서 바꾸는 것 → 지원 출처

| 권고(변경점) | 지원 출처 URL |
|---|---|
| 1. 관측 지원 증명 없는 목표량은 미식별로 표시하고 직접 요구 계측을 우선한다. | https://arxiv.org/abs/2412.01763 ; https://arxiv.org/abs/2609.39397 ; https://doi.org/10.1287/msom.2021.0135 |
| 2. 등록 미처리, 미발행 잠재 요구, 정상 무수요를 분리하며 결품 기록을 정상 소비로 평균하지 않는다. | https://log.logcluster.org/sites/default/files/2024-05/USAID%20-%20Logistics%20Handbook.pdf ; https://publications.parliament.uk/pa/cm5803/cmselect/cmpubacc/729/report.html ; https://www.england.nhs.uk/statistics/statistical-work-areas/rtt-waiting-times/ |
| 3. 배차 순위와 절감 금액의 인증을 분리하고 미식별 꼬리 및 강건 regret을 기록한다. | https://arxiv.org/abs/2609.37380 ; https://doi.org/10.1016/j.ejor.2026.05.001 |
| 4. 단계별 목표는 시간 투영과 이동계획의 후보 생성에 사용하고 가공·후속 운송을 포함한다. | https://doi.org/10.1016/j.eswa.2022.117156 ; https://doi.org/10.1007/s10100-023-00872-2 |
| 5. 차량·도크·원천재고 제약과 실제 경쟁 대안의 기회비용을 보존한다. | https://arxiv.org/abs/2112.02215 ; https://doi.org/10.1016/j.cie.2023.108991 |
| 6. 예측 MAE보다 보류판의 선택 regret·전체 장부·OTIF 계약을 우선하고 동일 예산으로 강한 baseline과 비교한다. | https://doi.org/10.1287/mnsc.2020.3922 ; https://github.com/khalil-research/PyEPO ; https://arxiv.org/abs/2306.07542 |
| 7. 인공 검열/보류판을 사용하여 관측 지원과 전이 실패를 반증한다. 현장 숫자를 직접 수입하지 않는다. | https://arxiv.org/abs/2412.01763 ; https://faculty.washington.edu/mrwagner/LW26.pdf ; https://github.com/VictorYXL/ReplenishmentEnv |
