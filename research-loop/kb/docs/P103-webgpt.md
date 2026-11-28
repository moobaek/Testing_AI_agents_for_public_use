---
id: P103-webgpt
question_id: P103
domain: common-engine
source: webgpt
title: 비대칭 경계에서 다공질 성형체의 내부 수분 구배
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — 건조 프로필의 비대칭 경계
---
# P103 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# P103 연구보고서 — 서로 다른 양면 건조 조건에서 재료 내부 수분 구배 예측

조사 기준일: 2026-11-28. 일반 웹 검색 및 원문 열람으로 작성. Deep Research 미사용.

## 0. 결론 및 판정

**추천: 두 면의 경계조건을 독립적으로 입력받는 1차원 보존형 열·수분 결합 유한체적 모델을 공통 물리 엔진의 첫 번째 비대칭 건조 모델로 채택하되, 실제 재료의 예측 정확도에 대해서는 아직 채택 판정을 내리지 않는다.**

- 확립된 물리: 수분 및 에너지 보존, 내부 수분 이동, 외부 증기 농도 또는 증기압 차에 따른 물질 전달, 증발잠열. 서로 다른 면의 유출량을 하나로 합친 평균 모델은 총수분량을 표현할 수는 있어도 위치별 수분 상태를 식별할 수 없다. 근거: Künzel (1995), Fraunhofer IRB Verlag, §2.3–2.5, §3.1; https://wufi.de/en/wp-content/uploads/sites/11/Kuenzel_Diss_1994_EN.pdf ; ASHRAE Handbook—Fundamentals (2025), SI, ch. 25; https://handbook.ashrae.org/Handbooks/F25/SI/f25_Ch25/f25_Ch25_si.aspx .
- 실험적 지지: 편면 건조 카올린·벽돌의 NMR 또는 중성자 수분 프로파일, 양쪽 끝면으로 건조한 사암의 NMR 수분 프로파일, 콘크리트의 양방향·거의 일방향 건조에 따른 깊이별 상대습도 차이, 가열 롤과 공기 측이 다른 종이 건조 실험이 공개 문헌에 있다. 각각 재료, 관측량, 조건 및 접근 권한이 다르다. https://doi.org/10.1016/0009-2509(94)00494-C ; https://doi.org/10.1016/j.ces.2009.03.012 ; https://doi.org/10.1016/j.buildenv.2014.06.024 ; https://publica-rest.fraunhofer.de/server/api/core/bitstreams/16056a85-509f-4189-9bf7-f054da95ba75/content ; https://doi.org/10.1177/1744259120925850 ; https://doi.org/10.1299/kikaib.63.1035 .
- 미확립: 모든 제조 재료에 전이 가능한 유효 확산계수, 모든 풍속·습도·온도에 유효한 단일 표면 물질전달계수, 동일 재료에서 양면 기체 경계가 서로 다른 실험과 완전한 독립 질량수지 자료를 동시에 공개한 재사용 가능 원시 데이터셋 — **not found**.
- 직접 수행한 비교: 아래 §5에서 비대칭 경계 해석해를 사용한 수치검증과 공개 콘크리트 깊이별 RH 표를 사용한 홀드아웃 기하 비교를 별도로 수행했다. 전자는 실제 실험이 아니며 후자는 RH 비교일 뿐 수분 질량이나 열 연성 PDE의 검증이 아니다.
- 현재 공통 엔진에 이미 건조, 증발잠열, 공기 계통, 상태 저장·복구 기능이 있다는 것은 프로젝트 제공 설명이다. 독립 실험 정확도 채택 사례가 아직 없다는 프로젝트 판정을 유지한다. 1,202점 온도 실험과 석고 흡착 표 37점은 그 자체로 비대칭 건조 수분 구배의 검증자료가 아니다. 프로젝트 자료의 공개 URL: not found.

본 보고서의 수치실험 파라미터와 제안 판정계약은 문헌에서 입증된 보편적 상수가 아니라 명시적으로 선택한 설계값이다. 논문에 접근 가능한 초록·본문·표를 구분한다. 문헌의 실험자료를 디지털화할 권한과 논문을 읽을 권한도 구분한다.

## 1. (a) 의사결정의 정의, 관측 단위 및 당시 정보

### 1.1 결정 대상

평판형 다공질 제품의 두께가 L [m]이고 면적 A [m²]인 경우를 첫 번째 적용 범위로 정한다. 좌표 x=0은 면 A, x=L은 면 B이다. 옆면은 물질전달이 무시될 수 있도록 밀봉했거나 충분히 큰 평판의 대표 영역으로 가정한다. 실제 공정에 따라 열은 측면으로 유입될 수 있으므로 별도로 확인한다.

결정은 두 면에 가하는 공급 공기 온도, 습도, 유속, 접촉 열 또는 복사 열의 시간표와 종료 시각을 선택하여 제품의 최악 위치 잔류수분 및 허용 온도에 맞추는 것이다. 관측 단위는 한 시편(제품) × 한 경계조건 실행 × 한 시각이며, 그 시편 내부 여러 깊이는 반복 실험 개수가 아니라 하나의 프로파일을 구성한다. 모델의 상태 단위와 실험 독립 표본 단위를 구별한다. 이 정의는 본 연구의 설계 제안이며, 깊이별 관측의 필요성은 다음 실측 연구들이 뒷받침한다: Ketelaars et al. (1995) Chemical Engineering Science 50(7), 1187–1191, https://doi.org/10.1016/0009-2509(94)00494-C ; Sekki et al. (2020 online/2021 issue), Journal of Building Physics 44(5), 409–434, https://doi.org/10.1177/1744259120925850 .

| 종류 | 정의·단위 | 주의점 |
|---|---|---|
| 건량 기준 함수율 X | kg-water/kg-dry-solid | 분모는 건조 고체 질량 |
| 체적 수분량 w | kg-water/m³-product | 고정 체적 가정에서 w=ρ_d X |
| 체적 수분분율 θ | m³-water/m³-product | θ=w/ρ_l, 물 밀도 ρ_l 필요 |
| 습량 기준 수분분율 | kg-water/kg-wet-product | X/(1+X); 건량 기준과 혼동 금지 |
| 상대습도 φ | p_v/p_sat(T), 무차원 | 물의 질량분율 아님; 100φ가 %RH |
| 국부 수분 구배 | ∂w/∂x, kg/m⁴ | x 방향 부호 보존 |
| 두 면 비대칭 지표 | Δw=w(L−ε,t)−w(ε,t), kg/m³ | ε는 실제 센서 깊이와 맞춤 |
| 평균 및 최댓값 | 평균 w̄=(1/L)∫w dx, w_max=max_x w | 제품 합격의 평균 기준과 최악점 기준을 따로 둠 |
| 수분 질량 | M=A∫w dx, kg | 실제 형상이면 ∫_V w dV |
| 면별 누적 증발량 | E_i=A_i∫j_i dt, kg | j_i>0은 제품 밖으로 나가는 물 |

표의 정의는 보존식에서 유도한 본 보고서 표준 단위이며, 건축재의 수분량·RH와 흡착관계는 Künzel (1995), §2.3, https://wufi.de/en/wp-content/uploads/sites/11/Kuenzel_Diss_1994_EN.pdf ; 수분량의 건조 질량 측정은 ISO 12570:2000, 1판, https://www.iso.org/standard/2444.html 을 참조한다.

### 1.2 결정 시점 정보의 가용성

| 정보 | 실행 전 | 실행 중 | 종료 후 검증 |
|---|---|---|---|
| CAD/STEP, 두께, 면적, 면 역할, 접촉·밀봉 여부 | 필수 | 형상 변화가 있으면 갱신 | 실제 치수 |
| 건조 재료 밀도, 수분 이동 계수, 흡탈착 등온선, 열물성 | 사전 실험 또는 출처 있는 범위 | 확정되지 않은 값은 추정 분포 | 독립 실험 |
| 초기 w(x,0), T(x,0) | 측정 또는 명시 가정 | 관측으로 보정 가능 | 검증용 데이터 따로 보존 |
| 면별 공기 T, RH, 유량·풍속 및 열 접촉 | 예정 시간표 및 현재 실측 | 미래 실제 경계값은 사용 금지 | 실측 로그 |
| 두께 방향 실제 수분 프로파일 | 초기만 사용 가능 | 이용 가능한 측정만 사용 | 홀드아웃의 목표값 |
| 출구 공기 수증기, 질량계 | 센서 구성 확인 | 측정 가능 | 질량수지 독립 대조 |

설계상 예측과 사후 추정은 별도 실행 모드로 한다. 미래 실제 공기 조건을 그대로 주는 사후 재현과 예정 조건으로 수행한 진정한 사전 예측의 오차를 분리해야 한다. 검증점에서의 실험 및 입력 불확실성 구분에 관한 기준: ASME V&V 20-2009 (R2021), https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

예시 목적함수(본 보고서 제안)는 에너지 E [J], 작업시간 t_f [s], 가중치 c_E, c_t를 비용 단위로 환산하여

$$
\min_{u_A(t),u_B(t),t_f}\ c_E E+c_t t_f,
\qquad
\max_{0\le x\le L}X(x,t_f)\le X_{\rm spec},\quad
\max_{x,t\le t_f}T(x,t)\le T_{\rm limit}.
$$

수분 차 자체가 품질 변수인 공정은 max X−min X 또는 Δw 제한도 추가한다. X_spec, T_limit, 허용 구배는 제품 규격 없이는 **not found**. 임의 숫자를 제조 승인 기준으로 제시하지 않는다.

## 2. (b) 물리 모델과 표준 참고문헌

