---
id: F05-webgpt-critic
question_id: F05
domain: factory-sim
source: webgpt-critic
title: 전력으로 운전 상태 가르기 · 상태별 사전학습(데이터가 얇을 때)
origin: 무백의 AMS 방향 — 상태 먼저(완전 꺼짐 · 대기 · 풀가동 · 초기 생산), 상태별 패턴 · 룰 · 순위, 공통 + 상태별 사전학습
---
# F05 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F05 · 반대 증거 · 실패 사례

## 0. 판정 요약

이번 문서는 저장소의 research-loop/results/F05/webgpt.md 일반 조사 내용을 반복하지 않는다. 상태별 분석이 실패하거나 pooled 모델보다 나빠지는 조건, 전력 신호의 의미적 모호성, 상태 전이·스파이크의 오검출, 데이터 부족과 negative transfer, 재학습 오경보를 중심으로 반대 증거를 정리한다.

**핵심 판정**

1. 전력 신호로 장비의 에너지 운전 상태를 추정하는 것은 가능하지만, 그 결과가 곧 생산·설비 운영 상태를 정확히 나타내는 것은 아니다. SEMI E10/E116의 운영 상태와 E167/E175의 에너지 절감 통신 상태는 목적과 분류가 다르다. 네 가지 off / idle / full power / ramp-up은 SEMI가 정의한 보편적인 네 가지 상태가 아니다. [R02–R05]
2. 공개 연구의 높은 정확도는 대부분 제한된 장비·데이터셋·샘플링 조건에서 얻었다. 산업용 NILM 검토에서 보고된 F1은 시험 환경에 따라 60%대부터 99%대까지 다르며, 평가 대상도 장비 식별·부하 분해·상태 분류로 서로 다르다. 이를 TAKT 반도체 12단계 라인의 기대 정확도로 옮길 근거는 없다. [R01]
3. 상태별 모델은 정상 상태 분포가 충분히 다르고, 상태별 유효 표본이 충분하며, 상태 게이트가 안정적일 때만 유리하다. 표본이 얇거나 공통 물리 구조가 강하면 독립적인 Local PCA/모델이 Global 또는 계층형 모델보다 나빠질 수 있다. [R10–R12]
4. 전이 중 전력 변화와 피크는 잡음이 아니라 실제 기계 동작일 수 있다. 고정 dwell과 hysteresis는 채터링을 줄이지만, 짧은 실제 상태나 고장을 지우거나 탐지 지연을 늘릴 수 있다. [R13–R14]
5. 공유 사전학습은 항상 이득이 아니다. 작업·상태 간 목적이 충돌하면 negative transfer가 발생하며, 시뮬레이터와 실설비의 분포·라벨 공간이 다르면 사전학습이 오히려 해가 될 수 있다. [R18, R21]
6. 원시 전력 분포 변화만 감시하는 비지도 drift detector는 라벨 관계 변화나 원인-레버 관계의 변화를 놓칠 수 있다. 실제 스트림 벤치마크에서도 모든 detector가 안정적으로 작동하지 않았다. [R22–R23]

따라서 권고는 **상태를 먼저 추정하되, 상태를 확정 라벨로 사용해 모든 후속 분석을 강제로 분기하지 않는 것**이다. 상태 posterior, transition/unknown, 상태별 잔차, 공통 이상 감지 경로를 병행하고, 상태별 모델은 부분 풀링으로 시작해야 한다.

### 증거 수준 표기

- **확립된 결과**: 표준 문서, 반복 검증된 통계적 성질 또는 공개 실험에서 직접 뒷받침되는 내용.
- **관찰된 사례**: 특정 공정·장비·데이터셋에서만 보고된 실험 결과. 다른 공장으로 일반화하지 않는다.
- **통상적 설계 관행**: 널리 쓰이는 방법이지만, 이 사례에서 우월성이 검증되지는 않은 내용.
- **논쟁적/미검증**: 결과가 데이터 조건에 의존하거나, 직접적인 반도체 전력 데이터 근거가 부족한 내용.
- **not found**: 공개된 직접 근거를 찾지 못한 항목. 숫자나 성능을 추정하지 않는다.

---

## 1. 이번 질문에서 먼저 의심해야 할 전제

### 1.1 에너지 상태와 생산 상태는 같은 변수가 아니다

SEMI E10은 장비의 RAM/활용률을 측정하기 위해 여섯 개의 상호 배타적인 기본 장비 상태를 정의한다. Productive, Standby, Engineering, Scheduled Downtime, Unscheduled Downtime, Non-Scheduled Time이다. 이 상태는 장비가 의도된 기능을 수행할 수 있는지, 생산·엔지니어링·정비·비가동 중인지에 관한 운영 분류다. 전력 크기만으로 정의되는 상태가 아니다. [R02]

SEMI E116의 EPT 상태는 IDLE, BUSY, BLOCKED다. EPT는 장비 전체뿐 아니라 처리량에 영향을 주는 주요 모듈의 상태와 작업을 추적한다. BLOCKED는 단순히 전력이 낮다는 뜻이 아니라, 고장·중단 지시·초기화 실패·외부 조건 때문에 작업을 시작하거나 계속할 수 없는 상태를 포함한다. [R03]

반면 SEMI E167은 공장 Host와 생산 장비 사이에서 장비의 에너지 절감 모드를 요청·종료하는 통신과 상태 모델을 정의한다. SEMI E175는 생산 장비와 하위 시스템 사이에서 sleep-level 전환을 이용해 에너지 절감 모드를 조정하는 통신과 상태 모델을 정의한다. E175의 표준 활동 문서는 공정별 전이·복구 및 공정/성능 모니터링 기준을 범위 밖으로 명시한다. 이 표준들은 전력 신호로 네 가지 운전 상태를 분류하는 ML 알고리즘이나 정확도 기준을 제공하지 않는다. [R04–R05]

| 구분 | 무엇을 나타내는가 | 전력 신호만으로 대체 가능한가 |
|---|---|---|
| SEMI E10 | 생산·대기·엔지니어링·정비·고장·비가동의 장비 운영 상태 | 아니오. 기능·일정·정비 맥락이 필요 |
| SEMI E116 | 모듈/장비의 IDLE·BUSY·BLOCKED 및 작업 추적 | 아니오. 작업·차단 사유·모듈 이벤트가 필요 |
| SEMI E167 | Host-장비 간 에너지 절감 모드 통신 | 통신 상태 모델이지 전력 분류기 아님 |
| SEMI E175 | 장비-서브시스템 간 sleep-level/에너지 절감 통신 | 통신 상태 모델이지 생산 상태 분류기 아님 |
| TAKT 네 상태 | off·idle·full power·ramp-up | 자체 분석용 에너지 상태로 정의해야 함 |

따라서 네 상태는 **에너지 상태 레이어**로 정의하고, 생산 운영 상태는 E10/E116 또는 SECS/GEM·MES 이벤트와 별도로 유지해야 한다. 특히 idle은 “전력이 낮다”가 아니라 “장비가 준비돼 있지만 작업을 하지 않는다”일 수 있고, blocked는 전력이 계속 소비되는 상태에서도 발생할 수 있다. [R02–R05]

### 1.2 공장 전체 전력은 개별 장비 상태를 유일하게 결정하지 않는다

공장 전체 전력은 대략 다음과 같다.

\[
P_{\mathrm{plant}}(t)=\sum_{m=1}^{M}P_m(t)+P_{\mathrm{utility}}(t)+\epsilon(t)
\]

서로 다른 장비 상태 벡터 \((S_1,\ldots,S_M)\)가 같은 합계 전력을 만들 수 있다. 예를 들어 한 장비의 ramp-up과 다른 장비의 idle, 여러 장비의 낮은 부하가 같은 합계로 관측될 수 있다. 따라서 aggregate power 하나로 공장 상태를 단일 라벨로 역추정하는 문제는 식별 불가능한 경우가 있다. 이는 합산 관측의 many-to-one 성질에서 나오는 구조적 한계다.

산업용 NILM 검토는 동시 작동 부하, 유사 장비 간 패턴 중첩, 비계측 부하, 산업별로 다른 연속 운전 특성을 주요 난점으로 정리한다. 일부 산업 설비는 가정용 기기처럼 명확한 ON/OFF 이벤트를 갖지 않는다. [R01]

**반대 결론이 성립하는 조건:** 공장 전체에 단일 상태를 부여할 수 있는 것은 장비들이 실제로 동기화되어 있거나, 생산 운영 규칙이 그 상태를 명확히 정의할 때다. 그렇지 않으면 공장 상태는 단일 라벨보다 장비별 상태 posterior의 분포로 나타내야 한다.

권장 표현은 다음과 같다.

\[
\boldsymbol{\pi}_{\mathrm{plant}}(t)
=
\left[
\frac{1}{M}\sum_m P(S_m=off),
\frac{1}{M}\sum_m P(S_m=idle),
\frac{1}{M}\sum_m P(S_m=full),
\frac{1}{M}\sum_m P(S_m=ramp)
\right]
\]

