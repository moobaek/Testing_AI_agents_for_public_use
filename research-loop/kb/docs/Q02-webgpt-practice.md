---
id: Q02-webgpt-practice
question_id: Q02
domain: logistics
source: webgpt-practice
title: 판 전체를 다시 돌리지 않고 확인하기 — 체크포인트 · 분기 · 갈라지는 지점 찾기
origin: 가상 A박스 확인 경로(O3 · O3a) — 이미 있는 상태 저장/복원 · 결정 차이 갈래 틀을 물류 레버에 어디까지 쓸 수 있나
---
# Q02 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 자동차 인바운드 물류 DES의 정책 변경 평가: 산업 표준, 상용 도구, 운영 실무의 관점

조사 기준일: 2026-11-29. 본 보고서는 기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q02/webgpt.md 를 GitHub에서 읽은 후 작성한 별도의 관점 보고서다. 기존 보고서가 Hybinette–Fujimoto, Ferenci, Hanai, Jefferson, IPA, CRN, IS/DR 등의 이론 및 논문 벤치마크를 상세히 다뤘으므로 여기서는 그 내용을 반복하기보다 **구매 가능한 제품의 공개 기능, 실제 운용 사례, 표준기관의 검증·실험 지침, 제품의 정확성 한계와 우리 시스템의 도입 절차**를 조사한다. 기존 보고서의 논문은 교차 참조로만 사용한다. Deep Research는 사용하지 않았다.

근거 등급: [표준] 발행 표준 또는 공식 기술 사양; [초안] 발행 확정 전 문서; [제품] 벤더·개발 프로젝트 공식 매뉴얼에 명시된 기능; [현장] 산업 적용 사례(자체 보고일 수 있음); [제안] 우리 모델에 적용하기 위한 설계·수식·검증 절차; [not found] 공개적으로 확인 가능한 근거를 찾지 못함. 제품이 기능을 제공한다는 사실과 사용자 다수가 그 기능을 쓰는지, 또는 모든 모델에 정확성을 보장하는지는 별개다. 유료 표준의 경우 공개 범위·초록만 검토했으며 전문을 읽었다고 주장하지 않는다. 일부 웹사이트(AnyLogic 도움말, KoreaScience HTML, Vowpal Wabbit 문서, OMNeT++ 테스트 설명) 직접 열기에서 403/timeout/cache miss가 발생해 검색 결과에 노출된 공식 문서 본문과 대체 공식 자료를 확인했다. 이 범위를 넘는 구현·성능 수치는 확정하지 않는다.

## 0. 요약: 현장 관점에서 달라지는 결론

**지금 갖고 있는 체크포인트 + COW 분기 + decision-diff를 폐기하거나 Time Warp 전체를 도입할 이유는 확인되지 않았다.** 상용 DES에서도 중간 상태 저장, 동일한 준비 구간 생략, 깨끗한 실험 초기화, 반복실험 및 후보 축소가 공식 기능으로 제공된다. 가장 가까운 예는 AnyLogic Professional의 snapshot 기능이다. 한편 SUMO의 공식 문서는 상태 파일에서 난수 상태가 기본적으로 제외되고 특정 내부 상태도 저장되지 않는다는 한계를 공개한다. 따라서 상태 저장 기능 그 자체를 완전 재현의 인증으로 취급하지 않는 것이 중요하다. 출처: https://anylogic.help/anylogic/running/snapshots.html ; https://www.anylogic.com/resources/articles/saving-and-restoring-anylogic-6-model-snapshot/ ; https://sumo.dlr.de/docs/Simulation/SaveAndLoad.html ; https://docs.flexsim.com/en/23.2/Reference/Tools/Experimenter/Experimenter.html

이 관점에서 중요한 차이는 '한 실행의 일부를 생략하는 엔진' 외에 '실험 자체를 덜 실행하는 시스템'도 동등하게 중요하다는 점이다. NIST의 공학 실험계획 핸드북은 많은 요인에 대해 screening design을 권하고, AnyLogic/OptQuest와 Simio는 여러 모형 실행의 반복수·후보를 조정하는 기능을 제공한다. 이들은 동일한 궤적의 정확한 재사용을 보장하는 기능이 아니라, 실험 횟수를 절약하여 통계적 의사결정을 지원하는 기능이다. 출처: https://www.itl.nist.gov/div898/handbook/pri/section3/pri33.htm ; https://www.anylogic.help/anylogic/experiments/optimization.html ; https://textbook.simio.com/SASMAA6/ch-intermediate-modeling.html

[제안] 투자 우선순위: ① 복원 계약과 회귀검증 강화, ② 장부 재가격화와 최초 영향점 판정, ③ 기준판 시드별 공통 접두부 재사용, ④ 실험 스케줄링·선별·짝 비교, ⑤ 실제 희소한 영향 전파가 충분할 때만 이벤트 단위 차등 엔진, ⑥ 통계적 대리모형은 순위 선별 전용. 기존 정책이 결정론적이고 장기 연쇄효과가 있는 경우 OPE는 별도 탐색 데이터 수집이 없으면 우선순위가 낮다. 정확한 부분실행과 평균값 추정과 현장 실제의 예측 타당성을 각각 다른 품질 등급으로 기록한다.

## 1. 적용 범위와 판정 대상

제공된 프로젝트 명세를 가정으로 사용한다. 대상은 BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota-area Mikawa, Hyundai Asan, BMW Spartanburg를 본뜬 판이지 실제 공장의 내부 정책 또는 공개된 운영 실적은 아니다. Leipzig 기준 H=24,780틱, 1틱=30초이므로 8.604166...일의 유한기간이다(24,780×30/86,400). 비용 장부는 정지 비용, 종결시 지각 비용, 트럭 인건비·연료·감가·재고 등을 포함한다. 프로젝트 자체 정의에서 OTIF는 기간 안에 납기가 있는 작지 중 정시 종결 비율이며, 일반 산업 OTIF의 납품 단위 정의와 혼동하지 않는다. 내부 가정은 외부 벤더 자료에서 가져온 수치가 아니다.

[제안] 기준판과 변경판을 같은 시드에 대응시키되, 다음 세 종류의 결과를 구별한다.

| 결과 등급 | 질문 | 최종 판정 사용 |
|---|---|---|
| EXACT | 동일한 코드·입력·시드로 처음부터 실행했을 변경판의 경로와 장부가 일치하는가? | 복원/생략 계약이 검증된 경우 사용 |
| ESTIMATE | 변경 정책의 모집단 평균 비용 또는 기대 성능을 얼마나 잘 추정하는가? | 불확실성 명시, 후보 선별 |
| LIVE-FORECAST | 실제 현장의 생산/운송 결과를 맞히는가? | 현장 관측자료와 별도 V&V 필요 |

상태 복원에 대한 검증(verification)과 현실을 잘 모사하는지에 대한 타당성 확인(validation)은 분리한다. 이 구분은 VDI 물류 V&V 초안과 NIST 제조 디지털 트윈 신뢰성 연구에 부합한다. 출처: https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation ; Guodong Shao, Joe Hightower, William Schindel (2022), “Credibility Consideration for Digital Twins in Manufacturing,” Manufacturing Letters, https://www.nist.gov/publications/credibility-consideration-digital-twins-manufacturing

## 2. 표준·지침: 어떤 것을 표준으로 요구할 수 있는가

