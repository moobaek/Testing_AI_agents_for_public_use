---
id: X045-webgpt-practice
question_id: X045
domain: manufacturing-processes
source: webgpt-practice
title: 금속 적층 제조의 잔류응력과 변형
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #22 — 다른 제조 산업에서도 축약 물리 모델이 실측 잔류응력과 형상 오차를 예측하는지 시험할 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X045 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X045 현장 실무 보고서 — 금속 레이저 분말베드융합(PBF-LB/M)의 층별 잔류응력·변형 모델을 어떻게 생산 현장에 적용할 것인가

조사일: 2026-11-28. 범위: 금속 LPBF의 거시 열-기계 해석, 장비·레시피 적격성, 실측 보정, 검사 및 모델의 사용 승인. Deep Research는 사용하지 않았다.

## 0. 결론: 범용 고유변형률 상수가 아니라 적격성 범위가 지정된 공정 응답 라이브러리

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X045/webgpt.md (master, 읽은 blob 3e7b17b495c7b1d483182c999db066ab9117c2eb)를 먼저 읽었다. 기존 보고서의 열전도·열탄소성·MIS 문헌과 NIST 파일 목록을 재조사하는 대신, 상용 도구의 입력 계약·보정 절차·실제 사례, 산업 표준의 적용범위와 검사 계약을 우선했다. NIST 공식 과제와 파일은 질문에 필수이므로 다시 확인했다.

**결론 [본 조사 권고]: 동일 장비·합금·분말 조건·공정 레시피 안에서는 보정된 이방성 고유변형률을 사용하고, 출력/속도/스캔 순서 등 변경 시에는 열 이력 및 국소 응답을 계산한 뒤 층별 기계 평형을 풀어야 한다. 제조 단계의 끝에서는 기판 구속을 변경하여 다시 평형을 계산한다. 변형을 맞춘 모델을 응력까지 검증된 것으로 간주하지 않는다.**

이것은 특정 상용 제품을 그대로 복제하라는 뜻이 아니다. Ansys는 변형률 적용 방식과 보정계수를 구분하고, Autodesk는 공정별 국소해석 결과를 별도 PRM 파일로 재사용한다. Simcenter는 보정 인쇄에 기초한 IS와 열 해석을 결합할 수 있다. 서로 독립적인 실무 구현들이 공통적으로 보여주는 설계는 **고비용의 사전 특성화와 상대적으로 가벼운 부품 해석을 나누는 구조**이다. 출처: Ansys 2025 R1, Mechanics Solver https://ansyshelp.ansys.com/public/Views/Secured/corp/v251/en/add_print/add_print_mechanics_solver.html ; Autodesk Netfabb, Process Details https://help.autodesk.com/cloudhelp/2017/ENU/NETF-Utility-Simulation/files/GUID-298D967C-2955-4BA4-B760-86BC9873C3AD.htm ; Siemens, Simcenter 3D solution guide https://static.sw.cdn.siemens.com/siemens-disw-assets/public/4vEejGiyc1NG2dD796vtNS/en-US/simcenter-3d-for-additive-manufacturing-simulation-sg-77925-d14.pdf .

| 용도 | 최소 모델 [권고] | 사용 가능 조건 | 사용 금지 |
|---|---|---|---|
| 생산계획에서 형상·지지대·배치 후보 선별 | P0: 일정 또는 스캔 방향별 고유변형률, 층/묶음층 활성화, 구조 FE | 보정된 레시피 내 변형 검증 | 합금·레이저 출력 변경의 물리적 인과 예측 |
| 열관리·공정 설정 변경 | P1: 조대 열해석 + 온도·스캔 이력에 따른 응답 테이블 + 탄성/탄소성 평형 | 열 이력 및 각 출력별 검증 | 미특성화 레시피 외삽 |
| 새 레시피·새 합금의 특성화 | P2: 국소 이동 열원 열탄소성 FE + 쿠폰 시험 + 응답 추출 | 별도 사전 실행·검증 | 사전 실행 비용을 부품 계산시간에서 숨김 |
| 제품 검사 및 승인 | 실측 CMM/응력 검사 + 측정 불확실성 포함 의사결정 | 승인된 검사계획과 제품 공차 | 변형 적합성을 내부 응력·수명 적합성으로 대체 |

분류는 프로젝트의 제안이며 어떤 ISO나 벤더의 공식 등급이 아니다. 근거: https://ansyshelp.ansys.com/public/Views/Secured/corp/v251/en/add_print/add_print_scan_pattern_strain.html ; https://help.autodesk.com/cloudhelp/2025/ENU/NETF-Utility-Simulation/files/GUID-C39FF72B-CCA9-4D78-BFC1-4350F4C45D28.htm ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 .

증거 표기: [확립] 물리 법칙 또는 공개 규격의 명시된 범위, [실무] 해당 업체의 공개 매뉴얼/사례, [제한] 적용범위 또는 일반화가 확인되지 않은 주장, [제안] 우리 시스템용 계약. 산업 보도자료는 고객 사례의 존재를 입증하지만 독립적인 모델 정확도 시험의 대체물이 아니다. not found는 이번 공개 검색에서 필요한 증거를 찾지 못했다는 뜻이다. 가정: 정상 융합된 금속의 거시 부품, 초기 목표 IN718, 적층 후 냉각/기판 부분 절단, 준정적 소변형 기본형. 용융풀 유동, 균열, 기공, 수명, HIP의 물리 모델까지 검증한다는 가정은 하지 않는다.

## 1. 산업 표준에서 실제로 요구하는 것과 요구하지 않는 것

### 1.1 생산 조건, 장비 적격성, 데이터 관리

아래는 표준 발행기관의 공개 초록 및 판 상태를 확인하여 작성했다. 유료 전문 조항은 열람하지 않았으므로 조항별 의무, 시험 횟수 및 허용값을 임의로 채우지 않았다. 우측 열은 적용 제안이며 규격의 문구가 아니다.

| 발행자/연도/규격 | 공개 범위 [확립] | 공통 엔진에 연결할 계약 [제안] | 원문 URL |
|---|---|---|---|
| ISO/ASTM 52945:2023 | 자동차용 PBF-LB/M 장비 평가와 KPI. 공정 변수를 고정하여 평가하며 적용별 승인을 대체하지 않음 | 인증된 장비 상태+레시피를 하나의 버전으로 잠금, 설정 탐색은 개발 모드와 적격성 모드 분리 | https://www.iso.org/standard/81178.html |
| ISO/ASTM 52904:2024, 2판 | 중요 용도 금속 PBF 운전/생산관리 | 장비 운전조건, 재료, 시편, 생산 이력을 추적 | https://www.iso.org/standard/82919.html |
| ISO/ASTM 52920:2023 | 산업 AM 생산 공정·사이트의 품질 관련 기준 및 활동 | 제조 단계별 기록 및 품질 승인 상태 연결 | https://www.iso.org/standard/76911.html |
| ISO/ASTM TS 52930:2021 | PBF-LB 장비 IQ/OQ/PQ, 분말 적격성 및 분말 제거 이후의 후처리는 별개 | 장비 적격성·재료 승인·모델 승인 세 기록을 별도 관리 | https://www.iso.org/standard/79527.html |
| ISO/ASTM 52907:2019 | 금속 분말 추적성, 샘플링, 입도, 조성, 밀도, 형상, 유동성, 오염, 저장 및 사용 분말 | powder lot/reuse/PSD/성적서와 응답 카드 연결 | https://www.iso.org/standard/73565.html |
| ISO/ASTM 52911-1:2019 | 금속 PBF-LB 설계 지침 | 형상·지원 구조·방향별 CAD 역할 및 검증 형상 범위 | https://www.iso.org/standard/72951.html |
| ISO/ASTM 52902:2023 | 장비 기하 성능 평가·교정용 시험 형상 및 측정 | 보정 쿠폰과 별개 기하 시험 형상 등록 | https://www.iso.org/standard/79683.html?browse=tc |
| ISO/ASTM 52908:2023 | 금속 PBF 완성 부품 후처리, 검사 및 적격성 | 기판 결합/절단/열처리 후 상태별 검사 | https://www.iso.org/standard/81779.html |
| ISO/ASTM 52953:2025 | 금속 PBF-LB 공정 모니터링 및 품질관리 다중 모달 데이터 등록·저장; 센서 교정과 데이터 정제는 범위 밖 | 로그, 열화상, XCT, CMM을 시간·위치·ID로 연결하고 별도 교정 메타데이터 유지 | https://www.iso.org/standard/84117.html |
| ISO/ASTM 52951:2026 | AM 부품의 설계부터 수락까지 데이터 패키지 및 참조 정보 흐름 | 각 부품에 CAD/레시피/시험/검사/모델 버전 패키지 생성 | https://www.iso.org/standard/76828.html |
| SAE International AMS7003A (2022, 최초 2018) | 항공우주 LPBF 반복 생산 공정 관리 | 필요 시 항공 제품 별도 승인 프로파일 | https://saemobilus.sae.org/standards/ams7003a-laser-powder-bed-fusion-process |
| NASA-STD-6030 (NASA, 2021) | NASA 비행 하드웨어 AM 설계·제작·시험 | 안전 중요 용도는 별도 규제·검증 프로파일로 분리 | https://standards.nasa.gov/standard/nasa/nasa-std-6030 |
| ASME V&V 10-2019 (R2025) | 계산 고체역학의 VVUQ 공통 개념 및 실행 지침 | 코드 검증/수치 검증/실측 검증/불확실성 관리 분리 | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 |

**우리 공장 도구에서 특히 중요한 규격은 52945이다.** 설정을 바꾸어 성능을 탐색하는 공장 시뮬레이션과 이미 적격화된 자동차용 레시피에 대한 생산승인 모드를 분리한다. 시뮬레이션이 더 작은 변형을 예측했다고 생산 레시피를 자동으로 변경하면 안 된다. 변경 시 신규 적격성 검토 대상으로 보내는 것을 권고한다. 실제 자동차 표준 공개 초록에서 레이저 출력, 스캔 속도 등 변수는 해당 평가 중 및 이후 고정한다고 명시한다. 적용별 제품 승인과 별개임도 명시한다. https://www.iso.org/standard/81178.html .

ISO/ASTM 52953과 52951을 함께 보면 우리 엔진의 측정자료를 단순한 CSV 첨부 파일이 아니라 부품과 단계의 추적 가능한 기록으로 만들 근거가 생긴다. 아래 데이터 구조는 표준의 전체 스키마를 복사한 것이 아니라 공개 범위를 반영한 자체 설계다. https://www.iso.org/standard/84117.html ; https://www.iso.org/standard/76828.html .

| 이번에 찾은 질문 | 확인 상태 |
|---|---|
| ISO/ASTM의 모든 LPBF에 적용하는 고유변형률 텐서 값, 흡수율, 열접촉 계수 | not found |
| ISO/ASTM/SAE의 범용 응력 오차 ±MPa, 변형 오차 ±mm 또는 모델 속도 합격선 | not found |
| VDA/VDI/SEMI/IEC에서 특정 LPBF 층별 열-기계 축약식 또는 독립 오차 허용값을 강제하는 공개 조항 | not found. 관련성이 높은 ISO/ASTM 자동차·AM 규격을 우선; 다른 단체의 문서가 없다는 결론은 아님 |
| ISO/ASTM 52902 시험 형상으로 내부 응력 해석이 검증된다고 명시한 근거 | not found |
| 제조업체별 실제 승인된 공정 전체 레시피 및 합격·불합격 제품 통계 | not found |

검색 근거(공식 목록과 개별 범위): https://www.iso.org/committee/629086/x/catalogue/ ; https://www.iso.org/standard/81178.html ; https://www.iso.org/standard/79683.html?browse=tc ; https://saemobilus.sae.org/standards/ams7003a-laser-powder-bed-fusion-process .

## 2. 공정 시작 전 및 각 층 시작 전: 레시피·형상·실측 계약

### 2.1 현장형 데이터 카드

Autodesk Netfabb의 공개 물성/PRM 설정 문서는 국소 이동 열원 입력에 광출력, 흡수 효율, 빔 지름, 스캔 속도, 층 두께, 해치 간격, 재도포 시간, 층간 회전 등을 요구하며 온도 의존 물성으로 모델을 구성한다. 제품, 지지대별 다른 PRM을 사용할 수 있고 기판 형상·재료·고정 및 후속 열처리를 설정할 수 있다. 출처: Autodesk 2018/2023/2024 제품 도움말 https://help.autodesk.com/cloudhelp/2018/ENU/NETF-Utility-Simulation/files/GUID-BCADC1BB-95E9-4FEE-801A-CC476054C7D9.htm ; https://help.autodesk.com/cloudhelp/2023/ENU/NETF-Utility-Simulation/files/GUID-01E990FD-F52B-4D52-8DCE-10EBCD47ED70.htm ; https://help.autodesk.com/cloudhelp/2024/ENU/NETF-Utility-Simulation/files/GUID-5E2BC1CF-FAAB-4CF5-AE06-8148D8415A90.htm ; https://help.autodesk.com/cloudhelp/2024/ENU/NETF-Utility-Simulation/files/GUID-8EAAA6FD-2EB2-4739-B22B-C6A80EFBA73D.htm .

| 카드/시점 [제안] | 항목(단위) | 실제 수집/계획/결측 규칙 |
|---|---|---|
| MachineQualification, 빌드 전 | 장비 ID, 레이저별 광출력 교정, 빔 프로파일, 리코터·노즐, 기판/클램프, 소프트웨어/펌웨어, IQ/OQ/PQ 이력 | 장비 인증과 날짜; 고장/수리/광학 정렬 변경 시 영향 평가. https://www.iso.org/standard/79527.html |
| PowderMaterial, 빌드 전 | 합금/lot/재사용 상태, 조성, PSD [µm], 밀도 [kg/m³], 유동성, 산소 정보 | 공급사 문서 및 lot 실측 분리; 분말·고체의 열물성 분리. https://www.iso.org/standard/73565.html |
| ThermoMechanicalProperties, 빌드 전 | k(T) [W/(m K)], c_p(T) [J/(kg K)], ρ [kg/m³], α(T) [K⁻¹], E(T), σ_y(T,εp) [Pa], ν [-], 방사율 [-], 잠열 [J/kg], 융점 구간 [K], 응력 이완/경화 | 독립 시험의 시편 방향·열처리·온도·시험법·단위 저장; vendor 카드만 있는 경우 예측 불확실성 표시. https://help.autodesk.com/cloudhelp/2023/ENU/NETF-Utility-Simulation/files/GUID-01E990FD-F52B-4D52-8DCE-10EBCD47ED70.htm |
| LayerPlan(k), k층 전 | CAD/슬라이스 마스크, 물리층 두께 Δz [m], 부품·지지대·기판 구분, 레이저 ID, XY 궤적 [m], P_cmd(t) [W], v [m/s], 해치 h_s [m], 회전 θ [rad], 노광/점프/대기/리코팅 시간 [s] | 계획 시점 정보만 사전 입력; 다중 부품/레이저 중첩 기록. https://doi.org/10.18434/mds2-2607 ; https://help.autodesk.com/cloudhelp/2024/ENU/NETF-Utility-Simulation/files/GUID-5E2BC1CF-FAAB-4CF5-AE06-8148D8415A90.htm |
| LayerObservation(k−1), k층 전 | 마지막 완료층의 실제 출력/스캔 시간 로그, 열화상/광신호, 기판 온도, 챔버 온도, 가스·산소, 리코터 이상 | 센서 교정/동기화 및 가용 시점; 결측은 unknown. https://www.iso.org/standard/84117.html ; https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems |
| LayerState(k−1), k층 전 | 활성 마스크, 노드 온도 [K], 비탄성 내부변수 [-], 변위 [m], 응력 [Pa], 기판 반력 [N], 응답카드 hash | 직전 상태 계승; 이후 로그/검사값은 사전 예측에 사용하지 않음 |
| PostProcessPlan, 빌드 전 | 냉각·열처리 T(t) [K], 절단 위치와 순서, 지지대 분리, datum, 검사 위치 | 작업 지시 단계 구분. 실제 로그는 실행 후 등록. https://www.iso.org/standard/81779.html |
| ValidationPackage, 시험 후 | CMM 점군/치수, 회절 elastic strain, stress 계측 결과, 측정 불확실성, 좌표변환/데이터 버전 | 시험 후에만 검증자에게 공개; 제조 단계 데이터 패키지에 연결. https://www.iso.org/standard/76828.html ; https://www.iso.org/standard/75266.html |

공통 엔진 내부의 시간·좌표·물성/경계 버전·재시작 관리에 이 계약을 맞춘다. 기존 엔진의 외부 해석기 연계와 상태 복원 기능을 활용하되, 현재 LPBF 실측 정확도가 승인되었다는 뜻은 아니다.

### 2.2 실제 벤더 수치: EOS의 IN718 공정 카드

EOS의 공개 NickelAlloy IN718 Material Data Sheet에서 M 290, M 300-4의 공정 프로파일이 서로 구별된다. 아래 표는 판매/기술 자료의 공칭 사례로 읽어야 하며 모델 계수의 일반 허용범위가 아니다. 출처: EOS, NickelAlloy IN718 Material Data Sheet, 검색 시 공개본(표지와 각 시스템 Process Information), https://www.eos.info/var/assets/05-datasheet-images/Assets_MDS_Metal/EOS_NickelAlloy_IN718/Material_DataSheet_EOS_NickelAlloy_IN718_en.pdf .

| 장비 및 레시피 | 층 두께 | 공칭 volume rate | 의미 |
|---|---:|---:|---|
| M 290 IN718 Performance 2.0, IN718_040_PerformanceM291_2xx | 40 µm | 4.2 mm³/s | 공칭 레이저 노광 생산성; typical 최소 벽 0.3–0.4 mm |
| M 300-4 IN718 40µm, IN718_040_CoreM304 1.X | 40 µm | 최대 4×4.2 mm³/s | 멀티 레이저 공칭 생산성 |
| M 300-4 80µm HiPro, IN718_080_HiProM304_1xx | 80 µm | 최대 4×9.9 mm³/s | 두께·레시피 변경 사례 |

동 자료는 M 290 Performance 조건에서 Ar, 63 µm 체, 분말 번호 9011-0020, 리코터 및 노즐 유형도 제시한다. 체 눈금 63 µm는 실측 입도 분포가 아니며 typical wall thickness는 수치해석의 최소 메시 또는 모든 제품에서의 허용 기준이 아니다. 체적 속도는 레이저 노광의 특정 정의와 관련되며 전체 제조 takt로 바로 사용할 수 없다. 같은 자료의 FlexLine 설명은 contour/support/up/downskin/리코팅 등 부가 요소가 총 적층 속도를 좌우한다고 구분한다. 위 PDF의 텍스트를 확인했고 페이지 이미지 요청은 캐시 실패하였다.

또한 이 제조사 자료는 IN718의 후처리 예로 954 °C에서 두께 25 mm당 1시간 용체화 처리와 냉각, 718 °C 8시간 및 621 °C까지의 노화 처리를 포함한 총 18시간의 석출 처리 절차를 제시한다. 특정 EOS 재료 조건에서 AMS 2774/5662에 맞춘 예이며 모든 LPBF IN718의 필수 공정 또는 응력 제거율은 아니다. 출처: 위 EOS 자료 Heat Treatment. 해당 열처리에서의 정량 응력 완화율·크리프 파라미터·시효에 따른 전체 탄성 및 항복 곡선: not found.

별개 EOS IN718 API 자료는 1060 °C ±10 °C, 120분 용체화 후 가스 급랭 및 815 °C ±5 °C 360분 노화 조건을 제시한다. 같은 합금 명칭이라도 최종 사용 사양과 공정 상태가 다른 실제 예이다. 출처: EOS, NickelAlloy IN718 API M 290 material data sheet https://www.eos.info/var/assets/05-datasheet-images/Assets_MDS_Metal/EOS_NickelAlloy_IN718_API/MDS_EOS_NickelAlloy_IN718API_en.pdf?v=2 (공개 검색 텍스트 확인; 이 자료에 대한 별도 페이지 이미지 확인은 미실행).

EOS는 시스템·합금·층 두께별 공정 데이터 패키지를 별도로 판매한다. 즉 공개 자료만으로 실제 장비에 필요한 모든 특성화 데이터를 확보했다고 간주할 수 없다. 출처: EOS Process Data Package https://store.eos.info/products/eos-m-process-data-package .

### 2.3 유틸리티 연결은 계산과 계량을 분리한다 [제안]

$$
E_{\rm opt,k}=\sum_b\int_{t_k}^{t_{k+1}}P_b(t)\,dt,\qquad
E_{\rm abs,k}=\sum_b\int_{t_k}^{t_{k+1}}\eta_b(t)P_b(t)\,dt,\qquad
E_{\rm wall,k}=\int_{t_k}^{t_{k+1}}P_{\rm meter}(t)\,dt.
$$

