---
id: S116-webgpt-adjacent
question_id: S116
domain: semiconductor-processes
source: webgpt-adjacent
title: 봉지재 충전과 경화 중 유동 정지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PACKAGE_MOLD 행의 공정 모델·실측 연결 한계
---
# S116 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 봉지재 젤화 전 충전 완료 모델 — 이웃 산업의 계측·상태 추정·경쟁 사건·위험 기반 검증

조사일: 2026-11-29. 대상: TAKT 반도체 후공정 EMC(에폭시 몰딩 컴파운드) 트랜스퍼 몰딩의 공정 단위 모델. 기간: 2021–2026년 연구와 표준을 중심으로, 복합재 RTM/CRTM(수지 트랜스퍼 몰딩/압축 수지 트랜스퍼 몰딩), 적층 제조의 열경화성 복합재, 사출 품질 데이터, 통계·제어, 항공우주/의료기기 모델 검증을 검토하였다. 일반 채팅에서 직접 웹 검색을 수행했으며 Deep Research를 사용하지 않았다.

선행 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S116/webgpt.md (master에서 GitHub 플러그인으로 읽음, blob 8784151df22e90dbe86965800c8c7085f7cb8d93). 선행 보고서는 Kamal–Sourour + Cross–Castro–Macosko + 저항망, EMC의 DSC 자료 mds2-2948, 실제 패키지 short-shot, 표준 및 홀드아웃 설계를 이미 다룬다. 본문은 이를 다시 조사하는 대신 기존 모델을 **어떻게 더 검증 가능하고 불확실성에 강한 모델로 바꿀지**에 집중한다. 아래 출처는 선행 보고서에서 사용하지 않은 자료를 우선한다.

표기: [확립]은 수학적 결과 또는 해당 조건에서 실험으로 보고된 사실, [관행/표준]은 시험·검증 방법, [제안]은 우리 모델에 대한 설계 선택, [한계]는 외삽 또는 증거 부족이다. 문헌에서 보고한 수치와 우리 시험 설계 숫자를 분리한다. not found는 이번 조사에서 요청한 형태의 증거를 확보하지 못했다는 뜻이며 존재하지 않는다는 단정은 아니다.

## 0. 이웃 분야가 바꾸는 결론

기존 물리 모델을 폐기할 이유는 없다. 다만 젤화 전 충전을 하나의 타이머 비교로 판정하는 것은 물론, 단일 젤 전환율과 점도 발산만으로 유동 가능성을 판정하는 것도 부족할 수 있다. 필러 구조가 만드는 항복 응력, 빠른 경화 중 측정 지연, 여러 유로의 도달 순서, 입력 오차가 성공/실패 경계를 뒤집을 가능성을 별도로 다루어야 한다. 특히 2023–2025 NIST 열경화 복합재 연구는 화학적 젤점 이전에도 유변학적 성질이 크게 변하고 강한 필러 네트워크에서는 통상의 젤점 관측법이 실패할 수 있음을 실험적으로 보여준다. https://doi.org/10.1016/j.addma.2023.103589 ; https://doi.org/10.1007/s00397-025-01526-7

| 변경 | 이웃 분야의 근거 | TAKT에 이전할 것 | 이전하지 않을 것 |
|---|---|---|---|
| 재료 카드 강화 | NIST의 rheo-Raman 및 저변형 chirp | 화학 젤점·유동 한계·항복 응력 구분, 동일 시료 동시계측 | fumed silica 배합의 수치를 상용 EMC 기본값으로 복사 |
| 유로망 분기 검증 | RTM에서 우선 통로/race tracking과 포획 공기 | 마지막 필수 경로의 충전 완료, 배기 도달 및 포획 상태 | 섬유 프리폼 투과율을 EMC 캐비티의 물성으로 간주 |
| 관측기 도입 | RTM 압력·전면 기반 Bayesian 역문제 | 독립 재료 물성은 고정하고 공정별 유효 저항 상태를 제한적으로 추정 | 압력 하나만으로 점도·간격·젤점을 동시 식별 |
| 강건 제어 | 2024–2026 RTM 대리모델/피드백 | 충전 여유에 대한 후보 압력·온도 탐색, 계산 비용 측정 | 연구용 RL을 안전 제약 없는 실제 설비 제어에 적용 |
| 위험 기반 승인 | NASA 7009B, FDA 2023 지침, conformal risk control | 용도별 오차·실패위험·보류 규칙 및 독립 홀드아웃 | 다른 산업의 규제·오차 수치를 자동 적용 |

출처: https://doi.org/10.1016/j.compositesa.2021.106323 ; https://doi.org/10.1016/j.compositesa.2024.108355 ; https://doi.org/10.1016/j.compositesa.2025.109511 ; https://standards.nasa.gov/node/263 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html

## 1. 2021–2026의 새로운 근거 지도

아래는 논문 발행일/권호 기준이다. 유사성은 물리 구조나 검증 방법에 대한 판단으로, EMC에 대한 독립 실험 성공을 의미하지 않는다.

| 연도 | 저자, 출판처 | 확인된 성과와 증거 수준 | 원문 URL |
|---|---|---|---|
| 2021 | Matveev, Endruweit, Long, Iglesias, Tretyakov; Composites Part A 143, 106323 | 압력 및 전면 위치로 국소 투과율·공극률을 역추정. 가상 및 실험실 시험. | https://doi.org/10.1016/j.compositesa.2021.106323 |
| 2022 | Zhu, Droste, Dimassi, Herrmann; Journal of Composite Materials 56(19), 2979–2993 | 압력센서 기반 전면 추정 신경망. 학습 및 검증이 수치해 기반이라는 한계. | https://doi.org/10.1177/00219983221108445 |
| 2023 | ISO 4410:2023 | LCM 섬유 보강재의 면내 투과율 시험 장비·시험·데이터 분석 표준화. 공개 범위 확인. | https://www.iso.org/standard/79944.html |
| 2023 | Romberg & Kotula; Additive Manufacturing 71, 103589 | Raman과 레올로지 동시계측, 경화도별 항복 응력과 2단 온도 이력 연구. | https://pmc.ncbi.nlm.nih.gov/articles/PMC10327424/ |
| 2023 | Obertscheider, Fauster, Stieber; Advanced Manufacturing: Polymer & Composites Science, online Dec. 12 | LCMsim 전면 위치 비교, 반복 실험과 상용 해 비교를 구별. | https://doi.org/10.1080/20550340.2023.2282310 |
| 2024 | Salzmann, Märzinger, Teuchtmann, Ravindran, Kirschnick, Fauster; IJAMT 132, 5557–5565 | NIR-PLS 경화도 관측기를 별도 RTM 샷으로 평가. | https://link.springer.com/article/10.1007/s00170-024-13671-z |
| 2024 | Sarojini Narayana, Khoun, Trudeau, Milliken, Hubert; Advanced Manufacturing: Polymer & Composites Science 10, 2378586 | 속경화 수지 CRTM의 유동·열·경화·프리폼 압축 결합과 3D 실험 비교. 초록에서 확인. | https://doi.org/10.1080/20550340.2024.2378586 |
| 2024 | Causon, Iglesias, Matveev, Endruweit, Tretyakov; Composites Part A 185, 108355 | 저차원 영역 표현 ANN + ensemble Kalman inversion; 실제 압력 이력 공개 저장소. | https://doi.org/10.1016/j.compositesa.2024.108355 |
| 2025 | Romberg, Lehrman, Seppala, Kotula; Rheologica Acta 64, 673–685 | 필러 구조에 따라 젤 판정 기준이 성립하지 않을 수 있음을 저변형 chirp와 time-cure superposition으로 검토. | https://link.springer.com/article/10.1007/s00397-025-01526-7 |
| 2025 | Wright, Maclaren, Kelly, Advani, Nicholson; International Journal of Material Forming 18, 90 | 이동 전면 셀 이산화 불연속을 매끄러운 대리모델로 근사하고 역추정 오차 반영. | https://link.springer.com/article/10.1007/s12289-025-01954-z |
| 2026 | Mocerino, S. Fernández-León, J. Fernández-León, Baumela, González; Composites Part A, 109511 | 네 압력센서 입력의 DQN으로 주입 압력을 조절하여 목표 전면 속도를 유지하는 실험실 연구. 초록 확인. | https://doi.org/10.1016/j.compositesa.2025.109511 |
| 2026 | Yan, Matveev, Causon, Endruweit, Iglesias, Tretyakov; Composites Part A 206, 109783 | 복잡 3D 형상 RNN 대리모델, 합성 압력 입력의 Bayesian 역추정. | https://doi.org/10.1016/j.compositesa.2026.109783 |
| 2026 | Wright, Maclaren, Kelly, Advani, Nicholson; arXiv preprint, 8월 30일 | 추정과 보조 게이트 압력 제어를 결합해 출구 조기 도달 방지, 수치 시험. 동료심사 확인 not found. | https://arxiv.org/abs/2608.29521 |

이 기간의 중요한 변화는 유동방정식 자체를 신경망으로 대체하는 것이 아니라, 독립 물성 시험 → 해석/수치 유동모델 → 온라인 관측 → 불확실성 추정 → 제약 하의 제어를 연결하려는 시도이다. 이는 위 연구들의 종합 해석이며 특정 기법의 산업 전체 채택률은 not found.

## 2. (a) 공정 경계와 계측: 복합재 및 적층 제조에서 가져올 실험 설계

### 2.1 경계를 세 겹으로 분리

[제안] 재료 반응 경계는 혼합/예열(EMC는 보관 상태 포함)부터, 유동 경계는 실제 주입 개시부터 마지막 필수 부위 충전 또는 차단까지, 제품 경계는 보압·경화·이형까지로 나눈다. 경화 반응의 시계와 사출 장비의 시계는 동일할 필요가 없다. RTM NIR 연구에서는 혼합 후 탈기 및 주입을 거쳐 경화 관측을 시작하였으므로 초기 경화도를 추정해야 했다. https://link.springer.com/article/10.1007/s00170-024-13671-z

| 입력/관측 | SI 단위, 방법(제안) | 독립 시험·이웃 산업 근거 |
|---|---|---|
| 실제 금형 벽 온도 T_w(t,x), 재료 온도 T_r(t,x) | K, 교정 열전대/RTD; 유입·말단·상하 위치, 응답 지연, 실제 이력과 설정값 분리 | NIR 연구의 금형 예열/등온 DSC 및 2024 CRTM의 열·압력·전면 결합: https://link.springer.com/article/10.1007/s00170-024-13671-z ; https://doi.org/10.1080/20550340.2024.2378586 |
| 형상 h,w,L,V_c | m, m³, STEP 공극 부피 + 단면/CMM 실측, 간격·게이트·배기, 변형 여부 | RTM의 투과율 시험과 투명금형 사례: https://www.iso.org/standard/79944.html ; https://doi.org/10.1016/j.compositesa.2024.108355 |
| 압력 p_in, p_i, p_vent | Pa, 포트/캐비티/배기 압력, 게이지/절대압 명기, 실제 플런저 변위/유량/모드 | 2024 RTM 압력 배열 및 2026 압력 피드백 사례: https://doi.org/10.1016/j.compositesa.2024.108355 ; https://doi.org/10.1016/j.compositesa.2025.109511 |
| 독립 반응량 α(t), 점도 η, G',G'', 항복 응력 τ_y | 무차원, Pa·s, Pa, Pa; DSC/분광+유변학, 주파수·응력·온도·전단 이력 | https://doi.org/10.1016/j.addma.2023.103589 ; https://doi.org/10.1007/s00397-025-01526-7 |
| 충전·경화 시간 | s; 주입 시작, 말단 도달, 실제 차단, 보압 종료, 이형, 별도 기계적 젤 시각 | https://doi.org/10.1016/j.compositesa.2024.108355 ; https://link.springer.com/article/10.1007/s00170-024-13671-z |
| 전면/미충전 | 이미지 mask, mm² 또는 mm³, 센서별 도달 시각 s, 러너 제외 제품 자유 체적 분모 | https://doi.org/10.1080/20550340.2023.2282310 ; https://doi.org/10.1016/j.compositesa.2024.108355 |

[관행/표준] ISO 4410:2023은 섬유 프리폼 면내 투과율 시험의 재현성을 목표로 장비와 분석 요건을 정의한다. EMC는 섬유 프리폼을 반드시 포함하지 않으므로 시험 수치나 시험 표준의 적합성은 그대로 옮길 수 없다. 대신 재료 카드에 시험편 형상, 유동 방향, 유효 간격, 유체 조건, 반복성, 측정법을 의무화한다. 전문 세부 허용치 not found. https://www.iso.org/standard/79944.html

[제안] 계측 채널마다 calibration_id, sample_timestamp, spatial_role, response_time, uncertainty_type를 보관한다. 장비 압력 설정값을 압력 측정값으로, 금형 설정온도를 재료 온도로, 센서 측정 주기를 시뮬레이터 적분 간격으로 바꾸어 쓰지 않는다.

### 2.2 센서가 보지 못하는 상태를 어떻게 관측하는가

Salzmann et al. (2024, IJAMT)의 실험은 아마(flax) 섬유/에폭시-아민, 270×270×4 mm 캐비티, 60 °C 예열 금형, 6 bar 압력 포트 조건이다. 주입 시간 655–1045 s, 출구 닫은 후 180 min 등온 경화. NIR 1350–1650 nm를 5 nm 간격으로 계측하며 스펙트럼 하나에 11 s가 걸렸다. 교정은 12샷, 검증은 2샷, 교차검증은 샷 단위 블록이었다. 최선의 보고값 R²_P=0.980, RMSEP=4.4%. 기준은 60 °C/240 min 등온 DSC이다. 논문 §2.1–2.7 및 결과. https://link.springer.com/article/10.1007/s00170-024-13671-z

[제안] 관측식은 화학 상태와 센서 반응을 분리한다.

$$
y_k = h(x_k,u_k,\theta_s)+e_k,\qquad
\hat\alpha_k=b_0+\sum_{j=1}^{J}b_j z_{jk}.
$$

y_k는 관측 압력/온도/스펙트럼, x_k는 물리 상태, u_k는 제어 입력, θ_s는 센서 계수, e_k는 계측 오차; z_j는 정해진 전처리 후 잠재 점수(무차원으로 정규화한 경우), b_j는 회귀 계수, α는 무차원 경화도. 제안된 선형 관측식은 PLS의 요약 표현이며 모든 EMC의 측정모델이라는 뜻이 아니다. 같은 샷의 연속 프레임을 훈련/시험으로 나누지 않고, 새 배합과 광학창 오염까지 별도 평가한다. 근거: https://link.springer.com/article/10.1007/s00170-024-13671-z

11 s는 위 장비의 취득 시간이지 빠른 EMC 충전에서 사용할 샘플 주기 권고가 아니다. 실제 제품에서 센서 응답이 유동과 젤 경쟁의 시간척도에 비해 충분히 짧은지 확인해야 한다. EMC의 NIR 오차, 강한 충전재가 포함된 불투명 제품에서의 실용성, 해당 장비의 절대 온도·파장 교정 불확도: not found.

## 3. (b) 지배방정식: 경쟁 사건을 계산하는 공통 모델로 확장

### 3.1 유동 저항과 재료 상태의 분리

RTM의 Darcy식(압축되지 않는 포화된 영역, 점성 지배)은 Wright et al. (2025) Eq.1a–b와 Causon et al. (2024) §1.1에서 사용된다.

$$
\mathbf q=-\frac{\mathbf K(\mathbf r)}{\mu}\nabla p,\qquad
\nabla\cdot\mathbf q=0.
$$

q는 겉보기 유속 m/s, K는 투과율 텐서 m², μ는 점도 Pa·s, p는 Pa, r은 위치 m. 공극률 φ의 단일 1차원 전면 x에서 q=φ dx/dt이다. K, φ, μ, 차압 Δp가 상수이고 x(0)=0이라면 아래 관계가 직접 유도된다.

$$
\phi\frac{dx}{dt}=\frac{K\Delta p}{\mu x},\quad
x^2(t)=\frac{2K\Delta p}{\phi\mu}t,\quad
t_f=\frac{\phi\mu L^2}{2K\Delta p}.
$$

L은 목표 길이 m, t_f는 s. 초기 x=0 특이성은 x² 상태 또는 실제 게이트 길이로 처리한다. 출처(기본 방정식 및 가정): https://link.springer.com/article/10.1007/s12289-025-01954-z ; https://doi.org/10.1016/j.compositesa.2024.108355

[제안/해석해] 벽에서 no-slip이고 폭이 간격보다 충분히 큰 직선 뉴턴 유체 슬릿에 대해서는 압력에 대한 포물선 속도분포를 적분하면 평균 유속 u=h² Δp/(12μx)이다. 즉 공극률 1, K_eff=h²/12로 위 식과 동형이 된다. 이는 열린 빈 공간의 기하학적 등가계수이지 섬유 투과율 또는 EMC의 본질적인 재료 상수가 아니다. 온도와 점도가 전면 뒤에서 균일하다는 단순화 아래 가변 차압·점도에서는