### 2.1 M0: 평균 수분 모델과 한계

$$
\frac{dM}{dt}=-A_A j_A-A_B j_B,\qquad w(x,t)\equiv \bar w(t)=M(t)/V.
$$

이 식은 내부 수분원·흡수원이 없는 경우의 질량보존에 맞는다. 하지만 w를 균일하다고 정하면 ∂w/∂x는 언제나 0이다. 총증발량이 같은 두 과정의 내부 수분 분포가 달라도 M0는 이를 구별할 수 없다. 이는 식 자체에서 성립하는 한계이고, 실제 비균일 관측 사례는 https://doi.org/10.1016/0009-2509(94)00494-C 및 https://doi.org/10.1177/1744259120925850 에 있다. 기존 엔진의 실제 구현이 M0라는 의미는 아니며 비교를 위해 정의한 기준선이다.

### 2.2 M1: 보존형 유효 확산

고정체적, 무반응, 국부평형의 단순화에서 수분 보존식:

$$
\partial_t w=-\partial_x g+S_w,\qquad
g=-D_{\rm eff}(w,T)\partial_x w,\qquad
\partial_t w=\partial_x[D_{\rm eff}(w,T)\partial_x w]+S_w.
$$

g는 +x 방향 수분 질량유속 [kg/(m²·s)], S_w는 체적 수분원 [kg/(m³·s)], D_eff는 유효 확산계수 [m²/s]이다. 열·수분 이동을 단순한 농도 구배 형태로 축약한 것으로, 열구배에 따른 증기압 이동을 명시적으로 계산하는 M2와 구별한다.

법선 n_A=−1, n_B=+1로 놓으면

$$
g n_i=j_i,\qquad
-D_{\rm eff}\partial_n w=j_i.
$$

면별 증기압 기반 대류 경계조건:

$$
p_{v,\infty,i}=\phi_{\infty,i}p_{\rm sat}(T_{\infty,i}),\qquad
p_{v,s,i}=a_w(X_{s,i},T_{s,i})p_{\rm sat}(T_{s,i}),
$$

$$
j_i=\beta_{p,i}(p_{v,s,i}-p_{v,\infty,i}).
$$

a_w는 수분활성도(국부 평형 표면 증기압/같은 T의 순수 물 포화증기압), β_p는 kg/(m²·s·Pa). T_s와 T_∞의 포화증기압을 따로 계산한다. j_i는 부호 있는 값이며 습윤·응축이 가능한 범위에서는 음수 유속을 무조건 0으로 자르지 않는다. 응축막이 쌓이는 공정은 별도 상태가 필요하다. 면이 물질 불투과이면 j_i=0이며 열경계조건도 자동으로 단열이 되는 것은 아니다.

증기압 기반 경계·열습기 물성의 표준적 근거: Künzel (1995), §2.4.3 및 §3.1, https://wufi.de/en/wp-content/uploads/sites/11/Kuenzel_Diss_1994_EN.pdf ; ISO 12571:2021, 3판, https://www.iso.org/standard/79595.html ; ASHRAE 2025 Fundamentals SI ch. 25, https://handbook.ashrae.org/Handbooks/F25/SI/f25_Ch25/f25_Ch25_si.aspx . 위 수식은 본 엔진용으로 변수를 통일한 축약 형태이다.

### 2.3 M1-T: 각 면의 증발잠열과 열전도

표면에서만 증발한다고 가정하는 축약 모델:

$$
C_v(w,T)\partial_t T=\partial_x[k(w,T)\partial_xT]+S_T,
$$

$$
k\partial_nT=
h_i(T_{\infty,i}-T_{s,i})+q_{{\rm rad},i}+q_{{\rm contact},i}
-L_v(T_{s,i})j_i.
$$

| 기호 | 의미 | SI 단위 |
|---|---|---|
| C_v | 체적 열용량 | J/(m³·K) |
| k | 재료 열전도율 | W/(m·K) |
| S_T | 체적 열원 | W/m³ |
| h_i | 면별 대류 열전달계수 | W/(m²·K) |
| q_rad, q_contact | 표면에 들어오는 복사·접촉열 유속 | W/m² |
| L_v=h_g−h_f | 물의 증발 엔탈피 | J/kg |
| j_i | 표면 순수분 유출 | kg/(m²·s) |

온도에 민감한 물성 또는 공급 조건을 단일 고정 온도로 대체하지 않는다. 온도 변화가 큰 경우 C_v T_t 형태는 엄밀한 엔탈피 보존식의 근사이므로 에너지 저장량을 H(w,T)로 계산하고 필요시 수분과 함께 이동하는 현열도 포함해야 한다. 실험에 액체와 증기 이동이 함께 있으면 다음 M2가 더 적절하다. 포화압 및 물 엔탈피의 공식 참고: IAPWS IF97, revised release R7-97(2012), https://iapws.org/technical-guidance/release/IF97-Rev ; NIST Chemistry WebBook, https://webbook.nist.gov/cgi/fluid.cgi?ID=C7732185&Action=Page . 열·습기 연성: Künzel (1995), §2.5 및 §3.1, https://wufi.de/en/wp-content/uploads/sites/11/Kuenzel_Diss_1994_EN.pdf .

### 2.4 M2: 액상 수분과 증기 이동을 구분한 모델

H.M. Künzel (1995), Simultaneous Heat and Moisture Transport in Building Components, Fraunhofer IRB Verlag, §2.3–2.5, §3.1, 특히 식 44–49. 공개 원문: https://wufi.de/en/wp-content/uploads/sites/11/Kuenzel_Diss_1994_EN.pdf . Künzel & Kiessl (1997), International Journal of Heat and Mass Transfer 40(1), 159–167, https://doi.org/10.1016/S0017-9310(96)00084-1 .

1차원으로 다시 쓰면(기호 변경, 열저장 및 잠열 가정 명시):

$$
w=w(\phi),\quad
g_l=-D_\phi(\phi)\partial_x\phi,\quad
g_v=-\delta_p(\phi,T)\partial_x[\phi p_{\rm sat}(T)],
$$

$$
\frac{dw}{d\phi}\partial_t\phi=-\partial_x(g_l+g_v),
$$

$$
H_T\partial_tT=\partial_x(k\partial_xT)
+L_v\partial_x\{\delta_p\partial_x[\phi p_{\rm sat}(T)]\}.
$$

D_φ는 kg/(m·s) (φ 무차원), δ_p는 재료 증기투과계수 kg/(m·s·Pa), H_T=∂H/∂T [J/(m³·K)], g_l과 g_v는 각각 액체·증기 수분 질량유속이다. D_φ=D_w dw/dφ, D_w [m²/s]. 위 형태는 등온선 온도의존성 무시, 일정 잠열, 국부 평형 등 원 모델과 같은 가정을 전제로 한다. w=w(φ,T)라면 저장항에 (∂w/∂T)T_t도 필요하다. 흡착과 탈착의 이력곡선은 실제 재료로 구분할 것.

열 전달과 물질 전달의 중복 계산을 피한다. 잠열이 이미 내부 증기 엔탈피 유속 L_v g_v에 포함된 경우 표면의 전도열 경계에 전체 L_v j를 다시 차감하면 안 된다. 표면에 액상으로 도달해 증발하는 부분만 표면 상변화로 처리한다. 일정 L_v로 두면

$$
(-k\nabla T+L_v g_v)\cdot n=-q_{\rm ext}+L_v j,\qquad
q_{\rm ext}=h(T_\infty-T_s)+q_{\rm rad}+q_{\rm contact},
$$

따라서

$$
-k\partial_nT=-q_{\rm ext}+L_v(j-g_v\cdot n).
$$

이 두 식은 같은 계면에 대한 본 보고서의 에너지 회계 유도이며, 어떤 엔탈피 정의를 썼는지 계약에 명시해야 한다. 내부 증발 전선이 움직이거나 염, 화학반응, 큰 수축이 있는 재료에 단일 유효 D를 적용할 수 있는지는 별도 검증 문제다. 해당 거동의 실험 사례: van der Heijden et al. (2009), Chemical Engineering Science 64(12), 3010–3018, https://doi.org/10.1016/j.ces.2009.03.012 ; Rucker et al. (2000), Materialsweek, https://publica-rest.fraunhofer.de/server/api/core/bitstreams/16056a85-509f-4189-9bf7-f054da95ba75/content .

### 2.5 유속이 변하는 면의 전달계수

면마다 실제 흐름의 길이 ℓ_i, 대표 유속 U_i, 공기 물성 ν(동점성계수 m²/s), α(열확산율 m²/s), D_va(공기 중 수증기 확산율 m²/s)를 사용:

$$
Re_i=U_i\ell_i/\nu,\quad Pr=\nu/\alpha,\quad Sc=\nu/D_{va},
$$

$$
h_i=k_{\rm air}Nu_i/\ell_i,\qquad k_{m,i}=D_{va}Sh_i/\ell_i.
$$

평판 위 정상 강제대류의 평균 열전달에 대한 ASHRAE Handbook—Fundamentals 2025 SI ch. 4, table 8의 대표 상관식:

$$
\overline{Nu}=0.664Re^{1/2}Pr^{1/3}\quad(\text{laminar},Re<5\times10^5),
$$

$$
\overline{Nu}=(0.037Re^{0.8}-871)Pr^{1/3}\quad(\text{mixed laminar/turbulent},Re>5\times10^5).
$$

https://handbook.ashrae.org/Handbooks/F25/SI/f25_ch04/f25_ch04_si.aspx .

