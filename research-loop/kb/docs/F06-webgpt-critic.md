---
id: F06-webgpt-critic
question_id: F06
domain: factory-sim
source: webgpt-critic
title: 정보량으로 샘플링 간격 · 계산 시계 정하기 · 다시 학습할 때
origin: 무백의 원래 방법 — 정보량이 샘플링/패턴 간격을 정하고, 3D 다각형 안 비율이 떨어지면 재학습
---
# F06 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 정보 시계의 반증 시험 — 정보량이 작아도 결정을 미루면 안 되는 경우

## 0. 범위와 결론

master의 기존 F06 일반 조사 webgpt.md를 GitHub 플러그인으로 직접 조회했다(조회 당시 blob SHA 15fc0075f4ec772d68c05609b70199973a29dee1). https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F06/webgpt.md

일반 조사에서 다룬 Takens, Fraser–Swinney, GCMI, Nyquist, event-triggered MPC, Efron, ADWIN 등의 기본 설명을 반복하지 않고, 그 가정이 깨지는 경우, 반대 정리, 비교 실험, 평가 오류를 중심으로 보완한다. Deep Research는 사용하지 않았다. 일반 웹 검색에서 출판사 원문 페이지, 공개 저자 원고 및 학회 초록을 대조했다. 일부 출판사 전문은 접근 제한이 있어 공개 원고 또는 초록에서 확인되는 범위로만 결론을 제한했다. 독립적인 논문 재현이나 TAKT 신규 실험은 수행하지 않았다.

판정: **확립**은 명시된 조건에서의 정리/정의, **실증**은 특정 데이터·모형에 대한 실험, **잠정**은 프리프린트, **직접 유도/설계 가설**은 본 조사에서 만든 반례/권고로 구분한다. not found는 이번 검색에서 근거를 찾지 못했다는 뜻이지 존재하지 않는다는 뜻이 아니다.

**결론: 정보 시계를 센서 취득과 AMS 전 단계의 재계산을 통제하는 단일 시계로 승격하는 것은 보류해야 한다.** 정보량 감소, 관측 부재, 모델 교체 필요성, 행동 변경 필요성은 다른 사건이다. 낮은 정보량이 계산 가치가 작음을 뜻하지 않는다. 특히 현행 최종 해소 0/81에서는 단순히 계산을 줄이고 동일한 성공률을 얻어도 품질 보존으로 승인해서는 안 된다.

| 반증 대상 | 반대 증거 | 판정 |
|---|---|---|
| 첫 MI 최소가 최적 간격이다 | Gaussian AR(1)에는 유한 첫 최소가 없다(직접 유도). 추정기의 MI 값 안정성과 최적 lag 안정성 순위도 다르다. https://arxiv.org/abs/0904.4753 | 고정 규칙 기각 |
| 1/4 지터가 안전하다 | Kadec의 1/4 정리는 대역 제한 표본 복원에 대한 조건부 정리이다. AMS의 지터 보증은 not found. https://doi.org/10.2140/apde.2023.16.2327 | 적용 범위 분리 |
| 이벤트 기반이 같은 갱신률에서 항상 우월하다 | 특정 다중 에이전트 설정에서 충분히 큰 네트워크에 대해 주기 기반 우세가 증명된다. https://doi.org/10.1016/j.nahs.2024.101494 | 전역 우월성 기각 |
| 3D inside ratio 감소가 재학습 필요성을 뜻한다 | 입력 분포 변화와 모델 위험 증가가 다르다. https://openreview.net/forum?id=Ro_zAjZppv | 검토 신호로 격하 |
| 드리프트 기반 재학습이 언제나 효율적이다 | detector 자체 에너지/정확도 차이, 무효 결과 및 고정주기 우세 조건이 보고되었다. https://doi.org/10.1109/ICT4S64576.2024.00026 ; https://arxiv.org/abs/2608.19488 | 강한 고정주기 비교 유지 |

## 1. 우리 사례의 실패에서 출발

내부 수치의 출처는 사용자 질문 및 프로젝트 첨부 01-FACTORY-SIM-BRIEF.md(2026-11-28, 내부 측정·잠정), 기존 F06 맥락: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F06/webgpt.md . 공개 논문의 측정값이 아니다. 12공정의 AMS는 상태 확인 → 정보 간격/패턴 창 → 패턴 구분 → PCA 대표 센서 → 순위 → 어골/원인 묶음 → 확률 트리 → 최적 관리 경로 → 레버 선택으로 이어진다.

| 내부 측정 | 값 | clock이 악화시킬 수 있는 부분 |
|---|---:|---|
| 감지 | 59/65 | 짧은 사건 취득 기회 감소 |
| 맞는 장비 | 14/71; 복수 허용 42/71 | 낮은 순위의 진짜 장비 재검토 누락 |
| 맞는 원인 | 8/71 | 후발 인과 단서 누락 |
| 연결 레버 | 7/71 | 이미 승인된 정비로 레버 소진 |
| 최종 해결 | 0/81 | 바닥 효과 |
| 최상위 의심 장비 정답 | 16/92 | 잘못된 한 후보를 더 오래 유지 |
| 실제 고장 장비 직접 정비 | 5/5 물리 해소 | 실행 빈도보다 장비 선정 문제 |
| what-if | 약 79초/건, 예산 120초 | 두 건 순차 실행 약 158초 |

각 분모가 다르므로 퍼널 비율을 그대로 곱하면 안 된다. 내부 브리프의 별도 20사건 표본에서는 물리적으로 해소된 6건 중 5건이 경제조건을 통과하지 못했다. 감지·장비·원인·실행 가능성·물리 해소·경제 채택을 분리 기록해야 한다.

직접 유도: 준비 및 판정시간이 없고 각 계산이 정확히 79초라고 이상화해도 한 결정 내 순차 계산 수는 floor(120/79)=1이다. 다른 단계의 계산을 줄여도 79초 계산 두 개를 120초 안에 넣을 수 없다. 두 후보를 순차 실행하려면 건당 평균 60초 이하(실제로는 부대비용 때문에 더 짧게), 병렬 또는 부분 재사용이 필요하다. 정보 시계는 계산을 다른 순간으로 이동시킬 수 있으나 국소 마감 제약을 자동 해결하지 않는다. 79초의 latency distribution/P95/P99, 병렬 실행 성능은 not found.

## 2. (a) 데이터 기반 샘플링·임베딩의 반례

### 2.1 ACF와 first minimum MI: 최소가 없거나 물리적 기한과 무관하다

**실증.** Papana & Kugiumtzis (2009), International Journal of Bifurcation and Chaos 19, 4197ff., “Evaluation of Mutual Information Estimators for Time Series”는 표본 길이·잡음·선형/비선형 시스템 및 histogram, kernel, kNN 추정기를 Monte Carlo로 비교했다. MI 값의 안정성과 첫 최소 lag 식별의 안정성이 동일한 순위를 주지 않았다. kNN은 MI 추정값 안정성에 상대적으로 유리했지만 비선형 예에서 binning/kernel은 첫 최소 lag의 편차가 더 작았다. 따라서 MI의 정확도와 clock 후보의 정확도를 따로 평가해야 한다. https://doi.org/10.1142/S0218127409025298 ; https://arxiv.org/abs/0904.4753

**직접 유도 반례 1 — 최소가 없는 경우.** 정상 Gaussian AR(1):

$$X_t=\phi X_{t-1}+\epsilon_t,\quad |\phi|<1,\quad \epsilon_t\overset{iid}{\sim}N(0,\sigma^2).$$

t는 기본 취득 표본 인덱스, phi는 무차원, sigma 제곱은 센서단위 제곱. 양의 lag k에서 ACF는 rho(k)=phi^k이며 MI는 자연로그 사용 시 nat 단위로

$$I(X_t;X_{t-k})=-\tfrac12\log(1-\phi^{2k}).$$

0<|phi|<1이면 단조 감소하여 0으로 수렴한다. 유한 first local minimum과 ACF 영점이 없다. 검색 구간 끝을 최소로 채택하면 검색 범위가 clock을 결정하고, 우연한 표본 굴곡을 최소로 채택하면 추정 오차가 clock을 결정한다. Gaussian MI 식의 출처: Papana & Kugiumtzis 위 논문 및 Ince et al. https://pmc.ncbi.nlm.nih.gov/articles/PMC5324576/

**직접 유도 반례 2 — 정상 순환과 원인 정보.** 큰 진폭의 정상 주기 성분에 작은 고장 pulse가 더해지면 정상 주기가 ACF/MI를 지배할 수 있다. 주기가 길어져도 고장의 관측 기한은 길어지지 않는다. 반대로 독립 측정 잡음은 양의 lag MI=0이지만 더 자주 추론해야 한다는 결론은 나오지 않는다. lag는 정상 의존성과 고장 구별 성능을 구분해 검증한다.

임베딩의 기본 취득주기 h[s], delay lag k[표본], dimension m[개]에 대해 이력 길이는 W=(m-1)kh[s]이다. 고장 판별 이력과 물리적 취득주기는 서로 다른 결정이다. 다운샘플링 후 lag를 고르면 이미 사라진 정보를 검증할 수 없다. stochastic prediction에 적합한 embedding이 결정론적 재구성 기준보다 작은 lag를 선택할 수 있다는 기존 일반 조사 근거: Ragwitz & Kantz (2002), Physical Review E 65, 056201, https://doi.org/10.1103/PhysRevE.65.056201

권고(설계 가설): 각 센서/상태에 no_minimum, multiple_minima, unstable_lag, insufficient_samples 상태를 허용하고 미세 취득 기록에서 여러 후보를 비교한다. 물리 취득을 줄이기 전에 원인·행동 판별 차이가 없는지 확인한다. 보편적 필요한 최소 표본수 및 lag 안정성 기준은 not found.

### 2.2 Entropy rate와 MI 추정: 유한표본 보증의 한계

**확립된 부정 결과.** Paninski (2003), Neural Computation 15(6), 1191–1253, “Estimation of Entropy and Mutual Information”는 통상적인 이산화 추정기의 잘못된 사용이 무한 표본에서도 임의로 나쁜 결과를 낼 수 있는 조건을 보였다. 일부 유한표본 영역에서는 bias correction 및 일반적인 신뢰구간이 오차를 과소평가함을 지적했다. https://www.cns.nyu.edu/~lcv/pubs/makeAbs.php?loc=Paninski03 ; https://doi.org/10.1162/089976603321780272

McAllester & Stratos (2020), AISTATS, PMLR 108:875–884, “Formal Limitations on the Measurement of Mutual Information”는 N개 iid 쌍에서 arbitrary distribution에 대해 높은 신뢰도로 보장되는 MI 하한이 일반적으로 O(log N)에 제한됨을 증명하고, 앞선 신경 MI 추정기의 다항 표본수 보증 주장에 오류를 지적했다. 모든 MI 점추정값이 이 크기 이하라는 뜻은 아니며, 종속 시계열에 유효표본수를 임의로 넣어서 정리를 적용할 수도 없다. 추정기만 바꾸면 유한표본 문제가 항상 해결된다는 주장을 반박한다. https://proceedings.mlr.press/v108/mcallester20a.html ; https://arxiv.org/abs/1811.04251

**직접 유도 — 단위 및 잡음 반례.** 정상 확률 과정의 discrete entropy rate는 시간당 표본 entropy로

$$\bar H=\lim_{n\to\infty}n^{-1}H(X_1,\dots,X_n).$$

센서값의 differential entropy는 정규 잡음 X~N(0,sigma^2)에 대해

$$h(X)=\tfrac12\log(2\pi e\sigma^2),\quad h(aX)=h(X)+\log|a|.$$

동일한 공정의 센서 단위를 바꾸어도 수치가 달라진다. 독립 잡음의 entropy rate가 크더라도 고장 F와 독립이면 I(X;F)=0이다. 이산화 entropy는 ADC 양자화/bin에도 의존한다. 따라서 bit/s 또는 nat/s를 비교하려면 이산화 규칙·시간 단위·대상·잡음 모델을 고정해야 한다. 정보량이 큰 센서를 중요 센서라고 단정하면 안 된다. entropy 정의와 MI 추정의 근거: Cover & Thomas, Elements of Information Theory, 2판 (2006), Ch.4/8, https://doi.org/10.1002/047174882X ; Paninski 위 URL.

### 2.3 Gaussian-copula MI가 빠른 만큼 놓치는 관계

기존 조사에서 인용된 Ince et al. (2017), Human Brain Mapping 38:1541–1573의 GCMI는 rank Gaussianization 및 Gaussian covariance를 사용하며 true MI의 모집단 하한 접근이다. 유한표본 추정값이 자동으로 엄밀한 신뢰하한이 되는 것은 아니다. https://pmc.ncbi.nlm.nih.gov/articles/PMC5324576/

**직접 유도 반례.** X~N(0,1), Y=X^2+eta, eta는 독립인 작은 연속잡음. Z_X는 rank Gaussianized X로 홀함수이고 Z_Y의 조건부 평균은 X에 대해 짝함수이다. 대칭성 때문에 모집단 r_G=Corr(Z_X,Z_Y)=0이지만 Y는 X와 독립이 아니다. 단변량 GCMI는

$$I_{GC}=-\tfrac12\log(1-r_G^2)=0$$

인데 true MI는 양수이다. 절댓값, 제곱 또는 양쪽 극단에서 드러나는 관계를 GCMI zero score로 제거하면 원인 판별이 나빠질 수 있다. 이 반례는 Ince et al.의 Gaussian copula 가정에 따른 직접 계산이다. binary off/on, quantized/saturation 센서의 동률 rank 처리도 명시해야 한다. 이산 상태는 별도 event/categorical 분석을 유지한다. TAKT의 실제 GCMI 가속률과 이 반례의 고장 누락률은 not found.

### 2.4 MSE가 scale-specific information을 측정한다는 가정의 반증

**실증.** Kosciessa, Kloosterman & Garrett (2020), PLOS Computational Biology 16:e1007885, “Standard multiscale entropy reflects neural dynamics at mismatched temporal scales”는 모사 및 EEG에서 일반 MSE의 고정 similarity tolerance가 coarse-graining에 따른 분산 감소와 섞이고, 주장하는 시간척도와 다른 주파수 성분의 영향을 받을 수 있음을 보였다. 뇌신호 연구이지만 알고리즘 자체의 문제로 공장에서도 시험할 가치가 있다. https://pmc.ncbi.nlm.nih.gov/articles/PMC7241858/ ; https://doi.org/10.1371/journal.pcbi.1007885

N점을 scale s로 평균하면 길이는 floor(N/s). 동일 유효 template 기준으로 sample entropy는

$$\operatorname{SampEn}(m,r)=-\log(A_{m+1}/B_m),$$

B_m은 self-match 제외 길이 m의 유사 template 쌍 수, A_(m+1)은 다음 점까지 유사한 쌍 수, r은 거리 허용치(센서 단위). A=0이면 유한값이 없고 B=0이면 비율이 정의되지 않는다. 짧은 자료 및 큰 scale의 편향과 undefined 문제는 “Multiscale Entropy Analysis of Short Signals” (2021)에서 실험적으로 검토되었다. https://pmc.ncbi.nlm.nih.gov/articles/PMC8700117/ ; Humeau-Heurtier (2015), Entropy 17:3110–3123, https://doi.org/10.3390/e17053110

**직접 유도 — aliasing.** s점 이동평균의 주파수응답은

$$|H_s(\omega)|=\left|\frac{\sin(s\omega/2)}{s\sin(\omega/2)}\right|.$$

omega는 원시 표본당 rad. s배 decimation의 새 Nyquist는 원래 주파수 기준 pi/s인데 이동평균은 그 이상의 모든 주파수를 0으로 만들지 않는다. 따라서 coarse-graining이 anti-alias filter를 보장하지 않는다. MSE scale 자체를 acquisition interval로 사용하지 않는다. 위 Humeau-Heurtier 및 Kosciessa et al. 참조. scale별 tolerance 및 필터를 바꾼 MSE도 downstream fault-separation이 개선되는지 별도 확인해야 한다.

### 2.5 Nyquist·1/4 jitter: 숫자는 존재하나 적용 대상이 다르다

**확립된 관련 정리.** 기존 일반 조사에서는 1/4 규칙의 근거가 not found였다. 이번 조사에서는 Kadec의 1/4 정리라는 유사한 결과를 발견했다. Ramos & Sousa (2023), Analysis & PDE 16(10):2327–2384, “Perturbed interpolation formulae and applications” 1A절. https://doi.org/10.2140/apde.2023.16.2327 ; https://msp.org/apde/2023/16-10/apde-v16-n10-p03-p.pdf

물리 시간 t_n=nh+e_n, 기준 균일 표본 간격 h[s]에 대한 정규화 조건은

$$\sup_{n\in\mathbb Z}|e_n|/h<1/4.$$

Paley–Wiener L2 대역제한 함수(Hz 기준 |f|≤1/(2h)), 실제 위치가 알려진 양방향 무한 표본열에서 interpolation/reconstruction의 안정성에 대한 정리이다. 엄격히 작은 값이다. 정확히 1/4까지 안전하다거나, 알려지지 않은 timestamp 오차, 비대역제한 pulse, MI로 결정한 정보간격, 유한 표본 fault diagnosis, engine release jitter를 보장하지 않는다. Kadec의 1964 원 논문 전문은 직접 확인하지 못했으므로 현대 수학 논문의 설명으로 제한한다. AMS 규칙의 직접 출처임을 입증하는 자료: not found.

**직접 유도 — 최악 gap.** |e_n|≤J이면 이웃 표본의 실제 간격은 [h-2J,h+2J]이다. J=h/4에서는 최대 1.5h. 폭 d<h의 직사각형 사건이 균일 주기 h 사이에서 시작 위상이 균일이고 즉시 관측 가능하며 잡음이 없다고 하면 적어도 1회 취득 확률은

$$P(\mathrm{hit})=\min(1,d/h).$$

d=h/4라면 25%만 취득된다(가정 예시이지 TAKT 측정값 아님). pulse는 엄격한 bandlimit 가정에 속하지 않는다. 센서 기울기가 L[센서단위/s] 이하라면 평균값 정리로 |x(t+e)-x(t)|≤L|e|. 값 오차 한도 epsilon_x에 대한 충분조건은 J≤epsilon_x/L이지 보편 h/4가 아니다.

설계 가설: 센서 timestamp jitter, 데이터 정렬 허용폭, 사건 매칭 폭, engine release jitter를 분리하고 최악 gap·timestamp 단위를 기록한다. 고장별 deadline과 성능으로 허용폭을 결정한다. 정확한 quarter rule의 공장 이상감지·원인순위·최종해소 보증은 not found.

## 3. (b) 이벤트 기반 계산: 고정 시계가 더 나은 조건

### 3.1 직접적인 반대 정리: 다중 에이전트로 이전하면 우위가 깨진다

Meister, Aurzada, Lifshits & Allgöwer (2024), Nonlinear Analysis: Hybrid Systems, 101494, “Time- versus event-triggered consensus of a single-integrator multi-agent system”는 연결된 무방향 네트워크, 통신 지연 없음, single-integrator dynamics, level trigger, 장기 평균 이차 consensus deviation의 설정에서 일정 규모를 넘는 agent 수에 대해 같은 평균 표본률의 time-triggered control이 event-triggered보다 우월함을 증명했다. https://doi.org/10.1016/j.nahs.2024.101494 ; https://arxiv.org/abs/2303.11097

Meister, Antunes & Allgöwer (2026), Automatica 185:112768, “How improving performance may imply losing consistency in event-triggered consensus”는 complete graph, level trigger, optimal control inputs에서도 controller의 정보가 풍부해져 consensus 성능 자체는 좋아지는데 event-vs-time 비교 우위(consistency)는 사라질 수 있음을 보였다. https://doi.org/10.1016/j.automatica.2025.112768 ; https://arxiv.org/abs/2405.03245

비교 부등식은 같은 평균 갱신률 r[실행/시간]에서 J_E(r)≤J_P(r), J는 비용(작을수록 좋음)이다. 위 연구는 이 부등식이 모든 시스템에서 성립하지 않음을 보여 준다. TAKT의 12개 공정에 대응하는 역전 규모는 not found. 단일 loop에서의 우월성을 12공정 연동 엔진에 그대로 이전할 수 없다는 반증으로만 해석한다.

### 3.2 측정 잡음과 Zeno: 이산 구현에서도 폭주가 가능하다

Scheres, Postoyan & Heemels (2024), Automatica 159:111305, “Robustifying event-triggered control to measurement noise”는 잡음을 무시한 trigger에서 positive minimum inter-event time을 잃을 수 있음을 지적한다. 새 설계 조건 하에서 uniform positive lower bound와 input-to-state practical set stability를 보인다. 이상적인 정확한 점 수렴이 아니라 잡음 하의 실용적 집합 안정성이다. https://doi.org/10.1016/j.automatica.2023.111305 ; https://arxiv.org/abs/2209.00849

TAKT는 이산 tick이므로 실제 연속시간 Zeno는 발생하지 않더라도 매 tick expensive job이 생성되는 폭주가 가능하다. 직접 유도: send-on-delta에서 y_k=x_k+eta_k, |eta_k|≤b라 하면

$$|y_k-y_\ell|\le |x_k-x_\ell|+2b.$$

물리 상태가 고정되어도 trigger delta≤2b이면 잡음만으로 실행될 수 있다. delta>2b는 bounded-noise 가정에서 이를 막지만 작은 실제 고장을 놓칠 수 있다. Gaussian 잡음에는 유한한 결정적 절댓값 상한이 없으므로 그대로 보장할 수 없다. send-on-delta 정의: Miskowicz (2006), Sensors 6(1):49–63, https://pmc.ncbi.nlm.nih.gov/articles/PMC3865911/

설계 가설: hysteresis, minimum inter-execution time, maximum stale, 중복 coalescing, deadline override. debounce/cooldown 자체가 short event를 누락할 수 있으므로 hard invalidation 및 안전 채널은 예외로 둔다. Heemels, Donkers & Teel (2013), IEEE Transactions on Automatic Control 58(4):847–861, periodic event-triggered control은 event condition을 주기적으로 검사하는 접근이다. 미세 취득 유지와 expensive computation 절감을 양립시킬 후보이다. https://doi.org/10.1109/TAC.2012.2220443

### 3.3 무전송 자체가 정보: 결측과 동일하지 않다

Molin, Sandberg & Johansson (2015), IEEE CDC, “Consistency-preserving Event-triggered Estimation in Sensor Networks”는 무전송이라는 event information을 사용하여 estimator의 unbiased/consistent error covariance를 유지하는 방법을 연구했다. Noack, Öhl & Hanebeck의 “Event-Based Kalman Filtering: Exploiting Correlated Trigger Information”도 negative information과 trigger/estimator의 결합을 강조한다. https://people.kth.se/~kallej/papers/networked_control_cdc15molin_consist.pdf ; https://publikationen.bibliothek.kit.edu/1000150454/152034972

직접 유도: 정상적인 send-on-delta 규칙에서 suppressed는 |Y_t-Y_last|<delta라는 정보를 가진다. packet lost, not sampled와 동일하지 않다.

$$p(x_t\mid M=\mathrm{suppressed})\propto p(M=\mathrm{suppressed}\mid x_t)p(x_t).$$

마지막값을 복제하고 독립 표본처럼 MI/PCA/inside ratio에 넣으면 데이터 생성과정이 변한다. 느린 clock이 복제값을 증가시키고 추정된 자기상관 또는 내부 비율이 높아져 clock이 더 느려지는 자기강화가 가능하다(설계 가설, 실제 TAKT 재현 not found). timestamp, arrival, input cutoff, completion, suppression/loss 원인을 각각 기록하고 미세 audit stream을 남긴다.

### 3.4 VoI의 one-step greedy 함정: 결정을 끝내지 못하거나 필요한 조합을 생략한다

Hay, Russell, Tolpin & Shimony (2012), UAI pp.346–355, “Selecting Computations: Theory and Applications”는 어떤 미래 행동을 모사할지 결정하는 metalevel problem을 모델링하고 최적 정책이 언제나 결정을 내리게 된다는 직관에 반례를 제시했다. https://arxiv.org/abs/1207.5879 ; https://people.eecs.berkeley.edu/~russell/papers/uai12-meta.pdf

AMS에 적용한 1-step value of computation의 설계식은

$$V(c\mid D)=\min_a E[L(a,\theta)\mid D]-E_{Z\mid D,c}[\min_a E[L(a,\theta)\mid D,Z]]-C(c).$$

D는 현재 근거, theta는 잠재 고장, c는 후보 계산, Z는 그 결과, L은 의사결정 손실, C는 동일 손실 단위로 환산한 계산·대기 비용이다. 정확한 기대값과 행동 집합을 알고, 계산 후 바로 행동하는 가정이다. 실제 AMS는 단계 상보성, 완료 지연, 결과 유효기간과 자원 경쟁이 존재한다.

**직접 유도 — 상보성 반례.** 독립 균등 binary 단서 B1,B2가 있고 정답 행동 A=B1 XOR B2이며 오답 비용 1, 정답 0이라고 하자. 하나만 알면 오답확률이 여전히 1/2라 gross VoI=0. 두 개를 알면 오답 비용 0이다. 각 계산비용이 0.1이면 개별 순가치 -0.1이지만 결합 순가치는 0.5-0.2=0.3이다. 모든 stage에 one-step 양수 threshold를 적용하면 두 단서 모두 생략된다.

반대 방향: 원인 entropy가 크게 줄어도 가능한 레버가 이미 잠겼고 행동이 모두 no-op이면 gross action VoI=0이다. 낮은 확률의 치명 fault는 entropy가 작더라도 누락 비용이 클 수 있다. binary fault의 entropy -p log p-(1-p)log(1-p)는 p→0에서 0으로 가지만 누락 손실 pM은 M이 크면 작지 않다. 따라서 entropy와 계산 가치의 직접 대응은 기각한다. 관련 의사결정 근거: Hay et al. 위 URL.

### 3.5 AoI와 추정오차는 동치가 아니다

Ornee & Sun, “Sampling and Remote Estimation for the Ornstein-Uhlenbeck Process through Queues: Age of Information and Beyond” (2019 공개 원고; 관련 저자 장은 2023 Cambridge University Press, Age of Information, Ch.10)은 scalar Gauss–Markov 설정에서 sampler가 현재 신호에 접근할 수 있을 때 instantaneous estimation error에 기반한 표본화가 더 적합하며, 신호값을 모를 때 age penalty 문제로 축약됨을 보인다. https://arxiv.org/abs/1902.03552 ; https://doi.org/10.1017/9781108943321.010

Kam et al. (2018), IEEE INFOCOM Workshops, “Towards an effective age of information: Remote estimation of a Markov source”는 특정 Markov source에서 zero-wait가 평균 AoI는 더 작지만 sample-at-change의 error probability가 더 낮거나 같음을 증명했다. https://doi.org/10.1109/INFCOMW.2018.8406891

직접 유도/권고: A_j(t)=t-u_j, u_j는 해당 엔진의 결과가 참조한 input snapshot의 생성시각. 계산 완료시각으로 바꾸면 안 된다. 최근 완료된 79초 계산도 시작 시점 상태가 바뀌었다면 stale result이다. 모델/설비/레버 constraint 버전이 바뀌면 age와 무관하게 무효화한다. AoI는 단독 목표가 아니라 최대 staleness guard로 사용한다.

## 4. (c) 3D 내부 비율과 재학습: 오경보·무검출·유해한 학습을 분리

### 4.1 3D 영역은 정상분포와 같지 않다

polygon의 실제 구현이 convex polytope인지, 2D projection polygon들의 조합인지, concave surface인지 not found. 다음은 고정 영역 S⊂R^3에서의 반례이며 hull에만 해당하면 명시한다.

**직접 유도 A — projection loss.** d×3 orthonormal loading P에 대해 P^T v=0인 v≠0이면 P^T(x+v)=P^T x. 버린 축에서 큰 변화가 있어도 inside ratio는 동일. residual score Q=||(I-PP^T)(x-mu)||^2를 함께 감시한다. 특정 이상이 정상분포에 맞춘 PCA 방향에서 강조되지 않는다는 공정 연구 “Fault-relevant Principal Component Analysis (FPCA) method for multivariate statistical modeling and process monitoring”, Chemometrics and Intelligent Laboratory Systems 133 (2014):1–16, https://doi.org/10.1016/j.chemolab.2014.01.009 ; Jackson & Mudholkar (1979), Technometrics 21, https://www.stat.cmu.edu/technometrics/70-79/VOL-21-03/v2103341.pdf

**직접 유도 B — convexification.** 정상 cluster 두 개 사이의 저밀도 비정상 공간도 convex hull에 포함될 수 있다. 반면 정상 꼬리 표본은 유한 hull 밖에 나타난다. Efron (1965), Biometrika 52:331–343의 random convex hull identity를 일반 위치·iid 조건에서 쓰면

$$E[1-P(\mathcal H_n\mid X_{1:n})]=E[V_{n+1}]/(n+1).$$

V_(n+1)은 n+1 표본 hull 극점 수. 새 표본이 밖에 나갈 확률과 그 표본이 극점인 확률의 exchangeability에 따른다. https://doi.org/10.1093/biomet/52.3-4.331

**직접 유도 C — 분포 변화가 없어도 감소.** hull의 학습표본 내부 비율은 경계를 포함하면 1인데, 새 정상 표본의 비율은 위 식 때문에 평균적으로 1보다 작을 수 있다. 같은 자료로 PCA, 도형, threshold까지 정하면 평가 누출이다.

**실증.** Rabanser, Günnemann & Lipton (2019), NeurIPS 32, “Failing Loudly”는 여러 종류의 dataset shift에서 dimensionality reduction 및 two-sample test를 비교했고, 해당 실험에서 pretrained classifier 기반 축소 및 two-sample testing이 좋았으며 shift의 유해성 판단에는 domain discrimination이 유용했다고 보고했다. 임의의 세 축이 충분하다는 보장이 아니다. https://proceedings.neurips.cc/paper/2019/hash/846c260d715e5b854ffad5f70a516c88-Abstract.html

### 4.2 Inside ratio의 정확한 오경보 식과 반복 검사

Z_i=1(X_i∈S), p=P(X∈S), p_hat=(1/m)sum Z_i, m은 관측 점 수. S와 변환기를 고정하고 정상 calibration probability p0를 안다고 가정하며 독립이면 K=m p_hat~Binomial(m,p0). p_hat<tau에서 alarm이면 한 검사 false alarm 확률은

$$\alpha_1=\sum_{k=0}^{\lceil m\tau\rceil-1}{m\choose k}p_0^k(1-p_0)^{m-k}.$$

이는 strict inequality와 정수 절삭을 반영한 직접 유도식이다. p0의 calibration 오차도 포함해야 한다.

가정 예시(실측 아님): m=20, p0=.95, tau=.9라면 K≤17에서 alarm. 확률은 1-sum(k=18..20) Binomial mass, 약 .0755. 독립 비중첩 window 20개라면 적어도 한 번 오경보 확률 1-(1-alpha1)^20≈79%. 같은 판에서 겹치는 window에는 이 독립 반복 공식이 정확하지 않다. 장기 운영에 필요한 경보 예산을 따로 설계해야 한다.

정상 지시변수의 autocorrelation rho_Z(k)가 있으면 직접 전개하여

$$\operatorname{Var}(\hat p)=\frac{p(1-p)}m\left[1+2\sum_{k=1}^{m-1}(1-k/m)\rho_Z(k)\right].$$

대괄호가 크면 실제 독립 정보량은 작다. 음의 상관에서는 반대일 수 있다. effective sample size는 분산 근사이며 tail probability를 보장하지 않는다. 공장 SPC의 독립 가정 문제: Zhang (2001), Journal of Applied Mathematics and Decision Sciences, NIST https://www.nist.gov/publications/statistical-process-monitoring-autocorrelated-data ; Zhang & Pintar (2014), https://www.nist.gov/publications/monitoring-process-variability-stationary-process-data

여러 센서·상태·단계 검사에서 union bound Pr(union A_i)≤sum Pr(A_i)를 고려한다. 목표는 per-test alpha가 아니라 정상 운전 hour당 false alarms, 첫 경보까지의 시간, 재학습 요청 및 배포율이다. 교환가능하지 않은 시계열에서 일반 conformal 보증이 그대로 성립하지 않고 block permutation이 조건부 근사 타당성을 제공한다는 연구: Chernozhukov, Wüthrich & Zhu (2018), COLT PMLR 75:732–749, https://proceedings.mlr.press/v75/chernozhukov18a.html

### 4.3 One-class, PSI, ADWIN, Page–Hinkley의 각기 다른 무검출

| 방법 | 실패 조건 | 근거 |
|---|---|---|
| One-class SVM/SVDD | 정상 학습집합 오염, 정상 희소 모드 부족, kernel 폭·정규화 의존. nu는 학습 문제의 outlier/support-vector 성질에 대한 모수이지 장기 공장 오경보율 아님 | Schölkopf et al. (2001), Neural Computation https://doi.org/10.1162/089976601750264965 ; Tax & Duin (2004), Machine Learning https://rduin.nl/papers/ML_SVDD_04.pdf |
| PSI | binning·표본크기 의존, zero bin logarithm 발산, 보편 0.1/0.25를 통계적 유의수준으로 오용 | Yurdakul & Naranjo (2020), Journal of Risk Model Validation https://files.wmich.edu/s3fs-public/attachments/u730/2022/PSIfinal.pdf |
| ADWIN | bounded scalar stream의 평균 차이 가정. 강한 자기상관, 반복검정, 상태오분류, 평균이 동일한 drift에서는 목적과 맞지 않음 | Bifet & Gavaldà (2007), SDM https://doi.org/10.1137/1.9781611972771.42 ; NIST https://www.nist.gov/publications/statistical-process-monitoring-autocorrelated-data |
| Page–Hinkley/CUSUM | 누적 평균 변화에 맞춘 조정. 짧은 pulse, 분산 변화, 양/음 교대 변화에서 실패 가능. delta, threshold, reset 구현에 의존 | Page (1954), Biometrika https://doi.org/10.1093/biomet/41.1-2.100 ; Omar et al. (2024) https://doi.org/10.1109/ICT4S64576.2024.00026 |

**직접 유도 — PSI.** p_i,q_i는 고정 K개 bin의 reference/current probability.

$$\mathrm{PSI}=\sum_{i=1}^K(q_i-p_i)\log(q_i/p_i).$$

q_i=p_i+delta_i, p_i>0, |delta_i|≪p_i이면 Taylor 전개로 PSI≈sum delta_i^2/p_i. 독립 multinomial 표본 크기 n0,n1에서 동일 모집단 아래 n_*=(1/n0+1/n1)^(-1)이라 놓으면 n_* PSI가 asymptotic chi-square(K-1)에 접근한다(고정 bins, 양의 cell mass, 충분한 표본). 실제 시계열 의존·작은 cell·adaptive bin·smoothing에서는 이 근사가 보장되지 않는다. 같은 PSI=.1도 표본수에 따라 의미가 다르다. 위 Yurdakul & Naranjo 참고. 센서별 주변분포는 동일하지만 joint correlation이 바뀌면 개별 PSI는 0이어서 공정 관계 변화는 놓칠 수 있다.

ADWIN의 원 보증을 혼동하지 않기 위해 [0,1] 범위 독립 score의 두 subwindow n0,n1에 대해 고정 split 한 개의 Hoeffding-based two-sided 충분조건을 직접 유도하면

$$\epsilon=\sqrt{\tfrac12(1/n_0+1/n_1)\log(2/\delta)}.$$

delta는 검사 오류확률 한도. 이것은 실제 ADWIN adaptive multiple split 보정식이 아니다. 원 논문: https://doi.org/10.1137/1.9781611972771.42

직접 유도: X가 균등 -1/+1에서 -3/+3으로 변하면 평균은 0 그대로, 분산은 1→9. mean-change detector의 목표 평균 변화가 없다. X^2, absolute innovation, residual loss를 보면 변화가 드러나지만 다중검정 비용이 추가된다. CUSUM의 전형적인 양의 평균 shift는 S_t=max(0,S_(t-1)+X_t-mu0-k), S_t>h에서 alarm. k와 h는 원 관측단위 또는 정규화 단위. Page–Hinkley running mean, forgetting, reset은 구현별로 따로 명시한다.

### 4.4 직접적인 부정적 비교 결과

Barros & Santos (2018), Information Sciences 451–452:348–370, “A large-scale comparison of concept drift detectors”는 완전 라벨된 인공 stream에서 14개 구성과 두 base classifier를 비교했다. 인용이 많은 방법도 나쁜 구성에 속했고, 정확한 drift 위치 검출이 반드시 classifier 정확도를 최적화하지 않음을 지적했다. https://doi.org/10.1016/j.ins.2018.04.014

Hinder, Vaquet, Brinkrolf & Hammer (2023), ICPRAM pp.164–175, “On the Hardness and Necessity of Supervised Concept Drift Detection”는 여러 감독형 drift detector의 민감도·특이도가 부족하다는 실험 결과를 보고했다. https://www.scitepress.org/PublishedPapers/2023/117975/ ; https://doi.org/10.5220/0011797500003411

Lukats, Zielinski, Hahn & Stahl (2025; 온라인 2024), International Journal of Data Science and Analytics 19:1–31, fully unsupervised benchmark는 분석 대상 10개 중 7개를 실제 11개 stream에서 평가했다. 3개는 실행 속도 또는 우연성 문제로 제외했고 일부 평가 지표의 문제도 보고했다. https://link.springer.com/article/10.1007/s41060-024-00620-y

이 실증들은 detector hit rate가 후속 학습·의사결정 품질의 충분조건이 아니라는 관점을 지지한다. AMS의 경제적 해소율에 대한 detector별 직접 비교는 not found.

## 5. (d) 비정상 regime: 정상 변화를 고장으로, 고장을 정상으로 학습

### 5.1 상태별 clock도 상태 분류가 틀리면 안전하지 않다

직접 유도: 두 정상 모드 Q_t∈{0,1}, X_t=mu_(Q_t)+eta_t, eta_t는 독립 zero-mean noise, Q_t는 stationary symmetric Markov chain, 매 tick 모드 변경 확률 a라고 두면 k>0에서

$$\operatorname{Cov}(X_t,X_{t+k})=\frac{(\mu_1-\mu_0)^2}{4}(1-2a)^k.$$

각 모드 내부 값은 독립이어도 전체에 장기 ACF가 나타난다. 혼합 MI, spectrum, entropy는 센서 dynamics가 아닌 mode dwell을 반영할 수 있다. 상태별 추정도 ramp, misclassified fault, unknown mode가 들어가면 오염된다. 인접 공정 근거: Zhu, Song & Palazoglu (2012), Journal of Process Control, https://doi.org/10.1016/j.jprocont.2011.08.002 (Markov 식은 직접 유도).

반증 시나리오: 정상 recipe 전환, 고장→오분류된 정상 상태, 과거 모드 복귀, short dwell, unknown regime, 다중 장비 동시 ramp. ground-truth mode oracle과 실제 state classifier를 나누어 state classification 오류와 clock 오류를 분리한다. oracle은 평가에만 사용한다.

### 5.2 Covariate 변화, concept 변화, 경제적 위험은 다르다

Podkopaev & Ramdas (2022), ICLR, “Tracking the risk of a deployed model and detecting harmful distribution shifts”는 모든 distribution shift가 위험 증가를 유발하는 것은 아니며, benign shift를 무시하고 위험 증가를 sequentially 추적하는 접근을 제안했다. 일부 라벨의 지연도 다룬다. https://openreview.net/forum?id=Ro_zAjZppv ; https://openreview.net/pdf?id=Ro_zAjZppv

직접 유도: P_t(X)가 그대로인데 Y=f(X)에서 Y=1-f(X)로 바뀌면 입력 support/PSI/3D inside ratio가 동일할 수 있다. 반대 방향으로 입력 분포가 이동해도 P(Y|X) 및 모델 성능은 그대로일 수 있다. 위험은

$$R_t(f)=E_{P_t(X,Y)}[\ell(f(X),Y)]$$

로 정의되고 covariate drift와 동치가 아니다. 정비 승인, 소모품 제약, 경제조건의 변경은 센서 분포가 아니라 action constraint 변경일 수 있다.

**직접 유도 — 고장 정상화.** 지속적 fault 크기 b가 생겼는데 잘못 정상으로 분류하여 EWMA reference mean mu_t=(1-beta)mu_(t-1)+beta X_t를 업데이트한다면 초기 평균 0에서 E[mu_t]=b[1-(1-beta)^t], 기대 residual=b(1-beta)^t→0. 실제로 고장이 해소되지 않았는데 alarm이 사라진다. 따라서 alarm→최근 데이터 재학습→alarm 감소를 성공으로 세면 안 된다. adaptive PCA의 정상 노화 변화 적응과 고장 감지 사이의 긴장에 대한 인접 근거: “An improved weighted recursive PCA algorithm for adaptive fault detection”, Control Engineering Practice 50 (2016):69–83, https://doi.org/10.1016/j.conengprac.2016.02.010 . 이 반례의 TAKT 재현은 not found.

설계 가설: novelty alarm, 정상 모드 변경 후보, 물리 고장 후보, risk 확인, 학습 후보, 독립 검증, 배포 승인 및 rollback을 분리한다. 고장 중 또는 해소 확인 전 자료는 자동으로 정상 reference에 편입하지 않는다. 과거 모드 재등장에는 저장된 state-specific model을 먼저 평가한다. offline simulation prior도 실자료 분포와의 차이를 검증한다.

## 6. (e) 계산 절약 대 의사결정 품질 손실의 실제 반대 증거

기존 F06의 성공 사례(특정 로봇 64.7% computational time 감소 등)를 반복하지 않는다. 조건부 정리와 반대/무효 결과를 정리한다.

| 문헌 | 연구 결과 | TAKT에 그대로 이전할 수 없는 이유 |
|---|---|---|
| Meister et al., 2024, Nonlinear Analysis: Hybrid Systems | 같은 평균 표본률, 특정 큰 네트워크에서 time-triggered 우세(정리). https://doi.org/10.1016/j.nahs.2024.101494 | consensus 목적이지 고장 해소 비용 아님 |
| Meister et al., 2026, Automatica | 풍부한 정보가 절대 성능을 개선하면서 event-vs-periodic 우위를 상실하는 경우. https://doi.org/10.1016/j.automatica.2025.112768 | AMS DAG 보증 아님 |
| Omar, Bogner, Leest, Stoico, Lago & Muccini (2024), ICT4S pp.172–182 | 7 detectors ×5 synthetic datasets × abrupt/gradual 2종 ×6 classifiers=420 구성. ADWIN/HDDM_W 균형, KSWIN은 정확도 대비 에너지 부담, PageHinkley/DDM/EDDM/HDDM_A는 저에너지에도 검출 정확도가 매우 낮은 그룹으로 보고. https://doi.org/10.1109/ICT4S64576.2024.00026 ; https://arxiv.org/abs/2404.19452 | 에너지·검출 정확도 실험이지 전체 what-if wall time과 경제적 해소율 측정 아님 |
| Dasari, 2026-08-19, arXiv:2608.19488 (프리프린트, 잠정) | 3,933 runs, 3 drift regimes, 3 budget levels, 최대 5 latency levels, 3 datasets, 2 learning modes. 연구의 즉시 라벨 incremental linear learner에서 54 paired 비교 모두 refresh 정책과 no-retrain 사이 실질적으로 의미 있는 차이가 없었다고 보고. 비증분 모델에서 post-drift accuracy 15–55 percentage point 차이; abrupt/gradual에서 periodic이 두 reactive policy보다 우세, recurring에서만 reactive advantage. https://arxiv.org/abs/2608.19488 | 저자 보고. 심사 출판 및 독립 재현 not found. 공장 성능 수치로 사용 금지 |
| Barros & Santos (2018), Information Sciences | 14개 drift detector 구성, 2 classifier. 모든 상황에 좋은 검출기는 없고 위치 검출과 정확도 목표가 다름. https://doi.org/10.1016/j.ins.2018.04.014 | 완전 라벨된 stream으로 현장 delayed labels와 다름 |

packet 수 감소 ≠ engine 호출 감소 ≠ CPU/wall time 절약 ≠ 경제적 해소 품질 보존. 위 결과를 합쳐 TAKT 예상 절감률을 숫자로 추정할 수 없다. 동일 AMS end-to-end 비교는 not found.

**직접 유도 손익분기점.** 동일 기간 T에 고정 clock N_P회, event clock N_E회 실행. 평균 엔진 비용 c_P,c_E, gate 검사 횟수 M과 비용 c_g, 재학습 C_R, queue/복원/재검증 C_Q를 모두 CPU-s 등 동일 단위로 둔다.

$$C_P=N_Pc_P+C_{P,\mathrm{other}},\quad C_E=N_Ec_E+Mc_g+C_R+C_Q.$$

c_P=c_E=c인 경우 절약 조건은 (N_P-N_E)c > M c_g + C_R + C_Q - C_(P,other). 호출 횟수만 보면 overhead를 놓친다. CPU-s 절약과 실시간 deadline 성공은 다르다.

**직접 유도 대기 반례.** 비선점 worker 하나에 여러 공정이 동시에 trigger되고 각 job이 79초면 두 번째 job은 빨라도 158초. 동일 120초 deadline이면 한 건은 실패한다. 위상 분산한 fixed clock이 동시 충돌을 줄이는 경우가 있다. 반면 위상 분산은 onset 직후 지연을 늘릴 수 있으므로 항상 유리하다는 의미는 아니다. D_j=W_j+C_j[wall s]로 대기+실행시간을 합산하고 deadline d_j를 초과하면 usable 결과가 없다고 기록한다. 실제 worker 수·병렬화 성능은 not found.

## 7. 부정 결과가 가려지는 평가 오류 및 재현 사례

Wu & Keogh (2023, 온라인 2021), IEEE Transactions on Knowledge and Data Engineering 35(3):2421–2429, “Current Time Series Anomaly Detection Benchmarks are Flawed and are Creating the Illusion of Progress”는 유명 TS anomaly dataset의 triviality, 비현실적인 anomaly 밀도, 오라벨, run-to-failure 편향을 조사했다. https://doi.org/10.1109/TKDE.2021.3112126 ; https://arxiv.org/abs/2009.13807

Kim, Choi, Choi, Lee & Yoon (2022), AAAI 36(7):7194–7201, “Towards a Rigorous Evaluation of Time-Series Anomaly Detection”은 point adjustment가 random anomaly score도 높은 성능처럼 보이게 할 수 있고, point adjustment 제거 후에도 학습하지 않은 모델이 기존 방법과 비슷한 성능을 낸 경우를 보고했다. https://ojs.aaai.org/index.php/AAAI/article/view/20680

직접 유도: 무작위 탐지 확률 p인 독립 timestamp l개에서 한 점이라도 맞으면 전체 사건을 맞힌 것으로 보정할 경우 hit 확률은 1-(1-p)^l. p=.1,l=30이라면 약 95.8% 구간에서 한 번은 맞지만 deadline 내 행동으로 이어졌다는 보장이 없다. 길게 지속하는 fault가 짧은 fault보다 쉬워진다.

우리 평가의 위험: 62개 pinned moment는 정답지로만 사용한다. clock을 pinned moment에 강제로 실행하면 놓친 사건을 평가할 수 없다. 종료 후 탐지·레버 불가·deadline 초과를 분모에서 제거하지 않는다. 고장 주입시점 분석과 정상구간 포함 causal continuous replay를 구분한다. 독립 시드와 연속 정상 구간을 사용하고 benchmark 설정이나 판정 계약을 final seed 결과에 따라 바꾸지 않는다. 위 Wu/Keogh, Kim et al.의 평가 비판을 적용한 설계 가설이다.

## 8. 보수적 정보 시계 설계 및 실패 조건

정보 간격 자체는 폐기하지 않고 검증되지 않은 실행 권한을 주지 않는다. 아래는 코드 변경 확정이나 문헌상 최적 보장이 아니라 검증할 설계 가설이다.

### 8.1 권한을 분리한 세 겹 시계

| 겹 | 기능 | 실패 시 fallback |
|---|---|---|
| A 관측 | 기본 미세 취득 + 저비용 onset/state/constraint 검사; raw audit 저장 | unknown mode에서 느린 취득 금지; 낮은 MI로 raw channel 차단 금지 |
| B 추론 | 상태 posterior, residual, input version에 따른 DAG invalidation; pattern/PCA/ranking/원인별 TTL | 다른 상태의 옛 결과 재사용 금지; 표본 부족이면 frozen baseline 및 uncertainty |
| C 행동 | 예상 loss 감소·실행 가능성·deadline·실제 계산비 기반 what-if queue | 이미 해소, 레버 소진, stale snapshot, 마감 초과는 취소/보류; 중요 행동 가능 사건은 hard trigger |

엔진 j마다 최소 재호출간격 T_min,j, 최대 stale T_max,j, state/schema/model version, input watermark u_j, 예상 실행시간 C_hat,j, deadline d_j를 둔다. 물리 simulator tick과 wall-clock 초는 별도 단위이며 직접 더하지 않는다. 운영 상태 전환·입력 버전 변경·실행 가능 레버 집합 변경·안전 경보는 hard invalidation이다.

$$\mathrm{due}_j=\mathrm{hard\_invalidate}_j\lor[A_j\ge T_{\max,j}]\lor[A_j\ge T_{\min,j}\land\hat V_j>0].$$

due는 필요 표시에 불과하며 즉시 실행이나 안전 보장이 아니다. worker 투입 전 deadline, version, feasibility를 검사한다. stale 결과로 이전 행동을 실행하지 않는다. deadline을 맞출 수 없다면 무근거 레버 조작 대신 명시적인 보류/no-action 또는 검증된 안전 fallback. timeout은 실패로 기록한다. 근거: Scheres et al. https://doi.org/10.1016/j.automatica.2023.111305 ; Hay et al. https://arxiv.org/abs/1207.5879 ; Ornee & Sun https://arxiv.org/abs/1902.03552

프로젝트 원칙에 맞추어 고정된 상위 5개 장비 등 임의 숫자를 강제하지 않는다. posterior 불확실성, 장비별 가능 레버, 비용, 순위 gap, 잔여 시간으로 screening 깊이를 결정한다. 여러 계산이 상보적인 경우 one-step VoI threshold를 절대 금지조건으로 쓰지 않는다.

### 8.2 별도의 재학습 판정 계약

PCA/standardization과 정상 영역 S는 frozen incumbent version에 묶고 inside ratio를 독립 calibration으로 보정한다. score-space support, residual-space, 관계 변화, 상태 신뢰도, 실제 위험을 따로 기록한다. novelty만으로 모델 교체하지 않고 정상 변화 확인 또는 실제 위험 증가, 독립 replay에서 incumbent 대비 개선, 희귀 fault 성능 보존을 조건으로 promote한다. 동등/불확실/표본 부족이면 기존 모델 유지. 근거: Podkopaev & Ramdas https://openreview.net/forum?id=Ro_zAjZppv ; Lukats et al. https://link.springer.com/article/10.1007/s41060-024-00620-y

재학습 요청과 active model 배포를 분리하고 훈련·검증·배포·rollback 시간까지 비용에 넣는다. no-retrain, periodic retrain도 비교한다. 정상 reference 변경에 의해 fault가 감춰지면 rollback한다.

### 8.3 이 권장 설계의 반증표

| 예상 실패 | 시험 |
|---|---|
| hard event 검사도 생략 | pulse 폭·시작 위상·센서 누락 sweep, 연속 causal replay |
| noise alarm queue 잠식 | white/colored noise, spike, stuck-at 및 동시 burst |
| fault가 정상 모드로 오분류 | oracle state vs actual classifier, unknown/transition 분리 |
| mode별 학습 표본 부족 | dwell 길이 및 leave-one-mode-out |
| PCA 버린 축의 고장 | low-variance direction 주입, Q와 physical residual 비교 |
| VoI 오추정/overhead | gate-only 비용, action regret, random trigger와 비교 |
| 학습으로 fault 정상화 | frozen reference shadow, 실제 물리 해소 검사 |
| cooldown 중 중요 사건 | 연쇄·중첩 fault, priority override |
| stale action 뒤늦게 실행 | 계산 도중 state/lever 승인 변경 및 version mismatch |

## 9. 반증 실험 계약

### 9.1 비교 팔과 절차

P0: 현재 실제 켜진 AMS 고정/기존 시계의 기준판. P1: 동일 평균 자원 예산의 잘 조정된 fixed clock 및 phase-staggered variant. E0: 현재 정보간격을 직접 engine recompute에 적용. E1: gate+TTL+hard invalidation. E2: E1+재학습 계약. R0: 같은 호출수의 무작위 trigger. Full-observation oracle은 예산 없는 상한 및 누락 분석용으로만 쓰고 동등 비교하지 않는다.

A acquisition, B embedding/history, C recomputation, D retraining을 한 번에 바꾸지 않고 개별 ablation 후 조합을 비교한다. 미세 취득 동일 trace에서 frozen causal offline replay로 감지·스케줄 검증. 행동으로 다음 상태가 달라지는 종단 시험은 동일 seed와 외생 사건으로 closed-loop 재실행한다. 고정 trace만으로 정책의 장기 물리 해소를 판정하지 않는다. 내생 상태까지 강제로 동일하게 만들지 않는다.

학습/threshold tuning seed, calibration seed, sealed test seed/판을 분리한다. 겹치는 window와 동일 fault의 여러 순간은 같은 event/seed block에 둔다. 정상 long-run 및 state transition이 많은 판도 포함한다. 참고: Wu & Keogh https://doi.org/10.1109/TKDE.2021.3112126 ; Kim et al. https://doi.org/10.1609/aaai.v36i7.20680 ; Chernozhukov et al. https://proceedings.mlr.press/v75/chernozhukov18a.html

### 9.2 정의와 판정식(제안)

| 지표 | 정의 |
|---|---|
| 총 계산 절감 | 1-C_E/C_P, 동일 측정 범위의 CPU-s와 wall-s 각각 산출 |
| 갱신률 | 유효 완료 수 / simulated operating hour, 호출·완료·취소 분리 |
| deadline miss | usable result가 마감 내 없었던 사건 수 / 해당 마감이 있는 모든 사건 |
| 감지 지연 | first causal alarm tick - injected onset tick; 미검출 별도 censor/miss |
| 오경보 | false alarm episode / 정상 운전 simulated hour, first-alarm/ARL 별도 |
| 재학습 오경보 | 정상 변화/무변화에서 불필요한 요청·배포 / 정상 운전 hour |
| 장비 적중 | 실제 첫 추천 정답 장비 비율, 실제 평가 후보의 정답 포함률 및 rank; 후보수 기록 |
| 원인/레버 | 원인 정답 및 실제 feasible linked lever / 사전 정의 전체 평가 가능 사건 |
| 물리 해소 | 정해진 시간 내 물리 해소 사건 / 전체 동일 사건 집합 |
| 경제 해소 | 기존 모든 요구 seed 경제조건까지 통과한 사건 / 동일 전체 집합 |
| paired regret | L_E,i-L_P,i, 안전·비용·해소 별도 |

pair 단위 i는 독립으로 취급할 수 있는 seed 또는 board-seed cluster. 추정량

$$\widehat\Delta=n^{-1}\sum_{i=1}^n(L_{E,i}-L_{P,i}).$$

한 run의 여러 사건을 독립 반복으로 취급하지 않는다. 비용에서 upper confidence limit가 사전 정의 noninferiority margin 이하이고, compute saving lower confidence limit가 목표 이상이며, 안전·rare fault 조건을 동시에 통과해야 채택한다. 허용 margin과 필요한 seed 수는 제품 판정 계약에서 정할 것이며 근거 없는 수치 제안은 하지 않는다(not found).

**바닥 효과.** 기준 0/81, 정보 시계도 0/81이면 품질 유지로 승인하지 않는다. 81개가 독립 Bernoulli라고 가정할 때조차 0건 성공의 one-sided 95% upper bound는 직접 유도식 1-.05^(1/81)≈3.63%. 실제 seed 내 의존성에서는 적용할 수 없다. 0건은 성공확률이 정확히 0이라는 증거가 아니다.

### 9.3 어떤 결과에서 폐기 또는 격하할 것인가

- P1/R0가 동등 자원에서 적은 missed short event, 더 좋은 행동/해소를 보이면 정보간격 특유의 기여가 없거나 음수.
- 안정 정상구간의 inside-ratio false alarms가 재학습 예산을 잠식하면 trigger 격하.
- residual-only fault에서 무검출이면 3D inside ratio 단독 채택 기각.
- mode transition 직후 rank 악화·deadline miss 지속이면 그 전환에서 fixed fallback.
- gate/retraining을 포함한 total CPU 또는 deadline에서 이득이 없으면 계산 절약 주장 기각.
- 물리 고장이 남았는데 학습 후 alarm만 감소하면 fault-normalization 의심.
- 정답 장비 평가/실행 가능 레버 검토를 줄인 결과가 0/81 동률이라도 승인하지 않는다.

위 조건은 프로젝트를 위한 검증 계약 초안이며 실제 실험은 하지 않았다. 사용자 승인 없이 제품 margin·센서 취득 한도·보호 기준을 확정하지 않는다.

## 10. not found 및 조사 제한

| 항목 | 이번 조사 판정 |
|---|---|
| 동일 MI/entropy 취득주기+pattern window+1/4 jitter 전체 조합의 반도체 공장 검증 | not found |
| Kadec 정리가 AMS quarter rule의 직접 출처임을 입증한 문서 | not found |
| 3D polygon의 보편 inside threshold, 장기 false alarm 보증 | not found |
| 실제 polygon 형식, jitter 의미, entropy/GCMI estimator 옵션, 정상 reference 갱신 코드 | not found; 사용자 질문 및 기존 보고서에서 확인한 범위만 사용 |
| 12공정의 실제 event-clock 대 fixed-clock 계산–종단 해소 trade-off | not found |
| 79초의 latency 분포, worker 수와 병렬 성능, gate 비용 | not found |
| 2026 Dasari 프리프린트의 심사 출판 및 독립 재현 | not found |
| 반대 문헌의 TAKT 구현 재현 결과 | not found; 위 실험은 제안 |

정보 시계가 쓸모없다는 뜻이 아니다. 계산 절감과 결정 품질 보존을 실제로 함께 검증하기 전에는 정보 간격에 모든 엔진의 실행 권한을 주지 말자는 결론이다. 현재 실제 병목인 장비 선정, 실행 가능한 레버, 경제조건과 계산 기한을 정보 시계가 대신 해결한다는 주장은 채택하지 않는다.

## 11. 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 변경 권고 | 지원 출처 |
|---|---|
| MI 첫 최소를 필수 규칙으로 삼지 않고 no-minimum 및 추정 불확실 상태 허용 | Papana & Kugiumtzis (2009) https://arxiv.org/abs/0904.4753 ; Paninski (2003) https://doi.org/10.1162/089976603321780272 ; McAllester & Stratos (2020) https://proceedings.mlr.press/v108/mcallester20a.html |
| MSE scale을 acquisition clock으로 해석하지 않음; scale별 분산·aliasing·짧은 표본 검증 | Kosciessa et al. (2020) https://doi.org/10.1371/journal.pcbi.1007885 ; Humeau-Heurtier (2015) https://doi.org/10.3390/e17053110 |
| 1/4 지터를 제한된 표본 복원 정리와 구별, physical deadline으로 보정 | Ramos & Sousa (2023) https://doi.org/10.2140/apde.2023.16.2327 ; AMS 보증 not found |
| 동일 자원의 강한 fixed clock을 유지하고 다중 엔진 burst·coupling 시험 | Meister et al. (2024) https://doi.org/10.1016/j.nahs.2024.101494 ; Meister et al. (2026) https://doi.org/10.1016/j.automatica.2025.112768 |
| 잡음 폭주와 stale을 별도 제약으로 관리, 미세 관측 및 hard invalidation | Scheres et al. (2024) https://doi.org/10.1016/j.automatica.2023.111305 ; Heemels et al. (2013) https://doi.org/10.1109/TAC.2012.2220443 ; Ornee & Sun https://arxiv.org/abs/1902.03552 |
| entropy와 행동 가치 분리, 계산의 상보성과 레버 feasibility 반영 | Hay et al. (2012) https://arxiv.org/abs/1207.5879 |
| 3D inside ratio는 보조 지표; residual·독립 calibration·block 평가·장기 오경보율 | Efron (1965) https://doi.org/10.1093/biomet/52.3-4.331 ; Rabanser et al. (2019) https://proceedings.neurips.cc/paper/2019/hash/846c260d715e5b854ffad5f70a516c88-Abstract.html ; Chernozhukov et al. (2018) https://proceedings.mlr.press/v75/chernozhukov18a.html |
| novelty, 실제 risk 증가, 모델 승격 분리; ADWIN/Page–Hinkley에 자동 승인 권한 부여 금지 | Podkopaev & Ramdas (2022) https://openreview.net/forum?id=Ro_zAjZppv ; Barros & Santos (2018) https://doi.org/10.1016/j.ins.2018.04.014 ; Lukats et al. (2025) https://doi.org/10.1007/s41060-024-00620-y |
| detector 자체 비용 및 no-retrain/periodic 포함 예산 비교 | Omar et al. (2024) https://doi.org/10.1109/ICT4S64576.2024.00026 ; Dasari (2026, 프리프린트) https://arxiv.org/abs/2608.19488 |
| pinned moment 평가 누출 금지, 0/81 동률로 승인하지 않고 deadline 및 종단 해소 평가 | Wu & Keogh (2023) https://doi.org/10.1109/TKDE.2021.3112126 ; Kim et al. (2022) https://doi.org/10.1609/aaai.v36i7.20680 |