| 문서/기관 | 확인한 범위와 상태 | 우리에게 요구할 산출물(제안) | 정확 차등 실행/속도 규정 |
|---|---|---|---|
| VDI 3633 Blatt 1 (2014-12), Fundamentals | 물류·물류흐름·생산 시뮬레이션의 준비·수행·평가를 산업 사용자 관점에서 다룸. https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals | 실험 목표, 모델 경계, 입력·산출 지표 명세 | not found |
| VDI 3633 Blatt 3 (1997-12), Experimentplanung und -auswertung | 실험 계획과 결과 평가의 효율·신뢰성의 연계. https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-3-simulation-von-logistik-materialfluss-und-produktionssystemen-experimentplanung-und-auswertung-1 | 시드 설계, 후보군, 반복수, 판정식 사전등록 | not found |
| VDI 3633 Blatt 13 (2023-02), V&V | 공식 페이지에서 Draft로 표기. 데이터·모델·실험·결과에 걸친 검증과 타당성. https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation | 기준판 봉인, 재실행 대조, 불일치 보고서 | not found; 확정판 조항 전문 확인 못함 |
| VDI 3633 Blatt 2 (2026-02), Requirements documentation | 공식 페이지에서 Draft. 발주자·수행자 요구와 성공 측정 기준의 명문화. https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-2-simulation-of-systems-in-materials-handling-logistics-and-production-requirements-documentation | 판정 계약과 실험 계획 분리, 수용 조건 명세 | not found |
| ISO 23247-5:2026, Digital thread for digital twin | 2026-06 발행. 제조 디지털 트윈의 생성·연결·관리·유지를 수명주기 전체에서 지원하는 디지털 스레드 원리·방법·사용 사례. https://www.iso.org/standard/87425.html | 기준판/스냅숏/레버/시드/입력/결과의 추적 연결 | 부분실행 허용 규칙 not found |
| NASA-STD-7009B (2024-03-05) 및 NASA-HDBK-7009B (2026-02-03) | 모델링 및 시뮬레이션 신뢰성 관리와 프로젝트별 수용기준 설정. 핸드북은 적용방법이 분야별로 다름을 설명. https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 | 실패 모드, 적용 목적·한계, 실험 증거, 수용기준 | 자동차 물류 표준은 아님; 부분실행 수치 not found |
| IEEE 1516-2025 / 1516.1-2025, HLA | 분산 시뮬레이션 간 연동의 아키텍처 및 RTI 서비스/인터페이스 표준. https://standards.ieee.org/ieee/1516/6687/ ; https://standards.ieee.org/ieee/1516.1/6688/ | 분산화하는 경우의 인터페이스 경계 검토 | 공개 초록만으로 save/restore 세부 조항·정확성·성능 확인 not found |
| Modelica Association, FMI 3.0.2 (2024), 공식 사양 | FMU 상태의 get/set 및 선택적 직렬화 기능 계약, 단계적 실행. https://fmi-standard.org/docs/3.0.2/ | 저장·복원 지원 여부를 모듈별 capability로 명시 | 상태 복원 기능 사양 존재; 임의 변경의 정확 차등 실행과 속도 not found |

VDI는 직접적으로 물류 시스템 시뮬레이션에 관련되어 있다. ISO 23247-5는 기존 보고서가 사용한 Part 1/2와 다른 새 근거이지만, 공개 초록은 이력과 연결을 다룰 뿐 이벤트 생략 알고리즘의 인증을 제공하지 않는다. IEEE HLA나 FMI도 인터페이스 표준과 계산 재사용의 정확성 증명을 동일시할 수 없다. [not found] 이번 검색에서 VDA, IEC, SEMI, ASTM, SAE의 자동차 인바운드 DES 레버별 부분실행 정확성 판정, 허용 오차 또는 speed-up 최소 기준을 직접 명시한 공개 표준을 확인하지 못했다. 관련 제조 데이터·운송·장비 인터페이스 표준이 없다는 뜻은 아니며, 이 특정 질문에 대한 직접 규범이 확인되지 않았다는 뜻이다.

NIST의 Shao 등(2022)은 트윈 결과의 의사결정 신뢰성을 위해 V&V와 불확실성 정량화를 수명주기에 걸쳐 적용할 것을 논의한다. 따라서 우리에게 필요한 증빙은 단순히 '스냅숏 성공'이 아니라 '어떤 변경, 어떤 입력, 어떤 사용목적에서 결과를 믿을 수 있는가'다. 출처: https://www.nist.gov/publications/credibility-consideration-digital-twins-manufacturing

## 3. (a) 상용 DES의 what-if 분기와 증분 실행

### 3.1 AnyLogic Professional: 동일 접두부를 한 번만 실행하는 명시적 사용법

[제품] 공식 매뉴얼은 실행 중 모델 상태를 파일에 저장하고 나중에 같은 시점에서 재개하는 기능을 설명한다. 장시간 실행의 복구, 준비 구간(warm-up) 이후만 다른 여러 시나리오의 공통 준비 구간 생략, 분산 시뮬레이션에서의 롤백을 사용 사례로 든다. Java 직렬화에 의존하고 모델의 직렬화 가능성을 점검하는 기능이 있으며, 저장·복원은 실행을 일시정지한 상태에서 수행하도록 설명한다. 출처: AnyLogic Help, Saving and restoring the model snapshot, https://anylogic.help/anylogic/running/snapshots.html ; AnyLogic, Saving and Restoring Anylogic 6 Model Snapshot, https://www.anylogic.com/resources/articles/saving-and-restoring-anylogic-6-model-snapshot/

[제안] 우리의 유한기간 모델에서 준비 구간을 임의로 버리면 안 된다. warm-up 재사용 아이디어만 가져오고, 공통 접두부에서 누적된 비용과 작지 상태를 변경판에도 정확히 이월한다. 첫 변경이 0틱에서 작동하면 공통 준비 구간은 보장되지 않는다. 상태가 완전하고 그 이전의 모든 실행 의미가 같아야 정확하다.

### 3.2 FlexSim: 초기 상태의 오염을 먼저 막는다

[제품] Experimenter 23.2는 반복 종료 시 상태를 결과 데이터베이스에 저장하고, 반복 사이에 원본 모델을 완전히 다시 로드하는 옵션을 설명한다. Reset이 매번 동일한 상태를 만들지 못할 때 반복 간 상태가 흘러넘치는 문제를 방지하지만 로드 시간이 늘 수 있다. 시나리오가 바뀔 때는 원본 상태를 다시 로드한다고 설명한다. 출처: https://docs.flexsim.com/en/23.2/Reference/Tools/Experimenter/Experimenter.html

이는 우리의 COW 구현에서 자식의 수정이 부모나 다른 자식에게 새어 들어가는 문제를 매우 먼저 테스트해야 한다는 실무 근거다. 시나리오 순서 A,B와 B,A, A,B,A, A만 단독 실행을 비교한다. 결과가 다르면 빠른 분기 기능은 비활성화한다. [not found] FlexSim의 이 기능에 대해 분기 이후 동일 이벤트를 자동 재사용하는 일반 차등 시뮬레이션의 계약 및 실행시간 배수.

### 3.3 SUMO: 교통 모형의 빠른 restore와 명시된 한계

[제품] DLR/Eclipse SUMO는 0.18.0 이후 저장·복원을 지원한다. 지정 시간 또는 주기마다 상태를 파일로 보존할 수 있으며 TraCI는 네트워크 전체를 다시 읽는 방식과 기존 네트워크를 유지하면서 상태만 빠르게 다시 읽는 방식을 제공한다. 후자의 속도 개선은 네트워크 크기에 달려 있다. 단, 아직 출발하지 않은 차량은 상태 파일에 없으므로 입력 파일이 필요하고, 기본 설정은 RNG 상태를 저장하지 않으며, 차량의 일부 차선변경·추종 내부 상태와 주차 위치도 누락될 수 있다. RNG 저장을 활성화할 경우 약 500 KB의 추가 상태, 기본 thread RNG 수 64가 공식 문서에 기록되어 있고 RNG 파일은 플랫폼 의존적이다. 출처: https://sumo.dlr.de/docs/Simulation/SaveAndLoad.html ; https://sumo.dlr.de/docs/TraCI/Change_Simulation_State.html

[제안] 우리 체크포인트에는 아직 릴리스되지 않은 작지, 미래 외생 공급 일정, 트럭과 도크의 보류 상태, 배차 규칙 내부 캐시, RNG와 이벤트 순서까지 포함해야 한다. 복원 파일만 검사해 통과시키지 않고 참조 입력 스냅숏과 버전도 함께 고정한다. SUMO가 공개한 예외는 어떤 제품에서도 save-state라는 이름만으로 동일한 미래 경로를 보증할 수 없음을 보여주는 사례다.

### 3.4 Simulink Fast Restart: '빠른 재실행'의 서로 다른 의미

[제품] MathWorks Simulink R2026b Fast Restart는 모델 최초 초기화 이후 같은 구조의 반복 실행에서 컴파일·종료를 반복하지 않는다. 변경할 수 있는 것은 튜닝 가능한 파라미터 등이고, 샘플타임·크기·자료형처럼 컴파일을 좌우하는 파라미터나 구조적 변경은 제한된다. 운영점 저장/로딩을 지원하지 않는 블록은 기능에 제약을 준다. 출처: https://www.mathworks.com/help/simulink/ug/how-fast-restart-improves-iterative-simulations.html ; https://www.mathworks.com/help/simulink/ug/fast-restart-workflow.html ; https://www.mathworks.com/help/simulink/ug/model-operating-point-for-faster-simulation.html

[제안] 우리도 판 구축, 그래프 생성, 경로 캐시 구축, 입력 변환 같은 준비비용을 별도 항목으로 측정한다. 정책 파라미터만 바뀔 때 그래프를 재구축할 필요가 없다면 해당 단계 생략은 유용하다. 하지만 준비 절약이 DES 이벤트의 차등 재사용을 입증하지는 않는다.

### 3.5 상용 기능과 연구 결과 사이의 간격

| 방식 | 기존 보고서의 연구 교차참조 | 현장/제품에서 확인한 대응 | 정확성·속도 한계 |
|---|---|---|---|
| Simulation cloning | Hybinette & Fujimoto (2001), ACM TOMACS, https://doi.org/10.1145/508366.508370 | AnyLogic 공통 준비구간 snapshot | 동일 접두부일 때만 정확; 복제 후 LP별 계산 공유·정량 speed-up not found |
| Updateable simulation | Ferenci et al. (2002), PADS, https://doi.org/10.1109/PADS.2002.1004206 | SUMO 기존 네트워크 유지한 quick-load | 초기화 생략은 확인, 임의 변경 이벤트 재사용 자동 판정과 배수 not found |
| Exact-differential simulation | Hanai et al. (2019), ACM TOMACS, https://doi.org/10.1145/3301499 | OMNeT++ 이벤트 fingerprint는 추적·검사 도구로 참고 가능 | 일반 제조 DES 제품의 동일 의미 차등 알고리즘 보장 및 자동차 인바운드 적용 speed-up not found; https://doc.omnetpp.org/manual/ch-testing |
| 실험 준비 재사용 | 위와 다른 최적화 축 | Simulink Fast Restart | 비구조적 튜닝 조건, 컴파일 생략; 우리 DES 배수 not found |
| 결과 캐시/실험 재활용 | 동일 입력에 한정 | AnyLogic 실험 문서는 입력 변경 시 결과 갱신을 위한 재실행을 설명 | 입력 동일 캐시와 변경판의 부분실행은 다름; https://www.anylogic.help/online/anylogic/experiments/about.html |

[제안] 비용 비교에 다음 식을 쓴다. M개의 변경판, 같은 시드의 정확히 공통인 접두부 준비비용을 P(초), 각각의 변경 이후 비용을 Q_i(초), 기준판에서 별도로 얻을 수 없는 공통 로그·체크포인트 추가비용을 B(초), 각 검출·복원·분기 비용을 O_i(초)라 두면:

$$
S_{\mathrm{batch}}=\frac{M P+\sum_{i=1}^M Q_i}
 {P+B+\sum_{i=1}^M (Q_i+O_i)}.
$$

위 식은 우리가 설계한 비교 장부이며 문헌에서 우리 시스템의 배수를 얻은 것이 아니다. 공통 P가 이미 기준판을 만들면서 지불한 경우 증분 비용 비교와 end-to-end 비교를 각각 보고한다. 시간 절약의 손익분기점은 (M−1)P > B+ΣO_i이다. 최초 영향점이 빠르거나 기록 오버헤드가 크면 실행 수가 많아도 이득이 사라질 수 있다. 스냅숏, 컴파일 재사용, 이벤트 재사용, 멀티코어 병렬화의 시간을 서로 합쳐서 하나의 원인으로 발표하지 않는다.

## 4. (b) Time Warp의 상태 저장을 엔지니어링 계약으로 바꾸기

### 4.1 ROSS의 실제 구현: 모든 상태를 복사하는 것이 유일한 해법은 아니다

[제품/오픈소스] Justin LaPre (2016-04-11), ROSS 공식 개발 문서 “Schedulers”는 Time Warp에서 뒤늦은 이벤트의 인과오류를 롤백으로 해소하며, 전체 메모리 복사(CSS)와 reverse computation을 비교한다. 역함수가 있는 작업은 역실행하고, 역실행 불가능한 값은 저장하는 혼합 접근이 가능하다. 과도한 낙관적 스케줄링은 연쇄 롤백으로 효율을 악화시킬 수 있다는 경고도 있다. ROSS 개발 문서에는 순방향·역방향 이벤트 코드를 작성하는 방식이 설명되어 있다. 출처: https://ross-org.github.io/feature/schedulers.html ; https://ross-org.github.io/ROSS-docs/docs/html/

기존 보고서의 Jefferson (1985), ACM TOPLAS, https://doi.org/10.1145/3916.3988 및 Rönngren 등의 증분 상태저장 논문을 구현 관점에서 보완한다. [not found] ROSS의 공개 문서에서 우리와 동일한 30초 틱 자동차 공급망 레버 변경의 rollback speed-up. Time Warp 스케줄러를 구현하는 것과 이미 완료된 기준판의 다른 정책을 평가하는 것은 다른 문제이므로 성능을 전용할 수 없다.

[제안] 가역성 테스트는 모든 전이의 역함수에 대해 아래 계약을 요구한다.

$$
R_e(F_e(x,u),z_e)=x
$$

x는 전이 전 전체 관련 상태, u는 해당 이벤트의 입력 및 난수, z_e는 역실행에 필요한 보존 데이터, R_e는 역실행 함수이다. 예컨대 +q 재고 증가는 q와 이전 예약 상태가 정확히 보존되면 되돌릴 수 있지만, 정렬·큐 삭제·정수 반올림·덮어쓰기·난수 생성·외부 송신은 복구 정보가 필요하다. 이번 프로젝트에는 COW가 이미 있으므로 ROSS를 통째로 도입하지 말고, 증분 저장이 성능 병목으로 확인될 때만 mutation journal 또는 undo record를 일부 도입한다.

### 4.2 Copy-on-write: 시스템 차원의 실무 선례와 비용

[제품/시스템] Linux man-pages의 fork(2)는 Linux의 프로세스 분기가 COW 페이지를 활용해 초기에는 페이지 테이블·태스크 구조 생성 비용을 부담한다고 설명한다. POSIX의 분기 인터페이스와 Linux 구현의 COW를 구분해야 한다. 부모와 자식이 공유하는 외부 자원, 스레드, 파일 상태를 별도 통제해야 하므로 OS fork 자체가 시뮬레이션 복원 정확성을 증명하지 않는다. 출처: https://man7.org/linux/man-pages/man2/fork.2.html

[제안] 우리의 COW는 객체/배열/페이지 단위 어느 쪽이든 다음 메트릭을 기록한다. B_s=전체 스냅숏 크기(bytes), B_w=분기 후 처음 쓰여 복제되는 단위들의 합(bytes), B_m=메타데이터/로그 추가 크기(bytes). 분기의 추가 메모리 비용을 대략 B_w+B_m으로 계측하고, 전체 복사 기준 B_s와 비교한다. 객체 단위 변경 건수와 실제 복제 byte 수는 별개이므로 RSS 또는 peak heap, 누적 할당량, GC 시간도 실측한다. 비율 B_w/B_s에 보편 기준을 부여하지 않는다. 다수 분기와 기준판을 동시에 보존할 때 최대 동시 메모리 예산을 초과하면 실행 배치를 나눈다. [not found] COW 15% 또는 다른 특정 비율이 일반 제조/물류 DES에 적용되는 산업 표준, 고정 배수.

### 4.3 FMI: capability-first라는 강한 계약의 벤더 중립 선례

[표준 사양] Modelica Association FMI 3.0.2의 상태 저장/복원 인터페이스는 fmi3GetFMUState, fmi3SetFMUState, fmi3FreeFMUState로 구성되며, 직렬화 크기 계산·Serialize·Deserialize를 별도로 제공한다. 상태 저장과 직렬화는 각각 해당 capability flag가 참일 때 사용할 수 있고 직렬화는 get/set 지원도 전제한다. 사양은 FMU가 상태에서 실행을 지속하는 데 필요한 정보를 저장하도록 요구하고, 제공된 상태를 복원하면서 원본 상태 자체를 변경하지 않도록 한다. 출처: https://fmi-standard.org/docs/3.0.2/ ; https://fmi-standard.org/docs/3.0.1/

[제안] 우리 시스템에서는 모듈별로 canSnapshot, canRestore, canSerialize, canReplayDeterministically, canChangeParameterAtRuntime, canUndo, canReuseEvent, schemaVersion을 공개한다. FMI의 실제 이름을 우리 코드의 표준 이름이라고 주장하는 것이 아니라 설계 패턴을 가져오는 것이다. 한 모듈이라도 복원·결정 재현이 검증되지 않으면 그 모듈과 종속 상태에 대한 최적화는 금지한다. 공통 물리 엔진에 FMU가 붙을 경우 FMU 상태뿐 아니라 외부 오케스트레이터의 큐·입력·통신 시점·누적 지표도 저장해야 한다. FMI 상태 복원은 임의 파라미터를 과거부터 바꾼 것과 같다는 보장이 아니다. [not found] FMI 사양이 자동 인과 영향 범위 또는 속도 배수를 정함.

## 5. (c) 분기 감지: 현업 도구가 검증하는 것은 무엇인가

### 5.1 OMNeT++ fingerprint: 궤적 회귀검증의 구현 참고

[제품/오픈소스] OMNeT++ 공식 테스트 설명과 API는 이벤트·메시지·통계 등의 속성으로 fingerprint를 계산해 기준 실행과 비교할 수 있게 한다. 계산기에 이벤트 번호, 시간, 메시지 정보, RNG에서 뽑은 값, 통계 결과를 선택할 수 있고 32-bit hash를 사용한다고 명시한다. 플랫폼별 fingerprint 차이도 가능하다. 출처: https://doc.omnetpp.org/manual/ch-testing ; https://doc.omnetpp.org/omnetpp/api/classomnetpp_1_1cSingleFingerprintCalculator.html ; https://doc.omnetpp.org/manual/appendix-config-options

[제안] 우리 시스템에서 fingerprint는 first difference 위치를 빠르게 좁히는 회귀 검사 수단이다. 해시가 같아도 선택된 필드 이외의 값과 충돌 여부는 알 수 없다. 그러므로 exact 인증에는 정규화된 전이 입력과 실제 상태 비교를 병행한다. 로그 레코드는 적어도 (tick, sequence, eventType, entityID, read versions, write versions, timer deltas, RNG draw ID, ledger delta)를 담는다. 해시는 인덱스이며 증명은 완전한 의미 비교에서 나온다.

[제안] 결정 점수가 가중합 s_a(w)=w·f_a 이고 후보 집합·제약·특징이 변경되지 않는 한, 가중치 변경 δw에 대해 기존 선택 a*를 보존하는 조건은 모든 경쟁 후보 b에 대해 다음 부등식이 성립하고 동률이면 동일한 tie-break가 실행되는 것이다.

$$
s_{a^*}(w)-s_b(w)+\delta w\cdot(f_{a^*}-f_b)\ge 0.
$$

최소 여유 m=min_b(s_{a*}−s_b), 특징 차이의 최대 노름 L=max_b ||f_{a*}−f_b||_* 에 대해 ||δw|| L < m 이면 엄격한 순위 보존의 충분조건이다. 이는 쌍대노름 부등식에서 유도한 우리용 수식이며 벤더 표준이 아니다. 비용 계수와 다른 전이가 변하지 않는다는 별도 조건이 필요하다. 로그에 낙선 후보의 점수 또는 특징이 없거나 feasibility 필터가 달라지면 판정할 수 없다. 점수 동일성이 최종 미래 상태 동일성을 자동으로 보장하지 않는다.

### 5.2 난수 결합: 제품 설정에서 확인할 수 있는 조건

[제품] SUMO의 공식 Randomness 문서는 Mersenne Twister, 기본 seed 23423, 차량 로딩·확률적 흐름·주행 역학·장치 등에 서로 다른 RNG 인스턴스를 사용하는 구성을 설명한다. 이 분리는 차량 로딩이 기존 차량 행동을 교란하는 것을 줄이기 위한 것이다. AnyLogic Parameter Variation도 고정 시드·랜덤 시드·사용자 RNG와 멀티코어 실행을 지원한다. 출처: https://sumo.dlr.de/docs/Simulation/Randomness.html ; https://www.anylogic.help/anylogic/experiments/parameter-variation.html

[제안] 현재 시드 결합 방식의 의미를 바꾸지 않는 것이 첫 목표다. RNG를 새 스트림 또는 사건 키 기반으로 개선하면 과거 기준판과 다른 확률 경로가 될 수 있으므로 엔진 버전을 올리고 기준판을 새로 생성한다. 같은 시드라도 호출 개수·순서가 달라지면 난수 의미가 달라질 수 있음을 계측한다. 시드마다 대응표를 만들고 모든 시드를 최종 통계에 포함한다. 같은 난수 결합에서 짝차 D_i=Y_i(변경)−Y_i(기준)의 분산은 다음 항등식을 따른다.

$$
\mathrm{Var}(D)=\mathrm{Var}(Y_1)+\mathrm{Var}(Y_0)-2\,\mathrm{Cov}(Y_1,Y_0).
$$

양의 공분산일 때 짝 비교가 정밀해지지만, CRN은 계산을 생략하는 기능이 아니다. 위 식의 일반 이론 근거는 기존 보고서 Glasserman & Yao (1992), Management Science, https://doi.org/10.1287/mnsc.38.6.884 에 있다. [not found] 상용 자동차 물류 DES에서 정책 변화 후 CRN이 보장하는 최대 분기 크기 및 정확 속도 배수.

### 5.3 IPA, perturbation 및 trajectory splitting을 제품 관점에서 구분

[제품] MathWorks Sensitivity Analyzer는 DOE, Monte Carlo, 상관분석을 이용한 모델 파라미터 민감도 평가, 병렬화와 Fast Restart를 안내한다. 이는 사용자가 수행하는 반복 평가의 편의와 효율에 관한 기능이며, 일반 DES의 IPA 무편향 미분을 자동 보장하는 것은 아니다. 출처: https://www.mathworks.com/help/sldo/sensitivity-analysis.html

[제안] 연속값 θ에 대해서는 필요하면 기준판 근처의 짝 차분으로
$$
\widehat g(\theta)=\frac{1}{n}\sum_{i=1}^n\frac{Y_i(\theta+h)-Y_i(\theta-h)}{2h}
$$
를 구하고 변화 방향의 선별 신호로만 사용한다. h는 레버 단위, g는 비용/레버 단위. 이벤트 순서, 배치 투입 가능 여부, 도크 대기, 정시율, 운전자 규정에 문턱을 넘으면 미분을 유한 정책 변경의 정확한 결과로 볼 수 없다. IPA 이론 교차참조: Ho, Cao & Cassandras (1983), Automatica, https://doi.org/10.1016/0005-1098(83)90060-2

trajectory splitting의 산업 DES 대응은 동일 스냅숏에서 여러 가상 팔을 시작하는 what-if이고, 희귀사건 확률 추정에 쓰이는 통계적 분할과는 구별한다. 트럭의 일시적 위험상태를 복제해 희귀사건 통계를 추정하는 방법이 가능하더라도 그대로 평균 비용 또는 시드별 법규 준수 판정으로 전환할 수 없다. 기존 연구 교차참조: L’Ecuyer, Demers & Tuffin (2006), Winter Simulation Conference, https://doi.org/10.1109/WSC.2006.323046. [not found] 산업 표준에 따른 일반적인 정책 변경 IPA 정확성, trajectory splitting으로 우리와 같은 전역 경로 변화량을 보장하는 상용 DES 기능, 보고된 적용 속도 배수. 실무적 참고는 AnyLogic 스냅숏 기능 https://anylogic.help/anylogic/running/snapshots.html 에 한정한다.

## 6. (d) 현장형 surrogate 및 로그 기반 정책 평가

### 6.1 후보 최적화와 실험 절약

[제품] AnyLogic의 Optimization experiment는 Genetic과 OptQuest를 이용해 파라미터를 바꾸면서 반복 실행한다. 사전 파라미터 제약으로 불가능 후보를 배제하고, 결과에 의존하는 요구사항은 실행 후 판정한다. OptQuest는 최소·최대 반복수, 신뢰도 및 오차 목표를 통해 추가 반복 여부를 정할 수 있고, 매뉴얼의 반복된 결과 요구사항은 평균에 대해 검사하는 경우가 있다. 출처: https://www.anylogic.help/anylogic/experiments/optimization.html

[제품] Simio 교재 6판은 Subset Selection으로 가능성 있는 최선 후보군을 구하고 Kim–Nelson(KN) 알고리즘을 이용한 Select Best Scenario가 추가 반복을 배정해 하나의 응답 평균을 기준으로 최선을 선별하도록 설명한다. 선택 가능한 전체 신뢰수준의 예시는 90%, 95%, 98%, 99%이며 실용적 무차별 구간(indifference zone)과 반복 한도를 사용자에게 요구한다. Jeff Smith, Simio Solution Series 27 (2024-11-13)도 이 기능을 현장 사용자를 대상으로 교육한다. 출처: https://textbook.simio.com/SASMAA6/ch-intermediate-modeling.html ; https://www.simio.com/events/how-to-find-the-best-model-configuration-using-simios-optimization-and-statistical-analysis-tools/

