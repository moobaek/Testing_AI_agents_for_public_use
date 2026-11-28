---
id: X045-webgpt
question_id: X045
domain: manufacturing-processes
source: webgpt
title: 금속 적층 제조의 잔류응력과 변형
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #22 — 다른 제조 산업에서도 축약 물리 모델이 실측 잔류응력과 형상 오차를 예측하는지 시험할 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X045 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X045 연구 보고서 — 레이저 분말베드융합(LPBF)의 층별 잔류응력·부품 변형 축약 열-기계 모델

조사일: 2026-11-28. 대상: 금속 적층제조 공정의 공통 물리 엔진 어댑터. 일반 웹 검색으로 NIST 공식 과제 설명·측정 결과 문서·공개 데이터 카탈로그, 연구자 원 논문과 연구기관 자료를 비교했다. Deep Research는 사용하지 않았다.

## 0. 결론 및 판정의 범위

**추천: 층 활성화(layer activation) + 공간별 열 이력 + 고유변형률(inherent strain, IS) 또는 수정 고유변형률(MIS) + 준정적 유한요소 평형 + 기판/지지대 제거 재평형.** 빠른 변형 예측과 잔류응력 예측은 별도의 검증 등급으로 관리한다. 레이저 출력·속도·스캔 순서를 바꾸는 실험에는 열전달을 생략한 고정 IS만 사용하면 안 된다. 별도로 에너지 수지가 보존되는 열 모델 및 공정 조건별 국소 변형률 추출을 결합한다. 근거: Ganeriwala, Hodge, Solberg (2021), Computational Materials Science 187, 110112, https://doi.org/10.1016/j.commatsci.2020.110112 ; Dong et al. (2021), Additive Manufacturing 47, 102345, https://doi.org/10.1016/j.addma.2021.102345 ; Markovic et al. (2026), Progress in Additive Manufacturing, https://doi.org/10.1007/s40964-026-01860-z .

| 단계 | 추천 모델 | 산출물 | 채택 조건 |
|---|---|---|---|
| M0 (기준) | 층별 고유변형률 + 선형 탄성 | 적층 완료/절단 후 변위, 평균 응력의 탐색값 | 동일 합금·장비·스캔 레시피, 변위 독립 검증 |
| M1 (우선 개발) | 열 네트워크/조대 열 FE + 이방성 IS/MIS, 온도 의존 기계 물성 | 층별 온도, 잔류 탄성변형률, 응력, 변위 | 온도·응력·변위 각각 독립 검증, 열변형 중복 계산 방지 |
| M2 (비교 기준) | 층 또는 스트라이프 묶음 가열/블록 덤프 + 열탄소성 FE | 거시 온도장, 응력장, 변위장 | 온도 물성·경계·메시 수렴 및 실측 비교 |
| M3 (고충실도 국소) | 이동 Gaussian/체적 열원 + 국소 열탄소성, 필요시 상변태/유동 | 용융부 열 이력, IS 라이브러리, 국소 기준값 | 열원 및 국소 물성 독립 보정; 전체 부품 실시간 모델과 분리 |

표는 연구 결과를 바탕으로 설계한 **제안 등급**이며 NIST의 등급 체계가 아니다. 근거: Williams, Davies, Hooper (2018), Additive Manufacturing 23, https://doi.org/10.1016/j.addma.2018.05.038 ; Setien et al. (2025), Metals 15(2), 180, https://doi.org/10.3390/met15020180 ; Bayat et al. (2020), Additive Manufacturing 36, 101508, https://doi.org/10.1016/j.addma.2020.101508 .

확립된 사실: 열입력·구속·비가역 변형에 의해 냉각 후에도 자기평형 잔류응력이 남으며, 기판을 절단하면 재분배되어 변형이 나타난다. 통상적인 실무: 다수 물리층을 계산층 하나로 묶고, 각 층을 활성화하여 FE로 평형을 해석한다. 논쟁/제한: 하나의 IS 텐서가 모든 형상, 스캔 방식, 재료로 전이된다는 주장; 표면 변위만 맞으면 내부 응력도 맞는다는 주장; 묶음층의 보편적 최적 두께. 이러한 보편성은 입증되지 않았다. 특히 Dong et al.은 기존 MIS의 응력 과대예측을 확인했고 Markovic et al.은 얇은 캔틸레버에서 IS 전이의 실패를 보고했다. https://doi.org/10.1016/j.addma.2021.102345 ; https://doi.org/10.1007/s40964-026-01860-z ; Bugatti & Semeraro (2018), Additive Manufacturing 23, 329–346, https://doi.org/10.1016/j.addma.2018.05.041 .

가정 및 한계: 첫 목표는 정상적으로 융합된 금속 LPBF 부품의 거시적 as-built 잔류응력과 부분 또는 전체 분리 후 변형이다. 초기 IN718, 소변형/준정적 거동을 가정한다. 균열 발생, 키홀, 기공의 생성, 분말 비산, 조직 변화, 피로수명은 기본 모델의 검증 목표에 포함하지 않는다. 대변형·접촉·파손·상변태가 필요한 경우 별도 해석을 요구한다. 아래 수식은 문헌의 공통 물리에서 도출한 구현 제안이고, 승인되지 않은 숫자는 명시적으로 제안값으로 표시한다. 이번 작업은 실제 시뮬레이터를 구현하거나 A/B 시편을 해석해 실측 오차를 산출한 실행 보고서가 아니다. 원시 파일의 모든 바이트를 다운로드/검사하거나 새 형상 블라인드 시험을 완료하지 않았다. 해당 실적은 not found/미실행이며 임의의 성공 수치를 만들지 않았다.

## 1. 공정 경계 및 매 층에서 알려져야 하는 입력

### 1.1 물리 경계와 상태 정의

공정 시작은 기판 설치·예열 및 최초 분말 도포, 종료는 마지막 레이저 노광 이후 냉각과 별도의 기판/지지대 제거 이벤트다. 출력은 장비의 적층 좌표계와 측정 좌표계가 명시된 고체 상태이다. 비교할 상태를 S0(초기), Sk−(k층 가열 전), Sk+(k층 가열 직후), Sk,cool(다음 층 도포 전), Sattached(모든 적층 및 냉각 종료, 기판 결합), Scut(부분 절단), Sfree(완전 제거)로 구분한다. Sattached와 Scut를 섞으면 측정 대상이 달라진다. 근거: NIST AMB2022-01 §2, §3.3–3.4, §4.2 https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems ; Praniewicz, Fox, Tarr (2023), Integrating Materials and Manufacturing Innovation 12, 386–396, https://doi.org/10.1007/s40192-023-00310-w .

| 층 시작 전 정보 | 기호/단위 | 출처 또는 측정 방법 | 결측 처리(제안) |
|---|---|---|---|
| CAD, 슬라이스 마스크, 층 높이, 단면 및 지지체/기판 | Ω_k [m³ 영역], Δz [m], 단면 A [m²] | STEP/STL, 실제 슬라이서; NIST mds2-2607 https://doi.org/10.18434/mds2-2607 | 두께/지지체/연결 경계 미정이면 응력 출력 보류 |
| 계획된 레이저 경로 및 노광 순서 | (x(t),y(t),z_k) [m], θ [rad], on/off, t [s] | 컨트롤러 XYPT 로그/계획; https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems | 단순 모델만 허용; 스캔 최적화 금지 |
| 광출력, 속도, 해치 간격, 스폿 | P [W], v [m/s], h_s [m], r_b [m] | 설정값 및 교정 측정; https://doi.org/10.18434/mds2-2607 | 실측과 명령값을 별도 저장 |
| 층간 대기, 리코팅, 다른 부품 스캔 | Δt [s], 인접 부품 열원 | 시간순 작업 로그; https://doi.org/10.18434/mds2-2607 | 일정 고정값으로 대체 시 적용범위 표시 |
| 이전 층의 상태 | T(x), u(x), εᵖ(x), ε*(x), 활성 마스크 | 직전 계산 상태, 이전 센서 자료 | 재시작 시 전체 상태 복원, 초기화 금지 |
| 분말, 고체, 기판 열물성 | ρ [kg/m³], c_p [J/(kg K)], k [W/(m K)], L_f [J/kg], T_s,T_l [K] | 공급사/독립 실험의 온도 의존 자료; https://doi.org/10.1016/j.addma.2018.05.038 | 분말 k_eff와 고체 k를 분리, 합금별 출처 기록 |
| 기계 물성 | E(T), σ_y(T), H(T) [Pa], ν [-], α(T) [K⁻¹], 점소성/회복 계수 | 인장, 고온 인장/압축, 열팽창 시험; https://doi.org/10.1016/j.matdes.2022.111048 | 실측 없는 곡선은 불확실한 선험값, 외삽 금지 |
| 열 경계와 기판 고정 | T_plate(t), T_gas(t) [K], h_c [W/(m² K)], ε_rad [-], 열접촉 저항 [m² K/W] | 열전대, 고정 구조/가스 조건; https://doi.org/10.18434/mds2-2607 | 단순화 여부를 명시, 구속 불확실성 전파 |
| 이전까지 실측된 공정 관측 | 열화상, 광다이오드, 리코팅 결함 등 시간/위치 태그 | NIST 열화상 및 스크립트 https://doi.org/10.18434/mds2-2715 | 센서가 없는 경우 예측값만 사용하고 상태 품질 표시 |

시점 규칙(제안): 층 k의 실제 노광 로그·온도는 층 k의 실행 이후에만 관측될 수 있다. 사전 예측에는 계획과 k−1까지의 계측만 사용한다. 나중에 수집된 로그를 사용한 재현은 replay 모드로 명시한다. 사후 XRD/중성자/절단 후 변위는 학습 또는 검증용 라벨이지 미래 층의 입력이 아니다.

### 1.2 AM-Bench 2022 IN718의 초기 재현 조건

NIST AMMT의 AMB2022-01 브리지: 약 75 × 12 × 5 mm(길이 × 높이 × 폭), 12개 다리와 오버행, L10에는 분말이 남는 내부 얇은 벽이 있다. 동일 기판 위 네 브리지는 명목상 동일 형상이다. 기판은 IN718, 100 mm 정사각형 × 12.5 mm 두께이며 나사 고정/하부 베이스플레이트 접촉이 존재한다. 따라서 부품만 고정시키는 이상화와 실제 지지 강성의 차이를 확인해야 한다. NIST §2.1–2.3: https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems .

| 명령/측정량 | AMB2022-01 수치 | 출처 |
|---|---:|---|
| 레이저 공칭 출력 | 285 W | Zhang et al. (2024), Integrating Materials and Manufacturing Innovation 13, 185–200, https://doi.org/10.1007/s40192-023-00338-y |
| 스캔 속도 | 960 mm/s | https://doi.org/10.1007/s40192-023-00338-y |
| 스폿 직경 | 77 µm D4σ | https://doi.org/10.1007/s40192-023-00338-y |
| 해치 간격 | 110 µm | https://doi.org/10.1007/s40192-023-00338-y |
| 명목 물리층 두께 | 40 µm | https://doi.org/10.1007/s40192-023-00338-y |
| 스캔 방향 | 홀수 Y, 짝수 X; 90° 교대 | https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems |
| 가스 | Ar 390 L/min; 최대 산소 <1000 ppm | https://doi.org/10.1007/s40192-023-00338-y |
| 적층 동안 기판/챔버 온도 | 기판 최대 약 82–86 °C, 챔버 약 27–30 °C; 약 6 h build | https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems §2.3.3 |
| 전체 전기 소비, 냉각기·가스 순환·리코터별 전력 | not found | https://doi.org/10.18434/mds2-2607 (입력 카탈로그 범위 확인, 전력계 데이터 미확인) |
| 해당 분말 lot의 전 온도 구간 독립 측정 ρ,c_p,k,α,E,σ_y,점소성 및 회복계수 완전 세트 | not found | https://doi.org/10.18434/mds2-2607 (밀 시험 성적서와 PSD 자료가 있으나 완전한 열기계 물성 세트의 확보는 별개) |

단순 계산으로 위 공칭값의 레이저 선 에너지 P/v = 0.296875 J/mm, 체적 에너지 지표 P/(v h_s Δz) ≈ 67.47 J/mm³이다. 이는 명령값 기반 산술 결과이고 흡수 열이나 응력의 실측값, 실제 공정 창 또는 전기 사용량이 아니다. 입력값 출처: https://doi.org/10.1007/s40192-023-00338-y . 동일 체적 에너지라도 빔 크기·스캔 순서·냉각 시간이 다르면 이 모델의 열 이력 입력은 서로 다르므로 동일 IS를 강제하지 않는다. 근거: Ganeriwala et al. (2021), https://doi.org/10.1016/j.commatsci.2020.110112 .

## 2. 지배 방정식과 축약 구현

### 2.1 이동 열원 및 에너지 수지 [확립된 연속체 수지 + 제안 열원]

열전도 기반 모델은 체적 엔탈피를 저장하며, 상변화가 필요하면 잠열을 포함한다. 고충실도 전체 용융풀 유동을 풀지 않는 전도 근사로 시작한다. 참고: Goldak, Chakravarti, Bibby (1984), Metallurgical Transactions B 15, 299–305, Gaussian 분포 열원, https://doi.org/10.1007/BF02667333 ; Williams et al. (2018), https://doi.org/10.1016/j.addma.2018.05.038 ; Setien et al. (2025), https://doi.org/10.3390/met15020180 .

$$
\frac{\partial H_v(T)}{\partial t}=\nabla\cdot(k(T)\nabla T)+q_v,\qquad
H_v(T)=\int_{T_0}^{T}\rho(\vartheta)c_p(\vartheta)d\vartheta+\rho L_f f_l(T).
$$

여기서 H_v [J/m³], T [K], t [s], k [W/(m K)], q_v [W/m³], ρ [kg/m³], c_p [J/(kg K)], L_f [J/kg], 액상분율 f_l [-], 고상선 T_s와 액상선 T_l [K]. 축약 제안은 밀도 변화와 대류 유동을 생략하고 f_l=0(T≤T_s), f_l=(T−T_s)/(T_l−T_s)(T_s<T<T_l), f_l=1(T≥T_l)로 선형화한다. 실제 분율 모델은 합금별로 교체 가능하다. 이 정의는 고정 기준 밀도의 엔탈피 모델이며 증발·밀도 수축이 중요할 때는 별도 보존식을 써야 한다.

표면 이동 Gaussian 열유속(본 보고서 구현 제안, 무한 평면 정규화):

$$
q_L(x,y,t)=\frac{2\eta P(t)}{\pi r_b^2}
\exp\left[-\frac{2((x-x_L(t))^2+(y-y_L(t))^2)}{r_b^2}\right],\quad
\int_{\mathbb R^2}q_L\,dA=\eta P.
$$

P [W]는 광출력, η [-]는 유효 흡수율, r_b [m]는 1/e² 강도 반경, x_L,y_L [m]은 시간별 빔 중심. D4σ가 이상적 원형 Gaussian과 일치하면 반경 r_b=D4σ/2로 해석하되 장비의 실제 빔 프로파일을 확인한다. 레이저 off 구간 P=0. 표면 열원이 대상 영역 밖으로 벗어나면 그 에너지를 강제로 부품에 재분배하지 않는다. 필요 시 Goldak 계열 체적 분포 q_v로 대체하되 표면 q_L과 동일 레이저를 이중 투입하지 않는다. 근거: https://doi.org/10.1007/BF02667333 ; 빔 정의/공정 조건 https://doi.org/10.1007/s40192-023-00338-y .

경계 조건(외향 법선 n):

$$
-k\nabla T\cdot\mathbf n=h_c(T-T_g)+\epsilon_r\sigma_{SB}(T^4-T_{sur}^4)-q_L,\qquad
Q_{ij}=G_{ij}(T_i-T_j).
$$

h_c [W/(m² K)], ε_r [-] 방사율, σ_SB [W/(m² K⁴)] Stefan–Boltzmann 상수, T_g,T_sur [K] 가스/주변 복사 온도, G_ij [W/K] 접촉/전도 열컨덕턴스, Q_ij [W] i에서 j로 가는 열. 기판/지지대 접촉도 G 또는 접촉 저항으로 표시한다. 독립적인 열전대·열화상 측정으로 열경계를 검증한다. 근거: Setien et al. (2025), https://doi.org/10.3390/met15020180 ; NIST thermography https://doi.org/10.18434/mds2-2715 .

### 2.2 공통 엔진에서 계산 가능한 열 네트워크 [구현 제안]

CAD/메시를 부품, 기판, 지지대, 고체층, 분말 영역으로 나누고 노드 i별 엔탈피를 저장한다.

$$
\frac{H_i^{n+1}-H_i^n}{\Delta t}
=Q_{L,i}+\sum_jG_{ij}(T_j-T_i)-h_iA_i(T_i-T_g)-\epsilon_i\sigma_{SB}A_i(T_i^4-T_{sur}^4),
$$

$$
H_i=V_iH_{v,i},\quad
G_{ij}\simeq k_{ij}A_{ij}/\ell_{ij},\quad
Q_{L,i}=\frac{1}{\Delta t}\int_{t_n}^{t_{n+1}}\int_{A_i}q_L\,dA\,dt.
$$

H_i [J], V_i [m³], A_i 및 A_ij [m²], ℓ_ij [m], Δt [s], k_ij [W/(m K)], Q [W]. 신규 도포 재료의 초기 엔탈피 H_new와 제거되는 영역의 H_removed는 상태 경계의 질량/에너지 이동으로 별도 계상한다. 모든 내부 쌍 열류가 상쇄되어야 한다. 단일 평균 온도만으로는 공간 응력장을 얻을 수 없으므로 면내 세그먼트와 기판 방향 경로가 필요하다. 문헌의 근거는 층/스트라이프 열기계 해석이며, 이 노드 이산식 자체는 제안이다. https://doi.org/10.1016/j.addma.2020.101508 ; https://doi.org/10.1016/j.commatsci.2020.110112 .

공정 유틸리티 연결:

$$
E_{opt,k}=\int_{\mathrm{layer}\ k}P(t)dt,\quad
E_{abs,k}=\int_{\mathrm{layer}\ k}\eta(t)P(t)dt,\quad
E_{el,k}=\int_{\mathrm{layer}\ k}P_{wall}(t)dt.
$$

단위 J, 필요시 kWh로 변환(1 kWh = 3.6 MJ). P_wall은 전력계로 읽는 장비 총 전력이며 P와 다른 물리량이다. 장비 보조설비의 전력을 포함할지 계량 경계를 지정한다. AMMT 명령 로그는 E_opt 계산에 사용 가능하나 P_wall 및 η의 실제 측정과 동일하지 않다. https://doi.org/10.18434/mds2-2607 ; 실시간 흡수율 자료의 별도 예 https://doi.org/10.18434/mds2-2525 (다른 실험 조건의 흡수율을 IN718 상수로 복사하지 않음). 레이저 및 가스 유틸리티 로그를 시뮬레이터 비용 장부에 직접 연결하는 항목은 설계 제안이다.

### 2.3 전체 열-기계 준정적 방정식 [확립된 역학]

$$
\boldsymbol\varepsilon=\tfrac12(\nabla\mathbf u+\nabla\mathbf u^{T}),\quad
\boldsymbol\varepsilon=\boldsymbol\varepsilon^{e}+\boldsymbol\varepsilon^{p}+\boldsymbol\varepsilon^{th}+\boldsymbol\varepsilon^{other},
$$
$$
\boldsymbol\varepsilon^{th}=\left(\int_{T_{ref}}^{T}\alpha(\vartheta)d\vartheta\right)\mathbf I,\qquad
\boldsymbol\sigma=\mathsf C(T):\boldsymbol\varepsilon^{e},\qquad
\nabla\cdot\boldsymbol\sigma+\mathbf b=0.
$$

u [m], 각 ε [-], σ [Pa], C [Pa]는 탄성 텐서, α [K⁻¹], I는 단위 텐서, b [N/m³] 체적력, T_ref [K]는 무응력 기준온도. 기판 고정/나사·지지대·접촉 경계에서 변위 또는 견인력 σn [Pa]를 명시한다. 등방 J2 소성의 예:

$$
f=\sqrt{3\mathbf s:\mathbf s/2}-\sigma_y(T,\bar\varepsilon^p)\leq0,\quad
\mathbf s=\boldsymbol\sigma-\tfrac13\mathrm{tr}(\boldsymbol\sigma)\mathbf I,\quad
\Delta\boldsymbol\varepsilon^p=\Delta\lambda\frac{\partial f}{\partial\boldsymbol\sigma}.
$$

σ_y [Pa], 누적 상당소성변형률 ε̄ᵖ [-], Δλ [-] 소성승수. 온도 의존 경화 및 필요시 점소성/회복 모델을 적용한다. 액상에 큰 전단강성/항복강도를 부여하지 않고 재용융 시 응력 및 비가역 상태 초기화 규칙을 명시한다. 이 기본 J2 모델은 응력·온도 경계의 최소 구현이며 합금별 상변태가 필요하면 ε_other 및 물성을 확장한다. 근거: Dong et al. (2021), https://doi.org/10.1016/j.addma.2021.102345 ; Singh, Swaminathan, Phanikumar (2022), https://doi.org/10.1016/j.matdes.2022.111048 ; Ganeriwala et al. (2021), https://doi.org/10.1016/j.commatsci.2020.110112 .

### 2.4 고유변형률 (IS) 모델 [통상적 축약]

냉각 후 기준상태에서 비탄성 변형을 유효 고유변형률 ε*로 치환한다. 전통적 정의는 총변형률에서 탄성변형률을 뺀 것과 연관되나, MIS는 추출 시점·활성화 변형률·중간 온도에 따라 정의가 달라진다. 따라서 문헌별 텐서 정의와 적용 순서를 하나의 버전으로 묶는다.

$$
\boldsymbol\sigma=\mathsf C_0:(\boldsymbol\varepsilon(\mathbf u)-\boldsymbol\varepsilon^*),\qquad
\boldsymbol\varepsilon^*_{k,g}=\mathbf R_{k,g}\boldsymbol\varepsilon^*_{local,k,g}\mathbf R_{k,g}^{T}.
$$

C_0 [Pa]는 기준온도 탄성행렬, ε* [-]는 방향성을 가진 고유변형률 텐서, R [-]는 국소 스캔 좌표에서 적층 좌표로 회전하는 직교행렬, k는 층, g는 층내 영역. 인장 양(+), 수축 음(−) 부호를 사용한다. 단일 일정 텐서에서 E와 ν만 있으면 선형 탄성 스크리닝이 가능하나 정확한 응력 예측을 보증하지 않는다. 근거: Chen, Liang, Hayduke, Liu, Cheng, Oskin, Whitmore, To (2019), Additive Manufacturing 28, 406–418, https://doi.org/10.1016/j.addma.2019.05.021 ; Dong et al. (2021), https://doi.org/10.1016/j.addma.2021.102345 .

선형 FE의 약형 및 조립(변위 고정 자유도를 제거한 경우):

$$
\int_{\Omega_k}\mathbf B^T\mathsf C_0(\mathbf B\mathbf u_k-\boldsymbol\varepsilon^*_k)\,dV
=\mathbf f_k,\quad
\mathbf K_k\mathbf u_k=\mathbf f_k+\sum_{e\in\Omega_k}\int_{\Omega_e}\mathbf B_e^T\mathsf C_0\boldsymbol\varepsilon^*_e\,dV.
$$

$$
\mathbf K_k=\sum_{e\in\Omega_k}\int_{\Omega_e}\mathbf B_e^T\mathsf C_0\mathbf B_e\,dV.
$$

B [m⁻¹]는 변위→변형률 행렬, K [N/m], f [N], u [m], Ω_k는 활성 고체/기판/지지대 영역. 새 층의 고유변형률을 한 번만 활성화하고 이전 층의 저장된 ε*는 보존한다. 이전 층과 새 층 연결 시 참조 형상/응력 없는 활성화 기준이 일치해야 한다. 선형 탄성에서 전체 최종 동일 참조계/최종 ε*만 주고 푸는 경우 층 순서 자체의 효과를 잃을 수 있다. 그러므로 현재 변형 형상에서의 활성화, 온도 및 비탄성 이력을 고려하는 M1/M2가 필요한지 비교한다. 선형 FE 조립은 위 구성식의 직접 도출이며 해당 논문의 구현을 그대로 복제했다는 뜻은 아니다.

### 2.5 MIS와 열이력 결합 [연구 및 검증 필요]

Dong et al. (2021)은 기존 실온 물성만 사용하는 MIS가 응력을 과대 예측할 수 있음을 확인하고, 추출 때의 고온 중간 상태 물성을 사용하는 추가 기계 해석 단계를 제안했다. 316L 및 17-4PH L자 브래킷, 316L 표준형 부품에서 변형 스캔/XRD로 검증했다. https://doi.org/10.1016/j.addma.2021.102345 ; 연구기관 서지 https://impact.ornl.gov/en/publications/a-new-procedure-for-implementing-the-modified-inherent-strain-met/ .

본 엔진의 확장 설계(특정 논문 수식의 복제 아님):

$$
\mathbf z_{k,g}=(P,v,h_s,\Delta z,r_b,\theta,T_{pre},T_{max},\dot T_{cool},t_{reheat},G_{support},\text{geometry class}),
$$
$$
\bar{\boldsymbol\varepsilon}^*_{k,g}=\mathcal F_{\text{alloy,machine,recipe}}(\mathbf z_{k,g};\boldsymbol\beta),\qquad
\bar{\boldsymbol\varepsilon}^*=\frac{1}{V_{RVE}}\int_{V_{RVE}}\boldsymbol\varepsilon^*_{\mathrm{local}}dV .
$$

z는 입력/열상태 특성 벡터, T_pre,T_max [K], Ṫ_cool [K/s], t_reheat [s], G_support는 지지 열컨덕턴스 [W/K], β는 동정 계수(스케일에 따라 단위 명시), V_RVE [m³] 대표 체적. 맵은 실험 역해석 또는 국소 이동열원 모델에서 보정하고 검증 범위 밖을 표시한다. 데이터가 부족하면 우선 평면 방향 ε_parallel, ε_perpendicular, ε_z 세 성분 및 온도 구간만 사용하고 충분한 독립 관측 후 확장한다. 온도장을 직접 사용하면서 이미 열수축과 소성 수축을 포함하는 ε* 전부를 다시 가하면 중복이므로, (i) 전체 열탄소성, (ii) 전체 유효 IS, (iii) 가역 열변형과 중복되지 않는 비가역 보정 IS 중 하나를 계약으로 정한다. 관련 근거: Setien, Chiumenti, San Sebastian, Caicedo, Moreira (2025), Metals 15(2), 180, https://doi.org/10.3390/met15020180 ; 온도 이력 확장 연구, Metals 15(2), 143 (2025), https://doi.org/10.3390/met15020143 .

### 2.6 층 묶음, 시간, 부품 분리

물리층 Δz를 m개씩 묶으면 계산층 높이 Δz_comp=mΔz. 영역 경계가 바뀌는 층, 오버행 시작, 지지대 변경, 스캔 전략 변경, 절단 예정 위치에서는 묶음을 분리한다. 고유변형률이 평균 체적변형률일 때 단순히 m배 하지 않는다. 실제 m개 층의 부피와 적용 순서, 에너지, 총 대기시간을 유지한다. 예시로 1, 2, 4, 8, 16층 묶음의 수렴을 평가하되 16은 기본 합격값이 아니라 실험 설계 수준이다. 근거: Williams et al. (2018), https://doi.org/10.1016/j.addma.2018.05.038 ; Bayat et al. (2020), https://doi.org/10.1016/j.addma.2020.101508 ; Markovic et al. (2026), https://doi.org/10.1007/s40964-026-01860-z .

Block dump는 새 계산층을 고온에서 활성화해 전도·냉각 및 열탄소성 평형을 푸는 대조 모델이다. 동일 방식으로 전기/흡수 에너지까지 자동 산출되는 것은 아니다. 순차 flash heating은 층 전체 대신 띠 영역을 실제 순서대로 가열하여 면내 스캔 효과를 일부 보존한다. 근거: https://doi.org/10.1016/j.addma.2018.05.038 ; https://doi.org/10.1016/j.addma.2020.101508 .

기판/지지대 제거는 독립 이벤트다. Sattached의 응력·소성/고유변형률·온도장을 보존한 상태에서 제거 영역 또는 연결 조건을 변경하고 재평형한다. 완전 분리 상태에서는 강체 운동만 제거하고 실질적인 구속을 부가하지 않는다. 절단 전후 변위 차이와 기준면의 움직임을 모두 고려한다. NIST PD의 절단 조건 참조: https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems .

## 3. 문헌의 정량 검증 결과, 계산시간 및 전이 한계

오차 수치의 정의가 서로 다르므로 한 표에서 보더라도 보편적인 평균 정확도나 속도배수로 합산하지 않는다. 아래 보고값은 해당 연구 조건에만 유효하다. 명확한 분모·측정 불확실성·실행시간을 확인하지 못한 경우 not found로 표시했다.

| 원 연구(저자/연도/발표처) | 대상/방법 | 실측과 비교한 결과 | 계산 규모/속도 및 한계 | 원문 URL |
|---|---|---|---|---|
| Williams, Davies, Hooper (2018), Additive Manufacturing 23, 416–425 | 316L 브리지 및 IN718 직육면체, 고온 활성화·열탄소성 | 브리지: 실측 변형 대비 5% 이내; IN718 직육면체: 10% 이내(논문 초록의 변형 지표; 전 응력장 RMSE 아님) | 브리지 계산층 0.8 mm = 50 µm 물리층 16개; 직육면체는 물리층의 10배. 벽시계 시간 not found; 서로 다른 합금의 동일 계수 전이를 입증하지 않음 | https://doi.org/10.1016/j.addma.2018.05.038 |
| Chen et al. (2019), Additive Manufacturing 28, 406–418 | 국소 공정 → 이방성 IS → 전체 부품 | 이중 캔틸레버 및 두께가 다른 표준 형상 변형 비교; 세부 수치 RMSE not found | 저자 설명은 잠재적 수일/수주급 계산을 수시간급으로 축약하는 접근; 동일 장비·동일 정밀도 기준 실제 속도배수 not found | https://doi.org/10.1016/j.addma.2019.05.021 |
| Bayat, Klingaa, Mohanty, De Baere, Thorborg, Tiedje, Hattel (2020), Additive Manufacturing 36, 101508 | Ti6Al4V, 광학 3D fringe projection, FH/SFH | FH는 최소 처짐 크기 46.2% 과대 예측. SFH 띠 15→1.5 mm 시 실측 처짐 대비 편차 35.7→1.19% | 같은 연구의 9.3→65 h, FH 4.87 h. 면내 가열을 보존할수록 정확도 개선 가능하지만 비용 증가; 국소 응력장의 오차율로 해석 금지 | https://doi.org/10.1016/j.addma.2020.101508 |
| Dong, Liang, Chen, Hinnebusch, Zhou, To (2021), Additive Manufacturing 47, 102345 | 316L/17-4PH L자 브래킷 및 316L 표준형, XRD와 형상 스캔 | 기존 MIS 응력 과대예측, 고온 중간단계를 추가하면 응력 개선 및 변형 정확도 유지; 본 조사에서 공통 단위의 실측 오차·시간 수치 not found | 온도 의존 물성 필요; 다른 합금/형상에서 재검증 | https://doi.org/10.1016/j.addma.2021.102345 |
| Psihoyos, Lampeas (2022), AIMS Materials Science 9(3), 455–480 | Ti6Al4V 브리지 및 IN625 다리형 캔틸레버, 층 전체 융점 활성화, 회절·contour 비교 | 응력/탄성변형률 경향은 재현했으나 일부 성분과 극값에서 상당한 불일치, 특히 IN625 다리의 압축 응력 구간; 수치 RMSE not found | 0.4 mm 요소, 16-core 3.50 GHz CPU/64 GB RAM, 총 53분/57분; 스캔 경로 미반영이 오차 원인으로 지목됨 | https://doi.org/10.3934/matersci.2022027 ; https://www.aimspress.com/aimspress-data/aimsmates/2022/3/PDF/matersci-09-03-027.pdf |
| Singh, Swaminathan, Phanikumar (2022), Materials & Design 222, 111048 | alloy 718, Simufact 열기계 FE, 고온 Gleeble 3800 유동곡선, XRD | 논문 초록: XRD 응력 최대 편차 7%; 분모/성분별 범위·오차 산식의 세부 수치 not found | 물리층 20개/voxel 묶음. 실측 독립 물성의 중요성을 보여줌; 총 시간 not found, 데이터는 요청 기반 | https://doi.org/10.1016/j.matdes.2022.111048 |
| Setien et al. (2025), Metals 15(2), 180 | Ti6Al4V 비대칭 브리지/복잡 SBA 부품, 국소 IS 추출 | SBA에서 단순화 텐서와 전체 텐서의 변위 차이가 작고 실측 변형장과 비교적 일치; 실측 전체 RMSE not found | 해당 국소 모델에서 대표체적 최소 240 µm(4층), 상부 추가 4층 등 조건에서 국소 계산비용 89% 감소. 전체 부품 속도나 합금 보편값 아님 | https://doi.org/10.3390/met15020180 |
| Markovic, Davies, Kelleher, Leinenbach, Mazza, Hosseini (2026), Progress in Additive Manufacturing | Hastelloy X, 여러 캔틸레버·중성자 응력, IS vs block dump | 두 방법 경향 일치, block dump가 전반적으로 더 정확. 해당 연구에서 두께 2.4 mm 미만 캔틸레버의 IS 변형 과대 예측 문제. 표 2 MAE 및 표 3 시간의 정확한 셀값은 열람 제한으로 not found | block dump는 고온 열기계 물성 필요·계산비용 증가; 형상 전이에서 더 유리하나 스캔 변화 직접 반영하지 않음. 원시 데이터 요청 기반 | https://doi.org/10.1007/s40964-026-01860-z |

Bayat의 결과는 정확도 요구에 따라 계산비용이 약 65/9.3 ≈ 7.0배 달라질 수 있음을 보여주는 해당 사례 산술값이다. 이를 공통 엔진의 성능 약속으로 사용하지 않는다. Psihoyos의 두 케이스는 전체 응력 분포 경향을 재현해도 극값 오류가 남는 사례다. Singh의 7%는 그 논문에서 비교한 XRD 측정에 대한 최대 편차이며 3D 전 영역 응력 검증이나 다른 장비의 독립 재현은 아니다. 출처는 위 원 논문 URL. 표의 각 수치는 원문에 표시된 범위까지만 사용했다.

### 3.1 축약 계수의 실증적 의미 및 적용 창

| 계수/조건 | 확인된 사례 | 전이 판정 |
|---|---|---|
| ε* 방향별 값 | Markovic et al. (2026) Hastelloy X의 비교에 사용한 ε*xx=ε*yy=−0.72%, ε*zz=+1.44% (논문의 관계식을 산술 변환); 해당 block dump 열수축은 약 −2.4%로 다른 정의 | IN718 기본값으로 복사하지 않음. 텐서 추출/적용 규약까지 일치해야 함. https://doi.org/10.1007/s40964-026-01860-z |
| IS 대표체적 크기 | Setien et al. (2025) Ti6Al4V 특정 국소 조건에서 240 µm 및 상부 4층 확보, 다른 대표체적에서는 ZZ/비대각 성분에 경계 영향 | RVE 및 경계 독립성 검증이 필요; IN718 40 µm 물리층에 240 µm 수치를 그대로 강제하지 않음. https://doi.org/10.3390/met15020180 |
| 묶음층 m | Williams (2018) 10/16배, Singh (2022) 20배의 사례 | 합금·측정 지표·형상에 종속; m의 보편 상한 not found. https://doi.org/10.1016/j.addma.2018.05.038 ; https://doi.org/10.1016/j.matdes.2022.111048 |
| 온도 의존 기계 모델 | Dong (2021) 고온 단계의 필요, Singh (2022) 고온 유동곡선 실험 | 실제 공정 물성 추적 없이 응력 보증 금지. https://doi.org/10.1016/j.addma.2021.102345 ; https://doi.org/10.1016/j.matdes.2022.111048 |
| 스캔 방향과 띠폭 | Bayat (2020) 전체층 가열이 스캔 효과를 잃고, 순차 띠 가열이 변형을 개선 | 면내 열 이력의 차이를 무시할 수 없는 변경은 M1 이상; https://doi.org/10.1016/j.addma.2020.101508 |
| IN718에 대해 독립 실험으로 식별한 η, h_c, k_powder(T), ε* 함수의 범용 계수·공정 창 | not found | 해당 장비/분말 lot/조건별 보정하고 불확실성 저장. NIST 입력/열자료 https://doi.org/10.18434/mds2-2607 ; https://doi.org/10.18434/mds2-2715 |

### 3.2 축약이 실패하는 경우

- 얇은 벽·오버행·급격한 단면 전환·지지대 열경로: 벌크 RVE의 열구속을 그대로 적용하기 어렵다. 실제 IN718 브리지의 L10 내부 분말과 얇은 벽을 포함한 회절 신호가 다른 다리와 다르게 나타났다. https://doi.org/10.1007/s40192-024-00388-w ; https://doi.org/10.1016/j.commatsci.2020.110112 .
- 주사 패턴(섬, 스트라이프, 회전), 스캔 순서, 층간 시간이 바뀌면 면내 온도 구배와 열 축적이 달라질 수 있다. 고정 IS/전체층 블록 덤프는 직접 반응할 수 없으므로 SFH/국소 이동 열원으로 상향한다. https://doi.org/10.1016/j.addma.2020.101508 ; https://doi.org/10.1007/s40964-026-01860-z .
- 합금 변경, 재용융, 상변태, 열처리 및 고온 회복: IN718 조직/상 거동은 별도 자료로 추적한다. 다른 합금의 유효 고유변형률을 동일 숫자로 가져오지 않는다. https://doi.org/10.1007/s40192-023-00338-y ; https://doi.org/10.1016/j.addma.2021.102345 .
- 강한 응력 구배·절단 경계 및 균열/좌굴/접촉: 선형 작은 변형 모델의 가정 위반 여부를 확인하고 결과를 선별용으로만 남긴다. 실제 NIST 회절 연구에서 ZZ 응력이 아니라 변형률의 경사가 약 500 µm 정도 길이척도에서 급변하는 구간이 보고되었다. https://doi.org/10.1007/s40192-024-00388-w .
- 기하·레이저 공정 창 전체에 공통인 실험적 오차 경계와 검증된 1초 또는 실시간 계산 보증: not found. 연구 결과가 분/시간 단위인 경우가 존재하므로 공장 DES에선 별도 계산 캐시 및 정밀도 계층을 둔다. https://doi.org/10.3934/matersci.2022027 ; https://doi.org/10.1016/j.addma.2020.101508 .

## 4. AM-Bench 2022 공개 측정 파일 및 평가 정의

### 4.1 공식 링크 검증 및 다운로드 인덱스

제시된 씨앗 3개 모두 NIST 또는 미국 정부 카탈로그에서 확인했다.

- NIST 공식 DOI 목록: https://www.nist.gov/ambench/direct-am-bench-data-links-and-referencing-guidance
- NIST 과제/결과 목록: https://www.nist.gov/ambench/am-bench-2022-challenge-problems-and-measurement-results
- 정부 카탈로그(측정): https://catalog.data.gov/dataset/am-bench-2022-residual-elastic-strain-residual-stress-and-part-deflection-measurements-for
- NIST 상세 과제 정의: https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems
- 정부 카탈로그(입력): https://catalog.data.gov/dataset/am-bench-2022-3d-build-modeling-challenge-description-data-amb2022-01

| 파일/데이터 | 용도 | 원본 전체 URL |
|---|---|---|
| mds2-2607 | CAD, 분말 성적서, PSD, 명령 스캔, 열전대, 과제 템플릿 | https://doi.org/10.18434/mds2-2607 |
| 2607_README.txt | 입력 자료 인덱스 | https://data.nist.gov/od/ds/mds2-2607/2607_README.txt |
| AMB2022-01-AMMT-PartCAD.STEP | 개별 브리지 형상 | https://data.nist.gov/od/ds/ark:/88434/mds2-2607/CAD_Geometry/AMB2022-01-AMMT-PartCAD.STEP |
| AMB2022-01-AMMT-XYPT_v1.h5 | 전체 빌드 명령 스캔 | https://data.nist.gov/od/ds/ark:/88434/mds2-2607/Scan_Strategy/AMB2022-01-AMMT-XYPT_v1.h5 |
| CHAL-AMB2022-01-RS submission template.csv | 측정 좌표 및 제외점, 예측 제출 포맷 | https://data.nist.gov/od/ds/ark:/88434/mds2-2607/ChallengeSubmissionTemplates/CHAL-AMB2022-01-RS%20submission%20template.csv |
| AMB2022-01-AMMT-B6-Thermocouple.csv | B6 열전대 시간열 | https://data.nist.gov/od/ds/ark:/88434/mds2-2607/Thermocouples/AMB2022-01-AMMT-B6-Thermocouple.csv |
| AMB2022-01-AMMT-B7-Thermocouple.csv | B7 열전대 시간열 | https://data.nist.gov/od/ds/ark:/88434/mds2-2607/Thermocouples/AMB2022-01-AMMT-B7-Thermocouple.csv |
| AMB2022-01-AMMT-B8-Thermocouple.csv | B8 열전대 시간열 | https://data.nist.gov/od/ds/ark:/88434/mds2-2607/Thermocouples/AMB2022-01-AMMT-B8-Thermocouple.csv |
| mds2-2715 | in-situ thermography 및 데이터 처리 스크립트 | https://doi.org/10.18434/mds2-2715 |
| mds2-2711 | 잔류 탄성변형률·응력·처짐 관련 데이터 출판 | https://doi.org/10.18434/mds2-2711 |
| 2711_README.txt | 데이터 설명 | https://data.nist.gov/od/ds/mds2-2711/2711_README.txt |
| AMB2022-01-RS-PD measurement results_v1.1.pdf | RS·PD 결과 설명 및 PD 정답 표, 2023-04-27 갱신 | https://data.nist.gov/od/ds/mds2-2711/AMB2022-01-RS-PD%20measurement%20results_v1.1.pdf |
| AMB22_EDD_results_V2.xlsx | 공식 설명 PDF가 지정하는 EDD 수치 | https://data.nist.gov/od/ds/ark:/88434/mds2-2711/Solution%20data%20for%20CHAL-AMB2022-01-RS_v1.0/AMB22_EDD_results_V2.xlsx |
| AMB22_EDD_results_V2.txt | 텍스트 수치 대안 | https://data.nist.gov/od/ds/ark:/88434/mds2-2711/Solution%20data%20for%20CHAL-AMB2022-01-RS_v1.0/AMB22_EDD_results_V2.txt |
| AMB22_EDD_XXstrain.tif | XX 분포 그림 | https://data.nist.gov/od/ds/ark:/88434/mds2-2711/Solution%20data%20for%20CHAL-AMB2022-01-RS_v1.0/AMB22_EDD_XXstrain.tif |
| AMB22_EDD_ZZstrain.tif | ZZ 분포 그림 | https://data.nist.gov/od/ds/ark:/88434/mds2-2711/Solution%20data%20for%20CHAL-AMB2022-01-RS_v1.0/AMB22_EDD_ZZstrain.tif |
| mds2-2767 | 단면 및 X-ray CT; 실제 형상/공극 참고 | https://doi.org/10.18434/mds2-2767 |
| mds2-2692 | 조직 측정(상·조직 관련 추가 검증) | https://doi.org/10.18434/mds2-2692 |
| mds2-2617 | 다른 스캔 패턴 AMB2022-02 입력 | https://doi.org/10.18434/mds2-2617 |
| mds2-2716 / 2718 | AMB2022-03 bare IN718 단일 트랙/패드 열화상 및 광학 현미경 | https://doi.org/10.18434/mds2-2716 ; https://doi.org/10.18434/mds2-2718 |

파일명과 직접 URL은 공식 카탈로그 distribution과 측정 설명 문서에서 확인한 것이다. DOI 2711의 리디렉션 및 README 일부는 웹 도구에서 열리지 않았으나 카탈로그와 공식 설명 PDF의 텍스트를 열어 확인했다. PDF 페이지 스크린샷 요청은 캐시 오류가 발생했다. 바이너리 HDF5/STEP/XLSX 파일 다운로드·해시 대조·셀 전체 열람은 미실행. 따라서 파일이 모두 실제 파서로 정상 로드되었다거나 모든 행을 분석했다고 주장하지 않는다. 카탈로그에는 AMB2022_EDD_results_V2 및 AMB22_EDD_results_V2라는 유사 이름이 함께 나타나므로 설명 PDF가 지정한 버전과 SHA256을 우선 확인한다. 파일의 실제 버전 동등성은 not found. 위 카탈로그 URL과 https://data.nist.gov/od/ds/mds2-2711/AMB2022-01-RS-PD%20measurement%20results_v1.1.pdf 참조.

### 4.2 CHAL-AMB2022-01-RS: 응력이 아니라 잔류 탄성변형률 과제

NIST의 공식 RS 답안은 as-built/기판 부착 상태의 IN718 브리지 AMB2022-718-AMMT-B7-P3에 대한 CHESS 에너지 분산 XRD 결과다. XZ 중간면(Y=2.5 mm)의 2,248 위치에서 XX, ZZ 성분을 측정한다. CSV 제출 템플릿의 1–3열은 X,Y,Z 좌표, 4–5열은 εxx, εzz. 분말이 섞이는 중공 다리 등 템플릿 제외점을 임의로 포함하지 않는다. 원본 수치 파일: 위 2711 V2 파일. 근거: NIST (2023) measurement results v1.1 https://data.nist.gov/od/ds/mds2-2711/AMB2022-01-RS-PD%20measurement%20results_v1.1.pdf ; NIST §4.2.1 https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems .

Phan, Șeren, Das, Ko, Nygren, Levine (2025), Integrating Materials and Manufacturing Innovation 14, 14–24, https://doi.org/10.1007/s40192-024-00388-w :

$$
\varepsilon_i^{diff}=\frac{d_i-d_0}{d_0},\qquad
\widehat{\varepsilon}^{diff}_i=
\frac{\int_{V_{g,i}} w_i(\mathbf x)\,\mathbf n_i^T\boldsymbol\varepsilon^e(\mathbf x)\mathbf n_i\,dV}
{\int_{V_{g,i}} w_i(\mathbf x)dV}.
$$

d_i,d_0 [m 또는 동일 Å 단위]는 변형/무변형 격자간격, ε는 무차원(microstrain = 10⁻⁶), V_g [m³]는 회절 게이지 체적, n은 회절 측정방향 단위벡터, w는 측정 가중함수(단순 균일 가중치는 제안). FE 단일 절점 대신 게이지 평균을 비교한다. 해당 측정의 가장 긴 게이지 방향은 약 3.2 mm(Y 방향 부근)이고 X/Z 측정 벡터는 정확한 축에서 각각 약 3.45°/3.22° 차이가 있다. Y 탄성변형률은 이 EDD 배치에서 측정하지 못했다. 따라서 XX·ZZ 두 값만으로 3차원 전체 응력을 유일하게 역산할 수 없다. d0=3.60406±0.00013 Å(표준 불확실성); 통계 합성 표준 불확실성 약 5×10⁻⁵ strain, 보수적 수치 약 1×10⁻⁴. 절대 오프셋의 계통오차를 고려하여 공식 평가에서는 모델/측정 평균을 맞춘 뒤 비교했다. 출처: https://doi.org/10.1007/s40192-024-00388-w .

제안 재현 지표(공식 RS 점수와 완전히 같은 구현이라고 주장하지 않음):

$$
e_{ic}=\hat\varepsilon_{ic}-\varepsilon_{ic},\quad
b_c=\frac1{N_c}\sum_{i\in I_c}e_{ic},\quad
RMSE_c=\sqrt{\frac1{N_c}\sum_{i\in I_c}e_{ic}^2},\quad
RMSE_{c,shape}=\sqrt{\frac1{N_c}\sum_{i\in I_c}(e_{ic}-b_c)^2}.
$$

c는 XX/ZZ 성분, I_c는 사전 지정된 유효 좌표 집합, N_c=|I_c|는 제외점 처리 후 실제 개수(2248은 전체 측정 위치 수, 최종 평가 분모 not found/파일 파싱 미실행). b_c는 평균 오차, RMSE와 centered RMSE는 strain. 공식 방식은 평균 보정한 공간 패턴을 평가하는 반면, 엔진 승인에서는 절대 오차·bias도 보존한다. 평균 제거를 스트레스 오프셋 보정 명분으로 숨기지 않는다.

### 4.3 실제 응력: 중성자와 contour는 별도 검증 자료

NIST §3.3에서 synchrotron/contour 대상은 B7-P3, 중성자 측정은 명목상 동일 형상 B7-P4, 기준 무변형 격자는 B6-P3에서 추출한 별도 소편으로 기술되어 있다. Contour method는 YZ 절단면의 법선 응력 σxx, XY 절단면의 법선 응력 σzz를 얻는 방식이고, 중성자는 세 직교 방향 격자 정보를 얻을 수 있다. 근거: https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems .

등방 거시 탄성으로 세 탄성변형률 성분이 모두 알려진 경우의 관계(정확한 회절 탄성상수/조직을 반영해야 하는 측정과는 구분):

$$
\sigma_{ii}=2G\varepsilon^e_{ii}+\lambda\sum_{j=1}^3\varepsilon^e_{jj},\quad
G=\frac{E}{2(1+\nu)},\quad\lambda=\frac{E\nu}{(1+\nu)(1-2\nu)} .
$$

σ,E,G,λ [Pa], ν [-]. 회절 측정에서 hkl 의존 탄성상수·텍스처와 d0 오차가 있으므로 단순 등방식의 사용 여부를 기록한다. 출처: Phan et al. (2025) https://doi.org/10.1007/s40192-024-00388-w ; Markovic et al. (2026) https://doi.org/10.1007/s40964-026-01860-z .

중요한 데이터 공백: 카탈로그 제목에는 residual stress가 들어가고 NIST는 contour와 중성자 측정 수행을 명시하지만, 열람한 2711의 공개 distribution 및 v1.1 PDF에서 AMB2022-01의 독립 contour/중성자 응력 수치 파일·좌표별 U를 특정하지 못했다(not found). 명시적으로 확인된 수치 파일은 EDD XX/ZZ 탄성변형률이다. 따라서 이 패키지만으로 응력 검증 완료로 선언하면 안 된다. 추가 비교용으로 AMB2018 IN625의 응력/변형률 측정이 공식 목록에 있으나 합금이 다르므로 별도 물성을 사용해야 한다. https://www.nist.gov/ambench/benchmark-test-data ; https://doi.org/10.18434/mds2-3052 .

### 4.4 CHAL-AMB2022-01-PD: 기판 부분 분리 후 처짐

NIST는 B7-P2의 CMM으로 상부 리지 측정면의 상대 높이를 EDM 전후에 측정했다. datum은 인접 기판면이고, 11개 리지 중 교대로 6곳을 평가한다. 이 절단은 기판을 완전히 없애는 가정이 아니라 한쪽을 남기는 부분 분리 조건이다. 결과는 절단 후−절단 전의 변위 차이로 정의한다.

$$
\delta_i=z_{i,\mathrm{cut}}-z_{i,\mathrm{initial}},\quad i=1,\ldots,6.
$$

z 및 δ [mm]. 모델도 각 리지의 중심에서 해당 기준면 법선으로의 상대 높이 변화를 계산해야 한다. NIST 원 과제 §3.4, §4.2.2: https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems . 아래 숫자는 NIST 2023-04-27 v1.1 Table 1 원자료 표에 직접 기재된 수치다.

| 리지 | δ 실측(mm) | v1.1 확장 불확실성 U(mm), k=2 |
|---:|---:|---:|
| 1 | −0.003 | 0.004 |
| 2 | 0.016 | 0.004 |
| 3 | 0.183 | 0.004 |
| 4 | 0.523 | 0.004 |
| 5 | 1.058 | 0.004 |
| 6 | 1.809 | 0.004 |

출처: https://data.nist.gov/od/ds/mds2-2711/AMB2022-01-RS-PD%20measurement%20results_v1.1.pdf . 후속 Praniewicz, Fox, Tarr (2023), Integrating Materials and Manufacturing Innovation 12, 386–396은 모든 리지 처짐의 확장 불확실성 4.3 µm(k=2)를 상세 계측 분석으로 보고한다. https://doi.org/10.1007/s40192-023-00310-w ; 공개 원문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10895932/ . 내부 판정에는 더 정밀한 0.0043 mm를 사용하고 원본의 0.004 mm를 별도 기록하는 것이 제안이다.

공식 PD는 자유단 쪽에 높은 가중치를 부여하는 RMS를 사용한다고 명시한다. α_i의 정확한 숫자와 공식의 세부 정규화는 웹에서 수식 이미지 접근이 실패하여 not found. 공식 점수를 재현할 때는 원 도식 확인 전까지 '공식 점수 미재현' 상태로 두고 임의 가중치를 NIST의 것으로 부르지 않는다. 내부 지표의 제안:

$$
RMSE_\delta=\sqrt{\frac{1}{6}\sum_{i=1}^6(\hat\delta_i-\delta_i)^2},\quad
WRMSE_\delta=\sqrt{\frac{\sum_{i=1}^6a_i(\hat\delta_i-\delta_i)^2}{\sum_{i=1}^6a_i}},\quad
e_{tip}=|\hat\delta_6-\delta_6|.
$$

a_i>0는 내부에서 사전 선언하는 무차원 가중치이며, 미정이면 a_i=1. 지표 단위 mm. 리지 1은 거의 0이고 리지 2도 작으므로 점별 상대오차만 사용하면 왜곡된다. 절대 오차 mm를 기본으로 하고 필요한 경우 NRMSE=RMSE/(max δ−min δ)처럼 명시된 분모로 정규화한다. 이 사례 범위는 1.809−(−0.003)=1.812 mm(위 표의 산술). 각 형상의 자체 engineering tolerance를 기준으로 판정한다.

### 4.5 열 이력 보조 과제 및 수상 결과의 의미

NIST CHAL-AMB2022-01-TAM은 T_s와 T_l의 중간값을 넘는 시간, SCR은 고상선 아래로 완전 응고 직후의 냉각속도다. 열모델의 내부 보조 지표로 T_mid=(T_s+T_l)/2, TAM=∫1[T(t)>T_mid]dt [s], SCR≈−ΔT/Δt [K/s](고상선 통과 직후 정의된 시간 구간)을 사용하고 NIST의 픽셀/스파이크 선택·정확한 구간 정의는 공식 §3.2–4.1과 템플릿을 따로 구현한다. https://www.nist.gov/ambench/am-bench-2022-challenge-problems-and-measurement-results ; https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems .

NIST 수상 페이지는 2022 RS와 PD 1위를 Ziye Liu, Jingfu Liu, Behrooz Jalalahmadi(Sentient Science)로 기록하며 RS 2위는 Prashant Jadhav, Magnus Anderson, Chizhou Fang, Hector Basoalto다. 수상은 독립 벤치마크 성과이지만 해당 참가 모델의 완전 공개 알고리즘/실측 오차·동일 하드웨어 시간은 이번 조사에서 not found. 과제 순위를 물성의 보편 전이 보증으로 바꾸지 않는다. https://www.nist.gov/ambench/am-bench-2022-challenge-submissions-and-awards .

## 5. 보정-블라인드 예측-기각 계약

### 5.1 데이터 분할: 동일 형상과 새로운 형상을 분리

아래는 실행 가능한 검증 계획(아직 실행하지 않음)이다. AMB2022-01은 동일 브리지 여러 부품이므로 B7-P2와 B7-P3는 다른 물리 시편이지만 새로운 CAD 형상은 아니다. P2 PD로 보정한 뒤 P3 RS를 맞히는 시험은 관측량 전이/반복 시편 검증일 뿐 기하 전이가 아니다. NIST §2.1.2 https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems .

| 단계 | 입력(볼 수 있음) | 봉인할 관측 | 합격 시 의미 |
|---|---|---|---|
| T0 열 보정 | B6/선행 열전대, AMB2022-03 자료 및 B7 계획 로그, 독립 물성 | 지정한 다른 열 위치/시간 | η 및 열경계의 국소 식별, 열모델 신뢰 |
| A 보정 시편 | 동일 장비/합금의 IN718 캔틸레버 또는 비대칭 브리지 A CAD/레시피/열 기록 및 A의 응력·처짐 실측 | B의 모든 정답 | β 식별 및 모델 형태 결정 |
| B 블라인드 | A와 실제로 다른 CAD(가능하면 AMB2022-01 형상), 동일 합금/장비/레시피 범위, 고정된 입력과 독립 물성 | B의 EDD strain, contour 또는 중성자 stress, CMM deflection | 독립 형상으로의 전이 |
| C 스트레스 테스트 | B와 다른 오버행/다리 두께/지지대 또는 scan 전략 | C의 응력·변위 전체 | 검증된 적용 영역을 확장할지 결정 |
| D 합금 변경 | 별도 합금 물성·훈련 시편 | 다른 합금의 독립 측정 | 새 모델 버전만 승인 |

공개 자료로 가능한 단기 대안: A=B7-P2 처짐으로 IS를 맞추고 B=B7-P3의 EDD 탄성변형률을 블라인드처럼 홀드아웃한다. 이미 정답이 공개되었으므로 엄밀한 블라인드는 독립 평가자/별도 저장소가 정답을 보관하고 모델 개발자가 접근하지 않았다는 절차가 필요하다. 이는 동일 형상 한정 예비시험이고 두 관측량을 모두 B에서 검증한 것도 아니다. 새로운 IN718 형상에서 stress+deflection 수치가 함께 공개되고 보정과 시험을 명확히 분리할 수 있는 완전한 A/B 쌍은 이번 조사에서 not found. 새 시편을 실제 제작하고 CMM 및 독립 응력 계측을 마련하거나 정식 공개 자료를 추가 확보하기 전에는 'geometry-transfer-unverified' 상태로 둔다. https://doi.org/10.18434/mds2-2711 ; https://doi.org/10.1007/s40964-026-01860-z .

대체 자료의 한계: AMB2018-01 IN625 브리지는 치수도 비슷하고 합금/공정 조건이 다르므로 독립 형상 검증과 동일 합금 전이 시험을 대체하지 못한다. https://www.nist.gov/ambench/amb2018-01-description . AMB2022-02는 스캔 전략 변형 연구로 유용하지만 해당 공개 정답의 기하 전이용 완전 응력/처짐 세트는 not found; https://doi.org/10.18434/mds2-2617 ; https://www.nist.gov/ambench/am-bench-2022-challenge-problems-and-measurement-results . Hastelloy X 연구는 다양한 캔틸레버/중성자 응력을 다루지만 데이터가 요청 기반이며 IN718의 직접 검증이 아니다. https://doi.org/10.1007/s40964-026-01860-z .

### 5.2 목적함수와 식별성

A의 유효 측정 집합으로만 보정한다. 전력·온도·열변형률·응력을 동시에 자유롭게 맞춰 보정의 유일성을 잃지 않도록 열 파라미터를 먼저, 기계 파라미터를 다음으로 동정한다.

$$
\boldsymbol\theta_A=\arg\min_{\boldsymbol\theta\in\Theta}
\left[
\sum_{m\in\{T,\varepsilon,\sigma,\delta\}}\frac{\omega_m}{N_{A,m}}\sum_{i\in I_{A,m}}\left(\frac{\hat y_{mi}(\boldsymbol\theta)-y_{mi}}{s_{mi}}\right)^2
+\lambda_R\|\mathbf L(\boldsymbol\theta-\boldsymbol\theta_0)\|^2
\right].
$$

