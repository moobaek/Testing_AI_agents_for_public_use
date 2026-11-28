---
id: P03-webgpt-adjacent
question_id: P03
domain: common-engine
source: webgpt-adjacent
title: CAD 형상에서 물리 모델 고르기 · 복합물리 자동 구성 — 지금 어디까지 가능한가
origin: 공통 엔진 평가표 — CAD·위상 의미 6 · 모델 선택 6 · 자동 복합물리 구성 6
---
# P03 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# CAD에서 시스템 수준 물리 모델로: 이웃 산업의 자동화 실증, 2021–2026년 진전과 공통 물리 엔진으로의 이전

조사 기준일: 2026-11-29. 기존 종합 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P03/webgpt.md

## 0. 조사 범위와 판정 방식

기존 P03 원문을 GitHub에서 읽었다. 기존 보고서가 이미 STEP AP242/AP209, SysML v2, persistent naming의 일반론, BRepNet, OntoCAPE, PSO, Modelica/FMI/SSP, 고전 열·유체·진공식과 ECCO를 정리하므로 본 보고서는 이를 다시 설명하는 대신 건축·HVAC, 의료 혈류, 상수도, 반도체 패키지 열설계, 화학공정, 과학계산 컴파일러, 다중충실도 최적화와 제어·통계의 대응 문제를 조사한다. 표준은 이들 분야의 구현과 연결되는 부분만 재인용한다.

판정 구분:
- **확립/실증:** 명시한 입력, 출력, 시험 조건과 출처가 있는 결과. 개별 연구의 자기 보고 결과를 독립 재현으로 격상하지 않는다.
- **관행/지원 기능:** 공식 매뉴얼 또는 업계 구현으로 확인되지만 일반 정확도 보장은 없는 기능.
- **연구 단계:** 특정 벤치마크의 방법, 아직 타 도메인 외삽을 확인하지 않은 결과.
- **이전 권고:** 아래 연구로부터 유도한 우리 엔진의 설계안. 실제 구현 또는 검증을 완료했다는 뜻이 아니다.
- **not found:** 이번 검색에서 해당 조건의 수치, 데이터 또는 근거를 확인하지 못했다. 존재하지 않는다는 단정이 아니다.

내부 전제: 우리 엔진은 SolidCraft/STEP → 영역·면 역할 → 물리 선택 → 조립 → 제약 만족 후보 탐색 → 중간 상태 저장·복구 경로를 갖고 있다. 내부 평가 65/100, 측정 환류·불확실성 4/10, 독립 실험 정확도 채택 0건은 프로젝트 제공 값이다. 이미 실행 가능한 물리와 미검증 예측 정확도는 구별한다. 프로젝트 내부 자료 및 이번 사용자 제공 조건을 전제로 했으며 내부 소스코드나 실제 설비를 실행·감사한 것은 아니다.

검색은 논문 발행처, 대학 저장소, 저자 공개 원고, 공공기관 및 표준·프로젝트 공식 문서를 중심으로 수행했다. 일부 Wiley/Elsevier/RSC/PMC 원문은 직접 열기에서 403 또는 CAPTCHA가 발생하여 접근 가능한 저자 원고·기관 메타데이터와 검색에서 제공된 원문 발췌로 보완했다. 본문 표와 시험조건을 확인하지 못한 수치는 초록 수준으로 표시하거나 not found로 남긴다. 전수 체계적 문헌고찰이나 모든 소프트웨어의 직접 실행 검증은 아니다.

## 1. 핵심 결론: 형상을 해석하는 엔진보다, 해석 가능한 중간 표현을 컴파일하는 엔진

이웃 분야의 진전이 시사하는 것은 완전히 새 물리법칙을 CAD에서 알아내는 것보다, **도메인의 의미가 있는 그래프를 먼저 만들고, 필요한 충실도의 모델을 생성·검증·승격하는 자동화**다. 의료 분야는 실제 환자에서 만든 복잡한 3-D 혈관을 0-D/1-D 네트워크로 바꾸고 72개 모델로 비교했고, 건축 분야는 IFC에서 Modelica와 EnergyPlus 모델을 각각 만들며, 화학공정은 전문가가 텍스트를 다르게 해석한다는 점까지 그래프 벤치마크로 다룬다. 각 연구의 모델 경계와 성과는 상이하다. 근거: Pfaller et al. (2022), https://doi.org/10.1002/cnm.3639 ; Jansen et al. (2025), https://doi.org/10.1016/j.autcon.2025.106427 ; Laub et al. (2026), https://doi.org/10.1039/D6DD00060F .

이들을 우리 시스템에 합치면 다음의 5개 층으로 정리할 수 있다(설계 권고).

1. CAD/STEP와 외부 공정 정보에서 **물리 역할과 연결성의 중간 표현(IR)**을 생성한다.
2. 역할이 같은 부분을 목적에 맞게 병합하거나 보존하고, 입력·출력 포트의 물리량과 단위를 확정한다.
3. 규칙과 적용범위로 후보 모델을 좁히고, 빠른 저차 모델 및 국소 고충실도 모델을 각각 생성한다.
4. 전체 방정식을 컴파일하거나 포트 단위로 결합하며, 연결 제약과 수치 안정성을 검사한다.
5. 독립 실험·고충실도 기준해·운전 데이터의 서로 다른 증거를 축적하고 모델의 사용 허용 범위를 갱신한다.

핵심 연구 순서 변경: **임의 형상 지원 개수 증가보다, 이미 지원하는 형상에서 모델의 자동 생성 오차를 측정하고, 새 연결 형상에 대해 자동 거부/승격하는 증거 체계를 먼저 구축**하는 편이 현재 가장 약한 4/10 항목을 직접 개선한다. 이 권고의 근거는 아래 혈류 ROM, 전자 열 네트워크, 구조적 식별성, 다중충실도 모델 관리 연구다.

### 1.1 증거 지도

| 이웃 분야 / 대표 출처 | 해당 연구에서 문서화된 성과 | 결과가 의미하지 않는 것 | 우리 적용 |
|---|---|---|---|
| 의료 혈류, Pfaller et al., 2022, International Journal for Numerical Methods in Biomedical Engineering | 72개 혈관; 말단 출구 평균 상대 오차가 주로 1–10%; 0-D 실행시간이 1-D의 약 1/3 | 실제 환자 예측 정확도 90–99% 또는 임의 산업 배관 정확도 | 3-D→중심선→그래프→0-D/1-D 자동화의 기준선. https://doi.org/10.1002/cnm.3639 |
| 건축, Jansen et al., 2025, Automation in Construction 179, 106427 | 비주거 건물 사례에서 BIM으로부터 해석 결과까지 1시간 미만; Modelica/TEASER와 EnergyPlus 플러그인 | 모든 IFC 모델·HVAC의 자동 변환 및 실측 정확도 보장 | 공통 IR, 데이터 보강, 서로 다른 충실도 출력기. https://doi.org/10.1016/j.autcon.2025.106427 |
| 전자 패키지, Touati et al., 2024, IEEE Access | FEM에 맞춘 경계조건 의존 열 네트워크. 초록의 0.5°C와 결론의 0.5–1°C 차이는 검증 유보 | 실물 패키지 독립 실험의 보편 오차 | 접촉·경계조건 변화에 따른 네트워크 계수 학습. https://doi.org/10.1109/ACCESS.2024.3396373 |
| 화학공정, Laub et al., 2026, Digital Discovery 5, 2937–2951 | 30개 공정, 50명 전문가, 101개 전문가 흐름도; 텍스트→그래프→Aspen Plus | 임의 CAD에서 물리모델의 유일한 정답 발견 | 다중 정답 그래프와 결손 입력 처리. https://doi.org/10.1039/D6DD00060F |
| CAE 에이전트, Fan·Hu et al., 2026, AI Discovery, 2(3), e202500174 | 315개 OpenFOAM 사례, 실행 성공 82.1%, 물리 충실성 68.12% | 임의 공정 예측·독립 실험 성공률 | 실행률과 물리 타당률 분리. https://doi.org/10.1002/aidi.202500174 |
| 생물학 모델 추론, Rey Barreiro & Villaverde, 2023, Bioinformatics | 21개 모델의 25개 시험에서 13개 도구 비교 | 모든 조립 DAE의 자동 식별성 판정 | 센서·계수 식별성 사전 검사. https://doi.org/10.1093/bioinformatics/btad065 |
| 결합 수치계산, Kotarsky & Birken, 2025, International Journal for Numerical Methods in Engineering | 열전달·유체구조연성에서 적응 다중 시간격자 quasi-Newton 반복 | 임의 FMU에 대한 무조건 수렴 | 롤백·결합 잔차·다중 시간척도 설계. https://doi.org/10.1002/nme.70063 |

위 수치를 서로 비교해 제품 순위를 매기면 안 된다. 분모, 출력량, 비교 기준, 기하 입력 수준이 다르다.

## 2. 건축·플랜트·CAD: Simulation intent를 별도의 데이터 자산으로 다루기

### 2.1 BIM → 다중 시뮬레이터: bim2sim

David Jansen, Veronika Richter, Laura Maier, Jérôme Frisch, Christoph van Treeck, Dirk Müller (2025), “Open-source framework for automated generation of building energy performance simulation models and beyond from BIM Data”, Automation in Construction 179, 106427. 발행처 https://doi.org/10.1016/j.autcon.2025.106427 ; RWTH 공개본 https://publications.rwth-aachen.de/record/1017973/ .

IFC라는 의미 있는 데이터 모델을 읽는 Python 플러그인 구조에서, TEASER/Modelica와 EnergyPlus라는 서로 다른 해석 출력기를 제공한 사례다. 논문이 보고한 비주거 건물에서 결과 생성까지 1시간 미만이었다. 형상 처리와 재료 대응은 후속 과제로 명시되어 있다. 선행 Jansen et al. (2021), Building Simulation 2021, pp.1244–1245, https://doi.org/10.26868/25222708.2021.30228 는 BIM 품질과 HVAC 표현의 누락 때문에 데이터 보강을 거쳐 반자동으로 만드는 방향을 설명했다. 두 결과를 연결하면 2021년의 데이터 결손 문제와 2025년 플러그인 기반 구현의 진전을 볼 수 있다. 동일 건물의 전후 시간 비교 실험으로 해석해서는 안 된다.

**이전 권고:** geometry parser와 Modelica exporter 사이에 공통 중간 객체를 두어야 한다. 모델 생성기가 원본 B-rep을 매번 탐색하지 않도록 다음을 보존한다.

| IR 객체 | 최소 정보 | 누락 시 처리 |
|---|---|---|
| 공간/체적 | volume [m³], material/medium, 초기 상태, CAD lineage | 물질·초기상태 누락을 unresolved로 |
| 면/인터페이스 | 면적 [m²], 법선, 양쪽 region ID, 역할, 접촉/개방 조건 | 닫힘 여부 또는 접촉 역할을 명시적으로 질의/승인 |
| 유체 연결 | 양쪽 port, 단면 [m²], 중심선 [m], 유동 방향이 아니라 연결 방향 | 방향·매질·연결성 불일치 차단 |
| 설비/제어 | 펌프·히터·밸브 등의 기능, 작동 상태, 곡선, 제어·경계 시계열 | 데이터 없는 모델 계수 임의 대입 금지 |
| 해석 요청 | 관심 물리량(QoI), 허용오차, 시간 범위, 허용 계산비용 | 예측 승인에 필요한 요구가 없으면 탐색 결과로만 제공 |

이 표는 BIM 연구의 복제가 아니라 프로젝트에 맞춘 데이터 계약 제안이다. 출처: 위 bim2sim 논문 및 https://docs.brickschema.org/ .

2023년에는 공통 데이터 환경을 이용해 상세 HVAC Modelica 모델을 생성하고 정상·고장 운전을 비교하는 사례도 발표되었다. 논문: “Coupling BIM and detailed modelica simulations of HVAC systems in a common data environment”, Journal of Building Performance Simulation, 온라인 2023-10-30, pp.306–321, https://doi.org/10.1080/19401493.2023.2271441 . 전체 저자 목록과 실측 비교 정확도는 이번 확보 자료에서 not found. 우리에게 의미 있는 점은 파일 하나의 형상이 아니라 운전 정보와 설비 연결을 함께 사용하는 경로다.

### 2.2 플랜트: DEXPI 및 Brick에서 빌릴 것은 역할별 그래프 검증

Goldstein, Schulze Balhorn, Alimin, Schweidtmann (2025), “pyDEXPI: A Python framework for piping and instrumentation diagrams (P&IDs) using the DEXPI information model”, ESCAPE35 / Systems and Control Transactions, https://doi.org/10.69997/sct.139043 . TU Delft 프로젝트 문서: https://www.pi-research.org/research/software/pydexpi/ ; 코드 https://github.com/process-intelligence-research/pyDEXPI .

DEXPI 기반 P&ID를 객체와 NetworkX 그래프로 다루는 구현이다. 공식 프로젝트 문서에는 스키마 검증, 연결성 분석, 합성 P&ID 생성 기능이 있다. Alimin et al. (2025), “Talking like Piping and Instrumentation Diagrams (P&IDs)”, ESCAPE35, Systems and Control Transactions 4, pp.1676–1681, https://www.pi-research.org/publication/e-015-alimin-et-al-2025-escape/ 는 이 그래프에 LLM graph-RAG를 연결했다. 이것은 설계 문서 조회·해석 지원의 증거이지 유체·반응모델의 검증 정확도에 대한 증거가 아니다. 자동 물리모델 선택의 정량적 오류율: not found.

건물의 Brick Ontology는 설비, 공간, 센서·제어 관계를 표현하며, brickschema는 SHACL 제약으로 RDF 그래프를 검사하는 기능을 제공한다. 공식 문서 https://docs.brickschema.org/ 및 https://brickschema.readthedocs.io/en/latest/validate.html . 표준 데이터 모형과 강제 검증 규칙을 분리하는 방식이 우리에게 중요하다.

**권고:** 우리 TBox(물리·설비 개념), RBox(포트·접촉·포함·경계 관계), ABox(현재 CAD 및 공정 실체)에 대해 다음 제약을 별도로 기계 검사한다.

- 각 열린 경계에는 외부 환경/설비 또는 연결 상대가 있어야 한다.
- 유체 포트는 매질, 질량유량·압력·엔탈피의 인터페이스 계약을 가진다.
- 반응면에는 기체/액체 접촉 영역과 화학종·반응식·열원 부호가 연결된다.
- 같은 물리 저장량을 복수 솔버가 동시에 소유하지 않는다.
- 알려지지 않은 관계는 false로 간주하지 않고 missing/ambiguous로 기록한다.

SHACL 통과가 방정식의 존재, 수렴 또는 물리 정확도를 보장하는 것은 아니다. 그래프 검사와 수치 검사는 독립 gate다. 근거: Brick 검증 문서 https://brickschema.readthedocs.io/en/latest/validate.html 및 Modelica 구조 변환의 대응 사례 https://docs.sciml.ai/ModelingToolkit/stable/internals/structural_transformation/ .

### 2.3 형상 수정의 의미 보존: FreeCAD가 보여 준 실패를 드러내는 설계

FreeCAD 1.0 공식 발표(2024-11-19)는 위상 이름 문제가 완화된 새 구현을 발표했다. 자체 문서는 이를 전부 자동 해결하는 기능으로 보지 않고, 오류 표시·후보 수정안·신뢰도가 높은 자동 수정이라는 단계로 설명한다. https://blog.freecad.org/2024/11/19/freecad-version-1-0-released/ ; https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Topological_naming_problem.md .

우리 엔진의 설계 권고: face ID가 유지되는가보다 **역할이 잘못된 면으로 조용히 이동하지 않는가**를 중요시한다. 원본 면의 분할·병합·삭제·신규 생성을 edit event로 저장하고, 역할에 따라 전파 정책을 구분한다. 예를 들어 기존 반응면을 둘로 나눈다면 영역 역할을 양쪽에 복제할 수 있지만, 펌프 포트가 둘로 갈라지면 독립 설비 연결인지 다시 지정해야 한다. 형상 일치도가 높더라도 다른 기능으로 바뀌었다면 거부해야 한다. 실제 FreeCAD의 모든 작업에 대한 성공률이나 raw STEP 수정 전후 물리 역할 정확도: not found. 참고: 위 FreeCAD 자체 문서.

### 2.4 표준의 연결은 새 분류표보다 검증 가능한 계약으로

기존 종합 보고서에서 정리한 규격을 다시 설명하지 않고 다음 연결만 권고한다.

| 표준/계층 | 이웃 분야에서 관찰한 대응 | 우리 설계에서 쓸 범위 |
|---|---|---|
| STEP AP242, ISO 10303-242:2025 Ed.4 | BIM IFC처럼 원본 형상·제품구조·속성의 출처 | 형상 및 원본 식별자와 역할 연결. https://www.iso.org/standard/84300.html |
| STEP AP209, ISO 10303-209:2014 Ed.2 | 해석 엔티티의 CAD 추적성 | 해석 영역·메시·결과의 원본 대응. https://www.iso.org/standard/59780.html ; https://www.ap209.org/introduction.html |
| MBx-IF Persistent IDs | FreeCAD edit history와 보완 관계 | 전송 ID와 의미 역할 ID를 분리. https://www.mbx-if.org/home/cax/recpractices/ |
| SysML v2 2.0 | 플랜트 기능·요구·운전 모드처럼 물리 구조 이외의 정보 | QoI, 제약, 사용 목적과 시스템 의도. https://www.omg.org/spec/SysML/2.0 |
| FMI 3.0.2 / SSP 2.0.1 | BOPTEST의 실행 API, 여러 솔버 결합 | 실행 모델/포트와 시스템 배선, 파라미터 패키지. https://fmi-standard.org/docs/3.0.2/ ; https://ssp-standard.org/docs/2.0.1/ |
| DEXPI / Brick | 기능적 설비와 연결 그래프, 데이터 검증 | 공정 프로필에서 불러오는 의미 보강 계약. https://www.pi-research.org/research/software/pydexpi/ ; https://docs.brickschema.org/ |

표준 사이의 자동 무손실 변환률, AP242→AP209→SysML→SSP의 임의 산업 CAD round-trip 실험 결과: not found. 모두 채택하기보다 공통 IR을 먼저 고정하고 exporter/importer를 필요한 경우에 추가하는 것이 권고다.

## 3. 의료 혈류: 3-D에서 자동 0-D/1-D 모델 생성의 가장 직접적인 선례

### 3.1 Pfaller 등의 방법과 결과

Martin R. Pfaller, Jonathan Pham, Aekaansh Verma, Luca Pegolotti, Nathan M. Wilson, David W. Parker, Weiguang Yang, Alison L. Marsden (2022), “Automated generation of 0D and 1D reduced-order models of patient-specific blood flow”, International Journal for Numerical Methods in Biomedical Engineering 38(10), e3639. https://doi.org/10.1002/cnm.3639 ; 원문 공개 https://arxiv.org/abs/2111.04878 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9561079/ .

핵심은 혈관 내강의 3-D 형상을 중심선과 단면의 네트워크로 바꿔 분기 및 협착을 식별하고 0-D/1-D 모델을 구성하는 것이다. 3-D 수치해의 사전 학습 없이 모델을 생성하며 SimVascular에 공개 구현했다. 단, 비교 실행에는 유입 파형과 환자별 출구 경계조건이 필요하다. 즉 형상만으로 물리 및 경계조건 전부를 알아낸다는 뜻이 아니다.

| 결과 항목 | 수치와 조건 |
|---|---|
| 공개 비교 집합 | 환자별 혈관 72개, rigid-wall 3-D CFD 기준해 |
| 말단 출구의 유량·압력 평균 상대 근사오차 | 대체로 1–10%, 양쪽 밖의 예외 존재 |
| 상대 실행시간 | 0-D가 1-D의 약 1/3 |
| 불리한 형상 | 연속 분기와 분기부 협착에서 근사오차 증가 사례 |
| 비교 대상 | 유량·압력 파형 및 단면 평균량, 국소 벽전단응력의 자동 검증 아님 |
| 실험 독립성 | 주 비교는 계산 모델 대 계산 모델, 모든 72개 독립 실측 오차 아님 |

출처: 위 논문 초록, 결과 및 토론. 데이터: https://vascularmodel.com/ ; 프로젝트 https://simvascular.github.io/docsROMSimulation.html .

### 3.2 형상에서 계수로 연결하는 방법

아래는 동일 분야의 R-L-C 네트워크 개념을 우리 배관에 설명하기 위한 이상화된 SI 식이다. 강체, 직선 원형 단면, 비압축성 Newtonian 완전발달 층류의 경우:

$$
R_h=\frac{8\mu L}{\pi r^4},\qquad L_h=\frac{\rho L}{A},\qquad
\Delta p=R_h Q+L_h\frac{dQ}{dt}.
$$

여기서 $R_h$는 유동 저항 [Pa·s/m³], $L_h$는 유체 관성 계수 [Pa·s²/m³], $\mu$는 점성계수 [Pa·s], $L,r$은 길이·반경 [m], $\rho$는 밀도 [kg/m³], $A=\pi r^2$는 단면적 [m²], $Q$는 체적유량 [m³/s], $\Delta p$는 압력차 [Pa]. 압력 저장 성분이 필요한 경우 $C_h=dV/dp$ [m³/Pa]를 별도로 정의한다.

가변 단면의 층류 저항을 국소 완전발달 근사로 적분하면

$$
R_h \simeq \frac{8\mu}{\pi}\int_0^L r(s)^{-4}\,ds.
$$

이는 단면이 급격히 변하지 않는다는 가정 아래의 유도식이지 급격한 협착·분기 손실의 보편 모델이 아니다. 반경 오차가 저항에 증폭되는 국소 민감도 $\partial\ln R_h/\partial\ln r=-4$는 위 식에서 직접 계산된다. CAD 반경이나 단면 추출 정확도를 제곱·네제곱 관계에 맞춰 평가해야 하는 이유다. 근거: Pfaller et al., 2022, 저차 혈류 모델 방정식 https://arxiv.org/abs/2111.04878 ; EPA EPANET 2.2 매뉴얼, Ch.3,12 https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P10113EM.TXT .

**원문 계수 조건:** Pfaller 등의 rigid-wall 근사에 사용된 1-D 재료 모델의 $k_1=k_3=1000$ kPa, $k_2=-20$/cm와 0-D 강성 $k_0=100$ kPa는 그 혈관 실험의 설정이다. 논문은 면적 변화가 2% 미만이 되도록 설정했다고 설명한다. 이 값은 산업 강관·유연 호스·습윤 공정용 계수 범위가 아니다. 산업용 인접 굴곡, 압축성 가스, 변화하는 물성에 대한 전이 계수 범위 및 보편적 오차: not found. 출처: 원문 Results https://pmc.ncbi.nlm.nih.gov/articles/PMC9561079/ .

### 3.3 우리 arbitrary 3-D pipe에 직접 적용할 구조

설계 권고:

- fluid volume을 입력으로 중심선/단면 프로파일을 구성하고, endpoint, junction, diameter transition을 각각 추출한다.
- 중심선 길이뿐 아니라 단면적, 방향 변화, 직경 변화, 분기 인접성과 연결 포트를 별개 데이터로 보존한다.
- 긴 직관은 1-D 요소, 잘 검증된 분기·굽힘은 compact element, 불확실한 인접 굴곡/분기는 compound component로 묶어 국소 3-D 해석 또는 실험의 대상이 되게 한다.
- 관심량이 압력·유량이면 네트워크가 적합할 수 있지만 벽전단·국소 온도·혼합이 목적이면 별도 공간해상도 필요성을 평가한다.
- 부적합 형상을 못 찾은 것을 성공으로 세지 않는다. 정상 직관, 분기와 교차하지만 연결되지 않은 관, 막힌 채널, 곡률 변화, 근접 엘보, 방향 반전 조건을 각각 분리한다.

이전 가능한 것은 그래프 추출·자동 저차 모델 생성·계산 결과 비교 방법이다. 혈액의 탄성, 점성·출구 Windkessel 파라미터, 의료 QoI 오차는 전용이므로 이전 불가. 근거: Pfaller et al. https://doi.org/10.1002/cnm.3639 .

## 4. 상수도·가스 네트워크: 정상상태 그래프를 운전 상태와 시간에 따라 다시 계산

상수도 분야의 확립된 참고 구현은 EPA, Rossman, Woo, Tryby, Shang, Janke, Haxton, EPANET 2.2 User Manual (2020), EPA/600/R-20/133, Ch.3.1,3.3,12.1, https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P10113EM.TXT . 2021–2026년 사례를 해석하기 위한 기반으로만 인용한다.

EPANET은 포트 연결, 직경, 길이, 거칠기, 밸브 상태, 저장조/탱크, 수요 패턴이 정의된 그래프를 사용한다. 시간 패턴과 탱크 저장량을 갱신하며 노드와 링크의 수지·손실 방정식을 함께 푼다. 사용자의 입력을 그대로 강제하는 수요 구동 모델과, 공급 부족 시 실제 수요가 압력에 의존하는 모델을 구별한다. 이 차이는 고정 총유량으로만 검증했던 우리의 재순환 루프를 발전시킬 때 중요하다. 출처: EPANET 2.2 Ch.3.3, 위 URL.

그래프의 방향을 임의 선택한 접속 행렬 $B\in\{-1,0,1\}^{n\times m}$에서 노드 수지를 다음과 같이 쓸 수 있다(우리 구현용 표기).

$$
B Q+s-d=\dot V,\qquad
\Delta p_e=p_{i(e)}-p_{j(e)}.
$$

$Q$는 각 링크 유량, $s,d$는 노드별 공급·수요 [m³/s], $V$는 저장 체적 [m³], $B$는 유입 양·유출 음 부호를 갖는 무차원 행렬이다. 정상 접속점이면 $\dot V=0$. 압축성 기체는 체적유량의 단순 보존이 아니라 $\dot m$ [kg/s] 및 상태방정식과 에너지 수지로 바꿔야 한다. $p_i$는 압력 [Pa]; 높이차가 있는 비압축성 모델은 $p+\rho gz$ 등 일관된 위치수두를 포함한다. 출처 및 모델 근거: EPANET 2.2 Ch.3,12, https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P10113EM.TXT .

압력 구동 수요의 예를 SI 압력 변수로 정리하면

$$
d(p)=
\begin{cases}
0 & p\le p_{\min},\\
d_{\rm req}[(p-p_{\min})/(p_{\rm req}-p_{\min})]^\gamma & p_{\min}<p<p_{\rm req},\\
d_{\rm req} & p\ge p_{\rm req}.
\end{cases}
$$

$p_{\rm req}>p_{\min}$, 두 값은 동일 기준의 압력 [Pa], $d$는 체적유량 [m³/s], $\gamma$는 무차원. EPANET 매뉴얼 Ch.8의 pressure exponent 기본/권장 표준값은 0.5이다. 이는 상수도 수요 모델의 매개변수이며 공장 압력 제어나 진공 펌프에 임의 전용할 숫자가 아니다. 출처: https://epanet-manual.readthedocs.io/en/latest/8_analyzing_network.html .

**이전 권고:** 유량 고정 실험과 압력·펌프곡선 구동 실험을 나누고, 밸브 전환 및 공급 변화를 별도의 이벤트로 모델링한다. EPANET의 extended period simulation은 정상상태 수리 모델의 반복 해법이므로 압력파·기체 압축성·열전달의 과도 모델을 대체하지 않는다. 시간해상도는 우리 공정 시간척도에서 새로 검증한다. 임의 3-D 엘보 네트워크와 시간변화 공급의 실험 오차, 공급 부족 시 우리 장비의 압력-유량 곡선: not found.

## 5. 전자 패키지와 가속기 진공: 형상에서 얻은 저차계수는 경계조건에 따라 검증해야 한다

### 5.1 반도체 패키지의 경계조건 대응 열 네트워크

Djallel Eddine Touati, Aziz Oukaira, Ahmad Hassan, Mohamed Ali, Yvon Savaria, Ahmed Lakhssassi (2024), “Thermal Analysis of System in Package Considering Boundary Conditions for Long-Term Reliability Studies”, IEEE Access, https://doi.org/10.1109/ACCESS.2024.3396373 ; 대학 공개본 https://publications.polymtl.ca/58534/ .

SiP의 접합부·층간 열응답을 다루기 위해 FEM과 곡선맞춤으로 Foster 계열 네트워크를 구성하고 계수가 경계조건에 의존하도록 한 연구다. 초록은 제안 모델과 FEA의 온도차가 0.5°C 이내이며, 경계나 계면 요소를 무시할 때 최대 14.5°C 차이가 나타난다고 보고한다. 다만 같은 대학 공개 논문 파일의 검색 발췌에 나타난 결론은 최대 1°C, 최소 0.5°C라고 되어 있다. https://publications.polymtl.ca/58534/1/2024_Touati_Thermal_Analysis_System_Package_Boundary.pdf . 두 표현이 동일 조건인지 표별로 대조하지 못했으므로 0.5°C를 보장 오차로 쓰지 않는다. 비교 기준은 FEM이며 독립 설비 실험 정확도와는 다르다.

전자 열모델의 실무적 전통은 JEDEC JESD15-4(2008), DELPHI Compact Thermal Model Guideline에 나타난다. 표준 원문 전체는 이번에 확보하지 못했다. 범위 정보 https://standards.globalspec.com/std/1146524 . 전자 부품의 경계조건 독립 저차모델 생성·훈련 조건과 독립 평가 조건 분리 방법은 리뷰 https://doi.org/10.1080/01457630701673188 에 설명되어 있다. 이 문헌은 2021–2026 이전의 배경으로만 사용한다. 모든 경계조건에서의 보편 오차 상한이 아닌, 지정한 경계조건 집합에 대한 근사라는 점이 핵심이다.

우리 열 네트워크를 위한 상태공간 표현(권고, 물리적 RC 네트워크의 일반 형태):

$$
C(\theta)\dot{\mathbf T}=-G(\theta)\mathbf T+B\mathbf u+\mathbf q,\qquad
\mathbf y=L_o\mathbf T.
$$

$\mathbf T$는 노드 온도 [K], $C$는 대각 열용량 행렬 [J/K], $G$는 열전도·접촉·대류 등을 표현하는 conductance 행렬 [W/K], $\mathbf q$는 내부 열원 [W], $B\mathbf u$는 외부 경계로부터 유입되는 열률 [W], $L_o$는 관심 온도 출력 행렬, $\theta$는 접촉·물성·경계 조건. 온도 의존 물성 또는 복사·상변화에서 $C,G$는 비선형 또는 시간 의존일 수 있다.

경계 자극에 대해 열응답을 훈련하고 서로 다른 자극에서 검증하는 목적함수의 한 예는 다음과 같다(본 보고서의 제안).

$$
\min_{\theta\in\Theta}\sum_{c\in \mathcal D_{\rm train}}
\sum_{k=1}^{N_c}\sum_{j=1}^{n_y}
w_{c,k,j}\left(\frac{y^{ROM}_{c,k,j}-y^{ref}_{c,k,j}}{s_j}\right)^2,
$$

$s_j$는 물리량별 사전 스케일 [K, W 등], $w$는 무차원 가중치, $N_c$는 조건별 시간 표본 수, $n_y$는 출력 수, $\Theta$는 계수의 물리 허용 집합. $C_i>0$ [J/K], 수동 전도 $G_{ij}^{edge}\ge0$ [W/K]를 제약으로 넣고, 다른 경계 조건을 시험 집합으로 격리한다. 근거와 착안: Touati et al., https://doi.org/10.1109/ACCESS.2024.3396373 ; 전자 compact modeling 절차 https://doi.org/10.1080/01457630701673188 .

**이전/비이전:** 열원 여러 개, 접촉층, 임의 표면에서의 경계 변화 시험은 이전 가능. Foster 회로의 내부 상태를 실제 공간 온도 노드로 해석하거나, 어느 연결에서나 직렬 연결해도 동일하다고 가정하는 것은 금지할 것을 권고한다. 공장 재료의 $k(T)$ [W/(m·K)], $\rho$ [kg/m³], $c_p(T)$ [J/(kg·K)], 접촉 conductance [W/(m²·K)]의 범용 계수 범위는 not found. 우리 소재별 공급사/독립 측정이 필요하다.

### 5.2 진공: 복잡한 형상을 저차 conductance 요소로 만들 수 있는 별도 물리 도구

2021–2026년에 발표된 임의 CAD에서 진공 conductance graph를 자동 생성하여 독립 실험까지 비교한 공개 사례: not found. 그러나 인접 분야의 실제 설비 사례에서 직접 차용할 구성은 있다.

M. Arenz et al., KATRIN Collaboration (2016), “Commissioning of the vacuum system of the KATRIN Main Spectrometer”, Journal of Instrumentation 11, P04011, Section 4, https://doi.org/10.1088/1748-0221/11/04/P04011 ; 공개 원문 https://escholarship.org/uc/item/3jw3k1hc . 최근 5년 연구로 분류하지 않고 선행 실무로 인용한다. 대형 분광기 복잡 형상에서 Molflow+의 test-particle Monte Carlo를 사용해 펌프 유효 속도, 배플 conductance, 압력비를 평가했다.

분자유동에서 열평형 기체의 평균 분자속도 $\bar c=\sqrt{8RT/(\pi M)}$ [m/s]에 대해

$$
C_{ij}=\frac{1}{4}\bar c A_i w_{ij},
\qquad
\widehat w_{ij}=\frac{N_{i\to j}}{N_{\rm launch,i}}.
$$

$C_{ij}$ [m³/s], $A_i$ [m²], $R$ [J/(mol·K)], $T$ [K], $M$ [kg/mol], $w$는 무차원 전달 확률(0–1), 분모는 입구 i에서 발사한 시험 입자 수, 분자는 j로 나간 수. 독립 Bernoulli 표본이라면 $\mathrm{SE}(\widehat w)=\sqrt{\widehat w(1-\widehat w)/N_{\rm launch,i}}$라는 표본오차 추정이 가능하나 입자 가중치·상관이 있으면 해당 추정은 재검토한다. 전달률의 계수화는 위 KATRIN §4의 conductance 방식에서, 표준오차는 확률변수 정의에서 유도한 제안이다. 확률의 범위 외에 우리 형상별 전달률·sticking 계수의 측정 범위는 not found.

적용 경계는 분자유동 및 지정된 표면 반사/흡착 가정이다. 대기압부터의 pump-down 전체를 이 모델 하나로 계산하면 안 된다. 기존 프로젝트가 압력 구간 판별을 미해결로 두었으므로 regime-specific adapter가 필요하다. 참고: CERN 진공 이론의 기존 보고서 출처 https://cds.cern.ch/record/2929324/files/document.pdf .

권고: arbitrary 3-D 채널의 국소 conductance를 별도의 고충실도 계산으로 추출해 시스템 모델의 매개변수 표에 넣는다. 여러 흡착면이 있는 경우 이를 단일 전달확률에 섞기보다 포트별 전달 및 흡착 정보를 별도 저장한다. 0-D 모델의 pump-down 궤적은 실제 펌프곡선·누설·탈기·온도 측정에 비교한다. 이 전용 확장과 CAD 자동 추출의 정확도는 아직 우리 프로젝트에서 미검증이다.

## 6. 규칙·온톨로지·ML: 하나의 자동 모델 선택기보다 제약을 지키는 제안기와 검증기

### 6.1 화학공정의 다중 정답 벤치마크 (2026)

Jan-Frederic Laub, Luca Bosetti, André Bardow (2026), “Text-to-flowsheet: an LLM-assisted pipeline for expert-level digitization and automated simulation of chemical processes”, Digital Discovery 5(7), 2937–2951. https://doi.org/10.1039/D6DD00060F ; https://pubs.rsc.org/en/content/articlehtml/2026/dd/d6dd00060f ; 코드·데이터 https://doi.org/10.5281/zenodo.19910216 .

논문은 30개 화학 공정 설명을 대상으로 50명의 전문가가 그린 총 101개 흐름도를 비교했다. LLM으로 그래프를 구성하고 열역학 계산과 규칙을 사용하여 Aspen Plus 해석으로 전환하며, 누락된 값을 black-box 최적화로 보강했다. 저자가 보고한 전문가 수준 성과는 공정 토폴로지 디지털화에 대한 것이다. 정확한 그래프 지표의 전체 분포, 공정별 단순화 횟수, 독립 공정 실측 오차는 이번 검색에서 완전히 확인하지 못했으므로 not found. DOI 원문 검색 발췌와 초록을 근거로 한다.

이 연구에서 특히 이전할 부분은 "같은 설명에 전문가가 서로 다른 그래프를 그릴 수 있다"는 평가 설계다. 예를 들어 우리 건조기에서도 동일한 고체를 단일 RC 또는 여러 RC로 표현할 수 있다. 평가 데이터에 정답 모델을 하나만 강제하면 물리적으로 허용 가능한 대안이 오답이 된다.

**권고 지표:** 사례 $i$의 사전 승인 가능한 모델/그래프 집합을 $\mathcal A_i$, 생성된 후보를 $\hat M_i$라 두고

$$
A_{\rm acceptable}=\frac{1}{N}\sum_{i=1}^{N}\mathbf 1[\hat M_i\in\mathcal A_i].
$$

분모 $N$은 등록한 전체 시험 사례(거부·실패 포함). 그래프 등가 판정에 물리 포트, 보존량, 요구 QoI의 해상도와 오차 조건을 함께 둔다. 정답 집합은 평가 후에 성과를 높이기 위해 추가하지 않는다. 식은 프로젝트 제안이며 근거는 Laub et al.의 다중 전문가 비교다.

**비이전:** Aspen Plus의 특정 물성·단위조작 설정과 공정 정상상태 수렴률을 열·진공·표면 반응의 과도 모델에 재사용하지 않는다. 최적화로 보강된 missing coefficient는 추정치이며 독립 계측으로 확인하지 않았다면 측정값으로 승격 금지.

### 6.2 최근 CAE LLM: 실행 성공과 물리 성공을 분리한 정량 사례

E Fan, Kang Hu et al. (2026-01-19), “ChatCFD: A Large Language Model-Driven Agent for End-to-End Computational Fluid Dynamics Automation with Structured Knowledge and Reasoning”, AI Discovery 2(3), e202500174, https://doi.org/10.1002/aidi.202500174 . 저자 전체 목록은 접근 가능한 발행처 발췌에서 확인하지 못했다.

발행처가 제시한 315개 OpenFOAM 비교에서 ChatCFD 82.1%, MetaOpenFOAM 6.2%, Foam-Agent 42.3%의 실행 성공률을 보고했다. 저자 자체 물리 충실성 평가에서는 ChatCFD가 전체 시도 중 68.12%를 통과했다. 저자는 의미 실패 중 60%가 경계·초기조건과 관련됐다고 보고한다. 이는 수렴 검사를 통과한 오류가 있다는 직접적인 근거다. 두 성공률의 차이는 13.98 percentage points(공표값의 단순 차; 반올림 오차 포함)이다. 독립 재현된 일반화 성능 및 설비 실측 성공률은 not found.

Somasekharan, Yue, Cao, Li, Emami, Bhargav, Acharya, Xie, Pan (2025 preprint; 2026 저자 프로젝트 인용정보상 Journal of Data-centric Machine Learning Research 3(13), 1–40), CFD-LLMBench, https://arxiv.org/abs/2509.20374 ; https://openreview.net/forum?id=kTcH1MnkjY ; https://github.com/NREL-Theseus/cfdllmbench/ ; V2 https://nithinsomu.github.io/cfdllmbench_v2/ . CFD 지식, 수치/물리 reasoning, OpenFOAM 설정이라는 다른 업무를 나누고 실행·해 정확도·수렴을 구분한다. 최신 버전의 모든 모델별 점수와 정확한 split 크기는 not found. 기존 P03 AutoCFD 수치를 재인용하지 않고 신규 평가 방법을 도입한다.

**권고:** LLM이 할 일은 필요한 물리의 후보 및 필요한 추가 정보, 그래프 수정안을 근거와 함께 생성하는 것이다. 최종 실행 허용은 규칙·단위·재료·적용범위와 검증기가 결정한다. LLM이 제안한 임의 열전달계수/확산계수/반응속도상수를 자동 채택하지 않는다. ChatCFD와 DEXPI graph-RAG의 실증이 해당 역할 분할을 뒷받침한다. https://doi.org/10.1002/aidi.202500174 ; https://www.pi-research.org/publication/e-015-alimin-et-al-2025-escape/ .

### 6.3 형상 일반화 신경연산자: 학습된 PDE 해법과 PDE 선택은 다른 문제

Haixu Wu, Huakun Luo, Haowen Wang, Jianmin Wang, Mingsheng Long (2024), “Transolver: A Fast Transformer Solver for PDEs on General Geometries”, ICML 2024, https://arxiv.org/abs/2402.02366 ; https://github.com/thuml/Transolver . 저자는 6개 PDE 벤치마크에서 22% 상대 개선을 보고했다. 후속 Huakun Luo, Haixu Wu, Hang Zhou, Lanxiang Xing, Yichen Di, Jianmin Wang, Mingsheng Long (2025), “Transolver++: An Accurate Neural Solver for PDEs on Million-Scale Geometries”, ICML 2025, https://arxiv.org/abs/2502.02414 는 저자 실험의 6개 벤치마크 13% 상대 개선 및 대형 산업 해석에서 20% 초과 상대 개선을 보고한다. 각각 논문 자체 지표에서의 상대 비교이지 절대 오차의 percentage-point 감소나 모든 공장 형상에 대한 정확도 보장이 아니다.

여기서 가능한 전이는 형상·경계·물성이 이미 정의된 엘보/분기/열접촉 부분의 비싼 계산을 대체하는 surrogate이다. 입력이 raw STEP인지, 어떤 물리가 필요한지를 선택하는 문제와는 구별해야 한다. 원본 논문은 특정 PDE task의 데이터와 기하 이산화를 사용하며 우리 표면 화학·진공 영역에 대한 OOD 정확도: not found.

**권고:** 초기에는 신경망을 엔진의 기본 모델이 아니라 local surrogate 플러그인으로 제한한다. 압력 손실·열유속·종 유량처럼 단위가 명시된 출력을 학습시키고, 보존식·부호·물성 범위 검사와 외삽 감지 후 허용한다. 데이터 분할은 동일 CAD의 회전이나 크기 변형을 양쪽 집합에 누출시키지 않도록 geometry family와 조건별로 분리한다. 이는 위 학습형 해법의 범위를 고려한 프로젝트 판단이다.

## 7. 제어·과학계산·회로: 방정식 컴파일과 구조를 보존한 모델 축소

### 7.1 ModelingToolkit: 모델 생성 후 구조 변환을 독립 컴파일 단계로

Yingbo Ma, Shashi Gowda, Ranjan Anantharaman, Chris Laughman, Viral Shah, Chris Rackauckas (2021), “ModelingToolkit: A Composable Graph Transformation System For Equation-Based Modeling”, arXiv preprint 2103.05244, https://arxiv.org/abs/2103.05244 . 정식 동료심사판의 서지는 이번 검색에서 not found. 논문은 그래프 기반 index reduction·자동 병렬화·surrogate 생성과 HVAC 예제에서 Dymola 대비 590배 속도, 3% 오차라는 자체 결과를 보고한다. 어떤 계산 환경/오차 정의가 우리 엔진에 대응하는지 완전히 대조하지 않았으므로 홍보 목표로 사용하지 않는다. 현행 구조 변환 문서: https://docs.sciml.ai/ModelingToolkit/stable/internals/structural_transformation/ .

이웃 과학계산에서 이식할 것은 새 솔버를 구현하는 일이 아니라 모델 생성과 방정식 구조 분석 사이의 명확한 중간 표현이다. 조립 뒤 다음의 시스템을 얻는다고 한다.

$$
F(t,x,\dot x,z,u,\theta)=0.
$$

$x$는 동적 상태, $z$는 대수변수, $u$는 외부 입력, $\theta$는 매개변수로 각각 물리량별 SI 단위를 가진다. 모델의 방정식과 변수 사이의 bipartite graph에서 구조적 matching을 구하고, 비정방/구조적 특이, 미해결 대수 루프, 초기 조건 충돌을 보고한다. 수치적 일치성은 별도로 검사한다. 국소적으로 $\partial F_{\rm alg}/\partial z$의 rank/conditioning을 확인하되, 가변 단위 때문에 정규화 후 조건수를 평가할 것을 권한다. 이는 구조 변환의 응용 제안이며 모든 DAE가 그 형태로 즉시 풀린다는 보장이 아니다. 근거: ModelingToolkit 문서 및 Modelica 연결 규격 https://specification.modelica.org/master/connectors-and-connections.html .

### 7.2 Port-Hamiltonian: 빠른 모델을 만들 때도 에너지 구조를 유지

Yuwei Geng, Lili Ju, Boris Kramer, Zhu Wang (2025), “Data-driven reduced-order models for port-Hamiltonian systems with operator inference”, Computer Methods in Applied Mechanics and Engineering 442, 118042. https://doi.org/10.1016/j.cma.2025.118042 ; 원문 https://arxiv.org/abs/2501.02183 . 질량-스프링-댐퍼와 Toda lattice의 수치시험에서 저차화하고 구조 보존과 오차 추정을 연구했다. Alessio Moreschini, Joel D. Simard, Alessandro Astolfi (2024), Automatica 169, 111836, https://doi.org/10.1016/j.automatica.2024.111836 는 Loewner framework의 포트·네트워크 구조 보존 조건을 연구했다.

유한차원 port-Hamiltonian 계의 한 형태:

$$
\dot x=(J-R_d)\nabla H(x)+B u,\qquad y=B^T\nabla H(x)
$$
$$
J^T=-J,\quad R_d=R_d^T\succeq0,\qquad
\dot H=u^Ty-\nabla H^TR_d\nabla H\le u^Ty.
$$

$H$는 저장 에너지 [J], $x$는 물리 상태 벡터, $J$는 교환 구조, $R_d$는 소산 구조, $B$는 포트 행렬, $u,y$는 곱이 전력 [W]이 되도록 정의된 입출력. 각 행렬의 단위는 상태를 어떻게 정의하느냐에 의존하므로 무차원이라고 가정하지 않는다. 위 구조·부등식은 Geng et al. 원문의 Eq.1–2에서 유도된다. https://arxiv.org/abs/2501.02183 .

우리 경우 모든 물리계에 이 형식을 강제하지는 않는다. 전기·기계·유압의 power-conjugate 포트(전압×전류, 힘×속도, 비압축성 압력×체적유량)는 유용하다. 온도 [K]×열률 [W]는 전력이 아니다. 열 교환은 열률 자체의 에너지 수지 또는 적합한 열역학적 쌍을 사용한다. 압축성 질량·엔탈피 수지와 발열 반응은 그에 맞게 구조를 확장해야 하며 단순 수동 RC와 동일하지 않다. 이 부분은 위 에너지 구조를 우리 엔진에 적용한 단위·보존식 판단이다.

**권고:** 저차 모델이 state/port dynamics를 바꾸더라도 저장량·경계 포트·소산의 부호를 유지하는 regression을 추가한다. 수동 네트워크에서 음의 열저항, 음의 저장용량, 무입력 에너지 생성 등이 관찰되면 물리적 예외가 문서화되지 않은 한 거부한다. 열·진공·흡착에 대한 이 논문의 실제 공장 실험 오차와 coefficient range: not found.

## 8. Co-simulation: 회로에서 출발한 waveform iteration을 상태 복구에 연결

Niklas Kotarsky, Philipp Birken (2025), “A Time-Adaptive Multirate Quasi-Newton Waveform Iteration for Coupled Problems”, International Journal for Numerical Methods in Engineering 126(12), e70063, https://doi.org/10.1002/nme.70063 ; 저자 원고 https://arxiv.org/abs/2502.03265 . 전기회로 분할 해석에서 유래한 waveform relaxation을 서로 다른 시간격자의 결합 PDE로 확장한다. 열전달과 유체구조연성 사례를 비교했다. 한 결과 표에서 fine 사례는 가속 시 6회, 비가속 시 10회 이내 미수렴으로 나타난다. 이는 특정 시험 결과이며 전체 문제의 평균 또는 상한이 아니다. preCICE의 실제 구현과 substep 교환·보간 설명: https://precice.org/couple-your-code-waveform.html .

### 8.1 반복과 결합 강도의 판별

구간 $[t_n,t_n+H]$에서 인터페이스 파형 $w(t)$를 연결값으로 정의하고 두 하위 솔버를 결합해 $\Phi_H(w)$를 얻는다고 하자.

$$
r_k(t)=\Phi_H(w_k)(t)-w_k(t),\qquad
w_{k+1}=w_k+\omega_k r_k.
$$

$r_k$는 각 인터페이스 물리량 단위, $\omega_k$는 무차원 relaxation 계수, $H$는 통신 구간 [s]. 상태·파형 잔차를 단위별 스케일로 정규화하여 허용 범위로 검사한다. quasi-Newton에서는 잔차의 변화로 가속 방향을 구성한다. 위 식은 단순 완화 반복의 설명용 표기이며 원문 알고리즘 전체를 대체하지 않는다. 근거: Kotarsky & Birken https://arxiv.org/abs/2502.03265 .

국소 선형화에서 $J_\Phi=\partial\Phi_H/\partial w$의 spectral radius $\rho(J_\Phi)<1$인 고정점 근방이면 단순 고정점 반복의 국소 수렴을 기대할 수 있다. $\rho$는 무차원이며 실제 비선형·이벤트·불연속에서는 이 조건을 전역 안정성 보장으로 쓰지 않는다. 실용적인 분류기로는 작은 교란의 유한차분에 의한 정규화 coupling sensitivity와 잔차의 감소 여부를 같이 기록할 것을 제안한다. 보편적으로 강결합을 판정하는 threshold: not found. 근거: 위 원문 §1 및 preCICE 방법 문서.

### 8.2 세 가지 시계와 롤백 조건

우리 엔진에서 제안하는 시간 처리:

| 시간/단위 | 의미 | 처리 |
|---|---|---|
| 게임/공정 이벤트 시각 [s] | 설비 ON/OFF, 공급 변화, 작업 전환 | 이벤트를 건너뛰지 않고 동기화 |
| 통신 구간 $H$ [s] | 솔버 사이 물리량 교환 | 잔차/이벤트/출력 오차에 따라 축소, 필요 시 반복 |
| 내부 solver step $h_i$ [s] | 각 물리의 시간 적분 | 내부 오차 제어; $h_i$를 동일하게 강제하지 않음 |

롤백이 가능한 하위 솔버들은 구간 처음의 모든 상태를 저장해 동일 시작점에서 반복할 수 있다. FMI 3.0.2의 FMU state 기능은 지원 여부가 capability에 따라 다르므로 프로젝트 자체 상태복구가 모든 외부 FMU에 자동 적용된다는 전제를 금지한다. https://fmi-standard.org/docs/3.0.2/ ; preCICE substep 파형 문서 https://precice.org/couple-your-code-waveform.html .

권고 알고리즘: direct feedthrough가 강하거나 압력·유량처럼 동시 만족이 필요한 경우 우선 같은 방정식 집합으로 컴파일한다. 분할이 불가피하면 $H$에서 시험 계산→잔차 검사→복구·반복 또는 구간 축소를 수행한다. 복구 불가 FMU는 지원되는 명시적 결합이나 대체 모델을 사용하고 반복 지원을 임의로 가정하지 않는다. 유체/열/수분 결합의 실제 적용 가능한 $H$ [s], 최대 반복 횟수, 안전 허용잔차의 수치: not found; 실험과 refinement 시험에서 사전 판정 계약을 정한다.

### 8.3 공통 보존 감사

각 교환에서 두 시스템에 들어가는 열률을 각각 $q_A,q_B$ [W]로 정의하면 다음의 energy mismatch를 보고할 수 있다(열 교환 전용 제안).

$$
E_{\rm err}=\int_{t_n}^{t_n+H}(q_A+q_B)dt\ [J],
\qquad
M_{\rm err}=\int_{t_n}^{t_n+H}(\dot m_A+\dot m_B)dt\ [kg].
$$

포트에서 각 시스템으로 유입되는 방향을 양으로 통일한다. 엔진 내부 감사에서는 계 내 축적량과 외부 공급·유출·반응을 합한 전체 수지 또한 검사한다. 인터페이스 잔차가 작아도 서로 같은 잘못된 값에 수렴할 수 있으므로 QoI refinement와 독립 실험이 필요하다. 위 수지는 Geng et al.의 에너지 포트 구조와 preCICE 결합 연구를 응용한 것이다. https://doi.org/10.1016/j.cma.2025.118042 ; https://doi.org/10.1002/nme.70063 .

## 9. 통계·시스템 생물학: 자동 생성 다음에 식별 가능한가를 묻는다

Xabier Rey Barreiro, Alejandro F. Villaverde (2023), “Benchmarking tools for a priori identifiability analysis”, Bioinformatics 39(2), btad065, https://doi.org/10.1093/bioinformatics/btad065 ; 코드 https://github.com/Xabo-RB/Benchmarking_files . 13개 도구, 7개 언어, 21개 모델의 25개 변형을 비교한 연구다. 초기값, 관측량, 입력 및 모델 구조에 따라 추정 가능한 계수가 달라지고, 도구별 지원 범위가 다르다. 이 연구는 공장 물리를 직접 검증한 것이 아니라 어떤 변수를 측정할지 결정하는 방법에 관한 증거다.

기본 정의를 우리 공정에 연결하면 상태 $x$와 계수 $\theta$에 대한

$$
\dot x=f(x,u,\theta),\qquad y=h(x,u,\theta).
$$

같은 입력과 관측 조건에서 서로 다른 $\theta_1,\theta_2$가 언제나 동일 출력 $y$를 만들면 해당 계수는 그 관측으로 유일 식별되지 않는다. 실제 유한·잡음 데이터에서의 추정 가능성은 structural identifiability와 별개인 practical identifiability다. 출처: 위 논문 §2.

**우리 진공 모델의 예(수학적 유도):** 등온·고정 체적 $V$ [m³], 일정 펌프 유효속도 $S$ [m³/s], 일정 탈기/누설 throughput $Q_g$ [Pa·m³/s]인 단순 챔버에서

$$
V\dot p=Q_g-Sp,\qquad
p(t)=\frac{Q_g}{S}+\left(p_0-\frac{Q_g}{S}\right)e^{-St/V}.
$$

$p$ [Pa], $t$ [s], $p_0$ 초기 압력 [Pa]. 식에서 $S/V$ [1/s] 및 $Q_g/S$ [Pa] 조합을 얻는다. 만약 $V,S,Q_g$ 모두 미지이면 공통 스케일 변환 $(V,S,Q_g)\to a(V,S,Q_g)$, $a>0$이 같은 출력 $p(t)$를 만든다. 따라서 압력곡선 하나가 아무리 잘 맞아도 세 계수를 독립 추정할 수 없다. CAD가 믿을 수 있는 $V$를 제공하면 이 특정 스케일 모호성은 제거되지만 다른 모델 구조와 오차는 남는다. 이 유도는 등온·선형 conductance/pump 가정에서만 해당한다. 진공식 근거: CERN https://cds.cern.ch/record/2929324/files/document.pdf ; 식별성 방법 https://doi.org/10.1093/bioinformatics/btad065 .

**건조 모델 권고:** 질량 변화 하나만으로 내부 확산, 표면 전달, 증발열, 공기 유입습도 오차를 모두 보정하지 않는다. 무게·제품 중심/표면 온도·입출구 습도·공기 유량 등에서 어떤 출력이 어떤 계수에 민감한지 사전 검토한다. 계수를 고정할 독립 물성 실험과 실제 공정 시계열 시험을 구분한다. 구체적인 계수 식별성은 우리 방정식과 측정 계획을 확보하기 전에는 not found.

### 9.1 측정 계획의 정량화

우리 엔진용 예시로, 관측 $y_i$의 표준 불확실성 $s_i$와 계수 스케일 $\theta_j^\ast$를 사전 고정한 정규화 민감도 행렬

$$
S_{ij}=\frac{\theta_j^\ast}{s_i}\frac{\partial y_i}{\partial\theta_j},
\qquad F=S^TS
$$

를 계산한다. $S,F$는 무차원; $i$는 센서·시각·실험 조건을 포함한 관측 인덱스, $j$는 추정할 계수 인덱스. 이 $F$는 독립 Gaussian 오차의 국소 선형 모델에서 Fisher information에 대응하는 단순 형태다. 상관 오차라면 공분산의 역을 포함한다. 작은 singular value나 낮은 rank는 국소 식별 곤란의 신호지만 비선형 전역 식별성의 증명은 아니다. 설계 권고 근거: Rey Barreiro & Villaverde, https://doi.org/10.1093/bioinformatics/btad065 .

Zhan, Chakrabarty, Laughman, Chong (2023), “A virtual testbed for robust and reproducible calibration of building energy simulation models”, Building Simulation 2023, pp.3491–3498, https://doi.org/10.26868/25222708.2023.1482 . DOE 프로토타입 건물 기반의 Modelica virtual calibration testbed로 모델 discrepancy를 알려진 형태로 설정하여 보정의 함정을 연구했다. 전이할 부분은 데이터 생성 모델과 보정 모델을 서로 다르게 두고, 참 계수·경계오차가 알려진 synthetic 실험을 우선 수행하는 것이다. 이 synthetic 검증이 실제 실험을 대체할 수는 없다.

### 9.2 실측 불확실성을 분리한 승인 기록

Kersken, Rojas, Strachan (2024 온라인 공개), “Uncertainty of the predictions of different programs and modelling teams based on a detailed empirical validation dataset”, Journal of Building Performance Simulation, pp.631–647, https://doi.org/10.1080/19401493.2024.2343883 . IEA EBC Annex 71 건물 계측 자료에서 여러 모델러·프로그램의 예측을 분석하고 공기 흐름 하위모델의 영향이 크다는 점을 보고했다. 정확한 수치별 분포는 이번 확보 자료에서 not found. 이는 동일한 입력 자료·코드가 있어도 모델링 가정이 오차에 영향을 준다는 근거다.

우리 프로젝트 권고: 측정 오차, 입력 오차, 모델 형식 오차, 차수 축소 오차, 수치 오차를 태그로 분리한다. 같은 센서 자료를 calibration과 validation 모두에 쓰지 않고 장비·형상·운전조건 단위로 독립 시험을 구성한다. 예측 분포의 구간 포함률과 폭을 함께 보고한다. 허용오차 값은 사용 목적과 측정 분해능을 고려해 승인 전에 확정한다.

## 10. 운영연구·경제적 모델 관리: 정확한 모델 하나를 항상 실행하지 않는다

Zahra Zanjani Foumani, Mehdi Shishehbor, Amin Yousefpour, Ramin Bostanabad (2023), “Multi-fidelity cost-aware Bayesian optimization”, Computer Methods in Applied Mechanics and Engineering 407, 115937, https://doi.org/10.1016/j.cma.2023.115937 ; 저자 원고 https://arxiv.org/abs/2211.02732 . 4개 해석적 문제와 2개 실제 사례에서 서로 다른 충실도 정보원의 비용과 편향을 고려한 최적화를 비교했다. 비용이 낮지만 고충실도와 상관이 나쁜 정보원을 걸러내는 관점이 우리 문제와 맞는다. 공정별 개선 배수 및 우리 엔진에서의 비용-오차 곡선: not found.

Ke Li, Fan Li (2026), “Multi-Fidelity Methods for Optimization: A Survey”, ACM Computing Surveys 58(12), article 298, https://doi.org/10.1145/3801959 . 저차 모델과 고차 모델의 유망 영역이 다를 때 저충실도 평가가 탐색을 잘못 유도할 수 있다는 점을 다룬다. 종합 리뷰이므로 2023 원 연구의 실험을 대체하지 않는다.

### 10.1 모델 선택을 목적·위험·비용과 결합

설계 권고: 후보 모델 $m$이 입력 $x$와 관심량 $q$에 대해 검증된 범위 $\mathcal D_m$에 속하는지 먼저 검사하고, 알려진 예측오차 지표 $e_m(x,q)$ 및 실행비용 $c_m(x)$를 활용한다.

$$
m^\star(x,q)=\arg\min_{m\in\mathcal M}c_m(x)
\quad\mathrm{s.t.}\quad
x\in\mathcal D_m,\ e_m(x,q)\le\tau_q,\ \mathrm{Checks}(m,x)=1.
$$

$c_m$은 CPU seconds 또는 금액 중 하나로 통일, $e_m$은 해당 QoI 단위(K, Pa, kg 등) 또는 명시된 무차원 오차, $\tau_q$는 사전 허용오차. 이 제약을 충족하는 후보가 없거나 오차를 추정할 근거가 없으면 결과는 approved가 아니라 unknown/fallback이다. 이는 프로젝트에 제안하는 기준이지 특정 논문의 식을 그대로 복제한 것은 아니다. 근거: 다중충실도 비용 연구 https://doi.org/10.1016/j.cma.2023.115937 .

제약 만족 setpoint 탐색의 예:

$$
\min_{u}\ C(u)\quad
\mathrm{s.t.}\quad
\Pr(T_{\min}\le T_{\rm end}(u,\theta)\le T_{\max},
\ M_{\rm end}(u,\theta)\le M_{\max})\ge1-\alpha .
$$

$u$는 온도/유량/시간 등 설정 벡터, $C$는 에너지[J] 또는 일관된 경제비용, $T$ [K], $M$ [kg] 또는 명시된 질량분율, $\alpha$는 허용 위반 확률, $\theta$는 불확실성 변수. 이는 확률모형이 실제로 교정되었을 때만 확률 제약으로 해석할 수 있는 제안이다. 분포가 없으면 유한 운전 시나리오의 worst case를 보고하되 연속 영역 보증이라고 부르지 않는다.

**실행 정책:** 싸고 검증된 0-D 모델로 후보 제거 → 불확실하거나 제약 경계에 가까운 후보는 1-D/국소 3-D 확인 → 최종 정책은 독립 실험의 허용 범위에서만 승인한다. 모델마다 동일 QoI와 경계조건으로 비교한다. 저차-고차 간 discrepancy와 고차-실측 간 discrepancy를 따로 저장한다. 이 절차를 도입하는 것은 2023년 연구와 2026년 리뷰의 전용 제안이다. 보수적으로 승격된 비율 및 실제 계산비 절감은 우리 엔진 시험 전까지 not found.

## 11. 평가 방법: 공개 시험들을 연결해 end-to-end 벤치마크를 직접 설계

### 11.1 공개 벤치마크 지도

| 자원 / 출처 | 입력과 정답 | 직접 사용할 수 있는 범위 | 사용할 수 없는 범위 |
|---|---|---|---|
| Vascular Model Repository, Pfaller et al. 2022 | 혈관 형상, 경계조건, 3-D 비교 해 | 복잡한 분기 그래프 추출, 압력·유량 ROM 비교 구조 | 산업 배관의 계수 검증. https://vascularmodel.com/ ; https://doi.org/10.1002/cnm.3639 |
| bim2sim, Jansen et al. 2025 | IFC → 여러 해석 도구 사례 | 의미 보강, 변환·출력 플러그인 | 제조 B-rep의 자동 역할 판정. https://doi.org/10.1016/j.autcon.2025.106427 |
| EPANET 2.2 | 네트워크·수요 패턴·수리 해법, 매뉴얼 예제 | 정상상태 링크/접속점 및 공급 변화의 regression | 기체 압축성·열전달·엘보 interaction. https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P10113EM.TXT |
| Text-to-flowsheet, Laub et al. 2026 | 공정 설명·전문가 그래프·변환 코드 | 복수 정답, 누락 속성, 전문가 비교 | 임의 형상의 독립 실험. https://doi.org/10.5281/zenodo.19910216 |
| CFD-LLMBench (2025/2026) | CFD reasoning·코드·OpenFOAM workflow | 실행/정확도 분리, 실패 분류 | 공통 엔진 전체 자동화. https://arxiv.org/abs/2509.20374 ; https://github.com/NREL-Theseus/cfdllmbench/ |
| Bioinformatics 2023 identifiability benchmark | ODE 모델·도구 비교 | 구조적 식별성 검증 플러그인 | 공장 측정 불확실성의 실제값. https://github.com/Xabo-RB/Benchmarking_files |
| preCICE waveform tests, 2025 | 열전달·유체구조 결합 | 결합 잔차·시간격자·가속 반복 평가 | 어떤 CAD에서나 적절한 물리 선택. https://doi.org/10.1002/nme.70063 |

특히 본 프로젝트의 end-to-end 문제(원본 CAD→역할→물리 선택→조립→setpoint→실측 정확도)를 통째로 평가하는 공개 도전 문제: not found. 따라서 위 자원을 부분 시험으로 쓰고 내부 통합 시험을 추가해야 한다.

### 11.2 제어 분야 BOPTEST: 평가기를 시뮬레이터와 분리

David Blum, Javier Arroyo, Sen Huang, Ján Drgoňa, Filip Jorissen, Harald Taxt Walnum, Yan Chen, Kyle Benne, Draguna Vrabie, Michael Wetter, Lieve Helsen (2021), “Building optimization testing framework (BOPTEST) for simulation-based benchmarking of control strategies in buildings”, Journal of Building Performance Simulation 14(5), 586–610, https://doi.org/10.1080/19401493.2021.1986574 ; https://www.energy.gov/cmei/buildings/boptest-building-operations-testing-framework .

BOPTEST는 Modelica 기반 건물 emulator를 실행 환경/API로 감싸고, 시험 제어기에 같은 입출력과 평가 지표를 제공한다. 논문 §3.4.1에는 구간 온도 위반을 적분하는 지표가 있다. 이를 제조 건조 제품의 목표 허용 범위 평가로 바꾸면(우리 설계안):

$$
D_T=\int_{t_s}^{t_f}
\left([T(t)-T_{\max}(t)]_+ + [T_{\min}(t)-T(t)]_+\right)dt,
\quad [a]_+=\max(a,0).
$$

시간을 초로 사용하면 $D_T$의 단위 [K·s], 온도 [K], 적분 구간은 사전 등록한 공정 판정 구간이다. 잔류수분 및 진공 압력에 대해서도 단위를 맞춘 별도 위반 적분을 정의한다. 단, 목표가 최종 시각만의 제약이라면 이 지표를 제약 자체로 대체하지 않는다. BOPTEST는 건물 제어기 비교이므로 공장 재료 품질 기준을 제공하지 않는다. 출처: 위 논문 §3.4.

**권고:** 동일한 저장 초기상태, CAD/재료 버전, 시간변화 경계, 교란 시나리오에서 모델 선택 정책과 setpoint 탐색 정책을 비교한다. 과거 모델을 고정한 evaluator가 생성 결과를 채점하게 하고, 생성기가 자신의 점수를 기록하지 않도록 한다.

### 11.3 정량 지표와 분모(모두 내부 제안)

| 계층 | 지표 정의 | 분모/단위 |
|---|---|---|
| 형상 변환 | $e_V=\lvert V_{\rm ext}-V_{\rm ref}\rvert/V_{\rm ref}$ | 참조 체적이 양인 영역, 무차원 |
| 포트 역할 | $F_1=2TP/(2TP+FP+FN)$ | 역할별 face 또는 patch 단위; 빈 분모는 N/A |
| topology | $P_E=TP_E/(TP_E+FP_E)$, $R_E=TP_E/(TP_E+FN_E)$ | 의미 있는 연결 간선; 실제 연결 없는 교차도 음성 사례로 |
| 수정 내구성 | silent wrong rebind / 전체 역할 변경 기회 | 수정 전후 truth mapping이 있는 건, 무차원 |
| 선택 | 허용 가능한 모델 비율 $A_{\rm acceptable}$ | 미실행·거부 포함 전체 사례 N |
| abstention | coverage = 승인 시도 수 / N; selective risk = 승인 결과 중 오답 수 / 승인 수 | 전부 거부 시 risk는 N/A, coverage 0 |
| 잘못된 실행 | 실행은 되었으나 물리 실패한 사례 수 / N | 전체 사례, 실패를 따로 드러냄 |
| QoI 오차 | $RMSE=\sqrt{\sum_{i=1}^{N_q}(\hat y_i-y_i)^2/N_q}$ | 동일 단위의 대응 관측 $N_q$, K/Pa/kg 등 |
| 구간 보정 | $\sum_i1[L_i\le y_i\le U_i]/N_q$ 및 평균 폭 $\sum_i(U_i-L_i)/N_q$ | 각각 무차원과 QoI 단위; 상관 시계열 주의 |
| conservation | §8의 포트 잔차와 전체 계 수지 | J, kg 또는 사전 분모로 무차원화 |
| setpoint | 실제 기준해/독립 시험에서 위반한 제약 수 / 평가한 후보 수 | N; 다중 제약의 any-violation을 별도 보고 |
| 계산 비용 | CPU seconds, wall-clock seconds, 메모리, 외부 솔버 호출 수 | 동일 하드웨어/조건으로 비교 |

식은 프로젝트 평가 설계를 위한 정의이며 출처의 고정 규격이 아니다. 근거: ChatCFD 실행/물리 성공률 분리 https://doi.org/10.1002/aidi.202500174 ; Laub et al.의 다중 전문가 정답 https://doi.org/10.1039/D6DD00060F ; BOPTEST의 평가 환경 https://doi.org/10.1080/19401493.2021.1986574 .

검증 목적의 위험을 먼저 정의하라는 의료 분야 FDA 최종 가이드(2023-11), “Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions”, https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions 도 참고할 수 있다. 이는 의료기기 first-principles 모델에 대한 비구속 가이드이며 공장 규제나 ML 단독 모델에 적용되는 요구사항으로 해석하지 않는다. 우리 프로젝트에 이전하는 것은 모델 사용 목적과 잘못된 의사결정의 결과에 따라 필요한 증거 수준을 다르게 정하는 사고 방식이다.

### 11.4 벤치마크를 설계할 때의 최소 차단 장치

권고 사항은 다음과 같다. 모든 기준의 실제 허용치는 이번 연구에서 임의로 결정하지 않는다.

- 기존 CAD family 내 interpolation, 미관측 파라미터, 미관측 연결 그래프, 미관측 geometry family, 미지원 물리의 다섯 분할을 독립 보고.
- 동일한 형상에서 포트의 기능만 바꾸어 geometry-only 추론이 정답을 알 수 없는 음성 시험 포함.
- 편집 전후 역할 재매핑, defeaturing 전후 목표량 변화, 유체 체적 개방/밀폐 오분류 시험.
- 모델 차수와 통신 구간의 refinement, 기준해 mesh/step 수렴, 독립 실측의 세 단계 분리.
- 잘못 선택됐으나 수렴한 모델, 누락 계수에 기본값을 채운 모델, 새 형상에서 거부한 모델을 누락 없이 기록.
- 각 독립 실험에 사전 허용오차, 센서와 샘플링 조건, calibration/validation split, 데이터 출처, 모델 버전, 실행 환경을 저장.

근거: Pfaller의 다형상 검증 https://doi.org/10.1002/cnm.3639 ; FreeCAD 역할 재참조의 오류 표시 정책 https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Topological_naming_problem.md ; FDA risk-informed credibility 위 공식 URL; 생물학 계수 식별성 https://doi.org/10.1093/bioinformatics/btad065 .

## 12. 계수·운전범위 및 문헌 수치를 전용할 때의 금지선

| 우리 물리 / 요구 | 이번 이웃 분야에서 확인된 수치 | 해석·허용 범위 | 아직 필요한 자료 |
|---|---|---|---|
| 3-D 배관→ROM | Pfaller 1–10% 상대 근사오차, 혈관 72개 | 강체 3-D 비교, 말단 유량·압력; 일부 예외 | 산업 엘보 간격/직경·각도별 K [-], Re 범위, 가변 유량·유체 물성 검증: not found. https://doi.org/10.1002/cnm.3639 |
| 공급 변화 | EPANET PDA pressure exponent 0.5 [-] | 상수도 수요 모델 | 설비별 유량-압력-온도 곡선 및 제어기 데이터: not found. https://epanet-manual.readthedocs.io/en/latest/8_analyzing_network.html |
| 열처리·접촉 | SiP 연구 0.5°C 초록 및 결론 최대 1°C 차이; 조건 누락 최대 14.5°C 차이 | 해당 FEM 사례, 실측 보장 아님 | 제조 소재의 k, rho, cp, contact h 및 허용범위: not found. https://doi.org/10.1109/ACCESS.2024.3396373 ; https://publications.polymtl.ca/58534/1/2024_Touati_Thermal_Analysis_System_Package_Boundary.pdf |
| 진공 | 전달확률·sticking 확률 [0,1] [-] | 분자유동; 특정 표면 모델 | 챔버별 conductance, 누설·탈기·pump curve, 분자/점성 전이 독립 데이터: not found. https://escholarship.org/uc/item/3jw3k1hc |
| 임의 표면 반응 | 이번 이웃 분야 연구에서 직접 이전 가능한 실측 계수 범위 not found | 형상 학습과 실제 반응 속도는 별도 | 반응속도 단위/화학종, 흡착·열·농도 조건, 반응 열 [J/mol], 소재별 D [m²/s] |
| 모델 선택 | ChatCFD 실행 82.1%, 물리 충실성 68.12% | 315개 OpenFOAM 시험 | CAD→모델 선택 후 공장 물리 실측 통과율: not found. https://doi.org/10.1002/aidi.202500174 |
| 강결합 | Kotarsky/Birken fine 시험 6회 대 10회 이내 실패 | 특정 waveform 반복 문제 | 우리 FMU coupling H [s], 잔차 허용치, 반복 비용: not found. https://doi.org/10.1002/nme.70063 |

수치가 없는 칸은 이번 관점의 공백이다. 그 수치를 추정하여 설계 입력으로 채우지 않는다. 기존 P03의 기본 물리식·핸드북 자료 및 공정별 별도 연구에서 보강해야 한다.

## 13. 공통 엔진의 단계별 로드맵: 무엇을 먼저 성공으로 인정할 것인가

아래는 본 조사에서 유도한 개발 제안이며, 시간이나 성숙도 점수의 상승을 보장하지 않는다. 사용자 제공 현재 범위를 출발점으로 한다.

| 단계 | 실제 구현 | 승격 시험 및 완료 기준 | 현실성 판단 |
|---|---|---|---|
| S0. 고정 family 계약 | vessel/직관/엘보/고체/다공질/채널 모델별 입력·QoI·계수 출처·판정 범위 등록, IR의 missing/unknown 상태 | 기존 자동 생성 사례와 명시적 태그·단위·연결성 regression; 증거 없는 계수 금지 | 높음, 기존 기능 재구조화. BIM/Brick |
| S1. 의미 그래프와 편집 내구성 | native CAD history + STEP mapping, role lineage, 포트 graph, 결손 정보 검사 | 분할/병합/개방/밀폐·역할만 변경한 테스트; silent wrong rebind 차단 | 높음~중간. FreeCAD, DEXPI |
| S2. 임의 배관 연결 그래프 | 알려진 component vocabulary에서 arbitrary 3-D topology; 중심선·분기·복합 fitting | 형상 holdout에서 topology와 QoI 독립 평가; 국소 3-D fallback을 포함 | 중간. SimVascular + EPANET |
| S3. 변동 물성·시변 공급 | 질량·엔탈피 수지, 물성 함수, 시간시계열, event handling, 압력/유량 구동 모드 | 방향 반전·밸브 이벤트·습도 변화 시험; refinement와 보존 잔차 평가 | 중간. EPANET 및 결합 연구 |
| S4. 측정 환류·승격 | 물성 독립 계측, 구조 식별성 검사, 보정/독립 검증 분리, 위험별 사전 허용오차 | 한 개 이상 잘 규정된 가족에서 독립 실험 승인 후 다른 family 반복; 불확실성 기록 | 최우선, 계측 확보에 의존. Bioinformatics, FDA, BOPTEST |
| S5. 복합 물리와 표면 토폴로지 | surface patch graph, 반응량/열/종 수지, 국소 축소 모델 및 FMU 결합 | 반응열·공급·형상 변경 조건의 별도 시험과 state restore 반복 | 중간~낮음. port-Hamiltonian 및 preCICE에서 일부 개념 전이 |
| S6. ML 후보 생성·비용 최적화 | LLM/신경연산자/다중충실도 탐색을 권한 제한 플러그인으로 | 실행률과 물리 검증률, OOD 거부율, 비용·성능 paired 비교 | 연구 단계. ChatCFD, Transolver, MFBO |
| S7. 임의 공정/토폴로지 | 공정 어댑터와 모델 registry를 확장하고 분포 밖의 입력 거부 | 정의하지 않은 물리와 의미가 자동 승인되지 않아야 함 | 무제한 geometry-only 모델의 보편 승인 근거 not found |

근거 URL: S0–S1 https://doi.org/10.1016/j.autcon.2025.106427 ; https://docs.brickschema.org/ ; https://doi.org/10.69997/sct.139043 ; https://blog.freecad.org/2024/11/19/freecad-version-1-0-released/ . S2–S3 https://doi.org/10.1002/cnm.3639 ; https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P10113EM.TXT ; https://doi.org/10.1002/nme.70063 . S4 https://doi.org/10.1093/bioinformatics/btad065 ; https://doi.org/10.1080/19401493.2021.1986574 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions . S5–S6 https://doi.org/10.1016/j.cma.2025.118042 ; https://doi.org/10.1002/aidi.202500174 ; https://arxiv.org/abs/2502.02414 ; https://doi.org/10.1016/j.cma.2023.115937 . S7은 전체 증거 범위에서 내린 판단이다.

권고 우선순위: S4는 S3나 S5가 끝날 때까지 기다리지 말고 S0–S2와 병행한다. 독립 실험 정확도 승인 0건이라는 현재 상태에서 geometry family 확대만 먼저 하면 검증해야 할 영역을 동시에 늘리는 결과가 되므로 프로젝트 판단이 어려워진다.

### 13.1 당장 추가할 세 가지 최소 실험의 설계(실제 완료 아님)

| 실험 | 고정 입력 및 바꿀 변수 | 채점 | 참고 |
|---|---|---|---|
| 배관 A/B/C | 같은 매질의 직관, 독립 엘보, 근접 엘보/분기. 유량·공급 압력의 여러 조건과 형상 중심선 고정 | 추출된 그래프·단면, 각 구간 Δp와 전체 Δp [Pa], branch flow [kg/s], 저차/기준해/측정 오차 분리 | Pfaller et al. https://doi.org/10.1002/cnm.3639 ; EPANET https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P10113EM.TXT |
| 가열/건조 경계 교환 | 같은 시편 형상에서 양면/비대칭 열경계, 습도 step, 재료·접촉 정보 기록 | 온도 [K], 제품 질량 [kg], 열유속 [W/m²], 복원 시험; 보정 조건과 독립 검증 조건 분리 | Touati et al. https://doi.org/10.1109/ACCESS.2024.3396373 ; Zhan et al. https://doi.org/10.26868/25222708.2023.1482 |
| 진공의 식별성 | 알려진 챔버 체적, 계측된 압력 파형, 별도 펌프·누설/탈기 시험, 포트 변경 조건 | 압력 [Pa], 도달시간 [s], 추정 계수 신뢰성, regime 오류 | Rey Barreiro & Villaverde https://doi.org/10.1093/bioinformatics/btad065 ; KATRIN https://doi.org/10.1088/1748-0221/11/04/P04011 |

구체적으로 몇 mm, 몇 Pa, 몇 s 및 몇 %를 acceptance로 잡을지는 실제 장비 스펙과 사용 목적, 센서 분해능을 알지 못해 not found로 둔다. 실험 계획은 이웃 분야에서 추출한 방법이며 성능을 재현했다고 주장하지 않는다.

## 14. 최근 진전의 최종 판정과 남은 공백

2021–2026년에 관찰한 핵심 발전은 다음과 같이 서로 다른 문제를 풀고 있다. 2021년 BOPTEST와 ModelingToolkit은 평가/컴파일 구조를 제시했고, 2022년 SimVascular 연구는 여러 복잡한 형상의 저차화 결과를 비교했다. 2023년 식별성 벤치마크와 비용 고려 다중충실도 연구는 추정 가능성과 계산비용을, 2024년 FreeCAD와 패키지 열모델 및 네트워크 축소는 edit history·경계조건·구조 보존을, 2025년 bim2sim·preCICE 연구는 데이터 변환과 결합 시간격자를, 2026년 Text-to-flowsheet와 ChatCFD는 정답 그래프의 다양성과 실행/물리 성공의 분리를 보여 주었다. 근거는 각 절의 연도·논문·URL이며 아래 최종 표에서 연결한다.

그러나 이 성과를 합친 범용 엔진이 실제 존재하거나 독립 실험으로 성능을 입증한 것은 아니다. 특히 다음 네 가지는 이번 조사에서 not found다: (1) 임의 STEP/B-rep에서 공정 역할을 보편적으로 분류한 정확도; (2) 임의 CAD의 진공/열/반응 결합 저차모델의 실험적 전체 오차; (3) 상이한 solver의 자동 partition과 macro step을 보장하는 보편적 algorithm; (4) 타 산업의 신경연산자를 공장 모델에 무검증 전이할 수 있는 근거.

그래서 우리의 현실적인 목표는 **제약이 명시된 형상 및 의미 그래프에 대해 자동으로 가장 싼 적합 모델을 구성하고, 검증 증거가 부족하면 고충실도 모델 또는 실험으로 넘기는 공정 독립적 컴파일/관리 계층**이다. 이 문장은 여러 사례의 종합에 따른 프로젝트 설계 권고이고 실제 목표 달성의 증거는 아니다.

## 15. 최종 권고 — 이 관점이 우리 공통 물리 엔진에서 바꾸는 것

| 변경할 사항 | 직접 근거 (저자·연도·출처 URL) |
|---|---|
| CAD parser에서 공통 물리 역할·연결 그래프를 먼저 만들고 여러 exporter를 분리 | Jansen et al. 2025, Automation in Construction, https://doi.org/10.1016/j.autcon.2025.106427 ; Goldstein et al. 2025, ESCAPE35, https://doi.org/10.69997/sct.139043 |
| 위상 수정 시 오류 표시 → 후보 수정 → 확신 있는 자동 수정만 허용 | FreeCAD 1.0, 2024, https://blog.freecad.org/2024/11/19/freecad-version-1-0-released/ ; https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Topological_naming_problem.md |
| 임의 3-D 배관은 중심선·분기·단면 graph로 시작하고 compound junction을 독립 검증 | Pfaller et al. 2022, IJNMBE, https://doi.org/10.1002/cnm.3639 ; https://vascularmodel.com/ |
| 시간변화 공급과 압력구동/유량구동 모드를 분리 | EPA EPANET 2.2, Ch.3,12, https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P10113EM.TXT |
| 열 네트워크의 접촉·경계조건 변화에 대한 독립 평가 추가 | Touati et al. 2024, IEEE Access, https://doi.org/10.1109/ACCESS.2024.3396373 |
| 복잡 진공 형상의 국소 conductance 추출 및 적용 regime 기록 | Arenz et al. 2016, JINST §4, https://doi.org/10.1088/1748-0221/11/04/P04011 |
| 정답 모델을 하나로 고정하지 않고 허용 모델 집합·불확실 상태를 기록 | Laub et al. 2026, Digital Discovery, https://doi.org/10.1039/D6DD00060F |
| LLM 실행률과 물리 검증률을 분리하고 계수 기본값 생성 금지 | Fan·Hu et al. 2026, https://doi.org/10.1002/aidi.202500174 ; Somasekharan et al. 2025/2026, https://arxiv.org/abs/2509.20374 |
| 포트·보존 구조를 유지하는 ROM, 조립 후 구조적 DAE 검사 | Geng et al. 2025, CMAME, https://doi.org/10.1016/j.cma.2025.118042 ; Ma et al. 2021, https://arxiv.org/abs/2103.05244 |
| 롤백과 시간창 반복을 결합해 필요 시 적응 multirate 해법 적용 | Kotarsky & Birken 2025, IJNME, https://doi.org/10.1002/nme.70063 ; https://precice.org/couple-your-code-waveform.html |
| 물성 계수의 식별성 검사부터 시작하고 보정과 독립 검증 분리 | Rey Barreiro & Villaverde 2023, Bioinformatics, https://doi.org/10.1093/bioinformatics/btad065 ; Zhan et al. 2023, https://doi.org/10.26868/25222708.2023.1482 |
| 충실도별 비용·오차를 등록하고 제약 경계의 후보를 고충실도로 승격 | Zanjani Foumani et al. 2023, CMAME, https://doi.org/10.1016/j.cma.2023.115937 ; Li & Li 2026, ACM Computing Surveys, https://doi.org/10.1145/3801959 |
| 독립 evaluator와 위험별 사전 허용오차를 먼저 정하고 4/10 항목 개선에 집중 | Blum et al. 2021, JBPS, https://doi.org/10.1080/19401493.2021.1986574 ; FDA 2023, https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions |
