---
id: F102-webgpt-adjacent
question_id: F102
domain: factory-sim
source: webgpt-adjacent
title: 대표 센서를 고른 뒤 고장 신호가 사라지는 조건
origin: research-loop/context/files/01-FACTORY-SIM-BRIEF.md — PCA 대표 센서 단계
---
# F102 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F102 연구보고서 — 정상 주성분의 대표 센서를 넘어, 고장 분리 가능성과 측정 가치로 센서를 선택하는 방법

조사일: 2026-11-29. 대상: TAKT 공장 시뮬레이터 AMS의 PCA 대표 센서 선정 단계. 관점: 이웃 분야의 유사 문제, 2021–2026년 발전, 전이 가능성과 불가능성. 일반 채팅과 웹 검색을 사용했고 Deep Research는 사용하지 않았다.

## 0. 결론과 기존 조사 대비 신규 기여

**조건부 채택: PCA 기반 대표 센서 선정을 정상 구조를 요약하는 후보 생성기로 유지하되, 센서 채택의 최종 기준을 고장 검출뿐 아니라 경쟁하는 고장 설비 간 분리 가능성으로 변경한다.** 이는 이 보고서의 설계 권고이며 TAKT에서 이미 검증된 성능이 아니다.

기존 일반 조사 원문을 GitHub master에서 열람했다. 원본: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F102/webgpt.md (열람 blob SHA bb91424d54b4dac79afc521eee79a99a2184279f, 539행). 기존 문서는 부호 불변 로딩, 부분공간 bootstrap, QR, T²/Q, 에칭 LAM 9600, SECOM, TE, 합성 저분산 반례 등을 다뤘다. 본 문서는 그 내용을 다시 전개하지 않고 다음 신규 근거를 중심으로 보강한다.

| 관점 | 이번 보고서가 추가하는 근거 | AMS에서 바꿀 대상 |
|---|---|---|
| 제어·자동차 엔진 | 구조적 검출성/분리성, 잔차와 원인 서명 | 센서→설비 귀속의 구별 가능성 |
| 구조물 상태감시 | Fisher 정보, 손상 최소 검출 크기, 공간 분해능·오경보 절충 | 저분산 신호 및 유사 원인의 구별 |
| 신호처리·실험설계 | 상관 잡음, A/D/E-optimal 목적, 제약 기반 배치 | 중복이 아닌 조건부 정보량 |
| 반도체 FDC·제조 | 챔버 간 전이 평가, 유압 다중 스트림의 실제 제거 비교 | 상태·설비·고장별 채널 집합과 합집합 |
| 기계학습·경제적 의사결정 | 조건부 상호정보량, 비용이 다른 순차 측정 | 고정 센서 수 대신 검증 기반 예산 |
| 2021–2026 소프트웨어 | PySensors 1.0 계열→2.0 논문, 제약·교체·불확실성 | 오프라인 선정 후보 및 대체 경로 |

각 행의 근거는 아래 절에서 연결한다. 핵심 신규 자료: Krysander & Frisk (2021), https://doi.org/10.1002/9781119882329.ch2 ; Mendler et al. (2022, 2023), https://doi.org/10.1016/j.ymssp.2021.108767 및 https://doi.org/10.1016/j.ymssp.2023.110783 ; Nagata et al. (2022), https://doi.org/10.1109/TSP.2022.3212150 ; Zhu et al. (2023), https://doi.org/10.1109/TSM.2022.3222475 ; Tao et al. (2024), https://doi.org/10.3390/s24020353 ; Gadgil et al. (2024), https://proceedings.iclr.cc/paper_files/paper/2024/hash/9682490bedc064aba8aac1ab3f703507-Abstract-Conference.html ; Karnik et al. (2026), https://doi.org/10.21105/joss.09265 .

근거 수준: **확립** = 수학적 정의/조건부 성질, 공식 데이터 사실. **발표 결과** = 연구자 자신의 특정 실험 결과, 독립 재현은 아님. **관행/후보** = 활용 가능한 설계 방법. **제안** = 본 보고서가 정의한 TAKT 적용 계약. **자체 실험** = 본 채팅에서 실제 실행한 합성 실험. **not found** = 이번 조사에서 수치·조건·접근·재현 증거를 확인하지 못함.

조사 한계: 논문·저자 기관·학회·공식 데이터 페이지를 일반 검색 및 열기로 확인했다. 일부 ScienceDirect/CityU/MDPI/PMC 페이지는 403, 429, CAPTCHA 등으로 열기 실패하여 검색에서 제공된 저자 초록, 출판사 본문/표 발췌, 대체 학술 기록을 사용했다. 공개 데이터 UCI 상세 페이지, arXiv 본문, 학회 및 도구 문서 일부는 직접 열어 읽었다. 접근 제한 문헌은 전문 정독했다고 주장하지 않는다. 논문표의 산술은 재학습과 구별하며, 실제 공개 원시 파일을 이 환경에서 내려받아 모델을 실행한 것은 not found. 아래 합성 비교만 직접 실행했다. 체계적 리뷰나 모든 2026년 논문의 완전한 망라가 아니다.

## 1. (a) 운영상 결정의 재정의 — 검출과 설비 분리는 다른 문제

### 1.1 현재 상황에서 필요한 성과

내부 맥락은 사용자가 제공한 수치 및 프로젝트 자료 01-FACTORY-SIM-BRIEF.md (6–32행)에서 가져왔다. 외부 검증이 아닌 잠정 내부 측정이다. 공개 URL: not found. 62개 pinned moments, 81개 평가 가능 사건에서 검출 59/65, 설비 단일 정답 14/71(복수 허용 42/71), 원인 8/71, 레버 연결 7/71, 해결 0/81. 별도 집계의 최상위 의심 설비 정답은 16/92, 직접 정비한 정답 설비 고장은 5/5 물리적으로 해소. 후보 물리 평가 약 79초, 결정 시간 예산 120초. 소모품은 이미 승인된 정비 때문에 레버가 없는 경우가 있으며, 사람·사건·차량의 단기 이상은 자연 종료되기도 한다. 분모가 다른 내부 숫자를 곱해 전체 조건부 확률을 계산하지 않는다.

따라서 우선 연구할 질문은 '정상 데이터의 대표 채널을 얼마나 잘 남겼나'보다 '선택한 채널만 보아도 서로 다른 설비의 고장 반응을 충분히 구별할 수 있나'이다. 자동차 엔진/제어 분야의 구조적 고장 분리 및 구조물 분야의 손상 위치 추정이 직접 유사 문제다. 출처: Krysander & Frisk (2021), Structural Analysis, https://doi.org/10.1002/9781119882329.ch2 ; Mendler, Döhler, Ventura & Mevel (2023), Mechanical Systems and Signal Processing, 110783, https://doi.org/10.1016/j.ymssp.2023.110783 .

센서 개선으로 후보 물리 평가 79초 자체가 감소하거나 실제 해결 건수가 증가한다는 실측: not found. 이 보고서에서 레버가 없는 사건에 감시 센서를 더 붙이면 문제가 해결된다고 가정하지 않는다.

### 1.2 결정 단위와 입력 정보 계약 (제안)

| 구분 | TAKT/AMS에서의 정의 |
|---|---|
| 선택 단위 | 물리 측정 스트림 ID. 3축 장치의 세 독립 채널, 제어기 설정값, 여러 센서의 파생 특징과 물리 장치 수를 별도 집계 |
| 온라인 관측 | 실행 ID, 설비 ID, 운전 상태/레시피, 결정 시각 t까지의 과거 W초 또는 W틱의 동기화된 자료 |
| 훈련 관측 | 과거 정상 실행과 과거 고장 주입 실행, 알려진 원인·설비·심각도, 신호의 실제 사용 가능 시점 |
| 진단 사건 | 독립 시드 및 실행에 속한 한 고장 주입 사건. 정상 판정 단위는 사전 정의한 비고장 창/정상 실행 |
| 선택 출력 | S(s) 또는 S(s,t): 기본 감시 채널, 분리용 추가 채널, 보호 채널, 대체 채널, 물리 ID 매핑과 비용 |
| 후속 결과 | 사건 검출, 올바른 설비 귀속, 지연, 후보 수, 미지 고장 검출, 오경보, 실제 계산 시간 |
| 정보 제한 | 정답 고장 라벨·종료 시각·미래 웨이퍼 결과는 훈련/사후 채점에만 허용. 실제 선택 시 사용 금지 |

운전 상태 s는 AMS의 off/idle/full power/ramp-up 및 레시피 단계. W는 앞 단계 정보구간 추정의 결과이며 본 비교에서 동결한다. 단위는 초 또는 공장 맵 틱; 이 공장 맵의 틱-초 정확한 변환은 not found. 물리 센서가 읽힌 시각과 분석에서 접근 가능한 시각을 구분한다. 센서를 선택하는 의사결정은 과거 자료를 입력으로 하고 정답 주입 정보를 보지 않는다.

정보 집합을 다음으로 정의한다.

$$
\mathcal I_t=\{s(u),x_j(u),a(u),m_j(u):u\le t\},
$$

