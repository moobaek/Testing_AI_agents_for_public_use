---
id: F03-webgpt-critic
question_id: F03
domain: factory-sim
source: webgpt-critic
title: 소모품 — 진짜 수명은 숨어 있고 증상만 보일 때 교체 정책
origin: AMS 소모품 사건 — 5건 중 4건은 이미 승인된 정비 주문이 있어 걸 조치가 없음 · 수명 Weibull β≈3 으로 현실화
---
# F03 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 소모품 교체·진단의 반대 증거: 상태기반 정비가 고정 사용량 교체보다 나빠지는 조건

조사일: 2026-11-29. 범위: TAKT/AMS의 반도체 소모품, 불완전 관측, 정비 기회, 경제성 및 평가 설계. 기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F03/webgpt.md 를 먼저 읽고, 그 보고서에 있는 age replacement, delay-time, POMDP, RUL 및 하이브리드 정책의 일반론은 반복하지 않는다. 본문은 그 결론이 성립하지 않는 경우와 추가 근거를 우선한다.

## 0. 판정 요약

**가장 중요한 반대 결론은 '수명이 랜덤이고 센서가 있다는 사실만으로 상태기반 교체가 이긴다는 보장은 없다'이다.** 센서가 수명에 관한 추가 정보를 제공하지 못하거나 경보가 조치 가능 시점보다 늦으면, 그 센서를 의사결정에 쓰는 이익은 없고 검사·계측·정비 재계획 비용만 증가할 수 있다. 실제로 de Pater의 수치 예제에서는 낮은 탐지율과 높은 오경보율의 조합에서 모든 경보를 무시하는 age-only 정책이 최적이었다. Zhao 등의 대기계통 연구에서도 즉시 정비의 준비비가 크면 age-based 정비가 condition-based 정비보다 경제적일 수 있었다. 각각 수학적 모형의 결과이지 반도체 공장 전체의 현장 비교시험은 아니다.
- I. I. de Pater (2025), *Proceedings of the 13th IMA International Conference on Modelling in Industrial Maintenance and Reliability*, “Optimizing a maintenance strategy by combining age-based maintenance and an imperfect fault detection model”: https://research.tudelft.nl/en/publications/optimizing-a-maintenance-strategy-by-combining-age-based-maintena/ ; 공개 원문 https://www.ima.org.uk/wp/wp-content/uploads/2025/08/10.19124_ima.2025.01.16.pdf
- X. Zhao, R. Li, H. Han, Q. Qiu (2025), *European Journal of Operational Research* 321(2), 565–585: https://doi.org/10.1016/j.ejor.2024.09.014

| 기존 조사에서 유망했던 명제 | 반대 증거 및 제한 | 이번 판정 |
|---|---|---|
| 사용량이 동일해도 실제 수명이 달라 CBM이 유리하다 | 불량의 사전 신호가 거의 없거나 오경보·검사비가 크면 age-only가 최적일 수 있다 (de Pater 2025). | 조건부 채택; 경쟁 기준선 유지 |
| 마모는 단조롭게 악화되는 공정 증상으로 나타난다 | SiC CMP에서 MRR이 처음 상승했다가 하락하거나 불규칙하게 진동했다 (Li et al. 2023). | 단조 증상 가정 기각 |
| 소모품 교체로 품질이 회복된다 | 새 focus ring도 edge tilt가 남을 수 있고, socket의 접촉저항 문제는 오염뿐 아니라 preload 불균일에서 나타났다 (Yildirim et al. 2023; Schwirzke et al. 2026). | 단일 원인·단일 교체 레버 가정 기각 |
| PM이 가까우면 무조건 교체한다 | 이미 승인된 동일 작업은 추가 효익이 없고, 공유 준비비가 있어도 추가 작업·자원 제약이 있다. (Badía et al. 2020; Arts et al. 2025) | 기존 일정 대비 한계가치만 평가 |
| 공개 endurance 수치로 Weibull 수명을 설정한다 | 개체별 사건 시각, 검열, failure definition이 없다면 분포를 식별하지 못한다 (NIST). | 실측 파라미터라는 주장 기각 |

표의 추가 출처: https://doi.org/10.3390/mi14010200 ; https://doi.org/10.1117/12.2675473 ; https://doi.org/10.31399/asm.cp.istfa2026p0229 ; https://doi.org/10.1016/j.ress.2020.106949 ; https://doi.org/10.1016/j.ejor.2024.07.002 ; https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm

증거 분류: [실험] 실제 부품·공정을 조작하여 측정한 결과, [현장 사례] 특정 생산 환경의 문제 및 개선, [모형] 가정된 확률·비용에 대한 해석 또는 수치 최적화, [방법] 확립된 수학·측정법, [제안] 본 보고서가 TAKT에 제안한 설계, [not found] 이번 검색에서 원하는 직접적 근거를 확인하지 못함. 수치실험을 공장 실증으로, 공정 측정을 소모품 모집단 수명으로 승격하지 않는다.

## 1. 우리 AMS의 실패가 무엇을 반증하는가

[내부 잠정 측정] 제공된 질문과 프로젝트의 01-FACTORY-SIM-BRIEF.md 기준으로 탐지 59/65, 정확 설비 14/71(복수 허용 시 42/71), 정확 원인 8/71, 연결 레버 7/71, 최종 해소 0/81이다. 별도 20사건의 표적 실험에서 소모품 5건 중 조치 후보가 존재한 것은 1건뿐이며 물리적 해소와 경제 조건 통과는 모두 0건이었다. 4건은 이미 승인된 정비 지시가 존재했다. 참 설비를 직접 유지보수한 5건은 5/5 물리적으로 해소되었지만, 일반 분석에서 최상위 설비가 정답인 비율은 16/92다. 기존 보고서와 질문의 내부 자료이며 외부 재현 결과가 아니다. 관련 프로젝트 기록: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F03/webgpt.md

이 결과로 다음 네 명제를 구별해야 한다.

1. 이상이 존재한다.
2. 특정 소모품이 이상을 유발하였다.
3. 지금 선택할 수 있는 조치가 해당 이상을 제거한다.
4. 이미 실행 예정인 정책에 비해 추가 조치의 경제적 가치가 양수다.

1의 성공은 2를 증명하지 않고, 2의 성공은 3이나 4를 보장하지 않는다. 설비·원인·레버 단계의 분모가 다르므로 비율을 단순 곱해서 최종 성공률을 계산하는 것도 부적절하다. 79초의 what-if가 120초 예산에 들어갈 때 두 번 연속 평가에는 158초가 필요하며, 이는 분석·직렬화·결과 처리 시간을 제외한 값이다. 현재 증거는 탐색 제약과 조치 부재를 보여줄 뿐 POMDP 도입이 0/81을 해결한다고 보여주지 않는다. [제안: 내부 수치에 대한 해석]

이 질문에서는 '고장 원인이 소모품인데 지금 교체할 수 없었다'와 '원인을 틀렸다'를 분리해야 한다. 반대로 이미 예정된 교체를 재추천한 결과를 AMS의 인과적 개선으로 인정해서도 안 된다. 5건 소모품 부분집합만으로 정책의 경제성이나 실제 소모품 고장률을 추정할 수 없다.

## 2. 언제 고정 사용량 교체가 오히려 우월한가

### 2.1 Age replacement의 약점과 강점: Weibull shape=3의 과잉 해석

[방법] 2-모수 Weibull의 수명 T(단위는 해당 소모품의 노출량, 예: plasma-on h, bonds, m, touchdowns), scale eta(같은 단위), shape beta(무차원)에 대해

$$
S(u)=\exp[-(u/\eta)^\beta],\quad
h(u)=\frac{\beta}{\eta}(u/\eta)^{\beta-1}.
$$

동일한 사용량 u까지 살아 있는 개체가 추가 노출 d 동안 고장날 조건부 확률은

$$
p_{\mathrm{age}}(u,d)=1-\frac{S(u+d)}{S(u)}
=1-\exp\left[-\frac{(u+d)^\beta-u^\beta}{\eta^\beta}\right].
$$

이는 남은 수명의 평균만 쓰거나 u/nominal을 고장확률로 해석하는 것과 다르다. beta=3은 증가 위험률 가정이지, 물리적인 마모량이 u의 세제곱이라는 뜻이 아니다. scale eta는 F(eta)=1-e^{-1}이 되는 수명이지 산술평균이나 보증수명이 아니다.

$$
E[T]=\eta\Gamma(1+1/\beta),\qquad
CV=\sqrt{\frac{\Gamma(1+2/\beta)}{\Gamma(1+1/\beta)^2}-1}.
$$

따라서 beta=3을 고정하면 평균과 표준편차의 비율까지 고정한다. 단일 분포를 모든 부품에 이식하면 실제 물질·레시피·사용량 정의의 이질성을 가릴 수 있다. NIST/SEMATECH *e-Handbook of Statistical Methods*, Weibull 분포 및 통계량: https://www.itl.nist.gov/div898/handbook/apr/section1/apr162.htm ; https://www.itl.nist.gov/div898/handbook/eda/section3/eda3668.htm

[방법/반례: 식의 직접 도출] 예방교체 비용 C_P, 고장교체 비용 C_F, 정상 노출 기준 장기 비용률 g(tau)를 다음으로 정의한다. 비용은 동일 통화, tau는 사용량 단위이다.

$$
g(\tau)=\frac{C_P S(\tau)+C_F[1-S(\tau)]}{\int_0^\tau S(u)\,du}.
$$

독립·동일 수명, 완전한 교체, 교체 시간이 무시 가능, 고장 전 품질손실이 별도 존재하지 않는 조건이다. beta=1인 지수 수명이라면 S=e^{-lambda u}로 대입해

$$
g(\tau)=\lambda C_F + \frac{\lambda C_P}{e^{\lambda\tau}-1}.
$$

C_P>0이면 tau가 증가할수록 감소하므로 위 단순 모형에서 run-to-failure가 최적이다. 이것은 무기억 수명이라는 반례이지 고장 위험이 큰 반도체 장비에 실제로 run-to-failure를 적용하라는 뜻이 아니다. beta>1이고 고장 비용이 예방교체보다 충분히 크면 유한한 사용량 한계가 유리할 수 있지만 상태관측의 추가 가치까지 보장하지 않는다. 식의 기반: Barlow & Hunter (1960), *Operations Research* 8(1), 90–100, https://doi.org/10.1287/opre.8.1.90 ; NIST Weibull: https://www.itl.nist.gov/div898/handbook/apr/section1/apr162.htm

### 2.2 오경보와 미탐이 동시에 존재하는 경우: 공개된 명시적 반례

[모형] de Pater (2025)의 6쪽 IMA 학회 논문은 이 프로젝트와 매우 유사한 문제를 다룬다. 경보 발생 후 검사할 최소 연령 t1과 강제 예방교체 연령 t2를 최적화한다. t1=t2이면 경보를 사용하지 않는 age-only 정책이다. 원문 표 1과 3.2절의 수치 예제: Weibull shape=2, scale=1000 h, 교체 비용 C_F=10000, C_P=1000, 검사비 C_I=250(모두 모형의 비용 단위), 사전 경보 가능 기간 20 h, 시간당 경보판정 1회.

| 사전 탐지 확률 s | 경보판정 1회당 오경보확률 z | 최적 t1 / t2 (h) | 최소 평균비용(모형 비용/h) | 판정 |
|---:|---:|---:|---:|---|
| 센서 없음 | 해당 없음 | — / 336 | 6.06 | age-only |
| 0.1 | 0.01 | 336 / 336 | 6.06 | 경보 무시가 최적 |
| 0.5 | 0.01 | 282 / 382 | 5.99 | 경보 가치가 작음 |
| 0.5 | 0.001 | 29 / 473 | 4.62 | 혼합정책 유리 |
| 0.9 | 0.01 | 158 / 921 | 4.48 | 혼합정책 유리 |

출처: https://www.ima.org.uk/wp/wp-content/uploads/2025/08/10.19124_ima.2025.01.16.pdf ; 서지 https://research.tudelft.nl/en/publications/optimizing-a-maintenance-strategy-by-combining-age-based-maintena/

이 연구의 중요한 제한은 경보 이후 참/거짓을 완벽히 구분하는 검사와 참 경보에 대한 정확한 고장 직전 교체를 가정했다는 점이다. 실제 현장 자료의 검증, 의존 경보, 불완전 RUL은 향후 과제로 남겼다. 따라서 표의 이익률을 TAKT 예상 절감률로 사용하지 않는다. 반대로 좋은 조건을 일부 가정한 모형에서조차 정보의 가치가 0인 경우가 있다는 점은 강한 논리적 반례다. 표에 사용한 s는 고장 전 탐지확률이며, 임의 순간의 sensitivity와 동일하다고 취급하면 안 된다.

### 2.3 AMS 경보가 낮은 기저율에서 실패하는 이유

[방법] 특정 교체 필요 상태 D, 경보 A, 유병률 p=P(D), 민감도 s=P(A|D), 특이도 q=P(not A|not D), 모두 무차원 확률로 정의한다. 베이즈 공식으로

$$
PPV=P(D|A)=\frac{sp}{sp+(1-q)(1-p)}.
$$

p가 작으면 높은 민감도도 충분한 양성예측도를 보장하지 않는다. 아래는 산업 데이터가 아니라 설계용 가상 반례다.

| 가정한 p | 민감도 s | 특이도 q | 경보 발생 시 실제 D 확률 |
|---:|---:|---:|---:|
| 0.01 | 0.9 | 0.95 | 0.009/0.0585 |
| 0.01 | 0.9 | 0.99 | 0.009/0.0189 |
| 0.10 | 0.9 | 0.95 | 0.09/0.135 |

동일한 센서 성능도 새 부품·노후 부품·고부하 운전 상태에 따라 다른 경보 신뢰도를 갖는다. 일반적인 불균형 분류 평가에서 precision-recall이 ROC만으로 놓치는 문제를 보인 연구: T. Saito & M. Rehmsmeier (2015), *PLOS ONE* 10(3), e0118432, https://doi.org/10.1371/journal.pone.0118432

경보판정 n회에서 건강한 상태의 오경보가 독립이고 각 확률이 f라면, 한 번 이상 오경보가 날 확률은 1-(1-f)^n이다. 이 독립 가정 자체가 AMS의 겹치는 시계열 창에는 성립하지 않을 수 있으므로 실제 에피소드 단위 오경보 횟수/가동시간을 계측해야 한다. [제안] 샘플링을 빠르게 하는 정책이 감지 지연은 줄이되 오경보에 따른 불필요한 교체를 증가시키는 조건을 별도 평가한다. 근거: de Pater 2025의 반복 경보 모형, https://www.ima.org.uk/wp/wp-content/uploads/2025/08/10.19124_ima.2025.01.16.pdf

### 2.4 정보 가치가 0인 정확한 조건과 마이너스가 되는 현실 조건

[방법/직접 도출] 사용량 u를 알고 있는 상태에서 숨은 상태 X, 추가 관측 Y, 실행 가능한 행동집합 A, 비용 함수 L(a,X)를 둔다. 완벽한 확률모형, 동일 행동집합 및 무료 관측하의 1단계 기대 표본정보가치는

$$
EVSI(u)=\min_{a\in A}E[L(a,X)|u]
-E_{Y|u}\left[\min_{a\in A}E[L(a,X)|u,Y]\right]\ge0.
$$

관측을 무시할 수 있기 때문에 음수가 되지 않는다. 그러나 Y가 X에 대한 추가 정보를 주지 않거나 모든 Y에서 최적 행동이 같으면 EVSI=0이다. 순가치는 EVSI-C_monitor-C_inspect-C_compute-C_delay이다. 이 값은 음수가 될 수 있다. 잘못 추정한 likelihood로 강제로 행동하는 정책의 실현 비용도 무료 최적정보의 이론값과 달라질 수 있다. 이를 행동의 기대 회피비용과 혼동하지 않는다. 기존 일반 보고서에서 EVSI로 표현된 행동 선별 지표는 엄밀히는 action value이고, 검사 자체를 선택하는 EVSI와 다르다.

근거: K. T. P. Nguyen, P. Do, K. T. Huynh, C. Bérenguer, A. Grall (2019), “Joint optimization of monitoring quality and replacement decisions in condition-based maintenance,” *Reliability Engineering & System Safety*, https://doi.org/10.1016/j.ress.2019.04.034 ; 위 부등식은 본 보고서의 직접 도출.

[제안] AMS가 이미 승인된 동일 교체 작업 외에는 실행할 수 있는 것이 없는 상태에서, 추가 검사도 실행할 수 없고 검사 결과에 따른 일정 변화도 없다면 의사결정 차원의 EVSI는 0이다. 지식 축적 목적의 검사는 별도 목적·비용으로 계산한다.

## 3. Delay-time, POMDP, RUL 모형의 실패 조건

### 3.1 검사 전에 불량이 나거나 검사 자체가 열화를 만든다

[모형] Roger Flage (2014), “A delay time model with imperfect and failure-inducing inspections,” *Reliability Engineering & System Safety* 124, 1–12, https://doi.org/10.1016/j.ress.2013.11.009 은 정상/결함/고장 상태에 더해 거짓 양성·거짓 음성 및 상태 의존적인 검사 유발 고장확률을 모형에 포함했다. 이 사례는 검사 횟수를 늘리면 본질적으로 위험이 줄어든다는 단순한 주장에 대한 반례다. 대상 예시는 안전 관련 검사 모형으로 반도체 검사 유발 고장확률의 실측치는 아니다.

[방법/제안] D=관측 가능한 열화 시작 시각, T_Q=품질 허용한계를 처음 위반하는 시각, T_B=물리적 고장 시각을 따로 정의한다. 정비에 필요한 준비·실행 시간 ell(시간)과 다음 검사까지 시간 U(시간), 품질 관점의 delay H_Q=T_Q-D를 놓으면 검사 후 불량 발생 전 조치할 필요조건은 U+ell < H_Q이다. 감지 시점이 이미 T_Q 이후라면 물리적 파손 전 교체는 가능하더라도 첫 불량 예방은 불가능하다.