[제안] 우리 역시 전수 시뮬레이션 대신 사전 제약 → 정확한 저비용 평가 → 통계적 후보 축소 → 최종 시드 짝 대조로 구성한다. 단, 평균 응답 기준 최적화 제품에서 '최악 시드에서도 새 법규 위반 없음'은 자동 보장되지 않는다. 이는 별도 논리 조건으로 구현한다. 신뢰수준과 반복 한도는 사업 판정 계약에서 고정하며 벤더 UI에 있는 숫자를 그대로 채택하지 않는다. [not found] 이 기능의 55개 레버 평가에 대한 고정 속도 배수.

### 6.2 산업 CAE에서의 대리모형 사용 패턴

[제품] Siemens Simcenter HEEDS는 SHERPA라는 적응형 설계 탐색과 AI Simulation Predictor를 별개로 제시한다. 공식 제품 자료가 주장하는 최대 40% 계산시간 감소는 시간이 많이 드는 CAE 설계 최적화에서 적용 가능한 경우의 벤더 수치다. Siemens 2023-11-28 공식 발표는 미학습 영역에서 부정확한 외삽을 AI drift 문제로 지적하고 정확도 인지형 AI를 제안한다. MathWorks R2026b의 Design Optimization Using AI Model 사례는 DOE, 고비용 모형 응답 생성, AI 모형 훈련, 최적화와 사후 분석을 순서대로 설명한다. 출처: https://www.siemens.com/en-us/products/simcenter/integration-solutions/heeds/ ; https://press.siemens.com/global/en/pressrelease/siemens-revolutionizes-engineering-simulation-heeds-ai-simulation-predictor-and ; https://www.mathworks.com/help/gads/AI-model-optimization.html

여기서 40%는 자동차 물류 DES의 검증된 부분실행 감소율이 아니고, 학습된 대리모형의 모든 레버에 대한 오차도 아니다. 도입비용, 데이터 생성비, 허용오차의 정확한 조건, 독립 비교군: 해당 우리 사례에 대해서는 not found.

[제안] 대리모형은 레버·판·현재 상태 특징 x로부터 기준판 대비 짝차 비용 ΔC와 ΔOTIF를 별도로 예측한다. 홀드아웃은 동일한 실행의 연속 틱을 무작위 분할하지 않고 독립 시드 또는 판 및 레버 조합 단위로 분할한다. 예를 들어 예측 오차를 다음과 같이 기록한다.

$$
\mathrm{MAE}=\frac{1}{n}\sum_i|\widehat{\Delta C_i}-\Delta C_i|,\quad
\mathrm{RMSE}=\sqrt{\frac{1}{n}\sum_i(\widehat{\Delta C_i}-\Delta C_i)^2}.
$$

두 값의 단위는 비용 단위이며 OTIF 모델에는 percentage point 단위의 별도 오차를 사용한다. 후보 top-k 선별 재현율, 허용 후보를 잘못 탈락시킨 비율, 법규 및 blocked order 위반의 false-negative도 별도 계측한다. k와 허용오차의 산업 표준 값은 not found. 허용오차와 외삽 금지 범위를 프로젝트가 정해야 한다. 최종 팔은 정확한 경로로 재평가한다.

### 6.3 실제 산업에서 OPE에 필요한 로그: ZOZO와 Vowpal Wabbit

[제품/현장] Vowpal Wabbit 9.11.2 공식 튜토리얼은 배포 정책의 contextual-bandit 로그로 새 정책의 가치 추정을 수행하는 방법과 IPS·DM·DR 추정기를 설명한다. 예제 데이터는 관측 행동, 비용, 행동 선택확률을 기록한다. 이 튜토리얼의 기본 범위는 contextual bandit이지 장기 상태 전이가 있는 물류 네트워크 전체는 아니다. 출처: https://vowpalwabbit.org/docs/vowpal_wabbit/python/9.11.2/tutorials/off_policy_evaluation.html

[현장] 일본 ZOZO의 Open Bandit Dataset은 동일 전자상거래 플랫폼에서 두 정책을 A/B 실험하여 수집한 약 2,600만 행을 공개한다. 각 행에는 맥락·선택된 상품(행동)·실제 행동 확률·클릭 결과가 포함된다. 라이브러리도 함께 제공한다. Yuta Saito, Shunsuke Aihara, Megumi Matsutani, Yusuke Narita (2021), “Open Bandit Dataset and Pipeline: Towards Realistic and Reproducible Off-Policy Evaluation,” NeurIPS Datasets and Benchmarks Track, https://openreview.net/forum?id=tyn3MYS_uDT ; 기업 공식 데이터 https://research.zozo.com/data.html ; 구현 https://zr-obp.readthedocs.io/en/latest/

이 사례의 핵심은 많은 로그가 아니라 **기록 당시의 정책 선택확률과 비교 가능한 실험 데이터**다. [제안] 한 단계의 맥락 x_i, 행동 a_i, 결과 r_i, 기록 정책 μ(a|x), 목표 정책 π(a|x), 예측 보상 모델 q̂(x,a)에 대해

$$
\widehat V_{\mathrm{IPS}}=\frac1n\sum_i
\frac{\pi(a_i|x_i)}{\mu(a_i|x_i)}r_i,
$$

$$
\widehat V_{\mathrm{DR}}=\frac1n\sum_i\left[
\sum_a\pi(a|x_i)\hat q(x_i,a)+
\frac{\pi(a_i|x_i)}{\mu(a_i|x_i)}
(r_i-\hat q(x_i,a_i))\right].
$$

비용을 평가하려면 r_i를 비용으로 정의하고 최소화로 해석하거나 음의 비용을 보상으로 정의한다. 올바른 데이터 생성 및 식별 가정 하의 평균값 평가이며 경로 복구가 아니다. 순차 문제에서는 이 한 단계 식을 모든 배차 결정에 독립적으로 적용할 수 없다. 미래 상태에 의존하는 비용을 계산하려면 장기 경로 가중치 또는 순차 DR/모형이 필요하다. 순차 DR 표준 문헌은 기존 보고서에 있는 Jiang & Li (2016), ICML, https://proceedings.mlr.press/v48/jiang16.html 이다.

목표 정책이 선택하는 행동의 기록 정책 확률이 0이면 로그만으로 그 행동의 반사실 결과를 식별할 수 없다. 순차 가중치를 기록 정책/목표 정책 확률비의 곱 w_i로 둘 때, 표본 유효수의 진단 지표를 ESS=(Σw_i)^2/Σw_i^2로 계산할 수 있다(모든 w_i=0이면 정의 불가). 이는 우리 측 진단 지표이며 지원 조건과 낮은 분산을 보장하는 인증은 아니다. 전체 후보 행동 목록과 선택확률을 기록하고 어떤 변경이 실제 로그에 지지되는지 평가한다. deterministic baseline에서 행동 확률을 사후에 추정해 양수로 꾸며내지 않는다.

[not found] 동일 자동차 인바운드 DES, 공유 트럭·도크, 배치의 모든 부품 제약, 운전자 근로시간을 포함한 산업 현장 OPE/DR 검증 사례 및 실제 속도 배수. ZOZO의 2,600만 행을 우리의 필요 표본 수로 전용할 수 없다. ZOZO의 보상은 클릭이며 우리의 종결·정시·장부·법규와 다르다. [제안] OPE는 시뮬레이터 안에서 의도적으로 안전한 탐색 정책 데이터를 만드는 별도의 연구가 생겼을 때만 추진한다. 당장은 이미 결정론적 평가 엔진과 정확한 분기가 존재하므로 구현 복잡성 대비 가치가 낮을 수 있다.

## 7. (e) 제조·물류 디지털 트윈 현장 적용

### 7.1 국내 자동차 인바운드 사례: 240개 시나리오

[현장, 논문] Gyusun Hwang, Jun-hee Han, Haejoong Kim (2024), “A Digital Twin Architecture for Automotive Logistics– An Industry Case Study,” KSII Transactions on Internet and Information Systems, 18(8), pp.2399–2416. https://doi.org/10.3837/tiis.2024.08.019 ; 공개 HTML https://koreascience.kr/article/JAKO202427443337359.do ; 서지 확인 https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART003114710

