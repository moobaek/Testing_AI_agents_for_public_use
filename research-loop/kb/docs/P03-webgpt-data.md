---
id: P03-webgpt-data
question_id: P03
domain: common-engine
source: webgpt-data
title: CAD 형상에서 물리 모델 고르기 · 복합물리 자동 구성 — 지금 어디까지 가능한가
origin: 공통 엔진 평가표 — CAD·위상 의미 6 · 모델 선택 6 · 자동 복합물리 구성 6
---
# P03 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# CAD 형상에서 시스템 수준 물리모델까지: 재사용 가능한 공개 검증 근거와 구현 자산

조사 기준일: 2026-11-29 (KST). 관점: 공개 데이터, 벤치마크, 재현 패키지, 오픈소스에 한정. 일반 채팅에서 직접 웹 검색 및 원 출처 확인. Deep Research 미사용.

## 0. 결론과 조사 경계

기존 P03 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P03/webgpt.md, 읽은 blob SHA 59ad5ba5842c789dc54fc3f207490496ce514d72)는 STEP/AP242/AP209, BRepNet, 열수력 모델 자동 생성, OntoCAPE, FMI, ECCO 등의 기술적 배경을 이미 검토했다. 여기서는 그 설명을 반복하기보다 실제 취득하여 검증판에 넣을 수 있는 자산과 정답의 종류를 중심으로 조사한다. 기존 문헌은 새 자산의 의미를 설명할 때만 연결한다.

**핵심 결론: 우리 엔진의 다음 단계는 더 많은 물리 모델을 추가하는 것보다, 공개 검증 자산을 이용해 CAD→물리모델→결과의 각 연결을 독립적으로 검증하는 것이다.** 공개 자산은 상당히 풍부하지만, 형상에서 공정 의도와 물리모델을 무제한 자동 선택하고 복합 물리의 실제 예측 정확도까지 한 번에 채점하는 벤치마크는 이번 검색에서 not found다. 따라서 아래 자산을 조합하여 자체 벤치마크를 만드는 것이 현실적이다. 예를 들어 NIST STEP 사례는 형상 교환, MFCAD++는 제조 특징 분할, bim2sim은 의미가 포함된 형상에서 모델 생성, Reference-FMUs는 실행 인터페이스, Leuven 열·수분 실험은 실제 물리 예측을 각각 검증할 수 있다. 이들은 동일한 종류의 정답이 아니다. 출처: https://www.nist.gov/ctl/smart-connected-systems-division/smart-connected-manufacturing-systems-group/mbe-pmi-0 ; https://doi.org/10.17034/d1fec5a0-8c10-4630-b02e-b92dc81df823 ; https://github.com/BIM2SIM/bim2sim ; https://github.com/modelica/Reference-FMUs ; https://doi.org/10.1007/s12273-024-1176-8 .

우리 현황은 사용자 제공 내부 정보로 취급한다. 고정 형상군의 진공 배기, 고체 열처리, 다공질 건조, 평면 배관 및 일정 총유량(내부 사례 10 g/s), 유입 습도 시나리오, 표면 반응과 막힌 일정 단면 채널 등이 구현되어 있다. TCLab 1,202점, 석고 흡습 37점 비교를 실시했지만 독립 실험 정확도 합격은 아직 없고 자체 성숙도 65/100, 불확실성·실측 피드백 4/10이다. 이 숫자는 내부 진척 보고이며 외부 연구의 결과가 아니다.

### 0.1 증거 등급: 서로 대체할 수 없는 정답

| 등급(본 보고서 제안) | 정답의 종류 | 무엇을 입증할 수 있는가 | 무엇을 입증하지 못하는가 |
|---|---|---|---|
| G | CAD/STEP 정답, face label, entity correspondence | 영역 추출, 형상 보존, 연결 및 특징 인식 | 물리적 운전 의도 |
| I | 시스템 구조, 명시적 intent, 사람이 작성한 모델 | 올바른 연결과 필요한 모델군 선택 | 실제 설비와의 일치 |
| N | 해석해, 독립 수치해, 제조해, 참조 솔버 | 방정식 구현, 수치 오차, 저차 모델 근사 | 현실의 물리 정확도 |
| X | FMU, SSP, 구조/이벤트/상태 테스트 | 실행 규격, 결합, 되돌리기 | 물성 또는 실험 적합성 |
| E | 측정값, 실험 조건, 측정 불확실성 | 해당 측정 조건의 예측 적합성 | 미실험 영역의 범용 정확도 |
| A | 에이전트 과제, 실행 및 비용 기록 | 자동화율, 비용, 실패 양상 | 물리 선택의 일반적 타당성 |

검증(verification)과 실험 타당성 확인(validation)의 구별은 NASA-STD-7009B (2024)의 원칙을 따른다. 위 등급 자체는 우리 사례를 위한 분류 제안이지 표준 등급이 아니다. https://standards.nasa.gov/standard/nasa/nasa-std-7009 .

자료의 공개 열람과 재배포 권한, 소프트웨어 라이선스와 데이터 라이선스, 논문 수치와 실제 다운로드 파일은 구분했다. not found는 이번 검색과 접근 범위에서 확인하지 못했다는 뜻이며, 존재하지 않는다는 뜻은 아니다. 아래 크기는 공개 배포처의 명시값 또는 명시된 사례 수이다. 바이트 크기가 확인되지 않으면 not found로 표시한다. 검색 결과와 원 배포 문서를 대조했으나 모든 파일을 내려받거나 코드를 빌드하고 우리 엔진으로 실행하지는 않았다. 따라서 본 문서의 자산은 채택 후보이지 통과 기록이 아니다.

## 1. CAD 의미정보, 특징 인식, defeaturing, 영역 추출

### 1.1 NIST MBE/PMI 시험 모델: 우선 도입할 STEP 정답

NIST의 Model-Based Enterprise/Product Manufacturing Information 시험 자산은 CAD 모델, 공차·치수, 교환 파일, 시험 결과 등을 제공한다. FTC(fully toleranced case) 6–11은 6개, STC(simplified test case) 6–10은 5개, CTC(combined test case) 1–5는 5개이며, 별도의 hole test case(HTC)도 있다. STC와 FTC의 일부는 동일 기하에 다른 PMI를 부여하는 사례여서 의도 정보의 변경과 형상의 변경을 분리하는 회귀시험 재료가 된다. 원래 비교 결과는 주로 2015년 당시 도구의 결과이므로 최신 CAD importer의 성능을 대신하지 않는다. NIST 배포 페이지는 테스트 자료에 대한 자유로운 사용을 안내하며 출처 표시 등을 요청한다. 개별 파일의 추가 조건은 확인할 것. 총 압축 크기: not found. 원 출처/취득: https://www.nist.gov/ctl/smart-connected-systems-division/smart-connected-manufacturing-systems-group/mbe-pmi-0 .

**검증 가능:** AP242 읽기/쓰기 후 형상, 제품 구조, 의미 PMI와 그래픽 PMI의 구별, 속성 유실, 동일 형상에서 의미 변화 추적. **검증 불가능:** 실제 경계조건, 물질, 펌프 역할, topology split/merge 후의 물리적 의도 상속. 이 자산의 정답에 우리 열전달/흡착 경계 역할이 자동 포함되어 있다고 보면 안 된다. AP242 표준 자체의 범위: ISO 10303-242:2025, Ed. 4, https://www.iso.org/standard/84300.html .

AP209의 경우 ISO 10303-209:2014 Ed. 2에서 분석과 설계의 연계를 명시하지만, 독립 검증 가능한 다수 공급업체의 STEP 형상–정답 분석 모델–실측 결과 전체를 함께 내려받는 공개 benchmark suite는 not found. 취득 가능한 표준 안내: https://www.iso.org/standard/59780.html ; https://www.ap209.org/introduction.html . 우리에게 필요한 것은 AP209 개념에 대응하는 분석 영역/메시/결과와 원 CAD entity 간 추적 관계이지, AP209 구현만을 독립 검증 실적으로 세는 것이 아니다.

### 1.2 B-rep 공개 데이터 목록과 차이

| 자산·출처 | 규모와 취득 | 라이선스/권리 | 검증 대상 | 알려진 한계·결함 |
|---|---|---|---|---|
| ABC: Koch et al., CVPR 2019. https://deep-geometry.github.io/abc-dataset/ | 원 논문 약 100만 CAD 모델; STEP, Parasolid 등 여러 표현과 메타데이터를 chunk 단위로 제공. 총 바이트 not found | 모델 저작권과 Onshape 공개 문서 조건 적용. 데이터 전체를 MIT로 간주할 수 없음 | 곡면/모서리 유형, 다양한 형상의 import 및 기하 처리 스트레스 | 제조·물리 역할 label 부재; 모델이 설비인지, 밀폐 유체 영역인지 보증하지 않음 |
| MFCAD, https://github.com/hducg/MFCAD | 저장소의 STEP 데이터 및 생성/처리 코드; 정확한 배포 모델 수/바이트는 이번 조사에서 not found | 저장소 MIT; 파일 단위 별도 권리 확인 필요 | 제조 특징에 대한 face 분류 | 합성 형상, 실제 공정 intent와 다름 |
| MFCAD++, Colligan et al., Computer-Aided Design 147 (2022), 103226. https://doi.org/10.1016/j.cad.2022.103226 ; https://doi.org/10.17034/d1fec5a0-8c10-4630-b02e-b92dc81df823 | 대학 데이터 배포 약 1.5 GB. train 41,766 / validation 8,950 / test 8,949 | 배포 페이지 CC BY 표기; 정확한 버전 not found | 서로 교차하는 제조 특징의 분할 | 논문 수량과 배포 split 합계 불일치(아래); 일부 위상 문제 보고 |
| MFInstSeg/AAGNet, Wu et al., Robotics and Computer-Integrated Manufacturing 86 (2024), 102661. https://doi.org/10.1016/j.rcim.2023.102661 ; https://github.com/whjdark/AAGNet | 60,000개 이상 STEP 기반 사례, semantic/instance/bottom face label, 학습·시험 코드와 가중치 접근 경로 | 코드 MIT, 데이터 별도 라이선스 not found | 의미 분류에 더해 같은 특징을 이루는 면들의 묶음 식별 | 실제 설비 도메인 전이 정확도 not found; 제조 bottom face와 물리적 boundary role을 혼동하면 안 됨 |
| CADGenBench, https://github.com/huggingface/cadgenbench ; https://huggingface.co/datasets/HuggingAI4Engineering/cadgenbench-data | 공개 문제/데이터 경로와 채점 코드; 전체 정답 비공개 부분 있음. 정확한 공개 데이터 수/바이트 not found | 코드 Apache-2.0; 전체 데이터 권리 not found | 형상 생성의 유효성, 기하 유사도, topology 및 일부 조립 조건 | 경쟁 제출 문제이지 설비 물리모델 선택/예측 대회가 아님; 비공개 정답은 독립 재채점에 제약 |

ABC 논문의 저자: Sebastian Koch, Albert Matveev, Zhongshi Jiang, Francis Williams, Alexey Artemov, Evgeny Burnaev, Marc Alexa, Denis Zorin, Daniele Panozzo, 2019, IEEE/CVF CVPR. MFCAD++: A. R. Colligan, T. T. Robinson, D. C. Nolan, Y. Hua, W. Cao, 2022, Computer-Aided Design. MFCAD++ 공식 대학 배포 설명: https://pure.qub.ac.uk/en/datasets/mfcad-dataset-dataset-for-paper-hierarchical-cadnet-learning-from/ .

**확인된 데이터 불일치:** MFCAD++ 논문은 59,655개로 설명하나 배포 페이지의 split 수를 더하면 59,665개로 10개 차이가 난다. 어느 쪽이 실제 저장 파일 수인지 이번 조사에서는 파일을 직접 집계하지 않았으므로 not found. 두 수를 임의로 수정하지 말고 archive version/hash와 실제 유효 모델 수를 별도 기록해야 한다. 또한 AAGNet 저장소의 관련 이슈 및 검사 스크립트는 기존 MFCAD++를 그대로 신뢰해서는 안 되는 이유를 보여준다(위상 유효성 및 graph 생성 실패 가능성). 문제 파일의 정확한 전체 수는 not found. 출처: https://doi.org/10.1016/j.cad.2022.103226 ; https://pure.qub.ac.uk/en/datasets/mfcad-dataset-dataset-for-paper-hierarchical-cadnet-learning-from/ ; https://github.com/whjdark/AAGNet/issues/2 ; https://github.com/whjdark/AAGNet/blob/main/dataset/crosscheck_MFCADPP.py .

AAGNet의 독립 재구현으로 공개된 저장소는 MFInstSeg에서 원 논문 수치와 자체 재현 수치로 semantic accuracy 99.15% 대 99.17%, mIoU 98.45% 대 98.46%, instance recognition F1 98.71% 대 98.73%, localization F1 95.88% 대 96.23%를 나란히 표시한다. 이는 해당 저장소 작성자의 보고이며 본 조사에서 재현하거나 심사된 독립 실험으로 인정한 것이 아니다. 저자 공식 코드와 재구현의 환경, split, label 정의를 고정해 재시험할 수 있다는 점이 가치다. 출처: https://github.com/Jmay0120/re-implementation-of-AAGNet ; https://github.com/whjdark/AAGNet . 모델 인식률을 '열전달면·입구·출구 정확도'로 바꿔 적으면 안 된다.

### 1.3 오픈 CAD 커널에서 직접 재현할 수 있는 시험

| 도구 | 취득·라이선스·규모 | 활용 및 한계 |
|---|---|---|
| Open CASCADE Technology (OCCT) | https://github.com/Open-Cascade-SAS/OCCT ; LGPL-2.1 + OCCT 예외, 상용 계약 선택 가능. tests 포함, 전체 사례 수/바이트 not found | B-rep 유효성, shape history, STEP 비교 참조. 자사 SolidCraft와 결과를 대조하되 동일 tolerance 강제 전 확인 |
| OCAF의 topological naming 및 shape evolution | https://dev.opencascade.org/doc/overview/html/occt_user_guides__ocaf.html ; OCCT 배포 | history/label 계층에서 생성·변경·삭제 관계를 기록하는 참조 구현. 임의 외부 STEP 간 의미적 대응의 정답은 제공하지 않음 |
| BRepAlgoAPI_Defeaturing | https://dev.opencascade.org/doc/refman/html/class_b_rep_algo_a_p_i___defeaturing.html ; OCCT 배포 | 지정 face를 제거하고 shape history를 검사. 해석 오차가 작아지는지 자동 판정하지는 않음 |
| Gmsh + OpenCASCADE kernel | https://www.gmsh.info/ ; https://gmsh.info/dev/doc/texinfo/gmsh.html ; GPL v2 이상 및 예외 조건, 상용 임베딩 조건 확인. 예제 파일 제공, 전체 바이트 not found | BooleanDifference/Fragments, physical groups로 fluid cavity 및 region role을 독립 재구성. Boolean 후 entity 번호를 고정 ID로 가정할 수 없음. 물리 의도 추론은 별도 |

OCCT/OCAF의 이름 추적은 편집 과정의 이력을 활용한다. raw STEP에서 이전 편집 이력이 없을 때 OCAF를 쓴다는 이유만으로 같은 의미의 face를 알아내는 것은 보장되지 않는다. Gmsh의 physical group과 Boolean 연산 결과 mapping은 이를 실험할 수 있는 도구이지 정답 자체가 아니다. 위 공식 문서와 https://www.mbx-if.org/home/cax/recpractices/ 를 참조해 자체 시험을 다음처럼 만들 것을 권한다.

- 원 CAD와 정확한 변환 관계가 알려진 편집판을 쌍으로 생성한다. rigid transform, 단위 변경, STEP entity 순서 변화, fillet, split, merge, delete/recreate를 분리한다.
- 별도 생성 oracle이 저장한 semantic role의 successor 집합을 정답으로 한다. 일대다 split과 다대일 merge를 명시하고, 의도적으로 삭제된 포트는 재연결하지 않는다.
- 원통 내부 체적, capped cavity, 다중 연결 방, 막힌 가지, 열린 shell, 틈새, 중첩 body를 생성한다. 필요한 seal/cap intent를 입력으로 준 경우와 주지 않은 경우를 다른 시험으로 분리한다.
- 제거 전후 형상 자체의 체적오차뿐 아니라 실제 목표 QoI(압력손실/온도/수분) 변화량을 비교한다. 작은 부피를 제거했다는 이유로 압력손실에 무관하다고 판정하지 않는다.

제안 지표(정답 volume V*, 면적 A*, 체적 교집합):

$$
e_V=\frac{|V-V^*|}{V^*},\quad
e_A=\frac{|A-A^*|}{A^*},\quad
IoU_V=\frac{\mathrm{vol}(V\cap V^*)}{\mathrm{vol}(V\cup V^*)}.
$$

체적 단위 m³, 면적 m². 분모 0이면 N/A 또는 별도 절대오차로 기록. 위상 정확도는 port graph의 연결 edge precision/recall, 성분 수, 필요한 cycle 수를 보고하고, 치명적인 잘못된 연결은 평균 IoU가 높더라도 탈락시키는 내부 규칙을 권한다. 원 자료: https://deep-geometry.github.io/abc-dataset/ ; https://github.com/huggingface/cadgenbench ; https://gmsh.info/dev/doc/texinfo/gmsh.html .

defeaturing의 물리 영향은 동일 boundary condition의 기준 QoI y*와 축약 QoI y_d의 차로 평가:

$$e_d=\frac{|y_d-y^*|}{\max(|y^*|,s_y)}$$

여기서 s_y는 사전 지정 물리량 단위의 양의 척도이다. 이 식은 본 보고서의 검증 지표 제안이며, 허용 가능한 feature 크기나 e_d의 보편 수치는 not found다. NASA-STD-7009B의 목적별 acceptance 원칙: https://standards.nasa.gov/standard/nasa/nasa-std-7009 .

### 1.4 표준의 실제 파일을 이용한 시험: 스펙과 알고리즘은 별도

| 표준 자산 | 취득·라이선스·규모 | 검증 목표와 공백 |
|---|---|---|
| AP242/MBx-IF persistent IDs | https://www.mbx-if.org/home/cax/recpractices/ ; 권고문서와 NIST 모델. 전체 cross-vendor edit 정답 세트와 그 라이선스 not found | ID 운반 및 exchange 추적. split/merge 의미 추론 검증은 별도 |
| AP209 | https://www.iso.org/standard/59780.html ; https://www.ap209.org/main-concepts.html ; 규격/안내. 대규모 공개 paired 사례 not found | geometry↔analysis 참조 관계 설계 |
| SysML v2 Pilot Implementation/Release | https://github.com/Systems-Modeling/SysML-v2-Release ; https://github.com/Systems-Modeling/SysML-v2-Release/releases ; EPL-2.0 배포 내용 확인, 예제와 domain library 포함. 전체 바이트 not found | 공정 요구·물리량·단위·운전 상태·관계 표현 및 파서 roundtrip. 2026-09.1 같은 교정 release가 있으므로 버전 고정. 기하 모델과 물리의 자동 연결 정답은 아님 |
| SSP 공개 스키마 및 예제 | https://github.com/modelica/ssp-standard ; https://github.com/modelica/ssp-standard/releases ; 문서 CC BY-SA 4.0, 스키마 BSD-2-Clause. 전체 사례 수 not found | system structure와 parameter/unit mapping, 버전별 schema/semantic 검증. 2.0.1 수정사항 확인. 물리적 적합성 및 안정성 보증 아님 |
| SSP Traceability 사례 | https://github.com/modelica/ssp-ls-traceability-examples ; DC motor 예제 등, 전체 데이터 크기/별도 라이선스 not found | 자산–파라미터–모델–결과 추적 관계 설계. 예제가 사용하는 SSP 버전 및 프로토타입 범위를 현행 표준과 구별 |
| FMI Reference-FMUs | https://github.com/modelica/Reference-FMUs ; 아래 4절 | 실제 실행 규약 시험 |

SysML v2, SSP 등의 공개 파일은 기술적 도구로 채택하되 문서의 버전과 코드의 버전을 함께 고정한다. 스키마 valid인데 물리적으로 잘못된 조합의 negative fixture가 필요하다. 출처: https://www.omg.org/spec/SysML/2.0 ; https://ssp-standard.org/docs/2.0.1/ ; https://fmi-standard.org/docs/3.0.2/ .

## 2. 3D→집중정수/1D 모델: 재사용 가능한 구현, 검증용 계측

