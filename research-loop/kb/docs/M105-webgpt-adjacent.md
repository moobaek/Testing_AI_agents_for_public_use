---
id: M105-webgpt-adjacent
question_id: M105
domain: manufacturing-processes
source: webgpt-adjacent
title: 전지 권취 장력과 층 정렬 오차
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — CELL_WINDING 행의 공정 모델·실측 연결 한계
---
# M105 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 배터리 전극 권취의 장력·횡정렬: 인쇄, 고분자 필름, 복합재, 철강 및 데이터 기반 제어에서 가져올 것

조사일: 2026-11-29. 대상은 TAKT 제조 시뮬레이터의 단위 공정 라이브러리와 공통 물리 엔진이다. 일반 웹 검색으로 조사했으며 딥리서치를 사용하지 않았다. 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M105/webgpt.md (master, 읽은 blob dd4f14c248960f0a39a101f53de2d1b0f4059ae0)를 먼저 확인했다. 기존에 다룬 반경 성장, 자유 스팬 탄성, 정상 진입, 캡스턴 마찰, 배터리 권취 사례와 일반 V&V의 반복을 피하고 신규 이웃 분야와 2021–2026년 근거에 집중한다. 기존 모델과 연결하기 위해 필요한 식은 짧게 다시 정의한다. 출판사·대학·저자 공개 데이터를 우선한다. 원문 직접 접근이 차단된 경우 검색 인덱스에 노출된 본문·표·초록 범위만 사용한다.

## 0. 핵심 판정

1. **공개 실측 데이터의 공백 일부 해소.** 그라비어 인쇄기 MSDIRPP는 7,608개 롤의 장력, 가장자리, 가이드 위치, 공급 롤 직경, 웹 속도, 폭 등을 공개한다. 단, 전극 젤리롤 전체 권취의 원시간축 고속 로그는 아니다. Enk & Urban (2022), Advances in Printing and Media Technology XLVIII(VIII), 128–138, https://doi.org/10.14622/Advances_48_2022_21 ; 데이터 https://doi.org/10.57899/4yjq-h434 .
2. **좌우 장력차는 횡정렬의 진단량이다.** Yun et al. (2025), Polymers 17(21), 2907은 PET 웹의 양단 힘 차와 초음파 edge를 비교했다. 전극에서는 edge 센서를 제거할 것이 아니라 힘 합·차와 독립 edge를 교차 검증한다. https://doi.org/10.3390/polym17212907 .
3. **가이드가 정상이어도 권취 후 층이 움직일 수 있다.** Wu & Lin (2023), Precision Engineering 84, 102–109의 배터리 전극 슬리팅 롤 연구는 반경별 장력 설계로 축방향 층 이동을 억제하는 접근을 보고했다. 셀 내부 네 웹의 검증은 아니다. https://doi.org/10.1016/j.precisioneng.2023.08.001 .
4. **제어의 성능과 물리 모델 정확도를 분리한다.** 필라멘트 외란 관측기·적응 강인 제어, 철강의 저차 동역학·MPC, R2R의 BO·디지털 트윈은 모두 보존식 위의 정책으로 전이 가능하다. 추종 오차가 작다고 내부 슬립이나 제품 정렬 정확도를 보증하지 않는다. https://doi.org/10.1186/s10033-024-01030-8 ; https://doi.org/10.1016/j.jprocont.2025.103463 ; https://doi.org/10.1038/s41598-025-09813-2 .
5. **2026년 신규 경계:** Lee et al.의 건조기 PET 실험은 폭 방향 온도 분포와 온도 의존 물성이 횡이동에 영향을 줄 수 있음을 보여 준다. 공통 열·웹 모델의 선택적 연결 후보이지 상온 전극 계수는 아니다. https://doi.org/10.57062/ijpem-st.2026.00038 .

권고: 기존 저차 보존 모델은 유지하되 재료 길이 좌표, 좌우 장력차, 접촉 모드, 내부 층 이동 여부, 실제 구동기 상태를 추가한다. 물성은 전극 재료별로 독립 측정하기 전까지 unknown. 공개 이웃 자료는 부분 검증 후보. 전극의 실제 독립 정확도 및 불량률 보증은 미확립.

## 1. 범위·증거 구분 및 전이 지도

가정: 전해액 주입 전 건식 원형 중앙구동 권취, 양극·음극·분리막 별도의 웹 상태. 원형이 아니거나 표면구동·닙·다층 압축 조건이 달라지면 어댑터를 바꾼다. [확립] 보존 수지와 제한된 탄성/마찰 구성식. [실험] 특정 실험 조건에서 관측한 결과. [실무/제안] 산업 구성 또는 본 프로젝트의 설계. [조건부/미확립] 타 소재 외삽, 모델 보정, 제품 공차·안전 보증. not found는 이번 조사에서 확인하지 못했다는 뜻이다.

| 이웃 분야 | 전이할 방법 | 전이 금지 | 근거 |
|---|---|---|---|
| 그라비어 인쇄 | 재료 길이별 센서 정렬, 제품 표지와 웹 위치 구분 | 인쇄 register를 전극 overhang으로 직접 간주 | https://doi.org/10.14622/Advances_48_2022_21 |
| PET 필름 | 양단 힘 차, 등가 캠버/각도, 독립 edge 계측 | PET 강성 및 오차율을 전극에 대입 | https://doi.org/10.3390/polym17212907 |
| 전극 슬리팅 | 권취 후 층 이동, 반경별 장력 정책 | 단일 전극 롤의 결과로 셀 내부 적층 보증 | https://doi.org/10.1016/j.precisioneng.2023.08.001 |
| 복합재 필라멘트 | 장력 이력과 제품 응답의 분리, 프리스트레스 | 수지·섬유·경화 물성 직접 복사 | https://doi.org/10.1002/pamm.202400086 ; https://doi.org/10.1016/j.compscitech.2025.111340 |
| 철강 열간 압연 | 미관측 위치·기울기·캠버의 관측기, 제약 MPC | 고온 소성 롤갭·압연 하중 식 | https://doi.org/10.1016/j.jprocont.2025.103463 ; https://doi.org/10.1299/transjsme.23-00051 |
| 필름 코팅/건조 | 폭 방향 열변형률·물성 변화의 외란 | PET 열팽창 계수를 전극에 대입 | https://doi.org/10.57062/ijpem-st.2026.00038 |
| 로봇/ML | 모델 기반 안전 집합과 제어 파라미터 탐색 | GP 신뢰구간을 물리 안전 인증으로 간주 | https://doi.org/10.1007/s10994-021-06019-1 |

## 2. (a) 공정 경계와 계측 계약

공통 웹 운송 모듈은 공급 축·스팬·댄서·가이드·권취축을 경계로, 입력은 재료 이송·회전축·가이드·물성·접촉·온도, 출력은 힘·위치·속도·감김 길이·에너지·접촉 상태로 정의한다. 배터리 어댑터는 이를 층·권취 각도에 매핑하여 네 웹의 최종 상대 위치를 계산한다. 이 구조는 설계 제안이며 타 산업 기하를 셀에 복사하는 것이 아니다.

| 양 | 단위·측정 정의 | 새로운 이웃 분야의 측정 근거 |
|---|---|---|
| 실제 웹 속도 v | m/s, 독립 속도/길이 계측; m/min은 60으로 나눔 | 인쇄 엔코더, 국부 slip이 있으면 롤 표면속도와 실제 v는 다를 수 있음. https://doi.org/10.14622/Advances_48_2022_21 |
| R, 코어 Rc | m; 직경 D[mm]를 R=D/2000으로 환산 | 인쇄 공급롤 레이저 직경, KIMM 권취롤 초음파 직경. https://doi.org/10.14622/Advances_48_2022_21 ; https://doi.org/10.1007/s10845-024-02488-y |
| ω, τ | rad/s, N·m; 엔코더 및 축 토크센서 또는 독립 교정한 전류·기어비 | Mi et al. §5.1의 서보와 엔코더. 정격·입력전압은 실제 토크가 아님. https://doi.org/10.1186/s10033-024-01030-8 |
| T, 좌우 힘차 D_T | N; 양쪽 로드셀 반력의 영점·감김각·부호 보정 | Yun et al. Fig. 3, 5–7. https://doi.org/10.3390/polym17212907 |
| w, x_L, x_R | m; w=x_R−x_L, 중심 c=(x_R+x_L)/2, 공통 좌표와 동일 경계 | 인쇄 양쪽 IR edge, PET 초음파 변위. https://doi.org/10.14622/Advances_48_2022_21 ; https://doi.org/10.3390/polym17212907 |
| Θ(x) | °C 또는 K; 폭 위치별 온도 | 2026 PET 건조 실험의 5개 폭 방향 열전대. https://doi.org/10.57062/ijpem-st.2026.00038 |
| 최종 제품 | 층별 edge 및 최소 overhang [mm], 실제 층 이동 | 가이드 정상과 롤 내부 축방향 이동을 분리. https://doi.org/10.1016/j.precisioneng.2023.08.001 |

설계 계약: source timestamp, sensor_location, sample period, calibration_id, uncertainty, validity, command_or_measurement를 저장한다. 실제 T,v,R,τ를 동시에 입력과 정답으로 사용하지 않는다. 전극 장비에 대한 교정된 실축 토크·장력·edge의 합성불확도: not found.

### 2.1 시간축과 재료 길이축을 모두 유지한다

Enk & Urban (2022) §3.3 Fig.3은 센서까지 거리 l_i[m], 웹 속도 v[m/s]에서 지연 τ_i=l_i/v[s], 정렬 시각 \hat t_i=t_i−τ_i로 계산한다. 웹의 개별 신장은 무시하고 이후 길이 기준 재표본화한다. https://jpmtr.org/Advances_48_2022_21.pdf (p.134).

본 프로젝트에는 일정 속도식을 일반화한 실제 재료 좌표를 제안한다.

$$s_j(t)=s_j(0)+\int_0^t v_{j,\mathrm{actual}}(u)du,\quad
\int_{t_a}^{t_b}v_{j,\mathrm{actual}}(u)du=L_{ab}.$$

j=웹, s,L[m], t[s], t_a,t_b=동일 재료 지점의 센서 a,b 통과 시각. 정지에서 L/v로 계산하지 않는다. 큰 변형 및 댄서 이동에서는 자연길이 기반 보존과 이동 경계를 써야 한다. 기계 시간은 제어 분석, 재료 길이는 제품 정합 분석에 사용한다. 이미 길이 정렬된 공개 인쇄 데이터에 지연을 다시 적용하지 않는다.

## 3. (b) 지배식: 기존 물리 모델 위에 신규 상태를 연결

### 3.1 구동기/물리/제어의 분리

기존 M105의 모델 인터페이스 요약(균일 원형·무슬립 유입 및 고정 스팬 가정):

$$R_{k+1}^2=R_k^2+\frac{\sum_jw_jh_j\Delta s_j}{\pi B},$$
$$J(R)\dot\omega=\tau_{\rm shaft}-\sum_jr_jT_j-\tau_f,$$
$$L\dot T=K_A(v_o-v_i)+v_iT_i-v_oT.$$

R, r_j, B, w, h, Δs, L [m]; J [kg m²], ω [rad/s], τ [N m], T [N], v [m/s], K_A=EA [N]. h는 실효 두께, B는 부피 기준 유효 폭. 슬립 중에는 개방계 각운동량 수지를 기존 보고서에 따라 사용한다. 근거 https://doi.org/10.3390/s22082917 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M105/webgpt.md .

준정적 무슬립·단일 웹에서 τ−τ_f≈RT. 일정 토크이면 반경 증가에 따라 장력이 감소한다. 일정 각속도이면 표면속도 Rω가 증가하여 공급과의 속도차에 의한 장력 상승이 가능하다. 따라서 반경에 따른 장력·슬립은 어떤 제어 모드를 사용하는지에 달려 있다.

Mi, Yao & Deng (2024), Chinese Journal of Mechanical Engineering 37, 52, https://doi.org/10.1186/s10033-024-01030-8 은 시간변동 권취에서 모델 오차 및 외란을 추정하는 ESO와 적응 RISE를 실험했다. 새 설계: 물리식이 제어기 식으로 대체되는 것이 아니라 실제 구동기 출력과 연결된다. 단일 웹 토크 제어의 최소 예(본 보고서 제안):

$$e_T=T_{\rm ref}-T_{\rm meas},\quad\dot z=e_T,$$
$$\tau_{\rm cmd}=\operatorname{sat}(RT_{\rm ref}+\tau_{\rm loss,ff}+K_pe_T+K_iz),\quad
t_m\dot\tau_{\rm shaft}=\tau_{\rm cmd}-\tau_{\rm shaft}.$$

z[N s], K_p[m], K_i[m/s], t_m[s], τ_loss,ff[N m]. 포화·속도 제한·anti-windup 및 실제 제어 주기를 저장한다. 각 웹의 장력을 하나의 맨드릴 토크로 식별할 수 있다고 가정하지 않는다. BO로 제어기를 조정한 R2R 사례 https://doi.org/10.1038/s41598-025-09813-2 역시 제어기 분리의 근거이지 이 식의 계수를 제공하는 자료가 아니다.

### 3.2 롤러 견인 실패와 층 내부 축방향 이동을 구별한다

기존 캡스턴 경계의 여유(이상화된 양의 장력 접촉):

$$g_{\rm tr}=\mu\beta-|\ln(T_{\rm out}/T_{\rm in})|,\quad u_{\rm slip}=R\omega-v.$$

μ 무차원, β[rad], T[N], u_slip[m/s]. g_tr≥0은 이상화된 접촉에서 무슬립 전달 가능 경계이고 실제 미끄럼이 없다는 충분한 계측 증거가 아니다. 접촉별 속도·공기 유입·압력의 영향은 기존 견인 참고 https://doi.org/10.1115/1.1631014 .

신규 연구: Yanabe & Nagasawa (2021), Transactions of the JSME 87(904), 21-00322, https://doi.org/10.1299/transjsme.21-00322 은 닙 없는 중앙 권취의 등방 웹·강체 코어 2D FEM에서 70 또는 80층을 계산했다. 내부 층과 외층의 상대 움직임 및 이미 감긴 재료의 장력 변화를 보고했다. 이는 계산 연구다. Wu & Lin (2023), Precision Engineering 84, 102–109, https://doi.org/10.1016/j.precisioneng.2023.08.001 은 배터리 전극 슬리팅에서 가이드가 정상이어도 내부 축방향 슬립이 생길 수 있음을 설명하고 반경별 장력을 최적화한 설비에서 축방향 슬립 문제가 없었다고 보고한다. 공개 초록/본문 발췌 확인; 독립 마찰계수, 반복 수와 원시 로그 not found.

층별 위험 경계 후보(본 보고서의 Coulomb 응력 기반 유도; 논문 식을 그대로 옮긴 것이 아님):

$$F_{\rm fr,max,i}=\int_{A_i}\mu_i p_i\,dA,\quad
\chi_i=|F_{\rm ax,i}|/F_{\rm fr,max,i}.$$

p_i[Pa] 층간 압력, A_i[m²] 접촉면적, μ_i 무차원, F_ax,i[N] 축방향 교란력. 완전 접촉·균일압력 가정 시 A_i≈2πr_iB_i, F_fr,max≈2πr_iB_iμ_ip_i. 원주와 횡방향 마찰을 동시에 독립 용량으로 중복 사용하지 않는다. 등방 Coulomb 근사에서는 국부 전단 q_MD,q_CD[Pa]의 크기 sqrt(q_MD²+q_CD²)≤μp. χ_i≥1이면 내부 슬립 가능/범위 외로 표시하되 이동량은 별도의 동적 접촉 검증이 필요하다.

$$x_{j,i}^{\rm final}=x_{j,i}^{\rm lay}+\delta x_{j,i}^{\rm internal}.$$

모두 m; 내부 이동 δx의 검증 모델이 없으면 unknown. 가이드 추종 정확도와 최종 제품 overhang을 다른 관측량으로 만든다.

笹本悠太, 曽根大貴, 内田拓充, 神田敏満, 正砂見雄太 (2023), JSME IIP2023 IIPA-2-6는 PET의 권취 장력·속도를 세 단계씩 변화시켜 원주방향 감김 어긋남을 조사했다. 가장 낮은 반경응력 조건에서 가장 큰 어긋남을 보고하고 공기 유입과 층간 견인력을 원인 후보로 해석했다. 초록 확인; 정확한 운전값과 계측불확도 not found. https://doi.org/10.1299/jsmeiip.2023.IIPA-2-6 . 따라서 무조건 장력을 낮추는 정책은 채택하지 않는다.

### 3.3 2025년 좌우 장력차 기반 횡정렬 모델

Yun, S. Lee, Jang, M. Kim, C. Kim & C. Lee (2025), Polymers 17(21), 2907, https://doi.org/10.3390/polym17212907 는 캠버를 등가 롤 각도로 표현한다. Eq.(13):

$$\kappa=1/\rho=M/(EI)=(T_{\max}-T_{\min})/(6WT).$$

κ[1/m], ρ[m], M[N m], EI[N m²], W[m], 작동 장력 T[N], T_max,T_min[N]은 논문이 정의한 최대·최소 장력. 실제 좌우 지지반력 차의 크기 ΔT=|T_OS−T_DS|는 Eq.(14)의 진단량. 지지반력과 해당 최대/최소 장력의 관계는 설치와 하중 가정에 의존한다. Eq.(12):

$$y_L=\frac{2-2\cosh(KL)+KL\sinh(KL)}{\rho K^2(\cosh(KL)-1)}.$$

y_L[m], L[m], K[1/m]는 장력과 굽힘·전단 효과를 포함한 유효 계수; 원문 Eq.(1)–(4)의 정의 및 경계조건에 따라 계산해야 한다. 직접 HTML 열기는 429/CAPTCHA, 출판사 및 PMC 검색 인덱스의 식·표·본문을 확인했다. https://pmc.ncbi.nlm.nih.gov/articles/PMC12610732/ .

우리 모델에서는 절대값만 사용하면 방향 정보가 사라지므로 양단 힘을 따로 저장하고 교정한 측정량으로

$$T_\Sigma=F_{\rm OS}+F_{\rm DS},\quad D_T=F_{\rm OS}-F_{\rm DS},\quad d_T=D_T/T_\Sigma$$

를 사용한다. F,T,D_T[N], d_T 무차원. 영장력 또는 교정 범위 아래에서는 d_T를 정의하지 않는다. 실제 T와 힘 합의 동일성은 설치 교정으로 확인한다. 정상 진입 모델의 국소 선형화 또는 가이드 시험을 통한 상태공간 식별 후보:

$$\mathbf x_{k+1}=A(R_k,v_k,T_k)\mathbf x_k+B(R_k,v_k,T_k)\mathbf u_k+\mathbf w_k,$$
$$\mathbf m_k=C(R_k,v_k,T_k)\mathbf x_k+\mathbf b_k+\boldsymbol\nu_k.$$

x=(y[m],θ[rad],κ[1/m]) 예, u=(상류 edge[m],가이드 각[rad],실제 이동[m]) 예, m=(하류 edge[m],D_T[N]) 예; A,B,C는 항별 단위가 있는 모델 행렬; w=과정오차, ν=측정오차, b=바이어스. 실제 전극의 행렬 및 불확도: not found. 상태 관측기와 실제 진실 상태를 구별한다.

철강의 Knechtelsdorfer, Baumann, Steinboeck & Kugi (2025), Journal of Process Control 152, 103463은 미측정 롤갭 위치·각도·캠버를 추정하고 입력, 변화율, 위치 한계를 적용한 MPC를 제안했다. 산업 실측으로 검증한 plant model을 이용한 제어 시뮬레이션이며 실제 MPC 공장 배치 검증과 다르다. 데이터 공유 권한 없음. https://doi.org/10.1016/j.jprocont.2025.103463 . Yamamoto, Matsuda, Morishita, Takagi, Horikawa, Yamasaki & Ujikawa (2024), Transactions of the JSME 90, 23-00051도 관측기 기반 strip steering을 연구했다. https://doi.org/10.1299/transjsme.23-00051 . 전이할 것은 숨은 각도 상태·제약 및 관측기이지 철강의 고온 소성 물리가 아니다.

### 3.4 2026년: 폭 방향 열 불균일이 횡운동에 미치는 영향

Sangbin Lee, Junyoung Yun, Youngcheol Jeong & Changwoo Lee (2026), International Journal of Precision Engineering and Manufacturing-Smart Technology 4(2), 95–108, https://doi.org/10.57062/ijpem-st.2026.00038 은 온도 구배를 고려한 PET 건조 횡이동 모델을 평가했다. Fig.9는 180/360/540 N/m, 건조기 온도 80–120°C, 속도 2–8 m/min 조건의 측정/예측 비교. 균일 온도에서는 기존 및 신규 모델 예측이 일치했다. 공개 인덱스 §4, Tables 1–2, Figs.7–9 확인; 원문 직접 열기 cache miss. 전체 시계열 파일과 교정 불확도 not found. https://academic.oup.com/ijpem-st/article/4/2/95/8769230 .

공통 엔진용 축약 구성식(본 보고서 유도):

$$\epsilon_{\rm MD}(x)=\frac{\sigma_{\rm MD}(x)}{E(\Theta(x))}+\int_{\Theta_0}^{\Theta(x)}\alpha_{\rm MD}(u)du+\epsilon_{\rm res}(x),$$
$$T=\int_{-W/2}^{W/2}h(x)\sigma_{\rm MD}(x)dx.$$

σ_MD[Pa], E[Pa], α_MD[1/K], Θ[K 또는 일관된 °C], ε_res 무차원, x,h,W[m]. 작은 캠버와 선형 폭 방향 변형률 분포에서 κ≈±∂ε_MD/∂x[1/m], 부호는 좌표 규약에 따른다. 횡구속·소성·층간 변형·점탄성은 별도 구성식 필요. 실제 전극 E(Θ), α(Θ), ε_res의 검증 범위 not found. 실제 열경계가 있을 때만 건조 모델과 연결하고 일반 상온 권취에 임의의 열 외란을 추가하지 않는다.

## 4. (c) 신규 정량 근거와 실패 창

| 자료·위치 | 관측/시험조건 | 근거 성격·한계 |
|---|---|---|
| Yun et al. 2025 Table 1–2 | CH34P PET 폭 150 mm, 두께 75 μm; 22°C, 인장 gauge 30 mm, E=3.19±0.08 GPa, 항복 109.7±5 MPa, ν=0.37; 5 m/min, T=13.2/26.5/36.7 N, 각도 0.01/0.02/0.03° | 해당 PET 인장시험/9조건. ν의 독립 측정 여부 not found; 전극 급가속·슬립 검증 아님. https://doi.org/10.3390/polym17212907 |
| Lee et al. 2026 Table 1, Fig.9 | PET 150 mm×75 μm, E 2.56 GPa(25°C), 1.82 GPa(100°C), α 2.74×10⁻⁶/K(25°C), 19×10⁻⁶/K(100°C); 180–540 N/m, 건조기 80–120°C, 속도 2–8 m/min | 논문 Fig.2의 채택 물성. 실제 web 온도와 건조기 설정 구분. https://doi.org/10.57062/ijpem-st.2026.00038 |
| Mi et al. 2024 §5.1 | 서보 정격 1.41 N·m, 2.21 A, 최대 8000 rpm; 힘센서 50 N, 정확도 약 0.1%; 샘플 0.5 ms | 장비 사양, 실제 토크 범위 및 소재 물성 아님. 정확도 기준·교정 불확도 not found. https://doi.org/10.1186/s10033-024-01030-8 |
| Gafurov et al. 2024 online/2025 issue, Table 1, Figs.12–13 | 장비 폭 50–300 mm, 장력 1–10 kgf, 속도 최대 200 mm/s. 실험 PET 300 mm×100 μm, 예시 main 3 kgf/rewinder 2 kgf, 50/100/150/200 mm/s | 장비 및 설정조건; 고정 제어 파라미터와 정상 구간. 전체 기동/정지 검증 아님. https://doi.org/10.1007/s10845-024-02488-y |
| Enk & Urban 2022 Tables 5–6 | 인쇄 정상상태 라벨 기준 속도 50–800 m/min, 장력 100–3000 N; 주된 종이/판지 210–240 g/m². GC1 중앙값 폭 743 mm, caliper 0.316 mm | 데이터 라벨과 자재 통계이지 배터리 안전 운영창 아님. https://doi.org/10.14622/Advances_48_2022_21 |
| Kmiecik & Panek 2025 Polymers 17, 2071 | 복합재 압력용기의 섬유 권취 장력 3 N, 80 N의 두 제조군 | 프리스트레스와 구조 응답 비교. 섬유/다발 힘을 전극 전체 장력으로 대입하지 않음. https://doi.org/10.3390/polym17152071 |
| Yanabe & Nagasawa 2021 | 70 또는 80층, 등방 웹·강체 코어·일정 장력 | 계산 조건이지 계측 범위가 아님. https://doi.org/10.1299/transjsme.21-00322 |
| 실제 전극 | μ_s(v,p,T), μ_k(v,p,T), 이방성 강성·접촉강성, 가이드 계수, 손실토크, 내부 압력 및 층간 전단 | 해당 전극 조합의 독립 측정 범위 not found |

Yun과 Lee의 PET 물성 E가 다르다. 재료 로트·온도·측정방법 등이 다를 가능성이 있지만 정확한 이유 not found. 같은 명칭의 소재라도 임의 평균을 사용하지 않는다. 단위 비교 계산: Yun의 T/W=88/176.7/244.7 N/m, 2026 Lee의 180/360/540 N/m에 0.15 m를 곱하면 27/54/81 N. Yun의 E와 단면으로 K_A≈35,888 N. 이는 위 자료에서 유도한 계산일 뿐 새 측정값이나 전극 허용장력 아님. https://doi.org/10.3390/polym17212907 ; https://doi.org/10.57062/ijpem-st.2026.00038 .

### 4.1 독립 식별 순서

제안: (1) 코어·질량·폭·두께 직접 측정, 무부하 가속시험으로 J와 손실, 인장시험으로 K_A, 독립 견인시험으로 마찰 한계 식별, (2) 양단 힘·가이드·edge 동기 교정, 저속 정상상태 횡모델 식별, (3) 여러 반경에서 제어기 대역폭 및 실제 구동기 지연 추정, (4) 다른 롤 및 입력 이력에서 파라미터를 고정하고 평가. 철강의 Ettl, Steinboeck & Kugi (2025), Journal of Manufacturing Processes 151, 372–386은 저차 물리 모델 및 산업 실측 파라미터 최적화·검증을 보고했다. https://doi.org/10.1016/j.jmapro.2025.06.018 (출판사 공개 초록).

가중 최소제곱의 일반화 예(설계 제안):

$$\hat\theta=\arg\min_{\theta\in\Theta}\sum_{r,k}\left[
\frac{(T_{rk}-\hat T_{rk}(\theta))^2}{u_{T,rk}^2}+
\frac{(y_{rk}-\hat y_{rk}(\theta))^2}{u_{y,rk}^2}+
\frac{(R_{rk}-\hat R_{rk}(\theta))^2}{u_{R,rk}^2}\right].$$

θ=물리계수 벡터, Θ=독립시험이 지지하는 범위, r=롤, k=시점, u=각 물리량의 표준불확도(N,m,m). 항은 무차원. 상관 오차에는 공분산 역행렬을 사용한다. 민감도 열이 종속이면 단일 곡선으로 여러 계수를 고유 식별했다고 주장하지 않는다. 온도 구배, 슬립, slack, actuator 포화, 가이드 이동한계, 주름·소성, 비원형 및 내부 이동 모델 미검증은 별도 운영 모드 또는 범위 외다.

## 5. (d) 공개 데이터의 원시 파일·전처리 파일·그림 및 계측 불확도

### 5.1 D-A: 독일 산업용 그라비어 인쇄 MSDIRPP

Tobias Enk & Peter Urban (2022), Advances in Printing and Media Technology XLVIII(VIII), pp.128–138, https://doi.org/10.14622/Advances_48_2022_21 ; 원문 https://jpmtr.org/Advances_48_2022_21.pdf ; 데이터 Tobias Enk (2022), University of Wuppertal, https://doi.org/10.57899/4yjq-h434 ; 직접 저장소 https://publicdata.fdm.uni-wuppertal.de/items/38bed131-9d93-47c5-bbb1-e5e15726fe87 .

2년간 7,608개 공급 롤·43,181 km. 178 m 길이의 기계, 134 m 인쇄부. CC BY 4.0 공개. §2에서 metadata.csv와 각 Roll_ID.csv(예 10001.csv)를 정의한다. 저장소의 Signal_Files.7z.001 등 분할 압축 파일을 확인했다. 원 계측 시스템 100 Hz, 센서별 샘플률 상이. 마지막 값 유지, 센서 위치 지연 보정 후 10 samples/m(0.1 m 공간 간격)로 재표본화. 개별 웹 신장은 미반영. 따라서 원시 시간축의 고속 동역학 데이터로 취급하지 않는다. 원문 Table 2–4의 열 사양:

| 양 | 파일 열(원문 표기) | 검증 용도·결손 |
|---|---|---|
| 길이/속도 | Length [m], [Web_Speed]_L [m/min] | 공간 좌표, 국부 slip 미측정 |
| 공급롤 직경·잔량 | [Roll_UW_Diameter]_L [mm], Roll_UW_Core_Diameter_[mm], [Roll_UW_Rest]_L [m] | 공급 롤 반경 감소; 권취축 반경 아님 |
| 폭/두께 | Web_Width_[mm], Caliper_[mm], [Caliper]_L | metadata −1 결측 유의 |
| 가이드 | [WebGuiding_Motorposition]_L, [WebGuiding_Center]_L, [WebGuiding_Edge1]_L, [WebGuiding_Edge2]_L | 실제 motorposition의 각도/길이 환산 계수 not found |
| edge | [WebEdge_UW]_L, [WebEdge_PU2]_L, [WebEdge_PU7]_L, [WebEdge_PU10]_L, [WebEdge_PU11]_L [mm] | 단일 웹 edge, 전극 층간 overhang 아님 |
| 장력 | [WebTension_UW]_L, [WebTension_InfeedPullUnit]_L, [WebTension_PU7]_L, [WebTension_PU12]_L [N] 등 | 여러 스팬 힘; 좌우 개별 반력 not found |
| 댄서 | [Dancer_UW]_L, [Dancer_RW]_L [%] | 실제 이동거리 교정 not found |
| 정합 | [Reg_PU2_CD]_L 등 MD/CD [mm] | 인쇄 표지 위치 |
| 그룹 | Roll_ID, Batch_Nr, Order_Nr, Material, TimeStamp, Converting | 전체 롤·배치 홀드아웃 |
| τ/ω | Table 2–3의 독립 축토크/각속도 로그 not found | τ/R, 접촉 slip 직접 평가 불가 |

계측 불확도 감사: Table 4 p.133 WGS IR 분해능 0.001 mm, CCD edge 0.005 mm, 두 센서 샘플률 500 Hz. strain gauge 장력·레이저 직경·엔코더의 정량 정확도 및 분해능은 표에서 확인되지 않았다. 500 Hz는 공개 파일의 샘플률이 아니다. 추적 교정, 확장불확도 및 원시 시각 not found. PDF p.133–134를 스크린샷으로도 확인했다. 정상상태 라벨은 200 m 중심창을 이용하고 약 87% 길이를 정상 분류한다(§3.4 Table 5). 미래 신호를 본 라벨을 온라인 입력에 쓰면 누설이다. 센서마다 마지막 값 유지가 있으므로 모든 행을 독립 센서 관측으로 취급하지 않는다. 원문 https://jpmtr.org/Advances_48_2022_21.pdf .

원시 파일 접근 위치는 확인했지만 대용량 압축 전체를 내려받아 개별 롤 신호를 검사하지 않았다. 실측 파일의 모든 행 및 독립 RMSE: not found.

### 5.2 D-B: KIMM의 공개 장력 원자료와 신호 특징

Anton Nailevich Gafurov, Jaeyoung Kim, Inyoung Kim & Taik-Min Lee (online 2024-09-19, issue 2025), Journal of Intelligent Manufacturing 36, 4977–4995, https://doi.org/10.1007/s10845-024-02488-y . 저자 공개 원시 센서/학습 자료와 재구성 결과: https://data.mendeley.com/datasets/gz3rzw6xgf/2 (2024-03-25, https://doi.org/10.17632/gz3rzw6xgf.2 , CC BY 4.0). 레코드 및 논문 Data availability 확인; 동적 목록의 개별 파일명 not found. 파일 다운로드/계산 미실행.

Data collection 절: 고정 PET 300 mm×100 μm, main/rewinder 장력과 속도 설정을 바꾸며 권취 직경·가동 시간을 취득. 각 조건 140 s 중 첫 20 s 안정화, 다음 120 s를 0.1 s 간격으로 기록. 3개 장력 센서의 통계·주파수 및 웹 속도. Fig.5 원 장력과 FFT, Figs.12–13 3 kgf main, 2 kgf rewinder, 속도 50/100/150/200 mm/s에서 원시 신호와 재구성 비교. 1 kgf=9.80665 N(표준중력 환산). 교정된 장력·직경 불확도, 축 토크, edge, 전체 기동~정지 동기 파일 not found. 이 자료는 통계 및 장력 부분 검증에 활용하고 횡정렬 동시 검증에 쓰지 않는다. https://link.springer.com/article/10.1007/s10845-024-02488-y .

### 5.3 D-C~D-G: 그림 공개 사례와 계산의 구분

| 자료 | 공개 위치·실제 관측 | 불확도·원시 파일 |
|---|---|---|
| Yun et al. 2025 | Fig.5(b–d) 좌우 힘과 실측/추정 변위, Fig.6 조건 비교, Fig.7 hunting, Tables 1–5. 정상 이송 | DAQ 2000 Hz, 반복 평균±SD. 교정 확장불확도 not found. Data Availability는 저자 요청, 공개 raw 파일 not found. https://doi.org/10.3390/polym17212907 |
| Mi et al. 2024 | Figs.7–10 실제 권취 추종오차·장력·전압·축속도; Fig.11 외란; Table 2 RMS | 50 N 힘센서, 약 0.1% 정확도 및 0.5 ms 기록. 기준/교정 불확도 및 동기 raw 배열 not found. edge 없음. https://doi.org/10.1186/s10033-024-01030-8 |
| Gafurov et al. 2025 Scientific Reports 15, 24096 | Fig.6 PI 응답, Fig.7 최적화 | 저자 요청 데이터, 공개 raw 및 edge 불확도 not found. https://doi.org/10.1038/s41598-025-09813-2 |
| Lee et al. 2026 IJPEM-ST 4, 95–108 | Figs.7–8 온도, Fig.9 조건별 횡변위 실험/예측 | 공개 전체 사이클 trace·교정 불확도 not found. 인덱스 발췌 확인. https://doi.org/10.57062/ijpem-st.2026.00038 |
| Yanabe & Nagasawa 2021 | 2D FEM 층별 응력·슬립·장력 | 계산 자료, 독립 실험 아님. https://doi.org/10.1299/transjsme.21-00322 |

Yun의 Table 5에서 장력 hunting ±2.7%와 ±6.0% 조건의 평균 변위 상대오차는 각각 1.8%와 4.6%, 각도 상대오차는 5.0%와 8.5%였다. Eq.(15–16)의 상대오차는 측정 평균 변위 또는 설정 각도로 나눈 값이며 시점별 RMSE가 아니다. 해당 조건의 반복 SD는 센서 교정 불확도와 다르다. https://doi.org/10.3390/polym17212907 .

결론: 실제 배터리 권취 전체 사이클에 대해 각 웹의 실제 속도·반경·토크·장력·양쪽 edge 및 교정 불확도가 모두 동기 공개된 자료 not found. 이웃 분야는 장력+edge의 공개 전처리 신호(D-A), 장력 원자료(D-B), 그림/집계(D-C~G)로 나뉜다. 그림 좌표의 수치 디지타이징은 하지 않았다.

## 6. 2021–2026년 동향 — 무엇을 모델에 전이할까

### 6.1 반경별 장력 목표와 실제 추종의 구별

Noh, Jo, M. Kim & C. Lee (2024), Alexandria Engineering Journal 104, 279–291은 코팅 필름 롤의 관성 증가 및 테이퍼 장력 추종 저하를 연구했다. 포물선 테이퍼 대비 최대 장력 오차 약 16.1% 감소 및 최대 반경응력 13.3% 감소를 보고했다. 분모는 비교군의 최대 장력 오차와 최대 반경응력으로 이해하되 본문 직접 접근 403으로 계산 세부·반복수·센서 위치 not found. 초록 근거 https://doi.org/10.1016/j.aej.2024.06.068 .

본 프로젝트의 단순 후보(논문의 정확한 제안식을 재현한 것이 아님):

$$T_{\rm ref}(R)=T_0\left(1-a\frac{R-R_0}{R_f-R_0}\right),\quad R_0\le R\le R_f,\quad0\le a<1.$$

T0[N], R,R0,Rf[m], a 무차원, Rf>R0, a=0 일정 장력 대조군. 목표와 실제 장력, 반경, 층 슬립·최종 overhang을 분리한다. 최적 a의 전극용 공통 값 not found.

Yadav, Yelve, Gries & Tewari (2025), Composites Science and Technology 271, 111340은 필라멘트 권취 장력과 공극·섬유 정렬·기계 성능을 해석·수치·실험적으로 조사했다(초록 확인). https://doi.org/10.1016/j.compscitech.2025.111340 . 장력 이력이 제품 내부 상태로 이어지는 검증 구조만 전이한다. 수지 흐름·섬유 물성은 전극에서 별도다.

### 6.2 강인 제어 및 외란 관측: 외란을 원인으로 단정하지 않는다

Mi et al. (2024) §5의 Eq.(45)는 장력 목표 Tref=10(1−exp(−t)) N(t는 초 단위 수치)를 사용한다. ESOARISE·ARISE·RISE·PID의 실험 비교에서 ESOARISE가 더 좋은 추종을 보고했다. Figs.7–11 및 Table 2가 근거. https://doi.org/10.1186/s10033-024-01030-8 . 실제 배터리의 제어 이득·독립 데이터·슬립 모델로의 전이는 not found.

토크 잔차 예(본 보고서 정의):

$$r_\tau=\tau_{\rm meas}-J\dot\omega-\sum_jr_jT_j-\hat\tau_f.$$

단위 N m. 무슬립 유입 및 다른 항이 교정된 경우에만 해석한다. 외란 관측기의 추정치는 마찰·편심·센서 지연·물성 불일치가 섞여 있을 수 있어 마찰의 독립 측정값이 아니다. 잔차와 그 원인 가설을 분리한다.

### 6.3 ML: 통계 신호 재구성과 같은 시점 예측의 차이

Gafurov et al. (2024 online/2025 issue), Journal of Intelligent Manufacturing 36, 4977–4995는 평균, 표준편차, 주요 주파수, noise 관련 특징을 DNN으로 예측하고 정현파+필터 난수로 장력을 재구성했다. Table 4의 시험 R²는 평균·속도 평균에서 100%인 경우가 있으나 noise 관련 특성은 약 51.9–60.1%였다. 모델 선택에 train/test 양쪽 결과를 고려했다는 설명 때문에 완전히 봉인된 독립 시험과 동일하게 취급하지 않는다. https://doi.org/10.1007/s10845-024-02488-y .

본 엔진의 관측 신호 생성 후보:

$$T_{\rm obs}(t)=T_{\rm phys}(t)+A(R,v)\sin\phi(t)+n(t),\quad
\phi_{k+1}=\phi_k+\omega_k\Delta t_k.$$

A,n[N], φ[rad], ω[rad/s], Δt[s]. 회전 동기 성분이 실제 존재하는지 별도 시험한다. 난수 seed·필터·위상 상태를 저장하여 replay하고, 계측 잡음과 실제 공정 변동을 분리한다. 전극 A, PSD 및 잡음 상관 not found. 평균/주파수가 비슷하다고 실제 시점별 T(t)를 예측한 것은 아니다.

$$R^2=1-\frac{\sum_k(z_k-\hat z_k)^2}{\sum_k(z_k-\bar z)^2}.$$

z=평가 특징, \bar z=평가 집합 평균; 분모가 0이면 N/A. 높은 R²를 물리 상태·제품 정렬의 인증으로 사용하지 않는다.

### 6.4 안전 제약 최적화: BO는 정책이지 물리 구성식이 아니다

Gafurov, Sooyoung Lee, Ali, Irfan, I. Kim & T.-M. Lee (2025), Scientific Reports 15, 24096은 GP/BO로 실제 R2R PI 파라미터를 탐색했다. Fig.6의 빠른 과도 응답과 느린 응답을 비교하고 초기 grid 12개, 총 100개 실험을 수행했다. 해당 설비에서 역적분이득/Kp 비율이 40 미만이면 실험 후보를 거절하는 경험 규칙을 적용했다. 이 비율을 전극 안전 조건으로 복사하지 않는다. https://doi.org/10.1038/s41598-025-09813-2 .

Berkenkamp, Krause & Schoellig (online 2021, issue 2023), Machine Learning 112, 3713–3747은 목적함수와 복수 안전 제약을 분리한 BO 및 상황변수 전이를 쿼드로터에서 실험했다. 초기 안전집합 및 GP의 규칙성 조건이 전제된다. https://doi.org/10.1007/s10994-021-06019-1 . Bombois & Forgione (2022), IEEE CCTA, 예비 공정 모델에서 안전 탐색 제약을 유도하는 시뮬레이션 연구 https://doi.org/10.1109/CCTA49430.2022.9966099 도 참고한다.

본 프로젝트의 비용-품질 최적화 후보(설계 제안):

$$\min_{\mathbf u}J_{\rm cost}=\lambda_E E_{\rm elec}+\lambda_t t_{\rm cycle}
+\lambda_T\frac1{t_f}\int_0^{t_f}\left(\frac{T-T_{\rm ref}}{B_T}\right)^2dt+
\lambda_y\frac1{s_f}\int_0^{s_f}\left(\frac{e_y}{B_y}\right)^2ds.$$

제약: T_min≤T≤T_max, |τ|≤τ_max, |du/dt|≤u_rate,max, 최소 overhang≥제품 하한, g_tr≥0(검증된 무슬립 운영창). 내부 슬립 위험 미식별이면 별도 판정. E_elec[J], t_cycle,t_f[s], s_f[m], T,B_T[N], e_y,B_y[m]; B_T,B_y=사전 제품 허용 반폭, λ_E=비용/J, λ_t=비용/s, λ_T,λ_y=비용. 분모 양수. 실제 전극 단가·제품 한계 not found. 축 기계에너지 ∫τωdt[J]와 전력계 소비량은 구별한다. 계산 범위 밖 또는 결측을 양품으로 처리하지 않는다.

GP 안전 집합의 개념 표현:

$$S_k=\{\mathbf u:\mu_{g_i,k}(\mathbf u)-\sqrt{\beta_k}\sigma_{g_i,k}(\mathbf u)\ge0\quad\forall i\}.$$

g_i≥0=안전여유, μ_g,σ_g는 같은 물리 단위의 사후 평균·표준편차, β_k 무차원. S_k는 모형 기반 신뢰집합이지 실제 장비 안전 인증이 아니다. 물리적 안전 한계·독립 하드리밋을 먼저 설정한다. 시뮬레이터 후보 평가와 물리 장비 탐색을 분리한다. 근거 https://doi.org/10.1007/s10994-021-06019-1 ; https://doi.org/10.1038/s41598-025-09813-2 .

### 6.5 철강 MPC 및 시간스텝의 전이

Yamamoto et al. (2022), Transactions of the JSME 88(915), 22-00097은 제어 입력 이산화로 MPC 최적화 계산을 줄이고 스트립의 회전 움직임 억제 필요성을 시뮬레이션으로 조사했다. https://doi.org/10.1299/transjsme.22-00097 . 공장 단계 이벤트와 물리 substep 및 제어 sample tick을 분리한다. 장력·접촉·횡운동을 내부 적분하고 이벤트의 물리 시각·재료 길이·각도를 기록한다. 단계 평균 장력만으로 길이별 품질을 대체하지 않는다. Mi의 0.5 ms 또는 Gafurov의 0.1 s를 공통 엔진의 고정 스텝으로 무조건 선택하지 말고 수렴과 센서 대역폭에 따라 정한다. https://doi.org/10.1186/s10033-024-01030-8 ; https://doi.org/10.1007/s10845-024-02488-y .

## 7. (e) 사전등록 홀드아웃 검증 계획

### 7.1 H-A: 인쇄 공개 데이터의 실제 롤 홀드아웃(미실행)

| 항목 | 평가 계약 |
|---|---|
| 원본 | MSDIRPP 버전 및 분할 압축 hash 고정, https://doi.org/10.57899/4yjq-h434 |
| 선택 단위 | 전체 Roll_ID 및 Batch_Nr/Order_Nr 그룹. 배치와 주문의 연결 성분을 만들고 마지막 시각 기준 정렬 후 가장 늦은 그룹을 홀드아웃(제안: 최소 20% 롤 포함). metadata 결손은 별도 격리. 실제 그룹수 not found |
| 입력 이력 | 초기 공급롤 직경·코어 직경·caliper·폭, Length와 [Web_Speed]_L; 가이드 실제 motorposition·상류 edge·상류 장력(어떤 출력의 입력인지 선언) |
| H-A1 출력 | 이후 [Roll_UW_Diameter]_L 직경[mm]. 이후 직경은 출력 봉인 |
| H-A2 출력 | 사전 선택 하류 [WebEdge_PU2]_L [mm], 별도 장력 모델이면 [WebTension_PU7]_L [N]. 해당 출력 및 미래 라벨을 입력·상태 보정에 사용하지 않는다 |
| 한계 | 실제 τ,ω,가이드 기하 부족. H-A2는 해당 독립 입력이 충분한 부분 모델 또는 데이터 모델로만 평가. 완전한 장력/슬립 검증 보류 |
| 분모 | 공개 자료는 공간축 0.1 m 격자. 길이 가중 오차; 정지/시간 동역학 검증 제외 |

필드 근거 https://jpmtr.org/Advances_48_2022_21.pdf Tables 2–4. H-A1의 언와인더 직경 후보:

$$\hat D(s)=2\sqrt{R_0^2-h_{\rm eff}(s-s_0)/\pi}.$$

D,R0,s,s0,h_eff[m], 단일 폭·균일 두께. h_eff를 train 롤/독립 두께 자료에서 고정하고 직경 오차를 mm로 산출한다. 코어 이하 또는 음의 제곱근은 실패. 공개 집계값은 읽었으므로 진정한 blind 실험으로 부르지 않고 다른 평가자가 hold-out 파일을 봉인하도록 한다. 개별 롤 실제 입력·출력과 결과 not found.

### 7.2 H-B: PET의 횡정렬·장력 특징 부분검증(미실행)

Yun et al. Table 2의 9조건(5 m/min, 13.2/26.5/36.7 N, 0.01/0.02/0.03°)을 이용한 새 계획. 26.5 N의 두 각도에서 식별 후 다른 시험자가 보관한 13.2 및 36.7 N에서 0.03°의 신규 반복을 평가. 입력은 PET 물성, 실제 각도·속도·OS/DS 힘 이력. 예측은 하류 edge[mm], 각도[° 또는 rad]. 이미 보고된 평균값을 반복 사용하면 blind 아님. §3.2에 3회 반복 설명, §4.2에 5회 반복 평균±SD가 있어 서로 다른 프로토콜의 n을 구별한다. 각 반복의 원시 파일 not found. https://doi.org/10.3390/polym17212907 .

Gafurov 데이터의 별도 전체 회차를 학습 및 평가로 분리한다. 예: 50/100 mm/s 조건에서 모델 고정 후 150/200 mm/s 회차의 120 s 장력 특징을 평가. 출력: 평균 및 SD [N], 주파수 [Hz], 속도 [m/s], 실제 시점별 RMSE는 위상 동기 모형이 있는 경우만. 개별 파일명/hash 및 교정 불확도 not found. https://doi.org/10.1007/s10845-024-02488-y ; https://doi.org/10.17632/gz3rzw6xgf.2 .

### 7.3 H-C: 실제 전극 held-out 전체 사이클의 새 계약(미실행)

기존 M105 H1에 좌우 힘차와 권취 후 내부 층 이동의 측정을 추가한다. 실제 생산 레시피·재료 운전 범위 not found. 아래 시간/입력은 사전등록 연구용 제안이지 생산 운전 권고가 아니다. 교정 롤 A에서 안전한 각 웹 T0,j, v0, 가이드 이동 δg, 목표 반경·길이와 감속 스케줄을 승인한 다음 독립 롤 B의 관측 파일을 봉인한다.

| 구간 | 사전 고정하는 입력 | 예측/독립 관측 |
|---|---|---|
| 0–2 s | 정지→검증된 v0 선형 기동, T0,j 목표, guide 중립 | 실제 T_j, 양쪽 edge, 토크 또는 속도 중 예측 모드 |
| 2–6 s | v0 유지, t=3–4 s에 실제 상류 guide +δg 후 복귀 | D_T, 실제 가이드 입력, 하류 edge |
| 6–10 s | v0, T0,j→aT0,j 선형 목표 변경(a는 안전 범위 내 사전 지정) | T 추종, R 증가, 축 에너지 |
| 이후 | 계획 길이까지 감기, 다른 반경에서 반대 가이드 입력, 사전 감속·절단·정지 | 반경별 T 및 edge, slip 상태 |
| 종료 직후/사전 보존·이송 후 | 실제 외력과 보관 조건, 새 guide 입력 없음 | 같은 층·각도의 최종 edge, laydown 이후 이동 |

위 0–10 s의 수치는 시험설계 예시다. 실제 코어·재료·설비가 지원하는 경우에만 채택하고 Rf/제품 길이에 맞춰 입력 스케줄을 미리 잠근다. B의 초기 상태, 실제 상류 v/T/edge, 실제 guide, 경계모드에 맞춘 실제 축 토크 또는 속도, 온도, 제어기 상태는 입력 파일에 둔다. 출력 파일 T·하류 edge·반경·층별 최종 위치를 별도로 봉인한다. 입력으로 제공한 물리량은 해당 분기의 독립 예측 성능으로 세지 않는다. 무슬립 구간을 우선 시험하고 접촉 경계 시험은 안전한 별도 재료 시험으로 분리한다.

근거는 Wu & Lin의 내부 축방향 이동 https://doi.org/10.1016/j.precisioneng.2023.08.001 ; Yun의 좌우 힘/edge 비교 https://doi.org/10.3390/polym17212907 ; Mi의 실제 장력·축속도·전압 동시 계측 https://doi.org/10.1186/s10033-024-01030-8 . 해당 전극 B의 완전한 실제 입력 이력과 예측 결과 not found.

### 7.4 오차 정의와 사전 공차 선택

e_k=예측−실측, V=사전 규정 유효 관측 집합.

$$\mathrm{RMSE}_{z,s}=\sqrt{\frac{\sum_{k\in V}\Delta s_k e_k^2}{\sum_{k\in V}\Delta s_k}},\quad
\mathrm{RMSE}_{z,t}=\sqrt{\frac{\sum_{k\in V}\Delta t_k e_k^2}{\sum_{k\in V}\Delta t_k}}.$$

Δs[m], Δt[s]. 단위는 z와 같음. e_T[N], e_y/e_D[mm], e_θ[rad 또는 °], e_τ[N m], e_E[J]. bias=가중 부호오차 평균, MaxAE=유효집합 최대 절대오차. 분모 0이면 N/A. 정지는 시간 장력 평가 가능하나 길이 품질 분모에 추가하지 않는다. 각 롤 및 반경 구간별 통계를 제시한다. 상대오차는 사전 양의 기준값으로만 나눈다. 제품의 길이 위반율:

$$f_{\rm bad}=\frac{\sum_i\Delta s_i\,1[\text{최종 해당 층 overhang 위반}]}{\sum_i\Delta s_i},\quad
e_{{\rm move},i}=\hat\delta x_{{\rm internal},i}-\delta x_{{\rm internal},i}^{\rm measured}.$$

f_bad 무차원, 분모는 실제 유효하게 검사된 길이; 결측 길이 비율을 별도 표시한다. e_move[mm]. 100 Hz의 서로 상관된 표본을 독립 반복 수로 세지 않으며 롤·독립 배치 단위의 불확도를 평가한다. 공간 정렬·마스크 근거 https://doi.org/10.14622/Advances_48_2022_21 .

공차 사전 선택 방법(제안, 표준의 강제 비율 아님):
1. 사용 목적을 먼저 고정한다. H-A는 직경/edge 복원용, H-C는 실제 제품 정렬/장력 후보 비교. 도면의 허용 여유 B_y[mm], 관리 반폭 B_T[N], 반경 B_R[mm]를 독립 기준에서 확보. 해당 전극 제품값 not found.
2. 예시 계약: δ_RMS=B/3, δ_max=B/2, δ_bias=B/5. 모두 원단위. 이것은 프로젝트 승인용 위험 예산 예시이며 산업 권취 공차가 아니다.
3. 독립 표준불확도를 출력 단위로 전파: u_c²=u_sensor²+u_input²+u_time²+u_num². 상관 시 공분산 항 추가. 분해능 q의 균일 양자화 오차만 가정하면 u_q=q/sqrt(12); 인쇄 IR 0.001 mm이면 약 0.000289 mm로 계산된다. 이는 양자화 성분일 뿐 전체 교정 정확도가 아니다. 근거 https://doi.org/10.59161/JCGM100-2008E ; q 수치 https://doi.org/10.14622/Advances_48_2022_21 .
4. M의 상계 불확도 U_M에 대해 M+U_M≤δ 통과, M−U_M>δ 실패, 그 외 inconclusive. bias는 절대값 또는 양측 기준. 평가 전에 분석·반복수·불확도 산출법을 고정한다. 측정 불확도가 공차를 분해하지 못하면 판정 유보. 일반 V&V 원칙 https://standards.nasa.gov/node/263 (NASA-STD-7009B 2024).
5. 모델 commit, 데이터 hash, 롤/배치 split, 숨긴 출력, 초기조건, 센서 calibration, 물성 출처, solver step, seed, 결측/범위외 규칙, 판정 계약을 잠근다. 검증 결과를 본 뒤 수정하면 새 홀드아웃을 선택한다.

모든 H-A/H-B/H-C의 실제 수치 결과·독립 합격 여부 not found. 공개 데이터 존재 자체는 검증 통과가 아니다.

## 8. 공통 엔진의 도입 단계와 남은 공백

P0: 기존 보존식에 재료 길이 좌표, 양단 힘 및 edge, 제어기·센서 샘플 및 지연 상태를 연결한다. P1: MSDIRPP 공급 롤 반경과 PET 장력 자료의 부분 검증을 등록한다. P2: 전극 교정 및 별도 레이어 이동 검사를 실시한다. 내부 슬립 이동량을 임의 생성하지 않는다. P3: 물성 및 접촉 검증 후 실제 레시피, 강인 제어, MPC, 제약 BO를 비교한다. P4: 실제 열경계가 있을 때만 건조/열 모델과 횡운동을 결합한다. 위 우선순위는 본 조사 설계 선택이다.

출처 확인 한계: MSDIRPP PDF와 일부 페이지 스크린샷, Gafurov의 JIM·Scientific Reports, Mi 및 SafeOpt 공개 본문을 확인했다. Yun 2025와 Lee 2026은 출판사/PMC/KCI 인덱스에서 본문 발췌·표를 확인했으나 직접 접근 장애가 있었다. Noh 2024, Wu 2023, 철강 및 복합재의 일부 자료는 공개 초록·본문 발췌 범위만 확인했다. 모든 2026년 학회/특허를 망라한 것은 아니다. 대용량 원시 파일을 다운로드하거나 실제 예측 코드 실행 및 수치 오차 계산을 하지 않았다. 완전 동기 전극 신호, 실제 독립 접촉계수·제품 공차·수치 검증 결과는 not found.

## 9. 이 시각이 우리 사례에서 바꾸는 것 → 근거 (최종 표)

| 설계 변경 | 채택 수준 | 출처 URL |
|---|---|---|
| 시간축과 재료 길이축, 센서 위치를 모두 상태로 관리 | 설계 후보 | https://doi.org/10.14622/Advances_48_2022_21 ; https://doi.org/10.57899/4yjq-h434 |
| 장력+edge 공개 MSDIRPP, KIMM 장력 데이터 등록 | 공개 레코드·열 사양 확인, 수치 검증 미실행 | https://doi.org/10.57899/4yjq-h434 ; https://doi.org/10.17632/gz3rzw6xgf.2 |
| 좌우 장력차와 가이드 각도·edge 교차 진단 | PET 실험, 전극 재식별 | https://doi.org/10.3390/polym17212907 |
| 입구 정렬과 권취 후 층 내부 이동 구별 | 전극 슬리팅 실험+FEM; 이동량 미확립 | https://doi.org/10.1016/j.precisioneng.2023.08.001 ; https://doi.org/10.1299/transjsme.21-00322 ; https://doi.org/10.1299/jsmeiip.2023.IIPA-2-6 |
| 반경별 테이퍼 목표와 실제 T, 내부 품질 분리 | 코팅·복합재 결과; 최적 전극 계수 전이 금지 | https://doi.org/10.1016/j.aej.2024.06.068 ; https://doi.org/10.1016/j.compscitech.2025.111340 |
| 폭 방향 온도·잔류변형률의 선택적 연결 | 2026 PET 근거, 전극 열물성 별도 | https://doi.org/10.57062/ijpem-st.2026.00038 |
| 관측기·MPC는 물리 모듈 위의 교체 가능한 제어 정책 | 필라멘트 실험/철강 모델 | https://doi.org/10.1186/s10033-024-01030-8 ; https://doi.org/10.1016/j.jprocont.2025.103463 |
| ML은 통계 신호·잔차 모델로 제한, 시점·제품 예측은 별도 | PET 신호 재구성 | https://doi.org/10.1007/s10845-024-02488-y |
| 제약 BO 탐색은 교정 및 독립 안전창 다음 | R2R·로봇 근거 | https://doi.org/10.1038/s41598-025-09813-2 ; https://doi.org/10.1007/s10994-021-06019-1 |
| 전체 롤·배치 홀드아웃, 원단위 오차와 불확도 기반 사전 공차 | 계약 제안, 실제 판정 not found | https://doi.org/10.14622/Advances_48_2022_21 ; https://doi.org/10.59161/JCGM100-2008E ; https://standards.nasa.gov/node/263 |