한국 자동차 ICE/EV 부품을 공급하는 Tier 1의 사례로, 데이터 소스, Siemens Plant Simulation의 DES, TIBCO Spotfire BI의 세 층을 구축하였다. 조작변수는 자재 관리 효율, 지게차 수, 지게차 효율이며, 시나리오 240개를 생성하였다. KPI는 미배정 트럭, 납품 준수율, 운송 작업량이다. 자료에서 지게차 수는 1~3대로 변화시키고 자재 관리 효율은 80~100%를 언급하지만, 공개 HTML의 변수 수준 설명만으로 240 조합 전체의 구성과 각 수준의 개수를 확실히 복원하기는 어렵다. 그러므로 전체 조합 수의 산식, 시나리오별 소요시간, 체크포인트 사용, 동일 시드 경로 정확성 보장, 전수 재실행 대비 speed-up은 not found로 남긴다. 해당 연구는 현장 의사결정 자료의 연동과 what-if 시나리오 관리에 직접 관련되며 차등 시뮬레이션 알고리즘의 검증은 아니다.

[제안] 우리도 레버×값×판×시드별 실행 결과를 단일 테이블에 적재하여 미배정 트럭 대신 blocked work order, 납품 준수율 대신 프로젝트 OTIF, 운송 작업량 대신 빈차 시간·운행 시간·도크 대기 등과 연결한다. UI에서 비용 하나로 후보를 정렬하지 말고 KPI와 판정 계약 위반을 함께 보여준다.

### 7.2 벤더 공개 사례의 수치: 단위와 분모를 그대로 유지

| 사례와 출처 | 실제 공개 수치 | 무엇과 무엇을 비교했는가 | Q02의 직접 speed-up인가? |
|---|---|---|---|
| Max Bögl, Siemens Plant Simulation, https://resources.sw.siemens.com/en-US/case-study-max-bogl/ | 실제 약 22 작업일의 구간을 약 1분에 실행, 벤더 설명으로 실제보다 1만 배 이상 빠름. 시뮬레이션상 운송장비 유휴시간 약 20% 감소, 비용 약 7% 절감 가능 | 물리적 작업기간과 시뮬레이션 소요시간; 모델상 개선 가능성 | 아니다. 부분실행 대 전체실행 배수 not found |
| Patricio Ivan Pipp, Pablo Rodriguez Varela (Accenture Applied Intelligence HSA, AnyLogic Conference 2021), https://www.anylogic.com/resources/case-studies/order-to-delivery-forecasting-with-a-smart-digital-twin/ | 1일~1년 예측 범위, 주 1회 30분 실행; 예측 정확도 57% 증가, 재고 배분 물류비 20% 감소라는 사례 보고 | 주간 예측 운영과 업무 성과. 정확도의 상세 분모/독립 재현 not found | 아니다. 30분은 워크플로 절대시간 |
| MASMEC 자동차 제조·내부 물류, Siemens, https://resources.sw.siemens.com/en-US/case-study-masmec/ | 50대 표준 기계의 대규모 주문; 21주 납기 목표, 두 시뮬레이션 시나리오(밀크런 및 Gantt); 생산시간 17% 개선 보고 | 현장 생산계획 및 작업 성과 | 아니다. 시뮬레이터 실행 절감 수치 not found |
| Amazon, Siva Veluchamy (AnyLogic Conference 2023), https://www.anylogic.com/resources/case-studies/simulation-driven-solution-for-fulfillment-logistics-evaluation/ | 경로 최적화마다 약 20초, 최적화 모델에서 배송 거리 9% 감소 보고 | DES 실행 중 경로 최적화 계산의 절대시간과 운영 성과 | 아니다. 차등 재실행 속도 not found |
| HEEDS AI Simulation Predictor, Siemens, https://www.siemens.com/en-us/products/simcenter/integration-solutions/heeds/ | 적용 가능 경우 장시간 설계 최적화 계산시간 최대 40% 감소(벤더 주장) | 기존 SHERPA 기반 CAE 탐색 대비 AI 지원 | DES 정확 경로 재사용 수치 아님 |
| SUMO, DLR/Eclipse 공식 매뉴얼, https://sumo.dlr.de/docs/Simulation/SaveAndLoad.html | RNG 상태 약 500 KB 추가; 기본 thread RNG 수 64; 네트워크 유지 quick-load가 더 빠를 수 있음 | 상태 보존 메모리와 네트워크 초기화 | 정량 시간 배수 not found |

벤더 사례의 숫자는 특정 고객·실험에 대한 보고이며 일반 효과 크기 또는 감사받은 독립 벤치마크라고 볼 근거는 not found이다. Siemens MASMEC 페이지는 수익성이 목표 40%에서 65%에 도달했다고 설명하므로 65%를 상대 수익 개선율이라고 재해석하지 않는다. 우리와 같은 공장 간 물류 네트워크의 전체-run 대비 정확한 부분-run 성능 수치로 전용 가능한 산업 사례: not found.

### 7.3 현장 트윈 초기화와 반사실 질문의 구분

[제안] 현장 트윈의 상태 초기화는 질문 자체를 두 가지로 분리하도록 요구한다.

- 역사 반사실: 정책 변경이 t=0부터 적용되었다면 어떻게 됐는가? 최초 영향 이전 체크포인트에서만 재개 가능하다.
- 현재 시점 조치: 현재 실제 재고·트럭·작지 상태에서 앞으로 정책을 바꾸면 어떻게 되는가? 변경 시점 이전의 상태는 바꿀 수 없으며 현재 스냅숏에서 시작한다.

두 질문의 시작 상태와 비용 장부가 다르므로 같은 연구 결과로 섞지 않는다. 첫 번째가 현재 Q02의 기본이며 두 번째는 디지털 트윈 온라인 조치용 별도 실험 유형이다. NIST의 목적 적합성 관점과 ISO 23247-5의 디지털 스레드, Accenture의 라이브 데이터 연결 사례가 설계 참고다. 출처: https://www.nist.gov/publications/credibility-consideration-digital-twins-manufacturing ; https://www.iso.org/standard/87425.html ; https://www.anylogic.com/resources/case-studies/order-to-delivery-forecasting-with-a-smart-digital-twin/

## 8. 55개 레버의 실험계획: 55개라는 개수보다 적용 범위가 중요

[표준기관 지침] NIST/SEMATECH e-Handbook of Statistical Methods, §5.3.3은 요인이 5개 이상일 때 fractional factorial 또는 Plackett–Burman을 선별 목적으로 고려한다. §5.3.3.5는 R.L. Plackett & J.P. Burman (1946), Biometrika vol.33의 설계를 소개하며, 12실험/11요인, 20실험/19요인, 24실험/23요인, 28실험/27요인의 예시를 들고 있다. 주효과와 2요인 상호작용의 교락이 심한 점도 경고한다. 출처: https://www.itl.nist.gov/div898/handbook/pri/section3/pri33.htm ; https://www.itl.nist.gov/div898/handbook/pri/section3/pri335.htm ; https://www.itl.nist.gov/div898/handbook/pri/section3/pri3346.htm

[제안] 55개 레버를 각각 두 수준으로 조합하는 완전요인실험은 2^55=36,028,797,018,963,968개의 설계점이 필요하다는 수학적 결과다. 이 숫자는 한 레버를 단독 변경하는 평가의 실험 횟수가 아니다. 단독 변경만이면 기준 1개+변경 55개=56개 구성(레버당 하나의 변경값이라는 가정)이다. 따라서 55개 레버의 동시 최적화와 단독 변경 평가를 구분한다. 단독 변경에서 DOE의 주효과를 그대로 원인 효과로 대신 쓰지 않는다.

상호작용이 무시 가능한지 불명확한 상황에서 55개를 한 번에 포화 PB 설계로 넣지 않는다. 예컨대 분류 후 11개의 독립에 가까운 수치 레버만 선별 대상으로 남았다면 NIST가 예시한 12점 설계가 후보가 될 수 있다. 단, 12점은 시드별 반복·중심점·기준판·검증판을 포함한 총 실행수가 아니며, 상호작용이 작은 경우에만 적합하다. NIST는 범위 선정에서 실행 불가능한 극단값과 불규칙 반응면을 피하고 중심점을 고려하도록 권고한다. 출처: https://www.itl.nist.gov/div898/handbook/pri/section3/pri32.htm

[제안] 선별 주효과는 균형 잡힌 두 수준 설계에 대해
$$
E_j=\frac{2}{N}\sum_{i=1}^N x_{ij}\bar Y_i,\quad x_{ij}\in\{-1,+1\}
$$
로 계산한다. N은 설계점 수, x는 요인 수준, Ȳ_i는 설계점의 같은 시드 묶음에 대한 평균 응답이다. E_j의 단위는 응답의 단위다. 이 값은 양(+) 수준의 평균과 음(-) 수준의 평균 차이며 교락된 상호작용과 분리되지 않을 수 있다. 기준판 대비 정확한 단독 변경 효과와는 다르다. 상호작용이 예상되는 도크 수×트럭 수, 배치 시작 조건×보충 임계, 투어 정책×빈 복귀 등은 별도 요인 그룹으로 취급하거나 직접 대조한다. 구체적 55개 명단과 코드 read/write 검토가 없으므로 각 레버의 실제 등급·효과 크기는 not found다.

## 9. 실제 시스템에 구현할 정확성 계약과 비용 판정

### 9.1 최소 기록 단위: 체크포인트 증명서

[제안] 스냅숏은 다음 6개 섹션을 가진 manifest와 묶는다.

| 섹션 | 필수 항목 | 실패시 |
|---|---|---|
| Identity | 판 ID, 모델/엔진/정책/장부 스키마 버전, 입력 digest, 시드, 시간 단위, 실행 환경 | 다른 기준판 사용 금지 |
| Future state | 공장·재고·트럭·적재·도크·작지·운전자 누적시간·미래 릴리스·큐·동률 순서·타이머·RNG·정책 캐시 | 분기 금지 |
| Metrics | 접두부 장부 항목별 합, 닫힌 작지 ID와 납기/종결시각, 이미 발생한 위반 ID | 장부 합산/판정 금지 |
| External | 외생 입력 파일/테이블 버전, 외부 I/O 정책, 필요한 외부 엔진 상태 | 결정론 재생 보장 안 되면 전체 실행 |
| Capability | 레버의 적용 가능 시점, 읽는 위치, 상태 저장 범위, COW 복제 단위 | 모르는 값은 보수적으로 전체 실행 |
| Verification | 복원 직후 상태 비교, 동일 시드 suffix 비교, 회귀 trace, 부모 불변성 검사, 결과 및 실패 이유 | 증명서 무효화 |

이는 FMI의 capability 및 반복 restore 의미, SUMO의 명시적 저장 한계, FlexSim의 깨끗한 초기화, ISO 디지털 스레드에 기반한 우리 프로젝트 설계다. 출처: https://fmi-standard.org/docs/3.0.2/ ; https://sumo.dlr.de/docs/Simulation/SaveAndLoad.html ; https://docs.flexsim.com/en/23.2/Reference/Tools/Experimenter/Experimenter.html ; https://www.iso.org/standard/87425.html

### 9.2 현재 비용 장부를 먼저 고정하고, 평가 정의는 별개로 고친다

[제안/프로젝트 정의] H까지의 정지·지각 비용을 아래처럼 재가격화 가능한 충분통계로 저장한다.

$$
A_p=\sum_{t=0}^{H-1}\mathbf1\{\text{공장 }p\text{의 정의된 자재 부족 정지}\},
\quad
B_j=q_j\max(0,c_j-d_j)\mathbf1\{c_j\le H,\text{종결됨}\}.
$$

A_p 단위는 공장별 정지 틱, B_j 단위는 수량×지각 틱이며, c_j가 존재하지 않는 작지는 B_j=0으로 별도 분기해 계산한다. d_j는 due tick, c_j는 closure tick. 구현상 경계의 포함 여부는 실제 장부 코드와 일치시킨다.

$$
C=\sum_p k_p A_p+\sum_{j\in\text{종결}} k_j B_j+
C_{\text{truck}}+C_{\text{inventory}}+C_{\text{other}}.
$$

k_p는 비용/틱, k_j는 비용/(수량·틱)이다. 해당 비용 계수가 배차 의사결정, 제약, 이벤트, RNG에 역으로 영향을 주지 않으면 같은 경로의 장부를 새 계수로 정확히 재계산할 수 있다. 특히 연료 단가가 운송 점수에 포함된다면 장부 전용 레버가 아니다. 현재 장부에서 미종결 지각 비용이 0인 현상은 복원·재가격화의 정확성과 별도의 모형 타당성 문제다. 현재 규칙을 먼저 보존하고, 미종결 작업의 종단 벌점은 별도 장부 버전으로 평가한다.

$$
OTIF_H=
\frac{\#\{j:0\le d_j\le H,\ j\text{ 종결},\ c_j\le d_j\}}
{\#\{j:0\le d_j\le H\}}.
$$

분모가 0이면 0%로 꾸미지 않고 정의 불가로 기록한다. 실제 판의 기간 경계와 due cohort 정책을 고정한다. 위 식은 사용자 정의를 표현한 것이지 산업 OTIF 표준으로 인용한 것이 아니다. V&V의 요구사항 명문화 근거: https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-3-simulation-von-logistik-materialfluss-und-produktionssystemen-experimentplanung-und-auswertung-1 ; https://standards.nasa.gov/node/263

### 9.3 속도와 정확성을 분리한 운영 대시보드

[제안] cold full run의 벽시계 실행시간 T_full을 기준으로, 각 변경판에 대해 탐지 T_detect, 복원 T_restore, 차등/후속 실행 T_exec, 로그/체크포인트 보존에 대한 상각 T_log, 결과 비교 T_verify를 초 단위로 저장한다.

$$
T_{\mathrm{optimized}}=T_{\mathrm{detect}}+T_{\mathrm{restore}}+
T_{\mathrm{exec}}+T_{\mathrm{log}}+T_{\mathrm{verify}},
\qquad
S_{\mathrm{wall}}=\frac{T_{\mathrm{full}}}{T_{\mathrm{optimized}}}.
$$

시간 절약률=1−1/S_wall, 단위 없음. CPU 총 작업시간, 전체 job 벽시계, peak memory, 저장 byte 수를 따로 기록한다. 서로 다른 병렬 수준의 벽시계만 비교하여 증분 작업량 개선이라고 해석하지 않는다.

$$
r_{\mathrm{work}}=\frac{\sum_{e\in\mathrm{재실행}} w_e}{\sum_{e\in\mathrm{전체}}w_e}
$$

여기서 w_e는 이벤트/연산의 측정 CPU 시간(초) 또는 일관되게 1로 정한 건수 가중치다. 두 정의를 섞지 않는다. 최초 영향점 d=τ/H만으로 판단하지 않고 실제 영향 전파, 델타 복제 byte, 검사 비용을 함께 측정한다. 허용 r, d, checkpoint 간격, 비율, 목표 speed-up은 보편적 업계 수치 not found; 자체 데이터의 손익분기값으로 정한다. 기준판의 이벤트 비중과 실행시간 비중이 다를 수 있으므로 무거운 연산에 대해서는 시간을 가중한다. FlexSim 반복 상태 복원의 추가 비용 경고 및 ROSS 연쇄 롤백 사례가 비용을 모두 계측할 근거다. 출처: https://docs.flexsim.com/en/23.2/Reference/Tools/Experimenter/Experimenter.html ; https://ross-org.github.io/feature/schedulers.html

### 9.4 Acceptance gate: 근사 선별과 최종 판정의 방화벽

[제안] 기존 판정 계약(비용 상대 상한, OTIF 마진, 새 법 위반 없음, 새 blocked work order 없음)을 재작성하지 않는다. 모든 요구되는 시드 쌍에 대해 경로 및 해당 지표를 계산한다. 예시로 기준과 변경의 위반 ID 집합을 V0_i,V1_i, 차단작지 ID 집합을 B0_i,B1_i라 두면 개별 시드에서 새 위반이 없는 조건은 V1_i\V0_i=∅, B1_i\B0_i=∅이다. 실제 계약의 의미가 개수 비교인지 ID 집합 비교인지 별도 확인하여 적용한다. 수용 한계를 새로 추정하지 않는다.

정확성 회귀 테스트는 최종 cost만 비교하지 않는다. 장부 모든 항목, OTIF 분자·분모, 작지별 종결 상태, 위반·차단 ID, 이벤트 큐와 RNG, 미래 구동 상태 전체, 가능한 경우 이벤트 trace를 대조한다. 동일 코드와 환경으로 결정론이 보장되는 정수/ID/순서는 완전 일치가 목표다. 부동소수 계산의 허용오차가 필요하면 그 이유와 허용 기준을 따로 정의하며 경계 조건과 법적 판단은 수치 허용오차 뒤에 숨기지 않는다. NASA와 VDI 지침의 프로젝트별 수용기준 원칙을 적용한 우리 자체 요구사항이다. 출처: https://standards.nasa.gov/node/263 ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation

## 10. 최종 분류 규칙: 55개 레버에 바로 적용할 수 있는 게이트

아래 분류는 기존 일반 조사 E0~E4 등의 이론 분류를 대체하는 것이 아니라 실무에서 이를 **등록·검증·운영 승인**하는 순서로 만든 것이다. 레버 이름만으로 등급을 고정하지 않는다. (판, 레버 ID, 기준값, 변경값 또는 범위, 시드, 모델 버전) 단위로 인증하고 범위가 달라지면 재평가한다.

| 등급 | 확인해야 할 실제 조건 | 처리 방식 | 인증 상태 / 대표 예시(가정) |
|---|---|---|---|
| P0 출력 재계산 | 비용 또는 표시값에만 사용; 정책·물리·제약 읽기 없음; 충분통계 완전 | 장부/리포트 다시 계산 | EXACT; 운임 단가가 의사결정에 쓰이지 않을 때 |
| P1 결정 보존 | 후보·제약·타이머·RNG·직접효과를 포함한 완전 검사에서 전체 기간 의미 변화 없음 | 기준판 결과 재사용, 필요시 출력만 계산 | EXACT, 해당 시드/범위 한정; 순위 여유 안의 가중치 |
| P2 늦은 변경 | 최초 영향 이전 완전 상태와 모든 의존 입력이 같고 적용이 허용됨 | 가장 가까운 직전 체크포인트에서 suffix 재생 | EXACT; 특정 시각 이후만 작동하는 조정 |
| P3 희소한 차등 | 이벤트의 모든 read/write, 취소/생성, 공유 자원, 난수, 메타데이터 영향 추적 가능하고 이득 검증됨 | 영향받은 이벤트·자원만 재계산, 경로 동일성 대조 | EXACT 승인 전에는 experimental; 한 공장·품목 조정이 실제로 국소적일 때 |
| P4 전역/구조 변경 | 공유 트럭·도크·배치·근무제약·이벤트 타이밍·초기화 변경으로 영향이 광범위하거나 의존성이 불명 | 처음부터 또는 검증된 가장 이른 체크포인트부터 정확 실행 | EXACT reference; 트럭 수, 전역 랭킹·빈 복귀 등은 우선 이 그룹 후보 |
| S1 선별 | 조작 수준·유효 영역·상호작용·외삽 위험을 문서화 | DOE, 민감도, 대리모형, 적응적 반복 | ESTIMATE, 합격 인증 금지 |
| S2 로그 평가 | 행동 확률·충분한 action support·순차 상태·가중치 안정성 확인 | IS/DR/반사실 기대값 추정 | ESTIMATE; 결정론적 baseline만 있으면 원칙적으로 보류 |
| U 미확인 | 저장/복원/의존성/상태/버전 계약 중 하나라도 미검증 | cold full run, 필요하면 계측 추가 | 최적화 불허 |

구현상의 판정 순서(제안): P0 가능 여부 → P1 완전 검사 → P2 유효한 최초 영향점 → P3 영향 추적 기능과 측정한 순이득 → P4/U. S1, S2는 이 정확 경로를 대체하는 등급이 아니라 별도의 실험 선별 속성이다. 비용이 더 많이 들 것으로 예측되는 최적화는 정확성 조건을 만족해도 실행하지 않는다. P1으로 판정된 시드를 실험 집계에서 삭제하지 않는다.

레버 등록 테이블의 필드 예시: lever_id, baseline_value, variant_value, scope_board, seed, first_read_site, writes_physical_state, affects_ledger, feeds_policy_score, affects_feasibility, affects_event_time, affects_rng, shared_resources, earliest_effect_tick, checkpoint_id, trace_contract_version, affected_work_fraction, detect_seconds, restore_seconds, execute_seconds, logging_seconds, exact_match, final_route, evidence_url, failure_reason. 레버의 명단과 실제 코드 위치가 주어지지 않았으므로 값은 채우지 않는다.

[제안] 도입은 세 단계로 분리한다. 먼저 현재 COW와 decision-diff가 실제로 cold rerun과 일치하는지 회귀 검증하고 P0~P2를 안전하게 운용한다. 그 다음 실험 관리층의 짝 비교 및 후보 선별, 병렬 배치, 초기화/경로 캐시 재사용을 개선한다. 마지막으로 P2에서 충분한 절약이 없는데 영향 전파는 희소한 사례가 실측되었을 때 P3의 의존성 계측을 설계한다. P3이 비용 면에서 불리하면 P4로 자동 fallback한다.

## 11. 근거의 한계 및 남은 검증 질문

- 자동차 인바운드 DES 상용 벤더의 범용 exact-differential simulation 제품 기능, 동일 시드 경로 인증을 제공하는 직접 산업 규범: not found.
- 자동차 Tier 1·OEM에서 정책 레버 하나 변경 후 cold full run과 증분 run의 동일 경로 및 벽시계 성능을 함께 공개한 비교 자료: not found.
- BMW Leipzig/Regensburg, Škoda, Toyota Mikawa, Hyundai Asan, BMW Spartanburg의 동일한 레버별 부분 실행 허용 규칙과 사내 검증 기준: not found. 판의 모티프가 실제 운영 정책의 증거는 아니다.
- VDI·ISO의 유료 전문 조항과 VDI 초안의 최종 확정 상태에 대한 추가 확인, IEEE HLA의 세부 save/restore 서비스 전문: not found 또는 공개 페이지 범위 제한. 규범 적합성/인증 취득을 주장하지 않는다.
- 55개 레버의 실제 read/write와 비용 로그를 검토하지 않았으며, 실제 레버별 분류 수, 속도 배수, 메모리, 예측 오차, 표본수, 최적 체크포인트 간격: not found. 우리 엔진에 대한 실험 수치가 아니다.
- 공개 제품 문서에서 얻은 500 KB, 64, 23423, 신뢰수준, 실험수와 벤더 사례의 업무 성과를 우리 모델의 권장 설정이나 보장치로 가져오지 않는다.
- 공개 사례는 운영 방법의 증거이지 전체 업계의 채택률을 보여주는 대표 표본이 아니다. '현장 일반 관행'은 여러 공개 제품에서 확인된 패턴이라는 한정된 의미이며 보편성은 확인하지 못했다.
- 새 설계 등급 P0~P4/S1/S2/U와 테스트 목록은 보고서 작성자가 제안한 규칙이며 사전 합의된 프로젝트 규격이나 국제표준이 아니다.

## 12. 이 관점이 우리 사례에서 바꾸는 것 → 근거

| 권고 | 직접 근거 URL |
|---|---|
| 스냅숏/분기 구조 유지; 공통 준비구간 및 접두부를 정확히 검증하여 재사용 | https://anylogic.help/anylogic/running/snapshots.html |
| 상태 저장을 capability 계약으로 만들고 외생 입력·RNG·숨은 상태 누락 검사 | https://fmi-standard.org/docs/3.0.2/ ; https://sumo.dlr.de/docs/Simulation/SaveAndLoad.html |
| 부모 불변성·팔 순서 독립성·회귀 fingerprint 검사 의무화 | https://docs.flexsim.com/en/23.2/Reference/Tools/Experimenter/Experimenter.html ; https://doc.omnetpp.org/manual/ch-testing |
| COW 메모리와 기록 오버헤드 먼저 계측; 역실행·차등 엔진은 순이득이 확인될 때만 | https://man7.org/linux/man-pages/man2/fork.2.html ; https://ross-org.github.io/feature/schedulers.html |
| 구조 변경과 튜닝 가능한 값 분리, 준비비용과 실제 이벤트 실행비용 구분 | https://www.mathworks.com/help/simulink/ug/how-fast-restart-improves-iterative-simulations.html |
| 55개 단독 변경과 다요인 탐색 분리; DOE 및 반복 조정으로 실험 수 절약 | https://www.itl.nist.gov/div898/handbook/pri/section3/pri33.htm ; https://www.itl.nist.gov/div898/handbook/pri/section3/pri335.htm ; https://textbook.simio.com/SASMAA6/ch-intermediate-modeling.html |
| 대리모형은 후보 우선순위에만; 적용 범위와 외삽 실패 기록 | https://www.siemens.com/en-us/products/simcenter/integration-solutions/heeds/ ; https://www.mathworks.com/help/gads/AI-model-optimization.html |
| OPE는 탐색 로그·행동 확률·지원 조건이 있는 별도 연구에서만 | https://research.zozo.com/data.html ; https://vowpalwabbit.org/docs/vowpal_wabbit/python/9.11.2/tutorials/off_policy_evaluation.html |
| 데이터→DES→결과 BI의 구조로 판·시드·레버·비용·OTIF·위반 이력 관리 | https://doi.org/10.3837/tiis.2024.08.019 ; https://www.iso.org/standard/87425.html |
| exact 경로 승인과 실제 현장 타당성을 별도 검증; 판정 계약은 사전에 고정 | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation ; https://standards.nasa.gov/node/263 ; https://www.nist.gov/publications/credibility-consideration-digital-twins-manufacturing |
