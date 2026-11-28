---
id: M116-webgpt
question_id: M116
domain: manufacturing-processes
source: webgpt
title: 레이저 절단 속도와 절폭·보조 가스 소모
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — LASER_CUTTING 행의 공정 모델·실측 연결 한계
---
# M116 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M116 연구 보고서 — 판재 레이저 절단의 절단폭(kerf), 관통 여부 및 보조가스 사용량을 위한 이산시간 축약 물리 모델

- 조사일: 2026-11-28
- 목적: 공장 시뮬레이터에서 공작물의 실제 형상 변화와 공정 자원 장부를 연계할 수 있는 검증 가능한 최소 모델을 선정한다.
- 조사 방법: 일반 웹 검색으로 표준기관, 학술지 원문, 대학 공개 저장소를 조사했다. Deep Research 미사용. 원문 열람과 표·그림 위치 확인을 우선했으며, PDF 화면 캡처는 시도했지만 일부 캐시 오류로 실패하여 텍스트로 확인한 값만 전사했다. 열람하지 못한 세부 표·계수와 확인되지 않은 계측 정보는 not found로 표시한다.
- 표기: **[확립]** 보존법칙·표준의 명시 범위·실험으로 직접 관찰한 사실; **[관행]** 문헌에 나타난 시험 또는 운전 방법; **[조건부/논쟁]** 특정 조건의 결과, 해석·전이 가능성이 불확실한 사항; **[제안]** 본 보고서에서 유도하거나 설계한 시뮬레이터 모델 및 검증 계약(기존 표준이나 검증 결과로 오인하지 말 것). not found는 이번 공개 원문 조사에서 확인하지 못했다는 뜻이지 존재하지 않는다는 단정이 아니다.

## 0. 요약과 채택 결론

**추천: 광학-열에너지 관통 게이트 + 국소 절단폭 응답모델 + 압축성 노즐 유량 적분 + 별도의 드로스 품질 게이트.** 공정 전체를 단일 P/v 회귀로 처리하지 않는다. 용융에 필요한 에너지와 용융물 배출 능력은 서로 다른 조건이다. Lind 등의 실험·해석에서 절단 전면의 흡수와 단면적이 속도 한계에 영향을 주고, Orazi 등의 실험에서는 같은 레이저 출력에서도 노즐 종류에 따라 관통 여부와 가스 소비가 달라졌다. 출처: https://doi.org/10.1007/s00170-023-11215-5 ; https://doi.org/10.3390/met9121257 .

| 모듈 | 첫 구현 | 검증 상태/채택 수준 |
|---|---|---|
| 에너지·관통 | 흡수출력과 용융 엔탈피·전도손실의 수지, 최소 필요 절단 단면의 에너지 부족 판정 | 보존식은 확립; 관통 충분조건은 아님. 조건부 모델 |
| 폭 | 상·하단 폭 또는 평균 폭의 재질·장비별 저차 회귀/보간, 초점 caustic을 입력으로 유지 | Ti6Al4V 공개 표의 수치 비교 가능; 상하단 분리 폭은 별도 S235 자료. 전역 공통 계수 채택 금지 |
| 가스 | 실제 유량 적분을 최우선; 결측시 노즐별 압축성 유량식 또는 실측 유량표 | 공개 노즐 유량표로 국소 검증 가능; 실제 절단 중 유량·기준조건 추가 확인 필요 |
| 드로스 | 관통과 독립적인 실측 품질 응답/분류, 속도 양끝 위험 | 실험상 배치별·속도별 영향이 다름; 보편 함수 not found |
| 공정 완료 | 전체 경로에 대해 관통 성공 및 품질 요구 충족, 실패시 재작업·검사 분기 | 구현 제안, 실제 장비별 검증 필요 |

근거: Lind et al. (2023), International Journal of Advanced Manufacturing Technology, https://doi.org/10.1007/s00170-023-11215-5 ; Vora et al. (2021), Metals, https://doi.org/10.3390/met11091461 ; Thomas et al. (2025), International Journal of Advanced Manufacturing Technology, https://doi.org/10.1007/s00170-025-16899-5 ; Mahrle et al. (2023), Journal of Laser Applications, https://doi.org/10.2351/7.0001015 ; Orazi et al. (2019), Metals, https://doi.org/10.3390/met9121257 .

가정: 우선 연속파(CW) 금속 판재의 직선 정상상태 용융 절단, 질소 보조가스, 일정 재질 및 두께, 동축 노즐을 적용 대상으로 삼는다. 산소 반응 절단은 별도 프로파일, 박막 구리·배터리 전극의 고속 증발/복합재 절단과 펄스·초단펄스 절단은 별도 공정 모델로 둔다. 이는 구현 범위 선택이지 물리적으로 불가능하다는 주장이 아니다. 실제 장비의 입력 이력·재질값·제품 허용오차는 사용자에게 제공되지 않았으므로 가상 기준을 생산 사양으로 제시하지 않는다.

## 1. (a) 공정 경계와 관측량

### 1.1 공정 경계

[확립] 용융 절단에서 레이저로 재료를 용융하고 가스 제트로 용융물을 배출한다. 잘려나가는 통로의 기하와 유동 조건이 품질에 영향을 준다. Mahrle, Wanski, Zeuner, Herwig, Zimmermann (2023), Journal of Laser Applications 35, 032001, https://doi.org/10.2351/7.0001015 ; Thomas, Powell, Speker, Hesse, Hagenlocher, Graf (2025), International Journal of Advanced Manufacturing Technology 141, 3167–3179, https://doi.org/10.1007/s00170-025-16899-5 .

[제안] 시작 사건을 소재 고정·가스 선행 공급 시작, 종료 사건을 절단 검사 완료로 정한다. 세부 상태는 idle, gas_preflow, pierce, steady_cut, corner_or_ramp, gas_postflow, inspect, complete/rework/fail로 나눈다. 부품의 공정 전후 상태는 두께 지도, CAD 절단 경로, 분리 여부, 절단 상·하 폭, 가공면 품질, 제거 질량 및 드로스 지표다. 소재 자체 변화와 utility 원장을 분리하되 같은 시간축·작업품 ID로 기록한다. 정상 절단 모델로 pierce를 계산하지 않는다.

권장 계측 위치:

- 광학 경계: 절단 헤드 광학계를 지난 공작물 입사면의 출력 P, 파장, beam profile/caustic. 레이저 정격이나 전원 소비를 P와 혼용하지 않는다.
- 가스 경계: 장비 유입 유량계 또는 절단 헤드 공급관의 유량·온도·압력. 가스 공급 총량과 실제 kerf 내부로 들어가는 양은 다른 관측량이다.
- 재료 경계: 가공 전 판재 두께·재질·표면 상태, 가공 후 절단 단면 및 부착물. 절단 실패 시 재료가 자동으로 분리되었다고 처리하지 않는다.

설계 근거: ISO 11554:2025 https://www.iso.org/standard/85866.html ; ISO 11146-1:2021 https://www.iso.org/standard/77769.html ; ISO 14511:2019 https://www.iso.org/standard/76490.html ; 절단·가스 유동 실험 https://doi.org/10.3390/met9121257 ; Thomas et al. https://doi.org/10.1007/s00170-025-16899-5 .

### 1.2 입력량과 계측 규약

| 입력 | 기호 / 기본 단위 | 권장 계측 및 로그 | 근거 URL |
|---|---|---|---|
| 판재 두께 | h [m], 표시 mm | 교정 마이크로미터로 절단 경로 주변 여러 위치 측정; 평균과 국소 변동, 측정점, 코팅 유무 저장 | ISO 3611:2023 https://www.iso.org/standard/77951.html |
| 초점 최소 직경, 초점 위치 | d_f [m], z_f [m] | 빔 프로파일러로 다수 z 위치에서 caustic 측정; 2차 모멘트 직경인지, Gaussian 1/e² 직경인지 기록. z=0은 상면, 양의 z는 판재 안쪽이라는 내부 규약 | ISO 11146-1:2021 https://www.iso.org/standard/77769.html ; Lind Fig. 4 https://doi.org/10.1007/s00170-023-11215-5 |
| 빔 전파 | z_R [m], M² [-], λ [m] | 빔 waist, 발산, 축별 M², 빔 형상·편광 기록. 공급 파이버 코어 직경을 실측 초점으로 대체하지 않음 | https://www.iso.org/standard/77769.html ; https://doi.org/10.2351/7.0001015 |
| 실제 이송속도 | v [m/s] | CNC 축 위치/경로와 timestamp로 실제 속도 계산; 코너 감속·정지 포함. 위치 정확도 시험과 동적 속도 검증은 별개 | ISO 230-2:2014 https://www.iso.org/standard/55295.html ; https://doi.org/10.1007/s00170-025-16899-5 |
| 입사 레이저 출력 | P [W] | 적합한 파워미터로 입사 광출력 교정, 출력명령과 구분; CW 평균과 실제 시간 이력 저장 | ISO 11554:2025 https://www.iso.org/standard/85866.html |
| 보조가스 | gas_id, p_0,p_b [Pa abs], T_0 [K], ṁ_g [kg/s] | 가스별 교정 질량유량계, 정체압/배압 측정; 게이지압/절대압 구분. 유량계 표시 L/min이면 그 기준 온도·압력 명시 | ISO 14511:2019 https://www.iso.org/standard/76490.html ; Orazi §5, Table 3 https://doi.org/10.3390/met9121257 |
| 노즐 | d_t [m], s_n [m] | 최소 유로 직경, 출구직경, 노즐 형상 ID, 노즐-판재 간격, 마모·편심 기록 | Orazi Table 1 https://doi.org/10.3390/met9121257 ; Mahrle Table IV https://doi.org/10.2351/7.0001015 |
| 재료 물성 | ρ [kg/m³], c_p(T) [J/(kg·K)], L_f [J/kg], T_m [K] | 재질 성적서·밀도·열량 측정 또는 출처가 지정된 물성 데이터. 배치/표면/초기온도 저장 | Lind Table 1 https://doi.org/10.1007/s00170-023-11215-5 ; Mahrle Table III https://doi.org/10.2351/7.0001015 |

[제안] 로그는 UTC 또는 동일 경과시간(s), 품번, 소재 lot, 장비 ID, 노즐 ID, 운전 모드, 실측/명령 값 구분, 단위 및 표준불확도, 샘플 유효 여부를 포함한다. 가스 사용량 적분은 선행·후행·피어싱 및 실패 시간도 포함해야 한다. 표준의 공개 초록은 확인했지만 세부 장비 설정·교정 절차의 유료 본문 전체는 not found(이번 접근 범위). ISO 조항 준수나 인증을 주장하지 않는다.

### 1.3 출력·품질 지표의 정의

[제안] 경로 호길이 x∈[0,L], 깊이 z∈[0,h]에서 폭 w(x,z)를 절단 경로 진행 방향에 수직인 제거 공간의 거리로 정의한다. 단면 현미경의 상면 폭 w_i=w(x,0), 하면 폭 w_o=w(x,h), 최소 폭 w_c=min_z w(x,z), 최소점 z_c를 측정한다. Thomas et al. (2025) §2, Fig.1의 계측과 일치하는 정의: https://doi.org/10.1007/s00170-025-16899-5 .

$$
F(x)=\int_0^h w(x,z)\,dz,\qquad
\bar w_z(x)=F(x)/h.
$$

F [m²]는 절단 횡단면적, 평균 폭 [m]. 상하 폭이 선형 연결되는 사다리꼴 가정이면 F≈h(w_i+w_o)/2. 수축부가 있는 절단면은 이 근사를 별도 검증해야 한다(Thomas Fig.1).

$$
\bar w_L=\frac{\int_{L_{\rm ok}} \bar w_z(x)\,dx}{L_{\rm ok}},\quad
f_{\rm through}=L_{\rm ok}/L_{\rm cmd},\quad
V_{\rm kerf}=\int_{L_{\rm ok}} F(x)\,dx.
$$

L_cmd [m]는 명령 절단 경로 길이, L_ok [m]는 확인된 관통 길이. 실패 구간을 폭 0으로 넣어 평균 품질을 개선하지 않는다. 관통 길이가 0이면 폭 평균은 미정(null). V_kerf [m³]는 기하학적 제거공간 추정값으로, 드로스가 남는 경우 실제 장비 밖으로 제거된 질량과 동일하다고 간주하지 않는다. 부품 질량과 스크랩을 별도 추적한다.

[제안] 드로스 높이 D(x) [µm]는 원래 하면 기준으로 돌출된 부착 용융물의 높이, D_max=max_x D(x), D_mean=(1/L_eval)∫D(x)dx, 드로스 불량 길이비 f_D=(1/L_eval)∫1[D(x)>D_lim]dx. L_eval은 실제 검사 길이, D_lim은 제품 사양. 양측 평균, 최댓값, droplet 폭·높이 평균, 면적당 질량을 서로 다른 필드에 저장한다. Vora의 dross와 Thomas의 최대 burr 높이는 같은 지표로 간주하지 않는다. 근거: Vora et al. Fig.1 https://doi.org/10.3390/met11091461 ; Mahrle et al. §II.C https://doi.org/10.2351/7.0001015 ; Thomas et al. §3 https://doi.org/10.1007/s00170-025-16899-5 .

ISO 9013:2017 + Amd 1:2024는 열절단 기하 품질 분류 및 공차에 관한 표준이다. ISO 공개 범위의 레이저 절단 두께는 0.5–32 mm. 이 범위는 본 모델의 정확도 검증 범위가 아니다. 도면 또는 납품 조건에 참조된 경우 적용한다. 출처: https://www.iso.org/standard/60321.html . 전체 표준의 세부 등급별 공차를 이 조사에서 확보하지 못했으므로 not found. 제품마다 합의된 도면 사양을 입력해야 한다.

## 2. (b) 지배식 — 에너지, 절단폭, 불완전 관통

### 2.1 단위 길이 에너지와 용융 요구량

[확립] Lind, Hagenlocher, Weckenmann, Blazquez-Sanchez, Weber, Graf (2023), International Journal of Advanced Manufacturing Technology 126, 1527–1538, §2 Eqs. (1)–(4), https://doi.org/10.1007/s00170-023-11215-5 는 용융 절단의 에너지 수지를 절단폭 단면과 용융량, 열전도 손실에 연결한다.

$$
P_{\rm abs}=\eta_A P,\quad
P_{\rm melt}=FvH_v,\quad
H_v=\rho H_m,\quad
H_m=\int_{T_i}^{T_m}c_p(T)\,dT+L_f.
$$

| 기호 | 단위 | 의미/분모 |
|---|---|---|
| P | W=J/s | 공작물에 입사한 광출력 |
| η_A | 무차원 | 입사 광에너지 중 공정 영역에 흡수된 몫, 분모 P |
| P_abs | W | 흡수 광출력 |
| F | m² | 이동방향 수직 kerf 단면적 |
| v | m/s | 실제 경로 진행 속도 |
| H_m | J/kg | 초기온도에서 용융점까지 가열 및 용융하는 질량당 엔탈피 |
| H_v | J/m³ | 재료 단위 체적 용융 엔탈피 |
| T_i,T_m | K | 초기 온도와 용융점. 합금은 유효 용융 엔탈피 사용 가능 |
| L_f | J/kg | 용융 잠열 |
| P_loss | W | 열전도 및 기타 손실(광학 반사와 중복 금지) |
| P_ox | W | 산화 등 화학반응에서 절단 영역에 전달되는 유효 열출력 |

[제안/보존법칙 유도] 광학·반응·열손실을 분리한 일반화 수지:

$$
\eta_A P+P_{\rm ox}=FvH_v+P_{\rm loss}+P_{\rm other}.
$$

P_other [W]는 별도로 모델링하는 증발, 용융점 초과 가열 등. H_m에 과열 엔탈피를 포함했다면 해당 과열 항은 P_other에서 제외한다. 질소 CW 용융 절단의 최초 구현은 P_ox=0, P_other=0, P_loss=P_cond라는 명시적 근사로 제한한다. 산소 절단의 반응열을 생략하면 물리적 해석이 달라진다. Golyshev et al. (2015), Quantum Electronics 45, 873–878, https://doi.org/10.1070/QE2015v045n09ABEH015739 ; Lind https://doi.org/10.1007/s00170-023-11215-5 .

v>0인 구간의 단위 길이 에너지:

$$
e_{\rm inc}=P/v,\quad e_{\rm abs}=\eta_A P/v,\quad
e_{\rm net}=\frac{\eta_A P+P_{\rm ox}-P_{\rm loss}-P_{\rm other}}{v}.
$$

모두 J/m. 단위 변환은 P[W]/(v[m/min]/60)=J/m, 또는 P[W]/(1000v[m/min]/60)=J/mm. 길이당 열량과 부피당 열량을 혼용하지 않는다.

$$
e_{\rm req}=FH_v=h\bar w_z H_v,\qquad
E_{\rm abs,V}=\frac{P_{\rm abs}}{Fv}.
$$

e_req는 J/m, E_abs,V는 J/m³(또는 J/mm³, 1 J/mm³=10^9 J/m³). E_abs,V의 분모는 제거공간 체적 유량이다. 참고로 P/v는 입사 에너지이고, 실제 흡수나 제거 엔탈피 그 자체가 아니다.

### 2.2 열손실과 관통 에너지 게이트

[조건부] Lind Eq.(3)의 P_cond=ℓ_cond h 모델을 사용하면 ℓ_cond [W/m]는 두께당 손실출력이다. 논문에서는 특정 속도·폭에서 계산한 값의 제한적 근사가 사용되었다. https://doi.org/10.1007/s00170-023-11215-5 .

[제안] CAD/광학·폭 응답에서 먼저 독립적으로 필요한 관통 단면 F_req를 정한다. 에너지 충분성 지표를 계산한다.

$$
S_E=\frac{\eta_A P+P_{\rm ox}-P_{\rm loss}-P_{\rm other}}{v H_v F_{\rm req}},\qquad
v_{\rm lim,E}=\frac{\eta_A P+P_{\rm ox}-P_{\rm loss}-P_{\rm other}}{H_v F_{\rm req}}.
$$

S_E 무차원, v_lim,E [m/s]. 분자 음수이면 가용열을 0으로 두고 실패/미정으로 처리한다. 고정 F_req·손실·흡수라는 가정 아래 S_E<1은 목표 단면을 완성하기에 에너지가 모자란 상태, S_E≥1은 에너지 조건만 충족한다는 뜻이다. 관통의 충분조건은 아님. 불확도 범위의 S_E가 1을 가로지르면 uncertain을 반환한다. 실제 속도 한계 v_lim은 가스 배출 조건을 함께 검사하여 정한다. v_lim,E 식은 입력에 따라 η_A, F, P_loss가 변화하면 암시적 방정식이므로 상수화한 조건에서만 명시적으로 쓴다.

평균 후보폭 w_req에서 등가 가공 깊이를 부가 진단으로 제공할 수 있다.

$$
h_{\rm eq}=\min\left(h,\max\left(0,\frac{e_{\rm net}}{H_v w_{\rm req}}\right)\right).
$$

h_eq [m]. 이는 에너지로 용융 가능한 등가 깊이이지 실제 홈 깊이의 물리적 예측이 아니다. 실제 미관통 깊이의 시간해상 실측에 대한 동일 모델 검증은 not found. 실패 모드에서 하단 폭을 h_eq로부터 임의 계산하지 않는다.

Lind, Fetzer, Hagenlocher, Blazquez-Sanchez, Weber, Graf (2020), Journal of Manufacturing Processes 60, 470–480, 10 mm 알루미늄 및 스테인리스에서 1000 Hz X-ray로 loss of cut의 전이 형상을 조사했다. 관통 실패 부근에서 하부 절단폭 및 입사각 변화가 관찰되어 정상상태 식을 실패 구간에 그대로 외삽하는 것은 적절하지 않다. 공개 초록/출판사 페이지: https://doi.org/10.1016/j.jmapro.2020.10.068 . 전체 순간별 수치 원장 not found.

### 2.3 광학-기하 축약: 폭을 에너지 수지 하나로 역산하지 말아야 하는 이유

[확립/조건부] Lind et al. (2023) Eq.(6)은 waist와 Rayleigh 길이에 기반한 빔 직경 함수이며 Eq.(5)는 최대 속도에서 절단 전면의 평균 입사각을 단순화한다. https://doi.org/10.1007/s00170-023-11215-5 .

$$
d(z)=d_f\sqrt{1+((z-z_f)/z_R)^2},\qquad
\theta_{\rm max}=\arctan\left(\frac{h}{d(0)/2+d(h)/2+2a}\right).
$$

d(z), d_f, z_R, z_f, a [m]. a는 진행방향 빔 진동의 반진폭, 정적 빔이면 0. θ_max [rad]는 논문의 최대 속도 전면 평균 입사각 근사. 원형 Gaussian 계열에서 z_R=π(d_f/2)^2/(M²λ)라는 관계를 사용하되 d_f의 정의와 동일 빔 규약이어야 한다. 빔이 비원형이면 축별 caustic 실측값을 저장한다. 초점면 위치는 속도, 재료 두께와 함께 취급한다. 빔 외형이 물질 제거 경계와 정확히 같다고 보장할 수 없다.

[제안] 최초 폭 모델은 다음 둘 중 하나를 재질별 선택한다.

**A. 광학기하 + 국소 보정 (장비 실측 caustic 확보 시):**

$$
w_{\rm pred}(z)=\beta(z;{\cal R})\,d(z),\quad
F_{\rm req}=\int_0^h w_{\rm pred}(z)\,dz.
$$

β는 무차원 실험보정, R은 재료·두께·출력·속도·초점·가스·노즐 조합. 단순한 버전에서는 β_i,β_o를 별도로 피팅하고 필요한 경우 β_c 및 z_c까지 둔다. β=1을 검증된 계수로 취급하지 않는다. 관련 원리는 Lind의 절단 단면 모델과 Thomas의 상/하/수축부 실측에서 확인된다. https://doi.org/10.1007/s00170-023-11215-5 ; https://doi.org/10.1007/s00170-025-16899-5 .

**B. 고정 장비·재료·두께 프로파일의 국소 회귀(beam 정보 부족 시):**

$$
w_{\rm pred}=b_0+b_P P+b_v v+b_p p_g,
$$

필요하면 z_f·s_n의 효과와 상호작용을 추가하되 독립 실험량이 충분할 때만 한다. 모델 계수 단위는 사용하는 P, v, p_g 및 w의 단위에서 정해진다. Vora et al.의 식과 실측 데이터는 §4에 정리한다.

에너지 한계로부터 w_E=e_net/(hH_v)를 계산할 수 있지만, 이는 가능한 평균 폭의 에너지 상한이지 독립적인 실제 절단폭 예측이 아니다. w_pred를 w_E로 강제로 줄이고 다시 S_E를 계산하면 에너지가 항상 만족되어 불완전 관통 검출이 무력화된다. 따라서 이 방식 금지. w_E<w_pred라면 목표 단면의 에너지 실패, w_E≥w_pred라도 배출 조건을 별도 검증한다.

### 2.4 산소 절단 분기와 물성 식별

[확립] 산소 보조 절단에서는 철 산화 반응으로 에너지가 공급될 수 있다. Golyshev et al. (2015) 실험은 저탄소강의 산소 절단에 관한 것이므로 질소 용융 절단에 그 수치를 그대로 쓸 수 없다. https://doi.org/10.1070/QE2015v045n09ABEH015739 .

[제안] 별도 산소 프로파일에서만 P_ox=ṁ_Fe,ox Δh_ox η_ox [W], 여기서 ṁ_Fe,ox [kg/s]는 실제 산화된 철 질량률, Δh_ox [J/kg]는 산화된 철 질량 기준 반응 발열량의 양의 크기, η_ox [-]는 절단 부위에 유효한 분율. 산화물 조성·반응분율 및 화학열 계측 없이 P_ox를 독립 식별하기 어려우므로 기본값 not found. 공급 산소 유량 전부가 반응했다고 놓지 않는다.

한 실험의 폭과 속도만으로 η_A와 ℓ_cond, H_v, β 모두를 동시에 피팅하면 각 계수를 독립 검증하지 못한다. η_A는 광흡수 시험, H_m은 물성/열량 시험, 유량 계수는 무가공 노즐 시험, β는 단면 시험으로 분리하는 설계를 권장한다. 측정 모델의 불확도 근거: JCGM 100:2008 https://doi.org/10.59161/JCGM100-2008E ; 광흡수 실험 https://doi.org/10.1070/QE2015v045n09ABEH015739 ; 유량 실험 https://doi.org/10.3390/met9121257 .

## 3. 보조가스 물리와 드로스 모델

### 3.1 우선순위: 유량계 → 노즐별 유량표 → 압축성 노즐식

[확립] 기체 질량보존 ṁ=ρ_g u A와 이상기체 등엔트로피 노즐식으로 유량을 추정할 수 있다. 압축성 유동의 최소 단면에서 마하수 1에 도달하면 질량유량이 제한된다. NASA Glenn Research Center, Mass Flow Rate Equations, https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/mass-flow-rate-equations/ ; 구판 수식 https://www.grc.nasa.gov/WWW/k-12/airplane/mchkdrv.html .

[제안/이상기체 식 유도] A_t=πd_t²/4 [m²] (최소 유로), r=p_b/p_0, r_c=(2/(γ+1))^(γ/(γ−1)). 단순 수축 노즐의 압력비에 따른 근사:

$$
\dot m_g=C_d A_t\frac{p_0}{\sqrt{RT_0}}
\begin{cases}
\sqrt{\gamma}\left(\frac{2}{\gamma+1}\right)^{\frac{\gamma+1}{2(\gamma-1)}} & r\le r_c,\\
\sqrt{\frac{2\gamma}{\gamma-1}\left(r^{2/\gamma}-r^{(\gamma+1)/\gamma}\right)}&r_c<r<1,\\
0 &r\ge1 .
\end{cases}
$$

| 기호 | 단위 | 정의 |
|---|---|---|
| ṁ_g | kg/s | 공급측 질량유량, 소비량 원장의 기준 |
| C_d | [-] | 실제 유량/이상 등엔트로피 유량의 비, 동일 압력·온도·단면 조건 |
| A_t,d_t | m²,m | 유로 최소면적, 직경. 확대 노즐의 출구직경과 구별 |
| p_0,p_b | Pa absolute | 노즐 상류 정체압력, 하류 유효 배압 |
| T_0 | K | 상류 정체온도 |
| R | J/(kg·K) | 기체 고유 상수 |
| γ=c_p,g/c_v,g | [-] | 기체 비열비 |
| r,r_c | [-] | 압력비 및 이상 임계비 |

γ=1.4로 둔 계산 예에서 r_c≈0.528(공식에서 유도한 값; 특정 가스의 고정 물성이라는 주장이 아님). 장비의 게이지압을 p_0에 직접 넣지 않고 절대압으로 변환하며, 유량계의 기준 조건을 일치시킨다. 확대 노즐의 충격파·박리 및 kerf 배압을 단순 수축 노즐의 하류압과 동일시하지 않는다. 고압 비이상 기체 효과와 공급관/밸브 동특성도 별도 검증한다.

[제안] 실측 유량이 있으면 C_d 대신 실측값을 적분한다. 체적유량이 기준상태 표기이면

$$
\rho_{\rm ref}=p_{\rm ref}/(R T_{\rm ref}),\quad
\dot m_g=\rho_{\rm ref}Q_{\rm ref},\quad
M_g=\int_{\rm gas\ on}\dot m_g\,dt,\quad
V_{\rm ref}=M_g/\rho_{\rm ref}.
$$

Q_ref [m³/s], M_g [kg/작업품], V_ref [m³/작업품; 명시된 기준상태]. 실제 비이상 기체이면 밀도 실측 또는 압축성계수 Z를 사용. L/min → m³/s는 10^-3/60. 기준부피의 정의를 기록하지 않은 Nm³, SLPM 등을 서로 합산하지 않는다. ISO 14511의 가스 질량유량계 교정 범위: https://www.iso.org/standard/76490.html ; 실제 절단 연구의 기준상태와 환산 예: https://doi.org/10.3390/met9121257 .

비교 지표:
$$
g_L=M_g/L_{\rm ok}\quad [kg/m],\qquad
g_A=M_g/(hL_{\rm ok})\quad [kg/m^2],\qquad
\epsilon_A=h v/P\quad[m^2/J].
$$
단위 길이 또는 단일 절단면의 투영 면적 hL_ok 기준이다(양쪽 면적 2hL_ok 아님). L_ok=0이면 분모 기반 지표는 null, 총 가스 사용량은 반드시 남는다. Orazi et al. (2019) Eq.(6),(7)에서는 각각 mm²/kJ, g/mm²를 사용했다. https://doi.org/10.3390/met9121257 .

### 3.2 용융물 배출, 드로스: 독립적인 품질 게이트

[확립/조건부] Thomas et al. (2025)는 속도 변화에 따른 절단 통로의 좁은 지점·출구 폭의 변화 및 가스 유동 분리와 burr를 함께 분석했다. 실험과 CFD에서 보고한 expansion ratio의 한계 4.5는 해당 연구의 기하/조건에만 해당한다. 이를 단순히 w_o/w_c의 보편 임계값으로 해석하지 않는다(정의와 적용 영역은 원문 §4–6 참조). https://doi.org/10.1007/s00170-025-16899-5 . Riveiro et al. (2019), Materials 12, 157, 리뷰에서는 kerf 입구의 제트 충격파, 노즐 간격, 압력, kerf 폭이 배출 유동에 영향을 준다고 정리한다. https://doi.org/10.3390/ma12010157 .

[제안] 최소 버전은 관통 가스 게이트 G_g를 확인된 실험 조합(재료, h, 가스, d_t, s_n, P, v, z_f)으로부터 판정한다. 유량계에서 읽는 ṁ_g 전체가 kerf 내부 용융물과 상호작용한다고 가정하지 않는다. 고급 버전에서

$$
\dot m_{\rm melt}=\rho F v,\quad
\dot m_{\rm kerf}=\chi_{\rm jet}\dot m_g,\quad
\Pi_g=\dot m_{\rm kerf}/\dot m_{\rm melt}
$$

를 배출 관련 보조 지표로 쓸 수 있다. χ_jet [-]는 kerf에 실제 전달되는 가스 분율, Π_g [-]는 가스/용융물 질량유량비. 이 비율만으로 완전 관통이나 드로스 높이를 예측하는 독립 임계계수 not found. Mahrle et al. (2023)의 실험도 단일 Weber 수만으로 드로스 확률을 설명하기 곤란하다고 보고했다. https://doi.org/10.2351/7.0001015 .

[제안] 가스 배출 성공을 확인할 수 있는 범위에서만 국소 드로스 모델을 사용한다. 측정된 관통 구간에 한하여, Vora와 같은 국소 회귀 D=b_0D+b_PD P+b_vD v+b_pD p_g 또는 충분한 자료를 확보한 경우 양끝에서 증가할 수 있는 다음 형태를 후보로 한다.

$$
D_{\rm pred}=D_0+a_l[\max(0,s_l-s)]^2+a_h[\max(0,s-s_h)]^2,\quad s=v/v_{\rm lim}.
$$

D_0,a_l,a_h [µm], s_l,s_h [-], v_lim [m/s]. 조건별 비음수 계수와 측정 데이터로 피팅한다. s_l,s_h,a_l,a_h 보편 수치 not found. 이 형태는 실험 경향을 표현하는 본 보고서의 모델 제안이지 검증된 일반 법칙이 아니다. 양끝 드로스의 서로 다른 형태와 국소 최적은 Pacher et al. (2020), Journal of Laser Applications 32, 042016, https://doi.org/10.2351/7.0000145 ; Thomas et al. (2025) https://doi.org/10.1007/s00170-025-16899-5 에 근거한다. 재질이 달라지면 U자형의 최적점과 계수도 재검증한다.

## 4. (c) 공개 계수/측정 범위 및 적용 조건

### 4.1 계수의 출처·독립성 구분

| 물리량 | 문헌 수치 또는 범위 | 실험 조건, 독립성 및 사용 제한 | 원문 URL |
|---|---|---|---|
| η_Opt(광 결합) | 0.32–0.35 | Mahrle et al. 2023 §II.B, 5개 AISI 304 배치의 별도 예비 용융 시험에서 확인. 실제 이동 kerf의 전체 흡수율과 동일시 금지 | https://doi.org/10.2351/7.0001015 |
| 산화 영향 | 용융점 부근 약 0.65의 결합 효율, 650°C 위에서 산화 영향 증가 | Hipp, Mahrle, Beyer (2019), Materials 12, 2802, AISI 304 가열/산화 실험. 파장 515 nm, 1.07 µm, 10.6 µm를 비교. 이 수치를 모든 파장·절단 조건에 적용 금지 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6747957/ ; https://doi.org/10.3390/ma12172802 |
| η_A 실제 절단 시험 | 속도·출력 의존 곡선, Fig.3. 동일 조건에서 0.5 kW 초과의 두 레이저 흡수계수는 10% 이내 차이(저자 표현) | Golyshev et al. 2015, 5 mm St3ps, 산소, fiber/CO₂, 출구 통과광과 입사광 비교. 그림별 점의 정확한 수치 범위 not found(그림 캡처 실패); 계측 오차 not found | https://quantum-electronics.ru/wp-content/uploads/2015/en/15739.pdf |
| ℓ_cond | 30 W/mm = 30000 W/m | Lind et al. 2023 §4, 1.4301 강재, v=2.0 m/min, 폭 0.5 mm. 전도해석 기반 추정치(독립 열량 계측 아님), 논문의 세 빔 조건에 공통 적용. 매우 낮은 속도에서는 불변 손실 가정이 부적절 | https://doi.org/10.1007/s00170-023-11215-5 |
| E_abs,V | 11–13 J/mm³ | Golyshev et al. 2015, St3ps 산소 절단 3–16 mm, 최소 거칠기의 속도에서 측정. 저자도 용융 자체의 최소 에너지로 볼 수 없다고 명시. 질소용 H_v로 채택 금지 | https://www.mathnet.ru/php/archive.phtml?jrnid=qe&option_lang=eng&paperid=16239&wshow=paper ; https://quantum-electronics.ru/wp-content/uploads/2015/en/15739.pdf |
| ρ, c_p, a_th | 7600 kg/m³, 650 J/(kg·K), 5.16×10^-6 m²/s | Mahrle et al. 2023 Table III, AISI 304 용융풀 수치해석의 평균 상수. 독립 물성 실측값으로 제시된 것 아님. 온도별 H_m, L_f 독립 측정 범위 not found | https://doi.org/10.2351/7.0001015 |
| β_i, β_o | not found (보편 재질·장비 독립 범위) | 해당 장비 caustic과 실제 단면 폭의 비를 측정할 것 | https://doi.org/10.1007/s00170-023-11215-5 ; https://doi.org/10.1007/s00170-025-16899-5 |
| C_d | not found (직접 보고된 보편 레이저 노즐 방출계수) | Orazi의 유량/압력 원표로 장비별 유효계수 계산은 가능. 실제 공급온도, 정체압·배압 정의와 교정 불확도 필요 | https://doi.org/10.3390/met9121257 |
| χ_jet, 드로스 배출 임계 | not found (독립 실측한 보편 범위) | 공급량에서 kerf 내부 유량으로의 전달은 기하에 따라 변화 | https://doi.org/10.1007/s00170-025-16899-5 ; https://doi.org/10.2351/7.0001015 |

Golyshev의 실험 방법에서 흡수율 A=(W−W_tr)/W, W는 입사광출력, W_tr은 kerf 아래로 수집한 통과/반사 후 출사광출력(W); OPHIR 5000W-CAL-SH 파워미터와 입자 제거용 측면 공기 제트를 사용했다. 실험: fiber 0.5–2 kW, CO₂ 0.5–3.5 kW, 산소 게이지압 3 mm 판재에서 0.25 MPa 및 기타 두께에서 0.05 MPa. 포집되지 않는 반사광 등의 손실과 실제 열전달 경계가 일치하는지 별도 점검이 필요하다. 원문 §2–3, Fig.1, Fig.3: https://quantum-electronics.ru/wp-content/uploads/2015/en/15739.pdf .

Lind et al. (2023) Fig.13의 10 mm 강재 top-hat 결과: 출력 3→8 kW, 실험 최대 속도 1.0→4.1 m/min, 양 끝에서 예측과 실측 차이 약 0.1 m/min이라는 저자 보고. 이 결과는 최대속도 한계 시험의 국소 타당성이지 모든 속도의 절단폭, 드로스, 가스 사용량 검증이 아니다. 출처: https://doi.org/10.1007/s00170-023-11215-5 .

### 4.2 국소 폭·드로스 회귀의 공개 계수 (Ti6Al4V)

Vora, Chaudhari, Patel, Pimenov, Patel, Giasin, Sharma (2021), Metals 11(9), 1461, Eqs.(3),(4), Table 2–3. 원문 https://doi.org/10.3390/met11091461 ; 공개 PDF https://pure.port.ac.uk/ws/portalfiles/portal/42752603/metals_11_01461.pdf .

$$
w[\mu m]=321.27+0.0087P[W]-5.75v[m/min]+2.069p[bar],
$$

$$
D[mm]=0.2693+0.000003P[W]-0.01667v[m/min]+0.00454p[bar].
$$

절편은 각각 µm, mm; P 계수는 µm/W 또는 mm/W, v 계수는 µm/(m/min) 또는 mm/(m/min), p 계수는 µm/bar 또는 mm/bar. p는 논문의 보고 압력 스케일이며 절대/게이지 구별 not found. 내부 SI로 변환하거나 해당 회귀 입력 단위를 명시해야 한다.

| 입력/응답 | 문헌에서 확인된 범위/조건 |
|---|---|
| 두께 | 3 mm Ti6Al4V, 30×30 mm 시편 |
| P | 2000–3000 W |
| v | 3–5 m/min |
| p | 8–16 bar, 질소 |
| 기타 | 수렴형 노즐 2 mm, standoff 0.5 mm, cut focus 4 mm(부호 규약 not found), 파장 1.07 µm, 초점 렌즈 150 mm, 출력 파이버 코어 50 µm, CW |
| 폭 실측 | 330.81–364.48 µm |
| 드로스 실측 | 0.210–0.297 mm |
| 계수의 독립성 | 9회 L9 시험의 결과값을 같은 자료에 회귀하여 얻은 경험 계수. 광흡수·전도 계수의 독립 측정이 아님 |
| 실제 초점 waist/측정 불확도 | not found |

모든 수치는 같은 논문의 §2, Table 2–3에서 확인: https://doi.org/10.3390/met11091461 . 실험 조건의 직교 배열 내 국소 회귀이며 각 변수를 독립적으로 전 범위 조합한 완전 요인 실험이 아니다. 계수 부호의 재질 간 전이를 금지한다. Table 10의 일부 추가 조건은 원래 DOE 밖의 8 m/min, 6 bar이므로 별도 외삽 점으로 취급한다.

### 4.3 질소 노즐 공급량의 원표 및 유효 계수

Orazi, Darwish, Reggiani (2019), Metals 9(12), 1257, §3 및 §5–6, Table 1(노즐 기하), Table 3(유량), Table 4(절단 결과), Table 5(소비 지표).
원문 DOI: https://doi.org/10.3390/met9121257 .
공개 PDF: https://iris.unimore.it/retrieve/e31e124d-df4e-987f-e053-3705fe0a095a/Investigation%20on%20the%20Inert%20Gas-Asssited%20Laser%20Cutting%20Performances%20and%20Quality%20Using%20Supersonic%20Nozzles.pdf .

Table 1: SNA/SNB/SNC의 최소직경 각각 1.5/1.8/2.0 mm, 출구직경 모두 2.3 mm. CN0 수렴형 출구 2.3 mm. Table 3의 측정된 유량 및 저자가 환산한 질량유량(15°C, 1013.25 hPa, ρ=1.185 kg/m³로 기재)은 다음과 같다. 압력은 논문 보고값(정체압 문맥); 원시 계측기의 absolute/gauge 교정 기록 not found.

| 노즐 | p [bar, 보고값] | Q [L/min, 보고값] | ṁ [g/s, 저자 환산] |
|---|---:|---:|---:|
| SNA | 20 | 458 | 9.05 |
| SNA | 14.25 | 327 | 6.46 |
| SNA | 8 | 175 | 3.46 |
| SNB | 10 | 375 | 7.41 |
| SNB | 7.4 | 274 | 5.42 |
| SNB | 4 | 171 | 3.38 |
| SNC | 8 | 370 | 7.31 |
| SNC | 4.47 | 218 | 4.31 |
| SNC | 3 | 162 | 3.20 |
| CN0 | 20 | 852 | 16.84 |
| CN0 | 14.25 | 677 | 13.38 |
| CN0 | 7.4 | 300 | 5.93 |
| CN0 | 4.47 | 258 | 5.10 |
| CN0 | 1.89 | 140 | 2.77 |

출처: Orazi et al. Table 3, PDF 인쇄 p.8/16, 위 DOI 및 PDF URL. 이 표는 Schlieren 유동 시험에서 유량계로 측정한 체적유량이며 절단 중 모든 tick의 독립 유량계 이력이 아니다. 질량값을 별도 질량유량 실측으로 취급하지 않는다.

[본 보고서 계산] 해당 표에서 k_p=ṁ/p_reported [g/(s·bar)]의 최솟값과 최댓값을 나누어 구하면:

| 노즐 | k_p 범위 | 해석 |
|---|---:|---|
| SNA | 0.4325–0.4533 | 보고 압력 범위 8–20 bar에서 좁은 변동 |
| SNB | 0.7324–0.8450 | 4–10 bar |
| SNC | 0.9138–1.0667 | 3–8 bar |
| CN0 | 0.8014–1.4656 | 1.89–20 bar, 특히 저압에서 단순 비례 불안정 |

이 값은 위 원표에서 산출한 경험 비율이지 논문이 보고한 물리적 C_d 범위가 아니다. C_d는 §3.1의 이상 질량유량과 비교하여 산출해야 한다. 정체압 절대값과 T_0를 모르는 상태에서 C_d가 1을 넘는 등의 겉보기 결과를 물성으로 채택하지 않는다. 원표에서 압력 구간 내 선형 보간하거나 검증된 k_p를 제한적으로 사용할 수 있다. 유량계 모델·확장불확도·반복측정 분산 not found. 저자 기준 밀도를 임의로 다른 기준조건에 바꾸지 않는다.

[조건부] 이 논문의 3 kW, AISI 316 2/4/6 mm 절단에서 동일 참고 CN0로는 특정 시험 조건의 6 mm 완전 절단이 실패했으나 제안한 초음속 노즐은 가능했다(Table 4 및 Fig.10). Table 5의 2 mm 사례: CN0 20 bar, 4.5 m/min, 16.84 g/s와 SNA 14.25 bar, 8 m/min, 6.46 g/s. 단일 절단면적당 가스량 각각 0.112 및 0.024 g/mm². 단위 길이당 가스량은 본 보고서 계산으로 약 0.2245, 0.04845 kg/m(선행·후행 제외; 보고 유량 사용). 두께·속도·노즐을 함께 변경한 비교이므로 어떤 단일 인자의 인과효과로 해석하지 않는다. 출처: https://doi.org/10.3390/met9121257 .

## 5. (c 계속) 모델 실패·운전영역 및 확립/논쟁 구분

| 조건 | 왜 최초 근사가 깨지는가 | 처리 방안 | 근거 |
|---|---|---|---|
| 에너지가 관통 요구량보다 낮거나 매우 높은 속도 | 정상 전면 형태가 변하고 loss of cut 발생 가능 | 관통 실패/미정 상태, 검증된 속도 한계 별도 적용 | Lind et al. 2020 https://doi.org/10.1016/j.jmapro.2020.10.068 |
| 아주 낮은 v, 코너, 감속, 정지 | 전도 손실 근사와 단위 길이 식의 정상상태 가정 붕괴; v=0이면 P/v 정의 불능 | ramp/corner/pierce 별도, 이벤트 분할; 품질 위험 플래그 | Lind 2023 https://doi.org/10.1007/s00170-023-11215-5 ; Thomas 2025 https://doi.org/10.1007/s00170-025-16899-5 |
| 다른 빔 형상, 파장, 초점 위치·두께 | 실제 흡수와 단면이 달라짐 | caustic 측정, 프로파일 재선정 | Lind 2023 https://doi.org/10.1007/s00170-023-11215-5 ; Hipp 2019 https://doi.org/10.3390/ma12172802 |
| 노즐/간격/압력이 다름, 유동 충격·박리 | 가스 공급량은 동일해도 kerf 내부 배출 효율이 다름 | 노즐별 k_p 또는 C_d, 품질 게이트 따로 | https://doi.org/10.3390/ma12010157 ; https://doi.org/10.3390/met9121257 |
| 산소 반응, 표면 산화·코팅 | 추가 열원 및 결합효율 변화 | 산소 모델 별도; 반응열 측정 없으면 미정 | https://doi.org/10.1070/QE2015v045n09ABEH015739 ; https://doi.org/10.3390/ma12172802 |
| 동일 재질명이나 다른 배치 | 용융물 표면 특성·배출이 달라질 수 있음 | 소재 배치와 실제 성분을 키로 보존 | https://doi.org/10.2351/7.0001015 |
| 박막·펄스·증발·복합재, 두꺼운 판재의 다중반사 | 최초 모델의 용융·평면 전면·열손실 가정 불충분 | 별도 어댑터/검증; 계수 전이 금지 | Lind의 명시 가정 https://doi.org/10.1007/s00170-023-11215-5 |

[조건부/논쟁] "속도를 높이면 절단폭과 드로스가 언제나 감소"는 채택하지 않는다. Ti6Al4V DOE의 국소 기울기는 음이지만, Thomas의 S235 실험에서는 낮은 속도와 최대 속도에서 각각 품질 악화가 확인되며, 배치별 드로스 반응도 다르다. 이들은 재료와 운전 범위가 달라 직접적인 모순으로 단정할 수 없고, 단조성을 보편 법칙으로 쓰지 않아야 한다는 근거다. https://doi.org/10.3390/met11091461 ; https://doi.org/10.1007/s00170-025-16899-5 ; https://doi.org/10.2351/7.0001015 .

[조건부] AISI 304 배치 연구의 CH-V 황 91 ppm, 다른 4개 배치 4–63 ppm 및 드로스 차이는 이 특정 연구의 결과이다. 보편 황 임계값이나 의도적 재료 성분 변경 레버로 채택하지 않는다. 저자는 복합합금에서 황 농도와 표면 활성도가 동일하지 않을 수 있다고 명시하고, 표면장력·점도와 연계한 해석을 제시했다. https://doi.org/10.2351/7.0001015 .

**운전영역 등록 원칙 [제안]**: 소재/배치군, 두께, 빔·파장, 노즐, 가스, standoff, 초점과 속도/출력/압력 벡터의 보정 범위 및 검증 지점을 모두 키로 저장. 범위 밖 반환은 out_of_domain. 각 변수의 최솟값과 최댓값만 충족해도 전체 조합이 검증된 것은 아니다. 실패·천이 속도의 명시적 자료 없이 완전 관통 확률 100%를 반환하지 않는다.

## 6. (d) 공개 절단폭·드로스 실측 자료와 계측 불확도

### 6.1 자료 A — 숫자 쌍을 바로 사용할 수 있는 Ti6Al4V L9

Vora et al. (2021), Metals 11(9), 1461, §2, Fig.1(b,c), Table 2 (입력), Table 3 (실측 응답; 공개 PDF 인쇄 7/27쪽).
원문: https://doi.org/10.3390/met11091461 ; PDF: https://pure.port.ac.uk/ws/portalfiles/portal/42752603/metals_11_01461.pdf .

| run | P (W) | v (m/min) | p (bar, 보고값) | kerf (µm) | dross (mm) |
|---:|---:|---:|---:|---:|---:|
| 1 | 2000 | 3 | 8 | 341.75 | 0.260 |
| 2 | 2000 | 4 | 12 | 337.54 | 0.280 |
| 3 | 2000 | 5 | 16 | 343.43 | 0.267 |
| 4 | 2500 | 3 | 12 | 349.32 | 0.290 |
| 5 | 2500 | 4 | 16 | 351.85 | 0.265 |
| 6 | 2500 | 5 | 8 | 330.81 | 0.210 |
| 7 | 3000 | 3 | 16 | 364.48 | 0.297 |
| 8 | 3000 | 4 | 8 | 337.54 | 0.250 |
| 9 | 3000 | 5 | 12 | 346.80 | 0.270 |

직접 전사한 수치이다. 속도와 압력/출력이 동시에 달라지는 직교 실험이므로 특정 행끼리의 차이를 속도만의 효과로 해석하지 않는다. 폭은 Olympus BX53 현미경, 드로스는 Magnus MSZ-TR 삼안 현미경. 폭이 상면/하면/두께평균 중 어느 것인지의 명시적인 계측 규약, 스케일 교정 불확도, 샘플 수별 분산, 정확도, 원시 이미지별 데이터, 시간별 가스 유량, 출력과 실제 속도 로그: not found. 자릿수는 불확도가 아니다. 저자의 MRR는 이 보고서의 kerf 제거체적과 분모를 먼저 확인해야 하므로 검증 지표로 바로 사용하지 않는다.

### 6.2 자료 B — 속도만 변화시킨 강재 실험과 계측 불확도

Sven Thomas, John Powell, Nicolai Speker, Tim Hesse, Christian Hagenlocher, Thomas Graf (2025), International Journal of Advanced Manufacturing Technology 141, 3167–3179.
원문: https://link.springer.com/article/10.1007/s00170-025-16899-5 .
§2 Table 1 및 Fig.1(a–f): S235, 두께 2 mm, 나머지 변수를 고정하고 속도만 변화. v_max=21 m/min. Fig.2(a–f) 및 §3에 대응 burr 최대높이와 산화면적이 있음. 본문에 수치로 명시된 값만 아래에 전사했다. 나머지 개별 그림 좌표를 수치로 직접 읽지 못한 항목은 not found; Fig.1(f) 및 Fig.2를 데이터 제공자와 함께 추출할 수 있다.

| 속도비 | v (m/min, 계산) | w_i (µm) | w_o (µm) | w_c (µm) | z_c (µm) | 최대 burr (µm) |
|---|---:|---:|---:|---:|---:|---|
| 10% | 2.10 | 185 | 266 | 개별 not found | 570 | 666 |
| 25% | 5.25 | not found | not found | 개별 not found | not found | ≤32 |
| 50% | 10.50 | not found | not found | 개별 not found | not found | ≤32 |
| 75% | 15.75 | 158 | not found | 개별 not found | 210 | ≤32 |
| 100% | 21.00 | not found | 100 | 59 | 1692 | 69 |

10–75% 속도 범위의 w_c=106–122 µm라는 범위가 본문에 제시된다. 저자는 25–75% 범위의 최대 burr가 32 µm 이하라고 보고하므로 각 해당 행에 같은 상한만 표시했다(개별 값 아님). 저속에서 하면 폭 증가 및 burr 악화가 관찰되었다. 측정: epoxy 매립 단면, Olympus MVX10, DP26 카메라, OLYMPUS Stream Essentials. **폭 계측 스케일 교정 편차 1.5%, 광학 분해능 약 0.4 µm, 확장불확도 k=2(약 95%)를 Fig.1f에 표시**. burr/산화는 같은 광학 흐름으로 계측했으나 burr의 별도 확장불확도 수치는 not found. Fig.1 그림 파일 접근 실패 및 Table 1의 상세 P/노즐/가스 압력 숫자 열람 실패로, 전체 독립 입력 세트는 not found(본문의 2 mm와 속도 범위만 확인). 그러므로 이 자료를 즉시 절대 물리모델 재현에 사용하지 말고 정량 폭·품질 경향과 계측 규약의 외부 벤치마크로 쓰는 것을 권장한다. 모든 수치 출처: https://doi.org/10.1007/s00170-025-16899-5 .

불확도의 실무 사용: 1.5% 스케일 편차와 0.4 µm 분해능은 다른 종류의 기여이며 기계적으로 더하거나 1.5%를 그대로 표준불확도로 간주하지 않는다. 원문의 확장불확도 산정 및 실제 교정성적서로 분포·상관을 확인한다. GUM JCGM 100:2008 https://doi.org/10.59161/JCGM100-2008E .

### 6.3 자료 C — AISI 304 배치 효과의 별도 DOE

Mahrle, Wanski, Zeuner, Herwig, Zimmermann (2023), Journal of Laser Applications 35, 032001.
https://pubs.aip.org/lia/jla/article/35/3/032001/2893916/Investigations-on-dross-formation-susceptibility ; DOI https://doi.org/10.2351/7.0001015 .

조건(Table II, IV): 두께 2 mm AISI 304, 절단용 디스크 레이저 3 kW, 실측 waist 192 µm, Rayleigh 길이 2.1 mm, M² 13.0, 상면 초점, 노즐 1.8 mm, standoff 0.5 mm, 속도 8/12/16 m/min, 가스압 5/10/15 bar. 각 조합에서 관통이 가능하도록 사전 시험한 영역이다. 결과 Table V:

| 출력 | NTC min / max / mean | PTC min / max / mean |
|---|---|---|
| 폭 (µm) | 227 / 262 / 244 | 239 / 269 / 253 |
| 드로스 높이 (µm) | 66 / 1409 / 729 | 0 / 1463 / 428 |

Fig.7은 두 배치의 속도×압력별 드로스 분포 및 등급. 9개 조합 중 저자 판정상 dross-free 조건 수는 PTC 4, NTC 1이다. §III.C의 15 bar NTC에서 평균 droplet 크기(폭과 높이의 평균)는 8/12/16 m/min에서 266/193/150 µm; PTC는 16 m/min, 15 bar에서 117 µm. 이는 높이만의 관측량과 구별해야 한다. 원표/그림 위치: Table V, Fig.7–9. 디지털 현미경 Keyence VHX-5000으로 양쪽 드로스 높이를 측정 후 평균하고 상·하단 폭도 측정했다. 저자가 제시한 폭 244.11±12.02 및 252.67±12.22 µm는 시험군 폭의 변동을 나타내는 값이며 현미경 자체의 교정 확장불확도로 전용하지 않는다. 각 실험 행별 폭·높이 raw CSV, 명시적 instrument uncertainty not found. 모든 수치와 근거: https://doi.org/10.2351/7.0001015 .

### 6.4 자료 D — 드로스 프로파일과 시간 동기화의 계측 사례

Matteo Pacher, Luca Franceschetti, Silvia C. Strada, Mara Tanelli, Sergio M. Savaresi, Barbara Previtali (2020), Journal of Laser Applications 32, 042016.
DOI: https://doi.org/10.2351/7.0000145 .
공개 PDF: https://re.public.polimi.it/retrieve/e0c31c10-25d3-4599-e053-1705fe0aef77/Real-time%20continuous%20estimation%20of%20dross%20attachment%20in%20the%20laser%20cutting%20process%20based%20on%20process%20emission%20images.pdf .

§II Table I–II: 6 kW, 1070 nm, nominal waist 200 µm, M²=11.7, 45 mm 변을 갖는 정사각형 시편, 스테인리스 X5CrNi18-10 및 S235JR, 3–10 mm 판재. 표에 명시된 속도와 압력 범위는 두께 3 mm에서 6.0–9.7 m/min/8–12 bar, 5 mm에서 4.0–6.5/12–20, 8 mm에서 2.0–3.5/12–25, 10 mm에서 0.8–1.4/16–25. 장비의 실제 제어·영상 동기화 예는 입력 샘플링 10 kHz, 영상 1500 fps, 드로스 계측 현미경 분해능 5 µm, 시야 23×17 mm². Fig.2의 저속/최적/고속 드로스 외관, Fig.5의 이미지 stitching·하단 프로파일 추출 절차가 유용하다. 분해능은 확장불확도와 동일하지 않다. 공개 원시 시간 이력 파일, 절단폭과 드로스가 한 행에 정합된 수치 표, 계측 확장불확도는 not found. 출처: 위 DOI와 공개 PDF.

### 6.5 자료의 사용 등급

A: 폭과 드로스의 동일 DOE 수치 → 회귀 구현·공개 데이터 보류 검증. B: 속도 독립 효과 및 폭 측정 불확도 → 기하 및 품질 경향 외부 검증. C: 같은 등급 소재 배치 효과 → 전이 금지 시험. D: 드로스 프로파일·입력 시간 동기화 절차 → 자체 실험 설계 참조. Orazi Table 3/5: 가스 단독 모델 및 비용 지표 검증. 동일 시편의 완전한 P(t), v(t), z_f(t), p_0(t), ṁ_g(t), kerf·드로스 원시 데이터, 모든 교정 불확도를 통합한 공개 데이터셋은 not found. 이 사실을 숨기고 서로 다른 논문의 시편을 하나의 paired sample로 합치지 않는다.

## 7. 이산시간 엔진에 넣는 방법 [제안]

입력 인터페이스: material_id/batch, thickness_map, initial_temp, CAD_path, optical_profile_id, gas_id, nozzle_id, P_cmd/P_measured, v_cmd/v_measured, focus_z, p0_abs, pb_abs, T0, mass_flow, measured_quality_limits. 계수마다 값·단위·출처 URL·시험 조건·버전·불확도·유효영역·독립 측정 여부를 저장한다.

상태: t, x, mode, energy_inc_J, energy_abs_J(모델치일 경우 태그), electricity_J(별도 계측), gas_mass_kg, successful_length_m, unresolved_length_m, failed_length_m, kerf_volume_m3, dross_observations, quality_flags. 각 시간간격 Δt [s]를 실제 이벤트 경계에서 분할한다.

$$
\Delta x_k=\int_{t_k}^{t_{k+1}}v(t)\,dt\simeq v_k\Delta t_k,\quad
\Delta E_{{\rm inc},k}=P_k\Delta t_k,\quad
\Delta E_{{\rm abs},k}=\eta_{A,k}P_k\Delta t_k,
$$

$$
\Delta M_{g,k}=\dot m_{g,k}\Delta t_k,\qquad
\Delta V_{{\rm kerf},k}=F_{{\rm pred},k}\Delta x_k\quad\text{(관통 성공 구간만)}.
$$

모델의 경로 진행과 실제 소재 분리는 별도 상태로 유지. 관통이 실패해도 모터가 이동한 경로, 레이저 에너지 및 가스는 이미 소비했으므로 장부에서 사라지지 않는다. 일정시간 내 명령 변화가 많으면 분할 이벤트를 더 잘게 하고 Δt를 줄여 결과 수렴을 확인한다. 다른 시뮬레이터의 고정 틱을 그대로 레이저 장비의 동적 시간상수로 사용하지 않는다.

의사코드:

    for substep in split_at_mode_and_input_changes(tick):
        integrate_actual_laser_energy(substep)
        integrate_gas_mass(substep)       # preflow/postflow/failed included
        if mode != steady_cut or v <= 0:
            update_special_stage_or_mark_unknown()
            continue
        dx = min(v * dt, path_segment_remaining)
        # 마지막 구간이면 dt도 dx/v에 맞춰 잘라 장부 시간 일치
        if not in_profile_domain(material, optics, nozzle, inputs):
            record_unresolved_length(dx, OUT_OF_DOMAIN)
            continue
        width_profile = local_width_model(inputs)
        F_req = integral(width_profile, z=0..h)
        SE = energy_margin(P, eta_A, H_v, losses, F_req, v)
        gas_gate = calibrated_ejection_gate(inputs)
        if SE < 1 or gas_gate == confirmed_fail:
            record_failed_length(dx)
        elif gas_gate == unknown or energy_margin_uncertain:
            record_unresolved_length(dx)
        else:
            record_model_predicted_through_length(dx, F_req)
            record_dross_prediction_or_unknown(dx)
    close_workpiece_only_when_path_and_quality_contract_met()

여기서 record_model_predicted_through_length는 실측 관통과 구분하는 모델 예측값이다. 모델 상태 저장/복원 시 구간별 입력·누적값·미정/실패 상태·재료/노즐 프로파일 버전을 포함한다. 가스/전력 비용은 원장 단위에 맞춰 c_g[통화/kg]M_g, c_el[통화/kWh]E_el[J]/3.6×10^6 로 별도 계산한다. 광출력 P를 전기소비와 동일시하지 않는다. 전기 총소비 계측값이나 레이저 wall-plug efficiency 및 냉각·집진 장비 소비량은 별도 장비 프로파일, 이번 조사에서 같은 공개 시편의 완전한 계측 not found.

모델 설계의 물리 근거: https://doi.org/10.1007/s00170-023-11215-5 ; https://www.grc.nasa.gov/WWW/k-12/airplane/mchkdrv.html ; https://doi.org/10.3390/met9121257 ; https://doi.org/10.1007/s00170-025-16899-5 . 이 의사코드 자체는 본 연구의 구현 제안이며 실행 코드 검증은 not found.

### 7.1 최소 모델 내부 검증(실험 정확도와 구분)

| 시험 | 사전 예상 |
|---|---|
| P=0, 산소반응 없음 | v>0이면 에너지 게이트 통과하지 않음 |
| 가스 off | ṁ=0, 공급 소비 없음; 배출 조건 검증 없이 관통 성공 처리 금지 |
| v=0, P>0 | P/v 계산 금지, 에너지와 가스는 누적; pierce 또는 dwell 모델 |
| 길이 동일, 같은 정상 속도/출력/유량 | 이벤트 분할 방식이 달라져도 누적 에너지·가스 동일(부동소수점 오차 범위) |
| 절단 실패 | 분리 안 됨, 이미 사용한 유틸리티는 보존 |
| 상하폭 동일 | F=h w가 됨 |
| 폭/가스 경험계수 적용 범위 밖 | out_of_domain/미정, 임의 clamp로 정상 품질 생성 금지 |
| 저장/복원 | 동일 입력 이력 재실행 시 누적 장부·판정 일치 |

이는 수식과 상태기계의 불변식 검증 제안으로, 실제 물리 정확도 판정에는 아래 독립 측정이 필요하다.

## 8. (e) 보류 검증과 진짜 미공개 시험

### 8.1 공개 원표에서의 사후 보류 검증(실행한 수치 비교)

주의: 원표는 이미 공개되어 조사 과정에서 관측값을 보았다. 아래 계산은 명시한 행을 회귀에서 제외한 **사후 holdout 재현**으로서 실제 블라인드 검증 또는 사전등록 성공으로 표시하지 않는다. 기존 문헌의 모든 행을 사용한 회귀식을 그대로 비교하는 것보다 데이터 누출을 줄이는 구현 점검이다. 단위 및 오류 계산은 본 보고서의 산출, 자료 출처 https://doi.org/10.3390/met11091461 .

**V-K-01 / 폭과 드로스**: 자료 A의 run 5를 제외한 8행을 학습자료로 사용. 설계 행렬 X=[1,P(W),v(m/min),p(bar)]로 보통최소제곱(OLS), 상호작용 없음. 입력은 3 mm Ti6Al4V, P=2500 W, v=4 m/min, p=16 bar, 질소, 원문 Table 2의 기타 고정 조건. 원시 시간 로그는 not found이므로 직선 정상상태 동안 일정한 설정값이라는 가정만 사용한다. 30×30 mm 시편 전체 경로에 대한 피어싱·가속 이력을 복원하지 않는다. 목표 관측량은 원문 kerf [µm], dross [mm].

8행으로 계산한 보류 회귀(소수점 반올림):

$$
\hat w=320.582564+0.0087P-5.75166667v+2.14198718p,
$$
$$
\hat D=0.259256410+0.00000333333333P-0.0166666667v+0.00561538462p.
$$

| 응답 | 예측 | 원문 실측(run 5) | 오차 = 예측−실측 |
|---|---:|---:|---:|
| kerf | 353.5977 µm | 351.85 µm | +1.7477 µm |
| dross | 0.290769 mm | 0.265 mm | +0.025769 mm (=25.769 µm) |

모든 입력 및 실측은 Table 2–3, https://pure.port.ac.uk/ws/portalfiles/portal/42752603/metals_11_01461.pdf . 예측은 위 8개 행에서 본 보고서가 계산했다. 절단폭 오차가 작아 보여도 드로스까지 검증된 것으로 판정하지 않는다. 한 점만 보류했으며 계측불확도와 사전 허용치 not found. 정식 합격 판정: NOT_EVALUATED.

**V-G-01 / 가스 유량**: Orazi Table 3 SNA의 p=8,20 bar에서 보고 질량유량 3.46,9.05 g/s를 사용해 원점 통과 ṁ=k_p p 회귀. p=14.25 bar의 행을 회귀에서 제외한다. k_p=0.449741379 g/(s·bar). 일정 설정 입력을 60 s 동안 유지하는 가상 이력(실험 지속시간이 60 s라는 주장이 아님).

| 응답 | 예측 | 원문 실측에서 환산한 비교값 | 오차 |
|---|---:|---:|---:|
| 질량유량 | 6.408815 g/s | 6.46 g/s | −0.051185 g/s |
| 가상 60 s 질량 | 0.384529 kg | 0.387600 kg | −0.003071 kg |

출처(원래 유량 표): https://doi.org/10.3390/met9121257 . 60 s 질량은 두 유량에 시간 60 s를 곱한 값이며, 별도로 측정된 60 s 누적 질량이 아니다. 모델 적용은 보고 압력의 동일 스케일에 한정. 실제 동적 가스 on/off, 라인 dead volume, 장비 유량계 오차는 아직 미검증이다. 정식 합격 판정: NOT_EVALUATED.

### 8.2 외삽 점의 공개 교차검사(선행 결과와 혼동 금지)

Vora et al. (2021) Table 10은 원 DOE 회귀에 의한 예측과 추가 시편의 측정값을 나란히 제시한다. 예로 run 4(2404 W, 8 m/min, 6 bar)에서 저자 예측 kerf 308.59 µm / 실측 302.55 µm, 드로스 예측 0.1703 mm / 실측 0.1723 mm. 차이는 +6.04 µm 및 −0.0020 mm. 8 m/min, 6 bar는 Table 2의 3–5 m/min, 8–16 bar 밖이다. 따라서 저자가 해당 점에서 확인한 외삽 결과이지 일반 영역의 근거로 확대하지 않는다. 독립 연구기관 검증도 아님. 출처: Table 10, PDF 인쇄 22/27쪽 https://pure.port.ac.uk/ws/portalfiles/portal/42752603/metals_11_01461.pdf ; https://doi.org/10.3390/met11091461 .

### 8.3 새 장비/배치에서 사전등록할 실제 미공개 검증 계약

[제안] 공개 표는 이미 열람했으므로 참된 held-out 시험은 아래처럼 독립적으로 수행한다. 시편에 대해 예측자와 측정자를 분리하고, 측정 결과를 공개하기 전에 모델, 입력 로그, 예측 파일, 허용오차, 검사 방법을 hash와 함께 동결한다. JCGM 106:2012는 측정불확도를 고려하는 적합성 평가를 설명한다. 그 원리에 기반한 프로젝트 계약으로 아래 절차를 제안하며 해당 문서가 이 모델의 특정 허용치를 규정한다고 주장하지 않는다. https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.59161/JCGM100-2008E .

**V-BLIND-01: 정상 절단 폭·드로스·가스 및 관통.** 실험은 미수행 상태. 재료/장비 선택은 Ti6Al4V 3 mm 자료 A 조건을 참고하되, 실제 시험 장비 및 재료에 대한 사전 보정이 없으면 시험 시작 전 프로파일을 등록하고 절단 가능한 조건을 담당 시험기관이 승인한다. 이 프로토콜의 설정값은 문헌 기반 시뮬레이터 시험 입력 예시이지 새로운 장비에 그대로 실행하라는 운전 지시가 아니다.

| 시간 구간 | 제안 입력 이력 | 목적/예측 대상 |
|---|---|---|
| t<0 | gas off, laser off, 초기 실측 두께·온도 및 광학 caustic | 초기 상태 |
| 준비 및 pierce | 실제 시험기관이 승인한 P(t), 가스(t), 위치(t) 이력을 기록. 고정 시간을 임의 부여하지 않음 | 해당 단계 자원 포함, 정상 폭 모델의 영역 제외 |
| t=0부터 정상 구간 | P=2500 W, v=4 m/min, 질소 보고 스케일 12 bar, 3 mm 시편; z_f·노즐·가스 절대압/온도 및 caustic 실측. 경로 직선 L=0.100 m(시험 설계값), 정상 시간 1.5 s(계산값). 원 논문과 실제 장비 차이 명시 | 폭 상/하단 및 단면 F, D_mean/D_max, 관통 성공, E_inc, M_g |
| 종료/가스 후행 | 실제 밸브 명령·유량 로그 및 종료시각 | 총 가스 M_g와 부품당 자원 |

상기 12 bar 조합은 Vora의 Table 2의 개별 변수 범위 내에서 시험용으로 고른 새 조합(원 L9 run 5가 아님), 다른 장비 전이는 보정이 필요하다. 참고 출처 https://doi.org/10.3390/met11091461 . 공급압과 실측 유량·초점조건이 누락된 경우 물리 입력으로 사용하지 않고 blocked 판정한다. 0.100 m/1.5 s는 제안 및 단위 계산이지 문헌값이 아니다. 별도 V-BLIND-02는 동일 프로파일에서 승인된 2개 이상의 속도 변화와 코너/정지 이력을 기록하고, 정상 구간과 천이 구간을 각각 채점한다. 천이 모델이 없으면 그 구간을 지원하지 않는다고 선언해야 하며, 이를 좋은 품질로 자동 처리하지 않는다.

측정 전 고정할 구체적 절차:

1. 공정 보정 데이터와 독립된 소재 lot, 시편 ID 및 반복수 n을 지정(최소 반복수는 요구 통계 정밀도/예산으로 사전 결정, 보편값 not found). 테스트 시편 단면은 여러 x 위치에서 계측하며 동일 시편의 여러 위치를 독립 실험으로 취급하지 않는다.
2. 폭 지표를 top/bottom/area mean 중 무엇으로 채점할지 고정; 실제 D는 max/mean을 구분. 기존 Vora 회귀의 단일 폭 지표는 계측 정의가 부족해 top/bottom 둘 다를 예측했다고 간주하지 않는다. 실제 통과 여부는 연속 관통 검사로 독립 레이블을 만들고 절단 실패를 자동 삭제하지 않는다.
3. 입력 이력 파일과 계측 방법, 초기 상태, 재료 데이터 버전, 시간 및 공간 샘플링 간격, 시간 정렬 방법을 고정. 유량은 교정 질량계와 작업 전체 시간 적분, 광출력은 교정 측정, 단면 현미경의 스케일은 교정 표준으로 확인.
4. 출력 파일은 시편별로 predicted_kerf_top_um, predicted_kerf_bottom_um, predicted_D_mean_um, predicted_D_max_um, predicted_through, predicted_gas_kg를 분리. 모델이 지원하지 않는 항목은 not found/unknown으로 반환. 시간마다 예측값과 측정값을 같은 위치로 정렬.
5. 허용오차를 관측 결과를 보기 전에 결정한다. 제품 도면의 폭과 드로스 요구 허용차, 장부의 가스 사용량 오차 예산, 측정 불확도 및 모델이 사용될 의사결정 목적을 기반으로 고정한다. 현재 실제 허용치 not found. 결과가 나온 후 허용치를 느슨하게 만들지 않는다.

### 8.4 오차와 불확도, 판정 계약

연속 지표 y_i, 예측 ŷ_i, 시편 수 n에 대해

$$
e_i=\hat y_i-y_i,\quad
{\rm bias}=\frac{1}{n}\sum e_i,\quad
{\rm MAE}=\frac{1}{n}\sum|e_i|,\quad
{\rm RMSE}=\sqrt{\frac{1}{n}\sum e_i^2}.
$$

폭/드로스 오차는 µm, 가스 유량 오차는 g/s 또는 kg/s, 누적 가스 오차는 kg/작업품. 상대오차는 분모가 양수인 경우만 100(ŷ−y)/y [%]; 실제 D=0이면 상대오차는 정의하지 않고 절대오차로 판정. 관통 분류에서는 false-pass = 예측 성공이지만 실측 실패한 수 / 실제 실패 시편 수; 분모가 0이면 null. unknown 비율은 모든 사전지정 시편 수를 분모로 별도 보고한다. 배치별/재료별/속도별 요약을 전체 평균과 함께 남긴다.

[제안] 다음은 허용치 선정 계약의 예이다. 제품/업무의 오차 예산에서 T_w [µm], T_D [µm], T_g [kg]를 할당하고 품질 책임자 승인 후 잠근다. 예를 들어 중심값 대비 폭 허용편차가 B_w라면 모델에 할당할 비중 f_w를 업무 위험으로 먼저 선택하여 T_w=f_w B_w로 정한다. f_w는 정책 값이며 문헌 상수가 아니다. 가스 T_g는 가스 단가와 비용 허용 오차 B_cost에서 c_g>0일 때 T_g=B_cost/c_g 같은 방식으로 도출 가능하다. 실제 요구사항 없이 임의 ±10 µm나 ±5%를 보편 합격 기준으로 선언하지 않는다.

불확도 결합 예: 예측 입력 전파 표준불확도 u_pred, 실측 표준불확도 u_meas가 독립인 경우 u_e=√(u_pred²+u_meas²). 상관이 있으면 공분산 항을 반영. 사전 정의한 확장계수 k로 U_e=k u_e. 단일 측정 오차에 대한 보수적 판정 예:

$$
|e_i|+U_{e,i}\le T_y\Rightarrow {\rm pass},\quad
|e_i|-U_{e,i}>T_y\Rightarrow {\rm fail};
$$

나머지는 indeterminate. 이는 본 보고서가 제안한 가드밴드 규칙이지 JCGM이 해당 공정에 요구하는 유일한 규칙이 아니다. 측정 불확도 정보가 없거나 모델 검증 계약이 사전에 승인되지 않았으면 NOT_EVALUATED. 폭의 측정 분해능만으로 U_e를 만들지 않는다. 관통 false-pass 허용 수준은 안전/재작업 요구에 따라 별도 승인한다. 예를 들어 고위험 검증 세트에 대해 false-pass 관측 0건을 요구할 수 있으나, 유한 표본에서 0건이 모집단 위험 0이라는 뜻은 아니다. 근거: JCGM GUM https://doi.org/10.59161/JCGM100-2008E ; 적합성 평가 https://doi.org/10.59161/JCGM106-2012 .

## 9. 근거의 공백, 구현 판정 및 후속 연구

이번 조사에서 실제 절단공정의 모든 독립 계수와 동일 장비의 시간별 정합 데이터를 확보하지 못했다. 특히 다음은 not found: (1) 범용 흡수율·노즐 방출계수·kerf 가스 전달분율·드로스 높이 물리식의 독립 측정 범위; (2) 모든 시편에 대한 원시 입력 시간 이력, 공급유량과 폭·드로스의 직접 정합; (3) Ti6Al4V 현미경 및 Orazi 유량계의 교정 확장불확도; (4) 실제 프로젝트 대상 장비/소재의 용융 엔탈피 독립 실측값과 제품 허용오차; (5) 공개 자료의 완전한 미관통 시간별 깊이 원표; (6) Thomas Table 1의 세부 입력과 Fig.1f 전 좌표의 정확한 수치 전사(공개 페이지는 확인, 이미지/표 접근 오류). 공개 데이터 실측 일부는 표로 재현했으나 실제 블라인드 시험은 수행하지 않았다. PDF 캡처 오류 때문에 그림 수치를 추측하여 넣지 않았다.

연구 라이브러리 상태 추천:

- conservation_core: established equation / 구현 필요.
- width_profile_Ti3mm: published local calibration / retrospective holdout available / independent validation pending.
- gas_profile_SNA: published flow table / retrospective holdout available / full machine gas ledger validation pending.
- width_profile_S235_2mm: published speed-only external benchmark / complete input acquisition pending.
- dross_profile: material-specific empirical / independent calibration pending.
- oxygen_profile, transient_pierce, partial_penetration_depth: not verified.
- 공정 프로파일 전체: **후보 채택, 독립 정확도 승인 보류.** 물리식이 맞는 것, 코드가 수렴하는 것, 실제 측정 예측이 허용오차를 충족하는 것을 각각 분리한다.

추가 계측 우선순위 [제안]: 동일 장비에서 ① 실측 caustic·입사 출력, ② 무가공 노즐의 유량계·p_0/T_0·밸브 시계열, ③ 재질 열물성·흡수율 및 두께, ④ 속도·초점별 kerf 상하단 단면 및 드로스, ⑤ 최대 속도 근처 관통 경계, ⑥ 미공개 lot 검증. 유량 예측이 맞더라도 배출이나 드로스가 맞는지 별도 확인한다. 근거: Lind https://doi.org/10.1007/s00170-023-11215-5 ; Orazi https://doi.org/10.3390/met9121257 ; Thomas https://doi.org/10.1007/s00170-025-16899-5 ; Mahrle https://doi.org/10.2351/7.0001015 .

## 10. 주요 문헌의 서지 및 접근 수준

| 저자/기관, 연도, 학술지 또는 표준 | 연구/자료 | URL |
|---|---|---|
| Lind, Hagenlocher, Weckenmann, Blazquez-Sanchez, Weber, Graf, 2023, Int J Adv Manuf Technol 126, 1527–1538 | Adjustment of the geometries of the cutting front and the kerf by means of beam shaping to maximize the speed of laser cutting; 공개 원문 §2–4 | https://doi.org/10.1007/s00170-023-11215-5 |
| Lind, Fetzer, Hagenlocher, Blazquez-Sanchez, Weber, Graf, 2020, J Manufacturing Processes 60, 470–480 | Transition from Stable Laser Fusion Cutting Conditions to Incomplete Cutting Analysed with High-speed X-ray Imaging; 공개 출판사 초록 | https://doi.org/10.1016/j.jmapro.2020.10.068 |
| Thomas, Powell, Speker, Hesse, Hagenlocher, Graf, 2025, Int J Adv Manuf Technol 141, 3167–3179 | Influence of the kerf geometry on the flow field and the transfer of kinetic energy to the melt during laser fusion cutting as a function of cutting speed; 공개 원문 §2–6 | https://doi.org/10.1007/s00170-025-16899-5 |
| Vora, Chaudhari, Patel, Pimenov, Patel, Giasin, Sharma, 2021, Metals 11, 1461 | Experimental Investigations and Pareto Optimization of Fiber Laser Cutting Process of Ti6Al4V; 공개 원문/대학 PDF | https://doi.org/10.3390/met11091461 ; https://pure.port.ac.uk/ws/portalfiles/portal/42752603/metals_11_01461.pdf |
| Orazi, Darwish, Reggiani, 2019, Metals 9, 1257 | Investigation on the Inert Gas-Assisted Laser Cutting Performances and Quality Using Supersonic Nozzles; 공개 원문 PDF | https://doi.org/10.3390/met9121257 |
| Mahrle, Wanski, Zeuner, Herwig, Zimmermann, 2023, J Laser Appl 35, 032001 | Investigations on dross formation susceptibility in laser fusion cutting of different stainless steel compositions with emphasis on minor element effects; 공개 원문 | https://doi.org/10.2351/7.0001015 |
| Golyshev, Malikov, Orishich, Shulyat'ev, 2015, Quantum Electronics 45, 873–878 | Experimental comparison of laser energy losses in high-quality laser-oxygen cutting of low-carbon steel using radiation from fibre and CO2 lasers; 공개 PDF | https://doi.org/10.1070/QE2015v045n09ABEH015739 ; https://quantum-electronics.ru/wp-content/uploads/2015/en/15739.pdf |
| Hipp, Mahrle, Beyer, 2019, Materials 12, 2802 | Energy Coupling of Laser Radiation on AISI 304 Stainless Steel: Effect of High Temperatures and Surface Oxidation; 공개 원문 | https://doi.org/10.3390/ma12172802 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6747957/ |
| Pacher, Franceschetti, Strada, Tanelli, Savaresi, Previtali, 2020, J Laser Appl 32, 042016 | Real-time continuous estimation of dross attachment in the laser cutting process based on process emission images; 공개 PDF | https://doi.org/10.2351/7.0000145 |
| Riveiro et al., 2019, Materials 12, 157 | Laser Cutting: A Review on the Influence of Assist Gas; 2차 종설(배출 메커니즘 참고, 계수의 독립 증명 아님) | https://doi.org/10.3390/ma12010157 |
| NASA Glenn Research Center | Mass Flow Rate Equations; 보존식 및 이상 압축성 유량 | https://www.grc.nasa.gov/WWW/k-12/airplane/mchkdrv.html |
| ISO, 2017 + 2024 amendment | ISO 9013, 열절단 기하 품질 | https://www.iso.org/standard/60321.html |
| ISO, 2021 | ISO 11146-1, 빔 폭·발산·전파 | https://www.iso.org/standard/77769.html |
| ISO, 2025 | ISO 11554, 광출력·에너지·시간 특성 | https://www.iso.org/standard/85866.html |
| ISO, 2019 | ISO 14511, 기체 열식 질량유량계 | https://www.iso.org/standard/76490.html |
| ISO, 2023 / 2014 | ISO 3611, 마이크로미터 / ISO 230-2, CNC 축 위치 정확도 | https://www.iso.org/standard/77951.html ; https://www.iso.org/standard/55295.html |
| JCGM, 2008 / 2012 | GUM / 측정 불확도와 적합성 평가 | https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 |

## 11. 최종 권고 ↔ 근거 URL 대응표

| ID | 권고 | 근거 수준 / 판정 | 직접 근거 URL |
|---|---|---|---|
| R01 | 관통 에너지 수지 P_abs=η_A P와 FvH_v 도입 | 확립된 수지에 기반한 축약; 관통 충분조건 아님 | https://doi.org/10.1007/s00170-023-11215-5 |
| R02 | P/v에서 흡수율·반응·손실 분리, 산소 모델 분기 | 확립/조건부; 산소 수치의 질소 전이 금지 | https://doi.org/10.1070/QE2015v045n09ABEH015739 ; https://doi.org/10.3390/ma12172802 |
| R03 | 불완전 관통 시 폭을 에너지로 강제 축소하지 않고 실패/미정 기록 | 에너지 수지에 기반한 제안, loss of cut 실험 근거 | https://doi.org/10.1007/s00170-023-11215-5 ; https://doi.org/10.1016/j.jmapro.2020.10.068 |
| R04 | 실측 caustic, waist, 초점 위치와 상·하·수축 폭의 분리 | 표준 및 1차 실험 근거 | https://www.iso.org/standard/77769.html ; https://doi.org/10.1007/s00170-025-16899-5 |
| R05 | 광출력·두께·이송속도·유량 각각 교정하고 단위를 고정 | 표준에 기초한 계측 제안 | https://www.iso.org/standard/85866.html ; https://www.iso.org/standard/77951.html ; https://www.iso.org/standard/55295.html ; https://www.iso.org/standard/76490.html |
| R06 | 가스 실측 우선 및 노즐별 압축성 질량유량식/실측 맵 사용 | 보존법칙 및 독립 유량 시험; C_d 보편값 not found | https://www.grc.nasa.gov/WWW/k-12/airplane/mchkdrv.html ; https://doi.org/10.3390/met9121257 |
| R07 | 가스 총량과 관통 성공 길이/단일 면적당 가스량을 함께 계산 | Orazi Eq.(6),(7) 기반 지표 및 적분 제안 | https://doi.org/10.3390/met9121257 |
| R08 | 실제 배출/드로스 게이트를 에너지·공급 유량과 별개로 둠 | 실험·해석, 보편 배출 임계 not found | https://doi.org/10.1007/s00170-025-16899-5 ; https://doi.org/10.2351/7.0001015 ; https://doi.org/10.3390/ma12010157 |
| R09 | Ti6Al4V 공개 Table 3의 숫자 쌍으로 초기 회귀·보류 점검 | 조건부 1차 데이터, 불확도 not found | https://doi.org/10.3390/met11091461 ; https://pure.port.ac.uk/ws/portalfiles/portal/42752603/metals_11_01461.pdf |
| R10 | S235 Fig.1/2를 속도 단독 효과·폭 불확도 벤치마크로 사용 | 직접 측정 근거, 일부 그림 수치 및 상세 입력 not found | https://doi.org/10.1007/s00170-025-16899-5 |
| R11 | 배치/표면 변화에서 재보정 및 드로스 관측량 정의 구분 | 직접 배치 비교 및 가열/산화 실험 | https://doi.org/10.2351/7.0001015 ; https://doi.org/10.3390/ma12172802 |
| R12 | 드로스 프로파일과 동기화 시간 이력 수집 | 계측 사례, 통합 원시 시계열 not found | https://doi.org/10.2351/7.0000145 |
| R13 | ISO 9013은 열절단 기하 품질의 계약 참조로만 사용 | 표준 범위 0.5–32 mm, 모델 타당 범위 아님 | https://www.iso.org/standard/60321.html |
| R14 | 사후 보류 검증과 실제 미공개 사전등록을 분리; 오차 단위와 허용치 및 불확도를 선동결 | 본 연구 검증 계약; 정식 합격 아직 아님 | https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.3390/met11091461 ; https://doi.org/10.3390/met9121257 |
| R15 | 이벤트 경계 적분, 실패 자원 보존, 재료 분리 상태 및 모델 적용영역을 기록 | 물리 근거 기반 구현 제안, 실제 코드·공정 검증 별도 | https://doi.org/10.1007/s00170-023-11215-5 ; https://doi.org/10.3390/met9121257 ; https://doi.org/10.1007/s00170-025-16899-5 |
