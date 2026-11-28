---
id: F06-webgpt-adjacent
question_id: F06
domain: factory-sim
source: webgpt-adjacent
title: 정보량으로 샘플링 간격 · 계산 시계 정하기 · 다시 학습할 때
origin: 무백의 원래 방법 — 정보량이 샘플링/패턴 간격을 정하고, 3D 다각형 안 비율이 떨어지면 재학습
---
# F06 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F06 · 이웃 분야 · 최근 동향

## 0. 조사 범위와 결론

### 0.1 선행 조사와 이번 보고서의 범위

저장소의 선행 일반 조사인 [research-loop/results/F06/webgpt.md](https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F06/webgpt.md)를 먼저 확인했다. 그 문서의 기본 정의와 일반적인 방법론을 반복하기보다는, 이번 보고서는 2021~2026년 인접 분야의 새 연구와 실제 산업 적용을 중심으로 보완한다. 특히 다음 자료를 우선했다.

- 실제 제조업에서 시간 기반 데이터와 이벤트 기반 데이터를 비교한 2026년 연구
- 반도체 제조의 다중 장비·다중 모달 드리프트 감지 연구
- 센서 네트워크의 value-of-information(VoI), age-of-information(AoI), age-of-incorrect-information(AoII)
- 제어 분야의 event-triggered / self-triggered MPC와 계산 자원 배분
- 시계열 드리프트 감지의 실제 벤치마크, PSI의 통계적 성질, conformal false-alarm 제어
- mutual information 및 multiscale entropy 추정의 최근 개선과 한계

이번 보고서에서 “정보 시계(information clock)”는 표준화된 단일 알고리즘 명칭으로 확인되지 않았다. 문헌에서 이에 대응하는 개념은 event-triggered sampling, self-triggered control, value-based active sensing, AoI/AoII scheduling, drift-triggered adaptation 등으로 나뉜다. 따라서 AMS의 정보 시계는 이들을 조합한 설계 개념으로 취급한다.

### 0.2 핵심 결론

**센서 샘플링 간격, 패턴 윈도, 모델 재학습 시점, 의사결정 엔진 재실행 시점은 서로 다른 변수다.** 이 네 가지를 하나의 정보량 점수로 결정하면 정상 상태 전환을 드리프트로 오인하거나, 짧은 고장을 놓치거나, 비용이 큰 what-if를 가치가 낮은 시점에 실행할 수 있다.

권장 구조는 다음과 같다.

1. 센서 샘플링은 물리적 대역폭·잡음·고장 지속시간·탐지 지연으로 제한한다.
2. 패턴 윈도는 자기상관·상호정보량·멀티스케일 특성과 함께 실제 고장 지속시간 및 공정 응답으로 정한다.
3. 재학습은 데이터 분포 변화만이 아니라 예측·진단 성능 저하와 운전 상태를 함께 확인한 뒤 실행한다.
4. 의사결정 엔진은 신호 엔트로피가 아니라 **예상 의사결정 손실 감소량(VoI) / 계산 비용**을 기준으로 실행한다.
5. 정보 시계와 별도로 주기적 heartbeat, 최대 무응답 시간, 긴급 이벤트 경로를 유지한다.

이 설계는 제어 분야의 자원 제한 MPC와 센서 네트워크의 task-aware scheduling에서 아이디어를 가져오지만, 그 분야의 안정성·최적성 보장을 AMS의 원인 진단 엔진에 그대로 옮길 수는 없다.

### 0.3 근거의 등급

| 구분 | 이 보고서에서의 의미 |
|---|---|
| 확립된 결과 | 가정이 명시된 수학적 성질 또는 반복적으로 검증된 원리. 예: band-limited 신호의 Nyquist 조건, exchangeability 아래 conformal rank의 유효성 |
| 일반적인 실무 관행 | ACF/AMI 지연 선택, PSI 경보 구간, send-on-delta, one-class SVM 등. 쓸 수 있지만 보편적 최적성이나 보편적 false-alarm 보장은 아님 |
| 연구 중·논쟁적 | 특정 공정·데이터·모델 가정에서만 입증된 계산 절감, 자동 재학습, 다중 엔진 스케줄링 |
| not found | 2026-11-29까지 확인한 공개 문헌에서 해당 조건을 직접 검증한 근거를 찾지 못함 |

---

## 1. 먼저 분리해야 할 네 가지 시간

다음 기호를 사용한다.

- \(\Delta_s\): 센서 \(s\)의 실제 샘플링 간격(초)
- \(\tau_s\): 임베딩 지연(초 또는 샘플 수)
- \(W_s\): 패턴·특징 추출 윈도 길이(초)
- \(T_j\): 의사결정 엔진 \(j\)의 재실행 간격
- \(A_j(t)\): 엔진 \(j\)가 사용하는 가장 오래된 핵심 입력의 정보 나이
- \(c_j\): 엔진 \(j\)의 계산 비용(초, CPU/GPU 시간 또는 표준화된 계산 단위)
- \(B\): 한 번의 의사결정에 허용되는 총 계산 예산
- \(s(t)\): 운전 상태(off, idle, full power, ramp-up 등)

| 시간 변수 | 답해야 하는 질문 | 주된 근거 |
|---|---|---|
| \(\Delta_s\) | 물리적으로 어떤 속도의 변화를 놓치면 안 되는가? | 대역폭, anti-alias filter, 이벤트 지속시간 |
| \(\tau_s\) | 과거와 현재를 어떤 지연으로 비교해야 패턴의 중복이 줄어드는가? | ACF, AMI, 상태공간 임베딩 |
| \(W_s\) | 고장의 발생·전개·회복을 어느 길이의 관측으로 표현할 것인가? | 공정 응답시간, 고장 지속시간, 예측 성능 |
| \(T_j\) | 다음 계산을 늦추면 의사결정 손실이 얼마나 커지는가? | VoI, 예상 regret, AoII, hard deadline |

특히 AMI의 첫 번째 국소 최소값은 일반적으로 상태공간 임베딩의 지연을 고르는 데 쓰이는 값이지, 센서의 물리적 샘플링 주기를 직접 정하는 값이 아니다. \(\tau_s=k\Delta_s\)처럼 샘플 간격과 임베딩 지연을 분리해야 한다. Fraser와 Swinney(1986)는 상호정보량을 이용한 임베딩 지연 선택을 제안했다. 원문: https://doi.org/10.1103/PhysRevA.33.1134

현재 AMS의 “샘플링 간격의 1/4” jitter band에 대해 보편적으로 정당화된 25% 규칙은 찾지 못했다(not found). 시간 오차는 장비의 timestamp 정확도와 실제 샘플 간격의 분산으로 측정하는 것이 타당하다. NIST의 digitizing 지침도 샘플링, aliasing, 시간 오차와 잡음의 상호작용을 별도로 다룬다. NIST 자료: https://tf.nist.gov/phase/Properties/Section10.htm

---

## 2. 데이터에서 샘플링 간격과 패턴 윈도를 정하는 방법

### 2.1 자기상관: 선형 시간 의존성을 보는 도구

정상 시계열 \(X_t\)의 자기상관은 다음과 같다.

\[
\rho(k)=
\frac{\operatorname{Cov}(X_t,X_{t-k})}
{\operatorname{Var}(X_t)}
\]

첫 번째 영점 또는 감소 시간(e-folding time)을 시간 의존성의 척도로 삼을 수 있다. 이 값은 패턴의 중복성이 얼마나 오래 지속되는지, 과거 샘플을 몇 개까지 비교할지 결정하는 데 도움이 된다.

그러나 자기상관은 선형 의존성만 본다. 비선형 관계가 강한 신호에서는 \(\rho(k)\)가 작아도 정보가 남아 있을 수 있다. 또한 운전 상태가 바뀌는 구간을 하나의 긴 시계열로 계산하면 상태 간 차이가 자기상관에 섞인다. 따라서 ACF는 상태별 정상 구간 또는 국소적으로 안정된 구간에서 추정하는 것이 낫다.

### 2.2 상호정보량: 비선형 지연 의존성

두 시점의 상호정보량은 다음과 같다.

\[
I(X_t;X_{t-\tau})
=
\sum_{x_t,x_{t-\tau}}
p(x_t,x_{t-\tau})
\log
\frac{p(x_t,x_{t-\tau})}
{p(x_t)p(x_{t-\tau})}
\]

연속 변수에서는 적절한 밀도 추정 또는 copula 기반 추정이 필요하다. AMI의 첫 번째 국소 최소값은 지연 임베딩에서 중복 정보를 줄이는 후보로 사용된다. 그러나 그 값은 다음 이유로 불안정할 수 있다.

- 표본 수가 짧으면 MI 추정의 편향과 분산이 커진다.
- 잡음이 크면 최소값이 사라지거나 여러 개 생길 수 있다.
- 상태 전환이 섞이면 정상 상태의 지연 구조가 아닌 상태 혼합의 최소값을 찾을 수 있다.
- 시간에 따라 상관 구조가 변하면 하나의 전역 지연이 모든 상태에 맞지 않는다.

따라서 AMI 첫 최소값을 곧바로 \(\Delta_s\)나 \(W_s\)로 쓰지 말고, 임베딩 지연 후보로만 사용한 뒤 고장 검출·분류 성능으로 검증해야 한다. Fraser와 Swinney(1986), Physical Review A 33(2), 1134–1140: https://doi.org/10.1103/PhysRevA.33.1134

### 2.3 엔트로피율: 정보량을 초당 단위로 바꾸기

이산 정상 과정의 엔트로피율은 다음과 같이 정의된다.

\[
\bar H =
\lim_{n\rightarrow\infty}
H(X_n\mid X_1,\ldots,X_{n-1})
\quad [\text{bit/sample}]
\]

샘플링 간격이 \(\Delta_s\)이면 물리적 시간 기준 정보율은

\[
h_s=\frac{\bar H}{\Delta_s}
\quad [\text{bit/s}]
\]

로 표현할 수 있다. 이 정의는 Shannon의 정보이론에서 출발한다. Shannon(1948), Bell System Technical Journal 27:379–423, 623–656: https://doi.org/10.1002/j.1538-7305.1948.tb01338.x

중요한 점은 엔트로피율이 높은 신호가 반드시 고장 진단에 유용한 신호는 아니라는 것이다. 고주파 측정 잡음은 엔트로피를 높일 수 있지만 실제 원인 판별에 도움이 되지 않을 수 있다. 연속 센서의 differential entropy는 단위와 좌표 변환에 민감하므로, 단순히 센서 단위가 다른 채널의 엔트로피를 비교해서도 안 된다. 비교에는 공통 정규화, 고정 양자화 또는 task-specific mutual information을 써야 한다.