이 벡터는 공장 전체를 하나의 full power로 단순화하는 것보다 어떤 장비가 어떤 상태에 있는지 보존한다. 이는 설계 제안이며 SEMI의 표준 정의는 아니다.

---

## 2. (a) 전력 기반 상태 식별: 보고된 정확도와 일반화 실패

### 2.1 산업용 NILM 결과는 같은 과제가 아니다

Tanoni et al. (2024)의 산업용 NILM 검토는 여러 산업 환경과 알고리즘의 결과를 정리한다. 아래 숫자는 논문이 요약한 특정 데이터셋의 결과이지, 같은 테스트셋에서 알고리즘끼리 경쟁한 결과가 아니다. [R01]

| 연구/환경 | 방법 및 신호 | 보고 성능 | 반대 증거 관점 |
|---|---|---:|---|
| Bermeo-Ayerve et al. (2023), 맞춤형 시험 환경 | 기능적 clustering, 고해상도 전력/FFT, 5개 장비 | F1 99.87% | 5개 장비의 시험 환경. 반도체 팹의 다수 동시 부하에 일반화할 수 없음 |
| Luan et al. (2022), HIPE 전자산업 데이터 | FSHMM, 저해상도 P/Q | F1 76.7% | 반도체 장비의 상태 분류가 아니라 산업 부하 식별/분해 과제 |
| Holmegaard et al. (2016), 냉장창고 | 저해상도 전력 기반 방법 | F1 약 60% | 산업 환경에서도 상태/부하 분해 성능이 낮을 수 있음 |
| Zhang et al. (2022), 전기 제조 | TCN-CRF, 전류/P/Q | Accuracy 97.41% | Accuracy와 F1은 다르고, 신호·상태·데이터셋이 다름 |

F1과 Accuracy는 다음과 같이 다르다.

\[
Precision=\frac{TP}{TP+FP},\quad
Recall=\frac{TP}{TP+FN}
\]

\[
F1=\frac{2\cdot Precision\cdot Recall}{Precision+Recall}
\]

\[
Accuracy=\frac{\sum_c TP_c}{N}
\]

클래스 불균형이 있으면 다수 상태를 잘 맞힌 Accuracy가 소수 상태의 실패를 숨길 수 있다. 네 상태의 비교에는 클래스별 Recall, Macro-F1, Balanced Accuracy, 혼동행렬을 함께 제시해야 한다. 위 수치는 서로 다른 연구의 결과이므로 직접 순위를 매기면 안 된다. [R01]

### 2.2 97~98%의 기계 공구 정확도도 독립 장비 일반화 증거는 아니다

Yan et al. (2022)은 XK713 밀링 머신의 운전 상태를 전류 신호와 딥러닝으로 분류했다. 논문은 동일 모델 계열의 공작기계 20대와 400회의 blank milling test를 사용했고, 시작·대기·스핀들 공회전·공구 공회전 절삭·절삭의 다섯 상태를 구분했다. 제안 모델과 비교 모델에서 약 97.89~98.14%의 높은 정확도를 보고했다. [R06]

그러나 이 숫자를 새 장비의 실시간 정확도로 해석하면 안 되는 이유가 있다.

1. 원본 신호를 증강해 표본 수를 늘린 다음 무작위 8:2 분할을 수행했다. 논문은 원본 사이클이나 기계 ID 단위로 train/test를 분리했다고 보고하지 않는다. 따라서 동일 원본에서 파생된 증강 샘플이 학습과 테스트에 나뉘었을 가능성을 배제할 수 없다. 이는 실제 누수라고 단정하는 것이 아니라, **독립 그룹 분할 검증이 보고되지 않았다는 문제**다. [R06]
2. 동일 모델 계열 장비의 밀링 실험이다. 다른 공정, 다른 모델의 장비, 다른 전력 계측기, 새로운 팹으로의 일반화는 검증되지 않았다. [R06]
3. 이 연구의 입력은 단순한 공장 aggregate kW 하나가 아니라 전류 측정 기반 신호다. 저속으로 수집한 단일 active-power 값에 그대로 적용할 수 없다. [R06]
4. 다섯 상태의 구분은 TAKT의 off/idle/full/ramp-up 네 상태와 다르다. 특히 공회전·공구 공회전 절삭·실제 절삭의 구분은 에너지 크기만이 아니라 공정 맥락을 포함한다. [R06]

따라서 이 연구의 정확도는 “전류 파형이 충분히 구분되는 동일 계열 밀링 장비에서 분류가 가능하다”는 사례 증거다. 독립 장비·공정·팹의 검증 결과는 아니다.

### 2.3 최신 CNC 전류 연구도 분류 정확도와 신호 구분 가능성을 혼동하면 안 된다

Carter & May (2026), *Machines*는 CNC의 비침습 입력 전류 시그니처로 8개 운영 상태를 구분할 수 있는지 조사했다. 4개 전류 채널을 70 kHz로 측정하고 44회 반복 사이클을 비교했으며, 논문은 최소 추정 신뢰도 95%를 제시한다. 그러나 이 수치는 독립 테스트셋의 분류 Accuracy가 아니다. 저자들은 이 연구를 독립적인 기계학습 분류기 검증이 아니라, 특정 고정·무부하 사이클에서 상태별 전류 시그니처가 반복적으로 구분되는지에 대한 proof-of-concept로 제한한다. [R07]

이 결과는 오히려 중요한 경고다. **상태별 전류 파형이 반복 가능하다는 것과, 새 장비·새 레시피·부하가 있는 생산 상태를 자동으로 맞힌다는 것은 다르다.**

### 2.4 clustering은 상태 의미를 스스로 알지 못한다

Wächter et al. (2023)은 기계 공구의 전력 부하 프로파일에서 change-point detection과 clustering을 이용해 생산 주문을 식별하는 접근을 제시했다. 이 접근은 반복적인 부하 패턴이 생산 주문과 구분되는 조건에서 유용하지만, 생산 주문의 수량이나 작업 패턴이 충분히 구별되어야 한다. 이는 off/idle/full/ramp-up의 보편적 분류 정확도를 증명한 결과가 아니다. [R08]

클러스터 번호 0, 1, 2, 3은 그 자체로 off, idle, full, ramp-up을 의미하지 않는다. 의미를 붙이려면 E116 상태, recipe, 작업 이벤트, 장비 모드 같은 독립적인 기준 라벨이 필요하다. 클러스터가 전력 크기만 나누면 같은 생산 상태 안의 부하 차이를 별도 상태로 만들거나, 서로 다른 운영 상태를 하나의 클러스터로 합칠 수 있다. [R01, R08]

### 2.5 HMM/HSMM 적용 결과의 범위도 제한적이다

HMM의 결합 확률은 다음과 같이 쓸 수 있다.

\[
P(z_{1:T},x_{1:T})
=
\pi_{z_1}b_{z_1}(x_1)
\prod_{t=2}^{T}A_{z_{t-1},z_t}b_{z_t}(x_t)
\]

여기서 \(z_t\)는 숨은 상태, \(x_t\)는 관측 전력/센서 벡터, \(A\)는 전이확률, \(b_s\)는 상태별 관측분포다. 표준 HMM에서 상태 \(s\)가 자기 자신으로 전이할 확률이 \(a_{ss}\)라면 체류시간은 기하분포가 된다.

\[
P(D=d\mid s)=a_{ss}^{d-1}(1-a_{ss})
\]

따라서 표준 HMM은 상태 체류시간의 기억 없음(memoryless) 가정을 갖는다. 실제 ramp-up이나 recipe 단계의 체류시간이 비기하분포이거나, 작업량·장비 나이·직전 상태에 따라 달라지면 이 가정이 맞지 않을 수 있다. HSMM은 상태별 명시적 체류시간 분포 \(p_s(d)\)를 넣을 수 있지만, 체류시간 분포를 추정할 표본과 추가 모수가 필요하다. [R16–R17]

산업용 전력 데이터에서 Luan et al.의 FSHMM 결과는 HIPE 전자산업 데이터에서 F1 76.7%로 보고됐다. 이는 HMM 계열이 실제 산업 부하에 적용된 사례이지만, 반도체 장비별 off/idle/full/ramp-up 분류 성능은 아니다. [R01]

반도체 팹에 HSMM을 적용한 Yang & Chen (2021)은 실제 wafer fabrication의 장비 상태를 처리시간/작업시간 정보를 이용해 인식했다. 전력 신호 기반 HMM/HSMM 정확도 연구가 아니다. 공개된 초록·서지 정보에서 이 논문의 정확도 숫자는 **not found**다. [R09]

기계 공구의 HSMM 연구도 존재하지만, milling 신호의 진동·상태 시계열을 다루는 연구를 전력만으로 상태를 판정한 결과와 동일시하면 안 된다. 이 보고서에서 확인한 직접적인 반도체 장비 전력 기반 HMM/HSMM 분류 정확도는 **not found**다.

실시간 시스템에서는 오프라인 Viterbi 경로와 온라인 추정도 구분해야 한다.

\[
P(z_t\mid x_{1:t}) \quad \text{(filtering)}
\]

\[
P(z_t\mid x_{1:T}) \quad \text{(smoothing)}
\]

후자는 미래 관측 \(x_{t+1:T}\)를 사용한다. 전체 시퀀스를 본 뒤 상태를 재구성한 성능을 실시간 AMS 성능으로 보고하면 안 된다. 실시간 분류에는 filtering 또는 명시적으로 제한된 fixed-lag smoothing을 평가해야 한다. [R16–R17]

### 2.6 Change-point detection은 상태 분류기가 아니다

Change-point detection은 관측 분포나 평균·분산·상관 구조가 바뀌는 시점을 찾는 방법이지, 그 변화가 idle→ramp인지, 고장인지, recipe 전환인지 의미를 스스로 부여하지 않는다.

Tian, Safikhani & Paynabar (2026)은 제조 시계열에서 국소 동역학과 센서 간 상관을 무시하는 변화점 검출의 문제를 분석했다. 특정 5변수 시뮬레이션에서 국소 동역학을 무시한 경우 평균 5.3건, 교차 상관을 무시한 경우 평균 9.4건의 오경보가 발생했다. 이 값은 논문 시뮬레이션 조건의 결과이지 일반적인 오경보율이 아니다. [R15]

저자들은 실제 종이 생산 데이터와 UCI SECOM 반도체 데이터도 분석했다. SECOM 분석은 600개 관측과 5개 품질 변수를 사용했으며, 해당 시계열의 자기상관·교차상관을 고려하지 않는 방법이 과도한 변화점이나 탐지 실패를 일으킬 수 있음을 보였다. 단, SECOM은 장비별 전력 파형 데이터가 아니라 공정 품질 센서 데이터다. [R15]

---

## 3. (b) 전이·스파이크의 오분류: hysteresis, dwell, rate-of-change

### 3.1 전력 피크를 모두 잡음으로 처리하면 안 된다

Pawanr et al. (2021)의 기계 공구 transient energy 연구는 시작·가속·정지 등 짧은 과도 구간의 에너지 사용이 정상적인 물리 동작의 일부이며, 이를 무시하면 에너지 예측에 오차가 생길 수 있음을 다룬다. 전력의 급격한 변화가 항상 센서 노이즈나 이상치라는 가정은 성립하지 않는다. [R13]

반도체 장비에서도 ramp-up은 단순한 중간 전력값이 아니라 펌프, RF, 히터, 모터, 가스 공급 등 여러 하위 시스템의 순차적인 응답일 수 있다. 따라서 하나의 전력 변화율 제한으로 모든 장비를 필터링하면 실제 상태 전이를 삭제할 수 있다. 이 부분은 장비별 신호를 통해 검증해야 하며, 12단계 TAKT 각 장비의 공통 변화율 한계값은 **not found**다.

### 3.2 Hysteresis가 줄이는 것은 경계 채터링이지 상태 의미의 모호성이 아니다

두 임계값을 쓰는 hysteresis는 다음처럼 정의할 수 있다.

\[
\theta_{\mathrm{up}}>\theta_{\mathrm{down}}
\]

현재 상태가 low일 때 \(P_t\geq\theta_{\mathrm{up}}\)가 되면 high로 전환하고, high일 때 \(P_t\leq\theta_{\mathrm{down}}\)가 될 때만 low로 돌아간다. 이 방법은 임계값 주변의 작은 잡음으로 상태가 반복 전환되는 현상을 줄인다.

그러나 다음 실패 조건이 있다.

- hysteresis 폭이 너무 좁으면 노이즈에 의한 채터링이 남는다.
- 너무 넓으면 실제 부하가 바뀌어도 전환이 늦어진다.
- 서로 다른 상태의 전력 분포가 겹치면, 폭을 조정해도 상태 의미를 분리할 수 없다.
- 동일한 전력 수준에서 생산·대기·엔지니어링 상태가 공존하면 hysteresis만으로는 구분할 수 없다.

Ji (2026)는 센서 지연과 노이즈가 있는 binary actuator에서 hysteresis가 반복 트리거를 충분히 막지 못할 수 있고, 고정 dwell은 반복 트리거를 억제하는 대신 응답 성능을 떨어뜨릴 수 있음을 열 챔버 실험으로 보였다. 이 연구는 반도체 장비 상태 분류 연구가 아니라 ON/OFF 제어 연구이므로, 수치를 직접 이전할 수는 없다. 다만 지연·노이즈·응답성 사이의 trade-off는 AMS의 전이 필터에도 해당하는 설계 위험이다. [R14]

### 3.3 Dwell-time은 짧은 실제 이벤트를 지울 수 있다

상태 전환을 \(N\)개 연속 샘플 동안 조건이 유지될 때만 승인한다고 하자. 샘플 주기가 \(\Delta t\)이면 필터가 추가하는 확인 시간은 대략 다음과 같다.

\[
T_{\mathrm{dwell}}=N\Delta t
\]

실제 전이가 임계값을 처음 넘은 뒤에도 \(T_{\mathrm{dwell}}\)만큼 기다려야 하므로, persistent change에 대한 최악의 추가 확인 지연은 dwell 길이에 비례한다. 반면 실제 사건의 지속시간이 dwell보다 짧으면 상태 전환 자체가 사라질 수 있다.

이것은 TAKT의 짧게 끝나는 사람·사고·차량 사건에 특히 위험하다. 현재 내부 테스트에서 이런 이벤트가 몇 tick 안에 자연 종료되는 것으로 기록되어 있으므로, 장비 운전 상태를 안정화하는 dwell을 사람/사고/차량 이벤트 검출 경로에 공유하면 안 된다. 이 판단은 프로젝트 내부 brief의 관찰과 dwell 정의를 결합한 설계 결론이다.

### 3.4 Rate-of-change 제한은 스파이크 삭제가 아니라 전이 후보 표시로 써야 한다

전력 변화율은 다음과 같다.

\[
v_t=\frac{P_t-P_{t-1}}{\Delta t}
\]

한 개의 전역 한계 \(|v_t|<r_{\max}\)로 큰 변화를 잘라내면 정상적인 start-up, spindle acceleration, pump-down, plasma ignition 같은 실제 전이를 삭제할 수 있다. 반대로 높은 변화율을 모두 이상으로 처리하면 정상적인 전이마다 경보가 생긴다.

따라서 변화율은 다음처럼 사용해야 한다.

- 정상 안정 구간의 변화율 분포로부터 잡음성 변화 범위를 추정한다.
- 상태 전이 방향 \(s\rightarrow s'\)마다 정상 ramp의 변화율 envelope를 따로 추정한다.
- envelope를 벗어나면 원시 신호를 삭제하지 않고 transition/anomaly 후보로 표시한다.
- 정상 ramp와 fault transient를 구분할 수 없으면 unknown/transition으로 남긴다.

전이별 변화율 한계의 보편적인 수치 범위는 **not found**다. 장비 모델·샘플링 주기·필터 지연·부하에 따라 측정해야 한다. [R13–R15]

### 3.5 임계값과 dwell을 신호 자체의 시간 규모에서 정하는 방법

아래는 고정 상수를 문헌에서 가져오는 방식이 아니라, 장비별 정상 구간과 실제 전이 기록에서 파라미터를 추정하는 설계 제안이다.

**1단계: 안정 구간의 잡음 규모**

정상 상태 \(s\)의 기준 전력 또는 기준 모델 예측을 \(\tilde P_t\)라고 하고 잔차를 \(r_t=P_t-\tilde P_t\)로 둔다. Robust scale의 예로 MAD를 쓸 수 있다.

\[
MAD(r)=\operatorname{median}\left(|r_t-\operatorname{median}(r)|\right)
\]

정규분포에 대한 일관성 보정값을 쓰면

\[
\hat\sigma_{\mathrm{MAD}}=1.4826\cdot MAD(r)
\]

이다. 다만 이 1.4826은 정규분포 기준의 scale 보정값이지, 모든 공장 신호의 분포가 정규분포라는 뜻이 아니다. 비대칭·heavy-tail·주기성 신호에서는 empirical quantile이나 block maximum을 직접 사용하는 편이 안전하다. [R24]

**2단계: 샘플 단위가 아니라 시간 단위 오경보 목표**

샘플은 자기상관 때문에 독립적이지 않을 수 있다. 안정 구간의 자기상관을 \(\rho(k)\)라 하면 integrated autocorrelation time의 근사값은 다음과 같다.

\[
\tau_{\mathrm{int}}
=
1+2\sum_{k=1}^{K}\rho(k)
\]

\[
n_{\mathrm{eff}}\approx\frac{n}{\tau_{\mathrm{int}}}
\]

여기서 \(K\)는 추정이 불안정해지기 전까지의 유효 합산 구간이다. \(n_{\mathrm{eff}}\)는 원시 샘플 수보다 독립 정보량에 가까운 근사치다. 자기상관이 강하면 1000개 샘플이 1000개의 독립 관측을 뜻하지 않는다. [R25]

따라서 임계값은 샘플별 3-sigma 규칙을 무조건 쓰기보다, 안정 구간을 block으로 나누어 block maximum의 경험적 분포에서 “운전 1시간당 허용 false transition 수”에 맞춰 정하는 것이 낫다. 이 목표 오경보율은 운영 비용에 따라 정해야 하며, 문헌에서 TAKT에 그대로 쓸 숫자는 **not found**다.

**3단계: hysteresis 폭**

경계 \(s\leftrightarrow s'\)에서 안정 상태 \(s\)의 상위 잡음 분위수와 상태 \(s'\)의 하위 분위수를 비교한다. 두 분포가 충분히 분리되면 \(\theta_{\mathrm{up}}\), \(\theta_{\mathrm{down}}\)을 그 사이에서 선택한다. 분포가 크게 겹치면 hysteresis 폭을 키우는 것으로 해결되지 않는다. 이 경우 추가 센서, E116/recipe 이벤트 또는 unknown 상태가 필요하다.

**4단계: dwell 시간**

안정 구간에서 임계값을 우연히 넘는 연속 구간의 길이를 \(D_{\mathrm{noise}}\), 실제 상태 전이의 최소 지속시간 분포를 \(D_{\mathrm{real}}\)이라고 하자. 다음 조건을 만족하는 dwell만 고려한다.

\[
Q_{1-\alpha}(D_{\mathrm{noise}})
<
T_{\mathrm{dwell}}
<
Q_{\beta}(D_{\mathrm{real}})
\]

또한 업무상 허용 가능한 탐지 지연 \(L_{\max}\)보다 dwell이 작아야 한다.

\[
T_{\mathrm{dwell}}\leq L_{\max}
\]

이 두 분포가 겹치면 잡음은 제거하면서 실제 짧은 이벤트를 모두 보존하는 고정 dwell은 존재하지 않는다. 그때는 hard dwell을 강제하지 말고 HSMM의 체류시간 분포, posterior uncertainty, 별도의 짧은 이벤트 감지 경로를 사용해야 한다. 이 부등식은 설계 조건이며, 실제 분포의 분위수는 데이터로 측정해야 한다.

**5단계: 변화율**

\[
r_{s\rightarrow s'}=
Q_{1-\alpha}\left(
|v_t|\mid \text{stable state }s
\right)
\]

를 안정 구간의 참고 한계로 쓰되, 실제 ramp 구간의 변화율 분포와 함께 비교한다. 정상 ramp의 범위를 넘는 신호를 삭제하지 않고 이상 후보로 남긴다.

**not found:** 반도체 장비의 off/idle/full/ramp-up 네 상태에 공통 적용할 수 있는 hysteresis 폭, dwell 초, 변화율 한계의 공개 표준 수치.

---

## 4. (c) 상태별 모델의 데이터 부족과 공유 파라미터의 위험

### 4.1 Global 모델도 Local 모델도 단독으로 안전하지 않다

Ji & Sun (2022)의 다중 운전 모드 공정 모니터링 검토는 서로 다른 운전 모드가 평균·분산·상관 구조를 바꾸면 단일 global 모델에서 정상 모드 차이가 오경보로 나타날 수 있음을 정리한다. 반대로 multi-model 방식은 모든 정상 모드가 학습 데이터에 포함되어야 하고, 새 모드가 나타나면 기존 모델 중 하나로 잘못 분류할 수 있으며, 전이 상태에서 오경보가 생길 수 있다. [R10]

Hwang & Han (1999)의 Super PCA 연구는 공통 구조를 유지하면서 모드별 차이를 반영하는 계층형 접근을 제안했다. 사례 연구에서는 단일 Global PCA나 독립 Local PCA보다 Super PCA가 더 나은 결과를 보였다. 이는 “모드가 다르면 모든 PCA를 분리해야 한다”는 규칙의 반례다. [R11]

Bhagwat & Srinivasan (2003)은 공정 전이 중의 고장 감지가 별도의 어려움을 갖는다고 다뤘다. 안정 상태별 모델만으로 전이 구간의 동적·비선형 관계를 충분히 표현하지 못할 수 있다. 따라서 ramp-up을 또 하나의 정적인 정상 상태로 학습하는 것만으로 전이 문제가 해결된다고 볼 수 없다. [R12]

### 4.2 Mixture model의 실패 조건

Mixture-of-experts 형태는 다음과 같이 쓸 수 있다.

\[
p(y_t\mid x_t)
=
\sum_{s=1}^{K}
P(S_t=s\mid x_{1:t})p_s(y_t\mid x_t)
\]

hard gating은 가장 높은 posterior 상태 하나만 선택한다. 그러나 상태 posterior가 불확실한 전이 구간에서는 잘못된 전문가 하나를 선택할 수 있다. soft gating은 여러 상태 모델의 예측을 가중 평균하지만, 상태별 모델 자체가 잘못 학습되었거나 모든 전문가가 같은 편향을 공유하면 이 문제를 해결하지 못한다.

새로운 상태가 학습에 없으면 mixture gate는 그 상태를 가장 가까운 기존 상태로 강제 분류할 수 있다. 그러므로 unknown 또는 unseen regime을 출력할 경로가 필요하다. [R10]

### 4.3 부분 풀링이 독립 모델보다 안전한 이유

완전 공유는 모든 상태에 같은 파라미터를 강요하고, 완전 분리는 각 상태가 자기 데이터만으로 모든 파라미터를 추정한다. 두 극단 사이에 계층형 partial pooling이 있다. [R19]

간단한 정규-정규 모형을 예로 들면,

\[
y_{s,i}\sim N(\theta_s,\sigma^2),\qquad
\theta_s\sim N(\theta_0,\tau^2)
\]

여기서 \(\theta_0\)는 공통 평균, \(\theta_s\)는 상태별 평균, \(\tau^2\)는 상태 간 실제 차이, \(\sigma^2\)는 상태 내 잡음이다. 상태별 표본평균 \(\bar y_s\)가 있을 때 posterior mean은

\[
\hat\theta_s
=
w_s\bar y_s+(1-w_s)\theta_0
\]

\[
w_s=
\frac{n_s\tau^2}{n_s\tau^2+\sigma^2}
\]

이다. 표본이 적으면 \(w_s\)가 작아 공통 평균으로 더 많이 수축하고, 표본이 많으면 상태별 데이터가 더 큰 비중을 갖는다. 이는 상태별 표본이 얇을 때 독립 모델의 과적합을 줄이는 통계적 근거다. [R19]

실제 시계열에서는 \(n_s\)에 원시 샘플 수가 아니라 자기상관을 반영한 \(n_{\mathrm{eff},s}\)를 사용하는 것이 더 타당하다. 상태가 오래 유지되어 샘플이 많이 쌓였더라도 강한 자기상관 때문에 독립 정보량은 작을 수 있다. [R25]

신경망이나 feature extractor에서는 다음 구조로 확장할 수 있다.

\[
f_s(x)=g_\phi(x)+h_{\psi_s}(x)
\]

\[
\mathcal L
=
\sum_s \mathcal L_s(g_\phi,h_{\psi_s})
+
\lambda\sum_s\|\psi_s\|^2
\]

여기서 \(g_\phi\)는 공통 특징, \(h_{\psi_s}\)는 상태별 보정이다. \(\lambda\)가 크면 상태별 차이가 공통 모델에 가까워지고, 작으면 상태별 독립성이 커진다. 이 식은 권장 아키텍처의 한 예이며, 특정 \(\lambda\)의 우월성이 TAKT에서 검증되었다는 뜻은 아니다.

### 4.4 Multi-task learning의 negative transfer

공유 인코더가 모든 상태에 도움이 된다는 보장은 없다. Standley et al. (2020), ICML은 multi-task learning에서 작업 목표가 경쟁할 수 있고, 모든 작업을 한 네트워크에 묶는 것이 개별 모델보다 성능을 떨어뜨릴 수 있음을 실험적으로 보였다. 저자들은 협력하는 작업은 함께 학습하고 경쟁하는 작업은 분리하는 작업 그룹화 방법을 제안했다. [R18]

TAKT에서 상태를 작업으로 본다면, 다음처럼 해석해야 한다.

- idle과 full-power가 동일한 장비 물리 구조를 공유하면 공통 특징을 학습할 수 있다.
- ramp-up은 정상 상태와 다른 시간 동역학을 갖기 때문에 별도 transition head가 필요할 수 있다.
- 장비 종류가 다른 clean, DUV, plasma etch, wire bonding을 단일 전력 패턴 네트워크에 무조건 묶으면 작업 간 경쟁이 생길 수 있다.
- 같은 장비라도 recipe·챔버·센서 구성이 크게 다르면 공유가 negative transfer가 될 수 있다.

따라서 “모든 상태에서 공유 파라미터를 사전학습하고 상태별 파라미터만 따로 학습”하는 구조는 출발점일 뿐, 상태·장비 간 유사성을 검증한 뒤 공유 범위를 정해야 한다.

### 4.5 Offline simulation batch 사전학습의 반대 증거

시뮬레이터는 다양한 상태·부하·고장 조합을 저렴하게 생성할 수 있지만, 시뮬레이터와 실제 장비의 전력 계측·센서 노이즈·보조 설비·recipe·장비 나이·라벨 정의가 다르면 source-target domain gap이 생긴다.

Zhao et al. (2026)의 gearbox fault diagnosis 연구는 digital-twin 시뮬레이션에서 실측으로 전이할 때 source와 target의 라벨 공간이 다를 수 있고, 무조건적인 전이학습이 negative transfer를 일으킬 수 있음을 다룬다. 저자들은 source-only class를 고려하는 partial domain adaptation을 제안한다. 이 연구는 기어박스 고장 진단 사례이지 반도체 장비 상태 분류의 직접 증거는 아니다. 다만 시뮬레이터 사전학습이 자동으로 실설비 일반화를 보장하지 않는다는 반례다. [R21]

권장되는 제한은 다음과 같다.

- 시뮬레이션은 공통 feature/physics prior의 초기화에 사용한다.
- 상태별 임계값·정상 분포·duration은 실측 장비 데이터로 재보정한다.
- 시뮬레이터에만 존재하는 상태·고장 라벨은 실설비의 라벨과 강제로 합치지 않는다.
- 실제 장비별 holdout에서 negative transfer를 확인한다.
- synthetic-only 모델을 운영에 바로 넣지 말고 real-data calibration 및 shadow validation을 통과시킨다.

**not found:** TAKT의 12단계 반도체 라인과 동일한 장비 구성에서 offline simulation batch로 상태별 공통 파라미터를 사전학습한 뒤 실설비 전이 성능을 독립 검증한 공개 연구.

---

## 5. (d) 상태별 모델이 pooled 모델보다 나빠지는 조건과 선택 기준

### 5.1 Bias-variance 분해

회귀 예측의 제곱오차 위험은 다음처럼 분해할 수 있다.

\[
E[(Y-\hat f(X))^2]
=
Bias(\hat f)^2
+
Var(\hat f)
+
\sigma^2
\]

여기서 \(\sigma^2\)는 제거할 수 없는 잡음이다. [R20]

- **Pooled model:** 상태별 차이를 무시하면 bias가 커질 수 있지만, 모든 상태 데이터를 함께 사용해 variance를 낮춘다.
- **독립 Local model:** 실제 상태 차이를 반영하면 bias가 줄 수 있지만, 상태별 표본이 적으면 variance가 커진다.
- **Partial pooling:** 공통 구조로 variance를 낮추고, 데이터가 충분한 상태에서만 상태별 차이를 학습한다.

따라서 상태별 모델이 pooled 모델보다 나빠지는 대표 조건은 다음과 같다.

1. 상태별 표본 수가 작거나, 자기상관 때문에 유효 표본 수가 작다.
2. 상태 간 차이가 평균·스케일 정도인데 PCA loadings와 모든 모델 파라미터를 독립 추정한다.
3. 상태 게이트가 전이 구간에서 흔들려 관측값이 잘못된 모델로 배정된다.
4. 정상 모드가 학습 데이터에 모두 포함되지 않아 새 상태가 기존 모델로 강제 배정된다.
5. 상태별 PCA의 공분산 추정이 불안정해 주성분 방향이 장비·시드·시간에 따라 크게 바뀐다.
6. 여러 상태가 같은 물리 관계를 공유하는데도 모든 특징과 파라미터를 분리한다. [R10–R12, R19–R20, R25]

반대로 pooled 모델이 나빠지는 조건은 상태별 평균·분산·상관 구조가 실제로 다르고, 이를 하나의 정상 분포로 합쳐 false alarm과 missed detection이 늘어나는 경우다. [R10]

### 5.2 실제 비교해야 할 네 가지 모델

| 모델 | 구조 | 실패 위험 |
|---|---|---|
| A. Global pooled | 모든 상태 데이터를 한 모델로 학습 | 서로 다른 모드의 정상 분포가 섞여 오경보 |
| B. Hard local | 상태별 독립 PCA/한계/랭킹 | 희소 상태 과적합, 잘못된 게이트, 새 상태 처리 실패 |
| C. Soft mixture | 상태 posterior로 여러 모델 가중 | gate calibration 오류, 모든 전문가의 공통 편향 |
| D. Hierarchical partial pooling | 공통 파라미터 + 상태별 shrinkage residual | shrinkage 강도가 잘못되면 과공유 또는 과분리 |

Hwang & Han의 Super PCA는 D와 유사한 공통 구조를 유지하는 접근이 global과 local의 단순 양극단보다 나을 수 있음을 보여주는 사례다. [R11]

### 5.3 선택은 데이터 분할과 목적함수에 달려 있다

무작위 시간 샘플 분할은 인접 샘플의 자기상관과 동일 원본 신호의 증강 누수 때문에 성능을 과대평가할 수 있다. Yan et al. (2022)의 실험처럼 증강 이후 무작위 분할만 보고된 경우, 원본 사이클·장비 단위 holdout이 추가로 필요하다. [R06, R25]

권장 검증 분할은 다음과 같다.

- 시간 블록 holdout: 미래 시간 구간을 테스트로 둔다.
- 장비 ID holdout: 학습에 없는 장비 serial/model을 테스트로 둔다.
- recipe/lot/shift holdout: 특정 recipe나 생산 lot의 패턴에 과적합하지 않는지 확인한다.
- 상태 mix holdout: 학습과 테스트의 off/idle/full/ramp 비율이 다를 때 성능을 본다.
- transition holdout: 정상 안정 구간과 전이 구간을 분리해 평가한다.
- paired simulator seed: 같은 random seed에서 pooled/local/hierarchical 정책을 짝지어 비교한다.

상태 분류의 평가지표는 다음을 포함해야 한다.

\[
MacroF1=\frac{1}{K}\sum_{s=1}^{K}F1_s
\]

\[
BalancedAccuracy=\frac{1}{K}\sum_{s=1}^{K}Recall_s
\]

\[
FTR=\frac{\text{false state switches}}{\text{stable operating hours}}
\]

\[
Delay_j=t_{\mathrm{alarm},j}-t_{\mathrm{true},j}
\]

여기서 FTR은 운전 시간당 잘못된 상태 전환 수, Delay는 실제 전이 이후 판정까지의 지연이다. Accuracy 하나만 보고 상태별 모델을 채택하면 희소 상태와 전이 성능이 숨겨질 수 있다.

모델 선택은 다음의 paired difference로 비교할 수 있다.

\[
\Delta R=R_{\mathrm{local}}-R_{\mathrm{pooled}}
\]

장비×사이클×seed 단위 bootstrap으로 \(\Delta R\)의 신뢰구간을 계산한다. 상태별 모델은 평균 성능이 좋아지는 것뿐 아니라 희소 상태, 전이, fault detection에서 허용 불가능한 악화를 만들지 않을 때만 채택한다. 허용 가능한 개선 폭과 신뢰구간 기준은 서비스 위험·운영 비용에 따라 사전 등록해야 하며, TAKT에 적용할 보편 숫자는 **not found**다.

---

## 6. (e) 신호 추가와 상태 비율 변화에 대한 재학습 트리거

### 6.1 분포 변화는 세 종류로 나눠야 한다

시점 \(t\)에서 관측 신호 \(X\)의 주변 분포는 상태 \(S\)를 조건으로 다음과 같이 쓸 수 있다.

\[
P_t(X)=\sum_s P_t(X\mid S=s)P_t(S=s)
\]

따라서 전체 전력 분포가 바뀌었다고 해서 상태별 모델이 반드시 틀린 것은 아니다.

- **상태 비율 변화:** \(P_t(S)\)만 변하고 \(P_t(X\mid S)\)는 유지된다. 생산 계획이나 shift 구성 변화일 수 있다.
- **상태 내부 입력 변화:** \(P_t(X\mid S=s)\)가 변한다. 센서 보정, 장비 교체, recipe, 부하, 환경 변화일 수 있다.
- **조건부 관계 변화:** \(P_t(Y\mid X,S)\)가 변한다. 같은 센서 패턴에서 고장 원인·결과·레버 효과가 달라진 경우다.

비지도 drift detector는 주로 관측 \(P(X)\)의 변화를 본다. \(P(X)\)가 그대로인데 \(P(Y\mid X)\)만 바뀌는 conditional/concept drift는 라벨이나 결과 피드백 없이는 탐지하지 못할 수 있다. [R22–R23]

### 6.2 상태 비율만 바뀌면 상태별 모델을 즉시 재학습하지 않는다

예를 들어 야간에 idle 비중이 커지고 주간에 full-power 비중이 커졌다면 전체 \(P(X)\)는 달라진다. 그러나 각 상태 내부의 \(P(X\mid S=s)\)가 유지된다면 상태별 PCA·한계·분류기는 여전히 유효할 수 있다.

이 경우에는 다음만 업데이트하는 것이 합리적이다.

- 상태 prior \(\pi_s=P(S=s)\)
- 전체 공장 상태 분포와 대시보드
- 현재 mix로 재가중한 종합 점수
- 상태 비율 변화가 생산 계획 때문인지, 설비 고장 때문인지 구분하는 알림

상태 비율 변화가 fault 때문에 생긴 것이라면 이를 정상 mix로 흡수하지 않아야 한다. 따라서 mix drift는 재학습 트리거가 아니라 원인 확인 트리거로 취급한다.

### 6.3 센서 추가는 모델 스키마 변경이지만 전체 재학습과 같지 않다

기존 입력이 \(x\in\mathbb R^p\)이고 새 센서 \(z\)를 추가하면

\[
x'=[x^\top,z]^\top\in\mathbb R^{p+1}
\]

이 된다. 기존 PCA의 공분산 행렬과 loading은 \(p\)차원에서 정의되었으므로, 새 센서를 기존 PCA에 무심코 삽입하면 feature 공간과 component 의미가 바뀔 수 있다.

다만 새 센서를 모델 입력으로 사용하지 않는다면 모든 모델을 즉시 재학습할 이유는 없다. 권장 대응은 다음과 같다.

1. 센서 ID·단위·샘플링 주기·보정 이력·시간 동기화를 schema version으로 기록한다.
2. 새 센서의 결측·지연·노이즈·상태별 분포를 shadow로 검증한다.
3. 기존 feature와의 중복·상관·정보 증가량을 확인한다.
4. 새 센서를 실제 입력에 넣을 때만 normalization/PCA/feature layer를 재검증한다.
5. 기존 모델과 새 모델을 병렬 실행하고, 장비·recipe holdout에서 성능이 확인된 후 승격한다.

새 센서가 추가되었을 때 전체 AMS를 반드시 재학습해야 한다는 표준이나 보편적인 숫자 기준은 **not found**다.

### 6.4 Drift detector 자체가 오경보를 낼 수 있다

Hinder et al. (2024)은 변화하는 환경에서 concept drift를 감시하는 방법의 가정과 한계를 정리한다. 센서 입력의 변화가 곧 예측 관계의 변화는 아니며, 관측 분포만 감시하는 방식은 조건부 관계 변화와 라벨 지연을 처리하지 못한다. [R22]

Lukats et al. (2024 online/2025 issue)의 fully unsupervised drift detector 벤치마크는 실제 데이터 스트림 11개와 detector 10개를 검토했다. 그중 7개를 평가했으며, 일부 방법은 지나치게 느리거나 무작위 수준의 결과 때문에 제외됐다. 따라서 drift detector를 하나 붙였다고 자동 재학습이 안정화된다고 볼 수 없다. [R23]

Tian et al. (2026)은 국소 시간 동역학과 센서 간 상관을 무시하는 변화점 검출이 제조 시계열에서 오경보를 만들 수 있음을 보였다. 임계값은 단일 독립 샘플 가정으로 정하지 말고, 안정 구간의 상관 구조를 포함해 Monte Carlo 또는 block-based 방식으로 false alarm rate/ARL을 보정해야 한다. [R15]

### 6.5 권장 재학습 트리거 표

| 관측된 변화 | 자동 재학습? | 먼저 해야 할 일 |
|---|---|---|
| 센서 추가/삭제/단위 변경 | 아니오, schema validation부터 | feature schema version, 단위·시간 동기화·결측 확인 |
| 상태 비율 \(P(S)\) 변화만 있음 | 보통 아니오 | prior와 aggregate weighting 갱신, 원인 확인 |
| 상태 내부 \(P(X\mid S=s)\)가 지속적으로 변함 | 조건부 재학습 후보 | 센서 보정·recipe·장비 변경과 process drift 구분 |
| \(P(Y\mid X,S)\) 또는 lever outcome 변화 | 라벨/결과 확인 후 재학습 후보 | 실제 fault·해결 결과를 수집하고 조건부 성능 평가 |
| 새 상태/새 recipe/새 장비 | 기존 상태에 강제 배정하지 않음 | unknown regime로 보류, 충분한 실측 확보 |
| 단발성 spike | 자동 재학습 금지 | raw event 저장, transition/fault 경로에서 판정 |
| detector만 drift 경보 | 자동 재학습 금지 | 다른 지표·운영 이벤트·라벨로 확인 |

재학습 기준은 전체 데이터의 단일 분포 변화가 아니라 상태별 조건부 분포, 예측 잔차, false transition, 실제 진단 결과의 지속적인 변화에 기반해야 한다.

---

## 7. TAKT/AMS에 대한 권장 설계

### 7.1 상태를 한 축으로 합치지 않는다

최소 세 가지 상태 정보를 분리한다.

1. **운영 상태:** E10/E116·MES·SECS/GEM·작업 이벤트 기반의 Productive/Standby/Engineering/Blocked 등.
2. **에너지 상태:** 장비별 전력 신호 기반의 off/low/normal/high/ramp 등 프로젝트 정의.
3. **전이 상태:** start-up, ramp-up, ramp-down, shutdown, recipe transition 등 시간에 따라 변하는 과도 구간.

이 구분은 SEMI 표준의 목적 차이와 일치한다. [R02–R05]

### 7.2 장비별 상태를 먼저 추정하되 plant는 벡터로 만든다

각 장비 \(m\)에서 상태 posterior를 추정한다.

\[
\mathbf p_{m,t}=
[P(S=off),P(S=idle),P(S=full),P(S=ramp)]
\]

공장 상태는 이 posterior를 합산하고, utility·line-level 상태를 추가한 벡터로 만든다. 공장 전체 aggregate kW 하나로 모든 장비 상태를 역추정하지 않는다. [R01]

### 7.3 Hard gate 대신 soft state posterior를 사용한다

상태가 확실하면 해당 상태 모델의 가중치를 높이되, 전이·unknown 구간에서는 여러 상태 모델을 가중하거나 상태별 판정을 보류한다.

\[
\hat y_t=\sum_s P(S_t=s\mid x_{1:t})f_s(x_t)
\]

상태 posterior entropy가 높거나 모든 정상 상태 모델의 잔차가 크면 unknown/anomaly로 처리한다. 이는 고장으로 인한 전력 변화가 다른 정상 상태로 잘못 분류되어 이상 신호가 사라지는 것을 막기 위한 설계 안전장치다.

### 7.4 정상 상태 모델과 고장 탐지 경로를 병렬로 유지한다

상태별 정상 패턴은 상태 차이를 설명하지만, fault가 정상 상태의 전력 분포를 바꿨다는 이유만으로 이를 새 정상 상태로 흡수해서는 안 된다.

- 정상 상태 적합도: 가장 가까운 정상 상태 모델의 잔차
- 상태 posterior: 현재 상태의 확신도
- 전이 감지: 정상 ramp envelope와의 차이
- 이상 감지: 모든 정상 상태 모델에서 동시에 큰 잔차가 발생하는지
- 운영 이벤트: recipe, E116 BLOCKED, alarm, maintenance, material, environmental event

이 정보들을 따로 기록해 상태 분류가 fault detection을 덮어쓰지 않도록 한다. 이 구조는 권장 설계이며, TAKT의 현재 funnel에서 직접 검증된 성능 결과는 아니다.

### 7.5 모델은 Global → Partial Pooling → Local 순으로 복잡도를 높인다

첫 모델부터 상태별 PCA와 모든 한계를 완전히 분리하지 않는다.

- 공통으로 공유할 후보: feature extraction, 단위 변환, 공통 물리 관계, 센서 품질 모델, 사전학습 representation.
- 상태별로 둘 후보: 상태별 평균·분산·PCA residual, threshold, duration, 전이확률, 상태별 lever effect.
- 얇은 상태: partial pooling으로 공통값에 수축.
- 데이터가 충분하고 held-out 성능이 개선된 상태만 독립 local 모델로 분리.

Hwang & Han의 Super PCA, partial pooling의 shrinkage, multi-task negative transfer 결과가 이 절충안을 뒷받침한다. [R11, R18–R19]

### 7.6 Offline simulation은 초기화 자료로 제한한다

시뮬레이션 배치는 정상·고장·부하·센서 노이즈·장비 파라미터를 다양화하는 데 쓴다. 그러나 실측으로 확인되지 않은 상태별 임계값과 확률을 그대로 운영에 넣지 않는다. 시뮬레이터 전용 클래스는 target 장비에 존재하는지 확인한다. [R21]

### 7.7 짧은 사건을 위해 별도의 빠른 경로를 둔다

전력 상태의 안정화를 위한 dwell과 사람·사고·차량의 짧은 이벤트 탐지는 같은 시간 필터를 공유하지 않는다. 원시 신호의 짧은 spike/event를 보존하고, 상태 모델은 느린 경로에서 동작하게 한다. transient power가 실제 물리 동작일 수 있다는 점도 고려한다. [R13–R14]

### 7.8 상태별 패턴·한계·랭킹은 end-to-end로 검증한다

현재 내부 brief의 AMS funnel은 검출 59/65에서 올바른 설비 14/71, 원인 8/71, 레버 연결 7/71, 실제 해결 0/81로 급격히 감소한다. 이는 상태 분류 정확도만 높이는 것으로 해결률이 개선된다고 가정하면 안 된다는 프로젝트 내부 근거다.

따라서 상태별 모델 변경은 다음을 함께 보고해야 한다.

- 상태별 Macro-F1/Balanced Accuracy
- 전이 탐지 지연과 false transitions/hour
- 장비 식별 top-1 및 허용 후보 집합 정확도
- 원인 식별 정확도
- 연결 가능한 레버 비율
- 실제 fault 물리 해소율
- 모든 seed에서 경제성 조건을 만족한 비율

현재 프로젝트는 1회 what-if 평가 시간이 약 79초로 2분 예산에서 한 후보만 평가하는 제약이 있다. 상태별 모델이 inference와 candidate generation을 더 복잡하게 만들면 이 제약을 악화시킬 수 있으므로, 상태별 모델의 계산비용도 함께 측정해야 한다. 이 수치는 프로젝트 내부 brief의 잠정 측정이다.

---

## 8. 검증 계획: 어떤 실험이 반대 가설을 기각할 수 있는가

### 8.1 비교군

동일 데이터·동일 seed·동일 inference budget에서 아래 네 모델을 비교한다.

1. Global pooled model
2. Hard state-specific local models
3. Soft mixture-of-experts
4. Hierarchical partial pooling/shared trunk + state-specific residual

가능하면 Super PCA 또는 공통 subspace 기반 모델을 다섯 번째 비교군으로 둔다. [R11]

### 8.2 데이터 분할

- train/test를 무작위 샘플 단위로 나누지 않는다.
- 원본 생산 사이클, 장비 serial, recipe, lot, shift, 시간 블록 단위로 분리한다.
- 증강은 train split 내부에서만 수행한다.
- 한 장비의 데이터가 train과 test에 동시에 들어가지 않는 장비 holdout을 둔다.
- 상태 비율이 다른 테스트 세트를 별도로 만든다.
- 새로운 센서 추가, 센서 dropout, calibration shift, 새 recipe, 새 장비를 별도 테스트 시나리오로 둔다.

### 8.3 상태 분류 지표

| 지표 | 측정 이유 |
|---|---|
| Macro-F1 | 희소 상태를 다수 상태가 가리지 못하게 함 |
| Balanced Accuracy | 상태별 Recall 평균 |
| Confusion matrix | off↔idle, idle↔ramp 등 어떤 혼동인지 확인 |
| False transitions/hour | 운영 중 잘못된 상태 전환 비용 |
| Transition delay | 실제 상태 변화에서 판정까지 지연 |
| Duration error | 상태 체류시간을 얼마나 잘 맞추는지 |
| Unknown rate | 미학습 상태를 억지로 기존 상태에 넣지 않는지 |
| Posterior calibration | 0.8 확률이라고 한 사례 중 실제 약 80%가 맞는지 |

### 8.4 downstream AMS 지표

상태 모델의 성능이 개선되어도 다음 단계가 나빠질 수 있다. 따라서 각 상태·전이 구간·fault class에 대해 equipment → cause → lever → physical resolution의 funnel을 별도로 계산한다.

모델 A와 B의 차이는 동일 seed·동일 fault injection·동일 계산 예산에서 paired difference로 측정한다. 평균뿐 아니라 seed별 분포, 신뢰구간, 최악 상태의 회귀를 보고한다.

### 8.5 사전 등록할 반증 조건

다음 중 하나가 발생하면 상태별 모델 채택 가설을 기각하거나 부분적으로 되돌린다.

- Local 모델의 Macro-F1은 높지만 false transitions/hour가 증가한다.
- 희소 상태의 Recall이 pooled 모델보다 낮아진다.
- unseen machine/recipe에서 성능이 크게 하락한다.
- 상태 분류 개선이 equipment/cause/lever/resolution funnel에 전달되지 않는다.
- 상태 mix 변화만으로 재학습 경보가 반복 발생한다.
- simulation pretraining이 real-only baseline보다 나쁘다.
- inference 비용 증가가 현재 candidate evaluation budget을 침해한다.

이 반증 기준은 연구 설계 제안이며, 구체적인 허용 임계값은 실제 운영 비용과 SLA에 맞춰 정해야 한다. 보편적인 표준 숫자는 **not found**다.

---

## 9. 확립된 사실 / 통상적 관행 / 논쟁적 가정 / not found

| 구분 | 결론 |
|---|---|
| 확립된 사실 | SEMI E10/E116 운영 상태와 E167/E175 에너지 절감 통신 상태는 목적이 다르다. [R02–R05] |
| 확립된 사실 | 산업용 NILM은 동시 부하·비계측 부하·유사 장비·연속 운전 때문에 어려우며, 공개 성능은 환경마다 다르다. [R01] |
| 확립된 사실 | HMM의 표준 자기전이 구조는 기하 체류시간을 유도하고, HSMM은 명시적 duration을 모델링한다. [R16–R17] |
| 확립된 사실 | 다중 모드에서는 Global과 Local 모델 모두 실패 조건이 있으며, 공통 구조를 보존하는 계층형 모델이 유리한 사례가 있다. [R10–R12] |
| 확립된 사실 | Multi-task learning은 작업 간 목적이 경쟁하면 negative transfer가 발생할 수 있다. [R18] |
| 확립된 사실 | 시간상관·교차상관을 무시한 변화점 검출은 제조 시계열에서 오경보를 일으킬 수 있다. [R15] |
| 통상적 관행 | Hysteresis, dwell-time, HMM/HSMM, clustering, PCA/mixture 모델을 상태 추정에 사용한다. 단, TAKT에서의 우월성은 별도 검증해야 한다. [R01, R10, R14, R16–R17] |
| 논쟁적 가정 | 네 가지 전력 상태를 생산 운영 상태와 동일시하는 것. |
| 논쟁적 가정 | 모든 상태의 PCA·한계·랭킹을 완전히 분리하는 것이 항상 더 정확하다는 것. |
| 논쟁적 가정 | offline simulation batch 사전학습이 실설비 상태 분류를 자동으로 개선한다는 것. [R21] |
| 논쟁적 가정 | 주변 전력 분포 drift가 발생하면 상태별 모델 전체를 재학습해야 한다는 것. [R22–R23] |
| not found | 반도체 장비의 전력 신호만으로 HMM/HSMM 네 상태를 분류한 독립 장비 holdout 정확도. |
| not found | SEMI E167/E175가 규정하는 네 가지 off/idle/full/ramp-up 분류와 그 ML 정확도. |
| not found | TAKT 12단계 전체에 공통 적용 가능한 hysteresis 폭·dwell 초·변화율 임계값. |
| not found | TAKT와 동일한 반도체 공정·장비의 offline simulation pretraining → 실설비 전이 검증. |
| not found | 상태별 모델 채택에 필요한 보편적인 최소 유효 표본 수 또는 Local-vs-Global 개선 임계값. |

---

## 10. 참고문헌

**[R01]** Tanoni, G., Principi, E., Mandolini, L., & Squartini, S. (2024). A review of non-intrusive load monitoring methods for industrial applications. *Renewable and Sustainable Energy Reviews*, 202, 114703. 산업용 NILM의 데이터셋·신호·성능 비교 및 제한점.  
https://doi.org/10.1016/j.rser.2024.114703

**[R02]** SEMI. SEMI E10 — Specification for Definition and Measurement of Equipment Reliability, Availability, and Maintainability (RAM) and Utilization. 여섯 개의 상호 배타적인 기본 장비 상태.  
https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization

**[R03]** SEMI. SEMI E116 — Specification for Equipment Performance Tracking. EPT 상태 IDLE/BUSY/BLOCKED 및 장비·모듈 상태 추적.  
https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking
https://www.semi.org/sites/semi.org/files/2024-05/CompilationTerms0324.pdf

**[R04]** SEMI. SEMI E167 — Specification for Equipment Energy Saving Mode Communications (EESM). Host와 생산 장비 사이의 에너지 절감 모드 통신.  
https://store-us.semi.org/products/e16700-semi-e167-specification-for-equipment-energy-saving-mode-communications-eesm

**[R05]** SEMI. SEMI E175 — Specification for Subsystem Energy Saving Mode Communication (SESMC). 장비와 하위 시스템 사이의 sleep-level/에너지 절감 모드 통신. 관련 SNARF는 공정별 전이·복구 및 공정/성능 모니터링 기준을 범위 밖으로 명시한다.  
https://store-us.semi.org/products/e17500-semi-e175-specification-for-subsystem-energy-saving-mode-communication-sesmc  
https://downloads.semi.org/web/wstdsbal.nsf/c8f1681362290e72882581800081edd5/e6493d1aaa56b68d88257d970007b23d%21OpenDocument

**[R06]** Yan, et al. (2022). An Energy Data-Driven Approach for Operating Status Recognition of Machine Tools Based on Deep Learning. *Sensors*, 22(17), 6628. XK713 밀링의 전류 기반 상태 인식과 데이터 증강·분할 절차.  
https://www.mdpi.com/1424-8220/22/17/6628

**[R07]** Carter, M., & May, G. (2026). Controller-Independent Monitoring of CNC Operating States Using Non-Intrusive Net Input Current Signatures. *Machines*, 14(10), 1161. 전류 시그니처의 반복성 proof-of-concept; 독립 분류 정확도와 구별해야 한다.  
https://www.mdpi.com/2075-1702/14/10/1161

**[R08]** Wächter, T., et al. (2023). Data mining approach for production order identification in load profiles of machine tools. *Procedia CIRP*, 120, 940–945. 기계 공구 부하 프로파일의 change-point/clustering 기반 생산 주문 식별.  
https://doi.org/10.1016/j.procir.2023.09.104

**[R09]** Yang, W., & Chen, L. (2021). Machine condition recognition via hidden semi-Markov model. *Computers & Industrial Engineering*, 160, 107430. Wafer fabrication의 처리시간/작업시간 기반 HSMM 연구; 전력 신호 기반 분류와 구분해야 한다.  
https://doi.org/10.1016/j.cie.2021.107430

**[R10]** Ji, C., & Sun, W. (2022). A Review on Data-Driven Process Monitoring Methods: Characterization and Mining of Industrial Data. *Processes*, 10(2), 335. 다중 모드 Global/Local 모델, 전이, 새 모드의 모니터링 문제.  
https://doi.org/10.3390/pr10020335

**[R11]** Hwang, S.-H., & Han, C. (1999). Real-time monitoring for a process with multiple operating modes. *Control Engineering Practice*, 7(7), 891–902. Super PCA와 다중 운전 모드 모니터링.  
https://doi.org/10.1016/S0967-0661(99)00038-6

**[R12]** Bhagwat, A. W., & Srinivasan, R. (2003). Multilinear model-based fault detection during process transitions. *Chemical Engineering Science*, 58(9), 1649–1670. 공정 전이 중 고장 감지와 비선형성 문제.  
https://doi.org/10.1016/S0009-2509(03)00008-3

**[R13]** Pawanr, S., Garg, G. K., & Routroy, S. (2021). Development of a Transient Energy Prediction Model for Machine Tools. *Procedia CIRP*, 98, 678–683. 기계 공구의 transient energy를 무시할 때 생기는 모델링 문제.  
https://doi.org/10.1016/j.procir.2021.01.174

**[R14]** Ji, K. (2026). A Delay-Aware Switching Framework for Binary Actuator Systems Under Sensing Delay and Measurement Noise. *Sensors*, 26(14), 4596. Hysteresis·고정 dwell·지연 인지형 전환의 trade-off.  
https://doi.org/10.3390/s26144596

**[R15]** Tian, Y., Safikhani, A., & Paynabar, K. (2026). Sequential Change Point Detection in Dynamic Non-Stationary Manufacturing Processes. *INFORMS Journal on Data Science*. 국소 동역학·교차상관을 반영한 제조 시계열 변화점 검출.  
https://doi.org/10.1287/ijds.2025.0068

**[R16]** Rabiner, L. R. (1989). A Tutorial on Hidden Markov Models and Selected Applications in Speech Recognition. *Proceedings of the IEEE*, 77(2), 257–286. HMM의 forward/backward/Viterbi 및 필터링·스무딩 구분.  
https://doi.org/10.1109/5.18626

**[R17]** Yu, S.-Z. (2010). Hidden semi-Markov models. *Artificial Intelligence*, 174(2), 215–243. 명시적 상태 체류시간을 갖는 HSMM.  
https://doi.org/10.1016/j.artint.2009.11.011

**[R18]** Standley, T., Zamir, A., Chen, D., Guibas, L., Malik, J., & Savarese, S. (2020). Which Tasks Should Be Learned Together in Multi-task Learning? *Proceedings of the 37th International Conference on Machine Learning*, PMLR 119, 9120–9132. 작업 간 협력·경쟁과 negative transfer.  
https://proceedings.mlr.press/v119/standley20a.html

**[R19]** Gelman, A., & Hill, J. (2007). *Data Analysis Using Regression and Multilevel/Hierarchical Models*. Cambridge University Press. Partial pooling 및 varying coefficients.  
https://doi.org/10.1017/CBO9780511790942

**[R20]** Hastie, T., Tibshirani, R., & Friedman, J. (2009). *The Elements of Statistical Learning: Data Mining, Inference, and Prediction*, 2nd ed. Springer. Bias-variance decomposition과 예측 위험.  
https://hastie.su.domains/ElemStatLearn/

**[R21]** Zhao, X., Zhang, X., He, Y., Wang, W., Su, L., Li, K., & Li, F. (2026). Robust simulation-to-reality transfer learning for gearbox fault diagnosis via independent adversarial reweighting partial domain adaptation. *Measurement*, 286, 122410. Digital-twin simulation과 실측 간 domain gap/label-space mismatch.  
https://doi.org/10.1016/j.measurement.2026.122410

**[R22]** Hinder, F., Vaquet, V., & Hammer, B. (2024). One or two things we know about concept drift—a survey on monitoring evolving environments. Part A: detecting concept drift. *Frontiers in Artificial Intelligence*. 비지도 drift detection의 가정과 한계.  
https://doi.org/10.3389/frai.2024.1330257

**[R23]** Lukats, D., Zielinski, O., Hahn, A., & Stahl, F. (2024). A benchmark and survey of fully unsupervised concept drift detectors on real-world data streams. *International Journal of Data Science and Analytics*, 18(3), 1–31. 실제 스트림 기반 비지도 drift detector 비교.  
https://doi.org/10.1007/s41060-024-00620-y

**[R24]** Rousseeuw, P. J., & Croux, C. (1993). Alternatives to the Median Absolute Deviation. *Journal of the American Statistical Association*, 88(424), 1273–1283. Robust scale estimator.  
https://doi.org/10.1080/01621459.1993.10476408

**[R25]** Geyer, C. J. (1992). Practical Markov Chain Monte Carlo. *Statistical Science*, 7(4), 473–483. Autocorrelation time과 effective sample size 개념.  
https://doi.org/10.1214/ss/1177011137

---

## 10. 우리 사례에 대한 최종 변경 권고

| 우리 사례에서 바뀌어야 할 것 | 권고 | 근거 |
|---|---|---|
| 장비/공장 상태 정의 | 전력 에너지 상태와 E10/E116 운영 상태를 분리 | [R02–R05] |
| 공장 상태 추정 | aggregate power 단일 라벨 대신 장비별 posterior의 벡터 사용 | [R01, R03] |
| 상태 판정 방식 | hard gate 대신 soft posterior + transition/unknown | [R10, R16–R17] |
| 상태별 PCA/패턴 | Global·Local·Super PCA·partial pooling을 동일 holdout에서 비교 | [R10–R11, R19–R20] |
| 희소 상태 학습 | 독립 모델보다 shared trunk + shrinkage residual부터 시작 | [R18–R20] |
| 전이/스파이크 | hysteresis·dwell을 원시 이벤트 검출과 분리하고, 실제 ramp를 보존 | [R13–R14] |
| 변화점/재학습 | 시간·센서 간 상관을 반영하고 ARL/시간당 오경보로 보정 | [R15, R22–R23] |
| 시뮬레이션 사전학습 | warm-start로만 사용하고 실측 장비 holdout에서 전이 검증 | [R18, R21] |
| 새 센서 | 자동 전체 재학습보다 schema validation → shadow → 승격 | [R22–R23] |
| 성공 판정 | 상태 정확도뿐 아니라 equipment→cause→lever→resolution funnel 개선을 요구 | [R10, R18, R21] |
