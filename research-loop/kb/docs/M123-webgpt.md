---
id: M123-webgpt
question_id: M123
domain: manufacturing-processes
source: webgpt
title: 스크루 압출의 토출량과 다이 압력
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SCREW_EXTRUSION 행의 공정 모델·실측 연결 한계
---
# M123 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M123 — 단축 스크루 압출기와 다이의 정상상태 운전점에서 토출량을 계산하는 축약 물리 모델

조사일: 2026-11-28. 일반 채팅 및 웹 검색으로 수행. 대상: TAKT 공장 시뮬레이터 및 공통 물리 엔진의 비반도체 공정 라이브러리.

## 0. 결론 및 근거 등급

**권고: 완전 용융된 열가소성 수지의 단축 스크루 계량부(metering section)와 다이를 각각 유동 요소로 만들고, 두 요소의 압력과 질량유량이 일치하는 정상 운전점을 스칼라 근 찾기로 구한다.** 최초 구현은 뉴턴 유체 Couette–Poiseuille 모델을 검산 기준으로 사용하고, 실제 수지에는 독립적으로 측정한 전단박화 점도를 이용하는 1차원 비선형 수치적분 모델을 우선 제공한다. 형상과 재료가 복잡하면 네트워크 모델 또는 검증된 기계별 특성곡선으로 전환한다. 스크루의 압력 상승과 다이의 압력 손실을 구분하는 것이 핵심이다. 이 권고는 고전 유동식과 실험 비교 결과에 기반한 본 보고서의 설계 제안이지, 해당 구현이 이미 실험 검증되었다는 뜻은 아니다. 근거: https://doi.org/10.3390/polym14050875 ; https://doi.org/10.3390/polym10080929 ; https://doi.org/10.1007/s00170-022-10009-5 .

| 등급 | 의미 | 이번 조사 판정 |
|---|---|---|
| 확립 | 가정 안에서 운동량·질량 보존 및 구성식으로 도출되는 결과 | 뉴턴 유체의 선형 견인 유동+압력 유동, 다이의 완전 발달 압력 유동, 정상상태 질량 연속 |
| 일반적 관행/조건부 | 문헌에서 사용되지만 적용범위와 검증을 요구 | 등온·비압축·무미끄럼·일반화 뉴턴 유체, 실측 유변물성 기반 power law/Carreau–Yasuda, 정상상태 토출량 계량 |
| 논쟁/제약 | 근사 방법이나 해석에 따라 실제 예측이 달라지는 부분 | 전단박화 유체에 선형 중첩을 그대로 적용, 벽면 미끄럼을 무시, 하나의 유효 점도로 모든 유동 표현, 장비별 회귀식의 외삽 |
| 제안 | TAKT용 설계 또는 시험계획 | 모델 선택 게이트, 판정 계약, 이산 시간 적분 |
| not found | 이번 공개 자료 조사에서 확인하지 못한 항목 | 완전한 다중 rpm·다중 배압 원시 데이터와 모든 계측 불확도·계량부 입구압·실제 온도 이력을 동시에 갖춘 단일 공개 자료, 보편적 계수/허용오차 |

구분 근거: Marschik, Roland, Osswald (2022), Polymers 14(5), 875, https://doi.org/10.3390/polym14050875 ; Marschik, Roland, Miethlinger (2018), Polymers 10(8), 929, https://doi.org/10.3390/polym10080929 ; Bovo, Sorgato, Lucchetta (2022), International Journal of Advanced Manufacturing Technology 122, 2379–2390, https://doi.org/10.1007/s00170-022-10009-5 .

### 0.1 범위와 조사 방법

검색어: single screw extrusion, screw characteristic pressure throughput, adjustable back pressure valve, drag pressure flow, shear thinning metering channel, capillary rheometry, pressure sensor accuracy, high-speed single-screw extruder experimental dataset, validation uncertainty. 고전 논문/교재의 서지, 공개 실험 논문, 표준기관의 공개 범위 설명, 데이터 저장소를 교차 확인했다. 특히 2018/2022년 Polymers 논문 PDF의 본문·표·그림 설명과 Springer 공개 논문 본문, Zenodo 데이터 목록을 읽었다. 일부 MDPI/PMC HTML 직접 열람에는 429/reCAPTCHA, PDF 페이지 이미지 조회에는 cache miss, Wiley PDF에는 403이 발생했다. 따라서 도표를 픽셀 단위로 독립 판독·수치화한 결과는 제공하지 않으며, 공개 검색으로 읽을 수 있었던 표/본문과 그래프의 위치를 근거로 삼는다. Zenodo XLSX의 실제 셀 및 원시 시계열은 이 조사에서 다운로드·검산하지 않았다. 표준 전문 및 고전 유료 논문의 전문도 not found(공개 서지·초록 수준). 제시한 방정식 중 직접 도출한 식과 실험 회귀식을 명확히 구분한다.

가정: 연속 압출이며 왕복 스크루 사출 계량, 이축 혼련, 금속 소성 압출, 전지 전극 슬러리 압출 전체를 같은 모델로 취급하지 않는다. 용융수지 단상, 완전 충전 계량부, 일정한 기하학적 치수, 시간 구간마다 알려진 용융온도 및 입구 압력, 대기 또는 지정된 출구압을 기본으로 한다. 해당 가정의 문헌 근거: https://doi.org/10.3390/polym14050875 ; https://doi.org/10.3390/polym10080929 . 재료·장비가 특정되지 않았으므로 보편적인 숫자 기본값을 채택하지 않았다.

## 1. (a) 공정 경계와 관측량

### 1.1 경계

모델의 입력 단면은 스크루 계량부의 완전 용융 유입면, 연결면은 스크루 끝/어댑터, 출력 단면은 다이 출구로 둔다. 호퍼 공급, 고체 이송, 압축·용융, 필터/브레이커 플레이트, 냉각·인취·절단은 필요시 별도 연결 요소로 둔다. 스크루 내부에 압력을 이미 만들어 주는 상류 구간이 있을 수 있으므로 계량부 시작 압력을 대기압으로 자동 가정하지 않는다. 2018년 실험의 개방 토출 사례에는 오히려 계량부에서 압력이 감소하는 경우가 있었다. 근거: https://doi.org/10.3390/polym10080929 (서론, §4); https://doi.org/10.1007/s00170-023-11906-z (§2, §3).

TAKT에서 물질 상태는 polymer_id, grade/lot, melt_mass_kg, melt_temperature_K, geometry_version, rheology_version, inlet_pressure_Pa, outlet_pressure_Pa 및 단계 이력으로 제안한다. 연속 압출을 개별 제품으로 연결할 때는 출력 질량을 보존하는 가상 버퍼 및 절단 규칙을 둔다. 압출 직후의 토출량은 측정 가능한 변화이지만, 완제품 품질·경화·배향·냉각 치수의 정확성을 보장하지 않는다. 튜브 중량과 기하학적 치수를 연속식과 연결한 실험 사례: https://doi.org/10.1007/s00170-023-11906-z (§3.1).

### 1.2 측정 및 저장 계약(제안)

| 입력 또는 관측량 | 단위 | 측정·기록 방법 및 주의점 | 근거 URL |
|---|---|---|---|
| 스크루 속도 N | rev/s, 원시 rpm | 축 엔코더/제어기 실측; 설정값과 구분. rpm/60으로 SI 변환 | https://doi.org/10.1002/pola.70118 |
| 스크루 지름 D, 피치 t_s, 유효 채널 폭 w, 깊이 h, 축 길이 L_a, 플라이트 간극 δ | m | 제작도면 또는 CMM/실측, 플라이트 폭·개수·마모 상태 기록. 채널 길이와 축방향 길이 구분 | https://doi.org/10.3390/polym10080929 (Table 5); https://doi.org/10.5281/zenodo.17673742 |
| 다이 R 또는 W,H 및 land 길이 L_d | m | 원형 반경 R 또는 슬릿 폭 W와 전체 틈새 H; 어댑터·필터·수축부의 별도 압손 및 센서 위치 명기 | https://doi.org/10.3390/polym17202782 ; https://doi.org/10.1007/s00170-023-11906-z |
| p_i, p_h, p_o | Pa | 계량부 입구, 헤드, 출구의 압력. 고온 용융압 센서 사용; 동일 기준압, 영점·범위·열 드리프트 및 동기화 기록 | https://doi.org/10.3390/polym10080929 ; https://doi.org/10.1007/s00170-023-11906-z |
| 용융온도 T_m 및 다이 유동온도 T_d | K | 배럴 히터 설정값과 실제 용융온도 분리; 침적형 센서 또는 다점 온도 측정; 위치·응답시간 기록 | https://doi.org/10.3390/polym14030587 ; https://doi.org/10.1002/pola.70118 |
| K_0,n,β 또는 Carreau–Yasuda 계수 | 아래 정의 참조 | 별도 rheometer로 온도별 전단응력–전단율 측정 후 회귀. 토출량 검증 자료를 물성 추정에 재사용하지 않음 | https://www.iso.org/standard/80003.html ; https://doi.org/10.3390/polym14030587 ; https://doi.org/10.3390/polym10080929 |
| 밀도 ρ(T,p) | kg/m³ | 용융 밀도 또는 pvT 측정. 고체 밀도/펠릿 벌크 밀도 대입 금지 | https://www.iso.org/standard/85976.html ; https://doi.org/10.3390/polym14030587 |
| 토출 질량유량 G | kg/s 또는 kg/h | 정상상태에서 수집 질량 차/시간; 반복 또는 저울 시계열 회귀, 평균·산포·시각 기록 | https://doi.org/10.1007/s00170-023-11906-z ; https://doi.org/10.1002/pola.70118 |
| 축 토크 M_s, 소비전력 P_el | N·m, W | 구동기 토크·전력계; 히터/냉각/인취 보조전력 분리. 유압/압력 일만을 전기소비로 간주하지 않음 | https://doi.org/10.5281/zenodo.17672241 ; https://doi.org/10.3390/polym14050875 |

관측 정의(질량보존 및 단위환산):

$$G_{\mathrm{obs}}=\frac{m(t_b)-m(t_a)}{t_b-t_a},\quad G_{\mathrm{kg/h}}=3600G_{\mathrm{kg/s}},\quad Q=G/\rho.$$

여기서 m은 누적 수집 질량(kg), t_a,t_b는 수집 시작/끝(s), G는 질량유량(kg/s), Q는 체적유량(m³/s). 정상구간에서 저울 시계열의 회귀 기울기로도 추정 가능하다. 2023년 사례는 2분 수집 계량, 2026년 연구는 저울 시계열 회귀를 사용했다(https://doi.org/10.1007/s00170-023-11906-z ; https://doi.org/10.1002/pola.70118). 1 bar = 100,000 Pa, 1 MPa = 1,000,000 Pa는 단위 환산 정의이다.

### 1.3 유변물성 측정과 교정

원형 모세관의 반경 R, 충분히 발달된 측정 길이 L, 입구손실을 보정한 압력 강하 Δp, 체적유량 Q로 벽 전단응력과 겉보기 전단율을 구한다.

$$\tau_w=R\Delta p/(2L),\quad \dot\gamma_{a}=4Q/(\pi R^3),\quad \dot\gamma_w=\frac{3n+1}{4n}\dot\gamma_a,\quad \eta=\tau_w/\dot\gamma_w.$$

슬릿(전체 간격 H, 폭 W, W≫H)에서는

$$\tau_w=H\Delta p/(2L),\quad \dot\gamma_a=6Q/(WH^2),\quad \dot\gamma_w=\frac{2n+1}{3n}\dot\gamma_a.$$

여기서 τ_w는 Pa, γ̇는 s⁻¹, η는 Pa·s, n은 국소 응력–전단율 로그 기울기(무차원). power law와 무미끄럼 조건에서 위 보정계수가 성립한다. 일반 물성에서는 Rabinowitsch 보정에 실제 로그 기울기를 사용한다. 서로 다른 L/R로 입구 손실을 분리하는 Bagley 방식과 벽 미끄럼을 확인하기 위한 여러 반경/간격 시험을 권고한다. 입구 손실이나 미끄럼이 남으면 단순 점도식은 겉보기 물성이다. 출처: Wilczyński, Buziak, Lewandowski, Wilczyński (2025), Polymers 17(20), 2782, https://doi.org/10.3390/polym17202782 (모세관/슬릿 유변측정 및 보정); Rathner et al. (2022), https://doi.org/10.3390/polym14030587 (§2.1); ISO 11443:2021, https://www.iso.org/standard/80003.html . 특정 장비의 압력·온도 교정 성적서 및 원시 점도 데이터별 공분산: not found.

## 2. (b) 표준 참고문헌과 지배방정식

### 2.1 참고문헌

| 자료 | 성격 및 이용 |
|---|---|
| J. F. Carley, R. S. Mallouk, J. M. McKelvey (1953), Simplified Flow Theory for Screw Extruders, Industrial & Engineering Chemistry 45(5), 974–978, https://doi.org/10.1021/ie50521a032 | 고전 스크루 유동 연구. 서지 확인, 전문 not found; 아래 식의 공개 근거는 2022년 리뷰 |
| Chris Rauwendaal (2014), Polymer Extrusion, 5th ed., Hanser, https://www.hanserpublications.com/Polymer-Extrusion/978-1-56990-516-6 | 압출 하드웨어·계측·물성·스크루/다이 설계의 교재. 공개 서지·목차 확인 |
| Marschik, Roland, Osswald (2022), Melt Conveying in Single-Screw Extruders: Modeling and Simulation, Polymers 14(5), 875, https://doi.org/10.3390/polym14050875 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8912815/ | 방정식, 형상 보정, 전단박화와 비등온, 누설의 공개 리뷰 |
| Marschik, Roland, Miethlinger (2018), A Network-Theory-Based Comparative Study of Melt-Conveying Models in Single-Screw Extrusion: A. Isothermal Flow, Polymers 10(8), 929, https://doi.org/10.3390/polym10080929 ; https://www.mdpi.com/2073-4360/10/8/929/pdf | 계수·형상·계측·실험비교의 1차 연구 |
| ISO 11443:2021, https://www.iso.org/standard/80003.html ; ASTM D3835-24, https://store.astm.org/standards/d3835 | 모세관/슬릿 유변계 및 모세관 유변계 참고 규격. 공개 범위/서지만 확인 |
| ISO 17744:2025, https://www.iso.org/standard/85976.html | 온도·압력에 따른 비체적 측정, 공개 범위 확인 |
| ASME V&V 20-2009 (R2021), https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer | 특정 검증점에서 실험과 수치해의 오차·불확도 비교. 본 보고서는 원칙을 참고하며 규격 적합성을 인증하지 않음 |

### 2.2 뉴턴 유체: 기준 모델 L0

[확립, 제한 가정] 단축 나사산을 펼친 직사각 채널에서 z는 나선 하류 방향, y는 스크루 뿌리면에서 배럴까지의 거리(0≤y≤h). 스크루 고정 좌표계에서 배럴의 하류방향 속도를 U로 표현한다. 헬릭스 각 θ는 원주방향 기준, 단일 플라이트 피치 t_s의 경우 tan θ=t_s/(πD), U=πDN cos θ. 축 길이 L_a에 대한 나선 길이 L_c=L_a/sin θ. 폭 w는 나선에 수직인 실제 유효 채널 폭으로 입력한다(플라이트 폭의 좌표 정의를 혼동하지 말 것). m_f는 동일한 병렬 채널 개수이다.

계량부 압력 상승 Δp_s=p_h-p_i, 압력기울기 g=Δp_s/L_c. 층류, 등온, 완전 발달, 점도 일정, 무미끄럼 조건:

$$\eta \frac{d^2u}{dy^2}=g,\quad u(0)=0,\quad u(h)=U.$$

$$u(y)=\frac{U y}{h}-\frac{g}{2\eta}y(h-y).$$

$$Q_s=m_f\left(F_d\frac{whU}{2}-F_p\frac{wh^3}{12\eta}\frac{p_h-p_i}{L_c}\right)-Q_{\mathrm{leak}}.$$

u,U [m/s], y,h,w,D,L_a,L_c,t_s [m], η [Pa·s], p [Pa], g [Pa/m], F_d,F_p [무차원], Q_s,Q_leak [m³/s]. 첫 항은 회전 견인 유동(drag flow), 두 번째는 양의 압력기울기에 의해 감소하는 유량(pressure backflow). g<0이면 압력 유동이 오히려 이송을 돕는다. Q_leak은 여기서 순하류 유량에서 차감되는 별도 추정 순우회량이며, 네트워크로 누설을 포함했다면 중복 차감하지 않는다. 일반 형상에는 개별 간극 간의 압력차와 횡방향 유동을 사용한다.

문헌: https://doi.org/10.3390/polym14050875 (특히 식 50 및 형상계수); https://doi.org/10.3390/polym10080929 (§3). 폭이 충분히 넓으면 F_d=F_p=1 및 Q_leak=0으로 출발한다. 2018년 논문의 식 (12),(13)에 제시된 뉴턴 직사각 채널 형상계수의 급수:

$$F_d=\frac{16w}{\pi^3h}\sum_{j=1,3,5,\dots}\frac{\tanh(j\pi h/(2w))}{j^3}$$

$$F_p=1-\frac{192h}{\pi^5w}\sum_{j=1,3,5,\dots}\frac{\tanh(j\pi w/(2h))}{j^5}.$$

여기서 위 F_p의 tanh 인수는 직사각형의 대칭 경계에서 폭/반간격 정의를 통일한 표현이다. 2018년 논문의 PDF 텍스트 추출에는 w/h로 표시되는 부분이 있으므로 실제 적용 시 원본 식과 폭 정의를 재확인하고, 급수와 독립 수치해를 교차 검산한다. 화면 이미지 재확인 실패로 해당 인수의 원문 판독은 not found. F_d,F_p는 전단박화에서 정확한 보정값으로 전용하면 안 된다(https://doi.org/10.3390/polym10080929 ; https://doi.org/10.3390/polym14050875). 첫 릴리스는 넓은 채널만 지원하거나 뉴턴 직사각 해의 별도 단위시험을 통과한 경우에만 형상계수를 사용한다.

간단한 형태:

$$Q_s=A N-B (p_h-p_i)/\eta,\quad A=m_f F_d wh\pi D\cos\theta/2,\quad B=m_f F_p wh^3/(12L_c).$$

누설 없는 경우 A [m³/rev], B [m³], N [rev/s]. A는 기하학적 견인 용량이지 독립적인 재료상수나 실측 펌프 효율이 아니다. B는 유동 전도 기하학 계수이다. 실제 전체 스크루에 대해 회귀한 A,B는 공급·용융 효과를 포함할 수 있으므로 이 기하학식으로 얻은 A,B와 구분한다.

### 2.3 다이의 저항

[확립, 제한 가정] 원형 관 또는 충분히 넓은 평행 슬릿에서 압력 구동의 완전 발달 유동을 가정한다. Δp_d=p_h-p_o, L_d는 land 길이, G_d=Δp_d/L_d [Pa/m]. Newtonian:

$$Q_{d,\mathrm{round}}=\frac{\pi R^4}{8\eta L_d}\Delta p_d,\qquad Q_{d,\mathrm{slit}}=\frac{WH^3}{12\eta L_d}\Delta p_d.$$

R [m]는 원형 반경, W [m]는 슬릿 폭, H [m]는 전체 간격. 다이 형상계수 C_d=πR⁴/(8L_d) 또는 WH³/(12L_d) [m³]라 정의하면 Q_d=C_d Δp_d/η. 근거: https://doi.org/10.3390/polym17202782 ; https://doi.org/10.1007/s00170-023-11906-z (식 9). 급격 수축과 입구 유동, 필터, 복잡한 매니폴드는 직관 한 개로 치환하지 않는다. 필요시 별도 보정/네트워크.

### 2.4 전단박화와 온도

[일반적 관행, 적용범위 제한] Ostwald–de Waele power law:

$$\tau=K(T)|\dot\gamma|^{n-1}\dot\gamma,\quad \eta=K(T)|\dot\gamma|^{n-1},\quad K(T)=K_0\exp[-\beta(T-T_0)].$$

τ [Pa]는 부호 있는 전단응력, γ̇ [s⁻¹], n 무차원, K_0,K(T) [Pa·sⁿ], β [K⁻¹], T,T_0 [K 또는 동일 기준의 °C]. n=1이면 뉴턴 유체, 0<n<1이면 전단박화. 이는 측정 전단율 범위 내 근사이다. 근거: https://doi.org/10.3390/polym14030587 (식 1); https://doi.org/10.3390/polym14050875 (식 16–18).

저전단 뉴턴 plateau가 중요하면 2018년 논문 방식의 온도 이동 Carreau–Yasuda를 사용한다.

$$a_T=\exp[-\alpha(T-T_0)],\quad \eta(\dot\gamma,T)=a_T\{\eta_\infty+(\eta_0-\eta_\infty)[1+(a_T\lambda_r|\dot\gamma|)^a]^{(n_{cy}-1)/a}\}.$$

η_0,η_∞ [Pa·s], λ_r [s], a,n_cy [무차원], α [K⁻¹]. α의 단위는 지수 무차원 조건으로 정한다. n_cy는 Carreau 모델의 형상 파라미터이며 다른 전단율에서 얻은 power-law n과 동일 취급하지 않는다. 출처: https://doi.org/10.3390/polym10080929 (식 1–2, Table 3).

### 2.5 권장 구현 L1: 전단박화 유체에 대한 결합 견인–압력 유동

중요: 선형 중첩은 일정 점도에서 성립한다. 전단박화 유체에 독립적인 drag flow와 pressure flow를 계산하여 빼는 것은 일반적으로 정확하지 않다. Kroesser–Middleman 비교 등을 정리한 리뷰는 큰 오차 가능성을 지적하며, 2018년 실험도 보정 없는 단순 모델보다 횡유동 및 플라이트 효과를 포함한 모델의 우수성을 보고한다. https://doi.org/10.3390/polym14050875 ; https://doi.org/10.3390/polym10080929 .

본 보고서의 제안은 1차원 평행판 운동량 보존에서 직접 적분하는 방법이다(독자 유도, 가정의 근거는 위 두 출처). 전단응력은

$$\tau(y)=\tau_0+gy,\qquad g=(p_h-p_i)/L_c.$$

power law의 역함수

$$s(\tau)=\operatorname{sgn}(\tau)(|\tau|/K(T_m))^{1/n}.$$

Carreau–Yasuda 사용 시 τ=η(|s|,T_m)s를 양/음 부호 포함하여 수치 역산한다. τ_0 [Pa]는 스크루 뿌리면의 미지 전단응력. 경계 조건은

$$\int_0^h s(\tau_0+gy)dy=U.$$

τ_0의 단조 근 찾기로 만족시키고, 속도 및 유량은

$$u(y)=\int_0^y s(\tau_0+g\xi)d\xi,\quad Q_s=m_f w\int_0^h(h-y)s(\tau_0+gy)dy.$$

마지막 식은 이중 적분 순서를 바꿔 유도했다. τ가 0을 통과할 경우 해당 점을 적분 구간 경계로 사용하고, g=0이면 별도 해 u=Uy/h를 사용한다. n=1에서 2.2절의 넓은 채널 식으로 수렴해야 한다. 이 모델은 횡방향 유동·측벽·곡률·누설을 해석하지 않으므로 실제 나선 채널에 대한 완전한 해가 아니다. F_d,F_p를 무비판적으로 곱하지 않는다. 형상 효과가 유의하면 L2로 승격한다.

다이 power law 해는 같은 응력 구성식에서 적분하여 얻는다(독자 유도; 원형 및 슬릿의 벽응력·전단율 관계 근거: https://doi.org/10.3390/polym17202782 ).

$$Q_{d,\mathrm{round}}=\frac{\pi n}{3n+1}R^{3+1/n}\left(\frac{G_d}{2K(T_d)}\right)^{1/n}.$$

$$Q_{d,\mathrm{slit}}=\frac{2Wn}{2n+1}\left(\frac{H}{2}\right)^{2+1/n}\left(\frac{G_d}{K(T_d)}\right)^{1/n}.$$

위 식은 G_d≥0의 경우. 반대 압력에는 부호를 별도로 붙인다. n=1을 대입하면 2.3절 Newtonian 해를 정확히 재현한다. Carreau–Yasuda는 원형에서 τ(r)=G_d r/2, 슬릿에서 τ(y)=G_d y (중앙면 y=0)로부터 점도 역함수 및 속도를 적분한다.

### 2.6 두 요소의 운전점 및 이산시간 결합

정상상태 질량 보존(독자 유도):

$$f(p_h)=\rho_s Q_s(N,p_h-p_i,T_m)-\rho_d Q_d(p_h-p_o,T_d)=0.$$

같은 밀도를 쓰면 Q_s=Q_d. 출력 G*=ρ_s Q_s=ρ_d Q_d, p_h*=근. 어댑터 등 별도 저항이 있다면 각 요소의 압력 손실 합과 동일 G를 사용한다. 양의 정상 토출량을 허용하는 범위에서 이분법 등으로 풀고, p_h를 장비 허용 압력과 검증 범위 안에 제한한다. 해가 없거나 입구 공급과 모순되면 경고 상태로 전환한다. 정상 운전점의 근거: https://doi.org/10.3390/polym14030587 (§2.2.3); https://doi.org/10.1007/s00170-023-11906-z ; https://doi.org/10.3390/polym10080929 .

검산용으로 η_s,η_d를 상수로 놓으면, b=B/η_s, c=C_d/η_d [m³/(Pa·s)]:

$$p_h^*=\frac{AN+bp_i+cp_o}{b+c},\quad Q^*=c(p_h^*-p_o).$$

p_i=p_o일 때 Q*=AN c/(b+c). 이는 형상과 재료를 입력하면 유량과 압력을 동시에 예측하는 가장 단순한 스크루–다이 결합식이며, 상류 계량부 입구압이 알려져야 한다. 단순 점도 대입으로 L1을 대체할 수 있는지 여부는 별도 검증한다.

실행 절차(설계 제안):

1. 틱 k에서 N,T,p_i,p_o, 소재·CAD·레시피의 버전을 읽는다.
2. 장비/물성/운전영역 게이트를 검사한다. 정상상태가 아니라면 steady_unverified 반환.
3. p_h에 대한 잔차 f를 수치적으로 풀고 G*,p_h* 및 전단율 범위를 계산한다.
4. Δt [s] 동안 출구 질량 Δm=G*Δt [kg]를 생산 버퍼로 보낸다. 공급 부족 시 단순 절삭 후 동일 압력을 유지하지 말고 starved 상태/별도 모델로 전환한다.
5. 냉각/인취 후 밀도 ρ_c, 선속 v_c [m/s]가 주어졌을 때 단위길이 질량 μ_l=G*/v_c [kg/m], 단면적 A_c=G*/(ρ_c v_c) [m²]를 연결한다. 튜브라면 외경 D_c에 대해 내경 d_c=sqrt(D_c²−4A_c/π). 음수 근호는 불일치 경고. 이 연속식의 실험 사용 근거: https://doi.org/10.1007/s00170-023-11906-z (식 4–6).
6. 계측 전력이 있는 경우 E_el,k=P_el,k Δt [J], SEC=ΣE_el/ΣΔm [J/kg 또는 kWh/kg]. 축 동력 P_shaft=2πNM_s [W], 다이 유동의 압력 일률 P_hyd=Q_d Δp_d [W]는 진단 변수로 분리한다. 전체 전력을 압력 일률로 추정할 장비 공통 효율: not found. 토크·전력 분리 설계 근거: https://doi.org/10.5281/zenodo.17672241 ; https://doi.org/10.3390/polym14050875 .
7. 저장/복원은 입력 스냅샷, 재료·모델 버전, 누적 질량·에너지, 정상상태 판정 및 유효영역 상태를 포함한다.

### 2.7 상위 모델 L2 및 대체 특성곡선 L3

실제 깊은 채널에서 전체 속도 벡터와 횡유동, 플라이트 누설, 열전달을 포함하는 네트워크 모델로 승격한다. 기본 보존식 ∇·v=0, ∇p=∇·τ, τ=2ηD_e, D_e=(∇v+∇vᵀ)/2, γ̇=sqrt(2D_e:D_e). 비등온 에너지 보존의 한 표현은 ρc_p v·∇T=∇·(k_th∇T)+τ:D_e (비압축, 정상, 적절한 열물성). v [m/s], p,τ [Pa], D_e [s⁻¹], c_p [J/(kg·K)], k_th [W/(m·K)], 각 항 W/m³. 세그먼트마다 유량과 온도/압력을 연결한다. 근거: https://doi.org/10.3390/polym14050875 ; https://doi.org/10.3390/polym10080929 ; https://doi.org/10.1002/pola.70118 .

L3은 같은 장비·재료·온도에서 얻은 G=f(N,p_h)를 직접 보간하는 방식이다. Rathner et al. (2022)는 기호 회귀를 이용하여 장비별 관계를 작성하였다(https://doi.org/10.3390/polym14030587, 식 2–3, Tables 5–7). 본 엔진에는 우선 단조성 제약을 둔 격자 보간을 권고한다. 기계 전체의 특성곡선은 계량부만의 Δp_s 모델과 경계가 다르다. 보간 영역 밖에서 수치가 나와도 검증되었다고 하지 않는다. 벽면 미끄럼이 발생하는 재료에는 해당 물성/미끄럼을 포함한 별도 모델 또는 실측 특성곡선을 적용한다. 근거: https://doi.org/10.1007/s00170-022-10009-5 .

## 3. (c) 공개 측정 계수와 운영 범위

### 3.1 직접 유변계로 측정한 power-law 계수

Raffael Rathner, Claudia Leimhofer, Wolfgang Roland, Alexander Hammer, Bernhard Löw-Baselli, Georg Steinbichler, Sabine Hild (2022), Polymers 14(3), 587. 원문 Table 2, §2.1 및 Figure 1: https://doi.org/10.3390/polym14030587 ; PDF https://www.mdpi.com/2073-4360/14/3/587/pdf?version=1644388931 .

| 재료 | K_0 [Pa·sⁿ] | n | T_0 [°C] | β [K⁻¹] | 용융밀도 [kg/m³], Table 1 |
|---|---:|---:|---:|---:|---:|
| PP polymer | 28,658 | 0.163 | 240 | 0.00522 | 745 |
| PP talc compound | 11,373 | 0.257 | 240 | 0.00936 | 1098 |

계수는 Thermo Haake Rheomex 슬릿 유변계에서 205°C/235°C 설정, 2 mm/0.5 mm 간격, 용융펌프 및 실제 유입 용융온도 센서, Weissenberg–Rabinowitsch 보정을 사용하여 얻었다. 240°C는 회귀의 기준온도이지 실험의 두 설정 중 하나가 아니다. Figure 1은 235°C 설정에서 실측 점도와 회귀 비교를 제시한다. 정확한 측정점 전단율 목록/개별 온도/계수 신뢰구간: not found. 위 수치는 두 재료의 예일 뿐이며 K의 단위 자체가 n에 따라 바뀌므로 K의 수치 범위를 범용 재료상수 범위처럼 사용하면 안 된다. 출처: 동일 논문 §2.1, Tables 1–2 및 Fig.1.

### 3.2 독립 유변계 측정 Carreau–Yasuda 계수

Marschik, Roland, Miethlinger (2018), Polymers 10(8), 929, Table 3: https://doi.org/10.3390/polym10080929 ; https://www.mdpi.com/2073-4360/10/8/929/pdf .

| 수지 | η_0 [Pa·s] | η_∞ [Pa·s] | λ_r [s] | n_cy | a | α [K⁻¹] | T_0 [K] |
|---|---:|---:|---:|---:|---:|---:|---:|
| HDPE | 320046 | 0 | 9.178 | 0.196 | 0.570 | 0.024 | 473.15 |
| LLDPE | 3898 | 0 | 0.003 | 0.000 | 0.385 | 0.009 | 473.15 |
| PP-H | 8234 | 0 | 0.129 | 0.217 | 0.468 | 0.025 | 473.15 |
| PP-R | 3252 | 0 | 0.063 | 0.263 | 0.595 | 0.017 | 473.15 |
| LDPE | 2474 | 0 | 0.006 | 0.004 | 0.248 | 0.020 | 473.15 |

Anton Paar MCR 302 plate–plate 유변계의 두 온도 측정에 맞춘 계수이며 Figure 1a에 200°C 점도 비교가 있다. 위 다섯 소재의 문헌값에서 η_0=2474–320046 Pa·s, λ_r=0.003–9.178 s, n_cy=0–0.263, a=0.248–0.595, α=0.009–0.025 K⁻¹로 읽힌다. 범위는 이 5종 데이터의 최소·최대이지 모든 열가소성 수지의 허용범위가 아니다. n_cy=0 및 η_∞=0은 표에 보고된 피팅값이며 무한 전단까지 물리적으로 유효하다고 주장하지 않는다. 고전단에서 역함수 포화/근 부재가 생길 수 있으므로 측정 범위 내로 제한한다. 같은 논문은 Göttfert Rheograph 25로 pvT를 측정하고 Table 3에 Tait 계수도 제공한다. 측정별 원시 전단율 및 물성 회귀 불확도: not found. 출처: 동일 논문 §2.1, Table 3.

### 3.3 형상과 유동 조건의 실제 연구 범위

| 실험 | 연구 조건 | 의미/제약 | 출처 |
|---|---|---|---|
| 2018 Marschik 등 | D=19 mm, 계량부 L_a=290.5 mm, h=1.4 mm, w=11.55/15.10/20.06 mm, 피치 15/19/25 mm, 간극 0.05 mm, h/w=0.12/0.09/0.07; 25–250 rpm 시험 | 거의 개방 배출, 모델 비교에서 200 rpm 초과 제외. 전 구간의 배압 스윕이 아님 | https://doi.org/10.3390/polym10080929 (Table 5, §2) |
| 2022 Rathner 등 | D=30 mm, 총 길이 606 mm, 압축비 2.32, 10–150 rpm, 25–300 bar; 매끈한 배럴 | 두 재료의 기계 특성곡선. 이 범위를 다른 기하·수지에 복제 불가 | https://doi.org/10.3390/polym14030587 (Tables 3–4) |
| 2026 Herzog 등 | D=45 mm, 41D 전체 길이, 교환형 12D 계량부, 50–150 rpm, 어댑터 압력 280 bar | 고속기계이나 150 rpm에서 불완전 용융 징후가 관찰됨. 고정 배압의 비교 데이터 | https://doi.org/10.1002/pola.70118 (§2.2–2.3) |

ISO 11443:2021의 공개 설명에 나타난 장비·측정 범위는 점도 10–10⁷ Pa·s, 압출 유변계 전단율 1–10⁶ s⁻¹이다. 이것은 압출기 운전 안전범위나 특정 power-law 회귀의 유효범위가 아니다. https://www.iso.org/standard/80003.html .

### 3.4 모델이 실패하는 조건 및 감시 기준

| 현상/조건 | 근거와 판단 | TAKT 조치(제안) |
|---|---|---|
| 측벽/깊은 채널 | 리뷰는 h/w<0.1에서 무한폭 근사를 설명. 2018 논문의 일반 스크루 예는 h/w 0.05–0.15이며 0.15 초과의 복잡한 스크루는 보정 필요. https://doi.org/10.3390/polym14050875 ; https://doi.org/10.3390/polym10080929 | L1 최초 사용은 h/w<0.1로 제한하되 이것만으로 정확성 보장하지 않음. h/D, 피치, 횡유동 및 누설 별도 검사 |
| 전단박화 | 선형 중첩 불성립; 2024년 Pricci & Percoco는 LDPE Cross-WLF 사례에서 기존 power-law 모델의 압력차 오차가 최대 62%에 이르렀다고 보고. 이는 특정 사례임. https://doi.org/10.1007/s00170-024-13346-9 (Table 8 및 논의) | 독립 점도 곡선과 L1 또는 L2. γ̇가 피팅 범위를 벗어나면 unsupported |
| 점성발열 | Nahme–Griffith 수 Na=αηγ̇²h²/k_th. 2018 연구에서 Na≈1은 발열/전도 효과가 비슷한 규모이고 HDPE는 높은 속도에서 비등온성이 커짐. https://doi.org/10.3390/polym10080929 (식 7, Fig.4) | Na가 작고 실제 T 편차의 영향이 허용오차 내일 때만 등온. Na≥1을 경고 기준으로 제안, 보편적 절대 경계 아님 |
| 관성 | power law Re=ρU^(2−n)h^n/K; 리뷰는 일반적인 압출 용융유동에서 Re≪1 가정 사용. https://doi.org/10.3390/polym14050875 (식 9) | Re가 작지 않으면 Stokes 기반 모델 미지원. 보편적 수치 전환 임계: not found |
| 미용융/미충전 | 2018 연구는 대부분 완전 용융 가정, 2026 연구는 150 rpm에서 불완전 용융 징후 보고. https://doi.org/10.3390/polym10080929 ; https://doi.org/10.1002/pola.70118 | 용융율/충전율 조건 불충족 시 고체 이송·용융 별도 모델 |
| 벽면 미끄럼 | Bovo, Sorgato, Lucchetta (2022), IJAMT 122, 2379–2390: PVC에서 고전 모델 RMSE 45 cm³/min, 미끄럼 보정 29 cm³/min(교차검증 문맥); 선형 속도 관계도 빗나감. https://doi.org/10.1007/s00170-022-10009-5 | 미끄럼 물성 또는 기계별 보정. 실측 비선형을 모두 미끄럼으로 단정하지 않음 |
| 고압 점도 변화 | Herzog 등은 대기 근처 물성과 비교해 150–300 bar에서 점도가 압력민감도에 따라 10–20% 높을 수 있다고 논의. 이는 해당 논문의 추정이며 일반 법칙 아님. https://doi.org/10.1002/pola.70118 | η(T,p,γ̇) 보정 또는 민감도 분석. 등급별 독립 압력 민감 계수: not found |
| 다이 입구 수축·탄성·팽윤 | 점도만으로 출구 팽윤이나 응력 이력을 보장할 수 없음. ISO 11443은 팽윤 관찰도 다룸. https://www.iso.org/standard/80003.html ; https://doi.org/10.3390/polym14050875 | 질량유량만 예측; 치수/품질은 별도 모형과 실측 검증 |
| 급격한 설정 변화/시동·정지 | 정상상태 가정과 다름. 2026 연구는 충분한 평형 시간을 두었음. https://doi.org/10.1002/pola.70118 | 과도응답 모형 별도. 보편적 평형 시간 상수 및 최대 속도 변화율: not found |

Na에서 η는 대표 전단율의 점도 [Pa·s], α [K⁻¹]는 점도의 온도 민감도, k_th [W/(m·K)]는 열전도율, 대표 γ̇≈πDN/h [s⁻¹]. Na와 Re는 무차원. 절대 속도 rpm만으로 물성·열·형상 게이트를 대체할 수 없다. 출처: 위 2018 및 2022 연구.

## 4. (d) 공개 압력–토출량 자료 및 불확도

### 4.1 1순위: 고정 속도별 배압 스윕 — Rathner et al. (2022)

원문: https://doi.org/10.3390/polym14030587 ; 공개 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC8838223/ ; PDF https://www.mdpi.com/2073-4360/14/3/587/pdf?version=1644388931 .

- §2.2.2, Table 4, Figure 4(a) PP 및 4(b) PP/탈크: 배압–질량 토출량 곡선. Fig.5는 실험 점과 회귀선을 함께 표시한다. 고정 rpm별로 배압이 증가할 때 토출량이 감소하는 실제 장비 데이터를 확인할 수 있다.
- 8개 속도(10,30,50,70,90,110,130,150 rpm) × 12개 배압(25–300 bar, 25 bar 간격의 등간격 설계) = 96 조건, 각 토출량은 3회 평균. 배압 2.5–30 MPa. Table 3: 배럴 세 구역 210/230/220°C, 어댑터·feedblock·다이 210°C. 독립 유변계 계수는 §3.1에 정리했다.
- Figure 4–5에서 실제 측정 점만 수치화하고, Table 5–6 기호 회귀 계수로 합성한 값은 measured 태그로 넣지 않는다.
- 각 점의 원시 반복값, 기계 압력 센서 모델·정확도, 저울 교정 불확도, 계량부 시작압 및 조건별 실제 용융온도 표: not found. PDF 이미지 조회에 실패했으므로 이번 조사에서 직접 수치화된 좌표도 not found. 그림의 축과 원문 실험 설계를 데이터 확보 위치로 제공한다.
- Table 7의 논문 회귀 MAE는 polymer 0.1049 kg/h, compound 0.1545 kg/h; 상대오차 2.303%, 2.475%로 보고. 회귀 적합 오차는 측정기 불확도가 아니며 별도의 속도/재료 held-out 성능으로 취급하지 않는다.

### 4.2 2순위: 압력·토출량·온도 수치 및 압력센서 범위 — Marschik et al. (2018)

원문 https://doi.org/10.3390/polym10080929 ; PDF https://www.mdpi.com/2073-4360/10/8/929/pdf . Table A1(본문 PDF 20쪽), Figs.11–13에 각각 실측 토출량/온도와 압력 프로파일이 대응한다. 아래는 원시 표에서 선택한 실제 수치이며 압력 그래프 값을 만들어 넣지 않았다.

| Screw | 재료 | rpm | G [kg/h] | 출구 용융온도 [°C] | Table A1/Figure |
|---|---|---:|---:|---:|---|
| 1 | HDPE | 25 | 0.53 | 191.4 | 4 / 13a |
| 1 | HDPE | 100 | 2.02 | 194.7 | 5 / 13a |
| 1 | HDPE | 200 | 4.11 | 198.0 | 6 / 13a |
| 3 | LLDPE | 25 | 0.86 | 235.6 | 22 / 13b |
| 3 | LLDPE | 100 | 3.55 | 237.5 | 23 / 13b |
| 3 | LLDPE | 200 | 7.32 | 240.3 | 24 / 13b |

네 압력 센서의 측정 범위 0–500 bar, 호퍼 기준 축위치 330.55, 387.55, 464.05, 616.05 mm(§2.2). 마지막은 스크루 끝이다. 센서 정확도/개별 저울 불확도: not found. 이 자료는 개방 배출 근처에서 측정한 다중 속도 데이터이고, 일정 속도마다 다중 배압을 독립적으로 바꾼 곡선은 아니다. 논문의 압력 프로파일 검증은 G와 출구 T를 입력으로 사용한 조건부 검증이므로 미지 토출량의 end-to-end 검증과 구분한다.

### 4.3 3순위: 계측 정확도가 보고된 산업 PVC 튜브 압출

Enrico Bovo, Marco Sorgato, Giovanni Lucchetta (2023), Digital twins for the rapid startup of manufacturing processes: a case study in PVC tube extrusion, International Journal of Advanced Manufacturing Technology 127, 5517–5529. https://doi.org/10.1007/s00170-023-11906-z ; https://link.springer.com/article/10.1007/s00170-023-11906-z .

§2.2–2.3: 지름 60 mm barrier screw, Gefran ME 온도–압력 센서가 breaker plate 전후에 설치됨; 0–2000 bar, 0–400°C 범위, full-scale output 기준 ±0.25% 정확도. 압력 FS 사양의 산술 환산은 ±5 bar=±0.5 MPa(개별 센서). 두 센서 차에 대한 보수적 최악 경계는 같은 FS 사양이 적용되고 오차 범위만 알고 있는 경우 ±10 bar=±1 MPa이며, 독립성/분포/상관을 확인하지 않고 95% 불확도로 부르지 않는다. 저자는 216회 실험, 정상상태 2분간 샘플 계량, 반복 측정에서 질량유량 평균 백분율 오차 <0.5%, 압력강하 <5%를 보고했다. 이는 반복성 지표로, 완전한 계측 불확도와 동일하지 않다.

Figure 8(a–c)는 세 PVC 등급, 다이 치수/속도별 압력–토출량 산점도이며 Table 2는 실험 설계 위치이다. 원시 CSV/XLSX: not found; 논문 Data availability는 저자 요청을 명시한다. 2022년 선행 논문은 4종 PVC의 Fig.6에 실제 압력–유량 산점도를 제공한다(https://doi.org/10.1007/s00170-022-10009-5). 이들 자료는 무미끄럼 기본식이 실패하는 사례로 가치가 높다. 특히 2023년 점도 추정은 생산 데이터에 피팅된 것이어서 독립 rheometer 측정으로 간주하지 않는다.

### 4.4 4순위: 다운로드 가능한 원시 Excel 및 관련 물성/기하 자료

Daniel Herzog, Wolfgang Roland (2025), Experimental process data from throughput tests on a high-speed single-screw extruder, Zenodo v2. https://doi.org/10.5281/zenodo.17672241 ; https://zenodo.org/records/17672241 .

공개 파일 목록에서 HDPE와 PP 각각 DW/ET/M1/M2 스크루의 8개 XLSX를 확인했다. 예: Process_data_PP_M2screw.xlsx 및 Process_data_HDPE_M1screw.xlsx. 기록 항목: rpm, 배럴 온도, 질량 토출량, 토크, 7개 축방향 압력, 스크루 끝 온도 분포. 직접 파일 다운로드 URL은 저장소 해당 파일 링크를 사용한다. XLSX의 정확한 시트명/행, 각 시점의 원시값과 단위는 이번 조사에서 not found(실제 파일 미열람).

연계 자료: HDPE-HE3493LS-H 물성 https://doi.org/10.5281/zenodo.17672065 ; PP-RD204CF 물성 https://doi.org/10.5281/zenodo.17672111 ; 스크루 연장부 치수 https://doi.org/10.5281/zenodo.17673742 . JKU 공식 자료 목록 https://research.jku.at/en/datasets/experimental-process-data-from-throughput-tests-on-a-high-speed-s/ . 관련 논문: Daniel Herzog, Wolfgang Roland, Christian Marschik, Gerald Berger-Weber (2026), Journal of Polymer Science, Application of Non-Isothermal Network Theory With Curved-Channel Element Characteristics to Predict Melt Conveying in High-Performance Single-Screw Extruders, https://doi.org/10.1002/pola.70118 .

논문 §2.3은 50→75→100→125→150 rpm, 초기 평형 최소 15분, 운전점 간 최소 10분, 어댑터 280 bar 유지, HDPE는 90초 수집(9초 표본), PP는 45초(3초 표본)를 명시한다. 압력 센서의 범위(Table 5)는 P2–P5 0–2000 bar, P6 0–1000 bar, P7 및 P1/A 0–700 bar. 일부 압력·온도·속도는 1초 표본, P6/P7은 30초 기록. 측정 기간의 평균/표준편차도 계산한다. 절대 교정 정확도, 저울 불확도 및 개별 센서 오차 공분산: not found. 이 데이터는 여러 속도이지만 단일 설정 배압의 테스트로, Rathner의 다중 배압 곡선을 대신하지 않는다. 물성·기하 자료의 DOI는 후속 논문과 JKU에서 확인했으나 해당 파일 셀을 직접 확인하지 않았다.

### 4.5 독립적인 정상 운전점 숫자 예: WPC

Krzysztof J. Wilczyński, Kamila Buziak, Andrzej Nastaj, Adrian Lewandowski, Krzysztof Wilczyński (2026), Rheology for Wood Plastic Composite Extrusion Part 2: Process Simulation and Experimental Verification, Polymers 18(6), 744. https://doi.org/10.3390/polym18060744 ; https://www.mdpi.com/2073-4360/18/6/744 . Tables 1–2의 실험열:

| rpm | 실측 질량 토출량 [kg/h] | 실측 다이 압력 [MPa] |
|---:|---:|---:|
| 30 | 9.4 | 5.4 |
| 50 | 13.0 | 5.8 |
| 70 | 17.6 | 6.3 |

45 mm 스크루, L/D=27, 공급/계량부 깊이 비 8/3, 폭 20 mm×전체 높이 2 mm×길이 80 mm flat die, 배럴 180/180/190/190°C, 다이 190°C 설정. 정상상태에서 15초마다 5개 샘플 계량 및 Dynisco 압력 센서를 사용했다(§5). 센서 정확도/저울 불확도와 계량부 실제 입구압 이력: not found. 관련 독립 유변계 연구: Wilczyński, Buziak, Lewandowski, Wilczyński (2025), Polymers 17(20), 2782, https://doi.org/10.3390/polym17202782 . WPC는 충전재 복합체이므로 L1에 대한 보편적 검증 자료가 아니라 모델 불일치 스트레스 사례로 사용한다.

### 4.6 자료의 활용 우선순위

| 자료 | 다중 속도 | 고정 속도별 배압 스윕 | 공개 실측 수치/그림 | 독립 물성 | 불확도 한계 |
|---|---|---|---|---|---|
| Rathner 2022 | 예 | 예 | Fig.4–5, raw 표 not found | 예 | 센서 정확도 not found |
| Marschik 2018 | 예 | 아니오 | Table A1 + Figs.11–13 | 예 | 0–500 bar 범위만 확인 |
| Bovo 2023 | 예 | 다이 변경으로 압력 변화 | Fig.8, 원시 표 not found | 생산데이터 피팅 | ±0.25% FS, 반복성 보고 |
| Herzog 2025/2026 | 예 | 아니오, 280 bar 유지 | Zenodo XLSX 목록 | 연계 독립 물성 파일 | 반복 산포, 센서 범위; 교정 정확도 not found |
| Wilczyński 2026 | 예 | 아니오 | Tables 1–2 | 관련 2025 실험 | 정확도 not found |

각 행 출처는 §4.1–4.5의 DOI 및 URL이다. 모든 요건을 만족하는 한 자료를 확인하지 못했다. 여러 서로 다른 실험의 센서 사양을 하나의 데이터셋에 붙여 불확도를 합성하지 않는다.

## 5. (e) held-out 검증 케이스 및 사전 판정 계약

중요: 문헌 수치를 본 조사에서 이미 읽었으므로 이를 완전한 blind 시험으로 부를 수 없다. 아래는 향후 별도 실행자가 검증 출력물을 숨기고 실행하는 분할·사전등록 계획이다. 이 조사에서 코드 구현/실측 데이터 피팅/실제 held-out 오차 계산은 하지 않았다. 따라서 독립 합격 판정: not found.

### 5.1 H1 — 공개 배압곡선의 속도 단위 보류

자료는 Rathner et al. https://doi.org/10.3390/polym14030587 (Fig.4–5, Tables 2–4). 목적은 L3 장비 특성곡선과 L1의 조건부 유량 관계 검증을 분리하는 것이다.

- 학습 속도: 10,30,50,90,110,130,150 rpm. 보류: **70 rpm 전체 12개 배압**. 별도로 150 rpm을 모두 보류하는 외삽 스트레스 시험은 다른 실행으로 정의(학습 분할이 달라짐).
- 입력 이력: 동일 PP 등급/30 mm 스크루/배럴 설정 210,230,220°C, 어댑터 210°C; 각 배압 25,50,…,300 bar에서 정상상태. 출구 압력 p_o는 실험 장치에 따라 측정하고, 계량부 입구압·실제 T_m이 없으면 L1의 완전한 독립 예측을 실행하지 않는다.
- 공개 자료에는 실제 각 운전점의 도달 시간과 배압 변화 순서가 명시적으로 확인되지 않으므로 not found. 위 순서는 재현시험을 위한 제안, 원래 이력으로 주장하지 않는다.
- 시험 입력은 장비 특성곡선에서는 N,p_h,T 설정이고, 출력은 토출량 G [kg/h]. 실제 G는 보류 파일에서 공개 후 비교한다. 동일 속도 데이터 일부를 학습에 섞지 않는다. 기존 논문 전체 데이터 피팅 회귀계수를 그대로 사용하지 않는다.
- 그림 수치화가 필요하면, 사전에 축 변환 및 점 중심 읽기 절차를 고정하고 2인 독립 판독으로 디지타이징 불확도를 기록한다. 원시 데이터 확보 시 이를 우선한다.

### 5.2 H2 — 독립 물성 및 압력 기반 계량부 모델

자료: Marschik et al. 2018, https://doi.org/10.3390/polym10080929 . 보류 조건은 Screw 3, LLDPE, 100 rpm, Table A1의 23번 및 Fig.13b(중복 조건 21번도 모두 보류). 스크루 형상 Table 5와 점도 Table 3의 독립값을 고정한다. 25 rpm, 200 rpm은 비교 조건이며 이들에서 물성 계수를 다시 맞추지 않는다. 실제 기계는 개방 배출 근처 조건이다.

검증을 두 가지로 나눈다.

| 모드 | 입력 | 보류 출력 | 오차 단위 | 한계 |
|---|---|---|---|---|
| H2a 조건부 압력 | N, 실측 G, 출구 T, 끝 압력, 기하·물성 | 계량부 센서별 압력 또는 압력차 | MPa | 토출량 예측 검증 아님 |
| H2b 조건부 유량 | N, 입구·끝 압력, T, 기하·물성 | G | kg/h | 다이 압력이 입력이므로 자유 운전점 검증 아님 |
| H2c 자유 운전점 | N, 입구 p_i, 출구 p_o, T_s,T_d, 독립 die/adapter 저항 | G와 p_h 동시 | kg/h, MPa | 해당 다이 및 입구 경계의 완전한 독립 자료 not found; 별도 실험 필요 |

### 5.3 H3 — 공개 XLSX 기반 독립 재현과 신규 end-to-end 실험

2025 Zenodo https://doi.org/10.5281/zenodo.17672241 와 2026 논문 https://doi.org/10.1002/pola.70118 의 PP-M2 파일을 별도 다운로드한 검증 담당자가 사용한다. 100 rpm 운전점 및 원시 토출량/압력 기록을 보류한다. 다른 속도 또는 소재의 데이터는 보류 조건을 훼손하지 않도록 별도 보관한다. 원 논문 입력 이력은 50,75,100,125,150 rpm 순서, 첫 점 ≥900 s 및 다음 점마다 ≥600 s 평형, PP 수집 45 s/3 s 표본, 어댑터 280 bar. 해당 프로토콜을 시뮬레이터에서 그대로 기록하며 평형 후 45초 평균만 비교한다. 실제 p_i를 계량부 입구 센서가 정확히 대표하는지는 CAD/센서 좌표 검토 후 정한다. XLSX 내용 및 보류 구간 실제 시각 not found. 해당 고정 압력 실험에서는 p_h가 입력이므로 G만 보류 출력으로 삼거나 반대로 조건부 압력 검증한다.

**신규 완전한 운전점 검증(제안)**: 단축 스크루 + 교체 가능한 원형 또는 넓은 슬릿 다이, 동일 수지 로트, 독립 rheometer/pvT, 계량부 입구압·용융온도 실측, 다이 입구/출구 압력센서, 토출질량 저울. 먼저 별도 레시피에서 안정화 시간·노이즈·장비 허용 압력 확인. 이후 서로 다른 2개 die 저항 및 최소 3개 속도를 교차, 한 다이 전체 또는 한 속도 전체를 사전 보류한다. 각 점에서 설정을 고정하고 정상구간을 지정한 다음 G,p_h를 동시에 숨긴 채 예측을 생성한다. 실험 계획의 2×3 조건은 본 보고서 제안이며 출판된 표준 요구가 아니다. 설계 근거: Rathner의 배압 스윕 https://doi.org/10.3390/polym14030587 ; Bovo의 다이 변경 실험 https://doi.org/10.1007/s00170-023-11906-z ; ASME 검증점 원칙 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

### 5.4 오차 및 불확도

M개 보류 운전점에 대하여 y는 같은 단위의 측정량(G kg/h 또는 p MPa), 예측 ŷ, 잔차 e_i=ŷ_i−y_i.

$$\mathrm{Bias}=\frac1M\sum_i e_i,\quad \mathrm{MAE}=\frac1M\sum_i |e_i|,\quad \mathrm{RMSE}=\sqrt{\frac1M\sum_i e_i^2},\quad \mathrm{MaxAE}=\max_i|e_i|.$$

$$\mathrm{MAPE}=100\,\frac1{M_+}\sum_{i:y_i>y_{\min}}\frac{|e_i|}{|y_i|}.$$

M_+는 사전에 고정한 분모 하한 y_min보다 큰 측정값의 개수; 제외점은 별도 표기한다. 영유량 부근은 절대오차 사용. 압력 오차와 유량 오차는 하나의 단위 없는 점수로 숨기지 않는다. 유량 예측 지표의 사례: Bovo et al. 2023, https://doi.org/10.1007/s00170-023-11906-z (식 8). 위 지표의 부호·제외점 규칙은 본 보고서 정의이다.

계측 불확도는 NIST TN 1297에 따라 반복 자료와 사양/교정 자료를 분리한다. 입력 x의 표준불확도 u(x), 모델/측정함수 y=f(x), 민감도 J_i=∂f/∂x_i라 두면

$$u_c^2(y)=\sum_i J_i^2u^2(x_i)+2\sum_{i<j}J_iJ_j\,\mathrm{cov}(x_i,x_j).$$

U=k_cov u_c는 확대불확도이며 k_cov와 분포 가정을 명기한다. 질량차/시간, 센서 압력차, 온도·기하·점도 계수의 불확도, 수치해의 허용오차를 각각 전파한다. 공분산이 없다는 이유만으로 독립을 선언하지 않는다. 출처: NIST TN1297 (1994), https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-4-type-b-evaluation-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .

### 5.5 결과를 보기 전에 허용오차를 정하는 방법

허용오차를 논문의 사후 회귀오차와 동일하게 정하지 않는다. ASME V&V20은 특정 검증 변수/검증점에서 측정 및 해의 불확도를 고려하는 원칙을 제공한다. 보편적인 합격 허용오차는 not found. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

본 보고서의 판정 계약 제안:

1. 용도에서 허용 질량 오차를 도출한다. 예: 한 시뮬레이션 구간 Δt_plan 동안 허용되는 생산량 오차 Δm_allow [kg]라면 T_G=3600Δm_allow/Δt_plan [kg/h], Δt_plan은 초. 또는 단위 길이 제품 중량의 허용오차 T_μ [kg/m]와 선속 v_c [m/s]가 고정이면 T_G=3600 v_c T_μ. 제품 규격 기반 민감도 분석의 사례: https://doi.org/10.1007/s00170-022-10009-5 (§5.2).
2. 압력 허용오차 T_p [MPa]는 압력 상한에 남겨야 하는 설계 여유, 제품 치수 및 공정 안정성 요구로부터 별도 결정한다. 압력 센서 불확도보다 훨씬 작은 요구이면 검증 장치를 먼저 개선한다.
3. 보류값 열람 전에 tolerance.yaml 등에 고정: 데이터 DOI/버전·해시, 입력 목록, 숨긴 출력, 학습/시험 그룹, G와 p의 RMSE/최대오차/편향 기준, y_min, 측정 불확도, 시간 구간, 모델 코드 해시 및 수치 수렴 조건. 프로젝트 고유 수치 T_G,T_p는 사용자 요구가 없으므로 not found, 임의 채택하지 않았다.
4. 보수적 판정 예: 각 점에 대해 |e|+U_val≤T_y이면 통과; |e|−U_val>T_y이면 실패; 그 사이 또는 불확도 미확인인 경우 미결. U_val은 측정·입력·수치 불확도를 합성한 값으로 단위를 y와 맞춘다. 이것은 본 프로젝트 제안이지 ASME 규격이 지정하는 유일한 합격식이 아니다. 평균/최대오차 조건도 동시에 판정한다.
5. 진단 예: 순전히 가정한 계획 허용 생산량 오차 0.10 kg/60 s라면 T_G=6 kg/h. 이 예는 계산식을 보여주기 위한 임의 값이며 문헌 측정값, 실제 장비 허용오차, 프로젝트 승인값이 아니다.
6. 모델 구현 검증과 실험 검증을 분리한다. n=1에서 L0 일치, Δp_s=0에서 drag flow, N=0에서 압력 구동 방향, 다이 저항 증가 시 Q 감소(해당 정상 모델 가정), 틱 분할 질량 보존, 동일 입력 replay 동일 결과, 압력/유량 단위 변환, 허용 영역 밖 경고를 먼저 자동 시험한다. 이후 실제 보류 데이터 평가를 실행한다. 수치해 수렴/재현성은 물리적 정확성의 충분조건이 아니다.

## 6. 구현 권고와 남은 증거

제안 모델 ID: extrusion.single_screw.steady.v1. 사용 상태는 equation_verified / calibration_only / conditional_validation / end_to_end_validated / out_of_domain / missing_evidence로 나눈다. 이번 보고서의 상태는 **후보 모델 선정 및 공개 근거 확인, 독립 end-to-end validation 미수행**이다. 장비별 필수 데이터(계량부 입구압, 각 다이 형상, 독립 점도와 실제 온도, 측정 불확도), 검증 코드와 사용자 지정 판정 계약을 확보하기 전에는 정확도 인증 표시를 하지 않는다.

가장 중요한 남은 공백은 다음과 같다. Rathner 실험의 반복 원시값과 기기 불확도 not found; Bovo 원시 데이터 공개 파일 not found; Herzog Excel 파일의 실제 셀·측정 불확도 재확인 필요; 전체 스크루의 A/B 또는 미끄럼 계수의 보편 범위 not found; 설정 변화에 대한 정상상태 진입 시간의 보편 값 not found; 실제 TAKT 압출 공정의 형상·재료 및 허용오차 not found. 일부 논문 그림의 screenshot 요청이 실패해 숫자 추출을 하지 않았다. 다중 배압곡선, 공개 원시 시계열, 독립 물성 및 산업 PVC의 계측 사양은 서로 다른 데이터이므로 한 장비에 합쳐 사용해서는 안 된다.

## 7. 권고–출처 URL 대응표

| ID | 권고 | 근거 성격 | 출처 URL |
|---|---|---|---|
| R01 | 완전 용융 계량부와 다이, 상류 압력, 어댑터 경계 분리 | 이론·실험 | https://doi.org/10.3390/polym14050875 ; https://doi.org/10.3390/polym10080929 ; https://doi.org/10.1007/s00170-023-11906-z |
| R02 | rpm 및 실제 용융온도, 압력 센서 위치, 토출 질량 동시 계측 | 실험 | https://doi.org/10.3390/polym10080929 ; https://doi.org/10.1002/pola.70118 ; https://doi.org/10.1007/s00170-023-11906-z |
| R03 | 독립 유변계의 온도별 점도곡선 및 Rabinowitsch 보정 | 표준 범위·실험 | https://www.iso.org/standard/80003.html ; https://store.astm.org/standards/d3835 ; https://doi.org/10.3390/polym17202782 ; https://doi.org/10.3390/polym14030587 |
| R04 | 용융 밀도를 별도 pvT로 측정 | 표준 범위·실험 | https://www.iso.org/standard/85976.html ; https://doi.org/10.3390/polym10080929 |
| R05 | 뉴턴 유동 L0를 해석 검산 기준으로 구현 | 고전 및 공개 리뷰 | https://doi.org/10.1021/ie50521a032 ; https://doi.org/10.3390/polym14050875 ; https://doi.org/10.3390/polym10080929 |
| R06 | 전단박화 결합 흐름 L1, power-law/Carreau–Yasuda 전환 | 리뷰 및 독립 계수 | https://doi.org/10.3390/polym14050875 ; https://doi.org/10.3390/polym10080929 ; https://doi.org/10.3390/polym14030587 ; https://doi.org/10.1007/s00170-024-13346-9 |
| R07 | 다이 압력 손실과 스크루 유량을 정상 질량 보존으로 결합 | 이론·실험 사례 | https://doi.org/10.3390/polym17202782 ; https://doi.org/10.1007/s00170-023-11906-z ; https://doi.org/10.3390/polym14030587 |
| R08 | 깊은 채널·열·누설은 L2 네트워크로 승격 | 실험 연구 | https://doi.org/10.3390/polym10080929 ; https://doi.org/10.1002/pola.70118 |
| R09 | 벽 미끄럼 및 복합체는 별도 보정, 외삽 금지 | PVC 및 WPC 실험 | https://doi.org/10.1007/s00170-022-10009-5 ; https://doi.org/10.3390/polym18060744 |
| R10 | 다중 rpm·배압 검증은 Rathner Fig.4–5 | 실측 곡선, 원시 반복/불확도 not found | https://doi.org/10.3390/polym14030587 ; https://www.mdpi.com/2073-4360/14/3/587/pdf?version=1644388931 |
| R11 | 원시 수치 및 형상/물성 파일은 Herzog 공개 데이터 | 공개 파일 목록, 셀 미검증 | https://doi.org/10.5281/zenodo.17672241 ; https://doi.org/10.5281/zenodo.17672065 ; https://doi.org/10.5281/zenodo.17672111 ; https://doi.org/10.5281/zenodo.17673742 ; https://doi.org/10.1002/pola.70118 |
| R12 | 조건부 압력/유량 검증과 자유 운전점 검증을 구별 | 실험 방법론 | https://doi.org/10.3390/polym10080929 ; https://doi.org/10.1002/pola.70118 |
| R13 | PVC 사례에서 계측 정확도와 반복성의 차이를 기록 | 산업 계측 | https://doi.org/10.1007/s00170-023-11906-z ; https://doi.org/10.1007/s00170-022-10009-5 |
| R14 | 오차 단위와 허용오차를 사전 고정하고 불확도를 전파 | 표준 원칙 및 본 보고서 제안 | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty ; https://doi.org/10.1007/s00170-022-10009-5 |
| R15 | 이산 시간 질량 및 전력 장부, 제품 단위길이 질량 연결 | 연속식 및 계측 기반 구현 제안 | https://doi.org/10.1007/s00170-023-11906-z ; https://doi.org/10.5281/zenodo.17672241 |
