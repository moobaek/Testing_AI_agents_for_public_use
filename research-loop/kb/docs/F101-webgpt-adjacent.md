---
id: F101-webgpt-adjacent
question_id: F101
domain: factory-sim
source: webgpt-adjacent
title: 유사 공정 파형의 정렬과 패턴 구별
origin: research-loop/context/files/01-FACTORY-SIM-BRIEF.md — 상태별 패턴 분화 단계
---
# F101 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F101 이웃 분야 · 최근 동향 — 반복 공정 패턴과 신규 운전 패턴의 구별

- 조사일: 2026-11-29 (KST).
- 범위: 2021–2026년 함수형 데이터 통계, 생체신호·보행·로봇 제어, 머신러닝, 프로세스 마이닝, 조기 의사결정. 오래된 자료는 이들 분야의 표준 검증 재료를 설명할 때만 사용한다.
- 기존 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F101/webgpt.md (master에서 직접 읽음, 당시 blob SHA efabad9f7f2223416221a5a0688a23b7ccce1212). 기존 보고서의 k-Shape, 단계 제한 DTW, Matrix Profile, LoCoMotif, PEPA, 식각 데이터, 보정 규칙을 다시 종합하지 않는다. 그 보고서의 자체 합성 검증에서 정상으로 지정한 큰 국소 시간 이동 20개 모두 거절된 사례가 있었으므로, 이번에는 특히 그 실패를 해결할 가능성과 반대 조건을 조사한다.
- 근거 구분: **확립**(수학적 정의 또는 명시된 가정 아래의 정리), **실증**(해당 연구의 조건부 결과), **통상**(분야 내 사용 방법, 최적성 미보장), **제안**(TAKT에 전이할 설계 및 이번 자체 실험), **not found**(이번 검색·열람에서 확인되지 않음). Deep Research 미사용. 외부 논문 결과와 자체 생성 결과를 분리한다.

## 0. 요약 — 다른 분야는 '얼마나 비슷한가'와 '무엇을 같다고 볼 것인가'를 분리한다

1. 함수형 데이터 분석의 2021년 식별 가능성 연구는 관측 파형만으로 위상과 진폭의 원인을 유일하게 분리할 수 있는 일반적 보장이 없음을 보인다. 랭크 및 시간 변환의 구조가 중요하다. 따라서 AMS는 공정 신호를 잘 겹치게 하는 것만으로 정상 반복 판정을 내리지 말고, 독립적인 명령·밸브·레시피 이벤트를 위상 근거로 확보해야 한다. 출처: Chakraborty & Panaretos (2021), Bernoulli 27(2), 1103–1130, https://doi.org/10.3150/20-BEJ1267 ; https://arxiv.org/abs/1702.03556 .
2. 보행과 의족 제어에서는 진행 위상과 실제 속도를 함께 모델링한다. 시간 좌표를 바꾸더라도 실제 속도·부하를 버리지 않는 설계가 공장에 전이 가능하다. 출처: Ma et al. (2022), IEEE Robotics and Automation Letters 7(3), 8526–8533, https://doi.org/10.1109/LRA.2022.3182536 . 2021년 속도 통제 보행의 반복 주기 데이터, 2022년 자연 보행의 전이 라벨, 2026년 다중 속도 트레드밀 데이터가 서로 보완적인 검증 재료다. 출처: https://doi.org/10.1038/s41597-021-00881-3 ; https://doi.org/10.1038/s41597-022-01580-3 ; https://doi.org/10.1016/j.dib.2026.112943 .
3. 학습형 방법은 후보 탐색과 기준 궤적 학습에 유용할 수 있지만 폐쇄집합 분류 정확도는 신규 패턴 거절 정확도가 아니다. 시간 왜곡 증강도 항상 유리하지 않다. 출처: Blondel et al. (2021), AISTATS, https://proceedings.mlr.press/v130/blondel21a.html ; Iwana & Uchida (2021), PLoS ONE, https://doi.org/10.1371/journal.pone.0254841 ; Yue et al. (2022), AAAI, https://doi.org/10.1609/aaai.v36i8.20881 ; Middlehurst et al. (2024), Data Mining and Knowledge Discovery, https://doi.org/10.1007/s10618-024-01022-1 .
4. 프로세스 마이닝은 사건 순서와 사건의 시간 제약을 구별하고, 조기 시계열 분류는 판정의 정확도와 기다림의 비용을 구별한다. AMS에는 패턴 유사도와 별개로 사건 계약 검사 및 보류/확정 정책을 도입할 가치가 있다. 출처: Rino & Chatain (2024), Data & Knowledge Engineering, https://doi.org/10.1016/j.datak.2024.102366 ; Renault et al. (2025), Transactions on Machine Learning Research, https://openreview.net/forum?id=bcNDYmBiCK ; https://arxiv.org/abs/2406.18332 .
5. **이번 자체 실행**: 명령 앵커 기반 정렬을 전체 길이 균일 정렬과 비교한 합성 홀드아웃 240개에서, 두 정상 군 80개에 대한 false split은 40/80에서 3/80으로 감소했다. 세 거절 대상 군 120개에서 두 방법 모두 놓친 것은 0/120이었다. 하지만 명령 앵커 오류를 주입한 정상 40개는 두 방법 모두 40/40 거절했다. 해당 시나리오는 생성식으로 진실값을 정한 단순 반증 시험이며 실제 공정 정확도와 무관하다. 기존 AMS 및 공개 원시 데이터와의 비교 성능: not found. 이 결과를 운영 승인으로 사용하지 않는다(§6).

## 1. 관측 단위와 의사결정 정의 (a)

사용자 제공 및 내부 프로젝트 자료(01-FACTORY-SIM-BRIEF.md, 2026-11-28, 공개 URL: not found)의 잠정 수치: 검출 59/65, 정확 설비 14/71(복수 허용 42/71), 정확 원인 8/71, 레버 연결 7/71, 실제 해결 0/81. 직접 진짜 설비 정비 5/5 및 최상위 의심 설비 적중 16/92는 다른 표본이다. what-if 약 79초/후보, 120초 전체 평가 예산. 각 분모가 달라 위 수치를 동일 표본 전이율로 곱하지 않는다. 이웃 분야의 근거는 F101 단계의 개선 가설일 뿐 설비 조준 또는 해결률 개선을 증명하지 않는다. 기존 켜진 AMS 패턴 구별 구현, 실제 센서 주기, 명령-계측 지연, 현재 정상 반복 오판율: not found.

### 1.1 무엇을 동일시할 것인가

| 이웃 분야 | 기본 관측 단위 | 조건 또는 기준 | AMS 전이 |
|---|---|---|---|
| 보행/의족 | 한 발의 연속 접촉 사이 주기 및 동작 모드 | 명시된 속도, 접촉 이벤트 | 설비 동작 사이클, 명령/실행 이벤트 |
| 심전도 | 심박 및 P/QRS/T 파형의 시작·정점·끝 | 리듬, RR 간격, 형태 | 다수 센서의 사건 랜드마크, 주기 구간 |
| 함수형 통계 | 시간에 따라 측정한 하나의 함수 | 변환 모형의 식별 가정 | 배치 간 진폭·진행 위상 분리, 불확실성 |
| 프로세스 마이닝 | 하나의 사례(case) 사건열 | 사건 종류·순서·시간 계약 | 레시피 또는 설비 상태 전이의 적합성 |
| 조기 시계열 분류 | 한 관측열의 현재까지 접두부 | 오판·기다림 비용 | 잠정 판정, 추가 관측, 확정 판정 |

각 행의 분야 근거: Moreira et al. (2021), Scientific Data 8, 103, https://doi.org/10.1038/s41597-021-00881-3 ; Laguna et al. (1997), Computers in Cardiology 24, 673–676, https://physionet.org/content/qtdb/1.0.0/ ; Chakraborty & Panaretos (2021), https://doi.org/10.3150/20-BEJ1267 ; Rino & Chatain (2024), https://doi.org/10.1016/j.datak.2024.102366 ; Renault et al. (2025), https://arxiv.org/abs/2406.18332 . 마지막 열은 본 연구의 제안이다.

**제안**: 한 완료 배치 b는 (설비, 제품, 레시피, 승인 설정, 운전 상태, 시작/끝, 타임스탬프가 있는 센서열, 명령 이벤트열)로 식별한다. 진실 라벨을 세 축으로 분리한다.

- 패턴 유형 k: 물리적으로 동일한 처리/동작의 의미와 사건 순서를 갖는가.
- 승인 운전 조건 c: 레시피 및 속도/설정/부하가 기존 라이브러리 적용 범위 안인가.
- 건전성 h: 고장, 무결함, 미확정. 기존 유형에서도 고장이 발생하며, 새로운 정상 조건에서도 유형이 바뀔 수 있다.

형상은 같되 승인 설정이 바뀐 경우의 정답은 정책에 따라 '기존 유형의 신규 조건' 또는 '신규 유형'이다. 이 분류 계약을 테스트 전에 봉인해야 한다. 동일 파형이라도 실제 원인이 서로 다를 수 있고, 이 경우 F101은 원인을 확정할 수 없다(§2.1). 대기·짧은 사람 이동·사고·차량 같은 비주기 사건에 완결 주기 모형을 일괄 적용하지 않는다.

### 1.2 시점과 관측 가능성

$$
\mathcal I(t)=\sigma\{x(s),u(s),e(s),c(s):s\le t\}\vee \mathcal L_{\rm frozen}
$$

x는 센서의 원 단위 벡터, u는 그 시점까지 기록된 명령(예: 밸브 개도 명령, 설정 전력), e는 사건 ID와 타임스탬프, c는 확인된 상태·설정, L은 판정 이전에 동결한 라이브러리, t,s는 실제 물리 시간(초), sigma는 그 정보로 생성되는 정보 집합(시그마 대수), vee는 정보의 결합이다. 시스템 도착 시각이 t보다 늦은 사건은 물리 타임스탬프가 과거라도 해당 판정에 사용할 수 없다. 주입 원인·고장 정답, 미래 센서, 최종 작업 종료 및 품질은 평가 전용이다. 위 정의는 본 연구의 제안이며 접두부 판정의 외부 근거는 Renault et al. (2025) §2, https://arxiv.org/abs/2406.18332 .

같은 반복 유형을 얼마나 일찍 재인식할 수 있는지와 완료 후 얼마나 정확히 정렬하는지는 다른 점수다. 전체 길이를 알아야 하는 정렬은 완료 후에만 사용한다. 온라인에서는 현재까지 확인된 랜드마크, 관측 진행량 및 현재 가능한 참조 접두부를 사용하며, 기준 라이브러리 지원 밖이면 '신규 확정' 대신 unknown 후보로 남긴다. 이 운영 정책은 제안이다.

## 2. 통계·제어·생체신호가 주는 새로운 방법 (b)

### 2.1 함수형 자료의 위상/진폭 분리: 식별 가능성이 전제다

Chakraborty & Panaretos, Functional registration and local variations: Identifiability, rank, and tuning (2021), Bernoulli 27(2), 1103–1130. 원문 https://doi.org/10.3150/20-BEJ1267 ; 저자 원고 https://arxiv.org/abs/1702.03556 (Theorem 1, counterexamples, local variation).

**확립(해당 정리의 가정 아래)**: 잠재 연속 함수 X_i와 관측 함수 Y_i를

$$
Y_i(t)=X_i(T_i^{-1}(t)),\quad t\in[0,1]
$$

로 둔다. i는 개별 곡선, t는 무차원 정규화 시간, T_i는 단조 증가 시간 재매핑, X,Y는 같은 신호 단위다. 해당 논문의 식별 정리는 X_i(t)=\xi_i\phi(t)인 랭크 1 함수형 모형, 적절한 미분 가능성, 정규화와 E[T_i(t)]=t 같은 조건에 의존한다. 논문은 랭크가 더 높아지면 서로 다른 잠재 모형과 시간 변환으로 동일한 관측 분포를 만드는 반례를 제시한다. 매끄러움 벌점을 추가하는 것만으로 일반적으로 이 비식별 문제를 해결하지는 못한다. 이 정리를 다변량 제조 공정 전체로 확대 해석하지 않는다.

그 연구의 핵심인 국소 변동 분포는 미분 가능하고 총변동이 양수인 곡선 f에 대해

$$
F_f(t)=\frac{\int_0^t |f'(s)|\,ds}{\int_0^1 |f'(s)|\,ds}.
$$

총변동의 분자·분모는 원 센서 단위, F는 무차원 [0,1]. 양의 혹은 음의 비영 상수 배율과 상수 오프셋에는 총변동 비율이 변하지 않는다. 단조 증가 T를 적용하면 F_{f\circ T^{-1}}=F_f\circ T^{-1} (변수 치환). 따라서 일정한 형태의 변동이 다른 시간에 진행되는 곡선의 위상 후보를 만들 수 있다. 단, 평탄 구간에서는 역함수가 유일하지 않아 일반화 역함수를 써야 할 수 있으며, 총변동 자체가 0이면 식을 정의할 수 없다. 센서 잡음/새 펄스/고장으로 총변동이 증가하면 정상 시간 변환으로 오인할 수 있다. 수식 및 한계의 출처는 위 논문 §3–4이며, AMS에 대한 해석은 제안이다.

**실무 전이:** 위상 추정에 사용한 채널과 고장을 찾아야 하는 채널을 가능하면 분리한다. PCA의 주성분 수가 적다는 것만으로 식별 정리가 충족된다고 하지 않는다. 공정 명령 이벤트가 관측 가능하면 명령 랜드마크를 우선하고, 없으면 별도 진행도 센서나 총변동 분포를 검증한다. 진폭이 바뀌어도 같은 모양인 변환은 물리 이상 판정에서는 금지한다. 해당 논문의 랭크 1 가정이 우리 각 공정에서 성립하는지: not found.

### 2.2 보행·의족 제어: 속도 적응은 위상에만 의존하지 않는다

Teng Ma, Yuxuan Wang, Xinxing Chen, Chuheng Chen, Zhimin Hou, Haoyong Yu, Chenglong Fu (2022), A Piecewise Monotonic Smooth Phase Variable for Speed-Adaptation Control of Powered Knee-Ankle Prostheses, IEEE Robotics and Automation Letters 7(3), 8526–8533. 출처 https://doi.org/10.1109/LRA.2022.3182536 ; 저자 소속 기관 기록 https://scholars.ln.edu.hk/en/publications/a-piecewise-monotonic-smooth-phase-variable-for-speed-adaptation-/ .

**실증**: 이 연구는 허벅지 각도를 사용하는 구간별 단조 위상 변수와 속도에 따른 관절 목표의 모형을 제시했다. 건강한 6명(IMU, 주기·빠른 시작/정지 과제) 및 대퇴 절단 1명(트레드밀 의족) 사례에서 비교 위상 추정 방식보다 RMSE가 75% 낮았다고 초록에 보고했다. 이는 위상 추정 RMSE의 상대 감소이지 분류 정확도 75%p 향상이나 공장 적용값이 아니다. 절대 RMSE 수치·장비별 허용 지연은 이번 확인 범위에서 not found. 전문 대신 출판사 초록·기관 기록을 사용했다.

**AMS 제안**: 제어 분야의 상태와 속도를 함께 사용하는 발상에 따라 기준 센서값을

$$
\hat x_d(t)=\mu_{k,d}(q(t),v(t),c(t)),
\quad r_d(t)=x_d(t)-\hat x_d(t)
$$

로 둔다. q는 진행 위상 [0,1], v는 관측된 속도(회전수 rpm, 유량 L/min, 물리 진행량/초 등 설비별 정의), c는 운전 조건, d는 센서, r_d는 원 단위 잔차(압력 Pa, 전류 A 등). q를 정규화하더라도 v, 실제 시간, 센서 잔차를 저장한다. v가 달라졌을 때 정상적인 압력·온도도 변한다면 단일 고정 참조 대신 승인된 조건별 참조 또는 보간 모델을 시험한다. 훈련 조건 밖의 보간/외삽을 정상으로 간주하지 않는다.

완료 구간에서 신뢰 가능한 독립 명령 랜드마크 e_0,...,e_J가 있고 각 명령 시간이 t_0<...<t_J (초), 동일 명령의 표준 위상이 p_0<...<p_J (무차원)일 때,

$$
q(t)=p_j+(p_{j+1}-p_j)\frac{t-t_j}{t_{j+1}-t_j},\quad t\in[t_j,t_{j+1}].
$$

이 구간 선형식은 본 보고서의 단순 후보(보행 연구의 알고리즘을 그대로 구현한 것은 아님). 단계 수 또는 명령 순서가 변하면 같은 식으로 강제 정렬하지 않는다. 단계별 실제 체류시간 T_j=t_{j+1}-t_j (초)와 응답 지연 \ell_j=t_j^{response}-t_j^{command} (초)를 독립 특징으로 유지한다. 수신 지연·센서 클럭 오차와 물리 응답 지연은 분리해서 계측한다. 제어 명령이 아직 내려오지 않은 진행 중 단계에는 미래 t_{j+1}을 사용하지 않는다. 속도 명령 기반 예측 위상 또는 범위만 사용하며 나중에 확정한 경계로 온라인 점수를 덮어쓰지 않는다.

### 2.3 심전도: 랜드마크와 간격을 동시에 유지

Patrick E. McSharry, Gari D. Clifford, Lionel Tarassenko, Leonard A. Smith (2003), A dynamical model for generating synthetic electrocardiogram signals, IEEE Transactions on Biomedical Engineering 50(3), 289–294. 원 제공 기관 https://physionet.org/content/ecgsyn/1.0.0/ ; https://archive.physionet.org/physiotools/ecgsyn/ . Laguna, Mark, Goldberger, Moody (1997), Computers in Cardiology 24, 673–676, QT Database https://physionet.org/content/qtdb/1.0.0/ .

