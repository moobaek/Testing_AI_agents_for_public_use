---
id: P103-webgpt-data
question_id: P103
domain: common-engine
source: webgpt-data
title: 비대칭 경계에서 다공질 성형체의 내부 수분 구배
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — 건조 프로필의 비대칭 경계
---
# P103 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# P103 연구보고서 — 비대칭 양면 건조의 재사용 가능한 검증 증거 및 독립 비교 자산

조사일: 2026-11-29. 일반 웹 검색과 원문·저장소 메타데이터 열람. Deep Research 미사용.

## 0. 판정 요약

**새로 확보할 제1순위는 KU Leuven의 2024년 HB-CB 실험 XLSX 2개와 2025년 국제 HAM 모델 라운드로빈이다.** 기존 수분 프로파일 논문을 읽는 것에서 한 단계 나아가, 같은 배치의 재료 물성, 별도 측정한 표면 물질전달계수, 서로 다른 양면 기후 및 그 반전, 층별 수분 질량과 온습도 응답을 데이터 계약으로 연결할 수 있다. 단, 이 실험은 건축 벽체의 열습기 이동이며 균질 제조 제품 양면에서 모두 순증발하는 실험과 같지 않고, 층별 질량 및 계면 RH는 연속 깊이별 수분량의 직접 관측이 아니다. 원출처: Dang, Janssen, Roels (2024), Building Simulation 17(11), 1893–1907, https://doi.org/10.1007/s12273-024-1176-8 ; 데이터 https://doi.org/10.5281/zenodo.10998834 ; 라운드로빈 Dang et al. (2025), Building and Environment, 112867, https://doi.org/10.1016/j.buildenv.2025.112867 .

**두 번째로는 독립 수치 솔버를 외부 비교기로 두고, 세 번째로는 실제 편면 깊이 프로파일, 양면 노출의 질량곡선 및 비대칭에 따른 변형 데이터를 서로 다른 증거로 관리한다.** 오픈소스가 실제 정확도를 보증하지는 않는다. https://github.com/srouchier/hamopy ; https://github.com/ghorwin/OpenHAM ; https://github.com/OpenFOAM-BuildingPhysics/hamFoam ; https://doi.org/10.5281/zenodo.13843475 ; https://doi.org/10.3390/jimaging6110118 .

동일한 균질 재료·배치에서 편면, 대칭 양면, 서로 다른 양면 기체 건조를 모두 수행하고, 실제 전두께 수분량 프로파일과 독립 저울, 두 면의 순유출량 및 열량, 초기 상태와 물성, 재사용 허가를 동시에 제공하는 기계 판독 가능 공개 실험 패키지: **not found**. 이 결론은 이번 탐색 범위의 부재이지 존재하지 않는다는 증명은 아니다. 기존 보고서의 사암 양쪽 끝면 NMR 그래프는 여전히 유효한 제한적 증거지만 염 혼입 실험이다.

이번 보고서에서 실제 실행한 것은 자체 생성한 시간가변 비대칭 Robin 경계의 수치 테스트다. 외부 XLSX/ZIP 바이너리 다운로드와 공통 엔진 실행, 독립 실험 예측 적합은 수행하지 않았다. 따라서 물리 검증 채택 상태와 기존 자기평가 65/100은 바꾸지 않는다.

## 1. 기존 조사와 분업 및 검색 방법

GitHub 플러그인으로 master의 기존 P103 일반 조사 파일을 읽었다. 기준 blob: eb4162ed8d1a9a56c9a4c05eaf58bfa70f49dfd0. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P103/webgpt.md . 기존 보고서의 카올린·벽돌 NMR, 풍동과 별도 중성자 실험, 사암 염수 양단 건조, 콘크리트 깊이별 RH 표, 롤 접촉 종이, HAMSTAD 및 일반 지배식은 재조사 우선순위를 낮췄다. 새로운 출처를 중심으로 데이터 입수, 권한, 관측량, 결측, 독립 검증 한계를 조사했다. 이미 언급된 콘크리트 데이터는 새로 확인한 파일 구조 및 후속 논문 때문에 제한적 보조 자산으로 재평가한다.

검색 범위: Zenodo, Recherche Data Gouv, Mendeley Data, DaRUS, 기관 연구 포털, 논문 DOI/출판사·저자 공개본, GitHub 공식 저장소 및 PyPI, DELPHIN 공식 문서. 검색어: drying moisture profiles dataset NMR; neutron radiography drying water content profile; one-sided/two-sided drying; capillary porous media drying reproducibility; empirical HAM round robin; hygrothermal benchmark open-source; wood drying dataset; drying surface transport coefficients. 단순 건조곡선, 표면 영상, 용질 영상, 수치 생성 데이터를 실제 내부 수분량과 구별했다. 데이터 저장소의 Open 표시, 파일 목록, 라이선스 및 논문 접근 권한은 서로 다른 속성이다. Zenodo의 공식 안내: https://support.zenodo.org/help/en-gb/2-content/21-can-i-get-permission-to-use-a-specific-record .

열람 한계: 일부 Zenodo 직접 열람은 429 또는 캐시 오류, 논문 일부는 초록/저자 제공 HTML 전문으로 확인했다. 권리 항목이 생략된 메타데이터에서 CC BY를 자동 추정하지 않았다. 파일 크기는 저장소에 표시된 다운로드 크기이며 전체 관측 수나 누적 다운로드 트래픽이 아니다. 데이터 바이너리 내부 해시 재검산, 개별 시트/행 검사, 외부 코드 빌드 및 이슈 전수조사는 미실행. 본 보고서의 not found에는 이러한 확인 제한도 포함된다.

## 2. (a) 평가하려는 물리량과 관측 계약

대상은 두께 L [m], 면적 A [m²]인 평판, 양면 A(x=0), B(x=L), 옆면 물질 불투과, 고정 체적의 다공질 고체로 좁힌다. 비평판, 수축, 반응, 강한 면내 변동은 별도 확장이다. 목적은 공정 종료 시간과 공급 조건 u_A(t), u_B(t)를 결정할 때 가장 습한 지점과 온도 및 구배를 예측하는 것이다. 이는 프로젝트 설계 정의이며, 비교 데이터의 물리량 차이는 Dang et al. (2024) §2–3 https://doi.org/10.1007/s12273-024-1176-8 및 Kapral et al. (2020) https://doi.org/10.3390/jimaging6110118 에서 확인된다.

| 관측량 | SI 단위·분모 | 입수 및 해석 |
|---|---|---|
| w(x,t) | kg-water/m³-product | 깊이별 실제 수분 밀도. 기준 체적 및 자유/결합수 구분 |
| X(x,t) | kg-water/kg-dry-solid | 고정 체적·건조밀도 ρ_d에서 w=ρ_d X |
| θ(x,t) | m³-water/m³-product | w=ρ_l θ; 물 밀도 및 기하 정의 필요 |
| φ(x,t) | p_v/p_sat(T), 0–1 | RH 100φ[%]; 탈착 등온선 없이는 w로 변환 금지 |
| M_Areal(t) | kg-water/m²-exposed-section | 층 두께 적분 ∫w dx. 전체 질량은 단면적을 곱함 |
| Δw, G | kg/m³, kg/m⁴ | Δw=w(L−ε,t)−w(ε,t), G=∂w/∂x; ε는 관측 셀 위치와 일치 |
| j_A, j_B | kg/(m²·s) | 제품 밖으로 나가면 양, 흡습이면 음 |
| T, q | K, W/m² | 고체 및 공기의 온도·열유속을 분리 |

관측 단위는 specimen_id × run_id × time × depth_bin이며, 추정·평가의 독립 단위는 시편 또는 독립 조건 실행이다. 동일 시편의 여러 시간·깊이는 반복 관측이지 독립 시편 수가 아니다. 초기 프로파일, 면별 예정 공기 온도·RH·유동, 면별 사전 측정 계수, 물성 및 기하만 사전 예측에 제공한다. 이후 실측 기후를 입력하는 재현은 hindcast라고 표시하고, 미래 실제 프로파일 및 종료 저울을 입력값으로 쓰지 않는다. 이 분할은 제안이다. 공개 자료에서 실제 실행의 기후·물성·응답을 별도로 제공하는 구조가 모범이다: https://zenodo.org/records/10998834 .

관측 연산자 H는 모델 상태를 측정과 동일한 단위·부피로 바꾼다. 센서가 [a,b] 구간을 평균한 수분을 측정한다면 H[w]=(1/(b−a))∫_a^b w dx. 층별 질량이면 H_l[w]=A∫_layer w dx. RH 센서이면 H[φ,T]를 사용하고 임의의 전역 선형 RH→수분량 변환은 금지한다. NMR의 T₂ 완화시간, CT 밀도, 광학 반사도, Na-MRI 신호, 전기 센서 전압은 교정 없이는 수분 질량값이 아니다. Kapral et al. §2–3, https://pmc.ncbi.nlm.nih.gov/articles/PMC8321203/ ; Musse et al. (2025), Recherche Data Gouv, https://doi.org/10.57745/U495CX ; Chaudhry & Huisman (2025), DaRUS, https://doi.org/10.18419/DARUS-5094 .

## 3. (b) 데이터를 읽기 위한 최소 모델 및 단위 매핑

기존 일반 조사의 방정식 전체를 반복하지 않고 데이터/솔버 인터페이스에 필요한 최소 형태를 제시한다. 무반응 고정 체적에서 총수분 보존, 유효 확산 및 외부 증기압 경계는

$$
\partial_t w=-\partial_x g,\quad g=-D_{\rm eff}(w,T)\partial_xw,\quad
g(0)=-j_A,\quad g(L)=j_B,
$$

$$
j_i=\beta_i[a_w(w_{s,i},T_{s,i})p_{\rm sat}(T_{s,i})
-\phi_{\infty,i}p_{\rm sat}(T_{\infty,i})].
$$

D_eff [m²/s], g,j [kg/(m²·s)], β [kg/(m²·s·Pa)], 수분활성 a_w 및 상대습도 φ는 무차원, p_sat [Pa]. 고체 농도 차에 사용하는 Robin 계수 k_w [m/s]는 기상 농도 계수나 β와 다르다. 표면 증발만 고려하는 축약 열모델은

$$
C_v\partial_t T=\partial_x(k_T\partial_xT),\qquad
k_T\partial_n T=h_i(T_{\infty,i}-T_{s,i})+q_{rad,i}+q_{contact,i}-L_vj_i.
$$

C_v [J/(m³·K)], k_T [W/(m·K)], h_i [W/(m²·K)], L_v [J/kg], 열유속 [W/m²]. n은 바깥 법선이다. 내부 증기 이동을 이미 엔탈피에 넣은 HAM 모델에서는 잠열을 표면에서 전체 유출량으로 다시 빼지 않는다. 출처: Künzel (1995), Fraunhofer IRB Verlag, §2.3–2.5 및 §3.1, https://wufi.de/en/wp-content/uploads/sites/11/Kuenzel_Diss_1994_EN.pdf ; Dang et al. (2024), 식 (2)–(3) 및 기호표, https://doi.org/10.1007/s12273-024-1176-8 ; IAPWS IF97 R7-97(2012), https://iapws.org/technical-guidance/release/IF97-Rev .

HAM 외부 솔버와 비교할 때 유효 D 하나와 액상·증기 분리 모델의 계수를 혼동하지 않는다.

$$
g_l=-D_w(w)\partial_xw,\quad
g_v=-\delta_p\partial_x(\phi p_{\rm sat}(T)),\quad
\partial_t w=-\partial_x(g_l+g_v).
$$

D_w [m²/s]는 여기서 액상 이동 모델의 계수, δ_p [kg/(m·s·Pa)]는 재료 증기 투과계수. 공기 투과계수 δ_air와 무차원 증기 확산저항 μ에 대해 δ_p=δ_air/μ라는 관례를 사용한다면 온도·습도 및 재료별 정의를 동일하게 맞춘다. 재료 함수 w(φ), λ(T,φ), D_w(w), μ(φ)를 동일하게 입력하고 솔버가 다른 변수를 쓰면 관측 연산자를 적용한다. https://doi.org/10.1007/s12273-024-1176-8 ; https://hamopy.readthedocs.io/en/latest/ ; https://github.com/ghorwin/OpenHAM .

실험 비교의 무차원 조건: Fo=D_eff t/L², Bi_m,i=k_w,i L/D_eff, Bi_T,i=h_iL/k_T. 모두 무차원. k_w,i=β_i∂p_v,s/∂w (고정 T에서 선형화). 임의 형상과 재료에서 보편적인 Bi 허용치: not found. 온도차로 내부 증기압 구배가 생기거나, 습윤·건조 이력, 모세관 전선, 섬유 방향성, 수축, 수화·염의 영향이 크면 위 단일 D 모델의 검증은 별도다. Luckins (2025), JFM 1017 A6, §2–6, https://doi.org/10.1017/jfm.2025.10432 ; Havlásek et al. (2025), https://doi.org/10.1016/j.conbuildmat.2025.140385 .

## 4. (c,d) 새 핵심 데이터 자산: KU Leuven 실험과 국제 비교

### 4.1 A1 — 다운로드 가능한 실험 벤치마크

Dang, Xinyuan; Janssen, Hans; Roels, Staf (2024), A comprehensive benchmark dataset for the validation of building component heat, air, and moisture (HAM) models, Building Simulation 17(11), 1893–1907. DOI https://doi.org/10.1007/s12273-024-1176-8 . 출판사 https://www.sciopen.com/article/10.1007/s12273-024-1176-8 ; 저자 제공 전문 https://www.researchgate.net/publication/383473140_A_comprehensive_benchmark_dataset_for_the_validation_of_building_component_heat_air_and_moisture_HAM_models .

데이터: https://zenodo.org/records/10998834 (v1, 2024), https://doi.org/10.5281/zenodo.10998834 . 저장소 공개 표시 Open; 파일별 정확한 재사용 라이선스 이름은 이번 직접 접근에서 not found(429 및 검색 메타데이터에 권리 부분 누락). 재배포 전 Rights를 직접 확인할 것. 논문의 저작권과 XLSX 라이선스를 동일시하지 않는다.

| 파일 (저장소 명칭) | 크기 | 등록 MD5 | 재사용 목적 |
|---|---:|---|---|
| dataset 1_material properties_240607.xlsx | 172.7 kB | d9b501b597fd966cb222a9e2a094d021 | 독립 재료 물성 함수·시험값 |
| dataset 2_boundary conditions+surface transport coefficients+hygrothermal responses_240607.xlsx | 2.3 MB | e769c1426068e1b0f1bc1076e7249f95 | 양면 기후·표면계수 및 응답 |
| 합계 | 2.4 MB(표시 반올림) | — | 다운로드 우선순위 1 |

출처: https://zenodo.org/records/10998834 . 페이지 Download로 두 XLSX를 받거나 Zenodo 레코드 API의 files 링크를 읽고 파일명을 그대로 받는다. URL https://zenodo.org/api/records/10998834 는 접근 시도 실패로 실제 API 응답은 미확인. 정확한 시트 이름·행 수: not found. 등록 MD5는 다운로드 후 별도 검증하며 우리 엔진 입력 변환 결과는 SHA-256을 따로 기록한다.

실험 구조(논문 §2.1, Fig. 1, §3): WA1–WA4 네 벽체 조합. 규산칼슘판(CS), 미네랄울(MW), 목섬유판(WF), 방습층(VB)을 서로 다르게 조합한다. 재료층 한 개는 0.6×0.6×0.1 m, 방습층 두께는 0.1 mm. 옆면 절연 및 프레임 기밀시험을 통해 1D 근사를 적용한다. WA3은 왼쪽 경계에 방습층, WA4는 WF/CS 계면에 방습층을 두어 이동을 제한한다. 실험은 1,440 h(60일)이고 748 h에 양쪽 기후를 반전한다. 공기 경계 두 종류는 2°C/80% RH 및 28°C/54% RH. 어느 면이 어느 기후인지 Fig. 1(d) 및 실제 시계열로 확정하고, 텍스트 나열 순서에 의존하지 않는다. 시편은 약 20°C/50% RH에서 사전 평형화한다. 초기에는 한쪽으로부터 수증기 유입, 전환 후 흡습·건조 방향이 바뀐다. 이것은 양쪽 순유출을 전제로 하는 건조 실험이 아니다.

센서: 논문 §2.1에 열전대 ±0.2°C, RH ±3.5% RH, 열유속계 ±3%의 정확도가 제시되며 재료층을 주기적으로 분리해 저울로 수분 질량을 산출한다. 정확도 표기를 곧바로 표준편차나 합격 허용치로 사용하지 않는다. 개별 저울 정확도 및 시각 동기화 세부 숫자는 이번 확인 범위에서 not found.

위 실험 구조와 관측값 출처: https://doi.org/10.1007/s12273-024-1176-8 ; 저자 공개본 §2.1–3.4 https://www.researchgate.net/publication/383473140_A_comprehensive_benchmark_dataset_for_the_validation_of_building_component_heat_air_and_moisture_HAM_models .

### 4.2 A1 수치: 서로 다른 면의 계수를 독립 입력해야 하는 이유

논문 Table 2, Eq. (2)–(3)은 각 기후 챔버의 표면 물질전달계수를 별도 포화 CS 시편으로 구한다. 직경 10 cm, 건조 면 외 밀봉, 챔버 20°C/70% RH 및 실험실 20°C/50% RH로 설정한 시험에서 질량 감소를 계측한다. 한 시편의 온습도 센서와 다른 시편의 저울 데이터를 대응하는 가정이 있으므로 이 자체가 불확실성이다.

$$
\beta_i=\frac{\Delta m_{\rm loss}/(A\Delta t)}
{p_{\rm sat}(T_{s,i})-\phi_{\infty,i}p_{\rm sat}(T_{\infty,i})}.
$$

β의 분모는 증기압차 [Pa]; Δm_loss는 양수 질량감소 [kg]. 표면 열대류계수는 Lewis 유추로 환산되었고 독립 열유속 실측으로 얻은 값이 아니다. Table 2의 4조합×2면×2시기에서 실제 보고된 값:

| 항목 | 보고된 범위·평균 | 적용 조건 |
|---|---|---|
| β | 2.54×10⁻⁸–6.04×10⁻⁸ kg/(m²·s·Pa) | 해당 챔버 및 위치, 포화 CS의 일정속도 표면 건조 시험 |
| h_conv | 3.30–7.85 W/(m²·K) | β로부터 유추된 대류 성분; 복사 포함 총 h 아님 |
| 첫 시기 왼쪽/오른쪽 평균 β | 4.91×10⁻⁸ / 3.31×10⁻⁸ kg/(m²·s·Pa) | 네 WA 평균 |
| 둘째 시기 왼쪽/오른쪽 평균 β | 3.31×10⁻⁸ / 4.91×10⁻⁸ kg/(m²·s·Pa) | 반전된 조건 |

원출처: Dang et al. (2024), Table 2, §2.3 및 §3.2, https://doi.org/10.1007/s12273-024-1176-8 ; 저자본 https://www.researchgate.net/publication/383473140_A_comprehensive_benchmark_dataset_for_the_validation_of_building_component_heat_air_and_moisture_HAM_models .

계수 자체의 차이를 보여주는 재현 계산: 두 평균을 섞은 β_pool=4.11×10⁻⁸. 동일한 양의 증기압 구동력을 가정한 국소 플럭스에서 첫 시기 왼쪽은 (4.11/4.91−1)×100=−16.29%, 오른쪽은 (4.11/3.31−1)×100=+24.17%의 계수 기반 편차가 발생한다. 평균 β를 쓰는 정책은 조건 반전 후 어느 쪽 편차인지도 뒤집는다. 실제 표면 온도 및 활동도는 서로 다를 수 있으므로 이 숫자는 실제 플럭스나 최종 프로파일 예측 오차가 아니다. 이는 Table 2의 숫자로 계산한 제한적 비교다.

Table 3의 재료별 수치 예(괄호는 원문에서 보고한 표준편차, 표에 없는 값을 보충하지 않음):

| 물성 | CS | MW | WF | 단위 |
|---|---:|---:|---:|---|
| 건조 λ | 0.077 | 0.034 | 0.037 | W/(m·K) |
| 97% RH λ | 0.081 | 0.041 | 0.041 | W/(m·K) |
| 80% RH w | 5.76 (1.08) | 0.38 (0.13) | 10.17 (0.77) | kg/m³ |
| 모세관 흡수 계수 A_w | 1.04 (0.01) | not found | 0.02 (0.00) | kg/(m²·s^0.5) |
| 건조 밀도 ρ | 269.83 (2.27) | 53.90 (0.00) | 101.40 (2.15) | kg/m³ |
| 건조 μ | 3.04 (0.11) | 1.00 | 2.01 (0.03) | 무차원 |

CS의 D_w(w) 함수는 모세관 흡수시험에서 유도되어 Fig. 9와 dataset 1에 연결된다. 숫자 범위·원 데이터 전체는 이번 파일 미다운로드로 not found. 흡수에서 유도한 D를 탈착/건조에 무조건 전이하지 않는다. 원문의 Table 3에는 직접 시험하지 않은 참고 또는 제조사 선언값도 섞여 있으므로 각 값의 provenance를 개별로 복구한다(HTML 표에서 밑줄 표식 유실 가능). 출처: https://doi.org/10.1007/s12273-024-1176-8 , §3.3, Table 3, Fig. 6–9.

### 4.3 A1 알려진 결함 및 사용 구간

원문의 §3.3–3.5에서 다음이 확인된다. WA2 RH3은 결측 구간, WA1 RH2·WA3 RH4·WA4 RH3/RH4는 100%를 넘는 읽기를 100%로 보정한 경우가 있다. 컵시험의 WF/VB μ에 예상 밖 변동, VB 건조 μ의 이상치, MW 등온선의 측정값 변동이 작아 측정 오차의 영향이 커지는 문제가 보고된다. 압력판·수은압입 및 등온선 등 서로 다른 방법의 곡선을 맞추는 처리도 존재한다. 재료층을 분리해 재는 동안 챔버 개방에 의한 경계 교란도 발생한다. 원출처: https://doi.org/10.1007/s12273-024-1176-8 ; https://www.researchgate.net/publication/383473140_A_comprehensive_benchmark_dataset_for_the_validation_of_building_component_heat_air_and_moisture_HAM_models .

따라서 결측=0 처리를 금지한다. 포화 보정 데이터는 정상 점 오차와 분리하고 원래 관측인지 clipping된 값인지 표시한다. 불완전한 자료를 포함한 점수와 제외한 점수를 모두 내고 제외 정책을 잠근다. 이 데이터는 각 층 통합 질량, 계면 및 표면 RH·T, 반전 후 방향성, 다층 접촉 및 막을 통과하는 이동 검증에 강하다. 연속 깊이별 w(x,t), 독립 양면 공기 수증기 순유출량 전체 시계열 및 실제 건조 양면의 정확한 동시 질량 폐합: not found. 그러므로 P103의 전체 두께 실제 수분량 검증으로 단독 승격하지 않는다.

### 4.4 A2 — 국제 라운드로빈을 경쟁형 벤치마크로 사용

Dang et al. (2025), A state-of-the-art empirical round robin validation of heat, air and moisture (HAM) models, Building and Environment, article 112867, https://doi.org/10.1016/j.buildenv.2025.112867 ; 기관 기록 https://orbit.dtu.dk/en/publications/a-state-of-the-art-empirical-round-robin-validation-of-heat-air-a/ ; TU Delft 공개본 기록 https://repository.tudelft.nl/record/uuid%3A057c0fbf-aa33-4e99-bdac-5882aa66cb30 .

2023–2024년 19개국 38개 그룹, 70명 초과 참여로 기술된 비교다. 실측 응답에 대한 모델 비교와 참가 모델 간 비교를 병행한다. 논문은 단계별 NRMSE 및 Pearson 상관계수 r로 평가하고 열 전달은 대체로 잘 맞지만 수분 전달은 입력 물성 구현에 더 민감하다고 보고한다. 실측 자료는 A1과 동일하다. 독립 검증 자료 수를 A1+A2로 이중 계산하지 않는다. 논문 PDF 15.7 MB(TU Delft 기록), 해당 저장소의 논문 라이선스 표시는 정보 없음; 모든 참가자의 기계 판독 출력, 코드·환경 및 참가자별 정확한 라이선스와 파일 크기: not found. 이 비교는 공개 순위표 경쟁 대회가 아닌 공동 라운드로빈이다. 동일 과제의 별도 공개 Kaggle형 경쟁 대회: not found.

우리 활용: A1의 물성 및 경계를 먼저 동일화하고, 외부 솔버/자체 솔버에서 모형 차이와 물성 가공 차이를 분리한다. NRMSE의 분모는 원 논문 정의를 확인한 뒤 재현하고 확인 전 임의로 대체하지 않는다. 우리 지표는 kg/m², kg/m³, RH %p처럼 원단위 RMSE도 별도로 표시한다. 상관계수만으로 일정 편향·크기 편향을 합격시키지 않는다. 실제 실행된 국제 비교가 있다고 해서 우리 엔진 정확도가 이미 검증됐다는 뜻이 아니다.

## 5. (d) 공개 실험 및 재현 패키지 후보: 목적별 분류

A=직접 검증 가능한 측정값 자산, P=간접 또는 부분 관측, N=수치 참조, O=코드. 이 분류는 연구 라이브러리용 제안이다. 공개 기록·논문 원문을 우선하고 원시 수치 미공개인 경우 논문 그림을 CSV로 위장하지 않는다.

### 5.1 직접 깊이 관측 및 일면/양면 대조

| ID / 출처 | 입수·권리·규모 | 관측 및 쓸 수 있는 검증 | 제한·알려진 문제 |
|---|---|---|---|
| A3 Kapral, Zawisky, Abele (2020), Journal of Imaging 6(11)118, https://doi.org/10.3390/jimaging6110118 | 공개 논문 https://pmc.ncbi.nlm.nih.gov/articles/PMC8321203/ ; Fig. 3, 6; 논문은 MDPI OA이나 원시 이미지 재사용 허가와 CSV 크기 not found | CEM I 두 배합 및 A38 세 재료/배합, 옆·바닥 밀봉으로 주로 윗면 건조; 1/3/7일 깊이 수분 및 다른 측정법 비교, 200 μm 영상 해상도 | 실제 독립 원시 파일 not found. 원문상 45°C 건조 기준에 화학 결합수 남음; 케이블 이동, 저수분 픽셀 표시 필터; 표면 건조층을 전기 센서가 놓침; 수화·측정기준 차이 |
| A4 Ketelaars et al. (1995), Chemical Engineering Science 50, 1187–1191, https://doi.org/10.1016/0009-2509(94)00494-C (기존 조사) | 기관 PDF https://pure.tue.nl/ws/files/1402907/617457.pdf ; 그래프 접근, 원시 CSV·포괄 재사용권·파일 크기 not found | 편면 NMR 카올린 실제 수분 프로파일, 비수축 재료 | 이미 기존 보고서 분석. 반대편 별도 유동조건·독립 동기 질량 데이터 not found |
| A5 Rucker, Holm, Krus (2000), Materialsweek Munich, https://publica-rest.fraunhofer.de/server/api/core/bitstreams/16056a85-509f-4189-9bf7-f054da95ba75/content (기존 조사) | 기관 PDF Fig. 3; raw·라이선스·파일 크기 not found | 사암의 양쪽 끝면 건조, NMR/감마 수분 및 염 분포; 40°C, 5/174/430 h 관측 | NaCl·표면 백화의 교란; 두 면의 독립 공기 로그·순수 수분계수 전이 not found. A4와 하나의 동일재료 홀드아웃으로 묶지 않음 |
| A6 Wiberg & Morén (1999), Holz als Roh- und Werkstoff 57, 137–144, https://doi.org/10.1007/s001070050029 | 공개 서지/초록, 관련 학위자료의 도표; 기계판독 CT 시계열·라이선스·크기 not found | 소나무, 가문비, 자작나무에서 CT 밀도 10분 간격, 기후 단계 전환의 내부 전선 및 수분 이동 자료 | 초기 전선 깊이 0.5–1 mm, 일부 조건에서 약 60% MC에 연속 자유수 붕괴가 보고됨. 60%의 기준과 두 면의 상세 노출 기하는 전문에서 확정할 필요; 이를 검증되지 않은 양면 데이터로 분류하지 않음 |
| P1 Havlásek, Šmilauer, Nežerka (2024 데이터/2025 논문), https://doi.org/10.5281/zenodo.13843475 ; Construction and Building Materials 469, 140385, https://doi.org/10.1016/j.conbuildmat.2025.140385 | CC BY 4.0, 5개 tar.gz 총 1.4 MB | 위·아래·양면·밀봉의 빔 변형, 양 끝면 건조 원통의 질량감소, 등온선 및 환경 로그 | 실제 내부 수분량은 직접 측정된 것이 아님. 100시점으로 재표본화; 다른 형상의 질량과 곡률을 합친 독립 폐합 금지 |
| P2 Sekki, Karvinen, Vinha (2020/2021), Journal of Building Physics 44(5), 409–434, https://doi.org/10.1177/1744259120925850 (기존 조사) | Table 6, 기관 공개본 https://researchportal.tuni.fi/files/22191283/1744259120925850.pdf ; 원시 센서 데이터·파일 크기 not found. 기존 조사에서 논문 CC BY 표기 확인 | 암면 vs EPS/PIR의 3깊이 RH, 양방향과 제한된 편면 조건 비교 | RH는 실제 질량이 아니며 수화 영향. 기존 보고서의 RH 9셀 비교를 반복하지 않음 |

A3 측정 변환 예: 기준 건조 이미지 강도 I_cal과 현재 I_tot에 대해 유효 수분 관련 감쇠 I_free=I_tot/I_cal. 논문 식 (3)–(6)의 단순화에 따라

$$
\rho_{\rm free}=-\ln(I_{\rm free})\frac{M_{\rm mol}}{N_A\sigma d},\quad
\theta=\rho_{\rm free}/\rho_l.
$$

M_mol은 대응 원자/물질 몰질량(논문의 원자량·단위 규약에 맞춤), N_A 아보가드로 상수, σ 미시 단면적, d 빔 경로 길이 [m]. 실제 단면적과 몰질량 정의를 교정에 맞추어야 하며 위 관계는 논문의 감쇠 근사를 옮긴 것이다. 45°C 기준 잔존 결합수가 있으므로 총수분이 아니라 해당 기준에 대한 제거가능 수분이다. 검출 200 μm, 노출 5분, Fig. 6 처리 후 400 μm 공간해상도라는 조건을 관측 연산자에 반영한다. CEM I 표면 약 0.6 cm의 얇은 건조층과 센서 누락 사례는 구배 RMSE만 아니라 최대 습윤 위치와 표면층 두께를 평가할 이유다. https://pmc.ncbi.nlm.nih.gov/articles/PMC8321203/ , §2–3.

P1 파일별 재사용 계획(기존 일반 조사에서는 깊이별 데이터가 아니라 제외되었지만, 보조 반증 시험으로 가치가 있음):

| 파일 | 크기 | 사용 |
|---|---:|---|
| ambient_conditions.tar.gz | 1.1 MB | 실제 환경 RH·온도, 시간 원점 주의 |
| curvature_beams.tar.gz | 226.0 kB | 100 mm 높이 위/아래/양면/밀봉 조건 및 50/150/200 mm 위면 조건; 개별 시편과 평균 |
| drying_cylinders.tar.gz | 21.8 kB | 양쪽 끝면 노출, 원주 밀봉, 평균 수분 감소 kg/m³ 및 표준편차 |
| isotherm.tar.gz | 15.4 kB | φ에 대한 수분량 kg/m³, 시험·적합 곡선 |
| creep_shrinkage_prisms.tar.gz | 22.4 kB | 두 측면 건조의 변형, 후속 기계 연성용 |

데이터 레코드에 Gnuplot 소스 및 그림이 있다. 저자의 시간 0은 파일군마다 콘크리트 응결, 28일 또는 34.063일 건조 개시 등 기준이 다르므로 origin을 저장한다. 저자 논문은 21개 대형 빔을 5년 동안 추적했고 비대칭 건조 수축을 근거로 널리 쓰이는 Bažant–Najjar 모델의 RH 분포에 문제를 제기한다. 이는 변형과 수분 모델에 대한 간접 제약이지 측정된 전두께 w가 아니다. 출처: https://zenodo.org/records/13843475 ; https://doi.org/10.1016/j.conbuildmat.2025.140385 .

### 5.2 공개 원시/처리 데이터가 있지만 관측량이 다른 후보

| ID / 저자·연도 / 저장소 | 입수, 크기, 권리 | 검증 가능 | 검증 불가 및 결함 |
|---|---|---|---|
| P3 Musse, Collewet, Challois, Lorho, Quellec, Diascorn (2025), Recherche Data Gouv V1, https://doi.org/10.57745/U495CX | ZIP 약 1.2 GB, 원/처리 MRI, 파일 예 https://doi.org/10.57745/WPYN2K (856.3 KB). 공개 다운로드; 데이터셋 라이선스 명칭 not found | 토마토 건조의 T₂, proton density, 미세공극 및 표피로부터의 거리 프로파일, 형상 변화; Data in Brief 데이터 논문 https://pmc.ncbi.nlm.nih.gov/articles/PMC13049683/ | 평판 양면 경계 아님. T₂·미세공극은 w와 다름. 실제 수분량·질량 자료가 있어도 공간 교정 및 수축 보정 필요; 모든 시편의 동시 독립 면 유속 not found |
| P4 Zhang, Yadong (2022), Zenodo, https://zenodo.org/records/6981719 ; 버전 기록 https://zenodo.org/records/6944872 | 후자 기록 128.6 MB: RAR 128.4 MB 및 NMR/MRI 설정 PDF 165 kB; 라이선스 명칭 not found | 25/150 μm 유리구슬, 균질·불균질 적층, 50°C, 30분 간격, 3–5일, NMR T₂ 건조 경과 | T₂ 분포는 깊이별 물 질량이 아님. 직접 전두께 w 및 양면 기체 조건, 전체 수분수지 not found. 두 버전의 파일 차이 확인 전 혼용 금지 |
| P5 Chaudhry & Huisman (2025), DaRUS V1, https://doi.org/10.18419/DARUS-5094 | ZIP 229.5 MB, F36/W3 모래 물성, Na-MRI 교정, 질량수지·처리 파일. 라이선스 명칭 이번 확인 not found | 염 이동과 증발 질량수지 보조, 교정 과정 검증 | Na 신호를 수분 신호로 변환 금지. 염이 없는 P103 기본 모델의 양면 프로파일 검증 아님 |
| P6 Chaudhry et al. (2026), DaRUS V1, https://doi.org/10.18419/DARUS-6478 | ZIP 18.5 MB; CC BY 4.0 | 불균질 F36/W3 NaCl 용액 증발, 질량감소[g], Na 신호, 물성 및 교정 | 저장소 메타데이터에 바닥 용액 유입 포함; 닫힌 판의 단순 건조와 다름. Na 농도와 물 수분량의 혼동 금지 |
| P7 Rofatto, Tanaka, Zanuncio (2026), Mendeley Data V1, https://doi.org/10.17632/v8pndgcjxd.1 | CSV 및 Page/GPR 스크립트 ZIP, 142 건조곡선×13 시각=1,846행, 유효 1,837행; 총 바이트/라이선스 명칭 not found | Pinus 71곡선, Eucalyptus 71곡선; 평균 건조곡선 baseline, specimen-grouped CV 및 불확실성 비교 | 9개 치명적 기록 오류로 결측(저자 미보간); 깊이별 관측 및 독립 양면 경계 없음. 코드와 데이터 권리는 따로 확인 |
| P8 Tadesse et al. (2024), Mendeley Data, https://doi.org/10.17632/4h7nszxcjs.1 | CC BY 4.0; 트레이 건조/흡착 등온선, 파일 크기 not found | 풍속·온도·적재량 조건별 평균 건조 및 물 활성도 | 동일 재료·평판의 깊이별 측정 및 면별 유출 not found |
| P9 Chiariotti et al. (2026), FLEXHYON/Zenodo v0.0, https://doi.org/10.5281/zenodo.20669090 | ZIP 5.1 GB와 설명 PDF 1.2 MB, Open 표시; 정확한 라이선스 명칭 not found | 건조 전 생세라믹 타일·탄산칼슘 혼합물의 SWIR/hyperspectral 측정 파이프라인 | 깊이별 물 질량의 실제 건조 시계열인지 확인되지 않음. 표면 광학 측정을 3D 수분 프로파일로 채택 금지 |

P3의 데이터 논문과 저장소에 실제 절편/과일 질량·체적·수분값 및 MRI 지도 파일이 기술되어 있다. 예: https://doi.org/10.57745/RWMOBM (fresh), https://doi.org/10.57745/X6AOSX (dried), https://doi.org/10.57745/N7A9FB (거리별 T₂), https://doi.org/10.57745/GZIS14 (거리별 미세공극). 이는 모델의 관측 연산자 설계를 시험할 좋은 자산이지 실제 평판 수분량의 정답이 아니다.

P7의 평균곡선 비교에는 보통 Page 형태 MR=exp(−kt^n)를 사용하며 여기서 MR=(X−X_eq)/(X_0−X_eq), n 무차원, 시간 단위가 s라면 k [s^−n]이다. 실제 데이터 패키지의 MR/시간 단위 정의는 내부 문서를 확인해야 한다. 물리 프로파일을 생성하지 않는 평균 모델이므로 깊이 예측 모델을 이겼다는 판정을 평균곡선 점수만으로 내리지 않는다. Page baseline 재현 자산 근거: https://data.mendeley.com/datasets/v8pndgcjxd/1 .

### 5.3 직접 양면 실제 깊이 관측의 탐색 결론

A3/A4는 직접 편면 수분 프로파일, A5는 양단 건조의 실제 프로파일이지만 염수, A1은 양면 비대칭 및 반전이 있으나 RH와 층 질량, P1은 동일 프로젝트 내 서로 다른 노출 조건의 질량/변형, P3은 공간 대리 관측이다. 이들을 합쳐서 동일 재료에서 편면·대칭 양면·비대칭 양면을 모두 실측한 하나의 패키지라고 부르면 안 된다. 공개 원시 양면 기체 노출 수분 프로파일(양면 공기 T/RH/유속 별도 제어 및 동기화 저울 포함)의 명확한 직접 자료: not found. A5와 A1을 각각 제한된 증거로 두고 같은 배치의 자체 실험을 추가하는 것이 결론이다.

## 6. (b,d) 수치 벤치마크와 독립 실행기

수치적 정확성을 실제 물리 정확도와 분리한다. 원래 보고서의 HAMSTAD를 개념 참고가 아니라 실행 가능한 코드 자산으로 연결한다.

| ID / 프로젝트 | 얻는 방법 및 라이선스·크기 | 검증 가능 | 한계·결함 |
|---|---|---|---|
| O1 hamopy, S. Rouchier, 0.4.0 (2019), https://github.com/srouchier/hamopy ; https://pypi.org/project/hamopy/ | LGPL-3.0 표시, pip install hamopy==0.4.0, wheel 31.3 kB, SHA256 aba7dd6f4583d757f5a7c41c48667a0169e775b07d590ab858d85cbc5aa8f102 | 1D HAM 유한요소, 액상/증기, 독립 두 경계 및 시간 가변 입력, HAMSTAD 3/5 예제 | PyPI 해당 배포 2019년. 최신 Python/SciPy 환경 호환, FMI 지원, 질량 폐합 수치 및 미해결 결함 실측 not found/미시험 |
| O2 OpenHAM, Andreas Nicolai, https://github.com/ghorwin/OpenHAM | GPL-3.0, clone, README의 build/cmake 스크립트, CI 및 scripts/TestSuite; 고정 릴리스 압축 크기 not found | EN 15026/WTA 6.2 계열 1D HAM 참조, 자동격자, 별도 C++ 구현 | arbitrary 3D 또는 제품 제조 물성 보장 아님; P103 독립 실험 결과/FMI not found. GPL 재배포·링크 의무 검토 |
| O3 hamFoam, OpenFOAM-BuildingPhysics, https://github.com/OpenFOAM-BuildingPhysics/hamFoam ; 예제 https://github.com/OpenFOAM-BuildingPhysics/hamFoam-tutorials | GPL-3.0 표시, OpenFOAM 버전에 맞는 tag; 예 v9 of-org_v9.0에서 wmake. 다운로드 크기 not found | 다공질 건축재 결합 열수분, HAMSTAD 4/5 예제 | 대상 OpenFOAM 버전 범위(README org 6–11, com v1806) 밖은 미검증. 해당 사례 수치 검증이지 실제 양면 건조 계수 검증은 아님 |
| O4 Mikkonen (2019) 별도 hamFoam, https://github.com/amikkonen/hamFoam | GPL-3.0, solvers/Allwmake, validationAndVerification/hamFoam/runAll.sh; 크기 not found | OpenFOAM의 수치/벽체 실험 비교 예, 자체 스크립트 비교기 | README가 재료 물성 세부 조정 예정 및 일부 실측만 공개라고 명시; O3와 이름이 같아도 별도 저장소. 데이터 자체 라이선스·실행 재현성 미확인 |
| N1 HAMSTAD 5개 1D 사례, Hagentoft et al. (2004), Journal of Thermal Envelope and Building Science 27(4), 327–352, https://doi.org/10.1177/1097196304042436 | 공식 DELPHIN 비교 그림 https://bauklimatik-dresden.de/en/software/delphin/documentation/validation-of-calculation-algorithms-with-the-hamstad-benchmarks/ ; O1/O3 예제의 별도 권리 확인; 통합 기계판독 참조 파일 크기·포괄 라이선스 not found | 계면, 열·수분 결합 및 해석/수치 비교 | 실측 독립 정확도 아님; 모델들 공유 가정으로 일치할 수 있음 |
| N2 Sontag, Nicolai, Vogelsang (2013), DELPHIN solver validation report, https://tud.qucosa.de/api/qucosa%3A27315/attachment/ATT-0/ ; 공식 검증 페이지 위 URL | 공개 기술 문서, PDF 내 §11 Wetting&Drying 사례; 코드 라이선스 및 원시 출력 크기 not found | 0.2 m 한 층, 외측 일시 습윤 후 양면 건조·내부 수분 재분배 | 저자 정의 시험, 규격화된 참조해 없이 DELPHIN 결과를 참조한다. 독립 실험 아님. 이번에는 검색 원문 발췌를 확인했으며 PDF 페이지 이미지 및 전체 수치 입력은 미확인 |
| N3 Luckins, Ellen K. (2025), Journal of Fluid Mechanics 1017 A6, https://doi.org/10.1017/jfm.2025.10432 ; 데이터 https://zenodo.org/records/15776311 | CC BY 4.0 데이터·논문, dataset.zip 92.0 kB, MD5 b287766d36613adadb3f6ac7fc46afab, README 안내 | 등온 모세관 다공질 매질의 포화도, 증기·액체 유속, 건조전선 및 단계 전환 수치 참조 | 실제 측정 데이터가 아니라 논문 계산 자료. 논문 §6은 정량 실험 비교를 후속 과제로 둠. 비등온/양면 잠열 검증 불가. 코드 자체 전체 포함 여부 not found |

O1 공식 예시에서 왼쪽 Dirichlet T=293.15 K, RH=0.7 및 오른쪽 Fourier T=278.15 K, RH=0.9, h_t=5 W/(m²·K)처럼 별개의 경계 객체를 생성한다. 이는 라이브러리 API 예시값이지 실제 실험의 전달계수가 아니다. https://hamopy.readthedocs.io/en/latest/user-guide/inputs/ . O1은 가장 작은 1D 비교기로 우선 사용하고 O2와 독립 구현 비교, O3는 향후 면내 다차원 확장 후보로 둔다. 이 선택은 제안이며 설치, 빌드, 실제 결과 검증은 아직 하지 않았다. 라이선스 조건은 각 LICENSE 및 예제 자산별로 확인한다. 오픈소스 코드의 복사 통합보다 현재는 버전을 고정한 외부 프로세스/검증 어댑터로 연결할 것을 제안하며, 이 방식이 모든 라이선스 의무를 자동 면제하는 것은 아니다.

N3의 논문은 높은 Péclet 한계에서 두 건조 단계를 단순화하고, 모세관압과 액상 상대투과율 등의 구성식에 따라 건조 전선의 존재가 달라짐을 보인다. 단일 등온 확산 모델의 실패 가능성을 검증하는 수치 반례로 유용하지만, 실제 재료 D의 보정용 실험으로 쓰지 않는다. https://doi.org/10.1017/jfm.2025.10432 , §5–6.

## 7. (e) 재현 비교 절차 및 직접 실행한 수치 시험

### 7.1 비교 모델과 사전 잠금

B0=균일 평균 모델(총 질량이 맞더라도 공간 구배는 0); B1=독립 면을 갖는 상수 D, 등온 보존형 1D 모델; M1=면별 Robin 및 열·잠열, 재료별 D(w,T); M2=액상/증기 분리 HAM. 모든 모델은 동일한 경계 및 정보 마감 시각을 갖는다. B0가 관측 평균을 받아 균일하게 퍼뜨리는 oracle 비교와 실제 예측 baseline은 구별한다. 본 절의 모델·분할은 우리가 선택한 실험 설계이며 문헌 보편 표준이 아니다. 비교 구조 참고 https://doi.org/10.1016/j.buildenv.2025.112867 .

권고 분할:

| 자산 | 개발/보정 | 홀드아웃 | 무엇을 입증하는가 |
|---|---|---|---|
| A1 | dataset 1의 재료물성 및 별도 표면계수; WA1/WA2 첫 시기만 이용 | WA3 또는 WA4 전체 실행; 추가로 WA1/WA2의 748 h 이후 반전을 미재적합 검증 | 층별 질량/계면 RH/T/heat flux; 벽체/경계 전이. 완전히 새 독립 배치의 검증은 아님 |
| A3 | CEM I 한 배합 초기 관측·별도 물성 | 남은 시각 또는 독립 시편; 배합이 바뀌면 재료 외삽으로 표시 | 편면 w 프로파일의 관측 연산자 및 건조층 |
| P1 | 등온선·일부 두께의 원통 질량곡선 | 다른 두께 원통 질량; 빔 위/아래/양면 곡률은 기계 연성까지 독립 검증 후 | 양면 질량, 간접 형상·노출 효과 |
| N1–N3 | 코드 검증 및 디버깅 | 미사용 사례 고정 입력 | 수치 결과의 독립 비교, 물리 정확도 아님 |
| 신규 자체 실험 | 같은 배치 C0 편면, C1 대칭 양면 및 독립 물성 | H1 서로 다른 두 면 동시 건조, H2 면 교환, H3 변동 시간표 | 직접 w 및 독립 질량/열수지. 실제 대상 재료에서만 승인 |

홀드아웃 정답은 데이터 공개로 이미 열람 가능하므로 이를 완전한 블라인드 연구라고 주장하지 않는다. 미래 독립 시험에서는 실행 결과를 저장·해시한 다음 측정 결과 공개를 요청하는 방식으로 개선한다. 후반 시각을 홀드아웃할 때 748 h에서 관측으로 상태를 재초기화하면 순수 예측과 보정된 예측을 분리한다.

### 7.2 질량과 프로파일 오차

고정 형상이며 수분원 없는 경우, 수치 장부에서

$$
R_{\rm num}(t)=M_{\rm num}(t)-M_{\rm num}(0)+
\int_0^t(A_Aj_A+A_Bj_B)\,d\tau,\quad M=A\int_0^L w\,dx .
$$

독립 실험 장부는 두 개를 분리한다.

$$
R_{\rm prof}(t)=A\int_0^L w_{\rm meas}(x,t)dx-[m_{\rm scale}(t)-m_{\rm dry}],
$$

$$
R_{\rm air}(t)=m_{\rm scale}(t)-m_{\rm scale}(0)+
\int_0^t\sum_i\dot m_{{\rm dryair},i}(Y_{{\rm out},i}-Y_{{\rm in},i})d\tau .
$$

R은 kg. Y [kg-vapor/kg-dry-air], 건공기 질량 유량 [kg-dry-air/s]. 기체 저장량 변화, 응축수, 누설 및 다른 수분원은 필요하면 명시적으로 더한다. 동일 저울 변화로부터 계산한 j를 다시 사용해 R_air=0을 얻는 것은 독립 실험 폐합이 아니다. A1에서 층별 질량 측정은 사용할 수 있지만 실제 공기 출입 수증기 질량 전체가 확인되지 않아 R_air의 실측 완결은 not found. A3에서 전두께 그래프 적분과 저울의 같은 시편·동기화 확인 전에도 보류한다.

$$
RMSE_w=\sqrt{\frac{\sum_{r,t,k} a_{rtk}(\hat w_{rtk}-w_{rtk})^2}{\sum_{r,t,k} a_{rtk}}},\qquad
e_\Delta=(\hat w_B-\hat w_A)-(w_B-w_A).
$$

a는 사전 정의한 구간/시각 가중치, RMSE_w 및 e_Δ [kg/m³]. 균일 깊이 격자에서는 a=1, 비균일 깊이는 셀 폭 등을 사용할 수 있다. 층 질량은 kg/m², RH는 %p로 각각 계산한다. RH 지표를 RMSE_w로 이름 바꾸지 않는다. 구배 방향 오류와 최대 잔류수분 오차, 종료 합격 오판율도 별도 기록한다. NRMSE를 사용하는 경우 분모를 명시하고 분모가 0이면 미정의로 둔다. 원단위 오차와 측정 불확실성을 우선 사용한다. 참고: https://doi.org/10.1016/j.buildenv.2025.112867 ; ASME V&V 20-2009(R2021), https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

### 7.3 실행 완료: 시간가변 양면 Robin 제조해 및 질량폐합

이 절은 외부 데이터의 가공값이 아니다. 우리 코드의 면 바인딩/부호·시간표·보존을 독립적으로 반증할 수 있는 해석 제조해를 새로 정한다. 기존 일반 조사에서 사용한 해석해와 RH 표 비교를 재사용하지 않는다. 열연성·실제 재료 검증은 아님.

전체 두께 L=0.02 m, D=10⁻⁹ m²/s, k_w=10⁻⁶ m/s, Δt=1 s, t_f=3,600 s. 전부 합성 시험 설계값이며 문헌 물성 범위로 주장하지 않는다. 수분 밀도 해

$$
w^*(x,t)=a+bx+cx^2+2Dct
$$

는 w_t=Dw_xx를 정확히 만족한다. a [kg/m³], b [kg/m⁴], c [kg/m⁵]. j_A=Db, j_B=−D(b+2cL). Robin 조건 j_i=k_w(w_s−w_{\infty,i}^*)가 성립하도록 w_{\infty,i}^*(t)=w^*(x_i,t)−j_i/k_w를 입력 시간표로 정의한다. 이 값은 선형화된 고체측 평형 구동농도이며 공기 수증기 농도가 아니다. B 밀봉 시 j_B=0. 셀 평균 해석값은 a+bx_k+c(x_k²+Δx²/12)+2Dct. 해의 도출은 직접 계산이며 출판물에서 얻은 실험 수치가 아니다.

| 합성 사례 | a | b | c | j_A / j_B [kg/(m²·s)] |
|---|---:|---:|---:|---|
| one 개발용 | 100 | 1000 | −25000 | 1×10⁻⁶ / 0 |
| two 가변 비대칭 홀드아웃 역할 | 100 | 1000 | −100000 | 1×10⁻⁶ / 3×10⁻⁶ |
| swap two의 거울변환 | 80 | 3000 | −100000 | 3×10⁻⁶ / 1×10⁻⁶ |

one과 two의 초기 프로파일이 다르므로 같은 시편 조건 비교로 주장하지 않는다. 두 번째와 세 번째는 재료/기하 동일 및 전체 초기·경계 거울 변환 시험이다. 매개변수 적합 없이 같은 코드로 계산한다. B0 oracle은 종료 시각 정확한 평균을 받아 모든 셀에 같은 값을 놓으므로, 평균을 맞춘 가장 유리한 상황에서도 내부 구배를 표현하지 못하는 정도를 보여 준다. 이는 실제 예측 baseline보다 더 많은 정보를 받는 진단용 비교로 명시한다.

재현 코드(Python/NumPy, 본 조사에서 실행; 단면적 1 m² 기준 질량 kg/m²):

~~~python
import numpy as np
L, D, k, dt, tf = .02, 1e-9, 1e-6, 1., 3600.
cases = [('one',100,1000,-25000),
         ('two',100,1000,-100000),
         ('swap',80,3000,-100000)]
for N in (20,40,80):
    dx=L/N
    x=(np.arange(N)+.5)*dx
    for name,a,b,c in cases:
        def exact(t):
            return a+b*x+c*(x*x+dx*dx/12)+2*D*c*t
        ja=D*b
        jb=-D*(b+2*c*L)
        u=exact(0)
        m0=u.mean()*L
        E=0.
        for n in range(int(tf/dt)):
            t=n*dt
            wA=a+2*D*c*t-ja/k
            wB=a+b*L+c*L*L+2*D*c*t-jb/k
            g=np.empty(N+1)
            g[0]=-(u[0]-wA)/(1/k+dx/(2*D))
            g[-1]=0 if name=='one' else (u[-1]-wB)/(1/k+dx/(2*D))
            g[1:-1]=-D*np.diff(u)/dx
            u-=dt*np.diff(g)/dx
            E+=dt*(g[-1]-g[0])
        ref=exact(tf)
        base=np.full(N,ref.mean())
        rmse=lambda v:np.sqrt(np.mean((v-ref)**2))
        print(N,name,rmse(u),rmse(base),
              abs(u.mean()*L-m0+E),
              ref[-1]-ref[0],u[-1]-u[0])
~~~

결과(직접 실행 출력 반올림):

| N | 사례 | FVM RMSE kg/m³ | B0 oracle RMSE kg/m³ | 절대 폐합잔차 kg/m² |
|---:|---|---:|---:|---:|
| 20 | one | 0.00139044 | 2.976764 | 3.30e−14 |
| 20 | two | 0.00786552 | 6.482901 | 5.90e−15 |
| 20 | swap | 0.00786552 | 6.482901 | 5.90e−15 |
| 40 | one | 0.00035528 | 2.980259 | 4.33e−14 |
| 40 | two | 0.00200976 | 6.494122 | 3.08e−15 |
| 40 | swap | 0.00200976 | 6.494122 | 3.30e−15 |
| 80 | one | 0.00008929 | 2.981133 | 4.87e−14 |
| 80 | two | 0.00050510 | 6.496928 | 8.45e−15 |
| 80 | swap | 0.00050510 | 6.496928 | 8.45e−15 |

N=40일 때 셀 평균 양끝 차이 two −19.5, swap +19.5 kg/m³, 예측도 같은 값(반올림)이다. N=80까지 공간 격자 감소 시 RMSE가 대략 4배씩 감소했다. 이 제조해는 시간에 선형인 특별한 해이므로 일반 시간 수렴 증명은 아니다. 별도로 급변 시간표, 비선형 D, 열 연성, 수분/에너지 상태 저장·복원 및 Δt 수렴 시험을 수행해야 한다. 이 결과의 출처는 본 절 재현 코드와 해석적 계산이다(외부 URL 없음). 외부 기준의 역할은 https://doi.org/10.1177/1097196304042436 및 https://github.com/ghorwin/OpenHAM 에 따른 독립 수치검증 개념이다.

### 7.4 A1 실제 데이터 평가를 재현하는 입수/변환 및 스코어러 계약(미실행)

1. 레코드에서 두 XLSX를 다운로드, 등록 MD5 대조. Rights 및 버전 기록. 수동 다운로드와 파일 해시 확인을 먼저 완료하기 전 CI에서 원시 데이터 재배포하지 않는다.
2. pandas/openpyxl 등으로 워크북 시트와 열의 이름·단위·시간 원점·결측 기호를 기록한다. 원본과 변환 테이블을 분리한다. 이 보고서에서는 실제 시트 이름을 확인하지 못했으므로 아래 열은 정규화 계약이지 원본 열명 아님.
3. material_test.csv: batch_id, test_id, material_id, property, moisture_basis, T_K, phi, w_kgm3, value, unit, standard_uncertainty, raw_ref. boundary.csv: case_id, t_s, face_id, T_K, phi, beta_kgm2sPa, h_Wm2K, source_flag. observations.csv: case_id, t_s, kind, sensor_id, layer_id, x_start_m, x_end_m, value, unit, quality_flag. 예측 테이블은 동일 키와 관측 연산자를 적용한다.
4. WA1/2 첫 시기 및 물성 적합 결과만으로 매개변수를 확정한다. WA3/4나 반전 후 측정 응답을 사용한 보정은 금지. 실제 경계 기록은 hindcast 입력으로 사용 가능. 스케줄만 쓰는 예측 성능과 따로 보고.
5. B0, B1, M1, O1/O2 등 각 모델의 층 질량·RH·T를 같은 키로 비교. 어떤 모델이 관측량을 낼 수 없으면 not applicable(결측을 0점 오차로 치환하지 않음). 데이터셋에 없는 면별 독립 수증기 유속은 생성하지 않는다.
6. 출력 스키마 예: case_id, model_id, param_hash, solver_hash, observed_kind, n_valid, n_missing, n_clipped, RMSE_unit, MAE_unit, max_error, bias, R_num, R_prof, R_air, verdict. 원시 수분량이 없는 A1의 프로파일 지표는 층 평균 w 또는 센서 RH임을 구분.
7. 점수 계산 예시:

~~~python
import numpy as np
import pandas as pd
# 정규화 후의 계약 예시이며 공개 XLSX의 실제 파일명/열명이 아님
keys=['case_id','t_s','kind','sensor_id','unit']
obs=pd.read_csv('observations_normalized.csv')
pred=pd.read_csv('predictions_normalized.csv')
assert not obs.duplicated(keys).any()
assert not pred.duplicated(keys+['model_id']).any()
for model_id,p in pred.groupby('model_id'):
    z=obs.merge(p,on=keys,how='left',validate='one_to_one',
                suffixes=('_obs','_pred'))
    for key,g in z.groupby(['case_id','kind','unit']):
        ok=g['quality_flag_obs'].eq('valid') & g['value_obs'].notna()
        bad_pred=ok & g['value_pred'].isna()
        if bad_pred.any():
            print(model_id,key,'prediction missing',int(bad_pred.sum()))
            continue
        e=(g.loc[ok,'value_pred']-g.loc[ok,'value_obs']).to_numpy()
        print(model_id,key,'n_valid',len(e),'n_excluded',int((~ok).sum()),
              'rmse',np.sqrt(np.mean(e**2)) if len(e) else None,
              'bias',np.mean(e) if len(e) else None)
~~~

이 코드는 quality_flag_obs 및 접미사 열이 생성되도록 두 정규화 테이블에 quality_flag가 있다는 계약을 가정한다. 독립 질량 장부 계산은 앞 절 식과 함께 실제 동기 관측을 확보한 경우에만 실행한다. A1의 실제 RMSE, M0 대비 개선률 및 독립 폐합 수치: **not found / 미실행**. 외부 데이터의 결과를 임의 계산했다고 기록하지 않는다. 근거: https://zenodo.org/records/10998834 ; https://doi.org/10.1007/s12273-024-1176-8 .

### 7.5 기각 및 보류 조건

| 항목 | 기각 또는 보류 규칙(제안) |
|---|---|
| 수치 폐합 | 고정 입력 해석 제조해의 절대 잔차가 사전 정한 수치 예산을 초과하면 코드 기각. 위 합성 예에서는 개발용으로 10⁻⁹ kg/m²를 잠글 수 있으나 문헌 허용치 아님 |
| 면 바인딩 | 동일 재료·대칭 초기/경계에서 기대 대칭이 깨지거나, 거울변환의 방향이 틀리면 구현 기각 |
| 시간·격자 | 독립 Δx 및 Δt 수렴, 반전 후 계면/최악 위치 오차가 사전 예산을 넘으면 수치 판정 실패 |
| 계수 전이 | 독립 물성을 잠근 뒤 H1 또는 WA 홀드아웃에서 실패하고 홀드아웃 재적합으로만 해결되면 전이 주장 기각 |
| 실험 폐합 | 독립 측정끼리의 수지가 계측 불확실성을 넘으면 모델 기각 전에 데이터 품질을 보류하고 누설/원점/응축/교정 점검 |
| 실제 프로파일 | 평균 질량과 T가 맞더라도 실제 w의 RMSE·방향·최대값이 허용치 밖이면 제품 종료 결정에 사용 금지 |
| 비교 개선 | B0/B1보다 사전에 정한 의미 있는 개선이 없거나 오차 예산을 넘으면 복잡 모델 채택 보류; 단순 평균이 더 좋더라도 프로파일 용도로 적합하다는 뜻은 아님 |
| 안전·품질 | 제품별 X_max/T_max 허용치 및 불확실성 없이 설정값 추천의 생산 승인 금지 |

실험값 보편 허용오차, 독립 반복 수, 균질 제조재료의 범용 β/D 계수: not found. 모델별 불확실성은 입력, 측정, 수치 오차를 따로 기록하고 독립을 가정할 때만 제곱합으로 결합한다. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer . RH 센서의 제조사 정확도는 합격 기준이 아니라 불확실성 입력 후보로 본다.

## 8. 공통 물리 엔진에 추가할 근거 자산 계약

프로젝트 제공 설명상 CAD/STEP→영역·면 역할→물리 모델 조합→설정 후보→상태 저장/복구는 존재한다. 비대칭 건조의 물리 검증은 아직 미승인이다. 다음 설계는 공개 자산을 장기간 회귀 시험에 활용하기 위한 선택이다.

| 레코드 | 최소 필드 |
|---|---|
| evidence_asset | DOI, source_url, version, date_retrieved, data_license, code_license, raw_hash, file_size, measurement_kind, provenance, verified_access |
| specimen/run | batch_id, geometry, side_seal, face_A/B coordinates, thickness, orientation, initial_profile, boundary_schedule, actual_boundary_log, time_origin |
| material | property_id, measurement_method, unit, basis, independent_calibration_id, valid_T/RH/w, uncertainty, interpolation, extrapolation_policy |
| observation | sensor_id, measurement_operator, depth_range, integration_time, raw/processed, correction_flag, detection_limit, dry_reference, uncertainty |
| comparison | model_id, source_commit, solver_version, calibration_case_ids, heldout_case_ids, parameter_hash, metric_definition, tolerance_version, evidence_grade |
| snapshot | time, cells, material internal state, FMU states, boundary index, per-face mass/heat accumulators, parameter_hash |

데이터 등록 시 raw와 derived를 분리하며 라이선스 미확인 파일은 URL·메타데이터만 등록하고 재배포하지 않는다. 같은 DOI의 논문과 데이터는 권리를 별도로 기록한다. 서로 다른 관측량을 강제로 하나의 성능 점수로 통합하지 않는다. FMI 3.0.2의 상태 저장·복원 지원 capability를 확인하고 실제 양면 누적 플럭스 장부까지 스냅샷에 포함한다. https://fmi-standard.org/docs/3.0.2/ . 공개 자료에서 748 h 경계 반전 전후 재현은 시간표 상태 및 면 역할 바인딩의 유용한 검증 입력이다: https://doi.org/10.1007/s12273-024-1176-8 .

증거 등급(본 연구 선택): S0 문헌/메타데이터, S1 코드 수치 검증, S2 부분 실측 일치, S3 동일 재료 독립 실제 프로파일 및 질량/열 검증, S4 제품 규격 판정 승인. 현재 외부 자료 조사로 S0 자산을 추가하고 자체 제조해에서 S1 예시를 실행했다. A1·A3·P1 실제 파일/엔진 실행을 하지 않았으므로 S2 이상 채택을 선언하지 않는다.

확립: 보존법칙과 동일 관측량의 비교, 각 면의 기후와 전달계수를 독립 처리하는 실험 및 오픈 코드 존재. 일반 관행: 수치 코드 교차 비교, 물성 함수를 개별 계측 후 구현, 단순 모델을 기준선으로 사용. 조건부: 건축 HAM의 물성을 제조제품 건조에 옮기기, 실제 변형으로 수분 구배를 간접 식별하기, T₂/광학을 질량으로 환산하기. 미입증: 공개 실험 전체가 우리 엔진의 직접 물리 정확도 또는 제품 생산 승인까지 보장한다는 주장. 출처: https://doi.org/10.1007/s12273-024-1176-8 ; https://doi.org/10.1016/j.buildenv.2025.112867 ; https://doi.org/10.1016/j.conbuildmat.2025.140385 ; https://doi.org/10.57745/U495CX ; https://doi.org/10.1017/jfm.2025.10432 .

## 9. 이 시각에서 우리 사례가 바뀌는 점 → 근거

| 권고 | 지원 출처 URL |
|---|---|
| 가장 먼저 2.4 MB HB-CB XLSX 2개를 권리 확인 후 받아 물성/경계/층 질량·RH를 독립 검증 계약으로 연결 | https://doi.org/10.5281/zenodo.10998834 ; https://doi.org/10.1007/s12273-024-1176-8 |
| 면별 β를 합치지 않고, 748 h 경계 반전과 WA3/4를 잠근 비교 사례로 사용 | https://doi.org/10.1007/s12273-024-1176-8 |
| 국제 38그룹 라운드로빈을 참조하되 A1과 같은 실험 데이터의 중복 채택 금지 | https://doi.org/10.1016/j.buildenv.2025.112867 |
| hamopy/OpenHAM을 1D 독립 수치 비교기, hamFoam을 후속 후보로 두고 라이선스·버전 고정 | https://github.com/srouchier/hamopy ; https://github.com/ghorwin/OpenHAM ; https://github.com/OpenFOAM-BuildingPhysics/hamFoam |
| 편면 실제 깊이 프로파일은 중성자/NMR 자료, 양단 실제 프로파일은 염 영향 명시; 하나의 동일재료 데이터셋으로 합치지 않음 | https://doi.org/10.3390/jimaging6110118 ; https://doi.org/10.1016/0009-2509(94)00494-C ; https://publica-rest.fraunhofer.de/server/api/core/bitstreams/16056a85-509f-4189-9bf7-f054da95ba75/content |
| CC BY 콘크리트 파일은 양면 질량 및 위/아래/양면 변형의 별도 보조 검증으로 등록 | https://doi.org/10.5281/zenodo.13843475 ; https://doi.org/10.1016/j.conbuildmat.2025.140385 |
| 건조곡선·T₂·Na-MRI·수치 포화도 등 관측 종류를 구별하고 교정 없는 w 환산 금지 | https://doi.org/10.17632/v8pndgcjxd.1 ; https://doi.org/10.57745/U495CX ; https://doi.org/10.18419/DARUS-6478 ; https://doi.org/10.5281/zenodo.15776311 |
| 물리 승인 전 자체 동일재료 편면/양면/비대칭 홀드아웃, 동기화 독립 저울·공기 유속·전두께 수분·온도 및 사전 오차계약 확보 | https://doi.org/10.3390/jimaging6110118 ; https://doi.org/10.1007/s12273-024-1176-8 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; 완전 공개 직접 자료: not found |