희석 수증기, 유사한 경계조건 및 기하에서 열-물질 전달 유추를 쓰면 Nu, Pr 대신 Sh, Sc를 적용할 수 있다. 이는 채택할 수 있는 공학적 근사이지 모든 덕트/분사/충돌/다공판에 대한 보편식은 아니다. Defraeye, Blocken, Carmeliet (2012), International Journal of Heat and Mass Transfer 55, 112–124, 강제대류 평판 건조의 연성해석에서 위치와 시간에 따른 전달을 다룸: https://doi.org/10.1016/j.ijheatmasstransfer.2011.08.047 .

k_m [m/s]가 증기 질량농도 차를 구동력으로 사용하는 계수이면 j=k_m(ρ_v,s−ρ_v,∞), ρ_v=p_v/(R_vT)이다. 동일한 대표 온도 T_f에서만 β_p≈k_m/(R_vT_f)로 바꿀 수 있다. R_v는 물의 기체상수 [J/(kg·K)]. 고체 농도 w 차에 대한 계수 k_w [m/s]와 이 기상 계수를 혼동하지 않는다. 건축재 HAM 모델의 표면계수 관계: Künzel (1995), §2.4.3 식 31 및 표 5, https://wufi.de/en/wp-content/uploads/sites/11/Kuenzel_Diss_1994_EN.pdf . 레이놀즈수 범위가 위 평판식의 적용조건 밖이거나 경계층이 재발달하는 위치에서는 면마다 측정 또는 실제 유동 해석으로 계수를 정한다.

### 2.6 무차원수와 모델 선택

선택한 특성 길이 L_c에 대하여

$$
Fo_m=D_{\rm eff}t/L_c^2,\quad Bi_T=h_i L_c/k,\quad
k_{w,i}=\beta_{p,i}\left.\frac{\partial p_{v,s}}{\partial w}\right|_{T},\quad Bi_{m,i}=k_{w,i}L_c/D_{\rm eff}.
$$

Fo_m, Bi_T, Bi_m은 무차원. k_w의 단위는 m/s이다. 확산식과 선형화한 Robin 경계에서 유도된다. Bi_m이 작은 상태에서는 내부 구배가 상대적으로 작을 가능성이 있으나, 비선형 물성 및 급변하는 경계에서 특정 수치 하나로 균일성을 보장하지 않는다. 열전달의 집중정수 근사 기준을 수분에 그대로 옮기는 것은 미검증 가정이다. 일반적인 비대칭 계산은 전체 두께 L을 사용하며, 두 면 및 초기조건이 거울대칭일 때만 반두께 계산을 허용한다. 일정 D 및 동일한 고정 표면농도라면 동일 무차원 확산 시간의 절대 시간은 L_c²에 비례하므로 반두께에서 1/4이 된다. 이는 제한된 해석적 스케일링 결과이지 실제 양면 건조가 편면의 정확히 1/4 시간이라는 주장 아니다. 기본 방정식 참고: https://wufi.de/en/wp-content/uploads/sites/11/Kuenzel_Diss_1994_EN.pdf ; https://handbook.ashrae.org/Handbooks/F25/SI/f25_ch04/f25_ch04_si.aspx .

| 모델 선택 | 판정 |
|---|---|
| M0 평균 수분 | 기준선 또는 구배가 무시 가능하다고 별도 검증된 사용처 |
| M1/M1-T 비선형 유효 확산 및 표면 열전달 | 첫 구현 추천. 평판, 알려진 물성, 미소 수축, 표면 증발 지배 조건 |
| M2 액상/증기 분리 | 건조 전선, 온도구배, 증기 이동 및 흡탈착 이력의 영향이 유의할 때 후보 |
| 다차원 HAM/CFD·변형 결합 | 양면 각각의 면내 유동·열유속 분포, 측면 증발, 큰 수축, 복잡 기공 또는 내부 반응이 중요한 경우 |

위 선택표는 본 연구의 단계적 개발 제안이다. 임의 CAD에서 1D가 유효한 임계 종횡비, 전 재료에 공통인 Bi_m 허용값 및 모델 전환 오차의 보편적인 숫자: **not found**. 비교 실험에서 프로파일·수분수지·온도가 맞는 범위를 정의해야 한다. 실제 3차원 연성 사례: Van Belleghem et al. (2014), https://doi.org/10.1016/j.buildenv.2014.06.024 .

## 3. (c) 보고된 수치, 측정 조건 및 전이 한계

다음은 단위와 구동력까지 구분한 문헌 수치이다. 표의 서로 다른 연구 결과를 단순히 하나의 재료 기본값 범위로 합치지 않는다. D의 계측법, 실험 적합값, 그래프 축 범위는 증거 수준이 다르다.

| 물성·조건 | 보고값 | 측정·산정 범위와 한계 | 원출처 |
|---|---|---|---|
| 비수축 카올린의 수분 프로파일 | 두께 2.95 cm, 21°C, 관측 간격 1460 s, 28점/스캔, 약 20분/프로파일; 단점 약 40 s, 정확도 1%로 기술 | 편면 건조 NMR; 간격 0.5–2 mm. 정확도 1%의 자세한 분모 not found. 그림 2의 D 축은 10⁻¹⁰–10⁻⁷ m²/s이며 이 축을 실측 최소/최대라고 주장하지 않음 | Ketelaars, Pel, Coumans, Kerkhof (1995), Chemical Engineering Science 50(7), 1187–1191, https://doi.org/10.1016/0009-2509(94)00494-C ; https://pure.tue.nl/ws/files/1402907/617457.pdf |
| 카올린 유효 확산 적합 예 | 4 mm 시편, θ₀=0.40. D=D₀exp(aθ)에서 D₀=1.6×10⁻⁹ 또는 1.1×10⁻⁹ m²/s, a=3.1 또는 4.3 (체적분율 기준) | 각각의 적합 방법에 따른 값; 다른 두께에 그대로 적용 금지. 25 mm 시편 계수는 이번 열람에서 수식 지수 확인이 불충분하여 not found | 동일 논문, https://pure.tue.nl/ws/files/1402907/617457.pdf |
| 석고 IR 건조의 유효 확산 | 50, 65, 85°C에서 각각 2.9920×10⁻⁹, 3.7527×10⁻⁹, 3.9386×10⁻⁹ m²/s; 활성화에너지 7.3795 kJ/mol | 대기압 IR 박층 건조 곡선 적합; 깊이별 독립 실측 D가 아니며 IR 조건 외·탈수 구조 변화 영역으로 외삽 금지. 확인한 초록의 수치, 원시 표 not found | M. Kalender (2017), Construction and Building Materials 155, 947–955, https://doi.org/10.1016/j.conbuildmat.2017.08.094 |
| 벽돌 열습기 물성 예 | ρ_d=2087 kg/m³, c_p=840 J/(kg·K), k=1+0.0047w W/(m·K), w는 kg/m³; 건조 증기저항계수 μ=24.79, 모세관 수분량 130 kg/m³, 개기공률 0.13 | 특정 벽돌과 실험의 물성표. 임의 제조재의 상수 아님. 저자들은 물성함수 변화가 질량 및 수분 전선 예측에 서로 다른 영향을 주는 것을 확인 | Van Belleghem, Steeman, Janssen, Janssens, De Paepe (2014), Building and Environment 81, 340–353, table 1, https://doi.org/10.1016/j.buildenv.2014.06.024 ; https://backoffice.biblio.ugent.be/download/5670988/5671903 |
| 풍동 벽돌 시험 공기 | 23.8±0.2°C, 44±0.8 %RH(표준편차); 저울 0.1 g, 질량변화 불확실성 약 0.14 g | 풍동 실험과 별도 중성자 실험 구별. 약 3시간의 초기 일정 건조율 구간. 단위 면적 또는 전체 시편 질량의 변환을 명시 | 동일 논문, https://backoffice.biblio.ugent.be/download/5670988/5671903 |
| 표면 열·증기압 전달 예 | 실내 h_total=8 W/(m²·K), β_p=25×10⁻⁹ kg/(m²·s·Pa); 실외 h_total=17 W/(m²·K), β_p=75×10⁻⁹ kg/(m²·s·Pa) | 건물 표면 예시, 복사 포함 전체 열전달계수와 순수 대류 구별. β_p≈7×10⁻⁹ h_conv라는 해당 공기 조건의 관계. 산업 건조 덕트의 독립 계측값 아님 | Künzel (1995), §2.4.3, 식 31·표 5, https://wufi.de/en/wp-content/uploads/sites/11/Kuenzel_Diss_1994_EN.pdf |
| 물 증발잠열 | Künzel의 일정값 근사 2500 kJ/kg=2.5×10⁶ J/kg | 온도 변화에 따라 IAPWS h_g−h_f로 계산. 흡착 결합에너지·다른 용매는 이 값으로 대체 불가 | Künzel (1995), https://wufi.de/en/wp-content/uploads/sites/11/Kuenzel_Diss_1994_EN.pdf ; IAPWS IF97 R7-97(2012), https://iapws.org/technical-guidance/release/IF97-Rev |
| Sander 사암, 순수 물 모세관 계수의 근사 | 포화 수분량 130 kg/m³에서 흡수 D_WS=1.39×10⁻⁷, 건조 D_WW=4.63×10⁻⁸ m²/s | 흡수 및 건조 실험에 근거한 산정법, 동일 상수 아님; 염 함유량별 값 변화. 독립 직접 측정된 상수로 해석 금지 | Rucker, Holm, Krus (2000), Materialsweek, Munich, table 1, https://publica-rest.fraunhofer.de/server/api/core/bitstreams/16056a85-509f-4189-9bf7-f054da95ba75/content |

### 3.1 계수의 독립 추정