### 2.4 스펙트럼과 Nyquist: 물리적으로 놓치면 안 되는 대역

대역 제한된 신호의 최대 주파수를 \(f_{\max}\)라 하면 이상적인 표본화 조건은

\[
f_s>2f_{\max},\qquad
\Delta_s<\frac{1}{2f_{\max}}
\]

이다. 이는 신호가 실제로 대역 제한되어 있고, 샘플링 전에 적절한 anti-alias low-pass filter가 적용된다는 조건을 전제로 한다. Shannon(1949), Proceedings of the IRE 37(1):10–21: https://doi.org/10.1109/JRPROC.1949.232969

현장 센서의 잡음은 이상적인 대역 제한 신호가 아니다. 백색 잡음이나 짧은 충격성 잡음은 Nyquist 주파수 위에도 에너지를 가질 수 있다. 필터 없이 샘플링만 낮추면 고주파 성분이 저주파로 aliasing되어 실제 변화처럼 보일 수 있다. NIST의 digitizing 자료는 aliasing과 시간 측정 오차를 별도 문제로 다룬다: https://tf.nist.gov/phase/Properties/Section10.htm

따라서 권장 절차는 다음과 같다.

1. 센서별 PSD 또는 시간-주파수 분석으로 정상 상태와 전환 상태의 유효 대역을 구한다.
2. anti-alias filter의 차단 주파수와 전이 대역을 고려해 최소 샘플링 주기를 정한다.
3. 고장 주입 실험에서 decimation을 단계적으로 적용해 탐지 지연과 누락률이 허용 범위 안에 있는 가장 느린 주기를 선택한다.
4. 짧은 충격·스파이크가 중요한 채널은 느린 정보 시계로 낮추지 않고 고속 sentinel 또는 pre-trigger buffer를 유지한다.

즉, “정보량이 낮으니 샘플링을 느리게 한다”는 규칙은 Nyquist와 이벤트 지속시간 제약을 먼저 통과해야 한다.

### 2.5 Multiscale Entropy(MSE): 여러 시간 규모의 복잡도

시간 척도 \(\tau\)에서 coarse-graining한 시계열은

\[
y_j^{(\tau)}
=
\frac{1}{\tau}
\sum_{i=(j-1)\tau+1}^{j\tau}x_i
\]

로 정의할 수 있다. MSE는 각 척도에서 coarse-grained 시계열의 Sample Entropy를 계산한다. Sample Entropy의 기본 형태는

\[
SampEn(m,r,N)
=
-\ln\left(\frac{A^{m+1}(r)}{B^m(r)}\right)
\]

이다. 여기서 \(m\)은 임베딩 차원, \(r\)은 패턴 일치 허용 거리, \(A\)는 길이 \(m+1\)의 일치 쌍, \(B\)는 길이 \(m\)의 일치 쌍 수다. Richman과 Moorman(2000), American Journal of Physiology—Heart and Circulatory Physiology 278:H2039–H2049: https://doi.org/10.1152/ajpheart.2000.278.6.H2039

Costa, Goldberger와 Peng(2002)는 복잡한 생리 시계열을 여러 시간 척도에서 평가하는 MSE를 제안했다. Physical Review Letters 89:068102: https://doi.org/10.1103/PhysRevLett.89.068102

MSE는 “어떤 시간 규모에서 신호의 복잡도가 변하는가”를 보는 데 유용하지만, 그 자체가 최적 샘플링 간격을 주지는 않는다. 다음 주의가 필요하다.

- coarse-graining 척도가 커질수록 남는 샘플 수는 대략 \(N/\tau\)로 감소한다.
- 짧은 윈도에서 큰 \(\tau\)를 계산하면 일치 쌍이 부족해 추정량의 분산이 커진다.
- 고정된 \(r\)을 원 신호의 표준편차에만 맞추면 coarse-grained 신호의 분산 변화로 체계적 편향이 생길 수 있다.
- 이벤트 기반 샘플링으로 시각 간격이 불규칙해지면 단순한 샘플 인덱스 기준 coarse-graining이 물리적 시간 척도를 보존하지 못한다.

Lu와 Wang(2021)은 MSE의 엔트로피 계산에서 scale-dependent bias를 분석했다. Entropy 23(6):659: https://doi.org/10.3390/e23060659

Manis, Platakis와 Sassi(2024)는 결측값이 있는 신호의 Sample Entropy를 계산할 때, 결측을 삭제하거나 보간하는 대신 임베딩 벡터 수준에서 유효 벡터를 선택하는 방법을 제안했다. Entropy 26(8):704: https://doi.org/10.3390/e26080704

이 연구는 AMS가 이벤트 기반 샘플링을 도입할 때 중요하다. 이벤트 기반 데이터의 결측은 무작위 결측과 다르다. 변화가 없어서 샘플을 보내지 않은 경우와 센서 통신 장애로 샘플이 없는 경우를 구분해야 한다.

### 2.6 빠른 상호정보량 추정: GCMI와 fastMI

Gaussian-copula MI(GCMI)는 각 변수의 순위를 정규 점수로 변환하고, 변환된 변수의 상관행렬로 MI를 계산하는 접근이다. Gaussian copula 가정 아래 다변량 정규 상관행렬 \(\Sigma\)에 대해

\[
I_{GC}(X;Y)
=
-\frac{1}{2}
\log
\frac{|\Sigma|}
{|\Sigma_X||\Sigma_Y|}
\]

로 쓸 수 있다. 주변 분포의 비정규성에 비교적 강하고 계산이 간단하다는 장점이 있지만, 실제 의존 구조가 Gaussian copula에서 크게 벗어나면 의존성의 형태를 충분히 표현하지 못할 수 있다. Ince et al. (2017), PLOS Computational Biology 13(4):e1005668: https://doi.org/10.1371/journal.pcbi.1005668

새로운 보완 후보로 Purkayastha와 Song(2024)의 fastMI가 있다. 이 방법은 copula 기반 self-consistent density estimator와 FFT를 이용해 MI를 추정하고, 사용자가 KDE bandwidth를 수동으로 조정하지 않아도 되는 추정량을 제안한다. Journal of Multivariate Analysis 201, article 105270: https://doi.org/10.1016/j.jmva.2023.105270

fastMI의 중요한 제한은 논문에서 기본 표본을 독립동일분포(i.i.d.) 복사본으로 정의한다는 점이다. 단일 시계열에서 \((X_t,X_{t-\tau})\) 쌍을 그대로 모으면 쌍들 사이에 시간 의존성이 남는다. 따라서 fastMI의 i.i.d. 이론을 그대로 시계열에 적용하면 안 된다. 상태별 구간 분리, block bootstrap 또는 block permutation으로 추정 불확실성을 확인해야 한다.

### 2.7 이 절의 실무 선택표

| 방법 | 적합한 역할 | 직접 결정하지 말아야 할 것 | 주요 실패 조건 |
|---|---|---|---|
| ACF | 선형 의존 시간, 후보 임베딩 지연 | 센서 샘플링 주기 | 비선형 의존, 상태 혼합 |
| AMI 첫 최소값 | 비선형 지연 임베딩 후보 | 물리적 샘플링 주기 | 짧은 표본, 잡음, 비정상 상태 |
| 엔트로피율 | 초당 정보량의 비교 | 고장 중요도 | 잡음이 정보량을 부풀림 |
| PSD/Nyquist | aliasing을 피하는 최소 샘플링 속도 | 패턴 윈도 전체 길이 | 필터 없는 broadband noise |
| MSE | 여러 시간 척도의 복잡도 변화 | 자동 샘플링 주기 | 짧은 윈도, 결측, scale bias |
| GCMI/fastMI | 비선형 의존성의 빠른 추정 | 고장 원인 또는 조치의 가치 | copula 가정 또는 i.i.d. 위반 |

**권장:** 샘플링 주기는 물리적 대역폭과 고장 지속시간으로 제한하고, ACF/AMI는 임베딩 지연 후보로 사용하며, MSE는 보조 특징으로 둔다. 패턴 윈도는 실제 고장 라벨과 검출·분류 성능을 기준으로 최종 선택한다.

---

## 3. 이벤트 기반·정보 기반 계산 스케줄링

### 3.1 Event-triggered와 self-triggered의 차이

Event-triggered 방식은 상태 또는 오차가 임계값을 넘을 때 계산하거나 통신한다. 대표적인 send-on-delta 규칙은

\[
|y(t)-y(t_k)|>\delta
\]

가 되면 새 샘플을 전송하는 것이다. 이상적인 sample-and-hold에서 신호 변화가 임계값 아래로 유지되면 재구성 오차를 \(\delta\) 이내로 제한할 수 있다. 그러나 잡음이 큰 신호에서는 작은 변화가 반복되어 과도한 이벤트가 발생할 수 있으므로 deadband, hysteresis, 최소 이벤트 간격이 필요하다.

Self-triggered 방식은 현재 상태와 모델을 이용해 다음 계산 시점을 미리 정한다.

\[
t_{k+1}=t_k+h_k
\]

여기서 \(h_k\)는 예측된 오차가 허용 한계에 도달하기 전에 다시 계산하도록 선택한다. Event-triggered는 계속 상태를 감시해야 하지만, self-triggered는 다음 실행 시각을 예측하므로 계산 스케줄링에 더 직접적으로 연결된다.

제어 이론에서의 전형적인 보장 구조는 Lyapunov 함수 \(V(x)\)에 대해

\[
\dot V(x,e)\le -a\|x\|^2+b\|e\|^2
\]

이고, 트리거가 측정·예측 오차 \(e\)를 충분히 제한하면 안정성을 유지할 수 있다는 것이다. 하지만 이 보장은 동역학 모델, 오차 상계, 제어 법칙이 주어졌을 때의 결과다. AMS의 fishbone·확률 트리·원인 순위 엔진에 동일한 안정성 보장을 적용할 수는 없다.

### 3.2 제조업에서의 이벤트 기반 데이터 획득

Gutiérrez-Rojas et al. (2022)은 “Improving Fault Detection in Industrial Processes by Event-Driven Data Acquisition”에서 Tennessee Eastman Process 데이터를 사용해 고정 시간 샘플링과 이벤트 기반 획득을 비교했다. IEEE Access 10:80918–80931: https://doi.org/10.1109/ACCESS.2022.3192972

