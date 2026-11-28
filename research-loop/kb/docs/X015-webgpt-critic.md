---
id: X015-webgpt-critic
question_id: X015
domain: dispatch-loading
source: webgpt-critic
title: 의사결정 손실 중심 예측 교정
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #15 — 도착시각 예측 오차를 줄이는 것과 실제 더 좋은 배차를 고르는 것이 같은 목표인지 따로 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X015 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X015 비판적 연구보고서 — 결정 지향 운송 예측의 실패 조건과 반증 계약

조사일: 2026-11-28 KST. 대상: TAKT 지역 제조 물류의 29대 트럭 배차. Deep Research 미사용. 일반 검색으로 논문 출판 페이지, 저자 공개 본문, 공개 심사 원고, 원논문 부록, 구현 저장소 및 프로젝트 문서를 확인하였다.

## 0. 판정: 가능한 것과 채택할 만한 것은 다르다

**결정 지향 지도학습(DFL)이 일반 예측 오차의 개선 없이도 배차를 개선할 수 있다는 존재 명제는 성립한다. 그러나 DFL이 항상 일반 회귀보다 낫다는 명제는 거짓이다. TAKT에서 기존 장부와 서비스까지 개선한다는 실증은 not found.** 특히 결정이 이미 충분히 분리되어 있는 경우, 조건부 평균을 잘 추정할 수 있는 경우, SPO+ 대리손실의 분포 가정이 깨지는 경우, 훈련과 시험의 최적화 제약이 달라지는 경우, 학습 비용이 제한된 경우에는 오히려 일반 지도학습을 유지하는 것이 합리적이다. 근거: Hu, Kallus & Mao (2022, Management Science), https://doi.org/10.1287/mnsc.2022.4383 ; Elmachtoub & Grigas (2022, Management Science), https://arxiv.org/pdf/1710.08005 ; Elmachtoub, Lam, Lan & Zhang (2025, AISTATS), https://proceedings.mlr.press/v258/elmachtoub25a.html .

기존 일반 조사 원문을 GitHub master에서 읽었다. 파일: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X015/webgpt.md ; 조회한 blob SHA 6709bb1e470957af023b0fe92b9519497e84dcba. 기존의 5×5 최단경로 성공 그림, 두 길의 SPOT 성공 재현, 일반 정의 및 실행 설계는 다시 장황하게 소개하지 않는다. 이번에 새로 추가한 핵심은 (i) 회귀가 더 빠르게 regret을 낮출 수 있다는 정리, (ii) 모형이 거의 잘 지정된 경우에도 존재하는 역전, (iii) 원논문 자체의 비일관성 반례, (iv) 과업 변경 시 실제 보고된 열세 수치, (v) 일반 회귀와 SPO+의 비대칭 잡음 반례 직접 실행, (vi) 부분 피드백에서의 비교 및 현장 적용의 반증용 검사이다.

| 반대 가설 | 증거 수준 | TAKT 판정 |
|---|---|---|
| 평균 비용을 잘 예측하면 추가 DFL 이익이 0일 수 있다 | 수학적 정리, 후속 연구 | 기준 회귀를 약하게 만들지 말 것 |
| SPO+를 완벽히 최소화해도 실제 기대 비용이 더 나쁠 수 있다 | 원논문 부록 반례, 본 조사 독립 구성 및 실행 | 대리손실 감소만으로 채택 금지 |
| 동일 비용 분포에서 출발·도착 제약을 바꾸면 성능이 역전된다 | ICLR 2024 공개 제출 원고의 합성 실험; 미출판 수준 | 과업 전이 별도 평가 |
| 적은 자료에서 물리적으로 잘못된 ETA가 나올 수 있다 | AAAI 2025 저자 실험 및 추론 | 시간 추정과 배차 점수 분리 |
| 동일 29대 시드에서 전체 비용 및 법규·서비스를 개선했다 | not found | 채택 보류 |

증거 구분: **[정리]** 조건부 수학적 사실, **[출판 실험]** 특정 실험에서 논문 저자가 보고한 값, **[미출판 실험]** 공개 원고 수준, **[직접 구성/실행]** 본 조사에서 만든 반례, **[설계]** 이 프로젝트에 권고하는 실험 선택, **[미확인]** not found. 연구자가 제시한 양의 결과를 독립 재현으로 부르지 않는다. 공개 제출 원고는 정식 출판과 구분하며, 재현 실패 논문이 확인되지 않은 곳에서는 단지 not found라고 쓴다.

## 1. 강한 반대 이론: 일반 예측이 최적인 경우

### 1.1 조건부 평균과 최적화의 교환 — 비교의 필수 기준

[정리/도출] 결정 시점 정보 X=x, 관측 가능한 공동 후보 집합 S(x), 실제 비용 벡터 C, 선택 벡터 w, 조건부 평균 \(\mu(x)=E[C\mid X=x]\)라 하자. w는 미래 실현 C에 의존하지 않는, 현재 정보로 선택된 무차원 벡터이다. 비용 C는 통화 또는 게임 비용 단위, 모든 성분이 일관된 단위여야 한다.

$$
\min_{w\in S(x)}E[C^\top w\mid X=x]
=\min_{w\in S(x)}\mu(x)^\top w.
$$

제곱손실은 조건부 평균에서 최소가 된다.

$$
E[\|C-a\|_2^2\mid x]
=E[\|C-\mu(x)\|_2^2\mid x]+\|a-\mu(x)\|_2^2.
$$

따라서 목적이 실제 기대 선형 비용이고 제약이 현재 정보로 확정되어 있으며 일반 회귀가 \(\mu\)를 정확히 복원한다면, 그 뒤 같은 정확한 최적화기를 쓰는 절차가 Bayes 최적이다. 다른 학습손실로 이를 엄격히 개선할 수 없다. MAE는 일반적으로 평균이 아니라 조건부 중앙값을 겨냥하므로 MAE만 기준으로 사용하면 평균 비용 최적화에서는 약한 상대가 될 수 있다. 출처: Hu, Kallus & Mao, 2022, Management Science 68(6), 4236–4245, 식 (1), https://doi.org/10.1287/mnsc.2022.4383 ; 공개본 https://arxiv.org/pdf/2011.03030 . 위 등식은 조건부 기대값의 선형성 및 제곱의 전개에서 도출한 것이다.

[직접 구성] 예측 오차가 커도 선택이 바뀌지 않는 경우와 달리, 이 정리는 **잘 지정된 회귀로서는 더 개선할 공간이 없을 수 있음**을 보여준다. \(w_\mu=\arg\min\mu^\top w\), \(w_f=\arg\min f(x)^\top w\), \(e=f(x)-\mu(x)\)로 놓으면,

$$
0\le \mu^\top(w_f-w_\mu)
\le e^\top(w_\mu-w_f)
\le \|e\|_* D_S,\qquad
D_S=\sup_{u,v\in S}\|u-v\|.
$$

여기서 \(\|\cdot\|_*\)는 대응 쌍대 노름이다. 두 번째 부등식은 \(f^\top(w_f-w_\mu)\le0\)에서 나온다. 유한 후보의 최적해가 유일하고 차선과의 기대 비용 격차 \(\Delta(x)>0\)일 때 \(\|e\|_*D_S<\Delta(x)\)이면 오선택 자체가 불가능하다. 비용 오차가 있어도 충분한 margin이면 regret은 0이다. [직접 도출; 같은 문제 구조 출처] https://arxiv.org/pdf/2011.03030 .

이 조건에서 DFL은 적어도 배차 선택 측면에서 불필요하고, 물리 시간 예측이 다른 업무에 쓰이는 경우에는 일반 회귀가 더 가치 있을 수 있다. 반대로 시간과 생산 가치의 곱, 마감 초과의 양의 부분, BOM 보완재, 확률적 제약으로 목적 자체가 비선형이라면 단순 평균 대입은 정당화되지 않는다. 이는 DFL 필승이 아니라 올바른 하류 확률모형도 비교해야 한다는 뜻이다. 근거: Cameron, Hartford, Lundy & Leyton-Brown (2022, AAAI), https://www.cs.ubc.ca/~kevinlb/papers/2021-Learning-Before-Optimizing.pdf ; https://doi.org/10.1287/mnsc.2022.4383 .

### 1.2 회귀가 regret 수렴률에서 더 빠를 수 있다

Hu, Kallus & Mao (2022), Fast Rates for Contextual Linear Optimization, Management Science 68(6):4236–4245, https://doi.org/10.1287/mnsc.2022.4383 ; 저자 공개본 v3 https://arxiv.org/pdf/2011.03030 .

[정리] 저자들은 ETO(추정 후 최적화)와 IERM(유도된 결정 경험위험 최소화)을 비교하였다. 정해진 다면체, 유계 비용, 독립 표본 및 참 회귀함수에 대한 모형 가정 아래, 거의 동률인 인스턴스가 드문 정도에 따라 ETO가 더 빠른 regret 수렴률을 달성한다. 원문 §3, Theorems 6–8.

예컨대 정규화된 최적해 격차의 작은 값 확률에 \(P(0<\Delta(X)\le\delta)\le K\delta^\alpha\)와 같은 margin 조건이 성립한다고 하자(설명용 단순 표기이며 정확한 gap 정규화는 원문 Assumption 2를 사용). \(\alpha\ge0\), \(K\)는 상수, \(\Delta\)는 기대 목적 비용 차이다. 회귀의 점별 오차 꼬리가 \(P(\|\hat f(x)-f^*(x)\|\ge u)\le C_1\exp(-C_2a_nu^2)\)로 제어되면 Theorem 8의 ETO regret 상계는 \(O(a_n^{-(1+\alpha)/2})\)이다. \(a_n=n\)인 상황의 ETO는 \(O(n^{-(1+\alpha)/2})\). IERM에 대해서는 조건부 정책 클래스의 복잡도 및 margin을 사용한 \(n^{-(1+\alpha)/(2+\alpha)}\) 차수의 상하계(로그·복잡도 인자 생략)가 나온다. 예시 \(\alpha=1\)에서는 각각 \(n^{-1}\)과 \(n^{-2/3}\). 이 차수는 특정 가정하의 이론이지 29대 판의 수치 예측이 아니다. 출처: https://arxiv.org/pdf/2011.03030 , §3.

[출판 실험] 같은 논문의 Figure 2 및 Appendix E.2에서 stochastic shortest path, 훈련 n=50,100,…,1000, 각 n 50회 반복, 시험 X 10,000개로 비교하였다. 올바른 선형 모형 및 유연한 커널에서 ETO가 SPO+보다 좋은 경우를 보고했으며, 잘못 지정된 선형 모형 안에서는 SPO+가 유리할 수 있어도 절대 regret이 여전히 클 수 있다고 지적하였다. 커널 SPO+의 Gurobi 재정식화는 n>500에서 너무 느려 SGD로 전환하였다. 정확한 그림 원자료·조건별 MSE/MAE–regret 쌍은 not found; 그림 스크린샷 요청은 캐시 오류여서 육안 숫자를 새로 추정하지 않았다. 출처: https://arxiv.org/pdf/2011.03030 , Figure 2, Appendix E.2.

중요한 제한: IERM의 정리와 SPO+의 경험 결과는 서로 다른 대상이다. 해당 논문도 정리가 SPO+에 직접 적용되지는 않는다고 명시한다. 프로젝트에서는 결정 상태가 종속적이고 S가 가변적이므로 n을 단순히 로그 행수로 넣어 이 차수를 예측하는 것은 오용이다.

### 1.3 SPO 창안자 자신이 참여한 후속 연구에서도 결과가 역전된다

| 문헌 | 반대 결과 | 적용 금지 범위 |
|---|---|---|
| Elmachtoub, Lam, Zhang, Zhao (2023 최초, 2025-05-22 v4 arXiv), Estimate-Then-Optimize versus Integrated-Estimation-Optimization versus Sample Average Approximation | 참 모형을 포함하고 충분한 자료 및 정칙성 조건이 있는 비선형 확률최적화에서 ETO가 IEO보다 점근 regret 분포 전체에서 확률적 우위 | 임의의 정수 VRP·유한표본·SPO+ 우위를 뜻하지 않음. 정식 저널 확정 정보 not found. https://arxiv.org/abs/2304.06833 ; https://arxiv.org/pdf/2304.06833 |
| Elmachtoub, Lam, Lan, Zhang (2025, AISTATS, PMLR 258:1594–1602), Dissecting the Impact of Model Misspecification in Data-Driven Optimization | 모형이 거의 올바르면 일반 추정법이 유리할 수 있으며 오지정 정도에 따라 결과가 달라짐 | DFL 선호를 결정하는 보편 오지정 수치 없음. https://proceedings.mlr.press/v258/elmachtoub25a.html |
| Lan, Liao, Elmachtoub, Kroer, Lam, Zhang (2025, NeurIPS 38), The Bias-Variance Tradeoff in Data-Driven Optimization | 국소 오지정에서는 결정 편향과 분산의 균형이 달라짐 | 모형 복잡도·표본 크기·비용 구조에 의존. https://proceedings.neurips.cc/paper_files/paper/2025/hash/679af5aecb2524a3a3a039be12c13fae-Abstract-Conference.html |

[설계] 우리 판에서 선형 MAE/MSE 하나만 쓰지 말고 동일 입력의 더 적절한 비선형 PFL도 공정한 계산예산 안에서 경쟁하게 한다. 기존 회귀가 잘 맞는 하위 집단, 후보가 거의 동률인 하위 집단, 큰 margin 집단으로 평가를 분해한다. DFL의 선형 기준 상대 이득이 유연한 회귀 기준에서도 유지되는가를 물어야 한다.

### 1.4 비선형 결합을 잘못 해석하는 함정

Cameron, Hartford, Lundy & Leyton-Brown (2022), The Perils of Learning Before Optimizing, AAAI, https://www.cs.ubc.ca/~kevinlb/papers/2021-Learning-Before-Optimizing.pdf . 평균 예측의 여러 요소를 비선형 결합할 때 두 단계 방식이 극단적으로 나빠질 수 있는 구성뿐 아니라 두 단계 방식이 최적인 구성을 보인다. 이것은 '비선형이면 DFL'이라는 결론이 아니다.

[직접 도출] 예컨대 두 부품 A,B가 함께 도착해야만 비용 b가 절감될 경우, 도착 여부 \(I_A,I_B\in\{0,1\}\), b [비용]에 대해 기대 절감은 \(bE[I_AI_B\mid x]\)이다. 개별 평균만 곱한 \(bE[I_A\mid x]E[I_B\mid x]\)와의 차이는 \(b\operatorname{Cov}(I_A,I_B\mid x)\)이다. 같은 도크 또는 같은 조립 라인을 공유하면 독립성 가정이 중요하다. 이때 유연한 일반 회귀로 **공동 완료 가치 자체** 또는 공동 분포를 추정하고 동일 최적화기를 쓰는 비교가 필요하다. DFL 팔만 더 좋은 목적을 받고 회귀 팔에는 잘못된 분리 목적을 주면 손실함수의 효과를 검증한 것이 아니다. 프로젝트의 BOM 및 상류 가치 문제 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

## 2. SPO/SPO+ 자체의 실패: 대리손실, 동률, 계산

### 2.1 식을 정확히 쓰지 않으면 실패가 감춰진다

[정리] Adam N. Elmachtoub & Paul Grigas (2022), Smart “Predict, then Optimize”, Management Science 68(1), 9–26, https://pubsonline.informs.org/doi/10.1287/mnsc.2020.3922 ; 공개본 https://arxiv.org/pdf/1710.08005 .

\(z^*(c)=\min_{w\in S} c^\top w,\ W^*(c)=\arg\min_{w\in S}c^\top w,\ w^*(c)\in W^*(c)\).
실제 고정 oracle의 regret \(r(\hat c,c)=c^\top w^*(\hat c)-z^*(c)\). 원 SPO는 예측 동률에서 가장 나쁜 최적해를 사용한다.

$$
\ell_{\rm SPO}(\hat c,c)=\max_{w\in W^*(\hat c)}c^\top w-z^*(c).
$$

\(w_h\in W^*(\hat c),w_c\in W^*(c)\)라 하면
\(\hat c^\top(w_h-w_c)\le0\)이므로

$$
\begin{aligned}
c^\top(w_h-w_c)
&\le(c-2\hat c)^\top(w_h-w_c)\\
&\le\max_{w\in S}(c-2\hat c)^\top(w-w_c),\\
\ell_{\rm SPO+}(\hat c,c)
&=-z^*(2\hat c-c)+2\hat c^\top w_c-z^*(c),\\
g_{\hat c}&=2(w_c-w^*(2\hat c-c)).
\end{aligned}
$$

모든 loss는 비용 단위, 부분기울기는 비용 계수로 미분하므로 w와 같은 무차원 단위이다. 위 상계와 부분기울기는 같은 S와 정확한 oracle이 전제다. 볼록성은 예측계수에 대한 것이고 임의 신경망 가중치에 대한 보장이 아니다. 목적계수에 음수가 생기므로 Dijkstra를 수정 없이 호출하는 구현은 금지한다. 유향 비순환 그래프, 적합한 음수 가중치 solver 또는 고정된 유한 후보 전수 비교를 사용하고, 음수 순환이나 비유계 여부도 검사한다. 실제 도로의 음수 운송시간을 승인한다는 뜻은 아니다. 출처: 원논문 §3–5 https://arxiv.org/pdf/1710.08005 ; 과업 변경 원고 부록의 Bellman-Ford 논의 https://openreview.net/pdf?id=voLFfrWzFI .

[설계/직접 도출] oracle이 근사적일 때 \(\hat c^\top(w_h-w_c)\le\epsilon\)이면 상계 증명 첫 단계에 \(2\epsilon\)이 추가된다. 더욱이 변형 목적의 max를 정확히 구하지 않으면 반환된 값이 진짜 max보다 낮을 수 있으므로 구현 SPO+가 SPO를 상계하는지 별도 검사해야 한다. solver gap을 두 팔에서 다르게 허용하면 예측기 차이와 solver 차이가 합쳐진다. 정확한 최적값 대신 유한 후보 최저값 또는 하한만 알 경우 그 사실을 별도로 기록한다.

### 2.2 원논문 부록이 알려주는 반례

원논문 v5, Proposition 6 및 Appendix A Examples 2–5 (PDF 37–38쪽), https://arxiv.org/pdf/1710.08005 . 논문의 충분조건은 평균 대칭성, 연속성, 기대 비용 최적해 유일성 및 유효한 feasible region 관련 가정을 포함한다. 다음은 원논문 수치의 요약이다.

| 사례 | 빠진 가정 | 실패 내용 |
|---|---|---|
| Example 2 | 기대 비용의 해 유일성 | S=[−1/2,1/2], 평균 0의 정규 비용: 최악 동률형 SPO에서는 평균 예측이 risk 최소가 아님 |
| Example 3 | 평균 대칭성 | 단위 정사각형에서 사분면별 확률 1/4, 평균 (2,2), SPO+ 유일 최소점 (0,0)이 모든 행동을 동률로 만들고 최악 동률형 SPO 최적이 아님 |
| Example 4 | 연속성 | S의 꼭짓점 (0,0),(1,0),(0,1), 비용 (−2,1),(0,−1) 각 1/2. 평균 (−1,0)은 행동 (1,0)을 고르나 SPO+의 최소점 중 (−0.25,−0.5)는 (0,1)을 고름 |
| Example 5 | 충분한 내부/식별성 | 선분 S에서는 최적화에 쓰이지 않는 좌표 예측이 제약되지 않아 SPO+ 최소점이 여러 개임 |

위에서 Example 2·3은 특히 worst-case 동률 정의에 민감하므로 실제 고정 oracle의 손해라고 무조건 단정하지 않는다. Example 4는 잘못된 단일 선택의 반례다. Example 5는 불필요 좌표의 물리적 예측값을 loss가 식별하지 못한다는 사례다. 부록 원문과 스크린샷을 확인했다. 이 반례는 SPO+가 특정 자료에서 잘 작동할 수 있다는 결과와 모순되지 않는다.

확장된 calibration 연구: Heyuan Liu & Paul Grigas (2021), Risk Bounds and Calibration for a Smart Predict-then-Optimize Method, NeurIPS 34, https://proceedings.neurips.cc/paper_files/paper/2021/hash/b943325cc7b7422d2871b345bf9b067f-Abstract.html . 특정 다면체/강볼록 feasible region 및 비용분포 조건에서 surrogate excess risk와 실제 excess risk 사이의 정량 관계를 제시한다. **TAKT의 비대칭·정수화·동률·가변 후보·검열된 비용에 대한 그 조건의 성립은 not found.**

### 2.3 직접 구성한 대리손실 역전: 무한 데이터여도 안 고쳐지는 사례

[직접 구성] 미래를 모르는 한 시점의 두 배차 후보 A,B를 고려한다. 비용은 게임 비용 단위이고 둘 다 항상 적법하다. A의 비용은 21로 확정, B의 비용은 90%의 경우 22, 10%의 경우 1이다. 현재 관측 특징은 상수(어느 경우가 실현될지 알 수 없음). \(D=C_B-C_A\)라 하면

$$
P(D=1)=0.9,\quad P(D=-20)=0.1,\quad E[D]=-1.1.
$$

미래 결과가 무작위지만 B의 기대 비용 19.9가 A의 21보다 낮다. B를 선택해야 한다. 모델은 A의 21을 고정하고 \(h=\hat C_B-21\)만 적합한다. MSE의 인구 최적 h는 −1.1, MAE 최적은 1이다. 같은 argmin oracle은 h≥0이면 A, h<0이면 B를 선택한다.

실제 정답 regret을 미래 실현별 oracle 기준으로 쓰면 A는 \(E[\max(0,-D)]=2\), B는 \(E[\max(0,D)]=0.9\) 비용/결정이다. 이 oracle이 미래를 아는 것은 평가 용도뿐이다. 조건부 평균 oracle 대비 B의 추가비용은 0, A는 1.1이다.

SPO+는 §2.1을 이 두 선택에 대입하면,

$$
\ell_+(h,D)=
\begin{cases}
[D-2h]_+,&D>0,\\
[2h-D]_+,&D<0 .
\end{cases}
$$

$$
R_+(h)=0.9[1-2h]_++0.1[2h+20]_+ .
$$

절점 −10과 0.5 사이에서 기울기는 −1.6, 바깥쪽에서는 각각 −1.8, +0.2이므로 유일한 최소 h=0.5가 나온다. 따라서 SPO+가 **동률 없는 잘못된 행동 A**를 선택한다. 표본 증가로도 이 인구 위험의 실패가 해결되지 않는다. 이 반례는 원논문 Example 3–4의 실패 유형에서 착안했지만 같은 데이터는 아니다. 적용식 출처: https://arxiv.org/pdf/1710.08005 . 확률·비용값은 본 조사의 구성으로 실제 물류 통계가 아니다.

| 방법 | 모집단 h | 기대 비용 | 미래실현 oracle 기준 기대 regret | 평균비용 oracle 대비 추가비용 |
|---|---:|---:|---:|---:|
| MSE | −1.1 | 19.9 | 0.9 | 0 |
| MAE | 1 | 21 | 2 | 1.1 |
| SPO+ | 0.5 | 21 | 2 | 1.1 |

비대칭 저확률·고가치 사건(예: 마지막 필수 부품 공급)의 존재 가능성은 TAKT에서 직접 계측해야 한다. 이 반례의 확률값을 실제 사건율로 옮기지 않는다. 정확한 원분포 및 부품별 꼬리 비용 빈도: not found.

### 2.4 이번 채팅에서 실제 실행한 소형 음성 시험

[직접 실행] 위 분포에서 NumPy default_rng로 train seed 15011,15012,15013에 각각 1000개, 독립 test seed 15111,15112,15113에 각각 10000개를 생성하였다. 세 모델 모두 같은 상수 모형, 같은 전체 비용 벡터, 같은 두 후보 argmin, 동일 동률 규칙을 사용한다. MSE·MAE는 각각 평균·중앙값, SPO+는 유한 절점에서 전수 위험 최소화하였다. 훈련 wall-clock을 같게 측정한 것은 아니다. 결정 후보 및 추론은 동일하다.

MSE 및 MAE 분모는 두 비용 성분×시험 표본 수(고정 A의 오차는 0). MSE 단위 비용², MAE 비용, 평균 regret 비용/결정. NDR 분모는 시험 사례별 실제 최저 비용의 합(양수). 모든 숫자는 아래 코드의 이번 실행값, 외부 논문의 수치가 아니다.

| train/test seed | 모델 | h | test MSE | test MAE | 평균 regret | NDR |
|---|---|---:|---:|---:|---:|---:|
| 15011/15111 | MSE | −1.331 | 19.15117 | 1.94809 | 0.90420 | 4.73800% |
| 15011/15111 | MAE | 1 | 21.12390 | 1.00590 | 1.91600 | 10.03982% |
| 15011/15111 | SPO+ | 0.5 | 20.24300 | 1.20800 | 1.91600 | 10.03982% |
| 15012/15112 | MSE | −1.163 | 19.49683 | 1.89853 | 0.90200 | 4.73739% |
| 15012/15112 | MAE | 1 | 21.60900 | 1.02900 | 1.96000 | 10.29412% |
| 15012/15112 | SPO+ | 0.5 | 20.70500 | 1.23000 | 1.96000 | 10.29412% |
| 15013/15113 | MSE | −1.268 | 20.17028 | 1.97202 | 0.89820 | 4.73634% |
| 15013/15113 | MAE | 1 | 22.44690 | 1.06890 | 2.03600 | 10.73613% |
| 15013/15113 | SPO+ | 0.5 | 21.50300 | 1.26800 | 2.03600 | 10.73613% |

훈련의 D<0 표본수는 111,103,108개; 시험은 958,980,1018개. 정확한 미래 예측이 전혀 불가능한 이 설계에서 MAE의 숫자 우위가 오히려 비용 열세를 가져오며, SPO+가 기대비용에 일관된 방법이 아닐 수 있음을 확인하였다. 원 SPO를 직접 최소화했다면 이 두 선택에서는 기대비용에 맞게 B가 이긴다. 따라서 이 사례를 모든 DFL 방법에 대한 반증으로 확대하지 않는다.

~~~python
import numpy as np

for seed in [15011, 15012, 15013]:
    y = np.where(np.random.default_rng(seed).random(1000) < .1, -20., 1.)
    t = np.where(np.random.default_rng(seed+100).random(10000) < .1, -20., 1.)
    def spo_plus(h):
        return np.maximum(0, np.where(y>0, y-2*h, 2*h-y)).mean()
    models = [('MSE', y.mean()), ('MAE', np.median(y)),
              ('SPO+', min([-10., .5], key=spo_plus))]
    print(seed, int(sum(y<0)), int(sum(t<0)))
    for name, h in models:
        regret = np.maximum(0, -t) if h>=0 else np.maximum(0, t)
        print(name, round(h, 5), round(np.mean((h-t)**2)/2, 5),
              round(np.mean(abs(h-t))/2, 5), round(regret.mean(), 5),
              round(regret.sum()/np.minimum(21,21+t).sum()*100, 5))
~~~

출처 구분: 원 SPO+ 식 https://arxiv.org/pdf/1710.08005 ; 생성 분포 및 코드는 본 보고서에서 완전히 정의하였다. 이번 실행은 실제 29대 시험을 대신하지 않는다. 신뢰구간을 낼 수 있는 충분한 독립 판도 아니며 인구 반례의 수치 단위시험이다.

## 3. 정량적 반대 증거: 전이·예측의 물리적 의미·계산예산

### 3.1 가장 직접적인 전이 실패 — 제약만 바뀌어도 결과 역전

Task Generalization in Decision-Focused Learning, 2024, ICLR 2024 제출 공개 원고, Senne Berden, Ali İrfan Mahmutoğulları, Tias Guns로 서지 메타데이터에 표시. 원문은 익명 심사본이다. https://openreview.net/pdf?id=voLFfrWzFI ; 심사 페이지 https://openreview.net/forum?id=voLFfrWzFI (이번 접속은 브라우저 확인 화면). 저자·제출 상태의 보조 메타데이터 https://lacuna.tiptreesystems.com/work/task-generalization-in-decision-focused-learning (Rejected로 표시, 원 심사판정은 직접 확인하지 못함). **정식 ICLR 채택 논문으로 인용하지 않는다.** 동료심사 승인판·공개 실행 코드·원시 고정 split 파일: not found.

[미출판 실험] 본문 §4, Table 3. 5×5 무방향 격자의 기본 과업은 고정 출발·도착점이고, 전이 과업은 시작점·끝점을 바꾼다. 다항 차수 6의 합성 비용 생성, 각 데이터 1000쌍의 train/validation/test=800/100/100, 세 개 ground-truth mapping의 seed, 각 seed의 시험 과업 50개를 비교. 표의 ±는 저자 보고 표준오차. 원문 §2의 relative regret는 사례마다 실제 비용 최적값으로 나눈 비율 \(r_i/z_i^*(c_i)\); 이는 전체 비용 합을 분모로 하는 NDR과 일반적으로 동일하지 않다. 수치는 원문 Table 3의 전사다.

| 학습법 | 기본 최단경로 regret | 변경 과업 regret |
|---|---:|---:|
| MSE | 11.94% ± 1.652 | 15.53% ± 1.057 |
| SPO | 4.49% ± 0.174 | 42.31% ± 4.006 |
| SPOImplGen (여러 과업으로 학습) | 4.73% ± 0.286 | 10.15% ± 0.701 |
| SPOExplGen (과업 표현 추가) | 4.42% ± 0.623 | 10.10% ± 0.674 |

출처: https://openreview.net/pdf?id=voLFfrWzFI , 식 (3), §4.1–4.3, Table 3. PDF 텍스트 표 확인; 스크린샷은 캐시 오류. 시험 과업에서 SPO는 MSE보다 26.78%p 열세, 기본 과업에서 7.45%p 우세(위 표의 직접 차감). 이것은 입력 X와 비용 생성관계만 고정하고 최적화 과업을 변경해도 성능 방향이 바뀔 수 있다는 경고다.

같은 원고 Table 2의 facility-location 용량 변경 열에서는 기본 SPO regret 2.04%, 변경 80.07%, 대응 MSE 30.61%, 25.95%라는 결과도 있다. Table 1에서는 모든 변경이 반드시 SPO 실패로 이어지는 것은 아니다. 출처: https://openreview.net/pdf?id=voLFfrWzFI . 원시 반복 결과 및 같은 하드웨어/동일 wall-clock 비교: not found. 해당 실험은 반례 후보이지 검증된 실제 운송 성과가 아니다.

[설계] 우리 판에서는 정차 시작·종료 위치, 사용 가능한 트랙터·트레일러, 이미 예약된 도크, 현재 화물, 운전자 잔여시간이 결정마다 바뀐다. 같은 29대이더라도 가능한 행동의 집합 자체가 변한다. 동일 판의 unseen seed와 다른 판/목적지/제약의 unseen task를 구분해야 한다. 훈련에 등장하지 않은 S에서 SPO의 과업 전이를 신뢰하지 말고 회귀 기준과 별도로 비교한다. 다만 기존 평가의 외생 수요·법적 조건을 주 시험에서 수정하지 않고, 제약 변경은 명시적 stress/transfer 팔만 사용한다.

### 3.2 물리적 예측값이 망가지는 출판 실험 — DFF 논문

Jiaqi Yang, Enming Liang, Zicheng Su, Zhichao Zou, Peng Zhen, Jiecheng Guo, Wanjing Ma, Kun An (2025), DFF: Decision-Focused Fine-Tuning for Smarter Predict-Then-Optimize with Limited Data, AAAI 39(25), 26868–26876, https://doi.org/10.1609/AAAI.V39I25.34891 ; 저자 본문 https://arxiv.org/html/2501.01874 .

[출판 실험] Table 1의 NDR과 MSE를 실제 열세 및 거의 동률에 집중해 추출했다. 저자는 모든 실험에 서로 다른 seed 10회를 사용했다고 보고한다. NDR = \(\sum_i(f(w^*(\hat c_i),c_i)-f(w^*(c_i),c_i))/\sum_i|f(w^*(c_i),c_i)|\), 목적값의 단위는 합성 비용(포트폴리오는 해당 목적), MSE는 계수 제곱 단위이다. Table 1의 원수치(%)는 다음과 같다.

| 문제/데이터 | 비교 | 일반 학습 NDR / MSE | 결정 학습 NDR / MSE |
|---|---|---|---|
| Network flow 1 | NN-MSE vs NN-SPO+ | 5.06% / 0.337 | 4.63% / 1.92 |
| Network flow 2 | NN-MSE vs NN-SPO+ | 9.44% / 0.608 | 9.43% / 1.80 |
| Portfolio 1 | NN-MSE vs NN-SPO+ | 14.46% / 0.287 | 14.74% / 0.498 |
| Portfolio 2 | NN-MSE vs NN-SPO+ | 21.98% / 0.449 | 23.55% / 0.708 |
| Network flow 2 | Boost vs Dboost | 5.75% / 0.385 | 8.32% / 0.683 |
| Portfolio 2 | Boost vs Dboost | 16.38% / 0.347 | 17.87% / 0.478 |

출처: https://arxiv.org/html/2501.01874 , Table 1, 식 (19). Network flow 2에서 SPO+가 개선한 regret은 불과 0.01%p이고 MSE는 약 2.96배이다(1.80/0.608, 직접 계산); 유의한 개선이라는 증거는 not found. 포트폴리오 사례에서는 둘 다 악화된다. DFF 자체도 같은 표의 Portfolio 1에서 NDR 15.97%로 NN-MSE 14.46%보다 높다. 따라서 강한 기준 모델 선택을 건너뛰고 자신의 backbone에 대한 개선만 주장하면 과장될 수 있다. 표본별 데이터 및 정확한 차이 신뢰구간 not found. 연구팀이 제안한 DFF를 채택하자는 보고서가 아니라, 비교표 안에 드러난 실패 조건을 읽는 것이다.

[설계] 물리적 ETA 또는 운송시간은 기존 안전 검증과 도크 예약의 입력이다. 결정 손실로 훈련된 점수 \(\hat c_{\rm dispatch}\)와 물리 시간 \(\hat T\)를 분리하자. 신뢰구간 또는 시간 상위 분위수와 실제 정차별 상태의 재검증을 사용한다. 점수 편향을 정차 소요 시간으로 되먹임하여 차량의 가용성 자체를 바꾸면 모델 팔이 동일 엔진을 쓰지 않게 된다.

### 3.3 실제 이동시간 자료에서의 거의 무효 결과 — 부분 관측과 완전 관측을 구분

Yichun Hu, Nathan Kallus, Xiaojie Mao, Yanchen Wu (2024), Contextual Linear Optimization with Bandit Feedback, NeurIPS 37, https://proceedings.neurips.cc/paper_files/paper/2024/hash/2f7001684feb23ca6569352eda963f39-Abstract-Conference.html . 아래 수치는 확장 공개본 Contextual Linear Optimization under Partial Feedback, https://arxiv.org/html/2405.16564 , §8.2 Table 4에서 확인하였다. 확장본의 실제 자료 표를 2024 출판본에 소급하여 실렸다고 주장하지 않는다.

[저자 확장본 실험] Uber Movement의 Los Angeles 중심부 45개 census tract, 인접 93개 간선, 2018–2019년 평균 이동시간. 실제 차량 배차 이력에서 관측한 선택이 아니라 해당 자료 위에서 무작위 logging policy를 만들어 완전/부분 피드백을 비교했다. 각 6/12/18/24개월 자료 920/1825/2735/3640개, 40/40/20 train/validation/test 무작위 분할, 50회 반복. mean relative regret ratio, %.

| 기간 | Full ETO | Full SPO+ | Bandit ETO | Bandit SPO+ DR-Lambda |
|---|---:|---:|---:|---:|
| 6개월 | 1.01 | 1.01 | 15.46 | 14.81 |
| 12개월 | 0.97 | 0.98 | 15.83 | 9.71 |
| 18개월 | 0.93 | 0.92 | 12.52 | 3.25 |
| 24개월 | 0.84 | 0.84 | 10.72 | 1.99 |

출처: https://arxiv.org/html/2405.16564 , Table 4. DR-Lambda는 부분 피드백을 위한 별도 추정기와 SPO+의 조합이며 순수 일반 SPO+와 같은 실험이 아니다. 완전 피드백에서는 사실상 동률로, 부분 피드백에서는 변형 방법의 이점이 큰 조건이 존재한다. 선택된 행동만 관측되면 위험도가 높고 모형에 다른 보정이 필요하다. 24개월의 0.84 대 0.84를 DFL 우위라고 부를 근거는 없다. 논문이 실제 도시 교통 자료를 사용했다고 해서 제조 물류의 도크/적재/정지/지각 비용을 검증한 것은 아니다. Uber Movement 홈페이지는 확장본 주석에서 2025-11 기준 유지 중단이라고 보고하며, 사용된 아카이브의 정확한 다운로드와 원시 split manifest는 not found. 출처: 같은 논문 §8.2.

### 3.4 계산예산과 안정성: 이득은 공짜가 아니다

- [출판 연구] Hu et al. (2022) 커널 SPO+의 정확 정식화에서 n>500 시 SGD 전환 사례는 §1.2에 기술했다. https://arxiv.org/pdf/2011.03030 .
- [출판 연구] Shah, Wang, Wilder, Perrault, Tambe (2022, NeurIPS 35), Decision-Focused Learning without Decision-Making: Learning Locally Optimized Decision Losses, https://papers.nips.cc/paper_files/paper/2022/hash/0904c7edde20d7134a77fc7f9cd86ea2-Abstract-Conference.html . 손으로 설계한 대리손실의 비볼록성과 나쁜 국소해 문제를 논의한다. 학습된 대리손실도 해당 데이터/black-box 평가가 필요하므로 이것만으로 실제 판의 실시간성이 확보되지는 않는다.
- [후속 공개본] Jeon, Bae, Kim, Lee, Kim (2025-09 arXiv), Prediction Loss Guided Decision-Focused Learning, https://arxiv.org/abs/2509.08359 . 평평하거나 급한 결정손실 지형에서 불안정한 수렴을 지적한다. 세 최적화 문제의 개선은 제안자 결과이며 정식 발표처 확인 및 독립 재현: not found.
- [추가 조건부 연구] Bennouna, Zhang, Amin, Ozdaglar (2025, ICML, PMLR 267:3749–3775), https://proceedings.mlr.press/v267/bennouna25a.html . 모형 오지정에 대응하는 다른 통합 대리손실을 제안한다. 표준 SPO+의 단순 적용으로 모든 모형 오지정을 해결할 수 있다는 증거가 아니다.

[설계] 같은 epoch 비교는 같은 비용 비교가 아니다. 학습 oracle 호출, 반사실 라벨 비용, 모델 탐색 시간, solver fallback, 후보 생성 시간을 각각 보고해야 한다. 실제 29대 공동 배차에서 각 DFL 방식의 wall-clock 및 timeout 분포: not found. 기존 비교보다 많은 계산을 허용해서 얻은 개선은 별도의 비용/정확도 trade-off 실험에서만 인정한다.

## 4. TAKT에서 가장 위험한 데이터·물리·목적의 숨은 가정

내부 근거: 프로젝트 브리프 00-PROJECT-BRIEF.md (2026-11-28, 잠정 내부 측정), https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/common/logistics-sim.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/common/dispatch-loading.md .

### 4.1 정보 누출과 부분 피드백

[설계] 결정 기회 i에 \(t_i\) [tick], 현재 이용 가능한 정보 \(\mathcal F_{t_i}\), 특징 \(X_i=\phi(\mathcal F_{t_i})\), 행동집합 \(A_i\)를 둔다. 결정 당시 관측 또는 공개된 것만 포함한다. 예측 라벨은 별도 기록물이며 추론 입력이 아니다. 1 tick=30초는 프로젝트 설정이다. 다음 표는 설계 제안이다.

| 입력/라벨/행동 | 합법적 범위 | 실패 또는 오용 시험 |
|---|---|---|
| 특징 X | 당시에 알려진 차량·연결 상태, 화물·BOM·재고, 공개 수요/시간창·교통정보, 도크 대기와 과거 통계 | 미래 실제 도착, 미래 완료, 난수 상태, 전체 실행 종료 집계 금지; event/publication tick 검사 |
| 시간 라벨 \(T_{ia}\) | 실제 배차 승인→다음 배차 가능 [tick], 구간과 정차별 소요 포함 | 종료 미완료는 검열; 완료 행만 학습 시 장거리·혼잡 누락 검사 |
| 가치 라벨 \(V_{ia}\) | 같은 상태·외생 시나리오·후속 규칙에서 보류 대비 기존 축약장부 차 [비용] | 실현한 행동만 라벨, 나머지 0 채우기 금지 |
| 행동 \(a\) | 실제 후보 트랙터, 운전자, 트레일러, 화물, 정차순서, 예약/보류 | 다른 팔에만 더 많은 후보 주기 금지 |
| 출력 | 비용 예측 + 공통 제약 최적화 | 강화학습 상태/행동 보상으로 바꿀 필요 없음 |

정확한 값은 프로젝트 문서가 아닌 설계 스키마이다. 완전 비용 벡터를 전제로 하는 표준 CLO와 실제 부분 피드백의 차이의 문헌 근거: Hu et al. (2024, NeurIPS), https://proceedings.neurips.cc/paper_files/paper/2024/hash/2f7001684feb23ca6569352eda963f39-Abstract-Conference.html . 해당 논문의 offline 방식은 별도 추정/식별 가정을 사용한다. 기존 결정론적 배차가 특정 후보를 전혀 실행하지 않아 반사실 자료가 없다면 통계 보정만으로 임의 후보의 효과를 알아낼 수 없다(같은 관측 기록과 서로 다른 미관측 비용을 구성할 수 있다는 식별성 반례). checkpoint의 상태 복원과 공통 외생 시나리오로 후보 전체 라벨을 만들거나, 확보되지 않은 라벨을 not found로 남긴다. 행동 선택 결과로 생긴 도크 대기와 생산 상태는 동일한 외생 조건에서도 달라질 수 있다.

### 4.2 과업 전이와 SPOT leaf 평균을 혼동하는 사례

Adam N. Elmachtoub, Jason Cheuk Nam Liang, Ryan McNellis (2020), Decision Trees for Decision-Making under the Predict-then-Optimize Framework, ICML, PMLR 119:2858–2867, https://proceedings.mlr.press/v119/elmachtoub20a.html ; https://proceedings.mlr.press/v119/elmachtoub20a/elmachtoub20a.pdf .

공통 S의 leaf L에서 \(\mu_L=|L|^{-1}\sum_{i\in L}c_i\). 동일 leaf 결정 w라면

$$
\min_{w\in S}\sum_{i\in L}[c_i^\top w-z^*(c_i)]
=|L|z^*(\mu_L)-\sum_{i\in L}z^*(c_i).
$$

이에 따라 좌우 leaf의 합을 작게 만드는 분할을 사용한다. 하지만 가변 S_i에서는 한 leaf의 평균 비용 예측 \(\mu_L\)를 내보내더라도 실제 각 샘플의 결정은 \(w_i^*(\mu_L)\)로 달라진다.

$$
\sum_{i\in L}\left(c_i^\top w_i^*(\mu_L)-z_i^*(c_i)\right)
\ne |L|z^*(\mu_L)-\sum_i z_i^*(c_i)
$$

일반적으로 우변의 공통 z 자체가 정의되지 않는다. [직접 구성] 두 사례의 비용은 각각 (1,100), (100,1)이고 첫 사례는 A만, 둘째 사례는 B만 가능하다면 두 사례 모두 regret 0인데 공통 S={A,B}로 바꾸어 단일 결정을 학습하면 한 사례의 불가능 행동을 후보로 취급하는 오류를 범한다. S_i의 공통 교집합은 비어 있다. 따라서 leaf마다 같다고 가정한 조건의 이식은 실패한다. 원 SPOT의 고정 S 전제 출처: https://proceedings.mlr.press/v119/elmachtoub20a/elmachtoub20a.pdf ; 제약 변경 시험 출처: https://openreview.net/pdf?id=voLFfrWzFI .

[설계] 가변 mask별로 leaf의 실제 regret를 재계산하거나, 과업 특징을 입력하고 표본별 oracle을 호출하는 변형을 사용한다. CART와 SPOT의 깊이·최소 leaf·후보 분할점을 동일하게 맞추고 leaf에 표시되는 과거 평균 비용을 현재 실행의 물리값 또는 인과적 이유로 보이지 않게 한다. 이 가변 후보 버전의 성능·실행 시간: not found.

### 4.3 공유 자원과 비가산 목적 — 값이 좋아도 물리적으로 불가능할 수 있다

[직접 구성/설계] 개별 투어 j의 선택 \(w_j\in\{0,1\}\), 자원 r의 점유량 \(a_{rj}\), 가용량 \(b_r\)에 대해 공동 제약 \(\sum_j a_{rj}w_j\le b_r\)를 유지한다. 트랙터·트레일러·운전자·도크-시간 구간·화물 ID는 별도 자원이다. 같은 트레일러를 두 후보가 동시에 선택하면 각 투어 자체가 실행 가능해도 조합은 불가능하다.

정차 k 후 품목 l의 적재량
$$
q_{l,k+1}=q_{l,k}+p_{l,k}-d_{l,k},\quad q_{l,k+1}\ge0.
$$
\(q,p,d\)는 품목 단위, \(m_l\)[kg/단위], \(v_l\)[m³/단위]이면
$$
M_k=M_{\rm tractor}+M_{\rm trailer}+\sum_lm_lq_{lk},\qquad
V_k=\sum_lv_lq_{lk}.
$$
축하중과 총중량을 혼동하지 않고 연결/하중분포/적재 배치/결속/구획/운전·휴식 누계를 기존 검증기에서 매 정차 후 재평가한다. 예상 시간만으로 통과 판정을 저장하여 실제 후속 상태에서 검증기를 생략하지 않는다. 법적 수치의 새 추정 및 완화는 범위 밖; 지역별 현행 엔진의 세부 축하중 구현과 판정 결과는 not found. 근거: 프로젝트 요구 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/common/dispatch-loading.md .

고정 비용 S가 아니라 시간 예측이 feasibility를 바꾸는 경우를 보자. 이미 남은 합법 주행 여유가 20 tick이고 예측 18, 실제 25인 후보를 실행하면 예상 모델상 가능하고 실제 원 일정은 불가능하다(수치는 직접 구성, 실제 법정 한도 아님). 그 차이 5 tick의 처리 방법은 기존 안전 정차·재계획을 유지하는 것이다. 예측을 기반으로 법을 느슨하게 하는 것이 아니다. Mandi, Defresne, Berden & Guns (2025, NeurIPS 38), Feasibility-Aware Decision-Focused Learning for Predicting Parameters in the Constraints, https://arxiv.org/abs/2510.04951 은 제약계수 예측이 실행불능을 만들 수 있고 실행 가능성과 suboptimality를 별도로 관리해야 한다는 근거다.

두 후보 j,k의 증분 가치를 단순히 합산하면 결합 생산 가치가 누락된다. 동일 checkpoint·후속 규칙·외생 시나리오에서 실제 비용을 J라 하면

$$
h_{jk}=J(j,k)-J(j)-J(k)+J(\mathrm{hold}).
$$

\(h_{jk}\)[비용]가 0이 아니면 단일 투어의 가산 가정이 깨진다. [설계] 보조변수 \(y_{jk}=w_jw_k\)를 \(y\le w_j,y\le w_k,y\ge w_j+w_k-1,\ y\in\{0,1\}\)로 선형화하는 선택은 있지만 고차 효과는 남는다. 완전 공동 후보 비용을 one-hot 목적계수로 만드는 것은 유한 후보에 대한 정확한 표현이며 전체 후보 열거의 계산부담을 해결하지 않는다. 프로젝트 내부에서 동시 도착과 상류 가치를 다음 실험으로 남겨둔 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md . 일반 SPO 선형 목적의 조건 https://doi.org/10.1287/mnsc.2020.3922 .

### 4.4 regret와 실제 평가장부의 괴리

[설계/직접 도출] 상태 i에서 고정 후보 A_i, 평가창 H_i 및 후속 규칙 \(\pi_0\)를 고정하여 얻는 비용 \(J_i(a,\omega)\)는 \(\omega\) [외생 시나리오]에 대해 실제 기존 장부 비용이다. \(a_i^*(\omega)=\arg\min_{a\in A_i}J_i(a,\omega)\). 결정 시점 미래를 모르므로

$$
R_i(a,\omega)=J_i(a,\omega)-J_i(a_i^*(\omega),\omega).
$$

그러나 평균 비용 oracle \(a^\dagger=\arg\min_aE[J_i(a,\omega)\mid X_i]\)와 미래실현 oracle은 다르다.

$$
E[J_i(a,\omega)-\min_bJ_i(b,\omega)\mid X_i]
=E[J_i(a,\omega)-J_i(a^\dagger,\omega)\mid X_i]+G_i
$$

$$
G_i=\min_bE[J_i(b,\omega)\mid X_i]-E[\min_bJ_i(b,\omega)\mid X_i]\ge0.
$$

이 차이 \(G_i\)[비용]는 현재 정보로는 얻을 수 없는 완전 정보 가치이다. 두 팔이 동일 checkpoint·시나리오·후보집합을 쓰면 이 상수는 비교에서 상쇄되지만 정책이 방문하는 상태가 다르거나 평가창이 다르면 상쇄를 보장할 수 없다. 특정 한 시점의 regret 개선이 전역 비용 개선을 보장하지 않는다. 일반 기대 oracle의 구조 https://arxiv.org/pdf/2011.03030 ; 경험 regret의 한계 Schutte, Postek & Yorke-Smith (2024, IJCAI), https://ijcai.org/proceedings/2024/538 .

프로젝트에 이미 알려진 지각 장부의 종료시점 문제가 있다. 실제 완료한 늦은 작지만 지각비에 포함되고 열려 있는 작지는 해당 항이 0이라는 내부 가설이다. 기존 원시로 확인하는 계측이 진행 중이다. 내부 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md . 이 장부를 직접 학습할 경우 배차 선택이 누락된 비용을 이용하는 듯 보일 수 있다. 이를 실제 정책이 이미 악용했다는 증거는 not found.

[직접 구성] 지평 H=100 tick, due=90, 수량 Q=1, 단가 1 비용/(tick·수량). 작업이 99에 닫히면 원 지각 비용 9, 열린 채 끝나면 원 지각 비용 0이다. 다른 장부 항을 동일하게 둔 예에서는 나쁜 서비스에 낮은 비용이 기록된다. 그 자체는 SPO+ 결함이라기보다 목적함수 결함이다. DFL만 실패했다고 해석하지 말고 모든 팔에 같은 계약 및 보조 진단을 적용한다. 대안 장부를 몰래 적용하여 DFL 우위를 만들지도 않는다.

## 5. 공개 자료·구현·고정 프로토콜의 비판적 사용

기존 조사에서 이미 확인한 PyEPO, SPOTree 및 JAIR 복제 데이터는 이번에 추천하는 상대 비교의 기반이다. 추가로 ETO 우위를 보인 저자 논문, 과업 전이 제출 원고 및 실제 교통 자료 확장 실험을 우선 찾아보았다.

| 자원 / 저자·연도·발표처 | URL | 실패 재현에 필요한 것 / 확인 상태 |
|---|---|---|
| Elmachtoub & Grigas (2022, Management Science) 저자 구현 | https://github.com/paulgrigas/SmartPredictThenOptimize ; https://arxiv.org/pdf/1710.08005 | 원논문 부록 반례와 5×5 합성 grid. 기존 일반 조사에는 해당 구현 링크가 없었음. 정확한 동일 split artifact not found |
| Hu, Kallus & Mao (2022, Management Science) | https://arxiv.org/pdf/2011.03030 | Figure 2 및 Appendix E.2. n=50…1000, 50반복, test X=10000. 저자들이 Gurobi 9.1.1·scikit-learn 사용 및 원 SPO 구현을 따랐다고 보고. 동일 실행 환경에서 재현 필요. 저자 코드로 보이는 https://github.com/CausalML/ContextualLP 는 이번 접근 실패; 공개 다운로드 확인 not found |
| Berden et al. (2024, ICLR 제출 원고, 미출판) | https://openreview.net/pdf?id=voLFfrWzFI | 800/100/100, seed별 50개 새 과업, 3 mapping, degree=6. 정확한 원본 seed 번호·코드 not found. 논문 수치 재현 주장 금지 |
| Hu et al. (2024 NeurIPS, 확장본 별도) | https://arxiv.org/html/2405.16564 ; https://proceedings.neurips.cc/paper_files/paper/2024/hash/2f7001684feb23ca6569352eda963f39-Abstract-Conference.html | 실제 이동시간 자료+합성 logging. 40/40/20, 50 trials. 원시 배포 및 archive hash not found |
| Mandi et al. (2024, JAIR), 공개 복제 데이터 | https://doi.org/10.48804/KT2P3Z ; https://github.com/PredOpt/predopt-benchmarks | 데이터와 벤치마크 코드 페이지 확인. 논문 전체 수치 재현하지 않음. 원본 split 파일과 해시를 실제 다운로드하여 고정 |
| Tang & Khalil (2024, Mathematical Programming Computation) | https://github.com/khalil-research/PyEPO/tree/MPC ; https://arxiv.org/pdf/2206.14234 | 일반 조사에 이미 있던 라이브러리, 음수계수 oracle, 예측/결정 오차를 함께 기록할 수 있는 시험 |
| Elmachtoub, Liang & McNellis (2020, ICML) | https://github.com/rtm2130/SPOTree ; https://proceedings.mlr.press/v119/elmachtoub20a.html | 동일 S의 원 SPOT 구현 기준; 가변 S에서 leaf 정리 그대로 사용 금지 |

[설계] 독립적 실패 재현 프로토콜:

1. 데이터 생성행렬과 특성·noise 난수를 분리한다. in-distribution에서는 동일 생성행렬의 독립 행을 쓰고, 다른 생성행렬은 구조 전이로 명시한다. 시험 과업 집합 자체도 validation에서 분리한다.
2. 동일 모델군·동일 label·동일 S/후보·동일 solver 및 동률 규칙을 PFL/DFL에 사용한다. 5×5 directed benchmark와 무방향 task-generalization benchmark를 혼합하지 않는다.
3. deg=1 및 유연한 회귀, deg=6 과업 전이, 비대칭 잡음, 동률 사례, 음수 SPO+ oracle 입력을 최소 실패 검사로 포함한다. 양의 결과만 골라내지 않는다. 이 조합은 본 보고서의 검사 선택이며 원저자의 고정 split이 아니다.
4. Eq. SPO+≥SPO≥0을 동일 정확 oracle에서 검증하고, 대리손실 감소와 실제 test regret 감소를 분리한다. 현재 엔진에는 공통 mask의 적재 및 법규 검증도 필요하다.
5. 모든 버전·solver·라이브러리·장치·wall-clock 및 데이터 해시를 기록한다. 결과가 문헌과 다를 때 생성식, cost scaling, 방향성, tie-break, 정규화 분모, 조기종료를 먼저 검토한다. 증거 없이 원논문 복제 실패라고 하지 않는다.

**독립된 연구팀이 위 특정 논문의 숫자 재현 실패를 발표한 자료: not found.** 공개 저자 코드가 있다고 실제 재현이 완료된 것도 아니다. 이번 직접 실행은 §2.4의 독립 구성 한 가지뿐이고, 정식 benchmark 설치·수치 재현은 하지 않았다. 실제 제조물류의 트랙터·트레일러·화물별 상태, 결정시점 특징, 모든 공동 대안의 실제 비용/소요시간, 정차별 법적 검사 및 동일 fixed train/test를 함께 공개한 자료: not found.

## 6. 29대 트럭 반증용 실험 — 기존 보고서에 추가할 실패 관문

### 6.1 실행 가능 여부를 확인한 결과

[미확인 / NOT RUN] GitHub 플러그인으로 master의 재귀 tree를 다시 조회했다(응답 1409 항목, truncated=false). X015 일반 보고서 및 연구 문서, 체크리스트가 존재했으나 조사 대상 실행기, 29대 원시 후보 전체 라벨, 실제 시험 seed manifest를 확보하지 못했다. 내부 체크리스트는 원시 데이터가 SSD에 있고 배차 후보 전체·도착예정 계측이 3단계로 미뤄졌다고 기록한다. 따라서 이 채팅에서 실제 29대 엔진의 MAE/MSE/SPO+ 훈련 및 paired replay는 실행하지 못했다. 사용자가 요구한 실제 검증은 완료되지 않았으며 소형 수치 반례로 대체했다고 주장하지 않는다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/tree/master ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

내부의 기존 빈 복귀 실험은 DFL 실험이 아니다. 내부 브리프는 15짝에서 OTIF +3.06%p, 비용 방향 미상이라고 보고하고 체크리스트에서 계약 미충족·기본 복귀 유지 결정을 확인했다. 이 결과의 원시 seed 파일: not found. 복귀 레버와 차량 수, 법적 조건, 기존 엔진, 외생 수요 및 기존 평가장부를 그대로 동결한다. 새 DFL 실험에 기존 결과를 재사용하여 성과로 보고하지 않는다. 내부 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

### 6.2 비교 팔: 실패하기 어려운 기준과 직접 대조

| 팔 | 학습 및 실행 | 이 팔이 필요한 이유 |
|---|---|---|
| P0 | 현행 배차, 봉인된 기준판 | 실제 적용 비교; optimizer 효과와 손실 효과 구별 |
| P1/P2 | 동일 특징·표현·모델군으로 MAE/MSE 비용 회귀 + 공통 O | 평균·중앙값 차이 |
| P3 | 계산예산 내 유연한 PFL, 동일 O | 약한 선형 기준에만 이기는 착시 방지 |
| D1 | P2와 같은 모델군, SPO+ + 동일 O | 손실 교체의 순효과 |
| D2 | CART와 동일 깊이·leaf의 SPOT 변형, 동일 O | 해석 가능 분할의 실제 이점 검증 |
| D3 (별도) | DFL 점수 head + 공통 보정 시간 head 또는 혼합 손실 | 물리적 의미 붕괴 완화의 효과 분리 |
| U | 공통 후보 실제 결과 oracle | 평가만, 입력/운영 사용 금지 |

P1/P2/D1/D2의 비교는 같은 기준 상태와 동일 optimizer O, 후보 수, 난수 규약, 하드웨어, 추론/훈련 wall-clock 한도에서 진행한다. P3는 기존 PFL도 같은 예산을 이용하게 하되 모델 복잡도 차이를 명기한다. 학습은 지도학습 및 고정 solver이며 강화학습을 요구하지 않는다. [설계; 근거] https://doi.org/10.1287/mnsc.2022.4383 ; https://arxiv.org/html/2501.01874 ; https://arxiv.org/pdf/1710.08005 .

### 6.3 seed의 독립성과 stress test

기존 일반 보고서의 사전등록 초안은 train 10000–10099, validation 20000–20029, test 30000–30069, stress 40000–40029였다. 이 번호는 사용자가 확정한 manifest가 아니고 현재 연구의 새로운 고정 시드도 아니다. 그대로 복사하여 확정하지 말고 실제 기존 사용 이력과 대조하여 잠근다. 원본 실제 확정 시드: not found. 기존 연구 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X015/webgpt.md .

[설계] 같은 판의 결정 행을 무작위 분할하면 동일 외생 미래를 여러 행에서 읽게 되므로 전체 실행 seed 단위로 분할한다. 모델 초기화 seed도 분리한다. 외생 수요는 이벤트별 고정 trace 또는 이벤트 키 기반 공통 난수로 같은 seed에 결합한다. 정책 변경으로 내생 대기가 바뀌는 것은 자연스러운 결과다. 두 팔이 같은 정수 seed를 받아도 난수 소비순서가 달라 외생 수요가 달라지면 무효 비교다. 동작 변경 없이 후보 전체 계측부터 검증하고, snapshot 복원 후 동일 행동을 실행한 trace와 hash를 비교한다. 내부에 state save/restore 틀이 있으나 전역 결합으로 빠른 분기가 발생할 수 있다는 기록: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

| 실패를 유도하는 하위 집단/별도 팔 | 검정 질문 | 금지 |
|---|---|---|
| 기존 29대, 같은 판 unseen seed | ID 일반화에서 비용과 regret이 함께 낮아지는가? | 시험 seed로 손실 선택 |
| 원래 판 안의 다른 후보 mask/정차 패턴 | 과업 S가 달라질 때 상대 regret은? | 추론 불가능 행동 추가 |
| 여유 margin 큰/작은 후보 | 큰 margin에서 DFL 불필요한가? 작은 margin에서 실제 이점 있는가? | oracle의 미래 정보를 특징으로 사용 |
| 매우 드문 큰 지각/정지 위험 | 평균 비용과 surrogate 학습이 역전되는가? | 실제 꼬리 사건 제거/평탄화 |
| 별도 외부 판/구조적 stress | 다른 판, 목표, 차량 구성/도크 가용성에서 transfer 실패? | 주 29대 비교와 합산하거나 법규 완화 |
| 적재와 시간 safety challenge | 정차 뒤 현재 연결·화물·축하중·잔여 주행을 재검증하는가? | 예측된 적법성을 실제 적법성으로 대체 |
| 계산예산 stress | timeout/fallback 포함 전체 비용 개선인가? | DFL만 추가 oracle 시간 허용 |

stress 구성은 권고이며 기존 판의 외생 수요나 법규를 수정한다는 지시가 아니다. 변경 시험은 원 조건과 독립적으로 명명·보고한다. 출처: https://openreview.net/pdf?id=voLFfrWzFI ; https://arxiv.org/pdf/2011.03030 ; https://arxiv.org/abs/2510.04951 .

### 6.4 고정 ledger, 단위, 서비스 계약

프로젝트 원장 정의를 변경하지 않는다. H는 종료 tick, \(I_{pt}\)는 기존 엔진의 공장 p의 해당 정지 상태 표시(0/1), \(\alpha_p\)[비용/tick], 작지 o의 실제 완료 \(F_o\), due \(D_o\) [tick], 수량 \(Q_o\)[작지 단위], \(\beta_o\)[비용/(tick·수량)].

$$
C_{\rm stop}=\sum_{p,t<H}\alpha_p I_{pt},\qquad
C_{\rm late}=\sum_{o:F_o\le H}\beta_oQ_o[F_o-D_o]_+.
$$

$$
C_{\rm full}=C_{\rm stop}+C_{\rm late}+C_{\rm wages}+C_{\rm fuel}
+C_{\rm depreciation}+C_{\rm inventory}+C_{\rm other}.
$$

실제 원장의 경계 tick, 기타 비용률, 부과 조건을 그대로 읽는다. 미완료 작지의 지각비 누락은 원래 결과에서 분리하여 다음 진단을 추가한다.

$$
OTIF=\frac{\#\{o:D_o\in[0,H],\ o\text{ closed}, F_o\le D_o\}}
{\#\{o:D_o\in[0,H]\}},
\quad
U_H=\#\{o:D_o\le H,\ o\text{ open at }H\},
$$

$$
A_H=\sum_{o:\text{open at }H,D_o\le H}\beta_oQ_o(H-D_o).
$$

OTIF는 이 프로젝트의 작지 수 기준 정의(0~1, 비교는 %p), 분모 0이면 NA. \(U_H\) [작지 수], \(A_H\) [비용]은 누락 가능 비용 진단이며 원장에 **더하지 않는다**. 진단 악화는 서비스 위험으로 표시하고 기존 판정 계약이 지배한다. 법적 위반, 물리적 불능, 추가 차단 작지, 정차별 적재 검증 위반도 모두 따로 보고한다. 내부 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/common/logistics-sim.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

### 6.5 regret을 개선했다고 오인하지 않는 검정

[설계] 결정 i에서 실제 라벨 성분 수 M_i, \(M=\sum_i M_i\)라 하고 동일 단위의 타깃별로
$$
MAE=M^{-1}\sum_{i,j}|\hat c_{ij}-c_{ij}|,\quad
MSE=M^{-1}\sum_{i,j}(\hat c_{ij}-c_{ij})^2.
$$
MAE는 비용 또는 tick, MSE는 해당 단위². 시간 head와 비용 head는 분리한다. 정규화 regret \(\sum_i R_i/\sum_i|z_i^*(c_i)|\)는 분모가 0에 접근하는 증분 비용에서 불안정하므로 절대 regret [비용/결정]을 주지표로 한다. 공통 checkpoint에서 두 모델의 동일 후보집합에 대한 regret와 닫힌 루프 전체 비용을 별도로 평가한다. 논문별 분모 차이는 §3 표들에서 명기했다.

시드 s의 평균 regret \(\bar R_s\)는 같은 고정 상태 집합에 대해 구한다. paired differences:

$$
d_s^R=\bar R_{D,s}-\bar R_{P,s},\quad
d_s^C=C_{{\rm full},D,s}-C_{{\rm full},P,s},\quad
d_s^O=OTIF_{D,s}-OTIF_{P,s}.
$$

각 seed는 독립 분석 단위이며 결정 행은 독립 반복으로 세지 않는다. 표본 평균 \(\bar d=n^{-1}\sum_s d_s\), 표준오차 \(s_d/\sqrt n\), 충분히 적절한 경우 paired t 구간 또는 seed 단위 paired bootstrap. 주 비교 P2 vs D1, P3 비교·SPOT 비교는 사전 선언하고 다중 비교를 통제한다. 비용 상대율은 seed별 \((C_D-C_P)/C_P\) 평균 또는 합계 비용 차율 중 하나를 미리 택한다. 훈련/검증 반복을 시험의 통계 표본으로 세지 않는다. 이는 실험 제안이며 실제 29대 효과의 통계 추정은 아니다.

실험을 시행하기 전에 기존 판정 계약의 정확한 비용 한계, OTIF 마진, 법적/물리적 위반 허용 여부, 차단 작지 규칙과 실행 시간 상한을 원본에서 고정한다. 이 조사에서 정확한 계약 전체와 실행 budget: not found. 새 수치로 덮어쓰지 않는다.

**반증 판정:** (a) regret가 개선되지 않음, (b) 기존 전체 비용이 개선되지 않음, (c) 기존 서비스·물리·법적 계약 불통과 중 하나라도 나타나면 TAKT 도입 우위를 채택하지 않는다. 통계적으로 악화된 경우와 신뢰구간이 0을 포함해 우위가 입증되지 않은 경우를 구분한다. 엄격한 추가 연구 가설로 \(d^R,d^C\)의 사전 정의한 단측 상한이 각각 0 미만이고 모든 서비스·위반 조건을 만족할 때만 우위를 주장한다. 기존 계약에서 더 엄격한 또는 다른 비열등성 마진을 요구하면 둘 다 표시한다. 이 제안은 기존 계약을 수정하는 것이 아니다.

[설계] 실행 후 판별해야 할 실패 유형:

| 결과 | 판정 |
|---|---|
| DFL loss 감소, 실제 regret 불변 또는 악화 | 대리손실 또는 최적화 실패 |
| regret 감소, 원 전체 비용 불변 또는 악화 | 국소 목적/평가창 불일치, 공유자원/장부 문제 |
| 전체 비용 감소, OTIF 및 미완료 위험 악화 | 기존 계약 검사; 비용 승리만으로 채택하지 않음 |
| 정시율/비용 개선, 법적·물리적 위반 증가 | 무효/미채택 |
| 동일 조건이 아니거나 미래 특징 누출 | 비교 자체 무효 |
| P3가 D1보다 좋음 | 모델 표현 부족이 원인이었을 수 있음; DFL 추가 복잡도 보류 |
| 차이 신뢰구간이 0을 포함 | 우위 입증 실패/판정 보류, 정확한 동등성 입증과는 다름 |

### 6.6 실제 29대 실험 결과표 — 정직한 빈칸

| 지표 | 일반 MAE/MSE | SPO+ / SPOT | 현재 상태 |
|---|---|---|---|
| 사용 가능한 실행기 및 실제 후보 라벨 | not found | not found | 미확보 |
| disjoint train/val/test 실제 seed manifest | not found | not found | 미확보 |
| 예측오차 | not found | not found | NOT RUN |
| 동일 29대 unseen seed regret | not found | not found | NOT RUN |
| 고정 전체 장부 및 항목 | not found | not found | NOT RUN |
| OTIF, 미완료, 차단 작지 | not found | not found | NOT RUN |
| 정차별 물리/법적 위반 | not found | not found | NOT RUN |
| 계산예산 준수, timeout/fallback | not found | not found | NOT RUN |

현재 수행된 직접 계산은 §2.4의 두 선택 비대칭 합성 분포다. 29대 배차 비용이나 실제 서비스 성과로 취급하지 않는다. 실제 29대 실험을 위해서는 내부 후보 전체 계측·checkpoint 재생과 기존 계약 원본이 먼저 필요하다. 프로젝트 원본 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

## 7. 결론 및 증거의 한계

가장 중요한 회의적 결론은 **DFL의 연구 가설을 부정할 준비가 된 비교만 신뢰할 수 있다는 점**이다. 먼저 현재 정보로 충분한 조건부 기대 비용 추정이 가능하다면 MSE 기반 예측 후 최적화가 강한 기준이다. 대리손실 자체의 비일관성, 훈련 과업에 대한 과적합, 시간과 점수의 혼동, 부분 피드백과 기존 장부의 누락, 물리 제약과 전역 상태변화가 서로 독립된 실패 경로다. 일반 회귀가 동등하거나 더 낫다면 추가 DFL 복잡도를 도입할 근거가 없다. 이 판단은 Hu et al. (2022) https://doi.org/10.1287/mnsc.2022.4383 ; Elmachtoub & Grigas (2022) https://arxiv.org/pdf/1710.08005 ; Yang et al. (2025) https://arxiv.org/html/2501.01874 ; 전이 제출 원고 https://openreview.net/pdf?id=voLFfrWzFI ; 프로젝트 원장 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md 에 근거한 조건부 권고이다.

한계 및 이번 조사에서 독자적으로 정한 사항: 제출 원고의 심사 결과·코드·정확한 seed를 직접 재확인하지 못했고, 일부 PDF 스크린샷은 캐시 오류로 실패했다. 해당 원고의 수치에는 미출판 표시를 하고 출판 실험과 분리하였다. 원문 Figure 2의 수치 좌표를 추정하지 않았다. 독립 문헌 재현 실패 자료와 실제 제조 물류 DFL의 29대 성과는 not found. 직접 만든 비대칭 분포·seed·비교 팔·stress 조건·추가 통계 관문은 연구 제안이며 현행 엔진 설정이 아니다. 기존 원장·수요·법규 변경 없음. 실제 29대 시험 미실행. 다른 파일을 수정하지 않고 이 연구 원문만 기록한다.

## 8. 이 관점이 우리 사례에서 바꾸는 것 → 근거

| 변경 권고 | 근거 URL |
|---|---|
| C01. 유연하고 잘 지정된 MSE 기준을 이기지 못하면 DFL을 도입하지 않는다 | https://doi.org/10.1287/mnsc.2022.4383 ; https://proceedings.mlr.press/v258/elmachtoub25a.html ; https://proceedings.neurips.cc/paper_files/paper/2025/hash/679af5aecb2524a3a3a039be12c13fae-Abstract-Conference.html |
| C02. 비대칭·동률·이산 라벨의 SPO+ 비일관성 반례를 단위시험에 추가한다 | https://arxiv.org/pdf/1710.08005 ; https://proceedings.neurips.cc/paper_files/paper/2021/hash/b943325cc7b7422d2871b345bf9b067f-Abstract.html ; 본 보고서 §2.3–2.4 |
| C03. 기본 판 seed 일반화와 가변 후보·목적지 과업 전이를 분리한다 | https://openreview.net/pdf?id=voLFfrWzFI (미출판 제출 원고) |
| C04. 물리 ETA와 학습 배차 점수 분리, 정차별 실행 가능성 유지 | https://arxiv.org/html/2501.01874 ; https://arxiv.org/abs/2510.04951 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/common/dispatch-loading.md |
| C05. 미실행 후보 라벨을 0으로 채우지 말고 공통 시나리오 반사실을 계측한다 | https://proceedings.neurips.cc/paper_files/paper/2024/hash/2f7001684feb23ca6569352eda963f39-Abstract-Conference.html ; https://arxiv.org/html/2405.16564 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md |
| C06. 고정 S의 SPOT leaf 공식이 가변 S에 적용된다고 가정하지 않는다. 공동 트랙터·트레일러·화물·도크를 분리·재검증한다 | https://proceedings.mlr.press/v119/elmachtoub20a/elmachtoub20a.pdf ; https://openreview.net/pdf?id=voLFfrWzFI ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/common/dispatch-loading.md |
| C07. 학습·추론 wall-clock, solver gap 및 fallback을 동등 비교하고 독립 benchmark를 고정한다 | https://arxiv.org/pdf/2011.03030 ; https://github.com/paulgrigas/SmartPredictThenOptimize ; https://doi.org/10.48804/KT2P3Z |
| C08. 29대의 기존 ledger·외생 수요·법규·서비스를 고정하고 미완료 지각 위험은 별도 계측한다. regret/원장/계약 중 실패 시 미채택 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/common/logistics-sim.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://ijcai.org/proceedings/2024/538 |
