---
id: P103-webgpt-adjacent
question_id: P103
domain: common-engine
source: webgpt-adjacent
title: 비대칭 경계에서 다공질 성형체의 내부 수분 구배
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — 건조 프로필의 비대칭 경계
---
# P103 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# P103 후속 연구 — 양면 비대칭 건조: 목재·섬유·전극·식품·관측 기반 제어에서 가져올 것

조사 기준일: 2026-11-29. Deep Research 미사용. 기존 일반 조사(이하 G0)를 GitHub에서 직접 읽었다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P103/webgpt.md (blob eb4162ed8d1a9a56c9a4c05eaf58bfa70f49dfd0). G0의 기존 NMR 카올린, 벽돌, 사암, 콘크리트 RH, 종이, Künzel HAM, ASHRAE, FMI 조사 및 수치실험을 재작성하지 않고, 주로 2021–2026년에 발표된 다른 분야의 1차 연구를 사용했다. 원문·기관 저장소·출판사 초록을 구분한다. 논문의 주장과 본 보고서에서 새로 제안하거나 계산한 내용을 구별한다.

## 0. 판정 요약

**기존의 면별 보존형 열·수분 모델 제안을 유지하되, 관측 가능성(observability), 재료 방향·상변화 상태, 독립 계측에 의한 추정, 제어의 폐루프 검증을 P103의 추가 합격 조건으로 올린다.**

1. 목재 산업은 CT로 얻은 비균일 초기 상태와 재료의 방향·밀도, 표면 전달저항을 구별한다. 평균 건조곡선만으로 물성을 역추정하는 것보다 깊이별 관측을 사용하는 편이 더 유용하다는 직접 비교가 있다. Florisson et al. (2022), European Journal of Wood and Wood Products, https://doi.org/10.1007/s00107-022-01867-7 ; Ouertani et al. (2024), Drying Technology, https://doi.org/10.1080/07373937.2023.2279164 .
2. 섬유 산업의 편면·양면·가열 접촉 편면 비교는 물질 불투과와 열 불투과가 같지 않음을 실험적으로 드러낸다. 한쪽 면을 막아도 그 면에 열을 공급하면 양면 자연 건조보다 더 빨리 건조될 수 있다. Jerkovic et al. (2025), Materials, https://doi.org/10.3390/ma18112655 .
3. 전극·펄프·내화물은 건조 전선, 수축, 내부 재분배가 평균 함수율로 사라지는 문제를 제기한다. 예를 들어 25 mm 펄프 매트의 한쪽 제트 건조에서 윗층 건조 시 아랫층 함수율은 여전히 1.5 kg/kg 초과였다. Timofeev et al. (2022), BioResources, https://doi.org/10.15376/biores.17.2.2547-2562 . Moreira et al. (2022), J. Am. Ceram. Soc., https://doi.org/10.1111/jace.18297 .
4. 2025년 공개되고 2026년 데이터 논문으로 정리된 INRAE 토마토 MRI/UNMR 자료는 원시 관측·형태 변화·관측 변환을 검증할 수 있는 새로운 후보이다. 두 면의 동일 재료·독립 제어 실험과는 다르다. https://doi.org/10.1016/j.dib.2026.112653 ; https://doi.org/10.57745/U495CX ; https://doi.org/10.57745/BXVOKG .
5. 본 조사에서 수행한 새로운 합성 수치 비교에서는 양면 평균 경계를 사용해도 총질량은 동일하고 수치 폐합은 10^-12 kg/m² 미만이지만, 함수율 프로파일 RMSE는 면별 모델보다 약 51배 컸다. 이는 수치적 반례이며 실험 정확도를 입증하지 않는다(§6 코드와 결과).
6. 동일 재료 배치의 편면, 대칭 양면, 비대칭 양면 기체 노출을 모두 포함하고, 실제 깊이별 수분 질량·독립 저울·면별 유량과 온습도·재사용 라이선스를 함께 공개한 자료: **not found**. 기존 보고서의 독립 실험 정확도 미채택을 변경하지 않는다. 프로젝트의 65/100 자체 평가 및 4/10 불확실성 항목을 이번 조사로 상향하지 않는다.

## 1. (a) 이웃 분야 관점에서 의사결정량과 가용 정보 재정의

G0는 전체 두께를 보존하는 모델을 제안했다. 이번 관점의 차이는 '미래에 어느 쪽이 더 젖어 있는가를 의사결정 시점의 관측으로 알 수 있는가'이다. 공정은 한 제품의 두 면 A/B를 따로 가열·냉각·가습·건조할 수 있는 경우를 대상으로 한다. 최초 적용 가정은 평판, 단일 재료, 옆면 교환이 작고, 수분 원천 반응이 없으며, 알려진 초기 상태이다. 서로 다른 면의 유효 물성 및 경계가 알려지지 않을 때는 이를 모수 불확실성으로 표시한다.

| 양 또는 결정 | 단위·관측 단위 | 결정 시점에 가용한 정보 |
|---|---|---|
| X(x,t)=m_water/m_dry | kg-water/kg-dry-solid; 한 제품 × 시간 × 깊이 구간 | 초기 절단층/CT/NMR 또는 분포 가정, 재료 보정 곡선 |
| M(t) | kg-water; 한 제품 또는 동일 건조 실행 | 저울의 현재 질량, 건조 고체 기준 질량 |
| X_A^ε, X_B^ε | kg/kg; 각 면에서 안쪽으로 동일한 물리적 깊이 ε의 층 평균 | 현재 표면 또는 내부 센서가 있을 때만 |
| ΔX=X_B^ε−X_A^ε | kg/kg; 부호 있는 비대칭성 | 양면 근방 관측 또는 물리 모델의 추정 |
| G_max=max |∂X/∂x| | (kg/kg)/m; 센서 해상도에 맞춘 공간 미분 | 직접 센서 해상도로 식별 가능한 범위 |
| x_peak 및 X_max | m, kg/kg; 제품의 최습점 | 예측값과 불확실성, 검증 시 깊이별 측정 |
| u_A(t),u_B(t) | T [K], RH [0–1], 풍량 [kg/s], 접촉 열유속 [W/m²] 등 | 예정 제어, 센서로 얻은 현재 상태 |
| t_stop, pass/reject | s, 판정 | 제품 규격과 최악점 예측의 신뢰 범위 |

위 표는 본 연구의 정의·입력 계약 제안이다. 목재의 국부 구배 정의와 수분 기준의 근거: Poupet et al. (2023), Wood Material Science & Engineering 18(6), 2140–2149, §2.3, https://doi.org/10.1080/17480272.2023.2269390 ; Dsouza et al. (2025), Wood Science and Technology 59, 31, https://doi.org/10.1007/s00226-025-01635-9 .

하나의 제품을 반복 스캔한 픽셀 수나 깊이 개수는 독립 시편 수가 아니다. 모델 교정/검증의 분할은 제품 ID, 재료 배치, 건조 실행 ID와 조건 단위로 한다. 동일 제품의 미래 종료 평균 함수율을 입력으로 쓰는 회귀는 실행 전 설정 후보 예측에는 허용하지 않고 사후 분류 또는 현재 측정 기반 보정에만 쓴다(본 보고서의 정보 차단 규칙). 실제 목재 ML의 한 사례는 입력에 최종 함수율을 포함하고 이를 주요 설명 변수로 보고했다: https://doi.org/10.1080/17480272.2023.2263422 (2023 온라인, Wood Material Science & Engineering, 초록 확인; 세부 학습 분할·저자 명단: not found).

### 1.1 관측 불가능한 방향성: 수학적 반례

고정 체적에서 건조 질량 밀도 ρ_d [kg-dry/m³], 단면 A [m²], 두께 L [m]를 두면

$$
M(t)=A\int_0^L \rho_d X(x,t)\,dx,\qquad \dot M=-A(j_A+j_B).
$$

j_i [kg-water/(m² s)]는 밖으로 나가는 유속이 양수이다. 재료·형상·초기 상태가 거울대칭이고 두 면의 전달 법칙이 같으면 경계 A/B를 교환한 문제의 해는 X'(x,t)=X(L−x,t)이다. 적분의 변수변환으로 M'=M이고 ΔX'=-ΔX이다. 따라서 평균 질량 시계열만으로 어느 면이 더 젖어 있는지 구별할 수 없다. 이 결론은 본 보고서에서 보존식과 대칭성으로 유도한 결과이며, 일반적인 비선형 계에서 모든 상태에 대해 같은 결과라는 주장은 아니다.

선형화한 셀 모델에서 관측 행렬 H_M=Aρ_dΔx[1,...,1], 반사 행렬 R이면 H_M R=H_M. 대칭 동역학 F가 FR=RF이면 H_M F^k v=0 (모든 k≥0)인 반대칭 모드 Rv=-v가 있다. 중앙 센서 하나도 대칭 센서라면 이 모드를 보지 못한다. 최소 하나의 중심을 벗어난 센서나 양면 독립 유출 계측을 추가한다. 단, 센서 하나 추가가 모든 모수의 식별성을 보장하지 않는다.