밀봉 기준면 x=0에서 g(0,t)=0이고 S_w=0일 때, 보존식과 Fick 식을 결합하면

$$
D_{\rm eff}(x,t)=
\frac{\int_0^x\partial_t w(\xi,t)\,d\xi}{\partial_x w(x,t)}.
$$

θ를 사용해도 일정 ρ_l이면 같은 식이다. 기준면에 유량이 있으면 분자에서 g(0,t)를 빼야 한다. 구배가 0에 가까울 때는 불안정하므로 미분 노이즈와 시간 스캔 오차를 따로 다룬다. 이 방식은 프로파일로부터 확산을 추정하는 연구를 보존식으로 정리한 것이다. Ketelaars et al. (1995), https://doi.org/10.1016/0009-2509(94)00494-C ; Pel, Brocken, Kopinga (1996), International Journal of Heat and Mass Transfer 39(6), 1273–1280, https://doi.org/10.1016/0017-9310(95)00201-4 . Pel, Ketelaars, Adan, van Well (1993), IJHMT 36(5), 1261–1267, https://doi.org/10.1016/S0017-9310(05)80095-X 는 급격한 구배의 측정 해상도 문제를 다룬다.

측정 권고(본 연구의 실험계획):
1. D(w,T): 옆면과 반대 면을 밀봉한 시편에서 초기 상태, 깊이별 프로파일, 시간 변화로 추정한다. 두께와 풍속이 다른 일부 시험을 독립 검증에 남긴다.
2. a_w(w,T): 건조·가습 방향의 등온선을 별도 계측한다. ISO 12571:2021, 3판, https://www.iso.org/standard/79595.html .
3. δ_p: 컵법 등 증기 투과 측정. ISO 12572:2016, 2판, https://www.iso.org/standard/64988.html .
4. 모세관 전달: 부분침수 흡수계수. ISO 15148:2002, 1판, https://www.iso.org/standard/26500.html . 흡수계수를 건조 확산계수로 동일시하지 않는다.
5. 수분량 기준: 재료에 알맞은 건조 질량 측정. ISO 12570:2000, 1판, https://www.iso.org/standard/2444.html . 열로 화학적 결합수가 빠지는 재료는 별도 수분 정의가 필요하다.
6. h와 β_p: 불활성 열전달 시편 또는 젖은 기준면을 실제 공급 조건에서 사용하여 독립 추정하고, 이후 두께별 결과를 맞추기 위해 모든 계수를 동시에 변경하지 않는다. 상관식은 초기 후보값일 뿐이다. 근거: https://handbook.ashrae.org/Handbooks/F25/SI/f25_ch04/f25_ch04_si.aspx ; https://doi.org/10.1016/j.ijheatmasstransfer.2011.08.047 .

위 ISO 원문은 공개 초록 및 서지정보를 확인했으며, 유료 전문의 세부 조항·정확도 값을 확인한 것으로 주장하지 않는다. 건축 구성품 열습기 수치해석의 참고 표준 EN 15026:2023, https://www.dinmedia.de/en/standard/din-en-15026/369808466 . 산업 제품에 그대로 적용되는 필수 합격규격은 아니다.

### 3.2 전이 가능성과 미확인 영역

- 동일한 물질, 공극률, 방향성, 제조 이력, 초기 수분 상태, 온도 및 수분 범위에서 먼저 전이한다. 이는 본 연구의 채택 조건이다. 재료 계수의 실측 필요성 및 수분의존성 근거: https://doi.org/10.1016/0009-2509(94)00494-C ; https://doi.org/10.1016/0017-9310(95)00201-4 .
- 고온 편면 가열 시 내부 증기 이동과 건조 전선을 관측한 벽돌 연구가 있으므로 상온 유효 D 하나로 온도 구배가 있는 모든 공정의 정확도를 주장하지 않는다. https://doi.org/10.1016/j.ces.2009.03.012 .
- 염의 축적 및 결정화, 화학적 수화, 제품 변형이 중요한 경우 순수 물 보존 모델의 상태량만으로 충분한지 확인해야 한다. https://publica-rest.fraunhofer.de/server/api/core/bitstreams/16056a85-509f-4189-9bf7-f054da95ba75/content ; https://doi.org/10.1177/1744259120925850 .
- 임의 제품의 확산계수 불확실성 분포, 각 면 접촉저항, 두 면 실제 공기의 유동 방정식과 상관계수의 보편적 범위, 주기적 경계조건에 대한 독립 검증 오차: **not found**. 대상 재료가 아직 특정되지 않았으므로 수치 라이브러리의 기본값으로 승인하지 않는다.

## 4. (d) 공개 실측 검증자료

검색은 porous drying moisture profiles NMR one-sided drying, two-sided drying moisture content profile, asymmetric boundary drying paper, concrete two-direction drying RH depth, neutron radiography coupled drying, open data moisture profile drying, sorption vapor permeability standards 등의 영문 표현과 관련 원문 DOI·기관 저장소를 병행했다. 논문 검색에서 발견한 그래프와 표를 실제 측정인지 계산인지 확인했다. 데이터 공개는 논문 원문을 읽을 수 있다는 뜻과 별개이다. 일부 PDF 페이지 이미지 요청은 캐시 오류였으며 텍스트 원문으로 확인된 내용만 인용했다. Künzel 원문 식 페이지 이미지는 확인했다. 이번 검색은 체계적 리뷰 전체의 완전성이나 최신 모든 자료의 포괄성을 보장하지 않는다.

### 4.1 자료 목록 및 사용 가능성

| ID | 문헌 및 실험 | 공개 관측량과 조건 | 접근·재사용 및 제한 |
|---|---|---|---|
| D1 편면 실제 수분 | Ketelaars, Pel, Coumans, Kerkhof (1995), Chemical Engineering Science 50(7), 1187–1191, Drying kinetics: a comparison of diffusion coefficients from moisture concentration profiles and drying curves. https://doi.org/10.1016/0009-2509(94)00494-C | 비수축 카올린의 시간별 깊이 수분분율, 반대 면 불투과. 그림 1–2. 21°C, 두께 2.95 cm, NMR | TU/e 공개 PDF https://pure.tue.nl/ws/files/1402907/617457.pdf . 저장소 고지상 개인 연구용 등 제한이 있어 원 그림의 재배포·상업적 이용 권한을 추정하지 않음. 원시 CSV, 완전한 동기화 면별 공기 로그, 독립 저울 시계열 not found |
| D2 편면 비등온 실제 수분 | G.H.A. van der Heijden, H.P. Huinink, L. Pel, K. Kopinga (2009), Chemical Engineering Science 64(12), 3010–3018, Non-isothermal drying of fired-clay brick, an NMR study. https://doi.org/10.1016/j.ces.2009.03.012 | 한쪽을 건조하는 벽돌, NMR 수분 및 온도에 따른 건조 전선. 원통 지름 40 mm·길이 70 mm, 측면과 바닥 밀봉, 가열 램프 입력 10/30/50/100 W(흡수 열유속 아님) | 저자 기관 페이지 https://research.tue.nl/en/publications/non-isothermal-drying-of-fired-clay-brick-an-nmr-study/ ; 관련 학위자료 https://pure.tue.nl/ws/files/3678245/719821.pdf . 확인 가능한 원문 부분과 초록 근거. 전체 raw 데이터, 면별 복사 흡수율, 재사용 라이선스 not found |
| D3 수분 및 질량, 서로 다른 실험 | M. Van Belleghem et al. (2014), Building and Environment 81, 340–353, Benchmark experiments for moisture transfer modelling in air and porous materials. https://doi.org/10.1016/j.buildenv.2014.06.024 | 그림 8 풍동 질량 변화; 그림 9 별도 중성자 수분 프로파일 실험. 후자는 1시간 간격 프로파일과 단부 측정 제한. 별개 시편·경계를 하나로 묶어 질량폐합 계산하지 않음 | 공개 저자본 https://backoffice.biblio.ugent.be/download/5670988/5671903 . 중성자 데이터 비교에서 단부 영향으로 깊이 약 0.5–2.5 cm 구간을 사용. 전체 깊이 원시표, 재사용 포괄 라이선스 not found |
| D4 양쪽 끝면 실제 수분 | P. Rucker, A. Holm, M. Krus (2000), Materialsweek, Munich, Determination of moisture and salt content distributions by combining NMR and gamma ray measurements. https://publica-rest.fraunhofer.de/server/api/core/bitstreams/16056a85-509f-4189-9bf7-f054da95ba75/content | Sander 사암, NaCl 용액을 66 h 흡수 후 40°C에서 양쪽 노출 끝면으로 건조, 5/174/430 h 후 무게 변화 및 NMR/감마 측정. 그림 3 상단은 질량기준 수분 프로파일(M.-%) | Fraunhofer 기관 공개 PDF, §3.3. 수분과 염이 함께 이동하며 표면 백화가 측정에 영향을 줌. 공기 양면의 개별 RH·풍속·열전달계수와 저울 숫자 원시자료, 공개 재사용 라이선스 not found. 순수 물만의 독립 검증으로 쓰지 않음 |
| D5 편면에 가까운 조건과 양방향 상대습도 실측 | T. Sekki, T. Karvinen, J. Vinha (2020 online, 2021 issue), Journal of Building Physics 44(5), 409–434, https://doi.org/10.1177/1744259120925850 | 150 mm 콘크리트; 자유 노출면부터 25/75/125 mm에서 측정한 RH. 암면(RW) 양방향, EPS/PIR은 반대편 투과 제한. table 6의 12/40/191일 수치 사용 | 기관 공개본 https://researchportal.tuni.fi/files/22191283/1744259120925850.pdf ; 학위논문 고지 https://trepo.tuni.fi/bitstream/handle/10024/231693/978-952-03-4263-0.pdf?isAllowed=y&sequence=2 (해당 논문 CC BY 4.0 표기). RH는 질량이 아니고 수화로 인한 자체 건조 영향. 정확한 불투과 조건과 동일 양면 기체 경계 실험이 아님. 원시 센서 시계열·개별 반복과 동기화 질량 not found |
| D6 실제 다른 면의 열전달·수분 | Hoshi, Kuno, Hashimoto, Iwabuchi, Yanagi, Yoshida (1997), Transactions of the JSME Series B 63(607), 1035–1040, https://doi.org/10.1299/kikaib.63.1035 ; Hoshi, Kuno, Takeshita, Hashimoto, Yanagi, Yoshida (1998), 同誌 64(625), 3037–3044, https://doi.org/10.1299/kikaib.64.3037 | 다층 종이에서 전극 임피던스 수분 및 열전대 온도 관측; 가열 롤 측과 공기·캔버스 측의 건조 차이. 후속 논문의 1D 열·물질 이동 모델 | J-STAGE 공개 서지·초록. 이번 열람에서 PDF 전문 페이지 접근 실패, 그림 숫자 및 실측 계수 not found. 두 기체 면이 모두 노출된 실험은 아니며 공개 원시 측정값·라이선스 not found |
| D7 공개 수치 벤치마크 | Hagentoft et al. (2004), Journal of Thermal Envelope and Building Science 27(4), 327–352, Assessment method of numerical prediction models for combined heat, air and moisture transfer in building components: benchmarks for one-dimensional cases. https://doi.org/10.1177/1097196304042436 | 1D HAM 수치해석 벤치마크 5개(해석해 1개와 수치 비교 4개) | 코드/방정식 확인에 적합; 독립 실측 데이터와 혼동 금지. 공개 원시 실험 수분 프로파일 자료 아님 |

D1–D4는 수분량에 관한 직접 실험이며 D5는 상대습도 실험이다. D6은 비대칭 물리 메커니즘의 직접 관련 사례이지만 본문 수치를 확보하지 못했다. 본 조사에서 확인한 D4는 실제 양면 수분 프로파일이 있다는 증거지만, 염이 포함되어 있고 공기 경계조건의 상세값이 없어 동일한 순수 다공질 재료의 편면 실험 D1과 통합하여 D를 피팅할 수 없다.

추가 탐색: G. Hedenblad (1997), Drying of construction water in concrete, BFR T9:1997, Lund 공개 서지 https://portal.research.lu.se/en/publications/drying-of-construction-water-in-concrete/ . ACI 302.2R-06 §2.2의 깊이별 RH 관련 도식 및 단면/양면 구분은 공학적 배경이나, 공개 원시 실측표는 확인되지 않았다. 오래된 가이드의 공개 사본 https://www.super-krete.com/uploads/content-documents/ACI%203022R%2006_1520374127.pdf . 따라서 P103 수치 검증에는 사용하지 않았다. 공개 데이터 저장소에서도 수축 또는 초음파 실험 자료를 찾았으나 양면 각각의 실제 깊이별 수분량으로 확인할 수 없는 자료는 채택하지 않았다(예: https://zenodo.org/records/13843475 ; https://doi.org/10.5281/zenodo.14793771 ).

**결론: 동일 배치, 동일 재료 및 초기조건, 편면·대칭 양면·서로 다른 양면 조건, 전체 깊이 시간별 실제 수분량, 동기화 독립 질량과 면별 증기 유속, 명시된 공기 시간표 및 재사용 허가를 모두 만족하는 단일 공개 데이터셋 — not found.** 그래프 디지털화는 가능 여부를 라이선스와 함께 확인해야 하며 이번 조사에서는 하지 않았다. P103 연구용으로 표의 수치만 재계산하였다.

## 5. (e) 재현 가능한 비교 및 판정 계약

검증을 세 층으로 분리한다. V1은 방정식·코드 구현 검증, V2는 공개 실험에서 일부 가설을 검증, V3는 독립 실제 제품 시험에서 목표 사용처의 예측 정확도 검증이다. ASME V&V 20-2009(R2021)의 목적 및 검증점별 불확실성 원칙 참고: https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer . 수치 벤치마크와 실험은 서로 대체하지 않는다.

### 5.1 질량수지 및 수분 프로파일 오차 정의

예측 모델의 수치 잔차:

$$
R_{\rm num}(t)=M(t)-M(0)+\sum_i A_i\int_0^t j_i(\tau)d\tau-\int_0^t\int_V S_w\,dV\,d\tau.
$$

$$
\epsilon_{\rm num}=|R_{\rm num}|/M(0).
$$

M(0)>0이며 분자·분모는 kg. 초기 수분량이 검출한계 미만이면 상대오차 대신 절대오차를 사용한다. 제거량 기준 상대오차도 별도 표기할 수 있지만 제거량이 거의 0인 구간에는 사용하지 않는다. 위 식은 질량보존식의 체적 및 시간 적분에서 유도된다. 물리 기준: https://wufi.de/en/wp-content/uploads/sites/11/Kuenzel_Diss_1994_EN.pdf .

독립 실험 잔차에는 수치 모델이 자체적으로 출력한 유속이 아니라 독립 센서의 값을 쓴다. 건조 고체량이 일정하고 용매가 물뿐이면

$$
M_{\rm scale}(t)=m_{\rm wet}(t)-m_d,\qquad
M_{\rm prof}(t)=\int_V w_{\rm obs}(\mathbf{x},t)dV.
$$

$$
R_{\rm exp,prof}=M_{\rm prof}-M_{\rm scale},\quad
R_{\rm exp,air}=M_{\rm scale}(t)-M_{\rm scale}(0)+E_{\rm air}(t)
$$

(무수분원 조건). 각 덕트의 건공기 질량유량이 입출구에서 동일하면 기체에 새로 들어간 수분 유량은 \(\dot m_{da}(Y_{\rm out}-Y_{\rm in})\) [kg/s], Y=m_v/m_da [kg/kg-dry-air]이다. 실제로는 공기 제어체적 저장 변화, 응축·누설·외부 수분 유입을 별도로 계측하여 제품에서 빠진 물 E_air를 구한다. 수분분율 대신 습도비를 사용하거나 질량분율 Y/(1+Y)를 일관되게 변환한다. ASHRAE Handbook—Fundamentals 2025 SI ch.1 Psychrometrics, https://handbook.ashrae.org/Handbooks/F25/SI/f25_ch01/f25_ch01_si.aspx ; 건조 기준 질량, https://www.iso.org/standard/2444.html . 측정 깊이 양끝이 누락된 D3과 같은 경우는 전체 질량 적분을 주장하지 않는다.

수분 프로파일 예측 오차는 시편 s, 시각 k, 깊이 l에서:

$$
RMSE_w=\sqrt{\frac{\sum_{s,k,l}\omega_{skl}(\hat w_{skl}-w_{skl})^2}{\sum_{s,k,l}\omega_{skl}}}.
$$

단위 kg/m³. 기본 가중치는 독립 시편 및 시각 간 균등, 깊이 간격이 다르면 해당 측정 체적 또는 길이에 비례시키는 것으로 사전 정의한다. NMR 슬라이스 평균은 셀 평균 또는 실제 센서 공간 응답과 비교한다. 온도 RMSE [K], RH RMSE [%p], 질량 RMSE [kg]는 별개이며 RH를 질량수분량으로 바꾸려면 같은 재료·온도·이력의 등온선과 변환 불확실성이 필요하다.

$$
MAE_w=\frac{\sum\omega|\hat w-w|}{\sum\omega},\quad
E_{\max}=\max|\hat w-w|,\quad
E_\Delta=|\Delta\hat w-\Delta w|,\quad
x_c=\frac{\int xw\,dx}{\int w\,dx}.
$$

추가로 최대 수분 위치, 수분질량 중심 x_c [m], 두 면 온도·증발 유속, 종료시 최악점 함수율을 기록한다. 같은 위치에서 비교해야 한다. 이 지표들은 본 연구가 제안한 판정용 정의이다. 특정 용도에서의 보편 RMSE 허용값은 not found.

### 5.2 V1: 합성 해석해로 수치 구현 검증 (실행 완료)

경계면이 서로 다른 조건에서도 폐합이 유지되는지를 검사하기 위해 제조해(manufactured solution)를 본 연구에서 구성하였다. 수치해석 검증 목적이며 실제 물성 적합이나 실험 검증이 아니다. 참조 방법론: https://doi.org/10.1177/1097196304042436 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

고정 D, S_w=0일 때 다음 해를 선택했다.

$$
w^*(x,t)=w_0+bx+cx^2+at,\quad
b=q_A/D,\quad c=-(q_A+q_B)/(2DL),\quad a=-(q_A+q_B)/L.
$$

q_A, q_B는 두 표면의 양의 외향 유속 [kg/(m²·s)]. a=2Dc 이므로 PDE를 만족하며, 좌측 D∂_x w=q_A, 우측 −D∂_x w=q_B를 만족한다. 각 면의 Robin 경계 j_i=k_{w,i}(w_{s,i}−w_{eq,i}(t))를 부과하되 정확해로부터 w_eq,i(t)=w*(x_i,t)−q_i/k_w,i를 구성한다. k_w=0이면 q=0으로 밀봉. 이 w_eq는 검증을 위해 인위적으로 정한 경계의 등가 고체농도이지 실측 기상 습도가 아니다.

공통 합성값: L=0.02 m, A=0.01 m², D=10⁻⁸ m²/s, w_0=100 kg/m³, t_end=3600 s, Δt=10 s. 이 값에는 문헌 물성이라는 의미가 없다. 초기 프로파일은 상수 w_0가 아닌 위 이차식의 t=0 값이다.

| 시험 | q_A [kg/m²/s] | q_B | k_w,A [m/s] | k_w,B | 용도 |
|---|---:|---:|---:|---:|---|
| one | 2×10⁻⁵ | 0 | 1×10⁻⁵ | 0 | 편면 |
| two | 1×10⁻⁵ | 1×10⁻⁵ | 1×10⁻⁵ | 1×10⁻⁵ | 대칭 양면 |
| held | 3×10⁻⁵ | 5×10⁻⁶ | 2×10⁻⁵ | 5×10⁻⁶ | 추가 비대칭 조건 |

유한체적(FV) N개 셀, 암시적 Euler. 내부 플럭스를 하나의 수치값으로 공유하여 상쇄시킨다. 면 반셀 확산저항과 경계 저항의 직렬 합성:

$$
k_{\rm eff}=(1/k_w+\Delta x/(2D))^{-1},\quad
j_i=k_{\rm eff,i}(w_{\rm cell,i}-w_{eq,i}).
$$

k_w=0이면 k_eff=0. 기준선 B0는 정확해의 순간 평균값을 모든 셀에 주는 낙관적 oracle이다. 실제 평균 모델보다 유리한 설정으로, 총량을 정확히 알아도 프로파일이 틀릴 수 있음을 보여 준다. FV 정확해 비교는 점값이 아니라 셀 평균이며 x² 항에 Δx²/12를 더한다.

직접 실행한 Python/NumPy/SciPy 계산 코드(다른 시뮬레이터 저장소 코드는 실행하지 않음):

~~~python
import numpy as np
from scipy.linalg import solve_banded
L=.02; A=.01; D=1e-8; t_end=3600.; dt=10.; w0=100.
for label,q0,qL,k0,kL in [
    ('one',2e-5,0.,1e-5,0.),
    ('two',1e-5,1e-5,1e-5,1e-5),
    ('held',3e-5,5e-6,2e-5,5e-6)]:
    for N in [20,40,80]:
        dx=L/N
        x=(np.arange(N)+.5)*dx
        b=q0/D
        c=-(q0+qL)/(2*D*L)
        a=-(q0+qL)/L
        exact=lambda t:w0+b*x+c*(x*x+dx*dx/12)+a*t
        surf=lambda t:np.array([w0+a*t,w0+b*L+c*L*L+a*t])
        k=np.array([k0,kL]); q=np.array([q0,qL])
        ke=k/(1+k*dx/(2*D))
        w=exact(0); M0=A*dx*w.sum()
        cum=np.zeros(2); r=D*dt/dx**2
        mat=np.zeros((3,N))
        mat[0,1:]=-r; mat[2,:-1]=-r
        mat[1,:]=1+2*r
        mat[1,0]=1+r+dt*ke[0]/dx
        mat[1,-1]=1+r+dt*ke[1]/dx
        for i in range(int(t_end/dt)):
            env=surf((i+1)*dt)-np.divide(q,k,out=np.zeros(2),where=k!=0)
            rhs=w.copy()
            rhs[0]+=dt*ke[0]*env[0]/dx
            rhs[-1]+=dt*ke[1]*env[1]/dx
            w=solve_banded((1,1),mat,rhs)
            cum+=A*dt*ke*(w[[0,-1]]-env)
        ref=exact(t_end); M=A*dx*w.sum()
        er=abs(M-M0+cum.sum())
        rm=np.sqrt(np.mean((w-ref)**2))
        base=np.sqrt(np.mean((np.mean(ref)-ref)**2))
        print(label,N,'rm',rm,'baseline',base,'closure',er,
              'M0',M0,'M',M,'flux',cum,'refmass',A*dx*ref.sum())
~~~

실행 결과(반올림):

| 시험 | N | FV 수분 RMSE [kg/m³] | 평균 기준선 RMSE [kg/m³] | FV 절대 폐합잔차 [kg] |
|---|---:|---:|---:|---:|
| one | 20 | 0.00653125 | 5.953528 | 3.27×10⁻¹⁶ |
| one | 40 | 0.00163568 | 5.960519 | 2.91×10⁻¹⁶ |
| one | 80 | 0.00040910 | 5.962266 | 2.55×10⁻¹⁶ |
| two | 20 | 0.01000524 | 1.481384 | 3.15×10⁻¹⁶ |
| two | 40 | 0.00250554 | 1.488382 | 2.80×10⁻¹⁶ |
| two | 80 | 0.00062665 | 1.490130 | 1.74×10⁻¹⁶ |
| held | 20 | 0.01711822 | 7.659881 | 2.17×10⁻¹⁶ |
| held | 40 | 0.00428672 | 7.670403 | 1.93×10⁻¹⁶ |
| held | 80 | 0.00107213 | 7.673033 | 2.44×10⁻¹⁶ |

수치 출처는 위 본 연구의 코드 실행이며 외부 문헌 수치가 아니다. held N=40에서 초기 M0=0.0236666667 kg, 해석 최종 M*=0.0224066667 kg, 수치 최종 M=0.02240749115 kg, 두 면 누적 수분유출량 약 0.00107955 kg 및 0.00017963 kg이다. 폐합잔차/초기 질량은 약 8.1×10⁻¹⁵. 정확해 제거량 A(q_A+q_B)t=0.00126 kg과 수치 제거량은 작은 차이가 있다. 수치 폐합과 정확해 오차가 별개임을 보여 준다. 셀수를 두 배로 했을 때 이 특별한 제조해의 RMSE는 약 1/4로 감소하였다. 시간 수렴 일반성은 이 해 하나로 입증되지 않으며 Δt 독립 검증을 추가해야 한다.

판정: **이 코드는 수분 확산 보존 및 면별 Robin 경계에 한해 수치 확인 성공.** 실제 공통 엔진, 열 연성, 물성 추정, 공기 네트워크, FMI, 가변 D, 수축, 물리 예측 정확도는 이 코드로 검증하지 않았다. held는 별도 계산 사례이지 데이터를 숨긴 블라인드 실험은 아니다.

### 5.3 V2: 공개 깊이별 상대습도 데이터의 실제 홀드아웃 비교 (실행 완료)

Sekki, Karvinen, Vinha (2020/2021), Journal of Building Physics 44(5), 409–434, table 6의 측정 RH를 사용한다. https://doi.org/10.1177/1744259120925850 ; https://researchportal.tuni.fi/files/22191283/1744259120925850.pdf .

공개 표에서 150 mm 콘크리트의 25, 75, 125 mm 깊이, 12, 40, 191일에 대해 RW(암면, 상대적으로 양방향 건조), EPS/PIR(반대편 수증기 전달 제한) 자료를 읽었다. 실험은 약 21°C, 50%RH 실내 조건의 콘크리트 건조를 포함한다. 수화와 이로 인한 RH 감소가 발생할 수 있으며, 건조한 암면과 EPS/PIR이 실제 공기 직접 노출과 밀봉에 정확히 대응하는 것은 아니다. 아래 값은 해당 표의 원래 정밀도를 유지해 0–1 상대습도로 기록한 작은 데이터 부분집합이다.

| 일 | 재료/경계 | 25 mm | 75 mm | 125 mm |
|---:|---|---:|---:|---:|
| 12 | EPS | .86 | .90 | .90 |
| 12 | PIR | .86 | .90 | .88 |
| 12 | RW (held) | .86 | .90 | .85 |
| 40 | EPS | .80 | .88 | .86 |
| 40 | PIR | .80 | .88 | .88 |
| 40 | RW (held) | .80 | .87 | .79 |
| 191 | EPS | .77 | .85 | .85 |
| 191 | PIR | .76 | .85 | .85 |
| 191 | RW (held) | .76 | .83 | .76 |

출처: 위 논문 table 6. 표의 반올림을 넘어선 측정 불확실성, 시편별 원자료는 not found.

비교 가설:
- B0: 편면에 가까운 EPS/PIR 평균 프로파일을 양방향 RW에도 그대로 전이한다.
- B1: 두 면의 건조 구동이 유사하다는 단순 거울대칭 가설로, EPS/PIR 평균의 125 mm 값을 25 mm 값으로 대체하며 75 mm 값은 유지한다.
- RW 수치로 B0·B1 파라미터를 맞추지 않는다. 같은 일자의 EPS/PIR 실측 자료가 이미 가용하다고 가정한 사후 교차조건 비교이며 시간 미래를 예측하는 모델은 아니다. 출판된 자료를 모두 볼 수 있었으므로 완전한 사전등록 블라인드 홀드아웃은 아니다. 실제 비대칭 조건을 계산하는 열·수분 PDE 검증과도 다르다.

~~~python
import numpy as np
rw=np.array([[.86,.90,.85],[.80,.87,.79],[.76,.83,.76]])
eps=np.array([[.86,.90,.90],[.80,.88,.86],[.77,.85,.85]])
pir=np.array([[.86,.90,.88],[.80,.88,.88],[.76,.85,.85]])
b=(eps+pir)/2
m=b.copy()
m[:,2]=m[:,0]
for name,p in [('same',b),('mirror',m)]:
    print(name,p,100*np.sqrt(np.mean((p-rw)**2)),
          100*np.mean(abs(p-rw)),100*np.max(abs(p-rw)))
~~~

| 비교 | RMSE [%p RH] | MAE [%p RH] | 최대절대오차 [%p RH] |
|---|---:|---:|---:|
| B0 same | 4.29793 | 2.72222 | 9 |
| B1 mirror | 0.91287 | 0.66667 | 2 |

