---
id: M123-webgpt-adjacent
question_id: M123
domain: manufacturing-processes
source: webgpt-adjacent
title: 스크루 압출의 토출량과 다이 압력
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SCREW_EXTRUSION 행의 공정 모델·실측 연결 한계
---
# M123 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M123 — 스크루–다이 운전점: 적층제조·제약·전지 코팅·유체망·제어·통계에서 전용할 모델과 검증 방법

조사일: 2026-11-29. 대상: TAKT의 이산시간 공장 시뮬레이터 및 공통 물리 엔진. 이 문서는 일반론의 재작성 대신 인접 산업과 2021–2026년의 연구에서 추가로 얻을 수 있는 설계 선택과 검증 자료를 다룬다.

## 0. 결론과 선행 보고서와의 차이

**권고: 기존 M123의 정상상태 스크루–다이 유량/압력 결합 모델을 유지하되, 그것을 회전 이송원과 저항 요소가 결합된 2포트 특성곡선 모델로 일반화한다. 여기에 독립적인 공급 방식, 정상상태 진입 여부, 체류량/물질 이력, 계측 교정 및 제품 품질 모듈을 연결한다.**

이웃 분야가 주는 가장 중요한 교훈은 동일한 정상 유동식 자체보다 다음의 구분이다.

- 유체망/HVAC: 압력–유량 특성곡선의 교점을 구하는 장치와 유량을 외부에서 지정하는 이상적 제어원을 구분한다.
- 제약 이축 압출: 회전수와 유량을 독립적으로 조절할 수 있는 공급 제한 공정을 별도 모드로 정의하고, 요소별 무차원 압력·전력 특성을 독립 실험으로 보정한다.
- 펠릿 적층제조: 다이 출구가 자유 배출인지, 적층 중인 제품이 추가 저항을 만드는지 구분한다. 정상 평균과 맥동/과도응답은 다른 관측량이다.
- 배터리 전극·슬러리 코팅: 동일한 유량에서 정상 토출은 가능해도 균일한 막은 형성되지 않을 수 있다. 항복, 탄성, 접촉선, 막 두께 등의 적용영역 게이트가 필요하다.
- 통계·기계학습·의료기기 모델 검증: 보류 그룹, 입력·출력 구분, 교정 버전, 용도에 따른 사전 허용오차를 고정한다. 시뮬레이션을 모사하는 ML의 성공과 실물 검증은 다른 증거다.

근거: LBNL Modelica Buildings 문서 https://simulationresearch.lbl.gov/modelica/releases/v11.1.2/help/Buildings_Fluid_Movers_UsersGuide.html ; Düphans et al. (2024) https://doi.org/10.1080/10837450.2024.2378323 ; Pricci et al. (2023) https://doi.org/10.1016/j.cirpj.2022.11.020 ; Spiegel et al. (2024) https://doi.org/10.1007/s11998-023-00877-1 ; Kapoor & Narayanan (2023) https://doi.org/10.1016/j.patter.2023.100804 ; FDA (2023) https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions .

### 0.1 기존 보고서 확인 및 조사 한계

GitHub master의 research-loop/results/M123/webgpt.md를 읽었다(읽은 blob SHA f98108481f69827b638b5739e6b7bc7e88cdcd4d, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M123/webgpt.md). 기존 보고서의 L0 뉴턴 검산, L1 전단박화 1차원 적분, L2 네트워크, L3 장비 특성곡선 및 Rathner의 다중 배압 스윕과 Herzog 데이터는 재조사하지 않았다. 이 문서에서 해당 출처는 기준 모델을 가리킬 때에만 인용하고, 새로운 이웃 분야 자료를 중심으로 비교한다.

검색 범위: pellet additive manufacturing, pressure-flow screw extruder, pharmaceutical hot melt extrusion, Pawlowski screw characteristic, continuous manufacturing RTD, battery slot-die coating, pressure feedback, modelica movers, ML screw design, model credibility, data leakage. 2021–2026년 자료를 우선했다. 출판사·PubMed/PMC·기관 저장소·FDA·LBNL 문서를 검색하고 열람했다. 일부 출판사 본문 열기에는 403/429, PMC에는 reCAPTCHA, 일부 신규 논문에는 cache miss가 발생했다. 이런 경우 출판사의 검색 색인에 노출된 본문/표/초록 수준으로 제한했다. Düphans 논문의 공개 PDF 텍스트와 Table 3은 확인했지만 해당 PDF p.679의 페이지 이미지 요청은 cache miss로 실패했다. 도표 좌표를 직접 추출하지 않았고, 공개 데이터 파일 셀·실물 실험·코드 실행을 통한 합격 판정도 수행하지 않았다.

표지의 2021–2026은 검색 범위이지 전수 문헌 검토 또는 최신 연구 완전성 보장이 아니다. 특정 TAKT 압출기 치수, 재료, 공급 방식, 품질 허용오차 및 계측 교정 성적서는 제공되지 않았으므로 not found. 실제 장비에 수치를 그대로 채택하지 않는다.

### 0.2 근거 표기

| 구분 | 의미 |
|---|---|
| 확립 | 적시한 가정 내 물리적 보존식·수학적 결과 |
| 일반적 관행/조건부 | 공개 방법론 또는 특정 실험에서 확인된 방법; 적용영역을 필요로 함 |
| 논쟁/제약 | 근사가 달라지거나 다른 공정으로의 전이가 검증되지 않은 항목 |
| 제안 | 본 보고서가 TAKT에 맞게 새로 구성한 모델·시험·판정 계약 |
| not found | 조사 중 실제 확인하지 못한 자료. 존재하지 않는다는 뜻이 아님 |

## 1. (a) 공정 경계: 유체망과 연속 제조의 관점

### 1.1 회전 이송원과 공급 제한 장치를 구분

HVAC의 펌프/팬 모델은 속도에 따른 압력–유량 곡선 모델과 압력 또는 질량유량을 직접 지정하는 모델을 구분한다. 후자는 이상적인 제어를 가정하므로 실제 용량을 나타내는 모델이 아니며, 전력 추정에는 별도의 성능곡선이 필요하다. ASHRAE Handbook, 2024 HVAC Systems and Equipment, Ch.44, Fig.19의 운전점 및 LBNL Modelica Buildings v11.1.2의 Movers 사용자 가이드: https://handbook.ashrae.org/handbooks/S24/SI/s24_ch44/S24_Ch44_si.aspx ; https://simulationresearch.lbl.gov/modelica/releases/v11.1.2/help/Buildings_Fluid_Movers_UsersGuide.html .

제약 HME에서는 공급량과 회전수를 별도로 조절해 배럴 충전 및 온도·체류 조건을 바꾸는 실험이 가능하다. Gottschalk, Özbay, Feuerbach, Thommes (2022), Pharmaceutics 14(9), 1757, https://doi.org/10.3390/pharmaceutics14091757 ; Winck, Gottschalk, Thommes (2023), Pharmaceutics 15(5), 1417, https://doi.org/10.3390/pharmaceutics15051417 .

[제안] TAKT에서 세 가지 경계 조건을 선언한다. 하나의 블록에 회전수, 유량, 헤드압을 모두 독립적으로 강제하면 과구속이 된다.

| 모드 | 독립 입력 | 모델이 구할 출력 | 적용 제한 및 근거 |
|---|---|---|---|
| speed_driven_full | 실제 회전수, 재료/온도, 입구·출구압, 다이 형상 | 정상 질량유량과 헤드압 | 완전 충전 용융 계량부. 기존 M123 https://doi.org/10.3390/polym14050875 |
| feed_driven | 외부 실측 공급 질량유량, 회전수, 다이/온도 | 압력·충전 가능 여부; 정상 질량유량은 공급에서 결정 | 공급량이 장치 용량 이내일 때, 제약 사례 https://doi.org/10.3390/pharmaceutics14091757 |
| pressure_controlled | 압력 목표, 제어기, 회전수/토크 한계 및 다이/온도 | 실제 회전수·유량·과도 여부 | 센서 입력·제어 동작이 있어야 함. Ma et al. (2026) https://doi.org/10.3390/ma19071453 |

특히 feed_driven에서 공급 설정치가 12 kg/h라고 해서 실제 토출을 독립적으로 12 kg/h 예측했다고 보고하지 않는다. 질량보존은 회복된 정상상태, 누출과 잔류 축적이 무시될 때 성립한다. 유량 제한, 모터 포화, 충전 상태를 별도 확인한다.

### 1.2 이웃 분야에서 추가해야 하는 계측 계약

[제안] 기존 보고서의 회전수/용융온도/유변계/기하 계측에 아래 항목을 더한다. 출처는 방법의 근거이고 필드 구성은 본 보고서의 설계 제안이다.

| 관측·입력 | 단위 | 추가 기록 | 출처 |
|---|---|---|---|
| 축 회전수 N, N_command | rev/s, 원시 rpm | 엔코더 실제값과 목표값; 제어 포화 및 각속도 기록 | https://doi.org/10.1080/10837450.2024.2378323 ; https://doi.org/10.3390/jmmp10110461 |
| 공급 질량유량 G_in과 배출 G_out | kg/s | 공급기가 조절하는 양인지 자연 이송 결과인지 명시; 저울/공급기 교정 및 수집구간 | https://doi.org/10.3390/pharmaceutics14091757 ; https://doi.org/10.3390/ma19071453 |
| 용융온도 T_m, 배럴 T_set, 기판온도 T_sub | K | 센서 위치, 설정/실측, 열평형 여부; 배출 후의 기판 온도를 용융온도로 오인 금지 | https://doi.org/10.1007/s11665-023-08238-0 ; https://doi.org/10.3390/pharmaceutics15051417 |
| p_i, p_h, p_o | Pa | 계량부 전후/다이 입구 및 출구 기준압, 영점 오프셋, 교정 이력, 공통 시계 | https://doi.org/10.1080/10837450.2024.2378323 ; https://doi.org/10.3390/pharmaceutics17121523 |
| D, h, w, L, pitch, clearance, die radius/gap | m | CAD 버전과 실제 가공·마모 치수, 교체 다이 ID, 센서 단면 위치, 적층 간격 | https://doi.org/10.1080/10837450.2024.2378323 ; https://doi.org/10.1016/j.cirpj.2022.11.020 |
| η(γ̇,T), ρ(T,p), τ_y, λ | Pa·s, kg/m³, Pa, s | 독립 유변계의 온도별 전단율, 측정 장치, 필요시 항복·탄성·회복 시험; 용융/고체 밀도 구분 | https://doi.org/10.3390/pharmaceutics15051417 ; https://doi.org/10.1002/ente.202200545 ; https://doi.org/10.1039/D4YA00380B |
| M_s, P_el | N·m, W | 축 토크 영점 및 모터 손실, 히터 전력, 전력 측정 구간 | https://doi.org/10.1080/10837450.2024.2378323 |
| A_strand, v_line, W_coat, h_wet | m², m/s, m, m | 형상 변화의 독립 관측, 레이저/카메라/인취 속도와 압력 시간 정렬 | https://doi.org/10.3390/jmmp10110461 ; https://doi.org/10.1007/s11998-023-00877-1 |

압력 보정의 특별한 근거: Gottschalk et al.의 2025년 정정 논문(Pharmaceutics 17(12), 1523, https://doi.org/10.3390/pharmaceutics17121523 )은 원래 Appendix Table A1의 세 물질 중 두 물질에 압력센서 오프셋이 포함되어 독자가 본문 결과를 재현할 수 없었다고 명시했다. 정정된 표는 0.58 MPa를 빼야 하는 행을 표시한다. 원 보고서와 수치 테이블을 따로 내려받아 조합할 때 버전 및 영점 이력을 데이터의 일부로 다뤄야 한다.

## 2. (b) 지배방정식 — 공통 엔진에서 재사용 가능한 구조

### 2.1 유체망에서 가져올 운전점 풀이 (확립: 보존식, 제안: 인터페이스)

기존 M123의 식을 압력–유량 함수라는 공통 표현으로 다시 쓰면 다음과 같다. 넓은 채널, 뉴턴 점도 일정, 정상, 완전 충전, 무미끄럼, 누설 없음에서 Couette–Poiseuille 기준식:

$$Q_s=AN-\frac{B}{\eta_s}(p_h-p_i),\qquad Q_d=\frac{C}{\eta_d}(p_h-p_o).$$

여기서 Q_s,Q_d는 체적유량 [m³/s]; N은 실제 속도 [rev/s]; A는 견인 용량 [m³/rev]; B,C는 기하 계수 [m³]; η_s,η_d는 해당 구역 점도 [Pa·s]; p_i,p_h,p_o는 입구, 헤드, 출구 압력 [Pa]. 기존 일반 보고서 및 물리식 참조: https://doi.org/10.3390/polym14050875 .

동일 밀도의 특수 조건에서 Q_s=Q_d=Q, 저항 R_s=η_s/B, R_d=η_d/C [Pa·s/m³]를 도입하면 다음을 직접 유도할 수 있다.

$$\Delta p_s=R_s(AN-Q),\quad \Delta p_d=R_d Q,$$
$$Q=\frac{R_s AN+p_i-p_o}{R_s+R_d},\quad p_h=p_o+R_d Q.$$

일반적인 경우는 다음 스칼라 방정식을 푼다.

$$F(G;N,T,\theta)=\Delta p_s(G;N,T_s,\theta_s)-\sum_j \Delta p_j(G;T_j,\theta_j)-(p_o-p_i)=0.$$

G [kg/s]는 공통 질량유량, 각 요소에서 Q_j=G/ρ_j, θ_j는 기하와 모델 계수. 합은 다이·어댑터·필터·외부 저항의 압력 손실 [Pa]이다. θ는 각도라는 뜻이 아니라 이 절에서 파라미터 벡터이다. G에 대해 F가 연속이고 엄격 감소하며 허용 범위 내 양끝 부호가 다르면 유일한 근이 존재한다(수학적 충분조건). 부호가 같거나 허용 압력 내 근을 찾지 못하면 정상 운전 불가/미확인으로 반환한다. 영으로 잘라서 수지와 압력을 잃어버리지 않는다.

이는 ASHRAE의 펌프–시스템 곡선 교점과 같은 구조이나, 원심 펌프의 상사법칙 Q∝N, 압력∝N², 축동력∝N³을 용융수지 스크루에 그대로 옮겨서는 안 된다. 위 뉴턴 압력식에서는 차단 압력이 η_s N에 비례하며, 전단박화 및 온도 변화에서는 그 단순 비례도 달라질 수 있다(위 식에서 도출). 근거: https://handbook.ashrae.org/handbooks/S24/SI/s24_ch44/S24_Ch44_si.aspx ; https://simulationresearch.lbl.gov/modelica/releases/v11.1.2/help/Buildings_Fluid_Movers_UsersGuide.html ; https://doi.org/10.1080/10837450.2024.2378323 .

### 2.2 제약의 무차원 요소 특성: 압력과 전력을 함께 적합

Düphans, Kimmel, Messing, Schaldach, Thommes (2024), Pharmaceutical Development and Technology 29(7), 675–683, https://doi.org/10.1080/10837450.2024.2378323 . Pawlowski 유사법칙을 이축 이송 요소 실험에 적용했다. 논문 식 (1)–(5)의 표기를 N으로 통일하면:

$$Q^*=\frac{Q}{ND^3},\qquad \Delta p^*=\frac{\Delta p D}{N\eta L},\qquad P^*=\frac{P}{N^2\eta D L^2}.$$
$$\frac{Q^*}{A_1}+\frac{\Delta p^*}{A_2}=1,\qquad \frac{Q^*}{B_1}+\frac{P^*}{B_2}=1.$$

D [m] 스크루 지름, L [m] 요소 길이, N [1/s], η [Pa·s], Q [m³/s], Δp [Pa], P [W]. 별표량과 A_1,A_2,B_1,B_2는 무차원. A_1은 무압력구배 유량 절편, A_2는 무유량 압력 절편. 이 식에서 P는 논문의 요소 동력 부호 규약을 따르며 전기 입력전력과 동일시하지 않는다. 식의 적용 가정은 층류/등온/뉴턴/완전충전/단상이다.

[제안] 우리 엔진의 압력 특성은 A_1,A_2 또는 (N,Q,T) 격자 형태로 저장하고 유량 및 압력의 동시 예측에 사용한다. A_1,A_2를 따로 극한 조건에서 실측했다고 표시하지 않는다. 절편은 실측 범위 내 회귀로 얻은 추정치일 수 있다. N=0에서 무차원 변수를 계산하지 말고 차원식으로 전환한다. 양의 이송 곡선의 가정에서 직접 유도:

$$Q=A_1D^3N-\frac{A_1 D^4}{A_2 L\eta}\Delta p.$$

즉 기존 M123의 A=A_1D³, B=A_1D⁴/(A_2 L)로 매핑된다(동일 좌표·길이 정의에서). 이축 계수 숫자는 단축에 재사용할 수 없지만 계수의 의미와 식별 실험은 재사용할 수 있다.

### 2.3 전단박화와 항복: 배터리/DIW에서 가져올 구성식 분기

[확립, 제한 가정] 일반화 뉴턴 용융체의 power-law는 다음과 같다.

$$\tau=K(T)|\dot\gamma|^{n-1}\dot\gamma,\quad \eta=K(T)|\dot\gamma|^{n-1},$$

τ [Pa], γ̇ [s⁻¹], K [Pa·s^n], n 무차원. 단축 스크루 내 견인과 배압의 동시 작용은 기존 M123 L1의 응력 적분을 사용한다. 원형 다이의 완전 발달 압력 유동에서 적분한 결과:

$$Q_d=\frac{\pi n}{3n+1}R^{3+1/n}\left(\frac{\Delta p_d}{2K L_d}\right)^{1/n},$$

R,L_d [m], Δp_d [Pa]. 양의 압력강하에 대한 식이며, 역방향에는 부호를 일관 적용한다. n=1이면 Hagen–Poiseuille 식. 근거: https://doi.org/10.3390/polym14050875 ; Ma et al. 2026의 다이 압력–유량 관계 https://doi.org/10.3390/ma19071453 .

인접 분야의 다른 물성: Reynolds, Walker, Mahgoub, Adebayo, Kendrick (2025), Energy Advances 4, 84–93, https://doi.org/10.1039/D4YA00380B ; Reynolds et al. (2022), Energy Technology 10, 2200545, https://doi.org/10.1002/ente.202200545 ; Agrawal & García-Tuñón (2024), Soft Matter 20, 7429–7447, https://doi.org/10.1039/D4SM00758A . 전지 및 직접 잉크 토출에서는 전단박화 외에 항복과 구조 회복, 탄성이 제품 형상에 관여하므로 단순 점도곡선만의 범위를 넘어설 수 있다.

[제안] 항복응력을 독립 측정한 슬러리의 1단계 대안으로 Herschel–Bulkley 관계를 사용한다.

$$\dot\gamma=0\quad (|\tau|\le\tau_y),\qquad
\dot\gamma=\operatorname{sgn}(\tau)\left(\frac{|\tau|-\tau_y}{K}\right)^{1/n}\quad (|\tau|>\tau_y).$$

τ_y [Pa] 항복응력. 원형 다이의 벽응력 τ_w=RΔp/(2L_d). 무미끄럼/정상/완전 발달 압력 구동 조건에서 τ_w≤τ_y이면 벌크 유동 Q=0; 항복 이후에는 다음 적분으로 유량을 계산할 수 있다(운동량식 및 원통 단면 적분에서 독자 유도).

$$Q=\pi\int_0^R r^2 \left[\frac{\max(r\Delta p/(2L_d)-\tau_y,0)}{K}\right]^{1/n}dr.$$

이 식을 재료 전단박화와 항복의 검산용으로 제안한다. 벽 미끄럼, 입구 신장흐름, 입자 응집, 시간 의존 구조의 변화가 있는 실제 슬러리 또는 이동 벽의 스크루를 이 식 하나로 인증하지 않는다. 실제 스크루의 응력 경계값 계산과 다이 유동은 별개다. 재료별 τ_y 및 K,n의 보편 값: not found.

탄성/회복 게이트의 예: Wi=λ|γ̇|, λ [s]는 독립 측정한 완화시간, γ̇ [s⁻¹]. Wi가 1 이상이면 유동 변형에 비해 구조 완화가 느려 탄성 불안정 가능성을 검토한다. 이것은 모든 재료의 실패를 보장하는 절단값이 아니다. 출처: https://doi.org/10.1039/D4YA00380B . 점도곡선 측정 영역 및 신장·구조 회복 관련 증거가 없으면 일반화 뉴턴 모델의 결과는 조건부로 표시한다.

### 2.4 제품으로의 연결: 토출량과 형상은 서로 다른 상태

[제안/보존식] 적층제조 및 코팅에서 저장/손실이 무시되고 밀도 및 측정 위치가 일치하는 경우,

$$Q_{\rm deposit}=v_{\rm line} A_{\rm strand},\quad G=\rho_{\rm deposit}v_{\rm line}A_{\rm strand},$$
$$h_{\rm wet}=\frac{Q_{\rm coat}}{W_{\rm coat}v_{\rm web}}.$$

A_strand [m²] 실제 가닥 단면적, v_line,v_web [m/s] 실제 인취/웹 속도, W_coat [m] 코팅 폭, h_wet [m] 습윤막 두께, Q_coat [m³/s] 막으로 실제 도달한 유량. Ma et al.은 가닥의 측정 가능한 폭 W와 높이 H에서 둥근 직사각 단면 근사를 사용한다: A=(W−H)H+πH²/4 (W≥H, W,H [m]). https://doi.org/10.3390/ma19071453 . 식은 단면 기하의 가정이지 모든 압출 형상에서 정확하지 않다.

Pricci, de Tullio, Percoco (2023), CIRP Journal of Manufacturing Science and Technology 41, 239–258, https://doi.org/10.1016/j.cirpj.2022.11.020 ; https://hdl.handle.net/11589/252181 . 펠릿 압출을 스크루·연결부·노즐로 나누고 적층 시 배출 가닥의 추가 배압을 모델에 포함했다. 기관 저장소 초록 및 출판사 공개 초록 확인; 세부 계수·원시 데이터는 not found. 우리 모델에는 p_o를 항상 대기압으로 지정하지 않고 적층 간격/기판 상태를 별도 경계 조건으로 취급할 근거가 된다.

### 2.5 체류량과 공정 에너지: 제약·제어의 전이

ICH Q13 (2022 Step 4, FDA 2023 시행 안내)에서는 연속 제조의 과도조건과 물질의 체류시간분포(RTD)를 공정 추적·품질 관리에 활용한다. https://ich.org/page/quality-guidelines%2313-2 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q13-continuous-manufacturing-drug-substances-and-drug-products ; https://www.ema.europa.eu/en/scientific-guidelines/ich-guideline-q13-continuous-manufacturing-drug-substances-and-drug-products .

Winck et al. (2023), https://doi.org/10.3390/pharmaceutics15051417 , 혼합조와 관을 결합한 체류시간분포 모델로 세 종류 제약용 고분자의 실험을 설명했다. 그 시스템에서 체류시간은 주로 공급량, 용융온도는 주로 회전수의 영향을 받았다. 다른 장치의 동일 관계는 보장되지 않는다.

[제안] 단순 지연 t_d 및 1차 혼합조 τ_r의 정상 선형 추적 모델(이 논문의 파라미터 전체를 재현한다는 뜻이 아님):

$$E(t)=0\ (t<t_d),\qquad E(t)=\tau_r^{-1}e^{-(t-t_d)/\tau_r}\ (t\ge t_d),$$
$$\int_0^\infty E(t)dt=1,\qquad \bar t=t_d+\tau_r.$$

E [s⁻¹]는 단위 추적물질 질량의 출구 도착 시간 확률밀도, t_d,τ_r [s], 평균 체류시간 t̄ [s]. 고정 운전점/선형 추적 조건에서 입구 질량분율 c_in(t)로부터 c_out(t)=∫E(s)c_in(t−s)ds를 계산한다. 이 관계는 조건 변화 시 E가 변하지 않는다는 가정 아래에서만 사용한다.

틱의 축적 질량과 전력:

$$m_{k+1}=m_k+\Delta t(G_{{in},k}-G_{{out},k}),\quad
P_{\rm shaft}=2\pi N M_s,\quad
SME=P_{\rm shaft}/G_{\rm out}.$$

m [kg], Δt [s], M_s [N·m], P_shaft [W], SME [J/kg], kg/s 기준의 유량. G_out=0이면 SME는 정의하지 않는다. 유체에 전달되는 순에너지 목적이라면 모터/기어 손실과 무부하 토크를 별도 처리한다. 전기 에너지 장부는 E_el=∑P_el,k Δt [J]이며 히터/냉각 포함 범위를 명시한다. 근거: 요소 동력 측정 https://doi.org/10.1080/10837450.2024.2378323 ; HME 공정 스케일업 검토 https://doi.org/10.1208/s12249-024-02749-2 .

## 3. (c) 새로 확보한 공개 계수와 적용 범위

### 3.1 이축 스크루 — 독립 물성 및 요소 특성 시험

Düphans et al. (2024) §2–3, Fig.4–5, Table 3, p.679. https://doi.org/10.1080/10837450.2024.2378323 ; 공개 PDF https://www.tandfonline.com/doi/pdf/10.1080/10837450.2024.2378323 .

실험 대상은 Wacker AK 10000 뉴턴 실리콘 오일, 제품 사양 밀도 0.97 g/cm³(25°C), 점도 9.7 Pa·s; 이축 요소 D=28.2 mm, 중심 거리 23.0 mm, 배럴 간극 0.2 mm. 시험은 20 rpm 고정, 다이 지름 2/4/6 mm 및 길이 20 mm로 부하를 변경했다. 실험은 최소 5회 독립 반복했다.

| 피치 [mm] | A₁ [–] | A₂ [–] | 압력 회귀 R² | B₁ [–] | B₂ [–] |
|---:|---:|---:|---:|---:|---:|
| 20 | 0.20 | 4476 | 0.99 | 0.29 | 8585 |
| 30 | 0.29 | 2622 | 0.99 | 0.48 | 5606 |
| 40 | 0.35 | 1924 | 0.99 | 0.61 | 4263 |

출처: 같은 논문 Table 3의 실험열. 이 수치는 측정 범위의 회귀계수로 실리콘 오일/특정 형상의 값이며 단축 플라스틱 압출계수 범위가 아니다. 축 압력 센서 4 MPa 범위, 교정의 nominal 압력 약 0.12 MPa, 반복 중간정밀도 2% 미만, 두 압력 센서 간 차이 2% 미만이라는 보고가 있다(§3.2). 이것은 총 확대불확도와 다르다. 다중 속도별 실험곡선: not found; 본 실험은 20 rpm에서 다이 부하를 바꾼 것이다.

문헌·CFD 비교에서 간극과 마모가 변수라는 점이 강조된다. Table 4의 CFD A₂는 3523, 1634, 1046으로 실측 4476, 2622, 1924와 다르다. 따라서 CAD로부터 형상 계수를 생성해도 실측 검증 필요가 사라지지 않는다. 원시 반복 측정 표 및 센서 불확도 공분산: not found.

### 3.2 제약용 고분자: 온도–전단율 구성식

Winck et al. (2023), Pharmaceutics 15(5), 1417, §2.4, Table 1. https://doi.org/10.3390/pharmaceutics15051417 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10221575 . 논문은 선행 유변물성 자료를 Carreau–Arrhenius 관계로 재피팅했으며 새 독립 유변계 직접 측정값은 아니다.

$$\eta(\dot\gamma,T)=\frac{\eta_0 a_T}{(1+|\dot\gamma|a_T/\dot\gamma_c)^c},\qquad
a_T=\exp\left[\frac{E_a}{R_g}\left(\frac{1}{T}-\frac{1}{T_{\rm ref}}\right)\right].$$

η_0 [Pa·s], γ̇_c [s⁻¹], c [–], E_a [J/mol], R_g [J/(mol·K)], T,T_ref [K]. c는 이 구성식의 지수이며 기존 M123 power-law의 n과 동일하지 않다. 충분히 큰 전단율에서 이 식은 η∝γ̇^(−c), 따라서 응력의 로그 기울기는 1−c로 접근한다(식으로부터 도출).

| 물질 | η₀ [Pa·s] | γ̇_c [s⁻¹] | c [–] | E_a [kJ/mol] | T_ref [K] |
|---|---:|---:|---:|---:|---:|
| PVPVA | 169.7 | 133.1 | 0.387 | 198.3 | 473 |
| SOL | 147.3 | 136.7 | 0.411 | 150.8 | 473 |
| bBMA | 25.58 | 1688 | 0.561 | 140.3 | 473 |

출처: Table 1. 위 계수는 해당 물질의 문헌 재피팅 값이다. 원 유변계 각 측정 온도·전단율·불확도와 재피팅 계수의 공분산 전체는 이번 조사에서 not found. 다른 제약 재료, PP, ABS, 배터리 슬러리에는 이전하지 않는다.

### 3.3 적층제조 — 실험의 동작 범위가 곧 모델 유효범위는 아니다

| 사례 | 출판된 조건·결과 | 전이 시 주의 | URL |
|---|---|---|---|
| Barera, Dul, Pegoretti (2023), Journal of Materials Engineering and Performance 32, 9579–9597 | 40% CF-PA6, 3 mm×10 mm 원통 노즐, 18/30 rpm, 기판 적층 온도에 따른 압력 Fig.8. 유변계 Fig.16은 240/260/280°C, 0.01–100 s⁻¹; 공정 전단율 추정 20–500 s⁻¹. | 점도 추정의 상한이 측정 전단율을 넘는다. 용융온도와 기판온도는 다른 변수. | https://doi.org/10.1007/s11665-023-08238-0 |
| Ma, Li, Ma, Yao, Wang, Hu (2026), Materials 19(7), 1453 | PP-GF, 100–500 rpm 유량 보정 Fig.3, 0.55–1.09 MPa 압력 보정 Fig.5. 압력–질량유량의 적합 지수 α=1.58, k=26.5(논문 수치). | k의 원시 유량단위는 그래프 확인 없이 not found. 따라서 SI 입력 계수로 저장 금지. α는 해당 압력–유량 회귀지수, 독립 유변계 n이 아님. | https://doi.org/10.3390/ma19071453 |
| Zutin, Barbosa, Shiki, Dell’ Aqua et al. (2026), Journal of the Brazilian Society of Mechanical Sciences and Engineering 48, 844 | 10–30 rpm, ABS·PLA·PCL, 각각 다른 설정온도, 3.37 mm² 비원형 다이; 질량 수집 120 s. | ABS 180°C 불완전 용융 및 200°C 열화 가능성은 해당 실험의 관측 해석. 20 rpm 안정이라는 결론을 일반 권고로 삼지 않음. | https://doi.org/10.1007/s40430-026-06779-8 |
| Spiegel, Hoffmann, Klemens, Scharfer, Schabel (2024), Journal of Coatings Technology and Research 21, 493–505 | 전지 프라이머 코팅의 105/180/250 μm 간격 시험. 105 μm에서 특정 CMC계의 고속 영역 최소 막 두께 예측과 실측 간 평균 차이가 19.0%, 3.4 μm. | 압력손실·접촉선이 포함되는 자유 표면 공정이므로 밀폐 다이 검증과 별도. | https://doi.org/10.1007/s11998-023-00877-1 |

Barera 논문의 정정 공지도 함께 보관한다: https://doi.org/10.1007/s11665-023-08342-1 . 위 문헌에서 보고된 값 이외의 계수·장비별 안전한 최대속도·공통 유효점도 오차 허용치는 not found.

### 3.4 코팅의 운전영역 개념을 분리해서 전이

Spiegel et al. 2024의 식 (1)–(4)은 좁은 틈과 자유표면에서의 점성–모세관 안정성 관계를 제시한다. 전단박화 지수 n의 유체에서

$$Ca=\frac{K u_w^n}{\sigma h_G^{n-1}},\qquad G^*=\frac{h_G}{h_{\rm wet}},$$
$$Ca_{\rm crit}=0.65\left(\frac{2}{G^*-1}\right)^{3/2}.$$

K [Pa·s^n], u_w [m/s] 기판 속도, σ [N/m] 표면장력, h_G [m] 코팅 간격, h_wet [m] 습윤 두께. Ca,G* 무차원. 위 관계는 점성–모세관 모델(VCM)의 특정 저유량 한계로 G*>1에서 사용되며 전체 결함 영역을 포괄하지 않는다. 논문은 확장 코팅창과 비교하여 작은 간격의 한계도 보였다. 출처: https://doi.org/10.1007/s11998-023-00877-1 .

[제안] TAKT의 공정별 적용 영역을 하나의 boolean으로 뭉치지 않는다. flow_model_valid, stable_deposition, part_spec_valid, evidence_complete를 분리하고 게이트마다 독립 관측량을 둔다. 밀폐 스크루에서 Ca_crit을 실패 임계값으로 사용하는 것은 잘못된 전이다. 다만 노즐 출구 이후 코팅/적층/자유표면 모듈에는 해당 무차원화와 운전창 검증을 참고한다.

## 4. (d) 새로 찾은 실측 자료: 압력–토출량/회전수와 불확도

### 4.1 제약 HME 다중 회전수와 공급량의 교차 자료

Winck et al. (2023), Appendix A Table A1은 실제 온도·압력·체류시간 계수를 행 단위로 제공한다. https://doi.org/10.3390/pharmaceutics15051417 ; https://www.mdpi.com/1999-4923/15/5/1417 . 일부 PVPVA 행을 추려 다음과 같이 표시한다(압력은 논문 표의 p).

| N [rpm] | 공급/처리량 [kg/h] | T [°C] | p [MPa] |
|---:|---:|---:|---:|
| 60 | 3 | 171.0 | 1.50 |
| 120 | 3 | 175.3 | 1.34 |
| 120 | 6 | 179.7 | 1.91 |
| 148 | 6 | 180.0 | 1.71 |
| 148 | 6 | 180.7 | 1.78 |
| 148 | 6 | 180.3 | 1.76 |
| 239 | 6 | 186.3 | 1.44 |
| 239 | 12 | 189.7 | 1.73 |
| 478 | 12 | 198.3 | 1.45 |

출처: 같은 논문의 Table A1. 같은 회전수에서 공급량을 바꿔 압력이 달라지는 사례가 있지만 온도도 바뀌므로 동일 온도·동일 스크루의 독립적인 배압 스윕은 아니다. 반복 148 rpm의 압력 산포는 계측기 절대 정확도와 다르다. 독립된 원시 시계열/각 센서의 교정 불확도/각 단계의 실제 대기시간은 not found. 공급이 지정되는 시스템이므로 조건부 압력 예측의 검증 자료로만 사용할 수 있다.

Gottschalk et al. (2022) 원 논문의 Table A1에는 초기 열평형 미도달 구간에 압력이 없다. 2025년 정정 논문의 표로부터 예를 들면 PVPVA의 60,120,240 rpm에서 3,6,12 kg/h, p=2.08−0.58, 2.51−0.58, 2.28−0.58 MPa로 기재된다. 즉 교정값은 각각 1.50,1.93,1.70 MPa이다(직접 산술). 같은 연구진의 후속 논문 수치와 자동으로 합치지 않고 데이터 버전/실험 ID를 분리한다. 근거: https://doi.org/10.3390/pharmaceutics14091757 ; https://doi.org/10.3390/pharmaceutics17121523 . 0.58 MPa는 교정해야 하는 오프셋이지 불확도 폭 또는 실제 공정 배압이 아니다.

### 4.2 펠릿 적층제조의 압력–유량 데이터 위치

| 자료 | 공개된 관측 | 계측/불확도 정보 | 증거 등급 및 한계 | 출처 |
|---|---|---|---|---|
| Düphans 2024 | Fig.5 압력–유량 특성, Table 3 회귀계수, Fig.4 교정 | 5회 이상 독립 반복, 압력센서 간 차이 및 중간정밀도 2% 미만 | 단일 20 rpm에서 다중 다이 부하; 실리콘 오일 이축. 원시 반복값 not found | https://doi.org/10.1080/10837450.2024.2378323 |
| Ma 2026 | Fig.3b 실측 질량유량–rpm; Fig.5a,b 압력 시간응답 및 압력–질량유량 회귀 | 시간 계량, 압력 유지 실험. Fig.7d 압력 표준편차 비교 | 압력–유량과 속도–유량의 두 보정 실험. 각 압력에서의 정확한 rpm/반복 원시값·센서 절대 불확도 not found | https://doi.org/10.3390/ma19071453 |
| Barera 2023 | Fig.8 두 회전수의 압력–기판온도, Table 1 설정, Fig.16 유변계. 18 rpm: 13.6–14.6 bar; 30 rpm: 21.3–25.4 bar | 노즐 상류 압력센서 및 직접 접촉 온도센서; 20번째 적층 이후 기록 | 단면과 선속을 이용한 기하학적 유량 추정은 가능하나 독립 질량유량 표 및 압력 절대 정확도 not found. Fig.18은 계산 압력 | https://doi.org/10.1007/s11665-023-08238-0 |
| Zutin 2026 | Figs.9–11 소재별 rpm–압력, Table 3 소재/설정온도/rpm별 질량유량. 같은 조건을 키로 매칭 가능 | 120 s 수집, 캘리퍼 분해능 0.01 mm, 체적측정 용기 1 mL 및 주사기 0.1 mL 분해능 | 압력센서 교정 정확도, 저울 정확도, 독립 반복 토출의 산포, 동일 속도에서 별도 배압 스윕 not found. 본 조사에서 표의 개별 셀 및 그림 픽셀 판독 미수행 | https://doi.org/10.1007/s40430-026-06779-8 |
| Schmidt-Bösemann et al. 2026 | Fig.5 및 후속 압력 제어 그래프, 노즐압–가닥 단면 동시 측정 | 125 Hz 제어 표본, 고정 운전 10 min 시험 | 정상 압력과 가닥 면적 상관 및 맥동 검증; 독립 질량유량·교정 전체 및 고정 속도별 배압 스윕 not found | https://doi.org/10.3390/jmmp10110461 ; https://elib.dlr.de/229109/ |

이 표는 여러 연구의 서로 다른 관측량을 구분하기 위한 것이다. 표에 있는 압력–속도 수치와 다른 논문의 질량유량을 결합하여 가짜 압력–유량 곡선을 만들지 않는다. 압력 센서 FS와 기하학 측정 분해능도 다른 측정량이다.

**요건 (d)의 판정:** 인접 분야의 새 자료 중 다중 회전수 각각의 독립 배압 변화에 따른 실측 유량 곡선, 전체 원시 좌표 및 모든 관련 계측 불확도를 동시에 갖춘 공개 데이터는 not found. 기존 M123의 Rathner 다중 rpm·배압 스윕을 우선 후보로 유지하되, 이번 조사에서는 중복 수치화를 하지 않았다(https://doi.org/10.3390/polym14030587). 이웃 분야 자료는 조건부 검증, 배출 저항 변화, 교정 재현성, 제어 동특성 시험을 추가한다.

### 4.3 자료를 실험 증거로 승격하는 조건

[제안] 압력 센서의 보정식을 명시한다.

$$p_{\rm corr}=a_p p_{\rm raw}+b_p,\qquad
G_{\rm obs}=\frac{m_2-m_1}{t_2-t_1}.$$

a_p 무차원, b_p [Pa], p_raw,p_corr [Pa], m_1,m_2 [kg], t_1,t_2 [s]. 동일 시계·정상구간의 압력 평균과 질량 수집 기울기를 한 점으로 묶는다. 교정 전 값, 보정 계수, 출처, 적용 날짜, 압력 기준 및 불확도를 모두 저장한다. 독립 가정이 검증된 경우에 한해 p_corr의 불확도는 예를 들어 u²(p_corr)=a_p²u²(p_raw)+p_raw²u²(a_p)+u²(b_p)로 전파한다. 공분산이 있으면 해당 항을 추가한다. 오프셋은 확률적 반복 산포가 아니며 정정 누락을 불확도로 덮지 않는다. 교정 사례: https://doi.org/10.3390/pharmaceutics17121523 ; 계측 불확도 원칙: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty .

## 5. 2021–2026년의 발전: 정상 평균·동특성·ML·규제의 역할

### 5.1 최근 발전의 흐름

| 연도 | 분야 / 연구 | 우리 문제에 주는 추가 가치 | 출처 |
|---|---|---|---|
| 2021 | Karniadakis, Kevrekidis, Lu, Perdikaris, Wang, Yang, Nature Reviews Physics 3, 422–440 | 물리 제약과 관측 데이터를 결합하는 접근. 기본식을 버리지 않고 보정 항을 추가할 근거 | https://doi.org/10.1038/s42254-021-00314-5 |
| 2022 | Gottschalk et al., Pharmaceutics 및 ICH Q13 | 공급량–속도 분리, 연속 제조 상태/품질 관리 | https://doi.org/10.3390/pharmaceutics14091757 ; https://ich.org/page/quality-guidelines%2313-2 |
| 2023 | Pricci et al., CIRP; Matić et al., International Journal of Pharmaceutics 631, 122469; FDA credibility guidance | 적층 배압, 요소별 3D→1D 축약 및 위험 기반 검증 | https://doi.org/10.1016/j.cirpj.2022.11.020 ; https://doi.org/10.1016/j.ijpharm.2022.122469 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions |
| 2024 | Düphans et al.; Spiegel et al.; Wu, Qian, Okwudire, Additive Manufacturing 92, 104378 | 독립 요소 시험, 코팅창, 압출과 이동 시스템 응답 차이를 제어 문제로 취급 | https://doi.org/10.1080/10837450.2024.2378323 ; https://doi.org/10.1007/s11998-023-00877-1 ; https://doi.org/10.1016/j.addma.2024.104378 |
| 2025 | Polychronopoulos et al., Polymer Engineering & Science 65, 2607–2623; Gottschalk 정정 | ML을 이용한 고비용 모델 대리계산과 데이터 교정 오류의 실제 사례 | https://doi.org/10.1002/pen.27170 ; https://zenodo.org/records/15004113 ; https://doi.org/10.3390/pharmaceutics17121523 |
| 2026 | Ma et al., Materials; Zutin et al., J Braz Soc Mech Sci Eng; Schmidt-Bösemann et al., Journal of Manufacturing and Materials Processing 10(11), 461 | 압력 역모델·시간 지연, 재료별 열/형상 경계, 고속 압력 센서·형상 동시 계측 | https://doi.org/10.3390/ma19071453 ; https://doi.org/10.1007/s40430-026-06779-8 ; https://doi.org/10.3390/jmmp10110461 |

2026년의 가장 최근 확인 사례 중 하나는 Schmidt-Bösemann, Jähnicke, Brühl, Keimer, Titze, Monner, Zeidler (2026-11-01)로, 기관 목록에서 날짜와 서지를 확인했다: https://elib.dlr.de/229109/ . 전 분야에서 최종 최신이라는 판정은 not found.

### 5.2 공정제어: 정적 유량과 과도응답을 같은 모델로 채점하지 않기

Ma et al. (2026)의 Fig.4b에는 PP-GF 장치에서 압력 응답의 1차 지연+순수 시간지연(FOPDT) 적합이 보고된다: 순수지연 0.41 s, 시간상수 0.84 s. Fig.8의 특정 압력 계단 시험에서는 기존 PID의 23.37% overshoot와 제안 방식의 17.37%가 비교된다. 출처: https://doi.org/10.3390/ma19071453 . 이 숫자는 해당 장치/제어기에서의 결과일 뿐이고 신규 압출기의 정상상태 진입시간이 아니다.

[제안] 정상 운전점 p_eq(N,T)를 유지하되, 작은 변동에서 다음 국소 회색상자 모델을 선택적으로 붙인다.

$$\tau_p\frac{dp}{dt}+p=p_{\rm eq}(N(t-L_p),T(t-L_p)),\qquad
p_{k+1}=p_{{eq},k}+(p_k-p_{{eq},k})\exp(-\Delta t/\tau_p).$$

p,p_eq [Pa], τ_p,L_p,Δt [s]. 이산식은 지연된 입력을 구간 내 일정하게 보유했을 때의 정확 적분이며 시간 지연 버퍼는 별도 저장한다. 큰 단계변화, 공급량·충전·온도의 느린 변화, 다중 시간상수에는 적용 조건을 재검토한다. 일반적인 이산 공정 시간 간격에서 매우 짧은 맥동을 해상하지 못하면 평균 정상량만 계산하고 제어 세부 해상도나 최대 순간압을 검증했다고 표시하지 않는다.

과도 모형의 다른 선택으로 유체의 압축성을 이용한 저장 상태를 제안한다. 고정 체적 V [m³], 체적탄성률 B_bulk [Pa], 같은 기준의 체적유량 Q_in/out [m³/s]에서

$$\frac{V}{B_{\rm bulk}}\frac{dp}{dt}=Q_{\rm in}-Q_{\rm out}.$$

유효 압력 용량 V/B_bulk [m³/Pa]. 이는 일정 온도, 작은 압축, 단일 용융체, 고정 체적의 질량보존에서 유도한 식이다. 배럴의 물질 채움량과 이 압력 상태를 중복 계산하지 않는다. V와 B_bulk의 독립 측정 또는 시스템 유효값이 없으면 not found 상태로 남긴다.

Schmidt-Bösemann et al. (2026)에서는 PLA의 노즐압과 가닥 단면을 동시에 계측했으며, 중간 운전 속도에서 P 제어의 잔류 단면 변조가 무제어 기준의 약 33%였다고 보고한다. https://doi.org/10.3390/jmmp10110461 . 제어 목적은 정상 평균 오차뿐 아니라 시간에 따른 형상 변동에도 영향을 준다. 압력을 품질의 완전한 대리변수라고 선언할 증거는 아니다.

### 5.3 통계와 기계학습: 특성곡선 대리모델의 사용 조건

Polychronopoulos, Moustris, Karakasidis, Sikora, Sarris, Vlachopoulos (2025), Polymer Engineering & Science 65(5), 2607–2623, https://doi.org/10.1002/pen.27170 . 232개의 계산 기반 설계에서 20개 입력과 6개 출력을 사용한 회귀를 시험하고, 학습하지 않은 지름의 설계에도 적용했다. 연계 공개 저장소는 https://zenodo.org/records/15004113 . 실제 파일 내용은 이번 조사에서 not found. 논문의 실험–시뮬레이션 비교에서 42.6 rpm 질량유량 실측 124 kg/h 대 계산 113.68 kg/h, 93.4 rpm 실측 239 kg/h 대 계산 255.16 kg/h이다(출판사 표 Mass flow rate comparison). 직접 계산하면 부호 있는 상대 차이는 각각 −8.3%, +6.8% 정도이다. 두 점의 결과를 대리모델 전체의 실험 검증 성능으로 해석할 수 없다.

[제안] 작은 특성곡선 표와 유동식이 이미 충분히 빠른 경우 신경망은 채택할 필요가 없다. L2 고차원 열·곡률·복잡 형상의 계산이 비싸고 실측이 부족한 경우에만 물리 제약 잔차 모델을 별도 실험한다.

$$\Delta p_s(G,x)=\Delta p_{\rm physics}(G,x)+r_\theta(G,x),$$
$$\mathcal L=\frac{1}{M}\sum_{i=1}^M
\left(\frac{\Delta p_{s,i}^{\rm pred}-\Delta p_{s,i}^{\rm obs}}{s_p}\right)^2
+\lambda\frac{1}{M_c}\sum_{j=1}^{M_c}\left[\max(0,\partial\Delta p_s/\partial G\ /\ s_{\rm slope})\right]^2.$$

x는 회전수, 재료, 온도, 형상; θ는 학습 파라미터; rθ [Pa] 보정량; s_p [Pa] 정규화 척도; s_slope [Pa·s/kg] 기울기 척도; M 실측 학습점 수, M_c 단조 제약 검사점 수, λ 무차원 가중치. 압력 특성 감소가 타당한 정상 완전 충전 조건에서만 단조 제약을 부과한다. 질량보존은 손실함수로 느슨하게 만족시키는 대신 동일한 G를 유체망 근 찾기에 사용하여 구조적으로 만족시킨다. 근거는 물리 정보 ML 일반론 https://doi.org/10.1038/s42254-021-00314-5 ; 압출 대리모델 연구 https://doi.org/10.1002/pen.27170 . 위 손실함수는 본 보고서의 제안이지 해당 논문 식의 인용은 아니다.

Kapoor & Narayanan (2023), Patterns 4(9), 100804, https://doi.org/10.1016/j.patter.2023.100804 , 과학 ML의 데이터 누수 문제를 분석했다. 따라서 동일 시험의 시간 샘플, 동일 다이의 반복 측정 및 하나의 CFD 조건에 대한 세분화 격자를 임의 행 분할로 나눠 독립 시험이라고 부르지 않는다. 소재 로트/기계/다이/회전수 전체 그룹을 보류하고 스케일러·모델 선택·임계값도 학습 그룹만으로 정한다. 이 분할 방법의 구체적 적용은 본 보고서 제안이다.

### 5.4 다른 분야를 전이하지 말아야 할 영역

| 분야 | 전이 가능한 개념 | 전이 금지 또는 보류 |
|---|---|---|
| 유압/HVAC | 포트, 저항, 특성곡선 교점, 전력 모델 분리 | 원심펌프 상사법칙 및 물의 물성값. https://handbook.ashrae.org/handbooks/S24/SI/s24_ch44/S24_Ch44_si.aspx |
| 제약 이축 HME | 충전/공급 경계, 무차원 특성, RTD, 품질 관리 | 이축 실리콘 오일 계수 자체를 단축 용융수지에 넣기. https://doi.org/10.1080/10837450.2024.2378323 |
| 전지 및 코팅 | 습윤 두께 보존, 항복·탄성 시험, 운영창 | 코팅창 임계값을 밀폐 압출의 유량식으로 사용. https://doi.org/10.1007/s11998-023-00877-1 |
| 적층 제조 | 배출 경계/형상 검증, 제어 지연, 압력 동시 계측 | 특정 PP-GF/PLA의 회귀계수와 제어기 게인을 모든 압출기에 복사. https://doi.org/10.3390/ma19071453 ; https://doi.org/10.3390/jmmp10110461 |
| ML/통계 | 고비용 해석의 대리, 그룹 보류 | CFD 학습/test 일치율을 실물 정확도라고 보고. https://doi.org/10.1002/pen.27170 ; https://doi.org/10.1016/j.patter.2023.100804 |
| 금속가공 및 조립·운반 | 상태/유량 장부, 병목 인터페이스, 용도 기반 검증 | 금속의 고체 소성 변형과 일반 조립/운반에 용융체 점도/스크루 식을 적용. 전용 가능한 정량 계수 및 동일 구성식 검증: not found |
| OR/경제 | 생산수요에 따른 용량과 비용 제약 설정 | 공장 흐름·대기 모형의 생산량 적합만으로 내부 다이 압력이나 재료 변환 검증. 해당 물리식의 보편 경제적 허용오차: not found |

마지막 두 행은 모델 경계에 대한 판단이며 다른 물리 법칙 또는 경제 모델의 문헌 조사로 확장하지 않았다.

## 6. (e) 이웃 분야에서 도출하는 held-out 검증 계약

### 6.1 공개 자료를 이용한 조건부 시험 A: 제약 공급 제한 모드

목적: supply-driven 모델에서 입력 공급량이 고정된 상태로 다이 압력을 예측할 수 있는지 확인한다. 자유 운전점의 질량유량 검증과 혼동하지 않는다.

자료: Winck et al. (2023) Appendix A Table A1, Table 1, https://doi.org/10.3390/pharmaceutics15051417 . 압력 계측의 교정 버전은 Gottschalk et al. (2025) 정정의 사례에 따라 검토한다(서로 다른 실험 데이터는 합치지 않는다): https://doi.org/10.3390/pharmaceutics17121523 .

- 학습 후보: PVPVA의 148 rpm 전체 행을 제외한 공개 행. 보류: PVPVA, 148 rpm, 공급 6 kg/h의 반복 3행 전체. 같은 회전수의 반복 중 일부를 학습에 사용하지 않는다.
- 입력: 보류 행의 실제 N과 공급 질량유량, T; p는 숨긴다. 다이 치수·실제 입구압 및 압력 센서 위치가 독립적으로 확보되어야 물리 기반 예측을 수행할 수 있다. 미확보라면 장비별 조건부 회귀에 한정하고, 구성식으로 계산한 압력이라고 표시하지 않는다.
- 입력 이력: 공개 자료는 정상 운전점 조건이며 실제 명령 시각·안정화 시간의 충분한 원시 기록은 not found. 따라서 후속 재현 시험에서 독립적으로 정상구간 판정법을 고정하고, 연속 상태의 저장/복원을 검증한다. 원 논문이 특정 램프 명령을 사용했다고 추측하지 않는다.
- 예상 관측량: 헤드압 p [MPa]. 잔차 단위 MPa. 반복의 표준편차는 보조 정보로만 기록한다.
- 보류값을 이 조사에서 이미 보았으므로 실제 blind 결과가 아니다. 다른 실행자가 출력값을 마스킹하고 모델·허용오차를 먼저 고정하도록 계획한 예다. 독립 실험 합격: not found.

### 6.2 공개 그림 기반 시험 B: 펠릿 적층제조 두 출력의 조건부 매칭

Zutin et al. (2026) Table 3, Figs.9–11, https://doi.org/10.1007/s40430-026-06779-8 . 정상 출력 단위: 질량유량 원시 g/min, 변환 kg/h = 0.06×g/min, 압력은 그림의 원시 단위를 확인한 뒤 MPa로 변환. 조건에 따라 소재별 압력 그림과 질량유량 표의 (material, temperature setpoint, rpm) 키를 일치시킨다.

[제안] ABS의 중간 온도 설정 190°C에서 20 rpm 그룹을 보류하고, 같은 소재의 다른 속도 그룹만 사용해 속도 의존성을 맞춘다. 단, 논문에 기재된 내부 온도와 실제 계량부 입구압·유변계 정보가 모두 확보되지 않으면 이는 장비 응답곡선의 보류 예측일 뿐이다. 비원형 다이는 원형 등가 반경으로 강제하지 않고 독립 저항 특성을 사용한다. 다른 소재와 저온 불완전 용융 사례는 적용영역 시험으로 구분한다.

수집 이력은 논문상 정상화 후 120 s 질량 수집이다. 실제 안정화 시간, 연속 시계열, 그림의 압력값, Table 3 셀의 개별 숫자, 저울/압력센서 정확도는 본 조사에서 not found. 따라서 데이터셋 후보의 위치를 식별한 상태이며 실제 시험은 미실행이다. 보류 계획은 해당 자료의 확보 및 단위 검사 후 실행 가능하다.

### 6.3 신규 실험 C: 자유 운전점 + 장치 단독 특성의 직교 시험

[제안] Düphans의 독립 다이 부하 변경, Ma의 압력 보정/계단 응답, Pricci의 출구 경계 분리에서 가져온 신규 실험이다. 출처: https://doi.org/10.1080/10837450.2024.2378323 ; https://doi.org/10.3390/ma19071453 ; https://doi.org/10.1016/j.cirpj.2022.11.020 .

1. 실험 장치: 대상 단축 스크루와 두 다이, 독립 공급 계량 및 토출 저울, 계량부 전후 압력 및 실제 온도 센서, 토크계. 같은 수지 로트에서 독립 rheometer 및 용융 밀도 측정. 사전에 허용 압력/토크 및 점도 범위를 확보한다.
2. 교정: 독립 표준으로 센서 교정, 압력 영점·열 드리프트·질량계 분해능·시간 불확도를 평가한다. 재료별 안정화 구간을 별도의 준비 데이터로 결정한다.
3. 설계: 세 안전 속도 N_lo,N_mid,N_hi와 적어도 두 다이 저항을 교차한다. 두 속도/다이 개수는 본 보고서가 제안한 최소 예시이지 문헌의 요구가 아니다. 다이 A에서 모델을 교정할 때 다이 B의 유동 저항은 외부 압력 유동 시험 또는 독립 기하·물성으로 확보한다.
4. 보류: 다이 B의 전체 운전점을 잠근다. 실행자가 N(t), T(t), p_i(t), p_o(t), 기하 및 물성만 전달받아 G와 p_h를 계산한다. 공급량을 자유 모드 출력의 대리 입력으로 쓰지 않는다. 모델/형상/물성/수치 허용오차의 해시를 고정한다.
5. 각 이력: 충분한 예열/충전 후 N_lo 일정 → N_mid 일정 → N_hi 일정 → N_lo 복귀. 각 단계 길이 Δt_i는 준비시험에서 정한 안정화 시간과 수집시간으로 결정한다. 실제 값은 장비 미지정으로 not found. 복귀점은 이력/열 드리프트 진단으로 사용하며 독립 반복 시험도 기록한다.
6. 예측: 정상구간 평균 G [kg/h], p_h [MPa]를 독립 비교한다. 추가로 압력 시간응답 시험을 별도로 평가할 때만 지연 [s], rise time [s], peak [MPa]를 출력한다. 정상 평균 합격이 동특성 합격을 대체하지 않는다.

### 6.4 사전 허용오차와 판정: 의료기기·통계 방법의 전이

FDA (2023), Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions, https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions . 위험과 모델의 사용 목적을 연결하는 검증 틀이며 물리 기반 모델에 대한 가이드다. TAKT에 이 규제 자체를 적용한다는 뜻은 아니다.

[제안] 사용 목적별로 허용오차를 실험 결과 공개 전에 정한다. 예를 들어 한 생산 계획 구간 t_plan [s]의 허용 생산질량 차 δm [kg]에 대해 T_G=3600δm/t_plan [kg/h]. 실제로 보존되는 압출 질량과 완제품 수량 사이에는 별도 스크랩·절단·불량 모듈이 필요하다. 압력 상한 p_limit에서 보장할 잔여 여유를 결정해 T_p [MPa]를 지정한다. 두 허용치의 실제 TAKT 값: not found. 임의 5% 등으로 통과를 정하지 않는다.

각 보류 점 i의 관측량 y_i, 예측 ŷ_i, 오차 e_i=ŷ_i−y_i:

$$MAE=\frac1M\sum_{i=1}^M|e_i|,\qquad RMSE=\sqrt{\frac1M\sum_{i=1}^Me_i^2},\quad Bias=\frac1M\sum_{i=1}^M e_i.$$

M은 **독립 운전점/보류 그룹의 개수**로 명시한다. 한 운전점의 125 Hz 샘플 수가 독립 장치 수가 아니다. G와 p의 단위를 유지하며 시간별 연속 측정은 별도의 통계로 보고한다. 정규화 상대오차는 y_i가 0 근처이면 불안정하므로 분모 하한을 사전 결정한다. 그룹별 가중치도 결과를 보기 전에 고정한다.

공정 제어에서는 압력 계단 시험에 대해 peak overshoot를 별도 정의한다: 양의 변화 p_0→p_ref에서 OS=100(max_t p(t)−p_ref)/(p_ref−p_0) [%]. 정착 시간의 허용밴드 및 관찰 종료 시점을 미리 정한다. 변조는 평균 가닥 단면 Ā에 대해 CV_A=sd(A)/Ā [–] 또는 %로 보고하되 시간 창과 표본율을 명시한다. 이 지표 정의는 프로젝트 제안이며 Ma 및 Schmidt-Bösemann의 결과와 비교할 때는 각 논문의 원래 계산 정의를 확인한다. https://doi.org/10.3390/ma19071453 ; https://doi.org/10.3390/jmmp10110461 .

불확도 포함 판정(제안): 관측 오차 e와 확대 검증 불확도 U_val이 같은 단위이면 |e|+U_val≤T_y를 보수적 통과, |e|−U_val>T_y를 실패, 나머지를 미결로 분류한다. 계측, 입력, 수치해 불확도를 전파하고 구조적 불일치를 따로 표시한다. U_val의 신뢰 수준과 합성 방법을 공개한다. 공분산 및 불확도 근거가 없으면 미결 또는 계측 증거 부족이다. 참고: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions . 통계적 누수 방지 근거: https://doi.org/10.1016/j.patter.2023.100804 .

## 7. 구현 결정과 적용 판정 (제안)

공통 물리 엔진에는 기존의 압력·질량 유량·온도 포트와 공정별 재료 변환을 분리해 등록한다. 기존 M123의 L0/L1을 그대로 단위시험 기준으로 유지하며, 다음 필드는 이웃 분야에 맞춰 추가한다.

| 필드 또는 모델 | 의미 | 증거 수준 |
|---|---|---|
| boundary_mode | speed_driven_full / feed_driven / pressure_controlled | 경계 정의 제안, HME/유체망 사례 지원 |
| pump_curve | Q 또는 G와 Δp_s의 특성, 속도/온도/형상 | L0 해석식 또는 장비별 독립 측정 |
| resistance_chain | die, adapter, filter, outlet_contact | 각각의 압손 관계와 버전 |
| rheology_domain | 측정된 전단율/온도, 구성식, 항복/탄성 관련 상태 | 실측 범위 밖이면 경고 또는 미결 |
| instrumentation_version | 원시 단위, sensor_id, 영점, 교정 시각, 불확도 | 2025 정정 사례에서 필요성 확인 |
| optional_dynamics | 압력 지연·저장량·RTD·열 상태 | 정상만 검증한 경우 미검증 표지 |
| validation_claim | conditional_pressure / conditional_flow / free_operating_point / dynamics / product_quality | 하나의 합격이 다른 항목을 대체하지 않음 |
| state_checkpoint | 용융 질량, 온도, 압력, 지연 입력, 물질 추적 큐 | 재시작 및 이산 스텝 질량보존 시험 |

추천 구현 순서는 경계 모드/특성곡선 인터페이스 → 기존 L0/L1 유량 근 → 질량·전력 장부 → 정상점 보류 검증 → 과도응답/체류량 → 필요할 때 품질/코팅/ML 승격이다. 이 순서는 개발 우선순위에 대한 본 보고서의 선택으로, 사용자 승인 또는 실제 성능 검증을 뜻하지 않는다. Modelica Buildings의 Movers를 그대로 폴리머에 사용하는 대신 그 모델의 포트와 제어원 분리 구조를 참고한다: https://simulationresearch.lbl.gov/modelica/releases/v11.1.2/help/Buildings_Fluid_Movers_UsersGuide.html .

남은 공백: ① 다중 회전수별 다중 배압 스윕+원시값+완전한 계측 불확도를 함께 갖춘 추가 이웃 분야 공개 데이터 not found; ② 2026년 Zutin 원시 시계열/표의 개별 숫자 및 직접 도표 수치화 not found; ③ 2026년 Ma 회귀 k의 확인된 유량 단위 및 독립 물성·교정 전체 not found; ④ 공개 보류시험 실제 실행 결과 not found; ⑤ 현재 TAKT 장비 치수, 물성, 열/체류 동특성 및 용도별 허용오차 not found. 자료 접근 제한과 이미지 요청 실패는 §0.1에 명시했다. 이러한 증거 없이는 신규 모델을 end-to-end validated라고 표시하지 않는다.

## 8. 이 시각이 바꾸는 것 → 근거 URL

| ID | 우리 경우 바꿀 결정 | 근거 URL |
|---|---|---|
| A01 | 속도 구동원·공급 제한·압력 제어원 경계를 별도 모델로 선언 | https://simulationresearch.lbl.gov/modelica/releases/v11.1.2/help/Buildings_Fluid_Movers_UsersGuide.html ; https://doi.org/10.3390/pharmaceutics14091757 |
| A02 | 요소 압력/유량/동력 특성의 무차원 계수와 독립 부하 시험을 지원; 이축 계수 복사는 금지 | https://doi.org/10.1080/10837450.2024.2378323 |
| A03 | 다이 출구 자유배출/적층/접촉 저항과 가닥 질량 및 형상 관측을 분리 | https://doi.org/10.1016/j.cirpj.2022.11.020 ; https://doi.org/10.1007/s11665-023-08238-0 |
| A04 | 전단박화 외에 항복·탄성·구조 회복·코팅창 게이트를 별도 등록 | https://doi.org/10.1002/ente.202200545 ; https://doi.org/10.1039/D4YA00380B ; https://doi.org/10.1039/D4SM00758A ; https://doi.org/10.1007/s11998-023-00877-1 |
| A05 | 재료 추적과 과도 조건을 정상 평균에서 분리하고 RTD를 선택 모듈화 | https://doi.org/10.3390/pharmaceutics15051417 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q13-continuous-manufacturing-drug-substances-and-drug-products |
| A06 | 공개 데이터의 교정·단위·정정 버전을 원시 데이터와 함께 저장 | https://doi.org/10.3390/pharmaceutics17121523 ; https://doi.org/10.1080/10837450.2024.2378323 |
| A07 | 최신 적층제조 압력/질량유량 후보 및 동시 계측을 검증 자료에 추가, 다중 배압 검증과 구분 | https://doi.org/10.3390/ma19071453 ; https://doi.org/10.1007/s40430-026-06779-8 ; https://doi.org/10.3390/jmmp10110461 |
| A08 | 정상 운전점 통과와 과도/제어/가닥 품질 통과의 판정을 분리 | https://doi.org/10.3390/ma19071453 ; https://doi.org/10.3390/jmmp10110461 |
| A09 | ML은 고비용 물리모델의 대리 또는 제한적 잔차로만 비교, 물리·시뮬레이션 증거 구분 | https://doi.org/10.1038/s42254-021-00314-5 ; https://doi.org/10.1002/pen.27170 ; https://zenodo.org/records/15004113 |
| A10 | 동일 조건의 반복 행 누수 금지, 용도 위험별 허용오차/불확도를 결과 공개 전 고정 | https://doi.org/10.1016/j.patter.2023.100804 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty |
