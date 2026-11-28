---
id: P106-webgpt-data
question_id: P106
domain: common-engine
source: webgpt-data
title: 재순환 건조의 시간 가변 급기 조건 시험
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — 급기 수분 두 경계에서만 후보를 판정
---
# P106 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# P106 연구 보고서 — 시간변화 입구 습도가 순환 건조 루프에 전파되는 모델의 공개 검증 자산

- 조사일: 2026-11-29 (한국 시간)
- 시각: 공개 데이터 · 벤치마크 · 오픈소스 · 재현 패키지 · 경쟁 시험
- 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P106/webgpt.md (GitHub 플러그인으로 master의 원문 열람, blob SHA 62807a00302b9e961e1cb9b6792858dc7b7a4af3). 일반 이론, Pakdeekaew의 밸브 제어, Abasi의 옥수수, Silva/Adrover의 간헐 건조, Román의 습공기 수지, Yeboah의 흡착층, 태양 건조 데이터 및 고정 유량 합성 시험은 그 보고서에 이미 있다. 이 보고서는 가능한 한 새 출처 및 직접 재사용할 수 있는 검증 자산에 집중한다.
- 방법: 딥리서치 미사용. 일반 웹 검색으로 논문 원문/기관 색인/저자 저장소/데이터 레코드/코드 문서를 대조. 원시 바이너리 파일의 개별 행을 실제 내려받아 검사하거나 FMU·외부 솔버를 빌드하지는 못했다. 새로 작성한 합성 비교 코드는 실행했다.
- 표기: **확립** = 보존 관계·정의 또는 명시적 수학적 유도, **실측 부분 근거** = 해당 시험 조건에 한해 관측, **수치 검증** = 프로그램/방정식 비교, **제안** = 본 연구의 시험 설계, **not found** = 이번 검색에서 요구 사항을 확인하지 못함. 다운로드 가능 표시, 데이터 사용 허가, 파일 무결성 확인, 실험 타당성 합격은 각각 별도 상태이다.

## 0. 핵심 결론

이번 조사에서 가장 실용적인 추가 발견은 Richter, Staněk, Kopecký(2024)의 가문비나무 동적 수분전달 실험이다. 실제 질량을 저울로 측정하고 23 °C에서 상대습도 72↔95% 계단 외란을 반복하며 동일 재료의 수착 특성·투습 특성, 별도 증발 시험으로 얻은 표면 전달계수까지 제공한다. 데이터를 CC BY 4.0으로 받을 수 있다. 다만 순환 건조 루프 전체의 독립 실험은 아니다. Dang, Janssen, Roels(2024)의 두 통합 문서도 재료 특성/표면 전달계수/경계/질량의 분리 검증에 적합하다. 근거: https://doi.org/10.1016/j.dib.2024.110729 ; https://data.mendeley.com/datasets/dbfdm6sy6x/1 ; https://doi.org/10.1007/s12273-024-1176-8 ; https://zenodo.org/records/10998834

공기측 관측에는 ORNL 다구역 공조 데이터가 있다. 공급·복귀 온습도와 유량을 제공하지만, 중요한 제약은 시험에서 외기를 공조 계통으로 들이지 않았다는 점이다. 외기 습도→재순환 전파 계수나 제품의 증발량을 여기서 입증할 수 없다. LARCO 세탁·건조기 자료는 일부 건조기 전후 무게와 응축수량을 다루지만 내부 공급·복귀 습도 시계열이 명시되지 않아 폐루프 위상 검증은 불가능하다. 근거: https://doi.org/10.1038/s41597-022-01858-6 ; https://doi.org/10.6084/m9.figshare.20520438.v3 ; https://zenodo.org/records/18657997 ; https://github.com/larco-dataset/utils

소프트웨어 시험에는 Modelica Buildings의 수분혼합 보존·역류 테스트, PsychroLib 물성 계산기, hamFoam의 HAMSTAD 예제, FMI Reference FMUs, BOPTEST의 공개 기준 시나리오/컨트롤러/점수 계약이 유용하다. 이들은 실제 순환 건조 장치의 독립 관측이 아니라 각각 물성·보존·재료 PDE·상호운용·비교 절차를 검증하는 자산이다. 근거: https://build.openmodelica.org/Documentation/Buildings.Fluid.MixingVolumes.Validation.html ; https://github.com/psychrometrics/psychrolib ; https://github.com/OpenFOAM-BuildingPhysics/hamFoam ; https://github.com/modelica/Reference-FMUs ; https://github.com/ibpsa/project1-boptest

**최종적으로 필요한 단일 공개 실측 자료** — 외기 또는 보충 공기 습도비의 의도적 계단 및 램프, 공급·복귀 습도비, 건공기 유량, 제품 실시간 독립 질량, 응축/누설·초기 조건이 동일 시간축에 있고 명시적으로 재사용 가능한 실제 순환 건조기 원시 파일 — 는 이번 조사에서도 **not found**. 따라서 현 엔진의 실험 정확도 합격을 올릴 근거는 확보하지 못했다. 대신 검증 자산을 부분별로 등록하고, 신규 계단/램프 장치 시험을 별도 수행하는 것을 권한다.

## 1. 검증 대상과 공개 증거의 계약 (a)

### 1.1 프로젝트 전제와 관측의 경계

현 공통 물리 엔진은 CAD/STEP→영역/면→물리모델 결합→설정점 탐색→상태 저장/복원을 지원하며, 순환 가열·건조에서 현재 확인된 고정 총유량은 10 g/s이다. 시변 공급과 독립 실험 정확도, 측정 피드백은 열린 항목이다. 자체 평가 65/100, 측정 피드백·불확실성 4/10, 독립 실험 정확도 인정 없음이라는 숫자는 질문 및 내부 브리프의 프로젝트 자체 기록(외부 출처 not found)이다. 온도 실험 1,202점 및 석고 수착 37점은 이 과제의 순환 건조 계통 합격 수치로 계산하지 않는다. 기존 프로젝트 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P106/webgpt.md

관측할 것은 입력의 숫자 RH가 아니라 특정 포트의 시간에 따른 수증기 질량과 제품의 물 질량이다. 습도비는 건공기 질량을 분모로 한다. 습공기 변환 근거는 ASHRAE Handbook—Fundamentals 2025, Ch.1 §§5–6 및 PsychroLib의 ASHRAE 2017 Ch.1 구현이다. https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch01/F25_Ch01_si.aspx ; https://github.com/psychrometrics/psychrolib/blob/master/docs/overview.md

| 변수/검증량 | 단위와 관측 단위 | 의사결정 시 허용 정보 |
|---|---|---|
| 외기/보충 습도 W_f(t), 공급 W_s(t), 복귀 W_r(t), 배기 W_e(t) | kg_water/kg_dry_air, 각각 별도 포트, 시간 s | W_f의 실측은 현재까지; 미래는 사전에 제공된 외란 명령 또는 시나리오 |
| RH, T, p | %, K 또는 °C를 명시, Pa 절대압 | 동일 위치와 동기화된 세 센서, 교정정보 |
| F_f,F_r,F_e,F_s | kg_dry_air/s | 유량계·온습도 및 압력 변환; 밸브 개도≠순환 질량비 |
| A(t) | kg_water, 루프 기상 저장량 | CAD 체적·밀도·내부 센서로 추정하고 추정 불확실성 표시 |
| M_p(t), M_d, X | kg, kg_dry_solid, kg_water/kg_dry_solid | 독립 저울 및 건량 시험; 미래 제품 질량을 입력으로 사용하지 않음 |
| E(t) | kg_water/s, 제품→기상 순전달 | 제품 모델의 출력; 실험 평가 때 독립 저울의 질량 차분/구간 적분 |
| H,C_out,B,L | kg/s 외부 가습/배수, kg 벽 저장/내부 응축수 | 설치별로 명시하고 관측하지 못한 항은 0으로 추정하지 않음 |

표는 본 연구의 제안 계약이다. 검증 기준의 참고: ASME V&V 20-2009(R2021), 특정 변수·검증점 비교와 불확실성 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; 질량 측정의 실제 사례 https://doi.org/10.1016/j.dib.2024.110729

### 1.2 자료 채택 등급

단일 센서 시점은 독립 실험 1건이 아니다. 배치·시편·날짜·장치·입력 프로파일을 구별해 데이터 분할한다. 특히 같은 건조일의 서로 다른 트레이는 공기 외란을 공유할 수 있다. 이를 무작위 행 분할하면 미래/동일 실험 정보가 섞인다. 자료의 채택 등급은 아래와 같이 본 연구에서 정한다(제안).

| 등급 | 증거 | 허용하는 판정 |
|---|---|---|
| V0 | 계산식, 해석해, 합성 프로파일 | 단위·부호·시간 이동·이산화·수치 보존 |
| V1 | 별도 프로그램/공개 FMU/수치 benchmark | 독립 구현 대조·연결·재현성 |
| E1 | 제품 질량/수착/표면 열·물질전달 독립 실험 | 해당 재료/범위의 부분 실험 타당성 |
| E2 | 공기측 공급/복귀 실측 | 해당 장치/해상도에서 혼합·관측·동특성 일부 |
| E3 | 동기화된 전체 실제 건조 루프 독립 실험 + 미학습 프로파일 | 해당 장치와 검증 범위의 최종 사용 적합성 판단 가능 |

위 계층은 실험 정확도와 프로그램 일치를 분리하기 위한 자체 분류이지 국제 표준 등급이 아니다. 근거가 되는 비교 관점: ASME V&V 20 공개 설명 URL 상동; 다기관 실험 자료와 수치 모델 비교 사례 https://doi.org/10.1007/s12273-024-1176-8 . E3를 확보하지 못했다고 E1/E2까지 보류할 필요는 없지만 E1+E2를 서로 다른 장치에서 얻어 합쳐도 E3가 되지 않는다.

## 2. 공개 원자료 — 제품 수분과 공기 경계의 독립 검증 (d)

### 2.1 D01. 가문비나무 동적 수분전달 — 가장 우선하여 수집할 자료

- 데이터: Jan Richter, Kamil Staněk (2024), Experimental data_2021_Dynamic moisture transport in wood, Mendeley Data v1, https://doi.org/10.17632/dbfdm6sy6x.1 ; 다운로드: https://data.mendeley.com/datasets/dbfdm6sy6x/1 (Download All).
- 동반 논문: Jan Richter, Kamil Staněk, Pavel Kopecký (2024), Data in Brief 55, 110729, https://doi.org/10.1016/j.dib.2024.110729 ; 전문 https://pmc.ncbi.nlm.nih.gov/articles/PMC11372379/ . 실험 관련 선행 논문 Richter, Staněk, Kopecký, Schůtová, Tywoniak (2023), AIP Conference Proceedings 2894, https://doi.org/10.1063/5.0164321 .
- 접근/라이선스: Mendeley 데이터 레코드 CC BY 4.0, 논문도 CC BY 4.0. Excel 파일 1개, 번호 시트 4개 및 부록 2개. 바이트 크기/총 유효 행수 not found (웹 레코드에서 파일 목록 상세가 노출되지 않음). 라이선스 근거 https://data.mendeley.com/datasets/dbfdm6sy6x/1 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11372379/ .
- 규모/조건: 45일, 23 °C, RH 72/95% 반복 전환, 시편 두께 5 mm, 방사/접선 방향, 단일 노출면; 공기/온도는 1분 기록, 질량은 수동 계량. 42일의 장주기 4회 뒤 3일 동안 16/8 h (95/72%)의 단주기 3회. 장주기 평형 도달 약 4–5일. 표면 기준 풍속 1.0→0.3 m/s. 질량, 건량, 기상 경계, 시편 일부 온도, 수착 및 투습 물성 함수 포함. 출처: 동반 논문 §3, §4 https://pmc.ncbi.nlm.nih.gov/articles/PMC11372379/ .
- **독립 계수**: 물을 가득 채운 용기의 질량 감소 시험으로 표면 농도차 기준 물질전달계수 k_m을 별도 산정. 72% RH, 1.0 m/s에서 0.0135 m/s, 0.3 m/s에서 0.0070 m/s. 위치별 차이 최대 15% 정도로 평균 사용, 반복 측정 2회. 풍속의 측정 위치는 시편 위 10 mm. 이 두 값은 문헌의 보편 상·하한이 아니라 해당 풍동의 두 점이다.
- 알려진 결함/오차: 네 번째 장주기 때 주요 팬 하나가 고장나 설정 RH에서 벗어났다. 실측 경계는 계속 기록되었으므로 명령 RH 대신 실측 RH를 사용한다. 1032 h 계량 누락; 외부 저울에서 각 시편은 실험실 공기에 30–40 s 노출; 빈 시편 보정값의 변화가 컸다. 저자 산정 질량 확장불확실성 ±7 mg(약 95%); 건량 기준 함수율 ±0.008 kg/kg, 해당 수치의 상대 약 4%. 온도 차이는 평형 시 offset을 보정했다. 원자료의 경계 온습도는 풍동 입출구 총 4개 센서 평균으로 처리되었으므로 각각의 기상 파형·순환 유량으로 환원하지 않는다. 근거: 동반 논문의 Data processing, Surface mass transfer coefficients, Uncertainties, Limitations, https://pmc.ncbi.nlm.nih.gov/articles/PMC11372379/ .

질량 수지 및 표면 경계의 관측 정의(확립/재구성):

$$
M_w=M_{\rm assembly}-M_{\rm nonwood}-\Delta M_{\rm blank},\quad
X=\frac{M_w-M_d}{M_d},\quad
J=k_m(\rho_{v,eq}-\rho_{v,air}).
$$

M_w는 젖은 목재 질량 [kg], M_d는 건조 목재 [kg], ΔM_blank는 빈 시편의 초기 대비 질량 변화 [kg], X는 건량 기준 물 질량 [kg_water/kg_dry_wood], J는 표면 순 방출 [kg_water/(m² s)], ρ_v는 기상 수증기 질량농도 [kg_water/m³], k_m [m/s]. 재료 표면 수분활성 및 온도에 따라 ρ_v,eq를 구하는 것은 모델링 제안이다. D01은 입력 습도가 바뀌어 흡습(E<0)으로 반전하는 경우를 포함하므로 기존 건조 어댑터의 일방향 증발 강제 여부를 시험할 수 있다. 실험 처리 근거 https://pmc.ncbi.nlm.nih.gov/articles/PMC11372379/ .

**재현 방법 제안:** 첫 두 장주기로 제한적인 적합을 하고, 재료 함수와 k_m은 가급적 독립 측정값으로 동결한다. 세 번째 장주기/후반 단주기를 홀드아웃으로 하며, 팬 고장 주기는 별도의 경계 편차 시험으로 격리한다. X(t), 질량 차, 온도 차의 부호와 피크, 흡착/탈착 이력을 비교한다. 1분 공기 기록이 곧 1분 질량 기록인 것은 아니다. 수십 초 루프 지연, 제품 부하→복귀 습도, 명시적 램프, 임의 제품 이전은 not found. 이 자료를 E1 후보로만 등록한다.

### 2.2 D02. HB-CB: 독립 물성·경계·열 및 수분 질량

- Xinyuan Dang, Hans Janssen, Staf Roels (2024), A comprehensive benchmark dataset for the validation of building component heat, air, and moisture (HAM) models, Building Simulation 17(11), 1893–1907. https://doi.org/10.1007/s12273-024-1176-8 ; 출판사 초록 https://www.sciopen.com/article/10.1007/s12273-024-1176-8?issn=1996-3599 .
- 저자 데이터 Zenodo v1 https://zenodo.org/records/10998834 ; https://doi.org/10.5281/zenodo.10998834 . 공개 표시, 총 2.4 MB(표시 반올림). dataset 1_material properties_240607.xlsx (172.7 kB, MD5 d9b501b597fd966cb222a9e2a094d021), dataset 2_boundary conditions+surface transport coefficients+hygrothermal responses_240607.xlsx (2.3 MB, MD5 e769c1426068e1b0f1bc1076e7249f95). 레코드 검색 색인에서 파일 목록 확인. 직접 페이지 재열람 429, 정확한 데이터 라이선스 not found. 파일 공개 표시가 재배포 허가를 뜻하지 않으므로 확인 전 사내 배포·재배포 보류.
- 규격: KU Leuven hot box–cold box, 칼슘실리케이트·미네랄울·목섬유보드·방습층의 순서를 바꾼 4개 벽 조립체. 동일 배치 재료 특성, 표면 전달계수 별도 측정, 온도·RH·열유속·수분 질량을 관측. 경계는 준정상 조건. 총 행 수 및 각 전달계수 숫자는 이번 접근에서 not found. 출판사 초록 및 저자 파일 레코드 https://doi.org/10.1007/s12273-024-1176-8 ; https://zenodo.org/records/10998834 .
- 쓸 수 있는 것: 제품/고체 어댑터의 층간 물질 및 열 교환, 물성 불확실성에 대한 민감도, 한 조립체 적합 후 나머지 조립체 동결 비교(E1). 수분 질량을 맞추더라도 온도·열유속·국소 RH가 틀리면 다물리 결합 검증 실패로 판정할 수 있도록 구성한다.
- 못 쓰는 것: 순환 유량, 공기 이동 지연, 실제 산업 다공제품의 건조 속도, 제품으로 인해 발생한 복귀 W, 계단과 램프의 전체 폐루프 파형. 별도 수분 저장/누설 관측 없이 시스템 closure 합격 불가. 결측·센서 동기화 및 파일 버전별 오류는 다운로드 미실행으로 not found. 표면계수 수치 이전 금지. 위 출처의 장치와 관측 범위에서 내린 판단이다.

### 2.3 D03. Van Belleghem 등의 공기–다공체 결합 시험(논문형 벤치마크)

Marnix Van Belleghem, Marijke Steeman, Arnout Willockx, Arnold Janssens, Michel De Paepe (2011), Building and Environment 46(4), 884–898. https://doi.org/10.1016/j.buildenv.2010.10.018 . Ghent 대학 저장소 https://biblio.ugent.be/publication/1966332 에 공개 저자본 Benchmark VBellegh.pdf 1.96 MB, 별도 1.73 MB 파일은 대학 내부 접근으로 표시된다. 해당 PDF 본문 및 원시 데이터는 이번 조사에서 다운로드하지 않았고 재사용 라이선스 not found. 직접 출판사 초록은 열람 가능했다.

관련 저자 발표의 기관 기록 https://biblio.ugent.be/publication/716676 에서는 1.8×1.8×1.89 m 챔버 및 공급 공기 제트 RH 50%(16 h), 70%(8 h)의 반복, 칼슘실리케이트 내부 및 실내 T/RH 관측을 설명한다. 2011년 논문의 모든 시험이 동일 수치라는 뜻은 아니다. 이 계단 시험은 공기와 흡습체를 동시에 푸는 벤치마크의 좋은 설계 참고(E1/E2 후보)이다. 공기 혼합을 하나의 노드로 처리할 수 있는지 다구역/공간 모델과 비교 가능하나, 독립 제품 질량, 복귀 덕트 유량 및 원시 열·수분 데이터의 재사용 파일 not found. 수치 곡선 디지타이징을 원시 시계열이라고 부르지 않는다. 장치의 상세와 접근 근거는 위 두 기관 기록.

