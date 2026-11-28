---
id: P03-webgpt-practice
question_id: P03
domain: common-engine
source: webgpt-practice
title: CAD 형상에서 물리 모델 고르기 · 복합물리 자동 구성 — 지금 어디까지 가능한가
origin: 공통 엔진 평가표 — CAD·위상 의미 6 · 모델 선택 6 · 자동 복합물리 구성 6
---
# P03 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# CAD 형상에서 시스템 수준 물리 모델까지: 현장 실무·산업 표준·벤더의 실제 자동화 경계

조사 기준일: 2026-11-29. 기존 P03 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P03/webgpt.md (master, 조회 시 blob 59ad5ba5842c789dc54fc3f207490496ce514d72)를 읽고, 이미 다룬 학술 알고리즘의 일반론 대신 제품 매뉴얼, 기술 표준, 산업 데이터 교환, 검증 문제 및 실제 적용 사례를 추가 조사했다. Deep Research는 사용하지 않았다. 내부 수치와 성숙도는 질문 및 프로젝트 브리프에서 제공된 잠정 값으로 외부 검증 실적이 아니다.

## 0. 결론: 상용 기술이 이미 구현한 것과 구현하지 않은 것

현장 수준의 가장 직접적인 비교 대상은 **Altair Flow Simulator의 Flow from Geometry 및 PCF import, AFT Fathom의 PCF import wizard, Siemens Simcenter Flomaster, Flotherm의 compact thermal model 및 BCI-ROM, COMSOL의 predefined multiphysics interfaces**이다. 이들은 이미 CAD/공학 데이터에서 요소를 만들거나, 지정된 모델을 축약·결합하거나, 해당 물리 조합에 적합한 기본 솔버를 정하는 자동화를 제공한다. 하지만 입력 형상의 해석 의도, 물성, 경계조건, 상관식 적용 범위, 검증 기준의 일부는 여전히 사용자 또는 사전 등록된 템플릿이 제공해야 한다. 특히 AFT는 PCF만으로 완성된 수력 모델이 만들어지지 않는다고 명시한다.

근거: https://help.altair.com/flowsim/topics/internal/gui/geometry_panel_control/flow_from_geometry_elements_r.htm ; https://docs.aft.com/fathom13metric/ImportingPipingComponentFiles.html ; https://www.siemens.com/en-us/products/simcenter/systems-simulation/flomaster/ ; https://blogs.sw.siemens.com/simcenter/whats-new-simcenter-flotherm-2504/ ; https://doc.comsol.com/6.4/doc/com.comsol.help.comsol/comsol_ref_heattransfer.30.66.html

| 산업 실무의 구현 형태 | 자동화되는 범위 | 자동화되었다고 볼 수 없는 범위 | 근거 |
|---|---|---|---|
| Flow Simulator | 원통 면에서 관·엘보·오리피스 요소 생성, PCF 기반 배관 모델 생성 | 임의 형상 전체의 물리 발견, 모든 길이·직경 측정의 정확성 | https://help.altair.com/flowsim/topics/internal/gui/geometry_panel_control/flow_from_geometry_elements_r.htm ; https://help.altair.com/flowsim/topics/internal/gui/file_menu/file_menu_import_pcf.htm |
| AFT Fathom | PCF 객체 매핑, 연결·재료 지정 보조, 불필요 요소 생략 | 누락 물성, 밸브 실제 종류, 경계조건, 손실계수 보장 | https://docs.aft.com/fathom13metric/ImportingPipingComponentFiles.html |
| Flomaster | P&ID/CAD/GIS로부터 열유체 네트워크 구축 보조 | 임의 STEP에 대한 독립 실험 정확도 | https://www.siemens.com/en-us/products/simcenter/systems-simulation/flomaster/ |
| Flotherm | 상세 열 모델로부터 축약 모델 산출 및 FMU 내보내기 | 아무 CAD만으로 미지의 물성·발열·접촉조건 추론 | https://www.siemens.com/en-gb/products/simcenter/fluids-thermal-simulation/flotherm/ |
| COMSOL | 사전에 정의된 물리 조합·결합·솔버 설정 자동 추가 | 물리현상 자체의 보편적 발견, 모든 조합의 수렴 보장 | https://www.comsol.com/support/learning-center/course/introduction-to-defining-multiphysics-models-122/defining-multiphysics-models-automatically-with-multiphysics-interfaces-25931 |

**판정(본 보고서의 해석):** 현재 프로젝트의 다음 목표는 '모든 형상에서 물리현상 발견'보다 '의미가 등록된 형상과 제한된 요소 사전으로부터 조립 가능한 물리 네트워크를 생성하고, 미지원 영역을 표시하며, 측정된 오차를 근거로 사용할 수 있는 공학적 모델을 승인'하는 것이다. 원시 CAD만 주어진 범용 end-to-end 자동화의 현장 배포 규모, 독립 정확도 및 전체 실패율: not found. 벤더의 기능 설명을 시장 전체의 사용 빈도로 확대 해석하지 않는다.

증거 표기 원칙: [표준] 공개된 규격 범위 또는 확인 가능한 조항; [제품 기능] 실제 매뉴얼이 설명하는 구현; [벤더 비교] 공급자 자체 시험 또는 고객 사례, 독립 재현 미확인; [권고] 본 프로젝트에 대한 제안; [not found] 이번 조사에서 근거를 발견하지 못한 항목. 유료 규격은 공개 초록/미리보기 이상을 읽었다고 주장하지 않는다.

## 1. CAD에서 해석 의도를 유지하는 산업 구현

### 1.1 STEP 하나로 끝내지 않는다: 물리 모델의 입력 데이터 계약

일반 조사에서 AP242, AP209, SysML v2, FMI 및 SSP의 개념은 이미 충분히 다루었다. 산업 구현에서는 각 형식에 대해 실제로 어느 데이터가 전송되었고 무엇을 잃어버렸는지 시험하는 것이 중요하다.

| 표준/산업 형식(판) | 실무 적용 대상으로 해석한 범위 | 프로젝트의 적용 및 제한 | 원문 |
|---|---|---|---|
| ISO 10303-242:2025, ed.4 | 관리되는 모델 기반 3D 공학 데이터 | B-rep 및 제품/조립 구조·속성 전송. 해당 exporter/importer가 어떤 항목을 지원하는지 별도 확인 | https://www.iso.org/standard/84300.html |
| ISO 10303-209:2014, ed.2 | 다분야 분석 및 설계 | 형상-분석 데이터 추적의 참고. 자체 0D/1D 모델 전체가 표준 형식으로 자동 교환된다고 가정하지 않음 | https://www.iso.org/standard/59780.html ; https://www.ap209.org/main-concepts.html |
| MBx-IF CAx Recommended Practices | STEP 구현·상호운용 시험, persistent ID | 내보내기-다시 읽기 및 편집 전후 ID 매핑 시험 | https://www.mbx-if.org/home/cax/recpractices/ |
| OMG SysML v2.0 (2025) | 시스템 구조·요구사항·동작과 분석의 표현 | 요구 온도/함수, 목표 수분·모드·제약 등 CAD에 담기 어려운 의도를 상위 계층에 연결 | https://www.omg.org/spec/SysML/2.0 |
| IEC 62424:2016, ed.2 | P&ID와 공정제어 엔지니어링 도구 간 CAEX 데이터 교환 | 포트·제어 기능·역할·계측 요구를 별도 명시; 복수 역할 및 중첩 인터페이스 지원 참고 | https://webstore.iec.ch/en/publication/25442 |
| DEXPI Specification 2.0.1 | BFD/PFD/P&ID에 공통 의미 모델 적용, ISO 15926 기반 산업 교환 | CAD의 연결 그래프와 설비 태그·공정 스트림·제어 연결을 대조하는 입력 어댑터 | https://dexpi.org/specifications/ ; https://dexpi.gitlab.io/-/Specification/-/jobs/16843427246/artifacts/src/.build/html/html/introduction.html |
| FMI 3.0.2 | ME/CS/SE 실행 인터페이스와 기능 선언 | 선택된 실행 모델의 단위·입출력·상태·이벤트 연결 | https://fmi-standard.org/docs/3.0.2/ |
| SSP 2.0.1 (2026-05-05) | 시스템 구조 SSD, 파라미터 SSV, 매핑 SSM 및 패키징 | 컴포넌트 그래프의 배포/재현. §5.2.3, §5.3.2.1, §§6–7의 연결 및 파라미터 규칙 참고 | https://ssp-standard.org/docs/2.0.1/ |
| ISO 23247-6:2026, ed.1 (2026-07) | 제조 디지털 트윈의 통합형·통일형·연합형 구성 | 공통 엔진-설비 트윈-벤더 트윈 경계 정의에 적합. 수치해석 안정성 알고리즘 자체는 아님 | https://www.iso.org/standard/87426.html |
| SEMI E120/E125/E134/E164 등 | 장비 모델, 장비 자기 설명, 수집 관리 및 공통 메타데이터 | 반도체 실제 설비 관측값과 모델 변수 연결에 활용. CAD 물리 인식 표준은 아님 | https://www.semi.org/en/products-services/standards/information_and_control |

ISO 23247-6은 기존 일반 조사에 없던 특히 중요한 2026년 표준이다. 공개된 §3.1 정의에서 integrated는 공통 스키마에 의한 통합, unified는 개별 모델과 스키마를 유지하면서 통일, federated는 피어 간 조정을 포함하는 통신으로 구분한다. 프로젝트의 공통 엔진이 공정별 모델을 통합하면서 벤더 FMU를 독립적으로 유지하는 구조와 관련되지만, 이것을 FMI의 Model Exchange/Co-Simulation과 일대일 대응시키면 안 된다. 전자는 정보·시스템 구성 개념이고 후자는 실행 인터페이스 유형이다. https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A23247%3A-6%3Aed-1%3Av1%3Aen ; https://fmi-standard.org/docs/3.0.2/

[권고] AP242 지원이라는 체크박스만으로 개발을 완료하지 않는다. STEP + 별도 intent manifest, 설비 데이터의 DEXPI/PCF 또는 자체 JSON mapping을 우선 구성하고, 필요한 경우 SysML v2와의 연결을 추가한다. 표준의 전체 엔티티를 자체 엔진에 복제할 필요성은 not found. VDA/VDI/SAE/ASTM에서 범용 B-rep → 시스템 물리모델 선택·조립 전체를 규정하는 직접 규격은 이번 조사에서 not found. 이름이 비슷한 제조 표준을 무리하게 대응시키지 않았다.

### 1.2 현장에서는 face role을 '선택 집합'으로 바인딩한다