### 2.1 의미 있는 geometry에서 network를 자동 생성하는 실물 코드

기존 P03의 Santillán Martínez et al., 2018, IEEE Access, DOI https://doi.org/10.1109/ACCESS.2018.2865206 은 3D plant 모델에서 동적 열수력 모델을 생성해 실험과 비교한 좋은 선례다. 하지만 이번 관점에서 필요한 원 CAD, 변환기, 정답 모델, 동일 계측 시계열을 통째로 다운로드할 수 있는 재현 패키지 및 라이선스는 not found. 따라서 직접 코드를 얻을 수 있는 다른 사례를 추가한다.

**bim2sim.** Jansen, Richter, Maier, Frisch, van Treeck, Müller, 2025, Automation in Construction 179, 106427, DOI https://doi.org/10.1016/j.autcon.2025.106427 . 비주거 건축의 IFC 기반 모델을 활용해 Modelica/TEASER와 EnergyPlus 쪽 변환을 연구한 사례다. 저자 논문은 해당 사례의 모델 생성 시간이 1시간 미만이 될 수 있음을 보고한다. 이는 일반 STEP 모델의 물리 예측오차가 1시간 또는 몇 %라는 의미가 아니다. 저장소: https://github.com/BIM2SIM/bim2sim (LGPL-3.0; clone 및 문서 예제/플러그인 사용; 총 코드 크기, 해당 논문의 전체 실험 패키지 not found). IFC에는 건물/공간/요소 등 제품 의미가 있으며 일반 raw STEP보다 입력 정보가 풍부하다. release의 공간 경계 및 fuzzy 매핑 관련 수정 사례도 버전 의존성을 보여준다: https://github.com/BIM2SIM/bim2sim/releases .

우리에게 필요한 것은 이런 변환기의 패턴이다. typed geometry entity→중간 graph→모델 템플릿으로 연결하고, 원래 요소의 ID를 생성 모델에 남긴다. 의미 없는 STEP에 적용한 자동화율과 IFC에 적용한 결과는 따로 측정해야 한다.

**uesgraphs.** 그래프/GIS 기반 도시 에너지 네트워크 도구로 graph 구조, 배관 파라미터 및 Modelica 모델 생성 관련 모듈을 제공한다. https://github.com/RWTH-EBC/uesgraphs (MIT; 전체 바이트 not found). 관련 선례 Fuchs, Teichmann, Lauster, Remmen, Streblow, Müller, 2016, Energy 117, 478–484, DOI https://doi.org/10.1016/j.energy.2016.04.023 . 모델 생성 발전 과정 참고: https://www.mdpi.com/1996-1073/15/12/4372 . 과거 논문이 평가한 버전과 현재 코드 기능이 다를 수 있으므로 실제 commit을 고정해야 한다. graph→component 모델 생성의 기준은 될 수 있으나 raw CAD의 centerline/port 인식 또는 실제 설비의 정확도 정답은 아니다.

**pandapipes.** https://github.com/e2nIEE/pandapipes ; https://github.com/e2nIEE/pandapipes/blob/develop/LICENSE ; https://pandapipes.readthedocs.io/en/latest/networks.html . 소스 및 Python 패키지 설치로 예제 네트워크를 얻는다. 공개 LICENSE는 3-clause BSD 형태의 조건을 제시한다. STANET/OpenModelica에서 변환된 네트워크, meshed/branched/교차 및 열망 등 시험 사례와 Schutterwald(1,500개 이상 주택, 약 10 km 배관 규모) 사례를 제공한다. 전체 JSON 수/바이트 및 외부 원 모델의 재배포 권리는 not found. 기하 없는 graph만 제공되는 사례는 our graph builder의 출력 형식과 수치해를 검증할 수는 있으나, geometry→graph 단계는 검증하지 못한다. 또한 두 솔버가 같은 마찰식과 비슷한 수치를 쓰면 일치해도 공통 모델오차가 남는다. 독립 실측으로 기록하지 않을 것.

**Modelica Buildings.** https://github.com/lbl-srg/modelica-buildings , BSD-3-Clause(코드/Python 도구). 조사 시 배포처에는 14.0.0(2026-10-05)이 안내되어 있다. 물리 컴포넌트, 예제, 검증 모델을 가져올 수 있는 구현 자산이다. 다만 특정 heat contact의 독립 실험 원자료와 보편적 정확도 수치는 not found. 우리 코드에서 이미 사용 중인 라이브러리이므로 같은 방정식을 재실행한 결과를 독립 실험으로 세지 않는다. 비교 대상과 종속성을 기록한다. 라이선스 원문: https://github.com/lbl-srg/modelica-buildings/blob/master/Buildings/legal.html .

**현실적인 자동화 구조(제안):**

1. IFC/STEP의 부품·region·face identity를 읽는다.
2. 단면, 중심선, junction, 용적, 표면적을 별도 추출하고 graph에 증거를 연결한다.
3. 사람이 만든 모델 또는 의미가 풍부한 입력에서 만든 graph 정답과 비교한다.
4. 동일 graph를 pandapipes, Modelica, 자체 compact model로 각각 실행한다.
5. 최종적으로 동일 형상군의 실제 실험을 비교한다.

위 3–4를 통과했다고 5까지 통과한 것은 아니다.

### 2.2 근접 엘보: 실제 측정값으로 독립 K 합산 가정을 공격

Robert D. Coffield, P. T. McKeown, R. B. Hammond, 1997, ASME Fluids Engineering Division Summer Meeting, Bettis report WAPD-T-3117, 공개 DOE 기술보고서. 취득: https://digital.library.unt.edu/ark:/67531/metadc685433/ ; https://www.osti.gov/servlets/purl/471350 . 두 엘보의 방향 및 간격을 바꿔 압력손실을 비교한 실험은 우리가 열어 둔 closely spaced elbows 문제에 직접 연결된다. 원 보고서 PDF 공개 열람 가능. 원 CSV/센서 raw archive, 파일 재배포 라이선스: not found. 표/그림의 값과 조건은 PDF에서 추출한 텍스트로 확인했으며 스크린샷 요청은 cache miss로 성공하지 못했다. 아래 수치는 도입 전 원 표를 사람이 대조해야 한다.

실험 조건(보고서 Table I–III): 관 직경 1.689 inch(약 42.9 mm), 곡률 r/D=1.2, 엘보 방향 0°, 90°, 180°, 엘보 간 거리 L_s/D=4,8,12,16,20,24,30. 추출한 Table I의 Reynolds 수 범위 221,517–1,082,552. 조건당 5개 계측점이 완전하다면 3×7×5=105점의 조합이다(설계상 계산값, 실제 유효 행 수는 not found). 일반화 가능한 전 범위 데이터가 아니다.

Darcy–Weisbach 표현(기존 P03의 ASHRAE 2025 Fundamentals, Ch.22와 연결):
$$
Re=\frac{\rho v D}{\mu},\qquad
\Delta p=\left(f\frac{L}{D}+K\right)\frac{\rho v^2}{2}.
$$
rho [kg/m³], v [m/s], D,L [m], mu [Pa·s], Δp [Pa], Darcy f 및 K 무차원. 국부손실 K는 실제 기준면의 압력손실에서 정의한 straight-pipe friction을 뺀 값이다. 두 엘보의 관측비를 다음처럼 정의할 수 있다.
$$
R_K=\frac{K_{\rm pair}}{2K_{\rm single}},\qquad
K_{\rm pair}=2K_{\rm single}R_K.
$$
출처: 위 보고서 및 https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch22/F25_Ch22_si.aspx .

보고서 U형 배열 표의 평균 R_K(추출값, 확인 필요):

| L_s/D | 4 | 8 | 12 | 16 | 20 | 24 | 30 |
|---|---:|---:|---:|---:|---:|---:|---:|
| R_K | 0.699 | 0.770 | 0.844 | 0.903 | 1.027 | 1.067 | 1.135 |

추출한 개별 Table I 값은 약 0.668–1.161 범위이다. 보고서가 사용한 고 Re 구간(Re>3×10^5)의 f≈0.01425 역시 그 실험의 마찰 계수 처리이며, 다른 표면 조도·온도·유체·관에 그대로 대입할 상수가 아니다. 위 평균값에서 L_s/D=4이면 독립 합산 기준보다 30.1% 작고, 30이면 13.5% 크다(1과 비교한 산술값, 전체 압력손실 변화가 아님). 원 자료: https://www.osti.gov/servlets/purl/471350 .

**성립 범위와 반례:** 이 데이터는 특정 곡률/배관 치수, 실험 유체와 난류 Re 영역에서 분리 엘보 K 합의 오차가 방향과 간격에 따라 양쪽 방향으로 발생할 수 있음을 보여준다. 저 Re, 압축성, 임의 3D fitting, zero-spacing extrapolation, 다른 r/D의 보편 K는 not found. 관련 후속 고 Reynolds 단일 엘보 보고서: Coffield, Hammond, McKeown, 1999, DOE 기술자료, https://digital.library.unt.edu/ark:/67531/metadc715556/ . 이 보고서 역시 새로운 Re 영역에서 별도 실험/상관식이 필요함을 보여주는 추가 자료이다.

**도입 제안:** 내부 10 g/s 배관에 바로 이 R_K를 대입하지 않는다. 먼저 일치 조건을 구현하고 측정된 개별 pair에 대해 고정 single-K, pair correlation, 독립 CFD 세 팔을 비교한다. 길이/방향/r/D를 CAD에서 회수하는 과정의 오류와 물리 상관식 오차를 분리한다. 보고서 PDF 숫자를 전사해 사용한다면 원 페이지, 원 표, 추출자, 전사 검증자, 단위, 원본 SHA를 기록한다. 보간 영역 밖은 미지원 또는 독립 CFD 후보로 처리한다.

### 2.3 FDA CFD 검증 데이터: 형상과 실측을 함께 가진 강한 참조

FDA Regulatory Science Tool RST24CV11.01, 2024, https://www.fda.gov/medical-devices/regulatory-science-tools-catalog/benchmark-dataset-validating-computational-fluid-dynamic-cfd-simulation-blood-flow-through . nozzle과 centrifugal pump의 2개 대표 형상에 대한 pressure/velocity/PIV 실측 및 서로 다른 실험실 자료를 제공하는 CFD benchmark이다. 공개 geometry 및 실험 자료 연결을 통해 취득할 수 있다. 관련 FDA 공개 코드/자료 저장소: https://github.com/OSEL-DAM/CFD-and-Blood-Damage-Benchmarks . 저장소 전체 바이트, 개별 데이터 파일의 명확한 재배포 라이선스는 not found; 배포 시 각각 확인한다.

관련 저자 연구: Hariharan et al., 2011, Journal of Biomechanical Engineering, DOI https://doi.org/10.1115/1.4003440 ; 후속 다기관 검증 관련 DOI https://doi.org/10.1007/s13239-018-00378-y . 실험실 간 편차는 평균 곡선을 완전한 진리로 놓지 말아야 함을 보여주는 데이터의 특징이다. 이 자산은 우리 산업 배관과 동일한 물리 조건이 아니며, 공기·진공·임의 엘보 K로의 전이는 입증되지 않았다. 그럼에도 CAD에서 유체 domain과 inlet/outlet을 구성해 속도, 압력차, 유량 보존을 비교하는 독립 reference case로 유용하다. 정확한 계측 수와 불확실성 수치 범위는 파일별로 취득 후 확정하며 이번 조사에서는 not found로 둔다.

### 2.4 진공 conductance: Molflow+의 수치 참조와 실험 공백

CERN Molflow+는 molecular-flow geometry를 particle Monte Carlo로 다루는 도구이다. 공식 배포/문서: https://molflow.docs.cern.ch/ ; https://gitlab.cern.ch/molflow_synrad/molflow . 공개 upstream은 이번 조사에서 직접 접근 오류(403)로 최신 LICENSE를 확인하지 못했다. 2017년 개발자 포럼은 freeware와 비공개 코드를 언급했으나 이후 소스 접근 관련 설명이 바뀌었다. https://molflow-forum.web.cern.ch/t/about-molflow-license/165 ; https://molflow-forum.web.cern.ch/t/molflow-installation-trouble/525 . 공개 연구용 fork는 GPL-2.0-or-later 문구를 포함한다: https://github.com/iBaer/molflow-phd-fork . 이 fork의 라이선스를 최신 공식 바이너리의 라이선스로 확대하지 않는다. upstream 라이선스 및 공식 예제 파일의 정확한 총 크기 not found. 공식 문서 및 구체적 관 conductance 계산 안내: https://molflow-forum.web.cern.ch/t/conductance-calculation/115 .

분자류 조건의 개구 conductance:
$$
\bar v=\sqrt{\frac{8RT}{\pi M}},\qquad
C=\frac{A\bar v}{4}\tau.
$$
C [m³/s], A [m²], T [K], R [J/(mol·K)], M [kg/mol], 평균 분자속도 vbar [m/s], transmission probability tau 무차원(0–1). 등온 단일 기체의 충돌 없는 분자류, 명시한 표면 산란 조건이 적용되는 수치 기준이다. long tube 상관식과 Monte Carlo의 기준: CERN-2024-003 https://cds.cern.ch/record/2929324/files/document.pdf 및 위 CERN 포럼.

입사 분자를 독립 Bernoulli 시행으로 단순화하면 표준오차는
$$\hat\tau=N_{\rm pass}/N,\quad s_{\hat\tau}=\sqrt{\hat\tau(1-\hat\tau)/N}.$$
이는 독립 표본 가정에서의 계산식이다. Monte Carlo 실무 설정이 동일 가정을 충족하는지는 기록해야 한다. 모델 선택 및 geometry reduction 자체의 오차는 이 표준오차에 포함되지 않는다.

등온 고정 용적 V에서 일정 가스 부하 Q, 일정 유효 pumping speed S_eff의 자체 해석해 검증:
$$
V\frac{dP}{dt}=Q-S_{\rm eff}P,\qquad
P(t)=Q/S_{\rm eff}+(P_0-Q/S_{\rm eff})e^{-S_{\rm eff}t/V}.
$$
V [m³], P [Pa], t [s], Q [Pa·m³/s], S_eff [m³/s]; 선형 molecular-flow conductance C 및 pump speed S가 직렬일 때 1/S_eff=1/C+1/S. Q 또는 S가 시간·압력에 의존하면 위 해를 그대로 사용하지 않는다. 해석식은 위 물질 수지의 직접 결과. 참조: https://cds.cern.ch/record/2929324/files/document.pdf .

단계별 시험:
- 간단한 관/개구/다중 chamber의 C를 해석식 및 Molflow 결과와 비교.
- 원 CAD에서 mesh를 만들고 transmission, volume, port area를 비교. mesh orientation과 surface scattering 설정을 명시.
- 독립 펌프 속도 곡선 및 outgassing 측정, pressure gauge 위치·교정 정보가 함께 있는 pump-down 계측으로 별도 validation.

마지막 단계의 arbitrary CAD+pump+outgassing+pressure time series를 통째로 공개한 데이터셋은 not found. 따라서 Molflow 비교는 N(수치 참조)이지 E(실험)로 채점하지 않는다. continuum/transition regime까지 Molflow molecular solver로 검증하는 것도 부적절하다. Knudsen 수 Kn=lambda/D_h (lambda [m] 평균 자유행로, D_h [m] 특성 길이)를 gate에 넣되, 특정 허용오차를 보장하는 우리 형상군의 Kn 경계 수치 및 계수 범위는 독립 검증 전 not found.

### 2.5 열·수분 결합: 가장 우선할 신규 독립 실험

Dang, Janssen, Roels, 2024, Building Simulation 17, 1893–1907, DOI https://doi.org/10.1007/s12273-024-1176-8 . 서로 다른 다층 건축 assembly에 대해 열·수분 전달을 함께 계측한 실험이다. 같은 batch의 재료 물성, 실험 경계 및 측정량을 제공하는 것이 중요하다. 자료에는 calcium silicate, mineral wool, wood fiber, vapor barrier 관련 서로 다른 구성 4개가 있고, 경계 전달 계수/조건과 온도, 상대습도, 열류 등 비교를 위한 정보가 있다. 실측과 물성의 배포 경로: https://zenodo.org/records/10998834 . 검색된 레코드 메타데이터의 파일 2개는 XLSX 약 172.7 kB 및 2.3 MB, 전체 약 2.4 MB. Zenodo 원 레코드 직접 열람은 429로 실패했으므로 다운로드·행 수 검증은 못했다. 정확한 데이터 라이선스, 표본 수 및 MD5 직접 대조는 not found. 원 논문 및 레코드에서 확인한 범위만 채택할 것.

후속 국제 비교: Dang et al., 2025, Building and Environment 276, 112867, DOI https://doi.org/10.1016/j.buildenv.2025.112867 . 19개국 38개 그룹이 참여한 2023–2024 round robin에서 열 응답과 수분 응답을 비교하고, 수분 예측이 열 예측보다 어려우며 물성 처리 등에 민감한 결과를 보고한다. 정확한 팀별 NRMSE, Pearson 계수, 재료별 전달계수의 수치 범위는 이번 조사에서 확보하지 못했으므로 not found. 따라서 '이 데이터로 우리 엔진이 몇 % 정확해진다'는 예측은 하지 않는다.

**왜 현재 37점 석고 데이터보다 좋은 보완인가?** 우리의 목표는 단순 흡습 등온선 적합이 아니라 온도와 수분을 동시에 맞추는 것이기 때문이다. 이 데이터는 독립 물성, 경계 및 여러 응답을 연결한다. 다만 건축재 및 준정상 경계 조건의 연구로, 반도체 건조·고온 급속 건조·표면 반응·진공에 바로 외삽할 수는 없다. 기존 37점의 값을 폐기하지 않고 sorption law 단위 시험으로 분리한다.

**HAMSTAD benchmark.** Hagentoft et al., 2004, Journal of Thermal Envelope and Building Science 27, 327–352, DOI https://doi.org/10.1177/1097196304042436 . 다섯 가지 heat-air-moisture 수치 비교 문제(해석해 한 개와 참여 솔버 consensus 네 개)를 제시. 구현 결과 비교 자료: https://bauklimatik-dresden.de/en/software/delphin/documentation/validation-of-calculation-algorithms-with-the-hamstad-benchmarks/ . PDF/문서 및 도표를 참고해 재구성 가능. 독립 raw measurement, 코드/모든 기준 파일의 패키지 라이선스, 바이트 not found. consensus는 측정이 아니라 수치 검증이다. Leuven 실험을 실행하기 전에 HAMSTAD류 수치 테스트로 transport implementation 오류를 줄이는 순서를 권장한다.

열-수분 모델의 적분 보존식(검증 목적의 일반 형태):
$$
\frac{dM_w}{dt}=\sum_j \dot m_{w,j},\qquad
\frac{dU}{dt}=\sum_j \dot Q_j+\sum_j \dot m_j h_j+\dot W .
$$
M_w [kg] 물 총량, U [J] 제어체적 총 내부 에너지, mdot [kg/s] 유입 양수, h [J/kg] 유입/유출 엔탈피, Qdot 및 Wdot [W] 열/일의 유입. 예를 들어 물질 전달을 증발잠열의 체적 source로 따로 쓰는 모델에서는 수송 엔탈피와 증발열을 중복 합산하지 않아야 한다. 계측 대상은 저장된 물 질량, 표면 RH, 열류 [W/m²], 재료 내부 온도 및 시간 [s]이다. 이 식은 보존 기준의 제안이며, 구체적인 HAMSTAD/Leuven 방정식과 constitutive relation은 위 원문에 맞춰 가져온다.

집중정수 고체:
$$
R_{\mathrm{th}}=L/(kA),\quad C_{\mathrm{th}}=\rho c_p V,\quad
C_i \dot T_i=\sum_j (T_j-T_i)/R_{ij}+\dot Q_i.
$$
R_th [K/W], C_th [J/K], k [W/(m·K)], c_p [J/(kg·K)], rho [kg/m³], A [m²], L [m], T [K]. contact의 경우 R_contact=1/(h_c A), h_c [W/(m²·K)]가 접촉재료, 압력, 표면 조건과 함께 독립적으로 필요하다. Bi=hL_c/k를 근사 regime 지표로 쓸 수 있지만 특정 오차를 보장하는 보편 경계가 아니다. 기존 P03의 Simpson, Wrobel, Mellor, 2014, IEEE Transactions on Magnetics, https://doi.org/10.1109/TMAG.2013.2282047 은 특정 linear actuator의 자동 열회로 및 실험을 보여준다. 해당 논문의 완전한 CAD/mesh/물성/시계열 공개 패키지와 모든 접촉의 h_c 범위는 not found. 우리 CAD 열접촉의 독립 E 등급 데이터도 별도로 확보해야 한다.

### 2.6 가변 물성 및 표면 반응: 검증 자산은 있으나 임의 표면의 실측은 부족

| 도구 | 취득·크기·라이선스 | 검증 범위와 공백 |
|---|---|---|
| CoolProp | https://github.com/CoolProp/CoolProp ; https://coolprop.org/coolprop/HighLevelAPI.html ; 공개 소스 및 Python/C++ 등 wrapper. MIT 라이선스 원문을 배포 시 확인. 전체 데이터 바이트 not found | P,T,조성 상태에서 물성 계산의 대조, phase/saturation/derivative 경계 시험. 동일 EOS를 쓰는 두 구현의 비교는 독립 실험 아님 |
| Cantera | https://github.com/Cantera/cantera/blob/main/License.txt ; BSD-3-Clause, 배포 예제 및 메커니즘. 전체 바이트 not found | heterogeneous reaction/kinetics, gas–surface coupling 및 에너지 수지 참조. 임의 B-rep의 실제 반응/확산 검증은 아님 |

CoolProp은 물성 함수를 명시적인 상태 입력에서 얻는 API를 제공하고, 문서의 예에서는 물의 101325 Pa 포화온도가 약 373.1243 K이다. 이 수치는 데이터 및 backend에 따른 API 예시 출력이며, 모든 온도/압력의 accuracy 보장이 아니다. single-phase 미분 API를 two-phase 상태에서 그대로 적용하지 말고 각 fluid의 상태·물성 유효범위 및 phase flag를 기록한다. https://coolprop.org/coolprop/HighLevelAPI.html . 우리 엔진은 고정 rho, mu, cp 모델과 물성 변화 모델을 분리하고, mass flow→volume flow 변환에 동일 상태의 밀도를 썼는지 시험해야 한다. 모든 기체의 보편 rho, mu, cp 범위는 not found(상태와 기체에 따라 다름).

Cantera의 catalytic combustion 예제(3.2): https://www.cantera.org/3.2/examples/matlab/catalytic_combustion.html . 예제에서 길이 10 cm, platinum 표면 900 K, 유입 300 K, gas mass flux 0.06 kg/(m²·s), 압력 1 atm 조건을 사용한다. 원 kinetic mechanism 관련 Deutschmann et al., 1996, 26th Symposium (International) on Combustion, 1747–1754(예제 문서 참조). 표면온도가 주어진 사례이므로 reaction heat를 자유 응답으로 예측한 실험 데이터로 분류하지 않는다.

예제의 모델링 요소와 연결할 물리식:
$$
k_j(T)=A_j T^{b_j}\exp[-E_j/(RT)],\quad
\dot Q_{\rm rxn}=-A_s\sum_j \Delta H_j r_j.
$$
E_j, Delta H_j [J/mol], T [K], A_s [m²], r_j [mol/(m²·s)] (표면 순반응속도), Qdot_rxn [W]. A_j와 k_j의 단위는 반응 차수 및 정의에 따라 달라진다. 표면 site balance와 gas species flux도 확인한다. Cantera 예제의 특정 mechanism file 및 온도 의존 범위를 고정하고 다른 재료에 값을 전용하지 않는다. 보편적인 surface adsorption coefficient, 반응열/활성화 에너지 범위 및 arbitrary blind channel의 paired 실측 benchmark는 not found. 현재 uniform surface, 일정 단면 channel의 해석·수치 검증은 진행 가능하나 arbitrary surface topology+reaction heat+시간변화 공급의 독립 E 자산은 별도 탐색/실험이 필요하다.

## 3. 물리모델 선택: 공개 ontology, 규칙 구현, 에이전트 벤치마크

### 3.1 지식 자산과 검증의 범위를 분리

| 자산 | 취득·규모·권리 | 우리에게 검증 가능한 것 | 확인된 한계 |
|---|---|---|---|
| OntoCAPE | RWTH 공식 배포 https://www.avt.rwth-aachen.de/cms/avt/forschung/sonstiges/software/~ipts/ontocape/?lidx=1 ; 62개 OWL 파일, GPL 표기(정확한 버전 not found), 설문/다운로드 안내 | process, equipment, material, mathematical model 관련 concept와 관계를 schema에 매핑 | 구 배포의 local path/URI 설정 필요. CAD 입력→적합 모델 정답 데이터 not found |
| EMMO | https://github.com/emmo-repo/EMMO ; CC BY 4.0, ontology 소스; 전체 바이트 not found | 물리적 개체, 재료, 측정의 공통 개념/관계를 정합화 | 특정 설비의 boundary-role inference accuracy 없음 |
| The World Avatar ontology | https://github.com/TheWorldAvatar/ontology ; MIT 저장소, 전체 ontology/instance 수 not found | 공개 지식 그래프의 schema 및 IRI 참조 테스트 | redirect/import 관련 issue가 있어 원격 의존성을 pin해야 함: https://github.com/TheWorldAvatar/ontology/issues/46 |
| Physics-based Simulation Ontology(PSO) | Cheong & Butscher, 2019, Journal of Engineering Design, https://doi.org/10.1080/09544828.2019.1644301 ; https://www.research.autodesk.com/publications/physics-based-simulation-ontology-an-ontology-to-support-modelling-and-reuse-of-data-for-physics-based-simulation/ | 현상/solver-specific 정보 분리의 schema 참조 | 공식 기계판독 전체 OWL+정답 corpus의 다운로드/라이선스/규모 not found |
| bim2sim, AAGNet | 1–2절의 실제 코드 | 도메인 rule/feature inference→구성 정보 생성 | 공정 독립 물리모델 선택의 평가 결과는 not found |

OntoCAPE 참고 논문: Morbach, Wiesner, Marquardt, 2009, Computers & Chemical Engineering 33(10), https://doi.org/10.1016/j.compchemeng.2009.01.019 . 설치가 가능한 ontology와 실제 정답이 있는 selector benchmark는 다르다. 선택 결과가 논리적으로 consistent인 것과 물리 방정식이 적용 가능한 것도 다르다.

우리 구현에 권장하는 검증용 registry 필드: phenomenon, role, geometry prerequisites, required materials/units, independent measurements, state variables, conservative ports, regime bounds, reference case IDs, calibration/validation split, fallback, solver implementation, version/hash. OWL schema와 입출력 검증용 명시적 제약/규칙을 나눠 test한다. 예컨대 sealed gas cavity를 보고 vacuum candidate를 제안할 수 있지만 pump port, 기체, pressure target 및 regime이 없어도 배기 모델을 자동 합격시키면 안 된다. Ontology lookup 실패와 물리조건 실패를 다른 error code로 기록한다. 근거가 되는 표현의 원천은 위 OntoCAPE/EMMO/PSO이며 필드 목록은 본 보고서의 제안이다.

### 3.2 SimulCost: LLM 파라미터 탐색을 실제 비용으로 시험

Yadi Cao, Sicheng Lai, Jiahe Huang, Yang Zhang, Zach Lawrence, Rohan Bhakta, Izzy F. Thomas, Mingyun Cao, Chung-Hao Tsai, Zihao Zhou, Yidong Zhao, Hao Liu, Alessandro Marinoni, Alexey Arefiev, Rose Yu, 2026, ICML, Proceedings of Machine Learning Research 306, 11206–11254. 논문: https://proceedings.mlr.press/v306/cao26g.html ; 소스 및 데이터: https://github.com/Rose-STL-Lab/SimulCost-Bench .

공개 논문/README에 따르면 단일 초기 선택 2,643과 반복 조정 2,304 과제, 정규 비교용 11개 simulator를 제공한다. 저장소의 12개라는 표현과 모순으로 단정할 필요는 없다. 논문은 wall-clock만 측정 가능한 12번째 production plasma code를 별도 보고한다고 명시한다. 코드 Apache-2.0, 개별 simulator/데이터의 추가 권리는 별도 확인(통합 데이터 독립 라이선스 not found). 재귀적 submodule clone과 환경 구축이 필요하며 README의 예시 저장 공간은 기본 cache 약 22.5 GB, 전체 약 328 GB. 실제 버전별 다운로드 총량은 not found. 접근 가능한 경량 정적 benchmark부터 시험을 권장한다.

논문의 보고 결과:
| 조건 | 저자 보고 |
|---|---|
| 단일 시도 | 성공률 45–62% |
| 엄격한 정확도 요구의 단일 시도 | 34–50% |
| 반복 조정 | 66–81% |
| 반복 조정 비용 | 기존 scanning보다 1.5–2.7배 느린 것으로 보고 |

출처: https://proceedings.mlr.press/v306/cao26g.html . 각 범위는 저자 실험의 여러 모델/조건에서의 값이며 우리 selector의 정확도는 아니다. 논문은 목적함수와 비용이 정의된 parameter tuning을 평가한다. raw CAD에서 물리 종류를 고르는 과제, 임의 multi-physics의 실험 타당성 확인, safe abstention의 end-to-end 능력을 입증하지 않는다.

**우리 사례에 직접 적용할 점:** setpoint 검색에서 성공률만 보고하지 않고 후보 물리 평가 횟수, 실제 solver CPU/wall time, memory, 실패 재시도 비용 및 constraint satisfaction을 함께 기록한다. 동일 정확도/시간 예산의 단순 grid/DOE 또는 수치 최적화 baseline과 비교한다. 모델 선택과 parameter fitting을 별도 시험으로 유지한다.

### 3.3 CAD/CAE 자동화 benchmark 및 경쟁 문제의 제한

CADGenBench의 공개 채점 코드 및 문제는 형상이 유효한가, 목표 형상과 유사한가, 조립 제약을 충족하는가를 평가하는 데 유용하다. 출처: https://github.com/huggingface/cadgenbench . 일부 정답이 비공개이므로 우리 검증판에는 정답 접근 가능한 subset과 별도로 생성한 metamorphic 사례를 활용한다. 경쟁 순위가 물리 정확도를 대변하지 않는다는 것은 이 채점 목적에서 도출되는 결론이다.

또 다른 공개 후보 CADFEM-Bench v1.9 (배포자 설명, 심사 논문 여부 not found): https://huggingface.co/datasets/Conditiondark/cadfem-bench . 배포자 메타데이터상 217 active task, 64 primary publisher task, 135 graded output 등 원천과 채점 범위가 서로 다르다. 전체 task가 모두 독립 실측에서 유래했다고 해석하지 않는다. 데이터 라이선스 및 정답의 완전성에 대한 독립 감사 not found. 공개 실패 양상에는 부적절한 모드 선택과 조기 종료 등이 보고되나, 배포자 결과를 재현하지 않았으므로 특정 모델 성능을 확정하지 않는다. CAE task dataset의 provenance(논문 출처/제조 문제/합성 문제) 및 metric을 분리하는 참고자료로 제한한다.

기존 P03의 AutoCFD 및 ModSolAgent 논문은 해당 CAE workflow 성과가 보고된 자료이다. 원 보고서의 수치 반복 대신, 실제 repo/데이터/solver 조건을 확인해야 하는 기준 사례로만 남긴다: Dong, Lu, Yang, 2025, Theoretical and Applied Mechanics Letters, https://doi.org/10.1016/j.taml.2025.100594 ; Li et al., 2026, IEEE Transactions on Industrial Informatics, https://doi.org/10.1109/TII.2026.3669495 . 두 연구의 전체 public reproducibility package와 raw arbitrary CAD 실험 정답은 이번 조사에서 not found.

**선택기 benchmark를 자체 제작할 때:** 같은 형상에 상반된 운전 의도(열원/단열면, 펌프/벤트, 유입/유출, inert/catalytic)를 붙이는 counterfactual pair를 반드시 포함한다. geometry-only 모드에서는 ambiguous가 옳은 답일 수 있다. 규칙/ontology/learning/LLM의 역할을 모두 비교하되, 가능한 모델군이 여러 개라면 admissible set을 정답으로 하고 사용자가 요구한 정확도·비용 범위에서 선택하도록 한다. 실제 공장 geometry의 독립 정답은 아직 not found이므로 합성 사례와 실측 사례를 혼합 점수로 숨기지 않는다.

## 4. 자동 복합물리 결합: 공개 실행·수치 회귀시험

### 4.1 FMI/Modelica 시험의 즉시 사용 가능한 목록

| 자산 | 취득/라이선스/크기 | 할 수 있는 검증 | 못 하는 검증 및 주의점 |
|---|---|---|---|
| Reference-FMUs | https://github.com/modelica/Reference-FMUs ; https://github.com/modelica/Reference-FMUs/releases ; BSD-2-Clause, source + release binary. release별 총 바이트 not found | BouncingBall(event), Dahlquist(stability), Feedthrough(algebraic), Stair, Resource, StateSpace 배열, Roberts DAE, VanDerPol 등 | 예제 물리의 실험 정확도 보증은 아님. v0.0.42 등 release 수정사항이 있어 버전 고정 |
| FMI Cross-check repository | https://github.com/modelica/fmi-cross-check ; https://github.com/modelica/fmi-cross-check/blob/master/FMI-CROSS-CHECK-RULES.md ; 2022 archived 자료. FMU/reference CSV 등. 전체 크기·모든 공급사 FMU 재배포 라이선스 not found | exporter/importer 교차실행, known failed/rejected 사례 | reference CSV는 원 exporter의 계산 결과, 독립 실측이 아님; nofmu/실패 상태를 제외하고 성공률을 부풀리면 안 됨 |
| Modelica Compliance | https://github.com/modelica/Modelica-Compliance ; 모델 및 expected-pass/fail annotation. 전체 수/정확한 라이선스 not found | balance, initialization, connector overconstraint, stream 의미의 positive/negative test | 일반 compiler conformity suite이며 CAD→model 선택 실험은 아님 |
| MasterSim | https://github.com/ghorwin/MasterSim ; https://bauklimatik-dresden.de/en/software/mastersimulator/documentation/ ; BSD-3-Clause. 예제 및 소스; 전체 수/바이트 not found | FMI 1/2 Co-Simulation, Gauss-Jacobi/Seidel/Newton 결합, 가변 macro-step, 지원 FMU의 rollback 비교 | FMI 3.x 전용 기능의 자동 지원을 가정하지 않음; 성능은 FMU 및 사례 조건에 의존 |
| SSP 예제와 schema | 1.4절 URL | FMU mapping, parameter/units, 연결/포장 구조 | schema 통과를 물리 안정성으로 해석할 수 없음 |

Reference-FMUs를 release에서 내려받거나 저장소에서 CMake로 빌드하여 사용한다(공식 build 안내 확인). FMU 별 capability flag와 platform, FMI version, ME/CS 종류를 따로 기록한다. FMI 3.0.2의 규격 원문: https://fmi-standard.org/docs/3.0.2/ . Cross-check 사례에서 skip, unsupported, rejected, mismatch를 분모에서 조용히 제외하지 않는다. 명시적으로 지원 범위인 사례의 합격률과 전체 coverage를 동시에 발표한다.

### 4.2 DAE와 모델 구성의 오류를 시험하는 방법

Modelica 연결 규칙(규격: https://specification.modelica.org/maint/3.7/MLS.html ; https://specification.modelica.org/master/connectors-and-connections.html ) 및 Modelica Compliance를 바탕으로 다음 시험판을 만든다. 이 목록은 규격의 공식 시험 목록 전체가 아니라 우리 composition validator를 위한 제안이다.

- flow/potential connector 단위 불일치와 방향 부호 오류.
- source 없는 고립부, 두 이상적인 source가 같은 상태를 강제하는 경우, 동일 balance 식 중복.
- acausal graph의 algebraic loop, index reduction 및 consistent initial state, stream mixing/역류.
- direct feedthrough FMU 두 개의 loop. FMU state 접근 가능/불가능한 경우.
- dynamic boundary의 step/ramp, 이벤트 전후 저장 및 복원, rollback 불가 FMU에 대한 사전 거부 또는 별도 orchestration 정책.

선형화한 fixed-point coupling z=g(z)의 국소 수렴 기준을 예로 들면
$$
J=\partial g/\partial z,\qquad \rho(J)<1
$$
일 때 적절한 국소 조건에서 반복이 수렴한다. rho(J)는 spectral radius, 무차원이다. 이것은 고정점 반복의 국소 충분조건이며 비선형 결합의 전역 보장이나 모든 master의 보편 threshold가 아니다. MasterSim의 반복 전략을 비교 대상으로 삼되, 실제 장치의 coupling strength를 자동 판별하는 공개 범용 oracle은 not found. 소스: https://bauklimatik-dresden.de/en/software/mastersimulator/documentation/ ; https://github.com/ghorwin/MasterSim .

### 4.3 time stepping, 강결합, 상태 복원: 정량화한 공개 회귀시험

Dahlquist test equation(Reference-FMUs에 대응):
$$
\dot x=\lambda x,\qquad x(t)=x_0 e^{\lambda t}.
$$
lambda [1/s], H [s] communication step. 단순 explicit Euler 적용을 기준으로 직접 유도하면 amplification factor는 1+H lambda이고, lambda<0 실수에서 안정성은
$$|1+H\lambda|<1\ \Longleftrightarrow\ 0<H<2/|\lambda|.$$
이는 해당 단순 적분법의 시험 기준이지 FMU 내부 solver 및 모든 co-simulation master의 안정 한계가 아니다. https://github.com/modelica/Reference-FMUs . 이 사례에서부터 H,H/2,H/4 sweep을 수행해 solver 내부 tolerance와 communication step 오차를 분리한다.

결합 에너지 residual의 계산 예:
$$
\delta E_k=-\int_{t_k}^{t_{k+1}}(P_A(t)+P_B(t))dt,\qquad
P_A=e_Af_A,\;P_B=e_Bf_B.
$$
양수 방향을 두 subsystem으로 유입으로 맞춘 power bond, P [W], delta E [J]. 누적 및 절대 residual을 따로 기록한다. 기존 P03의 Sadjina et al., 2017, Engineering with Computers, DOI https://doi.org/10.1007/s00366-016-0492-8 의 ECCO 방식과 연결된다. 원 논문의 보고값을 모든 물리 결합으로 일반화하지 않는다. 이 에너지 지표만으로 온도, 압력, 수분 또는 제어 이벤트의 정확도를 보증할 수 없다.

우리 replay의 추가 시험 제안:
- 동일 초기 상태의 uninterrupted 0→60 s와 0→30 s 저장/복원→60 s를 비교. 동일 communication schedule로 실행한 경우 및 이후 schedule이 달라지는 경우를 분리.
- FMU state뿐 아니라 simulation clock, event queue, material inventories, controller/integrator state, random seed, coupling history, parameter revision, CAD role binding을 포함한다.
- FMI의 canGetAndSetFMUState 및 관련 serialization 능력을 실제 metadata와 동작으로 검증. 미지원이 명시된 FMU를 억지로 직렬화하지 않는다. 출처: https://fmi-standard.org/docs/3.0.2/ .
- 정확히 동일한 플랫폼과 실행환경에서의 bitwise 일치 여부, 다른 환경에서의 허용오차 내 일치 여부를 구분한다. tolerance 숫자는 우리 사용 목적에 맞게 사전 등록한다. 전체 제조 엔진에 적용되는 universal tolerance는 not found.

## 5. 평가 설계: '실행 성공'을 넘어서는 검증판

### 5.1 공개 자산 묶음의 정답 층과 우선순위

| ID(제안) | 공개 자산 | 평가 등급 | 우리 코드에서 첫 번째 시험 |
|---|---|---|---|
| P03-G01 | NIST STEP/PMI, ABC | G | import/export, 단위, geometry metrics, role loss |
| P03-G02 | MFCAD++, MFInstSeg, OCCT/Gmsh | G | invalid shape 분류, feature/instance, fluid cavity, edit lineage |
| P03-I01 | SysML v2/SSP, OntoCAPE/EMMO, bim2sim | I | typed graph 및 model registry mapping, unsupported intent |
| P03-N01 | HAMSTAD/해석해, Modelica Buildings | N | thermal/moisture의 수치 구현 |
| P03-N02 | uesgraphs/pandapipes | N/I | arbitrary connected graph 및 solver-to-solver 검증 |
| P03-E01 | Coffield DOE 엘보 실험 | E | matched 조건의 compound fitting 및 K |
| P03-E02 | Leuven 데이터+round robin | E | 열/수분의 동시 예측 |
| P03-E03 | FDA nozzle/pump benchmark | E | CAD fluid domain+측정 압력/속도 |
| P03-N03 | Molflow, Cantera, CoolProp | N | vacuum, surface kinetics, variable properties |
| P03-X01 | Reference-FMUs, Compliance, Cross-check, MasterSim | X/N | 결합·초기화·step·복원 |
| P03-A01 | SimulCost, CADGenBench | A/G | 설정값 탐색 비용, 기하 생성 평가 |

원 출처(위 표 각 행의 구체적인 취득/라이선스/한계는 앞 절):
https://www.nist.gov/ctl/smart-connected-systems-division/smart-connected-manufacturing-systems-group/mbe-pmi-0 ; https://deep-geometry.github.io/abc-dataset/ ; https://doi.org/10.17034/d1fec5a0-8c10-4630-b02e-b92dc81df823 ; https://github.com/whjdark/AAGNet ; https://github.com/BIM2SIM/bim2sim ; https://doi.org/10.1177/1097196304042436 ; https://pandapipes.readthedocs.io/en/latest/networks.html ; https://www.osti.gov/servlets/purl/471350 ; https://doi.org/10.1007/s12273-024-1176-8 ; https://zenodo.org/records/10998834 ; https://www.fda.gov/medical-devices/regulatory-science-tools-catalog/benchmark-dataset-validating-computational-fluid-dynamic-cfd-simulation-blood-flow-through ; https://molflow.docs.cern.ch/ ; https://www.cantera.org/3.2/examples/matlab/catalytic_combustion.html ; https://coolprop.org/coolprop/HighLevelAPI.html ; https://github.com/modelica/Reference-FMUs ; https://github.com/modelica/Modelica-Compliance ; https://github.com/modelica/fmi-cross-check ; https://github.com/ghorwin/MasterSim ; https://proceedings.mlr.press/v306/cao26g.html ; https://github.com/huggingface/cadgenbench .

### 5.2 각 단계에 맞는 채점식(자체 평가 제안)

**형상/의미:** G 정답에서 class별 precision P=TP/(TP+FP), recall R=TP/(TP+FN), F1=2PR/(P+R), IoU=TP/(TP+FP+FN). TP/FP/FN 단위는 면 개수 또는 edge 개수로 명시한다. face 개수와 면적 가중 F1을 따로 기록. critical port, heating surface, evaporating surface, contact pair는 각각 따로 집계한다. macro 평균과 rare class 분모를 함께 표시한다. zero denominator는 N/A로 사전 정의. 기존 공개 분할 benchmark의 역할 정의: https://github.com/whjdark/AAGNet . geometry family 및 생성 template별로 split을 분리하고 동일 모델 편집판이 train/test 양쪽에 섞이지 않게 한다.

**선택:** 전문가가 case i의 허용 가능한 모델군 집합 A_i를 미리 지정한다. 예측 m_i가 A_i 안에 있는지, 또는 ambiguity 때문에 abstain이 정답인지 판정한다. N_all 전체 입력 수, N_answer 응답/자동 선택 수, N_wrong 자동 선택 중 오답 수, N_unsafe 물리 validity 위반 자동 선택 수:
$$
coverage=N_{\rm answer}/N_{\rm all},\quad
selective\ risk=N_{\rm wrong}/N_{\rm answer},\quad
unsafe\ rate=N_{\rm unsafe}/N_{\rm all}.
$$
분모가 0이면 정의되지 않는다고 보고한다. coverage가 0인 selector를 완벽한 모델 선택기로 인정하지 않는다. 정확도 조건과 자동화 비용을 동시에 평가하는 접근에 참고: https://proceedings.mlr.press/v306/cao26g.html . 이 수식 및 선택 gate는 내부 제안이다.

**구성 및 수치:** 아래 보존 residual은 고정 control volume, 부호 규약, 보유량 정의를 고정하여 계산.
$$
r_m=\Delta M-\int\sum_j\dot m_j\,dt\ [\mathrm{kg}],\qquad
r_E=\Delta U-\int(\sum_j\dot m_j h_j+\dot Q+\dot W)dt\ [\mathrm{J}].
$$
보존량이 고의로 제거되는 모델에는 그 source/sink 항을 포함한다. r_m,r_E의 max absolute, accumulated drift, 사전 정의한 참조량 대비 비율을 보고. flow/heat/residual이 작은 경우 분모로 0을 쓰지 않는다. step refinement 및 reduced-model order/segmentation refinement를 독립 축으로 실시하고 reference의 해상도/불확실성을 기록한다. 원칙: https://standards.nasa.gov/standard/nasa/nasa-std-7009 ; https://github.com/modelica/Reference-FMUs .

**실험:** i=1..n에서 동일 시간/공간/단위의 측정 y_i와 사전 동결한 예측 yhat_i를 비교:
$$
bias=\frac{1}{n}\sum_i(\hat y_i-y_i),\quad
RMSE=\sqrt{\frac1n\sum_i(\hat y_i-y_i)^2},\quad
MAE=\frac1n\sum_i|\hat y_i-y_i|.
$$
단위는 y와 동일(Pa, K, kg 등). NRMSE 분모 s_y(사전 지정 engineering scale)일 때 NRMSE=RMSE/s_y. 다른 논문이 사용하는 range/mean/std 분모와 임의 혼합하지 않는다. 실험 불확실성 u_meas, input uncertainty 전파 u_input, 수치 불확실성 u_num을 서로 독립이고 동일 단위의 표준 불확실성이라 가정하는 경우 합성:
$$u_c=\sqrt{u_{\rm meas}^2+u_{\rm input}^2+u_{\rm num}^2}.$$
상관이 있으면 covariance term을 포함해야 하며 모델 불일치는 이 세 항으로 자동 소멸하지 않는다. prediction interval [L_i,U_i] coverage:
$$
\mathrm{PICP}=\frac1n\sum_i {\bf1}(L_i\le y_i\le U_i).
$$
여기서 n은 비교 가능한 측정점 수; 연속 시계열의 강한 자기상관을 독립 표본 수로 해석하지 않는다. interval 폭 및 실험 run별 잔차도 보고한다. 해당 지표들은 본 보고서의 실험 검증 지표 제안이며, round robin에서 실제 비교에 사용한 NRMSE와 correlation의 구체 분모/계산 방법은 원문 확인 후 적용한다. 원칙 및 근거: https://standards.nasa.gov/standard/nasa/nasa-std-7009 ; https://doi.org/10.1016/j.buildenv.2025.112867 .

**비용 및 최적화:** 동일 candidate 예산에서 목표 달성률과 총 solver 평가 횟수, elapsed/CPU time [s], memory [bytes]를 동시에 비교한다. 온도/수분 제한을 충족했다고 주장할 때는 target function의 단위, 측정/예측 uncertainty 및 시간 정의를 고정한다. 임의 목적함수나 사용 목적마다 tolerance가 다른 문제를 하나의 score로 합치지 않는다. 참고: https://proceedings.mlr.press/v306/cao26g.html .

### 5.3 데이터 계보와 판정 계약

내부 검증 asset manifest에 다음을 포함할 것을 제안한다.

| 필드 | 내용 |
|---|---|
| identity | resource DOI/URL, release/tag/commit, download date, sha256, file size, data license, code license, original file |
| geometry | geometry revision, source kernel/exporter, coordinate system, units, tolerance, face/region IDs, expected graph |
| intent | 명시된 boundary roles, allowed model family, validity domain, state ownership |
| material | 원 측정 물성·단위·온도/압력/조성 범위, 출처, 교정군/검증군 |
| reference | G/I/N/X/E/A 등급, independent lab/solver, reference uncertainty, QoI, sampling |
| execution | engine/solver versions, FMU capabilities, step/tolerance, coupling algorithm, input schedule, state hash |
| judgement | preregistered acceptance, metric denominators, supported vs refused, fail reason, result artifacts |
| defects | missing files, corrupted geometry, known label discrepancy, nonredistributable data, parsing uncertainty |

NASA-STD-7009B의 목적에 따른 acceptance, verification과 validation 구분을 적용한다. https://standards.nasa.gov/standard/nasa/nasa-std-7009 . 표는 우리 내부 스키마 제안이다. 허용오차는 benchmark 결과를 본 뒤 정하지 않는다. 일부 지표에서 정답이 없는 경우 not found 상태로 두며, 자료에 접근할 수 있다는 이유만으로 라이선스가 불명확한 파일을 복제해 배포하지 않는다. 도입 시 hash와 라이선스 기록을 먼저 하고, 논문 수치와 원 데이터의 표본 수가 다르면 결함을 남긴다.

수치적으로 비교할 수 있는 목표와 실험적 타당성의 승인 단위를 분리한다. 예를 들어 내부 석고 RMSE 0.832 g이라는 기존 관측은 그 실험의 사전 tolerance와 불확실성이 없다면 합격으로 소급 채점하지 않는다. 이것은 사용자 제공 내부 보고 수치이고 출판된 외부 검증값이 아니다. 독립 실험에서 몇 °C, 몇 g, 몇 Pa의 오차가 합격인지는 intended use와 계측 불확실성에 의존하므로 이 조사에서 보편 범위는 not found.

## 6. 단계별 로드맵: 고정 형상군→제한된 임의 topology→불확실한 일반 형상

아래는 일정 또는 예산을 약속하는 것이 아니라 의존관계를 기준으로 한 구현 순서이다.

### 단계 0 — 현재 검증 범위의 근거를 동결

- 현재 1,202점/37점 자료의 URL·원본·조건·단위·합격 계약·실험/교정 분리를 정리.
- NIST STEP 및 Reference-FMUs부터 획득. 적어도 실제 STEP의 roundtrip, FMU state·event 시험이 자동화돼야 함.
- 내부 자체평가 65/100은 그대로 두고 별도 독립 검증 ledger를 생성. 현재 E 등급 합격 없음이라는 기준선을 명시한다.

출처: https://www.nist.gov/ctl/smart-connected-systems-division/smart-connected-manufacturing-systems-group/mbe-pmi-0 ; https://github.com/modelica/Reference-FMUs ; https://standards.nasa.gov/standard/nasa/nasa-std-7009 .

### 단계 1 — 제한된 geometry family의 끝까지 자동 검증

- cylinder/vessel, straight pipe, single elbow, rectangular solid, porous slab, uniform reacting surface, blind constant-section channel을 기준 family로 둔다.
- geometry oracle, intent, N reference, X replay를 고정한다. 실험은 우선 Leuven 자료와 Coffield의 단일/쌍 조건의 재현 가능성부터 확인.
- 신규 물리 구현과 실험 적합을 동시에 수정하지 말고, 물성은 독립 데이터로 고정해 시험한다. 모델 선택이 틀렸는지 수치 구현이 틀렸는지 구별한다.

출처: https://doi.org/10.1007/s12273-024-1176-8 ; https://www.osti.gov/servlets/purl/471350 ; https://doi.org/10.1177/1097196304042436 ; https://github.com/modelica/Reference-FMUs .

### 단계 2 — 임의 그래프, 제한된 component vocabulary

- 임의 3D 배관의 centerline/branch graph, valve 상태와 loop를 지원하되 pipe/elbow/tee/pump 등의 모델군을 명시한다.
- graph→model은 uesgraphs/bim2sim/pandapipes 사례와 비교. geometry→graph는 OCCT/Gmsh 독립 oracle과 새로 생성한 3D graph ground truth로 비교.
- 인접 엘보, variable fluid properties, time-varying input을 서로 다른 실험 축으로 확장. compound fitting의 근거가 부족하면 CFD reference 또는 unsupported. 여러 변경을 동시에 적용해 어느 항이 오차를 일으켰는지 알 수 없게 하지 않는다.
- strong coupling의 macro-step/replay test를 추가. 완전한 rollback이 안 되는 FMU는 기능 표시 및 모델 admission에서 처리.

출처: https://github.com/RWTH-EBC/uesgraphs ; https://github.com/BIM2SIM/bim2sim ; https://pandapipes.readthedocs.io/en/latest/networks.html ; https://gmsh.info/dev/doc/texinfo/gmsh.html ; https://coolprop.org/coolprop/HighLevelAPI.html ; https://www.osti.gov/servlets/purl/471350 ; https://github.com/ghorwin/MasterSim .

### 단계 3 — 임의 형상 및 topology-changing CAD 편집

- ABC/MFCAD++/MFInstSeg를 adversarial geometry와 분류 baseline으로 사용. training 데이터의 합성 특징/실제 설비 domain gap을 별도 시험.
- 각 face의 역할을 geometry lineage와 분리하고 split/merge의 role migration을 검증.
- 물리 영역 자동 생성은 watertight/seal 명시 등 지원 조건을 적는다. ambiguous case는 정답이 abstain일 수 있도록 설계.
- 규칙과 knowledge graph에 없는 현상, 임의 다공질/반응 topology, 물성이 없는 재료는 자동 생성 성공보다 안전하게 중단하는 coverage를 보고.
- E 등급은 신규 실험 데이터가 있어야 넓힐 수 있다. CAD 데이터 수가 늘어도 실제 정확도 점수는 자동 상승하지 않는다.

출처: https://deep-geometry.github.io/abc-dataset/ ; https://doi.org/10.17034/d1fec5a0-8c10-4630-b02e-b92dc81df823 ; https://github.com/whjdark/AAGNet ; https://dev.opencascade.org/doc/overview/html/occt_user_guides__ocaf.html ; https://github.com/emmo-repo/EMMO ; https://standards.nasa.gov/standard/nasa/nasa-std-7009 .

### 단계 4 — 공정 독립 orchestration의 확대(연구 단계)

- 사용자 intent/공정 adapter/geometry inference를 서로 독립 입력으로 관리하고, selector의 설명 및 applicability check를 제시.
- 동일 목표를 달성하는 복수 모델군의 정확도와 비용을 사전 등록된 규칙으로 선택. SimulCost의 평가 관점을 이용해 rule-based baseline 및 parameter scan과 비교.
- independent lab이 제공하는 데이터로 blind validation, 불확실성 및 제약 달성률을 승인. raw CAD→물리 발견→실험 정답까지 한 번에 자동화하는 공개 범용 시험을 찾지 못했으므로 자체 E2E 시험을 개발하고 지원 범위를 명시.
- 적어도 임의 geometry를 '어떤 물리인지까지 항상 자동 판별'하는 능력의 실증은 현재 검토한 자산으로 인정할 수 없다.

출처: https://proceedings.mlr.press/v306/cao26g.html ; https://doi.org/10.1016/j.buildenv.2025.112867 ; https://standards.nasa.gov/standard/nasa/nasa-std-7009 .

## 7. 확인된 근거 공백과 조사 한계

| 요구된 증거 | 이번 확인 상태 | 당장 할 일 |
|---|---|---|
| raw B-rep→물리 역할 정답 대규모 설비 데이터 | not found | 태그/편집 history/semantic oracle을 별도 구축 |
| AP209 기반 CAD–analysis–실측 전체의 공개 cross-vendor corpus | not found | NIST와 자체 AP209-style 참조 mapping 조합 |
| 모든 편집에 대한 persistent semantic naming 정확도 | not found | split/merge/삭제 fixture와 잘못된 자동 상속율 |
| 자동 열 접촉 네트워크의 arbitrary CAD 독립 실측 package | not found | 특정 공정의 접촉압력/재료/온도 센서 실험 |
| 진공 pump-down의 arbitrary CAD+outgassing+sensor+pump curve 공개 실측 package | not found | Molflow 및 해석해로 N 먼저 확보, E 실험 별도 |
| arbitrary 3D fitting 상호작용에 대한 universal K 범위 | not found | Coffield matched condition만 채택, 나머지 실험/CFD |
| 다공질 건조의 모든 재료·온도/습도 범위 물성 및 coefficient | not found | Leuven의 특정 범위부터, 외삽 금지 |
| 임의 반응 표면 topology+반응열+시간변화 공급의 공개 paired 실측 | not found | Cantera 및 해석 기준, process별 독립 계측 |
| 물리모델 selector의 공정 독립 calibration 및 predictive error benchmark | not found | admissible model set과 selective risk 자체 검증 |
| 모든 결합에서 안정한 time-step classifier 및 하나의 tolerance | not found | Dahlquist/loop/replay 및 step refinement, 목적별 계약 |
| 범용 CAD→물리 선택→결합→독립 실측 E2E benchmark | not found | 위 자산 조합 및 자체 층별 E2E 설계 |

방법상 한계: 본 조사는 공개 논문 초록/본문 접근 가능한 부분, 원 배포 페이지, 저장소 및 공식 문서의 확인에 기반했다. 자료의 실물 archive를 모두 내려받아 실행/정제하거나 numerical results를 독립 재현하지 않았다. Zenodo 429 및 CERN GitLab 403, Coffield PDF 스크린샷 cache miss와 같은 제한이 있었다. MFCAD++의 배포 수량 차이, 소스와 데이터 라이선스 차이, archived FMI corpus, 오래된 실험의 OCR 및 reference 정의는 그대로 명시했다. 특히 Coffield 표 수치와 Leuven 파일 수/크기는 취득 단계에서 원본과 대조해야 한다. 도구의 소스 공개 여부와 실험 데이터의 재배포 권리를 별도로 확인해야 한다. 일반 조사보다 새로운 자료를 우선하되, Modelica/FMI/STEP/NASA와 일부 물리식은 본 관점의 검증 자산을 설명하기 위해 연결하였다. 본 문서의 모든 제안 지표와 단계별 우선순위는 우리 사례를 위한 연구자 제안이며 채택 판정이나 이미 구현된 성과가 아니다.

## 8. 이 관점이 우리 사례에서 바꾸는 결정

| 우리 사례에 대한 권고(우선순위) | 이를 뒷받침하는 직접 출처 |
|---|---|
| 최우선: 새 물리 종류를 더하기 전에 열·수분 동시 예측의 독립 실험 검증판을 만든다. 기존 석고 흡습과 별도 승인 | Dang et al. 2024, https://doi.org/10.1007/s12273-024-1176-8 ; 데이터 https://zenodo.org/records/10998834 ; 38그룹 비교 https://doi.org/10.1016/j.buildenv.2025.112867 |
| 근접 엘보에서 독립 K 합산을 무조건 적용하지 않는다. 실제 D,r/D,간격,Re 및 방향을 비교 | Coffield et al. 1997, https://www.osti.gov/servlets/purl/471350 ; https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch22/F25_Ch22_si.aspx |
| STEP roundtrip과 geometry recognition 및 physical role을 독립 채점. 실제 dataset 결함도 기록 | https://www.nist.gov/ctl/smart-connected-systems-division/smart-connected-manufacturing-systems-group/mbe-pmi-0 ; https://doi.org/10.17034/d1fec5a0-8c10-4630-b02e-b92dc81df823 ; https://github.com/whjdark/AAGNet/issues/2 |
| 영속 의미 ID의 split/merge·삭제 시험을 자체 생성 | https://dev.opencascade.org/doc/overview/html/occt_user_guides__ocaf.html ; https://www.mbx-if.org/home/cax/recpractices/ |
| 임의 배관은 geometry→graph와 graph→model의 두 단계로 검증 | https://github.com/BIM2SIM/bim2sim ; https://github.com/RWTH-EBC/uesgraphs ; https://pandapipes.readthedocs.io/en/latest/networks.html |
| Molflow·Cantera·CoolProp을 조건이 명시된 수치 reference로 활용하되 실험 합격과 구분 | https://molflow.docs.cern.ch/ ; https://www.cantera.org/3.2/examples/matlab/catalytic_combustion.html ; https://coolprop.org/coolprop/HighLevelAPI.html |
| Ontology/규칙과 LLM을 분리하고 선택 coverage, 오답, abstention, solver 비용을 기록 | https://www.avt.rwth-aachen.de/cms/avt/forschung/sonstiges/software/~ipts/ontocape/?lidx=1 ; https://github.com/emmo-repo/EMMO ; https://proceedings.mlr.press/v306/cao26g.html |
| FMU·DAE·rollback은 positive/negative 공개 회귀시험으로 관리 | https://github.com/modelica/Reference-FMUs ; https://github.com/modelica/Modelica-Compliance ; https://github.com/modelica/fmi-cross-check ; https://github.com/ghorwin/MasterSim |
| 실측 오차, 보존 잔차, 데이터 권리와 provenance를 구분하여 사전 판정 계약으로 관리. 범용 허용오차를 임의 설정하지 않음 | https://standards.nasa.gov/standard/nasa/nasa-std-7009 ; https://doi.org/10.1016/j.buildenv.2025.112867 |
