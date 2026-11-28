---
id: Q04-grok
question_id: Q04
domain: logistics
source: grok
title: 짝 비교를 몇 번 돌려야 하나 — 순차 중단 · 공통 난수 · 분산 줄이기
origin: 복귀 선택 실험(v1305) — 15짝으로는 총비용 +3.27% [−2.31, +8.82] 의 방향을 못 가림. 방향을 가리려면 50 – 70짝으로 추정
---
# Q04 · 그록 원문

- 질문: 짝 비교를 몇 번 돌려야 하나 — 순차 중단 · 공통 난수 · 분산 줄이기
- 그록 id: 20261128004849-ygx0
- 저장: 2026-11-28 10:13 KST

---

쌍체 비교의 표본 크기, 순차 검정, 순위 선택, 분산 감소, 다목적 비교의 1차 문헌을 찾아 확인하겠습니다.15쌍에서 비용 차 +3.3%의 95% 구간이 0을 포함합니다. 쌍 수는 δ(바꿔야 할 최소 비용 차) 없이는 정해지지 않고, 중간 확인은 고정표본 p가 아니라 무차별구간 순차 절차나 anytime-valid 구간으로 해야 합니다.

## 지금 15쌍이 말하는 것

보고된 구간 −2.3%~+8.8%는 정규근사와 맞습니다. 쌍체 표준편차가 평균 비용의 11%이면

\[
1.96\times 0.11/\sqrt{15}=0.0557
\]

이므로 +3.3%±5.6%포인트입니다. 0이 구간 안에 있으므로, 이 15쌍만으로 비용 차를 확정할 수 없습니다. 쌍체 t 구간은 같은 공식에서 1.96 대신 \(t_{14,0.975}\)를 쓰며, 그 분위수는 이번에 연 표에서 확인하지 못했습니다.

한 런 54초입니다. 한 쌍이 정책 2개의 런이면 직렬로 약 108초입니다.

## (a) 쌍체 표본수와 파일럿 분산

확정된 공식입니다. Julious(2004)는 교차설계의 피험자 내 표준편차 \(\sigma_w\)에 대해

\[
n=\frac{2(Z_{1-\alpha/2}+Z_{1-\beta})^2\sigma_w^2}{d^2}
\]

를 주고, 쌍체 t에서는 \(2\sigma_w^2\)를 차이의 분산 \(\sigma_d^2\)로 바꾸라고 합니다. 즉

\[
n=\frac{(Z_{1-\alpha/2}+Z_{1-\beta})^2\sigma_d^2}{\delta^2}.
\]

양측 5%에서 \((1.96+0.8416)^2=7.85\)(검정력 80%), \((1.96+1.2816)^2=10.51\)(90%)입니다. 최종 n은 이 정규근사가 아니라 비중심 t(쌍체 자유도 \(n-1\))로 반복해 맞추라고 하며, 정규근사는 그보다 조금 작습니다. ICH E9를 인용해, 탐지할 차이와 분산을 프로토콜에 적으라고 합니다.

\(\sigma_d=0.11\times\)(평균 비용)을 그대로 넣으면 (정규근사, 양측 5%):

| 목표 δ (평균 대비) | 80% | 90% |
| --- | --- | --- |
| 5% | 38쌍 | 51쌍 |
| 3.3% (지금 점추정) | 88쌍 | 117쌍 |

3.3%는 데이터에서 나온 추정이지, 미리 정한 δ가 아닙니다. 반폭만 줄이는 경우 \(n=(1.96\times 0.11/h)^2\)입니다. 지금 반폭 5.6%포인트를 절반(약 2.8%포인트)으로 하려면 약 60쌍입니다. 이것은 검정력 계산이 아닙니다.

파일럿 분산의 신뢰상한으로 n을 부풀리는 식은 이번에 연 페이지에서 확인하지 못했습니다. 15쌍의 s는 자유도 14라 그 자체로 \(\sigma\)가 아닙니다.

## (b) 반복 확인을 해도 오류가 늘지 않는 절차

확정: 고정표본 p를 데이터가 모일 때마다 보면 제1종 오류가 보장되지 않습니다. Johari, Pekelis, Walsh는 항상유효 p를, 어떤 정지시각 \(T\)에 대해서도

