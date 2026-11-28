---
id: P03-webgpt-critic
question_id: P03
domain: common-engine
source: webgpt-critic
title: CAD 형상에서 물리 모델 고르기 · 복합물리 자동 구성 — 지금 어디까지 가능한가
origin: 공통 엔진 평가표 — CAD·위상 의미 6 · 모델 선택 6 · 자동 복합물리 구성 6
---
# P03 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# CAD에서 시스템 물리모델까지 자동화: 무엇이 실패하며, 어디에서 자동화를 멈춰야 하는가

2026-11-29 · P03 반대 증거 보고서

## 0. 요약 및 조사 범위

이 보고서는 범용 CAD-to-physics 자동화를 지지하는 기술 소개가 아니라, 그 기술이 실패하는 조건을 조사한다. 기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P03/webgpt.md (읽은 blob SHA 59ad5ba5842c789dc54fc3f207490496ce514d72)를 먼저 검토했다. 그 보고서의 표준, BRepNet, OntoCAPE, Modelica, ECCO, 기존 성공 사례는 가능한 한 반복하지 않고 반례와 부정적 결과를 중심으로 재검토했다. 표준은 그 보장 범위의 경계를 확인하는 경우에만 다시 인용한다. Deep Research를 사용하지 않았다.

**핵심 판단: 임의 CAD에 대해 자동으로 올바른 물리를 선택한다는 목표는 형상 인식 성능을 높이는 것만으로 달성할 수 없다.** 동일 형상에서 가능한 복수의 운전 목적, 보이지 않는 물성·경계 조건, 형상 변경 후 참조 손실, 저차 모델의 적용영역 이탈, 연성 수치 불안정, 검증 데이터의 부족이 각각 독립적인 실패 요인이다. 자동화 대상의 범위를 확대하기보다, 잘못된 결과를 정상으로 승인하지 않는 능력을 우선 확장해야 한다.

이하에서 **실증 반례**는 문헌에서 직접 보고한 측정 또는 실패, **명세상 한계**는 표준/공식 구현 문서에 적힌 제한, **유도 반례**는 명시한 가정에서 수학적으로 도출되는 반례, **권고**는 우리 시스템에 대한 설계 제안, **not found**는 이번 검색에서 해당 근거를 확인하지 못한 항목을 의미한다. not found는 그 기술이 존재하지 않는다는 증명이 아니다.

현재 상태는 제공된 프로젝트 자료에 따른 내부 수치다. 전체 자기평가 65/100, 불확실성·측정 피드백 4/10, 합격 판정된 독립 실험 정확도 없음. 현재의 진공, 열전달, 건조, 배관 순환, 표면 반응 기능은 실행 및 제한된 비교가 확인된 상태이지, 임의 산업 설비에 대해 실험적으로 승인된 상태는 아니다. 내부 자료의 TCLab 1,202점 및 석고 흡습표 37점, 최초 흡습 종점 RMSE 0.832 g, 고정 총 유량 10 g/s를 아래에서 참고하되 문헌 수치로 취급하지 않는다.

| 반대 증거 | 직접 관찰된 문제 | 우리에게 의미하는 것 |
|---|---|---|
| FreeCAD의 topological naming 사례 | 형상 재생성 시 같은 Face13이 전혀 다른 면을 가리킴 | CAD ID의 존재만으로 물리 역할 보존을 인정할 수 없음. https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Topological_naming_problem.md |
| AP242 persistent identification 교환 시험 | 2024년 특정 시험 라운드에서 전체 성공률 67% | 표준 지원과 실제 exporter/importer 간 의미 보존은 별개. https://www.prostep.org/fileadmin/events/stepap242/A08_MBx-IF_Update_prostepivip_AFNeT_STEPDay2024.pdf |
| NASA 열 접촉 자료 | 접촉 열전달계수의 넓은 범위 | CAD의 접촉면적을 정확히 알아도 열 접촉저항은 미확정. https://ntrs.nasa.gov/api/citations/20220006584/downloads/NASAPassiveThermalGuidebookv5%201Public.pdf |
| 가까운 두 엘보 실험 | 배치·각도에 따라 간격 증가의 손실 효과가 서로 반대 | 독립 fitting K 합산은 일반적인 규칙이 될 수 없음. https://doi.org/10.3390/en10060788 |
| CFD 자동화 비교 | 실행률 82.1%, 전체 물리 충실도 68.12% | 실행 성공을 모델 선택 정확도로 보고하면 과대평가. https://doi.org/10.1002/aidi.202500174 |
| Modelica 공식 예제 | 닫힌 루프 압력 초기화, 직접 연결한 동적 체적의 고지수 문제 | 포트의 형식 일치가 해석 가능성을 보장하지 않음. https://build.openmodelica.org/Documentation/Modelica.Fluid.Examples.HeatingSystem.html |
| FMI 상태 저장 기능 | 지원 여부가 FMU별 capability flag에 의존 | 전역 save/restore를 모든 FMU에 자동 보장할 수 없음. https://fmi-standard.org/docs/3.0.2/ |

## 1. CAD simulation intent: 형상 정답과 물리 정답이 일치하지 않는 경우

### 1.1 원천적인 비식별성 — 형상을 완벽하게 읽어도 의도를 결정할 수 없다

유도 반례: 입력 B-rep을 G, 공정 목적·물성·운전 모드·경계 조건을 I, 올바른 모델을 M(G,I)라고 하자. 동일한 G에 대해 I₁, I₂가 가능하고 M(G,I₁) ≠ M(G,I₂)라면, G만 입력으로 받는 선택기 f(G)는 두 사례 모두에서 정답일 수 없다. 이는 학습 모델의 크기와 무관한 정보 부족이다.

예를 들어 동일한 두 포트의 용기를 다음처럼 사용할 수 있다.

| 형상 불변 | 의도 A | 의도 B | 잘못된 자동 선택의 결과 |
|---|---|---|---|
| 두 포트가 있는 용기 | 진공 배기 | 가압·퍼지 | 압력 경계, 펌프 및 유동 영역이 뒤바뀜 |
| 같은 평면 접촉부 | 접합·전도 | 절연 간극 | 잘못된 열전달 경로 |
| 같은 채널 | 막다른 흡착 채널 | 관통 유동 채널 | 확산 지배/대류 지배를 혼동 |
| 같은 표면 | 단열 벽 | 증발·반응면 | 에너지와 질량 수지 누락 |
| 동일한 입출구 포트 | 정방향 공급 | 역방향 운전 | 정체·열전달 및 종 수송의 방향 오류 |

이 표는 사고실험이지 문헌 측정치가 아니다. 기존 P03이 검토한 형상 분할 연구 BRepNet의 정답은 CAD 생성 연산의 종류다(J. G. Lambourne et al., 2021, CVPR, https://openaccess.thecvf.com/content/CVPR2021/html/Lambourne_BRepNet_A_Topological_Message_Passing_System_for_Solid_Models_CVPR_2021_paper.html). 그 정답을 물리적 역할 정답으로 변환하는 데 필요한 I가 제공된 것은 아니다.

새로 확인한 Zhang, Guan, Jiang, Wang, Tan (2024), Computer Aided Geometric Design 111, 102318, BrepMFR는 제조 특징 인식의 합성 데이터에서 실제 산업 형상으로의 전이 문제와 도메인 적응을 다룬다. 즉 CAD feature 인식 자체도 합성 데이터의 성공률을 실제 데이터에 그대로 이전할 수 없다. 해당 공개 초록에서 정확한 합성→실물 성능 감소량을 확인하지 못했으므로 not found로 둔다. URL: https://doi.org/10.1016/j.cagd.2024.102318

권고: 실제 의미가 주어지지 않은 면은 guessed role, confirmed role, stale role, unresolved role을 구별한다. 모델 생성기는 confirmed role 또는 별도로 검증한 결정 규칙으로만 승인한다. 두 가지 운전 의도를 명시적으로 서로 바꾼 같은 CAD를 테스트 세트에 포함시켜 형상만의 shortcut을 잡아야 한다.

### 1.2 지속 이름 문제: 같은 이름이 다른 면을 가리키는 실재 사례

FreeCAD 공식 문서에 따르면 스케치 치수 변경으로 상단 면이 Face13에서 Face14가 될 수 있고, 이후 피처는 여전히 Face13을 참조하면서 다른 면에 붙게 된다. FreeCAD 1.0 계열의 완화 방법은 잘못된 참조의 탐지와 후보 식별을 포함하지만, 모든 변경을 자동 복구하는 보편적인 해결은 아니다. 단순 성공/실패보다 위험한 것은 참조가 존재하되 다른 물리 역할을 가리키는 경우다. URL: https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Topological_naming_problem.md

우리 엔진에서 상단 wet_surface가 옆면에 붙어도 해석이 정상 종료될 수 있다. 표면적·체적 총량 검사 역시 이 오류를 놓칠 수 있다. 따라서 다음 사례를 의도적으로 만들 것을 제안한다.

- 치수 변경으로 내부 face index만 재정렬되는 경우.
- 한 반응면이 두 면으로 split되거나 서로 다른 역할의 두 면이 merge되는 경우.
- 대칭 포트의 형상 지문이 동일하고 역할만 다른 경우.
- 접촉면 제거, 새 구멍, 간극 확대, 좌표 변환, STEP exporter 교체.
- 원래 의미가 실제로 변경된 경우: 예를 들어 vent를 막아 wall로 전환한 설계 변경.

persistent_geometry_id와 semantic_role_id 사이의 대응은 일대일만 가정하면 안 된다. split 시 역할을 복제할 수 있는지, 면적 기반 계수인지, 총량 경계인지 판단해야 한다. 예를 들어 면에 총 열량 P [W]가 붙어 있을 때 면이 둘로 나뉘었다고 각 면에 동일 P를 복제하면 총 입력은 2P가 된다. 반면 일정 열유속 q'' [W/m²]라면 두 면의 면적 합이 유지될 때 총 열입력이 유지될 수 있다. 이 수학적 반례는 ID 복구와 물리적 파라미터 이동이 별도의 작업임을 보여 준다.

권고 상태 전이: geometry_changed → role_migration_pending → resolved / human_review / invalidated. 자동으로 후보 하나를 강제 승인하지 않는다. 복구 성공률과 잘못된 복구율을 분리한다. 이 전체 lifecycle의 독립 산업 간 교차 검증률: not found.

### 1.3 Defeaturing — 작은 특징을 제거하면 오히려 중요한 물리가 사라진다

Gopalakrishnan & Suresh (2007), Computer-Aided Design 39(1), 60–68, defeaturing에 의한 해석 오차를 adjoint 기반으로 추정하는 연구는 단순 형상 크기 기준이 아니라 대상 해석 및 목표량의 오류를 평가해야 한다는 근거다. 제시된 오차 경계는 특정 PDE 및 가정에 대한 것이며 모든 복합물리의 보편 경계가 아니다. URL: https://doi.org/10.1016/j.cad.2006.09.006

정의: 원래 해 u, 단순화 형상에서의 해 u_s, 관심량 함수 J에 대해

$$e_J=J(u)-J(u_s).$$

예를 들어 J는 최대 온도 [K], 누설 유량 [m³/s], 압력 [Pa] 또는 잔류 수분 [kg]이다. 제거된 부피가 작다는 이유만으로 e_J가 작다고 결론 내릴 수 없다.

유도 반례: 폭 w [m], 틈 h [m], 길이 L [m]인 평행판 사이에서 비압축성 Newton 유체가 완전 발달 층류를 보이고 w ≫ h이며 no-slip이면, 평판 Poiseuille 식을 적분해

$$Q=\frac{wh^3}{12\mu L}\Delta p$$

를 얻는다. Q [m³/s], μ [Pa·s], Δp [Pa]. h가 매우 작더라도 연결성 자체를 바꾼다. h를 삭제해 0으로 만들면 해당 누설 경로는 사라진다. 이는 이상화된 점성 유동의 유도식이며 기체의 희박 유동이나 압축성에 외삽하면 안 된다. 다른 예로 얇은 저열전도층을 defeature하면 층의 저항 t/(kA)를 0으로 만들 수 있다.

따라서 defeaturing 기준은 형상 체적 또는 최소 edge 길이가 아닌, 목적별 영향 오차와 topology 보존으로 설정한다. 보편적인 gap 삭제 허용치 [m], 허용 필렛 반경 [m], 관심량별 자동 오차 범위: not found.

### 1.4 유체 체적 추출: 폐공간의 존재와 실제 유동 영역을 혼동하는 문제

기존 조사가 인용한 PTC Creo의 fluid-domain extraction 절차 자체가 CAD에서 분석 영역을 정의하는 준비 단계임을 보여 준다. URL: https://support.ptc.com/help/creo/creo_pma/r12/usascii/simulate/cfd/Fluiddomainextraction.html

유도 반례: 관 연결부의 1개 열린 shell, 작은 틈, 서로 겹치는 두 solid, 막힌 blind pocket, 열린 vent를 포함한 어셈블리에서 healing tolerance를 바꾸면 connected components가 바뀔 수 있다. closed volume 추출이 성공했다 해도 실제 공정에서 seal이 유지되는지, valve가 열렸는지, 기체가 연결된 어느 공간을 점유하는지는 별도 정보다.

제안 시험: (1) 완전히 닫힌 용기와 누설 용기를 쌍으로 구성, (2) tolerance 스윕 전후 volume·surface area·connected component count·port-to-region incidence 검사, (3) 각 외부 경계의 wall/port/cap 소속을 확인, (4) 유체 영역이 불확실한 경우 두 후보를 저장하되 자동 승인하지 않는다. 임의 CAD에 대한 fluid-volume 추출 독립 실패율과 물리 의미 정답 데이터셋: not found.

### 1.5 STEP/SysML/FMI/SSP의 보장 범위: 파일이 열렸다는 것은 의미가 보존되었다는 뜻이 아니다

**실증 자료:** MBx-IF 발표 Boy, Duchier, Hirel, Darré, Hubert, STEP AP242 Day (2024-11-13)의 Round 54J PDI 시험(2024년 3~9월)은 전체 67% 성공률을 보고했다. 20개 파일, 60개 결과 제출, 6개 참여 vendor, 5개 exporter 및 4개 importer가 명시되어 있다. 원통을 두 개 반원통으로 나누는 표현과 한 원통의 표현 차이 등 실제 교환 문제가 논의되었다. 이는 2024년 특정 persistent identification 시험의 결과이지 AP242 전체 또는 2026년 제품의 실패율이 아니다. 자료: https://www.prostep.org/fileadmin/events/stepap242/A08_MBx-IF_Update_prostepivip_AFNeT_STEPDay2024.pdf

NIST Robert Lipman (2021), NIST AMS 200-12 및 STEP File Analyzer/Viewer는 semantic PMI와 graphic PMI 및 validation properties를 구분한다. 수신 프로그램이 형상과 PMI를 읽고 스키마/validation property를 확인하는 것과 공정 경계 의미를 올바르게 복원하는 것은 서로 다른 주장이다. URL: https://doi.org/10.6028/NIST.AMS.200-12 ; https://www.nist.gov/services-resources/software/step-file-analyzer-and-viewer

| 표준·명세 | 실패를 검증해야 하는 부분 | 출처 |
|---|---|---|
| STEP AP242, ISO 10303-242:2025 Edition 4 | exporter/importer가 역할 속성을 실제로 전달하는지, 변경·분할·병합 대응을 보존하는지 | https://www.iso.org/standard/84300.html ; https://www.prostep.org/fileadmin/events/stepap242/A08_MBx-IF_Update_prostepivip_AFNeT_STEPDay2024.pdf |
| STEP AP209, ISO 10303-209:2014 Edition 2 | 해석 데이터와 형상 연계의 교환 가능성 자체는 잘못된 해석 모델 선택을 차단하지 않음 | https://www.iso.org/standard/59780.html ; https://www.ap209.org/introduction.html |
| SysML v2 2.0 | 요구조건 모델이 실행 CAD와 일치하는지, 단위·운전 모드·검증 요구가 실제 실행에 강제되는지 | https://www.omg.org/spec/SysML/2.0 |
| FMI 3.0.2 | FMU별 capability 차이, 초기화·이벤트·rollback, 외부 인과 결합 | https://fmi-standard.org/docs/3.0.2/ |
| SSP 2.0.1 | 구조 및 파라미터 교환의 적합성과 물리 의미의 적합성은 별개 | https://ssp-standard.org/docs/2.0.1/ ; https://doi.org/10.1007/s10270-024-01244-3 |

Rindarøy, Nordahl, Sadjina, Skjong, Hagaseth (2025), Software and Systems Modeling 24, 471–487의 해양 시스템 사례는 156개 변수와 78개 연결을 다루면서 고수준 의미 연결 검증이 SSP만으로 제공되지 않는 문제를 다룬다. 자동 연결 자체의 성공이 물리적으로 올바른 연결이라는 보증은 아니다. URL: https://doi.org/10.1007/s10270-024-01244-3

권고: 동일 STEP를 여러 exporter/importer 조합으로 왕복시키고, 원래 geometry에 대해 체적/면적뿐 아니라 역할 집합과 경계 조건 총량, 연결 graph 및 관심량까지 비교한다. 지원 표준 버전은 주장에 불과하고 실제 구현 통과표가 검증 결과다.

## 2. 3-D → 0-D/1-D 저차 모델: 정확한 형상에서 부정확한 물리가 나온다

### 2.1 열 네트워크 — 접촉면의 면적은 알려져도 접촉저항은 결정되지 않는다

NASA Passive Thermal Control Engineering Guidebook, Revision 5.1 (2024), Liles & Amundsen 편, §4.2.4.1–4.2.4.2, §4.4.4에는 접촉 열전달계수의 불확실성이 구체적으로 나타난다. 접촉 conductance는 재료, 거칠기, 접촉 압력, gap filler, 진공 조건 등에 따라 달라지며, 안내서에는 대략 10~5,000 W/(m²·K)의 넓은 범위와 명목 금속 접촉 예시 약 250 W/(m²·K)가 제시된다. 사례별로 SAGE III 1,000~5,000, Ares I-X grease 150~600, 특정 prototype thermal pad 2,200~2,800 W/(m²·K) 등이 소개된다. 이 범위를 공장 고온 접촉면의 검증된 재료 계수로 옮겨서는 안 된다. 우주 열제어 접촉 문제의 사례 자료다. URL: https://ntrs.nasa.gov/api/citations/20220006584/downloads/NASAPassiveThermalGuidebookv5%201Public.pdf

$$R_c=\frac{1}{h_c A},\qquad
\dot Q_{ij}=h_c A(T_i-T_j).$$

A [m²], h_c [W/(m²·K)], R_c [K/W], T [K], 열유량 [W]. 예를 들어 면적 0.01 m²를 가정하고 안내서 전체 범위의 양 끝을 대입하면 R_c는 10에서 0.02 K/W까지 달라진다(500배 차이, 단순 산술 예시; 특정 제품 예측값 아님). 형상 인식 개선만으로 이러한 계수 불확실성을 제거할 수 없다.

또한 볼트 체결면처럼 접촉 압력 분포가 불균일한 경우 균일 h_c는 모델형식 가정이다. 평탄한 접촉면을 정확히 추출한 것과 실제 접촉면적 및 열저항을 검증한 것은 다르다. 위 NASA 안내서 §4.2.4.2.

유도식과 실패 조건:

$$C_i=\rho_i c_{p,i} V_i,\qquad C_i\dot T_i=\sum_jG_{ij}(T_j-T_i)+\dot Q_i,\qquad
Bi=hL_c/k.$$

C_i [J/K], G [W/K], ρ [kg/m³], c_p [J/(kg·K)], L_c [m], k [W/(m·K)], h [W/(m²·K)]. Bi가 작은 경우 단일 내부 온도 근사가 유용하다는 통상적 lumping 기준은 기존 보고서가 언급한 Bi<0.1이다. 하지만 이는 모든 과도응답, 국부 열원 및 내부 발열, 이방성, 접촉을 포함한 목표량의 정확도 보증이 아니다. 독립적인 경계별 물성이 필요한 경우 이를 미지수로 남겨야 한다. 근거: NASA 안내서 위 URL 및 기존 열 네트워크 사례 Simpson, Wrobel & Mellor (2014), IEEE Transactions on Magnetics 50(2), https://doi.org/10.1109/TMAG.2013.2282047.

제안: 평균 온도, 가장 차가운 부위의 목표온도 도달시간, 최고 국부 온도, 열량 누적값을 서로 다른 QoI로 평가한다. 평균이 맞아도 국부 공정 품질을 대표하지 못할 수 있다. arbitrary topology thermal network 자동 축약의 독립 실험 최대 오차 상한: not found. 현재 재료와 접촉면에 적용 가능한 h_c 범위도 not found.

### 2.2 배관망 — 가까운 엘보에서는 손실계수 합산이 체계적으로 실패한다

정상 비압축성 단상 1-D 식의 일반적인 표현:

$$\Delta p=\frac{\rho v^2}{2}\left(f\frac{L}{D}+\sum_i K_i\right),\qquad Re=\frac{\rho |v|D}{\mu}.$$

Δp [Pa], ρ [kg/m³], v [m/s], D,L [m], μ [Pa·s], Darcy 마찰계수 f 및 K_i 무차원. 이 식의 각 fitting이 독립이라는 가정이 문제다. 기존 조사 2025 ASHRAE Handbook—Fundamentals, Chapter 22, Pipe and Tube Design에서도 fitting spacing의 영향을 다룬다. URL: https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch22/F25_Ch22_si.aspx

**반대 실험 1.** Zardin, Cillo, Borghi, D’Adamo, Fontanesi (2017), Energies 10(6), 788은 유압 manifold의 다중 엘보 손실을 실험 및 수치해석했다. 상대 방향과 중심 간격이 달라질 때, 한 구성에서는 간격이 증가하면 손실이 증가하고, 다른 구성에서는 감소하거나 거의 변하지 않았다. 저자들의 특정 조건에서 간격이 5D를 넘으면서 상호작용이 약해지고, 13D 이상에서 상호작용이 없다는 결론이 제시된다. 이를 다른 관경·Re·곡률·유체의 보편적인 분리 임계값으로 사용해서는 안 된다. 실험과 CFD 차이도 간격에 따라 변화했다. URL: https://doi.org/10.3390/en10060788

**반대 실험 2.** Salehi, Idem, Sleiti (2017), Science and Technology for the Built Environment 23(7), 1132–1141은 원형 덕트의 밀접 결합 엘보를 조사했다. 305 mm, 다섯 조각 곡관, r/D=1.5의 고립 엘보에서 측정 K≈0.12에 대해 ASHRAE 2015 데이터 K≈0.18을 비교했다. 차이는 측정값 대비 50%다. 203 mm 계열의 일부 비교도 단순히 측정 불확실성 범위에 들어가지 않았다. k-ε 및 enhanced wall treatment를 사용한 해당 CFD 비교는 대체로 15% 이내라는 결과를 보고했지만, 이는 대상 사례의 수치다. URL: https://doi.org/10.1080/23744731.2016.1268904

**반대 실험 3.** Sleiti, Salehi, Idem (2017), Science and Technology for the Built Environment 23(8), 1212–1223은 가까운 엘보의 속도 분포 및 압력 손실에 대해 여러 난류모델을 비교했다. 해당 RSM 계산은 속도분포에서 최대 약 15% 오차를 보고했으며, 해당 설정의 LES는 관측 경향·크기를 적절히 예측하지 못했다. 고충실도 해석이라는 이름만으로 참조값이 되지 않는 실제 예다. 모든 LES가 부정확하다는 뜻은 아니다. URL: https://doi.org/10.1080/23744731.2017.1285176

Coffield, McKeown, Hammond (1997), ASME Fluids Engineering Division Summer Meeting, Vancouver, 두 엘보의 상대 방향과 여러 간격에 따른 압력강하 시험도 별도의 자료다. URL: https://digital.library.unt.edu/ark:/67531/metadc685433/

| 문헌 조건 | 수치/관찰 | 잘못된 일반화 |
|---|---|---|
| 305 mm, r/D=1.5, 5-gore 원형 덕트 | 측정 K 0.12 vs ASHRAE 2015 0.18, 무차원 | 모든 elbow에 K=0.12 적용 |
| 유압 manifold 엘보군 | 특정 연구의 5D 이후 약화, 13D 이후 상호작용 없음 | 모든 배관에서 5D 또는 13D가 보편 임계 |
| 원형 덕트 CFD | 특정 비교에서 k-ε 오차 대체로 <15%; 다른 연구 설정의 LES 실패 | CFD 결과를 실험 정답으로 간주 |
| 서로 다른 상대 방향의 근접 엘보 | 간격 증가에 대한 손실의 반대 방향 경향 | 거리가 짧을수록 반드시 손실이 증가 |

출처: 위 세 DOI 및 Coffield et al. URL. 우리 공정의 공기 온도·유량·직경·거칠기 범위에 검증된 compound K: not found.

제안 모델:

$$K_{\rm pair}=K_{\rm iso,1}+K_{\rm iso,2}+K_{\rm int}(Re,r/D,s/D,\theta,\ldots).$$

K_int는 기준을 일관되게 정의한 뒤 측정/검증된 총 손실에서 고립 fitting 기여를 빼서 얻는 무차원 보정값이다. 양수만 허용해서는 안 된다. s [m]는 간격, θ [rad 또는 명시된 각도 단위]는 3-D 상대 배향이다. 유효 범위 밖에서 K_int=0을 기본값으로 넣는 대신 unsupported, 상·하한 모델, 또는 해당 구간의 검증된 고차 참조를 사용한다. 모든 반례에서 동일한 기준 위치와 동압을 써야 하며 straight-pipe friction의 이중 계상을 피한다.

고정 총 유량 10 g/s에서의 유효성은 공급이 시간에 따라 변하는 경우나 각 branch의 유량 반전, Reynolds regime 변화의 검증을 대신하지 않는다. 제안 시험: s/D 및 θ 교차 조합, 유량 변화, 유동 반전, 서로 다른 분기 위치, 가열에 따른 ρ(T,p)·μ(T,p) 업데이트를 묶어 factorial holdout을 구성한다. 고립 엘보로 검증된 모델을 근접 엘보로 승인하는 경로를 차단한다.

### 2.3 진공망 — 긴 관의 식과 직렬 conductance는 기하학만으로 안전하지 않다

Chiggiato, CERN/JUAS vacuum technology notes (2015), §2.3.1은 분자 유동에서 입구와 통과 확률의 관계 및 원형 관 근사를 다룬다. URL: https://indico.cern.ch/event/356897/contributions/1769003/attachments/709948/974549/JUAS-Notes_Vacuum_Tech-Chiggiato.pdf

등온 molecular flow에서

$$C_{\rm orifice}=\frac{A\bar v}{4},\quad C=\tau C_{\rm orifice},\quad 0\le\tau\le1,\quad
\bar v=\sqrt{\frac{8RT}{\pi M}}.$$

A [m²], 평균 분자 속도 [m/s], C [m³/s], 전달확률 τ 무차원, R [J/(mol·K)], M [kg/mol], T [K]. 긴 원형관 근사 τ≈4D/(3L)를 조합하면 C_long/C_orifice≈4D/(3L). 따라서 L=D의 짧은 관에 긴 관 근사를 사용하면 τ≈4/3으로 확률 상한 1을 위반한다. 이는 측정 불확실성 문제가 아니라 적용범위 위반이라는 유도 반례다. 같은 자료의 Santeler 원형관 전달확률 근사는 이상화된 기하학의 전달확률 계산과 비교한 근사 오차가 0.7% 미만으로 소개되지만, 실제 펌프·표면·조립체 정확도까지 뜻하지 않는다.

$$C_{\rm long}\propto D^3/L,\qquad
\delta C/C\simeq3\delta D/D-\delta L/L$$

는 작은 독립 형상 변화에 대한 일차 민감도다. 직경 측정이 정확하지 않거나 STEP healing으로 유효 단면을 잃으면 conductance 오류가 증폭될 수 있다. 단면이 일정하지 않은 임의 통로에 D 하나를 넣는 것은 별도 축약 가정이다.

또 다른 위험: CAD에서 한 관을 여러 구간으로 split했다고 각 접합부가 실제 등방성 가스 저장소가 되는 것은 아니다. 분자 궤적의 방향 분포가 이어지는 두 구간을 임의의 완전 혼합 압력 노드로 접속하면 원래의 transmission probability를 잃을 수 있다. 반대로 실제 큰 혼합 체적에 연결된 구간은 network 근사가 더 적합할 수 있다. CERN 진공 자료의 통과확률 및 conductance 개념을 근거로 한 제안 시험이며, 임의 다중 절곡 진공망에서 split/merge에 따른 실험 오차 수치: not found.

국소 Knudsen 수 Kn=λ/D (평균자유행로 λ [m], 대표 길이 D [m])가 펌프다운 중 바뀐다. molecular 유동의 상수 C를 초기 고압부터 그대로 사용하면 적용 영역을 벗어날 수 있다. transition regime의 보편적인 정확도 보증 및 우리 장비의 경계 압력: not found. 소스: 위 CERN 강의 자료.

유도 반례: 일정 체적 V, 등온 이상기체, 일정 유효 펌핑속도 S_eff와 가스 부하 Q_g를 가정하면

$$V\frac{dp}{dt}=Q_g-S_{\rm eff}p,\qquad
p_\infty=\frac{Q_g}{S_{\rm eff}},\qquad
p(t)=p_\infty+(p_0-p_\infty)e^{-S_{\rm eff}t/V}.$$

V [m³], p [Pa], t [s], S_eff [m³/s], Q_g [Pa·m³/s]. Q_g=0 가정은 0으로의 감소를 예측하지만 Q_g>0이면 압력 하한이 생긴다. 목표압력이 p∞보다 낮으면 다른 파라미터 조합에서 모델이 실행돼도 제약을 충족할 수 없다. CAD 형상에는 실제 표면 outgassing, 누설, 펌프의 성능곡선이 들어있지 않을 수 있다. 실제 장치의 Q_g, S_eff(p) 및 온도별 값: not found.

권고: p(t) 전체 궤적, 압력 하한, 목표 도달시간, 여러 위치 압력차를 검증한다. 오리피스 상한, 분할 불변성, 압력 regime별 model dispatch를 실행 전 검사한다. 단일 압력 시점 맞춤으로 C와 Q_g의 식별성을 주장하지 않는다.

### 2.4 건조 및 표면 반응 — 일정 확산계수·균일 반응·등온 가정이 반대 결론을 만들 수 있다

이 부분은 현재 엔진의 내부 모델 가정을 대상으로 한 유도 반례이며, 임의 형상 독립 측정에 대한 정량 비교는 not found다. 기존 P03의 구현 범위(다공질 건조, blind channel diffusion-adsorption)를 사용한다.

단순 일정계수 확산과 표면 전달의 예:

$$\partial_t c=\nabla\cdot(D_m\nabla c),\qquad
J=k_m(c_s-c_g),\qquad Bi_m=k_m L/D_m.$$

c [kg/m³], D_m [m²/s], J [kg/(m²·s)], k_m [m/s], L [m]. 이 식은 두 농도의 정의와 분배 관계가 일관된 경우의 예시다. Bi_m≪1이면 내부가 빠르게 평형화되고 외부 전달이 지배할 수 있다. Bi_m≫1이면 내부 구배가 중요할 수 있다. 같은 물체에 대해 D_m과 k_m이 달라지면 병목이 반대가 된다. 단일 습도 종점에서 내부 확산과 표면 저항을 유일하게 알아내기는 불가능할 수 있다.

일정 단면 blind channel, 정상상태, 등온, 단일 종의 일차 벽 반응이라는 제한된 가정에서 단면적 A [m²], 젖은 둘레 P [m], 벽면 반응속도 상수 k_s [m/s], 확산계수 D [m²/s]라 두면

$$DAc''-k_sPc=0,\quad c(0)=c_0,\quad c'(L)=0,$$
$$\phi=L\sqrt{\frac{k_sP}{DA}},\qquad
\eta=\frac{\tanh\phi}{\phi}.$$

c [mol/m³], φ와 η 무차원. η는 내부 표면 전체가 입구 농도 c₀에 노출된다고 가정한 반응량에 대한 실제 저차 반응량의 비다. 이는 주어진 경계조건에서 직접 풀어 얻은 식이다. φ→0이면 η→1이고, φ≫1이면 η≈1/φ로 작아진다. 따라서 표면적이 늘더라도 깊은 영역의 반응이 줄어드는 조건이 가능하다. 임의 표면을 A 하나로 표현하는 모델이 실제 성능을 과대평가할 수 있는 조건이다. 가변 단면, 여러 연결, 반응물 depletion, 비선형 kinetics 및 reaction heat가 있으면 이 식을 그대로 적용할 근거가 없다.

$$q''_{\rm rxn}=(-\Delta H)r_s$$

ΔH [J/mol], r_s [mol/(m²·s)], q'' [W/m²]. 발열 반응의 ΔH<0이며, 위 식을 열 경계에 전달한다. 반응 또는 증발 관련 에너지를 외부 FMU와 자체 모델 양쪽에서 계상하면 이중 계산이 된다. 반응열이 k_s 및 D에 되먹임되는 경우 독립적인 등온 reaction solver 선택의 적합성을 재평가해야 한다. 현재 소재별 D_m, k_m, D, k_s, ΔH와 온습도에 따른 범위: not found. 해당 식의 임의 topology 검증오차: not found.

프로젝트 자료에 있는 석고 흡습표 37점과 최초 흡습 종점 RMSE 0.832 g은 실험 허용오차에 의해 승인된 독립 동적 검증이 아니다. 평형 흡습 종점에 대한 비교는 시간 의존 경로, 탈습, 히스테리시스, 온도 변화 및 비대칭 공급에 대한 검증을 대신할 수 없다. (프로젝트 자료 및 위 모델의 식별성 분석; 석고 데이터 원 논문·계수 재현에 필요한 별도 자료는 본 조사에서 not found.)

## 3. 자동 선택: 규칙·온톨로지·학습 모델의 실패 양상

### 3.1 규칙 기반 — 서로 맞는 규칙들이 함께 틀릴 수 있다

기존 일반 보고서의 KBE 및 OntoCAPE 결과는 engineering knowledge의 구조화 및 재사용을 보여 주지만, arbitrary CAD에서 선택된 방정식의 독립 실험 정확도를 보장하지 않는다. 참고: Morbach, Wiesner, Marquardt (2009), Computers & Chemical Engineering 33(10), https://doi.org/10.1016/j.compchemeng.2009.01.019 ; Cheong & Butscher (2019), Journal of Engineering Design 30, https://doi.org/10.1080/09544828.2019.1644301.

우리의 유도 반례:

- 긴 관이라는 규칙과 희박기체라는 규칙은 동시에 참일 수 있지만 정상 점성 pipe 모델과 molecular conductance 모델은 적용영역이 다르다.
- 온도와 무관한 재료상수라는 default가 저온 사례에서 맞아도 가열·건조·반응의 운전 범위를 지나며 실패할 수 있다.
- 두 모델의 동일한 입력·출력 이름이 있어도, 물질종 정의나 절대압/게이지압이 다를 수 있다.
- "가장 구체적인 규칙 우선"은 물리적 정당화가 아니라 충돌 해결 전략이다.

권고: 각 모델에 requires, excludes, assumptions, regime, unit/sign convention, evidence, valid QoIs, parameter provenance를 등록한다. 규칙은 boolean eligibility와 불확실성을 함께 반환하고, 충돌하거나 필수 증거가 없으면 승인하지 않는다. 알려진 모델 중 적합하지 않은 모델도 존재한다는 open-set 사례를 넣는다.

### 3.2 온톨로지 — 명시되지 않았다는 사실을 거짓/0으로 해석하면 안 된다

OWL 2 Web Ontology Language Primer, W3C Recommendation, second edition (2012)은 open-world assumption을 설명한다. 지식베이스에 어떤 명제가 없다고 그 명제가 거짓이라고 단정할 수 없다. URL: https://www.w3.org/TR/owl2-primer/

반례: 반응의 ΔH가 입력되지 않았다는 것은 ΔH=0이 아니다. 유체 종류를 모르는데 물로 default하면 기하학은 같아도 모델이 틀린다. 접촉 저항 기록이 없다고 완전 열접촉을 의미하지 않는다. ontology reasoning의 논리적 정합성은 해당 지식이 물리적으로 참이라는 독립 확인도 아니다.

W3C SHACL Recommendation (2017)은 RDF graph를 constraint로 검사하는 별도 수단이다. URL: https://www.w3.org/TR/shacl/

제안: OWL 추론 계층은 후보·분류·연관 지식의 관리를, SHACL 및 자체 numerical guard는 모델 실행에 필요한 값의 존재와 범위를 검사한다. 예를 들어 quantityKind, dimensionality, speciesBasis, pressureReference, positiveArea, evidenceRequired, uncertaintySource를 필수화한다. 범위를 만족하는 물성값이라도 실제 재료와 일치하는지 별도 확인해야 한다.

OntoCAPE 또는 PSO를 다른 제조 공정의 raw STEP에 blind 적용해 model selection precision, false-safe rate, 실험 prediction error를 함께 보고한 독립 평가: not found. 온톨로지의 크기와 자동화 성숙도 사이의 보편적인 함수도 not found.

### 3.3 학습/LLM — 실행률이 높아도 물리적으로 올바르지 않은 실증

Fan et al. (2026), Advanced Intelligent Discovery 2(3), e202500174, ChatCFD의 평가 사례는 특히 중요하다. URL: https://doi.org/10.1002/aidi.202500174

연구는 315개의 문제를 사용했다. 205개 tutorial 기반 사례와 11개 사례의 110개 perturbation을 포함했으며, tutorial 선택에서 복잡한 meshing을 제외했다. 따라서 임의 CAD 형상 처리까지 포함한 성능으로 볼 수 없다. 보고된 실행 성공률은 82.1%, 전체 물리 충실도는 68.12%다. 동일한 보고 수치를 비교하면 약 14 percentage point의 격차가 있다. 연구의 physical fidelity는 경계/초기 조건, 모델 설정과 유동 결과 등에 대한 평가이지 독립 공장 실험과의 검증이 아니다. 실행됐지만 틀린 문제의 원인에는 boundary/initial condition 및 다상장 초기화 문제가 큰 비중을 차지했다(저자 보고 약 60%). 템플릿 DB 제거 실험에서도 성능 감소(저자 보고 48% 수준)가 나타났다. 제한된 template 및 평가 기준이 결과에 영향을 미친다는 뜻이다. 해석 가능 문제 선정 및 일부 자동 평가 방식 역시 우리 시스템과 달라 일반화에는 한계가 있다.

Somasekharan et al., CFDLLMBench (2025 preprint; 2026 Journal of Data-centric Machine Learning Research 3(13), 1–40), 110개 basic 및 16개 advanced 사례에서 실행과 reference simulation 비교를 결합했다. URL: https://arxiv.org/abs/2509.20374 ; https://openreview.net/forum?id=kTcH1MnkjY ; 데이터 및 코드 https://github.com/NREL-Theseus/cfdllmbench/

초기 평가에서는 최고 보고 성능도 basic 34%, advanced 25% 수준이었다. obstacle을 생략하거나 형상을 잘못 생성한 예가 있다. 평가 기준은 정상 실행 및 reference field에 대한 normalized MSE 임계(0.1) 등을 포함한다. 즉 설명형 지식 질의 능력이 완성된 시뮬레이션 워크플로우를 자동 보장하지 않는다. 이후 작성자 공개 V2 비교에서는 수치가 크게 개선되고 일부 advanced 설정에서 15/16까지 보고되었다. 다만 프롬프트, 도구/에이전트 구성, 모델 및 평가 버전이 달라 통제된 독립 재현 실험은 아니다. V2 사이트의 일부 초기 수치 표기와 원 보고의 분모를 혼동하지 않도록 본문에서는 보고된 집계율만 인용했다. URL: https://nithinsomu.github.io/cfdllmbench_v2/

| 실증 자료 | 평가 범위 | 반대 증거 | 전이 불가능한 해석 |
|---|---|---|---|
| ChatCFD | 제한된 CFD 사례 315개 | 실행 82.1%, 물리 충실도 68.12%; 경계·초기 조건 실패 | 우리 STEP→복합물리 정확도 68.12% |
| CFDLLMBench 초기 | 기본 110개, 고급 16개 | 초기 reference 기반 성능 낮음, 형상 생성 오류 | 모든 최신 모델이 34% 이하 |
| CFDLLMBench V2 | 변경된 agent/prompt 평가 | 개선 가능, 그러나 완전 일반화나 독립 실험은 아님 | 초기 결과의 통제된 재현 실패 또는 성공 |
| OntoCAPE/PSO | 지식 표현 및 제한된 사례 | 일반 CAD-to-validated-model 선택 평가 not found | ontology 자체가 predictive accuracy를 보증 |

근거: https://doi.org/10.1002/aidi.202500174 ; https://arxiv.org/abs/2509.20374 ; https://nithinsomu.github.io/cfdllmbench_v2/ ; https://doi.org/10.1016/j.compchemeng.2009.01.019 ; https://doi.org/10.1080/09544828.2019.1644301

권고: LLM의 실행 오류 수정과 의미 수정의 경로를 구분한다. 예를 들어 해석이 잘 돌도록 outlet을 임의 변경하거나 난류모델을 바꾸는 수정은 사용자 의도 또는 검증된 규칙에 근거하지 않으면 실패다. 모든 retry를 기록하고 최초 성공, 최종 성공, 수정 횟수, 물리 의미 변경, 계산비용을 분리한다. 사람이 잘못을 고친 뒤의 성공을 자동 성공 분자에 넣지 않는다. 신뢰도는 자체 확신 문장 대신 holdout의 실제 오류율로 보정한다. LLM 기반 임의 CAD→열·유동·진공·표면반응의 독립 현장 비교 및 같은 조건의 반복실험 실패율: not found.

## 4. 자동 multi-physics composition: 잘 연결된 방정식도 해가 없거나 잘못된다

### 4.1 Acausal 연결, 구조적 singularity 및 초기화

Modelica.Fluid 4.0 공식 사용자 안내는 포트 연결과 conservation의 가정을 명시한다. 직경이 다른 포트의 직접 연결에서 운동량과 에너지의 일부 효과가 근사되며, 적절한 동적 momentum 또는 loss 모델을 구성해야 한다. 밀도, 상태 변수, 압력 연결 등 구성에 따라 높은 지수의 DAE나 비선형 방정식이 생긴다. URL: https://doc.modelica.org/Modelica%204.0.0/Resources/helpOM/Modelica.Fluid.UsersGuide.Overview.html

공식 HeatingSystem 예제에는 닫힌 루프의 압력 결정과 초기화, 직접 연결된 pressure state에 따른 high-index 문제, 유량이 없고 외부 열 손실이 없는 정상상태 열 초기화 문제 등이 설명된다. URL: https://build.openmodelica.org/Documentation/Modelica.Fluid.Examples.HeatingSystem.html ; Modelica.Fluid.Pipes 문서: https://doc.modelica.org/Modelica%204.1.0/Resources/helpDymola/Modelica_Fluid_Pipes.html

유도 반례: 모든 edge가 압력차만 쓰고 절대 압력 기준 및 상태식이 없는 닫힌 incompressible network를 생각한다.

$$p_i-p_j=K_{ij}q_{ij}|q_{ij}|,\qquad \sum_{e\in i}\sigma_{ie}q_e=0.$$

여기서 q [m³/s], K [Pa·s²/m⁶], p [Pa], σ는 방향 부호다. p_i에 동일 상수 c를 더해도 모든 식이 유지된다. 즉 압력 기준이 없으면 gauge freedom이 생긴다. 가열·밀도·압축성 모델을 임의로 끼워 압력을 정하는 것은 원래 물리 의도의 변경일 수 있다. 제약식을 추가하는 이유와 물리 상태 정의를 명시해야 한다.

일반 DAE:

$$F(t,x,\dot x,z,u)=0.$$

x는 미분 상태, z는 대수 상태, u는 외부 입력. 두 체적의 압력 상태가 연결에서 p₁=p₂라는 대수 제약을 얻으면, 일관된 시간변화를 위해 그 관계의 미분 조건도 만족해야 한다. 실제 구조에 따라 index reduction과 consistent initialization이 필요하다. 방정식 수와 미지수 수가 같아도 rank가 부족할 수 있고, 초기 온도·압력·질량이 서로 충돌할 수 있다. 공식 Modelica 예제 및 위 DAE의 유도 설명에 따른 결론이다.

권고: 포트의 이름 매칭을 넘어서 (1) effort/flow 쌍의 의미, (2) absolute/gauge 및 mass/molar/volume basis, (3) port 방향, (4) 방정식 구조 rank, (5) algebraic loop, (6) initial equations의 일관성, (7) 질량·에너지 경계 flux를 검사한다. 모든 시스템에서 작동하는 index reduction/initialization 성공률: not found.

### 4.2 Co-simulation의 핵심 반례 — 에너지가 보존돼도 불안정할 수 있다

Causin, Gerbeau, Nobile (2005), Computer Methods in Applied Mechanics and Engineering 194, 4506–4527은 partitioned fluid–structure interaction에서 added-mass 효과가 느슨한 연성을 불안정하게 만드는 조건을 분석했다. 이는 특정 FSI 문제의 이론적/수치적 근거로, 열·수분 문제에 그 수치를 직접 옮길 수 없다. URL: https://doi.org/10.1016/j.cma.2004.12.005

우리 문제에 맞춘 유도 반례: 열용량 C₁,C₂ [J/K]를 가진 두 등온체, 상수 conductance G [W/K], 외부 열원 없음.

$$C_1\dot T_1=-G(T_1-T_2),\qquad C_2\dot T_2=G(T_1-T_2).$$

$$\tau=\frac{1}{G(1/C_1+1/C_2)},\quad
\Delta T(t)=\Delta T(0)e^{-t/\tau}.$$

τ [s], ΔT=T₁−T₂ [K]. 통신 스텝 H [s]에서 양쪽에 동일한 held heat flux GΔT_n을 반대 부호로 공급하는 explicit scheme이라면

$$\Delta T_{n+1}=\left[1-HG(1/C_1+1/C_2)\right]\Delta T_n
=(1-H/\tau)\Delta T_n.$$

안정조건은 |1−H/τ|<1, 즉 0<H<2τ. H>τ이면 온도차의 부호가 스텝마다 반전하며, H≥2τ이면 감쇠하지 않거나 발산한다. 실제 물리 해는 ΔT가 단조 감소하고 부호가 뒤집히지 않는다. 더욱 중요한 것은 이 held-flux 구현이 매 스텝

$$C_1(T_{1,n+1}-T_{1,n})+C_2(T_{2,n+1}-T_{2,n})=0$$

을 정확히 만족한다는 사실이다. **에너지 residual이 0이어도 시간적 거동은 물리적으로 잘못될 수 있다.** 이는 명시한 scheme의 수학적 반례이지 모든 FMI co-simulation 방식에 대한 안정 한계가 아니다.

상호 결합 고정점 v^{k+1}=g(v^k)의 local linearization에서 반복 수렴을 판단하는 한 가지 기준은 Jacobian J_g의 spectral radius ρ(J_g)<1이다. 이는 해당 반복법과 선형화 근방에서의 조건이지 전체 비선형 시스템의 보편적인 안정조건은 아니다. 결합 강도를 포트 수 또는 물리 도메인 개수로 판정하는 것도 근거가 없다.

권고: 보존 residual과 시간 스텝 refinement, 국부 monotonicity/positivity, 이벤트 시점 오차, 비교 관심량을 동시에 평가한다. smooth asymptotic regime에서 차수 p를 아는 방법이라면 세분화 비교의 fine-grid 오차 추정

$$e_{\rm fine}\approx\frac{|Y_{H/2}-Y_H|}{2^p-1}$$

을 사용할 수 있으나, 불연속 이벤트 및 extrapolation, solver 변화가 있을 경우 이 근사가 무효일 수 있다. 절대 tolerance는 Y의 단위로 미리 정한다. 보편적인 macro-step [s] 및 weak/strong coupling 임계값: not found.

### 4.3 FMI에서 rollback, 시간 가변 및 이벤트 지원이 없는 경우

FMI 3.0.2 명세의 FMU state 관련 항목 §2.2.7.4 및 Co-Simulation §4는 canGetAndSetFMUState, canSerializeFMUState, canHandleVariableCommunicationStepSize 등의 capability에 따라 가능한 작업을 정의한다. 모든 FMU가 rollback/serialization 또는 임의 통신 스텝을 지원하는 것은 아니다. URL: https://fmi-standard.org/docs/3.0.2/

FMU A가 checkpoint를 지원하더라도 B가 지원하지 않는다면, A의 상태만 복원하는 것으로 전체 실험을 복원했다고 주장할 수 없다. 입력 이력, 내부 solver 상태, discrete event 상태, 난수, 외부 경계 상태와 master 시간도 일관되어야 한다. 이 가운데 FMU 내부 세부 구현을 black box에서 확인하지 못할 수 있다.

제안 정책:

| 발견한 상황 | 허용할 전략 | 거부 조건 |
|---|---|---|
| 직접 feedthrough 및 강결합, 내부 단일 solver 구성 가능 | 하나의 equation system으로 유지 | 잘못된 pressure/state 제약 |
| 반복이 필요하며 모든 관련 FMU가 rollback 지원 | iterative coupling, residual 및 step refinement 검사 | 반복 실패/이벤트 불일치 |
| rollback 불가 | 검증된 비반복 master 전략, 필요 시 전체 restart/replay | 반복으로 강제 복원한 것처럼 처리 |
| 가변 통신 스텝 미지원 | 허용된 fixed communication grid에 맞춤 | 임의 adaptive H 강제 |
| 이벤트가 통신점 사이에 발생 | FMU capability에 맞는 early return/event alignment 또는 검증된 오차 | 이벤트 누락, 보정되지 않은 지연 |

근거: FMI 3.0.2, https://fmi-standard.org/docs/3.0.2/ ; Causin et al., https://doi.org/10.1016/j.cma.2004.12.005 ; 위 유도 반례. master가 coupling strength를 자동 분류하고 모든 physics에 최적인 H를 자동 보장하는 표준 규칙: not found.

save/restore의 승인 시험은 기존 30→60초 재실행 사례를 넘어 상태 저장 시점이 valve event 직전/직후, solver step 경계 사이, 초기화 직후 및 서로 다른 FMU 조합일 때도 수행한다. 원래 실행과 복원 실행의 비교는 각각 시간, 이벤트 순서, conserved quantities, QoI, 설정 해시로 정의한다. 근거는 FMI state 명세이며 구체 시험은 본 보고서의 권고다.

## 5. 검증 및 벤치마크: 잘못된 자동화 평가를 방지하는 방법

### 5.1 Verification, validation 및 intended-use 승인: 서로 다른 질문

Eça, Dowding, Roache (2020), ASME Verification and Validation Symposium, ASME V&V 20의 validation 절차 해석은 validation을 모델 오차의 추정과 관련 불확실성을 다루는 것으로 설명한다. 이는 독립 사용 목적의 허용오차 결정과 구별된다. URL: https://doi.org/10.1115/VVS2020-8826

NASA-STD-7009B (2024), Standard for Models and Simulations도 verification, validation, uncertainty, intended use 및 프로그램별 acceptance criteria를 구별한다. URL: https://standards.nasa.gov/standard/nasa/nasa-std-7009

비교 오차 E=S−D (S: simulation QoI, D: 동일 관측량의 measurement)와 독립 불확실성 가정에서 예시적인 합성 표준불확실성

$$u_{\rm val}=\sqrt{u_{\rm num}^2+u_{\rm input}^2+u_D^2}.$$

모두 QoI의 단위로 표현한다. 상관이 있다면 covariance를 고려해야 한다. |E|가 u_val보다 작다고 모델이 정확하다고 증명된 것은 아니다. 측정의 불확실성이 커서 오차를 분해하지 못할 수도 있다. 반대로 작은 numerical residual은 model-form error와 실제 장비 오차를 검증하지 않는다. 위 V&V 출처.

우리의 보수적인 제안은 사전 정의한 목표량별 tolerance ε와 coverage factor k에 대해

$$|E|+k u_{\rm val}\le\varepsilon$$

라는 screening gate를 두는 것이다. 이 부등식은 본 보고서의 설계 제안이지 ASME/NASA의 일률적 승인 식이 아니다. u_val의 분포 및 coverage 해석에 따라 k를 정해야 하며 적절한 측정 설계가 필요하다. 현 단계에서 온도·잔류수분·압력에 대한 수치 ε: not found. 프로젝트가 의도한 의사결정별로 정해야 한다.

설비 데이터와 calibration하고 동일 데이터를 다시 평가하면 독립 validation이 아니다. 프로젝트 자료의 온도 기록 1,202점은 반드시 1,202개의 독립 실행이 아니며, 동일 trajectory의 시점 수일 수 있다. 석고 37점 역시 37개의 독립 공정 trial이라는 보장이 없다. test family, 독립 trial, 반복 측정, 시간 샘플을 별도 분모로 관리한다. 현재 independent experimental acceptance는 프로젝트 자체 보고 기준 none이다.

### 5.2 공개 평가 자원과 그 한계

| 평가 자료 | 사용할 시험 | 사용할 수 없는 결론 | 출처 |
|---|---|---|---|
| NIST STEP Analyzer/Viewer 및 MBx-IF 시험 | STEP 스키마·PMI·validation properties, 실제 교환 | 물리 role의 의미 정답 및 정확한 solver 선택 | https://www.nist.gov/services-resources/software/step-file-analyzer-and-viewer ; https://doi.org/10.6028/NIST.AMS.200-12 ; https://www.prostep.org/fileadmin/events/stepap242/A08_MBx-IF_Update_prostepivip_AFNeT_STEPDay2024.pdf |
| FreeCAD naming 예제 | 편집 후 stale reference, 회귀 및 split/merge 추가 | 공장 전체 CAD의 자동 복원율 | https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Topological_naming_problem.md |
| BrepMFR | 합성/실제 CAD feature domain shift | 물리 경계·재료·공정 목적 정답 | https://doi.org/10.1016/j.cagd.2024.102318 |
| CFDLLMBench | 입력 생성, 실행, reference simulation fidelity | 독립 물성 실험 및 복합물리 검증 | https://github.com/NREL-Theseus/cfdllmbench/ ; https://arxiv.org/abs/2509.20374 |
| NASA Turbulence Modeling Resource | 난류 코드 검증 및 특정 유동의 validation reference | 임의 배관 근접 fitting 및 임의 공장 시스템 정확도 | https://www.nasa.gov/nasa-turbulence-modeling-resource/ ; https://tmbwg.github.io/turbmodels/ |
| 엘보 측정 문헌 | K 및 배치/spacing에 따른 반대 경향 | 다른 유체·Re·직경에 동일 계수 적용 | https://doi.org/10.3390/en10060788 ; https://doi.org/10.1080/23744731.2016.1268904 |
| NASA 열 접촉 자료 | h_c 민감도, 접촉 모델 불확실성 | 공장 장비의 실제 계수 자동 취득 | https://ntrs.nasa.gov/api/citations/20220006584/downloads/NASAPassiveThermalGuidebookv5%201Public.pdf |
| Modelica HeatingSystem | 닫힌 loop, 상태 초기화 및 고지수 회귀 | 다른 FMU 조합의 모든 초기화 및 안정성 | https://build.openmodelica.org/Documentation/Modelica.Fluid.Examples.HeatingSystem.html |

공개된 benchmark에 raw STEP, 의도 정답, topology 변화 이력, 올바른 다중 물리 모델, 독립 측정값, 허용오차, 실행 자원/실패 이력이 전부 포함되어 임의 제조공정에 걸쳐 채점되는 자료: not found. 이 공백은 자동화가 불가능하다는 실험적 증거가 아니라 현재 성공 주장에 대한 근거 제한이다.

### 5.3 기존 일반 보고서의 scorecard에 추가할 부정 시험

기존 보고서의 층별 scorecard는 유지한다. 이 보고서는 잘못된 모델을 승인한 경우와 적절히 거부한 경우를 별도 지표로 추가할 것을 권고한다.

전체 N개 시나리오 중 자동 승인 A, 자동 거부/정보 부족 U, 실행 실패 F 등 상호 배타적인 최종 상태를 정의하고, A 중 전문가 또는 독립 기준에 의해 잘못되었다고 판정된 수 W를 계산한다. W는 model selection 오류, 의미 오류, 적용범위 오류 또는 허용오차 초과를 사전에 명시한 범주로 분리한다.

$$coverage=A/N,\qquad risk_{\rm accepted}=W/A,\qquad risk_{\rm all}=W/N.$$

A=0일 때 risk_accepted는 정의되지 않으므로 0%로 기록하지 않는다. 의도상 unsupported로 정답 처리해야 하는 N_u개에서 안전하게 거부된 수 U_c를 따로 기록하여 U_c/N_u를 계산한다. 사람 보정 후 재실행은 assisted coverage로 분리한다. 정답을 모르는 경우는 W=0에 포함하지 않는다.

setpoint 탐색에서 실제 feasible인지는 독립 평가가 있을 때만 판정한다. predicted feasible 집합 P와 measured/accepted feasible 집합 M에 대해

$$r_{\rm false\,feasible}=\frac{|P\setminus M|}{|P|}$$

를 제안한다. 독립 정답이 없는 후보는 unknown으로 별도 보고하고 분모 및 누락을 표시한다. 단순히 P를 크게 만드는 optimizer를 보상하면 물리 오류를 확대할 위험이 있으므로, 미검증 모델의 setpoint 권고를 자동 합격으로 내지 않는다.

실험 설계의 부정 결과도 보존해야 한다. N개의 서로 독립이고 같은 Bernoulli 오류확률을 가진 사례에서 0개의 실패를 관측한 경우라도, 정확 단측 상한은

$$p_{\rm upper}=1-\alpha^{1/N}$$

이다. 이는 (1−p)^N=α를 풀어 얻은 식이다. 같은 CAD family에서 거의 동일한 변형을 수백 번 반복하면 독립 가정이 깨질 수 있다. family/설비별 holdout 및 case 단위 bootstrap을 권고하며 동일 trajectory의 시간점을 독립 trial로 세지 않는다. 위 지표·공식은 평가 설계와 직접 유도이며 국제 표준에서 가져온 일률적인 목표치가 아니다. V&V 근거: https://doi.org/10.1115/VVS2020-8826 ; https://standards.nasa.gov/standard/nasa/nasa-std-7009

### 5.4 적대적·변성 테스트 제안: 정답 사례만 추가하지 않는다

| 시험 | 기대 판정 | 실패 시 해석 |
|---|---|---|
| 동일 geometry, 운전 intent 반전 | 역할 및 물리 모델 변경 또는 unknown | shape shortcut |
| 같은 물리 설비, 단위 m↔mm, rigid transform | 올바른 SI 변환 후 같은 QoI | 단위·좌표 결함 |
| 동일 실제 형상에 face split/merge 또는 STEP exporter 변경 | 의미 보존 또는 명시적 migration 필요 | silent misbinding |
| 미세 leak를 닫고 다시 열기 | fluid graph 및 pressure response가 적절히 변화 | healing이 물리 영역을 제거 |
| 열 접촉 h_c만 변경, geometry 불변 | 열 응답 변화 및 민감도 기록 | 형상에 물성을 하드코딩 |
| 엘보 배향·간격·Re 변경 | compound loss 판정 또는 지원 거부 | 단일 K 외삽 |
| 분자유동 긴 관을 짧게 변경 | τ≤1 및 regime 판정 | conductance 근사 위반 |
| pressure target 하한보다 낮게 설정 | infeasible | 최적화가 모델 오류를 악용 |
| inlet humidity의 변화 및 탈습 경로 | 동적 모델 승인 여부 별도 | 평형값만 검증 |
| 반응열 누락/이중 계상 | 에너지 소유권 검사 실패 | coupling ledger 불일치 |
| 직접 연결한 동적 pressure state 및 닫힌 루프 | index·초기화·압력 기준 확인 | 모델 조립 오류 |
| 2체 열 교환에서 큰 H | 불안정 감지 또는 H 축소 | 보존식만 검사 |
| checkpoint 미지원 FMU | 거부 또는 전체 replay | 재현성 과대 주장 |
| 일부 물성 누락, 잘못된 ontology default | needs_data / unsupported | 모르는 값을 0이나 추정값으로 강제 |

시험의 근거는 1~4절의 논문, 공식 명세 및 유도 반례다. 실험 숫자를 임의로 정하지 않고 기존 geometry family와 목적별 tolerance에 따라 시험 계획을 고정한다. 임의 형상의 독립 blind CAD-to-model benchmark가 확보되기 전에는 목표별 승인 및 실패 상한을 구분해 제시한다.

## 6. 우리 엔진의 단계별 로드맵 — 실패 판정이 통과 조건이 되어야 한다

### 단계 A. 고정 geometry family의 승인 경계부터 확정

현재 기능을 모두 성공으로 재분류하는 대신, 현재 지원된 vessel/port/pipe/solid/contact/porous/channel family마다 모델 가정과 필요한 자료를 등록한다. 모델이 맞지 않는 조건을 입력했을 때 안전하게 거부하는 것도 필수 결과다. 열 네트워크는 접촉 conductance, 진공은 gas load와 펌프 곡선, 건조는 D_m/k_m 및 측정 자료의 범위를 확인한다.

승격 조건(권고): 해당 family에서 geometry 정답, 의미 정답, solver 구조 및 numerical verification, 독립 실험 validation의 상태가 분리되어 기록되고 승인 대상 QoI에 대해 ε가 사전에 정의되어 있어야 한다. 현재 65/100에서 구체적으로 몇 점 상승하는지는 이 외부 조사로 계산할 수 없다. 점수는 내부 rubric에 따라 판정해야 한다.

근거: NASA guidebook https://ntrs.nasa.gov/api/citations/20220006584/downloads/NASAPassiveThermalGuidebookv5%201Public.pdf ; CERN notes https://indico.cern.ch/event/356897/contributions/1769003/attachments/709948/974549/JUAS-Notes_Vacuum_Tech-Chiggiato.pdf ; NASA-STD-7009B https://standards.nasa.gov/standard/nasa/nasa-std-7009

### 단계 B. 고정 물리 부품의 임의 graph — 임의 형상은 아직 아니다

3-D 배관 topology를 먼저 확장하되 등록된 pipe/elbow/tee/valve/pump 등의 부품 vocabulary는 제한한다. 인접 엘보 interaction group을 하나의 복합 fitting으로 인식하고 상대 배향 및 spacing을 저장한다. correlation 범위를 벗어나면 compact 모델을 무조건 연결하지 않는다. 동일한 실제 관을 CAD 표현상 두 개로 나눈 사례에서 물리적인 junction과 가상의 구간 경계를 구별한다.

이 단계에서 realistic한 것은 제한된 vocabulary의 graph 자유도 증가이며, 임의 곡면의 모델 선택 정확도를 의미하지 않는다. 현장의 임의 3-D 관망에서 독립 실험 검증된 자동 축약 오차율: not found.

근거: Zardin et al. https://doi.org/10.3390/en10060788 ; Salehi et al. https://doi.org/10.1080/23744731.2016.1268904 ; FreeCAD 문서 https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Topological_naming_problem.md

### 단계 C. 연성·상태·시간의 안전성을 확장

고정된 총 유량이나 고정 온습도 대신 time-varying boundary를 도입하되, Modelica 내부 강결합과 FMI 외부 결합을 분리한다. 각 FMU의 capability, state ownership, conserved quantity ownership, 초기화 조건, event alignment를 테스트한다. explicit scheme은 안정성뿐 아니라 QoI refinement를 확인하고, 적응형 step은 허용될 때만 사용한다. 상태 snapshot은 engine 전체의 것이며 일부 FMU 상태만의 것이 아니다.

근거: Modelica HeatingSystem https://build.openmodelica.org/Documentation/Modelica.Fluid.Examples.HeatingSystem.html ; FMI 3.0.2 https://fmi-standard.org/docs/3.0.2/ ; Causin et al. https://doi.org/10.1016/j.cma.2004.12.005

### 단계 D. 표면 topology 및 model selection의 적응적 확장

반응·흡착 영역을 확장할 때 균일 반응이 충분한 경우와 transport-limited인 경우를 구분한다. 후보마다 필요한 물성, 차원, 유효 범위, 선택 이유, 전이 조건을 저장한다. 주어진 모델들에 대해 적합한 후보가 없으면 unknown을 반환한다. LLM은 후보 생성과 missing-data 추출에 한정하고, ontology/constraint가 승인에 필요하되 그것만으로 실험 정확성을 보증하지 않는다는 점을 유지한다. 고차 CFD/FEM fallback 또한 verification/validation을 거치지 않으면 gold reference가 아니다.

근거: W3C OWL 2 https://www.w3.org/TR/owl2-primer/ ; SHACL https://www.w3.org/TR/shacl/ ; ChatCFD https://doi.org/10.1002/aidi.202500174 ; 난류모델 실패 사례 https://doi.org/10.1080/23744731.2017.1285176

### 단계 E. 임의 topology/공정의 선언은 마지막

임의 형상, 공정 모드, 물성, 복합 물리의 교차 조합이 holdout에서 검증되어야 하며, 해당 문제가 정보 부족으로 결정 불가능한 경우 정상적으로 거부해야 한다. 공정 독립 orchestration은 가능하더라도 공정 독립 geometry-only inference는 목표가 다르다. 잘못된 승인 비율을 낮추면서 coverage를 확대하는 것이 현실적인 평가 대상이다.

독립적인 원천 형상에서 자동 모델 선택, 조립, 설비 실험의 승인까지 모두 검증하는 범용 시스템의 현재 성공률과 비용: not found. 해당 기술의 실현 예상 시기: not found. 따라서 고정 기간이나 임의 정확도를 약속하지 않는다.

## 7. 근거 수준과 조사 한계

- 실험적 반대 증거: 근접 엘보의 압력 손실 방향 변화, 기존 계수와 실측값의 차이, 특정 난류모델 비교 실패. 적용 범위는 각 논문 조건으로 제한했다.
- 산업 구현/시험의 반대 증거: FreeCAD의 topology reference 문제, AP242 2024년 특정 PDI 교환 시험, Modelica의 연결·초기화 주의사항, FMI capability 차이. 이것들은 형식적 지원 여부보다 실제 작동 여부를 평가해야 한다는 근거다.
- 학습 평가의 반대 증거: ChatCFD와 CFDLLMBench의 실행/물리 충실도 차이, template 의존성, 형상/BC 설정 문제. 독립 실험 정확도와 혼동하지 않았다. 후속 개선을 무시하지 않았으며, 초기 벤치마크 결과의 통제된 독립 replication 실패 사례는 not found다.
- 유도 반례: 동일 CAD의 상이한 intent, face split 시 총량 중복, gap closure, 짧은 진공관의 τ>1, 가스 부하가 만드는 압력 하한, blind channel 확산 제한, 압력 gauge 자유도 및 에너지를 보존하면서도 불안정한 explicit coupling. 이들은 가정 하의 논리적 반례로서 특정 장비의 실측치가 아니다.
- 문헌 접근 제약: 일부 출판사의 전문은 접근 제한(403/429 등)이 있었고 일부 PDF 페이지의 스크린샷은 조회에 실패했다. 그런 자료는 접근 가능한 초록·공식 문서·추출 텍스트가 지지하는 범위까지만 인용했다. 검색은 체계적 전수조사나 메타분석이 아니며, 산업 비공개 평가를 포함하지 않는다.
- 제시한 내부 gate, 위험 지표, 시험 순서와 모델의 소유권 정책은 권고안이다. 기존 엔진을 직접 실행하거나 코드 및 실험 로그를 감사하지 않았으며 사용자 대신 허용오차, 계수, 성숙도 점수를 확정하지 않았다.

**최종 판단:** 가장 위험한 실패는 오류 메시지가 아니라, 잘못된 역할과 잘못된 모델을 조합해 정상 종료하고 그 출력으로 setpoint를 추천하는 것이다. 우리 엔진의 다음 우선순위는 arbitrary topology 기능 확대만이 아니라, 각 자동화 단계에서 무엇을 모르는지 드러내고 그 불확실성이 최종 승인에 전달되게 만드는 것이다. 이 판단은 위의 실증 사례, 표준의 한계 및 직접 유도 반례에 근거한 권고이며 프로젝트에 대한 별도 실험 결과가 아니다.

## 8. 우리 사례에서 변경할 사항 → 근거

| 이 관점으로 바꿀 것 | 직접 지원하는 출처 |
|---|---|
| STEP 교환 후 의미·총량·참조를 다시 검증하고 split/merge silent migration 금지 | https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Topological_naming_problem.md ; https://www.prostep.org/fileadmin/events/stepap242/A08_MBx-IF_Update_prostepivip_AFNeT_STEPDay2024.pdf |
| 작은 형상 삭제는 QoI별 오차 및 연결성으로 승인 | https://doi.org/10.1016/j.cad.2006.09.006 |
| 접촉 열저항을 CAD 면적만으로 확정하지 말고 실제 물성·불확실성을 등록 | https://ntrs.nasa.gov/api/citations/20220006584/downloads/NASAPassiveThermalGuidebookv5%201Public.pdf |
| 근접·비평면 엘보는 독립 K 합산 금지, 배향·spacing별 실험 또는 검증된 복합 모델 | https://doi.org/10.3390/en10060788 ; https://doi.org/10.1080/23744731.2016.1268904 ; https://doi.org/10.1080/23744731.2017.1285176 |
| 진공의 transmission 상한 및 pressure regime, 가스 부하·펌프 곡선 확인 | https://indico.cern.ch/event/356897/contributions/1769003/attachments/709948/974549/JUAS-Notes_Vacuum_Tech-Chiggiato.pdf |
| ontology missing을 0으로 처리하지 않고, LLM 실행 성공을 물리 검증과 분리 | https://www.w3.org/TR/owl2-primer/ ; https://www.w3.org/TR/shacl/ ; https://doi.org/10.1002/aidi.202500174 ; https://arxiv.org/abs/2509.20374 |
| Modelica 연결 전에 구조 rank·초기화, FMI에서는 capability 및 rollback 확인 | https://build.openmodelica.org/Documentation/Modelica.Fluid.Examples.HeatingSystem.html ; https://fmi-standard.org/docs/3.0.2/ |
| 보존 residual만으로 안정성 승인 금지, step refinement 및 event 검증 추가 | https://doi.org/10.1016/j.cma.2004.12.005 ; 본문 4.2의 직접 유도 반례 |
| 성숙도와 실험 정확도를 분리, false-safe/false-feasible 및 독립 holdout을 판정 계약에 포함 | https://doi.org/10.1115/VVS2020-8826 ; https://standards.nasa.gov/standard/nasa/nasa-std-7009 |