**통상/확립된 데이터 정의**: 반복 심박은 P/QRS/T 파형을 가지며, QT Database에서는 특정 심박의 파형 시작·정점·종료에 라벨을 제공한다. ECGSYN은 평균 심박수, 샘플링 주파수, RR 간격 변동 및 파형 성분의 시간·진폭·폭을 조절할 수 있는 시뮬레이터다. 위 출처의 데이터 설명에 근거한다. 예를 들어 R peak 시각 R_i와 다음 시각 R_{i+1}가 초이면

$$
RR_i=R_{i+1}-R_i\ [{\rm s}],\qquad HR_i=\frac{60}{RR_i}\ [{\rm beats/min}].
$$

이는 분·초 단위 변환에 따른 정의이다. RR과 파형 내부 간격은 각각 정보가 있다. AMS에서는 반복 전체를 정상 속도로 환산하는 경우에도 명령 간 시간, 명령부터 응답까지 시간, 각 센서 정점 간 시간, 원 단위 높이 및 면적을 남긴다. 예를 들어 펌프 ON이 2초 늦게 명령된 경우와 펌프 ON은 제때 명령했지만 압력이 2초 늦게 반응한 경우를 서로 다른 라벨로 만들 수 있다(제안 예시, 수치 자체는 실측 아님).

심박 파형의 임상 정상 범위, QT 보정식, 진단 기준을 제조에 옮기는 것은 불가능하다. ECG 자료에서 시간 정렬 방법의 불변성 및 경계 검출만 검증할 수 있다.

### 2.4 진폭·지속시간 허용의 독립 검정

**제안**: 허용된 진폭 변환만을 정의한다.

$$
x_d(t)=a_d\mu_{k,d}(q(t),v(t),c(t))+b_d+\epsilon_d(t),
\quad a_d\in A_d(c),\ b_d\in B_d(c).
$$

a는 무차원 센서 이득, b는 원 단위 오프셋, epsilon은 원 단위 잔차. A,B는 계측 교정 또는 사전 승인 설정에서 고정하고 고장 데이터를 보며 넓히지 않는다. 제한된 진폭으로 모양을 설명할 수 있더라도 추정 이득/오프셋을 기록한다. 각 배치의 자유 z-score가 물리 이상을 숨길 수 있다는 점은 기존 보고서에서 다뤘으므로 반복하지 않는다. 본 제안은 식별 가능한 독립적 변동원과 물리 변환 한계를 명시하는 데 초점을 둔다. 함수형 식별 문제와 시간 왜곡 증강의 한계 근거: https://doi.org/10.3150/20-BEJ1267 ; https://doi.org/10.1371/journal.pone.0254841 . TAKT 공정별 실제 A,B, 허용 응답지연과 지속시간 분포: not found.

## 3. ML·프로세스 마이닝·조기 의사결정의 2021–2026 동향

### 3.1 DTW 자체를 반복하지 않고, 학습 목적함수의 개선을 검토

Marco Cuturi & Mathieu Blondel (2017), Soft-DTW: a Differentiable Loss Function for Time-Series, ICML, https://arxiv.org/abs/1703.01541 . Mathieu Blondel, Arthur Mensch, Jean-Philippe Vert (2021), Differentiable Divergences Between Time Series, AISTATS, PMLR 130, 3853–3861, https://proceedings.mlr.press/v130/blondel21a.html ; 원고 https://arxiv.org/abs/2010.08354 .

길이가 n,m인 두 시계열 X,Y의 허용 정렬 경로 W, 경로 비용 C_W=\sum_{(i,j)\in W}c(x_i,y_j)를 두면

$$
S_\gamma(X,Y)=-\gamma\log\sum_W e^{-C_W/\gamma},\qquad
D_\gamma(X,Y)=S_\gamma(X,Y)-\tfrac12 S_\gamma(X,X)-\tfrac12 S_\gamma(Y,Y).
$$

gamma>0은 평활화 온도이며 국소 비용과 같은 단위(고정 척도로 센서값을 무차원화하면 무차원)다. 식은 해당 논문의 soft-DTW 및 수정 divergence 정의다. **확립:** S 자체는 동일 시계열이 가장 가까운 값임을 보장하지 않으며 음수가 될 수 있다. D의 동일 입력 0 성질은 정의에서 나오지만, 모든 입력에 대한 비음수·유일 최솟값 보장은 논문의 특정 ground cost 가정에서 증명되었다. 일반 다변량 제곱 유클리드 비용 및 임의의 공정 마스크로 바꿔도 모든 성질이 그대로 성립한다고 주장하면 안 된다.

**실증:** 저자는 84개 UCR 시계열 분류 데이터에서 최근접 이웃 및 centroid 등을 비교했고 수정 divergence가 원래의 편향된 비용보다 대체로 우수했다고 보고한다. 논문의 데이터별 비교 비율은 accuracy 자체의 비율과 다르다. 우리 작업의 신규 유형 거절률·오검출률·계산시간: not found.

**전이 판단:** 오프라인에서 다수의 반복 배치 대표곡선을 학습할 때 후보이다. 기존 AMS가 템플릿을 직접 최적화하지 않는다면 즉시 넣을 필요 없다. 평활화 비용이 낮다고 해서 새로운 패턴이 아니라는 근거가 되지 않는다. 제약 없는 학습은 승인된 위상보다 더 많이 왜곡할 수 있다. 이 연구의 목적함수와 신규 유형 의사결정 임계값을 별개로 검증한다.

### 3.2 시계열 증강과 자기지도 학습: 불변성은 학습 목표의 가정

Brian Kenji Iwana & Seiichi Uchida (2021), An empirical survey of data augmentation for time series classification with neural networks, PLoS ONE 16(7):e0254841, https://doi.org/10.1371/journal.pone.0254841 ; https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0254841 . 128개 UCR 데이터, 6종 신경망, 12종 증강을 평가했다. 저자 실험에서 window warping은 원 길이의 10% 창을 0.5배 또는 2배로 변형했고, 일부 모델에서 좋은 평균 순위를 기록했다. 반대로 일반적인 time warping, permutation, rotation 등은 성능 저하를 보이는 경우가 있었다. 이 수치는 알고리즘 벤치마크 조건이며 반도체의 허용 변형률이 아니다. 원 논문은 분류 레이블이 유지되는 증강을 전제로 하므로 고장 지속시간을 무단으로 늘리거나 줄이는 증강은 우리 과제에서는 잘못된 학습 신호가 될 수 있다.

Zhihan Yue, Yujing Wang, Juanyong Duan, Tianmeng Yang, Congrui Huang, Yunhai Tong, Bixiong Xu (2022), TS2Vec: Towards Universal Representation of Time Series, AAAI 36(8), 8980–8987, https://doi.org/10.1609/aaai.v36i8.20881 ; 저자 원고 https://arxiv.org/abs/2106.10466 ; 코드 https://github.com/yuezhihan/ts2vec .

**실증/정의**: 시간별 표현을 서로 다른 문맥 증강에서 대조적으로 학습하고 여러 시간 해상도에 계층적으로 적용한다. 대표 temporal contrastive loss(논문 식 1)는

$$
\ell_{i,t}=-\log\frac{\exp(r_{i,t}\cdot r'_{i,t})}
{\sum_{s\in\Omega}\left(\exp(r_{i,t}\cdot r'_{i,s})+
\mathbf 1_{t\ne s}\exp(r_{i,t}\cdot r_{i,s})\right)} .
$$

i는 인스턴스, t,s는 두 문맥이 겹치는 구간 Ω의 샘플 인덱스, r,r'은 같은 원본을 증강한 표현 벡터(무차원), 분자·분모·손실 모두 무차원이다. 다른 인스턴스 대조 손실도 함께 쓴다. 원문에서 같은 타임스탬프가 양성인 것은 동일한 원본의 서로 다른 문맥을 사용하는 설계이다. 따라서 이 논문 자체가 서로 다른 배치의 큰 비선형 위상 차이에 자동으로 불변이라고 주장할 수 없다. 또한 동일 공정 주기가 다른 시간에 재발할 때 이를 음성 쌍으로 취급하면 우리 목적에 반할 수 있다(이 보고서의 추론).

**전이 후보**: 학습 전에 독립 명령 또는 검증된 진행도로 위상을 맞춘 뒤 동일 의미의 시점·구간을 양성 쌍으로 구성한다. 승인된 시간 변형만 양성으로 추가한다. 원값 이상 및 명령 대비 응답지연을 가진 교란은 고장 음성 또는 별도 라벨로 둔다. 검증된 기존 유형의 임베딩 중심/최근접 검색은 후보 생성에만 사용하고, 최종 판단은 사건 계약과 원값 잔차·독립 홀드아웃 거절 점수를 이용한다. 신경망 재학습 없이 적은 수의 표준 궤적을 비교하는 방식이 AMS에 더 적합할 가능성도 같이 시험한다.

### 3.3 시간 시계열 분류 벤치마크는 DTW 이외의 기준을 요구한다

Matthew Middlehurst, Patrick Schäfer, Anthony Bagnall (2024), Bake off redux: a review and experimental evaluation of recent time series classification algorithms, Data Mining and Knowledge Discovery 38, 1958–2031, https://doi.org/10.1007/s10618-024-01022-1 . 112개 동일 길이 UCR 단변량 분류 문제에 30개 재분할을 사용한 비교와 신규 데이터에 대한 비교를 제시한다. 여러 표현 계열(거리, 피처, 구간, shapelet, 사전, 신경망, 조합)을 구분한다. 거리 계열 안에서도 Proximity Forest가 비교된 거리 기반 모델보다 높은 평균 성능을 보였다. 논문의 2024-07-04 correction 표시를 유의하고, 수정된 출판사 본문을 근거로 사용한다.

**전이**: shapelet의 시간 위치와 무관한 존재 여부(짧은 식별 구간)는 공정 시작 시각이 다른 경우 후보 검색에 쓸 수 있다. 예를 들어 정규화된 고정 길이 L인 shapelet s에 대해

$$
d_s(x)=\min_{j=1,\ldots,n-L+1}
\sqrt{\frac1L\sum_{\ell=1}^L(z(x_{j+\ell-1})-z(s_\ell))^2}
$$

라고 정의할 수 있다. n,L은 샘플 수, z는 비교 대상 창과 s에 적용하는 정규화, d_s는 무차원. 이는 논문 §4.4의 슬라이딩 최소 거리 아이디어를 RMS 형태로 쓴 AMS 후보 정의(정확한 스케일은 구현마다 다르다). 공정 내 사건 순서, 동일 shapelet의 재발 횟수, 절대 진폭·응답지연은 별개로 확인한다. 짧은 부분 파형이 같은 상이한 공정은 존재 여부만으로 구별되지 않는다. 해당 벤치마크는 알려진 클래스 전체 분류이므로 미등록 패턴의 거절이나 실시간 검출로 정확도를 전이하지 않는다.

### 3.4 프로세스 마이닝: 사건 순서와 시간의 차이를 비용으로 분리

Víctor Rodríguez-Fernández, Agnieszka Trzcionkowska, Antonio Gonzalez-Pardo, Edyta Brzychczy, Grzegorz J. Nalepa, David Camacho (2021), Conformance Checking for Time-Series-Aware Processes, IEEE Transactions on Industrial Informatics 17(2), 871–881 (online 2020), https://doi.org/10.1109/TII.2020.2977126 ; 저자 연구 그룹 https://grafo.etsii.urjc.es/en/publication/rodriguez-2020-conformance/ .

Neha Rino & Thomas Chatain (2024), Timed alignments with mixed moves, Data & Knowledge Engineering, article 102366, https://doi.org/10.1016/j.datak.2024.102366 . 논문 초록은 시간표시 사건열과 모델을 비교하고, 한 사건의 시간 편집이 후속 사건에 전파되는 경우와 그렇지 않은 경우를 구분한다. 이번 열람에서는 출판사 전문 접근이 제한되어 초록 근거로만 활용한다. 정확한 알고리즘 실행시간·실증 수치: not found.

Sander J.J. Leemans & Artem Polyvyanyy (2023), Stochastic-aware precision and recall measures for conformance checking in process mining, Information Systems, article 102197, https://doi.org/10.1016/j.is.2023.102197 . 출판사 요약은 행동 발생 빈도의 중요성, 14개 성질 및 확률적 precision/recall 측도를 다룬다. 확률적 적합성의 생각은 빈번한 정상과 드문 정상 유형을 구분하는 데 참고하되, 희귀 유형이 곧 고장이라는 결론은 내리지 않는다.

Nesma M. Zaki, Iman M.A. Helal, Ehab E. Hassanein, Ahmed Awad (2026), Validating temporal compliance patterns: A unified approach with MTLf over various data models, Information Systems, article 102623, https://doi.org/10.1016/j.is.2025.102623 (2026년 2월호, DOI 연도 2025). 유한 사건열의 시간 적합성 검사를 다루는 최근 방향이다. 초록 수준만 확인했으며 정확한 연산 정의·벤치마크 수치: not found. 이 논문을 AMS 성능 개선의 직접 근거로 쓰지 않는다.

**AMS 제안**: 명령 사건열 e와 기준 사건열 e*를 별도 정렬한다. 순서가 유효한 사건끼리만 대응을 허용하고, 지연/누락/추가의 비용을 명시한다.

$$
C_{\rm event}(e,e^*)=\min_{\pi\in\Pi}
\left[\sum_{(i,j)\in\pi} w_{ij}|(t_i-t_0)-(t_j^*-t_0^*)|
+\sum_{i\in U_\pi} c_{\rm extra}(e_i)
+\sum_{j\in V_\pi}c_{\rm missing}(e_j^*)\right].
$$

pi는 순서를 보존하는 대응 집합, U,V는 관측 쪽 추가/기준 쪽 누락 사건, t는 초, w는 비용 단위/초, c는 비용 단위. 시간항은 같은 유형이라도 허용 속도에 따라 보정할 수 있으며, 안전 관련 필수 단계 누락은 비용과 별개로 즉시 거절/보류한다. 위 식은 논문들의 개념을 가져온 단순 제안이며 원 논문의 mixed moves 또는 확률적 측도를 그대로 구현하지 않는다. 시간 지연이 후속 명령 전체에 전파된 경우와 단일 응답에만 남은 경우를 따로 기록한다. 형상 거리로 사건 순서를 고칠 수 없다.

### 3.5 의사결정 비용: 더 오래 관측할지, 지금 패턴을 확정할지

Aurélien Renault, Alexis Bondu, Antoine Cornuéjols, Vincent Lemaire (2025), Early Classification of Time Series: A Survey and Benchmark, Transactions on Machine Learning Research, https://openreview.net/forum?id=bcNDYmBiCK ; 공개 원고 https://arxiv.org/abs/2406.18332 ; 코드 https://github.com/ML-EDM/ml_edm . 9개 ECTS 방법을 비교하고 조기 판정의 비용과 분류 정확도를 분리해 평가한다. 비용의 기본 형태(원고 §2)는

$$
L(\hat y,y,t)=C_m(\hat y\mid y)+C_d(t),\qquad
\bar L=\frac{1}{N}\sum_{i=1}^{N}\left[C_m(\hat y_i\mid y_i)+C_d(\hat t_i)\right].
$$

y는 진실 유형, yhat은 예측, t는 판정 시점(원 논문의 이산 시간 인덱스; AMS에서는 초 또는 샘플 중 하나로 명시), N은 평가 인스턴스 수, C_m과 C_d는 공통 비용 단위. 예를 들어 초당 지연 비용 lambda를 쓰면 C_d(t)=lambda t이나, 실제 고장마다 지연 효과가 다를 수 있으므로 고정 선형형을 강제하지 않는다. 분류 비용과 지연 비용의 분리 가능성은 가정이다.

**AMS 설계**: t에서의 현재 최소 오판 기대비용 R_now와 추가 관측 후의 기대비용 R_wait를 비교한다.

$$
R_{\rm now}(t)=\min_{a\in\mathcal A}\mathbb E[C(a,Y)\mid\mathcal I(t)],\quad
R_{\rm wait}(t,\Delta)=C_{\rm delay}(t,\Delta)+\mathbb E[R_{\rm now}(t+\Delta)\mid\mathcal I(t)].
$$

a는 반복/신규 후보/물리 이상/보류 같은 판정(정비 실행 자체는 별도 정책), Delta는 추가 관측 초, Y는 진실 라벨. R_wait와 R_now의 차이가 충분히 양수일 때 지금 판정하는 방식은 1단계 look-ahead 설계안이며, 전체 동적계획의 최적성 보장은 없다. 사용하려면 비용 및 미래 관측 분포를 학습/보정 자료만으로 측정해야 한다. 실제 오판 비용, 지연 손실, 기존 AMS의 판정 시점 분포: not found.

특히 짧은 자체 종료 사건의 패턴 판정이 정확해도 레버가 그 사건을 단축하지 못할 수 있다. 분석 시계열의 관측 시간(시뮬레이션 초)과 실제 계산 예산(벽시계 초)은 다른 단위의 시간이다. 120초 벽시계 예산 중 79초짜리 what-if를 하나 실행하면 명목 잔여 41초라는 산술적 상한이 있지만 다른 단계 비용·I/O를 제외한 값이라 F101 할당 예산이 41초라는 의미가 아니다(사용자 제공 내부 수치). 실제 지연을 계측한다.

## 4. 정량 근거와 전이 가능 범위 (c)

아래 수치들은 원문 표 또는 데이터 제공기관의 실험 조건이다. 어느 것도 바로 TAKT의 파라미터 범위로 채택하지 않는다.

| 분야/논문 (연도, venue) | 보고된 조건·정량 결과 | 분모 및 단위 | 전이 가능/불가 |
|---|---|---|---|
| Chakraborty & Panaretos (2021), Bernoulli | 랭크 1 모형에서 식별 정리; 랭크 2 비식별 반례 | 함수형 공분산/함수 구조, 정확도 아님 | 독립 위상 근거 도입; 다센서의 랭크를 가정하지 않음. https://doi.org/10.3150/20-BEJ1267 |
| Blondel et al. (2021), AISTATS | 84개 분류 데이터에서 divergence 비교 | 데이터셋 수, 알려진 클래스 | 기준 학습 후보; 신규 거절률 not found. https://proceedings.mlr.press/v130/blondel21a.html |
| Iwana & Uchida (2021), PLoS ONE | 128개 데이터×6개 신경망×12개 증강 방법 비교; 창 10%, 시간배율 0.5/2 | 원 길이 비율/시간배율 | 교란 실험 설계 참고, 운영 물리 허용치 아님. https://doi.org/10.1371/journal.pone.0254841 |
| Moreira et al. (2021), Scientific Data | 16명, 7개 속도 1.0–4.0 km/h, 0.5 km/h 간격, 1120 trial; 좌 1120/우 2240 stride; 주기 1001점 | 참가자, 시행, 발별 주기, 샘플/주기 | 실제 속도 변화 검증 가능; 보행 생리의 물리 법칙 전이 불가. https://doi.org/10.1038/s41597-021-00881-3 |
| Ma et al. (2022), IEEE RA-L | 위상 RMSE 비교 방법 대비 75% 감소; 6+1명 사례 | 상대 RMSE 감소, 피험자 | 위상 추정과 속도 조건화; 절대 오차/공장 정확도 not found. https://doi.org/10.1109/LRA.2022.3182536 |
| Yue et al. (2022), AAAI | 공개 저자 원고 표 1의 TS2Vec 평균 Acc. 0.830/0.712, DTW 0.727/0.650 | 각각 125 UCR/29 UEA 데이터셋, 데이터셋 평균 분류 정확도; 표현 차원 320 | 임베딩 후보; 공식 최종 PDF와 수치 일치 여부는 별도 확인 필요, 미등록 거절·반복 FSR not found. https://arxiv.org/abs/2106.10466 ; https://doi.org/10.1609/aaai.v36i8.20881 |
| Losing & Hasenjäger (2022), Scientific Data | 20명, 3경로, 약 9시간; 한 시험 참가자의 heel-strike/toe-off 시간 차이 평균 약 3.5/5.5 ms, 60 Hz | 시험 참가자 1명 해당 오차, 전체 20명과 구분 | 독립 접촉 센서 검증 개념; 오차 수치를 공장 샘플링 간격으로 쓰지 않음. https://doi.org/10.1038/s41597-022-01580-3 |
| van der Zee et al. (2022), Scientific Data | 건강 성인 10명; 속도 0.7–2.0 m/s, 보폭 0.5–1.1 m, 폭 0–0.4 m의 33조건, trial 60 s, 선별 stride 5개/trial | 참여자, 조합, 초, stride | 한 요소의 변형이 다른 변수도 바꾸는 다요인 시험; 반도체 허용치 아님. https://doi.org/10.1038/s41597-022-01817-1 |
| Middlehurst et al. (2024), Data Mining and Knowledge Discovery | 112개 동일 길이 UCR 문제, 30개 재분할의 범주별 비교 | 데이터셋 및 재분할 수 | DTW 단일 기준 고집하지 않음; 폐쇄집합과 신규 거절의 차이. https://doi.org/10.1007/s10618-024-01022-1 |
| Renault et al. (2025), TMLR | 9개 조기 분류 접근의 비교 | 알고리즘 수, 정확도/지연 비용 | 온라인 확정·보류 비교; 실제 공장 비용 not found. https://arxiv.org/abs/2406.18332 |
| Le Goff et al. (2026), Data in Brief | 45명, 속도 0.6–1.6 m/s의 6조건, motion capture 100 Hz/force 1000 Hz(데이터 기술 문서) | 참가자, m/s, samples/s | 독립 속도 홀드아웃, 원시·정규화 자료 비교; 실제 제조 물리 검증 불가. https://doi.org/10.1016/j.dib.2026.112943 ; https://data.mendeley.com/datasets/3dmymnb65h/1 |

최근 2021–2026 문헌에서 실제 반도체 전체 12공정의 정상 위상 이동(초), 배치 지속시간 비율, 센서 허용 이득/오프셋, 온라인 false split/MNR, F101 변경 후의 실제 원인 적중 개선, 120초 시스템 예산 하의 실시간 성능을 직접 입증하는 다기관 실험: not found. 이웃 분야의 수치와 목적함수는 후보 선정과 실험 설계 근거로 제한한다.

## 5. 공개 검증 자료 — 반복 주기 및 의도적 타이밍 변화 (d)

실제 의도적 속도 변화, 인위적 시간 재매핑, 자연 변동의 세 가지를 구별한다. 속도 통제 보행은 실험으로 속도를 변경한 것이지 동일 파형에 수학적으로 동일한 시간 시프트만 주입한 것은 아니다. 양자 모두 필요하다.

| 자료 / 출처 | 반복·경계 라벨·의도적 변형 | 접근 및 이용 조건 | 알려진 한계와 역할 |
|---|---|---|---|
| Moreira, Figueiredo, Fonseca, Vilas-Boas, Santos (2021), Scientific Data 8:103, https://doi.org/10.1038/s41597-021-00881-3 ; 원자료 https://doi.org/10.6084/m9.figshare.c.4923162 | 7개 통제 속도, 1120 trial; 발뒤꿈치 접촉 자동 추출 후 잘못 검출된 경우 수동 교정. 좌/우 stride의 정규화 신호와 실제 StrideTime(초), 참가자·속도·trial ID | 논문 CC BY 4.0, 공개 figshare 컬렉션; 컬렉션 DOI 접근 403으로 개별 원자료 라이선스 원문은 not found, 재배포 전 확인. | 실속도 변화와 반복 주기의 가장 직접적인 후보. 정규화 데이터만 쓰면 원시 타이밍 손실. 속도·부하에 따라 모양도 바뀔 수 있음. |
| van der Zee, Mundinger, Kuo (2022), Scientific Data 9:704, https://doi.org/10.1038/s41597-022-01817-1 ; https://doi.org/10.6084/m9.figshare.c.5897423.v1 | 33개 속도·보폭·폭 실험, 원자료와 품질 좋은 5 stride/trial | 논문 CC BY 4.0; figshare 공개 위치, 원자료별 라이선스 직접 확인 not found. | 일부 조건이 동시에 변경됨. 승인 설정이 동일한 파형의 변환이라는 가정을 별도 평가. |
| Losing, Hasenjäger (2022), Scientific Data 9:473, https://doi.org/10.1038/s41597-022-01580-3 ; https://doi.org/10.6084/m9.figshare.c.5758997.v1 | 평지·램프·계단·방향전환·상호작용 및 보행 모드 라벨; 압력 인솔 기준 heel strike/toe-off. 17 IMU, 동기화 CSV와 라벨 | 논문 CC BY 4.0, 데이터 figshare 공개, 공식 전처리 코드 MIT https://github.com/HRI-EU/multi_modal_gait_database ; 원 데이터 개별 라이선스 not found. | 자연 변동 및 신규 상태 전이(계단 등)를 테스트하는 자료. 모든 접촉 이벤트가 독립 수동 정답은 아니며, 통제된 단순 시간 시프트 데이터 아님. |
| Le Goff, Chorin, Reneaud, Fontaine, Piche (2026), Data in Brief 67:112943, https://doi.org/10.1016/j.dib.2026.112943 ; https://data.mendeley.com/datasets/3dmymnb65h/1 | 45명×6개의 사전 정한 속도, C3D 원자료 및 시간 정규화 gait cycle의 MAT 자료 | Mendeley Data v1, 2026-04-20, CC BY 4.0(제공 페이지에 명시). 코드 https://github.com/LEGOFFL/Code-public-dataset-of-treadmill-walking-at-steady-speeds-in-healthy-individuals | 원시 cycle별 라벨 파일 형식 및 전부의 수동 검증 여부 not found. 건강인·고정 속도 위주; 공장 고장 판정 대용 아님. |
| QT Database v1.0.0, Laguna et al. (1997), Computers in Cardiology 24:673–676, https://doi.org/10.13026/C24K53 ; https://physionet.org/content/qtdb/1.0.0/ | 105개 15분 2-lead 기록, 각각 선택된 약 30–50 beat의 파형 시작/정점/끝. 수동 .q1c, 일부 .q2c 등 | 공개, Open Data Commons Attribution License v1.0. 출처/원 논문 인용 필요. | 선택 심박만 수동 상세 라벨, 두 번째 주석자는 일부 기록. 자연 변동 자료이며 의도적 타이밍 시프트 자체는 not found. |
| ECGSYN v1.0.0, McSharry et al. (2003), IEEE TBME 50(3):289–294, https://physionet.org/content/ecgsyn/1.0.0/ ; https://archive.physionet.org/physiotools/ecgsyn/ | 평균 심박수·RR 변동·파형 타이밍/진폭/폭을 생성 설정으로 조작 가능. 동일 생성 원인에 대한 라벨·시간 변환 로그를 자체 추가 가능 | 공개 코드 GNU GPL; 버전/각 코드 파일의 조건 확인 후 재배포. | 합성 모델, 현재 제공 원시 샘플에 의도적 교란 전후 모든 랜드마크 정답이 포함된 형태인지 not found. 실제 심전도 진단 성능을 의미하지 않음. |

위 자료의 원시 파일 다운로드·전처리 실행은 이번 대화에서 하지 않았다. CC BY 4.0의 조건 https://creativecommons.org/licenses/by/4.0/ ; ODC Attribution https://opendatacommons.org/licenses/by/1-0/ . 논문의 라이선스와 데이터/코드 라이선스를 분리한다. 자료가 공개라는 사실을 상업적 재배포 허가와 동일시하지 않는다. **실제 동일 반도체 배치 쌍의 모든 센서 원자료, 명령 시각, 수동 경계, 정상/신규 라벨 및 독립 의도적 타이밍 이동을 모두 갖춘 공개 자료**: not found.

### 5.1 공개 자료의 의도적 타이밍 교란 프로토콜 (제안, 미실행)

두 축을 사전에 만들어야 한다.

- 실험 속도 조건 축: Moreira의 4.0 km/h 등 원시 기록을 별도 보관하고 다른 속도를 홀드아웃한다. 건강한 같은 보행 범주를 '반복 유형'으로 선언할지, 속도 조건별 유형을 선언할지를 각각 다른 과제로 등록한다.
- 동일 원본의 수학적 변환 축: 원본 시간 좌표 t의 사건 라벨을 함께 변환하고 다른 물리 특징은 유지한다. 예를 들어 승인된 단조 g(t)의 역으로 x'(t')=a x(g^{-1}(t'))+b, t'_e=g(t_e)로 모든 동기화 센서 및 명령 라벨을 같은 변환에 따라 변경한다. g는 시간 단위→시간 단위 매핑, a는 무차원, b는 원 단위. 시간 이동, 전체 속도 변화, 한 구간의 비선형 변형을 각각 별도 실험한다.
- 반대 조건 축: 명령 시각은 고정한 채 응답 채널 하나만 지연, 순서 교환, 단계 누락, 독립 gain 변화, 추가 파형 등을 만들어 신규/물리 이상 거절 대상으로 지정한다. 변환이 '정답을 보존한다'는 것은 실험 계약에서 선언한 것이며 모든 물리 공정에서 성립하지 않는다.

동일 원본의 모든 파생 사본은 반드시 같은 split에 둔다. 원본에서 학습하고 그 변형으로 test를 만드는 누출을 금지한다. 원래 신호에서 직접 지정한 변형 경로 및 경계는 평가 전용이고, 관측할 수 있는 명령 이벤트만 앵커 입력으로 제공한다.

## 6. 재현 가능한 홀드아웃 비교 (e)

### 6.1 이번에 실행한 자체 합성 실험: 관측 명령 앵커의 효과를 격리

기존 보고서는 단계별 DTW를 포함한 합성 테스트를 했다. 이번 비교는 그 결과를 반복하지 않고, **큰 시간 교란을 일으키는 명령의 시각을 관측할 수 있으면 단순 정렬로 해결할 수 있는가? 명령 앵커가 틀리면 어떻게 되는가?**를 별도로 검정한다. 자체 코드, NumPy 2.3.5, 합성 두 센서, 한 완료 cycle에 명령 하나가 있다. 단위는 시간 초, 센서는 임의 동일 단위 a.u., 위상 무차원. 이는 외부 논문 재현이나 공장 측정이 아니다.

생성 조건: 배치 길이 T 및 내부 명령 시각 m=hT (초), 기준 위상 p=0.5에서 명령이 일어나도록 piecewise-linear 진행도를 생성한다. 정상 일반 군은 T∈[8,12]s, h∈[0.43,0.57]; 큰 이동 조건은 T∈[6,14]s, h∈[0.22,0.32] 또는 [0.68,0.78]. 원래 두 센서에 각각 다른 위상의 가우스 펄스를 만들고 공통 gain 0.97–1.03 및 독립 Gaussian 잡음 표준편차 0.02 a.u.를 사용한다. nominal 샘플링은 20 Hz(실제 간격은 끝점을 맞추기 위해 T/round(20T)초). 위 값들은 본 실험을 정의하는 설계 수치이지 반도체 실측값이 아니다.

| 팔 | 기준 궤적 | 스코어 |
|---|---|---|
| B0 uniform (간단 baseline) | 훈련 40개를 전체 시간 비율 t/T 기준 101점에 보간한 평균 | 두 센서 및 101점 전체 RMS |
| B1 anchor (제어 분야 전이 후보) | 훈련 40개를 관측 명령 시각 m에서 위상 0.5가 되게 보간한 평균 | B0와 동일한 RMS, 원 진폭 유지 |

$$
s_b=\sqrt{\frac{1}{101\cdot2}\sum_{\ell=1}^{101}\sum_{d=1}^2
(x_{b,\ell,d}-\mu_{\ell,d}^{train})^2}.
$$

s의 단위는 a.u. (실제 공장 다센서에서는 학습용 고정 물리 척도를 사용). 관측 명령 시각은 정상 조건의 독립 로그라는 생성 가정이며, 응답 센서 정점에 맞춰 앵커를 추정하지 않는다. 임계값은 독립 보정 정상 40개(시드 41–80)의 39번째 오름차순 점수(ceil(41×0.95)=39)로 고정하고 s>q를 거절한다. 동일 점수 정의에서의 순위 임계값이며 이 분포 밖 스트레스 군에 95% 보장이 있다고 주장하지 않는다.

| test 군, 각각 40개 | 진실 계약 및 교란 | B0 거절수 | B1 거절수 |
|---|---|---:|---:|
| normal | 일반 범위 내 정상 반복 | 0/40 | 3/40 |
| shift | 큰 명령 이동, 정상 반복으로 승인 | 40/40 | 0/40 |
| delay | 큰 명령 이동 + 두 번째 센서의 응답 중심만 위상 +0.11 지연 | 40/40 | 40/40 |
| gain | 큰 명령 이동 + 첫 센서 1.25배, 물리 이상 | 40/40 | 40/40 |
| novel | 큰 명령 이동 + 첫 센서 추가 펄스 0.65 a.u.(공통 gain 적용 전) | 40/40 | 40/40 |
| bad_anchor | 정상 파형, 명령 기록 시각 오류 +0.12T | 40/40 | 40/40 |

실제 실행 임계값: B0=0.14434677151459843 a.u., B1=0.07693535679479174 a.u. 훈련 40, 보정 40, 테스트 240(6×40), 320개의 서로 다른 시드. 시드와 계산 코드가 이 결과의 출처이다. 외부 공개 URL: not found(이번 보고서 자체 실행).

$$
FSR=\frac{\#\{\text{승인 반복을 거절}\}}{N_R},\quad
MNR=\frac{\#\{\text{새 유형을 알려진 유형으로 수용}\}}{N_N},\quad
MAR=\frac{\#\{\text{물리 이상을 정상으로 수용}\}}{N_F}.
$$

N_R=80(일반 및 큰 이동 정상 군), N_N=40(novel), N_F=80(delay/gain), 앵커 실패 스트레스 군 N_A=40은 별도. 비율은 0~1, 표에서는 개수/분모로 명시. false split은 운영상 하나의 알려진 유형을 신규/이상 거절한 발생 단위 오류이고 군집 쌍 지표와 다르다. 현재 실험은 주기 경계를 알고 이진 수용/거절만 하므로 복수 유형 매칭, 보류, 발생 검출의 재현율은 측정하지 않는다.

| 집계 | B0 | B1 | 해석 |
|---|---:|---:|---|
| FSR, 승인 정상 | 40/80 | 3/80 | -37/80 = -46.25%p, 합성 조건 한정 |
| MNR | 0/40 | 0/40 | 신규 군은 두 방식 모두 거절 |
| MAR | 0/80 | 0/80 | 물리 이상은 두 방식 모두 거절 |
| 명령 기록 오류 정상 거절률 | 40/40 | 40/40 | 채택 불가 상황 |
| 명령 오류 포함 모든 정상 FSR | 80/120 | 43/120 | 강건한 일반 해법 아님 |

**해석**: 독립 명령 앵커의 정보가 정확하면 큰 정상 시간 차이를 단순한 수식으로 제거할 수 있음을 구성된 조건에서 확인했다. 단, B0가 큰 정상 교란 자체를 항상 거절했기 때문에 그와 같이 이동시킨 고장 군의 0 누락은 진짜 고장 구별 능력이 아니라 이동에 민감해서 얻은 결과일 수 있다. B1의 보정 안 normal에서 3건의 거절이 생겼다는 점도 숨기지 않는다. 명령 앵커 시각 오류가 있으면 B1도 완전히 실패했다. 또한 생성기의 위상 변환을 B1이 정확히 표현하기 때문에 구조적으로 유리한 시험이다. 다른 비선형 시간 변동, 실제 승인 속도에 따른 진폭 변화, 경계 검출 실패 및 여러 유형의 중복은 별도 시험이 필요하다. 기존 F101의 제한 DTW 또는 실제 A0보다 낫다는 결과가 아니다.

#### 실제 실행 코드 (복사하여 재현 가능; 별도 저장소 파일 추가 불필요)

~~~python
import numpy as np
from math import ceil
G=np.linspace(0,1,101)
def make(seed,kind='normal'):
    r=np.random.default_rng(seed)
    T=r.uniform(8,12); h=r.uniform(.43,.57)
    if kind in ('shift','delay','gain','novel','bad_anchor'):
        T=r.uniform(6,14)
        h=r.uniform(.22,.32) if seed%2==0 else r.uniform(.68,.78)
    t=np.linspace(0,T,int(round(20*T))+1)
    p=np.interp(t,[0,h*T,T],[0,.5,1])
    a=r.uniform(.97,1.03)
    shift=.11 if kind=='delay' else 0
    x=np.column_stack((2+np.exp(-((p-.26)/.085)**2),
        3+.8*np.exp(-((p-(.73+shift))/.08)**2)))
    if kind=='gain': x[:,0]*=1.25
    if kind=='novel': x[:,0]+=.65*np.exp(-((p-.80)/.045)**2)
    x=a*x+r.normal(0,.02,x.shape)
    obs=h+(.12 if kind=='bad_anchor' else 0)
    return t,x,obs*T

def features(b,method):
    t,x,m=b
    p=t/t[-1] if method=='uniform' else np.interp(t,[0,m,t[-1]],[0,.5,1])
    return np.column_stack([np.interp(G,p,z) for z in x.T])
M=['uniform','anchor']
train=[make(s) for s in range(1,41)]
cal=[make(s) for s in range(41,81)]
refs={m:np.mean([features(b,m) for b in train],axis=0) for m in M}
def score(b,m):
    return np.sqrt(np.mean((features(b,m)-refs[m])**2))
q={m:sorted(score(b,m) for b in cal)[ceil((len(cal)+1)*.95)-1] for m in M}
print('numpy',np.__version__,'threshold',q)
for j,k in enumerate(['normal','shift','delay','gain','novel','bad_anchor']):
    bs=[make(1000+100*j+i,k) for i in range(40)]
    print(k,[sum(score(b,m)>q[m] for b in bs) for m in M])
~~~

코드 출력(NumPy 2.3.5): normal [0,3]; shift [40,0]; delay [40,40]; gain [40,40]; novel [40,40]; bad_anchor [40,40]. 이 코드의 아이디어 근거: 함수형 식별 연구 https://doi.org/10.3150/20-BEJ1267 ; 위상 조건부 제어 https://doi.org/10.1109/LRA.2022.3182536 ; 명령/응답 시간 계약의 개념 https://doi.org/10.1016/j.datak.2024.102366 . 수치 자체는 위 실행에서 나온 것으로 해당 논문에 없는 수치이다.

### 6.2 공개 자료 및 AMS 실제 비교 계획 (미실행)

다음은 실제 실행에 옮길 수 있도록 분할·판정·교란·기각 기준을 구체화한 제안이다. 기존 webgpt.md의 식각 검증 팔과 병행하고, 기준 A0를 생략하지 않는다.

**공개 홀드아웃 1 — Moreira 속도·참가자 분리.** figshare에서 원자료와 Processed_Data, StrideTime을 확보해 원 파일 경로/해시/참가자 ID/속도/발/시행/경계의 manifest를 만든다. 논문에 나온 ParticipantID 및 속도 구조를 사용한다(https://doi.org/10.1038/s41597-021-00881-3). 실제 ID 목록을 먼저 확인해 정렬된 참가자 16명을 1–10번째 훈련, 11–12번째 보정, 13–16번째 시험으로 할당(연구용 예시, 사용자 승인값 아님). 훈련·보정에는 1.0–3.5 km/h만 사용하고, 시험의 4.0 km/h를 별도 속도 스트레스 사례로 둔다. 훈련 정상 라이브러리를 고정한 후 시험 참가자의 나머지 속도도 새로운 참가자 정상 반복으로 평가한다. 같은 참가자의 양발과 여러 시행을 분할 사이에 섞지 않는다. 누락 trial의 수·정확 분모는 데이터 로드 후 결정하며 현재 not found.

원자료 경계를 확보할 수 있다면 접촉 이벤트를 앵커로 사용하고, 원자료를 101점(연구용 선택)에 정렬하는 방법, 물리 시간 기반 원 신호, 이미 제공된 1001점 처리 자료를 분리하여 비교한다. 1001점 처리된 주기와 StrideTime만 있는 경우 실시간 경계 추정 성능은 채점할 수 없으며 완료 배치 시험으로 표시한다. 합성 변환은 시험 원본에만 적용: p∈[0,1]의 기준 중간점이 0.25 또는 0.75에 오도록 단조 재매핑, 공통 gain 0.95/1.05의 경우 승인 반복, 단일 채널만 위상 +0.1 지연 혹은 gain 1.25인 경우 주입 교란. 정답은 생성 기록으로 정의하며 이런 값이 생리적 고장 또는 실제 반도체 이상에 해당한다고 주장하지 않는다. 모든 시프트 사본은 원본 참가자와 그룹으로 분석한다.

**공개 홀드아웃 2 — NEWBEE 신규 동작.** https://doi.org/10.1038/s41597-022-01580-3 에서 참가자·경로·보행 모드와 접촉 이벤트를 확인한다. 참가자 그룹을 먼저 고정 분할하고, 평지 보행만으로 정상 기준을 학습한 뒤 시험 참가자의 평지와 계단/램프를 구분한다. 이 계약에서 계단/램프를 미등록 동작으로 사전 선언한다. 기록된 속도/전이 상황의 지원 범위, 경계 주석 신뢰도별 성능을 따로 표로 낸다. 실제 모드 분포·실행 성능: not found. 2026 Le Goff 자료는 동일 방법을 외부 속도 검증 세트로 추가할 수 있다(https://data.mendeley.com/datasets/3dmymnb65h/1). 자료별 센서 정의가 다르므로 임베딩을 그대로 공유하기 전 공통 채널·단위를 명시한다.

**TAKT 홀드아웃 — 같은 장비, 다른 승인 조건, 실제 새 유형.**

| 팔 | 적용 내용 |
|---|---|
| A0 | 실제 현재 켜진 AMS 단계 그대로 (상세 구현 not found) |
| A1 | 기존 보고서의 균일 시간 정렬 및 제한 DTW 각각을 재현하고 물리 검사 유지 |
| A2 | 관측 명령 랜드마크 기반 진행도/속도 조건 참조, 명령-응답 지연/실제 지속시간 독립 검사 |
| A3 | A2에 사건열 적합성 검사 추가; 명령 누락·순서 변경에 대응 |
| A4 | A3에 shapelet 혹은 자기지도 표현 후보 탐색 추가(별도 개발 세트에서 고른 한 방법) |
| Ablation | A2에서 명령 오류 주입/앵커 제거, 원 단위 검사 제거, 속도 조건 제거를 각각 시행 |

학습/보정/test를 설비·레시피·시드·원본 배치 그룹 단위로 먼저 고정한다. 첫 대상은 명령과 응답 센서를 구분할 수 있는 장비를 선정 기준으로 정한다(예: 식각 RF ON 및 압력 응답; 실제 로그 존재 여부 not found). 독립 두 번째 사례는 후공정의 다른 기계 동작을 같은 계약으로 평가한다. 인위적 고장 진실값은 평가자가만 본다. 전체 관측 길이가 달라도 온라인 판정은 동일 물리 시각/정보 집합에서 비교하고 완료 판정은 별도 집계한다. 레버 후보는 분석 결과로 정하며 임의 top-N 고정 픽을 사용하지 않는다(프로젝트 설계 원칙). 각 arm의 계산시간 p50/p95 및 전체 what-if 예산 초과 횟수를 기록한다.

**판정 지표**: FSR/MNR/MAR 외에 유형을 제대로 인식하지 못한 반복 발생(미검출·잘못된 유형 매칭·보류 포함) MR, 정상 신규 유형을 물리 고장으로 확정한 비율, 보류율, 발생 단위 recall 및 처음 유효 경고까지 지연(초)을 본다. 이벤트 구간 매칭은 동일 설비/동일 조건 내 일대일 대응을 사용하고 겹침 기준은 결과 보기 전에 정한다. 후보 발생 구간 P, 진실 구간 G에 대해

$$
IoU(P,G)=\frac{|P\cap G|}{|P\cup G|}
$$

에서 길이 |·|는 초, IoU는 무차원. 정확한 IoU 기준은 공정 목적에 따라 사전에 합의하며 임의 산업 표준이라 하지 않는다. 본 검정 정의는 제안이다.

같은 원본 배치의 두 팔을 짝으로 비교하여 \Delta FSR=FSR_A-FSR_{A0}를 계산한다. 반복·파생 사본의 상관 때문에 bootstrap 단위는 원본 참가자/시드/배치 그룹으로 잡는다. 유형별 macro와 전체 micro, 원 분모 및 조건별 결과를 함께 보고한다. 희귀 고장에 대한 상한을 확인하며, 0건 관측이 위험률 0이라는 의미는 아니다. 정확한 비열등 margin·신뢰 수준·표본 크기는 운영 판정 계약에 명시할 때 결정한다. 79초 what-if와 0/81 해결률은 이후 실제 적용에서 별도 지표로 유지한다.

### 6.3 무엇이 이 제안을 기각하는가

다음은 결과를 보기 전에 등록할 실패 조건이다(수치 한계는 사용자가 승인한 값이 없어서 not found).

- 앵커 품질이 불충분하거나 관측 지연이 운영상 제시간에 기록되지 않아 큰 정상 시간 변동의 FSR이 A0보다 개선되지 않는 경우.
- FSR을 개선해도 신규/물리 이상 누락이 합의한 비열등 한계를 넘어 증가하거나, 명령과 응답 지연을 동시 왜곡하여 실제 고장이 정상으로 수용되는 경우.
- 지원되지 않는 상태를 정상으로 수용하거나 보류 증가로 FSR/MNR 개선을 가장하는 경우. 명령 오류와 센서 오류를 독립 주입하여 확인한다.
- 위상 정렬에서 센서별 독립 시간 변환이 필요한데 실제 센서 순서 관계가 사라지는 경우.
- 명령 이벤트 없는 장비에서 앵커가 작동하지 않아 별도 대안도 A0보다 낫지 않은 경우; 전체 적용을 기각하되 지원 장비 조건부 적용은 따로 판단할 수 있다.
- 모형의 변경 전후 전체 계산 및 판정 시간을 측정했을 때 예산을 초과하거나, 실제 설비 조준·원인 분석에 악영향을 준 경우.
- train/cal/test 간 동일 원본 또는 사후 정답·미래 이벤트 누출. 이 경우 모든 성능 비교를 무효로 한다.

근거 개념: 식별 조건 https://doi.org/10.3150/20-BEJ1267 ; 증강 한계 https://doi.org/10.1371/journal.pone.0254841 ; 시간 비용 평가 https://arxiv.org/abs/2406.18332 ; 신규 주기 및 상태 라벨 검증 데이터 https://doi.org/10.1038/s41597-022-01580-3 . 위 기각 규칙은 해당 연구의 표준 합격 기준이 아니라 AMS 운영 설계안이다.

## 7. AMS 도입안, 한계, 최근 동향에 대한 판정

| AMS 칸 | 추가 근거/출력(제안) | 채택 순서 |
|---|---|---|
| 상태 및 정보 구간 | 실제 시간, 관측 도착 시각, 명령 이벤트 ID, 진행도 가능성, 센서 샘플링 간격, 클럭 신뢰도 | 먼저 계측, 행동 변화 없음 |
| 패턴 구별 | 기존/신규 후보/물리 이상/보류, 원 구간, 유형 ID, 명령-응답 시간, 앵커 품질, 형태 비용, 원값 잔차, 사건 누락/추가 | 명령 앵커가 신뢰되는 경우에만 단계적 시험 |
| 정보 구간 재검사 | 변형 전·후 특징, 실제 지속시간 및 시간경로, 정렬 불확실성, 신규 후보 여부 | 정규화가 원인 징후를 지우지 않는지 확인 |
| PCA·순위·원인 | 진행도 조건부 센서 잔차와 원 시간 특징, 검증된 패턴 ID, 보류 상태 | 별도 짝 비교 후 연결 |
| 레버 추천 | 원인 분석이 제시한 후보와 근거, 신뢰도 및 계산 예산 | F101 변화의 실제 원인·레버·해결 영향은 독립 검정 |

가장 우선할 연구는 패턴 알고리즘을 더 복잡하게 만드는 것이 아니라 명령과 응답을 독립적으로 관측할 수 있는지 확인하고, 같은 명령이 속도에 따라 달라져도 정상인지와 동일 명령에 대한 반응 지연이 고장인지 판정 계약을 분리하는 일이다. 그 다음에 보행의 실제 속도 조건 데이터와 자연 보행의 신규 동작, 기존 F101 합성 시험, 이번 합성 앵커 실패 사례를 함께 사용한다.

**확립:** 위상/진폭의 비식별 가능성 및 랭크 1 정리의 가정, soft-DTW 보정 divergence의 특정 비용 조건, 조기 의사결정 비용 정의는 각각 원논문에 있는 근거이다. **조건부 실증:** 보행·의족의 위상 추정, 데이터 증강 비교, 닫힌 클래스 시계열 분류, 보행 이벤트 라벨은 개별 과제 결과이며 직접 제조 성능을 보장하지 않는다. **논쟁적/미확립:** 어떤 학습 표현이 공장의 새로운 모드를 가장 잘 구별하는지, 시간 변환으로 언제 진짜 고장이 가려지는지, AMS의 정보 구간과 PCA 순위에 미치는 영향, 종단 해결률의 변화는 실험 전 not found.

**조사 한계·결정 공개:** 기존 보고서를 읽고 출처가 겹치지 않는 인접 연구에 집중했다. 2021–2026년 표본 연구를 선별한 것이며 체계적 문헌 전수 조사나 메타분석은 아니다. 본문 열람이 제한된 IEEE/Elsevier/OpenReview 일부 페이지는 출판사 초록과 기관 기록 또는 저자 공개 원고만 사용했다(해당 부분에 명시). 공식 최종본과 사전 원고의 일부 수치 차이는 독립 검증 필요. 자료 URL과 이용 조건은 위 표처럼 확인 가능한 범위만 명시했다. 공개 원자료의 실제 다운로드 및 AMS 저장소 코드/실행 로그 분석은 수행하지 않았다. 명령 앵커가 실제로 존재한다는 가정, 합성 생성기·교란 크기·보정 및 분할은 연구 설계로 선택한 것이며 사용자 승인 운영값이 아니다. 실제 AMS A0 비교, 외부 자료 홀드아웃 결과, 통계적 일반화, 레버 해결률 개선은 모두 not found. 명령 앵커 오류 시 발생한 전체 거절 결과를 포함하여 음성 결과를 숨기지 않았다.

## 8. 최종 표 — 이 시각이 우리 사례에서 바꾸는 것 → 원 출처

| 권고 | 지지 근거 URL |
|---|---|
| 위상과 진폭을 센서 유사도만으로 유일하게 분리할 수 있다고 가정하지 말고 독립 명령·진행도 근거를 수집 | https://doi.org/10.3150/20-BEJ1267 ; https://arxiv.org/abs/1702.03556 |
| 진행 위상과 실제 속도/응답 지연을 함께 보존, 명령 앵커 오류 자체를 스트레스 테스트 | https://doi.org/10.1109/LRA.2022.3182536 ; https://doi.org/10.1038/s41597-021-00881-3 ; 본 보고서 §6.1 자체 실행 |
| 파형 정렬과 랜드마크 간격·원 단위 진폭·물리 정상성을 별도 검사 | https://physionet.org/content/qtdb/1.0.0/ ; https://physionet.org/content/ecgsyn/1.0.0/ |
| 학습형 기준은 soft-DTW divergence의 비용 가정을 검토하고, 증강은 승인 변환으로 제한 | https://proceedings.mlr.press/v130/blondel21a.html ; https://doi.org/10.1371/journal.pone.0254841 |
| 표현 학습/shapelet은 후보 검색 팔로 비교하고 폐쇄집합 정확도를 신규 패턴 거절률로 대체하지 않음 | https://doi.org/10.1609/aaai.v36i8.20881 ; https://doi.org/10.1007/s10618-024-01022-1 |
| 사건 순서 및 지연·추가·누락을 형상 거리와 분리한 적합성 검사 도입 | https://doi.org/10.1109/TII.2020.2977126 ; https://doi.org/10.1016/j.datak.2024.102366 ; https://doi.org/10.1016/j.is.2025.102623 |
| 의도적 실제 속도 변화·자연 모드 전이·합성 타이밍 교란을 별도 홀드아웃으로 비교 | https://doi.org/10.1038/s41597-021-00881-3 ; https://doi.org/10.1038/s41597-022-01817-1 ; https://doi.org/10.1038/s41597-022-01580-3 ; https://data.mendeley.com/datasets/3dmymnb65h/1 |
| 반복 오판 감소뿐 아니라 신규 누락·고장 누락·보류·판정 지연 비용을 동시에 판단하고 실패 시 기각 | https://arxiv.org/abs/2406.18332 ; https://doi.org/10.1371/journal.pone.0254841 ; 본 보고서 §6의 자체 실험 및 기각 계약(외부 성능 URL not found) |
