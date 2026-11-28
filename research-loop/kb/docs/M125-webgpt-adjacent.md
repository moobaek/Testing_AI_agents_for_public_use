---
id: M125-webgpt-adjacent
question_id: M125
domain: manufacturing-processes
source: webgpt-adjacent
title: 분사 도장의 층별 전착 효율과 습도막 두께
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SPRAY_PAINTING,SENSOR_PAINT_A,SENSOR_PAINT_B,SENSOR_PAINT_C 행의 공정 모델·실측 연결 한계
---
# M125 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M125 보완 연구 보고서 — 분사 적층·배터리 전극·제약·인쇄·공정제어에서 가져오는 순차 습도막 모델

조사 기준일: 2026-11-29. 범위: 2021–2026년 공개 연구 중심, 필요한 경우 오래된 표준과 기존 M125의 정의만 재사용. 딥리서치 미사용. GitHub master의 기존 보고서 research-loop/results/M125/webgpt.md를 먼저 조회했다(원본 blob SHA 30a8efdbb203a97a195cbb2e9e7704b263706ff4, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M125/webgpt.md ). 기존 보고서의 EPA 시험, ASTM/ISO, 단일 Gaussian 커널, Kubelka–Munk, 기존 THz 자료, 기존 H1/H2 시험을 다시 정리하는 대신 그 모델을 개선하거나 사용 범위를 제한할 수 있는 다른 분야의 일차 연구를 찾았다.

**판정 언어:** [확립] 정의·보존식·명시된 시험에서 직접 관측된 사실, [조건부 근거] 특정 재료·장비·검증 범위의 결과, [일반 실무/설계] 계측 및 구현 권고, [쟁점/미확립] 외삽 또는 검증이 부족한 주장. “not found”는 이번 검색으로 요구 수준의 증거를 확보하지 못했다는 의미이다. 논문에 수치가 등장한다고 실제 엔진의 보정값으로 사용할 수 있는 것은 아니다.

## 0. 결론 — 무엇을 추가하는가

기존 M125의 질량수지·공간 커널·층별 휘발분·광학 모듈은 폐기하지 않는다. 이웃 분야에서 얻는 새 결론은 **보존형 조건부 커널 + 실제 실행 이력 + 공정 안정성 판정 + 독립 광학 관측식 + 사용 목적별 불확도**를 함께 저장해야 한다는 것이다.

| 이웃 분야 | 가장 가치 있는 이전 | 이전 금지 |
|---|---|---|
| 배터리 슬롯다이/롤투롤 | 도막 높이의 평균 물질수지와 결함 없는 운전창을 분리; 상하층 점도비·잔류 용제 상태 기록 | 슬롯다이의 속도·간극·안정창을 자동차 스프레이의 설정값으로 이전 |
| 금속 저온분사 및 열분사 | 이미 형성된 표면을 다음 패스의 입력으로 사용; Gaussian 평균과 잔차 모델의 결합; 등록 좌표의 전후 두께 차와 불확도 | 금속 입자의 부착·변형 기작, 분말/가스 수치, 열분사 상대 오차를 액상 도료에 그대로 사용 |
| 농업 분무 | 비목표 면적당 부착과 전체 전사효율 분모를 구분; 추적자 회수율 교정; 공간별 샘플과 실제 경로 대응 | 물성·방울 젖음·유효 살포 폭을 도장용 계수로 사용 |
| 제약 필름 코팅 | 분사-건조의 상태관측, 물질/에너지수지, 평균과 시편 내·간 변동 분리 | 회전 팬의 노출 확률이나 정제 질량 증가율로 평판 도막 예측 |
| 인쇄·포장 | 투명 상층이 하층 색의 관측을 변화시킬 수 있음; 전후 스펙트럼 별도 측정; 물리 피복률과 광학 피복률 분리 | 인쇄 Yule–Nielsen 계수를 자동차 베이스/클리어 계수로 사용 |
| 통계·제어·적층 제조 검증 | 실측 실행 이력, 교정/검증 분리, 블라인드 시험, 제한된 영역의 예측구간과 외삽 거절 | 높은 R²나 예측구간을 물리 정확도 인증으로 간주 |

근거: Spiegel 등(2024) https://doi.org/10.1007/s11998-023-00877-1 ; Hoffmann 등(2025) https://doi.org/10.1140/epjs/s11734-024-01398-7 ; Ikeuchi 등(2024) https://doi.org/10.1007/s11666-024-01733-3 ; Hudomalj 등(2025) https://doi.org/10.1007/s11666-025-01953-1 ; Perriot 등(2024) https://doi.org/10.1016/j.dib.2024.110366 ; Rodrigues 등(2023) https://doi.org/10.1016/j.compchemeng.2023.108251 ; Dailliez 등(2021) https://doi.org/10.3390/coatings11121465 ; NIST AM Bench https://www.nist.gov/ambench .

**검증 상태:** 새로 찾은 인접 분야 자료는 부분 검증 및 계측 설계의 근거이다. 공개적으로 접근 가능한 동일한 자동차 삼층 부품의 분출량·질량 고형분·개별 층 중량·습막/건막 지도·광학 응답·기기 불확도·동기화 경로를 모두 포함하는 원시 데이터는 여전히 **not found**. 물리 검증을 실행하지 않았으며 새로운 삼층 정확도 합격을 선언하지 않는다.

### 0.1 가정 및 의사결정

- 프라이머 P, 색상 B, 투명 C 순차 액상 분사. 여러 패스와 플래시오프가 있을 수 있으며 각 층의 재료·기판·도장 장비는 독립 매개변수로 관리한다. 초기 기판은 별도 공정 상태이다.
- 물질수지의 질량은 kg, 표면적은 m², 길이는 m(보고용 µm), 시간은 s. 제조 시뮬레이터의 틱은 임의의 간격이며 물류판의 30초 틱을 도장 물리 내부 적분 간격으로 강제하지 않는다.
- 실제 공장 레시피, 점도, 경화 조건, 허용오차 미제공. 아래의 실험 프로토콜 및 합성 수치는 연구 설계이지 장비 조작 지시, 도료 안전조건 또는 산업 공통값이 아니다.
- 공통 엔진에서 각 부품·표면 패치·층의 상태를 저장/복원할 수 있도록 하는 구현안을 선택했다. 원래 공통 엔진의 외부 솔버 연계 및 상태 재현성 목적에 맞지만 기존 코드 또는 실측 데이터는 이 조사에서 수정하지 않았다.

## 1. (a) 계측 경계: 농업의 추적자 수지와 배터리의 공간 이력

### 1.1 실측 입력과 대상 경계

원래 M125의 전사효율 정의를 유지한다. 노즐에서 실제 분출된 혼합 습도료 질량유량 q_m(t) [kg/s], 비휘발 질량분율 w_s(t) [kg/kg], 목표 시편 면적 A [m²]. 공급량에는 반송·퍼지·세척용 용제를 포함하지 않는다. ASTM D5066-91(2023) 및 D5286-25의 정의와 맞는 고형분 전사효율:

$$M_{\mathrm{out},s}=\int_{I_l} q_m(t)w_s(t)\,dt,\qquad
\eta_l=\frac{M_{\mathrm{target},s}}{M_{\mathrm{out},s}}.$$

I_l은 해당 층의 실제 분사 ON 시간 집합, M_target,s는 지정 경화 기준에서 블랭크 보정한 목표 부착 고형분 질량 [kg]. 분모가 0이면 정의하지 않는다. 100η가 % 단위이다. 표준의 공식 설명: https://store.astm.org/d5066-91r23.html ; https://store.astm.org/standards/d5286 . 기존 보고서와 달리 이번에는 측정 경계에 **회수 가능한 위치별 시료·좌표·실행 시간의 동시 기록**을 추가한다.

| 계측 항목 | 실제 기록 방법(권고) | 단위 및 판정 |
|---|---|---|
| q_m(t) | 혼합/희석 후 포집 용기 전후 중량과 시간; 유량 센서 교정, trigger와 시간 정합 | kg/s; 탱크 순환량과 노즐 토출량 구분 |
| w_s | 같은 배치 as-applied 시료의 빈 용기 m0, 습질량 m1, 지정 건조 m2; (m2−m0)/(m1−m0) | kg/kg; 열이력·조성 명시; 용제별 휘발 거동은 별도 |
| η_s | 부품/대응 시험판의 건조 질량 차에서 블랭크 열이력 보정 후 분출 고형분으로 나눔 | kg/kg; 총 미부착량과 실제 배기량 구별 |
| p, W, O | 실제 경로의 인접 중심선 거리 p와 동일 조건의 횡단 프로파일 폭 W(예: FWHM) | m, m, O=1−p/W; 정의가 같은 W일 때만 비교 |
| r(t), u(t) | 로봇 encoder/TCP, 분사 trigger·실제 유량·거리·각도·속도·공기 유량·압력·회전·전압의 시간 정합 | m, rad, m/s, Pa, m³/s(기준 상태 명시), rad/s, V |
| T, RH, air | 표면 온도, 부스/입출구 온습도, 공기 흐름; 플래시오프·경화 구간의 이력 | K, 상대습도 0–1, m/s 또는 kg 건조공기/s |
| h_w,l, h_d,l | 습막 지정시각 및 경화 후 대응 패치 두께; 이전층과 현재층 위치 정합, 독립 단면 또는 단계별 시편 | m 또는 µm; 실제 층과 총 두께 구분 |
| R_l(λ,g) | 코팅 전/후의 같은 위치·광학 기하 g·조명, 흑백 차트 및 색상 패널 | 반사율 0–1; λ [nm], 기하 g와 기준 백색 명시 |

표의 기존 재료/두께 측정 정의의 근거: https://www.iso.org/standard/73848.html ; https://www.iso.org/standard/71583.html ; https://store.astm.org/standards/d5286 . 새 공간·경로 계측 설계의 근거: https://doi.org/10.1007/s11666-025-01953-1 ; https://doi.org/10.1016/j.jmapro.2026.07.064 ; https://doi.org/10.3390/coatings11121465 . 표는 제안하는 관측 계약이지 특정 센서의 성능 인증이 아니다.

### 1.2 농업 분무 — 손실의 위치별 관측과 회수율

Perriot, Pasquier, Hudebine 등(2024), Data in Brief 54, 110366, “Spray drift in field crops…”, https://doi.org/10.1016/j.dib.2024.110366 . 2021–2022년 밀 포장 시험에서 개별 수집기 3,792개를 분석하고, 접시·PVC 와이어·면직물에 대한 침착을 구분했다. 데이터 논문의 §Data Description과 Figs.12–13은 추적자의 회수 문제를 구분한다. 원시 저장소: https://doi.org/10.57745/Z8OJ3A ; 공개 논문: https://pmc.ncbi.nlm.nih.gov/articles/PMC11016980/ . 2022년 면직물의 Sulforhodamine B 추출률은 90% 초과였지만 2021년 다른 추적자 자료는 주의가 필요하다고 보고했다. 이 회수율은 해당 추적자-직물 시험 조건의 값일 뿐 도료 고형분 회수율이 아니다.

이 논문의 면적 정규화 지표에서 차용하는 식:

$$D_i=100\frac{m_{\mathrm{rec},i}/A_i}{M_{\mathrm{applied}}/A_{\mathrm{ref}}}.$$

D_i는 %, m_rec,i [kg]는 수집기에서 회수한 추적자 질량, A_i [m²]는 수집기 면적, M_applied [kg]는 기준 구역에 분출한 추적자, A_ref [m²]는 기준 살포 면적이다. D_i는 국소 상대 선량이지 전체 전사효율이 아니다. 도장용 권고 관측식을 만들면, 블랭크 농도 C_0 [kg/m³], 추출액 농도 C_i [kg/m³], 추출 부피 V_i [m³], 독립 spike-recovery 시험으로 추정한 회수율 r_i [0–1]에 대해

$$\widehat m_i=\frac{(C_i-C_0)V_i}{r_i},\quad
\widehat b_i=\frac{\widehat m_i}{A_i},\qquad r_i>0.$$

형광 또는 비반응성 추적자의 분사-경화 동안 보존 여부·도료 성능 교란 여부는 별도 확인한다. 추적자가 도료 비휘발분을 대표하는 비례계수는 **not found**. 실제 도료는 중량법을 우선하고, 위치별 이탈을 조사하는 보조법으로만 추적자를 고려한다.

수집기들이 면적 전체를 대표하고 공간별 면적 가중치 a_i [m²]가 정해진 경우에만 \(\sum_i a_i\widehat b_i\)를 총 미부착 질량 추정에 쓴다. 몇 개의 작은 수집기 측정값을 단순히 합해 부스 전체 배출 질량이라고 표시하지 않는다. 이 구분은 보존식에 따른 설계 판단이다.

### 1.3 롤투롤 — 좌표 기반 지연 정합

전극은 이동 소재라 여러 센서의 물리 위치가 다르다. 2024년 Batteries & Supercaps 논문 “Efficient Analysis of Interdependencies in Electrode Manufacturing Through Joint Application of Design of Experiments and Explainable Machine Learning” (DOI https://doi.org/10.1002/batt.202300457 )은 약 6 m에 걸친 센서 위치와 코팅 속도를 이용하여 코팅 간극·습/건 면적당 질량·오프라인 두께를 정합했다. 공개 원문에서 확인된 분석은 단일 코일 13개 설정 및 평균 34개 데이터점에 관한 것이다. 저자 전체 명단은 이번 접근 결과에서 확인하지 못함: not found; 따라서 세부 수치의 주요 근거보다는 공간 정합의 보조 근거로 사용한다.

도장 라인에서의 제안: 부품 ID, 표면 좌표와 작업기준 시각을 기준으로 센서의 관측을 연결한다. 이동 컨베이어의 속도 v_c(t) [m/s], 센서 간 거리 L [m]라면 같은 재료 지점의 시각 차는 \(\int_{t_1}^{t_2}v_c(t)dt=L\)의 해로 계산한다. 속도가 변하면 일정 지연 L/v_c로 고정하지 않는다. 부품이 회전/정지하면 pose 기록으로 대응한다. 이 정합이 없으면 프라이머 시점의 질량을 베이스 시점의 도막에 잘못 회귀할 수 있다는 것은 데이터 연결 구조에서 도출되는 위험이다.

## 2. (b) 물리 모형: 기존 M125에서 추가할 축약 상태와 수식

### 2.1 이웃 분야의 핵심: 질량 높이와 공정 성공을 구분

배터리 전극 슬롯다이의 이상적인 평균 습막은, 손실 없는 정상 상태에서 Q [m³/s], 유효 폭 b [m], 기판 속도 v [m/s]로

$$h_w=\frac{Q}{bv},\qquad L_s=\frac{w_s\rho_l Q}{bv}.$$

h_w [m], L_s [kg/m²], ρ_l [kg/m³]. 이는 체적/질량 보존으로 유도된다. 그러나 동일한 Q/(bv)가 안정한 막 형성을 의미하지 않는다. Spiegel, Hoffmann, Klemens, Scharfer & Schabel(2024), Journal of Coatings Technology and Research 21, 493–505, https://doi.org/10.1007/s11998-023-00877-1 의 Figs.5,7–9는 실측 결함과 안정 운전창을 별도로 다룬다. 전기분무 도장에 이 공식을 장비 모델로 그대로 넣지 않고, 공통의 면적당 공급량 정규화 및 안정 상태 판정만 이전한다.

제안: 모델 출력에 연속 두께와 별도로 상태 flag를 둔다.

- supported: 독립 실험으로 정한 재료·형상·운전 조합 안에서 결과 계산.
- suspect: 조건은 경계 부근 또는 계측 품질 부족; 예측 및 경고만 허용.
- unsupported: 실증 영역 밖 또는 유효성 실패(예: 젖은 층 혼합으로 독립 층 정의 소멸); 적합한 별도 모델 또는 실험 요구.

이 분류는 엔진의 정책이며 허용 범위나 상태 전이 확률 자체는 아직 not found. 정상 두께를 계산했다고 결함 없음으로 자동 처리하지 않는다.

### 2.2 공간 패스: 제약된 잔차 보정

Ikeuchi, Vargas-Uscategui, Wu & King(2024), Journal of Thermal Spray Technology 33, 530–539, https://doi.org/10.1007/s11666-024-01733-3 는 인접한 두 저온분사 트랙에서 기존 표면의 구분과 노즐-표면 위치 정보를 반영하여 Gaussian 합성 평균함수를 둔 Gaussian process regression(GPR)을 비교했다. 단순 합성이 중첩 영역을 과소·과대 추정하는 사례가 있고, 해당 논문의 Table 2에서는 제안법이 curve-fitted Gaussian 대비 MAPE 73.7%, MXAPE 64.1% 상대 감소를 보였다. 이 연구는 금속 Ti 두 번째 트랙에 관한 결과이지 자동차 다층 액상의 오차 감소 보증이 아니다.

기존 커널의 선형 중첩을 그대로 쓰는 것이 1차 기본값이다. 다만 보정은 두께에 독립적으로 더하는 unconstrained GP가 아니라, **공급 질량이 배분되는 확률/분율에 적용**하는 다음 구조를 제안한다. 시간 스텝 k에서 분사 고형분

$$B_{lk}=\int_{t_k}^{t_{k+1}} q_{m,l}(t)w_{s,l}(t)dt \quad[\mathrm{kg}].$$

패치 j의 이전 층/동일 층 상태와 현재 위치의 입력 벡터를

$$z_{jlk}=(d_j,\theta_j,v,\mu_l(\dot\gamma,T),T,RH,s_{\mathrm{under}},\chi_{\mathrm{wet}},\tau_{\mathrm{flash}},O,\ldots)$$

로 한다. d_j [m], θ_j [rad], v [m/s], μ [Pa·s]는 지정 전단율 \(\dot\gamma\) [s⁻¹] 및 온도 T [K]에서 측정한 점도, RH 무차원, s_under는 기존 표면/재료/거칠기 등 명목 또는 계측 변수, χ_wet은 하층 습윤 상태의 분류 또는 잔류 용제비, τ_flash [s], O=1−p/W.

현재 목표에서의 기준 공간 분율 f_j≥0, Σ_j f_j≤1을 갖는 교정 커널을 사용한다. 목표 밖의 고형분은 f_0=1−Σ_j f_j로 표시한다. 여러 부품이 동시에 있으면 모든 목표 패치를 하나의 분할로 묶는다. 별도의 non-stick 보정이 이미 η에 들어 있다면 동일 손실을 또 곱하지 않는다.

보정의 한 구현은 기준 분율 p_j^0=η_ref f_j 및 p_0^0=1−Σ_j p_j^0를 가진 확률 벡터에 대해

$$p_{jlk}=\frac{p_j^0\exp(r_j(z_{jlk}))}
{\sum_{i=0}^{J}p_i^0\exp(r_i(z_{ilk}))},\qquad
\Delta S_{jlk}=B_{lk}p_{jlk},\quad \Delta M_{\rm miss,s}=B_{lk}p_{0lk}.$$

p는 무차원, S는 kg, r는 무차원의 회귀 잔차, j=0은 목표 이탈. 전부 가려진 패치 등 물리적으로 p_j^0=0인 지점은 잔차만으로 질량을 생성하지 못하게 한다. 새 경로의 가시성 자체가 바뀌면 기준 커널을 재계산한다. r=0이면 기준 모형으로 돌아온다. 스텝에서 Σ_j≥0 ΔS_j+ΔM_miss=B가 성립한다. 여기서는 한 스텝 내 입력을 대표값으로 처리했으므로 빠른 trigger나 속도 변화는 하위 구간 적분으로 처리한다.

GP 후보: \(r_j(z)\sim GP(0,k(z,z'))\). 모든 z를 물리 단위에서 무차원으로 표준화하고 길이척도 \(\ell_d>0\)에 대해 \(D=\sqrt{\sum_d((z_d-z'_d)/\ell_d)^2}\), \(k=\sigma_r^2(1+\sqrt3D)e^{-\sqrt3D}\) (Matérn 3/2). σ_r, \(\ell_d\)는 보정군으로만 정한다. 이러한 수식 선택은 위 금속 연구의 물리 평균+잔차 개념을 **질량 보존과 음수 두께 금지**에 맞게 변경한 본 보고서 제안이다. 논문이 softmax 분배나 자동차 액상 도료를 검증한 것은 아니다. 액상 도장에 적용한 GP 잔차의 계수와 독립 개선량: not found.

식의 선택 이유: 단순 잔차 h=h0+δh는 독립 패치에서 음수 두께 또는 공급량보다 큰 막 질량을 생성할 수 있다. 공간 분율만 수정하는 변형으로 총 질량을 고정할 수도 있고, 위와 같이 목표 이탈까지 포함해 η를 수정할 수도 있다. 실제 η를 독립 중량법으로 얻었다면 p_j=η_part·softmax_j(log f_j+r_j)로 목표 내부 배분만 수정한다. 두 경우의 모델 revision을 다르게 한다.

### 2.3 2025–2026년: 실제 운동과 다봉 커널

Hudomalj, Aschwanden, Weiss, Nabavi & Wegener(2025), Journal of Thermal Spray Technology 34, 893–901, https://doi.org/10.1007/s11666-025-01953-1 의 Figs.3–4에는 두 분말 주입기를 사용한 열분사 비대칭 트랙과 보정 전후 지도가 나온다. 단일 대칭 Gaussian 대신 두 성분을 썼고 해당 보정 지도 fit RMSE는 3.8 µm였다. Fig.5의 평판 전체 막은 실측 전체 막과의 독립 비교가 아니라 계산한 합성 예측이다.

액상 도료용 커널 후보는 다음과 같이 증가시킨다(정규화는 직접 유도):

$$K(x)=\sum_{a=1}^{n_G}\pi_aG_a(x;\mu_a,\Sigma_a),\qquad \pi_a\ge0,\ \sum_a\pi_a=1.$$

x [m], \(\mu_a\) [m], \(\Sigma_a\) [m²], 2차원 G_a 및 K [m⁻²], π_a 무차원. 도료/장비의 단일·다봉 여부는 실측으로 결정. 단순 모델 대비 독립 시편의 오차가 개선되지 않으면 n_G를 늘리지 않는다.

Vaidya, Amir, Dokania, Muftu, Padir & Ozdemir(2026), Journal of Manufacturing Processes 174, 844–860, https://doi.org/10.1016/j.jmapro.2026.07.064 는 nominal, robot simulator 및 실제 로봇 운동을 구별한 cold spray hardware-in-the-loop 연구이다. 공개 초록에 따르면 25/50/100 mm/s, 1/3/5 패스의 운동 시험에서 실제 운동과 시뮬레이션 운동을 각각 동일 적층 모델에 넣었을 때 예측 높이 RMSE 평균은 0.032 mm였다. 100 mm/s 조건의 반환부 과다 적층 예측은 공칭보다 최대 50% 높았다. **이 논문 자체에서는 물리적 분사 적층을 하지 않았다.** 실제 도막 오차로 읽으면 안 된다. 원문 페이지 직접 열람은 403으로 제한되어 초록의 명시된 조건만 인용했다.

도장 엔진은 다음처럼 명령과 실행을 구분한다.

$$\Delta S_j=\int_{t_k}^{t_{k+1}}\eta(t)q_m^{\rm act}(t)w_s(t)f_j(r^{\rm act}(t),u(t))dt.$$

기록값 r_act(t)와 q_act(t) 우선. 수신이 불가능할 때만 명령으로부터 아래의 1차 응답 모형을 선택적으로 사용한다(제안).

$$\tau_q\dot q^{\rm act}+q^{\rm act}=q_{\rm cmd},\qquad
q^{\rm act}(t+\Delta t)=q_{\rm cmd}+(q^{\rm act}(t)-q_{\rm cmd})e^{-\Delta t/\tau_q}.$$

τ_q [s]는 실제 포집/센서 step response로 independently estimate. 식은 일정 명령 구간의 해이다. trigger OFF 후 tail은 실제 유량이 0이 될 때까지 경계 내 적분하거나 퍼지로 분리한다. 같은 패스 길이에서도 가감속에 따른 체류 차가 있으므로 일정 q/v 근사를 코너에 쓰지 않는다. 하위 시간 스텝은 제안상 \(v_{\max}\Delta t_{\rm sub}\le c\min(W,p,\Delta x)\), c는 수렴 시험에서 정할 무차원 상수, Δx는 패치 대표 크기 [m]. 제조 이벤트 전체를 미세 시간으로 진행할 필요 없이 해당 분사 구간만 서브스텝한다. 도료별 τ_q·수렴 허용 c의 공개 독립 값: not found.

### 2.4 입자 방식은 언제 쓰는가 — 2026년 공정 시뮬레이션과 게임 엔진 접점

Gong & Wang (弓馨玥, 王国磊, 2026), Journal of Tsinghua University (Science and Technology) 66(8), 1644–1654, https://doi.org/10.16511/j.cnki.qhdxxb.2026.28.019 ; 중국어 페이지 https://jst.tsinghuajournals.com/CN/10.16511/j.cnki.qhdxxb.2026.28.019 ; 영어 검색 노출 원문 https://jst.tsinghuajournals.com/EN/10.16511/j.cnki.qhdxxb.2026.28.019 . Unity의 입자 충돌과 표면 격자 누적으로 로봇 스프레이 두께를 축약했다. Table 7에서 평판 실험 3조건의 평균 상대오차 3.76–11.60%, 위치별 RMSE 1.041–2.375 µm를 보고한다. Table 5의 계산 시간은 해당 구성의 12–85 s이며 비교 CFD와 영역/하드웨어가 다르다. 보정 TE를 사용했고 보편적인 독립 검증 분리 및 삼층 wet-on-wet 증거는 확보하지 못했다. 저널 직접 열기에는 캐시 오류가 있었으나 검색 반환된 저널 본문/표와 SciOpen 초록(https://www.sciopen.com/article/10.16511/j.cnki.qhdxxb.2026.28.019 )을 대조했다.

실행 구조 제안: 기본 패치 적분 모델은 결정론적이다. 복잡한 CAD의 가려짐 또는 커널 재생성이 필요하면 입자/광선 기반 샘플로 f_j를 추정하되, 계산입자 N개가 실제 방울 N개를 뜻하지 않도록 한다. 같은 가중치 w=B/N [kg]의 독립 표본에서 목표 j에 떨어진 수 n_j로 p_j=n_j/N, M_j=Bp_j. 가중치가 다르면 \(p_j=\sum_{i\to j}w_i/\sum_iw_i\). 이탈도 동일하게 기록. 단순 독립 표본의 이항 근사 \(\mathrm{SE}(\hat p_j)=\sqrt{p_j(1-p_j)/N}\); 복합 가중치/상관 경로에서는 반복 seed로 실제 분산을 추정한다. 이는 수치 샘플링 오차이지 물리 모델 불확도가 아니다.

입자 수·격자 정련·경로 적분 오차가 작아도 실제 젖음, 재비산, 정전기, 혼합 물리를 재현했다는 뜻은 아니다. GPU/Unity 결과로 우리 TS 또는 공통 엔진의 실행 시간을 예측하지 않는다. 권고: 후보 경로 탐색에는 패치 커널, 난해한 형상의 오프라인 교정에 입자 모델, 측정이 없거나 난해한 계면은 unsupported. 같은 모델의 두 해상도 비교와 실측 비교를 별도 시험으로 둔다.

### 2.5 제약(製藥) 코팅에서 배우는 플래시오프의 상태관측

Rodrigues, Duchesne, Poulin & Lapointe-Garant(2023), Computers & Chemical Engineering 174, 108251, https://doi.org/10.1016/j.compchemeng.2023.108251 는 정제 팬 코팅의 실시간 제어를 위해 질량/에너지수지 축약 모형을 보정했다. 공개 초록은 출구 기체 및 정제층 온도 오차 2°C 미만, 출구 상대습도 오차 2% 미만으로 보고한다(원문 전체 열기 403/429, %의 정확한 오차 정의와 개별 시계열/기기 불확도는 not found). 2024년 Rodrigues, Poulin, Duchesne & Lapointe-Garant, Computers & Chemical Engineering, Article 108741(2024년 8월). 권호 번호는 이번 검색에서 확인하지 못해 not found로 둔다. https://doi.org/10.1016/j.compchemeng.2024.108741 . 출구 온습도를 입구 온도/분사율로 제어하는 PI 전략은 시뮬레이터에서 검증된 것이며 자동차의 실제 현장 폐루프 결과가 아니다.

제안 축약 상태는 패치 및 층마다 비휘발 고형분 S_l [kg], 휘발분 종별 V_l,a [kg], 표면 온도 T_l [K]. 기존 M125의 1차 증발을 일반화하되 불필요한 파라미터를 늘리지 않는다.

$$\dot V_{l,a}=J_{l,a}-E_{l,a}+\sum_{b\in{\rm adj}(l)}F_{b\to l,a},\qquad F_{b\to l,a}=-F_{l\to b,a}.$$

J,E,F [kg/s]. 건조 공기 질량유량 G_da [kg 건조공기/s], 절대 습도비 X_in,X_out [kg 수증기/kg 건조공기], 부스 내 수증기 M_air,w [kg], 수분 응축·제습 제거 R_w [kg/s]라면

$$\sum_l E_{l,w}+\dot m_{\rm other,w}=G_{\rm da}(X_{\rm out}-X_{\rm in})+\frac{dM_{\rm air,w}}{dt}+R_w.$$

\(\dot m_{\rm other,w}\)는 도장 중 비행 증발·부스 기타 공급 등 부품 밖 수분 기여. 항들이 독립적으로 관측되지 않으면 출구 습도로 특정 층의 증발률을 식별할 수 없다. 유기용제는 해당 종의 센서·물질수지로 별도 관리한다. 회수/배기 체적 유량 자체를 부품 건조율로 해석하지 않는다.

열 수지는 예시로 \(C_T\dot T=H(T_{\rm air}-T)-\sum_a L_a E_a+\dot Q_{\rm other}\). C_T [J/K], H [W/K], L_a [J/kg], \(\dot Q_{\rm other}\) [W]. 기존 공통 열/건조 엔진을 사용하고 층 간 열접촉 상태가 필요한 경우만 분리. 제약 분야에서의 에너지-질량수지 실시간 모델 구조를 차용한 설계이지 위 논문에서 자동차 계수나 이 정확한 방정식을 인증한 것이 아니다. 자동차의 H, L_a, E_a(u) 및 층별 E 분리 측정 범위: not found.

잔류 휘발분 총량과 두께를 계측할 수 없으면 다음 layer_start 조건의 검증은 보류한다. 실제 각 층에 맞는 플래시 종료 조건을 \(V_l/(S_l+V_l)\le \phi_l^{\max}\) 및 표면 온도/시간 범위로 정할 수 있으나 임계치 자체는 자료로 정해야 한다(not found).

### 2.6 하층과의 상호작용: 배터리 다층의 교훈

Hoffmann, Klemens, Raupp, Hanske, Lawrenz, Machate, Scharfer & Schabel (2025, 2024-11-26 온라인), European Physical Journal Special Topics 234, 3065–3076, https://doi.org/10.1140/epjs/s11734-024-01398-7 의 동시 2층 슬롯다이 시험은 서로 다른 전단 의존 점도를 가진 프라이머와 전극 슬러리의 안정 영역이 다름을 보인다. 한 조합은 시험한 5–50 m/min에서 안정 영역을 얻었고 다른 조합은 40 m/min 초과에서만 안정 영역이 나타났다고 보고했다. Fig.4는 점도 곡선, Figs.7–10은 안정/불안정 상태의 관측을 제공한다. 이 결과는 **층간 점도비와 속도 조건을 무시해도 된다는 가정에 대한 이웃 분야의 반례**이다. 동시 슬롯다이는 순차 스프레이와 유동 경계가 달라 그 임계값을 옮길 수 없다.

권고 진단 변수(실제 전이 임계치 미확립):

$$R_\mu=\frac{\mu_{\rm top}(\dot\gamma,T)}{\mu_{\rm bottom}(\dot\gamma,T)},\quad
Ca=\frac{\mu U}{\gamma},\quad We=\frac{\rho U^2L}{\gamma},\quad
Bo=\frac{\Delta\rho g L^2}{\gamma}.$$

R_μ, Ca, We, Bo 무차원; U [m/s]는 해당 현상의 대표 상대속도(방울 충돌과 도막 전단을 섞지 않음), L [m]는 지정 대표 길이, γ [N/m] 표면장력 또는 지정 계면장력, μ [Pa·s], ρ, Δρ [kg/m³], g [m/s²]. 슬롯다이에서의 Ca 및 점도비 논의는 https://doi.org/10.1007/s11998-023-00877-1 ; https://doi.org/10.1140/epjs/s11734-024-01398-7 . We·Bo를 자동차의 별도 위험 feature로 추가하는 것은 무차원화 기반 설계 제안이다. 어떤 값을 넘으면 도막이 혼합·흘러내린다는 범용 임계치: not found.

최소 옵션: 하층의 잔류 용제 분율, 플래시 시간, 재료 쌍 ID를 저장하고 그 조합이 교정된 경우만 독립 층을 허용한다. 보다 확장된 옵션으로 비휘발분 종별 조성 \(\mathbf S_l\) 및 층간 교환 F를 두되, 대칭 부호의 flux로 질량 보존한다. 실제 색 안료나 바인더가 이동할 때 원산 층 ID와 물리적 위치의 층 ID를 구분한다. F의 측정/보정이 없으면 0으로 두는 정상 기준 가정 또는 unsupported 중 하나를 명시적으로 선택한다. 계면 이동·광학 혼합 계수의 실제 자동차 데이터: not found.

## 3. (b) 광학 피복: 인쇄 및 제약 광학계측의 새로운 반례

### 3.1 세 가지 양을 분리

물리적 연속막 면적률 \(C_l^A=\sum_j A_j I(h_{d,j,l}\ge h_{\rm cont,l})/\sum_j A_j\), 흑백 차트의 광학 대비비 \(CR_l=Y_{\rm black,l}/Y_{\rm white,l}\), 최종 스택 색차 ΔE 등을 서로 다른 관측으로 둔다. h_cont,l [m]는 미세한 실제 연속막/결함 관측을 통해 정할 임계값이며 단순 두께 기준을 쓰면 이는 기하학적 대용 지표일 뿐 실제 무핀홀 면적을 보장하지 않는다. Y는 동일 조명 및 광학 기하에서 측정하는 반사 관련 명도 성분이며 분모가 양수일 때만 CR 정의. 차트 정의의 기존 근거 https://www.iso.org/standard/70902.html ; https://store.astm.org/d2805-11r23.html . 층별 h_cont 및 제품 승인 CR 기준은 not found.

P: 기판 차이를 가리는 능력, 부착/방청 등 실제 프라이머 기능을 구분. B: 프라이머를 기준으로 목표 색과 은폐. C: 투명층 두께·광택/투과·최종 스택 반사율 변화; 클리어에 CR≈1을 요구해 불투명 막으로 취급하지 않는다.

### 3.2 인쇄: 투명 상층이 피복률 추정까지 바꾼다

Dailliez, Hébert, Blayo, Chagas & Fournel(2021), Coatings 11(12), 1465, https://doi.org/10.3390/coatings11121465 ; 저널 HTML https://www.mdpi.com/2079-6412/11/12/1465 . 명목 피복 0.5인 magenta 라인 인쇄에 투명 바니시 1–3회 도포하여 측정한 결과, Table 1의 fitted Yule–Nielsen n은 무도포 1.01–1.03, 3회 도포 2.29–2.79였다. Table 2에서 3회 도포의 spectral reflectance RMSE는 선형 Neugebauer 0.065–0.073, 적합 n을 사용한 Yule–Nielsen 0.004–0.008이었다. 동일 계수로 모든 조건을 사전 예측한 오차라고 해석하지 않는다. §5.1은 CM-2600d, di:8° 기하, 400–730 nm의 10 nm 간격, 반복 반사율 측정을 기술한다. 계측 확장불확도: not found. 저널 본문 열기 제한(429) 때문에 검색에서 반환된 원문 §5와 Tables 1–2에 한정했다.

Dailliez, Hébert, Chagas, Fournel & Blayo(2022), Journal of Imaging 8(9), 243, https://doi.org/10.3390/jimaging8090243 ; https://www.mdpi.com/2313-433X/8/9/243 는 다분광 현미경을 이용한 코팅 전후 관측으로 이 문제를 공간적으로 확장했다. 전/후 스펙트럼, 두께, 공간 패턴을 함께 기록하는 방법의 근거이다.

인쇄의 간단한 면적 혼합식(위 논문과 비교할 수 있도록 정의):

$$R_{\rm mix}(\lambda)=\left[\sum_i a_iR_i(\lambda)^{1/n}\right]^n,\qquad a_i\ge0,\quad \sum_i a_i=1.$$

R_i, R_mix는 0–1의 분광 반사율, a_i는 해당 색 패치 면적 분율, n>0 무차원 경험계수. n=1이면 선형 면적 혼합. 2색의 선형 혼합에서 apparent coverage는

$$\widehat a=\frac{R_{\rm obs}-R_{\rm background}}{R_{\rm covered}-R_{\rm background}}.$$

분모가 작으면 불안정하다. 도장 후 상층의 광학 효과가 변한 경우 이전 R_i로 \(\widehat a\)를 역산하면 실제 면적이 변하지 않았어도 결과가 달라진다. 이는 식의 직접적인 결과이며 위 인쇄 실험은 그러한 상황의 실증 사례다. 자동차 바니시의 n 값, 금속성 안료의 다각 반사 계수는 not found. 따라서 이 식은 검증 시 **혼합 화소 및 관측기 모델**의 후보일 뿐 실제 안료 층의 광학 전달 법칙을 대체하지 않는다.

### 3.3 광학 스택 모델 구현 제안

기존 불투명층 K–M 등은 검증된 경우 유지한다. 투명층은 단순히 색이 없다고 생략하지 않고, 하층 반사율 R_b, 유효 투과 T_c, 앞/뒤 유효 반사 R_f,R_r가 주어진 제한적 비간섭 광학 모델을 다음처럼 쓸 수 있다.

$$R_{\rm stack}(\lambda,g)=R_f+\frac{T_{\downarrow}T_{\uparrow}R_b}{1-R_rR_b}.$$

각 값은 파장 λ 및 측정 기하 g의 함수이고 무차원이다. 독립적이며 동일한 유효 방향 모드로 되돌아오는 반사의 기하급수 \(\sum_{n\ge0}(R_rR_b)^n\)에서 유도한 제안식. \(R_rR_b<1\), 수동 광학 에너지 보존, 상호 일관된 경계 기준을 요구한다. 예컨대 동일 방향 모드에서 유효 반사·투과의 합이 1을 넘지 않도록 파라미터화한다. 순방향 투과 T_down과 역방향 T_up은 동일하다고 가정하지 않는다. 균질 흡수 경로의 단순 예로 \(T_\downarrow=T_{\rm interface}\exp(-\alpha h_c/\cos\theta_c)\), α [m⁻¹], h_c [m], θ_c 내부 광선 각 [rad]. 반사·굴절·산란이 있는 자동차 스택에서 이 하나의 스칼라가 충분한지는 미확립이다. 방향성 효과, 금속 플레이트, 간섭, 거칠기 및 빛의 횡방향 전파가 중요하면 다각 또는 공간 광학 모듈로 승격. 이 제안의 물리적 동기는 위 인쇄의 투명층 연구이며 실제 자동차 계수 및 적합 범위는 not found.

색차는 제품의 승인 조명·측정 기하·색공간을 고정하고 예를 들어 CIELAB의 단순 지표 \(\Delta E_{ab}^*=\sqrt{(\Delta L^*)^2+(\Delta a^*)^2+(\Delta b^*)^2}\) [색차 단위]를 보조 출력으로 둔다. 해당 용도에 맞는 ΔE00/다각 색상 등의 합격기준을 대신 정하지 않는다. 위 인쇄 논문의 Fig.7은 CIELAB를 사용했다. 최종 자동차 색차 공차와 금속/펄 계수 not found.

제약 분야에서도 Gorachinov, Koviloska, Tnokovska, Atanasova, Antovska, Lazova & Geskovski(2025), European Journal of Pharmaceutical Sciences 205, 106992, https://doi.org/10.1016/j.ejps.2024.106992 는 TiO₂-free PVA 필름의 현미경 두께와 CIELAB a*를 FT-NIR 회귀의 독립 참조로 썼다. 특정 조성에 대한 공정 진행 추정 방법으로는 유용하나 색좌표의 단조 증가나 회귀계수를 새 색상에 일반화할 수 없다. 데이터 공개 조건은 요청에 따라 제공; 즉시 다운로드 가능한 원시 데이터와 계측 불확도 not found. 권고: NIR/THz/가시광 센서를 동일 광학 출력으로 합치지 않고 각자의 관측 함수와 독립 참조를 등록한다.

## 4. (c) 계수 범위와 운영창: 무엇이 숫자로 확인되었는가

아래는 **해당 논문의 실험 또는 보고 수치**이다. 자동차 P/B/C의 기본값 표가 아니다. 문헌의 계측 범위, 적합 계수, 결과 오차와 실제 운전 허용 범위는 서로 다른 종류의 수치이다.

| 분야·일차 연구(저자/연도/venue) | 수치·조건과 위치 | 우리 엔진에서의 사용 범위 |
|---|---|---|
| Spiegel 등, 2024, J Coatings Technol Res | CMC 모델액 3종; 50–500 m/min 시험, gap 105/180/250 µm; 약 68.57 mN/m 표면장력, SD 0.73 mN/m; 밀도 약 1017 kg/m³; confocal 센서 y 분해능 20 nm, 범위 600 µm. §Experimental methods, Fig.7; 20–25 µm 목표 습막과 2–2.5 wt% 고형분에서 약 0.5 µm 건막은 저자 추산. https://doi.org/10.1007/s11998-023-00877-1 | 롤투롤 어댑터/안정성 검증. 해상도는 정확도나 U가 아니다. 도장 TE와 관계없음 |
| Hoffmann 등, 2025, EPJ Special Topics | System-2의 상하층 점도비 1 s⁻¹에서 39, 1000 s⁻¹에서 1.73; plate rheometer shear sweep 0.01–1000 s⁻¹. Fig.4, §§2.2,3.2. 상하층 유량비 3의 운전창 시험, Fig.7–8. https://doi.org/10.1140/epjs/s11734-024-01398-7 | 재료 조합/전단율별 상태 전이 모델 구조; 스프레이 계면의 한계 수치로 사용 금지 |
| Ikeuchi 등, 2024, J Thermal Spray Technol | Fig.3 예시 25/100/200 mm/s, standoff 30/40/50 mm, OR 0.3/0.5/0.7/0.9; CP Ti grade 2, 질소 600°C/5 MPa, 분말 2.12 kg/h, 48개 두 트랙 및 21개 단일 트랙. Table 1, supplement S1–S6. https://doi.org/10.1007/s11666-024-01733-3 | 중첩 잔차 모델의 형상 검증 전용; 분말 조건과 TE 이전 금지 |
| Hudomalj 등, 2025, J Thermal Spray Technol | 8YSZ 분말 APS, 평판 수직 분사, 28회 동일 선 왕복. 3D 카메라 z 반복성 4.5 µm 및 XY 분해능 <98 µm, 100 µm 재격자, 10×10 전후 스캔 조합. Fig.4 fit RMSE 3.8 µm; Fig.5 예측 확장불확도 약 10%(95% 수준), 피치 4.5 mm. https://doi.org/10.1007/s11666-025-01953-1 | 전후 지도·좌표 정합과 불확도 전파 방법. 10%는 실측 삼층 예측오차 허용치 아님 |
| Rodrigues 등, 2023, Comput Chem Eng | 논문 공개 방법 요약: 18 kg 정제, 24 inch pan, 18 wt% HPMC 기반 코팅액, 목표 weight gain 3 wt%; 초록의 출구/층 온도 오차 <2°C, 출구 RH <2%. https://doi.org/10.1016/j.compchemeng.2023.108251 | 수분/열 상태관측과 저차 모델. RH 오차의 정확한 분모, 원시 시계열 not found |
| Dailliez 등, 2021, Coatings | 명목 면적률 0.5, line period 0.68–1.69 mm, 1–3회 UV 바니시, fitted n=1.01–2.79 전체 관측 범위; Table 1. https://doi.org/10.3390/coatings11121465 | 클리어가 광학 관측 바꾼다는 근거. n 범위를 액상 차체 도료에 적용 금지 |
| Bhat, Karuppasamy, Maragatharajan, Haldorai, Nirmala & Naik, 2025, Scientific Reports 15, 18767 | 로봇 분무 L27 실험; Fig.4 설명의 비교 범위 거리 100–125 mm, 압력 2–2.25 bar, 속도 75–90 mm/s, 18–25°C, RH 40–60%, 점도 50–100 cP(0.05–0.10 Pa·s); Tables 6–7의 회귀 R² 0.9707(두께 변동), 0.9224(거칠기). https://doi.org/10.1038/s41598-025-03448-z | 한 도료와 해당 비교 조건의 민감도 참고. 다층 도막의 절대 두께/TE나 외부 holdout 범위 아님 |
| Gong & Wang, 2026, J Tsinghua Univ Sci Technol | Table 7 속도 14.3/18.3 cm/s, 거리 16/20 cm의 3조합; 상대오차 3.76–11.60%, RMSE 1.041–2.375 µm. Table 6 습도료 밀도 1100 kg/m³, 평균 방울 지름 25 µm. https://doi.org/10.16511/j.cnki.qhdxxb.2026.28.019 | 입자 축약 비교 후보. 독립 도료별 계수, 기기 불확도, 전체 원시 두께 지도 not found |
| Vaidya 등, 2026, J Manufacturing Processes | 25–100 mm/s, 1/3/5 패스, 경로 contour error <0.17 mm; 운동 비교에서 높이 예측 RMSE 0.032 mm 평균. https://doi.org/10.1016/j.jmapro.2026.07.064 | 실제 운동 추적 비교 전용, 이 연구에서 물리 분사 없음 |

### 4.1 배터리의 안정성 식을 공통 엔진에 어떻게 등록할 것인가

Spiegel 등의 Eq.(1)은 슬롯다이 저유량 경계에 대해 \(Ca_{\rm crit}=0.65[2/(G^*-1)]^{3/2}\) 형태를 사용한다. \(G^*=h_G/h_w\), h_G,h_w [m], Ca=μ_eff v/γ 무차원. 이는 슬롯다이의 점성-모세관 모델의 적용 경계이고 고속에서는 확장 운전창을 별도로 연구했다. μ_eff [Pa·s]는 실험의 전단율 범위 안에서 평가하며 power law \(\mu=K\dot\gamma^{n-1}\)를 쓰면 K [Pa·s^n], n 무차원. 출처: https://doi.org/10.1007/s11998-023-00877-1 (Eqs.1–2,14,16–18, Tables 1,3–4). 이 식은 자동차 도장에는 사용하지 않는다. 이 분야의 모델 구조에서 차용할 점은 다음과 같다.

- 질량식은 지원 범위 밖에서도 산술상 결과를 내기 쉽다. 따라서 유효성 모델은 질량식과 별도 등록.
- 전단율이나 상대 점도는 속도·간극 등의 함수이므로 점도 한 값으로 모든 레시피를 대표하지 않는다.
- 물리적 범위와 데이터 기반 학습의 유효범위를 함께 둔다. 각 경계에 불량 유형(혼합/핀홀/흘러내림/불균일), 자료 ID, 측정 시각 및 판정 결과를 기록한다.

이 목록은 엔진 구현 권고이다. 도장계의 임계 Ca, We, Bo, 잔류 용제, 액상 커널, 다층 혼합, 광학 흡수/산란계수에 관해 보편적인 독립 수치 범위는 **not found**. 기존 일반 보고서의 자동차 TE 참고 수치는 기존 파일에 보존하되 이번 자료로 정정·재보정하지 않는다.

### 4.2 전이 실패 기준 및 진단

| 상황 | 어떻게 실패하는가 / 진단 | 권고 및 근거 |
|---|---|---|
| 두 번째 패스가 앞선 습막 위에 얹힘 | 젖음·재분포·계면 혼합 때문에 단일 스트로크 복제가 무효일 수 있음 | 하층 상태별 별도 교정; 인접 분야의 중첩 결과 및 점도비 안정창 https://doi.org/10.1007/s11666-024-01733-3 ; https://doi.org/10.1140/epjs/s11734-024-01398-7 |
| 노즐 대칭 가정 | 실제 다봉/비대칭이면 단일 Gaussian이 peak/valley를 놓칠 수 있음 | 실측 횡단 지도, 혼합 커널 및 모델 비교 https://doi.org/10.1007/s11666-025-01953-1 |
| 지정 경로와 실현 경로 차이 | q/v의 명목 평균이 선단, 반환부 체류를 누락 | 실측 pose와 유량 동기화, substep https://doi.org/10.1016/j.jmapro.2026.07.064 |
| 새로운 도료·노즐·압력·형상 | 동일한 회귀식이 맞는다는 실증 없음 | material/device 단위 분리, 사전 교정; Bhat 등의 단일 도료 한계 https://doi.org/10.1038/s41598-025-03448-z |
| 부스 RH로 층별 용제 추정 | 비행 증발·타 부품·기타 수분과 혼재, 상태 식별 불가 | 독립 질량 또는 용제 종별 참조, 에너지/수지 모형 https://doi.org/10.1016/j.compchemeng.2023.108251 |
| 투명 상층으로 인한 색 변화 | 하층 물리 피복률이 같아도 반사율/역산 피복률 변화 가능 | 스택 광학 관측 분리 https://doi.org/10.3390/coatings11121465 |
| 정전기 wrapping 및 복잡 곡면 | 직선 가시성 커널의 한계; 이번 이웃 연구로 전기장 효과 정량 검증 못함 | 별도 솔버 및 기준 시험; 정량 범위 not found. 기존 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M125/webgpt.md |
| 통계적 외삽 | 분포 이동 또는 새로운 기작이면 잔차/구간의 보장이 사라짐 | 지원 범위와 불확정 결과를 기록 https://proceedings.mlr.press/v266/almeida25a.html |

## 5. (d) 공개 자료 — 무엇을 실제로 재현할 수 있는가

공개 자료의 등급을 정한다(본 연구 제안): A=독립 시편의 원시 수치·입력·불확도 연결, B=논문 그래프/표 및 시험조건 공개, C=초록/기관의 사례 또는 요청 제공, N=not found. A도 모든 물리 변수를 포함하지 않으면 해당 모듈만 검증한다.

| ID | 원문·원시 위치 | 관측·계측 불확도 | 실제 사용 가능성 |
|---|---|---|---|
| AD1 | Ikeuchi 등(2024), https://link.springer.com/article/10.1007/s11666-024-01733-3 ; Table 1 및 Fig.3, Fig.5, Supplementary Information Table S1–S3 및 Figs.S1–S6 | 48개 겹친 트랙, 21개 단일 트랙; 단면/프로파일. laser scanner z precision 12 µm; 5곳 측정 평균, filtering. 개별 원시 CSV 및 확장 U not found | B; shape/overlap adapter, S1–S6은 공개 논문에 연결되어 있으나 파일 자체의 개별 수치 추출은 하지 않았다 |
| AD2 | Hudomalj 등(2025), https://link.springer.com/article/10.1007/s11666-025-01953-1 ; Table 2, Figs.3–4, Eq.(11)–(12), Fig.5 | 등록 전후 3D 지도, 두 봉우리, 10×10 스캔 조합 및 95% 밴드; 카메라 반복성/분해능은 §Experimental setup 앞에 명시. 3.8 µm는 fit RMSE | B; 지도 계측 테스트. Fig.5는 예측 결과라 독립 검증 답안으로 쓰지 않는다. 개별 스캔 원시 파일 not found |
| AD3 | Perriot 등(2024), https://pmc.ncbi.nlm.nih.gov/articles/PMC11016980/ ; https://doi.org/10.57745/Z8OJ3A ; data/CAPRIV_FieldCrops.csv, SAMC_FieldCrops_CAPRIV.csv, units_maintables.xlsx, units_samctables.xlsx, weather/ | 논문 Data Description에 개별 3792 수집기의 추적자 데이터·장비 조건 및 날씨가 명시됨. Figs.12–13 추출률 비교. 통합 확장 U not found | B+ 원시 데이터 경로 공개; 실제 파일 전체를 내려받아 확인하지 않았음. 수집기별 이탈 분포 분석에 사용, 도막 두께 아님 |
| AD4 | Dailliez 등(2021), https://www.mdpi.com/2079-6412/11/12/1465 ; §5.1, Figs.6–8, Tables 1–2 | 바니시 전/후 두께(마이크로미터)와 스펙트럼(분광광도계), 여러 층 도포. 공개 그래프/적합계수/오차. 원시 스펙트럼 CSV·기기 U not found | B; 광학 관측 모듈과 투명막 효과의 회귀시험, 차체 도장 검증 아님 |
| AD5 | Spiegel 등(2024), https://link.springer.com/article/10.1007/s11998-023-00877-1 ; Figs.5–9, Tables 1–4 | 지정 코팅 결함·WFT 운전창, 점도/간극. confocal 분해능 20 nm(확장 U가 아님). 개별 시계열 not found | B; 슬롯다이 window adapter의 정상/비정상 분류 |
| AD6 | Hoffmann 등(2025), https://link.springer.com/article/10.1140/epjs/s11734-024-01398-7 ; Tables 1–4, Figs.4,7–10, §Pilot line | 두 slurry 조성과 점도 및 안정 상태 점; UV 표지된 표면 영상. 층별 동일 좌표 정량 두께 지도, 개별 전후 질량과 U not found | B; 계면/점도비 도메인 판정 설계 |
| AD7 | Bhat 등(2025), https://www.nature.com/articles/s41598-025-03448-z ; Table 2 실험 결과, Tables 3–7 DoE 및 ANOVA | 두께 변동 및 거칠기 실험 요약, 원시 측정 자료는 저자에게 요청. 개별 패치 지도·층별 질량과 U not found | B/C; 조건별 민감도, 서로 다른 배치·재료 일반화의 증거 부족 |
| AD8 | Guk, Niri, Tolie & Marco(2026), Data in Brief 64, 112433, https://doi.org/10.1016/j.dib.2025.112433 ; https://wrap.warwick.ac.uk/id/eprint/195676/ | 전극별 초음파 FFT, mass/thickness/density 및 DoE metadata 공개 데이터 논문. 대학 공개 PDF 다운로드 시 timeout. 저장소의 원시 파일명/개별 계량 방식·불확도 not found | C+; 시편 ID별 중량/두께/센서 결합 데이터 후보. CSV 접근 및 값 검사 전 A로 승격하지 않음 |
| AD9 | Fraunhofer ITWM, 기관 사례 페이지(2026년 검색 확인), https://www.itwm.fraunhofer.de/en/departments/processes-materials/layer-thickness-measurement/coating-thickness-measurement-multi-layer.html ; 그림 captions: “Illustration of the layer thickness distribution on a painted test sheet”, “Temporal development … during drying”, “Comparison of weight loss and terahertz measurements …” | 도장 시험판 층 두께 분포와 건조·경화 중 질량 감소/THz 비교의 기관 시연; raw paired measurements, 기기 U, 특정 층 레시피 not found | C; 자동차와 직접 접점. 계측 가능성의 탐색 자료, 독립 검증 원시셋 아님 |
| AD10 | Gong & Wang(2026), https://jst.tsinghuajournals.com/CN/10.16511/j.cnki.qhdxxb.2026.28.019 ; Table 6–7 | 평판 조건별 평균 상대오차와 위치 오차의 집계. 개별 실측 좌표/두께·전후 중량·기기 U not found | B/C; 실제 비교 구조만 참고; 데이터 없이 새 holdout을 재현 못함 |

기존 일반 보고서의 EPA 삼종 도료 집계(D1)와 공개 단층/다층 두께 비교(D4–D6)를 폐기하지 않는다. 하지만 기존 자료도 동일 시편에 해당하는 개별 계량과 연속 습막/건막 지도 전체가 공개된 것은 아니라고 원본 보고서가 판정했다. 해당 원본: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M125/webgpt.md . 이번 시각에서 추가로 동일한 P/B/C 시편별 중량 원시표를 찾았는가? **not found.** 실제 기기 불확도와 원시 지도까지 동시에 확보했는가? **not found.** 인접 분야의 AD1–AD10은 데이터 구조·비교법·계측 설계만 강화한다.

### 5.1 측정 불확도의 구체적 설계: 반복 지도와 상관

Hudomalj 등의 전후 스캔 정합은 무도장 기준 특징을 남겨 좌표를 맞추고 100개의 조합으로 등록 오차를 전파한 사례이다. 같은 기준 표면의 공통 systematic error는 여러 층/패스의 두께에서 상관될 수 있다. 따라서 위 논문 Eq.(12)의 독립 RSS를 항상 사용하는 대신 다음을 제안한다.

$$h_l(x)=z_{\rm after,l}(x)-z_{\rm before,l}(x),\qquad
u^2(h_l)=u^2(z_{\rm after})+u^2(z_{\rm before})-2\,\mathrm{Cov}(z_{\rm after},z_{\rm before}).$$

z와 h [m 또는 µm], u 같은 단위. 여러 패스를 합친 두께 \(h=\sum_i h_i\)의 분산은

$$u^2(h)=\sum_i u^2(h_i)+2\sum_{i<j}\mathrm{Cov}(h_i,h_j).$$

상관을 무시하는 독립 가정은 반복 스캔의 수만으로 성립하지 않는다. 각 시편에서 같은 registration/밀도/TE 오차가 공유되면 함께 샘플링한다. 예측 모델 불확도는 센서 repeatability, 공간정합, 재료 배치, 공정 변동, 파라미터 불확도 및 구조적 오차를 분리. JCGM GUM-6:2020의 측정 모형 가이드와 JCGM 101:2008 Monte Carlo 전파 가이드가 일반적 근거이다. https://doi.org/10.59161/JCGMGUM-6-2020 ; https://doi.org/10.59161/JCGM101-2008 ; 열분사 실측 사례 https://doi.org/10.1007/s11666-025-01953-1 .

2026년 현재 BIPM 공식 목록에는 GUM-1:2023, GUM-5:2026 및 JCGM 100:2008/Amd.1:2026(비선형 측정 모형)도 등재되어 있다. https://www.bipm.org/en/web/guest/publications/guides . 본 연구에서는 최신 개정 전문을 읽었다고 주장하지 않으며 목록 확인에 한정한다. 도료의 softmax/광학 역산이 비선형일 수 있으므로 선형 오차 전파의 가정을 확인하고 필요 시 분포 전파를 쓰는 설계 선택을 권고한다.

## 6. (e) held-out: 적층 제조의 블라인드 도전과 직접 도장 검증 설계

### 6.1 NIST AM Bench 방식을 옮긴다

NIST AM Bench는 통제된 적층 제조 실험과 모델러의 blind challenge를 함께 운영한다. 2022년 및 2025년 벤치마크와 자료/문제 목록: https://www.nist.gov/ambench ; https://www.nist.gov/ambench/am-bench-data-and-challenge-problems-0 ; Weaver, Deisenroth, Redford, Mekhontsev, Young, Lane & Levine(2026), NIST publication, https://www.nist.gov/publications/enabling-modelers-test-their-simulations-against-rigorous-highly-controlled-additive . 단일/복수 트랙, 재료와 관측값을 명시하는 방식이 TAKT의 도장 테스트에도 적용 가능하다. 적층 제조용 레이저 열이력이나 합격 오차 숫자는 이전하지 않는다.

제안: 모델 훈련/보정 시편, calibration set(예측구간 보정), 최종 holdout을 **서로 다른 패널 또는 재료 배치·실험 run ID**로 분리한다. 같은 단면의 151개 위치를 무작위로 나눠서 독립 반복처럼 계산하지 않는다. 공유 시편/경로/노즐이 있으면 grouping을 유지한다. 파일로 공개된 답을 이미 본 연구자는 신규 블라인드 시험을 완료했다고 주장할 수 없고, 앞으로의 구현 담당자에게 응답을 봉인할 별도 역할이 필요하다.

### 6.2 공개 인접 분야 검증 후보 A-H1: 두 번째 금속 트랙

AD1의 Fig.5 Sample 20(OR 0.9, 100 mm/s, 30 mm standoff)을 검증 후보로 지정. 논문 공개 결과를 본 현재 보고서 자체에서는 블라인드가 아니다. 독립 담당자가 Supplementary Information의 대응 곡선을 보관하는 미래 구현 시험이다.

| 항목 | 사전 명세 |
|---|---|
| 재료와 조건 | CP Ti grade 2 분말/기판; 질소 600°C, 5 MPa; feed 2.12 kg/h; 로봇/노즐은 논문 §Sample Preparation. 출처 https://doi.org/10.1007/s11666-024-01733-3 |
| 입력 이력 | 첫 트랙 중심선 및 100 mm/s; 두 번째 중심선 피치 p=0.1W(논문의 단일 트랙 폭 정의를 사용); 동일 standoff 30 mm, 동일 분말/가스. 실시간 trigger·선단 경로와 단일 트랙 폭의 원시 수치: 보충 자료 또는 추가 계측 필요. 실제 이력 전체 not found |
| 교정군 | 21개 단일 트랙과 나머지 사전 분리한 겹침 조건; Sample 20 및 공유되는 측정 반복 전부 봉인. 독립 소재/장비로의 외삽은 별도 검증 |
| 예측 관측 | 두 트랙 합성 단면 높이 [µm], 최대 높이 및 overlap valley [µm], 두 트랙 면적 적분 [mm²]; 관측점 좌표를 동결 |
| 오차 | 위치별 잔차 [µm], 면적 적분 오차 [mm²], peak/valley 오차 [µm]; RMSE와 bias 별도 |
| 불확도 | 장비 명시 z precision 12 µm와 그림 디지털화 오차를 구분; 확장 U 및 독립 반복 원시값 not found |
| 판정 | 실제 용도/공차와 불확도 계약을 공개 전 선택; 독립 정량 값 미확보 시 형상 시범 시험으로만 기록 |

핵심 목적은 제약 잔차 모형이 Gaussian 단순 합성보다 중첩 부위를 개선하는지 테스트하는 것이다. 자동차의 도료 소모·건조·광학 모델 승인에 사용하지 않는다. 논문에 표시된 우수한 예측값을 그대로 시뮬레이터 출력으로 등록하지 않는다.

### 6.3 직접 M125 삼층 신규 holdout A-H2: 반환부와 습윤 하층을 포함하는 도장 시험

다음은 새 **시험 설계 및 합성 입력 이력**이다. 기존 보고서 H2의 평균 질량 예제를 반복하는 대신 동일 총 투입량이라도 경로·플래시에 따라 국소 피복이 달라지는지 검증한다. 숫자는 이번 설계 선택이며 실제 도료에 대한 권장 공정조건이 아니다. 생산 장비의 안전·물성 및 제조사 승인 범위에 맞춰 별도 담당자가 모든 값과 시각을 대체/동결한 후에만 물리 시험 가능하다.

가상의 평판 직교 좌표 x∈[0,0.60] m, y∈[0,0.40] m, z=0, A=0.24 m². 원점/법선/fixture와 uncoated reference mark를 둔다. 중심선 y=0.10,0.30 m; 명목 W=0.40 m라고 가정한 코드용 O=0.5. 실제 시험은 단일 패스로 실측 W를 동결하고 p/W를 명시한다. 모든 층에서 노즐 축은 평판 법선, 초기 기준 거리 0.20 m(가정). 실제 분사기 설정, 압력, 온습도, flash/cure recipe, 도료의 w_s,ρ_d 및 η는 승인된 실험 값/별도 교정으로 채우며 이 자료는 현재 not found.

아래 표의 x=-0.10과 0.70 m는 목표 밖 lead/lag이며 목표 표면의 기하학적 이탈도 포함하도록 제안한다. 각 구간의 위치는 선형 보간; 속도 변경 구간은 적분. 표에 없는 구간 q_cmd=0. q_cmd와 q_act는 구분한다.

| 층·구간 | 시간 [s] | x 시작→끝 [m], y [m] | q_cmd [g/s] | 목표 시험 |
|---|---|---|---:|---|
| P1 | [0,4) | −0.10→0.70, 0.10 | 2 | 기준 정속 패스 |
| P2 | [5,9) | 0.70→−0.10, 0.30 | 2 | 겹침 및 끝단 |
| P flash | [9,19) | 이동/대기, 분사 OFF | 0 | P 습질량·습막 측정 |
| B1 | [19,21) | −0.10→0.30, 0.10 | 2 | 상층 시작 |
| B1 continued | [21,25) | 0.30→0.70, 0.10 | 2 | 국소 dwell 변화 |
| B2 | [26,30) | 0.70→−0.10, 0.30 | 2 | 다른 패스와 결합 |
| B flash | [30,35) | 분사 OFF | 0 | 짧은 flash, 승인 범위 내일 때만 |
| C1 | [35,39) | −0.10→0.70, 0.10 | 2 | 투명 상층 |
| C2 | [40,44) | 0.70→−0.10, 0.30 | 2 | 스택 광학 |
| C flash | [44,54) | OFF | 0 | 최종 습막 및 후속 지정 경화 |

이 입력은 명목 q_cmd 기준 습도료 16/20/16 g이다(2 g/s × 8/10/8 s, 직접 산술). 속도 변화와 경로 외 분사량의 영향을 관측하려고 의도적으로 대칭을 깨었다. 비교용 control run은 B의 10초 분사 총량과 전체 경로를 유지하되, 두 패스 각각 5초 정속으로 이동한다. P 및 C와 플래시 종료 시각은 고정되도록 대기 시간을 재배치한다. 실험자가 q_act·trigger·온습도·시간을 실제 기록하며, 동일 총 q_cmd만으로 실측 분출량 동일이라고 간주하지 않는다. 시간별 정확한 센서 값/안전 레시피/검증 측정값 not found.

교정군:
1. P/B/C 각각 넓은 평판의 단일 스트로크: 실측 분출 고형분, 전후 질량, 횡단 두께 및 좌표, 평균 밀도. 실제 장비의 속도/거리/점도 교정 계획을 먼저 고정.
2. 해당 재료의 건조 시계열: P, B, C 단층과 하층 동일 열이력 블랭크. 가능하면 별도 조건에서 하층 습윤 시 복수 패스.
3. 독립 광학 차트: P 및 B의 여러 두께 및 상이한 기판, 클리어 전/후의 동일 위치 스펙트럼. 최종 레시피가 모델 지원 영역인지 먼저 판정.
4. 열/수분/분무 부수 센서는 보조 관측으로 연결. 최종 조합과 배치 ID는 holdout에서만 공개.

Holdout 응답(측정 담당자가 봉인):
- 각 P/B/C pass 이후 분출량 [g]과 목표 건조 질량 증가 [g]; 젖은 질량도 정확한 지정시각에 별도 기록. 앞 층이 재가열되어 질량이 달라지는 경우 동일 열이력 대조군을 사용한다.
- 각 층 flash 시작·끝의 WFT [µm]; 최종 경화 후 P/B/C의 DFT [µm] 및 총 두께; 지도는 좌표 정합한 독립 단면 또는 검증된 다층 비파괴법으로 비교한다. 단층을 중단한 별도 시편은 전체 스택 시편의 대응 관측을 보완하지 동일 시편의 확정값으로 취급하지 않는다.
- 반환/선단/내부/겹침 영역의 정해진 ROI별 면적 가중 평균, peak 및 valley. 같은 ROI에서 컬러 차트와 클리어 전후 스펙트럼, 광택. 정의 및 센서 불확도를 동결한다.
- 온습도·air supply·열이력 및 결함 판정(핀홀, 흐름, 박리, 혼합). 품질 임계치 및 분류 기준은 실제 제품 용도로부터 선택한다.

이 설계의 근거는 운동 이력 비교 https://doi.org/10.1016/j.jmapro.2026.07.064 ; 전후 등록 지도 https://doi.org/10.1007/s11666-025-01953-1 ; wet layer 운전창 https://doi.org/10.1140/epjs/s11734-024-01398-7 ; 투명층 광학 https://doi.org/10.3390/coatings11121465 ; 블라인드 운영 https://www.nist.gov/ambench . 실제 삼층 시험은 아직 실행하지 않았다.

### 6.4 오차, 분모 및 허용치 선결정

시편 i의 패치 j, 층 l, 시각 t에서 \(e_{ijlt}=\hat y_{ijlt}-y_{ijlt}\). 두께 오차 µm, 질량 오차 g, η는 %p(100×분율 차), CR 무차원, 반사율은 0–1 또는 %로 통일한다. 비교 좌표와 시각이 일치해야 한다.

$$RMSE_{A,il}=\sqrt{\frac{\sum_{j\in\mathcal J_{il}} A_j e_{ijl}^2}{\sum_{j\in\mathcal J_{il}} A_j}},\qquad
Bias_{A,il}=\frac{\sum_jA_je_{ijl}}{\sum_jA_j}.$$

각 i에 대해 계산 후 시편 간 분포를 평가하며 픽셀을 독립 반복 수로 세지 않는다. 사전 정의한 \(\mathcal J_{il}\)의 누락 시편/영역은 분모에서 몰래 제거하지 않고 미측정 사유와 면적 비율을 기록한다. 질량과 총 막 두께가 맞아도 개별 층의 상쇄오차를 허용하지 않는다.

제품 품질의 양측 허용 범위 [L_l,U_l] [µm], 목표 h_l*, 경제/품질 위험에 맞춰 모델 오차 예산 T_l [µm]를 선택한다. 예를 들어 가상의 공차가 목표 ±8 µm이고 모델에 1/2을 배정하면 T_l=4 µm이다. 이는 사전 예산 선택의 예시이지 실제 도료 허용 기준이 아니다. 질량 T_M [g]는 소비·폐기 비용 허용치, ΔE T_color는 승인 색상 규격에서 정하고 독립 측정 능력을 점검한다. 상대 허용치만 쓰면 0 근처에서 분모가 불안정하므로 기준량 및 절대 허용치를 병기한다.

확장 불확도 U_e는 관측과 입력 추정의 합성, 예를 들어 독립·동일 coverage factor k이면 \(U_e=k\sqrt{u_{\rm meas}^2+u_{\rm pred,input}^2}\). 서로 상관이면 공분산을 포함. 구조적 오차는 실제 비교 e 및 별도 모델 discrepancy로 기록해 같은 holdout 결과를 다시 입력 불확도로 부풀리지 않는다. 본 연구의 보수적 판정 예: \(|e|+U_e\le T\)이면 합격, \(|e|-U_e>T\)이면 불합격, 중간은 불확정. 지도 RMSE의 불확도는 시편 단위 및 공동 오차 샘플링으로 별도로 산정한다. JCGM 106:2012의 적합성 평가와 불확도 가이드 https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.59161/JCGM101-2008 는 일반 원리 근거이며 이 particular guardband 정책은 엔진의 제안이다.

검증 시작 전에 다음 조건을 동결한다: 층별/전체/ROI별 T, 오차 분모, 결측 규칙, 도메인 거절 조건, 비교 모델 수, 평가 담당자, calibration revision 및 데이터 해시. 모델 수정 후 이미 본 답안으로 재합격하지 않으며 새로운 holdout을 요구한다. 실제 승인된 허용치, 검증 응답 및 최종 결과: **not found**.

### 6.5 2021–2025 통계의 전이: conformal interval을 층/부품별 사용

Angelopoulos & Bates(2021 preprint), “A Gentle Introduction to Conformal Prediction and Distribution-Free Uncertainty Quantification”, https://arxiv.org/abs/2107.07511 . 독립 동등분포(보다 일반적으로 교환가능성)를 갖는 보정/새 샘플에서 split conformal의 유한 표본 marginal coverage를 활용할 수 있다. 이는 물리 방정식이 옳다는 증명이 아니다.

제안: 별도 calibration panel n개, 패널 단위 score \(s_i=\max_{l,j,t}|e_{ijlt}|/T_{jlt}\) (T>0, 사전에 선택한 동일 단위의 허용오차). 기준으로 모든 패널에서 같은 사전 ROI/시각/층을 평가한다. 오름차순 \(s_{(1)},...,s_{(n)}\)와 목표 오포함률 α를 두면

$$k=\lceil(n+1)(1-\alpha)\rceil,\quad q=s_{(k)}.$$

k>n이면 유한 q를 보장할 수 없어 ∞ 또는 불충분으로 기록한다. 새 패널의 각 출력에 \(\hat y_{jlt}\pm q T_{jlt}\)를 제시한다. score의 무차원 정의상 q≤1인지 별도 표시할 수 있다. 교환가능성 아래 패널 하나의 사전 정의 관측들을 동시에 포함할 확률에 대한 주변적 보장이며 개별 레시피·희귀 결함 조건에서 보장된 조건부 정확도는 아니다. α=0.05의 경우 적어도 19 calibration panels가 있어야 유한 quantile index가 존재한다는 것은 위 식의 산술 결과이며 그 수로 충분한 시험력을 확보한다는 뜻은 아니다.

Almeida, Bravo, Bono, Bizarro & Figueiredo(2025), Proceedings of the 14th Symposium on Conformal and Probabilistic Prediction with Applications, PMLR 266, 133–152, https://proceedings.mlr.press/v266/almeida25a.html 은 공변량 분포 이동에서 중요도 가중 위험 제어를 연구했다. 우리 경우 새로운 금속성 색상 또는 분무 장비는 관측 조건부 결과 자체가 달라질 수 있어 단순 재가중으로 해결된다고 간주하지 않는다. 가중치와 분포 가정 검증이 없으면 unsupported, 별도 측정 요청. 검증 결과를 선택적으로 제거한 뒤 coverage를 보고하지 않는다.

## 7. 제어 및 운영 최적화: 물리 정확도와 비용 사이의 별도 판정

Choi, Porter & Meisen(2021), AAPS PharmSciTech 22, 265, https://doi.org/10.1208/s12249-021-02155-y 은 정제 팬의 효율과 균일성이 다수 조작 변수에서 상충하는 모델 분석을 제시한다. 결과는 해당 정제 공정에 한정되며 모든 변수의 자동차 도장 tradeoff를 확정하지 않는다. 그러나 도료 총량만 줄이는 최적화가 국소 피복을 악화시키는지 반드시 따로 측정해야 할 이유가 된다.

우리가 선택할 OR/제어 표현(제안):

$$\min_{u_{0:H}}\ J=c_m M_{\rm out,wet}+c_e E+c_t t_{\rm cycle}+c_w M_{\rm miss,s}+\mathbb E[C_{\rm rework}+C_{\rm reject}],$$

subject to

$$h_{l,j}^{\min}\le h_{l,j}^{\rm dry}\le h_{l,j}^{\max},\quad
C_l^A\ge C_l^{\min},\quad CR_{P,B}\ge CR^{\min}_{P,B},\quad
\Delta E_{\rm stack}\le T_{\rm color},\quad u\in\mathcal U_{\rm validated}.$$

M_out,wet [kg]는 도료 소비, E [kWh]는 계측한 펌프/분사/공조/경화 에너지의 합, t_cycle [s], M_miss,s [kg], c_m 및 c_w [비용/kg]은 각각 구매/별도 처리 비용(동일 비용 이중 계상 금지), c_e [비용/kWh], c_t [비용/s], C_rework/reject [비용]. H는 제어 이벤트 구간 수, u는 속도·유량·피치·플래시 등 조작 입력, \(\mathcal U_{\rm validated}\)는 재료·장비별 검증된 상태와 조합으로 정의. E는 \(\int P(t)dt/(3.6\times10^6)\) kWh (P [W], t [s]). 공조 에너지에 여러 부품이 공동 기여하면 배분 규약과 물리 총량을 별도로 보존한다. 위험의 기대값은 독립 품질/재작업 자료 없이는 숫자를 내지 않는다.

모델 예측구간이 있으면 양측 품질 제약은 lower/upper prediction bound와 공차를 비교하는 보수적 모드로 구현할 수 있다. 그러나 예측구간이 잘못된 재료의 범위에 적용되지 않도록 §6.5를 준수한다. 도장 최적의 제어/원가 계수 not found.

권고 실행 순서: 현재 가동 정책의 결과를 기준으로 작은 후보 집합을 동일 입력/시드에서 비교하되, 물리 모델 자체의 독립 실측 검증과 정책의 상대 비용 개선 판정을 별개의 ledger에 저장한다. 동등 입력에서 보정 없는 모델과 보존형 잔차 모델의 소비·두께·품질·속도를 비교하고, 복잡한 모델의 채택은 사전 허용치 및 시간 예산 둘 모두 충족할 때에만 검토한다. 이는 우리 프로젝트에 맞춘 설계 선택이며 자동적으로 실제 공장 비용 절감을 보장하지 않는다.

## 8. 실행 명세 및 단계별 채택

### 8.1 상태와 관측을 데이터 계약으로

제안 필드(최소):
- part_id, surface_patch_id, area_m2, normal, coordinate_frame, geometry_revision, layer_id, origin_material_id, material_batch, prior_layer_state.
- gun_id, nozzle_revision, commanded_pose, actual_pose, trigger_history, commanded_flow, measured_flow, timestamp_sync, units, calibration_id.
- w_s_definition, dry_density, wet_density, solid_mass_kg, volatile_mass_by_species_kg, deposition_kernel_id, eta_basis, missed_mass_kg, reference_surface_role, overlap_width_definition, flash_history, cure_history.
- optical_observation_model_id, instrument_id, wavelength_geometry, calibration_patch_id, thickness_map_id, raw_measurement_link, measured_before_after_time, uncertainty_model_id, domain_status, evidence_url.
- training_group_id, calibration_group_id, holdout_group_id, frozen_model_hash, frozen_input_hash, acceptance_contract_id, verdict, failure_reason.

현재 기본 커널과 optional residual을 분리하여 모델 상태와 보정 revision을 저장한다. 수치 상태 저장/복원 시 q_act, 누적 질량, 잔류 용제, 기존 표면 및 시간 적분 phase를 같이 저장한다. 랜덤 입자 샘플을 사용하면 seed와 PRNG 상태까지 보존한다. 동일 질량과 두께의 재생은 수치 검증이며 실제 물리 정확도의 증거는 아니다.

### 8.2 도입 우선순위

1. **P0 — 물질수지/계측:** 기존 M125 유지, 실제 pose/trigger/노즐 토출 로그·중량 측정·하층 상태/배치 ID·단위 계약 추가. 초기에는 단일/다봉 실측 커널로 한정.
2. **P1 — 독립 실험:** 단일 패스·복수 패스·경계·하층 습윤·클리어 전후를 나눈 실험. 중량/두께/광학의 동기화된 공개 가능한 샘플 구성. 허용치 및 불확도 독립 결정. 공개 금속 자료 AD1/2로 형상/계측 방법을 부분 검증하되 도료 계수는 독립 확보.
3. **P2 — 축약 모델 확장:** 교정군에서만 조건부 커널 또는 보존형 잔차, 별도 wet-state/운전창, 광학 스택 모델 선택. 추가 모델이 실제 holdout 개선을 보이지 않으면 채택 보류.
4. **P3 — 운전 최적화:** 모델 지원 범위 내 비용·품질 동시 판정. 실제 측정 없이 고효율·최적·품질 보장을 내세우지 않음.
5. **P4 — 범용 연결:** 롤투롤, 금속 적층, 액상 코팅 어댑터는 동일 ledger/관측 계약만 공유한다. 동일 계수·같은 현상 모형 공유는 별도 증거가 있을 때만 한다.

### 8.3 검색 범위 및 제한

2021–2026년 battery electrode slot die coating window/wet dry mass loading, cold spray overlapping track/thermal spray differential profile, agricultural spray drift tracer datasets, pharmaceutical tablet film coating mass-energy model/control/FT-NIR, transparent varnish print optical coverage, robotic spray painting design of experiments/digital twin, AM Bench blind benchmark, conformal prediction under distribution shift 및 BIPM 측정 불확도 가이드를 검색했다.

기존 M125의 출처 목록과 제목을 비교하고 이번 시각에서는 새로운 일차 연구 및 기관 원문을 우선했다. Springer의 배터리·저온분사·열분사 논문 HTML과 NIST 공식 페이지, Warwick 저장소를 열어 확인했다. 일부 PMC/MDPI/Elsevier/Tsinghua 페이지는 CAPTCHA/403/429/캐시 오류가 있어 검색에 노출된 저널 원문·표·초록·공식 레코드 범위로 사용했다. Warwick PDF는 timeout으로 접근하지 못했다. 직접 원시 CSV나 Supplementary 첨부를 내려받아 수치 검산하지 않았으며 PDF 그림의 직접 판독에 의존한 새 수치는 없다. 따라서 해당 사례의 raw file 검증·독립 기기 불확도는 명시적으로 not found 또는 미확인으로 표시했다. 유료 표준 전문, 공개 동일 삼층 데이터, 실제 엔진 holdout 실행·합격은 확보하지 못했다. 이 연구의 모델 식 일부(보존형 softmax, 상태 플래그, 스택 광학의 단순화, 합성 A-H2, 허용치 배정)는 논문의 원문 모델이 아니라 명시된 설계 제안이다.

## 9. 최종 권고 — 이 시각이 M125를 어떻게 바꾸는가

| 변경 ID | 우리 사례에 추가되는 결정 | 근거 URL |
|---|---|---|
| A1 | 노즐·목표 고형분 수지와 면적당 이탈 지표를 구분하고 회수율/좌표 이력 등록 | https://store.astm.org/standards/d5286 ; https://doi.org/10.1016/j.dib.2024.110366 ; https://doi.org/10.57745/Z8OJ3A |
| A2 | 명령/실제 속도·trigger·유량 분리 및 분사 구간만 서브스텝, 하위 상태 저장 | https://doi.org/10.1016/j.jmapro.2026.07.064 ; https://doi.org/10.16511/j.cnki.qhdxxb.2026.28.019 |
| A3 | 기존 커널은 유지하되 실측 다봉 분포, 하층 상태 및 보존형 잔차를 선택적으로 추가 | https://doi.org/10.1007/s11666-024-01733-3 ; https://doi.org/10.1007/s11666-025-01953-1 |
| A4 | 양적 두께 모델과 안정 운전창/결함 모델 분리, 슬롯다이의 수치 이전 금지 | https://doi.org/10.1007/s11998-023-00877-1 ; https://doi.org/10.1140/epjs/s11734-024-01398-7 |
| A5 | 건조 열·물질 상태 관측과 하층 잔류 용제·온도 조건을 저장, 습도만으로 층별 식별 금지 | https://doi.org/10.1016/j.compchemeng.2023.108251 ; https://doi.org/10.1016/j.compchemeng.2024.108741 |
| A6 | 물리 피복률과 광학 피복/최종 색을 분리, 클리어 전후 관측을 검증 대상으로 추가 | https://doi.org/10.3390/coatings11121465 ; https://doi.org/10.3390/jimaging8090243 ; https://doi.org/10.1016/j.ejps.2024.106992 |
| A7 | 전후 등록 지도와 계측·공정·모델 오차 분해, 공분산을 포함한 불확도 | https://doi.org/10.1007/s11666-025-01953-1 ; https://doi.org/10.59161/JCGMGUM-6-2020 ; https://doi.org/10.59161/JCGM101-2008 |
| A8 | 공개 자료는 모듈별 부분 검증만 허용. 금속 겹침, 배터리 안정창, 인쇄 광학, 실제 도장 기관 시연을 구분 | https://doi.org/10.1007/s11666-024-01733-3 ; https://doi.org/10.1140/epjs/s11734-024-01398-7 ; https://doi.org/10.3390/coatings11121465 ; https://www.itwm.fraunhofer.de/en/departments/processes-materials/layer-thickness-measurement/coating-thickness-measurement-multi-layer.html |
| A9 | NIST 방식의 blind challenge와 사전 동결 오차 계약; 삼층 원시자료 확보 및 실제 검증은 미완료 | https://www.nist.gov/ambench ; https://www.nist.gov/ambench/am-bench-data-and-challenge-problems-0 ; https://doi.org/10.59161/JCGM106-2012 |
| A10 | 품질 위험/비용 최적화는 분리, 모델 영역·독립 패널별 coverage를 검사하고 외삽 시 보류 | https://doi.org/10.1208/s12249-021-02155-y ; https://doi.org/10.1038/s41598-025-03448-z ; https://arxiv.org/abs/2107.07511 ; https://proceedings.mlr.press/v266/almeida25a.html |
