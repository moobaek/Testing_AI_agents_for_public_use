---
id: P03-astra
question_id: P03
domain: common-engine
source: astra
title: CAD 형상에서 물리 모델 고르기 · 복합물리 자동 구성 — 지금 어디까지 가능한가
origin: 공통 엔진 평가표 — CAD·위상 의미 6 · 모델 선택 6 · 자동 복합물리 구성 6
---
# P03 · CAD 형상에서 물리 모델 고르기 · 복합물리 자동 구성 — 지금 어디까지 가능한가
- 조사: gpt-6.2-astra(high) · 2026-11-28 10:36:20 KST
- 질문 문서: queue/P03-cad-to-physics-selection.md

## 요약

- **확립** 경계표현(boundary representation, B-rep)은 면과 그 이웃을 표현하고 STEP AP242는 형상·위상·제조 정보를 교환한다. 같은 면을 흡입구·폐쇄면·가열면 중 무엇으로 쓸지는 운전 의도와 경계조건이 결정한다. [1–4]
- **확립** 제한된 형상군에서는 배관 손실 추출, 열망 생성 및 축약, 분자류 전도도 계산이 가능하다. 보고된 정확도의 기준은 각각 경험식, 상세 열모델, 해당 유동 영역으로 서로 다르다. [5–8]
- **관행·권고** 면 역할 후보와 물리 선택을 분리해 평가하고, 강한 결합은 먼저 하나의 방정식계로 푼다. 새 위상에서는 자동 보류도 결과로 기록한다. [9–15]

## (a) 해석 의도와 형상 편집

**확립** CAD의 형상 특징(feature)을 인식할 때에는 면 곡면형, 공유 모서리, 방향 및 인접관계를 이용할 수 있다. BRepNet은 방향 있는 모서리(coedge)의 다음·이전·맞은편 관계까지 사용한다. 학습 레이블인 돌출·모깎기 같은 설계 연산은 열원·벽·펌프의 설치 의도와 다른 정보다. [1,2]

| 단계 | 근거가 있는 기능 | 우리 경우에 보존할 정보·거절 조건 |
|---|---|---|
| 가져오기 | AP242는 CAD 형상·위상과 제품제조정보(product and manufacturing information, PMI)를 다루고, AP209는 복합재를 포함하는 복잡한 부품의 다분야 해석·설계 정보 교환을 다룬다. [2,9] | 길이 단위, 배치, 솔리드별 체적, 조립 상태, 원본 출처를 기록한다. 의미 PMI와 화면 표시용 기호를 구분하고 누락된 열경계는 미지로 둔다. [2,9,16] |
| 단순화·유체 체적 | Ansys Discovery의 체적 추출에는 내부를 정하는 시드 면(seed face), 개구부를 덮는 면(cap face), 내부 면 미리보기가 있다. [3] | 모따기 제거 전후에 가장 좁은 포트, 접촉쌍, 연결 성분, 체적을 비교한다. 습기 배출 통로나 접촉면을 닫는 단순화는 별도 형상으로 되돌린다. [3,5,8] |
| 역할 지속성 | OCAF의 지속 명명(persistent naming)은 선택의 문맥과 연산별 수정·생성·삭제 이력을 참조한다. 편집 연산이 위상 변화 정보를 제공해야 한다. [4] | 동일 이력은 역할을 따라가게 하고, 익명 STEP 재수입은 원래 이력의 존재를 가정하지 않는다. 법선·면적·인접 포트·공간 위치를 이용해 후보를 만들고 분할·병합이 모호하면 역할을 미결로 둔다. [2,4] |
| 시스템 기술 | SysML v2는 해석·형상·단위·요구사항 도메인 라이브러리를 배포한다. FMI는 실행 모형과 호출 규약, SSP는 조립 구조·연결·파라미터를 교환한다. [10–12] | 의도(목표·물질·운전모드)는 요구사항, 면-부품 대응은 매핑, 실행기는 FMI, 결선과 파라미터는 SSP로 추적한다. 각 표준의 교환 성공을 물리 선택 성공과 별도로 센다. [9–12,16] |

## (b) 자동으로 생성 가능한 축약모델과 정확도의 의미

**열망 — 확립·조건부.** 유한요소(finite element, FE)에서 열망을 생성해 노드 온도·시간 이력을 산출하는 NASA 사례가 있다. 선형화한 열망은 CṪ+GT=Bq로 쓸 수 있다. 노드 열용량 C의 단위는 J/K, 열전도 행렬 G는 W/K, q가 열량률이면 W다. 단순 균질 슬래브는 C_i=ρc_pV_i, 인접 노드의 G_ij=kA/ℓ이며 접촉면은 별도 면 conductance h_cA가 필요하다. 형상은 A,V,ℓ를 주지만 접촉 상태·물성·입력 열속은 별도 근거가 필요하다. [6,7]

**확립** Bari 등의 이동 슬라이더에서 축소 차수 r=10, t=4 s일 때 전체모델과 모멘트 정합(moment matching)의 최대 온도는 표시 정밀도에서 모두 23.43 °C였다. 같은 차수의 Arnoldi 모델은 더 높았다. 저자들은 마찰·속도를 바꿔 비교했다. 이 결과는 그 상세모델에 대한 축약 오차를 다루며 임의 웨이퍼의 실측 정확도까지 주지 않는다. [7]

**배관 — 관행·제한된 실증.** During의 기하 인식·손실 계산은 두 굽힘 중심선, 지름·곡률·간격으로 경험식 계수를 생성한다. 60° 조합각, 간격 0–8D 시험에서 경험값 대비 평균 오차는 10%를 조금 넘었고 0D를 빼면 5% 미만이었다. 0D에서 두 90° 굽힘을 한 굽힘으로 읽은 것이 큰 오차의 원인이었다. 이 수치는 실제 배관 차압의 독립 실험 오차와 구분해 기록해야 한다. [5]

**진공 — 확립·영역 제한.** 분자류에서 포트 전도도(conductance)는 C=Q/Δp [m³/s]이고 동일 형상의 기체별 C는 √(T/M)에 비례한다. CERN은 단순 관·구멍에는 해석식, 복잡한 형상에는 시험입자 몬테카를로(test-particle Monte Carlo)인 Molflow+를 사용한다. 우리 경우에는 포트 간 전송 확률로 축약한 뒤 포트별 압력·흡착량을 상세 해와 비교하고, 시간 의존 방출률과 펌프 경계는 별도 입력으로 둔다. 연속체 유동에서 분자류까지 전 구간에 통하는 CAD 자동 축약의 실측 오차율은 찾지 못함. [8]

## (c) 선택기별 평가와 실패 양상

| 선택 방식 | 직접 확인한 근거 | 제안하는 역할과 실패 처리 |
|---|---|---|
| 규칙 기반 지식공학(knowledge-based engineering) | During의 예에서는 인식한 굽힘 수가 달라지자 경험식 계수가 달라졌다. [5] | 후보마다 전제조건을 선언한다. 예를 들어 일정 단면·닫힌 끝·노출 경계인 통로에서만 1차원 확산–흡착을 후보로 만들고, 개방 분기나 미지 표면에서는 조건 불충족을 반환한다. [3,5,8] |
| 온톨로지(ontology) | OntoCAPE는 공정 장치·재료의 거동, 수학 모형, 방정식과 해법 관계를 구분하는 모듈을 제공한다. [13] | 동일 이름의 포트라도 열·유체·물질 전달 역할을 명시하고 후보의 입력 단위와 물성 존재를 질의한다. 이 온톨로지 단독의 임의 STEP→공정 모델 선택 정답률은 찾지 못함. [9,13] |
| 형상 학습 | Fusion 360 Gallery 분할에서 BRepNet의 winged-edge 커널은 면 분류 정확도 92.52±0.15%, 교집합/합집합 비율(IoU) 77.10±0.54%를 보고했다. 지표는 모델링 연산 라벨에 대한 값이다. [1] | 후보 면을 순위화하는 데 활용한다. 작은 포트 하나를 놓친 경우 면 전체 정확도가 높아도 연결 그래프가 틀릴 수 있어 포트 재현율과 완전 그래프 일치율을 별도 집계한다. [1,5] |
| 대규모 언어모델(LLM) 기반 설정 | Fan 등의 ChatCFD는 OpenFOAM 315개 사례에서 실행 성공률 82.1%, 저자가 정의한 물리 충실도 68.12%를 보고했다. [14] | 설명·후보 파일 생성에 쓰되 보존식, 단위, 허용 모델, 독립 출력 비교는 결정적 검사로 둔다. 해당 점수를 공장의 미지 CAD 또는 실측 정확도로 환산할 근거는 찾지 못함. [1,14] |

## (d) 복합물리 결합과 계산 가능성

**확립** 방정식 기반의 비인과적(acausal) 부품을 연결하면 최종 미분대수방정식(DAE) F(t,x,ẋ,z)=0의 상태와 계산 순서를 조립 후 정한다. 제약식의 종속성은 단순히 미지수와 식의 수를 세는 검사로 검출되지 않을 수 있다. OpenModelica의 동적 상태선택 사례는 Pantelides 지수 축소와 초기화에서의 상태 후보 처리를 설명한다. [15]

**관행·권고** 포트마다 물리 영역·단위·부호, 유량과 압력 기준, 열저항과 열용량의 소유자를 명시한다. 완전 접촉 온도 등식과 별개의 처방 온도가 중복되거나 폐회로에 절대압 기준이 빠지면 조립 단계에서 해당 포트를 보여 준다. 초기조건과 정상상태의 구조 검사 후 열원 전환·영유량·역류 등 이벤트에서도 같은 검사를 반복한다. [11,12,15]

**확립** FMI Model Exchange는 외부 적분기에 모델 방정식 평가를 제공하고 Co-Simulation은 내부 해법을 가진 FMU들이 통신시점에 정보를 교환한다. 표준은 실행자에게 모든 모델에 맞는 결합 강도나 스텝을 정해 주지 않는다. 조기 반환, 가변 통신 간격과 상태 저장·복구를 사용할 수 있는지는 각 FMU가 밝힌 기능을 확인한다. [11]

**관행·권고** 열과 수분의 강한 잠열 피드백은 가능한 경우 하나의 방정식계에서 푼다. 분할할 때에는 같은 입력에서 통신 간격 H, H/2, H/4로 최고온도·잔류수분·도달시간을 비교한다. 양쪽이 정의한 유입 동력 P₁,P₂ [W]에는 잔류 에너지 δE=∫(P₁+P₂)dt [J]를 감시한다. ECCO는 이런 에너지 잔차로 통신 간격을 바꾸며 저자들의 ¼ 차량 예제에서 오차 감소가 최대 93%였다. 공장 열망의 성능 수치로 전용할 수 없다. 잔차와 시간 세분화 오차가 크면 스텝 축소, 롤백 가능한 반복 또는 단일 솔버 결합을 시험한다. [11,17]

## (e) 벤치마크와 단계별 판정

**확립** NIST STEP Analyzer는 PMI 의미·표시와 교환 권고 준수, 기본 형식 오류를 검사한다. Fusion 360 Gallery는 제작 특징 면 분할, ChatCFD는 해석 설정·실행을 평가한다. 임의 CAD의 면 역할부터 열·유동·흡착 모델 선택, 실측 출력과 상태 복원까지 모두 정답을 갖춘 단일 공개 벤치마크는 찾지 못함. [1,14,16]

**관행·권고** 정답을 네 층으로 작성한다. (1) 면 역할별 정밀도·재현율·IoU, 포트쌍·연결 성분 완전 일치, (2) 참조 전문가가 허용한 모델 집합 포함률과 잘못 자동 확정한 비율, (3) 독립 상세해 대비 축약 오차와 질량·에너지 잔차, (4) 보류한 실험에서의 목표량 오차와 실행 비용이다. 보류율의 분모는 모든 입력이고 잘못 자동 확정한 비율의 분모는 자동 확정 입력이다. 훈련·시험은 한 형상의 면을 섞지 말고 장치군과 편집 이력 단위로 나눈다. [1,5,7,14,17]

## 우리 경우의 권고

| 단계 | 허용할 자동화와 다음 단계로 넘어가는 증거 | 근거 |
|---|---|---|
| 1. 알려진 가족 | 용기·직관·단일 엘보·평판의 매개변수 모델부터 수동 정답 그래프를 만든다. 단위 변경·면 순서 변경·원점 이동 후 출력 동일성과 상태 복원을 확인한다. | [2,4–6,11] |
| 2. 알려진 부품의 새 배치 | 시드·포트가 지정된 STEP에서 체적·접촉을 추출한다. 면 분할·병합, 맞닿은 엘보, 역방향 포트에서 불명확한 대응은 보류한다. | [3–5,16] |
| 3. 복합물리 자동 조립 | 명시된 역할·재료·운전 경계 안에서만 모델을 결합한다. 단일 솔버 대비 통신 간격 수렴과 에너지 잔차를 기록한다. | [7,10–13,15,17] |
| 4. 미지 위상 | 형상 학습·언어모델은 후보를 제안하고, 상세해·독립 실험을 확보한 형상군에서만 자동 확정 범위를 넓힌다. 분자류·열망 등 서로 다른 영역의 정확도를 각각 표시한다. | [1,7,8,14] |

## 출처

[1] Lambourne 등, BRepNet: A Topological Message Passing System for Solid Models, CVPR 2021, 그림 5. https://openaccess.thecvf.com/content/CVPR2021/papers/Lambourne_BRepNet_A_Topological_Message_Passing_System_for_Solid_Models_CVPR_2021_paper.pdf
[2] prostep ivip, ISO 10303-242 (STEP AP242) Fact Sheet, 판별 적용 범위, 게시연도 확인 못 함. https://www.prostep.org/en/medialibrary/fact-sheets/iso-10303-242-step-ap242
[3] Ansys, Discovery 2026 R1, Creating a Volume Body. https://ansyshelp.ansys.com/public/views/secured/corp/v261/en/discovery/Discovery/user_manual/prepare/t_creating_volume_body.html
[4] Open CASCADE, OCAF User Guide, Topological Naming, 온라인판, 2026년 열람. https://dev.opencascade.org/doc/overview/html/occt_user_guides__ocaf.html
[5] During, Automating Engineering Interoperability: Uniting Geometrical Design and Systems Simulation, Linköping University, 2023, §4.2. https://www.diva-portal.org/smash/get/diva2%3A1860327/FULLTEXT01.pdf
[6] NASA, Creation of Lumped Parameter Thermal Model by the Use of Finite Elements, CR-158944, 1978. https://ntrs.nasa.gov/citations/19780025536
[7] Bari 등, Comparisons of Model Order Reduction Techniques for Efficient Thermal Simulations, ICTIMT 2025 회의록, 그림 3·표 1. https://link.springer.com/chapter/10.1007/978-3-032-01194-7_32
[8] Lucarelli, Dynamic Gas Flow Simulation for Gas Injection into the SMOG2 Storage Cell at LHCb, CERN-PBC-NOTE-2023-003, 2023. https://cds.cern.ch/record/2865274/files/CERN-PBC-NOTE-2023-003_2023-09-13.pdf
[9] ISO, ISO 10303-209:2014, Part 209: Multidisciplinary Analysis and Design, 공개 범위 설명. https://www.iso.org/standard/59780.html?browse=tc
[10] OMG, Systems Modeling Language 2.0, 규범 문서·도메인 라이브러리, 2025. https://www.omg.org/spec/SysML/2.0
[11] Modelica Association, Functional Mock-up Interface Specification 3.0.2, §§2–4. https://fmi-standard.org/docs/3.0.2/
[12] Modelica Association, System Structure and Parameterization 2.0, §§3,5–6. https://ssp-standard.org/docs/2.0/
[13] RWTH Aachen, OntoCAPE Technical Report LPT-2008-28, 2008, §1 Mathematical Models. https://www.avt.rwth-aachen.de/global/show_document.asp?id=aaaaaaaaaatptsk
[14] Fan 등, ChatCFD: An LLM-Driven Agent for End-to-End CFD Automation with Structured Knowledge and Reasoning, arXiv:2506.02019, 2025, 저자 프리프린트. https://arxiv.org/abs/2506.02019
[15] Abdelhak, Initialisation of Models with Dynamic State-Selection, OpenModelica Workshop, 2019. https://openmodelica.org/images/M_images/OpenModelicaWorkshop_2019/Abdelhak_Model_Initialisation.pdf
[16] NIST, STEP File Analyzer and Viewer, 서비스·시험 사례 설명, 2026년 열람. https://www.nist.gov/services-resources/software/step-file-analyzer-and-viewer
[17] Sadjina 등, Energy Conservation and Power Bonds in Co-Simulations, International Journal for Numerical Methods in Engineering, 2017. https://www.sintef.no/en/publications/publication/1402213/
