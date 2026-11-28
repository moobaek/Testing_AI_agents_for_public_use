---
id: S117-webgpt-data
question_id: S117
domain: semiconductor-processes
source: webgpt-data
title: 패키지 개별 분리의 절단 손실과 박리
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PACKAGE_SINGULATION 행의 공정 모델·실측 연결 한계
---
# S117 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S117 보완 연구 — 몰딩 배열 개별 절단 수율 모델에 재사용할 수 있는 공개 증거

조사일: 2026-11-29. 범위: **공개 데이터, 벤치마크 인스턴스, 오픈소스, 재현 패키지 및 검증 대회**에 한정한다. 목표는 새 이론을 나열하는 것이 아니라 TAKT의 이산시간 후공정 모델에 실제로 연결 가능한 시험 자료와, 연결해서는 안 되는 자료를 구분하는 것이다.

## 0. 결론 및 기존 보고서와의 차이

GitHub master의 기존 보고서 research-loop/results/S117/webgpt.md를 읽었다(읽은 blob SHA: a9ccda4dd394302be1686fd9a0212c4d8f6b6509). 기존 보고서는 Wu 등의 DFN 절단 DOE, Shirangi 등의 EMC/Cu 인성, 벌크 EMC 인성, VCCT/BK, 계측 및 V1–V3 검증 계약을 다루었다. 본 보고서는 이를 다시 정리하지 않고 신규 공개 증거를 추가한다. 기존 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S117/webgpt.md .

**채택 판정(제안): 이산시간 절단 모델은 지지 상태가 변하는 경로별 국소 하중 응답표 + 균열/계면 파괴 상태 + 검사·패키지 단위 불량 집계로 유지하되, 검증은 독립된 네 층으로 쪼갠다.**

- V-material: NIST가 공개한 상용 패키징 액상 encapsulant의 경화·변형·잔류응력·수분 흡착 자료를 이용하여 절단 전 상태를 전달하는 엔진을 검증한다. 공개 원자료의 존재가 핵심이다. https://doi.org/10.18434/mds2-3698 ; https://doi.org/10.1109/ECTC51687.2025.00078 .
- V-fracture: NASA의 DCB/ENF/MMB/SLB 및 C-ELS 수치 벤치마크와 MOOSE의 재현 가능한 CZM 테스트, DTU의 실측 하중–변위–균열 개구 원자료를 서로 다른 목적으로 사용한다. https://ntrs.nasa.gov/citations/20120012955 ; https://ntrs.nasa.gov/citations/20220002098 ; https://mooseframework.inl.gov/source/materials/cohesive_zone_model/BiLinearMixedModeTraction.html ; https://data.mendeley.com/datasets/tck7k5257y/3 .
- V-package: Matsuo 등(2024)의 실제 파워 패키지와 별도 ENF 시편 비교는 열부하 박리의 실측 분모가 있는 신규 자료다. 절단 직후 수율은 아니다. https://doi.org/10.7791/jspmee.13.240 .
- V-observation: UltraChip의 산업 C-scan 이미지 및 마스크는 검사 모델을 평가할 수 있다. 그러나 계약 기반 비상업 연구용이고 패키지 절단 수율의 분모가 아니다. https://iiplab.net/ultrachip/ ; https://doi.org/10.1109/TIP.2026.3659292 .

**핵심 결손:** 동일 molded strip의 절단 전후 패키지 ID, kerf 단면 원본·교정 정보, fixture 강성/압력, feed/RPM/힘/냉각 시간 이력, stack·재료 물성, 신규 균열·박리 불량 정수와 전체 검사 분모가 연결된 자유 다운로드 데이터셋: not found. 같은 대상의 재현 코드와 검증 경진대회: not found. 따라서 정량 양산 수율 모델의 승인 상태는 그대로 보류한다. 이 결론은 검색 범위에서의 미발견이지 공개 자료가 존재하지 않는다는 증명이 아니다.

## 1. 증거 분류 및 조사 계약

### 1.1 무엇을 공개 증거라고 부르는가

| 코드 | 근거 유형 | 허용하는 판정 | 금지하는 판정 |
|---|---|---|---|
| E0 | 방정식·공개 문서·설명·특허 | 설계/가설, 입력 계약 | 실측 정확도 승인 |
| E1 | 입력과 기준 출력이 있는 수치 인스턴스 및 공개 코드 | 수치 verification, 회귀 시험 | 물리 validation |
| E2 | 다른 소재/하중의 실측 쿠폰, 수지 물성 원자료 | 해당 소재·경계의 물리 validation 또는 알고리즘 시험 | 목표 절단 수율 검증 |
| E3 | 실제 패키지의 단면·SAT·검사 집계, 다른 부하 또는 불완전 조건 | 관측량·물리 위험 순서의 제한 비교 | 절단 인과관계·양산 절대 수율 |
| E4 | 목표 절단 공정의 paired 원자료, 독립 보정과 holdout | 선언한 적용 영역에서 정량 예측 판정 | 다른 stack·blade로 무제한 외삽 |

위 분류는 본 보고서가 만든 데이터 채택 기준이다. Verification과 validation의 용도 구분 참고: https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 . 공개 상태와 재사용 권한은 별도 필드로 둔다. 다운로드 가능/신청 가능/논문 그림만 접근 가능/유료/엠바고를 구별하며, 저장소에 공개되어 있다고 MIT·CC BY라고 추정하지 않는다.

### 1.2 검색 및 제한 사항

일반 웹 검색으로 NIST CHIPS 데이터, Data.gov, Zenodo, Mendeley Data, NASA NTRS, GitHub 공개 문서, J-STAGE, IEEE, Imperial College/ESIS, 공개 특허와 중국 UCAS 데이터 페이지를 탐색했다. 검색어는 package saw/singulation/QFN/DFN, cut section, kerf, burr, EMC/Cu delamination, C-scan, fracture toughness dataset, DCB-UBM, cohesive zone benchmark, 界面剥離/封装切割 등으로 변형했다. 기존 보고서에서 이미 사용한 문헌은 경계·정의 연결에 한해서만 재인용했다.

원문 확인 수준: NIST 논문과 Matsuo 논문은 공개 PDF의 텍스트를 열어 확인했다. PDF 페이지 스크린샷 시도는 실패했으므로 그래프의 눈대중 digitization은 하지 않았다. NIST 원자료 CSV 직접 열기는 캐시 실패로 행 수와 값 자체는 미확인이고 카탈로그의 파일 목록·논문 본문을 확인했다. NASA 2012 보고서 직접 열기는 403, 2022 C-ELS 메타데이터는 열람 성공. ANSYS 수치 매뉴얼 페이지는 열람했다. DTU와 Zenodo 자료는 메타데이터/파일 목록을 확인했으며 실제 압축 파일은 다운로드·실행하지 않았다. UltraChip 원자료 신청은 하지 않았다. 소스 빌드, 신규 실험, 보정 적합, 성능 실행은 수행하지 않았다. 따라서 아래의 '사용 가능'은 접근 경로와 범위가 확인된 후보를 의미하며 재현 성공을 의미하지 않는다.

## 2. (a) 절단 경계와 데이터 계약 — 원자료가 연결되는 위치

범위 가정: 후공정에서 경화된 EMC와 Cu leadframe 또는 유기 기판을 갖는 배열의 기계적 블레이드 절단. 몰딩 상태가 입력이며 배열이 패키지로 분리되어 절단 직후 검사하는 순간이 종료다. 레이저, punch, bare Si dicing, 리플로우 열충격은 서로 다른 시험이다. 경로와 tape/jig 구분의 근거는 기존 보고서 및 DISCO QFN 응용자료: https://www.discousa.com/eg/solution/library/dicing/qfn.html . 부분 절단–de-flash–반대편 절단의 실제 공정 사례는 https://patents.google.com/patent/US11562929B2/en 에 있다.

다음은 **제안 데이터 레코드**다. 실제 측정하지 않은 변수는 0이 아닌 null과 reason을 기록한다.

| 레코드/필수 키 | 입력/측정값과 단위 | 신규 공개 자료 연결 | 아직 필요한 대상 데이터 |
|---|---|---|---|
| material, lot, cure | 층 재질, t_i (m), E_i (Pa), ν_i, CTE α_i (K⁻¹), 경화율, 수분분율, 초기응력(Pa) | NIST mds2-3698, Matsuo Table 1–2 | 실제 양산 lot 물성/초기 결함 |
| strip, package, cut, pass | 행·열, blade path, x,y,z (m), t(s), v_f(m/s), N(rpm), 절입 깊이(m), blade ID/wear | 특허 Fig.1–3의 패스 유형 | 연속 실제 경로, 속도 이력 |
| fixture, segment | tape/jig 종류, 지지점·접촉면, Δp(Pa), F_hold(N), k_s(N/m), 남은 bridge | 공개 절단별 정량치 not found | 진공 로그, 실제 지지강성 및 동적 응답 |
| section, coordinate | top/mid/bottom의 kerf, sidewall taper, chip depth, crack length, burr length (µm) | 특허 Fig.4B는 burr/recess 요약 | 위치 대응 단면 원시 이미지, 배율·교정·불확도 |
| load history | F_x,y,z(N), P(W), edge T(K), coolant Q(m³/s) | NIST는 열/수분 상태만; 직접 절단 로그 not found | 동일 cut ID의 센서 동기 신호 |
| observation | pre/post 검사법, 계면 j, mask, 검출한계, package ID, 불량 label, 검사 가능 면적(m²) | UltraChip 이미지/mask, Matsuo SAT 집계 | 동일 ID pre/post와 검사 사유 |
| yield ledger | N_in, N_pre_good_paired, N_inspected, k_new, unknown, lost | Matsuo 열부하 시험의 N, UltraChip 영상 수는 별도 | 절단 원인의 신규 package 불량 k/N |

출처: https://doi.org/10.18434/mds2-3698 ; https://www.jstage.jst.go.jp/article/jspmee/13/5/13_240/_pdf ; https://patents.google.com/patent/US11562929B2/en ; https://iiplab.net/ultrachip/ . 이 표는 원자료 매핑 제안이며 출처에 모든 열이 실려 있다는 뜻이 아니다.

### 2.1 계측 정의와 시간 축

절단 경로에 수직인 같은 z 깊이의 정상 벽 좌표를 u_L,u_R (µm), 설계 중심을 u_0 (µm), street 폭을 w_s (µm)로 정의한다.

$$w_k=u_R-u_L,\quad e=(u_R+u_L)/2-u_0,\quad m_{\min}=(w_s-w_k)/2-|e|.$$

세 변수의 단위는 µm. 지그나 테이프의 이동·신장 전후 좌표를 fiducial로 등록하고, 별도로 정상벽 기준 최대 치핑 침입 c_max와 균열 길이 a_max를 기록한다. 픽셀 길이 q (µm/px), 픽셀 수 차 Δn이면 w_k=qΔn. 독립 오차라는 가정에서는 표준불확도:

$$u_{w}^2=(\Delta n)^2u_q^2+q^2u_{\Delta n}^2.$$

u_q는 µm/px, u_Δn은 px. 공분산이 있으면 교차항 추가. 이미지 획득 해상도, 시편 가공으로 생긴 손상, edge threshold 오차도 별도 평가한다. 구체적인 kerf 측정 불확도는 not found. 위는 정의와 오차전파 제안이며, NIST 불확도 지침 https://www.nist.gov/pml/nist-technical-note-1297 및 기존 kerf 정의 https://www.disco.co.jp/eg/products/manual_dl/book_kerfcheck.html 참조.

지지의 정적 근사 F_hold=|Δp|A_eff (N), k_s=ΔF/Δδ (N/m)는 별개이며 면적 A_eff(m²), 변위 δ(m). 계측된 지지 강성/슬립이 없는 절단 데이터에 정량 힘을 보충하지 않는다. feed는 실제 위치 차분 v_f=Δs/Δt (m/s)로 기록하고, N>0에서 회전당 이송은 60v_f/N (m/rev)이다. 게임 tick마다 평균 feed로 peak를 소실시키지 않도록 진입/교차점/이탈을 내부 이벤트로 저장한다. 이산화 설계 제안의 경로 근거: https://patents.google.com/patent/US11562929B2/en ; https://mooseframework.inl.gov/source/materials/cohesive_zone_model/BiLinearMixedModeTraction.html (lagged 상태의 수치 한계).

## 3. 신규 공개 실측 원자료 — 소재 초기 상태와 독립 물성

### 3.1 D01 — NIST CHIPS: 경화·잔류응력·수분 2.5 GB (우선 1)

Centellas, Romberg, Tao, Landauer, Schoch Jr., Nguyen, Holmes, Stafford, Soles (2025), Advanced Metrology Suite for Linking Residual Stress to Fundamental Properties of Thermoset Packaging Materials, IEEE 75th ECTC, pp.432ff. 논문: https://doi.org/10.1109/ECTC51687.2025.00078 ; 본문 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=959548 .

- 입수: NIST 공개 데이터 DOI https://doi.org/10.18434/mds2-3698 ; https://data.nist.gov/od/id/mds2-3698 ; https://catalog.data.gov/dataset/data-for-advanced-metrology-suite-for-linking-residual-stress-to-fundamentalproperties-of- .
- 라이선스: 카탈로그의 NIST open license https://www.nist.gov/open/license . 개별 파일 license.txt 및 SHA256을 다운로드 시 확인.
- 크기: 약 2.5 GB, 카탈로그에 122 resources 표시(체크섬·문서 포함, 122개 독립 시험이라는 뜻이 아님). CSV/XLSX/MAT, DIC 영상 7z, 도표 이미지. 공개 목록만 확인했으며 압축 해제 후 행 수는 not found.
- 실제 시료: 상용 액상 반도체 encapsulant; transfer-mold EMC와 동일 품종으로 취급 금지. 공급자 SDS Table I의 silica 질량분율 61–70%는 조성 범위이지 연구자의 직접 함량 측정이 아니다.
- 원자료 위치: 논문 Fig.4(a) OWCh, Fig.4(b) DIC strain, Fig.4(c) stress; Fig.5(a,b) conditioned/unconditioned film curvature 및 Fig.5(c) water uptake/desorption. 데이터 카탈로그 파일명과 도표 번호가 연결된다.

| 대상 | 논문 관측 조건/불확도 | 재사용할 원자료 위치 |
|---|---|---|
| DSC 경화율 | -40~300°C, 0.5/1/5/10°C/min, 약 10–15 mg, 질소 퍼지; 온도·열유속 표준불확도 약 ±1%, ±3% | Fig.2 및 DSC data; https://doi.org/10.18434/mds2-3698 |
| rheology/gel | 100°C 등온, OWCh 0.9–25.2 rad/s, 임계 선형 변형률 약 0.3% at 100°C; 비경화 유사 수지 비교 OWCh 오차 약 ±10% | https://data.nist.gov/od/ds/ark:/88434/mds2-3698/_hold/Rheology_data/Fig%204%20-%20OWCh%20-%20moduli%20at%2010%20rad%20per%20s.csv |
| DIC shrinkage | 100°C 60 min 후 165°C 60 min, 0.5 Hz, ROI의 1.23 µm/px; strain noise floor 22.4 µm/m; decorrelation 결측 구간 존재 | Fig.4b 및 DIC images/processed data; https://doi.org/10.18434/mds2-3698 |
| stress/curvature | Si cantilever 4×35 mm, 기판 583.3±0.6 µm, film 78.9±12.7 µm, 건조 후 약 2% RH, 35–65°C 반복; curvature resolution 2×10⁻⁴ m⁻¹, stress resolution 약 0.02 MPa | https://data.nist.gov/od/ds/ark:/88434/mds2-3698/_hold/Stress_bench_data/Fig%205a%20-%20Curvature%20of%20conditioned%20thin%20film.csv |
| 습윤 경로 stress | 건조 반복 후 ambient 5일, 다시 열사이클; 초기에 다른 곡률, 건조 경로와 접근 | https://data.nist.gov/od/ds/ark:/88434/mds2-3698/_hold/Stress_bench_data/Fig%205b%20-%20Curvature%20of%20unconditioned%20thin%20film.csv |
| vapor uptake | 약 21 mg, 65°C 건조 360 min, 25/50°C 등온에서 60%RH 약 630 min 후 2%RH 약 360 min; 질량 resolution ±0.1 µg, RH control 표준불확도 ±1% RH (제조사 사양) | https://data.nist.gov/od/ds/ark:/88434/mds2-3698/_hold/Stress_bench_data/Fig%205c%20-%20water%20vapor%20sorption%20desorption.csv |

표의 모든 수치: 논문 §II–IV 및 Fig.4–5, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=959548 . 파일 URL은 카탈로그에서 확인한 직접 링크이며 이번 조사에서는 서버 응답/CSV 헤더 및 행 수 확인에 실패했다. resolution과 전체 측정불확도를 동일시하지 않는다. 스트레스 파일 설명: https://data.nist.gov/od/ds/ark:/88434/mds2-3698/_hold/Stress_bench_data/Stress_data_notes.txt .

재현 가능한 방정식 및 출력 정의(논문 §III):

$$\xi(T)=\frac{1}{\beta\Delta H_T}\int_{T_0}^{T}\dot Q(T')\,dT',\quad \tan\delta=G''/G'.$$

ξ는 경화율(무차원), β는 heating rate(K/s), ΔH_T(J)는 반응 총열, Qdot(W)는 동일 시료 기준 열유속(질량 정규화한다면 둘 다 J/kg 및 W/kg로 통일), G',G''는 Pa. 100°C에서 frequency-independent tanδ가 되는 시각을 gel 관측량으로 쓴다.

곡률 κ (m⁻¹), 필름 응력 σ_f(Pa)의 관계(논문 Eq.1):

$$\kappa=\frac{D-D_0}{D_0}\frac{\cos\theta}{2L},\quad
\sigma_f=\frac{\kappa h_s^2 M_s}{6h_f A_1},\quad
A_1=\frac{1+h}{1+hm(4+6h+4h^2)+h^4m^2}.$$

h=h_f/h_s, m=M_f/M_s, M_i=E_i/(1-ν_i). h_f,h_s는 두께(m), M은 biaxial modulus(Pa), D,D_0는 레이저 spot 간격(m), L은 광학 거리(m), θ는 입사각. 수분량 w=(m_t−m_dry)/m_dry (kg/kg), 분모는 conditioning 완료 건조 질량.

[관측/모델 구분] Fig.4에서 gel 약 67 min, 최종 shrinkage strain 약 4%, 유효 shrinkage 약 2%로 저자가 해석했다. Fig.5(c)의 25°C/60%RH에서 약 630 min 후 질량 증가 약 0.10%, 미포화. 이들은 해당 시험의 결과이지 모든 EMC의 물성 상수가 아니다. E_f=3.99 GPa, ν_f=0.35는 논문이 가정한 값이며 CTE_f=15×10⁻⁶ K⁻¹은 datasheet 인용, 독립 실측으로 재분류 금지. Si E_s=130 GPa, ν_s=0.28 역시 문헌 입력. 출처 동일: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=959548 .

판정: E2. 공통 엔진에서 기존 열·수분 모형과 경화 이력을 이어받는 초기 상태의 검증에 적합. 실제 blade load, cut edge 균열, Cu/EMC Gc, package-level yield, 절단 fixture의 유효 계수: not found. 열경화/습도 데이터의 적합도가 높아도 이를 절단 수율 validation에 합산하지 않는다.

### 3.2 D02 — NIST의 별도 cure 데이터

Kotula, Tao, Tu, Lee, Holmes (2025), Advanced Characterization of the Cure Kinetics of a Liquid Encapsulant, ECTC. https://catalog.data.gov/dataset/advanced-characterization-of-the-cure-kinetics-of-a-liquid-encapsulant ; https://doi.org/10.18434/mds2-3702 ; https://data.nist.gov/od/id/mds2-3702 . 11 resources(포털 링크 포함), TXT/XLSX, Fig.6 Raman spectra, Fig.7 Rheo-Raman 파일. NIST open license: https://www.nist.gov/open/license . 전체 byte 수/반복 시편 수/원시행 수 not found. 경화 상태 관측 방식의 교차검증 후보이며 D01과 동일 로트 여부 not found: 독립 validation으로 선언하기 전에 소재 및 시편 ID 중복 확인. 절단 물성, 하중, 불량 개수는 not found. 포털에서 물성/재료/장비별 자료를 추가 탐색할 수 있다: https://pages.nist.gov/CHIPS-AWACKSM-data/ .

### 3.3 D03 — DTU 혼합모드 파괴 원자료 45개 DCB-UBM (우선 2)

Rubén Erives (2023), Dataset of mixed-mode R-curves from DCB-UBM fracture tests of a UD glass/epoxy composite, Data in Brief (2023 June); https://pmc.ncbi.nlm.nih.gov/articles/PMC10090237/ . 관련 Erives, Sørensen, Goutianos (2023), Composites Part A 165, 107346: https://doi.org/10.1016/j.compositesa.2022.107346 . 데이터 https://data.mendeley.com/datasets/tck7k5257y/3 (2023-02-03 v3), DOI https://doi.org/10.17632/tck7k5257y.3 , CC BY 4.0.

- 입수: v3의 Download All, 원시·처리·입력·후처리 스크립트. v1 메타데이터의 디렉터리 이름 Raw_Data, Input_data, Processed_data, Post_processing_scripts: https://data.mendeley.com/datasets/tck7k5257y/1 . v3 내부 전체 파일명, 총 byte 수, 개별 시편 수치, force/disp 불확도 수치 not found(압축파일 미열람).
- 크기: 불균등 굽힘 모멘트를 가한 45개 DCB 시편. 힘 센서 2개, 시각, acoustic emission, 균열단 개구 변위 등 실측 원자료와 J-integral, end opening, 파괴 관련 처리량, MATLAB 후처리 스크립트가 데이터 논문에 명시.
- 검증: 하중→개구→J/R-curve 처리 파이프라인과 모드별 모델의 역추정, 시편 단위 holdout.
- 제한: UD glass/epoxy의 큰 fibre bridging이 포함된 R-curve다. silica-filled EMC/Cu나 package cut의 Gc가 아니고, MATLAB 실행 환경 라이선스는 데이터 CC BY와 별개다. 훈련·검증 시편 분리와 스크립트 의존성 확인 필요. 직접 절단량/패키지 수율: not found.

D03의 제안 비교량은 J(a) [J/m²] 및 normal/tangential opening δ_n,δ_s [m]로 두고, J_ref(a)는 동일 crack extension a [m]의 처리 결과로 한다. 단순한 선형탄성 임계값만으로 섬유 bridging을 재현할 수 있다고 가정하지 않는다. 원시 힘/개구를 입력으로 사용한 경우 그 변수를 동시에 독립 예측 검증량으로 세지 않는다.

### 3.4 D04 — 독립 복합재 시험 영상/힘/AE 원자료

Joki, Grytten, Hayman, Sørensen (2020), Engineering Fracture Mechanics 239, 107274, https://doi.org/10.1016/j.engfracmech.2020.107274 ; 동 저자 (2016), Composites Science and Technology 128, https://doi.org/10.1016/j.compscitech.2016.01.026 . 데이터 https://zenodo.org/records/4280500 (v1, 2020-11-19), DOI https://doi.org/10.5281/zenodo.4280500 .

| 파일 | 용량 | 역할 |
|---|---:|---|
| CHO test matrix 130405B.xlsx | 120.1 kB | 시편·시험조건 |
| DCB UBM - Experimental results.zip | 66.5 MB | 하중–변위 |
| DCB UBM - Acoustic Emission.zip | 24.0 MB | AE |
| DCB Images.zip | 2.4 GB | 시험 중 영상 |
| 총 파일 용량(포털 표기) | 2.5 GB | 다운로드 시 MD5 확인 |

Zenodo 원문에서 LVDT와 clip-on extensometer로 끝단 개구의 normal/tangential 성분을 산출했다고 확인. 파일은 Open이며 라이선스 종류는 웹 추출 Rights에 식별되지 않아 not found; 다운로드 전에 Zenodo API/권리 표시 재확인. 시편 수/센서 교정 불확도 숫자 not found. 검증 가능한 것은 DCB 하중·개구 이력 및 균열 추적 모듈이며, 재료 전이는 불가. D03과 별개 자료이나 시편 공유 여부는 논문/ID로 확인 후 독립성 판단. 출처(파일명·크기): https://zenodo.org/records/4280500 .

### 3.5 D05 — 이종재 접착의 DCB/ENF와 별도 실구조 시험

Špirk, Kalina (2025, Zenodo v1; 레코드 technical metadata 2026-01-09), Dataset for Validated Cohesive Zone Models of Steel–CFRP Adhesive Joints with SikaPower 1277. https://zenodo.org/records/18130892 ; https://doi.org/10.5281/zenodo.18130892 . 입수: Dataset_Polymers_SikaPower1277_Steel-CFRP.zip, 7.1 GB, MD5 6d0fdc4f067695054e7773d00a13aa28. 기록은 Open, 정확한 라이선스 및 연결 논문의 venue/year 상세 not found; 라이선스 재확인 전 재배포 금지. DCB/ENF, 인장, lap shear, hollow beam bending의 실측과 사진/수치 자료를 포함한다. 쿠폰 보정→다른 구조의 하중 예측 절차를 시험하기 좋은 후보이나 steel/CFRP/구조용 접착제에 한정된다. 목표 EMC/Cu 계수나 절단 수율, 원시 파일별 계측 불확도 not found. 동일 데이터셋에서 보정과 구조 시험을 분리한다. 이 자료는 다운로드/실행하지 않았다.

## 4. (b) 파괴 지배식과 실행 가능한 수치 벤치마크

### 4.1 B01 — NASA delamination benchmark suite (코드 verification 우선 1)

Ronald Krueger (2012), NASA/CR-2012-217588, Application of Benchmark Examples to Assess the Single and Mixed-Mode Static Delamination Propagation Capabilities in ANSYS. https://ntrs.nasa.gov/citations/20120012955 . 2D DCB (mode I), ENF (mode II), MMB/SLB (mixed mode)의 네 시험 형식에서 자동 VCCT 균열 성장의 하중–변위 응답 비교. 공개 보고서 다운로드 경로는 있으나 원 PDF 직접 열기 403; 전체 페이지 수, 원시 input deck 별도 첨부 및 공개 소프트웨어 라이선스 not found. NTRS의 Public distribution 표시는 소스코드 라이선스가 아니다.

동 계열:
- Krueger (2010), NASA/CR-2010-216723, DCB 피로 성장의 수치 기준: https://ntrs.nasa.gov/citations/20100027539 . 별도 피로 자료이며 기계 절단의 단발 파괴 상수 아님.
- Krueger (2013), DCB/MMB 정적 전파 비교, ANSYS/Abaqus, 보고서 NF1676L-16582: https://ntrs.nasa.gov/citations/20140002898 . public use permitted 표기(공개 색인). 일부 상용 코드 입력 제어값에 민감.
- Krueger & De Carvalho (2022), NASA TM, A Benchmark Example for Delamination Propagation Predictions Based on the Calibrated End-Loaded Split Specimen. https://ntrs.nasa.gov/citations/20220002098 . Public Use Permitted; 첨부 NASA_TM_2022_02_25.pdf. 두 시작 균열 길이(불안정/안정 전파), 3D aligned/misaligned mesh와 두 수준 mesh refinement. 실측이 아니라 수치 benchmark. 저자가 미해제 node 및 zig-zag crack front 같은 수치 인공물을 보고했으며 비기본 설정이 더 적합했던 경우가 있다. 실행 deck, 전체 크기 not found.

**재사용 가능한 구체 인스턴스:** ANSYS Workbench Verification Manual 2025 R2, VM-WB-MECH-099 (Fig.131, Results Comparison), https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/wb_vm/wbvt_VM-WB-MECH-099.html . Krueger 2012 Fig.14에 대한 2D plane strain graphite/epoxy DCB. 문서 1개 시험 케이스, 상용 Ansys 권리 표시, open-source solver는 아님.

| 입력/기준 | 값(해당 인스턴스에만 적용) |
|---|---:|
| E11 / E22 / E33 | 139 / 10.16 / 10.16 GPa |
| B / 2h / 2L / a0 | 25 / 3 / 150 / 20 mm |
| G_Ic / G_IIc | 0.170 / 0.494 kJ/m² |
| mixed-mode 상수 n | 1.62 |
| 문서 하중 변위 d | 1.96 mm |
| 기준 G_I | 0.170 mJ/mm² = 170 J/m² |
| Ansys node matching / matched meshing | 각각 0.17036 mJ/mm² = 170.36 J/m² |

모든 값: 위 VM-WB-MECH-099. 탄성의 다른 방향 물성, Poisson 비의 첨자 정의, 경계 구속의 상세 deck은 문서 그림과 NASA 원문에서 확보해야 한다. 위 단위 등식은 단위 환산. 이 값은 실측 파괴인성이 아니라 benchmark에 주어진 입력/수치 참조. 오류 0.36 J/m², 상대오차 0.212%는 기준 대비 계산 및 문서 보고와 일치한다. 본 조사에서 독립 재실행하지 않았다.

### 4.2 재현용 축약식과 단위

[확립: 제한 조건] 기존 균열의 선형탄성 에너지 방출률 G (J/m²)는 잠재에너지 Π(J)의 균열 면적 A(m²)에 대한 감소율이다.

$$G=-\left.\frac{\partial\Pi}{\partial A}\right|_{\text{prescribed loading}},\quad
G_I \simeq \frac{F_n\,\Delta u_n}{2b\,\Delta a},\quad
G_{II}\simeq \frac{F_s\,\Delta u_s}{2b\,\Delta a}.$$

F_n,F_s(N): VCCT에서 균열 선단의 대응 nodal force; Δu_n,Δu_s(m): 선단 뒤 상대 개구/미끄럼; b(m): 유효 폭; Δa(m): 가상 연장 길이. 단일 2D 폭을 전제로 한 대표식이며 힘/변위 node pairing, 부호, 메시 길이, 3D front 및 이종계면 mode convention에 따라 구현을 확인한다. B01에서 메시와 solver 옵션 영향을 분리하는 이유다. VCCT 상세 근거(기존 보고서와 연결): Krueger (2004), Applied Mechanics Reviews, https://pages.mtu.edu/~gmodegar/MEEM6130/AMR_2004_109.pdf ; 신규 벤치마크 https://ntrs.nasa.gov/citations/20220002098 .

[확립/구현 관행] Cohesive zone의 순수 모드 bilinear law를 검증용으로 정의한다. K_pen [Pa/m], t_max [Pa], δ0=t_max/K_pen [m], δf=2Gc/t_max [m], Gc [J/m²]. δf>δ0인 경우, 단조 증가 개구 δ에 대해:

$$t(\delta)=
\begin{cases}
K_{\rm pen}\delta,&0\le\delta\le\delta_0\\
t_{\max}\frac{\delta_f-\delta}{\delta_f-\delta_0},&\delta_0<\delta<\delta_f\\
0,&\delta\ge\delta_f
\end{cases},\quad
\int_0^{\delta_f}t(\delta)d\delta=\frac12 t_{\max}\delta_f=G_c.$$

혼합모드 BK 구현의 예:

$$r=\frac{G_{II}+G_{III}}{G_I+G_{II}+G_{III}},\quad
G_c(r)=G_{Ic}+(G_{IIc}-G_{Ic})r^\eta.$$

r,η 무차원, 각 G는 J/m², G_T>0에서만 r 정의. Mode III와 II의 임계값을 같게 사용하는 단순화의 적용 여부를 명시한다. 압축 접촉은 별도 접촉법칙으로 처리. 기준: Camanho & Dávila (2002), NASA/TM-2002-211737의 구현을 설명하는 MOOSE 공식 문서 https://mooseframework.inl.gov/releases/moose/2022-06-10/source/materials/cohesive_zone_model/BiLinearMixedModeTraction.html ; 현재 문서 https://mooseframework.inl.gov/source/materials/cohesive_zone_model/BiLinearMixedModeTraction.html .

[제안] 검증용 bilinear scalar 상태: d=0~1, H_n=max(H_{n−1},δ_n), d(H)=δf(H−δ0)/(H(δf−δ0)) for δ0<H<δf, 범위 밖은 0 또는 1, t=(1−d)K_pen δ. 순수 모드 인장/제하의 회귀 시험 전용이며 일반 비례하지 않는 mixed-mode 이력 법칙은 별도. 임의 mixed-mode/속도 의존성의 검증 없이 이 scalar를 실제 패키지 파괴 진전으로 사용하지 않는다. 모델 기준과 수치 regularization 참고: https://mooseframework.inl.gov/source/materials/cohesive_zone_model/BiLinearMixedModeTraction.html .

### 4.3 O01 — MOOSE (실행 가능한 기준 솔버 우선 1)

- 저장소 https://github.com/idaholab/moose ; LGPL-2.1 https://github.com/idaholab/moose/blob/next/LICENSE . 설치는 https://mooseframework.inl.gov 의 공식 Getting Started에서 선택한 release를 고정.
- 코드/시험: solid_mechanics module, BiLinearMixedModeTraction; 공식 문서에 링크된 modules/solid_mechanics/test/tests/cohesive_zone_model/bilinear_mixed.i. 2022 release의 대응 위치는 modules/tensor_mechanics/test/tests/cohesive_zone_model/bilinear_mixed.i. 문서에 2D 두 block과 interface 테스트 및 물성 파라미터가 포함된다. https://mooseframework.inl.gov/source/materials/cohesive_zone_model/BiLinearMixedModeTraction.html ; https://mooseframework.inl.gov/releases/moose/2022-06-10/source/materials/cohesive_zone_model/BiLinearMixedModeTraction.html .
- 규모: 직접 확인한 예제 1개(2D 두 block); repo 전체 byte/빌드 RAM/실행시간 및 해당 버전 gold CSV 개수 not found. 테스트에서 penalty_stiffness=1e6, GI_c=1e3, GII_c=1e2, normal_strength=1e4, shear_strength=1e3, eta=2.2, viscosity=1e−3가 쓰인다. 단위 시스템을 명시하지 않은 test 값이며 공정 계수가 아니다.
- 검증: mode mixity, damage onset, traction, unloading/reloading 및 dissipated energy, time step sensitivity. 한 개의 수치 구현 대조만으로 실측 정확도 주장을 하지 않는다.
- 알려진 제한: 문서가 implicit softening의 수렴 문제, 점성 regularization, lagged separation, Heaviside smoothing을 명시한다. viscosity와 alpha를 실제 물성으로 몰래 보정하지 않으며 mesh와 step size를 변화시켜 결과가 안정되는지 확인한다. cut simulation에 필요한 블레이드 접촉·제거·금속 소성·동적 파괴·마모 측정까지 자동으로 주지 않는다.

### 4.4 O02 — COMET-FEniCSx 예제 두 개 (가벼운 독립 교차검증)

Jérémy Bleyer (2024), Numerical Tours of Computational Mechanics with FEniCSx, Zenodo software v0.1, https://doi.org/10.5281/zenodo.10470942 ; 소스 https://github.com/bleyerj/comet-fenicsx ; 프로젝트 문서가 CC BY-SA 4.0 표기: https://github.com/bleyerj/comet-fenicsx/blob/main/index.md .

| 예제 | 입수 및 검증 | 한계 |
|---|---|---|
| Cohesive zone modeling restricted to an interface | Python script / Jupyter notebook / complete sources 링크; FEniCSx 0.9.0 명시; https://bleyerj.github.io/comet-fenicsx/tours/interfaces/czm_interface_only/czm_interface_only.html | 미리 지정한 interface 외 균열 경로를 검증하지 않음 |
| Cohesive zone modeling of debonding and bulk fracture | heterogeneous plate/inclusions의 interface·bulk facet CZM, DG 기반; https://bleyerj.github.io/comet-fenicsx/tours/interfaces/intrinsic_czm/intrinsic_czm.html | facet 균열 경로 및 mesh sensitivity 검토 필요, 실제 cut test 아님 |

규모: 확인한 2개 실행 예제, 소스 byte/메시 원소 수와 benchmark 시간 not found. 예제의 구성식/재료와 MOOSE bilinear law를 동일하게 맞추지 않고 출력 숫자를 직접 대조하는 것은 금지. 자료의 CC BY-SA 조건, 별도 FEniCSx 의존성 라이선스 및 연구/제품 통합 방식 확인. 본 조사에서는 실행하지 않았다.

### 4.5 O03 — panels: semi-analytical DCB notebook 패키지 (탐색)

Castro & D'Souza (2026), Semi-analytical methods for plates, shells and stiffened panels, Zenodo https://doi.org/10.5281/zenodo.2541522 . 소스 https://github.com/saullocastro/panels ; BSD-3-Clause, https://raw.githubusercontent.com/saullocastro/panels/main/LICENSE ; python -m pip install panels . 공개 문서 https://saullocastro.github.io/panels/cohesive_zone.html .

문서 검색 색인에서 8개 문헌 DCB 비교 목록, notebooks/, notebooks/results/*.npz, notebooks/dcb_mode_I_validation_summary.ipynb를 확인했다. 문서 본문 직접 열기는 캐시 실패했으므로 파일 내부, 기준값, 실제 실행시간은 미확인. 8개가 모두 독립 실측 DCB라는 뜻이 아니며 MMB reference가 포함된다. 코드 크기와 notebooks 원시 데이터별 라이선스 not found. 얇은 판·층의 응답표 생성 후보이고 3D cut edge·불규칙 경로·동적 abrasive loading을 직접 예측하는 모델은 아니다. 실제 적용 전 두께/beam 가정과 대상 strip geometry 비교 필요.

## 5. (c) 대상 소재 계수, 측정 조건과 실패 영역 — 신규 산업 자료

### 5.1 D06 — Toshiba/Kagoshima의 ENF + 실제 파워 패키지 SAT

Matsuo, Kubo, Yamamoto, Tanabiki, Ikeda (2024), Evaluation of Metal/Resin Interface in Semiconductor Packages Using the Method of Predicting Delamination at Dissimilar Material Interfaces, Journal of Smart Processing, 13(5), 240–245. https://doi.org/10.7791/jspmee.13.240 ; 본문 6쪽 PDF https://www.jstage.jst.go.jp/article/jspmee/13/5/13_240/_pdf ; 서지 https://www.jstage.jst.go.jp/article/jspmee/13/5/13_240/_article/-char/ja/ . 약 1,097 K PDF, 저널 free access, © 학회. 기계 판독 원자료, FE input deck, 별도 재배포 허용 라이선스 not found. 그래프 스크린샷은 실패하여 본문에 쓰인 수치만 채택했다.

| 입력/조건 | 보고 값 및 위치 |
|---|---|
| Cu ENF 시편 | 82×10×1.5 mm, Cu 위 수지 67×10×4 mm, pre-delamination 25 mm, Fig.3 §2.3.1 |
| roughness Ra | 미처리 0.06–0.10 µm, 거칠기 처리 0.25–0.35 µm, §2.3.1 |
| 수지 | transfer mold 수지 A,B, 경화온도 175°C, Tg 130°C, Cu 순도 98% 이상, §2.3.1 |
| ENF 시험 | 지지 span 46 mm, R5 mm 압자, 0.5 mm/min, -65/25/100/200°C, 약 20 min 온도 평형, 각 조건 N=3, §2.3.2 Fig.4 |
| FE | plane strain coupon, ANSYS 2022 R2, tip mesh 0.3 mm, frictionless precrack contact; warpage 역추정 stress-free 167°C, §2.4.1 |
| 제품 모델 | Cu corner 초기 quarter-circle 0.01–0.4 mm, 25°C 평가, 0.1–0.4 mm 구간 평균 Ki 사용, §2.4.2 및 §3.2 Fig.11 |
| 소재 입력 Table 1/2 | Cu E=100 GPa, ν=0.33, CTE=18 ppm/K; Si E=130 GPa, ν=0.28, CTE=2.6 ppm/K; 수지 E(T) Fig.5 사용 |
| Kic 실측 기반 변화 | 200°C에서 25°C 대비 대략 1/10로 감소, Fig.9 본문; absolute curve의 개별 좌표 및 표준불확도 not found |

모든 수치: https://www.jstage.jst.go.jp/article/jspmee/13/5/13_240/_pdf . ENF의 force maximum은 직접 관측, J와 Kic는 동일 최대하중과 FEM/열잔류 상태를 결합하여 역산한 값으로 직접 관측과 분리한다. Table 1의 온도 의존 수지 물성을 단일 상수로 축약하지 않는다. 원시 하중–변위 및 온도/힘 센서 calibration 불확도 not found.

저자가 사용한 총괄 응력확대계수의 정의(식 1–3의 관계):

$$K_i=\sqrt{K_I^2+K_{II}^2}=\sqrt{G/\beta},\qquad R_K=K_i/K_{ic}.$$

K는 Pa√m (또는 일관된 공학 단위), β는 Pa⁻¹인 재료 탄성 조합 계수, G는 J/m². 서로 다른 재료의 동일 기준길이·응력상태 정의가 필요하다. Kic는 해당 ENF+해석으로 얻은 임계 총괄 계수다. 원문 β 수치의 단위가 웹 추출에서 확정되지 않아 SI 환산은 not found; 숫자 자체를 가져오지 않는다.

**독립 비교의 구조:** 재료별 쿠폰의 파단 하중과 온도 조건을 먼저 얻고, 제품 A/B 형상 모델에서 위험 지표를 구한 뒤, 리플로우 상당의 최대 290°C 열부하를 받은 패키지 SAT 결과와 비교했다. 이 결과는 §6에서 분모까지 분리한다. 열부하 중 어느 시각에 박리가 시작되었는지는 실측하지 않았으며 상온 지표의 경험 임계값 0.06~0.07을 이론적 fracture threshold 1로 해석하면 안 된다. 저자도 고온 저인성에 의한 박리 가능성을 제시했다. 자료에 제시된 ENF 범위 밖인 실제 빠른 절단 하중/열 이력 및 mixed-mode 전영역 적용 가능성: not found.

### 5.2 O04 — ICPeel: 금속 박리 힘의 소성 일 보정

Andena, Contino, Olla, Mariani, Zalaffi, Villa, Passagrilli, Rovitto (2024), 9th International Conference on Fracture of Polymers, Composites & Adhesives, O14.3: https://re.public.polimi.it/handle/11311/1266485 ; https://ssrn.com/abstract=4775811 . 공개 abstract DOC 35.5 kB. Cu와 두 몰딩 수지 조합에 대해 45°/90°/135° fixed-arm peel 시험, Cu adherend 소성 변형의 일 기여가 우세, ICPeel로 계면 파괴에너지 산출 후 notched four-point bending으로 추가 비교한 연구. 수치 Gc, force raw curve, specimen count, instrument uncertainty, input deck 및 공개 재사용 라이선스 not found.

ICPeel 입수: Imperial College London test protocols 페이지의 IC Peel (2006).xls, IC Peel (Digitised)07.xls, ESIS peel protocol (June 07, revised Nov 2010), https://www.imperial.ac.uk/mechanical-engineering/research/mechanics-of-materials/composites-adhesives-and-soft-solids/adhesion/test-protocols/ . 페이지 검색 색인으로 공개 다운로드 목록 확인; 직접 열기 403. 파일 크기와 개방형 소스 라이선스 not found. 무료 접근 가능하더라도 상용 제품에 매크로를 복사하는 것은 권리 확인 후. 이 도구는 공개 수치 절차 후보이지 오픈소스 판정 대상은 아니다.

[확립/측정 관행] 정상 peel의 에너지 수지 개념:

$$G_{\rm input}=\frac{W_{\rm external}}{\Delta A}=G_{\rm interface}+G_{\rm plastic}+G_{\rm other}.$$

각 항 J/m², W_external(J)는 외부 일, ΔA=bΔa(m²)는 새 박리 면적. 시험편 굽힘/저장에너지 등을 적절히 처리하는 실제 ICPeel 공식은 프로토콜과 workbook으로 확인해야 한다. 단순 peel force/width를 EMC/Cu Gc와 동일시하는 것을 금지한다. 이는 신규 Cu/MC 연구의 중요한 경고이며, 절단 중 금속 버와 계면 균열의 에너지 경로를 구분하라는 근거다. https://re.public.polimi.it/handle/11311/1266485 ; https://www.imperial.ac.uk/mechanical-engineering/research/mechanics-of-materials/composites-adhesives-and-soft-solids/adhesion/test-protocols/ .

### 5.3 실제 운전 영역의 경계

| 계수/모델 | 공개 자료의 확인된 범위 | 넘어가면 보류할 것 |
|---|---|---|
| 경화·수분·잔류 상태 | D01의 특정 액상수지 및 열/습도 이력 | transfer EMC, Cu 기판, 절단 순간의 국소 열로 계수 전이 |
| Cu/EMC Kic와 roughness | D06 두 수지, 4개 온도, 두 roughness 군, 저속 ENF | 절단 속도, 다른 표면 도금, 비례하지 않는 혼합모드, 반복 동적 하중 |
| G_Ic/G_IIc/BK 상수 | B01 graphite/epoxy 및 D03 glass/epoxy의 특정 쿠폰 | EMC/Cu 실측 상수로 대입 |
| peel 보정 | O04의 연구 조합과 시험 각도 | 모든 금속 소성/절단 burr를 peel로 설명 |
| blade load 변환계수, k_s, edge heat transfer, wear→flaw rate | 해당 molded array의 독립 실측치 not found | 양산 수율 절대 예측 보류 |

출처: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=959548 ; https://www.jstage.jst.go.jp/article/jspmee/13/5/13_240/_pdf ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/wb_vm/wbvt_VM-WB-MECH-099.html ; https://data.mendeley.com/datasets/tck7k5257y/3 ; https://re.public.polimi.it/handle/11311/1266485 . 판정은 본 보고서 제안. 대상 재료의 보편 published coefficient range를 확보하지 못한 경우 not found를 유지한다.

## 6. (d) 실제 package 관측, 결함 수/단면과 검사 벤치마크

### 6.1 D06의 제품 분모 — 열부하 관측의 재사용 범위

Matsuo et al. 2024 §2.5, §3.3–3.4 및 Fig.12(a,b), Fig.13. https://www.jstage.jst.go.jp/article/jspmee/13/5/13_240/_pdf .

| 조건 | 시제품 수 N | 25°C의 위험 지표 R_K | 저자 본문 박리 발생률 | 정수 결함 수 |
|---|---:|---:|---:|---|
| A, 수지 A, Cu 미처리 | 64 | 0.10 | 약 50% | not found; 반올림된 비율에서 정확한 k 역산 금지 |
| A, 수지 A, Cu roughening | 64 | 0.06 | 0% | 완전검사·정확 0%라는 조건부로 0; 원시 개별 label not found |
| B, 수지 B, Cu clip 구조 | 98 | 0.07 | 4% | not found; 정확한 k를 추정치로 저장하지 않음 |

모든 N과 비율은 위 원문 본문에 기재된 값. 원시 영상과 측정기관의 SAT resolution/LOD/false negative, 검사 불능 여부, 실제 리플로우 시간 이력, pre/post 같은 ID 및 section 원자료 not found. Fig.13은 제품 A 열부하 후 박리 위치의 SAT 시각적 사례이지 절단 SEM 단면이 아니다. 따라서 이것은 E3 관측/전이 사례이며 모델이 Cu 거칠기/수지/형상 영향을 구별할 수 있는지 확인하는 방향성 사례다. 0.06~0.07을 모든 절단의 고정 확률 파라미터로 채택하는 것은 거부한다.

### 6.2 D07 — 실제 QFN 두 번 절단 특허의 측정 그림

Texas Instruments 계열 공개 특허 Sawn leadless package having wettable flank leads, US20180033647A1(2018), US11562929B2(2023). https://patents.google.com/patent/US20180033647A1/en ; https://patents.google.com/patent/US11562929B2/en . 입수: 공개 patent text/images/PDF; 파일 byte 수, 재배포 별도 라이선스 not found. 공개 공개문헌이지 특허청구항의 자유 실시를 보장하지 않는다.

- Fig.1A–C: 양면 2-pass 및 중간 de-flash; Fig.2 정렬 구조; Fig.3 단면 개념도(실측 단면 이미지라고 간주하지 않음).
- Fig.4A: 48-lead QFN의 lead recess에 버가 없는 비율. 원문 설명의 single saw 0–20%, two-cut 거의 100%. Fig.4B: burr size 및 recess depth(mm) 비교. raw numerical rows, 관측 수, 표준편차, 계측 교정/불확도 not found; 본문 수치 외 digitization 하지 않았다.
- 분모는 lead recess이지 package가 아니다. 동일 패키지의 lead 간 의존성이 미확보이므로 패키지 수율로 변환 금지. Burr-free recess를 균열이나 박리 양품과 동일시하지 않는다. 특허 사례는 독립적인 peer-reviewed benchmark가 아니므로 E0~E3 제한 관측으로 취급.
- 실제 절단 데이터에 가장 가까운 신규 사례지만 feed/회전수/fixture 동강성 및 cut section 원시 좌표의 완전한 연결, package-level k/N: not found.

출처(공정, 숫자, 도표 위치): https://patents.google.com/patent/US20180033647A1/en ; https://patents.google.com/patent/US11562929B2/en .

### 6.3 D08 — UltraChip: 산업 C-scan 검사 데이터 (비상업 연구용 신청)

Zhang, Lu, Wang, Liang, Gao, Xue (2026), Improving Unsupervised Ultrasonic Image Anomaly Detection via Frequency-Spatial Feature Filtering and Gaussian Mixture Modeling, IEEE Transactions on Image Processing 35, 1567–1581, https://doi.org/10.1109/TIP.2026.3659292 ; https://ieeexplore.ieee.org/document/11372587/ . 데이터의 공식 배포 페이지 https://iiplab.net/ultrachip/ 의 Table 1 및 Obtaining the Data를 열어 확인했다.

입수: 페이지의 AGREEMENT에 서명하여 연구용으로 신청(luk@ucas.ac.cn). 비상업 학술 연구만 허용, 상업적 이용 금지. 원자료 링크는 신청 후 받는 형식으로 공개 다운로드 CC 라이선스가 아니다. 데이터 총 byte/영상 크기/장비 상세 calibration 불확도: not found. 상용 TAKT 또는 사내 상용 목적 사용은 별도 명시 허가 전까지 제외한다.

공식 Table 1의 영상 수(물리 패키지 생산수 아님):

| Category | Train good | Test hole | Test crack | Test layer | Test good | 합계 |
|---|---:|---:|---:|---:|---:|---:|
| Bonding | 946 | 277 | 27 | 9 | 309 | 1,568 |
| Four-Lead | 2,787 | 394 | 5 | 1 | 405 | 3,592 |
| Two-Lead | 2,134 | 408 | 5 | 0 | 406 | 2,953 |
| 전체 | 5,867 | 1,079 | 37 | 10 | 1,120 | 8,113 |

test 2,246장, defect test image 1,126장, layer 10장, crack 37장. 후자는 공식 표를 합산한 값이다. 출처: https://iiplab.net/ultrachip/ . 폴더 train/good, test/{good,hole,crack,layer}, ground_truth의 픽셀 마스크. Layer 라벨을 임의로 EMC/Cu 박리의 물리 면적과 대응시키지 않으며 label 정의/계면 gate/배율을 원자료에서 확인한다.

**할 수 있는 일:** 영상 anomaly score, mask segmentation, package structure 간 도메인 이동, 소수 클래스에서의 검출 누락 검토. 정상/이상 혼합 test를 의도적으로 구성한 벤치마크라 1126/2246을 생산 불량률로 추정하면 안 된다. Crack/layer test 표본이 희소하고 Two-Lead layer는 0건이므로 해당 범주의 recall은 undefined이다. 모델의 false positive/false negative 검사 성능 검증과 물리 생성 모델의 발생확률 검증을 분리한다.

**할 수 없는 일:** 몰딩 배열 절단 전후 paired 영상, 설비/recipe/stack/force 시간 이력, 단면 깊이, 검사 표본 추출 확률과 전체 production denominator, 실제 결함의 계면별 물성, 실제 제품의 불량률: not found. 저자의 anomaly network 소스, 학습 weights 및 재현 패키지 라이선스도 이번 조사에서 not found. C-scan 마스크가 파괴 모델 validation을 대체하지 못한다.

### 6.4 D09 — flip-chip PARS 실측 사례(요청형이므로 보류)

Chen et al. (2024), In-line imaging and recognition of flip chip fabrication defects by real-time photoacoustic remote sensing system, Photoacoustics 38, 100614. https://doi.org/10.1016/j.pacs.2024.100614 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11101969/ . 저자 본문 검색 색인에서 원본 4,075 영상, defect object 수 27,726 micro / 7,386 medium / 1,078 large, augmentation 후 20,375 영상, 9:1 무작위 분할을 확인했다. 원 논문은 open access이나 데이터는 request 기반이라고 명시한다. 배포 라이선스, 원본 파일 용량, 전체 package 분모, 절단 이력 not found. 부록의 실시간 영상/실험 상세 및 Fig.5 비교가 후보이며, 원본 데이터는 미신청. Augmentation 후 무작위 분할에서 원본/파생 이미지가 양쪽에 들어갈 가능성은 본 보고서가 지적하는 leakage 위험이지 실제 중복이 입증된 것은 아니다. 절단이 아닌 flip-chip fabrication 검사 사례이므로 E3의 관측 모델 참고만 가능. https://www.sciencedirect.com/science/article/pii/S2213597924000314 .

### 6.5 B02 — 공개 경진/평가 서버의 설계 참고, 물리 검증은 불가

직접 singulation의 힘·단면·불량률을 채점하는 공개 competition: not found. 검사 평가의 설계 사례만 채택.

Heckler-Kram, Neudeck, Scheler, König, Steger (2026), The MVTec AD 2 Dataset: Advanced Scenarios for Unsupervised Anomaly Detection, IJCV 134(4), https://doi.org/10.1007/s11263-026-02743-0 . 공식 데이터 https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2 . 8개 시나리오, 8,000장 초과 고해상도 영상, 정상 train/validation, 일부 test label 공개 및 나머지 label 비공개, 공개 평가 서버와 제출 확인 스크립트/PyTorch loader. 총 byte는 not found. CC BY-NC-SA 4.0(상업 금지). 이는 일반 산업 검사 benchmark이며 molded package singulation 또는 물리 측정이 아니다. 외부 서버로 회사 검사 영상/레시피를 보내지 않고, 내부 평가자 분리·hidden label 절차만 차용하자는 제안이다.

### 6.6 측정·수율 분모와 오류를 독립 평가하는 지표

(제안 정의) pre/post 모두 관측된 절단 직전 양품 집합 P에서, 절단 후 제품 규격으로 불량인 지표 I_i:

$$k_{\rm new}=\sum_{i\in P} I_i,\qquad N=|P|,\quad
p_{\rm loss}=k_{\rm new}/N,\quad Y_{\rm sing}=1-p_{\rm loss}.$$

N=0이면 undefined. 검사 미완료·누락·분실은 별도 분모로 보관. 여러 edge·계면 defect가 하나의 package에서 검출되면 k에는 최대 1회만 센다. 관측 성능에는 TP, FP, TN, FN(패키지 또는 영상 또는 픽셀 중 평가 단위를 먼저 고정)과:

$$\mathrm{Recall}=\frac{TP}{TP+FN},\quad
\mathrm{FPR}=\frac{FP}{FP+TN},\quad
\mathrm{IoU}=\frac{|M_{\rm pred}\cap M_{\rm ref}|}{|M_{\rm pred}\cup M_{\rm ref}|}.$$

무차원이며 분모가 0이면 결측/정의 규칙을 사전 선언. 물리 박리 면적비 A_delam/A_interface에는 계면의 실제 관측 면적과 배율/음향 gate가 필요하며, IoU가 높다는 이유로 면적비의 계측 불확도가 0이라는 결론 금지. 검사 class imbalance 및 마스크의 출처 https://iiplab.net/ultrachip/ ; hidden-label 절차 https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2 ; 기존 음향 관측 표준 https://webstore.ansi.org/standards/ipc/IPCJEDECSTD035A2022 . 이 식들은 평가 계약 정의이며 특정 규격의 강제 수율 정의를 주장하지 않는다.

## 7. (e) held-out 검증 패키지 — 공개 자료에 실제로 걸 수 있는 시험

다음 계약은 본 보고서의 설계 제안이며 실행/통과하지 않았다. 이미 열람한 공개 도표는 새 모델 개발자에게 공개된 regression target이고, 본 조사자에게 blind인 것은 아니다. 별도 담당자가 원시 결과를 보관하고 입력/예측/허용오차를 먼저 봉인하면 다음 실행에서 holdout을 구현할 수 있다.

### 7.1 H1 — 코드 수치 검증 (B01 + O01)

- 입력: VM-WB-MECH-099의 geometry/material/initial a0 20 mm, 2D plane strain, 고정 단부와 상대 변위 하중. d(t)는 0→1.96 mm의 문서 하중을 단조 quasi-static 증가시킨다. 정확한 경계 부호 및 양쪽 d 정의는 Fig.131/원문 deck 확인 전 run-blocked. 공개 자료에서 완전 time sequence와 solver tolerances not found; 시간축은 제안된 하중 증분이다.
- 예측량: G_I [J/m²], reaction load [N], crack onset 및 a [mm]; 첫 검증 target G_I=170 J/m². mesh/step refinement 포함.
- 사전 수치 tolerance 예시: 1 J/m² 절대오차(약 0.59% of target), 더 엄격한 허용오차는 intended use의 독립 수렴시험을 통해 결정. 이미 공개 결과를 확인한 상태에서 제안한 회귀 허용오차로 진정한 사전등록/물리 합격기준이 아니다. 타당성은 별도 solver convergence 검사에서 결정한다.
- 합격 의미: E1 숫자 일치; 절단 수율 승격 없음. DCB benchmark 이외 C-ELS 짧은 starter와 mesh misalignment 케이스를 나중에 보정하지 않는 독립 회귀 케이스로 둔다.
- 출처: https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/wb_vm/wbvt_VM-WB-MECH-099.html ; https://ntrs.nasa.gov/citations/20220002098 ; https://mooseframework.inl.gov/source/materials/cohesive_zone_model/BiLinearMixedModeTraction.html .

### 7.2 H2 — NIST 실제 수지 경로의 held-out (D01)

- 학습: DSC와 별도 DIC에서 cure shrinkage, 겔 시점, 온도/수분 특성 추정. Fig.5a curvature 시계열과 해당 원시 시편은 학습에서 배제할 것을 제안. 측정된 E_f/CTE_f가 독립 실측인지 확인하여 입력 provenance를 고정.
- holdout input history: 100°C 60 min, 165°C 60 min curing, 65°C/48 h vacuum drying, 2%RH 근방, 35–65°C 열사이클의 실제 time,T,RH series 및 film/substrate 치수. 동일 입력의 원시 행·온도 램프 상세·초기 curvature 값은 다운로드 후 evaluator만 결과와 분리해 제공한다. 온도 이력은 입력, curvature/stress는 결과. Fig.5b는 다른 초기 수분 이력의 2차 challenge로 지정.
- 예측: κ(t) [m⁻¹], 변화량 Δκ(t) [m⁻¹]; σ_f(t) [MPa]는 동일 계측에서 식으로 환산된 secondary observable이므로 독립 결과 수를 늘리지 않는다. 시간 정렬 정책을 고정하고 start/end/peak bias 및 RMSE를 평가.
- 허용오차: 실제 κ 측정 noise/반복 calibration, 치수 uncertainty, 목표 초기응력 오차 τσ(MPa)를 설계자가 먼저 정한다. 예시로 논문 resolution 2×10⁻⁴ m⁻¹를 참고하되 resolution을 전체 u로 두지 않는다. Eq.1 역관계로 σ 예산을 curvature 허용오차로 변환하고 시편 geometry 오차를 포함. 목표 공정 의사결정 오차 예산의 실제 숫자는 not found. 독립 보정 데이터와 원시 로그 확보 전 formal acceptance not found.
- 출처: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=959548 ; https://doi.org/10.18434/mds2-3698 ; https://data.nist.gov/od/ds/ark:/88434/mds2-3698/_hold/Stress_bench_data/Fig%205a%20-%20Curvature%20of%20conditioned%20thin%20film.csv . 결과 그림이 이미 공개되어 있으므로 현재 연구에서는 공개 reference이며 신규 실행에서 analyst/evaluator 분리 필요.

### 7.3 H3 — 실측 혼합모드 쿠폰의 시편 holdout (D03)

- 자료를 내려받은 evaluator가 45개 DCB의 시편 ID, 모드 조건, 반복/lot을 확인하고 동일 시편의 모든 시각을 한 split에 넣는다. 일부 mode mixity 조건 전체를 holdout으로 둔다. 구체 ID/시편별 수치가 원자료 확인 전 not found이므로 가짜 시편 ID를 만들지 않는다.
- 입력: 시편 치수, independently measured elastic property, time/두 끝단 하중 또는 모멘트 이력, 초기 균열 및 지지 경계. 예측: 개구 δ_n(t),δ_s(t) [µm], J(a) [J/m²], 가능한 경우 reaction force [N](힘을 입력으로 쓴 실험에서는 제외).
- 오차: opening MAE/RMSE µm; J MAE/RMSE J/m²; 개시 시점 s 또는 개시 하중 N; 허용오차는 LVDT/clip-on sensor 및 load cell의 교정값, 훈련 반복 변동, 의사결정 예산으로 holdout 공개 전에 고정. 해당 개별 센서 uncertainty not found, 따라서 수치 합격 기준은 아직 봉인 불가.
- 검증 실패 조건: 스크립트로 만든 J를 fitting과 test에 중복 사용, 시편별 split 위반, 동일 raw 신호에서 나온 파생량을 독립 반복으로 취급, 실제 EMC로 전이.
- 출처: https://data.mendeley.com/datasets/tck7k5257y/3 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10090237/ .

### 7.4 H4 — 산업 패키지 별도 형상 비교 (D06)

공개 결과는 열부하 박리의 교차 제품 사례이며 절단 검증이 아니다. A의 재료 쿠폰을 통해 R_K와 관측 순서의 모델 구조를 정하고, B의 다른 Cu clip 형상을 holdout 후보로 삼는 방법을 재현할 수 있다. B의 입력은 Fig.1 형상 유형, 수지 B, Cu roughness와 실제 제조/열 이력이다. 전체 CAD 치수와 thermal time history not found이므로 완전 독립 실행 불가. B의 예측 대상은 package-level SAT 박리율(percentage points)과 위치; 원문 Fig.12(b) 결과를 이미 열람했으므로 신규 설계의 blind test로 부르지 않는다. 별도 원시 패키지 ID와 수율 허용오차가 없으면 qualitative challenge에 제한. https://doi.org/10.7791/jspmee.13.240 .

### 7.5 H5 — 목표 절단 실물 검증 계약 (아직 not found)

신규 package lot을 실측해야 한다. 고정 stack A와 tape/jig 하나, 승인된 blade/recipe의 범위 안에서, 학습 strip과 다른 strip/lot의 feed/RPM 및 진입 방식 조건을 봉인한다. 아래는 실제 보유 자료가 아닌 측정·파일 설계다.

- inputs.csv: timestamp_s, strip/package/cut/pass ID, x/y/z_m, actual feed_m_s, spindle_rpm, blade_wear, support state 및 bridge ID, forces_N, power_W, coolant_m3_s, T_edge_K, fixture pressure_Pa; 실제 센서 sampling은 피크 보존 검증 후 지정.
- stack.json, material_cards.json: 치수, material/lot, 독립 coupon 파괴 계수와 조건, mold/cure/storage history, 초기 pre-cut observation; geometry 및 시험기 calibration 기록.
- withheld_outputs: cut section의 top/mid/bottom w_k/e/c_max/a_max(µm), 같은 패키지·계면의 pre/post C-scan, delam area(m²), inspector 결과, 검사 분모/결측 및 불량 정수. 수치 계측 uncertainty 포함.
- split: 같은 cut에 접한 두 package와 같은 strip을 분리하지 않는다. 보정 계수, mesh, timestep, geometry role, 난수 seed, 모델 버전과 예측 파일 hash를 결과 열람 전에 고정. 독립 strip/lot 반복 수는 pilot의 군집변동으로 산정.
- 공정 입력의 실제 수치/장비 승인 recipe/계측 결과/개별 section uncertainty는 not found. 이 파일은 아직 생성하지 않았다.

$$e_j=\hat y_j-y_j,\quad MAE=\frac{1}{n}\sum_j|e_j|,\quad RMSE=\sqrt{\frac{1}{n}\sum_j e_j^2},\quad
\mathrm{Brier}=\frac1N\sum_{i\in P}(\hat p_i-I_i)^2.$$

n은 해당 연속량 대응 관측 수, N은 양호했던 paired package 수, p_hat은 모델의 절단 신규 불량 확률. e/MAE/RMSE는 측정량과 같은 단위, Brier는 무차원. 실제 수율 오차는 e_p=100(p_hat_aggregate−p_obs) pp; 또는 10⁶(p_hat_aggregate−p_obs) ppm. Aggregate 예측은 동일 분모의 Σp_hat_i/N. 불량 유형을 중복 합산하지 않는다.

**사전 허용오차:** τ_kerf(µm)는 제품 도면 공차의 모델 할당 예산, τ_delam(pp)는 판정 경계/계측 능력, τ_yield(pp)는 경제적 의사결정을 바꾸는 최소 차이와 품질 계약으로 정한다. 실제 사용자 도면·계약·장비 교정 값이 없으므로 보편 숫자 not found. 예측과 실측 차이의 표준불확도 u_diff²=u_pred²+u_meas²−2cov(pred,meas), expanded U=k_cov u_diff. 제안 guard band: |e|+U≤τ 통과, |e|−U>τ 실패, 그 외 불확정. 수율의 신뢰구간은 strip/lot 군집을 고려하며 계측 불확도와 별도로 평가. 이 규칙은 본 보고서의 공학적 제안이지 규격 강제 합격식이 아니다. 출처: https://www.nist.gov/pml/nist-technical-note-1297 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 ; hidden evaluation 설계 참고 https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2 .

## 8. 공통 엔진에 편입할 최소 실행 구조 (제안)

기존 공통 물리 엔진의 process adapter에서 geometry/재료/지지/검사 규칙을 소유하고, 공통 엔진은 단위/시간/상태/replay/불확도와 외부 모델 호출을 관리한다고 가정한다. 기존 코드 수정 여부는 본 연구에서 확인하지 않았다.

1. **Evidence manifest**: source_url, version, figure/table/file path, authors, license, access, size, hash, material, loading history, measurand/unit, denominator, uncertainty_kind, validation_role, limitation을 기록. 원자료를 복제하지 않고 manifest로 시작; 비상업·라이선스 미확인 자료는 별도 보관.
2. **Offline fracture adapter**: MOOSE나 독립 FEniCSx 모델로 동일 geometry/support와 하중 케이스에서 G, K, damage response 표를 만든다. NASA DCB/C-ELS 회귀시험에 먼저 통과시키고, 수렴 옵션 및 mesh를 저장한다. MOOSE의 viscosity는 수치 안정화 값으로 표기하고 실제 재료의 점성으로 채택하려면 별도 시험 필요.
3. **Discrete cut model**: CAD/실측 street segment를 절단 내부 이벤트로 나눈다. Δs=v_fΔt, 새로 끊긴 연결에 따라 지지 경계를 변경하고, response table의 적용 범위 내에서 하중/열/재료 상태의 최대 위험을 기록한다. 선형탄성 범위에서는 K_bulk=Y_gσ√(πa) (Pa√m), Y_g 형상계수 무차원, σ(Pa), 초기 crack a(m). 계면의 R_G=G/G_c와 벌크 R_Kbulk=K_bulk/K_c를 혼합하지 않는다. 이들 비율은 결함 발생 확률 자체가 아니다. 기존 파괴 기준 참고: https://doi.org/10.1115/1.3173668 ; 신규 수치 benchmark https://ntrs.nasa.gov/citations/20220002098 .
4. **State & replay**: package/edge별 max risk, 누적 제거 길이, crack/damage state, shared cut ID, 검사 여부, unknown 및 material initial state를 저장한다. 필요 시 max(H_{n-1},δ_n)처럼 되돌림 없는 손상 상태를 보존한다. O01의 regularization/lag와 실제 history의 구분 근거: https://mooseframework.inl.gov/source/materials/cohesive_zone_model/BiLinearMixedModeTraction.html .
5. **Yield head**: 목표 패키지 신규 불량의 독립 데이터가 생길 때까지 p를 null로 둔다. 게임용 가상 scenario에서만 명시된 toy coefficients로 난수를 생성하고 이를 측정/검증 수율로 표시하지 않는다. 실제 계수 확보 후에만 shared-cut 상관을 포함한 확률 모델을 별도로 보정. 관측 model의 false negatives는 물리 defect 발생률과 분리한다.
6. **채택 gate**: E1 회귀시험 통과 → E2 소재/쿠폰 독립 검증 → E3 유사 실제 제품 비교 → E4 실제 절단 독립 holdout. 앞선 층의 통과를 뒤 층의 통과로 세지 않음. 공장 게임과 실제 시뮬레이터의 provenance flag를 공유한다.

## 9. 재사용 후보 총괄표 및 알려진 결함

| ID | 자료 | 접근/라이선스 | 규모 | 활용 | 중요한 결함/금지 |
|---|---|---|---|---|---|
| D01 | NIST residual stress | 공개, NIST open license | 약 2.5 GB | 열·수분·경화 초기 상태 | DIC decorrelation, 일부 물성 가정, 절단 없음 |
| D02 | NIST cure kinetics | 공개, NIST open license | 11 resources, byte not found | 경화 관측 교차검증 | D01 독립성 미확인 |
| D03 | Erives DCB-UBM | 공개 CC BY 4.0 | 45 시편, byte not found | 원시 힘/개구→R-curve, holdout | fibre bridging, EMC 전이 불가 |
| D04 | Joki DCB | 공개, 정확 라이선스 not found | 2.5 GB | 영상/AE/힘 동기 검증 | 복합재, uncertainty 미확인 |
| D05 | Špirk/Kalina | 공개, 정확 라이선스 not found | 7.1 GB | coupon→구조 | steel/CFRP, 독립성 확인 필요 |
| B01 | NASA + Ansys DCB/C-ELS | 공개 문서/상용 Ansys, 2022 TM public use | 4개 시험 형태 및 1개 매뉴얼 인스턴스, C-ELS 2 starter | 수치 fracture verification | solver 설정/mesh artifact, raw deck 일부 미확인 |
| O01 | MOOSE | LGPL-2.1 | 예제 1 확인 | bilinear CZM | 수렴, lag/viscosity |
| O02 | COMET-FEniCSx | 문서/작업 CC BY-SA 4.0 | 예제 2 확인 | 독립 수치 교차검증 | interface/facet 제약 |
| O03 | panels | BSD-3-Clause 코드 | 8개 문헌 비교 표기 | 얇은 구조 응답표 | 실제 notebook 미실행, data rights 별도 |
| D06 | Matsuo ENF/SAT | 논문 무료, 데이터 재배포 라이선스 not found | PDF 6쪽, N=64+64+98 | 실물 열부하 박리 방향성 | 실제 절단 아님, k 일부 미확보 |
| O04 | ICPeel | 공개 다운로드 목록, 라이선스 not found | xls 2개 목록 | 금속 소성 보정 | 실제 파일 미열람, 대상 Gc not found |
| D07 | QFN two-cut 특허 | 공개 문헌, 데이터 라이선스 not found | Fig.4A/B 2 비교 | pass, burr 지표 | lead recess 분모, package k/N 없음 |
| D08 | UltraChip | 연구 신청, 비상업 전용 | 8,113 영상 | 검사·마스크 | class 불균형, 절단 인과/수율 불가 |
| D09 | flip-chip PARS | 데이터 요청, 라이선스 not found | 원본 4,075 영상 | 검사 방법 | 원자료 접근 제한, augmentation leakage 위험 |
| B02 | MVTec AD2 | CC BY-NC-SA 4.0 | 8,000장 초과 | 숨은 label 평가 방식 | 물리 공정 아님 |

근거 URL은 각 ID의 본문에 모두 기재하였다. 주요 입수 포털 재확인: https://doi.org/10.18434/mds2-3698 ; https://doi.org/10.18434/mds2-3702 ; https://data.mendeley.com/datasets/tck7k5257y/3 ; https://zenodo.org/records/4280500 ; https://zenodo.org/records/18130892 ; https://ntrs.nasa.gov/citations/20120012955 ; https://ntrs.nasa.gov/citations/20220002098 ; https://github.com/idaholab/moose ; https://github.com/bleyerj/comet-fenicsx ; https://github.com/saullocastro/panels ; https://doi.org/10.7791/jspmee.13.240 ; https://www.imperial.ac.uk/mechanical-engineering/research/mechanics-of-materials/composites-adhesives-and-soft-solids/adhesion/test-protocols/ ; https://patents.google.com/patent/US11562929B2/en ; https://iiplab.net/ultrachip/ ; https://doi.org/10.1016/j.pacs.2024.100614 ; https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2 .

## 10. 최종 판정 — 이 시각이 우리 사례에서 바꾸는 것과 출처

[확립] 에너지/파괴량을 계산할 수 있는 수치 사례, 별도 소재/쿠폰의 계측 원자료 및 검사 벤치마크를 서로 다른 검증 대상으로 관리할 수 있다. [관행] FE/CZM의 mesh, solver, 시험조건 및 소재별 물성 카드를 분리한다. [조건부/논쟁] 상온 R_K 하나를 고온/절단의 보편 불량 기준으로 쓰는 것, 서로 다른 소재의 Gc를 전이하는 것, 검사 데이터의 클래스 비율을 실제 공정 수율로 쓰는 것은 채택하지 않는다. [미발견] package-level paired singulation raw benchmark, 독립 blade-force/fixture/load-to-defect 계수, 실제 단면 uncertainty, 완전한 목표 held-out은 not found. 새로운 데이터의 존재만 확인했을 뿐 실행이나 정확도 승인을 수행하지 않았다. 최우선은 NIST의 독립 계측 원자료와 NASA/MOOSE의 검증 케이스를 별도로 등록하고, 목표 공정의 실제 절단 측정 계약을 별도 개방하는 것이다.

| 변경할 설계/연구 판단 | 직접 근거 URL |
|---|---|
| 경화·수분·잔류응력을 몰딩→절단 상태 연결 검증으로 분리 | https://doi.org/10.18434/mds2-3698 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=959548 |
| fracture engine에는 DCB/ENF/MMB/C-ELS 수치 회귀와 mesh/step 시험부터 추가 | https://ntrs.nasa.gov/citations/20120012955 ; https://ntrs.nasa.gov/citations/20220002098 ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/wb_vm/wbvt_VM-WB-MECH-099.html |
| MOOSE 기준 law와 FEniCSx 독립 구현 비교, 라이선스와 수치 안정화 명시 | https://github.com/idaholab/moose ; https://mooseframework.inl.gov/source/materials/cohesive_zone_model/BiLinearMixedModeTraction.html ; https://github.com/bleyerj/comet-fenicsx |
| 쿠폰 역추정·검증 데이터 관리, 재료 전이 금지 | https://data.mendeley.com/datasets/tck7k5257y/3 ; https://zenodo.org/records/4280500 ; https://zenodo.org/records/18130892 |
| Cu 소성 일·온도·표면 거칠기와 계면 파괴에너지를 분리 | https://re.public.polimi.it/handle/11311/1266485 ; https://doi.org/10.7791/jspmee.13.240 ; https://www.imperial.ac.uk/mechanical-engineering/research/mechanics-of-materials/composites-adhesives-and-soft-solids/adhesion/test-protocols/ |
| 절단 pass, lead-level burr, package-level 신규 불량을 별도 집계 | https://patents.google.com/patent/US11562929B2/en ; https://doi.org/10.7791/jspmee.13.240 |
| 영상 검사 benchmark는 별도 gate, UltraChip 상용 사용은 별도 허가 전 제외 | https://iiplab.net/ultrachip/ ; https://doi.org/10.1109/TIP.2026.3659292 ; https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2 |
| package-level 절단 수율 정량 승격을 보류하고 입력/결과 분리, 사전 허용오차 및 군집 holdout 확보 | https://www.nist.gov/pml/nist-technical-note-1297 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 ; https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2 |
