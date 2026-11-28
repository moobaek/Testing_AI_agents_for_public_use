---
id: C103-webgpt-data
question_id: C103
domain: environment-energy
source: webgpt-data
title: 배기 세정기의 제거율과 압력손실
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — EXHAUST_SCRUBBER 행의 공정 모델·실측 연결 한계
---
# C103 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# C103 추가 연구보고서 — 습식 배기 스크러버의 실측 검증 자산과 재현 가능한 참조 구현

조사일: 2026-11-29. 범위: 공개 데이터, 벤치마크 인스턴스, 실험 재현 자료, 오픈소스. 일반 채팅과 웹 검색을 사용했고 Deep Research는 사용하지 않았다.

## 0. 결론: 이번 시각에서 새로 확보한 것

기존 일반 조사 원문(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/C103/webgpt.md, master, 확인한 blob 697bb7506b45586e3d5eafa6071e80aa7ca02650)을 GitHub 플러그인으로 읽었다. 기존에 다룬 EPA 설계 매뉴얼, Onda 상관식, Le 등의 반도체 허니컴 실험, Henry 데이터베이스, Motorola 및 기존 EPA FGD/FTIR 자료를 다시 조사하는 대신, 실제로 표를 기계 판독하고 조건을 분리해 검증할 수 있는 신규 자료를 우선했다.

**최우선 신규 후보는 Flagiello, Erto, Lancia, Di Natale(2020)의 Mellapak 250.X SO₂ 흡수 실험 데이터 논문이다.** 기체·액체 공급 조건, 전후 농도, 압력강하, 액상 pH 및 계측기 정확도를 함께 제시한다. 짝을 이루는 모델 논문은 건식·습식 수력 시험, 기막/액막 특성화 시험, 후속 흡수 검증 시험을 구별한다. 기존 원문에 없던 이 자료는 단일 고정 제거율 대신 물질전달과 세정액 가용성을 분리한 컴팩트 모델의 첫 실험 회귀판 후보가 된다. 단, SO₂와 금속 구조화 충전재의 결과이지 반도체 HF/HCl 허니컴 장치의 독립적 정확도 인증은 아니다. 출처: https://doi.org/10.1016/j.dib.2020.106383 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7575844/ ; https://doi.org/10.1016/j.cherd.2020.06.031

**두 번째 발견은 전후 가스 유량이 크게 다른 실제 산업 배출 시험의 분 단위 로그이다.** Alliance Technical Group(2023)의 BCP Ingredients EtO 스크러버 시험은 시각 불일치, 기록 중단, 계측 범위 초과 및 보정 자료를 공개한다. 희석과 제거의 구별, 관측 시계와 품질 플래그 검증에 유용하다. 여기서 Pitot 차압은 충전층 차압이 아니다. 출처: https://www.epa.gov/system/files/documents/2023-08/BCP%20Ingredients%20Feb%202023%20Stack%20Test.pdf

**세 번째 발견은 분리된 소프트웨어 및 실험 벤치마크 조합이다.** 팬은 Modelica Buildings의 성능곡선 모델 및 EAA FAN-01 공력 실험을, 충전층 저항은 MIT 라이선스 fluids의 Stichlmair 함수를, 액체 평형은 USGS PHREEQC를, 역류 기액 전달의 수치 구현은 IDAES를 각각 비교 대상으로 활용할 수 있다. 어느 것도 팹 스크러버 전체의 실측 정답을 대체하지 않는다. 출처: https://github.com/lbl-srg/modelica-buildings ; https://zenodo.org/records/23943494 ; https://fluids.readthedocs.io/fluids.packed_tower.html ; https://www.usgs.gov/software/phreeqc-version-3 ; https://github.com/IDAES/idaes-pse/blob/main/idaes/models_extra/column_models/MEAsolvent_column.py

판정은 다음과 같이 구별한다.

- [확립] 동일 물질·시간·경계의 수지, 압력과 체적 유량으로 구한 유체 동력, 각 논문의 실제 측정 조건에서 제시된 관측치.
- [관행] 성능곡선 보간, 개별 충전재 상관식의 보정, 측정기 교정/불확도 기록, 검증용 조건 분리.
- [조건부/미확립] SO₂의 계수를 HCl/HF에 그대로 전이, 차압으로 농도를 역추정, 실제 측정 전력 없이 팬 효율을 맞췄다고 판정, 공개 정상 상태 표로 초 단위 과도 모델을 검증. 이 주장들을 일반적으로 정당화하는 자료는 not found.
- [프로젝트 제안] 이하의 추출 스키마, 회귀식, 분할 계약, 허용오차 예시, 모델 연결 및 채택 순서. 문헌값과 구별한다.

범위 가정: 첫 시험은 용해/반응 흡수형 구조화 충전탑으로 하며 입자, 미스트, PFC 분해 또는 연소 장치를 제외한다. 프로젝트의 실제 설비 치수·전력·허용오차는 not found. 공통 물리 엔진은 상태 보존 및 FMI/Modelica 결합을 추구한다는 내부 브리프(2026-11-28)를 전제로 한다. 보고서의 목적은 실측을 활용할 수 있는 라이브러리 증거를 고르는 것이지 실제 공장 배출 제어 조건을 제시하거나 안전 인증을 수행하는 것이 아니다.

## 1. 데이터셋/도구 목록과 검증 역할

등급은 이번 조사에서 부여한 용도 분류다. M=측정 자료, C=코드/수치 참조, R=재현 프로토콜, A=유사 장치/보조 증거. 데이터의 공개 접근 여부와 재배포 허락은 별개다.

| ID | 자료 및 규모 | 취득 및 라이선스 | 가능한 검증 / 불가능한 검증 | 원문 URL |
|---|---|---|---|---|
| M01 | Flagiello 등 SO₂ Mellapak 데이터, 6개 표, 2개 실험군; 표 조건 수는 §2 | DOI/PMC HTML의 표, 최종판 CC BY 4.0으로 표시되는 색인 확인; pre-proof 별도 | 정상 농도·차압 동시 비교 / 실측 팬 전력과 과도 이력 불가 | https://doi.org/10.1016/j.dib.2020.106383 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7575844/ |
| M02/R01 | 동일 저자군의 계수 특성화 논문, Set A/B/C; C 360 experimental conditions(저자 서술) | 출판사 초록·본문 일부와 저자 원고 미러, 전체 재현용 파일의 라이선스 not found | 기막/액막 보정 및 정상 예측 검증 설계 / 독립 연구팀 재현 아님 | https://doi.org/10.1016/j.cherd.2020.06.031 |
| M03 | BCP EtO, 96 h 시험, 205쪽 PDF, 분 단위 기록 | EPA 공개 PDF; 고객 승인 없는 보고서 복제를 제한하는 문구 있음 | 시계/단위/희석/결측 검증 / 장치 차압·팬 곡선 검증 불가 | https://www.epa.gov/system/files/documents/2023-08/BCP%20Ingredients%20Feb%202023%20Stack%20Test.pdf |
| M04 | EAA FAN-01, Zenodo v6 약 2.0 GB, characteristic.zip 2.9 kB | Zenodo DOI 고정 버전, notebook/설명서/곡선. v6 파일별 라이선스 구체 값은 not found | 공력 성능곡선과 보간 검증 / 습식 스크러버 장착 상태와 시설 전기 입력은 별도 | https://zenodo.org/records/23943494 |
| A01 | UKCCSRC PACT 아민 파일럿, 동적 6개 Excel + 정상/치수 문서 1개 | BGS 카탈로그, 실제 파일 링크 및 명시적 자유 라이선스 확인 보류 | 동적 모델 검증 형식 / SO₂·HF의 계수 전이 불가 | https://www.data.gov.uk/dataset/aa5127ac-8be7-4226-9b7f-57f3871d69bb/towards-more-flexible-power-generation-with-ccs-c2-214-dynamic-and-steady-state-data-from-2016 |
| A02 | 선박 스크러버 폐수 v2, XLSX 368.3 kB | Zenodo, CC BY 4.0(NLM 카탈로그), 파일 checksum 공개 | 액체 폐기물·pH·운영 부하 맥락 / 전후 가스 농도 및 탑 차압 검증 불가 | https://zenodo.org/records/14731203 ; https://datasetcatalog.nlm.nih.gov/dataset?q=0001991430 |
| A03 | EPA CAMPD, 시간별 배출/운전 관측, 가변 CSV 규모 | Bulk Data Files/Custom Data Download/API; 개별 파일 라이선스 not found | 시설 경계 배출 집계·품질 표지 / 스크러버 입구, 세정액, 팬 전력의 인과관계 검증 불가 | https://www.epa.gov/air-emissions-inventories/where-can-i-download-hourly-emissions-data-continuous-monitoring ; https://www.epa.gov/power-sector/power-sector-data |
| C01 | fluids, packed_tower 함수 모듈 | pip 또는 GitHub, MIT | dry/wet/flooding 압력식 회귀 / 실제 패킹 계수·실험 정확도 불가 | https://github.com/CalebBell/fluids ; https://fluids.readthedocs.io/fluids.packed_tower.html |
| C02 | Modelica Buildings, Movers 성능곡선 모델·검증 예제 | LBNL/GitHub, BSD-3-Clause | 팬/펌프 운전점과 전력 적산 구현 / 실제 설치 팬 지도는 별도 | https://github.com/lbl-srg/modelica-buildings ; https://build.openmodelica.org/Documentation/Buildings.Fluid.Movers.BaseClasses.FlowMachineInterface.html |
| C03 | PHREEQC v3 / IPhreeqc / PhreeqcRM | USGS 소스 및 실행 파일, 사용자 권리 공지, v2.3 모델 카탈로그 CC0 | 액상 평형·종 분포 / 젖음·차압·팬·전달 속도 불가 | https://www.usgs.gov/software/phreeqc-version-3 ; https://data.usgs.gov/modelcatalog/model/bfe7c962-f093-4130-b6bc-93f398cda76c |
| C04 | IDAES MEA packed column, 해당 구현 파일 81.3 KB/2243행(조회 시점) | GitHub, BSD 계열 LICENSE.md | 역류 전달·수지·이산화 비교 / MEA의 CO₂ 계수를 다른 기체에 전이 불가 | https://github.com/IDAES/idaes-pse/blob/main/idaes/models_extra/column_models/MEAsolvent_column.py ; https://github.com/IDAES/idaes-pse/blob/main/LICENSE.md |

전체 시설(공정별 요구 배기량, 실제 전달량, 동시 전후 농도/탑 차압, 액체 이력, 팬/펌프 전기 입력, 고장 및 초기 상태)까지 갖춘 동일 장치의 공개 시계열 패키지: **not found**. 습식 공정 배기 스크러버만을 대상으로 공개 train/test 정답과 순위표를 제공하는 경쟁 대회: **not found**. EAA FAN-01은 팬 공력/소음 벤치마크로, 스크러버 대회라고 부르지 않는다.

## 2. (d) 가장 가치 있는 신규 실측: M01 Mellapak 250.X

### 2.1 출판 정보와 데이터 입수

D. Flagiello, A. Erto, A. Lancia, F. Di Natale (2020), *Dataset of wet desulphurization scrubbing in a column packed with Mellapak 250.X*, Data in Brief, 33, 106383. DOI: https://doi.org/10.1016/j.dib.2020.106383 ; PubMed https://pubmed.ncbi.nlm.nih.gov/33102653/ ; PMC https://pmc.ncbi.nlm.nih.gov/articles/PMC7575844/ ; 출판사 https://www.sciencedirect.com/science/article/pii/S2352340920312737 ; 대학 서지 https://iris.unina.it/handle/11588/829143 .

최종 논문의 CC BY 4.0 표기 확인 경로: https://www.researchgate.net/publication/346527566_Dataset_of_wet_desulphurization_scrubbing_in_a_column_packed_with_Mellapak_250X ; 라이선스 원문 https://creativecommons.org/licenses/by/4.0/ . 주의: 확인 가능한 journal pre-proof 미러(https://www.scribd.com/document/885817944/dataset-flagiello)는 CC BY-NC-ND 문구를 포함한다. 최종판의 권리 표기를 기준으로 다시 확인한 후 추출 자료를 배포해야 하며, pre-proof의 편집본을 그대로 재배포하지 않는다. 최종 PMC 페이지 직접 열기는 CAPTCHA, 출판사는 403, Europe PMC XML 직접 열기도 실패했다. 따라서 논문의 색인에서 사양과 본문을 확인하고 pre-proof 텍스트에서 표의 구조와 소수 수치 예를 확인했다. 이 조사에서 최종판 전체 숫자에 대한 행별 대조는 하지 못했다. 숫자 예는 최종판 확인 전 provisional로 표시한다.

취득 권장 절차: 공식 DOI로 접속하여 최종본 HTML/PDF를 저장하고, Tables 1–6의 모든 셀과 행 병합을 검토한 뒤 CSV로 전사한다. 원자료 원본을 버전 고정하고 SHA-256을 계산한다. 저자의 연속 계측 원시 로그 CSV, 독립적으로 배포한 Excel/CSV 파일, 반복 시험별 원시 로그와 timestamp 파일은 not found. 따라서 데이터 논문의 'raw' 표현을 계측기 원본 시계열로 오인하지 않는다.

### 2.2 (a) 실제 실험 경계와 입력

다음 수치는 M01 Specifications Table 및 Data Description에서 확인한 값이다. 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC7575844/ ; https://www.scribd.com/document/885817944/dataset-flagiello .

| 경계/변수 | 실험 범위/단위 | 재사용 의미 |
|---|---|---|
| 충전탑 | 원형 직경 0.1 m, 단면 0.00785 m², 충전 높이 0.892 m | 빈 단면 속도와 높이 기준 차압을 실제 장치로 환산 |
| 패킹 | Hastelloy C-22 Mellapak 250.X, 구조화 금속 | 특정 형상 프로파일을 고정 |
| 기체 | 첫 실험군 28,32,36,40 m³/h; 1.00,1.13,1.27,1.41 m/s, 25°C 및 1 atm의 기준 조건 | gas loading 변화 시험 |
| 액체 | 40,70,100,130 L/h; 25°C | liquid loading 변화 시험 |
| 체적 L/G | 첫 실험군 1.00–4.64 L/m³; 둘째 실험군 1.25–4.06 L/m³ | 이 값은 보충수 사용량과 동일하지 않음 |
| 첫 실험군 SO₂ 유입 | 본문 455–650 ppmv; 아래 pre-proof 표의 447 ppmv 행은 이 요약 범위와 다름 | 최종표와 대조해야 함 |
| 둘째 실험군 SO₂ 유입 | 500,1000,2000 ppmv; 가스 기준 32 m³/h | 부하 변화 시험 |
| 기체 유입 온도 | 둘째 군 25,40,60°C | 온도에 따른 물성과 평형 변화 |
| 기체 유입 습도 | 대략 13–25% RH | 농도 습윤/건조 기준 및 실제 기체 유량 해석 |
| 액체 종류 | 증류수, 산성화 증류수, 수돗물, 합성 해수, NaOH 첨가 합성 해수; pH 범위 3–9.4 | pH 외에 액체 조성 분리 |
| 결과 | SO₂ 유출 ppmv, 충전탑 차압/높이, 입·출구 온습도와 액상 pH, 제거율 | 물질전달·수력 저항을 독립 평가 |

기체 속도는 빈 단면 기준이다. 기준 유량을 고온 입구의 실제 유량으로 오해하지 않도록 원문의 유량 기준을 메타데이터에 보존한다. 건조/습윤 몰분율의 일관성 및 출구 실제 유량은 별도 점검해야 하며, 출구 질량 유량의 독립 계측값은 not found. 액상 알칼리도와 조성은 논문/관련 모델 논문의 실험 절차를 추가 대조할 필요가 있다. 각 행의 초기 탱크 상태와 전체 배관·팬 손실 및 전기 측정값은 not found.

### 2.3 표별 구조, 조건 수, 누락과 행 병합

| 표 | 액체 | 실험 조건 구조 | 예상 조건 수(표 구조로 계산, 최종 파일 재계수 필요) |
|---|---|---|---:|
| 1 | 산성화 증류수 | 4 gas velocities × 4 liquid feeds | 16 |
| 2 | NaOH 첨가 합성 해수 | 동일 설계, 실제 SO₂ 농도가 행별 다를 수 있음 | 16 |
| 3 | 증류수 | 3 gas temperatures × 3 inlet levels × 4 liquid feeds | 36 |
| 4 | 수돗물 | 동일 | 36 |
| 5 | 합성 해수 | 동일 | 36 |
| 6 | 200 mg/L NaOH 첨가 합성 해수 | 동일 | 36 |
| 합계 | 두 실험군 | 조건 단위의 예상 행 수 | 176 |

출처: https://doi.org/10.1016/j.dib.2020.106383 ; https://www.scribd.com/document/885817944/dataset-flagiello (Data Description, Tables 1–6). 176은 표의 인자 조합으로 구한 예상 수치이지 공개 파일에서 확인한 실제 유효 행 수가 아니다. 관련 모델 논문(Set C)은 360 experimental conditions라고 서술한다. 360과 176을 같은 종류의 표본 수라고 간주하지 않으며 관계 및 반복수 확인은 not found. 원고 미러는 병합 셀이 별도 줄로 풀려 있으므로 단순 줄 분할을 금지한다. 행 단위로 키를 만들되 실제 서로 다른 농도는 같은 그룹의 공통값으로 채우지 않는다. 표에 실린 조건 요약 외 시간 순서는 not found.

### 2.4 공개 전후 값과 단위 확인 예

아래는 최종 데이터 취득 후 검증해야 할 소수의 체크포인트이다. 데이터 출처: https://doi.org/10.1016/j.dib.2020.106383 (Tables 1–3,6); 수치 확인 경로: https://www.scribd.com/document/885817944/dataset-flagiello (pre-proof HTML Table 1–3,6). 행을 일부 전사한 것으로 전체 데이터나 독립 실측이 아니다.

| 표/액체 | u_G [m/s] | L/G [L/m³] | SO₂ 입구 [ppmv] | SO₂ 출구 [ppmv] | ΔP/Z [mbar/m] | 출구 pH | 제거율 [%] |
|---|---:|---:|---:|---:|---:|---:|---:|
| T1 산성 증류수 | 1.00 | 1.42 | 513 | 429 | 2.50 | 2.68 | 16.37 |
| T1 산성 증류수 | 1.00 | 4.64 | 513 | 287 | 3.00 | 2.80 | 44.05 |
| T2 알칼리성 해수 | 1.00 | 1.42 | 493 | 29 | 2.50 | 3.44 | 94.12 |
| T2 알칼리성 해수 | 1.00 | 4.64 | 650 | 8 | 3.00 | 6.28 | 98.77 |
| T3 증류수 25°C | 1.13 | 1.25 | 500 | 400 | 2.52 | 2.30 | 20.00 |
| T6 NaOH 해수 25°C | 1.13 | 1.25 | 500 | 111 | 2.52 | 4.86 | 77.80 |

같은 기체 속도·L/G에서 T1 첫 행과 T2 첫 행은 표시 차압이 2.50 mbar/m로 같지만 농도 기준 제거율은 크게 다르다. 두 입구 농도도 513/493 ppmv로 같지 않으므로 액체 조성의 엄밀한 단일요인 인과 추정으로 쓰지 않는다. T3/T6 예는 입구 500 ppmv·같은 gas/liquid 조건에서 다른 액체를 비교한다. 즉 차압을 제거율 단독 관측의 대리로 사용하는 모델을 반증하는 좋은 회귀 체크포인트이다. 다만 이 값은 pre-proof에서 확인했으며 최종판의 독립 대조 전이다.

SI 변환은 1 mbar=100 Pa이므로 충전 높이 Z=0.892 m에서 ΔP=100 Z (표의 ΔP/Z)이다. 위 2.50 및 3.00 mbar/m는 각각 223.0 및 267.6 Pa(계산값)이다. 28 m³/h=28/3600 m³/s에서 이 구간을 통과하는 기체의 유체 동력 Q_G ΔP는 약 1.73 W 및 2.08 W이다. 이는 동일 기준 유량을 실제 유량으로 근사한 충전층 손실의 부분 동력일 뿐이다. 팬 모터 정격·실제 전기 W·순환 펌프 W 및 전체 덕트 손실은 not found. 출처(입력/차압): 위 Table 1–2; 동력식 구현 참조: https://build.openmodelica.org/Documentation/Buildings.Fluid.Movers.BaseClasses.FlowMachineInterface.html .

### 2.5 계측기 불확도: 논문 표기와 제조사 스펙을 함께 보존