고정 검사 간격 Delta, 결함 발생 위상의 균등성, 한 번의 검사 민감도 s, 검사와 H_Q의 독립성을 가정한 '첫 검사만 성공하면 된다'는 단순 예제에서

$$
P(\text{첫 검사로 적시 조치})=\frac{s}{\Delta}\int_0^\Delta P(H_Q>u+\ell)\,du.
$$

이는 검사 유발 결함, 다중 검사, 비균등 발생 위상, 의존 관측을 포함하는 일반식이 아니다. ell이 길거나 H_Q가 짧으면 센서 정밀도를 높여도 조치 가능성이 0에 가까워진다. 반도체 소모품별 H_Q, H_B, 검사유발 고장의 모집단 분포와 독립성 검증: **not found**. 모델의 한계 출처: Flage 2014, https://doi.org/10.1016/j.ress.2013.11.009 ; F. Zhang, J. Shen, Y. Ma (2020), *Reliability Engineering & System Safety* 193, 106615, 검사 오류확률이 일정하지 않은 정비 모형, https://doi.org/10.1016/j.ress.2019.106615

### 3.2 POMDP를 도입한다고 숨은 원인이 식별되지는 않는다

[방법/직접 도출] 소모품 마모 원인 W와 레시피 원인 R이 같은 센서 이력을 만들고, 조건부 분포가 P(Y|W,u)=P(Y|R,u)라면 posterior odds는 prior odds와 동일하다.

$$
\frac{P(W|Y,u)}{P(R|Y,u)}=
\frac{P(Y|W,u)}{P(Y|R,u)}\frac{P(W|u)}{P(R|u)}.
$$

분자의 likelihood ratio가 1이면 더 복잡한 belief update도 원인을 추가로 구별하지 못한다. 상태전이·후속 관측 또는 별도 개입에서 차이가 나야 한다. 센서 대표성 PCA, 상관계수 순위, 계층 군집 fishbone이 진짜 원인과 구별되는 잠재변수 식별을 보장하지 않는 이유도 여기에 있다. 기존 AMS에 이 문제의 특정 발생이 증명된 것은 아니며, 가정하에서 성립하는 반례다.

반도체 VM에 직접 대응하는 증거: C. I. Lang, F.-K. Sun, R. Veerasingam, J. Yamartino, D. S. Boning (2022), *IEEE Transactions on Semiconductor Manufacturing* 35(3), 511–521, “Understanding and Improving Virtual Metrology Systems Using Bayesian Methods.” 센서로 챔버 상태 전체를 볼 수 없는 observability error와 시간에 따른 concept drift를 두 별개 문제로 명시했다. https://doi.org/10.1109/TSM.2022.3170270

[모형/복잡도] 일반적인 partially observed MDP의 정확 최적화는 어려운 문제군이다. Papadimitriou & Tsitsiklis (1987), *Mathematics of Operations Research* 12(3), 441–450, https://doi.org/10.1287/moor.12.3.441 에서 부분관측 판의 복잡도 결과(PSPACE-complete)를 제시했다. 이 정리가 TAKT의 축약 상태 모델도 느리다고 입증하지는 않지만, 모든 설비·부품·PM·품질상태를 한 POMDP에 넣고 120초 내 최적 정책을 구할 수 있다고 가정할 근거는 아니다.

[제안] 건강/열화/품질위험/파손과 가역적 오염 상태를 최소한의 belief로 표현하고, 레시피·환경·센서 상태를 관측조건으로 명시한다. 온라인에선 싸게 계산 가능한 age-only 위험과 증상 likelihood를 비교한 후, 실제 가능한 행동만 선별한다. POMDP exact solver와 단순 임계값/근사 정책의 속도 및 의사결정 손실을 같이 측정한다. 전체 반도체 12단계 AMS에 대한 독립 POMDP 재현·비용우위 결과: **not found**.

### 3.3 RUL 점수가 높아도 정비일정을 실패할 수 있다

[모형] I. de Pater, A. Reijns, M. Mitici (2022), *Reliability Engineering & System Safety* 221, 108341, https://doi.org/10.1016/j.ress.2022.108341 은 C-MAPSS 터보팬 degradation 데이터를 이용한 20대 항공기(각 2엔진) 정비 스케줄링 모형을 연구했다. 불완전 RUL 예측에서도 경보를 활용하지만, 정비 슬롯과 일일 정비능력의 한계로 고장이 계속 발생했다. 원문 결론은 완전 RUL을 아는 이상적 경우보다 유지보수비가 24.4% 높았으며, 고장비가 총 정비비의 7.4%를 차지했다고 보고한다. 이는 반도체 설비의 수치가 아니고 모형상의 비교다. 공개 원문: https://repository.tudelft.nl/file/File_1e16da75-d3e8-416a-a75d-315e223f4457

[방법] RUL 오차의 크기뿐 아니라 조치 가능한 선행시간을 평가해야 한다. Saxena, Celaya, B. Saha, S. Saha & Goebel (2010), “Metrics for Offline Evaluation of Prognostic Performance,” *International Journal of Prognostics and Health Management* 1(1), NASA 기록 https://ntrs.nasa.gov/citations/20100039169 ; 공개 구현 https://github.com/nasa/PrognosticsMetricsLibrary 는 prognostic horizon 및 alpha-lambda 평가를 다룬다.

[제안] TAKT에서는 사전 고장 경보가 실제로 충분히 빠른지를 다음 지표로 평가한다.

$$
\mathrm{ActionableRecall}=\frac{\sum_{i\in\mathcal E} I(A_i=1,\ T_{Q,i}-t_{A,i}\ge \ell_i,\ \text{action feasible})}{|\mathcal E|}.
$$

E는 기준 정책에서 관찰되거나 시뮬레이터 oracle로 정의된 품질위반 대상 사건들의 집합, t_A는 최초 경보 시각, ell은 준비·실행 필요 시간(동일 단위), I는 지시함수이다. 고장 뒤 측정한 RUL이나 실제 다음 교체일을 미리 알려 주는 feature는 제외한다. 전체 사건 기준 값과 조치가능 사건 기준 값을 각각 명시해 분모 세탁을 막는다. 구체적인 산업 공통 합격선: **not found**.

## 4. 공개 소모품 데이터: '신호가 닳은 정도에 따라 변한다'의 반례

공개 분포 자료를 재검색하기 위해 소모품별 명칭과 Weibull, life distribution, wear, endurance, cycles, degradation, virtual metrology를 조합했다. 기존 보고서에 없던 출처를 우선했다. 아래는 그 검색에서 확인한 수치와 실제로 무엇을 측정했는지의 구분이다.

| 소모품 | 추가 근거와 측정 조건·단위 | 반대 해석 및 데이터의 한계 | 다수 개체 고장/검열 수명자료 |
|---|---|---|---|
| Etch focus/edge ring | Yildirim et al. (2023): 레시피 power·pressure 및 두 reticle의 pattern density를 변경한 etch-induced overlay 실험. 신규 링도 무기울기가 보장되지 않음. | edge tilt는 ring age의 고유 측정값이 아님. 실제 erosion 시계열이나 교체수명 표본은 별개. | **not found** |
| CMP pad | Li et al. (2023): SiC polishing, 세 종류 pad, 다이아몬드/HPMJ conditioning 대조; MRR 단위 µm/h, 아래 상세. | 초기 MRR 상승·후기 하락·불규칙 변화; 단조 신호 가정 실패. | **not found** |
| CMP conditioner | Lee & Lee (2017): 7가지 conditioning dwell-time 분포 조건, pad wear profile 및 제거 균일도. | conditioner 자체의 wear 상태와 pad의 공간적 마모를 단순 MRR 하나로 분리하지 못함. | **not found** |
| Dicing blade | Lin & Cheng (2014): 200 mm p-type (100) Si, 두 grit 조건, 35000 rpm, feed 70 mm/s, 절단거리 50, 150, 300, 975, 1350, 1900 m에서 마모·chipping 관찰. | 절단거리별 wear 추세이지 여러 blade의 failure life가 아님. | **not found** |
| Wire-bond capillary | Phimpha & Sindhuchao (2021): Au wire capillary 재사용 실험, bond force·time·USG current·EFO current·gap 요인 분석. | 동일한 재사용 상태에서도 force가 shear에 영향을 줌. 교체수명 분포가 아님. | **not found** |
| Probe card | Liu et al. (2007): 10000/30000/50000 contacts의 오염 관찰, clean W probe–Cu foil에서 약 100 mΩ, overdrive 45 µm에서 안정. | 측정 저항은 overdrive와 접촉재료에 의존; cleaning 주기와 폐기 수명이 다름. | **not found** |
| Test socket | Lopez & Pecht (2009): 10개 contact를 온도 cycling하며 저항을 계측. Schwirzke et al. (2026): 생산현장 1936-pin array의 접촉 불안정 조사. | 접촉저항이 온도, 오염, preload에 의존. 부품별 실제 insertion-to-EOL 분포가 아님. | **not found** |
| Resist POU filter | Varanasi et al. (2017): 2 nm rated HDPE filter 표준/ultraclean 비교, 30 nm 이상 effluent particles와 wafer defectivity. | 새 필터도 오염·안정화 문제를 가질 수 있음. 시간 경과에 따른 초기 개선을 마모에 의한 악화로 해석하면 잘못. | **not found** |

표 출처:
- O. Yildirim, R. van Haren, O. Mouraille, I. Aliaj, J. Hermans, C. Jehoul (2023), *38th European Mask and Lithography Conference (EMLC)*, https://doi.org/10.1117/12.2675473 ; https://imec-publications.be/entities/publication/b5289a80-7eca-4c26-b2ba-c5cce0bf4b3c
- X. Li et al. (2023), *Micromachines* 14(1), 200, https://doi.org/10.3390/mi14010200 ; https://pubmed.ncbi.nlm.nih.gov/36677261/
- H. Lee & S. Lee (2017), *Precision Engineering* 49, 85–91, https://doi.org/10.1016/j.precisioneng.2017.01.015
- J.-W. Lin & M.-H. Cheng (2014), *Journal of Manufacturing Processes* 16(3), 373–378, https://doi.org/10.1016/j.jmapro.2014.04.002
- C. Phimpha & S. Sindhuchao (2021), *IIUM Engineering Journal* 22(2), https://doi.org/10.31436/iiumej.v22i2.1715 ; https://journals.iium.edu.my/ejournal/index.php/iiumej/article/view/1715
- D. S. Liu, M. K. Shih, W. H. Huang (2007), *Microelectronics Reliability* 47(7), 1086–1094, https://doi.org/10.1016/j.microrel.2006.07.091 ; https://researchoutput.ncku.edu.tw/en/publications/measurement-and-analysis-of-contact-resistance-in-wafer-probe-tes/
- L. D. Lopez & M. Pecht (2009), *IEEE Transactions on Reliability* 58(2), 264–270, https://calcetalk.umd.edu/articles/abstracts/2009/ModelingIC_abstract.html
- E. Schwirzke, R. Gitnes, C. Maciel (2026), *ISTFA 2026*, 229–233, https://doi.org/10.31399/asm.cp.istfa2026p0229
- R. Varanasi, T. Umeda, M. Mesawich, P. Connor, L. Johnson (2017), *Journal of Photopolymer Science and Technology* 30(6), 639–643, https://doi.org/10.2494/photopolymer.30.639

### 4.1 Focus ring: 교체하지 않고도 증상을 개선할 수 있다

[실험] imec의 Yildirim et al. (2023)에서는 etch 설정과 패턴밀도에 따른 overlay 왜곡을 분리했다. wafer edge에서 전력·압력이 중요한 요인이며, 새로운 ring에서도 tilt가 남을 수 있다는 문제를 명시했다. 이 사례는 두 방향의 반례를 제공한다. (i) 새 ring이 품질 이상을 반드시 해소하지는 않는다. (ii) 설정 최적화로 품질을 개선했더라도 기존 ring의 물리적 마모가 회복된 것은 아니다. https://doi.org/10.1117/12.2675473

[모형] Fang-Fang Ma, Quan-Zhi Zhang, Dao-Man Han, Zi-Lan Xiong, Ming Gao, You-Nian Wang (2023), *Journal of Vacuum Science & Technology A* 41(5), 053002는 PIC/MCC 모델에서 ring 높이·gap·유전율이 ion angle과 ring 입사 에너지에 서로 다른 영향을 준다고 분석했다. https://doi.org/10.1116/6.0002585

[제안] ring belief를 edge-center CD/etch depth·profile tilt와 함께 recipe power/pressure, 부품 형상·재질, wafer-ring gap, 최근 PM으로 조건화한다. 측정각(degree)을 물리적 마모(mm)로 역산할 때 같은 설정의 직접 ring 두께 측정이 필요하다. 고유한 마모 추정 오차 및 현장 sensitivity/specificity: **not found**. 공정 보정 레버는 quality mitigation으로, ring 교체는 consumable restoration으로 구분한다. 새 ring 대 worn ring × 정상 recipe 대 변형 recipe 요인 실험을 독립 시험으로 둔다.

### 4.2 CMP: MRR 감소가 단조 마모의 충분한 증거가 아니다

[실험] Li et al. (2023)의 SiC CMP 연구에서 conventional diamond conditioning을 한 polyurethane pad는 MRR이 처음 증가하고 나중에 감소했다. 10 h에서 2.13 µm/h였다. 다른 non-woven pad는 규칙적인 감소가 나타나지 않았다. HPMJ conditioning을 쓰면 일부 MRR 변동이 작아졌다. 아래 수치는 논문 초록에 기재된 범위다.

| pad 종류 | diamond conditioning MRR (µm/h) | HPMJ MRR (µm/h) |
|---|---:|---:|
| Polyurethane | 1.80–4.14 | 2.73–3.75 |
| Damping cloth | 1.02–2.09 | 1.38–1.99 |
| Non-woven | 1.78–5.88 | 2.36–4.32 |

원문 본문·결론의 non-woven 최저값/구간은 초록 범위와 차이가 있다. 따라서 위 표는 초록에 한정하고 전체 시험의 최소/최대값이라고 통합하지 않는다. 개별 pad의 EOL 관측자료와 분포는 **not found**. 출처: https://doi.org/10.3390/mi14010200 ; https://pubmed.ncbi.nlm.nih.gov/36677261/

[실험] Lee & Lee (2017)는 pad 평균 높이와 MRR, 최대 마모 및 profile 관련 특성과 WIWNU의 관계를 구별했다. conditioner의 dwell-time 분포가 pad의 국부 열화에 영향을 주었다. 즉 평균 MRR가 규격 안에 있어도 공간적 품질 문제가 남는 설계가 가능하다. https://doi.org/10.1016/j.precisioneng.2017.01.015

[제안] 다음의 서로 다른 변수를 도입한다.

- d: pad groove 소진·두께 손실(µm), 비가역적 wear
- z: pad 표면 glazing/막힘, 단위는 정의한 무차원 상태
- k: conditioner의 dressing 능력, 기준값으로 정규화한 무차원 효율
- q: MRR(nm/min 또는 µm/h), WIWNU(%), 국부 두께 등 공정결과

$$
d_{t+1}=d_t+\Delta d,\quad \Delta d\ge0;\qquad
z_{t+1}=g(z_t,a_t,\mathrm{slurry},\mathrm{recipe});
$$

$$
q_t=f(d_t,z_t,k_t,\mathrm{recipe}_t)+\epsilon_t.
$$

위는 신규 compact model 후보이지 실측계수 모형이 아니다. dressing이 z를 줄이는 동시에 d를 증가시키도록 구현하면 세정·conditioning과 교체의 효과를 분리할 수 있다. MRR가 정상으로 돌아온 것만으로 새 pad로 초기화해서는 안 된다. 출처: https://doi.org/10.3390/mi14010200 ; https://doi.org/10.1016/j.precisioneng.2017.01.015

### 4.3 Dicing blade: 절단 부하와 wear의 혼동, 초기·정상 절삭의 차이

[실험] Lin & Cheng (2014)에서는 서로 다른 diamond grit blade에 대해 초기와 정상 절삭 구간에서 wafer chipping, blade wear, 표면 거칠기를 조사했다. blade exposure가 절단거리에 따라 대략 선형으로 감소하는 관측은 특정 절삭 조건에서 얻어진 결과이다. https://doi.org/10.1016/j.jmapro.2014.04.002

[기존 출처의 재해석] 기존 보고서가 사용한 “Processing Characteristics of Ultra-Precision Cutting of 4H-SiC Wafers by Dicing Blade” (2026), *Micromachines* 17(2), 187, https://doi.org/10.3390/mi17020187 은 blade를 실험 전 dressing하고 총 절삭거리를 제한해 진행성 wear 영향을 최소화했다. 따라서 절단 깊이·속도에 따른 spindle current와 chipping 변화는 오히려 건강한 blade에서도 유사한 신호가 발생한다는 통제 실험으로 해석해야 한다. 이는 blade wear 진단의 성공률을 측정한 실험이 아니다.

[제안] spindle current(A)나 chipping 폭(µm)을 feed, spindle rpm, material, cut depth, grit, dressing history를 조건으로 한 잔차로 사용한다. blade exposure와 누적 절단거리(m)도 분리한다. dressing 후 quality 회복이 blade 직경의 회복을 의미하지 않는다. blade 종류별 파손수명, 절단거리 분포, 독립적으로 측정한 실제 wear 상태를 이용한 field RUL: **not found**.

### 4.4 Capillary: 낮은 bond shear가 곧 소모품 EOL은 아니다

[실험] Phimpha & Sindhuchao (2021)는 금 와이어 capillary 재사용 상황에서 fractional factorial DOE를 수행했다. force, time, USG current, EFO current 및 gap을 고려했으며 force의 유의한 영향을 보고했다. 따라서 동일 capillary의 bond shear도 조건 변경으로 달라진다. https://doi.org/10.31436/iiumej.v22i2.1715

[제안] shear는 시험 방식과 단위(N 또는 gf), pull은 별도 지표, bond failure mode와 sample position을 기록한다. 장착 후 총 bond 수와 청소 후 bond 수를 분리한다. 재사용·cleaning·교체·recipe adjustment를 각각 별도 행동으로 평가하고, 강한 force로 shear 기준을 만족시키더라도 다른 품질 제약을 위반하는지 확인한다. 이 규칙의 현장 검증된 capillary RUL 및 안전한 공통 힘·온도 한계: **not found**. 구체 설비와 wire/pad 조합에 대한 qualification 결과가 필요하다.

### 4.5 Probe 및 socket: 더 자주 청소할수록 항상 좋다는 명제의 반례

[실험] 기존 보고서에도 인용된 Liu, Shih & Huang (2007)의 원래 연구는 cleaning과 overdrive의 역효과를 명시한다. 과도한 overdrive는 scrub mark와 tip 변형 위험을 증가시키고, 과도한 abrasive cleaning은 probe card 수명을 단축한다. 저자 실험에서 약 30000 contacts 후 청소하여 저항 1 Ω 미만을 유지하자는 제안은 특정 tungsten probe의 접촉실험 조건에 한정된다. 교체 한계가 아니다. https://doi.org/10.1016/j.microrel.2006.07.091

[실험] Lopez & Pecht (2009)의 IC socket 접점 10개 온도 사이클 실험에서는 온도를 고려한 저항 모형과 잔차 검사로 건강상태를 감시했다. 학습 구간 저항 추정오차가 1 mΩ 미만이었다고 보고하지만, 이 수치가 다른 socket 재질 또는 insertion life를 예측하는 오차라는 뜻은 아니다. https://calcetalk.umd.edu/articles/abstracts/2009/ModelingIC_abstract.html

[현장 사례] Schwirzke, Gitnes & Maciel (2026)의 ISTFA 공개 초록은 자동 test handler로 이행하는 고생산량 환경에서 socket 성능 저하와 낮은 장비 가동률을 조사했다. 1936-pin array에서 debris 오염과 socket deflection에 따른 preload 불균일을 확인하고 세정 절차 및 설계 개선을 적용했다. 정확한 개선율·insertion 수명 분포는 공개 초록에서 **not found**. 1936은 접점 수이지 독립적으로 시험한 socket 개수나 고장 수가 아니다. https://doi.org/10.31399/asm.cp.istfa2026p0229

[업체 기술지침] NI의 “Best Practice for Using NI SMUs to Test IC In Sockets” (2025-01-03)는 접촉 불량이 제품 false fail과 계측 위험을 만들 수 있다고 설명한다. https://www.ni.com/en/support/documentation/supplemental/21/best-practice-for-using-ni-smus-to-test-ic-in-sockets.html

[제안] 접촉저항 증가를 보면 온도·force·overdrive·pin 위치·contact count·last clean을 확인한다. DUT 실제 불량과 접점에 의한 false fail/false pass를 별도 품질 상태로 관리한다. 저항 모형의 형태는

$$
r_i=R_{\mathrm{meas},i}-\widehat R_{\mathrm{healthy},i}(T,F,\mathrm{site},\mathrm{recipe}).
$$

모든 R은 Ω, T는 온도, F는 접촉력, site는 핀/테스트 위치이다. r이 커졌다는 사실은 정상 모형을 벗어났다는 뜻이지 소켓 폐기의 확정 근거가 아니다. 청소 후 저항 회복과 표면 손실을 분리하고, 온도 및 preload 교란만 있는 반례를 시험한다.

### 4.6 Resist filter: 새 필터가 오래된 안정화 필터보다 나쁠 수 있다

[실험/공급사 연구] Varanasi et al. (2017)은 같은 2 nm rated HDPE POU filter의 세정 방식 두 가지를 비교했다. 초청정 제품의 metal extractables가 70%, organics가 90% 적었고, 30 nm 이상 effluent particle 안정화에 걸리는 시간은 약 절반, 안정 시 particle 수준은 약 90% 낮았다. 초기 blanket wafer defect density도 약 절반이었으며 두 조건의 시간에 따른 안정화 과정이 관찰됐다. 이는 공급사 소속 연구의 특정 제품 비교이며 모든 필터의 분포가 아니다. https://doi.org/10.2494/photopolymer.30.639

[제안] filter life를 누적 통과 부피 V(L), 정상 점도·유량에서의 압력차 DeltaP(Pa), particle defectivity(개수/wafer 또는 개수/면적), 교체 후 startup 상태로 분리한다. 막힘에 의한 유량 저하와 새 필터 오염/기포/안정화 구간을 다른 상태로 둔다. 사용량 0이 항상 최고 품질이라는 시뮬레이터 가정을 의도적으로 깨는 시험을 추가한다. 점도·유량·필터 종류에 따른 실제 압력차/결함 허용 기준과 부피 기준 life distribution: **not found**.

## 5. Weibull 산업값을 식별할 수 없는 이유: 검열·선택편향

### 5.1 관측된 교체일은 고장일이 아니다

[방법] NIST/SEMATECH *e-Handbook*, reliability maximum likelihood: https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm ; Weibull 추정 예제 https://www.itl.nist.gov/div898/handbook/apr/section4/apr413.htm

실제 수명 T_i와 관측 종료 C_i(모두 동일 exposure 단위), 관측된 u_i=min(T_i,C_i), delta_i=I(T_i<=C_i)라 한다. 독립 또는 공변량 조건부 비정보성 검열 가정하의 정확 고장시각/우측검열 자료의 likelihood는

$$
L(\theta)=\prod_i f_\theta(u_i)^{\delta_i}S_\theta(u_i)^{1-\delta_i}.
$$

검사 간격 때문에 고장이 (l_i,r_i]에 발생했다면 기여항은 F(r_i)-F(l_i)이다. 미고장 상태로 교체된 부품의 관측 마지막 사용량은 f가 아니라 S에 기여한다. NIST는 소수의 고장 관측에서 MLE의 편향 가능성을 경고한다.

[방법/직접 반례] 모든 소모품을 동일한 nominal limit u0에서 정상 상태로 예방교체한다고 가정하자. 실패 관측이 전혀 없으면 beta가 고정된 Weibull likelihood는 L=exp[-n(u0/eta)^beta]이다. eta를 무한히 늘릴수록 최대값의 상한에 접근하므로 유한한 eta의 MLE를 식별하지 못한다. 모든 교체일을 고장일로 잘못 기록하면 그 반대로 명목 limit 주변에 수명이 집중된 것처럼 학습한다.

[중요한 제한] 센서가 심하게 악화된 부품을 먼저 교체하는 정책에서는 C_i 자체가 잠재 T_i와 연관될 수 있다. 단순한 비정보성 우측검열 likelihood는 그 연관성이 설명되지 않으면 반사실적 자연고장 수명의 추정에 부족하다. 제거사유(예정, 증상, 파손, 품질, 기타 정비), 관측 상태와 행동 이력을 저장하고, 조건부 생존/공동모형 및 검열 가정에 대한 민감도 분석을 해야 한다. 안전하게 고장까지 사용하는 데이터가 없는 영역에서는 수명분포가 부분적으로만 식별될 수 있음을 표시한다. 근거: NIST likelihood의 검열 유형 구분; Flage (2014)의 예방교체·검사·내부고장 경쟁 사건 모형 https://doi.org/10.1016/j.ress.2013.11.009

### 5.2 동일 Weibull shape를 공유하는 것의 위험

[제안] 현실 적용에서는 part number, 공급 lot, recipe, tool/chamber, 소재, 온도 및 청소/재생 여부를 공변량이나 계층화 변수로 두고 비교한다. 동일 누적 카운터라도 물리적 노출이 다르면

$$
u_{\mathrm{eq}}(t)=\sum_{k:t_k\le t}w(x_k)\Delta u_k
$$

라는 등가노출 모델 후보를 쓸 수 있다. Delta u는 소모품별 사용량 단위, w는 기준 레시피 대비 무차원 가중치이다. 그러나 공개 실험에서 각 소모품의 범용 w나 beta를 찾지 못했다. **not found**. 이 식 자체는 제안이며 검증된 가속 수명법이 아니다. 동일 평균 수명을 맞춰 beta=1, 3 및 높은 shape와 혼합모형을 대조하는 내부 민감도 시험은 실제 산업분포를 주장하지 않는 조건으로 허용한다.

[제안] 엔진 내 true life를 교체마다 한 번 샘플링하되, AMS 입력·로그·feature에서 차단한다. 그 값은 오직 simulation oracle 검증과 평가 사건 정의에만 사용한다. 개입이 해당 개체의 실제 물리적 상태를 변경할 때만 상태 및 후속 수명 경로를 갱신한다. 노화 hazard를 적용하는 모형과 처음부터 샘플링한 동일 latent lifetime을 이중으로 적용하면 서로 다른 수명 메커니즘을 중복 계상할 수 있으므로 생성 방식을 명시한다.

### 5.3 공개 데이터의 재현성 수준

| 자료 | 확인 가능한 것 | 확인할 수 없는 것 |
|---|---|---|
| PHM Society 2016 CMP Challenge | wafer-stage별 평균 MRR 및 센서·usage 특징, 25개 입력 열; 원래 과제와 metric | 실제 물리 단위로의 전체 역변환, 소모품 serial별 파손수명, 예방교체 효과 |
| Li et al. 2023 CMP | 소재 및 conditioning 방법별 MRR 변동, 표면 관찰 | 개체 수명 모집단 및 교체정책 비교 |
| Lin & Cheng 2014 dicing | 절단거리별 wear/chipping 계측 | 다수 blade의 파손분포 |
| Schwirzke et al. 2026 socket | 현장 원인 및 개선 유형 | 공개 raw lifetime 및 대조군 정책별 총 비용 |

출처: PHM Society 2016 challenge 공고, https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf ; https://doi.org/10.3390/mi14010200 ; https://doi.org/10.1016/j.jmapro.2014.04.002 ; https://doi.org/10.31399/asm.cp.istfa2026p0229

PHM challenge의 원문은 proprietary 정보를 보호하기 위해 표 1의 각 열이 비공개 값으로 스케일됐다고 명시한다. 예측 대상은 WAFER_ID 및 STAGE별 평균 MRR이며, 당시 공식 최종 심사는 MSE 90%, 물리모형 관련 평가 10%로 설명했다. 따라서 공개 사용량 변수를 실제 분이나 wafer count로 단정하거나, 그 benchmark 성적을 교체시점·원인식별·수명분포 검증으로 평가하는 것은 목적변수의 오용이다. 원문 공고의 데이터 링크는 https://www.dropbox.com/s/1ihr7wkmrj7nfyw/2016%20PHM%20DATA%20CHALLENGE%20CMP%20DATA%20SET.zip?dl=0 이다. 이번 조사에서는 공고와 열 정의를 읽었고 실제 ZIP 다운로드·개별 실험 재실행은 하지 않았다.

## 6. Virtual metrology: 공정 예측 성공을 소모품 진단 성공으로 잘못 해석하지 말 것

[실증/모형] Lang et al. (2022)의 관측 부족과 concept drift 문제는 static VM의 한계를 직접 논의한 반도체 논문이다. https://doi.org/10.1109/TSM.2022.3170270

[실증/모형] Xu Han, Marcella Miller, James Moyne, Gregory Vogl, Anita Penkova, Xiaodong Jia (2025), *IEEE Transactions on Semiconductor Manufacturing* 38(2), “A Comparative Study of Semiconductor Virtual Metrology Methods and Novel Algorithmic Framework for Dynamic Sampling”은 센서 drift/shift와 제한적인 실측 metrology에 대응하는 online Gaussian process 및 동적 샘플링을 제안하고 공개 CMP 데이터로 검증했다. 이는 불변 static VM 대신 실측 피드백이 필요하다는 근거이지만 소모품 교체의 경제성 검증은 아니다. https://doi.org/10.1109/TSM.2025.3531920 ; https://www.nist.gov/publications/comparative-study-semiconductor-virtual-metrology-methods-and-novel-algorithmic

[제안: 두 가지 모델의 충돌] VM을 빠르게 재학습해 정상 기준값을 계속 갱신하는 정책이 실제 wear를 정상 baseline으로 흡수할 수 있다. 반대로 기준값을 완전히 고정하면 센서 교정, 제품 변경 등 무해한 shift에 오경보를 낼 수 있다. 두 모델을 별도 운영한다.
- process-output VM: y의 예측 정확도를 유지하는 모델.
- degradation-reference model: 동일 레시피·운전상태·교정 조건에서 건강한 기준과 비교하는 모델.

$$
e_t=y_t-\hat y_t,\qquad
r_t=y_t-\hat y_{\mathrm{healthy}}(x_t).
$$

y_t와 hat y는 같은 공정 물리 단위이다. e는 VM의 예측오차, r은 정상기준의 이탈이다. 둘은 동일하지 않다. 실제 y가 일부 wafer에만 존재하면 metrology missingness와 샘플링 정책을 함께 저장한다. 예측값만으로 스스로의 오차를 계측했다고 간주하지 않는다. 두 모델 분리의 구체 구조는 본 보고서 제안이며 상기 VM 연구는 문제의 근거다.

[검증 설계] 무작위 sensor row split은 인접 행·동일 wafer·동일 부품의 정보가 양쪽에 들어가는 구조라면 미래 일반화 검증이 아니다. 이에 대해 split을 (1) 과거/미래, (2) consumable serial/maintenance episode, (3) tool/recipe 또는 공급 lot 외부 검증으로 나눈다. 카운터만, 센서만, 둘을 함께 사용한 세 모델을 대조하며 앞으로 실행될 PM, 실제 true life, 사후 라벨은 입력에 넣지 않는다. 개별 wear 원인을 아는 simulation 데이터의 경우에도 물리 파라미터/수명 시드/공정 레시피를 독립적인 시험 세트로 분리한다. 이 프로젝트의 제안된 반증 실험이지 외부 논문에서 특정 AMS가 데이터 누출을 일으켰다는 사실은 아니다.

## 7. PM과 기회정비: 승인된 작업은 '무료 교체'가 아니다

[모형] F. G. Badía, M. D. Berrade, H. Lee (2020), *Reliability Engineering & System Safety* 201, 106949, https://doi.org/10.1016/j.ress.2020.106949 는 불완전 검사 및 두 유형 고장에서 검사 횟수/경미 고장에 따른 교체 기준을 비교했다. 다운타임 비용의 중간 구간에서 두 정책 결합의 장점이 있었고 낮거나 높은 구간에서는 하나만 사용하는 것이 과잉정비 비용을 피할 수 있음을 보였다. 반도체 다중 소모품 사례를 직접 검증한 것은 아니다.

[모형] Zhao et al. (2025), *European Journal of Operational Research* 321(2), 565–585, https://doi.org/10.1016/j.ejor.2024.09.014 의 수치연구는 즉시 정비의 setup 비용이 높은 조건에서 age-based 정책이 더 경제적일 수 있음을 보여준다. 대기계통 결과라서 TAKT에 적용할 때의 크기와 전환점은 **not found**.

[권위 있는 연구 종합] J. Arts, R. N. Boute, S. Loeys, H. E. van Staden (2025), *European Journal of Operational Research* 322(3), 725–739, https://doi.org/10.1016/j.ejor.2024.07.002 은 정비 정책과 예비품·생산일정·운송 같은 지원체계를 함께 다루는 문제를 강조한다. 따라서 PM이 존재한다는 사실과 실제 교체를 실행할 수 있다는 사실은 구별해야 한다.

### 7.1 남은 시간 d에 대해서만 비교하면 조기교체가 유리해 보이는 함정

[제안/직접 도출] 정책 a의 평가기간 H에서 기준 PM 일정 M을 포함하여 다음 비용을 계산한다.

$$
J_H(a|s,M)=E[C_{\mathrm{part}}+C_{\mathrm{labor}}+C_{\mathrm{setup}}
+C_{\mathrm{downtime}}+C_{\mathrm{quality}}+C_{\mathrm{inspection}}
+C_{\mathrm{requal}}+C_{\mathrm{reschedule}}+V_H\mid s,M,a].
$$

모든 C와 V_H는 동일 통화로 합산한다. downtime은 실제 생산능력의 경제손실, quality는 scrap/rework/escape/false reject 등 서로 중복되지 않도록 정의한다. V_H는 종료 상태의 이후 비용 근사(또는 검증된 동일 종료 조건에서의 보정)다. 이는 TAKT 권장 장부이며 실제 산업 회계 표준식이 아니다.

$$
\Delta J(a|s,M)=J_H(\mathrm{keep\ existing}\ M|s,M)-J_H(a|s,M).
$$

같은 평가기간에서 기존 교체를 앞당길 때 향후 교체가 취소되는지, 그대로 한 번 더 발생하는지, 새 부품도 고장나는지를 모두 처리한다. 단순히 p*C_F와 즉시 교체비를 비교하면 다음 교체비, 신규 부품 위험, 종료 시 잔존수명, 추가 qualification 시간을 생략할 수 있다. 경제비용은 기준 정책 대비 증가분으로 계산해야 하며 현 시점의 매몰비용과 새로 필요한 지출을 구분한다.

공유 setup의 예로 다른 작업의 길이 L_M, 새 작업 길이 L_a가 완전 병렬이고 독립 인력/장비가 확보되어 있다면 추가 정지시간은 max(L_M,L_a)-L_M이다. 직렬만 가능하면 L_a가 추가된다. 이는 두 극단의 일정 산술이지 보편적 PM 시간 규칙이 아니다. 반도체 소모품별 조기교체비, 정지·재인증비, 품질손실의 공개 공통 단가: **not found**.

### 7.2 인과적 진단 점수와 행동 점수의 분리

[방법/제안] 프로젝트의 이미 승인된 PM은 의사결정 이전에 존재한 기준 정책에 포함한다. counterfactual contrast의 일반적 근거: M. A. Hernán & J. M. Robins, *Causal Inference: What If* (2020), 저자 공개 사이트 https://www.hsph.harvard.edu/miguel-hernan/causal-inference-book/ . 아래 지표는 TAKT 제안이며 정비 분야 국제표준이나 논문에서 동일 점수체계를 검증한 결과는 **not found**.

| 기존 상황 | 진단 점수 | 조치·물리 해소 점수 | 증분 경제성 |
|---|---|---|---|
| AMS 전부터 동일 serial 교체 승인 및 동일 시각 실행 예정 | 원인을 독립 라벨과 비교해 채점 가능 | 기존 PM으로 해소된 사실 기록; AMS가 추가 해소한 것으로 채점하지 않음 | 실행 정책이 같으면 0; 새 분석비가 있으면 그 비용 반영 |
| AMS가 기존 PM보다 앞당김 | 원인 정답과 별개 | 기준 대비 품질위반/정지시간 감소를 쌍으로 측정 | 앞당긴 순비용 및 잔존수명 변화 포함 |
| PM 승인 있으나 다른 부품임 | 원인 정답 별도 | 동일 정비로 해소되지 않을 수 있음 | 새 작업이 feasible할 때만 비교 |
| 청소나 드레싱으로 해소 | 소모품 상태 원인과 오염 원인 구별 | 품질 회복/잠재 마모 회복을 따로 기록 | 실제 대안 비용 비교 |
| 조치 불가 또는 증분가치 음수 | 정답이면 인정 | 'action unavailable' 또는 'rational abstain' | 비용을 발생시키지 않는 결정의 결과 기록 |
| 시뮬레이션 실행 전 검증된 원인이 없음 | unknown으로 기록 | 조치 권고 보류 또는 검사 제안 | oracle이 아닌 관측에 기반한 정책으로 평가 |

같은 seed의 기준 정책과 AMS 정책의 사건·품질손실·비용을 비교한다. 소모품 교체 시 이후 소비되는 난수의 순서가 바뀔 수 있으므로 가능하다면 외생 수요/공정 교란과 부품별 latent-life 스트림을 구분한다. 정책이 사용한 진단 결과가 기존 PM으로 생성된 정보의 복제인지도 기록한다.

## 8. 경제적 교체규칙: 평균 정확도 대신 손실·자원제약

[제안/직접 도출] 한 의사결정 기간 동안 참 위험상태 D, posterior p=P(D|H_t), 교체 R/대기 W, 네 가지 비용 L(R,D), L(W,D), L(R,not D), L(W,not D)를 비교한다. H_t는 결정 시점까지 관측 가능한 이력이다.

$$
B=L(W,D)-L(R,D),\qquad E=L(R,\neg D)-L(W,\neg D).
$$

B>0, E>0이면 상태별 기대손실 비교 결과 교체 임계값은

$$
p>\frac{E}{B+E}.
$$

B는 실제 위험상태에서 교체하여 피하는 순손실, E는 정상상태에서 조기교체하는 추가 손실(모두 통화). L에 기존 PM과 이후 비용, 추가 downtime, 대체품 부족 위험을 포함해야 한다. B<=0이면 참 마모상태여도 해당 교체가 손실을 줄인다는 가정이 깨질 수 있다. 2상태·2행동으로 축약한 직접 도출이지 반도체 표준 임계값이 아니다. 경제적 근거: Nguyen et al. (2019), https://doi.org/10.1016/j.ress.2019.04.034 ; B. Liu, S. Wu, M. Xie, W. Kuo (2017), *European Journal of Operational Research* 263(3), 879–887, 고장 이전 상태/연령 의존 운영비용을 명시한 모형 https://ideas.repec.org/a/eee/ejores/v263y2017i3p879-887.html

[제안] quality 손실과 breakdown을 분리하고, quality 안전한계를 초과하는 위험은 비용 절감과 무관하게 허용하지 않는 제약으로 둘 수 있다.

$$
a^*=\arg\min_{a\in\mathcal A(s,M)} J_H(a),\qquad
P(\text{critical quality violation}\mid H_t,a)\le\varepsilon.
$$

epsilon은 고객·공정 qualification 및 위험 계약이 정할 값이고 공개 범용값은 **not found**. 레버의 선택 기준은 '원인 확률이 가장 높다'가 아니라 그 조치의 실행 가능성과 기준 정책 대비 예상 효익이다. 검사 선택은 EVSI에서 검사·지연 비용을 차감한 값으로 평가한다.

[반대 방향] 기존 기준인 모든 시드에서 경제적 손실 없음은 엄격한 합격 규칙이다. 표본에 대한 이 조건을 충족한 것과 모집단에 대해 무손실을 보장하는 것은 다르다. 반대로 조건을 만족하지 못하는 정책이라도 기대비용이 낮을 가능성은 있다. 임의로 기존 계약을 변경하지 말고 시드별 통과 결과, 평균 개선과 불확실성, 최악 손실, 품질 위반을 보조 지표로 함께 보고한다. 경제성 합격을 위해 이미 발생한 품질위반을 감추거나 고장 후 교체를 분모에서 제거하지 않는다. [내부 평가 설계 제안]

## 9. AMS에 권장하는 '실패 가능성을 인정하는' 정책군

고급 모형을 무조건 기본값으로 정하지 않는다. 정책군에 적어도 다음 경쟁자를 포함시킨다. 적용할 때는 기존 정책, 안전 제약, 비용, 허용 레버를 동일하게 맞춘다.

| 정책 | 정의 | 이 정책이 이길 조건 또는 반증 조건 |
|---|---|---|
| P0: 기존 고정 nominal cap + 기존 PM | 현재 제품 행동을 그대로 재현 | 실험의 기준팔 |
| P1: 최적화된 usage-only | age-only 위험 및 검열자료로 사용량 한계를 보정 | 증상 정보의 한계가치가 없거나 조사비가 큼 |
| P2: age + 단순 경보 gate | 경보 후 관측 재확인, 최소연령은 필요 시 적용, 안전경보 우선 | 경보가 일부 수명정보를 추가하나 잡음이 큼 |
| P3: 소모품별 belief/위험 + PM context | 위험, quality, 비용, 실제 정비 기회를 통합 | P1/P2에 대해 incremental value가 입증될 때 |
| P4: 제한적 확인검사·세정·conditioning | 명시된 가역 상태에만 대응 | 관측이 원인을 구별하거나 불필요한 교체를 피할 수 있을 때 |
| Oracle: true state 및 true cause | 연구용 정답 상한; 실제 제품 사용 금지 | P3와의 차이로 탐지·행동제약의 손실을 분석 |

출처: de Pater 2025, https://research.tudelft.nl/en/publications/optimizing-a-maintenance-strategy-by-combining-age-based-maintena/ ; Flage 2014, https://doi.org/10.1016/j.ress.2013.11.009 ; Nguyen et al. 2019, https://doi.org/10.1016/j.ress.2019.04.034 ; Zhao et al. 2025, https://doi.org/10.1016/j.ejor.2024.09.014 ; 위 정책 번호 및 통합 구조는 TAKT 제안.

P2의 최소연령 gate는 잘못된 저위험 경보를 걸러내는 후보이지, 초기 불량·안전경보를 무시하라는 규칙이 아니다. P3가 P1을 통계적으로/경제적으로 이기지 못하면 P1을 유지한다. 비용과 관측 정확도·분포가 바뀌면 다시 검증한다.

### 9.1 최소 계측 계약

[제안] consumable_instance_id, part_number, supplier_lot, equipment/chamber/site, install/remove timestamp, exposure counter 및 단위, recipe/state history, 검사 원시값·측정시각·관측가능성, symptom start, 최초 품질위반, 물리 고장, removal reason, censored flag, planned/approved/start/end PM timestamps, replacement/clean/dress/adjust type, part/인력 가용성, 작업 전후 quality, 비용 장부를 기록한다.

관측된 사용량이 0으로 초기화되는 경우에도 소모품 교체와 카운터 리셋이 같은 사건인지 확인한다. AMS의 의사결정에는 실제 당시 dostęp 가능한 값만 전달하며 oracle event 및 true lifetime은 평가 테이블로 격리한다. 근거는 NIST의 검열자료 정의, PHM CMP 데이터의 제한, 정비 자원 통합 문헌이며 위 필드 구조는 제안이다. https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm ; https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf ; https://doi.org/10.1016/j.ejor.2024.07.002

### 9.2 최소 반증 실험

| 반증 실험 | 조작할 조건(수치 범위는 실험 설계에서 지정) | 실패 판단 |
|---|---|---|
| A. 무정보 센서 | age/운전 상태 조건부에서 wear와 독립인 sensor noise | P3가 P1보다 손실이 늘면 관측 사용의 부작용 확인 |
| B. 위양성·미탐 | 상태·연령·레시피별 observation likelihood, 의존 경보 | 불필요 교체/놓친 품질위반 증가 |
| C. 비단조 공정 | CMP startup/conditioning, filter startup, probe cleaning | 단조 RUL model의 오추정 및 premature replacement |
| D. 대체 원인 | ring 교체가 필요 없는 recipe-induced tilt, capillary force 변화, socket preload 불균일 | 동일 증상의 잘못된 소모품 지목 |
| E. 지연·PM 포화 | 승인된 정비, 부품 없음, 정비 인력 없음, H_Q<ell | 정답이어도 실행 불가; 무가치한 후보 재추천 |
| F. 모델 misspecification | 수명분포·scale 변경, 공급 lot heterogeneity, 숨은 wear 원인 혼합 | 위험 calibration 악화와 비용 증가 |
| G. 관측/검열 누출 | 기존 정책이 먼저 교체, 미고장 제거, post-PM feature | held-out serial/episode 및 시간 기준 성능 저하 |
| H. 경제 장부 | 잔존수명, 새 부품 startup, qualification, 중복 PM, 동일 평가기간 | 조기교체의 가짜 이익 또는 이중 credit 검출 |

출처 및 근거: A/B de Pater 2025 https://www.ima.org.uk/wp/wp-content/uploads/2025/08/10.19124_ima.2025.01.16.pdf ; C https://doi.org/10.3390/mi14010200 및 https://doi.org/10.2494/photopolymer.30.639 ; D https://doi.org/10.1117/12.2675473 및 https://doi.org/10.31436/iiumej.v22i2.1715 및 https://doi.org/10.31399/asm.cp.istfa2026p0229 ; E/H https://doi.org/10.1016/j.ress.2022.108341 및 https://doi.org/10.1016/j.ress.2020.106949 ; F/G https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm 및 https://doi.org/10.1109/TSM.2022.3170270 . 실험 자체는 아직 TAKT에서 수행하지 않았다.

### 9.3 평가를 바꿔야 할 항목

[제안] 기존 end-to-end funnel은 유지하되 다음 분모와 부호를 새로 기록한다.

$$
\mathrm{Precision}=\frac{TP}{TP+FP},\quad
\mathrm{Recall}=\frac{TP}{TP+FN},\quad
\mathrm{Brier}(d)=\frac1N\sum_{i=1}^N(p_{i,d}-y_{i,d})^2.
$$

TP/FP/FN은 동일한 event matching rule로 정한 경보 에피소드, p_i,d는 d 기간 내 정한 사건의 예측확률, y_i,d는 실제 0/1 결과다. Brier는 사건 상태가 확인된 관측에 대한 정의이며, 검열되면 0으로 대체하지 않는다. 원인 Top-k recall은 순위 지원 목적만 평가한다. 실제 평가 후보가 한 개라면 top-k hit를 action 성공으로 계산하지 않는다. 희소 이벤트에서는 PR 곡선과 false alarms per operating hour 또는 per component exposure를 함께 기록한다. 방법의 배경: Saito & Rehmsmeier 2015, https://doi.org/10.1371/journal.pone.0118432 ; Saxena et al. 2010, https://ntrs.nasa.gov/citations/20100039169

시드별 paired 비용차를 D_i=J_i(P0)-J_i(Pk)로 정의하면 양수는 개선이다. 총비용과 구성비용, 품질불량, 정지시간, 조기교체수, 교체 당시 실제 잔존수명(시뮬레이터 평가 전용), 예정된 PM의 단순 중복 추천 수, 실행가능 사건별 incremental resolution을 보고한다. 시드·장비·부품 이력의 상관을 고려한 반복단위를 설정하며 효과의 크기 및 불확실성을 같이 보고한다. 새로운 합격 기준은 기존 판정 계약을 대체하지 않고 별도 승인을 요한다.

### 9.4 120초 제약에서의 권장 우선순위

[제안] 첫 단계는 POMDP 풀스케일 도입이 아니다. (i) 기존 PM으로 인해 가능한 레버가 0인지를 판단, (ii) age-only baseline과 symptom likelihood를 분리, (iii) 위험·품질·증분비용으로 가능한 행동을 선별, (iv) 필요하면 정보가치가 있는 검사 선택, (v) 가장 유망한 실행 가능한 행동을 expensive what-if로 검증한다. 120초 예산 내 실제 elapsed time, timeout, 추천 누락도 기록한다. 분석 기반 순위이고 특정 장비 상위 5개를 고정하지 않는다.

근거: https://doi.org/10.1287/moor.12.3.441 ; https://doi.org/10.1016/j.ress.2019.04.034 ; https://doi.org/10.1016/j.ress.2022.108341 . 단순 근사 정책의 online 실행시간, 경제적 최적성과 고장 복구율은 TAKT의 직접 시험 전 **not found**.

## 10. 이번 조사에서 확인하지 못한 것 및 조사 한계

- Focus/edge ring, CMP pad, conditioner, dicing blade, bonding capillary, probe card, test socket, resist filter 각 개체의 run-to-failure 또는 censored population dataset과, 그 자료에 대한 Weibull shape/scale 및 신뢰구간: **not found**.
- 해당 소모품별 beta≈3을 일반 산업값으로 지지하는 대규모 현장 실측: **not found**.
- 같은 fab에서 최적 usage-only 정책과 CBM/POMDP/RUL 정책을 전향적으로 비교하고 품질·정비·downtime·예비품·재인증 비용까지 함께 공개한 재현 연구: **not found**.
- 특정 소모품의 단위 시간당 조기교체비, 품질손실액, 고장비와 공통의 경제적 risk cutoff: **not found**.
- 소모품별 사전 진단의 sensitivity/specificity 및 false alarm episode rate, 적시 조치 가능 lead time 분포, 여러 설비에서 재현된 RUL calibration: **not found**.
- 반도체 소모품 진단에서 이미 승인된 PM의 인과적 증분 credit을 본 보고서의 방식으로 채점하는 합의된 업계 표준: **not found**.
- 기존 F03 일반 보고서와 달리 정비모형의 반례, 공정 신호의 비단조성·혼동, 공개 benchmark의 라벨 제한을 우선했다. 엄밀한 체계적 문헌고찰(등록된 전수 검색/문헌선별 흐름도)은 아니다. 'not found'는 이번 공개 검색에서 확인하지 못했다는 뜻이며 자료의 부재 자체를 증명하지 않는다.
- 공개 원문/공식 초록을 열고 조사했지만 일부 ScienceDirect/IEEE 및 출판사 원문 재열람은 접근 제한·캐시 오류가 있었다. de Pater IMA 논문의 텍스트와 표는 확인했으나 PDF 스크린샷 요청은 실패했고, PHM 2016 공고의 입력열 표는 스크린샷으로도 확인했다. ISTFA 2026의 현장 수치는 공개 초록에 한정했다. 확인한 연구 결과의 독립적 실험 재현은 수행하지 않았다.
- 프로젝트 내부 0/81, 4/5 등은 사용자 질문과 프로젝트 brief의 잠정 수치다. β≈3 역시 내부 가정이다. 각 제안이 실제 AMS 구현에 맞는지 저장소 코드·실험로그 전체를 감사하거나 실행하지 않았다. 기존 일반 보고서에 포함된 일부 출처는 반대 해석을 위해 의도적으로 재사용하였다.

## 11. 최종 권고: 이 시각에서 우리 경우 달라지는 것 → 출처

| 우리 경우 바꿀 것 | 뒷받침 출처 |
|---|---|
| age-only를 단순 과거방식이 아니라 최적화된 경쟁 정책으로 유지; 경보가 무가치할 때 끄는 선택 허용 | de Pater (2025): https://research.tudelft.nl/en/publications/optimizing-a-maintenance-strategy-by-combining-age-based-maintena/ ; Zhao et al. (2025): https://doi.org/10.1016/j.ejor.2024.09.014 |
| delay-time에 불완전 검사와 조치 지연을 반영; 늦은 탐지는 품질 예방 성공이 아님 | Flage (2014): https://doi.org/10.1016/j.ress.2013.11.009 ; de Pater et al. (2022): https://doi.org/10.1016/j.ress.2022.108341 |
| β≈3을 실측 공통값으로 선언하지 않음; 교체 이유/검열 기록과 분포 민감도 시험 | NIST: https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm |
| Ring edge drift·bond shear를 단독 원인으로 금지; 대체 원인과 같은 신호의 반증 시험 | https://doi.org/10.1117/12.2675473 ; https://doi.org/10.31436/iiumej.v22i2.1715 |
| CMP pad 및 resist filter의 신규/안정화/가역 오염/비가역 마모를 분리 | https://doi.org/10.3390/mi14010200 ; https://doi.org/10.2494/photopolymer.30.639 |
| Probe/socket의 cleaning·preload·온도·실제 마모 구별; 과잉 청소 비용 포함 | https://doi.org/10.1016/j.microrel.2006.07.091 ; https://calcetalk.umd.edu/articles/abstracts/2009/ModelingIC_abstract.html ; https://doi.org/10.31399/asm.cp.istfa2026p0229 |
| VM RMSE와 진짜 원인/RUL 및 행동 성과 분리; drift와 관측가능성 검증 | https://doi.org/10.1109/TSM.2022.3170270 ; https://doi.org/10.1109/TSM.2025.3531920 ; https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf |
| 이미 승인된 PM 대비 증분 비용·해소만 인정; 조치 불가와 진단 정답을 별도 기록 | https://doi.org/10.1016/j.ress.2020.106949 ; https://doi.org/10.1016/j.ejor.2024.07.002 ; 구체 점수체계는 TAKT 제안 |
| 79초 what-if를 실행가능 행동에 쓰고, 검사 정보가치와 조치 효익을 구별; 복잡한 POMDP가 이기지 못하면 축약 정책 유지 | https://doi.org/10.1287/moor.12.3.441 ; https://doi.org/10.1016/j.ress.2019.04.034 |