근거 실험: Ouertani, Stéphan, Perré, L’Hostis, Rémond (2024), Drying Technology 42(1), 168–181, 2023 온라인, https://doi.org/10.1080/07373937.2023.2279164 . 이 연구는 목재 물성 역추정에서 중심 함수율의 유용성을 보고했으나 그것은 해당 실험의 물성 역문제 결과이지 P103의 반대칭 모드 관측 가능성 증명이 아니다.

## 2. (b) 다른 산업에서 실제로 사용한 방법과 전이 판단

### 2.1 목재: 재료의 비대칭성과 경계의 비대칭성 분리

Florisson, Hansson, Couceiro, Sandberg (2022), European Journal of Wood and Wood Products 80, 1351–1365, §2.3, §3–4. https://doi.org/10.1007/s00107-022-01867-7 ; 공개 전문 https://link.springer.com/article/10.1007/s00107-022-01867-7 .

이 연구는 가문비나무 한 시편의 CT 자료를 이용해 비균일 초기 함수율·건조 밀도·나이테 방향을 설정하고, 표면 방출저항을 포함한 유한요소 모델을 대조했다. 확산 구간에 제한했고 온도구배와 건조 밀도의 엄밀한 저장항 반영이 남았다. 특히 비대칭 프로파일이 외기 A/B의 차이에서만 발생하는 것이 아니라 초기 함수율, 밀도 및 방향별 재료 물성에서도 발생할 수 있다는 점이 중요하다.

모델에서 사용한 물성의 대표 형태(원문 식 10–11을 기호 축약):

$$
D_\alpha(\rho_d,X,T)=a_\alpha\rho_d+(b_\alpha e^{c_\alpha X}+d_\alpha)e_\alpha e^{f_\alpha T},\quad \alpha\in\{r,t\},
$$

$$
s(\rho_d,X,T)=a_s\rho_d+(b_s e^{c_s X}+d_s)e_s e^{f_s T}.
$$

D는 원문 정규화식에서 m²/h, s는 m/h인 표면 방출계수, X는 무차원 건량 함수율이다. 식의 경험 상수는 단위 체계에 종속되므로 그대로 SI 입력으로 옮기지 않는다. a는 해당 계수 단위를 밀도 단위로 나눈 단위, b,d는 e와 곱해 D 또는 s 단위가 되며 cX, fT는 무차원이어야 한다. 원문 계수표 없이 임의 적합하지 않는다.

공통 엔진에 전이할 텐서 형태(본 연구 제안):

$$
\boldsymbol D_g=Q\,\mathrm{diag}(D_L,D_R,D_T)Q^{\mathsf T},\qquad
D_n=\boldsymbol n^{\mathsf T}\boldsymbol D_g\boldsymbol n.
$$

Q는 재료 좌표계를 CAD 전역 좌표로 바꾸는 무차원 회전 행렬, n은 두께 방향 단위벡터, D_n [m²/s]은 면내 구배가 무시되는 경우의 투영 확산율이다. STEP 법선만으로 섬유 방향·나이테를 알 수 없으므로 material_frame을 별도 입력한다. 한 장의 CT가 실제 초기 분포와 건조 밀도를 제공할 수 있다는 근거는 위 2022 논문이며, 위 텐서 투영은 그 관점을 본 엔진으로 옮긴 수학적 설계이다.

### 2.2 목재의 최근 다상 모델: 자유수·결합수·증기

Dsouza, Harjupatana, Miettinen, Brandstätter, Harju, Venäläinen, Möttönen, Borrega, Paajanen, Füssl, Fortino (2025), Wood Science and Technology 59, 31. https://doi.org/10.1007/s00226-025-01635-9 ; https://link.springer.com/article/10.1007/s00226-025-01635-9 .

저자들은 소나무 심재·변재의 방향별 시편을 한쪽만 노출시켜 RH를 바꾸고, CT 및 별도의 DVS 흡탈착 자료를 이용했다. 자유수 이동의 농도-압력 혼합 형태가 단순 농도 모델보다 해당 교정 자료를 잘 표현했다. 이것은 동일 데이터를 사용한 모형 선택의 근거이며 보편 독립 검증이 아니다. 논문은 세포벽 변형을 무시하고 기상대류 등도 제한 조건에서 생략한다.

다음은 해당 연구의 물리 구분을 P103 보존 계약으로 재표현한 식(원문의 모든 구성식을 복제하지 않음).

$$
\partial_t c_\ell=-\nabla\cdot g_\ell-\Gamma_{\ell v}-\Gamma_{\ell b},\quad
\partial_t c_b=-\nabla\cdot g_b+\Gamma_{\ell b}-\Gamma_{bv},
$$

$$
\partial_t c_v=-\nabla\cdot g_v+\Gamma_{\ell v}+\Gamma_{bv},\quad
g_b=-\boldsymbol D_b\nabla c_b,\quad g_v=-\boldsymbol D_v\nabla c_v,
$$

$$
g_\ell=-\rho_\ell\frac{\boldsymbol K k_r}{\mu_\ell}(\nabla p_\ell-\rho_\ell\boldsymbol g).
$$

c_\ell,c_b,c_v [kg/m³]는 제품 체적당 각 물 저장량, g [kg/(m² s)]은 유속, Γ [kg/(m³ s)]는 아래첨자 첫 상에서 둘째 상으로 전환되는 속도, K [m²]는 절대 투과율, k_r [1]은 상대 투과율, μ_\ell [Pa s]는 점도, p_\ell [Pa]는 액상 압력, 중력 g [m/s²], ρ_\ell [kg/m³]는 액상 밀도이다. 세 식 합에서 Γ는 반드시 상쇄된다. 증기·결합수의 실제 활동도 및 공극률 인자는 대상 재료에 맞는 구성식으로 구현해야 한다.

공통 엔진은 effective_diffusion 모듈과 multi_phase 모듈을 동일한 보존량·면별 인터페이스로 교체 가능하게 한다. 자유수/결합수의 상변화 이력은 평균 함수율 하나로 대체할 수 없는 경우에만 도입한다. 임계 함수율과 투과율의 모든 재료에 공통인 값: not found. 열적 비평형, 기상 압력, 화학적 탈수까지 포함하는 보편 적용범위: not found.

### 2.3 전지 전극: 수축, 불투과 집전체, 증발냉각, 전선

Kumberg, Baunach, Eser, Altvater, Scharfer, Schabel (2021), Energy Technology 9(5), 2100013, https://doi.org/10.1002/ente.202100013 . 두께 변화에 따른 전극 건조의 관측 및 전선 모델. 두꺼운 코팅에서 건조한 공극과 젖은 공극이 함께 나타나며, 기존 무내부저항 가정을 전선 이동으로 확장했다(출판사 원문 초록 확인).

Zihrul, Wolf, Kwade (2023), Energy Technology 11(4), 2200671, https://doi.org/10.1002/ente.202200671 . 수계 흑연 코팅의 아래쪽 전도 가열과 위쪽 공기·증발을 구분하고, 코팅 두께 및 온도와 바인더 분포를 관측했다. 고온에서 코팅 온도가 가열판 설정 온도에 도달하지 않는 점과 증발냉각을 함께 관찰했다(출판사 본문 검색 결과 §2.1–2.2 확인).

**전이할 것:** CAD의 face role에서 열·물질 경계의 독립 지정. 예: A는 공기(대류열·수증기 교환), B는 금속 접촉(열전달, 물질 불투과). B는 보온 단열면이 아니다. 기존 G0의 표면 증발잠열 계약을 실제 독립 공급과 연결한다.

표면 증발 지배, 기체 희석 근사, 비반응 물에 대한 공통 엔진의 단위 통일식:

$$
j_i=\beta_i[a_w(X_{s,i},T_{s,i})p_{\rm sat}(T_{s,i})-\varphi_i p_{\rm sat}(T_{\infty,i})],
$$

$$
q_{{\rm into},i}=h_i(T_{\infty,i}-T_{s,i})+h_{c,i}(T_{p,i}-T_{s,i})+q_{{\rm rad},i}-L_v j_i.
$$

β [kg/(m² s Pa)], h_i,h_c [W/(m² K)], T [K], p_sat [Pa], a_w·φ [1], q_rad [W/m²], L_v [J/kg]. 물질 밀봉 B에서 β_B=0, 접촉 열전달 h_c,B는 독립. 양면 모두 증발하면 두 면에 같은 구조를 각각 적용한다. 내부 증기 엔탈피를 명시하면 L_v j 전체를 다시 차감하지 않는 기존 G0 회계 원칙을 유지한다. 열 및 물질전달 일반 기준: ASHRAE Handbook—Fundamentals (2025), SI ch. 4, https://handbook.ashrae.org/Handbooks/F25/SI/f25_ch04/f25_ch04_si.aspx ; 온도별 물 증발 엔탈피 IAPWS IF97, https://iapws.org/technical-guidance/release/IF97-Rev . 실험적 구성 근거는 위 Zihrul et al.

수축하는 판의 경우 건조 기준 좌표 ξ∈[0,1], 실제 위치 x=L(t)ξ, 변형 속도 v_g=ξ dL/dt, 건조 고체와 함께 움직이는 속도를 v_s라 하면, 고정 면적에서 수분 질량식의 이동망 형태는

$$
\left.\partial_t(Lc)\right|_\xi +\partial_\xi\{g+c(v_s-v_g)\}=0.
$$

c [kg-water/m³], g [kg/(m² s)]는 고체 기준 상대 유속, L [m], v [m/s]. Lc의 단위 kg/m²이고 한 시각의 제품 물 질량/면적은 ∫_0^1 Lc dξ이다. 균일 수축 v_s=v_g이면 이동항의 상대속도는 사라지지만 저장량 Lc는 변한다. 이 식은 본 연구의 이동 제어체적 유도이며 전극 논문의 전선식과 동일하다고 주장하지 않는다. 수축이 면적·밀도·공극률에도 영향을 주면 별도 자코비안 및 건조 고체 보존식이 필요하다.

전극 바인더 문제의 참고 무차원수(이동 경계와 확산의 스케일로 본 연구에서 정의):

$$
Pe_b=|dL/dt|L/D_b.
$$

D_b [m²/s]는 바인더 확산율이며 **수분 유효 확산율이 아니다**. Pe_b가 큰 조건에서 바인더 재분배를 의심할 수 있지만 임계값은 입자/폴리머/고형분/경계에 의존한다. 해당 연구의 바이너리 전이 가능한 임계 Pe_b, D_b 실측 범위: not found. 물·용제·바인더의 상태 및 측정법을 혼합하지 않는다.

### 2.4 섬유와 펄프: 실물에서 비교한 한 면/두 면의 효과

Jerkovic, Psikuta, Ebrahimi, Baumann, Camenzind, Annaheim, Rossi (2025), Materials 18(11), 2655, https://doi.org/10.3390/ma18112655 ; 공개 출판사 https://www.mdpi.com/1996-1944/18/11/2655 ; 공개 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC12155929/ .

이 연구는 ISO 17617:2014 A2(소량 물방울, 자유 현수)의 건조 방법과 전체 습윤 양면, 한 면 차단, 한 면 가열 접촉을 비교했다. 인체 피부 접촉을 모사한 실험이므로 제품 전체 질량 변화에 관한 지지이고 내부 층별 함수율에 대한 직접 자료는 아니다. 건조 시간 증가가 단순 면적비로 설명되지 않고 열 공급과 신장도 영향을 주었다. 다른 방법의 초기 수분량이 달랐으므로 이를 숨기지 않는다.

Timofeev, Jetsu, Keränen (2022), BioResources 17(2), 2547–2562, https://doi.org/10.15376/biores.17.2.2547-2562 ; 공개 전문 https://bioresources.cnr.ncsu.edu/resources/drying-of-thick-foam-formed-mats-comprising-chemithermomechanical-pulp-fibers/ .

이 연구의 Fig.14는 두께 방향을 세 층으로 구획한 실제 습량/건량 측정이다. 편면 제트 건조의 건조 종료를 표면 수분으로만 결정하면 아랫층 잔류 수분을 놓칠 수 있다는 독립 제조 분야의 직접 사례이다. 다만 충돌제트·섬유 매트의 물성 및 실험 온도를 일반 공장 재료로 전이하면 안 된다.

**전이 규칙:** 열공급의 편면 차이, 차단 접촉, 표면 온도 및 깊이별 종료 기준은 직접 전이. 제트 상관식, 섬유 신장률, 건조 시간을 다른 재료로 그대로 전이하지 않는다.

### 2.5 고온 내화물과 콘크리트: 온도 구동의 내부 수분 재분배

Moreira, Dal Pont, Tengattini, Luz, Pandolfelli (2022), Journal of the American Ceramic Society 105(5), 3534–3543, https://doi.org/10.1111/jace.18297 . 급속 중성자 단층영상으로 고알루미나 내화물의 진정한 편면 건조 조건에서 건조 전선 앞쪽 수분 축적을 관측했다(초록 및 출판사 검색 결과). Cheikh Sleiman, Tengattini, Briffaut, Huet, Dal Pont (2021), Cement and Concrete Research 147, 106503, https://doi.org/10.1016/j.cemconres.2021.106503 . X-ray와 중성자의 동시 단층영상으로 수분 이동과 변형을 조사했다.

순수 확산만 사용하는 경우(상수 또는 양의 D, 균일 초기 농도, 양면 비증가 외부 농도, 내부원 없음) 초기 최대치를 초과하는 국소 수분 증가를 만드는 데 한계가 있다. 반면 온도 차가 증기압 차를 일으켜 내부의 차가운 곳으로 수분이 이동할 수 있는 모델은

$$
g_v=-\delta_p\nabla[a_w(X,T)p_{\rm sat}(T)]
=-\delta_p\{p_{\rm sat}\partial_X a_w\nabla X+\partial_T(a_wp_{\rm sat})\nabla T\}
$$

와 같이 열구배로 유속이 발생한다. δ_p [kg/(m s Pa)], ∇X [(kg/kg)/m], ∇T [K/m]. 국부 평형, 기상 압력차에 의한 대류 무시 등의 가정이다. 수학적 전개는 본 연구 유도, 열습기 모델 배경은 G0의 Künzel (1995) §2.3–3.1, https://wufi.de/en/wp-content/uploads/sites/11/Kuenzel_Diss_1994_EN.pdf .

따라서 내부 축적 관측이 있으면 경계의 물질전달계수를 무리하게 바꾸기보다 모델 형태를 바꿀 필요를 검사한다. 내화물의 고온 최초 건조에는 압력·화학적 탈수·열응력 등 추가 물리가 필요할 수 있으며 이 연구를 저온 제품의 안전 운전 한계 수치로 쓰지 않는다. 정확한 해당 시편의 보편 스위치 온도·압력 임계값: not found. 산업 고온 사례는 저온 모델의 외삽 실패를 알리는 반례이지 위험 운전 절차가 아니다.

## 3. (c) 최근 문헌에서 실제로 보고한 수치와 단위

아래 값은 각 논문 조건에서 보고된 값 또는 명시한 SI 환산이다. 범위를 합쳐 공통 기본값으로 삼지 않는다. h(시간)와 h_i(열전달계수)의 단위를 구별한다. 보고된 적합값과 별도 측정치를 분리한다.

| 항목·근거 | 수치·단위 | 조건·한계 |
|---|---|---|
| 목재 유효 확산: Florisson et al. 2022 §3.2의 문헌 재인용 | 2.52×10^-7–7.56×10^-7 m²/h = 7.0×10^-11–2.1×10^-10 m²/s | 가문비나무, 60°C, 5–20% 건량 MC, 밀도 미상; 해당 논문의 자체 실측이 아님. https://doi.org/10.1007/s00107-022-01867-7 |
| 같은 논문의 다른 실험 문헌 재인용 | 1.4×10^-6–3.0×10^-6 m²/h = 3.89×10^-10–8.33×10^-10 m²/s | 가문비나무 15% MC, 60°C, 건조 밀도 375–550 kg/m³; 원 실험 전문 이번 조사 not found. 동일 조건이 아니므로 앞 범위와 평균 금지. https://doi.org/10.1007/s00107-022-01867-7 |
| Florisson 모델이 사용한 값 | 6.4×10^-6 m²/h = 1.78×10^-9 m²/s (15% MC); 8.5×10^-6 m²/h = 2.36×10^-9 m²/s (20% MC) | 60°C, 평균 건조 밀도 349 kg/m³, 다른 소나무 자료를 포함한 모델값으로 실측 범위 아님. https://doi.org/10.1007/s00107-022-01867-7 |
| 같은 논문 온도 민감도 수치 | D=0.57×10^-5–1.7×10^-5 m²/h = 1.58×10^-9–4.72×10^-9 m²/s; s=2.3×10^-4–12×10^-4 m/h = 6.39×10^-8–3.33×10^-7 m/s | 20% MC, 온도 변화 50–80°C를 고려한 모델 민감도; s는 고체 MC 구동력 기준이며 기상 β나 h가 아님. https://doi.org/10.1007/s00107-022-01867-7 |
| CT 목재 건조 범위, Poupet et al. 2023 Table 1–2 | 47×150 mm 단면; 길이 500 mm; 초기 평균 40.4% MC, SD 9.8 %p; 최대 DBT 74–94°C, 최소 RH 3–40% | 가문비나무, 끝단 밀봉, 5개 시간표. 최대 온도와 최소 RH는 각 시간표의 극값으로 동시값이 아닐 수 있음. https://doi.org/10.1080/17480272.2023.2269390 |
| 다상 목재 실험, Dsouza et al. 2025 | RH 33%, 94%, 64%; 23°C; DVS 흡탈착 25°C | 한쪽 노출, L/R/T 방향 구별, 보정 자료; 실제 제품의 물성 범위가 아님. https://doi.org/10.1007/s00226-025-01635-9 |
| 펄프 매트, Timofeev et al. 2022 Fig.14 | 두께 25 mm, 초기 약 8 kg/kg-dry; 제트 150°C, 50 m/s; 4·6·10·14·20·26분 | 각 시간 별도 시편 1개(총 6), 3층 분리 중량법, 26분 윗층 건조·아랫층 >1.5 kg/kg. 해당 조건만. https://doi.org/10.15376/biores.17.2.2547-2562 |
| 섬유 양면, Jerkovic et al. 2025 | 1.6±0.2 g/(m² min) | 전체 습윤 시험의 건조율, 논문 초록 집계. ±의 정확한 분모/불확실성 정의 이번 열람 not found. https://doi.org/10.3390/ma18112655 |
| 섬유 편면 비가열/가열/가열신장 | 1.1±0.2 / 7.9±2.1 / 10.6±0.8 g/(m² min) | 같은 연구의 다른 시험 조건. 단면 가열은 양면 노출과 열 조건이 같지 않다. 원문 면적 기준 그대로이며 두 노출 면으로 나누지 않음. https://doi.org/10.3390/ma18112655 |
| 전극 Zihrul et al. 2023 §2.2 | 가열판 40–80°C; 초기 코팅 두께 감소 속도 0.16–2.5 µm/s | 수계 흑연 코팅; 수분 플럭스가 아니라 기하적 후퇴 속도. https://doi.org/10.1002/ente.202200671 |
| 전극 Kumberg et al. 2021 | 임계 두께·독립 실측 D·h의 재사용 가능한 수치 | not found (출판사 초록 범위). https://doi.org/10.1002/ente.202100013 |
| 전체 공통 엔진 | 재료에 무관한 D, β_A/B, h_A/B, K 및 수축 임계값 | not found; 동일한 단위라도 측정법/상태/구동력 차이를 확인해야 함. |

Florisson 논문이 인용하는 문헌의 측정치와 모델치의 차이는 '독립 추정'과 '수치 적합'을 구별해야 할 이유이다. 모델이 유효 확산계수와 표면 방출계수를 동시에 바꾸면 물리적 식별성이 낮아질 수 있다. 표에서 시간 단위를 3600으로 나눈 것은 단위 환산이며 새로운 실험치가 아니다.

## 4. 2021–2026년 통계·ML·제어 분야: 관측과 최적화의 전이

### 4.1 역추정과 실험 설계

Ouertani et al. (2024), Drying Technology 42(1), 168–181, https://doi.org/10.1080/07373937.2023.2279164 . 참나무·너도밤나무·소나무·자작나무·오리나무의 방사 방향 제재판(20/40 mm)의 X-ray 수분 프로파일을 사용해 증기 확산 및 액상 투과율을 역추정하고 기존 방식의 물성 측정값과 대조했다. 평균 건조곡선만 쓰는 것보다 깊이 정보를 쓰는 것이 더 좋은 물성 추정을 보고했다. 원문 전문 접근 403; 독립 측정과 역추정의 상세 표·오차율은 not found. 초록 이상의 수치 정확도를 주장하지 않는다.

Simo-Tagne, Stéphan, Perré, L’Hostis, Rémond (2024), Drying Technology 42(16), 2348–2361, https://doi.org/10.1080/07373937.2024.2420873 . 실제 건조기에서 얻은 건조 동역학으로 기계론 모델을 조정하고 품질·시간의 절충을 계산한 feed-forward 접근. 현장 적용상의 난점도 보고한다. 비대칭 양면 제어의 직접 검증, 정확한 비용 절감률 및 원자료: not found.

P103 제안: 입력 p=(log D,log β_A,log β_B, 흡탈착 모수, 초기 상태 등)의 역추정에서 각 센서의 관측 연산자를 먼저 기록한다.

$$
y_k=H_k[z(t_k;p)]+\epsilon_k,\quad
\hat p=\arg\min_p\sum_k (y_k-H_kz)^{\mathsf T}R_k^{-1}(y_k-H_kz)
+(p-p_0)^{\mathsf T}P_0^{-1}(p-p_0).
$$

z는 셀별 X,T 및 누적 면별 플럭스 상태, y는 센서값, H_k는 질량·공간 평균·온도 등 측정 매핑, R_k는 측정 공분산, P_0는 사전 모수 공분산. 각 quadratic term은 무차원이며 log 파라미터는 단위가 지정된 기준값에 대한 비의 로그로 저장한다. 비가우시안 노이즈나 상관이 있으면 위 식은 근사이다.

감도 S_{kj}=∂(H_kz)/∂p_j, 정보 행렬 I=SᵀR^-1S. 모수 단위가 다르면 사전 범위로 무차원화하여 singular value를 검사하고, 작은 특이값/큰 상관의 모수는 따로 독립 계측하거나 결합 모수로만 보고한다. 실험 선택은 조건별 I를 합산하여 log det(I+P_0^-1)를 최대화하는 후보를 계산할 수 있다. 위 수식은 본 연구의 표준 선형화·가우시안 역문제 설계 제안이며, 위 목재 논문이 동일한 목적함수를 사용했다고 주장하지 않는다. 대조용 모수의 근거는 위 논문의 직접 측정 접근과 Rawlings, Mayne, Diehl (2020), Model Predictive Control: Theory, Computation, and Design, 2nd paperback ed., Ch. 4 (state estimation), https://sites.chemengr.ucsb.edu/~jbraw/mpc/ .

### 4.2 상태 추정과 폐루프 제어 (OR/control)

설비가 저장한 평균 수분과 온도만으로 내부 상태를 직접 알 수 없는 경우, 시점 k의 후보 제어는 현재까지의 관측으로 상태를 갱신한 뒤 예측해야 한다.

$$
z_{k+1}=f_{\Delta t}(z_k,u_k,p)+\eta_k,\quad y_k=H(z_k)+\epsilon_k .
$$

재현 가능한 최소 경로는 고정된 보존형 PDE → 관측 잔차를 이용한 상태/모수 갱신 → 제약조건 아래 설정 후보 탐색이다. 이동 지평 추정(MHE)의 예는 최근 W개 관측의 위 가중잔차와 초기 사전 상태 비용을 최소화하되 PDE 시간 전개 및 X≥0 등의 제약을 두는 것이다. 미래 센서 로그를 현재 추정에 끼우지 않는다.

최적화는 두 공급 계통이 공유하는 히터·팬·습도 조절 한계를 포함해야 한다. 본 연구 제안:

$$
\min_{u_{A,k:k+H-1},u_{B,k:k+H-1}}\sum_{l=k}^{k+H-1}
[c_e(l)P_l\Delta t+c_{\rm time}\Delta t+c_{\rm slew}\Vert u_{l+1}-u_l\Vert^2]
$$

$$
\Pr(\max_x X(x,t_f)\le X_{\rm spec},\ \max_{x,t}T(x,t)\le T_{\rm limit}\mid\mathcal F_k)\ge 1-\alpha .
$$

P_l [W], c_e [cost/J], c_time [cost/s], c_slew는 정규화된 제어 변화에 대한 비용, H는 예측 스텝 수, α는 허용 위반 확률, F_k는 시점 k까지 실제 가용한 정보. 에너지 장부의 전기·열·팬 전력은 중복 계산하지 않는다. 확률 제약은 사전 분포와 검증된 오차모형이 있어야 평가 가능하며, 현재 프로젝트에 승인된 분포와 위험 허용값은 not found. 그 전에는 조건 박스 내 최악 결과와 미검증 경고를 보여 주고 확률 보장을 하지 않는다.

근거: Rawlings, Mayne, Diehl (2020), 2nd ed., Ch. 1–3 (MPC 및 robust MPC), Ch. 4 (state estimation), https://sites.chemengr.ucsb.edu/~jbraw/mpc/ ; 목재 실제 적용 유사성 https://doi.org/10.1080/07373937.2024.2420873 . Hryniewicki & Bartyś (2024), Acta Physica Polonica A 146, 374, https://doi.org/10.12693/APhysPolA.146.374 ; 건조기 열·습도 하위 모델과 예측 제어를 연결한 연구로 초록 확인. 위 수식은 P103에 맞춰 정의한 설계이며 구현된 제품 성능이 아니다.

**가져오지 말 것:** 배치의 최종 평균수분만을 제어하는 모델의 품질보장을 내부 최습점의 보장으로 바꾸지 않는다. 추정기의 수정량을 숨겨 질량을 만들어내지도 않는다. 관측 갱신의 물 질량 보정량 ΔM_assim [kg]은 별도 비물리적 장부로 기록하고 실제 증발량과 구별한다.

### 4.3 PINN 및 대리모델: 계산 속도 문제와 실험 증거 문제를 분리

| 최근 방법 | 보고 결과 | P103 전이 판단 |
|---|---|---|
| Batuwatta-Gamage et al. (2022), Journal of Food Engineering 111137, https://doi.org/10.1016/j.jfoodeng.2022.111137 | 수분 변화·수축을 결합한 식물 세포 PINN 대리모델 | 이동 형상과 상태 연성의 후보. 원자료, 양면 경계 실측 검증 not found |
| Barnard, Chew, Perera, Şimşek, Balquis, Barker (2024), Food and Bioproducts Processing 145, 67–77, https://doi.org/10.1016/j.fbp.2024.02.004 | 수치 참조해 대비 MAE 0.12°C, 0.0035 kg-moisture/kg-solid; 초기 학습 321분 대 수치해 82.7분; 전이학습 이후 시간비 0.28–0.027 | 반복 후보 검색에서 해 압축 가능성. 숫자는 실험 오차·우리 엔진의 속도 보장 아님. 기관 원문 초록 https://researchportal.bath.ac.uk/en/publications/accelerated-modelling-of-moisture-diffusion-controlled-drying-usi/ |
| Manavi, Fattahi, Becker (2024), International Communications in Heat and Mass Transfer 158, 107897, https://doi.org/10.1016/j.icheatmasstransfer.2024.107897 | 열/물질 Biot 수로 조건 매개화 | 조건 범위별 대리모델 입력 설계에 참고. 서로 다른 두 면을 독립 처리한 실측 성능 not found |
| Berardi, Difonzo, Icardi (2025), Computer Methods in Applied Mechanics and Engineering 435, 117628, https://doi.org/10.1016/j.cma.2024.117628 | 역 PINN의 여러 손실 항을 적응 가중; 저자 공개본 https://nottingham-repository.worktribe.com/output/42841034 | PDE·초기·경계·센서 잔차의 스케일을 따로 관리. 수분 비대칭 실제 공장 물성 정확도는 미입증 |
| Grossmann, Komorowska, Latz, Schönlieb (2024), IMA Journal of Applied Mathematics 89(1), 143–174, https://doi.org/10.1093/imamat/hxae011 | 여러 PDE에서 PINN이 FEM보다 해 생성 시간·정확도를 앞서지 못함; 일부 평가 시점은 빠름 | 저차원 보존형 솔버를 먼저 계측. PINN을 기본 솔버로 교체하지 않음 |
| Krishnapriyan, Gholami, Zhe, Kirby, Mahoney (2021), NeurIPS 34, https://papers.nips.cc/paper_files/paper/2021/hash/df438e5206f31600e6ae4af72f2725f1-Abstract.html | PDE 잔차를 soft penalty로 넣은 모델의 최적화 실패 조건 | 잔차 점수가 좋다는 것만으로 면별 폐합 및 프로파일 정확도를 승인하지 않음 |

PINN 후보의 손실 설계 예(본 연구 제안):

$$
\mathcal L=\lambda_d\Vert y-H\hat z\Vert_{R^{-1}}^2+
\lambda_m\Vert r_m/s_m\Vert^2+\lambda_T\Vert r_T/s_T\Vert^2+
\lambda_A\Vert r_A/s_A\Vert^2+\lambda_B\Vert r_B/s_B\Vert^2+
\lambda_I\Vert r_I/s_I\Vert^2 .
$$

r_m [kg/(m³ s)]은 수분보존 잔차, r_T [W/m³]는 에너지 잔차, r_A/B [kg/(m² s)]은 각각 경계 잔차(열 잔차는 별도 성분), r_I는 초기조건 잔차; s는 대응 단위 스케일, λ는 무차원 가중치. 면 A/B의 잔차를 합치기 전에 각각 계산한다. 학습용 수치해를 실험 정답으로 오인하지 않는다. 후보가 실제 공정 승인 범위를 벗어나거나 구배 검증 실패 시 보존형 원 모델로 되돌린다. 처리시간은 학습+갱신+실행+검증 비용을 분리해서 측정하며, 해당 제품에서 PINN이 저차원 FV보다 빠른 교차점은 not found.

### 4.4 식품의 새로운 2025–2026 데이터 동향

Musse et al. (2025), Food Research International 212, 116385, https://doi.org/10.1016/j.foodres.2025.116385 ; Collewet, Traore, Leca et al. (2026), Data in Brief 66, 112653, https://doi.org/10.1016/j.dib.2026.112653 .

두 품종 H1311/Terradou의 과피에서 건조 과정의 MRI 및 UNMR, 미세공극, 조직·질량·체적 변화를 관측한다. 데이터의 공간축은 큐티클로부터의 거리라는 점이 중요하다. 원시 관측을 내포한 자료로서 G0의 단순 흡착표보다 풍부하다. 다만 수분 신호의 T2는 ms 단위의 완화시간이며, 수분 질량과 동일하지 않다. 신호 세기·양성자 밀도·관측 보정의 차이를 구별한다. 'UNMR'은 한쪽에서 측정하는 센서 형태이지 편면 건조 실험이라는 뜻이 아니다.

2026년 6월호 데이터 논문의 §3–4에는 MRI의 DICOM/float 이미지와 UNMR 파일 구조가 설명된다. 깊이 관측은 100 µm 슬라이스, 200 µm 간격, 약 80개 깊이, UNMR 측정 온도 10±1°C로 보고되었다. 마지막 온도는 계측 온도이며 건조 공기 설정값이 아니다. 출처 https://pmc.ncbi.nlm.nih.gov/articles/PMC13049683/ . 자료 저장소는 2025년에 이미 공개되었다. 접근 및 한계는 다음 절에서 정리한다.

## 5. (d) 공개 검증 자산 — 원시데이터와 그림을 구분

| ID | 분야·자료·저자/연도/venue | 관측과 노출 유형 | 접근·제약·재사용 |
|---|---|---|---|
| A1 | Timofeev et al. 2022, BioResources 17(2), Fig.14, https://doi.org/10.15376/biores.17.2.2547-2562 | 실제 편면 충돌제트, 3층 수분량, 평균 건조곡선 | 출판사 공개 전문; VTT 고지 CC BY-SA 및 별도 저장소 이용문구 https://cris.vtt.fi/files/58781995/BioRes_17_2_2547_Timofeev_JK_Drying_Thick_Foam_Formed_Mats_CTMP_Fibers_19561.pdf . 그림 원시표와 시편별 독립 질량 not found. 그림을 따로 재배포하지 않음 |
| A2 | Dsouza et al. 2025, Wood Science and Technology 59:31, Fig.3, 5–7, https://doi.org/10.1007/s00226-025-01635-9 | 실제 바닥 한 면 노출, 상·옆 밀봉, CT의 결합수·자유수 깊이 분포, RH 시간 변화 | CC BY 4.0 논문·보충자료; Data Availability에는 dataset 없다고 표기, 원시 CT 다운로드 위치 not found. 교정과 비교 데이터 중복 가능 |
| A3 | Florisson et al. 2022, European Journal of Wood and Wood Products 80, 1351–1365, https://doi.org/10.1007/s00107-022-01867-7 | 목재 끝단 밀봉·외주 노출, CT 단면 시계열, 비균일 내부 수분 | 공개 본문; Data/code availability not applicable. 원시 CT not found. 넓은 양면만 노출한 제어실험 아님 |
| A4 | Poupet et al. 2023, Wood Material Science & Engineering 18(6), Fig.8, https://doi.org/10.1080/17480272.2023.2269390 | 양쪽 넓은 면을 포함한 외주 건조, 실제 전두께 CT 프로파일, 5개 건조 시간표 | CC BY 4.0 논문 https://uu.diva-portal.org/smash/get/diva2%3A1837192/FULLTEXT01.pdf . 좁은 측면 노출 가능, 방향별 경계조건·동시 저울 원시 시계열 not found |
| A5 | Jerkovic et al. 2025, Materials 18, 2655, https://doi.org/10.3390/ma18112655 | 동일 연구 내 편면/양면/편면 가열, 중량 건조율, 표 3–5·그림 | 공개 논문 https://pmc.ncbi.nlm.nih.gov/articles/PMC12155929/ . 층별 수분량 및 양면 각각의 실제 유출량 not found. 총량·열 경계 효과 검증 전용 |
| A6 | Collewet et al. 2026 Data in Brief 66, 112653 및 Musse et al. 2025 Food Research International, https://doi.org/10.1016/j.dib.2026.112653 ; https://doi.org/10.1016/j.foodres.2025.116385 | 실제 식품 건조 MRI, UNMR 깊이 관측, 수축/조직 특성. 큐티클 방향 재료 비대칭 | MRI 저장소 https://doi.org/10.57745/U495CX (공개 파일 25개, 약 1.2 GB); UNMR https://doi.org/10.57745/BXVOKG ; 조직 https://doi.org/10.57745/NHXH7M . MRI·UNMR 라이선스 Etalab Open License 2.0, CC-BY 2.0 호환 표기. 독립 양면 공기 공급 실험 및 동일 시편 면별 수분 질량 수지 not found |
| A7 | Moreira et al. 2022, J Am Ceram Soc 105(5), https://doi.org/10.1111/jace.18297 | 편면 고온 내화물 중성자 CT, 건조 전선 앞 수분 축적 | 출판사 초록·검색 결과, 원시 시계열 및 이용 조건 not found |
| A8 | Cheikh Sleiman et al. 2021, Cement and Concrete Research 147, 106503, https://doi.org/10.1016/j.cemconres.2021.106503 | 가열 시 수분과 변형의 동시 영상 | 논문 Data Availability가 원시 데이터 https://doi.ill.fr/10.5291/ILL-DATA.UGA-48 (01-pate-MT, 02-pate-MT-morning), https://doi.ill.fr/10.5291/ILL-DATA.UGA-60 (05-B2-200deg-XN)를 지목. 이번 조사에서 파일·라이선스 실제 다운로드 확인 not found; 양면 기체 건조와 구분 |

A2는 편면 경계 및 상태 이력 시험의 좋은 후보, A4는 양쪽 넓은 면이 노출된 실제 두께 프로파일의 후보이다. 다만 같은 재료·동일 시편이 아니고 완전한 두 면만의 노출이라고 단정할 수 없다. A5는 두 조건을 한 연구 안에서 비교했으나 깊이 프로파일 자료가 없다. A1과 A4를 접합하여 동일한 D를 맞추거나 A5의 평균값을 실제 프로파일로 간주하지 않는다.

A6 재현 준비 절차(본 연구 제안, 원시 파일 분석 미실행):
- MRI/UNMR 자료 DOI와 파일 버전, 파일 체크섬, 라이선스 및 데이터 사전을 기록한다. 논문 읽기 권한과 데이터 라이선스는 별도.
- Experiment A의 연속 MRI와 Experiment B의 개별 시편을 분리한다. 같은 이름의 시편이 같은 토마토 배치가 아님을 자료 논문 §3.1이 명시한다.
- Experiment B의 UNMR 깊이 raw/processed 파일 https://doi.org/10.57745/P7GERH , MRI fresh/dried 질량·체적 표 https://doi.org/10.57745/RWMOBM 및 https://doi.org/10.57745/X6AOSX , T2 깊이표 https://doi.org/10.57745/N7A9FB 를 데이터 사전으로 연결한다. 인덱스가 맞는 동일 시편만 조인한다.
- 공간 기준점은 cuticle 위치, 물리 깊이 및 변화하는 시편 두께를 함께 저장한다. NMR 신호에서 질량농도로의 절대 환산은 독립 저울·건조고체 질량·교정 필요. 절대 환산식의 해당 실험 불확실성 not found. 보정하지 않은 신호로는 신호 공간에서만 오차 평가한다.
- 홀드아웃: 품종·배치·시편 단위 분할, 시간별 스캔 내부 무작위 분할 금지. 한 품종에서 다른 품종으로 전이하는 경우 재료 변화를 포함한 스트레스 시험으로 분리.
- 실험 장치의 두 면 독립 건조 공기 제어·동기화 질량수지 여부를 확인하기 전에는 P103의 실제 비대칭 경계 검증으로 채택하지 않는다.

검색상 최종 결과: 2021–2026 최근 원시 영상 자료와 별도 편면·다중면 프로파일은 발견했다. **동일 재료의 편면과 두 면의 서로 다른 기체 공급, 절대 수분 질량 프로파일 및 독립 면별 수분수지를 모두 제공하는 공개 자료는 not found.** 이 사실은 검색 범위에 대한 보고이지 세계에 자료가 존재하지 않는다는 증명이 아니다.

## 6. (e) 실제로 실행한 재현 비교와 다음 물리 검증 계약

### 6.1 이웃 분야의 실측 숫자로 하는 간단한 반증

A1에서 26분에 top≈0(저자 표현상 건조), bottom>1.5 kg/kg이면 실제 층간 함수율 차이는 >1.5 kg/kg이다. 균일 모델이 두 층에 동일값 C를 내면 max(|C−X_top|,|C−X_bottom|)≥|X_top−X_bottom|/2 >0.75 kg/kg이다. 이는 두 점의 삼각부등식으로 도출한 하한이며 모든 층의 RMSE가 아니다. 정확한 top의 검출 한계는 not found. 따라서 실제 값의 엄밀한 부등호는 저자 서술 top=0이라는 관측 표현을 전제로 한다. 출처 Timofeev et al. (2022) Fig.14 및 결론 7, https://doi.org/10.15376/biores.17.2.2547-2562 .

A5의 집계 건조율을 사용하면 양면/비가열 편면 비는 1.6/1.1≈1.45, 가열 편면/양면 비는 7.9/1.6≈4.94, 가열신장/비가열 편면 비는 10.6/1.1≈9.64이다. 이는 집계값의 비이며 개별 시편 비의 평균 또는 통계적 CI가 아니다. 열 조건이 달라지면 면 수만으로 건조율을 설명하는 모델이 반증될 수 있음을 보여 준다. 열 접촉과 변형을 동시에 추가한 복합 비교에서 개별 효과를 보편 계수로 간주하지 않는다. 출처 Jerkovic et al. (2025) 초록 및 §3, https://doi.org/10.3390/ma18112655 . 해당 데이터에 대한 독립 질량 폐합 및 실제 프로파일 모델 오차: not found / 미실행.

### 6.2 새 합성 수치실험: 평균 경계의 질량 관측 동등성

G0의 해석해 시험을 반복하지 않고, 비대칭이 시간 중 뒤집히는 상황을 별도로 구성했다. 비교 기준은 (B) 동일한 공간 격자를 쓰지만 두 면의 평형값을 평균화하는 모델 대 (P) 양면 값을 각각 보존하는 모델이다. 두 모델 모두 보존형이므로 단순한 질량 폐합은 합격한다. 반면 비대칭 모드는 B에서 구조적으로 제거된다.

조건은 임의의 합성 설계값이며 실제 재료의 상수나 공장 온습도 기준이 아니다. L=0.02 m, D=2×10^-9 m²/s, ρ_d=500 kg/m³, X_0=0.4 kg/kg, 표면 고체 함수율 기준 전달 k=2×10^-6 m/s, 면적 1 m², 전체 7200 s. X_eq는 해당 선형화 경계의 평형 고체 함수율(공기 RH가 아님). 등온, 일정 D, 열과 변형 미포함, 양면 같은 k의 제한된 실험이다.

$$
\partial_t X=D\partial_{xx}X,\qquad j_i=\rho_d k_i(X_{s,i}-X_{{eq},i}).
$$

셀 중심에서 외기까지의 직렬 저항을 사용하면 k_eff=1/(1/k_i+Δx/(2D)) [m/s]. k_i=0이면 k_eff=0. 암시적 Euler의 동일 시점 유속으로 E_i [kg/m²]를 누적한다. 질량 장부는 M=ρ_dΔxΣ X_i [kg/m²], R=M+E_A+E_B−ρ_d L X_0 [kg/m²]. 총량 및 프로파일 지표를 별도 계산한다.

| 실행 ID | 면 A | 면 B | 용도 |
|---|---|---|---|
| one | k, X_eq=.02 | 밀봉 k=0 | 개발 범위 편면 |
| two | k, X_eq=.135 | k, X_eq=.135 | 개발 범위 대칭 양면 |
| held | k, .02→.22 | k, .25→.04 | 3600 s 후 뒤집히는 미적합 합성 홀드아웃 |
| flip | held의 B | held의 A | 거울 불변성과 방향성 시험 |

고해상도 참조는 240셀·1s, 후보는 30셀·10s, 수렴 확인은 60셀·5s. 참조해는 실험 정답도 독립 코드도 아니다. 동일 방정식·동일 알고리즘에서 경계정보의 손실과 해상도 오차를 비교하는 수치시험이다. 파라미터는 처음부터 알려진 값으로 고정했으며 피팅하지 않았다. 공개 문헌의 수치라고 주장하지 않는다. 1800/3600/5400/7200초의 4개 시각에서 fine 해를 후보 셀에 체적평균하여 비교했다.

### 실행 코드 (Python 3, numpy, scipy)

~~~python
import numpy as np
from scipy.linalg import solve_banded
L,D,k,rho,X0=0.02,2e-9,2e-6,500.,0.4
T=7200

def bc(case,t):
    if case=='one': return k,0.,.02,.0
    if case=='two': return k,k,.135,.135
    a,b=(.02,.25) if t<=3600 else (.22,.04)
    if case=='flip': a,b=b,a
    return k,k,a,b

def solve(N,dt,case,avg=False):
    dx=L/N
    x=np.full(N,X0); E=np.zeros(2); logs={}
    r=D*dt/dx**2
    for t in range(dt,T+1,dt):
        ka,kb,a,b=bc(case,t)
        if avg and ka==kb: a=b=(a+b)/2
        ga=1/(1/ka+dx/(2*D)) if ka else 0.
        gb=1/(1/kb+dx/(2*D)) if kb else 0.
        ab=np.zeros((3,N))
        ab[0,1:]=-r; ab[2,:-1]=-r; ab[1,:]=1+2*r
        ab[1,0]=1+r+dt*ga/dx
        ab[1,-1]=1+r+dt*gb/dx
        rhs=x.copy()
        rhs[0]+=dt*ga*a/dx; rhs[-1]+=dt*gb*b/dx
        x=solve_banded((1,1),ab,rhs)
        E+=rho*dt*np.array([ga*(x[0]-a),gb*(x[-1]-b)])
        if t%1800==0:
            logs[t]=(x.copy(),E.copy(),rho*dx*x.sum())
    return logs

for case in ['one','two','held','flip']:
    f=solve(240,1,case)
    for name,n,dt,avg in [
        ('separate',30,10,False),('avg',30,10,True),
        ('refine',60,5,False)]:
        s=solve(n,dt,case,avg)
        err=[]; diff=[]; mass=[]; cl=[]
        for t,(x,e,m) in s.items():
            y,_,mf=f[t]
            y=y.reshape(n,240//n).mean(axis=1)
            err.extend(x-y)
            diff.append((x[-1]-x[0])-(y[-1]-y[0]))
            mass.append(m-mf)
            cl.append(m+e.sum()-rho*L*X0)
        print(case,name,np.sqrt(np.mean(np.square(err))),
              max(abs(np.array(diff))),max(abs(np.array(mass))),
              max(abs(np.array(cl))),s[T][0][0],
              s[T][0][-1],s[T][1],s[T][2])
~~~

실행 결과(이번 일반 채팅에서 직접 Python 실행, 표시 정밀도 반올림):

| 조건 | 모델 | profile RMSE kg/kg | 최대 양끝 셀 차 오차 kg/kg | 최대 총수분량 오차 kg/m² | 최대 수치 폐합 절대값 kg/m² |
|---|---|---:|---:|---:|---:|
| one | P 30 | 0.00044335 | 0.00161233 | 0.00248082 | 2.17e-13 |
| one | B 30 | 0.00044335 | 0.00161233 | 0.00248082 | 2.17e-13 |
| two | P 30 | 0.00043329 | <1e-12 | 0.00346009 | 2.15e-13 |
| two | B 30 | 0.00043329 | <1e-12 | 0.00346009 | 2.15e-13 |
| held | P 30 | 0.00052179 | 0.00148081 | 0.00346009 | 2.13e-13 |
| held | B 30 | 0.02669075 | 0.16952116 | 0.00346009 | 2.12e-13 |
| held | P 60 | 0.00013580 | 0.00035115 | 0.00087604 | 1.10e-13 |
| flip | P 30 | 0.00052179 | 0.00148081 | 0.00346009 | 2.14e-13 |
| flip | B 30 | 0.02669075 | 0.16952116 | 0.00346009 | 2.12e-13 |

RMSE 분모: 30셀×4시각=120 또는 60셀×4시각=240 비교값이며 독립 표본 수가 아니다. 동일 공간 구간의 체적평균을 기준으로 한다. refinement가 양끝 셀의 물리적 크기를 바꾸므로 두 격자의 양끝 셀 지표를 직접 같은 센서 지표로 해석하지 않는다. 실제 실험에서는 동일 ε 위치 또는 센서 두께의 관측 연산자로 통일할 것이다.

7200s held 실행 상세:

| 해 | 첫 셀 X | 마지막 셀 X | E_A kg/m² | E_B kg/m² | M kg/m² |
|---|---:|---:|---:|---:|---:|
| 240셀 참조 | .235731 | .105771 | .428321 | .490574 | 3.081106 |
| P 30 | .240104 | .124412 | .427843 | .488862 | 3.083295 |
| B 30 | .182258 | .182258 | .458353 | .458353 | 3.083295 |
| P 60 | .237610 | .113720 | .428199 | .490140 | 3.081661 |

첫/마지막 셀 위치가 격자에 따라 다르므로 상세 표의 raw 값은 위치 참고용이며 위 오차표는 coarsened 참조를 사용했다. B의 끝 셀 차는 항상 0. P와 B의 총질량은 수치 오차 내에서 같지만 면별 유출량은 다르다. 원인은 선형 대칭 모델에서 두 면의 평균 구동이 대칭 모드에, 차이가 반대칭 모드에 작용하기 때문이다. B가 편면 시험에서는 k=0 조건을 보존하도록 명시적으로 구성했으므로 개발 케이스에서 P와 B가 일치한다. 이 설계는 편면/대칭만으로 합격했다고 비대칭까지 외삽하는 문제를 드러낸다.

이 결과는 기존 보고서에 없는 새 수치 반례이다. 등온 모형만 실행했고 열 연성, 상변화, 수축, 실제 계수 역추정, FMI 결합, 실제 엔진 및 독립 물리 실험은 실행하지 않았다. 참조해와 같은 모델이라는 한계를 명시한다. 수치 폐합 10^-12 수준을 공정 실측 정밀도와 동일시하지 않는다.

### 6.3 실제 물리 홀드아웃의 재현 계약 (미실행)

| 단계 | 훈련·검증 자료 | 독립성 규칙 |
|---|---|---|
| S0 계측 검정 | 빈 장치, 차단면 누설, 유량·습도·저울 기준, 센서 깊이와 보정 | 각 면 독립 열/물질 공급과 응축·저장량 |
| S1 초기 물성 | 동일 배치의 별도 물성 시험, 흡·탈착, 온도별 D/K/열물성 | 시험용 시편에서만 추정. A2의 DVS+CT 접근 참고 |
| S2 교정 | 편면 A 노출, 반대편 밀봉; 비가열과 열 접촉 분리 | A1 같은 층별 직접 무게 측정 또는 CT; 면별 h·β를 별도 측정 |
| S3 개발 검증 | 대칭 양면, 동일 재료의 거울 실험 | 시편 분할, 실제 열 조건과 옆면 누설 확인 |
| H1 잠금 홀드아웃 | 비대칭 양면 독립 T/RH/flow 시간표 | 고정 모수·코드·관측 변환 |
| H2 잠금 홀드아웃 | H1 양면 교환, 중간 공급 교대 | 처음부터 재료·형상·초기 조건까지 반사할지 명시 |
| H3 외삽/실패 점검 | 새 두께·재료 방향, 다른 유동 또는 큰 수축 | 별도 적용범위 판정, 보편 정확도 주장 금지 |

S2/S3/H1의 동일 재료 공개 원시 데이터가 현재 부족하므로 자체 소규모 시험 계획이다. 실제 수치 온습도 및 반복 개수는 사용 제품과 예비 실험 분산/안전 제약을 바탕으로 사전 지정할 것; 승인값 not found. 시험 구조의 근거: https://doi.org/10.15376/biores.17.2.2547-2562 ; https://doi.org/10.1007/s00226-025-01635-9 ; https://doi.org/10.3390/ma18112655 ; https://doi.org/10.1080/07373937.2023.2279164 .

측정 장부에서 실험 초기 건조 고체의 질량 m_d, 측정 시편 전체 질량 m_wet(t)가 있으면 M_scale=m_wet−m_d. 수축은 측정 또는 변형 자코비안으로 보정한다. 각 층 실측 X_l, 건조 질량 m_{d,l}이면 M_prof=Σ_l m_{d,l}X_l. 프로파일이 비파괴 신호라면 보정 후에만 이 식 적용.

$$
R_{\rm prof}=M_{\rm scale}-M_{\rm prof},\quad
R_{\rm air}=M_{\rm scale}(t)-M_{\rm scale}(0)+E_A^{obs}+E_B^{obs}+M_{\rm other}.
$$

M_other는 측정된 누설, 순 응축/배출 및 제어체적의 저장 변화를 부호에 맞춰 기록한 수분 장부 [kg]. 제품 반응이 있으면 source 항을 분리한다. E_i^obs는 해당 면 기체 경계의 건공기 유량×습공기 습도비 차의 시간 적분에 기체 수분 저장 및 배출 보정을 더한 값. 습도비 [kg-water/kg-dry-air], 유량 [kg-dry-air/s]. 계산 모델의 j_i를 넣어 독립 실험 폐합을 통과시켜서는 안 된다. 수치 장부 R_num, 실험 장부 R_air, 프로파일 적분 R_prof를 구분한다.

$$
\operatorname{RMSE}_X=\sqrt{\frac{\sum_{l,t}\omega_{lt}(H_l X^{pred}(t)-X^{obs}_{lt})^2}{\sum_{l,t}\omega_{lt}}}.
$$

H_l은 센서 공간 평균·시간 적분, ω는 사전 정한 가중치(동일 관측이면 1, 물 질량 목적이면 건조 질량 가중 등). 단위 kg/kg. profile RMSE는 시험별 산출 후 독립 시편 단위로 집계한다. E_asym=|ΔX_pred−ΔX_obs|와 E_peak=|X_max,pred−X_max,obs|, 면별 E_i 오차, 표면/내부 온도 오차[K], 실제 품질 오판율도 따로 둔다. 기준선은 평균 경계의 공간 모델, 상수 D 면별 모형, 기존 G0 모델(실제 실행 가능해지면), 제안 다상/역추정 모형을 같은 입력과 시편에서 비교한다.

**기각 조건:** 수치 보존은 필수이지만 단독 합격 불가. H1/H2에서 평균 경계보다 사전 정의한 최소 개선이 없거나, 최습점 및 방향성 오차가 제품 허용값을 벗어나거나, 독립 계측 허용범위 내에서 안정적으로 식별되지 않는 물성에 따라 추천 조건이 뒤집히면 해당 고급 모델/제어를 기각하거나 적용범위를 축소한다. 실험 장부 자체가 계측 허용값을 벗어나면 모델 기각 이전에 자료 판정 보류. 제품별 ε_X, ε_peak, ε_Δ, ε_T, 허용 오판율 및 실험 불확실성 수치: not found. 실제 사용자 승인 전에는 합성 개발용 수치 허용값만 사용한다. 기준 근거 ASME V&V 20-2009 (R2021), https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

## 7. 우리 엔진의 변경 설계와 전이하지 않을 것

| 공통 엔진 영역 | 새로 추가할 계약 | 이유·근거 |
|---|---|---|
| CAD/재료 연결 | material_frame, initial_profile, dry_density_field, shrinkage_model_id | 외부 조건이 대칭이어도 재료가 비균일할 수 있음. https://doi.org/10.1007/s00107-022-01867-7 |
| face A/B | mass_permeability, thermal_contact, gas T/RH/flow, radiation, face observation IDs를 각각 독립 등록 | 편면 차단과 가열을 구별. https://doi.org/10.3390/ma18112655 ; https://doi.org/10.1002/ente.202200671 |
| 모델 선택 | diffusion → anisotropic → multi_phase → moving_geometry/pressure 모델 전환을 검증 범위로 제한 | https://doi.org/10.1007/s00226-025-01635-9 ; https://doi.org/10.1002/ente.202100013 ; https://doi.org/10.1111/jace.18297 |
| 관측 상태 | sensor_operator_id, depth_support, calibration, covariance, available_at, batch_id, data_license | 관측치와 물리 상태의 혼동 방지. https://doi.org/10.1080/07373937.2023.2279164 ; https://doi.org/10.1016/j.dib.2026.112653 |
| 피드백 | 측정치 업데이트와 물리 진화의 분리, assimilation correction ledger, 모수 식별성 플래그 | 모수 갱신과 상태 재생을 분리. https://doi.org/10.1080/07373937.2024.2420873 ; https://sites.chemengr.ucsb.edu/~jbraw/mpc/ |
| 설정 후보 | worst-depth constraint, profile evidence grade, face-specific energy, out-of-envelope flag | 평균 합격의 오류. https://doi.org/10.15376/biores.17.2.2547-2562 |
| 속도 최적화 | 보존형 솔버 기준 비용 계측 후 ROM/PINN 선택, 미검증 입력 거부 | https://doi.org/10.1016/j.fbp.2024.02.004 ; https://doi.org/10.1093/imamat/hxae011 |
| 저장·복구 | 이전 물리 상태뿐 아니라 추정기의 공분산·관측 시점·제어 시간표·면별 적분·모수 버전·변형 좌표 보존 | 본 엔진 설계 제안; 기존 FMI 상태 API https://fmi-standard.org/docs/3.0.2/ ; 추정·제어 참고 https://sites.chemengr.ucsb.edu/~jbraw/mpc/ |

실행 순서 제안: 먼저 P103-A 면별 관측 및 방향 반전 합성 테스트를 통과시키고, P103-B 펄프/목재 공개 그래프와 계측 데이터 계약을 확보한다. P103-C 동일 재료의 소규모 실제 비대칭 홀드아웃을 실행하여 오차를 승인받는다. 이후 P103-D 다상·수축이 필요한 사용처만 확장하고, P103-E 제어·대리모델을 붙인다. 순서는 본 연구에서 정한 제안이며 기존 프로젝트의 실제 릴리스 결정이 아니다. 엔진 코드, 다른 보고서 또는 기존 프로젝트 파일을 수정하지 않았다.

## 8. 증거 상태, 검색 한계 및 판정 변경 범위

| 구분 | 내용 |
|---|---|
| 확립 및 본 보고서 수학적 유도 | 보존식, 선형 대칭 조건에서 반대칭 모드가 총량 관측에서 사라짐, 면별 열·물질 장부의 분리. 근거 및 비교 §1·§2·§6 |
| 제한된 실험으로 지지 | 펄프 편면 층별 차, 섬유의 편면/양면/가열 차, CT 목재의 비균일 수분 및 외부저항, 전극 증발냉각. https://doi.org/10.15376/biores.17.2.2547-2562 ; https://doi.org/10.3390/ma18112655 ; https://doi.org/10.1007/s00107-022-01867-7 ; https://doi.org/10.1002/ente.202200671 |
| 조건부 또는 일반 공학적 모델링 | 유효 D의 텐서·온도 의존성, 다상 Darcy-Fick, 물성 역추정. https://doi.org/10.1007/s00226-025-01635-9 ; https://doi.org/10.1080/07373937.2023.2279164 |
| 방법 간 비교가 남아 있음 | PINN과 보존형 솔버 속도·정확도, 비선형 전이·교정 범위 및 비용, 역문제의 비식별성. https://doi.org/10.1016/j.fbp.2024.02.004 ; https://doi.org/10.1093/imamat/hxae011 |
| 미검증 | 실제 P103 엔진의 양면 열습기 예측 및 실험 오차, 독립 계수 승인, 완전한 동일 재료 편면/양면 공개 원시자료, 실제 품질 기준: not found 또는 미실행 |
| 새로 수행 | 등온 고정계수 선형 FV 4조건 수치실행, 물리 반사 대칭성 분석, 공개 논문의 실측 숫자를 이용한 제한된 하한/비율 계산. §6 |

검색어는 one-sided/two-sided drying, through-thickness moisture profile, wood X-ray inverse drying, lithium-ion electrode conductive drying, food MRI/UNMR drying dataset, textile heated one-sided drying, refractory neutron tomography, drying physics informed neural networks, mechanistic model predictive control 등을 조합했다. 검색은 2021–2026년을 우선하고 기존 일반 보고서와 겹치는 표준 참고문헌은 필요한 식의 정의에만 남겼다. 2026년 데이터 논문은 날짜가 확인된 출판물이며 데이터 실제 공개는 2025년이다. 2026년 전체 문헌의 포괄성은 보장하지 않는다. 접근이 차단된 출판사(403/429/cache miss)는 검색에 노출된 해당 1차 출처의 초록 또는 기관본으로 한정했고, 목재 및 펄프 PDF의 페이지 이미지 요청은 cache miss로 실패하여 텍스트 원문에 명시된 수치와 그림 설명만 사용했다. 그림 좌표를 임의로 디지털화하지 않았다. INRAE 저장소의 라이선스와 파일 메타데이터는 확인했으나 1.2 GB 원시 MRI 및 UNMR을 내려받아 계산하지 않았다. 실측 프로파일에 대한 PDE 홀드아웃 오차 및 독립 실험 질량수지 결과는 not found/미실행. 이 한계는 제품 독립 정확도 승인 유보의 근거이다.

## 9. 최종 권고 — 이웃 분야·최근 동향 관점이 바꾸는 것

| 우리 사례에서 바꿀 것 | 지원 출처 (URL) |
|---|---|
| 평균 질량의 합격에 반대칭 모드 검사를 추가. 최소 한 개 비중앙 관측, 면별 유출량 및 방향성 오차를 별도 검사 | https://doi.org/10.1080/07373937.2023.2279164 ; 본 보고서 §1.1·§6.2 |
| CAD 면 법선 외에 재료 좌표·초기 수분·밀도장을 독립 입력 | https://doi.org/10.1007/s00107-022-01867-7 |
| 물질 불투과와 열 불투과를 별도 지정하고 실제 표면 온도·증발냉각 측정 | https://doi.org/10.3390/ma18112655 ; https://doi.org/10.1002/ente.202200671 |
| 종료 판정을 평균이 아닌 최습점·구배로 강화; 건조 전선/상전환은 실측 근거에 따라 모듈 선택 | https://doi.org/10.15376/biores.17.2.2547-2562 ; https://doi.org/10.1007/s00226-025-01635-9 ; https://doi.org/10.1111/jace.18297 |
| 공개 식품 MRI·UNMR을 관측연산자와 수축 실험 후보로 도입, 양면 독립 실험으로 승격하지 않음 | https://doi.org/10.1016/j.dib.2026.112653 ; https://doi.org/10.57745/U495CX ; https://doi.org/10.57745/BXVOKG |
| 역추정-제어-불확실성 피드백 추가, 최종 수분을 미래 정보로 쓰는 것을 금지 | https://doi.org/10.1080/07373937.2023.2279164 ; https://doi.org/10.1080/07373937.2024.2420873 ; https://sites.chemengr.ucsb.edu/~jbraw/mpc/ |
| PINN은 반복 탐색용 후보로 제한; 보존형 원 솔버와 비용·폐합·held-out 프로파일 비교 | https://doi.org/10.1016/j.fbp.2024.02.004 ; https://doi.org/10.1093/imamat/hxae011 ; https://papers.nips.cc/paper_files/paper/2021/hash/df438e5206f31600e6ae4af72f2725f1-Abstract.html |
| 독립 실험 정확도 미채택 유지: 동일 재료·비대칭 양면 실측 및 사전 허용치 확보 후 판정 | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; 완전 공개 자료 not found |