$$
x^2(t)=x_0^2+\frac{h^2}{6}\int_0^t\frac{\max(\Delta p(s),0)}{\eta(s)}\,ds,\quad
I_f=\frac{x^2-x_0^2}{L^2-x_0^2}.
$$

h는 간격 m, x_0는 시작 전면 m, η는 Pa·s, I_f는 무차원 충전 진행 변수(체적 충전율 f=x/L와 다름). 역류가 가능한 문제에는 max로 자르는 식을 쓰지 않는다. 이 적분식은 선행 보고서의 경화/점도 구성식을 경계 이력과 결합하는 코드 검증용 도출이며, 전단 박화·불균일 경화·러너 손실이 있는 생산 금형에 대한 검증 완료 모델이 아니다.

[제안] 공통 엔진은 경화 ODE를 유지하되 각 경로의 점도는 독립 시험에서 얻은 함수 η(T,α,γ̇)로 평가하고, 직렬 구역이면 R_i=Σ_j η_j L_j/(K_j A_j) [Pa·s/m³] (등가 뉴턴 유동). Q_i=Δp_i/R_i [m³/s]. 분기에서는 각 노드 ΣQ_in−ΣQ_out=0을 만족시킨다. 제품 영역 충전량 V_i에 대해 dV_i/dt=Q_i,in−Q_i,out이며 f=ΣV_i/ΣV_i,free. 경로별 유체 나이·온도·경화도를 보관해 게이트에서 젤화되는 경우를 놓치지 않는다. 근거가 되는 이웃의 영역 분할 및 질량 보존: https://doi.org/10.1016/j.compositesa.2024.108355 ; https://link.springer.com/article/10.1007/s12289-025-01954-z

### 3.2 화학 젤과 물리적 유동 상실을 별개 사건으로

[확립/특정 실험] Romberg & Kotula(2023)와 Romberg et al.(2025)은 필러에 의한 물리 네트워크를 화학적 가교 젤과 구분한다. 강한 필러 네트워크에서는 주파수 독립 tan δ라는 통상적인 지표가 나타나지 않을 수 있다. 동일한 화학 젤점을 찾기 위해 완화시간 발산과 tan δ peak 등의 기준을 비교하였다. https://doi.org/10.1016/j.addma.2023.103589 ; https://doi.org/10.1007/s00397-025-01526-7

$$
G^*(\omega)=G'(\omega)+iG''(\omega),\qquad
\tan\delta=G''/G',\qquad
\omega^*=a(\alpha)\omega.
$$

G',G''는 Pa, ω와 ω*는 rad/s, a는 기준 상태에 대한 무차원 시간 이동 계수(shift factor 부호/역수 관례에 따라 정의를 고정), δ는 위상차. 제안 계측 절차: 여러 주파수를 짧은 측정 창에서 관측하고 time-cure superposition이 실제 데이터에 성립하는지 시험한다. 완화시간이 발산하는 지점과 반응 전환율을 연결하여 α_g,chem을 추정한다. 유한 주파수에서의 추정치이지 발산을 문자 그대로 무한대까지 측정하는 것은 아니다. https://link.springer.com/article/10.1007/s00397-025-01526-7

또 다른 이웃은 적층 제조의 항복응력 문제이다. [제안] 동일 EMC에서 독립 시험이 항복 응력을 재현할 경우에 한하여 Herschel–Bulkley형의 선택 모델을 추가할 수 있다.

$$
|\tau|\le\tau_y \Rightarrow \dot\gamma=0,\qquad
|\tau|>\tau_y \Rightarrow
|\tau|=\tau_y(T,\alpha)+K_H(T,\alpha)|\dot\gamma|^n.
$$

τ,τ_y는 Pa, γ̇는 s⁻¹, K_H는 Pa·sⁿ, n은 무차원. 폭넓은 직선 슬릿, 완전 발달 유동에서 벽 전단응력은 τ_w=hΔp/(2x) [Pa]로 힘 평형에서 유도된다. 따라서 Δp≤2xτ_y/h일 때 이상적 항복응력 모델에서 유동 불가능하다. 임계 압력의 단위는 Pa. 이 기준은 **화학적으로 아직 젤이 아니어도** 저항 때문에 충전이 멈출 수 있는 구조를 제공한다. τ_y를 측정하지 않은 EMC에는 임의의 항복 응력을 넣지 않는다. 반대로 동적 항복응력(G'–G'' 응력 스윕)을 정상 유동 항복응력으로 자동 변환하지 않는다. 이 모델에 대한 EMC 직접 검증 및 계수 범위: not found. 관련 실험 근거: https://pmc.ncbi.nlm.nih.gov/articles/PMC10327424/

[제안] t=0은 주입 개시, 이미 발생한 반응은 α_0로 반영한다.

$$
t_f=\inf\{t:\forall i\in\mathcal C,\;f_i(t)\ge f_{i,\mathrm{req}}\},
$$

$$
t_{g,i}=\inf\{t:\alpha_i(t)\ge\alpha_{g,i,\mathrm{chem}}\},
$$

$$
t_b=\inf\{t:\text{미충전 필수 영역으로의 모든 허용 유동 경로가 지속적으로 차단}\}.
$$

C는 필수 제품 영역 집합. f_i=V_filled,i/V_free,i, 각 분모는 실제 자유 체적. 충전 전 실패(젤화, 압력 상한, 배기 차단, 투입량 부족, 중단)를 각각 상태로 둔다. 상류 한 곳의 젤이 모든 경로를 막지 않으면 전역 t_b로 판정하지 않는다. 충전 후 젤은 불량이 아니다. 일시적인 저유량은 곧바로 비가역 차단이라고 하지 않으며 압력·온도 변화로 회복 가능하면 보류 또는 상태 전이로 모델링한다. 관련 이웃 연구: https://doi.org/10.1016/j.addma.2023.103589 ; https://arxiv.org/abs/2608.29521

안전 여유는 반사실적(충전 후에도 독립 재료 열이력이 주어져 유동 가능한 기간을 평가할 수 있는 경우) 시간 차 m=t_b−t_f [s]이다. 실제로 먼저 도달한 사건에서 시뮬레이션을 끝내면 다른 사건의 시각은 관측되지 않는다. 이때 m을 임의로 계산하지 말고 젤까지 남은 전환율, 압력 여유 또는 검열된 시간으로 표시한다.

### 3.3 시간 이산화에서의 전면과 젤 사건

[제안] 물리 substep Δt_phys [s]에서 질량·경화도·열상태를 동시에 갱신한다. 충전 threshold와 젤 threshold가 한 스텝에서 같이 넘어간 경우 사건의 발생 순서를 먼저 찾고 해당 시각에서 갱신을 중단한다. 순서를 규명할 수 없으면 스텝을 절반으로 줄이거나 근 찾기로 해결한다. 단순히 두 스텝 완료 플래그 중 코딩 순서대로 우선 처리하지 않는다. Wright et al.은 FECV에서 셀 채움 시점 이산화가 압력 출력의 불연속을 유발할 수 있음을 지적한다. https://link.springer.com/article/10.1007/s12289-025-01954-z

가령 연속적 경계 함수 g(t)=f_i(t)−f_req에 대해 g_k<0, g_{k+1}≥0이면 선형 근 추정 t_event=t_k+Δt_phys(−g_k)/(g_{k+1}−g_k) [s]. 단조이고 충분히 매끄러운 경우의 보간 근사이며 급격한 모드 전환 시에는 재적분한다. Δt와 Δt/2에서 사건시각과 분류가 수렴하는지 검증한다. TAKT의 상위 공정 진행 틱과 이 내부 시간 해상도는 동일하다고 가정하지 않는다. 실제 EMC의 충분한 Δt 범위는 not found.

## 4. (c) 독립 계수·계측 조건·적용 범위

### 4.1 이웃 분야에서 확인된 정량 근거

아래 숫자는 물성 사전분포로 자동 등록하기 위한 범위가 아니다. 서로 다른 시료/온도/시험법의 값을 합쳐 통합 범위를 만들지 않는다.

| 원 연구 | 실제 조건 및 측정값 | 적용 제한 |
|---|---|---|
| Romberg & Kotula, 2023, Additive Manufacturing 71, 103589 | DGEBA-아민/0,5,10 wt% fumed silica, 70 및 100 °C. G'' shoulder 기준 평균 젤 전환율 0.69±0.02, Flory–Stockmayer 이론의 이 계열 예측 0.58과 차이. Fig.4a. | ±0.02를 상용 EMC의 측정불확도나 공통 α_g로 간주 금지. https://pmc.ncbi.nlm.nih.gov/articles/PMC10327424/ |
| 같은 연구 | 70 °C에서 5/10 wt% 시료 동적 항복응력의 국소 최대가 α≈0.4 부근, 측정 가능 상한을 넘는 현상은 α≤0.7 부근. 100 °C에서 더 빨리 증가. Fig.5,8. | 동적 항복응력과 금형 내 실제 정상 유동 차단은 동일하지 않음. https://pmc.ncbi.nlm.nih.gov/articles/PMC10327424/ |
| Romberg et al., 2025, Rheologica Acta 64 | 0,2.5,5,10 wt% fumed silica, 70 °C 등온, OWCh 저변형 관측. 강한 filler network에서 주파수 독립 tan δ 실패. | 고충전 EMC의 α_g·shift factor 수치 및 EMC에서 성립하는 주파수 범위 not found. https://doi.org/10.1007/s00397-025-01526-7 ; https://doi.org/10.18434/mds2-3634 |
| Causon et al., 2024, Composites Part A 185 | 300×300 mm 프리폼, 약 2.1 mm 간격, 기준 시료 공극률 약 0.73. Table 4 실험 1–4: 주입 압력 96,066 / 106,050 / 97,633 / 104,410 Pa, 점도 0.1088 / 0.0922 / 0.1088 / 0.0922 Pa·s. | 등온·주입 중 경화 없음 가정. 전자 패키지 EMC 점도·압력 범위 아님. https://doi.org/10.1016/j.compositesa.2024.108355 |
| Sarojini Narayana et al., 2024 | 속경화 CRTM의 실제 3D 전면 예측 accuracy 73%라는 초록의 보고. | 정확도 정의 및 상세 독립 점도·경화계수 표: 본 조사 접근 제한으로 not found. 27% 절대 체적 오차라는 뜻으로 읽지 않음. https://doi.org/10.1080/20550340.2024.2378586 |

2023 NIST 연구의 재료 화학과 2025 OWCh 연구는 연관되어 있지만, 다른 filler loading·다른 기준의 데이터를 하나의 측정값처럼 사용하지 않는다. 해당 공개 자료의 완전한 η(T,α,γ̇) 또는 τ_y(T,α,history) 피팅 계수 및 공분산을 직접 재추정하지 않았으므로 not found. 독립 물성값으로 확정 가능한 범위는 위 논문의 조건에 국한한다.

### 4.2 물리적 식별 가능성을 먼저 확인

[수학적 결과/제안] 등온 직선 전면 관측은 K/μ 또는 h²/μ 조합을 제한할 뿐이다. 예를 들어 K→cK, μ→cμ이면 위 Darcy 유량과 전면은 그대로다(c>0). 따라서 압력·전면만으로 K와 μ를 모두 유일하게 구할 수 없다. 간격 h는 형상 계측, μ(T,α,γ̇)는 독립 재료 시험, α_g는 별도 젤 측정에 고정한다. 공정 관측으로는 장비/유로 보정계수 또는 초기상태 중 제한된 것만 보정한다.

관측 모델 y=F(θ)+ε의 가중 민감도 S_ij=(∂F_i/∂θ_j) θ_scale,j/u_i [무차원]를 계산하고 S의 열 순위/특이값을 확인한다. u_i는 동일 관측 단위의 표준불확도. 서로 거의 같은 열은 추가 독립 계측 없이는 분리하기 어렵다. 이 분석에서 매개변수 양의 제약, 압력 영점, 온도 지연도 별개 변수로 둔다. 이웃의 실측 기반 역추정 및 압력만으로 공극률 추정이 어려웠던 사례: https://doi.org/10.1016/j.compositesa.2021.106323 ; https://doi.org/10.1016/j.compositesa.2024.108355

### 4.3 운영 창과 상위 모델 전환

[제안] 운영 창은 T, α, γ̇, filler, 압력, 형상, 주입 모드의 단순 각 변수 min–max뿐 아니라 시험한 조합과 경로 이력을 기록한다. 아래는 설계 진단량이며 수치 cut-off가 확립되었다는 뜻이 아니다.

- Re=ρUh/η [무차원]: ρ kg/m³, U m/s, h m, η Pa·s. 관성 무시 가능성.
- Pe_T=Uh/a_T [무차원]: a_T 열확산율 m²/s. 열 이송·확산 비교.
- Da=t_f,ref/t_g,ref [무차원]: 동일 기준 상태와 이력에서 정의한 두 특성 시간의 비. 경화 무시 가능한지 살피는 지표이지 Da<1만으로 완전 충전 보장하지 않음.
- Y=2Lτ_y/(hΔp) [무차원]: 슬릿의 압력과 항복 제한 비교. Y≥1이면 목표 길이에서 이상적 항복 모델의 완전 발달 유동 불가(다른 조건 일정). τ_y 정의와 측정 조건 필수.
- M=Δt_meas |d ln |G*|/dt| [무차원]: 측정창 동안 변화량을 가늠하는 제안형 mutation 지표. Δt_meas s, G* Pa의 로그 미분은 기준 단위와 무관. 큰 M에서는 순차 주파수 시험을 정지 상태 측정처럼 다루지 않는다.

근거 및 모델 해석: https://link.springer.com/article/10.1007/s12289-025-01954-z ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10327424/ ; https://doi.org/10.1007/s00397-025-01526-7

[한계] 압축에 의해 간격이 크게 변하면 고정 유로망, 극단적 공기 포획/복수 자유 표면에서는 단일 x, 필러 이주·벽면 슬립·분리 및 큰 비등온성에서는 단일 평균 점도가 실패할 수 있다. 자동차 CRTM 연구가 프리폼 압축과 유동·열·경화를 함께 다룬 것은 이동 형상에 대한 상위 모델 전환의 참고 근거이다. RTM에서 우선 통로로 출구에 일찍 도달하더라도 내부 미충전이 남을 수 있다는 사례는 경로별 완전 충전을 확인해야 할 이유이다. https://doi.org/10.1080/20550340.2024.2378586 ; https://link.springer.com/article/10.1007/s12289-025-01954-z

EMC 직접 수치 cutoff, 허용 최대 형상 복잡도, 허용 압력 구간/전단률 범위: not found. 각 재료 카드에서 계측과 검증으로 결정한다.

## 5. (d) 새로운 공개 데이터와 계측 불확도

### 5.1 유동 전면·short-shot 유사 관측

| 자료 | 원자료/그림 위치 및 내용 | 확인 한계 |
|---|---|---|
| D-A: Causon et al. 2024 RTM | §5 Table 4, Fig.12 실험 장비, Fig.13–15 등 시간별 실제 전면과 역추정 지도. 대학 데이터 저장소에는 50,000개 합성 학습 사례와 4개 실험 압력 시계열 자료가 명시됨. https://doi.org/10.1016/j.compositesa.2024.108355 ; https://doi.org/10.17639/nott.7437 ; https://repository.nottingham.ac.uk/entities/product/ba4039af-ca0b-4d3b-b505-e28259483122 | 실제 short-shot EMC가 아니라 투명 금형의 진행 전면. 원 데이터 파일 내부 형식과 영상 원본, 센서 교정 불확도 not found. |
| D-B: Obertscheider et al. 2023 LCMsim | Fig.8 동일 조건 120 s 반복 충전 영상, Fig.9(c–f) 실험/계산 전면 overlay, Fig.13(a,d) 실험/계산 전면 및 (b,e) 두 계산 도구 비교. https://doi.org/10.1080/20550340.2023.2282310 ; https://opus.bibliothek.uni-augsburg.de/opus4/frontdoor/index/index/year/2024/docId/110576 | 발행처 검색 색인 본문과 대학 원문 목록 확인, 발행처 직접 열기 403. 원 영상/좌표 CSV 및 개별 기기 불확도 not found. |
| D-C: 2026 열가소성 PP 사출 결함 데이터 | Zenodo 메타데이터에 Images_dataset.rar, Dataset_labeled.zip, Quantitative_defects_and_process_parameters.csv, Mold_geometry.step 명시. 1000 조건, 조건당 5샷/2캐비티 설계, short shot 결함 면적 mm². https://zenodo.org/records/20322729 | **접근 제한 주의:** 프로젝트 데이터 허브는 영상 및 결함 자료 embargo 2027-12-31을 명시. 파일 실제 다운로드 확인 not found. 완성품 사진은 시계열 short-shot 중단 실험이 아니며 PP 냉각 고화는 화학 젤과 다름. https://zenodo.org/records/24156514 |
| D-D: 2024 CRTM | 논문 초록에서 3D 전면/열/압력 비교 확인. https://doi.org/10.1080/20550340.2024.2378586 | 구체적인 그림 번호·시계열·기기 불확도: not found(직접 열기 403). |

Causon의 실험 금형에는 내부 압력센서 23개와 입구 압력센서 1개, 10 s⁻¹ 샘플링, 전면 촬영 카메라가 있다. 기준 7층 프리폼의 금형 변형 <0.1 mm, 섬유 면적 질량 210±15 g/m². 논문 §5가 역추정에서 채택한 1% 잡음은 가정이며 실측 기기 정확도 성적서가 아니다. https://doi.org/10.1016/j.compositesa.2024.108355

Obertscheider 등의 Fig.8 동일 조건 반복 실험의 충전 면적 차이는 2%, 논문 Eq.8 전면 RMS 비교는 실험–LCMsim 7%, LCMsim–PAM-RTM 3%이다. 첫 값은 반복성 비교이지 측정기 절대불확도가 아니며, 마지막 값은 실험 검증이 아니다. 전면 RMS는 방사선 방향의 상대 차이 지표로, 체적 충전율 오차나 false-pass rate와 다르다. 논문 Fig.13 및 Eq.8. https://www.tandfonline.com/doi/abs/10.1080/20550340.2023.2282310

### 5.2 열경화·유변학·젤을 함께 보는 공개 원자료

| 자료 | 공개 위치 / 시험 | 불확도와 한계 |
|---|---|---|
| D-E: NIST mds2-2918, Romberg & Kotula (2023) | 0,5,10 wt% silica / 70 및 100 °C 등온, 70→100 °C 2단 이력. 논문 Fig.3–10의 경화도·모듈러스·동적 항복응력. 데이터: https://doi.org/10.18434/mds2-2918 ; https://data.nist.gov/od/ds/mds2-2918/ALL%20DATA.zip ; https://data.nist.gov/od/ds/mds2-2918/README.txt | 원 ZIP과 README 내부 확인 not found. 논문 그림 캡션 및 데이터 카탈로그에서 확인. |
| D-F: NIST mds2-3634, Romberg et al. (2025) | 0,2.5,5,10 wt% silica / 70 °C 등온 OWCh 데이터. 2.5 wt%의 rheology-conversion도 포함, 나머지는 mds2-2918. https://doi.org/10.18434/mds2-3634 ; https://data.nist.gov/od/ds/mds2-3634/ALL%20DATA.zip ; https://data.nist.gov/od/ds/mds2-3634/README.txt | 논문 초록, 데이터 가용성 및 카탈로그 확인. 원 ZIP/README 열기 실패, 기기 교정 수치 및 정확한 내부 열·행 위치 not found. https://catalog.data.gov/dataset/identifying-the-chemical-gel-point-of-thermoset-composites-using-optimally-windowed-chirp- |
| D-G: Salzmann et al. 2024 NIR | §2.6 DSC 기준, §2.7 샷별 교정/검증 및 본문 결과 그림. https://link.springer.com/article/10.1007/s00170-024-13671-z | raw spectrum/DSC CSV, 교정성적서 not found. 논문의 RMSEP는 관측기 예측 오차이지 개별 센서 불확도가 아님. |

Romberg & Kotula의 Fig.3 캡션에서 반복 SAOS 측정 불확도 <5%, 경화도 최대 불확도 0.0048(무차원)이 보고된다. Fig.4 보간 경화도 최대 불확도 0.0036, Fig.5 항복 응력 오차막대는 항복 전후 시험응력 차이의 절반, Fig.10(b) 2단 열이력 경화도 최대 불확도 0.0059이다. 이를 모두 표준편차 또는 95% 신뢰구간으로 재해석하지 않는다. 온도 교정과 독립 EMC 젤 시험의 불확도는 not found. https://pmc.ncbi.nlm.nih.gov/articles/PMC10327424/

D-E 카탈로그: https://catalog.data.gov/dataset/simultaneous-rheology-and-cure-kinetics-dictate-thermal-post-curing-of-thermoset-composite

[판정] 신규 NIST 두 데이터셋은 선행 S116의 DSC-only 자료에 부족했던 전환율과 기계적 상태의 대응을 검증할 좋은 후보이다. D-A는 계측된 전면/압력이라는 별도의 유동 자료이다. **두 자료를 서로 다른 재료라는 사실을 무시하고 결합하여 실제 EMC 충전-젤의 완전한 공개 데이터셋으로 만들 수는 없다.** 같은 상용 EMC lot의 실제 온도 이력·게이트 압력·정량 short-shot·동시 DSC/젤·기기 교정값이 공개된 독립 사례: not found.

## 6. 제어·기계학습·OR: 모델을 값싼 판단기로 만들기

### 6.1 Bayesian 역문제와 대리모델은 보조 계층

[확립/연구 사례] 2021 Matveev et al.은 압력과 전면으로 프리폼 물성을 추정했고, 2024 Causon et al.은 저차원 영역 ANN으로 역문제를 가속했다. Causon Table 3의 가상 시험에서는 전체 모델 EKI 1.96–2.40 h(HPC) 대 대리 EKI 0.113–0.775 s(GPU)가 보고되었다. 이는 하드웨어·ensemble 규모가 다른 해당 연구의 wall time이며 우리 엔진의 예상 속도 향상 배수가 아니다. 논문 Fig.7은 압력만으로 공극률을 복원하기가 투과율보다 어렵다는 점도 보여준다. https://doi.org/10.1016/j.compositesa.2021.106323 ; https://doi.org/10.1016/j.compositesa.2024.108355

[제안] y=F(θ)+ε, y는 센서의 Pa 또는 K, θ는 독립 측정으로 제한된 파라미터. 대리 F_s를 사용할 경우

$$
\varepsilon_s=F-F_s,\quad
y=F_s(\theta)+\bar\varepsilon_s+\xi,\quad
\operatorname{Cov}(\xi)=\Gamma_\mathrm{meas}+\Sigma_s
$$

(두 오차가 독립인 경우)로 측정 오차와 대리 오차를 구분한다. 압력 관측끼리의 공분산 단위는 Pa². 대리 검증셋에서 평균·공분산을 추정하고 실제 공정과의 구조 오차는 추가로 평가한다. Bayesian 업데이트는 예컨대

$$
\pi(\theta|y)\propto\pi_0(\theta)\,
\exp[-(y-F_s-\bar\varepsilon_s)^\top
(\Gamma_\mathrm{meas}+\Sigma_s)^{-1}(y-F_s-\bar\varepsilon_s)/2].
$$

이는 Gaussian 오차 가정에서의 식이다. 모델 오차가 강하게 입력 의존적이면 상수 공분산 가정이 부적절할 수 있다. 근거: Causon et al. Appendix B, https://doi.org/10.1016/j.compositesa.2024.108355 ; Wright et al. 2025, https://link.springer.com/article/10.1007/s12289-025-01954-z

2026 Yan et al.은 RNN 대리의 가상 압력 평균 오차 <400 Pa, 국소 투과율 역추정 평균 0.77 s를 보고한다. 저자의 데이터 가용성은 요청 시 제공이다. 실측 EMC에 대한 오차·공개 학습 파일·성공 경계 정확도 not found. https://doi.org/10.1016/j.compositesa.2026.109783

[한계] 대리모델의 매끄러움은 수치 셀 전환에서 생긴 인공 불연속에는 도움이 될 수 있지만 실제 밸브 모드 전환·유동 정지·젤이라는 물리 사건을 지워서는 안 된다. 연속 상태만 근사하고 사건 판정은 보존량과 물리 제약으로 다시 계산한다. 근거: https://link.springer.com/article/10.1007/s12289-025-01954-z

### 6.2 위험 제한형 후보 탐색

2026 Mocerino et al. 실험실 RTM 연구는 4개 압력센서와 DQN을 사용해 주입 압력을 조절하였다. 2026 Wright et al. 사전인쇄본은 여러 게이트의 압력을 제어하여 배기구 조기 도달을 피하는 방법을 시뮬레이션에서 연구했다. 실제 공장 승인 근거로는 아직 부족하다. https://doi.org/10.1016/j.compositesa.2025.109511 ; https://arxiv.org/abs/2608.29521

[제안/OR] 공통 엔진의 setpoint 탐색에는 처음부터 RL을 추가하지 않고 유한 후보 및 상태 복원에 기반한 강건한 제약 최적화를 사용한다. u=(압력 이력, 허용된 온도 이력, 주입 속도 상한), θ는 실측 기반 물성·간격·초기 경화도 불확실성이다.

$$
\min_{u\in\mathcal U}\;
\mathbb E_\theta[c_t t_\mathrm{cycle}+c_E E+c_s I_\mathrm{scrap}]
$$
$$
\text{s.t. }\Pr_\theta
\{f(t_{\max})\ge f_{\mathrm{req}},\ t_f<t_b,\
p_i(t)\le p_{i,\max}\ \forall i,t,\
\text{배기/제품 제약 만족}\}\ge 1-\epsilon .
$$

c_t 비용/s, t_cycle s, c_E 비용/J, E J, c_s 비용/샷, I_scrap∈{0,1}; ε는 허용 실패확률(무차원), U는 실제 장비 제약으로 승인한 입력 집합. 장비 안전 상한은 확률제약 밖에서도 독립 강제하고, 기대 경제 비용을 낮추기 위해 장비 제약을 위반하지 않는다. 재료 경화도, 압력, 시간뿐 아니라 속도 증가로 인한 제품 결함도 별도 검증 전에는 모델이 보장하지 못한다.

[제안] 동일한 θ 샘플을 후보마다 재사용하여 비교 잡음을 줄인다. 후보 탐색에 사용한 샘플과 최종 평가에 사용하는 독립 샘플을 분리한다. 채택 레시피의 잘못된 성공판정 위험은 실제 홀드아웃으로 따로 측정한다. 공정의 경제적 최적 ε, c_s, 시간/전력 비용 및 실측 분포: not found. 위 제약 및 비용은 설계 제안이며 두 제어 연구가 이 목적함수를 검증했다는 의미가 아니다.

### 6.3 통계: competing risks와 보류 상태

임상 역학의 경쟁 사건은 다른 사건이 먼저 발생하면 관심 사건이 발생할 수 없는 구조를 다룬다(Sørensen, Horváth-Puhó, Peacock, 2026, Clinical Epidemiology 18, 574928). 이와 유사하게 충전 중 영구 차단, 투입량 부족, 종료가 먼저 발생하면 성공 충전을 관측할 수 없다. https://doi.org/10.2147/CLEP.S574928

[제안] 한 샷의 관찰 종료까지 처음 결정된 원인 J와 시각 t만 모은다. 구간 k 시작의 아직 사건 없는 샷 수 Y_k, 원인 j의 사건 수 d_jk, 전체 d_k=Σ_j d_jk, 생존(미결) 비율 S_k를 두면 이산 누적 발생 추정은

$$
\hat S_k=\hat S_{k-1}(1-d_k/Y_k),\quad
\hat F_j(k)=\sum_{\ell\le k}\hat S_{\ell-1}d_{j\ell}/Y_\ell .
$$

S_0=1, F_j는 모든 초기 샷 기준 누적 발생 확률, Y_k는 건수. 이는 독립적인 행정 검열 등의 전제에서 Aalen–Johansen형 추정으로 해석한다. 시험 계획이 일괄 중단 시각까지라면 성공 전 샷을 무조건 검열로 넣지 말고, 미완성 불량과 의도적인 관측 중단을 구분한다. 원인별 성공률의 분모에서 젤화 실패를 제외하면 생산 성공률을 과대평가할 수 있다. 우리 모델은 물리 상태를 알므로 통계가 지배방정식을 대체하지 않으며, 샷별 변동과 검열된 검증 실험의 집계에만 적용한다. 출처: https://www.dovepress.com/an-introduction-to-competing-risks-in-epidemiology-peer-reviewed-fulltext-article-CLEP

### 6.4 Conformal / 유한 표본의 잘못된 성공판정 제어

Angelopoulos, Bates, Fisch, Lei, Schuster (ICLR 2024)의 conformal risk control은 교환가능성 등 조건에서 단조 손실의 기대값을 제어한다. 이는 EMC에 적용 완료된 알고리즘은 아니다. https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html

[제안] m의 물리적 실측값을 얻는다면 별도의 교정 샷마다 s_i=hat m_i−m_i [s] (과대예측 방향 오차)를 기록한다. 교환 가능한 교정 샷 n개에서 s_(ceil((n+1)(1−ε)))를 상한 q로 선택하고 해당 순위가 n을 넘으면 +∞로 보류한다. 새 샷에서 hat m−q>m_req일 때만 통과 후보로 취급한다. 이는 주변적(marginal) 보장이지 배합별·극단적 조건별 보장이 아니며 모델의 물리 가정이 성립하지 않는 조건에서의 안전 보장이 아니다. 실제 차단 시각 또는 반사실적 m가 관측되지 않는 경우 이 방법은 그대로 적용할 수 없다. 대신 관측 가능한 이진 실패 및 사전에 정한 점수로 위험 제어 계약을 설계한다.

$$
L_{\lambda,i}=\mathbf1\{\text{모델이 안전으로 통과시키고 실제 샷은 실패}\},\qquad
\hat R_\lambda=\frac1n\sum_i L_{\lambda,i}.
$$

λ는 보수성 임계값; λ를 증가시키면 통과 집합이 줄어드는 규칙으로 둔다. 이 손실은 전체 샷 기준 위험이다. 실패 샷에 조건부인 FP/(실제 실패 샷 수), 통과 샷 중 실패 비율 FP/(통과 샷 수), 보류율도 별도로 보고한다. 분모가 0이면 undefined이다. 어떤 비율을 ε와 비교할지 사전등록한다. 새 재료·새 lot에서 교환가능성이 보장되지 않으면 보류하고 재교정한다. 근거: https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html

독립 이항 시험에서 잘못된 성공판정이 0건이어도 위험이 0이라고 단정할 수 없다. 신뢰수준 1−a의 단측 상한은 (1−p_U)^n=a에서 p_U=1−a^(1/n)로 직접 유도된다. 예를 들어 a=0.05, 위험 0.05 이하라는 예시 목표는 적격 독립 시험 최소 59건에서 0건일 때 만족한다. 이는 제조 표준의 허용값이나 실제 표본 수가 아니라 정확 이항식의 산술 예이다. 반복 프레임을 독립 샷으로 세지 않는다.

## 7. (e) 사전 고정 홀드아웃 계약: 두 개의 공개 컴포넌트 시험과 하나의 통합 시험

FDA 2023 의료기기 계산 모델 신뢰성 지침은 모델 사용 맥락과 위험에 맞는 검증을 권고한다. NASA-STD-7009B(2024)는 프로젝트 차원의 수용 기준 정의와 승인 및 모델 생애주기 신뢰성 평가를 다룬다. 이 두 규정은 TAKT 몰딩에 강제 적용되는 표준이 아니다. 검증 증거의 계층과 용도별 요구 수준을 차용한다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://standards.nasa.gov/node/263

### 7.1 H-A: 실제 RTM 유동 경로에 대한 공개 홀드아웃

[제안] Causon 2024 데이터의 Experiment 3(벽을 따른 후반 우선 통로)를 통째로 홀드아웃한다. 동일 형상의 실험 1/2/4를 학습·교정 자료 후보로 쓰되 실험 3의 압력 결과와 전면 그림은 평가자가 봉인한다. 이는 기존 논문의 역추정 결과를 재사용하는 것이 아니라 우리 축약 유동망의 독립 예측을 시험한다.

| 항목 | 계약 |
|---|---|
| 입력 형상 | 프리폼 300×300 mm, 2.1 mm 명목 간격. 실험 3의 양 벽 후반에서 5 mm strip 제거, 실제 형상·경계와 기준 프리폼 정보를 사전 제공. 논문 §5.1, §5.4. |
| 입력 이력 | t=0 주입 개시, 등온·무경화·고정 점도 0.1088 Pa·s, 입구 압력 명목 97,633 Pa(Table 4). 실제 입구 압력 이력과 출구 압력 기준을 원자료에서 입력으로만 확인. 등온 절대 온도 및 출구 절대압, 명목 압력의 정확한 시간 파형: not found. 명목 값과 실측 이력을 구분한다. |
| 훈련 | 실험 1/2/4와 독립 투과율 자료로 저항망/공극률 고정. 실험 3으로 투과율·보정계수 튜닝 금지. 이웃의 데이터에서 재료 독립 투과율의 완전한 lot별 원측정값 not found이면 절대 정량 승인 보류. |
| 출력 | 내부 위치별 p(t) [Pa], 전면 x(t) [mm], 각 센서 도달 시각 [s], 포획 영역 면적 [mm²]; 같은 시간과 좌표에서 비교. |
| 검증 기준 | Fig.15의 실제 사진 행 및 대학 저장소 실험 3 압력 시계열. 논문의 posterior map은 정답 대신 참고. 카메라 이미지 원본/프레임 동기 오차 not found. |
| 상태 | 입력 및 관측 파일의 내부 확인·실제 계산 미실행. 부분 재현 계약이며 실험 3에서 절대 오차와 통과 여부 not found. |

출처: https://doi.org/10.1016/j.compositesa.2024.108355 ; https://doi.org/10.17639/nott.7437 ; https://repository.nottingham.ac.uk/entities/product/ba4039af-ca0b-4d3b-b505-e28259483122

이 계약이 성공해도 경화-유동 결합의 EMC 검증은 아니다. 공극률/투과율/출구 기준이 완전한 경우 공통 저항망과 도달 사건의 검증으로만 등록한다.

### 7.2 H-B: NIST 열이력·항복응력 및 젤 측정 홀드아웃

[제안] mds2-2918의 5 wt% fumed silica 2단 온도 이력을 통째로 홀드아웃하고, 동일 배합의 70/100 °C 등온 이력으로 재료 반응 및 유변학 상태함수를 식별한다. NIST의 원 연구는 특정 전환율 이후에 온도를 올려 출력 형상의 안정성/경화 속도를 개선하는 것이 목적이었다. 우리에게는 이력 변화 시 경화와 유변학 추적의 시험이다.

| 항목 | 계약 |
|---|---|
| 재료 | 해당 DGEBA-아민/5 wt% fumed silica. 다른 상용 EMC로 치환하지 않음. |
| 입력 이력 | 343.15 K에서 시작한 첫 등온 구간 → 실제 기록된 승온 이력 → 373.15 K 등온. 논문의 전환율 0.36 부근에서 전환하는 설계 근거는 훈련 조건 정의의 참고일 뿐; 블라인드 검증에서는 실측 T(t) 입력을 먼저 제공하고 해당 α(t), G*, τ_y(t)는 봉인. 정확한 승온 시작 s, ramp rate 및 원파일 열 이름: not found. |
| 초기 조건 | 실제 실험 혼합/장착 시점에 맞춘 α_0, 가열 전 이력; 원자료로 확인 전 임의 α_0 튜닝 금지. |
| 출력 | Raman 전환율 α(t), 동적 τ_f(t) [Pa], G'(t),G''(t) [Pa], 지정 전환율 도달시간 [s]; Fig.10(a–d) 대응. 측정 상한을 넘는 값은 구간/검열 관측으로 처리. |
| 독립 젤 측정 | mds2-3634의 70 °C/5 wt% OWCh를 사용해 화학적 젤 판정 기준별 불일치 측정. 본 시험을 DSC 기반 전환율의 젤로 강제 동일시하지 않음. 이 데이터에서도 독립 시료/시험 분리 필요. |
| 평가 | Fig.10(b) 전환율 최대 불확도 0.0059라는 저자 보고를 불확도 예산에 반영. τ_f의 Fig.5 오차막대 정의 사용. α_g,chem 산출과 OWCh fit 불확도는 원자료 열람 전 not found. |
| 상태 | 원 ZIP 존재 메타데이터 확인; 내부 파일/온도 파형 및 예측 실측 오차 not found. 홀드아웃 실행 안 함. |

출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC10327424/ ; https://doi.org/10.18434/mds2-2918 ; https://doi.org/10.18434/mds2-3634 ; https://doi.org/10.1007/s00397-025-01526-7

H-A/H-B는 공개 논문 결과를 연구자가 이미 읽었으므로 현재 작성자에게 완전히 비공개인 검증은 아니다. 실제 검증 시에는 독립 담당자가 데이터를 관리하여 원 관측계열을 공개하기 전에 모델 버전/계수와 예측 결과를 봉인해야 한다. 학습에 논문의 전체 조건 피팅값을 사용하거나 홀드아웃 자료의 실측 α로 예측을 보정하면 누설이다.

### 7.3 H-C: 실제 EMC의 신규 통합 블라인드 시험

[제안 시험 설계; 수치 모두 설명용, 생산 권고 아님] 동일 EMC lot의 독립 등온 및 비등온 DSC, 실제 전단률에서의 점도/항복 시험, 젤 기준 시험을 선행한다. 검증 금형은 단일 게이트 2분기 구조로 고정하여 평균 충전율과 마지막 전면의 차이를 시험한다. 예시: 각 경로 L=40 mm, w=5 mm, h_A=0.5 mm, h_B=0.35 mm, 개별 배기, 자유 체적은 실제 CAD와 측량값으로 제공. 재료 초기 상태부터 실제 예열 이력을 입력받는다. 해당 장비 및 재료의 안전 승인 범위를 먼저 확인하고 나서 구체 레시피를 사전등록한다. 설명용 입력 예: 금형 설정 175 °C(448.15 K), 주입 차압 0→4 MPa를 1 s에 선형 증가, 이후 4 MPa를 최대 10 s 유지. 이는 실험 가능한 설계 템플릿이며 해당 압력·온도가 상용 EMC에 유효하다는 근거 또는 이미 실행한 조건은 아니다. 선행 조사에서 보고한 실측 일반 조건을 재현하는 것도 아니다. 기초 유로 및 검증 방법을 차용한 출처: https://doi.org/10.1016/j.compositesa.2024.108355 ; https://doi.org/10.1007/s00397-025-01526-7 ; https://standards.nasa.gov/node/263

- 실제 입력: p_in(t), p_vent(t), T_w(t), 재료 온도·초기 α, 치수, 주입 모드, 질량. 센서별 실제 샘플·지연·교정 정보 포함.
- 독립 출력: 각 유로 말단 압력 및 도달 시각, 별도 동일 조건 샷의 사전 지정 중단 시각 이미지 및 질량, 실제 미충전/결함 검사, 독립 젤 시간·시험 기준. 차압과 유량 둘 다 강제하지 않고 실제 제어 모드에 따라 선택한다.
- 비교군: 동일 lot의 단순 단일 경로를 교정용으로 사용, 두 분기 시험은 봉인. 가능하면 검증 조건이 완전 충전/경계/차단을 포함하도록 사전 시험 설계한다. 실제 결과를 보고 테스트 조건을 바꾸지 않는다.
- 기준 입력 이력이 명목 예와 다르면 실제 이력으로 예측하되 관측 결과 공개 전 예측과 입력 hash를 봉인한다.
- 실제 시험 실행·결과·허용차의 제품 승인값: not found.

### 7.4 단위가 있는 오차와 사전에 정할 수용 기준

[제안] 시간 오차 e_t=hat t−t_obs [s], 압력 RMSE_p=sqrt(Σ_i(hat p_i−p_i)²/N) [Pa], 전환율 RMSE_α=100 sqrt(Σ_i(hat α_i−α_i)²/N) [percentage points], 전면 거리 RMSE_x [mm]. N은 시간 정렬된 사전 정의 측정점 수. 샷당 요약 후 샷 간 통계를 내고 조밀한 한 샷이 전체를 지배하지 않게 한다.

$$
e_A=|A_\mathrm{pred}-A_\mathrm{obs}|\;[\mathrm{mm}^2],\quad
d_\mathrm{mask}=\frac{|M_\mathrm{pred}\triangle M_\mathrm{obs}|}{|M_\mathrm{cavity}|}.
$$

대칭차집합 면적을 캐비티 자유 면적으로 정규화(무차원). 합산 부피 판정은 별도로 하며 광학 이미지가 일정 두께를 대표하는 경우만 면적과 부피를 연결한다. 방사형 단일 전면이라면 방사선별 거리 오차를 mm로도 기록한다. 근거(실험/전면 평가 방법): https://doi.org/10.1080/20550340.2023.2282310 ; https://doi.org/10.1016/j.compositesa.2024.108355

| 사전 승인 항목 | 기준을 정하는 방법 | 불확도/보류 |
|---|---|---|
| 각 경로 충전 시각 | 공정 판단이 바뀌는 시간 여유 δ_t를 초 단위로 정의 | 이벤트 위치/적분 오차·센서 지연이 δ_t보다 크면 판정 보류 |
| 전면/충전율 | 허용 미충전 면적/부피를 실제 도면 및 검사 기준으로 정함 | 픽셀 교정, 깊이·간격, 시편 반복성 및 실제 검출한계 반영 |
| 젤 및 항복 | 다른 기준의 차이를 포함한 시간/전환율 요구 오차 | 젤 관측법 불일치나 측정 상한 초과는 검열·보류 처리 |
| 성공/실패 | 허용 잘못된 성공판정 확률 ε, 분모, 독립 샷 수, 보류율 정의 | 샷 단위 신뢰구간, lot별 편차, 경계조건 이탈 기록 |
| 경제/제어 | 허용 cycle time/전력/불량비, 레시피 안전 제약 | 실제 비용 미확정이면 경제 최적화 결과는 시나리오 평가로 한정 |

NASA/FDA의 용도와 위험에 맞는 검증 틀 참고: https://standards.nasa.gov/node/263 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions

가령 δ_t를 제품/설비 요구로 0.5 s라고 사전 결정하고 입력·계측·수치오차에 대한 확장 불확도가 0.2 s인 가상 상황에서는 |e_t|+0.2≤0.5 s를 보수적 통과 규칙으로 선택할 수 있다. 숫자는 계산 예시일 뿐 경험적 허용값이 아니다. 일반적인 7% 전면 RMS나 4.4% NIR RMSEP를 이 기준으로 복사하지 않는다. 허용오차를 만족시키지 못했을 때 재측정 또는 모델 수정 후 신규 홀드아웃을 만들고 기존 결과는 그대로 보존한다.

## 8. TAKT 공통 엔진에 대한 구체적 변경 제안

기존 프로젝트 설명상 공통 엔진은 시간·상태·경계·재생을 관리하고 공정별 어댑터가 재료/형상을 제공하는 구조이다. 이를 전제로 한 신규 인터페이스 제안이며 실제 구현 완료 선언은 아니다.

~~~yaml
model_id: emc_fill_gel_adjacent_v1
base_model: emc_transfer_fill_gel_v1
material_card:
  chemistry: cure_ode
  rheology: eta_T_alpha_shear
  gel_criterion: measured_chemical_gel
  yield_model: optional_only_if_measured
  measurement_domain: joint_conditions_and_history
  uncertainty: parameter_covariance_and_method
  required_provenance: [lot, test_method, data_hash, source_url]
geometry:
  graph: [pot, runner, gate, cavity_paths, vents]
  independent_measurements: [gap, width, length, free_volume]
state:
  physical: [temperature, conversion, parcel_age, fill_volume, pressure]
  observer: [sensor_delay, posterior_parameters, surrogate_error]
events:
  [last_required_region_filled, local_chemical_gel,
   permanent_path_block, temporary_flow_limit,
   early_vent_arrival, shot_exhaustion, timeout]
output:
  [fill_by_region, fill_fraction, event_time, failure_cause,
   margin_or_censored_bound, uncertainty, domain_flag]
validation:
  [analytic_flow, thermal_rheology_holdout, front_pressure_holdout,
   independent_emc_coupled_holdout]
decision:
  [pass, fail, indeterminate, out_of_domain]
~~~

실행 순서: (1) 슬릿 x² 해석해와 유로 질량보존, event root 단위 시험; (2) D-E/D-F 파일 확보 및 독립 재료 시험의 상태·젤 판정 비교; (3) D-A 실제 유동망 검증; (4) EMC 동일 lot 결합 실험; (5) 필요할 때만 관측기·대리·후보 탐색을 추가한다. 물리적 결합이 검증되지 않았는데 ML 검증만 통과했다고 승격하지 않는다. 일반 조사보다 추가한 것은 필러 유동상실 기준, 관측기, 역추정 오차, 실제 전면/압력 공개 자료와 위험 계약이다.

[판정] 게임/교육용 모형은 구성식과 보존/사건 코드 검증 후 명시된 가정에서 실험 후보를 생성할 수 있다. 실제 공정 조건 자동 추천에는 독립 물성 및 대표·경계 조건의 EMC 홀드아웃을 요구한다. 실제 설비 제어와 제품 출하 판정을 위해서는 추가 검증을 거친 안전 제약 및 권한이 필요하다. 용도 구분 참고: https://standards.nasa.gov/node/263 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions

## 9. 조사 한계 및 채택 여부

- GitHub 일반 보고서를 읽고 URL 목록을 확인하여 새 자료 중심으로 작성했다. 검색으로 제공된 발행처 원문 발췌, 공개 본문, 공식 표준 설명, 데이터 카탈로그를 구별하였다. 일부 발행처 직접 접근 403, PMC 보안 확인 화면, DOI 및 저장소 열기 오류가 있었다. CRTM 73% 정확도의 정확한 분모, 논문의 상세 계수표, 유료 표준 전문은 not found.
- NIST mds2-2918/3634와 Nottingham mds2 유사 데이터의 공개 메타데이터를 찾았지만 ZIP 및 README/개별 압력 파일을 실제 파싱하지 않았다. 공개 URL을 제시했으며 파일 내부 행·열 위치나 계산 결과를 꾸며 넣지 않았다. 2026 PP 이미지 자료는 embargo가 명시된 메타데이터만 확인하였다.
- 인용한 NIST 및 RTM 수치는 각 실험 조건에 한정된다. 동일 상용 EMC의 온도/압력/전면/화학 젤/유동 차단 전체 이력 및 독립 계수와 교정 불확도를 한 번에 갖춘 공개 자료 not found.
- 신규 홀드아웃은 계획만 수립했다. 입력 이력에 결측이 남은 공개 사례를 성공 검증으로 간주하지 않았다. 수치 시험 결과, 제품 허용오차, EMC 재료 파라미터는 not found.
- 별도 항복모델, 경로별 사건, Bayesian 역추정, 위험 제한 최적화, H-C 예시 형상/압력/온도는 사용자 지정이 아닌 연구 설계 선택이다. 특히 항복모델 및 ML/RL은 필수 채택이 아니라 독립 증거에 따라 선택한다.
- 결론: **기본 물리모델 구현 후보 유지, 젤 관측 계약·유동 차단·경로별 사건·위험 판정 강화 채택 권고, 실제 EMC 독립 정확도 승인 보류.**

## 10. 이 관점이 우리 사례에서 바꾸는 것 → 출처

| ID | 바꿀 내용 | 근거 URL |
|---|---|---|
| A01 | 화학 젤점과 필러의 물리적 유동 한계를 분리하고 저변형 chirp+전환율 계측 후보 추가 | https://doi.org/10.1007/s00397-025-01526-7 ; https://doi.org/10.1016/j.addma.2023.103589 |
| A02 | 독립 물성, 간격, 게이트/배기, 센서 시험 조건을 카드로 고정. RTM 투과율을 EMC 상수로 복사하지 않음 | https://www.iso.org/standard/79944.html ; https://doi.org/10.1016/j.compositesa.2024.108355 |
| A03 | 다경로 최종 충전 및 배기 조기 도달, 압력 제한 사건 분리 | https://link.springer.com/article/10.1007/s12289-025-01954-z ; https://arxiv.org/abs/2608.29521 |
| A04 | NIST의 2단 온도 및 OWCh 데이터를 새로운 독립 컴포넌트 홀드아웃으로 등록 | https://doi.org/10.18434/mds2-2918 ; https://doi.org/10.18434/mds2-3634 |
| A05 | 실제 전면·압력의 유로망 검증과 반복성/도구간 비교를 구분 | https://doi.org/10.17639/nott.7437 ; https://doi.org/10.1080/20550340.2023.2282310 |
| A06 | 센서 관측기 샷 단위 검증, 독립 물성의 식별성 및 대리 오차 공분산 반영 | https://link.springer.com/article/10.1007/s00170-024-13671-z ; https://doi.org/10.1016/j.compositesa.2021.106323 ; https://doi.org/10.1016/j.compositesa.2024.108355 |
| A07 | 대리모델/RL은 검증된 물리 모델의 가속/보조, 물리 사건을 유지 | https://link.springer.com/article/10.1007/s12289-025-01954-z ; https://doi.org/10.1016/j.compositesa.2026.109783 ; https://doi.org/10.1016/j.compositesa.2025.109511 |
| A08 | 경쟁 원인·검열·거짓 통과·보류를 분리하고 샷 단위 위험 계약 적용 | https://doi.org/10.2147/CLEP.S574928 ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html |
| A09 | 사용 용도에 맞는 검증 도메인과 허용오차 사전등록, 결측/외삽 시 보류 | https://standards.nasa.gov/node/263 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions |
