---
id: S116-webgpt-critic
question_id: S116
domain: semiconductor-processes
source: webgpt-critic
title: 봉지재 충전과 경화 중 유동 정지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PACKAGE_MOLD 행의 공정 모델·실측 연결 한계
---
# S116 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S116 비판 연구 보고서 — 봉지재 겔화 전 금형 충전 완료: 축약 모델이 잘못된 성공/실패를 판정하는 조건

조사일: 2026-11-29 (한국 시간). 범위: 반도체 후공정의 실리카 충전 에폭시 몰딩 컴파운드(EMC) 트랜스퍼 몰딩, 특히 몰디드 언더필(MUF) 및 좁은 유로. 압축 몰딩과 비반응성 모사액의 결과는 직접 EMC 겔화 검증과 구별한다. Deep Research 미사용. 기존 S116 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S116/webgpt.md ; 확인 blob 8784151df22e90dbe86965800c8c7085f7cb8d93)를 GitHub 플러그인으로 읽고 출처 목록과 대조하였다. 기존 보고서의 KS–Cross–Castro–Macosko(CCM), DSC/DEA, 공개 NIST 데이터, 기본 유동저항망 설명을 되풀이하지 않고 반증 및 검증 계약에 집중한다.

표기: [실측 반례]는 논문에 나타난 실제 계측과 모형의 불일치 또는 예상 효과의 부재, [계산 반례]는 수치 연구 또는 이 보고서의 가정에서 도출한 결과, [관행/권고]는 시험 및 권위 있는 방법론, [가설]은 아직 시험해야 하는 물리적 설명, [제안]은 우리 구현의 선택이다. 'not found'는 검색 범위에서 확인하지 못한 것이며 존재하지 않는다는 단정은 아니다. 논문의 실험/계산 결과와 우리 축약 모형에 대한 추론은 구분한다.

## 0. 결론 — 후보 유지, 승인 조건 변경

**KS–CCM과 압력 제한 유동망을 초기 후보로 유지하되, 겔화까지 남은 시간 하나로 완전 충전 또는 생산 적합을 승인하지 않는다.** 실패를 감지할 수 있는 경계 검사, 기하별 충전과 배기 상태, 독립 겔점, 중단 이후 관측 보정, 수치 사건 순서 및 불확실성을 최소 계약에 추가한다. 같은 재료/형상에서 모형의 최종 정확도는 아직 승인할 수 없다.

| 흔히 암묵적으로 하는 주장 | 반증 또는 적용 제한 | 증거 성격·출처 URL |
|---|---|---|
| 더 정밀하게 물성/하중을 보정하면 충전 전면 오차가 사라진다 | FEM의 일반적 보정 뒤에도 대부분 오차가 남았던 사례; 누락 물리와 관측 절차가 중요 | 실험 비교, 초록 확인: Roellig et al. 2009 https://doi.org/10.1109/ESIME.2009.4938462 |
| 겔점에서 경화반응도 멈춘다 | 실제 에폭시-노볼락 EMC에서 겔화 근처의 경화속도 변화는 뚜렷하지 않았으며 유리화가 반응을 늦췄다 | 실측 무효 결과: Hsieh & Su 1992 https://doi.org/10.1002/app.1992.070440118 |
| 벽면 no-slip은 언제나 안전한 근사다 | 좁은 유로의 저전단 구간에서 벽면 슬립이 지배적일 수 있다 | 실측: Yoshii et al. 2006 https://doi.org/10.4325/seikeikakou.18.362 |
| 간격이 커지면 충전 길이는 항상 증가한다 | 간격이 증가해도 slit flow length가 거의 일정한 중간 구간이 관측됨 | 실측: Kawaguchi et al. 2002 https://doi.org/10.4164/sptj.39.870 |
| 필러는 평균 점도에 이미 반영됐으므로 입자 크기를 무시해도 된다 | 좁은 입구에서 농축 및 막힘을 예측하는 입자 해석 결과 | 수치 근거: Chen et al. 2022 https://doi.org/10.1109/TCPMT.2021.3129886 |
| 전면 합류 시 공기가 포획되면 영구 void가 된다 | 포획 공기가 압축·이동·탈출할 수 있다 | 실험, 초록 확인: 2025 IEEE IAS https://doi.org/10.1109/IAS62731.2025.11061733 |
| 점도를 낮추거나 이송속도를 높이면 언제나 좋다 | 속도 제어 시 외부 전면의 위치가 점도 변화에 무감할 수 있으며, 미세 간극의 반대 효과는 별도임 | 모사액 비교 및 수치 결과: Hu et al. 2025 https://doi.org/10.32604/cmc.2025.065330 |
| 열량 기반 경화모형이 정확하면 유동까지 검증된 것이다 | 겔점과 유리화가 다른 사건이고 센서별 전환율/피팅 차이 존재 | Hsieh & Su 1992 https://doi.org/10.1002/app.1992.070440118 ; Vogelwaid et al. 2024 https://doi.org/10.3390/polym16081056 |

위 결과는 통용 모형 계열 전체를 기각하는 것이 아니다. 단순 형상·충분한 여유에서 축약 모형은 유용할 수 있다. 그러나 모델 구조의 누락과 입력 계측 오류를 분리하지 않으면 현장 레버를 반대 방향으로 추천할 수 있다. 특히 '충전되었다'와 '품질 합격'의 상태를 분리해야 한다. 우리 모델 자체에 대한 독립 반복검증 및 정식 replication failure 논문: not found.

## 1. (a) 공정 경계와 계측 — 잘못 정의된 정답을 검증하지 말 것

### 1.1 가장 강한 직접 반례: 보정으로 해결되지 않는 오차

Roellig, Meyer, Thiele, Rzepka, Wolter (2009), 10th International Conference on Thermal, Mechanical and Multi-Physics Simulation and Experiments in Microelectronics and Microsystems (EuroSimE), “Modeling, simulation and calibration of the chip encapsulation molding process”. 실물 중단충전과 FEM을 비교하고 치수·재료·하중 파라미터의 편차를 검토하여 보정하였지만 오차가 대체로 지속되었다. 저자들이 지적한 추가 요인은 캐비티 진공, 다이 위의 필러 농축, 반응 가스에 의한 전면의 기포, 이송 중단 후 잔류 유동이었다. 이를 포함하여 개선되었다고 보고하였다. 원문 DOI https://doi.org/10.1109/ESIME.2009.4938462 ; 저자 초록 https://www.researchgate.net/publication/224453212_Modeling_simulation_and_calibration_of_the_chip_encapsulation_molding_process ; 대학 서지 https://www.avt.et.tu-dresden.de/en/publications/references . IEEE 본문 열기 실패; 정확한 개선량, figure 번호, 독립 재현 데이터 및 기기 오차: not found. 이 논문은 특정 FEM 사례이지 모든 FEM의 오차가 크다는 통계가 아니다.

[제안] TAKT의 공정 경계는 기존 보고서의 예열–이송–보압–금형내 경화–이형 구분을 그대로 유지한다. 여기에 시험 관측 경계 t_stop(이송 명령 정지), t_flowstop(실제 이동 정지), t_image(촬영/절단 등 정답 생성 시점)를 별도로 둔다. 양은 제품 캐비티에 국한하며 러너·포트는 공급 경로, 배기부와 기체는 별도 상태이다. 아래 측정 계약은 위 반례 및 Tamil et al. (2012)의 패널 시험, Hu et al. (2025)의 시각화 계측, ICTAC 권고에 근거한 우리 설계다. https://doi.org/10.4071/imaps.319 ; https://doi.org/10.32604/cmc.2025.065330 ; https://doi.org/10.1016/j.tca.2014.05.036 .

| 계측 대상 | 기록할 입력/출력 (단위) | 숨은 오류 및 반증 시험 | 근거 URL |
|---|---|---|---|
| 금형 온도 | T_w(x,t) [K], 포트·게이트·중앙·말단·상하 표면별 실제 이력; T_resin(x,t) [K] 별도 | 설정값=시료온도 금지; 시간 동기, 열전대 응답시간·접촉 보정, 발열과 예열 지연. 서로 다른 센서 위치를 비교 | https://doi.org/10.1002/app.1992.070440118 ; https://doi.org/10.3390/polym16111540 |
| 캐비티 | 자유체적 V_c [m³], 국소 높이 h(x) [m], 게이트·러너·배기·범프 형상, CAD와 측정 치수 | 평균 높이로 좁은 병목을 없애지 않는다. 금형을 닫은 상태에서 치수 확인. 기하 정합 오차와 실리카 입경 분포 분리 | https://doi.org/10.1109/TCPMT.2021.3129886 ; https://doi.org/10.4071/imaps.319 |
| 압력/이송 | p_pot,p_gate,p_cav,p_air [Pa], 플런저 변위 s [m], 속도 v [m/s], 하중 F [N] | F/A는 포트 명목치일 뿐. 압력 제어/속도 제어 전환, 장비 한계와 진공 이력. 압력의 게이지/절대 기준을 명기 | https://doi.org/10.1109/ESIME.2009.4938462 ; https://doi.org/10.32604/cmc.2025.065330 |
| 재료 | lot, 저장시간·온도, 수분 질량분율, 필러 질량분율 및 입경 CDF, 초기 경화도 | 공급사 자료를 다른 lot의 실제 측정 대신 쓰지 않는다. 시간·습도 변화와 batch 변화의 관측 연구 존재 | Kaya et al. 2016 ECTC https://doi.org/10.1109/ECTC.2016.99 |
| 실제 충전 | 시점별 전면 x [mm], 영역별 체적 [mm³], 고속 영상/short-shot/단면/CSAM, 종료 직전·직후 | 사진은 정지 명령 시점의 액체 전면과 같지 않을 수 있다. 중단 이후 유동·기포·보압 차이, 위아래 전면 분리 | https://doi.org/10.1109/ESIME.2009.4938462 ; https://doi.org/10.4071/imaps.319 |
| 경화 및 겔화 | DSC 열유속 [W/kg], 잔류열 [J/kg], G',G'' [Pa], 주파수 [rad/s], 변형률 [1], 젤/유리화 시각 [s] | 경화 열량·점도·유전 신호·경화 완료를 같은 정답으로 두지 않는다. 별도 시험의 온도 이력을 실제로 기록 | https://doi.org/10.1002/app.1992.070440118 ; https://doi.org/10.1122/1.549853 |

압력 센서 교정, CMM 치수 불확실성, 각 위치 열전대 동특성, 장비 시각 오프셋의 구체 수치: 대상 장비별 not found. 따라서 표에 수치 사양을 임의로 채우지 않는다. 시험마다 측정 불확도와 분해능 및 반복성을 분리한다. 권위 지침: JCGM 100:2008 https://doi.org/10.59161/JCGM100-2008E .

### 1.2 중단충전 사진을 정확한 순간 관측이라고 착각하는 문제

[제안/질량보존에 따른 도출] 일정 체적 캐비티에서 중단 이후 순 유입과 유출만 있으면, 촬영에 대응하는 충전율과 중단 순간 충전율의 차이는

$$
f(t_{\rm image})-f(t_{\rm stop})
=\frac{1}{V_c}\int_{t_{\rm stop}}^{t_{\rm image}}(Q_{\rm in}-Q_{\rm out})\,dt.
$$

f=V_resin/V_c [1], V_resin은 캐비티의 수지 체적 [m³], V_c는 고정 부품 제외 자유체적 [m³], Q_in,Q_out은 순 유체 체적유량 [m³/s]. 밀도 변화·수축·기포 팽창이 있으면 이 단순 식에 상태변화를 추가한다. 예컨대 V_c=1000 mm³, 잔류 유입 10 mm³라면 사진과 중단 순간의 차이는 1 percentage point(산술 예시). 논문이 이 수치를 보고했다는 뜻은 아니다. Roellig의 중단 후 잔류유동이 직접 동기이다. https://doi.org/10.1109/ESIME.2009.4938462 .

별도 단면의 면적률 A_resin/A_free를 3D 체적률로 간주하지 않는다. 위/아래 유로가 다른 Tamil의 Fig.9와 Fig.12가 이를 반박할 수 있는 형상 사례다. https://doi.org/10.4071/imaps.319 . [제안] 카메라 사진 보정에 필요한 실제 scale, lens distortion, frame timestamp, segment mask, 중단 신호 동기와 압력해제 후 이력의 공개 원시 로그: not found. 정량 목표에 부적합한 사진은 정성 검증만 승인한다.

## 2. (b) 지배 방정식의 반례와 누락 항

### 2.1 경화반응이 멈추는 시각과 유동이 멈추는 시각은 다르다

Hsieh & Su (1992), Journal of Applied Polymer Science 44(1), 165–172, “Cure behavior of an epoxy–novolac molding compound”. 상용 Nitto HC-10-2-8 EMC(약 70 wt% 실리카)를 사용하여 잔류열 DSC·회전 동적 유변학·추출법으로 비교했다. Fig.10에서 동적 DSC 유래 모형은 초기 등온 경화에 부합하지만 후반에 벗어나고, 겔화 주변에서 뚜렷한 속도 변화는 확인하지 못하였다. 저자의 귀결은 유리화에 따른 반응속도 억제다. https://doi.org/10.1002/app.1992.070440118 ; 공개 논문 사본 https://www.electronicsandbooks.com/edt/manual/Magazine/J/Journal%20of%20Applied%20Polymer%20Science/1992%20v.044/No01%281_189%29/165_172.pdf (본문 텍스트 확인, PDF 화면 호출 실패).

[제안] 경화도는 열량 분모를 고정한다.

$$
\alpha_{\rm DSC}=1-\frac{H_{\rm res}}{H_{\rm tot}},
\quad
\dot\alpha=(A_1 e^{-E_1/(RT)}+A_2e^{-E_2/(RT)}\alpha^m)(1-\alpha)^n F_d(T,\alpha).
$$

H_res,H_tot [J/kg]는 각각 잔류 반응열과 같은 EMC의 완전 미반응 기준 총반응열(필러 포함 질량 기준 통일), α [1], A_i [s⁻¹], E_i [J/mol], R [J/(mol K)], T [K], m,n [1], F_d [1]는 확산 제한 보정(0–1), 시간 t [s]. F_d=1은 기본 KS 근사. T_g(α) [K]가 T를 넘는 근방에서 F_d를 독립 잔류열/등온 데이터로 추정하고, α_g를 넘었다고 F_d=0으로 두지 않는다. 구체 함수·계수에 대한 우리 EMC의 실측: not found. 기본 구성식 https://doi.org/10.1002/pen.760130110 ; 반응 기구와 유리화에 대한 비판 Sbirrazzuoli & Vyazovkin (2002), Thermochimica Acta 388, 289–298 https://doi.org/10.1016/S0040-6031(02)00053-9 ; EMC 실험 https://doi.org/10.1002/app.1992.070440118 .

[계산 반례] 일정 온도 T*에서 A와 E의 보상관계를 보자. 단일 Arrhenius 항을 k=A exp(-E/RT)로 놓을 때, E'=E+ΔE, A'=A exp(ΔE/(RT*))이면 k'(T*)=k(T*)이다. 다른 온도에서는

$$
\frac{k'(T)}{k(T)}=\exp\left[\frac{\Delta E}{R}\left(\frac1{T_*}-\frac1T\right)\right].
$$

즉 단일 온도에서 관측이 완전히 같아도 다른 온도에서는 다를 수 있다. 예를 들어 T*=448.15 K, T=428.15 K, ΔE=20 kJ/mol, R=8.314 J/(mol K)이면 비는 약 0.78이다(설명용 선택, 실측 범위 아님). 이는 A와 E를 각각 독립적으로 식별했다는 착각의 반례다. ICTAC: Vyazovkin, Burnham, Criado, Pérez-Maqueda, Popescu, Sbirrazzuoli (2011), Thermochimica Acta 520, 1–19, https://doi.org/10.1016/j.tca.2011.03.034 ; 해당 권고는 세 가지 이상의 온도 프로그램을 사용하는 신뢰성 있는 속도 추정을 강조한다. 시료 질량, 온도 지연 등에 관한 후속 권고: Vyazovkin et al. (2014), Thermochimica Acta 590, 1–23, https://doi.org/10.1016/j.tca.2014.05.036 .

### 2.2 젤점은 구성식 발산 상수와 반드시 같은 값인가

[확립된 유변학 기준] 임계 젤의 선형 점탄성 이상화에서는 G' 및 G''가 ω^n_g에 비례하고 tanδ=G''/G'=tan(π n_g/2)로 주파수에 무관하다. G',G'' [Pa], 각주파수 ω [rad/s], n_g [1]는 임계 완화 지수(0<n_g<1)다. G'=G''는 n_g=0.5인 경우에만 이 관계에서 자동 성립한다. Winter & Chambon (1986), Journal of Rheology 30, 367–382 https://doi.org/10.1122/1.549853 ; Winter (1987), Polymer Engineering & Science 27, 1698–1702 https://doi.org/10.1002/pen.760272209 . 기존 원문에 있는 이 기준을 여기서는 오판 예제에만 사용한다.

[계산 반례] n_g=0.3이면 tanδ≈0.51, n_g=0.7이면 tanδ≈1.96(이론 식의 산술 예시). 단일 주파수 교차를 무조건 젤로 판정하면 두 경우 모두 실제 임계 상태를 놓칠 수 있다. 고필러 EMC에서는 시험 중 경화가 진행되는 다주파수 스윕의 시간차, 슬립 및 비선형 변형 가능성도 검사해야 한다. 독립 겔점의 예는 §3.1. 이와 별개로 \(\alpha_g^{\rm fit}\)는 점도 발산을 피팅한 계수, \(\alpha_g^{\rm obs}\)는 측정 정의에 따른 경화도다. 두 값의 불확도 내 일치 여부를 검증한다.

$$
\eta=\frac{B_\eta e^{T_b/T}}{1+(B_\eta e^{T_b/T}|\dot\gamma|/\tau_*)^{1-n_s}}
\left(\frac{\alpha_g}{\alpha_g-\alpha}\right)^{c_1+c_2\alpha}.
$$

η,B_η [Pa·s], T_b [K], τ_* [Pa], 전단률 \(\dot\gamma\) [s⁻¹], n_s,c_1,c_2,α_g,α [1]. 식의 정의역은 0≤α<α_g, η>0 및 피팅이 물리적으로 타당한 경우. 출처: Tamil et al. 2012 Eq. 및 Table II https://doi.org/10.4071/imaps.319 . α≥α_g에서 분모에 작은 양수를 넣어 계산을 계속하면 인공적으로 유체 유량이 허용된다. 반대로 도메인 안에서 높은 점도를 임의로 잘라 곧바로 실패로 만들면 장비 압력으로 아직 충전할 수 있는 조건을 놓친다. 이는 구현상의 반례이지 논문 측정 결과는 아니다.

예를 들어 경화 발산 항의 지수를 상수 c>0으로 단순화하면

$$
\partial_\alpha\ln\eta = \frac{c}{\alpha_g-\alpha}.
$$

따라서 젤 근방에서는 같은 Δα라도 큰 상대 점도오차가 된다. 점도 전체가 α의 함수인 경우에는 지수의 미분 항도 포함해야 한다. 젤을 정밀한 하나의 수치로 찍어 주는 UI 대신 젤 전환율 구간과 이벤트 시간 구간을 표시한다.

### 2.3 no-slip 유동 근사의 부호 있는 오류 — 틀리게 실패시키는 경우

Yoshii, Kawasaki, Kato (2006), Seikei-Kakou 18(5), 362–368, “Wall Slip in a Narrow-Gap Channel for an Encapsulating Epoxy Molding Compound for Semiconductor Devices”. 좁은 직사각 유로의 EMC에서 Mooney법의 추정 슬립속도를 시각화와 비교하였다. 초록에서 0.21 및 0.31 mm 간격, 약 30% 범위의 비교 및 저전단에서 슬립의 지배적인 기여를 보고한다. https://doi.org/10.4325/seikeikakou.18.362 ; https://www.researchgate.net/publication/236673021_Wall_Slip_in_a_Narrow-Gap_Channel_for_an_Encapsulating_Epoxy_Molding_Compound_for_Semiconductor_Devices . 전문 및 슬립 임계 응력 수치, 불확도 산정 세부: not found. 30%는 보고된 방법 간 일치 범위이지 계측기 정확도 또는 모든 EMC의 슬립계수 범위가 아니다.

[계산 반례/제안] 단일 얇은 슬릿, 양벽 동일 슬립속도 u_s, Newtonian 일정 점도와 층류, 폭 w가 간극 h보다 충분히 크다고 가정한다. 압력차 Δp [Pa], 현재 유로 길이 x [m]이면

$$
Q_0=\frac{wh^3}{12\eta x}\Delta p,\qquad
Q_{\rm slip}=Q_0+whu_s,\qquad
\tau_w=\frac{h\Delta p}{2x}.
$$

Q [m³/s], w,h,x [m], η [Pa·s], u_s [m/s], τ_w [Pa]. Navier slip의 간단한 경우 u_s=b τ_w/η, b [m]이면 Q_slip/Q_0=1+6b/h. 이는 위 no-slip 속도분포에 양벽 공통 속도를 더한 계산이다. 예를 들어 b/h=0.1이면 1.6배(가상의 무차원 비). 별도 물성으로 b를 측정하지 않았다면 이 숫자를 보정 기본값으로 쓰지 않는다. 문헌의 임계 슬립응력은 이를 모든 τ에 적용할 수 없음을 시사한다. 유변학이 비선형인 실제 EMC에서는 Mooney 보정 또는 측정된 u_s(τ,T,α) 사용을 검토한다. 근거 https://doi.org/10.4325/seikeikakou.18.362 .

반대 방향의 위험: 실제보다 작은 겉보기 점도를 no-slip에 피팅해 슬립을 대체했다면 간격이 다른 금형에서 유량을 과대/과소 예측할 수 있다. 한 유로의 압력·전면만으로 점도와 슬립을 분리하기 어렵다. 두 개 이상의 간격과 전단조건을 별도 시험한다. 이는 위 식과 해당 실험에 근거한 검증 제안이다.

### 2.4 입자 막힘 및 형상 민감도 — 틀리게 성공시키는 경우

Kawaguchi, Suzuki, Hirota (2002), Journal of the Society of Powder Technology, Japan 39(12), 870–876. 좁은 채널의 열경화성 충전재 시험에서 간격 증가에도 slit flow length가 거의 변하지 않는 중간 구간을 발견했다. 구간 경계는 필러 누적 undersize 분포의 5–10% 및 70–80% 부근과 연관되었다. https://doi.org/10.4164/sptj.39.870 ; J-STAGE 초록 https://www.jstage.jst.go.jp/article/sptj1978/39/12/39_12_870/_article . 전문 PDF 접근 실패; 자세한 재료 및 치수 표, 원시 계측과 불확도: not found.

Chen, Hwang, Chang, Yang, Lee, Huang, Hu, Chen, Tarng, Hung (2022), IEEE Transactions on Components, Packaging and Manufacturing Technology 12(1), 174–184. DEM–CFD 계산에서 30 µm 간극이 50 µm 간극보다 입구 필러 농축이 강했고, 단일 입경/간극 비가 1/2 초과 또는 평균 입경/간극 비가 1/3 초과인 경우 막힘이 나타났다. 이는 약 80 wt% 필러 EMC 맥락의 수치 결과이지 독립 실험으로 확정된 범용 임계값이 아니다. https://doi.org/10.1109/TCPMT.2021.3129886 ; 저자기관 초록 https://researchoutput.ncku.edu.tw/en/publications/epoxy-molding-compound-filler-clogging-simulation-during-integrat/ . 원문 그림·현장 계측 불확도: not found.

[제안] \(d_q\) [m]를 입경 누적분포 q 분위(질량/체적/개수 기준을 따로 표기), h_min [m]를 측정된 최소 간격으로 한다. \(\chi_q=d_q/h_{\min}\) [1], \(\chi_{\rm mean}=d_{\rm mean}/h_{\min}\) [1]. 이 진단값을 geometry validation에 포함한다. 위 연구 임계 주변은 상위 유동/입자 모형 또는 실물 시험으로 보내는 경고 조건이지 막힘 확률 0/1의 보편 법칙이 아니다. 전체 입경 분포와 국소 농도 변화, 필러의 가교형 막힘 및 수지만 통과하는 현상을 구분한다. 압력차가 있어도 Q가 작아질 수 있으므로 \(\eta(T,\alpha,\dot\gamma)\) 하나로 막힘을 보정하지 않는다.

또한 슬릿 저항 \(R_h=12\eta L/(wh^3)\) [Pa·s/m³]에서 \(d\ln R_h=-3d\ln h+d\ln\eta+d\ln L-d\ln w\)이다. 간격 10% 감소 시 동일 점도와 길이에서 저항비는 1/0.9³≈1.37(산술 예시). 이 기하 민감도와 입자 막힘은 별개의 기구다. 실제 중간 plateau는 단순 h³ 유량 증가와 보편적으로 동일시할 수 없다.

### 2.5 공기, 모세관과 전면 합류 — 양방향 오판

Tamil et al. (2012), Journal of Microelectronics and Electronic Packaging 9(1), 19–30, “Molding Flow Modeling and Experimental Study on Void Control for Flip Chip Package Panel Molding with Molded Underfill Technology”. 다이 상하 전면의 분리와 조밀한 범프 영역에서의 void 집중을 비교했고, Test vehicle 2 실험 전면이 계산보다 약간 빨랐다. 저자는 높은 진공의 영향을 가능한 설명으로 제시한다. 이는 진공 효과의 정량 인과 추정이 아니다. DOI https://doi.org/10.4071/imaps.319 ; 전문 https://imapsjmep.org/article/40010-molding-flow-modeling-and-experimental-study-on-void-control-for-flip-chip-package-panel-molding-with-molded-underfill-technology.pdf (Fig.9–11, 인쇄 p.23 직접 화면 확인).

Hu, Hung, Zhou, Lin, Chen (2025), Computers, Materials & Continua 84(1), 537–551, 비반응성 실리콘오일 시각화와 3D 모형을 비교. Fig.6에서 모세관항을 생략하면 포획 공기 크기를 과대평가했다. 국소 속도 차이와 Ca의 차이도 보고했다. 이 연구 자체는 일정 점도 모사액이므로 EMC 화학경화·젤화의 검증이 아니다. https://doi.org/10.32604/cmc.2025.065330 ; 전문 https://cdn.techscience.cn/files/cmc/2025/TSP_CMC-84-1/TSP_CMC_65330/TSP_CMC_65330.pdf .

[제안/도출] 얇은 슬릿의 양면 동일 접촉각 θ, 다른 곡률 무시, 표면장력 σ [N/m], h [m], 동점도가 아닌 동적 점도 η [Pa·s], 대표 속도 U [m/s]라면

$$
\Delta p_\sigma \simeq \frac{2\sigma\cos\theta}{h},\quad
Ca=\frac{\eta U}{\sigma},\quad
Q=\frac{p_{\rm in}-p_{\rm air}+\Delta p_\sigma}{R_h}.
$$

Δp_σ [Pa]는 젖음 전면을 도울 때 양수로 정의, θ [rad] (측정 도 단위는 변환), Ca [1]; 압력은 동일 기준, R_h [Pa·s/m³]. Q는 정방향 전면의 단순 근사이고 역류 및 동적 접촉각은 별도 모델. 예를 들어 젖음에서 모세관항이 양수면 no-capillary 모델은 충전을 과소평가할 수 있고, 비젖음이면 반대가 가능하다. 실제 어느 쪽이 지배적인지는 형상·경계와 국소 압력차에 의존한다. Hu Fig.6–7 및 Eq.6이 근거이며 이 슬릿 식은 축약 도출이다.

[제안] 배기가 끊긴 공기 포켓에 이상기체·등온·누설 없음의 제한 모형을 사용하면

$$
p_aV_a=p_{a0}V_{a0},\qquad
V_a(t)=V_{a0}-\int Q_a\,dt.
$$

p_a,p_a0 [Pa absolute], V_a,V_a0 [m³], Q_a [m³/s]는 액체가 포켓을 대체하는 순 유량. 초기 절대압은 진공계로 계측한다. p_a가 증가하면 국소 유입 차압이 소진될 수 있다. 배기가 남아 있으면 \(\dot n_a=\dot n_{\rm gen}-\dot n_{\rm vent}\), \(p_aV_a=n_a R T_a\) [n_a mol, T_a K]로 확장할 수 있다. 가스 발생/배기 전도도, 용해 및 접촉선 이동에 대한 실제 EMC 독립 계수: not found. 식은 이상기체와 부피보존의 제안 근사이며 충분한 검증을 전제로 한다. 근거: Hu 2025 위 논문 및 Roellig 2009 https://doi.org/10.1109/ESIME.2009.4938462 . 2025 IEEE IAS의 “Study on Dynamic Void Evolution During Transfer Molding Process of Flip Chip Package”는 실제 시각화에서 기포가 이동하여 빠져나갈 수 있음을 보고한다. https://doi.org/10.1109/IAS62731.2025.11061733 (발행처 초록; 저자명, 정량 원자료, 기기 불확도 not found).

공기 포획 시각, 배기 연결 끊김, 기포 탈출, 최종 잔류 void를 개별 이벤트로 둔다. 처음 갇힌 순간 영구 실패라고 고정하면 false fail, 아무 제약 없이 공기 체적을 0으로 없애면 false pass 위험이다. 전체 충전율만으로 두 위상 상태를 구별할 수 없다.

### 2.6 '빠르게 채울수록 좋다'의 반례와 경계 제어 모드

[계산 도출] 단순 슬릿에서 일정 점도 η, 일정 차압 Δp>0, 전면 x(0)=0의 특이 초기조건을 해석해로만 사용하면 \(x^2=h^2\Delta p\,t/(6\eta)\), \(t_f=6\eta L^2/(h^2\Delta p)\) [s]. 하지만 속도 제어에서 \(Q=Q_{\rm cmd}\)가 달성 가능한 경우 \(t_f=V_c/Q_{\rm cmd}\) [s]이므로 η 변화는 충전시간보다 요구압력에 나타난다. Hu et al. (2025) Fig.8의 수치 분석은 일정 이송속도 조건에서 외부 전면 위치가 점도에 무감한 반면 칩 아래 전면이 달라지는 사례를 보여준다. https://doi.org/10.32604/cmc.2025.065330 . 일정 속도 모사액의 결과를 경화 EMC까지 외삽하지 않는다.

[제안] 실제 장비 압력 한계 p_max와 요구 압력 \(p_{\rm req}=p_{\rm air}-\Delta p_\sigma+R_hQ_{\rm cmd}\) [Pa]를 비교하여 한계를 넘으면 유량 달성 불가로 분기한다. 속도 및 압력을 둘 다 강제하지 않는다. 역으로 압력 유지 시간이 길어지면 비반응성 모사액의 void에는 이익일 수 있으나 반응성 EMC에서는 젤 근접으로 위험이 커질 수 있다. 이를 단순 계산으로 나타내면, 젤 이전에 달성 가능한 최대 체적을

$$
V_{\max}=\int_0^{t_{\rm block}}\min[Q_{\rm cmd}(t),Q_{\rm pressure}(t)]\,dt
$$

로 정의한다. 두 유량 [m³/s]은 비음수 가정, t_block [s]은 공급 경로의 차단 또는 공정 중단 시각. V_max<V_c라면 전체 충전 불가. V_max≥V_c는 연결성이 보장된 단일 유로의 필요 정보를 제공하지만, 병렬 고립공간에는 충분조건이 아니다. \(t_{\rm block}\)은 화학 겔 이외의 막힘/압력/배기 원인도 포함한다. 이 식은 우리 제안이며 직접적인 산업 합격 기준 not found.

### 2.7 이산시간 사건 순서 오류

[계산 반례] t=0.6 s에 충전, t=0.8 s에 공급 경로 겔이 발생하는 가상 해를 Δt=1 s로 샘플하면 둘 다 첫 틱에 기록된다. '겔 먼저 처리' 규칙은 false fail을, 반대 규칙은 실제 겔 0.6 s / 충전 0.8 s인 가상 경우에 false pass를 낳는다. 이 수치는 코드 검증용 가정이며 실제 공정 시간이 아니다.

[제안] 공장 운영 틱과 물리 적분 step을 분리하여 이벤트 root를 탐색한다. 관측량별 수렴 확인 \(|t_f^{(\Delta t)}-t_f^{(\Delta t/2)}|\) [s], \(|f^{(\Delta t)}-f^{(\Delta t/2)}|\) [1] 및 질량보존 잔차 [kg]를 기록한다. 젤 발산 앞에서 적응형 substep 또는 implicit root 사용, 보간 가능한 범위 내에서만 순서를 결정. 차이가 수치오차 내에 있으면 indeterminate. 숫자 고정 스텝이나 젤 판정 허용오차의 보편값: not found. 이 원리는 위 구성식과 사건 정의에서 도출한 소프트웨어 검증 제안이다. 이 프로젝트의 30초 물류 틱을 몰딩 물리의 시간 스텝으로 이식할 근거가 없다.

## 3. (c) 공개 계수 및 관측 범위 — 범용화에 실패하는 사례

### 3.1 독립 시험에 가깝지만 완전한 독립 계수는 아니다: Hsieh & Su (1992)

출처: https://doi.org/10.1002/app.1992.070440118 ; https://www.electronicsandbooks.com/edt/manual/Magazine/J/Journal%20of%20Applied%20Polymer%20Science/1992%20v.044/No01%281_189%29/165_172.pdf ; Table I, 인쇄 p.168. 동적 유변학 및 용매추출이라는 별개 관측이 있지만 두 방법 모두 경화도 환산에 동일한 이전 속도식을 썼다. 따라서 시간 관측과 경화도 환산의 독립성을 구분한다.

| 명목 승온 (°C/min) | 각주파수 조건 (rad/s) | Table I 교차 온도 범위 (°C) | Table I 환산 겔 전환율 범위 [1] |
|---:|---|---:|---:|
| 5 | 1, 10, 50, 100 | 126.5–129.0 | 0.12–0.14 |
| 10 | 동일 | 137.0–139.5 | 0.12–0.14 |
| 20 | 동일 | 148.5–153.5 | 0.13–0.16 |
| 40 | 동일 | 156.0–162.0 | 0.13–0.21 |

저자 본문은 교차법의 대표 전환율을 0.14±0.02, 용매추출법으로 0.14±0.01이라고 요약하였다. 위 표의 마지막 조건 0.21처럼 대표값 바깥의 시험도 기록해야 한다. ±의 계측 표준불확도/신뢰수준 정의: not found. 교차점 정의와 진정한 젤점이 다를 수 있다는 저자의 주의가 있다. Rheometrics RDS-II, 최대 변형률 10%, 약 1.5 mm 평행판 간극, 85°C 부근 약 1분 가열 후 측정; 실측 온도는 명목 선형 램프와 다르다(Fig.4). 등온 60·80·100°C 잔류열/추출 조건은 실제 175°C급 충전 공정과 다르므로 그대로 젤시간을 이식하지 않는다. 인듐으로 DSC를 교정한 것은 확인되나 센서 교정 표준불확도, 원시 데이터 파일 및 파라미터 공분산: not found. 저온 조건의 수치 시험은 겔 정의와 동적–등온 모델의 반례 검증에만 유효하다.

### 3.2 다온도 피팅을 해도 서로 다른 재료/측정법의 계수는 이식할 수 없다

Tamil et al. (2012), Table I/II, 인쇄 p.21. 앞선 일반 보고서에 없는 별도 상용 MUF 물성 사례이다. https://doi.org/10.4071/imaps.319 ; 전문 https://imapsjmep.org/article/40010-molding-flow-modeling-and-experimental-study-on-void-control-for-flip-chip-package-panel-molding-with-molded-underfill-technology.pdf . DSC 5,10,20,40°C/min 및 점도 시험 승온 10,20,40,60°C/min, 전단률 1,2.5,5,10 s⁻¹의 본문 조건. 아래 숫자는 공개 표의 피팅값, 통계적 신뢰구간이 아니다. 원문 표와 그림의 입력 이력/데이터 계열을 별도 확인 후 재사용해야 한다.

| KS 계수 (MUF sample A) | 원문 값과 단위 |
|---|---|
| m,n | 0.50467, 1.0207 [1] |
| A,B (반응 전지수) | 1.7751×10³, 1.7746×10⁵ s⁻¹ |
| T_a,T_b (E/R) | 7036.9, 7037.2 K |
| E_1,E_2 (위 온도에서 R 곱한 환산값) | 약 58.51, 58.51 kJ/mol |

| CCM 계수 | 원문 표기 | SI 환산 또는 주의 |
|---|---:|---|
| n_s | 0.09683 | 무차원 |
| τ_* | 2000 dyne/cm² | 200 Pa |
| B_η | 6.263×10⁻⁴³ g/(cm s) | 6.263×10⁻⁴⁴ Pa·s |
| T_b (점도) | 49370 K | 반응의 T_b와 이름 충돌 주의 |
| c_1,c_2 | 1.818, -5.521 | 무차원, 원문 플러스 결합 지수 관례 |
| α_g | 0.25 | 피팅 계수, 독립 겔점 불확도 not found |

비교용 일반 조사 Lee et al. (2025)의 압축 몰딩 α_g=0.4, https://doi.org/10.3390/polym17101301 . 1992년의 실험적 환산 전환율 약 0.14, 2012년 CCM 계수 0.25, 2025년 타 재료/타 공정 피팅 0.4라는 차이를 하나의 범용 젤점 범위로 취급하지 않는다. 동일 재료별 \(\alpha_g^{obs}\)와 \(\alpha_g^{fit}\)의 일치 검증 필요. 지수와 전지수의 크기만 봐서 잘못된 값이라고 단정하지 않는다(지수형 보상 및 단위 때문). 다만 검증 영역 밖의 전단률, 노즐·게이트의 고전단, 가열 시차의 실제 측정, 계수 신뢰구간: not found.

### 3.3 경화 센서의 null/negative 및 반대 결론

Vogelwaid, Hampel, Bayer, Walz, Kutuzova, Lorenz, Kandelbauer, Jacob (2024), Polymers 16(8), 1056. https://doi.org/10.3390/polym16081056 ; https://www.mdpi.com/2073-4360/16/8/1056 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11053577/ . 고필러 EMC 3종, 측정 등온 165,175,185°C 및 플런저 속도 1,2.5,4 mm/s; DSC 2,5,10,15,20 K/min. Table 1의 겉보기 활성화 에너지(단위 kJ/mol)를 비교한다.

| 재료 | DSC | DEA 1 mm/s | DEA 2.5 mm/s | DEA 4 mm/s |
|---|---:|---:|---:|---:|
| EMC 1 | 65.5±1.7 | 54.9±1.8 | 57.4±1.6 | 57.5±1.4 |
| EMC 2 | 66.6±2.3 | 72.2±2.9 | 67.5±1.5 | 71.2±1.5 |

DSC 두 재료의 값은 유사하지만 DEA는 차이를 보였다. 반대로 동일 재료에서 시험한 속도 범위에는 큰 차이가 관찰되지 않았다고 저자들이 해석했다. 175°C 곡선에는 선형 등전환율 접근의 편차도 나타났다(§3.1, Fig.5–6). 본 연구의 '속도 무관'을 압력/충전시간/void 무관이라고 확대하지 않는다. 높은 적합 R²도 특정 전환율의 시간 오차를 보증하지 않는다. ± 정의와 센서 교정 세부 및 원시 파일은 이번 확인 범위에서 not found; 저자 자료제공 방침은 요청에 의함. 숫자는 해당 논문의 피팅 결과이며 KS의 두 개 Arrhenius 항 각각과 동일 계수가 아니다.

같은 연구팀의 후속 논문 Vogelwaid, Bayer, Walz, Hampel, Kutuzova, Lorenz, Kandelbauer, Jacob (2024), Polymers 16(11), 1540, https://doi.org/10.3390/polym16111540 는 다중 센서와 공정 조건을 통해 물성 변화를 평가한다. 두 연구는 독립 기관의 재현 실험으로 세지 않는다. 또 원문 검색 추출에는 재료 번호/필러 함량 대응이 일부 모호한 표기(본문 및 그림 캡션)가 보이므로 실제 Table/시료 메타데이터를 재확인할 때까지 EMC 1/2 계수와 필러 함량을 자동 매핑하지 않는다. DEA와 DSC는 단위와 관측 정의가 달라 하나의 '진짜 경화도'라고 덮어쓰지 않는다.

[관행/권고] ICTAC 2011/2014의 다중 온도 프로그램·시료/온도 관리 원칙에 따라 입력 영역을 단순 범위가 아닌 실제 실험 조합으로 보관한다. \(E_\alpha=-R(\partial\ln\dot\alpha/\partial(1/T))_\alpha\) [J/mol] (Friedman differential isoconversional 정의), 일정 α에서 온도 의존성을 조사한다. 이 추정값도 전환율의 동일한 정의 및 실제 시료온도라는 전제가 필요하다. \(E_\alpha\)가 α와 함께 크게 바뀌거나 온도 프로그램별 예측이 맞지 않으면 단일 반응 모형과 독립 등온 시험을 비교한다. https://doi.org/10.1016/j.tca.2011.03.034 ; https://doi.org/10.1016/j.tca.2014.05.036 . 모든 경우에 모형 복잡도를 올려야 한다는 근거는 not found.

### 3.4 운영 창과 거부 조건

| 경고 영역 | 근거 및 범위 | 축약 모형 처리 |
|---|---|---|
| 좁은 간격·저전단 | Yoshii 실측 0.21/0.31 mm 슬립 비교 https://doi.org/10.4325/seikeikakou.18.362 | no-slip 검증 실패 시 별도 슬립 계수 또는 상위 모델 |
| 입자와 간극의 길이척도 근접 | Chen 30/50 µm 수치 사례, 비율 1/2·1/3은 특정 해석 https://doi.org/10.1109/TCPMT.2021.3129886 | 독립 관측 전까지 OOD/막힘 위험. 임계값을 보편화 금지 |
| 다이 상하 유로 및 범프 밀도 차 | Tamil 100 µm vs 280 µm 간극 사례 https://doi.org/10.4071/imaps.319 | 분기별 전면과 배기 상태, 필요시 3D |
| 비등온 유리화·다중반응 | Hsieh & Su 1992 ; 일반 원문의 NIST 사례 https://doi.org/10.1002/app.1992.070440118 ; https://doi.org/10.1109/ECTC51909.2023.00225 | 등온/승온 동시 검증, 겔 이후에도 경화 상태 유지 |
| 보관·수분·batch 차이 | Kaya, Kaiser, Becker, Braun et al. 2016 ECTC 연구 초록 https://doi.org/10.1109/ECTC.2016.99 | 재료 lot, 저장 이력 없으면 material domain unknown |
| 다이 변형으로 간격 변화 | “Analysis of fluid/structure interaction: Influence of silicon chip thickness in moulded packaging”, 2012, Microelectronics Reliability, 발행처 초록 https://www.sciencedirect.com/science/article/abs/pii/S0026271412003952 | 강체 CAD 가정의 검사; 실제 변형 계수/허용치 not found |

공정 조건을 제한하는 universal Re, Ca, h/L, filler ratio, 겔 여유시간의 인증값: not found. 각 경고는 문헌의 해당 시험범위와 별도의 우리 승인 범위를 갖는다. 제조사의 표준 시험 수치를 넘어선 외삽 및 다른 EMC의 합성 계수 사용은 승인 근거로 삼지 않는다.

## 4. (d) 추가 공개 short-shot, 열경화 및 반례 데이터 목록

| ID 및 자료 (기존 S116에 없던 출처 우선) | 직접 관측/원문 위치 | 불확도 및 활용 한계 | URL |
|---|---|---|---|
| C1 Tamil et al. 2012 실제 MUF | 인쇄 pp.22–24 Fig.7–13: short-shot 및 예측, CSAM, p-lap. Fig.10의 T1,T2는 기호로 제시; Fig.9 상하 전면. p.21 Tables I/II, Figs.3–5 경화/점도 | void 위치 차이 ±5 bump pitch 범위 보고(p.24); 이는 위치 비교 결과이지 기기 교정 불확도 아님. T1/T2 실제 초·원본 영상·압력/진공 로그·교정성적서 not found | https://imapsjmep.org/article/40010-molding-flow-modeling-and-experimental-study-on-void-control-for-flip-chip-package-panel-molding-with-molded-underfill-technology.pdf |
| C2 Hu et al. 2025 모사액 | pp.539–545 Fig.1–3 장치·치수·실측 영상/edge detection, Table 1 물성, Fig.6 모세관 off/on/실험 비교, Fig.7 국소 속도, Fig.8 이후 수치 민감도 | 중앙 air pocket 반복 3회, 저자 보고 표준편차 2.43%; 기준값 상세 및 기기 불확도는 not found. 실리콘오일이므로 실제 열경화 불가 | https://cdn.techscience.cn/files/cmc/2025/TSP_CMC-84-1/TSP_CMC_65330/TSP_CMC_65330.pdf |
| C3 Hsieh & Su 1992 실제 EMC | p.167 Fig.3–4 DSC 및 시료온도 이력, p.168 Table I 및 Fig.5/6(교차 및 추출), pp.169–170 Fig.7–11 잔류열·Tg·등온/승온 궤적 | DSC 인듐 교정, 실제 시료온도 측정. 기기 표준불확도와 원시 로그 not found. 경화 초기/후반 모형 비교용 | https://doi.org/10.1002/app.1992.070440118 ; https://www.electronicsandbooks.com/edt/manual/Magazine/J/Journal%20of%20Applied%20Polymer%20Science/1992%20v.044/No01%281_189%29/165_172.pdf |
| C4 Vogelwaid et al. 2024 실제 EMC | Polymers 16(8) 1056 §2.2–2.4, Fig.4–6, Table 1, Appendices의 DEA 반복 곡선 A16–A18 등 | 실제 DEA 반복 결과 및 DSC 비교, 기기 교정 및 독립 원시 파일 not found; DEA 겔 표기의 물리적 정답은 별도 검증 | https://www.mdpi.com/2073-4360/16/8/1056 |
| C5 Roellig et al. 2009 | 중단충전과 FEM 보정 실패, 추가 효과 포함 개선; 초록만 | 원문 그림 번호/원자료/정량 오차/계측 불확도 not found | https://doi.org/10.1109/ESIME.2009.4938462 |
| C6 Yoshii et al. 2006 및 Kawaguchi et al. 2002 | 각각 좁은 유로 슬립 시각화/Mooney 비교, 입자 분포-슬릿 충전길이 plateau | 전문 및 원자료 not found; 반증 메커니즘 식별용 | https://doi.org/10.4325/seikeikakou.18.362 ; https://doi.org/10.4164/sptj.39.870 |
| C7 NIST EMC-2 (기존 조사와 중복, 실제 수치 대조용만) | Tao et al. 2023 ECTC Fig.2–8 XLSX와 Table II. 일반 보고서에 수치 위치 명시 | 새로 파일 내부를 열어 검사하지 않음; 열량 데이터와 유동 실험을 합쳐 독립 동일 lot로 간주 금지 | https://data.nist.gov/od/id/mds2-2948 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=936408 |

C1 Fig.10의 열 제목과 이미지 외관은 서로 뒤바뀐 듯 보인다(색상 contour가 'Short Shot Pictures' 열, 실물 사진이 'Moldflow Simulation' 열에 위치). 저자 캡션과 원 사진을 대조하지 않은 상태에서 이를 단정적으로 정정하거나 훈련 레이블로 사용하지 않는다. C1 PDF p.23의 화면을 직접 확인하였다. C2 PDF p.540의 장치 및 치수, C2의 Fig.6–7 본문 텍스트를 확인했다. 다른 일부 PDF screenshot은 캐시 오류; 이미지 디지털화하지 않았다.

C2의 조건: 1,3,10 Pa·s 실리콘오일 시각화, 기준 Table 1은 η=3 Pa·s, σ=21.3 dyne/cm=0.0213 N/m, θ=19.32°, 이송 10 s, 압력 3 MPa 및 칩 간격 0.1 mm(Table 2 기준 조합), 진공 19 kPa(§2.2; 계기의 절대/게이지 기준 확정 not found). Fig.7의 계산 속도 0.481 mm/s(간극), 14.091 mm/s(외부), Ca 각각 0.068과 1.985. 저자는 Fig.6 비교 오차 12.8%, RMSE 0.224를 보고하나 RMSE 단위 및 자세한 집계 정의를 명확히 확인하지 못했으므로 우리 허용오차에 이식하지 않는다. 이 숫자는 모두 Hu et al. 2025 Table 1/2, §2.2–3.1에 근거한다. https://doi.org/10.32604/cmc.2025.065330 .

**데이터 결손의 결론:** 동일 lot에 독립 DSC·다전단 점도·다주파수 겔·실제 금형 온도/압력/이송/배기 원시 시계열·교정 불확도·실제 3D short-shot이 모두 함께 공개된 자료: not found. 독립 기관이 KS–CCM 저차원 모델의 생산 정확도를 반복 검증한 동일 벤치마크 또는 공식 기각 논문: not found. 부정적 결과는 주로 기존 연구의 부분적 모형 비교나 특정 가정의 파괴에 관한 것이다.

## 5. (e) 반증 우선 홀드아웃 계약 — 맞기 쉬운 예만 보지 않는다

### 5.1 공개 열경화 반증 후보: Hsieh & Su 1992, 등온 80°C

[제안] Fig.10의 등온 80°C(353.15 K) 전체 곡선을 홀드아웃. 기존 논문에서 이미 그 경향은 보았으므로 이 보고서 작성자는 결과를 모르는 상태가 아니다. 구현 담당자와 데이터 추출 담당자를 분리해야 실질 블라인드가 된다. 훈련은 이전 동적 시험 계열 또는 Fig.11 데이터(서로 다른 승온율), 등온 60/100°C 계열만 사용한다. 입력 및 비교값의 출처는 C3 원문, https://doi.org/10.1002/app.1992.070440118 . 독립 등온 경화 데이터를 제외한 상태에서 어떤 모델이 더 낫다고 결론을 내리지 않는다.

| 항목 | 동결 사양 |
|---|---|
| 입력 이력 | 시료 약 10 mg; 80°C 공기 순환 오븐 등온 유지, 각 지정 시간이 지난 뒤 냉각 및 잔류 DSC 10°C/min, 최대 300°C. 실제 시료 가열/냉각 지연은 미확보; T(t)=353.15 K 이상화 사용 시 해당 제한 명기 |
| 시작 상태 | as-received 기준 잔류열, α0=0은 정의상 미반응 기준과 일치할 때만; 사전 고정 |
| 예측 출력 | 각 등온 유지시간의 잔류열 H_res [J/kg], α_DSC [1], Tg [°C]; 젤 이전/이후 및 유리화 전/후 오차를 분리 |
| 도전 가설 | A: 기본 KS 또는 문헌 동적 경험식; B: 독립 온도/경화 시험에서 추정한 F_d를 가진 모형. B가 항상 우수하다고 가정하지 않음 |
| 관측 | Fig.10의 80°C 실측 기호 및 Fig.8 Tg 계열. Fig.10의 논문 계산 곡선을 관측으로 쓰지 않음; 원시 수치 파일 및 센서 불확도 not found |
| 오차 | \(e_H=\hat H_{\rm res}-H_{\rm res}\) J/kg, \(e_\alpha=100(\hat\alpha-\alpha)\) percentage points, \(e_{T_g}=\hat T_g-T_g\) °C |
| 판정 | 그림 추출 좌표·시간 보간·허용오차 계약을 먼저 기록; 실제 원시 자료 부재시 정성 반증만. 실물 수치 홀드아웃 결과 not found |

60–100°C 등온 연구는 실제 175°C 이송의 대체 검증이 아니다. 이 케이스는 '경화속도 변화가 겔에서 발생한다'는 가설 및 동적 모델의 후반 등온 외삽을 공격한다. 일반 보고서의 NIST 홀드아웃과 다른 질문이다.

### 5.2 공개 유동 반증 후보: Hu et al. 2025 모세관 off/on

[제안] C2 Fig.6c의 중앙 칩 포획 공기 크기와 형상을 독립 관측 후보로 지정하고, 물성 Table 1 및 Fig.2 CAD 치수에서 모델 입력을 구성한다. Fig.6a/b는 두 비교 모델의 결과이므로 훈련 정답이 아니다. 입력: 기준 실리콘오일 η=3 Pa·s, σ=0.0213 N/m, θ=19.32°, 0–10 s 일정 이송속도, 이후 보압, 기준 압력 3 MPa, 0.1 mm 간극, 진공 보고값 19 kPa. 실제 전체 유량과 보압 이력, 정확한 온도 및 진공계의 기준압, 관측 시점 세부 및 수치 파일 not found. 따라서 전체 입력 이력 재현의 완전성은 불합격이며 정성 후보로만 둔다. https://doi.org/10.32604/cmc.2025.065330 .

예측은 상/하 전면 위치 x_top,x_bottom [mm], 공기 포켓 면적 [mm²] 또는 체적 [mm³] (관측과 동일 정의를 고정), 변화 방향. 비교 대상: 압력전용 모델 vs 모세관 및 공기 모델. 일정 점도이므로 젤화 상태 검증은 하지 않는다. 본문 보고 12.8%를 사전 합격선으로 사용하지 않는다. 결과·그림을 열람한 이 보고서는 실제 blind 성능 측정을 하지 않았다.

### 5.3 신규 실제 EMC 홀드아웃 — 실패 경계를 공격하는 교차 설계

[제안] 기존 일반 조사에서 제안한 단일 슬릿 시험에 추가하는 별도 반증용 설계. 동일 lot 물성 시험으로만 먼저 KS·CCM·젤·슬립을 식별하고, 생산 금형 대신 교정 가능한 시험 슬릿을 사용한다. 아래 입력은 실제 논문 값의 복제가 아니라 사례에서 동기를 얻은 **가상 시험 계약 예시**이다. 온도, 압력, 치수, 시료, 가열 조건이 장비 및 현장 안전 규정에 적합한지 사전 승인 후 수행한다. 문헌 동기: Yoshii 2006 https://doi.org/10.4325/seikeikakou.18.362 ; Tamil 2012 https://doi.org/10.4071/imaps.319 ; Chen 2022 https://doi.org/10.1109/TCPMT.2021.3129886 .

| 요소 | 훈련과 홀드아웃 분리(제안값) |
|---|---|
| 형상 | L=40 mm, w=10 mm, 비교용 h=0.50 mm 및 0.30 mm. 실제 치수·gate/runner 별도 측량. 홀드아웃은 h=0.21 mm 조건 전체; 입경 비가 너무 커 연속체 불성립하면 별도 OOD 검증으로 선언 |
| 초기 및 열 이력 | 목표 초기 펠릿 25°C, 예열 t=-5~0 s, 175°C 설정 금형. 실제 포트/게이트/벽과 재료 온도 기록; 시작 α0 독립 측정. 홀드아웃은 실제 재료온도 이력을 입력으로 제공하되 미측정분을 나중에 결과로 역추정하지 않음 |
| 압력 제어 도전 | t=0~1 s 게이트 게이지 압력 0→3 MPa 선형, t=1~15 s 3 MPa 유지. 배기 쪽 절대압과 대기압 기록. 공급량 및 기계 상한 명시. 실물에서 도달하지 못하면 명령과 실측 구분 |
| 속도 제어 대조 | 동일 lot/금형, t=0~15 s 목표 Q_cmd=10 mm³/s, 동일 압력 상한 3 MPa. 실제 속도·압력 전환 및 포트/러너 손실 기록. 가상 설정이므로 실제로 채워질지 미확인 |
| 전면/정답 | 동일 시각의 전면 x [mm], f [1], 말단 도달 시각, 투입량 및 독립 캐비티 압력. t=3,6,9,12 s에서 별도 short-shot 반복, t_stop–t_flowstop–t_image 및 잔류유동 로그. 완료 전 겔/막힘을 별도 관측 |
| 젤 관측 | 같은 lot의 실제 열이력을 재현하여 다주파수 G',G'' 및 잔류열 비교. 추출 기반 젤분율 시험은 화학물질 안전과 필러 보정이 승인되는 경우에만; 고필러 레오미터의 슬립 여부 기록 |
| 추가 실패 도전 | 압력 제한, 작은 shot mass, 배기 경로 차단을 별도 조건으로 사전 지정. 실제 실패 유형과 비교하고 재료 열/점도 계수를 다시 맞추지 않음 |
| 독립성 | 학습용 샷과 완전히 다른 샷/형상 전체를 홀드아웃. 데이터 담당자가 이미지, 결과, 겔 사건 및 말단 측정값 봉인. 모델 버전, 파라미터, 허용오차와 OOD 기준을 결과 보기 전 동결 |
| 상태 | 예비/본시험 모두 미실행, 독립 실제 데이터와 결과 not found |

특히 동일 유체에서 no-slip이 너무 느린 예측을 했을 때와 입자 막힘으로 실제가 더 느린 예측을 했을 때를 구분한다. 하나의 유효 점도 피팅은 부호가 반대인 두 오류를 상쇄하여 우연히 중앙 조건을 맞힐 수 있다. 이 검증은 그것을 반증할 목적이다.

### 5.4 허용오차, 오류의 단위와 분모, 실패율의 상한

[제안] 계산 완료와 젤·차단 시간의 차이 \(M=t_b-t_f\) [s], t_b는 공급에 필요한 연결 경로가 물리적으로 차단되는 최초 시각으로 정의한다. 이미 채워진 비필수 경로의 국소 젤은 자동 실패로 만들지 않는다. 완료하지 않은 샷의 t_f는 미관측(right-censored) 또는 이벤트 미발생으로 저장하며 임의의 종료값이나 0을 넣지 않는다. 충전 정도 및 부족 체적은 종료 조건에 맞춰 측정한다.

$$
RMSE_x=\sqrt{\frac{1}{N}\sum_{i=1}^{N}(\hat x_i-x_i)^2}\ [\mathrm{mm}],\quad
RMSE_f=100\sqrt{\frac{1}{N}\sum_{i=1}^{N}(\hat f_i-f_i)^2}\ [\mathrm{pp}],
$$

$$
e_t=\hat t_f-t_f\ [\mathrm{s}],\quad
e_g=\hat t_g-t_g\ [\mathrm{s}],\quad
e_V=\hat V_{\rm void}-V_{\rm void}\ [\mathrm{mm^3}].
$$

N은 사전 등록한 동일 위치·시각의 유효 관측 개수. pp는 percentage points. 막힌 샷은 완료 시각 RMSE에 섞지 말고 검증 탈락률, 상태 분류, 충전율 오차로 집계한다. 전체 분모 N_all에 모든 예정 테스트 샷을 넣고 OOD·결측·실패를 별도 보고한다. \(\mathrm{FPR}_{fail}=N_{\rm obs\,fail,pred\,pass}/N_{\rm obs\,fail}\), 실제 실패 샷이 분모(0이면 undefined). \(\mathrm{FNR}_{success}=N_{\rm obs\,pass,pred\,fail}/N_{\rm obs\,pass}\). 정의는 프로젝트 제안이다.

[계산 반례] 독립 실패 샷 n개에서 false pass 0개라도 실패율이 0이라는 결론은 불가능하다. 일정 오류확률 p의 독립 Bernoulli 모형에서 \(P(0|p)=(1-p)^n\)이므로 95% 단측 상한 \(p_U=1-0.05^{1/n}\). n=3이면 약 63.2%, n=30이면 약 9.5%, n=59이면 약 4.95%다(식으로부터 계산한 예). 상관된 반복 샷이나 서로 다른 실패 기구에는 이 간단한 통계 가정이 성립하지 않을 수 있다. 실패 조건별 분모와 반복 구조를 함께 제시한다. 제안 수치이며 산업 요구치가 아니다.

공정 요구 허용오차 δ_req를 실제 제품 허용 미충전 체적, 오류비용, 시간/압력 레버의 판단 분해능으로 미리 정한다. 보편 1 s/5% 등의 승인 규격: not found. \(\Sigma\) 입력 공분산, \(\mathbf J\) 민감도에 대해 \(u_e^2=\mathbf J\Sigma\mathbf J^\top+u_{\rm obs}^2+u_{\rm num}^2\) (독립 관측 및 수치오차 가정, 상관은 공분산 포함). u_e는 예측과 실측 차이의 표준불확도이며 단위는 비교량과 같고, \(U=k u_e\)는 합의한 coverage에 따른 확장 불확도. 근거: GUM JCGM 100:2008 https://doi.org/10.59161/JCGM100-2008E . 독립 관측 기기 오차와 모델 구조 오차를 합쳐 숨기지 않는다.

[판정 제안] \(|e|+U\le\delta_{\rm req}\)일 때만 수치 metric pass, \(|e|-U>\delta_{\rm req}\)이면 fail, 그 사이는 indeterminate. 젤 여유는 별도로 \(M_{\rm low}=\hat M-U_M\) [s]가 사전 지정한 필요한 여유보다 커야 한다. 실제 허용오차 1.0 s, U=0.4 s라고 가정한 예시에서는 0.6 s 이하의 절대오차만 통과 가능. 이 수치는 정책 설명용 산술값. 현장 요구 또는 논문 권장값이 아니다. 정량 가능한 실측이 없으면 pass를 강제하지 않는다. 이 규칙은 GUM을 참고한 우리 위험관리 계약이며 GUM이 특정 판정식을 강제한다는 뜻은 아니다.

## 6. 우리 공통 물리 엔진/TAKT에서 바꿀 것 — 비판에 의해 추가되는 항목만

기존 제안의 모델 ID 및 상태 구조에 아래 사항을 별도 추가하자는 제안이다. 새로운 3D solver를 무조건 모든 샷에 호출할 필요는 없지만 축약 모형으로 판단할 수 없는 경우를 노출해야 한다.

| 변경 계약 | 필요한 상태/진단 | 반증 이유 |
|---|---|---|
| 재료 모델 provenance | lot, storage, α 정의와 시험 모드, α_g^fit 및 α_g^obs, E/A covariance, 실제 T·전단 도메인 | 계수 보상과 DSC/DEA 차이 |
| 유동망 유효성 | min_gap, filler CDF 및 기준, slip_calibration, vent topology, capillary diagnostics | 좁은 유로의 슬립과 막힘, 반대 방향의 오차 |
| 분리된 사건 | gel_local, path_blocked, front_arrival, air_trapped, air_escaped, fill_complete, void_at_end | 국소 겔은 전체 미충전과 같지 않고 포획은 영구 void가 아님 |
| 계측 모델 | actual_transfer_mode, t_stop/t_flowstop/t_image, actual temperature, p_absolute, raw log hash | short-shot 기준 정답 오류 방지 |
| 검증 | test_recipe_id, calibration_split, heldout_shot_id, target units, uncertainty, dt convergence, false-pass denominator | 수치 사건 충돌·누설·부정적 결과 은폐 방지 |
| 출력 | filled_geometrically / short_shot / gel_block / pressure_limited / vent_limited / filler_clog_risk / indeterminate / out_of_domain 및 별도 quality_verdict | 충전, 젤화, 수율을 하나의 boolean으로 축약하지 않음 |

[제안] 최소 합격 절차: (1) 데이터 누락 및 단위 검사, (2) 고정 물성의 독립 열/유변 홀드아웃, (3) 단일 유로 no-slip vs slip 도전, (4) 분기·배기·필러 도전, (5) 실제 실패 샷에 대한 false pass 측정, (6) 승인 범위 밖 자동 보류. 추가 물리항을 피팅만으로 넣고 검증했다고 하지 않는다. 데이터가 없는 복잡 형상에서는 경제적 추천을 유보하고 필요한 계측을 사용자에게 보여주는 것이 제안 정책이다. 문헌 연결은 아래 최종 표를 따른다.

## 7. 조사 제한 및 판정

- 기존 S116 원문 및 출처 목록을 직접 확인했다. 새 출처를 중심으로 조사하고 기본식/표준 중 일부만 비판의 기준으로 재사용했다.
- Roellig 2009, Yoshii 2006, Chen 2022의 공개 초록/기관 서지를 확인했지만 전문 그림과 원시 표는 확보하지 못했다. 따라서 그 결과의 정량 재현 또는 개선율을 주장하지 않는다.
- Tamil 2012, Hu 2025는 공개 전문 및 일부 PDF 화면을 확인했다. Hsieh & Su 1992는 공개 사본의 본문·표 텍스트 및 발행처 초록을 대조했으나 해당 PDF 화면 호출은 실패했다. Kawaguchi 2002의 전문 및 MDPI 일부 재열기도 접근 제한. 기기 교정 및 원시 로그는 위 표에 not found로 표시하였다. 새 데이터 파일의 디지털화/피팅은 수행하지 않았다.
- 실제 동일 EMC 전체 공정의 독립 반복검증, 정식 실패율 및 생산 현장의 승인 허용치: not found. 반례 논문이 우리 코드가 이미 실패했다는 의미는 아니다. 제시한 수식 도출, 소프트웨어 반례 숫자, 신규 실험의 조건·판정 계약은 요청에 따라 별도 가정으로 작성한 제안이다.
- 최종 판정: 기본 KS–CCM/유동저항망 **조건부 구현 후보 유지**. 무조건적 충전 성공 판정, 보편 계수 기본값, 완전 충전으로부터의 품질 자동 승인, 동일 공개 데이터에 대한 실측 정확도 인정은 **보류**. 실제 홀드아웃은 미실행이다.

## 8. 이 관점이 우리 사례에서 바꾸는 것 → 출처

| ID | 변경/권고 | 출처 URL |
|---|---|---|
| C-R01 | 모델 보정 실패를 물성의 잘못으로만 돌리지 말고 진공·필러·기포·중단 후 유동을 검증 | https://doi.org/10.1109/ESIME.2009.4938462 |
| C-R02 | DSC에서 젤을 찾거나 겔에서 경화 ODE를 중단하지 말고 독립 겔/유리화 관측 분리 | https://doi.org/10.1002/app.1992.070440118 ; https://doi.org/10.1122/1.549853 |
| C-R03 | 다중 온도 프로그램, 온도 실측, 계수 보상·외삽 검사 | https://doi.org/10.1016/j.tca.2011.03.034 ; https://doi.org/10.1016/j.tca.2014.05.036 ; https://doi.org/10.1016/S0040-6031(02)00053-9 |
| C-R04 | 좁은 간격의 no-slip 실패를 별도 실험하고 슬립을 유효 점도로 영구 흡수하지 않음 | https://doi.org/10.4325/seikeikakou.18.362 |
| C-R05 | 필러 CDF와 병목 간격 비를 저장하고 입자 막힘 경고를 젤과 구분 | https://doi.org/10.4164/sptj.39.870 ; https://doi.org/10.1109/TCPMT.2021.3129886 |
| C-R06 | 압력/속도 제어 모드 분리, 모세관과 국소 공기압 및 배기 연결 포함 | https://doi.org/10.32604/cmc.2025.065330 ; https://doi.org/10.4071/imaps.319 |
| C-R07 | 공기 포획 즉시 영구 불량 판정 금지, 배기·압축·탈출을 분리 | https://doi.org/10.1109/IAS62731.2025.11061733 |
| C-R08 | short-shot 사진의 중단/실제정지/촬영 시각과 관측 오류 별도 계측 | https://doi.org/10.1109/ESIME.2009.4938462 ; https://doi.org/10.4071/imaps.319 |
| C-R09 | DEA/DSC 및 lot별 계수를 분리하고 단일 온도·속도 무관 결론의 외삽 금지 | https://doi.org/10.3390/polym16081056 ; https://doi.org/10.3390/polym16111540 ; https://doi.org/10.1109/ECTC.2016.99 |
| C-R10 | 유리화 반례와 모세관/슬립/막힘 도전의 홀드아웃을 먼저 동결하고, 공개 그림만으로 생산 정확도 승인 금지 | https://doi.org/10.1002/app.1992.070440118 ; https://doi.org/10.32604/cmc.2025.065330 ; https://doi.org/10.4325/seikeikakou.18.362 |
| C-R11 | 겔과 충전 사건 순서 수렴, false pass 분모와 사전 허용오차·불확도 계약 적용 | https://doi.org/10.4071/imaps.319 ; https://doi.org/10.59161/JCGM100-2008E |
