---
id: P106-webgpt-critic
question_id: P106
domain: common-engine
source: webgpt-critic
title: 재순환 건조의 시간 가변 급기 조건 시험
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — 급기 수분 두 경계에서만 후보를 판정
---
# P106 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# P106 · 반대 증거 · 실패 사례
## 순환 건조 루프에서 시간변화 입구 습도 전파를 믿어도 되는가?

- 조사 시각: 2026-11-29
- 관점: 회의론자·반증·실패 조건·음성/무효 결과·측정 편향
- 범위: 순환 가열·건조 루프, 공기 혼합체적, 수송 지연, 복귀 공기 수분 부하, 다공성 제품의 흡·탈습, 독립 검증 자료
- 기존 자료: 같은 경로의 `research-loop/results/P106/webgpt.md`를 먼저 읽었다. 그 문서의 일반적인 모델 계열과 표준 설명을 반복하지 않고, 그 문서에서 사용하지 않은 실험·센서·흡착 동역학·RTD 반례를 우선했다.
- 주의: 프로젝트 내부 수치와 현재 기능 범위는 사용자가 제공한 브리프를 전제로 한다. 외부 문헌의 계수·시간상수는 해당 연구의 장치·재료·조건에만 적용되는 관측값이지, 프로젝트 장치의 보정값이 아니다.

---

## 1. 요약 판정

### 1.1 결론

**입구 습도의 시간변화를 전파하는 물리적 근거는 있다. 그러나 현재 공개된 근거만으로는 임의의 재순환 건조 루프에서 복귀 습도와 제품 잔류 수분까지 정확하게 예측한다는 주장을 뒷받침하지 못한다.**

핵심 문제는 하나의 지연시간을 찾는 일이 아니다. 적어도 다음 네 종류의 동특성을 분리해야 한다.

1. **공기 이동:** 배관·체적·분기·혼합·우회 흐름으로 생기는 체류시간 분포
2. **수분 저장·방출:** 제품, 벽면, 흡착층, 필터, 응축수에 의한 수분 축적과 방출
3. **측정기 동특성:** 습도 센서, 온도 센서, 샘플링 라인의 지연과 온도 교차 민감도
4. **공급·제어 동특성:** 가습기, 제습기, 밸브, 유량 제어기, 팬의 명령 응답

이 네 가지를 하나의 1차 지연 또는 하나의 plug-flow 지연으로 합치면, 모델이 관측한 지연을 잘못된 물리 현상에 배정할 수 있다. 고정된 유량과 한 번의 습도 계단 입력에 잘 맞는 모델도 방향이 반대인 계단, 램프, 다른 초기 수분, 다른 온도에서 실패할 수 있다. [S3, S5, S6, S10, S11, S12, S13]

### 1.2 증거의 등급

| 판정 | 현재 말할 수 있는 것 | 말할 수 없는 것 |
|---|---|---|
| 확립된 사실 | 상대습도(RH)는 온도에 따라 변하므로 보존되는 수분 상태량으로 직접 전파하면 안 된다. 건공기 기준 습도비를 쓰고 질량수지를 닫아야 한다. | RH 시계열 하나만으로 제품 수분이나 복귀 습도를 결정할 수 있다는 주장 |
| 확립된 사실 | 공기 체류시간과 센서 응답은 서로 다른 동특성이며, 일부 실험에서는 여러 시간상수와 방향 비대칭이 측정됐다. | 모든 장치에 공통으로 적용되는 하나의 센서 시간상수 또는 루프 시간상수 |
| 확립된 사실 | 일부 목재·셀룰로오스 계열 재료에서는 단순 Fick 확산이나 두 지수함수의 병렬 모델이 실험 동역학을 설명하지 못한다. | 이 결과를 석고·식품·다른 다공성 제품에 그대로 적용하는 것 |
| 논쟁 중 | 재료의 흡·탈습 이력과 온도 의존성을 항상 명시적으로 모델링해야 하는지 여부. 짧은 과도 구간에서는 중요할 수 있지만 장기 평균에서는 영향이 작을 수 있다. | 모든 재료에서 hysteresis 상태를 반드시 넣어야 한다는 보편 규칙 |
| 논쟁 중 | 단일 혼합체적, tanks-in-series, 축방향 분산 모델 중 어느 모델이 충분한지 여부. 형상·유량·센서 배치에 따라 다르다. | 3차원 배관망에 대한 보편적인 체류시간 분포 |
| not found | 제품 질량, 입구 습도, 복귀 공기 습도, 유량, 응축수까지 동기화한 재순환 건조기의 공개 step+ramp 원시 데이터셋 | 이 데이터셋을 사용한 독립적인 모델 정확도 수치 |
| not found | 현재 프로젝트의 10 g/s 조건에서 검증된 혼합체적 시간상수, 수분전달계수, 제품별 유효확산계수 | 문헌에서 가져온 숫자를 프로젝트의 보정값으로 사용할 근거 |
| not found | 이 응용 분야에 공통으로 적용되는 사전 등록 phase-lag 허용오차 또는 mass-balance 허용오차 | 임의의 5%, 10% 같은 값을 표준 합격선으로 주장할 근거 |

### 1.3 가장 중요한 반증

- 2021년 fixed-bed regenerator 연구에서는 온도와 습도가 동시에 바뀌는 비등온 과도 구간에서 습도 측정값이 실제보다 크게 나타나는 현상이 보고됐다. [S11]
- 2016년 실리카겔 코팅 열·에너지 휠 실험에서는 센서 자체와 흡착층의 응답을 분리해야 했고, 유량과 흡·탈착 방향에 따라 두 개의 시간상수가 크게 달라졌다. [S10]
- 반대로 Fathieh et al. (2016)의 별도 소형 실리카겔 코팅 휠 연구에서는 제한된 재료·운전 범위에서 습도 step 응답을 1차 선형계로 근사하고 표준 시험과 좋은 일치를 얻었다. 즉 1차 모델이 항상 틀린 것도 아니며, 검증 범위를 넘어 일반화하는 것이 문제다. [S10b]
- 2019년 목재 세포벽 수증기 흡착 동역학 검토는 Fick 확산 가정과 parallel exponential kinetics(PEK) 모델의 물리적 해석에 강한 한계를 제시한다. [S6, S7]
- 2026년 재순환율 96.7%인 clean/dry room 실험에서는 CO₂ 추적자 농도가 재순환으로 되돌아와 공기 연령을 계산할 수 없었다. 물은 제습기에서 제거되지만 CO₂는 같은 방식으로 제거되지 않으므로, CO₂ 추적자를 수증기 수송의 대리변수로 쓰는 것도 위험하다. [S5]

---

## 2. (a) 의사결정·관측 단위·결정 시점의 정보

### 2.1 무엇을 결정하는가

이 보고서에서 의사결정 단위는 시간 인덱스 \(k\)에서 한 번 수행하는 **운전 후보 평가 또는 setpoint 선택**이다.

- 결정 시각: \(t_k\)
- 예측 구간: \(H\)초
- 후보 제어: 공급 공기 온도, 공급 습도 또는 습도비, 건공기 질량유량, 재순환 비율, 가습·제습 명령
- 예측 대상:
  - 건조기 입구 습도비 \(W_{\mathrm{in}}(t)\)
  - 건조기 출구·복귀 습도비 \(W_{\mathrm{return}}(t)\)
  - 제품 수분함량 \(X_p(t)\)
  - 제품 온도 \(T_p(t)\)
  - 응축 또는 벽면 수분 저장량
- 의사결정 결과: 제약을 만족하는 후보인지, 그리고 후보 간 예측 차이가 측정 불확실성보다 큰지

예를 들면 다음과 같이 정의할 수 있다.

\[
u_k^* =
\arg\min_{u\in\mathcal U}
J\left(
\widehat T_p(t_k+H),
\widehat X_p(t_k+H),
\widehat W_{\mathrm{return}}(t_k:t_k+H),
E(u)
\right)
\]

제약은 \(T_p(t_k+H)\ge T_{\mathrm{target}}\), \(X_p(t_k+H)\le X_{\mathrm{max}}\), 응축·재료 한계·유량 한계 등으로 둔다. 이 목적함수는 프로젝트용 정의이며, 특정 문헌에서 검증된 보편 목적함수라는 뜻은 아니다.

### 2.2 관측 단위

관측 단위는 한 번의 건조 배치 전체가 아니라 **시간이 동기화된 한 시각의 측정 레코드**다. 최소한 다음 항목을 같은 시각 기준으로 기록해야 한다.

| 항목 | 기호 | 단위 | 필요한 위치·설명 |
|---|---|---|---|
| 건구온도 | \(T\) | °C 또는 K | 가습·혼합 전 공급, 건조기 입구, 건조기 출구, 복귀, 제품 표면·중심 |
| 상대습도 | \(\phi\) | 0–1 또는 %RH | 각 공기 측정점. 센서 온도도 함께 저장 |
| 압력 | \(p\) | Pa | 습도비 환산과 밀도 계산 |
| 습도비 | \(W\) | kg-water/kg-dry-air | 원시 RH에서 계산한 파생값. RH 원시값을 보존 |
| 건공기 질량유량 | \(\dot m_{da}\) | kg-dry-air/s | 분기별 유량과 전체 유량 |
| 재순환 비율 | \(r\) | 무차원 | 체적비인지 건공기 질량비인지 명시 |
| 제품 총질량 | \(m_p\) | kg | 로드셀 원시값, tare, 온도 보정 포함 |
| 건조 고형분 질량 | \(m_d\) | kg | 별도 건조 시험 또는 검증값 |
| 제품 수분함량 | \(X_p\) | kg-water/kg-dry-solid | 건량 기준인지 습량 기준인지 명시 |
| 응축수 | \(M_{\mathrm{cond}}\) | kg | 응축기·드레인에서 수집한 누적량 |
| 장치 명령 | \(u\) | 명령값 | 가습기, 제습기, 밸브, 팬, 히터 |
| 시각 | \(t\) | s | 공통 monotonic clock 및 센서별 원시 timestamp |

습도 측정법의 범위와 불확실성 산정은 ANSI/ASHRAE Standard 41.6-2025의 대상이다. 다만 이 표준이 특정 센서의 과도 응답을 자동으로 제거하거나 모든 동적 시험의 시간상수를 보장하는 것은 아니다. [S1]

