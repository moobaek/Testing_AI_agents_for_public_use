---
id: S102-webgpt-adjacent
question_id: S102
domain: semiconductor-processes
source: webgpt-adjacent
title: 회전 도포의 최종 막 두께와 감광액 손실
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — RESIST_COAT 행의 공정 모델·실측 연결 한계
---
# S102 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 스핀코팅 후 건조 레지스트 두께: 인접 산업의 모델 축약, 계측, 식별 및 검증 방법

조사 기준일: 2026-11-29. Deep Research 미사용. 일반 웹 검색으로 2021–2026년의 연구와 기관 문서를 조사하였다.

## 0. 결론: 무엇이 기존 보고서에서 달라지는가

기존 일반 보고서(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S102/webgpt.md, 읽은 blob SHA 81ef760a76b7604066975eb454a031479cf33eec)는 Meyerhofer의 점성 유출–용매 증발 결합식, 독립 물성의 필요성, ma-P/AZ 사례, 반경 프로파일 및 사전 동결 시험을 이미 다루었다. 본 보고서는 이를 다시 정리하는 대신 광학 기록 매체·디스플레이, 유기/페로브스카이트 태양전지, 배터리 전극, 의료 기계론 모델, 통계 및 자율 실험 분야의 증거로 기존 설계를 재판정한다.

**권고:** 기존 두 성분 상태모델을 유지하되, 공정 종료를 시계가 아닌 재료 상태로도 판정할 수 있게 하고, 기상 물질전달·막 내부 수송 저항·공간 불균일을 각각 선택 가능한 확장으로 분리하라. 그리고 최종 두께만으로 물성들을 동시에 추정하지 말고 독립 계측, 식별성 시험, 공간 및 시간 관측, 용도별 검증 계약을 모델 라이브러리의 필수 항목으로 만들라.

| 이웃 분야 | 실제로 확인한 발전 | 우리에게 주는 새로운 결정 |
|---|---|---|
| 광학·디스플레이 | 원형/직사각형 기판에서 증발 억제 대조 실험(2021), UV 경화막의 반경 두께와 에지 범위(2022) | 형상 효과를 단순 회전수 보정으로 숨기지 않는다. https://doi.org/10.3390/coatings11111322 ; https://doi.org/10.3390/coatings12050698 |
| 태양전지 | 실시간 광학 관측으로 재료 상태에 따라 공정 동작을 발동(2024) | 이벤트 종료/제어와 물리 상태를 연결하되 센서 오차·지연을 별도 모델링한다. https://doi.org/10.1039/D3TC04361D |
| 배터리 | 막 내부 저항의 유효성 비교(2021), 장비 간 전달을 위한 물리적 구동력 비교(2026) | 점도·확산·물질전달 계수를 장비 설정값과 구분하고 내부저항 모델을 필요시에만 승격한다. https://doi.org/10.1002/ente.202100013 ; https://doi.org/10.1002/batt.202500845 |
| 전면 광학 계측 | 2025년 순수 용매의 회전 중 전면 두께 지도 | 평균 두께 외에 공간 잔차·시간 잔차를 저장한다. https://doi.org/10.1016/j.optlaseng.2024.108692 |
| 의료·항공·통계 | 2023–2024년 위험도 기반 모델 신뢰성 지침, 기계론 모델 식별성, conformal prediction | 정확도 승인 범위와 불확도/보류를 명시한다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-in-medical-device-submissions ; https://standards.nasa.gov/node/263 ; https://doi.org/10.1152/ajpheart.00766.2023 ; https://doi.org/10.1561/2200000101 |

이 글의 판정 표기: **확립(조건부)** = 지배식에서 유도되거나 해당 논문에서 실험적으로 관측; **관행** = 계측·모델 검증 실무 또는 기관의 지침; **제한/논쟁** = 특정 물성이나 경계에서만 성립하거나 관측과 해석이 다름; **제안** = TAKT/공통 물리 엔진용 설계 판단; **not found** = 이번 공개 자료 검색에서 요구에 맞는 증거 미확보이며 부존재를 뜻하지 않는다.

가정: 대상은 비반응성 평탄 실리콘 웨이퍼의 스핀코팅이고, 실제 포토레지스트의 종류·로트·고형분·장비는 아직 지정되지 않았다. 소프트베이크, 노광, 현상은 별도 공정이다. 이산 공장 틱 안에 물리 서브스텝을 둘 수 있다고 가정한다. 아래 수치 중 별도로 제안이라 표시한 값은 실험 설계용이지 물성의 실측값이나 양산 기준이 아니다.

## 1. (a) 다른 산업에서 배우는 공정 경계 및 독립 계측

### 1.1 공정 설정과 상태를 분리한다

[확립, 해당 실험] Biberger, Spies, Schötz, Kahle, Leupold, Moos, Grüninger, Köhler, Panzer (2024), Journal of Materials Chemistry C 12, 6415–6422는 페로브스카이트 전구체막에서 광학 간섭으로 막 두께를 추적하고 조건에 도달하면 자동으로 다음 동작을 발동시켰다. 실제 비교에는 1250, 1500, 1750, 2000 rpm, DMF의 1.2 M 전구체와 유리 기판, 2 µm 목표 전구체막, 시간 기반 대조군 12 s, 교대 흡수/PL 취득 프레임률 15 Hz, 적어도 조건당 두 번의 코팅 및 100°C 10분 어닐링이 포함된다. 출처: 본문 §§2–3, Experimental details, Figs. 2–5, https://pubs.rsc.org/en/content/articlehtml/2024/tc/d3tc04361d .

[제안] 이 실험의 이전 대상은 페로브스카이트 화학 자체가 아니라 '측정된 내부 상태에 의해 공정 단계를 전환하는 방식'이다. 레지스트에 antisolvent나 2 µm 목표값을 적용하지 않는다. 실제 스핀 종료 두께와 무용매 등가 두께, 냉각 후 베이크 두께를 별도 품질 특성으로 둔다. 모델의 경계는 계측 가능한 완전 펼침 직후부터 실제 감속 및 사전 지정된 대기 시점까지; 분사/젖음 모델은 앞 단계로 결합한다. 기존 일반 보고서의 정의와 호환되도록 한다.

[관행/제안] 설비 제어값(setpoint)과 실제 물리 입력, 관측 모델을 다음과 같이 분리한다. 방법의 사례는 위 Biberger 연구, 후술할 Atkinson–Howse 연구 및 배터리 공정 확대 연구이며, 각 수치/센서 계약 자체는 프로젝트 제안이다.

| 입력/관측 | 단위와 분모 | 독립 계측 계약 | 이웃 분야의 근거와 이전 한계 |
|---|---|---|---|
| 실제 회전수 N(t), ω(t)=2πN/60 | rpm, rad/s | 타코미터/엔코더 및 타임스탬프; 램프, 본회전, 감속·정지 포함. 설정값과 별도 저장 | 전구체막의 회전속도 비교 https://doi.org/10.1039/D3TC04361D |
| 동적 점도 μ(c,T,전단률), 밀도 ρ | Pa·s, kg/m³ | 별도 용액 시료의 온도·농도·전단률 스윕, 밀도 측정. 동점도 ν=μ/ρ [m²/s] | 광학 경화수지의 물성별 대조 https://doi.org/10.3390/coatings12050698 ; 일반 보고서 계측 기준 ASTM D2196 https://store.astm.org/standards/d2196 |
| 용매 질량분율 w_v=m_v/(m_s+m_v) | kg/kg, 초기 용액 또는 해당 시각 액막 총질량 분모 | 비반응성 이성분에서는 독립 중량법, 다성분은 성분별 분석; 완전히 건조한 기준 질량의 정의부터 확정 | 전극 건조 중 질량/잔류량의 동시 계측 예 https://doi.org/10.1002/ente.202200671 ; 이 방법이 모든 레지스트의 성분별 분석을 대체하지 않음 |
| 공급량 V_disp=Δm/ρ | m³ 또는 mL/wafer | 노즐 실제 분사량 중량 검정; 펼침 직후 잔류량과 유출량 분리; 노즐 분사 위치·시간 기록 | 정량 펌프로 중심 공급한 광학 디스크 실험 https://doi.org/10.3390/coatings12050698 |
| 기상 온도 T_g, 기상 용매 농도 C_g, 배기 Q_g | K, kg/m³, m³/s | 밀폐 여부, 배기 유량·용매 농도·실제 온도 이력; 같은 RPM에서 기상 조건을 대조 | 코팅 챔버 내 용매 증발 억제 대조 https://doi.org/10.3390/coatings11111322 ; 건조기 가스-막 결합 https://doi.org/10.1002/batt.202500845 |
| 젖은 막 h(r,θ,t), 종료 h_spin, 잔류 용매 | m, 최종 보고는 nm; 용매 질량분율 kg/kg | 시간분해 광학 간섭, 고정 좌표 두께 지도, 독립 건조 질량 또는 별도 용매 분석. 베이크 시점 명시 | 광학 실시간 추적 https://doi.org/10.1039/D3TC04361D ; 회전 중 전면 지도 https://doi.org/10.1016/j.optlaseng.2024.108692 |

질량분율과 체적분율은 동일하지 않다. 체적 가산, 이성분, 일정한 성분 밀도라는 가정하에 $c=(m_s/\rho_s)/(m_s/\rho_s+m_v/\rho_v)$ 이다. $m_s,m_v$ [kg]는 비휘발성 성분·용매 질량, $\rho_s,\rho_v$ [kg/m³]는 각각 밀도, $c$는 고형분 체적분율이다. 이 정의 기반 환산은 기존 보고서(위 GitHub URL)와 동일하며, 혼합 체적 변화·화학 반응이 있으면 별도 측정이 필요하다.

### 1.2 동적 광학 계측을 도입할 때의 주의

Atkinson, Howse (2025; online 2024-11-15), Optics and Lasers in Engineering 184, 108692는 백색광 스트로보 영상과 중심 단색 반사율을 결합하여 순수 xylene 및 butyl acetate의 3인치 웨이퍼 두께 지도를 복원했다. 연구에서 보고한 색상-두께 대응 오차는 100 nm–2 µm에서 5% 미만, 전면 관찰의 최소 횡방향 분해능은 315 µm이다. 이는 해당 광학 구성/순수 용매에 관한 값이며 건조 레지스트 표준불확도나 300 mm 웨이퍼 실증이 아니다. 원문 https://doi.org/10.1016/j.optlaseng.2024.108692 ; 공개 출판본 https://eprints.whiterose.ac.uk/224533/1/1-s2.0-S0143816624006705-main.pdf .

[제안] 단색 정상입사 간섭의 기본 관측식은 $\phi=4\pi n h/\lambda+\phi_0$로 둘 수 있다. $\phi,\phi_0$ [rad]는 간섭 위상과 경계 위상, $n$은 굴절률, $h,\lambda$ [m]는 기하 두께와 진공 파장이다. 한 파장 위상 변화만으로 $n(c,T)$와 $h$를 별개 식별할 수 없으므로 광학 모델에 농도별 굴절률을 두고 건조 기준 두께로 앵커링해야 한다. 이 관측식은 정상입사 단일층의 광로 차로부터 유도한 설명용 근사이다. 실제 광학 모델의 조건과 색 대응 한계는 Atkinson–Howse §2, Biberger 등의 Eq. (1)–(2)를 참조한다. https://doi.org/10.1016/j.optlaseng.2024.108692 ; https://doi.org/10.1039/D3TC04361D .

센서 측정모델은 $y_k=\mathcal H(x(t_k-\ell),\theta_{opt})+b+\epsilon_k$로 별도 정의한다. $x$는 물리 상태, $t_k$ [s]는 타임스탬프, $\ell$ [s]는 지연, $\theta_{opt}$는 광학 상수, $b,\epsilon_k$는 nm 단위의 편향 및 잡음(두께 환산 관측일 때)이다. 따라서 센서 노이즈가 물리적 두께 변화로 오해되지 않게 한다. Biberger 등의 연속 관측 조건과 잡음 억제 방식은 참고하되 이 식 및 계측 계약은 본 연구의 설계이다.

## 2. (b) 배터리 건조 분야로부터의 물리 모델 확장

### 2.1 기본 모델은 교체하지 않는다

기존 보고서의 Meyerhofer/Emslie 구조(https://doi.org/10.1063/1.325357 ; https://doi.org/10.1063/1.1723300)는 이 글의 기준선으로만 사용한다. 완전 혼합·평탄·완전 젖음의 가정 하에서 $S,L$ [m]를 고형분·용매 등가 두께, $h=S+L$, $c=S/h$, $F=2\omega^2 h^3/(3\nu)$ [m/s], $E=J_v/\rho_v$ [m/s]라 두면

$$
\dot S=-cF,\qquad \dot L=-(1-c)F-E.
$$

$J_v$ [kg/(m² s)]는 용매 증발 질량유속이다. 균일 조건에서 점성 유출 대 증발의 경쟁비 $\Pi=F/E$ (양쪽이 양수인 경우)는 시간에 따라 변한다. $E$가 0이면 점성 유출만 별도 처리하고, $F=0$이면 증발만 처리한다. $\Pi=1$은 두 두께 감소율이 같은 순간이지 겔화나 완전 건조의 증명이 아니다. 이 비 및 아래 무차원 진단은 기존 지배식에서 유도한 프로젝트용 정의이다.

### 2.2 열·기상·막 내부 수송을 구분하는 방법

Kumberg, Baunach, Eser, Altvater, Scharfer, Schabel (2021), Energy Technology 9, 2100013은 배터리 전극에서 막이 두꺼워질 때 선형 건조 모델이 실패하는 이유를 조사하였다. 내부 저항을 무시한 모델과 건조 전선을 추가한 모델을 실험과 비교하고 현미경으로 모세관이 비는 시점을 관측하였다. 실험은 기공 구조가 있는 전극에 대한 것이어서 레지스트에 모세관 건조 전선을 그대로 적용할 수 없다. 다만 내부 저항 생략 가능성을 독립 시험으로 확인하고 막 두께가 커질 때 다른 모델로 바꾸는 원리는 이전할 수 있다. 출처: https://doi.org/10.1002/ente.202100013 , §§3–4, Figs. 8–10, Table 6.

[제안/유도] 레지스트의 내부 농도 구배를 축약하기 위해, 단일 용매·등온에서 액막의 내부 수송 저항과 기상 저항을 직렬로 연결하는 후보를 만든다. 계면 평형을 좁은 농도 범위에서 선형화하여 $C_{g,i}=H C_{l,i}$라 두면,

$$
J_v=\frac{H C_{l,b}-C_{g,b}}{1/k_g+H\delta_l/D_l}.
$$

$C_{l,b},C_{l,i},C_{g,b},C_{g,i}$ [kg/m³]는 각각 액상 벌크·계면, 기상 벌크·계면 용매 농도(각 상의 부피 기준); $H$는 이 국소 농도 정의에서 무차원 평형 기울기/분배계수; $k_g$ [m/s]는 기상 물질전달계수; $\delta_l$ [m]는 대표 액상 수송 길이; $D_l$ [m²/s]는 용매의 액상 유효 확산계수이다. 두 항의 단위는 s/m이고 $J_v$는 kg/(m² s). 식은 $J_v=k_g(HC_{l,i}-C_{g,b})=D_l(C_{l,b}-C_{l,i})/\delta_l$를 풀어 얻었다. 비선형 활동도, 다중 용매, 온도 구배에서는 국소 선형식 대신 적절한 계면 평형과 성분별 수송을 사용해야 한다. 이 직렬식은 전극 논문의 그대로의 공식이 아니라 그 연구의 내부저항 모델링 전략과 기존 스핀 증발식을 결합한 가설이다. 근거 https://doi.org/10.1002/ente.202100013 ; https://doi.org/10.1002/batt.202500845 ; 기존 기상 모델 https://doi.org/10.1002/eng2.12390 .

진단 지표:

$$
B_m=\frac{k_g H\delta_l}{D_l},\quad
Pe_e=\frac{E h}{D_l},\quad
\tau_D=\frac{h^2}{D_l},\quad \tau_E=\frac{h}{E}.
$$

$B_m$은 직렬 저항에서 내부/기상 저항 비, $Pe_e=\tau_D/\tau_E$는 두께방향 확산 대비 증발에 의한 변화 시간비이며 둘 다 무차원이다. $\tau_D,\tau_E$ [s]. $B_m\ll1$이라면 이 근사의 내부 저항은 작고, $B_m$이 커질 때 내부 저항을 고려해야 한다. $Pe_e$가 크면 잘 혼합된 막이라는 가정의 적합성을 추가 실험해야 한다. 범용 임계값(예: 0.1을 모든 레지스트 합격 기준으로 지정): **not found**. 수치 경계는 유효한 물성·시간 이력과 측정된 잔차를 이용해 정한다. 참고: 배터리의 Biot 수 및 두께 의존 저항 검증 https://doi.org/10.1002/ente.202100013 .

[제안] 장비 공동 모델이 필요할 때에는 막 하나의 증발량과 챔버의 물질수지를 연결한다.

$$
V_g\dot C_{g,b}=Q_{in}C_{in}-Q_{out}C_{g,b}+A J_v-J_{wall}.
$$

$V_g$ [m³]는 혼합 기상 체적, $Q$ [m³/s]는 기체 유량, $C$ [kg/m³]는 기체 내 용매 농도, $A$ [m²]는 증발 면적, $J_{wall}$ [kg/s]는 벽 응축·흡착 등 별도 손실률. 균일 기상 혼합·고정 체적 가정의 질량수지이며 음의 용매량을 허용하지 않는다. $Q_{in}$과 $Q_{out}$의 차이로 기체 압력·체적이 변하는 경우는 별도 상태 필요. 원리는 von Horstig 등의 공기-건조 결합에서 이전, 상세 방정식은 이 글에서 제안한다. https://doi.org/10.1002/batt.202500845 .

막 온도가 독립 관측 가능하고 증발냉각의 영향이 확인되면 단위면적 에너지 수지를 추가한다.

$$
C_A\dot T_f=\alpha_g(T_g-T_f)+U_s(T_s-T_f)-J_v\Delta H_v.
$$

$C_A$ [J/(m² K)]는 막/포함하기로 결정한 열용량, $\alpha_g,U_s$ [W/(m² K)]는 기상 및 기판 유효 열전달계수, $T_f,T_g,T_s$ [K]는 막·기상·기판 온도, $\Delta H_v$ [J/kg]는 증발잠열. 흐르는 용액의 엔탈피 수송, 반응열, 복사열이 중요한 조건에서 이 단순식은 불충분하다. 배터리 연구의 결합 열·질량전달 사례 https://doi.org/10.1002/ente.202100013 ; https://doi.org/10.1002/batt.202500845 .

### 2.3 실제 산업 사례로 본 모델 승격

2021년 배터리 논문 Table 6은 평형 용매량을 기준으로 제거 가능한 용매의 99%가 제거되는 시간을 비교한다. 아래는 연구표의 일부 값, 마지막 열은 해당 값으로 계산한 상대오차 $(t_{pred}-t_{obs})/t_{obs}$ ×100이다. 출처: https://doi.org/10.1002/ente.202100013 .

| 건조 전극 면적당 질량 (g/m²) | 실측 건조시간 (s) | 선형 모델 (s) | 건조전선 모델, median α (s) | 선형 모델 오차 (계산, %) |
|---|---:|---:|---:|---:|
| 72±5 | 94 | 94 | 102 | 0.0 |
| 160±12 | 203 | 168 | 198 | -17.2 |
| 201±1 | 257 | 214 | 260 | -16.7 |
| 278±10 | 389 | 302 | 378 | -22.4 |

[확립, 해당 자료] 이 비교에서는 단순 모델이 낮은 면적당 질량에 잘 맞지만 두꺼운 전극에서 체계적으로 건조시간을 과소 예측한다. 고형분 형상/기공 구조가 다른 레지스트에서 위 72 g/m² 등을 승격 경계로 쓰는 것은 금지한다. 이는 '복잡도 승격이 실제 관측에 의해 정당화되어야 한다'는 방법의 실증이다.

[제안] 0D 두 상태 모델 → 0D+내부저항 → 반경 보존형 고리 모델 → 반경 및 깊이 방향 또는 전문 솔버 순으로 승격한다. 내부저항과 반경 공간 해상도는 독립적인 확장이므로 어느 것을 먼저 추가할지는 잔차 형태에 따라 선택한다. 공장 틱이 길어도 실제 회전수 이력·상전이 이벤트에서 적분 경계를 나누고, 시간 간격을 반으로 줄였을 때 각 관측의 수치 차이가 사전 할당 오차 예산 이하인지 확인한다. 양수 보존 적분 및 비휘발성 성분·용매 각각의 유입/유출 장부를 유지한다. 이 설계는 위 배터리 모델 비교와 NASA 모델 수명주기 검증 원칙을 적용한 제안이다. https://doi.org/10.1002/ente.202100013 ; https://standards.nasa.gov/node/263 .

## 3. (c) 2021–2026년 측정된 물성 및 계수의 의미

### 3.1 출판값을 같은 종류의 계수로 혼동하지 않는다

| 연구·조건 | 보고된 값 및 단위 | 계수 출처/유효 범위 | 레지스트 이전 판정 |
|---|---|---|---|
| Heesung Park (2022), Coatings 12, 698; UV 경화 수지, polycarbonate disk | 동적 점도 1.3, 3, 5 Pa·s, 밀도 1230, 1230, 1260 kg/m³, 표면장력 0.0382, 0.0398, 0.037 N/m (각 수지 순서); 지름 32, 50.8, 120 mm, 1000–3000 rpm, 회전 20 s | Table 1, §2; 물성 표의 측정기·온도별 교정 상세는 not found. https://doi.org/10.3390/coatings12050698 | 물성·기하 조건을 명시하는 방식만 채택. UV 경화막 점도를 용매 레지스트에 복사하지 않음 |
| 동일 Park 연구 | 평균 두께 18.7–146 µm; 무차원 경험식 $h_{ave}/R=0.02(\nu/(\omega R^2))^{0.55}$ | Fig. 6, Eq. (1); 관측 기반 회귀, 독립 물성 계수가 아님. https://doi.org/10.3390/coatings12050698 | 얇은 증발 레지스트 법칙으로 대체 금지 |
| Biberger 등 (2024), 전구체/DMF | 2000 rpm에서 0.21 s⁻¹, 1250 rpm에서 0.15 s⁻¹의 solvent evaporation rate constant | §3 및 ESI Fig. S2의 피팅; 농도·증발 이력의 유효 계수. https://doi.org/10.1039/D3TC04361D | s⁻¹ 계수를 두께 감소율 m/s 또는 $E/\sqrt{\omega}$로 사용 금지 |
| Shiratori 등 (2025), Langmuir 41, 21010–21020, epoxy resin/diglyme | 보고한 임계 Marangoni 수 범위 90–160 (무차원); 50·75 rpm에서의 파형 감쇠 연구 | 실험 감쇠시점과 시뮬레이션의 Ma를 대응한 역추정. https://doi.org/10.1021/acs.langmuir.5c02722 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12356077/ | 레지스트 스트리에이션 경보 연구의 참고만; 임계 수치를 공통 상수로 채택 금지 |
| von Horstig, Borho, Mohacsi, Scharfer, Michalowski, Schabel, Kwade (2026), Batteries & Supercaps 9, e202500845 | 실험실 건조기 조절 가능 열전달계수 약 20–120 W/(m² K), 공기 온도 20–150°C | §2.1.2 장비 조절 범위; Table 4 pilot 평균 열전달계수는 막 온도 이력에 맞춘 값. https://doi.org/10.1002/batt.202500845 | 동일 RPM·팬 비율보다 전달계수를 비교하는 방법만 이전. 물질전달계수나 코터 열전달계수로 그대로 사용 금지 |

[제한] Park의 원문은 viscosity 표를 제공하지만 독립 레오미터의 교정 자료 및 로트별 반복 불확도를 이번 조사에서 찾지 못했다. Biberger의 s⁻¹ 계수 역시 용매 증발의 직접 질량 유속과 동등하지 않다. Shiratori의 초록 범위는 모델을 통한 추정으로, 감쇠 개시와 발생 개시의 임계값이 같다는 보편적 증명은 아니다. 각 논문 URL은 위 표와 같다.

### 3.2 2026년 장비 간 공정 이전: 설정값을 복사하지 말 것

von Horstig 등은 물 기반 흑연계 음극의 실험실 건조 및 Mathis/Kroenert 파일럿 건조기에서 가스 상태와 막 건조를 결합하였다. Table 4의 일부(실제 온도·팬 설정·평균 대류 열전달계수·측정 및 모사 건조유속)를 추려 보면 다음과 같다. 원문 https://publikationen.bibliothek.kit.edu/1000192767/180046163 , Table 4, 논문 p.11; DOI https://doi.org/10.1002/batt.202500845 .

| 장비 | 실제 공기 온도 (°C) | 팬 설정 | 평균 α (W/(m² K)) | 실측 건조유속 (g/(m² s)) | 모사 유속 (같은 단위) |
|---|---:|---|---:|---:|---:|
| Mathis | 38 | 1500 rpm | 73 | 0.752 | 0.800 |
| Mathis | 38 | 2500 rpm | 106 | 1.069 | 1.054 |
| Kroenert | 40 | 60% | 53 | 0.675 | 0.670 |
| Kroenert | 40 | 100% | 74 | 0.866 | 0.854 |

[확립, 해당 연구] 팬 설정 단위부터 서로 다르며, 저자들은 온도·습도·전달계수로 설명한다. 단일 평균 α는 막 온도 이력에 맞춘 유효 계수이므로 완전히 독립 측정된 물성으로 간주하면 안 된다. [제안] 스핀코터 A/B에서 같은 회전수와 레지스트라도 기상 배출 조건을 별도 저장하고, 순수 용매 및 조성별 질량 손실 계측으로 코터별 $k_g$ 또는 $E$를 먼저 동결한다. 그 후 두께 예측에 사용하는 구조로 한다. 두께를 보고 배기 계수를 다시 맞췄다면 '보정'이지 '독립 검증'이 아니다.

### 3.3 공간 불균일 및 적용 영역

광학 디스크 연구 Park (2022)는 $Ek=\nu/(\omega R^2)$를 사용하여 막 두께 및 변동을 분석하였다. Eq. (2) 이후 에지 범위의 회귀는 특정 자료에 대한 것으로, 원문에 명시된 무차원 범위는 $Ek=9.38\times10^{-4}$–$1.48\times10^{-2}$, $We=1.38\times10^{-6}$–$6.92\times10^{-4}$, $Re=1.51\times10^{-5}$–$2.30\times10^{-4}$이다. 논문의 국소 정의는 $We=\sigma/(\rho\omega^2r'^3)$, $Re=Q/(r'\nu)$, $Ek=\nu/(\omega r'^2)$이다(원문 $We$는 흔히 쓰는 관성/표면장력 비의 역형식). $\sigma$ [N/m] 표면장력, $\rho$ [kg/m³] 밀도, $\nu$ [m²/s] 동점도, $r'$ [m] 에지 상승 시작 위치, $Q$ [m³/s] 체적유량. 여기서는 원문 기호의 정의를 그대로 따르며 다른 문헌의 Weber 정의와 자동 비교하지 않는다. 출처 https://doi.org/10.3390/coatings12050698 . 논문 스스로 불안정성 및 반경 의존성 해석에 제한을 남긴다.

Shiratori, Tanikawa, Kamon, Ueda, Kuroiwa, Nagano, Shimano (2025), Langmuir 41, 21010–21020은 epoxy/diglyme에서 스트리에이션이 생겼다가 사라지는 현상을 광학 시공간 관측과 짧은 시간 Fourier 분석으로 조사했다. Fig. 2의 50 rpm, 75 rpm은 동일한 회전수에서도 시간에 따른 파형 관측이 필요한 이유를 제공한다. 저자들이 제시한 Ma 임계값은 모델에 의한 추정이고 추가 물성·회전률 의존 연구가 필요하다. 출처 https://doi.org/10.1021/acs.langmuir.5c02722 .

[제안] 원형 웨이퍼에서 반경 평균만으로는 방사형 줄무늬를 식별할 수 없다. 각도 방향 편차를 다음처럼 별개 출력으로 둔다.

$$
\bar h_\theta(r)=\frac{1}{2\pi}\int_0^{2\pi}h(r,\theta)d\theta,\qquad
a_\theta(r)=\sqrt{\frac{1}{2\pi}\int_0^{2\pi}(h(r,\theta)-\bar h_\theta(r))^2d\theta}.
$$

$h,\bar h_\theta,a_\theta$는 m 또는 nm, $\theta$ [rad], 분모 $2\pi$는 원주 각도. 평균 모델의 $a_\theta$ 출력은 0으로 허위 예측하지 말고 'unsupported'로 반환한다. 국소적인 줄무늬의 실험 근거는 위 Shiratori 연구이고, 이 metric 자체는 본 보고서 제안이다.

평탄/완전 젖음, 혼합막, 기상 혼합, Newtonian, 광학 관측 가능 범위 등 가정의 어느 것이 위반되는지 상태별로 기록해야 한다. 실제 DUV 레지스트의 $\mu(c,T,\dot\gamma)$, $D_l(c,T)$, $H(c,T)$, $k_g(\omega,Q_g)$, $\sigma(c,T)$의 독립 측정 전 범위, 겔화 임계 농도, 실제 장비의 열전달계수·정지시 증발계수: 이번 인접 분야 조사에서 **not found**. 그러므로 위 수치를 레지스트 기본 계수로 승격하지 않는다.

## 4. (d) 새롭게 찾은 다중 회전수의 공간·시간 프로파일

기존 보고서의 Gómez-Méndez 2020 및 Chen/Cheng SU-8 사례는 반복하지 않는다. 아래는 그 보고서의 URL 목록에 없던 새로운 근거이다.

### 4.1 A1: 실제 레지스트, 원형/직사각형 디스플레이·광학 기판 비교

Ying Yan, Jiarun Li, Qiuyu Liu, Ping Zhou (2021), Coatings 11, 1322, Evaporation Effect on Thickness Distribution for Spin-Coated Films on Rectangular and Circular Substrates. 공개 원문 https://www.mdpi.com/2079-6412/11/11/1322 ; DOI https://doi.org/10.3390/coatings11111322 ; 공개 원문 사본 https://www.researchgate.net/publication/355851108_Evaporation_Effect_on_Thickness_Distribution_for_Spin-Coated_Films_on_Rectangular_and_Circular_Substrates .

- §2.3, Fig. 3: Rzj-304-10 양성 레지스트, 6인치 원형 Si 및 120×80×0.625 mm 직사각형 기판, KW-4B 코터, OEM-MAP 두께 측정기. 원형은 반경 10 mm 간격과 외곽 1 mm 간격으로 스캔했다.
- §3.2, Fig. 5: 1000, 2000, 3000, 4000, 5000 rpm에서 기판별 중앙부 평균 두께 비교. 3개 실험 그룹과 데이터의 표준편차를 오차막대로 표기. 표준편차는 기기 교정 불확도를 의미하지 않는다.
- §3.3, Fig. 9d: y=0 단면의 프로파일, 두 기판의 저속 및 고속 두께 분포 비교. 본문에서 1000 rpm 원형의 중앙→에지 두께 1354.2→1287.4 nm, 직사각형 1530.8→1422.2 nm를 설명하고, 5000 rpm에서 반경 방향 감소가 덜 뚜렷하다고 보고한다.
- Table 2: 중앙부 평균의 직사각형–원형 차이를 자유 증발과 증발 억제 조건에서 비교한다. 아래는 그 표의 일부이다. 억제 조건은 챔버에 용매를 배치하고 30분 밀폐한 조건이며 실제 포화도는 보증되지 않는다.

| 회전수 rpm | 자유 증발 차이 (nm) | 자유 증발 차이 (%) | 억제 차이 (nm) | 억제 차이 (%) |
|---:|---:|---:|---:|---:|
| 1000 | 93.5 | 6.63 | 28.2 | 2.16 |
| 2000 | 53.4 | 5.34 | 41.7 | 4.74 |
| 3000 | 77.5 | 9.55 | 34.1 | 4.58 |
| 4000 | 47.3 | 6.75 | 30.6 | 5.24 |
| 5000 | 90.7 | 14.7 | 44.3 | 7.98 |

분모는 원형 기판 중앙부 평균 $h_c$, 즉 $100(h_r-h_c)/h_c$ [%]. $h_r$은 직사각형 중앙부 평균. Fig. 9d의 국소 두께와 Table 2의 중앙부 평균은 서로 다른 통계량이라 직접 대체하지 않는다. 출처: 동일 논문 Table 2 및 Fig. 9d, https://doi.org/10.3390/coatings11111322 .

[확립] 이 논문의 실험에서 증발 억제 후 기판 간 차이가 감소했다. [제한] 증발을 생략한 수치 계산은 해석해 비교에서 적합하더라도 실제 형상별 차이를 설명하지 못했다. 저자의 국소 압력 및 증발 설명은 특정 장비/형상에서의 해석이다. 이 결과가 모든 원형 웨이퍼의 반경 불균일을 일반적으로 정량 예측한다는 뜻은 아니다.

원시 반경별 수치 CSV 또는 완전한 표: **not found**. 원문 Data Availability Statement는 데이터 공유 해당 없음으로 표기한다. OEM-MAP 해당 장비의 교정 표준불확도, 실제 $N(t)$, 독립 농도별 물성, 분사·감속·베이크의 완전한 이력: **not found**. 그러므로 이 자료는 공간 경향 및 대조 조건 벤치마크로 등록하되 정량 blind 합격에는 사용할 수 없다.

### 4.2 A2: 비휘발/경화 지배의 광학 기록 매체

Heesung Park (2022), Coatings 12, 698. 공개 원문 https://www.mdpi.com/2079-6412/12/5/698 ; DOI https://doi.org/10.3390/coatings12050698 .

§2 및 Table 1, Figs. 3–5는 32/50.8/120 mm 디스크, 1000/2000/3000 rpm, 20초 회전 후 UV 경화한 수지의 반경 두께 분포를 비교한다. 물성 및 공급 질량은 Table 1에 있다. 원문은 VK-X3000을 비접촉 프로파일러로 지칭한다(기기 방식의 논문 내 명칭을 별도 확인 없이 다른 방식으로 정정하지 않음). Fig. 6은 평균 두께 스케일, Figs. 7–8은 변동성 분석이다. 실제 사용 장비의 확장불확도, 각 반경 위치 원시 수치표: **not found**.

이 자료의 중요한 역할은 증발 모델의 보정이 아니라 **점성 유출 및 공간 균일 모델의 실패 대조군**이다. UV 경화로 표면을 고정하는 조건은 용매 제거로 건조된 레지스트와 다르며 18.7–146 µm 평균 두께와 경험식을 DUV 박막에 대입하면 안 된다.

### 4.3 A3: 순수 용매 전면 지도와 영상 기반 동적 벤치마크

Atkinson & Howse (2025), Optics and Lasers in Engineering 184, 108692. 공개 논문 https://eprints.whiterose.ac.uk/id/eprint/224533/ ; PDF https://eprints.whiterose.ac.uk/224533/1/1-s2.0-S0143816624006705-main.pdf ; DOI https://doi.org/10.1016/j.optlaseng.2024.108692 .

Fig. 8은 2500 rpm xylene의 회전 중 두께 지도, Fig. 9는 3인치 웨이퍼에서 2500 rpm xylene 및 butyl acetate, 20×20 mm 절단편에서 2000 rpm xylene의 건조 직전 전면 지도를 비교한다. Fig. 9와 연관된 supplementary heatmap 영상은 출판사 보충자료에서 위치를 찾을 수 있다. 원문은 요청 시 데이터를 제공한다고 밝힌다. 앞서 언급한 5% 미만 두께 대응 오차 및 315 µm 횡분해능은 해당 실험의 성능이지 보편적인 교정 불확도가 아니다. 원시 두께 배열의 공개 다운로드 및 같은 원형 웨이퍼에서 여러 속도의 건조 레지스트 최종막 프로파일: **not found**. 순수 용매는 최종 고형분이 없는 물질이므로 오직 기상 증발/공간 진단 벤치마크로 채택한다. 보충 영상 파일은 개별 다운로드·수치화하지 않았다.

### 4.4 A4: CAD 기반 모델의 반례 — 곡면 코팅

Finn McIntyre, Mathieu Sellier, Shayne Gooch, Volker Nock (2024), European Physical Journal Special Topics 233, 1637–1651. https://doi.org/10.1140/epjs/s11734-024-01153-y ; https://link.springer.com/article/10.1140/epjs/s11734-024-01153-y .

§3.2 및 Figs. 9–11은 구면 위 AZ-1518 코팅의 방향·속도에 따른 두께 및 모사 결과를 비교한다. Fig. 11은 수평 회전축에 관한 150초 회전 조건의 다중 회전수 비교이며, 연구는 중력 배액으로 생기는 불확도를 논의한다. 원형 평면 웨이퍼의 반경 프로파일과는 기하학이 다르다. 이를 CAD로부터 평탄성, 곡률, 회전축 방향을 판정해 모델을 선택해야 한다는 반례로 사용한다. 원시 수치 배열과 기기 교정 불확도는 이번 조사에서 not found.

### 4.5 증거를 등급화한다

| 증거 | 실제 무엇을 검증할 수 있는가 | 검증할 수 없는 것 |
|---|---|---|
| A1 Fig. 9d + Table 2 | 다중 속도에서 형상 및 기상 조건에 따른 공간 경향 | 재료 독립 계수, 계측 불확도, 완전한 입력 이력 기반 blind 오차 |
| A2 Figs. 3–5 | 점성 지배, 공간 파형, 에지 경향의 실패 모드 | 증발 지배 DUV 건조막 |
| A3 Figs. 8–9 | 시간에 따른 순수 용매 공간 패턴 | 고형분 최종막, 동일 기판 다중 속도의 완전한 레지스트 데이터 |
| A4 Figs. 10–11 | CAD/회전축 기하학의 적용 범위 | 평면 웨이퍼의 동일 물성 |
| 기존 보고서의 D1/D2 | 기존 포토레지스트 반경 연구 | 원시 자료 및 교정 불확도 미확보 |

출처는 A1 https://doi.org/10.3390/coatings11111322 ; A2 https://doi.org/10.3390/coatings12050698 ; A3 https://doi.org/10.1016/j.optlaseng.2024.108692 ; A4 https://doi.org/10.1140/epjs/s11734-024-01153-y ; 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S102/webgpt.md .

그림을 좌표화할 경우 plot-digitized, published-table, instrument-raw를 서로 다른 provenance로 저장하고, 원시 그림 해상도·축 스케일·좌표 추출 오차를 남긴다. 그림의 표준편차와 장비 교정의 표준불확도는 다른 항목이다. 이번 조사에서 (d)의 모든 조건(다중 회전수, 레지스트, 반경별 원시 수치, 기기 교정 불확도)을 동시에 만족하는 공개 파일은 **not found**. 그래프를 직접 디지타이징하거나 오차막대의 수치로 환산하지 않았다.

## 5. 통계·의료 기계론 모델: 계수 식별을 적합도와 구분

Colebank, Oomen, Witzenburg, Grosberg, Beard, Husmeier, Olufsen, Chesler (2024), American Journal of Physiology–Heart and Circulatory Physiology 327, H473–H503은 기계론 모델의 structural/practical identifiability를 구분하고, 민감도, Bayesian posterior, profile likelihood 등으로 식별성을 검사하도록 권고한다. https://doi.org/10.1152/ajpheart.00766.2023 ; https://pubmed.ncbi.nlm.nih.gov/38904851/ . 이 지침은 심혈관 영역에서 나온 방법론이며 레지스트에 대한 규정이 아니다.

### 5.1 최종 두께 하나로 동시에 추정할 수 없는 계수

[유도] 기존 보고서의 희석 근사 $h_d\simeq c_0(3\nu_0 E/(2\omega^2))^{1/3}$에서 $E=a\sqrt{\omega}$이면

$$
h_d\simeq c_0(3\nu_0 a/2)^{1/3}\omega^{-1/2}.
$$

로그 미분은 $\partial\ln h_d/\partial\ln c_0=1$, $\partial\ln h_d/\partial\ln\nu_0=1/3$, $\partial\ln h_d/\partial\ln a=1/3$이다. 로그는 기준 단위 대비 비의 로그로 이해한다. 속도만 여러 개 바꾸는 경우, 이 근사 내에서는 $\nu_0$와 $a$의 민감도 열이 동일하다. 따라서 $h_d$ 곡선이 정확히 맞더라도 두 물성을 독립적으로 찾아냈다는 결론은 성립하지 않는다. $c_0$까지 자유롭게 하면 조합만 식별된다. 이는 해당 근사의 구조적 비식별성을 대수로 보인 것이지 모든 동적 모델이 비식별적이라는 주장이 아니다. 기준식 https://doi.org/10.1016/j.ces.2018.01.012 ; 식별 개념 https://doi.org/10.1152/ajpheart.00766.2023 .

[제안] 별도의 회전 점성 실험, 증발 실험, 젖은 막 시간경로, 농도/잔류 용매 및 최종 두께를 조합해 민감도의 공선성을 깨라. 그 뒤에도 식별성이 확보되지 않으면 계수를 합쳐 유효계수로 표기하고 그 예측 용도만 승인한다.

### 5.2 실험 설계 및 profile likelihood

$m$개의 독립 계측량을 $\mathbf y$라 하고, 예측을 $\hat{\mathbf y}(\mathbf p)$, 계수 벡터를 $\mathbf p$라 한다. 단위가 서로 다르므로 양의 계수에 $z_j=\ln(p_j/p_{j,ref})$를 적용하여 무차원화한다. 정규오차 근사에서는

$$
\chi^2(\mathbf z)=(\mathbf y-\hat{\mathbf y})^T\Sigma^{-1}(\mathbf y-\hat{\mathbf y}),\quad
I_z=J^T\Sigma^{-1}J,\quad
J_{ij}=\partial \hat y_i/\partial z_j.
$$

$\Sigma_{ik}$는 관측 오차 공분산(예: 두 두께 관측의 경우 nm²), $J_{ij}$는 관측 $i$와 같은 단위, $I_z,\chi^2$는 무차원이다. $\Sigma$가 정칙이어야 하며 반복 좌표 상관이 있으면 대각 행렬을 임의로 가정하지 않는다. 작은 고유값 및 큰 조건수는 국소적으로 약한 식별 방향을 탐지하는 도구이지 독립 측정의 증명은 아니다. Profile likelihood는 $\chi^2_j(v)=\min_{z:z_j=v}\chi^2(z)$로 계산한다. 신뢰구간 산정에 사용할 통계 가정과 역치 선택은 분석 전에 등록한다. 방법론 근거: Colebank 등 2024, Fig. 4 및 appendix c https://doi.org/10.1152/ajpheart.00766.2023 .

[제안] 다음 계측이 비싼 경우 목적에 따라 실험을 선택한다. 현재 계수 추정의 국소 공분산 개선이 목적이면 후보 실험 $u$에서 $\log\det(I_{old}+I_u+\lambda I)$ 증가량을 비교할 수 있다. $\lambda>0$는 수치적 정칙화용 무차원 수로, 정보를 실제로 얻었다고 오해하지 않도록 비정칙 원행렬의 랭크도 보고한다. 목적이 생산 최적화라면 다음 장의 Bayesian optimization과 구분한다. 이런 실험 선택은 본 프로젝트용 제안이며 특정 레지스트에 검증된 최적 디자인은 not found.

## 6. (e) 자율 실험·제어·통계로 구성하는 held-out 계약

### 6.1 2021–2025년 자율 실험 동향의 의미

Lei, Kirk, Bhattacharya, Pati, Qian, Arroyave, Mallick (2021), npj Computational Materials 7, 194는 고비용 재료 실험의 Bayesian optimization에서 적응적 Bayesian spline/tree 대리모델을 연구하였다. https://www.nature.com/articles/s41524-021-00662-x .

Eguchi, Fukazawa, Kanda, Yamamoto, Miyake, Murakami (2025), EES Solar 1, 320–330은 자동 스핀코팅과 Bayesian optimization으로 전구체의 두 조성 변수, 회전수, 어닐링 온도를 탐색하였다. 저자들은 설정한 조합 공간의 0.36% 탐색 후 최고 PCE 21.4%를 보고하고 이전 동일 재료 수작업 20.5%와 비교했다. PCE는 태양전지 에너지 변환 효율이지 레지스트 두께 정확도가 아니다. https://doi.org/10.1039/D5EL00007F ; https://pubs.rsc.org/en/content/articlelanding/2025/el/d5el00007f .

[제안] 탐색 엔진에서 두께 목표/공간 균일도/잔류 용매/재료 소비/시간을 별도 항으로 둔다. 후보 $u$의 예시 손실은

$$
L(u)=w_h((\bar h-h^*)/T_h)^2+w_r(a_r/T_r)^2+
w_v(w_{v,end}/T_v)^2+w_m V_{disp}/V_{ref}+w_t t_{cycle}/t_{ref}.
$$

$\bar h,h^*,T_h,a_r,T_r$는 nm, $a_r$은 사전 정의한 반경 불균일 척도, $w_{v,end},T_v$는 kg/kg, $V$ [m³], $t$ [s], 가중치 $w_h,w_r,w_v,w_m,w_t$는 무차원이며 책임자가 사전 설정한다. 목적/제약을 혼용하지 않는다. 예컨대 잔류 용매 한계는 손실 가중치로 상쇄할 수 없는 제약으로 설정할 수 있다. BO의 실험 선택은 $EI(u)=\mathbb E[\max(0,L_{best}-L(u))]$ 같은 기대 개선을 사용하되, 미검증 물리 영역에서는 선택을 금지하거나 사전 시험한다. $EI,L$은 무차원. 실험 횟수 절약이나 수익성 개선은 레지스트에서 직접 검증되기 전까지 주장하지 않는다.

탐색 데이터와 검증 데이터의 역할을 섞지 말아야 한다. BO가 한번이라도 본 결과는 개발 데이터이다. 목표값을 잘 달성하도록 제어한 실험만으로 open-loop 모델의 정확도를 검증할 수 없다. 먼저 동결 모델로 동일 실제 입력 이력을 예측하고, 별도 단계에서 제어기의 성능을 비교한다.

### 6.2 사전 허용오차를 정하는 근거: 의료 및 항공

FDA (2023), Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions는 기계론/물리 기반 모델의 사용 맥락과 위험에 따라 신뢰성 근거의 수준을 정하는 틀을 권고한다. 독립적인 ML/AI 모델에 그대로 적용하는 지침은 아니다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-in-medical-device-submissions ; https://www.fda.gov/medical-devices/medical-device-regulatory-science-research-programs-conducted-osel/credibility-computational-models-program-research-computational-models-and-simulation-associated .

NASA-STD-7009B (2024), Standard for Models and Simulations는 모델 수명주기의 신뢰성 평가 및 프로젝트가 정하고 기술 책임자가 승인하는 합격 기준을 다룬다. https://standards.nasa.gov/node/263 . 이를 레지스트에 의무 적용되는 산업 표준이라고 주장하지 않는다.

[제안] 사용 맥락별로 승격 기준을 분리한다.

| 사용 맥락 | 허용 범위 | 요구 근거 |
|---|---|---|
| 게임 시각화 및 재료수지 | 정성 방향·질량수지·안정적 재생 | 코드 검증, 근거가 부족한 수치는 provisional 표시 |
| 특정 레지스트·코터 조건의 두께 예측 | 명시한 재료·장비·조성·속도·온도·배기 범위 | 독립 물성, 평균 및 반경 held-out, 불확도 |
| 공정 설정값 추천 또는 다음 공정의 합격 판정 | 승인된 용도와 공정창, 안전 제약 내 | 새 레시피/로트/장비 검증 및 예측 구간의 적절성, OOD 보류 |
| 새 형상·재료의 자동 모델 조합 | 미검증 | 위 계층의 근거를 별도로 획득하기 전 실제 품질 보증 금지 |

근거: 위 FDA 및 NASA 지침의 위험도·용도·승인 원칙. 각 레지스트 제품의 보편 허용오차는 **not found**.

허용오차는 downstream 요구에서 역산한다. 예를 들어 후속 공정 지표 $g$ [nm, CD 등 실제 지정 단위]에 허용된 오차 예산 $B_g$를 정하고, 독립이 아닌 경우까지 포함하는 보수적인 1차 오차 배분을

$$
|s_h|T_h+|s_v|T_v+B_{other}\leq B_g
$$

로 등록할 수 있다. $s_h=\partial g/\partial h$ [g의 단위/nm], $s_v=\partial g/\partial w_v$ [g의 단위/(kg/kg)], $T_h$ [nm], $T_v$ [kg/kg], $B_{other},B_g$는 $g$와 동일 단위. 민감도는 실제 후속 공정 실험에서 독립적으로 구한다. 이 식은 본 보고서의 오차 예산 제안이며 선형화가 부적합하면 공정창에 대한 직접 평가로 대체한다. 단순히 모델 평균 오차가 20 nm 미만이라고 하여 노광 품질을 보증할 수 없다.

### 6.3 새 held-out 시험: 속도 보간뿐 아니라 기상 조건의 전이

기존 일반 보고서는 3500 rpm 미사용 본회전을 제안했다. 이웃 분야 관점에서는 그 시험에 추가하여 **장비/배기 조건 변경에서 계수가 실제로 이전되는지**를 검사하는 별도 H2를 제안한다. 아래 값은 사전 실험 계획의 예시이며 상용 레지스트 권장치나 문헌 실험을 복제한 값이 아니다. A1의 증발 억제 대조, A3의 동적 계측, 2026년 배터리 장비 전이 방식에 근거한다. https://doi.org/10.3390/coatings11111322 ; https://doi.org/10.1016/j.optlaseng.2024.108692 ; https://doi.org/10.1002/batt.202500845 .

| 분할 | 역할 | 지정 조건 (제안) |
|---|---|---|
| P | 독립 물성 | 재료 A 동일 로트 aliquot; 농도별 μ, ρ, D_l, 광학 상수; 코터별 순수 용매 및 조성별 증발 계수와 정지 조건. 미측정 계수는 not found |
| C | 개발/보정 | 1000/2000/4000 rpm 일정 본회전, 배기 A에서 5장씩; 별도 기상 센서 계측으로 배기 B의 전달 파라미터 측정(완성막 결과는 미사용) |
| H1 | 동일 코터 신규 이력 | 3000 rpm 램프/정속, 배기 A, 새 웨이퍼 5장 |
| H2 | 장비 경계 일반화 | 같은 3000 rpm 이력, 독립 기상 계측한 배기 B, 새 웨이퍼 5장. 실제 배기 유량·기체 농도는 적격성 확인 후 동결 |
| H3 | 장기 확장 | 신규 로트 또는 다른 코터의 완전 독립 검증; H1/H2가 성공해도 이 범위 자동 승인 금지 |

H1/H2 입력 이력의 예시:

| 시각 (s) | 물리 입력 |
|---|---|
| -2~0 | 정지에서 1.00 mL 정적 공급, 실제 분사 질량·온도 기록 |
| 0~4 | 500 rpm 펼침, 실제 엔코더 이력; 완전 젖음과 초기 $h(r,\theta,4)$ 독립 계측 |
| 4~6 | 500→3000 rpm 목표 선형 램프, 실제 입력 기록 |
| 6~36 | 3000 rpm 정속, 배기 A 또는 B, $T_g,C_{g,b},Q_g$ 로그 |
| 36~38 | 3000→0 rpm 감속 |
| 38~43 | 정지 대기, 정지시 증발 파라미터 동결 전에는 실행하지 않음 |
| 43 | 젖은 종료막 및 잔류 용매의 기준 관측 시점 |

예시 기판 평탄 50 mm Si, 목표 온도 25°C; 분사량 및 레시피는 실제 제품 안전/적격성 검토 후 확정. 배기 A/B를 임의 설정값으로 숫자화하지 않고 실제 물리 구동력과 안전한 장비 운영 창을 먼저 계측한다. 기상 포화 실험은 전문 시설의 안전 검토 없이 재현하지 않는다. 보정/검증 계측용 웨이퍼의 독립성과 배치 순서 무작위화를 사전 등록한다. 이 시험을 실제로 실행하지 않았고 수치 예측도 수행하지 않았다.

모델 입력은 회전수, 초기 분포, 조성, 독립 물성, 기상 이력이다. H1/H2의 최종 두께나 잔류량은 피팅 또는 추정 입력으로 금지한다. 물리 시간 기록 간격을 센서 주기와 일치시킬 필요는 없으나 지연 및 서브스텝을 명시한다.

평가 관측: (i) $h(r,\theta,t)$ [nm]의 시간 이력, (ii) $h(r,\theta,43)$ [nm], (iii) 면적 평균, (iv) $a_\theta$ 및 반경 불균일, (v) 잔류 용매 kg/kg. 데이터가 없는 잔류 용매나 공간 채널은 not found 및 미승인으로 남긴다. 공간 관측의 예시 위치는 $r/R=0,0.2,0.4,0.6,0.8,0.9$와 네 방위각; 에지 제외폭/대표 면적 사전 등록. 시계열은 장비가 달성 가능한 실제 샘플링과 기준 시각에 고정한다.

다음은 기존 RMSE 외에 기상 변화의 예측을 직접 검사할 수 있는 지표이다. 동일 배기 조건의 웨이퍼별 면적 평균 오차를 $\bar e_A,\bar e_B$ [nm]라 하고,

$$
e_{\Delta}=(\overline{\hat h}_B-\overline{\hat h}_A)-(\overline h_B-\overline h_A)=\bar e_B-\bar e_A.
$$

각 평균은 해당 배기 그룹의 독립 웨이퍼 수를 분모로 하고, 웨이퍼별 공간 평균에는 사전 정한 면적 가중을 쓴다. $e_\Delta$ [nm]는 기상 조건의 변화에 대한 반응 오차이지 절대 두께 오차가 아니다. 시계열 오차는 $RMSE_t=\sqrt{\sum_k(\hat h_k-h_k)^2/n_t}$ [nm], $n_t$는 사전 지정 동일 시각의 개수; 시각 간 상관을 고려한 불확도는 별도 산정. 반복 공간 점을 독립 웨이퍼로 세지 않는다.

허용오차 $T_h,T_r,T_\Delta$ [nm], $T_v$ [kg/kg]는 앞 절 오차 예산에서 결과 공개 전에 승인한다. **실제 숫자는 not found**. 예를 들어 후속 공정이 허용한다는 전제 아래 평균·반경 각각 20 nm를 임시 설계값으로 검토할 수 있지만 양산 합격 기준이 아니다. 독립 계측 및 모델 예측 불확도 $U_e$ [nm]를 포함한 단일 오차의 보수적 예시 판정은 $|e|+U_e\le T$이면 통과, $|e|-U_e>T$이면 실패, 그 외 보류. 집계 오차나 $e_\Delta$에는 해당 통계량의 불확도를 사용한다. 관련 맥락은 FDA/NASA의 신뢰성 기준과 기존 보고서의 NIST 불확도 방식이다. https://standards.nasa.gov/node/263 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-in-medical-device-submissions ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .

동결: 물성/모델 버전/입력 이력/출력 기준/허용오차/측정계획/오차 코드/환경을 해시로 등록, 개발자가 H1/H2 실측 출력에 접근하지 못하게 분리, 예측 파일 해시 등록, 출력 공개 및 자동 판정. 실패 후 재보정 시 그 자료는 다음 버전의 개발용이며 같은 자료로 독립 합격 재판정 금지. 아직 실행한 진정한 held-out 결과: **not found/미수행**.

### 6.4 불확도 모델: ML은 보완이지 검증 대체가 아니다

Angelopoulos & Bates (2023), Foundations and Trends in Machine Learning 16(4), 494–591, Conformal Prediction: A Gentle Introduction. https://doi.org/10.1561/2200000101 ; 공개 저자 사본 https://arxiv.org/abs/2107.07511 .

[확립, 교환가능성 가정] 별도 훈련 후 calibration 웨이퍼 $i=1,\ldots,n$에서 비적합도 $s_i=|y_i-\hat f(x_i)|$ [nm]를 계산한다. $q$는 $k=\lceil(n+1)(1-\alpha)\rceil$번째 순서통계량, $k>n$이면 무한대로 처리한다. 새 입력 $x$에 대해 $[\hat f(x)-q,\hat f(x)+q]$를 반환한다. $\alpha$는 무차원 오포함 확률. 고정 모델과 교환가능한 calibration/새 관측이면 주변적(marginal) 포함 확률이 적어도 $1-\alpha$이다. 개별 장비나 특정 속도의 조건부 보장, 독립 물성 검증, 배기/로트 분포 변화에 대한 자동 보장은 아니다.

[제안] 전체 프로파일의 동시 포함을 원하면 웨이퍼별 점수 $s_i=\max_j|y_{ij}-\hat y_{ij}|$ [nm]를 사용하고 같은 좌표 집합에서 검증한다. 한 웨이퍼의 모든 픽셀을 서로 독립 calibration 사례로 세지 않는다. 95% 포함을 선택하면 최소 19개의 교환가능한 calibration 사례가 있어야 위 단순 순서통계량이 유한해질 수 있다(수식에서 도출한 필요조건일 뿐 충분한 표본 크기나 제품 합격 기준이 아님). H1/H2의 5장은 모델 오차 시험용 예시이며 95% conformal 승인에는 부족하다. 새로운 코터·제품·환경에 대해 교환가능성이 확인되지 않으면 구간을 무효화하고 미검증 상태로 반환한다.

물리 예측과 데이터 기반 잔차 보정 $\hat h=h_{phys}+g_\psi(x)$를 사용하는 것은 가능하나, $g_\psi$는 출력 보정이라는 사실을 표시하고 $S,L$ 물질수지를 위반하도록 내부 물리 상태를 덮어쓰지 않는다. 역으로 순수 ML 결과가 실제 계수를 알아냈다고 주장하지 않는다. 해당 구조의 근거는 위 conformal 방법과 Colebank의 기계론적 식별성 권고이며, 본 레지스트 적용 결과는 not found.

## 7. 공통 엔진 설계 및 운영 창 계약

[제안] 공통 물리 엔진에는 다음의 구성 요소를 모델 버전과 함께 저장한다.

| 계약 | 기록 내용 |
|---|---|
| material | 재료 ID/lot, 성분, μ·ρ·D_l·활동도·굴절률 등의 함수와 SI 단위, 각각의 독립 계측 또는 피팅 구분, 불확도·출처·유효 영역 |
| geometry | 평탄성/곡률/회전축, 면적, 경계·노치, 반경/방위 좌표, 젖음 영역 |
| equipment | 엔코더 회전 이력, 분사량, 기상 전달계수/배기·온도·기상 농도/센서 지연 |
| physics state | S,L; 옵션 T_f, C_g; 내부저항 모드 및 고리별 상태, 물질수지, 시간 |
| observation | spin-end, dry-equivalent, post-bake 정의; 공간 지도와 불확도; 원시/그림 추출 provenance |
| credibility | 용도별 허용오차, 독립 시험/보정 분할, 해시, 계수 식별성, verification/validation 상태, OOD 사유 |

모델의 수명주기·용도별 신뢰성 계약은 NASA/FDA 문서의 일반 원리와 부합하게 설계한 것이며 산업 규정 준수 인증을 의미하지 않는다. https://standards.nasa.gov/node/263 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-in-medical-device-submissions .

[제안] 반경별 보존형 확장에서는 고리 $j$의 면적 $A_j=\pi(r_{j+1}^2-r_j^2)$, $M_{s,j},M_{v,j}$ [kg]에 대해

$$
\frac{d M_{s,j}}{dt}=G_{s,j-1/2}-G_{s,j+1/2},\qquad
\frac{d M_{v,j}}{dt}=G_{v,j-1/2}-G_{v,j+1/2}-A_j J_{v,j}.
$$

$G$ [kg/s]는 고리 경계 성분 질량유량(동일 인터페이스의 양 옆 셀에서 반대 부호), $J_v$ [kg/(m² s)]는 증발유속. 중심의 순유량은 0, 에지 유출은 장부에 기록한다. 평탄·축대칭·완전 젖음에서의 보존형 이산화로, 필요한 flux closure는 기존 Meyerhofer 모델을 사용한다. 줄무늬/직사각형/비대칭 젖음은 이 고리 모형에 자동 포함되지 않는다. 근거: 기본 보존 모델 https://doi.org/10.1063/1.325357 ; 형상·증발의 실험 반례 https://doi.org/10.3390/coatings11111322 ; 곡면 반례 https://doi.org/10.1140/epjs/s11734-024-01153-y .

운영 창은 단순히 최소~최대 RPM으로 등록하지 않고 재료·기상·형상·측정 방식·검증된 궤적의 교집합으로 관리한다. 모델 선택에 사용할 수 있는 실측 기반 임계값이 없으면 판정을 unknown으로 둔다. 상태에 따라 모델을 전환하더라도 상태·보존량의 의미를 유지해야 하며, 저장/복원 시 옵션 모드와 센서 지연 버퍼를 포함한다. 시간 적분·보존 시험을 통과한 것과 실제 실험 정확도 승인은 서로 다른 상태로 저장한다.

## 8. 2021–2026년 흐름과 이전 불가 항목 요약

| 연도 | 확인한 논문/기관 | 이웃 분야의 발전 | 이전 제한 |
|---|---|---|---|
| 2021 | Yan 등, Coatings 11, 1322 https://doi.org/10.3390/coatings11111322 ; Kumberg 등, Energy Technology 9, 2100013 https://doi.org/10.1002/ente.202100013 ; Lei 등, npj Computational Materials 7, 194 https://doi.org/10.1038/s41524-021-00662-x | 기상 조건 대조, 내부 수송저항 실험 비교, 실험 선택 최적화 | 레지스트 독립 물성·양산 정확도 승인 아님 |
| 2022 | Park, Coatings 12, 698 https://doi.org/10.3390/coatings12050698 | UV 경화 후 다중 속도 공간 프로파일 및 무차원 분석 | 용매 건조 레지스트의 경험식이 아님 |
| 2023 | FDA 모델 신뢰성 지침 https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-in-medical-device-submissions ; Angelopoulos & Bates, Foundations and Trends in ML 16 https://doi.org/10.1561/2200000101 | 용도별 증거 강도, 분포 가정이 적은 불확도 구간 | 기기 교정·물리 정확도와 조건부 일반화 보장을 대신하지 않음 |
| 2024 | Biberger 등, J Mater Chem C 12 https://doi.org/10.1039/D3TC04361D ; Colebank 등, AJP Heart 327 https://doi.org/10.1152/ajpheart.00766.2023 ; McIntyre 등, EPJ ST 233 https://doi.org/10.1140/epjs/s11734-024-01153-y ; NASA-STD-7009B https://standards.nasa.gov/node/263 | 상태기반 제어, 식별성, 곡면 모델링, 수명주기 승인 | 태양전지 공정 화학과 구면 계수 이전 불가 |
| 2025 | Atkinson & Howse, Optics and Lasers in Engineering 184 https://doi.org/10.1016/j.optlaseng.2024.108692 ; Shiratori 등, Langmuir 41 https://doi.org/10.1021/acs.langmuir.5c02722 ; Eguchi 등, EES Solar 1 https://doi.org/10.1039/D5EL00007F | 전면 동적 계측, 스트리에이션의 동적 감쇠, 자동 실험/BO | 원시 레지스트 데이터·기기 교정·보편 임계값 미확보 |
| 2026 | von Horstig 등, Batteries & Supercaps 9 https://doi.org/10.1002/batt.202500845 | 두 장비의 물리 구동력 기반 건조조건 이전 | 평균 전달계수는 유효 피팅 계수이며 코터에 복사 금지 |

**검색 및 검증의 한계:** 본 연구는 기존 GitHub 일반 보고서의 출처를 비교하여 새로운 자료를 우선 선정했다. 일부 고전식은 기준선·수식 비교 목적으로만 재인용했다. RSC 2024, Springer 2024, Nature 2021, NASA/FDA, 저자 저장소의 2025/2026 출판본 및 2021 Coatings 공개 원문 사본을 열어 확인했다. 일부 출판사 직접 열람은 403/429 또는 cache miss였으므로 공개 검색 색인에 노출된 논문 본문/표·초록과 접근 가능한 사본에 근거한 내용을 구별했다. 특히 Park 2022, Kumberg 2021, Shiratori 2025, Colebank 2024, Eguchi 2025는 검색 색인의 원문 발췌/서지·공개 본문을 중심으로 확인했고 직접 재열람이 제한된 부분까지 검토했다고 주장하지 않는다. Atkinson–Howse 및 von Horstig 출판본은 PDF 텍스트를 확인하고 그림/표의 스크린샷을 시도했으나 렌더링 실패(cache miss)로 그림을 직접 좌표 추출하지 못했다. 2021–2026년 전체 문헌에 대한 체계적 검색의 완전성이나 실제 모델 구현/실험 수행을 주장하지 않는다. 공개 원시 프로파일과 교정 불확도를 동시에 확보하지 못했으며, 생산 레지스트의 물성 계수와 운영 창은 not found, held-out 결과는 미수행이다.

## 9. 이 시각이 우리 사례에서 바꾸는 것 — 최종 권고와 근거

| ID | 기존 설계에 추가/변경할 사항 | 근거 URL |
|---|---|---|
| A01 | 시간 레시피와 재료 상태 이벤트를 분리, 광학 센서 오차·지연을 독립 모델로 둔다 | https://doi.org/10.1039/D3TC04361D ; https://doi.org/10.1016/j.optlaseng.2024.108692 |
| A02 | 증발 계수와 장비 설정값을 분리하고 챔버 물질수지를 선택 결합 | https://doi.org/10.3390/coatings11111322 ; https://doi.org/10.1002/batt.202500845 |
| A03 | 내부/외부 저항과 시간비로 축약 모델의 승격 후보를 결정하고 실험 잔차로 판정 | https://doi.org/10.1002/ente.202100013 ; https://doi.org/10.1002/batt.202500845 |
| A04 | 새 반경 검증 후보 A1의 Fig. 9d와 Table 2, A2의 Figs. 3–5를 등록하되 원시/교정 증거 미확보 표시 | https://doi.org/10.3390/coatings11111322 ; https://doi.org/10.3390/coatings12050698 |
| A05 | 회전 중 전면 영상, 시간경로, 방위 방향 스트리에이션을 평균 두께와 별도 관측 | https://doi.org/10.1016/j.optlaseng.2024.108692 ; https://doi.org/10.1021/acs.langmuir.5c02722 |
| A06 | CAD의 평탄성/회전축·젖음 영역에 따라 모델 선택 제한 | https://doi.org/10.1140/epjs/s11734-024-01153-y ; https://doi.org/10.3390/coatings11111322 |
| A07 | 최종 두께만의 비식별성 점검, 독립 물성·민감도 및 profile likelihood로 계수 판정 | https://doi.org/10.1152/ajpheart.00766.2023 ; https://doi.org/10.1016/j.ces.2018.01.012 |
| A08 | 실험 최적화/생산 목표 탐색을 검증 데이터와 분리 | https://doi.org/10.1038/s41524-021-00662-x ; https://doi.org/10.1039/D5EL00007F |
| A09 | 배기 변경 및 새 속도 이력의 held-out 시험, 승인 전 허용오차와 입력 동결 | https://doi.org/10.3390/coatings11111322 ; https://doi.org/10.1002/batt.202500845 ; https://standards.nasa.gov/node/263 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-in-medical-device-submissions |
| A10 | 별도 calibration 웨이퍼의 conformal 예측 구간, 분포 이동 시 보류, 용도별 신뢰성 상태 | https://doi.org/10.1561/2200000101 ; https://standards.nasa.gov/node/263 |