k: 물리층, b: 레이저 ID, P_b: 광출력 [W], η_b: 유효 흡수율 [-], P_meter: 계량 경계를 정의한 전기 입력 [W], E [J], t [s]. 실제 전기 에너지와 광출력 적분은 별개이다. kWh=J/(3.6×10^6). 가스 소비량 V_g=∫Q_g dt [m³]에는 유량계의 표준상태/실제상태 및 재순환 유량과 구매 가스 공급량 구분을 저장한다. 배출·냉각기·보조 장치 전력이 어느 계량 경계인지 기록한다.

$$
\mathrm{VED}=\frac{P}{v h_s\Delta z}\quad [\mathrm{J/mm^3}],\qquad
r_v=\frac{V_{\rm solid}}{t_{\rm exposure}}\quad [\mathrm{mm^3/s}].
$$

P [W], v [mm/s], h_s 및 Δz [mm], V_solid [mm³], t_exposure [s]. 위 체적 에너지 지표는 레시피 비교용이고 열원 흡수량의 보증이 아니다. 레이저 위치·순서·재가열을 없애지 않는다. r_v는 자체 계량 정의이므로 EOS 공칭 volume rate의 분모와 동일한지 확인한 뒤 비교한다. 전체 build time의 역수 지표와도 구분한다.

근거: Autodesk PRM 입력 정의 https://help.autodesk.com/cloudhelp/2018/ENU/NETF-Utility-Simulation/files/GUID-BCADC1BB-95E9-4FEE-801A-CC476054C7D9.htm ; EOS 상기 MDS. AM-Bench 해당 장비의 실제 전기/흡수율/가스 소비까지 일치하는 동시 계측 공개 자료: not found. 전기 사용량만으로 잔류응력을 계산한다는 보편 회귀식: not found.

## 3. 상용 솔버가 선택한 층별 축약 방식과 최소 방정식

### 3.1 Ansys: 세 가지 변형률 모드와 실험 보정

Ansys 2025 R1 Mechanics Solver 및 2024 R2/2025 R1 Help가 공개적으로 설명하는 모드:

| 모드 | 입력 및 적용 [실무] | 공통 엔진 사용 조건 [제안] |
|---|---|---|
| Assumed Strain | 층별 등방 고유변형률; 스캔 정보를 직접 사용하지 않고 SSF를 통한 실측 보정 | 고정 레시피에 대한 빠른 스크리닝 |
| Scan Pattern Strain | 실제/생성 scan vector를 국소 방향별 변형률로 전환 | 정렬된 스캔·방향 변경; 스캔 로그 필요 |
| Thermal Strain | 열 사이클과 스캔 방향을 반영한 strain 축적; 각 스캔 벡터 열 계산 때문에 더 오래 걸림 | 입력 레시피 변경 및 재가열의 영향; 별도 열 검증 |

출처: Ansys, Additive Print and Science User's Guide 2025 R1 https://ansyshelp.ansys.com/public/Views/Secured/corp/v251/en/add_print/add_print_mechanics_solver.html ; Scan Pattern https://ansyshelp.ansys.com/public/Views/Secured/corp/v251/en/add_print/add_print_scan_pattern_strain.html ; Thermal Strain https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/add_print/add_print_thermal_strain.html .

SSF(Strain Scaling Factor) 설명상 1이 기본이고, 0이면 적용 변형률이 없으며 음수도 가능하다. 이 수치는 물성의 독립 측정값이 아니라 실험 보정 승수이다. Ansys는 장비와 재료 조합별 보정을 권고한다. 열/스캔 strain 모델의 별도 방향 계수 기본값은 2025 R1 Additive Wizard에서 스캔 평행 1.5, 수직 0.5, 적층 방향 1로 제시된다. **이것들은 소프트웨어 기본값이지 IN718의 검증된 고유변형률 또는 재료 간 공통 계수가 아니다.** 출처: https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/add_print/add_print_SSF.html ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v251/en/add_ag/def_build_settings_wowiz.html .

이를 반영한 자체 모델(상용 솔버 내부의 완전한 구현을 주장하지 않음):

$$
\boldsymbol{\epsilon}^{*}_{k,j}
=s_r\,\mathbf R_{k,j}
\begin{bmatrix}
a_{\parallel}e_{k,j}&0&0\\
0&a_{\perp}e_{k,j}&0\\
0&0&a_z e_{k,j}
\end{bmatrix}
\mathbf R_{k,j}^{\mathsf T}.
$$

k: 층, j: 활성화 영역, r: 레시피 ID, s_r 및 a: 보정 무차원 승수, e: 기본 수축 변형률 [-], R: 스캔 국소 좌표→기계 좌표 회전. 수축을 음으로 정의한다. 고유변형률은 strain이고 stress가 아니다. 복합 스캔 방향의 영역에서는 노광 순서 및 방향 이력을 보존하고, 적절한 균질화는 별도로 시험한다.

Ansys thermal-ratcheting 설명은 절대 융점의 약 40%를 넘는 재가열에 따른 축적, 재용융에서의 초기화를 설명한다. 자체 구현 후보로는

$$
n_j^{k+1}=
\begin{cases}
0,&\text{재용융}\\
n_j^k+1,&\text{새로운 문턱 초과 열사이클}\\
n_j^k,&\text{그 외}
\end{cases},\quad
e_{k,j}=e_{0,r}+\beta_r n_j^{k+1}.
$$

n: 완료된 열사이클 횟수 [-], β_r: 사이클당 유효 변형률 [-]. 0.4 T_m은 K 기준, 연속 체류의 각 시간 스텝을 개별 사이클로 세지 않는다. 재용융 시 baseline 회복을 의미한다. 이는 벤더의 설명을 이용해 만든 **검증 필요 단순 후보식**이지 Ansys 비공개 알고리즘의 정확한 식이 아니다. β의 보편값, 포화조건, 합금별 독립 검증 문턱: not found. 근거: https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/add_print/add_print_thermal_strain.html .

### 3.2 Autodesk Netfabb: 두 스케일과 재사용 가능한 응답 파일

Autodesk (2017, Process Details)는 국소 공정 파라미터 해석과 부품 규모 해석을 분리한다. 일반 PRM은 정성 예측용, 정량 예측에는 자기 빌드 설정에 맞는 PRM 생성이 권고된다. 2018 튜토리얼의 IN625 사례는 새 PRM 생성에 14코어 컴퓨터에서 약 1시간을 예시하며, 이는 전체 부품 해석 시간도 아니고 모든 PRM의 처리시간 보증도 아니다. 2022 라이브러리는 예컨대 Additive Industries MetalFAB1 IN718 40 µm, EOS M290 IN718, Renishaw 500Q IN718 60 µm처럼 장비-재료 조건을 구별한다. 출처: https://help.autodesk.com/cloudhelp/2017/ENU/NETF-Utility-Simulation/files/GUID-298D967C-2955-4BA4-B760-86BC9873C3AD.htm ; https://help.autodesk.com/cloudhelp/2018/ENU/NETF-Utility-Simulation/files/GUID-7A9E551D-36B2-4922-8A38-0072EEDB5A23.htm ; https://help.autodesk.com/cloudhelp/2022/ENU/NETF-Utility-Simulation/files/GUID-BCADC1BB-95E9-4FEE-801A-CC476054C7D9.htm .

실무 적용을 위한 자체 PRM 유사 개방 포맷 제안:

$$
\mathcal R_r(T_{\rm pre},g,\theta,\mathcal H)
\longrightarrow(\boldsymbol{\epsilon}^*,\Delta T_{\rm eff},\chi,\,u_{\mathcal R})
$$

r: 장비/재료/레시피 key; T_pre [K]: 층전 온도, g: 형상/열전달 구역 태그, θ [rad]: scan 방향, H: 재가열 이력, ε* [-]: 냉각 후 유효 비탄성 변형률, ΔT_eff [K]: 조대 모델의 열응답 보조량, χ: 적용 가능/범위 이탈 플래그, u_R: 응답 추출 불확실성. 이 테이블의 변수별 유효 범위·실측 근거·생성 solver·격자·버전을 저장한다. 열응답 ΔT_eff를 열원과 중복 투입하지 않는다. PRM의 내부 proprietary 필드 및 실제 숫자 표는 not found.

Autodesk는 사용자 지정 재료의 열전도·비열·밀도·열팽창·탄성·소성 외에도 PRM용 방사율, 융해잠열 및 융점을 요구하며 Ti-6Al-4V의 경우 융점 이하 응력 이완 온도 필요성을 설명한다. 2021 PRM 도움말은 층간 온도 격자를 해석에서 예상한 범위에 맞춰 늘리는 절차와 수렴용 relaxation factor 0.1–0.5 및 최대 3회 권고를 예시한다. 이것은 솔버 수렴 설정이지 물리 계수 범위가 아니다. https://help.autodesk.com/cloudhelp/2023/ENU/NETF-Utility-Simulation/files/GUID-01E990FD-F52B-4D52-8DCE-10EBCD47ED70.htm ; https://help.autodesk.com/cloudhelp/2021/ENU/NETF-Utility-Simulation/files/GUID-A2EC0DBD-39C8-452E-8DCB-7A3723A39E5C.htm .

Netfabb의 2022 PRM 스케일링 예시는 변형을 20% 과대 예측한 경우 선형 거동 가정하에 0.83배를 사용한다. 자체 모델에서는 기준값 d0, 실측 d_m에 대하여 s=d_m/d0 (d0≠0)로 재현할 수 있다. 예컨대 d0=1.2 d_m이면 s=1/1.2=0.8333. 이는 변위 선형성 가정 아래의 단일 관측 보정이며 응력/새 형상 보증이 아니다. https://help.autodesk.com/cloudhelp/2022/ENU/NETF-Utility-Simulation/files/GUID-9C3C7F7D-5BB7-481F-8BFC-3B988627E9D7.htm .

### 3.3 열·기계 공통 실행식 [확립된 수지 + 자체 이산화]

PRM과 이방성 IS를 실제 레이어 이벤트로 연결할 최소식만 제시한다. 기존 보고서의 상세 연속체 유도와 학술 비교는 반복하지 않는다.

$$
q_L(x,y,t)=\frac{2\eta P}{\pi r_b^2}\exp\left(-\frac{2[(x-x_b(t))^2+(y-y_b(t))^2]}{r_b^2}\right),\qquad \int_{\mathbb R^2}q_L\,dA=\eta P .
$$

q_L [W/m²], r_b [m] 1/e² 강도 반경, x_b,y_b [m], P [W], η [-]. 표면 흡수 모델의 제안 정규화로, vendor의 내부 Gaussian이 동일하다는 주장은 아니다. 빔 지름의 정의 및 표면 열원/체적 열원 중복 사용 여부를 검사한다. 국소 모델 입력 근거: https://help.autodesk.com/cloudhelp/2018/ENU/NETF-Utility-Simulation/files/GUID-BCADC1BB-95E9-4FEE-801A-CC476054C7D9.htm .

$$
H_i(T)=V_i\left[\rho_i\int_{T_0}^{T}c_{p,i}(\vartheta)d\vartheta+\rho_i L_{f,i}f_{l,i}(T)\right],
$$

$$
\frac{H_i^{n+1}-H_i^n}{\Delta t}=
\overline Q_{L,i}+\sum_jG_{ij}(T_j-T_i)-h_iA_i(T_i-T_g)-\epsilon_{r,i}\sigma_{\rm SB}A_i(T_i^4-T_{\rm env}^4),
$$

$$
\overline Q_{L,i}=\frac{1}{\Delta t}\int_{t_n}^{t_{n+1}}\int_{A_i}q_L\,dA\,dt,\qquad G_{ij}\simeq k_{ij} A_{ij}/\ell_{ij}.
$$

H [J], V [m³], T [K], ρ [kg/m³], c_p [J/(kg K)], L_f [J/kg], f_l 액상분율 [-], Δt [s], Q [W], G [W/K], k [W/(m K)], A [m²], ℓ [m], h [W/(m² K)], ε_r [-], σ_SB [W/(m² K⁴)]. 고정 기준 밀도 전도/엔탈피 네트워크 근사이다. 추가되는 분말의 엔탈피는 질량과 함께 계상한다. 활성화·분말·고체·지지체의 열경계를 구분하고 내부 연결의 열 유출입은 상쇄되어야 한다. 이산화 방식은 자체 제안이며 제조사에서 필요한 물성과 경계를 명시한 근거: https://help.autodesk.com/cloudhelp/2023/ENU/NETF-Utility-Simulation/files/GUID-01E990FD-F52B-4D52-8DCE-10EBCD47ED70.htm ; https://help.autodesk.com/cloudhelp/2024/ENU/NETF-Utility-Simulation/files/GUID-8EAAA6FD-2EB2-4739-B22B-C6A80EFBA73D.htm .

기계 평형은 아래 두 방식 중 하나를 선택한다.

$$
\boldsymbol\epsilon(\mathbf u)=\tfrac12(\nabla\mathbf u+\nabla\mathbf u^{\mathsf T}),\quad
\nabla\cdot\boldsymbol\sigma+\mathbf b=0.
$$

$$
\text{냉각 기준 IS:}\quad
\boldsymbol\sigma=\mathsf C_0:[\boldsymbol\epsilon(\mathbf u)-\boldsymbol\epsilon^*];
$$

$$
\text{온도 경로 모델:}\quad
\boldsymbol\sigma=\mathsf C(T):[\boldsymbol\epsilon(\mathbf u)-\boldsymbol\epsilon^{p}-\boldsymbol\epsilon^{th}-\boldsymbol\epsilon^{other}],
\quad \boldsymbol\epsilon^{th}=\mathbf I\int_{T_{\rm ref}}^T\alpha(\vartheta)d\vartheta.
$$

u [m], b [N/m³], 각 ε [-], σ 및 C [Pa], α [K⁻¹], T_ref [K]. 이미 냉각까지 통합된 ε*에 동일한 냉각 열변형이나 소성 변형을 다시 더하지 않는다. 온도경로 모델에서 항복 및 비탄성 변형을 갱신하는 경우 온도 의존 유동곡선과 이완법을 검증한다. IS 모델에서 구속 조건과 하중을 적용한 FE 예:

$$
\mathbf K_k\mathbf u_k=\mathbf f_k+\int_{\Omega_k}\mathbf B^{\mathsf T}\mathsf C_0\boldsymbol\epsilon^*\,dV,\qquad
\mathbf K_k=\int_{\Omega_k}\mathbf B^{\mathsf T}\mathsf C_0\mathbf B\,dV .
$$

K [N/m], B [m⁻¹], f [N], Ω_k 활성 고체·기판·지지체 부피 [m³], dV [m³]. 층이 추가되면 활성화 참조 형상과 이전 내부변수 계승을 명시한다. 일정 선형 IS의 최종 평형만 풀면 동일 최종 경계·IS에서 순서 정보가 사라질 수 있으므로, 스캔 변경이나 응력 이완은 열경로 모델로 보내는 것이 원칙이다. 상용 솔버 적용 사례 및 평형 근거: Hassila, Malmelöv, Andersson, Hektor, Fisk, Lundbäck, Wiklund (2024), Materials 17(24), 6265, §3.2 https://doi.org/10.3390/ma17246265 ; Ansys https://ansyshelp.ansys.com/public/Views/Secured/corp/v251/en/add_print/add_print_mechanics_solver.html .

### 3.4 Simufact·Simcenter의 실제 업무 순서

Hexagon Simufact Additive 2022 Tutorial은 기계/열기계 보정에서 실측 Z-처짐을 입력하고 등방/방향별 보정을 구별한다. 방향별 반복 시편 평균을 추천하며, 예제는 TiAl6V4, 피크 온도 2400 °C, X방향 캔틸레버 Z변위 2.01 mm, Y방향 1.95 mm, 절단 높이 2.9 mm이다. 이는 매뉴얼 보정 예제의 입력이지 독립 검증 오차나 Ti 합금 일반 공정 창이 아니다. 피크 온도의 측정장치·교정 불확실성: not found. 출처: Hexagon, Simufact Additive 2022 Tutorial, Calibration 및 Example: Calibration – Thermomechanical, p.150, https://documentation-be.hexagon.com/bundle/Simufact_Additive_2022_Introducing_Simufact_Additive/raw/resource/enus/Simufact_Additive_2022_Introducing_Simufact_Additive.pdf . PDF 텍스트 확인, 페이지 이미지 캐시 실패.

Siemens Simcenter 3D의 제품 가이드는 calibration print로 도출한 IS를 열 해석과 결합하는 기능, 구속 해제 전후 변형과 리코터 간섭 예측, 보상 형상 재출력을 안내한다. 실제 작업에서 단순히 최종 변형을 읽는 것이 아니라 support·방향·보상 CAD를 되먹임한다. Siemens, Simcenter 3D for additive manufacturing simulation, solution guide, https://static.sw.cdn.siemens.com/siemens-disw-assets/public/4vEejGiyc1NG2dD796vtNS/en-US/simcenter-3d-for-additive-manufacturing-simulation-sg-77925-d14.pdf ; https://www.siemens.com/en-us/products/simcenter/simulation-test/additive-manufacturing-process-simulation/ . 실측 응력/변위의 공통 시험 오차 및 하드웨어별 시간 수치: not found.

우리 시스템에서는 as-built-on-plate → cooled-on-plate → released(partial/full) → heat-treated 또는 사전에 선언한 실제 작업 순서로 이벤트를 분리한다. release를 실행할 때는 이전 응력·비탄성 변수·기판 강성 상태를 저장한 채 절단된 연결만 제거해 재평형한다. CAD 보상 후보는 다음 빌드 입력의 새 버전이며 이미 만들어진 부품의 상태를 소급 변경하지 않는다. 근거: https://www.iso.org/standard/81779.html ; https://www.siemens.com/en-us/products/simcenter/simulation-test/additive-manufacturing-process-simulation/ .

## 4. 현장에서 얻는 숫자: 보정 오차, 검증 오차, 치수 성능, 속도 구분

### 4.1 실제 상용 제품 활용 사례

| 발행자/연도/매체 | 시험·형상·합금 | 보고된 결과 | 증거의 한계 및 URL |
|---|---|---|---|
| Autodesk (2018), Local Simulation Tutorial 2 | IN625 국소 공정 응답 PRM 생성 | 14코어, 약 1시간 | 전처리 시간만 확인; 부품 계산 speedup, 응력 오차 not found. https://help.autodesk.com/cloudhelp/2018/ENU/NETF-Utility-Simulation/files/GUID-7A9E551D-36B2-4922-8A38-0072EEDB5A23.htm |
| Hexagon (2022), Simufact Tutorial | TiAl6V4 직교 캔틸레버 | 2.01/1.95 mm 입력 | 보정 입력; 독립 예측 오차 및 시간 not found. https://documentation-be.hexagon.com/bundle/Simufact_Additive_2022_Introducing_Simufact_Additive/raw/resource/enus/Simufact_Additive_2022_Introducing_Simufact_Additive.pdf |
| C. Simoneau, SimuTech Group (2019), NAFEMS World Congress, Quebec, NWC_19_361 | EOSINT M280 400 W 시스템, AlSi10Mg. 보정 쿠폰→추가 민감도 시편→특징 형상 시험 | 공개 발표 초록은 초기 보정 형상에서 양호한 일치를 보고 | 최종 검증 정량 오차와 속도 not found; 초록 당시 진행 중. https://www.nafems.org/publications/resource_center/nwc_19_361/ |
| Hexagon·Additive Industries (2024), 기업 보도자료 | 대형 316L 항공 엔진 exhaust mixer, 시뮬레이션과 3D 스캔 기반 보상 결합 | 고객 보고: 과거 자연 변형 3 mm 초과, 시험 제작 1회 이후 표면 공차 ±0.2 mm 달성. 업체는 해당 기술로 표면 profile 98–100% 공차 내 사례 보고 | 순수 모델의 예측오차, 분모 점군 정의, 불확실성 및 내부 응력 not found. 스캔 피드백을 사용한 제작 성과임. https://hexagon.com/company/newsroom/press-releases/2024/hexagon-takes-the-guesswork-out-of-3d-printing-precision-metal-components-with-advanced-compensation-technology |
| Siemens (2018), 보도자료, toolcraft 고객 | NX/Simcenter 해석-보상 workflow의 실물 시험 언급 | 고객의 활용 및 긍정적 평가 | 정량 응력/처짐 오차와 독립 검증 원시 자료 not found. https://press.siemens.com/global/en/pressrelease/siemens-introduces-additive-manufacturing-process-simulation-solution-improve-3d |
| Hexagon, Deutsche Bahn/SLM Solutions 협업 사례, 2022 파일명, 벤더 제작 사례집(파트너 미러) | 316L 철도 부품 약 15×9×3 cm, SLM 280 2.0 Twin, 50 µm, 약 1800층, 보상/무보상 각 2개 | 전체 계산 수 시간, 4부품 제조 약 14시간, 보상한 형상이 더 적은 변형 | CPU/메시, 점별 오차 및 응력 not found. 제작 시간 대비 계산시간이며 full FE 대비 speedup 아님. 발행일 본문 확인 not found. https://enteknograte.com/wp-content/uploads/2022/06/hexagon_mi_case_study_apexgd_dbhinge_a4_2022_en_web.pdf |
| Hexagon/EDAG/voestalpine, LightHinge+ 사례집(파트너 미러, 정확한 발행일 not found) | 자동차 후드 힌지, 거친 voxel mesh로 시작 후 세분화 | 거친 메시 실행 1시간 미만, 이후 finer mesh 검토. 기존 설계 대비 경량화 50% 보고 | 무게 절감은 형상 설계 성과이지 모델 오차 아님. 응력/변위 RMSE와 장비 not found. https://enteknograte.com/wp-content/uploads/2022/06/hexagon_mi_simufact_casestudy_edag_a4_en_screen.pdf |

마지막 두 건은 벤더 자체 작성 사례의 외부 미러로만 열람되어 독립 제3자 평가로 간주하지 않았다. PDF 텍스트는 확인되었으나 페이지 이미지 요청은 캐시 실패하였다. 업체 주장 수치를 구매/승인 조건으로 이용하기 전에 원시 측정자료를 요구하는 것을 권고한다.

### 4.2 상용 솔버의 실측 검증 논문: 산업 실무에 대한 교차 확인

Hassila 등(2024), Materials 17(24), 6265는 Simufact Additive 2022.1의 상용 IS 방식을 사용한 실제 계측 비교이므로 이번에 추가로 채택했다(일반 학술 방법론의 폭넓은 재조사가 아니라 상용 솔버 실무 사례). IN718에 대해 직교 스캔 캔틸레버로 보정하고 bridge 변형 및 wall의 회절 응력과 비교했다. 보고된 0.5 mm voxel 및 계산층은 특정 모델 조건이다. 캔틸레버 끝점 평균 2.8 mm(표준편차 0.13 mm), 2.4 mm(0.073 mm), 각 방향 3개 시험을 사용했으며 보정 수렴 기준은 상대오차 0.5% 미만이었다. 결론은 변형 크기의 전반적 과소예측과 응력장 경향 재현을 함께 보고한다. 즉 보정점의 작은 잔차가 다른 형상의 응력 정확도 보장을 뜻하지 않는다. 정량 bridge/벽의 stress RMSE·독립 displacement RMSE·벽시계 시간: 이번 확인 범위에서 not found. 해당 연구는 원시 데이터 요청 제공 방식이므로 공개 raw A/B fixture로 등록할 수 없다. 원문: Carl-Johan Hassila, Andreas Malmelöv, Carl Andersson, Johan Hektor, Martin Fisk, Andreas Lundbäck, Urban Wiklund (2024), Materials 17(24), 6265, https://doi.org/10.3390/ma17246265 ; 공개 인덱스 https://pubmed.ncbi.nlm.nih.gov/39769864/ ; 본문 검색 텍스트 https://pmc.ncbi.nlm.nih.gov/articles/PMC11678364/ . 원문 페이지 직접 재열람은 429/캡차 오류가 있었으므로 확인된 검색 텍스트와 초록만 이용하였다.

추가 비교 검색에서 Simufact Additive를 사용한 구강 스텐트의 제작·보정 사례를 발견했다. *The Influence of PBF-LB/M Part Forming Angle and Support Structure Parameters on the Distortion of Oral Stent*, Materials 18(19), 4588 (2025)에는 보정 캔틸레버 실측 4.211 mm 대 계산 4.294 mm(차이 0.083 mm), 출력 변경 캔틸레버 실측 4.62 mm 대 계산 4.57 mm(차이 0.05 mm)가 보고되어 있다. 각 집단 3개 시편. 실측 평균 대비 절대 상대 차이는 각각 1.97%, 1.08%(이 보고서에서 계산). 단, 이것은 같은 종류 쿠폰의 출력 변경 시험이지 다른 형상 내부 응력 검증이 아니다. 스텐트 제품의 독립 응력 오차 및 속도, 교정 불확실성 및 저자명은 이번에 확인한 공개 검색 텍스트에서 not found. 논문 URL: https://www.mdpi.com/1996-1944/18/19/4588 . 본 건은 추가 탐색 증거로만 사용하며 채택 기준의 수치 근거로 승격하지 않는다.

### 4.3 숫자를 오독하지 않도록 성과 지표를 구별 [제안]

$$
e_{\rm cal}=\frac{|\hat\delta_A-\delta_A|}{|\delta_A|}\times100\%,\quad
e_{{\rm blind},i}=\hat y_{B,i}-y_{B,i},\quad
\mathrm{Yield}_{\rm surf}=\frac{\#\{i:|d_i|\leq T_{\rm drawing,i}\}}{N_{\rm valid}}\times100\%.
$$

A: 보정 시편, B: 보정에 사용하지 않은 형상, δ [mm], y [MPa, µε 또는 mm], d_i: 실제 표면-설계 편차 [mm], T_drawing [mm], N_valid: 사전 지정 검사 영역의 유효 점수. δ_A가 0에 가까운 경우 상대오차 대신 절대오차를 사용. 점군 pass fraction의 분모와 표면 면적 가중은 사전 결정하며 점들이 독립적인 생산 부품 개수라는 뜻이 아니다. 98% 표면 공차 내는 98% 부품 양품률, 응력 적합률 또는 98% 예측 정확도가 아니다. 출처의 구분 근거: https://hexagon.com/company/newsroom/press-releases/2024/hexagon-takes-the-guesswork-out-of-3d-printing-precision-metal-components-with-advanced-compensation-technology ; https://www.nafems.org/publications/resource_center/nwc_19_361/ ; https://www.iso.org/standard/70137.html .

$$
t_{\rm amortized}=t_{\rm online}+\frac{t_{\rm local}+t_{\rm calibration}}{N_{\rm reuse}},\qquad
S_{\rm solve}=\frac{t_{\rm fullFE}}{t_{\rm reducedFE}} .
$$

t [s] 모두 정의한 벽시계 시간이며 t_calibration은 따로 기계 시험 경과시간, 엔지니어 시간, 계산시간으로 기록하여 비교 가능할 때만 합산한다. N_reuse는 동일 카드를 실제 재사용한 해석 건수, fullFE와 reducedFE는 동일 하드웨어 및 출력 목표를 갖춰야 한다. 위 식에서 예를 들어 PRM 1시간을 10번 재사용하면 PRM의 배부 시간은 360 s/건(본 계산 예시)이다. 실제 제품 처리시간과 독립적인 비용 장부 제안이다. 근거: https://help.autodesk.com/cloudhelp/2018/ENU/NETF-Utility-Simulation/files/GUID-7A9E551D-36B2-4922-8A38-0072EEDB5A23.htm .

이번 산업 공개 자료에서 공통 데이터·동일 형상·합금·하드웨어로 상용 축약 솔버들 모두의 **응력·탄성변형률·처짐 오차와 speedup을 함께** 제공한 시험: not found. 따라서 제품별 순위나 보편적 10배/100배 속도 보증을 만들지 않는다. 실제 제조시간과 시뮬레이션 벽시계 시간의 비율은 solver speedup이 아니다.

## 5. 계측 실무: 응력과 strain과 형상 검증의 경계를 분리한다

| 방법/발행자 | 관측량 | 현장 적용 및 제한 | 출처 |
|---|---|---|---|
| CMM/3D 스캔; ISO/ASTM 52902:2023 | 지정 datum 기준 거리, 기하 특성 [mm] | 치수 검증; 내부 응력 직접 측정 아님 | https://www.iso.org/standard/79683.html?browse=tc |
| 중성자 회절; ISO 21432:2019 | 결정격자 탄성변형률에서 응력 유도 | 기준 무응력 격자, 회절면, 시편방향, gauge volume, 계측 교정·불확실성을 요구하는 절차적 근거 | https://www.iso.org/standard/75266.html |
| XRD; Fitzpatrick, Fry, Holdway, Kandil, Shackleton, Suominen (2005), NPL Measurement Good Practice Guide 52 | 회절에 의한 strain 및 stress 유도 | 표면/측정 조건과 분석 선택, 기록 및 불확실성 지침; 2005년 당시의 규격 부재 문구를 현재 상황으로 일반화하지 않음 | https://eprintspublications.npl.co.uk/2391/ |
| 홀 드릴링; ASTM E837-25, ASTM International | 표면 근처 in-plane 잔류응력 [MPa], 이완 strain | 등방 선형 탄성, 구멍 지름 내 큰 응력 변화가 없는 영역의 방법. 공개 범위의 약 0.8×항복응력은 시험법 사용 한계이고 모델 합격선이 아님; 깊은 내부 측정 부적합 | https://store.astm.org/e0837-25.html |
| contour method; AM-Bench 2022, UC Davis/Hill Engineering 참여 | 절단 단면의 잔류응력 | 절단/변형으로부터 역산하는 별도 검사이며 회절 strain과 동일 원시량이 아님; 실제 원시 파일·불확실성은 별도 확보 | https://catalog.data.gov/dataset/am-bench-2022-residual-elastic-strain-residual-stress-and-part-deflection-measurements-for |

홀 드릴링은 생산부품을 훼손할 수 있어 expendable 쿠폰 또는 승인된 위치에서만 계획한다. 실제 계약에 적용할 ASTM 판(공개 페이지에 후속 editorial version이 표시될 수 있음)과 조항 전문은 별도 확인한다. https://store.astm.org/e0837-25.html .

계측 모델의 최소 수식(일반 탄성식과 좌표 대응에 대한 자체 구현):

$$
\epsilon^{e}_{hkl}=\frac{d_{hkl}-d^0_{hkl}}{d^0_{hkl}},\qquad
\hat\epsilon_{i,\mathbf n}=\frac{\int_{V_i}w_i(\mathbf x)\,\mathbf n^{\mathsf T}\boldsymbol\epsilon^e(\mathbf x)\mathbf n\,dV}{\int_{V_i}w_i(\mathbf x)\,dV}.
$$

d, d0 [같은 길이 단위]는 측정/무응력 격자 간격, hkl 회절면, n 단위벡터 [-], V_i [m³] 측정체적, w_i [-] 계측 가중, ε [-] (µε=10^6ε). 점 응력 극값과 gauge-volume 평균을 비교하지 않는다. 재료의 회절탄성상수/방향별 무응력 기준이 다를 수 있으므로 실험의 측정 변환을 따르는 것이 우선이다. 출처: ISO 21432:2019 https://www.iso.org/standard/75266.html ; NPL GPG52 https://eprintspublications.npl.co.uk/2391/ .

등방 탄성체의 제한적 구성식 예:

$$
\sigma_{xx}=\frac{E}{(1+\nu)(1-2\nu)}[(1-\nu)\epsilon^e_{xx}+\nu(\epsilon^e_{yy}+\epsilon^e_{zz})].
$$

E [Pa], ν [-], σ [Pa]. XX와 ZZ 두 탄성변형률만으로 일반적인 3축 응력은 결정되지 않는다. E, ν, ε_yy 또는 검증된 평면응력/평면변형 조건 없이 이를 응력 실측으로 변환하지 않는다. 이는 구성식의 식별성 제약이며 공식 RS 과제 자체도 2개 strain 성분을 요구한다. https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems .

형상 측정은 절단 후 변위장의 특정 feature와 기준 datum 사이의 거리로 대응한다.

$$
\delta_i=\mathbf n_i\cdot(\mathbf x_{\rm ridge,i}-\mathbf x_{\rm datum,i})-D_{i,0}.
$$

n_i는 datum 법선, x [mm]는 실측 또는 시뮬레이션에서 동일하게 정의한 feature 위치, D_i,0 [mm]는 비교를 위한 초기 기준거리(실제 공식 측정 정의에 따라 적용 여부 결정). 이는 일반적인 상대변위 연산자 예시이다. NIST PD의 특정 datum 및 중심 위치를 그대로 따라야 한다. https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems .

## 6. 공개 AM-Bench 2022: 현장용 수락 시험 데이터 패키지로 쓰는 방법

사용자가 준 세 URL을 직접 열어 확인했다. NIST 공식 challenge 및 Data.gov 카탈로그는 접근 가능했다. 공식 파일 다운로드 목록은 확인했으나 일부 README 직접 접근과 원시 파일 검사는 실패/미실행이다. 파일의 존재를 카탈로그에서 확인하는 것과 모든 파일의 바이트·수치·해시를 검증하는 일을 구분한다.

| 공개 위치 | 운영 용도 | URL |
|---|---|---|
| NIST 직접 데이터 링크와 인용 안내 | 원본 DOI와 데이터셋 버전 찾기 | https://www.nist.gov/ambench/direct-am-bench-data-links-and-referencing-guidance |
| AM-Bench 2022 challenge/measurement 결과 | 과제 및 정답의 공식 인덱스 | https://www.nist.gov/ambench/am-bench-2022-challenge-problems-and-measurement-results |
| AMB2022-01 상세 정의 | 형상·가공 조건·측정 장치·위치·제출 형식 | https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems |
| NIST 3D build modeling challenge description data | CAD/스캔/열전대/제출양식 입력 패키지 | https://doi.org/10.18434/mds2-2607 |
| NIST RS/PD 공개 측정 데이터셋 | 독립 참조값 | https://doi.org/10.18434/mds2-2711 |
| Data.gov RS/PD 카탈로그 | NIST의 공개 측정 자료 설명 및 다운로드 링크(이번 접근에서 27 리소스 표시) | https://catalog.data.gov/dataset/am-bench-2022-residual-elastic-strain-residual-stress-and-part-deflection-measurements-for |

기존 X045 일반 보고서의 파일 인덱스를 실무 수락용 fixture manifest로 연결한다. 아래 개별 URL은 기존 보고서 및 공식 카탈로그/과제 링크에 기초한 경로로, 이번 조사에서 개별 파일 해시는 확보하지 않았다. 특히 README는 이번 재열람 실패로 명시한다.

| 파일/역할 | 직접 URL | 검수해야 할 항목 |
|---|---|---|
| 입력 README | https://data.nist.gov/od/ds/mds2-2607/2607_README.txt | 재열람 실패; 내용/버전 검수 필요 |
| CAD STEP | https://data.nist.gov/od/ds/ark:/88434/mds2-2607/CAD_Geometry/AMB2022-01-AMMT-PartCAD.STEP | 단위, 12개 leg, 지지체, 기준 좌표 |
| XYPT 계획/기록 HDF5 | https://data.nist.gov/od/ds/ark:/88434/mds2-2607/Scan_Strategy/AMB2022-01-AMMT-XYPT_v1.h5 | 시간, 위치, 레이저, 레시피 및 레이어 |
| B7 열전대 | https://data.nist.gov/od/ds/ark:/88434/mds2-2607/Thermocouples/AMB2022-01-AMMT-B7-Thermocouple.csv | 시간 원점, 센서 위치, 온도 단위 |
| RS 제출 양식 | https://data.nist.gov/od/ds/ark:/88434/mds2-2607/ChallengeSubmissionTemplates/CHAL-AMB2022-01-RS%20submission%20template.csv | 좌표, XX/ZZ, 제외 마스크 |
| 정답 README | https://data.nist.gov/od/ds/mds2-2711/2711_README.txt | 재열람 실패 |
| 정답 설명 및 PD 표 | https://data.nist.gov/od/ds/mds2-2711/AMB2022-01-RS-PD%20measurement%20results_v1.1.pdf | 부분 절단 상태, datum, 단위, 측정 불확실성 |
| RS EDD V2 텍스트 | https://data.nist.gov/od/ds/ark:/88434/mds2-2711/Solution%20data%20for%20CHAL-AMB2022-01-RS_v1.0/AMB22_EDD_results_V2.txt | gauge-volume strain, 열/헤더 확인 |
| RS EDD V2 XLSX | https://data.nist.gov/od/ds/ark:/88434/mds2-2711/Solution%20data%20for%20CHAL-AMB2022-01-RS_v1.0/AMB22_EDD_results_V2.xlsx | 위 텍스트와 행 대응 |
| 전체 독립 응력 및 불확실성 원시 수치 파일 | not found (중성자/contour 계측 수행과 파일 확보는 다름) | 확보 후 해시 및 측정 지원체적 기록 |

공식 과제 §4.2.1 RS는 AMB2022-718-AMMT-B7-P3의 CHESS 회절자료이며 2248개 측정 위치(모든 유효 점수가 아님), 중간 평면 Y=2.5 mm, XX 및 ZZ 탄성변형률의 체적평균이 대상이다. L10 중공 구간의 제외 표시를 유지한다. §4.2.2 PD는 열처리하지 않은 bridge를 부분 분리한 상태, 6개 ridge 중심 및 datum 법선에 대한 변형이다. 공식 평가는 더 긴 비지지 부분에 가중치를 주는 RMS 방식이다. 공식 가중치 수치 및 정규화는 이미지 수식을 직접 확인하지 못하여 not found. 출처: https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems . TAM과 SCR은 열 입력의 보조 검증으로 사용할 수 있으나 전체 응력의 자동 검증이 아니다. https://www.nist.gov/ambench/am-bench-2022-challenge-problems-and-measurement-results .

실무상 새로운 근거: NIST의 AM-Bench 홈페이지는 2028년부터 산업과 협력한 실제 부품 중심의 higher-TRL 시험으로 범위를 확장할 계획을 설명한다(2026-11-28 확인). 즉 단순 시험편으로 성공한 코드의 실제 부품 전이를 독립적으로 평가하려는 방향과 일치한다. 미래 시험 자료가 이미 공개되었다는 뜻은 아니다. NIST https://www.nist.gov/ambench ; 참가자 블라인드 제출 안내 https://www.nist.gov/ambench/how-get-involved ; 산업 및 솔버 회사의 검증 활용 https://www.nist.gov/ambench/customers-beneficiaries .

**판정:** AMB2022-01 내부의 서로 다른 시편 ID는 nominal CAD가 같은 경우 반복 제작/계측 검증이다. 새로운 CAD에 대한 transfer test는 아니다. 2022 공개 RS+PD 자료를 공정 기준 문제로 먼저 사용하되, 실제로 다른 IN718 형상에서 응력+변위의 완전한 공개 독립 시편 및 측정 불확실성: not found. 따라서 geometry-transfer 인증은 별도 시험을 확보할 때까지 보류한다.

## 7. 현장 적격성에 맞춘 A 보정 → B 블라인드 → 기각 계약

### 7.1 A와 B는 무엇이어야 하는가

Ansys 2025 R1 Calibration Guide는 실제 제품 반복 제작보다 대표 특징의 간이 보정 형상 선택을 권하고, 표면 거칠기 대비 충분히 큰 변형을 확보할 것을 권고한다. 예를 들어 거칠기 20 µm라면 약 200 µm 이상 변형을 겨냥하라는 rule of thumb이다. 이는 신호 품질 설계 예시이지 검사 허용오차가 아니다. 보정에 on-plate 측정을 우선 검토하면 절단 과정의 추가 변수를 줄일 수 있다. 출처: https://ansyshelp.ansys.com/public/Views/Secured/corp/v251/en/add_cal/add_cal_geometry.html ; Ansys 2025 R1 Calibration Guide p.8–9 https://ansyshelp.ansys.com/public/Views/Secured/corp/v251/en/pdf/Additive_Print_and_Science_Calibration_Guide.pdf (텍스트 확인, 페이지 이미지 캐시 실패).

우리의 시험 계약 [제안]:

| 구분 | 설계/데이터 | 허용되는 활동 |
|---|---|---|
| A1, 한 시편 보정 | 동일 머신/분말/레시피의 대표 IN718 bridge 또는 직교 특징을 함께 갖는 시편, as-built 온도·절단 전후 CMM·응력 계측 | 열·경계 계수를 우선 제한하고 식별 가능한 최소 IS 계수만 보정. 단일 변위로 모든 텐서를 맞추지 않음 |
| A 반복군(권장, A1 이후) | 서로 다른 방향/plate 위치에 같은 보정 쿠폰을 반복 | 반복성·위치 영향 및 불확실성 추정; B의 정답 사용 금지 |
| B0, 공개 회귀 | AMB2022-01 B7-P3 RS, PD 부분 절단에 대한 보정 미사용 실측 | 공개 benchmark 재현. A1과 같은 nominal CAD이면 geometry transfer라고 부르지 않음 |
| B1, 필수 새 CAD | 동일 자격 레시피로 얇은 벽/다른 다리 두께·강성/오버행을 갖는 새로운 IN718 형상 | 계산 동결 후 독립 CMM 및 회절/contour stress 공개. 재보정 금지 |
| C, 확대 | 새로운 분말 lot/다른 장비/레이저/레시피/합금 | 별도 범위 확장 실험. B1 통과로 자동 승인되지 않음 |

근거: https://www.nafems.org/publications/resource_center/nwc_19_361/ ; https://www.iso.org/standard/79683.html?browse=tc ; https://www.iso.org/standard/81178.html ; https://www.nist.gov/ambench/how-get-involved . 실제 A1 제작·B1 실행 및 정답 파일: not found / 미실행.

### 7.2 보정과 식별성

온도 자료로 흡수율 및 경계 계수의 범위를 제한하고, 그 이후 응력/변위 계수를 보정한다. 예를 들어 선형성이 검증된 조건에서 ε*=s ε*0라면 여러 관측의 weighted least squares 추정은

$$
s_A=\frac{\sum_{i\in A}w_i d_{0,i} d_{m,i}}{\sum_{i\in A}w_i d_{0,i}^2},\qquad w_i=1/u_{m,i}^2 .
$$

d0,i: baseline 모델과 동일 datum에서의 변위 [mm], d_m,i [mm]: 실측, u_m,i [mm]: 표준 불확실성, w_i [mm⁻²], s [-]. 분모가 0 또는 수치적으로 불안정하면 보정 보류. 독립 Gaussian 오차 가정 및 동일 선형 조건에서의 최소제곱 예이다. 상관 계측이면 공분산 가중, 실제 모델이 비선형이면 직접 최적화 및 수렴 평가가 필요하다. 스캔 평행/수직/적층 성분을 함께 풀 때는 관측 민감도 Jacobian의 rank/특이값을 확인하고 미식별 계수는 고정하거나 별도 시편을 추가한다. 근거: vendor 보정 승수 https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/add_print/add_print_SSF.html ; Autodesk의 선형 스케일링 예 https://help.autodesk.com/cloudhelp/2022/ENU/NETF-Utility-Simulation/files/GUID-9C3C7F7D-5BB7-481F-8BFC-3B988627E9D7.htm .

### 7.3 사전 선언된 오류·계측 불확실성·수락 규칙

제품의 도면 공차와 모델 검증 공차는 다른 변수로 기록한다. ISO 14253-1:2017은 불확실성을 고려한 기하 제품 및 계측기 적합성 의사결정 규칙이며 ASME V&V 10은 계산 고체역학 신뢰성 평가 지침이다. 이 두 규격을 참고하여 모델과 측정값의 차이에 대해 아래 **자체 검증 계약**을 정한다. ISO 공식 허용오차라고 부르지 않는다. JCGM 106:2012도 측정 불확실성과 수락 결정의 관계를 설명한다. https://www.iso.org/standard/70137.html ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

$$
e_{mi}=\hat y_{mi}-y_{mi},\quad
\mathrm{RMSE}_m=\sqrt{\frac{1}{N_m}\sum_{i=1}^{N_m}e_{mi}^2},\quad
b_m=\frac{1}{N_m}\sum_{i=1}^{N_m}e_{mi},\quad
E_{\max,m}=\max_i |e_{mi}|.
$$

m: 응력 성분/경로, 탄성변형률 성분, PD 등의 분리된 관측 그룹; N_m: 사전 마스크 내 유효 측정-예측 대응 개수; e, b, RMSE 및 E_max의 단위는 각각 MPa, µε 또는 mm. 상대오차가 필요하면 고정된 물리 기준값으로 정규화하고 0에 가까운 stress/δ로 나누지 않는다. coverage_m=N_valid/N_required, 공식 제외 위치는 required에서 사전 제거. 불리한 점을 사후에 삭제하지 않는다.

$$
u_{c,i}^2=u_{m,i}^2+u_{reg,i}^2+u_{num,i}^2+u_{param,i}^2,\qquad U_i=k_cu_{c,i}.
$$

모든 u와 U는 해당 관측 단위, k_c는 coverage factor [-]. 독립 성분 가정이며 상관이 있을 때는 공분산을 추가한다. 실제 잔차로부터 추정한 모델 불일치를 U에 무제한 넣어서 부정확한 모델을 통과시키지 않는다. 계측 불확실성, 위치 정합, 수치 및 입력 파라미터 불확실성을 별도 보고하고 최대 허용 불확실성을 사전 정한다. 근거: NIST TN 1297 §5 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; ISO 21432 https://www.iso.org/standard/75266.html ; JCGM 106 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

점별 guard band 제안: |e_i|+U_i≤τ_i이면 PASS, max(0,|e_i|−U_i)>τ_i이면 FAIL, 나머지는 HOLD. τ_i는 모델 오차 허용값이다. RMSE 그룹에도 같은 원리로

$$
R_{\pm}=\sqrt{\frac1{N_m}\sum_i a_{\pm,i}^2},\quad a_{+,i}=|e_i|+U_i,\quad a_{-,i}=\max(0,|e_i|-U_i)
$$

를 정의하여 R_+≤τ_R이면 PASS, R_->τ_R이면 FAIL, 나머지 HOLD. 이는 점별 구간 기반 보수적 규칙이며 동시 신뢰수준의 통계적 증명은 아니다. stress와 displacement 둘 다 독립적으로 통과해야 한다. 모델 검증을 위한 이러한 guard band는 위 표준의 취지를 참고해 만든 규칙이며 해당 표준의 정확한 규정식이라고 주장하지 않는다.

예시로 기존 X045 일반 보고서가 제안한 기준을 그대로 계승하고 산업 규격값이 아닌 프로젝트 가설로 재표기한다. 새 수치를 벤더 예제에서 유도했다고 주장하지 않는다.

| 검증 관측 | 첫 제안 허용오차 | 추가 적용 조건 |
|---|---|---|
| B1 독립 응력 성분·경로 | RMSE 100 MPa 이하, 사전 지정 중요점 최대 150 MPa 이하 | 실제 응력 계측 U, 위치 및 방법 적합성; strain만 있으면 HOLD |
| B1 elastic strain XX/ZZ | 성분별 RMSE 250 µε 이하, bias 절대값 150 µε 이하 | 회절 gauge volume, 기준 격자 및 성분별 U |
| B1 처짐 및 B0 PD | RMSE 0.05 mm 이하, 지정점 최대 0.10 mm 이하 | datum 상대 변위, 부분 절단/전 제거 상태 구별 |
| 수치 수렴 | 두 메시/묶음층/시간 해상도의 변화가 해당 τ의 20% 이하 | 모델 불일치와 분리 |
| 측정 대응 | 필수 관측/필수 점 100%; 예외 마스크 사전 선언 | 데이터 부족 시 HOLD; B1의 미실측을 성공으로 세지 않음 |

수치 출처: 프로젝트 내 기존 보고서의 제안 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X045/webgpt.md ; 외부 기준의 근거는 수치가 아닌 검증/계측 절차 https://www.iso.org/standard/70137.html ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 . 실제 제품 공차와 위험도·계측 가능성에 따라 승인자가 확정해야 한다. 예시: stress τ=100 MPa, 잔차 90 MPa, U=20 MPa면 PASS가 아니라 HOLD; 잔차 130 MPa, U=20 MPa면 하계 110 MPa로 FAIL. 모두 계산 예시이며 실험 결과 아님.

### 7.4 범위 이탈 조건

| 이탈 요인 | 자동 처리 권고 | 근거 |
|---|---|---|
| 새 합금 또는 새 P/v/해치/물리층/광학계 | 응답카드 불일치 → 재특성화/보정/검증 | https://help.autodesk.com/cloudhelp/2017/ENU/NETF-Utility-Simulation/files/GUID-298D967C-2955-4BA4-B760-86BC9873C3AD.htm ; https://www.iso.org/standard/81178.html |
| 스캔 방향 정렬, 급격한 방향 전환·재가열 | 일정 등방 IS의 사용 제한, 방향·열 이력 모델 | https://ansyshelp.ansys.com/public/Views/Secured/corp/v251/en/add_print/add_print_scan_pattern_strain.html ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/add_print/add_print_thermal_strain.html |
| 얇은 벽/지지대/새 형상, 구속 변화 및 리코터 간섭 | 기하·접촉 또는 파손 모델 검토, 독립 B1 시험 | https://ansyshelp.ansys.com/public/Views/Secured/corp/v251/en/add_cal/add_cal_geometry.html ; https://www.siemens.com/en-us/products/simcenter/simulation-test/additive-manufacturing-process-simulation/ |
| 고온 이완·열처리·HIP | 열처리 모델에 별도 물성·실측 없으면 결과 보류 | https://help.autodesk.com/cloudhelp/2023/ENU/NETF-Utility-Simulation/files/GUID-01E990FD-F52B-4D52-8DCE-10EBCD47ED70.htm ; https://www.iso.org/standard/81779.html |
| 용융/밀도/열처리 상태 불명 | 축약 모델에 정상 융합 가정 flag; 결함 모델 미검증 시 적용 금지 | https://help.autodesk.com/cloudhelp/2021/ENU/NETF-Utility-Simulation/files/GUID-A2EC0DBD-39C8-452E-8DCB-7A3723A39E5C.htm |
| 홀 드릴링의 깊이/재료 선형 조건 위반 | 해당 계측치로 깊은 내부 응력을 승인하지 않음 | https://store.astm.org/e0837-25.html |
| 새 계측 기준/형상 정합의 U 미상 | 검증 보류 | https://www.iso.org/standard/75266.html ; https://www.iso.org/standard/70137.html |

보편적인 두께·온도·레이저 출력에 대한 IS 모델 실패 경계의 단일 수치표: not found. 구체적 레시피 카드의 정의역과 실측 오차에 의해 제한하는 것이 실무적으로 안전하다.

## 8. 공통 물리 엔진에 반영할 생산형 모델 구성

### 8.1 적격성 레지스트리와 상태 소유권 [제안]

기존 엔진은 외부 솔버 연계 및 저장·복원 능력을 갖추는 방향으로 개발 중이므로, 이번 모델도 엔진 전체를 특정 벤더에 종속시키지 않고 공정 어댑터와 응답 라이브러리를 분리한다. 다음은 새 제안 데이터 레코드이다.

| 객체 | 소유 데이터 |
|---|---|
| QualifiedRecipe | machine ID, software version, powder ID/lot class, process params, calibrated optical profile, approved layer thickness, support class, valid envelope, approver |
| ResponseCard | material and temperature property hashes, calibration A, response tensor/thermal table, solver version, generation CPU/time, valid Tmin/Tmax and geometry envelope, uncertainty, validation statuses |
| LayerEvent | plan timestamp, executed timestamp, laser IDs, activation masks, exposed region, energy/gas meters, prior state hash, heat/strain/history update |
| PartState | active FE mesh/coordinate frame, T, ε*, εp, u, σ, support connections, clamp, cut state, latent variables, applied-response IDs |
| InspectionEvent | state on-plate/cut/heat-treated, datum and CMM, strain/stress gauge mapping, raw data URI, calibration, uncertainty and timestamp |
| ValidationRecord | A/B geometry hashes, measurement hashes, pre-registered τ, prediction hash, eligible point mask, metric groups, PASS/FAIL/HOLD |
| ApprovalRecord | intended use, eligible outputs (screening / displacement / elastic strain / stress), validated domain, reviewer and scope |

관련 표준 범위: ISO/ASTM 52953 https://www.iso.org/standard/84117.html ; 52951 https://www.iso.org/standard/76828.html ; 52945 https://www.iso.org/standard/81178.html ; V&V10 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 .

### 8.2 실행 단계와 성능 검증

1. 사전 단계에서 CAD·지지대·기판 역할 확인, 레시피 선택, 물성/응답카드 정의역 확인. 적격 상태가 없는 경우 exploratory라는 별도 상태 표시.
2. 물리층마다 열원/도포 시간 로그를 읽고 열 네트워크 업데이트, 활성화 및 strain/stress 갱신. 실제 레이저 이동의 substep은 공장 DES의 event tick과 분리한다. 여러 물리층을 계산층으로 합치더라도 시간/입력/에너지를 삭제하지 않는다.
3. 조대층 해석은 작은 다리, 얇은 벽, 지지대 및 절단부를 소거하지 않는지 검사. 메시/층묶음 수렴 평가에 통과하지 못하면 추가 세분화한다.
4. 기판 제거 이벤트의 절단 연결만 제거한 뒤 재평형. 열처리는 실제 공정 순서에 따라 별도 열-이완 모델 적용. 동일 checkpoint 복원 시 동일 내부변수와 응답 적용 횟수로 이어서 실행한다.
5. 검사 연산자가 모델 예측을 동일 datum, volume, 관측성분으로 변환한다. 검증이 필요한 모드에서 관측량 없는 채로 PASS를 반환하지 않는다.
6. 승인된 레시피만 운영 최적화 후보에 노출한다. 새 설정은 후보를 생성하고 비용 및 품질을 추정하되 재적격성 상태 표시; 모델이 통과했어도 제품 자체의 검사를 대신하지 않는다.

근거: https://help.autodesk.com/cloudhelp/2024/ENU/NETF-Utility-Simulation/files/GUID-8EAAA6FD-2EB2-4739-B22B-C6A80EFBA73D.htm ; https://help.autodesk.com/cloudhelp/2025/ENU/NETF-Utility-Simulation/files/GUID-C39FF72B-CCA9-4D78-BFC1-4350F4C45D28.htm ; https://www.iso.org/standard/81178.html ; https://www.iso.org/standard/81779.html .

회귀 시험에는 ① 레이저 q_L 적분과 absorbed-energy ledger 일치, ② 자유 균일 수축에서 σ=0, 구속 수축에서 반력 발생, ③ 절단 전후 힘/모멘트 평형, ④ 활성화 상태 저장/복원 동등성, ⑤ 원시 데이터 좌표 정합, ⑥ A/B 데이터 유출 차단, ⑦ 응력/strain/변위 판정 독립성, ⑧ cold/warm wall time과 PRM 생성 비용 별도 기록을 넣는다. 이는 방정식과 실무 절차를 반영한 자체 테스트다. 구현 및 통과 측정은 이번 조사의 수행범위가 아니므로 not found/미실행.

### 8.3 실무와 학술 모델 간의 차이, 승인 상태

| 관점 | 학술 연구에서 흔히 평가하는 질문(기존 조사) | 현장 관점의 추가 요구 |
|---|---|---|
| 모델 선택 | IS/MIS와 열탄소성의 정확도/속도 | 실제 공정 recipe와 parameter card의 승인 범위, 버전, 보정 비용 |
| 열 입력 | 이동 열원, 열전도, strain | 명령 광출력과 독립 교정, 실제 소비전력 분리, 불확실성 |
| 형상 | 이상적 쿠폰, 특정 브리지 | 지지체/고정/다중 부품, CMM datum, 절단 순서, 공차 |
| 응력 | 특정 연구 시편의 stress map | 실제 검사법의 적용범위, 재료 방향, gauge-volume, U |
| 평가 | 논문별 RMSE/최대오차 | 사전 판정계약, A/B 홀드아웃, 도면 공차와 모델 허용오차 구분 |
| 배포 | 알고리즘의 재현 | 적격성 및 변경 관리, 기록·감사·예측의 사용 승인 |

근거: 기존 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X045/webgpt.md ; https://www.iso.org/standard/81178.html ; https://www.iso.org/standard/84117.html ; https://www.iso.org/standard/76828.html ; https://www.iso.org/standard/70137.html . 이 표는 모든 논문/업체를 일반화한 통계가 아니라 두 시각 사이의 설계 차이를 정리한 것이다.

## 9. 남은 증거 공백 및 이번 조사의 한계

- 표준은 공개 초록·발행판을 기반으로 해석했다. 유료 전문 조항에 대한 적합성 인증 또는 법적 적용 검토는 하지 않았다. SEMI, VDI, VDA, IEC의 특정 LPBF 잔류응력 보편 허용값은 not found.
- Ansys, Simufact, Autodesk, Siemens의 내부 응답 계수·완전 알고리즘, 상용 라이선스 실행, 동일 조건의 solver 비교 시험, 생산 현장 불량률·독립 stress RMSE 및 속도 벤치마크는 not found 또는 미실행. 공개 수치의 종류를 구분했다.
- EOS 및 일부 벤더 PDF는 텍스트가 확인되었지만 페이지 이미지 캡처가 캐시 실패하였다. NIST README 재열람도 실패했으며 개별 측정 파일의 다운로드/해시/값 검산을 완료하지 않았다. 일부 논문 직접 열람은 429/캡차 오류가 있었고 검색에 노출된 본문/초록만 사용했다.
- Hassila 등 사례는 상용 solver 기반 실제 시험이라는 이유로 사용하였지만 raw 데이터는 공개 다운로드 불가(요청 필요); 추가 구강 스텐트 사례는 저자와 완전 오차표 미확보이므로 낮은 증거 등급으로 제한했다.
- 신규 A/B의 제조·측정·블라인드 모델 실행 및 실제 오차는 미실행이다. 따라서 현재 실제 승인 상태는 HOLD. 보정 승수 기본값, 튜토리얼 수치, 사례 치수 성과는 새 엔진의 실측 결과로 승격하지 않는다.
- 내부 허용오차/guard band/카드 구성/시험 우선순위는 발주자나 사용자가 수치로 지정하지 않았으므로 기존 일반 조사 제안과 산업 절차를 근거로 자체 제안했다. 최종 허용오차는 제품 위험도/용도와 검사능력에 따라 승인되어야 한다.

## 10. 이 시각이 우리 경우에 추가하는 변화 — 최종 권고와 출처 매핑

| 권고 | 현장 실무 시각에서 바뀌는 우리 설계 | 출처 URL |
|---|---|---|
| P01 | 장비+레시피+분말 적격성 key를 모델 선택의 선행 조건으로 사용; 변경 시 탐색과 생산승인 분리 | https://www.iso.org/standard/81178.html ; https://www.iso.org/standard/79527.html ; https://www.iso.org/standard/73565.html |
| P02 | 광출력·실제 흡수 열·전기 계량·가스 및 물리층 로그 분리, 물성 출처 저장 | https://help.autodesk.com/cloudhelp/2018/ENU/NETF-Utility-Simulation/files/GUID-BCADC1BB-95E9-4FEE-801A-CC476054C7D9.htm ; https://help.autodesk.com/cloudhelp/2023/ENU/NETF-Utility-Simulation/files/GUID-01E990FD-F52B-4D52-8DCE-10EBCD47ED70.htm |
| P03 | 고정 IS→방향별 IS→열경로 모델, 기본값을 재료 물성으로 오인하지 않음 | https://ansyshelp.ansys.com/public/Views/Secured/corp/v251/en/add_print/add_print_mechanics_solver.html ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v251/en/add_ag/def_build_settings_wowiz.html |
| P04 | 국소 열원 특성화 결과의 응답카드 캐시, precompute 비용 별도 | https://help.autodesk.com/cloudhelp/2017/ENU/NETF-Utility-Simulation/files/GUID-298D967C-2955-4BA4-B760-86BC9873C3AD.htm ; https://help.autodesk.com/cloudhelp/2018/ENU/NETF-Utility-Simulation/files/GUID-7A9E551D-36B2-4922-8A38-0072EEDB5A23.htm |
| P05 | 제조사 공칭 생산성은 레시피별로 입력하고 전체 takt/변형 계수로 오인하지 않음 | https://www.eos.info/var/assets/05-datasheet-images/Assets_MDS_Metal/EOS_NickelAlloy_IN718/Material_DataSheet_EOS_NickelAlloy_IN718_en.pdf |
| P06 | 대표 쿠폰 실측 보정과 실제 다른 CAD의 블라인드 평가를 별도 | https://www.nafems.org/publications/resource_center/nwc_19_361/ ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v251/en/add_cal/add_cal_geometry.html ; https://doi.org/10.3390/ma17246265 |
| P07 | 지지대/절단/열처리 단계의 상태 및 변형 보상 CAD 버전 관리 | https://www.iso.org/standard/81779.html ; https://www.siemens.com/en-us/products/simcenter/simulation-test/additive-manufacturing-process-simulation/ |
| P08 | 3D 스캔 보상을 순수 모델 예측 성공과 구분; 생산 표면 공차와 모델 error 별도 | https://hexagon.com/company/newsroom/press-releases/2024/hexagon-takes-the-guesswork-out-of-3d-printing-precision-metal-components-with-advanced-compensation-technology |
| P09 | strain·stress·deflection을 각각의 검사법·관측체적·datum에 매핑 | https://www.iso.org/standard/75266.html ; https://store.astm.org/e0837-25.html ; https://eprintspublications.npl.co.uk/2391/ |
| P10 | AM-Bench RS/PD의 과제 정의 및 원시 파일 등록, 같은 형상 반복과 새 형상 구분 | https://doi.org/10.18434/mds2-2607 ; https://doi.org/10.18434/mds2-2711 ; https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems ; https://www.nist.gov/ambench |
| P11 | 실측 U와 수치 오차 포함 사전 PASS/FAIL/HOLD, 미확보 응력은 승인 금지 | https://www.iso.org/standard/70137.html ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 |
| P12 | 다중 모달 등록 및 부품별 디지털 데이터 패키지, 모델 버전과 수락기록 | https://www.iso.org/standard/84117.html ; https://www.iso.org/standard/76828.html |