[제품 기능] Ansys Mechanical 2024 R2 User's Guide §11.14는 CAD에서 정의한 Named Selection을 해석의 하중·경계조건에 연결하는 기능을 설명한다. SpaceClaim/DesignModeler의 명명 선택은 자동 import할 수 있고, 다른 CAD에서는 설정한 접두어(기본 NS 등)에 따라 가져올 수 있다. upstream CAD에서 선택이 삭제되었을 때 downstream에 남길지 삭제할지도 설정 대상이다. Worksheet 기반 Named Selection의 Generate on Refresh/Remesh는 업데이트 시 기준을 다시 적용한다. 따라서 고정 face index만 저장하는 방식보다 목적이 명시된 선택 집합과 그 선택 규칙을 저장하는 방식이 실무에 가깝다.

출처: Ansys, Mechanical User's Guide 2024 R2, Chapter 11, §11.14 및 Named Selections object properties. https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/wb_sim/ds_NS_importing.html ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/mech_obj/ds_Named_Selections_o_r.html

[제품 기능] COMSOL 6.3 CAD Import Module의 Cap Faces는 사용자가 지정한 edge loop를 닫아 유체 내부 공간을 solid domain으로 만들 수 있고 결과 선택을 physics/material에 전달할 수 있다. 서로 다른 object가 경계가 되는 공동은 개별 객체에 cap만 추가해서는 domain이 생기지 않을 수 있어 먼저 Union이 필요하다. 동일 loop에 의해 생성된 cap face를 inlet/outlet으로 연결할 수 있지만 어느 cap이 어떤 운전 역할인지는 명시적으로 결정해야 한다. https://doc.comsol.com/6.3/doc/com.comsol.help.cad/cad_ug_cad_import_repair_defeaturing.5.20.html

[권고] 다음과 같이 목적을 분리한다.

| 데이터 | 예시 | 변경 때 검증 |
|---|---|---|
| 원본 CAD ID/버전 | asset_id, STEP hash, occurrence path | 부품 재사용 시 인스턴스와 원본 형상 구분 |
| topology ID/lineage | old face → split face A,B | 전체 면 보존과 분할·병합 기록 |
| 논리 역할 ID | inlet_01, contact_heater, evap_surface | 기대 면적·연결 region·방향·역할 충돌 |
| geometry query | 선택 규칙, 법선, 곡면 유형, 인접성 | 결과 개수와 측정치가 달라지면 재판정 |
| operation intent | 유량/압력/온도 경계, valve open 상태, 재료, 활성 recipe | 운전 모드마다 동일 face의 역할이 달라지는지 |
| 승인 이력 | origin, rule_id, confidence, user confirmation | 자동 재부착/수동 확인/미지원 구별 |

Defeaturing은 geometry query의 일부로 저장한다. 예를 들어 나사산을 제거하는 것과 유동을 제한하는 작은 오리피스를 제거하는 것은 다른 결정이다. 원형 관에서 등온 층류 압력손실은 직경의 4제곱에 반비례하고 분자류 conductance는 직경의 3제곱에 비례하므로 작은 형상 차이가 큰 물리 차이가 되는 반례가 있다(식은 §2.3). 따라서 단순히 모델 전체 길이의 일정 비율 이하인 형상을 삭제하지 말고, 면적·목적 물리량·연결성·유로 최소 단면·접촉면·누설 가능 경계를 검증하도록 한다. 출처: https://www.leybold.com/en/knowledge/vacuum-fundamentals/fundamental-physics-of-vacuum/how-to-calculate-vacuum-conductance ; https://doc.comsol.com/6.3/doc/com.comsol.help.cad/cad_ug_cad_import_repair_defeaturing.5.20.html

### 1.3 Persistent naming의 실무 검증: NIST STEP File Analyzer / OCCT XDE

[확립된 구현] Robert R. Lipman, 2021, NIST Advanced Manufacturing Series 200-12, STEP File Analyzer and Viewer User Guide (Update 7), https://doi.org/10.6028/NIST.AMS.200-12. NIST의 도구는 STEP 엔티티/속성 목록, semantic PMI와 graphic PMI, validation properties, 기본 문법 오류를 분석한다. Graphic PMI는 표시를 위한 것이고 semantic PMI는 기계 해석 가능한 의미이다. 따라서 CAD 그림에 글자가 표시되어 있다는 것과 분석기가 해당 의미를 읽었다는 것은 같지 않다. NIST는 FTC/CTC 및 2023년 단순화 STC 등 CAD/STEP 데이터와 시험 결과도 공개한다. 이는 CAx-IF의 AP242 시험에 사용된다.

출처: https://www.nist.gov/services-resources/software/step-file-analyzer-and-viewer ; https://www.nist.gov/ctl/smart-connected-systems-division/smart-connected-manufacturing-systems-group/mbe-pmi-0

Open CASCADE Technology의 XDE 사용자 가이드는 XCAF 문서에 형상, 이름, 조립 구조, 색·레이어 및 검증 속성을 저장하고 STEP로 읽고 쓰는 기능을 설명한다. 보내는 시스템의 체적, 표면적, 중심 위치를 받는 시스템에서 다시 계산해 전송을 검사할 수 있다. SolidCraft가 어떤 커널을 쓰든 이와 같은 수신 검증을 구현할 만하다. 특정 커널을 현재 프로젝트가 사용한다고 가정하지 않는다. https://occt3d.com/dev/doc/overview/html/occt_user_guides__xde.html

[권고] 형상 교환의 지표를 다음과 같이 정의한다.

$$e_V=\frac{|V_{\rm imported}-V_{\rm original}|}{|V_{\rm original}|},\quad e_A=\frac{|A_{\rm imported}-A_{\rm original}|}{|A_{\rm original}|},\quad e_c=\|\mathbf c_{\rm imported}-\mathbf c_{\rm original}\|_2.$$

$V$ [m³], $A$ [m²], $\mathbf c$ [m]; $e_V,e_A$ 무차원, $e_c$ [m]. 원본 값이 0인 경우 절대오차 사용. 제품 전체가 아니라 중요한 region/face마다 검사해야 한다. 예를 들어 동일 체적과 표면적을 가진 서로 다른 포트의 역할이 바뀌는 경우 전체 validation properties는 검출하지 못한다. 이 한계는 지표 정의에서 직접 도출된다.

추가로 split/merge/fillet/delete/edit/assembly transform에 대해 동일 role 유지, 올바른 1:N 후계 매핑, 의도 불명일 때 정상적으로 거부하는지 시험한다. 원본과 수정본에서 실제로 대응하지 않는 face를 자동 선택한 비율은 false binding rate로 별도 집계한다. 국제 표준이 허용하는 보편 face-role 오차율이나 기하 허용치: not found. CAD 작성 정밀도와 사용 목적을 근거로 사전 설정해야 한다.

## 2. CAD → 0D/1D 모델: 실제 제품 및 수치 증거

### 2.1 유체 배관망: STEP 자동 추출과 PCF 자동 추출은 다른 성숙도다

[제품 기능] Altair Flow Simulator 2026 Help, Flow from Geometry – Elements는 IGES/STEP의 full/partial cylindrical surface에서 요소를 만들 수 있다고 설명한다. 사용자는 압축성 가스/비압축성 액체 회로 종류를 선택하고, Auto 또는 Tube/Bend/Orifice를 지정하고 면을 선택한다. 매뉴얼은 생성 요소에서 치수가 모두 정확히 측정되지는 않을 수 있으므로 검토를 권한다. Chambers 기능에서는 CAD vertex를 압력·유동 노드 위치로 활용하며 노드 종류는 사용자가 정한다. https://help.altair.com/flowsim/topics/internal/gui/geometry_panel_control/flow_from_geometry_elements_r.htm ; https://help.altair.com/flowsim/topics/internal/gui/geometry_panel_control/flow_from_geometry_chambers_r.htm

동일 벤더의 PCF import 매뉴얼은 UG NX의 PCF에서 90% 초과의 배관 시스템을 탐지할 수 있다고 보고한다(관·엘보·오리피스·분기·전이 요소 포함). 다만 표본 수, 탐지 분모, 형상별 실패율, end-to-end 물리 오차 및 독립 재현은 not found. 따라서 이 값은 공급자가 주장하는 구조화 입력 탐지 능력으로 기록하며 raw STEP 면 역할의 정확도 90%나 압력 예측 정확도 90%로 사용하지 않는다. https://help.altair.com/flowsim/topics/internal/gui/file_menu/file_menu_import_pcf.htm

[제품 기능] AFT Fathom 13 PCF import는 객체 종류가 불명확할 때 재지정하고, PCF 재료 코드를 재료 라이브러리에 연결하며, 길이/직경이 작은 관을 생략하고 연속 관을 병합할 수 있다. 재료 연결 시 라이브러리 값이 PCF 직경을 대체할 수 있으므로 모델 생성 보고서에 override를 남겨야 한다. 엘보를 단순 배관 모양으로 가져오는 선택은 손실을 누락할 수 있고, 최신 13 도움말은 정확히 대응하는 smooth flanged bend가 있을 때 해당 fitting loss를 추가하는 동작을 설명한다. 가까운 객체나 비등각 모델에서는 연결이 어려울 수 있다고 명시한다. https://docs.aft.com/fathom13metric/ImportingPipingComponentFiles.html

[권고] 다음 두 입력 경로를 같은 요소 그래프로 연결한다. (1) STEP/B-rep → 중심선/단면/인접관계 추출 → 요소 후보; (2) PCF/P&ID 또는 자체 structured input → 설비 유형과 연결을 직접 매핑. 서로 제공하는 데이터가 다르면 교차검사하고 어느 쪽을 우선했는지 남긴다. 사용자 정의 신규 valve/pump/fitting은 라이브러리 확인 전까지 물리 모델로 승인하지 않는다.

#### 2.1.1 배관 요소의 실제 파라미터와 적용 범위

Altair Flow Simulator 2022 Tube Element Theory, Inputs T8–T12 및 outputs는 bend radius, bend angle, 직선 누적거리, 손실 multiplier, 연속 엘보 사이의 combination angle, 국소 Reynolds 수, interaction multiplier를 별도로 관리한다. 엘보 각도 최대 180°, 두 엘보 상대각 0–180°(벤더의 convention에서 S형 0°, U형 180°)이며 기본 개별 손실 배율 1이다. 2025 Bend Elements manual은 Re=10,000 전후에서 서로 다른 K correction 선택지를 제공하고 D.S. Miller, Internal Flow Systems, 2nd ed., 1990, Fig. 9.3, 14.32를 인용한다. 이는 해당 상관식 선택 기준이지 보편적인 층류/난류 경계가 아니다.

출처: https://2022.help.altair.com/2022/flowsim/topics/internal/solver_technical_manual/elements/elements_tube_elements_internal.htm ; https://2025.help.altair.com/2025/flowsim/topics/internal/solver_technical_manual/elements/elements_bends_internal.htm

직경 $D$, 면적 $A$, 젖은 둘레 $P_w$, 길이 $L$, 평균 속도 $v$, 밀도 $\rho$, 점도 $\mu$에서 다음을 사용한다.

