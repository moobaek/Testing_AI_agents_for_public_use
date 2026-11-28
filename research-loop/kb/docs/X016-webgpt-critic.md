---
id: X016-webgpt-critic
question_id: X016
domain: dispatch-loading
source: webgpt-critic
title: 상관된 운행시간과 키트 도착 확률
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #16 — 개별 배송의 도착 확률이 높아도 다섯 부품의 동시 도착 위험이 다를 수 있어 결합분포를 검증해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X016 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X016 비판적 연구 보고서 — 다섯 투입품의 공동 지연을 모델링해도 배차가 좋아지지 않는 조건

- 조사일: 2026-11-28.
- 대상: TAKT 지역 제조 물류 시뮬레이터의 배차 점수, 조립 키트(다섯 필수 투입품), 공유 도로·교대·상하차 자원, 트랙터·트레일러·화물 분리 상태.
- 선행 보고서: master의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X016/webgpt.md (GitHub 플러그인으로 내용 확인, blob SHA 571cb58736108d271afc9ac5038a875c2aa9c7f9). 기존 일반 조사에서 설명한 독립·공동 CDF, 정규/copula, 시나리오 생성, 기본 계측 계획은 반복하지 않고, 채택을 반대할 수 있는 자료와 별도의 반례를 추가한다.
- 방식: 일반 채팅의 웹 검색 및 원문 열람. Deep Research 미사용.
- 판정 구분: **확립** = 수학적으로 성립하는 결과 또는 명시된 조건에서 확인된 원문 결과; **관행** = 적용 사례가 있는 방법이나 일반적 우월성이 증명되지 않은 방법; **상충** = 문헌 사이 결론이 다르거나 목표/조건에 의존; **제안** = TAKT에서 반증할 설계; **not found** = 이번 검색에서 근거를 확인하지 못함. 합성 수치는 모두 명시적으로 표시한다.
- 프로젝트 내부 사실은 제공된 00-PROJECT-BRIEF.md(2026-11-28, 잠정 결과, 공개 URL not found) 및 위 선행 보고서의 전제에서 온 것이다. 외부 연구가 해당 게임이나 실제 자동차 공장의 수치를 입증한다고 해석하지 않는다.

## 0. 결론 — 독립 가정을 버리는 것과 복잡한 모델을 채택하는 것은 다른 결정이다

**조건부 권고: 공동 완료확률은 평가할 필요가 있지만 공분산 기반 배차를 기본 정책으로 채택하는 것은 아직 보류한다.** 조건부 독립 대조군, 단순 최대값 대조군, 수축된 공분산, 경험적 공동 표본을 같은 정보와 시간 예산에서 경쟁시키고, 실제 장부와 합법성에서 이긴 경우에만 해당 적용 범위에서 채택한다.

다음 네 가지가 핵심 반대 증거다.

1. **논문 자체의 무효과:** Bomboi, Buchheim, Pruente(2022)의 동일한 결과 내에서 일부 확률 절단 계산을 제거해도 불가능해의 수가 늘지 않았고 실행 시간이 크게 줄었다. Bakach 등(2021)의 강한 합성 상관 설정에서도 개선이 반올림 0.00%인 사례가 있다. 출처: https://link.springer.com/article/10.1007/s10288-021-00476-z ; https://doi.org/10.1016/j.ejtl.2021.100029 ; 저자 원고 https://www.researchgate.net/publication/348598651_Solving_Vehicle_Routing_Problems_with_Stochastic_and_Correlated_Travel_Times_and_Makespan_Objectives .
2. **모형 식별 실패:** 도로·교대가 같다는 사실만으로 아직 모르는 잔차가 함께 움직인다고 결론낼 수 없다. 관측 가능한 공통 요인을 먼저 조건으로 제거해야 한다. 선형 상관계수만으로 비정규 결합분포가 결정되지 않는다는 것은 Embrechts, McNeil & Straumann(2002)의 일반적 반례와도 일치한다. 출처: https://doi.org/10.1017/CBO9780511615337.008 .
3. **관측 자체의 한계:** FHWA는 집계된 프로브 자료가 변동성을 줄일 수 있다고 경고하며, 미국 교통부 감사관은 일반적인 적·하역 시간과 지체를 전자 기록만으로 분리하기 어렵다는 문제를 보고했다. 이 자료만으로 공장 도크나 트럭의 조건부 잔차 분포를 보정할 수 없다. 출처: https://ops.fhwa.dot.gov/publications/fhwahop21058/chap2.htm ; https://www1.oig.dot.gov/library-item/36237 .
4. **평가와 행동의 분리:** 확률 예측의 적정성, 실제 순위, 선택 후 실현 비용은 각각 다르다. 과도한 후보 탐색은 무편향 추정에서도 선택된 추정값을 낙관적으로 만들 수 있다. Smith & Winkler(2006), Management Science 52(3), 311–322, https://doi.org/10.1287/mnsc.1050.0451 ; Elmachtoub & Grigas(2022), Management Science 68(1), 9–26, https://doi.org/10.1287/mnsc.2020.3922 .

아래에서는 이 네 가지를 구체적인 반증 시험으로 바꾼다. **TAKT 자체에서 공분산 모형이 비용을 절감한다는 결과, 반대로 악화한다는 결과 모두 not found**. 외부 연구 및 합성 계산과 실제 게임 결과를 구별한다.

## 1. 조건부 도착: 공통 노출의 관측과 추정 잔차를 혼동하면 가짜 상관을 만든다

### 1.1 최소 기호와 경계

| 기호 | 정의 | 단위 |
|---|---|---|
| t, H | 배차 판단 현재 및 고정 실행 종료 시각 | tick |
| u, u0 | 평가할 합법적 투어와 기준 행동 | ID |
| I_t | 현재까지 이용 가능한 정보 | 정보 집합 |
| A_i | i번째 필수 투입품의 필요한 수량이 입고·사용 가능해진 시각 | tick |
| \hat A_i, e_i | 판단 당시 ETA, 실현 잔차 A_i−\hat A_i | tick |
| F_i(a) | P(A_i≤a \mid I_t,u) | 0–1 |
| M | max_i A_i, 다섯 품목의 충족시각 후보 | tick |
| B, d | 실제 배치 시작, 사전에 동결한 자재 필요 시각 | tick |
| C | 도로/교대/서비스 환경의 공통 상태 | 범주 또는 벡터 |
| Q_i(s), q_i | 시간 s의 기존 규칙상 배분 가능 수량, 배치 필요량 | BOM 수량 단위 |
| L(s) | 설비 및 기존 작업 선택 조건 충족 여부 | 0/1 |
| J(u,\omega) | 동일 세계 \omega에서 기존 장부의 총비용 | 기존 비용 단위 |

프로젝트에서 1틱=30초, Leipzig 기본 실행 H=24,780틱이라는 값은 내부 브리프의 조건이다(공개 URL not found). 시간과 물량의 판정 순서는 기존 엔진을 사용하고 연구용 표기만 추가한다.

### 1.2 전역 상관과 조건부 상관의 차이

**확립(확률의 직접 유도).** 공통 상태 C가 있고 I_t,u를 고정할 때, 전체 공분산은 다음 두 항의 합이다.

$$
\operatorname{Cov}(A_i,A_j\mid I_t,u)
=E[\operatorname{Cov}(A_i,A_j\mid I_t,u,C)\mid I_t,u]
+\operatorname{Cov}(E[A_i\mid I_t,u,C],E[A_j\mid I_t,u,C]\mid I_t,u).
$$

모두 tick². 두 번째 항은 조건별 평균이 함께 변하는 효과다. C가 배차 판단 시 이미 완전히 알려진 교대 일정, 도크 휴무 또는 현재의 혼잡 단계라면 이를 평균 ETA에 반영한 후에도 같은 공분산을 다시 붙이는 것은 잘못된 모델링이다.

**합성 반례 C01.** 두 종류의 관측 가능한 교대 상태가 같은 빈도로 발생하고, 각 상태에서 다섯 품목의 기한 내 도착확률이 각각 모두 0.99 또는 모두 0.81이라고 한다. 상태 안에서는 독립이다. 상태를 무시하면 각 품목 정시확률은 0.90이고, 정시 지시변수 쌍의 공분산은 0.0081이다. 그러나 조건부로는 공분산 0이며 최적 공동 확률은 각각 0.99⁵ 또는 0.81⁵이다. 상태를 모르는 관찰자의 진짜 혼합 확률은 (0.99⁵+0.81⁵)/2 = 0.649834245이고, 전역 주변의 곱 0.9⁵=0.59049와 다르다. 반면 상태가 보이는 배차기에서는 조건부 주변의 곱이 정확하다.

이것은 조건부 확률의 직접 계산이며 실측치가 아니다. 교대 공유가 있다는 이유만으로 남은 예측 오차에도 상관을 추가하는 가설을 기각하는 단위시험이다. 참고 이론: Embrechts, McNeil & Straumann(2002), *Risk Management: Value at Risk and Beyond*, Cambridge University Press, pp.176–223, https://doi.org/10.1017/CBO9780511615337.008 ; 저자 원고 https://people.math.ethz.ch/~embrecht/ftp/pitfalls.pdf .

**제안:** 세 모형을 비교한다. (i) 전역 평균+독립, (ii) 같은 시간대·교대·현재 큐를 이용하는 조건부 주변+독립, (iii) (ii)와 완전히 동일한 주변+공동 잔차. (i)→(ii)의 개선을 (ii)→(iii)의 의존 효과로 보고하지 않는다. 일반 보고서의 Guo, Wallace & Kaut(2019), INFORMS Journal on Computing 31(4), 654–670, https://doi.org/10.1287/ijoc.2019.0906 은 시공간 시나리오의 방법 근거이나, TAKT 조건부 잔차의 존재를 증명하는 자료는 아니다.

### 1.3 공분산을 물리적 원인별로 나눴다고 해서 인과적 기여가 식별되는 것은 아니다

**관행 및 가정:** 국소 선형 근사로 e=BZ+η를 쓸 수 있다. 여기서 e는 5차원 ETA 잔차(tick), Z는 표준화된 공유 도로/교대/서비스 환경(g차원, 무차원), B는 민감도 행렬(tick), η는 개별 또는 잔여 오차(tick).

$$
\Sigma_e=B\Sigma_Z B^\top+\Sigma_\eta+
B\operatorname{Cov}(Z,\eta)+\operatorname{Cov}(\eta,Z)B^\top .
$$

공분산 단위 tick². 마지막 두 항은 공유 상태와 잔여 오차가 무상관일 때만 사라진다. 요인이 서로 상관되면 도로·교대·도크의 분산 기여를 각 열의 제곱으로 더하는 계산도 정확하지 않다. B의 열을 직교 회전해도 B Bᵀ가 같을 수 있으므로 동일한 공분산은 유일한 원인 분해를 보장하지 않는다(직접 선형대수 유도). 실제 사건 ID, 개별 요인 제거 팔, 경로·교대·설비 상태가 필요하다.

선형 경로합은 wᵀX, 경로 간 공분산은 w_rᵀΣ_Xw_s이지만, 도크가 포화되어 도착 순서가 바뀌고 휴식이 삽입되는 경우 w 자체가 미래 상태에 따라 바뀐다. 단순 고정 노출 벡터는 그 상황에서 근사일 뿐이다. VRP의 시간창 비선형 처리에 관한 근거: Bomboi et al.(2022), 4OR 20, 217–239, §4–5, https://link.springer.com/article/10.1007/s10288-021-00476-z .

공유 도크에는 서로 다른 두 효과가 있다. 도크의 생산성이 낮은 날 여러 차량이 같이 지체하는 외생 효과와, 한 차량이 선점해서 다른 차량이 늦어지는 내생 경쟁 효과이다. 후자를 독립된 다섯 ETA에 미리 추가하고 엔진 큐를 또 실행하면 이중계상된다. 반대로 경쟁에 따른 배타적 서비스 순서를 공통 양의 충격으로 치환하면 불가능한 동시 하역을 만들 수 있다. **제안:** 도크 환경에만 공통 충격을 주고 실제 자원 점유 순서는 기존 이벤트 큐에 맡긴다. 실제 자동차 부품 도크에서 이 두 기여를 독립적으로 측정한 공개 자료는 **not found**. 이 구분을 요구하는 측정 한계의 근거: 미국 DOT OIG(2018), https://www1.oig.dot.gov/library-item/36237 .

### 1.4 투어 평가 정보의 세 가지 함정

| 함정 | 실패 시험(제안) |
|---|---|
| 미래 관측 사용 | 시드의 미래 사건/완료 정보에 접근하지 못하는 검사기를 붙이고 동일 I_t를 복원할 때 같은 예측이 나오는지 확인한다. |
| 공통 요인의 업데이트 누락 | 첫 차량이 정차를 마치거나 공유 도로 충격을 관측한 직후 남은 품목 예측을 다시 생성한다. 아직 미래인 사건을 읽어 보정하지 않는다. |
| 정책 선택에 따른 표본 편향 | 후보 전부를 고정한 리플레이와 정책이 선택한 후보의 기록을 분리한다. 위험 후보가 선택되지 않아 관측되지 않는 것을 좋은 ETA 정확도로 간주하지 않는다. |

시공간·그룹 자료를 무작위 행 분할하면 독립된 새로운 관측에 대한 오차가 낙관적으로 측정될 수 있다는 Roberts et al.(2017), Ecography 40(8), 913–929의 연구를 검증 설계에 활용한다. 해당 연구의 직접 분야는 생태 자료이며 물류에 대한 실증은 아니다. 출처: https://doi.org/10.1111/ecog.02881 ; 저자 원문 https://www.biom.uni-freiburg.de/mitarbeiter/dormann/roberts-et-al-2017-ecography.pdf/at_download/file .

## 2. 공동 완료확률이 정확해도 잘못된 의사결정이 되는 반례

### 2.1 사건 자체의 정의가 틀릴 수 있다

**확립(정의).**

$$
P(M\le d\mid I_t,u)
=P(A_1\le d,\ldots,A_5\le d\mid I_t,u).
$$

조건부 독립에서만 이것이 \prod_i F_i(d)와 같다. 점 ETA 방식은 \mathbf{1}\{\max_i\hat A_i\le d\}이며 0 또는 1을 내놓는 분류기이다. 정규 공분산을 쓰는 방법은 해당 결합분포가 적절할 때만 공동 CDF를 제공한다. 출처: https://doi.org/10.1017/CBO9780511615337.008 ; 선행 일반 보고서 §2, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X016/webgpt.md .

그러나 M이 실제 시작을 나타내려면 충족된 수량이 예약·유지되고 설비/수요 조건이 충족된 뒤 계속 가용해야 한다. 이 조건이 없으면 다음 사건을 직접 사용해야 한다.

$$
B=\inf\{s\ge t:\ Q_i(s)\ge q_i\ \forall i,\ L(s)=1\}.
$$

수요 release와 기존 배치 선택 규칙은 L에 포함한다. 기한 내 키트 최초 동시 충족과 실제 배치 시작을 구별한다. 예약 여부와 입고 완료는 별도 이벤트이며, 현 엔진 재고가 단일 수량이면 물리적 로트 정체성은 알 수 없다(내부 브리프, 공개 URL not found).

**합성 반례 C02:** 첫 네 품목은 t+1에 도착, 다섯째는 t+3에 도착, 첫 품목의 필요량은 t+2에 다른 작지가 먼저 사용, 그 품목은 이후 재입고 없음. 개별 최초충족 최대값은 t+3이나 실제 배치는 시작하지 못한다. 공분산 모형이 정확해도 M의 해석이 틀리면 100% 키트 정시 예측이 0% 배치 시작을 만들 수 있다. 직접 구성한 엔진 회귀시험이며 외부 수치가 아니다.

### 2.2 공동 정시확률과 실제 정지 비용의 순위가 반대가 되는 정확한 예제

**합성 반례 C03 (새로운 반례, 동일 주변분포).** 세 품목은 이미 충분하고, 나머지 둘은 기한 d로부터 0, 1, 100틱 뒤에 각각 1/3 확률로 도착한다. \hat A_i를 모든 팔에 동일하게 둔다. 두 후보의 각 품목 주변분포, 평균 101/3틱, MAE/RMSE 및 정시확률이 모두 같다. 기한 뒤 상대 시각을 표로 쓴다.

| 세계(각 1/3) | 후보 U의 A1−d, A2−d | 후보 V의 A1−d, A2−d |
|---|---|---|
| 1 | (0,0) | (0,1) |
| 2 | (1,100) | (1,0) |
| 3 | (100,1) | (100,100) |
| 공동 정시확률 | 1/3 | 0 |
| 평균 시작 지연(설비 등 모두 준비) | 200/3 = 66.6667 tick | 102/3 = 34 tick |

독립 곱은 두 후보 모두 1/9로 동점. 정확한 joint 확률만 최대화하면 U 선택. 기존 장부에서 이 한 공장의 지속 정지 비용이 c(비용/tick)이고 다른 비용·법적 상태가 같으며 H≥d+100이라면 V를 고를 때 기대 정지 비용은 98c/3만큼 작다. 따라서 공동 확률이 정확해졌다는 사실만으로 장부 가치가 나아지는 것은 아니다. 모든 수치는 표의 유한 확률을 직접 계산한 값이다.

이 반례는 기한 하나의 joint CDF만으로는 전체 지연분포를 비교할 수 없음을 보여준다. 정수 틱에서,

$$
E[(\min(B,H)-d)^+]=\sum_{s=d}^{H-1}[1-P(B\le s)],\quad d\le H.
$$

양변 단위 tick. 이를 비용으로 바꾸려면 실제 정지 상태 조건과 비용률을 사용한다. 미도착도 H 내에는 검열된 지연으로 기록할 수 있지만 H 이후 최종 도착 시간을 안다고 주장하지 않는다. 방법론적 관련: Elmachtoub & Grigas(2022), *Smart “Predict, then Optimize”*, Management Science 68(1), 9–26, https://doi.org/10.1287/mnsc.2020.3922 (예측과 최적화의 손실 함수가 다르다는 연구이며 위 반례는 직접 유도).

### 2.3 정규 공분산/분산 감점의 부호가 항상 같지 않다

**확립(직접 유도).** 경로 소요 T가 정규이고 평균 μ를 고정한 경우 정시 확률은 \Phi((d-\mu)/\sigma). 표준편차에 대한 미분은

$$
\frac{\partial}{\partial\sigma} P(T\le d)=
-\frac{d-\mu}{\sigma^2}\varphi((d-\mu)/\sigma).
$$

\Phi, \varphi는 표준 정규 CDF와 밀도, μ,d,σ는 tick; 미분 단위 tick⁻¹. d>μ이면 분산 증가는 불리하고 d<μ이면 기한 내 도달할 확률을 오히려 높인다. 이는 늦을 것으로 예상된 경우의 분산 증대를 장려하라는 뜻이 아니다. 기대 지각과 심한 지연이 증가할 수 있다. 일반적인 공분산 패널티는 목적에 따라 틀린 부호를 줄 수 있다. 참고: Bomboi et al.(2022)의 작은 실패 허용률 하에서 분산 과소추정 논의, https://link.springer.com/article/10.1007/s10288-021-00476-z ; Rostami et al.(2021)의 평균–분산 목적, https://doi.org/10.1287/opre.2020.2037 .

**독립이 오히려 정확하거나 더 유리한 조건**(확립된 특수 경우, 직접 유도):

- 한 품목만 부족하고 나머지는 기한 전 확정적으로 준비된 상태라면 공동 성공은 그 한 품목의 F_i(d)뿐이다. 공동 계산을 추가할 정보 이득은 0이다.
- 후보의 모든 물량·시간 상태가 결정론적이면 공동 시뮬레이션의 예측 이득은 0이다.
- 결과의 관련 비용이 \sum_i g_i(A_i)처럼 분리 가능하고 모든 후보에서 주변분포가 고정돼 있다면 기대비용은 \sum_i E[g_i(A_i)]이므로 의존 구조가 어떻든 같다. 실제 TAKT 정지 비용은 이 구조라고 가정하지 않는다.
- 실제 비용차가 두 후보의 의존구조 불확실성으로 발생할 수 있는 범위보다 훨씬 크다면 순위를 바꿀 필요가 없다. 상대적인 값 범위를 이용해 이를 검사할 수 있다.
- 조건부 독립이 실제로 성립하며 주변이 정확하면 독립 추정은 맞다. 불필요한 공분산 추정에는 유한 표본 오차와 계산비용만 추가될 수 있다. §4.1 수축 근거: https://doi.org/10.1016/S0047-259X(03)00096-4 .

### 2.4 공분산 기반 확률을 하드 승인 규칙으로 바꾸면 안 되는 이유

**방법:** 조건부 주변만 아는 경우

$$
p_L=\max(0,\sum_i F_i(d)-4),\qquad p_U=\min_i F_i(d)
$$

가 모든 가능한 결합분포에 대한 범위이다(합집합 부등식 및 부분집합으로 직접 유도). 서비스 기준 \tau=1-\epsilon이 이미 확정되어 있다면 p_L≥τ일 때 모든 해당 의존 모형에서 통과, p_U<τ일 때 모두 실패, 그 사이에서만 추가 정보가 필요하다. \epsilon은 무차원 실패 허용률이며 하드 물리/법적 제약과는 분리한다.

예를 들어 다섯 주변 정시확률이 0.99이면 하한 0.95, 상한 0.99로 계산된다. 0.95 기준에서는 모든 결합이 통과한다. 다섯 값이 0.9면 범위 [0.5,0.9]라서 0.95 기준에서는 어떠한 상관 모형도 통과시킬 수 없다. 이는 단위시험이며 실제 목표치의 추천은 아니다. 추가 확률적 탈락 규칙은 별도 팔에서만 시험한다.

상관이 추정되더라도 결합분포가 불명확하면, 분포 집합 \mathcal P(\mu,\Sigma,\text{support})를 놓고

$$
\inf_{P\in\mathcal P} P(M\le d)\ge\tau
$$

를 고려할 수 있다. 하지만 이는 모델 불확실성에 대해 훨씬 더 보수적인 별도 서비스 정책일 수 있다. Steve Zymler, Daniel Kuhn, Berç Rustem(2013), Mathematical Programming 137, 167–198은 모멘트 기반 공동 확률 제약의 근사와 scaling의 영향을 분석했다. 적용 영역은 논문의 저수지 제어 사례이며 TAKT에서 최적의 불확실성 집합은 **not found**. 출처: https://doi.org/10.1007/s10107-011-0494-7 ; https://infoscience.epfl.ch/entities/publication/ff3262a3-b7c4-4d5c-92a4-fce20b23a125 .

## 3. 시드 논문 자체에서 발견한 부정적 결과 및 검증의 한계

### 3.1 Bomboi 등의 가능성 판정: 이기지 못한 설정과 제거해도 되는 계산

Federica Bomboi, Christoph Buchheim, Jonas Pruente(온라인 2021, 권호 2022), *On the stochastic vehicle routing problem with time windows, correlated travel times, and time dependency*, 4OR 20, 217–239. 출판사 본문 §4.1.2, §4.2.2, §5.2 직접 열람. https://link.springer.com/article/10.1007/s10288-021-00476-z .

| 확인할 반대 질문 | 원문 결과 |
|---|---|
| 상관이 매번 더 좋은 해를 만들었나? | Table 2에서 30개 설정 중 가능성 측면 우세 4개; 다른 설정의 동일해/공동 실패도 존재. |
| 더 복잡한 절단 보정은 필요한가? | Table 4: 공분산+절단 불가능해 포함 1/30, 공분산 유지·절단 제거도 1/30. 절단 제거 시 실행 시간 약 85% 감소. |
| 샘플링은 언제나 오류 없는 기준인가? | Table 4에서 10,000개 일반 및 적응 표본법 각각 불가능 설정 2/30. |
| 시간대와 공분산의 결합 효과를 따로 검증했나? | Table 3 시간대 비교는 공분산 없이 실행: 시간대 무시 6/30 실패, 반영 0/30. |
| 실행 시간의 대가는? | Table 2 무공분산 방법 실행 시간은 공분산 방법의 77–79%. |

분모 30은 논문의 설정 수(10 인스턴스×3 실패 허용률)로 해 안에 한 개 이상의 불가능 투어가 있는지 판정한 것이다. 전체 투어 수, 트럭 지연 수 또는 실세계 재현 오류율이 아니다. 표의 모든 수치는 위 원문 §4–5에서 확인.

**외적 타당성의 약점.** Duisburg 사례는 25일간 같은 시각의 Google Maps OD 예상 시간으로 공분산을 구성했다. 날짜마다 최단 경로가 달라질 수 있고, 차량 적재는 무한으로 단순화했다. 불가능한 시간창 설정은 다시 생성했으며, 시간대 확장에는 하루 자료를 이용했다. 검증 표본은 원자료에 맞춘 확률 모형에서 생성했다. 따라서 현실의 장기간 사고·도크 꼬리에 대한 독립적인 외부 검증은 아니다. 출처: 같은 원문 §2, §4.1.2, §4.2.2.

**우리 사례의 변경:** 85% 속도 개선 사례를 반대로 활용한다. 정밀 보정 단계를 하나씩 제거하는 ablation을 실시하고, 공동 확률이 정확해도 처리 시간·후보 수·정차 재검사 횟수에서 실패하는 모형을 탈락시킨다. 원문 원시 OD 표본/코드 및 독립적 공장 재현 결과는 **not found**.

### 3.2 Bakach 등의 13.76%를 평균 절감률이라고 해석해서는 안 된다

Iurii Bakach, Ann Melissa Campbell, Jan Fabian Ehmke, Timothy L. Urban(2021), *Solving vehicle routing problems with stochastic and correlated travel times and makespan objectives*, EURO Journal on Transportation and Logistics 10, 100029. https://doi.org/10.1016/j.ejtl.2021.100029 ; 출판사 https://www.sciencedirect.com/science/article/pii/S2192437621000017 ; 공개된 저자 논문 journal pre-proof 본문 https://www.researchgate.net/publication/348598651_Solving_Vehicle_Routing_Problems_with_Stochastic_and_Correlated_Travel_Times_and_Makespan_Objectives .

| 사례(저자 원고의 표 번호) | 보고 결과/부정적 해석 |
|---|---|
| Table 11, 정규, 20고객·3차량, 변동계수 0.25, INC 90 | 개선 0.00%로 표시. |
| Table 15, shifted gamma, 동일 고객·차량·변동계수, INC 75 및 90 | 두 경우 모두 개선 0.00%로 표시. |
| §6.2 Table 11, 20고객 | 대부분 설정의 평균 개선은 약 1% 이하; 가장 큰 그룹 평균 4.20%. |
| Table 12, 평균 makespan+표준편차 | 그룹 평균 최대 4.38%; 개별 최대 개선 13.76%와 구별. |
| Table 5, 정규 입력, matrix 2, \rho=0.8, 5경로 각 8구간 | makespan 표준편차 추정의 평균 절대 백분율 편차 51.50%. |

INC는 논문이 구성한 사고 주변 상관 패턴이다. 변동계수=구간 소요시간 표준편차/평균(무차원). 표의 0.00은 원문의 표시 정밀도이며 수학적 동일성을 증명하지 않는다. 원문의 목적값은 경로 최대 종료시간 또는 그 평균+표준편차(시간 단위)다. 백분율은 원문 비교 방식의 결과이고 게임의 원화/비용 장부 절감률이 아니다. 근거: 위 저자 원고 §4, §6.

**더 중요한 경고:** 저자들은 shifted exponential의 상대적으로 큰 개선 중 일부가 무상관 선정 해를 다른 상관 행렬로 재평가할 때의 근사 정확도 부족과 관련될 수 있음을 직접 언급한다(§6.2). 평균+표준편차 목적에서는 평균 과대추정과 표준편차 과소추정이 서로 상쇄되는 경우도 설명한다(§4). 그러므로 같은 근사 계산기로 후보를 만들고 다시 검증하면 절감률도 왜곡될 수 있다.

다음 검사를 추가한다. 후보를 선택하는 계산기와 최종 평가기를 독립적으로 구현한다. 예를 들어 정규 재귀 근사를 선택에 사용했다면 평가에는 동결된 경험적 joint 시나리오 및 원래 이벤트 재생을 사용한다. 모든 목적값에 대해

$$
MAPE=100\,n^{-1}\sum_{k=1}^{n}|\hat\theta_k-\theta_k^{ref}|/|\theta_k^{ref}|
$$

(분모가 0 아닌 n개의 설정, %). 평균, 표준편차, 기한 CDF, 실제 장부를 서로 분리해 기록한다. 목적값의 상대 오차가 작아도 각 구성항의 오차를 숨길 수 있다.

출판사 전문 및 EconStor PDF는 이번 열기에서 각각 403/접근 방지 페이지가 나타났다. 서지·초록은 출판사 색인, 위 표와 제한은 열린 저자 원고 HTML에서 확인했다. 출판 최종판 Table 5–18과 저자 원고의 모든 셀을 대조하는 독립 검증은 **not found**. 원문 코드 실행 및 논문 결과의 재현은 수행하지 않았다.

### 3.3 Rostami 등의 정확 알고리즘: 정확성은 선택한 목적에 대한 정확성이다

Borzou Rostami, Guy Desaulniers, Fausto Errico, Andrea Lodi(2021), *Branch-Price-and-Cut Algorithms for the Vehicle Routing Problem with Stochastic and Correlated Travel Times*, Operations Research 69(2), 436–455. https://pubsonline.informs.org/doi/10.1287/opre.2020.2037 ; 대학 저장소 https://hdl.handle.net/11585/905160 ; 저자 원고 색인 https://cris.unibo.it/retrieve/fb70c728-c178-414d-a40d-bcf169ed5956/Correlated_VRP_OR.pdf .

- 초록은 최대 75고객을 보고하지만 저자 원고 §1.3 직전 설명에서는 일반 상관행렬 32고객, 인접 구간만 상관인 경우 75고객으로 구별한다. 따라서 75를 일반 상관 문제 크기의 보장으로 인용하지 않는다.
- 평균과 분산을 알고 있다고 가정하고 이동시간 변동성을 줄이는 목적이다. 평균 주행시간의 일부 증가와 맞바꾼 분산 개선을 보고한다. 조립 시작 확률, 도크 대기, 실제 작업 지시 지각 비용의 우월성은 검증하지 않는다.

위 두 문장은 출판사 초록 및 저자 원고의 공개 색인에서 확인했으며, 이번 직접 PDF 열기는 403이었다. 구체적인 비용–정시율 상쇄에 대한 별도의 외부 재현 또는 TAKT 실증은 **not found**. 참고로 앞선 일반 보고서의 원문 §4.3은 Table 5의 그룹 결과를 별도로 기록하고 있으므로 중복 전재하지 않는다.

**반대 판정:** 기대값과 분산이 개선된 것으로 보고된 알고리즘을 정확한 결합확률 최적화기라고 부르면 안 된다. 평균–분산 점수는 목적 자체를 바꾸므로 기존 장부를 유지하는 공동 확률/장부 추정 교체 팔과 분리한다.

## 4. 추가 문헌 — 표준 모델, 추정 및 평가가 실패하는 조건

### 4.1 공분산 추정은 데이터가 적으면 오히려 불리하다

Olivier Ledoit & Michael Wolf(2004), *A well-conditioned estimator for large-dimensional covariance matrices*, Journal of Multivariate Analysis 88(2), 365–411. 표본 공분산이 큰 차원에서 수치적으로 불안정해지는 문제와 수축 추정의 제곱 손실 기준 개선을 연구했다. https://doi.org/10.1016/S0047-259X(03)00096-4 ; 저자 PDF https://www.ledoit.net/Well-conditioned2004.pdf ; 구현 문서 https://scikit-learn.org/stable/modules/generated/sklearn.covariance.LedoitWolf.html .

이 연구는 어떤 \Sigma 추정기가 반드시 TAKT의 공동 확률 또는 배차 비용을 개선한다는 뜻은 아니다. 다섯 변수만 보더라도 독립 세계 n이 작고 각 시점/판/노출별로 분할하면 표본이 부족해진다. 선형대수로 표본 공분산 S의 rank≤min(5,n−1). n≤5이면 다섯 ETA의 비정칙 행렬이 필연적이다. 수백 도로·교대 요인을 넣으면 차원이 더 커진다.

**제안:** 같은 주변분산을 보존하는 상관 수축 대조를 추가한다.

$$
R_\lambda=(1-\lambda)\widehat R+\lambda I,\quad
\Sigma_\lambda=D R_\lambda D,\quad
D=\operatorname{diag}(\sigma_1,\ldots,\sigma_5).
$$

\lambda∈[0,1]은 무차원 수축 강도; D는 tick, Σ는 tick². 이것은 Ledoit–Wolf 원 식과 동일하다고 주장하는 것이 아니라 주변분산을 고정하려는 TAKT 실험용 단순 수축이다. 완전 공유된 사건의 구조적 동일성은 수축하기 전에 묶어야 한다. R이 유효한 PSD 상관이면 이 조합 역시 유효하다. 모든 비대각을 별도 관측 부분집합에서 추정한 행렬은 반드시 PSD인지 검사한다. PSD 조건만 충족해도 비정규 주변을 가진 확률변수의 모든 목표 Pearson 상관이 실현 가능하다는 보장은 없다. 근거: https://doi.org/10.1017/CBO9780511615337.008 .

다음 반증을 수행한다. 독립이 참인 synthetic 환경에서 25개 독립 세계만으로 추정한 공분산과 독립, 수축 공분산을 동일 held-out 세계에서 비교한다(25는 제안한 스트레스 설정, 권장 최소 표본 수 아님). 독립 팔과 동일 정보에서 추정 오차로 BS가 나빠지면 과대적합이 확인된다. 일반적인 정규 공분산 추정의 최적성은 특정 손실에 한정된다.

### 4.2 정규·극값·꼬리: 평균이 맞아도 지연확률이 틀릴 수 있다

추가 1차 근거: Sangjun Park, Hesham Rakha, Feng Guo(2010), *Calibration Issues for Multistate Model of Travel Time Reliability*, Transportation Research Record 2188, https://doi.org/10.3141/2188-09 . 첨두 시간대의 현장 이동시간이 다봉형인 관측을 보고하고 시점·일간 변동에 따른 교통 상태 혼합을 설명한다. 단일 정규 또는 단일 로그정규 분포의 적용을 항상 정당화하지 못한다.

권위 있는 추가 리뷰: Beda Büchel & Francesco Corman(2020), Frontiers in Built Environment 6:70, https://doi.org/10.3389/fbuil.2020.00070 . 도로 기반 대중교통의 시간 변동 모델에 다양한 분포와 운영 조건이 사용된다는 연구 지형을 보여준다. 버스에서 얻은 적합 분포를 트럭의 사용가능 ETA에 보정 없이 복사할 근거는 아니다.

**합성 반례 C04:** 도착 소요가 90% 확률로 10틱, 10% 확률로 110틱인 하나의 품목을 생각한다. 평균 20틱, 분산 900 tick², 표준편차 30틱이다. 같은 평균·분산의 정규근사는 음의 소요시간에 \Phi(-2/3)>0의 질량을 둔다. 기한 50틱의 실제 정시확률은 0.9, 정규 모형은 \Phi(1)≈0.8413. 기한 109틱까지 실제 0.9인 반면 정규 모형은 \Phi(89/30)≈0.9985가 되어 반대 방향으로 틀린다. 이 계산은 직접 구성한 혼합 예제이며 외부 실측치가 아니다. 공유 사고를 다섯 품목에 같은 상태로 적용하면 단일 정규 오차가 공동 사건에 전파된다.

**극값 적용의 한계:** 위 seed Bakach의 결과는 유한한 최대값의 재귀 근사로, 다섯 품목에 점근 Gumbel을 무조건 사용하라는 이론이 아니다. 고정된 상한/시간창 대기/미완료 질량 또는 완전 공유 사건에서는 독립·동일분포 최대값의 점근 가정을 만족한다고 할 수 없다. 정규 ETA로부터 생성한 값이라도 휴식 경계에서 90틱(내부 EU 판 설정)의 추가 지연이 특정 상태에만 삽입되면 혼합 분포가 된다. 고정 휴식의 조건은 실제 법적 상태 기계로 판단한다. 출처: https://doi.org/10.1016/j.ejtl.2021.100029 ; https://link.springer.com/article/10.1007/s10288-021-00476-z ; 내부 브리프(공개 URL not found).

Gaussian copula의 선형 상관과 t copula의 꼬리 의존은 다른 속성이다. 기존 조사에 있는 Demarta & McNeil(2005), International Statistical Review 73(1), 111–129, https://doi.org/10.1111/j.1751-5823.2005.tb00254.x 는 t copula의 극단 의존 이론 근거다. 사고는 무조건 t copula라고 할 수도 없다. 정확한 두 모형의 선택은 사고별 유지 기간과 조건부 동시 초과의 held-out 오차로 판단할 문제이다. 5품목에 대한 최적 자유도 및 꼬리 상관 실측값은 **not found**.

### 4.3 평가 지표에 대한 실제 상충: Energy score 대 Variogram score

이 부분은 기존 일반 조사에 없었던 문헌군이다.

| 저자·연도·venue | 확인된 결과와 한계 | 출처 URL |
|---|---|---|
| Michael Scheuerer & Thomas M. Hamill, 2015, Monthly Weather Review 143(4), 1321–1334 | 모의 및 Colorado의 5개 풍력 위치에서 energy score의 상관 오류 구별 능력이 제한적이고 variogram 기반 지표가 유용하다고 보고. 트럭 연구는 아님. | https://doi.org/10.1175/MWR-D-14-00269.1 ; https://repository.library.noaa.gov/view/noaa/22327 |
| Florian Ziel & Kevin Berk, 2019, arXiv:1910.07325, preprint | 반대로 모의·실제 자료 실험에서 energy score도 의존 오류를 비교적 잘 구별할 수 있다고 보고. 출판 동료심사 버전은 이번 조사에서 not found. | https://arxiv.org/abs/1910.07325 |
| C. Alexander, M. Coulon, Y. Han, X. Meng, 2024(온라인 2022), Annals of Operations Research 334, 857–883 | 금융 자료로 파라미터화한 생성 환경에서 variogram의 p=0.5가 전체적으로 우수. 모형/손실 선택에 따른 결과이며 보편적 승자를 증명하지 않음. | https://link.springer.com/article/10.1007/s10479-022-04611-9 |

위 상충은 같은 물류 benchmark의 독립 재현 실패가 아니다. 평가 방법의 일반화에 관한 구체적인 반대 결과이며, 단일 지표로 공동모형의 성공을 선언하지 말라는 근거다. 물류 도착 공동확률을 대상으로 한 위 세 연구의 독립적 재현은 **not found**.

**제안:** 실제 도착 벡터 y(tick)와 forecast 분포 X(tick)에 대해 아래 진단을 동시에 계산한다.

$$
ES(F,y)=E\|X-y\|_2-\tfrac12 E\|X-X'\|_2,
$$

$$
VS_p(F,y)=\sum_{i<j}w_{ij}
\big(|y_i-y_j|^p-E|X_i-X_j|^p\big)^2.
$$

X'는 같은 F에서 독립적으로 뽑은 벡터; ES는 tick, VS는 w가 무차원이면 tick^(2p). p=0.5 및 사전 동결한 w_{ij}=1/10(다섯 품목의 열 쌍에 동일 가중)은 실험 제안. 위 정의는 Scheuerer & Hamill의 방법에 근거하되 본 보고서의 쌍 가중치로 구성했다. ES를 표본으로 계산할 때 서로 다른 시나리오 쌍을 사용하고 동일 K 및 동일 편향 보정식을 유지한다.

VS는 품목 간 차이에만 의존하므로 모든 예측에 같은 시각 편향을 더해도 예측 차이 항이 불변이라는 직접 반례가 있다. 따라서 VS의 개선만으로 도착시각 자체가 정확하다고 할 수 없다. 그리고 두 점수 모두 기한 d의 다섯 품목 교집합 확률만을 직접 측정하는 지표는 아니다. 기한별 Brier 및 log loss, 실제 비용도 별도 평가한다.

### 4.4 샘플 수와 후보 탐색: 좋은 점수를 고르는 순간 낙관 편향이 생긴다

James E. Smith & Robert L. Winkler(2006), *The Optimizer’s Curse: Skepticism and Postdecision Surprise in Decision Analysis*, Management Science 52(3), 311–322, https://doi.org/10.1287/mnsc.1050.0451 ; Duke 대학 서지 https://scholars.duke.edu/publication/798952 . 연구의 핵심은 후보별 추정이 무편향이어도 최고 추정값을 선택하면 선택된 가치가 평균적으로 과대평가될 수 있다는 것이다.

**확립(직접 유도):** 후보들의 추정 가치 \hat V_j가 각각 무편향이라면

$$
E[\max_{j=1,\ldots,m}\hat V_j]\ge\max_j E[\hat V_j].
$$

비용 최소화에서는 반대 부등식. \hat V는 비용 단위, m은 후보 수. 두 후보의 실제 가치가 0이고 독립적인 추정오차가 ±1 비용 단위(각 1/2)라면 최고 추정값의 기대값은 (3/4)×1+(1/4)×(-1)=0.5인데 실제 이득은 0이다. 2개 후보를 비교할 뿐인데도 편향이 생기는 합성 예제다.

**대응:** 순위 탐색용 표본과 최종 선택 후보 재평가용 독립 표본을 분리한다. 후보군을 늘린 팔과 줄인 팔은 고정 후보 비교 결과와 end-to-end 효과를 별도로 보고한다. 모든 후보를 같은 큰 참조 표본으로 평가하여 단순히 우연히 최댓값을 뽑은 성과를 정책 절감으로 간주하지 않는다.

## 5. 데이터의 실패 모드 — 공개 자료가 있어도 우리 키트 검증 자료는 아니다

### 5.1 도로 관측·예상 시간·하역 기록은 서로 다르다

미국 FHWA, *Application of Travel Time Data and Statistics to Travel Time Reliability Analyses: Handbook and Support Materials*, Chapter 2, https://ops.fhwa.dot.gov/publications/fhwahop21058/chap2.htm . 공식 안내는 여러 프로브 제품의 링크 시간이 직접 주행 기록이 아니라 집계 속도로부터 합성될 수 있고, 집계가 실제 변동성을 약화시키는 점을 설명한다.

미국 DOT OIG(2018), *Estimates Show Commercial Driver Detention Increases Crash Risks and Costs, but Current Data Limit Further Analysis*, https://www1.oig.dot.gov/library-item/36237 . 전자 자료만으로 정상 상·하역 작업과 지체를 구분하기 어렵고 자료 대표성이 부족하다는 감사 결과를 발표했다. FMCSA 연구 설명도 이 간극을 인정한다: https://www.fmcsa.dot.gov/research-and-analysis/impact-driver-detention-time-safety-and-operations . 이에 따라 데이터셋의 공장 체류시간을 그대로 도크 대기시간 분포로 사용하지 않는다.

이 한계는 데이터 양을 늘려도 자동 해결되지 않는다. 관측 대상과 예측 대상이 다르면 \operatorname{Cov}(게이트 ETA, 게이트 ETA)는 \operatorname{Cov}(사용가능 입고 ETA, 사용가능 입고 ETA)가 아니다. 실제 차이를 다음처럼 분해 기록해야 한다(제안):

$$
A_i=G_i+W_i+S_i+P_i,
$$

G_i 게이트 도착 절대 tick, W_i 도크 대기, S_i 하역, P_i 입고·필요 처리 시간(각 tick), 단일 운송으로 필요한 수량이 모두 도착하는 경우. 분할 입고이면 수량 재고의 사건을 누적한다. Cov(A_i,A_j)는 각 성분의 교차 공분산까지 포함한다. 출처는 위 공식 데이터 한계 및 수학적 직접 분해.

### 5.2 기존 보고서에 없는 공개 자료·코드 후보

| 자료/저자·연도 | 실제 내용/활용 | 제한 및 출처 |
|---|---|---|
| Emmanouil Barmpounakis & Nikolas Geroliminis(2020), Transportation Research Part C 111, 50–71, pNEUMA | Athens 도심 동시간대 드론 기반 차량 궤적; 사이트는 약 50만 궤적과 복수 드론을 설명. 여러 경로에서 같은 시각의 속도/정체 충격을 재구성하는 시험에 사용 가능. | 국소 도심 첨두의 짧은 관측이며 공장 도크와 장거리 트럭은 아님. 기술 오류에 따른 일부 영역 결측 및 시각 간격 차이도 다운로드 FAQ에 명시. https://doi.org/10.1016/j.trc.2019.11.023 ; https://open-traffic.epfl.ch/ ; https://open-traffic.epfl.ch/index.php/downloads/ |
| Taxi Service Trajectory — Prediction Challenge, ECML PKDD 2015, UCI 공식 저장소 | Porto 442대 택시, 1,710,671개 완료 통행 레코드, 시작 시간·궤적·결측 표시를 활용해 동시간대 경로를 비교할 후보. | 완료 통행만 있어 선택/검열 편향; 택시는 화물 트레일러가 아니다. https://archive.ics.uci.edu/dataset/339/taxi%2B |
| FHWA 자료 품질 지침 및 NPMRDS 관련 문서 | 구간 속도/시간 집계, 결측 처리의 반례 시험 근거. | 상업 프로브 원시자료에 자유 접근 가능한지는 not found. https://ops.fhwa.dot.gov/publications/fhwahop21058/chap2.htm ; https://ops.fhwa.dot.gov/publications/fhwahop15033/sec2.htm |
| scikit-learn LedoitWolf | 표본 수가 적은 공분산에 대한 비교 구현 참조. | 이 구현의 shrinkage 목표는 주변분산 고정과 동일하지 않으므로 상관 수축의 자체 팔과 구별. https://scikit-learn.org/stable/modules/generated/sklearn.covariance.LedoitWolf.html |

pNEUMA 공식 다운로드 페이지의 본문 라이선스 표시는 CC BY-NC 4.0, FAQ는 CC BY 4.0으로 일치하지 않는다. FAQ가 링크한 DOI https://doi.org/10.5281/zenodo.10491409 의 본 레코드는 이번 열람 실패(429/리디렉션)로 확인하지 못했다. 따라서 상업적 게임 사용 권리는 **not found**로 남긴다. 어떤 자료도 이번 조사에서 다운로드 실행·정확한 라이선스 법률 확인까지 완료한 것은 아니다.

### 5.3 데이터를 재현 benchmark로 오인하는 실패

1. 같은 날의 링크 시간인지 확인하지 않고 임의로 속도·ETA를 붙이면 원하는 상관이 지워진다. 공통 도로/시간대 ID와 같은 시각의 관측으로 원본을 구성한다.
2. 완료 통행만 쓰거나 드론 기록이 끊긴 시간대를 삭제하면 기한 위반 표본이 선택될 수 있다. 결측, 미완료, censor flag를 보존하고 결측 처리 방식별 민감도를 기록한다.
3. 도로의 경로 선택과 시설 입고를 구별한다. 원래 차량 ID, 트랙터 연결 ID, 트레일러 ID, 화물 수량, 도크 시작·끝을 구분한 동기화된 제조 물류 공개 자료는 **not found**.
4. 길게 집계된 시간대의 평균만으로 30초 틱 내부의 변동을 생성할 수 없다. 그 분해는 합성 가정으로 표시한다.

위 1–4는 이 프로젝트의 데이터 변환 규칙 제안. 자료 특성의 근거는 https://ops.fhwa.dot.gov/publications/fhwahop21058/chap2.htm ; https://open-traffic.epfl.ch/index.php/downloads/ ; https://archive.ics.uci.edu/dataset/339/taxi%2B ; https://www1.oig.dot.gov/library-item/36237 .

## 6. 합성 충격 — 동일 주변분포를 유지하면서 반증력을 높이는 실험

기존 일반 보고서 §6은 factor copula와 순위 재배열 코드를 제안했다. 이번 추가 실험은 의존성이 없는 상태와 잘못된 공분산 및 서로 다른 꼬리를 일부러 포함하고, 정책 승리를 보장하지 않는다.

### 6.1 완전한 주변 고정의 검증과 물리적 구현 분리

층 A는 고정 후보와 고정 ETA의 잔차 벡터를 재배열하는 통계 시험이다. 각 후보의 i번째 잔차열 e_{1i},…,e_{Ni}의 값 다중집합이 모든 의존 팔에서 정확히 동일해야 한다. 고정된 해당 기록의 point ETA에 대해 MAE/RMSE도 동일하게 설계한다. 관측 정보가 다른 상태들을 함께 섞지 않고 동결된 state/candidate별로 수행한다. 이때 임의로 재배열한 ETA는 실제 투어의 시간·물량 제약을 만족하지 않을 수 있으므로 물리 장부 성과로 해석하지 않는다.

층 B는 원래 이벤트 큐에 외생 도로/서비스 충격을 주입한다. 이때 외생 원시 충격의 주변분포를 고정할 수 있으나 경로 합·내생 대기·휴식의 결과인 ETA 주변은 변할 수 있다. 최종 ETA 주변까지 고정되었다고 주장하지 않는다. 구조적으로 공유된 동일 차량/트레일러 사건은 분리해서 섞지 않는다.

층 C는 같은 외생 세계에서 실제 점수 모형만 교체한다. 예측기 RNG와 환경 RNG는 구별하고, 동일 외생 사건 ID로 대응시킨다. 선행 일반 보고서의 주변 보존 원리 및 출처: Iman & Conover(1982), Communications in Statistics – Simulation and Computation 11(3), 311–334, https://doi.org/10.1080/03610918208812265 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X016/webgpt.md .

### 6.2 필수 반증용 팔

| 환경 ID | 합성 구성(예시 수치는 설계값, 실측 아님) | 기대되는 기각 조건 |
|---|---|---|
| N0 | 조건부 독립, 동일 주변; 작은 학습 표본 | 가짜 공분산으로 BS/장부가 나빠지면 복잡 모형 기각. |
| N1 | 관측 가능한 교대 상태 혼합, 상태 내 독립(C01) | 조건부 독립보다 전역 공분산이 나쁘면 이중 보정 기각. |
| N2 | 같은 다섯 주변 중 3개 확정, 나머지 2개의 copula 교환(C03) | 높은 공동 정시확률이 정지 비용 순위를 틀리는지 확인. |
| N3 | 단일 도크의 배타적 서비스 경쟁; 외생 서비스 시간 충격은 동일 분포 | 동시 서비스 등 불가능 사건 생성 시 해당 모형 즉시 실패. |
| N4 | 공통 사고 혼합(C04), 정상 및 사고 지속 구간 분리 | 정규/순간 충격 모델이 꼬리에서 과신하면 기각. |
| N5 | 공유 경로가 있었으나 실제 통과 시각이 겹치지 않음 | 공간 노출만 쓴 고정 상관이 거짓 상관을 만들면 기각. |
| N6 | 동일 트레일러에서 2품목 분리 하역; 트랙터 중도 교체 | 이동 사건을 2회 표본화하거나 과거 지연을 새 트랙터가 중복 상속하면 실패. |
| N7 | 정차 완료 뒤 알려진 도로/도크 관측으로 사후 분포 변경 | 기존 상관을 계속 사용한 모델의 보정 악화 측정. |
| N8 | 충분 재고·큰 시간 여유·실질적으로 동일한 후보 가치 | 복잡 모델의 이득 0 또는 CPU 초과 확인. |

다음은 기존 보고서의 일반 Gaussian factor 코드와 달리, 두 후보의 주변 오차를 정확히 고정하고 기한 확률과 기대 정지 지연 순위를 반대로 만드는 최소 회귀시험이다. **본 보고서의 자체 코드 예시이며 실행하지 않았다.** 모든 값은 직접 계산한 C03의 합성 데이터다.

~~~python
import numpy as np

def adversarial_kit_fixture(d=1000, t=900):
    assert t <= d
    # Three ready parts (deterministic); two varying missing inputs.
    e_u = np.array([[0, 0], [1, 100], [100, 1]])
    e_v = np.array([[0, 1], [1, 0], [100, 100]])
    assert np.array_equal(np.sort(e_u, axis=0), np.sort(e_v, axis=0))
    out = {}
    for key, e in (("U", e_u), ("V", e_v)):
        a = np.column_stack([d + e, np.full((3, 3), t)])
        # identical baseline forecasts: d for missing parts, t for ready
        eta = np.array([d, d, t, t, t])
        assert np.all(a >= t)
        m = a.max(axis=1)
        out[key] = {
            "p_kit": np.mean(m <= d),
            "independent_p": np.prod(np.mean(a <= d, axis=0)),
            "mean_late_ticks": np.mean(np.maximum(m - d, 0)),
            "mae_ticks": np.mean(np.abs(a - eta)),
            "rmse_ticks": np.sqrt(np.mean((a - eta)**2)),
        }
    assert np.isclose(out["U"]["p_kit"], 1/3)
    assert out["V"]["p_kit"] == 0
    assert np.isclose(out["U"]["independent_p"], 1/9)
    assert np.isclose(out["U"]["independent_p"], out["V"]["independent_p"])
    assert out["U"]["mae_ticks"] == out["V"]["mae_ticks"]
    assert out["U"]["rmse_ticks"] == out["V"]["rmse_ticks"]
    assert out["U"]["mean_late_ticks"] > out["V"]["mean_late_ticks"]
    return out
~~~

### 6.3 상관 강도를 바꾸는 다른 생성 방법: 공통 관측 블록과 섞인 블록

**제안:** 다섯 개 열을 갖는 동일 상태의 실제/합성 잔차 표 E를 먼저 만든다. 행은 독립된 환경 블록의 동시 기록이다. 공동 노출을 유지하는 비율 m/N을 변화시켜 전체 블록 중 m개 행은 그대로 두고 남은 행의 각 열 값만 서로 독립인 순열로 재배치한다. 각 열의 다중집합을 유지하면서 강도를 연속적으로 시험할 수 있다. 하지만 실제 상관계수의 목표값과 m/N의 선형 관계는 일반적으로 보장되지 않으므로 결과값을 측정한다. 구조적 동일 화물/차량 사건 및 동일 트레일러의 물리적 선후행은 반드시 함께 이동시킨다. 물리 실험은 층 B로 별도 수행.

~~~python
def permute_dependence_blocks(E, fraction_kept, seed):
    # Layer A only: same information state, same candidate,
    # one residual vector per independent environment block.
    # Do not use independently permuted columns for structurally
    # identical travel/unload events.
    E = np.asarray(E)
    n, p = E.shape
    assert p == 5 and 0 <= fraction_kept <= 1
    rng = np.random.default_rng(seed)
    idx = rng.permutation(n)
    k = int(np.floor(n * fraction_kept))
    rest = idx[k:]
    out = E.copy()
    for j in range(p):
        out[rest, j] = E[rng.permutation(rest), j]
    assert np.array_equal(np.sort(E, axis=0), np.sort(out, axis=0))
    return out
~~~

유한 표본에서 완전 독립을 보장하는 코드는 아니다. fraction_kept=0이면 경험적 독립 재배열 대조이고, 모집단 독립 생성기는 별도로 둔다. seed별 모든 열의 histogram hash, pairwise Pearson/Spearman, 동시 상위 분위수 초과율과 joint CDF를 기록한다. tail dependence를 시험하려면 특정 임계값 이상의 공동 블록 유지와 나머지 섞기를 분리할 수 있다. 이는 합성 스트레스이며 실제 사고율의 추정으로 발표하지 않는다.

## 7. 확률 제약이 맞더라도 하드 가능성에 실패하는 경우 — 상태 소유자 계약

**제안:** 아래 상태 검사는 확률 모형 이전에 수행하고 정차 완료 직후 다시 수행한다. 현재 엔진에 이미 구현된 하드 제약만 기본 팔에서 보존한다. 미지원 축하중 등 새 모델 추가는 별도 과제이며 이 보고서에서 지원한다고 주장하지 않는다.

| 소유자 | 실패 시험 | 기대 판정 |
|---|---|---|
| 트랙터/운전자 | 지연으로 주행 허용량을 소진, 중간 트랙터 교대 | 실제 남은 운전·휴식 상태에서 합법 행동만 생성. |
| 트레일러 | 같은 차대의 복수 화물, 하역 후 재픽업, 드롭 뒤 새 트랙터 결합 | 적재·부피/질량·슬롯 등 기존 제약, 적재량 보존 재검사. |
| 화물 | 여러 정차에서 일부 픽업/하역, 같은 품목을 두 배치가 요구 | 실제 확보·하역 수량으로 입고 확정; 중복 배분 금지. |
| 정차/도크 | 한 서비스 자원에 동시 접근하는 두 차량 | 자원 capacity와 순서를 엔진에서 계산; 확률 모형이 위반하지 못함. |
| 공장 | 일부 재고가 선행 작지에 소비(C02), 설비가 잠시 가용하다가 중단 | 실제 배치 시작 B와 처음 충족 M를 구별. |

예측상 예정된 투어가 합법적일 가능성이 99%라는 이유로 나머지 1%에서 불법 운행하도록 허용할 수 없다. 기본 팔은 가능한 시나리오마다 기존 합법적 휴식·대기·재계획 규칙을 실행한다. 시나리오의 확률은 서비스 품질 평가이며 법적 규칙의 확률적 완화가 아니다.

트랙터/트레일러/화물/정차 및 다섯 품목의 이 조건들을 함께 검증한 외부 공개 benchmark는 **not found**. 일반적인 VRP 가능성 제약과 확률적 시간창 구별의 근거는 Bomboi et al.(2022), https://link.springer.com/article/10.1007/s10288-021-00476-z ; 해당 엔진의 법적 및 재고 조건은 사용자 제공 내부 브리프(공개 URL not found)다.

## 8. 보류 시드 시험 — 실패를 검출하는 판정 계약

### 8.1 기존 장부·외부 수요 보존

모든 기본 팔에서 초기 물량, 외부 수요와 release/납기, 차량 수, 트랙터·트레일러 제약, 휴식/운전 규칙, 도크 자원, 이벤트 순서, 비용률, horizon과 기존 후보 집합을 가능한 한 동일하게 한다. 점수기 교체 외의 변화는 별도 팔로 표시한다.

$$
J=C_{\rm idle}+C_{\rm late}+C_{\rm truck}+C_{\rm inventory}+C_{\rm other},\quad
C_{\rm late}=\sum_{o:\mathrm{close}_o\le H}r_o q_o(\mathrm{close}_o-D_o)^+.
$$

J와 각 항은 기존 비용 단위. D_o,close_o,H는 tick, q_o 작지 수량, r_o 비용/(수량·tick). 정지비는 기존 엔진에서 발생한 정지 상태의 틱에 부과한다. 공동 확률을 추가 비용항으로 집어넣지 않는다. 연구용 가치 추정:

$$
V(u)=E[J(u_0,\omega)-J(u,\omega)\mid I_t].
$$

양수이면 기존 장부상 절감. 비용 계산 범위 및 continuation 정책은 동결한다. 실행 종료 때 열린 주문의 지각비가 0이라는 내부 브리프의 문제는 그대로 유지하며, overdue open count, overdue quantity-ticks를 추가 진단한다. 이를 고친 장부는 대안 실험에서만 사용한다. 외부 URL **not found**(내부 조건).

OTIF는

$$
\frac{\#\{o:D_o\in[0,H],\ \mathrm{close}_o\le D_o\}}{\#\{o:D_o\in[0,H]\}}.
$$

분모에 납기가 실행 안에 들어오는 모든 작지 포함, 분모 0이면 NA. 단일 키트의 정시 완료율과 다르다. 근거: 내부 브리프 및 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X016/webgpt.md .

### 8.2 같은 조건부 주변분포와 동등한 예산으로 비교할 팔

| 팔 | 추정기/방법 | 반증하려는 주장 |
|---|---|---|
| C0 | 기존 배차, 그대로 | 변경의 실제 가치가 있는가? |
| C1 | 동일 point ETA의 max | 불확실성 추가만으로 의미 있는 순위 변동이 있는가? |
| C2 | 동일 F_i, 조건부 독립 | 가장 강한 단순 기준선을 이기는가? |
| C3 | 전역 공분산, 동일 F_i | 관측 공통 요인과 잔차를 혼동하는가? 진단용. |
| C4 | 조건부 수축 공분산 + 동일 주변 copula | 작은 표본에서도 일관되게 이기는가? |
| C5 | 조건부 경험적 joint 또는 t/혼합 모델 + 동일 주변 | 공분산만으로 충분한가? |
| C6 | 보수 범위(p_L,p_U) + 근접할 때만 추가 표본 | 비용이 큰 공동 계산을 대부분 생략해도 되는가? |
| C7 | 실제 원래 장부로 동일 세계 do/hold 분기 | 확률적 가치가 실현되는가? |
| REF | 선택과 분리된 큰 참조 공동 재생 | 정답 불확실성·선택 편향을 검출하는 평가기. |

C1–C6는 후보 집합/정보/목표/계산 자원을 동일하게 한다. C7은 목적 계산 자체도 바뀔 수 있으므로 C2 대 C4의 의존 효과와 C4 대 C7의 목적 근사 제거 효과를 분리한다. C3은 진단용이므로 악화 시 운영에 사용하지 않는다. C6의 범위는 추가 위험 탈락 규칙을 의미하지 않는다. 서비스 임계값을 실제 의사결정에 강제하려면 별도 실험. 계산 시간 및 실제 정책 지연의 허용값은 기존 프로젝트 계약에서 정하고 X016 전용 값은 **not found**.

### 8.3 예측 평가: ECE만 맞는 모델, 쉬운 상태만 맞는 모델을 배제

고정된 평가 상태 집합을 기록한다. n은 후보-배치-판단 시각의 관측 수이며 같은 시드 내 반복은 상관된 기록이다. 여러 판단 시각이 같은 배치를 대상으로 하면 반복 수와 가중 정책을 동결하고 시드 단위 불확실성을 계산한다.

| 지표 | 정의·단위·분모 | 실패 사례 |
|---|---|---|
| 주변 오차 | MAE=(5N)⁻¹∑_{n,i}|A_{ni}−\hat A_{ni}|, RMSE²=(5N)⁻¹∑e², tick 및 tick². 5개 모두 완전 관측된 N개의 층 A 고정 기록. | 값 다중집합이 같은데 오차가 바뀌면 주입/측정 오류. |
| 키트 결과 | Y_n=1{M_n≤d_n}, 별도 Y^B_n=1{B_n≤d_n}; 실제 동시 충족 및 실제 시작 사건 | 첫 충족을 계속 유지된 재고로 오인(C02). |
| Brier | BS=N⁻¹∑(\hat p_n−Y_n)², 무차원 | 전체 평균이 쉬운 상태에 지배될 수 있으므로 조건별 BS도 제시. |
| log loss | −N⁻¹∑[Y log p+(1−Y)log(1−p)], 무차원 | 0 또는 1의 틀린 확신은 무한대. 수치 clipping을 모든 팔 동일 적용하고 원래 극단 오류도 기록. |
| 조건별 보정 편향 | Bias_g=N_g⁻¹∑_{n∈g}(\hat p_n−Y_n), 확률 단위 | 상태마다 반대 방향의 오차가 합쳐져 전체 편향 0이 됨. |
| 동시 꼬리 | K_n=∑_i1(A_ni>d_n), P(K≥k)의 표본 비율(분모 N; k=1,…,5) | 한 번에 지연되는 품목 수가 틀려도 키트 정시율은 맞을 수 있음. |
| 승인 오류 | #(\hat p≥τ,p_ref<τ)/#(\hat p≥τ), 분모 0은 NA | 기준 확률의 불확실 구간이 τ를 가로지르면 미결로 분리. |
| 거절 오류 | #(\hat p<τ,p_ref≥τ)/#(p_ref≥τ), 분모 0은 NA | 보수 모델이 합법적이고 충분히 신뢰 가능한 후보를 과다 거절. |
| 벡터 예측 | §4.3의 ES, VS 및 분위수별 joint CDF | 의존 점수 하나의 우수성으로 결론 금지. |

Brier/log loss 적정 점수의 근거: Tilmann Gneiting & Adrian E. Raftery(2007), JASA 102(477), 359–378, https://doi.org/10.1198/016214506000001437 . 평가 점수 상충 근거: https://doi.org/10.1175/MWR-D-14-00269.1 ; https://arxiv.org/abs/1910.07325 ; https://doi.org/10.1007/s10479-022-04611-9 . 나머지는 직접 정의한 시험 지표다.

**합성 반례 C05:** 두 상태가 각 1/2이고 실제 사건률 0.2, 0.8이면 상수 예측 0.5는 전체 편향 0(하나의 빈으로 측정한 ECE도 0)이지만 두 상태를 구분하지 못한다. 상수 예측의 기대 BS=0.25이고 상태별 진짜 확률 예측의 기대 BS=0.16이다. 보정만으로 순위 능력을 판단할 수 없으며, 무조건적인 0.5 예측을 충분한 모형이라고 인정하지 않는다(직접 계산).

검열된 A_i가 있으면 MAE에 임의의 H를 대입하거나 그 기록을 전부 삭제한 결과만 제시하지 않는다. d≤H인 기한 사건에는 미도착을 실패로 포함하고 완전 관측 ETA MAE는 그 별도 분모를 명시한다.

### 8.4 고정 시드가 자동으로 분산을 줄여 주지는 않는다

Paul Glasserman & David D. Yao(1992), *Some Guidelines and Guarantees for Common Random Numbers*, Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 ; 저자 기관 https://business.columbia.edu/faculty/research/some-guidelines-and-guarantees-common-random-numbers . 연구는 CRN의 효율 보장에 조건이 필요함을 분석한다.

동일 시드의 차이 Δ_s=J_s(C4)−J_s(C2)에 대하여

$$
\operatorname{Var}(\Delta)=\operatorname{Var}(J_4)+\operatorname{Var}(J_2)-2\operatorname{Cov}(J_4,J_2).
$$

단위 비용². 이는 항등식이며, Cov가 음이면 공통난수 짝이 오히려 분산을 키운다. 초기 시드가 같아도 두 정책의 난수 소비 순서가 달라지면 물리적으로 대응되는 도로 사고나 서비스 충격이 다르게 사용될 수 있다. 이 문제를 가리기 위해 시드만 같게 두는 대신 외생 사건 ID 기준으로 난수 대응을 기록한다. 내생 대기/정차 선택은 정책 결과이므로 억지로 같게 하지 않는다.

검증은 판·날짜·환경 시드 블록별로 train/validation/test를 구분한다. 같은 사고 및 동일 실행의 반복 ETA는 같은 split에 둔다. 테스트 판에서 하이퍼파라미터를 다시 맞추지 않는다. 효과의 신뢰구간은 시드 단위 paired 분석으로 산출하고, 순위 모델에 따라 관측 수가 달라지는 문제는 고정 상태 리플레이로 보완한다. 출처: https://doi.org/10.1111/ecog.02881 ; https://doi.org/10.1287/mnsc.38.6.884 .

### 8.5 희귀 실패를 0건 관측했다고 증명하지 않는다

**확립(직접 이항 계산):** 같은 진짜 실패확률 q에서 독립인 K개 세계를 평가하고 0건 실패를 관찰했을 때, 단측 (1−α) 상한은

$$
q_U=1-\alpha^{1/K}.
$$

예를 들어 α=0.05이면 K=15에서 상한 약 0.181, K=100에서 약 0.0295, K=299에서 약 0.0100이다. q는 무차원이고 K는 독립 세계 수. 이 값들은 고정 K에서 이항 0건 사건 (1−q)^K=α를 풀어 얻은 직접 계산이지, 실제 15쌍이 부족하다는 일반 결론이나 성과 수치가 아니다. 반복된 같은 날의 배치들을 독립 K로 취급하면 이 보장은 사라진다. 또한 상한은 선택한 모형 세계 안에서의 실패확률이지 현실 교통 모형의 정확성 자체를 보장하지 않는다.

적응적으로 표본을 늘리면서 매번 같은 고정 표본 신뢰구간으로 통과 여부를 검사하는 방식은 반복 검사 오류를 관리해야 한다. Steven R. Howard, Aaditya Ramdas, Jon McAuliffe, Jasjeet Sekhon(2021), *Time-uniform, nonparametric, nonasymptotic confidence sequences*, Annals of Statistics 49(2), 1055–1080, https://doi.org/10.1214/20-AOS1991 ; https://arxiv.org/abs/1810.08240 는 시간 균일한 신뢰구간의 이론을 제공한다. TAKT에서는 사전 동결한 K 또는 유효한 sequential confidence sequence를 사용하고, 여러 후보 검사에 대한 오류 예산도 사전 설정한다. 적정 K와 목표 위험 임계값은 아직 **not found**.

### 8.6 행동 순위, 총비용 및 최종 판정

참조 리플레이에서 J^*(u)를 추정하고 합법 후보 안의 u^*=\arg\min_u J^*(u)를 정의한다.

$$
Regret(\hat u)=J^*(\hat u)-J^*(u^*),\qquad
R_{\mathrm{pair}}=\frac{\#\text{참조 순위와 방향 일치 후보쌍}}{\#\text{비교 가능 후보쌍}}.
$$

Regret은 기존 비용 단위, R_pair는 0–1. 참조 불확실성이 너무 커서 순위를 정하지 못한 후보쌍은 따로 집계한다. 참조 평가는 실행 시간과 시나리오 예산 내에서 별도로 확보한다. 실제 전판 비교에서는 기존 비용 전항, OTIF, 법적 위반, 막힌 작지, 미완료 및 도크 대기를 측정하고, 계산 비용이 기존 장부에 없다면 별도 성능 지표로 제시한다.

**반증 가능한 사전 판정표(제안):** δ_cal은 의미 있는 BS 개선 기준(무차원), δ_cost는 의미 있는 장부 개선 기준(비용 또는 상대 %), δ_regret은 비용 기준, 비용·OTIF 비열등 마진은 프로젝트 계약으로 정한다. 해당 수치들은 이번 조사에서 **not found**, 임의 확정하지 않는다.

| 발견 | 판정 |
|---|---|
| E0/N0에서 C4가 C2보다 확률 보정이 열등 | 조건부 상관 추정이 무해하다는 가설 기각. 독립 유지. |
| 공유 환경에서 C4/C5가 C2 대비 BS/log loss 개선이 의미 있게 없음 | 의존 모델의 필요성이 입증되지 않음. 충분한 검정력에서 악화/실질 동등이면 채택 기각. |
| 키트 보정 개선, regret/전체 장부 개선 없음 | 진단용 모델로만 보류, 배차 점수 채택 실패. |
| regret 감소하나 OTIF 또는 기존 법적/blocked 판정 계약 실패 | 제품 정책 채택 실패. |
| 큰 표본 참조 평가에서는 개선하지만 같은 계산 시간에서 나쁜 순위/시간 초과 | 실용성 실패; C6 및 단순 모형 재검토. |
| 일부 판/사고/도크 상태에서만 우세 | 그 정보가 판단 시 관측 가능한지 확인. 조건부 사용만 검토. |
| 양쪽의 신뢰구간이 넓어 실질 개선 및 악화 구별 불가 | 미결. 무효과가 증명됐다고 기록하지 않으며, 개선이 입증됐다고도 하지 않음. |
| 새로운 합법/적재 위반 | 즉시 기각. 확률이 좋다는 이유로 허용하지 않음. |

실제 정책 결과를 실행하지 않았으므로 모든 C팔의 비용, 보정 및 순위 결과는 **not found**. 사용자 기존 판정 계약이 있으면 그 계약이 우선한다. 동일 장부·시드 하에서 여러 후보를 비교하는 방법론의 근거: https://doi.org/10.1287/mnsc.1050.0451 ; https://doi.org/10.1287/mnsc.38.6.884 ; https://doi.org/10.1287/mnsc.2020.3922 .

## 9. 연구의 한계와 반대 증거의 신뢰 수준

| 요청된 증거 | 확인 상태 |
|---|---|
| 상관 고려가 개선되지 않은 stochastic-VRP 수치 | 확인: Bomboi의 절단 제거 무효과, Bakach 일부 반올림 0.00% 개선, 작은 평균 개선. 동일 논문의 결과이며 독립적 replication은 아니다. https://link.springer.com/article/10.1007/s10288-021-00476-z ; https://www.researchgate.net/publication/348598651_Solving_Vehicle_Routing_Problems_with_Stochastic_and_Correlated_Travel_Times_and_Makespan_Objectives |
| 상관/극값 근사 오류 | 확인: Bakach의 표준편차 오류, Park 등의 다봉 현장 관측. https://doi.org/10.1016/j.ejtl.2021.100029 ; https://doi.org/10.3141/2188-09 |
| 예측 검증 방법의 반대 결과 | 확인: ES/VS 비교의 상충 연구. https://doi.org/10.1175/MWR-D-14-00269.1 ; https://arxiv.org/abs/1910.07325 ; https://doi.org/10.1007/s10479-022-04611-9 |
| 세 seed 논문의 독립적 재현 실패·철회·정정 사례 | **not found**. 확인된 모델 한계와 독립 재현 실패를 혼동하지 않는다. |
| 자동차 조립 다섯 품목의 실측 joint ETA, 트랙터/트레일러/화물·도크의 분리된 장기 시계열 | **not found**. 대체 도로 자료는 외삽 실험에만 사용. |
| BMW/Škoda/Toyota/Hyundai 현장의 최적 조건부 공분산/사고 copula | **not found**. |
| TAKT의 held-out 실제 배차 성과, 최적 가중치, 충분 표본 수, CPU 예산 | **not found**. |
| 데이터 및 코드의 직접 실행과 외부 원문 전체 표 재현 | 수행하지 않음. Bomboi 출판사 본문, Bakach 저자 pre-proof HTML, Rostami 출판사 초록과 저자 원고 색인을 확인. 일부 DOI/PDF 접근 실패는 해당 절에 명시. |

조사는 웹 공개 범위의 문헌 검토이고 체계적 문헌고찰이나 메타분석이 아니다. 결과의 출판 편향 크기, 음성 결과 미출판 비율은 **not found**. 반대 사례가 있다고 공분산을 항상 무시하라는 결론도 내리지 않는다. 이번 보고서에서 추가한 합성 수치·코드·실험 ID·분기 규칙은 연구용 설계이며 운영 검증 전에는 채택 결정을 대신하지 않는다.

## 10. 이 시각이 우리 사례에서 바꾸는 것 — 최종 권고와 출처 대응표

| 기존 일반 조사에 대한 변경 | 반대 증거/채택 조건 | 출처 URL |
|---|---|---|
| 공통 도로·교대=공분산이라는 가정 금지 | 관측 가능한 상태를 제거한 잔차만 대상으로, 독립을 강한 기준선으로 유지 | https://doi.org/10.1017/CBO9780511615337.008 ; https://doi.org/10.1111/ecog.02881 |
| 정밀 보정을 기본 적용하지 않음 | 단계 제거·추가 표본을 포함한 동일 시간 ablation; 논문에서 절단 제거의 무효과/속도 개선 확인 | https://link.springer.com/article/10.1007/s10288-021-00476-z |
| 13.76%를 기대 장부 절감률로 인용하지 않음 | 작은 평균 및 0.00% 사례와 근사 평가 오차를 함께 기록 | https://doi.org/10.1016/j.ejtl.2021.100029 ; https://www.researchgate.net/publication/348598651_Solving_Vehicle_Routing_Problems_with_Stochastic_and_Correlated_Travel_Times_and_Makespan_Objectives |
| 평균–분산 목적과 기존 장부 구분 | 분산 최소화나 높은 공동 정시확률로 실제 비용 개선을 대체하지 않음; C03 회귀시험 | https://doi.org/10.1287/opre.2020.2037 ; https://doi.org/10.1287/mnsc.2020.3922 |
| 공분산 수축·혼합 분포 시험 추가 | 데이터 부족/다봉/꼬리에서 독립과 비교, 모멘트 정확성으로 결합 CDF 보증하지 않음 | https://doi.org/10.1016/S0047-259X(03)00096-4 ; https://doi.org/10.3141/2188-09 ; https://doi.org/10.1007/s10107-011-0494-7 |
| 새 공개 도로 자료는 외삽 시험용으로 제한 | 집계·완료 사례 편향·시설 체류 분해·결측 검사; 실제 키트 도착 자료는 not found | https://ops.fhwa.dot.gov/publications/fhwahop21058/chap2.htm ; https://www1.oig.dot.gov/library-item/36237 ; https://open-traffic.epfl.ch/index.php/downloads/ ; https://archive.ics.uci.edu/dataset/339/taxi%2B |
| 보정 하나로 승리 판정 금지 | Brier/log loss/꼬리/ES/VS/실제 순위·장부를 구분, 지표 상충 시 미결 분석 | https://doi.org/10.1175/MWR-D-14-00269.1 ; https://arxiv.org/abs/1910.07325 ; https://doi.org/10.1007/s10479-022-04611-9 |
| 선택과 최종 검증 분리 | 최적화자 저주 및 선택 후 표본 과신을 막기 위해 독립 참조 시나리오, 고정 K 또는 시간 균일 구간 | https://doi.org/10.1287/mnsc.1050.0451 ; https://doi.org/10.1214/20-AOS1991 |
| 같은 시드와 동일 외생 사건의 대응을 검증 | 짝 분산을 실제 보고하며 상태·시간 블록 분리, 정책 내생 대기를 강제로 같게 하지 않음 | https://doi.org/10.1287/mnsc.38.6.884 ; https://doi.org/10.1111/ecog.02881 |
| 정차별 하드 제약, 외부 수요, 장부를 그대로 보존 | 현행 규칙·물량 보존 실패는 즉시 탈락. 장부 수정/확률 탈락 기준은 별도 팔 | https://link.springer.com/article/10.1007/s10288-021-00476-z ; 사용자 제공 내부 브리프(공개 URL not found) |
