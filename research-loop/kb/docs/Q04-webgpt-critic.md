---
id: Q04-webgpt-critic
question_id: Q04
domain: logistics
source: webgpt-critic
title: 짝 비교를 몇 번 돌려야 하나 — 순차 중단 · 공통 난수 · 분산 줄이기
origin: 복귀 선택 실험(v1305) — 15짝으로는 총비용 +3.27% [−2.31, +8.82] 의 방향을 못 가림. 방향을 가리려면 50 – 70짝으로 추정
---
# Q04 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 시뮬레이션 비교의 통계적 보장은 어디에서 무너지는가 — 15짝, 반복 조회, 분산감소, 순위선택 및 비용·정시율의 충돌

조사일: 2026-11-29. 범위: 자동차 인바운드 물류 유한기간 DES의 정책 비교. 이 글은 기존 일반 조사에서 제시한 방법을 다시 소개하는 대신, 그 방법의 반례, 적용 전제, 재현 실패 위험, 잘못된 사용법 및 반대 방향의 근거를 검토하는 비판적 보완 보고서다. 기존 문서 **Q04/webgpt.md**를 GitHub에서 읽고 작성했다. 기존 문헌은 비교에 꼭 필요한 경우에만 재사용했다. 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q04/webgpt.md

**근거의 구분:** [정리] 수학적 결과와 명시적 가정, [실험] 논문에서 보고된 결과, [논쟁] 연구마다 조건과 결론이 다른 부분, [자체 계산] 사용자 제공 수치나 명시한 가상의 분포로 계산한 결과, [제안] 우리 시스템에서 검증할 설계. 논문 수치를 TAKT 실측으로 전용하지 않는다. 공개 논문·공식 초록·저자 원문을 검색하고 열어 확인했으나 일부 출판사 원문은 접근 제한이 있어 초록 수준으로 확인했다. 미확인 수치와 실제 코드 동작은 not found로 명시한다. 내부 입력은 프로젝트 브리프(00-PROJECT-BRIEF.md) 및 사용자 질의이며, 기존 보고서의 내부 수치와 일치하는 범위에서 사용한다.

## 0. 결론 — 가장 위험한 것은 작은 표본이 아니라 잘못된 보장이다

우리의 핵심 위험은 다음과 같다.

| 우려 | 실패의 근거 | 우리 사례에서의 결과 |
|---|---|---|
| 15짝에서 얻은 분산과 효과로 표본수를 확정 | 작은 pilot의 분산 추정 불확실성, 표본수 과소·과대 계획 | 100짝이 충분하다는 단정 불가 |
| 95% 구간을 반복 조회 | 동일 명목 유의수준을 반복하면 전체 오류 증가 | 비용 판정이 처음 유의한 순간에 뒤집힐 수 있음 |
| 언제나 유효한 CS를 과신 | 분포, 범위, 조건부 평균, 정보 집합의 전제가 필요 | 사후 분산 대입·정책 선택·시드 탈락은 보장 밖 |
| OCBA와 KN을 동일한 보장으로 사용 | 고정예산 최적화와 최소 정답선택확률은 다른 목표 | 예산 종료 시 최저 평균 정책이 입증된 승자가 아님 |
| CRN/CUPED/층화를 무조건 적용 | 음의 공분산, 계수 학습 오차, 작은 층, 보정 편향 | 더 많은 실행이 필요하거나 다른 모수를 추정할 수 있음 |
| 비용과 OTIF의 반대 방향을 단일 승패로 결론 | 허용 손실 마진, 지표 정의 및 선택적 보고 | 장부가 미완료 주문을 보상하면 정책 순서 자체가 왜곡 |

근거: Teare et al. (2014), Trials 15:264, https://doi.org/10.1186/1745-6215-15-264 ; Armitage, McPherson & Rowe (1969), JRSS A 132:235–244, https://doi.org/10.2307/2343787 ; Glynn & Whitt (1992), Annals of Applied Probability 2:180–198, https://web.stanford.edu/~glynn/papers/1992/GW92a.html ; Wu & Zhou (2018), Winter Simulation Conference, https://doi.org/10.1109/WSC.2018.8632199 ; Glasserman & Yao (1992), Management Science 38:884–908, https://doi.org/10.1287/mnsc.38.6.884 ; Nelson (1990), Operations Research 38:974–992, https://doi.org/10.1287/opre.38.6.974 ; 내부 장부는 기존 보고서 위 URL.

**판정:** 비용 방향 미확정. 현재 정시율 향상과 비용 증가 점추정은 함께 존재할 수 있으나, 비용 증가가 실제인지 장부의 종료처리 때문인지 검증되지 않았다. 이 시점에 15→100짝을 자동 결정하는 것은 권하지 않는다. 장부·시드·분모·허용손실·최대 계산예산을 먼저 동결하고, 독립 확인 단계에서 조건을 만족할 때만 결론을 내리는 것이 본 보고서의 제안이다.

## 1. 표본수를 늘려도 고쳐지지 않는 오류: 추정 대상과 실험 단위

### 1.1 비용 장부의 종료 절단 반례

[자체 도출, 내부 정의 기반] 종료 틱 H, 주문 j의 납기 d_j, 완료 틱 c_j, 수량 q_j, 지각 단가 r_j(비용 단위/(틱·수량))라 하자. 현 장부의 지각비는 다음과 같이 표현된다. 미완료 주문의 완료시간은 무한대라고 표기한다.

$$
L_{\rm close}(H)=\sum_j q_j r_j(c_j-d_j)_+\,1\{c_j\le H\}.
$$

미완료 주문에 종료 시점까지 이미 발생한 지각을 인식하는 비교 장부는

$$
L_{\rm accrued}(H)=\sum_j q_jr_j(\min(c_j,H)-d_j)_+
=L_{\rm close}(H)+\sum_{j:c_j>H}q_jr_j(H-d_j)_+.
$$

여기서 x_+=max(x,0). 실제 주문이 horizon 전에 release되었고 비용 단가가 상수라는 가정이다. 두 번째 식은 미래 지각을 예측하지 않고 H까지 발생한 지각만 계상한다. 이것이 계약상 올바른 경제비용인지는 별도 승인 사항이며, 이미 정지비에 포함되는 손실과 중복 계상할지도 검토해야 한다.

가상 반례: H=100, d=80, q=10, r=1. A가 95틱에 완료하고 B가 끝까지 미완료이면 현 장부는 A=150, B=0인 반면, 발생주의 장부는 A=150, B=200이다. 양 정책 모두 이 주문의 OTIF는 0이다. A의 완료가 B의 미완료보다 유리하더라도 현 장부는 반대로 평가할 수 있다. 다른 모든 비용이 동일하다는 반례이므로, 표본수·CS·KN의 정확도와 무관하게 순위가 역전된다. 출처: 사용자 제공 장부와 내부 브리프, 기존 Q04 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q04/webgpt.md ; 외부에서 이 정확한 장부 규칙에 대한 검증 사례 및 적정 종말 단가: **not found**.

### 1.2 분모와 정책에 따라 다른 모집단

[자체 도출] 기준 비용 C0, 후보 비용 C1, 고정 외부 정규화 기준 B>0이라고 하자. 비율의 평균과 평균의 비율은 다르다.

$$
\theta_F=E(C_1-C_0)/B,\quad
\theta_R=E(C_1)/E(C_0)-1,\quad
\theta_M=E[(C_1-C_0)/C_0].
$$

가상 두 시드가 동확률이고 비용이 (C0,C1)=(100,110),(1000,950)이라면 개별 상대차는 +10%, -5%, 평균 +2.5%다. 그러나 평균비용 차이는 -20, 평균비용 비율은 -40/1100=-3.64%로 부호가 바뀐다. 이는 통계검정이 아닌 산술적 반례다. 기존 보고서의 비율 추론 근거: NIST Dataplot, Ratio of Means Confidence Interval, https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/ratimean.htm

[제안] 비용 계약이 E(C1)/E(C0)-1<delta_C라면 매 시드에 Z_i=C1_i-(1+delta_C)C0_i를 기록한다. E(C0)>0인 경우 E(Z)<0과 계약이 정확히 동치이므로 무작위 분모에 단순 paired-t 구간을 나누는 우회가 필요 없다. 다만 Z의 분산은 기존 D=C1-C0의 분산과 다를 수 있다. 각 후보 마진별 실제 paired covariance로 계획한다.

OTIF의 예에서도 시드마다 주문수가 다르면 E(on-time 수/납기도래 수)와 E(on-time 수)/E(납기도래 수)가 다르다. 주문수가 0인 시드에서 100%로 간주하거나 제외할지 사전에 명시한다. 정책이 주문 생성·납기 집합을 바꾸면 공통 시드를 쓰더라도 동일한 주문 모집단이라는 보장이 없다. 정책으로 영향을 받지 않는 납기 예정 집합을 먼저 정의한다. 근거는 위 산술과 프로젝트 내부 정의이며, TAKT의 실제 분모 생성 코드 확인: not found.

### 1.3 의사반복과 외부 타당성

[정리/제안] 24,780틱짜리 Leipzig 한 실행 안의 24,780개의 비용 계측치나 같은 도크를 공유하는 주문 수를 독립 표본수로 쓰지 않는다. 실험 단위는 독립 시드의 짝이다. 상관 관측치에 너무 작은 batch를 써서 정규성과 독립성을 확보하지 못하면 coverage가 잘못되는 문제는 Schmeiser(1982), Operations Research 30:556–568, https://doi.org/10.1287/opre.30.3.556 에서 다룬다. 이 논문은 독립 정규 batch에서 10개 미만의 batch 효과가 크고 30개를 넘는 추가 효과는 작다는 결과도 제시하지만, 이를 우리의 30짝 합격선으로 해석해서는 안 된다.

한 판에서 시드를 무한히 추가해도 그 판의 입력 분포에 대한 Monte Carlo 불확실성만 줄어든다. 실제 Leipzig/Regensburg, Škoda, Mikawa, Asan, Spartanburg에 공통으로 유효하다는 보장은 아니다. Wu, Wang & Zhou(온라인 2022, Operations Research 72(2), 2024:781–795), Data-Driven Ranking and Selection Under Input Uncertainty, https://doi.org/10.1287/opre.2022.2375 는 입력분포 추정 불확실성을 따로 처리하는 절차가 필요한 상황을 수치실험으로 검토했다. 판을 확률 표본으로 뽑았는지, 미리 지정한 스트레스 시나리오인지, 판별 보장인지 가중평균 보장인지 구분한다.

## 2. (a) Pilot variance와 paired sample-size의 실패 조건

### 2.1 현 수치의 불일치와 표본수 민감도

[자체 계산] n=15, 평균차 +0.033, 짝차 표준편차 s=0.11, 동일한 고정 분모 B의 비율이라고 가정했다. i.i.d. 정규 차이의 고정 표본 t 구간은

$$
SE=s/\sqrt n,\quad
T=\bar D/(s/\sqrt n),\quad
CI=\bar D\pm t_{1-\alpha/2,n-1}s/\sqrt n.
$$

SE=0.02840, T=1.162, t_0.975,14=2.1448, 95% CI는 [-2.79%,+9.39%]이다. 보고된 [-2.3%,+8.8%]와는 조금 다르다. 역으로 반폭 5.55%를 같은 t 식에 넣으면 s≈10.02%다. 서로 다른 분모, bootstrap, 반올림 또는 표본차이인지 확인되지 않았다. 원시 15짝과 구간 계산법: **not found**. 따라서 이하 11%는 계획의 가정이지 복원된 실측치가 아니다. t 식의 참조: Berkeley, Philip B. Stark, SticiGui, https://www.stat.berkeley.edu/users/stark/SticiGui/Text/zTest.htm ; 내부 보고값은 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q04/webgpt.md .

[정리, 정상성 가정] $(n-1)s^2/\sigma^2\sim\chi^2_{n-1}$ 이므로 15짝 pilot의 95% 분산구간에서 SD는

$$
[s\sqrt{14/\chi^2_{.975,14}},\ s\sqrt{14/\chi^2_{.025,14}}]
=[8.05\%,17.35\%].
$$

상단 SD로 계산하면 대표적인 n의 근사는 2.49배로 증가한다. 이것은 정규성 하의 불확실성 구간이지 알려진 분산 상한이 아니다. Teare, Dimairo, Shephard, Hayman, Whitehead & Walters(2014), Trials 15:264, https://doi.org/10.1186/1745-6215-15-264 에서는 독립 양팔 임상시험 pilot에서 작은 분산 표본의 변동과 과소검정력 문제를 모의실험으로 확인했다. 또한 지나친 분산 팽창 보정 역시 전체 표본을 불필요하게 늘릴 수 있었다. 그 연구가 제시한 임상시험 pilot 규모를 물류 짝수로 옮기는 것은 근거가 없다.

### 2.2 검정력, 정밀도, 경계 통과는 서로 다르다

[정리/계산] 고정 n, 양측 평균차 검정에서 유의수준 alpha, 목표 검정력 1-beta, 실무상 구별할 차이 d>0라 하면 정규근사는

$$
n_z=\left\lceil (z_{1-\alpha/2}+z_{1-\beta})^2s^2/d^2\right\rceil.
$$

정규 짝차의 정확한 검정력 계획은 자유도 n-1, 비중심모수 lambda=d sqrt(n)/sigma인 noncentral-t 확률로 계산한다.

$$
\pi(n,d,\sigma)=P(T_{n-1,\lambda}>t_{1-\alpha/2,n-1})+
P(T_{n-1,\lambda}<-t_{1-\alpha/2,n-1}).
$$

아래는 SciPy t.ppf, nct.sf 및 nct.cdf로 최소 정수 n을 실제 탐색한 값이다. alpha=0.05 및 80/90% power는 비교용 예시이며 결정 기준으로 채택한 값이 아니다. 출처: Chow, Shao & Wang 계열의 noncentral-t 표본설계 원리(기존 Q04에 인용된 자료), https://scholars.duke.edu/publication/690257 ; SciPy 분포 정의 https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.nct.html .

| 구별하려는 효과 d | 80% power 총 짝 | 90% power 총 짝 | 80% power 기준 두 팔 직렬 실행시간(새 표본) |
|---:|---:|---:|---:|
| 2% | 240 | 320 | 7.20시간 |
| 3% | 108 | 144 | 3.24시간 |
| 3.3% | 90 | 119 | 2.70시간 |
| 5% | 40 | 53 | 1.20시간 |

시간은 54초/run × 2 arms × n / 3600. pilot을 별도 확인단계에서 제외하는 보수적인 설계의 비용이다. baseline cache 또는 2팔 병렬처리로 이상적으로 절반까지 줄어들 수 있지만, 실제 오버헤드는 not found. 같은 11% 표준편차 가정의 고정 n 반폭 설계 h=5/3/2/1%는 각각 n=22/55/119/468이다. 이는 추정 반폭 목표의 조건부 계획이며 달성 확률을 보장하는 설계가 아니다.

가장 중요한 반례: 우리가 채택하려는 것은 '0과 다른가'보다 '허용 비용상한 이하인가'일 수 있다. 비용 비열등성 마진 M, 실제 평균차 mu<M에서 필요한 거리는 d=M-mu이다. 일측 검정력은

$$
\pi_{\rm NI}(n)=P(T_{n-1,d\sqrt n/\sigma}>t_{1-\alpha,n-1}).
$$

[자체 계산] 예시로 mu=+3.3%, s=11%, 일측 alpha=0.05, 80% power라고 가정했다. 이는 현재 점추정치를 참값이라고 주장하는 것이 아니라 마진의 위험을 보여주는 감도표다.

| 비용 상한 M (가상 계약) | 상한까지 거리 d | 필요한 새 짝 | 직렬 시간 |
|---:|---:|---:|---:|
| +4% | 0.7%p | 1,529 | 45.87h |
| +5% | 1.7%p | 261 | 7.83h |
| +6% | 2.7%p | 104 | 3.12h |
| +8% | 4.7%p | 36 | 1.08h |
| +10% | 6.7%p | 19 | 0.57h |

비용 상한이 실제 효과와 같으면 높은 power로 상한 미만임을 증명할 수 없다. 실제로 효과가 상한을 넘으면 승인 목표가 틀렸다. 따라서 '약 108짝'은 3% 차이의 양측 검정이지 모든 비열등성 판정에 적용되는 답이 아니다. 위 표는 Z_i 방식의 실제 분산을 모르는 상황에서 고정 분모 짝차의 11%로 근사한 예시다. 출처: 위 noncentral-t 정의 및 기존 Q04, FDA NI 원칙 https://www.fda.gov/media/78504/download .

### 2.3 작은 pilot에서 놓친 희귀 손실: 정규성 검정으로는 해결되지 않는다

[자체 반례] D가 확률 .99로 -1 비용 단위, .01로 +200 비용 단위인 경우 실제 평균은 +1.01(후보 비용 악화)이다. 그러나 15짝에서 희귀 손실을 전혀 못 볼 확률은 .99^15=86.01%이고, 100짝에서도 36.60%이다. 대부분의 작은 실험에서는 반대로 개선처럼 보인다. 이 분포는 반례이며 우리 비용의 희귀확률과 손실 규모를 주장하는 것이 아니다. 정확히 동일한 값만 나타나는 경우 s=0이므로 naive 반폭 중단 또는 분산 기반 후보 제거는 특히 위험하다.

[정리] Bahadur & Savage(1956), The Nonexistence of Certain Statistical Procedures in Nonparametric Problems, Annals of Mathematical Statistics 27:1115–1122, https://www.jstor.org/stable/2237199 는 지나치게 넓은 분포 클래스에서 평균에 대한 비자명한 분포자유 검정이 불가능한 문제를 다뤘다. Romano(2004), On Non-parametric Testing, the Uniform Behaviour of the t-test, and Related Problems, Scandinavian Journal of Statistics, https://doi.org/10.1111/j.1467-9469.2004.00407.x 는 평균검정과 t 검정의 균일성을 재검토한다. 유한 분산이 존재한다는 사실만으로 모든 가능한 비용분포에서 15짝 t 구간이나 아무 CS의 coverage를 확정할 수 없다는 점이 중요하다.

[제안] pilot에서 min/max/중앙값·상위 손실 시드·비용 항목별 분포를 확인하고, 엔진에서 실제 가능한 주문수/수량/단가/처리 제한으로 검증 가능한 cost bound를 산출한다. '관찰 최대값'을 전체 분포의 상한으로 사용하지 않는다. 희귀 사건을 별도로 생성한 스트레스판은 발견·진단을 위한 자료이고, 본래 확률의 추정에는 가중치 또는 설계에 따른 보정이 필요하다. 우리 꼬리 발생확률, 분산 상한, 최대 주문수: **not found**.

## 3. (b) 순차추론의 실패: 조회는 자유롭지만 가정 변경은 자유롭지 않다

### 3.1 정규 데이터에서도 naive peeking은 실패한다

[정리] Armitage, McPherson & Rowe(1969), Repeated Significance Tests on Accumulating Data, JRSS A 132:235–244, https://doi.org/10.2307/2343787 은 누적 데이터에서 고정 유의수준 검정을 반복할 때 전체 귀무가설 오류율이 커지는 문제를 분석했다.

[자체 모의실험, 실제 물류 결과 아님] 원래 분포가 정확히 정규이고 평균 0, 분산 1인 가장 유리한 조건에서조차 아래와 같다. 100,000번 독립 가상 실험을 만들고 각각 최대 100관측을 생성하여 n=15,20,30,40,50,60,70,80,90,100에서 양측 t 검정을 한다. 한 번이라도 기각하면 거짓 양성이다.

| 규칙 | 가상 실험의 거짓 양성 비율 |
|---|---:|
| n=15 한 번만 조회 | 5.001% |
| n=100 한 번만 조회 | 5.012% |
| 10회 조회, 매번 alpha=.05, 처음 기각하면 중단 | 18.990% |
| 같은 10회, 매번 alpha=.005 (Bonferroni) | 2.627% |

비교용 결과의 Monte Carlo 표준오차는 18.99% 값에서 약 0.124%p이다. 누적 관측이 겹치므로 독립검정 가정의 1-(.95)^10을 실제 오류율이라고 써서는 안 된다. 재현 코드(실행 완료, Python NumPy/SciPy; 논문 데이터가 아님):

~~~python
import numpy as np
from scipy.stats import t
rng = np.random.default_rng(20261129)
R = 100000
x = rng.standard_normal((R,100))
n = np.array([15,20,30,40,50,60,70,80,90,100])
a = x.cumsum(1)[:, n-1]
b = (x*x).cumsum(1)[:, n-1]
stat = (a/n) / np.sqrt((b-a*a/n)/(n-1)/n)
hits = np.abs(stat) > t.ppf(.975,n-1)
print(hits.mean(0), hits.any(1).mean())
print((np.abs(stat)>t.ppf(1-.05/(2*len(n)),n-1)).any(1).mean())
~~~

이 수치가 우리의 실제 제1종 오류율인 것은 아니다. 방법의 실패가 분포가 나빠서만 발생하는 것이 아님을 보여준다. 분포·검정 배경 출처: Armitage et al. 위 DOI, t 분포 https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.t.html .

### 3.2 Group-sequential: 유효한 설계와 사후 경계 변경은 다르다

[정리] 정규 근사와 canonical independent-increments 구조에서 누적 정보 I_j, 정보분율 t_j=I_j/I_max인 Z_j의 공분산은 Cov(Z_i,Z_j)=sqrt(t_i/t_j), i<=j이다. 경계 b_j는 예를 들어

$$
P_0(\exists j\le J: |Z_j|\ge b_j)\le\alpha
$$

를 만족해야 한다. O'Brien–Fleming 형태의 양측 spending 함수 예시는

$$
A(t)=2[1-\Phi(z_{1-\alpha/2}/\sqrt t)].
$$

이는 각 조회의 명목 p값이 아니라 누적 소비 오류를 정의한다. 정확한 경계는 해당 joint crossing 확률로 계산한다. 기존 Q04에서 이미 소개한 Pocock(1977), Biometrika 64:191–199, https://doi.org/10.1093/biomet/64.2.191 ; O'Brien & Fleming(1979), Biometrics 35:549–556, https://pubmed.ncbi.nlm.nih.gov/497341/ ; Lan & DeMets(1983), Biometrika 70:659–663, https://doi.org/10.1093/biomet/70.3.659 가 표준 참고문헌이다.

실패 조건은 (i) 기존 15짝의 결과를 본 뒤 유리한 방향의 가설이나 마진을 선택하고 사전 설계처럼 취급, (ii) 비용 큰 시드가 느리게 실행되어 도착 순서로 판단, (iii) 중간에 장부·정책·입력분포 변경, (iv) 모분산 불명인 소표본에 canonical Z 경계를 검증 없이 그대로 적용하는 경우다. 정보량을 n이나 실행시간으로 단순 치환하는 것도 분산이 바뀌면 문제가 된다. 실제 우리 DES에 맞춘 group-sequential 보정 계수: not found. 보수적 대안은 미리 정한 독립 시드 순서에 따라 완결 짝만 모아 유효한 고정 표본 검정과 사전 오류 배분을 사용하는 것이다.

### 3.3 중단 후 효과 크기: 올바른 p값도 편향 없는 점추정치를 보장하지 않는다

[실험/논쟁] Liu & Garrison(2022), Overestimation of benefit when clinical trials stop early: a simulation study, 공개 논문 https://pmc.ncbi.nlm.nih.gov/articles/PMC9446780/ 는 가상의 임상시험 100만 건에서 조기 이득 중단을 검토했다. 설정한 전형적 작은 시험에서 관측 상대위험감소가 참값을 중앙값 기준 절대 14.9%p 과대평가했고, 완료까지 실행한 경우 5.3%p, 큰 SPRINT 유사 설계에서는 2.3%p였다. 이 크기는 임상 모형에 대한 것이지 물류 비용 편향의 추정값이 아니다.

반대 방향의 근거도 있다. Quantifying over-estimation in early-stopped clinical trials and the “freezing effect” on subsequent research(2016), 공개 논문 https://pmc.ncbi.nlm.nih.gov/articles/PMC5133138/ 는 적절한 group-sequential 설계와 다양한 참 효과를 평균한 경우 전체 편향이 크지 않을 수 있다고 결론내렸다. 중요한 구분은 모든 실험에 대해 평균을 내는 것과 유리하게 일찍 멈춘 실험만 보고하는 조건부 평균이 다르다는 점이다. 2013년 Statistics in Medicine의 meta-analysis 연구 https://pubmed.ncbi.nlm.nih.gov/23824994/ 역시 조기 중단 시험을 일괄 배제할 경우 반대 방향의 추정 편향이 생길 수 있다고 보고했다. 따라서 조기 중단은 전면 금지할 대상이 아니라, 설계와 모든 시도 공개 및 중단시점 추정 보정을 요구하는 대상이다.

[제안] 조기 승인 때의 점추정 절감액을 그대로 예산 절감액으로 확정하지 않는다. 중단 전후의 confidence sequence와 최초 계획, 모든 중단 사유를 남긴다. 순차적으로 발견한 최종 후보는 새 시드 확인단계에서 효과 크기를 재추정한다. TAKT에서의 중단 조건부 비용 추정 편향 실측: not found.

### 3.4 Confidence sequence의 실패: 시간균일과 분포균일은 다른 보장

[정리] CS의 핵심 정의는

$$
P(\forall n\ge1:\mu\in C_n)\ge1-\alpha.
$$

그러나 이는 조건을 만족하는 모형에서만 적용된다. Howard, Ramdas, McAuliffe & Sekhon(2021), Annals of Statistics 49:1055–1080, https://doi.org/10.1214/20-AOS1991 ; Waudby-Smith & Ramdas(2024), JRSS B 86:1–27, https://doi.org/10.1093/jrsssb/qkad009 는 비점근적 보장의 전제와 방법을 제시한다. 기존 보고서가 다룬 문헌이므로 여기서는 실패를 명시한다.

- bounded betting CS: X_i in [0,1]와 적절한 조건부 평균 가정이 필요하다. 실제 값이 범위를 넘어설 때 클리핑하면 잘못된 알고리즘이거나 다른 모수 E(clip(X))를 추정하게 된다. horizon이 유한하다고 자동으로 비용이 유용한 상한을 갖는 것은 아니다.
- Catoni-style CS: 분산이 유한하다는 것과 검증된 분산 상한을 알고 있다는 것은 다르다. Hongjian Wang & Aaditya Ramdas(2023), Stochastic Processes and their Applications 163:168–202, https://doi.org/10.1016/j.spa.2023.05.007 의 알려진 분산 상한 가정을 단순 pilot s²로 대체하지 않는다.
- Gaussian anytime-t: 분산을 모르는 정규 평균의 문제를 해결하는 방법이 있다. Wang & Ramdas(2025), Sequential Analysis 44:56–110, https://doi.org/10.1080/07474946.2024.2428245 ; 저자 원문 https://arxiv.org/abs/2310.03722 . 다만 정규성·filtration 조건은 여전히 필요하다. 축소된 scale-invariant filtration에서만 유효한 martingale을 임의의 추가 원시 데이터까지 보는 정책 선택과 혼용하지 않는다.
- Asymptotic CS: Waudby-Smith, Arbour, Sinha, Kennedy & Ramdas(2024), Time-uniform central limit theory and asymptotic confidence sequences, Annals of Statistics 52:2613–2640, https://doi.org/10.1214/24-AOS2408 은 점근적 time-uniform 도구를 제시한다. 이는 n=15부터 정확한 비점근 95% 보장을 자동으로 의미하지 않는다.

[정리] 유한기간 시뮬레이션에서 폭 기준의 순차 중단 또한 예외가 아니다. Glynn & Whitt(1992), Annals of Applied Probability 2:180–198, https://web.stanford.edu/~glynn/papers/1992/GW92a.html 는 고정 폭/부피 순차 규칙의 점근적 타당성을 위해 함수형 CLT와 scaling/variance estimator의 강일치성이 필요함을 보였다. 목표 폭이 0으로 수렴하는 극한에서의 결과이지 임의의 15짝에서 바로 보장되는 coverage가 아니다. Law & Kelton(1982), Management Science 28:550–562, https://doi.org/10.1287/mnsc.28.5.550 는 정상상태 모형에 대해 여러 순차 절차의 실제 coverage 성능을 비교했다. 정상상태 결과를 우리의 종료형 시뮬레이션에 곧바로 이식하지 않는다.

### 3.5 mSPRT의 구체적인 오용 반례

[정리/자체 도출] i.i.d. N(mu,sigma²)이고 sigma²를 실제 알고 있는 단순 귀무 mu=mu0에서 S_n=sum_i(D_i-mu0), 대립 평균변화 theta~N(0,tau²)를 사용하면 mixture likelihood ratio는

$$
E_n(\mu_0)=\sqrt{\frac{\sigma^2}{\sigma^2+n\tau^2}}\,
\exp\left(\frac{\tau^2 S_n^2}{2\sigma^2(\sigma^2+n\tau^2)}\right).
$$

이는 정규 likelihood ratio를 정규 대립분포에 대해 적분한 결과다. 그 모형의 귀무가설에서 비음수 martingale이면 Ville 부등식으로 P(sup_n E_n>=1/alpha)<=alpha. 원리의 출처: Johari, Koomen, Pekelis & Walsh(Operations Research 70(3), 2022:1806–1821), https://doi.org/10.1287/opre.2021.2135 ; Wang & Ramdas의 unknown-variance 논문 위 URL.

분산을 s²=0.11²로 대체하고 정규 모델을 확정했다고 주장하거나, 관찰한 +3.3%를 보고 tau 및 양측/일측 방향을 선택하거나, 여러 mixture 중 가장 큰 E를 고르면 원래 정리가 적용되지 않는다. 예를 들어 상수 추정분산이 실제보다 작으면 likelihood exponent가 부풀 수 있다. 여러 e-process에 대해 사전 고정한 가중합은 적절한 동일 귀무에서 보존 성질을 갖지만, 사후 최대값은 일반적으로 그러하지 않다. '1/alpha=20'이라는 경계만 붙인다고 오류율 5%가 되는 것이 아니다.

[제안] 15짝은 이미 결과를 보았으므로 **새 확인용 시드**를 사용하는 것이 가장 단순하다. 기존 15짝에서 정책·마진·CS 방식을 선택하고 그 자료를 새 절차에 다시 넣지 않는다. 기존 15짝을 정당하게 포함하려면 처음부터 유효했던 사전 경계·추론·정보 집합 또는 정식 adaptive combination 설계가 있어야 한다. 이에 대한 기존 로그: not found.

### 3.6 간단하고 감사 가능한 대체 규칙

[정리/자체 도출] 증명된 범위 D_i∈[a,b], 독립 시드 또는 고정 조건부 평균을 가진 과정이라면 Hoeffding을 각 시점에 적용하고 오류를 합산할 수 있다. 예시로 alpha_n=alpha/[n(n+1)]라 두면 sum_n alpha_n=alpha이고,

$$
C_n=\bar D_n\pm(b-a)\sqrt{\frac{\log(2n(n+1)/\alpha)}{2n}}
$$

은 양측 union-bound CS다. Hoeffding(1963), Probability inequalities for sums of bounded random variables, Journal of the American Statistical Association 58:13–30, https://doi.org/10.1080/01621459.1963.10500830 ; 시간균일 원리 Howard et al. 위 DOI. 이 구성은 보수적이고 범위가 넓으면 사실상 쓸모없다. empirical-Bernstein/betting과 비교하여 비용 대비 좁은 구간이 실제로 얻어지는지 검증한다. 절대적 우위를 주장하지 않는다.

정규 짝차 가정을 받아들일 때는 유효한 고정 표본 t 구간들을 미리 정한 조회 j의 alpha_j로 보정해 C_j=bar D_j ± t_(1-alpha_j/2,n_j-1)s_j/sqrt(n_j)로 만들 수 있다. 이는 조회 간 독립성을 요구하지 않는 union bound이나, 각 조회 t의 정규·독립 가정은 요구한다. 위 자체 실험의 보수적 결과처럼 power 손실도 생긴다. 마진 없는 종료를 약속하는 알고리즘은 아니다.

## 4. (c) 정책이 3개 이상: KN, OCBA, 선택 후 검정의 함정

### 4.1 KN의 IZ 보장을 잘못 읽는 경우

[정리] 최소화 문제에서 k개의 평균 mu_i, 최선 b와 차선 사이 gap g=mu_(2)-mu_(1), 실무 구별 마진 delta>0라 하자. 고전 IZ 보장은 지정한 모형에서

$$
\inf_{\mu:g\ge\delta}P(\widehat b=b)\ge1-\alpha
$$

형태이다. g<delta이면 최고 하나를 반드시 맞힐 보장이라고 해석할 수 없다. 근소한 최선 대신 허용 범위 내 정책을 골라도 좋다는 probability of good selection(PGS) 계약은 별도로 검토해야 한다.

Kim & Nelson(2001), A Fully Sequential Procedure for Indifference-Zone Selection in Simulation, ACM TOMACS 11:251–273, https://users.iems.northwestern.edu/~nelsonb/Publications/KimNelsonKN.pdf 는 정규 출력을 전제로 CRN 및 이분산을 허용하는 절차다. 최소화 방향으로 전환하면 초기 n0 짝으로 차이분산

$$
s_{ij}^2=\frac{1}{n_0-1}\sum_{r=1}^{n_0}[(Y_{ir}-Y_{jr})-(\bar Y_i-\bar Y_j)]^2
$$

을 추정하고, 대표적인 KN(c=1) continuation width를

$$
W_{ij}(r)=\max\left\{0,\frac{\delta}{2r}
\left(\frac{h^2s_{ij}^2}{\delta^2}-r\right)\right\}
$$

로 구성하여 bar Y_i > bar Y_j+W_ij이면 i를 제거하는 식이다. h²=2 eta(n0-1), eta=0.5{[2alpha/(k-1)]^(-2/(n0-1))-1}인 표준 c=1 구성. 실제 구현은 원 논문의 전체 초기 종료 및 screening 조건을 그대로 따라야 한다. 위 식만 떼어내는 구현은 논문의 보장을 상속하지 않는다.

[반례] 모든 후보가 동시에 동일한 두 판에만 유리하도록 튜닝되고 별도 검증판이 없다면 KN은 그 입력분포에 관한 통계적 문제만 해결한다. 잘못된 목적함수/모형을 선택했어도 참 평균에 대해 올바른 순위를 고를 수 있다. g가 매우 작으면 최고 하나를 찾기 위한 예산이 커질 수 있다. 15짝에서 분산을 0으로 우연히 관측한 희귀 손실 정책(§2.3)을 정규성 없이 screening하면 위험하다.

Lee & Nelson(2016), General-purpose ranking and selection for computer simulation, IIE Transactions 48:555–564, https://ideas.repec.org/a/taf/uiiexx/v48y2016i6p555-564.html 은 다양한 분포·성능측도에서 bootstrap 기반으로 R&S를 확장하고 점근 PCS 및 유한표본 실험을 다뤘다. 이것 역시 임의의 비정규 15짝에 대한 정확한 PCS 보장으로 읽으면 안 된다. 우리 물류 엔진의 실제 KN coverage/PCS 재현: not found.

### 4.2 OCBA 자체의 반례는 정규 독립표본에서도 존재한다

[정리] 표준 OCBA는 고정 예산 T=sum n_i 아래 P(correct selection)를 높이는 근사 배분 문제로, 독립 정규의 대표적 해는

$$
\frac{n_i}{n_j}\approx
\frac{\sigma_i^2/(\mu_i-\mu_b)^2}{\sigma_j^2/(\mu_j-\mu_b)^2},
\quad i,j\ne b,
$$
$$
n_b\approx\sigma_b\sqrt{\sum_{i\ne b} n_i^2/\sigma_i^2}.
$$

실제 구현은 모수를 표본 평균·표본분산으로 대체한다. Chen, Lin, Yücesan & Chick(2000), Discrete Event Dynamic Systems 10:251–270, https://seor.vse.gmu.edu/~cchen9/ocba.html (기존 Q04의 원리 참조). gap이 거의 0이거나 추정 순위가 달라질 때 배분이 급격히 바뀌고, CRN으로 공분산이 생기면 독립 팔 전제의 근사식과 실제 최적 배분은 다를 수 있다.

**직접적인 반대 연구:** Di Wu & Enlu Zhou(2018), Provably Improving the Optimal Computing Budget Allocation Algorithm, Winter Simulation Conference, pp.1921–1932, https://doi.org/10.1109/WSC.2018.8632199 ; 확장 저자 프리프린트 Analyzing and Provably Improving Fixed Budget Ranking and Selection Algorithms, https://arxiv.org/abs/1811.12183 . 저자들은 독립 정규 표본이라는 유리한 조건에서도, 총예산과 무관하게 일정한 초기 표본수를 두는 고전 OCBA 계열의 오선택확률(PFS)이 지수보다 느리게(일부 경우 다항 속도) 감소할 수 있음을 보였다. 초기 배분·추정 오류 때문에 이후 잘못된 예산 집중이 지속될 수 있다. 수정 알고리즘과 수치실험도 제시했다. 이는 'OCBA 근사 배분의 점근 성질'과 '실제로 그 배분을 추정하며 반복하는 알고리즘의 성질'이 다르다는 반례다. 정확한 TAKT의 오류율: not found.

Glynn & Juneja(2004), A Large Deviations Perspective on Ordinal Optimization, Winter Simulation Conference, 저자 원문 https://web.stanford.edu/~glynn/papers/2004/GJuneja04.pdf 은 Gaussian 근사 대신 일반 분포의 large-deviation rate를 이용하고, 분포 모수를 표본으로 추정할 때 성능저하 가능성을 논의한다. 이 연구도 독립 표본과 적용 가능한 rate function 등 전제가 있다. 꼬리 모형을 추정할 자료가 희박하면 이를 직접 구현할 근거가 부족하다.

[제안] 3개 이상은 '후보 탐색'과 '운영 채택 확인'을 분리한다. OCBA는 탐색 예산 분배 옵션으로만 사용하고 고정 예산 만료 후 후보 우승을 검증하지 않는다. KN은 목적함수와 IZ, 정규성 및 짝 공분산 전제가 검증됐을 때만 사용한다. 다목적 제약이 있는 정책을 총비용 하나로 제거하지 않는다. 후보별 추가 짝 수, 공유 시드 행렬, 미완료 팔, 제거 사유를 모두 기록한다.

### 4.3 여러 후보를 시도한 뒤 하나만 발표하는 최적화의 저주

[정리/자체 반례] 비용 추정이 개별적으로 unbiased이고 모든 정책의 실제 비용이 같더라도 E[min_i hat mu_i] <= min_i E[hat mu_i]이다. 최소 추정값의 선택은 낙관적 비용을 만들 수 있다. James E. Smith & Robert L. Winkler(2006), The Optimizer's Curse, Management Science 52:311–322, https://doi.org/10.1287/mnsc.1050.0451 은 대안 선택에 따른 기대 실망을 분석했다. Justin Boesel, Barry L. Nelson & Seong-Hee Kim(2003), Using Ranking and Selection to “Clean Up” after Simulation Optimization, Operations Research 51:814–825, https://doi.org/10.1287/opre.51.5.814.16751 은 탐색 이후 통계적 정리 단계를 제시했다.

정책을 고칠 때마다 같은 평가 시드를 읽고 점수를 최대화하면 개발이 평가 세트를 학습하게 된다. fresh held-out seeds는 15짝의 탐색 결과를 없애는 것이 아니라 확인의 독립성을 확보하는 것이다. 같은 판 전체에 일반화하려면 입력분포 검증도 필요하다(§1.3).

## 5. (d) CRN 이후의 분산감소: 효과가 음수가 되는 정확한 조건

### 5.1 같은 시드는 같은 사건을 뜻하지 않는다

[정리] 짝차 분산은 Var(D)=sigma1²+sigma0²-2 Cov(C1,C0). 동일 비용 분산이라면 독립 팔 대비 비율은 1-rho이다. rho<0이면 CRN이 오히려 분산을 증가시킨다. 예: rho=-.5라면 50% 증가. rho=.5이면 50% 감소. 이 값은 수학적 예이며 현 시스템 측정치가 아니다.

Glasserman & Yao(1992), Some Guidelines and Guarantees for Common Random Numbers, Management Science 38:884–908, https://doi.org/10.1287/mnsc.38.6.884 는 CRN의 유리함이 보장되는 모델의 범위가 제한적이며 사건시간의 단조·연속 조건이 중요함을 보였다. L'Ecuyer, Simard, Chen & Kelton(2002), Operations Research 50:1073–1075, https://doi.org/10.1287/opre.50.6.1073.358 은 독립 replication과 동기화를 위한 RNG stream/substream을 제안했다.

[자체 반례] 순서 의존 RNG가 하나라면 후보 A가 공장 P1 배차에서 3개의 난수를 소비한 후 P2 주문을 만들고 B가 다른 경로로 4개를 소비하면 이후 P2 수요에 대응하는 uniform index가 달라질 수 있다. 이는 실제 코드 관측이 아니라 가능한 실패 양상이다. 정책이 RNG 사용 순서를 바꾸더라도 각 팔의 주변분포가 올바르면 paired 차이는 여전히 unbiased일 수 있으나, 의미 있는 동기화와 양의 공분산을 잃을 수 있다. 잘못된 seed reuse로 팔의 주변분포까지 바꾸면 편향도 생길 수 있다.

[제안] 수요/납기·서비스시간·외생 충격은 별도 stream 또는 논리적 사건키로 매핑하고, 팔마다 주문집합 해시/외생 사건 해시/서브스트림 사용 기록을 비교한다. 정책 종속 사건은 무조건 공통화하지 말고 주변분포 유지 여부를 먼저 시험한다. 서로 다른 seed label이 독립 RNG stream임을 확인한다. 실측 rho, 실제 stream 구성: not found.

### 5.2 Antithetic과 CRN을 합치면 더 좋아진다는 오해

[정리] 균등벡터 U를 쓴 짝차 D(U)와 antithetic D(1-U)의 평균 A=[D(U)+D(1-U)]/2. 둘의 주변분포와 분산 sigma_D²가 같고 상관 rho_a라면

$$
Var(A)=\sigma_D^2(1+\rho_a)/2.
$$

두 독립 CRN 짝을 평균하는 경우 대비 분산비는 1+rho_a. 동일한 4팔 실행 비용 기준으로 비교해야 한다. rho_a>0이면 악화한다. 가상 반례 D(U)=(U-.5)^2는 D(U)=D(1-U)로 완전히 같아 rho_a=1이다. 이 경우 두 독립 짝을 대신할 때 분산이 2배, 즉 감소율 -100%다. 반대로 D(U)=U-.5이면 rho_a=-1이며 평균의 분산은 0이다. 단조적 경우의 장점을 부정하지 않고, 비단조적 비용차에서 보장이 사라지는 이유를 보여준다.

Kleijnen(1975), Antithetic Variates, Common Random Numbers and Optimal Computer Time Allocation in Simulation, Management Science 21:1176–1185, https://doi.org/10.1287/mnsc.21.10.1176 는 단순 시스템의 해석과 queueing 수치실험으로 antithetic만, CRN만, 결합 중 항상 최고인 선택이 없음을 보여준다. 결합 시 불리한 상관이 발생할 수 있다.

반대 방향의 실증도 있다. Ajay K. Rathi & Mohan M. Venigalla(1992), Variance Reduction Applied to Urban Network Traffic Simulation, Transportation Research Record 1365:133–146, TRB 공식 색인 https://trid.trb.org/View/371414 는 TRAF-NETSIM에서 10/20/30 replication으로 CRN 및 antithetic을 비교했다. 24개 비교의 평균 분산감소는 65%였고 CRN이 antithetic보다 효과적이었다. CRN 12개 비교에서 모두 50% 초과, 6개에서 80% 이상 감소했다. 이는 교통모형의 성공 근거이지 TAKT의 dispatch 차이 분산에 대한 직접 근거가 아니다. antithetic 단독의 구체적 비교별 감소율은 접근한 공식 초록에서는 not found.

[제안] antithetic 1세트를 두 짝이 아니라 **1개 독립 cluster(4팔)**로 취급하고, 동일한 wall-clock/core-second 기준으로 무보정 CRN과 비교한다. 도크 병목과 정지 비용은 비단조 변화 가능성이 있으므로 상관을 실제로 확인하기 전에는 채택하지 않는다.

### 5.3 Control variate의 잘못된 계수, 중심화와 사후 변수

[정리/자체 도출] X의 평균 mu_X를 알고, 평가 표본과 독립적으로 고정한 beta로

$$
D^*=D-\beta(X-\mu_X)
$$

라 하면 unbiased이다. Var(D*)=Var(D)+beta² Var(X)-2beta Cov(D,X). 최적 beta*=Cov(D,X)/Var(X)일 때

$$
Var(D^*)=Var(D)(1-\rho_{DX}^2)
+Var(X)(\beta-\beta^*)^2 .
$$

따라서 훈련 오차가 크면 개선이 역전된다. 예: sigma_D=sigma_X=1, rho=.2, beta*=.2인데 beta_hat=1이면 Var(D*)=1+1-.4=1.6, 60% 증가. 15짝에서 많은 후보 공변량을 비교하고 가장 유리한 R²를 고르면 같은 pilot 성능을 독립 평가 성능으로 취급할 수 없다.

[실험/방법론] Nelson(1990), Control Variate Remedies, Operations Research 38:974–992, https://doi.org/10.1287/opre.38.6.974 는 joint normality 등의 전제가 깨질 때 unbiasedness 등 바람직한 성질을 잃을 수 있으며 splitting, jackknifing 같은 대응을 검토한다. Freedman의 regression critique를 재검토한 Winston Lin(2013), Annals of Applied Statistics 7:295–318, https://doi.org/10.1214/12-AOAS583 은 일반적 OLS 조정이 정밀도를 떨어뜨리거나 소표본 편향, 잘못된 SE를 낳을 수 있다는 비판과, 충분히 큰 표본에서 treatment interaction 및 robust SE가 이를 개선하는 조건을 구분한다. Lin의 무작위 배정 설계 결론을 우리의 paired regression에 그대로 대입하는 것은 아니다.

[자체 도출] 중심 mu_X를 평가와 동일 표본의 bar X로 바꿔서 단순히 평균을 내면

$$
n^{-1}\sum_i[D_i-\widehat\beta(X_i-\bar X)]=\bar D.
$$

잔차 분산이 작아 보여도 점추정은 동일하다. 그 잔차 SD만으로 원 평균의 SE를 계산하면 중심화 오차를 누락할 수 있다. 독립 대규모 m개의 X 표본으로 mu_X를 추정하고 beta를 독립 훈련에서 동결한 경우, 독립성 가정에서

$$
Var(\widehat\mu^*)=Var(D-\beta X)/n+
\beta^2 Var(X)/m.
$$

두 번째 항을 무시하면 안 된다. mean을 모르는 수요 변수를 처리할 때 특히 중요하다. 분산 감소가 적더라도 중심 추정 비용이 적어야 효율적이다.

실무 후보는 정책 실행 전에 생성되는 주문수, 수량, exogenous 공급·이동 충격이다. 완료수, 소비수량, line-stop 시간 등 정책의 결과는 외생 X와 다르다. 고정 평균이라는 근거가 없다면 조정으로 비용 효과의 일부를 제거할 수 있다. 단, 정책의 결과라는 이유만으로 모든 수학적 control variate가 불가능한 것은 아니고, 해당 control의 기댓값을 정확하게 알고 보정 대상의 추정량 성질을 증명할 수 있다면 가능하다.

### 5.4 CUPED의 50%는 제품 보증이 아니다

[실험] Deng, Xu, Kohavi & Walker(2013), Improving the Sensitivity of Online Controlled Experiments by Utilizing Pre-Experiment Data, WSDM, https://ai.stanford.edu/~ronnyk/2013-02CUPEDImprovingSensitivityOfControlledExperiments.pdf 는 Bing 온라인 실험에서 약 50%의 분산감소를 보고했다. 이미 일반 보고서에서 언급했으므로 본 글은 전용을 반대한다. 한 팔의 비용과 강한 상관이 있는 수요가 짝차 D와도 강한 상관을 갖는다는 보장은 없다. 예컨대 C0=X+e0, C1=X+e1이면 CRN이 공통 X를 이미 제거해 D=e1-e0가 되므로 X와 독립인 잔차에서는 CUPED의 이상적 이득은 0이다. 원시 팔에서의 높은 R²만 근거로 채택하지 않는다.

[제안] pilot에서 사전 후보군을 제한하고 beta를 동결한다. 새 확인 표본의 raw D와 adjusted D*를 동시에 보관하고, 예측 계수·중심값의 근거와 평가용 SE, 순차 보장이 성립하는 범위를 별도 기록한다. 같은 15짝에서 회귀/변수/층화/CUPED 중 가장 작은 분산만 선택해 보고하지 않는다. ordinary cross-fitting을 한 뒤 시점마다 계산을 다시 했다고 자동으로 anytime-valid인 것도 아니다. 목표가 sequential이면 평가 전에 fixed coefficient와 bounded range 또는 predictable adjustment를 증명한다. 직접적인 물류 짝차 CUPED 감소율: not found.

### 5.5 Post-stratification: 층을 만들수록 정확해지는 것이 아니다

[정리/자체 도출] 외생 수요로 K개 층 h를 만들고 모집단 층 비중 p_h를 정확히 알며 각 층의 독립 표본수 n_h>0가 고정돼 있다면

$$
\widehat\mu_{\rm str}=\sum_{h=1}^Kp_h\bar D_h,\quad
Var(\widehat\mu_{\rm str})=\sum_h p_h^2\sigma_h^2/n_h .
$$

이는 실제 고정 층화 설계의 분산이다. post-stratification은 n_h가 랜덤이므로 이 식을 조건부로 사용하며 빈 층에 대한 설계와 불확실성을 추가 고려한다. p_h를 n_h/n으로 대체하면 추정량은 raw mean으로 돌아온다. 예를 들어 5% 확률의 독립 층이 15짝에서 한 번도 관측되지 않을 확률은 .95^15=46.33%이다. 층별 평균을 계산할 수 없다.

Miratrix, Sekhon & Yu(2013), Adjusting treatment effect estimates by post-stratification in randomized experiments, JRSS B 75, https://doi.org/10.1111/j.1467-9868.2012.01048.x 은 작은 표본에서 많은 층 및 예측력이 나쁜 변수로 인해 정밀도가 상당히 악화될 수 있다고 분석했다. 임상/무작위 배정 모델의 이론을 물류 시드에 숫자로 전용하지 않고 빈 층과 부적절한 보정이라는 구조적 교훈을 사용한다.

Wilson & Pritsker(1984), Management Science 30:1459–1472, https://doi.org/10.1287/mnsc.30.12.1459 의 폐쇄형·혼합 machine-repair queueing 실험에서는 post-stratification의 분산감소가 대체로 10–40%, 구간폭 감소가 1–20%였지만, 작은 표본에서 구간폭이 **1–10% 증가**한 사례도 보고했다. control variates는 분산감소 20–90%, 폭 감소 10–70%였으나 적은 regenerative cycle에서는 두 방법 모두 실제 coverage 손실이 나타났다. 기존 일반 보고서의 성공 범위를 인용하는 이유는 동일 원문 안의 음성 결과가 수치로 존재하기 때문이다. 우리 15짝이 그 queueing cycle 수와 같다는 의미가 아니다.

### 5.6 분산감소 근거를 같은 표에 놓되 전용하지 않는다

| 방법과 출처 | 보고 또는 도출된 개선 | 반대·실패 증거 | 우리 엔진의 실제 효과 |
|---|---|---|---|
| CRN/antithetic, Rathi & Venigalla 1992, TRR 1365, https://trid.trb.org/View/371414 | 교통모형 24비교 평균 65% 분산감소 | Kleijnen 1975 결합 항상 우위 아님, https://doi.org/10.1287/mnsc.21.10.1176 | not found |
| Control variates, Wilson & Pritsker 1984, Management Science, https://doi.org/10.1287/mnsc.30.12.1459 | 20–90% 분산감소 | 작은 재생표본 coverage 손실; Nelson 1990 편향 가능성 https://doi.org/10.1287/opre.38.6.974 | not found |
| Post-stratification, 동일 논문 | 10–40% 분산감소 | 소표본 구간폭 1–10% 증가 | not found |
| CUPED, Deng et al. 2013, WSDM, https://ai.stanford.edu/~ronnyk/2013-02CUPEDImprovingSensitivityOfControlledExperiments.pdf | Bing 약 50% 분산감소 | CRN이 공통 신호를 이미 제거하면 이론상 추가 0%; 계수 오차면 악화(§5.3–4) | not found |
| Antithetic 자체 반례(§5.2) | rho=-1이면 100% 감소 | rho=1이면 같은 실행량에서 -100% 감소(2배 분산) | not found |

[제안] wall-clock보다 계산 자원까지 비교하려면 동일 목표 정밀도에서의 비용 지표를 사용한다. 방법 A의 한 독립 cluster가 걸리는 평균 시간 c_A, 해당 cluster 출력분산 v_A라면 고정 총예산 T에서 평균분산의 근사 v_A c_A/T이다. 효율비 R=(v_A c_A)/(v_base c_base)로 두고 R<1인지 새 시드에서 평가한다. cluster 간 독립 및 실행비용 평균이 안정적이라는 근사이며, 병렬 스케줄링·중심값 사전 추정 비용도 합산한다. 범위 내 실제 R과 그 신뢰구간은 not found.

## 6. (e) 비용과 서비스의 충돌: 다목적 판정 자체의 오류

### 6.1 통계적으로 유의한 서비스 개선이 비용을 정당화하지 않는다

[내부 잠정값] Leipzig 빈 복귀 제거 비교에서 OTIF는 +3.06%p [2.07,4.11], 비용은 +3.27% [-2.31,8.82]라는 보고가 있다. 출처: 00-PROJECT-BRIEF.md, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q04/webgpt.md 의 비용 보고값. 비용 증가점과 OTIF 증가점은 trade-off이며, 비용 CI가 0을 포함하므로 비용 악화를 입증한 것도 아니다. OTIF 구간의 실제 계산 방식과 반복조회 이력은 not found.

[정리/제안] 절감이 클수록 좋게 비용 효과를 -theta_C, 정시율 차이를 theta_S로 두자. 두 정책의 참 평균을 비교할 때 후보가 Pareto 우위라는 의미는 theta_C<=0, theta_S>=0이고 적어도 하나 엄격한 개선이다. 표본 평균의 Pareto frontier는 참 frontier가 아니며 불확실한 지배관계를 강제로 결정하면 선택 편향이 생긴다(§4.3). Rojas Gonzalez, Jalali & Van Nieuwenhuyse(2020), EJOR 284:212–226, https://doi.org/10.1016/j.ejor.2019.12.014 은 확률적 다목적 최적화를 다룬다. 기존 보고서 참조.

서비스 한 단위당 경제가치를 정한 경우에만 scalar utility 예시를 고려한다.

$$
U=-\theta_C+\lambda\theta_S,\quad
Var(U)=Var(\theta_C)+\lambda^2 Var(\theta_S)
-2\lambda Cov(\theta_C,\theta_S)
$$

위 분산은 같은 짝에서 계산되는 비용·서비스 차이 확률변수에 적용한다. theta_C가 기준 비용 비율이고 theta_S가 비율 단위이면 lambda는 OTIF 비율 한 단위의 상대비용 허용 가치이다. 실제 비용 단위로 환산하여 혼용하지 않는다. lambda를 결과를 본 뒤 정해서 새 정책이 이기게 만드는 것은 사후 목적함수 변경이다. 비용이 +3.3%, OTIF가 +3.06%p라는 점추정을 이용한 손익분기 기울기는 약 1.08(OTIF 1%p당 상대비용 약 1.08%); 이는 단지 점추정의 비이며 효과나 가격의 확정 근거가 아니다. 실제 OTIF의 경제가격 lambda는 **not found**. 분모 0 근처 비율의 위험도 있으므로 이 기울기만 보고하지 않는다.

### 6.2 기존 일반 보고서의 다중검정 주장에 대한 중요한 제한

[정리] 두 지표 각각에 유의수준 alpha를 적용하면 공동 신뢰영역 coverage가 자동으로 1-alpha가 되지 않는 것은 맞다. 그러나 **비용과 OTIF를 둘 다 통과해야 승인하는 단 하나의 intersection–union test(IUT)** 는 다르다. 승인에 필요한 가설을

$$
H_{0C}:\theta_C\ge M_C,\quad
H_{0S}:\theta_S\le -M_S,\quad
H_0=H_{0C}\cup H_{0S}
$$

로 두고, 모든 개별 귀무가설을 기각할 때만 승인한다. 어느 하나라도 참인 귀무 H0j가 있다면

$$
P_{H_0}(\text{잘못 승인})\le P_{H_{0j}}(\text{그 참인 귀무를 기각})\le\alpha.
$$

지표 독립성은 필요하지 않다. 따라서 순수 AND 계약에서만 각각 alpha 수준의 유효한 순차 검정을 적용해도 전체 거짓 승인 위험이 alpha 이하이며, 기계적으로 alpha/2로 나누는 것이 필수는 아니다. 순차의 경우에도 각 지표가 모든 허용 조회에서 기각될 확률을 제어하면 같은 포함관계가 성립한다. 출처: FDA, Multiple Endpoints in Clinical Trials, 2022, https://www.fda.gov/regulatory-information/search-fda-guidance-documents/multiple-endpoints-clinical-trials ; FDA E9 관련 guidance, https://www.fda.gov/media/77832/download ; co-primary endpoints의 고정 및 group-sequential 설계 리뷰 https://doi.org/10.1080/10543406.2017.1378668 .

반대로 각각 독립적인 성공 주장을 발표하거나, 여러 후보 중 어느 하나 통과하면 채택하거나, 비용 우월 OR 서비스 우월 중 하나만 통과해도 승리라면 다중검정의 문제가 돌아온다. 전체 95% 동시 구간을 보고하는 것과 IUT의 거짓 승인률 5%는 다른 계약이다. 공동 power 역시 개별 power보다 낮아질 수 있다. 단순 예로 개별 power .8인 독립 두 성공조건은 둘 다 통과할 확률 .64이다. 실제 지표의 상관관계가 주어지지 않았으므로 우리 공동 power는 not found.

### 6.3 비열등성 마진의 사후 설정은 실제 연구에서도 발생하는 문제

[실험] 2006년 JAMA, Quality of reporting of noninferiority and equivalence randomized trials, https://pubmed.ncbi.nlm.nih.gov/16522835/ 는 162건을 조사해 156건(96.3%)에서 마진을 명시했으나 정당화한 보고는 33건(20.4%)에 그쳤고, 35건(21.6%)은 표본수 계산을 설명하지 않았다. 2024년 체계적 검토 Non-Inferiority Trials: A Systematic Review on Methodological Quality and Reporting Standards, https://pubmed.ncbi.nlm.nih.gov/38954320/ 의 823건 분석에서는 마진 정당화가 2014년 36%에서 2019년 57%로 개선됐지만 여전히 부족했다. 두 연구는 의료 연구 보고 관행을 평가하며 TAKT의 사전등록 품질이나 마진의 크기를 말해주는 것은 아니다. 첫 연구와 후속 연구의 저자 전체·세부 출판정보는 검색 접근 제한으로 not found; 원문 식별자 및 공식 초록을 제시했다.

[제안] 비용 상한 M_C는 현재 비용변화 +3.27%나 CI 상단 +8.82%를 근거로 정하지 않는다. 실제 계약의 납품 손실 허용, 추가 운행비 및 경제적 최대 손실과 연결하고 승인 전 고정한다. 서비스 마진 M_S도 주문 몇 개 또는 OTIF 몇 %p 손실을 허용하는지 정의해야 한다. '통계적으로 유의하지 않음'과 '허용 가능한 열등성'을 혼동하지 않는다.

법규 위반이나 blocked work order가 0건이었다는 사실 또한 향후 발생확률 0의 증명이 아니다. 독립 짝별 위반 여부를 Bernoulli event로 정의할 경우 15짝에서 0건의 일측 95% 정확 상한은 p_U=1-.05^(1/15)=18.10%이다. Clopper & Pearson(1934), The Use of Confidence or Fiducial Limits Illustrated in the Case of the Binomial, Biometrika 26:404–413, https://doi.org/10.1093/biomet/26.4.404 . 이는 per-order나 per-tick 확률이 아니라 per-seed 위반확률에 관한 계산이다. 정말로 '한 번도 위반하면 안 된다'는 hard constraint라면 모델 상태 전이의 invariant/검증으로 따로 관리한다. 0회 관측과 구조적 불가능을 구분한다.

## 7. 권고 절차 — 표본수 자동결정에 앞서 실패를 탐지하는 판정 계약

[제안] 구체적 실행 순서. 아래는 본 보고서가 제안하는 설계이며 TAKT에서 검증 완료된 구현은 아니다.

### 7.1 단계 A: 현재 15짝을 탐색·계측 전용으로 봉인

1. policy_hash, engine_hash, ledger_version, board_hash, input_model_hash, seed stream/substream, 계산시간과 종료상태, 사전등록 문서 버전을 기록한다.
2. 각 짝마다 C0,C1, 항목별 비용, due 수, on-time 수, open-due 수, 종료 절단 지각비, 법규 위반, blocked 수, 외생 수요/공급 벡터를 기록한다.
3. 재현성: 똑같은 버전과 시드로 다시 실행하면 결과 해시가 동일한지 확인한다. 독립 시드에 대한 stream 충돌, 외생 사건 해시, 실행 실패·timeout을 확인한다.
4. 비용차 SD 및 구간 불일치를 원시 자료로 해명한다. 짝별 비용/OTIF scatter와 상관, 꼬리, 종료시점 backlog를 본다.
5. 현 장부와 발생주의 장부의 정책순위를 함께 비교한다. 어느 것이 계약인지 승인 전 정의하며 바꾼 뒤에는 같은 실험처럼 합치지 않는다.

근거: CRN 동기화 L'Ecuyer et al. 2002 https://doi.org/10.1287/opre.50.6.1073.358 ; 분산 불확실성 Teare et al. 2014 https://doi.org/10.1186/1745-6215-15-264 ; 장부 문제는 §1의 자체 도출.

### 7.2 단계 B: 선택과 확인의 분리

사용자가 원하는 '임의의 임계값 없음'을 다음처럼 해석한다. 통계가 임의로 M_C나 M_S를 만들어 넣지 않고, 기존 업무 판정 계약에서 읽는다. 오류율 alpha, 목표 beta 또는 최대 실행예산도 판단 주체의 위험 허용도와 기회비용에서 나온다. 경계 자체를 없앨 수는 없다.

$$
\tau=\min\{n:\mathcal{D}_n\subseteq A
\text{ 또는 }\mathcal{D}_n\subseteq R,\ n\le N_{\max}\},
$$

여기서 D_n은 동시 신뢰영역을 쓰는 경우의 가능한 효과 집합, A는 승인영역, R은 거부영역이다. 교집합을 쓰지 않는 단일 IUT 판정이면 아래 개별 time-uniform 검정으로 충분할 수 있다. A와 R이 각각 완전히 확인되지 않으면 budget 종료 때 결과는 **미결정**이다. 실패 또는 동등으로 자동 변환하지 않는다. 표본수 산정이 필요한 거리와 목표 power의 의미는 §2.2 참조.

- 승인: U_C<M_C 및 L_S>-M_S(서비스 향상까지 요구하면 L_S>0), 모든 구조적 hard constraint 통과. U_C,L_S는 사전 지정한 유효한 일측 시간균일 경계.
- 거부: L_C>=M_C 또는 U_S<=-M_S처럼 명확한 계약 위반을 입증하는 별도 경계, 또는 실제 hard constraint 위반.
- 미결정: 나머지 및 budget 만료. 거부/승인을 함께 보고하며 양쪽 오류 보장이 필요하면 양쪽 오류 배분을 따로 설계한다.
- 탐색 후보 여러 개: OCBA 등의 탐색으로 후보를 골라도 최종 확인은 fresh seed 또는 유효한 전체 후보 순차 다중검정으로 처리한다.

근거: FDA co-primary IUT 원칙 https://www.fda.gov/media/77832/download ; Howard et al. 2021 https://doi.org/10.1214/20-AOS1991 ; 탐색 후 정리 Boesel et al. 2003 https://doi.org/10.1287/opre.51.5.814.16751 .

### 7.3 단계 C: 실제 경계 선택의 우선순위와 음성 테스트

| 조건 | 채택 후보 | 이 조건이 없으면 |
|---|---|---|
| 코드에서 비용 범위와 조건부 평균 가정 확인 | bounded betting/empirical-Bernstein CS | 관측 min/max를 대입하지 않고 보장 보류 |
| 분산 상한을 독립적으로 정당화 | Catoni-style CS | pilot s²로 상한 대체 금지 |
| 비용차가 i.i.d. 정규라는 모형을 승인하고 검증 | Gaussian unknown-variance anytime-t 또는 사전 검증 group-sequential | 정규성 검정 비기각만으로 모형 승인하지 않음 |
| 조회수가 유한하고 각 조회의 검정이 유효 | 사전 alpha spending 또는 단순 Bonferroni | 조회 변경에 대응하는 정식 절차 필요 |
| 비용분포에 아무런 제약 없음 | 정밀한 유한표본 평균 보장 주장하지 않음 | 스트레스 계측 및 입력분포 제한 검증 |

참조: Bahadur–Savage https://www.jstor.org/stable/2237199 ; Wang–Ramdas 2025 https://doi.org/10.1080/07474946.2024.2428245 ; Glynn–Whitt 1992 https://web.stanford.edu/~glynn/papers/1992/GW92a.html ; 기존 Q04 Howard/Waudby-Smith/Catoni 원문들.

실제 엔진 통계 라이브러리의 최소 검증 케이스(제안):

| 시험 | 인위적으로 주입할 조건 | 판정 확인 |
|---|---|---|
| T1 A/A | 동일 정책, 독립 시드; 동일 입력 로그 | raw 차이 0, s=0 처리, 데이터 누락 없음; 별도 noisy null에서 오류율 시험 |
| T2 비영 null | 평균이 비용 계약 경계와 동일한 생성분포 | 순차 승인 오류가 선언 수준과 양립하는지 |
| T3 희귀 악화 | §2.3과 같은 명시적 혼합분포 | naive early-stop 실패 재현; 올바른 제한하의 보장 검토 |
| T4 CRN 역전 | 양·0·음 상관의 가상 쌍 | 실측 효율비 및 부호, seed stream 감사 |
| T5 조정 과적합 | 무관한 X, 많은 후보, 미지 중심 | naive residual SE 과소 위험, 독립 평가에서 악화 관측 |
| T6 마진 근처 다후보 | near tie, 분산 큰 팔, 고정 작은 pilot | OCBA/KN의 오선택 및 미결정 처리 |
| T7 종료 장부 | 미완료 vs 늦은 완료 주문 | 순위 역전 가능성과 발생주의 sensitivity |
| T8 비용/OTIF | 비용·서비스 상관을 다양하게 생성 | AND, OR, 개별 주장과 공동 coverage 구분 |
| T9 정보 누락 | 실행시간이 비용과 연관되게 가상 timeout | 완료한 짝만 조용히 제외하지 않는지 |

시험의 근거는 각 절의 정리·반례이다. 실제 코드에 위 시험을 실행한 결과는 not found. 출력분포를 알고 있는 가상 생성기에서 통계적 operating characteristics를 먼저 시험하고 엔진 판의 구조적 검증과 분리한다. 실패율 자체의 Monte Carlo 오차도 보고한다.

### 7.4 숫자로 남기는 판단

- 15짝 기준의 비용 CI는 0을 포함하고, 상대분모와 s=11%의 정확한 정의도 확인되지 않았다.
- 단순한 고정 n 계획의 예시: 3% 효과를 80% power로 구별하려면 새 108짝, 2%이면 240짝. 이것이 현재 정책의 필요 표본수라고 결정하지 않는다.
- +3.3%가 가상 실제효과이고 비용상한 +5%이면 1.7%p의 거리만 남아 261짝이 필요하다는 예시가 나왔다. 상한 +4%면 1,529짝이다. 임계값 부근의 실험이 왜 오래 걸리는지 설명한다.
- 예산이 부족한 경우에는 미결정으로 보고하고 개선폭이 가장 불확실한 비용 항목과 ledger 구조를 먼저 조사한다. 54초/run의 시간 절감은 통계적 확실성을 대체하지 않는다.
- 계산예산을 비용 단위로 환산할 수 있다면 의사결정 손실, 보류의 비용, 추가 정보의 가치와 비교하는 선택도 가능하다. 하지만 실제 손실함수·배포 기간·배포 물량·기회비용이 없어서 수치화는 not found.

모든 숫자는 §2의 조건부 계산이며 기존 보고서의 수치와 비교를 위한 것이다. 자동 승인 수치를 새로 정하지 않았다.

## 8. 확인되지 않은 것과 문헌의 한계

| 요청한 근거 | 결과 |
|---|---|
| 자동차 inbound logistics의 동일한 finite horizon/장부/OTIF/dispatch에서 다섯 방법의 직접 head-to-head 검증 | not found |
| 이 엔진에서 CRN 상관 및 antithetic/CUPED/post-stratification의 실제 분산감소와 계산비용 | not found |
| raw 15쌍, 표준편차와 CI의 산식, 실제 alpha 사용 이력 | not found |
| 목표 비용·OTIF 마진의 경제적 정당화, 판별 계약 수치, 최대 예산 | not found |
| 우리 엔진의 알려진 deterministic bound 또는 검증된 분산 상한 | not found |
| KN/OCBA 및 CS 구현의 실제 오판률 재현실험 | not found |
| 위 queueing/traffic/온라인 A/B 연구 결과의 이 엔진 직접 재현 실패 논문 | not found |
| 법규 위반/blocked work-order의 구조적 invariant 검증 결과 | not found |

여기서 not found는 공개 웹 및 현재 제공 자료에서 확인하지 못했다는 뜻이지 해당 근거가 세상에 존재하지 않는다는 뜻은 아니다. 논문의 실험은 분야별로 설정이 다르며 일부 전문은 접근 제한으로 공식 초록/저자 프리프린트를 사용했다. 사례에 부합하는 수치가 발견되지 않으면 추정치를 만들지 않았다. 자체 정규 모의실험과 가상의 반례는 구분해 표기했으며 실제 엔진을 돌린 실험은 아니다.

## 9. 이 관점으로 우리 사례에서 바뀌는 것 → 근거 URL

| 권고/변경 | 뒷받침하는 근거 |
|---|---|
| 더 많은 짝보다 먼저 비용 종료처리·비율·OTIF 분모의 동일성을 확인; 장부를 고친 후 새 판정을 시작 | 내부 장부·§1 산술 반례; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q04/webgpt.md ; https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/ratimean.htm |
| 15짝의 SD를 확정치나 비용분산의 상한으로 사용하지 않음; 마진까지 거리별 표본수 표로 계획 | Teare et al. 2014, https://doi.org/10.1186/1745-6215-15-264 ; https://scholars.duke.edu/publication/690257 |
| 유의할 때까지 반복하는 t 검정 금지; 가정 확인된 CS/순차 경계와 새 확인 시드, 미결정 상태 도입 | Armitage et al. 1969, https://doi.org/10.2307/2343787 ; Wang & Ramdas 2025, https://doi.org/10.1080/07474946.2024.2428245 ; Glynn & Whitt 1992, https://web.stanford.edu/~glynn/papers/1992/GW92a.html |
| 비용·서비스의 순수 AND 승인에서는 IUT와 공동 CI 오류율을 구분; 사후 마진 금지 | FDA co-primary, https://www.fda.gov/regulatory-information/search-fda-guidance-documents/multiple-endpoints-clinical-trials ; https://www.fda.gov/media/77832/download ; 2024 NI 보고 검토 https://pubmed.ncbi.nlm.nih.gov/38954320/ |
| OCBA는 탐색, KN은 전제 만족 시 IZ 보장; 새 시드로 선택 후 확인 | Wu & Zhou 2018 https://doi.org/10.1109/WSC.2018.8632199 ; https://arxiv.org/abs/1811.12183 ; Kim & Nelson 2001 https://users.iems.northwestern.edu/~nelsonb/Publications/KimNelsonKN.pdf ; Boesel et al. 2003 https://doi.org/10.1287/opre.51.5.814.16751 |
| CRN의 seed 동기화와 공분산을 검증; antithetic 결합은 동일 비용 비교 후 채택 | Glasserman & Yao 1992 https://doi.org/10.1287/mnsc.38.6.884 ; L'Ecuyer et al. 2002 https://doi.org/10.1287/opre.50.6.1073.358 ; Kleijnen 1975 https://doi.org/10.1287/mnsc.21.10.1176 |
| CUPED/control/층화를 독립 평가하고 감소율 음수 및 coverage 손실도 공개 | Nelson 1990 https://doi.org/10.1287/opre.38.6.974 ; Wilson & Pritsker 1984 https://doi.org/10.1287/mnsc.30.12.1459 ; Miratrix et al. 2013 https://doi.org/10.1111/j.1467-9868.2012.01048.x |
| 판별 입력 불확실성 및 법규 무위반의 구조적 검증을 Monte Carlo 오차와 분리 | Wu, Wang & Zhou 2022/2024 https://doi.org/10.1287/opre.2022.2375 ; Clopper & Pearson 1934 https://doi.org/10.1093/biomet/26.4.404 |