θ는 η, 접촉 경계, IS 계수 등 보정 파라미터 벡터, Θ는 사전 물리 범위, ω_m [-] 관측량 가중치, N_A,m은 A의 관측량별 유효 관측 개수, s_mi는 해당 y의 단위를 갖는 표준 불확실성/사전 설정된 스케일, λ_R [-] 정규화 가중치, L은 θ를 무차원 스케일로 바꾸는 행렬, θ0은 독립 실험 기반 선험값. N_A,m=0인 관측량은 목적함수에서 빠지지만 검증된 것으로 간주하지 않는다. 상관이 강한 자료는 독립 점수로 과대 계수하지 말고 공분산 가중 rᵀΣ⁻¹r 또는 측정 위치 블록으로 처리한다. NIST의 측정 불확실성 결합 원칙: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty . 위 목적함수와 정규화는 본 연구 제안이다.

식별성 테스트(제안): 정규화 Jacobian J_{ij}=∂(ŷ_i/s_i)/∂θ'_j의 랭크/특이값, 다중 초기값, 프로파일 민감도 및 파라미터 상관을 평가한다. 하나의 변위 곡선이 동일하지만 서로 다른 내부 응력장을 만들어내는 파라미터 세트가 존재하면 모델을 축소하거나 독립 응력 관측을 추가한다. 승인 대상은 파라미터 수치 자체가 아니라 보정 범위에서 외부 관측을 맞히는 버전이다. 응력 예측 실패 문헌 근거: https://doi.org/10.1016/j.addma.2021.102345 ; https://doi.org/10.1016/j.addma.2018.05.041 .

### 5.3 블라인드 평가 지표와 분모

B의 데이터는 별도 평가자가 공개한다. 먼저 모델·코드 커밋·CAD 해시·물성·단위·θA·측정 매핑·결측 규칙·허용오차를 봉인하고 예측을 계산한다. 오차 계산 이후 θ를 수정하면 B는 더 이상 홀드아웃이 아니므로 새 C가 필요하다.

$$
MAE_m=\frac{1}{N_m}\sum_{i\in I_m}|e_{mi}|,\qquad
RMSE_m=\sqrt{\frac{1}{N_m}\sum_{i\in I_m}e_{mi}^2},\qquad
E_{\max,m}=\max_{i\in I_m}|e_{mi}|.
$$

e=ŷ−y; 각 m은 stress의 성분/경로, elastic strain 성분, CMM deflection 별 그룹. N_m은 사전 지정한 실제 유효 대응 수이다. 단위는 응력 MPa, 변형률 µε, 처짐 mm. 압축/인장 부호 유지, 자유단 및 응력 집중 구간은 별도의 필수 영역으로 사전 지정한다. 전체 stress RMSE를 변위 RMSE와 혼합한 하나의 평균 점수로 합치지 않는다. 누락점은 전체 필요점 N_required 대비 coverage=N_scored/N_required와 함께 공개한다. 지표들은 내부 평가 정의이며 문헌의 서로 다른 오차 정의와 동일하다고 주장하지 않는다.

측정 표준 불확실성 u_m와 모델 수치 불확실성 u_num, 물성/경계 불확실성 u_par, 위치/정합 불확실성 u_reg를 명시한다. 독립이라는 가정이 성립하면:

$$
u_{c,i}=\sqrt{u_{m,i}^2+u_{num,i}^2+u_{par,i}^2+u_{reg,i}^2},\quad U_i=k_cu_{c,i}.
$$

상관이 존재하면 공분산 전파를 적용한다. 이미 확장 불확실성으로 보고된 U를 표준 u처럼 중복 k배 하지 않는다. 근거: NIST TN 1297 §5–6 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .

### 5.4 사전 선언 허용오차와 기각 기준

다음은 **첫 내부 스크리닝 판정 계약의 제안값**이다. 산업 규격, NIST 공식 합격선 또는 실측 문헌의 범용 오차값이 아니다. 실제 제품의 치수/피로/강도 요구가 더 엄격하면 좁혀야 하며, 측정 불확실성보다 지나치게 작은 목표라면 계측을 개선하고 결과를 보류한다.

| 평가 그룹 | 사전 제안한 허용오차 τ | 불확실성/비고 |
|---|---:|---|
| B의 XX, ZZ 절대 탄성변형률 | 성분별 RMSE ≤250 µε, 평균 bias 절대값 ≤150 µε | NIST 보수적 측정 불확실성 약 100 µε; 공간 centered RMSE도 별도 기록. https://doi.org/10.1007/s40192-024-00388-w |
| B의 독립 응력 | 성분별 RMSE ≤100 MPa, 지정 중요 위치/경로 최대 절대오차 ≤150 MPa | 실제 contour 또는 회절 유도 stress의 U와 공간 해상도 필요; AMB2022-01 공개 숫자와 U는 not found. https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems |
| B의 PD형 6점 처짐 | RMSE ≤0.05 mm, 최대 절대오차 ≤0.10 mm, 자유단 절대오차 ≤0.10 mm | NIST 기준 측정 U=0.0043 mm (k=2). https://doi.org/10.1007/s40192-023-00310-w |
| 검증 범위·커버리지 | 사전 명시 유효 필수 위치 100%, 필수 관측 종류 모두 확보 | 중공 다리처럼 원 과제가 제외하는 지점은 제외 이유를 기록하고 분모에서 제거. https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems |
| 수치 수렴 | 각 지표의 재격자화/층 묶음 오차가 해당 허용오차의 20% 이하 | 프로젝트 제안; 물리 모델 오차와 분리. 근거: https://doi.org/10.1016/j.addma.2020.101508 ; https://doi.org/10.1007/s40964-026-01860-z |

불확실성을 사용한 보수적 guard band(내부 제안): 점별 |e_i|+U_i≤τ_i면 PASS, max(0,|e_i|−U_i)>τ_i면 명백한 FAIL, 나머지는 INDETERMINATE(승격 금지). 유효 전체에 동일하게 적용할 수 있는 보수적 RMSE 경계는

$$
R_-=\sqrt{\frac{1}{N}\sum_i\max(0,|e_i|-U_i)^2},\quad
R_+=\sqrt{\frac{1}{N}\sum_i(|e_i|+U_i)^2}.
$$

R_+≤τ_RMSE면 PASS, R_->τ_RMSE면 FAIL, 나머지는 HOLD. 이는 개별 오차 구간을 결합한 보수적 경계이지 동시 95% 신뢰구간의 증명은 아니다. 체계적 오프셋/공분산을 반영한 별도 분석을 우선한다. NIST 불확실성 정의 근거: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .

예시(가상의 모델 수치, 측정값은 NIST 자료): ridge 6 실측 1.809 mm, U_m=0.0043 mm, 다른 불확실성 0으로 단순 가정. 예측 1.900이면 |e|=0.091, 상계 0.0953≤0.10이므로 그 자유단 항목 PASS; 1.930이면 |e|=0.121, 하계 0.1167>0.10이므로 FAIL; 1.910이면 |e|=0.101, 상·하계가 0.10을 걸치므로 HOLD. 전체 6점 및 응력이 합격해야 최종 승인한다. 실측 및 U 출처 https://data.nist.gov/od/ds/mds2-2711/AMB2022-01-RS-PD%20measurement%20results_v1.1.pdf ; https://doi.org/10.1007/s40192-023-00310-w . 위 예측값은 실제 FE 결과가 아니다.

최종 판정 로직: 어느 필수 stress 또는 deflection 관측이 FAIL이면 해당 버전을 기각; 측정/예측 불확실성이 너무 크거나 필수 stress 자료가 없다면 HOLD; strain만 통과한 경우 'elastic-strain-validated'로 제한하고 stress 검증으로 승격 금지. 변위만 통과하면 'distortion-screening-only'. 데이터가 충분하지 않은 경우에도 실패/보류를 비용 지표보다 우선한다.

## 6. 공통 물리 엔진 적용 제안

### 6.1 어댑터 계약 및 층별 이벤트

공통 엔진은 좌표/단위/시간/상태 저장과 재실행을 소유하고, LPBF 어댑터가 열원·층 활성화·재료 모델·제거 이벤트를 소유하도록 한다. 이는 프로젝트의 공통 엔진 아키텍처와 맞추기 위한 설계 제안이다.

| 객체/이벤트 | 최소 저장 항목 | 측정 연결 |
|---|---|---|
| MaterialCard | alloy, powder lot, property tables(T), phase ranges, provenance, uncertainty | 고온 유동곡선/열물성 |
| BuildPlan | CAD/mesh hash, layers, scan log, support graph, reference coordinates | STEP, HDF5, 열전대 |
| LayerBegin | layer ID, activation mask, planned time, pre-T, previous state hash | 이전 관측만 사용 |
| Expose/Cool | P(t), position, dwell, E_opt, E_abs, T field, IS map version | 실제 광출력/열화상 |
| MechanicalEquilibrium | ε*, εᵖ, elastic strain, displacement, σ, supports, solver tolerances | gauge-volume operator |
| Release | cooling state, cut geometry, constraint changes, previous stress | CMM datum, contour cut |
| ValidationRun | model version, A/B IDs, immutable predictions, tolerances, score masks | NIST raw data/checksums |

추천 처리 순서: 슬라이스/형상 역할 식별 → 실제/계획 scan timeline 적재 → 층 또는 세그먼트 열 수지 → 해당 구역 활성화 → IS/MIS 또는 열탄소성 평형 → 냉각 → 다음 층 → 최종 냉각 → 절단 이벤트 → 평가. 전체 모델을 상태 복원할 때 이전 ε* 적용 횟수, 비가역 내부변수, 레이저 시간 및 이벤트 큐를 함께 저장한다. 근거(물리 방법): https://doi.org/10.1016/j.addma.2019.05.021 ; https://doi.org/10.1016/j.addma.2018.05.038 .

### 6.2 검증 체크와 시간 예산

(1) 단위/보존: 가우시안 열원의 전 면적 적분=ηP, 내부 열류 쌍 상쇄, 비활성 요소가 원치 않는 강성을 공급하지 않는지 테스트. (2) 무구속 균일 고유변형률의 단순 검증: 일정 ε*를 갖는 균질 자유 물체가 u=ε*x로 수축할 수 있으면 σ=0이 된다. 구속된 경우에는 응력이 달라져야 한다. (3) 요소 활성화 및 release: 기존 상태를 저장하고 동일 재시작에서 동일 사건 순서/결과를 얻는다. (4) 메시/시간 수렴: 실제 지오메트리의 작은 다리·절단부·측정 구간을 세분화해 두 해상도의 물리량 차이를 기록한다. (5) 기계 평형: 전 체적의 순힘/순모멘트와 지지대 반력을 일관되게 평가한다. 이 검증들은 앞선 방정식에서 도출한 자체 시험 규격이다.

DES의 공정 tick이나 사용자 인터랙션 간격은 레이저 이동 및 국소 열전도 적분 간격과 다르다. 내부 스캔 substep을 쓰고 이벤트 끝에서 상태를 공개한다. 제안하는 시간 선택 지표는 vΔt/ℓ_mesh 및 Fourier 수 Fo=kΔt/(ρc_p ℓ_mesh²) (무차원)이다. 명시적 열 시간 적분은 안정조건, 암시적 적분도 정확도 및 scan 경로 분해능을 수렴 시험한다. 실제 AMMT XYPT 시간과 계산층 시간은 입력 로그를 보존한다. 근거: https://doi.org/10.1016/j.commatsci.2020.110112 ; https://doi.org/10.18434/mds2-2607 .

속도 평가 계약(제안): 각 해석의 CPU 모델, 코어 수, RAM, mesh/DOF, 물리층/계산층 수, 열/기계 시간, 전처리·IS 추출/보정 비용, cold-cache/warm-cache 벽시계 초를 보고한다. S=t_reference/t_reduced는 동일 하드웨어/형상/평가 목표의 벽시계 시간 비율. 캐시 키는 CAD+지지체+합금/물성+스캔+경계+solver+모델 버전 해시. IS 추출 비용이 이미 지불된 경우와 새 레시피로 다시 계산하는 경우를 분리한다. 전체 부품을 매 의사결정마다 재해석하는 대신 검증된 캐시·감소 기저 모델을 사용할 수 있지만 그 정확도는 별도 블라인드 평가를 요구한다. 본 엔진의 실제 속도 또는 실시간 목표 달성: not found. 문헌에서 계산시간이 실제로 정확도와 충돌하는 근거: https://doi.org/10.1016/j.addma.2020.101508 ; https://doi.org/10.3934/matersci.2022027 .

### 6.3 구현 우선순위 및 중단 조건

P0: NIST STEP/HDF5/열전대/RS V2 및 PD Table 1을 다운로드하고 스키마·해시를 고정한다. P1: 열전달 및 선형 IS FE를 작은 검증 문제에 연결하고 B7 브리지 PD 측정 연산자를 구현한다. P2: 온도 의존 열탄소성 또는 MIS 중간 상태를 추가하여 EDD XX/ZZ를 검증하고 실제 응력 파일 확보 전에는 응력 검증 등급을 올리지 않는다. P3: 다른 형상의 독립 A/B 실험과 동일 조건 시간 측정을 수행한다. P4: 모델의 신뢰 영역·보정 계수·관측 종류별 검증 상태를 엔진에 등록하고 범위 밖의 레버 탐색은 거부하거나 정밀 모델로 넘긴다.

중단 조건(제안): 열수지 또는 강체 검증 불합격; 유효 고유변형률 미식별; 응력/변위의 홀드아웃 허용오차 위반; 해당 형상/합금이 검증 범위 밖; 주요 측정 U 미확보; 적층이 정상 융합되었다는 가정 위반. 정상적으로 입력을 처리한다는 테스트는 물리 실측 검증과 별개다. 근거: https://doi.org/10.1016/j.addma.2021.102345 ; https://doi.org/10.1007/s40964-026-01860-z ; https://doi.org/10.18434/mds2-2711 .

## 7. 확인된 공백과 조사 방법의 제한

| 요구 증거 | 이번 판정 |
|---|---|
| AM-Bench 2022 RS/PD 입력·측정 공개 위치 | 확인. https://doi.org/10.18434/mds2-2607 ; https://doi.org/10.18434/mds2-2711 |
| 동일 benchmark의 완전 3축 응력 수치·불확실성 파일 | not found. 수행 사실과 공개 수치 파일의 확보를 구분. https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems |
| 공식 PD 가중치 α_i 정확한 수치·정규화 | not found(과제 수식 이미지 열람 실패). https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems |
| 실제 광출력→흡수율→전기 소비의 AMMT lot별 완전 교정 | not found. https://doi.org/10.18434/mds2-2607 |
| 독립 실측으로 보정한 IN718 IS 계수의 보편 유효 범위 | not found. https://doi.org/10.1016/j.addma.2021.102345 ; https://doi.org/10.1007/s40964-026-01860-z |
| 서로 다른 IN718 CAD의 독립 응력+처짐 공개 A/B 데이터, 블라인드 실측 시험 완료 | not found/미실행. https://doi.org/10.18434/mds2-2711 ; https://doi.org/10.18434/mds2-2617 |
| 전체 공정 실시간/1초 해석 보증 | not found. https://doi.org/10.3934/matersci.2022027 |
| 문헌의 모든 표 및 PDF 이미지 | 일부 웹 접근 실패(403/429/캐시 오류/용량 제한). 열람 가능한 원문 텍스트·초록·공식 데이터 설명을 구분하여 사용. 확인하지 못한 수치 미기입. |

추가적으로 이 보고서의 물리계층, 250/150 µε, 100/150 MPa, 0.05/0.10 mm, 수치오차 20%, 보수적 guard band는 프로젝트 요구가 정확히 주어지지 않아 연구자가 제안한 초안이다. 승인자가 용도에 따라 확정해야 한다. 실측 데이터 검증의 성공 여부를 대신하지 않는다.

## 8. 권고 사항-출처 URL 매핑(최종)

| 권고 ID | 공통 엔진에 반영할 권고 | 직접 근거 URL | 근거 성격/판정 |
|---|---|---|---|
| X045-R01 | CAD/기판/지지대 및 층별 XYPT 경로·대기·열전대 로그를 입력으로 보존 | https://doi.org/10.18434/mds2-2607 ; https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems | NIST 실제 입력 정의 |
| X045-R02 | 열원 정규화와 광에너지·흡수열·전기에너지 장부를 분리 | https://doi.org/10.1007/BF02667333 ; https://doi.org/10.18434/mds2-2607 ; https://doi.org/10.18434/mds2-2525 | 열원 원리 및 실측의 별개성; 에너지 장부는 제안 |
| X045-R03 | IS 기반 층별 준정적 평형을 변형 선별 모델로 먼저 구현 | https://doi.org/10.1016/j.addma.2019.05.021 ; https://doi.org/10.1016/j.addma.2018.05.041 | 실무 모델 + 한계 |
| X045-R04 | 응력 검증은 고온 중간상태 MIS 또는 열탄소성 비교 모델 필수 | https://doi.org/10.1016/j.addma.2021.102345 ; https://doi.org/10.1016/j.matdes.2022.111048 | 원 연구의 개선·실측 사례 |
| X045-R05 | 전체층 블록 덤프를 대조군, scan 변경 시 순차 스트라이프 가열/국소 이동 열원 | https://doi.org/10.1016/j.addma.2018.05.038 ; https://doi.org/10.1016/j.addma.2020.101508 ; https://doi.org/10.1016/j.commatsci.2020.110112 | 축약의 속도·정확도 절충 |
| X045-R06 | 대표체적 및 계산층 묶음에 수렴·경계 검사를 적용하고 보편 m을 금지 | https://doi.org/10.3390/met15020180 ; https://doi.org/10.1007/s40964-026-01860-z | 특정 형상/합금 실증 및 전이 실패 |
| X045-R07 | 절단 이벤트에서 제약 변경 및 저장 응력 재평형, datum 상대 처짐 계산 | https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems ; https://doi.org/10.1007/s40192-023-00310-w | NIST 측정 계약 |
| X045-R08 | RS는 XX/ZZ elastic strain gauge 평균, 응력 자체와 분리 | https://doi.org/10.1007/s40192-024-00388-w ; https://doi.org/10.18434/mds2-2711 | 확립된 측정 정의 |
| X045-R09 | 6점 PD 실제 정답 및 4.3 µm 확장 U를 테스트에 등록 | https://data.nist.gov/od/ds/mds2-2711/AMB2022-01-RS-PD%20measurement%20results_v1.1.pdf ; https://doi.org/10.1007/s40192-023-00310-w | 공개 실측; 공식 가중치 not found |
| X045-R10 | 스트레스 파일 미확보 시 응력 등급 HOLD, 다른 합금 검증을 구분 | https://catalog.data.gov/dataset/am-bench-2022-residual-elastic-strain-residual-stress-and-part-deflection-measurements-for ; https://www.nist.gov/ambench/benchmark-test-data | 카탈로그 범위, 미확인 자료 보류 |
| X045-R11 | 동일 합금의 A 보정 및 다른 CAD B 블라인드 평가, P2/P3는 동일 형상 검증으로 표시 | https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems ; https://doi.org/10.1007/s40964-026-01860-z | NIST 형상 정의 및 실증 전이 한계; 새 A/B not found |
| X045-R12 | 독립 응력·변위·strain 각각의 측정 불확실성 포함 허용오차, FAIL/HOLD 분리 | https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty ; https://doi.org/10.1007/s40192-024-00388-w | 불확실성 근거; 허용오차 자체는 내부 제안 |
| X045-R13 | 벽시계 시간과 DOF/장비, cold/warm-cache, IS 추출 비용을 별도 보고 | https://doi.org/10.3934/matersci.2022027 ; https://doi.org/10.1016/j.addma.2020.101508 | 실제 논문 시간 근거; 엔진 측정 미실행 |
| X045-R14 | 확인되지 않은 범위에서 균열/기공/피로수명·응력 극값 보증 금지 | https://doi.org/10.1016/j.commatsci.2020.110112 ; https://doi.org/10.1007/s40192-023-00338-y ; https://doi.org/10.1016/j.addma.2021.102345 | 모델 스케일과 물리 가정 한계 |