### 2.4 D04. 분무건조 입구/출구 습도·제품 특성

Alicja Barańska, Katarzyna Samborska (2025), Zenodo v1, https://zenodo.org/records/15050913 ; https://doi.org/10.5281/zenodo.15050913 . 관련 논문: A. Barańska-Dołomisiewicz, A. Jedlińska, K. Samborska (2025), Applied Sciences 15(10), 5761, https://doi.org/10.3390/app15105761 .

- 실제 접근: Zenodo 페이지에서 XLSX 다운로드, 8.4 MB, MD5 7e65be7958eaafeb9c7676a4d07fd287, CC BY 4.0. 레코드 전문과 권리 표기를 확인했다. 개별 행 검사는 미실행.
- Stage I 물 분무/증발, Stage II 고형분 30% 말토덱스트린 용액, Stage III 요인설계 최적화. 레코드에 기재된 공급 액체 유량 0.16, 0.21, 0.38, 0.58, 0.67, 0.83 mL/s; 입구 공기 절대습도 조건 0.1–0.3, 1.1–1.3 g/m³; 입구 80, 100, 120 °C; Stage III 원료 고형분 10,20,30%(질량비), 19 조합/실행(8 요인점×2 및 중심점 3). I단계에서 입출구 T/RH/절대습도 비교, II·III에서 회수율, 수분, 수분활성 등. 출처: https://zenodo.org/records/15050913 .
- 활용(E1 일부): 입구 습도 변화의 정적 영향, 물 증발에 의한 공기 수분 증가, 설정점에서 제품 특성 민감도. 주의: 절대습도 g/m³는 W[g/kg_da]가 아니다. 해당 위치의 건공기 밀도 [kg_da/m³]로 나누고 압력/온도를 확인한다. 식과 한계: ASHRAE 2025 Ch.1 https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch01/F25_Ch01_si.aspx .
- 제한/결함: 요인점·그래프·표는 시변 외란의 연속 시계열이라고 볼 수 없다. 시간축 및 원자료 내 결측, 계측 압력과 각 조건 반복의 상세는 파일 확인 전 not found. 재순환·복귀 센서 및 배치 제품 질량 시계열 not found. 분무 액적/고온에서 얻은 물성 및 결과를 다공성 고체에 이전하지 않는다. 공통 엔진에 별도 분무 건조 어댑터가 있다면 입력 단위/정적 경계를 시험할 수 있지만 이번 P106에서 우선순위는 D01보다 낮다.

## 3. 공개 계통 시계열 — 공기측과 질량수지 일부 (d)

### 3.1 D05. ORNL 다구역 실측 공조

Yeobeom Yoon, Sungkyun Jung, Piljae Im, Anthony Gehl (2022), Scientific Data 9, 775, https://doi.org/10.1038/s41597-022-01858-6 . 데이터 Im, Jung, Yoon (2022), Figshare v3, https://doi.org/10.6084/m9.figshare.20520438.v3 ; https://figshare.com/articles/dataset/Scientific_Journal_Data_Empirical_HVAC_Operation/20520438/3 .

논문 본문에 따르면 2층 ORNL Flexible Research Platform에서 4개 난방·3개 냉방 시험, 500개 초과 센서, 16 CSV(자료 설명 2개, 기상 7개, 건물 7개), 원래 수집 간격 30 s, 제공 분석자료 1분 간격. 공급·복귀·각 구역 T/RH, 송풍/VAV 유량, 전력, 기상값 포함. 시험시 창·문 닫힘, 내부 인위 발열원 없음, 공조기 외기 도입 없음, 정압 249 Pa. 표 8 센서 사양에서 유량 팬 평가기 오차 ±2%, 풍속용 차압 transmitter 자연 span의 ±0.25%, VAV 유량계 reading의 ±3%로 표기. 이는 제조사 사양이며 계통 유량 전체의 불확실성이 아니다. 근거: https://doi.org/10.1038/s41597-022-01858-6 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9763383/ .

데이터 접근: Figshare v3의 DOI가 논문에 명시되어 있으나 직접 DOI 열기 및 API 조회 실패. 데이터 파일의 바이트 크기, 명시 라이선스, 개별 열명과 결측/동기화 오류 not found. 논문 공개 접근과 데이터 재배포 허가는 따로 확인한다.

**판정(E2 제한):** 공기 쪽 단위 어댑터, 공급과 복귀의 시간 축 정렬, 팬 기동/정지 분리, 여러 구역 간 센서 매핑에 유용하다. 온도 설정점이 달라지는 야간 setback 등 한 시험을 개발하고 다른 운전 전체를 홀드아웃하는 구조가 가능하다. 그러나 외기 도입이 없으므로 날씨 RH를 fresh inlet W_f에 매핑하면 잘못된 입력이다. 냉각 코일의 응축수량과 제품 저울이 없으면 물 전체 장부를 검증할 수 없다. 1분 간격의 시계열로 수초 지연을 식별하지 않는다. 원문에서 해당 시험의 외란 조건·관측 해상도를 확인한 데 따른 제한이다. https://doi.org/10.1038/s41597-022-01858-6

### 3.2 D06. LARCO 실제 가정·실험실 건조기

Zygimantas Jasiunas, João Alexandre Braz Ferreira, Tiago Julião, José Cecílio, Guilherme Carrilho da Graca, Pedro M. Ferreira (2026), LARCO Household Laundry Appliance Resource Consumption and Operation Dataset v5, https://zenodo.org/records/18657997 ; https://doi.org/10.5281/zenodo.18657997 . 후속 레코드 https://zenodo.org/records/19666168 는 관련 Scientific Data 논문 DOI https://doi.org/10.1038/s41597-026-07361-6 를 표시한다(논문 전문 및 전체 저자 검증은 미실행). 저자의 분석 코드 https://github.com/larco-dataset/utils .

| 데이터 종류 | 크기(레코드 표기) | P106에서의 선택 |
|---|---:|---|
| general.zip | 188.4 MB | 우선 수집: 1 Hz 센서/실험 메타데이터 |
| scripts.zip | 324.4 kB | 분석/전처리 재현 |
| weather_data.csv | 35.2 kB | 외부 T/RH/p, 위치·시간 매핑 필요 |
| audio.zip | 24.5 GB | 이번 과제에 불필요 |
| vibrations.zip | 13.5 GB | 이번 과제에 불필요 |
| 전체 | 38.2 GB | 전부 받지 않음 |

출처: https://zenodo.org/records/18657997 ; https://zenodo.org/records/19666168 . 저자 코드 문서에는 16/25/31 °C 실험실 조건, 다양한 세탁물 건량과 프로그램, 10가구 15기기 관측, 일반 기록 1 Hz, 가속도 200 Hz, 음향 11 kHz가 설명되어 있다. 실험 전후 세탁물 무게(±0.001 kg 표기)와 건조기 탱크 수량(±0.001 L 표기), 실험실 건조기 lint trap 온도 2개 및 ambient RH가 제공되는 종류의 데이터이다. 모든 기기/환경에 해당 측정이 있다고 가정하지 않는다. 코드의 메타데이터에서 결측/사용 가능 환경을 먼저 거른다. 출처 https://github.com/larco-dataset/utils .

**권리 및 알려진 문제:** v5 레코드의 라이선스 표시는 CC BY 4.0, 후속 레코드는 CC BY 4.0과 ODC ODbL v1.0을 함께 표시한다. 분석 코드 repo는 MIT이나 README에는 데이터 권리 이름에 NoDerivatives라는 문구와 CC BY 4.0 URL/개작 허용 설명이 동시에 있다. 이 불일치를 숨기지 않는다. 실제 각 버전의 LICENSE/LICENCE.txt와 기상자료 권리를 확인하기 전 파생 DB 재배포 보류. v5/v6를 섞지 말 것. 데이터 누락 검사 노트북이 제공되지만 어느 건조 run에 결측이 있는지는 not found(다운로드 미실행). 출처 https://zenodo.org/records/18657997 ; https://zenodo.org/records/19666168 ; https://github.com/larco-dataset/utils .

**검증 범위:** 실험실 건조기 중 전/후 습량, 독립 건량, 탱크 수량이 실제로 제공되는 사이클을 골라 전체 종료 물 제거량과 응축량·에너지의 부분 대조를 한다. 예를 들어 물 손실 kg = M_before−M_after, 수집액 kg = ρ_liquid V_tank (단위 변환 필요). 두 수량 차이는 배기·잔류·누설·저장 등을 포함할 수 있으므로 곧바로 응축 효율이라고 하지 않는다. 순간 제품 질량, 공급/복귀 RH 및 건공기 유량, 제어된 외기 습도 계단/램프는 문서상 not found. 일반 제품 배치 E3 불가; 끝점 E1/E2 보조 후보. 저자 데이터 필드 정의 근거 https://github.com/larco-dataset/utils .

### 3.3 공개 데이터의 교차 비교 및 검색상 공백

| 자산 | 독립 제품/재료 질량 | 공급/복귀 공기 | 습도 step/ramp | 유량 및 별도 계수 | 판정 |
|---|---|---|---|---|---|
| D01 목재 | 시간별 수동 계량 | 경계 평균, 별도 복귀 열 not found | 반복 step / ramp not found | 풍속, 독립 k_m, 재료 물성 | E1 최우선 |
| D02 HB-CB | 수분 질량 | 챔버 경계·국소 관측 | 준정상, 요청된 ramp not found | 별도 표면/재료 시험 | E1, 라이선스 확인 대기 |
| D03 챔버 | 독립 저울 not found | 공급·실내/재료 RH | step / ramp not found | 공조 경계 | 논문형 참고 |
| D04 분무 | 원료 유량·제품 특성 | 입·출구 온습도 | 요인점 / 연속 step·ramp not found | 원료 공급 유량 | E1/정적 참고 |
| D05 ORNL | 제품 없음 | 공급·복귀 T/RH | 외기 직접 도입 없음 | 공조 유량 | E2 일부 |
| D06 LARCO | 전후 질량·탱크 후보 | 주변 RH, 복귀 not found | not found | 공기 유량 not found | 종료점 보조 |
| 전체 요구(E3) | 필요 | 필요 | step와 ramp 모두 필요 | 필요 | not found |

각 행의 출처: D01 https://data.mendeley.com/datasets/dbfdm6sy6x/1 ; D02 https://zenodo.org/records/10998834 ; D03 https://doi.org/10.1016/j.buildenv.2010.10.018 ; D04 https://zenodo.org/records/15050913 ; D05 https://doi.org/10.1038/s41597-022-01858-6 ; D06 https://github.com/larco-dataset/utils .

검색 경로: 영문 "recirculating dryer humidity inlet outlet mass dataset", "drying kinetics humidity weight repository", "humidity step ramp moisture sorption mass", "moisture transfer benchmark climate chamber", "HVAC return air humidity dataset", "tracer gas recirculation delay", Mendeley, Zenodo, Figshare, 대학/기관 레코드, 오픈소스 저장소. 발견되지 않았다는 것은 공개 자료가 존재하지 않는다는 증명이 아니다. 기존 보고서의 Yeboah 등 후보 및 태양건조 자료는 중복하지 않았다. 원자료 접근 실패 시 논문 설명 수준으로 강등했으며 추정치로 행 수나 라이선스를 채우지 않았다.

## 4. 오픈소스 및 재현 패키지 — 물리 검증과 프로그램 검증의 구별 (b,c)

### 4.1 S01. Modelica Buildings 수분 보존 및 역류 예제

출처: https://github.com/lbl-srg/modelica-buildings ; https://github.com/lbl-srg/modelica-buildings/blob/master/Buildings/legal.html ; https://build.openmodelica.org/Documentation/Buildings.Fluid.MixingVolumes.Validation.html ; 버전 12.1.0 예제 색인 https://simulationresearch.lbl.gov/modelica/releases/v12.1.0/help/Buildings_Fluid_MixingVolumes_Validation.html .
프로젝트 문서상 3-clause BSD 기반(추가 개선 제공 조항 있음). 라이브러리 전체 bytes/현재 엔진과 동일 FMU bytes not found. git clone 후 프로젝트가 실제 사용하는 릴리스·컴파일러 버전을 고정한다. 기존 보고서가 본체 모델 구조를 다뤘으므로 여기서는 테스트 케이스만 채택한다.

| 테스트의 정확한 클래스 이름(Validation 하위) | 검증하는 항목 | 이 시험을 통과해도 미확인인 항목 |
|---|---|---|
| MoistureMixingConservationDynamicBalance | 동적 혼합 시 수분 및 에너지 보존 | 산업 건조기 실측 |
| MoistureMixingConservationSteadyState | 정상 혼합 시 수분/에너지 | 과도 지연 |
| MixingVolumeMoistureReverseFlow | 수분 추가와 유량 방향 반전, 동적/정적 비교 | 임의 3-D 배관 RTD |
| MixingVolumeZeroFlow | 열교환 시 영유량 근처 동작 | 실제 습도 정지/응축 |
| MixingVolumeInitialization | 초기화 | 우리 상태 저장/복원 |
| TraceSubstanceConservationDynamicBalance | 추적 성분 입출구·내부 저장량 검토 | 물질분율 정의가 수증기와 항상 동일하지 않음 |

클래스 근거는 위 색인. 역류 예제의 공개 버전 12.1.0 설명에는 5 s에서 방향 반전, m_flow_nominal=2 kg/s 및 dp_nominal=10 Pa가 있다. 이는 해당 소프트웨어 케이스의 설정값이지 우리 10 g/s 장치의 실측 계수가 아니다. v12.1.0 페이지 직접 열기는 cache miss였고 검색된 문서 설명까지만 확인했다. 구버전 v6.0.0의 trace substance 예제 설명에는 수분 추가 취급의 기본 근사로 작은 보존 오차가 생길 수 있다고 명시되어 있다. 버전 변경 후 동일 동작을 가정하지 말고 실제 코드 설정을 검사한다. 근거 https://simulationresearch.lbl.gov/modelica/releases/v6.0.0/help/Buildings_Fluid_MixingVolumes_Validation.html ; https://simulationresearch.lbl.gov/modelica/releases/v12.1.0/help/Buildings_Fluid_MixingVolumes_Validation.html . 실제 현재 버전에서 발생하는 버그 및 크기는 not found.

실행 제안: omc로 Validation 클래스 각각을 동일 버전에서 먼저 실행, 수치 CSV를 저장하고 동일 모델을 FMU로 내보낸 다음 자체 커넥터의 결과와 비교. 정상, 수분원, 유량 반전, 정지, 초기화 후 스냅샷 재개를 별도 테스트. 기존 Modelica 라이브러리 이름의 Validation은 저자의 코드 시험 명칭이며 실제 독립 측정 합격과 혼동하지 않는다.

### 4.2 S02. PsychroLib — 습도 단위/물성 독립 참조 구현

https://github.com/psychrometrics/psychrolib ; https://github.com/psychrometrics/psychrolib/blob/master/docs/overview.md ; https://github.com/psychrometrics/psychrolib/blob/master/src/c/psychrolib.c . MIT 라이선스, SI/IP, Python/C/C#/Fortran/R/JS/VBA 구현 제공(7 언어, 실제 패키지 bytes/테스트 수 not found). 예: pip install psychrolib 또는 저장소 고정 checkout. ASHRAE Handbook—Fundamentals 2017 Ch.1 SI/IP 식 기반.

$$
p_v=\phi p_{ws}(T),\quad W=0.621945\frac{p_v}{p-p_v},\quad
Y_v=\frac{W}{1+W}.
$$

W [kg_water/kg_dry_air], Y_v [kg_water/kg_moist_air], p,p_v [Pa], φ=RH/100, p_ws [Pa]. SI API에서 온도 °C, p Pa, RH 0–1. 엔진 내부 K와 혼동 금지. 함수 GetHumRatioFromRelHum, GetRelHumFromHumRatio, GetSpecificHumFromHumRatio 등으로 왕복 비교. 알려진 제한: C 소스에 MIN_HUM_RATIO=1e-7 kg/kg 하한이 있다. 정확히 0을 초기 상태로 쓰는 무수분 합성 시험의 보존 장부에서 물을 이 하한으로 자동 생성하면 안 된다. 입력 총압 p>p_v 확인도 어댑터에서 독립 검사한다. 포화 경계 초과, 2상 응축, 유량, 지연, 재료 상태를 이 라이브러리는 검증하지 않는다. 원문 코드 https://github.com/psychrometrics/psychrolib/blob/master/src/c/psychrolib.c .

테스트 데이터는 물성 변환 입력/출력쌍을 버전 고정하여 저장하고, 다른 구현과 결과가 같더라도 같은 핸드북 상관식을 이용하는 상관된 참조임을 명시한다. V0/V1로만 채택한다.

### 4.3 S03. hamFoam 및 HAMSTAD — 재료 방정식의 독립 구현 대조

https://github.com/OpenFOAM-BuildingPhysics/hamFoam . GPL-3.0 표시, 저장소의 LICENSE 및 선택 태그의 조건 확인. 문서에는 OpenFOAM Foundation v6–11, OpenCFD v1806 시험 지원 및 HAMSTAD case 4(response analysis), case 5(capillary active internal insulation) 예제가 있다. 예제 2개가 확인된 규모이며 전체 bytes not found. 근거 연구: C.-E. Hagentoft (2002), HAMSTAD — Final report: Methodology of HAM-modeling, Report R-02:8, Chalmers University of Technology (해당 서지는 solver README에 명시, 보고서 전문 URL not found). 저장소 사용 예:

~~~sh
git clone https://github.com/OpenFOAM-BuildingPhysics/hamFoam.git
cd hamFoam
git checkout tags/of-org_v9.0
wmake
~~~

별도 tutorial 다운로드는 README 링크를 따른다. V1: 우리 porous diffusion/adsorption/evaporation 경계와 별도 솔버 수치 해 비교; 재료 모델의 단위와 경계조건을 맞추고 mesh/time refinement를 수행. HAMSTAD 수치해가 곧 순환 건조 실험 원자료가 아니다. 툴 README의 비교 언급만 확인했고 빌드/출력 일치/알려진 수치 버그 not found. 특정 OpenFOAM 버전 의존성이 있다. GPL 코드의 직접 병합 또는 재배포 결정은 별도 라이선스 검토 필요; 우선 독립 실행기로 사용하자는 제안이다.

### 4.4 S04. FMI Reference FMUs 및 Cross-Check — 시각, 통신, 상태 재개 시험

Modelica Association 공개 저장소 https://github.com/modelica/Reference-FMUs ; https://github.com/modelica/Reference-FMUs/releases . 2-clause BSD. 현재 문서 8 모델(BouncingBall, Dahlquist, Feedthrough, Resource, Roberts, Stair, StateSpace, VanDerPol), FMU 바이너리와 소스 다운로드/CMake. 릴리스 bytes 및 엔진 플랫폼별 FMU 파일 수 not found. v0.0.40 release notes에 FMI 1.0 예제 제거 및 fmusim의 별도 이동, v0.0.39에 이벤트/상태 복원 관련 수정이 명시되어 있다. 버전별 기능/회귀가 달라질 수 있는 실제 사례이며 프로젝트의 커넥터가 같은 버그를 갖는다는 주장은 아니다. 근거: 위 releases URL.

추천: Feedthrough로 W_f(t) step·linear ramp를 시간 단위와 함께 전달, Stair로 event ordering, Dahlquist로 연속 상태 수치 해, Resource로 입력 파일 동결. FMU의 state capability를 확인한 뒤 실제 save/restore 재현 테스트. 상태 복원 시 시뮬레이션 clock, 내부 solver, 지연 큐 및 제품 상태를 함께 저장해야 한다는 것은 우리 인터페이스 계약의 제안이다. FMI 사양 3.0.2 https://fmi-standard.org/docs/3.0.2/ . Reference FMU는 습공기 물리/실험 자체를 검증하지 않는다.

별도 공개 FMI Cross-Check 자료 https://github.com/modelica/fmi-cross-check ; 규칙 https://github.com/modelica/fmi-cross-check/blob/master/FMI-CROSS-CHECK-RULES.md . 2022-02-10 archive 표시. README 예시 출력은 1,530 FMU이며 현재 실측 집계 숫자가 아니다. 라이선스 파일은 존재하나 정확한 개별 FMU 재배포 권리는 이번 확인에서 not found. 제공 양식인 *_in.csv(옵션), *_ref.csv, *_ref.opt, *.fmu를 자체 검증 자료 계약으로 참고한다. 규칙상 일부 FMU는 .nofmu로 표기될 수 있고 ref.csv는 exporter의 계산값이다. 이식성 테스트 결과를 실제 장치의 validation으로 올리지 않는다.

### 4.5 S05. BOPTEST 및 ADRENALIN — 공정별 외란 홀드아웃 경쟁 시험

David Blum, Javier Arroyo, Sen Huang, Ján Drgoňa, Filip Jorissen, Harald Taxt Walnum, Yan Chen, Kyle Benne, Draguna Vrabie, Michael Wetter, Lieve Helsen (2021), Journal of Building Performance Simulation 14(5), 586–610, https://doi.org/10.1080/19401493.2021.1986574 ; 기관 설명 https://eta-publications.lbl.gov/publications/building-optimization-testing .

코드: https://github.com/ibpsa/project1-boptest ; 테스트 목록 https://github.com/ibpsa/project1-boptest/blob/master/testcases/README.md ; 라이선스 https://github.com/ibpsa/project1-boptest/blob/master/license.md (BSD 3-clause 기반 추가 조항, 구성 요소별 별도 조건). Docker/Podman 로컬 배포 또는 공개 API 사용. repository size 및 전체 릴리스 테스트 수 not found. 자료는 모델, 날씨/스케줄/가격, 기준 제어기, KPI 코드이며 물리 실측값이 아닌 Modelica 기반 emulator 출력이다. 특히 testcases의 변수 목록에서 W, F, 응축량, 상태 기능을 확인하지 않고 습도 검증 자료로 등록하지 않는다.

~~~sh
git clone https://github.com/ibpsa/project1-boptest.git
cd project1-boptest
docker compose up web worker provision
~~~

사용 계약 참고: select→initialize(초기화/워밍업)→advance(시간 전진, 조작 입력)→measurements/결과 및 KPI 조회. API와 실행법: https://github.com/ibpsa/project1-boptest . 공통 엔진에서 setpoint 후보를 동일 초기 상태와 외란으로 비교하는 공개 harness를 설계하는 데 직접 유용하다.

**경쟁 사례**: Walnum, Tolnai, Blum, Shi, Jones, Dessai, Wang, Xu, Gros, Sartori (2026), Journal of Building Performance Simulation, https://doi.org/10.1080/19401493.2026.2656363 ; 기관 원문 설명 https://bies.lbl.gov/publications/smart-building-hvac-control ; 대회 안내 https://www.adrenalin.energy/BOPTEST-Challenge-Smart-building-HVAC-control .
공개 starting kit의 BOPTEST v0.6.0 기반 에뮬레이터 2개×시나리오 2개=4개; 각 시나리오는 논문에서 14일 기간. 훈련 2개월 동안 로컬 실행 가능, 본 경쟁 1주 동안 다른 날씨·가격 데이터로 바뀌고 서비스에서 실행. 출전 138명, 최종 유효 제출 약 9%라는 저자 보고. 수상자 BSD-3 소스 공개 조건. 대회에서 제공된 개별 starting kit의 다운로드 bytes, 모든 수상자 소스 URL/라이선스 확인 not found. 대회 안내 및 논문을 근거로 한다. 이 수치는 건조 습도 성능이 아니라 경쟁 시험 구성의 실현 가능성과 난점을 보여준다.

**알려진 설계 한계:** 대회 저자는 실제 건물에서 허용하기 어려운 bang-bang 조작을 로컬 훈련에 쓸 수 있었고, 참가자가 같은 시나리오를 반복하여 튜닝할 수 있었다고 지적했다. 따라서 우리 E3 검증에서는 실제 측정 홀드아웃을 공개하기 전에 계수·코드·비교척도를 고정하고, 검증 결과를 본 후 다시 튜닝하면 새 독립 검증 실행으로 다시 시험한다. 훈련과 다른 조건으로의 전이가 요구되며 시뮬레이터 경진 점수 자체로 실험 물리 채택 금지. 근거: https://doi.org/10.1080/19401493.2026.2656363 . 건조기 습도 전파 전용 공개 대회 not found.

### 4.6 S06. 독립 공기 이송 참조로서 tracer 연구와 CONTAM

Lorenzetti, Kristoffersen, Gadgil(2007), Indoor Air, Effect of room air recirculation delay on the decay rate of tracer gas concentration, 기관 원문 설명 https://energyanalysis.lbl.gov/publications/effect-room-air-recirculation-delay . 순환 덕트 지연을 포함하지 않은 환기 추정이 과대 또는 과소가 될 수 있으며, 기관 설명에는 낮은 return plenum 유속에서 10분 이상 지연이 관측된 사례를 언급한다. 논문은 분석 연구이며 우리 건조기 지연 계수 범위가 아니다. 해당 실험의 원시 파일, 라이선스, geometry, 세부 전달계수 not found.

NIST CONTAM 3.4.0.1 https://www.nist.gov/services-resources/software/contam : 다구역 공기유량·오염물 운송 프로그램, ContamX Windows/Linux, GUI Windows. 미국 연방 업무의 결과물로 public domain, 파생/수정 표시 조건은 NIST 페이지 참조. 다운로드는 NIST Multizone Modeling 링크, 설치 파일 bytes not found. 수증기를 수동적 tracer로 볼 수 있는 빈 루프 근사에서 혼합/농도 전파를 별도 구현과 비교하는 후보. 실제 덕트 순수지연 및 수분/열 상변화 모델 옵션을 직접 실행 확인하지 않았으므로 지원을 단정하지 않는다. 농도 전달의 코드 참조와 증발/응축·제품 피드백의 실험 검증을 분리한다. 정확한 P106용 공개 CONTAM 입력 인스턴스 not found.

## 5. 재사용 가능한 지배식 및 계수 계약 (b,c)

전반 이론은 기존 일반 보고서의 §2 참조. 여기서는 공개 자료에 실제 매핑되는 양과 재현 시험의 수식만 정의한다.

### 5.1 혼합·저장·복귀 부하의 보존 수지 (확립, 이상 체적 가정)

$$
F=\dot m_{\rm moist}/(1+W),\quad r=F_r/F,\quad
W_{\rm mix}=(1-r)W_f+rW_r
$$
$$
\frac{d(M_{da,i}W_i)}{dt}
=\sum_{\rm in}F_j W_j-\sum_{\rm out}F_j W_i+E_i+H_i-C_i-S_i.
$$

M_da [kg_dry_air], F [kg_dry_air/s], E (제품 증발, 음수이면 흡착), H(외부 가습), C(기상 응축 제거), S(벽/흡착제 순저장) [kg_water/s]. 유입/유출 건공기 질량수지도 별도 보존. 완전혼합 고정 체적에서 M_da/F=τ [s]; RH의 직접 혼합은 수분 보존 변수가 아니다. 이 식은 제어체적 물질보존의 유도이며 특정 건조기 계수 측정이 아니다. 근거: ASHRAE 2015 Handbook—HVAC Applications Ch.30 §2 https://handbook.ashrae.org/Handbooks/A15/SI/A15_CH30/a15_ch30_si.aspx ; Modelica Buildings validation https://build.openmodelica.org/Documentation/Buildings.Fluid.MixingVolumes.Validation.html .

### 5.2 가변 유량 이동의 검증 가능한 oracle (확립된 이류식에서 본 연구가 유도)

기존 보고서는 고정 F의 FIFO 비교를 이미 실행했다. 이 보완 실험에서는 건공기 저장량 M [kg_da]인 단상 정방향 덕트, 일정 밀도/단면, 분산과 벽 교환 없음, 덕트내 일정 M을 가정한다. 누적 이동 질량 q(t)=∫F(t)dt [kg_da]라 정의하면, 출구의 도달 시각은 다음을 만족한다.

$$
\int_{t-d(t)}^{t}F(\xi)d\xi=M.
$$
$$
W_r(q)=W_c(q-M),\qquad
A(q)=\int_{q-M}^{q} W_c(\zeta)d\zeta.
$$

d [s], q,M [kg_da], W_c 건조실 출구 [kg_water/kg_da], A 덕트에 저장된 수증기 [kg_water]. F=0일 때 q는 증가하지 않으며, 단순히 M/F(t)를 매 시각 지연값으로 계산하는 것은 이전 유량 이력을 반영하지 못한다. 실제 밀도/저장 건공기 질량이 바뀌거나 역류/다중 유로면 이 일정 M의 수식에 직접 넣을 수 없다. 유량 이력에 따른 수송식 근거: https://build.openmodelica.org/Documentation/Buildings.Fluid.FixedResistances.BaseClasses.PlugFlowTransportDelay.html ; 재순환 지연 중요성 https://energyanalysis.lbl.gov/publications/effect-room-air-recirculation-delay . 수분 수치 상태와 저장항은 본 연구에서 별도 유도.

### 5.3 실측 수치·조건의 이전표

| 계수 또는 범위 | 수치와 단위 | 측정 조건·의미 | 이전 한계 / 원문 URL |
|---|---|---|---|
| D01 표면 물질전달계수 k_m | 0.0135, 0.0070 m/s | 증류수 증발, RH 72%, 풍속 각각 1.0, 0.3 m/s, 별도 시험 | 해당 풍동, 농도차 기준; 다른 유동/재료의 보편 범위 아님. https://doi.org/10.1016/j.dib.2024.110729 |
| D01 제품 함수율 불확실성 | ±0.008 kg/kg_dry | 계량·blank 보정, 저자 확장치 | 산업 장치 센서 허용치 아님. https://pmc.ncbi.nlm.nih.gov/articles/PMC11372379/ |
| D01 시간/경계 | 23 °C, 72↔95% RH; 16/8 h 후반 반복 | 얇은 5 mm 목재, 1D | 초 단위 duct 응답에 부적합. https://data.mendeley.com/datasets/dbfdm6sy6x/1 ; https://doi.org/10.1016/j.dib.2024.110729 |
| D04 입력 절대습도 | 0.1–0.3, 1.1–1.3 g_water/m³ | 80–120 °C 분무건조의 입구 조건 | kg/kg로 변환 및 압력 확인; 전달계수 아님. https://zenodo.org/records/15050913 |
| D05 공기 유량 계측 | ±2% 팬 평가기; VAV ±3% reading | ORNL 공조 장치 제조사 사양 | 실제 합성 불확실성·우리 유량계 not found. https://doi.org/10.1038/s41597-022-01858-6 |
| D06 건조 끝점 센서 | 무게 ±0.001 kg; 탱크수 ±0.001 L | 저자 메타데이터의 관측값 | 제품의 순간 E, 덕트 W 불가. https://github.com/larco-dataset/utils |
| S01 명목 유량/압손 | 2 kg/s, 10 Pa | v12.1.0 역류 테스트 설정 | 실측 계수 아님. https://simulationresearch.lbl.gov/modelica/releases/v12.1.0/help/Buildings_Fluid_MixingVolumes_Validation.html |
| 실제 우리 루프 τ_m,d,D_ax,r, k_m,D_eff, 벽 저장, 센서 시상수 | not found | 프로젝트 독립 실측 미확보 | 위 자산 숫자 평균/전용 금지 |

확립된 것은 질량 보존과 위 변수 정의이고, 완전혼합/plug flow/고정 밀도/선형 물질전달은 조건부 모델이다. 실제 임의 3-D 루프의 정확한 계수 범위 및 합격 tolerances not found. 분산/흡착/응축/역류가 지배적이면 새 상태를 도입하거나 더 높은 충실도의 모델로 변경한다.

## 6. 직접 실행한 추가 합성 벤치마크 — 가변 유량에서 이동량 기반 큐 vs 고정 시간 지연 (e)

목적: 일반 보고서의 고정유량 step/ramp/sine 시험을 다시 쓰는 것이 아니라, 고정 유량에서 이미 합격한 지연 모델이 유량 변동에서 실패하는지 검증한다. 독립 실측 결과가 아닌 V0 구현 검증이다. 실제 공장 계수 추정 아님. 합성 숫자는 이 시험의 임의 정의로 출처 추정치가 아니다.

### 6.1 시험 정의와 해석적 reference

혼합 플레넘/제품 접촉실은 이번 fixture에서 무저장, 재순환율 r 일정, 덕트만 M의 건공기를 저장한다. 제품 수분이 충분히 남아 있고 온도·평형 습도 W_eq 고정이라는 단순화. 제품→공기의 수분이송은 E=F k(W_eq−W_c), k 무차원. 그러면

$$
W_c=\frac{(1-r)W_f+rW_r+kW_{eq}}{1+k}=b(q)+aW_r,\quad
a=\frac r{1+k},\quad b(q)=\frac{(1-r)W_f(t(q))+kW_{eq}}{1+k}.
$$

제품 물 질량 P는 kg_water, dP/dq=−k(W_eq−W_c). 정상 초기 y0=[(1−r)W_f0+kW_eq]/(1−r+k). 초기 덕트 전부 y0. W_c(q) = b(q)+aW_c(q−M). n=floor(q/M)이면 독립 참조는 유한 기하급수

$$
W_c(q)=\sum_{j=0}^{n}a^j b(q-jM)+a^{n+1}y_0.
$$

이는 시간 FIFO 업데이트와 다른 직접 합산식이다. piecewise constant 입력을 누적 질량 좌표의 고정 격자에 놓아 정확한 이산 reference를 구성한다. 실수 환경에서 t→q 역변환 및 부분 parcel도 필요하며 이 fixture는 질량 격자에 정렬된 유량만 사용한다. 수송 및 혼합 보존 근거 https://build.openmodelica.org/Documentation/Buildings.Fluid.FixedResistances.BaseClasses.PlugFlowTransportDelay.html ; https://handbook.ashrae.org/Handbooks/A15/SI/A15_CH30/a15_ch30_si.aspx . 이 재귀와 유한급수는 본 연구의 유도.

| 파라미터 | 시험 입력 |
|---|---|
| nominal F0 | 0.010 kg_da/s |
| 시간 간격 Δt | 0.25 s |
| 질량 격자 Δq | 0.0025 kg_da |
| 덕트 M | 16 Δq=0.040 kg_da; 명목 지연 4 s |
| r,k,W_eq,W_f0 | 0.6, 0.1, 0.025, 0.008 (마지막 두 개 kg_water/kg_da) |
| 초기 제품 물 P0 | 0.1 kg_water |
| 기간 | 240 s |
| A0 | M y0 (static 기준은 무저장 A0=0) |

여기서 제품 계수 k는 위 E 정의의 합성 무차원 값이며 D01의 k_m[m/s]와 다르다. 명목 F는 문제의 프로젝트 총유량과 차원을 혼동하지 않도록 건공기 기준으로만 가정했다.

비교 팔:
- B0 static: 루프 내부 저장/지연 없이 같은 수분원과 즉시 정상 혼합. 자체 장부는 저장을 0으로 정의.
- B1 fixed: 명목 F0에서 16개 time-bin FIFO를 사용. 유량이 2배여도 1 tick마다 한 bin만 이동하는 잘못된 가변유량 구현의 대조군(명목 유량에서는 맞는 모델).
- B2 mass: 고정 건공기 질량 parcel을 FΔt만큼 이동. 2배 유량은 한 tick에서 2개 bin 이동, 보낸 값/받은 값의 실제 수분 flux 합산.
- Ref: 위 직접 유한합 및 질량 적분. 데이터는 합성, seed 없음.

| 프로파일 | 정의 | 용도 |
|---|---|---|
| step | t=10 s에 W_f 0.008→0.012; F=F0 | 개발/명목 시험 |
| ramp_flow | t=10~30 s에 +0.004, t=80~100 s에 −0.003 선형; 20≤t<80 s에 F=2F0, 나머지 F0 | 새 유량 및 램프 홀드아웃 |
| sine | W_f=0.008+0.002 sin(2πt/40), F=F0 | 미학습 주기 입력·위상 홀드아웃 |

세 입력은 선택된 테스트이며 이번 계산에서 fit을 하지 않았다. 램프/사인은 step 이외의 고정 프로파일 검증이고 실측 holdout은 아니다.

### 6.2 지표 및 실제 실행 결과

$$
{\rm RMSE}_W=1000\sqrt{\frac1N\sum_{i=1}^{N}(W_{r,i}-W_{r,i}^{ref})^2},
$$

[ g_water/kg_da ], N=960개의 시간 tick 시작점, ΔP_end=1000(P_end−P_ref,end) [g_water]. sine의 120≤t<240 s 정수 3주기에서 복소 위상으로 lag=−arg(Y/U)/ω [s], ω=2π/40 [rad/s]. U,Y는 각각 평균을 뺀 입력/복귀의 복소 Fourier 합. 주기 ambiguity는 이 fixture에서 가장 가까운 branch로 해석.

물질수지(누적 외부 유출·유입만):

$$
R(t)= A(t)+P(t)-A(0)-P(0)-\int_0^t F(1-r)(W_f-W_r)d\xi .
$$

R [kg_water], 출력 표는 max_t |R|×1000 [g_water]. 전체 루프에서 내부 E를 다시 더하지 않는다. B0 내부 closure가 거의 0이어도 실제 덕트 저장을 맞췄다는 뜻이 아니다. B1의 고정 큐와 유량이 불일치하면 물질이 비물리적으로 생기거나 사라진다. 이 지표는 보존식에서 유도한 시험 정의이고 표준 허용치가 아니다.

직접 실행한 Python/NumPy 출력(반올림; 0에 가까운 값은 기계 오차 수준):

| 입력 | 모델 | 복귀 W RMSE g/kg_da | 종료 P 오차 g | 최대 내부 closure g | lag s |
|---|---|---:|---:|---:|---:|
| step | B0 | 0.492899 | +0.015360 | 4.96e-12 | — |
| step | B1 | 3.41e-15 | −1.08e-12 | 1.11e-12 | — |
| step | B2 | 3.41e-15 | −1.08e-12 | 1.11e-12 | — |
| ramp_flow | B0 | 0.345372 | +0.003840 | 3.47e-12 | — |
| ramp_flow | B1 | 0.139682 | −0.011825 | 0.098542 | — |
| ramp_flow | B2 | 2.69e-15 | 0 | 1.40e-13 | — |
| sine | B0 | 1.062958 | −0.004022 | 4.06e-13 | ~0 |
| sine | B1 | 2.81e-15 | +2.50e-13 | 2.84e-13 | 7.316508 |
| sine | B2 | 2.81e-15 | +2.50e-13 | 2.84e-13 | 7.316508 |
| sine | ref | 0 | 0 | — | 7.316508 |

해석: 명목 유량 step 및 sine만 실행하면 B1과 B2를 구분할 수 없다. 가변 유량을 포함한 미학습 램프에서는 고정시간 FIFO가 파형/수분수지에서 실패한다. B0는 내부 질량수지 검사를 통과하면서도 사인 지연을 잃는다. B2의 수치상 거의 정확한 결과는 같은 이상 물리의 해석 재귀와 정확히 정렬된 q-grid에 의한 것이며, 실제 장치 예측 정확도, 임의 실수 유량, 응축, 밀도 변화 또는 혼합 체적 검증을 뜻하지 않는다. 여기서 위상과 보존을 둘 다 검사해야 한다는 결론은 해당 fixture 결과에 한한다.

### 6.3 재현 코드(실행한 전체 코드)

Python 3 + NumPy, 외부 데이터·네트워크 불필요. 모델 저장소에는 별도 파일을 추가하지 않고 본 Markdown에 전체 코드를 포함한다.

~~~python
import numpy as np
from collections import deque
D=.25; F0=.01; dq=F0*D; n=16; M=n*dq
r=.6; k=.1; eq=.025; w0=.008; mp0=.1
y0=((1-r)*w0+k*eq)/(1-r+k)
a=r/(1+k)
T=np.arange(0,240,D)

def inputs(case):
    if case=='step':
        u=w0+.004*(T>=10); f=np.ones(len(T),int)
    elif case=='ramp_flow':
        u=w0+.004*np.clip((T-10)/20,0,1)-.003*np.clip((T-80)/20,0,1)
        f=np.where((T>=20)&(T<80),2,1)
    else:
        u=w0+.002*np.sin(2*np.pi*T/40); f=np.ones(len(T),int)
    return u,f

def reference(u,f):
    U=np.repeat(u,f); b=((1-r)*U+k*eq)/(1+k)
    # independent geometric series with prehistory
    x=np.empty(len(U)); y=np.empty(len(U))
    for j in range(len(U)):
        m=j//n
        x[j]=sum(a**h*b[j-h*n] for h in range(m+1))+a**(m+1)*y0
        y[j]=x[j-n] if j>=n else y0
    p=mp0-np.r_[0,np.cumsum(dq*k*(eq-x))]
    ix=np.r_[0,np.cumsum(f)]
    return y[ix[:-1]],p[ix]

def run(u,f,mode):
    q=deque([y0]*n); p=mp0; flux=0.; rows=[]; pp=[p]; residual=[0.]
    A0=0. if mode=='static' else M*y0
    for ui,ni in zip(u,f):
        if mode=='static':
            y=((1-r)*ui+k*eq)/(1-r+k); x=y; nstep=1; dm=ni*dq
        else:
            y=q[0]; nstep=ni if mode=='mass' else 1; dm=ni*dq/nstep
        rows.append(y)
        for j in range(nstep):
            if mode!='static':
                y=q.popleft(); x=((1-r)*ui+r*y+k*eq)/(1+k); q.append(x)
            p-=dm*k*(eq-x)
            flux+=dm*(1-r)*(ui-y)
        A=0. if mode=='static' else dq*sum(q)
        pp.append(p); residual.append(A+p-A0-mp0-flux)
    return np.array(rows),np.array(pp),np.max(np.abs(residual))

def lag(u,y):
    m=T>=120; z=np.exp(-2j*np.pi*T[m]/40)
    return -np.angle(np.sum((y[m]-y[m].mean())*z)/
                     np.sum((u[m]-u[m].mean())*z))*40/(2*np.pi)

for case in ['step','ramp_flow','sine']:
    u,f=inputs(case); yr,pr=reference(u,f)
    print(case,'ref lag',lag(u,yr) if case=='sine' else '-')
    for mode in ['static','fixed','mass']:
        y,p,R=run(u,f,mode)
        print(mode,'W RMSE g/kg',np.sqrt(np.mean((y-yr)**2))*1000,
              'product end error g',(p[-1]-pr[-1])*1000,
              'max closure g',R*1000,
              'lag',lag(u,y) if case=='sine' else '-')
~~~

추가 후속 수치 fixture 제안: 비정수 이동량의 보존 parcel 분할, F=0 구간, 수분 없는 blank, r=0 단일 통과, r→1 경계, 포화·응축의 별도 장부, 복수 혼합체적, 공급·복귀 양쪽 지연, snapshot/restore 전후 배열·flux 동일성. 아직 실행하지 않았으며 결과 not found. 현재 수치 실험은 사용자 프로젝트의 FMU를 사용하지 않았고, 독립 재료/장치 파라미터를 식별하지 않았다.

## 7. 실제 미학습 외란의 재현 계획 및 판정 계약 (e)

### 7.1 공개 자산을 먼저 사용하는 검증 순서

| 단계 | 학습/개발 | 동결 검증 | 합격 의미 |
|---|---|---|---|
| V0 물성/질량 | PsychroLib 변환, 식 단위 | 건량↔습량, 히터 무수분, 포화 경계, 0 RH | 변환/부호 검증 |
| V1 공기 이동 | Buildings 표준 보존 예제, 명목 step | 가변 F ramp, zero/reverse flow, FMI replay, 합성 직접해 | 프로그램 검증 |
| E1 제품 | D01 초기 두 긴 계단/독립 물성 | 세 번째 긴 계단, 단주기 3회; 고장 주기는 별도 | 목재/실험 조건의 부분 검증 |
| E1 열·수분 결합 | D02 한 조립체 | 다른 조립체(권리·원자료 확인 후) | 구성 재료 범위만 |
| E2 공기 계통 | D05 난방 기준 운전 | 나머지 운전 전체 | 센서/시각/공기 모델 일부 |
| E3 실제 루프 | 빈 루프 tracer step, 제품 초기 조건 및 독립 계수 | 미학습 ramp, 역변화, 새 제품 배치, 별도 변동 유량 | 실제 독립 정확도 판정 |

근거 및 접근 URL: https://github.com/psychrometrics/psychrolib ; https://build.openmodelica.org/Documentation/Buildings.Fluid.MixingVolumes.Validation.html ; https://github.com/modelica/Reference-FMUs ; https://data.mendeley.com/datasets/dbfdm6sy6x/1 ; https://zenodo.org/records/10998834 ; https://doi.org/10.1038/s41597-022-01858-6 . 단계/분할 자체는 제안이며 아직 자료를 내려받아 실행한 실측 시험은 아니다.

### 7.2 실제 신규 시험 프로토콜과 공개 재현 패키지

E3에서 제안하는 설비: 외기/보충 포트의 명령·실측 W_f, 혼합체적 입출구, 공급과 복귀, 건조실 출구, 배기, 각 F/T/RH/p, 실제 저울(제품 총질량 및 독립 건량), 배수 응축수, 가습 투입량, 벽 저장 또는 빈 장치 blank 계측. 보존성 tracer와 수증기의 응답이 다르면 벽의 흡방습/응축 여부를 분리한다. D01의 빈 시편 보정 및 독립 전달계수 측정, D02의 별도 경계/물성 시험, Lorenzetti의 지연 연구가 이 설계의 동기이다. https://doi.org/10.1016/j.dib.2024.110729 ; https://doi.org/10.1007/s12273-024-1176-8 ; https://energyanalysis.lbl.gov/publications/effect-room-air-recirculation-delay .

최초 목표는 일정 온도 및 정방향 고정 F(실제 10 g/s의 mass basis 확인), 의도적 상승/하강 step, 별도 느린/빠른 ramp 및 주기 입력. 동일 배치에서의 연속 전환을 독립 반복이라고 하지 않으며, 실제 계측 시상수와 예상 지연을 확인한 뒤 샘플 주기를 사전 확정한다. 구체적인 실제 장치 습도 범위, ramp 속도, 허용차, 필요한 반복수는 not found. 이를 임의 설정하여 현실 수치로 제시하지 않는다.

추천 공개 재현 자료 구조(제안; 본 요청에서는 GitHub에 다른 파일을 생성하지 않는다):

~~~text
P106-benchmark/
  manifest.json          # source DOI, version, licence, file sizes, SHA256
  topology.json          # CAD hash, face roles, dry-air volume/ports
  calibration.csv        # sensor offsets, uncertainty, independent coefficients
  initial_state.json     # every gas volume, duct parcel and product state
  train_runs.csv         # batch IDs and permitted input/output channels
  heldout_manifest.json  # sealed whole-run IDs and allowed input signals
  inputs.csv             # time_s, W_f, F_f,F_r,F_s,F_e, T, p, control commands
  measurements.csv       # time_s, port_id, T,RH,p,W, product mass, drain, quality
  reference.csv          # synthetic analytic or cross-solver; label as such
  run_options.json       # solver, FMU version, fixed step, interpolation, seeds
  scoring.py             # phase, transient, closure, mass/temperature metrics
  README.md              # how to download, run, licence, known issues
~~~

FMI Cross-Check의 input/reference/options 파일 계약과 BOPTEST의 기준 제어·API·시나리오 분리는 이런 구성의 직접 참고다. https://github.com/modelica/fmi-cross-check/blob/master/FMI-CROSS-CHECK-RULES.md ; https://github.com/ibpsa/project1-boptest ; https://doi.org/10.1080/19401493.2026.2656363 . 원본은 불변 보관하고 파생 데이터의 단위 변환, resampling, 삭제된 행, 보정/센서 offset을 별도 기록한다. 다운로드 시 제공된 checksum 검증 외에 우리 저장본 SHA-256을 기록. 파일 라이선스가 불명확하면 외부 재배포 대신 DOI/메타데이터 참조를 등록한다.

### 7.3 위상, 질량 장부, 측정 불확실성

실측 비교의 회귀 오차를 소프트웨어 closure와 분리한다. 실제로 독립 측정된 전역 장부:

$$
R_{obs}(t)=\Delta(A+P+B+L)
-\int_0^t(\sum F_{in}W_{in}-\sum F_{out}W_{out}+H-C_{out})dt.
$$

A 기상수분, P 제품물, B 벽/흡착제, L 내부 액상 [kg_water]; 외부로 배수된 C_out만 외부 유출 [kg/s]. 독립 계측을 이용할 때만 R_obs를 실험 closure로 부른다. A가 모델에서 계산되면 A의 추정 불확실성을 표시하고, E를 RH flux로 추정한 다음 같은 flux를 대입하는 자기 검증을 금지한다. D01 독립 계량 및 D06 끝점 수량 예시는 서로 다른 수준의 질량 관측이다. https://doi.org/10.1016/j.dib.2024.110729 ; https://github.com/larco-dataset/utils ; 보존식 근거 https://handbook.ashrae.org/Handbooks/A15/SI/A15_CH30/a15_ch30_si.aspx .

제안 척도:

- 계단/램프: 안정 전후 출력 자체의 50% 교차시각 차이, 10–90% 상승시간, W_r RMSE와 bias. 안정치가 없는 경우 t50를 강제로 계산하지 않음. 주기: §6.2의 위상 lag, 진폭비, 입력 주기 분기 모호성 제거. T/RH를 변환한 W로 비교.
- 제품: 독립 M_p의 전체 시계열 RMSE(kg)와 종료 X 오차(kg/kg_d), 제품 온도/제약 위반, 수분 제거량의 부호.
- closure: R_end 및 max|R(t)| [kg_water], 분모가 충분히 양수인 경우 100|R_end|/|ΔP_obs|[%]. 빈 루프는 외부 총 수분 유입을 사전에 분모로 지정하거나 절대 kg 보고. 관측·모델 각 수지 모두 명시.
- 불확실성: W=g(T,φ,p), u_W²≈JΣJ^T; J=∂g/∂(T,φ,p), Σ 센서 공분산. 유량, 제품 저울, 시간 동기화, 저장량 및 응축수 측정 오차까지 R에 전파. 시간상관과 calibration bias를 수천 행으로 나누어 축소하지 않음. 근거 JCGM 100:2008 GUM https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; ASME V&V 20 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

### 7.4 채택/반증 계약

공통 엔진 baseline은 현재 시변 입력 없이 두 경계에서 판정하는 모델을 시간별 준정상 비교에 사용하되, 지연 없는 혼합체적 대안 B1a와 보존 지연 B2도 별도로 비교한다. 모든 팔은 동일 초기/입력/제품 계수, 같은 측정 마스크와 스냅샷을 사용한다. 위상 lag 오차, W RMSE, mass, closure, 열 제약을 사전에 지정한 임계값과 측정 불확실성에 비교한다. 실제 목표 숫자 not found; 문헌의 서로 다른 실험 오차를 허용오차로 복사하지 않는다.

**반증 또는 채택 보류:** ① 빈 루프에서 독립 측정 체류시간으로 예측한 step/ramp 파형 불일치 반복, ② 제품을 넣었을 때 실제 장부 잔차가 불확실성·사전 허용량 초과, ③ 고정 F에서만 맞고 시변 F에서 closure 악화, ④ 독립 질량 대신 복귀 습도의 미래값을 입력해야만 맞음, ⑤ 새 프로파일별 재적합 없이는 제품/온도 예측 실패, ⑥ 복잡 모델이 더 단순한 모델보다 유의한 개선을 하지 못함. 마지막 경우 복잡 모델이 물리적으로 틀렸다고 단정하는 대신 불필요한 복잡도를 보류한다. 이는 프로젝트용 사전 등록 제안이다. §6 실행은 ③에 대한 합성 반례만 제공한다. BOPTEST 대회 훈련/새 경계와 실제 적용 한계 https://doi.org/10.1080/19401493.2026.2656363 ; ASME 검증 원칙 URL 상동.

## 8. 조사 결과의 한계 및 구현 우선순위

- 기존 P106 원문을 읽고 중복된 기본 문헌/기존 합성 실험은 반복하지 않았다. ASHRAE·기존 Modelica/FMI의 핵심 정의는 수식과 인터페이스 근거로만 다시 인용했다.
- 가장 유망한 신규 데이터는 D01이며 라이선스/원문/독립 계량/전달계수가 확인되었다. 실제 Excel 파일과 원시 행의 다운로드/해시/모델 실행은 하지 않았다. D02는 Zenodo 직접 조회 429, D05는 DOI/API 열기 실패, LARCO v5 직접 조회 429였으므로 검색된 공식 레코드와 원문 설명 범위만 기록했다. D03 공개 PDF는 서지/초록 및 다운로드 위치만 확인했다. 데이터 파일의 권리와 결측을 확인하지 못한 항목은 not found. 문헌 공개 접근과 데이터 라이선스를 구별했다.
- 추가 합성 시험은 실제 실행했으나 fixed vs mass queue만을 대상으로 했다. 위의 새 데이터에 대한 우리 엔진 모델 결과, 임의 3-D 유동·온도/압력 변화·실제 혼합지연·실측 제품과 복귀 공기 파형의 동시 정확도는 not found. 조건이 모두 충족된 실측 E3 공개 데이터 및 대회 역시 not found.
- 우선 구현: (1) 근거 카드에 D01/D02 자료의 단위·라이선스·계측 한계를 등록, (2) Modelica 예제와 PsychroLib로 V0/V1 회귀시험, (3) 누적 건공기 질량 이동 및 snapshot의 보존 검증, (4) 독립 재료 실험 비교, (5) 실제 루프 step/ramp 계측 후 E3 심사. 순서/등급/합성 계수는 연구자가 명시적으로 정한 제안이며 현재 65/100의 점수 재평가는 하지 않는다.

## 9. 우리 경우에 바뀌는 결정 → 지원 출처(최종 표)

| 권고 | 판정 | 지원 원문 URL |
|---|---|---|
| D01을 제품 수분·수착 이력 및 독립 k_m의 첫 추가 실측 자산으로 등록 | E1 최우선 후보, 파일 검사 후 실행 | https://data.mendeley.com/datasets/dbfdm6sy6x/1 ; https://doi.org/10.1016/j.dib.2024.110729 |
| 열·수분 질량·표면 계수를 별도로 측정한 D02 활용 | E1 후보, 라이선스 확인 전 배포 보류 | https://zenodo.org/records/10998834 ; https://doi.org/10.1007/s12273-024-1176-8 |
| D05의 공급·복귀 센서 매핑으로 공기측 테스트, 외기 도입 없음을 계약에 명시 | E2 부분, 폐루프 외기 시험 불가 | https://doi.org/10.1038/s41597-022-01858-6 ; https://doi.org/10.6084/m9.figshare.20520438.v3 |
| D06은 전체 38.2 GB 대신 일반 데이터·메타데이터로 건조기 끝점 수분량 보조 시험 | 제한적 후보, 권리 불일치 해결 필요 | https://zenodo.org/records/18657997 ; https://zenodo.org/records/19666168 ; https://github.com/larco-dataset/utils |
| 물성·수분 혼합 보존·역류 테스트를 회귀 검사로 분리 | V0/V1 우선 | https://github.com/psychrometrics/psychrolib/blob/master/src/c/psychrolib.c ; https://build.openmodelica.org/Documentation/Buildings.Fluid.MixingVolumes.Validation.html |
| 가변 F에서 고정시간 FIFO 대신 보존 이동량 기반 상태를 검토 | 조건부 채택 후보; 본 보고서 §6 합성 시험 결과, 실험 미확인 | https://build.openmodelica.org/Documentation/Buildings.Fluid.FixedResistances.BaseClasses.PlugFlowTransportDelay.html ; https://energyanalysis.lbl.gov/publications/effect-room-air-recirculation-delay |
| 재료 PDE 독립 코드와 FMI 상태 복원 테스트 활용 | V1; 물리 실험과 분리 | https://github.com/OpenFOAM-BuildingPhysics/hamFoam ; https://github.com/modelica/Reference-FMUs/releases ; https://github.com/modelica/fmi-cross-check |
| 기준/훈련/미학습 케이스를 분리하고 실행 결과·KPI 계약을 재현 패키지로 고정 | 채택 권고 | https://github.com/ibpsa/project1-boptest ; https://doi.org/10.1080/19401493.2026.2656363 |
| 실제 제품 질량과 공급·복귀 센서를 포함한 별도 step+ramp E3 실험 확보, 위상과 독립 closure 모두 심사 | 필수 미결; 완전 공개 데이터 not found | https://doi.org/10.1016/j.dib.2024.110729 ; https://doi.org/10.1016/j.buildenv.2010.10.018 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer |
