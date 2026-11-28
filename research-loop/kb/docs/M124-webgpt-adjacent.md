---
id: M124-webgpt-adjacent
question_id: M124
domain: manufacturing-processes
source: webgpt-adjacent
title: 표면실장의 부품 위치 오차와 후속 공정 경계
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SMT_PLACEMENT 행의 공정 모델·실측 연결 한계
---
# M124 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M124 심화 연구 — 인접 산업에서 가져오는 장착 정밀도 모델과 검증 체계 (2021–2026)

조사일: 2026-11-29. 대상: TAKT 및 공통 물리 엔진의 SMT 부품 장착 어댑터와 재사용 가능한 정밀 조립 모델.

## 0. 연구 범위와 결론

기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M124/webgpt.md (blob 8a5e242d31867c7d80f3c551ae9ca28441457a4d)를 GitHub 플러그인으로 읽었다. 거기서 이미 다룬 IPC-9850A, 장착 좌표 오차의 혼합효과 모델, 장비 카탈로그, SMT 전후 자기정렬 연구, 보류 시험의 기본 설계는 반복하지 않는다. 이번에는 의료영상 좌표정합, 로봇 삽입 조립, 공작기계 계측, 고속 픽앤플레이스 제어, 반도체 다이 접합, 산업 머신비전, 통계적 위험 제어를 탐색했다. 딥리서치는 사용하지 않았다.

**결론: 기존 장착 모델의 랜덤 오차 항 하나를 더 복잡하게 만드는 것보다, 장비의 기억 상태(열·진동·접근 방향), 좌표계 계측 오차, 부품 접촉 상태, 조건부 품질 판정을 분리하는 것이 유리하다.** 네 가지 변화는 본 보고서의 설계 제안이다. 근거: https://doi.org/10.1007/978-3-030-72632-4_8 ; https://doi.org/10.1186/s10033-022-00679-3 ; https://doi.org/10.1017/S0263574721002022 ; https://imapsource.org/api/v1/articles/68205-high-accuracy-pick-and-place-of-multiple-dies-in-parallel-assisted-by-capillary-self-alignment.pdf ; https://doi.org/10.1109/CVPR52733.2024.02141

| 이전 후보 | 채택 수준 | 그대로 가져오면 안 되는 것 |
|---|---|---|
| 의료영상의 FLE/FRE/TRE 구별, 로봇의 독립 목표점 검사 | 계측 어댑터에 우선 채택 | 의료용 3D 정합의 오차 수치 |
| CNC 양방향 접근, 로봇의 열·부하 상태와 진동 모드 | 장착기 상태 모델로 조건부 채택 | 대형 산업 로봇의 mm 단위 보정 계수 |
| 다이 패키징의 액체 포획, 복원 성공/실패 모드 | 리플로 별도 전이의 구조로 채택 | 물 기반 정렬의 시간상수, nm 단위 정확도 |
| 머신비전 IPD/BOP의 알려진 상대 자세와 독립 검증 | 계측 회귀시험 및 데이터 계약 | 일반 산업 부품의 mm 오차를 SMT 합격 기준으로 사용 |
| conformal 예측구간과 계측 판정의 위험 제어 | 데이터 확보 뒤 보조 채택 | 분포 변화가 있는 모든 노즐·부품의 조건부 품질 보증 |

이 표는 문헌을 종합한 설계 선택이다. 각 행의 출처는 아래 해당 절과 마지막 표에 명시한다. 판정 용어: [확립] 수학·계측 원리 또는 정해진 실험조건에서 직접 확인한 결과; [실무] 공식 표준/시험 관행; [조건부] 논문이 주장한 결과이나 다른 장비·공정에 이전 미검증; [제안] 본 보고서의 구현·시험 설계; [not found] 요청한 근거를 이번 공개 검색에서 찾지 못함. 미발견은 부존재의 증거가 아니다.

가정: 평탄한 PCB 위의 수동 칩 부품을 먼저 대상으로 하고, rigid-body XYθ 상태를 사용한다. 다이 접합·금속 가공·배터리 조립은 구조적 공통점을 얻는 이웃 공정이지 SMT와 동일 물성이 아니다. 설계 목표는 공장 이산시간 시뮬레이터가 장착 전에 측정한 설정 및 상태를 사용하여 장착 직후와 리플로 입구의 물리 자세를 예측하는 것이다. 공장 전체의 틱 안에서 세부 물리 사건의 실제 초 단위 이력을 유지하는 방식을 택했다.

## 1. (a) 공정 경계: 인접 산업의 계측 분리법

### 1.1 의료영상에서 배운 기준점 오차의 세 가지 구별

Fitzpatrick, West, Maurer (1998), IEEE Transactions on Medical Imaging 17(5), 694–702, Predicting error in rigid-body point-based registration. https://doi.org/10.1109/42.736021 ; https://pubmed.ncbi.nlm.nih.gov/9874293/

[확립] 이 연구의 중요한 경고는 정합에 사용된 기준점의 적합 오차(FRE)가 작다고 실제 작업 목표점의 오차(TRE)가 작다고 볼 수 없다는 것이다. 기준점 자체의 위치 계측 오차(FLE)와 점 배치도 중요하다. 논문은 의료용 강체 정합을 대상으로 했고, SMT 공정의 표준이 아니다. 2021년 NIST 연구가 제조 로봇의 실작업에서 TRE와 삽입 성공률의 관계를 시험했다(다음 절). https://doi.org/10.1007/978-3-030-72632-4_8

[제안] PCB의 기준 마크를 이용한 강체변환을 추정할 때 다음 세 지표를 모두 저장한다. 두 좌표계의 길이 단위는 m, 결과 보고는 μm로 변환한다.

$$
r_{{\rm FLE},j}=\hat f_j-f_j^{ref},\qquad
{\rm FRE}=\sqrt{\frac{1}{n_f}\sum_{j=1}^{n_f}\|\hat T f_j-z_j\|^2}.
$$

$$
{\rm TRE}(p_i)=\|\hat T p_i-p_i^{ref}\|,\qquad
{\rm RMST}=\sqrt{\frac{1}{n_t}\sum_{i=1}^{n_t}{\rm TRE}(p_i)^2}.
$$

f_j는 설계 기준점, z_j는 기계좌표에서 관측된 기준점, hat T는 추정된 변환, p_i는 적합에 쓰지 않은 검사 목표점, p_i^ref는 독립 계측한 기계좌표, n_f는 적합 기준점 수, n_t는 독립 검사점 수. FLE의 참조 f_j^ref와 추정 hat f_j는 동일한 좌표계에 있어야 한다. 위의 RMS 정의는 이 보고서의 2D 적용 정의다.

[제안/유도] 피듀셜 선택을 단순 개수 문제가 아니라 작업영역의 오차예산 최적화 문제로 정의한다. 선형화된 관측 Jacobian J_j와 검출 오차 공분산 R_j에 대해 독립이며 보정된 관측이라는 가정에서

$$
I=\sum_j J_j^T R_j^{-1}J_j,\qquad
\Sigma_\xi\simeq I^{-1},\qquad
\Sigma_{p_i}\simeq G_i\Sigma_\xi G_i^T.
$$

xi=(t_x,t_y,phi), G_i는 작업점에서의 좌표 변환 Jacobian이다. I는 정보행렬이고 좌표 성분에 따라 단위가 다르다. G_i Σ_xi G_i^T의 XY 원소는 m². 부품별 허용 위치 오차 δ_i(m), 중요도 w_i(무차원)에 대해 기준점 집합 F의 선택 목적을 다음처럼 둘 수 있다.

$$
F^*=\arg\min_F \max_i \frac{w_i\sqrt{\lambda_{\max}(\Sigma_{p_i})}}{\delta_i}.
$$

이는 위 정합 연구를 동기로 한 자체 설계식으로 문헌의 SMT 최적 마크 배치 공식이 아니다. 작업점 허용 오차의 전반적 최악값을 관리하고, 적합 잔차가 작아도 독립 검사점에서 실패할 수 있도록 한다. 마크가 모두 편향되거나 보드가 휘면 이 공분산만으로 정확도를 보장하지 못한다. 출처: https://doi.org/10.1109/42.736021 ; https://www.nist.gov/publications/improving-3d-vision-robot-registration-assembly-tasks

### 1.2 로봇 삽입 조립: 기하적 공차와 성공률을 분리

Cheok, Franaszek, Van Wyk, Marvel (2021), IPAS 2020, IFIP AICT 620, 108–121, Improving Automated Insertion Task in Robotics by Reducing Registration Error. https://doi.org/10.1007/978-3-030-72632-4_8 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=925450

[조건부 실험] NIST는 로봇에 힘센서 피드백 및 탐색 동작을 사용하지 않는 조건에서 RRBC 보정과 일반 좌표정합을 비교했다. 한 회차에서 80개의 구멍 위치를 시험했다(§3–4, Table 1). 고정 각도 조건에서는 실패율 감소가 실험 2에서 약 11배, 더 작은 직경 여유의 실험 3에서는 약 4배였다(§4, Fig.3, §6). 보정으로 목표점 오차가 감소해도 실제 조립 성공률의 개선량은 기계적 여유에 의존한다. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=925450