$x_j$는 센서 j의 물리량, $a$는 실제 알려진 제어/정비 상태, $m_j$는 관측 가용성, $s$는 운전 상태. $C_S$는 선택된 채널의 행 선택 행렬, $y_t=C_Sx_t$. 과거 오프라인 선택 시 전 채널이 있어도, 시험 시 제외된 채널을 이용한 PCA score·정규화·파생 특징을 온라인 모델에 넣지 않는다. 이 계약은 본 보고서 설계이며 특정 학술 논문이 AMS의 시각 제한을 검증했다는 뜻이 아니다. 순차 특성 선택의 정보 시점 개념 근거: Covert, Qiu, Lu, Kim, White & Lee (2023), ICML, PMLR 202:6424–6447, https://proceedings.mlr.press/v202/covert23a.html .

## 2. (b) 이웃 분야의 방법: 무엇을 가져올 것인가

### 2.1 제어공학: 구조적 검출성·분리성과 AMS fishbone

자동차 엔진처럼 큰 비선형 물리계에서 모든 고장을 데이터 분산으로 판별하기보다 모델의 식과 측정값 사이의 잉여 관계를 활용한다. Krysander & Frisk (2021), Wiley의 Structural Analysis 장에서는 검출성·분리성 평가, 센서 배치 및 잔차 생성기 설계를 구조 분석의 용도로 제시한다. https://doi.org/10.1002/9781119882329.ch2 . Erik Frisk와 Mattias Krysander의 Fault Diagnosis Toolbox는 DAE 구조 분석, 고장 분리성 및 센서 배치, 잔차 코드 생성을 지원하고 자동차 엔진 테스트셀 사례를 공개한다. 공식 문서: https://faultdiagnosistoolbox.github.io/ . 이 도구가 실제 TAKT의 코드와 호환되거나 성능을 보장한다는 증거는 not found.

구조적 접근을 작은 선형 예로 표현하면(아래 식은 적용을 위한 수학적 모델):

$$
x_{t+1}=A_s x_t+B_s u_t+E_s f_t+w_t,\qquad
y_t=C_S x_t+D_S f_t+v_t .
$$

$x_t$는 물리 상태 벡터, $u_t$는 알려진 제어입력, $f_t$는 고장 강도 벡터, $w,v$는 과정/측정 잡음이다. $A_s,B_s,E_s,C_S,D_S$는 해당 운전 상태에 따른 선형화 또는 국소 모형. $A_s$의 고유값과 시간 단위는 이산 시간 정의에 의존한다. 센서가 원래 상태의 일부를 직접 읽지 않는 경우 $C_S$는 실제 측정 행렬의 해당 행을 뜻한다. 정상 동역학으로 예측한 $\widehat y_t$와 측정 차이 $r_t=y_t-\widehat y_t$를 잔차로 정의한다. 잔차 단위는 원래 센서 단위 또는 정규화 후 무차원이다.

잔차 검사 k가 고장 유형 f에 민감할 때 $B_{kf}=1$, 그렇지 않을 때 0인 구조적 서명 행렬을 구축한다. 가능한 단일 고장과 정상 상태에 대한 이상적인 결정론적 이진 모델에서는

- 검출 가능: 열 $B_{:f}$에 적어도 하나의 1이 존재.
- 고장 f,g 분리 가능: 두 열이 서로 다름.
- 한 잔차가 동시에 여러 고장에 민감하다고 그 잔차가 특정 설비의 원인임을 의미하지 않는다.

단, 이진 열의 차이는 모델 가정과 완벽한 잔차 검사하에서의 조건이다. 실제 작은 강도, 지연, 잡음, 복합 고장, 잔차 누락에서는 확률적 검증이 필요하다. 구조적 분리 가능성과 실제 탐지 가능성을 동일시하지 않는다. 출처: 위 Wiley 장 및 Toolbox의 구조 분석 설명, https://faultdiagnosistoolbox.github.io/ .

실무 연결 예: Wang, Sun, Zhang & Ma (2022), Expert Systems with Applications 201, 117080, https://doi.org/10.1016/j.eswa.2022.117080 . 디젤 엔진 윤활계에 bond graph를 이용하여 고장 응답을 분석하고, 집합 분할에 기반한 센서 선정, T²/Q 이상 탐지, 기여도 및 Bayesian network를 결합했다. **AMS와 비슷한 다단계 진단 구조가 존재한다는 발표 근거**이다. 개별 성능 수치, 센서 수의 최적 감소율, 공개 데이터/코드 재현은 not found(접근 가능한 초록 수준).

전이: 설비와 센서의 물리 연결을 기록하는 현재 TAKT 그래프에 '어떤 고장 방향에 어느 잔차가 반응하는가'를 추가한다. 상관 클러스터와 원인 후보 클러스터를 구별한다. 두 설비가 관측상 동일하면 fishbone에서 대체 레버로 간주하기 전에 '분리 불가' 표시를 하며, 실제 유지보수 가능성과는 별도로 판단한다.

### 2.2 구조물 상태감시(SHM): 분산 대신 손상 신호 대 잡음

Mendler, Döhler & Ventura (2022), Mechanical Systems and Signal Processing 170, 108767, https://doi.org/10.1016/j.ymssp.2021.108767 은 진동에서 추출된 Gaussian 근사 특징의 손상 민감도와 불확실성을 고려하는 Fisher 정보 센서 배치법을 수치 모델로 설계하고 실험실 보에서 검증했다. 다음은 그 접근에서 가져온 일반 선형 Gaussian 국소 모델의 유도식이며 원 논문의 특정 식 번호를 그대로 전사한 것이 아니다.

$$
z_S\mid f\sim N(\mu_S(f),\Sigma_S),\quad
H_S=\frac{\partial\mu_S}{\partial f},\quad
J_S=H_S^\top\Sigma_S^{-1}H_S .
$$

$z_S$는 선택된 센서에서 얻은 특징(가능하면 정상 훈련 기준으로 표준화), $f$는 물리적 고장 강도(예: 드리프트 °C, 누설 L/min, 마모율 등), $H_S$는 특징 변화량/고장 단위, $\Sigma_S$는 정상 조건의 특징 공분산. $J_S$는 파라미터 정보 행렬, 원소 단위는 고장 파라미터 단위의 역곱. 공분산이 f에 의존하지 않고 가역인 경우 위 식 성립. 고장 간 단위를 직접 비교하려면 사전 지정한 공학적 강도 $d_f$로 정규화한다. 이는 의사결정상의 효과 크기이며 공개 보편 상수는 not found.

단일 고장 강도 변화 $\delta f$의 검출 정보량:

$$
\lambda_S=\delta f^\top J_S\delta f
=(H_S\delta f)^\top\Sigma_S^{-1}(H_S\delta f).
$$

$\lambda_S$는 무차원 비중심성. 정확한 평균과 공분산이 알려진 m차원 Gaussian 관측에서 정상 기준 제곱 Mahalanobis 통계량은 정상에서 $\chi^2_m$, 평균 이동 고장에서 $\chi^2_m(\lambda_S)$ 분포를 가진다. 가정 하에서 오경보 수준 $\alpha$를 고정한 검출력은

$$
\Pr(\text{alarm}\mid f)=
1-F_{\chi^2_m(\lambda_S)}(q_{1-\alpha}(\chi^2_m)).
$$

$F$는 누적분포, $q$는 분위수. 이는 표준 정규 벡터 제곱합에서 유도된다. 실전에서는 공분산 추정·시간 자기상관·상태 오분류로 분포가 달라지므로 독립 정상 calibration이 필요하다. SHM에서 사용하는 특징별 검출력 분석의 인접 근거: Mendler, Döhler & Grosse (2024), Structural Health Monitoring, https://doi.org/10.1177/14759217231193088 (서지 및 관련 연구 확인; 본문 수치 not found).

낮은 정상 분산의 축도 $H_S\delta f$가 존재하면 큰 $\lambda_S$를 만들 수 있다. 반대로 큰 정상 분산이 고장에 둔감하면 정보량은 적다. 정상 PC를 고르는 대신 '어떤 고장 방향의 신호가 잡음에 비해 큰가'를 측정할 근거다.

**설비 분리로 확장:** 두 고장 f,g의 평균 응답 차를 $\Delta_{fg,S}=\mu_{f,S}-\mu_{g,S}$라 하자.

$$
D^2_{fg}(S)=\Delta_{fg,S}^{\top}\Sigma_S^{-1}\Delta_{fg,S}.
$$

두 Gaussian 클래스가 동일 공분산, 동일 사전확률을 가지면 최적 두 클래스 분류의 오류확률은 $\Phi(-D_{fg}/2)$이다. 이는 log-likelihood ratio가 해당 평균 차 방향의 1차 정규변수임을 이용한 자체 유도이며, 다중 클래스·이분산·비선형·미지 고장에 대한 보장은 아니다. 전체 정상/고장 및 고장/고장 쌍 중 최소 $D^2$가 큰 센서 조합을 평가할 수 있다.

Mendler, Döhler, Ventura & Mevel (2023), Mechanical Systems and Signal Processing, 110783, https://doi.org/10.1016/j.ymssp.2023.110783 은 통계적 손상 위치 판정의 세 가지 성질을 최소 감지 변화, 잘못된 위치의 경보, 위치 분해능으로 분리하고 민감도 벡터에 기반한 클러스터링을 실험실 보에 적용했다. 센서 값의 정상 상관을 묶는 것이 아니라 원인별 응답의 식별 가능성을 묶는 관점이 AMS의 fishbone 단계에 전이된다. 이 논문의 공장 레버 해결률/반도체 직접 효과/원시 검증 파일 공개 조건: not found.

