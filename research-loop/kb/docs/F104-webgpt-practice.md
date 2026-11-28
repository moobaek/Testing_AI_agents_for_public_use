---
id: F104-webgpt-practice
question_id: F104
domain: factory-sim
source: webgpt-practice
title: 원인 확률 트리의 교정과 복수 고장
origin: research-loop/context/files/01-FACTORY-SIM-BRIEF.md — 피시본 다음 확률 트리 단계
---
# F104 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F104 현장 실무 연구 보고서 — 동시 고장 원인의 확률 나무를 어떻게 보정하고 검증할 것인가

조사일: 2026-11-29. 관점: 현장 실무·표준·벤더에 한정. Deep Research 미사용. 기존 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F104/webgpt.md 를 GitHub 플러그인으로 읽고, 해당 보고서의 합성 실험 및 일반 BN 이론을 반복하지 않고 산업 표준, FMECA 기반 초기화, 반도체 현장 협력 사례, 실제 물리 시험대 데이터를 중심으로 조사했다.

## 0. 결론

**채택할 것은 확률 나무 자체가 아니라, 관측·정답·확률·조치의 네 가지 기록을 분리하여 실제 결과로 다시 보정하는 진단 운영 절차다.**

- [표준] ISO 13379-1:2025는 무고장 가설, 센서 이상 검증, 고장 가설 검증, 진단 종합, 조치 및 후속 확인을 진단 절차로 다룬다. SEMI E157은 레시피 단계와 설비 모듈에 연결된 trace, E116은 모듈별 상태·상태 체류시간·차단 사유 기록의 근거를 제공한다. 이러한 정보는 AMS에서 기저율과 증상의 조건을 정의하는 데 우선 필요하다. https://www.iso.org/standard/88027.html ; https://standards.iteh.ai/catalog/standards/iso/d9c086bc-af50-41d5-98d1-76d0c775e2f2/iso-13379-1-2025 ; https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking ; https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking
- [산업 협력 실증의 제한] Festo와 수행한 Wilhelm 등(2026)의 FMECA→온톨로지→BN 사례는 20개 선정 고장 사례에서 25개 질의 시험을 모두 통과했지만, 저자가 실제 확률분포를 검증한 것은 아니라고 명시한다. https://doi.org/10.1007/s00170-025-17136-9
- [실무 도구] BayesFusion GeNIe/SMILE는 결함 확률과 추가 진단 검사 순위를 별도로 제공하며 복수 결함의 정보가치 계산과 그 최적성 한계를 문서화한다. MathWorks Simulink Fault Analyzer/Test Manager는 서로 다른 모델 요소에 대한 복수 고장 조합, 주입 조건, 실행 결과 및 고장 활성 기록을 관리한다. https://support.bayesfusion.com/docs/GeNIe/diagnosticvoi.html ; https://support.bayesfusion.com/docs/SMILE/diagnosis.html ; https://www.mathworks.com/help/fault-analyzer/ug/run-fault-tests.html
- [이번 보고서의 새 실행 결과] 실제 유압 시험대의 공개 기록 2,205 사이클(4개 중첩 고장 축)에서 학습에 없던 심각도 조합 28개/318사이클을 평가했다. 단순 독립 나이브 베이즈에 별도 보정 자료로 로짓 적합한 B1c의 원인 평균 Brier는 0.1809, 공동 증거와 결합분포를 갖는 축약모형 M은 0.1931이었다. M은 동일 주변확률을 독립 곱으로 구성한 B2보다 공동분포 Brier가 오히려 나빴다(0.8866 대 0.8794). 이 실험에서 복잡한 공동모형의 우월성은 성립하지 않았다. 이 수치는 본 보고서의 독립 재분석이며 원 데이터 논문의 보고값이 아니다. 데이터: https://doi.org/10.24432/C5CW21 ; 재현 방법은 6절.
- [not found] ISO/IEC/SEMI가 정한 반도체 동시 원인별 Brier 합격 수치, 보정 기울기 허용 범위, 실제 12단계 생산라인의 완전한 고장주입 정답 및 확률 로그, TAKT 전이 가능한 CPT/공통원인 계수, AMS 원시 확률 로그. 미확인 항목을 현장 표준인 것처럼 채우지 않는다.

## 1. 조사 범위와 증거 등급

본 보고서는 TAKT의 clean, resist coat, DUV exposure, develop, plasma etch, post-etch metrology, dicing, die attach, wire bonding, molding, final electrical test, mark & pack을 대상으로 하는 AMS 확률 나무를 검토한다. 검토 기준은 사용자가 제시한 내부 수치와 2026-11-28 내부 01-FACTORY-SIM-BRIEF.md(프로젝트 AI의 잠정 요약, 외부 URL not found)이다. 전 공정의 원시 코드나 이벤트 로그를 검증한 것은 아니다.

| 내부 현황 | 수치 | 실무 관점의 해석 |
|---|---:|---|
| 고정 시점 / 채점 이벤트 | 62 / 81 | 시점과 이벤트 및 자산 식별자를 연결해야 함 |
| 감지 | 59/65 | 진짜 원인 확인과 경보 확인은 별개 |
| 장비 적중(단일/복수 허용) | 14/71, 42/71 | 복수 제시가 개선될 가능성은 보이지만 거짓 양성·후보 수 미확인 |
| 원인 / 레버 연결 | 8/71, 7/71 | 설비 타게팅과 원인·조치의 지식 연결 각각 점검 |
| 해결 | 0/81 | 경제 조건을 포함한 별도 판정 |
| 상위 1위 장비 정답 | 16/92 | 점수 보정과 랭킹 정확도는 다른 목표 |
| 진짜 설비 직접 정비 | 5/5 물리 제거 | 선택의 개선 여지가 있다는 소규모 표적시험 |
| what-if | 약 79초/후보, 전체 120초 예산 | 진단 확률 계산과 물리 평가의 시간을 분리해야 함 |
| 소모품 / 단기 이벤트 | 4/5 이미 정비 승인; 일부 사람·사고·차량 이벤트 자연 종료 | 조치 불가능 또는 무효가 진단 오류와 혼동되면 안 됨 |

분모가 서로 다르므로 하나의 조건부 확률 연쇄로 곱할 수 없다. 위의 수치를 외부 반도체 산업 평균으로 인용하지 않는다.

증거 분류는 (S) 표준 발행기관의 공식 범위/공개 본문, (G) 정부기관·공공 연구소 실무 지침 및 자료, (V) 벤더 공식 기능 문서/자기보고, (I) 산업 파트너와 수행한 공개 사례, (D) 공개 데이터의 이번 독립 분석, (P) 우리 시스템 적용 제안으로 구분한다. 표준이 데이터 계약과 업무 흐름을 뒷받침한다고 해서 특정 BN 구조나 보정 성능을 인증하지는 않는다.

## 2. (a) 현장 의사결정과 관측 단위

### 2.1 가장 직접적인 진단 표준: ISO 13379-1:2025

ISO 13379-1:2025, *Condition monitoring and diagnostics of machine systems — Data interpretation and diagnostics techniques — Part 1: General guidelines*, 제2판(2025-10)은 2012년 제1판을 대체한다. 발행기관 범위와 공개 미리보기 3.1, 4, 5.3 등을 확인했다. 정식 전체 표준은 유료이며 7.5와 부속서 H의 세부 산식 및 적합성 판정 요건 전체는 not found(공개 열람 한계). https://www.iso.org/standard/88027.html ; https://committee.iso.org/standard/39836.html ; https://standards.iteh.ai/catalog/standards/iso/d9c086bc-af50-41d5-98d1-76d0c775e2f2/iso-13379-1-2025

진단 프로세스를 TAKT에 대입한 대응표(P):

| ISO 13379-1:2025 4절 진단 단계의 요지 | AMS 구현 제안 |
|---|---|
| 이상 유효성 확인 | 센서 자체 오류, 지연, 데이터 품질 이상을 원인 후보에서 분리 |
| 증상 및 운전·고장·정비 기록 수집 | 센서뿐 아니라 모듈, 레시피, 정비 이력, 차단 사유 등 당시 알려진 자료 수집 |
| 분석 | 상태별 정상 기준, 패턴·PCA 요약 |
| 가설 설정 | 단일·동시 원인 및 무고장 가설 포함 |
| 가설 검증 | 검사, 추가 센서 확인, 가능한 경우 축약/물리 what-if로 반증 |
| 진단 종합 | 배제되지 않은 가설과 확인된 가설을 구별 |
| 조치 추천 | 가용성·안전·경제 제약에 따라 조정, 교체, 점검 또는 추가 관측 |
| 후속 확인 | 조치 후 회복 여부를 별도 원장에 기록, 가설 및 확률계수 갱신 |

표의 근거: https://standards.iteh.ai/catalog/standards/iso/d9c086bc-af50-41d5-98d1-76d0c775e2f2/iso-13379-1-2025 ; 일반 모니터링 절차 ISO 17359:2018 https://www.iso.org/standard/71194.html

특히 표준의 confidence level은 진단/예후의 확실성을 나타내는 지표로서 알고리즘이나 가중 평가로 산출할 수 있다. 그러므로 DGN 등급, AI 점수, 확률값처럼 보이는 수치를 경험적으로 보정된 원인 발생 확률과 동일시할 수 없다. 5.3.3에서 DET(증상 감지 가능성), DGN(감지된 증상의 진단 신뢰), PGN(예후 신뢰)의 예시 등급은 각각 1~5이며 사용자 목적에 따른 척도라고 명시한다. IEC 60812식 detectability 방향과 ISO 13379의 DET 방향이 반대임도 공개 본문에서 확인된다. https://standards.iteh.ai/catalog/standards/iso/d9c086bc-af50-41d5-98d1-76d0c775e2f2/iso-13379-1-2025

**따라서 현장 표준에 기반한 판정으로는 '등급 5/5 = 100% 원인 확률'이라는 변환을 금지하는 것이 적절하다(P).** 등급은 전문가 우선순위나 초기 모델의 근거이지 빈도 검증을 대신하지 않는다.

### 2.2 반도체 설비 데이터 단위: SEMI

