---
id: M116-webgpt-practice
question_id: M116
domain: manufacturing-processes
source: webgpt-practice
title: 레이저 절단 속도와 절폭·보조 가스 소모
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — LASER_CUTTING 행의 공정 모델·실측 연결 한계
---
# M116 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 판재 레이저 절단 — 장비 레시피, 인수시험, 가스 장부 및 절단품 검사에 근거한 축약 모델

조사일: 2026-11-29. 목적: TAKT 공장 시뮬레이터의 각 공작물에 대해 절단폭, 관통 여부, 드로스 및 사용 가스를 예측하는 최소한의 실무 프로파일을 설계한다. 학술 이론 전체를 다시 정리하는 대신 현장 계측, 공급사 조건표, 장비 인수시험, 절단 불량 감시, 산업용 시편 데이터의 재사용 가능성을 조사한다. Deep Research 미사용.

선행 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M116/webgpt.md (읽은 blob SHA: 345a8f68495559a0054c45dee4392ca9ddb0a5b7). 선행 보고서는 Lind의 에너지 수지, Orazi의 노즐, Vora의 Ti6Al4V 표, Thomas의 절단면, Mahrle의 드로스, Pacher의 영상 계측 등을 이미 다루었다. 본문은 그 공통 모델의 최소 식만 재기술하고, ISO 15616, CINCINNATI, Linde, TRUMPF, Precitec, PRIMES, 산업용 박판·튜브 시험의 신규 근거에 중점을 둔다.

표기: **[확립]** 표준의 명시 범위, 보존 관계 및 직접 관측; **[관행]** 벤더가 문서화한 특정 장비의 운전 또는 계측 방법(모든 현장의 보편 관행이라는 뜻은 아님); **[조건부]** 벤더 성능 주장, 한정된 실험, 가정에 따른 계산; **[제안]** 우리 엔진의 모델/검증 계약. not found는 이번 조사에서 해당 공개 근거를 확보하지 못했다는 뜻이다. 표준의 유료 전체 본문은 확인되지 않은 부분이 있으며 적합성 인증을 주장하지 않는다. PDF 화면 확인을 시도했지만 일부 캐시 오류로 실패했다. 숫자는 확인 가능한 본문 및 표 텍스트에 한정했고 그림의 좌표를 추측하지 않았다.

## 0. 실무 관점의 결론

**권고: 장비·재료·두께·가스별 공정 레시피와 실측 유량 맵을 기본으로 하고, 에너지 하한 검사와 관통/품질 판정을 분리한다.** 벤더 조건표에는 두께·출력·초점·노즐·가스 조건을 함께 지정하고, 장비의 절단 실패 감시가 별도로 존재한다. 하나의 전역 P/v 회귀로 폭, 드로스, 가스, 완전 관통을 동시에 계산하는 대신 각 관측량의 측정 계약을 먼저 정해야 한다. 근거: https://static.prd.echannel.linde.com/wcsstore/FI_REN_Industrial_Gas_Store/pdf/FI/Laser_cutting_process_EN_web_tcm634-668992.pdf ; https://wwwassets.e-ci.com/PDF/Preinstallation/Laser/em-557-n-04-14-cl-400-series-laser-system-operation-safety-and-maintenance-manual.pdf ; https://www.precitec.com/laser-cutting/products/automation-process-monitoring/ .

| 층 | 추천 축약 모델 | 실무 근거와 승인 수준 |
|---|---|---|
| 레시피 | 장비/재료/두께/노즐/가스 ID별 보간, 속도 상·하한 및 지원영역 | Linde의 조건표는 시작점이지 장비별 인수시험 대체물이 아님 |
| 가스 | 실제 가스별 유량 적분; 결측 시 검증된 노즐-동적압력 맵 | CINCINNATI의 노즐별 표는 공급 설계/시험 후보, 절단 중 실측 아님 |
| 에너지 | 독립 폭과 관통에 필요한 단면을 입력한 수지 | 물리적 필요조건; 절단품 완전 분리를 보장하지 않음 |
| 폭 | 상단/하단 폭과 폭 변동의 국소 보간 | 표준 품질 분류와 실제 절단폭 계측을 분리 |
| 드로스 | 높이/부착량/직경 중 정의된 지표별 경험응답, 불합격·미정 분기 | 산업용 박판에서 용융물 부착 상태가 달라짐 |
| 관통 | 연속 관통 검사 및 공정 감시로 레이블을 만들고 에너지 게이트와 조합 | Precitec 및 TRUMPF의 절단/피어싱 감시; 일반 정확도 not found |
| 완료 | 분리 여부와 합의된 치수·품질 사양 충족을 각각 확인 | ISO 15616-1의 장비 인수시험 범위, ISO 9013의 제품 기하 품질 범위 |

근거: Linde 위 핸드북 Table 3; CINCINNATI 위 매뉴얼 §4; ISO https://www.iso.org/standard/28397.html ; https://www.iso.org/standard/60321.html ; TRUMPF https://www.trumpf.com/en_INT/products/machines-systems/2d-laser-cutting-machines/autonomous-laser-cutting-web-special/ ; Suwito, Brueckner, Kaplan (2026), International Journal of Advanced Manufacturing Technology 145, 3839–3854, https://doi.org/10.1007/s00170-026-18426-6 .

가정: 최초 평판 프로파일은 CW 레이저와 동축 질소 용융절단, 균일 판재, 직선 정상 이송으로 좁힌다. 산소 반응절단, 혼합가스, 튜브, 박막 전극/코팅 적층체, 피어싱 및 코너 천이는 별도 프로파일이다. 본 선택은 개발 범위 결정이지 실제 절단기의 운전 권고 또는 안전 지침이 아니다. 대상 장비, 품종, 도면 요구, 시험기관의 실제 불확도는 제공되지 않았다. 작업장 환경과 안전 검토는 별도 담당자가 승인해야 한다.

## 1. (a) 공정 경계: 장비 인수시험과 작업품 품질을 구분

### 1.1 표준을 어떻게 적용할 것인가

| 기관·연도·문서 | 실제로 규정/분류하는 범위 | 우리 모델에서의 역할 | URL |
|---|---|---|---|
| ISO 15616-1:2003, Acceptance tests for CO2-laser beam machines, Part 1 | 2차원 CO₂ 절단/용접 장비 인수시험의 일반 원칙, 설치 또는 유지관리 시 일관된 품질 확보 | 장비 교체/유지관리 후 프로파일 재검증의 참조, 파이버 장비 인증으로 확대 금지 | https://www.iso.org/standard/28397.html |
| ISO 15616-2:2003, Part 2 | 정적·동적 위치 및 궤적 정밀도 측정 | CNC 명령 속도와 실제 경로 이력을 구분 | https://www.iso.org/standard/28420.html?browse=tc |
| ISO 15616-3:2003, Part 3 | CO₂ 장비의 가스 유량·압력 계측기 교정 | 가공하지 않는 가스 인수시험을 먼저 수행하는 근거 | https://www.iso.org/standard/28421.html |
| ISO 9013:2017 및 Amd 1:2024 | 열절단 기하 품질 분류·공차, 레이저 절단 적용 두께 0.5–32 mm | 도면에서 참조하는 경우 품질 요구를 불러오는 계약, 물리 모델 유효 범위와 별개 | https://www.iso.org/standard/60321.html |
| ISO 17658:2002 | 열절단 불완전부의 용어·분류 | 결함 코드 사전, 원인/허용 한계는 별도 | https://committee.iso.org/standard/29996.html?browse=tc |
| ISO 11146-1:2021 | 빔 폭·발산·빔 전파비 시험 | 측정 빔 폭의 정의와 축 정보를 저장 | https://www.iso.org/standard/77769.html |
| ISO 11554:2025 | 레이저 출력·에너지·시간 특성의 시험 | 정격 대신 공작물에 전달되는 입사 출력 계측 | https://www.iso.org/standard/85866.html |
| ISO 3611:2023 | 외측 마이크로미터의 설계 및 계량 특성 | 판 두께 계측 기구 참조 | https://www.iso.org/standard/77951.html |
| ISO 14253-1:2017 | GPS 적합성·부적합성 판정과 측정불확도 | 제품 기하 특성의 합부 및 경계 불확도 계약 | https://www.iso.org/standard/70137.html |
| ISO 8573-1:2010 | 압축공기의 입자·수분·오일 오염 등급 | air-assist 프로파일에 공급 품질 메타데이터를 저장; 질소 순도의 대체 규격 아님 | https://www.iso.org/standard/46418.html |
| ISO 11553-1:2020 | 레이저 가공기 안전 요구 | 안전 요구의 별도 관리; 절단폭 계수 표준 아님 | https://www.iso.org/standard/67658.html ; https://webstore.iec.ch/en/publication/30889 |

[확립/범위 제한] ISO 9013의 두께 범위는 표준의 분류 범위다. 0.1 mm 연료전지용 포일은 그 범위를 벗어나므로 해당 표준 범위라는 이유로 합격시키지 않는다. ISO 15616 시리즈 역시 제목과 범위상 CO₂ 장비이므로 파이버 레이저에는 유사 시험 설계의 참조로만 쓰고, 직접적 표준 적합을 주장하지 않는다. 출처: https://www.iso.org/standard/60321.html ; https://www.iso.org/standard/28421.html ; https://doi.org/10.1007/s00170-026-18426-6 .

세부 ISO 15616-1 Table 2 허용 편차의 전체 수치, ISO 9013 각 품질 범주의 전체 공차표, 이 문제에 직접 적용되는 SEMI/VDA/VDI/ASTM/SAE의 공통 절단폭·가스 예측 계수 및 허용오차: **not found**. 절단면 형상 표준과 실제 레시피의 속도/출력 한계는 다른 역할을 한다.

### 1.2 공정 경계와 입력 관측 계약

[제안] 판재 고정 후 가스 준비 시작부터 검사/분리 결과 확정까지를 단일 공작물 경계로 둔다. 광학 출력은 공작물에 입사하는 레이저 에너지, 전력 원장은 설비 전기 계측 경계, 가스 원장은 해당 기계에 유입된 가스 계측 경계로 둔다. 동일 가스라도 절단 제트, 피어싱, 노즐 냉각, 퍼지, 배관 누설과 공급 설비 사용분은 가능한 범위에서 태그를 달아 구분한다. CINCINNATI는 보조가스와 공급 계통을 명시하며, TRUMPF는 피어싱과 절단 가스를 구분할 수 있다고 설명한다. 출처: https://wwwassets.e-ci.com/PDF/Preinstallation/Laser/em-557-n-04-14-cl-400-series-laser-system-operation-safety-and-maintenance-manual.pdf ; https://www.trumpf.com/en_INT/solutions/applications/laser-cutting/fusion-cutting/ .

| 측정 항목 | 기호, 단위 | 권장 취득 및 저장 방식 | 출처/근거 |
|---|---|---|---|
| 재질·두께 | material_id, lot_id, h [mm 또는 m] | 실제 절단 경로 주변 복수 두께 측정, 소재 성적서와 표면 코팅 상태를 함께 저장 | ISO 3611 https://www.iso.org/standard/77951.html ; Linde 조건표 https://static.prd.echannel.linde.com/wcsstore/FI_REN_Industrial_Gas_Store/pdf/FI/Laser_cutting_process_EN_web_tcm634-668992.pdf |
| 초점 직경 및 위치 | d_f [µm], z_f [mm], M² [-], λ [m] | 실제 광학계의 caustic과 측정 정의(2차 모멘트 등)를 저장. 공급 섬유 코어 직경과 최소 빔 폭을 혼동하지 않음. z_f 부호와 좌표 원점 등록 | ISO 11146-1 https://www.iso.org/standard/77769.html ; PRIMES https://www.primes.de/en/products/beam-distribution/focus-measurement/focusmonitor-fm.html |
| 이송속도 | v(t) [m/s] | 실제 위치-시간 이력의 경로 방향 성분, 명령속도/코너 감속/정지 구분 | ISO 15616-2 https://www.iso.org/standard/28420.html?browse=tc ; TRUMPF https://www.trumpf.com/en_INT/products/machines-systems/2d-laser-cutting-machines/autonomous-laser-cutting-web-special/ |
| 레이저 입사출력 | P(t) [W] | 장비 출력명령, 교정 실측 광출력, 전원입력 전력을 별도 필드로 유지. 빔 상태 및 측정 시각 저장 | ISO 11554 https://www.iso.org/standard/85866.html ; PRIMES https://www.primes.de/en/beam-diagnosis/what-makes-primes-special/overview.html |
| 가스 유량 | Q_ref(t) [m³/h 기준조건], ṁ(t) [kg/s] | 실제 가스 종류에 맞게 교정된 계측기, 온도·압력 기준조건 및 위치 명시; 공급관 가스별 총량 기록 | ISO 15616-3 https://www.iso.org/standard/28421.html ; Bronkhorst https://www.bronkhorst.com/service-support/faq/?question=1914 |
| 가스 압력 | p_0, p_b [Pa 절대압], p_g [Pa 게이지압] | 유동 중 압력과 공급부 압력 구분, 정체압 가정이 유효한 위치 표시 | ISO 15616-3 https://www.iso.org/standard/28421.html ; CINCINNATI 매뉴얼 §4 위 URL |
| 노즐/간격 | nozzle_id, d_n [mm], s_n [mm] | 단일/이중 유로 구분, 최소 유로 치수와 표면 간격, 노즐 교환 후 버전 변경 | Linde Table 3 위 URL; CINCINNATI Table 4-3 위 URL |
| 가스 조성 | gas_id, x_i [몰분율] | 질소·산소·아르곤·공기·혼합가스 구분, 성적서/분석기, 실제 순도와 혼합 설정 구분 | Linde https://www.linde-gas.com/processes/thermal-cutting/laser-cutting ; Bystronic https://www.bystronic.com/usa/en-us/lp/nitrogen-generation-systems |

표 내 CINCINNATI 및 Linde 매뉴얼 전체 URL: https://wwwassets.e-ci.com/PDF/Preinstallation/Laser/em-557-n-04-14-cl-400-series-laser-system-operation-safety-and-maintenance-manual.pdf ; https://static.prd.echannel.linde.com/wcsstore/FI_REN_Industrial_Gas_Store/pdf/FI/Laser_cutting_process_EN_web_tcm634-668992.pdf .

[관행] PRIMES FocusMonitor 제품 설명은 실제 초점 영역의 빔 분포·전파 특성을 측정하는 장비를 소개한다. 페이지에는 소초점 측정 기능과 고휘도 구성의 예시가 있으나, 그 장비의 최소 측정 가능한 빔 크기는 절단폭 계측 불확도가 아니다. 제품별 실제 교정 성적서/확장불확도 not found. 출처: https://www.primes.de/en/products/beam-distribution/focus-measurement/focusmonitor-fm.html .

### 1.3 ISO 15616-3의 가스 전용 인수시험

[확립/관행] 공개 미리보기 §3–5.2.3에 따르면 CO₂ 장비 가스압 계측 시험은 레이저 빔과 공작물이 없는 상태, 가스가 실제로 흐르는 상태에서 수행한다. 압력 취출 위치를 기계 측정 위치에 가깝게 하고 가스별 계기 보정인자를 반영하며, 처음 판독은 2초 이후, 이후 1분 동안 계속 관측하고 의도한 압력 범위를 포괄한다. 예시 압력계의 범위/최대 눈금은 10/16 bar 또는 20/40 bar 조합이다. 최대 눈금 기준 ±2%라는 표현이 있어, 읽은 값 기준 상대오차와 혼동하면 안 된다. 단, 원문 허용오차 문구의 방향 해석과 모든 요건 확인에는 정식 판본 검토가 필요하다. 출처: ISO (2003), ISO 15616-3, https://www.iso.org/standard/28421.html ; 공개 미리보기 https://cdn.standards.iteh.ai/samples/28421/95bd12bcdb58403e90b61373a811cf77/ISO-15616-3-2003.pdf .

[제안] 예컨대 최대 눈금 40 bar의 2%는 계산상 0.8 bar이며, 40 bar 장비의 실제 측정불확도가 0.8 bar라고 단정하는 것이 아니다. 실제 교정 성적서와 압력 샘플의 반복성, 센서 위치, 시간 응답을 결합해야 한다. 가스 전용 맵은 먼저 정지 안정 구간에서 검증하고, 이후 실제 절단 중 로그와 별도 교차검증한다. 공작물 없는 시험이 kerf 내부 배출 유동까지 검증한다는 주장은 금지한다.

### 1.4 제품의 출력 지표

[제안] 깊이 z [m], 경로 x [m], 두께 h [m], 상면 z=0을 내부 좌표로 지정한다. w(x,z) [m]는 경로 방향과 수직인 공간의 절단폭. w_t=w(x,0), w_b=w(x,h), A_k=∫₀ʰw(x,z)dz [m²]. 관통 정상구간의 단면 평균 폭은 A_k/h이다. 상하단 선형 형상일 때만 A_k≈h(w_t+w_b)/2를 쓴다.

$$
f_{\mathrm{through}}=L_{\mathrm{through}}/L_{\mathrm{cmd}},\qquad
\bar w=\frac{1}{L_{\mathrm{through}}}\int_{\mathrm{through}} (A_k/h)\,dx .
$$

L_cmd는 의도한 절단 경로 길이, L_through는 독립 검사로 확인된 관통 길이 [m]. 분모가 0이면 폭 평균은 null. 전체 윤곽 분리는 별도 boolean/unknown. 미관통 구간의 상면 홈 폭이 측정되어도 하단 폭 및 완전분리를 추정하지 않는다. D_h [µm]는 원래 하면 기준 부착 드로스 높이, D_d [µm]는 표면 영상의 개별 드롭렛 직경이다. D_h, D_d, 부착 질량 [mg], 드로스 길이비 [%]는 서로 바꿔 쓰지 않는다. 실무 반례는 §5. 표준 및 산업 계측 근거: https://www.iso.org/standard/60321.html ; https://committee.iso.org/standard/29996.html?browse=tc ; https://doi.org/10.1007/s00170-026-18426-6 ; https://sigarra.up.pt/faup/pt/pub_geral.show_file?pi_doc_id=363636 .

## 2. (b) 실무용 지배식: 보존 수지와 장비 레시피의 결합

### 2.1 단위 길이의 흡수 에너지

[확립] 입사 에너지와 흡수 에너지는 다르다. 기존 보고서에서 검토한 Lind, Hagenlocher, Weckenmann, Blazquez-Sanchez, Weber, Graf (2023), International Journal of Advanced Manufacturing Technology 126, 1527–1538, https://doi.org/10.1007/s00170-023-11215-5 의 용융/열손실 수지를 공통 기반으로 한다. 본 절은 중복 연구가 아니라 실무 입력 변환 규약이다.

$$
\Delta x=\int_{t_0}^{t_1}v(t)dt,\quad
E_{\rm inc}=\int_{t_0}^{t_1}P(t)dt,\quad
E_{\rm abs}=\int_{t_0}^{t_1}\eta_A(t)P(t)dt .
$$

$$
e_{\rm abs}=E_{\rm abs}/\Delta x,\qquad
e_{\rm abs}=\eta_A P/v\quad(\text{정상상태}).
$$

| 기호 | 단위 | 분모/의미 |
|---|---|---|
| t | s | 공정 내부 물리 시간 |
| v | m/s | 경로 진행 속도 |
| P | W | 실제 공작물 입사 광출력 |
| η_A | - | 흡수된 광출력/입사 광출력, 0–1 |
| E_inc, E_abs | J | 구간 전체 에너지 |
| Δx | m | 해당 구간의 실제 전진 거리 |
| e_abs | J/m | 흡수 광에너지/실제 이동 길이 |

v=0 또는 Δx=0이면 길이당 에너지는 정의하지 않는다. 피어싱은 에너지 J와 지속시간 s, 관통 사건으로 별도 처리한다. 공급 전력은 E_inc와 다르며 벽전력 계량을 통해 별도 원장에 기록한다. η_A는 실제 절단 전면 유효 흡수율이며, 표면 정적 흡수율을 그대로 대체값으로 사용하지 않는다. 실제 η_A의 신규 벤더 공개 독립 계측 범위: not found. 근거: Lind 위 논문; 기존 보고서의 Hipp, Mahrle, Beyer (2019), Materials 12, 2802 https://doi.org/10.3390/ma12172802 .

### 2.2 에너지 부족과 불완전 관통 판정

$$
H_m=\int_{T_i}^{T_m}c_p(T)\,dT+L_f,\qquad H_v=\rho H_m .
$$

$$
P_{\rm net}=\eta_A P+P_{\rm ox}-P_{\rm loss}-P_{\rm other},\quad
e_{\rm req}=H_v A_{\rm req},\quad
S_E=\frac{P_{\rm net}}{vH_v A_{\rm req}} .
$$

[제안, 수지 유도] H_m [J/kg]는 초기 온도 T_i [K]에서 용융점 T_m [K]까지의 현열과 용융잠열 L_f [J/kg] 합계; c_p [J/(kg·K)], ρ [kg/m³], H_v [J/m³]. A_req [m²]는 광학과 독립 실측 폭에서 요구하는 절단 단면. P_ox [W]는 산화 등 반응 유효 열, P_loss [W]는 열손실, P_other [W]는 증발/과열 등을 별도로 계산할 때의 손실. 중복 계상 금지. e_req는 J/m, S_E는 무차원. 최초 질소 용융절단에서는 P_ox=0으로 놓고 기타 손실을 명시적으로 생략하거나 보정한다.

S_E<1이면 주어진 목표 단면의 에너지 부족. S_E≥1이어도 실제 관통, 용융물 배출, 품질은 미확정이다. A_req를 에너지에 맞춰 임의로 축소하면 검사 자체가 무력화된다. 폭 프로파일은 실측에 근거해 독립적으로 추정한다. 불확도 구간이 S_E=1을 가로지르면 unknown. 실제 미관통 깊이 예측 계수: not found. 근거: Lind (2023) 위 논문; Lind et al. (2020), Journal of Manufacturing Processes 60, 470–480 https://doi.org/10.1016/j.jmapro.2020.10.068 ; Fabião (2022) §4.3, Table 22 https://sigarra.up.pt/faup/pt/pub_geral.show_file?pi_doc_id=363636 .

[관행] TRUMPF가 안내하는 fusion cutting은 질소/아르곤 불활성 가스로 용융물을 제거하며 산소를 사용하는 flame cutting과 구분한다. 용융절단 가스의 안내 범위는 2–20 bar이다. 특정 레이저·헤드·노즐·판재의 보장 범위가 아니며, 압력 기준 및 모델 전용 범위는 해당 장비 자료로 결정한다. 출처: https://www.trumpf.com/en_INT/solutions/applications/laser-cutting/fusion-cutting/ . Linde도 산소 반응과 질소 고압 절단을 별도로 설명한다. https://www.linde-gas.com/processes/thermal-cutting/laser-cutting .

### 2.3 절단폭: 국소 레시피 응답

[제안] 제품·장비·노즐·가스·두께가 고정된 profile_id에서 먼저 속도별 w_t,w_b,D_h를 저장한다. 인접한 검증된 실측점 v_a, v_b 사이에서만

$$
\hat w_j(v)=(1-\alpha)w_{j,a}+\alpha w_{j,b},\quad
\alpha=(v-v_a)/(v_b-v_a),\quad j\in\{t,b\}.
$$

w [µm]를 쓸 때 b_v=(w_b-w_a)/(v_b-v_a)의 단위는 µm/(m/min)이다(여기서 a,b는 두 속도점의 인덱스이며 상하단 첨자와 혼동하지 않는다). 독립 실험이 충분할 때만 초점, 압력, 출력 등 다른 축을 늘린다. 다차원 격자 밖이나 실패 관측점을 통과하는 보간은 금지한다. 동일 노즐 구경이라도 형상 ID가 바뀌면 이전 맵은 재검증 대상이다. 신규 실무 자료에 보편적으로 검증된 b_v, b_P, b_z, η_A의 범위는 not found. 속도만 달라진 실험과 여러 인자가 같이 달라진 레시피는 구분한다. 출처: Linde Table 3 https://static.prd.echannel.linde.com/wcsstore/FI_REN_Industrial_Gas_Store/pdf/FI/Laser_cutting_process_EN_web_tcm634-668992.pdf ; Suwito et al. (2026) https://doi.org/10.1007/s00170-026-18426-6 ; Fabião (2022) https://sigarra.up.pt/faup/pt/pub_geral.show_file?pi_doc_id=363636 .

### 2.4 보조가스: 실측/벤더표 우선, 물리 유량식은 차선

[확립/제안] 가스 원장은 작업 준비부터 종료까지 질량으로 적분한다.

$$
M_g=\int_{t_s}^{t_e}\dot m_g(t)dt,\quad
V_{\rm ref}=\int_{t_s}^{t_e}Q_{\rm ref}(t)dt,\quad
\dot m_g=\rho_{\rm ref}Q_{\rm ref},\quad
\rho_{\rm ref}=\frac{p_{\rm ref}}{R_gT_{\rm ref}} .
$$

Q_ref의 식 단위는 m³/s, m³/h 표는 3600으로 나누고 질량유량으로 변환. R_g [J/(kg·K)], p_ref [Pa abs], T_ref [K], ρ_ref [kg/m³]. 마지막 식은 이상기체 근사다. 기체 기준 온도·압력, 조성, 실제/기준 체적 단위가 불명확하면 질량 환산을 보류한다. Bronkhorst FAQ는 normal 0°C, standard 20°C를 각각 1 atm으로 설명하며 기준온도 차이의 체적비 293.15/273.15≈1.0732는 본문 계산이다. 약 7.3% 차이는 기준 조건 정의만의 효과이며 실제 노즐 유량 오차 측정이 아니다. 출처: https://www.bronkhorst.com/service-support/faq/?question=1914 .

[확립/조건부] 단일 최소 유로, 이상기체, 준정상 및 초크 조건을 만족할 경우 질량유량의 차선 모델은

$$
\dot m_g=C_d A_t p_0
\sqrt{\frac{\gamma}{R_gT_0}}\left(\frac{2}{\gamma+1}\right)^{(\gamma+1)/(2(\gamma-1))},
\quad
\frac{p_b}{p_0}\le\left(\frac{2}{\gamma+1}\right)^{\gamma/(\gamma-1)} .
$$

A_t [m²] 최소 유로, p_0,p_b [Pa abs] 상류 정체압 및 배압, T_0 [K] 정체온도, γ 비열비 [-], C_d 방출계수 [-]. 초크 조건 미충족 시 이 식의 선형 압력 외삽은 금지한다. 단일 오리피스의 근사는 이중 노즐, 복잡한 공급망, 밸브 천이, 절단면 내부 가스 전달률의 모형이 아니다. C_d의 장비별 독립 공개 범위 not found. 이 식의 이론 출처: NASA Glenn Research Center, Mass Flow Rate Equations, https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/mass-flow-rate-equations/ . 새로운 현장 비교: CINCINNATI §4 Tables 4-1–4-3 https://wwwassets.e-ci.com/PDF/Preinstallation/Laser/em-557-n-04-14-cl-400-series-laser-system-operation-safety-and-maintenance-manual.pdf .

[제안] 측정 Q(t) > 동일 장비의 교정 맵 > 벤더 권장표의 유효영역 내 보간 > 검증되지 않은 계산 후보 순으로 데이터 우선순위를 둔다. 공급장치가 최대 공급량을 표시하는 것은 실제 소비량이 아니다. 가스 유량과 레이저 장부를 별도로 적분하고 실제로 분리되지 않은 작업에도 소비량을 부과한다.

## 3. (c) 산업 조건표와 계수 범위: 무엇이 실제로 공개되는가

### 3.1 Linde: 판 두께별 질소 절단의 공급·속도 조건표

[관행/조건부] Linde, Laser cutting process (공개 기술 핸드북, 판본 발행연도 not found), Table 3 인쇄 p.15. 질소를 사용한 스테인리스 절단의 지침이다. CO₂ 절단 논의 문맥에 있는 조건표를 현대 파이버 절단기의 최적 조건으로 전용하지 않는다. 아래는 일부 행의 보고값과 그 값에서 계산한 자원 원장이다. 표의 가스 체적 기준온도·압력, 개별 유량 계측기의 교정 불확도, 절단폭·드로스 동시 계측값 not found.

| h mm | P W | 간격 mm | 노즐 mm | 보고 p bar | 보고 Q m³/h | v m/min | 입사 P/v J/mm (계산) | Q/(60v) m³/m (계산) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1500 | 0.3–0.6 | 1.2–1.5 | 6 | 8 | 7 | 12.86 | 0.01905 |
| 2 | 1500 | 0.3–0.6 | 1.2–1.5 | 9 | 12 | 4 | 22.50 | 0.05000 |
| 4 | 3000 | 0.3–0.8 | 2–2.5 | 13 | 28 | 3 | 60.00 | 0.15556 |
| 6 | 3000 | 0.5–1 | 2.5–3 | 14 | 52 | 1.5 | 120.00 | 0.57778 |
| 9 | 4000 | 0.5–1 | 2.5–3 | 16 | 60 | 1 | 240.00 | 1.00000 |
| 12 | 4000 | 0.5–1 | 2.5–3 | 18 | 68 | 0.5 | 480.00 | 2.26667 |
| 20 | 5000 | 0.5–1 | 2.5–3 | 22 | 89.1 | 0.4 | 750.00 | 3.71250 |
| 25 | 6000 | 0.5–1 | 2.5–3 | 22 | 89.1 | 0.25 | 1440.00 | 5.94000 |

출처(표의 입력 열): https://static.prd.echannel.linde.com/wcsstore/FI_REN_Industrial_Gas_Store/pdf/FI/Laser_cutting_process_EN_web_tcm634-668992.pdf . 마지막 두 열의 식: e_inc[J/mm]=60P/(1000v[m/min]), g_L[m³/m]=Q[m³/h]/(60v[m/min]). Q는 원표의 체적 기준 그대로이며 표준상태 확인 전 Nm³라 바꿔 표기하지 않는다. 선행·후행·피어싱·공급 손실 미포함. 가스 소비/길이는 실제 정상구간 속도 변화에 크게 의존할 수 있음을 보여주는 계산이다.

[조건부] 이 표에서 1 mm와 25 mm의 Q 자체의 비는 89.1/8≈11.14이지만, 길이당 체적은 5.94/0.0190476≈312배이다(표에서 산출한 조건 간 비교, 두께의 인과 효과 아님). 출력, 노즐, 속도가 함께 바뀌었다. 범위 전체에 걸쳐 커지는 단일 절단폭 회귀계수, 독립 재료 물성, 광학 흡수율은 이 표로 식별할 수 없다.

[관행] Linde 핸드북 Fig.11은 고압 질소 절단과 산소 절단의 초점 배치 및 절단 틈 역할의 차이를 설명하며 Fig.12는 노즐 구경/압력과 가스 사용량을 다룬다. Fig.13은 2 mm Al99.5 및 AlMg3, 1500 W에서 가스 종류/압력에 따른 드로스 없는 영역을 비교한다. 그림의 정확한 수치 좌표, 개별 절단폭과 드로스 높이 표, 확장불확도: not found. 따라서 이 그림은 공정영역의 경계가 가스와 소재에 의존한다는 정성적 근거로만 사용한다. 같은 PDF URL 위와 같음: https://static.prd.echannel.linde.com/wcsstore/FI_REN_Industrial_Gas_Store/pdf/FI/Laser_cutting_process_EN_web_tcm634-668992.pdf .

[관행/조건부] 최신 Linde 웹 기술 설명의 예시는 얇은 산소 절단과 두꺼운 산소 절단의 압력 운전방식 차이, 질소 고압 절단, 산소 순도(99.95%와 일반 산업용 99.5% 비교)를 안내한다. 질소 두꺼운 강재에 제시된 10–15 bar는 적용 예시이고 위 핸드북의 일부 22 bar와 같은 보편 한계가 아니다. 공급품질과 소재군, 장비를 특정하지 않은 범위 병합은 금지한다. 출처: https://www.linde-gas.com/processes/thermal-cutting/laser-cutting .

### 3.2 CINCINNATI: 노즐별 가스 필요량 표와 국소 압력 계수

[관행/조건부] CINCINNATI Incorporated (2014), CL-400 Series Laser System Operation, Safety and Maintenance Manual, EM-557 (N-04/14), §4, 인쇄 4-3–4-5쪽, Tables 4-1, 4-2, 4-3. Table 4-3은 단일 오리피스 노즐의 질소 또는 공기에 대한 근사 필요 유량을 SCFH(standard cubic feet per hour)로 제공한다. 배관·공급 설계의 자료이며, 특정 시편 가공 중의 독립 측정값은 아니다. 원문 기준온도·압력 및 계측 불확도 not found. 노즐 직경 열의 인치를 25.4 mm/in로 환산한 값은 1.524, 2.032, 2.540 mm이다.

| 원표 압력 psi | 0.060 in SCFH | 0.080 in SCFH | 0.100 in SCFH |
|---:|---:|---:|---:|
| 15 | 87 | 164 | 230 |
| 25 | 118 | 216 | 320 |
| 50 | 192 | 345 | 530 |
| 75 | 268 | 485 | 732 |
| 100 | 342 | 624 | 939 |
| 150 | 492 | 896 | 1347 |
| 200 | 641 | 1168 | 1758 |
| 250 | 790 | 1440 | 2166 |
| 300 | 940 | 1712 | 2576 |
| 350 | 1089 | 1984 | 2984 |
| 400 | 1238 | 2256 | 3394 |

원표: https://wwwassets.e-ci.com/PDF/Preinstallation/Laser/em-557-n-04-14-cl-400-series-laser-system-operation-safety-and-maintenance-manual.pdf .

[관행] 같은 매뉴얼에는 높은 유량에서 기계 공급압과 노즐 조건을 별도 취급하는 공급 설계 예가 있다. Table 4-3의 400 psi, 0.100 in 예의 요구유량은 3394 SCFH이고 설명의 공급 입구 압력 예는 500 psi이다. 이는 해당 역사적 장비의 배관 설계 예이지 임의 장비에 해당 압력을 적용하라는 권고가 아니다. 실제 설치 시 제조사 승인 사양을 따른다. 출처: 동일 매뉴얼 §4 위 URL.

[제안/계산] 압력 표기 p를 원문 축과 동일하게 보존한 국소 선형 계수:

$$
k_Q=\frac{Q_2-Q_1}{p_2-p_1},\quad
Q(p)=Q_1+k_Q(p-p_1).
$$

| 노즐 | 200–400 psi 원표 구간 기울기 SCFH/psi | k_Q/d_n² SCFH/(psi·in²) |
|---|---:|---:|
| 0.060 in | 2.985 | 829.17 |
| 0.080 in | 5.440 | 850.00 |
| 0.100 in | 8.180 | 818.00 |

계산 근거: Table 4-3 위 URL. 이 세 조건에서 2.985–8.18 SCFH/psi는 공개 벤더 표에서 유도한 국소 기울기 범위이며 실제 C_d 측정 범위가 아니다. 직경 제곱으로 나눈 수치는 서로 가까우나 동일하지 않다. 저압 구간은 별도 보간하고, 이 수치를 다른 노즐, 다른 가스, 다른 기준 체적, 다른 압력 측정위치로 옮기지 않는다. 압력을 절대압으로 재정의하려면 계기와 원표 압력 규약을 먼저 확인한다.

[실무 격차] 학술 유량식은 정체 상태와 유효 면적을 요구하지만 현장 조건표는 동적 공급압, 노즐 구경, 요구 SCFH를 제공한다. 그러므로 벤더표는 후보 레시피이고 실제 장비의 가스 시험으로 맵을 승격해야 한다. CINCINNATI의 air-assist 자료 역시 압축기·부스터 및 공급 시스템을 다룬다: https://www.e-ci.com/air-assist-laser-cutting . 장비 입구 총 소비량, kerf로 유입되는 분율 및 유동 배출 효율의 동시 독립 측정은 not found.

### 3.3 공급사 안내 범위와 가스 조성

| 자료·기관 | 원문에 제시된 실무 범위 또는 기능 | 제한 |
|---|---|---|
| TRUMPF, Fusion cutting (연도 not found) https://www.trumpf.com/en_INT/solutions/applications/laser-cutting/fusion-cutting/ | N₂ 또는 Ar, 가스압 2–20 bar 안내 | 특정 노즐의 유량 또는 최적 압력 보장 아님 |
| Atlas Copco, Nitrogen for fabrication (연도 not found) https://www.atlascopco.com/en-uk/compressors/News-and-stories/nitrogen-for-fabrication | 일반적인 수요 예 10–50 Nm³/h, 10–30 barg | 범용 최소/최대 또는 한 장의 실제 소비량 아님 |
| Bystronic, Nitrogen generation systems (연도 not found) https://www.bystronic.com/usa/en-us/lp/nitrogen-generation-systems | NitrO2 혼합 기능의 산소 설정 1–24%, 1% 단계 | 벤더 기능/설정 범위이며 실제 성분 측정, 절단폭 계수 아님 |
| Bronkhorst FAQ (연도 not found) https://www.bronkhorst.com/service-support/faq/?question=1914 | normal/standard 기준 온도 구분 | 가스 미확인 상태에서 체적→질량 환산 금지 |
| Linde, laser cutting (연도 not found) https://www.linde-gas.com/processes/thermal-cutting/laser-cutting | 반응 절단 및 산화 없는 절단의 가스 품질과 공급 조건 안내 | 산소/질소/혼합가스 프로파일 합치지 않음 |

[제안] 압축기/발생기 전력, 구매한 가스 원가, 기계 유입 가스량은 서로 다른 장부 항목이다. 실제 구매 또는 생산량과 기계 사용량을 모두 비용화하여 이중 계산하지 않는다. 모형이 순도에 따른 품질 효과를 지원하지 않으면 gas_mix_profile=unsupported로 둔다. 산소 반응 유효 열의 실무 장비별 독립 범위, 가스 혼합비에 따른 보편 폭/드로스 계수: not found.

### 3.4 모델이 성립하지 않는 조건 및 근거 수준

| 조건 | 왜 단순 모델이 깨지는가 | 엔진 처분/근거 |
|---|---|---|
| 가스압·노즐·공급계통 변경 | 가스 공급 곡선이 달라짐 | 가스 맵 재시험, CINCINNATI §4 https://wwwassets.e-ci.com/PDF/Preinstallation/Laser/em-557-n-04-14-cl-400-series-laser-system-operation-safety-and-maintenance-manual.pdf |
| 산소와 질소 전환 | 반응열 및 산화 상태가 달라짐 | 프로파일 분리 https://www.linde-gas.com/processes/thermal-cutting/laser-cutting |
| 얇은 포일 및 다른 표면 상태 | 드로스 부착·용융물 전달 형태, 폭 변동의 모드 변화 | 박판 모델 따로 https://doi.org/10.1007/s00170-026-18426-6 |
| 피어싱/천이·코너 | 실제 속도와 공정 감시 및 레시피 상태가 달라짐 | 상태 분리 https://www.precitec.com/laser-cutting/products/automation-process-monitoring/ ; https://www.trumpf.com/en_INT/products/machines-systems/2d-laser-cutting-machines/autonomous-laser-cutting-web-special/ |
| 재질 및 두께 레시피 밖 | 공급 조건표가 여러 변수에 종속됨 | 외삽 대신 미지원 https://static.prd.echannel.linde.com/wcsstore/FI_REN_Industrial_Gas_Store/pdf/FI/Laser_cutting_process_EN_web_tcm634-668992.pdf |
| 상면 홈은 있지만 부품 분리 안 됨 | 폭 측정이 실제 관통과 동일하지 않음 | 관통 검사 독립 https://sigarra.up.pt/faup/pt/pub_geral.show_file?pi_doc_id=363636 |

공개 표준·장비 사양에 근거한 보편 물리 계수의 독립 측정 허용 범위는 not found. 현장 권장 조건의 범위를 그대로 모델 정확도의 검증 범위라고 명명해서는 안 된다.

## 4. 현장 장비는 절단 실패를 어떻게 다루는가

[관행/조건부] TRUMPF의 autonomous laser cutting 설명은 공정 상태에 따라 이송속도를 제어하고, 절단 오류가 임박하거나 발생할 때 장비가 대응하는 기능을 설명한다. 제조사 설명에 따르면 Active Speed Control은 노즐을 통한 공정 관측으로 초당 수백 회 속도를 조절하며 소재 두께/표면 상태의 차이에도 대응한다. Smart Rerun 등은 중단 뒤 재가공 또는 작업 이동을 지원하는 기능이다. 이러한 내용은 제품 기능에 대한 벤더 주장이고 독립 비교시험의 불량률 수치는 아니다. 원문: https://www.trumpf.com/en_INT/products/machines-systems/2d-laser-cutting-machines/autonomous-laser-cutting-web-special/ .

[관행/조건부] Precitec의 automation and process monitoring 페이지는 PierceTec 등으로 피어싱 종료를 감시하고 절단 단절을 검출하는 구성을 안내한다. 검출 오류·미검출 오류의 원시 데이터, 개별 재질별 confusion matrix, 검출 지연 분포, 공개 교정 시험용 원시 시계열: not found. 출처: https://www.precitec.com/laser-cutting/products/automation-process-monitoring/ .

[제안] 관통 레이블은 센서의 warning 자체가 아니라 실제 관통/분리 검사로 정의한다. 다음 4개를 별개로 유지한다.

- predicted_energy_gate: fail/pass/unknown — 물리적 목표 단면 에너지 검사.
- predicted_through: no/yes/unknown — 보정된 레시피·관통 게이트 결과.
- observed_cut_alarm: yes/no/missing — 장비 공정 감시 이벤트.
- inspected_separation: no/yes/unknown — 실물 관통 및 분리 검사 결과.

경보가 없음을 합격으로 자동 처리하지 않는다. 피어싱 불량→재시도→정상절단, 주행 중 관통 상실→정지→재시도 같은 이벤트는 장부에 연결하지만 제어 알고리즘 자체는 벤더 소유 기능을 그대로 재현한다고 주장하지 않는다. 경보의 민감도/특이도, 오검출 비용은 직접 측정해 등록한다. 근거는 위 두 벤더 자료와 Fabião 실패 사례이다: https://sigarra.up.pt/faup/pt/pub_geral.show_file?pi_doc_id=363636 .

## 5. (d) 속도별 절단폭·드로스 공개 실측 — 원시 위치와 한계

### 5.1 신규 산업 응용: 연료전지용 100 µm 스테인리스 포일

Suwito, Brueckner, Kaplan (2026), International Journal of Advanced Manufacturing Technology 145, 3839–3854. Fraunhofer IWS가 참여한 연료전지 bipolar plate 관련 얇은 금속 포일 절단 연구. 공개 원문 https://doi.org/10.1007/s00170-026-18426-6 ; PDF https://link.springer.com/content/pdf/10.1007/s00170-026-18426-6.pdf .

[직접 실험/조건부] 무코팅 AISI 316, 두께 100 µm, IPG YLR-300-MM-AC-Y14(정격 300 W), Precitec HP-SSL-PLUS 헤드, Isel FlatCom, 초점 직경 62.5 µm, 상면 초점, 1 mm 노즐과 1 mm 간격, 질소 5 bar, CW라는 시험 구성이다. Table 2(인쇄 p.3842, PDF 인덱스 3)에서 선정된 조건:

| case | P W | v m/min | 입사 선에너지 kJ/m (원표/단위계산) |
|---:|---:|---:|---:|
| 1 | 200 | 2.7 | 4.44 |
| 2 | 200 | 6 | 2.00 |
| 3 | 200 | 9 | 1.33 |
| 4 | 200 | 12 | 1.00 |
| 5 | 250 | 2.7 | 5.56 |
| 6 | 250 | 6 | 2.50 |
| 7 | 250 | 9 | 1.67 |
| 8 | 250 | 12 | 1.25 |

출처: Suwito et al. (2026) Table 2 https://doi.org/10.1007/s00170-026-18426-6 . 수치 P/v는 입사 선에너지이며 흡수 선에너지가 아니다.

| 요청 항목 | 원문에서 확인한 근거 | 이용 판단 |
|---|---|---|
| 속도별 드로스 | Fig.8(a),(b), 인쇄 p.3846, PDF 인덱스 7. 드로스 개별 직경 분포가 약 220–420 µm, 대표 빈도 약 260 µm | 직경 지표, 높이/질량과 혼용 금지 |
| 속도별 kerf | Fig.9, 인쇄 p.3847, PDF 인덱스 8. 선에너지와 폭 관계 및 안정/불안정 모드 | 그림의 개별 case 좌표 수치 not found; 그래프 열람 위치를 남김 |
| 측정법 | 하면 광학현미경 영상과 ImageJ, 절단폭은 절단당 10개 지점; 드롭렛은 서로 수직인 두 방향의 치수 평균 | 공간 표본의 정의가 중요 |
| 변동 | 안정과 불안정 절단 폭의 공간 표준편차 예 약 9 µm 대 약 72 µm | 절단폭 자체의 공간적 변동, 계측기 불확도 아님 |
| 계측 불확도 | 폭·드로스 계측기의 교정 확장불확도 | not found |
| 원시 데이터 | 자료 가용성은 교신저자에게 합리적 요청 시 제공되는 형태 | 공개 다운로드 가능한 완전한 raw table not found |

근거: https://link.springer.com/content/pdf/10.1007/s00170-026-18426-6.pdf ; https://doi.org/10.1007/s00170-026-18426-6 . 그림 좌표와 표준편차를 혼동하지 않으며 논문에 서술된 숫자만 사용했다. 정확한 speed별 수치쌍을 직접 전사할 수 없었던 항목은 not found. PDF 화면 확인 실패가 이 제한의 한 원인이다.

[조건부] 이 연구에서는 일정한 입력에서도 안정/불안정 형태가 관찰되고 용융물 배출 개선을 위한 더 높은 압력(시험에서 20 bar까지)이 문제를 일률적으로 해결하지 못했다고 논의한다. 저자들이 설명하는 박판의 용융물 형성·부착 메커니즘은 두꺼운 판재의 정상 절단 레시피를 그대로 전이하기 어려운 이유다. 따라서 가스량이 많다고 드로스가 반드시 감소한다고 하드코딩하지 않는다. 박판 무코팅 결과를 배터리 집전체·복합 전극 코팅의 모델 계수로 전용하는 것은 검증되지 않았다. 출처: https://doi.org/10.1007/s00170-026-18426-6 .

### 5.2 신규 산업 실험실 자료: AISI 304 튜브, 실제 숫자쌍과 분리 실패

Alexandre Miguel de Almeida Fabião (2022), 석사학위논문, Faculdade de Engenharia da Universidade do Porto, INEGI 산업 응용 실험실. 공개 PDF https://sigarra.up.pt/faup/pt/pub_geral.show_file?pi_doc_id=363636 . 학위논문 실험이며 피어리뷰된 독립 판재 실험으로 격상하지 않는다.

[직접 실험/범위 제한] AISI 304 튜브 벽두께 3 mm, 3 kW CW Rofin FL030, LaserMech FiberCUT ST 헤드, 원추형 1.5 mm 노즐, 1 mm 간격, 질소 보조가스. Table 10(인쇄 p.41), §4.2.3, Table 20(인쇄 p.48). 원문 표의 9개 조합에서 속도와 kerf 및 드로스 높이가 함께 보고된다. 튜브는 평판이 아니므로 데이터는 실무 품질검사 및 비전이성 검증에만 이용한다.

| case | v m/min | 원문 초점 mm | 보고 p bar | kerf µm | 드로스 높이 µm |
|---|---:|---:|---:|---:|---:|
| C1 | 4 | −2 | 14 | 292.94 | 350.56 |
| C2 | 4 | −1 | 16 | 301.99 | 301.50 |
| C3 | 4 | 0 | 18 | 314.45 | 300.02 |
| C4 | 5 | −1 | 14 | 640.11 | 300.56 |
| C5 | 5 | 0 | 16 | 543.59 | 402.96 |
| C6 | 5 | −2 | 18 | 476.59 | 300.03 |
| C7 | 6 | 0 | 14 | 541.06 | 300.04 |
| C8 | 6 | −2 | 16 | 531.86 | 300.26 |
| C9 | 6 | −1 | 18 | 532.94 | 300.05 |

원문 Table 20: https://sigarra.up.pt/faup/pt/pub_geral.show_file?pi_doc_id=363636 . 초점 부호를 원문 표기 그대로 저장하고 장비 간 부호 전이 금지.

[직접 실험] §4.2.3(인쇄 pp.39–40): Olympus SZH와 Leica MC170HD 5 MP 카메라, 영상 스케일 및 ImageJ, 절단폭의 등간격 10개 지점 측정. 절단폭/드로스의 교정 확장불확도 및 전체 raw image 좌표 데이터: not found. 카메라 화소 수는 길이의 측정 불확도가 아니다. 다른 표면 조도 계측기의 분해능을 폭 계측 불확도로 전용하지 않는다. §4.3의 실험 분석은 가속/감속을 제외한 영역에 주목한다. 출처: 동일 학위논문 PDF 위 URL.

[계산/조건부] 속도 레벨별 단순 평균(각각 3개의 다른 초점/압력 조합을 포함):

| v m/min | 평균 kerf µm | 평균 드로스 높이 µm |
|---:|---:|---:|
| 4 | 303.13 | 317.36 |
| 5 | 553.43 | 334.52 |
| 6 | 535.29 | 300.12 |

폭 평균의 레벨별 유한차분은 +250.30 및 −18.14 µm/(m/min)이다. 이 숫자는 공개 Table 20에서 계산한 것이며 속도 단독 계수 또는 특정 설정에서의 국소 미분값이 아니다. L9 조합에서 각 속도 레벨에 다른 초점/압력 설정이 포함되고 상호작용이 분리되지 않는다. 두께가 동일한 평판의 회귀에도 이 숫자를 넣지 않는다. 자료 출처: 위 PDF Table 20.

[직접 관측/중요한 실패] 동일 논문 Table 22의 S275JOH 탄소강 튜브 C1 사례에서 3 kW, 2 m/min, 원문 초점 +1 mm, O₂ 0.9 bar의 kerf 보고값은 956.62 µm이나 절단한 사각형을 떼어낼 수 없었다. 해당 드로스/조도값은 누락. 이는 폭이 양수로 관측되어도 완전 분리가 확인되지 않는다는 직접적인 실무 반례이다. 원문: https://sigarra.up.pt/faup/pt/pub_geral.show_file?pi_doc_id=363636 . 평판으로 수치 전이하지 말고 회귀 테스트의 불완전 분리 이벤트 사례로 사용한다.

### 5.3 추가 평판 연구와 공개 수치의 경계

Ali et al. (2025), Scientific Reports 15, 41036, https://www.nature.com/articles/s41598-025-24932-6 . 4 mm AISI 304, 2 kW, 14 bar, 속도 1.5–3.5 m/min의 절단폭 연구. §3 및 Fig.7의 초점 설정은 퍼센트로 표시되어 실측 초점 mm로 직접 환산할 수 없다. 시작·중간·종료 지점의 폭을 Moticam2300 계측으로 측정하는 방법이 서술된다. 본문과 초록/결론의 초점 수준-폭 대응을 일관되게 확인하기 어려운 부분이 있어 정량 보정용 데이터로 채택하지 않는다. 드로스 높이의 speed별 수치쌍, 교정 확장불확도 not found. 출처: 위 원문.

선행 M116 일반 보고서에 이미 전사된 Vora, Chaudhari, Patel, Pimenov, Patel, Giasin, Sharma (2021), Metals 11, 1461의 Ti6Al4V 평판 자료는 본 관점에서 중복 전사를 하지 않는다. 이 자료를 평판 절단폭·드로스의 숫자쌍에 대한 공개 대체 근거로 연결한다. 원문 Table 2–3, Table 10: https://doi.org/10.3390/met11091461 ; https://pure.port.ac.uk/ws/portalfiles/portal/42752603/metals_11_01461.pdf . 선행 보고서 §6에 해당 표의 수치 및 정의의 공백이 정리되어 있다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M116/webgpt.md . 이번 신규 벤더 자료에서 독립 측정 불확도까지 있는 속도별 평판 kerf·드로스·실제 가스유량의 완전 동기화 원표는 **not found**. 이를 튜브 데이터 또는 벤더 요구유량표로 대체했다고 주장하지 않는다.

## 6. 장비 프로파일 및 공장 엔진 연결 [제안]

### 6.1 정적 프로파일과 상태

| 데이터 | 필드 예 | 검증 규칙 |
|---|---|---|
| identity | machine_id, source_type, head_id, nozzle_id, material_lot, thickness | 한 필드라도 전이 위험이 있으면 해당 profile version 재확인 |
| optics | P_measured, waist, caustic, z_f, beam_definition, wavelength | 광출력/전력, 명령/실측 분리 |
| gas | gas_id, composition, p_location, p_reference, Q_reference, calibration_id, flow_map | 체적 기준 조건 또는 질량 단위 확인 |
| motion | x(t), v(t), path_segment, acceleration, controller_event | 정상 이송과 천이 분리 |
| recipe | validated domain, width_map, dross_map, through_map, energy_parameters | 데이터 출처/불확도/실패점 기록 |
| observable | w_t,w_b,D_h,D_d,through,alarm,energy_J,gas_kg | 정의·단위·분모·유효 여부 별도 |
| evidence | source_url, table/figure, test_id, source_class, calibration_hash, approval | 벤더 안내/실측/합격 승인 단계 구분 |

설계 근거: ISO 15616-3 https://www.iso.org/standard/28421.html ; Linde Table 3 https://static.prd.echannel.linde.com/wcsstore/FI_REN_Industrial_Gas_Store/pdf/FI/Laser_cutting_process_EN_web_tcm634-668992.pdf ; CINCINNATI Table 4-3 https://wwwassets.e-ci.com/PDF/Preinstallation/Laser/em-557-n-04-14-cl-400-series-laser-system-operation-safety-and-maintenance-manual.pdf ; Precitec https://www.precitec.com/laser-cutting/products/automation-process-monitoring/ .

상태 전이: setup → preflow → pierce → cut → ramp/corner → cut → postflow → inspect → complete/rework/fail/unknown. 각 상태는 소모 원장과 제품 상태를 개별적으로 업데이트한다. 분리된 제품과 스크랩의 형상을 CAD 경로 결과로 확정하는 것은 모든 필수 윤곽의 관통과 검사에 종속된다. 실패한 구간의 비용은 삭제하지 않는다.

### 6.2 이산 시간 적분

$$
\Delta E_{{\rm inc},k}=P_k\Delta t_k,\quad
\Delta M_{g,k}=\dot m_{g,k}\Delta t_k,\quad
\Delta L_k=v_k\Delta t_k .
$$

P_k [W], ṁ_g,k [kg/s], v_k [m/s], Δt_k [s]. 이 식은 해당 소구간의 대표값이 적절한 경우이다. 한 작업의 E_inc 및 M_g는 모든 상태의 합, kerf 폭은 실제 정상 관통 길이 가중 평균이다. 공장/물류 시계의 큰 tick을 절단의 물리 시간 해상도로 기계적으로 적용하지 않는다. 해당 작업의 밸브/피어싱/레이저/이송 이벤트에서 적분 구간을 분할하고 마지막 남은 시간을 처리한다. 외부 솔버가 필요 없는 레시피 기반 작업도 state save/restore 시 에너지·가스 누적값, 절단 경로 커서, 검사 상태, 가스 기준조건, 프로파일 버전을 보존한다. 이는 프로젝트 공통 엔진의 물리 시간·상태 소유권·재현성 목표에 맞춘 구현 제안이며 실제 구현 완료가 아니다.

[제안] 모델이 지원하지 않는 천이 구간에 대해서는 해당 구간의 품질은 unknown이지만, 실제 계측된 가스 및 광에너지 적분은 수행할 수 있다. 구간 품질 미지원과 자원 원장 완전성을 분리한다. 근거: ISO 15616-2 https://www.iso.org/standard/28420.html?browse=tc ; Precitec https://www.precitec.com/laser-cutting/products/automation-process-monitoring/ ; TRUMPF https://www.trumpf.com/en_INT/products/machines-systems/2d-laser-cutting-machines/autonomous-laser-cutting-web-special/ .

### 6.3 정규화 원장과 품질 불합격

$$
g_L=V_{\rm ref}/L_{\rm cmd},\quad
g_{\rm good}=M_g/N_{\rm accepted},\quad
C_g=\sum_i c_i M_{g,i}.
$$

g_L [m³/m, 지정 기준조건]는 명령 길이당 전체 가스; g_good [kg/합격품]는 모든 작업 시도에 사용한 가스/합격품 수; N_accepted=0이면 null. c_i [통화/kg]는 가스별 해당 비용 경계의 단가. 경로 진행 중 관통 길이당 가스량을 별도 내보낼 수도 있으나 분모를 명시한다. 실패·재작업 비용을 포함한 비교에서 동일 소비를 두 번 비용 처리하지 않는다. Linde 조건표와 CINCINNATI 원표는 이 원장의 정상구간 baseline으로만 쓰고 실제 작업 전체 누적 가스로 검증된 것은 아니다. 출처: 위 두 제조사 PDF.

## 7. (e) 검증: 벤더 표 보류점과 미공개 현장 인수시험

### 7.1 가스 맵의 재현 가능한 보류 계산(사후 점검)

[제안/계산] V-GAS-P01. CINCINNATI Table 4-3의 0.080 in 노즐, 질소/공기 보고 표에서 50 psi의 345 SCFH와 150 psi의 896 SCFH만 선형 보정점으로 삼고, 100 psi를 보류점으로 계산한다. 압력은 원표 스케일, 조성 및 기준 체적은 원표와 같은 것으로 한정한다.

$$
\hat Q(p)=69.5+5.51p\quad[\mathrm{SCFH}],\quad p[\mathrm{psi}].
$$

가상 시험 입력 이력: gas-on 안정 상태 100 psi를 60 s 유지, 레이저 off, 일정 노즐, 온도 및 기준 조건 동일 가정. 60 s는 본 보고서의 적분 테스트 설계값이지 실제 벤더 시험 지속시간이 아니다.

| 출력 | 예측 | 원표 보류값/그 환산 | 예측−비교값 |
|---|---:|---:|---:|
| 유량 SCFH | 620.5 | 624 | −3.5 SCFH (−0.561%) |
| 가상 60 s 체적 scf | 10.34167 | 10.40000 | −0.05833 scf |

입력 및 비교값 출처: https://wwwassets.e-ci.com/PDF/Preinstallation/Laser/em-557-n-04-14-cl-400-series-laser-system-operation-safety-and-maintenance-manual.pdf . 상대오차의 분모는 624 SCFH. 계산 값은 동일 표 내부의 보간 오차이며 실제 절단 가스 예측의 독립 검증이 아니다. 표를 이미 열람했고 측정기 불확도 및 사전 제품 요구사항을 확보하지 못했으므로 **판정 NOT_EVALUATED**. 이 점의 오차를 근거로 허용치를 사후 설정하지 않는다.

### 7.2 진짜 현장 가스 보류시험 V-GAS-BLIND-01

[제안] 동일 기계와 노즐별 가스 전용 시험의 절차를 먼저 동결한다. CO₂ 장비에 대한 ISO 15616-3의 공개 가스 계측 시험 절차를 참조하되 파이버 장비 적용은 시험 책임자가 승인한다. https://www.iso.org/standard/28421.html ; https://cdn.standards.iteh.ai/samples/28421/95bd12bcdb58403e90b61373a811cf77/ISO-15616-3-2003.pdf .

| 시간 | 입력 이력 | 예상 출력/측정 |
|---|---|---|
| t<0 | 실제 노즐 ID, 가스 조성, 유량계 교정정보, 압력계 위치 및 기계 승인 압력 범위 등록 | 초기 상태 |
| gas-on | 레이저 off, 공작물 없음, 보류 압력 p*로 전환(실제 승인 범위 내) | 밸브·압력·유량 천이 로그; 정상 맵과 분리 |
| 안정 구간 | 첫 판독은 2 s 이후, 이어 60 s의 실측 압력/온도/유량을 기록 | Q_ref(t), ṁ(t), ∫ṁdt; 모델의 Q 예측은 보류 관측값 공개 전 동결 |
| gas-off | 후행 로그 및 잔류 흐름 기록 | 모델이 지원하지 않는 천이는 unknown; 작업 전체 누적량은 계측 가능 |

p*는 실제 장비 승인된 영역 내부에서 보정에 사용하지 않은 압력으로, 데이터 담당자가 미리 선정한다. 실험 전 모델 파라미터와 기기 교정, 단위 및 기준조건, 예측 파일 hash, 누적가스 허용오차를 봉인한다. 정상 유량 오차 [kg/s], 누적가스 [kg], 기준 체적 [m³, 기준조건 명시]. 추가 보류 시험은 독립 노즐 또는 교체 후 맵에서 시행한다. 압력 세팅의 숫자, 기계 ID, 실제 실험 결과, 교정 불확도 및 승인 허용치: not found. 합격 여부 NOT_EVALUATED.

### 7.3 새 평판의 블라인드 검증 V-FLAT-BLIND-01

[제안] 튜브 데이터와 다른 독립 평판을 사용한다. 재료의 예시는 AISI 304 3 mm 평판이며, 실제 장비 레시피·광출력·초점·가스 조건·노즐을 승인한 시험기관이 결정한다. Fabião의 3 mm 튜브 조건은 검증용 비교 근거일 뿐 평판의 승인 레시피가 아니다: https://sigarra.up.pt/faup/pt/pub_geral.show_file?pi_doc_id=363636 .

다음은 시뮬레이터 입력 이력의 예시이며 실제 실행할 운전 레시피가 아니다. 두 속도 4, 5 m/min은 설계 예시로서 실제 선택은 OEM과 시험기관 승인 영역 내에서 결정하고 모델 동결 전에 등록한다.

| 정상구간 시간 s | 경로/입력 | 예측 항목 |
|---|---|---|
| t<0 | 두께 지도, 초기 온도, lot, 실제 caustic, nozzle_id, 가스 유량계 교정, 기준조건, 레이저 off, 가스 준비 | 초기 상태, 데이터 완전성 |
| 피어싱 | 승인된 실제 P(t), p(t), gas(t), pierce sensor 이력 | 에너지/가스, pierce 완료/실패; 정상 폭 식 미적용 |
| 0–1.5 | L₁=100 mm, v₁=4 m/min(설계값); P₁(t), z_f, p₁(t) 및 조성은 승인 레시피와 실측 기록 | top/bottom kerf, 드로스 높이, 관통, 가스 |
| 천이 | 실제 가속 및 경로 이력을 별도 시간축으로 기록; 시간은 임의 고정하지 않음 | 지원여부, 자원 적분, 관통 상태 |
| 천이 이후 정상 1.2 s | L₂=100 mm, v₂=5 m/min(설계값); 다른 입력은 등록된 상태 | 동일 지표 |
| 종료 | 실제 laser-off, postflow, 검사 | 누적 자원, 전체 분리와 품질 결과 |

시간 1.5 s 및 1.2 s는 각각 L/v를 계산한 값이다. 실제 작업 시간은 천이·피어싱·가스 선후행을 포함하며 정상 시간의 합과 같지 않다. P(t)와 실제 가스 계측값 및 광학 정보가 없는 경우 입력 완전성 blocked. 실측값 not found. 모델의 held-out 관측값을 확인하지 않고 다음을 사전 등록한다.

1. 독립 lot 및 시험 시편 ID, 시험 순서와 반복수 n, 정상 구간 및 실패 경계의 포함 여부. 반복수는 요구하는 통계 정밀도와 시험 비용으로 사전 결정한다. 범용 n not found.
2. 초점·압력 좌표와 교정의 유효성, 동기화, 데이터 누락 처리, 모델 버전·프로파일·코드 hash를 확정한다.
3. 폭 상단/하단 각각 [µm] 및 필요 시 단면 적분 A_k [mm²], 높이 정의가 고정된 드로스 D_h [µm], 실물 분리 관측 yes/no, 전체 가스 [kg/작업], 구간 가스 [kg/s]를 예측한다. 폭·드로스의 교정 영상 계측 위치는 동일한 x에 대응시킨다. 그림의 드롭렛 직경을 높이로 대체하지 않는다.
4. 독립 검사 담당자가 실제 결과를 보관하고 예측 파일·허용치·계측법을 해시로 봉인한 뒤 결과를 비교한다. 불합격/미관통/누락 시편을 삭제하지 않는다.
5. 결과 열람 전 사용 목적에 맞는 허용치와 판정 규칙을 확정한다. 장비 레시피 승인과 모델 예측 오차 합격은 별도다.

실제 독립 블라인드 검증 실행 및 결과: **not found/미수행**. 학위논문의 기존 실패 사례와 신규 평판의 보류 시험은 별개의 검증 유형이다. 검사 관련 근거: https://www.iso.org/standard/60321.html ; https://www.iso.org/standard/70137.html ; https://doi.org/10.1007/s00170-026-18426-6 .

### 7.4 허용오차의 선결정 및 측정불확도

[제안] 실측값 y_i, 예측값 ŷ_i, 독립 시편 수 n:

$$
e_i=\hat y_i-y_i,\quad
\mathrm{bias}=\frac{\sum e_i}{n},\quad
\mathrm{MAE}=\frac{\sum |e_i|}{n},\quad
\mathrm{RMSE}=\sqrt{\frac{\sum e_i^2}{n}}.
$$

폭/드로스: µm; 단면: mm²; 유량: kg/s; 누적 가스: kg. 상대오차는 y_i>0인 경우만 100e_i/y_i [%]. n은 독립 시편 수이지 동일 시편의 10개 측정 지점 수가 아니다. 구간별 오차와 시편 단위 집계를 모두 저장한다.

관통 실패의 검출은

$$
r_{\rm falsepass}=\frac{N(\text{실측 실패, 예측 성공})}{N(\text{실측 실패})},\quad
r_{\rm unknown}=\frac{N(\text{예측 unknown})}{N(\text{사전등록 전체 시편})}.
$$

실패가 하나도 없는 세트의 false-pass 분모는 0이라 null, 완전한 안전성 증거가 아니다. 판정 불능 표본 수는 반드시 보고한다.

허용오차 사전 결정 절차:

| 출력 | 선결정 기준 | 수치 결정 상태 |
|---|---|---|
| 상·하단 폭 | 도면의 치수 공차와 kerf 보정의 영향 예산; 모델에 배정할 몫 f_w를 사전 승인. T_w=f_w B_w, B_w [µm]는 해당 폭 오차 예산 | 실제 도면/예산 not found |
| 드로스 높이 | 납품 요구·후속 디버링·표면 조립 요구로부터 오차 예산 T_D [µm] 설정. 제품의 D_h 상한과 예측 오차 허용치는 분리 | 실제 요구 not found |
| 누적 가스 | 단위 비용 c_g [통화/kg], 작업당 장부 허용오차 B_C [통화]로부터 T_g=B_C/c_g [kg], c_g>0 | 단가/장부 오차 예산 not found |
| 관통 | 실제 분리 실패의 false-pass 및 unknown 허용 위험을 품질 책임자가 설정; 위험에 맞춰 독립 시험수 결정 | 승인 위험/반복수 not found |

계측불확도를 고려한다. 독립 예측 입력 전파 표준불확도 u_pred와 계측 표준불확도 u_meas이면 u_e=√(u_pred²+u_meas²). 상관성이 있을 때는 공분산을 포함한다. 사전 지정한 확장계수 k에서 U_e=k u_e. 본 보고서의 보수적 모델 오차 판정 제안:

$$
|e_i|+U_{e,i}\le T_y\Rightarrow \mathrm{pass},\qquad
|e_i|-U_{e,i}>T_y\Rightarrow \mathrm{fail}.
$$

나머지는 indeterminate. 이 식은 프로젝트가 선택할 가드밴드 예이며 ISO 14253-1이나 JCGM이 특정 레이저 모델에 대해 이 숫자 또는 유일한 규칙을 의무화했다는 뜻이 아니다. 제품 적합성 판정과 모델 정확도 판정은 다른 대상이다. 교정 불확도 미확보, 승인 허용치 부재, 미공개 실험 미수행 중 하나라도 해당하면 NOT_EVALUATED. 근거: ISO 14253-1:2017 https://www.iso.org/standard/70137.html ; JCGM 100:2008 GUM https://doi.org/10.59161/JCGM100-2008E ; JCGM 106:2012 https://doi.org/10.59161/JCGM106-2012 .

## 8. 실무와 학술의 차이, 채택/보류 판정

| 항목 | 현장 공개자료에서 관찰한 방식 | 우리 엔진의 간극과 처리 |
|---|---|---|
| 출력/초점 | OEM 레시피와 실제 빔 측정 장비가 별개 | 실측 caustic 및 입사 출력이 없으면 물리 정확도 미승인 |
| 가스 | 공급 필요량·노즐 구경·압력표가 존재 | 표의 예시값을 현장 계측값으로 위장하지 않음 |
| 관통 | 피어싱/절단 감시와 실제 부품 검사 | 에너지 충족만으로 합격 처리 금지 |
| kerf | 공정 설정 및 측정 방법은 장비별, 폭의 상·하단 및 평균 정의 차이 | 정의 및 단위 태깅, 레시피 보간 |
| 드로스 | 사진/직경/높이 등 서로 다른 지표 사용 | 동일 지표끼리만 보정·채점 |
| 공정영역 | 가스 종류, 두께, 노즐 등에 따라 개별 설정 | 물리적 유효영역을 장비/재질별 명시 |
| 품질 | 제품 기하 표준과 인수시험이 서로 다른 계약 | 모델 합격 기준을 결과 열람 전에 별도 승인 |

근거: PRIMES https://www.primes.de/en/products/beam-distribution/focus-measurement/focusmonitor-fm.html ; CINCINNATI https://wwwassets.e-ci.com/PDF/Preinstallation/Laser/em-557-n-04-14-cl-400-series-laser-system-operation-safety-and-maintenance-manual.pdf ; Linde https://static.prd.echannel.linde.com/wcsstore/FI_REN_Industrial_Gas_Store/pdf/FI/Laser_cutting_process_EN_web_tcm634-668992.pdf ; TRUMPF https://www.trumpf.com/en_INT/products/machines-systems/2d-laser-cutting-machines/autonomous-laser-cutting-web-special/ ; Precitec https://www.precitec.com/laser-cutting/products/automation-process-monitoring/ ; Suwito et al. https://doi.org/10.1007/s00170-026-18426-6 ; ISO https://www.iso.org/standard/60321.html ; https://www.iso.org/standard/28421.html .

권장 등록 상태 [제안]:

- laser_cut_conservation_core: governing_equation; 코드 검증 및 실제 예측 검증 별도.
- CINCINNATI_CL400_gas_table: vendor_reference; 사후 표 보간 점검 완료; 실측 검증 pending.
- Linde_stainless_N2_recipe: vendor_reference; 기준 체적 조건 및 개별 장비 확인 pending.
- foil316_100um: industrial_application_experiment; raw speed-width-dross table/uncertainty not found.
- Fabião_tube_AISI304: laboratory_tube_dataset; 평판 보정 금지; 분리 불량 분류의 증거.
- flat_kerf_dross_profile: 선행 M116 수치 자료 활용 가능, 신규 실무 데이터 보완 및 독립 검증 pending.
- oxygen_mix, pierce_transient, coated_battery_electrode: 별도 모델, 여기서 미검증.
- 전체 공정: **후보 채택/실제 독립 정확도 승인 보류**.

## 9. 신규 주요 근거와 접근 수준

| 저자/기관·연도·출처 | 종류/확인 위치 | URL |
|---|---|---|
| ISO, 2003, ISO 15616-1/-2/-3 | CO₂ 장비 인수시험, 특히 Part 3의 가스압·유량 시험 | https://www.iso.org/standard/28397.html ; https://www.iso.org/standard/28420.html?browse=tc ; https://www.iso.org/standard/28421.html |
| ISO, 2003, ISO 15616-3 공개 미리보기 | §3–5.2.3, 부분 본문; 정식 판본 전체 not found | https://cdn.standards.iteh.ai/samples/28421/95bd12bcdb58403e90b61373a811cf77/ISO-15616-3-2003.pdf |
| ISO, 2002, ISO 17658 | 열절단 불완전부 용어 분류 | https://committee.iso.org/standard/29996.html?browse=tc |
| ISO, 2017, ISO 14253-1 | GPS 적합성 판단 | https://www.iso.org/standard/70137.html |
| ISO, 2010, ISO 8573-1 | 압축공기 오염 등급 | https://www.iso.org/standard/46418.html |
| CINCINNATI Incorporated, 2014, CL-400 manual EM-557 | 공급 설계, Table 4-3, 인쇄 4-3–4-5쪽 | https://wwwassets.e-ci.com/PDF/Preinstallation/Laser/em-557-n-04-14-cl-400-series-laser-system-operation-safety-and-maintenance-manual.pdf |
| Linde, Laser cutting process, 연도 not found | 기술 핸드북 Table 3 p.15, Figs.11–13 | https://static.prd.echannel.linde.com/wcsstore/FI_REN_Industrial_Gas_Store/pdf/FI/Laser_cutting_process_EN_web_tcm634-668992.pdf |
| Linde, Laser cutting, 연도 not found | 가스 공정 안내 | https://www.linde-gas.com/processes/thermal-cutting/laser-cutting |
| TRUMPF, Fusion cutting 및 autonomous laser cutting, 연도 not found | 가스/장비 공정 감시 설명 | https://www.trumpf.com/en_INT/solutions/applications/laser-cutting/fusion-cutting/ ; https://www.trumpf.com/en_INT/products/machines-systems/2d-laser-cutting-machines/autonomous-laser-cutting-web-special/ |
| Precitec, automation and process monitoring, 연도 not found | 피어싱·절단 단절 감시 | https://www.precitec.com/laser-cutting/products/automation-process-monitoring/ |
| PRIMES, FocusMonitor, 연도 not found | 실제 초점 영역 측정 장비 | https://www.primes.de/en/products/beam-distribution/focus-measurement/focusmonitor-fm.html |
| Atlas Copco, Nitrogen for fabrication, 연도 not found | 가스 공급 수요 예시 | https://www.atlascopco.com/en-uk/compressors/News-and-stories/nitrogen-for-fabrication |
| Bystronic, Nitrogen generation systems, 연도 not found | 혼합가스 설정 기능 | https://www.bystronic.com/usa/en-us/lp/nitrogen-generation-systems |
| Bronkhorst FAQ, 연도 not found | normal/standard 기준조건 | https://www.bronkhorst.com/service-support/faq/?question=1914 |
| Suwito, Brueckner, Kaplan, 2026, International Journal of Advanced Manufacturing Technology 145, 3839–3854 | 산업 응용 박판, Table 2 및 Figs.8–9; 공개 원문 | https://doi.org/10.1007/s00170-026-18426-6 ; https://link.springer.com/content/pdf/10.1007/s00170-026-18426-6.pdf |
| Fabião, 2022, FEUP 석사학위논문, INEGI | 튜브 가공 실험, §4.2.3, Tables 10,20,22 | https://sigarra.up.pt/faup/pt/pub_geral.show_file?pi_doc_id=363636 |
| Ali et al., 2025, Scientific Reports 15, 41036 | 평판 kerf 실험, Fig.7; 초점 정의 불일치 가능성으로 보정 보류 | https://www.nature.com/articles/s41598-025-24932-6 |

## 10. 한계와 이번 관점에서 바뀐 점

공개 표준은 전체 유료 본문이 아닌 범위/공개 미리보기를 이용한 부분이 있다. PDF 캡처 실패로 Fig.8–9의 개별 좌표, 벤더 그림의 원시 수치, 계측 불확도는 확보하지 못했다. 가스 벤더표의 기준 체적 조건, 독립 실제 유량 및 절단폭·드로스 정합 데이터도 일부 not found. 공개된 산업 튜브 실험을 판재 모델로 옮기지 않았으며, 신규 평판 데이터의 정확한 숫자쌍이 부족한 항목은 선행 보고서의 공개 Ti6Al4V 표를 참조하도록 남겼다. 장비 제조사의 설명은 제품 기능에 관한 1차 자료이지만 제조사 간 비교 성능이나 보편 정확도를 입증하는 독립 자료가 아니다. 실제 현장 블라인드 실험은 미수행이다. 압력 및 속도 숫자는 문헌 또는 계산 예시이고 실행 레시피 승인과 별개다.

이 관점의 핵심 변화는 더 복잡한 이론이 아니라 **레시피의 출처와 적용 영역, 유량 계기의 기준조건, 절단 실패의 검사 레이블, 사전 승인한 오차 계약**을 모델 파라미터와 동일한 중요도로 등록하는 것이다.

## 11. 최종 권고 ↔ 근거 URL 대응표

| 우리 경우에 바뀌는 점 | 근거 URL |
|---|---|
| 장비별 CO₂ 인수시험을 참조해 무가공 가스 맵과 실제 절단 중 로그를 분리 검증하고 파이버 장비에 무조건 적용하지 않음 | https://www.iso.org/standard/28421.html ; https://cdn.standards.iteh.ai/samples/28421/95bd12bcdb58403e90b61373a811cf77/ISO-15616-3-2003.pdf |
| 실제 노즐·동적 압력의 유량 맵을 우선 사용하며 공급 필요량 표를 실측과 구분 | https://wwwassets.e-ci.com/PDF/Preinstallation/Laser/em-557-n-04-14-cl-400-series-laser-system-operation-safety-and-maintenance-manual.pdf |
| 공급사 두께별 레시피를 후보로 저장하고 Q/(60v)로 길이당 자원을 계산; 흡수율·폭 계수를 표에서 추측하지 않음 | https://static.prd.echannel.linde.com/wcsstore/FI_REN_Industrial_Gas_Store/pdf/FI/Laser_cutting_process_EN_web_tcm634-668992.pdf ; https://doi.org/10.1007/s00170-023-11215-5 |
| 가스 종류·혼합비·순도·체적 기준조건을 별개 프로파일로 등록 | https://www.linde-gas.com/processes/thermal-cutting/laser-cutting ; https://www.bystronic.com/usa/en-us/lp/nitrogen-generation-systems ; https://www.bronkhorst.com/service-support/faq/?question=1914 |
| 빔 폭과 출력은 측정 정의 및 실제 광학계를 기준으로 저장 | https://www.iso.org/standard/77769.html ; https://www.iso.org/standard/85866.html ; https://www.primes.de/en/products/beam-distribution/focus-measurement/focusmonitor-fm.html |
| 피어싱/정상/천이 및 재시도를 분리하고 경보 없는 상태를 관통 성공으로 처리하지 않음 | https://www.precitec.com/laser-cutting/products/automation-process-monitoring/ ; https://www.trumpf.com/en_INT/products/machines-systems/2d-laser-cutting-machines/autonomous-laser-cutting-web-special/ |
| 양의 kerf 폭과 부품 완전 분리를 독립 판정하고 튜브 데이터의 평판 전이를 금지 | https://sigarra.up.pt/faup/pt/pub_geral.show_file?pi_doc_id=363636 |
| 박판의 폭 변동·드로스 직경/높이 구분 및 별도 프로파일 채택 | https://doi.org/10.1007/s00170-026-18426-6 |
| 평판 실측 수치쌍은 검증 가능한 공개표에 한정하고 그래프 누락 좌표를 만들어내지 않음 | https://doi.org/10.3390/met11091461 ; https://pure.port.ac.uk/ws/portalfiles/portal/42752603/metals_11_01461.pdf ; https://doi.org/10.1007/s00170-026-18426-6 |
| ISO 품질 범위와 모델 유효범위를 분리, 기하·가스 오차 허용치 및 불확도를 결과 공개 전에 동결 | https://www.iso.org/standard/60321.html ; https://www.iso.org/standard/70137.html ; https://doi.org/10.59161/JCGM106-2012 |