### 2.3 실험설계·신호처리: 상관 잡음과 관측 가능한 방향

Yamada, Saito, Nankai, Nonomura, Asai & Tsubakino (2021), Mechanical Systems and Signal Processing 158, 107619, https://doi.org/10.1016/j.ymssp.2021.107619 은 상관 측정 잡음이 있는 저차원 관측을 위한 greedy Fisher determinant 기반 선택을 연구했다. Nagata, Yamada, Nonomura, Nakai, Saito & Ono (2022), IEEE Transactions on Signal Processing, https://doi.org/10.1109/TSP.2022.3212150 ; 저자 공개 원문 https://arxiv.org/abs/2205.06067 은 상관 잡음 하에서 A-optimal 기준과 block sparsity를 ADMM으로 결합했다. 저차원/저랭크 잡음 모형 및 비동역학 선형 상태 추정의 조건이며, 이 연구 자체가 제조 고장 분류 최적화를 증명한 것은 아니다.

앞 절의 $J_S$에 대응하는 설계 목적(일반 형태, 양의 정부호일 때):

$$
A(S)=\operatorname{tr}(J_S^{-1})\quad(\min),\qquad
D(S)=\log\det J_S\quad(\max),\qquad
E(S)=\lambda_{\min}(J_S)\quad(\max).
$$

A는 평균 추정 불확실성, D는 정보 부피, E는 가장 약한 정보 방향에 대응한다. 변수 스케일을 통일하고, rank 결손을 수치 정규화로 숨기지 않는다. 역행렬에 ridge를 넣었으면 순수 정보가 아니라 사전/정규화가 추가된 수치임을 기록한다. AMS는 알려진 전체 상태를 복원하는 문제와 고장 강도·설비를 추정하는 문제를 분리해 각각의 $H_S$를 둔다.

**상관 센서의 조건부 가치 (수학적 유도).** 기존 선택 S에 센서 j를 추가하며 동일 공분산 Gaussian 평균 이동을 가정하면 Schur complement에 따라

$$
D^2_{fg}(S\cup\{j\})-D^2_{fg}(S)=
\frac{(\Delta_{fg,j}-\Sigma_{jS}\Sigma_S^{-1}\Delta_{fg,S})^2}
{\Sigma_{jj}-\Sigma_{jS}\Sigma_S^{-1}\Sigma_{Sj}} .
$$

분모는 S를 알고도 남는 j의 조건부 잡음 분산(원래 j의 단위 제곱), 분자는 조건부 고장 이동의 제곱, 결과는 무차원. 분모가 양수일 때 성립한다. 거의 0이면 잡음 모형이 정확한지 확인한다. 높은 상관 자체로 중복이라고 판정하지 않고 조건부 고장 신호까지 확인한다. 예를 들어 정상에서 상관이 큰 두 센서의 고장 반응 부호가 반대이면 두 센서 차분이 강력한 식별 정보가 될 수 있다. 반대로 새 센서의 응답이 기존 센서가 이미 설명하는 부분뿐이면 추가 이득이 0이다. 수식은 블록 공분산 역행렬로부터 유도했으며 위 Nagata/Yamada 연구의 상관 잡음 문제 설정과 연결된다.

잡음의 상관과 정상 공정 상태의 공분산은 동일하지 않다. 측정 불확실성, 정상 제어 입력 변화, 레시피 간 차이, 드리프트를 모두 한 $\Sigma$로 섞는 경우 위 Fisher 해석이 달라진다. 정상 운전의 조건부 공분산과 독립 계측 반복으로 추정한 측정 잡음을 분리하는 것을 제안한다. AMS의 측정 잡음 공분산, 표본 수, 계측 정확도 및 노이즈 검증 방법 실측: not found.

### 2.4 통계적 안정성: 부호 문제를 로딩의 유의성 문제로 확장

일반 조사에서 제안한 $P_rP_r^\top$의 대각선은 부호 및 동일 부분공간 기저 회전에 불변인 후보 점수다. 이를 다시 증명하지 않는다. 새 근거는 Rahoma, Imtiaz & Ahmed (2021), Chemical Engineering Science 246, 116890, https://doi.org/10.1016/j.ces.2021.116890 이다. 로딩의 분포를 재표본화 또는 자료 오차 분산으로 추정하고 0 여부를 가설검정하여 sparse 구조를 정하는 두 방법(Bootstrap SPCA, Sparse IPCA)을 CSTH 모의 공정의 고장 감시/진단에서 비교했다. 저자들은 일부 기준법보다 개선을 보고한다. 각 고장별 정확한 검출 수 및 고장 민감도/실물 센서 수, 원시 파일 재실행: not found(전문 접근 제한).

전이 제안: 고정 $|v_{jk}|>c$보다 실행 단위 재표본화에서의 후보 집합 일치도를 기록한다. 개별 PC 부호는 기준 축에 맞추되, 근접 고유값 블록은 회전 자유도가 있으므로 절대 로딩 하나의 유의성을 고집하지 않는다. $\Pi_b=P_bP_b^\top$가 b번째 bootstrap에서 선택된 동일 rank 부분공간 투영일 때, $\operatorname{diag}(\Pi_b)$의 분위수와 신호 집합 단위 선택 빈도를 보조로 사용한다. 이 값은 고장 인과성의 p-value가 아니며, 블록 재표본화와 다중 비교의 교정은 별도 필요하다. 물리 센서별 비영 로딩 합집합으로 센서 수를 세며, 여러 축이 각각 sparse해도 합집합은 클 수 있다. 원 논문의 검정이 TAKT의 비독립 시계열에서 그대로 유효하다는 근거: not found.

### 2.5 운영연구: 전체 쌍의 고장 분리성을 제약으로 둔 측정 비용 최적화

Kulkarni, Terpenny & Prabhu (2021), Sensors 21(19), 6470, https://doi.org/10.3390/s21196470 은 고장-센서 의존 행렬과 군집/선별 방법을 이용해 진단용 센서 선택을 연구했다. 고장 검출 확률, 검출 시간, 고장 허용성, 센서 가치를 선택 항목으로 고려하는 점이 AMS에 관련된다. 발표된 방법의 TAKT 직접 수치: not found.

다음 정수 최적화는 본 보고서의 단순화된 설계안이다. $z_j\in\{0,1\}$는 채널 j 유지 여부, $c_j$는 비용(예: 원/시간, bytes/s, 처리 ms 등 하나의 일관된 단위로 환산). $b_{j,fg}\in\{0,1\}$는 그 채널 자체로 고장 f,g를 구별하는지를 사전 개발 검증에서 정의한 서명이다. 정상은 f=0.

$$
\min_z\sum_j c_jz_j,\qquad
\sum_j b_{j,fg}z_j\ge k_{fg}\quad\forall(f,g)\in\mathcal P,\qquad
z_j=1\quad(j\in\mathcal M).
$$

$\mathcal P$는 구별이 필요한 설비/고장 쌍, $\mathcal M$은 독립 보호 채널, $k_{fg}$는 요구되는 독립 판별 관측의 수. 이 이진 가산 제약은 개별 채널이 판별 단위를 이루는 경우만 적합하다. 상관 센서 두 개의 차분이 있어야 하는 상호작용은 두 채널을 하나의 검사 그룹으로 모델링하고 둘 다 존재할 때만 검사 선택 변수를 활성화한다. 예를 들어 $q_{ij}\le z_i,z_j$, $q_{ij}\ge z_i+z_j-1$. 고장 서명이 강도 및 상태에 따라 달라지면 각 상태 또는 시나리오에 대해 제약을 반복한다.

연속 정보량에 대해서는

$$
\max_{S:\sum_{j\in S}c_j\le B}\min_{s\in\mathcal S,(f,g)\in\mathcal P_s}D^2_{fg,s}(S)
$$

를 후보로 사용한다. B는 비용 예산, $\mathcal S$는 미리 선언된 훈련/개발 운전 조건, $D$는 위 Mahalanobis 분리량. 미지 조건을 임의로 이 집합에 포함하여 검증했다고 주장하지 않는다. 가산성이 없는 상관 잡음 및 max-min의 greedy 최적성은 일반적으로 별도 증명이 필요하므로 작은 그룹은 완전 탐색, 큰 그룹은 greedy+교환 탐색 후 실제 hold-out 비교를 권한다. 수치적으로 정규화된 점수를 과도하게 믿기보다 하한 미달이면 선택을 보류한다. 공장에 보편적인 $B,k_{fg}$: not found.

### 2.6 기계학습·경제학: 정적 선택이 아닌 순차 측정의 가치

Covert et al. (2023), ICML 2023, PMLR 202:6424–6447, https://proceedings.mlr.press/v202/covert23a.html 은 관측한 특성에 조건부인 상호정보량으로 다음 특성을 순차 선택하는 정책의 학습을 제안했다. Gadgil, Covert & Lee (2024), ICLR 2024, https://proceedings.iclr.cc/paper_files/paper/2024/hash/9682490bedc064aba8aac1ab3f703507-Abstract-Conference.html 은 discriminative 추정으로 조건부 상호정보를 구하는 접근과 샘플별 예산, 불균일 측정 비용 등을 연구했다. 경제·운영연구 인접 문제인 Li & Sarkar, Cost-Restricted Feature Selection for Data Acquisition, Management Science, online 2022, https://doi.org/10.1287/mnsc.2022.4551 은 서로 다른 획득 비용을 가진 고객 특성 선택을 연구했다. 이 문헌은 공장 데이터의 성능 증거는 아니다.

분류 목표 F(정상 및 가능한 설비/고장 라벨)에 대해 다음 측정 j의 조건부 정보량은

$$
I(F;X_j\mid X_S=x_S)
=H(F\mid x_S)-\mathbb E_{X_j\mid x_S}[H(F\mid x_S,X_j)].
$$

$H$는 entropy, $\log_2$ 사용 시 bit, 자연로그 사용 시 nat. 현재 측정 집합 S와 실현값 $x_S$에 조건부인 기대 정보 감소량이다. 실제 모든 분포를 안다는 가정은 성립하기 어려우므로 과거 훈련 자료의 모델로 추정하고 시험한다. 값/비용 $I/c_j$는 비용이 양수일 때 쓸 수 있는 단순 후보이며 전역 최적성 보장이 아니다.

경제적 의사결정과 결합하는 별도 제안:

$$
R(x_S)=\min_{a\in\mathcal A(x_S)}\sum_f p(f\mid x_S)L(a,f),
$$

$$
V_j(x_S)=R(x_S)-
\mathbb E_{X_j\mid x_S}R(x_S,X_j)-c_j .
$$

$L(a,f)$는 선택 가능한 행동 a의 손실(비용 단위), $\mathcal A$는 당시 가능한 진단/조치/보류 집합, $p$는 사후확률, $c_j$는 추가 조회·처리의 동일 단위 비용. 정보가 불확실하면 $V_j$도 불확실하다. 손실에는 잘못된 설비 정비의 비용과 미조치 손실을 포함하되 알려지지 않은 비용을 숫자로 추정하지 않는다. 추가 관측과 실제 물리 what-if의 가치는 분리한다.

AMS 전이: 기본 대표 경로를 읽고, 설비 후보들이 가까울 때 고장 분리용 채널을 추가로 조회한다. 단 현재 공장 시뮬레이터는 모든 센서 로그가 생성될 수 있으므로 '측정 획득 비용 절약'과 '이미 수집된 로그의 조회/특징 계산 비용 절약'을 구분해야 한다. 과거에 기록하지 않은 센서의 값을 소급해서 조회할 수 없으면 이 방식은 적용되지 않는다. 79초 개입 평가에 동일한 순차 특성 선택의 실측 절약률: not found. 먼저 결정에 필요한 후보의 사후순위에 개선이 있는지 확인한다. 항상 추가 조회하는 정책과 비교하며 보류도 출력한다.

### 2.7 최근 도구화 — 2021, 2025–2026 PySensors

de Silva, Manohar, Clark, B. W. Brunton, Kutz & S. L. Brunton (2021), Journal of Open Source Software 6(58), 2828, https://doi.org/10.21105/joss.02828 ; https://arxiv.org/abs/2102.13476 은 복원용 SSPOR과 분류용 SSPOC을 패키지로 제공했다. 공식 API/예제: https://python-sensors.readthedocs.io/en/latest/index.html ; 코드: https://github.com/dynamicslab/pysensors . 서로 다른 기저(원 측정, SVD/PCA, 랜덤 투영, 사용자 기저)를 이용한 선택기를 비교하기 위한 실용적인 참조다.

2025년 저자 사전출판 https://arxiv.org/abs/2509.08017 의 정식 출판은 Karnik, Bhangale, Abdo, Klishin, Cogliati, B. W. Brunton, Kutz, S. L. Brunton & Manohar (2026-02-17), JOSS 11(118), 9265, https://doi.org/10.21105/joss.09265 이다. 2.0에서는 공간 제약, 사전 지정 위치 및 최소 거리, 사용자 기저, 교체에 대한 센서 상호작용 탐색과 노이즈 기반 불확실성 시각화 등을 확장했다. 2025 preprint와 2026 논문을 두 개 독립 검증으로 세지 않는다. JOSS 논문 라이선스는 공식 페이지에 CC BY 4.0으로 표시되어 있다: https://joss.theoj.org/papers/10.21105/joss.09265 . 코드 라이선스와 특정 설치 버전의 종속성/보안 검토는 이번 조사에서 별도 확정하지 않음(not found).

TAKT에 가져올 것은 Python 연구용 비교기, 기저 교체, 보호 채널 및 대체 센서 집합 제약이다. 지리적 위치 제약을 그대로 쓰기보다 공정·설비·물리량 그룹으로 바꾼다. 패키지를 생산 AMS에 직접 통합해야 한다거나 PCA 기저의 복원 최적성이 설비 귀속 최적성과 같다는 주장은 하지 않는다. 실제 TAKT 데이터에서의 패키지 성능, TS 엔진과의 연동 비용: not found.

## 3. (c) 2021–2026 동향 및 실증 수치: 어떤 분모인가

### 3.1 신규 반도체 직접 연결 — 챔버 전이

Zhu, Jia, Li, Xie, Li & Lee (2023), IEEE Transactions on Semiconductor Manufacturing 36(1), 68–77 (online 2022-11-16), Cross-chamber Data Transferability Evaluation for Fault Detection and Classification in Semiconductor Manufacturing, https://doi.org/10.1109/TSM.2022.3222475 ; 저자 기관 기록 https://scholars.cityu.edu.hk/en/publications/cross-chamber-data-transferability-evaluation-for-fault-detection/ .

연구는 Time Series Alignment Kernel(TSAK)과 Multidomain Discriminant Analysis(MDA)를 결합하여 챔버 간 공통 특징을 구하고, 라벨이 있는 양품/불량의 Fisher ratio를 센서별로 계산한 뒤 RFE로 중요한 채널을 선별했다. 두 실제 생산라인 공개 데이터로 검증했다고 발표한다. 신규 챔버의 성능 수치, 정확한 데이터 명칭과 다운로드 파일·라이선스, 물리 센서별 ablation 표 및 라벨 수: not found(확인 가능한 기관 초록에는 없음; 전문 접근 제한).

적용용 단순화된 두 클래스 Fisher ratio(원문 정확한 MDA 식의 전사가 아님):

$$
F_j=\frac{(\bar z_{j,\mathrm{bad}}-\bar z_{j,\mathrm{good}})^2}
{s^2_{j,\mathrm{bad}}+s^2_{j,\mathrm{good}}}.
$$

분자는 두 클래스 특징 평균 차 제곱, 분모는 클래스 내 분산의 합, 결과 무차원. 분모가 0이면 별도 처리한다. 다중 고장 설비는 양품/불량 두 클래스 대신 설비 쌍·원인 쌍으로 평가하고, 단순 univariate Fisher ratio는 상관·상호작용을 반영하지 못하므로 앞 절의 다변량 기준과 비교한다. 챔버 간 분포 불변 특징만 쓰면 챔버별 특수 고장 정보가 유실될 수 있으므로 leave-one-chamber-out 및 미지 고장 hold-out을 따로 둔다. 웨이퍼 종료 뒤 관측되는 라벨과 실시간 경보를 구분한다.

### 3.2 2024 유압: 동일 다중 센서 시험의 축소 모델과 전체 모델

Tao, Jia, X. Wang & L. Wang (2024), Sensors 24(2), 353, https://doi.org/10.3390/s24020353 ; 출판사 본문/표 https://www.mdpi.com/1424-8220/24/2/353 ; PMC 원문 표 8, 9 https://pmc.ncbi.nlm.nih.gov/articles/PMC10819953/ .

공개 유압 시험(Case II)에서 다중 센서 CNN으로 특징을 학습하고 RF 점수로 채널을 선별한 후, 줄인 입력으로 CNN을 미세 조정했다. 논문 Table 8의 같은 계열 비교 기준은 동일 hyperparameters의 전 채널 traditional CNN, Table 9는 선택한 채널 ID이다. 아래 표는 원 논문의 수치와 ID를 취하여 채널 수/합집합 및 차이를 자체 계산한 것이다. 소수점으로 보고된 accuracy는 전체 클래스 판정 정확도이고 고장 양성 recall이 아니다.

| 대상 | 전 채널 CNN accuracy (%) | 축소 MS-CNN accuracy (%) | 선택 채널 (원 논문 ID) | m/p |
|---|---:|---:|---|---:|
| Cooler | 99.85 | 100.00 | CE, TS4, PS5, CP, PS6, TS1 | 6/17 |
| Valve | 100.00 | 100.00 | PS2, PS1, EPS1, PS3, FS1, SE | 6/17 |
| Pump | 99.85 | 99.94 | SE, FS1, PS3, EPS1, PS1, TS2 | 6/17 |
| Accumulator | 98.95 | 99.96 | PS3, FS1, FS2, TS1, TS4, SE | 6/17 |
| 논문 평균 | 99.66 | 99.98 | 대상별 서로 다른 집합 | 해당 없음 |

위 차이는 0~1.01 percentage points, 4대상 평균 +0.32 pp. 각각의 채널 보존율 6/17 = 35.29%, 제거율 64.71%. **하지만 네 대상 동시 감시를 위한 합집합은 14/17 = 82.35%**, 제거율은 17.65%뿐이다(CE, CP, SE 포함). 대상별 6채널 성능을 하나의 공통 6채널 모델 성능으로 해석하면 안 된다. 원 논문 평균 accuracy 비율 99.98/99.66 ≈ 1.00321는 민감도 보존율이 아니다. 실제 각 고장 양성 검출 분자/분모, 같은 오경보에서의 검출력, 신규 장비 독립 시험, 각 대상의 RFSC: not found. 위 결과만으로 축소 알고리즘이 성능 향상의 원인이라는 인과 결론도 내리지 않는다.

추가로 논문의 별도 Case I(전기 유압 제어 시험)의 Table 4·5는 PCA+SVM 70.15±4.54%, PCA+ANN 78.70±3.41%, MS-CNN 99.40±0.81%, CNN-2 98.30±1.38% test accuracy, 시험 계산 시간 0.27초(MS-CNN) 대 0.39초(CNN-2)를 보고한다. 이는 Case II와 다른 시험이며 PCA 기반 방법과 학습 표현·분류기·선택 방식이 함께 달라진 비교이다. 정확한 독립 실행 수, 시험 시간의 하드웨어/배치당 정규화 분모 및 원 데이터 공개 재현: not found. AMS의 79초 물리 개입 계산에 이 수치를 전이할 근거가 없다.

### 3.3 2020 선행 유압 증거와 최근 연구 비교 (필요한 이전 자료만)

König & Helmi (2020), Sensors 20(11), 3307, https://doi.org/10.3390/s20113307 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7308971/ 은 같은 UCI 유압 데이터에 CNN의 occlusion 기여도 기반 채널 선택을 수행했다. 2021–2026이 본 조사 중심이나, 2024 비교의 독립 선행 자료로만 포함한다.

원 논문의 8절 결과: Valve 3, Cooler 12, Pump 16, Accumulator 9개 후보가 17채널 중 선택됐고 실제 축소 CNN 재훈련은 Valve(PS1–PS3)와 Accumulator(9채널)에 시행됐다. Valve는 전체와 동일 분류 결과를 보고했다. Accumulator 본문은 축소 MCC 0.983 / accuracy 0.993 및 전체 MCC 0.982 / accuracy 0.947로 서술한다. MCC와 accuracy의 표/본문 교차 검증과 정확한 분모를 이번 조사에서 완료하지 못했으므로 이 수치를 핵심 개선량이나 민감도에 사용하지 않는다. 3/17~9/17이라는 재학습 대상의 입력 수는 특정 유압 과제 사례이며 다른 공장에 보편적인 절감률로 전이 불가. Cooler/Pump의 후보 수는 실제 축소 재학습의 결과와 구분한다.

2024 논문의 대상별 6개와 2020 연구의 서로 다른 후보 수는 같은 데이터라도 선택기, 과제, 임계치가 바뀌면 선택 집합이 달라진다는 사례다. 단, 두 연구의 독립 훈련/시험 구성이 같다는 증거는 not found; 선택률 차이에 통계적 우위를 부여하지 않는다. 자료 공개 여부와 실험 분모는 아래 4절 참조.

### 3.4 최근 다른 산업의 안전성·전이 벤치마크

Geng, Zheng, He, Zhao & Yu (2026-09-19), Sensors 26(18), 5923, https://doi.org/10.3390/s26185923 ; https://www.mdpi.com/1424-8220/26/18/5923 은 액체 로켓 엔진 진단을 정확도, 센서 정보, 장치 간 일반화, 데이터 효율로 평가한 연구이다. RF 센서 순위는 훈련에서 계산하고 선택 센서만 재훈련하는 ablation을 수행한다. 출판사의 보고 수치: 전체 19개 관측에서 accuracy 89.15%, 상위 5개 관측에서 87.62%, 차이 −1.53 pp. 보존 accuracy 87.62/89.15 ≈ 98.28%, 채널 비율 5/19 ≈ 26.32%. 정확도 보존과 특정 위험 고장 recall은 다른 값이다. 저자 데이터 공개 안내: https://github.com/gmy2013/A-Multi-Dimensional-Benchmark-of-Fault-Diagnosis-Methods-for-Liquid-Rocket-Engines ; 실제 다운로드·라이선스·독립 재현·고장별 sensitivity: not found. 반도체에 로켓의 구체적 파라미터를 가져오지 않고, 순위와 실제 제거 재훈련을 분리하고 장치 간 홀드아웃을 두는 평가 설계만 가져온다.

### 3.5 연도별 변화 및 판정

| 시기 | 신규 근거 | 확립/발표/전이 판정 |
|---|---|---|
| 2021 | 상관 잡음 greedy, bootstrap SPCA, PySensors, 고장-센서 의존 행렬 | 잡음/안정성/비용을 다루는 방법 후보; 정상 분산을 넘어야 할 근거 |
| 2022 | SHM Fisher 손상 탐지, ADMM 상관 잡음, 디젤 엔진 결합 진단, 반도체 챔버 전이 논문 online | 수치/실험 특정 조건에서 발표; TAKT 성능 not found |
| 2023 | 손상 localizability, ICML 조건부 MI, 챔버 전이 정식 출판 | 탐지와 위치 판정 분리 및 다른 장비 검증을 추가 |
| 2024 | MS-CNN 유압 축소 비교, ICLR 불균일 예산 동적 선택 | 특정 데이터의 축소 성과 및 순차 조회 방법 |
| 2025 | PySensors 2.0 preprint, 제약/교체/불확실성 | 2026 논문의 선행 공개이며 독립 표본 아님 |
| 2026 | PySensors 2.0 JOSS, 로켓 진단 다차원 ablation | 제약 기반 후보 도구와 검증 계약; 제조 현장 성과로 직접 일반화 금지 |

각 행 출처는 위 2.2–2.7 및 3.1–3.4의 논문 URL. 공통적 방향은 단일 분산 점수에서 목적별 성능, 비용·잡음·상태 변화, 독립 검증을 함께 다루는 것이다(이 보고서의 해석). 2021–2026 동안 모든 분야에 하나의 알고리즘이 승리했다는 메타분석: not found.

## 4. (d) 공개 다중 스트림 검증 재료 및 접근 조건

### 4.1 신규 1순위 — UCI hydraulic condition monitoring

Helwig, Pignanelli & Schütze (2015), Condition Monitoring of Hydraulic Systems [Dataset], UCI Machine Learning Repository (UCI 기증일 2018-04-25), https://doi.org/10.24432/C5CW21 ; 공식 데이터/다운로드/라이선스 https://archive.ics.uci.edu/dataset/447/condition+monitoring+of+hydraulic+systems .

공식 페이지 직접 열람 결과: 2,205개 60초 반복 부하 사이클, 43,680 raw values/cycle, 네 구성품 상태를 중첩하여 여러 강도로 변화. 데이터는 탭 구분 파일이며 각 행이 사이클 번호, 열이 시계열 표본. 공식 설명상 결측 없음. 다운로드 73.1 MB 표기. CC BY 4.0(출처 표시 조건으로 공유 및 수정 가능), https://creativecommons.org/licenses/by/4.0/ . 라이선스는 UCI 자료 기준이며 논문이나 독립 코드의 조건과 구별.

| 스트림 | 수 | 물리 단위 | 샘플링 | 60초당 원시 값 |
|---|---:|---|---:|---:|
| PS1–PS6 압력 | 6 | bar | 100 Hz | 36,000 |
| EPS1 모터 전력 | 1 | W | 100 Hz | 6,000 |
| FS1–FS2 유량 | 2 | L/min | 10 Hz | 1,200 |
| TS1–TS4 온도 | 4 | °C | 1 Hz | 240 |
| VS1 진동 | 1 | mm/s | 1 Hz | 60 |
| CE, CP, SE 가상/효율 스트림 | 3 | %, kW, % | 1 Hz | 180 |
| 합계 | 17 | 혼합 | — | 43,680 |

출처: UCI 공식 페이지 및 Tao et al. (2024) Table 7, https://doi.org/10.3390/s24020353 . 14개 물리 측정 스트림 및 3개 가상 지표로 구분한다. 가상 지표 계산에 필요한 upstream 물리 측정의 정확한 의존성: not found. UCI CP 단위 kW와 König/Helmi의 표 단위 W 표기가 다르므로 원 파일 설명/배율을 별도 확인하기 전 단위 변환을 추정하지 않는다. raw values는 공식 샘플링과 60초에서 자체 계산했다.

| 정답 라벨(profile.txt) | 정상 값 | 열화/고장 값 | 단위 |
|---|---:|---|---|
| Cooler | 100 | 20, 3 | 효율 % |
| Valve | 100 | 90, 80, 73 | 스위칭 상태 % |
| Pump | 0 | 1, 2 | 누설 등급 코드 |
| Accumulator | 130 | 115, 100, 90 | bar |
| Stable flag | 0(안정) | 1(정적 조건에 아직 도달하지 않았을 수 있음) | 코드, 고장 정답과 별개 |

출처: UCI 공식 profile 설명 https://archive.ics.uci.edu/dataset/447/condition+monitoring+of+hydraulic+systems . 이 자료는 동일 장치에서 반복 부하 및 중첩 고장을 실험한 것이므로 네 라벨을 상호배타적 단일 고장으로 변환할 수 없다. 다중 라벨 그대로 유지하거나 단일 고장 사건을 따로 정의해야 한다. 2,205 행은 2,205 독립 장비 수가 아니다.

2024 Table 9 선택의 실제 원시 데이터량을 계산하면:

| 대상 | 채널 수 비율 | 값 수/60초 | 전체 43,680 대비 |
|---|---:|---:|---:|
| Cooler | 6/17 | 12,240 | 28.02% |
| Valve | 6/17 | 24,660 | 56.46% |
| Pump | 6/17 | 18,720 | 42.86% |
| Accumulator | 6/17 | 7,380 | 16.90% |
| 네 대상 합집합 | 14/17 | 37,560 | 85.99% |

원 데이터량 계산에는 가상 채널 출력값만 포함했고, 계산의 입력으로 남아야 하는 물리 센서·메타데이터·압축·네트워크 오버헤드를 포함하지 않았다. 따라서 실제 비용 감소율이 아니라 raw value 수의 산술이다. 출처: UCI 샘플링 표, Tao et al. Table 9, https://pmc.ncbi.nlm.nih.gov/articles/PMC10819953/ . 이 사례는 AMS에서 선택된 물리 채널 수 외에 샘플링률과 채널 합집합을 반드시 계측해야 함을 보여준다.

독립 고장 검출 및 설비 분리, 실제 조치 물리·경제 효과까지 연계된 공개 시험: not found. 현재 환경에서 파일 다운로드/체크섬 및 실제 모델 재훈련: not found.

### 4.2 보조 검증 자료

| 자료 | 무엇을 검증할 수 있나 | 접근·제약 |
|---|---|---|
| 위 UCI 유압 + Tao (2024) + König/Helmi (2020) | 다중 센서 시간 스트림 제거 후 재학습, 고장별 채널 차이, 전 채널 비교 | CC BY 4.0 공식 데이터. 각 논문의 완전한 재현용 split/코드: not found. 동일 시험장치, 부하 반복 |
| Zhu et al. (2023) | 챔버 간 전이 및 채널 RFE | 두 실제 공개 생산 데이터 사용 발표. 정확한 파일·라이선스·ablation 수치: not found. https://doi.org/10.1109/TSM.2022.3222475 |
| 자동차 엔진 Toolbox | 모델 잔차를 통한 분리 가능성 및 실험 데이터 예제 | 공식 사례 https://faultdiagnosistoolbox.github.io/ ; 원시 실험 자료 재배포 조건/AMS 적용 수치: not found |
| Geng et al. (2026) | 순위→축소 재훈련, 장치 간 전이 비교를 설계하는 참조 | 저자 공개 안내 https://github.com/gmy2013/A-Multi-Dimensional-Benchmark-of-Fault-Diagnosis-Methods-for-Liquid-Rocket-Engines ; 원자료 접근/라이선스 미검증; accuracy와 감지 recall 구분 |
| 기존 F102 자료 | 실제 반도체 에칭 계통 비교, SECOM, TE | 기존 문서에 이미 수록. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F102/webgpt.md ; 이 문서에서 반복 분석하지 않음 |

## 5. (e) 재현 가능한 검증 — 고장 민감도/채널과 실제 분리력

### 5.1 지표와 반증 계약

원 F102와 호환되게 검출 민감도를 비고장 오경보 수준을 고정한 사건 단위로 정의하되 이번에는 **검출 및 정확한 설비 분리의 결합 민감도**를 추가한다. 아래는 본 보고서의 정의이다.

$$
d_f(S)=\frac{\sum_{e\in E_f}\mathbf1\{\text{alarm within }W_e\}}{|E_f|},\quad
i_f(S)=\frac{\sum_{e\in E_f}\mathbf1\{\text{alarm within }W_e,\ \widehat{\mathrm{asset}}_e=\mathrm{asset}_e\}}{|E_f|}.
$$

$E_f$는 동결된 고장 f의 사건 집합, $W_e$는 미리 정의된 판정 가능 시간창, $i_f$의 분모에는 미검출도 포함. 추가로 검출 조건부 top-1을 기록하지만 $i_f$와 혼동하지 않는다. Macro $\bar d(S)=|\mathcal F|^{-1}\sum_f d_f(S)$, $\bar i(S)$도 동일. Micro는 모든 사건 합으로 계산하여 원인 불균형이 미치는 효과를 표시한다. 사건당 한 번 평가하고 같은 실행 시드 내 상관은 통계적으로 반영한다.

기준 B가 full 또는 현행 AMS이면 보존율과 채널당 보존 민감도:

$$
R_d(S;B)=\bar d(S)/\bar d(B),\qquad RFSC_d(S;B)=R_d(S;B)/|S|.
$$

동일하게 $R_i$와 $RFSC_i$. 민감도 분모가 0이면 해당 비율은 undefined(not found로 수치 대체하지 않음). 직접 효율 $E_d=\bar d(S)/|S|$는 채널당 검출 민감도이고, 상대 효율 $G_d=RFSC_d(S;B)/(1/|B|)=R_d(S;B)|B|/|S|$. 원시 값/초 또는 비용을 분모로 한 지표는 별도 기록. 측정 채널 합집합으로 세는 지표와 대상별 채널 수를 섞지 않는다.

기각 조건: 사전에 합의된 오경보 한도, 현재 감시 및 전 채널 기준 대비 전체/중요 고장 비열등성, 설비 귀속 및 지연 한도 중 하나라도 실패하면 채널당 효율이 높아져도 채택하지 않는다. hold-out이 신규 고장이라면 해당 고장의 검출 보존 자체를 평가하고 아직 훈련하지 않은 클래스의 정확한 이름 맞히기를 요구하지 않는다. 미지 고장을 알려진 설비에 무조건 귀속하는 정책은 별도 오분류 위험으로 표시한다. 허용 마진은 프로젝트가 지정하지 않았으므로 not found; 본 문서에서 생산용 임계치를 발명하지 않는다.

### 5.2 새 자체 합성 실험: 고장 쌍 분리 기준 vs 정상 PCA

일반 보고서의 기존 합성 실험을 반복하지 않고, 이번에는 다른 목적(서로 다른 설비의 고장 분리)과 다중 클래스 측정 서명을 사용했다. **직접 실행한 결과이며 실제 제조 데이터가 아니다.** 목적은 Fisher 쌍별 정보량이 특정 조건에서 PCA 정상 로딩 선택보다 유리한 이유와 미지 고장 전이 실패를 함께 검증하는 것이다. 방법 근거: Mendler et al. (2022, 2023), https://doi.org/10.1016/j.ymssp.2021.108767 ; https://doi.org/10.1016/j.ymssp.2023.110783 . 모든 수치 및 난수 설정은 본 보고서 자체 선택이다.

설계: 8개 무차원 채널. 정상 공분산은 단위 대각선, 채널 1–4 상호 상관 0.96, 5–6 상관 0.93, 나머지 교차 상관 0. 고장 A/B는 1–4가 동일하게 +0.3 이동하여 정상의 큰 분산 축만 보면 두 고장이 비슷하나, 5–6의 반대 방향 ±0.6 이동에서 구분된다. C는 1–4 동일 +0.3 및 7번 +3.0, D는 학습에 없는 8번 +3.0. 정상 훈련 및 정상 calibration 각 4,000개, 개발 A/B/C 각 1,000개. 시험 정상 4,000개와 A/B/C/D 각각 1,000개를 새 난수로 생성하고 고장 이동은 개발 강도의 80%로 낮췄다. 별도 shift 시험은 1–4 정상 변동 스케일을 1.2배로 변경. 모든 행이 독립인 합성 예제로 실제 시계열 고장 사건을 모사하지 않는다.

비교 팔: full 8채널, 정상 표준화 PCA 상위 2개 PC의 고유값 가중 제곱 로딩 상위 3채널, 개발 정상 및 세 고장 사이 최소 쌍별 $D^2$ 최대 3채널(56개 조합 완전 탐색). 채널 수 3은 이 합성 실험의 비교용이지 AMS 하드코딩 정책이 아니다.

모든 팔에서 같은 종류의 감시 모델: 정상 공분산으로 Mahalanobis 제곱 거리, 정상 calibration 99% 분위수 임계치. 경보 시 알려진 고장 평균 중 Mahalanobis 최소 거리의 클래스를 예측. 공통 종류의 감시기와 동일 목표 오경보를 사용했지만 full 탐지기를 최적으로 튜닝한 비교는 아니다. 데이터 분리 후 생성한 시험 자료를 센서 선택이나 임계치 추정에 사용하지 않는다.

환경: Python 3.13.5, NumPy 2.3.5, OPENBLAS_NUM_THREADS=1, seed 1026. 채널 ID는 1부터 표시. 결과:

| 방법 | 채널 | 최소 개발 쌍별 D² | 시험 정상 FAR | A 검출/귀속 | B 검출/귀속 | C 검출/귀속 | 미지 D 검출 |
|---|---|---:|---:|---|---|---|---:|
| Full | 1–8 | 9.29316 | 33/4000 | 160/158 | 209/203 | 172/164 | 154/1000 |
| PCA loading | 1,2,4 | 0.00253 | 31/4000 | 14/4 | 13/3 | 12/4 | 10/1000 |
| Max-min Fisher | 5,6,7 | 9.08991 | 33/4000 | 291/287 | 332/325 | 273/261 | 5/1000 |

A/B/C의 각 칸은 검출 건수/검출되고 정확한 고장 설비를 선택한 건수이며 각각의 분모는 1,000 사건이다. D는 미학습이므로 검출만 센다. 정상 FAR은 0.775–0.825%로 비슷하나 정확히 일치하지는 않는다.

| 방법 | 알려진 3개 고장 macro d | macro i | d 보존율 vs full | RFSC_d (1/channel) | 직접 효율 d/m |
|---|---:|---:|---:|---:|---:|
| Full | 541/3000 = 0.18033 | 525/3000 = 0.17500 | 1 | 0.125 | 0.02254 |
| PCA loading | 39/3000 = 0.01300 | 11/3000 = 0.00367 | 39/541 ≈ 0.07209 | 0.02403 | 0.00433 |
| Max-min Fisher | 896/3000 = 0.29867 | 873/3000 = 0.29100 | 896/541 ≈ 1.65619 | 0.55206 | 0.09956 |

정확 귀속 보존율은 Fisher 873/525 ≈ 1.663, 채널당 RFSC_i ≈ 0.554. 이 결과는 3개 학습 고장에 한정해 full Mahalanobis의 불필요한 방향이 검출 통계량에 포함되는 영향 및 후보 선택의 목적 차이를 보여준다. 전체 모델에 고장별 matched filter/별도 투영을 허용하면 달라질 수 있으며, 실제 배포에서는 그런 강한 full baseline을 별도로 포함해야 한다.

**반증:** 신규 D에서 Fisher는 5/1000 대 full 154/1000, 보존율 5/154 ≈ 3.25%. 전체 알려진 유형의 검출력이 높아도 새로운 채널 단독 고장을 사실상 놓친다. 이 사례는 비열등성 및 미지 고장 guard의 필요성을 보여준다. D를 포함한 4유형 macro 검출은 full 695/4000 = 0.17375, Fisher 901/4000 = 0.22525로 오히려 좋아 보이지만 D 개별 손실을 숨긴다. 전체 macro나 RFSC만으로 채택하지 않는다.

shift 스트레스 결과(훈련/threshold 재적합 없음):

| 방법 | 정상 경보/4000 | A 검출/귀속 | B 검출/귀속 | C 검출/귀속 | 미지 D 검출/1000 |
|---|---:|---|---|---|---:|
| Full | 160/4000 | 264/260 | 276/268 | 240/229 | 264 |
| PCA loading | 196/4000 | 52/20 | 68/14 | 45/15 | 54 |
| Max-min Fisher | 43/4000 | 333/328 | 320/313 | 285/272 | 10 |

여기서 full 및 PCA의 오경보가 4.0%, 4.9%로 올라가므로 shift에서 동일 실제 FAR의 검출력 비교라고 주장하지 않는다. Fisher가 이 변동의 영향을 적게 받는 것은 의도적으로 1–4번 nuisance 변동만 변경했기 때문이다. 다른 채널에서 분포가 바뀌면 반대 결과가 가능하다. 신규 정상 조건의 FAR를 맞추는 실험은 별도 사전등록이 필요하다.

재현 코드(본 채팅에서 실행한 코드, 설명 주석만 명확화; 외부 데이터 없음):

~~~python
import numpy as np
from itertools import combinations

rng=np.random.default_rng(1026)
p=8; m=3
cov=np.eye(p)
cov[:4,:4]=.96
np.fill_diagonal(cov,1)
cov[4,5]=cov[5,4]=.93
D=np.array([[0]*8,
    [.3,.3,.3,.3,.6,-.6,0,0],
    [.3,.3,.3,.3,-.6,.6,0,0],
    [.3,.3,.3,.3,0,0,3,0]])
Dnew=np.array([0,0,0,0,0,0,0,3.])

def draw(n,d,shift=1.):
    x=rng.multivariate_normal(np.zeros(p),cov,n)
    x[:,:4]*=shift
    return x+d

N=draw(4000,D[0])
CAL=draw(4000,D[0])
DEV=[draw(1000,d) for d in D[1:]]
T0=draw(4000,D[0])
T=[draw(1000,.8*d) for d in D[1:]]
TU=draw(1000,.8*Dnew)
SHIFT0=draw(4000,D[0],1.2)
SHIFT=[draw(1000,.8*d,1.2) for d in D[1:]]
SHIFTU=draw(1000,.8*Dnew,1.2)
mu=N.mean(0)
sd=N.std(0,ddof=1)
R=np.cov((N-mu)/sd,rowvar=False)
lam,U=np.linalg.eigh(R)
score=(U[:,-2:]**2*lam[-2:]).sum(1)
loading=tuple(sorted(np.argsort(-score)[:m]))
V=np.cov(N,rowvar=False)
M=np.vstack([mu,*[a.mean(0) for a in DEV]])

def criterion(S):
    S=list(S)
    A=np.linalg.inv(V[np.ix_(S,S)])
    return min((M[i,S]-M[j,S])@A@(M[i,S]-M[j,S])
               for i,j in combinations(range(4),2))

chosen=max(combinations(range(p),m),key=criterion)
for name,S in [('full',tuple(range(p))),
               ('PCA',loading),('Fisher',chosen)]:
    S=list(S)
    A=np.linalg.inv(V[np.ix_(S,S)])
    cent=M[:,S]
    def q(x):
        e=x[:,S]-cent[0]
        return np.einsum('ni,ij,nj->n',e,A,e)
    h=np.quantile(q(CAL),.99)
    def calc(x,i):
        alarm=q(x)>h
        e=x[:,None,S]-cent[None,1:,:]
        dist=np.einsum('nki,ij,nkj->nk',e,A,e)
        pred=1+dist.argmin(1)
        return int(alarm.sum()),int((alarm&(pred==i)).sum())
    print(name,[j+1 for j in S],criterion(S),
          int((q(T0)>h).sum()),
          [calc(x,i+1) for i,x in enumerate(T)],
          int((q(TU)>h).sum()))
    print("shift",int((q(SHIFT0)>h).sum()),
          [calc(x,i+1) for i,x in enumerate(SHIFT)],
          int((q(SHIFTU)>h).sum()))
~~~

### 5.3 공개 유압 자료에서의 재현 계획 (실제 실행 결과와 구분)

자료: https://archive.ics.uci.edu/dataset/447/condition+monitoring+of+hydraulic+systems . 다운로드 ZIP의 해시, 파일별 raw shape, 센서 단위/샘플링률, profile 행 매핑을 고정한다. 네 고장 상태는 중첩되어 있으므로 각 구성품의 정상/열화 binary sensitivity와 강도별 multiclass, 네 고장 동시 진단을 구분한다.

| 실험 단계 | 사전 등록 내용 |
|---|---|
| Split | 사이클 순서 및 조건별 그룹 확인 후 독립적인 연속 그룹을 개발/시험으로 나눈다. 1,764/441 같은 무작위 행 분할만으로 일반화를 증명하지 않는다. 정확한 독립 실험 session ID: not found; 없다면 연속 블록을 대리 단위로 사용하고 그 한계를 보고 |
| Held-out case A | 완전한 일부 고장 상태 조합을 개발에서 제외해 미학습 조합 시험. 실제 조합별 수와 test 적격성은 profile 확인 후 동결 |
| Held-out case B | stable flag=1의 일부 또는 별도 연속 블록을 시험에 포함, 학습/시험 라벨 혼합과 표본 수 보고. 안정 플래그를 온라인 입력으로 사용하려면 당시 알 수 있다는 증거 필요 |
| 특징 | 먼저 raw 채널만 사용한 고정 과거 창 통계·차분·동적 특징; 60초 전체 종료 분석과 10초/30초 등 부분 창 분석은 별도 과제로 사전 지정. 창 길이 값은 시험 설계 후보이지 문헌 권장치가 아님 |
| Baseline | Full 및 현행 PCA 로딩, QR 후보, 동일 크기 random(여러 고정 seed), Fisher max-min, 물리 residual coverage, 가용하면 동일 CNN 전 채널/축소 비교 |
| Channel budgets | 3~17 등 비교 곡선; 원 논문의 6채널은 참조용. 제약으로 반드시 보호할 채널을 먼저 고정. 가상 CE/CP/SE의 물리 입력 의존성 불명 시 가상 포함/제외 두 팔 |
| Ablation | 각 subset에서 특징과 모델을 다시 적합. 단순히 시험에서 0으로 마스킹하는 실험은 실제 축소 재학습과 별도. 네 구성품 공통 집합으로 재실험 |
| 지표 | component별 검출 recall, 검출+구성품 정답, severity별 recall, macro/micro, 오경보 분모, 채널당 RFSC, raw samples/s, 지연, 계산시간 |
| 검증 | 정상 calibration만으로 threshold를 맞추고 최종 hold-out을 한 번 평가. 쌍 차이의 불확실성은 독립 그룹 단위로 산출 |

각 구성품 감시는 다른 구성품이 고장이어도 해당 구성품이 정상일 때 음성 사례로 세는지 계약한다. 이는 다른 고장을 잘못 그 구성품에 귀속하는 비율을 측정할 수 있다. 네 구성품 모두 정상인 경우의 시스템 수준 FAR도 별도 산출한다. 비교를 위해 샘플링률 정렬이 신호 성분을 손실하지 않는지 점검하고, resampling은 미래 데이터 없이 처리한다. 2024 논문의 accuracy는 이 계약의 검출 민감도를 대체하지 않는다. 원시 파일 다운로드 및 재현 실행: not found. 본 절은 재현 가능성을 위한 계획이다.

### 5.4 TAKT의 다음 시험: sensor-to-equipment 정보 보존

1. **계측만 추가**: 현행 full 센서 로그를 보존한다. 각 이벤트의 선택 집합·경보 및 설비 예측·후단 ranking 후보/레버를 기록. 현행 PCA 알고리즘/센서 예산/전체 채널 매핑은 내부 구현에서 확인 필요(not found).
2. **원인-측정 서명 자료**: 독립 시드에서 설비별 고장 강도 구간 및 상태/레시피를 바꿔 paired 정상-고장 difference를 만든다. 가능한 한 같은 초기 상태와 같은 외생 난수를 사용한다. 상태가 분기하면 단일 대응 tick의 차를 기계적으로 원인 민감도로 취하지 않고 결정 당시 past-only 특징의 분포로 비교한다.
3. **선정 비교**: 현행 규칙, full, PCA/QR 후보, 상관 잡음 보정 및 max-min 고장/설비 분리, 순차 추가 조회를 별도 팔로 둔다. 초기 단계에서 선정 외의 AMS 분석을 동결하여 개선의 원인을 분리한다. 같은 채널 budget과 동일 오경보 목표에서 비교 후 실제 가변 budget Pareto 곡선을 평가한다.
4. **신규 시험**: 기존 62개 시점/81개 사건이 이미 개발에 사용되었는지 불명확하므로 개발용으로 취급. 신규 시드, 신규 고장 강도, 한 설비/레시피 완전 hold-out, 미학습 고장 유형을 마련한다. 시간 창·상태 분류·선택·threshold·ranking 변경은 개발 단계에서 끝낸다.
5. **채택 판정**: paired 사건 분모를 동일하게 하고 독립 시드 그룹 재표본화로 검출 및 귀속 차이의 불확실성을 기록. 중요 고장 개별 손실 및 미지 고장 guard, 오경보·지연·처리시간이 조건을 만족해야 한다. 표본 부족이면 비열등성이 입증되지 않은 것으로 보류한다.

추천 순서: 센서 실제 제거가 아니라 AMS 분석 입력 마스킹 및 재학습부터 실시. 알려진 고장 자료를 쓰지 않는 정상 복원 팔과 과거 고장 라벨을 이용한 분리 팔은 정보 예산 차이를 명시한다. 후속 물리 평가 횟수·정답 설비 직접 정비의 비율은 선정 효과를 확인한 뒤 별도 통합 검증한다. '고장 감지는 성공했지만 구별 불가'일 때의 출력은 원인 확정 대신 관측상 동치인 후보 그룹과 추가로 필요한 채널을 반환한다. 이는 외부 문헌에서 AMS에 적용했을 때의 입증된 효과가 아니라 위 구조 분석 및 SHM, 동적 특성 선택 연구로부터 도출한 설계안이다.

## 6. 적용 불가 범위, 미확인 사항 및 판정

| 항목 | 현재 상태 |
|---|---|
| 정상 PCA 로딩으로부터 고장 분리력을 보장하는 보편적 관계 | not found; 목적함수 자체가 다름 |
| 부호·회전 및 로딩의 불확실성을 고려한 모든 12공정 공통 절단값 | not found |
| 실제 반도체 제조 챔버 간 최근 논문의 정량 채널 ablation/원시 파일 접근 조건 | not found(2023 저자 기관 초록 확인, 전문 접근 제한) |
| 공개 유압 원자료를 이 보고서에서 직접 재훈련한 독립 held-out 결과 | not found; 공식 데이터와 원 논문 표 확인, 산술 재계산만 수행 |
| 공개 유압 논문의 같은 FAR에서의 고장 양성 검출·설비 귀속 sensitivity/정확한 사건 분모 | not found; 보고 accuracy와 별개 |
| 공개 SHM/자동차 연구의 TAKT 동일 조건 성능 | not found |
| 센서 제거에 따른 전체 공장 고장 해결/경제적 개선 수치 | not found |
| 79초 물리 후보 평가 감소량, 센서별 실제 연산/데이터 비용 | not found |
| PySensors 2.0 AMS 성능/통합 비용/특정 코드 라이선스 재검토 | not found |

확립된 부분: 목적별 측정 모델과 Gaussian 가정 아래 정보량·쌍별 분리량의 수학. 발표 수준의 부분: 구조물 보 및 유압 시험 등 논문 결과, 특정 학습 방법의 개선. 아직 논쟁/검증이 필요한 부분: 모델 불완전성, 미지 고장, 새로운 챔버 및 강도에서의 전이, 특징 중요도와 실제 센서 제거의 관계, 경제적 최적성. 합성 실험은 특정 조건의 기계적 예시일 뿐이고 실제 제조 센서 성능의 추정치가 아니다.

이번 보고서에서 사용자에게 별도로 지정받지 않아 정한 선택: 8채널 합성 비교의 분포·고장 방향·seed·3채널 예산·99% 정상 calibration·80% 강도 hold-out 및 1.2배 nuisance shift; 유압에서 제안한 조건 조합/연속 그룹 hold-out과 RFSC_i; 제어 분야의 Fisher/구조적 분리 및 순차 조회를 우선 조사 범위로 선택했다. 합성 full 모델의 제한과 신규 고장 실패를 명시했다. 실제 원시 공개 데이터로 검증하지 못한 것은 그대로 남겼으며 논문 접근 제한으로 얻지 못한 숫자와 라이선스를 추정하지 않았다. 기존 F102의 LAM 에칭·SECOM·TE 및 이미 설명한 PCA 기초는 반복하지 않았다.

**최종 권고:** PCA 대표 센서를 지우거나 특정 수로 고정할 필요가 없다. 정상 요약 경로와 원인 분리 경로를 구분하고, 선택 비용을 절약하면서도 현재 성능 대비 중요 고장·미지 고장·정답 설비의 검출력을 보존하는 검증 계약으로 변경하는 것이 이번 이웃 분야 조사에서 가장 큰 변화다.

## 7. 이번 관점이 TAKT/AMS에 바꾸는 것 → 출처

| 권고 | 직접 지원하는 출처 |
|---|---|
| 정상 분산 기준에서 검출·고장 쌍 분리 가능성까지 목적을 확장 | Krysander & Frisk (2021), https://doi.org/10.1002/9781119882329.ch2 ; Mendler et al. (2022), https://doi.org/10.1016/j.ymssp.2021.108767 |
| 유사 원인을 정상 센서 상관이 아닌 고장 응답과 분해능/오경보로 묶음 | Mendler et al. (2023), https://doi.org/10.1016/j.ymssp.2023.110783 ; Wang et al. (2022), https://doi.org/10.1016/j.eswa.2022.117080 |
| 상관 잡음과 저분산 대비 신호를 Fisher 정보로 평가, 분산 및 부호 안정성을 별도 기록 | Nagata et al. (2022), https://doi.org/10.1109/TSP.2022.3212150 ; Yamada et al. (2021), https://doi.org/10.1016/j.ymssp.2021.107619 ; Rahoma et al. (2021), https://doi.org/10.1016/j.ces.2021.116890 |
| 새 챔버/장비를 hold-out하고 감시 성능뿐 아니라 설비 귀속 민감도 검증 | Zhu et al. (2023), https://doi.org/10.1109/TSM.2022.3222475 ; Geng et al. (2026), https://doi.org/10.3390/s26185923 |
| 제조 다중 스트림에서 채널별/고장별 제거 재학습, 공통 집합과 실제 샘플링 비용 보고 | Tao et al. (2024), https://doi.org/10.3390/s24020353 ; König & Helmi (2020), https://doi.org/10.3390/s20113307 ; Helwig et al., https://doi.org/10.24432/C5CW21 |
| 기본 감시 후 불확실할 때 조건부 정보/비용에 따라 추가 채널 조회 및 보류 | Covert et al. (2023), https://proceedings.mlr.press/v202/covert23a.html ; Gadgil et al. (2024), https://proceedings.iclr.cc/paper_files/paper/2024/hash/9682490bedc064aba8aac1ab3f703507-Abstract-Conference.html ; Li & Sarkar (online 2022), https://doi.org/10.1287/mnsc.2022.4551 |
| 고정 상위 N 금지, 보호·교체·그룹 제약 및 복원/분류의 별도 비교 도구화 | Kulkarni et al. (2021), https://doi.org/10.3390/s21196470 ; de Silva et al. (2021), https://doi.org/10.21105/joss.02828 ; Karnik et al. (2026), https://doi.org/10.21105/joss.09265 |
| RFSC 효율 단독 채택 금지, 미지 고장별 검출 손실과 실제 FAR·정답 설비 손실을 거부 조건으로 둠 | Mendler et al. (2023), https://doi.org/10.1016/j.ymssp.2023.110783 ; Tao et al. (2024), https://doi.org/10.3390/s24020353 ; 본 보고서 §5.1–5.4 자체 정의 및 실제 실행한 합성 비교 |