| 표준(공식 카탈로그 확인 판본/범위) | 확립된 표준 범위 | AMS의 계측 대응(P) |
|---|---|---|
| SEMI E10-0422, RAM/utilization | 6개 기본 설비 상태가 상호 배타적; UDT는 비계획 정지에 대응. 장비·모듈·클러스터에 대한 MTBF, MCBF, MWBF, MTTR 등 | 시간/사이클/작업량별 기저율의 분모. 단, 상호 배타적인 것은 시간 상태이지 고장 원인의 집합이 아님. https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization |
| SEMI E116-0726, Equipment Performance Tracking | 모듈·장비 상태 및 전이, 상태 체류시간, 작업 차단 사유의 자동 기록 | 상태별 실제 노출과 차단 사유를 계측. 장비 자체 고장과 재료 대기 등 구분. https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking |
| SEMI E157-1125, Module and Substrate Process Tracking | 레시피 단계에서 trace·요약 데이터와 process job, recipe, substrate 등 문맥 연결 및 시작/종료 기록 | 레시피 단계별 정상기준과 원인 증상 조건부 분포, 관측 시각과 공정 식별자 연결. https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking |
| SEMI E120/E125/E134/E164 | 공통 설비 모델, 자기 기술, 데이터 수집 관리, EDA 공통 메타데이터 | 자산·센서·기능의 ID 및 버전, 수집 계획과 증거 계보를 기록. https://www.semi.org/en/products-services/standards/information_and_control |
| SEMI E151/E160 | 데이터 품질 이해 및 품질 정보 전달 | 데이터 누락·품질 이상을 별도 관측 상태로 관리. https://www.semi.org/en/products-services/standards/information_and_control |
| ISO 13374-1:2003(2025년 재확인) | 상태감시 진단 정보의 처리·통신·표시 소프트웨어 지침 | 원시 취득, 처리, 진단, 표시 사이 자료 계약 분리. https://www.iso.org/standard/21832.html |

E10/E116/E157의 공식 공개 범위와 카탈로그 개정판 표기를 확인했으며 전체 유료 본문은 미열람이다. AMS의 off/idle/full power/ramp-up과 E10 여섯 상태를 일대일로 대응시킨다는 주장은 not found. E10의 정지 시간 상태와 공정 내 물리적 드리프트의 활성 원인은 두 축으로 저장한다. 예를 들어 생산 중에도 소모품 열화와 센서 편향이 함께 존재할 수 있는지는 TAKT 물리/주입 계약에서 판정한다(P).

### 2.3 운영상 예측 계약

다음은 표준에 근거하여 본 보고서가 제안한 제품 규격이지 표준 본문에 규정된 확률 공식이나 현재 AMS 코드의 확인된 구현이 아니다.

| 변수 | 운영 정의 | 단위 |
|---|---|---|
| i | (run_id, decision_id, decision_time) 의사결정 스냅샷 | 결정 1건 |
| c | (asset/module ID, failure_mode ID) 또는 사람·환경·차량 등 개별 자원 원인 ID | 범주 |
| s | 당시 관측된 운영 상태, recipe step, 부하, 제품군 등의 문맥 | 범주/물리 단위 |
| Y_ic | 시각 t_i에 원인 c가 실제 활성: 1, 확인된 비활성: 0, 미확인: NA | 무차원 |
| X_i | t_i까지 이용 가능했던 센서/알람/정비/MES 기록 및 후행 창 특징 | 원래의 단위 유지 |
| p_ic | P(Y_ic=1 \mid X_i,s_i) | 무차원 [0,1] |
| Q_i(y) | 전체 원인 벡터 y의 사후확률 | 합 1 |
| A_i | 시점 t_i의 실행 가능한 조치 집합 | 조치 ID |
| R_i(a,h) | 조치 a로 기간 h 내 개선됐는지, 물리/경제 결과를 분리 | 0/1 또는 실제 비용·시간 |

센서 채취 시각, 데이터가 도착하여 사용할 수 있게 된 시각, 진단 결정 시각, 정비 조치 시각, 결과 확인 시각을 별도로 기록한다. 실제 운영자의 당시 정보만 X에 포함하고, 숨은 주입 변수, 미래 상태, 실제 소모품 잔여수명, 조치 후 정답을 넣지 않는다. 원인 활성과 고장 시작 위험, 정지 상태, 특정 조치로 개선될 확률을 별도 목표로 정의한다. SEMI E157 및 ISO 진단 절차에서 도출한 적용안: https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking ; https://standards.iteh.ai/catalog/standards/iso/d9c086bc-af50-41d5-98d1-76d0c775e2f2/iso-13379-1-2025

정비원 확인 원장과 주입 원장의 신뢰 수준을 다르게 관리한다. 시뮬레이션에서는 ground truth가 완전하게 정의된 경우 다음 지시함수로 정답을 만든다.

$$
Y_{ic}=\mathbf 1\{\exists e:c(e)=c,\quad t_e^{start}\le t_i<t_e^{end}\}.
$$

e는 원인 이벤트, 시작 포함·종료 제외의 규약은 제안 사항이다. 주입 명령 시각과 실제 효과 발현 시각을 분리하고 정답 종류(주입 설정, 활성 효과, 파생 고장)를 명시한다. 실제 공장에서는 원인이 확인되지 않은 상태를 NA로 남기며 조치를 했다는 기록만으로 원인 존재를 단정하지 않는다. 복수 고장 기록 및 주입 제어의 벤더 사례: https://www.mathworks.com/help/fault-analyzer/gs/fault-injection-fault-analyzer.html ; https://www.mathworks.com/help/fault-analyzer/ug/run-fault-tests.html

### 2.4 표준 양식: 원인 지식과 이력을 연결하되 분리한다

ISO 14224:2016은 석유·가스·석유화학 설비용 신뢰성 및 정비 데이터 표준으로, 설비 분류/속성, 고장 원인/결과, 정비 조치/자원/정지시간 등을 수집하는 데이터 계약의 근거다. 분석방법 전반 및 직접 비용 데이터는 범위 밖이다. 반도체 설비에 직접 적용되는 표준으로 과장하지 않고 데이터 모델에 참고한다. https://www.iso.org/standard/64076.html

| 원장 | 핵심 필드(P) | 확률과의 관계 |
|---|---|---|
| 자산/기능/FMECA | asset_id, module_id, function_id, fault_mode_id, cause_id, effect_id, symptom_id, potential_action_id, revision, source | 가능한 관계와 초기 사전 지식 |
| 운영 노출 | state, recipe, age/use, start/end, unit, exposure, censor_reason | 발생률 분모 |
| 관측 | observation_id, source_sensor_id, time_range, available_at, quality, transform_version, evidence_group_id | 증거의 조건과 중복 관리 |
| 고장/진단 | episode_id, fault cause set, onset/end, severity, confirmed/unknown, common_event_id, confirmation_method, record_version | 정답 및 불확실성 |
| 정비/조치 | action_id, feasibility, authorization_time, executed_time, outcome, counterfactual test id(시뮬레이션) | 진단 확률과 별도 성과 |
| 추론 | decision_id, input_cutoff, model/version, prior_version, cause_id, posterior, support, probability_status | 재현·보정 가능한 예측 |

근거: ISO 14224 위 URL; SEMI E157 위 URL; ISO 13379-1 위 URL. 원장 필드의 명칭은 TAKT 제안이며 표준의 필수 필드명을 그대로 옮긴 것이 아니다.

## 3. (b) 기저율, 공유 증거, 원인 종속성을 다루는 실무 방법

### 3.1 FMEA/FMECA, 결함 나무, 사건 나무와 진단 확률을 구분

| 산업 문서 | 용도 | 하지 말아야 할 것 |
|---|---|---|
| IEC 60812:2018 FMEA/FMECA (제3판) | 고장 모드, 영향, 원인 및 대책의 우선순위, 문서화/유지 | 위험 우선순위 점수를 현재 원인 posterior로 이름 바꾸기. https://webstore.iec.ch/en/publication/26359 |
| IEC 61025:2006 FTA (제2판) | 고장 논리 구조와 전제, 사건·모드의 식별 | AND/OR 기호만 보고 확률 독립을 가정. https://webstore.iec.ch/en/publication/4311 |
| IEC 62502:2010 ETA (제1판) | 개시 사건 이후 결과의 정성·정량 분석 | 개시 사건 이후 결과 경로의 확률을 현재 원인 진단과 혼동. https://webstore.iec.ch/en/publication/7131 |
| AIAG & VDA FMEA Handbook (2019, 제1판) | 자동차 OEM/공급망의 DFMEA, PFMEA, FMEA-MSR; 7단계, Action Priority | S/O/D 및 High/Medium/Low 우선순위를 보정된 원인 확률로 취급. https://www.aiag.org/training-and-resources/manuals/details/FMEAAV-1 ; https://blog.aiag.org/its-here...claim-your-copy-of-the-new-aiag-vda-fmea-handbook-today |

AIAG/VDA의 2019 발표에 따르면 Action Priority는 종전 RPN을 대체한다. 전통적 RPN=S×O×D는 심각도, 발생, 검출 등급의 결합이며 단위가 없는 우선순위 점수이지 확률이 아니다. 특히 O가 순서형 평가인 경우 O/10을 발생 확률로 쓰지 않는다. 공식 자료가 설명하는 목적은 대책 우선순위를 정하는 것이고, 위 확률 변환 금지는 그 목적에서 도출한 TAKT의 적용 원칙이다. 전체 AP 테이블이나 세부 기준은 구매 원문 미열람으로 not found. https://blog.aiag.org/its-here...claim-your-copy-of-the-new-aiag-vda-fmea-handbook-today ; https://webstore.iec.ch/en/publication/26359

또한 ISO 13379-1의 DET/DGN/PGN 등급과 VDA 등급의 방향 및 의미를 혼합하지 않는다. 원인이 여러 개 참일 수 있는 AMS에서는 화면의 물고기뼈 분류가 배타적 확률 가지를 의미하지 않는다.

### 3.2 기저율: 시간, 사용량, 경보 모집단

현장 기록이 허용하는 조건부 발생 빈도를 우선 추정한다. NIST/SEMATECH e-Handbook of Statistical Methods는 일정 고장률/지수 모델의 MLE를 다음처럼 제시한다. https://itl.nist.gov/div898/handbook/apr/section4/apr412.htm ; https://www.itl.nist.gov/div898/handbook/apr/section4/apr451.htm

$$
\widehat{\lambda}_{cs}=D_{cs}/E_{cs}.
$$

D_cs는 상태 s에서 원인 c의 새 발생 건수, E_cs는 해당 위험에 노출된 누적 설비시간(예: equipment-hour) 또는 적절한 사용량이다. 시간 기반 λ의 단위는 h^-1; 사이클 기반일 경우 cycle^-1. 원인에 해당하는 위험집합을 명시하고 정지·수리 중의 비노출 시간을 제외하거나 별도 모델로 둔다(P). 일정 위험률과 해당 모델의 조건이 만족될 때 시간 Δt의 신규 발생 확률은

$$
r_{cs}(\Delta t)=1-\exp(-\lambda_{cs}\Delta t).
$$

근거: NIST 지수분포 식 https://itl.nist.gov/div898/handbook/apr/section1/apr161.htm . 이 식은 현재 활성 확률과 다르다. 예를 들어 연속시간 2상태 마르코프 모델(비활성→활성 전이율 λ, 활성→비활성 μ, 일정률·정상상태를 가정한 설명용 모델)에서는 평형 유량 균형 λ(1−π)=μπ로부터 π=λ/(λ+μ)가 된다. 같은 발생률이라도 지속시간이 다르면 활성 확률이 다르다. 실제 공장 TAKT 원인별 λ, μ, 설비당 시간 노출, 단위별 분포: not found.

실제 활성 기저율은 해당 목표 모집단에서 직접 측정한다(P).

$$
\widehat{\pi}_{cs}=\frac{\sum_i w_i\,\mathbf1\{s_i=s\}Y_{ic}}
{\sum_i w_i\,\mathbf1\{s_i=s\}},
$$

단, 분자·분모 모두 c의 정답 확인 시점만 포함하고 w_i는 사전에 정한 동일 시점 가중 또는 실제 목표 노출 가중이다. 경보만 평가하면 P(Y=1|alarm,s), 전 운영 평가면 P(Y=1|s)로 해석한다. 실무 조치 이력에만 기록된 고장은 모집단 선별이 있으므로 정상·미확인 노출을 추가 확보해야 한다. 물리 주입기에서 일부러 조합을 고르게 생성한 빈도는 실제 팹 사전율이 아니다.

기존 보고서가 다룬 label shift 보정을 현장 적용하는 조건은 운전 문맥별 원인 조합에서 증거의 조건부 분포가 유지되는 경우다. 식은 원 보고서의 정의에 따라

$$
Q_t(y\mid x,s)=
\frac{Q_0(y\mid x,s)\,\pi_t(y\mid s)/\pi_0(y\mid s)}
{\sum_z Q_0(z\mid x,s)\,\pi_t(z\mid s)/\pi_0(z\mid s)} .
$$

모든 확률 무차원, π_0>0인 조합에서만 적용한다. 레시피 변경·센서 교체·정비 후 센서 응답도 변한 경우 단순 prior 재가중은 승인하지 않는다(P). 기존 일반 보고서에서 이미 인용한 이론은 Saerens, Latinne, Decaestecker (2002), Neural Computation, https://doi.org/10.1162/089976602753284446 이며, 이번 관점의 새로운 근거는 상태별 노출 및 공정 context의 SEMI 데이터 계약 https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking ; https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking 이다.

### 3.3 공통원인 실패의 산업 수치화: NRC/INL

미국 원자력 규제 분야의 공통원인 실패(common-cause failure, CCF) 자료는 실제 운영 기록을 그룹과 고장모드로 분류하고, 동시 영향 크기 및 불확실성을 추정하는 산업 실무의 사례다. NRC의 SPAR 모델 관련 정기 추정은 INL 포털에서 공개되며 CCF 계수는 2020년까지의 자료에 기반한 업데이트를 표시한다. https://nrcoe.inl.gov/ ; https://nrcoe.inl.gov/ccf_insights

Ma, Z. & Kvarfordt, K. J. (2022, 2020 update, Rev. 1 공개본), INL/EXT-21-62940, *CCF Parameter Estimations 2020 Update*, NRC Office of Nuclear Regulatory Research 위탁 보고서. 자료 기간 2006-01-01~2020-12-31. https://nrcoe.inl.gov/publicdocs/CCF/ccfparamest2020rev1.pdf

기본적인 alpha-factor의 의미를 요약하면, 정해진 공통원인 구성요소 그룹 크기 m에서 k개 요소의 공동 실패 사건에 해당하는 사건 빈도 성분을 전체 실패 사건 빈도 합으로 나눈다. 기초 설명식:

$$
\alpha_k=\frac{f_k}{\sum_{\ell=1}^{m}f_\ell},\qquad \sum_{k=1}^{m}\alpha_k=1.
$$

f_k는 해당 그룹 크기와 시험/사건 정의 하에서 k중 실패 사건에 할당된 빈도 성분이다. 단위가 서로 동일해야 한다. 실무 추정에서는 부분 영향, 사건 매핑, 시험 방식(staggered/nonstaggered) 등 처리에 따라 실제 파라미터 산식과 관측 유효 건수가 달라진다. 단순 원시 건수 비로 보고서 값을 재현할 수 있다고 주장하지 않는다. NRC 보고서 NUREG/CR-5497 및 2020 update: https://nrcoe.inl.gov/publicdocs/CCF/NUREGCR-5497.pdf ; https://nrcoe.inl.gov/publicdocs/CCF/ccfparamest2020rev1.pdf

예: 원심형 모터구동 펌프 ALL-MDP-FS(시동 실패, 모든 시스템), 2006~2020년. 보고서 2.1.1.1의 independent failure events=339.9, CCF events=4. 첫 값은 보고서에 표시된 유효 사건 수이며 실제 물리 이벤트가 소수로 발생했다는 뜻이 아니다. 아래는 보고서의 alpha-factor 분포(5th percentile, mean, 95th percentile)로, 운영시간별 고장률 또는 진단 confidence interval이 아니다.

| CCCG 크기 m | k | 5th% | 평균 | 95th% |
|---:|---:|---:|---:|---:|
| 2 | 2 | 0.00170 | 0.0108 | 0.0262 |
| 3 | 2 | 0.000670 | 0.00551 | 0.0142 |
| 3 | 3 | 0.000530 | 0.00505 | 0.0134 |
| 4 | 2 | 0.00120 | 0.00585 | 0.0134 |
| 4 | 3 | 0.000215 | 0.00301 | 0.00856 |
| 4 | 4 | 0.0000555 | 0.00207 | 0.00561 |

출처: 위 INL 보고서 §2.1.1.1, 인쇄 페이지 18. 같은 보고서의 §2.1.1.2(1시간 미만 운전 실패)에서는 독립 사건 32.5, CCF 0으로 기록한다. 서로 다른 모드를 동일 그룹 확률로 풀링하지 않을 이유다. 위 값은 원자력 펌프의 특정 범위에 한정된다. 반도체 챔버, 소모품, 사람, 차량에 이 α 값을 넣을 근거는 not found. PDF 텍스트 표는 확인했으나 웹 페이지 이미지 도구에서 해당 PDF 렌더링은 cache miss로 실패했다.

TAKT 적용(P): 독립적인 우연의 시간 중첩과 같은 공용 냉각·환경·운영 설정 등에 의한 공통원인 사건을 분리한다. 단순 동시 활성 여부를 CCF로 판정하지 않는다. 공통원인 이벤트 ID, 영향을 받은 자산 집합, k, 노출, 근거(물리 링크/검사)를 기록한다. 공통원인을 직접 관측한 경우와 미확인인 경우도 구분한다. 작은 교환가능 구성요소 그룹에만 α 형태를 검토하고 서로 다른 고장 종류의 일반 결합에는 별도의 모형을 사용한다.

### 3.4 공유 증거: 산업 사례가 제공하는 구체적인 구조

**Festo 조립라인과 FMECA→BN**

Wilhelm, Yannick; Reimann, Peter; Gauchel, Wolfgang; Mitschang, Bernhard (2026), *An ontology-driven bayesian network approach to fault diagnosis and correction in manufacturing*, The International Journal of Advanced Manufacturing Technology 143, 2521–2544. https://doi.org/10.1007/s00170-025-17136-9 ; 공개 원문 https://link.springer.com/article/10.1007/s00170-025-17136-9

Festo SE & Co. KG의 공압 솔레노이드 밸브 조립라인을 대상으로 유지보수 인력의 요구에 맞추어 고장 모드·효과·원인·시스템 요소·조치 관계를 BN에 통합했다. 논문은 FMECA 위험정보와 확정적 관계 및 전문가 지식을 이용한 초기 CPT 식별 절차를 제안한다. 공개 코드 및 FMECA 자료와 예시 BN: https://github.com/IPVS-AS/BDSN-FDC ; README https://github.com/IPVS-AS/BDSN-FDC/blob/main/README.md ; GitHub 플러그인으로 README 확인.

AMS에 특히 중요한 사례의 설계 요점(P):

1. 원인 하나를 여러 증상·장비 경로에 연결하되 원인 노드 ID는 하나로 유지한다.
2. 기능→모드→효과→원인→교정조치의 연결에 원자료 버전 및 전문가 근거를 부여한다.
3. FMECA에서 확실한 물리·논리 제약과 확률을 모르는 경험적 관계를 구분한다.
4. 실제 정비 이력 및 정답이 쌓이면 초기 CPT를 별도 보정하고 검증한다.

위 논문의 6.6절은 복수 고장 사이의 복잡한 관계가 FMECA에서 충분히 표현되지 않을 수 있고 경험 자료가 갱신되지 않으면 추정 확률이 실분포를 반영한다고 보장할 수 없음을 지적한다. 실험은 전문가 판단을 대상으로 한 사례 검증이지 실분포 확인이 아니다. 따라서 일반 보고서의 BN 설계 권고를 지지하되 **FMECA에서 생성한 수치를 확률 보정 완료로 간주하지 말라.** https://link.springer.com/article/10.1007/s00170-025-17136-9

### 3.5 증거 계보와 검사 순위: GeNIe/SMILE

BayesFusion의 공식 진단 API는 fault, observation, auxiliary 노드를 구분하고, 가능한 관측/검사에 비용을 부여할 수 있으며, 사후 주변 확률과 추가 관측의 정보성을 별도로 산출한다. https://support.bayesfusion.com/docs/GeNIe/diagnosis_diagnosticinformation.html ; https://support.bayesfusion.com/docs/SMILE/diagnosis.html

공유 증거군 X_g=(같은 원시 trace 또는 공통 물리 상태에 연결된 특징들)을 설정하고, 독립성 검증 없이는 우도를 곱하지 않는다(P). 조건부 결합을 표현하는 최소식은

$$
P(X_1,X_2\mid Y,s)=P(X_1\mid Y,s)P(X_2\mid X_1,Y,s).
$$

X_2가 X_1의 정확한 복제이면 두 번째 조건부 항은 모순 없는 관측에서 1이므로 추가 정보가 아니다. 일반적으로 상관 특징을 제거하면 정보가 보존된다는 보장은 없다. GeNIe의 노드 역할과 Festo의 관계 모형이 이런 분리에 실무 구현 근거를 준다. 정량 독립성 검정의 산업 공통 임계치는 not found.

검사 z의 정보가치를 비교할 수 있는 간단한 정의(P, 정보 단위 bit):

$$
H(Q)=-\sum_yQ(y)\log_2 Q(y),\qquad
I(Y;Z\mid X,s)=H(Y\mid X,s)-\sum_zP(z\mid X,s)H(Y\mid X,s,z).
$$

Z는 추가 검사 결과, y는 원인 조합, 0 log 0=0. 추가 검사의 벽시계 시간 τ_z(초)가 측정되어 있으면 I/τ_z(bit/s)를 탐색 우선순위의 후보로 시험할 수 있으나 최적화 보장은 없다. GeNIe 문서는 max probability change, cross-entropy, normalized cross-entropy, 복수 결함에 대한 거리 기반 및 엔트로피 기반 방법을 설명하고 결함들이 여러 노드에 걸칠 때 정확한 결합 엔트로피 계산이 어려우며 순서의 최적성 보장이 없음을 명시한다. https://support.bayesfusion.com/docs/GeNIe/diagnosticvoi.html

우리 경우 79초의 what-if가 정보를 새로 얻는 검사인지 실제 조치의 결과 추정인지 먼저 구분한다. 정보이득이 큰 검사를 곧바로 경제적 최적 조치로 등치하지 않는다.

### 3.6 결합확률의 실무 적용 순서

확률 공리에서

$$
p(A\cup B)=p_A+p_B-p_{AB},\quad
\max(0,p_A+p_B-1)\le p_{AB}\le \min(p_A,p_B).
$$

확률은 모두 [0,1]. 조건부 독립일 때만 p_AB=p_Ap_B이다. FTA와 CCF 지침의 적용 목적을 참고하되 현재 원인 진단의 사후확률로 구분한다. https://webstore.iec.ch/en/publication/4311 ; https://nrcoe.inl.gov/ccf_insights

권고하는 단계(P)는 (1) 기존 fishbone을 FMECA처럼 원인/효과/조치 지식 그래프로 정리, (2) 상태별 기저율과 개별 보정 기준선, (3) 공통원인·공유 증거 관계의 소규모 결합모형을 일부 원인군에만 추가, (4) 정답이 있는 별도 구간에서 원인별 및 결합 확률 점수 비교, (5) 실제 레버 효과는 별도 검증이다. 가능한 구조만으로 계수를 정밀하게 알 수 없으므로 근거 부족·검증 전·검증 완료를 구분한다.

## 4. (c) 현장 사례에서 사용한 실제 수치와 전이 한계

### 4.1 반도체 협력 사례: 모듈 단위 진단

Abu-Samah, A.; Shahzad, M. K.; Zamaï, E.; Hubac, S. (2015), *Effective Maintenance by Reducing Failure-Cause Misdiagnosis in Semiconductor Industry (SI)*, International Journal of Prognostics and Health Management 6(1), article 009. 출판 사이트 표시일은 2020-11-01이나 PDF 권호/DOI에는 2015년으로 명시되어 있어 2015년 논문으로 기재. 저자 소속에 STMicroelectronics, Crolles가 포함된다. https://doi.org/10.36001/ijphm.2015.v6i1.2241 ; https://papers.phmsociety.org/index.php/ijphm/article/view/2241 ; 공개 PDF https://papers.phmsociety.org/index.php/ijphm/article/download/2241/1228

논문 4.3 관련 Fig.20 설명(인쇄 페이지 14)은 모듈 BN의 진단 성능 약 99.7%, 장비 단위 BN 54%, 차이 45.7%를 보고한다. 논문의 정의는 reliability와 precision의 평균이며 그 차이는 약 45.7 percentage points이다. 전체 고장 이벤트 중 99.7%를 해결했다는 뜻이 아니다. 이 성능지표는 Brier 또는 보정 기울기가 아니다. 본 관점에서 필요로 하는 동일 시각 다중 원인 전체 정답, 원인별 score 분모와 독립 홀드아웃 보정 결과: not found. PDF 본문 텍스트는 확인했지만 페이지 이미지 캡처는 cache miss로 실패했다.

이 사례가 뒷받침하는 것은 센서 기반 FDC 외에 생산·공정·설비·정비 DB의 문맥과 모듈 단위 분석이 중요할 수 있다는 점이다. TAKT가 챔버·모듈 또는 하위 기능의 이상을 상위 설비 이상으로 뭉뚱그리는 경우, 확률 나무의 복잡도를 키우기 전에 원인·모듈 정답을 분리하고 실험할 이유가 된다. 논문 성능값을 TAKT 목표치로 복사하지 않는다.

Ben Said, A.; Shahzad, M. K.; Zamai, E.; Hubac, S.; Tollenaere, M. (2014), *A Bayesian network based approach to improve the effectiveness of maintenance actions in Semiconductor Industry*, PHM Society European Conference 2(1). 정비가 제대로 이행되었는지 평가하는 전문가 정의 기준과 정비 기록으로 BN 및 FMECA를 갱신하는 절차를 제안했다. https://doi.org/10.36001/phme.2014.v2i1.1490 ; https://www.papers.phmsociety.org/index.php/phme/article/view/1490 . 이 사례는 정비 후 회복 피드백을 받는 설계의 근거이나 동시 원인 확률의 독립 보정 점수는 not found(공개 초록 확인 범위).

### 4.2 Festo 사례의 수치 해석

Wilhelm et al. (2026) §6.2~6.6, Table 5: https://link.springer.com/article/10.1007/s00170-025-17136-9

| 발표 수치 | 측정 정의 | 전이 한계 |
|---|---|---|
| 고장 사례 20개, 시험 25개, 100% 성공 | 선정된 사례의 6개 추론 목적 질의, 전문가 기대값과 비교. 이진 노드는 0.5 임계값 사용, 일부 그룹은 최고 확률 선택 | 20개 랜덤 독립 공장 고장이나 실제 보정 통계 아님. 조합 동시 발생의 전체 정답과 Brier/slope not found |
| BN 구조 생성 49.7348 ms, 휴리스틱 파라미터 설정 75.8547 ms | 각각 100회 반복 시간 측정; 두 단계 합 130 ms 미만 | 특정 모델·실행 조건. AMS 79초 물리 what-if와 비교할 수 없음 |
| 평균 추론 0.0187 ms/사례 | 같은 논문 20개 사례에서 측정 | 복수 원인의 전체 결합 후방분포 계산을 항상 이 시간에 한다는 보장 없음 |
| 개별 고장 인스턴스의 multi-state 노드 약 3~8 상태, FC/FE/CM 노드 각각 대략 1~10개 | 저자의 모델 구조 특성 | TAKT 노드 수 또는 최적 분할 값으로 사용 불가 |

저자의 §6.6 제한: 초기화 방법에 적합하나 실제 필드 분포 및 현장 성능은 추가 검증이 필요하다. 100% 사례 성공과 이 제한은 동시에 성립한다. 논문 저자도 그렇게 구분한다.

### 4.3 벤더 문서에서 확인한 실무 배치 형태

| 벤더 | 확인한 기능 및 수치 | 증거의 의미/제한 |
|---|---|---|
| PDF Solutions Exensio Process Control | 공식 제품 페이지의 자기보고: 전 세계 40,000개 이상 제조 도구, 6/8/12인치 팹, 앞뒤 공정 데이터를 DEX로 통합 | 도입 규모는 벤더 주장. 산업 전체 점유율 및 다중 원인 Brier/slope의 독립 검증 not found. https://www.pdf.com/products/exensio-analytics-platform/modules/process-control/ |
| SAP 파트너 페이지 Exensio | SECS/GEM/EDA/OPC 기반 실시간 FDC 자료, SPC 감시, OCAP alarm/lot hold/wafer hold 등 MES 연계 | 감시와 허용 조치의 연결 예. 확률 보정 검증치 not found. https://www.sap.com/korea/products/scm/partners/pdf-solutions-inc-exensio-process-control.html |
| BayesFusion GeNIe/SMILE | 결함 노드 posterior, 검사 정보가치, 복수 결함 추론, 비용 정보 지원 | 실제 확률 보정 정확도·TAKT 실행시간 not found. https://support.bayesfusion.com/docs/SMILE/diagnosis.html ; https://support.bayesfusion.com/docs/GeNIe/diagnosticvoi.html |
| MathWorks Simulink Fault Analyzer + Simulink Test (문서 R2026b, fault set 기능 since R2024a) | 고장 설정을 모델 외부로 관리, timed/conditional trigger, 복수 고장 조합 시험과 로그; 같은 model element에는 한 fault만 선택 가능 | 충실한 주입 기록 관리의 참고. 툴 자체가 모든 동시 조합을 지원한다는 뜻이 아님. 산업별 확률 보정값은 not found. https://www.mathworks.com/help/fault-analyzer/gs/fault-injection-fault-analyzer.html ; https://www.mathworks.com/help/fault-analyzer/ug/run-fault-tests.html |

가장 큰 실무와 학술의 차이: 산업 제품 문서는 감시, fault list, 시험/검사, MES 조치, 기록 연결을 주로 정의하고, 연구 논문은 정해진 데이터셋의 정확도 및 모델을 보고하는 경우가 있다. 위 사례에 한하여, 실제 현장의 확률 보정 계약은 이 둘을 연결해야 한다. 모든 산업에서 Brier를 사용하지 않는다는 일반화는 하지 않는다. 이번 검색에서 반도체 현장 다중 원인별 Brier/slope의 공개 업계 관행 및 통일 수치는 not found.

## 5. (d) 다중 레이블 정답이 있는 공개 검증 자료

### 5.1 이번 관점의 핵심 자료 — 실제 유압 시험대

Helwig, N.; Pignanelli, E.; Schütze, A. (2015), *Condition Monitoring of a Complex Hydraulic System Using Multivariate Statistics*, IEEE I2MTC 2015, Pisa, DOI https://doi.org/10.1109/I2MTC.2015.7151267 ; 동 저자 데이터셋 *Condition monitoring of hydraulic systems*, UCI(2018-04-25 기증, 인용 연도 2015), https://doi.org/10.24432/C5CW21 ; 공식 카탈로그 https://archive.ics.uci.edu/dataset/447/condition%20monitoring%20of%20hydraulic%20systems

공식 설명: 두 유압 회로가 오일 탱크를 공유하며 일정 부하 사이클을 반복한다. 2,205개 사이클×60초, 총 43,680개의 원시 스칼라/사이클(채널별 샘플 수 합). 7개 100 Hz 채널(6,000개씩), 2개 10 Hz 채널(600개씩), 8개 1 Hz 채널(60개씩). 고장/열화 설정 네 축을 중첩하고 각 사이클의 조건값을 profile.txt에 기록한다. 다운로드 73.1 MB(공식 표기), CC BY 4.0. 인용 및 출처 명기 조건으로 공유·수정 가능. 원 데이터와 설명: 위 UCI 카탈로그 및 https://github.com/james94/Hydraulic-System-Predictive-Maintenance/blob/master/rawData/description.txt (공개 미러, 이번 실행에서 GitHub 플러그인으로 파일 확인).

| profile.txt 열 | 원래 정답의 값 | 단위 | 이번 이진 레이블 |
|---|---|---|---|
| Cooler | 100/20/3 | % (효율 조건) | Y_C=1 iff <100 |
| Valve | 100/90/80/73 | % (전환 상태 설정) | Y_V=1 iff <100 |
| Pump leakage | 0/1/2 | 범주, 없음/약함/심함 | Y_P=1 iff >0 |
| Accumulator | 130/115/100/90 | bar | Y_A=1 iff <130 |
| Stable flag | 0 안정, 1 정상상태 미도달 가능 | 범주 | 목표 원인에서 제외, 별도 상태 지표 |

고장 네 축의 실제 동시 설정을 확인할 수 있으므로 다중 정답이 있는 물리 시험대 자료로 채택한다. 다만 이 데이터가 제공하는 정답은 사이클별 설정 상태이고 실제 팹에서 발견된 근본 원인의 시간별 정답과 같지 않다. 별도의 고장 onset/end 시각 및 작업자 정비의 원장, 독립 반복 장치/시험 회차 ID는 이번에 확인한 자료에서 not found. 순서가 연속된 반복 사이클의 독립성은 입증되지 않는다. 설정 열을 특징으로 사용할 경우 정답 누수이며, 안정 플래그가 실시간에 알려졌는지도 확인 전에는 입력 금지(P).

이번 조사에서는 원 배포기관 ZIP에 네트워크 DNS 오류로 직접 접근하지 못했고, GitHub 플러그인으로 공개 미러의 profile.txt, TS1.txt, VS1.txt 전체를 읽어 분석했다. 원본 ZIP과 미러 바이트의 대조 검증은 하지 못했다. 공식 문서의 행 수 및 단위와 실제 미러 행렬 크기는 일치했다. 재현 시 공식 ZIP을 우선 사용하고 아래 Git blob SHA도 검증할 것을 권한다.

| 실제 분석 파일 | 확인 크기 | Git blob SHA 및 출처 |
|---|---:|---|
| profile.txt | 2205×5 | 2e6d48cf40bf129168f9e5fca316279be8d00c47 ; https://github.com/james94/Hydraulic-System-Predictive-Maintenance/blob/master/rawData/profile.txt |
| TS1.txt | 2205×60, 온도 °C, 1 Hz | f535430295d7b2e9614da967ff9a0adfcd47dd7b ; https://github.com/james94/Hydraulic-System-Predictive-Maintenance/blob/master/rawData/TS1.txt |
| VS1.txt | 2205×60, 진동 mm/s, 1 Hz | 5ed2c7ae635b16c247fff8af09b558aa02dfacee ; https://github.com/james94/Hydraulic-System-Predictive-Maintenance/blob/master/rawData/VS1.txt |

### 5.2 그 밖의 후보와 적합성

| 자료 | 공개 내용 / 접근·이용 | 판정 |
|---|---|---|
| Festo BDSN-FDC, Wilhelm et al. (2026) | FMECA CSV, XDSL BN, 예시 사례 및 생성 코드 공개: https://github.com/IPVS-AS/BDSN-FDC ; 논문 https://doi.org/10.1007/s00170-025-17136-9 . 저장소 README에서 경로 확인; 코드/데이터 라이선스 및 별도의 전체 시간별 주입 기록 not found(이번 열람 범위) | 현장 지식/원인 관계의 표현 및 사례 테스트 참고. 실제 fault injection multi-label calibration 자료로 부르지 않음 |
| UCI AI4I 2020, Matzka, 2020 International Conference on AI for Industries | 10,000행 합성 예측정비 데이터, 다섯 고장 모드 컬럼, CC BY 4.0. https://archive.ics.uci.edu/dataset/601/ai4i ; https://doi.org/10.24432/C5HS5C | 다중 레이블 파이프라인 점검 후보. 실측 또는 시간별 물리 주입 원장 아님; 동시 양성 조합 수 및 전체 라벨 일관성은 직접 검사하지 않아 not found |
| LBNL/DOE FDD | 공공 연구소의 HVAC 정상/고장 시계열, 시뮬레이션·실험실·현장 측정, 7개 대표 시스템 및 257 사례. https://faultdetection.lbl.gov/data/ ; https://data.openei.org/submissions/5763 (CC 표기, 구체 세부 라이선스 이번 확인 범위 not found); 논문 https://www.nature.com/articles/s41597-023-02197-w | HVAC/공조 보조 자료. 여러 fault case가 있다는 사실은 동시 발생 원인 레이블이 있다는 뜻이 아님. 공개 아카이브의 실제 동시 주입 정답 수는 not found. 본 다중 원인 점수 실험에 사용하지 않음 |
| NASA DXC Industrial track sample data | 기존 F104가 상세히 다룬 공개 전력 시험대 복수 고장 시나리오. https://data.nasa.gov/dataset/dxc11-industrial-track-sample-data ; 해당 카탈로그 라이선스 명시 여부는 원 보고서 참조 | 동적 주입 시나리오 외부 검증 후보. 이번 관점에서 반복 조사/재실행하지 않음 |
| HSU TwinFlow / COMFAULDA / NOVIC+ | 기존 보고서의 생산 트윈 및 회전체 후보 https://doi.org/10.4230/OASIcs.DX.2026.7 ; https://zenodo.org/records/8208454 ; https://zenodo.org/records/15743009 | 원 보고서의 접근/레이블 제한을 유지. 이번 새 실험은 유압 물리 시험대에 집중 |
| TAKT와 일치하는 산업 팹 전 공정 주입 원장 | 모듈, 소모품, 작업자, 환경, 사고, 차량을 같은 시각 다중 레이블로 확인한 공개 자료 | not found |

공식 데이터 배포 및 권리 확인을 우선하며, 접근 가능성과 재배포 가능성은 구별한다. 실제 이번에 실행한 자료는 5.1의 3개 미러 파일뿐이다.

## 6. (e) 실행한 재현 비교 — 유압 시험대 동시 고장의 확률 평가

### 6.1 실험 질문 및 분할

기존 F104는 합성 자료에서 label shift를 검증했다. 여기서는 실제 시험대 자료에서 공유 증거를 결합하고 원인 조합 확률을 직접 추정하는 작은 모델이 새로운 고장 심각도 조합에 전이되는지 확인한다. 검증하려는 것은 완전한 Festo BN 또는 TAKT의 현 AMS가 아니라, 데이터로 추정한 공동 확률표의 적용 가능성이다.

선택한 실험 설계(P; 업계 표준 아님):

- 관측 단위: 60초 load cycle가 끝난 시점. TS1(온도) 및 VS1(진동)의 각 60개 값 평균 두 개만 특징으로 사용. 전 사이클의 결과를 사용하므로 중간 시각 조기 경보 성능이 아니다. 나머지 센서를 사용하지 않은 작은 대조 실험이다.
- 정답: 5.1에서 정의한 네 이진 레이블. 심각도 수준 자체는 모델 입력에서 제외. 안정 플래그도 입력에서 제외, 0과 1 사이클을 모두 포함한다.
- 원래 네 심각도 설정값의 조합을 키로 하여 파일에서 처음 등장하는 순서대로 0부터 그룹 번호 g를 할당. g mod 5가 0/1/2인 그룹=train, 3=cal, 4=test. 같은 심각도 조합은 분할을 넘지 않는다. 난수 불필요. 144개 고유 조합을 모두 확인했다. 서로 다른 설정이 시간적으로 인접할 수 있어 장치/시험 일자 전체 홀드아웃이 아니라 **설정 조합 홀드아웃**이다.
- 훈련 두 특징의 정렬 값에서 floor(n/3), floor(2n/3) 위치(0-based)의 값을 절단점으로 사용한다. 기준 이상이면 다음 빈으로 이동. 두 특징은 각각 3개 빈, 총 9개 증거 조합으로 구분.
- calibration 구간에서 보정계수와 결합표 shrinkage를 선택하고 test에는 변경 없이 적용. 분할 자체가 심각도 조합을 기준으로 하므로 빈도와 조건부 반응이 달라질 수 있는 강한 전이 시험이다. 결과를 무작위 IID 실험으로 일반화하지 않는다.

실제 분할(본 분석 계산; source files/SHAs 5.1):

| 집합 | 설정 조합 | n(사이클) | 냉각 양성 | 밸브 양성 | 펌프 양성 | 축압기 양성 | 냉각&밸브 | 2개 이상 | stable=0 | 이진 결합 상태 수 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| train | 87 | 1371 | 834 | 650 | 595 | 925 | 440 | 847 | 879 | 16 |
| cal | 29 | 516 | 414 | 230 | 194 | 445 | 150 | 495 | 290 | 12 |
| test | 28 | 318 | 216 | 200 | 195 | 236 | 130 | 276 | 280 | 13 |

다중 양성 비율 train 847/1371, cal 495/516, test 276/318. 이는 실제 산업 발생률이 아니라 실험 설정 및 그룹 분할로 생성된 분포다. 훈련 절단점 TS1=36.3120666667 및 52.7969166667 °C, VS1=0.5619 및 0.6391333333 mm/s. 훈련 9개 증거 빈의 사이클 수는 [393,64,0,64,361,32,0,32,425]이다. 일부 비어 있어 증거표의 extrapolation이 필요하다.

### 6.2 기준선 및 공동 모형

네 이진 상태를 y=(y_C,y_V,y_P,y_A), 정수 상태 k=Σ_j 2^j y_j (j=0..3)로 인코딩. k=0..15가 모든 조합을 포함한다. h=3b_T+b_VS는 증거 빈 (0..8). N은 훈련 사이클, n_k는 상태 k의 훈련 수, n_hk는 해당 증거 빈에서 상태 k의 관측 수, n_h=Σ_k n_hk. 수와 확률 단위는 각각 사이클/무차원.

전역 결합 prior는

$$
\widehat \pi_k=\frac{n_k+1}{N+16}.
$$

- B0: 위 prior의 원인별 주변확률을 구한 뒤 독립 곱으로 만든 결합분포. 센서 없는 기저율 기준선.
- B1: 원인마다 독립 이진 나이브 베이즈. 원인 c, 클래스 v에 대해 훈련 클래스 수 N_cv와 각 특징 빈 수 n_cvjb로
$$
P_c(v)=\frac{N_{cv}+1}{N+2},\quad
P_c(b_j\mid v)=\frac{n_{cvjb}+1}{N_{cv}+3},\quad
p_c=\frac{P_c(1)\prod_{j=1}^2 P_c(b_j\mid 1)}
{\sum_{v=0}^1P_c(v)\prod_{j=1}^2P_c(b_j\mid v)}.
$$
B1의 결합분포는 주변확률 독립 곱. 원인별 독립 분류 및 증거 조건부 독립의 두 가정을 가진 단순 기준선이다.
- B1c: B1의 각 p에 cal 구간에서 unconstrained logistic recalibration을 적용. p'=σ(a+b logit(p)), cal에서 유한 적합이 실패하면 항등 보정. 이것은 부호가 음인 경우 순위를 역전하는 대조모형이며 그런 보정이 현장 승인된다는 뜻은 아니다. 실제 제품에서 순위 보존이 필요하면 b≥0 제한 모델을 별도 비교한다.
- M: 공동 증거 빈 및 전체 원인 결합표에 대한 shrinkage.
$$
Q_M(k\mid h)=\frac{n_{hk}+\gamma\widehat\pi_k}{n_h+\gamma}.
$$
γ는 무차원 pseudo-count의 총량, [4,16,64] 후보 중 cal의 16범주 Brier 최소값으로 선택. 보정 세트에서 각각 0.958040, 0.957687, 0.957201이었으므로 γ=64로 고정. 빈이 비면 prior로 돌아간다. 이것은 조건부 확률의 직접 추정이며 일반적인 물리적 인과 BN이라고 주장하지 않는다.
- B2: M에서 정확히 같은 원인별 주변확률을 구하고 독립 곱만 적용. B2와 M의 원인별 Brier 및 기울기는 정의상 같다. 따라서 동일 주변확률을 가진 모델 사이에 공동 예측의 차이만 검정할 수 있는 대조군이다.

모든 모델에서 p_ic=Σ_{k:y_c=1} Q_i(k). 독립 결합 Q_ind(k)=∏_c p_c^{y_c}(1-p_c)^{1-y_c}. 공동 사건 q_CV=Σ_{k:y_C y_V=1}Q_i(k), q_2+=Σ_{k:Σ_c y_c≥2}Q_i(k).

### 6.3 점수 및 분모

Brier, G. W. (1950), Monthly Weather Review 78:1–3, https://journals.ametsoc.org/view/journals/mwre/78/1/1520-0493_1950_078_0001_vofeit_2_0_co_2.xml ; Gneiting, T. & Raftery, A. E. (2007), JASA 102:359–378, https://doi.org/10.1198/016214506000001437 ; 보정 기울기 Van Calster et al. (2019), BMC Medicine 17:230, https://pmc.ncbi.nlm.nih.gov/articles/PMC6912996/ ; reliability diagram 구현 https://scikit-learn.org/stable/modules/calibration.html . 이 표준 수학 정의는 기존 일반 보고서와 동일하게 적용하여 비교 가능하게 했다.

$$
BS_c=\frac{1}{N_c}\sum_i(p_{ic}-Y_{ic})^2,\quad
BS_{\rm macro}=\frac14\sum_{c=1}^{4} BS_c,\quad
BS_{CV}=\frac1N\sum_i(q_{CV,i}-Y_{iC}Y_{iV})^2,
$$
$$
BS_{2+}=\frac1N\sum_i(q_{2+,i}-\mathbf1\{\sum_cY_{ic}\ge2\})^2,\qquad
BS_{\rm joint}=\frac1N\sum_i\sum_{k=0}^{15}(Q_i(k)-\mathbf1\{K_i=k\})^2.
$$

이진 Brier의 범위 [0,1], 결합 Brier [0,2], 작을수록 좋다. 여기서는 N=N_c=318, 전 레이블 확인. BS_macro의 4는 원인 개수이지 사이클 수가 아니다. 범주 합을 2로 나누지 않았다.

보정 기울기 및 절편: held-out에서 logit P(Y=1|p)=a+b logit(p), σ(z)=1/(1+exp(-z)), 이상적인 a=0,b=1. p의 로짓 계산에만 ε=10^-6을 적용, Brier에는 원래 p 사용. 상수 p, 단일 클래스, 완전 분리 또는 수치적 유한 적합 실패에서 slope=NA. 각 원인에 대해 고정된 세 구간 [0,1/3), [1/3,2/3), [2/3,1]에서 빈 평균 p와 실제 양성 수 k/n을 비교한다. 이번 318개 사이클은 독립 물리 시험 318회라는 근거가 없기 때문에 IID CI를 제시하지 않는다.

### 6.4 실제 홀드아웃 결과

이번 웹 GPT가 위 공개 미러의 원시 레이블 및 센서 행렬 전체를 읽고 아래 산식을 실제 실행한 결과다(원 논문 보고값이 아님; 입력 URL과 SHA는 5.1). 소수점 4자리 반올림.

| 모델 | BS 냉각 | BS 밸브 | BS 펌프 | BS 축압기 | macro BS | BS 냉각&밸브 | BS 2개 이상 | BS joint |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| B0 기저율 | .2231 | .2573 | .2690 | .1962 | .2364 | .2563 | .1262 | .9252 |
| B1 독립 NB | .0016 | .2940 | .3122 | .2553 | .2158 | .1845 | .1636 | .9288 |
| B1c 독립 NB+로짓 | .0016 | .2480 | .2673 | .2068 | .1809 | .1892 | .0991 | .9063 |
| B2 M 주변확률 독립곱 | .0108 | .2683 | .2877 | .2058 | .1931 | .1804 | .1449 | .8794 |
| M 공동표 | .0108 | .2683 | .2877 | .2058 | .1931 | .1815 | .1831 | .8866 |

| 모델 | 냉각 slope | 밸브 slope | 펌프 slope | 축압기 slope |
|---|---:|---:|---:|---:|
| B0 | NA | NA | NA | NA |
| B1 | NA | −0.9895 | −0.5993 | −0.0268 |
| B1c | NA | 0.3817 | 0.3450 | 0.1095 |
| B2 / M | NA | −1.3658 | −0.9612 | 0.1792 |

자유 절편(동일 순서): B1=(NA,0.5051,0.3499,1.0801), B1c=(NA,0.3778,0.4897,0.8532), M/B2=(NA,0.6173,0.3255,0.9318). 냉각은 양성·음성의 예측이 분리되어 유한 로짓 적합 실패; 낮은 Brier와 slope 미산출이 동시에 가능하다. B0는 상수 확률이라 slope가 정의되지 않는다. B1c의 calibration 구간 로짓 계수는 (냉각 NA로 항등), 밸브 (a=0.3334,b=−2.5924), 펌프 (−0.4052,−1.7370), 축압기 (2.0715,−0.2447)이다. 이 보정의 음수 기울기 자체가 순위가 전이되지 않았다는 경고다. B1c가 macro Brier에서 가장 작더라도 채택 가능하다고 결론내리지 않는다.

#### 원인별 reliability (B1c와 M)

각 셀은 n / 평균 예측 / 실제 양성 수이다. 실제 비율은 세 번째 값을 첫 번째 값으로 나눈다. 빈 0은 NA.

| 원인 | 모델 | 낮음 [0,1/3) | 중간 [1/3,2/3) | 높음 [2/3,1] |
|---|---|---|---|---|
| 냉각 | B1c | 102 / .0007 / 0 | 0 / NA / 0 | 216 / .9648 / 216 |
| 냉각 | M | 102 / .1065 / 0 | 0 / NA / 0 | 216 / .9168 / 216 |
| 밸브 | B1c | 113 / .2425 / 59 | 16 / .4605 / 3 | 189 / .8106 / 138 |
| 밸브 | M | 2 / .2767 / 2 | 316 / .5134 / 198 | 0 / NA / 0 |
| 펌프 | B1c | 123 / .2194 / 64 | 102 / .5312 / 61 | 93 / .8068 / 70 |
| 펌프 | M | 8 / .3068 / 3 | 310 / .4660 / 192 | 0 / NA / 0 |
| 축압기 | B1c | 0 / NA / 0 | 0 / NA / 0 | 318 / .8625 / 236 |
| 축압기 | M | 0 / NA / 0 | 210 / .6025 / 148 | 108 / .7790 / 88 |

예: M 밸브 중간 빈은 316개에서 평균 예측 .5134, 실제 198/316≈.6266. B1c의 축압기 전체 예측 평균 .8625는 실제 236/318≈.7421보다 높다. 원인별 분포는 하나의 평균 Brier 값으로 숨겨서는 안 된다.

### 6.5 판정 및 반증의 의미

- 주변 확률: M의 macro BS는 B1보다 낮으나 B1c보다 높다. 밸브와 펌프의 slope가 음수라는 결과도 동반한다. 복수 원인을 모델링하면 원인별 보정이 자동 개선된다는 주장은 이 비교에서 성립하지 않는다.
- 공동 확률: B2/M은 동일한 원인별 주변값이므로, 공동예측 차이는 독립 곱과 학습한 결합의 차이다. M은 세 공동 점수 모두 B2보다 나쁘다. 따라서 이 심각도 조합 홀드아웃에서는 이 결합 추정 방법을 추가할 근거가 부족하다.
- 전이: cal의 다중 양성률은 매우 높고 test와도 다르다. prior와 조건부 반응 변화를 분리한 실험은 아니므로 실패의 원인을 기저율 변화 하나로 단정하지 않는다. 측정한 두 특징에 다른 고장 원인의 정보를 충분히 포함하지 않았을 수 있다. 실험은 전체 센서 또는 물리 지식을 갖는 BN의 실패를 입증한 것이 아니다.
- 표본과 독립성: 28개 설정 그룹, 318개의 연속 사이클. 그룹별 불확실성/독립 시험 장치 수를 확보하지 못했으므로 통계적 유의성은 not found. 점수는 이 고정 분할의 기술 통계이며 추가 독립 시험이 필요하다.
- 결과 판정: **M은 본 실험에서는 미채택.** TAKT에는 실제 활성 AMS 기준선을 포함한 별도 시험을 제안한다. 이는 설비 정비·경제 결과를 평가한 연구가 아니다.

### 6.6 전체 재현 코드

Node.js(외부 패키지 불필요). 이번에 실행한 JavaScript와 동일한 계산을 파일 입출력으로 바꾼 버전. 미러 또는 공식 ZIP의 세 파일을 현재 디렉터리에 두고 node f104.js 를 실행한다. 미러 SHA와 공식 배포본의 일치 여부 검증은 사용자 측 별도 단계다. 실제 실행은 GitHub 플러그인이 읽은 세 UTF-8 문자열에 아래와 같은 계산을 적용했다. 파일 I/O만 달라졌으며 런타임 부동소수점 반올림에 따른 미세 차이는 가능하다.

~~~js
const fs = require("node:fs");
const paths = ["profile.txt","TS1.txt","VS1.txt"];
const [P,T,V] = paths.map(p => fs.readFileSync(p,"utf8").trim()
  .split(/\r?\n/).map(l => l.trim().split(/\s+/).map(Number)));
if(P.length!==2205 || T.length!==P.length || V.length!==P.length ||
   P.some(r=>r.length!==5) || T.some(r=>r.length!==60) ||
   V.some(r=>r.length!==60)) throw Error("shape");
const mean = a => a.reduce((s,x)=>s+x,0)/a.length;
const G = new Map();
const S = Array.from({length:16},(_,k)=>
  Array.from({length:4},(_,c)=>(k>>c)&1));
const rows=P.map((r,i)=>{
  const key=r.slice(0,4).join(",");
  if(!G.has(key))G.set(key,G.size);
  const y=[+(r[0]<100),+(r[1]<100),+(r[2]>0),+(r[3]<130)];
  return {g:G.get(key),y,k:y.reduce((s,x,j)=>s+(x<<j),0),
          x:[mean(T[i]),mean(V[i])],stable:r[4]};
});
const [tr,ca,te]=[rows.filter(r=>r.g%5<3),
                  rows.filter(r=>r.g%5===3),
                  rows.filter(r=>r.g%5===4)];
function summarize(a){
  return {n:a.length,groups:new Set(a.map(r=>r.g)).size,
    positive:S[0].map((_,c)=>a.filter(r=>r.y[c]).length),
    pair:a.filter(r=>r.y[0]&&r.y[1]).length,
    multi:a.filter(r=>r.y.reduce((s,v)=>s+v,0)>=2).length,
    stable:a.filter(r=>r.stable===0).length,
    states:new Set(a.map(r=>r.k)).size};
}
console.log("split", [tr,ca,te].map(summarize));
const cuts=[0,1].map(j=>{
  const a=tr.map(r=>r.x[j]).sort((a,b)=>a-b);
  return [a[Math.floor(a.length/3)],a[Math.floor(2*a.length/3)]];
});
for(const r of rows){
  r.b=r.x.map((x,j)=>+(x>=cuts[j][0])+(x>=cuts[j][1]));
  r.h=3*r.b[0]+r.b[1];
}
const ar=(n,v=0)=>Array(n).fill(v);
const nt=ar(16), nh=Array.from({length:9},()=>ar(16));
for(const r of tr){nt[r.k]++;nh[r.h][r.k]++;}
const prior=nt.map(x=>(x+1)/(tr.length+16));
const marg=q=>S[0].map((_,c)=>q.reduce((s,p,k)=>s+p*S[k][c],0));
const ind=p=>S.map(y=>y.reduce((s,v,c)=>s*(v?p[c]:1-p[c]),1));
const jt=(r,a)=>{
  const n=nh[r.h].reduce((s,x)=>s+x,0);
  return nh[r.h].map((v,k)=>(v+a*prior[k])/(n+a));
};
const js=(q,k)=>q.reduce((s,p,j)=>s+(p-+(j===k))**2,0);
const as=[4,16,64].map(a=>({a,bs:mean(ca.map(r=>js(jt(r,a),r.k)))}));
const alpha=as.reduce((a,b)=>a.bs<=b.bs?a:b).a;
const counts=Array.from({length:4},()=>Array.from({length:2},
  ()=>({n:0,b:[ar(3),ar(3)]})));
for(const r of tr)for(let c=0;c<4;c++){
  const o=counts[c][r.y[c]];o.n++;
  for(let j=0;j<2;j++)o.b[j][r.b[j]]++;
}
const nb=r=>counts.map(o=>{
  const z=o.map(v=>(v.n+1)/(tr.length+2)*
    v.b.reduce((s,a,j)=>s*(a[r.b[j]]+1)/(v.n+3),1));
  return z[1]/(z[0]+z[1]);
});
const logit=p=>{p=Math.max(1e-6,Math.min(1-1e-6,p));
  return Math.log(p/(1-p));};
const sig=x=>1/(1+Math.exp(-x));
function fit(p,y){
  if(new Set(y).size<2||Math.max(...p)-Math.min(...p)<1e-12)return null;
  let a=0,b=1;const z=p.map(logit);
  for(let it=0;it<100;it++){
    let g0=0,g1=0,h0=0,h1=0,h2=0;
    for(let i=0;i<z.length;i++){
      const t=sig(a+b*z[i]),w=t*(1-t),d=y[i]-t;
      g0+=d;g1+=d*z[i];h0+=w;h1+=w*z[i];h2+=w*z[i]*z[i];
    }
    const det=h0*h2-h1*h1;
    if(det<1e-10)return null;
    const da=(h2*g0-h1*g1)/det,db=(h0*g1-h1*g0)/det;
    a+=da;b+=db;
    if(!Number.isFinite(a+b)||Math.abs(a)+Math.abs(b)>100)return null;
    if(Math.max(Math.abs(da),Math.abs(db))<1e-9)return [a,b];
  }
  return null;
}
const f=S[0].map((_,c)=>fit(ca.map(r=>nb(r)[c]),ca.map(r=>r.y[c])));
const models={
 B0:r=>ind(marg(prior)),
 B1:r=>ind(nb(r)),
 B1c:r=>ind(nb(r).map((p,c)=>f[c]?sig(f[c][0]+f[c][1]*logit(p)):p)),
 B2:r=>ind(marg(jt(r,alpha))),
 M:r=>jt(r,alpha)
};
const out={cuts,as,alpha,f,trainBins:nh.map(x=>x.reduce((s,v)=>s+v,0)),
           results:{},reliability:{}};
for(const [name,fn] of Object.entries(models)){
  const q=te.map(fn), p=q.map(marg);
  const joint=q.map(v=>v.reduce((s,x,k)=>s+x*S[k][0]*S[k][1],0));
  const multi=q.map(v=>v.reduce((s,x,k)=>s+x*+(S[k].reduce((a,b)=>a+b,0)>=2),0));
  const bs=S[0].map((_,c)=>mean(p.map((x,i)=>(x[c]-te[i].y[c])**2)));
  out.results[name]={
    bs,macro:mean(bs),
    pair:mean(joint.map((p,i)=>(p-te[i].y[0]*te[i].y[1])**2)),
    multi:mean(multi.map((p,i)=>(p-+(te[i].y.reduce((a,b)=>a+b,0)>=2))**2)),
    joint:mean(q.map((v,i)=>js(v,te[i].k))),
    fit:S[0].map((_,c)=>fit(p.map(x=>x[c]),te.map(r=>r.y[c]))),
    meanP:S[0].map((_,c)=>mean(p.map(x=>x[c])))
  };
  if(["B1c","M"].includes(name)){
    out.reliability[name]=S[0].map((_,c)=>[0,1,2].map(b=>{
      const ix=p.map((x,i)=>Math.min(2,Math.floor(x[c]*3))===b?i:-1)
                .filter(i=>i>=0);
      return ix.length?[ix.length,mean(ix.map(i=>p[i][c])),
           ix.reduce((s,i)=>s+te[i].y[c],0)]:[0,null,0];
    }));
  }
}
console.log(JSON.stringify(out,null,2));
~~~

## 7. TAKT에 적용할 현장형 보정 절차와 채택 계약(P; 미실행)

### 7.1 먼저 계측을 강화한다

현재 센서→분석→랭킹→물고기뼈→확률 나무→레버 연결을 전면 교체하지 않는다. 첫 단계는 기존 활성 모델과 동일 동작으로 다음 기록을 내보내는 것이다.

- FMECA 구조로 공정, 장비, 모듈, 고장모드, 실제 원인, 파생 증상, 잠재 레버의 관계를 관리. 상태 및 recipe step별 노출과 trace 시점을 확보.
- 동일 자산/원인 ID와 센서 계보로 중복 증거를 표시. 동일 센서의 파생 PCA, 랭킹, 물고기뼈 점수를 별개 센서로 곱하지 않음.
- 원인별 raw score, 현재 p, 결합 또는 pair probability, 모델 버전, evidence cutoff, 정답 확인 여부, 후보 누락 여부를 기록.
- 정비 승인, 실행 가능, 추천, 실행, 물리 해소, 경제 해소를 따로 기록. 이미 승인된 소모품 정비는 조치 불가로 표시하되 진단 확률에서 제거하지 않음.

출처/설계 근거: ISO 14224 https://www.iso.org/standard/64076.html ; ISO 13379-1 https://www.iso.org/standard/88027.html ; SEMI E157 https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking ; Festo https://doi.org/10.1007/s00170-025-17136-9 ; GeNIe https://support.bayesfusion.com/docs/GeNIe/diagnosis_diagnosticinformation.html

### 7.2 실험 시나리오를 고장 조합 원장으로 만든다

MathWorks Test Manager의 fault set과 활성 조건 관리 사례를 참고한다. https://www.mathworks.com/help/fault-analyzer/ug/run-fault-tests.html

| 시나리오 | 정답 원장 및 검증 목적 |
|---|---|
| 무고장/센서 오류만 | 무고장 가설 및 관측 장애 구분 |
| 단일 설비/모듈 고장 | 모듈 타게팅, 기저율, 기본 증상 |
| 서로 독립적으로 발생한 두 원인 | 독립 겹침과 CCF 구분 |
| 공용 유틸리티/환경·레시피에 의해 파생된 여러 이상 | common_event_id, root cause 및 영향 자산의 중복 계산 금지 |
| 동시 원인으로 증상 증폭/상쇄 | 공유 우도 및 상호작용의 전이 검증 |
| 결측 및 중복 증거 | 정확 복제 불변성, 독립적 추가 관측 반영 |
| 작업자/사고/차량 자연 종료 | 진단이 성공하더라도 조치 효과는 없을 수 있음을 분리 |
| 이미 승인/잠긴 레버 | 고장 정답과 행동 가능성 분리 |
| 새 시드·운전 상태·레시피, 새 물리 조합 | 학습에 없던 상태에서 지원 부족 및 보정 실패 확인 |

물리적으로 가능한 조합의 승인 근거와 불가능 조합을 별도로 기록. 주입 시나리오의 빈도를 실제 가동 빈도로 혼동하지 않고 정상 노출을 포함한 운영형 테스트와 고장 스트레스 테스트를 별도 보고한다. 기존 62개 pinned moment는 개발에서 참조되었을 가능성이 있으므로 회귀용으로 보존하고 신규 시드/런으로 최종 holdout을 만든다. 정답 파일 및 manifest를 inference에 접근할 수 없게 한다.

### 7.3 비교 실험 팔

| 팔 | 동작 |
|---|---|
| T0 | 현재 켜진 AMS 그대로 동결; raw rank만 나오면 raw는 확률로 채점하지 않고 별도 calibration set에서 score→p mapping 학습 |
| T1 | 실제 노출에서 추정한 상태별 기저율만 |
| T2 | 원인별 독립 보정, 현재 시스템 증거 및 동일 후보 사용 |
| T3 | 원인별 보정 + 모듈/레시피 문맥과 공유 증거 처리 |
| T4 | T3와 동일한 주변확률을 독립 곱으로 만든 공동 기준선 |
| T5 | 물리/FMECA에서 확인한 종속 그룹의 결합 또는 조건부 BN, 원인별 및 결합 보정 |

모든 팔에서 동일한 평가 시점·정답 원인 ID·자료 공개 시각을 적용한다. 현재 활성 확률이 없다면 그것을 0이라고 채우지 않는다. T5의 조합 출력과 T4의 독립 곱은 구분해서 점수화한다. 공통 모델이 없는 부분은 정직하게 미검증/NA를 표시하고 coverage를 동시에 보고한다. Brier 계산식 및 reliability 빈은 6.3과 동일하게 사용하고 각 원인의 유효 분모와 양성 수를 함께 남긴다. 작은 원인군에서는 복잡한 calibration을 무조건 적용하지 않는다.

시간 반복 관측의 독립성을 피하기 위해 전체 run/seed 단위로 분할하고 동일 그룹으로 paired bootstrap을 수행한다. 95% CI 및 macro 차이의 신뢰구간 방법은 프로젝트가 사전에 선택해야 하는 판정 계약이지 ISO/SEMI가 정한 합격률이 아니다. 예를 들어 동일 원인 c 및 같은 정답을 가진 비교 팔 B,M에서

$$
d_{ic}=(p^M_{ic}-Y_{ic})^2-(p^B_{ic}-Y_{ic})^2.
$$

결정별 차이를 원인별로 집계하고 동일 run을 클러스터로 재표집한다. 우월성의 주장에는 차이의 상한이 0 미만이어야 한다는 프로젝트 선택안을 적용할 수 있으나, 희귀 안전 중요 원인의 허용 악화폭과 CI 정밀도는 실무 비용에 맞춰 사전등록한다. 원인별 보정 slope 표본 수의 방법론 참고 Riley et al. (2021), Statistics in Medicine 40:4230–4251, https://doi.org/10.1002/sim.9025 . 제조에 보편적으로 적용할 허용 기울기 범위, 표본 수, Brier 기준은 not found.

### 7.4 무엇이 제안 방법을 무효로 만드는가

| 검사 | 실패 판정 |
|---|---|
| 원인별 Brier, slope, reliability | 현재 활성 기준선 또는 강한 개별 보정 기준선보다 악화; 양/음성 부족·정밀도 부족은 보류 |
| 결합 Brier/쌍별 reliability | 독립 곱 기준선보다 악화하거나 불가능한 물리 조합 확률이 발생; 주변 개선만으로 결합 채택 금지 |
| 기저율 갱신 | 실제 운영 노출 및 조건부 증거 변화 확인 없이 주입 빈도를 prior로 쓰거나, 새 상태에서 보정이 무너짐 |
| 공유 증거 | 원시 증거의 정확 복제만으로 확률이 바뀜; 독립 증거를 무시함 |
| 전이 | 새 운전 상태, 조합, 설비군에서 기존과 달라진 조건부 응답을 처리하지 못함 |
| 실행 시간 | 추론·순위·물리 what-if의 총 시간이 같은 하드웨어/120초 예산에서 기존 가능한 조치를 막음 |
| 조치 성과 | 진단은 보정됐지만 적절한 가용 레버 선택과 물리·경제 결과가 개선되지 않음. 조치 정책 우월성 주장 기각 |

우선순위는 숫자 하나로 결정하지 않는다. 주어진 예산에서 실행 가능한 조치 a와 hold의 기대 효용 차를

$$
\widehat{\Delta U}(a)=\sum_y Q(y\mid X,s)\,\widehat{E}[U(a,y,h)-U(hold,y,h)]
$$

로 비교하는 것은 제안(P)이다. h는 동일 평가 구간, U는 물리 및 경제 제약을 반영한 명시적인 효용(또는 비용의 음수), 기대항은 물리 what-if 또는 실제 검증에서 추정한다. 관측 진단 확률만으로 기대항을 식별할 수 없다. 79초라는 기존 내부 비용에서 진단추론 속도가 빨라져도 추가 물리 시험이 가능하다고 단정하지 않는다. 현재 가능한 조치만 비교하고 안전·경제 제한을 유지한다. 자연 종료 사건은 동일 초기 상태·시드의 hold 대비 남은 손실/시간이 줄어드는지 본다. 정비의 적절성 및 후속 확인을 분리하는 근거: https://www.iso.org/standard/88027.html ; https://doi.org/10.36001/phme.2014.v2i1.1490 ; https://support.bayesfusion.com/docs/GeNIe/diagnosticvoi.html

## 8. 조사 한계 및 이번에 임의로 정한 사항

- 기존 일반 F104 원문을 열람했다. 이론 및 기존 자료는 필요한 최소 정의와 교차 참조로 제한했다. 새 자료는 ISO 13379-1 최신판 공개 미리보기, IEC/SEMI/AIAG 공식 범위, Festo/반도체 산업 사례, NRC/INL CCF 보고서, 벤더 기능 문서, UCI 유압 시험대다. 표준 정식 유료 전문은 확인하지 않았으므로 개별 조항 전체 적합성 평가나 인증은 하지 않는다.
- 일부 PDF의 텍스트 추출은 가능했지만 이미지 확인은 cache miss로 실패했다. INL 계수 및 반도체 논문 수치는 확인된 텍스트 표/본문에 근거했다. 실제 표준의 전체 산식 및 공개 범위에서 확인 못한 수치는 not found로 남겼다.
- 데이터 원본 ZIP 직접 다운로드는 DNS 오류로 불가했다. GitHub 공개 미러 3개 파일을 플러그인으로 읽어 계산을 실행했고 파일 blob SHA를 남겼다. 원본과 미러의 동일성, 원 실험 날짜/장치·독립 반복 ID, 주입/해소 정확 시각은 확인하지 못했다. 그 밖의 공개 후보를 다운로드해 학습한 것은 아니다.
- 선택한 심각도 조합 분할, 특징 두 개, 빈 3개, γ 후보, 이진화, unconstrained 로짓 기준선, 점수 대상 쌍, 빈 구간, 실패 시 항등 및 ε는 이번 연구에서 선택한 비교 규칙이다. 사전등록된 TAKT 공식 규격이나 표준 수치가 아니다. 독립 CI와 반복 판정은 미실행.
- 외부 사례의 결과는 선택된 모델/사례 조건에 한정된다. 실제 AMS의 원인별/쌍별 확률·보정 점수, 기존 활성 구현의 원시 기록, 적정 시뮬레이터 계수 및 현장 성능은 not found. 실제 0/81 해결률이 이 방법으로 개선된다는 증거도 not found. 본 보고서의 결합 모형은 유압 홀드아웃에서 우월하지 않았다.

## 9. 최종 권고 — 우리 경우 무엇이 바뀌는가

| TAKT/AMS 적용 권고 | 직접 근거 URL |
|---|---|
| 무고장 가설·센서 검증·가설 반증·조치 후 추적을 확률 나무 앞뒤에 배치하고 confidence 등급을 posterior와 구별 | https://www.iso.org/standard/88027.html ; https://standards.iteh.ai/catalog/standards/iso/d9c086bc-af50-41d5-98d1-76d0c775e2f2/iso-13379-1-2025 |
| 장비 수준에서 모듈·레시피 단계로 분해; 상태별 노출·차단 사유·센서 계보 기록 | https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking ; https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking ; https://doi.org/10.36001/ijphm.2015.v6i1.2241 |
| FMEA/FMECA와 정비 원장을 모델 초기화에 이용하되 위험 등급·AP를 보정 확률로 사용하지 않음 | https://webstore.iec.ch/en/publication/26359 ; https://blog.aiag.org/its-here...claim-your-copy-of-the-new-aiag-vda-fmea-handbook-today ; https://doi.org/10.1007/s00170-025-17136-9 ; https://www.iso.org/standard/64076.html |
| 발생 건수와 노출 분모, 활성 지속시간, 공통원인 사건 크기를 따로 추정; 외부 계수 복사 금지 | https://itl.nist.gov/div898/handbook/apr/section4/apr412.htm ; https://nrcoe.inl.gov/publicdocs/CCF/ccfparamest2020rev1.pdf |
| 공유 증거군 및 검사 비용·정보가치를 관리하고 진단/조치의 순위를 분리 | https://support.bayesfusion.com/docs/SMILE/diagnosis.html ; https://support.bayesfusion.com/docs/GeNIe/diagnosticvoi.html ; https://www.sap.com/korea/products/scm/partners/pdf-solutions-inc-exensio-process-control.html |
| 복수 주입 fault set 및 활성 로그를 갖추고 정상·중첩·공통원인·자연 종료를 별도 홀드아웃으로 시험 | https://www.mathworks.com/help/fault-analyzer/ug/run-fault-tests.html ; https://doi.org/10.24432/C5CW21 |
| 강한 독립 기준선, 동일 주변확률 독립곱 기준선과 공동 모형을 별도로 비교. 6절 실제 결과상 M 미채택 | https://doi.org/10.24432/C5CW21 ; https://doi.org/10.1198/016214506000001437 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6912996/ |