$$D_h=\frac{4A}{P_w},\qquad Re=\frac{\rho |v|D_h}{\mu},\qquad \dot m=\rho A v.$$
$$\Delta p_{\rm loss}=\left(f_D\frac{L}{D_h}+\sum_i K_i\right)\frac{\rho v|v|}{2}.$$

$D_h,D,L$ [m], $A$ [m²], $P_w$ [m], $v$ [m/s], $\rho$ [kg/m³], $\mu$ [Pa·s], $\dot m$ [kg/s], $\Delta p$ [Pa]; $f_D$는 Darcy 마찰계수, $K_i$는 동일 기준 동압으로 환산한 무차원 국부 손실계수. 완전 발달 원형관의 Newtonian 층류는 $f_D=64/Re$; 이 식을 비원형관이나 분자류에 그대로 적용하지 않는다. 고도차가 있을 때 정압차와 손실은 구분한다. Fanning 계수 $f_F$와 Darcy 계수는 $f_D=4f_F$ 관계이므로 벤더 결과에서 계수 정의를 확인해야 한다. 압축성이 크거나 온도·밀도가 크게 변하는 경우 구간별 상태방정식과 운동량·에너지식을 함께 푼다.

근거: ASHRAE Handbook—Fundamentals, 2025 edition, Chapter 22 Pipe and Tube Design, https://handbook.ashrae.org/handbooks/F25/SI/f25_Ch22/f25_Ch22_si.aspx ; Altair tube element (Fanning 출력 및 segment 상태) https://2022.help.altair.com/2022/flowsim/topics/internal/solver_technical_manual/elements/elements_tube_elements_internal.htm

실제 계수의 예는 다음과 같다. ASHRAE Handbook—Fundamentals 2025 Chapter 22 Table 8의 Schedule 80 PVC 시험 결과에서 취한 값이다. 해당 표의 세부 시험 Re 및 유체 조건까지 이번 공개 검색에서 재확인하지 못했으므로 not found로 두며 우리 설비의 고온 공기 엘보에 전용하지 않는다.

| 시험 부품 | K (무차원) | 적용 범위 / 제약 | 출처 |
|---|---:|---|---|
| 사출성형 PVC elbow 50 mm | 0.91–1.00 | Schedule 80 해당 부품군 | https://handbook.ashrae.org/handbooks/F25/SI/f25_Ch22/f25_Ch22_si.aspx |
| 사출성형 PVC elbow 100 mm | 0.86–0.91 | 동상 | https://handbook.ashrae.org/handbooks/F25/SI/f25_Ch22/f25_Ch22_si.aspx |
| 사출성형 PVC elbow 150 mm | 0.76–0.91 | 동상 | https://handbook.ashrae.org/handbooks/F25/SI/f25_Ch22/f25_Ch22_si.aspx |
| 사출성형 PVC elbow 200 mm | 0.68–0.87 | 동상 | https://handbook.ashrae.org/handbooks/F25/SI/f25_Ch22/f25_Ch22_si.aspx |
| 조립제작 Type I PVC elbow 200 mm | 0.40–0.42 | 위와 다른 제작 형상 | https://handbook.ashrae.org/handbooks/F25/SI/f25_Ch22/f25_Ch22_si.aspx |

[권고] 연속 엘보의 경우 독립 손실의 가산성 가정을 드러내고, 동일 기준 동압을 쓰는 묶음에 대해 다음을 프로젝트의 등록 가능한 correction interface로 둔다.

$$K_{\rm group}=\alpha_{\rm int}(Re,s/D,r_1/D,r_2/D,\theta_1,\theta_2,\phi,\ldots)\sum_i K_i.$$

$s$ [m]는 사이 직관 길이, $r_i$ [m]는 중심선 곡률반경, $\theta_i$는 굴곡각, $\phi$는 상대 방향각 [rad 또는 deg 명시], $\alpha_{\rm int}$는 무차원 상호작용 배율이다. 실제 적용시 정의된 기준 속도가 다르면 각 손실을 해당 동압으로 환산해야 한다. 이는 Altair 구현에서 착안한 인터페이스 제안이지 Altair 내부 수식의 재현이 아니다. 임의 3D 형상용 $\alpha_{\rm int}$ 범위 및 독립 엘보로 복귀할 보편 $s/D$: not found. 실제 벤더 매뉴얼이 별도 변수 및 interaction multiplier를 갖는다는 것은 프로젝트가 이미 planar continuous piping을 구현했다 하더라도 이 기능을 따로 검증해야 함을 보여준다. https://2022.help.altair.com/2022/flowsim/topics/internal/solver_technical_manual/elements/elements_tube_elements_internal.htm

#### 2.1.2 Modelica Buildings를 재사용할 때의 물리 근사 경계

LBL Modelica Buildings 라이브러리의 FixedResistances 문서는 nominal operating point 기반 정규화 유량/압력 관계를 사용하고, 실제 상세 마찰 계산이 필요할 때 Modelica.Fluid 모델을 사용할 수 있다고 명시한다. 단순 저항을 사용하면 에너지 방정식과 질량 방정식의 수치적 결합을 줄일 수 있다. https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_Fluid_FixedResistances.html

$$k_m=\frac{|\dot m_{\rm nom}|}{\sqrt{\Delta p_{\rm nom}}},\quad
\dot m=\operatorname{sign}(\Delta p)\,k_m\sqrt{|\Delta p|}.$$

$k_m$ [kg/(s·Pa^0.5)], $\dot m_{\rm nom}$ [kg/s], $\Delta p_{\rm nom}$ [Pa] (양수). 실제 라이브러리는 0 근처에서 regularization을 적용하므로 위 식만 복제한 custom model과 동일하다고 가정하면 안 된다. 밀도 및 점도가 변하는 가스 유동에서 상수 $k_m$의 유효범위는 자체 calibration/validation으로 결정한다. 현재 내부 검증 기준인 고정 총유량 10 g/s에서 다른 유량·온도·습도·역류를 모두 검증한 것으로 인정하지 않는다. 보편 허용 변화율: not found.

#### 2.1.3 문서화된 정확도: 벤더 verification과 실측은 다르다

AFT Fathom 13 Verification manual은 15개 문헌에서 가져온 80개 계산 문제와 비교하고, 별도 방법론 페이지는 최대 70개 관의 네트워크를 포함한다고 보고한다. 아래는 공개 원자료의 숫자이며 계산 결과를 참값으로 가정한 단일 QoI의 상대 차이 $100|S-R|/|R|$를 본 보고서에서 계산했다. 독립 실험 오차가 아니다.

| 문제, 원 출처 | 비교량 | 문헌값 R | AFT S | 상대 차이 | 링크 |
|---|---|---:|---:|---:|---|
| Case 3, D. S. Miller, Internal Flow Systems, 2nd ed. 1990, pp.28–29 | 시스템 손실 수두 [m] | 21.6 | 21.51 | 0.42% | https://docs.aft.com/fathom13/Verification/Content/Verification_Case_3.html |
| Case 3, 동일 | 펌프 수두 [m] | 28.6 | 28.51 | 0.31% | https://docs.aft.com/fathom13/Verification/Content/Verification_Case_3.html |
| Case 11, Brater, Williams, Lindell, Wei, Handbook of Hydraulics, 7th ed. 1996, p.13.14 Example 13.9 및 p.13.39 | 관 3 유량 [m³/s] | 0.89 | 0.94 | 5.62% | https://docs.aft.com/fathom13/Verification/Content/Verification_Case_11.html |
| Case 64, R. Jeppson, Analysis of Flow in Pipe Networks, 1976, pp.109–110 | 관 2 유량 [ft³/s] | -0.32 | -0.38 | 18.75% | https://docs.aft.com/fathom13/Verification/Content/Verification_Case_64.html |

Case 11은 문헌의 유량 지수 1.85와 벤더의 2가 다르다는 설명이 붙는다. Case 64는 역류 부호와 요소 합산 정의도 확인해야 한다. 작은 유량 분모에서 상대오차가 커지는 현상을 확인할 수 있지만 임의로 불리한 결과만 취합하여 소프트웨어 전체 정확도로 부르지 않는다. AFT 공식 방법론/전체 문제 목록: https://docs.aft.com/fathom13/Verification/Content/Verification_Methodology.html ; https://docs.aft.com/fathom13/Verification/Content/Verification_Models.html

[벤더 고객 사례] Siemens Simcenter Flomaster Team Bath Racing case study에서는 열교환기 모델 종류를 바꿔 보면서 실제 데이터와 비교해 최선의 열교환기 모델에서 1.13% error를 보고했다. 공기 속도 6–10 m/s 구간에서 모델과 실측 사이 공기 질량유량의 차이가 최대 0.005 kg/s라고 설명한다. 2 m/s 실험에서 압력강하가 54.91 → 52.33 kPa로 비단조적인 구간도 나타난다. 그러나 1.13%의 전체 오차 정의, 독립 holdout, 측정 불확도 및 raw CAD 자동변환 비율은 공개 확인 범위에서 not found. 저 수치는 특정 모델을 실측과 비교한 사례이지 임의 CAD에서 올바른 열교환기 모델을 자동 선택했다는 증거가 아니다. 저자/발행연도는 공개 확인 범위 not found, 발행처 Siemens Digital Industries Software 고객 사례. https://resources.sw.siemens.com/en-GB/case-study-simcenter-flomaster-racing/

### 2.2 열 네트워크: compact model은 '검증된 상세 모델'에서 만든다

[제품 기능] Siemens Flotherm 2504 release note에는 측정 장비 Micred T3STER 데이터를 활용한 상세 열 모델 calibration, BCI-ROM의 FMU/VHDL-AMS 등 내보내기, 사용자가 2R 또는 DELPHI 모델을 지정하면 JEDEC 표준 환경을 자동 설정·해석하여 축약하는 기능이 소개되어 있다. 2604 release에서는 실측과 비교한 상세 열 모델로 생성한 ROHM 저항 EROM 라이브러리 사례가 보고되어 있다. https://blogs.sw.siemens.com/simcenter/whats-new-simcenter-flotherm-2504/ ; https://blogs.sw.siemens.com/simcenter/whats-new-simcenter-flotherm-2604/

[실무 지침] AMD, XAPP1377 revision 2.0 (2025-06-27), Supported Simulators and Simulation Models for AMD Devices는 상세 모델 또는 DELPHI 저항 모델을 제공하는 실무와 함께 JEDEC 단순 2저항 모델을 실제 사용 조건의 예측에 무조건 적용하지 말 것을 권고한다. 패키지 비교 지표와 사용 조건에서의 예측 모델을 구분하라는 구체적 벤더 입장이다. JEDEC JESD15-3/15-4 원문 전문 및 정량 합격 기준은 접근 제한으로 not found. https://docs.amd.com/r/en-US/xapp1377-heatsinks-thermal/Supported-Simulators-and-Simulation-Models-for-AMD-Devices