### 2.3 RH를 직접 전파하면 생기는 오류

상대습도는 수증기 분압과 해당 온도의 포화수증기압의 비다.

\[
\phi = \frac{p_v}{p_{ws}(T)}
\]

건공기 기준 습도비는 다음과 같이 정의한다.

\[
W =
0.621945\frac{p_v}{p-p_v}
\]

여기서:

- \(W\): 습도비, kg-water/kg-dry-air
- \(p_v\): 수증기 분압, Pa
- \(p_{ws}(T)\): 온도 \(T\)에서 포화수증기압, Pa
- \(p\): 전체 압력, Pa
- \(\phi\): 상대습도, 무차원 비율

따라서 동일한 수증기 질량을 가진 공기도 가열되면 RH가 낮아지고 냉각되면 RH가 높아진다. 열교환기와 건조 루프를 통과하면서 RH 자체를 보존량처럼 이동시키면, 실제 수분 추가·제거가 없는데도 수분이 변한 것처럼 계산한다. psychrometric 정의는 ASHRAE Handbook—Fundamentals 2025, Chapter 1의 Psychrometrics를 기준으로 한다. [S2]

프로젝트의 10 g/s가 건공기 질량유량인지 습공기 전체 질량유량인지도 반드시 고정해야 한다.

습공기 전체 질량유량을 \(\dot m_{ma}\)로 정의했다면:

\[
\dot m_{da}=\frac{\dot m_{ma}}{1+W}
\]

이다. 10 g/s를 건공기 기준으로 고정한 경우와 습공기 전체 질량으로 고정한 경우는 습도 변화 시 건공기 유량이 달라진다. 어느 기준인지 현재 브리프만으로는 not found다.

### 2.4 결정 시점에 사용할 수 있는 정보

결정 시각 \(t_k\)에서 사용할 수 있는 정보는 다음과 같이 나눠야 한다.

**사용 가능한 정보**

- \(t_k\)까지의 입구·출구·복귀 온습도 기록
- 현재 유량, 재순환 비율, 밸브·팬·가습기 명령
- 현재 제품 질량, 초기 수분함량, 제품 온도
- 현재까지 추정한 공기·벽면·제품의 저장 상태
- \(t_k\) 이후 이미 확정된 공급 setpoint 스케줄

**사용할 수 없는 정보**

- \(t_k\) 이후 실제로 발생했지만 당시에는 알려지지 않았던 입구 습도
- 미래 제품 질량 측정값
- holdout 시험 결과를 보고 나중에 맞춘 계수

미래 입구 습도가 외부 예보 또는 계획값으로 제공된다면, 이는 관측값이 아니라 불확실성이 있는 미래 입력으로 구분해야 한다. 실제 미래 입구 습도를 그대로 넣은 오프라인 재생시험은 물리 모델 검증에는 쓸 수 있지만, 온라인 의사결정 성능 검증으로 부르면 안 된다. 시간 순서를 보존한 out-of-sample 검증의 고전적 근거는 Tashman(2000)의 rolling-origin 및 out-of-sample 검토다. [S18]

### 2.5 샘플링에 대한 반증

샘플링 간격을 30초 같은 임의의 엔진 시간 간격으로 고정해서는 안 된다. Fathieh의 실리카겔 열교환기 실험에서 센서·장치 응답은 수초에서 수백 초까지 달라졌고, Krishnan의 비등온 시험에서는 초기 수십 초가 측정 오류에 특히 취약했다. 가장 빠른 의미 있는 동특성보다 충분히 빠르게 기록해야 한다. [S10, S11]

권고는 \(\Delta t\le\tau_{\min}/5\)를 초기 설계 기준으로 두고, 실제 센서·장치의 step calibration 결과로 다시 정하는 것이다. 이 비율은 이 보고서의 시험 설계 제안이지, ASHRAE가 모든 장치에 정한 보편 기준은 아니다.

---

## 3. (b) 혼합체적·수송 지연·복귀 수분 부하를 다루는 방법과 실패 조건

### 3.1 혼합체적: 보존식은 필요하지만 완전혼합은 가정이다

건공기 질량 \(M_{da,i}\)가 들어 있는 혼합체적 \(i\)에 대한 수증기 질량수지는 다음과 같다.

\[
M_{da,i}\frac{dW_i}{dt}
=
\sum_j \dot m_{da,j}^{in}W_j^{in}
-
\sum_l \dot m_{da,l}^{out}W_i
+
S_i
\]

여기서:

- \(M_{da,i}\): 체적 안 건공기 질량, kg-dry-air
- \(W_i\): 체적 평균 습도비, kg-water/kg-dry-air
- \(\dot m_{da}^{in},\dot m_{da}^{out}\): 건공기 질량유량, kg-dry-air/s
- \(S_i\): 수증기 발생·제거율, kg-water/s

\(S_i\)에는 제품 증발, 벽면 흡착·탈착, 응축, 가습기·제습기 효과가 들어간다. 이 항들을 생략하면 공기 혼합만 계산하는 것이지 수분이 실제로 어디에 저장되는지 계산하는 것이 아니다.

한 개의 입구와 출구가 있고 건공기 유량이 일정한 단순 체적에서는:

\[
\frac{dW_i}{dt}
=
\frac{W_{in}-W_i}{\tau_i}
+
\frac{S_i}{M_{da,i}}
\]

\[
\tau_i=\frac{M_{da,i}}{\dot m_{da}}
\]

기체 밀도와 체적이 일정한 경우에만 \(\tau_i\approx V_i/Q_i\)로 쓸 수 있다.

**실패 조건**

- 실제 공간에 dead zone, bypass, 단락 흐름이 있는 경우
- 체적 내부가 완전히 혼합되지 않는 경우
- 분기별 유량이 바뀌거나 압력·온도 변화로 밀도와 체적유량이 변하는 경우
- 제품·벽면·필터에 의한 흡착·탈착을 \(S_i=0\)으로 둔 경우
- 여러 센서가 체적 평균이 아닌 국소 값을 측정하는 경우

혼합체적 모델은 질량보존식이 맞더라도, 실제 공간의 혼합 상태를 정확하게 대표한다는 보장은 없다. RTD 문헌은 이상적 혼합·분산 모델이 실제 흐름의 우회·정체·비대칭을 완전히 표현하지 못할 수 있음을 다룬다. [S3, S4]

### 3.2 재순환 혼합: 복귀 공기는 수분 부하를 다시 공급한다

가습기·제습기가 없고, 누설이 없으며, 건공기 질량 기준으로 재순환 비율 \(r\)을 정의하면 건조기 공급 습도비는 단순화해 다음과 같이 쓸 수 있다.

\[
W_{supply}
=
(1-r)W_{fresh}
+
rW_{return}
\]

가습·제습이 존재하면:

\[
W_{supply}
=
(1-r)W_{fresh}
+
rW_{return}
+
\Delta W_{humidifier}
-
\Delta W_{dehumidifier}
\]

여기서:

- \(r\): 건공기 질량 기준 재순환 비율, 무차원
- \(W_{fresh}\): 신선 공기 습도비
- \(W_{return}\): 건조기 출구 또는 복귀 공기 습도비
- \(\Delta W_{humidifier}\): 가습으로 추가되는 습도비
- \(\Delta W_{dehumidifier}\): 제습으로 제거되는 습도비

이 식은 혼합점의 순간적인 질량비를 나타내는 단순식이다. 제습기·흡착층에 저장된 수분의 동특성까지 표현하려면 별도의 저장 상태가 필요하다.

**중요한 반례:** Leisner 등(2026)은 재순환율 96.7%, 시간당 27회 공기 교환 조건의 clean/dry room에서 CO₂ 추적자 농도가 재순환되어 남는 문제 때문에 공기 연령을 계산할 수 없었다고 보고했다. 해당 장치에서 물은 제습 시스템에 의해 제거되지만 CO₂는 동일한 방식으로 제거되지 않는다. 따라서 CO₂의 체류시간 분포를 수증기의 체류시간 분포와 같다고 놓는 것은 잘못될 수 있다. [S5]

이 결과는 모든 건조 루프에서 CO₂ 추적자를 사용할 수 없다는 뜻이 아니다. 제습기·흡착층·누설·응축이 추적자와 수증기에 다르게 작용하는 조건에서 둘을 같은 물질로 취급하면 안 된다는 뜻이다.

### 3.3 순수 수송 지연: plug-flow는 가장 강한 이상화다

이상적인 plug-flow 구간은:

\[
W_{out}(t)=W_{in}(t-\theta)
\]

\[
\theta=\frac{V}{Q}
\]

로 표현할 수 있다.

이 식은 모든 유체 요소가 같은 시간에 이동하고, 축방향 분산·우회·정체·벽면 흡착이 없다는 가정이다.

실제 흐름이 체류시간 분포 \(E(\theta)\)를 갖는다면, 선형·수동 수송 구간의 출력은 다음과 같은 convolution으로 표현할 수 있다.

\[
W_{out}(t)
=
\int_0^\infty E(\theta)W_{in}(t-\theta)d\theta
\]

\[
\int_0^\infty E(\theta)d\theta=1
\]

여기서 \(E(\theta)\)는 체류시간 \(\theta\)에서의 정규화된 분포이며 단위는 s\(^{-1}\)이다. 이 표현은 입력과 출력이 선형이고 시간불변이며, 구간 내 수분 생성·흡착·응축이 없거나 별도 항으로 분리될 때만 직접 적용할 수 있다. [S3]

### 3.4 Tanks-in-series도 자동으로 정답이 되지는 않는다

동일한 혼합탱크 \(N\)개를 직렬로 연결한 모델의 체류시간 분포는 다음과 같다.

\[
E_N(\theta)
=
\frac{(N/\tau)^N\theta^{N-1}e^{-N\theta/\tau}}
{(N-1)!}
\]

- \(N\): 직렬 혼합체적 수, 무차원 정수
- \(\tau\): 전체 평균 체류시간, s
- \(\theta\): 체류시간, s

평균은 \(\tau\), 분산은 \(\tau^2/N\)이다.

이 모델은 plug-flow와 완전혼합 사이의 여러 분포를 근사할 수 있지만, 실제 분포가 이 형태라는 보장은 없다.

