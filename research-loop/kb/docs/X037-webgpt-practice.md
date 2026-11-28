---
id: X037-webgpt-practice
question_id: X037
domain: common-engine
source: webgpt-practice
title: 연성 해석의 에너지 누설 검출
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #14 — 각 해석기가 정상 종료해도 연결 경계에서 비물리적인 에너지가 생길 수 있으므로 검증이 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X037 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X037 — FMI 공동 시뮬레이션의 에너지 생성 감시: 산업 도구의 실제 계약, 계측 및 합격 판정

조사일: 2026-11-28. 대상: TAKT 공정 독립 공통 물리 엔진. 시각: 현장 실무 · 표준 · 벤더. Deep Research 미사용.

기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X037/webgpt.md (읽은 blob SHA 37505d0a5964c27715602eade49950323666ed97)의 전력 결합 이론, ECCO 및 NEPCE 논문 수치, 열용량·조화진동자 해석 시험을 전제로 한다. 여기서는 논문 재요약보다 **실제 공개 제품의 구현을 확인하고 산업계에서 실행·검증·인수할 때 필요한 계약을 추가**한다. 특히 기존 보고서에서 열지 못했던 OSP ECCO C++ 소스 및 Python 테스트/XML을 GitHub 연결을 통해 직접 열람했다. 기존 파일에는 손대지 않는다.

## 0. 결론: 도입할 것과 도입하면 안 되는 것

**우선 채택: 에너지 장부를 독립적인 계측 기능으로 두고, 통신 간격 조절기와 물리적 결과의 인수 판정을 분리한다.** 솔버가 정상 전진하는 각 구간의 실제 입력과 양측 전력 또는 열·일 누적량을 이용한다. 감시기의 계산 결과는 다음 구간을 설정하는 데 즉시 활용할 수 있지만, 롤백 없이 이미 계산된 구간을 고칠 수는 없다.

이 조사에서 새로 확인한 가장 중요한 사실은 OSP libcosim **v0.11.0**이 ECCO를 실제 코드와 공개 테스트로 제공하면서도 (i) 논문의 분모와 다른 에너지 정규화, (ii) 절댓값 잔차, (iii) 최초 스텝의 적응 계산 생략, (iv) ECCO 알고리즘 자체의 상태 저장/복원 미지원이라는 제약을 갖는다는 것이다. 같은 이름의 알고리즘이라고 하여 우리의 상태 복원 및 보존 요구를 자동 충족하지 않는다. 근거: https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/src/cosim/algorithm/ecco_algorithm.cpp ; https://github.com/open-simulation-platform/libcosim/releases/tag/v0.11.0 .

산업계의 문서화된 실무에는 또 다른 축이 있다. MathWorks는 통신 간격과 FMU 내부 간격의 분리 및 입력 보상을, Ansys는 결합 시간척도, 반복 수렴 및 보존형 공간 매핑을, Altair는 지원 기능에 따른 롤백·도함수 활용을 제공한다. 이것은 서로 다른 방법의 실제 구현 사례이지 동일한 ECCO의 상용 인증 사례가 아니다. 근거: https://www.mathworks.com/help/simulink/slref/using-numerical-compensation-for-co-simulation-integration.html ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/sysc_th/sysc_bestpractices_general_transientaccuracy.html ; https://2023.help.altair.com/2023/twinactivate/help/en_us/block_reference_guide/Activate/CoSimulation/FMU.html .

제안 판정: **조건부 채택**. 우선 fixed-step + 관측 전용 장부 → 해석 참조 시험 → 가변 간격 지원 FMU만 적응 실행 → 별도 상태·보존·측정 증거로 인수. 에너지 잔차가 작아도 상태 정확도가 부족하거나 제약을 위반한 결과는 기각한다. ECCO 적용으로 자체 성숙도 65/100 또는 실측 정확도 4/10 항목을 자동 상향하지 않는다. 이는 현재 프로젝트 정보와 이 보고서의 제안이다. 산업 검증의 근거: https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://fmi-standard.org/validation/ .

## 1. 자료의 성격과 확인 범위

| ID | 기관/저자, 연도, 문서·판·절 | 증거 수준 및 원문 URL |
|---|---|---|
| P1 | Modelica Association Project FMI, 2024-11-27, FMI 3.0.2, §2.2.7.4, §2.4, §4 | 공개 규격 본문. https://fmi-standard.org/docs/3.0.2/ |
| P2 | Modelica Association Project SSP, 2026-05-05, SSP 2.0.1, §1–5 | 공개 규격 본문. https://ssp-standard.org/docs/2.0.1/ |
| P3 | Open Simulation Platform, OSP Interface Specification v1.0.1 안내, OSP-IS §3–4 및 validator 안내 | 공식 소개·링크 확인; 세부 PDF 조항 전체 검토 아님. https://opensimulationplatform.com/specification/ |
| P4 | OSP, libcosim v0.11.0 (2025-03-31 릴리스 노트), ECCO 소스·파서·시험 | GitHub 태그 고정 실제 소스 확인. https://github.com/open-simulation-platform/libcosim/releases/tag/v0.11.0 ; https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/src/cosim/algorithm/ecco_algorithm.cpp |
| P5 | OSP, libcosimpy master, ECCO 테스트 및 quarter_truck XML | 파일 원문 확인; 실행하지 않음. https://github.com/open-simulation-platform/libcosimpy/blob/master/tests/test_ecco_algorithm.py ; https://github.com/open-simulation-platform/libcosimpy/blob/master/tests/data/fmi2/quarter_truck/OspSystemStructure.xml |
| P6 | OSP (DNV GL, Kongsberg Maritime CM, SINTEF Ocean, NTNU), 2020 표시, Quarter-Truck, House, Results logging; Joint Industry Project use cases | 공식 데모·사례 및 구성 지침. https://open-simulation-platform.github.io/cosim-demo-app/Quarter-Truck ; https://open-simulation-platform.github.io/cosim-demo-app/House ; https://open-simulation-platform.github.io/libcosim/logging ; https://opensimulationplatform.com/use-cases |
| P7 | MathWorks, Simulink FMU Builder 및 Numerical Compensation for Co-Simulation Integration (온라인 문서, 발행일 not found; 2026-11-28 열람) | 제품 지침·수치 예제. https://www.mathworks.com/help/fmuexport/ug/export-simulink-models-to-functional-mock-up-units.html ; https://www.mathworks.com/help/simulink/slref/using-numerical-compensation-for-co-simulation-integration.html |
| P8 | MathWorks, Simscape R2026b Energy Accounting 및 getEnergyInfo | 제품 기능 안내, 일부 상세 페이지 검색 원문으로 확인; 온라인 감시 기능과 구별. https://www.mathworks.com/help/simscape/energy-accounting.html ; https://www.mathworks.com/help/simscape/ref/getenergyinfo.html ; https://www.mathworks.com/help/simscape/ug/about-energy-accounting.html ; https://www.mathworks.com/help/simscape/ug/energy-accounting-in-fluid-domains.html |
| P9 | Ansys System Coupling Theory Guide 2025 R2, Improving the Accuracy of Transient Analyses; User's Guide 2026 R1, Evaluating Convergence of Data Transfers, Mapping Types; Theory Guide CHT | 온라인 지침·수치 기준. Mapping/CHT 상세 열기는 캐시 실패하여 검색 원문 범위만 사용. https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/sysc_th/sysc_bestpractices_general_transientaccuracy.html ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/sysc_ug/sysc_eval_conv.html ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/sysc_ug/datatransfers_mappingtype.html ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/sysc_th/sysc_th_cht.html |
| P10 | Altair Twin Activate 2022.3, FMU block, CoSimulation 参数 | 공식 매뉴얼 본문. https://2023.help.altair.com/2023/twinactivate/help/en_us/block_reference_guide/Activate/CoSimulation/FMU.html |
| P11 | preCICE, Acceleration configuration (2026-10-20 갱신 표시), Mapping class reference | 오픈소스 산업 다중물리 결합 라이브러리 문서; FMI와 동일 API 아님. https://precice.org/docs/configuration/basics/acceleration/ ; https://precice.org/doxygen/main/classprecice_1_1mapping_1_1Mapping.html |
| P12 | ASME V&V 20-2009 (R2021), Computational Fluid Dynamics and Heat Transfer | 공식 공개 범위/초록; 유료 규격 전문 not found. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer |
| P13 | ASHRAE Standard 140-2023, Method of Test for Evaluating Building Performance Simulation Software; ASHRAE Handbook Fundamentals 2025, Ch.19 §10.1, Tables 10–11 | 공식 표준 소개·핸드북 검색 원문; 유료 규격 전체 조항 not found. https://www.ashrae.org/technical-resources/bookstore/ashrae-building-energy-simulation-and-performance-modeling-resources ; https://handbook.ashrae.org/Handbooks/F25/IP/F25_Ch19/F25_Ch19_ip.aspx |
| P14 | ISO 23247-6:2026, Digital twin composition, Ed.1, 2026-07; ISO 23247-5:2026, Digital thread, Ed.1, 2026-06; ISO/TR 23247-100:2025, semiconductor ingot growth use case | ISO 공개 범위와 서지; 유료 전문 not found. https://www.iso.org/standard/87426.html ; https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/74/87425.html ; https://www.iso.org/standard/90387.html |
| P15 | prostep ivip SmartSE, PSI 11 V4, Part H Credible Simulation Process Framework (2025-07-16); Simulation Credibility Assessment 백서 (2025-12-12) | 산업 협회 공개 서지 및 소개; 세부 전문·절별 수치 not found. https://www.prostep.org/en/medialibrary/detail?ai%5Baction%5D=detail&ai%5Bcontroller%5D=Catalog&ai%5Bd_name%5D=prostep-ivip-smartse-recommendation-2025-psi-11-v-4-0-part-h-credible-simulation-process&ai%5Bd_pos%5D=8 ; https://www.prostep.org/en/medialibrary/detail?ai%5Baction%5D=detail&ai%5Bcontroller%5D=Catalog&ai%5Bd_name%5D=smart-systems-engineering-smartse-simulation-credibility-assessment&ai%5Bd_pos%5D=5 |
| P16 | Modelica Association, Validate your FMUs, 온라인 안내 | 검증 도구의 책임 범위 확인. https://fmi-standard.org/validation/ |
| S1 | Severin Sadjina, Lars T. Kyllingstad, Eilif Pedersen, Stian Skjong, 2017 (online 2016), Engineering with Computers 33, 607–620 | ECCO 원논문 서지 및 초록 재확인. https://arxiv.org/abs/1602.06434 ; https://doi.org/10.1007/s00366-016-0492-8 |
| S2 | Sadjina 등, Energy conservation and co-simulation: Background and challenges, ICBGM 2024 proceedings, SINTEF 발행 서지 2025 | 제공 시드 재확인; 전문 not found. https://www.sintef.no/en/publications/publication/2365962/ |