| 관측량 | M01 Specifications Table 기재 | 주의점 |
|---|---|---|
| SO₂ | ABB O2020, 범위 0–5000 ppmv, accuracy ±5 ppmv | 검출한계·교정성적서·습도 간섭·공분산·포함인자 not found |
| 기체 온도 | PCE T-390, ±0.1°C | 센서 전체 시스템 불확도와 동일하지 않음 |
| 차압 | Fluke 922, ±0.1 mmH₂O | 공식 사양과 불일치: 판독값 ±1% 항이 누락될 수 있음 |
| 상대습도 | UX100–23, ±0.1% RH(논문 표기) | 제조사 accuracy 별도 대조 필요, 장치 계측 불확도 not found |
| 액온 | WINGONEER digital thermometer ±0.1(문맥상 °C) | 교정 이력 not found |
| pH | PCE-228, ±0.01(논문 표기) | 용액별 측정 조건·온도 보상·교정 이력 not found |
| 기체/액체 유량 | 설정·시험 범위는 공개 | 행별 교정 불확도 및 유량 변동 이력 not found |

출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC7575844/ (Specifications Table); https://www.fluke.com/en/product/building-infrastructure/indoor-air-quality-testing/fluke-922 (Specifications, Air pressure).

Fluke 공식 사양은 Pa 모드에서 분해능 1 Pa, 정확도 ±(판독값의 1% + 1 Pa), mmH₂O 모드에서 분해능 0.1 mmH₂O, 정확도 ±(판독값의 1% + 0.1 mmH₂O)이다. 논문의 ±0.1 mmH₂O를 전체 불확도로 채택하지 않는다. 예시 223 Pa에서는 Pa 모드 사양에 근거한 절대 한계 3.23 Pa, 267.6 Pa에서는 3.676 Pa(계산값). 실제 교정·영점·탭 배관·응축·환경 영향·통계 분포는 별도 확인 대상이다.

특히 T2의 출구 8 ppmv에 ±5 ppmv 정확도를 적용하면 상대 오차의 가능 폭이 작지 않다. T6 pre-proof에는 3 ppmv 표시 행도 있다. 이는 계측기 정확도보다 작은 판독값일 수 있으나 곧바로 ND로 바꾸지는 않는다. 실제 LOD/LOQ와 원 신호를 확보할 때까지 저농도 정확도 검증에서는 별도 표기한다. 수치를 0으로 clip하거나 상대오차 분모를 임의로 바꾸는 것은 피한다. 출처: 위 M01 Table 2,6 및 Specifications Table.

## 3. (b),(c) 데이터에서 식별 가능한 컴팩트 모델과 계수

이번 절은 기존 일반 원문의 전체 방정식을 재작성하지 않고 새 데이터로 검증할 수 있는 최소 구조와 분리 가능한 계수를 제안한다.

### 3.1 관측과 모형 경계

기체 유량 Q_G [m³/s actual], 액체 공급 Q_L [m³/s], 빈 단면 A [m²], 층 높이 Z [m], V_b=AZ [m³], 유입/유출 종 i 농도 C_i [mol/m³ actual], y_i [mol/mol], p [Pa abs], T [K], R [Pa·m³/(mol·K)], 질량 유량 단위는 kg/s이다. 희석 이상기체 가정에서

$$C_i=\frac{p y_i}{RT},\quad \dot n_i=Q_G C_i,\quad u_G=\frac{Q_G}{A},\quad u_L=\frac{Q_L}{A}.$$

관측 농도 ppmv는 10^6 y_i이다. 동시 관측 창 W의 제거율은

$$\eta_W=1-\frac{\sum_{k\in W} Q_{G,o,k}C_{o,k}\Delta t_k}{\sum_{k\in W}Q_{G,i,k}C_{i,k}\Delta t_k}.$$

분모는 그 창의 유입 몰수, 동일 기체 유량/보존 기준을 가정하는 경우만 농도비로 단순화한다. 기체 유량·습도·온도·압력의 기준이 서로 다르면 환산 후 비교한다. M01의 농도비 제거율과 M03의 유량 기반 질량 제거율은 각각 다른 observable ID를 부여한다. 유입 0일 때 효율 NA, 배출량은 별도 기록한다. 출처: https://doi.org/10.1016/j.dib.2020.106383 ; https://www.epa.gov/system/files/documents/2023-08/BCP%20Ingredients%20Feb%202023%20Stack%20Test.pdf (Table 2-1,2-2 및 Method 1A/2A,320); 일반 측정법은 https://www.epa.gov/emc/emc-promulgated-test-methods .

국소 공정에서 요구량 Q_req,j와 실제 전달량 Q_del,j를 분리하고, 전달된 종 몰유량을 헤더에서 합한다. 시설 경계에서 탑 유입/유출을 계측하고, 액체 순환 유량과 보충량/블로다운을 구별하며, 별도 차압탭(층/미스트 제거기/전체 장치)과 팬 전기 입력을 둔다. 이는 제안 인터페이스다. M01은 단일 충전층 실험, M03은 실제 입출구 가스 계측, C02는 시설 네트워크 해법을 지지한다. 출처: https://doi.org/10.1016/j.dib.2020.106383 ; https://www.epa.gov/system/files/documents/2023-08/BCP%20Ingredients%20Feb%202023%20Stack%20Test.pdf ; https://github.com/lbl-srg/modelica-buildings .

### 3.2 물질전달 및 액체 가용성

동일 부피 기준의 기막·액막 저항을 합성한다. 균일 평형농도와 고정 유량 가정인 경우, 한 정상 셀에서

$$C_{out}=C^*+(C_{in}-C^*)e^{-NTU},\quad NTU=\frac{K_c a_e AZ}{Q_G}.$$

$$\frac{1}{K_c}=\frac{1}{k_g}+\frac{m_c}{E k_l},\qquad a_e=f_w a_t.$$

K_c,k_g,k_l [m/s]는 각각 총괄/기막/액막 농도 구동력형 계수, a_e,a_t [m²/m³]는 유효/명목 비표면적, f_w [0–1]은 유효 젖음 분율, m_c [무차원]는 일관된 액상/기상 농도에 대한 평형 기울기, E [무차원]는 반응 증진계수, C* [mol/m³-gas]는 액상 상태로부터 구한 평형 기상 농도이다. K_c a_e [s^-1]가 관측으로 식별되는 총괄 체적 전달계수이다. SO₂의 평형·해리 및 반응 용량을 동일 효과로 두 번 세지 않는다. 실제 역류 탑은 액체 농도가 위치에 따라 달라지므로 상기 단일 셀은 근사이며 필요시 여러 셀로 나눈다. 출처(역류 계면 전달의 측정/보정 방법): https://doi.org/10.1016/j.cherd.2020.06.031 ; 오픈 참조: https://idaes-pse.readthedocs.io/en/1.13.2/reference_guides/model_libraries/power_generation/carbon_capture/mea_solvent_system/unit_models/column.html .

상태 보유형 모델 제안: 세정액 탱크 체적 V_L [m³], 종 i의 용존 몰수 N_i [mol], 중화 당량 B [mol-eq], 순환/배수/보충 Q [m³/s], 중화제 투입 b [mol-eq/s], 종별 중화 요구량 ν_i [mol-eq/mol]. Δt [s] 동안

$$N_i^{k+1}=N_i^k+\Delta t(\dot n_{capt,i}+Q_{make} c_{make,i}-Q_{bleed}c_{L,i}-r_{sink,i}),\qquad c_{L,i}=N_i/V_L,$$

$$B^{k+1}=B^k+\Delta t(b+Q_{make}b_{make}-Q_{bleed}b_L-\sum_i\nu_i r_{neut,i}).$$

r_sink [mol/s]는 이 상태의 정의에서 외부로 분리되는 물질 또는 다른 화학종으로의 전환, r_neut [mol/s]는 실제 중화률이다. 흡수 몰수와 중화 몰수는 항상 같지 않다. B 고갈로 모든 물리 흡수가 0이 된다고 가정하지 않고 평형·반응 증진을 재계산한다. 내부 순환은 탱크에서 빠졌다가 되돌아오는 유량이므로 순수 손실로 세지 않는다. B의 유효량은 적정 또는 검증된 화학 모델을 통해 초기화한다. 건조/최소 젖음/침수/거품/막힘에서는 검증 범위 플래그를 반환한다. M01과 관련 논문은 액상 조성의 중요성을 보여 주지만 이 시간 상태식을 검증하지 않는다. 동적 계수는 not found. 평형 검산: https://www.usgs.gov/software/phreeqc-version-3 ; https://water.usgs.gov/water-resources/software/PHREEQC/documentation/phreeqc3-html/phreeqc3-2.htm ; 실험 근거: https://doi.org/10.1016/j.cherd.2020.06.031 .

### 3.3 출판된 계수와 역산 지표를 구별

M02: D. Flagiello, F. Di Natale, A. Lancia, A. Erto (2020), *Characterization of mass transfer coefficients and pressure drops for packed towers with Mellapak 250.X*, Chemical Engineering Research and Design 161, 340–356. https://doi.org/10.1016/j.cherd.2020.06.031 ; https://iris.unina.it/handle/11588/829150 .

논문의 Set A는 air/water에서 dry/wet pressure drop, Set B는 SO₂의 산성/염기성 모델액을 이용한 25°C, 1 atm의 물질전달 특성화, Set C는 별도 SO₂ 농도·온도·흡수액 실험의 검증에 해당한다. ASPEN PLUS에 보정 모델을 구현했다고 보고한다. Aspen 원본 flowsheet 파일과 실행에 필요한 공개 재현 패키지 및 라이선스: not found. 본 조사는 출판사 공개 내용과 저자 원고 색인을 확인했으며, 최종 유료 본문의 모든 표를 확인한 것은 아니다. 출처: https://www.sciencedirect.com/science/article/abs/pii/S0263876220302975 ; https://www.academia.edu/90050776/Characterization_of_mass_transfer_coefficients_and_pressure_drops_for_packed_towers_with_Mellapak_250_X .

Set B에서 Figure 6의 기상 부하 F_G=u_G sqrt(ρ_G) [Pa^0.5] 범위 1.08–1.54, 액체 부하 F_L=3600 u_L [m/h] 5.10–16.56으로 표시된다. Table 2에서 확인 가능한 예시는 아래와 같다(최종판 대조 필요; 동일 상관식 내부 보정계수, 다른 모형 계수끼리 직접 비교 금지).

| 모형 | 기막 측 보정값 / R² | 액막 측 보정값 / R² | 비고 |
|---|---|---|---|
| Billet–Schultes | C_GBS=0.564 / 0.991 | C_LBS=0.966 / 0.981 | 각각 무차원 적합 계수 |
| SRP (Bravo 등 1992) | C_GSRP=0.413, F_SESRP=0.35 / 0.992 | C_ESRP=0.558, F_SESRP=0.35 / 0.934 | 각각 무차원 적합 계수 |

출처: M02 Table 2 및 Figure 6, https://doi.org/10.1016/j.cherd.2020.06.031 ; 확인한 저자 원고 색인 https://www.academia.edu/90050776/Characterization_of_mass_transfer_coefficients_and_pressure_drops_for_packed_towers_with_Mellapak_250_X . R²는 해당 보정 비교의 결정계수이며 독립 테스트 정확도나 95% 신뢰구간은 아니다. 같은 원고는 미보정 BRF가 전달계수를 잘못 예측했다고 보고한다. 보정된 모든 모형이 새로운 패킹/액체에 자동 적용된다는 결론은 지지하지 않는다. 개별 k_g,k_l [m/s]의 신뢰할 만한 수치 최소–최대 및 Figure 6 원시 포인트 파일, 계수 신뢰구간, M250.X 압력식 보정계수의 최종판 표 전체: **not found**. Figure 6를 실제 확인 후 축·단위를 보존하여 추출할 것을 권장한다. 모델 논문의 ky ae 또는 kx ae [mol/(m³·s)]는 몰분율 구동력형이므로 기상 몰분율 계수에 RT/p를 곱하면 농도 기준 [s^-1]이 된다(가정한 이상기체). 액막은 액체 몰밀도를 사용해야 한다.

별도로 M01에서 C*=0, 기체 유량/농도 기준 불변이라는 단순 가정으로 관측 겉보기 전달계수를 역산할 수 있다.

$$k_{app}=\frac{u_G}{Z}\ln\frac{C_{in}}{C_{out}}\quad[\mathrm{s}^{-1}].$$

이 값은 평형·액체 화학·젖음을 모두 포함하는 현상론적 지표다. 표의 농도비가 같은 기준이라고 근사했을 때 §2.4의 T1 두 점은 약 0.20 및 0.65 s^-1, T2 두 점은 약 3.17 및 4.93 s^-1(계산값, 유입·유출 농도와 속도/높이 출처 M01). 이것은 **독립적으로 측정된 기막계수 범위가 아니다**. 특히 낮은 C_out에서 ln의 불확도가 크다. 일반적인 packing coefficient로 등록하지 말고 measured apparent diagnostic이라는 타입으로 저장한다. 출처: https://doi.org/10.1016/j.dib.2020.106383 ; https://www.scribd.com/document/885817944/dataset-flagiello (T1/T2).

제안하는 보정 순서는 (1) 액체 평형/종 분포, (2) 가스/액체 측 독립 특성화, (3) 젖음 및 기체·액체 유량에 따른 총괄 모델, (4) 새로운 흡수액·부하에서 유출농도 검증이다. M01 농도비 하나만으로 k_g,k_l,a_e,E를 동시에 자유 보정하지 않는다. 원자료가 없으면 가용 수준을 k_app 또는 K_c a_e의 조건부 응답맵으로 제한한다.

### 3.4 수력 및 팬: 실측 압력과 동력을 분리

압력은 우선 독립적인 정상 맵으로 시작한다(프로젝트 제안).

$$\Delta P_{bed}=Z f_P(u_G,u_L,\rho_G,\rho_L,\mathrm{packing},\mathrm{state}).$$

f_P [Pa/m]는 특정 충전재에서 보정된 함수/보간표, state는 젖음·막힘·부하 상태. 실측 범위 안에서 보간하며 밀도/점도가 크게 변하는 조건과 loading/flooding 영역을 구별한다. 압력은 농도의 대체 입력이 아니다. 출처: M01 https://doi.org/10.1016/j.dib.2020.106383 ; M02 https://doi.org/10.1016/j.cherd.2020.06.031 .

대체 참조 구현은 Stichlmair, Bravo, Fair(1989), Gas Separation & Purification 3(1), 19–28, https://doi.org/10.1016/0950-4214(89)80016-7 ; Python fluids 문서 https://fluids.readthedocs.io/fluids.packed_tower.html 에서 확인 가능하다.

$$d_p=\frac{6(1-\epsilon)}{a_t},\quad Re_G=\frac{\rho_Gu_Gd_p}{\mu_G},\quad f_0=\frac{C_1}{Re_G}+\frac{C_2}{\sqrt{Re_G}}+C_3.$$
$$\Delta P_{dry}=\frac34 f_0\frac{1-\epsilon}{\epsilon^{4.65}}\rho_G\frac{Z}{d_p}u_G^2.$$
$$\frac{\Delta P_{wet}}{\Delta P_{dry}}=\left(\frac{1-\epsilon+h_T}{1-\epsilon}\right)^{(2+c)/3}\left(\frac{\epsilon}{\epsilon-h_T}\right)^{4.65},$$
$$c=\frac{-C_1/Re_G-C_2/(2\sqrt{Re_G})}{f_0},\quad h_T=h_0\left[1+20\left(\frac{\Delta P_{wet}}{Z\rho_L g}\right)^2\right],\quad h_0=0.555\left(\frac{u_L^2a_t}{g\epsilon^{4.65}}\right)^{1/3}.$$

ε [무차원]은 void fraction, h_T,h_0 [무차원]은 액체 체적 점유율, μ_G [Pa·s], ρ [kg/m³], g [m/s²], d_p [m], C1–C3 [무차원]은 패킹별 상관계수. 위 wet 식은 암묵적이므로 물리적으로 허용되는 해를 수치적으로 선택한다. h_T가 ε에 가까워지는 지점에서 그대로 외삽하지 않는다. Stichlmair 계수의 해당 M250.X 최종판 값은 not found; 라이브러리 예시 수치를 장치에 넣지 않는다. 구현 자체의 일치 검증과 실험적 타당성은 구분한다. 참고: https://fluids.readthedocs.io/fluids.packed_tower.html .

시설에서는

$$\Delta P_{fan}(Q_G,r)=\Delta P_{duct}+\Delta P_{bed}+\Delta P_{demister}+\Delta P_{other}+\Delta P_{boundary},$$
$$P_{air}=Q_G\Delta P_{fan},\quad P_{ele}=\frac{P_{air}}{\eta_{tot}},\quad E_{kWh}=\frac{\sum_k P_{ele,k}\Delta t_k}{3.6\times10^6}.$$

각 압력은 Pa이고 Q_G는 팬 위치 실제 m³/s, r=N/N_nominal [무차원], P_air와 P_ele [W], η_tot는 유체/전기 총효율, E [kWh]. 총압/정압 정의를 통일한다. 고정 밀도 유사법칙 및 속도 곡선 데이터가 있는 경우 C02의 참조 함수는 ΔP(Q,r)=r² s_p(Q/r), P(Q,r)=r³ s_P(Q/r)이다. r=0은 별도 수치 처리한다. 시설 실제 팬 소비전력은 독립된 계량값과 비교해야 한다. 축동력과 전기 입력을 섞지 않으며, 분기별 에너지 귀속은 회계적 배분과 물리적 계측을 구분한다. 출처: https://build.openmodelica.org/Documentation/Buildings.Fluid.Movers.BaseClasses.Characteristics.pressure.html ; https://build.openmodelica.org/Documentation/Buildings.Fluid.Movers.BaseClasses.Characteristics.power.html ; https://build.openmodelica.org/Documentation/Buildings.Fluid.Movers.BaseClasses.FlowMachineInterface.html .

### 3.5 유효 운전 영역

M01으로 방어 가능한 최초 영역은 §2.2의 장치/속도/액체·온도·농도 조건과 실제 실험 조합으로 한정한다. 모든 변수의 최소·최대 직교곱을 유효 영역으로 간주하지 않는다. 특히 둘째 군은 기체 기준 유량이 고정되어 있으므로 60°C와 첫째 군 최고 gas velocity를 함께 외삽할 근거가 없다. 실제 침수 개시, 최저 젖음, 반복 오염 축적, 미스트 entrainment, 장기 충전재 열화, 압력탭 막힘 및 다종 혼합 가스 계수의 동적 범위는 not found. 다른 패킹, 스케일, 화학종에 대한 사용은 별도의 검증 프로파일로 만든다. 출처: https://doi.org/10.1016/j.dib.2020.106383 ; https://doi.org/10.1016/j.cherd.2020.06.031 .

## 4. M03 — 공개 산업 시험의 시간 정렬, 희석, 결측 및 계측 오류

Alliance Technical Group, LLC (2023), *BCP Ingredients, Ethylene Oxide Scrubber Source Test Report*, AST-2023-0231R1, 시험 2023-02-13~17, 개정 2023-06-14. EPA 공개 문서(205쪽): https://www.epa.gov/system/files/documents/2023-08/BCP%20Ingredients%20Feb%202023%20Stack%20Test.pdf .

### 4.1 무엇을 얻는가

Table 2-1(문서 8/205쪽), Table 2-2(9/205쪽)는 전후 dry ppmv와 질량 유량(lb/h), 건가스 표준 체적 유량(dscfm), 제거 효율을 요약한다. Appendix B에는 분 단위 현장 기록, Appendix C에는 QA/QC, Appendix D에는 공정 venting log, Appendix E에는 시험 계획과 문서가 있다. Section 3.1–3.5는 유량·O₂/CO₂·FTIR 계측 방법과 검정 절차를 기술한다. Section 1.3–1.4가 시각/기록 결함을 명시한다. 이는 공개 PDF이지 CC 데이터 패키지가 아니다. Certification Statement에 고객의 서면 승인 없는 보고서 복제를 제한하는 문구가 있다. 공개 접근과 가공본 재배포를 혼동하지 말고 링크/서지/자체 계산만 저장하며 원자료를 배포하기 전에 권리를 확인한다. CSV 원본 및 파일별 명시적인 재사용 라이선스 not found.

### 4.2 농도 저하와 실제 질량 제거율의 차이

Table 2-2의 96 h 전체 요약은 입구 농도 15,540.3 ppmvd, 출구 58.68 ppmvd, 입구 평균 질량률 2.14 lb/h, 출구 0.063 lb/h, 입구/출구 건가스 평균 체적 유량 20/158 dscfm, 보고된 제거율 97.03%이다. 출처: 상기 보고서 Table 2-2. 수치로부터 계산한 농도비 제거율 1-58.68/15540.3≈99.62%와 질량률 비율 1-0.063/2.14≈97.06%(반올림)에는 차이가 있다. 평균 유량 × 평균 농도를 평균 질량률 대신 사용해서도 안 된다. 유량과 농도의 공변동이 있을 수 있으므로 분 단위 동일 창의 Q*C 적산이 우선이다. EtO 시험은 유량 변동과 유입/유출 차이를 시험할 수 있는 관측 처리 벤치마크이며, SO₂·HF의 전달계수 검증 자료는 아니다. 이 자료에서 전체 탑 차압, 액체 순환/재고, 팬 전력 동시 계측은 not found.

Section 3.1에서 기록한 differential pressure는 S-type Pitot의 속도압이다. 장치 압력손실이 아니다. 이를 scrubber pressure drop 열로 저장하면 팬 부하 추정이 무의미해진다. 단면 평균 유속 대신 단일 위치 연속 측정이며 전체 velocity traverse가 수행되지 않았다는 제약도 있다. 출처: 상기 보고서 §3.1. 따라서 압력 필드는 dp_pitot_in/out와 dp_bed, dp_scrubber를 서로 다른 ID로 둔다.

### 4.3 실제 데이터 결함을 의도적으로 테스트에 포함

| 원문에 명시된 현상 | 파서/모델의 검증 항목 |
|---|---|
| 유입 유량 시계가 유출 유량보다 5분 빠름(§1.3) | clock_offset 메타데이터로 정렬, 원 timestamp 보존; 공정 지연과 시계 오류를 따로 취급 |
| 2/14 자정 무렵 이후 2/15 약 07:00까지 FTIR 로그 중단(§1.3의 날짜 표기 그대로, 실제 시각 재확인) | missing 구간을 0 배출로 계산하지 않음; 시간 평균의 관측 분모 및 제외 기준 기록 |
| 교정/health check 구간(§1.3) | quality flag와 process sampling 분리 |
| 2/13 일부 FTIR가 상위 교정 범위를 넘어 계산 자료로 교체(§1.4) | measured/estimated 분리; 변경 이력·상위 범위 검열 |
| 특정 하역 구간 제외 평균(Table 2-1 각주) | 포함·제외에 따른 차이를 명시; 사건을 제거하고 모델 정확도를 부풀리지 않음 |

출처: https://www.epa.gov/system/files/documents/2023-08/BCP%20Ingredients%20Feb%202023%20Stack%20Test.pdf (1.3,1.4,2.1 및 Appendix B/C/D). Method 3A의 인증 교정가스 ±2%, calibration/bias 판정 등의 QA 정보는 §3.4에서 확인 가능하지만 이는 EtO 종의 완전한 표준불확도를 뜻하지 않는다. 실제 개별 EtO 관측 행의 합성불확도는 not found. 원문 텍스트를 열었으나 해당 PDF 화면 캡처는 cache miss로 실패했다. 전체 Appendix의 분 단위 레코드 추출·시계 보정은 실행하지 않았다.

## 5. M04/A01–A03 — 보조 측정·동적 검증 자산

### 5.1 팬 단독 실험 EAA FAN-01

Florian Krömer, Clemens Junger, Felix Czwielong, Patrick Heidegger, Manfred Kaltenbacher, Stefan Schoder, Stefan Becker (2026 v6), *FAN-01 Benchmark: Low-pressure axial fan in a short duct*, Zenodo, https://zenodo.org/records/23943494 . 관련 문헌: Stefan Schoder, Clemens Junger, Manfred Kaltenbacher (2020), Acta Acustica 4(5), 22, https://doi.org/10.1051/aacus/2020021 ; Stefan Schoder, Felix Czwielong (2022), arXiv preprint, https://arxiv.org/abs/2211.12014 . 구 버전 2024 자료 https://zenodo.org/records/10787093 , 2026 v5 https://zenodo.org/records/20037409 .

v6 목록/설명에서 확인한 시험 장치는 9개 블레이드, 495 mm 직경, 1486 rpm, 설계 유량 1.4 m³/s인 저압 축류 팬이다. ISO 5801 방식의 입구 시험실에서 측정했다. 공개 레코드의 다운로드 파일 중 소형 characteristic.zip(2.9 kB, 표시 MD5 ff5adcf23ef3f2a690aeb36b5eec3944), FAN01_getting_started.ipynb(856.0 kB), LA_Case4_AxialFan_measurements.pdf(1.6 MB), CAD(6.5 MB)가 본 목적에 특히 관련 있다. 전체 약 2.0 GB에는 음향 및 속도 자료도 포함되어 있으나 컴팩트 정상 팬 모델을 위해 모두 받을 필요는 없다. v5의 곡선 파일은 34.8 kB이므로 버전을 섞지 않는다. 다운로드는 DOI 레코드에서 필요한 파일을 선택하고 checksum을 확인한다. 라이선스: 공개 레코드임을 확인했으나 v6 구체적인 rights license 문자열은 웹 열기 실패로 not found. 배포 전 API metadata license와 파일별 고지를 확인한다(https://developers.zenodo.org/).

v6 안내는 설명서 부록 A 변수·단위·shape, B known issues, C errata, D version history와 notebook의 data verification 절을 지목한다. 해당 부록/ZIP 내부를 실제로 읽는 데는 실패했다. 구체적인 결함·전기 입력/축토크/효율 채널 존재·정확한 불확도·곡선 포인트 수는 not found. 이미 명시된 known issues를 무시하지 말고 부록 확인을 데이터 채택의 선행조건으로 둔다. 이 데이터는 실제 압력/유량 곡선과 형상에 의한 독립 팬 검증 후보이다. 습식 부식성 가스, 팹 팬의 설치 효과, VFD의 전기 효율을 인증하지 않는다. 대회/벤치마크로서 공력·음향이 목표이고 C103의 pollutant removal을 채점하지 않는다.

### 5.2 동적 흡수 유사 실험 UKCCSRC PACT

UKCCSRC Call 2 project C2-214 (2016), *Towards more flexible power generation with CCS — Dynamic and steady-state data from UKCCSRC PACT amine pilot, Aug 2016*, British Geological Survey catalogue, University of Sheffield / University of Edinburgh(등록기관). https://www.data.gov.uk/dataset/aa5127ac-8be7-4226-9b7f-57f3871d69bb/towards-more-flexible-power-generation-with-ccs-c2-214-dynamic-and-steady-state-data-from-2016 ; https://data.europa.eu/data/datasets/towards-more-flexible-power-generation-with-ccs-c2-214-dynamic-and-steady-state-data-from-2016 .

카탈로그는 6개 동적 운전 시나리오에 대한 Excel 6개와 정상 기저 조건 및 설비 치수를 기록한 Word 문서를 설명한다. 유량, 온도, 압력, 용매 조성, CO₂ 포집률을 기록한다. BGS 카탈로그의 Resource locator로 접근하는 것을 권장한다. 개별 파일 다운로드 URL, byte 규모, 샘플 수, 장치별 차압/팬 입력 채널, 파일별 결함 목록, 센서 불확도는 not found. 카탈로그 라이선스는 Not set이며 NERC/BGS 저작권 제한 문구가 있다. 자유 이용·재배포 가능하다고 간주하지 않는다.

이 후보는 실제 동적 흡수 시나리오의 whole-run validation 분할 형태를 참고할 수 있는 자료다. 이번 조사에서 파일 다운로드 및 내용 확인을 완료하지 못했으므로 미취득 상태이다. 아민의 CO₂ 흡수/재생은 습식 배기용 수계 HF/HCl과 다른 화학계다. 같은 수치 엔진의 상태 업데이트 검증과 종별 물리 모델 정확도를 구분한다.

추가 동적 실험 논문: *Dynamic Process Model Validation and Control of the Amine Plant at CO2 Technology Centre Mongstad* (2017), Energies 10, 1527, https://doi.org/10.3390/en10101527 . 원문 §2.2에서는 30 wt% MEA, 30초 로그 및 유입·유출 기체 조성을 다루고 유출 유량계 변동 문제를 기술한다. 독립 원시 데이터 다운로드/라이선스/크기 및 논문의 저자 전체 목록은 이번 조사에서 확인하지 못했으므로 not found; 이를 신규 실측 데이터셋으로 계수하지 않는다. 실측 기체 유량 신뢰도를 모델 오차와 분리하는 연구 설계 참고로만 사용한다.

### 5.3 액체측 독립 자료: 선박 스크러버 폐수

Anna Lunde Hermansson, Erik Ytreberg, Ida-Maja Hassellöv (2025 v2), *Exhaust gas cleaning systems (scrubbers): characterisation of waste streams and supporting operational data*, Zenodo. https://doi.org/10.5281/zenodo.14731203 ; https://zenodo.org/records/14731203 ; NLM 라이선스 카탈로그 https://datasetcatalog.nlm.nih.gov/dataset?q=0001991430 .

파일 Characterisation_scrubber_v2_20250120.xlsx, 368.3 kB, MD5 8a55044b7b8376b3446f8b48cd82eaa1. CC BY 4.0 확인. 초판은 2024년 7월, 262.1 kB (https://zenodo.org/records/12570726); 두 버전의 중복 데이터를 독립 실험으로 합치지 않는다. 설명에 따르면 선박 스크러버 물의 금속/PAH 등 성분, pH, 온도 및 가용할 경우 배출 유량·엔진 부하·연료 황 함량을 편집한 데이터이다. 다수 출처의 모음이므로 각 측정 출처·방법·단위를 보존해야 한다. XLSX 내부 시트/행 수·결측률·정확한 검출한계 및 오류 목록은 not found(파일 미다운로드).

장치가 제거한 오염물이 액체 외부 흐름으로 넘어갈 수 있다는 관점에서, 폐수 부하와 pH·액체 배출량의 데이터 형식을 참고한다. 가스상 전후 농도 및 장치 차압의 짝 표는 not found. 시설 전체 질량 보존 폐합, 기체 제거율, 팬 소비전력을 독립 검증하는 자료로 쓰지 않는다.

### 5.4 시설 배출 집계: EPA CAMPD

US EPA Clean Air Markets Program Data, 시간별 배출 및 운전 자료. https://campd.epa.gov/data/bulk-data-files ; https://www.epa.gov/air-emissions-inventories/where-can-i-download-hourly-emissions-data-continuous-monitoring ; https://www3.epa.gov/airmarkets/campd/Data%20_%20CAMPD%20_%20US%20EPA.html ; https://www.epa.gov/power-sector/power-sector-data . 사용자 정의 기간·시설·설비 또는 bulk file/API로 취득 가능하다. 데이터 규모는 선택에 따라 다르며 본 조사에서 파일을 받지 않았으므로 정확한 바이트 수/행 수/개별 파일 라이선스는 not found. 시간별 SO₂ 배출 집계와 전체 설비 운영 상태의 연결을 검사할 수 있다. 일부 공용 굴뚝 데이터 배분과 substitute/missing 값의 정의를 확인해야 한다. 카탈로그에서 상이한 설비와 측정 위치를 구분한다. Gross load를 스크러버 팬 전력으로 간주하지 않는다. 스크러버별 입구 농도·세정액 유량·차압·전력 채널이 동시 제공되는 자료는 not found. 시간당 배출량을 더 짧은 틱으로 균등 분배한 시계열은 추정 데이터이지 측정 원본이 아니다. 데이터 가이드 HTML/TXT: https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1019ZHX.txt .

### 5.5 제외한 후보 및 검색 경계

Zeng, Zhu, Xia, Yue (2026), Engineering Applications of Artificial Intelligence 167, 113865, https://doi.org/10.1016/j.engappai.2026.113865 은 습식 탈황 출구 SO₂ 시계열 예측 연구지만 해당 실제 공정 SDC는 private dataset으로 소개되며 일반 공개 데이터가 별도로 포함되더라도 동일 습식 스크러버 물리 측정은 아니다. 실제 SDC 공개 파일과 라이선스는 not found. 이를 공개 WFGD 재현 패키지로 집계하지 않는다.

유사 키워드의 논문과 실제 원자료 저장소를 구분하기 위해 DOI/PMC, Zenodo, 영국 국가 데이터 카탈로그, EPA 공개 시험 문서 및 CAMPD, GitHub/오픈소스 문서를 검색했다. 검색어는 wet scrubber absorption measured inlet outlet pressure drop, packed tower mass transfer dataset, wet FGD data, fan performance benchmark, dynamic amine pilot, scrubber effluent data 등이다. 비공개 산업 DCS 데이터, 유료 데이터 구매, 논문 저자 연락, 데이터 파일 실행은 하지 않았다. 중국/기타 국가의 산업 DCS 데이터 및 전문 대회까지 완전히 소진한 전수 조사라고 주장하지 않는다.

## 6. 오픈소스 코드와 재현 인스턴스

### 6.1 C01: fluids 압력손실 코드 (직접 적용 후보)

Caleb Bell and Contributors (2016–2025, 저장소 인용문 표기), *fluids: Fluid dynamics component of Chemical Engineering Design Library*. https://github.com/CalebBell/fluids ; https://fluids.readthedocs.io/fluids.packed_tower.html . MIT 라이선스: 저장소 LICENSE.txt 참조. pip install fluids 또는 git clone으로 취득 가능. 전체 소스/배포 파일 바이트 규모 및 고정한 실행 버전은 not found; 확인한 문서는 1.3.1이다. 실제 채택 시 해당 문서와 패키지 버전 및 해시를 맞춘다.

Stichlmair_dry, Stichlmair_wet, Stichlmair_flood는 각각 dry/wet/flooding 상태를 계산한다. 반환 단위는 전자 둘은 Pa, flooding은 gas superficial velocity m/s이다. 추가 Robbins, demister 상관식도 문서화되어 있다. 아래는 문서 예제에서 확인한 수치 회귀 인스턴스이며 본 조사에서 실행하지 않았다.

| 인스턴스 | 함수 입력(일관된 SI) | 문서 결과 |
|---|---|---:|
| C01-D | Vg=0.4, rhog=5, mug=5e-5, voidage=0.68, specific_area=260, C1=32, C2=7, C3=1, H 기본 1 m | 236.80904286559885 Pa |
| C01-W | D와 동일, Vl=0.005, rhol=1200 | 539.876823725352 Pa |
| C01-F | Vl=0.005, rhog=5, rhol=1200, mug=5e-5, voidage=0.68, specific_area=260, C1=32, C2=7, C3=1, H 기본값 | 0.6394323542746928 m/s |

출처: https://fluids.readthedocs.io/fluids.packed_tower.html (각 함수 Examples). 문서상 wet 예는 원 논문과 일치한다고 표시된다. 이 예의 상수는 Mellapak 250.X 보정값이 아니다. 이 수치를 공정 실험 정답 또는 실측 팬 전력으로 취급하지 않는다. 코드가 수치적으로 동일한 결과를 내는지 확인할 뿐이다.

Known defect 근거: 문서는 Robbins 상관식의 참고 Perry 식에 지수 오기가 있다고 명시한다. 구현이 문헌 예를 따른다는 설명을 확인하되, 자체 구현에서 같은 오기를 반복하지 않도록 식과 예제에 모두 대조한다. 현재 배포 버전의 C103 관련 미해결 코드 결함 전체: not found; 이슈 목록(https://github.com/CalebBell/fluids/issues)은 채택 시 버전별 검토 대상이다. flooding 근 탐색 실패 및 비물리 해는 domain error로 표기한다(프로젝트 테스트 제안).

### 6.2 C02: Modelica Buildings (공용 시설 팬·펌프)

LBNL 및 기여자, Modelica Buildings Library. https://github.com/lbl-srg/modelica-buildings ; https://github.com/lbl-srg/modelica-buildings/blob/master/Buildings/legal.html . BSD 3-clause. 저장소의 release 표시에서 14.0.0(2026-10-05)을 확인했으나 현재 프로젝트 FMI 환경과의 호환성 시험은 not found. 전체 다운로드 byte/파일 수는 not found. 모델을 고정한 tag로 내려받고 OpenModelica에서 컴파일하거나 FMU로 내보내는 것은 후속 구현 제안이다.

| 참조 | 역할/검증 | 원문 URL |
|---|---|---|
| Movers.Data.Generic | 압력/유량 및 전력/효율 곡선 record, 제조사 성능 자료 입력 방식 | https://build.openmodelica.org/Documentation/Buildings.Fluid.Movers.Data.Generic.html |
| Movers.SpeedControlled_y | 실제 속도를 입력받는 팬/펌프; 네트워크 운전점에 적합 | https://build.openmodelica.org/Documentation/Buildings.Fluid.Movers.SpeedControlled_y.html |
| Movers.FlowControlled_m_flow | 유량 강제 모드, 계측 유량을 입력으로 주는 장치 하위 시험에 적합 | https://build.openmodelica.org/Documentation/Buildings.Fluid.Movers.FlowControlled_m_flow.html |
| FlowMachineInterface | 곡선 보간, 유체/전기/축동력 정의, 수치적 보정 | https://build.openmodelica.org/Documentation/Buildings.Fluid.Movers.BaseClasses.FlowMachineInterface.html |
| Characteristics.pressure/power | 속도 유사법칙과 spline 검산 | https://build.openmodelica.org/Documentation/Buildings.Fluid.Movers.BaseClasses.Characteristics.pressure.html ; https://build.openmodelica.org/Documentation/Buildings.Fluid.Movers.BaseClasses.Characteristics.power.html |

Known limitation: FlowControlled_m_flow는 닫힌 댐퍼 등에 유량을 강제하여 비현실적으로 큰 압력/전력이 생기는 상황을 막기 위해 dpMax 초과에서 종료한다. 문서는 기본 dpMax가 선언 곡선의 최대 압력값의 두 배라고 명시한다. 따라서 강제 유량 모델의 정상 종료만으로 실제 포집 서비스가 달성되었다고 판정하지 않는다. FlowMachineInterface는 zero-flow/zero-pressure 끝점 추가, 선형 외삽, 내부 수치 저항 및 역방향의 유체 동력 regularization을 기술한다. 모델이 만들어낸 끝점이 실측 곡선은 아니다. 실제 오동작 목록·우리 환경의 FMI 재현성·습식 배기 팬의 물성/부식 영향은 not found. 출처: 위 두 모델 문서.

권장: 공정 분기 유량을 알고 주입하는 M01 조건 시험과, 팬 속도 및 네트워크 저항에서 유량을 예측하는 시설 시험을 분리한다. 두 모델이 같은 유량을 산출하도록 강제해서 성공을 선언하지 않는다.

### 6.3 C03: PHREEQC — 세정액 평형/용량의 독립 계산 참조

David L. Parkhurst, C. A. J. Appelo (2013), *Description of input and examples for PHREEQC version 3*, USGS Techniques and Methods book 6, chap. A43, 497 p., https://doi.org/10.3133/tm6A43 ; https://www.usgs.gov/publications/description-input-and-examples-phreeqc-version-3-computer-program-speciation-batch . 소프트웨어 배포 https://www.usgs.gov/software/phreeqc-version-3 ; 가이드 https://water.usgs.gov/water-resources/software/PHREEQC/documentation/phreeqc3-html/phreeqc3-2.htm .

공식 배포에는 v3.8.6-17100 소스 archive, database, examples 및 IPhreeqc/PhreeqcRM이 열거된다. 배포 archive의 정확한 크기 및 목표 데이터베이스 종별 엔트리 수는 not found. 설명서 크기 4.2M로 기재. USGS의 기존 v2.3.0 모델 카탈로그는 CC0로 표시한다(https://data.usgs.gov/modelcatalog/model/bfe7c962-f093-4130-b6bc-93f398cda76c); v3의 소스와 각 database 파일의 별도 권리 고지를 확인해야 하므로 전체 제3자 데이터까지 CC0로 단정하지 않는다.

액체 평형, 가스-물 평형, 종 분포, 이온 강도와 활동도 모델 및 지정한 반응식을 독립 계산하는 데 활용한다. 액체의 분석 조성과 온도·초기 pH/알칼리도를 고정해 C*와 가용 당량 계산을 검산할 수 있다. 데이터베이스에 목표 종·활동도 모델이 있는지 점검하며, gas phase를 직접 통과시키는 흡수기의 전달 계수, 젖음, 탑 차압, fan power는 이 모델이 검증하지 않는다. 해당 M01/M02 용액별 PHREEQC 재현 입력 deck, F/HF 및 SO₂의 실측 독립 검산 결과와 버전별 알려진 해당 물질 오류는 not found.

### 6.4 C04: IDAES — 기액 역류 전달 및 수치 이산화의 오픈 참조

IDAES Process Systems Engineering Framework, https://github.com/IDAES/idaes-pse ; 라이선스 https://github.com/IDAES/idaes-pse/blob/main/LICENSE.md (BSD 3-clause 형식); MEA column 문서 https://idaes-pse.readthedocs.io/en/1.13.2/reference_guides/model_libraries/power_generation/carbon_capture/mea_solvent_system/unit_models/column.html ; 코드 https://github.com/IDAES/idaes-pse/blob/main/idaes/models_extra/column_models/MEAsolvent_column.py .

코드의 저자 필드는 Paul Akula, John Eslick, Anuja Deshpande, Andrew Lee, Douglas Allan으로 표시된다. 해당 main 소스 조회 시 2243행, 81.3 KB이다. 코드 전체의 설치 크기, 고정 릴리스의 관련 테스트 파일 수 및 독립 실행 결과는 not found. 위 문서 버전(1.13.2)과 main 구현은 같다고 가정하지 않고, 실제 설치 버전에 대응하는 문서·test를 고정한다. 구현 파일의 TODO 문구는 docstring 누락을 명시한다. 실측 값이 아닌 정답 상수와 solver 성공 여부를 물리 검증의 증거로 등록하지 않는다.

이 코드/문서는 기체와 액체의 역류 접촉, 기하/패킹 면적·공극률, 입구 몰유량/조성/압력/온도 및 반응 증진 처리의 참조이다. CO₂와 MEA 반응 전용 구현이므로 이를 직접 HF/HCl 모델로 바꿔 넣지 않는다. 동일한 단순 평형·경계·계수를 지정한 모델 비교, 격자 및 수지 확인에 한정한다. SO₂용 설정/공개 M250.X 적합 패키지 및 특정 화학계의 독립 hold-out 데이터는 not found. 구버전/신버전 IDAES의 해당 구현 간 결과 차이도 미시험이다.

## 7. (e) held-out validation: 실제 공개 표를 사용하는 계획

### 7.1 시험 계약의 분리

우선 M01을 취득해 후향 정상 검증을 만들고, M04 팬 곡선 검증과 C01 수치 회귀를 별도 수행한다. M01의 6개 표를 무작위 행 분할하면 동일 조건의 인접 지점이 양쪽에 퍼지기 쉬우므로 온도·액체·시험군 단위로 나눈다(본 연구의 설계 선택). 논문의 원저자 Set A/B/C는 이미 보정과 새로운 조건 시험을 분리했다. 다만 같은 논문 저자·장치이므로 독립 연구팀 재현과 같지는 않다. 출처: https://doi.org/10.1016/j.cherd.2020.06.031 .

| 시험 ID | 입력 | 예측 관측량 | 판정하는 범위 |
|---|---|---|---|
| NUM-DRY/WET | §6.1의 문서 예제 및 단위 | Pa, m/s | 코드/단위 회귀만 |
| M250-HYD | M01 first-set, 선택 gas/liquid 부하 hold-out | ΔP_bed [Pa] | M250.X 정상 수력 |
| M250-H60 | M01 Tables 3,6, inlet 60°C block 전체 | SO₂ C_out [ppmv], ΔP_bed [Pa], pH_out [pH unit] | 온도 블록 일반화(외삽) |
| M250-HCHEM | M01 Table 4 전체를 별도 잠금 | SO₂ C_out, ΔP, pH_out | 새 액체 조성; 필요한 입력 없으면 INCOMPLETE |
| FAN-QP | M04 characteristic 일부 곡선 포인트를 블록 단위 잠금 | 압력 [Pa] vs actual flow [m³/s]; 가능하면 독립 shaft/electric W | 독립 팬 곡선; 전력 열이 없으면 미판정 |
| PLANT-TIME | M03 전체 별도 일자 또는 사건창 | ppmvd, 질량률, 적산 kg, 시간 정렬/품질 플래그 | 관측 파이프라인 |
| FAB-DYN | 실제 팹 설비 입력 이력·초기 상태 | 전후 농도, 실제 전달 유량, Pa, kW/kWh, 용수 및 약품 | 완전 독립 현장 검증; 현 데이터 not found |

근거 데이터: https://doi.org/10.1016/j.dib.2020.106383 ; https://fluids.readthedocs.io/fluids.packed_tower.html ; https://zenodo.org/records/23943494 ; https://www.epa.gov/system/files/documents/2023-08/BCP%20Ingredients%20Feb%202023%20Stack%20Test.pdf . 시험 ID 및 분할은 제안이며 실제 실행하지 않았다.

### 7.2 M250-H60의 재현 가능한 입력 이력

데이터 설명을 기준으로 Table 3(증류수) 및 Table 6(알칼리 첨가 합성 해수)의 60°C block을 잠근다. 2개 액체 × 3 inlet levels × 4 liquid feeds의 예상 24 조건이다. 25/40°C의 동일 액체 정상 조건과 첫 실험군만 사전 보정 자료로 사용하고 60°C는 외삽 성능을 별도 판정한다. 각 행의 초기 액체 온도는 표에 기재된 25°C, 기준 Q_G=32 m³/h(1.13 m/s), C_in=500,1000,2000 ppmv, Q_L=40,70,100,130 L/h, T_G=60°C이며, RH와 액상 pH 등 정확한 입력은 해당 행의 원값을 사용한다. Table 6의 액체는 200 mg/L NaOH 첨가 합성 해수(표 제목)이다. 출처: https://doi.org/10.1016/j.dib.2020.106383 ; https://www.scribd.com/document/885817944/dataset-flagiello .

공개 표의 데이터는 정상 상태이다. 장치에서 실제로 어떤 순서/시간 간격으로 이 조건들을 가했는지 not found. 그러므로 24개 독립 정상 케이스를 재생하는 것이 올바른 입력 이력이다. 각 케이스는 같은 상수를 안정 상태까지 유지하고, 수렴 후 관측값만 비교한다. 시뮬레이터의 정상 판정 예시(프로젝트 제안): 마지막 연속 5 ticks 동안 C_out과 ΔP가 각각 사전에 등록한 허용오차의 1/10 이하만 변하면 종료. 물리 시간 자체의 검증은 아니다. 최대 실행시간 및 수렴 실패 규칙을 먼저 고정하고 nonconverged 결과를 누락하지 않는다. 동적 30초 step의 시작/도달 시간에 대한 실측 진실은 not found. 단일 정상 셀은 곧바로 해석적/정상 해를 평가할 수 있다.

독립 데이터 담당자는 출판된 표에서 입력 열과 출력 열을 분리한 뒤, 모델 제작자에게 입력 파일만 전달한다. 출력 파일에는 C_out, ΔP/Z, pH_out, 온습도 등만 저장하고 hash를 고정한다. 본 보고서는 원문에서 일부 25/40°C 사례를 보았으며 공개 논문의 전체 결과는 접근 가능하므로 완전히 미공개 블라인드 실험이라 부르지 않는다. 결과 열람 이력을 별도 기록해야 한다. 실제 밀봉 파일 생성 및 재현 실행은 하지 않았다.

예측 관측량은 다음과 같다. 1차는 C_out 및 ΔP_bed, 2차는 pH_out 및 온도(모델이 지원할 경우), 농도 제거율 percentage points(단위/기준 동일 가정), 기체 유체 동력 W는 파생 출력만. 측정 팬 전기 입력/펌프 입력 없음으로 전력 검증은 not found. 액체 조성, 압력 및 온습도 입력이 불완전하면 필요한 예측을 non-evaluable로 표시한다. 보정 과정에서 hold-out 출구 pH를 입력으로 넣어 제거율 정확도를 평가하지 않는다.

### 7.3 오차의 정의, 계측 한계와 수용 계약

출력 j의 관측 z_j, 예측 zhat_j를 정의한다.

$$e_j=\hat z_j-z_j,\qquad MAE=\frac1n\sum_j |e_j|,\qquad RMSE=\sqrt{\frac1n\sum_j e_j^2}.$$

n은 사전 등록한 해당 출력의 유효 관측 조건 수이다. 누락/검열/수렴 실패 수를 따로 보고한다. 농도 오차는 ppmv, 압력은 Pa(표의 mbar/m는 먼저 전체 bed ΔP로 환산), pH는 pH unit, 효율은 percentage points, 시설 전력은 W/kW, 적산은 kWh이다. n의 분모로 반복 행을 늘려 독립 실험 수로 착각하지 않는다. 농도와 차압을 같은 가중치로 한 수치에 합치지 않는다.

농도비 제거율의 1차 표준불확도(독립, 유량 동일 조건)는

$$u_\eta^2=(u_{out}/C_{in})^2+(C_{out}u_{in}/C_{in}^2)^2.$$

같은 계측기 또는 공통 기준 조건의 공분산은 별도로 포함한다. 겉보기 계수 k_app의 1차 전파(독립 가정)는

$$u_{kapp}^2=\left(\frac{u_G}{Z}\right)^2\left[(u_{C_i}/C_i)^2+(u_{C_o}/C_o)^2\right]+\left(\frac{k_{app}}{u_G}u_{u_G}\right)^2+\left(\frac{k_{app}}{Z}u_Z\right)^2.$$

u_X는 표준불확도이며 정확도 한계와 동일하지 않다. 각 계측기 교정/표준불확도/공분산/샘플 반복성이 확보되지 않으면 합성 표준불확도는 not found. 표기된 accuracy를 균등 분포 한계로 가정해 sqrt(3)으로 나누는 것은 별도 명시적인 Type B 가정이 필요한 경우에만 사용한다. 근거: NIST TN 1297, https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; M01 계측 사양 https://pmc.ncbi.nlm.nih.gov/articles/PMC7575844/ ; Fluke 사양 https://www.fluke.com/en/product/building-infrastructure/indoor-air-quality-testing/fluke-922 .

수용 계약: 실제 사용자 목적별 허용 오차 δ_C, δ_P 등을 **출력 열람 전에** 정한다. 실제 제품의 허용오차는 not found. 공정 위험/비용 의사결정을 구분할 최소 차이를 기준으로 설정하되 관측 불확도가 그보다 작아야 한다. 예를 들어 M250 실험의 개발 단계 예시로만 δ_C=30 ppmv, δ_P=15 Pa, δ_pH=0.3을 임시 후보로 설정할 수 있다. 이는 문헌 허용기준도 규제 수용한계도 아니다. 고제거 저농도 경우에는 30 ppmv가 사용 목적에 부적절할 수 있으므로 별도의 저농도 계약이 필요하다. 전기 입력 δ_W/δ_kWh는 현장 팬 데이터 확보 및 의사결정 요구 확정 후 사전 등록한다.

독립이라고 가정한 합성 validation uncertainty는 u_val²=u_exp²+u_input²+u_num²이고 U_val=k u_val(포함인자 k는 사전 정의)로 둔다. 보수적 예시 규칙은 |e|+U_val≤δ 이면 PASS, |e|-U_val>δ 이면 FAIL, 나머지 INCONCLUSIVE이다. U_val을 계산할 정보가 없으면 UNCERTAINTY_INCOMPLETE로 보고하고 승인된 보수적 상한이 없는 경우 PASS를 부여하지 않는다. 이 규칙은 프로젝트 제안이다. ASME/NIST가 위 단일 합격식을 강제하는 것은 아니다. 참고: https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty .

모델 버전/hash, data split/hash, 장치 ID, 사용한 화학/수력 계수, solver/Δt, 관측 시간창, 포함/제외/검열 규칙 및 δ/U 계산 방식을 기록한다. 결과에 맞춰 계수를 조정하면 해당 hold-out은 더 이상 독립 자료가 아니며 새로운 hold-out을 마련한다. RMSE/정확도/실제 합격 결과는 not found(본 조사에서 시뮬레이터 실행하지 않음).

### 7.4 아직 필요한 진짜 동적 팹 검증

실제 공정 수요, branch delivered flow, Q_G, Q_L, 가스 inlet, pH/적정 alkalinity, 용수/약품, fan rpm 및 전력을 같은 시간축으로 기록하고 모델 초기 상태 및 출구 농도/차압/전력은 블라인드 정답으로 분리한다. 실험 절차 예시(프로젝트 제안): 안전 승인된 정상 운전 영역의 기존 운영 로그에서 baseline → 공정 수요 변화 → 정상 제어 범위 내 액체 공급 변화 → 복귀/회복의 전체 기간을 하나의 held-out run으로 고른다. 입력의 구체값과 길이는 실제 설비 로그/센서 응답시간으로 사전 확정해야 한다. 실제 공개 팹 연속 데이터 및 초기 상태는 not found. 새로운 hazardous gas 노출 시험을 권장하는 것이 아니며 안전 승인된 로그만 사용한다. 입력을 30초 틱으로 재생할 경우 원 시간 창과 센서 지연을 맞추고, 공용 팬 전력은 시설 경계에서 한 번만 적산한다. 관련 자료: M03 시계/교정 https://www.epa.gov/system/files/documents/2023-08/BCP%20Ingredients%20Feb%202023%20Stack%20Test.pdf ; A01 동적 시나리오 https://www.data.gov.uk/dataset/aa5127ac-8be7-4226-9b7f-57f3871d69bb/towards-more-flexible-power-generation-with-ccs-c2-214-dynamic-and-steady-state-data-from-2016 ; C02 https://github.com/lbl-srg/modelica-buildings .

## 8. 연구 라이브러리 등록 및 실제 구현 순서

아래는 제안 스키마이다. 원 데이터의 의미를 보존해야 하며 자료 타입마다 서로 다른 판정을 둔다.

| 필드 그룹 | 필수 내용 |
|---|---|
| identity | evidence_id, device_id, source DOI/URL, authors/year/venue, record_version, table/page/row/column, source hash |
| rights | access_status, license_id, license_URL, attribution, redistribution_allowed/unknown |
| boundary | packed bed / whole scrubber / stack / fan / local branch / facility, pressure_tap_pair, sampling locations |
| gas | Q value/unit/basis/T_ref/p_ref, actual p,T,RH, species, in/out concentration basis, flow pairing, sample timestamp/window |
| liquid | Q recirculation/feed/makeup/bleed 각각, T, pH, composition, titrated alkalinity, initial volume, species inventory |
| measured outputs | concentration, dP_per_length, bed_dP, shaft_power/electric_power, QA/QC |
| uncertainty | accuracy vs resolution vs LOD/LOQ vs SD vs expanded U, units, coverage, calibration ID, clock offset, valid/missing/estimated/censored flags |
| test | train/test group, concealed-output hash, input replay, solver settings, domain constraints, acceptance contract, actual result |
| model | units, state ownership, Kca basis and source, coefficient type, calibration bounds, pressure/fan curves, out_of_domain flag |

권장 등록 정책은 A) physical_measured, B) derived_from_measurement, C) published_correlation, D) reference_code, E) synthetic_regression, F) proposed_test를 서로 다른 타입으로 두는 것이다. M01의 ppmv/Pa는 A, k_app와 QΔP는 B, M02 상관 계수는 C, C01/C02 등은 D, 문서 예제 재현은 E, M250-H60/FAB-DYN 계약은 F로 등록한다. F가 실행되었다고 A로 바뀌는 것은 아니다. 동일 원논문과 pre-proof, M01과 M02의 중복 시험군을 독립 근거로 중복 집계하지 않는다. 출처별 라이선스를 따로 보존한다. Zenodo 권리/버전 원칙: https://about.zenodo.org/policies/ ; M01 https://doi.org/10.1016/j.dib.2020.106383 ; M02 https://doi.org/10.1016/j.cherd.2020.06.031 .

권장 실행 순서: (1) 최종 M01 표와 계측 사양을 취득하여 provisional 표시를 해제할 수 있는지 판정, (2) NUM-DRY/WET와 FAN-QP로 공통 수력/팬 코드 검산, (3) M250의 층 압력/농도 별도 보정과 H60/HCHEM 봉인, (4) M03으로 시간·희석·결측 처리 검증, (5) 액체 평형·질량 보존 및 정확한 저장/복원 회귀, (6) 실제 팹 자료가 확보되면 시설 팬과 공정 전달 서비스를 함께 검증. M250 정상 검증 성공 시에도 실제 HF/HCl의 dynamic validation은 미완료 상태로 둔다. 단계별 소스와 판정은 최종 표에 대응한다.

본 보고서의 한계와 선택: 기존 webgpt.md를 읽고 신규 M250.X 공개 데이터 논문과 소프트웨어를 우선했다. 일부 최종 논문 본문 접근은 CAPTCHA/403, PDF screenshot은 cache miss, 일부 데이터 다운로드 및 원본 압축 파일 열기는 미수행이었다. M01 표 수치 및 M02 계수는 공개 색인과 pre-proof/저자 원고 색인에서 확인한 소수 예만 제공하고 최종판 전수 확인이 필요하다고 표기했다. 라이선스 불명인 데이터는 코드와 동일한 공개 재사용 상태로 분류하지 않았다. 어떤 코드도 실행하지 않았고, 실측 계수/팬 전력의 정답 파일을 생성하지 않았다. 장치의 실제 허용오차·초기 상태가 제공되지 않아 구조화 충전 SO₂ 모형을 첫 재현 프로파일로 선택한 것은 조사자의 선택이다. 이러한 제한 아래에서는 자료 후보 및 시험 계약만 등록 가능하며 모델 전체의 독립 정확도 채택은 보류한다.

## 9. 이번 관점에서 우리 사례가 바뀌는 점 — 권고와 출처

| ID | 우리 사례의 변경/판정 | 지원 출처 URL |
|---|---|---|
| D01 | 기존 허니컴 논문 외에 M250.X 정상 농도·차압 짝 측정 프로파일을 추가(최종판 대조 필요) | https://doi.org/10.1016/j.dib.2020.106383 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7575844/ |
| D02 | 건식/습식 수력, 기막/액막 특성화, 후속 검증을 별도 시험군으로 등록; 계수 및 적용 영역 고정 | https://doi.org/10.1016/j.cherd.2020.06.031 |
| D03 | 논문 accuracy와 제조사 Fluke 정확도/분해능의 차이를 기록, U 계산 정보 부족시 미판정 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7575844/ ; https://www.fluke.com/en/product/building-infrastructure/indoor-air-quality-testing/fluke-922 |
| D04 | 배출 농도비와 질량 제거율을 분리하고 clock offset, FTIR 누락/계산 대체 및 Pitot 속도압 처리 회귀 추가 | https://www.epa.gov/system/files/documents/2023-08/BCP%20Ingredients%20Feb%202023%20Stack%20Test.pdf |
| D05 | 충전층 수력 함수는 fluids MIT 구현 및 문서 예제로 교차검산, 물리 검증과 구분 | https://github.com/CalebBell/fluids ; https://fluids.readthedocs.io/fluids.packed_tower.html |
| D06 | 공용 팬 모델은 Modelica Buildings BSD 곡선/운전점 재사용; 강제 유량은 검증 단계에만 | https://github.com/lbl-srg/modelica-buildings ; https://build.openmodelica.org/Documentation/Buildings.Fluid.Movers.FlowControlled_m_flow.html ; https://build.openmodelica.org/Documentation/Buildings.Fluid.Movers.BaseClasses.FlowMachineInterface.html |
| D07 | 독립 팬 성능곡선 후보 FAN-01을 별도 검증; 직접 시설 전력 데이터는 not found | https://zenodo.org/records/23943494 ; https://doi.org/10.1051/aacus/2020021 |
| D08 | 액체 종분포 및 반응평형은 PHREEQC, 역류 전달 수치는 IDAES 참조; 다른 화학계 계수 전이 금지 | https://www.usgs.gov/software/phreeqc-version-3 ; https://github.com/IDAES/idaes-pse/blob/main/idaes/models_extra/column_models/MEAsolvent_column.py |
| D09 | 폐수 자료와 시간별 시설 배출을 보조 증거로만 등록, 전력/제거율의 동시 실측으로 오인 금지 | https://zenodo.org/records/14731203 ; https://campd.epa.gov/data/bulk-data-files |
| D10 | 온도/화학 블록 단위 hold-out, 사전 허용오차 및 관측 불확도 계약 고정; 실제 팹 동적 시험 별도 확보 | https://doi.org/10.1016/j.dib.2020.106383 ; https://www.data.gov.uk/dataset/aa5127ac-8be7-4226-9b7f-57f3871d69bb/towards-more-flexible-power-generation-with-ccs-c2-214-dynamic-and-steady-state-data-from-2016 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty |
