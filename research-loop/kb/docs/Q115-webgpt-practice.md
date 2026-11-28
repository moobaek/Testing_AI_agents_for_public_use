---
id: Q115-webgpt-practice
question_id: Q115
domain: simulation-evaluation
source: webgpt-practice
title: 정책이 사건 순서를 바꿀 때의 공통 난수 맞추기
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q115 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q115 현장 실무·표준·벤더 보고서 — 이벤트 순서와 개수가 변해도 공통난수 비교를 유지하는 방법

- 조사일: 2026-11-29 KST.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q115/webgpt.md (master, 읽은 blob SHA 43955277da01672b975415433b0d22fa9481c35d). 이 보고서는 일반 조사의 이론, 콜센터·보건·ABM 실증 및 Random123/SimOpt 사례를 반복하지 않고 제조업 실무자의 문제 보고, 상용 DES 도구의 구체적인 설정, 실험 관리 및 현장 검증 지침을 우선한다.
- 방법: 일반 웹 검색, 공식 표준기관 카탈로그, 공개 원문, 벤더 매뉴얼 및 교육 사례 확인. Deep Research 미사용. 검색어: Plant Simulation random number seed values; FlexSim getstream experimenter; Simio common random numbers paired t; SIMUL8 trial random streams; AnyLogic reproducible random generator; manufacturing maintenance random number streams; VDI 3633 experiment planning; NASA 7009 uncertainty; cuRAND Philox; SEMI E10 E79; SimPy machine shop; Minitab paired t.
- 표기: [확립]은 수학적으로 성립하는 조건부 결과, [표준/지침]은 기관 문서에서 확인한 범위, [관행]은 도구가 실제로 지원하는 방법(업계 채택률을 뜻하지 않음), [사례]는 공개된 특정 모형의 결과, [벤더 주장]은 독립 검증이 없는 사업 사례, [조건부/논쟁]은 일반화하기 어려운 주장, [제안]은 TAKT용 설계 및 자체 판정 기준이다. not found는 조사에서 발견 또는 확인하지 못했음을 뜻하며 부재 증명은 아니다.
- 내부 맥락은 제공된 00-PROJECT-BRIEF.md와 01-FACTORY-SIM-BRIEF.md, 02-COMMON-ENGINE-BRIEF.md의 잠정 기록을 사용한다. 공개 URL: not found. 실제 TAKT RNG 호출부·배포 빈도·원시 시드별 로그는 이번 조사에서 실행하거나 확인하지 않았다.

## 0. 현장 결론: 난수 관리가 아니라 실험의 계약으로 구현해야 한다

[관행] 제조·물류 시뮬레이터에서 사용자가 일반적으로 접하는 조작 단위는 전역 시드, 발생원 또는 객체의 스트림, 반복 번호, 실험 시나리오, 결과 통계량이다. Simio, Simul8, Siemens Plant Simulation, FlexSim은 이러한 제어 기능을 공개 문서로 설명한다. 공통 스트림은 이미 실용적인 기능이지만 각 정책의 이벤트가 의미적으로 일치한다는 자동 보증은 아니다. https://textbook.simio.com/SASMAA7/ch-input-analysis.html ; https://www.simul8.com/support/help/doku.php?id=features:random_numbers ; https://www.plm.automation.siemens.com/en_us/Images/PlantSimulation_Step-By-Step_ENU_tcm1023-143387.pdf ; https://docs.flexsim.com/en/23.2/Reference/Tools/Experimenter/Experimenter.html

[사례] Tesla Manufacturing Brandenburg 소속 Maximilian Selmair(2022)는 같은 시드를 사용한 두 대기열 정책에서 정비 발생 횟수가 서로 달라지는 문제를 직접 지적했다. 동일한 발생원 이름과 시드라도 처리·고장·정책 분기가 서로 다른 방식으로 난수를 소비하면 비교의 결합이 달라진다. 제조사 소속 저자의 모형 실험이지 Tesla 공장의 실측 개선 결과는 아니다. https://scs-europe.net/dlib/2022/ecms2022acceptedpapers/0181_simo_ecms2022_0064.pdf

[사례/직접 계산] Simio 공식 교육서의 가공-검사-재작업 모형은 수동 검사 대비 두 자동 검사 대안을 각각 2,000번 반복하고 짝 t 분석을 공개했다. 주간 완료 수에 관해 표준편차를 역산하면 독립 공분산 0 기준보다 분산 감소가 약 6.90%, 4.06%로 작다. 이는 두 정책에서 실제 측정된 표준편차로 구성한 가상의 독립 분산 대비 값이며 독립난수 실험을 별도로 수행한 값은 아니다. https://textbook.simio.com/SASMAA7/ch-case-studies.html ; https://textbook.simio.com/SASMAA7/Simio-and-Simulation-7e.pdf

[표준/지침] VDI 3633 Blatt 3은 물류·생산 시뮬레이션의 실험 계획과 평가를 함께 다루는 현장 지침이다. NASA-STD-7009B는 적용 가능 범위, V&V, 결과와 불확실성의 근거 기록을 요구하는 별도 영역의 표준이다. 두 문서를 TAKT에 참고할 수 있지만 어느 쪽도 공개 확인 범위에서 특정 CRN 알고리즘이나 보장 분산 감소율을 규정한다고 할 수 없다. https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-3-simulation-von-logistik-materialfluss-und-produktionssystemen-experimentplanung-und-auswertung-1 ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009

[제안] 가장 먼저 현행 시드 방식에 난수 주소 원장을 붙인다. 그 뒤 발생원별 격리, 고정 객체 ID, 기회별 주소, 정책 난수 격리, 외생 세계의 봉인을 차례로 구현한다. 최종 채택은 독립난수 대비 짝 차이 분산·계산시간, 현행 시드 대비 추가 이득, 정책별 주변분포 보존, 홀드아웃 재현성으로 판단한다. 기존 정책 개선 판정과 RNG 개선 판정은 독립이다. 권고의 구현 근거: 위 벤더 문서 및 https://docs.nvidia.com/cuda/curand/device-api-overview.html ; https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/basic-statistics/how-to/paired-t/methods-and-formulas/methods-and-formulas/

## 1. (a) 실무에서 무엇을 같게 유지할 것인가

### 1.1 실험 계약의 단위

[제안/정의] 시나리오 s는 판, 수요 범위, 초기 재고, 고장 주입 체계, 기간, 모델 및 데이터 버전의 고정 조합이다. r은 그 시나리오 안에서 독립 생성하는 외생 세계의 번호이며 π는 실행 정책이다. H는 실행 종료시점이다. 비교는 다음과 같다.

$$Y_{\pi,sr}=g(\pi,s,W_{sr};H),\qquad D_{sr}=Y_{B,sr}-Y_{A,sr}.$$

여기서 W는 봉인한 외생 확률 세계, B는 현재 운용 기준 정책, A는 후보 정책, Y는 실행 KPI, D는 비용처럼 낮을수록 좋은 KPI에서의 개선(양수가 좋은 방향)이다. 정시율처럼 높은 것이 좋으면 A-B로 부호를 정한다. 기준판과 후보판의 결과를 각각 저장하고 짝 번호를 결합키로 사용한다. 현장 도구의 시나리오/반복 구분 및 내보내기 근거: https://docs.flexsim.com/en/23.2/Reference/Tools/Experimenter/Experimenter.html ; https://textbook.simio.com/SASMAA7/ch-intermediate-modeling.html

동일 시드 재실행과 공통 세계 비교를 구분한다.

| 검증 종류 | 같은 것 | 서로 달라도 되는 것 | 완료 증거 |
|---|---|---|---|
| 재생(replay) | 정책, 버전, 환경, 세계, 설정 | 없음(시간·로그 표시 등 별도 제외 항목) | 동일 trace 및 KPI |
| 공통난수(CRN) | 동일 의미의 외생 입력·잠재 변량 | 정책의 선택, 이벤트 시각·개수, 결과 | 주소별 raw 난수 일치, 주변분포 보존 |
| 독립난수(IRN) | 시나리오, 기간, 분포, KPI 계약 | 세계와 정책 | 독립 실행의 차이 분산 |
| 홀드아웃 | 봉인된 정책/통계 계약 | 미사용 판·세계·고장 층 | 독립 검증 결과와 판정 |

[제안] 이 표는 우리 실험의 요구 사항이다. 상용 도구에서 같은 시드의 재실행이 디버깅에 유용하다는 것과 다른 시나리오에서 CRN을 쓰는 설명은 https://textbook.simio.com/SASMAA7/ch-input-analysis.html 및 https://blog.simul8.com/fridays-tip-random-numbers/ 를 참고했다.

### 1.2 의사결정 당시의 입력과 미래 정보 차단

[제안] 시점 t의 정책 입력은 \(\mathcal I_t\) (관측된 재고·작지·설비 상태·승인된 계획·공개 예측·이전 행동)이며 \(a_t=\pi(\mathcal I_t)\)로 행동을 선택한다. 미래 발생할 숨은 고장·품질·통행 실현값을 정책에 직접 주지 않는다. 시뮬레이터가 이후의 외생 난수를 이미 생성했더라도 읽을 수 있는 주체는 세계 실행기뿐이다.

| 상황 | 정책에 허용 | 세계 실행기만 보유 |
|---|---|---|
| 물류 배차 | 현재 가용 트럭, 재고, 공개된 작업지시와 ETA 예측 | 미래 수요 실현값, 도로의 아직 미실현 충격 |
| AMS | 센서, operating state, 승인된 정비 상태, 실제로 쓸 수 있는 레버 | 주입된 정답 원인, 미관측 실제 잔여수명 |
| 공통 물리 what-if | 관측·복원된 현재 상태, 계획용 샘플 | 최종 평가 세계의 미래 난수 |
| 후보의 동점 처리 | 별도 policy RNG | 외생 수요·고장 RNG 소비 |

[제안] 평가 세계를 알고 있는 완전정보 정책은 상한선 실험으로만 별도 표시한다. 계획용 난수와 최종 실행 난수를 분리하고, 후보 정책이 늘어나도 최종 실행 입력을 바꾸지 않는다. NASA 지침의 허용 사용 범위·입력 근거·사용 지침 관리 개념을 적용한 설계이지 NASA의 CRN 규정은 아니다. https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf

### 1.3 KPI와 평가 분모

[제안] 물류 brief의 Leipzig 1틱=30초, H=24,780틱, 현행 기준판·후보의 짝 비교, AMS의 주입 고장 평가를 전제로 한다(내부 기록, 공개 URL not found). 새 RNG 실험에서는 다음을 동시에 보관한다.

| KPI | 조작적 정의 | 단위와 분모 |
|---|---|---|
| 총비용 | 정지+지각+차량+재고+기타 비용, 기존 장부 버전 고정 | 비용 단위/실행 |
| 정시율 | \(100 N_{\rm ontime}/N_{\rm due}\) | %, 기간 중 납기인 작지 수. 미완료는 실패, 0개는 NA |
| 해결률 | \(100 N_{\rm resolved}/N_{\rm eligible}\) | %, 사전 정의한 평가 가능 외생 고장 기회 수; 탐지 성공 건만 분모로 삼지 않음 |
| 실행당 비용 절감 | \(D=C_B-C_A\) | 비용 단위/실행 |
| 상대 비용 절감 | \(100(E[C_B]-E[C_A])/E[C_B]\) | %, 기준 기대비용이 양수일 때 |
| 난수 정렬률 | \(M_{\rm equal}/M_{\rm expected}\) | 동일해야 한다고 사전 규정한 주소 중 동일 raw 난수 비율 |
| 짝 분산 | \(\operatorname{Var}(D)\) | KPI 단위의 제곱; 한 독립 세계당 한 차이 |

기존 지각 비용의 종료시 미완료 누락은 별개 장부 결함 가능성이다. RNG 변경으로 해당 결함을 정당화하거나 동시에 은밀히 수정하지 않는다. 대안 장부를 검토할 때는 별도 장부 버전 및 별도 비교로 남긴다. AMS에서 SEMI E10/E79식 RAM·OEE 측정 경계를 참고하되 내부 해결률을 해당 표준의 공식 지표라고 부르지 않는다. https://www.semi.org/en/Standards/CTR_031244 ; https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics

## 2. (b) 산업 표준 및 권위 있는 실무 지침

### 2.1 어떤 표준이 직접 도움이 되는가

| 문서/기관·연도 | 공개 확인 내용 | Q115 적용 및 한계 |
|---|---|---|
| VDI 3633 Blatt 1, 2014-12, Verein Deutscher Ingenieure | 물류·자재흐름·생산 시스템의 시뮬레이션 연구 준비·실행·평가 일반 지침 | 현장 프로젝트 전체 절차. CRN 세부 알고리즘 not found. https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals |
| VDI 3633 Blatt 3, 1997-12 | 실험 계획과 결과 평가, 입력 자료 품질의 중요성. 공개 목차에 종료형·비종료형 시뮬레이션과 모형 대안 비교가 구분됨 | 우리 유한기간 판에 가장 직접 관련. 본문은 유료, CRN 조항의 정확한 문구 not found. https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-3-simulation-von-logistik-materialfluss-und-produktionssystemen-experimentplanung-und-auswertung-1 ; https://www.intertekinform.com/en-us/standards/vdi-3633-blatt-3-1997-12-1113582_saig_vdi_vdi_2587103/ |
| VDI 3633 Blatt 3 개정 프로젝트 | VDI 페이지는 예상 발표 2027-02, 목표에 따른 결과 도출·실험 기록·통계 방법 개선을 제시 | 조사일에는 미래 일정이며 확정 표준으로 인용 금지. https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-3633-blatt-3-simulation-von-logistik-materialfluss-und-produktionssystemen-experimentplanung-und-auswertung |
| NASA-STD-7009B, 2024-03-05, Office of Chief Engineer | M&S 개발·사용·신뢰성 평가; 검증과 타당화 범위, 입력과 산출값의 불확실성 기록, 결과 강건성 평가 | 표준의 직접 적용 영역은 NASA. TAKT의 증거 계약에 참조. https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf |
| NASA-HDBK-7009B, 2026-02-03 | 위 표준을 어떻게 실무에 적용하는지 설명하는 보조 지침 | 프로젝트 위험도에 맞추어 구현을 선택한다는 구조를 참고. 이번 조사에서는 공식 범위 설명 확인, CRN 전용 본문 조항 not found. https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 |
| ISO 23247-5:2026, 23247-6:2026 | 제조 디지털 스레드 및 디지털 트윈 조합의 구현 프레임워크 | 데이터·버전·연결 출처와 구성 관리 참고. 공개 초록에서 CRN 구현·VRR 규정 not found. https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/74/87425.html ; https://www.iso.org/standard/87426.html |
| SEMI E10 및 E79 | 설비 상태, 신뢰성·가용성·정비성·가동 및 생산성 지표 측정의 공통 언어 | AMS fault strata와 설비 상태 분모의 정의에 유용. CRN 표준이 아님. 표준 최신 유료 본문 수치 not found. https://www.semi.org/en/Standards/CTR_031244 ; https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics |
| ASME V&V 40, 공식 표준 카탈로그 | 의사결정에서 모형에 의존하는 정도와 오류 결과의 중요도에 비례하여 검증 신뢰성 평가 | 위험도에 맞춘 시험 강도 참고. 의료기기용 프레임워크이지 자동차 DES CRN 요구사항이 아님. https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices |
| IEC, ASTM, SAE, VDA, 기타 ISO/SEMI | 정책에 따라 이벤트 수가 변하는 DES에서 개체/사건별 난수 동기화 및 유지율을 규정하는 직접 공개 조항 | not found. 비관련 RNG 보안시험이나 품질관리 규격을 CRN 표준으로 제시하지 않는다. |

[표준/지침] NASA-STD-7009B에서 특히 §4.2.1.5–4.2.1.9, §4.2.3, §4.2.5 및 §4.3.3이 참고된다. M&S 12–14는 개념·수학·한계·허용 사용 범위의 기록, 15–18은 검증과 타당화 및 각 범위의 기록, 28–29는 입력과 결과 및 파생량의 불확실성 근거와 기록, 31은 결과 평가를 다룬다. 원문: https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf

[제안] 이를 TAKT 작업 산출물에 매핑하면 (i) random-source register, (ii) 실험 계획서, (iii) 버전 및 실행 manifest, (iv) 시드별 출력 원장, (v) 동기화 검증 로그, (vi) 통계 판정 및 승인 범위가 된다. 표준을 인용했다고 제품이 표준 인증을 얻거나 모델이 타당화되는 것은 아니다.

### 2.2 벤더의 실제 설정과 자동화 수준

| 벤더·문서 | 실제 제공하는 방식 | 순서/개수 변화에서 남는 공백 |
|---|---|---|
| Siemens, Tecnomatix Plant Simulation 10 Step-by-Step Help, 2010, Modeling Random Processes | 발생원에 스트림을 지정하고 seed table 및 EventController의 seedReset으로 재실행 제어. 서로 다른 seed table 반복 실행 | 오래된 v10 문서의 API이므로 현 버전에서 동일하다고 단정하지 않음. 같은 스트림의 호출 순서 변경은 별도 설계 필요. https://www.plm.automation.siemens.com/en_us/Images/PlantSimulation_Step-By-Step_ENU_tcm1023-143387.pdf |
| Siemens Software, Experiment Manager, 2025-02-10, 공식 교육 영상 | 입력·출력·반복·random number variant/seed·종료·통계 보고 기능 | 이벤트별 대응 및 IRN 대비 VRR 자동 검증 제공 여부 not found. https://www.youtube.com/watch?v=HKDhTbohV6M |
| Autodesk FlexSim 19/20/21 문서와 Experimenter 23.2 | randinit, 객체별 getstream, 반복 재현, 시나리오별 결과 DB·반복 출력 | 과거 문서에서 최초 사용 순서에 따른 동적 할당 확인. 모델 reset과 커스텀 스트림 초기화 시험 필요. https://docs.flexsim.com/en/19.0/Reference/CodingInFlexSim/CommandReference/CommandGroups.html ; https://docs.flexsim.com/en/20.1/Reference/CodingInFlexSim/CommandReference/Commands.html ; https://docs.flexsim.com/en/23.2/Reference/Tools/Experimenter/Experimenter.html |
| Simio, Smith & Sturrock (2024, rev. 2025), 7판 §6.3–6.4 | 입력별 스트림 번호를 분포 함수에 명시. 대안의 같은 반복에서 스트림 시작 위치를 맞춤. 역 CDF 설명 | 기본 스트림만 쓰거나 스트림 내부 순서가 달라지면 의미적 매칭은 별개. https://textbook.simio.com/SASMAA7/ch-input-analysis.html |
| Simul8, Random Numbers 및 Trials 공식 도움말 | 샘플링 지점별 스트림; reset·base stream set·반복·CI | 위치별 분리와 동적 개체별 기회 대응은 다름. Trial의 개별 KPI CI를 짝 차이 CI로 오인 금지. https://www.simul8.com/support/help/doku.php?id=features:random_numbers ; https://www.simul8.com/support/help/doku.php?id=model_building_basics:trial |
| AnyLogic, Random number generator/Parameter variation/Reproducible model runs | 기본 RNG를 공유하는 여러 블록과 사용자 Java RNG, 고정 시드 설정, 재현성을 깨는 외부 입력·동시성 등에 대한 주의 | 분기·호출 개수·객체 생성 변화에 자체 RNG 관리 필요. 공식 검색 반환 텍스트 확인, 일부 직접 열기 실패. https://www.anylogic.help/anylogic/stochastic/random-number-generator.html ; https://anylogic.help/anylogic/experiments/parameter-variation.html ; https://anylogic.help/anylogic/stochastic/reproducible.html |
| Oracle Crystal Ball / OptQuest, Run Preferences | 동일 난수열 옵션으로 가정 셀을 비교하고 극단치 존재 시 다른 시드에서도 최적화 안정성 점검 | 스프레드시트 고정 입력 가정 중심. 동적 DES 사건 대응 증거 아님. 멀티스레드 UDF의 실행 순서가 불확정이면 동일 시드 재현도 깨질 수 있음. https://docs.oracle.com/cd/E57185_01/CBOUG/ch03s03s03.html ; https://docs.oracle.com/cd/E52437_01/en/crystal_ball_users_guide/rp_sampling_tab.htm |
| NVIDIA cuRAND, Device API | Philox의 seed/subsequence/offset과 skip-ahead, 상태를 저장하여 재사용할 수 있음 | 접근 주소를 물리적 사건에 연결하는 것은 모델러 책임. GPU 사용 자체를 권하는 것은 아님. https://docs.nvidia.com/cuda/curand/device-api-overview.html |

[관행과 한계] FlexSim의 과거 문서는 초기화된 기본 스트림 0~99와 추가 스트림의 수동 초기화에 대해 설명하며, getstream이 필요할 때 객체에 번호를 부여하는 구현을 설명한다. 객체 데이터가 아닌 노드는 reset 후 재할당될 수 있다. 따라서 정책 A가 B보다 먼저 객체 X를 생성하면 X와 Y의 물리적 역할이 같더라도 자동 번호가 달라질 수 있다. 버전별 세부 구현을 확인하고 명시적인 매핑 테이블을 고정하는 것이 실무적으로 안전하다. https://docs.flexsim.com/en/20.1/Reference/CodingInFlexSim/CommandReference/Commands.html ; https://docs.flexsim.com/en/19.0/Reference/CodingInFlexSim/CommandReference/CommandGroups.html ; https://forums.autodesk.com/t5/flexsim-forum/can-you-please-explain-random-number-streams-and-how-they-are/td-p/13541685

[관행과 한계] Simio의 교육서는 스트림을 별도 입력 분포에 지정하고 반복·시나리오 시작점을 정렬하는 방법을 안내하며, 비교 출력의 양의 공분산을 기대한다고 설명한다. 이는 동일 사건 보장이 아니라 매칭 가능성을 높이는 구현이다. https://textbook.simio.com/SASMAA7/ch-input-analysis.html

## 3. (b) 실무 구현: 어떤 난수를 어떻게 주소화하는가

### 3.1 4단계 성숙도와 구현 계약

[제안] 벤더 기능을 TAKT 런타임에 가져올 때 순차적 난수 사용을 한꺼번에 교체할 필요는 없다. 아래는 자체 분류이며 외부 인증 기준이 아니다.

| 단계 | 운영 방식 | 동일한 입력을 유지할 조건 | 개선 방법 |
|---|---|---|---|
| L0 동일 시드 | 단일 또는 현행 순차 난수열 | 양 정책의 호출 순서와 종류가 같을 때 | 먼저 trace 확보 |
| L1 발생원 스트림 | 수요/고장/처리/품질/정책 등 분리 | 발생원 내부 순서가 같을 때 | stream registry와 reset |
| L2 객체 스트림 | 고정 설비/트럭/작지별 분리, 필요하면 잠재값 사전 배정 | 객체 식별자·객체 내부 발생원·순서가 같을 때 | 생성 순서와 ID 분리, 발생원도 분리 |
| L3 의미 주소 | (세계, 발생원, 개체, 기회, 변량) 조회 | 동일 물리/통계 의미의 기회가 있을 때 | 순서독립 난수 접근, 불일치 및 충돌 감사 |

벤더의 L1/L2에 해당하는 기능: https://textbook.simio.com/SASMAA7/ch-input-analysis.html ; https://www.simul8.com/support/help/doku.php?id=features:random_numbers ; https://docs.flexsim.com/en/19.0/Reference/CodingInFlexSim/CommandReference/CommandGroups.html . L3 기술 기반의 예: https://docs.nvidia.com/cuda/curand/device-api-overview.html . 이 분류는 우리 내부 제안이고 보급률은 not found.

### 3.2 발생원 및 개체 스트림 — 사용 순서를 고정하는 것이 아니라 의미를 고정한다

발생원 m, 객체 e, 반복 r에 대해 스트림 상태를 \(S_{r,m,e}\)라 정의하고,

$$U_{r,m,e,k}=\operatorname{Next}(S_{r,m,e}),$$

여기서 k는 해당 스트림의 소비 번호(무차원)이며 Next 호출 시 스트림 상태를 갱신한다. 양 정책에서 같은 초기 상태를 사용하더라도 k번째의 실제 의미가 달라지면 같은 난수가 다른 사건에 배정된다. 이 방법의 실무 사례와 결함 설명: https://scs-europe.net/dlib/2022/ecms2022acceptedpapers/0181_simo_ecms2022_0064.pdf ; https://textbook.simio.com/SASMAA7/ch-input-analysis.html

[제안] 배차 정책의 동점 처리와 정비 승인 분기를 외생 RNG에서 제거한다. 설비별 스트림은 적어도 처리시간과 고장 위험 및 복구시간을 분리한다. 정책에 따라 처리 순서가 달라지는 경우 작업 내용이 동일한 변량은 작지·공정·방문 기회 ID에 귀속한다. 기회가 생략되면 다른 주소로 당겨 쓰지 않는다.

| TAKT 변량 | 추천 주소 | 금지 또는 별도 판정 |
|---|---|---|
| 외생 작지 생성/수량 | 판, 세계, 공급/수요 프로세스, 외생 주문 순번, 속성 | 실제 완료 순서 기반 ID |
| 공통 도로 외부 혼잡 | 도로 구간, 절대 시간 버킷, 외생 충격 종류 | 트럭 호출 순서; 자기 정책이 유발한 혼잡을 강제로 고정 |
| 작지 고유 처리 요구량 | 안정적 작지 ID, 공정, 의미 있는 재작업 기회 | 다른 기계/재작업 의미까지 무조건 동일하게 결합 |
| 설비 고장/소모품 수명 | 설비/부품 ID, 수명 주기, 위험 변량 | 정비로 실제 위험이 바뀌어도 고장 시각을 강제로 같게 함 |
| 정비 작업시간 | 고장 또는 정비 의뢰의 의미 ID, 작업 변량 | 독립 수리 작업에 동일 U 재사용 |
| 트럭 초기 상태 | 초기 fleet roster의 고정 ID, 속성 | 초기화 루프 index를 가변 fleet에 무조건 매핑 |
| 정책 내부 임의 결정 | 별도 policy/planning namespace | 외생 스트림과 혼합 |

주소의 결정이 모형의 인과·물리 의미에 의존한다는 점은 본 연구의 설계 선택이다. 난수 공급자 분리 필요성에 대한 실무 근거: https://scs-europe.net/dlib/2022/ecms2022acceptedpapers/0181_simo_ecms2022_0064.pdf

### 3.3 역변환과 고장 위험의 물리적 의미

[확립] 분포의 누적함수 \(F_\theta(x)=P(X_\theta\le x)\)에 대하여 공통 균등난수 \(U\)를 각 정책의 조건부 분포에 넣는다.

$$X_{\pi}=F_{\theta_\pi}^{-1}(U),\qquad F^{-1}(u)=\inf\{x:F(x)\ge u\}.$$

U는 (0,1)의 무차원 난수, θ는 분포 모수, X는 원래 변수의 물리 단위이다. 역변환은 같은 분위수를 비교하되 정책별 주변분포가 서로 다른 것을 허용한다. 출처: Smith & Sturrock, Simio 7판 §6.4, https://textbook.simio.com/SASMAA7/ch-input-analysis.html

| 변량 | 직접 도출한 역변환 | 기호·단위 |
|---|---|---|
| 지수 대기/고장시간 | \(T=-\beta_\pi\ln(1-U)\) | β는 평균시간[min 또는 tick], T 동일 단위 |
| Weibull 수명 | \(T=\eta_\pi[-\ln(1-U)]^{1/k_\pi}\) | η는 척도[시간 또는 사용량], k는 형상[무차원] |
| Bernoulli 통과/불량 | \(I=1\{U<p_\pi\}\) | p는 조건부 발생확률[무차원], I=0/1 |
| 누적 위험시간 고장 | \(E=-\ln(1-U),\;T_\pi=\inf\{t:\int_0^t h_\pi(v)\,dv\ge E\}\) | h는 위험률[1/시간], E 및 누적위험 무차원, T[시간] |

마지막 행은 생존함수 \(S_\pi(t)=\exp[-\int_0^t h_\pi(v)dv]\)의 역변환으로 도출했다. 적용은 정책별 조건부 위험 경로가 해당 수명 모형을 따른다는 가정하에만 타당하다. 모수·위험 경로가 정비 후 달라지는 경우 해당 정책의 수명 시계가 바뀌어야 한다. 공통 역변환 원리 출처: https://textbook.simio.com/SASMAA7/ch-input-analysis.html ; 실제 설비 조건을 구분할 필요에 관한 SEMI E10 설명: https://www.semi.org/en/Standards/CTR_031244 . 구체적인 TAKT 설비 위험모형의 타당화는 not found.

[제안] 거절 샘플링이 필요한 분포에는 기회 내부의 재시도 번호만 소비하게 하거나 검증된 inverse CDF를 사용한다. 다른 사건에 거절 반복의 소비 개수가 전파되지 않아야 한다. 아래 SimPy Machine Shop은 양수 처리시간이 나올 때까지 정규변량을 재추출하는 실제 교육 예시이다. https://simpy.readthedocs.io/en/latest/examples/machine_shop.html

### 3.4 사건 주소 및 counter 기반 구현

[관행] cuRAND의 Philox API는 seed, subsequence, offset으로 시작 상태를 지정한다. 문서상 주기는 \(2^{128}\), subsequence 길이는 \(2^{64}\)이다. 이는 난수 주소 공간 및 알고리즘 특성일 뿐 시뮬레이션 출력의 분산 감소나 모든 주소 충돌 부재를 보장하는 숫자가 아니다. https://docs.nvidia.com/cuda/curand/device-api-overview.html

[제안] 의미 주소는 다음처럼 구성한다.

$$q=(\text{schema},s,r,m,e,o,v,j),\quad b=G(q),\quad U=(b+1/2)2^{-w}.$$

s는 scenario, r은 world, m은 source, e는 stable entity, o는 물리적 opportunity, v는 variate tag, j는 재시도 또는 복합 변량의 내부 번호, b는 w비트 정수 raw word, U는 균등난수이다. 마지막 식은 이상적인 실수 연산 표현이며 실제 float에서 0과 1로 반올림되는 위험을 고려해 안전한 비트 폭/변환을 사용하고 테스트한다. seed/subsequence/offset의 구성은 규정된 정수 폭에 일대일로 매핑하거나 충돌을 검사한 안정적인 주소 인코딩을 채택한다. 단순 문자열 이어붙이기, JS 객체 생성 순서, 언어별 비결정적 hash, worker/thread ID를 물리 주소 대신 쓰지 않는다. PRNG 자체는 검증된 구현을 사용한다. 기술 근거: https://docs.nvidia.com/cuda/curand/device-api-overview.html ; https://docs.nvidia.com/cuda/curand/host-api-overview.html . 엔진의 현재 언어/CPU 환경에 맞추어 선택해야 하며 CUDA 의존성 도입은 이 보고서의 요구 사항이 아니다.

[제안] 체크포인트 저장 시 RNG schema 버전, 외생 세계 ID, 순차 RNG를 쓰는 경우 상태와 counter, 의미 주소를 쓰는 경우 기회 번호의 상태까지 복원한다. 동일 주소 재조회는 새로운 사건이 아니라 같은 변량의 조회이며, 서로 독립이어야 하는 두 변량이 같은 주소를 갖는 것은 오류다. 상태를 보존하는 산업 RNG API의 예: https://www.intel.com/content/www/us/en/docs/onemkl/developer-reference-c/2026-2/vs-rng-usage-model-intel-onemkl-rng-usage-model.html (공식 검색 반환 내용 확인, 본문 직접 열기는 실패).

## 4. (c) 현장 문헌의 숫자: 유지되는 분산 감소와 실무상의 위험

### 4.1 제조사 소속 실무자의 경고 — Selmair, 2022

- Maximilian Selmair (Tesla Manufacturing Brandenburg SE), 2022, Taking randomness for granted: the complexities of applying random number streams in simulation modelling, Communications of the ECMS, Vol. 36, Issue 1. 원문: https://scs-europe.net/dlib/2022/ecms2022acceptedpapers/0181_simo_ecms2022_0064.pdf
- [사례] 동일한 두 서버의 대기열 선택을 무작위로 하는 정책과 가장 짧은 대기열을 선택하는 정책을 비교한다. 입력 조건은 다음과 같다.

| 변수 | 논문 실험의 값 |
|---|---|
| 도착 간격 | 지수분포, 평균 30초 |
| 서버 처리시간 | 균등분포 1.5–2.5분 |
| MTBF | 지수분포 평균 60시간 |
| MTTR | Erlang 분포, 평균 15시간, shape n=2 |
| 실행 기간 | 24시간 |
| 반복 | 각 정책 100,000회, 반복에 따라 다른 시드 |
| 관측 | 14.8%의 반복에서 무작위 대기열 정책의 처리량이 더 큼 |

모든 수치의 원문 URL: https://scs-europe.net/dlib/2022/ecms2022acceptedpapers/0181_simo_ecms2022_0064.pdf (정책 비교 설명 부분).

[사례] 저자는 동일 시드·스트림에서 서버별 정비 발생 횟수가 다른 것을 확인했고, 난수 소비자를 분리하도록 권고한다. 정책에 의한 호출 순서 변경, AGV fleet 크기 변경에 따른 소비자 수 변화, 초기화 순서 변화의 세 종류 문제를 설명한다.

[조건부/논쟁] 14.8%는 짝 분산 감소율이 아니다. 한 정책이 매 세계에서 반드시 우월하다는 정리는 제시되지 않았다. 처리량 역전 자체는 실제 확률적 경로의 차이일 수도 있고, 다른 정비 발생 수도 정비 위험이 이용률의 함수라면 정당한 물리적 차이일 수 있다. 따라서 해당 관측을 모두 RNG 오류로 계산할 수 없다. 오히려 사전에 같은 것으로 규정된 잠재 고장·수리 난수의 raw 값과 기회 주소를 확인해야 한다. 교정 전후의 짝 분산, 독립난수 대조, 정렬된 원시 짝별 자료: not found. 이 사례는 문제 발견의 증거이며 14.8%를 TAKT의 오류율로 옮겨서는 안 된다. 원문 URL: 위 ECMS 논문.

### 4.2 Simio의 공개 제조 사례에서 분산 감소율 역산

Jeffrey S. Smith & David T. Sturrock, 2024 (개정 2025-01-13), Simio and Simulation: Modeling, Analysis, Applications, 7th ed., Simio LLC, Appendix A.1, Figures A.5–A.6. 공식 HTML https://textbook.simio.com/SASMAA7/ch-case-studies.html ; PDF https://textbook.simio.com/SASMAA7/Simio-and-Simulation-7e.pdf ; 서지 https://textbook.simio.com/SASMAA7/ .

[사례] 자동 가공, 검사 및 불합격품의 세정·재가공이 있는 제조 교육 모형이다. 수동검사(기준 S1), 단순 자동검사 로봇 4대(S2), 복합 로봇 1대(S3)를 단일 모델의 시나리오 설정으로 비교한다. 각 실행 길이 192시간, warm-up 96시간, 시나리오당 2,000회 반복이다. 아래 완료 부품 수는 저자가 주간 완료 수라고 보고한 출력 통계이다. 모형은 교육 사례로 실제 특정 공장의 생산실적이라고 해석하지 않는다. 원문: 위 Appendix A.1.

[확립] 동일한 주변분산을 갖는 독립난수 비교를 기준으로 놓으면, \(s_B,s_A\)는 각 출력 표본 표준편차, \(s_D\)는 동일 반복의 차이 표준편차, n은 독립 짝 수이다. 이때

$$\widehat V_0=s_B^2+s_A^2,\quad \widehat V_P=s_D^2,\quad
\widehat\rho=\frac{s_B^2+s_A^2-s_D^2}{2s_Bs_A},$$

$$R=\widehat V_P/\widehat V_0,\quad VRR=1-R,\quad VRF=1/R,\quad SE_P/SE_0=\sqrt R.$$

V의 단위는 (완료 부품 수/주)^2, rho/R/VRR/VRF/SE비는 무차원이다. 동일 n 비교에서 SE는 차이 표준편차를 \(\sqrt n\)으로 나눈 값이다. \(V_0\)는 실제 IRN 실행으로 얻은 값이 아니라 동일 주변분산과 공분산 0을 가정한 계산 기준이다. 공식의 출처: https://textbook.simio.com/SASMAA7/ch-input-analysis.html ; https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/basic-statistics/how-to/paired-t/methods-and-formulas/methods-and-formulas/

| 비교 (B-A) | n | 기준/대안 평균 | 기준/대안 s | 차이 평균 [95% CI] | s_D |
|---|---:|---|---|---|---:|
| S1-S2 | 2,000 | 2255.29 / 2253.88 | 50.35 / 48.54 | 1.42 [-1.54, 4.38] | 67.48 |
| S1-S3 | 2,000 | 2255.29 / 2255.95 | 50.35 / 49.75 | -0.66 [-3.70, 2.38] | 69.33 |

수치 출처: 위 공식 PDF Figures A.5–A.6, 인쇄 페이지 455–456. 평균 차이와 각 평균의 뺄셈이 반올림 때문에 약간 다를 수 있다.

| 비교 | V0 (계산) | VP (계산) | rho (계산) | 잔여 분산 R | VRR | VRF | SE비 |
|---|---:|---:|---:|---:|---:|---:|---:|
| S1-S2 | 4891.2541 | 4553.5504 | 0.0691 | 0.9310 | 6.90% | 1.0742 | 0.9649 |
| S1-S3 | 5010.1850 | 4806.6489 | 0.0406 | 0.9594 | 4.06% | 1.0423 | 0.9795 |

[직접 계산] 위 공개 s 값을 분산 항등식에 대입했다. 완전한 의미 동기화가 얼마나 유지됐는지, 정확한 stream registry, IRN 원시 실행 결과 및 VRR 신뢰구간: not found. 통계적으로 유의하지 않은 평균 차이를 정책 동등성 또는 비열등성의 증명으로 읽어서는 안 된다. CI는 오차 허용범위와 비교해야 한다. https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/basic-statistics/how-to/paired-t/interpret-the-results/all-statistics-and-graphs/

[제안] 이 사례의 실무적 함의는 두 가지다. 재작업이 있는 생산 DES에서도 짝 차이 통계를 도구 밖으로 내보내 검증할 수 있다. 하지만 2,000회 반복 및 공통난수 기능을 사용하더라도 특정 KPI의 관측 상관이 낮으면 이득이 작다. 이 결과가 강한 개입, 8.6일 물류판, 희귀 고장에 그대로 전이된다는 근거는 not found.

### 4.3 벤더의 실제 설정 수치와 혼동하면 안 되는 수치

| 자료 | 공개 수치 | 숫자의 의미 및 제한 |
|---|---|---|
| Simul8 Trials | 기본 5회, 95% CI; base set을 반복마다 증가 | UI 기본값이지 통계적 최소 표본 크기나 VRR 아님. https://www.simul8.com/support/help/doku.php?id=model_building_basics:trial |
| Simul8 Random Numbers | 30,000 stream sets | 제공되는 세트 수이지 독립 짝의 충분성 또는 개선율 아님. https://www.simul8.com/support/help/doku.php?id=features:random_numbers |
| FlexSim 20.1 | 초기화된 기본 스트림 0–99, 추가 스트림 초기화 지원 | 특정 버전의 시작 설정이지 고정된 개체 수 제한이나 최신 사양 아님. https://docs.flexsim.com/en/20.1/Reference/CodingInFlexSim/CommandReference/Commands.html |
| Oracle Crystal Ball OptQuest | 500–1,000 trials에서 중심 통계 안정화, 꼬리 분위수 등 2,000 이상 권고; 설정 예 seed=999 | 스프레드시트 최적화의 벤더 가이드. TAKT DES 짝 수 보증이 아님. https://docs.oracle.com/cd/E57185_01/CBOUG/ch03s03s03.html |
| Minitab Paired t | 단봉형 연속분포, 경미한 왜도에서 n>20 안내, 작은 n에서는 분포/이상치 점검 | 적용조건이 있는 벤더 지침. 15짝이 자동 무효도, 21짝이 자동 충분도 아님. https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/basic-statistics/how-to/paired-t/before-you-start/data-considerations/ |
| Simio/McKinsey 자동차 생산 스케줄링 사례 | 최대 13% 처리량 개선, 3개 병렬 라인, 2시간 스케줄 대상, 시뮬레이션 약 1분 | [벤더 주장] 정책/시스템 KPI의 개선이지 VRR 아님. 같은 시드·짝 분산·독립 홀드아웃 원자료 not found. https://www.simio.com/case-studies/optimizing-manufacturing-production-scheduling-through-intelligent-digital-twin-systems |

따라서 실무 관행의 샘플 수를 종합하여 5~2,000회가 적정하다고 말하는 것도 부적절하다. 출처마다 KPI, 목적, 반복 설계가 다르다. 자동차 현장의 실제 CRN 채택률, 제조 DES의 의미 주소형 RNG가 보존하는 일반적인 분산 감소 범위, 비용·OTIF·고장 해결률 각각의 공개 IRN 대조 자료: not found.

### 4.4 "얼마나 살아남나"를 제품 숫자로 변환

[제안] 동일 시나리오와 독립 세계에서 모드별 분산을 비교한다. V0는 실제 IRN 차이 분산, Vseed는 현행 동일 시드 차이 분산, Vref는 의미 동기화 구현의 차이 분산이다. 분산비 외에 아래 보조 척도를 함께 기록한다.

$$\operatorname{Retention}_{seed|ref}=\frac{V_0-V_{seed}}{V_0-V_{ref}},\quad V_0>V_{ref}.$$

분자는 현행 방식이 독립난수 대비 줄인 분산, 분모는 선택한 참조 구현이 줄인 분산이다. 참조 구현이 분산을 줄이지 못하면 NA이다. 이 지표는 0–1로 강제 절단하지 않는다. 음수는 현행 방식이 분산을 늘린 경우, 1보다 큼은 현행 방식이 참조보다 실제로 분산이 작았던 경우다. 의미 주소형도 최적이라는 전제가 없다. 모두 동일 KPI 단위와 동일 반복 조건에서 비교한다.

계산 비용을 고려한 상대 효율은 \(E_m=V_0c_0/(V_mc_m)\)로 둔다. c는 짝당 평균 실행시간[초], E는 무차원이며 1보다 크면 동일 계산 예산에서 평균 차이의 분산이 감소하는 큰 표본 근사이다. 이 두 지표는 본 연구의 직접 정의/유도이며 표준이 규정한 공식은 아니다. 기반 분산 항등식: https://textbook.simio.com/SASMAA7/ch-input-analysis.html

[제안] 주소 정렬률, 정책별 KPI 분포, 짝 분산, 비용 효율, 정책 성과를 별개의 칸으로 관리한다. 정렬률이 100%이지만 VRR이 작거나 음수일 수 있다. 반대로 정렬이 잘못되어도 우연히 낮은 분산을 보일 수 있다. 후자는 구현 검증 실패이다.

## 5. 독립 단위·공통 기준판·희귀 원인 과표집: 현장 통계 처리

### 5.1 짝 차이 신뢰구간 및 반복 수

[관행/확립] Minitab의 paired t 공식은 각 쌍의 차이를 분석한다.

$$\bar D=\frac1n\sum_{r=1}^n D_r,\quad s_D^2=\frac{\sum_r(D_r-\bar D)^2}{n-1},\quad
CI_{1-\alpha}=\bar D\pm t_{1-\alpha/2,n-1}\frac{s_D}{\sqrt n}.$$

n은 독립 세계의 수, D·평균·표준편차·CI는 같은 KPI 단위, alpha는 오류확률, t는 Student t 분위수이다. 세계 내 이벤트·작지·틱을 각각 n에 더하지 않는다. 차이 분포가 독립이고 정규이면 정확한 t 구간, 충분한 표본에서 적절한 근사로 사용하며 심한 왜도·극단값에는 진단과 대체 방법이 필요하다. https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/basic-statistics/how-to/paired-t/methods-and-formulas/methods-and-formulas/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/basic-statistics/how-to/paired-t/before-you-start/data-considerations/

[제안] 목표 CI 반폭 w를 정하고 파일럿 표준편차 s_D로 \(n\gtrsim(z_{1-\alpha/2}s_D/w)^2\)를 계산한다. w는 비용 단위 또는 %p, z는 표준정규 분위수. 작은 표본에서는 t값을 반복 계산하고 목표 검정력과 최소 개선량도 정한다. 15짝 내부 결과는 중요한 파일럿이나 희귀 고장까지 정밀한지 알 수 없다. Minitab의 power/sample size 도구 및 Simul8 Trial Calculator의 취지: https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/power-and-sample-size/how-to/hypothesis-tests/power-and-sample-size-for-paired-t/before-you-start/overview/ ; https://www.simul8.com/support/help/doku.php?id=model_building_basics:trial

### 5.2 기준판 공유

[확립/직접 도출] 공통 기준판 B를 여러 후보 A_i에 사용하면 한 세계 안의 차이 벡터가 \((D_1,\ldots,D_K)=(B-A_1,\ldots,B-A_K)\)이다.

$$\operatorname{Cov}(D_i,D_j)=\operatorname{Var}(B)-\operatorname{Cov}(B,A_j)-\operatorname{Cov}(A_i,B)+\operatorname{Cov}(A_i,A_j).$$

따라서 후보별 결과를 독립 연구로 세어 통합하지 않는다. 위 수식은 공분산의 선형성으로 직접 도출했으며 벤더의 복수 대안 비교 및 CRN 설명에 해당한다. https://textbook.simio.com/SASMAA7/ch-intermediate-modeling.html ; https://textbook.simio.com/SASMAA7/ch-input-analysis.html

[제안] 기준판 ID를 복사하지 말고 참조로 연결한다. 세계 또는 상위 초기상태 cluster 단위로 후보 차이 벡터를 함께 bootstrap한다. 최종 후보 선정 시 K개의 사전 확정 비교가 모두 중요한 경우 예를 들어 Bonferroni 방식으로 각 CI의 alpha를 alpha/K로 설정하거나 적절한 동시 추론을 설계한다. 반복 수나 후보 추가 후 유리한 비교만 뽑는 행위를 금지한다. Minitab과 Simio 교육서의 다중 비교 주의 및 결과 export: https://textbook.simio.com/SASMAA7/ch-intermediate-modeling.html

### 5.3 희귀 고장 과표집과 배포 모집단

[표준적 통계 실무의 유추] 미국 CDC NHANES 조사 지침은 소수 집단을 더 많이 표집하고 모집단 비율 추정에는 가중치, 불확실성 추정에는 층화와 군집 구조를 반영하도록 설명한다. 이는 보건 표본조사 지침이지 공장 DES 규정은 아니다. 표본 대표성 및 독립 단위를 관리하는 방식의 유추이다. https://wwwn.cdc.gov/Nchs/Nhanes/tutorials/SampleDesign.aspx ; https://wwwn.cdc.gov/nchs/nhanes/tutorials/varianceestimation.aspx/Weighting.aspx

[제안/직접 도출] 배포 층 s가 서로 배타적이고 포괄적이며 가중치 p_s를 알고 있고, 층 간 독립인 n_s개의 독립 짝을 썼다면

$$\hat\Delta=\sum_s p_s\bar D_s,\qquad
\widehat{\operatorname{Var}}(\hat\Delta)=\sum_s p_s^2s_{D,s}^2/n_s,\qquad \sum_s p_s=1.$$

p_s는 운영 모집단 확률, n_s는 해당 층 독립 세계 수이다. 같은 세계를 여러 층에 사용하거나 p_s가 추정치이면 층간 공분산과 가중치 불확실성을 추가한다. 층별 결과 단위를 통일한다. 실험에서 고장 원인을 많이 뽑았다고 실제 발생률이 높은 것이 아니다. 배포 p_s를 모르거나 실험 주입이 실제 조건부 분포를 대표하지 못할 때는 가중 평균의 주장 대신 층별 조건부 효과만 보고한다.

| 설명용 예(외부 실측 아님) | 흔한 원인 | 희귀 원인 | 합성 |
|---|---:|---:|---:|
| 배포 p | 0.95 | 0.05 | 1 |
| 시험 표본 n | 100 | 100 | 200 |
| 층 개선량[%p] | 2 | 30 | 단순 표본 평균 16%p, 배포 가중 개선 3.4%p |

출처는 층화/가중에 대한 위 CDC 지침과 직접 산술이다. TAKT의 실제 원인별 배포 p_s: not found.

CDC가 사용하는 설계효과는 복합 표집의 분산과 같은 크기의 단순무작위 표집 분산의 비이다. 이를 참고하여 시드 세계 군집의 영향을 별도로 보고할 수 있지만 위 CRN의 R과 동일한 지표로 취급하지 않는다. https://wwwn.cdc.gov/nchs/nhanes/tutorials/varianceestimation.aspx/Weighting.aspx

## 6. (d) 공개 접근 자료와 재현용 벤치마크

| 자료 | 얻을 수 있는 것 | 접근 조건 및 얻지 못한 것 |
|---|---|---|
| Selmair, ECMS 2022 | 제조사 소속 저자의 두 큐 정책/정비 사례와 실험 조건 | 공개 PDF 열람. 모형 전체 코드, 100,000짝 원자료 및 교정 전후 표 not found. 별도 코드 재배포 라이선스 not found. https://scs-europe.net/dlib/2022/ecms2022acceptedpapers/0181_simo_ecms2022_0064.pdf |
| Simio 7판 제조 사례 | 주간 완료 수, 비용, CI, 짝 분석 결과 | 공식 HTML/PDF 공개 열람, 저작권 보유. 책에 모델/데이터 획득 안내는 있으나 A.1 원시 2,000짝 데이터 및 재배포 권리 not found. 상용 프로그램 필요할 수 있음. https://textbook.simio.com/SASMAA7/ch-case-studies.html ; https://textbook.simio.com/SASMAA7/ |
| SimPy Machine Shop | 처리, 고장, 수리, 선점에 따른 이벤트 변경을 재현할 공개 예제 코드 | MIT 라이선스(저작권 및 허가문 유지). 별도 실측 공장 데이터가 아닌 합성 모델. https://simpy.readthedocs.io/en/latest/examples/machine_shop.html ; https://simpy.readthedocs.io/en/latest/about/license.html |
| NVIDIA cuRAND Philox 및 예제 | seed/subsequence/offset 및 순서 지정 구현 참조 | 공식 공개 문서·예제, CUDA 라이선스/해당 예제 조건 확인 후 재사용. 독립 자동차 CRN 결과 없음. https://docs.nvidia.com/cuda/curand/device-api-overview.html ; https://docs.nvidia.com/cuda/curanddx/examples/philox.html |
| VDI 3633 | 공식 카탈로그와 목차, 물류 시뮬레이션 실험계획 | 전체 지침은 구매 필요. 공식 원문을 무단 재배포하지 않음. https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-3-simulation-von-logistik-materialfluss-und-produktionssystemen-experimentplanung-und-auswertung-1 |
| NASA-STD-7009B | 검증·불확실성·사용 범위의 공식 문서 및 기록 요구사항 | 기관 사이트에서 공개 열람 가능, 제조 CRN 데이터셋 아님. https://standards.nasa.gov/standard/NASA/NASA-STD-7009 |

[사례] SimPy 예제는 10대 설비, 평균 처리시간 10분/표준편차 2분, 평균 고장 간격 300분, 수리 30분, 4주 기간, 초기 seed 42로 설정되어 있다. 처리시간의 양수 조건을 만족할 때까지 난수를 다시 뽑고 고장 시각에는 별도 지수난수를 같은 Python random 모듈로 뽑는다. 이 예제는 난수 소모 순서 변화가 발생하기 쉬운 구조로, 범용 순차 RNG와 분리·주소화 RNG를 대조하는 적합한 회귀시험 출발점이다. 원문: https://simpy.readthedocs.io/en/latest/examples/machine_shop.html . 예제 자체의 CRN 비교 결과 및 VRR not found.

## 7. (e) 우리 시뮬레이터의 재현 시험 — 현장 도구처럼 운영한다

### 7.1 실험 계획서 및 대조군

[제안] 다음 계획은 사용자가 승인한 판정 계약을 대체하지 않는다. NASA의 기록·V&V 관점, VDI의 실험 계획, Simio/Simul8의 반복 단위를 참고해 실험을 분리했다. https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-3-simulation-von-logistik-materialfluss-und-produktionssystemen-experimentplanung-und-auswertung-1 ; https://textbook.simio.com/SASMAA7/ch-intermediate-modeling.html ; https://www.simul8.com/support/help/doku.php?id=model_building_basics:trial

| arm | 정의 | 검증 목적 |
|---|---|---|
| I | 현재 엔진과 독립 세계로 B/A 실행 | 독립난수 기준 V0 |
| I-key | 의미 주소 엔진과 독립 세계로 B/A 실행 | RNG 교체에 따른 주변분포·비용 변화 확인 |
| S | 현행 동일 시드 | 기존 방식의 잔여 분산과 정렬 진단 |
| P | 발생원별 스트림 | 외생/정책·처리/고장/수리 격리 효과 |
| E | P + 고정 개체별 스트림 및 필요한 사전 잠재값 | 순서 변경 시 객체 대응 |
| K | 의미 주소/기회별 난수, 필요한 역 CDF | 분기·추가·삭제 및 checkpoint 복원 |

모든 arm에서 모델 의미, 기간, 외생 입력 분포·종속 구조, 초기 상태 분포, 정책, 장부를 유지한다. PRNG 구현 변경만 허용한다. 각 RNG 모드의 비용, 분산, 주변분포를 분리해 비교한다.

| split | 기준 및 후보 | 고정/미사용 조건 |
|---|---|---|
| 개발 1 | SimPy Machine Shop 공개 예제를 아래 절차로 확장 | 오류 유형을 의도적으로 만들고 로그를 점검 |
| 개발 2 | EU-LEIPZIG 기준판의 빈 복귀 정책 vs 머무름 정책 | 내부 24,780틱, 동일 장부, 기존에 사용한 seed는 파일럿에만 |
| 홀드아웃 L | EU-LEIPZIG 동일 비교 | 개발·튜닝에 미사용한 독립 세계 |
| 홀드아웃 X | Škoda 또는 Toyota-area 등 중 실제 미사용 판 하나를 사전에 확정 | 판의 지도·수요·fleet 파라미터를 봉인. 제안: Škoda, 기존 활용 여부를 확인해야 함 |
| AMS 파일럿/홀드아웃 | 현행 승인·레버 선택 vs 후보 정책 | 고장 원인과 강도 층 및 상위 초기 snapshot 분리. 동일 고장 이벤트 자체가 사라지는 경우도 실패 제외 없이 기록 |

내부 판·기준 정책 정보는 프로젝트 brief(공개 URL not found)에서 가져왔다. 실제 미사용 판 여부, 해당 정책의 최종 활성화 버전, 기존 마진은 not found. 제안 초기 파일럿은 각 주요 층 30개 독립 짝, 홀드아웃은 목표 반폭·최소효과에 따른 표본 수를 사전에 확정한다. 30은 벤더 규정이 아니며 실행 비용/희귀사건 분포에 따라 조정해야 한다. 표본설계 근거: https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/power-and-sample-size/how-to/hypothesis-tests/power-and-sample-size-for-paired-t/before-you-start/overview/

### 7.2 공개 Machine Shop 기반 시험의 구체적 재현 절차

[제안] 원본은 MIT인 SimPy Machine Shop(위 §6 URL). 다음은 원본을 수정하는 명세이지 공개 원본의 결과를 재인용한 것이 아니다. 실제 수정 및 실행은 이번 보고서에서 수행하지 않았다.

1. SimPy 버전·Python 버전·원본 예제 해시를 고정한다. 원래 설비·기간·처리/고장 분포 및 수리 시간을 유지한다.
2. B는 원본의 설비 고장 수리를 우선하는 규칙이다. A는 명시적으로 다른 정책을 시험한다. 예: 기타 작업의 preempt 여부 또는 수리 자원 추가. 수리 자원 추가 팔에서는 고장 위험의 물리적 의미 자체는 동일하게 유지한다.
3. 원본의 고장 프로세스는 일정 간격으로 고장 기회를 생성하고 이미 고장 중인 경우 실제 interrupt를 하지 않는다. 이 의미에 맞춰 (machineId, external_failure_opportunity) 카운터는 실제 수리 성공/실패와 관계없이 증가시킨다. 별도 고장 위험 모형을 시험할 때는 별도 실험으로 기록한다.
4. 처리시간은 원본의 양수 정규분포 재추출 방식을 주변분포 목표로 둔다. P/E는 발생원 또는 설비 스트림, K는 (machineId, part_opportunity, processing, retry) 주소로 처리한다. 분포를 inverse CDF로 바꿀 때는 양수 절단분포의 역함수를 사용하며 그냥 일반 정규분포로 바꾸지 않는다.
5. 시작할 때 설비 생성 순서를 역순으로 바꾼다. 별도 변형에서는 실제 물리결정에 사용되지 않는 진단 RNG 호출을 삽입하거나 삭제한다. 우선순위 동률의 tie-break도 안정적 설비 ID로 고정한 시험을 둔다. 로그에서 공통 기회 raw bits를 비교한다.
6. B/B 동일 정책의 체크포인트와 완전 재실행이 일치하는지 먼저 확인한다. 각 정책에서 4주간 생산 수, 고장 기회 수, 실제 interrupt 수, 수리 대기시간, 짝 차이 분산을 기록한다.
7. I, I-key, S, P, E, K를 봉인된 반복 manifest로 실행한다. 홀드아웃은 예를 들어 고장 평균 및 수리시간 설정을 바꾼 별도 모형 층으로, 변경값을 시험 전에 등록한다. 모델에 없는 실제 공장 수치로 표방하지 않는다.

원본 코드의 모델 경계·고장 프로세스 및 양수 처리시간 재추출 근거: https://simpy.readthedocs.io/en/latest/examples/machine_shop.html

### 7.3 실제 TAKT 로그와 검사기

[제안] 최소한 다음 구조를 매 실행 저장한다. 실무의 실행별 output export 및 재현 기능을 더 세분한 자체 명세이다. https://docs.flexsim.com/en/23.2/Reference/Tools/Experimenter/Experimenter.html ; https://textbook.simio.com/SASMAA7/ch-intermediate-modeling.html

~~~text
experiment_id, split, scenario_id, fault_stratum, population_weight,
independent_world_id, parent_snapshot_cluster_id, baseline_run_id, arm,
policy_commit, engine_commit, config_hash, initial_state_hash,
rng_algorithm, rng_version, rng_schema, root_seed, stream_registry_hash,
source_id, stable_entity_id, opportunity_id, variate_id, retry_id,
raw_bits_hex, transform_version, transform_parameters,
event_time, event_type, match_contract, decision_id, observed_state_hash,
ledger_version, horizon, tick_seconds, due_count, ontime_count,
fault_opportunity_count, resolved_count, cost, wall_seconds, terminal_status
~~~

검사 알고리즘 의사코드:

~~~text
for each (scenario, world, mode):
    assert frozen_config_and_policy_versions
    for each baseline / candidate pair:
        expected = predeclared semantic opportunities that must match
        # Pair by semantic address, never by event-list order.
        compare raw bits for expected common addresses
        report missing expected, mismatching, duplicate-key, unmatched
        separately report policy-only opportunities and unused potentials
        assert no new independent variate reuses an existing address
        assert evaluator cannot disclose hidden future values to policy
        persist output vector and runtime by world
for each split, scenario, KPI, mode:
    estimate marginal means/variances and paired differences
    compute rho, R, VRR, VRF, Retention, Eff
    resample independent world clusters; shared baseline vector stays intact
    apply preregistered uncertainty and policy-acceptance criteria
~~~

정렬 분모는 두 팔에서 실제 관측된 주소 교집합만 사용하지 않는다. 독립적으로 작성된 공통 기회 계약에 따라 원래 반드시 발생/조회해야 했던 주소가 누락되었으면 실패로 기록한다. 반면 실제로 한 정책에서만 필요한 기회는 정책 전용으로 분류한다. 로그가 누락된 경우 성공으로 취급하지 않는다.

### 7.4 반증 조건 및 판정

[제안] 다음 판정은 우리 자체 설계 초안이다. 외부 규격 요구값 또는 달성 결과가 아니다.

| 시험 | 통과 기준 | 무효화/기각 |
|---|---|---|
| 재현성 | 동일 정책·세계·버전에서 raw/KPI 일치, checkpoint 복원 후 동일 history | 같은 조건의 재실행 또는 복원에서 불일치 |
| 주소 | 사전 지정된 공통 주소 raw 불일치 0, 예상 주소 누락 0, 의도치 않은 주소 재사용 0 | 단 한 건이라도 있으면 동기화 주장은 무효 |
| 주변분포 | 양 정책 각각 원래 목표 분포와 독립 모드 결과를 사전 동등성 마진 내 비교, 의존구조도 확인 | 특정 고장·정비/수요의 분포 또는 정책 정보집합 변경. 단순히 p>0.05는 동등 증거가 아님 |
| 비교 이득 | 홀드아웃 주 KPI에서 VRF의 95% CI 하한>1 | 상한<1이면 해당 층에서 분산감소 주장을 반증. 1 포함은 미확정 |
| 추가 이득 | \(V_{seed}/V_{key}\)의 CI 하한>1 | 참조 의미주소가 현행보다 효율적이라는 주장 미확정/반증 |
| 비용 효율 | E의 CI 하한>1, 또는 재현성 자체의 가치를 별도 승인 | E<1이면 속도/정밀도 이유만으로 채택 금지 |
| 배포 판정 | 배포층 효과의 불확실성 및 기존 법규·경제성·OTIF·미완료 작업 조건 충족 | 분산 감소와 정책 채택을 혼동하지 않음 |
| 홀드아웃 | 사전에 정한 판·고장 층·독립 시드에서 같은 주장을 재현 | 일부 층에서만 이득이면 적용 범위를 제한 |

상대비용·분산비의 구간은 분모와 분자를 함께 다시 계산하는 세계 단위 bootstrap 등으로 산출하고, IRN과 CRN 모드 간 의도적 공통 cluster가 있다면 전체 벡터를 함께 추출한다. 예시 bootstrap 반복 수 10,000회는 제안값이다. 극단값·작은 n·0 분산 등에서 불안정성을 진단하고 사전 계획에 따라 추가 독립 반복 또는 대체 방법을 사용한다. 판정에 필요한 실제 비용 및 OTIF 비열등 마진은 내부 정책 계약에서 가져와야 하며 이번 질문에서 숫자는 not found. 기반 근거: https://textbook.simio.com/SASMAA7/ch-input-analysis.html ; https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/basic-statistics/how-to/paired-t/interpret-the-results/all-statistics-and-graphs/ ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009

### 7.5 지식베이스에 남길 주장 카드와 결과표 (미실행)

[제안] 비교 결과가 없으면 수치를 not found로 남긴다. 정책별 절감과 RNG 효율은 서로 다른 주장 ID로 관리한다.

| split/층 | 비교 RNG | 독립 n | 개선 평균/CI | V0, VP | VRR/VRF/CI | Retention/E | 주소 오류 | 상태 |
|---|---|---:|---|---|---|---|---|---|
| SimPy fixture | I/I-key/S/P/E/K | 예정 | not found | not found | not found | not found | not found | pending |
| Leipzig pilot | 동일 | 초기 30 제안 | not found | not found | not found | not found | not found | pending |
| Leipzig holdout | 동일 | 파일럿 후 봉인 | not found | not found | not found | not found | not found | pending |
| 외부 판 holdout | 동일 | 사전 확정 | not found | not found | not found | not found | not found | pending |
| AMS 원인별 holdout | 동일 | 층별 확정 | not found | not found | not found | not found | not found | pending |

필수 claim card: 대상 배포 모집단과 제외 범위, sampling/cluster 단위, source register 및 schema, 공유 기준판 ID, 분모/장부 버전, 독립 및 공통 결합 방식, 통계치/CI와 계산 비용, 원시 자료 위치, 테스트 split, 실패 조건, 허용 사용 범위. 참고 지침: https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://wwwn.cdc.gov/Nchs/Nhanes/tutorials/SampleDesign.aspx ; https://textbook.simio.com/SASMAA7/ch-intermediate-modeling.html

## 8. 관행과 학술 방법 사이의 간극, 조사 한계

| 질문 | 실무 공개 근거의 상태 |
|---|---|
| 시드 고정·스트림 분리·실험 반복 및 CSV/결과 DB | [관행] 명시적으로 지원. https://textbook.simio.com/SASMAA7/ch-input-analysis.html ; https://docs.flexsim.com/en/23.2/Reference/Tools/Experimenter/Experimenter.html |
| 동적 객체·조건 변화에 의미 주소를 자동으로 부여하는 표준 제조 DES 기능 | not found. 개별 RNG primitive와 객체 stream은 있지만 자동 물리 의미 매핑을 보증한다는 근거 없음. https://docs.nvidia.com/cuda/curand/device-api-overview.html ; https://docs.flexsim.com/en/19.0/Reference/CodingInFlexSim/CommandReference/CommandGroups.html |
| 같은 시드만으로 완전한 stochastic match | [조건부/논쟁] 제조업 실무자 모형에서 문제 보고. https://scs-europe.net/dlib/2022/ecms2022acceptedpapers/0181_simo_ecms2022_0064.pdf |
| 특정 제조 교육 모형의 VRR | [사례/직접 계산] 주간 완료수 4.06–6.90%, 공분산 0의 계산 기준 대비. 별도 IRN 결과 및 CI not found. https://textbook.simio.com/SASMAA7/Simio-and-Simulation-7e.pdf |
| 실제 자동차 물류에서 M0–K를 동일 예산으로 비교한 공개 실험 | not found. 위 수치를 외삽하지 않는다. |
| 실무에서 희귀 고장 과표집과 공통 기준판 종속성까지 일관되게 자동 처리하는 벤더 제품 | not found. 별도 통계 원장 및 가중/군집 추론 필요. |
| 모든 DES에서 통하는 보장 분산 감소율/최소 반복 수 | not found. 공분산, KPI, 모델, 목적에 따라 별도 판단. https://textbook.simio.com/SASMAA7/ch-input-analysis.html ; https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/basic-statistics/how-to/paired-t/before-you-start/data-considerations/ |

조사 제한: 유료 VDI 및 ISO/SEMI 표준의 전체 본문을 열람하지 않았으므로 공개 초록/목차·기관 설명 이상으로 규정 내용을 단정하지 않았다. NASA 표준의 PDF 텍스트 및 일부 페이지 이미지를 확인했다. Selmair, Simio, Siemens PDF는 공개 본문 추출 텍스트를 확인했으나 페이지 이미지 요청 일부가 실패했다. Simio의 짝 t 표는 PDF에서 추출된 Figure A.5/A.6 수치와 공식 HTML의 사례 설명을 근거로 사용했다. AnyLogic, Intel, CDC 일부 문서 및 FlexSim 구버전은 직접 열기가 실패하거나 legacy 안내로 연결되어 공식 검색 반환 텍스트에 한정해 인용했다. 벤더 사업 사례는 독립 검증 보고서로 간주하지 않았다. 관련 표준의 보편적인 CRN 조항이나 실제 공장 원시 짝별 데이터, 현행 TAKT 코드와 성과는 확인하지 못했다(not found). 제안한 테스트 및 주소 설계·반복 수·홀드아웃 선택은 미실행 초안이다. 기존 학술 조사와 중복되지 않도록 학술 논문을 일반적으로 반복하지 않았으며, Selmair 논문은 제조 실무자의 직접 경험을 담은 예외적인 현장 출처로 선정했다.

## 9. 최종 권고 — 이 시각이 우리 사례에서 바꾸는 것

| ID | 이 시각이 바꾸는 것 | 근거 원문 URL |
|---|---|---|
| P01 | 같은 시드 여부가 아니라 발생원/객체/기회별 난수 계약과 실행 원장 관리 | https://scs-europe.net/dlib/2022/ecms2022acceptedpapers/0181_simo_ecms2022_0064.pdf ; https://textbook.simio.com/SASMAA7/ch-input-analysis.html |
| P02 | 스트림 번호를 명시적으로 고정, 객체 생성 순서와 난수 ID 분리, reset 및 복원 검사 | https://docs.flexsim.com/en/19.0/Reference/CodingInFlexSim/CommandReference/CommandGroups.html ; https://www.plm.automation.siemens.com/en_us/Images/PlantSimulation_Step-By-Step_ENU_tcm1023-143387.pdf |
| P03 | 정책별 분포에 공통 분위수 적용, 거절 샘플은 기회 내부로 격리 | https://textbook.simio.com/SASMAA7/ch-input-analysis.html ; https://simpy.readthedocs.io/en/latest/examples/machine_shop.html |
| P04 | 사건 소비 순서 대신 의미 주소를 사용하되 기존 발생원 구조와 주변분포를 유지 | https://docs.nvidia.com/cuda/curand/device-api-overview.html ; https://scs-europe.net/dlib/2022/ecms2022acceptedpapers/0181_simo_ecms2022_0064.pdf |
| P05 | 짝 분산 감소율과 유지율을 직접 측정, 현장 교육 사례의 4.06–6.90%를 기대 성능으로 오인하지 않음 | https://textbook.simio.com/SASMAA7/Simio-and-Simulation-7e.pdf ; https://textbook.simio.com/SASMAA7/ch-input-analysis.html |
| P06 | 기본 반복 5회 등의 UI 숫자 대신 KPI 차이의 목표 CI·검정력으로 n 설정 | https://www.simul8.com/support/help/doku.php?id=model_building_basics:trial ; https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/power-and-sample-size/how-to/hypothesis-tests/power-and-sample-size-for-paired-t/before-you-start/overview/ |
| P07 | 복수 후보가 공유한 baseline을 독립 표본처럼 중복 집계하지 않고 world vector로 분석 | https://textbook.simio.com/SASMAA7/ch-intermediate-modeling.html |
| P08 | 희귀 고장 조건부 효과와 실제 배포 가중 개선, 군집 불확실성을 분리 | https://wwwn.cdc.gov/Nchs/Nhanes/tutorials/SampleDesign.aspx ; https://wwwn.cdc.gov/nchs/nhanes/tutorials/varianceestimation.aspx/Weighting.aspx |
| P09 | SimPy MIT Machine Shop을 외부 회귀시험으로 사용, 실제 TAKT에서 독립 난수 및 미사용 판 검증 | https://simpy.readthedocs.io/en/latest/examples/machine_shop.html ; https://simpy.readthedocs.io/en/latest/about/license.html |
| P10 | 평가용 정보와 정책의 관측 정보 분리, 적용 가능 범위·버전·불확실성 및 승인 기록 | https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-3-simulation-von-logistik-materialfluss-und-produktionssystemen-experimentplanung-und-auswertung-1 |
| P11 | AMS 설비 상태와 고장 평가 분모를 일관되게 정의, 물류/정비 정책의 KPI 개선과 RNG 검증 분리 | https://www.semi.org/en/Standards/CTR_031244 ; https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics |
