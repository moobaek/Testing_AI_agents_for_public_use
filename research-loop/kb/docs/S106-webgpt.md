---
id: S106-webgpt
question_id: S106
domain: semiconductor-processes
source: webgpt
title: 기상 증착의 반응·수송 지배 영역과 전구체 수지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — CVD 행의 공정 모델·실측 연결 한계
---
# S106 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S106 연구보고서 — CVD 전구체 공급량 대비 박막 성장의 축약 물리 모델

조사일: 2026-11-28. 일반 웹 검색과 원문 열람. 대상: 이산시간 제조 시뮬레이터의 독립 공정 모델, 재료 변환 장부 및 검증 라이브러리.

## 0. 결론 및 증거 등급

**권고: 기상 물질전달 저항과 표면 반응 저항의 직렬 결합에, 반응기 내 전구체 재고 및 유출·벽면 손실의 몰수 보존식을 추가한다.** 막 두께를 상태로 적분하고 공급 전구체 몰당 웨이퍼에 실제 고정된 막의 몰수와 질량을 별도 출력한다. 실란(SiH₄) 열분해에 의한 Si 증착을 첫 검증 대상으로 삼는다. 실란의 표면 반응과 경계층 전달을 직렬로 놓는 근거는 MIT 강의의 flux balance이며, 기상 반응 및 실제 유출 조성을 별도로 취급해야 하는 근거는 Eindhoven의 독립 반응기 실험이다. 공급량 장부와 이산화 방법은 이 보고서의 설계 제안이다.
- https://ocw.mit.edu/courses/6-152j-micro-nano-processing-technology-fall-2005/cvd.pdf
- https://doi.org/10.1149/1.1838458
- https://pure.tue.nl/ws/portalfiles/portal/1543675/617644.pdf

CVD라는 하나의 이름에 범용 성장률 상수 하나를 부여하지 않는다. SiH₄/H₂ 열 CVD, hot-wall LPCVD, cold-wall RTCVD, SiC, 산화물·질화물, 금속 CVD는 다른 재료·반응기 프로파일로 분리한다. 가장 먼저 실측 온도·유량·두께가 함께 공개된 실험을 재현하고, 기상 중간체가 중요한 조건은 별도 확장 모델로 보내는 것이 권고이다. 서로 다른 반응기에서 기상 반응 기여가 달라진다는 실험 근거: https://doi.org/10.1149/1.2220770 ; https://doi.org/10.1149/1.1838458 .

| 판정 | 내용 | 근거 URL |
|---|---|---|
| 확립 | 몰수·질량 보존, 이상기체 농도 관계(이상기체 근사 범위), 정상 경계층 전달과 1차 표면 반응의 직렬 저항 | https://ocw.mit.edu/courses/6-152j-micro-nano-processing-technology-fall-2005/cvd.pdf |
| 확립된 조건부 실험 결과 | 실란 Si 증착률의 온도 및 유량 의존성과 일정 조건의 Arrhenius 상관 | https://api.drum.lib.umd.edu/server/api/core/bitstreams/fa3b4cef-117b-4a16-9fa7-24952e32dd5d/content |
| 통상적 모델링 관행 | Arrhenius 계수, MFC, 압력 계측, 광학 두께 측정, 기상 조성 분석을 조합 | https://www.nist.gov/programs-projects/gas-flow-and-properties-standards-and-models-flow-metering-semiconductor-gases ; https://www.nist.gov/publications/semiconductor-measurement-technology-thin-film-reference-materials-development-final ; https://doi.org/10.1149/1.1838458 |
| 논쟁·조건 의존 | 실란 반응 차수, 수소 표면 피복, 기상 열분해 속도 및 중간체 기여, 어느 온도·압력에서 전달 지배가 되는지 | https://doi.org/10.1149/1.2220770 ; https://doi.org/10.1149/1.1838458 |
| not found | 동일 RTCVD 장치에서 독립적으로 측정된 표면 순증착 계수와 기상 전달계수의 완전한 쌍, 원시 MFC/기판 온도 시계열, 총 실란 공급량과 웨이퍼·벽·배출의 독립 폐합 측정, 두께의 추적 가능한 계측 불확도까지 한꺼번에 제공하는 공개 데이터 | 아래 4–6절 탐색 결과. 존재하지 않는다는 뜻이 아니라 이번 조사에서 확보하지 못했다는 뜻 |

따라서 이번 단계의 합격 범위는 **온도·유량에 따른 평균 두께 예측의 후보 모델과 공개 보정/분리검증 절차**이다. 공정 전 범위 검증 완료나 실제 공장 수율 예측 검증으로 판정하지 않는다.

## 1. 범위, 가정 및 공정 경계 (a)

### 1.1 공정의 입출구

선택한 기준 반응: SiH₄(g) → Si(s) + 2H₂(g). 실란 1 mol이 이상적으로 완전히 고체 Si가 되면 Si 1 mol이 생성된다. 실제 증착은 웨이퍼 외부에도 발생할 수 있고 실란이 기상 중간체로 바뀔 수도 있다. 순반응과 경계층 기구의 출처: MIT 6.152J/3.155J, 2005-10-12 강의 3–4, 8–11쪽, https://ocw.mit.edu/courses/6-152j-micro-nano-processing-technology-fall-2005/cvd.pdf ; Weerts et al., 1998, Journal of the Electrochemical Society 145(4), 1318–1330, https://doi.org/10.1149/1.1838458 .

[설계 가정] 경계는 MFC 이후 반응기 유입 포트부터 배기 포트, 반응기 벽, 서셉터 및 실제 성장 표면까지이다. 초기 웨이퍼와 기존 막, 기상 전구체 재고도 상태에 포함한다. 반응기 전체 수지와 웨이퍼 제품 수지를 분리한다. 단일 웨이퍼, 균일 평균 막, 일정 유효 성장 면적, 단일 제한 전구체, 이상기체, 기상 및 표면의 유효 평균 상태를 첫 구현 대상으로 한다. 플라즈마, 광분해, ALD의 자기 제한 표면 포화, 에칭·역반응, 핵생성 초기 지연, 혼합 고체상의 동시 성장은 첫 모델에서 제외한다. 적용 여부는 실험으로 판단한다.

| 경계 | 물리량 및 단위 | 시뮬레이터 상태·측정 |
|---|---|---|
| 유입 | 종별 몰유량 F_i [mol/s], 질량유량 [kg/s], 조성 y_i [mol/mol], 표준 부피 유량 [sccm], 가스 온도 [K] | 실제 유량 및 MFC 명령값 분리; 기준 온도·압력 명시 |
| 챔버 | 전체 절대압 P [Pa], 종별 분압 p_i [Pa], 기상 온도 T_g [K], 유효 체적 V_g [m³] | 총압 게이지, 조성 계측 또는 추정, 몰수 재고 |
| 기판 | 실표면 온도 T_s [K], 성장 면적 A_w [m²], 기판 표면 재질, 초기 두께 h_0 [m] | 열 모델/계측값, CAD 성장면 태그, 표면 처리 기록 |
| 출력 | 두께 증가 Δh [m], 고체 질량 Δm_w [kg], 성장률 v_h [m/s], 면적당 증착 플럭스 J [mol/(m²·s)] | 위치별 두께·평균·편차와 막 재고 |
| 손실 및 배출 | 벽 증착 [mol], 배출 종별 유량 [mol/s], 기상 중간체 및 입자 속 Si [mol] | 별도 비제품 장부, 미계측은 미상 |

측정 방법 근거: https://www.nist.gov/laboratories/tools-instruments/gas-flow-standards ; https://www.nist.gov/laboratories/tools-instruments/low-pressure-gauges ; https://www.nist.gov/publications/calibration-radiation-thermometers-rapid-thermal-processing-tools-using-si-wafers-thin ; https://pure.tue.nl/ws/portalfiles/portal/1543675/617644.pdf .

### 1.2 전구체 공급량: sccm을 몰수로 변환

표준 체적 유량 q_i [sccm]의 기준 상태를 T_ref [K], P_ref [Pa], 압축성 계수를 Z_ref [무차원]라고 하면 다음과 같이 환산한다.

$$
F_i=q_i\frac{10^{-6}}{60}\frac{P_{\rm ref}}{Z_{\rm ref}RT_{\rm ref}}
\quad [\mathrm{mol/s}],
\qquad N_{i,in}(t)=\int_0^t F_i(u)\,du .
$$

R은 몰 기체 상수 [J/(mol·K)]. 단위의 10⁻⁶은 cm³→m³, 60은 min→s 환산이다. 예시 기준 T_ref=273.15 K, P_ref=101325 Pa, Z_ref=1을 **이 보고서가 선택**하면 1 sccm≈7.43584×10⁻⁷ mol/s이다. 문헌의 sccm 기준 상태를 확인하지 않고 이 값으로 정확히 환산했다고 주장하면 안 된다. NIST는 PVTt 및 rate-of-rise 표준으로 가스 유량을 계량하며, 반도체 특수가스의 MFC 교정에는 가스별 물성 및 환산 문제를 지적한다. https://www.nist.gov/laboratories/tools-instruments/gas-flow-standards ; https://www.nist.gov/programs-projects/gas-flow-and-properties-standards-and-models-flow-metering-semiconductor-gases .

희석 혼합가스의 실제 전구체 유량은 인증 조성 x_stock을 곱한다. 순수 전구체 환산 유량을 이미 기록했다면 다시 곱하지 않는다. 총유량은 희석 가스까지 합산한다. MFC 교정일, 가스 종류, 실제 판독, full-scale 또는 reading 기준의 불확도, 응답 지연, 표준 상태를 저장한다(설계 권고). 근거: https://www.nist.gov/laboratories/tools-instruments/gas-flow-standard-calibrating-and-modeling-meters-used-measure .

### 1.3 기판 온도 측정

온도는 히터 설정 온도나 챔버 벽 온도와 동일하다고 가정하지 않는다. NIST의 RTP 계측은 기판 장착 열전대로 복사온도계를 in situ 교정하고 웨이퍼·챔버의 유효 방사율을 고려한다. 650–850°C 범위 교정 실험과, 별도 NIST 보고서의 750–950°C에서 표준불확도 2.1°C의 교정 사례가 있다. 이는 해당 RTP 계측 사례이지 모든 CVD 장치의 오차가 아니다.
- NIST, 2003, Calibration of Radiation Thermometers in Rapid Thermal Processing Tools Using Si Wafers with Thin Film Thermocouples: https://www.nist.gov/publications/calibration-radiation-thermometers-rapid-thermal-processing-tools-using-si-wafers-thin
- NIST, 2008, Determining Wafer Temperature From Spectral Radiance Temperature in the NIST RTP Test Bed: https://www.nist.gov/publications/determining-wafer-temperature-spectral-radiance-temperature-nist-rtp-test-bed

[권고] 교정된 센서의 실제 T_s(t)와 위치별 온도, 센서와 기판의 오프셋, 시간 동기, ramp/steady/stop 구간을 기록한다. 서셉터 열전대만 존재할 때는 T_s를 상태 추정으로 표시하고 추정 불확도를 전달한다. 성장률을 역산해 온도를 보정한 뒤 같은 성장률 데이터로 검증하는 순환을 금지한다. UMD 보고서는 서셉터 여러 위치의 열전대를 사용하므로 완전히 독립적인 실표면 온도 이력은 not found. https://api.drum.lib.umd.edu/server/api/core/bitstreams/fa3b4cef-117b-4a16-9fa7-24952e32dd5d/content .

### 1.4 압력·조성 측정

이상 혼합기체에서

$$
p_i=y_iP,\qquad C_i=\frac{p_i}{RT_g},\qquad y_{i,in}=\frac{F_{i,in}}{\sum_j F_{j,in}}.
$$

p_i는 종별 분압 [Pa], P는 총 절대압 [Pa], C_i는 몰농도 [mol/m³]. 입구 몰분율과 웨이퍼 외측 벌크 몰분율은 유출·반응 때문에 달라질 수 있다. 문헌의 반응기 분석에서는 QMS를 통해 출구 조성을 조사했다. 출처: https://pure.tue.nl/ws/portalfiles/portal/1543675/617644.pdf ; https://pure.tue.nl/ws/portalfiles/portal/1483146/617587.pdf .

[통상 관행/권고] 저압의 총압은 교정된 capacitance diaphragm gauge 등으로 측정하고, 혼합물 조성은 교정된 QMS 또는 적합한 분석기로 확인한다. NIST 140 Pa 오일 마노미터의 3–140 Pa 구간 확장불확도(k=2)는 sqrt[(0.003 Pa)^2+(36×10⁻⁶ P)^2]로 명시되지만 이 값은 교정 표준이지 현장 게이지 불확도가 아니다. https://www.nist.gov/laboratories/tools-instruments/low-pressure-gauges . 질량분석기 파편화, 교차 감도 및 위치 차이를 별도로 평가한다. Weerts의 QMS에서 일부 Si₂Hₓ 종의 감도를 disilane과 같다고 가정한 점도 계측 모델의 한계다. https://doi.org/10.1149/1.1838458 .

### 1.5 막 두께 측정과 질량 변환

[권고] 공정 전후 동일 위치 또는 검증된 광학 모델로 측정한다. 분광 타원편광법(spectroscopic ellipsometry), 반사율 기반 박막 측정, 필요 시 단차계나 단면 현미경의 교차 확인을 선택한다. 광학 역산에서 복소 굴절률, 거칠기 및 계면 모델을 기록한다. NIST의 SiO₂/Si 두 실험실 비교에서는 광학 데이터 처리 알고리즘 자체가 추정 두께 차이를 만들었다. 이는 SiO₂의 참고 계량 근거이고 poly-Si의 굴절률이나 정확도를 제공하지 않는다. Belzer et al., 1998, NIST SP 400-100: https://www.nist.gov/publications/semiconductor-measurement-technology-thin-film-reference-materials-development-final . Candela et al., 1988, NBS SP 260-109: https://doi.org/10.6028/NBS.SP.260-109 .

측정점 j의 전후 두께를 h_{j,0}, h_{j,1} [nm]라고 할 때,

$$
d_j=h_{j,1}-h_{j,0},\quad
\bar d=\frac{\sum_j A_j d_j}{\sum_j A_j},\quad
\bar v_h=\frac{\bar d}{t_{\rm dep}}.
$$

A_j는 각 측정점 대표 면적 [m²]; 면적 가중치가 없으면 단순 점 평균이라는 사실을 표기한다. t_dep은 증착 가스 실제 노출 시간 [s 또는 min]이며 전체 로딩/승온 시간을 포함하는 공정 시간과 구별한다. 공간 표준편차 s_h=sqrt[Σ(d_j−mean(d))²/(n−1)] [nm]; n은 위치 개수. 이 값은 위치 불균일도이며 반복 웨이퍼 또는 계측기 불확도와 동일하지 않다. 정의는 보고서 제안, 원문의 측정점 예: Newman et al. 1998, Fig. 27, Table 1, https://api.drum.lib.umd.edu/server/api/core/bitstreams/fa3b4cef-117b-4a16-9fa7-24952e32dd5d/content .

Si 막 질량과 몰수: Δm_w=ρ_f∫_A Δh dA, ΔN_w=Δm_w/M_f. 치밀한 Si의 참조 M_f=0.0280855 kg/mol, ρ_f=2329 kg/m³는 Particle Data Group의 실리콘 표에 근거한다(박막 실제 밀도는 독립 측정이 필요함). https://pdg.lbl.gov/2022/AtomicNuclearProperties/HTML/silicon_Si.html .

## 2. 지배 방정식과 표준 참고 자료 (b)

### 2.1 2-저항 표면 성장 모델

MIT OCW 2005, Chemical Vapor Deposition, 슬라이드 8–11, https://ocw.mit.edu/courses/6-152j-micro-nano-processing-technology-fall-2005/cvd.pdf 에서 기상 전달과 표면 반응을 직렬로 단순화한다. 본 보고서는 이를 몰 단위로 재작성한다.

$$
J_g=k_g(C_b-C_s),\quad J_s=k_s C_s,\quad
k_s(T_s)=k_{s,0}\exp[-E_a/(RT_s)].
$$

경계층이 준정상일 때 J_g=J_s=J 이므로

$$
C_s=\frac{k_g}{k_g+k_s}C_b,\quad
J=\frac{k_g k_s}{k_g+k_s}C_b=K_{\rm eff}C_b,\quad
K_{\rm eff}=\left(\frac1{k_g}+\frac1{k_s}\right)^{-1}.
$$

$$
\frac{dh}{dt}=\frac{\nu_f M_f}{\rho_f}J.
$$

| 기호 | 물리적 의미 | SI 단위 |
|---|---|---|
| C_b, C_s | 성장면 바로 외측 벌크 및 표면 기체 전구체 농도 | mol/m³ |
| J_g,J_s,J | 전달·표면 소비·정상 순 전구체 플럭스 | mol/(m²·s) |
| k_g | 기상 물질전달계수 | m/s |
| k_s,k_s,0 | 1차 표면 반응 속도계수와 지수 전 인자 | m/s |
| K_eff | 전체 유효 속도계수 | m/s |
| T_s,T_g | 기판 표면 온도, 가스 온도 | K |
| E_a | 해당 속도식의 활성화 에너지 | J/mol |
| R | 기체 상수 | J/(mol·K) |
| ν_f | 소비 전구체 1 mol당 순생성 막 formula unit의 몰수(실란→Si는 1) | mol/mol |
| M_f,ρ_f,h | 막 몰 질량, 실제 막 밀도, 막 두께 | kg/mol, kg/m³, m |

계면에서 기체 온도를 하나로 쓰는 근사이며 실제 열 경계층이 중요하면 T_g와 T_s를 독립 계산한다. 반응 차수가 1이 아닐 때 k_s의 단위를 유지할 수 없다. 예를 들어 J_s=k_n C_s^n 이면 k_n의 단위는 (mol/m³)^(1−n)·m/s이고, J_g=J_s를 수치적으로 풀어야 한다. 이 식은 질량전달식과 일반화된 반응식의 결합으로 도출한 것이다. 실란 압력 반응 차수의 문헌 간 차이: Weerts et al. 1998, pp.1320–1321, https://doi.org/10.1149/1.1838458 .

### 2.2 반응 지배·전달 지배·공급 지배는 구분해야 한다

$$
Da_s=k_s/k_g,\qquad
f_{\rm reaction}=\frac{1/k_s}{1/k_s+1/k_g}=\frac{1}{1+Da_s},
\quad f_{\rm transfer}=\frac{Da_s}{1+Da_s}.
$$

Da_s는 무차원 비. Da_s≪1이면 J≈k_s C_b, Da_s≫1이면 J≈k_g C_b. Da_s=1에서는 K_eff=k_s/2이다. 예를 들어 이 보고서가 제안하는 10:1 저항 기준(Da_s≤0.1 또는 ≥10)은 지배항이 전체 저항의 90.9% 이상이라는 대수적 분류이며 문헌의 공정 온도 한계가 아니다. 전달 지배에서도 D(T,P), C_b, 유동이 변하므로 온도에 완전히 무관하다고 놓지 않는다. 근거 및 식 도출: https://ocw.mit.edu/courses/6-152j-micro-nano-processing-technology-fall-2005/cvd.pdf .

**공급 지배는 별개의 개념**이다. A_w J가 반응기에 들어오는 F_in에 가까워지면 벌크 고갈이 크다. 고정 입구 농도를 전체 웨이퍼에 그대로 적용하면 질량보존을 위반할 수 있다. 후술하는 기상 재고가 이를 제한한다. 저압 반응기의 입구/출구 실란 조성과 성장률 측정을 통해 고갈의 중요성을 실증한 참고: https://pure.tue.nl/ws/portalfiles/portal/1543675/617644.pdf .

### 2.3 기상 전달계수

가장 간단한 근사 k_g=D_AB/δ, D_AB [m²/s]는 전구체-운반가스 확산계수, δ [m]는 유효 경계층 두께이다. δ는 조절 레시피 상수가 아니라 형상/유동에 종속된 계수다. MIT 강의 6쪽은 단순화한 평판 경계층 형태를 제시한다. https://ocw.mit.edu/courses/6-152j-micro-nano-processing-technology-fall-2005/cvd.pdf .

형상과 유동이 적합할 때 비교 가능한 상관은 다음이다.

$$
Sh_L=\frac{k_g L}{D_{AB}},\quad Re_L=\frac{\rho_g u L}{\mu_g},\quad
Sc=\frac{\mu_g}{\rho_gD_{AB}},\quad
\overline{Sh}_L \approx 0.664 Re_L^{1/2}Sc^{1/3}.
$$

L [m]은 유동 방향 대표 길이, u [m/s]는 자유류 속도, ρ_g [kg/m³]는 가스 밀도, μ_g [Pa·s]는 점도. Sh, Re, Sc는 무차원이다. Perry's Chemical Engineers' Handbook, 7th ed., Table 5-21의 평판 저물질 플럭스·물성 일정 조건, Sc>0.6, Re_L<3×10⁵ 범위의 상관이다. 이것은 챔버·샤워헤드·회전 웨이퍼·좁은 배치 간극에 무조건 적용되는 식이 아니다. 원표: https://schneider.cheme.cmu.edu/Files/Perry%27s%20Chemical%20Engineers%27%20Handbook%207th%20Edition/5.%20Heat%20and%20Mass%20Transfer.pdf .

유량을 속도로 연결할 때 챔버 실제 기체 부피유량 Q≈F_tot RT_g/P를 유효 유동단면 A_flow로 나눈다(u≈Q/A_flow). 표준 상태 sccm을 챔버 실제 부피유량으로 혼동하지 않는다. 유동·압력 차는 공통 물리 엔진에서 제공하고, 반응기 프로파일은 검증된 Sh 상관 또는 독립 측정 k_g의 표를 선택한다. Fuller, Schettler & Giddings (1966), Industrial & Engineering Chemistry 58(5), 18–27, 이성분 확산계수 예측 상관 참고 https://doi.org/10.1021/ie50677a007 (원 논문 유료, 서지 확인; 해당 실란 혼합물의 직접 측정값 not found).

### 2.4 표면 피복과 기상 반응 확장

1차 식이 부족하면 아래와 같은 반응-전달 결합의 후보를 비교한다.

$$
J_s = k_s C_s \,f_\theta,\quad
f_\theta=(1+K_A C_s+K_B C_{B,s})^{-m}.
$$

K_A,K_B [m³/mol]은 유효 흡착 계수, C_{B,s} [mol/m³]는 억제종(예: 수소)의 표면 농도, m은 무차원 모델 지수. 이 함수는 포화/피복을 표현하는 **제안 후보식**이며, 특정 실란 논문의 Langmuir–Hinshelwood 메커니즘을 그대로 재현한 식은 아니다. 실제 해리 흡착 및 표면 수소 탈착에는 다른 형태가 필요할 수 있다. 정확한 K_A,K_B,m의 독립 측정값과 불확도(기준 RTCVD): not found. Holleman & Verweij (1993), J. Electrochem. Soc. 140(7), 2089–2097에서 표면 흡착 및 수소 탈착, H₂ 억제, 기상 분해 경로의 식별을 수행: https://doi.org/10.1149/1.2220770 ; https://research.utwente.nl/files/6857778/extraction.pdf .

가스상 중간체가 생기면 SiH₄ 이외의 Si 함유 종 재고 n_i를 추가한다. 종별 반응 생성률 r_j [mol/(m³·s)], 화학양론 ν_ij [mol/mol], 표면소비 J_i [mol/(m²·s)]로 일반화하여

$$
\dot n_i=F_{i,in}-F_{i,out}+V_g\sum_j\nu_{ij}r_j-\sum_\ell A_\ell J_{i,\ell}.
$$

고체 생성은 해당 표면의 모든 기여종 합으로 계산하고 Si 원자수 기준으로 보존을 검산한다. 참고: Weerts et al. (1998), Tables II–V 및 종 보존식, https://pure.tue.nl/ws/portalfiles/portal/1543675/617644.pdf . 이 확장은 별도 프로파일로 검증해야 한다.

## 3. 이산시간 모델·공급 효율 정의

### 3.1 권고 최소 모델 CVD-M1: 한 개의 기상 재고 + 한 개 이상의 표면

단일 전구체 근사에서 n_g=V_g C_b [mol], Q_out은 실제 챔버 상태로 환산한 배출 부피유량 [m³/s]이며, 표면을 제품 w와 비제품 벽 l로 구분한다. 온도·압력·유량 및 K_eff는 각 시간 스텝에서 일정하다고 가정한다.

$$
\dot n_g=F_{\rm in}-\lambda n_g,\qquad
\lambda=\frac{Q_{\rm out}+A_wK_w+\sum_l A_lK_l}{V_g}.
$$

K_w,K_l [m/s]는 각 면의 유효계수, λ [s⁻¹]. Q_out n_g/V_g는 전구체 배출 몰유량, A_w K_w n_g/V_g는 제품 고정 전구체 몰유량이다. 기상에서 소모되는 반응은 M1에 포함하지 않는다. 압력 제어에 필요한 Q_out 및 총기체 몰수는 공통 엔진에서 받아야 한다. 희석 전구체가 아닌 경우 SiH₄→2H₂에 따른 총기체 몰수 변화도 동시에 풀어야 한다. 개념 근거: Weerts et al. (1996), Chemical Engineering Science 51(11), 2583–2588, 반응기 혼합·종 수지, https://doi.org/10.1016/0009-2509(96)00118-2 ; https://pure.tue.nl/ws/portalfiles/portal/1483146/617587.pdf . 아래 해석적 스텝은 본 보고서의 도출이다.

시간 간격 Δt [s], 초기 n_0, 해당 스텝의 고정 F=F_in, λ>0일 때

$$
n_*=\frac F\lambda,\qquad
n_1=n_*+(n_0-n_*)e^{-\lambda\Delta t},
$$

$$
I_n=\int_0^{\Delta t}n_g(t)dt=n_*\Delta t+(n_0-n_*)\frac{1-e^{-\lambda\Delta t}}{\lambda}.
$$

$$
\Delta N_{w,P}=\frac{A_wK_w}{V_g}I_n,\quad
\Delta N_{out}=\frac{Q_{out}}{V_g}I_n,\quad
\Delta N_{l,P}=\frac{A_lK_l}{V_g}I_n.
$$

$$
\Delta h_w=\frac{\nu_f M_f}{\rho_f A_w}\Delta N_{w,P},\qquad
h_{k+1}=h_k+\Delta h_w.
$$

N_{w,P}는 제품 증착에 소비된 전구체 몰수. λ=0이면 n_1=n_0+FΔt, I_n=n_0Δt+FΔt²/2이고 모든 제거항은 0이다. A_w=0이면 제품 두께 갱신을 하지 않는다. 초기 n_g≥0, F≥0, 제거율≥0이면 이 스텝은 음수 재고를 만들지 않는다. 미소 λ에 대해서는 expm1 및 해석적 극한을 사용한다. 공급이 없어도 남은 재고가 있을 경우 증착이 계속될 수 있으므로 유입이 0이라는 이유만으로 반응을 0으로 자르지 않는다.

여러 웨이퍼의 경쟁이 있으면 모든 면의 A_iK_i를 같은 λ에 합산한다. 축 방향 농도 차가 크면 셀별로 같은 보존식을 구성하고 전 셀 배출을 다음 셀 입구로 연결한다. 복잡한 면별 반응은 외부 솔버와 연결한다. 참고: 상업 LPCVD에 대한 1D two-zone 검증, Weerts, de Croon & Marin (1996), Chemical Engineering Science 51(10), 2109–2118, https://doi.org/10.1016/0009-2509(96)00068-1 ; https://research.tue.nl/en/publications/low-pressure-chemical-vapour-deposition-of-polycrystalline-silico/ .

### 3.2 빠른 정상 대안 M0와 외부 엔진 접점

준정상으로 놓아도 되는 실험에서는 C_b=F/(Q_out+A_wK_w+ΣA_lK_l)로 대수 계산한다. Q_out 등 입력이 급변하거나 체류시간에 비해 변화가 빠르면 M1을 사용한다. 경계층 전달의 준정상 근사 자체도 별도로 확인한다. 단순 혼합기에서 τ=V_g/(Q_out+ΣA_iK_i)=1/λ [s]로 상태 응답의 특성 시간을 추정할 수 있다. 이는 위 모델의 대수 결과이며 모든 반응기의 실측 체류시간을 뜻하지 않는다. Weerts의 실험실 반응기는 평균 체류시간 0.1–1 s 범위에서 설계되었지만 다른 장치로 전이하면 안 된다. https://pure.tue.nl/ws/portalfiles/portal/1483146/617587.pdf .

### 3.3 전구체 단위 공급량당 증착 성능

웨이퍼 제품의 선택적 사용 효율은 다음 세 가지를 구분한다.

$$
Y_h=\frac{\Delta h_w}{N_{P,in}}\quad[\mathrm{nm/mol}],\quad
Y_m=\frac{\Delta m_w}{N_{P,in}}\quad[\mathrm{kg/mol}],\quad
\eta_w=\frac{\Delta m_w/M_f}{\nu_f N_{P,in}}\quad[1].
$$

N_{P,in}=ΣF_{P,in,k}Δt_k는 전체 관측 구간의 반응기 유입 전구체 몰수. 희석 가스를 포함한 전체 몰유량이 분모가 아니다. 효율을 백분율로 표시하면 100η_w이다. 기상 초기 재고가 0이고, 유일한 막 원료가 해당 전구체이며 손실 및 배출을 포함한 폐합이 성립하면 0≤η_w≤1이다. 일반 재시작 구간에서는 초기/말기 기상 재고를 따로 보고하며 순간 F_in=0일 때 비율은 N/A로 기록한다. 재고가 존재하는 개별 구간의 η_w가 1을 초과할 수 있으므로 무조건 clamp하지 않는다.

단일 전구체 반응의 수지 오차:

$$
B=n_{g,0}+N_{P,in}-n_{g,1}-N_{P,out}-N_{w,P}-\sum_l N_{l,P}
\quad [\mathrm{mol}].
$$

여러 중간체가 있으면 각 종 Si 원자수 z_i를 곱한 Si 원자 mol 기준으로 보존한다. 유입 실란 전환율 X_P=1−N_{P,out}/N_{P,in} (정상 또는 재고 차 무시 가능한 경우)는 제품 η_w와 다르다. Weerts et al. (1998)은 기상 전환과 고체 생성·출구 조성을 함께 계량했으며 Si 수지 차 5% 초과 실험을 제외했다. 이 5%는 그 논문의 데이터 품질 기준이며 시뮬레이터의 임의 허용오차가 아니다. 출처: https://pure.tue.nl/ws/portalfiles/portal/1543675/617644.pdf . 위 Y_h,Y_m,η_w,B는 본 보고서의 구현 정의다.

## 4. 실측 계수 범위와 적용 가능성 (c)

### 4.1 문헌 계수는 서로 같은 차원이 아니다

| 문헌 및 원표 | 측정 또는 식별 조건 | 보고된 계수 | 적용 판정 |
|---|---|---|---|
| Newman, Krishnaprasad, Ponczak & Brabant, 1998, University of Maryland ISR TR 98-45, Table 2, 인쇄 p.34 | ASM Epsilon-1 RTCVD, 20 Torr, SiH₄ 30/50/70 sccm, H₂ carrier 20 slm, 5 min; 온도 700–750°C | E_a=1.69/1.67/1.57 eV (163/161/151 kJ/mol); 성장률 전인자 k₀=1.85×10⁹/1.30×10⁹/0.38×10⁹ µm/min, 식 R_Si=k₀ exp(−E_a/RT_w)x_SiH4 | 유효 성장 상관. 동일 데이터 피팅값이고 독립 k_s와 k_g가 아님. https://api.drum.lib.umd.edu/server/api/core/bitstreams/fa3b4cef-117b-4a16-9fa7-24952e32dd5d/content |
| Holleman & Verweij, 1993, J. Electrochem. Soc. 140(7), 2089–2097, Table III p.2096 | p_SiH4=0.5–100 Pa, P=10–1000 Pa, N₂/He; 표의 기준 898 K, 100 Pa; 550–650°C의 온도 상관 | zero-coverage sticking γ=8×10⁻⁴ (±15%); adsorption k₁=0.154 m/s (±15%); 수소 탈착 k₂=5.2×10⁻⁵ mol/(m²·s) (±6%); 겉보기 E_a=180 kJ/mol (±5%); H₂ adsorption K_H2=470 m³/mol (±15%) | 별도 실험에서 회귀한 값. 흡착·탈착을 분리한 메커니즘의 계수이며 순성장 k_s로 바로 복사 금지. ±값의 통계적 신뢰수준은 not found. https://research.utwente.nl/files/6857778/extraction.pdf ; https://doi.org/10.1149/1.2220770 |
| Weerts, de Croon & Marin, 1998, J. Electrochem. Soc. 145(4), 1318–1330, Table IV p.1324 | 25–50 Pa, 863–963 K의 기상 반응 미미한 실험 150개, 미량저울과 QMS | 표면 step 13 활성화 엔탈피 186±14 kJ/mol, 활성화 엔트로피 −33±16 J/(mol·K); 수소 흡착 엔탈피 −369±50 kJ/mol | 논문의 개별 근사 95% CI. 활성화 엔탈피를 곧바로 순성장 Arrhenius E_a로 동일시하지 않는다. https://pure.tue.nl/ws/portalfiles/portal/1543675/617644.pdf |
| 동일 연구, Table IV/V | 기상 반응 포함, 전체 210 실험의 회귀 | step 13 활성화 엔탈피 180±10 kJ/mol; Table V의 재매개변수화 표현 E_a,13=188±10 kJ/mol | 회귀와 표준상태 차이를 보존하고 두 표를 혼합하지 않는다. https://doi.org/10.1149/1.1838458 |
| S.M. Gates, 1988, Surface Science 195, 307–329 | UHV, 깨끗한 Si(111)-(7×7), 25–275°C, 저피복, H₂ 온도프로그램 탈착으로 실란 흡착량 계측 | reactive sticking S^R<0.001; 같은 연구에서 고차 실란의 저피복 25°C 값 0.47±0.1 | 직접 표면 연구. 온도 및 표면 조건이 기준 RTCVD와 다르므로 순성장 효율로 사용 금지. https://doi.org/10.1016/0039-6028(88)90798-4 |
| Gates, Greenlief, Beach & Kunz, 1989, Chemical Physics Letters 154(6), 505–510 | Si(111)-(7×7), 100–500°C, 낮은 수소 피복 0–0.08 | S^R≈10⁻⁵ (minority sites) | 독립 표면 연구, 피복 의존성 검증용. https://research.ibm.com/publications/reactive-sticking-coefficient-of-silane-on-the-si111-77-surface ; https://doi.org/10.1016/0009-2614(89)87141-6 |
| Gates, Greenlief, Beach & Holbert, 1990, J. Chem. Phys. 92, 3144–3153 | Si(111), Si(100), gas 25°C, surface 100–500°C, calibrated exposures 및 static SIMS | S^R 하한≈10⁻⁵ | 표면 방위·H 피복의 효과를 따로 식별. 하한은 전체 범위가 아니다. https://doi.org/10.1063/1.457912 ; https://research.ibm.com/publications/decomposition-of-silane-on-si111-77-and-si100-21-surfaces-below-500-c |
| van Veldhuizen, Vuik & Kleijn, 2006, Delft University of Technology Report 06-15, Eq.11 Table 1 | He 운반가스, 대기압 benchmark의 축약 확산식 | D_SiH4,He=4.28×10⁻⁹ T^1.67 m²/s (T in K) | 계산/피팅된 물성 상관, 독립 실측 D가 아님. H₂ 운반가스에 전이 금지. https://diamhomes.ewi.tudelft.nl/~kvuik/papers/Vel06cVK.pdf |

참고로 sticking 계수와 직접 충돌 모델의 표면 흡착 계수의 연결은

$$
k_{\rm ads}=\frac{\gamma\bar c}{4},\qquad \bar c=\sqrt{\frac{8RT_g}{\pi M_P}}.
$$

M_P [kg/mol]은 전구체의 몰 질량, γ는 입사 분자 중 반응성 흡착 비율, c̄ [m/s]는 평균 열운동 속도. Holleman & Verweij Table II/III의 사용 방식에 따른 식이다. 이는 흡착 확률이며 순막 고정 확률과 같지 않다. 해당 조건의 γ와 온도·기체 조성을 함께 기록한다. https://research.utwente.nl/files/6857778/extraction.pdf .

**계수 독립성 판정.** UMD의 E_a,k₀는 데이터 적합값. Holleman과 Weerts의 상세 계수는 별도 반응기 실험에 의해 식별된 외부 근거이고, Gates의 sticking은 별도 표면 실험에서 계측한 결과다. 다만 같은 RTCVD 기판의 실제 상태와 동일한 조건에서 독립 직접 측정된 k_s(T_s), k_g(Q,T_g,P) 및 공분산 세트: not found. 실란/H₂의 해당 조건에서 직접 측정한 이성분 D_AB와 불확도: not found. 실제 장치 경계층 δ의 독립 측정 범위: not found. 벽면의 K_l 및 반응기 사용 이력에 따른 값: not found. 그러므로 모형 계수표에 독립성 여부와 출처 및 재료/장치 유효범위를 명시해야 한다.

### 4.2 운전영역과 파손 조건

| 증거 | 문헌에서 실제로 확인한 범위 | 사용/중단 판정 |
|---|---|---|
| UMD RTCVD | 700–750°C, 20 Torr, 30–70 sccm SiH₄, 고정 H₂ carrier 20 slm, 5 min; 650°C에서 유의 성장 없음, 700°C·30 sccm는 10 nm 미만 | 해당 장치의 관측 창. 700°C·30 sccm는 검열값이며 0으로 대입 금지. 650°C 이하 및 그 이상/다른 유량으로 외삽 검증되지 않음. https://api.drum.lib.umd.edu/server/api/core/bitstreams/fa3b4cef-117b-4a16-9fa7-24952e32dd5d/content |
| Weerts 실험실 반응기, Table I | 기상반응 무시 구간 P=25–50 Pa, T=863–963 K, 실란 공간시간 V/F_in=22–91 m³·s/mol, H₂/SiH₄=0–2; 기상 반응 포함 구간 P=50–125 Pa, T=887–963 K, 공간시간 11–55 m³·s/mol, H₂/SiH₄=1 | 전자의 무기상 반응 가정을 이 장치에 한정. 후자는 기상 경로 확장을 요구. https://pure.tue.nl/ws/portalfiles/portal/1543675/617644.pdf |
| Van den Brekel & Bollen (1981), J. Crystal Growth 54(2), 310–322 | 625°C 성장률 프로파일; 725°C와 실란 입구 압력 0.2 Torr 초과에서 강한 중합 관측 | 기상 클러스터 및 다경로 모델, 균일 막 M0/M1 사용 중단 예시. 해당 hot-wall 장치 조건에 한정. https://doi.org/10.1016/0022-0248(81)90475-9 |
| Holleman & Verweij (1993) | 실란 분압 0.5–100 Pa 및 총압 10–1000 Pa, N₂/He | 수소 억제, 기상 분해, 표면 포화에 대한 별도 계측. https://doi.org/10.1149/1.2220770 |
| Cocheteau, Mur, Billon, Scheid & Caussat (2008), Chemical Engineering Journal 140, 600–608 | SiO₂ 위 실란 LPCVD Si nanodot 초기 증착 | 기존 균일 표면식은 시험 조건에서 초기 증착을 60% 이상 과대평가했다고 보고. 초기 핵생성 프로파일로 분리. https://doi.org/10.1016/j.cej.2008.02.027 |

위 수치는 모든 장치에 적용되는 공통 경계값이 아니다. 예를 들어 25–50 Pa는 특정 Weerts 반응기의 창이며 20 Torr RTCVD와 직접 비교하여 RTCVD의 단일 전구체 근사가 반드시 성립/실패한다고 판정할 수 없다. RTCVD의 낮은 실란 분압과 반응기 온도 분포, 체류시간 조건이 다르다. 일반적인 유효 한계는 다음의 **검증 게이트**로 처리한다.

- 동일 장치·막종·표면·가스와 압력 및 유량의 검증된 영역을 벗어나면 OUT_OF_DOMAIN.
- 기상 중간체 기여·벽 손실·막 밀도 변화가 허용 모델 오차를 초과하면 다종 또는 면별 모델로 승격.
- 희박기체에서 연속체 경계층 가정이 불충분하거나 유동 정체, 재순환, 복잡한 3D 형상이 나타나면 해당 k_g 상관 사용 중단. 기준 RTCVD의 검증된 Knudsen 수 경계 및 전달계수 범위: not found.
- 포화·수소 억제·가역 반응·플라즈마·핵생성 등 미표현 기구가 관측되면 모델 프로파일을 바꾼다.
- 압력·온도·유량 입력의 시간 이력과 보존식이 일치하지 않으면 단순 M0 결과는 미검증으로 표시.

### 4.3 확립과 논쟁 구분

[확립된 조건부 결과] 실란 유입 분압을 높이면 일정 범위에서 성장률이 높아지고, 온도 의존성이 큰 표면 반응 조건이 실험적으로 관측된다. 반면 포화 또는 기상반응이 우세한 구간도 보고되어 있다. https://doi.org/10.1149/1.2220770 ; https://api.drum.lib.umd.edu/server/api/core/bitstreams/fa3b4cef-117b-4a16-9fa7-24952e32dd5d/content .

[논쟁/모델 의존] Holleman & Verweij는 기상 실란 분해 속도계수가 고압 RRKM 기반 문헌값보다 1–2 자릿수 높게 추정되는 차이를 보고했다. Weerts는 저압에서 반응 차수에 대한 선행 문헌의 불일치와 상세 표면·기상 결합의 필요성을 설명했다. 따라서 활성화 에너지의 범위를 한데 모아 물성의 통계분포로 사용하는 것은 잘못이다. https://doi.org/10.1149/1.2220770 ; https://doi.org/10.1149/1.1838458 .

## 5. 공개 다중 온도·유량 증착 데이터와 계측 불확도 (d)

### 5.1 데이터셋 D1 — UMD RTCVD (첫 채택)

Andrew J. Newman, P.S. Krishnaprasad, Sam Ponczak, Paul Brabant, 1998 (원 버전 1997-10-28, 개정 1998-09-08), Modeling and Model Reduction for Control and Optimization of Epitaxial Growth in a Commercial Rapid Thermal Chemical Vapor Deposition Reactor, University of Maryland Institute for Systems Research Technical Research Report TR 98-45. 학술기관 기술보고서이며 별도 저널 심사 논문으로 표기하지 않는다.

- 저장소: https://drum.lib.umd.edu/items/0b927e6c-10c6-4f71-8890-4a24afe54e9f
- 전문: https://api.drum.lib.umd.edu/server/api/core/bitstreams/fa3b4cef-117b-4a16-9fa7-24952e32dd5d/content
- §2.4.1 및 Table 1 인쇄 p.32, Fig.27 p.33(측정 위치), Table 2와 Fig.28 p.34(Arrhenius), Fig.29/30 p.35(유량·몰분율 곡선).

실험은 ASM Epsilon-1, 20 Torr, 순수 실란 환산 30/50/70 sccm, 실란-수소 혼합가스 1.5/2.5/3.5 slm을 별도 H₂ 20 slm으로 희석한 조건이다. 보고된 x_SiH4는 0.0014, 0.0022, 0.0030이다. 4개 온도×3개 유량 조합을 각각 다른 웨이퍼에서 5분 노출했다. 이 수치의 출처는 동일 원문 §2.4.1 및 Table 1–2이다. 아래 표는 공개 원표의 숫자를 nm로 환산한 것이며, s_spatial은 원문 위치별 다섯 점으로 계산한 표본 표준편차이다. 원본 그림의 재게시가 아니라 실험 수치의 단위 환산이다.

| T [°C] | 실란 [sccm] | 다섯 위치 두께 [nm] | 평균 h [nm] | h/5 [nm/min] | s_spatial [nm] |
|---:|---:|---|---:|---:|---:|
| 650 | 30 | not found | not found | not found | not found |
| 650 | 50 | not found | not found | not found | not found |
| 650 | 70 | not found | not found | not found | not found |
| 700 | 30 | 각 <10 | <10 | <2 | not found |
| 700 | 50 | 31.4,33.7,33.2,33.2,32.7 | 32.84 | 6.568 | 0.879 |
| 700 | 70 | 39.2,39.3,41.4,39.1,41.2 | 40.04 | 8.008 | 1.155 |
| 725 | 30 | 36.5,36.8,36.5,36.5,36.5 | 36.56 | 7.312 | 0.134 |
| 725 | 50 | 52.6,55.3,53.9,52.1,52.6 | 53.30 | 10.660 | 1.302 |
| 725 | 70 | 68.4,71.6,69.3,68.6,68.9 | 69.36 | 13.872 | 1.297 |
| 750 | 30 | 58.4,60.2,59.4,59.0,58.7 | 59.14 | 11.828 | 0.699 |
| 750 | 50 | 85.1,88.3,85.9,84.2,84.8 | 85.66 | 17.132 | 1.598 |
| 750 | 70 | 107.2,111.6,108.2,107.0,107.7 | 108.34 | 21.668 | 1.881 |

전체 표 원문 URL: https://api.drum.lib.umd.edu/server/api/core/bitstreams/fa3b4cef-117b-4a16-9fa7-24952e32dd5d/content . 650°C 세 조건은 유의한 증착이 없었다는 정성 보고만 있고 실제 수치가 없다. 700°C·30 sccm은 두께 100 Å 미만으로 보고된 왼쪽 검열 자료다. 따라서 회귀에서 임의로 0 또는 10 nm로 치환하지 않는다. 1 Å=0.1 nm. 공간편차는 다섯 위치의 표본 산포이며 개별 센서의 분해능, 편향 또는 반복 실험 표준불확도가 아니다.

압력 20 Torr를 1 Torr≈133.322 Pa로 환산하면 P≈2666.45 Pa. 입구 분압의 이상기체 추정은 세 유량 순서대로 3.73, 5.87, 8.00 Pa이다. 이것은 논문의 측정된 웨이퍼 주변 분압이 아니라 Table 2의 보고 몰분율과 총압을 사용한 계산값이다. 실제 표면 분압·배출 조성 이력: not found.

전구체 공급량 대비 실측 두께 지표의 예시:

| 조건 | 실란 표준 체적 공급량 (5 min) [표준 L] | 평균 막 두께 [nm] | Y_{h,V} [nm/표준 L] |
|---|---:|---:|---:|
| 725°C, 30 sccm | 0.15 | 36.56 | 243.73 |
| 725°C, 50 sccm | 0.25 | 53.30 | 213.20 |
| 725°C, 70 sccm | 0.35 | 69.36 | 198.17 |
| 750°C, 30 sccm | 0.15 | 59.14 | 394.27 |
| 750°C, 50 sccm | 0.25 | 85.66 | 342.64 |
| 750°C, 70 sccm | 0.35 | 108.34 | 309.54 |

원자료 URL은 위와 동일. 분모 V_std=q_P×5/1000이고, 단위는 해당 보고의 standard litre 기준이다. 이는 면적과 밀도, 입구 기준 상태, 기존 재고 등이 확정되지 않은 상태에서 얻는 공정 지표일 뿐 전구체의 몰 사용 효율이 아니다. 이 실험의 정확한 유효 증착 면적·뒷면 증착량·실제 박막 밀도·sccm 기준 상태를 완전한 수지 검증용으로 확인: not found.

계측 정보(동일 원문 §1.3 및 §2.4.1):
- Nanometrics 210 XP Scanning UV Nanospec/DUV Microspectrophotometer. 논문은 poly-Si 두께 100 Å 미만을 이 기기로 측정할 수 없다고 기술한다. 이는 정량 하한이며 ±10 nm라는 불확도는 아니다.
- 서셉터의 center, side, front, rear 열전대 및 PID 제어.
- 반응기 온도 실표면 교정 불확도: not found. 총압 게이지의 정확도: not found. MFC의 교정 및 실란 혼합물 조성 불확도: not found. 광학 두께 측정의 기기 정확도와 반복성 및 측정 불확도: not found. 동일 조건 독립 반복 wafer 수: 각 조건 한 wafer 외 not found. 순수 전구체 공급량과 배출의 실제 시계열: not found.
- 이 자료는 정량 성장률 벤치마크에 매우 유용하지만 계측학적으로 완전한 검증 데이터셋은 아니다.

### 5.2 데이터셋 D2 — Weerts 실험실 LPCVD

W.L.M. Weerts, M.H.J.M. de Croon, G.B.M. Marin, 1998, The Kinetics of the Low-Pressure Chemical Vapor Deposition of Polycrystalline Silicon from Silane, Journal of the Electrochemical Society 145(4), 1318–1330.
- DOI: https://doi.org/10.1149/1.1838458
- 공개 전문: https://pure.tue.nl/ws/portalfiles/portal/1543675/617644.pdf

Table I(실험 영역), Fig.1 p.1320(50 Pa의 여러 온도에서 성장률 대 실란 전환율; 유량 변경으로 전환율 조정), Fig.2 p.1320(912 K, 여러 압력에서 실란 공간시간과 Si₂Hₓ), Fig.3 p.1320(963 K, 100 Pa에서 공간시간에 대한 성장률, 실란 전환율, Si₂Hₓ 선택도), Fig.4(수소비 영향), Tables IV–V(계수와 근사 CI). Fig.3의 공간시간 정의는 V/F_SiH4,in [m³·s/mol]로 단위가 s인 체류시간 V/Q_out과 다르다. 원 논문이 Fig.3에서 보고하는 성장률 규모의 한 예는 1.5×10⁻⁹ m/s(90 nm/min)이다. 원문 전체 곡선의 기계가독 raw CSV: not found; 그림 원본은 전문에서 공개. 점별 좌표를 이 보고서에서는 근사 디지타이즈하지 않았다.

실험 계측: 실란·수소·아르곤 혼합, 미량저울의 질량-시간 선형 회귀로 성장률, 교정한 QMS의 배출 조성, MFC 유입량, 시료 근처 Chromel-Alumel 열전대. 시료·벽을 포함한 전형적 총 증착 면적 1.45×10⁻² m². 250건을 수행하고 Si 수지 차가 5% 초과인 실험을 제외했다고 기술하며 회귀에는 두 영역의 데이터를 사용했다. 150 및 210이라는 두 회귀 건수는 중첩 영역이 있어 독립 360개라는 뜻이 아니다. 각 장비의 traceable 표준불확도 및 점별 raw uncertainty: not found. 5% 수지 판정과 계수의 95% CI는 각 장비의 계측 불확도와 구별한다.

연관 1996년 실험실 반응기 설계 원문: Weerts, de Croon & Marin, Chemical Engineering Science 51(11), 2583–2588, https://doi.org/10.1016/0009-2509(96)00118-2 ; https://pure.tue.nl/ws/portalfiles/portal/1483146/617587.pdf . 이 자료의 Fig.1은 반응기 형상과 계측 위치, 시료 크기 10×15 mm², 내부 직경 0.06 m, 평균 체류시간 0.1–1 s 등을 설명한다. 독립 전달 모델을 구성하기 위한 장치 정보로 사용하되 다른 데이터셋의 장치로 혼합하지 않는다.

### 5.3 데이터셋 D3 — Twente 독립 경로 식별 및 상업 반응기 검증

J. Holleman, J.F. Verweij, 1993, Extraction of Kinetic Parameters for the Chemical Vapor Deposition of Polycrystalline Silicon at Medium and Low Pressures, Journal of the Electrochemical Society 140(7), 2089–2097.
- https://doi.org/10.1149/1.2220770
- 공개 전문 https://research.utwente.nl/files/6857778/extraction.pdf

본문 Fig.5, 9–12는 실험과 표면/기상 반응 모델 곡선의 비교에 이용되며 Table II(문헌값)·III(실험 피팅값)를 구분한다. 실란 분압·전체 압력·웨이퍼 간격을 변화시켜 경로를 식별했다. D1과 동일한 온도×유량 조합이 아니므로 직접적인 점별 검증 세트 대신 기구 선택의 보조 증거다. raw CSV와 두께 계측 불확도: not found.

Weerts, de Croon & Marin, 1996, Low Pressure Chemical Vapour Deposition of Polycrystalline Silicon: Validation and Assessment of Reactor Models, Chemical Engineering Science 51(10), 2109–2118, DOI https://doi.org/10.1016/0009-2509(96)00068-1 . 공개 기관 초록은 850–950 K, 25–50의 저압 조건에서 독립 반응계수로 추가 적합 없이 상업 장치 막 두께를 계산했으며 radial non-uniformity 4%, 특정 면적/체적 조건에서 중간체 기여 최대 20%를 기술한다. 기관 초록의 압력 수치에는 단위가 누락되어 있고 본 조사에서 전문 및 raw table은 확보하지 못했으므로 압력 단위를 확정하지 않는다. https://research.tue.nl/en/publications/low-pressure-chemical-vapour-deposition-of-polycrystalline-silico/ . 이 결과를 우리 M1의 검증으로 인용하지 않는다. 이는 독립계수 검증 설계의 선례다.

## 6. 분리 검증 및 사전 합격 계약 (e)

### 6.1 사례 V1 — 공개 D1의 온도 전체 수준 분리, 회고적 시범

목표는 일단 질량전달 저항과 반응 저항이 독립 식별되기 전, 간단한 유효 성장률 상관의 예측력을 평가하는 것이다. 모델 식은 UMD Eq.48에서 가져온다. 모든 수치의 원자료: https://api.drum.lib.umd.edu/server/api/core/bitstreams/fa3b4cef-117b-4a16-9fa7-24952e32dd5d/content .

훈련: 700°C와 750°C의 50·70 sccm, 총 4점. 30 sccm의 700°C 데이터는 검열되어 균형 잡힌 2×2 보정으로부터 제외한다. 750°C·30 sccm 및 700°C·30 sccm은 추가 도전 조건으로만 사용한다. 725°C의 세 유량은 전체를 보정에서 제외한다. 입력 history: 노출 t∈[0,300 s] 동안 998.15 K, 20 Torr, H₂ carrier 20 slm, q_P=30/50/70 sccm, 보고된 x=0.0014/0.0022/0.0030. t=0에서 새로 증착된 두께 0 nm로 정의. 일정 입력은 레시피 기록으로 재구성한 가정이며 ramp, 실표면 온도 및 실제 MFC 시계열, 초기 기상 재고는 not found. 이 검증은 M0의 반응 상관에 국한되고 M1 동역학·η_w의 검증이 아니다.

$$
\ln(v_h/x)=a+b/T,\quad v_h=x\exp(a+b/T)\ [\mathrm{nm/min}].
$$

로그의 수치 단위는 v_h를 1 nm/min로 나눈 무차원 수로 고정. 훈련 4점에 대해 보통 최소제곱을 실행했다. 계산 결과 a=27.93927, b=−19456.89221 K, E_app=−Rb≈161.774 kJ/mol, k₀=exp(a)≈1.36104×10¹² nm/min. 이 값은 UMD Table 2의 전체 적합값을 복사한 것이 아니라 이 보고서가 고른 훈련 분할의 회귀값이다. 숫자와 분할 선택은 보고서의 계산/설계이며 문헌에서 독립적으로 측정한 고유 계수가 아니다.

오차의 부호는 예측−측정, 두께 단위 nm, 성장률 단위 nm/min. 예측량 h_pred=5v_h.

| 725°C 실란 유량 [sccm] | 예측률 [nm/min] | 측정률 [nm/min] | 예측 두께 [nm] | 측정 두께 [nm] | 두께 오차 [nm] |
|---:|---:|---:|---:|---:|---:|
| 30 | 6.5210 | 7.312 | 32.6051 | 36.56 | −3.9549 |
| 50 | 10.2473 | 10.660 | 51.2367 | 53.30 | −2.0633 |
| 70 | 13.9736 | 13.872 | 69.8682 | 69.36 | +0.5082 |

수치 재현: 훈련 입력 T=[973.15,973.15,1023.15,1023.15] K, x=[.0022,.003,.0022,.003], v=[6.568,8.008,17.132,21.668] nm/min; 설계행렬 열 [1,1/T], 응답 ln(v/x). Python numpy.linalg.lstsq로 산출. 이 세 점의 두께 MAE≈2.18 nm, RMSE≈2.59 nm, 최대 절대오차≈3.95 nm(반올림 전 오차 기준). 측정치는 위 원자료의 Table 1이고 모델 결과는 본 계산이다.

도전 데이터: 700°C·30 sccm에서 모델 예측 3.9522 nm/min 즉 19.7608 nm인데 측정은 10 nm 미만이다. 검열 범위를 벗어나므로 이 조건에서의 절대 두께 오차는 9.76 nm보다 크다. 750°C·30 sccm 예측은 10.4995 nm/min 즉 52.4976 nm이며 측정 59.14 nm, 오차 약 −6.64 nm이다. 이 두 조건을 숨기지 않는다. 선형 유량·Arrhenius 상관을 운전 영역 전체의 합격이라고 판정할 수 없다. 핵생성 지연, 온도 편차, 계측 한계, 수소 피복 및 전달 효과 등을 별도 실험으로 구분해야 하며 이 자료만으로 원인을 단정하지 않는다.

**중요한 제한:** 원문 전체 표를 보고 조사했기 때문에 이 결과는 파라미터 회귀로부터 분리된 *retrospective hold-out 시범*이지, 사전 봉인된 독립 블라인드 검증이 아니다. 공개된 데이터를 이미 읽은 연구자가 선택한 분할 및 계산 모델이므로 검증을 통과했다는 주장을 하지 않는다. 허용오차도 결과를 본 후 맞추지 않는다. 동일 조건에서 계측 불확도를 제공하는 엄격한 사전 봉인 검증 데이터: not found.

### 6.2 사례 V2 — 실제 블라인드 검증 계획(실행 전 등록)

[제안] 독립 운영자가 V1과 다른 신규 웨이퍼를 이용한 정상 조건 재시험을 실시하고, 그 결과를 모델 담당자에게 공개하기 전에 아래 계약을 작성한다. V1의 725°C·50 sccm과 같은 레시피라도 물리적으로 새 실험이면 별개의 자료다. 신규 검증에서 두께·온도·유량의 측정 장비와 교정 정보가 확보되어야 한다. 구체적인 공장 레시피 안전운전 지침이 아니라 모델 검증 설계이다.

| 계약 항목 | 사전 고정 내용 |
|---|---|
| ID | S106-V2-new-wafer; 장치 ID, 기판 및 막종, 장치 상태, 레시피 버전 |
| 입력 이력 | 검증 대상의 의도된 T_s=998.15 K, 총압 20 Torr, 순수 실란 환산 50 sccm, H₂ carrier 20 slm, 300 s 노출; 실제 계측 이력 T_s(t), P(t), F_i(t) 및 초기 재고를 봉인 기록 |
| 예측량 | 각 웨이퍼 면적가중 Δh [nm], 보조 지표 평균 v_h [nm/min], 실제 A_w·ρ_f·기체 기준 상태·유출 등 확보 시 η_w [%] |
| 파라미터 | 모델 버전, 코드·계수 hash, 보정 데이터 ID, k_s·k_g 독립 식별 또는 유효상관의 라벨, 초기 상태 파일 |
| 출력 봉인 | 관측 결과를 열기 전 입력·예측·허용오차·불확도 계산방법을 저장; 데이터 관리자 분리 |
| 오차 단위 | 두께 오차 nm, 성장률 nm/min, 효율 차이 percentage points(100×η_pred−100×η_obs) |
| 중단 조건 | 불확도 미확인, 실제 입력 누락, 재료/기구 변화, 미폐합 수지 등은 INCONCLUSIVE 또는 OUT_OF_DOMAIN |
| 반복 설계 | 독립 웨이퍼 단위 반복 수와 lot/chamber 효과를 사전에 계획; 위치 다섯 점은 반복 wafer 다섯 장이 아님 |

한 개 이상의 추가 유량 및 온도 수준, 실제 가스 변화 이력이 있는 동적 시험을 별도 봉인하는 것이 권고된다. 정상 평균 성장률만으로 k_g와 k_s를 모두 식별할 수 없기 때문이다. 별도 독립 전달계수는 비반응성 tracer 시험으로 혼합·체류를 먼저 추정하고, 동일 형상의 별도 전달 계측 또는 검증된 수치해석으로 k_g를 제한한다. tracer 체류시간을 직접 k_g와 동일시하지 않는다. 표면 계수는 전달 영향이 작음을 독립 확인한 실험에서 추정한다. 관련 실험 선례: https://doi.org/10.1016/0009-2509(96)00118-2 ; https://doi.org/10.1149/1.2220770 ; https://doi.org/10.1149/1.1838458 .

### 6.3 허용오차는 결과가 아니라 사용 목적과 불확도로 결정

ASME V&V 20-2009 (R2021)은 특정 validation variable 및 validation point에서 실험과 수치 결과의 비교 및 불확도 평가를 다룬다. JCGM 100:2008(GUM)은 계측 불확도 산출의 참고이다. 이 표준들이 본 공정의 5%, 10% 등의 합격률을 자동으로 지정하는 것은 아니다.
- https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer
- https://doi.org/10.59161/JCGM100-2008E

$$
e_j=h^{pred}_j-h^{obs}_j\ [\mathrm{nm}],\quad
MAE=\frac1n\sum_{j=1}^n|e_j|,\quad
RMSE=\sqrt{\frac1n\sum_{j=1}^n e_j^2}.
$$

n은 독립 검증 조건/웨이퍼 평균 관측치 개수이며 위치별 데이터의 수와 다르다. 양의 관측치에 한해 relative error=100 e_j/h_obs,j [%]; 0 또는 검열 자료는 이 식으로 계산하지 않는다.

각 검증점의 표준불확도 결합(독립 가정; 상관 시 공분산 포함)은

$$
u_{\rm val}^2=u_{\rm meas}^2+u_{\rm input}^2+u_{\rm param}^2+u_{\rm num}^2+u_{\rm dig}^2,\quad
U_{\rm val}=k\,u_{\rm val}.
$$

모든 항은 검증량과 동일한 단위(nm 등). u_meas는 두께 측정의 반복·보정·광학 모델 불확도, u_input은 실제 온도·압력·유량의 불확도 전파, u_param은 보정계수 불확도, u_num은 수치 적분 및 시간/공간 이산화, u_dig는 그림을 디지타이즈할 때의 오차다. 동일 계측 오차가 보정과 검증에 공유되면 독립 합산 대신 공분산을 사용한다. k의 선택과 포함 확률을 사전 명시한다. 표준 접근의 근거는 위 GUM·ASME이며 파라미터 및 디지타이즈 항을 명시적으로 나눈 것은 본 계약 설계다.

반응 지배 및 고정 농도의 경우 대략적인 온도 민감도는 ∂ln k_s/∂T=E_a/(RT²). 예를 들어 E_a=161.774 kJ/mol, T=998.15 K를 대입한 회고적 모델의 민감도는 약 0.0195 K⁻¹로 1 K 변화에 약 1.95%의 성장계수 변화에 해당한다(미분의 국소 근사이며 실측 불확도가 아니다). 따라서 온도 센서 편향을 무시하고 성장률 오차를 전부 모델에 귀속할 수 없다. 원식의 근거 https://ocw.mit.edu/courses/6-152j-micro-nano-processing-technology-fall-2005/cvd.pdf .

[제안 합격 정책] 먼저 사용자 의사결정의 필요한 최대 허용 편차 T_use [nm]를 설계 사양이나 공정 스펙에서 정하고, 예측을 본 뒤 변경하지 않는다. 이때 아래 판정은 보수적 구간 기반 설계 선택이다.
- PASS: |e_j|+U_val,j≤T_use,j (모든 주요 검증점).
- FAIL: |e_j|−U_val,j>T_use,j (한 개 이상의 주요 검증점).
- 나머지: INCONCLUSIVE. 필수 계측 불확도가 없으면 역시 INCONCLUSIVE.
- T_use가 결정되지 않았다면 검증 비교 오차만 보고한다. 결과에 맞춘 임의 허용오차는 금지.
- 별도 수치 검증으로 시간 간격 절반/4분의1 재실행, 보존식 잔차, 0 공급·0 표면·0 반응·초기 재고 및 save/restore 일치성을 테스트한다. 허용 수치오차는 목표 스펙의 사전 배정분으로 정한다.

해당 제조 시스템이 요구하는 절대 두께 오차 허용치, 기판별 공정 규격, 신규 데이터의 표준불확도: not found. 따라서 6.1의 계산 결과를 PASS라고 판정하지 않았다.

## 7. 구현·연구 라이브러리 반영 권고

### 7.1 모델과 계수 레지스트리

프로파일 이름 제안: cvd.silane_si.thermal.v1. 각 프로파일은 precursor species, film formula, ν_f, M_f, ρ_f, substrate material/conditioning, carrier mixture, reactor geometry tag, area/volume, valid T/P/F ranges, k_s model, k_g model, wall/side losses, measurement identifiers, coefficients with units/covariance, provenance URL, calibration dataset ID, validation dataset ID, status를 보존한다.

계수의 evidence_type을 direct_measured / external_inferred / fitted_same_data / correlation_estimate / assumption / not_found로 구분한다. 같은 수치를 반복 사용하더라도 의미와 단위가 일치하지 않으면 호환되지 않는다. 참조: 독립 반응계수 모델 선례 https://doi.org/10.1016/0009-2509(96)00068-1 ; https://doi.org/10.1149/1.1838458 .

### 7.2 모델 선택 및 실행 테스트

| 모델 | 상태 | 선택 조건 | 현재 판정 |
|---|---|---|---|
| M0 empirical | h, 누적 공급량 | 동일 장치 고정 레시피 근처의 실험 상관 | D1 회고적 부분 예측 가능; 일부 조건 실패, 미승인 |
| M1 resistance + inventory | h, n_g, 누적 제품·벽·배출 | 단일 제한 전구체, 1차 표면·전달 가정, 준정상 경계층 | 구현 권고, 독립 k_g·k_s 쌍과 공급효율 검증 미확보 |
| M2 reaction + multispecies | h_i, n_i, surface coverage | 수소 억제, gas pyrolysis, 중간체·포화 관측 | 외부 상세 실험 근거 존재, 우리 구현 검증 미실시 |
| M3 spatial transport | 면·셀별 h_i, n_i 및 온도/속도 | 공간 편차, 다중 웨이퍼 고갈, 복잡한 유동 | 검증된 외부 솔버/형상별 모델 사용 권고 |

근거: https://ocw.mit.edu/courses/6-152j-micro-nano-processing-technology-fall-2005/cvd.pdf ; https://doi.org/10.1149/1.1838458 ; https://doi.org/10.1016/0009-2509(96)00068-1 .

각 스텝의 출력은 tick start/end, actual inputs, C_b,C_s,k_g,k_s,Da, n_g before/after, precursor feed/outlet/wafer/wall mol, Δh [nm], η_w [구간 및 누적], balance residual [mol], warnings, source parameter version을 포함한다. M1은 해석적 업데이트로 보존식의 수치 검증을 수행한다. 공통 엔진은 시간·단위·형상/면 역할·가스 유동 및 온도 연결을 맡고 프로파일이 반응식·재료 계수·검증 범위를 제공하는 분업을 권고한다. 결과 상태 저장/복구 시 모든 화학종 재고와 누적 장부를 함께 보존해야 한다. 이 문단은 프로젝트 설계 제안이다.

### 7.3 조사 한계와 미확보 항목

- 특정 CVD 반응기에서 독립적으로 측정된 k_g(T,P,Q), k_s(T,p,coverage), 벽면 성장계수, 실란/H₂ 확산계수의 완전한 범위와 공분산: not found.
- D1 실제 기판 온도·MFC·압력 시계열과 기기별 교정 성적서, 반복 wafer 분산, 박막 밀도/정확한 유효 성장 면적, 배출·벽면 수지의 원시 테이블: not found.
- D2/D3 그림의 원시 CSV 및 개별 측정점의 추적 가능한 불확도: not found.
- SiC, SiO₂, Si₃N₄, W, PECVD, ALD에 적용할 수 있는 본 모델의 공통 계수: not found; 범위 밖이다.
- 실제 신규 블라인드 검증과 사용 목적상 사전 허용오차: not found. 회고적 분리 결과는 계산했으나 합격 판정하지 않았다.
- 공개 전문을 제공한 UMD·TU/e·Twente·MIT 자료는 웹에서 텍스트로 열어 읽고 절/원표를 대조했다. PDF 페이지 스크린샷 요청은 캐시 오류로 실패하여 시각적 페이지 대조는 미완료이다. ScienceDirect 일부 및 ACS·MDPI 원문 직접 열람은 접근 제한으로 실패하여 해당 자료는 공개 초록/서지 범위에서만 사용했다. 수치 원표의 PDF 텍스트 추출을 우선 사용했으며 UMD의 Table 2에 병기된 cm/s 값 일부는 µm/min 값과 단위 환산이 맞지 않는 것으로 보이므로 해당 cm/s 열을 채택하지 않았다.
- 선정한 기본 화학계는 SiH₄→Si이며, 요청이 일반 CVD였기 때문에 데이터 가용성과 검증 가능성을 우선해 선택한 가정이다. 실제 공장 적용에는 해당 장치·재질의 별도 검증이 필요하다.

## 8. 최종 권고–근거 URL 매핑

| ID | 권고 | 근거(저자·연도·문헌 및 원문 URL) | 채택 상태 |
|---|---|---|---|
| R01 | 표면 반응과 기상 전달을 직렬 저항으로 구성, 단위 m/s 통일 | MIT OCW, 2005, Chemical Vapor Deposition, https://ocw.mit.edu/courses/6-152j-micro-nano-processing-technology-fall-2005/cvd.pdf | 기본 모델 구조 채택 권고 |
| R02 | 단일 전구체 몰수 재고·유출·벽면·제품의 수지와 시간 적분 추가 | Weerts et al., 1996, Chemical Engineering Science, https://doi.org/10.1016/0009-2509(96)00118-2 ; Weerts et al., 1998, J. Electrochem. Soc., https://pure.tue.nl/ws/portalfiles/portal/1543675/617644.pdf | 설계 제안, 수치 검증 필요 |
| R03 | 가스별 MFC 교정, 표준 상태 명시 및 몰수 환산 | NIST Gas Flow Standards, https://www.nist.gov/laboratories/tools-instruments/gas-flow-standards ; NIST Semiconductor Gas Flow, https://www.nist.gov/programs-projects/gas-flow-and-properties-standards-and-models-flow-metering-semiconductor-gases | 필수 계측 |
| R04 | 실기판 온도·방사율·열전대 및 추적 가능한 불확도 계측 | NIST RTP Calibration, 2003, https://www.nist.gov/publications/calibration-radiation-thermometers-rapid-thermal-processing-tools-using-si-wafers-thin ; NIST RTP temperature, 2008, https://www.nist.gov/publications/determining-wafer-temperature-spectral-radiance-temperature-nist-rtp-test-bed | 필수 계측 |
| R05 | 총압과 기상 조성을 분리하여 국소 농도 측정/추정 | NIST Low Pressure Gauges, https://www.nist.gov/laboratories/tools-instruments/low-pressure-gauges ; Weerts et al., 1998, https://doi.org/10.1149/1.1838458 | 필수 계측 |
| R06 | 광학 두께 모델을 기록하고 막 밀도·질량으로 별도 수지 확인 | Belzer et al., 1998, NIST SP 400-100, https://www.nist.gov/publications/semiconductor-measurement-technology-thin-film-reference-materials-development-final ; PDG silicon, https://pdg.lbl.gov/2022/AtomicNuclearProperties/HTML/silicon_Si.html | 밀도 독립 측정 필요 |
| R07 | 형상별 Sh/Re/Sc 또는 별도 측정으로 k_g 결정 | Perry's Handbook 7th ed., Table 5-21, https://schneider.cheme.cmu.edu/Files/Perry%27s%20Chemical%20Engineers%27%20Handbook%207th%20Edition/5.%20Heat%20and%20Mass%20Transfer.pdf ; Fuller et al. 1966, https://doi.org/10.1021/ie50677a007 ; Delft 2006, https://diamhomes.ewi.tudelft.nl/~kvuik/papers/Vel06cVK.pdf | 상관 적용 조건 확인; 독립 k_g not found |
| R08 | 표면반응 독립 시험, sticking·흡착·순증착 구별 | Gates et al., 1989, Chem. Phys. Lett., https://doi.org/10.1016/0009-2614(89)87141-6 ; Gates et al., 1990, J. Chem. Phys., https://doi.org/10.1063/1.457912 ; Holleman & Verweij, 1993, https://research.utwente.nl/files/6857778/extraction.pdf | 외부 조건부 계수만 확보 |
| R09 | 포화/기상 반응/핵생성 영역에서 축약식 승격 | Holleman & Verweij, 1993, https://doi.org/10.1149/1.2220770 ; Van den Brekel & Bollen, 1981, https://doi.org/10.1016/0022-0248(81)90475-9 ; Cocheteau et al., 2008, https://doi.org/10.1016/j.cej.2008.02.027 | 외삽 금지 게이트 |
| R10 | D1 3×3 온도–유량 행렬의 두께 원표 및 검열값 확보 | Newman et al., 1998, UMD ISR TR 98-45, Table 1–2, Fig.27–30, https://api.drum.lib.umd.edu/server/api/core/bitstreams/fa3b4cef-117b-4a16-9fa7-24952e32dd5d/content | 재현 데이터로 채택; 계측 불확도 미확보 |
| R11 | D2의 기상 조성·전환율·성장률을 병행 비교 | Weerts et al., 1998, J. Electrochem. Soc., Figs.1–4, Tables I, IV–V, https://pure.tue.nl/ws/portalfiles/portal/1543675/617644.pdf | 공개 그림/표; raw CSV not found |
| R12 | 독립 반응계수와 다른 반응기의 검증 선례 사용 | Weerts et al., 1996, Chemical Engineering Science 51(10), https://doi.org/10.1016/0009-2509(96)00068-1 ; https://research.tue.nl/en/publications/low-pressure-chemical-vapour-deposition-of-polycrystalline-silico/ | 초록 확인; 원표 not found |
| R13 | 사전 봉인 신규 웨이퍼, 단위 오차 및 목적 기반 허용치 | ASME V&V 20-2009(R2021), https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; JCGM 100:2008, https://doi.org/10.59161/JCGM100-2008E | 계약 제안; 블라인드 실측 미실행 |
| R14 | 공급 효율과 실란 전환율·벽면 손실 분리 | Weerts et al., 1998, J. Electrochem. Soc., https://doi.org/10.1149/1.1838458 ; NIST gas flow https://www.nist.gov/laboratories/tools-instruments/gas-flow-standards | 지표 정의 채택 권고; η_w 실측 검증 not found |