Zhang 등(2023)은 constructed wetland의 36개 RTD 자료를 비교하면서 tanks-in-series 모델이 모든 데이터에 적합한 것이 아니라 일부 경우에만 유효하다고 보고했다. 측정 간격, 관측 오차, 시험을 너무 일찍 종료하는 문제가 RTD의 모멘트 추정에도 영향을 줬다. 이 연구는 액체가 흐르는 습지 시스템 연구이므로 그 수치 계수를 공기 건조 루프에 옮길 수는 없다. 다만 RTD 모델을 하나 선택하고 모든 시스템에 적용하는 방식이 위험하다는 방법론적 반례다. [S4]

### 3.5 센서 응답을 별도 상태로 두어야 한다

센서의 1차 응답을 단순화하면:

\[
\tau_s\frac{dy}{dt}+y=W
\]

이다.

- \(y\): 센서 출력
- \(W\): 실제 습도비
- \(\tau_s\): 센서 시간상수, s

하지만 실제 센서와 측정 장치가 한 개의 시간상수로 설명되지 않는 경우가 있다. 두 지수 응답을 쓰면:

\[
y(t)
=
W_\infty
-
\Delta W
\left[
\gamma_1e^{-t/\tau_1}
+
\gamma_2e^{-t/\tau_2}
\right]
\]

\[
\gamma_1+\gamma_2=1
\]

여기서 \(\tau_1,\tau_2\)는 s, \(\gamma_1,\gamma_2\)는 무차원 가중치다.

Fathieh(2016)는 실리카겔 코팅 heat/energy wheel 시험에서 센서만의 응답과 장치의 응답을 구분했다. Krishnan(2021)은 온도와 습도가 동시에 변하는 비등온 시험에서 센서의 과도 응답이 측정 결과에 미치는 영향을 보고했다. [S10, S11]

따라서 측정된 복귀 습도 지연은:

\[
\tau_{\mathrm{observed}}
\neq
\tau_{\mathrm{air}}
\]

일 수 있다. 실제로는 공기 이동, 제품·벽면 저장, 센서, 샘플링 튜브, 제어기의 지연이 합쳐져 나타날 수 있다.

**잘못된 사용:** 측정된 \(t_{90}\)을 그대로 배관 체류시간으로 취급하거나, 센서의 느린 응답을 제품의 흡착 시간상수로 보정하는 것.

### 3.6 제품 수분의 공급항: 공기 습도만으로 결정되지 않는다

건량 기준 제품 수분함량을:

\[
X_p=\frac{m_p-m_d}{m_d}
\]

로 정의한다.

- \(m_p\): 현재 제품 질량, kg
- \(m_d\): 건조 고형분 질량, kg
- \(X_p\): kg-water/kg-dry-solid

제품의 수분 감소에 따른 증발량은:

\[
\dot m_{\mathrm{evap}}
=
-m_d\frac{dX_p}{dt}
\]

로 정의할 수 있다.

단순 표면 물질전달식의 예는:

\[
\dot m_{\mathrm{evap}}
=
k_g A
\left(
\rho_{v,s}-\rho_{v,b}
\right)
\]

이다.

- \(k_g\): 기체 측 물질전달계수, m/s
- \(A\): 유효 교환 면적, m²
- \(\rho_{v,s}\): 제품 표면의 수증기 밀도, kg/m³
- \(\rho_{v,b}\): 벌크 공기의 수증기 밀도, kg/m³

표면 평형 상태를 단순화하면:

\[
p_{v,s}=a_w(X_p,T_s,h)p_{ws}(T_s)
\]

\[
\rho_{v,s}=\frac{p_{v,s}}{R_vT_s}
\]

여기서 \(a_w\)는 수분활성도, \(h\)는 흡습·탈습 이력 상태다. 이력 변수를 생략하면 같은 \(X_p,T_s\)에서 같은 표면 평형을 가정하게 된다.

목재 세포벽의 수증기 흡착 동역학에 대한 Thybring 등(2019)의 검토는 단순 Fick 확산과 PEK 모델의 일반화에 문제를 제기한다. 일부 조건에서 흡착 이력, 온도, 세포벽의 비평형 과정이 중요하기 때문이다. [S6, S7]

따라서 현재 엔진의 다공성 제품 모델에서 \(k_g\), \(D_{\mathrm{eff}}\), 수분활성도 곡선을 다른 재료에서 가져와 고정하는 것은 근거가 부족하다. 현재 프로젝트 제품별로 독립 측정된 이 값은 not found다.

### 3.7 벽면·필터·흡착층은 숨은 수분 저장고다

제품 외에도 다음 요소가 수분을 저장하거나 방출할 수 있다.

- 배관 내벽, 단열재, 호스
- 필터, 다공성 지지체
- 실리카겔 등 흡착층
- 냉각 구간의 응축수
- 제품 트레이와 접촉면

이들을 모두 무시하고 제품 질량 감소와 공기 습도 증가를 직접 같다고 놓으면 질량수지가 닫히지 않을 수 있다. 재료의 흡착 동역학이 단일 평형 등온선이나 하나의 시간상수로 충분하지 않다는 근거는 목재 세포벽 연구와 실리카겔 열교환기 연구에서 확인된다. [S6, S7, S10]

### 3.8 질량수지 폐쇄: 모델 내부 보존과 실험 폐쇄를 구분한다

건조기 공기 구간을 제어체적으로 두면:

\[
\Delta M_{v,air}
=
\int_{t_0}^{t_1}
\left[
\dot m_{da,in}W_{in}
-
\dot m_{da,out}W_{out}
\right]dt
+
M_{p,loss}
-
M_{cond}
-
M_{wall}
\]

여기서:

- \(\Delta M_{v,air}\): 구간 안 수증기 재고 변화, kg-water
- \(M_{p,loss}\): 제품에서 실제로 빠져나온 물의 질량, kg-water
- \(M_{cond}\): 구간 안에서 회수된 응축수, kg-water
- \(M_{wall}\): 벽·필터·흡착층의 순 수분 흡착량, kg-water. 흡착은 양수, 탈착은 음수
- \(\dot m_{da}W\): 건공기 유량을 기준으로 한 수증기 질량유량, kg-water/s

제품의 수분 손실은:

\[
M_{p,loss}=m_d(X_{p,0}-X_{p,1})
\]

로 계산한다.

따라서 질량수지 잔차는:

\[
r_{MB}
=
M_{p,loss}
-
\left[
\Delta M_{v,air}
+
\int_{t_0}^{t_1}
\dot m_{da}(W_{out}-W_{in})dt
+
M_{cond}
+
M_{wall}
\right]
\]

이다.

이 잔차가 0에 가까워야 한다. 단, \(M_{wall}\)과 응축수를 측정하지 않고 임의로 0으로 두면, 잔차가 크다는 사실만으로 제품 모델이 틀렸다고 할 수 없고, 반대로 잔차가 작아도 누락된 저장항이 서로 상쇄됐을 가능성을 배제할 수 없다.

**중요:** 제품 로드셀의 질량 감소가 모두 물의 증발이라는 가정도 검증해야 한다. 분진, 휘발성 성분, 샘플 이동, 온도에 따른 로드셀 영점 변화, 공기 유동에 의한 힘이 포함될 수 있다. Schugmann과 Foerst(2022)는 고속 공기 유동에서 시료의 공력 효과와 질량 측정 오차를 보정하는 절차를 제시했다. [S12]

전체 재순환 루프를 제어체적으로 잡으면 내부 순환 유량은 상쇄되지만, 외부 신선 공기·배기·가습기·제습기·응축수의 외부 경계 항을 추가해야 한다.

### 3.9 가까운 엘보의 영향은 단순 압력손실 합산으로 해결되지 않는다

Petersen, Gorman, Sparrow(2018)는 두 개의 90° 엘보가 가까이 배치될 때 단일 엘보 압력손실 계수를 그대로 더할 수 없음을 수치해석으로 분석했다.

- Reynolds 수: \(10^4, 5\times10^4, 2\times10^5\)
- 엘보 간격: 0–100 pipe diameters
- S형과 out-of-plane 배치에서는 3–5D 간격에서 압력손실이 최소가 되는 구간이 나타났다.
- 연구는 두 엘보 조합에 대해 새 실험을 수행한 것이 아니라 CFD 결과를 기존 단일 엘보 실험 등과 비교해 검토했다. [S17]

이 연구의 Reynolds 수 범위는 프로젝트의 10 g/s 공기 유량에 직접 적용할 수 없다. 파이프 직경·온도·압력·유체 물성이 주어져야 Reynolds 수를 계산할 수 있다. 그러나 현재의 단일 원형 엘보와 평면 배관 결과를 가까운 3차원 엘보 조합에 그대로 적용하면 안 된다는 반증은 된다.

---

## 4. (c) 발표된 수치 범위와 전이 가능성

### 4.1 센서·장치의 과도 응답

| 연구·조건 | 보고된 수치 | 단위·분모 | 해석과 전이 한계 |
|---|---|---|---|
| Fathieh et al. (2016), 소형 silica-gel 코팅 휠, 입자 55 μm·공극 폭 77.5 Å | step 응답을 1차 선형계로 근사, 표준 시험과 좋은 일치 | 해당 소형 휠·재료·운전 범위 | 제한 조건 안에서는 단순 모델이 충분할 수 있다. 저자들은 상관식이 특정 desiccant와 운전범위에만 유효하다고 명시한다. [S10b] |
| Fathieh(2016), 센서만, 23°C, RH 계단, Re=87 | 상승 시 \(\tau_1=6.4\pm0.3\), \(\tau_2=88.8\pm21.4\); 하강 시 \(\tau_1=7.1\pm0.5\), \(\tau_2=80.9\pm13.4\) | 초(s), 센서 step-response 적합 시간상수 | 센서 자체도 두 시간상수로 나타날 수 있다. 모든 습도 센서에 적용 불가. [S10] |
| Fathieh(2016), 실리카겔 코팅 열·에너지 휠, RH 계단 상승, Re=26 | \(\tau_1=60.2\), \(\tau_2=469.3\) | 초(s), 시험 장치 응답 | 공기 수송만이 아니라 흡착층의 저장 응답을 포함하는 장치별 결과. [S10] |
| Fathieh(2016), 같은 장치, Re=174 | 상승 시 \(\tau_1=12.2\), 두 번째 모드 관측 안 됨 | 초(s) | 유량 증가에 따라 응답이 달라졌으며, 낮은 유량의 두 시간상수를 고정해 적용하면 안 된다. [S10] |
| Fathieh(2016), 같은 장치, RH 계단 하강, Re=26 | \(\tau_1=45.1\), \(\tau_2=208.2\) | 초(s) | 흡착과 재생 방향이 대칭이 아님. [S10] |
| Fathieh(2016), 같은 장치, RH 계단 하강, Re=174 | \(\tau_1=22.9\), \(\tau_2=101.8\) | 초(s) | 하강 방향에서도 유량 의존성과 느린 모드가 남는다. [S10] |
| Krishnan(2021), 고정층 재생기 시험, 등온 RH 계단 | 습도 센서 시간상수 5.09 | 초(s) | 해당 센서·장치의 등온 시험값이지, 비등온 시험의 보정값이 아니다. [S11] |
| Krishnan(2021), \(\Delta T=12^\circ C\), \(\Delta RH=30\%\) 동시 변화 | 초기 5–50초에 측정된 출구 습도비가 입구보다 약 1.5배 크게 나타나는 과도 측정 문제 보고 | 비율, 입구 습도비 대비 출구 측정값 | 실제 공정에서 수분이 갑자기 1.5배 생성됐다고 해석하면 안 된다. 센서 온도 민감도와 과도 응답이 섞인 사례다. [S11] |

Fathieh(2016)의 수치는 실리카겔 코팅 heat/energy wheel과 그 센서에 대한 결과다. 현재 엔진의 porous product, 배관, 벽면, 석고에 적용할 수 있는 보편 시간상수가 아니다. [S10]

### 4.2 실제 건조기의 습도 계단 입력

Schugmann과 Foerst(2022)는 얇은 막을 건조하는 장치에서 공급 습도 변화를 의도적으로 가했다.

| 항목 | 보고값 | 해석 |
|---|---:|---|
| 습도 입력 | 0% RH에서 30% RH로 변경 후 되돌림 | 단일 통과형 건조기의 step/pulse 시험 |
| 공기 온도 | 100°C 조건의 동적 습도 시험 | 제품·공기 온도가 다른 일반 다공성 제품에 직접 전이 불가 |
| 공기 속도 | 0.6 m/s | 장치 형상과 시료 배치에 종속 |
| 초기 제품 수분 | 9 g/g dry basis | 매우 높은 초기 수분을 가진 maltose 기반 얇은 막 |
| MFC 응답 | 상승 명령 후 약 20초에 setpoint의 85%, 하강 후 약 3초에 0% | 공급 제어기 자체가 비대칭 |
| 제품 건조율 변화 | 새로운 건조율에 도달하는 데 약 30–40초 | 제품 응답과 공급 응답이 동일하지 않음 |
| 건조율 변화 크기 | 습도 증가 시 약 절반, 감소 시 다시 약 두 배 | 제품 건조율이 공급 습도에 민감함 |
| 질량 측정 | 공력 효과 보정, 최대 편차 약 0.21% 보고 | 해당 장치의 얇은 막·로드셀·유속 조건에 한정 |

이 연구는 입구·출구 쪽의 습도 측정점과 제품 질량을 함께 다뤘다는 점에서 유용하다. 그러나 재순환 루프가 아니고, 임의의 다공성 제품도 아니며, 보고된 실험은 습도 step/pulse이지 독립적인 ramp 검증이 아니다. [S12]

### 4.3 습도 챔버의 측정 실패

Praya 등(2026)은 재사용 오븐으로 만든 hygrothermal chamber에서 제품 질량을 모니터링하고 습도 변화를 시험했다.

- 세 가지 조건에서 보고한 습도 \(t_{90}\) 값은 약 600초, 100초, 305초였다.
- 저자들은 가습기 기동, 수증기 이동, 센서 응답이 함께 포함된 값으로 다루며 이 세 부분을 하나의 순수한 혼합체적 시간상수로 분리하지 못했다.
- RH 측정 불확실성은 조건에 따라 약 2.5–3.2%RH로 보고됐다.
- Moabi 시료의 수분함량 비교는 9개 기준 측정점에서 RMSE 약 1.38 percentage points, bias 약 +1.18 percentage points로 보고됐다.
- 이 오차는 상대 오차 1.38%가 아니라 수분함량의 percentage-point 차이로 해석해야 한다.
- 장치는 재순환 건조기와 동일하지 않고, 복귀 공기 센서가 없으며, 능동적인 제습 방향과 ramp 검증이 부족하다. [S13]

이 결과는 습도 setpoint를 바꾸고 제품 질량을 측정했다고 해서, 센서 지연·가습기 지연·공간 혼합 지연이 자동으로 분리되는 것은 아니라는 반례다.

### 4.4 목재 세포벽 수분 확산계수의 비전이성

Thybring, Glass, Zelinka(2019)는 목재 세포벽의 수증기 흡착 동역학을 검토하면서 단순 Fick 확산 모델의 한계를 정리했다.

Fick 확산을 가정하면:

\[
\frac{\partial X}{\partial t}
=
D_c\nabla^2X
\]

- \(X\): 수분함량, kg-water/kg-dry-solid
- \(D_c\): 유효 확산계수, m²/s

문헌에 등장하는 \(D_c\)는 시험체의 두께, 재료의 구조, RH, 온도, 시험 종료 기준에 따라 크게 달라진다.

- 목재 유래 고분자 박막에서 보고된 \(D_c\) 범위는 대략 \(10^{-13}\)–\(10^{-11}\) m²/s이다.
- 목재 세포벽의 동역학에서 추정한 값은 수분 상태에 따라 \(10^{-14}\) m²/s대에서 \(10^{-15}\) m²/s대로 내려가는 결과도 보고됐다.
- 세포벽 두께 10 μm에 \(D_c=10^{-12}\) m²/s를 넣은 단순 모델은 약 2분에 평형에 도달할 것으로 예측하고, \(10^{-13}\) m²/s를 넣으면 약 40분을 예측한다.
- 하지만 54%RH보다 높은 조건의 실험에서는 1시간 뒤에도 평형 변화량의 일부만 도달하는 등 단순 Fick 예측과 다른 결과가 보고됐다. [S6]

이 수치는 목재 세포벽과 특정 시험 조건의 결과다. 프로젝트의 석고·식품·다른 다공성 제품에 그대로 적용할 수 없다. 현재 프로젝트 제품에 대한 검증된 \(D_{\mathrm{eff}}\)는 not found다.

### 4.5 PEK 모델에 대한 직접적인 반증

Thybring, Boardman, Glass, Zelinka(2019)는 cellulosic materials에서 parallel exponential kinetics(PEK) 모델이 수분 흡착 동역학을 적절히 특성화하지 못한다고 보고했다.

이 비판의 핵심은 다음과 같다.

- 실험의 종료 기준과 질량 안정성 기준에 따라 적합된 시간상수가 달라질 수 있다.
- 두 개의 지수함수로 데이터를 맞출 수 있다고 해서 두 개의 독립적인 물리 저장소가 존재한다고 볼 수 없다.
- 적합 시간상수를 재료 고유의 물리 계수로 해석하는 것은 위험하다. [S7]

따라서 두 개의 지수함수는 센서 응답을 근사하는 도구로 사용할 수 있지만, 제품 수분 이동의 물리적 메커니즘을 입증하는 증거로 취급해서는 안 된다.

### 4.6 흡·탈습 이력과 반대 결론이 성립하는 조건

Zhang 등(2016)은 목재의 흡착·탈착 등온선과 온도 의존성을 측정하고, 그 결과를 hygrothermal 모델에 적용했다.

- 동일한 RH에서도 이전에 어떤 습도 상태를 거쳤는지에 따라 수분 상태가 달라질 수 있다.
- 온도 의존성까지 무시하면 온도와 습도가 동시에 변하는 조건에서 오차가 커질 수 있다.
- 그러나 저자들은 문헌의 다른 결과와 함께 장기 평균 거동에서는 평균 등온선을 이용한 단순화가 가능할 수 있다는 반대 관점도 다룬다. [S8, S9]

즉, 흡·탈습 이력 모델은 모든 재료와 모든 시간 규모에서 반드시 필요하다고 단정할 수 없다. 짧은 과도 응답, 큰 RH 변화, 온도 변화, 강한 흡습 재료에서는 이력 상태가 중요할 가능성이 높다. 장기 평균 또는 약한 흡습 재료에서는 단순 모델이 충분할 수도 있다. 이 구분을 제품별 시험으로 판단해야 한다.

### 4.7 화학적 수분 흡수는 가역적 건조와 다르다

Dubina, Wadsö, Plank(2011)는 시멘트 구성 성분의 수증기 흡착을 수분 흡착 저울로 조사했다.

- CaO는 10%RH 미만의 낮은 RH에서도 수분을 흡수하고 화학적으로 결합한다.
- orthorhombic C3A는 약 55%RH부터 유의미한 수분 흡착을 보인다.
- C3S와 C2S는 약 74%RH부터 수분 흡착이 시작되며 양은 상대적으로 작다.
- CaO 시료는 약 11시간 동안 CaO 질량 대비 0.14 mg/mg의 수분을 흡수한 사례가 보고됐다.
- 물리 흡착은 RH 감소나 온도 상승으로 되돌릴 수 있지만 화학적으로 결합한 물은 짧은 시간의 저습도 노출로 제거되지 않는다. [S14]

이 결과는 시멘트 분말에만 적용된다. 모든 제품이 화학적 수분 흡수를 한다는 뜻은 아니다. 그러나 반응성 표면을 포함하는 공정에서는 제품 질량 증가를 단순한 가역 흡착으로 모델링하면 안 된다는 반례다.

### 4.8 재순환·배관·RTD의 숫자

| 연구 | 조건·수치 | 무엇을 의미하는가 | 프로젝트 전이 제한 |
|---|---|---|---|
| Leisner et al. (2026) | 재순환율 96.7%, 약 27회/h, 명목 공기 시간상수 약 130초 | 높은 재순환에서 추적자 농도가 누적되어 공기 연령 계산이 실패할 수 있음 | 건조기가 아니라 clean/dry room. CO₂는 수증기와 다른 제거 특성을 가짐. [S5] |
| Leisner et al. (2026) | 측정점별 공기 연령 약 153±8초와 210±8초 | 위치·측정·유동 차이로 하나의 시간상수만으로 표현하기 어려움 | 건조기 복귀 습도 지연의 계수로 전이 불가. [S5] |
| Zhang et al. (2023) | 습지의 36개 RTD 자료 | tanks-in-series 모델이 일부 경우에만 적합 | 액체 습지 데이터이므로 공기 계수로 사용 불가. [S4] |
| Petersen et al. (2018) | Re \(10^4, 5\times10^4, 2\times10^5\), 엘보 간격 0–100D | 가까운 엘보의 압력손실은 단일 엘보의 합으로 계산할 수 없음 | CFD 연구의 유동 범위와 프로젝트의 10 g/s 조건이 다름. [S17] |

### 4.9 프로젝트에 전이할 수 없는 수치

다음은 not found다.

- 프로젝트 배관의 실제 공기 체적 \(V\), 현장 온도·압력에서의 건공기 밀도, 각 분기 유량이 없으므로 10 g/s 조건의 실제 \(V/Q\) 시간상수는 not found.
- 임의의 3차원 배관망과 가까운 엘보에 대한 실험 기반 RTD 계수는 not found.
- 프로젝트 제품의 수분전달계수 \(k_g\), 제품별 유효확산계수 \(D_{\mathrm{eff}}\), 흡·탈착 이력 계수는 not found.
- 제품·배관·단열재의 수분 저장량과 응축량은 not found.
- 이 응용 분야에 공통 적용할 수 있는 phase-lag 또는 mass-balance 합격 허용오차는 not found.

---

## 5. (d) 공개 step/ramp 실험 자료와 접근 조건

### 5.1 완전한 공개 데이터셋은 찾지 못했다

요구한 데이터셋의 완전한 조건은 다음과 같다.

1. 재순환 건조 루프
2. 입구 습도 step과 ramp를 명시적으로 제어
3. 입구와 복귀 공기의 동기화된 온도·습도 측정
4. 제품 질량의 연속 측정
5. 건공기 질량유량과 재순환 비율
6. 응축수 또는 제습기 제거 수분
7. 원시 시간 시계열과 센서 교정 정보
8. 재사용·재현이 가능한 접근 조건 또는 라이선스

이 조건을 모두 만족하는 공개 데이터셋은 not found다. 다음은 각 구성요소를 부분적으로 검증할 수 있는 자료다.

### 5.2 가장 가까운 공개 자료

| 자료 | step | ramp/oscillation | 제품 질량·수분 | 입·출구/복귀 공기 | 접근·라이선스 | 핵심 한계 |
|---|---|---|---|---|---|---|
| Schugmann & Foerst (2022), thin-film dryer | 있음: 0→30%RH 및 되돌림 | 독립적인 습도 ramp는 not found | 연속 질량 계측 | 시료 전후 공기 습도 측정점 | 논문·보충자료 접근 가능, CC BY 4.0; 추가 원시 데이터는 저자 요청 | 단일 통과형, 재순환 루프 아님 |
| Dubina et al. (2011), cement sorption balance | 있음: step 및 down 프로그램 | 있음: RH ramp | 시료 질량 변화 | 공기 복귀 센서 없음 | 논문·박사학위 자료 PDF 확인 가능; 별도 원시 CSV와 재사용 라이선스는 not found | 분말 시멘트의 물리·화학적 흡착이며 공기 루프가 아님 |
| Talukdar et al. (2007), TMT porous-material benchmark | 있음: 반복적인 공기 습도 step | ramp는 not found | 재료 내 수분 축적량·평균 수분함량 | 재료 표면과 내부의 온습도; 복귀 공기 센서는 not found | 출판 논문 접근은 유료/기관 구독; 독립 raw-data 라이선스 not found | 셀룰로오스 단열재·스프루스 합판의 1-D 재료 시험 |
| Rafidiarison et al. (2015), double climate chamber | 단계별 조건 | oscillatory 경계 조건 있음; 선형 ramp는 not found | 재료 수분함량 프로파일을 여러 방법으로 평가 | 두 기후실의 주변 공기 및 벽체 내부 센서 | 논문은 데이터셋을 공개한다고 기술; 독립 raw 파일 URL·라이선스는 not found | 건축 벽체의 1-D 열·수분 전달, 건조 루프가 아님 |
| Fathieh (2016), energy-wheel thesis | 있음: RH step 상승·하강 | 주기 시험 있음; 제품 건조 ramp는 not found | 실리카겔 흡착층의 응답; 일반 제품 질량은 없음 | 장치의 습도 측정 | 학위논문 PDF 공개, 저작권은 저자에게 있음; CC 라이선스 not found | 흡착층과 센서의 응답이지 제품 건조가 아님 |
| Krishnan (2021), fixed-bed regenerator thesis | 있음: RH와 온도 step | 복합 과도 시험 | 제품 질량 없음 | 공급·출구 습도 및 온도 측정 | 학위논문 PDF 공개, CC 라이선스 not found | 센서 비등온 과도 오차를 보는 HVAC 시험 |
| Leisner et al. (2026), clean/dry room | CO₂ tracer step | humidity ramp는 not found | 제품 질량 없음 | 재순환 공기의 tracer 센서 | MDPI 논문 CC BY 4.0; raw data는 저자 요청 | 수증기 대신 CO₂를 사용하므로 수분 부하 검증 자료가 아님 |
| Praya et al. (2026), hygrothermal chamber | 있음: 습도 setpoint 변화 | ramp는 not found | 연속 시료 질량과 기준 수분함량 | 챔버 내부 습도 센서; 복귀 공기 센서 없음 | MDPI 논문 CC BY 4.0; raw time-series CSV는 not found; 장치 소스코드는 GitHub 공개 | 가습기·센서·챔버 응답이 섞이고 재순환 복귀 측정이 없음 |

### 5.3 자료별로 얻을 수 있는 것과 얻을 수 없는 것

#### A. Schugmann & Foerst (2022)

이 연구는 이 조사에서 가장 직접적인 제품 질량·공기 습도 step 자료다.

- 시료 전후에 공기 습도 측정점을 둔다.
- 시료 질량을 온라인으로 측정한다.
- 공급 습도를 0%RH에서 30%RH로 변경하고 다시 낮추는 시험을 수행한다.
- 습도 변경에 따라 건조율이 달라지는 시간 규모를 관찰한다.
- 시료 주변 유동에 의한 질량 측정 편향을 보정한다.

하지만 이 장치는 단일 통과형 얇은 막 건조기다. 복귀 공기가 공급으로 돌아오는 재순환 네트워크의 시험이 아니다. 습도 ramp 데이터도 확인하지 못했다. 논문과 보충자료는 접근 가능하지만 독립적인 raw CSV 데이터셋은 not found다. [S12]

#### B. Dubina et al. (2011)

이 연구는 수증기 RH ramp와 step/down 프로그램에서 시료 질량을 측정했다.

- 20°C와 40°C에서 시멘트 구성 성분을 시험했다.
- CaO, C3A, C3S, C2S, 황산칼슘 등 재료별 흡착 개시 RH가 달랐다.
- CaO는 물리적 흡착뿐 아니라 화학적 결합도 보였다.
- 수분 흡착 저울로 시료 질량 변화량을 측정했다.

이 자료는 재료 수분 흡수의 ramp 시험에는 유용하지만, 공기 입구·출구·복귀 센서나 건조기 유량을 측정한 것은 아니다. 제품별 물성 시험의 참고 자료로만 사용해야 한다. [S14]

#### C. Talukdar et al. (2007)

Part I은 transient moisture transfer facility와 재료 물성을 기술하고, Part II는 셀룰로오스 단열재와 스프루스 합판의 반복적인 공기 습도 step에 따른 온도·상대습도·수분 축적 분포를 제공한다.

이 자료는 다공성 제품 내부의 수분 전달 모델을 검증하는 데 유용하지만, 복귀 공기 센서와 재순환 공기 네트워크를 검증하지 않는다. 공개된 출판 논문은 있지만, 별도의 원시 CSV 파일과 재사용 라이선스는 not found다. [S15]

#### D. Rafidiarison et al. (2015)

두 개의 기후실 사이에 벽체를 설치해, 단순한 경계조건부터 중간 계절을 모사하는 oscillatory 조건까지 시험했다.

- 주변 공기 상태와 벽체 내부 온습도 프로파일을 측정했다.
- 재료 내부 수분함량 프로파일을 여러 방법으로 평가했다.
- 벽체 두께에 따른 온도·수증기압의 위상 지연과 진폭 감쇠를 관찰했다.
- 흡착에 따른 열 방출도 온도 프로파일에서 관찰했다.

이 자료는 제품의 수분 저장과 phase lag를 검증하는 부분 자료다. 그러나 벽체 내부 센서는 건조 루프의 복귀 공기 센서가 아니다. 논문은 실험 데이터셋을 제공한다고 명시하지만, 별도 raw time-series 다운로드 주소와 라이선스는 not found다. [S16]

#### E. Leisner et al. (2026)

이 연구는 고재순환 환경에서 공기 연령을 tracer로 측정하는 것이 실패할 수 있음을 보여준다. 복귀 공기의 재순환으로 CO₂가 누적되고, 제습 시스템은 수증기를 제거하지만 CO₂는 같은 방식으로 제거하지 않기 때문이다.

이 자료는 재순환 루프의 공기 이동을 생각할 때 유용하지만, 수증기 step/ramp와 제품 질량이 없으므로 건조 모델의 독립 검증 자료로는 부족하다. [S5]

#### F. Praya et al. (2026)

이 연구는 제품 질량과 챔버 습도 step을 함께 측정했다. 그러나 단일 챔버 센서, 가습기, 공기 이동, 센서 응답이 결합되어 있으며, 복귀 공기 센서가 없다. 원시 시계열 CSV도 별도 공개 저장소에서 찾지 못했다. 소스코드는 공개되어 있으나 소스코드 공개가 원시 측정 데이터 공개를 의미하지는 않는다. [S13]

### 5.4 공개 자료의 최종 판정

- 제품 질량 + 입·출구 습도 + step: **부분적으로 있음** (Schugmann & Foerst, 2022)
- 제품 질량 + RH ramp: **부분적으로 있음** (Dubina et al., 2011, 재료 흡착 저울)
- 다공성 제품 내부 수분 + 반복 step: **있음** (Talukdar et al., 2007)
- 다공성 벽체의 진폭 감쇠·위상 지연 + oscillatory 경계조건: **있음** (Rafidiarison et al., 2015)
- 재순환 공기 + return tracer: **있음** (Leisner et al., 2026, 단 CO₂)
- 재순환 건조기 + 입구 습도 step/ramp + 제품 질량 + 복귀 습도 + 유량 + 응축수의 동기화된 원시 공개 자료: **not found**

따라서 현 단계에서 공개 데이터만으로 완전한 재순환 건조 루프의 phase lag와 mass-balance closure를 독립 재현했다고 주장하면 안 된다.

---

## 6. (e) 재현 가능한 반증 비교: phase lag와 mass-balance closure

### 6.1 비교 목적

시험은 제안 모델을 통과시키기 위한 데모가 아니라, **제안 모델이 틀릴 수 있는 입력 프로파일을 미리 정하고 실패하면 탈락시키는 시험**이어야 한다.

비교 대상은 다음 두 모델로 고정한다.

**B0 — 단순 기준 모델**

- 하나의 완전혼합 체적
- 하나의 고정 plug-flow 지연
- 제품 증발은 현재 제품 상태에 따른 준정상 함수
- 센서 응답은 별도 교정값으로 보정
- 벽면 흡착·탈착과 제품 흡·탈습 이력은 명시적으로 모델링하지 않음

**M1 — 제안 모델**

- 배관·체적을 여러 노드로 나눈 수분 질량수지
- 측정된 RTD 또는 검증된 체류시간 분포
- 재순환 혼합과 복귀 수분 부하
- 제품 수분 상태와 표면 전달
- 필요한 경우 벽면·흡착층 저장 상태
- 별도로 교정한 센서 응답 모델

두 모델은 같은 입구 입력, 같은 초기 조건, 같은 측정 불확실성, 같은 유량을 사용해야 한다. M1의 추가 상태가 실제 holdout 성능을 개선하지 못하면 복잡도를 추가할 근거가 없다.

### 6.2 시험 장치와 기록 형식

최소한 다음 위치에서 온습도를 측정한다.

1. 신선 공기 또는 가습기 직후
2. 재순환 혼합기 직후
3. 건조기 입구
4. 건조기 출구
5. 복귀 공기 혼합 전
6. 제습기·응축기 전후(설치된 경우)

동시에 기록할 항목:

- 각 지점의 원시 RH, 온도, 압력
- 환산 습도비 \(W\)
- 분기별 건공기 질량유량
- 재순환 비율
- 제품 질량과 제품 온도
- 제품 건조 고형분 질량
- 응축수 질량
- 가습기·제습기·팬·밸브 명령
- 센서별 calibration, step response, timestamp

센서의 온도 교차 민감도는 별도 등온·비등온 교정에서 확인한다. Krishnan(2021)의 비등온 측정 반례 때문에, 온도와 습도가 동시에 변하는 시험에서 습도 센서가 정상이라고 가정해서는 안 된다. [S11]

### 6.3 식별 단계와 holdout 분리

모든 계수를 한 번의 제품 건조 step에서 동시에 추정하지 않는다. 다음 세 시험을 분리한다.

| 단계 | 제품 | 입력 | 식별 목적 |
|---|---|---|---|
| C1 | 제품 없음 | 공기 추적자 또는 습도 step | 배관·체적의 공기 RTD와 혼합 |
| C2 | 제품 없음 | RH와 온도를 각각, 이후 동시에 step | 센서·가습기·제습기 동특성 |
| C3 | 제품 있음 | 제품 초기 수분을 고정하고 습도 step | 제품 수분 저장과 증발 응답 |

C1에서 사용한 비흡착 추적자는 공기 이동을 보는 용도다. 수증기와 제습기·흡착층에서 다르게 거동하는 추적자를 수분 전달 계수로 사용하지 않는다. Leisner et al.(2026)의 CO₂ 재순환 실패 사례가 이 구분을 뒷받침한다. [S5]

### 6.4 학습 입력

훈련 입력은 하나의 상승 계단으로 고정한다.

\[
W_{in}(t)=
\begin{cases}
W_0, & t<t_s\\
W_0+\Delta W, & t_s\le t<t_e\\
W_0, & t\ge t_e
\end{cases}
\]

- \(W_0\): 초기 습도비, kg/kg-dry-air
- \(\Delta W\): 입력 변화량, kg/kg-dry-air
- \(t_s\): step 시작, s
- \(t_e\): step 종료, s

실험에서는 RH를 명령하더라도, 실제 모델 입력은 온도·압력과 함께 환산한 습도비로 저장한다. 공급 장치의 실제 응답을 측정하고, 명령값을 실제 입구 습도비로 대체하지 않는다.

B0와 M1은 훈련 데이터에서만 계수를 추정하고 이후 고정한다. 제품의 초기 수분, 건조 고형분, 센서 보정값, 유량은 두 모델에서 동일하게 사용한다.

### 6.5 holdout 입력: 훈련에서 보지 않은 ramp

훈련은 상승 step으로만 수행하고, holdout에는 다음 삼각형 ramp를 사용한다.

\[
W_{in}(t)=
\begin{cases}
W_0+\Delta W(t-t_0)/T_r,
& t_0\le t<t_0+T_r\\
W_0+\Delta W\left[1-\frac{t-(t_0+T_r)}{T_r}\right],
& t_0+T_r\le t<t_0+2T_r
\end{cases}
\]

- \(T_r\): ramp 한 방향의 지속시간, s
- 상승·하강은 같은 \(\Delta W\)를 사용
- 훈련에 사용한 step 크기와 같은 범위에서 ramp를 만들되, ramp의 시간 패턴은 훈련 데이터에 포함하지 않는다.

추가 holdout으로 다음을 권장한다.

- 상승 step으로 학습한 뒤 하강 step으로 예측
- 같은 ramp에서 제품 초기 수분을 바꿔 예측
- 같은 입력에서 유량을 바꿔 예측(현재 10 g/s만 검증할 경우에는 별도 확장 시험으로 구분)
- 온도와 습도를 동시에 변화시켜 센서 교차 민감도와 제품 열·수분 결합을 확인

holdout 자료를 본 뒤 시간상수나 질량전달계수를 다시 맞추면 그 자료는 더 이상 holdout이 아니다. 시간 순서에 따른 독립 검증 원칙은 Tashman(2000)을 따른다. [S18]

### 6.6 phase lag 지표

계단 입력의 50% 도달 시간을 사용하면:

\[
\tau_{50}
=
t_{50,return}
-
t_{50,in}
\]

여기서 \(t_{50,in}\)은 실제 입구 습도비가 step 변화량의 50%에 도달한 시각, \(t_{50,return}\)은 복귀 습도비가 같은 변화량의 50%에 도달한 시각이다.

예측 phase lag 오차:

\[
e_{\tau}
=
\widehat{\tau}_{50}
-
\tau_{50,\mathrm{measured}}
\]

ramp 입력은 단순한 step \(t_{50}\) 대신 입구·복귀 습도비의 변화율 간 cross-correlation으로 지연을 구할 수 있다.

\[
\tau_{cc}
=
\arg\max_\tau
\operatorname{corr}
\left(
\frac{dW_{in}}{dt},
\frac{dW_{return}(t+\tau)}{dt}
\right)
\]

주파수 영역으로 표현하면:

\[
\phi(\omega)=
\arg\left[
\frac{Y_{return}(\omega)}
{Y_{in}(\omega)}
\right]
\]

\[
\tau_\phi=-\frac{\phi(\omega)}{\omega}
\]

- \(\phi\): 위상차, rad
- \(\omega\): 각주파수, rad/s
- \(\tau_\phi\): 등가 위상 지연, s

비선형·이력 의존 시스템에서는 phase lag가 입력 주파수와 상승·하강 방향에 따라 달라질 수 있다. 따라서 하나의 phase lag 값만으로 전체 동역학이 검증됐다고 주장하지 않는다.

### 6.7 mass-balance closure 지표

앞의 건조기 제어체적 수지를 사용한다.

\[
r_{MB}
=
M_{p,loss}
-
\left[
\Delta M_{v,air}
+
\int
\dot m_{da}(W_{out}-W_{in})dt
+
M_{cond}
+
M_{wall}
\right]
\]

정규화 잔차는 제품 수분 손실량이 측정 불확실성보다 충분히 클 때:

\[
\epsilon_{MB}
=
\frac{|r_{MB}|}{M_{p,loss}}
\]

로 계산한다.

제품 수분 손실량이 질량 측정 불확실성의 5배보다 작다면, 분모가 너무 작아 정규화 비율이 불안정해진다. 이때는 정규화 값을 합격 판정에 쓰지 말고 절대 잔차 \(r_{MB}\)와 그 불확실성을 보고한다. 5배는 이 시험 프로토콜의 보고 규칙 제안이며, 보편 표준 합격선이 아니다.

벽면 수분 저장량을 측정하지 않았다면 \(M_{wall}=0\)으로 조용히 두지 않는다. 별도 blank 시험을 하거나, 해당 항을 미측정으로 표시하고 mass-balance 결과를 완전한 폐쇄로 주장하지 않는다.

### 6.8 재현 절차

다음 절차를 그대로 실행할 수 있도록 입력과 모델 버전을 보존한다.

1. C1에서 빈 루프의 공기 이동 RTD를 측정한다.
2. C2에서 센서와 가습기·제습기의 step response를 별도로 측정한다.
3. C3에서 제품을 넣고 상승 step으로 제품 수분 전달 계수를 추정한다.
4. B0와 M1의 모든 계수를 잠근다.
5. 상승·하강이 포함된 triangular ramp를 holdout 입력으로 실행한다.
6. 두 모델의 복귀 습도비와 제품 수분함량을 같은 시각에 비교한다.
7. \(\tau_{50}\), \(\tau_{cc}\), \(\epsilon_{MB}\), 제품 수분 예측 오차를 계산한다.
8. 측정 불확실성을 전파하고 예측 오차가 불확실성보다 큰지 판단한다.
9. holdout에서 계수를 다시 맞추지 않는다.
10. 원시 데이터, 보정 데이터, 입력 명령, 모델 버전, 초기 상태, 결과 파일을 함께 보존한다.

### 6.9 어떤 결과가 제안 모델을 무효화하는가

다음 중 하나라도 나타나면 M1을 검증된 방법으로 인정하지 않는다.

**실패 A — phase lag 실패**

- holdout ramp에서 예측한 복귀 습도 지연이 측정값과 결합 불확실성 범위를 벗어난다.
- 상승과 하강에서 잔차 방향이 체계적으로 다르다.
- 유량이나 제품 초기 수분을 바꾸면 같은 계수가 더 이상 작동하지 않는다.

**실패 B — 질량수지 실패**

- 제품 수분 손실량과 공기 수증기 증가량의 차이가 측정 불확실성으로 설명되지 않는다.
- 응축수 또는 벽면 저장을 넣지 않으면 수지가 닫히지 않으며, 그 저장량을 독립적으로 측정할 수 없다.
- 복귀 습도는 잘 맞지만 제품 질량을 맞추지 못한다.

**실패 C — 기준 모델보다 개선되지 않음**

- M1이 B0보다 phase-lag 또는 mass-balance 지표에서 유의미하게 개선되지 않는다.
- 개선 폭이 측정 불확실성보다 작다.
- M1의 추가 매개변수를 늘려도 holdout 성능이 개선되지 않는다.

**실패 D — 미래 정보 누수**

- 실제 미래 입구 습도를 사용하면 맞지만, 결정 시점에 알려진 입력이나 예측 구간에서는 실패한다.
- holdout 프로파일을 보고 시간상수나 흡착계수를 다시 조정해야만 맞는다.

**실패 E — 물리적 원인 혼동**

- 센서의 온도 교차 민감도를 제품 흡착으로 설명한다.
- 공기 체류시간 지연을 벽면 저장으로 보정한다.
- 벽면 수분 흡착을 제품 수분 손실로 계상한다.
- CO₂ 추적자 지연을 수증기 지연으로 간주한다.

이 중 하나라도 발생하면 "시간변화 입구 습도 전파가 검증됐다"는 주장을 철회하거나 검증 범위를 축소해야 한다.

### 6.10 합격 허용오차는 어디에서 가져오는가

현재 공개 자료에서 임의의 산업용 재순환 건조 루프에 공통 적용할 phase-lag 허용오차와 mass-balance 허용오차는 not found다.

따라서 다음 순서로 정한다.

1. 제품 잔류 수분 허용오차와 운전 목적을 기준으로 필요한 예측 정확도를 정한다.
2. 습도·온도·유량·제품 질량·응축수 측정의 표준불확실성을 계산한다.
3. phase-lag 차이의 결합 불확실성을 계산한다.
4. mass-balance 잔차의 불확실성을 전파한다.
5. B0와 M1의 차이가 측정 불확실성보다 큰지 사전에 정한 기준으로 판단한다.

불확실성 계산은 JCGM 100:2008, Guide to the Expression of Uncertainty in Measurement를 기준으로 한다. [S19]

**중요한 구분:** 측정 불확실성 안에서 두 모델이 비슷하다면, M1이 더 복잡하다는 이유만으로 M1이 더 정확하다고 판단하지 않는다. 단순 모델이 목적 정확도를 충족하면 복잡한 모델을 추가할 실증 근거가 부족하다.

---

## 7. 프로젝트에 대한 최종 반대 판정

### 7.1 현재 구현에 대한 판정

현재 common physics engine은 다음 범위에서만 제한적으로 주장하는 것이 안전하다.

- 고정 총 유량 10 g/s의 straight pipe, single circular elbow, planar continuous piping에 대한 계산
- 선언된 두 경계에서 공급 습도 시나리오를 바꿨을 때 온도·수분 결과를 비교하는 기능
- 제품 수분 확산, 증발, 잠열을 포함한 현재 구현 범위의 시뮬레이션

반면 다음 항목은 아직 독립 실험 정확도를 인정할 근거가 부족하다.

- 시간변화 입구 습도를 임의의 재순환 루프에 전파
- 복귀 공기의 수분 부하와 벽면·제품 저장량을 동시에 식별
- arbitrary 3-D pipe network의 RTD
- closely spaced elbows의 혼합·압력손실 상호작용
- variable fluid properties와 time-varying supply
- arbitrary surface topology의 흡착·반응열과 공급 공기 결합

프로젝트 브리프에서 독립 실험 정확도 승인 건수가 아직 없고, 불확실성·실측 피드백 항목이 약한 점은 이 문헌 반증과 일치한다. 이것은 현재 기능이 모두 틀렸다는 뜻이 아니라, 현재의 자체 비교·정적 데이터 검증을 독립적인 동적 검증으로 부르면 안 된다는 뜻이다.

### 7.2 최소한 통과해야 할 세 가지 관문

| 관문 | 통과 조건 | 실패 시 판정 |
|---|---|---|
| 공기 RTD | 빈 루프의 step 또는 tracer 시험에서 측정된 복귀 응답을 예측 | 단일 혼합체적 또는 plug-flow 지연의 적용 범위 축소. Fathieh et al. (2016)의 1차 응답 모델은 특정 실리카겔 휠 조건에서만 근거가 있음: https://doi.org/10.1016/j.ijheatmasstransfer.2016.07.046 |
| 제품 수분 동역학 | 제품 질량과 입·출구 수분수지가 holdout step/ramp에서 닫힘 | 제품 수분 모델의 계수·구조 미검증 |
| 독립 holdout | 학습에 사용하지 않은 ramp·하강 step·초기 수분 조건에서 phase lag와 mass balance가 불확실성 범위 내 | 시간변화 습도 전파의 일반화 주장 철회 |

---

## 8. 이번 관점이 바꾸는 권고

| 권고 | 이 프로젝트에서 바뀌는 점 | 근거 |
|---|---|---|
| RH 대신 습도비를 상태변수로 사용 | 10 g/s의 기준을 건공기 질량유량으로 명시하고, 온도 변화와 습도 변화를 분리 | [S1, S2] |
| 하나의 지연시간을 고정하지 않음 | 혼합체적·배관 RTD·센서 응답을 별도로 식별 | [S3, S4, S10, S11] |
| 복귀 공기 수분 부하를 명시 | 재순환 혼합식과 제품 증발·벽면 흡착·응축 항을 포함 | [S5, S6, S10] |
| 제품별 동역학 검증 | 정적 sorption table만으로 \(D_{\mathrm{eff}}\), \(k_g\), 흡·탈착 시간상수를 정하지 않음 | [S6, S7, S8, S9, S14] |
| step만으로 검증하지 않음 | 상승 step 학습, 하강 step과 triangular ramp holdout | [S12, S15, S16, S18] |
| 센서 응답을 별도로 교정 | 비등온 습도 step에서 센서 과도 오차를 제품 흡착으로 해석하지 않음 | [S10, S11, S13] |
| mass-balance closure를 독립 합격 기준으로 둠 | 모델 내부 수지와 실험 제품 질량·공기 수분량의 수지를 구분 | [S6, S12, S13, S19] |
| 3차원 배관·가까운 엘보는 별도 검증 | single elbow 계수를 조합해 임의 배관망으로 확장하지 않음 | [S17] |
| 공개 데이터 공백을 자체 실험으로 채움 | 입구 습도·복귀 습도·제품 질량·유량·응축수 동기화 데이터 수집 | [S5, S12, S13, S14, S15, S16] |

---

## 9. 참고문헌과 접근 주소

아래 문헌은 이번 반대 증거 조사에서 새로 확인한 자료를 우선했다. DOI 주소는 출판물 식별자이며, 원문 접근 권한이나 원시 데이터 재사용 권한과 동일하지 않다.

### 표준·측정

**[S1]** ASHRAE, 2025. *ANSI/ASHRAE Standard 41.6-2025 — Standard Methods for Humidity Measurement*. ASHRAE 공식 표준 제목·목적·범위 페이지.  
https://www.ashrae.org/technical-resources/standards-and-guidelines/titles-purposes-and-scopes

**[S2]** ASHRAE, 2025. *ASHRAE Handbook—Fundamentals*, Chapter 1, Psychrometrics.  
https://www.ashrae.org/technical-resources/ashrae-handbook

**[S19]** Joint Committee for Guides in Metrology (JCGM), 2008. *JCGM 100:2008 — Evaluation of measurement data: Guide to the expression of uncertainty in measurement*.  
https://www.bipm.org/en/committees/jc/jcgm/publications

### RTD·재순환·유동

**[S3]** Rodrigues, Alírio E., 2021. “Residence time distribution (RTD) revisited.” *Chemical Engineering Science*, 230, 116188.  
https://doi.org/10.1016/j.ces.2020.116188  
PMC 원문: https://pmc.ncbi.nlm.nih.gov/articles/PMC7532993/

**[S4]** Zhang, Bochao; Cui, Yuanlai; Luo, Junzhe; Wang, Jiaer; Liao, Bin; Tang, Chi, 2023. “Evaluation and improvement of residence time distribution analysis methods.” *Journal of Hydrology*, 624, 129531.  
https://doi.org/10.1016/j.jhydrol.2023.129531

**[S5]** Leisner, Simon; Zhou, Xinyue; Li, Ziyue; Kissling, Marc; Auerswald, Sven, 2026. “Ventilation Effectiveness Measurements in Clean and Dry Rooms Based on Tracer Gas Techniques.” *Applied Sciences*, 16(13), 6732.  
https://doi.org/10.3390/app16136732  
https://www.mdpi.com/2076-3417/16/13/6732

**[S17]** Petersen, Blake T.; Gorman, John M.; Sparrow, Eph M., 2018. “Pressure losses for turbulent flow through bends in series.” *International Journal of Fluid Mechanics Research*, 45(2), 105–128.  
https://doi.org/10.1615/InterJFluidMechRes.2018019615

### 제품 흡착·탈착·다공성 재료

**[S6]** Thybring, Emil Engelund; Glass, Samuel V.; Zelinka, Samuel L., 2019. “Kinetics of Water Vapor Sorption in Wood Cell Walls: State of the Art and Research Needs.” *Forests*, 10(8), 704.  
https://doi.org/10.3390/f10080704  
https://www.mdpi.com/1999-4907/10/8/704

**[S7]** Thybring, Emil Engelund; Boardman, Charles R.; Glass, Samuel V.; Zelinka, Samuel L., 2019. “The parallel exponential kinetics model is unfit to characterize moisture sorption kinetics in cellulosic materials.” *Cellulose*, 26, 723–735.  
https://doi.org/10.1007/s10570-018-2134-3

**[S8]** Zhang, Xiaobo; Zillig, Wolfgang; Künzel, Hartwig M.; Mitterer, Christoph; Zhang, Xu, 2016. “Combined effects of sorption hysteresis and its temperature dependency on wood materials and building enclosures. Part I: Measurements and implications to hygrothermal analysis.” *Building and Environment*, 106, 143–154.  
https://doi.org/10.1016/j.buildenv.2016.06.017

**[S9]** Zhang, Xiaobo; Zillig, Wolfgang; Künzel, Hartwig M.; Mitterer, Christoph; Zhang, Xu, 2016. “Combined effects of sorption hysteresis and its temperature dependency on wood materials and building enclosures. Part II: Modeling and comparison with experimental results.” *Building and Environment*, 106, 155–165.  
https://doi.org/10.1016/j.buildenv.2016.06.026

**[S14]** Dubina, E.; Wadsö, Lars; Plank, J., 2011. “A sorption balance study of water vapour sorption on anhydrous cement minerals and cement constituents.” *Cement and Concrete Research*, 41(11), 1196–1204.  
https://doi.org/10.1016/j.cemconres.2011.07.009  
공개 PDF: https://nanocem.org/wp-content/uploads/2022/03/CP_7_Thesis_Elina_Dubina.pdf

### 센서·건조기·시험 장치

**[S10]** Fathieh, Farhad, 2016. *A Novel Transient Testing Method for Heat/Energy Wheel Components*. PhD thesis, University of Saskatchewan.  
https://harvest.usask.ca/handle/10388/7381  
PDF: https://harvest.usask.ca/server/api/core/bitstreams/90b771e5-2f82-4a4f-9d7e-2f58129bbd39/content

**[S10b]** Fathieh, Farhad; Rafati Nasr, M.; Sadeh, S.; Besant, R.W.; Evitts, R.W.; Müller, J.; Simonson, C.J., 2016. “Determination of air-to-air energy wheels latent effectiveness using humidity step test data.” *International Journal of Heat and Mass Transfer*, 103, 501–515.  
https://doi.org/10.1016/j.ijheatmasstransfer.2016.07.046

**[S11]** Krishnan, Easwaran Nampoothiry, 2021. *Small-scale testing of fixed-bed regenerators*. PhD thesis, University of Saskatchewan.  
https://harvest.usask.ca/items/ba5025f1-db8c-4420-bc40-4cc0f35996ea

**[S12]** Schugmann, Martin; Foerst, Petra, 2022. “Concept, design, and measurement methodology of a highly dynamic thin film dryer for experimental in situ drying manipulation.” *Review of Scientific Instruments*, 93, 065108.  
https://doi.org/10.1063/5.0083295  
저자 공개 전문: https://www.researchgate.net/publication/361359246_Concept_design_and_measurement_methodology_of_a_highly_dynamic_thin_film_dryer_for_experimental_in_situ_drying_manipulation  
라이선스: 논문 공개본 CC BY 4.0. 원시 측정 데이터는 별도 공개 저장소에서 찾지 못했으며 추가 데이터는 저자에게 요청하는 방식이다.

**[S13]** Praya, Brice; Bigot, Dimitri; Malet-Damour, Bruno; Rivière, Garry, 2026. “Development and Preliminary Validation of a Hygrothermal Chamber with Mass Monitoring Built from a Reused Oven.” *Metrology*, 6(4), 86.  
https://doi.org/10.3390/metrology6040086  
https://www.mdpi.com/2673-8244/6/4/86  
장치 소스코드: https://github.com/bpraya/Hygrothermal_chamber_source_code  
논문은 CC BY 4.0 공개. 별도 raw time-series CSV는 not found.

**[S20]** Ramin, Hadi; Krishnan, Easwaran N.; Annadurai, Gurubalan; Alabi, Wahab O.; Simonson, Carey J., 2021. “Transient sensor errors and their impact on fixed-bed regenerator (FBR) testing standards.” *Science and Technology for the Built Environment*, 27(5), 656–678.  
https://doi.org/10.1080/23744731.2020.1846428  
기관 저장소: https://harvest.usask.ca/items/e654a0ce-86f5-4d17-bfa7-e98af6b0c096

### 공개 벤치마크·시간 순서 검증

**[S15]** Talukdar, Prabal; Olutmayin, Stephen O.; Osanyintola, Olalekan F.; Simonson, Carey J., 2007. “An experimental data set for benchmarking 1-D, transient heat and moisture transfer models of hygroscopic building materials. Part I: Experimental facility and material property data.” *International Journal of Heat and Mass Transfer*, 50(23–24), 4527–4539.  
https://doi.org/10.1016/j.ijheatmasstransfer.2007.03.026

**[S15b]** Talukdar, Prabal; Osanyintola, Olalekan F.; Olutimayin, Stephen O.; Simonson, Carey J., 2007. “An experimental data set for benchmarking 1-D, transient heat and moisture transfer models of hygroscopic building materials. Part II: Experimental, numerical and analytical data.” *International Journal of Heat and Mass Transfer*, 50(25–26), 4915–4926.  
https://doi.org/10.1016/j.ijheatmasstransfer.2007.03.025

**[S16]** Rafidiarison, Helisoa; Rémond, Romain; Mougel, Eric, 2015. “Dataset for validating 1-D heat and mass transfer models within building walls with hygroscopic materials.” *Building and Environment*, 89, 356–368.  
https://doi.org/10.1016/j.buildenv.2015.03.008

**[S18]** Tashman, Leonard J., 2000. “Out-of-sample tests of forecasting accuracy: an analysis and review.” *International Journal of Forecasting*, 16(4), 437–450.  
https://doi.org/10.1016/S0169-2070(00)00065-0

---

## 10. 최종 표: 이 관점이 우리 사례에서 바꾸는 것 → 근거

| 우리 사례에서 바꿀 권고 | 뒷받침하는 출처 |
|---|---|
| RH를 직접 전파하지 말고 건공기 기준 습도비를 보존 상태로 사용한다. 10 g/s가 건공기인지 습공기 전체인지 명시한다. | ASHRAE Standard 41.6-2025; ASHRAE Handbook—Fundamentals 2025, Ch. 1. https://www.ashrae.org/technical-resources/standards-and-guidelines/titles-purposes-and-scopes |
| 단일 \(V/Q\) 지연으로 전체 루프를 대표하지 않는다. 혼합체적·RTD·센서 지연을 분리한다. | Rodrigues (2021), https://doi.org/10.1016/j.ces.2020.116188; Zhang et al. (2023), https://doi.org/10.1016/j.jhydrol.2023.129531 |
| 높은 재순환에서 CO₂ tracer를 수증기 수송의 대리변수로 사용하지 않는다. | Leisner et al. (2026), https://doi.org/10.3390/app16136732 |
| 센서 응답을 독립 교정하고 비등온 습도 step에서 과도 오차를 확인한다. | Fathieh (2016), https://harvest.usask.ca/handle/10388/7381; Krishnan (2021), https://harvest.usask.ca/items/ba5025f1-db8c-4420-bc40-4cc0f35996ea |
| 제품 수분 모델에서 Fick 확산과 PEK 시간상수를 보편 계수로 취급하지 않는다. | Thybring et al. (2019), https://doi.org/10.3390/f10080704; Thybring et al. (2019), https://doi.org/10.1007/s10570-018-2134-3 |
| 제품별 흡·탈습 이력과 온도 의존성을 시험하고, 필요할 때만 이력 상태를 모델에 넣는다. | Zhang et al. (2016) Part I, https://doi.org/10.1016/j.buildenv.2016.06.017; Part II, https://doi.org/10.1016/j.buildenv.2016.06.026 |
| 제품 질량과 입·출구 공기 습도비의 수지를 별도로 계산하고 응축수·벽면 저장량을 숨기지 않는다. | Schugmann & Foerst (2022), https://doi.org/10.1063/5.0083295; Praya et al. (2026), https://doi.org/10.3390/metrology6040086 |
| ramp와 하강 step을 학습에 쓰지 않은 holdout으로 남겨, 한 번의 상승 step에 대한 과적합을 막는다. | Tashman (2000), https://doi.org/10.1016/S0169-2070(00)00065-0; Schugmann & Foerst (2022), https://doi.org/10.1063/5.0083295 |
| 다공성 재료의 step·oscillatory 자료는 제품 재료 모델 검증에 활용하되 재순환 루프 검증과 혼동하지 않는다. | Talukdar et al. (2007), https://doi.org/10.1016/j.ijheatmasstransfer.2007.03.025; Rafidiarison et al. (2015), https://doi.org/10.1016/j.buildenv.2015.03.008 |
| 가까운 엘보와 3차원 배관망은 단일 엘보 계수의 단순 합산으로 확장하지 않는다. | Petersen et al. (2018), https://doi.org/10.1615/InterJFluidMechRes.2018019615 |
| 독립 실험 데이터가 없으면 시간변화 습도 전파의 일반 정확도를 주장하지 않는다. 우선 자체 step+ramp+질량수지 시험을 만든다. | Schugmann & Foerst (2022), https://doi.org/10.1063/5.0083295; Leisner et al. (2026), https://doi.org/10.3390/app16136732; Praya et al. (2026), https://doi.org/10.3390/metrology6040086 |

**최종 결론:** 현재 접근은 물리적으로 타당한 출발점이지만, 입구 습도 시나리오를 시간에 따라 바꿔 계산할 수 있다는 사실은 재순환 루프의 동적 예측 정확도를 입증하지 않는다. 제안 모델은 제품 질량과 복귀 습도 센서를 동시에 사용한 독립 holdout ramp에서 phase lag와 mass-balance closure를 모두 통과하기 전까지, 검증된 범용 기능이 아니라 검증 대기 기능으로 취급해야 한다.
