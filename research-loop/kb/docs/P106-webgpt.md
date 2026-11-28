---
id: P106-webgpt
question_id: P106
domain: common-engine
source: webgpt
title: 재순환 건조의 시간 가변 급기 조건 시험
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — 급기 수분 두 경계에서만 후보를 판정
---
# P106 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# P106 연구 보고서 — 순환 건조 루프에서 시간변화 입구 습도의 전파, 제품 수분 피드백 및 독립 검증

- 조사일: 2026-11-28
- 연구 대상: 공정 독립 공통 물리 엔진. 수분을 포함하는 공기의 순환, 혼합, 지연, 제품의 건조를 결합하는 축약 동적 모델.
- 조사 방식: 일반 웹 검색(영문 위주), 학회·출판사·기관 원문 및 공개 데이터 저장소 조사. 딥리서치 미사용. 합성 수치 비교는 별도 실행했다.
- 판정어: **확립** = 보존법칙/정의/표준 또는 그로부터의 명시적 유도; **실험 근거** = 해당 장치·조건에서 발표된 결과; **관행/제안** = 모델링 선택 또는 이 프로젝트를 위한 판정 계약; **미확인** = 요구된 증거를 확보하지 못함(not found). 발표 논문의 모델 일치 결과와 프로젝트 독립 실험 합격은 구별한다.

## 0. 요약 및 결론

**조건부 채택 권고: 습공기의 건공기 기준 수분수지 + 유한 혼합체적 + 배관 이동 지연 또는 보존형 유한체적 + 제품의 증발/흡착 및 잠열 교환.** 정적 습도 시나리오를 단순 시간표로 바꾸는 것만으로는 루프 내부의 습도 상태, 저장 수분량, 제품에서 돌아오는 수증기의 피드백을 표현하지 못한다. 이는 아래 보존식에서 직접 도출된다. ASHRAE 산업 건조 장은 순환율에 따라 건조 공기 습도가 달라지고 공기 수분 흡수 능력을 확인해야 한다고 명시하며, 습공기 장은 건공기 기준 습도 및 혼합의 계산 근거를 제공한다. (2015 ASHRAE Handbook—HVAC Applications, Ch.30 §2, Example 1: https://handbook.ashrae.org/Handbooks/A15/SI/A15_CH30/a15_ch30_si.aspx ; 2025 ASHRAE Handbook—Fundamentals, Ch.1 §§5–6, adiabatic mixing: https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch01/F25_Ch01_si.aspx )

직접적으로 관련된 실험 근거는 다음 세 층으로 나뉜다. Pakdeekaew, Treeamnuk, Treeamnuk(2023)는 재순환 밸브를 조작한 혼합 습도비 동적 응답을 실험하고 제어기를 설계했다. Abasi, Minaei, Khoshtaghaza(2017)는 옥수수 건조에 배기 재순환과 제습을 적용하였다. Silva 등(2016)의 간헐 건조 실험과 Adrover 등(2020)의 후속 모델링은 시간 변화하는 온도·습도·유속과 제품 수분의 결합을 다룬다. 그러나 이들을 합쳐도 하나의 실험에서 미학습 외기 습도 계단·램프, 제품 질량, 공급/복귀 습도, 유량, 응축수를 모두 동기화한 공개 원자료를 대신할 수 없다. (https://doi.org/10.46604/aiti.2023.12030 ; https://doi.org/10.1007/s13197-017-2914-z ; https://doi.org/10.1016/j.jfoodeng.2016.02.013 ; https://doi.org/10.3390/foods9111577 )

**결론의 제한:** 물리 모델 구조는 채택할 수 있지만 범용 수치 계수, 정확도, 허용오차, 임의 3-D 배관까지 검증됐다고 판정할 근거는 없다. 정확히 요구한 공개 원자료는 이번 검색 범위에서 **not found**. 합성 계단·램프·사인 비교를 본문 §6에 포함하며 이는 구현 검증(verification)일 뿐 실험적 타당성 확인(validation)이 아니다.

## 1. 문제 정의, 관측 단위, 의사결정 시점 (a)

### 1.1 프로젝트 전제 및 경계

제공된 내부 브리프 02-COMMON-ENGINE-BRIEF.md(2026-11-28 작성, 2026-11-23 감사 기반)에 따르면 현행 엔진은 CAD/STEP → 영역/면 역할 → 모델 선택/결합 → 제약을 만족하는 후보 검색 → 상태 복원을 수행한다. 순환 건조는 총 유량 10 g/s 고정 조건의 직관, 원형 단일 엘보, 평면 연속 배관과 다공성 제품 결합까지 확인되어 있다. 입구 습도는 두 경계값에 대한 판정까지이며 시변 공급은 열린 항목이다. 자체평가 65/100, 불확실성·측정 피드백 4/10, 독립 실험 정확도 채택 0건이라는 내부 수치는 외부 문헌에서 확인한 것이 아니다(제공 브리프 및 질문; 외부 URL: not found). 기존 TCLab 온도 및 석고 수착 데이터는 여기서 순환 습도 루프 검증으로 승격하지 않는다.

**범위 가정(본 보고서의 선택):** 물을 제거하는 공기식 배치 건조, 정방향 유동, 단상 기체, 대기압 부근, 누설·응축·벽면 흡습은 명시적으로 없거나 별도의 저장/출입 항으로 모델링. 처음에는 고정 유량에서 습도와 열을 전파한다. 유량/압력 동역학까지 새로 검증하지 않는다. 10 g/s가 습공기 총 질량 유량인지 건공기 유량인지 프로젝트 정의가 필요하므로 실제 모델 입구에서 구분한다. 아래 합성 시험에서만 건공기 0.010 kg_da/s로 가정한다.

권고 토폴로지(분기 위치에 따라 지연/저장 항의 위치가 달라짐):

    외기/보충 공기 W_f(t), T_f(t), p_f(t)
                    |
                    v
    복귀 --------> 혼합 플레넘 --> 히터 --> 공급 덕트 --> 건조실
      ^                                                |
      |                                                | 제품 E(t), 열 교환
      |                                                v
      +------ 재순환 분기 <-- 복귀 덕트 <-- 건조실 출구
                   |
                   +--> 배기
    선택: 응축 제습기/흡착제, 누설, 가습기, 벽면 저장

ASHRAE의 재순환 건조기 사례는 공급·배기·보충 공기 사이의 수분수지를 설명한다. 위 연결도는 본 프로젝트의 설계 제안이다. 근거: https://handbook.ashrae.org/Handbooks/A15/SI/A15_CH30/a15_ch30_si.aspx

### 1.2 의사결정/관측 계약(제안)

| 구분 | 수량 및 관측 단위 | 시점·분모 |
|---|---|---|
| 외란 | 외기 습도비 W_f(t), 온도 T_f, 절대압 p | 센서 위치 및 초 단위 시간표; 미래 실측 금지 |
| 조작 | 보충/재순환 건공기 유량 F_f,F_r, 히터 전력, 제습량, 송풍량 | 제어 주기마다 실제 조작 및 명령을 분리 |
| 모델 상태 | 각 체적의 건공기 질량 M_da, 수증기 질량 M_v, 내부에너지 U, 각 덕트의 이동 상태, 제품 물질·열 상태 | 각 구획, 각 시각; kg, J |
| 출력 | 공급 W_s, 제품 접촉 공기 W_c, 복귀 W_r, 배기 W_e; 각 T,p,RH | 각 센서/포트; kg_w/kg_da, K, Pa, %RH |
| 제품 | M_p(t), M_d, X(t), T_p, 잔류 수분 | 배치/시편 단위; kg, kg_w/kg_d, K |
| 성과 | 최대 제품 온도, 종료 수분, 목표 도달시간, 제거수분, 에너지, 제약 위반 | 배치 단위; 시간 s, 질량 kg, 에너지 J |
| 검증 단위 | 독립 실행 전체(습도 입력 프로파일·초기 상태·제품 lot·장치 조건) | 한 실행의 센서 행을 독립 반복수로 세지 않음 |

결정 시각 t_k에서 이미 계측된 y(≤t_k), 센서 지연/품질, CAD 체적, 초기 함수율과 상태 추정치, 재료 계수 및 알려진 미래 명령만 사용한다. 아직 관측하지 못한 미래 외기 습도는 시나리오/예보/불확실성 범위로 다루며 미래 실제 복귀 W를 입력으로 사용하면 폐루프 예측 검증이 아니다. 제어 후보 비교에서는 동일 시작 상태와 외란 시나리오를 사용한다. 이 계약은 프로젝트 제안이며 습도 정의의 근거는 ASHRAE 2025 Ch.1 §§5–6 https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch01/F25_Ch01_si.aspx , 비교 조건과 불확실성의 근거는 ASME V&V 20-2009(R2021) https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer 이다.

목적함수는 예를 들어 에너지·건조 종료시각·위반 비용의 합을 최소화하되 X(t_end)≤X_target, max(T_p)≤T_limit를 강제한다. 목표값, 가중치, 실제 장치 허용오차는 질문에 제시되지 않아 **not found**; 임의로 정하지 않는다.

## 2. 지배 방정식과 방법 (b)

### 2.1 습공기 변수의 통일 — 확립

건공기 질량 m_da [kg_da], 기상 수분 m_v [kg_w], 습공기 질량 m_ma=m_da+m_v [kg_ma]. ASHRAE 2025 Fundamentals Ch.1 §§5–6의 Eq.(7–9), perfect gas 관계에 근거:

$$
W=\frac{m_v}{m_{da}},\qquad Y_v=\frac{m_v}{m_{da}+m_v}=\frac{W}{1+W},\qquad W=\frac{Y_v}{1-Y_v}
$$

$$
p_v\simeq\phi p_{ws}(T),\qquad W=\epsilon\frac{p_v}{p-p_v},\quad p_v=\frac{pW}{\epsilon+W},\quad \epsilon=0.621945.
$$

- W [kg_w/kg_da], Y_v [kg_w/kg_ma]; RH=100φ [%], φ는 상대습도 분율.
- p_v 수증기 분압, p 총 절대압, p_ws(T) 포화 수증기압 [Pa], T [K]. p>p_v이고 비응축 단상에서 W≤W_sat(T,p). 실제 기체에서는 포화 보정 등을 고려한다.
- 유량 F=ṁ_da=ṁ_ma/(1+W) [kg_da/s]; 체적유량 Q [m³/s]를 사용하는 경우 F=Qρ_da, ρ_da=m_da/V [kg_da/m³]. 이상기체 근사에서 ρ_da=(p−p_v)/(R_da T), R_da 건공기 기체상수 [J/(kg_da K)].
- 건공기 기준 엔탈피 h_da,basis(T,W)=h_da(T)+W h_v(T) [J/kg_da]. 기준온도 및 기준상태 일치 필요. 습공기 kg 기준 FMU 엔탈피와는 h_ma=h_da,basis/(1+W) 관계.
- 열만 가하는 히터는 수분 출입이 없다면 W가 그대로이고 RH는 온도에 따라 변한다. RH를 유량 가중 평균해 혼합하는 것은 일반적으로 보존식이 아니다.

근거: https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch01/F25_Ch01_si.aspx (Ch.1 §3, §§5–6 및 moist air processes). Modelica 매질의 X[1]은 총 습공기 질량 분율이라는 실제 구현: https://simulationresearch.lbl.gov/modelica/releases/v12.1.2/help/Buildings_Media_Air.html

제품의 건량 M_d [kg_d]가 불변이고 다른 휘발물·고체 손실이 없을 때 X=(M_p−M_d)/M_d [kg_w/kg_d], 습량 기준 x_w=(M_p−M_d)/M_p=X/(1+X), E=−dM_p/dt [kg_w/s]. 이는 질량의 정의에서 유도된다. 단순 수분비 MR=(X−X_eq)/(X_0−X_eq)는 평형점 정의에 의존하므로 시간변화 습도에서는 고정 X_eq를 사실상 가정하는 MR 모델에 주의한다. 제품 함수율과 경계 변화 근거: Adrover, Venditti, Brasiello(2020), Foods 9(11),1577, §§2–5, https://doi.org/10.3390/foods9111577

### 2.2 순간 혼합과 동적 혼합체적

두 유량이 섞이는 무저장 혼합점에서 F=F_f+F_r, 재순환율 r=F_r/F (건공기 기준, 무차원)이면

$$
W_{mix}=(1-r)W_f+rW_r,\quad h_{mix}=(1-r)h_f+rh_r.
$$

유량 가중 h는 동일 엔탈피 기준으로 사용한다. 저장이 없는 점에 대해서는 타당하지만 전체 플레넘/배관까지 무저장이라고 결론 내릴 수는 없다. 근거: ASHRAE 2015 Applications Ch.30 §2 및 2025 Fundamentals Ch.1, https://handbook.ashrae.org/Handbooks/A15/SI/A15_CH30/a15_ch30_si.aspx ; https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch01/F25_Ch01_si.aspx

일반 체적 i의 건공기·수분 보존(유입과 유출을 모두 양의 크기로 표기, 아래는 도출한 보존식):

$$
\frac{dM_{da,i}}{dt}=\sum_{in}F_j-\sum_{out}F_j,
$$
$$
\frac{d(M_{da,i}W_i)}{dt}=\sum_{in}F_j W_j-\sum_{out}F_j W_i+E_i+H_i-C_i-S_i.
$$

M_da,i [kg_da], E_i 제품 증발(음이면 흡습), H_i 외부 가습, C_i 응축 제거, S_i 벽/흡착제 수분 저장으로 향하는 순 유량 [kg_w/s]. 벽면 방출은 S_i<0. 완전혼합으로 출구 W_i를 가정한다. 보존형의 물질 상태 M_da와 M_v를 직접 적분하면 F 변화 때 W 분모 변화가 자동으로 포함된다. 정유량·고정 M_da 근사에서는

$$
M_{da,m}\dot W_m=F_f(W_f-W_m)+F_r(W_r-W_m)+H_m-C_m-S_m.
$$

무수분원, 고정 F의 혼합 시상수 τ_m=M_da,m/F=V_m/Q [s]. 전달함수 G_m(s)=1/(1+sτ_m), 단계 응답 1−exp(−t/τ_m). s [s⁻¹]는 Laplace 변수이다. 이 식은 이상 혼합수지의 해로서 독립 측정 계수가 아니다. 임의 장치 τ_m의 문헌 일반 범위: **not found**. CAD로 V를 구해도 유효 혼합체적은 tracer로 독립 확인해야 한다. 근거: LBNL/OpenModelica의 완전혼합 저장 블록과 종 보존 구조 https://build.openmodelica.org/Documentation/Buildings.Fluid.MixingVolumes.MixingVolumeMoistAir.html ; Danckwerts(1953) Chemical Engineering Science 2(1),1–13 https://doi.org/10.1016/0009-2509(53)80001-1

### 2.3 운송 지연, 혼합 분산, 재순환 전달함수

고정 단면, 정방향, 유속 u(t) [m/s], 축방향 확산·벽면 교환이 무시되는 덕트 길이 L [m]에서

$$
\partial_t W+u(t)\partial_x W=0,\qquad
\int_{t-d(t)}^{t}u(\xi)\,d\xi=L.
$$

고정 유속에서는 d=L/u=V_pipe/Q=M_da,pipe/F [s], W_out(t)=W_in(t−d). 유속은 단면 평균이며, d를 매 시점 L/u(t)로 대입하는 것은 유속이 크게 변할 때 일반적으로 잘못된 지연이다. 정지 시 입구 변화가 순간적으로 출구에 전달되지 않으며 초기 덕트 내부 프로파일도 필요하다. 지연선의 저장 수분은 상수 F,d에서 M_v,pipe(t)=F∫_{t−d}^t W_in(ξ)dξ. 차분은 입·출구 수분유속의 차이다. 지연을 단순 신호 버퍼로만 취급하여 이 저장분을 전역 장부에서 누락하지 말 것. 근거: Modelica Buildings PlugFlowTransportDelay의 1-D 수송식 및 초기화 설명 https://build.openmodelica.org/Documentation/Buildings.Fluid.FixedResistances.BaseClasses.PlugFlowTransportDelay.html ; https://simulationresearch.lbl.gov/modelica/releases/v7.0.0/help/Buildings_Fluid_FixedResistances_BaseClasses.html . 기존 라이브러리 PlugFlowPipe의 문서 주목적은 물의 온도/엔탈피 지연이며 수증기 종 지연 자동 지원의 증거가 아니다: https://build.openmodelica.org/Documentation/Buildings.Fluid.FixedResistances.BaseClasses.PlugFlowPipe.html

**권고 대안:** 유속 분포와 재혼합이 뚜렷하면 직렬 혼합체적 또는 보존형 축방향 분산 모델을 사용한다.

$$
G_N(s)=(1+s\bar\tau/N)^{-N},\quad
E_{RTD}(t)=\frac{(N/\bar\tau)^N t^{N-1}e^{-Nt/\bar\tau}}{(N-1)!}
$$

N 양의 정수(직렬 완전혼합 개수), 평균 체류시간 \barτ [s], RTD E_RTD [s⁻¹]. 이 이상 직렬 혼합의 해에서 분산 σ_t²=\barτ²/N [s²]. 비반응성 tracer 농도 증가량 c(t) [임의 일관 농도 단위], 정유량 펄스 실험에서 E_RTD(t)=c(t)/∫c dt, \barτ=∫t E_RTD dt, σ²=∫(t−\barτ)²E_RTD dt. N_eff=\barτ²/σ²는 순간 추정의 선택이며 실제 직렬 개수의 증명이 아니다. 재순환 시 전체 응답에는 반복 통과가 섞이므로 분기 전후 센서 또는 루프를 개방한 단일통과 시험을 권고한다. tracer가 벽면/제품에 흡착되지 않는다는 전제가 필요. Danckwerts의 원 논문(1953) 및 저자 재인쇄본 https://doi.org/10.1016/0009-2509(53)80001-1 ; https://doi.org/10.1016/0009-2509(96)81811-2 . 수증기 자체가 흡착/응축되는 경우 습도 펄스를 보존성 tracer로 간주하지 않는다.

또는 일정 u, 일정 ρ_da의 단면 평균 농도에서

$$
\partial_t W+u\partial_x W=D_{ax}\partial_{xx}W+S_v/\rho_{da},
$$

D_ax [m²/s] 축방향 유효분산계수, S_v [kg_w/(m³ s)] 체적 수분원(양수이면 공기로 유입). Pe=uL/D_ax 무차원. 이는 1-D 보존형 advection-diffusion으로의 확장 제안이다. 공통 엔진 대상 임의 3-D 배관, 가까운 엘보에서 적용할 D_ax 범위, 유효 혼합 N의 보편 기준값: **not found**. 직관/엘보/분기별 체적 및 RTD를 계측하고 검증하거나 고충실도 유동 해석과 비교한다. 근거: Danckwerts https://doi.org/10.1016/0009-2509(53)80001-1 ; Modelica 수송식 https://build.openmodelica.org/Documentation/Buildings.Fluid.FixedResistances.BaseClasses.PlugFlowTransportDelay.html

선형·정유량·제품 없는 한 루프에서 혼합 블록 G_m, 공급 및 복귀의 연쇄 전달함수 G_l을 두고 W_s=G_m[(1−r)W_f+rG_l W_s]로 쓰면

$$
\frac{W_s(s)}{W_f(s)}=\frac{(1-r)G_m(s)}{1-rG_m(s)G_l(s)}.
$$

G_l은 지연 exp(−sd), 추가 혼합체적 등이다. 이 식은 위 혼합 및 이동식을 결합한 유도이며, 0≤r<1 및 단위 DC 이득의 무수분원 모델에서 DC 이득은 1. 제품/응축/누설/가변 유량이 있으면 이 선형식은 국소 근사일 뿐이다. 단일 혼합체적 위상 지연 −atan(ωτ), 순수 지연 위상 −ωd [rad], ω [rad/s]. 루프 분모 때문에 r 증가의 동적 효과는 단순 한 번의 지연과 다르다. 근거(구성식): https://handbook.ashrae.org/Handbooks/A15/SI/A15_CH30/a15_ch30_si.aspx ; https://build.openmodelica.org/Documentation/Buildings.Fluid.FixedResistances.BaseClasses.PlugFlowTransportDelay.html

### 2.4 건조실, 복귀 부하 및 에너지

건조실의 간단한 제어체적, 공급과 복귀의 F가 같을 때

$$
M_{da,c}\dot W_c=F(W_s-W_c)+E-C_c-S_c,\qquad
\dot M_{w,p}=-E.
$$

E [kg_w/s]는 제품 어댑터에서 계산하여 공기로 동일량 전달한다. 준정상 건조실에서 다른 수분원/제거가 없다면 W_c−W_s=E/F. 그러나 동적일 때는 E=F(W_c−W_s)+M_da,c·dot W_c이다. 공기 수분 축적을 빼면 과도 구간에서 제품 질량 변화가 잘못 추정될 수 있다. 건조 공기의 수분수지/계측 기반 제품 함수율 추정의 근거: ASHRAE 2015 Ch.30 §2 https://handbook.ashrae.org/Handbooks/A15/SI/A15_CH30/a15_ch30_si.aspx ; Román & Hensel(2014), Computers and Electronics in Agriculture 107,97–103 https://doi.org/10.1016/j.compag.2014.05.017

기존 다공성 모델을 그대로 재사용하는 경로(고정 형상 간소화):

$$
\partial_t c_w=\nabla\cdot(D_{eff}\nabla c_w),\quad
J_w=-D_{eff}\nabla c_w\cdot n=k_m(\rho_{v,eq}-\rho_{v,air}),\quad
E=\int_A J_w\,dA,
$$
$$
p_{v,eq}=a_w(X_s,T_p)p_{ws}(T_p),\qquad
\rho_{v,eq}=p_{v,eq}/(R_vT_p),\qquad
\rho_{v,air}=p_v/(R_v T_{air}).
$$

c_w [kg_w/m³ product], D_eff [m²/s], n 바깥 법선, J_w [kg_w/(m² s)], k_m [m/s]는 여기서 기상 질량농도 차이 정의에 해당하는 전달계수, A [m²], a_w 수분활성(무차원), X_s 표면 함수율 [kg_w/kg_d], R_v 수증기 기체상수 [J/(kg_w K)]. 경계 농도차 모델은 적합성 확인이 필요한 축약식이며 고농도 증발/Stefan flow, 이동경계, 수축 및 이력 있는 등온선에서는 확장 필요. E<0 흡습 가능성을 지우지 않는다. 비등온 공기 조건에서 단일 등온 경험식이 부정확할 수 있는 근거 및 표면 물질/열전달 경계: Adrover 등(2020), §§3–5, Appendix A https://doi.org/10.3390/foods9111577 .

집중 제품 대안(제안)은 \dot X=−k_X[X−X_eq(T_p,φ)] [kg_w/(kg_d s)], k_X [s⁻¹], E=M_d k_X(X−X_eq). 내부 확산이 느리거나 표면이 비평형이면 이 하나의 k_X가 새로운 프로파일을 재현한다는 보장은 없다. 프로젝트 제품 재료별 a_w, k_m, k_X, D_eff의 독립 측정값 및 허용 범위: **not found**. 다른 제품의 적합계수를 그대로 이전하지 말 것. Adrover 등(2020) https://doi.org/10.3390/foods9111577 ; Abasi 등(2017) https://doi.org/10.1007/s13197-017-2914-z

열·수분 상호 작용(에너지 기준을 통일한 축약 도출):

$$
C_p\dot T_p=h_c A(T_{air}-T_p)+\dot Q_{other}-E\lambda(T_p),
$$

C_p [J/K] 제품 유효 열용량, h_c [W/(m² K)], λ [J/kg_w] 증발잠열, Q_other [W]. 이는 제품 내부 온도가 균일하거나 대표 노드인 경우의 근사. 분포형 열전도 모델을 유지한다면 표면 열유속 경계로 잠열을 연결한다. 기체 제어체적의 총 내부에너지 U [J]는 유입/유출 엔탈피와 열원, 교환 물질의 엔탈피를 보존:

$$
\dot U=\sum_{in}Fh_{in}-\sum_{out}Fh_{out}+\dot Q +E h_v(T_p)-C h_{l,exit}+\cdots .
$$

위 C 항은 해당 경계에서 응축수가 액상으로 배출되는 제어체적이고 응축 열이 내부 에너지 및 열교환과 일관 처리될 때의 예시이다. 제습기를 별도 체적으로 쓰면 그 장치의 에너지 보존을 따로 적용한다. 제품에서 수증기로 전달되는 물의 에너지와 기체에서 제품으로 흐르는 열을 같은 계면에서 일관되게 짝지어 잠열을 두 번 차감하지 않는다. 근거: https://handbook.ashrae.org/Handbooks/A15/SI/A15_CH30/a15_ch30_si.aspx ; https://doi.org/10.3390/foods9111577 ; https://build.openmodelica.org/Documentation/Buildings.Fluid.MixingVolumes.MixingVolumeMoistAir.html

정상·응축/흡습/누설 없는 예에서 전역 평형은

$$
E=F_f(W_e-W_f),\qquad W_e=W_f+\frac{E}{(1-r)F}.
$$

따라서 r→1에서 E가 양수로 고정된다고 가정하면 유한 정상값이 없다. 완전 폐루프에서 E가 실제로는 구동력 감소로 0에 가까워지거나 응축·제습 등이 필요하다. 높은 r가 무조건 유리하다는 주장은 채택하지 않는다. ASHRAE Ch.30 §2 Example 1의 수분수지와 재순환/건조율 절충: https://handbook.ashrae.org/Handbooks/A15/SI/A15_CH30/a15_ch30_si.aspx

### 2.5 센서 응답과 물리 지연 구분

관측모델 제안: τ_sen dot y+y=W_local+b+ε(t) (엄밀히는 ε가 출력 잡음이면 y_meas=y+ε로 분리), τ_sen [s], b [kg_w/kg_da], ε 측정오차. RH 센서 자체의 응답은 RH와 온도에 대해 교정한 후 W로 환산하는 것이 바람직하다. τ_sen을 덕트 지연 d로 잘못 적합하지 않도록 별도 챔버 step 시험으로 교정한다. 본 장치 센서 τ_sen의 수치: **not found**. 계측 위치·특성 및 장시간 습구 측정오차의 실제 문제: Román & Hensel(2014) https://doi.org/10.1016/j.compag.2014.05.017 ; 일반 불확실성 평가: JCGM 100:2008 https://www.bipm.org/en/doi/10.59161/jcgm100-2008e

### 2.6 Modelica/FMI 연결, 수치 갱신, 상태 소유권

기존 엔진의 유량·열 회로 위에 습공기 종 수지를 구축한다. Wetter, Zuo, Nouidui, Pang(2014), Journal of Building Performance Simulation 7(4),253–270, Modelica Buildings library, https://doi.org/10.1080/19401493.2013.765506 (저자·서지: https://simulationresearch.lbl.gov/modelica/publications.html ).

| 항목 | 권고 구현 | 근거와 제한 |
|---|---|---|
| 혼합·챔버 | Buildings.Fluid.MixingVolumes.MixingVolumeMoistAir, 동적 설정 확인, 물 유량 mWat_flow와 열 포트 | https://build.openmodelica.org/Documentation/Buildings.Fluid.MixingVolumes.MixingVolumeMoistAir.html ; 문서상 mWat_flow만 연결하면 그 물의 엔탈피가 에너지 방정식에 자동 반영되지 않음 |
| 매질/단위 | Buildings.Media.Air 질량분율 Y와 W를 변환; p,T,h 기준 통일 | https://simulationresearch.lbl.gov/modelica/releases/v12.1.2/help/Buildings_Media_Air.html ; 코드에 고정 비열 등 근사가 있으며 실제 물성 적용 한계를 별도 검증 |
| 배관 | 각 구획 부피를 CAD에서 추출; 종 보존 finite volume 또는 보존형 FIFO를 자체 구현/확인 | https://build.openmodelica.org/Documentation/Buildings.Fluid.FixedResistances.BaseClasses.PlugFlowTransportDelay.html ; 기존 온도 지연 블록에 습도 지연이 있다고 추정 금지 |
| 제품 | 다공성 확산+열 모델의 경계 W,T를 갱신하고 E와 열 교환을 되돌림 | https://doi.org/10.3390/foods9111577 |
| FMU | FMI 상태 기능 여부 확인, 일치된 교환시각에 상태 보관; 필요시 반복·롤백 | FMI 3.0.2(2024-11-27), §§2.2.7.4, 4.1.3, 4.2.1, https://fmi-standard.org/docs/3.0.2/ |

보존형 Euler 예: M_v,i^{k+1}=M_v,i^k+Δt(Σ F_in W_in−ΣF_out W_i+E−C−S+H)^k. M_da도 같은 유량으로 적분. 동일 계면 물질 교환 ΔtE를 양쪽에서 부호만 바꿔 적용. 정유량 단일 혼합, 상수 입력 W*=(ΣF_in W_in+E−C−S+H)/F라면 정확한 ZOH 해 W^{k+1}=W*+(W^k−W*)exp(−ΔtF/M_da). 후자는 체적별 교환 적분량이 이웃에 일치할 때만 전역 보존이 보장된다. 단순 explicit 1-D upwind 또는 혼합 셀에서 Δt F/M_da≤1은 비음수 가중치 조건(소스 강성은 별도); 정확도 조건은 더 엄격할 수 있어 단계 절반/재절반 수렴을 확인한다. 식은 §2.2 및 §2.3에서 유도. 근거: https://build.openmodelica.org/Documentation/Buildings.Fluid.MixingVolumes.MixingVolumeMoistAir.html ; https://build.openmodelica.org/Documentation/Buildings.Fluid.FixedResistances.BaseClasses.PlugFlowTransportDelay.html

상태 저장은 공기 M_da, M_v, U, 제품 내부 분포, 히터/제습기, 벽면 저장, FIFO의 순서/체적/수분, 센서 상태, 시간·이벤트·경계 프로파일의 커서, 난수 상태(사용 시), 적분기·FMU 상태를 포함한다. FMI 3.0.2는 canGetAndSetFMUState 등의 기능 플래그가 있는 경우에 상태 저장/복원 API를 제공한다. 모든 FMU가 이를 지원한다는 보장은 없다. 미지원이면 전체 결정론적 재실행 또는 재구성 능력을 검증해야 하며 동일성 미확인 상태를 성공 처리하지 않는다. 근거: https://fmi-standard.org/docs/3.0.2/ §§2.2.7.4, 2.2.11, 4.2.1 .

## 3. 수치 근거 및 이전 가능성 (c)

### 3.1 핸드북 및 실험 수치(해당 조건에 한함)

| 자료 | 보고된 수치·정의 | 조건/이전 한계 | 원문 URL |
|---|---|---|---|
| ASHRAE, 2025 Fundamentals Ch.1 서두, §3 Table 2 | 표준대기압 101.325 kPa; 포화 공기 이상기체 관계 W,h,v 오차 0.7% 미만(−50~50°C, 인용된 Kuehn 등 1998); 포화표 −60~90°C | 0.7%는 해당 물성 계산 비교이며 루프 정확도나 모든 고온 조건에 대한 보증 아님 | https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch01/F25_Ch01_si.aspx |
| ASHRAE 2015 Applications Ch.30 §2 Example 1 | 젤라틴 사례 공급 18.7, 배기 22, 보충 10 g_w/kg_da; 재순환 72.5% (건공기 기준 계산); 공급 DB 50°C, WB 30°C | 핸드북 설계 예제, 실험 범위 또는 권고 최적치 아님 | https://handbook.ashrae.org/Handbooks/A15/SI/A15_CH30/a15_ch30_si.aspx |
| Pakdeekaew, K. Treeamnuk, T. Treeamnuk(2023), Advances in Technology Innovation 8(4),278–289, §§2.1,3.1–3.4 | 밸브 명령 0~50%에서 복귀 체적유량 0.0009~0.010 m³/s, 45°에서 68.33% 재사용; 완전 개방 잠재 약 83%; 혼합 W 설정 17~20 g_w/kg_da; DHT22 RH ±2%RH(최대 ±5%RH), T 오차 <±0.5°C, 센서 범위 −40~80°C | 물 분무로 수분원을 모사한 실험 장치, 밸브/혼합 응답; 83%는 건공기 질량비 보편 한계 아님. 제품 질량 데이터 아님 | https://doi.org/10.46604/aiti.2023.12030 ; https://ojs.imeti.org/index.php/AITI/article/view/12030/1444 |
| 동일 논문 Eq.(16), Table 1 | 식별 G(s)=0.002263/(s²+0.2842s+0.01332); 극 −0.0742,−0.21 s⁻¹; unit step 모델 상승 32.5 s, 2% 정착 58.6 s; PI 모델 상승 11.1 s, 정착 42.8 s, 오버슈트 16.5% | 입력은 밸브 명령, 출력 혼합 W(g/kg_da); s 단위 s⁻¹, 계수 0.2842 [s⁻¹],0.01332 [s⁻²], 분자는 출력/입력 단위·s⁻²(명령의 숫자 스케일 고정 필요). 해당 전달함수의 응답 시간이며 실제 duct d나 외기 W의 전달계수가 아님. 실장치 첫 단계와 후속 단계의 시간도 다름 | https://ojs.imeti.org/index.php/AITI/article/view/12030/1444 |
| Huang, Lihan(1994), University of Tennessee, 학위논문 | 재순환 70%로 시작, 제품 질량이 초기의 70%일 때 W 설정 0.025 kg_w/kg_da, 약 5 min 안정, 습도비 유지 ±0.001 kg_w/kg_da | 과일 배치 제어, 저장소 초록 수준 확인; 시간은 제어계 전체이며 순수 이류 시간 아님. 재순환율 분모 세부 및 원시 데이터 not found | https://trace.tennessee.edu/entities/publication/e6ab8db3-0f00-4838-9116-0630996146e9 ; https://trace.tennessee.edu/handle/20.500.14382/32876 |
| Abasi, Minaei, Khoshtaghaza(2017), Journal of Food Science and Technology 54(13),4397–4404 | 50,60,70°C; 공기 1,1.4,1.8 kg/min; 배기 60% 재순환; 제습 없는 D_eff 3.4726~7.3435×10⁻¹¹ m²/s, 제습 있는 D_eff 3.982~8.188×10⁻¹¹ m²/s; 활성화에너지 평균 14.2931~17.6770 kJ/mol | 옥수수 박층, 제습 wheel, 적합된 유효 확산계수; 독립 물성으로 이전 불가. 질량 유량의 건량/습량 세부는 not found | https://doi.org/10.1007/s13197-017-2914-z ; https://pmc.ncbi.nlm.nih.gov/articles/PMC5686020/ ; https://pubmed.ncbi.nlm.nih.gov/29184246/ |
| Silva, Costa, Figueiredo, J. Nunes, C. Nunes, Ribeiro, Pereira(2016), Journal of Food Engineering | Rocha 통배 수축 고려 유효 D: 40°C에서 6.0×10⁻¹¹~2.5×10⁻⁹ m²/s, 50°C에서 1.9×10⁻¹⁰~2.4×10⁻⁹ m²/s | 시변 함수율, 수축을 고려한 건조 적합치. 옥수수/석고/전자재료에 이전 불가 | https://doi.org/10.1016/j.jfoodeng.2016.02.013 |
| Adrover, Venditti, Brasiello(2020), Foods 9(11),1577, §2,§5 | 10 h 건조 40/50°C, RH 15%, 1.28/2.66 m/s; 7 h 고온 휴지 RH 80%, 유속 <0.2 m/s; 7 h 17°C 휴지 RH 80%; 전환 약 30 min; 모델 smooth step δ=0.1 h | 공개 논문이 Silva 실험을 분석. T·RH·u가 동시 변화하고 복귀가 관측되지 않으므로 순수 습도 전파를 분리 검증 못 함 | https://doi.org/10.3390/foods9111577 ; https://www.mdpi.com/2304-8158/9/11/1577 |
| Román, Hensel(2014), Computers and Electronics in Agriculture 107,97–103 | 최종 함수율 계산 오차 <0.03 dry basis(일부 달성); 3–8 kg fresh product, 대기 또는 30–40°C 가열 공기, 약 0.2 m/s, 주로 5/10/20 s 기록; 9 batches, 97 runs | 함수율 추정 실험, 해당 설비에서 장시간 습구 측정이 중요한 오차 원인. 모든 run이 0.03 이내라는 의미 아님 | https://doi.org/10.1016/j.compag.2014.05.017 ; https://www.sciencedirect.com/science/article/pii/S0168169914001598 |
| Choi, Lee, Park, Lee, Kim(2021), Energy 235,121391 | 폐루프 히트펌프 건조기 finite volume 동적 모델 실험 비교 오차 <6.1% (저자 보고); 건조실 ANN | 전체 히트펌프 시스템의 저자 보고 오차. 이 수치를 복귀 습도 위상/수분수지 허용차로 이전 불가. 세부 오차의 변수·분모는 접근한 초록에서 not found | https://doi.org/10.1016/j.energy.2021.121391 ; https://pure.korea.ac.kr/en/publications/effects-of-compressor-frequency-and-heat-exchanger-geometry-on-dy/ |

### 3.2 계수 식별/검증 설계

위 수치를 평균해 범용 파라미터를 만들지 않는다. 필요한 것은 (i) 각 CAD 체적 V [m³], (ii) 독립 F [kg_da/s], (iii) RTD 평균·분산, (iv) 센서 지연, (v) 제품 수착 곡선 a_w와 유효 확산 및 표면 계수, (vi) 실제 배기/제습/벽 저장이다. 실험 설계 제안:

| 계수 | 독립 측정 | 프로젝트 범위 |
|---|---|---|
| V_eff [m³] 또는 M_da [kg_da] | CAD 체적 및 tracer τ에서 Fτ로 역산; 유효체적 비교 | not found |
| d [s], RTD σ² [s²], D_ax [m²/s] | 빈 덕트/구획의 tracer 또는 벽 흡습이 없는 보정 습도 펄스, 복수 유량 | not found |
| r [kg_da/kg_da] | 공급·복귀·보충 유량을 각 위치의 T,p,W와 함께 계측; 밸브 개도율과 구별 | 프로젝트 실제 범위 not found |
| D_eff [m²/s], k_m [m/s], a_w [-], k_X [s⁻¹] | 재료별 흡착/탈착 곡선, 두께·유속·온도 독립 변화 시험; 훈련 자료로만 추정 | 프로젝트 실제 값 not found |
| 센서 τ_sen [s], bias [kg_w/kg_da] | 독립 습도 step 및 기준계 비교; 동시각 온도/압력 | not found |
| 제습 제거 C [kg_w/s] 및 벽 저장 S [kg_w/s] | 응축수 질량계, 벽 흡·방습 blank test, 누설 추적 | not found |

방법 근거: Danckwerts https://doi.org/10.1016/0009-2509(53)80001-1 ; Adrover 등 https://doi.org/10.3390/foods9111577 ; ASHRAE https://handbook.ashrae.org/Handbooks/A15/SI/A15_CH30/a15_ch30_si.aspx ; JCGM https://www.bipm.org/en/doi/10.59161/jcgm100-2008e

### 3.3 유효성 한계와 논쟁/미확인 지점

- **확립:** 수분 보존, 혼합 가중치, 이류 지연, 에너지 보존. 다만 이상 완전혼합/plug flow는 실제 모든 장치에 적용되는 사실이 아니라 경계가 있는 모델이다. 실제 RTD가 둘 다와 다를 수 있다는 원 연구: Danckwerts(1953) https://doi.org/10.1016/0009-2509(53)80001-1 .
- **관행/조건부:** 고정 체적 혼합과 CSTR 직렬은 저차 모델 후보. 임의 형상에 대한 최적 N 및 허용 Pe, 3-D 엘보 영향 범위 not found. 가까운 엘보·박리·역류·유량 정지·유로 전환 시 적합하지 않을 수 있다는 것은 가정 위반에 대한 판정이지 특정 계수의 실험 주장 아님. https://build.openmodelica.org/Documentation/Buildings.Fluid.FixedResistances.BaseClasses.PlugFlowTransportDelay.html
- **조건부:** 단상 모델이 포화선을 넘는다면 단순 RH clipping으로 물을 없애지 말고 응축/액상 수지 추가 또는 범위 밖으로 판정한다. ASHRAE 2025 Ch.1 §§3,5–6 https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch01/F25_Ch01_si.aspx
- **미확인:** 다공성 모든 제품에 동일 D_eff/k_X 적용, 하나의 r에서 모든 시변 조건을 보장, 제습기 응축 및 재료 수축 무시의 정확도는 not found. Adrover 등의 비등온 연구가 등온 근사의 한계를 보여주지만 보편 성능 보장은 아니다. https://doi.org/10.3390/foods9111577
- **상충이라기보다 모델 범위 차이:** Cao, Zhang, Li, Shao, Zhang(2021), Applied Thermal Engineering 199,117545는 동적 직물+준정상 히트펌프 모델로 건조시간 오차 3분 이내, 전력량 오차 −2.3%를 보고했다. 반면 Choi 등(2021)은 완전 과도 해석을 구축했다. 전자는 종료 성능을 맞췄다는 근거이지 습도 과도 위상까지 준정상이 충분하다는 증거가 아니며 후자 역시 우리 장치의 정량 정확도를 증명하지 않는다. https://doi.org/10.1016/j.applthermaleng.2021.117545 ; https://doi.org/10.1016/j.energy.2021.121391
- **쟁점:** 언제 준정상 근사가 충분한가는 관측 주파수, 혼합/이류/제품의 시간 스케일과 허용오차에 달려 있다. 모델의 무차원 ωτ 및 ωd를 계산하고 held-out 실험으로 비교한다. 보편적인 임계값은 not found. 근거는 위 §2.3의 전달함수 및 ASME 검증 범위 원칙: https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer

## 4. 공개 실험 자료와 접근 조건 (d)

### 4.1 검색 범위 및 합격 기준

검색어 묶음: recirculating dryer transient humidity inlet outlet weight; humidity step ramp drying product mass return-air; drying dataset humidity weight Mendeley Zenodo; humidity control air circulation; intermittent drying pears; heat pump dryer transient; adsorption packed-bed inlet outlet humidity. ASHRAE, 저널 원문, 대학 저장소, Mendeley, Zenodo 관련 색인을 확인했다. 완전한 데이터의 채택 조건: (1) 의도된 외기/보충 공기 W 계단 및 별도 램프, (2) 실제 측정된 W_f와 W_s/W_r 또는 동시 T/RH/p, (3) 시간 일치 제품 질량과 건량, (4) 건공기 유량 및 배기/응축/가습, (5) 초기 상태·재료·형상·센서 사양 및 시간축, (6) 다운로드 가능한 수치 파일과 재사용 조건, (7) 학습에 쓰지 않은 실행. 모든 항을 충족하는 자료는 **not found**. 아래는 검증 구성요소별 후보이다. 접근 가능한 논문 그래프와 공개 원시 데이터는 다르게 표시했다. 저장소 바이너리의 개별 행을 다운로드·검사하지 않았으므로 실제 파일의 결측/동기화는 미확인이다.

| 자료·서지 | 실제 포함/접근·사용 조건 | 결손 및 적합 판정 |
|---|---|---|
| Pakdeekaew, Treeamnuk, Treeamnuk(2023), Advances in Technology Innovation 8(4),278–289, Fig.1,9–15, Table 1–2. https://ojs.imeti.org/index.php/AITI/article/view/12030 ; https://ojs.imeti.org/index.php/AITI/article/view/12030/1444 | 출판사 PDF 본문 열람, CC BY-NC 4.0; 밸브 개도→혼합 습도비 및 설정점 응답 도표. 수치 식별식·응답 시간 제공 | 분무수로 건조실 부하 모사; 제품 질량 없음. 외기 W step/ramp와 별개. 원시 동기화 CSV not found. AITI 도표의 비상업 라이선스 준수 필요. 혼합 제어 응답 부분 검증에만 적합 |
| Huang(1994), University of Tennessee 학위논문. https://trace.tennessee.edu/handle/20.500.14382/32876 ; https://trace.tennessee.edu/entities/publication/e6ab8db3-0f00-4838-9116-0630996146e9 | 저장소 색인 초록에서 재순환 제어, 제품 질량에 따른 설정점, 건습구 관측 확인 | 원문 다운로드, 데이터 파일, 라이선스, 복귀 센서 독립 원시열 not found; 검색 결과에서만 확인, 직접 열기 실패. 실제 루프의 동특성 동기 부여 자료 |
| Silva 등(2016) Journal of Food Engineering. https://doi.org/10.1016/j.jfoodeng.2016.02.013 ; https://www.sciencedirect.com/science/article/pii/S0260877416300450 | 출판사 초록/절 일부; 기관 접근/구매 표시. 간헐 건조 제품 수분 곡선 | 원시 파일, 별도 RH 램프, 순환율 및 W_r not found. 원 논문 직접 열기는 차단됨 |
| Adrover, Venditti, Brasiello(2020) Foods 9(11),1577. https://www.mdpi.com/2304-8158/9/11/1577 | 공개 전문(CC BY), Fig.1–2 및 후속 비교 도표, 계단형/매끄러운 전환 및 제품 X/X₀ 곡선 | T,u,RH 동시 변경, 원자료는 Silva 등에서 유래. 독립 원시 질량·복귀 공기 열 not found. 그래프 디지타이징 시 원시 데이터라고 하지 않음 |
| Abasi, Minaei, Khoshtaghaza(2017) J Food Sci Technol. https://pmc.ncbi.nlm.nih.gov/articles/PMC5686020/ ; https://pubmed.ncbi.nlm.nih.gov/29184246/ | 공개 색인 전문/초록, 60% 재순환 옥수수 건조, D_eff·재생 에너지; 보충물은 authorized users 문구 | 직접 PMC 열기는 CAPTCHA. RH 외란 step/ramp 동기화 raw 및 재사용 라이선스 세부 not found. 제품 모델·제습 효과 근거 |
| Yeboah & Darkwa(2021), Data in Brief 34,106736. https://doi.org/10.1016/j.dib.2021.106736 ; https://data.mendeley.com/datasets/xzss43z4fw/3 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7815469/ | 데이터 논문 CC BY 4.0; silica gel 3.35–4.75 mm, 4 packed-bed 형상에 각 2 run, Excel 입·출구 T/RH/유속, 압력, 내부 온도 및 재료 물성 설명 | 흡착이며 재순환 제품 건조가 아님; 독립 실시간 흡착 질량, 명령 step+ramp not found. 저장소 파일 라이선스 자체와 개별 행 확인 필요. 제습기 블록 검증 후보 |
| García Muñoz, Romero, Amortegui(2025), Mendeley Data v1. https://data.mendeley.com/datasets/85566m8bpn/1 | 공개 데이터 설명: 태양 건조실 3축 위치별 T/RH, mango 유·무부하, 제품 질량 감소 및 건조 곡선 | 개별 파일 동기화 확인 및 라이선스 세부 not found; 재순환·제어 step/ramp 아님. 구획 분할/제품 반응 부분 검증 후보 |
| Rulazi, Marwa, Kichonge, Kivevele(2023), Mendeley Data v1. https://data.mendeley.com/datasets/cgjpm86mwg/1 ; 관련 논문 https://doi.org/10.1021/acsomega.3c07314 | CC BY 4.0 데이터 저장소 설명과 열저장 유무/노천 대조; 당근·파인애플 질량 감소, T/RH, 건조시간, 일사 | 외기 습도 명령 step/ramp 및 복귀 센서 not found. 자연 외란 제품 모델 부분 시험 |
| Alanis, Bretado, López-Vidaña, Ortiz, Rios(2026), Zenodo 색인. https://datasetcatalog.nlm.nih.gov/dataset?q=0003338823 ; https://doi.org/10.5281/zenodo.22987157 | NLM 카탈로그가 CC BY 4.0, 44 series, 4574 records, 5 min 간격, tray 질량과 4 지점 T/RH, 외기 T/RH를 설명. 실제 DOI 페이지 직접 열기 실패 | 색인만 확인, 다운로드·수치 검증 not found. 시간은 elapsed_min 사용 권고(서버 시각 약 15% 늘어남); 5분 해상도는 수십 초 응답 분석에 부적합. 복귀 및 의도된 step/ramp not found |
| Román & Hensel(2014) Computers and Electronics in Agriculture 107,97–103. https://doi.org/10.1016/j.compag.2014.05.017 | 출판사 초록 및 일부 본문 검색 색인; 입출구 습구/건구, 유량과 제품 수분 추정 비교 | 원문 직접 열기 403, 데이터/라이선스 not found. 실제 실험 계획 참고 |
| Choi 등(2021) Energy 235,121391. https://doi.org/10.1016/j.energy.2021.121391 | 기관 서지 및 출판사 초록·부분 본문 색인; 동적 폐루프 모델 | 전문 직접 접근 429, 요청한 프로파일·원시 파일·접근 라이선스 not found. 모델 구조 근거 |

보완 자료(수치 표는 있으나 직접 실험 요구 불충족): An improved batch fluidized drying experimental design based on digital sensors and a minicomputer, Engineering Reports(2021), https://doi.org/10.1002/eng2.12366 . 검색 색인상 3 s 기록, 표에는 2 min 간격 추출값; 질량이 습도·유량에서 산출된 것인지 독립 계량인지 파일 수준 검증 못 했다. 저자명·다운로드 원자료·복귀 시험: not found(직접 열기 403). 본 보고서는 불완전한 서지이므로 이 논문으로 정량 채택하지 않는다.

### 4.2 공개 자료 활용 순서

A. Pakdeekaew의 식별 전달함수 step 결과는 밸브/습도 제어의 비교용, 실험 데이터와 모델 unit step 도표를 구별해 기록. B. Rocha 배의 continuous 실험으로 제품 모델 계수를 적합하고 intermittent 실험을 동결 비교하는 부분 검증이 가능할 수 있으나 원자료가 없으면 도표 오차를 명시한다. C. Mendeley/Zenodo 후보는 라이선스 확인 및 파일 검사 후 자연 외란 하 제품/공기 국소 관측 검증에 활용. D. Yeboah 자료는 별도 제습 블록의 후보. E. 독립 재순환 실험을 다음 절대로 별도 수행한다. 근거는 각 자료의 원문 URL(상기 표)이며 자료 조합으로 시스템 정확도 합격을 선언하지 않는다.

## 5. 실험적 비교의 사전등록 설계 (e)

### 5.1 기준 모델 및 비교 팔(제안)

- B0: 현행 기능의 정적 경계값 시나리오를 시간표로 바꾼 준정상 모델. 혼합은 질량 가중, 공기 저장과 덕트 이동시간 없음. 제품 물리/수착 계수, 열 모형, 외란과 제어는 동일.
- B1(절제 비교): B0 + 실제 혼합체적, 덕트 지연 0.
- B2(후보): B1 + 덕트 종 이동, 공기 저장 장부, 복귀 수분 피드백; 필요한 경우 축방향 분산 또는 직렬 혼합.
- B3(필요 시): B2 + 벽 수분, 제습기/응축, 센서 상태. blank 시험 및 독립 자료가 이를 뒷받침할 때 추가.

정상 상태만 맞추는 모델과 위상까지 맞추는 모델을 구분하는 비교 팔은 본 보고서의 설계이며 출발 근거는 ASHRAE 건조 수지, Danckwerts RTD, Modelica 혼합/운송 모델이다: https://handbook.ashrae.org/Handbooks/A15/SI/A15_CH30/a15_ch30_si.aspx ; https://doi.org/10.1016/0009-2509(53)80001-1 ; https://build.openmodelica.org/Documentation/Buildings.Fluid.MixingVolumes.MixingVolumeMoistAir.html ; https://build.openmodelica.org/Documentation/Buildings.Fluid.FixedResistances.BaseClasses.PlugFlowTransportDelay.html

### 5.2 최소 실험 매트릭스와 데이터 계약(제안)

| 단계 | 외란 및 장치 | 결과 사용 |
|---|---|---|
| T0 빈 루프 | 건공기 유량 고정, 온도 고정, 제품 제거; 계단 상승/하강, tracer, 여러 r; 별도 센서 step | V_eff,d,RTD,τ_sen 식별. 누설·벽 흡습 확인 |
| T1 제품 부하 | 동일 제품 재료/기하, 고정 온도와 유량; 복귀·공급 동시 관측, 가습 step | 제품 경계 계수 및 독립 물성 확인, 훈련 |
| H1 홀드아웃 | 미학습 속도의 W_f ramp 상승/하강과 dwell, 초기 함수율·조건 기록 | 동결된 모든 팔 예측 비교 |
| H2 홀드아웃 | 다른 순서의 계단 또는 사인/다중주파수, 독립 배치 | 위상·진폭·피드백 검증 |
| H3 범위 확장 | 고/저 r, 유량 변경, 비등온, 필요시 응축 | 별도 계층, 기존 모델 적용 범위 외로 표시 |

실제 실험의 step 크기, ramp 기울기 [kg_w/(kg_da s)], 시간 길이, 최소 반복수, r, 온도는 현장 안전/센서 신호대잡음/제품 손상 한계에서 사전 결정. 프로젝트 확정값 not found. 센서 기록 간격 Δt_s는 가장 짧은 관심 지연/시상수와 장비 응답에 맞춰 실험 설계(제안: 적어도 관심 시상수에 여러 샘플, 다운샘플링 민감도 확인). 제품 부하와 외기 습도 외에 T/유량까지 동시에 바꾼 시험만으로는 계수 식별이 약해지므로 별도 입력을 설계한다. 독립 실험 배치별 시간·조건 고정과 오차 평가의 원칙은 ASME V&V 20-2009(R2021) https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer , 센서/수분 계측 실험 참고 https://doi.org/10.1016/j.compag.2014.05.017 .

저장할 필드: run_id, timestamp_elapsed_s, timestamp_utc, clock_offset_s, profile_id, phase, F_f,F_r,F_s,F_e(kg_da/s), 각 포트 T_K,RH_pct,p_Pa,W_kgkg, source command, flow command, M_product_kg, M_dry_kg, M_condensate_kg, humidifier_water_kg, wall blank, T_product_K, heater_W, sensor_id/serial/calibration/version, sample_quality_flag. CAD hash, solver/FMU versions, 설정·초기 상태 hash, 학습/홀드아웃 manifest, 계수 출처 및 신뢰도, 코드 버전을 보관. 관측 결측 시 추정치를 원시값으로 대체하지 않는다.

### 5.3 성능 척도와 단위

모델 출력 y_i, 동일 관측 위치·시각의 측정값 z_i, N 유효 측정점(결측 마스크 동일). RMSE_W = sqrt[Σ(y_i−z_i)²/N] [kg_w/kg_da 또는 g_w/kg_da, ×1000], bias_W=Σ(y_i−z_i)/N. M_p는 RMSE [kg] 및 종료 오차 ΔM [kg]; X는 kg_w/kg_d. 프로파일별 집계 후 반복 배치간 불확실성을 보고한다(같은 배치의 시점 수가 독립 n은 아님). 이 지표는 본 연구의 명시적 정의. 비교 정확도 원칙: ASME https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer

**위상**(주기 입력에서 동일 구간의 평균 제거): 입력·출력 복소 계수 U_ω=Σ(u_i−ū)exp(−jωt_i), Y_ω=Σ(y_i−ȳ)exp(−jωt_i), G=Y_ω/U_ω. 진폭비 |G|, 위상 arg G [rad], time lag ℓ=−unwrap(arg G)/ω [s]. 주파수 ω [rad/s], 복소단위 j. 주기 정상 구간·정수 주기·비영 입력 진폭에서 계산. 위상 wrapping의 정수 주기 모호성은 물리 지연 및 여러 주파수로 해소. 입력과 출력이 비선형 또는 건조 추세가 크면 추세/동작점 분리 후 해석, 전역 LTI 성립 주장 금지. step/ramp는 실제 입력의 50% 교차와 출력의 자체 전후 안정치 50% 교차 차이, 10–90% 상승시간 및 오버슈트를 별도로 보고한다. 정착하지 않거나 부호가 바뀌면 t50을 강제로 정의하지 않는다. 지연·위상의 수식 근거는 §2.2–2.3에서 유도, 단계 응답의 직접 비교 예는 Pakdeekaew 등 https://doi.org/10.46604/aiti.2023.12030 .

**수분 장부 closure**: 전체 루프+제품+벽을 검사 체적으로 잡고 수증기 저장 A(t)=Σ M_da,i W_i+Σ_duct M_v,duct, 제품 M_w,p(t), 벽/흡착제 B(t), 내부 액상 L(t). 외부 가습 H, 외부 배수 C_out, 외부 유출/유입에 대해

$$
R(t)=[A+M_{w,p}+B+L]_t-[A+M_{w,p}+B+L]_0
-\int_0^t \left(\sum F_{in}W_{in}-\sum F_{out}W_{out}+H-C_{out}\right)d\xi .
$$

R [kg_w], 이상적 보존에서는 0. 내부의 증발 E, 순환 유량, 응축→액상 및 벽 흡·방습은 외부 장부에 반복 계상하지 않는다. C_out는 경계 밖 배출일 때만 뺀다. 누설도 외부 항으로 포함. 제습기가 경계 밖이면 해당 위치의 입출구 flux 또는 제거량을 한 번만 반영. 정상 한정식이 아니라 전 기간 누적값.

정규화 제안: e_cl=100|R(t_end)|/M_ref [%]; M_ref=측정 제품 순수분 제거량의 절댓값(양수 충분히 큰 경우), 또는 독립 무부하 시험에는 ∫Σ F_in W_in dt 등 사전에 고정한 양의 외부 총 수분 유입량 [kg_w]. 값이 작아 분모가 불안정하면 절대 g만 보고, 임의 작은 상수로 분모 조작 금지. 누적 끝값 뿐 아니라 max|R(t)| [kg] 및 시간창별 부호를 기록한다. 실제 독립 질량 검증은 측정 제품 질량, 계측 유량·W, 저장량 및 응축수로 수행. 계산한 E를 다시 같은 식에 대입해 0이 나오는 것은 수치 보존 검증일 뿐 실제 정확도는 아니다. 근거: ASHRAE Ch.30 §2 https://handbook.ashrae.org/Handbooks/A15/SI/A15_CH30/a15_ch30_si.aspx ; Román & Hensel https://doi.org/10.1016/j.compag.2014.05.017

### 5.4 불확실성, 합격 및 반증 조건

표준 근거: JCGM 100:2008(GUM), https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; JCGM 101:2008 Monte Carlo supplement, https://doi.org/10.59161/JCGM101-2008 ; ASME V&V 20-2009(R2021), https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer . ASME의 공개 설명은 특정 validation point와 변수의 데이터 비교 및 불확실성 평가에 한정되며 외삽의 보증이 아니다(표준 전문 유료, 여기서는 공개 범위 사용).

계측 전파 예: W=g(T,φ,p), 표준 불확실성 u_W²≈J Σ Jᵀ, J=[∂W/∂T,∂W/∂φ,∂W/∂p], Σ는 측정 공분산. 예를 들어 ∂W/∂φ=ε p p_ws/(p−φ p_ws)². 제품 수분 제거량·유량·습도·공기 저장량 및 시간 동기화 오차까지 R 불확실성에 전파. 교정 bias와 시간상관은 독립 잡음처럼 샘플수로 줄이지 않는다. 비교오차 E_cmp=S−D (S simulation, D data, 같은 단위); 독립 가정하 u_val²=u_num²+u_input²+u_data² (공분산 있으면 추가). 이 항은 모델 구조 오차가 0이라는 가정이 아니다. 반복실험에서 비선형·상관관계는 Monte Carlo 등으로 평가. 실제 u 값은 not found.

사전 판정 계약(제안, 숫자 미확정):

1. 수치 검증: 물질수지 수치 잔차 기준, 시간/공간 refinement 변화 허용치와 상태 저장·복원 동일성 기준을 동결한다. 수치 보존 실패 또는 지연 시작 전 출력이 물리적 원인 없이 반응하면 탈락.
2. 실험 적합: 사용 목적에 따라 W RMSE/최대오차, 위상 lag 오차, 제품 X 종료오차, closure 허용폭, 온도 및 에너지 오차 한계 T_W,T_lag,T_X,T_R,T_T를 사전 지정. 센서 불확실성이 이 목표보다 크면 판정 불능으로 기록. 산업 일반 수치나 타 실험의 6.1%, 0.03을 그대로 허용치로 사용하지 않는다.
3. B2가 H1/H2의 위상 오차와 복귀 W 오차를 B0/B1에 비해 유의미하게 줄이고, 제품 잔류수분 예측과 closure에서 악화하지 않으며 모든 사전 허용치를 만족할 때에만 채택. 개선이 불확실성 이내이거나 B1만으로 충분하면 지연 복잡도는 보류. 모델별 배치 단위 paired 차이와 구간을 보고한다.
4. 반증: 빈 루프에서 독립 측정 d·RTD로 예측한 파형이 반복적으로 어긋남; 제품 탑재 이후 수분 질량 잔차가 계측 불확실성을 넘음; ramp 또는 역방향 변화에서 오차의 부호가 체계적으로 반복; 매질 포화·응축이 있는데 질량 누락; 미래 복귀 센서값이 없으면 예측 실패; 또는 특정 시험에 맞춘 계수를 새 profile에서 다시 적합해야만 합격하는 경우. 가정을 좁히거나 모델 확장/폐기하고 합격 표시하지 않는다.
5. 조건 범위(형상·T,p,r,F,재료,profile 주파수/진폭,센서 해상도) 밖은 미검증 표시. 범위와 정확도 허용치의 프로젝트 확정값 not found.

## 6. 직접 실행한 재현 가능한 합성 비교 (e 보완)

아래 값은 문헌 추정치가 아니다. 임의로 지정한 **소프트웨어 검증용 시험 fixture**이며 실제 장치 계수로 채택하지 않는다. 비교 목적은 B0가 보존식을 정적으로 만족해도 물리적 저장·위상 지연을 잃을 수 있음을 수치로 확인하는 것이다. 기준은 동일한 축약 방정식의 0.01 s 해이므로 독립 물리 실험은 아니다. 코드 실행 결과를 아래 표에 기록하였다. 외부 실험 원자료 비교 결과는 not found.

### 6.1 실험 구성

정유량 F=0.010 kg_da/s, r=0.6, M_s=0.020 kg_da(τ_s=2 s), M_c=0.040 kg_da(τ_c=4 s), return duct d=3 s, M_pipe=Fd=0.030 kg_da. 분기는 덕트 출구에 있다. 수분원 E=k(Weq−W_c), k=0.002 kg_da/s, Weq=0.025 kg_w/kg_da, M_water,p(0)=0.1 kg. 온도 고정의 짧은 시험을 위해 Weq 고정, 초기 W_f=0.008 kg_w/kg_da. 실제 물리 모델에서는 Weq(T,X) 및 열 결합을 사용해야 한다. 유한 시간 동안 제품 물이 남는 설정이다.

동일한 정상상태 초기화: W_c0=[(1−r)F W_f0+kWeq]/[(1−r)F+k]; W_s0=(1−r)W_f0+rW_c0; FIFO 전부 W_c0. 공기 저장 A=M_sW_s+M_cW_c+FΔtΣ W_fifo. 무저장 B0는 같은 정상식에 시간별 외기 W_f(t)를 넣고 E로 제품 물을 적분한다. 따라서 B0는 루프 내 저장을 0으로 정의하며 내부 수지 자체는 만족한다. 후보 B2는 2개의 혼합체적과 FIFO로 보존형 Euler. 모두 240 s, B0/B2 Δt=0.1 s, reference 0.01 s; 정확히 3 s인 FIFO. 난수 없음. 훈련 step에서 파라미터 최적화하지 않고 초기값과 고정 계수 동결. 이후 ramp 및 sine은 해당 합성 실험의 held-out profile.

| 프로파일 | 입력 W_f [kg_w/kg_da] | 사용 |
|---|---|---|
| step | 0.008에서 t=10 s에 0.012 | 개발/구조 확인 |
| ramp | 0.008에서 t=10~30 s 동안 선형 0.012 | 홀드아웃 |
| sine | 0.008+0.002 sin(2πt/40 s) | 홀드아웃, t∈[120,240) 3주기 위상 |

근거 구성식은 §2.2–2.4의 보존 및 이동식에서 도출(https://build.openmodelica.org/Documentation/Buildings.Fluid.MixingVolumes.MixingVolumeMoistAir.html ; https://build.openmodelica.org/Documentation/Buildings.Fluid.FixedResistances.BaseClasses.PlugFlowTransportDelay.html ). 숫자는 시험 입력으로 선택한 것뿐이며 출처 추정치가 아니다.

### 6.2 실행 결과

모든 RMSE는 2401개 시간점에서 복귀 W의 reference와 비교. mass error는 마지막 제품 물 질량의 모델−reference. 내부 closure는 모델이 주장하는 공기 저장량으로 계산. 관측대용 closure는 reference의 A(t)와 각 모델의 제품 질량·예측 경계 flux를 결합한 일관성 점검이며 실제 센서 관측이 아님.

| profile | model | 복귀 W RMSE (g_w/kg_da) | 종료 제품 물 오차 (g) | 내부 max abs(R) (g) | reference A로 대체한 max abs(R) (g) | 사인 입력 lag (s) |
|---|---|---:|---:|---:|---:|---:|
| step | B0 | 0.550057 | +0.072889 | 8.19e−12 | 0.250667 | — |
| step | B2 | 0.001276 | −5.91e−11 | 1.38e−13 | 0.000222 | — |
| ramp | B0 | 0.447712 | +0.072649 | 7.47e−12 | 0.250667 | — |
| ramp | B2 | 0.000572 | −0.000240 | 1.06e−13 | 0.000273 | — |
| sine | B0 | 1.057681 | −0.014410 | 1.86e−13 | 0.068459 | 0.000000 |
| sine | B2 | 0.002275 | +0.000070 | 1.43e−13 | 0.000369 | 10.794345 |
| sine | reference | 0 | 0 | — | — | 10.767684 |

참고: Markdown 표에서 내부 closure 및 관측대용 closure는 절댓값 최대(kg→g 환산)이다. 결과는 아래의 직접 실행 코드 출력 반올림. 내부 closure가 둘 다 거의 0이므로 보존식 자체만으로 B0를 배제할 수 없다. 저장량·파형·제품 물 변화의 독립 관측이 필요하다. B2의 사인 위상 오차 약 +0.02666 s는 이 fixture에서의 시간 이산화 오차이고 계측 오차 또는 현실 예측 정확도가 아니다. 현실에서 B2가 B0보다 우수한지의 실험 수치: not found.

### 6.3 재현 코드(독립 Python + NumPy, 파일 추가 없이 본문 포함)

```python
import numpy as np

# All coefficients below are synthetic test fixture values, NOT empirical.
F,r,Ms,Mc,d,k,weq=.01,.6,.02,.04,3.,.002,.025
w0=.008
c0=(F*(1-r)*w0+k*weq)/(F*(1-r)+k)
s0=(1-r)*w0+r*c0
m0=.1

def inp(t,case):
    if case=='step':
        return w0+.004*(t>=10)
    if case=='ramp':
        return w0+.004*np.clip((t-10)/20,0,1)
    return w0+.002*np.sin(2*np.pi*t/40)

def run(dt,case,base=False):
    n=round(240/dt)
    t=np.arange(n+1)*dt
    u=inp(t,case)
    s,c,m=s0,c0,m0
    q=np.full(round(d/dt),c0)
    j=0
    flux=0.
    rows=[]
    for i in range(n+1):
        if base:
            c=(F*(1-r)*u[i]+k*weq)/(F*(1-r)+k)
            s=(1-r)*u[i]+r*c
            ret=c
            A=0.
        else:
            ret=q[j]
            A=Ms*s+Mc*c+F*dt*q.sum()
        rows.append((s,c,ret,m,A,flux))
        if i==n:
            break
        E=k*(weq-c)
        flux+=dt*F*(1-r)*(u[i]-ret)
        m-=dt*E
        if not base:
            s+=dt*F/Ms*((1-r)*u[i]+r*ret-s)
            cn=c+dt/Mc*(F*(rows[-1][0]-c)+E)
            q[j]=c
            j=(j+1)%len(q)
            c=cn
    return t,u,np.array(rows)

def phase(t,u,y):
    z=np.exp(-2j*np.pi*t/40)
    ii=(t>=120)&(t<240)
    Y=np.sum((y[ii]-y[ii].mean())*z[ii])
    U=np.sum((u[ii]-u[ii].mean())*z[ii])
    return -np.angle(Y/U)*40/(2*np.pi)

for case in ['step','ramp','sine']:
    tr,ur,ref=run(.01,case)
    ref=ref[::10]
    for base in [True,False]:
        t,u,a=run(.1,case,base)
        resid=a[:,3]+a[:,4]-a[0,3]-a[0,4]-a[:,5]
        obsres=a[:,3]+ref[:,4]-a[0,3]-ref[0,4]-a[:,5]
        print(case,'B0' if base else 'B2',
              'RMSE g/kg',np.sqrt(np.mean((a[:,2]-ref[:,2])**2))*1000,
              'mass end error g',(a[-1,3]-ref[-1,3])*1000,
              'res max g',np.max(np.abs(resid))*1000,
              'obs res max g',np.max(np.abs(obsres))*1000,
              'phase',phase(t,u,a[:,2]) if case=='sine' else '',
              'ref phase',phase(t,u,ref[:,2]) if case=='sine' else '')
```

실험 확장 시에는 independent reference(측정 데이터), 센서 지연, 온도 및 압력, 변화하는 유량, 제품 내부 X 분포, 응축수 및 누설을 포함해야 한다. 합성 reference를 다른 구현의 정밀 해로 한 번 더 확인하면 코드 오류 탐지에 유용하나 실험 검증을 대체하지 못한다. 현 프로젝트 10 g/s 엔진·FMU로 실행한 결과 및 독립 실험 데이터 적용 결과: not found(이 코드만 실행).

## 7. 공통 엔진 적용 순서 및 완료의 정의

1. 기존 경계 두 점 판정을 보존한 채 시변 입력 계약 추가: W_f(t), T(t), p(t), interpolation=step/linear, 현재 시각까지 관측된 데이터와 미래 시나리오 구분. 입구 역할을 외기/혼합 후 공급으로 구별.
2. CAD 기반 보존형 topology 구성: 압력손실 모듈과 종 이동 모듈 분리, volume/edge의 상태와 연결 단위 정의. 임의 형상은 유효 체적/역류 지원 여부를 진단.
3. 기존 porous 모델을 E·열 포트로 쌍방 결합: 증발한 물을 제품에서 빼고 기상에 넣고 응축/벽 상태를 따로 다룸. 순환 저장량을 전역 ledger에 포함.
4. B0/B1/B2를 공통 케이스 입력·스냅샷에서 비교하고 실험 전 수치 검증; Δt 수렴, step 입력 이벤트 정렬, 재시작 동일성, 건공기/물/에너지 장부를 각각 확인.
5. 문헌 후보를 가져오되 재료/장치/단위/원자료 출처 해시/라이선스를 등록하고 부분 검증과 독립 실험을 분리. 특히 현행 1,202점 온도자료, 37점 석고 자료의 숫자만으로 시변 루프를 승격하지 않음(프로젝트 내부 전제).
6. 실제 센서 데이터의 훈련/검증 분리와 사전 합격계약을 통과하면 해당 프로파일·운전 조건 범위에서만 정확도 채택. 아직 미검증인 임의 3-D 흐름, 변수 물성, 벽 흡습, 변동 공급 등으로 자동 확장 금지.

구현 구조 근거: https://build.openmodelica.org/Documentation/Buildings.Fluid.MixingVolumes.MixingVolumeMoistAir.html ; https://build.openmodelica.org/Documentation/Buildings.Fluid.FixedResistances.BaseClasses.PlugFlowTransportDelay.html ; https://doi.org/10.3390/foods9111577 ; https://fmi-standard.org/docs/3.0.2/ ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer

## 8. 조사 한계 및 미결 증거

- 직접 읽은 핵심 원문: ASHRAE 두 장, OpenModelica Buildings 문서, AITI 출판사 PDF 텍스트, Foods 전문, Mendeley 공개 데이터 설명, FMI 사양. AITI PDF의 p.7 및 p.9 화면 캡처 조회는 cache miss로 실패하여 해당 수치/식은 제공된 원문 텍스트로 확인했다. 일부 ScienceDirect 403/429/robots, PMC CAPTCHA, 대학 저장소 및 Zenodo DOI 접근 실패. 이 경우 초록/검색된 원문 일부/기관 색인으로 확인한 범위를 표시했다. 정량 결론을 그 접근 한계 밖까지 확장하지 않았다.
- 요구된 폐루프 step + ramp + 제품 질량 + 복귀 센서 동기 원시자료 및 명시적 재사용 허가: not found.
- 우리 엔진의 실제 지연·유효 혼합체적·재료 계수·센서 시간응답·허용오차·검증 범위: not found.
- 문헌에 나온 건조 시간/확산계수/제어기 응답은 특정 장치의 값이며 범용 계수로 추정하지 않았다. 고정 유량/단상/고정 형상의 시작 범위, 비교 팔, 합성 fixture 및 판정식은 연구자가 명시적으로 선택한 제안이다.
- 실행한 것은 합성 Python 수치 시험이며 프로젝트 저장소 코드와 실측 파일은 실행하지 않았다. 실제 프로젝트 독립 실험 합격 수치: not found. 연구 범위는 모델 채택 후보와 검증 계획이며 65/100 자체 평가의 재채점 근거로 삼지 않는다.

## 9. 추천 → 근거 URL 매핑(최종 판정표)

| 우리 경우의 권고 | 판정 | 근거 원문 URL |
|---|---|---|
| RH 대신 건공기 기준 W를 전파하고 T,p,Y를 명시 변환 | 채택 | https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch01/F25_Ch01_si.aspx ; https://simulationresearch.lbl.gov/modelica/releases/v12.1.2/help/Buildings_Media_Air.html |
| 보충·배기·재순환 건공기 기준 유량을 구분하고 혼합/챔버 저장을 동적 수지로 구현 | 채택 후보 | https://handbook.ashrae.org/Handbooks/A15/SI/A15_CH30/a15_ch30_si.aspx ; https://build.openmodelica.org/Documentation/Buildings.Fluid.MixingVolumes.MixingVolumeMoistAir.html |
| 덕트의 종 이동과 저장량을 함께 구현, tracer로 d와 분산을 식별 | 조건부 채택 | https://doi.org/10.1016/0009-2509(53)80001-1 ; https://build.openmodelica.org/Documentation/Buildings.Fluid.FixedResistances.BaseClasses.PlugFlowTransportDelay.html |
| 제품 내부 확산/수착과 표면 열·수분 교환을 복귀 부하에 결합 | 조건부 채택 | https://doi.org/10.3390/foods9111577 ; https://doi.org/10.1007/s13197-017-2914-z |
| 순환 제어 과도 응답을 분리 검사하고 센서 시간응답을 독립 계측 | 조건부 채택 | https://doi.org/10.46604/aiti.2023.12030 ; https://doi.org/10.1016/j.compag.2014.05.017 ; https://trace.tennessee.edu/handle/20.500.14382/32876 |
| 응축·흡착과 같은 제거항을 따로 계측하고 모델의 적용 범위를 명시 | 조건부 채택 | https://handbook.ashrae.org/Handbooks/A15/SI/A15_CH30/a15_ch30_si.aspx ; https://doi.org/10.1016/j.dib.2021.106736 |
| FMI 상태 능력 확인, co-simulation step 수렴 및 정확한 재생 검사 | 채택 후보 | https://fmi-standard.org/docs/3.0.2/ |
| 미학습 외란에서 phase lag, W 및 제품 mass, 전역 closure, 불확실성 사전 판정 | 채택(검증 계획), 실험 합격 보류 | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://doi.org/10.1016/j.compag.2014.05.017 |
| 공개 원자료의 부분 검증과 완전한 루프 검증 분리; 신규 계단/램프 실험 확보 | 필요, 완전 데이터 not found | https://ojs.imeti.org/index.php/AITI/article/view/12030 ; https://doi.org/10.1016/j.jfoodeng.2016.02.013 ; https://data.mendeley.com/datasets/cgjpm86mwg/1 ; https://data.mendeley.com/datasets/xzss43z4fw/3 |
