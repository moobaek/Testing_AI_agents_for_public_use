---
id: S107-webgpt-critic
question_id: S107
domain: semiconductor-processes
source: webgpt-critic
title: 스퍼터 증착의 막 두께 분포와 전력 소모
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PVD 행의 공정 모델·실측 연결 한계
---
# S107 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 스퍼터 박막 두께 축약 모델의 반증과 실패 경계 — S107 비판 보고서

조사일: 2026-11-29. Deep Research 미사용. 기존 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S107/webgpt.md, 읽은 blob SHA 15e53676aab39c7cd19417bcceedef2552b26759)를 GitHub에서 확인했다. 본문은 기존 보고서의 LOS 적분, 산란 커널, 계측 및 H1–H4 검증 계획을 반복하지 않고, 그 모델이 실패하는 반례·반대 방향의 관측·식별 불가능성·검증 계약을 추가한다. 신규 문헌으로 특히 Myers 등 1992, Rossnagel 1988/1990, Nakano & Baba 2006/2014, Nakano 등 2015/2017/2026, Van Aeken 등 2008, Shi 등 2020, Mori 등 2023, Merlo 등 2026을 우선했다.

## 0. 요약: 구현 찬성과 정확도 채택은 별개다

**판정: 조건부 구현 가능, 범용 예측 모델로의 승격은 보류.** 가장 위험한 설계는 반경별 두께를 항상 중심이 두꺼운 곡선으로 만들고 압력 증가를 단순 감쇠 또는 균일화로, 전력을 선형 배율로, 타깃 침식을 고정 지도 하나로 처리하는 것이다. 반례는 다음과 같다.

| 반증 ID | 깨지는 가정 | 실제로 보고된 반대 증거 | 출처 |
|---|---|---|---|
| C01 | 충돌은 기판으로 가는 질량을 오직 줄인다 | 직접 보이지 않는 홀더 뒷면에도 증착; 압력 증가 초기에 뒷면 유량 증가 | Nakano & Baba (2006), Vacuum 80, 647–649, https://doi.org/10.1016/j.vacuum.2005.11.005 |
| C02 | 압력이 높을수록 산란 때문에 균일해진다 | 열화 이후 중심 대비 가장자리 증착률이 더 감소하는 경우, 뒷면 증착도 최대점을 지나 감소 | Nakano, Maeda & Mian (2026), Japanese Journal of Applied Physics 65, 040903, https://doi.org/10.35848/1347-4065/ae4309 |
| C03 | 수송에서 hard sphere와 실제 포텐셜 차이는 무시 가능 | 계산된 도달 에너지와 각도 분포에 큰 차이; 에너지 적분/각도 적분 결과만 비슷할 수 있음 | Myers, Doyle & Ruzic (1992), Journal of Applied Physics 72, 3064–3071, https://doi.org/10.1063/1.351464 |
| C04 | 방출은 cosine 하나면 충분하다 | 회전 원통 타깃 연구에서 초기 방출 분포를 저압 증착 데이터에서 재구성해야 했음 | Van Aeken, Mahieu & Depla (2008), Journal of Physics D: Applied Physics 41, 205307, https://doi.org/10.1088/0022-3727/41/20/205307 |
| C05 | 타깃 반경·압력·전력이 같으면 침식 폭은 고정이다 | 시간에 따라 폭이 증가/감소하는 방향 자체가 압력에 따라 반대 | Nakano 등 (2015), Journal of the Vacuum Society of Japan 58, 261–264, https://doi.org/10.3131/jvsj2.58.261 |
| C06 | 전력 증가에 따라 희박화 보정은 반드시 커져야 한다 | B₄C full-face erosion DC 실험에서 100–2000 W 증착률은 거의 선형이며 저자가 평가한 수송 계수에서 희박화 증거 없음 | Merlo 등 (2026), Journal of Applied Physics 139, 184901, https://doi.org/10.1063/5.0317058 |
| C07 | 증착률은 전력과 압력만으로 결정된다 | 타깃 바로 앞 기체 밀도와 전류가 비선형 관계; 기체 종류 및 타깃 물성에 의존 | Rossnagel (1988), JVST A, https://research.ibm.com/publications/gas-density-reduction-effects-in-magnetrons |
| C08 | 거리만 같으면 같은 두께 모양이다 | 마스크 위치 변경만으로 볼록한 두께 단면이 오목하게 바뀜 | Shi 등 (2020), Coatings 10, 357, https://doi.org/10.3390/coatings10040357 |
| C09 | 동일 평균 전력은 동일 방출/침식원이다 | 펄스와 DC 비교에서 침식 질량·폭이 다름 | Mori, Mian & Nakano (2023), JVS 연례회의 1P44, https://doi.org/10.14886/jvss.2023.0_1P44 |
| C10 | QCM의 nm 값을 웨이퍼의 nm 값으로 바로 사용 가능 | 제조사도 밀도, 기하 tooling factor, Z-ratio 보정을 별도로 요구 | INFICON SQM-242 설명서 8장, https://www.inficon.com/media/8139/download/SQM-242-and-SAM-242_Operating-Manual.pdf?language=ko&v=1 |

가장 강한 반증은 C01–C02의 실제 방향 변화와 C05의 이력 효과이다. C03은 비교 계산으로 확인한 모델 형태 민감도이며, 그 자체가 모든 실측 두께의 실패를 증명하지 않는다. C06은 희박화의 **검출되지 않은 결과(null result)**로서 중요한 반대 방향의 증거이다. C09는 학회 발표 자료라 동료심사 저널보다 증거 등급을 낮게 둔다. 공식적인 제3자 재현 실패 보고서, 철회 논문, 산업 장비의 공개 실패율: **not found**. 그러므로 저자들이 모형을 고쳐 일치를 얻은 연구를 독립 재현 실패라고 부르지 않는다.

### 0.1 범위 및 표기

첫 대상은 평면 개방 기판, 단일 타깃, 비반응성 DC 마그네트론, 중성 원자 중심 수송이다. 반응성/HiPIMS/기판 바이어스/복수 재료/미세 구조 내부 피복은 별도의 모형으로 보류한다. 내부 시간은 s, 길이 m, 압력 Pa, 전력 W, 두께 nm를 기본으로 한다. 공장 틱은 적분 경계일 뿐 물리의 특성 시간과 동일하다고 가정하지 않는다.

[확립]은 정의·보존법칙 또는 특정 조건에서 직접 관측된 결과, [통상]은 관례적 근사/계측, [조건부]는 적용 조건이 제한되거나 모델 해석인 결과, [제안]은 본 보고서가 정한 알고리즘/검증 계약이다. not found는 조사한 접근 가능한 자료에서 확인하지 못한 필드이며 존재하지 않는다는 증명이 아니다. 각 절의 식 중 유도식과 합성 반례는 문헌 수치를 인용해 만든 것이 아니라 명시한 전제에서 수학적으로 도출한다.

## 1. (a) 공정 경계의 숨은 전제: 네 개 입력값으로는 물리 상태가 결정되지 않는다

공정 입력 d, p, t, P가 같아도 결과가 달라지는 이유를 먼저 기록해야 한다. 증착량은 타깃에서 제거된 양, 기판에 도달한 양, 기판에 잔류한 양 중 무엇인지 정의해야 한다. Rossnagel(1988, JVST A)은 Cu/Al, Ne/Ar/Kr에서 타깃으로 다시 돌아온 질량이 기판에 도달한 질량보다 많아질 수 있는 조건을 보고했다. 조사 거리 5–14.5 cm, 기판 평면 및 타깃 주변까지 측정. 따라서 타깃 순질량 감소는 총방출률과 반드시 같지 않다. 출처: https://research.ibm.com/publications/deposition-and-redeposition-in-magnetrons .

| 요청 입력 | 숨은 오차 또는 대체 변수 | 실제로 저장할 계측 필드 [제안] | 근거 |
|---|---|---|---|
| source distance d [m] | 홀더 기준면에서 읽은 거리와 실제 침식면 거리가 다름; 마스크 및 기울기 무시 | CAD/실측 면 좌표와 법선, 마모 깊이, 중심 오프셋, d의 기준면·불확도, 마스크 두께·위치·개구 | Nakano 등 2017 https://doi.org/10.1016/j.surfcoat.2016.12.053 ; Shi 등 2020 https://doi.org/10.3390/coatings10040357 |
| pressure p [Pa] | 게이지 압력은 국소 밀도가 아니며, 같은 압력의 Ar/Kr 수송이 다름 | 교정된 정전용량 압력계 readback와 위치, gas species, flow [sccm], throttle 상태, 가능한 T_g 또는 별도 진단 밀도 | Rossnagel 1988 https://research.ibm.com/publications/gas-density-reduction-effects-in-magnetrons ; Nakano 등 2026 https://doi.org/10.35848/1347-4065/ae4309 |
| deposition time t [s] | pre-sputter, 점화, 전원 OFF, 셔터 닫힘이 포함되면 시간 정의 불일치 | 전원·셔터 이벤트 시각, 실제 노출 이력, 타깃 선행 사용 이력; 조건 안정 확인 후 시작 | Nakano 등 2026 저자 수락 원고 §실험 https://surf.ml.seikei.ac.jp/~nakano/manuscript/KrTrans-JJAP2026AM.pdf |
| applied power P [W] | 설정값, 실제 전압·전류, 평균·펄스가 다른 변수 | DC V(t), I(t), 실제 타깃별 전력, RF forward/reflected, 파형/듀티/주파수, 타깃 모드 | Mori 등 2023 https://doi.org/10.14886/jvss.2023.0_1P44 ; Merlo 등 2026 https://doi.org/10.1063/5.0317058 |
| output h [nm] | 센서 질량에서 밀도를 가정한 두께와 실제 기하학적 두께 혼동 | 기판 좌표의 전후 단차, 막 밀도와 QCM 보정, 반복 측정, 측정 개구, 기준면, 공분산 | INFICON 8장 https://www.inficon.com/media/8139/download/SQM-242-and-SAM-242_Operating-Manual.pdf?language=ko&v=1 ; NIST https://www.nist.gov/publications/nist-surface-roughness-and-step-height-calibrations-measurement-conditions-and-sources |

[확립: 정의] DC에서 전기적 전력 P(t)=|V(t)I(t)|, 전기에너지 E_el=∫P(t)dt [J], 실제 셔터 노출 시간 t_dep=∫g(t)dt [s], g는 0/1 노출 상태다. P는 전기에너지 투입률이고 막 두께 변화 자체가 아니다. 방출 전류와 타깃 전체 전류도 다르다. Merlo 등(2026)은 DC 증착률을 다음 요소로 분해했다(원 논문 §III.A).

$$
R = A_{\rm tran}\,\frac{Y_{\rm sp}P}{|V_t|(1+\gamma_{\rm SE})}.
$$

R [nm/s]은 측정된 증착률, Y_sp [atom/ion]은 스퍼터 수율, γ_SE [electron/ion]은 이차전자 수율, V_t [V]는 타깃 전압, A_tran은 주어진 두께·전류 단위의 변환 및 기하/수송 인자를 포함하는 계수(이 식에서 R을 nm/s로 쓰면 nm/C, 원자/이온 및 전자/이온의 계수는 무차원으로 계산). 논문에서 A_tran은 R, V_t와 문헌 Y_sp 및 γ_SE로 산출되었으므로 독립적으로 직접 측정된 수송 확률이 아니다. https://doi.org/10.1063/5.0317058 .

[제안] DC 평균 P만으로 변동 파형을 대체할 때 생기는 오차를 가리려면, 같은 E_el인 두 레시피를 서로 다른 전력/시간 및 펄스 조건으로 비교한다. 선형 모델이면 같은 증착량을 예측하지만 다른 방출/수송이면 그렇지 않을 수 있다. 압력·전력의 정확한 시간 동기화 오차, 해당 제조 장비의 셔터 지연시간, 타깃 거리 측정 불확도의 일반 허용치: not found.

### 1.1 QCM은 질량 센서다: 두께 환산의 비식별성

QCM의 강성·박막 조건이 적용되는 Sauerbrey 근사에서 면적당 부가질량 m_A [kg/m²]과 공진주파수 변화 Δf [Hz]의 관계를 다음과 같이 쓸 수 있다.

$$
m_A=-\frac{\sqrt{\rho_q\mu_q}}{2 f_0^2}\Delta f,\qquad
h_q=\frac{m_A}{\rho_f}.
$$

f_0 [Hz]는 기본 공진주파수, ρ_q [kg/m³]는 석영 밀도, μ_q [Pa]는 전단탄성률, ρ_f [kg/m³]는 실제 막 밀도, h_q [m]는 환산한 QCM 위치의 막 두께다. 얇고 강성인 하중에 대한 선형 근사이며 일반적인 큰 하중에는 보정된 주파수-질량 관계가 필요하다. INFICON 설명서 8.1–8.4는 밀도, tooling factor, Z-ratio 교정의 필요성과 별도 기판 단차를 이용하는 절차를 제시한다. https://www.inficon.com/media/8139/download/SQM-242-and-SAM-242_Operating-Manual.pdf?language=ko&v=1 .

[유도 반례] 동일한 m_A에서 h_est/h_true=ρ_true/ρ_assumed이다. 가상의 예로 실제 밀도가 가정 밀도의 0.8배라면 환산 두께는 실제 두께의 0.8배가 된다. 수치 0.8은 문헌 측정치가 아닌 반례용 값이다. 또한 QCM과 웨이퍼의 플럭스가 다르면 tooling factor가 바뀐다. 한 조건에서 구한 tooling을 모든 p,d에 공유하면 오차가 수송모형으로 흡수된다. QCM 값만으로 방출률, 부착율, 막 밀도를 독립 식별했다는 판정은 금지한다.

## 2. (b) 지배식의 반증: LOS, 단순 충돌 손실, 확산을 분리한다

### 2.1 LOS 기하가 정확해도 방출 모형은 틀릴 수 있다

기존 보고서의 K_0=V f(θ) cosα/L²를 채택하되 에너지·각도 결합과 비축대칭 여부를 검사한다. 기하에서 V는 가시성 0/1, L [m]는 방출점에서 기판점까지 거리, θ는 타깃 방출각, α는 기판 입사각, f [sr^-1]는 정규화 각도분포, K_0 [m^-2]는 도달 분율 밀도이다.

[유도 반례] 중심 점원, 평행 기판, f∝cos^nθ, d>0, n≥0이면

$$
h(r)/h(0)=[1+(r/d)^2]^{-(n+3)/2}.
$$

r>0에서 도함수는 항상 음수이므로 가장자리가 중심보다 두꺼운 프로파일을 표현할 수 없다. 반면 반경 R의 얇은 링 면원은

$$
h(r)\propto\int_0^{2\pi}[d^2+R^2+r^2-2Rr\cos\phi]^{-m}d\phi,\quad m=(n+3)/2 .
$$

중심에서 Taylor 전개하면

$$
\frac{h(r)}{h(0)}=1+\frac{m(mR^2-d^2)}{(d^2+R^2)^2}r^2+O(r^4).
$$

따라서 d²<mR²이면 중심은 국소 최소, d²>mR²이면 국소 최대다. n=1의 이상 링이면 전환 d/R=√2. 이것은 실제 장비에 맞춘 문헌 계수가 아닌 얇은 링·무충돌·평행면·고정 방출율 가정의 분석적 코드 반례이다. 유한 폭·산란·마스크·에너지·밀도 차이가 있으면 전환점 자체도 바뀐다. 기하 면원 사용의 배경 Swann (1988, Vacuum 38, 791–794) https://www.seas.upenn.edu/~nanosop/documents/Filmthicknessdistribution.pdf ; 실험적 마스크 모양 전환 Shi 등 (2020) https://doi.org/10.3390/coatings10040357 .

**새 증거:** Van Aeken, Mahieu & Depla(2008, J. Phys. D 41, 205307)는 원통 회전 타깃 Cu/Al/Ti와 Ar 0.3–1 Pa에서 단순 초기 방출식 대신 낮은 압력의 측정 분포로 각도분포를 재구성한 뒤 공간·압력 의존성을 예측했다. 정상방향이 약해진 heart-like 분포도 확인했다. https://doi.org/10.1088/0022-3727/41/20/205307 ; 저자 소속 대학 서지·초록 https://biblio.ugent.be/publication/524956 . 저압 지도에 맞춘 각도계수를 독립 직접 측정이라고 표시해서는 안 된다. 원통계의 수치 계수를 평면 타깃에 그대로 옮길 수 있는 독립 검증: not found.

Horkel, Van Aeken, Eisenmenger-Sittner, Depla, Mahieu & Leroy(2010, J. Phys. D 43, 075302)는 차등 펌핑 가능한 pinhole camera로 Cu/W/Al/Ti/Mg 도달 각도 분포를 압력·위치별 측정하고 MC와 비교했다. 이 측정은 기판 두께 지도보다 각도 분포에 직접적인 추가 관측이지만 유한 위치에서의 도달 분포이며 무충돌 타깃 방출 분포와 동일하지 않다. https://doi.org/10.1088/0022-3727/43/7/075302 . [제안] 이 유형의 독립 진단을 별도 데이터 역할로 두고, 막 두께 지도에서 역산한 n과 섞지 않는다.

### 2.2 mean free path, 열화 거리, 압력 감쇠 길이는 서로 다르다

Myers, Doyle & Ruzic(1992, J. Appl. Phys. 72, 3064–3071), 논문 Eq.(1)–(3), §II에서는 원자간 포텐셜 U(r)로 산란각과 에너지 의존 자유행로를 계산한다. 대표적인 탄성 충돌 근사에서 질량중심계 산란각 ψ는

$$
\psi=\pi-2b\int_{r_{\min}}^\infty
\frac{dr}{r^2\sqrt{1-U(r)/E_{\rm rel}-b^2/r^2}},
\qquad b^2=r_{\min}^2[1-U(r_{\min})/E_{\rm rel}].
$$

b [m]는 충돌 매개변수, r_min [m]는 최근접 거리, U와 E_rel은 같은 에너지 단위(eV 또는 J), ψ [rad]이다. 저자들은 계산상 작은 각도 충돌을 잘라내는 b_max 기준을 두었으므로 그들의 σ=πb_max²도 그 정의를 따라야 한다. 일반적으로 전충돌 단면적 σ_tot와 운동량 전달 단면적 σ_mt는 구분한다.

$$
\sigma_{\rm tot}=\int \frac{d\sigma}{d\Omega}d\Omega,\qquad
\sigma_{\rm mt}=\int(1-\cos\psi)\frac{d\sigma}{d\Omega}d\Omega .
$$

σ [m²], Ω [sr]. 일정한 밀도·에너지에서 무충돌 확률은 B=exp(-n_g σ_tot L), n_g=p/(k_B T_g) [m^-3], λ_tot=1/(n_g σ_tot) [m]. σ_mt로 계산한 지수는 방향성 감쇠 근사이지 엄밀한 무충돌 확률이 아니다. 같은 원자쌍에서도 입자 에너지가 바뀌면 단면적이 바뀐다. 논문 공개본 https://publish.illinois.edu/plasma-material-interactions/files/2015/04/1992Myers-Doyle-Ruzic.pdf ; DOI https://doi.org/10.1063/1.351464 .

[조건부: 비교 계산] Myers 등은 hard sphere가 다른 포텐셜보다 훨씬 확산된 도달 각도와 낮은 에너지 분포를 산출함을 보고했다. Thompson과 fractal TRIM 초기 분포는 각도 적분 결과가 유사해도 에너지의 각도 의존성이 달랐다. 즉 두께를 맞췄다는 이유로 수송 입사각이나 에너지까지 검증했다고 주장할 수 없다. 저자들도 기체 정지 가정이 저에너지에서 무효임을 밝히고, 0.25 eV 아래를 준열화로 분류하여 확산 근사를 사용했다. 특정 계산의 분기값이지 보편 열화 기준은 아니다. https://doi.org/10.1063/1.351464 .

[제안] σ_eff는 의미를 타입으로 구분한다: total_collision, momentum_transfer, fitted_attenuation. 다른 타입으로 바꾸어 넣는 단위가 같다는 이유의 대입은 오류. 방출 에너지 E를 독립적으로 모르고 시선 감쇠 계수만 최종 두께에서 맞췄다면 'empirical' 상태로 유지한다.

### 2.3 산란 커널이 항상 넓어지고 균일해진다는 가정이 틀린 이유

Nakano & Baba(2006, Vacuum 80, 647–649)는 타깃을 보는 중심·가장자리 및 보이지 않는 뒷면에서 QCM을 사용했다. 약 50 mm 거리에서 뒷면의 상대 증착 플럭스가 1–2 Pa 근처에서 최대였고 그 이상의 압력에서 앞면 균일도가 악화되었다. https://doi.org/10.1016/j.vacuum.2005.11.005 ; https://cir.nii.ac.jp/crid/1361699996496213504 .

더 직접적인 후속 실험 Nakano, Maeda & Mian(2026, JJAP 65, 040903)은 Al/Ti/Cu/Mo, Ar/Kr, 0.5–20 Pa, 40/60 mm, DC 50 W로 비교했다. 높은 압력에서 가장자리 E의 감소가 중심 C보다 더 커지고 뒷면 B의 증착률은 증가 후 감소했다. 전환 압력은 재료와 기체에 따라 달랐고 Kr에서 내려갔다. 포텐셜과 원자 질량비만으로 모든 차이를 설명하지 못하며 저자도 기체별 열화 pd 비율 차이의 상세 원인을 확정하지 못했다. https://doi.org/10.35848/1347-4065/ae4309 ; 공개 수락 원고 https://surf.ml.seikei.ac.jp/~nakano/manuscript/KrTrans-JJAP2026AM.pdf .

[확립: 경계값 물리; 제안: 축약 구현] 충분히 열화된 성분에 대해 농도 c [atom/m³] 또는 [kg/m³]의 정상 또는 과도 확산을 별도로 모형화할 수 있다.

$$
\partial_t c=\nabla\cdot(D\nabla c)+q_{\rm th},\qquad
\mathbf{J}=-D\nabla c,\qquad \mathbf J\cdot\mathbf n=k_s c \ \text{on absorbing surfaces}.
$$

D [m²/s], q_th [atom m^-3 s^-1] (질량계면 kg 단위), k_s [m/s], n은 기체 영역의 바깥 법선. 완전 흡수 이상화에서는 c=0인 경계로 쓸 수 있다. 열화원이 타깃 쪽으로 이동하고 가까운 벽이 흡수하면 웨이퍼 중심/가장자리의 도달량은 단조 증가하지 않는다. Nakano 등 2026의 해석이 이러한 경계 효과를 다룬다. 단, 위 Robin 형태 및 모듈화는 본 보고서의 제안이며 장비별 D, k_s의 실측 범위: not found.

**분리한 커널 권고:** 직접 무충돌 K_b와 비열화 산란 K_s, 열화 확산 K_th를 따로 둔다. 기존 보고서의 단일 산란항 K_d는 이 둘을 합친 경험식일 때만 사용한다. 세 부류는 서로 배타적으로 계산한다.

$$
\Delta m_i=\Delta t\;\dot m_{\rm gross}(t)(T_{b,i}+T_{s,i}+T_{{\rm th},i})\,s_i-\Delta m_{{\rm resput},i}.
$$

i는 기판 셀, Δm_i [kg], Δt [s], 총방출률 dot m_gross [kg/s], T_{*,i}는 방출 질량 대비 해당 셀에 도달하는 분율, s_i는 도달 중 잔류 분율 [0,1], Δm_resput [kg]는 해당 스텝의 실제 제거량. 웨이퍼 두께 증분 Δh_i=10^9 Δm_i/(ρ_i A_i) [nm] (ρ_i [kg/m³], A_i [m²], 밀도가 해당 증분에서 일정할 때). 기존 막의 치밀화가 있으면 누적 질량과 부피 상태를 별도로 관리한다. 벽/마스크/타깃 회귀와 기판 비부착 재방출/잔류 기체를 포함한 물질수지로 ∑T≤1을 검사한다. 타깃에서 재방출된 원자는 새 방출 이벤트로 세되 기존 회귀 질량을 중복 계산하지 않는다. 근거 Rossnagel 1988, https://research.ibm.com/publications/deposition-and-redeposition-in-magnetrons ; Nakano 등 2026, https://doi.org/10.35848/1347-4065/ae4309 . 이 분할 커널 전체에 대해 독립 실측한 계수 세트: not found.

### 2.4 전력과 타깃 이력의 모델 실패 — 강한 양성 결과와 null 결과를 함께 사용

Rossnagel(1988, JVST A; 1990, IEEE Transactions on Plasma Science)은 기체 밀도의 전류 의존성과 수송에 영향을 미치는 희박화를 관측했다. 재료·가스·열전도율의 차이가 작동에 관여한다. https://research.ibm.com/publications/gas-density-reduction-effects-in-magnetrons ; https://research.ibm.com/publications/sputtered-atom-transport-processes . [조건부] 이는 전력 상향에 따른 수송 변화를 시험해야 한다는 근거이지 모든 장비에 특정 희박화 보정값을 넣으라는 근거가 아니다.

정반대의 null 사례: Merlo, Seo, Kawasaki, Sohngen, Bayu Aji, Shin, Taylor & Kucheyev(2026, J. Appl. Phys. 139, 184901), §III.A, Fig.1(a–c). B₄C full-face erosion 75 mm DC 타깃, Ar 30 mTorr(약 4 Pa), d=50 mm, 기판 홀더 240±30 °C, 기판 각도 0–90°, 100–2000 W. 0° 및 2000 W에서 약 9 μm/h를 얻었으며, R/P와 저자 산출 A_tran의 전력 의존성은 계측오차 범위에서 뚜렷하지 않았다. 단순 cosine의 기판 경사 의존성은 성립하지 않았다. 저자들도 이전 B₄C 연구에서 관측된 압력 무관 증착률의 원인이 희박화 외에 무엇인지 추가 연구가 필요하다고 했다. https://doi.org/10.1063/5.0317058 . 여기서 희박화 없음은 직접 기체 밀도를 측정하여 모든 희박화를 배제한 것이 아니라 저자 수송 지표로 검출되지 않았다는 뜻이다. 계산 예: 9 μm/h ÷ 2000 W = 0.00125 nm/(s·W), 특정 끝점의 기판 증착률/전력이며 총방출 kg/J 계수와 다르다.

[제안] 전력-증착 관계 R(P)=aP와 R(P)=aP[1+b(P/P_ref-1)]를 동일 보정군에서 비교한다. a [nm/(s W)], b 무차원, P_ref [W]는 기준 전력. 제한된 전력 범위 내에서만 두 번째 항을 쓴다. 보류군에서 b를 추가한 이득이 계측·공정 산포보다 작으면 단순 모델을 유지한다. 희박화 인자를 반드시 증가시키는 강제 제약 금지. 정확한 b 범용 범위 및 독립 실측: not found. R(P) 선형성이 절대 두께 공간 프로파일의 선형성을 보장한다는 근거도 not found.

## 3. (c) 계수의 실제 범위와 실패 경계: 출처의 측정 방식까지 구별

### 3.1 계수 사전의 분리

| 값/계수 | 보고 수치 및 조건 | 직접 측정인가? | 엔진 내 쓰임·주의 및 원문 |
|---|---|---|---|
| 열화 pd_th | Al 7.1, Cu 10.0, Mo 14.3 Pa·cm (0.071, 0.100, 0.143 Pa·m), Ar 350 K, 모사 1–10 Pa, 입사 Ar 이온 400 eV 가정 | MC 계산; 별도 기존 실험 전환과 비교, 직접 측정 아님 | 열화 위치 규모의 사전값. Nakano & Baba (2014), JJAP 53, 038002, p.5/Fig.3 https://surf.st.seikei.ac.jp/~nakano/manuscript/SpredMC-JJAPBN_Final.pdf |
| pλ | 0.8–1.7 Pa·cm; 에너지 의존 단면적 사용 계산값 | MC 논문에서 인용/추산, 직접 실측 아님 | 위 pd_th와 구분. 동일 저자 2014 p.6 https://surf.st.seikei.ac.jp/~nakano/manuscript/SpredMC-JJAPBN_Final.pdf |
| 온도 민감도 | MC에서 350→400 K로 바꾸면 pd_th 약 14% 증가 | 모델 민감도 | 고정 T_g 사용 금지 또는 민감도 분석. 같은 출처 p.6 https://surf.st.seikei.ac.jp/~nakano/manuscript/SpredMC-JJAPBN_Final.pdf |
| LJ 파라미터 | Si–Ar ε=53 meV, σ=3.146 Å | 문헌 인용 모형 계수 | σ는 LJ 길이 파라미터이지 충돌 단면적이 아님. Myers 등 (1992) §II.B https://doi.org/10.1063/1.351464 |
| Born–Mayer 파라미터 | Si–Ar U(r)=A exp(-br), A=5942 eV, b=3.664 Å^-1, 해당 근사 거리 0.8–1.9 Å | 계산 포텐셜 인용값 | 포텐셜 비교용; 다른 원자쌍·열에너지에 무조건 외삽 금지. Myers 등 (1992) §II.B https://doi.org/10.1063/1.351464 |
| 각도 지수 α | Shi 등에서 1.6 | 실험 비교로 조정; 독립 방출 측정 아님 | 마스크 포함 Si 실험 모델의 피팅값, 모든 재료에 사용하지 않음. Shi 등 (2020), §2.2 https://doi.org/10.3390/coatings10040357 |
| 기체 열화의 전환 | Ar/Kr 비교: 0.5–20 Pa 시험, 40/60 mm, 50 W; Kr, 5–10 cm의 장비에서 1–2 Pa에서도 열화 가능하다는 해석 | QCM 공간별 속도 직접 측정, 전환 해석은 MC | 압력 한 가지 임계값 대신 재료/가스/d/온도 기준. Nakano 등 (2026) https://doi.org/10.35848/1347-4065/ae4309 |
| 침식 폭 방향 | Ar 0.38 Pa에서 시간에 따라 약간 넓어짐, 1.0 Pa에서는 좁아짐; 100 W | 타깃 height gauge 반복 측정 | 이력 있는 침식 상태 q(s,t). Nakano 등 (2015) https://doi.org/10.3131/jvsj2.58.261 |
| 침식 폭 수치 | Cu, Ar 1 Pa, 20 sccm, 4 h, 평균 100 W: HPPMS 200 Hz/5% 폭 11.13 mm, DC 8.33 mm. 제거 질량 3.3 g vs 4.05 g | 학회 발표 직접 측정(높이계 분해능 0.01 mm) | DC/펄스 구분; 질량은 순침식량. Mori 등 (2023) Fig.1 https://doi.org/10.14886/jvss.2023.0_1P44 |
| 공간별 부착율, 재스퍼터율, 열화 후 벽·마스크 도달분율 | not found (장비에 전이 가능한 독립 계수) | 미확보 | 임의 숫자를 물리 상수로 저장하지 않음; 회귀 질량 문제 Rossnagel (1988) https://research.ibm.com/publications/deposition-and-redeposition-in-magnetrons |
| 선형 전력 계수 | Merlo 등 특정 끝점 R≈9 μm/h at 2000 W | 증착률 관측, R/P는 계산 | 특정 B₄C 위치와 조건만. https://doi.org/10.1063/5.0317058 |

위 열화 수치는 자유 공간에서 입자 평균 전진거리의 포화를 이용한 MC 결과이고, 실제 챔버에서 웨이퍼 증착률이 e^-1로 낮아지는 감쇠 길이가 아니다. 기존 일반 보고서의 KS pd_0, 여기의 pd_th, pλ는 차원이 같아도 서로 다른 관측량이다.

### 3.2 운영 범위 게이트와 수치 반례

Myers 등(1992)은 특정 수송 논의에서 pd<5 mTorr·cm(약 0.00667 Pa·m), 5–50 mTorr·cm(약 0.00667–0.0667 Pa·m), >50 mTorr·cm를 구분한다. 그 연구의 구간 분류는 해당 논문의 일반적 압력-거리 설명이며 다른 재료와 기하의 보편 경계가 아니다. 특히 저자 계산은 Ar–Si와 유한 챔버 및 상대적으로 높은 에너지의 도달 성분에 집중했다. https://doi.org/10.1063/1.351464 . Nakano & Baba(2014)의 Al/Cu/Mo 열화 pd가 다르게 나타나는 이유도 정의, 원자쌍, 초기 에너지와 온도가 다르기 때문이다. https://surf.st.seikei.ac.jp/~nakano/manuscript/SpredMC-JJAPBN_Final.pdf .

[유도] 무충돌 근사의 가벼운 판정은 χ=L/λ로 할 수 있다. 충돌이 모두 손실이라는 최악의 경우 무충돌 모델이 무시하는 초기 광선 질량 분율은 1−exp(−χ). 예로 이를 5% 이하로 제한하면 χ≤−ln(0.95)≈0.0513이다. 이 기준은 전체 방출 광선의 초기 충돌 가능성 제한이며, 실제 웨이퍼의 상대 오차 5% 보증은 아니다. 전체 기판에 거의 도달하지 않는 기하에서는 작은 산란 질량도 큰 상대 두께 변화가 가능하다.

Shi 등(2020) §2.3은 λ=85 mm 계산값과 d=70 mm를 비교해 직선 수송을 가정했다. 단순 지수 모델로 해석하면 χ=70/85≈0.824, 1−exp(−χ)≈0.561이다. 즉 λ>d라는 이유만으로 무충돌 분율이 거의 1이라고 결론내릴 수 없다. 이 계산은 논문의 λ를 전충돌 평균자유행로로 해석할 경우의 비판적 예시이며 실제 충돌 비율을 저자가 실측한 것이 아니다. 실험과 모형의 모양 일치가 절대 flux 및 충돌 물리의 정확도 검증이 아님을 보여준다. https://doi.org/10.3390/coatings10040357 .

[제안] 상태 선택 규칙:

| 모형 | 허용 조건 | 기각/전환 조건 |
|---|---|---|
| LOS-only | 기하 가시성과 방출 지도 측정됨; 경로별 χ 상한이 사전 할당 오차보다 작고 재도달 오차 시험 통과 | 뒷면/그림자 영역의 유의한 증착, 압력 변화와 잔차의 공간적 패턴 |
| LOS+단일 산란 경험식 | 동일 가스·타깃·마모·챔버의 독립 p/d 홀드아웃에서 통과 | B/E의 최대점, E/C 변화 방향 및 총질량 동시 재현 실패 |
| 다중 상태 커널 | 에너지 의존 수송 및 벽 흡수에 대한 MC/실측을 근거로 사전 생성 | 가스·자기장·벽 형상 또는 재료 변화에서 검증 범위 이탈, 중첩/역보간 불확도 |
| 별도 공정 프로필 | 반응성, HiPIMS, 고기판 바이어스, 다성분 및 미세 구조 | 해당 독립 데이터 확보 전에는 blanket 모델의 정확도를 승계하지 않음 |

근거 C01–C09, 특히 https://doi.org/10.35848/1347-4065/ae4309 ; https://doi.org/10.1063/1.351464 ; https://doi.org/10.14886/jvss.2023.0_1P44 . 이 게이트는 시뮬레이터 설계 제안이고 문헌 인증 허용범위가 아니다.

### 3.3 같은 타깃의 마모 지도 자체가 상태 변수여야 한다

Nakano, Saitou & Oya (2017, Surface and Coatings Technology 326, 436–442)는 75 mm × 5 mm Cu 타깃, 100 W, Ar 0.38–2.0 Pa에서 balanced/unbalanced 자기 구성을 비교했다. 고압에서 처음에는 침식 폭이 더 넓었지만 사용이 진행되면서 좁아져 폭의 순서가 역전됐다. 2 Pa 실험에서 깊이 약 4 mm에 도달하기까지 UBMS 약 24 h, BMS 약 40 h였다. https://doi.org/10.1016/j.surfcoat.2016.12.053 . 2015년 같은 그룹 논문에서 압력별 폭 변화의 방향 차이가 앞서 보고됨: https://doi.org/10.3131/jvsj2.58.261 .

[제안] q(s,t)와 타깃 깊이 H_e(s,t) [m]를 캐시 키 및 save/restore 상태로 관리한다. 타깃 순침식 속도를 \dot H_e=(J_out−J_back)/ρ_target로 표현할 수 있다(J_out, J_back [kg m^-2 s^-1]). 침식 지도는 총방출 지도와 같지 않으며 타깃 회귀가 유의하면 두 항을 분리해야 한다. 같은 누적 kWh에서 동일 마모 폭을 보장하는 법칙, 시간에 따른 방출 분포의 측정 원시 지도 및 장비 공통 마모계수: not found. 그러므로 누적 에너지만으로 마모를 재구성할 수 있는 조건부터 별도 검증한다.

### 3.4 반응성 스퍼터링은 단일값 입력 함수가 실패하는 다른 사례

Berg & Nyberg(2005, Thin Solid Films 476, 215–230), Fig.1–2는 반응성 기체 공급량을 증가/감소시키는 이력에 따라 타깃 상태, 침식률, 기체 부분압의 관계가 히스테리시스를 보임을 설명한다. https://doi.org/10.1016/j.tsf.2004.10.051 . 이 리뷰의 실험 곡선과 모델은 blanket 비반응성 DC의 반증 자체가 아니라 적용 영역 경계의 근거다. [제안] 타깃 피복률 θ_t∈[0,1]를 추가하여 dθ_t/dt=k_form(1−θ_t)−k_remove θ_t [s^-1]의 상태식부터 별도 검토한다. k_form, k_remove [s^-1]는 반응·스퍼터 제거 유효율로 구체 식은 반응물과 표면 상태에 따라 달라진다. 순방향/역방향 이력 검증 없는 채택 금지. 이 단순 상태식만으로 전체 챔버의 히스테리시스를 재현한다고 보장하지 않는다.

## 4. (d) 신규 공개 데이터 감사 — 절대 두께 맵의 증거와 결측을 나눈다

기존 보고서의 D1–D5를 재나열하지 않는다. 비판적 홀드아웃에 특히 유용한 새 자료를 다음과 같이 선택했다. '공개'는 확인 가능한 그림 또는 본문이며 기계 판독 원시 파일을 뜻하지 않는다.

### CD1. 마스크 개구를 통한 실제 두께 단면과 반복 측정 오차

Yingna Shi, Qiushi Huang, Runze Qi, Zhengxiang Shen, Zhong Zhang, Zhanshan Wang(2020), Theoretical and Experimental Study of Particle Distribution from Magnetron Sputtering with Masks for Accurate Thickness Profile Control, Coatings 10(4), 357. https://doi.org/10.3390/coatings10040357 ; https://www.mdpi.com/2079-6412/10/4/357 .

| 필드 | 논문 위치와 값 |
|---|---|
| 재료/전원 | §3 Si on Si, DC 40 W |
| 가스/압력 | Ar 5 sccm, p=0.2 Pa, 베이스 <3×10^-4 Pa |
| 타깃 | §2, 4-inch circular target, Fig.2 침식 링 사진/단면 모형 |
| 배치 | Fig.5–6, 타깃-기판 70 mm, 마스크 두께 1 mm, 홀 중심 간격 20 mm; Table 1, Fig.8–9에서 개구/거리 변경 |
| 관측값 | Fig.8: 홀 지름 3/6/10 mm, d1=62 mm d2=8 mm; Fig.9: 홀 지름 6 mm, d1/d2=62/8 및 57/13 mm. 하단 그래프의 점은 실측 단차, 선은 모델 |
| 기기 | §3 Fig.7, 광학 프로필로미터 Bruker Contour GT-X3, 10× 대물렌즈, 0.62×0.47 mm 측정 면적 |
| 오차 | §4.1–4.2, 반복 측정 기반 ±5 nm. 이 오차가 1σ인지 확대불확도인지 not found |
| 시간 | §4.3의 별도 계산 스윕은 2100 s. Fig.8–9 실제 실험의 각각의 노출 시간이 동일하게 2100 s인지 확인하지 못함: not found. 실측 레시피로 임의 전용 금지 |
| 원시 자료 | Fig.8/9 실측 그림 확인 가능한 본문 발췌; 원시 배열 CSV, 개별 반복 측정, 완전한 타깃 침식 실측 좌표, 교정 문서 not found |

핵심 반례: 동일 70 mm 거리에서 마스크 위치만 바꾼 Fig.9의 중심 단면이 볼록→오목으로 바뀌고 반치폭이 10.54→17.39 mm로 달라졌다. 가장자리 홀로 가면 대칭성도 저하된다. 저자는 반복 실측 평균에 맞춰 모형 파라미터를 조정했다고 명시한다. 따라서 공개 그림의 잘 맞는 선을 그대로 독립 검증이라고 인용하면 안 된다. Fig.10의 추가 스윕은 시뮬레이션으로 구분한다. 해당 자료는 마스크를 통한 국소 방사형/직경 단면이며 개방 원형 웨이퍼 전체의 2D 실측 맵이 아님을 명시한다. 출처 https://doi.org/10.3390/coatings10040357 .

### CD2. 같은 전력·기하에서 가스 교체와 압력 스윕: 중심·가장자리·뒷면 속도

Takeo Nakano, Soga Maeda, Md. Suruz Mian(2026), Particle transport in sputter deposition process using argon or krypton gas: effect of thermalization on deposition rate and thickness uniformity, Japanese Journal of Applied Physics 65, 040903. https://doi.org/10.35848/1347-4065/ae4309 . 저자 수락 원고: https://surf.ml.seikei.ac.jp/~nakano/manuscript/KrTrans-JJAP2026AM.pdf .

| 필드 | 본문/그림 |
|---|---|
| 실험실 형상 | 원통 챔버 직경 210 mm, 높이 250 mm, 축상 50 mm 지름·3 mm 두께 타깃 |
| 입력 | Ar 또는 Kr, 10 sccm, 0.5–20 Pa, 타깃-홀더 40/60 mm, DC 50 W, Al/Ti/Cu/Mo |
| 선행조건 | 새 타깃 30분 이상 sputter 후 전압 안정 확인; 공정압 MKS Baratron 626A 측정 |
| 공간점 | Fig.1, 중심 C, 중심에서 28 mm 떨어진 E 및 뒷면 B; QCM 개구 지름 8 mm |
| 관측량 | Fig.2에서 40 mm의 8개 가스/금속 조합 압력별 증착률. Fig.3은 계산된 열화 pd. Supplement Figs.S1–S8에 60 mm 포함 전체 데이터, Table S1 전압 |
| 계측 | INFICON SQM-160의 두께 분해능 0.1 nm, 두께-시간 기울기로 증착률을 계산 |
| 결측 | 0.1 nm는 분해능이지 표준불확도 아님. 각 시계열 원시 파일, 측정 지속시간, 전체 계측불확도, Supplement 원 파일 직접 확인 not found |

이 자료는 웨이퍼 전체 지도는 아니지만 가장 중요한 산란 방향 반증 시험이다. C,E,B를 동시에 맞추지 못하면 radial kernel의 정상적인 두께만으로 물리적 타당성을 주장할 수 없다. 동일 그룹의 2006 연구(https://doi.org/10.1016/j.vacuum.2005.11.005)와 후속 실험이므로 완전히 독립적인 타 연구실 반복으로 집계하지 않는다.

### CD3. 전력 선형성의 null 검증과 경사 반례

J. B. Merlo 등(2026), Effects of discharge power for magnetron sputter deposition of boron carbide films on tilted substrates, Journal of Applied Physics 139, 184901. https://doi.org/10.1063/5.0317058 .

§III.A Fig.1(a–c)는 기판 경사별 R, R/P, 수송 계수; Fig.2에는 일부 SEM 단면의 실측 두께와 오차 표기가 있다. 예: 0° 조건 100 W 및 2000 W의 막 두께 각각 6.3±0.1 μm, 6.7±0.1 μm. 이 두 값은 각 전력에서 동일 노출시간이었다는 뜻이 아니므로 두께비를 전력비와 비교해서는 안 된다. 전력-속도 관측에 Fig.1을 사용한다. 입력은 §2.4에 명시한 B₄C 조건이다. 막 두께 편차 표기의 완전한 불확도 예산, nm 단위 원시 radial wafer map, 개별 레시피의 시간 이력, 원시 CSV: not found. 따라서 출력은 R(P,α)용, radial wafer map용 아님.

### CD4. 타깃 자체 상태의 독립 계측

Nakano 등 2015/2017의 height gauge 침식 연구와 Mori 등 2023의 Fig.1은 웨이퍼 두께 지도가 아니라 방출원에 대한 독립적 입력 제약이다. https://doi.org/10.3131/jvsj2.58.261 ; https://doi.org/10.1016/j.surfcoat.2016.12.053 ; https://doi.org/10.14886/jvss.2023.0_1P44 . 순침식의 폭/깊이·질량을 서로 구분하여 검증한다. 증착 데이터로 구한 q를 동일 증착 데이터로 검증하는 순환을 피하기 위해 독립 타깃 측정을 보정 입력으로 활용한다. 모든 시간별 원시 표와 독립 방출률: not found.

### CD5. 선정 편향이 있는 ultrauniform 공개 보충자료 후보

Cheng 등(온라인 2023, 지면 2024, Crystal Growth & Design 24, 339–346), Realizing Ultrauniform Films at Wafer Scale through the Magnetron Sputtering Method. DOI https://doi.org/10.1021/acs.cgd.3c01048 . 오목 타깃으로 2-inch Si/SiO₂ 웨이퍼 Mo 막의 0.38% 비균일도를 보고했고, Fig.4e의 최균일 시편에 대한 직경 18개 위치 단차 프로파일이 보충 PDF에 있다고 명시한다. 이는 특정 기하에서 최적 조건이 존재하는 증거이나, 최균일 시편만 고르면 전체 실패율과 외삽 성능을 판단할 수 없다. 유료 본문 및 보충 파일 직접 접근 실패; 전체 power·distance·시간·기하 및 불확도, 원 데이터 표 not found. 초록만으로 시험 조건을 복원하거나 0.38%의 분모를 추정하지 않는다.

### 4.1 자료 적합도 결론

| 자료 | 신규 활용 | 절대 nm 직접 승인 가능? |
|---|---|---|
| CD1 | mask 위치 변화의 절대 단차 형상/부호, 반복오차 표기 | 조건부. 시간·완전 불확도 및 원 데이터 결측 |
| CD2 | p, gas, d에 따른 중심/가장자리/뒷면 속도와 비단조성 | 속도만; full radial map 아님 |
| CD3 | 전력선형성/기판 경사 대립 시험 | 속도만; radial map 아님 |
| CD4 | 타깃 마모원 입력 제약 | 입력 계측이며 웨이퍼 검증 아님 |
| CD5 | 최적 형상 결과의 선정 편향 및 곡면 타깃 후보 | 초록/보충 설명만, 승인 불가 |

**신규 조사에서 모든 요청 필드(전력, 실제 노출 시간, 기판과 타깃 전체 좌표, 공개 기계판독 원시 radial thickness map, 독립 보정 계수, 완전한 기기 불확도)를 한꺼번에 만족하는 공개 자료: not found.** 일반 보고서의 기존 데이터도 동일한 결측 문제가 있었다. 보고서에 명목 조건과 논문 그림을 제공한 것과 독립 정확도 검증 완료를 명확히 구별한다.

## 5. (e) 사전 등록한 반증 시험: 홀드아웃 설계와 기각 기준

핵심은 평균 두께 RMSE가 좋은 모형을 찾는 것만이 아니라 모형이 잘못된 물리 부호를 예측하는 순간을 찾아내는 것이다. 아래는 본 보고서의 제안이며 아직 코드를 실행하거나 데이터를 디지털화하여 검증하지 않았다. 공개 그림을 이미 열람한 본 보고서가 완전 맹검은 아니므로 별도 실험 담당자가 원자료를 봉인해야 한다.

### 5.1 시험 K0 — 코드 반증(실험 검증이 아님)

동일 링·무충돌 조건에서 n=1, R=0.03 m, d=0.02 m 및 0.08 m, r=0 주변의 곡률 부호를 비교한다. 이 값은 코드 시험을 위해 정한 가상 입력이다. 앞의 분석식에 따라 첫 조건은 양, 두 번째는 음이어야 한다. 전체 격자 양의 플럭스와 질량 분율 합 ≤1, 대칭 조건에서 x/y 회전 불변, 동일 레시피의 1초 적분과 여러 스텝 합산 수렴, 중간 상태 복원 후 결과 동일을 검사한다. 조건은 기하 유도에 기반한 시험이며 실험 데이터가 아니다. Swann의 유한 링 모델 배경 https://www.seas.upenn.edu/~nanosop/documents/Filmthicknessdistribution.pdf . 수치오차 예산은 실측 오차 예산보다 먼저 분리한다.

### 5.2 시험 K1 — 기존 논문과 다른 마스크 형상의 홀드아웃

CD1 Shi 등(2020)의 Fig.8a/b/c 및 Fig.9a의 d2=8 mm 조건을 보정군, Fig.9b의 d2=13 mm 조건 전체를 홀드아웃으로 정한다. Fig.9a와 Fig.8b가 동일 시편이면 중복 보정으로 세지 않는다. 논문이 보고한 최종 파라미터를 무조건 가져오면 이미 홀드아웃 결과가 들어갔을 수 있으므로 금지한다. 출처 https://doi.org/10.3390/coatings10040357 .

| 필드 | 등록 계약 |
|---|---|
| t=0 | Si 초기 증착막 0으로 가정, 타깃 침식 형태는 독립 측정하거나 보정군에서만 얻음 |
| t∈[0,T] | DC P(t)=40 W, Ar p(t)=0.2 Pa, 5 sccm, g=1 명목 일정, 타깃-기판 70 mm, 마스크 두께 1 mm, 개구 6 mm |
| 보정/보류 구분 | d1,d2=62,8 mm → 57,13 mm. 마스크 외 조건을 고정 |
| 종료 | t=T에 셔터 닫음(g=0). 실제 Fig.9b T 및 V/I 기록: not found. 상대 형상 평가만 먼저; 절대 nm 평가 전 T를 확보 |
| 예측 | 중심 홀 주위의 직경 단면 h(x), x=0 중심, h_max 및 양쪽 반치 교점 간 거리 W_50 [mm], 중심 오목도 S=h(r*)−h(0) [nm] 또는 정규화 값 |
| 자료 | Fig.9b 실측 점 별도 담당자가 추출, 그림 디지털화 오차 추산; 시뮬레이션 선을 실측으로 추출 금지 |

r*는 홀드아웃 결과를 보지 않고 보정군 좌표와 기하로 고정한다(예시 4 mm, 프로젝트 선정값). 반치 교점이 여러 개인 경우 외측 교점 간 거리를 사용하되 중심이 반치 아래이면 다봉 분포로 표시한다. S>0이면 국소 오목, S<0이면 국소 볼록(해당 r*의 비교에 한함). 실제 허용 Δ_W, Δ_S는 적용 목적에서 정한다. 반복오차 ±5 nm라는 이유만으로 무조건 ±5 nm 합격 또는 무조건 2σ라는 가정을 하지 않는다. 절대 두께가 비교 가능해지고 불확도 예산이 갖춰지면 nm RMSE와 최대오차를 추가한다.

### 5.3 시험 K2 — 새 Ar/Kr 데이터로 산란 모델의 반대 방향 재현

CD2 Nakano 등 2026의 40 mm Cu–Ar 압력군을 보정, 같은 타깃의 60 mm Cu–Ar 전체 압력군과 Cu–Kr의 40/60 mm 조건을 보류군으로 분리하는 계획. Kr용 단면적·방출 수율은 동일 결과 그림에 피팅하지 않고 별도 원자쌍 물성 자료를 확보한다. 부득이 독립 계수가 없으면 가스 교체는 정량 예측이 아닌 추세 시험으로 낮춘다. 실제 60 mm supplementary 데이터 원 파일 미확보: not found; 현재 접근 가능한 Fig.2 40 mm에서는 가스 교체만 도전 시험으로 활용 가능하다. 출처 https://doi.org/10.35848/1347-4065/ae4309 ; https://surf.ml.seikei.ac.jp/~nakano/manuscript/KrTrans-JJAP2026AM.pdf .

| 필드 | 등록 계약 |
|---|---|
| 입력 | 각 압력 실험은 서로 다른 run; 50 W DC, Cu 50 mm×3 mm, 40/60 mm 거리, 10 sccm, Ar/Kr, 보고 범위 0.5–20 Pa |
| 이력 | 점화 전 선행 sputter >30 min 및 전압 안정, 실제 V/I/p 시계열 not found; 측정 구간은 명목상 일정으로 가정 |
| 관측 | v_C, v_E, v_B [nm/s], y_E=v_E/v_C, y_B=v_B/v_C (C가 검출한계보다 충분히 클 때), p_peak,B [Pa] |
| 센서 관측 연산자 | 반경 4 mm 개구에 대한 평균으로 변환, 점 평가와 동일시하지 않음 |
| 기각 | 전면 저압 평탄→고압 감소, B의 증가 후 감소 및 고압 E/C 악화가 불확도 밖에서 관측되는데 예측이 반대 방향이면 실패 |
| 독립 데이터 조건 | p별 측정 시간/기울기 원시 자료 또는 논문 그림 추출의 오차 구분, 센서별 tooling과 밀도 교정, 전압 Table S1 확인 |

논문에서 제시한 E/C가 균일도의 두 점 대리지표임을 기억한다. 전체 웨이퍼 uniformity로 이름을 바꾸지 않는다. B 최대점은 측정한 이산 p의 argmax로 먼저 정의하고, 연속 피크 보간은 사전 정의한 방법과 불확도 안에서만 한다. 사전에 압력 샘플 격자에 맞춘 허용치를 고정할 수 있으나 그 격자를 확인하지 않았으므로 숫자 기준: not found.

### 5.4 시험 K3 — 전력 비선형 항이 무의미할 수도 있는지 검사

CD3의 동일 경사별 B₄C 데이터를 이용하여, 중간 전력 조건만 보정에 쓰고 최대/최소 전력 조건 전체를 보류한다. 75 mm full-face DC, Ar 30 mTorr, d=50 mm, 기판 홀더 240±30°C, 경사 α는 각 run의 고정 입력. Fig.1의 100–2000 W 범위. 절대 시간 이력 not found라 R [nm/s]를 사용한다. R/P [nm/(s·W)]의 잔차와 선형·비선형 모델의 홀드아웃 오차를 비교한다. 기존 데이터에서 이미 선형 결과를 알았으므로 이것은 사후 설계된 공개 재분석이며 완전 맹검은 아니고, 새로운 측정의 독립 사전 등록에 사용한다. https://doi.org/10.1063/5.0317058 .

비선형 모형의 RMSE 개선이 사전 정한 최소 유의 개선량보다 작다면 복잡한 모형을 채택하지 않는다. 비선형성의 부재를 입증하려면 단순히 유의확률이 큰 것과 등가성 기준 안에 드는 것을 구분한다. [제안] 양측 허용차 Δ_lin [nm/s]를 정한 뒤 R/P 또는 예측 차이의 불확도 구간이 허용 범위 안에 들어오는지 검사한다. 장비 실제 요구 Δ_lin: not found.

### 5.5 시험 K4 — 실제 공장 어댑터 승인용 새 실험

[제안] 단일 Cu–Ar DC 평면 타깃과 고정 평면 기판에 대해 최소한 (a) 낮은 충돌 깊이 조건의 공간 지도, (b) 두 압력에서 같은 타깃의 다른 거리, (c) 동일 E_el의 서로 다른 전력 이력, (d) 새 타깃과 노화 타깃, (e) 개방 기판 및 뒷면 witness를 실험군 단위로 분리한다. 장비 안전 승인과 실제 공정 범위를 먼저 확인하며 본 보고서가 임의의 장비 가동 레시피를 승인하지 않는다. p,d,P 수치는 장비의 검증된 envelope 내에서 정한다. 타깃 질량, 밀도, 마모 지도, 각도 분포, 실제 전력/압력/셔터 시계열을 보정 단계에서 획득. 실측 보류 웨이퍼 전면의 h(x,y)와 반복 웨이퍼 편차를 마지막에 공개한다. 관련 실험 설계 근거 Rossnagel 1988 https://research.ibm.com/publications/deposition-and-redeposition-in-magnetrons ; Nakano 2017 https://doi.org/10.1016/j.surfcoat.2016.12.053 ; Nakano 2026 https://doi.org/10.35848/1347-4065/ae4309 .

### 5.6 오차, 허용오차와 함정

기존 보고서의 RMSE를 유지하되 출력 두께 스케일과 모양을 따로 채점하고 정규화가 가리는 오류를 별도 드러낸다.

$$
\bar h_A=\frac{\sum_i A_i h_i}{\sum_i A_i},\qquad
e_i=\hat h_i-h_i,\quad
RMSE_A=\sqrt{\frac{\sum_i A_i e_i^2}{\sum_i A_i}},\quad E_{\max}=\max_i|e_i|.
$$

h_i, e_i, RMSE_A 및 E_max는 nm, A_i [m²]. 반경별 띠에서 A_i=π(r_{i,+}²−r_{i,-}²). 실측이 한 직경의 샘플뿐이고 대칭이 확인되지 않은 경우 면적 RMSE라고 부르지 않고 측정점 RMSE라고 기록한다. 비균일도의 예는 NU_half=100(h_max−h_min)/(2 \bar h_A) [%]; 문헌별 분모가 다르므로 원문 값을 비교하려면 같은 정의로 재계산해야 한다. 모델과 실측을 각각 자기 중심값으로 나누면 모든 스케일 오류가 사라진다. 예를 들어 예측=2×실측이면 중심 정규화 RMSE는 0이지만 절대 오차는 원래 두께와 같다(합성 반례). 따라서 절대 스케일은 보정군의 고정 참조값을 분모로 두고 홀드아웃 중심으로 보정하지 않는다.

[제안] 측정 오차의 독립성 가정도 검사한다. 비율 y=h_E/h_C의 일차 불확도 전파는

$$
u_y^2 \simeq \frac{u_E^2}{h_C^2}
+\frac{h_E^2 u_C^2}{h_C^4}
-\frac{2h_E\,{\rm Cov}(h_E,h_C)}{h_C^3}.
$$

u_E,u_C [nm] 또는 동일 속도 단위, 공분산은 그 단위의 제곱, u_y 무차원. 공통 QCM 교정, 공통 밀도, 공통 중심분모 때문에 독립 가정이 무효일 수 있다. h_C가 검출한계에 가까우면 비율 대신 절대 속도/두께를 사용한다. GUM 일반 불확도 전파 근거 https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; 제조사 보정 근거 https://www.inficon.com/media/8139/download/SQM-242-and-SAM-242_Operating-Manual.pdf?language=ko&v=1 .

판정 절차 [제안]:

1. 사용 목적에서 Δ_abs [nm], Δ_shape [pp], Δ_width [mm], Δ_rate [nm/s]를 정의한다. 실제 TAKT 제품 기준: not found.
2. 독립 반복과 교정으로 실측 표준불확도 및 입력 오차를 구하고, 수치 격자·시간수렴 오차를 모델 형태 오차와 분리한다. 입력 공분산까지 포함해 u_cmp를 산정한다.
3. 단일 지점의 보수적 합격 조건 예: |e_i|+k u_cmp,i≤Δ_abs. 단일 지점의 명확한 실패는 |e_i|−k u_cmp,i>Δ_abs. 그 사이는 inconclusive. k는 사용 목적·coverage와 분포에 따라 사전 결정하며 다점 동시 판정에는 다중비교 처리를 정한다.
4. 물리 방향 판정(오목/볼록 전환, 뒷면 peak 및 E/C 악화, 질량 보존)과 절대 오차 기준은 별도 게이트다. RMSE가 좋더라도 부호 게이트 실패면 모형 승격을 보류한다.
5. 허용오차·보정 자료 목록·파라미터·코드 해시·입력 이력·단위·측정 위치·관측 연산자를 미리 봉인한다. 보류군 본 후 파라미터 또는 허용치를 변경하면 그 자료는 새 보정군이 되고 새로운 독립 홀드아웃이 필요하다.
6. 그림에서 추출한 값의 pixel-to-axis 변환·로그축 여부·선/점 구분·반복 추출 차이를 별도 digitization uncertainty로 둔다. 원시 시계열 없이 논문 Figure fitting의 결과를 검증 완료로 기록하지 않는다.

원칙 출처 JCGM 100:2008 https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; ASME V&V 20-2009(R2021) https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 . 본 단계의 정확한 gate 값은 사전 계약 제안이지 해당 표준에 정해진 스퍼터링 합격값이 아니다.

## 6. 식별 가능성의 실패를 먼저 찾아야 한다

[유도] 기판 두께가 h=C_src·C_trans·s·t/ρ 로만 관측되는 단순 모델에서 C_src는 질량 플럭스의 규모 [kg m^-2 s^-1], C_trans는 무차원 수송 인자, s는 잔류율, t [s], ρ [kg/m³], h [m]이다. 하나의 두께 측정으로는 C_src와 C_trans·s/ρ를 분리할 수 없다. 가령 C_src를 두 배, C_trans를 반으로 두면 허용 가능한 분율 범위에서 동일 예측이다. 전체 지도가 있어도 방출각과 기체 산란이 반대 방향으로 작용해 비슷한 지도에 이를 수 있다. 따라서 복잡한 최적화가 높은 적합도를 얻었다고 계수가 독립 확인된 것이 아니다. 실험적으로 초기 각도 분포를 재구성할 필요가 있었던 Van Aeken 2008 및 모형 파라미터를 실측 평균에 맞춘 Shi 2020이 이 위험을 보여준다. https://doi.org/10.1088/0022-3727/41/20/205307 ; https://doi.org/10.3390/coatings10040357 .

[제안] 계수의 민감도 행렬 S_ij=∂h_i/∂θ_j의 열들을 파라미터 및 관측량의 기준 척도로 무차원화한다. 측정 공분산 C를 이용해 whitened sensitivity의 특잇값을 검사한다. 작거나 선형 종속에 가까운 특잇값이 있으면 분리 추정 불가능 또는 약하게 식별된 계수로 표시한다. 독립 타깃 지도, 저압 각도계측, 기체·압력 변화, 벽/뒷면 측정, 독립 밀도를 추가할 때 식별성이 개선되는지 비교한다. 수치 singular-value 임계치와 프로젝트 데이터: not found. 실제 측정 잡음 대비 계수 불확도 목표를 정해 임계치를 사전 결정한다.

또한 두께 센서의 관측 연산자는 점값이 아니다. CD2에서는 8 mm QCM 개구가 있으므로 \hat h_sensor=(1/A_ap)∫_ap \hat h(x)dA가 올바른 비교 후보이다. A_ap [m²]는 개구 면적, h [nm]. 개구의 형상·각도·tooling에 따른 실제 응답은 별도 확인한다. 압력별 신호와 플럭스 도달 각도까지 별도로 검증할 때만 서로 다른 physics block의 정확도 근거를 부여한다. https://surf.ml.seikei.ac.jp/~nakano/manuscript/KrTrans-JJAP2026AM.pdf .

## 7. 공통 물리 엔진에서의 도입 판정과 실패 이력 관리

[제안] 엔진은 '제안 모델 구현됨'과 '절대 물리량 검증됨' 상태를 분리한다. 다음 필드를 공정 어댑터의 물리 모델 카드에 둔다.

| 필드 | 요구 |
|---|---|
| Scope | 타깃 원자/가스 종류, 전원 방식, 압력·거리·전력·온도와 침식 상태 범위, 벽/마스크/회전 형상 |
| Mechanism | collisionless, prethermal scattering, thermal diffusion, reactive/ionized를 분리; 계수 타입과 단위 |
| Evidence type | direct_measurement / inverse_fit / literature_assumption / numerical_MC / synthetic_test / not_found |
| Counterexample | C01–C10 및 K0–K4, 관측 방향·잔차 단위·기각 원인·출처 |
| History | 누적 타깃 침식 지도, 셔터 이력, 압력/전원 파형, 벽 상태와 마지막 변경 이벤트, 캐시/restore 버전 |
| Decision | unsupported / fit_only / shape_validated / absolute_validated / out_of_scope / inconclusive |
| Validation | 별도 보정/홀드아웃 run ID, 측정 장비와 관측 연산자, 단위·허용오차와 판단 계약 hash |

범위를 벗어나는 입력에서 무조건 두께 숫자를 출력하기보다는 unsupported 상태와 어떤 계측이 빠졌는지를 반환하도록 한다. 게임의 시각 효과용 추정치는 별도 표시하되 공장 레시피 최적화나 결함 원인 판정에서 실측 검증이 된 물리로 취급하지 않는다. 두께 모델이 맞아도 막의 결정성, 응력, 저항률, 접착력, 결함 밀도까지 맞는다는 보장은 없다. Myers 1992는 서로 다른 도달 에너지/각도 분포를 보여주고 Merlo 2026은 전력과 경사에 따른 막 특성이 단일 증착률만으로 정해지지 않는 경우를 보고한다. https://doi.org/10.1063/1.351464 ; https://doi.org/10.1063/5.0317058 .

## 8. 조사 한계와 증거 등급

기존 보고서를 GitHub에서 읽고 그 문헌 목록과 겹치지 않는 문헌을 우선 검색했다. Myers 1992 및 Nakano & Baba 2014, Nakano 등 2026의 공개 PDF 텍스트를 확인했다. 2014년 수락 원고 p.5의 계수를 페이지 화면으로도 확인했으며 Myers 1992와 Nakano 2026의 PDF 페이지 화면 호출은 cache miss로 실패했다. Shi 2020 및 Merlo 2026은 검색에서 제공된 원 논문의 방법·결과 발췌를 읽었고 직접 열기에서는 429 또는 cache miss가 발생했다. Nakano 2006/2017과 Van Aeken 2008은 저널 초록/공개 본문 일부 및 기관 기록 위주이다. 접근하지 못한 본문이나 raw table을 열었다고 주장하지 않는다. CD1–CD5 그림의 실제 수치 추출, 원시 파일 다운로드 및 해시, 독립 파라미터 피팅, 시뮬레이터 실행은 미실시다. 일부 수치는 본문에서 직접 산출한 유도 예제로 문헌 관측 수치와 구별하였다. 완전한 공개 원시 radial thickness map·전력/시간/기하/기기 불확도 동시 충족, 보편적 부착·벽 손실 계수, 장비별 승인 허용오차, 독립 연구팀의 전면 재현 실패 자료는 not found.

핵심 원전 추가 목록(상세 위치는 각 절에 기재):

- S. M. Rossnagel (1988), Deposition and redeposition in magnetrons, Journal of Vacuum Science and Technology A. https://research.ibm.com/publications/deposition-and-redeposition-in-magnetrons
- S. M. Rossnagel (1988), Gas density reduction effects in magnetrons, Journal of Vacuum Science and Technology A. https://research.ibm.com/publications/gas-density-reduction-effects-in-magnetrons
- S. M. Rossnagel (1990), Sputtered atom transport processes, IEEE Transactions on Plasma Science 18, 878. https://research.ibm.com/publications/sputtered-atom-transport-processes
- A. M. Myers, J. R. Doyle, D. N. Ruzic (1992), Monte Carlo simulations of sputter atom transport in low-pressure sputtering: The effects of interaction potential, sputter distribution, and system geometry, Journal of Applied Physics 72, 3064–3071. https://doi.org/10.1063/1.351464
- T. Nakano, S. Baba (2006), Gas pressure effects on thickness uniformity and circumvented deposition during sputter deposition process, Vacuum 80, 647–649. https://doi.org/10.1016/j.vacuum.2005.11.005
- K. Van Aeken, S. Mahieu, D. Depla (2008), The metal flux from a rotating cylindrical magnetron: a Monte Carlo simulation, Journal of Physics D: Applied Physics 41, 205307. https://doi.org/10.1088/0022-3727/41/20/205307
- M. Horkel et al. (2010), Experimental determination and simulation of the angular distribution of the metal flux during magnetron sputter deposition, Journal of Physics D: Applied Physics 43, 075302. https://doi.org/10.1088/0022-3727/43/7/075302
- T. Nakano, S. Baba (2014), Estimation of the pressure-distance product for thermalization in sputtering for some selected metal atoms by Monte Carlo simulation, Japanese Journal of Applied Physics 53, 038002. https://surf.st.seikei.ac.jp/~nakano/manuscript/SpredMC-JJAPBN_Final.pdf
- T. Nakano, Y. Saitou, M. Ueda, N. Itamura, S. Baba (2015), Growth of Target Race Track Profile during Magnetron Sputtering, Journal of the Vacuum Society of Japan 58, 261–264. https://doi.org/10.3131/jvsj2.58.261
- T. Nakano, Y. Saitou, K. Oya (2017), Transient evolution of the target erosion profile during magnetron sputtering: Dependence on gas pressure and magnetic configuration, Surface and Coatings Technology 326, 436–442. https://doi.org/10.1016/j.surfcoat.2016.12.053
- Y. Shi et al. (2020), Theoretical and Experimental Study of Particle Distribution from Magnetron Sputtering with Masks for Accurate Thickness Profile Control, Coatings 10, 357. https://doi.org/10.3390/coatings10040357
- R. Mori, M. S. Mian, T. Nakano (2023), Transient evolution of target erosion profile in high power pulsed magnetron sputtering processes, JVS Annual Meeting 1P44 (학회 발표). https://doi.org/10.14886/jvss.2023.0_1P44
- T. Nakano, S. Maeda, M. S. Mian (2026), Particle transport in sputter deposition process using argon or krypton gas: effect of thermalization on deposition rate and thickness uniformity, Japanese Journal of Applied Physics 65, 040903. https://doi.org/10.35848/1347-4065/ae4309
- J. B. Merlo et al. (2026), Effects of discharge power for magnetron sputter deposition of boron carbide films on tilted substrates, Journal of Applied Physics 139, 184901. https://doi.org/10.1063/5.0317058
- S. Berg, T. Nyberg (2005), Fundamental understanding and modeling of reactive sputtering processes, Thin Solid Films 476, 215–230. https://doi.org/10.1016/j.tsf.2004.10.051

## 9. 반대 증거 관점이 우리 사례에 바꾸는 것 — 최종 권고 대응표

| 권고 ID | 기존 구현에 추가·변경할 사항 | 근거 URL |
|---|---|---|
| CR01 | 중심 고정 점원 모델 금지. 중심 최소/최대 전환의 분석 반례를 코드 시험으로 추가하고 실제 침식·마스크 지도 사용 | https://www.seas.upenn.edu/~nanosop/documents/Filmthicknessdistribution.pdf ; https://doi.org/10.3390/coatings10040357 |
| CR02 | 압력 상승=균일화 가정 삭제. 보이지 않는 뒷면·가장자리의 비단조 반증을 별도 검증 | https://doi.org/10.1016/j.vacuum.2005.11.005 ; https://doi.org/10.35848/1347-4065/ae4309 |
| CR03 | 무충돌 λ, 운동량 전달, 열화 pd_th, KS pd_0를 구분하고 Ar/Kr/재료별 검증 범위 저장 | https://doi.org/10.1063/1.351464 ; https://surf.st.seikei.ac.jp/~nakano/manuscript/SpredMC-JJAPBN_Final.pdf ; https://doi.org/10.35848/1347-4065/ae4309 |
| CR04 | 방출 각도와 도달 각도, 에너지·각도 결합을 분리; 두께만 맞춘 MC 또는 cosine 계수의 독립성 승인 금지 | https://doi.org/10.1063/1.351464 ; https://doi.org/10.1088/0022-3727/41/20/205307 ; https://doi.org/10.1088/0022-3727/43/7/075302 |
| CR05 | 전력 비선형 보정은 반드시 검증; null인 B₄C 사례를 대조군으로 사용하고 선형 모델도 후보 유지 | https://research.ibm.com/publications/gas-density-reduction-effects-in-magnetrons ; https://doi.org/10.1063/5.0317058 |
| CR06 | 타깃 침식 프로파일·전원 모드·선행 이력을 상태로 소유; 타깃 회귀 질량 분리 | https://doi.org/10.3131/jvsj2.58.261 ; https://doi.org/10.1016/j.surfcoat.2016.12.053 ; https://doi.org/10.14886/jvss.2023.0_1P44 ; https://research.ibm.com/publications/deposition-and-redeposition-in-magnetrons |
| CR07 | 반응성 스퍼터를 blanket DC로 외삽하지 않고 타깃 피복 이력 모델 분리 | https://doi.org/10.1016/j.tsf.2004.10.051 |
| CR08 | QCM 분해능과 실제 측정 불확도를 구별, 밀도/tooling 보정 및 관측 개구의 평균을 적용 | https://www.inficon.com/media/8139/download/SQM-242-and-SAM-242_Operating-Manual.pdf?language=ko&v=1 ; https://surf.ml.seikei.ac.jp/~nakano/manuscript/KrTrans-JJAP2026AM.pdf ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e |
| CR09 | 마스크/기체/거리/전력/마모 조건 단위 홀드아웃, 부호+절대 두께+불확도 사전 계약; 미확보 입력은 not found로 유지 | https://doi.org/10.3390/coatings10040357 ; https://doi.org/10.35848/1347-4065/ae4309 ; https://doi.org/10.1063/5.0317058 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 |
| CR10 | 최균일 사례 선정 편향과 보정/검증 누수를 차단; 독립 절대 radial map 확보 전 실측 정확도 승격 보류 | https://doi.org/10.1021/acs.cgd.3c01048 ; https://doi.org/10.3390/coatings10040357 ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e |
