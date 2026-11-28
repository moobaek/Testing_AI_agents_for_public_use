---
id: X037-webgpt-data
question_id: X037
domain: common-engine
source: webgpt-data
title: 연성 해석의 에너지 누설 검출
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #14 — 각 해석기가 정상 종료해도 연결 경계에서 비물리적인 에너지가 생길 수 있으므로 검증이 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X037 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X037 보완 연구 — FMI 공동 시뮬레이션 결합 경계의 인공 에너지 생성: 재사용 가능한 검증 근거

조사 기준일: 2026-11-28. 대상: TAKT 공정 독립 공통 물리 엔진.

## 0. 요약 및 기존 보고서와의 차이

기존 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X037/webgpt.md (blob 37505d0a5964c27715602eade49950323666ed97)을 GitHub 플러그인으로 읽었다. 그 보고서에는 ECCO 원리, 원 논문의 현가장치 수치, 포트 정의, 열용량 두 개 및 단일 조화진동자의 자체 해석 시험 설계, FMI 3.0.2의 실행 계약이 이미 있다. 이번 문서는 그 결론을 반복하지 않고 **실제로 취득할 수 있는 외부 아티팩트, 그 안의 코드와 검사문, 라이선스, 크기, 참조해의 독립성, 결함 및 재현 절차**를 중심으로 보완한다. 기존 문서에 없는 preCICE, DaRUS, Schüller 등의 논문, FMI Cross-Check, FMPy, Twin Houses와 산업 챌린지를 새로 확인했다. 기존 자료인 OSP는 공개 예제가 있다는 서술에서 더 나아가 태그가 붙은 구현 파일과 실제 테스트 코드를 읽었다.

**가장 중요한 새로운 결론은 다음 세 가지다.**

1. OSP libcosim v0.11.0의 ECCO는 논문의 정규화식을 그대로 구현한 기준 정답 프로그램이 아니다. 부호를 제거한 전력 차이를 사용하고, 전달된 에너지 대신 최대 잔차 에너지를 분모의 상대 항에 사용한다. 이 버전은 ECCO 알고리즘 자체의 상태 저장/복원을 지원하지 않는다. 따라서 우리 엔진에 그대로 연결해 합격/불합격 판정의 기준으로 삼으면 안 된다. 다만 실제 양측의 변수를 언제 읽는지, 가변 스텝을 어떻게 구현하는지 확인하는 좋은 실행 가능한 비교 대상이다. 소스: https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/src/cosim/algorithm/ecco_algorithm.cpp
2. 외부 검증의 가장 경제적인 출발점은 OSP의 두 FMU와 별개로 확보한 **DaRUS 2023 재현 패키지(3개 파일, ZIP 표시 약 8.0 MB)** 및 preCICE 진동자이다. 독립 해석해와 Python/FMI 교차 실행이 가능한 공개 사례다. 열 쪽은 preCICE 분할 열전도 manufactured solution이 적합하다. 그러나 기본 preCICE 진동자는 암시적 반복 결합이고 힘-힘을 교환하므로 ECCO 직접 시험으로 자동 분류하면 안 된다. 출처: https://doi.org/10.18419/DARUS-3549 ; https://precice.org/tutorials-oscillator ; https://precice.org/tutorials-partitioned-heat-conduction
3. 이러한 자료는 **수치적 결합 검증(verification)**을 강화하지만 공장 장비 실험 타당성(validation)을 대신하지 않는다. 물리 측정으로 별도 확인할 수 있는 열 동역학 자료로 Twin Houses의 CC BY 4.0 두 데이터셋을 찾았다. 그러나 그 자료도 FMI 경계에서 양측 독립 열량을 매 통신 스텝마다 측정한 데이터는 아니다. 실제 공장 건조/반응 장비에서 ECCO 경계 에너지 생성량의 정답을 제공하는 공개 데이터는 not found. 출처: https://doi.org/10.15129/8a86bbbb-7be8-4a87-be76-0372985ea228 ; https://doi.org/10.15129/94559779-e781-4318-8842-80a2b1201668

조사 방법: Deep Research 미사용. 일반 웹 검색으로 FMI 명세/공식 안내, 저자 논문, 연구기관 데이터 등록부, 프로젝트 문서 및 GitHub 소스를 확인했다. 공개 소스는 필요시 GitHub 플러그인으로 직접 읽고 API 트리의 파일 크기를 확인했다. **이 보고서 작성 중에는 FMU 바이너리나 압축 데이터를 실제 내려받아 실행하지 않았으며, 시험 성공률·재현 오차·계산시간을 측정했다고 주장하지 않는다.** 데이터셋 등록부에서 확인한 크기와 GitHub API에서 확인한 크기를 구분한다. 라이선스는 아티팩트별로 확인했고, 접근 가능하다는 것이 자유로운 재배포를 뜻하지는 않는다. 공개 근거를 찾지 못한 경우는 not found로 기재한다.

### 0.1 증거의 분류와 채택 조건

| 등급 | 아티팩트의 종류 | 판정 가능한 것 | 판정하면 안 되는 것 |
|---|---|---|---|
| A | 정확한 해석해, manufactured solution과 실행 코드 | 부호·단위·적분·상태 오차·관측 수렴차수 | 실제 장비 물성 및 예측 정확도 |
| B | 다른 구현의 FMU/수치 참조/재현 패키지 | API 상호운용, 알고리즘 회귀, 독립 구현 간 차이 | 참조 코드 자체가 반드시 정확하다는 주장 |
| C | 실측 입력 및 출력, 측정 불확실성과 독립 실험 | 해당 실험 범위의 예측 정확도 | 측정하지 않은 경계의 수치 에너지 오차 식별 |
| D | 공개 논문 표, 초록, 설명·경진대회 | 알고리즘 선택의 근거, 재현 목표 | 원시 데이터나 실행 결과를 확보했다는 주장 |

이 분류는 본 연구의 제안이다. FMI 공식 검증 도구도 각 도구가 확인하는 사항이 다르므로 복수 도구를 추천한다(https://fmi-standard.org/validation/). 정확한 해석해를 제공하는 외부 사례는 https://precice.org/tutorials-partitioned-heat-conduction 및 https://github.com/precice/tutorials/tree/master/oscillator ; 실측 비교 사례는 https://doi.org/10.1080/19401493.2015.1064480 에 근거한다.

## 1. 공개 근거 목록 — 취득, 권리, 규모, 시험 범위

크기는 명시한 파일/패키지의 다운로드 표시 또는 GitHub REST API의 바이트 수이다. 코드 저장소 API의 size 필드는 KB 단위 저장소 크기 정보이며 실제 ZIP 크기, 설치 용량 또는 데이터 샘플 수가 아니다. API 원문: https://docs.github.com/en/rest/repos/repos#get-a-repository ; https://docs.github.com/en/rest/git/trees#get-a-tree . 별도 표기 없는 샘플 수/오류 이력은 not found. 다음 표의 모든 URL은 원자료 또는 배포기관이다.

| ID | 아티팩트, 취득 방법 및 고정점 | 권리·규모 | 검증하는 것 / 하지 못하는 것 |
|---|---|---|---|
| D01 | OSP libcosim v0.11.0, C++ 소스와 CTest; 태그 체크아웃. https://github.com/open-simulation-platform/libcosim/tree/v0.11.0 ; https://github.com/open-simulation-platform/libcosim/releases/tag/v0.11.0 | MPL-2.0. 아래 §3의 3개 ECCO 시험 소스 및 2개 FMU. 저장소 API size 15,377 KB(조회 당시 전체 저장소; 태그 압축 크기 아님) https://api.github.com/repos/open-simulation-platform/libcosim | 실제 비반복 가변 간격 구현의 비교; 열·반응의 범용 보존 모니터 인증 불가 |
| D02 | OSP quarter_truck. https://github.com/open-simulation-platform/libcosim/tree/v0.11.0/tests/data/fmi2/quarter_truck | MIT, 2 FMU 370,085 및 371,421 B. https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/tests/data/fmi2/quarter_truck/LICENSE ; https://api.github.com/repos/open-simulation-platform/libcosim/git/trees/v0.11.0?recursive=1 | 힘/속도 결합과 스텝 변화, 파서와 시계 검증; 원 논문 수치와 같은 구현이라는 보장 없음 |
| D03 | libcosimpy, Python 래퍼 및 테스트. https://github.com/open-simulation-platform/libcosimpy ; https://github.com/open-simulation-platform/libcosimpy/blob/master/tests/test_ecco_algorithm.py | MPL-2.0. 테스트 파일 3,906 B, D02와 동일 파일명·크기의 두 FMU. https://api.github.com/repos/open-simulation-platform/libcosimpy/git/trees/master?recursive=1 ; 정확한 바이너리 동일성은 해시 비교 전 not found | 호출 및 구성 반복 실행. D01과 독립 알고리즘 구현은 아님 |
| D04 | Willeke, Schneider, Uekermann (2023), DaRUS V1. https://doi.org/10.18419/DARUS-3549 ; https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi%3A10.18419%2Fdarus-3549 | LGPL-3.0-or-later, 3개 파일, ZIP 표시 8.0 MB; 상세 §4 | FMU/Python 진동자 및 FMU/OpenFOAM 움직이는 원통. 기준 결과 포함. 실측 자료 아님 |
| D05 | Willeke (2023), 학위논문 복제 자료, DaRUS V1. https://doi.org/10.18419/DARUS-3408 ; https://doi.org/10.18419/opus-13130 ; https://b2find.eudat.eu/dataset/a8c4e39d-ca82-5069-8835-1b75ca9279b9 | 등록 메타데이터에서 7개 파일, byte size 474464/115380/125247/1653085/57537/1779/55188. 파일별 상세 권리 not found; openAccess 표시만 확인 | 이전 버전 재현/변경점 조사. D04의 원통 사례가 개정되었으므로 혼합 금지 |
| D06 | preCICE-FMI runner, pip install fmiprecice 또는 소스 빌드. https://precice.org/tooling-fmi-runner ; https://github.com/precice/fmi-runner | LGPL-3.0(저장소 메타데이터), size 245 KB(저장소 지표). https://api.github.com/repos/precice/fmi-runner | 다른 FMI importer를 통한 교차검증. 전체 메시/배열 결합 및 ECCO 직접 제어 인증은 불가 |
| D07 | preCICE oscillator, 공개 Python 및 C FMU 모델, 참조 계산 및 실행 스크립트. https://github.com/precice/tutorials/tree/master/oscillator ; https://precice.org/tutorials-oscillator | 튜토리얼 저장소 LGPL-3.0, FMU 기반 Reference-FMUs 코드는 BSD-2-Clause. https://github.com/precice/tutorials/blob/master/oscillator/solver-fmi/fmu/README.md ; https://github.com/precice/tutorials ; 소스별 크기 §4.2 | 2질량/3스프링의 정확해, 강성비/시간 세분화. 기본 force-force 연결은 ECCO power bond 그대로는 아님 |
| D08 | preCICE 분할 열전도 및 공개 유체-고체 예제. https://github.com/precice/tutorials/tree/master/partitioned-heat-conduction ; https://precice.org/tutorials-partitioned-heat-conduction | LGPL-3.0 저장소, 전체 size 90,365 KB(저장소 지표) https://api.github.com/repos/precice/tutorials ; 열전도 FEniCS 핵심 파일 9,811 B. 개별 케이스 ZIP not found | 공간 경계의 온도/열유속 및 참조장 검증. 기본 사례는 열원이 있고 PDE 결합이므로 단열 열용량 시험과는 다름 |
| D09 | Modelica Association Reference-FMUs v0.0.42, ZIP 배포. https://github.com/modelica/Reference-FMUs/releases/tag/v0.0.42 ; https://github.com/modelica/Reference-FMUs/releases/download/v0.0.42/Reference-FMUs.zip | BSD-2-Clause, ZIP 4,455,975 B (릴리스 API https://api.github.com/repos/modelica/Reference-FMUs/releases/latest 확인). 저장소 https://github.com/modelica/Reference-FMUs | FMI API, 이벤트/직접전달/강성 ODE 검사. 물리 결합 보존 그 자체는 검증하지 않음 |
| D10 | FMI Cross-Check 보관 저장소, 플랫폼별 FMU 및 ref.csv/ref.opt. https://github.com/modelica/fmi-cross-check | 저장소 size 1,542,987 KB(https://api.github.com/repos/modelica/fmi-cross-check); 전체 FMU/행 수 not found. 루트 LICENSE는 Cross-Check 시험 목적 제한; 일반 오픈소스 아님. https://github.com/modelica/fmi-cross-check/blob/master/LICENSE.txt | 다양한 exporter/importer의 상호운용 회귀. 독립 참값 또는 FMI 3.0 호환성 인증은 아님 |
| D11 | FMPy (Dassault Systèmes), pip 설치. https://github.com/CATIA-Systems/FMPy ; https://fmi-standard.org/validation/ | BSD-2-Clause 코드, 일부 헤더/아이콘/내장 솔버 권리 별도. https://github.com/CATIA-Systems/FMPy/blob/main/LICENSE.txt ; size 17,193 KB (https://api.github.com/repos/CATIA-Systems/FMPy), wheel 크기 not found | FMI 1/2/3, CS/ME, 모델 XML과 별도 실행. 자체 ECCO 검증 도구 아님 |
| D12 | Kyllingstad (2025), Error estimation and step size control with minimal subsystem interfaces 연구 코드, SINTEF Ocean AS 데이터 등록. https://www.sintef.no/en/publications/publication/019d6cb1720c-fc51bc71-8775-40da-8983-503d708ef9e8/ ; https://doi.org/10.60609/n0a1-2t41 | 등록 확인; 실제 다운로드, 파일 목록, 크기, 라이선스, 해시 not found(DOI 접근 실패) | 성공적으로 취득하기 전 실행 근거로 쓰지 않음; 논문의 pseudocode는 이용 가능 |
| D13 | Strachan (2015, 2016) Twin Houses Empirical Dataset 실험 1/2, Strathclyde. https://doi.org/10.15129/8a86bbbb-7be8-4a87-be76-0372985ea228 ; https://doi.org/10.15129/94559779-e781-4318-8842-80a2b1201668 | 양쪽 CC BY 4.0, 데이터 ZIP 85.1/93.5 MB, 실험사양 PDF 1.1/2.01 MB | 동적 열 예측의 실측 비교. FMI 포트의 양측 실제 전력 정답은 없음 |
| D14 | Bosch CPS Challenge 2026, https://github.com/boschresearch/CPSChallenge ; https://2026.rtas.org/program/ | AGPL-3.0, 저장소 size 6,500 KB(https://api.github.com/repos/boschresearch/CPSChallenge), FMI 2.0 CS Windows 64 사전 컴파일 FMU; 개별 FMU 바이트 not found | 통신 스케줄/지연이 피드백 제어에 미치는 영향. 경계 에너지 보존 점수 없음. 직접 ECCO 경쟁과 구분 |

범위 선택: D01–D11을 직접 재현 연구의 중심으로 삼고, D12는 취득 보류, D13은 물리 정확도 별도 트랙, D14는 피드백·시간 처리의 확장 스트레스 시험으로만 둔다. 경쟁 사이트에 올라온 점수나 다운로드 수를 정확도 증거로 간주하지 않는다.

## 2. 재현용 최소 수식과 데이터 계약 (일반 보고서의 이론을 실행 가능한 형태로 제한)

### 2.1 필수 관측량

FMI 3.0.2 (Modelica Association, 2024-11-27), §2.2.7, §2.4.2–3, §4.1–4.4 및 연결 예제 §4.3.5: https://fmi-standard.org/docs/3.0.2/ . 규격의 소스/명세와 FMU 자체의 권리는 별개다. 구체 배포본은 https://github.com/modelica/fmi-standard/releases/tag/v3.0.2 를 참고하고, 이번 조사에서 해당 배포 자산 크기 및 명세/소스 각각의 라이선스 원문까지는 not found. FMI 규격이 특정 ECCO 구현이나 보존 허용치를 강제한다는 근거도 not found.

두 모델 A/B가 한 무저장 경계에서 만나며, 양측에 들어오는 전력의 부호를 양(+)으로 통일한다. 통신점 t_n [s], 실제 통신 간격 h_n=t_(n+1)-t_n [s]. 역학 병진은 노력변수 F [N]와 흐름변수 v [m/s], 회전은 토크 [N m]와 각속도 [rad/s]다. 전력 단위는 W. 열전도는 직접 열전달률 Qdot [W]를 사용한다. 온도 [K]와 Qdot의 곱은 W가 아니다. 유체 수송은 별도 질량 장부 [kg/s] 및 유동 방향에 맞는 질량유량×비엔탈피 [kg/s × J/kg]를 사용한다. 근거: https://arxiv.org/abs/1602.06434 ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Thermal.HeatTransfer.Interfaces.HeatPort_a.html ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Fluid.UsersGuide.ComponentDefinition.FluidConnectors.html .

$$
R_P(t)=p_A^{in}(t)+p_B^{in}(t),\quad
R_{E,n}=\int_{t_n}^{t_{n+1}}R_P(t)\,dt.
$$

R_P [W], R_E [J]. 양수는 인공 생성 방향, 음수는 누출 방향. FMU의 실제 사용 입력과 종료 출력이 독립적으로 있어야 한다. 같은 전력을 복사해 양쪽에 부호만 다르게 저장하면 잔차가 자동으로 0인 가짜 감시기가 된다. 구간 중간 자료가 없으면 정확한 적분값은 알 수 없다는 것이 핵심이다. 원 논문에서 제안한 끝점 직사각형 추정과 후속 논문의 매끄러운 선도항 적분을 별도 실험으로 구현한다.

$$
\widehat R_{E,n}^{right}=h_n R_P(t_{n+1}^-),\qquad
\widehat R_{E,n}^{lead}\simeq\frac{h_n R_P(t_{n+1}^-)}{m+2}.
$$

m은 입력 외삽 차수, 0차 유지(ZOH)는 m=0. 후자는 시작점 결합 일치 및 매끄러운 선도항 지배 가정. FMU에서 누적 포트 일/열을 노출할 수 있으면 두 누적량의 구간 증분을 더해 별도 참조값을 만든다. 자료: Sadjina, Kyllingstad, Pedersen, Skjong (2017), Engineering with Computers 33, 607–620, https://doi.org/10.1007/s00366-016-0492-8 ; https://arxiv.org/abs/1602.06434 ; Kyllingstad, Sadjina, Skjong (2025), Simulation Modelling Practice and Theory 145, 103209, §2.3.3 https://doi.org/10.1016/j.simpat.2025.103209 ; https://arxiv.org/html/2406.17353v1 .

### 2.2 독립 로그 스키마 (제안)

| 필드 묶음 | 형식/단위 | 재현에 필요한 이유 |
|---|---|---|
| case_id, source_version, fmu_sha256, master_sha, solver, tolerances | 문자열 및 값 | OSP, preCICE, 우리 코드의 서로 다른 구현을 구분 |
| bond_id, A/B instance, reference, causal role, orientation, SI conversion | 변수명/정수/부호/단위 | 포트 순서와 단위 오류 탐지 |
| n, t_start, h_requested, t_end_actual, h_taken, event, status | s 및 상태 | early return/스텝 불일치를 기록 |
| u_A_applied, u_B_applied, y_A_pre_transfer, y_B_pre_transfer | 원단위 및 SI | 새 연결값으로 갱신하기 전에 실제 사용값을 보존 |
| p_A_in, p_B_in, R_P, R_E_right, R_E_lead, delta_W_A, delta_W_B | W, J | 부호 있는 잔차와 적분 추정량 비교 |
| error_norm_ecco, error_norm_osp, h_next, clamped, controller_history | 무차원 및 s | 논문 방식과 라이브러리 방식의 차이 분리 |
| x_ref, x_numeric, H_store, W_external, Q_dissipation, measurement_sigma | 변수별 단위, J | 상태오차, 실제 소산, 수치 생성, 계측 불확실성 분리 |

위 스키마는 제안이다. 필요한 FMI 호출·실제 반환시각은 https://fmi-standard.org/docs/3.0.2/ §4, 비교할 OSP 구현의 처리 순서는 https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/src/cosim/algorithm/ecco_algorithm.cpp 에 따른다. FMI의 가변 통신 스텝 지원 플래그와 상태 저장 지원 플래그는 별개이며, 중간 갱신은 지원할 때만 사용한다. FMI 2 FMU의 경우 해당 버전 명세에 맞춰 확인한다(https://fmi-standard.org/docs/2.0.4/).

## 3. OSP ECCO 실제 소스 감사 — 가장 직접적인 새 발견

### 3.1 구현과 재현 방법

OSP libcosim v0.11.0, 2025-03-31 릴리스 설명에서 ECCO 레퍼런스 구현과 OspSystemStructure 설정을 추가했다고 확인했다. https://github.com/open-simulation-platform/libcosim/releases/tag/v0.11.0 . 루트 코드는 MPL-2.0, quarter_truck FMU는 MIT 별도 권리. 두 FMU를 소스 프로젝트에서 추출하여 사용할 경우 해당 MIT 고지를 유지한다.

재현 권고: 태그 v0.11.0으로 체크아웃하고 실제 CMake/Conan 설정을 보존한다. 공식 README는 Conan 2.x, CMake, CTest 사용 및 LINUX/GCC, Windows/Visual Studio 빌드를 설명한다. https://github.com/open-simulation-platform/libcosim ; v0.11.0 태그의 README와 실제 의존성 고정은 별도 확인해야 한다. 빌드 예시는 공식 설명을 따른 아래 순서다(환경에 맞는 preset 사용, 본 조사에서 실행하지 않음).

    git clone https://github.com/open-simulation-platform/libcosim.git
    cd libcosim
    git checkout v0.11.0
    conan remote add osp https://osp.jfrog.io/artifactory/api/conan/conan-local
    conan install --build=missing .
    cmake --preset=conan-release -DLIBCOSIM_BUILD_TESTS=ON
    cmake --build --preset=conan-release
    ctest --preset=conan-release -R ecco --output-on-failure

Python에서는 https://github.com/open-simulation-platform/libcosimpy/blob/master/README.md 의 EccoParams 및 add_power_bond 설정과 pytest 사용법을 따른다. README의 버전과 실제 설치한 래퍼/네이티브 라이브러리 호환을 잠근다. Windows/Linux 이외 특정 Apple Silicon 네이티브 사전 빌드 및 v0.11.0 FMU들의 OS/아키텍처별 바이너리 목록은 이번에 압축 파일을 열지 않았으므로 not found.

| 파일(태그 v0.11.0) | 크기 B | 실제 확인 내용 |
|---|---:|---|
| include/cosim/algorithm/ecco_algorithm.hpp | 3,265 | 트리에서 확인; 공개 인터페이스 파일 |
| src/cosim/algorithm/ecco_algorithm.cpp | 20,403 | 구현을 읽음; 전력 차이, 정규화, PI, 스텝 이전 데이터 전달 순서 |
| tests/ecco_algorithm_test.cpp | 6,605 | 두 mock slave, 15 s 진행, 시계열 출력 |
| tests/ecco_algorithm_multi_bond_test.cpp | 5,136 | quarter_truck, 4 s 진행, 로그, 2 simulator assertion |
| tests/ecco_algorithm_from_system_structure_test.cpp | 3,549 | XML 구성 불러오기, 0.1 s 진행, 실행 성공 assertion |
| tests/data/fmi2/quarter_truck/Chassis.fmu | 370,085 | MIT, FMI 2.0 |
| tests/data/fmi2/quarter_truck/Wheel.fmu | 371,421 | MIT, FMI 2.0 |
| tests/data/fmi2/quarter_truck/OspSystemStructure.xml | 2,323 | 파라미터 및 한 powerBond 연결 |
| tests/data/fmi2/quarter_truck/LogConfig.xml | 471 | 트리에서 확인; 로깅 설정 |

크기 출처: https://api.github.com/repos/open-simulation-platform/libcosim/git/trees/v0.11.0?recursive=1 . 실제 검사 소스: https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/tests/ecco_algorithm_test.cpp ; https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/tests/ecco_algorithm_multi_bond_test.cpp ; https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/tests/ecco_algorithm_from_system_structure_test.cpp ; https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/tests/data/fmi2/quarter_truck/OspSystemStructure.xml ; https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/tests/data/fmi2/quarter_truck/README.md .

### 3.2 논문과 코드의 오차 지표 차이

Sadjina 등 원 논문은 결합 k별 전달 에너지 E_k와 특성 에너지 E_0,k [J], 상대 허용계수 r_k(무차원)로 잔차를 정규화한다(§III.C 식 14):

$$
\epsilon_{\rm paper}=\sqrt{\frac1N\sum_{k=1}^N
 \left(\frac{\widehat R_{E,k}}{r_k(E_{0,k}+|E_k|)}\right)^2}.
$$

N은 관측 가능한 결합 수. 원문: https://arxiv.org/abs/1602.06434 .

반면 확인한 v0.11.0 코드의 adjust_step_size에서는 각 결합의 입력×출력 두 개를 계산한 뒤 다음 값을 사용한다. 아래는 해당 코드의 수학적 전사이며 논문 식과 동일하다고 주장하지 않는다.

$$
P_A=u_Ay_A,\quad P_B=u_By_B,\quad
d_k=|P_A-P_B|,\quad D=h\max_k d_k,
$$
$$
\epsilon_{\rm OSP}=\sqrt{\frac1N\sum_k\left(
  \frac{h d_k}{a+r D}
\right)^2}.
$$

여기서 P_A, P_B, d_k의 단위는 물리 power bond에 한해 W; D, a의 단위는 J로 해석되고 r은 무차원이다. 코드에서는 공통 abs_tolerance, rel_tolerance를 사용한다. 유효한 전력 부호가 양쪽에 같은 전달방향이 되도록 사전에 정의되어야 P_A-P_B가 의미 있다. 코드에서 결합별 부호 있는 R_E나 전력의 SI 차원을 강제하는지는 해당 식만으로 보증할 수 없다. 코드의 최대 잔차 기반 D는 물리 전달 에너지가 아니며, 값이 큰 결합이 여러 결합의 분모에 영향을 주는 공통 척도다. 우리 제품에서는 이 식을 OSP 호환 모드로 따로 두고, 물리 보존 판정은 독립 식으로 처리한다.

PI의 구현은 다음과 같다.

$$
g=\gamma\epsilon_n^{-k_I-k_P}\epsilon_{n-1}^{k_P},\quad
h_{n+1}=\mathrm{clip}(h_n\,\mathrm{clip}(g,g_{\min},g_{\max}),h_{\min},h_{\max}).
$$

gamma, k_I, k_P, g_min/max는 무차원. h_min/max는 초. epsilon_n=0 또는 직전 epsilon=0이면 코드는 그 시점에서 간격을 유지한다. 첫 스텝은 stepCounter 조건상 조정 루틴에 들어가지 않는다. 코드에서는 FMU 작업 종료를 기다린 뒤 간격을 갱신하고 **그 후** 출력값을 다른 FMU로 전달하므로, 정상 forward-only의 이전 입력/새 출력 관측 시점에 대한 구체적 예제가 된다. 출처: https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/src/cosim/algorithm/ecco_algorithm.cpp (adjust_step_size, do_step, add_power_bond).

따라서 OSP 자체의 결과 비교에서는 다음 세 가지를 각각 저장해야 한다. (i) 원문 식을 사용한 오류, (ii) v0.11.0 코드의 오류, (iii) 독립 signed energy balance. 세 값이 불일치하는 것이 그 자체로 버그는 아니며, 기준 구현과 의미가 다르다는 증거다. **부호 없는 d_k만으로 인공 생성과 인공 소산을 구별할 수 없다는 것은 수식에서 직접 확인되는 한계**다.

### 3.3 공개 시험의 파라미터와 한계

| 설정 | quarter_truck XML | mock test | multi_bond 이름의 test |
|---|---:|---:|---:|
| gamma | 0.99 | 0.99 | 0.8 |
| h_initial [s] | 1e-4 | 1e-4 | 1e-4 |
| h_min [s] | 1e-5 | 1e-5 | 1e-4 |
| h_max [s] | 1e-2 | 1e-2 | 1e-2 |
| g_min / g_max | 0.2 / 1.5 | 0.2 / 1.5 | 0.2 / 1.5 |
| a [J로 해석] / r [-] | 1e-6 / 1e-6 | 1e-6 / 1e-6 (mock 물리 단위 not found) | 1e-4 / 1e-4 |
| k_P / k_I [-] | 0.2 / 0.15 | 0.2 / 0.15 | 0.2 / 0.15 |
| 종료 [s] | XML 파서 시험 0.1 | 15 | 4 |

근거는 §3.1 세 테스트 및 XML 원문 URL. 이 표의 범위는 코드에서 관찰한 설정 범위이지 물성 계수의 실측 범위나 전 공정의 안정 허용 범위가 아니다. XML은 chassis mass=400, wheel mass=40, Euler, 내부 timeStep=1e-5를 설정한다(질량 kg, 시간 s는 현가장치 모델에서의 해석; FMU modelDescription 단위 확인은 남음). 기존 일반 보고서의 원 논문 물리 계수/표와 이 XML 수치가 같다고 가정하지 않는다.

실제 검사문 감사 결과:

- mock test는 x1'= -2x1+x2, x2'= -x2+x1 형태의 상호 입력 ODE를 사용하며 각 내부 dt=1e-4로 적분한다. 초기 상태 1, 5와 초기 입력 0.5가 코드에 있다. 진행 성공 및 CSV 형태 출력이 주된 검사이고, 별도의 참조해 대비 허용오차 assertion은 보이지 않는다. 이 mock에 물리 W를 정의한 근거는 not found.
- multi_bond라는 이름의 테스트 소스는 두 simulator와 한 번의 add_power_bond 호출을 확인할 수 있다. wheelGVels, groundVels 벡터가 선언되어 출력되지만 해당 값을 채우는 get_real_samples는 읽은 소스에 없다. 따라서 해당 CSV 열을 실제 계산된 ground velocity로 해석하지 않는다. 여러 물리 결합의 보존에 대한 독립 참조 assertion도 보이지 않는다.
- XML 구성 테스트는 지정된 두 simulator, 실시간 모드 아님, 0.1 s 실행 성공을 확인한다. 이름이 ECCO test라고 해도 보존 잔차가 참조 정확도에 수렴함을 증명하지 않는다.

출처: 위 세 테스트 소스. 세 가지는 공개 소스를 읽은 정적 감사 결과이고, 실제 테스트의 실패 또는 모든 버전의 결함으로 일반화하지 않는다.

추가로 문서의 https://open-simulation-platform.github.io/libcosim/configuration 에서 MinimumStepSize와 MaximumStepSize의 값 및 설명이 서로 뒤집힌 것처럼 표시된다(각 0.1 및 1e-4, maximum/minimum으로 설명). v0.11.0 소스는 min<=initial<=max를 검사하므로 문서의 표를 그대로 기본값으로 사용하지 않는다. XML 예의 정상 범위를 명시한다. https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/src/cosim/algorithm/ecco_algorithm.cpp .

### 3.4 저장·복원 관련 결정적 제한

v0.11.0의 ECCO 구현 export_current_state/import_state 두 함수는 unsupported_feature 오류를 던진다. 조사 당시 master 소스에서도 같은 문구를 확인했다. 릴리스 노트의 FMI 2 상태 저장/CBOR 지원을 ECCO 상태 저장 지원과 혼동하지 않아야 한다. 우리 엔진은 이미 중간 저장·복원과 재개를 기능 목표로 두고 있으므로 중요한 차이다.

출처: https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/src/cosim/algorithm/ecco_algorithm.cpp ; https://github.com/open-simulation-platform/libcosim/blob/master/src/cosim/algorithm/ecco_algorithm.cpp ; https://github.com/open-simulation-platform/libcosim/releases/tag/v0.11.0 .

또한 에너지 이력은 코드의 벡터에 스텝마다 누적되고 다차원 결합의 정규화에 관한 TODO가 있다. 장시간·다중 포트 메모리 증가, 벡터 힘/속도 결합 지원 여부는 별도 시험 항목으로 둔다(실측 메모리·최대 결합 수 not found). 제품은 관측기 이력의 누적 요약과 원시 로그 저장을 분리하고, 체크포인트에 PI의 이전 오류, 다음 간격 및 누적 장부를 함께 보관해야 한다. 이는 소스의 제한에 대한 우리 설계 제안이다.

## 4. 독립 공개 기계 벤치마크: DaRUS 및 preCICE

### 4.1 연구 재현 패키지 — 실제 입력과 출력 파일의 DOI

Leonard Willeke, David Schneider, Benjamin Uekermann (2023), A preCICE-FMI Runner to Couple FMUs to PDE-Based Simulations, Proceedings of the 15th International Modelica Conference, Aachen, https://doi.org/10.3384/ecp204479 ; 학회 원문 https://ecp.ep.liu.se/index.php/modelica/article/view/958 . 이 논문과 함께 다음 공개 데이터를 확인했다.

DaRUS V1, 2023-06-20 발행, LGPL 3.0 or later. https://doi.org/10.18419/DARUS-3549 ; https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi%3A10.18419%2Fdarus-3549 ; 독립 메타데이터 카탈로그 https://b2find.eudat.eu/dataset/dd67cff3-4a07-5096-9245-bd0e38c121a1 . 등록 화면은 파일별 다운로드와 ZIP 일괄 다운로드를 제공한다.

| 파일 | 정확한 크기 B (B2FIND) | DaRUS 표시 MD5 | 사용 목적 |
|---|---:|---|---|
| cases.tar.xz | 235488 | 8e0860c915222ae954daac4b008b09b4 | 사례 입력과 실행 절차 |
| README.md | 1968 | d85a0e8c8d2524eef642e32baea7645d | 실행·데이터 사용 설명 |
| results.tar.xz | 8171088 | 8874e50eaf50c1f81c6399f7859f5494 | 비교용 수치 결과 |

출처는 위 DaRUS 및 B2FIND 등록부. 등록 화면은 각각 230.0 KB, 1.9 KB, 7.8 MB로 표시한다. 이 해시는 등록값으로서 실제 다운로드 검산 결과는 아니다. 사용자는 DOI의 파일을 받고 tar -xJf로 압축을 푼 뒤 README에 따라 환경과 실행 커맨드를 기록한다. 각 파일 SHA-256도 새로 생성해 원장에 남긴다.

사례 1은 분할된 질량-스프링 ODE이며 FMI-FMI, Python-Python, FMI-Python을 비교할 수 있다. 사례 2는 이동하는 원통 주위 유동의 OpenFOAM PDE와 FMU 제어 모델을 결합해 운동을 억제하는 시스템이다. 후자는 기계적 힘 및 움직임과 제어 피드백이 존재하지만, 원시 CSV에 필요한 모든 독립 물리 포트 전력 및 누적 일이 포함되는지는 실제 파일을 열지 않았으므로 not found. 결과 파일의 시간 샘플 수·열 이름·허용 오차·사용한 정확 버전 역시 압축 열람 후 확인해야 한다.

이 데이터의 장점은 참고 그래프가 아니라 입력과 참조 결과 아카이브가 공개되어 있다는 점이다. D02 OSP와 달리 제3의 importer 및 Python을 비교할 수 있다. 그러나 두 시스템 모두 수치 생성 결과이며 실제 실험은 아니다. 학위논문에 수반된 D05(https://doi.org/10.18419/DARUS-3408)는 선행 버전으로, D04 등록 설명은 이동 원통 사례를 참조 결과와 맞도록 크게 수정했다고 밝힌다. **서로 다른 버전의 case와 reference를 섞으면 검증이 무의미해진다.** 이 알려진 버전 차이는 D04 메타데이터에 명시되어 있다.

### 4.2 공개 oscillator: 외부 정확해와 원시 모델 코드

Valentina Schüller, Benjamin Rodenberg, Benjamin Uekermann, Hans-Joachim Bungartz (2022), A Simple Test Case for Convergence Order in Time and Energy Conservation of Black-Box Coupling Schemes, WCCM-APCOM 2022, https://doi.org/10.23967/wccm-apcom.2022.038 ; https://www.scipedia.com/public/Rodenberg_2022a . 공개 논문 페이지에 CC BY-NC-SA 표기. 논문은 분할 결합의 시간 차수 저하, Strang splitting과 waveform iteration의 회복 가능성을 이 작은 모델에서 조사했다. 이것은 모든 공장 모델의 차수 회복에 대한 정리가 아니다.

실행 튜토리얼: https://precice.org/tutorials-oscillator ; https://github.com/precice/tutorials/tree/master/oscillator . 튜토리얼은 개발 브랜치가 아닌 master 또는 릴리스를 사용하도록 안내한다. 파일 크기는 https://api.github.com/repos/precice/tutorials/git/trees/master?recursive=1 의 조회 당시 값이다.

| 파일 | 크기 B | 내용 |
|---|---:|---|
| oscillator/solver-python/problemDefinition.py | 1650 | 질량 및 강성행렬, 고유치 해석 |
| oscillator/solver-python/oscillator.py | 5761 | Python 실행 solver |
| oscillator/solver-python/timeSteppers.py | 5294 | 수치적 시간 적분법 |
| oscillator/solver-fmi/fmu/Oscillator/model.c | 3796 | FMU 모델, 입력·출력·파라미터 |
| oscillator/solver-fmi/calculate-error.py | 3591 | CSV 위치 오차와 해석해 비교 |
| oscillator/precice-config.xml | 2125 | 통신/반복/수렴 설정 |
| oscillator/mass-left-fmi/fmi-settings.json | 579 | 왼쪽 질량 및 초기 조건 |
| oscillator/mass-right-fmi/fmi-settings.json | 580 | 오른쪽 질량 및 초기 조건 |

직접 읽은 소스: https://github.com/precice/tutorials/blob/master/oscillator/solver-python/problemDefinition.py ; https://github.com/precice/tutorials/blob/master/oscillator/solver-fmi/calculate-error.py ; https://github.com/precice/tutorials/blob/master/oscillator/solver-fmi/fmu/Oscillator/model.c ; https://github.com/precice/tutorials/blob/master/oscillator/mass-left-fmi/fmi-settings.json ; https://github.com/precice/tutorials/blob/master/oscillator/mass-right-fmi/fmi-settings.json ; https://github.com/precice/tutorials/blob/master/oscillator/precice-config.xml .

구축 명령(공식 문서와 사례 README 기준, 실제 실행 미수행):

    git clone --branch master https://github.com/precice/tutorials.git
    python -m pip install fmiprecice
    # preCICE v3 및 해당 버전 의존성 설치 후 두 터미널에서
    cd tutorials/oscillator/mass-left-fmi
    ./run.sh
    # 다른 터미널
    cd tutorials/oscillator/mass-right-python
    ./run.sh

FMU의 C 소스는 CMake로 FMI_TYPE=CS, FMI_VERSION=3를 지정하여 빌드 가능하다고 해당 README가 설명한다. Python/FMI 양쪽을 선택할 수 있으며 실행 스크립트가 의존성과 FMU를 처리한다. 소스 빌드 근거: https://github.com/precice/tutorials/blob/master/oscillator/solver-fmi/fmu/README.md ; https://precice.org/tooling-fmi-runner . 저장소의 참조 결과는 Git LFS로 관리하는 경우가 있어 포인터 파일을 실제 수치 파일로 오인하지 않는다. https://github.com/precice/tutorials .

#### 4.2.1 모델과 정확해

두 질량의 변위 x=(x_L,x_R) [m], 질량 행렬 M [kg], 강성행렬 K [N/m]. 외력 및 감쇠 없음.

$$
M\ddot{\boldsymbol{x}}+K\boldsymbol{x}=0,\quad
M=\mathrm{diag}(m_L,m_R),\quad
K=\begin{pmatrix}k_L+k_C&-k_C\\-k_C&k_R+k_C\end{pmatrix}.
$$

$$
H=\frac12\dot{\boldsymbol{x}}^TM\dot{\boldsymbol{x}}+
\frac12\boldsymbol{x}^TK\boldsymbol{x}=\text{constant}\quad [J].
$$

공개 Python 코드와 FMI JSON에서 m_L=m_R=1, k_L=k_R=4π², k_C=16π², x_L(0)=1, x_R(0)=0, 두 초기 속도 0. 물리 단위로 m은 kg, k는 N/m, x는 m로 해석한다. JSON은 k=39.4784176044, 157.913670417의 근사 값을 사용한다. SI 메타데이터가 모든 변수에 선언됐는지는 각 FMI XML 검토 후 확정한다.

위 수치에서 대칭/반대칭 모드의 각진동수는 각각 2π와 6π rad/s, 다음 정확해 및 초기 에너지는 본 연구의 대수 유도이다.

$$
x_L=\frac{\cos(2\pi t)+\cos(6\pi t)}{2},\quad
x_R=\frac{\cos(2\pi t)-\cos(6\pi t)}{2},\quad
H(0)=10\pi^2\ {\rm J}.
$$

속도는 시간 미분. 실제 JSON의 반올림 계수를 그대로 쓰면 해당 계수로 고유치 해를 새로 계산해 비교한다. 소스의 두 질량은 1이므로 eig(K)가 유효하지만, 임의 질량을 넣을 때는 일반화 고유치 문제 Kφ=ω²Mφ를 풀어야 한다. 이것은 사용자가 임의 모델로 확장할 때 필요한 수학적 제한이다.

#### 4.2.2 이 사례가 ECCO를 곧바로 검증하지 않는 이유

읽은 precice-config.xml의 기본값은 1 s 종료, 시간 창 0.01 s, serial-implicit, 최대 200회 반복, 두 Force 상대 수렴 한계 1e-10, waveform degree=3이다. 공식 튜토리얼은 Python solver의 4 substeps 및 Newmark beta, generalized alpha 등의 적분법을 제공하고 서로 에너지 특성이 다르다고 설명한다(https://precice.org/tutorials-oscillator). 기본 방식이 이미 반복/고차 파형 결합이므로 rollback 없이 순방향으로 한 번씩 진행하는 ECCO와 동일한 알고리즘의 비교가 아니다.

또한 교환 변수 이름은 Force-Left, Force-Right(둘 다 힘)이다. 그 곱은 W가 아니다. **기존 튜토리얼을 그대로 사용하면 ECCO 직접 power bond 검증이 아니라 외부 상태/전체 에너지 기준 비교**다. 두 질량 사이의 중앙 스프링 에너지를 한 모델이 소유하도록 다시 분할하고, 힘 [N]과 경계 속도 [m/s]를 교환하는 별도의 adapter를 만든 경우에만 ECCO 포트 잔차 검증으로 승격한다. 원래 기본 구성, 새 명시적 구성, 새 effort/flow 구성의 ID를 다르게 유지한다.

실제 확인된 코드의 제한:

- calculate-error.py는 위치 최대 절대오차를 계산하지만 질량값을 고유치 문제에 넣지 않고 초기 속도 0의 cos 모드로 계산한다. 초기 속도를 바꾸거나 질량을 바꿀 때 그대로 쓰면 틀린 참조해가 된다.
- model.c 기본 start values의 스프링 상수에는 4*3.1416 및 16*3.1416이 있고, JSON과 Python 문제정의는 π² 기반 값이다. JSON이 명시적으로 덮어쓰므로 제공 설정으로 실행하는 경우를 우선한다. 기본값을 그대로 두고 다른 solver와 비교하면 모델 불일치가 될 수 있다.
- 공개 스크립트는 CSV 위치 오차를 출력하므로 에너지 잔차 signed/absolute, 최대 오차, 상태 오차 및 외삽 입력 기록은 본 연구가 추가하는 검사다.

위 사항은 실제 코드 읽기에서 확인된 제한이며, upstream에 보고된 이슈나 실행 실패라고 단정하지 않는다. 출처는 §4.2의 직접 파일 URL.

## 5. 공개 열 벤치마크와 공간 결합의 확장

### 5.1 Manufactured solution: 분할 열전도

preCICE 공식 튜토리얼 https://precice.org/tutorials-partitioned-heat-conduction ; 사례 https://github.com/precice/tutorials/tree/master/partitioned-heat-conduction ; 핵심 FEniCS 코드 https://github.com/precice/tutorials/blob/master/partitioned-heat-conduction/solver-fenics/heat.py . 참고: Hans Petter Langtangen, Anders Logg (2016), Solving PDEs in Minutes—The FEniCS Tutorial Volume I, §열 방정식 예제 p.37ff(튜토리얼이 지정한 절); Benjamin Rüth, Benjamin Uekermann, Miriam Mehl, Philipp Birken, Azahar Monge, Hans-Joachim Bungartz (2020), Quasi-Newton waveform iteration for partitioned surface-coupled multiphysics applications, International Journal for Numerical Methods in Engineering, §4.1(튜토리얼 참고문헌) https://precice.org/tutorials-partitioned-heat-conduction . 본 조사에서 책 및 해당 학술지 본문 별도 다운로드는 하지 않았다. 아래 수식은 열어 본 코드에서 확인했다.

직사각형 영역 [0,2]×[0,1]을 x=1에서 둘로 나눈다. Dirichlet 측은 상대쪽 온도를 받아 열유속을 계산하며 Neumann 측은 그 유속을 받아 온도를 계산한다. 코드의 manufactured solution은

$$
\partial_t u-\nabla^2 u=f,\quad
u^*(x,y,t)=1+x^2+\alpha y^2+\beta t,
\quad f=\beta-2-2\alpha.
$$

alpha=3, beta=1.2, FEniCS 내부 dt=0.01(코드). f=-6.8은 대수 대입 결과. 원 사례는 정규화된 열 방정식으로, 이 숫자를 공장 재료의 실측 열전도율 [W/(m K)]이나 열용량으로 해석하면 안 된다. 실제 단위 계수는 not found. 물리 SI 모델로 사용할 때 길이/시간/온도 스케일 및 k, ρc_p를 별도로 선언한다.

기계 사례와 다른 점: 외부 Dirichlet 경계와 체적 열원 항이 있으므로 저장 에너지 H가 일정해야 한다는 시험은 잘못이다. SI 변환 후 두 영역의 독립 열 보존식은 다음과 같다.

$$
H_i=\int_{\Omega_i}\rho c_p(T-T_0)\,dV,\quad
\dot Q_i^{in}=\int_{\Gamma} \boldsymbol q\cdot(-\boldsymbol n_i)\,dA,\quad
\boldsymbol q=-k\nabla T .
$$
$$
B(t)=H_A(t)+H_B(t)-H_A(0)-H_B(0)
-\int_0^t(\dot Q_{\rm ext}+\dot Q_{\rm vol})\,ds.
$$

ρ [kg/m³], c_p [J/(kg K)], k [W/(m K)], q [W/m²], 외향 법선 n, H와 B [J], 외부 및 체적 공급 열률 [W]. 두께를 포함한 3D 또는 일관된 단위 두께를 써야 한다. 위 식은 보존식에 따라 우리 검증에 제안한 열 장부이다. 일정 물성 가정; 실제 온도 의존 물성이면 엔탈피 적분을 사용한다. 경계에서 양측 flux를 서로 독립 계산하여 적분한다. 공급/외부 열의 오차가 없고 다른 모델 내부 오차가 없을 때 B와 누적 인터페이스 잔차는 일치해야 한다.

재현: FEniCS/FEniCS 또는 FEniCS/Nutils 등 공개 solver 조합을 선택하고 두 터미널의 run.sh를 실행한다. 공식 문서는 reference와 error 시각화 파일을 명시하며 혼합 FEniCS–Nutils 조합의 오차가 순수 FEniCS보다 높다고 기록한다. 원인은 아직 조사하지 않았으며 Gauss point 기반 결합 메시 끝점 외삽을 가설로 든다. 이는 **알려진 관찰과 아직 확인되지 않은 원인**을 분리한 좋은 사례다. 출처: https://precice.org/tutorials-partitioned-heat-conduction . 실제 FMI 예제는 아니므로 우리 compact thermal FMU의 공간 경계 축약/총 열량 검사 보조 기준으로 사용한다.

### 5.2 복잡한 열 경계와 3개 참가자

| 공개 사례 | 구현/취득 | 수치·권리 및 알려진 한계 | 우리에게 가능한 검증 |
|---|---|---|---|
| Flow over heated plate | https://precice.org/tutorials/flow-over-heated-plate/ | 2D, serial-implicit Aitken, 입력 0.1 m/s, 300 K, k_S=k_F=100 W/(m K), μ=0.0002 kg/(m s), c_p=5000 J/(kg K), Pr=0.01 (튜토리얼 설정). 코드 LGPL-3.0 저장소; 개별 압축 및 실측 데이터 not found | 열유속의 면적 적분, 온도/flux 연결 방향; 실측 검증 아님 |
| Heat exchanger | https://precice.org/tutorials-heat-exchanger | 2 유체+1 고체, OpenFOAM/CalculiX, steady-state, parallel-explicit pseudo time, 외부 메시 약 50 MB 자동 다운로드, 개별 메시 라이선스 not found | 다중 경계 합산·CAD 영역의 역할 및 mapping. pseudo time을 실제 J 적분 시간으로 오인 금지 |
| Partitioned heated plate | https://precice.org/tutorials-flow-over-heated-plate-partitioned-flow | 유체 영역도 분할, 유체-유체 암시적 및 고체-유체 명시적 혼합. 데이터 크기 not found; LGPL-3.0 튜토리얼 코드 | 질량/에너지와 열 경계의 다중 스케줄 시험; 모든 분할에서 안정함을 보장하지 않음 |

위 물성값은 특정 공개 benchmark 설정이다. 공정 일반 유효 범위가 아니다. 소스 코드 권리는 https://github.com/precice/tutorials 에서 확인하며 외부 solver/메시 등은 개별 확인한다. 실제 메시와 PDE 결과를 FMI 경계로 연결하려면 D06의 현재 단일 vertex/scalar 제한을 고려해야 한다. 상세: https://precice.org/tooling-fmi-runner . 임의 3D 엘보·수분/반응열에 ECCO를 직접 인증하는 공개 패키지는 not found.

## 6. FMI 규격 상호운용 자료 — 보존 시험과 별도로 설치할 것

### 6.1 Reference-FMUs의 활용 범위와 고정 버전

https://github.com/modelica/Reference-FMUs 는 모델별 C 코드, FMI XML, 예제, 테스트를 공개한다. 조회 당시 릴리스 API에서 v0.0.42와 Reference-FMUs.zip 4,455,975 B를 확인했다. https://api.github.com/repos/modelica/Reference-FMUs/releases/latest ; 고정 배포 https://github.com/modelica/Reference-FMUs/releases/tag/v0.0.42 . BSD-2-Clause. 대표 모델은 다음과 같다(각 release 실제 구성과 FMI CS 지원 여부는 ZIP 목록 확인 후 확정).

| 모델 | 실질적 수치/API 시험 | 에너지 해석 한계 |
|---|---|---|
| Dahlquist | x'=λx, x=x0 exp(λt); λ [1/s], 안정/강성 및 참조 오차, 스텝 제약 | 스칼라 수학 모델, 물리 port power 없음 |
| BouncingBall | 이벤트 전/후 상태, 반환 시각, 재개; 탄성계수에 따라 실제 모델에 정의된 에너지 손실 | 충돌 소산을 수치 누출로 혼동하지 않음; 두 FMU 결합은 아님 |
| Feedthrough | 입력 직후 출력/직접 전달, 타입 및 값 | 갱신 후 관측으로 이전 잔차가 지워지는 문제를 시험하는 기반; 실제 에너지 아님 |
| Stair, Clocks | 시간/시계 이벤트, 정상 통신 경계 | 불연속에서 매끄러운 적분 차수 기대 금지 |
| StateSpace | 배열/구조 파라미터 및 값 참조 | 벡터 power dot product의 자체 테스트 기반, 자동 물리 해석 없음 |
| VanDerPol, Roberts | 비선형/강성 시험 ODE | 비보존계일 수 있으므로 H 일정 가정 금지 |

공식 모델 목록/소스: https://github.com/modelica/Reference-FMUs ; https://github.com/modelica/Reference-FMUs/tree/main/Dahlquist ; https://github.com/modelica/Reference-FMUs/tree/main/Feedthrough ; https://github.com/modelica/Reference-FMUs/tree/main/BouncingBall ; https://github.com/modelica/Reference-FMUs/tree/main/Roberts . 위 활용 열은 제안이다. Reference-FMUs의 알려진 특정 버전 에너지 감시 결함 목록 및 실제 우리 importer 통과율은 not found. 릴리스, FMU 해시, 모델별 FMI 버전/플랫폼 및 결과를 원장에 잠근다.

### 6.2 FMI Cross-Check: 양은 많으나 권리와 참조해 성격이 다름

Modelica Association의 archived 자료 https://github.com/modelica/fmi-cross-check 는 FMI 1.0 및 2.0, CS/ME별 FMU를 플랫폼, exporter, 버전, 모델로 분류한다. ref.csv는 **exporter 자신의 계산값**이고, ref.opt에는 시작/종료 시각과 스텝 및 tolerance가 있다. 규칙 문서 4.1에서 확인한 항목: https://github.com/modelica/fmi-cross-check/blob/master/FMI-CROSS-CHECK-RULES.md .

- 입력 CSV는 선택 사항이며 연속 신호의 중간값은 선형 보간 규칙을 가진다.
- 참조 CSV에는 중요 변수 최대 10개 정도를 권장한다. 필요한 네 가지 양측 power 변수가 없을 수 있다.
- importer의 out.csv 제출 의무가 축소되어 passed/failed/rejected 자기평가 파일만 존재할 수 있다.
- 루트 권리 문서는 FMU를 Cross-Check 목적의 시험에 한정하며 일반적인 추가 권리는 공급자에게 남을 수 있다고 한다. https://github.com/modelica/fmi-cross-check/blob/master/LICENSE.txt . 별도 재배포나 상용 제품 내장 전에 각 FMU 권리를 확인해야 한다.

공식 FMI 3 Implementers' Guide §2.4는 이 저장소가 보관 처리됐고 호환성 정보 제공 절차로 대체되었다고 설명한다. https://modelica.github.io/fmi-guides/main/fmi-guide/ ; https://fmi-standard.org/tools/ . 이를 이용할 때 현재 FMI 3.0.2의 최신 적합성이라는 의미를 붙이지 않는다. 실제 개별 FMU를 다운로드하기 전 사용 허용 범위가 불확실하면 채택하지 않는다.

권고: 과거 FMI 2 interoperability 문제 재현에만 사용하고, 대규모 전체 clone을 CI 필수로 만들지 않는다. 개별 case의 input/ref/options/README와 권리를 기록해 소수 허용된 FMU만 가져온다. 수치 보존의 참값으로 채택할 수 있는지 여부는 별도의 독립 에너지 법칙과 참조해에 달려 있다.

### 6.3 독립 도구

공식 검증 페이지 https://fmi-standard.org/validation/ 에서 fmusim, FMU Check, FMPy, FMI-VDM-Model을 확인했다. 서로 정적 XML/구조, 실제 단일 FMU 실행, 명세 formal model을 다르게 검사한다. 이 중 FMPy는 우리 테스트용 독립 실행기 후보이며 다음과 같이 별도 검증한다.

    python -m pip install "fmpy[complete]"
    fmpy info my_model.fmu
    fmpy simulate my_model.fmu

실제 연구에서는 버전 고정, OS/architecture 및 FMI interface 종류를 지정하고 FMU 내부 solver와 master 스텝을 구분한다. FMPy의 low-level FMI API와 자체 harness를 사용하여 두 FMU를 동시 연결하는 관측기를 작성할 수 있으나 일반 simulate 명령은 그 자체로 ECCO를 적용하지 않는다. 소스: https://github.com/CATIA-Systems/FMPy ; https://github.com/CATIA-Systems/FMPy/blob/main/LICENSE.txt . FMPy를 기반으로 한 preCICE-FMI runner와 FMPy 자체 실행의 일치는 공유 구현의 영향을 받으므로 완전 독립 교차검증으로 보지 않는다. 별도 fmusim 및 우리 importer를 추가한다. 공식 페이지에서 소개한 기타 도구의 라이선스 및 배포 크기는 본 조사 not found; 제품 의존성으로 채택하기 전 확인한다.

## 7. 논문 수치와 후속 연구 — 재현 목표로서의 근거 강도

이 절은 이전 보고서와 중복되는 이론·수치 전체를 재서술하지 않고, 취득한 아티팩트에 부여할 비교 목표만 정리한다.

| 연구(저자, 연도, 매체, 원문) | 재현 가능한 공개 내용 | 한계 및 재현 판정 |
|---|---|---|
| Sadjina, Kyllingstad, Pedersen, Skjong, 2017, Engineering with Computers 33:607–620, https://doi.org/10.1007/s00366-016-0492-8 ; https://arxiv.org/abs/1602.06434 | linear/nonlinear quarter-car, 분할 변경 및 표 VI–VIII 등의 참조 결과. 원문 대안 분할의 선형 고정 간격 불안정 전환 약 58.5 ms 대 11.3 ms, 해당 사례에서 오류 최대 93% 감소 | 범용 안정 한계 아님. 원 논문과 동일한 실행 코드/시계열 아카이브의 라이선스 및 다운로드 not found. D02와 파라미터 및 수치 방법의 동일성 먼저 확인 |
| Sadjina, Pedersen, 2020, Engineering with Computers 36:1579–1587, https://doi.org/10.1007/s00366-019-00783-4 ; https://arxiv.org/abs/1606.05168 | NEPCE와 에너지 보정 관련 수치 비교 | 원 논문용 독립 소스·실측 시계열 not found; 보정과 감시 시험을 별개로 둠 |
| Rodríguez, Rodríguez, Sputh, Pastorino, Naya, González, 2022, Multibody System Dynamics 55:103–136, https://doi.org/10.1007/s11044-022-09812-5 ; https://link.springer.com/article/10.1007/s11044-022-09812-5 | CC BY 4.0 논문, 기계·다중 물리 및 multirate 명시 결합의 에너지 감시/보정 사례 | 본 조사에서 별도 실행 패키지와 원시 데이터 not found; 논문 이용 권리가 코드 권리를 뜻하지 않음 |
| Kyllingstad, Sadjina, Skjong, 2025, Simulation Modelling Practice and Theory 145:103209, https://doi.org/10.1016/j.simpat.2025.103209 ; https://arxiv.org/html/2406.17353v1 | 최소 인터페이스의 pseudocode, 조화진동자, 큰 오차 영역에서 지표 신뢰성 논의. 데이터 DOI D12 등록 확인 | D12 접근 실패로 라이선스·크기·실행 결과 not found. 문헌 pseudocode 및 D04 외부 사례로 비교 먼저 진행 |
| Sadjina, Kyllingstad, Pedersen, Skjong, ICBGM 2024 proceedings, SINTEF 등록연도 2025, https://www.sintef.no/en/publications/publication/2365962/ | 시드 URL 확인, power bond 및 예시 벤치마크가 있다는 초록 | 본문/독립 소스/실험 데이터 not found. 등록된 내용 이상 수치 추정 금지 |
| Schüller, Rodenberg, Uekermann, Bungartz, 2022, WCCM-APCOM, https://doi.org/10.23967/wccm-apcom.2022.038 | D07의 독립 진동자, 고차 방법의 결합 차수 저하 및 회복 조건 연구 | 기본 반복 결합은 forward-only ECCO와 다름. 다른 방법이 더 안정적일 수 있음을 검사하는 비교군 |
| Willeke, Schneider, Uekermann, 2023, 15th International Modelica Conference, https://doi.org/10.3384/ecp204479 | DOI에 대응하는 D04 입력/결과 재현 아카이브 | FMI/ODE-PDE 결합 구현 검증용; 모든 PDE 또는 임의 CAD의 직접 지원 아님 |

확립: 특정 무저장 물리 경계에서 양측 전력의 합이 0이어야 한다는 보존 조건, 명시 결합에서 그 조건을 어길 수 있다는 분석, 위 문헌/코드에 명시된 수치 사례. 문헌의 성능은 사례와 분할, 적분기, tolerances에 종속된다. 강성(stiffness) 및 양방향 피드백이 있는 시스템에 적용할 단일 h나 universal PI 계수 범위는 not found. 수치 범위를 사용할 때는 §3의 구현 설정과 원 논문의 고정 사례를 명확히 구별한다.

## 8. 공개 실측 자료와 경진대회 — 과잉 주장 방지

### 8.1 Twin Houses의 실제 열 동역학 자료

Paul Strachan, Katalin Svehla, Ingo Heusler, Matthias Kersken, (온라인 2015, 권호 2016), Whole model empirical validation on a full-scale building, Journal of Building Performance Simulation, https://doi.org/10.1080/19401493.2015.1064480 . 두 실제 건물의 동적 열 실험에 21개 모델링 팀의 계산을 비교했고, 잘못된 사용자 입력이 특히 blind phase에서 성능을 악화시켰다. P. Strachan, F. Monari, M. Kersken, I. Heusler (2015), Energy Procedia 78, 3288–3293, https://doi.org/10.1016/j.egypro.2015.11.729 는 측정 및 입력 불확실성 분석을 기술한다.

| 데이터 | 기간 | 취득 파일 | 이용 권리 |
|---|---|---|---|
| Twin Houses Experiment 1 | 2013-08-21~09-30 (등록부 temporal coverage) | 85.1 MB supplementary ZIP, 1.1 MB specification PDF, 3.73 KB 구조 설명 | CC BY 4.0, https://doi.org/10.15129/8a86bbbb-7be8-4a87-be76-0372985ea228 |
| Twin Houses Experiment 2 | 2014-04-09~06-02 | 93.5 MB ZIP, 2.01 MB PDF, 3.45 KB 구조 설명 | CC BY 4.0, https://doi.org/10.15129/94559779-e781-4318-8842-80a2b1201668 |

데이터 등록 페이지의 값이다. 논문에는 분 단위 데이터 및 일부 짧은 측정 공백이 언급된다(https://doi.org/10.1080/19401493.2015.1064480). 등록 기간과 논문 전체 실험 기간을 혼동하지 않고 ZIP을 검토한 후 변수별 실제 표본 수와 결측률을 산출해야 한다. 해당 수치·센서별 측정불확실성·정확한 파일 해시를 이번에 직접 추출하지 않았으므로 not found.

사용 방법: 열 동역학 compact model의 재료·기하·외부 조건을 명시한 뒤 데이터와 비교한다. 모델 계수 보정 기간과 blind validation 기간을 분리하고 온도 K 또는 °C 차이, 누적 열 J 및 외부 날씨 입력의 불확실성을 기록한다. 이미 열 실험 1,202점 및 석고 37점 자료와 비교한 내부 현황(사용자 제공)에서 실제 측정 불확실성을 별도 원장으로 관리하는 흐름을 보완할 수 있다. 하지만 건물 자료의 실측 일치가 공장 열처리·건조 설비의 동일 성능을 뜻하지 않고, 양측 독립 포트의 W가 없으면 ECCO 잔차의 정답도 얻지 못한다.

### 8.2 산업 챌린지에서 재사용할 것과 제외할 것

Paolo Pazzaglia, Kevin Schmidt, Laura Beermann, Dirk Ziegenbein, Arne Hamann (2026), Physics-Driven Real-Time CPS Challenge, IEEE RTAS 2026, 222–233, https://doi.org/10.1109/RTAS68450.2026.00029 ; 공식 프로그램 https://2026.rtas.org/program/ . Bosch의 공개 FMU 및 예제 https://github.com/boschresearch/CPSChallenge 는 차량 횡방향 제어에서 센서·추정·제어·작동의 트리거와 스케줄링을 시험하도록 한다. FMI 2.0 CS, 사전 빌드 Windows 64, AGPL-3.0. 소스의 배포 조건을 확인하지 않은 채 제품 내장하지 말고 독립 시험에만 평가한다.

기존 제어 신호를 물리 전력으로 해석하지 않는다. 성능 metric이 런타임에 나오므로 시계/지연/피드백 stress test로 유용하나, ECCO의 에너지 보존 시험은 아니다. 직접 FMI/ECCO의 signed 경계 잔차, 상태오차, 실행 비용을 동시에 순위화하는 공개 경진대회와 리더보드는 not found. BOPTEST(https://ibpsa.github.io/project1-boptest/ ; https://www.energy.gov/cmei/buildings/boptest-building-operations-testing-framework)는 건물 제어 성능의 별도 benchmark이므로 이 보고서의 보존 인증 후보에서는 제외했다. 해당 자료로 실제 ECCO 비교를 할 수 있다는 근거는 not found.

## 9. 우리 엔진에 넣을 재현 시험팩 및 사전 기각 규칙

아래는 연구 결과를 바로 개발 작업으로 바꾸기 위한 제안이며 실행 완료가 아니다. 앞 보고서의 T1/M1 자체 보존시험은 유지하되, **외부 아티팩트 → 고정된 참조 → 관측기의 부호와 검출 → 실제 상태 정확도**라는 검증 순서를 추가한다.

### 9.1 시험 단계와 원천

| 시험 ID | 원천 / 구체 실행 | 사전 합격 또는 기각 근거 |
|---|---|---|
| X037-D-API | D09 Reference-FMUs, D11 FMPy 및 별도 importer | CS/ME, 실제 통신 시각, 이벤트, feedthrough, 지원 안 되는 상태 저장 처리. 필요한 API 미충족은 실패 또는 기능 미지원으로 분리 |
| X037-D-OSP1 | D01 mock C++ test | 두 FMU/모형 진행, 실제 입력과 종료 출력 읽기 순서, zero-error/first-step 정책 재현. 물리 인증으로 세지 않음 |
| X037-D-OSP2 | D02 quarter_truck XML과 MIT FMU | 기존 테스트의 성공 여부에 더해 우리 독립 signed energy residual 및 원문의 ecco indicator 비교; 시간/오차 sweep. 상대 tolerance 기준이 다른 구현은 결과 차이를 명시 |
| X037-D-MECH1 | D07 Python/Python, FMI/FMI, mixed, 기본 implicit config | 참조 x(t), v(t), H(t) 비교, 동일 파라미터 명시. iteration 결과와 forward-only 결과는 별도 |
| X037-D-MECH2 | D07의 중앙 스프링 저장 소유권을 한 모델에 할당한 힘-속도 adapter | 실제 W 양측 관측, J 추정과 누적 독립 일 비교, 양/음 잔차 부호 주입 검출, 스텝 수렴 |
| X037-D-REP | D04 cases/results 아카이브 | 공개 reference와 고정 버전 재실행 결과 비교; 참조 상태/포트의 부재는 not found 처리, 보존 검증은 추가 |
| X037-D-HEAT | D08 manufactured heat equation 또는 기존 T1과 독립 열 참조 | 상태 L2/최대 오차, 양측 면적적분 열량, 저장/열원/외부 플럭스 장부; 공간 메시와 시간 오차 분리 |
| X037-D-FEEDBACK | D04 움직이는 원통 또는 D14 제어 FMU(선택) | 시간 지연 및 강한 피드백에서 상태오차/발산 감시, 물리 포트가 있을 때만 ECCO |
| X037-D-RESTORE | 자체 adapter+체크포인트 상태 및 PI 이력 | uninterrupted와 같은 시계열·장부를 복원; OSP v0.11.0 자체 ECCO 저장 불가를 비교 대상으로 명시 |
| X037-D-MEASURE | D13 실측 열 데이터, 기존 실측 데이터와 별도 | 사전 예측 및 blind 구간 오차/불확실성, 경계 잔차 인증과 별도 지표 |

각 ID의 외부 출처는 §1의 URL이다. 직접 구현과 실험 성적은 not found(미수행). 자체 성숙도 65/100 및 독립 실험 인정 0이라는 내부 현황을 외부 아티팩트 목록을 찾았다는 이유로 바꾸지 않는다.

### 9.2 같은 통신점을 기준으로 스텝 세분화

제안 실험(문헌의 권장 범위나 실측 계수가 아님): D07의 0.01 s를 기준으로 h=0.01, 0.005, 0.0025, 0.00125 s, 동일 종료 1 s. 다른 분할이나 물성에서는 h/τ 또는 hω_max 등 무차원 수로 비교한다. 강성을 증가시키는 연구 sweep은 예를 들어 k_C의 공개 기본값에 1, 4, 16을 곱하는 별도 인공 시험군이며 실제 사용 가능 범위라고 주장하지 않는다. 질량이 달라질 때는 정확해 행렬도 다시 계산한다. D02의 h 설정과 별도이고, 실제 지원 가능한 h 및 최소 내부 적분 간격을 확인한다.

동일 모델, 초기값, forcing, 출력 격자에서

$$
e_x(h)=\max_{n,j}\frac{|x_{h,j}(t_n)-x_j^*(t_n)|}{s_j},
\qquad p_x=\log_2(e_x(h)/e_x(h/2)).
$$

x_j는 상태, s_j는 동일 단위의 양의 정규화 척도. 단위 상태별 RMSE와 최대 오차도 함께 제시한다. 고정 간격 결과의 공통 샘플에서 계산하고, 적응 간격 출력은 사전 결정된 공통 시간점으로 재표본화하며 이벤트의 좌우를 혼동하지 않는다. 기대 차수와 다르면 표본 개수·참조 오차·내부 solver·직접전달·피드백·강성부터 확인한다. 참고: https://arxiv.org/html/2406.17353v1 ; https://doi.org/10.23967/wccm-apcom.2022.038 .

결합별 J 정규화는 서로 다른 크기의 공정을 비교하도록 다음 독립 제품 정의를 사용한다.

$$
A_k=\sum_n|\widehat R_{E,k,n}|,\quad
C_k^+=\sum_n\max(0,\widehat R_{E,k,n}),\quad
\eta_k=\frac{A_k}{E_{\rm floor,k}+\int_0^T|P_{{\rm through},k}(t)|\,dt}.
$$

A, C^+, E_floor [J], eta 무차원, 대표 전달 전력 P_through [W]는 양측 전력의 차를 2로 나눈 방향 일치 추정량. E_floor>0은 사전에 정한 물리 에너지 척도; 참조 자료에 범용 수치 not found. C^+는 구간별 순 잔차의 양의 부분이고 구간 내부에 상쇄가 있으면 정확한 총 생성량은 아니다. 내부 누적 일 또는 중간 관측으로 확인한다. 각 결합의 최대값 및 전역 B도 별도로 보고한다. RMS가 낮아도 작은 결합에 큰 오류가 숨어 있을 수 있으므로 단독 합격에 쓰지 않는다. 이 정의는 본 연구의 검증 제안이며 잔차 근거는 https://arxiv.org/abs/1602.06434 및 https://arxiv.org/html/2406.17353v1 .

### 9.3 실패를 의도적으로 주입하는 공개 벤치마크 변형

| 조작(제안) | 예상 검출 기준 | 방어하려는 결함 |
|---|---|---|
| effort/flow 포트 하나의 부호 반전 | 양측 실제 입력/출력과 독립 일 차이가 드러남 | orientation 잘못 매핑 |
| force N과 velocity mm/s를 SI 변환 없이 곱함 | 차원은 맞아도 크기가 1000배 달라지는 단위 변환 검사 | 모델 이름만 맞고 SI 변환 누락 |
| T×Qdot 사용 | 단위 W·K로 거절, 직접 W 사용 | thermal domain에 기계 bond를 오용 |
| 이전 구간 입력 대신 새 입력을 기록 | 참조 일 및 상태 차이는 남으나 잔차가 부당하게 줄어듦 | 관측 시점 오류 |
| 두 열용량에 동일/반대 heat flow 강제 | 잔차 0이어도 상태 오차와 안정성 시험에서 기각 가능 | conservation-only false negative |
| D07의 질량만 바꾸고 기존 error script 사용 | 일반화 eigenproblem 참조와 달라져 참조 코드 자체를 기각 | 공개 코드의 범위 오용 |
| OSP normalization과 논문 normalization을 같은 알고리즘 이름으로 처리 | 두 normalized value와 h_next가 독립 재계산에서 불일치 | 버전 및 식 의미 혼동 |
| 큰 h로 event/feedback/stiffness 조건을 넘어감 | 상태 NaN/발산, 시간 불일치 또는 잔차/오차 비수렴 | 단순히 PI 조절이면 안정이라는 가정 |
| 상태 저장 시 PI 이력/누적 열량 제외 | uninterrupted와 복원 후 동일 시점 결과 불일치 | 재개 시 중복·누락 |

위 반례는 §2–§5의 정의 및 공개 소스에서 동기를 얻은 자체 테스트 설계다. 특히 D07의 mass matrix 제한, OSP 부호/정규화 및 저장 미지원은 이미 소스에서 확인했고 실제 제품에서의 결과는 not found.

### 9.4 정식 gate와 forward-only 제약

1. 입력 파일의 해시 및 라이선스가 확인되지 않으면 보존 시험의 정식 근거 등록을 보류한다. reference의 생성 프로그램이 실제 동일 모델을 쓰는지 확인한다.
2. 기준해 및 FMU 내부 적분 정확도를 통신 간격 오차와 분리한다. 고정 h 세분화에서 잔차 및 상태오차가 사전 목표에 수렴하는지 보고한다. 참조해가 없는 비교군은 독립 실측이 있는 군과 별도 평가한다.
3. 해석적으로 0인 잔차의 경우 0에 대한 관측 차수는 정의할 수 없다. 상태 정확도와 물리적 bounds가 반드시 필요하다. 유효 오차 구간에서 h를 줄여도 오차가 감소하지 않고 계약을 넘으면 기각한다. 반올림 바닥, 공간오차 지배 및 불연속은 이유를 분리한다.
4. 정상 전진에서는 이미 완료된 스텝의 오류를 감지하고 다음 h를 조정한다. 완료된 스텝을 reject한다는 뜻은 전체 run/후보를 무효로 표시하는 것이다. 실제 rollback/retry는 상태 복원이 지원될 때만 별도 모드로 사용한다. OSP v0.11.0에는 그 모드의 ECCO 상태 복원 기능이 없음을 명시한다.
5. 같은 물리 계약에서 고정 h와 적응 h를 비교하며 최대 상태오차 및 에너지 예산을 동일한 수준으로 제한한 상태의 스텝수/시간을 보고한다. 논문 최대 93%를 제품 기대 향상률로 사용하지 않는다.

출처 및 설계 근거: https://fmi-standard.org/docs/3.0.2/ ; https://arxiv.org/html/2406.17353v1 ; https://arxiv.org/abs/1602.06434 ; https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/src/cosim/algorithm/ecco_algorithm.cpp ; https://doi.org/10.23967/wccm-apcom.2022.038 .

## 10. 실행 자산 관리 제안 및 미발견 사항

라이브러리 저장 구조 제안(이번 보고서에서는 실제 저장소 파일을 만들지 않음): 외부 원본의 DOI/tag/commit, 라이선스 원문, 다운로드 SHA-256, FMU의 modelDescription 및 binaries platform 목록, 입력/참조 결과, 자체 adapter, 고정된 judging contract, 실제 실행 로그를 별도 경로에 둔다. 원본은 읽기 전용, adapter와 결과는 다른 파일. 제조 장비 validation과 co-simulation numerical verification를 별도 상태로 표시한다. 다운로드 또는 실행하지 않은 자료는 verified/accepted로 표기하지 않고 metadata-confirmed/source-read 등 증거 수준을 나눌 것을 권고한다.

| 질문 또는 누락 근거 | 조사 판정 |
|---|---|
| 비반복 ECCO 구현을 실제 읽었는가 | v0.11.0 C++ 코드 및 3개 테스트, XML, FMU 라이선스 및 크기 확인. 코드 실행은 미수행 |
| 원 ECCO 논문과 정확히 동일한 공개 소스+원시 출력 패키지 | not found. OSP 예제는 동일 benchmark라는 이름만으로 같은 수치 조건이 아님 |
| 2025 Kyllingstad 연구 코드의 DOI와 접근성 | 기관 데이터 등록 확인. DOI 열기 실패, 다운로드·권리·크기 not found |
| preCICE 2023 DOI 재현 자료 | 등록부와 파일 목록·MD5·라이선스 확인, 사례 및 참조 결과 아카이브 바이너리 실행/열람은 미수행 |
| 공개 열전도 기준해 및 기계 정확해 | 소스와 수식 확인. 실제 계산 결과 및 우리 코드와 비교한 RMSE not found |
| 모든 공정, arbitrary CAD와 접촉/유체/열/반응에 공통인 ECCO 물리 계수/허용오차/강성 상한 | not found |
| 독립 실측과 양측 FMI 결합 경계의 W/J 정답을 동시에 가진 공장 데이터 | not found |
| 직접 ECCO 보존 성능 공개 대회 및 leaderboard | not found. Bosch 피드백 timing 챌린지는 간접 시험만 가능 |
| 각 open-source 도구의 최신 모든 이슈 및 플랫폼 실행 가능성 | not found. 이 보고서는 확인한 태그·소스·문서의 제한에 집중 |
| 우리 공통 엔진의 성능 향상률, 상태 복원 정확도, 실측 독립 검증 합격 | not found. 제품 실험을 수행하지 않았음 |

## 11. 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 권고 / 달라지는 개발·판정 | 뒷받침하는 원천 URL |
|---|---|
| ECCO를 라이브러리 이름으로 채택하지 말고 논문식/OSP식/부호 있는 보존 장부를 구별하여 테스트 | https://arxiv.org/abs/1602.06434 ; https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/src/cosim/algorithm/ecco_algorithm.cpp |
| 실제 MIT quarter_truck FMU 두 개와 OSP smoke test를 고정 버전 회귀에 이용하되 독립 참값 assertion을 추가 | https://github.com/open-simulation-platform/libcosim/tree/v0.11.0/tests/data/fmi2/quarter_truck ; https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/tests/ecco_algorithm_multi_bond_test.cpp |
| 상태 저장·재개가 필요한 우리 엔진에서는 ECCO 컨트롤러 상태를 자체 관리하고 별도 재현 시험을 둠 | https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/src/cosim/algorithm/ecco_algorithm.cpp ; https://fmi-standard.org/docs/3.0.2/ |
| 자체 단일 조화진동자에 독립 2질량/3스프링 정확해와 실제 FMI/Python 재현 아카이브를 추가 | https://doi.org/10.18419/DARUS-3549 ; https://doi.org/10.23967/wccm-apcom.2022.038 ; https://github.com/precice/tutorials/tree/master/oscillator |
| 열 쪽에는 manufactured solution과 독립 양측 면적 적분 열량 시험을 추가 | https://precice.org/tutorials-partitioned-heat-conduction ; https://github.com/precice/tutorials/blob/master/partitioned-heat-conduction/solver-fenics/heat.py |
| API 적합성·참조 수치 회귀·물리 보존 인증을 각각 분리, Cross-Check의 시험 목적 제한 준수 | https://github.com/modelica/Reference-FMUs ; https://fmi-standard.org/validation/ ; https://github.com/modelica/fmi-cross-check/blob/master/LICENSE.txt |
| 실제 측정 불확실성의 독립 validation 트랙을 수치 ECCO 통과와 분리 | https://doi.org/10.15129/8a86bbbb-7be8-4a87-be76-0372985ea228 ; https://doi.org/10.15129/94559779-e781-4318-8842-80a2b1201668 |
| 잔차·상태오차의 세분화와 feedback/stiffness 검증 없이는 설정값 후보를 승인하지 않음 | https://arxiv.org/html/2406.17353v1 ; https://doi.org/10.23967/wccm-apcom.2022.038 ; https://github.com/boschresearch/CPSChallenge |