저자들은 threshold rule이 고정 시간 방식과 비슷한 검출 성능을 훨씬 적은 데이터로 달성했고, delta rule은 평균 전송량을 약 20% 수준으로 낮추면서 6개 hard-to-detect fault 중 5개에서 missed detection rate를 최대 74%, 3개 very-hard-to-detect fault 중 2개에서 최대 69% 개선했다고 보고했다. 그러나 이 결과는 **센서 데이터 전송량**에 관한 것이며, AMS의 expensive what-if 엔진 실행시간이 80% 줄어든다는 증거는 아니다. 또한 이벤트 임계값에 따라 false-alarm rate가 달라졌다. 데이터 획득을 줄였다는 이유만으로 false alarm과 missed detection이 자동으로 개선되는 것은 아니다.

### 3.3 Value of Information(VoI): 정보량이 아니라 결정 손실 감소량

경제학과 의사결정이론의 VoI는 관측 또는 계산을 수행했을 때 기대 의사결정 손실이 얼마나 줄어드는지를 평가한다.

현재 데이터 \(D\), 실제 상태 \(\theta\), 조치 \(a\), 손실 \(L(a,\theta)\)를 정의하면 현재의 Bayes risk는

\[
R(D)=\min_a \mathbb E[L(a,\theta)\mid D]
\]

이다. 엔진 \(j\)를 실행해 결과 \(O_j\)를 얻은 뒤의 기대 위험은

\[
R_j(D)=
\mathbb E_{O_j\mid D}
\left[
\min_a
\mathbb E[L(a,\theta)\mid D,O_j]
\right]
\]

이고, 계산 비용을 빼기 전의 기대 정보 가치(EVSI)는

\[
EVSI_j(D)=R(D)-R_j(D)
\]

이다. 계산 비용 \(c_j\)를 포함한 순가치는

\[
NetVOI_j(D)=EVSI_j(D)-\lambda c_j
\]

로 둘 수 있다. \(\lambda\)는 계산 비용을 의사결정 손실과 비교하는 환산 계수다.

이 식은 AMS에서 중요한 이유가 있다. 신호 엔트로피가 크게 바뀌더라도 최적 조치가 그대로라면 해당 엔진을 실행할 의사결정 가치는 작을 수 있다. 반대로 엔트로피 변화가 작아도 최적 조치의 순위가 바뀔 수 있으면 재계산 가치가 크다.

Chiariotti et al. (2022)은 센서 전송을 단순한 상태 추정 오차가 아니라 사용자가 요청하는 요약 통계(summary statistic)의 VoI로 스케줄링했다. 즉, 평균을 잘 추정하는 센서와 최대값을 잘 추정하는 센서의 중요도가 다를 수 있음을 보였다. IEEE Networking Letters: https://doi.org/10.1109/LNET.2022.3172591

Stamatakis et al. (2024)은 status-updating 시스템의 semantics-aware active fault detection을 POMDP 형태로 모델링했다. 이 연구는 특정 Markov 상태 모델에서 threshold 정책을 도출했다. IEEE Open Journal of the Communications Society: https://doi.org/10.1109/OJCOMS.2024.3363731

이 두 연구의 공통점은 “정보가 많아지는가”가 아니라 “요청된 결정의 위험을 줄이는가”를 스케줄링 기준으로 삼는다는 것이다. 다만 그 최적 정책은 연구가 가정한 상태 전이와 비용 함수에 의존한다.

### 3.4 AoI와 AoII: 오래된 정보와 틀린 정보는 다르다

Age of Information은 현재 시각 \(t\)와 마지막으로 갱신된 정보의 생성 시각 \(u(t)\)의 차이다.

\[
AoI(t)=t-u(t)
\]

그러나 오래된 정보가 반드시 잘못된 정보는 아니다. 공정 상태가 안정적이고 현재 조치가 바뀌지 않는다면 30초 전 데이터도 여전히 유효할 수 있다. 반대로 새 데이터가 도착했더라도 현재 상태를 잘못 표현하면 정보의 품질은 낮다.

Maatouk, Assaad와 Ephremides(2023)는 Age of Incorrect Information(AoII)을 제안해 정보의 나이와 실제 부정확성을 결합했다. IEEE Transactions on Wireless Communications 22(4):2621–2635: https://doi.org/10.1109/TWC.2022.3213227

AMS에서는 단순히 “마지막 실행 후 60초”라는 나이만 쓰기보다 다음을 추정하는 편이 낫다.

- 현재 엔진 출력이 여전히 올바를 확률
- 새 센서 데이터가 들어왔을 때 최적 조치가 바뀔 확률
- 그 조치가 바뀌었을 때 발생할 경제적 손실
- 계산이 끝나기 전에 이벤트가 종료될 확률

즉, AoI는 우선순위의 한 요소일 뿐이고, 결정의 정확도·위험과 결합한 AoII 유사 지표가 더 적합하다.

### 3.5 계산 자원 제약이 있는 MPC 연구

#### 2025년: 계산 주기 적응

Domenighini et al. (2025)은 자원 제약이 있는 MPC 응용에서 제어 주기를 적응적으로 선택했다. European Control Conference 2025: https://doi.org/10.23919/ECC65951.2025.11187027

논문의 cart-pole 시뮬레이션에서 고정된 높은 계산 자원 모드의 resource cost는 5, 다중 모드 적응 방식은 2.19였다. 약 56.2% 감소다. 반면 상태 오차는 0.441에서 0.442로 약 0.23% 증가했고, 입력 관련 오차는 0.212에서 0.214로 약 0.94% 증가했다.

이는 계산 주기를 적응시키면서 제어 품질을 거의 유지할 수 있다는 증거다. 그러나 resource cost는 논문에서 정의한 제어 자원 비용이지, AMS의 79초 what-if 실행시간과 같은 직접적인 CPU wall-clock 측정은 아니다. 또한 실제 공장 원인 진단이 아닌 cart-pole 시뮬레이션이다.

#### 2026년: 여러 MPC 엔진의 미래 계산 수요 예측

Domenighini et al. (2026)은 여러 MPC 제어기의 미래 계산 자원 배분을 예측하는 방법을 제안했다. IEEE Conference on Control Technology and Applications 2026: https://doi.org/10.1109/CCTA62090.2026.11684228

세 개 제어기를 사용한 시뮬레이션에서 제안한 다단계 자원 배분 방식은 one-step dynamic allocation과 비교해 resource cost를 7.435에서 6.941로 약 6.6% 낮췄다. 상태 오차는 4.495에서 4.317로 약 4.0%, 입력 오차는 0.206에서 0.188로 약 8.7% 낮아졌다.

이 연구는 미래의 상태 불확실성과 계산 수요를 예측해 엔진별 갱신률을 배분한다는 점에서 AMS의 정보 시계와 유사하다. 다만 논문은 제어 동역학과 예측 오차 모델을 사용하며, 제어기 수와 예측 지평이 늘면 자원 배분 탐색의 계산 복잡도가 커진다. 세 개 제어기에서의 시뮬레이션 결과를 다수의 독립·의존 분석 엔진에 대한 성능 보장으로 볼 수 없다.

#### 2025년: 최악 계산량을 제한하는 event-triggered MPC

Gräfe와 Trimpe(2025)는 hard computation resource constraints 아래 event-triggered robust MPC를 제안했다. European Control Conference 2025: https://doi.org/10.23919/ECC65951.2025.11187035

핵심은 이벤트가 발생할 때 모든 최적화 문제를 동시에 실행하지 않고, 고정된 크기의 일부만 선택해 실행하는 것이다. 이 방식은 평균 계산량뿐 아니라 한 시점에 몰리는 최악 계산량을 제한한다. AMS처럼 한 번의 의사결정 예산이 120초로 제한된 시스템에서는 평균 CPU 사용률보다 이 peak-budget 관점이 중요하다.

단, 이 연구의 안정성 보장은 해당 MPC 시스템의 모델과 제약에 의존한다. AMS에 가져올 것은 “한 번에 실행할 expensive task의 수를 제한하는 스케줄러”라는 설계 패턴이지, 제어 안정성 정리 자체가 아니다.

### 3.6 재학습 자체도 이벤트로 만들기

Deng, Shu와 Chen(2025)은 미지의 선형 시변 시스템에 대한 event-triggered learning을 robust MPC와 결합했다. 현재 추정된 시스템 모델이 이전에 학습한 모델의 parameter polytope 안에 있으면 재학습을 미루고, 그 polytope 밖으로 나가면 학습을 갱신한다. Automatica 179, article 112434: https://doi.org/10.1016/j.automatica.2025.112434

이 아이디어는 AMS의 “최근 데이터가 정상 영역 안에 얼마나 남아 있는가”라는 재학습 트리거와 닮았다. 그러나 논문에서의 polytope는 시스템 파라미터 공간의 모델 추정 집합이다. AMS의 PCA 3차원 관측 공간에서 만든 convex hull과 같은 대상이 아니다. 관측 공간의 hull 비율만으로 이 논문의 수렴·안정성 보장을 가져올 수 없다.

---

## 4. 드리프트와 novelty 감지

### 4.1 3차원 convex hull의 inside ratio

운전 상태 \(s\)의 정상 학습 데이터를 PCA 등으로 3차원에 투영했다고 하자.

\[
z_t=W_s^\top(x_t-\mu_s)\in\mathbb R^3
\]

정상 학습점으로 만든 polytope를 \(\hat P_s\)라 하면, 최근 \(n\)개 데이터의 inside ratio는

\[
R_{t,n}
=
\frac{1}{n}
\sum_{i=t-n+1}^{t}
\mathbf 1\{z_i\in\hat P_s\}
\]

이다. \(R_{t,n}\)이 작아지면 최근 데이터가 학습된 정상 영역 밖으로 이동했다는 신호로 쓸 수 있다.

그러나 이 통계는 “분포가 바뀌었다”는 증거이지 “현재 진단 모델이 틀렸다”거나 “재학습하면 해결된다”는 증거는 아니다. 특히 다음 문제가 있다.

1. **PCA 3차원 밖의 변화:** PC4 이후의 방향에서 고장 신호가 생기면 3차원 hull은 이를 보지 못한다.
2. **볼록성:** 서로 떨어진 정상 운전 모드 두 개를 하나의 convex hull로 감싸면 그 사이의 비정상 영역도 정상으로 포함할 수 있다.
3. **표본 수:** 학습 표본이 늘면 hull이 커질 수 있고, 이상치 하나가 hull의 일부 면을 크게 확장할 수 있다.
4. **모델 재적합:** 매 윈도마다 PCA 축을 다시 맞추면 실제 데이터 변화가 없어도 좌표계와 hull이 움직일 수 있다.
5. **자기상관:** 연속 시점의 inside/outside 결과가 독립이 아니므로 단순 이항분포의 false-alarm 계산이 과도하게 낙관적일 수 있다.
6. **학습 데이터 오염:** 드리프트나 고장 데이터를 정상 학습 집합에 계속 넣으면 경계가 고장 쪽으로 이동하는 boundary creep가 생긴다.

### 4.2 inside ratio의 false-alarm 확률

정상 상태에서 각 점이 hull 안에 있을 확률을 \(p_0\)라 하자. 우선 관측점이 서로 독립이고 동일한 분포를 따른다는 이상적인 가정 아래

\[
K=nR_{t,n}\sim \operatorname{Binomial}(n,p_0)
\]

이다. inside ratio가 임계값 \(\tau\)보다 낮을 때 경보를 발생시키면 윈도 하나의 false-alarm 확률은

\[
FAR_{\mathrm{window}}
=
P(K\le \lfloor n\tau\rfloor)
=
\sum_{k=0}^{\lfloor n\tau\rfloor}
{n\choose k}p_0^k(1-p_0)^{n-k}
\]

이다.

예를 들어 정상 inside probability가 \(p_0=0.90\), 경보 임계값이 \(\tau=0.80\)이라고 가정하면 독립 표본에서의 이항 꼬리확률은 다음과 같다. 이는 프로젝트 측정치가 아니라 식의 민감도를 보여주는 계산 예시다.

| 윈도 표본 수 \(n\) | 경보 조건 | 윈도당 false-alarm 확률 |
|---:|---|---:|
| 20 | \(R\le0.80\) | 약 13.3% |
| 50 | \(R\le0.80\) | 약 2.5% |
| 100 | \(R\le0.80\) | 약 0.2% |

같은 임계값이라도 윈도 표본 수가 달라지면 false-alarm 확률이 크게 바뀐다. 따라서 “inside ratio가 0.8 미만이면 재학습” 같은 고정 규칙은 표본 수를 명시하지 않으면 통계적으로 정의되지 않는다.

시계열 의존성을 고려하면 inside indicator \(I_t=\mathbf 1\{z_t\in\hat P_s\}\)의 자기상관 \(\rho_k\)를 사용해 근사 유효 표본 수를

\[
n_{\mathrm{eff}}
\approx
\frac{n}
{1+2\sum_{k=1}^{n-1}(1-k/n)\rho_k}
\]

로 볼 수 있다. 양의 자기상관이 강하면 \(n_{\mathrm{eff}}\ll n\)이므로 독립 이항분포보다 실제 false alarm이 더 자주 발생할 수 있다. 정확한 판단은 독립 표본 이항식이 아니라 상태별 block bootstrap, 시간 의존성을 반영한 sequential test 또는 calibration set으로 해야 한다.

또한 여러 센서와 여러 상태에서 동시에 이 검사를 반복하면 전체 시스템의 false-alarm rate는 단일 검사의 수준과 달라진다. 독립 검사 \(m\)개에서 각 검사의 false-alarm 확률이 \(\alpha\)라면 family-wise 확률은

\[
1-(1-\alpha)^m
\]

이다. 겹치는 윈도에서는 경보 간 의존성도 생긴다.

### 4.3 One-class support estimation

convex hull보다 유연한 정상 영역 추정 방법으로 one-class SVM, support vector data description(SVDD), density level set, Isolation Forest 등이 있다.

One-class SVM의 대표적인 primal 형태는

\[
\min_{w,\rho,\xi}
\frac12\|w\|^2+
\frac{1}{\nu n}\sum_{i=1}^{n}\xi_i-\rho
\]

subject to

\[
w^\top\phi(z_i)\ge \rho-\xi_i,\qquad \xi_i\ge0
\]

이다. \(\nu\)는 학습 표본에서 허용할 outlier 비율과 support vector 수에 관한 제약을 제공하지만, 미래 운영 데이터의 false-alarm rate를 직접 보장하지는 않는다. Schölkopf et al. (2001), Neural Computation 13(7):1443–1471: https://doi.org/10.1162/089976601750264965

One-class 방법의 경계도 커널·\(\nu\)·정규화·상태별 표본 수에 민감하다. 따라서 모델의 anomaly score를 독립 calibration set에 적용해 실제 false-alarm 수준을 별도로 보정해야 한다.

### 4.4 Conformal anomaly score와 시계열 의존성

정상 calibration score \(s_1,\ldots,s_m\)와 새 데이터의 anomaly score \(s(z)\)가 있을 때 conformal p-value의 대표 형태는

\[
p(z)=
\frac{1+\sum_{i=1}^{m}\mathbf 1\{s_i\ge s(z)\}}
{m+1}
\]

이다. calibration 표본과 새 표본이 exchangeable이면

\[
P(p(z)\le\alpha)\le\alpha
\]

의 유한 표본 marginal validity를 얻는다. 이 결과는 calibration과 test 표본의 exchangeability에 의존한다. 시간 의존성이 강한 시계열에서 임의의 시점들을 독립 표본처럼 취급하면 이 보장을 그대로 주장할 수 없다.

시계열용 conformal 연구는 이 문제를 별도로 다룬다. Xu와 Xie(2023)의 SPCI는 시계열의 조건부 잔차 분포를 이용한 prediction interval을 연구했다. ICML 2023: https://proceedings.mlr.press/v202/xu23r.html

Sun과 Yu(2024)의 CopulaCPTS는 다변량·다단계 시계열 예측에서 copula 기반 conformal 접근을 제안했다. ICLR 2024: https://openreview.net/forum?id=K5X4u2ckzq

Diallo et al. (2025)은 Tennessee Eastman 공정에서 PCA와 autoencoder 기반 고장 감지의 false alarm을 conformal prediction과 고전적 threshold 방식으로 비교했다. calibration 데이터가 작으면 marginal conformal과 고전적 threshold가 목표 false-alarm 수준을 넘을 수 있었고, conditional conformal 방식은 목표 false-alarm을 더 잘 지키는 대신 일부 검출률을 희생했다. Journal of Process Control 152: https://doi.org/10.1016/j.jprocont.2025.103495

따라서 AMS에서 conformal을 쓴다고 자동으로 false alarm이 해결되는 것은 아니다. 운전 상태별 calibration, 시간 블록 단위의 calibration, 충분한 calibration 표본 수, 새 상태로 전환할 때의 재보정이 필요하다.

### 4.5 Population Stability Index(PSI)

PSI는 기준 분포와 최근 분포를 구간(bin)별 비율로 비교한다.

\[
PSI=
\sum_{b=1}^{B}
(q_b-p_b)\ln\left(\frac{q_b}{p_b}\right)
\]

여기서 \(p_b\)는 기준 데이터의 bin 비율, \(q_b\)는 최근 데이터의 bin 비율이다. PSI는 구간화된 두 분포 사이의 대칭 KL 계열 거리(Jeffreys divergence)에 해당한다.

금융·신용 위험 모델에서 PSI 0.1, 0.25 같은 구간은 관행적으로 사용되지만, 이는 보편적인 통계적 유의수준이 아니다. 표본 수, bin 개수, bin 경계, zero-count 보정, 데이터의 시간 의존성에 따라 값이 달라진다.

Yurdakul과 Naranjo(2021)는 PSI의 통계적 성질을 분석해 고정 PSI 임계값만으로 드리프트를 판단하는 데 주의가 필요함을 보였다. Journal of Risk Model Validation 14(4): https://doi.org/10.21314/JRMV.2020.227

PSI는 분포 변화의 요약 지표이지, 시간 순서나 원인·결과 관계를 보존하지 않는다. 또한 입력 분포 \(P(X)\)가 바뀌지 않은 상태에서 정답 관계 \(P(Y\mid X)\)만 바뀌는 real concept drift를 PSI만으로 검출할 수 없다.

### 4.6 ADWIN과 Page-Hinkley

#### ADWIN

ADWIN은 스트림의 최근 관측값을 가변 길이 윈도로 유지하고, 윈도를 두 부분 \(W_0,W_1\)로 나누었을 때 평균 차이가 Hoeffding 기반 임계값을 넘는지 검사한다.

\[
|\bar x_{W_0}-\bar x_{W_1}|>\epsilon_{\mathrm{cut}}
\]

대표적인 임계값 형태는

\[
\epsilon_{\mathrm{cut}}
=
\sqrt{
\frac{1}{2m}
\ln\left(\frac{4|W|}{\delta}\right)
},
\qquad
m=
\left(\frac{1}{|W_0|}+\frac{1}{|W_1|}\right)^{-1}
\]

이다. 여기서 \(|W|\)는 현재 윈도 크기, \(\delta\)는 오류 확률 제어 파라미터다. ADWIN은 bounded observation과 독립성 등 이론적 가정 아래 평균 변화 검출을 보장한다. Bifet와 Gavaldà(2007), SIAM International Conference on Data Mining: https://doi.org/10.1137/1.9781611972771.42

AMS에서는 원시 다변량 센서 전체보다 inside indicator, reconstruction error, 잔차, 예측 오류율 같은 스칼라 스트림에 적용하는 것이 현실적이다. 강한 자기상관이나 상태 전환이 있으면 원래의 Hoeffding 가정을 그대로 적용할 수 없다.

#### Page-Hinkley

Page-Hinkley는 평균의 누적 변화량을 감시한다. 한 가지 대표 구현은

\[
S_t=\sum_{i=1}^{t}(x_i-\bar x_i-\delta)
\]

\[
PH_t=S_t-\min_{1\le k\le t}S_k
\]

이며 \(PH_t>\lambda\)일 때 변화 경보를 발생시킨다. \(\delta\)는 허용할 평균 변화 폭, \(\lambda\)는 경보 임계값이다. 구현마다 누적합의 초기화·감쇠·평균 계산이 다를 수 있으므로 실제 구현의 정의를 고정해야 한다.

Page(1954), Biometrika 41(1–2):100–115: https://doi.org/10.1093/biomet/41.1-2.100

Page-Hinkley는 평균 변화 감지에 유용하지만, \(\lambda\) 자체가 모든 데이터에서 동일한 false-alarm 확률을 보장하는 것은 아니다. 상태별 잔차를 표준화하고, 독립적인 정상 구간에서 경보 빈도를 보정해야 한다.

#### E-detector와 순차 false-alarm 제어

Howard와 Ramdas 계열의 e-process / e-detector 연구는 순차적으로 반복 검사하는 상황에서 false alarm을 제어하는 대안이다. 특히 bounded observation의 평균 변화 검출에서 i.i.d.를 요구하지 않는 null class를 설정하고, 그 class 아래 평균 false-alarm run length를 제어하는 방법을 제시했다. Shin, Ramdas와 Rinaldo(2024; 온라인 공개 2023), New England Journal of Statistics in Data Science: https://doi.org/10.51387/23-NEJSDS51

inside indicator는 0 또는 1의 bounded stream이므로, 정상 상태에서 조건부 평균이 어떤 범위 아래에 있다는 null을 명시할 수 있다면 e-detector의 후보가 된다. 그러나 “i.i.d.가 필요 없다”는 문구를 “임의의 비정상·상태전환 데이터에서도 보장된다”로 해석해서는 안 된다. 보장은 명시한 null class에 의존한다.

### 4.7 완전 비지도 드리프트 감지의 최근 벤치마크

Lukats, Zielinski, Hahn과 Stahl(2025)은 완전 비지도 concept drift detector 61개 문헌을 검토하고 10개 알고리즘을 분석했으며, 7개 알고리즘을 11개 실제 데이터 스트림에서 비교했다. International Journal of Data Science and Analytics 19:1–31: https://doi.org/10.1007/s41060-024-00620-y

연구 결과는 하나의 detector가 모든 스트림과 평가 지표에서 가장 좋지는 않다는 점을 보여준다. D3, Image-Based Drift Detector(IBDD), Semi-Parametric Log-Likelihood(SPLL) 등은 평가 목표에 따라 추천이 달라졌다. 일부 detector는 독립 또는 i.i.d. 데이터를 가정하며, 노이즈에 민감하거나 covariance 변화는 감지하지 못하는 등 고유한 약점이 있었다.

이 결과는 AMS의 3차원 hull inside ratio 하나를 전역 재학습 트리거로 쓰는 것을 지지하지 않는다. 서로 다른 drift 유형과 false-alarm 비용을 가진 복수 detector를 비교해야 한다.

Chen, Wang과 Samworth(2022)의 high-dimensional multiscale online changepoint detection은 여러 시간 척도와 변화의 희소성(sparsity)을 고려하는 온라인 변화점 검출을 다룬다. Journal of the Royal Statistical Society: Series B 84(1):234–266: https://doi.org/10.1111/rssb.12447

이 계열은 여러 센서 중 소수만 바뀌는 고장과 다수 센서가 함께 변하는 공정 상태 전환을 구분하는 데 아이디어를 줄 수 있다. 다만 원 논문의 분포·독립성 가정을 실제 공정 데이터에서 검증해야 한다.

---

## 5. 비정상 운전 상태(regime)가 모든 방법에 미치는 영향

### 5.1 정상 상태 전환과 concept drift는 같은 사건이 아니다

산업 공정은 off, idle, ramp-up, full power, recipe A/B 등 여러 운전 모드를 가진다. 정상적인 모드 전환만으로도 센서 평균, 분산, 자기상관, 주파수 대역, PCA 좌표 분포가 크게 달라질 수 있다.

Zhao et al. (2022)은 산업 인공지능 시대의 nonstationary process monitoring을 정리하면서, 공정 상태 변화와 실제 이상·고장 변화를 구분하는 것이 비정상 공정 모니터링의 핵심 문제임을 다뤘다. Journal of Process Control 116:255–267: https://doi.org/10.1016/j.jprocont.2022.06.011

따라서 AMS의 상태별 기준선은 타당한 방향이다. 다만 전환 구간 자체를 별도 상태로 다루지 않으면, ramp-up 중의 정상 변화가 drift detector를 연속으로 작동시킬 수 있다.

### 5.2 모드 전환이 각 분석 방법을 왜곡하는 방식

| 방법 | 정상 모드 전환에서 생기는 왜곡 | 완화책 |
|---|---|---|
| ACF/AMI | 여러 상태의 상관 구조가 섞여 지연 추정이 바뀜 | 상태별 추정, 전환 구간 별도 처리 |
| 엔트로피율 | 상태 혼합과 전환 자체가 엔트로피를 높임 | 상태별 기준선, 전환 빈도와 센서 복잡도 분리 |
| PSD/Nyquist | ramp-up 등에서 유효 주파수 대역이 달라짐 | 상태별 대역과 고속 sentinel |
| MSE | 여러 시간 척도에서 전환 패턴이 고장 패턴처럼 보임 | 전환 라벨과 steady-state MSE 분리 |
| inside ratio | 이전 상태의 hull 밖으로 정상 데이터가 이동 | 상태별 hull 또는 mixture support |
| PSI | 정상 recipe 변경이 큰 분포 이동으로 계산 | recipe·장비·상태 조건부 기준 분포 |
| ADWIN/Page-Hinkley | 상태 전환을 평균 변화로 경보 | 상태 분류 후 잔차에 적용 |
| VoI/AoI | 전환 직후 데이터의 의사결정 가치가 급격히 증가 | 상태 전환 시 긴급 계산 우선순위 |
| 재학습 | 정상 상태를 새 개념으로 잘못 학습하거나 과거 상태를 잊음 | 상태별 모델, replay, 모델 버전 보존 |

### 5.3 반도체 제조에서의 다중 장비·다중 모달 드리프트

Lin, Tseng과 Tsai(2025)는 반도체 wide-bandgap 제조를 대상으로 M2D2(Multi-Machine and Multi-Modal Drift Detection)를 제안했다. 숫자 센서뿐 아니라 텍스트 유지보수 로그와 범주형 batch/machine 정보를 함께 처리하고, 단기 이상과 장기 드리프트를 별도로 감지한다. Applied Sciences 15(12):6500: https://doi.org/10.3390/app15126500

M2D2의 구조는 다음과 같다.

- 단기 감지: 재구성 오차 또는 latent distance가 적응형(Bayesian 등) 임계값을 넘으면 급격한 이상을 경보
- 장기 감지: 일정 기간의 데이터 분포를 기준 분포와 KL divergence 또는 Wasserstein distance로 비교
- 설명: SHAP/LIME 또는 attention으로 관련 센서·로그를 표시
- 피드백: 전문가가 false alarm과 실제 이상을 구분하고 threshold 및 모델을 업데이트
- 다중 장비: drift severity에 따라 federated update의 가중치를 조절

이 논문은 실제 WBG 제조 데이터를 사용했다고 보고하지만, 데이터는 반도체 회사의 기밀 때문에 공개되지 않고 교신 저자에게 요청해야 한다. 저자들은 디지털 트윈 통합과 경제적 영향 평가(다운타임·자원 효율)를 향후 연구 과제로 남겼다. 따라서 산업적 방향성은 유용하지만 독립 재현성과 경제적 계산 절감 효과를 확인한 근거는 아니다. 데이터 공개 조건과 미완성 항목은 논문 본문에 명시돼 있다: https://doi.org/10.3390/app15126500

### 5.4 재학습은 단순한 경계 갱신이 아니다

최근의 산업 드리프트 연구는 모든 새 데이터를 정상 모델에 즉시 반영하기보다, 단기 이상과 장기 변화를 분리하고, 새 패턴을 검토한 뒤 모델을 업데이트하는 구조를 택한다. M2D2도 경보 후 전문가 feedback과 anomaly database를 사용한다.

AMS에 적용하면 다음 순서를 권장한다.

1. 빠른 detector가 이상 또는 분포 변화를 표시한다.
2. 현재 운전 상태가 바뀐 것인지, 동일 상태 안에서 실제 드리프트가 발생한 것인지 확인한다.
3. 최근 데이터가 기존 모델의 예측·잔차·inside ratio를 지속적으로 악화시키는지 확인한다.
4. 실제 라벨, fault injection 정답 또는 정비 결과가 도착하면 원인 모델의 오류를 평가한다.
5. 상태별 모델을 업데이트하되, 기존 상태의 정상 데이터와 과거 고장 사례를 replay해 catastrophic forgetting을 확인한다.
6. 새 모델은 shadow mode에서 기존 모델과 병렬 비교한 뒤 활성화한다.

**중요한 구분:** 입력 분포 \(P(X)\)가 변하지 않아도 정답 관계 \(P(Y\mid X)\)가 바뀔 수 있다. 완전 비지도 drift detector는 입력 분포의 변화를 감지하는 데는 쓸 수 있지만, 정답 관계만 바뀌는 real concept drift를 보장해서 감지하지 못한다. 그러므로 inside ratio·PSI·one-class score와 별도로, 실제 진단 정답이 도착했을 때의 장비 정확도·원인 정확도·조치 성공률을 감시해야 한다. Lukats et al. (2025): https://doi.org/10.1007/s41060-024-00620-y

---

## 6. 정보 시계로 계산을 줄였을 때의 성능 손실: 실제 근거

이 절은 특히 구분이 필요하다. 문헌의 상당수는 센서 전송량이나 제어 계산 자원 절감을 측정한다. 그것은 AMS의 원인 진단 정확도와 실제 고장 해결률을 유지했다는 뜻이 아니다.

| 연구·분야 | 계산/데이터 절감 | 품질 영향 | 해석 및 제한 |
|---|---|---|---|
| Gutiérrez-Rojas et al. (2022), Tennessee Eastman 산업 공정 | 이벤트 기반 데이터 전송량이 고정 시간 방식의 약 20% 수준 | 일부 고장의 missed detection rate 개선; threshold에 따라 false alarm 변화 | 데이터 전송 절감이지 expensive what-if 실행시간 절감은 아님. https://doi.org/10.1109/ACCESS.2022.3192972 |
| Webert, Simons & McGibney (2026), 실제 제조 릴레이 커플러 press | 이벤트 기반 데이터는 시간 기반의 약 1/8; 시간 기반 학습은 더 많은 계산·메모리 사용 | 시간 기반 F1이 대체로 1~5% 높음; 최적 window는 해당 실험에서 3~10; stuck sensor에는 주기적 time-driven refresh 필요(4~5초 구간 사례, 최적 주기는 not found) | 실제 제조 현장이지만 한 press 시스템의 17개 fault 유형·51개 feature 기반. 엔진 재실행 스케줄링 실험은 아님. https://doi.org/10.1007/s10845-026-02983-4 |
| Domenighini et al. (2025), 자원 제한 MPC | resource cost 5에서 2.19로 약 56.2% 감소 | 상태 오차 약 0.23%, 입력 오차 약 0.94% 증가 | cart-pole 제어 시뮬레이션이며 AMS의 원인 진단 정확도와는 다름. https://doi.org/10.23919/ECC65951.2025.11187027 |
| Domenighini et al. (2026), 예측 계산 자원 배분 MPC | one-step dynamic 대비 resource cost 약 6.6% 감소 | 상태 오차 약 4.0%, 입력 오차 약 8.7% 개선 | 세 제어기 시뮬레이션. 실제 공장 진단이나 대규모 엔진 의존성의 검증은 아님. https://doi.org/10.1109/CCTA62090.2026.11684228 |
| Li & Parlikad (2026), value-based active sensing | Cambridge 연구의 한 replay에서 288개 관측 기회 중 107개를 선택(약 62.8% 감소) | 해당 replay에서는 잘못된 조치 선택 구간이 발생하지 않았다고 보고 | 단일 센서·단계적 제어 의사결정 사례. 48시간 현장 shadow mode에서는 실제 샘플을 제거하지 않고 전체를 수집한 상태에서 선택 시점만 평가. https://doi.org/10.17863/CAM.136663 |
| Li & Parlikad (2026), 저널 논문 | 가치 기반 sampling policy로 불필요한 관측을 줄이는 구조 | downstream decision 품질을 고려하는 접근 | IEEE Transactions on Systems, Man, and Cybernetics: Systems, Early Access. https://doi.org/10.1109/TSMC.2026.3745855 |

Webert et al. (2026)의 실제 제조 비교는 특히 중요하다. 저자들은 이벤트 기반 데이터가 시간 기반 데이터보다 훨씬 작았지만, 시간 정보가 사라지면 센서 값이 고정되는 고장을 놓칠 수 있음을 보였다. 논문은 특정 센서의 정상·고장 값이 약 4~5초 동안 구분되지 않는 사례를 제시한다. 따라서 이벤트가 없더라도 주기적으로 상태를 확인하는 time-driven refresh/heartbeat가 필요하다는 설계 함의가 있지만, 그 최적 주기는 논문에서 정해지지 않았다(not found). 이 연구는 “변화가 없으므로 계산하지 않는다”는 정책의 위험을 실제 제조 설비에서 보여준다. Journal of Intelligent Manufacturing: https://doi.org/10.1007/s10845-026-02983-4

Li와 Parlikad의 2026년 active sensing 연구는 센서 샘플링을 단순한 주기나 엔트로피가 아니라 기회 손실(opportunity loss)과 관측 비용으로 결정하는 방향을 보여준다. 상세 수치는 Cambridge 연구 저장소의 연구 기록과 학위 연구에 제시돼 있다: https://doi.org/10.1109/TSMC.2026.3745855 ; https://doi.org/10.17863/CAM.136663

**not found:** 2026-11-29까지 확인한 공개 문헌에서, AMS와 같은 다단계 원인 진단·fishbone·확률 트리·최적 조치·79초 what-if를 가진 공장 분석 파이프라인에 대해, 고정 실행 주기와 정보 시계 실행을 동일 fault set·동일 계산 예산으로 직접 비교해 end-to-end “실제 해결률”까지 보고한 연구는 찾지 못했다.

따라서 위 수치들을 AMS의 예상 절감률이나 성능 보장으로 사용해서는 안 된다. 이 자료들은 설계 후보를 제시할 뿐이다.

---

## 7. AMS에 권장하는 설계

### 7.1 네 개의 시계를 독립 설정으로 둔다

| 계층 | 권장 시계 | 트리거 |
|---|---|---|
| 센서 획득 | 센서·운전 상태별 \(\Delta_s\) | 대역폭, 고장 지속시간, 변화율, timestamp 품질 |
| 특징 계산 | 센서·상태별 \(W_s,\tau_s\) | ACF/AMI 후보, 공정 응답시간, fault-label 성능 |
| 모델 유효성 | 상태별 drift window와 최대 검증 간격 | inside ratio, residual, PSI, ADWIN/Page-Hinkley, 실제 라벨 성능 |
| 의사결정 엔진 | 엔진별 \(T_j\)와 최대 staleness | EVSI, regret 증가, 이벤트 deadline, actionability, 계산 예산 |

### 7.2 센서 획득: 느린 정보 시계와 빠른 감시 경로를 함께 둔다

각 센서에 하나의 샘플링 주기만 두지 말고 다음을 병행한다.

- **기본 샘플링:** PSD와 anti-alias 조건을 만족하는 주기적 샘플링
- **이벤트 샘플링:** 변화량·잔차·예측 오차가 임계값을 넘으면 추가 샘플
- **heartbeat:** 변화가 없더라도 최대 무응답 시간 안에 현재 값을 확인
- **pre-trigger buffer:** 이벤트가 발생하기 전의 고속 데이터를 보존
- **timestamp 보존:** 이벤트 기반 샘플의 실제 시간 간격을 기록해 균일 샘플로 오인하지 않음

짧은 이벤트의 지속시간을 \(T_e\), 주기 샘플링 간격을 \(\Delta_s\)라 하자. 이벤트 시작 시점이 샘플 시계에 대해 균일하게 분포하고 point sampling을 한다는 단순 가정 아래, \(T_e\le\Delta_s\)이면 이벤트 중 한 번 이상 샘플링할 확률은 대략

\[
P(\text{capture})\approx\frac{T_e}{\Delta_s}
\]

이다. 따라서 사람·사고·차량처럼 몇 틱만 지속되는 이벤트를 느린 정보 시계에 맡기면 놓칠 수 있다. 이벤트 로그, 빠른 sentinel 또는 heartbeat가 필요하다.

### 7.3 패턴 윈도: 임베딩 지연과 실제 고장 윈도를 구분한다

- \(\tau_s\)는 ACF/AMI로 후보를 구한다.
- 임베딩 차원 \(m\)은 false nearest neighbors, 예측 성능 또는 fault-label 성능으로 검증한다.
- 임베딩에 필요한 최소 시간 폭은 대략 \((m-1)\tau_s+\Delta_s\)로 표현할 수 있지만, 이것이 고장 패턴을 포착하는 최적 \(W_s\)라는 뜻은 아니다.
- \(W_s\)는 고장 발생 전후의 공정 응답시간, 고장 지속시간, 조치가 가능한 시간, 검출 지연을 포함해 정한다.
- 운전 상태별로 윈도를 별도로 평가한다. 전환 구간은 정상 steady-state 구간과 같은 윈도 규칙을 사용하지 않는다.

### 7.4 재학습 트리거: 단일 inside ratio에서 다중 증거로

권장하는 2단계 구조는 다음과 같다.

**1단계: drift 후보 표시**

- 상태별 inside ratio
- PCA T² 또는 Q/SPE 잔차
- PSI 또는 Wasserstein/KL 거리
- ADWIN/Page-Hinkley 또는 e-detector를 적용한 스칼라 잔차·오류율
- 다중 센서 동시 변화 감지

**2단계: 재학습 승인**

다음 중 하나 이상이 지속적으로 확인될 때 재학습을 승인한다.

- 동일 운전 상태에서 잔차·inside ratio가 calibration 기준을 벗어남
- 실제 fault label 또는 정비 결과에서 장비·원인 정확도가 하락함
- 기존 모델의 최적 조치가 바뀌거나 예상 regret가 허용 한계를 넘음
- 신규 recipe·장비·공정 전환으로 기존 상태 모델이 더 이상 적용되지 않음

재학습할 때는 의심 데이터를 곧바로 정상 baseline에 넣지 않는다. 별도 quarantine에 보관하고, 승인된 라벨 또는 검증을 거친 뒤 새 모델에 반영한다. 기존 모델은 rollback할 수 있도록 버전과 calibration 통계를 보존한다.

### 7.5 엔진 재실행: 예측 손실과 계산 비용으로 스케줄링

엔진 \(j\)에 대해 다음 값을 유지한다.

- \(c_j\): 최근 측정한 계산시간의 보수적 추정치(평균뿐 아니라 상위 분위수도 기록)
- \(A_j(t)\): 입력 데이터의 나이
- \(P_j^{change}(h)\): 앞으로 \(h\)초 동안 최적 조치가 바뀔 확률
- \(EVSI_j\): 해당 엔진을 실행했을 때 기대 손실 감소량
- \(a_j\): 실행 가능한 조치가 실제로 존재하는지 나타내는 actionability flag
- \(d_j\): 해당 이벤트에서 조치가 유효한 마지막 시각(deadline)

다음 조건 중 하나가 만족되면 엔진을 실행 후보로 올린다.

\[
P_j^{change}(h)\ge\eta_j
\]

또는

\[
\widehat{Regret}_j(h)\ge\epsilon_j
\]

또는 최대 정보 나이 \(A_j(t)\)가 안전·품질 제한을 넘는 경우다. \(\eta_j,\epsilon_j\)는 임의의 전역 상수가 아니라, fault-injection 데이터에서 허용 가능한 false alarm과 missed action을 기준으로 보정해야 한다.

한 번의 계산 예산 \(B\) 안에서 엔진 실행 여부 \(x_j\in\{0,1\}\)를 고르면 기본 문제는

\[
\max_{x_j}
\sum_j x_j EVSI_j
\]

subject to

\[
\sum_j x_j c_j\le B
\]

\[
x_j\le a_j
\]

\[
x_j=0 \quad \text{if } t+c_j>d_j
\]

이다. 엔진 사이의 선후 관계가 있으면 추가로

\[
x_j\le x_{\mathrm{parent}(j)}
\]

같은 dependency 제약을 둔다. EVSI/계산비용 비율로 정렬하는 greedy 방식은 구현이 간단한 휴리스틱이지만, 의존성·마감시간·동시 이벤트가 있는 경우 전역 최적을 보장하지 않는다.

### 7.6 현재 79초 what-if에 적용

현재 측정 조건은 다음과 같다.

- 한 번의 what-if가 약 79초
- 한 의사결정 예산은 약 120초
- 따라서 동일 비용의 what-if는 현재 구조에서 한 번만 평가 가능
- 후보가 없거나 조치가 불가능하면 실행 자체의 기대 가치는 0에 가깝다

권장 실행 순서는 다음과 같다.

1. **actionability gate:** 조치가 가능한 원인인지 확인한다.
2. **저비용 후보 생성:** 센서 증거, 상태별 모델, 원인 그래프에서 후보를 도출한다. 고정된 top-5/top-N을 하드코딩하지 않는다.
3. **저비용 반사실 평가:** 대략적인 surrogate 또는 기존 결과 캐시로 후보의 예상 효과를 추정한다.
4. **EVSI/비용 순위:** 예상 손실 감소가 큰 후보를 선택한다.
5. **고비용 what-if:** 실제로 이벤트가 활성 상태이고 조치 deadline 안에 완료될 수 있을 때만 실행한다.
6. **결과 검증:** 물리적 fault clearing과 경제적 조건을 별도로 평가한다.

현재 top-ranked suspect가 실제 장비인 경우가 16/92에 불과하고, 실제 장비를 후보로 평가한 경우도 10/62라는 내부 측정은 중요한 병목을 보여준다. 정보 시계가 실행 빈도만 줄이면 이 후보 선정 오류를 고치지 못한다. 반대로 잘못된 후보를 79초 동안 평가하면 정보 시계가 아무리 효율적이어도 해결률은 올라가지 않는다.

또한 질문에 제공된 실험에서 실제 장비를 직접 유지보수했을 때 물리적 고장은 5/5 해소됐지만, 전체 “resolved” 판정은 0/81이었다. 물리적 고장 해소와 경제적 판정은 다른 목표다. 따라서 VoI의 손실 함수는 검출률이나 장비 순위가 아니라, 프로젝트가 정의한 최종 해결·경제 조건을 포함해야 한다.

### 7.7 원인별 actionability gate

| 원인 유형 | 현재 확인된 제약 | 정보 시계 권장 |
|---|---|---|
| 장비 | 올바른 장비를 유지보수하면 물리적 고장이 해소될 수 있으나 후보 순위가 낮음 | 후보 구분의 VoI가 큰 경우에만 expensive what-if |
| 소모품 | 다수 사례에서 이미 유지보수 주문이 승인되어 추가 레버가 없음 | 레버 부재를 먼저 확인하고, 불필요한 what-if 생략 |
| 사람 | 이벤트가 짧고 스스로 종료될 수 있음 | 빠른 이벤트 기록과 즉시 분류, 완료 후 expensive what-if 금지 |
| 사고 | 짧게 지속되고 현재 레버가 없거나 효과가 없음 | 이벤트 상태·복구 여부 확인, 조치 가능성 없으면 분석 종료 |
| 차량 | 짧은 이벤트 또는 현재 레버의 부재 | 고속 event log와 heartbeat, 실행 가능한 조치가 있을 때만 계산 |

### 7.8 검증 실험: 고정 시계와 정보 시계의 공정한 비교

문헌에서 직접적인 AMS 비교가 발견되지 않았으므로 다음 실험이 필요하다.

- 같은 fault injection, 같은 random seed, 같은 상태·recipe·운전 조건을 사용한다.
- 고정 주기 방식과 정보 시계 방식에 같은 총 계산 예산을 부여한다.
- 같은 후보 생성·조치 집합을 사용해 실행 빈도 효과와 후보 선정 효과를 분리한다.
- 단기 이벤트, stuck sensor, 정상 recipe 전환, 장기 wear drift, 조치가 없는 원인을 모두 포함한다.
- shadow mode에서 실제 데이터 수집은 유지하고, 어떤 시점에 엔진을 실행했을지 먼저 기록한다.
- 그 다음 controlled simulation에서 실제로 샘플·엔진 실행을 줄여 결과를 비교한다.

주요 평가지표는 다음과 같다.

\[
S_C=1-\frac{C_{\mathrm{info}}}{C_{\mathrm{fixed}}}
\]

\[
\Delta Q=Q_{\mathrm{info}}-Q_{\mathrm{fixed}}
\]

여기서 \(C\)는 총 계산 비용, \(Q\)는 품질 지표다. 품질 지표는 다음을 각각 분리한다.

- fault detection recall
- correct equipment
- correct cause
- correct lever
- 물리적 fault clearing
- 경제 조건을 포함한 resolved rate
- false alarm per operating hour
- 짧은 이벤트의 missed detection
- decision latency와 deadline miss

프로젝트가 이미 사용하는 paired-seed 비교를 유지하고, resolved rate와 경제 손실을 최종 지표로 삼아야 한다. 계산 절감률이 커도 resolved rate가 악화되면 성공으로 판단해서는 안 된다.

---

## 8. 주요 실패 모드와 방지책

| 실패 모드 | 왜 발생하는가 | 방지책 |
|---|---|---|
| AMI 첫 최소값을 샘플링 간격으로 사용 | 임베딩 지연과 물리적 샘플링 주기를 혼동 | \(\Delta_s,\tau_s,W_s\) 별도 추정 |
| 엔트로피가 높은 센서를 우선 | 잡음이 정보량을 높일 수 있음 | fault label·decision loss와의 연관성 평가 |
| Nyquist 조건 없이 downsampling | aliasing과 고주파 고장 누락 | anti-alias filter, 고속 sentinel |
| 이벤트가 없으면 정상으로 간주 | stuck sensor나 통신 장애에서 새 이벤트가 없음 | 주기적 heartbeat와 최대 무응답 시간 |
| MSE를 짧은 윈도에서 계산 | scale이 커질수록 유효 표본 수 감소 | 최소 표본 수, scale별 편향·분산 검증 |
| fastMI를 연속 시계열에 그대로 적용 | i.i.d. 가정과 시간 의존성이 충돌 | block bootstrap·상태 분리 |
| hull inside ratio를 그대로 재학습 조건으로 사용 | 표본 수·자기상관·PCA 회전·모드 전환에 민감 | 독립 calibration, 상태별 기준, sequential test |
| PSI 0.1/0.25를 보편적 임계값으로 사용 | bin·표본 수·의존성에 따라 통계적 의미가 달라짐 | 기준 분포와 표본 수별 null 보정 |
| ADWIN/Page-Hinkley를 원시 다변량 데이터에 직접 사용 | 평균 변화 detector이며 분포·상태 가정이 맞지 않을 수 있음 | 잔차·오류율·inside indicator 등 스칼라 스트림에 적용 |
| conformal p-value를 시간 의존 데이터에 그대로 적용 | exchangeability 위반 | block·state-conditional calibration |
| 모든 이벤트 트리거가 동시에 발생 | 계산 burst와 deadline miss | hard budget, fixed-size task batch, urgency queue |
| 재학습 때 새 데이터를 즉시 정상에 편입 | 고장 데이터를 정상 baseline이 흡수 | quarantine, human/label confirmation, replay |
| 계산 주기를 줄이지만 후보 순위는 그대로 | 잘못된 장비를 더 적게 평가할 뿐임 | 후보 선정의 decision value와 진단 정확도 개선 |
| 실행 가능한 레버가 없는데 what-if 실행 | 계산 결과가 실제 조치로 이어지지 않음 | actionability gate |
| 짧은 사건이 계산 완료 전에 끝남 | 계산 latency가 이벤트 유효시간보다 김 | event-time priority, 빠른 경보, deadline gate |

---

## 9. 무엇이 확립됐고, 무엇이 아직 논쟁적인가

| 주장 | 판정 | 이유 |
|---|---|---|
| 대역 제한 신호의 샘플링은 Nyquist 조건과 anti-aliasing을 고려해야 한다 | 확립 | Shannon sampling theory와 신호 계측 원리 |
| ACF/AMI 첫 최소값은 임베딩 지연의 후보가 될 수 있다 | 확립된 방법론·실무 관행 | 상태공간 임베딩에서 사용되지만 최적 샘플링 주기는 아님 |
| 엔트로피율이 높으면 더 자주 샘플링해야 한다 | 일반적으로 성립하지 않음 | 잡음과 의사결정 관련성이 구분되지 않음 |
| MSE가 자동으로 패턴 윈도와 샘플링 간격을 결정한다 | 근거 부족 | 여러 척도의 복잡도 특징이지 보편적 clock optimizer가 아님 |
| GCMI·fastMI는 빠른 MI 추정에 유용하다 | 조건부로 확립 | copula·표본 의존성·표본 수 조건을 확인해야 함 |
| event-triggered/self-triggered control은 계산·통신을 줄일 수 있다 | 확립된 연구 분야 | 모델 기반 오차·안정성 가정 아래 보장 가능 |
| 제어 분야의 안정성 보장을 AMS 분석 엔진에 적용할 수 있다 | 성립하지 않음 | 분석 엔진에는 동일한 동역학·Lyapunov 구조가 없음 |
| VoI가 단순 엔트로피보다 의사결정 엔진 스케줄링에 적합하다 | 강한 설계 근거 | 정보의 가치가 최종 손실 감소량으로 정의됨 |
| AoI만으로 재실행 시점을 정할 수 있다 | 불충분 | 오래된 정보라도 결정이 맞을 수 있고, 새 정보라도 틀릴 수 있음 |
| 3D convex hull inside ratio가 drift의 보편적 검정이다 | 근거 부족 | 표본 수·상관·모드·차원 축소에 따라 false alarm이 달라짐 |
| PSI 0.1/0.25가 보편적인 통계 임계값이다 | 성립하지 않음 | 실무 휴리스틱이며 표본 수와 binning에 의존 |
| ADWIN/Page-Hinkley가 모든 분포 변화를 보장한다 | 성립하지 않음 | 평균 변화·boundedness·독립성 등 가정이 중요 |
| 비지도 drift detector가 \(P(Y\mid X)\) 변화도 항상 감지한다 | 성립하지 않음 | 입력 분포가 유지되는 real concept drift는 관측 분포만으로 감지할 수 없음 |
| 정보 시계가 AMS의 최종 resolved rate를 유지하면서 계산량을 줄인다 | not found | 동일 조건의 다단계 원인 진단·what-if 파이프라인에 대한 직접 실험이 공개되지 않음 |
| 샘플링 간격의 1/4을 jitter band로 쓰는 보편 규칙이 있다 | not found | 계측 오차·신호 변화율·장비 사양 기반으로 정해야 함 |

---

## 10. 참고 문헌 및 원문 URL

아래 목록은 이번 관점에서 핵심 근거로 사용한 문헌이다. 선행 일반 조사에 이미 포함된 일반 개념의 반복보다는, 최근 제조업·제어·통계·센서 네트워크 연구를 중심으로 정리했다.

1. Shannon, C. E. (1948). “A Mathematical Theory of Communication.” Bell System Technical Journal 27(3–4), 379–423, 623–656. https://doi.org/10.1002/j.1538-7305.1948.tb01338.x
2. Shannon, C. E. (1949). “Communication in the Presence of Noise.” Proceedings of the IRE 37(1), 10–21. https://doi.org/10.1109/JRPROC.1949.232969
3. Fraser, A. M., & Swinney, H. L. (1986). “Independent Coordinates for Strange Attractors from Mutual Information.” Physical Review A 33(2), 1134–1140. https://doi.org/10.1103/PhysRevA.33.1134
4. Richman, J. S., & Moorman, J. R. (2000). “Physiological Time-Series Analysis Using Approximate Entropy and Sample Entropy.” American Journal of Physiology—Heart and Circulatory Physiology 278, H2039–H2049. https://doi.org/10.1152/ajpheart.2000.278.6.H2039
5. Costa, M., Goldberger, A. L., & Peng, C.-K. (2002). “Multiscale Entropy Analysis of Complex Physiologic Time Series.” Physical Review Letters 89, 068102. https://doi.org/10.1103/PhysRevLett.89.068102
6. Lu, X., et al. (2021). “The Systematic Bias of Entropy Calculation in the Multi-Scale Entropy Algorithm.” Entropy 23(6), 659. https://doi.org/10.3390/e23060659
7. Manis, G., Platakis, D., & Sassi, R. (2024). “Sample Entropy Computation on Signals with Missing Values.” Entropy 26(8), 704. https://doi.org/10.3390/e26080704
8. Purkayastha, S., & Song, P. X.-K. (2024). “fastMI: A Fast and Consistent Copula-Based Nonparametric Estimator of Mutual Information.” Journal of Multivariate Analysis 201, 105270. https://doi.org/10.1016/j.jmva.2023.105270
9. Ince, R. A. A., et al. (2017). “A Statistical Framework for Neuroimaging Data Analysis Based on Mutual Information Estimators with Bias Correction.” PLOS Computational Biology 13(4), e1005668. https://doi.org/10.1371/journal.pcbi.1005668
10. Gutiérrez-Rojas, D., Räsänen, P., Belisário, A. B., Dzaferagic, M., de Almeida, G. M., & Nardelli, P. H. J. (2022). “Improving Fault Detection in Industrial Processes by Event-Driven Data Acquisition.” IEEE Access 10, 80918–80931. https://doi.org/10.1109/ACCESS.2022.3192972
11. Zhao, C., et al. (2022). “Perspectives on Nonstationary Process Monitoring in the Era of Industrial Artificial Intelligence.” Journal of Process Control 116, 255–267. https://doi.org/10.1016/j.jprocont.2022.06.011
12. Chiariotti, F., Kalør, A. E., Holm, J., Soret, B., & Popovski, P. (2022). “Scheduling of Sensor Transmissions Based on Value of Information for Summary Statistics.” IEEE Networking Letters 4(2), 92–96. https://doi.org/10.1109/LNET.2022.3172591
13. Maatouk, A., Assaad, M., & Ephremides, A. (2023). “The Age of Incorrect Information: An Enabler of Semantics-Empowered Communication.” IEEE Transactions on Wireless Communications 22(4), 2621–2635. https://doi.org/10.1109/TWC.2022.3213227
14. Stamatakis, C., et al. (2024). “Semantics-Aware Active Fault Detection in Status Updating Systems.” IEEE Open Journal of the Communications Society. https://doi.org/10.1109/OJCOMS.2024.3363731
15. Xu, C., & Xie, Y. (2023). “Conformal Prediction for Time Series.” Proceedings of ICML 2023. https://proceedings.mlr.press/v202/xu23r.html
16. Sun, S., & Yu, R. (2024). “Copula Conformal Prediction for Multi-Step Time Series.” ICLR 2024. https://openreview.net/forum?id=K5X4u2ckzq
17. Yurdakul, B., & Naranjo, J. (2021). “The Statistical Properties of the Population Stability Index.” Journal of Risk Model Validation 14(4). https://doi.org/10.21314/JRMV.2020.227
18. Bifet, A., & Gavaldà, R. (2007). “Learning from Time-Changing Data with Adaptive Windowing.” SIAM International Conference on Data Mining. https://doi.org/10.1137/1.9781611972771.42
19. Page, E. S. (1954). “Continuous Inspection Schemes.” Biometrika 41(1–2), 100–115. https://doi.org/10.1093/biomet/41.1-2.100
20. Shin, J., Ramdas, A., & Rinaldo, A. (2024; online 2023). “E-Detectors: A Nonparametric Framework for Sequential Change Detection.” New England Journal of Statistics in Data Science 2(2), 229–260. https://doi.org/10.51387/23-NEJSDS51
21. Lukats, D., Zielinski, O., Hahn, A., & Stahl, F. (2025). “A Benchmark and Survey of Fully Unsupervised Concept Drift Detectors on Real-World Data Streams.” International Journal of Data Science and Analytics 19, 1–31. https://doi.org/10.1007/s41060-024-00620-y
22. Chen, Y., Wang, T., & Samworth, R. J. (2022). “High-Dimensional Multiscale Online Changepoint Detection.” Journal of the Royal Statistical Society: Series B 84(1), 234–266. https://doi.org/10.1111/rssb.12447
23. Schölkopf, B., et al. (2001). “Estimating the Support of a High-Dimensional Distribution.” Neural Computation 13(7), 1443–1471. https://doi.org/10.1162/089976601750264965
24. Diallo, A. R., Homri, L., & Dantan, J.-Y. (2025). “Reducing False Alarms in Fault Detection: A Comparative Analysis Between Conformal Prediction and Classical Methods Applied to PCA and Autoencoders.” Journal of Process Control 152, article 103495. https://doi.org/10.1016/j.jprocont.2025.103495
25. Lin, C.-Y., Tseng, T.-L., & Tsai, T.-H. (2025). “A Multi-Machine and Multi-Modal Drift Detection (M2D2) Framework for Semiconductor Manufacturing.” Applied Sciences 15(12), 6500. https://doi.org/10.3390/app15126500
26. Webert, et al. (2026). “Event- vs. Time-Driven: Comparing Applicability of Sequential Data Types for Machine Learning-Based Reactive Fault Detection in Manufacturing.” Journal of Intelligent Manufacturing. https://doi.org/10.1007/s10845-026-02983-4
27. Li, L., & Parlikad, A. (2026). “Value-Based Active Sensing for Improving Sampling Efficiency.” IEEE Transactions on Systems, Man, and Cybernetics: Systems. https://doi.org/10.1109/TSMC.2026.3745855
28. Li, L. (2026). Cambridge research/thesis record on value-based active sensing and sampling efficiency. https://doi.org/10.17863/CAM.136663
29. Domenighini, M., et al. (2025). “Control Period Adaptation for Resource-Constrained MPC Applications.” European Control Conference 2025. https://doi.org/10.23919/ECC65951.2025.11187027
30. Domenighini, M., et al. (2026). “Predictive Allocation of Computational Resources for Model Predictive Controllers.” IEEE Conference on Control Technology and Applications 2026. https://doi.org/10.1109/CCTA62090.2026.11684228
31. Gräfe, J., & Trimpe, S. (2025). “Event-Triggered Robust Model Predictive Control under Hard Computation Resource Constraints.” European Control Conference 2025. https://doi.org/10.23919/ECC65951.2025.11187035
32. Deng, L., Shu, Z., & Chen, T. (2025). “Robust MPC with Event-Triggered Learning for Unknown Linear Time-Varying Systems.” Automatica 179, 112434. https://doi.org/10.1016/j.automatica.2025.112434

---

## 11. 이 관점이 우리 사례를 어떻게 바꾸는가

| 우리 사례에 대한 권고 | 근거 |
|---|---|
| 샘플링 간격과 AMI 임베딩 지연을 분리하고, Nyquist·anti-alias·고장 지속시간을 먼저 만족시킨다 | Shannon(1949): https://doi.org/10.1109/JRPROC.1949.232969 ; Fraser & Swinney(1986): https://doi.org/10.1103/PhysRevA.33.1134 |
| MSE는 여러 시간 척도의 특징으로 쓰고, 짧은 윈도·결측·scale bias를 보정한다 | Lu et al.(2021): https://doi.org/10.3390/e23060659 ; Manis et al.(2024): https://doi.org/10.3390/e26080704 |
| 정보량만으로 샘플링·엔진 실행을 결정하지 말고, fault/decision loss와 연결한다 | Chiariotti et al.(2022): https://doi.org/10.1109/LNET.2022.3172591 ; Li & Parlikad(2026): https://doi.org/10.1109/TSMC.2026.3745855 |
| 이벤트 기반 샘플링을 쓰더라도 stuck sensor와 짧은 이벤트를 위한 heartbeat·fast path를 유지한다 | Gutiérrez-Rojas et al.(2022): https://doi.org/10.1109/ACCESS.2022.3192972 ; Webert et al.(2026): https://doi.org/10.1007/s10845-026-02983-4 |
| inside ratio는 독립 calibration과 시간 의존성 보정 없이 재학습 임계값으로 사용하지 않는다 | Lukats et al.(2025): https://doi.org/10.1007/s41060-024-00620-y ; Shin et al.(2024): https://doi.org/10.51387/23-NEJSDS51 |
| PSI·ADWIN·Page-Hinkley는 상태별 잔차·오류율에 적용하고, 여러 detector의 false alarm을 함께 보정한다 | Yurdakul & Naranjo(2021): https://doi.org/10.21314/JRMV.2020.227 ; Bifet & Gavaldà(2007): https://doi.org/10.1137/1.9781611972771.42 ; Page(1954): https://doi.org/10.1093/biomet/41.1-2.100 |
| 정상 운전 모드 전환과 실제 concept drift를 분리하고, 반도체 공정의 단기·장기 drift를 별도로 감시한다 | Zhao et al.(2022): https://doi.org/10.1016/j.jprocont.2022.06.011 ; Lin et al.(2025): https://doi.org/10.3390/app15126500 |
| expensive what-if는 실행 가능 레버와 이벤트 deadline을 먼저 확인한 뒤 EVSI/비용으로 선택한다 | Stamatakis et al.(2024): https://doi.org/10.1109/OJCOMS.2024.3363731 ; Gräfe & Trimpe(2025): https://doi.org/10.23919/ECC65951.2025.11187035 |
| 평균 계산량뿐 아니라 120초 예산 내 peak 계산량과 엔진 간 의존성을 관리한다 | Domenighini et al.(2025): https://doi.org/10.23919/ECC65951.2025.11187027 ; Domenighini et al.(2026): https://doi.org/10.1109/CCTA62090.2026.11684228 |
| 최종 성공은 검출률이 아니라 경제 조건을 포함한 resolved rate로 평가하고, 고정 시계와 정보 시계를 paired-seed·동일 예산으로 비교한다 | Webert et al.(2026): https://doi.org/10.1007/s10845-026-02983-4 ; Li & Parlikad(2026): https://doi.org/10.17863/CAM.136663 |