\[
P_{\theta_0}(p_T\le s)\le s
\]

인 과정으로 정의합니다. 혼합 SPRT(mSPRT, Robbins 1970)의 혼합우도비는

\[
\Lambda_n^H(s_n)=\int\left(\frac{f_\theta(s_n)}{f_{\theta_0}(s_n)}\right)^n dH(\theta).
\]

정규 두 스트림은 차로 줄여 같은 검정을 씁니다. 가우시안 혼합분산은 효과크기 사전분산에 맞추는 것이 \(M\to\infty\)에서 런타임을 줄인다고 하며, 유한 \(M\)에서는 혼합 선택이 성능에 영향을 줍니다. “표본 1만에서도 제1종 오류가 다섯 배까지”는 그들의 A/B 설정이지 이 물류 시뮬레이터 결과는 아닙니다. 물류 DES에 mSPRT를 쓴 수치는 못 찾았습니다. 시드별 쌍이 iid이면 그 쌍의 비용 차에 같은 정의를 적용할 수 있습니다.

신뢰수열(Howard, Ramdas, McAuliffe, Sekhon): 

\[
P(\forall t\ge 1:\ \theta_t\in CI_t)\ge 1-\alpha.
\]

임의의 정지시각에서도 성립합니다. 1-서브가우시안 스티치 경계의 한 형태는

\[
\bar X_t\pm 1.7\sqrt{\frac{\log\log(2t)+0.72\log(5.2/\alpha)}{t}}.
\]

양측 정규혼합 경계는

\[
u(v)=\sqrt{(v+\rho)\log\frac{l_0^2(v+\rho)}{\alpha^2\rho}}.
\]

이 논문은 이런 구간의 너비가, 그들이 비교한 범위에서 고정표본 CLT 구간의 두 배를 넘지 않는다고 합니다. 식 (2)는 분산이 1인 서브가우시안용입니다. 비용 차의 분산 상한은 못 찾았으므로 식 (2)를 비용에 그대로 쓰면 안 됩니다. 미지 분산 가우시안의 anytime t 구간의 닫힌 식은 이번에 연 페이지에서 확인하지 못했습니다.

그룹순차(임상시험): Lan–DeMets 소비함수로, O’Brien–Fleming형은

\[
\alpha(t)=2-2\Phi(z_{\alpha/2}/\sqrt{t}),
\]

Pocock형은 \(\alpha\ln(1+(e-1)t)\)입니다(gsDesign가 Lan and DeMets 1983을 구현한 형태). DES 출력분석의 표준으로 쓰인 사례는 못 찾았습니다. 시뮬레이션에서 연 표준 도구는 아래 KN입니다.

## (c) 정책이 3개 이상일 때

확정(Kim and Nelson 2001, ACM TOMACS): 시스템이 유한개일 때, 최선이 차선보다 적어도 δ 좋으면 선택 확률 \(\ge 1-\alpha\). δ 안의 시스템은 “좋은 시스템”으로 보장합니다. δ는 “탐지할 가치가 있는 최소 차”로 실험자가 정합니다. 초기 \(n_0\ge 2\), 이후 한 개씩 뽑아 제거하고, 하나가 남으면 멈춥니다. 공통난수(CRN)를 써도 보장이 성립하고, CRN은 차이 분산을 줄여 더 일찍 끝나게 한다고 합니다. 증명 가정은 반복 출력이 다변량 정규라는 점입니다. 한 런이 긴 유한구간 비용 하나인 이 모형에서 그 정규성은 CLT에 기댄 가정이지, 이 비용 분포에서 확인된 사실은 아닙니다.

Currie and Monks: PCS 보장이 필요하면 KN++ 같은 무차별구간 절차, 총 반복수 \(T\)가 고정이면 OCBA. KN++는 \(1-\alpha>1/k\), δ는 의사결정에 의미 있는 최소 평균 차입니다. OCBA 배분비의 인쇄 수식은 PDF 추출이 깨져 여기서 식을 적지 않습니다. 튜토리얼은 식을 Chen and Lee(2010)로 보냅니다. OCBA를 CRN과 함께 써도 보장이 유지되는지는 연 페이지에서 못 찾았습니다.

## (d) CRN 다음의 분산 감소

확정된 식(Deng, Xu, Kohavi, Walker 2013이 컨트롤 베리이트로 유도):

\[
\theta=\frac{\mathrm{Cov}(Y,X)}{\mathrm{Var}(X)},\qquad \mathrm{Var}(Y_{cv})=\mathrm{Var}(Y)(1-\rho^2).
\]

공변량이 여러 개면 \(1-R^2\). 범주형 공변량의 층화와 컨트롤 베리이트는 밀접하다고 같은 논문이 적습니다.

같은 논문의 Bing 수치(물류 DES가 아님): 질의/사용자 분산이 사전 2주면 약 50%. 진입일만 쓰면 약 9–10%, 사전 같은 지표만 쓰면 45% 넘고, 둘을 합치면 2–3%포인트가 더 줄었습니다. 이 50%를 이 시뮬레이터에 전용할 수 없습니다.

DES에서의 실증(Adewunmi and Aickelin, 제조·콜센터·크로스도킹): 컨트롤 베리이트만 세 영역 모두에서 분산이 줄었습니다. 제조에서는 지표마다 CV, AV, CRN 중 승자가 달랐고, 콜센터 자원이용률은 분산 차이가 유의하지 않았습니다(Bartlett \(p=0.995\)). 크로스도킹에서는 AV와 CV가 특히 잘 됐다고 요약만 있습니다. 퍼센트 감소량은 연 절에서 수치로 확인하지 못했습니다. 입고 물류 시뮬레이터의 \(R^2\)는 못 찾았습니다.

CRN은 짝 반응에 상관을 넣는 기법이고, 분산이 늘지 줄지는 그 모형에서 CRN을 빼고 다시 돌려야 알 수 있다고 합니다(Law and Kelton 2000을 인용). Glasserman and Yao(1992)를 인용해, CRN의 분산 감소가 보장되는 모형 부류는 제한적이라고 적습니다. antithetic variate는 모형에 따라 실패할 수 있어 파일럿이 필요하다고 합니다. 시드별 수요로 사후층화해 줄어든 비율은 못 찾았습니다. 줄이는 양은 쌍체 비용 차를 그 공변량에 회귀했을 때의 \(1-R^2\)로 이 런에서 측정하면 됩니다.

## (e) 비용과 OTIF가 반대로 움직일 때

FDA 비가역 가이드(연 PDF): \(M_2\)는 임상적으로 허용되는 최대 열등 폭이고 판단으로 정합니다. 양측 95% 구간의 해당 쪽 끝이 \(M\)보다 작으면 비가역으로 봅니다(단측 \(\alpha=0.025\)에 해당). 점추정과 구간 너비도 같이 보라고 합니다.

Julious 동등성: 귀무는 \(|\mu_A-\mu_B|\ge d\)(합집합), 대립은 \(|\mu_A-\mu_B|<d\). 실무는 각 단측을 수준 \(\alpha\)로 보는 TOST이고, \((1-2\alpha)\) 구간이 \((-d,d)\) 안에 들어오는 것과 같습니다.

다목적: Currie and Monks는 한 목표만 나은 해를 파레토 집합으로 두고, 소음이 있는 시뮬레이션 최적화의 정리로 Hunter et al.(2019, ACM TOMACS)을 지정합니다. MOCBA 배분식은 연 페이지에서 확인하지 못했습니다.

이 원장의 총비용(라인정지·지각·임금·연료·감가·재고)과 OTIF(납기 전 마감 작업지시 비율)는 사용자 정의가 다릅니다. 둘을 한 식으로 합치는 표준 계수는 못 찾았습니다. OTIF 수치는 질문에 없어 우열을 계산하지 못했습니다.

## 이 실험에 쓸 절차

1. 정책을 바꾸게 만드는 최소 상대 비용 차 δ를 표본을 더 보기 전에 정합니다. 데이터에서 δ가 나오지 않습니다. 자동차 입고 물류의 표준 δ는 못 찾았습니다.
2. 상한 \(N\)은 파일럿 \(s=0.11\times\)평균과 Julious 쌍체 식으로 잡습니다. δ=5%, 양측 5%, 검정력 80%의 정규근사는 38쌍입니다. 비중심 t로 한두 쌍 이상 커질 수 있습니다.
3. 같은 시드 쌍의 비용 차에 대해, \(k=2\)이면 Kim–Nelson(CRN 허용)으로 하나가 남을 때까지 가거나, 분산을 반영한 신뢰수열이 0을 제외하거나 \((-\delta,\delta)\) 안에 들어가면 멈춥니다. 고정표본 p로 15쌍, 30쌍을 반복 확인하는 규칙은 쓰지 않습니다.
4. 각 정책 출력에 기대값을 아는 입력(수요 총량 등)을 컨트롤 베리이트로 넣고, 쌍체 차의 \(R^2\)를 보고합니다. 줄어든 비율은 \(1-R^2\)입니다. 미리 50%로 잡지 않습니다.
5. 비용과 OTIF를 각각 쌍체 구간으로 보고합니다. 하나를 고르려면 비용을 주 지표로 두고, OTIF에는 미리 정한 허용 하락 \(M\)을 두어 구간의 나쁜 쪽 끝이 \(M\) 안인지 봅니다. 정책이 더 많으면 단일 승자 대신 파레토 집합(무차별구간은 목표마다)으로 보고합니다.

| 권고 | 근거 |
| --- | --- |
| δ를 먼저 정하고, 두 정책은 CRN 쌍에 KN 또는 신뢰수열로 중단 | Kim and Nelson 2001; Howard et al. |
| \(N\) 상한은 \(n=(Z_{1-\alpha/2}+Z_{1-\beta})^2\sigma_d^2/\delta^2\), \(\sigma_d\)는 파일럿 | Julious 2004 |
| 고정표본 p의 반복 확인은 쓰지 않고 mSPRT·항상유효 p를 씀 | Johari, Pekelis, Walsh |
| 3개 이상: PCS 보장이면 KN++, 예산 \(T\)가 고정이면 OCBA | Currie and Monks |
| 추가 분산 감소는 컨트롤 베리이트 \(1-R^2\). 비율은 이 런에서 측정 | Deng et al. 2013; Adewunmi and Aickelin |
| 비용·OTIF가 반대면 CI 대 마진, 또는 파레토 | FDA 비가역 가이드; Julious 2004; Currie and Monks |

출처:
A Fully Sequential Procedure for Indifference-Zone Selection in Simulation — http://users.iems.northwestern.edu/~nelsonb/Publications/KimNelsonKN.pdf
Time-uniform, nonparametric, nonasymptotic confidence sequences — https://arxiv.org/html/1810.08240v6
Lan-DeMets Spending function overview — sfLDOF — https://keaven.github.io/gsDesign/reference/sfLDOF.html
Hong and Nelson, Selecting the best system sequentially (IIE 2007 PDF) — http://users.iems.northwestern.edu/~nelsonb/Publications/HongNelsonAlwaysOn.pdf
Always Valid Inference: Continuous Monitoring of A/B Tests — https://arxiv.org/html/1512.04922v3
Improving the Sensitivity of Online Controlled Experiments by Utilizing Pre-Experiment Data — https://exp-platform.com/Documents/2013-02-CUPED-ImprovingSensitivityOfControlledExperiments.pdf
Currie and Monks, KN++ and OCBA tutorial (Simulation Workshop PDF) — https://www.theorsociety.com/common/Uploaded%20files/Simulation-Workshop/SW21/doiorg1036819sw21004.pdf
Tutorial in Biostatistics: Sample sizes for clinical trials with Normal data — https://eprints.whiterose.ac.uk/id/eprint/145474/1/Julious%20Sample%20sizes%20for%20clinical%20trials.pdf
Non-Inferiority Clinical Trials (FDA guidance PDF) — https://www.fda.gov/media/78504/download
Investigating the Effectiveness of Variance Reduction Techniques in Manufacturing, Call Center and Cross-Docking Discrete Event Simulation Models — https://arxiv.org/pdf/1305.7424