[제안/기하 유도] 이상적인 평행 원통의 끼워맞춤에서 D_h와 D_p는 구멍/핀 지름(m), 반경 여유 c=(D_h−D_p)/2(m)이다. 2차원 중심 오차 e(m)만 있다면 간섭이 없는 조건은 ||e||≤c이다. 실제 삽입의 마찰·기울기·챔퍼·힘 피드백을 제외한 기준이다.

SMT에서는 같은 원통 식을 가져오지 않고 CAD상의 각 단자 j의 기판 평면 겹침률을 대신 계산한다.

$$
o_j(e)=\frac{\operatorname{Area}(P_j\cap T(e)Q_j)}{\operatorname{Area}(Q_j)},\qquad
o_{\min}=\min_j o_j.
$$

P_j는 해당 패드 영역, Q_j는 부품 단자 영역(면적 m²), T(e)는 장착 자세를 나타내는 강체변환. 분모는 단자 면적이며 o_j는 0~1의 무차원 비율이다. 면적이 0인 기하에는 이 지표를 쓰지 않는다. 패드 기준 분모를 사용할 경우 별개 지표로 표시해야 한다. 임계값 o_req는 제품 도면과 접합 시험에 따라 정해야 하며 보편 수치는 not found. 이 겹침률 자체는 전기적 품질을 보증하지 않는다. 기존 SMT 표준과 공정 경계는 일반 조사 참조: https://www.ipc.org/TOC/IPC-9850A.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M124/webgpt.md

실작업 목표점 검증의 관점에서 공통 엔진은 pose_error와 task_acceptance를 따로 소유해야 한다. 이는 배터리 탭 조립, 금속 핀 삽입, 다이 접합에도 재사용할 수 있는 자료구조이지 공정 간 공차가 같다는 주장이 아니다.

### 1.3 공작기계와 로봇 시험 기준으로 장착 실험 설계

| 인접 기준 | 직접 확인된 역할 | M124로 이전할 측정 |
|---|---|---|
| ISO 9283:1998, 2021년 재확인 | 산업 로봇 성능 기준과 관련 시험 방법. 공식 페이지에서 현행 판본 확인 | 목표 자세·접근 이력·부하별 반복 시험. https://www.iso.org/standard/22244.html |
| ISO 230-2:2014, 2025년 재확인, Amd 1:2016 | 개별 NC 직선·회전축의 위치정확도와 반복성 시험; 반복 계측 및 보정 | 동일 목표에 양방향에서 접근, 위치별 편향 지도. https://www.iso.org/standard/55295.html |
| ISO 230-2 공개 미리보기 §4–5, Annex A | 환경, 워밍업, 시험 프로그램, 불확도 항목 | 냉간/열평형 구간을 분리; 단일 축 시험 결과를 복합 운동 결과로 사용 금지. https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A230%3A-2%3Aed-4%3Av1%3Aen |
| Ulrich & Hillemann (2024), IEEE Transactions on Robotics 40, 573–591 | 로봇 자세 자체가 불확실한 hand-eye calibration; 로봇/카메라 보정의 확률적 처리 | 노즐 카메라와 기판 카메라의 변환을 참값으로 간주하지 않고 독립 교정 불확도를 저장. https://doi.org/10.1109/TRO.2023.3330609 ; https://publikationen.bibliothek.kit.edu/en/1000167305 |

공개 ISO 페이지와 목차에서 범위는 확인했지만 유료 전문의 특정 반복횟수·허용값·수식은 not found. 아래 시험을 표준 인증으로 부르지 않는다. 기존의 SMT 장비 평가 표준과는 상호 보완이며 대체 관계가 아니다.

### 1.4 실측 입력 계약 (a에 대한 추가 항목)

다음은 위 근거를 실제 데이터 취득 계획으로 바꾼 제안이다.

| 측정 대상 | 추가 실험 | 단위/분모 및 경계 |
|---|---|---|
| 피듀셜 | 인증 그리드 반복 관측 → 보정에 쓰지 않은 위치의 TRE 확인; 마크 거리, 방향, 조명별 측정 | μm/축, rad, RMS 검사점 수 n_t; FLE/FRE/TRE 분리 |
| 노즐 반복성 | 고정 헤드/노즐의 반복 픽업·실제 운반·해제, 재장착 전후, 다른 접근 방향 및 냉간/열간; 빈 노즐 영상과 실제 부품의 위치 동시 비교 | μm/축, °, 반복 해제 수; 노즐 카메라의 이미지 반복성과 물리 위치 반복성 구분 |
| 부품 크기 및 변형 | L,W,H, 질량, 단자 외곽, 평탄도, 패드 상대 형상; 픽업 편심을 독립 광학 관측 | mm, mg, μm; 형상과 체결부 마스크는 CAD 실측 버전 |
| 속도 | 축 명령/실제 p(t), v(t), a(t), jerk, 이동종료 시각, 해제까지의 정착시간 t_s; 진동계/고속영상과 공통 시계 | m, m/s, m/s², m/s³, s; CPH는 시간당 성공 수로 별개 |
| 유틸리티 | 모터 전류·전력, 흡착구 차압, 기계 온도와 환경온도, 노즐의 접촉 하중·시간 | A, W, Pa, K, N, s; 소비 에너지와 위치 변화의 관계는 독립 측정 필요 |
| 전후 자세 | release/pre-reflow/post-reflow를 동일 부품 ID와 기준계로 연결 | μm, °, Δt(s); 서로 다른 계측기의 지연과 불확도 기록 |

근거: https://www.iso.org/standard/55295.html ; https://doi.org/10.1186/s10033-022-00679-3 ; https://doi.org/10.1109/TRO.2023.3330609 ; https://imapsource.org/api/v1/articles/68205-high-accuracy-pick-and-place-of-multiple-dies-in-parallel-assisted-by-capillary-self-alignment.pdf

부품 크기·노즐 실제 반복성·속도·전력·진공이 모두 동시에 계측되고 타 장비에서 검증된 SMT 데이터는 not found. 장비 소비전력만으로 정밀도를 직접 계산하지 않는다.

## 2. (b) 장착기 동역학: 제어와 금속가공에서 가져오는 축약식

### 2.1 속도-정밀도 상관에서 잔류진동 상태로

Shan, Li, Liu, Huang (2022), Chinese Journal of Mechanical Engineering 35, article 16, Residual Vibration Reduction of High-Speed Pick-and-Place Parallel Robot Using Input Shaping. https://doi.org/10.1186/s10033-022-00679-3 ; https://link.springer.com/article/10.1186/s10033-022-00679-3

[확립/조건부] 원문 §2의 다자유도 탄성 모델과 모드별 전달함수(Eq.1–5)는 고속 식품·포장 등 픽앤플레이스 장비와 유사한 문제를 다룬다. 가속 후 흔들림이 정착시각까지 남는 기계를 단순 속도-편향 회귀로만 표현하면 입력 궤적의 차이를 놓친다. 원문의 시험에서는 SCARA형 병렬 로봇의 모달 주파수가 작업영역에 따라 달라진다. 아래는 원문의 모달 분해에서 착안한 M124의 별도 축약식이다.

장착 헤드의 작은 탄성 변위 r(m), v_r=dr/dt(m/s), 명령 가속 a_cmd(m/s²)에 대해:

$$
\ddot r+2\zeta\omega_n\dot r+\omega_n^2r=-\Gamma a_{\rm cmd}(t).
$$

omega_n=2π f_n(rad/s), f_n(Hz), zeta(무차원 감쇠비), Γ(무차원 모드 참여계수). 회전축을 모델링할 때 r 대신 rad, 가속도 대신 rad/s²를 사용하며 별개의 Γ, omega_n을 식별한다. 이 식은 기준운동에서의 관성 가속 입력으로 표현한 자체 1모드 선형 근사다.

$$
s=[r,v_r]^T,\quad A=\begin{bmatrix}0&1\\-\omega_n^2&-2\zeta\omega_n\end{bmatrix},\quad B=[0,-\Gamma]^T.
$$

$$
s_{k+1}=\exp(Ah)s_k+\left(\int_0^h\exp(Au)du\right)B\,a_{{\rm cmd},k}.
$$

h(s)는 물리적 적분 간격. 입력이 해당 구간에서 일정하고 파라미터가 고정되어 있을 때 정확한 상태전이다. 실제 헤드 해제시각에서 r(t_release)를 평가해 장착 오차의 동적 성분으로 넣는다. 공장 거시 틱의 길이를 진동 적분 간격으로 그대로 쓰면 사건 순서·위상을 잃을 수 있으므로, 미세 사건 시각 또는 해석 상태전이를 사용한다.

명령 가속이 종료된 후 0<ζ<1이고 계수가 일정하면 자유 진동의 변위 포락선은

$$
|r(t_s)|\le A_0 e^{-\zeta\omega_nt_s},\qquad
t_s\ge \max\left(0,\frac{\ln(A_0/\delta_{\rm dyn})}{\zeta\omega_n}\right).
$$

A_0는 초기 변위 진폭의 포락선 상수(m), δ_dyn은 사전에 배정한 동적 오차 허용량(m). A_0=0인 경우 t_s=0으로 정의한다. 실제 동적 오차의 허용량은 제품별이며 not found. 이 식은 단일 감쇠모드 유도이고 고차 모드, 접촉 충격, 비선형 마찰에서 유효하지 않다.

[제안] 입력 shaping을 하나의 레버로 둔다.

$$
a_{\rm shaped}(t)=\sum_{\ell=1}^m A_\ell a_{\rm cmd}(t-t_\ell),\quad \sum_\ell A_\ell=1.
$$

A_l은 무차원 가중치, t_l(s)는 지연, m은 임펄스 개수. 원문의 명령 convolution(Eq.5)을 가속 입력에 적용한 표현이다. 제어기가 해당 기능을 실제로 지원할 때만 실행 가능한 레버로 등록하고 최대 지연을 작업시간에 반영한다. https://doi.org/10.1186/s10033-022-00679-3

### 2.2 열 기억과 방향성: 공정 재시작 직후는 정상 상태와 다르다

Thermal drift and backlash issues for industrial robots positioning performance, Robotica 40(9), 2933–2952 (2022). https://doi.org/10.1017/S0263574721002022 ; https://www.cambridge.org/core/journals/robotica/article/thermal-drift-and-backlash-issues-for-industrial-robots-positioning-performance/CA61F6B8E9BF7D56437FA386F9BBC9F0

[조건부] 6.5시간 직선 궤적의 레이저 추적 계측을 통해 열 상태 및 백래시의 영향을 관측했다. 발행사 초록에서 열 안정 상태의 순방향 평균 정확도 1.39→0.06 mm, 양방향 백래시 보정 후 1.53→0.07 mm를 보고한다. 전문 재열람은 타임아웃이어서 저자명·계수표 및 자세별 원시 이력은 이번 조사에서 not found. 이 수치의 SMT 전용성은 없다.

[조건부] Khirani, Slamani, Bonev, Stepanenko, Tahan, Louhichi, Alawad (2026), Measurement, Cost-effective metrological evaluation and statistical modeling of thermal and payload effects on industrial robot repeatability, article 121565. https://doi.org/10.1016/j.measurement.2026.121565 ; https://www.sciencedirect.com/science/article/pii/S0263224126012741

FANUC LR Mate 200iD와 KUKA KR 6 R700 Sixx의 워밍업·부하·자세를 바꾸어 조건마다 300회 계측한 연구이다. 저자 초록에서 4시간 워밍업 뒤 반복성 산포의 감소(각각 0.27→0.005 mm 미만, 0.15→0.004 mm 미만)를 보고했다. 두 로봇의 부하 민감도는 달랐다. 상세 산포 정의 및 측정기 불확도/원시 수치표는 전문 접근 제한으로 not found. 2026년 결과도 전용 SMT 계수로 쓰지 않는다.

[제안/유도] 헤드 온도 T_h(K), 주변온도 T_a(K), 실제 손실 열량률 P_loss(W), 유효 열용량 C_h(J/K), 열전달계수 H_h(W/K)를 사용하여

$$
C_h\dot T_h=P_{\rm loss}-H_h(T_h-T_a),\quad
T_{h,k+1}=T_{a,k}+P_{{\rm loss},k}/H_h+
(T_{h,k}-T_{a,k}-P_{{\rm loss},k}/H_h)e^{-h H_h/C_h}.
$$

구간 내 T_a,P_loss 및 계수가 일정한 경우의 1차 열 모델 해이다. 전력계에 기록된 입력전력 전체를 헤드 손실열로 치환하지 않는다. 직접 온도 측정이 가능하면 우선 그것을 입력으로 쓴다.

$$
b_{\rm machine}(t)=b_0(q)+B_T(q)(T_h-T_{\rm ref})+B_d(q)d_{\rm approach}.
$$

q는 목표 위치/기계 구성, b_0는 기하 편향(m, 회전축 rad), B_T는 열변위 기울기(m/K 또는 rad/K), d_approach는 각 축의 최종 접근 방향(+1 또는 −1), B_d는 방향별 편향(m 또는 rad). 실제 기계에서 방향 반전의 기억효과가 단순 부호로 설명되지 않으면 별도 backlash 상태를 둔다. 일회성 기계 편향과 보드 편향, 부품별 잔차를 구분한다. 이 자체 모델은 ISO의 공식 계수식이 아니다. 참고: https://www.iso.org/standard/55295.html ; https://doi.org/10.1017/S0263574721002022 ; https://doi.org/10.1016/j.measurement.2026.121565

### 2.3 계측 상태와 장착 상태를 분리하는 최소 출력

기존 일반 조사에서 제안한 장착 오차 예산을 대체하지 않고 동적 항만 확장한다.

$$
e_{\rm rel}=e_{\rm cmd}+e_{\rm reg}+b_{\rm machine}+b_{\rm nozzle}+H_rs(t_{\rm rel})+\epsilon.
$$

$$
e_{\rm pre}=e_{\rm rel}+\Delta e_{\rm transfer},\qquad
y_{\rm pre}=e_{\rm pre}+\epsilon_{\rm met}.
$$

e_rel은 해제 물리 자세 오차, e_pre는 리플로 전 물리 자세 오차, y_pre는 계측 결과이다. XY(m), θ(rad) 벡터를 동일한 좌표계로 표현한다. e_reg는 정합 편향, H_r는 모드 상태를 위치/회전 오차로 사상하는 행렬(원소별 차원 부여), ε는 잔차, ε_met는 계측 오차. Δe_transfer는 젖은 페이스트 위 또는 이송 과정의 추가 이동. 모든 항을 독립으로 가정하지 않으며 독립 검증 없이 장비 전체 산포에 각 하위 산포를 더하지 않는다.

**식별성 조건(자체 분석):** pre-AOI만 관측하면 진동과 열 드리프트와 젖은 페이스트 이동의 합은 관측되지만 원인을 분리할 수 없다. 센서 추가 없이 보정계수 수를 늘려서는 안 된다. 먼저 유리판 반복 시험, 가속도 로그, 독립 온도/노즐 계측, 실제 페이스트 시험을 분리하고 모델을 단계적으로 추가한다. 근거: https://doi.org/10.1109/TRO.2023.3330609 ; https://doi.org/10.1186/s10033-022-00679-3 ; 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M124/webgpt.md

## 3. (b 계속) 리플로와 유사하지만 다른 산업: 다이의 액체 자기정렬

### 3.1 2021–2026 진전과 교훈

Brandstätter, Auer, Klingler, Scherbaum (2021), 54th International Symposium on Microelectronics (IMAPS), High-Accuracy Pick-and-Place of Multiple Dies in Parallel Assisted by Capillary Self-Alignment, pp. 000074–000079. https://imapsource.org/api/v1/articles/68205-high-accuracy-pick-and-place-of-multiple-dies-in-parallel-assisted-by-capillary-self-alignment.pdf

[조건부 직접 실험] 저점도 수계 액체와 친수/소수성 패턴을 사용한 FOWLP 임시 캐리어의 집단 장착에서, 3.1×3.1 mm 및 두께 150 μm의 다이를 고속 촬영했다. Fig.2에는 약 300 μm 초기 오프셋과 약 100 ms 정렬 과정이 나온다. §II.C에서는 높은 해제 높이에서 낙하/비산, 낮은 높이에서 액체 밀려나옴을 관측했고, §II.F 및 Fig.6–7에서 오염과 정렬 잔차를 검사했다. 물 기반 액체의 증발과 고정이지 SMT의 용융 솔더 응고가 아니다. 출처: 위 원문.

[조건부] CEA-Leti/Intel, Collective Die-to-Wafer Self-Assembly for High Alignment Accuracy and High Throughput 3D Integration, IEEE 72nd ECTC (2022). https://doi.org/10.1109/ECTC51906.2022.00037 ; https://www.cea.fr/cea-tech/leti/english/Pages/What%27s-On/Press%20release/CEA-Leti-Intel-Report-Die-to-Wafer-Self-Assembly-Breakthrough-Targeting-High-Alignment-Accuracy-and-Throughput.aspx

공동 연구기관 공식 발표에 따르면 물방울에 의한 집단 정렬 시험에서 평균 오정렬 150 nm 미만 및 3σ 500 nm 미만을 보고했고, 서로 다른 다이 종횡비도 시험했다. 기관 발표만 확인했으며 논문 전문·전체 저자명·분모 및 원본 계측자료는 not found. 높은 장착기 정확도를 후단 물리적 정렬 단계와 교환할 수 있다는 구조적 가능성을 보여주지만 이 수치를 SMT 공정에 이전하지 않는다.

[조건부] Bex et al. (2024), 10th IEEE ESTC, Overlay Scaling Error Reduction for Hybrid Die-to-Wafer Bonding. https://doi.org/10.1109/ESTC60143.2024.10712020 ; https://imec-publications.be/entities/publication/5a4e2ff4-1042-48f0-86e4-67a3cd119754/full

발행사 초록에서는 얇아진 다이의 응력과 접합 중 변형으로 인해 선형 스케일 오차가 발생하는 문제를 FEM과 실험으로 조사했다. IR 계측과 스캐너 계측, 노즐 변경을 비교 대상으로 삼았다. 전문/수치 계수는 not found. https://ieeexplore.ieee.org/document/10712020/

[최근 동향/미검증] Hybrid Bonding with Fluidic Self Alignment: Process Optimization and Electrical Test Vehicle Fabrication, 75th IEEE ECTC (2025), https://doi.org/10.1109/ECTC51687.2025.00152 ; https://xplorestaging.ieee.org/document/11038283/ . 공개 서론은 패턴화된 액체 구속 영역과 증발·어닐링 단계를 설명하며 처리량 개선 10배 이상을 기대값으로 제시한다. 해당 숫자는 실제 달성한 생산량으로 해석하지 않는다. 저자명 및 실험 원자료 not found.

[최근 동향/프리프린트] Montméat, Vacon, Enot, Thiolon, Sanchez, Hijazi, Masarotto, Fournel (2026-08-12), Collective direct die to wafer bonding: benefit of capillary self-alignment, SSRN preprint. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7272813 . 공개 초록은 40개 다이의 집단 접합에서 80% 초과가 1 μm보다 작은 정렬 오차를 얻었다고 주장한다. 동료심사 여부, 전체 표, 측정 불확도와 정확한 분모 정의는 not found. 2026년 연구 방향을 보여주는 낮은 증거등급 사례이지 실증 보증으로 사용하지 않는다.

### 3.2 이전할 핵심: 포획 여부와 이동을 분리하는 hybrid model

[제안] 기존 일반 조사에 있는 점성-계면 복원 모형을 항상 복원력이 작용하는 함수로 쓰는 대신 먼저 접촉 상태를 확인한다. 상태 집합 M={dry/solid, wetted-and-captured, failed-contact, frozen}을 둔다. 실제 접촉 관측, 페이스트 분포, 온도, 부품 형상 및 구속 기하를 기준으로 전환한다.

$$
\chi(t)=1\{T(t)\ {\rm in\ measured\ molten\ window},
\ o_{\min}(e)\ge o_c,\ V_1,V_2\ {\rm in\ calibrated\ domain},
\ {\rm stable\ contact}\}.
$$

T는 실제 부품 온도(K), o_min은 앞의 무차원 겹침률, o_c는 조건별 포획 스크리닝 임계값, V_j는 각 단자의 실제 인쇄 체적(m³). χ는 예시 게이트로, 단순 곱의 임계값만으로 실제 접촉이 입증된 것은 아니다. 보편 o_c, V 범위와 접촉 판별 계수는 not found.

계면에너지 U(q,T,V)(J), q=(x,y,theta)에서 유체 저항이 우세하다는 가정의 국소 식:

$$
D(q,T,V)\dot q=-\nabla_q U(q,T,V).
$$

XY의 D는 N·s/m, 회전은 N·m·s/rad, 교차항은 일률의 단위가 W가 되게 정의한다. 평형 q_eq 근방에서 K=∇²U를 사용한 저차 근사:

$$
q_{k+1}=q_{\rm eq}+\exp[-D^{-1}K h](q_k-q_{\rm eq})\quad (\chi=1).
$$

h(s)는 액체가 실제로 포획된 상태로 유지된 물리 시간. q_eq, D, K가 구간에서 일정하며 국소적으로 안정한 경우에만 해당한다. χ=0에서 자동으로 CAD 원점에 복원시키지 않는다. solid/frozen에서는 위치 고정이라는 기본 근사를 사용하고 failed-contact는 기하/결함 모델 또는 NOT_CALIBRATED로 돌린다. 이 식 자체는 기존 SMT 축약모형의 모드 확장이고 2021년 다이 논문이 준 SMT 공식이 아니다. 근거: https://imapsource.org/api/v1/articles/68205-high-accuracy-pick-and-place-of-multiple-dies-in-parallel-assisted-by-capillary-self-alignment.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M124/webgpt.md

[제안/차원 분석] 물 기반 정렬과 솔더 기반 정렬을 동일 계수로 취급하지 않는 스크리닝을 위해 물성 차이를 무차원 특징으로 저장할 수 있다.

$$
{\rm Ca}=\mu U_c/\gamma,\quad
{\rm Bo}=\Delta\rho gL_c^2/\gamma,\quad
{\rm Oh}=\mu/\sqrt{\rho\gamma L_c}.
$$

μ(Pa·s)는 액체 점도, U_c(m/s)는 대표 이동속도, γ(N/m)는 표면장력, Δρ(kg/m³)는 관련 밀도차, ρ(kg/m³)는 액체 밀도, g(m/s²)는 중력가속도, L_c(m)는 명시적으로 선택한 대표 길이. 각각 점성/모세관, 중력/모세관, 점성/관성-모세관 상대 크기의 차원 비교이다. 단순 유사성 스크리닝에 한하며 산화막·플럭스·접촉각 이력·페이스트 고상 성분을 별도 조건으로 취급해야 한다. SMT의 실제 복원 실패를 결정하는 보편적인 임계 Ca, Bo, Oh 및 패키지별 수치는 not found. 액체 구속 및 방출 상태가 중요한 실험 근거: 위 Brandstätter 2021 원문; 물성의 SMT 기본 논의는 일반 조사 참조.

### 3.3 평면 강체 모델을 벗어날 때

Bex et al.의 다이 오버레이 연구를 계기로 [제안] 독립 측정된 다중 마크 위치가 강체 이동으로 설명되지 않을 경우만 국소 affine 변형을 추가한다.

$$
p_j^{obs}=R(\theta)(I+E)p_j^{CAD}+t+\epsilon_j.
$$

E는 작은 무차원 변형률/스케일·전단 행렬, R은 회전, t(m)는 이동, p_j(m)는 기준점 또는 단자 좌표. E=0이 기본 모델이다. 회전과 전단의 중복을 피하려면 E를 대칭 소변형 행렬로 제한하거나 충분한 마크로 별도 식별한다. 다이 휨 및 비평면 접촉은 이 2D 식으로 해결되지 않는다. 근거: https://doi.org/10.1109/ESTC60143.2024.10712020 . SMT 수동 칩의 강체 모델을 무조건 바꿀 이유는 없다. 해당 부품의 변형률 보정 데이터 not found.

## 4. (c) 공개 수치와 계수 전용 가능성

이 표의 수치는 논문 또는 공식 초록의 원 조건을 제시한 것이다. 모델 파라미터의 보편 범위가 아니다. mm→μm 변환은 1 mm=1000 μm, m°→° 변환은 1000 m°=1°이다. 정밀도 표기의 3σ, RMS, 평균 오차, 반복성 산포를 서로 바꾸지 않는다.

| 자료/조건 | 공개된 정량 증거 및 위치 | 전용 판정 및 적용범위 | 출처 URL |
|---|---|---|---|
| Shan et al. 2022, SCARA형 병렬 픽앤플레이스 | §3.2, Fig.2–3에서 payload 0–1 kg 범위의 분석, 설계 감쇠비 0.05–0.1 탐색 및 0.075 선택; Fig.6 시험에서 운동시간 약 0.06 s 증가 및 잔류 관절 토크 진동 약 85% 감소 | 0.075는 해당 설계값이지 실측 SMT 노즐 감쇠비 아님. 가속도/토크 변화와 위치 RMSE는 별개. 주파수·Γ의 SMT 범위 not found | https://doi.org/10.1186/s10033-022-00679-3 |
| Robotica 2022, 장시간 로봇 운동 | 6.5 h 레이저 추적, 열/백래시 보정 효과(§2.2 위 참조). 발행사 초록 | 특정 로봇의 작업공간 결과, STM/SMT의 워밍업 시간으로 환산 불가 | https://doi.org/10.1017/S0263574721002022 |
| Khirani et al. 2026, 2종 산업 로봇 | 조건당 300회, 4 h 워밍업 사례(§2.2 참조), 발행사 초록 | 제어 모드·부하별 재식별 필요; C_h, H_h, B_T의 SMT 수치 not found | https://doi.org/10.1016/j.measurement.2026.121565 |
| Brandstätter et al. 2021, 다이 액체 정렬 | §II.B–C, Fig.2: 3.1 mm 정사각형 다이, 약 300 μm 초기 오프셋, 약 100 ms 정렬, 해제 높이 창 약 200 μm, 초기 액체 두께 약 70 μm. 액체는 DI water+수용성 접착제 | 시간·높이·액체와 기하의 결합에 한정, SMT 솔더의 λ 또는 k로 사용 불가 | https://imapsource.org/api/v1/articles/68205-high-accuracy-pick-and-place-of-multiple-dies-in-parallel-assisted-by-capillary-self-alignment.pdf |
| 같은 논문 Fig.8, Table 1 | 3개 병렬 장착의 72개 다이, x 3σ 1.5 μm, y 3σ 0.8 μm, θ 3σ 30 m°. 9개 병렬의 x/y 3σ는 2.3/2.4 μm | 실제 표본의 후단 자세 산포이며 단독 장착기 노즐 반복성이나 물리 복원 계수가 아님. 1개와 여러 개 시험은 다이 설계/절단법도 달라 병렬 수의 단독 인과효과는 식별되지 않음 | https://imapsource.org/api/v1/articles/68205-high-accuracy-pick-and-place-of-multiple-dies-in-parallel-assisted-by-capillary-self-alignment.pdf |
| Kalra et al. 2024, CVPR, IPD | §4.1, 보정 UR5e 상대 자세 정확도 <100 μm라고 보고. 센서는 다양한 산업물체를 관측 | 상대 자세 계측 사례. SMT μm 단위 절대 위치를 검증하기에는 불충분할 수 있음 | https://doi.org/10.1109/CVPR52733.2024.02141 |
| Cheok et al. 2021, IPAS, 삽입 조립 | Table 1, Fig.3, Fig.5, 정합·삽입 성공 관계; §1.2 위 참조 | 성공률이 작업 공차에 의존한다는 검증 방법을 이전. 구멍의 직경 공차를 패드 공차로 쓰지 않음 | https://doi.org/10.1007/978-3-030-72632-4_8 |

실제 보정의 최소 설계는 노즐 단독 분산, 실제 축 응답, 정착시간, 온도 상승 및 방향 반전, 물리적 위치를 서로 다른 시험에서 관측한 뒤 계수의 식별가능성을 확인하는 것이다. 가속도만 관측하고 변위로 변환할 때 적분 초기값과 바이어스가 필요하므로 변위 계측 없이 f_n 및 Γ를 동시에 안정적으로 추정한다고 가정하지 않는다. 위 모델의 운전영역은 관측된 장비, 헤드, 부품 종류, 속도·가속도·정착시간, 온도, 접근 방향, 진공, 접촉조건의 결합으로 관리한다. 각 수치의 독립 SMT 보정 범위 및 속도-정밀도 회귀 기울기는 not found.

## 5. (d) 공개 영상·원시자료: 산업 머신비전에서 가져올 수 있는 것

### 5.1 공개 전후 장면과 계측 추적성

| 자료 | 원시자료/그림의 위치 | 알려진 배치와 불확도 | 사용 가능 여부 |
|---|---|---|---|
| Brandstätter et al. 2021, IMAPS | PDF p.3(인쇄번호 000076) Fig.2: −3, 0, 100 ms 연속 이미지, 0.5 mm 축척; p.5(000078) Fig.6–8, Table 1: IR 피듀셜, 오염 사례, 위치 시계열 및 집계 | Fig.2 약 300 μm 초기 오프셋. §II.F 원형 중심 검출의 약 10 nm(3σ) 불확도 보고; 이는 단일 circle search의 결과이지 전체 장착 절대 자세의 교정 불확도가 아니다 | 시간·공간 축과 모드 전환의 부분 검증 후보. Fig.2는 비스듬한 촬영 장면으로 등록된 SMT 정사영 원본쌍이 아님. 원본 프레임, 다이별 명령 XYθ, 정합행렬, 전체 불확도 not found. https://imapsource.org/api/v1/articles/68205-high-accuracy-pick-and-place-of-multiple-dies-in-parallel-assisted-by-capillary-self-alignment.pdf |
| Kalra et al. 2024 IPD, CVPR | §3–4, Fig.2–3, Algorithm 1; 공개 리포지터리 Dataset.md, scripts/dataset, demo_reader.ipynb, demo_results_multi.ipynb | 상대 운동이 기록된 영상과 자세; 상대 위치 정확도 <100 μm 보고. 개별 픽셀 및 SMT 수준 절대 자세의 추적가능한 불확도 not found | 카메라 좌표 및 상대운동 검사에 적합. 실제 장착이나 납땜 전후 쌍이 아님. https://github.com/intrinsic-ai/ipd ; https://openaccess.thecvf.com/content/CVPR2024/papers/Kalra_Towards_Co-Evaluation_of_Cameras_HDR_and_Algorithms_for_Industrial-Grade_6DoF_CVPR_2024_paper.pdf |
| BOP-Industrial 2025 | 공식 datasets 및 challenges 페이지의 IPD/XYZ-IBD/ITODD-MV 다운로드, 별도 평가 서버 | 실제 산업물체 다중시점 영상, 자세 주석 및 CAD. ITODD-MV의 test ground truth는 공개하지 않음 | 보류된 검출기·좌표 알고리즘 평가에 사용 가능, SMT 열처리 물리 모델에는 불가. https://bop.felk.cvut.cz/datasets/ ; https://bop.felk.cvut.cz/challenges/ |
| Pfab, Eichler, Mallandur, Rothering (2024), Data in Brief 53, 110110 | 논문 Specifications Table, Data Description 및 Mendeley Data v1 | 132일간 생산 AOI에서 수동 검사로 회부된 440,274개 데이터점, 수치 변수 0–1 익명 정규화. 양품으로 자동 통과한 표본은 미포함 | 검사 분류 drift/false-call 연구 가능. 원영상, pre/post 위치, μm 원단위, 장착 명령, 교정 불확도 not found. 공개 데이터의 저장소 사용 조건은 비상업 시험용으로 명시됨. https://doi.org/10.1016/j.dib.2024.110110 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10847760/ ; https://data.mendeley.com/datasets/99jzmh9658/1 |

**완전한 요구를 충족하는 데이터셋:** 동일 SMT 부품에 대해 리플로 전/후 원본 이미지, 정확한 명령 자세와 실제 자세, 노즐·속도·온도 이력, 정합 파라미터 및 추적 가능한 계측 불확도를 동시에 공개한 데이터셋은 이번 조사에서 not found. 기존 일반 조사에서 찾은 SMT 도표/사진을 다시 새로운 데이터셋인 것처럼 제시하지 않았다. 대체 분야에서 공개된 데이터는 실제 물리 검증과 구분한다.

### 5.2 IPD가 보여준 계측 검증의 설계 변경

Kalra, Stoppi, Marin, Taamazyan, Shandilya, Agarwal, Boykov, Chong, Stark (2024), CVPR, pp.22691–22701. https://doi.org/10.1109/CVPR52733.2024.02141 ; https://openaccess.thecvf.com/content/CVPR2024/papers/Kalra_Towards_Co-Evaluation_of_Cameras_HDR_and_Algorithms_for_Industrial-Grade_6DoF_CVPR_2024_paper.pdf

[확립된 방법/조건부 결과] IPD의 Robot Consistency는 단단하게 고정한 물체를 알려진 로봇 자세로 움직여 여러 영상의 자세 추정 일관성을 평가한다. 원 논문 §3.3에서는 합성 참값과 비교하는 검증에서 참 성능 추정 오차가 낮아졌음을 보였다. 이 방법은 기준 로봇 변환의 정확도와 시점 다양성에 의존하며, 정합·계측의 공통 체계적 오차까지 모두 찾아내지 못한다. 논문 §3.2 역시 로봇과 보정 오차 등을 이론에서 모두 포함하지 않는다고 명시한다.

[제안] 우리 장착기에는 같은 기준판을 평행 이동/회전시켜 촬영하는 별도 교정 검사를 둔다. 알려진 기판 상대 변환 A_i, 검출기가 내놓은 자세 T_hat_i, 시작 자세 T_hat_0를 같은 좌표계와 변환 방향으로 정의하고, 부품/기준판 CAD의 검사점 집합 V에 대해

$$
d_i=\max_{v\in V}\|\hat T_i v-A_i\hat T_0 v\|,\quad
{\rm meanMVD}=\frac{1}{n}\sum_i d_i.
$$

v는 CAD 점(m), 자세행렬은 homogeneous coordinate 변환(병진 m), d_i와 meanMVD는 m(보고 μm), n은 유효한 촬영 자세 수. 같은 프레임으로 정합되지 않은 변환을 빼지 않는다. 회전대칭은 실제 전기적 단자·극성 등 기능적으로 허용되는 대칭만 사용한다. 위 식은 상대운동 검사에 적합하도록 본 보고서가 정의한 최대 검사점 변위이다. 절대편향은 별도 인증 기준판 검증으로 측정한다. IPD 공개 데이터는 알고리즘의 상대 자세·파일 처리 회귀시험용이며 공정계수의 fitting 자료가 아니다.

IPD 저장소가 공개하는 경로를 우리 데이터 계약에 활용한다. 실제 IPD README에는 test/SCENE_ID/CAM_ID 아래 scene_camera.json, scene_gt.json, scene_pose.json 및 rgb/와 depth/가 설명되어 있다. scene_pose에는 hand-eye 및 gripper 자세가 담긴다. 출처: https://github.com/intrinsic-ai/ipd . 논문은 20종 부품을 보고하고 저장소 현재 README는 22종이라고 설명하므로 데이터 버전을 고정해야 한다. 원본 아카이브는 다운로드/실행하지 않았으며 실제 파일별 오류 분석은 not found.

[제안] SMT용 대응 구조: board_id/refdes/stage/time_ns/camera_id, camera_calibration.json, board_transform.json, command_pose.json, reference_pose.json, image 원본, uncertainty.json, machine_motion.csv, paste_state.json, thermal_trace.csv, defect_flags.json. reference_pose가 검출기 자체의 결과이면 independent_ground_truth=false로 표시한다. 같은 부품의 이전/이후 시간쌍과 동일 시점의 여러 카메라 시점쌍을 구분하고, 원본 파일 hash 및 유효한 보정 버전을 기록한다.

## 6. (e) 통계·경제·OR에서 이전하는 보류 검증과 의사결정

### 6.1 새 장착 모드/노즐의 위험 예측: conformal 방법

Gibbs & Candès (2021), NeurIPS 34, Adaptive Conformal Inference Under Distribution Shift. https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://arxiv.org/abs/2106.00170

Gibbs & Candès (2024), JMLR 25(162), 1–36, Conformal Inference for Online Prediction with Arbitrary Distribution Shifts. https://jmlr.org/papers/v25/22-1218.html

Angelopoulos, Bates, Fisch, Lei, Schuster (2024), ICLR, Conformal Risk Control. https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html

[확립된 통계 원리와 제한] 고정 예측기의 split conformal 예측구간은 교환가능한 교정/시험 단위에서 marginal coverage를 목표로 한다. ACI의 장기 빈도 제어와 2024 JMLR의 국소 구간 적응은 온라인 분포변화에 대처하는 방법이지만 각 새 노즐/부품군에서 즉각 정확한 조건부 보장을 주지는 않는다. 금융 변동성 등의 적용을 공장 센서의 실증이라고 취급하지 않는다. 위 출처 참조.

[제안] 보드 b의 유효 부품 i에 대해 장착 예측 오차를 제품별 허용 예측 오차로 나누어 다음 교정 점수를 정의한다.

$$
S_b=\max_{i\in b,\ j\in\{x,y,\theta\}}
\frac{|e^{obs}_{b,i,j}-\hat e_{b,i,j}|}{\delta_j}.
$$

δ_x,δ_y(m), δ_theta(rad)는 0보다 큰 사전 승인 모델 오차 예산, n은 독립 교정 보드 수. S_b는 무차원이며 한 보드에서 관측된 모든 유효 부품의 최악값이다. 해당 보드의 검사 실패·드롭은 별도 기록 및 규칙으로 처리한다. 조건이 동일하고 보드가 교환가능한 경우 k=ceil((n+1)(1−α))로 정렬한 S_(k)를 사용한다(범위 초과시 무한대로 처리). 새로운 보드의 예측구간은 각 축에서 ±S_(k)δ_j이다. 이는 표준 split conformal 순위 규칙을 보드 단위 최대 오차 점수에 적용한 본 보고서의 정의이다. 교정에 사용한 데이터를 훈련 또는 허용공차 선택에 다시 쓰지 않는다. 보드별 부품 수와 측정 누락 규칙을 먼저 고정한다. α는 허용 미포함 확률(무차원). 통계적 보장은 계측된 관측값 기준이고 실제 물리 자세의 불확도는 별도로 반영한다.

온라인 모니터링에는 ACI류의 간단한 업데이트를 검토할 수 있다.

$$
\alpha_{t+1}=\alpha_t+\eta(\alpha-I_t),\quad I_t=1\{S_t>q_t\}.
$$

η는 학습률, q_t는 그 시점의 임계 점수, I_t는 미포함 지시함수. 시간 단위는 독립 보드 또는 사전 정의한 보드 묶음. α_t의 범위 밖 처리 및 예측구간 구성은 원 방법의 조건을 유지해야 하며 임의 clipping에 동일 정리를 적용하지 않는다. 데이터가 없으면 업데이트하지 않는다. 오프라인 보류 시험과 운영 중 재보정은 구분한다. 출처: https://arxiv.org/abs/2106.00170 ; https://jmlr.org/papers/v25/22-1218.html

Conformal Risk Control은 λ에 따라 단조 감소하는 유계 손실의 기대값을 제어하는 통계 방법이다. [제안] 예를 들어 불확실할 때 수동 검사로 돌리는 정책에서 λ가 커질수록 자동 승인 집합이 좁아지도록 하고, 손실을 보드 내 부적합품 자동승인 수/사전 정의된 전체 평가 대상 수로 둔다. 자동승인한 수를 분모로 쓰는 조건부 불량률과는 다른 지표다. 검사 비용과 자동화율을 따로 최적화한다. λ·α의 SMT 현장 적정값, 새 노즐로의 교환가능성, 실제 risk control 결과 not found. https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html

### 6.2 허용공차 선택: 측정 불확도와 비대칭 손실

JCGM 106:2012, Evaluation of measurement data – The role of measurement uncertainty in conformity assessment. https://doi.org/10.59161/JCGM106-2012 ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012

[확립/실무] JCGM 106은 측정 불확도를 고려한 적합 판정 및 guard band의 근거이다. 제품 요구사항과 계측값의 수용 기준은 구분된다. 이 표준이 시뮬레이터의 특정 μm 허용 오차를 지정하지는 않는다.

[제안] 제품 도면에서 단자 끝의 최대 허용 오차 δ_product를 정하고 사전 승인된 비율 β로 모델 예측오차 예산 δ_model=βδ_product를 배정한다. 위치·회전의 결합은 CAD 검사점 거리로 별도 계산한다. 독립 교정으로 얻은 확대불확도 U_met와 신뢰상한 U_stat을 모델 오차와 구별한다. 예를 들어 보수적 개별점 판정은

$$
|y^{obs}-\hat y|+U_{\rm met}\le \delta_{\rm model}.
$$

이는 특정 판정 위험을 정량 보증하는 보편 공식이 아니라 삼각부등식 기반 guard-band 제안이다. U_met가 실제 차이의 절대 상한이 아니라 통계적 포함구간인 경우에는 그 포함수준·오류 가능성을 함께 표시한다. 집계 RMSE 판정에는 사전 선택한 신뢰상한과 계측오차 예산을 별도로 평가한다.

OR 관점의 레버 비교는 다음처럼 비용과 품질 위험을 명시할 수 있다.

$$
\min_{u\in \mathcal U_{\rm cal}} \mathbb E[c_t t_{\rm cycle}(u)+c_E E(u)+c_d I_{\rm defect}+c_r I_{\rm review}]
\quad {\rm s.t.}\quad
P({\rm unacceptable}\mid u)\le p_{\max}.
$$

u는 속도·가속도·정착시간·검사 등 실제로 조절 가능한 설정, U_cal은 보정된 운전영역, c_t는 비용/s, c_E는 비용/J, E(u)=∫P_input(t)dt(J), c_d 및 c_r는 건당 비용, I_defect와 I_review는 불량/검사 지시함수, p_max는 사전에 승인된 위험 한도. 이는 본 보고서의 비용 및 제약식이다. 2022년 로봇 input shaping 사례는 진동 감소와 시간 증가를 함께 평가할 근거이며, 2021년 다이 접합의 Table 1은 병렬화와 후단 정확도가 상호작용할 수 있음을 보인다. https://doi.org/10.1186/s10033-022-00679-3 ; https://imapsource.org/api/v1/articles/68205-high-accuracy-pick-and-place-of-multiple-dies-in-parallel-assisted-by-capillary-self-alignment.pdf

실측된 c_d, c_r, p_max, 제품별 δ_product는 not found. 고장/검사 조건에 대한 인과효과 검증 없이 비용 최적화를 실제 장비 제어에 적용하지 않는다. 시뮬레이터 안에서 한 설정을 고를 때도 품질 위험이 허용범위 밖이거나 미식별이면 미판정으로 반환한다.

### 6.3 보류 검증 계획 — 공개 영상 경로와 실제 SMT 경로의 분리

**H124-A-CAM: 공개 데이터의 독립 상대 자세 회귀시험.** IPD의 공개 배포본과 BOP 포맷을 사용한다. 전체 데이터셋 또는 검증 subset의 버전과 checksum, 접근 가능 주석을 확인하고 학습에 쓰지 않은 물체/scene sequence를 통째로 선택한다. 명령 입력 이력은 scene_pose의 실제 gripper와 hand-eye 변환, scene_camera의 내·외부 파라미터, 해당 CAD이며 시간순 상대 변환을 사용한다. 예측값은 검사점 최대 위치 오차 d_i(μm), 회전 차(rad/°), 결측률이다. 평가에는 공개 상대 변환을 사용하고 모델 보정에 쓴 영상으로 평가하지 않는다. 3D 데이터의 시험 정확도 임계값은 본래 산업물체의 intended use와 독립 reference 정확도를 기준으로 별도 선택한다. IPD에서 보고한 <100 μm 상대 정확도는 특정 μm 수준의 SMT 판정을 정당화하지 않는다. 다운로드·예측 실행·보류 결과는 not found. 출처: https://github.com/intrinsic-ai/ipd ; https://doi.org/10.1109/CVPR52733.2024.02141

**H124-A-DIE: 이웃 물리 모드의 단위시험/문헌 재현.** Brandstätter Fig.2의 공개 장면을 기준으로 약 300 μm 오프셋의 다이, 액체 접촉 및 100 ms 시각의 정렬을 모델의 입력/출력 단위 및 사건 전이에 연결한다. 실제 프레임, 초기 3D 자세, 액체 유동 계수, 100 ms의 정렬 허용 오차는 not found. 이미 결과를 읽었으므로 블라인드 검증이 아니다. Fig.8/Table 1의 통계를 모드 구현의 참조로만 사용한다. 출처: https://imapsource.org/api/v1/articles/68205-high-accuracy-pick-and-place-of-multiple-dies-in-parallel-assisted-by-capillary-self-alignment.pdf

**H124-A-DYN: 신규 실측 SMT 장착기 홀드아웃.** 아래는 새로운 설계이며 실제 시험이 수행된 것은 아니다. 해당 제품 및 장비 사양이 주어지지 않았으므로 모든 절대값은 시험 전 현장 승인 후 기록해야 한다.

| 단계 | 보류 시험 사양 |
|---|---|
| 시험품 | 기존 일반 조사의 수동 칩 우선 가정을 이어받되, 실제 L,W,H, 단자 기하, 질량 및 동일 공급 로트를 측정. 기존에 모델 적합에 쓰지 않은 보드·작업일 보류 |
| 교정 세트 | 동일 헤드에서 인증 기준판, 양방향 접근, 냉간부터 열평형까지의 온도 및 위치 이력, 정상 진공/부하, 여러 승인된 가속 궤적. 이 데이터에서 f_n,ζ,Γ,B_T,B_d, 잔차를 식별 |
| 보류 입력 역사 | 시험 보드의 독립 기준점, 노즐 ID, 실제 부품 자세, 픽업 명령, a_cmd(t), v(t), 이동 경로 및 접근 방향, 정착시간 t_s, T_h(t), T_a(t), P_input(t), 흡착 압력 및 F_z(t), 해제 시각. 전기/열 상태를 모르는 경우 해당 예측 보류 |
| 개입 팔 | 정상 recipe와 보정 범위 내 바뀐 가속/정착 모드, 냉간 재시작, 교정에서 보류한 경로의 방향 반전. 새로운 노즐 유형은 별도 OOD 팔로 구분. 동일 보드 내 교차순서가 열 이력을 교란하지 않도록 블록과 순서를 사전 결정 |
| 목표점 | 독립 검증 마크의 TRE, 노즐 해제 직후 q_rel, 실제 pre-AOI의 q_pre, 시간당 장착 시도/성공. 보류 입력에 q_pre 결과 자체는 넣지 않음 |
| 독립 리플로 시험 | 같은 board/refdes에 q_pre를 독립 입력으로 주고 실제 T(t), 페이스트 체적/위치, 시간 이력으로 q_post, Δq_reflow를 예측. pre 장착 모델과 분리. 실패 접촉/결함도 정답 상태로 보존 |
| 관측·오차 단위 | 위치 편향, MAE/RMSE 및 TRE는 μm; 각도 오차는 wrap한 °, CAD 검사점 최악 위치 오차 μm; t_cycle은 s, E는 J; 실패율의 분모는 모든 시도 N_attempt |
| 사전등록 | 모델·코드·계수·교정셋 hash, 보류 분할, 독립 검사법, 카메라 보정, 참값 불확도, OOD 규칙, 제품 공차 및 예측오차 예산, 유효 n과 결측 처리, 중단/추가수집 규칙을 결과 개봉 전에 동결 |
| 합격 비교 | 기준모델은 기존 일반 조사의 정적 혼합효과 오차; 동적 모델의 개선은 보류 보드 수준으로 평가. 사전등록한 오차 상한과 실패율을 충족해야 하며, 시간/비용 증분도 기록 |
| 상태 | NOT_EXECUTED. 실제 시험의 입력 수치, 원영상, 결과, 공차 승인은 not found |

설계 근거: https://www.iso.org/standard/55295.html ; https://doi.org/10.1186/s10033-022-00679-3 ; https://doi.org/10.1016/j.measurement.2026.121565 ; https://doi.org/10.1007/978-3-030-72632-4_8 ; https://doi.org/10.59161/JCGM106-2012

평가 지표의 제안 정의: 보류 보드 b의 n_b 유효 짝에 대해

$$
{\rm RMSE}_{b,xy}=\sqrt{\frac{1}{n_b}\sum_i[(\hat x_{bi}-x_{bi})^2+(\hat y_{bi}-y_{bi})^2]}.
$$

$$
R_{\rm fail}=\frac{N_{\rm pickfail}+N_{\rm drop}+N_{\rm otherfail}}{N_{\rm attempt}},
\quad
R_{\rm miss}=\frac{N_{\rm missing\ measurement}}{N_{\rm attempt}}.
$$

위 실패 분류는 상호 배타적인 최종 상태로 센다. 위치 RMSE 분모는 유효한 위치짝 n_b로, 총 시도 N_attempt와 다르다. 실패하거나 결측인 부품을 0 오차로 대입하지 않는다. 집계는 동일 보드에 속한 부품의 상관을 고려해 보드 단위 차이 및 불확도(보드 단위 bootstrap 등)를 사용한다. 새로운 부품군을 사용하면 그 조건 자체를 보류 검증으로 정의한다.

[가상 예시, 현장 값 아님] 도면이 독립 검사점 변위의 허용치를 40 μm라고 정했다고 가정하고 설계자가 모델에 그 1/4인 10 μm를 배정한다고 가정한다. 차이에 대한 계측 확대불확도가 3 μm라면 개별점 guard-band 식의 관측 오차 한도는 7 μm이다. 이 숫자들은 문헌 실측 또는 표준 공차가 아니며 결과를 보고 맞춘 값도 아니다. 실제 허용치가 정해지지 않은 M124는 합격 판정을 보류한다.

## 7. 공통 엔진에 들어갈 구현안과 2021–2026 연구 흐름

[제안] 전체 모델을 다음과 같은 작은 모듈로 나눈다. API 이름은 제안일 뿐 코드 변경은 하지 않았다.

| 모듈 | 상태와 갱신 사건 | 출력 및 실패 |
|---|---|---|
| calibration_map | 장비/카메라 변환, 기준점의 공분산, 독립 검증점의 TRE 지도, 보정 버전 | 목표점 좌표와 불확도; 기준점 형상 나쁨/교정 범위 외 |
| head_motion_state | r,dr/dt, 접근 방향 및 잔류 진동, 실제 운동 시각 | 해제시 변위; 센서 미보정·고차 모드 지배 |
| machine_thermal_state | T_h, T_a 및 워밍업·정지 이력, 온도편향 | 위치 편향; 열 조건 외삽 |
| placement_pose | 노즐·보드 공유 상태, 실제 해제 및 이송 변위 | pre-reflow 자세 분포; 픽업/이송 실패 |
| contact_capture_reflow | 겹침/실제 용융시간/액체 구속/평형 상태 | q_post, Δq, contact_failure; 미식별 계수 |
| measurement_observer | 카메라 변환 및 영상/시각 오차, 관측 모델 | y_pre/y_post와 불확도; invalid_reference |
| decision_contract | 도면 공차, guard band, 모델 예산, 보류 위험 평가 | PASS/FAIL/INDETERMINATE/OUT_OF_DOMAIN |

시뮬레이터 틱에 따라 r을 재샘플링하지 않고 미세 사건 시간에서 한 번 평가한다. 보드 공유 편향, 노즐 상태, 온도, 진동 상태, 사건 큐, 관측 및 난수 스트림을 저장·복원한다. 물리 상태와 영상 추정 상태는 별도다. 회전(rad)과 위치(m)의 단위를 강제한다. 동일 이력 복원과 보류 데이터 검증은 별개 시험이다.

| 연도 | 실제로 확인한 진전 | 우리 사례에 대한 해석 |
|---|---|---|
| 2021 | NIST 독립 목표점 정합→삽입 성공률; IMAPS 집단 다이 장착; NeurIPS 온라인 conformal | 정합/품질 분리, 포획 상태, 보드 수준 불확도. https://doi.org/10.1007/978-3-030-72632-4_8 ; https://imapsource.org/api/v1/articles/68205-high-accuracy-pick-and-place-of-multiple-dies-in-parallel-assisted-by-capillary-self-alignment.pdf ; https://arxiv.org/abs/2106.00170 |
| 2022 | 고속 픽앤플레이스 진동 억제, 로봇 열·백래시, D2W 정렬 | 속도 레버 외에 정착·열·경로 상태. https://doi.org/10.1186/s10033-022-00679-3 ; https://doi.org/10.1017/S0263574721002022 ; https://doi.org/10.1109/ECTC51906.2022.00037 |
| 2023–2024 | 확률적 hand-eye calibration(2023 온라인/2024 권호), 산업 IPD, 다이 스케일 오차, conformal risk 및 drift | 계측 오차를 모델 오차와 분리, 도메인별 위험 관리. https://doi.org/10.1109/TRO.2023.3330609 ; https://doi.org/10.1109/CVPR52733.2024.02141 ; https://doi.org/10.1109/ESTC60143.2024.10712020 ; https://jmlr.org/papers/v25/22-1218.html ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html |
| 2025 | BOP-Industrial의 산업 다중시점 벤치마크, D2W 유체 자기정렬 최적화 연구 | 공개 보류 평가와 물리 계수 전용 금지. https://bop.felk.cvut.cz/challenges/ ; https://doi.org/10.1109/ECTC51687.2025.00152 |
| 2026 | 산업 로봇 열·부하 반복성 연구, 집단 직접접합 프리프린트 | 운전 상태별 보정 및 데이터 부족 상태 표시. https://doi.org/10.1016/j.measurement.2026.121565 ; https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7272813 |

## 8. 증거의 수준과 조사 한계

- 확립된 결과: 좌표 정합의 적합 오차와 목표점 오차의 차이; 선형 감쇠 시스템의 상태전이; 조건부 계측 불확도 판정; conformal의 명시된 가정하 marginal 위험 제어. 근거: https://doi.org/10.1109/42.736021 ; https://doi.org/10.1186/s10033-022-00679-3 ; https://doi.org/10.59161/JCGM106-2012 ; https://arxiv.org/abs/2106.00170
- 일반적인 시험 기준 및 관행: NC 개별 축 반복시험, 독립 목표점 확인, 장비 조건을 고정한 반복 계측. https://www.iso.org/standard/55295.html ; https://www.iso.org/standard/22244.html ; https://doi.org/10.1007/978-3-030-72632-4_8
- 조건 의존 또는 미검증: input shaping의 다른 헤드 성능, thermal coefficient의 기종 전이, 액체 포획 효과와 처리량 이득, conformal의 신규 생산조건에서의 보장. 위 각 절의 실험 조건을 벗어나면 not found. 산업 다이의 물 기반 자기정렬이 모든 리플로 조립을 보정한다는 주장은 채택하지 않는다.
- not found: SMT 노즐/헤드 고유 f_n, ζ, Γ 및 방향성·온도 계수의 범용 측정 범위; 같은 장비의 속도·유틸리티·정확도 결합 독립 데이터; SMT 용융 솔더의 포획 경계·비선형 접촉/점성 계수; 알려진 명령과 실제 열 이력 및 불확도가 모두 포함된 등록 원본 SMT before/after 이미지; 완전 실행된 독립 홀드아웃과 승인된 제품 허용오차. 2025–2026 일부 연구는 초록/기관 발표/프리프린트만 확인. 이들을 동료심사 전문과 같은 등급으로 분류하지 않았다.
- 원문 확인: Shan 2022 발행사 본문, Cheok 2021 NIST 원문, Brandstätter 2021 IMAPS 원문, Kalra 2024 CVPR 원문 및 IPD README를 열었다. IMAPS PDF p.5 스크린샷에서 Fig.6–8, Table 1 및 불확도 문장을 시각 확인했다. Fig.2가 있는 p.3 및 NIST/CVPR PDF 스크린샷 요청은 캐시 오류로 실패했고 텍스트·그림 설명을 이용했다. Robotica 및 KIT 페이지 등의 재열람도 타임아웃/캐시 오류가 있었다. 유료 ISO 전문은 읽지 못했다. AOI 데이터는 공개 메타데이터 및 PMC 자료 설명으로 판정했으며 원본 아카이브를 실행하지 않았다. 도표를 디지타이즈해 수치를 만들어 내지 않았다.
- 자체 선택: 1모드 동역학, 1차 열 상태, 방향 부호 근사, 최소 겹침률 포획 게이트, 보드 최대오차 conformal 점수, 비용함수, H124-A 시험과 가상 guard-band 예. 모두 문헌의 방법을 이전한 제안이다. 시뮬레이터 코드와 계수를 변경하지 않았으며 독립 현장 검증 완료로 기록하지 않는다.
- 검색 범위: industrial robot positioning thermal drift ISO 9283; ISO 230-2; high speed pick and place input shaping; fiducial target registration error; NIST peg-in-hole registration; uncertainty aware hand-eye calibration; 2021–2026 die to wafer capillary self alignment; industrial plenoptic dataset/BOP; SMT AOI public dataset; conformal inference and risk control; JCGM conformity assessment. 일반 보고서와 중복되는 IPC 및 기존 SMT 실험은 공정 경계 연결에만 사용했다.

## 9. 우리 사례에서 바뀌는 사항 → 출처 (최종 매핑)

| ID | 변경 권고 | 직접 지지하는 원문/공식 URL | 도입 조건 |
|---|---|---|---|
| A1 | 기준점 FRE가 아니라 독립 작업점 TRE로 보정 검증, 기준점 배치도 평가 | https://doi.org/10.1109/42.736021 ; https://doi.org/10.1007/978-3-030-72632-4_8 | 독립 참조 좌표 |
| A2 | 노즐/카메라 hand-eye 계측 불확도를 자세오차와 분리 | https://doi.org/10.1109/TRO.2023.3330609 ; https://www.iso.org/standard/22244.html | 교정 성적서 및 반복시험 |
| A3 | 헤드의 잔류진동을 물리 사건에서 갱신, 정착시간·가속·shaping을 시간비용과 연결 | https://doi.org/10.1186/s10033-022-00679-3 | 실제 모달 계수/동적 위치 계측 |
| A4 | 워밍업/열/접근 방향을 보존하는 상태 모델 | https://www.iso.org/standard/55295.html ; https://doi.org/10.1017/S0263574721002022 ; https://doi.org/10.1016/j.measurement.2026.121565 | 헤드 온도 및 방향별 편향 식별 |
| A5 | 물리 자기정렬을 항상 성공하는 수축이 아니라 액체 포획/실패/고정 전이로 구현 | https://imapsource.org/api/v1/articles/68205-high-accuracy-pick-and-place-of-multiple-dies-in-parallel-assisted-by-capillary-self-alignment.pdf ; https://doi.org/10.1109/ECTC51906.2022.00037 | 실제 SMT 접촉·용융 데이터, 물 기반 계수 전용 금지 |
| A6 | 강체 모델로 설명되지 않는 다중 마크에서만 변형 모형 추가 | https://doi.org/10.1109/ESTC60143.2024.10712020 | 독립 다중 마크/변형 계측 |
| A7 | 원영상·카메라·상대 자세 자료의 버전 및 시험 분할 표준화 | https://github.com/intrinsic-ai/ipd ; https://doi.org/10.1109/CVPR52733.2024.02141 ; https://bop.felk.cvut.cz/datasets/ | IPD는 계측용, SMT 원본쌍 not found |
| A8 | 실제 AOI 선별 데이터의 분모·선택편향·drift 표시 | https://doi.org/10.1016/j.dib.2024.110110 ; https://data.mendeley.com/datasets/99jzmh9658/1 | 전체 장착 시도 모집단 별도 확보 |
| A9 | 보드 단위 예측구간·운영 중 재교정, risk control을 별도 계층으로 둠 | https://arxiv.org/abs/2106.00170 ; https://jmlr.org/papers/v25/22-1218.html ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html | 교환가능성/운영 피드백 가정과 실측 교정셋 |
| A10 | 제품 공차/모델 오차/계측 불확도 분리, 결과 개봉 전 판정 계약 동결 | https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.1007/978-3-030-72632-4_8 | 승인된 제품 허용치와 보류 실측 |
| A11 | 정확도·시간·에너지·실패/검사 비용을 함께 평가하고 미보정 영역의 최적값 추천 금지 | https://doi.org/10.1186/s10033-022-00679-3 ; https://imapsource.org/api/v1/articles/68205-high-accuracy-pick-and-place-of-multiple-dies-in-parallel-assisted-by-capillary-self-alignment.pdf | 실제 제어 가능 레버/비용 및 품질 위험 |