분모는 3시각×3깊이=9개 표 셀. 9개의 독립 시편을 뜻하지 않는다. 출처: 위 table 6과 직접 실행한 코드. 예컨대 191일 B0=(.765,.85,.85), B1=(.765,.85,.765), RW=(.76,.83,.76). B1이 이 소규모 표에서 더 잘 맞는다는 것 외에 통계적 유의성 또는 범용 D의 정확도 주장은 하지 않는다. 실제로 중앙점도 건조 조건 변경에 따라 변할 수 있는데 이 기준선은 그 효과를 표현하지 않는다.

**중요: 이 자료에서 전체 수분 질량수지 폐합은 not found.** RH를 임의로 kg/m³로 바꾸지 않았다. 이 비교는 표면 경계의 위치 정보를 무시하는 기준선보다 두 면의 위치를 고려하는 가설이 유리할 수 있음을 보여 주지만, 수분 질량 모델 M1/M2의 독립 실험 예측 성공은 아니다. 실험자료의 질량 및 깊이별 실제 수분량을 동시에 확보하면 다음 V3로 교체·보완해야 한다.

### 5.4 V3: 진짜 홀드아웃 및 폐합 검증 계획 (미실행)

본 연구가 제안하는 실제 실험 계획이다. 초기 후보 재료는 단순하고 고정 체적 가정이 성립하는 카올린 또는 소성 다공질 벽돌로 두되 실제 엔진 고객 제품이 정해지면 별도 재료를 선정한다. 근거 시험법 및 물성 측정: https://doi.org/10.1016/0009-2509(94)00494-C ; https://doi.org/10.1016/j.ces.2009.03.012 ; https://www.iso.org/standard/79595.html ; https://www.iso.org/standard/2444.html .

| 시험군 | 면 A | 면 B | 목적 |
|---|---|---|---|
| C0 | 실측 일정 공급 | 수분 밀봉, 실제 열경계 측정 | D(w,T) 추정의 일부 |
| C1 | 일정 공급 | 동일 공급 | 보존·대칭 검사 및 두 면 동시 노출 |
| H1 | 정해진 T_A/RH_A/U_A | 서로 다른 T_B/RH_B/U_B | 실제 비대칭 홀드아웃 |
| H2 | H1의 B 조건 | H1의 A 조건 | 재료/초기조건 대칭인 경우 좌우 교환 불변성 |
| H3 | 시간표에 따른 공급 변화 | 독립 시간표 | 가변 공급·FMI 시간 결합 검증 |
| H4 | C0와 다른 두께·동일 재료 | 조건 고정 | 물성 전이·내부 구배 검증 |

구체적 온도·습도·풍속의 값은 대상 재료와 안전한 물성 범위를 확인한 뒤 사전등록한다. 현재 수치: not found. 반복 시편 수는 측정 변동과 판정 요구 오차에 대한 사전 검정력 계산으로 결정하며 본 자료에서 독립 반복 분산이 부족하여 숫자를 단정하지 않는다.

1. 동일 재료 배치에서 무작위 시편을 나누고 실제 초기 프로파일과 건조질량, 두께, 양면 위치를 기록한다.
2. 독립 재료시험 및 C0의 일부로만 D, 흡탈착 등온선, 열물성을 추정한다. 열·물질 전달계수는 가능하면 별도 기준면 계측으로 확보한다.
3. 데이터 분리는 시편·경계조건 실행 단위로 한다. 한 프로파일 안의 깊이 또는 인접 시각을 무작위로 나누지 않는다. 파라미터·코드·단위 변환·시간표·판정지표·허용오차를 동결한 후 홀드아웃을 열람한다.
4. 모든 모델에 동일한 초기조건과 측정 시점에 알려진 경계조건을 제공한다. 평균 모델 B0, 상수 D 모델 B1, 수분/온도 의존 모델 M1-T, M2를 동일한 홀드아웃에 비교한다. 모델이 더 복잡해져도 미지 계수를 홀드아웃에 재적합하면 예측 검증으로 세지 않는다.
5. 독립 저울, 전두께 NMR/중성자/절단 건조질량 프로파일, 온도, 두 면 공기 입출구 습도·유량을 시간 동기화한다. 기체 저장량, 응축, 누설 및 수축을 기록한다. 특히 측정 해상도와 스캔 기간을 메타데이터로 남긴다. NMR 시간 및 공간 측정 제약의 실험 근거: https://pure.tue.nl/ws/files/1402907/617457.pdf ; 단부 영향의 사례: https://backoffice.biblio.ugent.be/download/5670988/5671903 .
6. 각 시편의 R_exp,prof 및 R_exp,air, 수치 R_num, RMSE_w, Δw 오차, 최대 수분 및 온도, 종료 조건 오판을 계산한다. 지표는 평균뿐 아니라 시편별 결과를 공개한다.
7. 측정된 초기조건·재료·경계 불확실성을 전파한다. 서로 독립일 경우 비교 오차의 결합 표준불확실성을 아래처럼 정의할 수 있으며 상관이 있으면 공분산을 포함한다.

$$
u_c=\sqrt{u_{\rm exp}^2+u_{\rm num}^2+u_{\rm input}^2}.
$$

모두 비교 대상과 동일 단위. 이 식은 독립 오차의 분산 합 공식이며, ASME V&V 20의 검증점·입력·수치 및 실험 불확실성의 구분에 근거한 본 연구의 단순화이다. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

### 5.5 무엇이 모델을 기각하는가

| 판정 항목 | 사전 계약 제안 | 실패 시 |
|---|---|---|
| 수치 질량보존 | V1에서 ε_num≤10⁻⁶를 일단 개발용 수치 허용치로 제안(문헌 보편치 아님); 더 엄격한 값은 실제 솔버 정밀도 및 누적 시간에 맞춤 | 수치검증 실패. 내부 플럭스·시간적분·FMI 경계 점검 |
| 망·시간 수렴 | Δx, Δt 독립 감소; 비교 지표 변화가 사전에 할당한 수치 오차 예산 안으로 들어옴 | 솔버·격자 부적합 |
| 방향성 | H2 거울 변환 후 동일한 물성·초기조건에서 수치 오차 범위 내 일치 | 법선 부호·면 바인딩 오류 가능성 |
| 독립 측정 질량폐합 | 실험 폐합잔차가 사전 계측 불확실성과 미계측 유출 예산을 벗어나지 않음 | 실험자료의 판정 보류, 계측 문제와 모델 오차 구별 |
| 수분 프로파일 | 잠근 홀드아웃에서 제품 사용처 기준 RMSE, E_Δ 및 최악 위치 오차 만족; B0/B1 대비 사전 정의한 의미 있는 개선 | 단순 모델 채택 유지 또는 고급 모델 기각 |
| 종료 결정 | 합격/불합격 오판 위험이 사용자 계약 안에 있음 | 실제 생산 설정값 추천 모델로 채택 불가 |
| 외삽 | 시험된 온도·수분·유동 범위만 승인하고 범위 밖은 미검증 | 경고 및 실험 요청 |

표의 숫자 10⁻⁶은 합성 수치 실험의 설계 기준이다. 산업 건조 프로파일에 대한 보편 절대 허용량, RH 허용 오차, 허용 결합수분 오차는 **not found**. 사용자 승인 제품 규격과 측정 불확실성 없이 '독립 정확도 합격'을 내리지 않는다. V1 폐합이 0에 가깝더라도 V3에서 내부 구배가 틀릴 수 있다. 반대로 실험 질량폐합이 불량하면 모델을 무조건 기각하기보다 먼저 검증자료 자체를 보류한다. 검증 원칙: ASME V&V20, https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

## 6. 공통 물리 엔진 연결 설계

아래는 문헌이 보장한 제품 기능이 아니라 프로젝트의 기존 CAD→물리 조합→설정 후보→상태 재현 구조를 사용한 설계 권고이다.

### 6.1 구현 계약

| 입력/상태/출력 | 필드 예 | 의미 |
|---|---|---|
| CAD region | body_id, thickness_m, volume_m3, coordinate_frame | 판 두께 방향 및 좌표계 |
| Face role | face_A_id, face_B_id, lateral_face_ids, normal_sign | 면별 경계와 옆면 밀봉을 분리 |
| Material properties | rho_d, D(w,T), sorption_ads, sorption_des, lambda(w,T), Cv(w,T) | 출처, 단위, 적용범위, 불확실성 및 버전 |
| Face boundary | T_air(t), RH_air(t), flow(t), h_conv(t), beta_p(t), radiation, contact | 각각 A/B에서 독립 바인딩 |
| State | w_cells, T_cells, optional liquid/vapor or hysteresis states | 수분 저장량 및 에너지 저장량 |
| Ledger | E_A, E_B, heat_A, heat_B, mass_residual | 두 면별 누적 질량·열 회계 |
| Output | w_profile, X_max, delta_w, T_profile, stop_time, uncertainty | 설정 후보 판정 |
| Evidence | material_test_ids, source_url, validity_box, heldout_id, tolerance_version | 근거와 실험 조건 |
| Snapshot | physical_time, solver_state, all FMU states, boundaries, flux accumulators, parameter hashes | 정확한 중간 복구 및 재현 |

CAD 형상은 경계의 면적과 방향을 제공할 수 있지만 표면의 물질전달계수, 공기 공급 상태, 재료의 흡착 등온선 및 내부 확산계수를 저절로 결정하는 것은 아니다. 이는 필요한 물성 입력의 분리 원칙이다. 출처: https://wufi.de/en/wp-content/uploads/sites/11/Kuenzel_Diss_1994_EN.pdf ; https://www.iso.org/standard/79595.html ; https://www.iso.org/standard/64988.html .

### 6.2 수치 방법과 FMI 연결

셀 i의 체적 V_i, 면적 A_ij, 셀 사이 수분 유속 j_ij를 i에서 j로 양수로 하면 암시적 보존형 식:

$$
V_i\frac{w_i^{n+1}-w_i^n}{\Delta t}
=-\sum_j A_{ij}j_{ij}^{n+1}+V_i S_{w,i}^{n+1}.
$$

내부 공유면 j_ij=−j_ji; 모든 셀 합에서 내부 플럭스가 상쇄된다. 비선형 D는 공유면 저항으로 계산하며 서로 다른 재료 접촉면은 화학퍼텐셜 또는 수분활성의 일관된 경계가 필요할 수 있어 w 연속으로 무조건 처리하지 않는다. T 및 w의 비선형 연성은 같은 시간 단계의 계면 질량·에너지 회계로 반복 또는 결합 솔버를 사용한다. 유한체적 설계는 위 보존식의 수치화이며 합성 실행은 §5.2 참조. 연성 HAM 물리 근거 https://wufi.de/en/wp-content/uploads/sites/11/Kuenzel_Diss_1994_EN.pdf ; 수치 시험 비교 https://doi.org/10.1177/1097196304042436 .

Modelica Buildings/Modelica 기반 공기 계통에는 입출구 건공기와 수증기 질량·에너지 플럭스, 표면 온도, 면적을 전달한다. 표면 증발의 잠열을 두 솔버가 중복 차감하지 않도록 에너지 상태 정의와 부호를 명시한다. 공기 회로가 각 면에 실제로 공급하는 T, RH, 유량을 시간마다 연결하고, 매크로 스텝 사이의 시계열 적분을 고체 모델과 같은 회계로 맞춘다. 현재 프로젝트 고정유량·유한 형상 검증 범위를 가변 경계 전체의 입증으로 확대하지 않는다.

FMI 3.0.2 사양 §2.2.7.4, https://fmi-standard.org/docs/3.0.2/ 에 정의된 FMU state 저장·복구 API 및 canGetAndSetFMUState, canSerializeFMUState 역량 플래그를 확인한다. 모든 FMU가 동일 기능을 지원한다고 가정하지 않는다. 상태를 저장하는 FMU만 아니라 외부 유한체적 상태, 솔버 이력, 면별 누적 유속, 경계 시간표 및 난수·측정 추정 상태가 있으면 함께 저장한다. 30→60초 연속과 30초 스냅샷 복구→60초의 비교에서 w, T, E_A/B 및 수지 잔차까지 대조하도록 제안한다. 프로젝트의 정확 재현 주장은 별도 제공 사실이며 본 연구에서 실제 엔진을 실행하지 않았다.

### 6.3 연구 라이브러리의 채택 등급

| 등급 | 필요한 증거 | 이번 보고서 |
|---|---|---|
| 0 개념 | 방정식, 물성 정의, 적용범위 | 확보 |
| 1 수치 확인 | 보존, 정확해·수렴, 경계 부호 | 수분 단독 합성 코드 확인; 실제 엔진은 미실행 |
| 2 제한적 공개 관측 대조 | 관측량 및 조건이 맞는 공개 데이터 | RH 표의 교차조건 비교; 실제 수분 프로파일 계산은 미실행 |
| 3 독립 물리 검증 | 잠근 파라미터로 실제 양면 비대칭 데이터의 폐합·오차 확인 | not found / 미실행 |
| 4 사용처 승인 | 제품별 사전 허용치·불확실성·외삽 차단 | not found |

이는 프로젝트용 제안 분류이며 표준 등급 명칭이 아니다. 자기 평가 65/100을 본 조사로 임의 상향하지 않는다. 독립 실험 정확도 항목의 채택 상태는 유지한다.

## 7. 확립된 사실, 관행, 논쟁 또는 증거 부족의 분리

| 판정 | 내용 | 근거 |
|---|---|---|
| 확립 | 수분 보존, 증기압·온도에 따른 전달, 잠열, 표면 법선별 유출 부호 | Künzel 1995, https://wufi.de/en/wp-content/uploads/sites/11/Kuenzel_Diss_1994_EN.pdf ; IAPWS IF97 https://iapws.org/technical-guidance/release/IF97-Rev |
| 실험으로 지지 | 비균일 수분 프로파일, 양면 노출 조건의 실제 수분 프로파일, 서로 다른 면의 영향 | https://doi.org/10.1016/0009-2509(94)00494-C ; https://publica-rest.fraunhofer.de/server/api/core/bitstreams/16056a85-509f-4189-9bf7-f054da95ba75/content ; https://doi.org/10.1299/kikaib.63.1035 |
| 일반 공학적 관행 | 유효 확산계수, Robin 경계, 평판 전달상관식 사용, 국부 평형 | https://doi.org/10.1016/0009-2509(94)00494-C ; https://handbook.ashrae.org/Handbooks/F25/SI/f25_ch04/f25_ch04_si.aspx ; https://wufi.de/en/wp-content/uploads/sites/11/Kuenzel_Diss_1994_EN.pdf |
| 조건부·모델링 불확실성 | 수분·온도 의존 D의 전이, 모세관 이동과 증기 이동 분리 수준, 표면 증발/내부 증발 전선, 유동과 표면계수의 시간의존성 | https://doi.org/10.1016/j.ces.2009.03.012 ; https://doi.org/10.1016/j.buildenv.2014.06.024 ; https://doi.org/10.1016/j.ijheatmasstransfer.2011.08.047 |
| 미입증 | 한 실험의 질량곡선만 적합해 모든 깊이·모든 면·새로운 재료에서 정확하다는 주장 | 보편 검증자료 not found; 기존 프로파일 연구 https://doi.org/10.1016/0009-2509(94)00494-C |
| 미입증 | 동일 재료의 공개 원시 양면 비대칭 기체 건조·수분량·독립 질량폐합과 재사용권 동시 확보 | not found; 가장 가까운 자료 D1–D6 |
| 본 연구 선택 | 1D 보존형 모델을 먼저 구현, 제한된 해석해와 공개 RH 표를 사용한 비교, 열 연성·실제 엔진·V3 미검증 | §5의 재현 코드, https://doi.org/10.1177/1744259120925850 ; 검증 기준 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer |

문헌 간 해석 차이를 모두 학계의 공개적 논쟁이라고 표현하지 않는다. 주된 문제는 근사모델의 적용 범위와 재료별 파라미터 식별성, 검증자료 부족이다. 본 보고서에서 확인하지 못한 원문·수치·권한은 not found로 표시했다. 논문의 모든 전문 및 PDF 그림을 확보한 것은 아니며 일부 기관 원문은 텍스트로만 확인했다. 실제 공통 엔진 코드 또는 실험 설비를 변경하지 않았다.

## 8. 최종 권고 → 근거 URL

| 우리 공통 물리 엔진에 대한 권고 | 직접 근거 URL |
|---|---|
| P103 첫 모델을 전체 두께 1D 수분·열 보존형으로 구성, 면 A와 B의 Robin 조건 독립 바인딩 | https://wufi.de/en/wp-content/uploads/sites/11/Kuenzel_Diss_1994_EN.pdf ; https://doi.org/10.1299/kikaib.63.1035 |
| 물성 계수 D(w,T), 탈착 등온선, 열물성을 별도 계측하고 자료 없는 재료 기본값을 승인하지 않음 | https://doi.org/10.1016/0009-2509(94)00494-C ; https://www.iso.org/standard/79595.html ; https://www.iso.org/standard/64988.html |
| 증발잠열·증기 엔탈피의 중복 차감 금지, 실제 T에 따른 물성 및 포화압 계산 | https://wufi.de/en/wp-content/uploads/sites/11/Kuenzel_Diss_1994_EN.pdf ; https://iapws.org/technical-guidance/release/IF97-Rev |
| 유동별 h, β를 실제 형상·유동에 맞추고 가변 공급을 따로 시험 | https://handbook.ashrae.org/Handbooks/F25/SI/f25_ch04/f25_ch04_si.aspx ; https://doi.org/10.1016/j.ijheatmasstransfer.2011.08.047 |
| 편면 실제 수분 NMR 및 양면 사암 NMR을 서로 다른 검증자료로 관리, 염 영향 명시 | https://doi.org/10.1016/0009-2509(94)00494-C ; https://doi.org/10.1016/j.ces.2009.03.012 ; https://publica-rest.fraunhofer.de/server/api/core/bitstreams/16056a85-509f-4189-9bf7-f054da95ba75/content |
| 공개 콘크리트 RH 표는 경계 비교에만 사용, 질량수분 검증으로 승격하지 않음 | https://doi.org/10.1177/1744259120925850 ; https://researchportal.tuni.fi/files/22191283/1744259120925850.pdf |
| 수치 질량폐합과 독립 실험 폐합 및 프로파일 오차를 분리; 실제 H1/H2 실험과 사전 허용치로 판정 | https://doi.org/10.1177/1097196304042436 ; https://doi.org/10.1016/j.buildenv.2014.06.024 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer |
| FMI 상태와 자체 수분 셀 및 면별 누적 유량을 함께 복구하고 재현 시험 | https://fmi-standard.org/docs/3.0.2/ |
| 독립 실험 정확도 상태는 미채택 유지. 동일 재료의 비대칭 두 면 실측 데이터와 제품별 허용값 확보가 다음 게이트 | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; 해당 완전 공개 데이터 및 보편 허용치: not found |
