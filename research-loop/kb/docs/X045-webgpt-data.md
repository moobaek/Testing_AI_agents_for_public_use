---
id: X045-webgpt-data
question_id: X045
domain: manufacturing-processes
source: webgpt-data
title: 금속 적층 제조의 잔류응력과 변형
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #22 — 다른 제조 산업에서도 축약 물리 모델이 실측 잔류응력과 형상 오차를 예측하는지 시험할 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X045 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# LPBF 층별 잔류응력·변형 모델 — 재사용 가능한 증거와 재현 시험 설계

조사일: 2026-11-28. 대상: 금속 레이저 분말베드융합(LPBF)의 공통 물리 엔진 어댑터. 이 글은 모델의 일반 이론을 다시 조사하는 글이 아니라 데이터, 입력 덱, 공개 코드, 재현 패키지 및 경쟁 과제를 실제 검증 자산으로 도입하기 위한 보완 보고서다. 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X045/webgpt.md (읽은 blob SHA 3e7b17b495c7b1d483182c999db066ab9117c2eb)의 상세 수식·문헌·2022 정답 표와 중복을 줄였다. Deep Research는 사용하지 않았다.

## 0. 결론 — 변위와 응력의 승인 등급을 분리하는 이유

**첫 채택 후보는 층/영역 활성화 + 열전도 축약 + 온도 의존 탄소성 또는 고유변형률 + 절단 후 재평형이다.** 그러나 공개 데이터를 기준으로 한 증거 등급은 다음과 같이 분리해야 한다.

| 자산 | 당장 검증 가능한 것 | 당장 검증할 수 없는 것 |
|---|---|---|
| AMB2022-01 IN718 입력·RS·PD | 실제 장비 계획/열로그, XZ 중간면 두 잔류 탄성변형률 성분, 부분 절단 후 6점 처짐 | 완전 3D 독립 응력 텐서, 새 CAD 전이, 장비 총 전력 |
| AMB2018-01 IN625 | contour 법선응력 수치, 회절 탄성변형률, 별도 처짐 목표 | IN718 동일 계수 전이 및 임의 형상 성능 |
| AMB2022-04 MaCTO 및 IN718 물성 데이터 | 독립 재료 곡선과 제한된 온도·방향 전이 | 용융점까지 전 물성, 부품 응력/처짐 자체 |
| 공개 코드/입력 덱 | 열·기계 방정식의 구현 재현, 격자 수렴, 상대 속도, 교차 솔버 검증 | 그 자체만으로 실험 정확도·생산 승인 |

근거: https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems ; https://www.nist.gov/ambench/chal-amb2018-01-rs ; https://www.nist.gov/document/amb2018-01-625-cbm-b2-p3contourl7stressestxt ; https://doi.org/10.18434/mds2-2681 ; https://github.com/kAbdleghafar/TPMSsuite/blob/main/docs/literature_benchmarks.md .

이번 조사에서 특히 유용한 신규 증거는 TPMSsuite 개발자의 공개 IN625 브리지 재현 기록이다. 열기계 모델의 자유단 처짐은 실측 대비 −3.3%인데 부품 contour 응력 RMSE는 168 MPa, 다리의 중성자 변형률 상관계수는 0.22다. 고유변형률 모델은 한 점의 처짐을 보정하여 일치시켰는데도 해당 응력 RMSE가 136 MPa이다. 이 수치들은 동료심사된 독립 검증이나 우리 엔진의 실행 결과가 아니라 저장소 저자의 자체 결과다. 그래도 단일 처짐으로 응력을 승인하면 안 되는 재현 가능한 반례 후보로 가치가 있다. https://github.com/kAbdleghafar/TPMSsuite/blob/main/docs/literature_benchmarks.md .

판정 구분: **확립** = 공식 측정/공개 자산 또는 보존법칙과 측정 정의. **통상** = 층 묶음, 국소→거시 고유변형률, 솔버 교차 검증 등 사용되는 접근. **논쟁/제한** = 다른 재료나 형상에도 같은 축약 계수가 적용된다는 주장, 계산과 계산의 일치가 실험 정확도라는 주장, 공개된 정답을 보면서 조정한 결과가 블라인드라는 주장. **제안** = 이 글에서 작성한 검증 계약·임계값·도입 우선순위. 이미 공개된 데이터의 재해석은 가능하나, 데이터 내용·라이선스·원본 출처 확인과 실제 다운로드/실행은 구별한다.

가정: 소변형, 준정적, 정상 융합된 부품의 거시적 열이력·잔류 탄성변형률·응력·변위가 목표다. 균열, 기공 생성, 키홀, 상변태, 피로 수명은 별도 모델과 별도 증거가 필요하다. 본 조사는 공개 페이지, 텍스트 파일, 공식 데이터 카탈로그 및 코드 저장소 README/문서를 읽은 조사이지 바이너리 전체 다운로드나 새 솔버 실행 보고서가 아니다. 미확보는 not found로 명시한다.

## 1. 획득·재사용·고정: 데이터 패키지를 먼저 정의한다

### 1.1 획득 경로와 크기 표기의 규칙

공식 시작점 세 곳 모두 확인했다.

- NIST 데이터 DOI 인덱스: https://www.nist.gov/ambench/direct-am-bench-data-links-and-referencing-guidance
- 2022 과제 및 측정 결과: https://www.nist.gov/ambench/am-bench-2022-challenge-problems-and-measurement-results
- 미국 정부 측정 데이터 카탈로그: https://catalog.data.gov/dataset/am-bench-2022-residual-elastic-strain-residual-stress-and-part-deflection-measurements-for

데이터 카탈로그의 resource 수는 본문 파일만이 아니라 SHA256 sidecar·중복 파일명·문서도 포함하므로 독립 시편 수나 측정 포인트 수와 같지 않다. 아래 수는 조사 당시 카탈로그 표시 규모이고 파일별 정확한 byte 수가 확인되지 않은 경우 not found로 둔다. NIST AM-Bench 데이터 관리 설명은 일부 자료가 1 TB를 넘는다고 설명하고 SciServer 이용 안내를 제공한다. 이것은 모든 AMB2022-01 자료가 1 TB라는 뜻이 아니다. https://www.nist.gov/ambench/am-bench-data-management-systems ; https://sciserver.org/support/getting-started-ambench . 2022 검색 포털 https://ambench2022.nist.gov/ 와 메타데이터 자산 https://doi.org/10.18434/mds2-2933 도 활용 후보이다.

### 1.2 라이선스는 논문·데이터·스크립트·라이브러리별로 확인

NIST 공개 데이터 정책: https://www.nist.gov/open/license . 미국 정부 저작물에 관한 미국 내 권리 규정과 미국 외 사용 허가 조건, 출처 및 수정 사실 표시, 보증 부재, 제3자 자료 예외를 확인할 것. 데이터가 공개됐다고 무조건 CC0 또는 MIT로 기록하지 않는다. 개별 파일에 추가 조건이 있으면 해당 조건을 보존한다. AM-Bench MaCTO 스프레드시트의 과제 범위 사용 안내도 과학적 적용 제한으로 별도 저장한다(아래 §3). 라이선스 조건의 법적 해석과 물성의 과학적 적합성은 서로 다른 승인 문제다.

GitHub 저장소는 공개 열람 가능하다고 소스의 복제·수정·배포 허가가 생기는 것이 아니다. LICENSE 원문 및 파일별 권리, 의존 라이브러리를 확인한 뒤 도입한다. https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository . 저장소 크기는 GitHub REST 응답의 size 필드(KB)를 그대로 적는다. 실제 checkout/압축 다운로드 크기, 예제 계산 메모리, 데이터셋 포인트 수와는 다르다. https://docs.github.com/en/rest/repos/repos#get-a-repository .

제안하는 manifest 필드: asset_id, DOI, landing_url, distribution_url, retrieved_at, source_version, sha256_expected, sha256_actual, bytes, license_url, third_party_notes, specimen_id, alloy/lot, geometry_hash, machine, build_id, measurement_state, coordinate_frame, unit, uncertainty_type, valid_mask, split_role, observation_operator_version. 모든 원본은 수정 없이 저장하고 단위·좌표 변환본은 파생 파일로 생성한다. 바이너리 다운로드/해시 검증 실적은 이번 조사에서 not found(미실행)이다.

## 2. AM-Bench 2022: 최소 재현 가능한 IN718 패키지

### 2.1 실제 입력/측정 파일 계약

| ID·획득 | 크기·형식 | 검증에 사용할 수 있는 것 | 사용 제한·결함·라이선스 |
|---|---|---|---|
| D22-I: https://doi.org/10.18434/mds2-2607 ; https://catalog.data.gov/dataset/am-bench-2022-3d-build-modeling-challenge-description-data-amb2022-01 | 카탈로그 61 resources(부속 포함), STEP/HDF5/CSV/PDF 등, 실제 byte 수 not found | 전체 기판 배치, 개별 브리지, XYPT 명령 경로, 분말 정보, 열전대, 제출 템플릿 | 명령=실제 흡수열은 아님. 장비 벽전력·완전한 고온 물성 not found. NIST 정책 https://www.nist.gov/open/license |
| D22-T: https://doi.org/10.18434/mds2-2715 ; https://catalog.data.gov/dataset/am-bench-2022-measurement-results-data-3d-builds-in-situ-thermography-and-data-processi-01 | 29 resources, 열화상/처리 스크립트, 정확한 bytes not found | 열이력, TAM/SCR 비교, 관측량 산출 과정 | 열화상은 내부 온도·흡수율 직접 실측이 아님. MATLAB 처리 예제의 실행 환경 별도 필요, 실제 실행 not found. NIST 정책 https://www.nist.gov/open/license |
| D22-M: https://doi.org/10.18434/mds2-2711 ; https://catalog.data.gov/dataset/am-bench-2022-residual-elastic-strain-residual-stress-and-part-deflection-measurements-for | 27 resources(해시 포함), EDD TXT/XLSX/TIF, 설명 PDF; 2248 측정 위치 및 6개 PD 목표 | B7-P3의 XX/ZZ 회절 탄성변형률, B7-P2 절단 처짐 | 비슷한 V2 파일명 주의; YY 및 독립 응력 수치 파일 not found. NIST 정책 https://www.nist.gov/open/license |
| D22-G: https://doi.org/10.18434/mds2-2767 | 단면/CT, bytes·파일 수 not found | 실제 형상·내부 구조 확인, CAD와 다른 기하 진단 | 응력 직접 관측 아님, CT 분해능/분할 오차 별도. NIST 정책 https://www.nist.gov/open/license |
| D22-S: https://doi.org/10.18434/mds2-2617 | AMB2022-02 스캔 변경 입력, bytes not found | 다른 스캔 설정 재생, 열 모델 민감도 | 동일 합금의 별도 형상에 대한 응력+처짐 정답 완전 세트 not found. NIST 정책 https://www.nist.gov/open/license |

직접 획득 URL(기존 보고서의 목록에서 이번 재현 작업에 필요한 최소 세트와 전체 기판 CAD를 선별):

- README: https://data.nist.gov/od/ds/mds2-2607/2607_README.txt
- 전체 기판 배치: https://data.nist.gov/od/ds/ark:/88434/mds2-2607/CAD_Geometry/AMB2022-01-AMMT-PlateLayoutAssy.STEP
- 개별 CAD: https://data.nist.gov/od/ds/ark:/88434/mds2-2607/CAD_Geometry/AMB2022-01-AMMT-PartCAD.STEP
- 명령 경로: https://data.nist.gov/od/ds/ark:/88434/mds2-2607/Scan_Strategy/AMB2022-01-AMMT-XYPT_v1.h5
- RS 위치 및 제출 서식: https://data.nist.gov/od/ds/ark:/88434/mds2-2607/ChallengeSubmissionTemplates/CHAL-AMB2022-01-RS%20submission%20template.csv
- B6/7/8 열전대: https://data.nist.gov/od/ds/ark:/88434/mds2-2607/Thermocouples/AMB2022-01-AMMT-B6-Thermocouple.csv ; https://data.nist.gov/od/ds/ark:/88434/mds2-2607/Thermocouples/AMB2022-01-AMMT-B7-Thermocouple.csv ; https://data.nist.gov/od/ds/ark:/88434/mds2-2607/Thermocouples/AMB2022-01-AMMT-B8-Thermocouple.csv
- 결과 설명 v1.1: https://data.nist.gov/od/ds/mds2-2711/AMB2022-01-RS-PD%20measurement%20results_v1.1.pdf
- EDD V2 TXT: https://data.nist.gov/od/ds/ark:/88434/mds2-2711/Solution%20data%20for%20CHAL-AMB2022-01-RS_v1.0/AMB22_EDD_results_V2.txt
- EDD V2 XLSX: https://data.nist.gov/od/ds/ark:/88434/mds2-2711/Solution%20data%20for%20CHAL-AMB2022-01-RS_v1.0/AMB22_EDD_results_V2.xlsx

README/카탈로그에 AMB2022_EDD_results_V2와 AMB22_EDD_results_V2 같은 유사 명칭이 있다. v1.1 설명 PDF가 가리키는 파일을 기본으로 선택하고 동등성은 실제 SHA256으로 판정할 것(두 바이너리가 실제 동일한지 not found). PDF 텍스트와 카탈로그는 열람했지만 웹의 PDF 페이지 이미지 요청은 cache miss로 실패했다. 파일 내부 전체 행·열, 실제 HDF5 데이터셋 schema 및 byte 크기는 not found. D22-T의 AMB2022-01-XYPT-ExampleMatlabPlots 및 AMB2022_01_3DBuildLayer_TAMandCR_Calcs_v2는 카탈로그에서 찾은 처리 코드 이름이다. MATLAB 라이선스/버전·재실행 일치 여부는 not found. https://catalog.data.gov/dataset/am-bench-2022-measurement-results-data-3d-builds-in-situ-thermography-and-data-processi-01 .

### 2.2 층 시작 전에 사용할 입력과 사후 관측의 분리

NIST 과제는 IN718 브리지의 기판 위 배치, 동일 명목 형상, 다리/오버행/내부 분말이 있는 구조를 정의하고 X/Y 방향 교대 스캔 및 공정 시간을 제공한다. 출처: https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems . Zhang et al. (2024), Integrating Materials and Manufacturing Innovation 13, 185–200: 공칭 285 W, 960 mm/s, hatch 110 µm, layer 40 µm, D4σ 77 µm. https://doi.org/10.1007/s40192-023-00338-y . 이 조건은 benchmark input이며 유효한 공정 창 전부가 아니다.

제안하는 레이어 데이터 인터페이스:

| 시점 | 필드(단위) | 읽을 데이터 |
|---|---|---|
| k 시작 전 | CAD slice mask, h_k[m], support/plate, 예정 P[W], path[m], v[m/s], on/off, dwell[s] | D22-I, HDF5/STEP, recipe |
| k 시작 전 | 이전 상태 T[K], 활성 요소, u[m], εᵖ/ε*[-], 열/기계 물성표 E,σ_y[Pa], ρ[kg/m³], c_p[J/(kg K)], k_th[W/(m K)], α[K⁻¹] | 이전 저장 상태, 독립 물성 시험 |
| k 종료 후 | 실제 로그, 열전대 T(t), 열화상, TAM/SCR | D22-I/T, 관측 위치 및 시간 정합 |
| 냉각/절단 후 | residual elastic strain, stress, ridge displacement | D22-M, 사후 검증 라벨만 |

위 시점 규칙은 데이터 누출을 막기 위한 제안이다. 예정 로그를 사용하는 사전 forecast와 실제 기록을 사용하는 replay를 분리한다. 누락된 고온 물성이나 기판 접촉을 다른 시편의 결과에 맞추며 추정한 뒤 이를 독립 측정값으로 표기하지 않는다.

### 2.3 공식 경쟁 과제와 실제 점수 산출 가능 여부

| 과제 | 측정 상태 및 관측량 | 공개 규모·점수 재현 상태 |
|---|---|---|
| CHAL-AMB2022-01-RS | B7-P3, 기판 부착, XZ 중간면 Y=2.5 mm, XX/ZZ 회절 탄성변형률 | 2248 측정 위치, 제출 템플릿에서 제외 좌표 지정. 공식 평가는 평균 오프셋 조정 후 패턴 비교; 실제 유효 행 수 not found(파싱 미실행) |
| CHAL-AMB2022-01-PD | B7-P2, EDM 부분 절단 전후 CMM datum 상대 높이 | 6개 리지, 자유단 가중 RMS. 가중치 정확한 값 및 구현 검증 not found |
| CHAL-AMB2022-01-TAM/SCR | 열화상으로 용융 관련 온도 초과 시간 및 응고 후 냉각률 | D22-T 원본 및 스크립트, 공식 픽셀 선정·계산 재현 미실행 |

출처: https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems ; https://data.nist.gov/od/ds/mds2-2711/AMB2022-01-RS-PD%20measurement%20results_v1.1.pdf ; Phan, Șeren, Das, Ko, Nygren, Levine (2025), Integrating Materials and Manufacturing Innovation 14, 14–24, https://doi.org/10.1007/s40192-024-00388-w ; Praniewicz, Fox, Tarr (2023), Integrating Materials and Manufacturing Innovation 12, 386–396, https://doi.org/10.1007/s40192-023-00310-w .

측정 라벨은 해석 내부 변수를 그대로 읽는 것이 아니다. 회절 게이지 체적의 방향별 탄성변형률을 평균한다.

$$
\varepsilon^{diff}=(d-d_0)/d_0,\qquad
\hat\varepsilon_i={\int_{V_{g,i}}w_i(\mathbf{x})\,\mathbf n_i^T\boldsymbol\varepsilon^e(\mathbf{x})\mathbf n_i\,dV\over\int_{V_{g,i}} w_i(\mathbf{x})\,dV}.
$$

d,d0는 동일 단위 격자 간격, V_g는 게이지 체적[m³], n은 측정방향 단위벡터, w는 가중치, ε는 무차원(µε=10⁻⁶). 이 관측 연산자는 위 측정 원리를 반영하는 구현 제안이다. EDD의 보수적 불확실성 약 100 µε, 긴 게이지 방향 약 3.2 mm 등의 근거는 위 Phan et al. 논문이다. 점별 정확한 공분산 not found. 두 성분으로 세 축의 완전한 응력을 유일하게 역산할 수 없다. PD는 $\delta_i=z_{i,cut}-z_{i,before}$ [mm]로 동일 datum에 정합한다. 2022 리지 1~6 목표는 −0.003, 0.016, 0.183, 0.523, 1.058, 1.809 mm, 결과 문서 U=0.004 mm(k=2), 후속 논문 U=0.0043 mm(k=2). 출처: 위 v1.1 PDF와 Praniewicz et al. DOI. 작은 δ의 상대오차는 불안정하므로 mm 절대오차를 우선한다.

중요: D22-M 제목에는 stress가 포함되고 NIST 상세 과제에는 neutron 및 contour 측정 수행이 명시되지만, 2022 공개 답안 중 독립 contour stress/중성자 기반 세 방향 수치·불확실성 파일을 특정하지 못했다(not found). 공개 EDD 결과를 MPa로 환산해 별도의 독립 stress label로 복제하는 것은 금지한다. 2022 P2/P3는 명목상 동일 CAD의 별도 시편이므로 A/B 형상 전이 검증이 아니다.

## 3. 추가 확보한 독립 측정 자산 — 2018 IN625와 물성 데이터

### 3.1 D18-RS: 실제 MPa 단위 contour 파일

**신규 핵심:** NIST 2018 자료에서 실제 텍스트 응력 수치 파일을 찾았다. https://www.nist.gov/document/amb2018-01-625-cbm-b2-p3contourl7stressestxt → https://www.nist.gov/system/files/documents/2023/07/21/amb2018-01-625-cbm-b2-p3_contour_l7_stresses.txt . 헤더에는 AMB2018-01-625-CBM-B2-P3, L7의 평균 contour stress, X 방향(긴 축 방향), 열 Y(mm), Z(mm), Stress(MPa), 2018-05-14, UC Davis Mike Hill이 명시되어 있다. 웹 텍스트 표시 총 3614줄(헤더 포함), 파싱된 유효 데이터 행 수/byte 수 not found. 실제 한 예시 데이터 행은 Y=9.5 mm, Z=19.7 mm, σxx=100.89 MPa이다. 측정 정의와 원본 수치가 직접 연결되는 regression fixture로 쓸 수 있다. 해당 행의 값 자체를 독립 시편 전체 대표값으로 해석하지 않는다.

원 논문: Phan, Strantza, Hill et al. (2019), Elastic residual strain and stress measurements and corresponding part deflections of 3D additive manufacturing builds of IN625 AM-Bench artifacts, Integrating Materials and Manufacturing Innovation 8, 318–334. https://doi.org/10.1007/s40192-019-00149-0 ; https://www.nist.gov/publications/elastic-residual-strain-and-stress-measurements-and-corresponding-part-deflections-3d . 절차 문서 https://www.nist.gov/document/20180519amb2018-01-rs-mechpdf (PDF 이미지 열람 실패). 응력별 표준/확장 불확실성의 완전 수치 파일 not found. NIST 공개 정책 https://www.nist.gov/open/license 적용 여부 및 UC Davis 등 제3자 자료의 개별 재사용 조건은 원문 확인 필요; 해당 TXT의 별도 라이선스 선언 not found.

D18-RS는 IN625 브리지의 특정 단면·정상 응력 성분 검증용이지 전체 3D tensor·전 위치의 독립 실측이 아니다. 좌표 Z에 기판 높이가 포함될 수 있어 2022의 국소 z 좌표와 바로 합치면 안 된다. 측정 영역 및 part/plate 마스크를 분리한다. 계측 절차에서 정의된 평활화/절단면 공간 해상도를 보존한다.

### 3.2 D18-ε 및 D18-PD

| 자산·출처 | 획득/규모 | 검증 및 결함 |
|---|---|---|
| 2018 중성자 잔류 탄성변형률 https://www.nist.gov/ambench/chal-amb2018-01-rs | 탭 구분 X,Z, εyy, εxx, εzz 등; 위치 mm. 공개 DOI https://doi.org/10.18434/mds2-3052 ; https://catalog.data.gov/dataset/am-bench-2018-residual-elastic-strain-measurements-of-3d-additive-manufacturing-builds-of- 에 51 resources | 같은 위치의 3 방향 성분을 비교 가능하나 d0 및 회절 탄성상수, gauge volume, 시편 ID 필요. 실제 전체 행 수/bytes not found. NIST 공개 정책 https://www.nist.gov/open/license |
| 2018 synchrotron https://www.nist.gov/ambench/results-chal-amb2018-01-rs-part-residual-strains | 표기된 X,Z 및 방향별 normal/shear 자료; 파일 크기 not found | 45° 관측값과 공학 전단 γxz 정의 구분. 단순 열변형률로 비교 금지. 별도 파일 라이선스 not found |
| 2018 PD https://www.nist.gov/ambench/chal-amb2018-01-pd | 11 리지; 리지당 3점과 기판 2점의 측정 설계(총 55점); IN625 B1-P3 자유단 리지1 1.276 mm, 15-5 B3-P3 1.168 mm | 2022 리지6 자유단과 인덱스 반대. 기판 절단 조건·기준면 다름. 공개 전체 수치 XLSX 및 좌표별 U not found; 원문 사용 조건 https://www.nist.gov/open/license |

2018의 15-5와 IN625를 한 합금으로 합치지 않는다. 두 부품의 기하가 유사하더라도 재료 전이 시험과 기하 전이 시험은 별개다. 2018 입력 설명 https://www.nist.gov/ambench/amb2018-01-description . 추가적으로 NIST 2018 bare-track(AMB2018-02) 데이터 페이지에는 AMMT 측정 레이저 출력 정정 사항이 있다: 공칭 A 150 W 대신 137.9 W, B/C 195 W 대신 179.2 W. https://www.nist.gov/ambench/benchmark-test-data . 이는 해당 bare-track 조건의 정정이지 2018 CBM 브리지 또는 2022 IN718 출력에 적용할 보정계수가 아니다. 카탈로그 내 공칭값·실측값·정오표를 분리 저장해야 한다는 직접적인 사례다.

### 3.3 재료 물성·열원 보조 데이터(응력/변형 정답과 구분)

| ID 및 URL | 크기/시험 조건·획득 | 재사용 가능 범위 / 한계 / 권리 |
|---|---|---|
| D-MaCTO: https://doi.org/10.18434/mds2-2681 ; https://catalog.data.gov/dataset/macroscale-compression-at-different-temperatures-and-orientations-chal-amb2022-04-macto | 3 resources(보정/정답 및 설명); IN625, 298/523/773 K, Y/Z 방향 압축, Z 298/773 K 보정용, 다른 조합은 예측 | 압축 곡선의 온도·방향 보간 및 blind material law 시험. 용융 근처·IN718·부품 응력 전이 불가. 파일 byte 수 not found. NIST 정책 https://www.nist.gov/open/license 및 과제 사용 안내; 개발자 재현 문서가 스프레드시트의 MaCTO 과제 한정 사용 안내를 지적함. 별도 생산 사용 승인 필요: https://github.com/kAbdleghafar/TPMSsuite/blob/main/docs/literature_benchmarks.md |
| D-Tensile: https://doi.org/10.18434/mds2-2588 ; https://doi.org/10.18434/mds2-2760 ; https://doi.org/10.18434/mds2-2768 | AM-Bench 재료기계 시험 관련 공개 자료, 개별 파일 byte/전체 행 수 not found | 인장과 압축, 다른 build와 같은 build 구분; 독립 곡선을 활용하되 해당 IN718 lot의 전 온도 데이터로 간주하지 않음. NIST 정책 https://www.nist.gov/open/license |
| D718-Mat: https://data.nist.gov/od/id/mds2-3083 ; https://catalog.data.gov/dataset/process-structure-properties-investigations-for-laser-powder-bed-fused-in718-in-the-as-bui | 932 resources(부속 포함), 2023 데이터 출판; Paper3/Meso-Load-Strain/Summary-combined-stress-strain-curves 자료 등, bytes not found | as-built IN718 공정-구조-성질 및 인장 곡선 후보. 관련 원 연구 https://doi.org/10.1016/j.actamat.2021.117464 ; https://doi.org/10.1016/j.addma.2020.101425 ; https://doi.org/10.1016/j.msea.2019.06.003 . 고온 전 구간 E, α, σy, creep의 해당 AMMT lot 실측 완전 세트 not found. NIST 정책 https://www.nist.gov/open/license |
| D718-Abs: https://data.nist.gov/od/id/mds2-3842 ; https://www.nist.gov/ambench/direct-am-bench-data-links-and-referencing-guidance | IN718 bare substrate 동적 에너지 결합 자료(공식 인덱스), 개별 파일 규모 및 실측 전체 조건 not found | 흡수율 함수의 독립 열원 후보. bare track→분말층 전이는 입증되지 않음. 개별 라이선스 not found, NIST 정책 확인 필요 |
| D-Track: Leclercq/Brailovski 공개 Borealis 데이터(2026) https://doi.org/10.5683/SP3/YSXRGA | 카탈로그의 원본 zip 125.5 KB 및 tab 12.2 KB, 단일 트랙 자료 | 트랙 형상 열원 보정 후보, 응력/변위 검증 불가. 깊이 0으로 나타난 행 중 결측 표시가 있으므로 물리적 깊이 0과 구분. 정확한 라이선스 및 전체 행 수 not found |
| D-CM247: Fatih Uzun (2026), Mendeley Data https://doi.org/10.17632/mtx63689t4.1 ; https://data.mendeley.com/datasets/mtx63689t4/1 | CM247LC as-printed/900°C 8h aging의 eigenstrain tomography 재구성, VTU/PVD 등; 실제 bytes·개별 라이선스 not found(페이지 접근 제한) | 응력/변형률/변위 파생 필드 비교 후보, 중성자 기반 재구성값 자체를 원시 독립 실측으로 중복 계수 금지. IN718/IN625 전이 불가; 원시 게이지 파일 not found |

마지막 두 자산은 정답의 핵심 근거가 아니라 추가 확보 후보로 낮은 우선순위다. 라이선스 및 원시 데이터 확인 전 복제·도입하지 않는다. 다른 alloy, machine, build, heat treatment, test orientation의 곡선을 임의로 모아 하나의 재료 카드로 만들지 않는다.

## 4. 공개 구현·재현 패키지 비교

### 4.1 저장소 단위 도입 후보

GitHub의 아래 저장소 메타데이터, README 및 선택한 문서를 직접 확인했다. 코드 실행 및 모든 의존성 라이선스 검토는 미실행이다.

| 자산 / 획득 URL | 크기 / 라이선스 | 실행·검증 용도 | 확인된 제한 |
|---|---|---|---|
| C1 Adamantine https://github.com/adamantine-sim/adamantine ; https://api.github.com/repos/adamantine-sim/adamantine | size 22154 KB; LICENSE/README는 Apache-2.0 with LLVM Exceptions https://github.com/adamantine-sim/adamantine/blob/master/LICENSE | deal.II/Trilinos/Kokkos/ArborX 기반 열기계 solver, 고체/액체/분말 상태 및 자료동화. 예제 https://adamantine-sim.github.io/adamantine/doc/examples.html ; 튜토리얼 https://github.com/adamantine-sim/adamantine-tutorials | CITATION.cff에는 BSD-3-Clause로 다른 기재 https://github.com/adamantine-sim/adamantine/blob/master/CITATION.cff ; 실제 LICENSE를 우선 검토하고 권리 불일치 확인. AMB2022 동일 물리의 독립 stress/PD 오차·속도 not found |
| C2 HERMES https://github.com/aydinalperen7/hermes-gpu-heat ; https://api.github.com/repos/aydinalperen7/hermes-gpu-heat | size 10147 KB, MIT | GPU 이동 열원, nested/multiresolution 격자 기반 열전도; GH node 재현 안내, 설정/laser path 예제. 열 모델 및 국소 열 이력의 속도 비교 | 기계 응력 solver 아님. 전체 LPBF 부품의 응력·처짐 검증 불가. 기본 예제 재료/하드웨어와 IN718 구분. 동일 하드웨어 실제 재현 not found |
| C3 TPMSsuite https://github.com/kAbdleghafar/TPMSsuite ; https://api.github.com/repos/kAbdleghafar/TPMSsuite | size 173902 KB, Apache-2.0; LICENSE https://github.com/kAbdleghafar/TPMSsuite/blob/main/LICENSE | Python tpmsfem, eigenstrain/층 활성화/열기계 및 기판 제거, pytest, 동일 CalculiX 덱 교차 검증, 2018 IN625 bridge 재현 문서 | 자체 구현/자체 검증, 저자 README에 AI 공동 개발 명시; independent review not found. 얇은 다리의 변형률·응력 집중·격자 계단 효과; 상관이 맞아도 절대오차 큼. MaCTO 이용 조건 별도 |
| C4 Opt-IS https://github.com/CMSL-HKUST/Opt-IS ; https://api.github.com/repos/CMSL-HKUST/Opt-IS | size 29743 KB, API license=null, root LICENSE not found | JAX-FEM/JAX/PETSc 기반 국소 AM 해석→고유변형률 최적화→거시 응력/절단; cantilever, dc, bridge, dc2 case YAML과 mesh | 공개 열람만 가능. 재사용 권리 not found; 라이선스 확인 전 제품에 코드 복사/배포 금지. 국소 기준은 해석값, 실측 아님. 논문/독립 실측 오차·시간 not found |
| C5 Liao GPU solver https://github.com/ShuhengLiao/AM_Thermomechanical_Solver ; https://api.github.com/repos/ShuhengLiao/AM_Thermomechanical_Solver | size 319369 KB, API license=null, root LICENSE not found | CuPy 기반 GPU 열탄소성 FE, L 형상 contour/zigzag 예제. 논문과 알고리즘 비교, 원저자 저장소 | 공개 열람과 오픈소스 허가는 다름. DED/기타 AM의 예제와 LPBF 적용 구분, AMB22에 대한 독립 수치 not found. 권리 확보 전 통합 금지 |

C1 논문: Bruno Turcksin, Stephen DeWitt (2024), Adamantine 1.0: A Thermomechanical Simulator for Additive Manufacturing, Journal of Open Source Software 9(102), https://doi.org/10.21105/joss.07017 . 지배식/문서 https://adamantine-sim.github.io/adamantine/doc/governing_equations.html . C2 논문: Aydin, Biros (2026), Computer Methods in Applied Mechanics and Engineering 452, 118673, https://doi.org/10.1016/j.cma.2025.118673 . C5 논문: Liao, Golgoon, Mozaffar, Cao (2023), Computational Mechanics 71, 879–893, https://doi.org/10.1007/s00466-023-02273-3 .

실무 제안: C1을 물리 기준 solver 후보, C2를 thermal-only 성능 대조군, C3를 경량 IS/열기계 구현과 공개 반례의 회귀 테스트 후보로 둔다. C4/C5는 알고리즘과 문서 비교에 한정하고 권리 확인 전 코드 통합을 하지 않는다. 크기나 GitHub 공개 여부로 물리 검증 등급을 결정하지 않는다.

### 4.2 입출력 및 실행 예제(실행 지시문은 검증 계획)

- C1: 설치/실행은 https://adamantine-sim.github.io/adamantine/ 의 환경·예제를 우선 사용. 동일 commit과 build options, MPI/CPU/GPU 조건, 재료 상태, activation 및 BC를 저장한다.
- C2: README와 GH_NODE_REPRO.md에서 제공하는 환경·실행 경로를 확인한다. 예: bash gh_node_scripts/create_env_gh.sh, bash gh_node_scripts/run_solver_gh.sh sim_ex1.ini path_laser_ex1.ini. 출처 https://github.com/aydinalperen7/hermes-gpu-heat . 열원 시간·좌표/물성·최고온도·용융시간·냉각속도를 공통 입력으로 변환하고 응력 출력을 요청하지 않는다.
- C3: https://github.com/kAbdleghafar/TPMSsuite/blob/main/README.md ; https://github.com/kAbdleghafar/TPMSsuite/blob/main/docs/literature_benchmarks.md ; https://github.com/kAbdleghafar/TPMSsuite/blob/main/docs/benchmarking.md . pip install -e '.[dev]' 및 pytest, examples/04_benchmark_vs_calculix.py 등의 동일 deck 테스트를 후보로 한다. 실제 실행 완료 not found. Abaqus deck 출력은 Abaqus 실실행과 다름(README에서 미검증 명시).
- C4: https://github.com/CMSL-HKUST/Opt-IS/blob/main/README.md . 예제 python workflow/run.py cantilever --dry-run (dc, bridge, dc2도 지원), 실제 해석은 dry-run 제외. am_solver/run.py → IS_solver/opt_run.py → IS_solver/run.py. 최적화의 국소 mesh node/element 순서가 reference와 일치해야 함. 최고 번호 VTU 기본 선택을 시간/물리 상태 계약과 대조할 것. 정상변형률 3성분 또는 xx=yy tying을 선택, 새 layer의 mask 활성화 및 progressive deactivation으로 절단. 출처 위 README 및 https://rshub-am.github.io/ . 자료 예제와 라이선스가 확인되기 전에는 코드 이관하지 않는다.
- C5: https://github.com/ShuhengLiao/AM_Thermomechanical_Solver README의 L contour/zigzag 예제와 논문을 비교. 실제 장비/실측 정답 파일과 일치하는 공개 run manifest는 not found.

### 4.3 공개 논문과 공개 재현 자산의 차이

OpenAM-SimCCX: Romero-Hdz, Saha, Vallikavungal, Zambrano-Robledo (2025), Materials 18(21), 4990, https://doi.org/10.3390/ma18214990 . FreeCAD/PrePoMax/Gmsh/CalculiX/ParaView 계열 재현 워크플로를 제시하고 Figshare collection https://doi.org/10.6084/m9.figshare.c.8086513 을 제공한다. 컬렉션 실제 전체 파일·개별 라이선스·크기 not found(접근 실패). 논문 공개 및 도구가 오픈소스라는 사실만으로 컬렉션 내 모든 파일 재사용이 승인된 것은 아니다. 해당 패키지의 독립 응력+처짐 블라인드 통과 및 동일 하드웨어 시간 not found.

AscentAM: Goetz, Panzer, Wolf, Bayerlein, Spachtholz, Zaeh (2024), Modelling 5(3), 841–860, https://doi.org/10.3390/modelling5030044 . 오픈소스 프로그램 기반 순차 열기계 해석, 열처리 포함 공정 체인, 두 benchmark 형상에 대한 변형 실험 검증을 논문이 보고한다. AscentAM 전체 실행 코드 저장소·license·입력/정답의 완전 재현 패키지·byte 수 not found. 따라서 문헌 비교 참고로만 분류하고 복사 가능한 솔버 목록에는 넣지 않는다.

### 4.4 실측 오차 및 계산 속도: 증거 수준을 구분한 결과표

기존 일반 조사에 포함된 수치의 나열 대신 실행 가능한 구현에 직접 연결되는 신규 정량 근거를 우선한다.

| 출처/방법 | 실측 또는 기준 결과와 수치 | 속도 및 독립성 |
|---|---|---|
| TPMSsuite, IN625 bridge, 선형 IS | 리지1 1.276 mm에 ε*xx=ε*yy=−0.00364를 보정. contour part N=987 RMSE 136 MPa, bias +23 MPa, r=0.77; plate N=2548 RMSE 84 MPa, r=0.85. 다리 neutron εxx r=0.13 | 처짐은 fitting target이므로 독립 PD 오차가 아님. 다른 관측량의 비교는 가능하나 공개 정답을 사용한 개발자 자체 평가. 벽시계 not found |
| TPMSsuite, 같은 형상의 열기계 모델 | ridge1 예측 1.234 vs 1.276 mm, −0.042 mm/−3.3%; part contour RMSE 168 MPa, bias +10 MPa, r=0.71; plate RMSE 67 MPa, r=0.87; neutron body εxx r=0.88, RMSE 608 µε, legs r=0.22; synchrotron εzz RMSE 643 µε, r=0.92 | 저자 설명상 PD에 맞춘 보정 없이 MaCTO 곡선 사용; 같은 공개 benchmark에 대한 자체 비교. 벽시계 not found |
| TPMSsuite 물성 민감도 | MaCTO 같은 build 1.234 mm(−3.3%); AMB2022 E8 인장 다른 build 1.384 mm(+8.5%); generic DED table 0.771 mm(−39.6%) | 3개 입력 선택에 따른 감도. 모든 합금의 공정 창을 정의하지 않음 |
| TPMSsuite 얇은 부위 및 단계 민감도 | 다리 변형률 상관 낮음. 시간 이산화 변경 시 자유단 1.234→1.200 mm(약 −2.8%). 균일 IS로 topology 순위를 재현 못 한 별도 비교 존재 | 정답 맞추기보다 실패 구역 분리 테스트에 유용 |
| HERMES 논문, Aydin/Biros (2026) CMAME | 열 분야 수치 비교 기준에서 G/R 약 1% 수준 정확도 보고; 실측 σ, ε, δ 오차 not found | 저자 보고 최근 열 solver 대비 10배 이상, cm급 build 단일 GPU 1시간 미만. 정확한 동일 하드웨어·격자·시간 분모는 원 논문에서 별도 재현 필요. 기계 solver의 속도 아님 |
| Liao et al. (2023) Computational Mechanics | 열탄소성 증분 해석을 GPU vectorization; 동일 LPBF 측정 σ/ε/δ RMSE 및 U not found | 논문 초록의 예제에서 GPU 구현이 CPU 버전보다 10–25배 빠름. 이는 저자의 CPU/GPU 구현 비교이며 축약 정확도 개선 배수 아님 |
| AscentAM, Goetz et al. (2024) Modelling | 두 형상 변형 실험 검증 보고. 공통 단위의 전체 측정 stress RMSE 및 데이터-코드 세트 not found | 공개 실행 패키지 및 시간 재현 not found |

TPMSsuite 전 행의 수치/분모/방법 출처: https://github.com/kAbdleghafar/TPMSsuite/blob/main/docs/literature_benchmarks.md . HERMES: https://doi.org/10.1016/j.cma.2025.118673 ; https://github.com/aydinalperen7/hermes-gpu-heat . Liao: https://doi.org/10.1007/s00466-023-02273-3 ; https://www.researchgate.net/publication/368605681_Efficient_GPU-accelerated_thermomechanical_solver_for_residual_stress_prediction_in_additive_manufacturing . AscentAM: https://doi.org/10.3390/modelling5030044 . 공개 구현의 개발자 자체 수치를 독립 실측 재현 성공으로 승격하지 않았다. 특히 IS의 calibration residual 0과 blind error 0은 전혀 다르다.

위 표에서 $r=\sum_i(\hat y_i-\bar{\hat y})(y_i-\bar y)/\sqrt{\sum_i(\hat y_i-\bar{\hat y})^2\sum_i(y_i-\bar y)^2}$ 는 Pearson 상관계수[-]. 값이 높아도 상수 bias나 크기 스케일 오류가 작다는 뜻은 아니다. 상대 처짐 오차 $e_\%=100(\hat\delta-\delta)/\delta$ [%], 분모는 해당 리지 실측 처짐이다. RMSE의 분모 N은 해당 자료의 대응점 수; TPMSsuite가 보고한 987/2548은 개발자 처리 후 점수 집합이지 원본 TXT의 전체 행 수라고 주장하지 않는다.

## 5. 축약식은 재현 가능한 최소 계산 계약으로 구현

이 절은 기존 보고서의 전체 물리 유도를 반복하지 않고, 각 식에 대응하는 공개 증거와 구현 테스트만 지정한다.

### 5.1 열수지와 이동 열원

$$
{\partial H_v\over\partial t}=\nabla\cdot(k_{th}\nabla T)+q_v,\quad
H_v=\int_{T_0}^T\rho c_p(\vartheta)d\vartheta+\rho L_f f_l(T)
$$
$$
q_L(x,y,t)={2\eta P(t)\over\pi r_b^2}
 \exp[-2((x-x_L(t))^2+(y-y_L(t))^2)/r_b^2].
$$

H_v[J/m³], T[K], t[s], k_th[W/(m K)], q_v[W/m³], ρ[kg/m³], c_p[J/(kg K)], L_f[J/kg], f_l[-], η[-], P[W], r_b[m]는 1/e² 반경, x,y,x_L,y_L[m], q_L[W/m²]. 전체 평면 적분 $\int q_L dA=\eta P$ 이며 같은 레이저를 q_v로 다시 투입하지 않는다. 기판·가스 손실과 활성 재료의 초기 엔탈피를 포함한다. 근거/비교 구현 https://adamantine-sim.github.io/adamantine/doc/governing_equations.html ; https://doi.org/10.1016/j.cma.2025.118673 ; 기존 모델 근거 https://doi.org/10.1016/j.addma.2018.05.038 .

층 묶음·영역별 열망의 제안식:
$$
{H_i^{n+1}-H_i^n\over\Delta t}=Q_{L,i}+\sum_j G_{ij}(T_j-T_i)-h_i A_i(T_i-T_g)-\epsilon_i\sigma_{SB} A_i(T_i^4-T_{sur}^4).
$$

H_i[J], Q[W], G[W/K], h[W/(m²K)], A[m²], ε[-], σ_SB[W/(m²K⁴)], Δt[s]. 단위·내부 열류 상쇄·레이저 적분을 synthetic test로 검증하고 D22-T 열화상과 D22-I 열전대는 독립 관측으로 비교한다. 이동 source의 reference C2 및 C1, 기판 열경계는 D22-I. 열화상 처리 코드는 D22-T. 흡수율의 타 조건 데이터 D718-Abs는 독립 후보이지 보정 완료값이 아니다.

유틸리티 장부는 $E_{opt,k}=\int_k P(t)dt$, $E_{abs,k}=\int_k \eta(t)P(t)dt$, $E_{wall,k}=\int_k P_{wall}(t)dt$ [J]를 구분한다. D22-I의 XYPT는 첫 항의 명령 기반 계산에는 활용하지만 나머지 두 항 실측을 보증하지 않는다. 실제 LPBF 장비 총 전력과 보조설비의 동일 build 시계열 공개 파일 not found. 참고 https://doi.org/10.18434/mds2-2607 ; https://data.nist.gov/od/id/mds2-3842 .

### 5.2 고유변형률과 탄소성·절단

$$
\boldsymbol\varepsilon=\tfrac12(\nabla\mathbf u+\nabla\mathbf u^T),\quad
\boldsymbol\sigma=\mathsf C(T):(\boldsymbol\varepsilon-\boldsymbol\varepsilon^p-\boldsymbol\varepsilon^{th}),\quad
\boldsymbol\varepsilon^{th}=\mathbf I\int_{T_{ref}}^T\alpha(\vartheta)d\vartheta,\quad
\nabla\cdot\boldsymbol\sigma+\mathbf b=0.
$$

u[m], ε[-], C[Pa], α[K⁻¹], σ[Pa], b[N/m³]. 냉각 후 IS 근사에서는 εᵖ+εᵗʰ 등 유효 비탄성 항을 $\boldsymbol\varepsilon^*$로 치환한다(추출·기준온도 정의는 모델별로 고정). 이를 열탄소성 모델의 동일 항에 중복 더하지 않는다.

$$
\boldsymbol\varepsilon^*_{k,g}=\mathbf R_{k,g}\boldsymbol\varepsilon^*_{local}\mathbf R_{k,g}^T,\qquad
\mathbf K_k \mathbf u_k=\mathbf f_k+\sum_{e\in\Omega_k}\int_{\Omega_e}\mathbf B_e^T\mathsf C_0\boldsymbol\varepsilon^*_e\,dV.
$$

R[-] 방향 회전, k 층, g 영역, Ω_k 활성 요소, B[m⁻¹], K[N/m], f[N]. 기판 절단은 구속/요소 변경 후 재평형하며 이전 활성화 및 응력 상태를 보존한다. 근거: https://github.com/CMSL-HKUST/Opt-IS/blob/main/README.md ; https://github.com/kAbdleghafar/TPMSsuite/blob/main/docs/literature_benchmarks.md ; https://doi.org/10.1016/j.addma.2021.102345 . J2 항복의 경우 $f=\sqrt{3\mathbf s:\mathbf s/2}-\sigma_y(T,\bar\varepsilon^p)\le 0$, s는 편차응력[Pa], σy[Pa], ε̄ᵖ[-]. 독립 곡선에서 입력을 고정한 뒤 D18/D22 측정과 비교한다. C1, C3, C5는 고충실도/교차 solver 후보이지 실험 그 자체가 아니다.

일반적인 보정 절차와 여기서 제안하는 우선 순서: (a) 단일 트랙/온도계로 η와 열경계 보정, (b) 독립 재료 곡선으로 기계 모델 고정, (c) A에서만 IS/MIS 또는 경계의 남은 자유도 보정, (d) B에서는 파라미터 고정. 고유변형률 상수만으로 스캔 순서·레이저 출력 변경 효과를 예측할 수 있다는 근거는 not found. 일정 IS는 이미 검증된 공정 창의 screening으로 제한한다. C3의 물성/다리 실패와 C4의 국소→거시 전달 규약이 직접 비교 근거다.

### 5.3 실패를 검출할 수 있는 테스트

| 검증 층위 | 시험 계약(제안) | 실제 공개 증거 |
|---|---|---|
| 수학적 verification | 열원 적분, 에너지 잔차, 균일 free eigenstrain → σ=0, fully restrained strain → 반력, 요소 활성화·절단 | https://github.com/kAbdleghafar/TPMSsuite/blob/main/README.md ; https://adamantine-sim.github.io/adamantine/doc/governing_equations.html |
| code-to-code | 같은 CAD/mesh/material/BC/active mask, 동일 gauge operator, 수렴한 기준 solver의 필드 차이 | https://github.com/kAbdleghafar/TPMSsuite/blob/main/docs/benchmarking.md |
| thermal validation | 독립 온도, TAM/SCR, 트랙 형상; 열원 fitting/holdout 분리 | https://doi.org/10.18434/mds2-2715 ; https://www.nist.gov/ambench/benchmark-test-data |
| elastic-strain validation | XX/ZZ 및 가능한 경우 3방향 gauge 관측 | https://doi.org/10.18434/mds2-2711 ; https://doi.org/10.18434/mds2-3052 |
| stress validation | contour 단면별 MPa RMSE·bias·위치 마스크 | https://www.nist.gov/document/amb2018-01-625-cbm-b2-p3contourl7stressestxt |
| distortion validation | 부분 절단 전후 datum 및 리지별 mm 오차 | https://doi.org/10.1007/s40192-023-00310-w ; https://www.nist.gov/ambench/chal-amb2018-01-pd |
| transfer | 다른 CAD, 새 recipe 및 alloy를 각각 별도 split, 극값/얇은 다리 필수 | https://github.com/kAbdleghafar/TPMSsuite/blob/main/docs/literature_benchmarks.md ; https://doi.org/10.1007/s40964-026-01860-z |

특정 2022 IN718 조건에서 어느 벽 두께·스캔 속도·레이저 출력 이상이면 IS가 보편적으로 실패하는 수치 창 not found. 따라서 CAD/재료/공정 signature가 검증 영역을 벗어나거나 얇은 다리·지지대 연결부의 국소 오차가 임계값을 넘으면 고충실도 solver로 전환하고 screening 결과를 최종값으로 내보내지 않는다. 과제 점수와 별도로 입력/물성 감도, 격자·묶음층·시간 간격 수렴을 요구한다.

## 6. 대회 및 재현성: 정답 공개와 블라인드의 차이

NIST AM-Bench는 실제 측정 과제와 참가자 예측/수상 정보를 분리 공개한다. 2022 수상 결과 https://www.nist.gov/ambench/am-bench-2022-challenge-submissions-and-awards ; 2018 수상 결과 https://www.nist.gov/ambench/am-bench-2018-challenge-submissions-and-awards . 2022 과제 상세 https://www.nist.gov/ambench/am-bench-2022-challenge-problems-and-measurement-results . 대회 당시의 제출 순서와 이후 공개 정답을 사용한 회귀 평가를 구분해야 한다. 참가자 전원의 실행 코드, 파라미터, 하드웨어, 좌표별 예측, 라이선스 및 실제 점수의 완전 공개 재현 패키지 not found. 수상자 정보는 검증 사례를 찾는 탐색 인덱스이며 자유롭게 재사용 가능한 코드 목록이나 동일 계산시간의 공정 인증서가 아니다.

공개 과제는 제3자 반복 시험에 좋으나 연구팀이 이미 정답을 읽었다면 완전히 미지인 외부 시험이라고 주장할 수 없다. 개발에서 비공개 evaluator가 원본 B의 라벨만 보유하도록 split을 운용하고, 기존 공개 정답을 이미 알고 있는 개발자가 입력을 조정한 경우에는 retrospective benchmark라고 기록한다. 2025 과제의 경우 신규 과제의 공정이 LPBF와 같은지 반드시 확인하고 DED를 LPBF 테스트로 바꾸지 않는다. https://www.nist.gov/ambench/am-bench-2025-measurements-and-challenge-problems .

## 7. A 보정 → B 다른 CAD 블라인드 검증 및 기각 계약

### 7.1 실제로 확보한 데이터에 맞춘 split

| split | 역할 | 판정 |
|---|---|---|
| A0 | D18/2022 MaCTO 재료 곡선, D22-I/T 열경계(해당 합금 구분) | 입력 물성/열 모델 검증; 출력의 B 라벨과 분리 |
| A1 | AMB2022-01 B7-P2 PD 또는 B7-P3 ε의 사전 지정 일부 관측 | IN718 동일 명목 형상 보정 가능 |
| B1 | A1과 다른 명목상 동일 CAD의 독립 시편/관측, 가능한 B7-P3 또는 P2의 미사용 관측 | 다른 specimen 또는 관측 종류 검증, 형상 전이 아님 |
| B2 | 2018 IN625 브리지 contour, strain, PD를 IN625 별도 재료 카드로 평가 | 독립 응력 label 확보, 2022 IN718 계수 전이 시험 아님 |
| B3 | 동일 alloy, 다른 CAD, 동일 장비/recipe, 독립 stress와 displacement 공개 정답 모두 | not found; 신규 실제 실험 또는 권리 확인된 재현 패키지 확보 전 HOLD |

근거: https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems ; https://www.nist.gov/ambench/amb2018-01-description ; https://doi.org/10.18434/mds2-2681 ; https://www.nist.gov/document/amb2018-01-625-cbm-b2-p3contourl7stressestxt . B1/B2는 개발 중간 검증에 유용하지만 B3의 대체물이 아니다. 다른 형상에서의 블라인드 통과 완료: not found/미실행.

실제 B3를 만들 때에는 A 브리지와 다른 두께/길이/오버행 또는 지지대의 CAD를 선정하고 동일 lot/장비/계측 및 명목 스캔 규칙을 유지한다. A에서 ε* 및 물성·열경계와 허용 오차를 봉인한 뒤 B의 CAD와 계획 로그만 제공하고 B 실측값은 별도 평가자가 보유한다. 합금 변경의 경우 별도 B4 실험으로 기록한다. 새 geometry의 출력 정답을 보고 수정하는 순간 새 C가 필요하다. 이 문단은 제안이지 공개 AM-Bench에 존재하는 B3를 주장한 것이 아니다.

### 7.2 평가 점수·측정 불확실성

보정 파라미터 θ, 관측 종류 m∈{T, ε, σ, δ}의 A 측정 집합 I_A,m에 대해
$$
\theta_A=\arg\min_{\theta\in\Theta}\sum_m{\omega_m\over N_{A,m}}\sum_{i\in I_{A,m}}[(\hat y_{mi}(\theta)-y_{mi})/s_{mi}]^2+\lambda\|L(\theta-\theta_0)\|^2 .
$$
N은 실제 유효 대응점 수, s는 측정 표준불확실성 또는 사전 선언 스케일(각 y와 동일 단위), ω,λ[-], L은 파라미터의 단위 정규화. N=0 관측은 학습에서 제외하되 검증됨으로 승격하지 않는다. 독립 측정 오차가 아닌 공통 d0 등의 상관은 공분산으로 다룬다.

$$
e_i=\hat y_i-y_i,\quad b={1\over N}\sum_i e_i,\quad RMSE=\sqrt{{1\over N}\sum_i e_i^2},\quad e_{\max}=\max_i|e_i|,\quad c={N_{scored}\over N_{required}}.
$$

각 단위 σ[MPa], ε[µε], δ[mm], coverage c[-]. 성분/단면/얇은 다리와 body/plate 별로 분리한다. centered RMSE는 e에서 b를 뺀 값을 사용하되 bias를 숨기지 않는다. PD 가중 RMS의 내부 정의 $\sqrt{\sum_i a_i e_i^2/\sum_i a_i}$, a_i[-]>0, 공식 2022 가중치는 not found. 임의 a_i를 NIST 공식 가중치라고 표시하지 않는다.

측정 표준 불확실성 u_m, 격자/시간 오차 u_num, 정합 오차 u_reg 및 사전 파라미터 불확실성 u_par가 독립이면 $u_c=\sqrt{u_m^2+u_{num}^2+u_{reg}^2+u_{par}^2}$, 확장 불확실성 $U=k_c u_c$ (동일 물리 단위). 상관이 있으면 공분산 전파, 이미 확장된 U는 다시 k배하지 않는다. 출처 NIST TN1297 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .

### 7.3 기존 계약을 재현 패키지에 적용하는 예

다음은 기존 일반 조사에서 제안한 내부 허용값을 이 시각에서 테스트 계약으로 이어받은 것이다. NIST 공식 합격선 또는 국제규격이 아니다. 실제 목표 제품 공차·강도 요구에 따라 승인자가 재결정해야 한다.

| 그룹 | 사전 제안 허용오차 | 증거/결측 처리 |
|---|---:|---|
| stress, 각 필수 component/path | RMSE ≤100 MPa, 지정 중요 지점 최대 ≤150 MPa | 실제 contour/회절 응력 자료와 U 필요. 2022 직접 응력 수치 not found이면 HOLD |
| elastic strain, XX/ZZ 각 성분 | RMSE ≤250 µε, |bias| ≤150 µε | 2022 보수적 U 규모 약 100 µε 참조; U 정의 및 상관 확인 |
| deflection, PD 리지별 | RMSE ≤0.05 mm, 최대 및 자유단 ≤0.10 mm | 2022 U=0.0043 mm(k=2). B3 실제 측정 U 적용 |
| 필수 coverage | 100% | 사전에 지정된 제외점만 제외; 다른 형상/성분 결측 시 HOLD |
| 격자·층 묶음·시간 수렴 | 위 목표 오차의 20% 이하를 수치오차 예산으로 제안 | 두 단계 이상 refinement, C3 재현 결과의 시간 이산화 감도 참고 |

근거: 기존 X045 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X045/webgpt.md ; 2022 계측 https://doi.org/10.1007/s40192-024-00388-w ; https://doi.org/10.1007/s40192-023-00310-w ; C3 실패/민감도 https://github.com/kAbdleghafar/TPMSsuite/blob/main/docs/literature_benchmarks.md . 표의 임계값은 전부 프로젝트 제안이다.

사전 선언된 허용치 τ와 측정·수치 불확실성 U에 대해 보수적으로 $|e_i|+U_i\le\tau_i$이면 PASS, $\max(0,|e_i|-U_i)>\tau_i$이면 FAIL, 나머지 HOLD. RMSE도 아래 하계/상계를 사용한다.
$$
R_-=\sqrt{\sum_i\max(0,|e_i|-U_i)^2/N},\qquad
R_+=\sqrt{\sum_i(|e_i|+U_i)^2/N}.
$$
R+≤τ이면 PASS, R->τ이면 FAIL, 나머지 HOLD. 개별 구간을 사용한 보수적 판정안이며 동시 95% 신뢰구간으로 간주하지 않는다.

공개 재현 결과에 적용하는 **가상 계약 예시**: TPMSsuite의 자체 결과 part contour RMSE 168 MPa는 제안 stress 명목 한계 100 MPa를 넘고, 리지1 오차 0.042 mm는 한 점 기준 0.10 mm 이내다. 그러나 2018의 모든 리지 정답, 정확한 U 및 동일 계약의 독립 실행을 확보하지 않았으므로 최종 판정은 HOLD(응력 명목 기준 불합격 신호), PD 단일점 명목 비교만 가능. RMSE=136 MPa인 보정 IS도 명목 stress 한계를 넘는다. 이를 우리 엔진의 테스트 실적으로 기록하지 않는다. 자료 https://github.com/kAbdleghafar/TPMSsuite/blob/main/docs/literature_benchmarks.md . 필수 stress/deflection 그룹 하나라도 확실한 FAIL이면 기각, 실측 부재나 불확실성 과대이면 승인 보류. 다른 CAD 전이 미실험이면 geometry-transfer-unverified.

### 7.4 속도·비용 평가(실행할 때의 계약)

$$
S={t_{ref}\over t_{reduced}},\quad
t_{total}=t_{import}+t_{mesh}+t_{calibrate}+t_{thermal}+t_{mechanical}+t_{post}.
$$

각 t[s]는 동일 하드웨어 조건의 벽시계 시간, S[-]. cold/warm cache, 코어/GPU/RAM, mesh DOF, 층/묶음 수, 입력·전처리/보정 포함 여부, 오차 계약의 합격 여부를 저장한다. HERMES 열 계산 시간과 Liao 기계 구현의 GPU/CPU 배수를 곱하여 우리 엔진의 속도를 추정하지 않는다. 출처 https://doi.org/10.1016/j.cma.2025.118673 ; https://doi.org/10.1007/s00466-023-02273-3 . DES tick과 실제 laser scan substep을 분리하고 checkpoint에는 열·활성 요소·응력/비탄성 상태·누적 광에너지·cut 이벤트와 solver version을 저장한다. 공통 물리 엔진의 실제 실행 시간·실측 accuracy·복원 동일성은 이번 조사에서 not found/미실행.

## 8. 재현 자산 도입 순서 및 남은 공백

1. D22-I/M과 D18 contour 원본의 manifest 고정, 실제 SHA256/파일 schema/좌표/단위를 확인한다. 2022 RS/PD의 유효 마스크와 2018 part/plate 영역을 구분한다.
2. D22-T와 독립 물성의 calibration split을 구축한다. 2018 레이저 정오표처럼 명령과 계측의 차이를 기록한다.
3. C1/C2/C3의 권리 및 환경을 점검하고, C3 공개 IN625 케이스를 재현한다. 실패도 그대로 저장한다. C4/C5는 license 확인 전 관찰·연구 비교에 한정한다.
4. 기존 solver와 동일 덱/동일 측정 연산자로 error/runtime 대조군을 구축한다. 독립 stress와 deflection의 계약을 만족하지 않는 solver는 screening으로만 남긴다.
5. A/B 다른 CAD, 동일 alloy의 실측 확보 및 별도 평가자 봉인 절차를 완료하기 전에는 형상 전이 승인 금지.

| 현재 미확보·결함 | 다음 판단 |
|---|---|
| 2022 RS 과제의 별도 공개 contour/neutron stress numeric 및 U | not found. EDD strain을 stress 검증으로 대체 금지 |
| 2022 PD 공식 α_i 가중치/정확한 정규화와 평가 스크립트 실행 | not found. 내부 unweighted RMSE와 구분 |
| 파일 전체 byte 수, SHA256 대조, HDF5/XLSX 실제 schema/유효 row 수, PDF 이미지 | not found/미실행; PDF 이미지 cache miss, 텍스트로 확인한 범위만 사용 |
| 동일 IN718 lot의 독립 전 온도 열·기계 물성과 실제 wall-power logs | not found; 선험값 및 측정값 분리 |
| 같은 alloy 다른 CAD의 독립 stress+PD 공개 holdout | not found; 새 계측 필요 |
| Opt-IS, Liao 공개 코드 라이선스 | not found; 재배포/통합 승인 금지 |
| Adamantine LICENSE와 citation metadata 불일치 | LICENSE의 Apache-2.0 LLVM exception 표기 확인, citation은 BSD-3-Clause; 소유자 확인 필요 |
| Figshare/OpenAM-SimCCX, AscentAM 완전 패키지 및 개별 권리·크기 | not found; 논문으로만 비교 |
| 실제 독립 실행 및 1초 실시간 보장 | not found. 저자 자체 재현과 우리 엔진 결과를 분리 |

조사 한계: 공식 NIST/정부 카탈로그와 원문, GitHub README/문서/메타데이터 등 확인 가능한 원천을 사용했다. 일부 DOI·PDF·데이터 페이지는 cache miss/접근 실패로 원문 일부 또는 카탈로그 설명에 의존했다. 저자 자체 공개 benchmark 결과를 수집했으나 전체 코드를 실행하거나 독립 정답으로 재검증하지 않았다. 본문에 기재한 다운로드 명령, 모델 선정, 데이터 분할, 임계값은 수행 계획 또는 제안이며 실제 작업 결과가 아니다.

## 9. 최종 — 이 시각이 우리 사례에 바꾸는 것 → 직접 출처

| 변경 권고 | 근거 URL |
|---|---|
| X045-D01: AMB2022 입력·열화상·RS/PD의 DOI, file hash, 시편 및 측정 상태를 별도 자산 등록 | https://doi.org/10.18434/mds2-2607 ; https://doi.org/10.18434/mds2-2715 ; https://doi.org/10.18434/mds2-2711 |
| X045-D02: 2022 EDD 2성분은 strain 승인만; 2018 실제 contour MPa TXT로 응력 검증 추가 | https://doi.org/10.1007/s40192-024-00388-w ; https://www.nist.gov/document/amb2018-01-625-cbm-b2-p3contourl7stressestxt ; https://doi.org/10.1007/s40192-019-00149-0 |
| X045-D03: 절단·datum·리지 번호와 U를 분리하여 2018/2022 측정 연산자 작성 | https://www.nist.gov/ambench/chal-amb2018-01-pd ; https://doi.org/10.1007/s40192-023-00310-w |
| X045-D04: 물성은 독립 실험의 alloy/build/방향/온도 및 과제 범위로 제한, 명령·계측 정오표 보존 | https://doi.org/10.18434/mds2-2681 ; https://data.nist.gov/od/id/mds2-3083 ; https://www.nist.gov/ambench/benchmark-test-data |
| X045-D05: Adamantine 기준 solver, HERMES 열 성능 비교, TPMSsuite 경량/실측 회귀 후보로 평가(권리 및 실행 검증 후) | https://doi.org/10.21105/joss.07017 ; https://github.com/adamantine-sim/adamantine/blob/master/LICENSE ; https://doi.org/10.1016/j.cma.2025.118673 ; https://github.com/kAbdleghafar/TPMSsuite |
| X045-D06: 처짐이 맞아도 내부 응력과 다리 strain이 틀린 공개 반례를 필수 테스트로 고정 | https://github.com/kAbdleghafar/TPMSsuite/blob/main/docs/literature_benchmarks.md |
| X045-D07: 공개 열람과 재사용 허가를 분리; Opt-IS/Liao 코드 통합은 라이선스 확인 전 금지 | https://api.github.com/repos/CMSL-HKUST/Opt-IS ; https://api.github.com/repos/ShuhengLiao/AM_Thermomechanical_Solver ; https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository |
| X045-D08: 과거 대회 재현과 새 형상 blind holdout 분리, stress/deflection 각각 U를 포함한 FAIL/HOLD 계약 | https://www.nist.gov/ambench/am-bench-2022-challenge-submissions-and-awards ; https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty |
| X045-D09: 공개 자산의 라이선스/해시·원본·정합·측정 조건과 벽시계 시간을 공통 엔진의 checkpoint/검증 기록으로 고정 | https://www.nist.gov/open/license ; https://www.nist.gov/ambench/am-bench-data-management-systems ; https://doi.org/10.1007/s00466-023-02273-3 |
