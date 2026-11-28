---
id: Q04-webgpt-adjacent
question_id: Q04
domain: logistics
source: webgpt-adjacent
title: 짝 비교를 몇 번 돌려야 하나 — 순차 중단 · 공통 난수 · 분산 줄이기
origin: 복귀 선택 실험(v1305) — 15짝으로는 총비용 +3.27% [−2.31, +8.82] 의 방향을 못 가림. 방향을 가리려면 50 – 70짝으로 추정
---
# Q04 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 비싼 짝지은 시뮬레이션 실험을 언제 끝낼 것인가 — 임상시험, 온라인 배달, 머신러닝, 제어·OR, 의료경제 및 공학 불확실성 정량화에서의 전이

조사 기준일: 2026-11-29. 일반 채팅에서 직접 웹 검색을 수행했다. Deep Research 미사용.

## 0. 범위 및 판정 표시

기존 일반 조사 [Q04/webgpt.md](https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q04/webgpt.md) (master, blob 5a632de1b9fb711f6d198487d6c314529e029842)를 먼저 읽었다. 그 문서의 고전적 paired-t, CRN, KN/OCBA, CUPED, 기본 confidence sequence(CS)와 비열등성 설명을 반복하는 대신, 다른 분야가 실제로 무엇을 자동화하고 어떤 조건에서 연구를 중단하는지, 2021–2026년에 추가된 이론과 반례를 중심으로 조사했다. 필수 공식을 비교의 기준으로만 다시 제시한다.

표시: **확립** = 명시된 가정하의 수학적 결과 또는 표준 정의; **사례** = 문헌의 특정 실험 또는 기업 자체 보고; **제안** = TAKT 물류판에 대한 전이 설계로서 외부 연구가 직접 검증한 것은 아님; **not found** = 이번 검색에서 검증 가능한 근거 미확인. 논문은 저자, 연도, 게재처 및 URL을 병기한다. 검색 엔진에서 확인한 출판사 본문 일부·초록 및 공개 원문을 사용했으며, 일부 출판사의 직접 열기는 403/429 또는 캐시 오류였다. 그런 경우 확인 가능한 초록/본문 발췌만 사용했으며 미확인 세부 성능은 추정하지 않았다. 2021–2026년 문헌을 중심으로 선별한 서술형 조사이지 체계적 전수 문헌고찰은 아니다.

### 핵심 결론

1. **최소 표본수를 찾는 문제에서 실험 운영 시스템을 설계하는 문제로 바꾼다.** 임상시험은 pilot의 불확실성, 온라인 실험은 중간 열람, OR은 후보 간 자원배분, 의료경제는 추가 정보의 가치까지 각각 분리한다. 이들을 하나의 판정 계약으로 연결해야 한다. 근거: Ying 등(2025), BMJ https://doi.org/10.1136/bmj-2024-083405 ; Huang·Tang(2022), DoorDash https://careersatdoordash.com/blog/meet-dash-ab-the-statistics-engine-of-experimentation-at-doordash/ ; Vervaart(2024), Medical Decision Making https://doi.org/10.1177/0272989X241279459 .
2. **현재 15쌍은 탐색 자료로 봉인하고 새 독립 시드에서 확인하는 것이 우선이다.** 이미 보고 판단한 +3.3%를 실제 효과로 가정해 표본수를 고르는 대신, 판정 계약의 경계와 구별하려는 대안 사이의 거리를 사용한다. pilot SD 11%를 고정 가정한 단측 5%, 검정력 80%에서 경계까지 3%p 거리이면 85쌍, 2%p이면 189쌍, 1%p이면 750쌍이다. 이는 새 독립 확인 표본의 고정 표본 참고값이며 순차설계의 보장된 중단 시점이 아니다. 아래 §2에 계산법 및 보수적 분산 계획을 제시한다.
3. **공동 채택 조건과 개별 유의성 발표를 구분해야 한다.** 비용 비열등 AND 정시율 우월(또는 비열등)의 단 하나의 공동 채택 결정에는 교집합-합집합 검정(IUT)을 적용할 수 있어 각 성분에 동일한 단측 α를 써도 전체 잘못된 채택 확률을 α 이하로 통제할 수 있다. 반면 두 지표의 동시 신뢰영역, 각각의 독립적 성과 주장, 여러 정책 중 성공 사례 선택에는 다중성 제어가 필요하다. 근거: FDA(2022) https://www.fda.gov/regulatory-information/search-fda-guidance-documents/multiple-endpoints-clinical-trials .
4. **분산감소의 가장 가까운 산업 사례는 DoorDash의 배달 실험이다.** CUPED/CUPAC 도입 후 필요한 표본수가 일반적으로 10–20% 감소했다고 기업이 보고했다. Meta의 MLRATE는 별도의 A/A 실험에서 무조정 대비 70% 초과 분산감소를 보고했다. 그러나 CRN 적용 후 남은 짝차에서의 추가 감소율은 전혀 다른 문제다. 우리 판에서 같은 수치를 기대한다는 근거는 not found. https://careersatdoordash.com/blog/meet-dash-ab-the-statistics-engine-of-experimentation-at-doordash/ ; https://arxiv.org/abs/2106.07263 .
5. **새로운 방법이 있다고 해서 장부 정의 문제는 사라지지 않는다.** 내부 자료에서 종료 미완료 작지의 지각 비용 누락이 의심되므로 장부 버전과 대상 작지 집합을 고정하고 확인한다. 분산을 줄여도 잘못 정의된 목적함수의 편향은 고칠 수 없다. 이는 사용자 제공 프로젝트 정보에 대한 설계 판단이다. 현 장부의 코드/원시 짝자료는 이번 작업에서 직접 검증하지 않았으므로 not found.

## 1. 이웃 분야가 푸는 문제와 우리 문제의 대응

내부 잠정 관측(사용자 제공 및 2026-11-28 프로젝트 브리프): 자동차 인바운드 물류, 30초 틱, Leipzig 24,780틱(약 8.6일); 기준 대비 새 배차의 비용 +3.27% [−2.31%, +8.82%], 정시율 +3.06%p [+2.07, +4.11], 15쌍. 1회 실행 약 54초. Leipzig 외에도 Škoda, Mikawa, Asan, Spartanburg 판이 있다. 이 수치들은 출판된 실측이 아니라 내부 잠정값이며 일반 조사의 기록도 참조할 수 있다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q04/webgpt.md .

| 분야/유사 문제 | 최근 접근 | 전이 가능한 것 | 그대로 전이하면 안 되는 것 |
|---|---|---|---|
| 임상시험: 비싼 환자 모집, 중간 분석, 복수 필수 지표 | pilot variance 불확실성, group-sequential, 공동 필수 endpoint | 최대 예산, 오류율, 조건부 재설계, 공동 채택 | 환자 수 권장값, 임상 마진, 치료효과 추정 모형 |
| 온라인 배달 및 A/B: 주문시간·사업 KPI의 분산이 큼 | Dash-AB, CUPAC, mSPRT | 통계 엔진·실험 계약 분리, 외생 입력 예측, 지속 모니터링 | 실제 고객 switchback의 군집 표준오차를 독립 시드에 그대로 적용 |
| ML/RL: 여러 과제, 적은 seed, 큰 실행비 | 과제별 층화 부트스트랩, 성능 프로파일, IQM | 시드별 산점도, 판별 보고, 탐색과 확인 분리 | IQM을 평균 비용의 대체 목적함수로 무단 사용 |
| OR/제어: 여러 대안의 noisy 성능, 제약 만족 | CRN Bayesian optimization, constrained best-arm, contextual R&S | 후보별 정보가치 배분, 불가능 후보 제거 | 독립 arm 가정의 알고리즘에 CRN 자료를 무비판 대입 |
| 공학 UQ: 느린 고충실도 모형 | approximate control variates, 다중 출력 결합 | 저비용 물류 근사 모델을 보조변량화 | 근사 모델을 실제 DES 판정값으로 교체 |
| 의료경제: 정보의 가치와 연구비 | EVSI/ENBS | 더 실행하는 가치와 실행 비용 비교 | 가치·도입기간·현금 비용 없이 수치 자동 결정 |

출처(위 행 순서): Ying 등(2025) https://doi.org/10.1136/bmj-2024-083405 ; FDA(2022) https://www.fda.gov/regulatory-information/search-fda-guidance-documents/multiple-endpoints-clinical-trials ; Huang·Tang(2022) https://careersatdoordash.com/blog/meet-dash-ab-the-statistics-engine-of-experimentation-at-doordash/ ; Agarwal 등(2021) https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; Pearce 등(2022) https://doi.org/10.1287/opre.2021.2208 ; Yang 등(2025) https://doi.org/10.1016/j.automatica.2025.112223 ; Li 등(2026) https://doi.org/10.1016/j.ejor.2025.08.042 ; Dixon 등(2024) https://doi.org/10.1137/23M1607994 ; Vervaart(2024) https://doi.org/10.1177/0272989X241279459 .

## 2. 임상시험·실험계획: pilot을 계획 정보로 사용하되 분산의 불확실성을 가격에 반영한다

### 2.1 2025년 BMJ 지침이 추가하는 내용

Xiangji Ying, Kenneth E. Freedland, Lynda H. Powell, Elizabeth A. Stuart, Stephan Ehrhardt, Evan Mayo-Wilson (2025), “Determining sample size for pilot trials: a tutorial,” BMJ 390:e083405. https://www.bmj.com/content/390/bmj-2024-083405 ; https://doi.org/10.1136/bmj-2024-083405 . 이 방법론 지침은 external pilot에서 효과크기 점추정은 본시험 설계의 근거로 부적합하고, 분산은 추정할 수 있지만 작은 pilot의 불확실성을 반영해야 한다고 설명한다. 예를 들어 분산의 80% 또는 95% 단측 상한을 설계에 이용하는 방법 및 본시험 power를 높여 계획하는 방법을 제시한다. 12명 또는 35명/군 등은 그 논문의 임상 설계 조건이지 자동차 시드 수의 규칙이 아니다. 외부 pilot과 본시험을 구분하며, internal pilot에는 별도의 방법이 필요하다. 재현 자료: https://github.com/xiying5/PilotSize .

**전이:** 현재 시드는 정책과 장부 진단 및 분산 추정에 사용한다. +3.27%의 방향을 고른 후 그 수치 자체를 진실로 삼지 않는다. 15쌍은 모집단 표준편차의 정밀한 측정이 아니며, 판정 경계에서 구별해야 하는 거리 g를 정하고 분산 민감도 표를 제공한다.

### 2.2 경계 중심으로 표본수 재정의

한 쌍 i의 기준·새 비용을 C0_i, C1_i, 고정 양의 기준비용을 B라 한다. d_i=(C1_i−C0_i)/B는 무차원이고, 0.01은 기준비용의 1%p에 해당한다. θ=E[d_i]. 비용 상한 m_C를 넘지 않음을 보이려면 H0:θ≥m_C, H1:θ<m_C. 계획 대안 θ_a<m_C에서 g=m_C−θ_a>0이다. 양측 우월성 탐색에서는 g=|θ_a−θ_0|로 바뀐다.

$$
n_z=\left\lceil \frac{(z_{1-\alpha_*}+z_{1-\beta})^2\sigma_d^2}{g^2}\right\rceil,\quad
\alpha_*=\alpha\ (\mathrm{one\ sided}),\ \alpha/2\ (\mathrm{two\ sided}).
$$

단측 검정의 정확한 정상모형 power는 다음 식을 만족하는 최소 정수 n을 찾는다(유리한 방향으로 부호 반전).

$$
\Pr\{T_{n-1,\lambda}>t_{1-\alpha,n-1}\}\ge 1-\beta,\quad
\lambda=\sqrt n\,g/\sigma_d.
$$

T는 비중심 t, σ_d는 짝차의 모집단 SD, α는 잘못된 채택 확률의 목표 상한, β는 지정 대안에서의 제2종 오류. 두 팔의 SD를 각각 넣는 독립 2표본 계산은 맞지 않는다. 고전식 및 선행 조사: Chow 등(2002), Journal of Biopharmaceutical Statistics, https://scholars.duke.edu/publication/690257 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q04/webgpt.md . 최근 pilot 적용: Ying 등(2025) 위 BMJ.

정밀도 목적이면 n≈(z_(1−α/2)σ_d/h)^2, h는 원하는 양측 구간 반폭. 검정력의 g와 구간 폭 h는 서로 다른 요구다. 기준 비용이 데이터에서 추정되는 경우 ratio-of-means 목표 θ_R=E[C1]/E[C0]−1를 직접 추론할 수 있다. 특히 고정된 비용 마진 m_C에 대해 E[C0]>0이라면

$$
\theta_R < m_C\quad\Longleftrightarrow\quad
E[C1-(1+m_C)C0]<0.
$$

따라서 비율 전체 구간을 추정하지 않고도 경계 판정용 짝차 Z_i(m_C)=C1_i−(1+m_C)C0_i를 정의할 수 있다. **제안/대수적 유도:** 이 고정 경계에 대한 평균 검정을 활용한다. 다만 이 경우 11%가 바로 Z의 SD인지는 원자료에서 재계산해야 한다. 비율 보고에는 NIST Ratio of Means Confidence Interval https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/ratimean.htm 참조.

### 2.3 pilot 분산 상한을 이용한 계획 (재현 계산)

정규 독립 짝차에서 자유도 ν=n0−1=14, s=0.11. 단측 신뢰수준 γ의 SD 상한:

$$
\sigma_U(\gamma)=s\sqrt{\nu/\chi^2_{1-\gamma,\nu}}.
$$

γ=0.80: 0.13377, γ=0.90: 0.14747, γ=0.95: 0.16057. 이는 가정하의 단측 상한이지 확정된 분산 제한이 아니다. 80% 상한 계획이 무조건 80% 확률로 목표 power를 달성한다는 뜻도 아니다. 원리: Ying 등(2025) https://doi.org/10.1136/bmj-2024-083405 .

| 경계와 설계대안의 거리 g | SD 11%, 단측 α=.05, 80% power | SD 13.38%(pilot 80% 상한), 같은 조건 | SD 11%, 단측 α=.025, 80% power | SD 13.38%, 단측 α=.025, 80% power |
|---:|---:|---:|---:|---:|
| 1%p | 750 | 1,108 | 952 | 1,407 |
| 2%p | 189 | 278 | 240 | 354 |
| 3%p | 85 | 125 | 108 | 158 |
| 5%p | 32 | 46 | 40 | 59 |

수치는 사용자 입력에 대한 자체 계산(비중심 t, 정수 탐색, 탈락 없음). α=.025 열은 예를 들어 두 방향/지표의 별도 주장에 오류 예산을 나눌 때의 비교용이고 의무 분할이 아님. 기존 15쌍을 external pilot로 두면 위 n은 모두 **새로운 확인 쌍 수**다. 15를 빼지 않는다. 독립적인 확인 표본의 설계 후 순차 방식을 사용한다면 그 방식의 power와 최대 표본수를 별도 검증해야 한다.

재현 알고리즘(Python/SciPy, 이번 계산에 실제 사용한 비중심 t 식):

~~~python
from scipy.stats import chi2, nct, t
from math import sqrt
s = .11
s_upper = s*sqrt(14/chi2.ppf(.20,14))
def n_pairs(g, sd, alpha=.05, power=.80):
    return next(n for n in range(2, 100000)
                if nct.sf(t.ppf(1-alpha,n-1), n-1, sqrt(n)*g/sd)>=power)
for g in [.01,.02,.03,.05]:
    print(g, [n_pairs(g,sd,a) for sd in [s,s_upper] for a in [.05,.025]])
~~~

54초/팔, 두 팔 직렬 108초/쌍(추가 오버헤드 제외). 85쌍 2.55시간, 125쌍 3.75시간, 189쌍 5.67시간, 278쌍 8.34시간, 750쌍 22.50시간. 동시 실행 시 이상적 wall time 절반, 기준 캐시 재사용 시 새 팔만의 실행 시간도 절반이지만 CPU 자원량·캐시 적격성은 다르다. 실제 병렬 효율/캐시 적격 여부: not found. 새 판정 계약이 5% 비용 상한이고 설계대안이 +3%라면 g=2%p인 예시가 된다. 이것은 마진 추천이 아니다.

**수치 검산 주의:** s=.11, n=15인 통상 짝 t 95% 구간 반폭은 t_(.975,14)×.11/√15≈6.09%p인데 제공된 구간의 반폭은 약 5.55%p다. 후자가 동일 t 계산이라면 s≈10.02%. 반올림, 다른 분모, 부트스트랩 등 원인은 not found. 원시 15개 짝차와 사용한 추정량·CI 알고리즘을 확보해 대조해야 한다. 11% 계획 표는 명시된 입력을 그대로 사용하였다.

## 3. 통계·온라인 실험: 중간 열람과 실험 중단을 분리한다

### 3.1 2022년 실제 배달 플랫폼

Caixia Huang, Yixin Tang (2022-05-24), “Meet Dash-AB: The Statistics Engine of Experimentation at DoorDash,” DoorDash Engineering. https://careersatdoordash.com/blog/meet-dash-ab-the-statistics-engine-of-experimentation-at-doordash/ . 회사 자체 기술 문서로, 고정 표본 t-test와 mSPRT 기반 순차검정의 선택, ratio metric 처리, 분산감소, 데이터 검증과 표본수 계산을 하나의 통계 라이브러리에 통합했다. 해당 산업에서 실제 도입된 사례이며 임의의 데이터 분포에 대한 mSPRT 보장 증명은 아니다.

**제안:** TAKT의 배차 엔진과 별도로 실험 분석기를 둔다. experiment_id, estimand_id, ledger_version, arm_hash, seed_manifest, seed_pair, outcome_schema, analysis_method, alpha, power_target, margin, max_budget, look_history를 분리 저장한다. UI에서 중간 값을 보여주는 기능과 확정 채택 버튼의 근거를 구분한다. 중간 보고가 자유롭다는 사실만으로 최종 유의성 판단이 자유로운 것은 아니다.

### 3.2 Group-sequential: 진행 중인 계산과 무용성 중단

고전 Pocock, O'Brien–Fleming, Lan–DeMets는 기존 일반 조사에 있다. 여기서 임상 운영과의 연결만 추가한다. 누적 정보 비율 u_j=I_j/I_max, I_j≈n_j/σ²(동일 분산일 때). 단측 누적 α-spending A(u)=1−Φ(z_(1−α)/√u)는 O'Brien–Fleming형 spending 예시로 A(0)=0,A(1)=α. 경계 b_j는 정규 독립증분 모형에서 다음을 만족하게 공동 계산한다.

$$
P_0\big(\exists l\le j:Z_l\ge b_l\big)=A(u_j),
\quad \mathrm{Corr}(Z_i,Z_j)=\sqrt{u_i/u_j}\ (i\le j).
$$

A(u_j) 자체를 단일 look p-value 임계로 사용하면 안 된다. 기본 출처: Lan, DeMets(1983), Biometrika, https://doi.org/10.1093/biomet/70.3.659 . 실제 구현 안내: rpact의 그룹순차·futility 예제 https://www.rpact.org/vignettes/getting-started/rpact_step-by-step_tutorial/ . rpact의 두 독립군 표본 예제 수치를 그대로 짝차 표본수로 쓰지 않는다.

조건부 검정력(CP)은 특정 대안 θ_a를 가정하고, 이미 본 정보에서 남은 계획 표본으로 최종 경계를 통과할 확률이다. 단순 정상모형에서 유리한 차이 X, 알려진 σ, 누적 합 S_n, 마지막 한 번의 검정만 고려하면

$$
CP_{\theta_a}=1-\Phi\left(\frac{z_{1-\alpha}\sigma\sqrt N-S_n-(N-n)\theta_a}{\sigma\sqrt{N-n}}\right).
$$

이는 정의에서 유도한 예시이며 여러 중간 경계의 crossing 확률과 다르다. CP가 낮다고 효과가 없다는 증명은 아니다. 무용성(futility) 중단을 두면 실제 power도 달라질 수 있으므로 그 경계를 명시해 설계 power를 재계산해야 한다. 출처: rpact 위 문서. 2025년 반복 측정 및 지연 endpoint의 group-sequential 설계 튜토리얼 https://pubmed.ncbi.nlm.nih.gov/40514767/ 은 중단 판단 후에도 이미 진행 중인 환자의 자료가 도착하는 문제를 다룬다. 우리 사례에선 병렬 worker가 먼저 끝낸 결과만 취하면 실행시간과 비용의 상관에 의해 선택될 수 있다. **제안:** look은 seed index로 확정된 완전한 배치가 모두 종료한 시점에 실행하고, pending run은 사전에 정한 규칙대로 처리한다. 실패 실행을 임의 제외하지 않는다.

### 3.3 2024–2026년의 순차추론 발전: 모형별 보장 차이

CS는 P(모든 n에서 θ∈C_n)≥1−α. e-process E_n은 H0에서 임의 중단시간 τ에 E_0[E_τ]≤1인 비음수 증거 과정으로, P_0(sup_n E_n≥1/α)≤α. 일반 mSPRT는 대립가설 혼합 likelihood ratio E_n=∫∏_i f_θ(x_i)/f_0(x_i) dπ(θ). 알려진 σ의 iid 정규 평균에서 θ_0=0, θ~N(0,v²)인 양측 혼합이면 (직접 정규적분으로 유도)

$$
E_n=\frac{1}{\sqrt{1+nv^2/\sigma^2}}\exp\left\{\frac{v^2 S_n^2}{2\sigma^2(\sigma^2+nv^2)}\right\},\qquad S_n=\sum_i X_i.
$$

E_n≥1/α이면 point null 기각. 이 식은 비용 비열등의 복합 귀무에 양측 그대로 쓸 수 없으며 단측 검정 또는 CS의 역검정을 사용한다. v는 대립 혼합의 scale이지 경제적 마진이 아니다. 정규·알려진 σ 가정에서 산출되는 예시이고 현재 pilot s를 σ 대신 넣으면 보장되지 않는다. 고전 비교 자료 Johari, Koomen, Pekelis, Walsh(2022 권호, 2021 온라인), Operations Research 70(3), https://doi.org/10.1287/opre.2021.2135 .

| 최근 연구 | 확인된 새로운 내용 | 우리 판에서 조건/한계 |
|---|---|---|
| Grünwald, de Heide, Koolen (2024), JRSS B 86:1091–1128, Safe Testing | 복합 귀무·nuisance parameter를 고려한 e-value와 조건부로 유효한 증거의 연결, one-sample safe t-test | 독립 pilot 뒤 새로운 버전 확인에 적합한 이론; 임의의 모델/판을 뒤섞어 곱하지 않는다. https://doi.org/10.1093/jrsssb/qkae011 |
| Waudby-Smith, Arbour, Sinha, Kennedy, Ramdas (2024), Annals of Statistics 52:2613–2640 | time-uniform CLT, asymptotic CS | 약한 조건 아래 유용하지만 15쌍에서 유한표본 95% 보장은 아니다. https://doi.org/10.1214/24-AOS2408 |
| Wang, Ramdas (2025), Sequential Analysis 44:56–110 | 미지 분산 정규 평균에 대한 새 sequential t-test/CS; 축소 filtration의 test martingale 및 전체 자료 filtration의 e-process 구별 | iid 정상 짝차라는 가정이 맞을 때 pilot 분산을 알려진 값으로 속이지 않고 사용할 후보. https://doi.org/10.1080/07474946.2024.2428245 ; https://arxiv.org/abs/2310.03722 |
| Koning, van Meer (2026), JRSS B 88:1366–1384 | terminal test에서 순차 test를 유도; 최종 N에서 기존 z/t-test와 일치하는 [0,1]값 검사, 조건부 유의수준으로 연장 | 고정 최대 N이 있는 연구 루프에서 평가할 가치가 있음. 임의 시점의 동일 power를 보장하거나 일반 t-test를 반복해도 된다는 뜻은 아님. https://doi.org/10.1093/jrsssb/qkag050 |
| Cook, Mishler, Ramdas (2024), CLeaR/PMLR 236:1033–1064 | 적응적 처리배정의 AIPW 추론과 순차 구간 | 고가 arm 선택이 적응적으로 변할 때 관련, 현재 항상 A/B 두 팔을 실행하는 구조에는 배정 propensity 조정 불필요. https://proceedings.mlr.press/v236/cook24a.html |

Koning–van Meer의 유도식은 단순 귀무 P0에서 terminal test φ_N∈[0,1], E_0φ_N≤α일 때 φ'_n=E_0[φ_N|F_n]. 이 과정은 null 하 martingale이고 선택된 τ≤N에 E_0φ'_τ≤α. τ에서 이 값을 무조건 “유의함”으로 선언하는 방식이 아니다. [0,1]값을 randomized test로 해석하거나 조건부 후속 검정 유의수준으로 활용한다. 논문 코드: https://github.com/nickwkoning/free_anytime_validity . 실제 우리 엔진에 대한 검정력/오류율 검증 결과 not found.

### 3.4 최소 구현: 오류 예산을 직접 나누는 검증 가능한 fallback

**제안, 확립된 union bound에서의 유도:** 새 확인 단계에서 사전 선언한 look j=1,2,…마다 w_j=6/(π²j²), α_j=αw_j를 부여한다. 각 시점의 단측 upper CI U_j가 P(θ>U_j)≤α_j를 만족하면

$$
P(\exists j:\theta>U_j)\le\sum_{j=1}^\infty\alpha_j=\alpha.
$$

따라서 U_j<m_C에서만 비용 통과를 선언할 수 있다. 고정 look 시점의 t 구간 U_j=\bar d+t_(1−α_j,n_j−1)s_d/√n_j는 iid 정상 짝차일 때 정확하다. 데이터 의존적 look의 고정 표본 구간에 그대로 적용하지 말고 가능한 n마다 α_n을 정하거나 look n_j를 사전 고정한다. 유한 한계 L≤d≤U를 코드로 증명한다면 정규성 없이 Hoeffding 부등식에 기반한 상한

$$
U_j^{H}=\bar d+(U-L)\sqrt{\frac{\log(1/\alpha_j)}{2n_j}}
$$

도 사용 가능하다. 출처: Hoeffding(1963), JASA https://doi.org/10.1080/01621459.1963.10500830 ; 시간균일 추론의 현대 연구 https://doi.org/10.1214/20-AOS1991 . 비용 상한의 경우 finite horizon만으로 랜덤 수량의 유한 상한이 자동 확보되는 것은 아니다. generator와 최대 수량, 미완료 비용 정의까지 확인해야 한다. empirical max는 확률 1의 범위가 아니다. 상한이 너무 넓으면 위 구간은 실용성이 낮으므로 pilot 결과로 비교만 하고 검증된 더 강한 CS를 도입한다. 전체 비용의 엄밀한 L,U 및 분산 상한은 not found.

이 fallback은 최적은 아니지만 오류율 회귀테스트의 기준 구현으로 적합하다. alpha-spending의 더 효율적인 공동 경계나 bounded betting CS는 이를 대체 가능하다. 기존 15쌍을 사후에 가장 유리한 경계 선택에 사용하고 같은 15쌍의 성공을 확정 검정으로 세는 것은 막는다. 파일럿이 독립인 새 확인 단계부터 사전 선택한 방법을 시작한다.

## 4. OR와 제어·ML: 후보가 늘어나면 목표를 명시한 예산 배분 문제로 변한다

### 4.1 KN, OCBA 및 새로운 샘플링의 비교

고전 기준: Kim·Nelson(2001), ACM TOMACS 11:251–273, KN https://users.iems.northwestern.edu/~nelsonb/Publications/KimNelsonKN.pdf ; Chen, Lin, Yücesan, Chick(2000), Discrete Event Dynamic Systems 10:251–270, OCBA https://seor.vse.gmu.edu/~cchen9/ocba.html . 최소화의 IZ 계약은 진짜 최선 b와 다른 후보 j의 평균 비용 격차 μ_j−μ_b≥δ인 경우 P(선택=b)≥1−α. KN은 고정된 초기 표본에서 짝차 분산 S²_ij를 추정하고 순차 screening한다. CRN을 허용하는 경우 동일 seed index의 공분산을 이용한다. 고전 독립 arm·동일 단가 OCBA는 δ_i=μ_i−μ_b>0, 표준편차 σ_i에서

$$
\frac{n_i}{n_j}\approx\frac{\sigma_i^2/\delta_i^2}{\sigma_j^2/\delta_j^2}\quad(i,j\ne b),\qquad
n_b\approx\sigma_b\sqrt{\sum_{i\ne b}n_i^2/\sigma_i^2}.
$$

이는 점근적 배분 근사이지 KN의 유한표본 PCS 계약과 동일하지 않으며 CRN의 공분산이나 실행단가 차이를 자동으로 처리하지 않는다. δ=0 근처에서 plug-in 배분은 불안정할 수 있다. 기존 조사 링크: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q04/webgpt.md .

### 4.2 2021–2026의 전이 후보

| 논문 | 발견/보장 범위 | 전이 판단 |
|---|---|---|
| Camilleri, Xiong, Fazel, Jain, Jamieson (2021), NeurIPS, Selective Sampling for Online Best-arm Identification | linear observation model에서 들어오는 후보 측정을 취할지 기다릴지 선택 | 저비용으로 seed의 입력 특징을 볼 수 있을 때 정보가 큰 시드를 우선 탐색한다는 아이디어. 그 시드만으로 모집단 평균을 추정하면 선택편향 위험. https://proceedings.neurips.cc/paper_files/paper/2021/file/5c333c4ffd55c7a3576e6a614d81af82-Paper.pdf |
| Pearce, Poloczek, Branke (2022), Operations Research 70:3457–3472 | seed를 명시적으로 GP 입력에 포함한 knowledge-gradient CRN, 기존 seed 재사용과 새 seed의 선택 | 연속 배차 레버 조정에 유용; 학습용 seed 과적합 방지의 독립 검증은 여전히 필요. https://doi.org/10.1287/opre.2021.2208 ; https://wrap.warwick.ac.uk/id/eprint/157808/ |
| Li, Fan, Hong (온라인 2024, 권호 2025), Management Science 71:1238–1259 | 대규모 후보의 greedy/explore-first sampling이 특정 격차 가정에서 후보 수 k에 선형 차수의 sample optimality | 후보가 매우 많을 때 탐색비 절감. 격차가 거의 0인 두 정책의 확정이나 정해진 유한표본 PCS 보장이 아님. https://doi.org/10.1287/mnsc.2023.00694 ; https://arxiv.org/abs/2303.02951 |
| Wang, Xu, Branke, Hu, Chen (2025), EJOR 322:121–132 | 실제 의사결정이 두 단계인 R&S의 2S-OCBA, 2S-EVI; consistency | 예비 정책 선택 후 운용 단계별 결정이 있을 때 탐색 후보. 단지 look을 두 번 한다는 뜻과 다름. https://doi.org/10.1016/j.ejor.2024.11.005 |
| Yang, Gao, Li, Wang (2025), Automatica 176:112223 | stochastic constraint가 있는 best arm identification에 Thompson sampling, posterior convergence의 점근적 최적성 | 비용 최소화 + 정시율 하한이라는 구조와 유사. finite-sample frequentist 안전 보장으로 해석 금지. https://doi.org/10.1016/j.automatica.2025.112223 |
| Li, Chew, Li, Yücesan, Chen (2026), EJOR 328:862–876 | 연속 context에 대해 대안별 quadratic 성능 모형 및 Bayesian myopic sampling, 점근 consistency; 의료·농업 적용 예 | 여러 판별로 다른 최선 정책을 찾는 문제와 유사. 판 ID나 도로망 유형을 근거 없이 연속 quadratic 좌표로 바꾸면 안 됨. https://doi.org/10.1016/j.ejor.2025.08.042 |

Pearce 등의 목적함수는 x=정책 레버, s=확률 시나리오라면 min_x E_s[C(x,s)]이다. 새 seed s'는 모집단 평균에 대한 정보, 기존 seed는 대응차와 시나리오 효과에 대한 정보를 준다. knowledge gradient는 한 번 더 평가할 때 기대되는 최선 posterior 평균의 개선을 선택 기준으로 삼는다. 이 원리를 이용해 탐색에서 비싼 정책·seed 조합을 우선 정할 수 있다. 다만 모형이 틀리면 그 posterior 확신은 실제 오차율을 보장하지 않으므로 확인 실험은 별개로 둔다. 출처: https://doi.org/10.1287/opre.2021.2208 .

### 4.3 실험 관리의 두 루프

**제안:** 발견 루프에서만 OCBA/GP/greedy를 사용하고, 판정 루프에서는 후보와 기준의 동결된 완전 짝을 사용한다. k개 후보를 동시에 확정하려는 경우 모든 살아있는 후보를 같은 seed block에서 실행하거나 pairwise inference가 가능한 상관 구조를 설계한다. 보수적인 다중 비교 baseline은 k(k−1)/2개의 양측 CS(혹은 기준 대비 k−1개)에 α를 사전 배정하는 것. 한 후보 i의 비용보다 j의 비용이 허용 격차 δ 이상 낮다는 사실이 동시 비교 구간으로 확인될 때 i를 제거한다. 불확실한 후보는 계속 유지. 제약이 있는 경우 i의 정시율 열등이 확인되면 그 후보를 별도로 제거한다. 비용상 열등하더라도 대체 후보의 제약 충족이 확인되지 않았으면 무조건 제거하지 않는다. 이 설계는 KN 구현이라고 부르지 않는다. 동시 CI/CS에서 유도한 단순 screening baseline이다.

후보별로 다른 예산, 공통 seed의 부분 관측, 복합 제약, 비정규 장부에 동시에 적용되어 유한표본 PCS를 보장하는 당사와 동일한 구현 및 벤치마크 수치: not found. 위 최신 논문은 서로 다른 가정의 연구이므로 혼합해서 하나의 보장으로 주장하지 않는다.

## 5. 분산감소: 배달, 대규모 A/B, 금융, 공학 시뮬레이션에서 실용적으로 무엇을 가져올 것인가

분산은 비용의 각 팔이 아니라 이미 CRN을 적용한 짝차 D의 분산을 대상으로 최적화한다. 다음 식들은 직접 유도할 수 있는 기본식과 인용된 방법론의 전이이다.

### 5.1 CUPAC/MLRATE: 결과를 잘 예측하는 것과 정책 차이를 잘 예측하는 것은 다르다

Jeff Li(2020, 도입 선례), DoorDash Engineering, CUPAC https://careersatdoordash.com/blog/improving-experimental-power-through-control-using-predictions-as-covariate-cupac/ . 배달 준비·운송시간 ASAP의 offline switchback 시뮬레이션에서 5초 변화를 80% power로 검출할 때 무조정 대비 평균 약 40%의 필요 실험기간 감소, 대안 통제법 대비 15–20% 개선을 보고했다. 최신 운영 보고인 Huang·Tang(2022) 위 Dash-AB에서는 CUPED 및 CUPAC 적용 후 일반적으로 필요 표본수가 10–20% 감소했다고 기술했다. 두 수치는 서로 다른 비교대상·조건이며 동일 분산감소율로 합산하지 않는다.

Yongyi Guo, Dominic Coey, Mikael Konutgan, Wenting Li, Chris Schoener, Matt Goldman(2021), NeurIPS 34, Machine Learning for Variance Reduction in Online Experiments. https://papers.neurips.cc/paper_files/paper/2021/hash/488b084119a1c7a4950f00706ec7ea16-Abstract.html ; https://arxiv.org/abs/2106.07263 . MLRATE는 treatment 이전 covariate와 cross-fitting으로 예측의 과적합을 제어하며, 해당 조건하 점근 일치성·정규성을 보인다. Facebook의 48개 결과지표 A/A 실험에서 단순 차이 추정량 대비 70% 넘는 분산 감소, 단일 pre-experiment covariate 조정 대비 약 19% 감소를 보고했다. 이는 큰 온라인 데이터 및 독립 처치군 환경의 보고치이지 15쌍에 대한 보장이 아니다.

John A. Lista, Ian Muir, Gregory Sun(온라인 2024, 권호 2025), Econometric Reviews 44:2–40, https://doi.org/10.1080/07474938.2024.2373446 . 경제 실험에서 분산 최소화 조정이 사전 관측변수 조건부 평균을 추정하는 문제와 연결됨을 분석한다. TAKT에선 조건부 평균 E[D|X]에 해당하는 예측을 학습하는 것이 직접적이다. 이미 A/B가 강하게 상쇄된 경우 단일 팔의 비용을 잘 예측해도 D를 예측할 수 없을 수 있다.

X_i는 정책 전 또는 정책 독립적 외생 seed 요약, μ_X=E[X_i]를 알고 있고 b는 독립 pilot에서 동결한 계수라고 하자.

$$
D_i^*=D_i-b^\top(X_i-\mu_X),\quad E[D_i^*]=E[D_i].
$$

최적 b*=Σ_XX^{-1}Cov(X,D), 한 변수에서는 b*=Cov(X,D)/Var(X), 잔차 분산 비율은 1−ρ_DX². 다변량 population projection이면 1−R². 이 조건이 성립하지 않는 작은 표본의 in-sample R²는 기대 분산감소가 아니다. 고전 CUPED: Deng, Xu, Kohavi, Walker(2013), WSDM https://ai.stanford.edu/~ronnyk/2013-02CUPEDImprovingSensitivityOfControlledExperiments.pdf .

| 사전 입력 후보(우리 설계) | 유의점 |
|---|---|
| horizon 내 외부 release된 작지 수 및 부품별 수량, due date 집중도 | 생성이 배차 결과와 독립인지 로그 및 코드 검사 |
| 외부 수요가 만든 정적 부품 병목 proxy | 실제 재고·완료 작지와 섞지 않는다 |
| 시나리오에 사전 고정된 도로 통행시간 충격·외생 고장 | 경로를 선택한 뒤 경험한 혼잡은 post-treatment일 수 있음 |
| 간이 모델로 예측한 D | 학습 seed와 확인 seed 분리, 저비용이며 평균이 알려져야 함 |

15쌍에서 고차원 회귀나 boosted trees를 훈련하고 같은 15쌍에서 효과를 검정하지 않는다. 첫 단계는 소수 외생 요약 또는 완전히 분리된 역사 자료로 동결한 단일 예측치다. 보조변량 평균 μ_X를 그 15쌍의 평균으로 두고 같은 15쌍에 적용하면 평균차는 원래대로이고 순차 구간이 정당화되지 않는다. 이를 별도 대량 입력 생성으로 계산하거나 아래 approximate CV를 고려한다. 조정 전후 분산 및 검정의 coverage를 확인하고 원본 장부 결과도 보존한다.

### 5.2 공학 UQ: 근사 모델을 싸게 많이 실행하는 approximate control variate

Thomas O. Dixon, James E. Warner, Geoffrey F. Bomarito, Alex A. Gorodetsky (2024), SIAM/ASA Journal on Uncertainty Quantification 12:1005–1049, https://doi.org/10.1137/23M1607994 . 다중 출력·다중 통계량의 MC 추정량 공분산을 유도하고 다중 충실도 control variates에 적용, entry/descent/landing 비행 궤적 사례에서 시연한다. 근사 모델의 실제 평균을 모른다는 문제가 공학에서 주요 설계 대상이다. 직접 확인 가능한 해당 항공 사례의 수치별 분산감소율 not found. 선행 방법 Gorodetsky, Geraci, Eldred, Jakeman(2020), Journal of Computational Physics, https://www.sandia.gov/research/publications/details/a-generalized-approximate-control-variate-framework-for-multifidelity-uncer-2020-05-01/ .

**제안/직접 유도:** H=D_H는 실제 DES 짝차, L=D_L은 동일 seed 입력의 싸고 편향될 수 있는 근사 짝차. n개의 공동 표본과 독립인 m개 추가 저비용 표본에서

$$
\hat\mu_H=\bar H_n-b(\bar L_n-\bar L'_m),\quad
\operatorname{Var}(\hat\mu_H)=\frac{\sigma_H^2}{n}-\frac{2b\,\operatorname{Cov}(H,L)}{n}
+b^2\sigma_L^2(1/n+1/m).
$$

기댓값 E[\bar L_n−\bar L'_m]=0이므로 E[\hat μ_H]=E[H](b 고정, 동일 L 분포). 분산을 최소화하는 b*=Cov(H,L)/[σ_L²(1+n/m)], 분산 비는 1−ρ_HL²/(1+n/m). 비용 n c_H+(n+m)c_L; 기존 n c_H와 같은 총비용에서 비교해야 한다. c_H≈108초/짝(사용자 입력)이며 c_L 및 ρ_HL은 not found. 위 유도는 독립 추가 저비용 표본이라는 단순 설계이고 다중 출력 최적 할당의 전체 알고리즘은 아니다. 실행 중 m 또는 b를 조절하며 그대로 fixed CI를 사용하면 순차 보장이 사라질 수 있다. 일단 보조변량 설계를 pilot로 동결하거나 검증된 sequential 방법을 사용한다.

우리 쪽 후보: 도로·도크의 일부 세부 사건을 생략한 경량판, 정지/지각만을 예측하는 보조모형, 사전에 계산된 부족량 근사. 원래 DES와 평균이 달라도 보조변량의 차감은 가능하다. 저충실도 비용을 그대로 결과로 채택하거나 실제 DES 대신 정책을 승격하는 것은 다른 estimand가 되므로 금지한다.

### 5.3 금융·대기행렬·건설의 antithetic 연구

Reiichiro Kawai (2026), “Controlling antithetic variates,” EJOR 328:162–173, https://doi.org/10.1016/j.ejor.2025.08.027 . antithetic 벡터의 가중치와 control variate 행렬을 함께 최적화했다. 금융 Asian option 예시(Table 1, 10^6 iid realizations)에서 동일 작업량 기준 crude variance / adjusted variance의 비가 행사가격 K=45,50,55일 때 antithetic만 273.6, 2.718, 1.023; control과 결합할 때 각각 761.1, 6.150, 1.558이었다. 예제 조건 S0=50, r=.05, T=.5, 시간분할 16, 변동성 .10. 동일 기법이 조건에 따라 거의 무효이거나 큰 효과를 보이는 구체적 증거다. 이 수치는 금융 payoff, 최적 가중치 예시이지 당사 기대효과가 아니다. 공개 본문 발췌에서 다른 대기 예제의 추가 결합 효과도 작음을 확인했지만 원문 세부 표 직접 열기는 제한되어 추가 수치는 인용하지 않는다.

Mohammed Mawlana, Amin Hammad(2026-07-05), Modelling 7(4):137, “Enhancing Construction Simulation Optimization Performance Through Variance Reduction Techniques,” https://doi.org/10.3390/modelling7040137 ; https://www.mdpi.com/2673-3951/7/4/137 . 건설 DES 최적화에서 CRN, antithetic, 두 기법 결합을 사례로 비교한 최근의 직접 이웃 산업이다. 해당 원문 열기가 429로 제한되어 초록에서 확인한 방법 범위만 인용한다. 해당 사례의 분산감소율, 계산비 절감률은 not found.

우리 적용은 한 시드 안의 A/B 대응을 깨지 않고 U와 1−U의 **두 짝**을 한 antithetic block으로 묶는다. D(U)=C1(U)−C0(U), D(1−U)도 같은 방식. 평균 W=[D(U)+D(1−U)]/2.

$$
\operatorname{Var}(W)=\sigma_D^2(1+\rho_a)/2,\quad
\rho_a=\mathrm{Corr}(D(U),D(1-U)).
$$

독립 D 두 개 평균과 비교한 동일 실행 수 분산비는 1+ρ_a. 따라서 ρ_a<0이어야 이득, ρ_a>0이면 손해. 예컨대 ρ_a=−.3이면 30% 감소는 식의 가정 예시일 뿐 관측값이 아니다. A/B 두 팔에 각각 antithetic을 적용하고 네 개의 결과를 네 개 독립 관측으로 계산해서는 안 된다. W 블록을 독립 분석 단위로 한다. 1블록은 4팔, 약 216초 직렬. CRN은 같은 난수 의미를 매칭해야 한다. 이벤트 수·소비 순서가 정책에 따라 변하면 seed 번호만 같은 것으로 충분하다고 가정하지 않는다. exogenous demand, travel, processing, breakdown stream을 의미 기반으로 분리하고 재현성 테스트를 한다. 우리 판의 ρ_a: not found.

### 5.4 층화·사후층화: seed를 고르는 순간 목표 분포도 확인해야 한다

Luke W. Miratrix, Jasjeet S. Sekhon, Bin Yu (2013), JRSS B 75:369–396, “Adjusting Treatment Effect Estimates by Post-Stratification in Randomized Experiments,” https://academic.oup.com/jrsssb/article/75/2/369/7075411 . 이 고전 외부 분야 연구는 strata가 너무 많거나 예측력이 약하면 작은 표본에서 분산이 오히려 증가할 수 있음을 보인다. 최신의 Rosanne Turner, Peter Grünwald (2023), AISTATS/PMLR 206:4880–4893, https://proceedings.mlr.press/v206/turner23a.html 은 층화된 count data의 e-variable과 anytime-valid 구간을 연구했다. 집계 count model의 결과를 연속 비용에 그대로 적용할 수 없으나 층 간 목표를 명확히 구분한다는 아이디어를 차용한다.

P(S=h)=p_h, μ_h=E[D|S=h], σ_h²=Var(D|S=h), h=1,…,K. 독립 조건부 sampling과 고정 n_h≥1에서

$$
\hat\mu_{str}=\sum_h p_h\bar D_h,\quad
\operatorname{Var}(\hat\mu_{str})=\sum_h p_h^2\sigma_h^2/n_h.
$$

총 n, 동일 단가에서 최소 분산 배분 n_h∝p_hσ_h(Neyman allocation); 단가 c_h가 다르고 총비용을 고정하면 n_h∝p_hσ_h/√c_h. 이는 위 식을 라그랑주 승수로 최적화한 결과이다. iid로 표본을 모으고 사후층화한다면 n_h는 랜덤이고 빈 strata 처리와 p_h 추정오차가 필요하다. 독립 seed population에서 외생 입력을 사전에 계산해 층화하고, 원래 p_h를 알고 있다면 고정 층화가 더 명료하다. 위험 seed 과표집을 전체 평균으로 해석하지 않는다. 당사에 적합한 p_h, 최적 경계, 2021–2026 직접 자동차 물류 post-stratification 분산감소 보고치: not found. 고전 시뮬레이션의 참고 수치는 기존 조사에서 Wilson·Pritsker(1984)의 post-stratification 10–40% 범위로 소개되었으나 이번에는 그 원문 수치표를 독립 검증하지 않았다. https://doi.org/10.1287/mnsc.30.12.1459 .

### 5.5 수치 사례를 동일 분모로 비교

| 외부 결과 | 보고된 지표 | 근거/한계 |
|---|---|---|
| DoorDash CUPAC 2020 선례 | 무조정 대비 필요 기간 약 40% 감소(5초 ASAP, 80% power) | https://careersatdoordash.com/blog/improving-experimental-power-through-control-using-predictions-as-covariate-cupac/ ; 회사 offline 결과 |
| DoorDash 2022 | CUPED/CUPAC 필요 표본수 일반적으로 10–20% 감소 | https://careersatdoordash.com/blog/meet-dash-ab-the-statistics-engine-of-experimentation-at-doordash/ ; 기업 보고 |
| Guo 등 2021 | 48개 지표 A/A에서 무조정 대비 >70% 분산감소, 단일 공변량 대비 약 19% 감소 | https://arxiv.org/abs/2106.07263 ; CRN 후 잔차가 아님 |
| Kawai 2026 | antithetic 동일 작업량 효율비 273.6 / 2.718 / 1.023; control 결합 761.1 / 6.150 / 1.558 (세 K) | https://doi.org/10.1016/j.ejor.2025.08.027 ; 금융 모형, 효과의 상황 의존성 |
| 항공 다중 충실도·건설 DES 2024/2026 | 원문 세부 수치 not found | https://doi.org/10.1137/23M1607994 ; https://doi.org/10.3390/modelling7040137 |
| TAKT CRN 이후 추가 감소 | not found | 이번에는 실제 실험 미실행 |

우리 검증 지표는 동일 추정 대상 및 비용에서 R_var=Var(조정 추정량)/Var(무조정 추정량), R_work=R_var×(조정 실행비/무조정 실행비), 그리고 coverage·편향을 함께 기록한다. 같은 표본크기, 동일 비용·power 목표의 정규근사에서 표본수는 분산에 비례한다. **가정 시나리오:** 짝차 분산을 20% 줄인다면 11%×√.8≈9.84%의 SD, 50% 줄인다면 ≈7.78%. 3%p 거리의 85쌍 근처 계획은 정규근사상 약 0.8배/0.5배가 된다. 정확한 표본수는 다시 비중심 t 계산하고 순차 coverage를 검증해야 한다. 실제 절감률은 not found.

## 6. ML·강화학습 벤치마크: 적은 seed와 여러 판에 대한 정직한 보고

Rishabh Agarwal, Max Schwarzer, Pablo Samuel Castro, Aaron C. Courville, Marc G. Bellemare(2021), NeurIPS 34, “Deep Reinforcement Learning at the Edge of the Statistical Precipice.” https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; https://research.google/blog/rliable-towards-reliable-evaluation-reporting-in-reinforcement-learning/ ; 코드 https://github.com/google-research/rliable . 적은 학습 run에서 점추정의 비교가 불안정함을 실제 Atari 등 벤치마크에서 보여주고 층화 bootstrap, performance profile, interquartile mean(IQM), probability of improvement를 제안했다.

**전이:** 물류판 j별로 seed-pair가 i=1,…,n_j, 비교량 d_ji라 하면

$$
\theta_{all}=\sum_j w_jE[d_{ji}],\quad
\hat\theta_{all}=\sum_jw_j\bar d_j.
$$

w_j는 판을 어느 정도 중요하게 볼지 정한 고정 가중치, Σ_jw_j=1. 같은 비중으로 판을 평가하는지 운영 물동량으로 가중하는지는 계약에서 결정한다. 부트스트랩은 판 내부에서 seed pair 전체를 재표집하여 양 팔 및 비용/서비스 공분산을 유지한다. 판들 간에도 같은 seed가 의도적으로 공유되어 의존하면 판을 가로지르는 seed block을 함께 재표집한다. fixed-n descriptive bootstrap은 anytime-valid CS가 아니며, 15쌍에서 tail coverage는 확인되지 않았다.

추가 보고 후보: 정책 개선의 seed별 빈도 P(D<0), d의 분위수, 비싼 tail scenario, 판별 산점도. RL의 IQM은 분포 가운데 50%의 평균이므로 기존의 E[D]와 다른 양이다. 극단 비용·라인 정지 손실이 평가 목적에 들어가야 하는 물류에서 IQM으로 primary를 바꾸는 것은 권하지 않는다. 이것은 논문에서 보고한 RL 연구 결과의 적용 한계에 대한 판단이다. 판별 효과의 차이는 숨기지 않는다. 다른 판으로 일반화하려면 판의 생성 모집단 또는 외부 검증이 필요하며 Leipzig 결과만으로 5개 지역 또는 실제 공장의 정책 효과를 확정할 수 없다. 현실에서 동일한 개별 counterfactual은 관측되지 않는 경우가 많지만 DES에서는 공통 seed의 두 가상 결과를 실제로 계산할 수 있다는 장점이 있다.

## 7. 비용–서비스 갈등: 다목적 의사결정, 공동 필수 지표, 운영 위험

### 7.1 임상시험의 IUT를 비용·정시율 계약에 적용

FDA(2022), Multiple Endpoints in Clinical Trials, https://www.fda.gov/regulatory-information/search-fda-guidance-documents/multiple-endpoints-clinical-trials ; 공동 필수 지표 안내 https://www.fda.gov/media/162427/download . 여러 결과 중 하나만 성공하면 되는 복수 primary endpoint와 모든 결과를 충족해야 하는 co-primary endpoint를 구별한다. 2026년 Statistics in Medicine 45, e70424, “Exact Randomized Two-Stage Phase 2 Clinical Trial Designs for Two Binary Co-Primary Endpoints,” https://doi.org/10.1002/sim.70424 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12887940/ 역시 두 이진 공동 endpoint의 IUT, 상관, 2단계 무용성 중단을 다룬다. 이 논문의 저자 목록은 이번 확인 범위에서 not found; 그 이항 분포의 정량 결과를 연속 비용에 사용하지 않는다.

S_ai는 팔 a의 run 내 due 작지 정시율(%가 아니라 0–1), ΔS=E[S1−S0]. 원래 due 집합이 양 팔 동일해야 한다. 비용 차이 θ_C를 기준 고정 상대비용 또는 ratio-of-means로 고정한다. 서비스 기준 m_S는 0이면 개선(superiority), −허용손실이면 non-inferiority. 채택 조건은

$$
H_1=(\theta_C<m_C)\ \cap\ (\Delta S>m_S).
$$

이에 대한 global null은 H0=H_C∪H_S, H_C:θ_C≥m_C, H_S:ΔS≤m_S. 잘못된 채택은 참인 성분 귀무 중 적어도 하나가 잘못 기각되어야 한다. 각 성분에 유효한 단측 수준 α의 순차 검정을 쓰고 둘 모두 통과할 때만 채택하면, 성분들의 상관과 무관하게 P_H0(잘못된 공동 채택)≤α. (IUT의 직접 유도; 시간 전반에도 각 성분의 anytime crossing 확률을 통제하면 동일 논리.) 이는 단 하나의 결합 성공 주장에만 해당한다. 두 성분의 독립적인 우월성 주장, 여러 정책이나 여러 마진 중 성공 기준의 사후 선택, 양방향 기각·동시 CI에는 해당하지 않는다. 양측/공동 보고에는 사전 배분한 α의 union bound나 joint CS가 필요하다. 기존 일반 조사에서 일률적으로 두 성분에 α를 분할한다고 읽을 수 있는 부분을 보완한다.

**제안:** (1) 공동 채택용 단측 α, (2) 보고용 joint CI/CS, (3) 조기 열등·무용성 종료 규칙을 구분한다. 공동 채택용 상한 U_C<m_C AND 하한 L_S>m_S. 무용성 stop 또는 계산 상한에서의 미확인은 “채택 근거 부족”이지 “열등 입증”이 아니다. 법규 위반은 코드 검증 및 시나리오별 hard guardrail; 유한 seed에서 위반 0건은 모집단 전체의 0 위험 증명이 아니다. 독립 run의 실패 확률 p를 Bernoulli로 모델링하고 n번 모두 0이면 고정 n의 정확 단측 95% 상한 1−.05^(1/n); n=15이면 약 18.1%. 이는 정확 이항 모델의 대수적 예시이며 실제 위험 추정량이 아니다. 관련 표준 Clopper·Pearson(1934), Biometrika https://doi.org/10.1093/biomet/26.4.404 . 반복 관찰에서는 이 역시 순차보정 필요.

### 7.2 다목적·경제학: 가격을 정할 수 있을 때만 합쳐라

Pareto 관점: 비용은 작을수록, 정시율은 클수록 좋다. 기대 성능의 비용 증가와 서비스 개선은 본질적으로 trade-off일 수 있다. 비용·서비스 쌍의 추정 오차를 포함해 보여준다. 평균 정시율 ΔS의 분모가 판 내 작지인지 수량가중인지 명시. 예컨대 N_i가 exogenous due count, O_ai가 정시 종료 작지 수이면 seed 평균 차이는 E[(O1−O0)/N_i], 전체 작지 기준 ratio 차이는 E[O1−O0]/E[N_i]. N_i=0 규칙을 사전 명시하며 두 양이 다르다.

의료경제학에서 incremental net benefit를 적용하는 방법이 있다. 서비스 가치 λ가 비용단위/(정시율 0→1), ΔC가 비용단위/판이라면

$$
NB=\lambda\Delta S-\Delta C,\quad
\operatorname{Var}(NB)=\lambda^2\operatorname{Var}(\Delta S)+
\operatorname{Var}(\Delta C)-2\lambda\operatorname{Cov}(\Delta S,\Delta C).
$$

짝별 NB_i를 정의해 동일 seed의 공분산을 보존한다. 정시 작지 1건 가치 λ_order를 사용한다면 ΔS 대신 ΔO=정시 작지 수 차이를 쓰고 단위를 맞춘다. 기존 장부가 정지·지각 비용을 이미 반영했다면 서비스 가치의 중복 계산을 피한다. 출처: 2024 의료경제의 net benefit/ENBS 적용 Vervaart https://doi.org/10.1177/0272989X241279459 . λ는 사용자 사업 계약에서 가져올 값이지 의료 분야 willingness-to-pay를 이전할 수 없다. 우리 λ: not found.

예시로 B 기준비용에서 +3.27%, 정시율 +3.06%p 점추정의 단순 break-even 가격은 λ/B=.0327/.0306≈1.069, 즉 정시율 1%p 개선당 약 B의 1.07% 추가비용을 감수하는 가치. 그러나 이 비율은 점추정의 산술 예시이고 비용 구간이 0을 포함하며 joint uncertainty가 없으므로 정책의 경제적 채택 근거가 아니다. λ를 이 값으로 정하는 것도 부당하다.

### 7.3 종료 장부 및 위험을 통계와 분리

우리 내부 장부는 늦게 닫는 작지에만 지각 비용을 인식한다고 보고되었다. 지각이 발생해도 열린 상태로 남으면 비용이 빠지는지 확인해야 한다. **제안/회계 산술:** 미완료 작지의 terminal accrued lateness 후보는 Σ_{i:open at T}q_i r_i max(T−due_i,0). 이는 종료까지 이미 발생한 지각을 기록하는 계산 후보이며 horizon 이후의 손실 예측은 아니다. rate q_i,r_i의 정의와 확정 회계 규칙은 사용자 계약 사항이다. 이 민감도 장부를 새로 도입하면 기존 15쌍으로 새 장부 분산을 다시 산출해야 한다. 기존 장부와 새 장부의 짝자료를 섞지 않는다. 종료 회계 처리의 적정 계수 및 실제 물류 손실 실측은 not found. 자세한 장부 자체 연구는 Q04 범위의 기존 일반 조사 참고 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q04/webgpt.md .

## 8. 의료경제학·의사결정이론: 고정 효과 임계값을 대신할 수 있는 정보가치

Mathyn Vervaart(2024), “Calculating the Expected Net Benefit of Sampling for Survival Data: A Tutorial and Case Study,” Medical Decision Making 44:719–741, https://doi.org/10.1177/0272989X241279459 ; https://pubmed.ncbi.nlm.nih.gov/39305058/ . 미래 연구에서 얻는 정보의 경제적 가치와 샘플링 비용을 비교한다. Anna Heath, Mark Strong, David Glynn, Natalia Kunst, Nicky J. Welton, Jeremy D. Goldhaber-Fiebert(2022), Medical Decision Making 42:143–155, https://doi.org/10.1177/0272989X211026292 는 EVSI 계산에서 미래 연구자료를 모의하는 방법의 튜토리얼이다. 2021년 이후의 연구가 단지 더 좁은 CI가 아니라 추가 연구가 최종 결정에 미치는 가치를 표본 설계에 연결한다는 점이 우리에게 중요하다.

현재 자료 D_n, 불확실한 세계모수 θ, 채택 가능한 정책 행동 a∈A, 사업 효용 u(a,θ), 미래 m쌍 자료 Y_m. 기대 정보가치는

$$
EVSI(m)=E_{Y_m|D_n}\left[\max_{a\in A}E_{\theta|D_n,Y_m}u(a,\theta)\right]
-\max_{a\in A}E_{\theta|D_n}u(a,\theta).
$$

$$
ENBS(m)=EVSI(m)-c_{\mathrm{run}}(m)-c_{\mathrm{delay}}(m).
$$

u가 1판당 효용이면 실제 정책 도입기간 동안 적용될 판 수(할인/위험 고려)를 반영하거나 비용과 같은 척도로 변환해야 한다. 정책 도입 결정을 현재와 미래의 동일 목표로 비교하는 경우의 식이다. 사전에 알려지지 않은 λ·실행비·승격 실수의 손실·도입기간에 대한 임의의 추정은 하지 않는다. **확립:** 더 많은 정보를 얻으면 최적 행동을 변경할 기회가 생긴다는 기대효용 원리; **제안:** posterior predictive로 m=1, 몇 개 batch, 최대 예산의 EVSI를 비교해 ENBS 최대 계획을 찾고, 추가 정보의 가치가 비용 이하이면 중단. 단순히 EVSI(1)≤c라고 영구 종료하면 큰 batch가 가치 있는 경우를 놓칠 수 있어 여러 m을 검토한다.

정책 후보 A/B의 가치 차이가 d인 단순 손실모형에서 잘못된 선택의 손실을 |d|라고 두면 현재 기대 후회는

$$
R(D_n)=E_{\theta|D_n}[\max_a u(a,\theta)]-
\max_a E_{\theta|D_n}u(a,\theta).
$$

EVSI(m)=R(D_n)−E[R(D_n,Y_m)|D_n] (동일 행동·효용일 때). 이 수식은 p-value 0.05가 경제적 기준을 대체하지 못하는 이유를 명확히 한다. Bayesian EVSI는 사전분포 및 손실모형에 의존한다. frequentist 승인 보장이 필요한 경우 EVSI는 추가 계산 여부/중단의 운영 기준으로 쓰되 채택은 IUT/CS 계약을 별도로 요구한다. EVSI가 낮아 중단했는데 승인 조건이 충족되지 않았다면 미판정으로 남긴다.

사용자 주어진 54초는 시간이지 경제비용이 아니다. CPU 비용, 개발자 대기비, 향후 정책 효용, 오판 손실, posterior prior: not found. 그래서 정보가치의 수치 최적 n은 현재 계산 불가. 임의의 최소 30/50/100쌍 규칙이 아니라 비용·서비스 계약과 가치모형에서 중단을 유도한다는 점이 핵심이다.

## 9. 우리 사례의 권장 실험 계약 및 구현

### 9.1 단계별 설계 (외부 연구에서 가져온 부분과 당사 제안)

| 단계 | 실행 | 산출/중단 조건 |
|---|---|---|
| 0. 계측 검사 | 15쌍 원시 로그·분모·장부 버전·난수 이벤트 키 검증; 종료 열린 작지 회계 확인 | estimand 불명확하면 검정 시작 안 함 |
| 1. pilot 봉인 | SD, 두 endpoint 공분산, 비용 구성, tail, exogenous covariate, CRN 정합성 기록 | 효과 추정은 탐색용; 확인 seed와 분리 |
| 2. 계약 작성 | 상대 비용 마진 m_C, 정시율 요구 m_S, 양방향 주장 여부, α, power 대안 g, max compute, 법규 guardrail | 마진/가치/예산 없는 고유 n: not found |
| 3. 표본 계획 | §2의 SD .11와 .13377에 대한 표, 목적 지표별 필요한 n, 공동 power와 상관 민감도 | 예시 3%p 거리 단측 5% 85/125 새 쌍. joint power는 별도 계산 |
| 4. 검정 선택 | bounded CS(엄밀 범위 있을 때), iid 정규를 채택할 충분한 근거가 있을 때 sequential t, 또는 보수적 alpha-spending fallback | 절차 및 가정 동결. pilot 이후 시작 |
| 5. 효율 검증 | 실제 D에 외생 control variate, antithetic의 동일 작업량 분산비, optional cheap surrogate | 독립 확인 또는 별도 validation; 과적합/coverage 점검 |
| 6. 실행 | 사전 확정 seed queue, 완료된 pair/block만 분석, look ledger와 pending 관리 | 공동 IUT 통과 + hard guardrail이면 채택 |
| 7. 예산·무용성 | 사전 futility 규칙, 또는 가치 모델이 갖춰지면 ENBS | 도달했지만 통과 못함 = 미판정; 통계적 열등과 구분 |
| 8. 확대 | 여러 후보 탐색은 CRN-aware R&S/BO, 여러 판의 독립 검증 | 후보 선별과 confirmatory report 분리 |

근거: §2 Ying 등(2025) https://doi.org/10.1136/bmj-2024-083405 ; §3 DoorDash https://careersatdoordash.com/blog/meet-dash-ab-the-statistics-engine-of-experimentation-at-doordash/ ; Wang·Ramdas https://doi.org/10.1080/07474946.2024.2428245 ; Koning·van Meer https://doi.org/10.1093/jrsssb/qkag050 ; §4 Pearce 등 https://doi.org/10.1287/opre.2021.2208 ; §5 Guo 등 https://arxiv.org/abs/2106.07263 ; §7 FDA https://www.fda.gov/regulatory-information/search-fda-guidance-documents/multiple-endpoints-clinical-trials ; §8 Vervaart https://doi.org/10.1177/0272989X241279459 .

### 9.2 실행 루프의 의사코드 (제안; 실제 simulator 실행/코드 변경 안 함)

~~~text
freeze pilot_15, baseline, candidate, ledger, seed_population
freeze estimands, claim_set, margins, alpha, look_schedule, max_cost
choose sequential method under stated assumptions
train any covariate model using pilot or independent historical samples
freeze adjustment and determine its centering distribution

while computing_budget_available:
    dispatch predeclared seed blocks
    wait for complete next blocks in predeclared order
    validate paired outcomes, no silent exclusions
    append raw and adjusted metrics to immutable look log
    if hard_guardrail_violation:
        stop -> GUARDRAIL_FAIL
    compute valid one-sided boundaries for cost and service
    compute separate simultaneous reporting intervals, if requested
    if cost_upper < cost_margin and service_lower > service_margin:
        stop -> ACCEPT
    if prespecified evidence of inferiority crosses its boundary:
        stop -> INFERIOR (with its own error contract)
    if prespecified futility or economic stop:
        stop -> INCONCLUSIVE_FUTILITY
stop at maximum -> INCONCLUSIVE_BUDGET if no prior decision
~~~

SEED_PAIR 단위로 원시 비용 C0/C1, 항목별 비용, due/ontime/unfinished count, 외생 수요, 시간, 실패 코드, 모델 버전, seed hash를 저장. antithetic 설계에서는 block이 추론의 단위. 동일한 과거 결과를 독립 재현으로 두 번 세지 않는다. 실제 실행 시간이 결과와 관련될 수 있어 병렬 완료 순서를 데이터 순서로 무조건 선택하지 않는다. 실험 실행비 및 tail 분포를 실제 데이터에서 검증한다. 최종 표에는 각 판과 정책에 대해 n, 원시/조정 추정치, 구간 종류, 중단 이유, look 수, CPU시간/wall time, 계약 버전, estimand 버전, 비용·서비스·장부 민감도, hard violations를 포함한다.

### 9.3 검증 시험 설계

방법의 구현이 올바른지 알려진 null/alternative를 생성하는 별도 statistical harness로 확인한다. 예를 들어 정상 짝차, skewed bounded 짝차, 희소 대형 비용, 극단 시드, 비용–정시율 상관 및 불규칙 실행시간을 모의한다. 경계에서 α에 맞는 오류율을 보는 실험과 g 대안에서 joint power·평균 중단 n·최대 n 도달 비율을 보는 실험을 분리한다. null에서의 잘못된 채택 횟수 K를 독립 M번 실험하면 추정치 K/M, Monte Carlo SE≈sqrt[(K/M)(1−K/M)/M]. M은 원하는 검증 정밀도에서 정하며 한 번의 시뮬레이터 실행 수 n과 다르다. 예를 들어 모형상 p=.05, 정규근사 95% 반폭 .005의 검증 정밀도를 가정한다면 M≈7,300. 이는 계산 예시이며 필수 횟수는 아니다. 이런 harness가 실제 model mismatch를 모두 검증해주지는 않으므로 비용 상한·분산 가정·실제 seed 정의를 별도 점검한다. 방법 근거: time-uniform error 정의 https://doi.org/10.1214/20-AOS1991 ; unknown variance sequential t https://doi.org/10.1080/07474946.2024.2428245 ; fixed vs sequential design https://www.rpact.org/vignettes/getting-started/rpact_step-by-step_tutorial/ .

## 10. 확인하지 못한 부분과 의사결정 사항

- 실제 15개 cost/OTIF 짝차, 양 팔 분산·공분산, paired t인지 bootstrap인지, 순차 look의 과거 이력, 54초의 분포, 비용 hard bound: **not found**.
- 5개 자동차 판에서 CRN 후 demand CUPAC/antithetic/post-stratification/approximate CV의 직접 공개 절감률: **not found**. 타 산업의 수치를 약속된 실험 절감으로 사용하지 않는다.
- 2026년 건설 DES 사례의 세부 분산감소율은 출판사 직접 접근 제한으로 **not found**. 2026년 일부 논문은 출판사 초록과 확인 가능한 본문 발췌에 근거했다. 자료를 찾지 못한 것이 존재하지 않음의 증명은 아니다.
- 실제 마진 m_C, m_S, α의 사업상 근거, λ, 샘플링 경제비용, 최대 실행시간: **not found**. α=.05, power=.80, SD 상한 γ=.80은 비교 계산을 위한 예시 선택으로 사용자가 승인한 계약이 아니다.
- 독립 확인에 기존 15쌍을 재사용하지 않는 것을 권고했다. 기존 결과를 버린다는 뜻은 아니며 pilot로 정보 활용. 재사용에 대한 사전 설계·조건부 오류 예산이 입증되면 별도 검토 가능.
- 장부 수정, 엔진 코드, 실험 실행, 통계 모듈 적용은 하지 않았다. 해당 장부 결함 의심은 내부 자료를 따른 것이며 자체 재현 검증 결과가 아니다.
- 문헌에서 입증된 방법의 가정을 TAKT가 만족하는지, 최근 기법이 고전 방법보다 우리 상황에서 더 짧은 평균 실행수를 달성하는지: **not found**. 검증 전까지 제안 상태.

## 11. 이 시각이 우리 사례에서 바꾸는 것 → 출처 (최종 요약)

| 이번 시각에서 바꾸는 것 | 근거 원문 URL |
|---|---|
| +3.3%를 목표 효과로 정하지 말고 비용 마진과 대안 사이 g로 표본수를 구하고 pilot SD 상한 민감도를 같이 기록한다 | Ying 등, BMJ 2025 https://doi.org/10.1136/bmj-2024-083405 |
| 실행과 통계 판정을 분리하고 mSPRT/CS를 지원하는 통계 엔진으로 관리한다 | Huang·Tang, DoorDash 2022 https://careersatdoordash.com/blog/meet-dash-ab-the-statistics-engine-of-experimentation-at-doordash/ |
| 미지 분산 정규 짝차에는 최신 sequential t를 검토하고, 고정 최대 N이 있다면 2026 유도 검정도 별도 평가한다 | Wang·Ramdas 2025 https://doi.org/10.1080/07474946.2024.2428245 ; Koning·van Meer 2026 https://doi.org/10.1093/jrsssb/qkag050 |
| 약한 가정의 asymptotic CS를 15쌍 유한표본 보장으로 과장하지 않는다 | Waudby-Smith 등 2024 https://doi.org/10.1214/24-AOS2408 |
| 후보 탐색에서는 seed 재사용/신규 seed를 함께 최적화하고 고정 후보의 독립 확인을 유지한다 | Pearce 등 2022 https://doi.org/10.1287/opre.2021.2208 ; Yang 등 2025 https://doi.org/10.1016/j.automatica.2025.112223 |
| CRN 이후의 D에 CUPAC·경량 DES control variate를 독립 검증하고 antithetic은 동일 작업량으로 측정한다 | Guo 등 2021 https://arxiv.org/abs/2106.07263 ; Dixon 등 2024 https://doi.org/10.1137/23M1607994 ; Kawai 2026 https://doi.org/10.1016/j.ejor.2025.08.027 |
| 판마다 seed-pair 불확실성을 보여주고 전체 판 가중치를 사전 고정한다 | Agarwal 등, NeurIPS 2021 https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html |
| 비용 비열등 AND 서비스 통과의 단일 채택은 IUT, 별도 지표 주장 및 여러 정책에는 동시 오류제어를 쓴다 | FDA 2022 https://www.fda.gov/regulatory-information/search-fda-guidance-documents/multiple-endpoints-clinical-trials |
| 마진과 최대 예산을 사업 계약에서 가져오고 가치 모델을 확보하면 EVSI/ENBS로 추가 실행의 가치를 판단한다; budget stop은 미판정이다 | Heath 등 2022 https://doi.org/10.1177/0272989X211026292 ; Vervaart 2024 https://doi.org/10.1177/0272989X241279459 |