이하 [표준]은 해당 규격이 규정하는 범위, [벤더]는 제품의 지원 기능·예시, [사례]는 실제 산업 컨소시엄 또는 데모의 공개 기록, [제안]은 이 조사에서 도출한 구현·인수 방법이다. 출처에 없는 값을 제조업 평균이나 표준 의무값으로 표현하지 않는다.

## 2. 산업 표준은 무엇을 보증하는가

### 2.1 FMI와 SSP는 실행 및 교환 계약이지 보존 인증이 아니다

FMI 3.0.2(§4)는 CS FMU 자체의 내부 해법을 importer로부터 독립시키고 통신점에서 데이터 교환을 조정하도록 한다. 통신 간격 가변 여부, 중간 업데이트, 조기 반환, FMU 상태 접근 등은 지원 기능에 따라 달라진다. 공개 규격은 importer의 결합 알고리즘 자체를 정하지 않는다. 따라서 FMI 적합성은 물리적 에너지 보존 적합성과 별개다. [표준] https://fmi-standard.org/docs/3.0.2/ .

SSP 2.0.1은 모델을 연결한 시스템 구조, 파라미터, 단위, 변환과 패키징을 교환하는 규격이다. §1.2.4는 실행에 필요한 솔버 설정 등을 핵심 SSP 자체가 모두 담지 않는다는 범위를 설명하며 §2는 확장 메커니즘을 제시한다. [표준] https://ssp-standard.org/docs/2.0.1/ .

OSP-IS는 FMI 2.0에 포트 의미를 추가하는 산업 확장이다. 온톨로지, XML 스키마, 검증 도구를 제공한다. 이것은 CAD 면이나 FMU 변수의 단위만 보고 물리 결합의 의미를 추측하지 말라는 직접적인 설계 참고 사례다. [사례/규격 확장] https://opensimulationplatform.com/specification/ .

| 계약 계층 | 실제 표준·도구의 역할 | 우리 엔진이 별도로 보유해야 할 정보 |
|---|---|---|
| 모델 실행 | FMI: 버전, 변수, 단위, capability, doStep 계약 | 실제 입출력 시각, 보간 방법, 허용 격자, 이벤트 정책 |
| 시스템 조립 | SSP: 연결 구조, 파라미터, 단위 변환 | 결합 식 버전, 물리 경계 방향, 상태 소유권, 허용오차 |
| 포트 의미 | OSP-IS: 변수 그룹, 의미, 구조 검사 | 열량과 온도 구별, 힘의 작용점, 외부 일/열 및 저장 요소 |
| 수치 검증 | FMI validator는 파일·API 수준의 정적/실행 적합성 | 결합 잔차와 독립 상태 참조 |
| 물리 검증 | ASME V&V 20 등은 특정 용도의 결과와 데이터 비교 | 실제 장비 조건, 측정 불확실성, 사전 승인된 오차 |

출처: https://fmi-standard.org/docs/3.0.2/ ; https://ssp-standard.org/docs/2.0.1/ ; https://opensimulationplatform.com/specification/ ; https://fmi-standard.org/validation/ ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer . 오른쪽 열은 자체 구현 제안이다.

### 2.2 제조·자동차의 신뢰성 요구를 연결

ISO 23247-6:2026은 통합형·통일형·연합형 디지털 트윈 조합을 구분하며 제조업의 서로 다른 공급자 모델의 상호운용에 관한 절차를 다룬다. Part 5는 수명주기 디지털 스레드를, TR 23247-100:2025는 반도체 잉곳 성장 관리의 적용 예를 다룬다. 이들은 우리 CAD–모델–실행–판정 연결에 관련된 배경이지만 FMI 에너지 오차 제어식이나 공정별 수치 허용치를 제공한다는 근거는 확보하지 못했다. [표준 공개 범위] https://www.iso.org/standard/87426.html ; https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/74/87425.html ; https://www.iso.org/standard/90387.html .

prostep ivip SmartSE PSI 11 V4 Part H 및 2025년 신뢰성 평가 백서는 자동차 개발에서 업체 간 모델·시뮬레이션 협업과 신뢰성 평가를 연결한다. 공개 소개에서 M&S Credibility Levels는 정성적인 신뢰성 평가 수단으로 제시된다. 해당 등급이 에너지 잔차 특정 수치로 자동 결정된다는 근거는 not found. [산업 권고] https://www.prostep.org/en/medialibrary/detail?ai%5Baction%5D=detail&ai%5Bcontroller%5D=Catalog&ai%5Bd_name%5D=prostep-ivip-smartse-recommendation-2025-psi-11-v-4-0-part-h-credible-simulation-process&ai%5Bd_pos%5D=8 ; https://www.prostep.org/en/medialibrary/detail?ai%5Baction%5D=detail&ai%5Bcontroller%5D=Catalog&ai%5Bd_name%5D=smart-systems-engineering-smartse-simulation-credibility-assessment&ai%5Bd_pos%5D=5 .

ISO/IEC/SEMI/VDA/VDI/ASTM/SAE의 직접적인 FMI 에너지 잔차 강제 조항, ECCO PI 계수의 공인 허용 범위, 제조 장비 공통 합격 J 및 % 값: **not found**. 관련 없는 표준 번호를 유사한 제목만으로 인용하지 않는다. ASME 및 ASHRAE의 시험 방법을 아래에서 적용 가능한 참고로 사용한다. 유료 원문 전체를 확인하지 않았으므로 이들 기관에 관련 규정이 절대 존재하지 않는다고 주장하지 않는다.

## 3. 현장에서 먼저 해야 할 일: 경계·단위·공간 매핑 계약

### 3.1 파워 본드 또는 직접 열/물질 플럭스

[제안, 물리식의 정의] 모든 물리 전력은 해당 하위 모델 안으로 유입될 때 양(+)으로 정규화한다. 저장 없는 연결에서 두 모델의 전력 합이 0이어야 한다. 기계·전기에서 노력/흐름 변수의 곱을 계산하되 열의 경우 열유량 자체가 W이다.

| 종류 | 공급·소비 FMU가 독립적으로 기록할 값 | 전력 [W] | 검사할 전제 |
|---|---|---|---|
| 1D 병진 | F [N], v [m/s] | $Fv$ | 힘 부호, 같은 작용점 |
| 회전 | $\tau$ [N m], $\omega$ [rad/s] | $\tau\omega$ | 회전축, 좌표 변환 |
| 3D 기계 | $\mathbf F,\mathbf v,\boldsymbol\tau,\boldsymbol\omega$ | $\mathbf F\cdot\mathbf v+\boldsymbol\tau\cdot\boldsymbol\omega$ | 동일 좌표계·작용점 |
| 전기 | V [V], I [A] | $VI$ | 전압·전류 방향 |
| 열 | $\dot Q$ [W], T [K] | $\dot Q$ | 온도×열유량을 사용하지 않음 |
| 등온 유압의 기계적 전달 | p [Pa], $q_v$ [m³/s] | $p q_v$ | 전체 열유체 에너지와 동일시하지 않음 |
| 열유체 | $\dot m$ [kg/s], 유동방향 비엔탈피 $h_s$ [J/kg] | $\dot m h_s$ (필요 시 운동·위치 에너지 포함) | 질량·성분·엔탈피 기준 일치, 중복 유동일 금지 |

수식 및 포트 근거: https://arxiv.org/abs/1602.06434 ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Thermal.HeatTransfer.Interfaces.HeatPort_a.html ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Fluid.UsersGuide.ComponentDefinition.FluidConnectors.html . 열유체의 에너지와 엑서지 구별을 명시적으로 다루는 상용 문서: https://www.mathworks.com/help/simscape/ug/energy-accounting-in-fluid-domains.html .

실무상 중요한 차이: 온도, 제어 설정값, 속도 단독, 압력 단독은 에너지가 아니다. CAD에서 하나의 면이 열 접촉면으로 분류되어도 면 양쪽의 플럭스가 실제로 계측되는지는 별개다. 열전도체가 물리적 저장을 가지면 이를 독립 영역으로 장부에 넣고, 무저장 접촉면으로 다룰 때만 양쪽 합의 0을 요구한다. [제안] 포트 레지스트리에는 다음 값을 필수로 둔다.

| 필드 | 단위·예 | 의미 |
|---|---|---|
| bondId / faceRoleId / regionId | 고유 ID | CAD 변경 추적 및 동일 경계의 양측 연결 |
| domain / portKind | thermalFlux, translationalPower, fluidEnthalpy 등 | 사용할 보존식 버전 |
| endpointA/B | FMU ID, valueReference, input/output | 같은 물리 경계의 실제 변수 |
| sign / frame / point | ±1, 좌표계, 위치[m] | 유입 부호 및 기준 |
| units / transforms | SI, scale, offset | 변환 기록, 온도의 절대/차이 구분 |
| storageOwner / sourceOwner | component ID 또는 none | 저장·발열·손실 중복 및 누락 방지 |
| observationKind | endpoint, intermediate, integrated, unsupported | 근사와 직접 누적량 구별 |
| validity | 유량 방향·물성 범위·FMU 버전 | 검증된 범위 밖 사용 시 인증 보류 |

설계 근거: FMI 3.0.2 §2.4.3, §2.4.9 https://fmi-standard.org/docs/3.0.2/ ; OSP-IS https://opensimulationplatform.com/specification/ ; SSP §2 및 §5 https://ssp-standard.org/docs/2.0.1/ .

### 3.2 CAD 면 분할과 보존형 매핑: ECCO 전에 생기는 오류

Ansys System Coupling은 온도/열전달계수처럼 분포를 보존할 intensive 데이터와 열전달률·힘처럼 합을 보존할 extensive 데이터를 다른 매핑으로 다룬다. 공간 매핑의 보존성은 시간 결합의 보존성과 다르다. 비중첩 영역과 곡면 벡터 매핑에서는 별도 진단이 필요하다. [벤더] https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/sysc_ug/datatransfers_mappingtype.html ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/sysc_th/datatransfers_mapping_process.html . preCICE도 변위/온도에는 consistent, 힘에는 conservative, 표면 적분을 보존할 열유속 등에는 scaled-consistent의 선택을 설명한다. https://precice.org/doxygen/main/classprecice_1_1mapping_1_1Mapping.html .

[제안 및 대수적 유도] CAD 면을 소스 요소 $i$와 대상 요소 $j$로 나누고 열유속 $q_i''$ [W/m²], 면적 $A_i$ [m²]를 두면 $Q_i=q_i''A_i$ [W]이다. 열률 매핑 $Q'_j=\sum_i M_{ji}Q_i$가 완전히 중첩된 무저장 면에서 전역 보존을 만족하려면 각 소스 열률의 배분합이 1, 즉 $\sum_j M_{ji}=1$이어야 한다. 이 조건에서 $\sum_j Q'_j=\sum_i Q_i$. 방향 반대 포트의 부호는 그 후 별도로 적용한다. 비중첩 부분은 0으로 조용히 없애지 말고 외부 경계 또는 미매핑 영역으로 장부에 분류한다. 단위 변환과 면적을 중복 적용하지 않는다.

기계의 경우 변위 매핑 $\mathbf x_B=M\mathbf x_A$가 주어진다면 가상 일 $\mathbf F_A^T\delta\mathbf x_A=\mathbf F_B^T\delta\mathbf x_B$의 대수로부터 $\mathbf F_A=M^T\mathbf F_B$가 대응한다(동일 일 방향; 물리 작용·반작용 부호는 별도). 시간불변 $M$의 경우 속도에도 같은 관계가 성립한다. 움직이는 격자, 토크 기준 변화, 비선형 매핑에서는 추가 항 및 별도 검증이 필요하다. 이는 벤더 알고리즘을 그대로 인용한 것이 아니라 보존 검사 제안이다.

공간 오류 $R_{\rm map}=\sum_jQ'_j-\sum_iQ_i$ [W]와 FMU 시간 잔차 $R_{\rm time}$ [W]를 별도 계산한다. 같은 항을 양쪽 장부에 중복 부과하지 않도록 매핑 전후 각 값을 기록한다. 공간 검사를 먼저 통과시키고 고정 메시에서 통신 간격 sweep을 수행한다. arbitrary STEP 형상에 자동 보존 매핑을 보장하는 공장 범용 오차 허용값은 not found. 참고: https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/sysc_ug/datatransfers_mappingtype.html ; https://precice.org/doxygen/main/classprecice_1_1mapping_1_1Mapping.html .

## 4. 정상 진행 중의 계측과 시간격자

### 4.1 사용자 조작, 내부 적분, 통신, 제어 갱신을 구분

[표준] FMI 3.0.2의 doStep은 현재 통신점과 요청 간격을 사용하고 실제 반환된 시각과 상태를 확인해야 한다. Intermediate Update Mode 및 early return은 기능 지원 여부를 따른다. https://fmi-standard.org/docs/3.0.2/ §4.

[벤더] MathWorks FMU export 지침은 내부 고정 간격을 모델 이산율과 정합시키고, 물리량을 표현한 샘플링 신호의 CS 통신 간격을 내부 기본 간격의 정수배로 잡을 수 있도록 안내한다. 실제 이산 제어/로직의 샘플링 신호에는 통신 간격이 그 주기의 약수이고 주기보다 크지 않아야 한다는 조건을 제시한다. 이 지침은 Simulink export 조건이지 모든 FMI 구현의 보편 제약으로 확대하지 않는다. https://www.mathworks.com/help/fmuexport/ug/export-simulink-models-to-functional-mock-up-units.html .

내부 고정 스텝 $\delta_i$ [s], 제어 갱신 주기 $T_c$ [s], 통신 간격 $h$ [s]라면 이 조건의 예는

$$h=n_i\delta_i,\quad n_i\in\mathbb N^+,\qquad T_c=m h,\quad m\in\mathbb N^+.$$

[제안] 실제 capability와 사용 조건을 만족하는 공통 허용집합 $\mathcal H$를 만든다. 다음 예정 이벤트 시각 $t_{\rm event}$가 알려졌으면

$$h_{\rm next}=\max\{h\in\mathcal H:h\le \min(h_{\rm PI},h_{\rm validated},t_{\rm event}-t_n)\}.$$

집합이 비거나 FMU별 시간격자가 양립하지 않으면 현재 실행의 시간 계약을 위반한 것으로 처리한다. 무리하게 작은 소수 스텝을 전달하지 않는다. 이벤트·고정격자 및 실제 종료 시각에 관한 근거: https://fmi-standard.org/docs/3.0.2/ ; https://www.mathworks.com/help/fmuexport/ug/export-simulink-models-to-functional-mock-up-units.html . 식 자체는 구현 제안이다.

### 4.2 스텝 단위 실행 순서

| 단계 | importer가 확보할 데이터 | 판정/처리 |
|---|---|---|
| 사전 | capability, 모델 해시, 변수 참조·단위·단위 변환 | 지원 불가/불일치 시 결합 등록 기각 |
| $t_n$ | 이전 출력, 실제로 set 할 값, 유지/외삽 규약, 제어 시각 | 실제 적용 입력을 immutable record로 저장 |
| doStep | FMU별 요청 시각/간격, 중간 샘플(지원 시) | 중간 데이터가 없으면 unknown으로 표기 |
| 종료 직후 | $t_{n+1}$ 실제 도달, 반환 코드, 이벤트 전 값, 새 입력을 set 하기 전 양측 출력 | 불일치 시 정상 통신점으로 처리 금지 |
| 감시 | W, J, 적분법, signed/absolute, 상태 제약 | 이미 실행된 구간의 판정 |
| 다음 입력·간격 | 갱신된 출력, 실제 사용할 입력, 다음 $h$ | 다음 구간에만 적용 |
| 실행 종료 | 보존·상태·검증 계약, 스텝 이력 | 통과/미검증/기각 구분 |

이 순서는 아래 libcosim v0.11.0의 do_step에서 실제로 확인한 **전진→간격조정→변수전송** 순서와 FMI 계약을 결합한 제안이다. 출처: https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/src/cosim/algorithm/ecco_algorithm.cpp#L166-L243 ; https://fmi-standard.org/docs/3.0.2/ .

롤백 없는 상태에서 한 FMU가 조기 종료하고 다른 FMU가 그보다 더 진행했다면 단순히 최소 반환 시각을 공통 시각이라고 표시해서는 안 된다. 이벤트 경계에 맞춰 미리 자를 수 없는 경우 실행을 기각하거나 별도 검증된 동기화 방법을 사용한다. 이미 실행한 구간의 무효 판정과 실제 재계산은 다른 동작이다. [제안] 근거: FMI 3.0.2 §4.1.3, §2.2.7.4 https://fmi-standard.org/docs/3.0.2/ .

## 5. 새로 읽은 OSP ECCO 소스 감사 — 논문과 구현의 차이

### 5.1 확인한 버전과 파일

C++ v0.11.0의 핵심 구현 blob SHA ab3503d0dc461435be2267ceeeba409f05244f9b. 헤더 blob b9bdc597742b8d040ce5aa03ca3347542de30019. OSP XML parser blob 038ebc40fe5fc63d3f32642704889aa164942c8a. 소스와 테스트를 GitHub 연결에서 직접 읽었다. 빌드 및 실행은 하지 않았다.

- C++ 구현 https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/src/cosim/algorithm/ecco_algorithm.cpp
- C++ API https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/include/cosim/algorithm/ecco_algorithm.hpp
- 파서 https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/src/cosim/osp_config_parser.cpp
- XML 스키마 https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/data/xsd/OspSystemStructure.xsd
- Python 테스트 https://github.com/open-simulation-platform/libcosimpy/blob/master/tests/test_ecco_algorithm.py (blob b52db4af1f39473c09df8c0604b169038d95ecc0)
- Python XML https://github.com/open-simulation-platform/libcosimpy/blob/master/tests/data/fmi2/quarter_truck/OspSystemStructure.xml (blob 04bed3b79c21fe65baa86d7e60ece654aa12277a)

### 5.2 실제 구현 수식과 부호

원 논문의 결합별 signed 에너지 잔차는 양쪽 방향을 표준화하면 $R_{E,k}=\int (p_{A,k}^{in}+p_{B,k}^{in})\,dt$ [J]이며, 논문은 전력 결합에 전달된 에너지 및 특성 에너지에 따라 정규화한다. Sadjina, Kyllingstad, Pedersen, Skjong (2017), Engineering with Computers 33, 607–620, 식 (10), (14), (15). https://doi.org/10.1007/s00366-016-0492-8 ; https://arxiv.org/abs/1602.06434 . 자세한 원식과 도출은 기존 조사 참조.

그러나 실제 v0.11.0 구현의 adjust_step_size는 **같은 전달 방향으로 값이 정합되는 power bond**를 대상으로 다음 계산을 한다(소스 L252–307의 대수적 재표현).

$$P_{A,k}=u_{A,k}y_{A,k},\quad P_{B,k}=u_{B,k}y_{B,k}\quad [W],$$
$$D_k=|P_{A,k}-P_{B,k}|,\quad d_k=h_nD_k\quad [J],$$
$$L_E=h_n\max_{j=1,\ldots,N}D_j=\max_j d_j\quad [J],$$
$$\epsilon_n^{\mathrm{OSP}}=\sqrt{\frac{1}{N}\sum_{k=1}^N\left(\frac{d_k}{a+rL_E}\right)^2}.$$

$u,y$: FMU의 입·출력 값, $N$: 등록된 power bond 수, $a$: abs_tolerance (입출력 곱이 W라면 J 차원), $r$: rel_tolerance (무차원), $L_E$: **최대 잔차 에너지**, 실제 전달 에너지가 아니다. 두 포트의 에너지 값으로 $hP_A,hP_B$를 따로 벡터에 추가한다. N=0이면 간격을 그대로 반환한다. 출처: https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/src/cosim/algorithm/ecco_algorithm.cpp#L252-L307 .

PI 갱신은

$$g_n=\alpha\epsilon_n^{-(k_I+k_P)}\epsilon_{n-1}^{k_P},$$
$$h_{n+1}=\operatorname{clip}\left(h_n\operatorname{clip}(g_n,\theta_{\min},\theta_{\max}),h_{\min},h_{\max}\right).$$

$\alpha,k_P,k_I,\theta_{\min},\theta_{\max}$는 무차원, $h$는 초. 소스는 이전 또는 현재 $\epsilon=0$이면 현재 간격을 유지하며 적응을 최초 스텝에는 시행하지 않는다. 일반 알고리즘 설명과 정확히 같은 예외 처리라고 단정하지 않는다. https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/src/cosim/algorithm/ecco_algorithm.cpp#L211-L307 .

**우리 사례에 중요한 분석**:

1. 논문의 signed 잔차를 생성/누출로 분류해야 하는 우리 용도에는 OSP의 $|P_A-P_B|$만으로 부족하다. 각 포트의 물리적 유입 방향을 먼저 정의한다. 예: 이미 유입 방향으로 정규화된 $+10$ W와 $-10$ W는 정확한 전달이지만 OSP 차분에 그대로 넣으면 20 W의 오류가 된다. 두 물리 전력의 signed 합을 별도로 제공한다.
2. OSP 분모 $a+r L_E$는 전달량 척도가 아니라 오류의 최댓값이다. 한 결합에서 $d\gg a/r$이면 $\epsilon=d/(a+rd)\to 1/r$이다(직접 유도). 따라서 해당 r은 일반적인 전달 에너지 대비 상대오차 목표와 같지 않다. 예를 들어 $r=10^{-6}$을 공정 열 전달량 1 ppm 합격으로 설명하면 안 된다.
3. 첫 구간도 실제 에너지 생성이 가능하다. 적응 초기화와 관계없이 독립 장부는 첫 구간부터 관측한다.
4. 순서상 모든 FMU의 do_step 완료 후 새 출력 전송 전에 잔차를 평가하는 구조는 좋다. 반면 기능상 공통 간격으로 실행하며 add_simulator의 stepSizeHint를 사용하지 않는다. 이를 임의 다중 속도·조기 반환 지원의 근거로 쓰지 않는다.
5. 소스 L235–243의 ECCO export_current_state/import_state는 unsupported_feature 예외를 발생시킨다. 릴리스 노트의 FMI2 FMU 상태 저장 기능과 **ECCO 알고리즘 자체의 저장 기능**은 별개다. TAKT의 중간 상태 저장·복원 요구와 직접 충돌할 수 있다.
6. add_power_bond 및 adjust_step_size는 스칼라 real 값의 곱을 이용하며 다차원 bond에 관한 TODO가 있다. 3D 힘·속도의 내적과 열유량 직접 사용, 유체 다성분 보존을 자동 처리한다는 근거는 not found. 각각의 축에 별개 본드를 만드는 경우 물리적 결합 단위와 RMS 희석을 검토한다.

근거: https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/src/cosim/algorithm/ecco_algorithm.cpp ; https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/include/cosim/algorithm/ecco_algorithm.hpp ; https://github.com/open-simulation-platform/libcosim/releases/tag/v0.11.0 . 위 수치 예와 극한은 본 문서의 대수적 분석이다. 다른 버전에도 동일한 결함이 있다는 주장은 하지 않는다.

### 5.3 공개 구현에서 사용되는 수치: 제조업 허용값이 아니다

| 설정 | Python 명시 테스트 | C++ v0.11.0 quarter_truck XML / Python XML | OSP 공식 구성 문서의 표 |
|---|---:|---:|---:|
| 초기 간격 [s] | 1e-4 | 1e-4 | 0.01 |
| 최소 간격 [s] | 1e-4 | 1e-5 | MinimumStepSize=0.1 |
| 최대 간격 [s] | 0.01 | 0.01 | MaximumStepSize=1e-4 |
| safety factor [-] | 0.8 | 0.99 | 0.99 |
| 최소/최대 변화율 [-] | 0.2 / 1.5 | 0.2 / 1.5 | 0.2 / 1.5 |
| $k_P/k_I$ [-] | 0.2 / 0.15 | 0.2 / 0.15 | 0.2 / 0.15 |
| 절대 허용치 (위 계산에서 J) | 1e-4 | 1e-6 | 1e-6 |
| 상대 허용치 [-] | 1e-4 | 1e-6 | 1e-6 |

출처: https://github.com/open-simulation-platform/libcosimpy/blob/master/tests/test_ecco_algorithm.py ; https://github.com/open-simulation-platform/libcosimpy/blob/master/tests/data/fmi2/quarter_truck/OspSystemStructure.xml ; https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/tests/data/fmi2/quarter_truck/OspSystemStructure.xml ; https://open-simulation-platform.github.io/libcosim/configuration .

**문서 불일치 주의**: 공식 구성 웹 문서는 MinimumStepSize에 0.1, MaximumStepSize에 1e-4를 표시하고 설명도 최소·최대가 뒤바뀌어 있다. 이를 그대로 넣으면 v0.11.0 생성자의 $0<h_{\min}\le h_{\rm init}\le h_{\max}$ 검사를 만족하지 못한다. 파서 L494–520는 XML 최소·최대 값을 이름 그대로 읽는다. 안전한 결론은 문서 오기 가능성이 있으며 실코드·버전 고정 테스트 값으로 확인해야 한다는 것이다. 실제 기본값으로 수정된 수치는 not found; 위 표의 문서 값을 추정으로 바꾸지 않았다. 출처: https://open-simulation-platform.github.io/libcosim/configuration ; https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/src/cosim/algorithm/ecco_algorithm.cpp#L29-L37 ; https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/src/cosim/osp_config_parser.cpp#L494-L520 .

XML 구성의 powerBond라는 같은 ID를 두 개의 VariableConnection에 지정하고 causality를 명시한다. 파서 add_power_bonds는 정확히 두 연결을 검사한다. v0.11.0 C++ fixture의 causality 표기는 Python master fixture의 동일 변수 표기와 서로 뒤집혀 있다. 실제 FMU의 XML causal direction을 비교·실행하지 않았으므로 원인을 단정하지 않고 호환성 검산 대상으로 지정한다. **복사하여 범용 템플릿으로 쓰지 말 것.** 출처: https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/src/cosim/osp_config_parser.cpp#L806-L904 ; https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/tests/data/fmi2/quarter_truck/OspSystemStructure.xml ; https://github.com/open-simulation-platform/libcosimpy/blob/master/tests/data/fmi2/quarter_truck/OspSystemStructure.xml .

### 5.4 실제 테스트가 무엇을 합격시키는가

| 공개 테스트 | 코드에서 확인한 시험 내용 | 한계 |
|---|---|---|
| Python test_ecco_algorithm_simulate | Chassis/Wheel 두 FMU, 질량 400/40 kg, Euler 내부 간격 1e-5 s, 4 s 실행에 해당하는 4e9 시간 인수, 관측 buffer 500000, 마지막 100개 샘플의 절대 전력 차가 각각 1e-2 미만 | 전체 시간 최대·누적 생성량, 독립 변위·속도 참조, 이벤트 근처의 수렴은 이 assertion으로 보증하지 않음. 소스 확인, 실행 결과 not found |
| C++ from_system_structure | quarter_truck XML로 구성, 두 simulator 확인, 실시간 옵션 off, 0.1 s까지 실행 성공 확인 | 에너지 정확도 별도 assertion 없음 |
| C++ multi_bond | 4 s까지 실행, time series 및 CSV, 가변 통신 간격/속도 로깅 | 파일 이름에 multi_bond가 있어도 공장 다중물리 정확도를 인정할 근거 아님 |
| C++ ecco_algorithm_test | 두 mock slave ($\dot x_1=-2x_1+u_1,\ \dot x_2=-x_2+u_2$)를 연결, 15 s, 로그 기록 | 일반 신호를 이용한 실행 시험으로 실제 단위 W인 보존 벤치마크가 아님 |

근거: https://github.com/open-simulation-platform/libcosimpy/blob/master/tests/test_ecco_algorithm.py ; https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/tests/ecco_algorithm_from_system_structure_test.cpp ; https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/tests/ecco_algorithm_multi_bond_test.cpp ; https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/tests/ecco_algorithm_test.cpp .

Python 코드의 1e-2는 힘[N]×속도[m/s]라면 W 단위의 끝부분 전력 차 기준이다. J의 구간 잔차, 전체 상대 보존율, 임의 제조업의 인수 허용치로 전환해서는 안 된다. 샘플의 실제 수, 반환된 배열 정렬, 조기 종료, 참조 시각 및 시간 단위는 자체 실행에서 확인한다.

## 6. 상용 벤더의 다른 선택: 보상, 반복, 재분할

### 6.1 MathWorks: 통신 지연을 내부 솔버 개선만으로 고칠 수 없다

공식 Numerical Compensation 예제의 내부 고정 스텝은 0.02 s, 통신은 0.2 s, 단일 모델 비교군의 global solver 간격은 0.02 s다. 비율 $h/\delta=10$이다(공개 수치로 계산). 문서 예제에서 입력이 0.4 s에 변할 때 CS 응답 지연이 나타나며 과거 샘플의 선형 외삽을 이용한 입력 보상은 단일 모델 응답에 더 가깝게 한다. 공개 문서가 예시한 입력 0.165(t=0.4 s) 및 이상 미래 0.316(t=0.6 s)의 산술 평균은 0.2405 ≈ 0.241이다. 이 값의 물리 단위는 문서 예제에서 not found. [벤더 데모] https://www.mathworks.com/help/simulink/slref/using-numerical-compensation-for-co-simulation-integration.html .

[제안 및 보상 개념의 식] 등간격 $h$에 대해 $\hat y_{n+1}=2y_n-y_{n-1}$로 외삽하고 평균 입력 $\hat u_n=(y_n+\hat y_{n+1})/2$를 만들 수 있다. $y,u$의 물리 단위는 동일해야 한다. 이는 위 예제의 선형 외삽·중점 개념을 단순화한 표현이지 모든 Simulink 내부 기능의 정확한 공식은 아니다. 급변·포화·불연속, 강한 직접 전달에서는 외삽의 타당성을 별도 확인해야 한다. 그 경우 보상값을 기록하고 에너지 장부는 실제 전달값으로 산출한다.

MathWorks FMU export는 내보낸 FMU를 원래 모델과 다시 비교할 수 있는 harness도 안내한다. 이를 우리 모델의 분할/비분할 회귀시험에 적용한다. https://www.mathworks.com/help/fmuexport/ug/export-simulink-models-to-functional-mock-up-units.html .

### 6.2 Ansys: 결합 시간척도와 수렴 반복을 먼저 관리

[벤더] 2025 R2 Theory Guide는 결합 관련 시간척도에 맞춘 스텝 설정을 권한다. 참여 솔버의 시간척도가 결합 시간척도보다 약 1–100배 짧으면 작은 시간척도를 해결하도록 간격을 줄이고, 100배보다 훨씬 짧은 경우에는 해당 참여자를 steady analysis로 계산하는 예(전자기/열)를 제시한다. 이는 물리 현상이 준정상 근사를 허용하는 경우의 지침이지 무조건 빠른 물리를 정지시키라는 규칙이 아니다. 결합 수렴에 대략 5–10회 이상 걸리면 시간 간격 축소 또는 ramping/under-relaxation을 검토하며, 강한 비선형이나 조기 수렴 상황은 별도 조치한다. https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/sysc_th/sysc_bestpractices_general_transientaccuracy.html .

2026 R1 User's Guide의 data transfer 수렴 기본 목표는 $10^{-2}$ (무차원), 기본 집계는 RMS, 최대값도 보고할 수 있다. 이는 반복 전후 전달값의 정규화 변화율로, **양측 전력의 차 또는 실제 온도·압력 오차 1%와 다른 지표**다. 변화가 없을 때 RMS/MAX 보고값을 1e-14로 설정하는 구현 관례도 기술한다. https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/sysc_ug/sysc_eval_conv.html .

[제안 및 기본 반복 정의] 반복 index $\ell$의 값 $\mathbf z^\ell$와 참여자로부터 새 계산된 $\mathbf g(\mathbf z^\ell)$에 대해

$$\mathbf z^{\ell+1}=(1-\lambda)\mathbf z^\ell+\lambda\mathbf g(\mathbf z^\ell),\quad 0<\lambda\le1.$$

$\lambda$는 무차원 완화 계수, $\mathbf z$는 온도[K], 열률[W] 등 단위가 지정된 동종 값이다. 자체 반복 검사 $c_{\ell}=\|\mathbf z^{\ell+1}-\mathbf z^\ell\|/(z_{\rm scale})$ (무차원)를 사용하되 정확한 Ansys 제품의 정규화 식과 동일하다고 주장하지 않는다. 제조업에 공통적인 $\lambda$ 최적 범위는 not found. 근거: 위 Ansys 지침 및 https://precice.org/docs/configuration/basics/acceleration/ .

Ansys의 CHT 설명에서는 한 참여자의 heat flux가 다른 참여자의 온도에 의존하고 온도 변화가 다시 열유속을 바꾸는 피드백을 반복해서 풀며 가능한 경우 내재적 단일 솔버 CHT를 권한다. https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/sysc_th/sysc_th_cht.html . 이는 우리 열접촉·증발·반응열의 강한 피드백을 하나의 Modelica 서브시스템으로 재분할하거나 지원 가능한 반복 모드로 옮기는 근거다.

### 6.3 Altair와 preCICE: 강결합은 다른 실행 기능의 문제

Altair Twin Activate 2022.3의 FMU block은 통신 간격 선택, 입력 도함수 제공, 출력 외삽, Get/Set FMU state 지원 시 롤백을 이용한 대수 루프 처리 및 제공 가능한 directional derivative 활용 옵션을 노출한다. [벤더] https://2023.help.altair.com/2023/twinactivate/help/en_us/block_reference_guide/Activate/CoSimulation/FMU.html .

preCICE는 implicit 고정점 반복만으로는 안정화가 충분하지 않을 수 있음을 지적하며 constant/Aitken relaxation, IQN-ILS, IQN-IMVJ를 문서화한다. 준뉴턴을 잘 쓰려면 참여자 내부 수렴을 결합 수렴보다 약 두 자릿수 엄격하게 할 것을 권한다(그 조건에서의 상대 비교, 보편적인 에너지 오차 1/100 기준 아님). https://precice.org/docs/configuration/basics/acceleration/ . preCICE는 FMI ECCO 구현 자체가 아니므로 알고리즘의 수치와 기능을 혼동하지 않는다.

[제안] 결합을 다음으로 분류한다.

| 상황 | 우선 조치 | 모드 |
|---|---|---|
| 느리고 명시 결합이 검증된 열 전달 | 관측+검증된 상한 이내 적응 | 정상 전진 |
| 데이터 샘플링 오류가 크나 매끄러운 신호 | 통신 간격 축소, 필요 시 검증된 입력 보상 | 정상 전진 |
| 공급 변화/밸브/릴레이 이벤트 | 실제 갱신 격자와 이벤트 경계 우선 | 정상 전진, 지원 여부 검사 |
| 강한 온도–열유량 또는 힘–변위 피드백 | 결합 위치 변경, 하나의 모델로 묶기 또는 반복 | 별도 모드 |
| 대수 루프·강성·발산·불일치 | ME/내부 단일 솔버 혹은 롤백 가능한 반복 및 안정화 | 기본 전진 모드에서 무조건 해결 금지 |
| 지원 불가·허용 간격 불일치 | 품질 기각, 재분할 필요 | 결과 승인 금지 |

위 분류는 제안이며 근거는 MathWorks/Ansys/Altair/preCICE 문서 및 FMI §4이다. 제조업의 보편적 강성비, 폐루프 이득, 최대 안정 스텝은 not found. 기존 일반 조사의 quarter-car 분할별 불안정 시작 간격이나 93% 오차 개선 수치를 우리 엔진에 복제하지 않는다. ECCO 원논문 초록의 최대 93%는 선형/비선형 감쇠 quarter-car 수치 벤치마크에서 저자가 보고한 값이며 공장 현장 실측이나 모든 시스템의 안정 보증이 아니다. https://arxiv.org/abs/1602.06434 ; https://www.sintef.no/en/publications/publication/2365962/ .

## 7. 에너지 계측의 제품 선례와 우리 장부 설계

MathWorks Simscape R2026b의 Energy Accounting은 로그에서 블록별 에너지·전력 사용을 후처리한다. getEnergyInfo에는 포트의 전력, 누적 에너지, 전환·저장·외부 에너지, 계산 가정 등 관련 결과가 포함된다. 가정을 실제 측정, 0 가정, 에너지 균형으로 유도한 값 등으로 구분하는 형태가 우리 계측 데이터 모델에 유용하다. 이 기능은 **온라인 FMI ECCO 감시 제품이라는 증거가 아니며** 후처리의 선례다. https://www.mathworks.com/help/simscape/ref/getenergyinfo.html ; https://www.mathworks.com/help/simscape/ug/about-energy-accounting.html ; https://www.mathworks.com/help/simscape/energy-accounting.html .

열유체에서 전달 에너지와 가용 일인 엑서지를 혼동하지 않는 것이 특히 중요하다. 실제 마찰, 혼합, 열전달에서 발생하는 비가역성은 단순히 에너지가 사라지는 것과 같지 않다. Simscape 문서는 환경 기준의 에너지 및 엑서지 분석을 구분한다. https://www.mathworks.com/help/simscape/ug/energy-accounting-in-fluid-domains.html .

### 7.1 통신 스텝과 장부의 수식

[제안; S1 및 P8의 물리 계측 원칙에 기반] 모든 결합 $k$에 대해 $p_{A}^{in},p_{B}^{in}$ [W]를 양측 독립 관측으로 계산한다. $h_n=t_{n+1}-t_n$ [s], $R_{P,k}=p_A^{in}+p_B^{in}$ [W]. 저장 없는 경계에서

$$R_{E,k,n}=\int_{t_n}^{t_{n+1}}R_{P,k}(t)\,dt\quad[J].$$

| 관측 등급 | 구현 | 제한 |
|---|---|---|
| A (적분량 직접) | 양측 FMU에서 누적 에너지 $W_A,W_B$ [J]를 각각 출력; $R_E=\Delta W_A+\Delta W_B$ | 각 모델의 내부 적분 정확도, 누적 재설정과 복원 계약 검사 |
| B (동기 중간 샘플) | 구간 내부 시각과 양측 실제 값에서 적분; 예: 구간별 trapezoid | 교환 이벤트 및 입력 갱신 전후 분리 |
| C (말단 추정) | $h_n R_P(t_{n+1}^-)$; 또는 시작/끝 사다리꼴, 매끄러운 ZOH 근사 | 구간 안의 peak와 부호 반전을 숨길 수 있음 |
| U (관측 불가) | null 및 이유 코드 | 보존 통과로 간주 금지 |

위 관측 등급은 제품 제안이다. 출처: https://fmi-standard.org/docs/3.0.2/ ; https://arxiv.org/abs/1602.06434 ; https://www.mathworks.com/help/simscape/ref/getenergyinfo.html . 같은 구간에 대해 적분법 두 가지의 수치가 다르면 임의로 더 작은 값을 선택하지 않는다.

원 논문 ECCO와 유사한 **독립 장부 정규화 제안**:

$$E_{{\rm pass},k,n}=\frac12\int_{t_n}^{t_{n+1}}(|p_A^{in}|+|p_B^{in}|)dt\quad[J],$$
$$z_{k,n}=\frac{R_{E,k,n}}{a_k+r_k E_{{\rm pass},k,n}},\quad \epsilon_{\rm RMS}=\sqrt{\frac1N\sum_{k=1}^N z_{k,n}^2},\quad \epsilon_{\max}=\max_k |z_{k,n}|.$$

$a_k>0$ [J]는 사전 절대 오차 예산, $r_k\ge0$ [무차원]는 전달 규모 대비 상대 예산이다. 단방향 전달·손실 없는 이상 경계에서는 $E_{\rm pass}$가 전달량과 일치한다. 역류가 있는 경우도 절댓값 적분으로 분모를 보존한다. 표본 C의 전달량도 같은 적분 제한을 표시한다. 일반 논문의 정확한 정규화식이나 OSP 분모와는 별개 설계라는 점을 밝힌다. 단순 RMS가 큰 시스템에서 한 결합의 위반을 숨길 수 있으므로 최대값을 병기한다.

각 연결의 양의 순생성 부분 및 누적 비상쇄량:

$$C_k^+=\sum_n\max(R_{E,k,n},0),\quad C_k^-=\sum_n\max(-R_{E,k,n},0),\quad A_k=C_k^++C_k^-.$$
$$\eta_k=\frac{A_k}{E_{{\rm floor},k}+\sum_n E_{{\rm pass},k,n}}\quad[-].$$

$E_{\rm floor,k}>0$ [J]는 승인된 바닥 척도. $C^+$는 구간별 순생성량 양의 부분이며 구간 중 발생한 모든 양의 잔차를 적분한 값과 같지 않다. 잔차가 부호를 바꾸는 구간이 중요한 경우 $\int\max(R_P,0)dt$도 충분한 내부 자료로 계산한다. 비교의 기본은 signed 값, 비상쇄 절대량, 개별 worst bond, 상태 오차의 네 종류다.

하위 모델의 전체 장부는

$$B_i=\Delta U_i-\int\left(\sum_k p_{i,k}^{in}+P_{{\rm external},i}\right)dt\quad[J].$$

$U_i$는 선언한 경계 내부의 총 저장 에너지[J], $P_{\rm external}$은 포함하지 않은 외부 열·일·물질 에너지율[W]이다. 열·기계 부분 에너지만 따로 감시하면 변환항을 포함해야 한다. 내부 열·운동·화학 전환이 전체 에너지 합에서 상쇄되도록 중복을 막는다. 경계 시간 잔차와 모델 자체의 장부 잔차를 함께 기록하면 원인 분리가 가능하다. 식은 보존 정의에 따른 자체 장부이다. 근거: https://www.mathworks.com/help/simscape/ref/getenergyinfo.html ; https://www.mathworks.com/help/simscape/ug/energy-accounting-in-fluid-domains.html ; https://arxiv.org/abs/1602.06434 .

### 7.2 실무 로그를 어떻게 남기는가

OSP는 simulator마다 결과 로그를 만들고, LogConfig.xml에서 신호 선택 및 decimationFactor를 설정한다. 1은 모든 스텝, 10은 매 10번째 결과를 저장하는 예다. https://open-simulation-platform.github.io/libcosim/logging .

[제안] 에너지 감시는 매 통신점에서 집계하되 UI의 그래프는 decimation할 수 있다. 감시 원장 자체를 10번째 샘플만으로 계산하지 않는다. 일정량의 상세 로그를 순환 버퍼에 저장하고 위반·이벤트 주변의 상세 샘플을 보존한다. 어떤 원자료가 폐기되었는지 기록한다.

| 레코드 | 필수 데이터 |
|---|---|
| runManifest | runId, FMU hash, importer/solver/version, geometry/model hash, SSP 연결, 허용오차 계약 ID |
| stepRecord | start, requested_h, actual_end, returnStatus, eventFlags, actual_input_reference |
| bondRecord | bondId, 양측 원본값/부호 변환값, W, J, integrationMethod, estimated/observed, mappingVersion |
| errorRecord | signed/abs J, cumulative, normalized RMS/MAX, state violation, selected h 및 clipping 이유 |
| sourceRecord | external heat/work/mass, physical storage, assumptionKind, 출처 |
| checkpoint | FMU 상태 및 adapter 상태, 이전 오차, 통신 시간/이력, 적분 누적값, event cursor, 품질 원장 |

**복원 계약**: 상태 저장 가능 FMU라고 해도 결합기까지 저장되었다는 뜻은 아니다. 우리의 importer가 adaptive PI history와 경계 계측 누적값까지 저장·복원하지 않으면 이후 스텝 이력 및 장부가 달라질 수 있다. 따라서 OSP ECCO v0.11.0은 그대로 연결하기보다 참고 구현 또는 별도 수정/검증 후보로 두는 것이 타당하다. https://fmi-standard.org/docs/3.0.2/ §2.2.7.4 ; https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/src/cosim/algorithm/ecco_algorithm.cpp#L235-L243 .

## 8. 산업 공개 사례가 보여 주는 적용 범위

### 8.1 OSP Joint Industry Project

| 산업 사례 | 공개된 실무 내용 | 우리에게 주는 변경 | 정량 ECCO 효과 |
|---|---|---|---|
| 하이브리드 여객선 추진계 (SINTEF Ocean 주도) | 전기·기계·배터리 계통을 결합하고 설계 후보를 검토 | 전력·열·저장 장부의 도메인별 소유자를 분리하고 설정값 검색과 결합 | not found |
| 연안 서비스선 가상 시운전 (Kongsberg Maritime CM 주도) | 여러 공급자 FMU와 폐루프 제어기, 다른 sampling rates, SW-in-the-loop, 실시간 실행 요구; 많은 PMS 신호 때문에 전력 시뮬레이션의 상당 부분을 PMS 내부에 배치 | 모든 모형을 무조건 FMU 경계로 잘게 나누지 않고 실제 신호량과 시간 요구를 고려 | not found |
| R/Y Gunnerus 크레인 운용 (DNV GL 주도) | 바람/파랑/해류 환경과 크레인–선박 강결합을 이용한 운용 시나리오 | 기계·유압 경계의 강결합을 전용 검증 사례로 분리 | not found |

출처: OSP JIP use cases https://opensimulationplatform.com/use-cases (2020년 데모 영상과 사례 소개). 이 사례의 발표 시점과 ECCO v0.11.0 릴리스(2025-03-31)를 혼동하지 않는다. 해당 산업 사례에서 실제 ECCO 사용, 표준 잔차, 생산 시스템의 독립 정확도 개선량은 공개 자료로 확인되지 않았다.

### 8.2 공식 공개 데모: 열과 기계 양쪽에서 재사용

OSP Quarter-Truck 데모 문서(2020 저작권 표시)는 chassis/wheel/ground 3 FMU의 연결과 다음 파라미터를 제공한다. 휠 40 kg, 차체 400 kg, 타이어 스프링 150000 N/m, 현가 스프링 15000 N/m, 타이어 감쇠 0 N·s/m, 현가 감쇠 1000 N·s/m. 평형에서 시작하여 1 s에 지면 0.1 m 변화. 문서의 참고는 Arnold, Clauss, Schierz (2014), Progress in Differential-Algebraic Equations, pp.107–125 이다. https://open-simulation-platform.github.io/cosim-demo-app/Quarter-Truck . 해당 **3 FMU 데모와 2 FMU ECCO 테스트는 서로 다른 분할**이다. 차체·휠·지면 각각의 포트 이름/방향이 일치하는지를 먼저 검증한다.

OSP House 데모는 두 방, 내부 벽, 외벽 2개, 온도 제어기, clock을 각각 FMU로 구성하고 벽에서 방 온도를 받아 열 전달 신호를 반환한다. 실제 온도 및 히터 응답 그래프가 제공되지만 내부 열용량/전도계수의 전체 수치와 ECCO 보존 오류 표는 문서에서 not found. 외부 온도와 히터 입력을 제거한 변형을 별도 단열 시험으로 만들고, 원 데모의 입력·출력 단위 및 열원 소유권을 확인한다. https://open-simulation-platform.github.io/cosim-demo-app/House .

두 사례 모두 공개 reference case로 활용할 수 있으나 실제 공장 장비 검증 결과로 분류하지 않는다.

## 9. 검증 계약: V&V와 제품 시험을 분리한다

### 9.1 표준의 접근법을 가져오되 물리적 허용값을 만들지 않는다

ASME V&V 20-2009 (R2021)의 공개 범위는 지정한 변수와 검증 지점에서 해와 데이터의 비교 정확도를 정량화하고 양쪽의 불확실성을 고려하는 데 있다. 다른 지점으로 일반화하는 것은 개별 공학 판단에 속한다. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer . 따라서 우리 건조 제품의 한 온도에서 맞는 결과가 전 운전 범위, 반응열 또는 임의 배관까지 맞는다는 주장을 허용하지 않는다.

ASHRAE Standard 140-2023은 건물/HVAC 열 성능 시뮬레이션의 시험 방법을 다룬다. 2025 ASHRAE Handbook Fundamentals Ch.19 §10.1 및 Tables 10–11은 해석해/검증된 수치해 비교, 다른 프로그램 간 비교, 실측 비교의 역할을 구별한다. [표준/핸드북] https://www.ashrae.org/technical-resources/bookstore/ashrae-building-energy-simulation-and-performance-modeling-resources ; https://handbook.ashrae.org/Handbooks/F25/IP/F25_Ch19/F25_Ch19_ip.aspx . 이를 제품 시험 구조에 적용하되 건물의 시험 범위나 허용치를 반도체·공장 열처리에 그대로 전용하지 않는다.

FMI 공식 validation 페이지는 정적 검사(FMU Check), 단일 FMU 실행 및 XML schema 검사(FMPy/fmusim), 형식 모델 검사(VDMCheck), importer용 Reference-FMUs를 복수로 사용하도록 안내한다. https://fmi-standard.org/validation/ . 이들 검사를 통과하는 것은 에너지 보존 증거의 전제이지 대체가 아니다.

### 9.2 인수 전 실행할 수치 검증 — 열, 기계 및 고장 주입

아래는 신규 자체 QA 시험 설계이며 실행 결과가 아니다. 기존 일반 조사 T1/M1의 파라미터를 재사용하여 비교 가능성을 보존하되, 이번 보고서는 **어떻게 고장 주입하고 무엇을 기각할지**에 초점을 둔다.

**열 H1: 단열 열용량 2개 + 열전도체.** $C_A=100,C_B=200$ J/K, $G=10$ W/K, $T_{A0}=360,T_{B0}=300$ K (자체 지정 값). 모델 경계에 외부 열은 없다.

$$C_A\dot T_A=-G(T_A-T_B),\quad C_B\dot T_B=G(T_A-T_B).$$
$$T_*=320~K,\quad \tau=\frac{C_A C_B}{G(C_A+C_B)}=\frac{20}{3}~s,\quad D(t)=60e^{-t/\tau}~K,$$
$$T_A=T_*+\frac{C_B}{C_A+C_B}D,\quad T_B=T_*-\frac{C_A}{C_A+C_B}D.$$

열용량/전도체 모델 근거: https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Thermal.HeatTransfer.Components.HeatCapacitor.html ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Thermal.HeatTransfer.Components.ThermalConductor.html . 위 해는 ODE에서 유도한 자체 시험 참조이다.

분할 A는 열용량 A와 전도체+열용량 B를 독립 FMU로 분리한다. 실제 각각의 열 전달량 차를 확인한다. 분할 B는 importer가 한 열률을 양쪽에 반대 부호로 제공한다. 분할 B의 장부는 0이 될 수 있지만 온도차의 증폭계수 $1-h/\tau$ 때문에 $h>\tau$에서 부호 역전, $h>2\tau$에서 발산한다(이 설정에서 $\tau=6.666\ldots$ s). 이 false-negative를 반드시 기각할 수 있어야 한다. 고정 스텝 1, 0.5, 0.25, 0.125, 0.0625 s, 동일 종료 40 s를 비교하고 별도 과대 스텝 사례를 수행한다. 모든 값은 우리 검증용 선택값이다.

**기계 M1: 무감쇠 스프링–질량.** $m=1$ kg, $k=100$ N/m, $x_0=0.1$ m, $v_0=0$ m/s, 종료 5 s, 20/10/5/2.5/1.25 ms 스텝(자체 시험값).

$$m\dot v=-kx,\quad \dot x=v,\quad H_M=\tfrac12 mv^2+\tfrac12 kx^2.$$

$\omega_0=\sqrt{k/m}=10$ rad/s, $H_M(0)=0.5$ J. 두 FMU가 ZOH 입력을 정확히 적분해도 명시적 분할에서는

$$H_{n+1}-H_n=\frac{h_n^2}{2}(kv_n^2+k^2 x_n^2/m)>0$$

(영 상태 제외). 따라서 양의 생성 검출과 상태 오차 감소를 함께 요구한다. 참조 운동은 $x=x_0\cos(\omega_0t)$, $v=-x_0\omega_0\sin(\omega_0t)$. 감쇠 $c$ [N s/m]를 넣는 확장에서는 $H_M(t)-H_M(0)+\int_0^t cv^2\,dt=0$을 확인한다. 식은 직접 유도한 시험 참조. 기계 결합 공개 데모 근거: https://open-simulation-platform.github.io/cosim-demo-app/Quarter-Truck ; https://arxiv.org/abs/1602.06434 .

| 시험 ID | 대상 및 조작 (제안) | 합격해야 하는 판정 |
|---|---|---|
| V0 | FMI schema, capability, 단일 FMU/Reference-FMU | 지원 기능/실제 시간 정합, 결합 검증과 구별 |
| H1-A | 위 단열 분할 A, 실제 양측 누적 열 | 보존 장부·온도 참조 수렴 |
| H1-B | 공유 열유량, 과대 통신 간격 | 잔차 0이어도 상태 역전/발산으로 기각 |
| M1 | 무감쇠, 힘–속도 포트 | 생성 부호·크기 및 변위·속도 참조 |
| M2 | 감쇠 및 강성 증가 | 소산과 수치 누출 구분, 강결합 실패 시 기각 |
| V-map | CAD 동일 면 1개를 2/4/8개로 나눠 배분 | W 합·힘·일 보존 및 공간 오차 구별 |
| V-sign | 부호 반전, N/mm 및 N/m 혼용, mm/s와 m/s 혼용 등 의도적 오배선 | 차원/스케일·방향 오류 탐지 |
| V-clock | 이벤트, 조기 반환, 고정 샘플링, 실제 시각 불일치 | 허용 격자 위반 또는 시각 불일치 기각 |
| V-mask | 한 결합에 큰 오차, 다른 결합에 작은 오차/반대 부호 오류 | RMS 및 부호 상쇄로 통과하지 않음 |
| V-first | 첫 스텝에만 양의 오차를 주입 | 독립 장부가 처음부터 감시 |
| V-repeat | 동일 실행을 fixed/adaptive로 각각 비교, 중간 checkpoint 복원 | 실시간·정확도·재현성 각각 평가; 지원하지 않는 조합은 미검증 |
| V-OSP | 공개 Python/C++ quarter_truck fixture와 3 FMU 데모를 별도 실행 | 테스트의 기존 assertion 외에 전체 구간 상태 참조 및 잔차 추가 |

V-sign의 N/mm와 N/m는 스프링 강성, mm/s와 m/s는 속도의 변환 오류 주입 예다. 적절히 변환된 단위 자체를 금지하는 것이 아니다. 모든 시험은 source/API 근거에 기반한 추가 제품 검사이며 수행된 결과는 not found. 출처: https://fmi-standard.org/validation/ ; https://fmi-standard.org/docs/3.0.2/ ; https://github.com/open-simulation-platform/libcosimpy/blob/master/tests/test_ecco_algorithm.py ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/sysc_ug/datatransfers_mappingtype.html ; https://arxiv.org/abs/1602.06434 .

### 9.3 스텝 세분화에서 관측 오차를 분리

[제안] $h,h/2,h/4,h/8$ 이상의 비교를 동일한 초기값·물성·외부 경계·이벤트 시각에서 한다. 통신 간격만 변경하는 실험군과 내부 적분 허용치/간격만 변경하는 실험군, 메시만 변경하는 실험군을 별도 둔다. 재현성용 고정 스텝과 배포용 adaptive 모드를 따로 비교한다. 해석 참조 $x^{ref}_j$와 상태별 척도 $s_j$의 단위는 일치시킨다.

$$e_{\infty,j}(h)=\max_t|x_{h,j}(t)-x_j^{ref}(t)|,\qquad e_{2,j}(h)=\left(\frac1T\int_0^T (x_{h,j}-x_j^{ref})^2 dt\right)^{1/2}.$$

단위는 각각 상태 단위(K, m, kg 등). 비교는 동일 시각의 상태를 이용하고 사건 전후를 구별한다. 참조 없는 경우 $D_j(h)=\|x_{h,j}-x_{h/2,j}\|$, 관측 수렴 차수 $p=\log_2(e(h)/e(h/2))$ 또는 $p=\log_2(D(h)/D(h/2))$로 계산한다. 양의 오차가 분해능 이상이며 수렴 영역에 있는 경우에 한한다. 잔차 0이 불변 조건인 공유 열률 시험은 감소율 대신 정확한 불변과 상태 수렴을 요구한다. 식은 수치 비교의 자체 정의 및 도출. 참조하는 산업적 검증 방법: https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.mathworks.com/help/fmuexport/ug/export-simulink-models-to-functional-mock-up-units.html ; https://handbook.ashrae.org/Handbooks/F25/IP/F25_Ch19/F25_Ch19_ip.aspx .

| 판정 게이트 | 기각 또는 보류 조건 |
|---|---|
| G0 계측 및 API | 미등록 물리 경계, 부호·단위 미검증, 시간 불일치, NaN, 실제 반환 실패 |
| G1 결합 보존 | 사전 등록된 결합별 J, $\eta_k$, 누적 생성 예산 초과 |
| G2 상태 참조 | 온도·압력·변위·잔류 수분의 사전 기준 초과, 잔차가 작아도 기각 |
| G3 수렴 | 유효한 마지막 세분화 구간에서 잔차 또는 상태 오차가 감소하지 않거나 목표 불충족; 원인 미설명 plateau/발산 |
| G4 안정성 | 과도한 인공 생성, 발산, 최소 허용 간격에서 지속적인 초과 |
| G5 재현성 | 저장·복원 후 이력/에너지 누적 일치 실패; 해당 기능 요구를 충족하지 않으면 승인 금지 |
| G6 실험 적합성 | 독립 실측 부재, 검증 범위 외, 예측-측정 불확실성이 허용차를 가로지름 |
| G7 검색 결과 | 온도·수분 등 제약 경계와 수치 불확실성 구간이 겹쳐 확실한 만족을 입증하지 못함 |

실행 도중 위반을 발견하면 runQuality=failed/uncertain으로 기록하고 다음 간격을 조정할 수 있다. 운영 안전과 수치 발산 방지가 필요하면 실행 자체를 종료한다. 롤백 없는 운영에서 위반 구간을 마치 사라진 것처럼 장부에서 삭제하지 않는다. 세분화 실험은 연구/출시 검증 환경에서 새 실행으로 실시하는 것이며 정상 운전의 uninterrupted 적분에 롤백을 요구하는 것은 아니다.

## 10. 실제 공장 허용오차는 어떻게 결정할까

공정 허용차를 사전 요구와 결부시키는 것이 실무의 핵심이다. 다음은 승인된 수치를 넣을 자리이며 예산을 임의로 채우지 않는다.

| 물리 요구 | 단위·예산 연결 방식 (제안) | 제조업 범용 공인값 |
|---|---|---|
| 집중 열용량 모델의 온도 허용오차 $\Delta T_{\rm allow}$ [K] | $E_{\rm allow}=C\Delta T_{\rm allow}$ [J], 상수 C [J/K] 조건 | not found |
| 변수 열용량 | $E_{\rm allow}=\left|\int_{T}^{T+\Delta T_{\rm allow}}C(T')dT'\right|$ [J] | 물성 및 운전 온도별 not found |
| 기계 에너지 허용 상대오차 $r_H$ [-] | $E_{\rm allow}=r_H H_{\rm scale}$ [J] | not found |
| 건조 제품 수분 허용차 $\Delta m_w$ [kg] | 일정 잠열 $L_v$ [J/kg] 가정에서 $L_v|\Delta m_w|$ [J], 전체 열 예산이 아니라 해당 증발항 규모 | not found |
| 반응열 | 반응 진행량 오차 $\Delta \xi$ [mol]와 $\Delta H_r$ [J/mol]에서 $|\Delta H_r\Delta \xi|$ [J] (물성 일정 조건) | 물질·반응·운전별 not found |
| 실제 측정 기반 기준 | 변수별 허용 차이 및 측정 불확실성, 검증점 사전 동결 | not found |

근거: 열/물질 계측 원칙 https://www.mathworks.com/help/simscape/ug/energy-accounting-in-fluid-domains.html ; 특정 변수 및 지점에서 데이터와 비교하는 ASME 범위 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer . 수식은 정의에서 나온 예산 환산이며 표준에서 강제한 공식이 아니다. 에너지 예산이 온도·농도·변형 국소 최대오차를 보증하지 않으므로 상태별 허용치도 요구한다.

[제안] 독립 실험 결과 $d_j$와 시뮬레이션 $s_j^{sim}$의 차 $e_j=s_j^{sim}-d_j$를 동일 단위로 기록한다. 서로 독립인 표준불확실성이라는 전제가 실제로 성립할 때만 $u_j^2=u_{\rm meas,j}^2+u_{\rm num,j}^2+u_{\rm input,j}^2$로 결합한다. 상관이 있으면 공분산 항을 포함해야 한다. 단순 보수적 인수 예는 $|e_j|+U_j\le L_j$이며 $U_j$는 사전에 선언된 확대불확실성, $L_j$는 용도별 허용차이다. 반대로 $|e_j|-U_j>L_j$이면 명확한 불일치, 그 외는 불확실 판정으로 둘 수 있다. 이것은 ASME 규격의 인수 공식 인용이 아닌 제품 판정 제안이다. 허용차 $L_j$와 커버리지 규약은 관련 공정 소유자가 정해야 한다. 사용자의 두 공개 데이터셋(온도 제어 kit, gypsum sorption)은 기존 프로젝트 정보이며, 독립 정확도가 인정되었다고 보지 않는다. 실제 실측 피드백은 별도 검증 항목이다.

## 11. 구현 우선순위와 조사 한계

### 11.1 적용 우선순위 (제안)

1. **감시 전용 모드**: importer의 모든 고정 스텝에서 경계 port manifest, 실제 입력, 양쪽 말단 값, 실제 시간, 잔차를 기록한다. 기존 물리 출력은 변경하지 않는다.
2. **두 층 검증**: 먼저 FMPy/fmusim/Reference-FMUs의 API 검사, 다음 H1/M1 수치 검증. 잘못된 부호와 잔차 0의 상태 불안정 반례를 CI에 추가한다.
3. **공개 구현 비교**: libcosim v0.11.0의 동작을 참고 실행한다. 논문 정규화, OSP 정규화, 우리 독립 장부를 명확히 이름 붙여 별도 비교한다. Python 및 C++ XML causality 불일치를 확인한다.
4. **배포 적응 모드**: FMU 기능·시간격자·검증된 범위 내에서만 다음 통신 간격을 조절. 보정·반복·강결합은 별도 모드로 제공한다.
5. **실측 및 신뢰성 승격**: CAD/모델/파라미터/실행/계측의 이력을 SSP 및 내부 manifest에 연계하고 실제 공정의 사전 허용차와 비교한 뒤에만 인정 범위를 확대한다.

근거: https://fmi-standard.org/validation/ ; https://ssp-standard.org/docs/2.0.1/ ; https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/src/cosim/algorithm/ecco_algorithm.cpp ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

### 11.2 not found와 이 작업에서 수행하지 않은 것

| 요구/근거 | 확인 결과 |
|---|---|
| FMI 표준에 에너지 감시 의무, ECCO 제어 계수 또는 J 합격 기준 | not found; 결합 알고리즘은 FMI 규격 밖 |
| 공장/반도체 제조업의 ECCO 양산 적용률, 벤더별 채택률, 장비 별 실제 절대/상대 허용차 | not found |
| 임의 3D 배관·가까운 엘보·가변 물성·반응열·시간변화 공급의 ECCO 안정 상한 | not found |
| SINTEF 시드 ICBGM proceedings의 전문·새 실측 수치 | not found |
| OSP 웹 문서의 역전된 최소/최대 수치에 대한 공식 정정 | not found |
| C++/Python fixture causality 표기 차이의 공식 이유 및 실제 실행 영향 | not found; 추가 실행 확인 필요 |
| OSP v0.11.0 ECCO 알고리즘 상태 복원 | 소스에서 지원하지 않음을 확인; 다른 버전의 상태는 이번 조사 범위 아님 |
| Simscape Energy Accounting의 uninterrupted FMI importer 실시간 ECCO 기능 | not found; 해당 기능은 로그 후처리 |
| ASME·ISO·prostep·ASHRAE 유료 또는 전체 조항 수준의 허용치 | 전문 미열람; 공개 범위만 확인 |
| 독립 실험 기준 대비 우리 엔진의 향상률, 성숙도 증가, 벽시계 속도 | not found; 소스/문서 조사만 수행. FMU 컴파일 및 실험 미수행 |

원전 중 일부 벤더 상세 URL은 웹 열람 시 캐시 오류가 발생해 검색 결과의 원문 발췌만 사용했다. 수치 구현은 읽은 실제 v0.11.0 태그 소스에 한정했다. 업계 전반의 관행 비율에 대한 조사 통계가 없는 만큼 개별 제품 지침을 모든 산업의 보편 규범으로 확대하지 않았다. 본 보고서의 자체 식, 예제 파라미터, 시험 게이트, 분류는 제안이며 검증된 외부 수치가 아니다.

## 12. 이 시각에서 우리 사례에 달라지는 점 → 근거

| 권고 | 뒷받침하는 1차/공식 URL |
|---|---|
| FMI API 적합성·SSP 조립·물리 보존을 세 계약으로 나누고 포트 의미를 명시 | https://fmi-standard.org/docs/3.0.2/ ; https://ssp-standard.org/docs/2.0.1/ ; https://opensimulationplatform.com/specification/ |
| CAD 면 매핑에서는 열률/힘의 합과 온도/변위의 분포를 구별하고 시간 결합 오차와 따로 기록 | https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/sysc_ug/datatransfers_mappingtype.html ; https://precice.org/doxygen/main/classprecice_1_1mapping_1_1Mapping.html |
| OSP 코드를 원 논문과 동일시하지 말고 signed 보존 장부를 별도로 구현; 첫 스텝도 감시 | https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/src/cosim/algorithm/ecco_algorithm.cpp ; https://arxiv.org/abs/1602.06434 |
| OSP ECCO 저장 미지원, 문서 min/max 역전 및 fixture 방향 차이를 도입 전 검사 | https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/src/cosim/algorithm/ecco_algorithm.cpp ; https://open-simulation-platform.github.io/libcosim/configuration ; https://github.com/open-simulation-platform/libcosim/blob/v0.11.0/tests/data/fmi2/quarter_truck/OspSystemStructure.xml ; https://github.com/open-simulation-platform/libcosimpy/blob/master/tests/data/fmi2/quarter_truck/OspSystemStructure.xml |
| 실제 FMU 내부 스텝과 통신 격자, 제어 샘플링 조건의 교집합에서 적응 | https://www.mathworks.com/help/fmuexport/ug/export-simulink-models-to-functional-mock-up-units.html ; https://fmi-standard.org/docs/3.0.2/ |
| 강결합은 반복·완화 또는 단일 솔버로 재분할하는 별도 실행 모드 | https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/sysc_th/sysc_bestpractices_general_transientaccuracy.html ; https://precice.org/docs/configuration/basics/acceleration/ ; https://2023.help.altair.com/2023/twinactivate/help/en_us/block_reference_guide/Activate/CoSimulation/FMU.html |
| 에너지 장부를 실제 관측·가정·유도 값으로 구별하며 매 통신점에 누적 | https://www.mathworks.com/help/simscape/ref/getenergyinfo.html ; https://www.mathworks.com/help/simscape/ug/about-energy-accounting.html ; https://open-simulation-platform.github.io/libcosim/logging |
| 열/기계 데모를 재사용하되 전체 시간의 생성량과 상태 참조를 추가하고, 잔차 0인 실패도 기각 | https://open-simulation-platform.github.io/cosim-demo-app/House ; https://open-simulation-platform.github.io/cosim-demo-app/Quarter-Truck ; https://github.com/open-simulation-platform/libcosimpy/blob/master/tests/test_ecco_algorithm.py |
| API 검증, 해석 검증, 비교 검증, 실측 검증을 분리하고 용도별 허용치와 디지털 이력으로 승인 | https://fmi-standard.org/validation/ ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.ashrae.org/technical-resources/bookstore/ashrae-building-energy-simulation-and-performance-modeling-resources ; https://www.iso.org/standard/87426.html |