Ansys Icepak 2024 R2의 Extract Delphi Network도 상세 열 모델에서 외부·내부 face 및 열원을 선택하고 데이터를 생성하여 surrogate를 학습·export한다. 일반적인 패키지는 면 선택이 추가로 필요하다. 즉 geometry-to-thermal-ROM이 상당히 자동화되어도 상세 물성, 열원, 열 경계와 면 역할을 입력하는 단계는 남는다. https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v242/en/Subsystems/Icepak/Content/Variables/ToolkitIcepakExtractDelphiNetwork.htm

[권고] 우리 열처리·건조 모델에도 기하로 정해지는 계수와 계측/물성으로 정해지는 계수를 나눈다. 저차 열전도/대류/접촉 등가망의 기본 식은 다음과 같다(등온 노드와 선형 열저항이라는 근사).

$$C_i\dot T_i=\sum_jG_{ij}(T_j-T_i)+\dot Q_i,\quad C_i=\rho_i c_{p,i}V_i,\quad G_{\rm cond}=\frac{kA}{L},\quad G_{\rm conv}=hA,\quad G_{\rm contact}=h_c A_{\rm contact}.$$

$C_i$ [J/K], $T_i$ [K], $G$ [W/K], $k$ [W/(m·K)], $c_p$ [J/(kg·K)], $V$ [m³], $h,h_c$ [W/(m²·K)], $A$ [m²], $L$ [m], $\dot Q_i$ [W]. 기하에서 $V,A,L$을 얻더라도 $k,c_p,h,h_c$가 자동 결정되는 것은 아니다. 접촉 상태와 재료에 맞는 계수 범위는 우리 형상/공정에 대해 not found. 상세 모델-축약 모델-실측의 세 단계 비교를 권한다. 열회로의 상세 이론 및 실험 사례는 기존 P03의 Simpson et al. (2014, IEEE Transactions on Magnetics 50(2), DOI https://doi.org/10.1109/TMAG.2013.2282047)을 참고하되, 본 보고서는 벤더의 실제 구성 절차 및 수치에 중점을 둔다.

[벤더 비교] Byron Blackmore, 2023-10-30, Siemens Simcenter 기술 블로그, Embeddable BCI-ROM Technology는 전자 패키지 상세 모델 대비 FCBGA PCB 자연대류 사례에서 패키지 결과의 최대 편차 2.5%, 평균 0.9% 미만을 보고한다. 140개 초과 상세 모델 비교에서 component junction temperature 결과의 96%가 상세 모델 대비 5% 이내라고 보고한다. 온도 %의 정확한 기준 단위/정규화 방식, 측정 노이즈, 표본 선정 및 독립 검증은 not found. 사용자 설정의 요구 상대오차와 열전달계수(HTC) 범위에서 ROM을 추출한다는 절차가 특히 중요하다. 공급자가 BCI라는 명칭을 사용하더라도 학습·추출 시의 경계 조건 범위를 무시해도 된다는 뜻으로 해석하지 않는다. https://blogs.sw.siemens.com/simcenter/embeddable-bci-rom-cfd-thermal-model/

Flotherm 제품 페이지는 전도해석으로 추출한 BCI-ROM이 일부 입증 사례에서 3D CFD 대비 최대 40,000배 이상 빠르다고 한다. 동일 하드웨어·작업·해석 오차 기준이 모두 공개된 독립 벤치마크와 일반적인 가속 비율은 not found. 최대치 자체가 현재 우리 0D/1D 모델의 목표 속도는 아니다. https://www.siemens.com/en-gb/products/simcenter/fluids-thermal-simulation/flotherm/

[권고] 재료마다 $k(T),c_p(T)$, 접촉 열전달계수, 외부 $h$의 측정/적용 범위, 열원 위치, 실제 경계조건을 등록하고, 선형 ROM을 만들 때는 온도·열전달계수·열원 분포의 적용 범위를 함께 export한다. ROM 예측과 상세 모델의 차이가 작더라도 상세 모델과 실측이 다르면 현장 검증 성공으로 인정하지 않는다.

### 2.3 진공: 벤더 핸드북의 실제 식과 펌프 성능 표준을 연결한다

[실무 핸드북] Walter Umrath 편, Fundamentals of Vacuum Technology, Leybold GmbH, 2016년 12월 개정본, §§1.5.2–1.5.4, 식 1.26–1.30, §§2.3.1–2.3.4. 원문 https://www.leybold.com/content/dam/brands/leybold/downloads/gated/fundamentals-of-vacuum-technology-EN.pdf ; 공식 HTML https://www.leybold.com/en/knowledge/vacuum-fundamentals/fundamental-physics-of-vacuum/how-to-calculate-vacuum-conductance

긴 직선 원형 관, 공기 20°C, $l\ge 10d$에 대해 핸드북은 다음의 실무 단위식을 제공한다. $d,l$은 cm 수치, $\bar p=(p_1+p_2)/2$는 mbar 수치, $x=d\bar p$는 mbar·cm의 수치이다.

$$C_{\rm mol}=12.1\frac{d^3}{l}\quad[\mathrm{L/s}],\qquad C_{\rm lam}=135\frac{d^4}{l}\bar p\quad[\mathrm{L/s}].$$
$$C_{\rm Kn}=12.1\frac{d^3}{l}\frac{1+203x+2780x^2}{1+237x}\quad[\mathrm{L/s}].$$

혼합 단위로 표현된 경험식이므로 12.1, 135 및 다항식 계수에 해당 단위 변환이 포함되어 있다. SI 엔진에서 $d$ [m], $p$ [Pa] 수치를 그대로 대입하면 틀린다. 1 L/s = 0.001 m³/s, 1 mbar = 100 Pa. 이 관계에서 $x$의 범위는 다음과 같다.

| 구간/부품 | 사용 조건(20°C 공기) | 계수/관계 | 출처 |
|---|---|---|---|
| 분자류 긴 원형관 | $x<0.01$ mbar·cm | $12.1d^3/l$ L/s | https://www.leybold.com/en/knowledge/vacuum-fundamentals/fundamental-physics-of-vacuum/how-to-calculate-vacuum-conductance |
| 천이류 긴 원형관 | $0.01<x<0.6$ mbar·cm | 전체 Knudsen 식 1.26 | https://www.leybold.com/content/dam/brands/leybold/downloads/gated/fundamentals-of-vacuum-technology-EN.pdf |
| 점성 층류 긴 원형관 | $x>0.6$ mbar·cm 및 층류 | $135d^4\bar p/l$ L/s | https://www.leybold.com/content/dam/brands/leybold/downloads/gated/fundamentals-of-vacuum-technology-EN.pdf |
| 분자류 얇은 오리피스 | 면적 A [cm²] | $C=11.6 A$ L/s | https://www.leybold.com/content/dam/brands/leybold/downloads/gated/fundamentals-of-vacuum-technology-EN.pdf |
| 연속체 공기 오리피스 | $p_2/p_1<0.528$ | 초크 조건 | https://www.leybold.com/en/knowledge/vacuum-fundamentals/fundamental-physics-of-vacuum/how-to-calculate-vacuum-conductance |

범위 경계, 짧은 관·비원형 유로·급격한 압력 변화·온도변화·다른 기체·난류 등에서 위 근사의 보편 정확도는 not found. 다른 기체의 경우 핸드북이 제공하는 기체별 보정이나 근거가 있는 별도 관계를 사용한다. Leybold의 예제에서 길이 1 m, 직경 5 cm 관의 분자류 nomogram 계산은 보정 전 약 17 L/s, Clausing factor 0.963 적용 후 16.37 L/s이고 평균압력 0.08 mbar에서 해당 예제의 보정계수 5.5로 약 90 L/s이다. 이는 nomogram 예제이지 실측값이 아니다. https://www.leybold.com/en/knowledge/vacuum-fundamentals/fundamental-physics-of-vacuum/how-to-calculate-vacuum-conductance

[권고] 프로젝트 진공 그래프에서는 등온·고정 체적의 단일 기체에 한해 압력 노드별 다음 관계를 쓴다.

$$V_i\frac{dp_i}{dt}=\sum_j C_{ij}(p_j-p_i)+Q_{{\rm leak},i}+Q_{{\rm outgas},i}-Q_{{\rm pump},i},\qquad Q_{{\rm pump},i}\simeq S(p_i)(p_i-p_b).$$

$V_i$ [m³], $p_i,p_b$ [Pa], $C,S$ [m³/s], $Q$ [Pa·m³/s]의 throughput. $p_b$는 해당 간략화에서 유효 base pressure이며 backing pressure나 임의 reference pressure와 동일하지 않다. 이 식의 펌프 term은 base pressure를 포함한 간략 모델이고 실제 펌프 곡선·누설·방출·압력 의존 도관 손실을 구별해야 한다. 일정 선형 $C,S$의 직렬 연결만 $S_{\rm eff}^{-1}=S^{-1}+C^{-1}$로 처리할 수 있다. 점성/천이류에는 현재 압력에 따라 edge throughput을 갱신하고 질량/에너지 수지와 연결한다. 근거: Leybold 2016, §1.5, §2.3, 위 원문; ISO 21360-1:2020, https://www.iso.org/standard/79940.html

[표준] ISO 21360-1:2020 (ed.2, 2025 재확인)는 펌프 volume flow rate를 측정하는 throughput, orifice, pump-down의 세 방법을 설명한다. Pump-down은 자동 측정에 적합하지만 연결부 유동 저항·누설·가스 방출·냉각이 영향을 미친다고 공개 초록에서 명시한다. 공개 미리보기 §5.1.4 throughput method의 base pressure 보정식과 등온 이상화한 pump-down 산출식을 구분한다.

$$S_{\rm throughput}=\frac{Q}{p_1-p_b},\qquad
S_{\rm ideal,pd}=\frac{V}{t_2-t_1}\ln\frac{p(t_1)-p_b}{p(t_2)-p_b}.$$

두 번째 식은 $S$ 상수 및 별도 가스부하 무시, 고정 체적·등온 조건의 위 ODE 해에서 도출한 본 보고서의 단순식이다. ISO 전문의 완전한 계산 절차를 대체하지 않는다. $t$ [s], $S$ [m³/s]. ISO 공개 미리보기 §5.1.6은 throughput 시험의 gas flow 표준불확도 ±2.5%, pressure 표준불확도 3% 미만, 전체 volume flow rate uncertainty 10% 미만을 제시한다. 이 수치는 해당 측정법의 요구이지 시뮬레이션 합격 허용오차가 아니다.

출처: https://www.iso.org/standard/79940.html ; https://standards.iteh.ai/catalog/standards/iso/f4895d34-49cb-48a4-9510-46843447f682/iso-21360-1-2020 ; https://www.standards.iteh.ai/catalog/standards/iso/f4895d34-49cb-48a4-9510-46843447f682/iso-21360-1-2020

[현장 방식] CERN Molflow+는 CAD에서 가져온 facet geometry에서 벽 온도·sticking·opacity 등 물성/경계를 사용자 지정한 뒤 test-particle Monte Carlo로 분자류 conductance 등을 계산한다. 분자 간 충돌을 생략하는 범위의 해석이므로 전체 pump-down 압력 범위에서 대체 모델이 되지는 않는다. Marton Ady, 2016-03-03, Molflow 2.6 algorithm, 학위논문 발췌, CERN Molflow 문서; https://molflow.docs.cern.ch/guide/molflow/general/attachments/molflow_algorithm.pdf (공개 검색 발췌 확인). 이 문헌에서 raw CAD → 자동 conductance graph의 실측 정확도는 not found. 우리 모델은 분자류 복잡 유로의 국소 conductance 추출을 위한 reference solver 후보로 Molflow를 검토할 수 있다. 네트워크 오차와 facet model의 경계 가정 오차를 혼동하지 않는다.

## 3. Rule/ontology/AI 모델 선택: 벤더가 실제로 배포하는 범위

### 3.1 의미 모델은 이미 산업 자산이지만 물리 선택기와 별개다

NIST는 EXPRESS/STEP 데이터와 스키마를 OWL로 변환하는 OntoSTEP/STP2OWL 도구를 공개하고 있다. DEXPI는 ISO 15926에 기반하여 공정 모델과 플랜트 엔지니어링 모델 사이의 상호운용을 다룬다. 이들은 CAD 및 설비 데이터의 의미·속성을 검색/연결하는 계층으로 쓸 수 있지만, 그 자체에 온도/흡착/열유동 방정식을 자동 선택하는 기능이 있다는 근거는 not found. https://www.nist.gov/ctl/smart-connected-systems-division/smart-connected-manufacturing-systems-group/step-nist/step-1 ; https://dexpi.org/specifications/

기존 P03의 OntoCAPE(Morbach, Wiesner, Marquardt, 2009, Computers & Chemical Engineering 33(10), DOI https://doi.org/10.1016/j.compchemeng.2009.01.019) 및 Physics-based Simulation Ontology(Cheong, Butscher, 2019, Journal of Engineering Design 30, DOI https://doi.org/10.1080/09544828.2019.1644301)는 의미 분류에 참고한다. 이번 실무 조사에서 그 온톨로지가 특정 산업 설비의 임의 STEP 모델을 자동 선택한 후 독립 실험으로 검증하는 현장 배포 사례, 설치 기반, 선택 정확도 및 비용 절감의 비교 데이터는 not found.

### 3.2 실제 rule-based 접근은 템플릿·라이브러리·사용자 승인의 조합이다

COMSOL Application Builder 6.3은 기존 해석 모델에 사용자 입력, 결과, method, form, Java API를 추가한 전용 응용 프로그램을 만들고 배포할 수 있다. 즉 전문가가 적절한 물리·솔버·입력 범위를 지정한 후 비전문가가 반복적으로 실행하도록 하는 산업 자동화의 한 방식이다. Flomaster와 AFT의 라이브러리 기반 객체 매핑도 동일한 방향으로 해석할 수 있다.

근거: https://doc.comsol.com/6.3/doc/com.comsol.help.comsol/application_builder_manual_intro.10.3.html ; https://www.siemens.com/en-us/products/simcenter/systems-simulation/flomaster/ ; https://docs.aft.com/fathom13metric/ImportingPipingComponentFiles.html

[권고] 우리의 모델 레지스트리는 다음처럼 분리한다(프로젝트 제안).
- 물리 현상 및 대상: region, surface, fluid circuit, solid domain.
- 모델 계약: 모델 ID/버전, input/output/physical connector, required properties, 상태량, 계산 비용, 적용 범위 및 대체 모델.
- 적용 규칙: 형상 특성, 운전 모드, 유체 상태, 무차원 수, 검증 계약. hard constraint와 순위 점수를 분리.
- 근거: source URL, 판·절·식, measured/calibrated/assumed 구분, calibration 데이터 및 검증 데이터 ID, 계수 공분산.
- 결정 기록: 선택 후보, 제외 이유, 미입력 항목, 사람 수정, solver version, 실제 계산 분기.

예를 들면 단일 cylindrical face + 연결된 원형 단면 + 관 내 유체 명시를 확인하면 pipe 후보를 만들 수 있으나, 가스 압력 범위와 점도·온도 없이 compressible, vacuum molecular, incompressible resistance 중 어느 것을 쓸지 승인하지 않는다. DEXPI의 밸브 태그만 있으면 후보 타입을 만들고 실제 개도·유량 곡선·제어 명령의 출처를 요구한다. 이는 제품 매뉴얼의 실무적 제한을 일반화한 설계 권고이다.

### 3.3 학습/LLM 제품: 빠른 예측과 자동 설정을 나눠 본다

[제품 기능] Ansys SimAI user guide 2026 검색판은 기존 3D simulation 데이터를 사용하여 다양한 물리 분야에서 geometry variation의 field 결과를 예측한다고 설명한다. 그러나 Data Selection에서는 목표 형상 범위와 운전조건을 대표하는 데이터가 필요하다고 명시하고, Geometries에서는 x축 길이가 학습의 최단 형상의 80% 이상, 최장 형상의 120% 이하인 범위를 제시한다. 이 80–120%는 해당 벤더의 geometry sanity check이며 물리 정확도를 보장하는 허용범위가 아니다. surface field 입력에 VTP가 필요하고 STL에는 그러한 변수가 없다는 제약도 설명한다. FAQ의 rotation sensitivity는 geometry pose 변경이 학습·예측에 영향을 줄 수 있다는 구체적인 실패 모드이다.

출처: https://ansyshelp.ansys.com/public/Views/Secured/SimAI/v000/en/SimAI_ug/SimAI_ug/C_UG_SAI_data_selection.html ; https://simai-pro.docs.ansys.com/version/stable/user_guide/prediction/step_geometries.html ; https://ansyshelp.ansys.com/public/Views/Secured/SimAI/v000/en/SimAI_ug/SimAI_ug/C_UG_SAI_faq.html

[제품 기능] COMSOL 6.4 release 및 reference manual은 문서 검색과 활성 모델의 트리/파일 등 문맥을 사용하는 Chatbot으로 Java API code의 생성·수정과 해석 질의를 지원한다. 동시에 AI 제안의 적합성 검토는 사용자의 책임이라고 명시한다. 이 제품의 임의 CAD에서 physics model selection top-1 accuracy, 잘못되었으나 실행되는 모델의 비율, 독립 실험 오차: not found. https://www.comsol.com/release/6.4/comsol-desktop ; https://doc.comsol.com/6.4/doc/com.comsol.help.comsol/comsol_ref_modeling.19.029.html?highlight=chatbot%E2%90%A4preference%E2%90%A4settings

| 접근법 | 현재 확인된 사용 방식 | 실패 유형 | 공개 정량 증거 |
|---|---|---|---|
| 형상-규칙 기반 | 원통 표면 인식 → 관/엘보/오리피스 | 면 측정 오류, 비원형·연결 불명, 누락 물성 | PCF 탐지 >90% 벤더 주장, 분모 not found. https://help.altair.com/flowsim/topics/internal/gui/file_menu/file_menu_import_pcf.htm |
| 온톨로지/산업 의미 모델 | 설비·속성·관계 교환 및 질의 | 누락 role, 다른 분류체계, 상태와 속성의 혼동 | physical model selection 정확도 not found. https://dexpi.org/specifications/ |
| 학습 surrogate | 기존 물리 계산 결과에 기반한 빠른 예측 | OOD 형상/조건, 회전, 학습 원자료 오류 | x축 길이 sanity 범위 80–120% 관련 경계, 범용 선택 정확도 not found. https://simai-pro.docs.ansys.com/version/stable/user_guide/prediction/step_geometries.html |
| LLM/agent | 해석 코드·설정 보조 및 문서 retrieval | 누락 조건, API 오류, 물리적으로 틀린 결과 | 산업 제품의 자동 선택/실험 검증 수치 not found. https://www.comsol.com/release/6.4/comsol-desktop |

[권고] 현재 65/100 성숙도에서 LLM에 물리권한을 부여하기보다 누락 조건을 확인하고 승인된 recipe/adapter를 선택하는 보조로 쓴다. CAD feature recognition, physical model selection, parameter calibration, numerical prediction 네 가지의 승인 권한과 metric을 분리한다. 모델을 추가할 때마다 applicability 테스트를 추가하고 미지원 영역에 대해 abstain을 허용한다.

## 4. 물리 조립과 실제 솔버 선택

### 4.1 Equation-based 조립: 실행 전에 구조적 성립 여부를 확인한다

Modelica 언어 사양의 connectors/connection sets 및 equation-balance 규칙을 이용한다. OpenModelica Scripting.checkModel은 변수 및 방정식 수를 보고하는 기능을 제공한다. 그러나 단순히 수가 같아도 선형 종속·구조 특이·초기값 불일치가 존재할 수 있다는 것은 다음 식의 수학적 성질로부터 알 수 있다.

$$F(t,x,\dot x,z,u)=0.$$

$x$는 미분 상태, $z$는 대수 상태, $u$는 입력, $t$ [s]; $x,z,u$의 단위는 각 물리 변수의 SI 단위. 예를 들어 $a+b=1$과 $2a+2b=2$는 식과 미지수의 개수는 같지만 유일해가 없다. 따라서 structural incidence matching, alias·중복식 처리, DAE index reduction, consistent initialization을 컴파일 및 실행 전 시험으로 분리한다. 실제 생성 모델에서 모든 index를 처리할 수 있다는 보편 보장은 not found.

출처: Modelica Language Specification 3.7 (2026), connectors and equations, https://specification.modelica.org/maint/3.7/MLS.html ; https://build.openmodelica.org/Documentation/OpenModelica.Scripting.checkModel.html

[권고] 압력-유량, 온도-열유속 등의 physical port에서는 potential 일치와 signed flow 보존을 검사하고, 유체 포트에서는 질량과 에너지/엔탈피 수송 및 유동 방향을 별도로 처리한다. 대수적 연결에 실제 저장용량이 없을 때 수치 편의만으로 작은 가상 용적이나 임의 저항을 삽입하지 않는다. 물리적으로 필요한 저장량이면 계수와 근거를 기록한다. 서로 충돌하는 정압/정유량 경계도 승인 전 구조 검사 대상으로 둔다. 근거: https://specification.modelica.org/maint/3.7/MLS.html ; https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_Fluid_FixedResistances.html

### 4.2 COMSOL이 실제로 강결합을 판별하는 방법: 물리별 휴리스틱

COMSOL 6.4 Reference Manual, Guidelines for Solving Multiphysics Problems의 Nonisothermal Flow에는 다음 구현이 명시되어 있다. 열/유동 인터페이스 사이에 Volume Force feature가 없을 때는 보통 약결합으로 가정하여 열과 유동을 별개의 segregated group으로 구성하고, Volume Force feature가 적어도 하나 있으면 강결합으로 가정하여 온도·압력·속도를 한 그룹으로 묶는다. 후자의 Jacobian은 시간 스텝마다 갱신된다. 물리 인터페이스들의 time-dependent 기본 설정이 충돌하면 더 엄격한 설정을 유지한다. Joule Heating의 기본 설정은 온도와 전위를 분리하는 방식이다. 이것은 COMSOL 자체 default이며 보편 강결합 수학 판정 정리가 아니다.

출처: https://doc.comsol.com/6.4/doc/com.comsol.help.comsol/comsol_ref_heattransfer.30.66.html ; COMSOL 6.3, Advantages of Using the Predefined Multiphysics Interfaces, https://doc.comsol.com/6.3/doc/com.comsol.help.comsol/comsol_ref_modeling.19.050.html

우리 재순환 건조의 경우 유체의 열·수분 수송과 제품의 증발 및 잠열 결합 정도가 모드에 따라 변한다. 반응열이 없는 흡착 모델과 반응열이 있는 모델을 같은 약결합 템플릿으로 취급하지 않는다. 예를 들면 반응 표면 $A_s$ [m²], 반응 몰 플럭스 $r_s$ [mol/(m²·s)], 반응 엔탈피 $\Delta H_r$ [J/mol]인 경우 에너지 source로

$$\dot Q_{\rm rxn}=-\Delta H_r\int_{A_s}r_s\,dA$$

를 사용한다(발열 반응 $\Delta H_r<0$의 부호 convention). 증발에 의한 제품 에너지 sink는 $\dot Q_{\rm evap}=-L_v\dot m_{\rm evap}$, $L_v$ [J/kg], $\dot m_{\rm evap}$ [kg/s]이다. 이는 정의된 반응 엔탈피와 수지로부터 도출한 설계 식이고 상용 소프트웨어에서 우리의 반응계수나 열전달계수를 측정했다는 주장이 아니다. 일반화된 형상에 대해 $r_s$, $\Delta H_r$, $h$, $L_v$의 특정 재료/운전조건 적용범위 및 오차는 not found. 기존 공정별 검증과 별도의 실험이 필요하다. 결합 방식에 대한 근거: 위 COMSOL heat transfer coupling guidelines.

### 4.3 FMI/SSP와 rollback: 파일 교환 가능성과 반복 가능성을 분리한다

FMI 3.0.2 §2.2.7에서 FMU state get/set 및 serialize/deserialize capability flag를 제공한다. serialization 기능은 canGetAndSetFMUState 및 canSerializeFMUState가 지원될 때 사용할 수 있다. 그러므로 우리 내부 30 s 저장 → 복원 → 60 s 동일 결과의 성공을 모든 벤더 FMU에 일반화하면 안 된다. FMU별 capability를 parse하고 실제 rollback 시험을 수행해야 한다. FMI clock과 early return 등의 기능 역시 실제 지원 여부를 확인한다. https://fmi-standard.org/docs/3.0.2/

SSP 2.0.1 §5.2.3에서는 parameter mapping이 없는 경우 해당 이름의 대상 parameter가 없으면 적용되지 않을 수 있고, 계층별 override 우선순위가 있다. §5.3.2.1은 허용 연결 및 유일한 데이터 흐름을 규정하며 일부 자료형 변환은 구현에 맡긴다. 따라서 자체 binding verifier에서 쓰이지 않은 필수 파라미터, 이름 충돌, 단위 변환, 다른 clock, 중복 입력을 실패 처리하고 배포 패키지와 실제 실행 manifest를 대조한다. https://ssp-standard.org/docs/2.0.1/

[제품/도구 구현] OMSimulator OpenModelica User's Guide는 variable-step master/고정-step master의 설정 및 stepUntil 인터페이스를 제공한다. 매뉴얼의 개발판에 설명된 기능을 설치 버전에서 모두 쓸 수 있다고 단정하지 않는다. 실행된 버전·설정·실제 적용 capability를 고정한다. https://openmodelica.org/doc/OpenModelicaUsersGuide/latest/omsimulator.html

### 4.4 preCICE가 보여주는 실무적인 결합 계약

preCICE coupling library 공식 문서는 serial/parallel과 explicit/implicit을 분리한다. explicit은 시간 window당 한 번 실행, implicit은 수렴할 때까지 반복하고 필요한 경우 checkpoint로 되돌아간다. 공식 예시에서 window 0.001 s, 반복 최대 100회, 상대 수렴 기준 10^-4 등이 등장한다. 이는 예제 설정일 뿐 우리 공정의 추천 시간 간격이나 실험 정확도는 아니다. 가속 방법 문서는 Aitken initial relaxation 기본 0.5, 강결합 문제의 시작값으로 0.1을 제안하며 quasi-Newton 방식도 제공한다. 내부 솔버 수렴 기준을 coupling 기준보다 두 자릿수 더 엄격하게 하는 조언이 있으나 이 역시 모든 FMU의 보편 보장이 아니다.

출처: https://precice.org/configuration-coupling ; https://precice.org/docs/configuration/basics/acceleration/ ; https://precice.org/docs/couple-your-code/step-by-step/implicit-coupling/

[권고] coupling interface의 여러 교환 변수는 각각 단위를 보유해야 한다. 온도와 압력, 유량의 크기가 서로 달라 직접 더할 수 없으므로 변수마다 사전 scale을 두고 다음 residual을 사용한다.

$$r^{(k)}=\max_i\frac{|y_i^{(k)}-y_i^{(k-1)}|}{a_i+b_i\max(|y_i^{(k)}|,|y_i^{(k-1)}|)}.$$

$a_i$는 해당 변수 단위의 절대 허용치, $b_i$ 무차원 상대 허용치, $y_i$는 교환 변수; $r$ 무차원. $r\le1$은 이 권고식의 수렴 판정이며 실험 정확도 판정과 무관하다. 반대로 시간 step을 줄일 때 QoI 차이와 질량·에너지 잔차가 허용치를 만족하는지 별도로 시험한다.

단순 고정점 예로 $y^{(k+1)}=g(y^{(k)})$에서 해 주변의 Jacobian 스펙트럴 반경 $\rho(J_g)<1$은 매끄러운 문제에서 국소 수렴의 충분 조건이다. $J_g$는 일관되게 정규화한 교환 벡터에 대한 미분이다. $\rho(J_g)$가 1 이상이면 단순 반복을 더 많이 수행하는 것만으로 해결된다고 보장할 수 없다. relaxation을 적용한 $y^{(k+1)}=(1-\omega)y^{(k)}+\omega g(y^{(k)})$의 $\omega$는 무차원. 실제 선택은 solver 내부 오차와 rollback 가능성, 반복 비용에 의존한다. preCICE는 implicit만으로 충분하지 않을 수 있어 가속을 권한다. https://precice.org/docs/configuration/basics/acceleration/

따라서 다음 분기 정책을 제안한다. 강결합 후보를 먼저 동일 equation-based 모델에 포함해 reference를 만든다. IP/다른 엔진의 경계로 분리해야 하는 경우에는 communication step $H$ [s], 내부 solver step, 이벤트 동기화 시각을 별도로 둔다. $H$와 $H/2$의 비교, 물리 수지, 입력 민감도에 따라 변경하고, rollback 미지원으로 반복이 불가능하면 불안정 상태를 명시적으로 거부하거나 더 촘촘한 고정 coupling 및 모델 교체를 검토한다. 사용자에게 보이는 game tick, 물리 solver step, FMU macro-step이 동일해야 한다는 근거는 not found.

## 5. 무엇을 시험하고 승인해야 하는가: 현장 근거 체계

### 5.1 공개 benchmark를 분리해서 조합한다

| 공개 자료 | 직접 시험할 대상 | 못 시험하는 부분 | 출처 |
|---|---|---|---|
| NIST FTC/CTC/STC 및 STEP File Analyzer | STEP import, semantic PMI와 속성, validation properties | 공정별 물리 face 역할 및 실제 물리 오차 | https://www.nist.gov/ctl/smart-connected-systems-division/smart-connected-manufacturing-systems-group/mbe-pmi-0 ; https://www.nist.gov/services-resources/software/step-file-analyzer-and-viewer |
| AFT Fathom verification, 80 사례/15 출처 | 네트워크 운동량/유량/손실/펌프 비교 | 자동 CAD 전환, 독립 실험 | https://docs.aft.com/fathom13/Verification/Content/Verification_Models.html |
| LBL Modelica Buildings ISO13790 BESTEST 사례 | 단순 건물 열 모델의 공개 실행 문제와 reference | 공정 제품 접촉·진공·반응 실측 | https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_ThermalZones_ISO13790_Validation_BESTEST.html |
| FMI validation tools | FMU 규격·실행 적합성 | CAD 의미, 실험 정확도 | https://fmi-standard.org/validation/ |
| ISO 21360-1:2020 시험법 | 펌프 성능·계측 계약 설계 | 전체 임의 vacuum CAD→network 검증 데이터 | https://www.iso.org/standard/79940.html |
| Flotherm BCI-ROM 비교 | 고차/저차 모델 차이의 보고 방식 | 공개 raw benchmark와 실험 독립성 | https://blogs.sw.siemens.com/simcenter/embeddable-bci-rom-cfd-thermal-model/ |
| preCICE coupling tutorials | 명시/암시, 반복, checkpoint 테스트 | 임의 물리 조합의 보편 안정성 | https://precice.org/docs/couple-your-code/step-by-step/implicit-coupling/ |

BESTEST의 관련 모델 문서에는 A. Maccarini, E. Prataviera, A. Zarrella, A. Afshari, 2021, Development of a Modelica-based simplified building model for district energy simulations, Journal of Physics: Conference Series 2042(1), 012078이 명시되어 있다. Buildings 라이브러리의 해당 패키지는 ANSI/ASHRAE Standard 140-2020 시험에 사용된 사례를 제공한다. 이를 활용하면 검증용 사례, 모델 및 데이터 구조를 함께 배포하는 방식을 배울 수 있다. 우리 공장 실측과 동일한 시험으로 치환할 수는 없다. https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_ThermalZones_ISO13790_Validation_BESTEST.html

원시 CAD, 의미 ground truth, 모델 선택 gold, 조립 그래프, 독립 실측 시계열과 오차 계약을 모두 포함한 공개 제조 공통물리 benchmark: not found. 위의 각각은 자체 개발 benchmark의 구성 요소이지 완전 자동화에 대한 단일 표준 정답지가 아니다.

### 5.2 ASME V&V를 적용해 독립 실험 합격을 별도 관리

[표준] ASME V&V 20-2009 (R2021), Standard for Verification and Validation in Computational Fluid Dynamics and Heat Transfer는 특정 검증 변수와 검증점에서 실험 조건을 재현한 시뮬레이션과 측정의 차이 및 불확도를 평가하는 범위를 갖는다. 검증점 밖의 보간·외삽 정확도는 해당 문제군의 공학적 판단이며 규격이 포괄 보증하지 않는다. ASME V&V 10–2019는 computational solid mechanics, VVUQ 20.1–2024는 multivariate metric, VVUQ 60.1–2024는 물리 시뮬레이션 소프트웨어 선정 지침이다. 유료 원문의 모든 조항을 확인한 것은 아니므로 세부 요구치 인용은 하지 않는다. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.asme.org/codes-standards/publications-information/verification-validation-uncertainty

[권고] ASME의 비교와 불확도 원칙을 바탕으로 사내 승인 계약을 다음처럼 구성한다. 검증 대상 단위에 대해 frozen simulation $S$, 독립 측정 $D$, 허용오차 $\tau$를 정한다.

$$E=S-D,\qquad u_{\rm val}=\sqrt{u_{\rm num}^2+u_{\rm input}^2+u_{\rm meas}^2}.$$

$E,u,\tau$는 동일한 QoI 단위, 각각 수치 오차, 입력 불확도, 계측 표준불확도 성분의 예시이다. 서로 독립이라는 가정에서만 단순 RSS를 적용한다. 상관관계가 있으면 covariance를 포함한다. 일반적인 1차 불확도 전파식:

$$u_c^2(y)=\sum_{i,j}\frac{\partial f}{\partial x_i}\frac{\partial f}{\partial x_j}\operatorname{cov}(x_i,x_j),\qquad y=f(\mathbf x).$$

$x_i$는 물성/기하/경계 측정값, covariance 단위는 각 변수 단위의 곱이고 미분을 곱하면 $y$ 단위의 제곱이 된다. NIST TN 1297, §5 및 Appendix A의 측정 불확도 관계이다. https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty

프로젝트의 보수적인 예시 acceptance rule은 $|E|+k_u u_{\rm val}\le\tau$이며, $k_u$는 정해진 coverage를 위한 무차원 factor로 자료 분포/자유도에 따라 선정한다. 실험·예측의 비교 자체가 $|E|$이고, $u_{\rm val}$가 크다고 오차를 허용하는 방식으로 쓰지 않는다. 이 식은 ASME의 공식 합격 요구로 인용하지 않으며 우리 용도의 제안이다. 목표 온도, 잔류 수분, 압력 및 반응률마다 허용오차와 coverage를 사전에 합의한다. 동일 calibration 데이터를 검증에 다시 쓰지 않는다.

### 5.3 현장 데이터 연결: 반도체 설비의 SEMI EDA

SEMI 공식 Information and Control 표준 목록에는 E120 Common Equipment Model, E125 Equipment Self Description, E134 Data Collection Management, E164 EDA Common Metadata와 데이터 품질 관련 E151/E160 등이 있다. SEMI는 EDA/Interface A 표준군이 설비와 데이터 수집 프로그램 사이의 통신과 장비 구성요소에 연계된 데이터 수집을 지원한다고 설명한다. https://www.semi.org/en/products-services/standards/information_and_control ; https://www.semi.org/en/about/SEMI_Standards

[권고] 프로젝트의 모델 측정 바인딩을 asset_id → component_id → sensor_id → model_variable_id로 정의하고 다음을 저장한다: 물리 단위, 좌표/측정 위치, 샘플링 및 시간 기준, 유효 범위, calibration 버전, recipe/공정 mode, 품질 flag, 지연·누락·재동기화 여부, 장비와 모델의 동일 상태 여부. 진공 게이지는 펌프 앞 압력이 챔버 압력과 다를 수 있는 측정 지점 차이도 모델링한다. Leybold 공식 vacuum measurement 설명: https://www.leybold.com/en/knowledge/vacuum-fundamentals/vacuum-measurement/how-is-vacuum-pressure-measured

ISO 23247의 제조 디지털 트윈 구성 개념을 참고하되, 모델/장비 식별자가 연결되었다는 것과 실제 계측에서 추정한 파라미터가 맞는다는 것을 분리한다. SEMI EDA의 특정 장비별 데이터 수집 주기·정밀도·센서 availability는 not found, 해당 장비 인터페이스 및 계약에 따라 확인할 사항이다.

## 6. '실행했다'를 넘는 현장 판정 장부와 수치 정의

[권고] 하나의 성공률 대신 아래 판정 장부를 모든 시험 입력에 대해 기록한다. 지표는 본 프로젝트용 정의이며 국제 표준의 정량 기준으로 제시하지 않는다. 공개된 검증 절차와 제품 제한의 근거: https://www.nist.gov/services-resources/software/step-file-analyzer-and-viewer ; https://docs.aft.com/fathom13metric/ImportingPipingComponentFiles.html ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer

| 층 | metric(분모와 단위) | 합격 계약의 핵심 |
|---|---|---|
| Import | 성공 입력 수 / 전체 입력 수; $e_V,e_A,e_c$ | watertight 여부, 단위, 회전, 객체 누락 및 재질 메타데이터 |
| 의미 추출 | face-role precision=TP/(TP+FP), recall=TP/(TP+FN), F1=2PR/(P+R); topology node/edge 정확도 | face count와 면적 가중 지표를 병기. role 없는 동일 형상은 확인 필요 |
| 편집 지속성 | 올바르게 유지한 역할 수 / 유지되어야 할 역할 수; 잘못 자동 부착한 수 / 자동 부착 수 | split/merge·삭제·대칭·복사 인스턴스 시험 |
| 선택 | 정답 모델군에 든 top-1 수 / 선택 가능 사례 수; abstention; false-safe 수 / 미지원 사례 수 | 전문가 정답집에는 복수 유효 모델도 허용 |
| 조립 | 구조 검사를 통과한 수 / 조립 시도 수; initialization fail 수 / 전체 실행 시도 수 | 입출력, state ownership, 차원, 질량/열 전달 및 누락 파라미터 |
| 수치 | solver step 변경에 따른 QoI 차이 [QoI 단위], mass/energy residual | numerical error budget을 독립 측정 허용오차와 분리 |
| 예측 | bias, MAE, RMSE, 최악 오차, 구간 coverage | 압력/온도/수분/유량/에너지 각각 다른 허용오차 |
| 생산성 | 수동 수정 시간 [min], 자동 설정 시간 [s], 실행 시간 [s], 수정 요소 수 / 생성 요소 수 | 동일 모델 품질에서 비교; 벤더 최대 가속과 비교 금지 |
| 재현 | 복원 후 재실행 일치 횟수 / 시도 수, 허용치 위반 횟수 | 같은 FMU hash, 파라미터·이벤트·solver·시간·난수 및 상태 확인 |

정량 예측 지표의 정의: 같은 시각/동일 QoI의 $n$개 쌍에 대해 $e_i=S_i-D_i$.

$$\operatorname{bias}=\frac1n\sum e_i,\quad MAE=\frac1n\sum |e_i|,\quad RMSE=\sqrt{\frac1n\sum e_i^2},\quad e_{\max}=\max_i|e_i|.$$

모두 QoI와 같은 단위. 상대 비교는 $100|e_i|/|D_i|$ [%]로 하되 $D_i$가 작거나 0인 지점은 절대오차 또는 사전에 정한 물리 scale을 사용한다. 압력의 여러 decade를 다룰 때에는 양수 압력에서 $\log_{10}(S_i/D_i)$ (무차원 log-ratio)를 추가하며 게이지 측정 하한 아래를 유효 수치로 간주하지 않는다. $n$은 관측점 수, 독립 시험 장치/실험 run의 수와 다르다. 한 개의 시계열 1,202점은 1,202개의 독립 장치 검증이 아니다.

보존 잔차의 예:

$$R_m=M(t_1)-M(t_0)-\int_{t_0}^{t_1}(\dot m_{\rm in}-\dot m_{\rm out}+\dot m_{\rm source})dt,$$
$$R_E=U(t_1)-U(t_0)-\int_{t_0}^{t_1}(\dot H_{\rm in}-\dot H_{\rm out}+\dot Q+\dot W_{\rm in})dt.$$

$R_m,M$ [kg], $\dot m$ [kg/s], $R_E,U$ [J], $\dot H,\dot Q,\dot W_{\rm in}$ [W]. 에너지는 대상 control volume의 에너지 정의에 따라 일관되게 기계적/화학 에너지 항을 포함한다. 증발하는 물의 질량은 제품 측 sink와 가스 측 source에 반대 부호로 들어가며 내부 경계의 전달은 전체 시스템 수지에서 상쇄되도록 한다. 건조 잠열이 양측에 이중 계상되지 않는지 확인한다. 잔차 허용치의 국제 공통 숫자: not found. 기준 실험 규모, 계측 정밀도, 사용 목적에서 정한다.

End-to-end의 가장 중요한 분모는 **검증을 위해 접수된 전체 사례 수**이다. 예를 들어 unsupported 20건을 제외하고 80/80 성공으로만 표시하면 coverage가 보이지 않는다. 수치 정확도 조건부 성공과 전체 요구를 끝까지 만족한 성공을 나누고, 동일한 geometry family/운전 모드에서 calibration과 blind validation을 분리한다.

## 7. 우리 공통 엔진으로 연결한 단계별 로드맵

현재 2026-11-23 기준 자체 점수 65/100, 측정 불확도·피드백 4/10, 독립 실험 정확도 승인 0건이라는 내부 잠정 진단에서 출발한다. 단계는 기간 예측이 아니라 승인 조건에 따른 순서이며, 아래의 우선순위와 설계 선택은 본 보고서 제안이다.

| 단계 | 추가할 실제 기능 | 다음 단계로 넘어갈 증거 | 관련 실무 선례 |
|---|---|---|---|
| A. 고정 family 검증 보강 | vessel/원형관/고체/다공체/정단면 채널의 명시 intent와 물성·운전 범위, 단위와 파라미터 출처 | 원시 비교 데이터, 사전 QoI 오차 계약, 독립 run에서 검증 성공. 실패도 기록 | ISO 21360-1, ASME V&V20; https://www.iso.org/standard/79940.html ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer |
| B. CAD 의미 안정화 | face-role selector, semantic/geometry ID lineage, validation properties, cap face provenance, 명시된 sealing state | 편집·round trip에서 올바른 역할 유지, 잘못된 자동 바인딩 거부, geometry-only와 tagged 결과 분리 | Ansys NS, NIST, COMSOL Cap Faces; https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/wb_sim/ds_NS_importing.html ; https://www.nist.gov/services-resources/software/step-file-analyzer-and-viewer ; https://doc.comsol.com/6.3/doc/com.comsol.help.cad/cad_ug_cad_import_repair_defeaturing.5.20.html |
| C. 자유 3D 배관 토폴로지/제한 부품 어휘 | 중심선 추출, 접속 그래프, PCF/P&ID/STEP 경로, 직관·엘보·분기·펌프·밸브 사전, relative angle/spacing | 그래프 topology 및 기하 ground truth, 고정/변동 유량·물성·역류·가까운 다중 엘보의 reference 비교 | Flow Simulator, AFT; https://help.altair.com/flowsim/topics/internal/gui/geometry_panel_control/flow_from_geometry_elements_r.htm ; https://2022.help.altair.com/2022/flowsim/topics/internal/solver_technical_manual/elements/elements_tube_elements_internal.htm ; https://docs.aft.com/fathom13metric/ImportingPipingComponentFiles.html |
| D. 상태 및 경계 변화 | pressure-dependent vacuum regime, $\rho(T,p)$·$\mu(T,p)$, 시간 가변 공급, mode/event, 센서 계측 바인딩 | 전환점에서 연속성/보존/수렴, 압력·유량·온습도의 실제 시계열 holdout | Leybold/ISO/SEMI; https://www.leybold.com/en/knowledge/vacuum-fundamentals/fundamental-physics-of-vacuum/how-to-calculate-vacuum-conductance ; https://www.iso.org/standard/79940.html ; https://www.semi.org/en/products-services/standards/information_and_control |
| E. 복합 물리 및 arbitrary surface | 표면 graph, 명시된 반응면, 열원/흡착·확산·반응열, 상세 계산→ROM, coupled thermal/fluid/moisture | 면적 재분할 invariance, 열수지, 고차 참조와 독립 실측 모두 합격 | COMSOL/Flotherm; https://doc.comsol.com/6.4/doc/com.comsol.help.comsol/comsol_ref_heattransfer.30.66.html ; https://blogs.sw.siemens.com/simcenter/whats-new-simcenter-flotherm-2504/ |
| F. 모델 교환·복원·타 도메인 확장 | FMU 기능별 등록, SSP manifest, 강결합 분기와 checkpoint, 전체 engine 상태 재현, 온톨로지/AI 보조 | rollback 미지원 테스트, 시간간격 refinement, 다중 벤더 및 별도 family blind test | FMI/SSP/preCICE/ISO23247-6; https://fmi-standard.org/docs/3.0.2/ ; https://ssp-standard.org/docs/2.0.1/ ; https://precice.org/docs/couple-your-code/step-by-step/implicit-coupling/ ; https://www.iso.org/standard/87426.html |

A와 B는 함께 진행할 수 있다. 새로운 모델 수를 늘리는 것보다 측정 데이터와 적용 범위를 등록해 독립 검증을 승인할 수 있는 절차를 먼저 만든다. 현재 내부 프로필 숫자·스크린 동작·복원 성공은 그 범위의 증거일 뿐 모르는 재료와 임의 공정에 대한 예측 정확도 점수로 합산하지 않는다.

단계 C의 현실성은 원통형 부품 사전 및 P&ID/PCF의 의미를 활용하는 데 있다. 삼차원 중심선이 평면 밖으로 나가는 것을 처리하는 것, 임의 단면·분기·밸브 내부 형상을 처리하는 것, 고차 유동을 저차화하여 정확도를 보증하는 것은 다른 기능이다. 임의 3D topology라도 알려진 요소의 연결 조합이라면 우선 구현할 수 있지만, 미등록 부품·자유곡면·미지의 반응계수까지 확대하는 end-to-end 정확도와 예상 개발 기간: not found. F 단계의 목표도 완전 자율 물리 발견이 아닌 제한된 선언형 계약 안에서 공정 독립적인 orchestration이다.

### 7.1 즉시 만들 수 있는 실무 시험 묶음

다음은 제품 문서의 동작을 바탕으로 한 자체 시험 설계이며 아래 형상 조건은 시험 변수 제안이지 이미 검증된 범위가 아니다.

| 묶음 | 구체적 시험 | 판정 |
|---|---|---|
| CAD/STEP | 단위 변환, 회전·이동, 부품 인스턴스 복사, face split/merge, inlet/outlet tag 유실, 틈새 및 cap loop | 의미와 체적/면적을 각각 비교, 위험한 자동 대체 거부 |
| 관/엘보 | 직관, 단독 elbow, S/U 및 평면 외 상대각, 간격·r/D 변화, T junction, 다양한 지름, 유량 역전 | 수두·질량유량·손실 K의 단위와 기준 단면, 모델 버전 |
| 진공 | 긴 관/짧은 관/오리피스, 병렬 펌프, 실제 pump curve, 누설 및 방출, 천이류 전환 | gauge 위치별 압력, 목표 도달 시간, 측정 불확도 |
| 열/건조 | 다중 열원, 접촉 상태, 공급 습도 step/ramp, 잠열 양측 수지, 경계별 h 변화 | 온도 이력/잔류 수분/소비 에너지, 독립 측정과 ROM 비교 |
| 반응 | 반응면 분할/병합, 비활성 면, 비대칭 공급, 발열/흡열 | 반응량 적분, 소비·생성 성분과 열수지, 미등록 반응물 거부 |
| coupling | 대수 loop, 중복 경계, zero flow, 이벤트와 clock, rollback 미지원 FMU, time window 세분화 | 구조·초기화·수렴·상태 재현·수치 오차 계약 |
| selection | 동일 형상 다른 공정, 미등록 재료, 단위가 틀린 센서, 모델의 적용범위 바깥 | 선택/거절/확인 요청이 정답과 일치 |

근거: https://www.nist.gov/ctl/smart-connected-systems-division/smart-connected-manufacturing-systems-group/mbe-pmi-0 ; https://docs.aft.com/fathom13/Verification/Content/Verification_Models.html ; https://www.iso.org/standard/79940.html ; https://doc.comsol.com/6.4/doc/com.comsol.help.comsol/comsol_ref_heattransfer.30.66.html ; https://precice.org/configuration-coupling

### 7.2 증거의 공백과 보고서 한계

- 벤더의 PCF 탐지율, thermal ROM 가속, 고객사 열교환기 오차는 각각 다른 분모를 갖는다. 이를 하나의 SOTA 정확도로 합산하거나 프로젝트 성숙도 65점을 외부 상대 순위로 환산할 근거: not found.
- 임의 CAD 면의 물리 역할 자동 분류, 온톨로지 기반 전체 공정 모델 선택, 임의 topology vacuum network의 독립 실측 비교, 산업용 LLM의 physical selection accuracy에 대해 공개 gold/holdout/실패 로그를 모두 제공한 현장 배포: not found.
- 가까운 엘보의 상호작용 배율, 접촉 열전달계수, 흡착/반응계수, 임의 운전 조건에서 정확도를 보장하는 단일 보편 계수 범위: not found. 공정·재료·실험 조건별 등록이 필요하다.
- ISO, IEC, JEDEC, ASME 규격 전문 전체에 대한 적합성 감사는 수행하지 않았다. 공개 scope 및 미리보기만 확인한 부분이 있으며 JEDEC 사이트는 접근 제한이 있었다.
- 일부 AFT/Siemens 원문 페이지의 재열기는 cache miss/timeout이므로 검색에서 반환된 해당 공식 페이지의 본문 발췌를 이용했다. Leybold PDF는 텍스트와 공식 HTML을 대조했지만 PDF 페이지 이미지 조회는 실패했다. Molflow 알고리즘은 CERN 공개 검색 발췌를 확인했다. 원본 이미지·도표·상관식 원자료를 읽지 못한 부분은 정확한 실험 범위가 확인되지 않았다고 기재했다.
- 실제 소프트웨어 설치·실행, 원본 STEP 변환 시험, 벤더의 비공개 기술자료·가격·배포 고객 수 조사 및 독립 재현은 수행하지 않았다. 따라서 특정 상용 도구 도입이나 라이선스 구매를 권하는 보고서가 아니라 자동화 설계와 검증 방법의 비교이다.
- 사용자 요청의 실무 관점을 따르기 위해 일반 P03에서 다룬 BRepNet/AutoCFD/DAE 이론 등에 대한 상세 반복은 생략하고 필요한 연결점만 인용했다. 표준 판과 구체적인 개발 목표는 본 조사에서 확인 가능한 판을 기준으로 제안했다.

## 8. 이 관점이 우리 사례에 바꾸는 것 → 직접 근거

| 우리 사례의 변경 권고 | 직접 근거 URL |
|---|---|
| STEP 입력 후 geometry/semantic 검증 및 선택집합 round-trip을 첫 관문으로 추가 | https://www.nist.gov/services-resources/software/step-file-analyzer-and-viewer ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/wb_sim/ds_NS_importing.html |
| CAD 단독 입력과 PCF/P&ID 등 구조화 입력을 구분하고 동일 네트워크를 생성 | https://help.altair.com/flowsim/topics/internal/gui/file_menu/file_menu_import_pcf.htm ; https://docs.aft.com/fathom13metric/ImportingPipingComponentFiles.html ; https://dexpi.org/specifications/ |
| 3D elbow 그룹에 상대각·간격·상호작용 배율을 등록하고 미지원 시 대체 계산 | https://2022.help.altair.com/2022/flowsim/topics/internal/solver_technical_manual/elements/elements_tube_elements_internal.htm |
| 고정 nominal 저항과 물성 가변 상세 유동 모델을 다른 model class로 관리 | https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_Fluid_FixedResistances.html |
| 진공을 압력 regime별 선택 및 펌프 곡선·실제 게이지 위치와 연동하고 ISO 방식의 계측 검증 계획 | https://www.iso.org/standard/79940.html ; https://www.leybold.com/en/knowledge/vacuum-fundamentals/fundamental-physics-of-vacuum/how-to-calculate-vacuum-conductance |
| 열 상세 모델→축약 모델→실측의 세 비교를 분리하고 ROM 유효 HTC 범위를 저장 | https://blogs.sw.siemens.com/simcenter/embeddable-bci-rom-cfd-thermal-model/ ; https://docs.amd.com/r/en-US/xapp1377-heatsinks-thermal/Supported-Simulators-and-Simulation-Models-for-AMD-Devices |
| 온톨로지는 설비/모델 관계의 권위 계층, LLM은 후보·코드·설정 보조로 사용 | https://dexpi.org/specifications/ ; https://www.comsol.com/release/6.4/comsol-desktop ; https://ansyshelp.ansys.com/public/Views/Secured/SimAI/v000/en/SimAI_ug/SimAI_ug/C_UG_SAI_data_selection.html |
| 강결합 판단을 물리별 규칙으로 시작하고 수렴·시간 간격·잔차·rollback을 실험 | https://doc.comsol.com/6.4/doc/com.comsol.help.comsol/comsol_ref_heattransfer.30.66.html ; https://precice.org/configuration-coupling ; https://precice.org/docs/couple-your-code/step-by-step/implicit-coupling/ |
| FMU capability 검사, SSP 파라미터 누락·override와 디지털 트윈 구성 경계를 검증 | https://fmi-standard.org/docs/3.0.2/ ; https://ssp-standard.org/docs/2.0.1/ ; https://www.iso.org/standard/87426.html |
| 65점 성숙도와 무관하게 독립 실험 acceptance 및 불확도 예산을 먼저 구축, SEMI 데이터 바인딩에 연결 | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.semi.org/en/products-services/standards/information_and_control |
