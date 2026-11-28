---
id: M102-webgpt-data
question_id: M102
domain: manufacturing-processes
source: webgpt-data
title: 최종 조립의 체결 작업량과 재작업
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — AUTO_FINAL_ASSEMBLY 행의 공정 모델·실측 연결 한계
---
# M102 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 최종 조립 불완전 체결의 재작업 시간 모델 — 공개 원자료, 벤치마크 및 재현성 패키지

조사일: 2026-11-29. 대상: 배터리, 금속 가공품, 코팅품, 기계·전기 조립품의 나사/볼트/너트 최종 체결. Deep Research 미사용. 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M102/webgpt.md (열람한 blob SHA: 32bfe043c417a80a540e148aa7a508b72320cf2b)를 GitHub 플러그인으로 먼저 읽었다. 기존 문헌의 일반론을 반복하지 않고 새 자료인 항공기용 칼라 너트, 금속 체결 토크–축력 DOE, 배터리 분해, 조립 시험판, 공개 실행 코드에 우선순위를 두었다. 기존에 소개된 PyScrew/AURSAD/중국 산업 데이터는 버전·취득·결함·권리 확인에 필요한 만큼만 재검토했다.

## 0. 결론: 데이터가 검증하는 범위를 네 층으로 나누어야 한다

**권고: 조인트별 최초 결과(정상 체결·미체결·걸림·기타·미확인)와 반복 작업의 시간 보상을 갖는 유한 상태/준마르코프 모형을 유지하되, 공개 데이터로 확인된 계수와 확인되지 않은 계수를 분리한다.** 특히 다음 두 자료는 기존 일반 조사보다 직접적인 신규 근거다.

- Lahr et al. (2023), Data in Brief: 항공기용 칼라 너트 체결 479회, 개별 힘/토크 시계열에 개별 시도 완료시간 및 작업 후 사람의 기하학적 검사 판정을 연결한다. https://doi.org/10.1016/j.dib.2023.109674 ; https://data.mendeley.com/datasets/26674p3hvg/1
- Ferreira et al. (2024), Data in Brief: 금속 M10 체결 48회, 회전각 대비 토크와 축력을 같은 실험 번호로 연결한다. 마찰, 회전속도, KTL 코팅, 지지면 경도 조건을 제공한다. https://doi.org/10.1016/j.dib.2023.110022 ; https://data.mendeley.com/datasets/jffwrb4pcd/4

이 둘을 같은 제품의 데이터처럼 연결해서는 안 된다. 첫 번째는 개별 시도 경과시간과 기하학적 완료, 두 번째는 물리량 관계의 검증이다. Al Assadi et al.의 배터리 분해 연구는 해체 분기의 가능성 검증용으로 별도 활용한다. https://doi.org/10.1016/j.jmsy.2022.07.013

| 검증 층 | 사용할 수 있는 공개 근거 | 판정 |
|---|---|---|
| L0: 단위, 시계, 상태 전이, 자원·시간 보존 | SimPy, 공개 스키마, 합성 시험 | 코드 검증 가능; 실측 정확도 아님 |
| L1: 조인트 체결 파형과 시도 결과·시간 | Lahr 항공기 칼라, PyScrew, AURSAD | 실험 단위의 부분 검증 가능 |
| L2: 독립 축력/기하 판정, 해체 가능성 | Ferreira 토크–축력, Lahr 수동 판정, Al Assadi 풀기 자료 | 서로 다른 품질 대리변수에 대한 검증 가능 |
| L3: 제품 전체 최초 합격률, 수리·재검사·출구 시간, 교정 불확도 및 유틸리티 | 동일 제품에서 모든 변수가 연결된 공개 원자료 | not found; 자체 계측 필수 |

근거 URL: https://simpy.readthedocs.io/en/stable/index.html ; https://github.com/OPCFoundation/UA-Nodeset ; https://doi.org/10.1016/j.dib.2023.109674 ; https://doi.org/10.1016/j.dib.2023.110022 ; https://doi.org/10.1016/j.jmsy.2022.07.013 ; https://zenodo.org/records/16031381 ; https://zenodo.org/records/4559556

### 0.1 검색·증거 취급

영문 검색어: screw fastening torque trace dataset, threaded fastener assembly data, clamping force torque DOE, aeronautical collars, unfastening screw drive data, assembly task board benchmark, rework event log, assembly competition source code, instrument uncertainty, industrial rehit dataset. 논문·저자 저장소·데이터 발행처·NIST·센서 공급사 원문을 우선했다. Mendeley의 데이터 설명 및 권리, 논문 표/그림 설명, GitHub README 및 LICENSE 표시, Zenodo 파일 목록을 대조했다. 일부 PMC/ScienceDirect 직접 열기는 CAPTCHA/403, Zenodo 일부는 429 또는 캐시 실패였다. 대학 저장소의 두 Data in Brief PDF는 텍스트를 확인했으나 페이지 스크린샷 요청이 캐시 오류로 실패했다. 바이너리 CSV/ZIP/HDF5를 다운로드하여 직접 실행·재적합하지 않았다. 따라서 공개 자료의 존재와 문서상 스키마를 확인한 것과 실제 원시 레코드·해시·수치 검증을 구분한다. raw file 크기/교정 성적서/행 ID가 확인되지 않은 경우 not found로 명시한다. not found는 이 검색 범위의 미발견이며 세상에 존재하지 않는다는 증명은 아니다.

가정: 체결 대상 제품의 필수 조인트 BOM이 있고, 시간 단위는 초이며 시뮬레이션의 틱 길이 Δt는 설정 가능하다. 안전 중요 체결품의 현장 품질 승인·출하 규정은 별도다. 아래 추천 스키마, 테스트 분할, 계수식은 개발 제안이며 출처의 지정 공식을 사칭하지 않는다.

## 1. (a) 공정 경계와 공개 자료에서 관측 가능한 값

기존 일반 조사와 정합되는 경계는 제품의 체결 스테이션 인수 → 최초 체결/검사 → 필요한 수리·재검사 → 합격 출구 또는 격리/폐기다. 단, 공개 데이터에서는 대개 스테이션 경계가 아니라 단일 체결 시도 경계만 관측된다. Lahr의 경우 individual_time은 하나의 실험 시도 시간이고, PyScrew의 total time은 공구 운전 시간으로 문서화되어 있다. 그 어느 쪽도 양산 제품 출구·수리 종료시간으로 해석하지 않는다. https://data.mendeley.com/datasets/26674p3hvg/1 ; https://github.com/nikolaiwest/pyscrew/blob/main/docs/scenarios/s05_upper-workpiece.md

| 관측 항목 | 단위·키·정의(권고) | 실재 공개 필드/출처 |
|---|---|---|
| 필수 조인트 수 n_i | BOM에서 제품 i의 서로 다른 필수 위치 수 [개/제품]; 시도 횟수가 아님 | PyScrew workpiece_id, workpiece_location은 위치 구별의 예. 제품 BOM 전체 not found. https://github.com/nikolaiwest/pyscrew/blob/main/docs/scenarios/s03_assembly-conditions-1.md |
| 개별 시도 | (unit_id,joint_id,attempt_id), result_id, 프로그램, 공구, 시작/종료 | Lahr idx, experiment_id, individual_time, label. https://data.mendeley.com/datasets/26674p3hvg/1 |
| 파형 | t [s], 토크 T [N·m], 각도 θ [rad 또는 °], 힘 F [N], 좌표계/센서 종류 | Lahr data/*.csv는 손목 힘·모멘트, Ferreira 각도 대비 체결 토크/축력. https://doi.org/10.1016/j.dib.2023.109674 ; https://doi.org/10.1016/j.dib.2023.110022 |
| 완료 및 판정 | 별도 first inspection, physical judgement, tool judgement, final release | Lahr 작업 후 수동 기하 검사; PyScrew workpiece_result 공구 OK/NOK. https://doi.org/10.1016/j.dib.2023.109674 ; https://github.com/nikolaiwest/pyscrew/blob/main/docs/scenarios/s04_assembly-conditions-2.md |
| 재작업 | rework_id, cause, action, link to failed attempt, queue/start/end/recheck_end, resource_id, disposition | 재작업 전후 한 제품의 연결기록 not found. 분해 가능성 데이터만 별도 존재: https://github.com/AAAipa/dataset_unfastening |
| 유틸리티 | 전력 [W], 전기 에너지 [J], 공압 유량 [m³/s, 기준 상태 명시], 압력 [Pa] | Lahr 공압 그리퍼 사용은 명시되지만 공기·전기 사용량 paired raw not found. https://doi.org/10.1016/j.dib.2023.109674 |

권고 시간·분모 정의(수학적 정의):

$$
n_i=|J_i|,\quad
\tau_{ija}=t_{ija}^{end}-t_{ija}^{start}\ [\mathrm{s/attempt}],\quad
C_i=t_i^{exit}-t_i^{arrival}\ [\mathrm{s/unit}].
$$

$$
R_i=\sum_{e\in\mathcal R_i}d_e,\quad
Q_i=\sum_{e\in\mathcal W_i}d_e,\quad
\bar R_{all}=\frac{\sum_iR_i}{N},\quad
\bar R_{rw}=\frac{\sum_{i:B_i=1}R_i}{\sum_i B_i}.
$$

J_i: 필수 위치 집합; a: 시도 번호; R_i: 수리 자원 능동시간 [s/unit], Q_i: 수리 관련 대기 [s/unit], B_i: 수리 진입 여부, d_e: 이벤트 길이 [s]. N은 최초 평가가 끝난 코호트 제품수(미결 처분과 타임아웃은 별도 표시). 병렬 작업에서는 자원 초의 합과 제품 경과시간(구간 합집합)을 각각 구한다. 이미 완료된 실패 최초 시도는 최초 작업시간이고 수리시간에 중복 합산하지 않는다. 분모가 0이면 NA. 재작업 완료품만 골라 모집단 평균을 추정하지 않는다. 공정 정보 표현의 근거: https://reference.opcfoundation.org/specs/OPC-40450-1/11.1 ; https://reference.opcfoundation.org/specs/OPC-40001-101/10 ; https://github.com/OPCFoundation/UA-Nodeset

## 2. 신규 핵심 데이터 D1 — 항공기용 칼라 체결 (힘·토크 + 개별 시도 시간 + 독립 기하 검사)

**문헌:** Gustavo José Giardini Lahr, Thiago Henrique Segreto Silva, Guilherme Ribeiro Moreira, Thiago Boaventura, Glauco Augusto de Paula Caurin, Arash Ajoudani (2023), “Kinematic and dynamic data from a robotic assembly of aeronautical threaded fasteners”, Data in Brief 51, 109674. https://doi.org/10.1016/j.dib.2023.109674 ; 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10630597/

**취득:** Mendeley Data v1, DOI 10.17632/26674p3hvg.1, 2023-08-31. https://data.mendeley.com/datasets/26674p3hvg/1 에서 Download All. 데이터 CC BY 4.0(출처 표시·변경 명시); https://creativecommons.org/licenses/by/4.0/ . 실제 다운로드 용량 및 SHA-256 not found. 원시 CSV 파일은 문헌의 Table 1, Table 2 설명 및 데이터 발행처 메타데이터로 확인했다.

| 항목 | 확인된 조건 |
|---|---|
| 규모 | 479회의 칼라 체결 실험; 306 mounted, 61 jammed, 112 not mounted |
| 구성 | 시계열당 문헌 보고 2,560 시점, 시간 및 18개 채널, 12 ms 표본 간격 |
| 공구/환경 | Kuka KR16, SMC MHS3-50D 공압 그리퍼, 손목 ATI Delta SI-660-60 힘·토크 센서, 실험실 |
| 정렬/운전 | 의도적으로 수평 정렬 오차를 표준편차 0.7 mm, 회전 오차를 표준편차 0.3°의 정규 분포에서 가함. 목표 z방향 힘 -30 N, 정렬 약 20 s, 역회전 300°, 체결 방향 600°, 개별 실험 최대 약 31 s |
| 정답 | 작업 후 사람이 최종 너트 상태를 확인하여 기록. mounted는 기하학적 조건 충족이지 축력 합격 보증 아님 |

출처: Lahr et al. (2023), §2 및 §3, Fig. 1–4, Table 1–2, https://doi.org/10.1016/j.dib.2023.109674 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10630597/

### 2.1 원시 표·그림 위치와 연결 방법

- meta.csv: idx(볼트 인덱스), individual_time(시도 시간), label(결과), experiment_id(대응 CSV 이름). data/의 개별 파일을 experiment_id로 연결한다. Table 2가 정확한 필드 의미를 제공한다.
- data/: time [s], x/y/z [mm], 자세 Euler 각(단위 및 순서를 확인), fx/fy/fz [N], mx/my/mz [N·m], 선속도 [mm/s], 각속도 [°/s]. Table 1이 단위, Fig. 2가 첫 접촉으로 동기화한 클래스별 평균과 표준편차, Fig. 3–4가 작업 단계와 데이터 흐름을 보여준다.
- 논문상 파일명은 배치와 볼트 위치를 포함하며 칼라는 배치 9999로 묶인다. 볼트 인덱스는 재사용될 수 있고 너트 개별 ID는 추적되지 않는다. 반복 파일을 승인된 재작업 이력으로 간주하지 않는다.

원문: https://data.mendeley.com/datasets/26674p3hvg/1 ; https://doi.org/10.1016/j.dib.2023.109674

### 2.2 실제로 계산할 수 있는 계수

실험 모집단의 클래스 경험 확률(논문 집계로부터 계산, 실제 양산률 아님):

$$
\hat p_{\mathrm{mounted}}=306/479\approx0.6388,\quad
\hat p_{\mathrm{jammed}}=61/479\approx0.1273,\quad
\hat p_{\mathrm{not}}=112/479\approx0.2338.
$$

첫 시도 실패의 분기 구성은 jammed 61/(61+112) ≈ 35.26%, not mounted 112/(61+112) ≈ 64.74%다. 분모는 173개 실패 실험이며 제품 재작업 진입 비율이 아니다. 입력 정렬 오차가 의도적으로 가해졌으므로 이 비율을 정상 양산의 최초 합격률이나 재시도 확률로 전용하지 않는다. 원자료에서 구할 수 있는 조건부 시도 시간:

$$
\hat \mu_c=\frac{1}{N_c}\sum_{k:y_k=c}t_k^{individual},\qquad
\hat s_c^2=\frac{\sum_{k:y_k=c}(t_k^{individual}-\hat\mu_c)^2}{N_c-1}.
$$

c: 결과 클래스, N_c: 해당 클래스의 시도 수, 평균 [s/attempt], 분산 [s²/attempt]. 원시 행을 집계하지 않았으므로 세 클래스의 실측 평균·분산·분위수는 not found. 공개 개별 시도 시간으로 첫 작업 시간의 분포를 검증할 수는 있으나 실패 후 재작업 지속시간으로 쓰면 안 된다. 출처: https://doi.org/10.1016/j.dib.2023.109674 ; https://data.mendeley.com/datasets/26674p3hvg/1

### 2.3 기기 불확도, 물리량과 알려진 한계

센서 모델의 공급사 사양: Delta SI-660-60은 X/Y 힘 범위 660 N, Z 힘 범위 1,980 N, 각 축 모멘트 범위 60 N·m, 대표 분해능은 X/Y 힘 0.125 N, Z 힘 0.25 N, 모멘트 약 0.0075 N·m. https://www.ati-ia.com/products/ft/ft_models.aspx?id=Delta+IP65 ; https://novanta.com/robotics-automation/product/delta-force-torque-sensor/

이는 제품군 사양이며 실제 실험 센서의 교정 성적서, 측정 정확도, 축간 간섭, 시간 동기 오차와 확대불확도 U_T [N·m] 및 U_t [s]는 not found. 공급사는 정확도 정보를 별도 문의하도록 안내한다. 분해능을 불확도로 대체하지 말 것. 손목 모멘트는 체결축 토크와 다르므로 좌표계와 센서 원점에서 조인트까지 벡터가 확보된 경우에만 다음 변환을 수행한다(강체의 힘·모멘트 이동식으로 유도).

$$
T_{\mathrm{axis}}=\hat{\mathbf a}\cdot(\mathbf M_s-\mathbf r_{s\to j}\times\mathbf F_s).
$$

각 항은 공통 좌표계, M_s [N·m], F_s [N], r [m], a: 체결축 단위벡터. 관성·외력·그리퍼 동역학의 보정 조건을 별도 기록한다. 실제 센서의 설치 기하와 교정된 축력 참값 not found. 이 자료에서는 손목 모멘트 특징량으로 판정·시간 예측을 평가하는 것이 안전하다.

문헌의 제한: 다른 방향의 배치나 작업대 강성 조건 없음, 클래스 불균형, 일부 다른 오류 유형은 수집되지 않음. https://doi.org/10.1016/j.dib.2023.109674 . 결론: (d)에서 **조인트 수준 파형, 개별 시도 종료/시간, 수동 판정**의 약한 요건을 가장 잘 충족하지만 제품 전체 스테이션 출구 및 실패 후 수리 완료까지의 이력은 not found.

## 3. 신규 핵심 데이터 D2 — 금속 체결 토크–축력 및 마찰/코팅 DOE

**문헌:** Jeferson Ferreira, Adalto Farias, Fabrizio Leonardi, Ed C. Bordinassi, Roberto Bortolussi, Sergio Delijaicov (2024; online 2023-12-29), “Dataset on critical angular clamping speeds of fasteners”, Data in Brief 52, 110022. https://doi.org/10.1016/j.dib.2023.110022 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10792756/

**취득:** Farias, Leonardi & Delijaicov (2023), Mendeley Data v4, DOI 10.17632/jffwrb4pcd.4, CC BY 4.0. https://data.mendeley.com/datasets/jffwrb4pcd/4 . Download All; 파일 총 바이트 not found. 이전 v3도 존재하지만 v4에 고정한다. https://data.mendeley.com/datasets/jffwrb4pcd/3

| 조건 | 공개 실험 범위 |
|---|---|
| DOE | 4개 이수준 요인, 3회 반복, 48회 |
| 볼트 | M10×1.50, 길이 65 mm, 강도 등급 10.9, zinc-flake 처리 |
| 마찰계수 µ | 명목 0.10/0.20; 저자 설명상 실제 가능 범위 각각 0.08–0.12 및 0.18–0.22 |
| 너트 및 지지면 | KTL 도장 유/무; 지지면 135/430 HV |
| 속도 | Table 1–2: 10/200 rad/min, Methods: 10/200 rpm으로 서로 다름. 원시 장비 설정 확인 전 변환·사용 보류 |
| 시험 방식 | 40 N·m 후 180° 추가 회전; Bosch 분석기, 센서 최대 160 N·m, 속도 최대 340 rpm(논문 기술) |

출처: 논문 Specifications Table, Table 1–2, Methods, Limitations. https://doi.org/10.1016/j.dib.2023.110022 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10792756/

### 3.1 원시 데이터 위치와 계산

저자가 기술한 네 폴더: 1-raw_data_torque(각도 [°], 토크 [N·m]), 2-raw_data_force(각도 [°], 힘 [kN]), 3-raw_data_plots(그래프), 4-DOE_tables(조건과 결과). 원시 CSV를 시험번호로 연결하고 각도 격자가 다르면 명시적으로 보간하며, 전체 구간의 각도와 힘을 동기화한다. Fig. 4/5는 시험 #2/#7의 파형 예시, Table 2는 전체 DOE 실험의 최종 결과를 제공한다. https://doi.org/10.1016/j.dib.2023.110022 ; https://data.mendeley.com/datasets/jffwrb4pcd/4

기존 보고서의 물리적 근사 T=KFd에서 토크 계수 K를 독립 축력 관측으로 계산할 수 있다. F [N], d=0.010 m, T [N·m], K 무차원. NASA Richard T. Barrett (1990), Fastener Design Manual, NASA RP-1228: https://ntrs.nasa.gov/citations/19900009424 . ISO 16047 시험 범위: https://www.iso.org/standard/27788.html

두 개의 **논문 표 공개값**을 단위 확인용으로만 재계산(보류 검증 결과 아님):

| Table 2 시험 | F [kN] | T [N·m] | K=T/(1000 F d) |
|---|---:|---:|---:|
| Run #1 | 49.1 | 83.6 | 약 0.1703 |
| Run #2 | 43.8 | 119.7 | 약 0.2733 |

출처: https://doi.org/10.1016/j.dib.2023.110022 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10792756/ . 위 두 수는 독립 토크–축력 측정의 사례에 대한 유도값이며 48개 전체의 최솟값/최댓값은 아니다. 전체 계수 분포·신뢰구간 not found(이번 조사에서 미계산). µ와 K는 다른 양이다. 표의 명목 µ를 측정 K로 바꾸지 않는다.

스틱슬립 지표는 저자 식 (1)에서 f_ss=A/f로 정의된다. A는 마찰 토크 변동 진폭, f는 채터링의 빈도(시간 기준 Hz라면 f_ss 단위 N·m·s; 각도 기반 분석이라면 단위가 달라지므로 원시 데이터 정의 확인). A=0인 분기는 별도로 처리한다. 저자별 임계값·기준을 일반적 공구 불합격 확률로 사용하지 않는다. 출처: https://doi.org/10.1016/j.dib.2023.110022

### 3.2 알려진 결함 및 불확도

저자가 직접 밝힌 제한: 마찰계수는 개별 시험 전에 독립 측정하지 않고 표면 처리의 명목값으로 설정했다. zinc-flake 처리 편차와 KTL 두께 미측정이 토크·축력에 영향을 줄 수 있다. 장비는 브라질 교정 네트워크(RBC)에 따른 교정 및 주기 교정을 했다고 기술되나, 실제 개별 시험 U_T/U_F, 교정 성적서 수치 not found. 속도의 표/본문 단위 충돌은 추가로 본 조사에서 식별한 데이터 품질 문제다. https://doi.org/10.1016/j.dib.2023.110022 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10792756/

조건 외삽 금지: 다른 직경·강도 등급·윤활·코팅 두께, 플라스틱 자체 나사 성형, 항복 제어, 충격식 공구, 확인되지 않은 속도에서 같은 K를 사용하지 않는다. 48회 DOE는 회전속도/코팅 민감도 및 독립 물리량 검증에 유용하지만 실패 후 제품 수리시간, 실제 생산 실패율, 재체결 성공률 not found.

## 4. 신규 데이터 D3 — 배터리 분해에서 나사 풀기 성공·실패

Anwar Al Assadi, David Holtz, Frank Nägele, Christof Nitsche, Werner Kraus, Marco F. Huber (2022), “Machine learning based screw drive state detection for unfastening screw connections”, Journal of Manufacturing Systems 65, 19–32. https://doi.org/10.1016/j.jmsy.2022.07.013

취득: https://github.com/AAAipa/dataset_unfastening 의 Code → Download ZIP 또는 git clone. 데이터 CC BY 4.0, 저장소 LICENSE 및 README 확인. 논문은 1,000회 초과 수동/로봇 풀기 실험을 보고한다; 현재 저장소 정확한 전체 파일 수·바이트 not found. 논문 초록은 CNN의 정확도 0.98을 보고하지만 해당 연구의 판별 평가이지 양산 수리 성공률이 아니다. https://www.sciencedirect.com/science/article/pii/S0278612522001248

| 공개 폴더 | README의 재현 분할 / 용도 |
|---|---|
| dataset1 | 기준 80/20 |
| dataset2 | M4·M5 훈련 / M6·M8 시험 |
| dataset3 | Torx·외부 육각 훈련 / Phillips·내부 육각 시험 |
| dataset4, 5, 6 | 학습 데이터 희소성 변화; 20/80, 160/80 표본, 80/20 등의 비교 |
| dataset_7_robot | 로봇 자료 디렉터리; 세부 분할/규모 not found |

출처: https://github.com/AAAipa/dataset_unfastening . 하위 train/test 폴더의 loesbar(풀 수 있음)/nicht_loesbar(풀 수 없음)별 JSON, torque values는 tightening steps → graph 아래; 각도 간격 5.320°. 수동 Bosch Rexroth Nexo NXP, 로봇 Deprag 계열 장비. 저장소 README의 일부 예시 접근식은 tightening steps를 배열과 객체로 혼용하는 형태여서 실제 JSON 스키마를 검증하고 사용해야 한다. 설치/실행 검증은 미수행.

재사용 지점: 재작업 중 해체 가능/불가능 상태와 조인트 재사용 여부를 분리할 때, 나사 머리 손상 조건 및 풀기 분기의 스트레스 테스트로 사용한다. 데이터에서 해체 가능성의 분류를 검증해도 실제 수리 수행시간, 나사 교체 후 체결 성공, 양산 재작업자의 행동 및 공장 대기시간은 알 수 없다. 각도 표본에서 일정 속도를 가정해 시간을 역산하면 가감속과 중단이 누락된다. 실제 시간 기록이 없다면 수리 초/제품은 not found. 원 배터리의 수명·부식 환경과 신규 제품 조립 불량의 분포도 구분해야 한다. 출처: https://doi.org/10.1016/j.jmsy.2022.07.013 ; https://github.com/AAAipa/dataset_unfastening

## 5. 기존 직접 자료의 재사용 감사 — 라이선스·버전·알려진 결함

기존 webgpt.md의 개요를 다시 서술하는 대신 취득 및 검증 실패 요인만 기록한다.

| 데이터 | 취득/규모/권리 | 검증할 수 있는 것, 불가능한 것, 알려진 결함 |
|---|---|---|
| D4. West & Deuse (2025), PyScrew 데이터, arXiv preprint | v1.2.3, https://zenodo.org/records/16031381 , 총 296.4 MB, 6 ZIP. 시나리오 문서 CC BY 4.0. 코드 별도 https://github.com/nikolaiwest/pyscrew ; https://arxiv.org/abs/2505.11925 | 플라스틱 체결, 위치·시도 순서·공구 결과와 파형. s04 문서 보고 결측 2.80%, 833.33 Hz. 의도적 교대 정상/결함 채집이므로 공구 결과와 실험 조건 레이블을 분리. v1.2.0 및 후속 버전 수치/해시가 다름. 실제 수리 완료 not found. https://github.com/nikolaiwest/pyscrew/blob/main/docs/scenarios/s04_assembly-conditions-2.md ; https://zenodo.org/records/15123922 |
| D5. Leporowski, Tola, Hansen, Iosifidis (2021), AURSAD, arXiv technical report | https://zenodo.org/records/4559556 v1.1, HDF5 또는 pickle 각 6.4 GB; 전체 12.8 GB. 데이터 라이선스 정확한 명칭은 접근 가능한 Rights 부분에서 not found; 코드 MIT 확인 https://pypi.org/project/aursad/ | 2,045 체결 표본, 그중 누락 218, 나사산 손상 3; 별도 풀기/픽업 2,049. 공구/로봇 이상 탐지·미체결 스트레스 테스트. 양산 모수 아님. 풀기/픽업은 실제 재작업 시간 아님. 논문과 배포 표본수 차이 확인 필요. https://arxiv.org/abs/2102.01409 |
| D6. Pérez-Olguín, Fernández-Gaxiola, Méndez-González, Rodríguez-Picón (2024), M2/M3 Screw Torque-Angle Curve Dataset, Zenodo | https://zenodo.org/records/13878636 v1; 83개 나사, Datasets.zip 22.3 MB, 그림 두 ZIP 2.3/1.8 MB, 총 26.5 MB. 데이터 라이선스 명칭 not found | 파형 함수 적합/회귀 비교; 그림/적합 산출물 포함. 조인트별 완제품 결과·수리기간·교정불확도 not found. 파형 적합과 물리 품질을 혼동하지 않음 |
| D7. Yang Zhenye (2026), UCAS 석사 연구 | README D1–D8 합계 102,393 시도(표의 Total 합산), 실제 파형 https://zenodo.org/records/18007039 (직접 열기 실패); https://github.com/zhenyedl/Threaded-Fastener-Tightening-Anomaly-Dataset . CC BY-NC 4.0, 상업 사용 별도 문의 | 동일 스테이션/공구/프로그램별 서브셋이라는 저자 기술. 소량 전문가 다중 레이블, A6 rehit 레이블은 D1/D2/D3/D7에서 24/6/8/14개(합계 52 레이블). 미표기 행을 정상으로 간주하거나 A6를 승인 수리와 동일시 금지. 표본추출·검사불확도·수리 시작/종료 not found. 원시 크기 not found. https://github.com/zhenyedl/Threaded-Fastener-Tightening-Anomaly-Dataset/blob/main/README.md |

라이선스 실무: CC BY-NC는 상업적 사용을 제한한다. https://creativecommons.org/licenses/by-nc/4.0/ ; 데이터 이용권과 코드 이용권을 각각 기록하고, 게임 또는 공장용 상품에 데이터 재배포를 하려면 해당 이용조건을 별도 확인한다. 미확인 권리는 자동으로 허용하지 않는다.

### 5.1 PyScrew 패키지의 시간 정보 보존 문제

코드 저장소는 CC BY 4.0 표시, 데이터 로더, 중복·결측 처리, padding/truncation 및 테스트를 제공한다. 취득 pip install pyscrew 또는 저장소 clone. 소스 크기 not found. https://github.com/nikolaiwest/pyscrew ; https://github.com/nikolaiwest/pyscrew/tree/main/src/pyscrew

주의: README의 가공 예에는 결측 평균 처리와 길이 정규화가 있다. 정규화된 배열 길이 × 샘플 간격으로 시도 시간 또는 에너지를 계산하면 잘림/패딩에 따른 인공 시간이 생길 수 있다(자료 처리 방식으로부터 유도). 시뮬레이터 시간·에너지 검증은 원본 JSON의 total time 및 실제 time values를 보존한 별도 로더로 시행하고, 전처리된 분류 입력은 별도 보관한다. 시간 배열의 리셋(단계마다 원점 변경 여부)을 확인한다. s05의 JSON 문서는 MCE factor(교정 계수) 필드를 설명하나 그 계수가 확대불확도는 아니며 독립 교정 성적서 not found. https://github.com/nikolaiwest/pyscrew/blob/main/docs/scenarios/s05_upper-workpiece.md

버전 고정 예: s04 v1.2.3 ZIP 61.1 MB, 발행처 MD5 7f580205863743c2b083cbeebfa61117. v1.2.0 당시 기록의 s04 관측수 표기와 최신 README 관측수 표기가 다르고 일부 다른 시나리오 ZIP 해시도 변했다. 실제 취득본의 count, schema, SHA-256을 다시 기록한다. https://zenodo.org/records/16031381 ; https://zenodo.org/records/15123922 ; https://github.com/nikolaiwest/pyscrew/blob/main/docs/scenarios/s04_assembly-conditions-2.md

### 5.2 AURSAD 재현 코드의 평가 조건

PyPI aursad 0.2.4(2021-03-31), MIT, wheel 11.2 kB 또는 source 11.5 kB. https://pypi.org/project/aursad/ . get_dataset_generator 문서의 기본값에는 다운샘플링, sliding window, damaged_thread_samples=0 등이 포함된다. 나사산 손상 사례를 반드시 평가하려면 해당 옵션과 분모를 명시적으로 변경하고 희소 클래스 표본수(3)를 그대로 공개한다. 서로 인접한 창이 학습/검증 양쪽에 들어가지 않도록 전체 시도·부품 그룹으로 먼저 나눈다. 현재 환경에서 패키지 실행 및 실제 분할 검증 not found. HDF5와 pickle은 같은 배포 자료의 대체 형식으로 제공되므로 두 파일을 별개 관측 모집단으로 합치지 않는다. https://zenodo.org/records/4559556

## 6. 추가 물리/조립 경계 데이터 및 공개 시험판

다음은 직접 재작업 데이터가 아니라 결측된 검증 층을 메우거나 자체 데이터를 생산하기 위한 자료다. 서로 다른 자료를 제품 ID가 없는 상태에서 조인하지 않는다.

| 자원/문헌 | 취득·권리·규모 | 사용 가능 범위 및 알려진 한계 |
|---|---|---|
| D8. Guillermo Munoz (2023), T-Bolt preload and load, Mendeley Data v1 | https://data.mendeley.com/datasets/pvgrvxh243/1 ; CC BY 4.0; Fig.16 preload 기록 XLSX 75 MB 및 Fig.17 strain XLSX 8.35 MB. v2 존재, v1 고정 | 풍력 볼트의 편심·변형률 및 사전 하중 적용 조건 확인. 보고 평균 체결 토크 888.7 N·m; 3개 변형률 게이지가 120° 간격. 분해/재작업·완제품 완료 없음. 대형 T-bolt에서 M10 또는 플라스틱 계수 전용 불가; 원시 시트 행·교정 불확도 not found |
| B1. Kimble, Falco, Messina, Van Wyk, Sun, Shibata, Uemura, Yokokohji (2020), IEEE Robotics and Automation Letters 5(2) | 논문 https://doi.org/10.1109/LRA.2020.2965869 ; NIST https://www.nist.gov/el/intelligent-systems-division-73500/robotic-grasping-and-manipulation-assembly/assembly 의 ATB #1/#2/#5, benchmark template·replication instructions·CAD/STL 다운로드. 논문 3종 시험판, 현행 사이트는 추가 시험판 제공. CAD별 라이선스/전체 파일 크기 not found | 동일 과제 반복시험·조립/해체·정렬 난도·시간 측정 프로토콜. #5는 볼트/너트 정렬·나사 체결·장애물. CAD와 실험 계획으로 자체 paired data를 생성 가능. 이미 확보된 제품별 수리 duration 및 토크 원자료 not found |
| B2. Kimble, Albrecht, Zimmerman, Falco (2022), Frontiers in Robotics and AI | https://doi.org/10.3389/frobt.2022.999348 ; https://www.nist.gov/publications/performance-measures-benchmark-grasping-manipulation-and-assembly-deformable-objects . 4종 주요 시험판 및 대회 시험판. 원시 파일 크기·판별 CAD 권리 not found | 케이블/벨트 등 취급이 포함된 조립 시간과 사람 기준 비교 설계. 나사 전용 재작업 계수 아님. 대회 순위/점수는 실제 생산 FPY와 분리 |
| B3. IROS 2017/2019 등의 NIST RGMC 제조 과제 | https://www.nist.gov/video/robotic-grasping-and-manipulation-competition-task-1-task-board-assembly ; https://doi.org/10.1109/LRA.2020.2965869 . 규칙 및 데모 영상 공개, 종목별 원시 토크·재작업 이력 다운로드/라이선스 not found | 정해진 과제 성공 여부와 제한시간 내 처리 능력을 시험. 준비/프로그래밍 시간과 순수 공구 시간의 경계를 정하는 데 유용. 대회 성적을 실제 수리시간으로 사용 불가 |
| B4. Laura Duarte, Miguel Neves, Pedro Neto (2024), “Benchmarking human-robot collaborative assembly tasks”, Results in Engineering 22 | https://doi.org/10.1016/j.rineng.2024.102042 ; https://github.com/Robotics-and-AI/collaborative-tasks-benchmark . 저장소 CC BY-SA 4.0 표시(https://github.com/orgs/Robotics-and-AI/repositories). 7개 과제, 제작 안내에 M5×30 나사/너트 각 5개 및 PLA 520 g. 소스 바이트 not found | Wheel 등의 체결·삽입 과제와 협업 시간 연구. 실제 공구 토크–축력, 재작업 전후 제품 연결 로그 not found. CAD 파생물의 동일조건 공유 의무 검토 |

B1–B4를 활용한 추천 시험 절차(새로운 설계): 동일 판에서 정상 체결, 누락, 정렬 실패, 풀리지 않는 조인트 등 승인된 실험용 결함을 계획적으로 주입하고, 각 결함에 대해 작업자가 조치하고 재검사까지 종료하도록 한다. 안전·품질 기준을 실제 양산 출하 승인과 분리한 시험대에서 수행한다. 최초 시도와 재작업에 대한 별도 이벤트 타임스탬프를 취득한다. 부품 위치·자원·공구 ID로 연결한 뒤 후속 시험판은 처음 보는 방향/난도의 보류 케이스로 둔다. NIST는 반복 시험과 통계적 비교를 강조한다: https://www.nist.gov/el/intelligent-systems-division-73500/robotic-grasping-and-manipulation-assembly/assembly

## 7. 오픈소스 코드와 재현 패키지

| 도구 | 취득·라이선스·규모 | 적용 및 한계 |
|---|---|---|
| T1. Team O2AC, WRS2020 Assembly Challenge 로봇 솔루션 | https://github.com/o2ac/o2ac-ur/ ; MIT, ROS 패키지·Docker·실행 스크립트, README에서 Ubuntu 18.04 이상 및 빌드 절차. 전체 코드 크기 not found | 나사 체결, 위치 맞춤, 공구 취급, 두 로봇의 작업 및 충돌 회피를 상태 이벤트로 설계할 때 참고. README 자체가 완제품 조립 성공의 비결정성을 인정. 물리 정확도나 수리시간 회귀 데이터/교정치 not found. 공개 환경의 실제 재빌드 미수행 |
| T2. SimPy 4.1.2 | https://simpy.readthedocs.io/en/stable/index.html ; MIT; pip install simpy, 용량 not found | timeout, Resource 등으로 사건기반 참조 모형 구성 및 고정 틱 모형과 결과 비교. 물리 체결 모델은 내장되어 있지 않음. 자원 상호작용 없는 고정 시간 간격 모형에는 과도할 수 있다는 공식 안내 |
| T3. OPC UA NodeSets | https://github.com/OPCFoundation/UA-Nodeset ; https://reference.opcfoundation.org/specs/OPC-40450-1 , 1.01.0(2025-10-06), 공식 supplementary files 및 태그. 규격 문서와 스키마 권리는 각 라이선스 조건 확인(구체적 재배포 허용 범위 이번 조사 not found), 파일 크기 not found | .NodeSet2.xml, .NodeIds.csv 등으로 계측 필드·버전·자료형 확인. 실측 데이터 및 시간 계수 아님 |
| T4. PyScrew, AURSAD | §5 참조; https://github.com/nikolaiwest/pyscrew ; https://pypi.org/project/aursad/ | 공개 원시 파형 로딩과 보조 분류, 데이터 전처리 감사. 재작업 이벤트 모형 자체는 별도 구현 |

### 7.1 제조 이벤트 로그의 보조 증거

Nicolas Reimann de la Cruz (2026), AssemblyHAR, KIT 연구데이터, DOI 10.35097/46ntdksar70pfmmn. https://publikationen.bibliothek.kit.edu/1000197569 ; https://doi.org/10.35097/46ntdksar70pfmmn . KIT 색인에 따르면 16명, 26세션, 두 수동 조립 과정, 원시 가속도·활동 주석·BLE 연결로그·XES 사건로그·훈련/검증/시험 분할 제공, CC BY 4.0. RADAR4KIT 다운로드 링크는 색인에 표시되지만 이번 직접 접근은 실패. 바이트 및 상세 XES 행 not found. 가속도/활동 시간 자료는 작업자 활동 분할을 연구하는 보조 자료로만 사용하며 체결 토크·재작업 시간·독립 품질을 연결한 자료로 승격하지 않는다.

## 8. (b,c) 데이터를 사용하여 추정할 모형과 식

기존 보고서의 유한 재작업 루프를 데이터별 식별 가능성에 맞춰 최소화한다. 최초 시도 결과를 c∈{mounted, not_mounted, jammed, other, unknown}로 두고 입력 x는 체결 전 설정·부품 재료·위치·도구·이력이다. PyScrew는 별도의 공구 결과 D, Lahr는 기하학적 Y, Ferreira는 연속 축력 F, Al Assadi는 해체 가능성 L을 관측한다. 이들은 서로 다른 관측 계약이다. 근거: https://doi.org/10.1016/j.dib.2023.109674 ; https://doi.org/10.1016/j.dib.2023.110022 ; https://doi.org/10.1016/j.jmsy.2022.07.013 ; https://github.com/nikolaiwest/pyscrew/blob/main/docs/scenarios/s03_assembly-conditions-1.md

### 8.1 최초 성공 및 재작업 시간

$$
p_{ijc}=\Pr(C_{ij1}=c\mid x_{ij},H_{ij}),\qquad
\sum_c p_{ijc}=1.
$$

H_ij는 최초 작업 전에 알려진 이력, 확률은 무차원. 단순 모형에서 성공 여부가 조건부 독립이면

$$
P_{FP,i}=\prod_{j\in J_i}p_{ij,\mathrm{mounted}},\qquad
E[M_i]=\sum_{j\in J_i}(1-p_{ij,\mathrm{mounted}}).
$$

여기서는 모든 조인트를 검사해 성공 여부가 확정된 경우를 전제하고, unknown을 실제 실패와 등치하지 않는다. 첫 식은 독립 조건에서만, 두 번째 기대값의 합은 독립 여부와 무관. 실제 최초 합격률은 모든 필수 조인트가 최초 평가에 합격한 제품수/N. 의도적 오류 주입 데이터의 클래스 분포를 양산 확률로 쓰지 않는다.

수리 진입확률 g_c(x), 수리 시작 후 1회 능동시간 r_c(x) [s], 성공확률 s_c(x), 최대 수리 시도 m_c [회]를 분리한다. 실패 사유가 그대로이고 각 재시도의 확률/시간이 일정하며 성공 시 종료한다는 제한적 가정에서 수리 시도 횟수 N_c의 기대값은 다음과 같다(유한 기하급수의 수학적 유도).

$$
E[N_c\mid\mathrm{entry}]=\sum_{a=0}^{m_c-1}(1-s_c)^a
=\frac{1-(1-s_c)^{m_c}}{s_c}\quad(s_c>0).
$$

s_c=0이면 m_c회. 수리 완료 전 대기나 폐기·격리 및 해체 도중 상태 변경은 별도 분기한다. 공통 준비시간 h_i [s/unit]을 실제 수리 진입품에 한 번만 부과하는 순차 모델의 기대값:

$$
E[R_i]=h_i\Pr(B_i=1)+
\sum_{j\in J_i}\sum_{c\in\mathrm{fail}}
p_{ijc}g_c(x_{ij})r_c(x_{ij})E[N_c\mid\mathrm{entry}].
$$

수리시간이 시도 성공/실패나 이력에 의존하면 상태별 시간과 전이확률로 대체한다. 일반 유한/흡수 상태에서 transient 전이행렬 Q의 행합은 1 이하, 상태별 기대 능동시간 벡터 r [s], 스펙트럴 반지름 <1인 경우 기대 잔여시간 v=(I-Q)^{-1}r [s]. 수리 성공·격리·폐기를 흡수상태로 명시한다. 이는 수학적 보상식으로 실제 공장 계수 제공 문헌은 아니다. 공개 자료가 지원하는 것은 최초 결과, 개별 시도시간 또는 해체 가능성까지다. g_c, r_c, s_c, h_i의 승인 양산 계수 및 일반화 가능한 범위: not found. 기존 일반 보고서의 30/90 s 사례의 불일치도 해결되지 않았다. https://doi.org/10.3390/eng7100541

### 8.2 유틸리티와 물리량

원시 체결축 T와 θ가 함께 있으면 기계적 일 W=∫T dθ [J]. θ를 rad로 바꾸고 방향·단계와 좌표계를 맞춘다. 전력의 실측은 E_el=ΣP_el,k Δt_k [J], 공압 체적 V_air=ΣQ_air,k Δt_k [m³]으로 별도 합산. Lahr 손목 모멘트는 축토크가 아닐 수 있으며 Ferreira는 토크/힘 대 각도 원자료를 제공한다. https://doi.org/10.1016/j.dib.2023.109674 ; https://doi.org/10.1016/j.dib.2023.110022 . 전기/공압 실측부터 품질 및 재작업 시간으로 연결하는 독립 효율/전달 계수는 not found. 공기 체적은 기준 상태를 명시한다.

| 계수/입력 | 현시점 확인 범위 | 운영 경계 |
|---|---|---|
| p_c 최초 결과 분포 | Lahr 실험 306/479,61/479,112/479; §2 산출 | 동일 실험의 의도된 정렬 조건; 정상 양산 불량률 아님 |
| K=T/(Fd) | Ferreira 예시 두 행 0.1703/0.2733; 전체 범위 not found | M10×1.50 등 논문 조건, 코팅/마찰 및 단위 문제 §3 |
| µ 표면 마찰 | Ferreira 명목 0.10/0.20, 저자가 설명한 처리 편차 ±0.02 | 개별 시험 독립 계측 아님 |
| τ_first | Lahr 시험당 약 31 s 이하(전체 경계·고정 절차 확인 필요), PyScrew total time | 로봇/공구 시험 시간, 수리시간 아님 |
| s_c, g_c, r_c, h_i, m_c | 양산 실측 범위 not found | 공장 고유 수리 방법·작업자·자원·승인 정책 |
| U_T, U_F, U_t | Lahr 실제 성적서 not found; Ferreira 교정 수행 진술만 확인 | 센서 공급사 명목 분해능을 U로 사용 금지 |

출처: https://doi.org/10.1016/j.dib.2023.109674 ; https://doi.org/10.1016/j.dib.2023.110022 ; https://data.mendeley.com/datasets/26674p3hvg/1 ; https://github.com/nikolaiwest/pyscrew/blob/main/docs/scenarios/s05_upper-workpiece.md ; https://www.ati-ia.com/products/ft/ft_models.aspx?id=Delta+IP65

확립: 표준화된 시험/공개 측정 자료의 존재 및 위 조건부 수학식. 일반 실무/설계: 공구 판정, 조인트 ID, 수리 이벤트를 연결하고 자원시간으로 평가하는 방식. 논쟁·미확정: 토크 OK와 축력/실제 완제품 적합성의 동등성, 마찰 및 속도의 전용 가능성, 반복 시도 독립성. 공개 증거의 확실한 판정은 특정 실험 조건의 관측이며 공장 간 일반화는 별도의 검증 문제다. https://www.iso.org/standard/27788.html ; https://reference.opcfoundation.org/specs/OPC-40450-1/11.1 ; https://doi.org/10.1016/j.dib.2023.110022

## 9. (d) 요구된 짝지어진 공개 원자료의 충족 판정

| 요구사항 | Lahr | Ferreira | PyScrew | Al Assadi |
|---|---|---|---|---|
| 개별 조인트/실험 시도 ID | idx + experiment_id | DOE run # | workpiece_id + 위치 + run_id | JSON/폴더 |
| 토크 원자료 | 손목 모멘트 | 체결 토크 | 공구 토크 | 풀기 토크 |
| 독립 물리/기하 검사 | 작업 후 수동 기하 판정 | 축력 동시 측정 | 공구 판정(독립 참값 not found) | 해체 가능성 레이블 |
| 단일 시도 시간 | individual_time 및 time | 각도 기반 raw; 실제 시각 not found | total time, time values | 실제 시간 검증 not found |
| 제품 전체 station exit 및 수리 완료 | not found | not found | not found | not found |
| 기기 교정 불확도 수치 | not found | not found | not found | not found |
| 원시 위치 | meta.csv, data/, Tables 1–2, Figs.1–4 | 네 폴더, Tables 1–2, Figs.4–5 | labels.csv, json/, README | dataset1…6 및 dataset_7_robot |

출처(열별): https://data.mendeley.com/datasets/26674p3hvg/1 ; https://doi.org/10.1016/j.dib.2023.109674 ; https://data.mendeley.com/datasets/jffwrb4pcd/4 ; https://doi.org/10.1016/j.dib.2023.110022 ; https://zenodo.org/records/16031381 ; https://github.com/nikolaiwest/pyscrew/blob/main/docs/scenarios/s05_upper-workpiece.md ; https://github.com/AAAipa/dataset_unfastening

판정: 공개 데이터의 약한 paired 요건(개별 조인트 시도 파형 및 시도 완료/판정)은 충족 후보를 확보했다. 강한 paired 요건(양산 제품 완료 기록, 수리 시작/종료, 독립 물리 검사, 기기 불확도, 운영조건/유틸리티를 모두 포함하는 동일 제품 레코드)은 not found.

## 10. (e) 보류 검증 계약 — 실제 수행 전 고정할 입력·출력·오차·허용치

원리: R. G. Sargent (2013), “Verification and validation of simulation models”, Journal of Simulation 7, 12–24, https://doi.org/10.1057/jos.2012.20 ; JCGM 100:2008 https://doi.org/10.59161/JCGM100-2008E 및 JCGM 106:2012 https://doi.org/10.59161/JCGM106-2012 . 아래 분할 및 판정 규칙은 연구 제안이다. 논문 공개 집계/예시가 이미 노출되어 있으므로 완전한 블라인드 연구라고 부르지 않으며, 상세 결과를 가린 별도 실행자가 필요하다.

### 10.1 신규 V1: 칼라 너트의 첫 시도 완료 및 시간 예측

| 계약 항목 | 사전 고정안 |
|---|---|
| 자료 | Mendeley v1 https://data.mendeley.com/datasets/26674p3hvg/1 ; 다운로드 SHA-256, 원시 meta.csv 및 data 파일 목록 고정 |
| 분할 | idx 그룹 전체를 20% 보류(설계값), 해시 정렬 및 첫 ceil(0.2 G)개 그룹을 선택, G는 고유 그룹 수. 서로 다른 볼트 재사용 및 batch 관계를 검토해 중복 그룹 합침. 원시 행 확인 전 보류 그룹 ID not found |
| 입력 이력 | 운전 설정(역회전·체결 각도, 목표 힘), 볼트 위치·시도 전에 알려진 상태, 과거 종료 사건. 고정 설정은 문헌에서 취득. 개별 입력 정렬 주입값이 원시 메타데이터에 없다면 not found로 표시하고 미관측 공변량으로 처리 |
| 예측 1 | p_mounted,p_jammed,p_not 및 시도시간의 조건부 분포; 전체 holdout에서 평균 발생수 및 시간의 예측. 결과 label 및 individual_time은 입력 금지 |
| 예측 2(온라인 검출 별도) | 고정된 예측시점(예: 최초 접촉 이후 사전 지정 시간)까지의 힘/토크/위치 prefix만 허용; 이후 시계열 금지. 완전 파형을 넣으면 완료 전 예측이 아니라 retrospective 분류 |
| 관측 | meta.csv의 label 및 individual_time; trace의 마지막-첫 time과 individual_time의 차이를 검토하되 같은 경계라고 가정하지 않음 |
| 에러 | 클래스별 비율오차 [pp], multiclass Brier [무차원], 시간 bias 및 MAE [s/attempt], 90% 예측구간 피복률 [무차원] |
| 범위 | 단일 시도 종료 및 기하 판정. 실제 수리시간, 공장 FPY, 에너지 및 독립 축력 검증은 불가 |
| 실행 결과 | not found; 이번 조사에서 원시 파일 미실행 |

자료 설명: https://doi.org/10.1016/j.dib.2023.109674

### 10.2 신규 V2: Ferreira 금속 조인트 물리 보류 시험

| 계약 항목 | 사전 고정안 |
|---|---|
| 자료 | https://data.mendeley.com/datasets/jffwrb4pcd/4, Table 2 및 raw torque/force, DOE tables |
| 입력 | 실제 시험번호의 명목 마찰·KTL 유무·경도·M10·40 N·m 후 180°; 속도 단위 불일치를 먼저 저자/원시 설정으로 해결. 해결 불가 시 속도는 단위 미확정 범주로만 보존 |
| 분할 | 3회 반복 중 replicate 3 전체를 보류하고 나머지 학습(표의 실제 그룹키 확인 필수). 원시 CSV 동일 run은 함께 격리. 별도 조건 조합 보류는 외삽 시험으로 분리 |
| 모형 | 훈련 F,T에서 K를 추정하고 명목 조건별 평균/분산을 저장. held-out T를 이용해 F=T/(K d) 예측. T를 입력으로 쓰므로 조건부 축력 검증이며 미래 토크 예측 아님 |
| 관측 | 독립 축력 [N 또는 kN]의 표 종료값 또는 원시 각도별 F; torque-only 결과와 혼동 금지 |
| 오류 | F bias, MAE [kN], K의 무차원 오차, 사전 설정한 축력 허용구간의 오판율 |
| 한계 | 마찰계수 직접 측정/코팅 두께/실제 확대불확도 not found. 데이터가 제공하는 반복 변동을 전체 불확도라고 주장하지 않음 |
| 실행 결과 | not found. §3의 두 공개 예시 계산은 단위 점검일 뿐 보류 결과가 아님 |

출처: https://doi.org/10.1016/j.dib.2023.110022

### 10.3 신규 V3: 수리 해체 분기 및 데이터 누수 확인

Al Assadi 저자 공개 dataset2/3의 훈련/시험 구분을 그대로 사용하고, 동일 물리 나사나 같은 시도의 중복 여부를 검사한다. 입력은 해체 시작 후 미리 정한 각도(예: 최대 360°, 연구에서 보고한 조기 판별 범위 참고)까지의 토크와 훈련 시 알려진 정보. 관측은 loesbar/nicht_loesbar, 오류는 분류 민감도/특이도 및 거짓 성공 판정률. 분모는 각각 실제 풀림 가능/불가능 표본 수이며 0이면 NA. 문헌 보고 정확도 0.98을 우리 구현 결과로 기입하지 않는다. 실제 결과 not found. https://github.com/AAAipa/dataset_unfastening ; https://doi.org/10.1016/j.jmsy.2022.07.013

### 10.4 V4: 실제 재작업 시간 — 공개 시험판을 통한 신규 보류 데이터

NIST ATB #5 또는 B4 체결 과제를 동일 하드웨어로 만들고, 정상·승인된 실험 결함에 대해 최초 시도, 독립 검사, 수리 결정, 풀기/교체, 재체결, 재검사, 종료를 동일 제품/조인트 ID로 로깅한다. https://www.nist.gov/el/intelligent-systems-division-73500/robotic-grasping-and-manipulation-assembly/assembly ; https://github.com/Robotics-and-AI/collaborative-tasks-benchmark

| 항목 | 계약 |
|---|---|
| 훈련 | 이전 교대/별도 시험편에서 g_c, r_c, s_c, h_i 추정. 제품 출하 승인과 실험 판정은 분리 |
| 보류 | 후속 날짜의 새 시험편/작업자 또는 고정된 다른 조립 난도. 모든 투입을 포함하고 실험 결함률과 실제 양산 모집단을 구분 |
| 입력 | 제품별 BOM, 도착시각, 공구 ID/레시피/운전·전력/공압 이력, 자원 가용성, 재시도 정책, 시험편 조건. 미래 label, 실제 재작업 시간 금지 |
| 출력 | FPY_unit, 제품 수리 진입률, 총 능동 수리 초/교대, 평균 초/전체품 및 초/수리품, 체류시간, 폐기/격리/미완료, 에너지 J/제품 |
| 관측 | 독립 검사·공구 및 스테이션 시간·수리셀 기록. 측정기 교정 및 시계 동기화 불확도 별도 |
| 오차 | [pp], [s/unit], [s/repair unit], [s/shift], [J/unit] 각각 사용 |
| 실행 결과 | not found. 실제 수리 시간의 공개 데이터 검증 완료로 등록하면 안 됨 |

### 10.5 오차와 허용치 설정

분류 및 시간 오류의 권고 정의(수학적 정의):

$$
e_c=100\left(\frac{\sum_k\hat p_{kc}}{N}-\frac{\sum_k1[y_k=c]}{N}\right)\ [\mathrm{pp}],\quad
BS=\frac{1}{N}\sum_k\sum_c(\hat p_{kc}-1[y_k=c])^2.
$$

$$
b_t=\frac1N\sum_k(\hat t_k-t_k),\qquad
MAE_t=\frac1N\sum_k|\hat t_k-t_k|\quad[\mathrm{s/attempt\ or\ unit}].
$$

N: 보류 관측수, y_k: 독립 관측 클래스(공구 라벨은 별도), p_hat: 예측확률, t: 관측시간, t_hat: 예측시간. multiclass BS는 여기서는 클래스수로 추가 나누지 않음. 표본이 같은 볼트/제품/교대에 속하면 해당 그룹 단위 부트스트랩을 사용한다(권고).

허용오차는 보류 결과를 보기 전에 사용자 의사결정의 시간·수량 예산과 계측능력으로 고정한다. 예를 들어(가상 설계값, 문헌 실측 아님) 교대 1,000개, 허용 수리 인력 총시간 예측오차 600 s/교대라면 δ_R=600/1000=0.6 s/전체 제품. 허용 최초 불합격 건수 예측오차 10개라면 δ_FP=100×10/1000=1 pp. 실제 승인된 예산 not found. V1의 31초는 시험시간 상한 사례이지 허용오차가 아니다. V2의 축력 허용치는 제품 설계 하한/상한에서 판정 위험 예산에 따라 고정하며, 실제 승인 축력 허용치 not found.

불확도 처리 예(독립·무상관 표준불확도의 일차 전파, 가정 충족 시):

$$
u^2(K)\simeq K^2\left[
(u_T/T)^2+(u_F/F)^2+(u_d/d)^2
\right],\qquad U_K=k u(K).
$$

u_T [N·m], u_F [N], u_d [m], k: 지정 포함계수. 상관이 있으면 공분산 항을 포함한다. 실제 불확도 예산이 결정되지 않았다면 metrology_pending 상태를 유지한다. 판정 추천: 평균 편향/비율오차의 사전 지정 신뢰구간이 ±δ에 포함, MAE의 일측 상한이 사전 한계 이내, 핵심 분기에서 표본수 부족/미확인 기기는 미판정. 의사결정 오차 예산보다 불확도가 크면 계측 개선. 근거: https://doi.org/10.1057/jos.2012.20 ; https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012

## 11. 재현 실행 패키지 제안

사용자가 직접 소스 파일 외 다른 파일 수정은 금지했으므로 여기서는 패키지 명세만 제안한다. 실제 자료 취득·코드 실행·테스트 결과는 이번 커밋에 포함하지 않는다.

| 제안 산출물 | 필수 내용 |
|---|---|
| sources.lock | DOI/버전/취득시각/URL/라이선스/해시/파일 수/용량, 원본 변경 금지 |
| raw_manifest | raw path, trace schema, station/event key, label 종류와 provenance, 센서 및 단위 |
| split_manifest | 그룹키, 해시 알고리즘, 제외 사유, train/test와 중복 검사 |
| calibration.json | p_c, 수리 전이, K, 시간분포의 단위·표본수·신뢰구간·운영범위 및 source_id; 모르는 값 null |
| frozen_predictions | 케이스별 사전 예측, 모델 코드 SHA/환경/seed, 적용 영역 밖 표시 |
| validation_report | 원시/가공 데이터 차이, 측정 불확도, 판정 기준 및 관측값, 오차와 미판정 사유 |

입력 타입·시계 일치 검사, 결과를 입력으로 재사용하지 않는지 검사, missing joint의 실제 누락을 관측 행 부재와 구분한다. 유한 틱에서 초 단위 잔여시간을 상태로 저장하고 정확한 완료시각을 보존한다. SimPy 사건기반 참조와 비교할 때 같은 이벤트 입력과 같은 수리 결과 시퀀스를 고정한다. 예를 들어 합성 입력 한 제품 두 위치, 3 s 및 5 s 최초 시도, 두 번째만 실패하여 2 s 준비+7 s 수리+1 s 재검사, 대기 4 s라면 직렬 능동시간 18 s, 수리 능동시간 10 s, 체류시간 22 s가 된다. 이는 개발자가 정한 인공 산술 기준이며 실측값 아님. 틱을 바꾸고 중간 저장·복원 후 완료/비용/재작업 상태가 동일한지 시험한다. 구현 테스트 수행 결과 not found. 참조 도구: https://simpy.readthedocs.io/en/stable/index.html

최초 실패 비율과 평균 재작업 시간은 분리된 검증 표식으로 기록한다. 공개 자료에서 L1/L2 통과 후에도 L3가 pending이라면 실제 공장 의사결정에는 불확실 표시가 필요하다. 공개 원시 데이터 권리 미확인, 단위 충돌, 센서 교정 누락, 원시 파일 미실행을 승인 조건에서 숨기지 않는다.

## 12. 최종 권고 — 이 시각이 우리 모델을 바꾸는 점

| 우리 프로젝트에 반영할 변경 | 직접 근거 URL |
|---|---|
| 단순 OK/NOK 이외에 mounted / jammed / not mounted의 최초 결과와 개별 시도 시간 분포를 추가; 479회 데이터를 별도 시험 벤치마크로 등록 | https://doi.org/10.1016/j.dib.2023.109674 ; https://data.mendeley.com/datasets/26674p3hvg/1 |
| 금속 볼트 K는 토크–축력 paired DOE로 조건별 추정하고 플라스틱과 분리; 속도 단위 불일치 및 마찰·코팅 불확도를 격리 | https://doi.org/10.1016/j.dib.2023.110022 ; https://data.mendeley.com/datasets/jffwrb4pcd/4 |
| 해체 성공·실패를 재체결 성공과 별도 전이로 두고 머리/직경의 보류 시험 수행 | https://github.com/AAAipa/dataset_unfastening ; https://doi.org/10.1016/j.jmsy.2022.07.013 |
| PyScrew raw total time과 time values를 보존하고 버전별 해시·결측·전처리 차이 기록 | https://zenodo.org/records/16031381 ; https://github.com/nikolaiwest/pyscrew/blob/main/docs/scenarios/s04_assembly-conditions-2.md ; https://github.com/nikolaiwest/pyscrew/blob/main/docs/scenarios/s05_upper-workpiece.md |
| 누락 체결·희소 나사산 손상 스트레스 테스트; 공개 실험 클래스 비율을 현장 확률로 사용하지 않음 | https://zenodo.org/records/4559556 ; https://pypi.org/project/aursad/ ; https://arxiv.org/abs/2102.01409 |
| 산업 rehit 다중 레이블은 보조 진단만; 상용 이용권 별도 확보 | https://github.com/zhenyedl/Threaded-Fastener-Tightening-Anomaly-Dataset ; https://zenodo.org/records/18007039 ; https://creativecommons.org/licenses/by-nc/4.0/ |
| 공개 시험판을 재현하여 동일 제품의 수리·재검사·출구 로그를 직접 수집하고 완제품 검증을 독립 단계로 유지 | https://www.nist.gov/el/intelligent-systems-division-73500/robotic-grasping-and-manipulation-assembly/assembly ; https://doi.org/10.1109/LRA.2020.2965869 ; https://github.com/Robotics-and-AI/collaborative-tasks-benchmark |
| 실제 공구 교정·시간 동기·축력 불확도를 확보할 때까지 nominal resolution을 검증 오차로 쓰지 않음 | https://www.ati-ia.com/products/ft/ft_models.aspx?id=Delta+IP65 ; https://doi.org/10.59161/JCGM100-2008E |
| 코드 실행·스키마·이벤트 시간 검증을 물리 및 재작업의 실측 검증과 분리 | https://simpy.readthedocs.io/en/stable/index.html ; https://github.com/OPCFoundation/UA-Nodeset ; https://github.com/o2ac/o2ac-ur/ |
| 결과 공개 전 보류 분할·오차 예산·계측 불확도·미판정 규칙을 고정. 제품 전체 재작업 시간의 공개 paired 근거는 not found로 유지 | https://doi.org/10.1057/jos.2012.20 ; https://doi.org/10.59161/JCGM106-2012 ; https://data.mendeley.com/datasets/26674p3hvg/1 |
