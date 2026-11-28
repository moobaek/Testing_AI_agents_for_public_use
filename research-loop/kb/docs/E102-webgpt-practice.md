---
id: E102-webgpt-practice
question_id: E102
domain: simulation-evaluation
source: webgpt-practice
title: 같은 기준 시드를 공유한 효과 예측에서 평가 누출 막기
origin: platform_all/factory_automation_mvp_web/claude/math-third-batch-review-20261128.md — 다른 팔도 같은 기준 시드를 써서 새 시드 성능 미상
---
# E102 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# E102 현장 실무 연구보고서 — 공유 기준판을 사용하는 대리모형의 검증 계약, 산업용 도구 및 공개 시험 사례

조사일: 2026-11-29 (KST)  
범위: 정책 비교형 확률 시뮬레이션, 유한기간 KPI, 공통 난수 및 공유 기준판, 시나리오/고장/정책 조합 홀드아웃, 현장 승인과 재현성.

## 0. 요약 및 조사 범위

**결론: 실무적으로는 공통 기준판을 없애기보다 기준판을 포함한 실험 원장을 보존하고, 별도의 독립 검증 실험(Job)을 운영하는 것이 적합하다. 대리모형은 우선 후보 선별에 사용하고, 배포할 정책은 새 난수 블록의 고충실도 시뮬레이션과 현재 판정 계약으로 재확인한다.**

산업용 시뮬레이터는 공통 난수 반복, 시나리오 비교, 반복 수와 정밀도 설정을 이미 제공한다. 하지만 이는 같은 실험의 정책 비교를 효율화하는 기능이지, 그 자료로 학습한 대리모형이 처음 보는 기준판 및 정책 조합에서도 유효하다는 인증은 아니다. FlexSim의 반복 스트림 설명과 MathWorks의 그룹 분할 문서가 그 간극을 잘 보여 준다. https://docs.flexsim.com/en/19.2/GettingData/AdvancedDataGathering/KeyConceptsExperiments/KeyConceptsExperiments.html ; https://www.mathworks.com/help/stats/cvpartition.html

NASA-STD-7009B는 대리모형의 검증 참조값으로 고충실도 모델의 결과를 사용할 수 있음을 인정하고, 사용 목적 및 검증 영역, 사전 수용 기준을 기록하도록 한다. NIST AI RMF는 실제 배포와 비슷한 조건의 평가, 시험 집합·지표 기록, 독립적인 평가 참여, 운영 중 감시를 요구하거나 권고하는 자발적 위험관리 프레임워크이다. 둘 다 TAKT의 법적 의무라는 뜻은 아니다. https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf ; https://airc.nist.gov/airmf-resources/airmf/5-sec-core/

| 근거 판정 | 이 시각에서 추가된 판단 |
|---|---|
| 확립된 표준 문서의 내용 | 검증 목적·영역·수용 기준·실패 기록을 관리한다(NASA). 물류·생산 시뮬레이션의 준비·수행·평가와 최적화의 결합을 다룬다(VDI). 데이터 품질 지표와 기록을 다룬다(ISO/IEC). |
| 문서화된 현장 관행·제품 기능 | FlexSim의 동일 번호 반복 스트림, AnyLogic의 반복 수/정밀도 설정, Minitab의 공통 대조군 비교와 대응 표본 검정력, SAS의 반복 측정 공분산, MATLAB의 그룹 분할. |
| 조건부 근거 | CityLearn의 건물 홀드아웃 및 BAU 비교, BOPTEST의 표준화된 시험조건은 직접 활용할 설계 패턴이다. 자동차 물류나 반도체 정책 대리모형의 성능을 직접 입증하지 않는다. |
| 미확인 | 기준판 실행 및 시드·시나리오·정책 조합을 동시에 독립적으로 봉인한 산업용 대리모형 공개 표준 데이터셋과 공통 합격점: **not found**. |
| 본 보고서의 실행 결과 | 별도 배터리 제어 모형에서는 원시 실행 기반 ridge가 MAE를 줄였지만 부호 정확도가 낮았다. 수치 예측 보조 용도와 자동 정책 채택은 별도로 판정해야 한다. §6 참조. |

표의 출처: https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals ; https://www.iso.org/standard/81860.html ; https://www.anylogic.help/anylogic/experiments/parameter-variation.html ; https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/using-fitted-models/how-to/comparisons/methods-and-formulas/comparisons-with-a-control/ ; https://service.sas.com/csm/en/when-can-i-omit-the-repeated-effect-preceding-the-slash-in-the-repeated?id=kb_article_view&sysparm_article=KB0057022 ; https://www.aicrowd.com/challenges/neurips-2022-citylearn-challenge ; https://ibpsa.github.io/project1-boptest/index.html

### 0.1 기존 조사와 차별점, 접근 제한

GitHub master의 기존 E102 일반 보고서(읽은 blob SHA 8c47c917563fb60f986e957739070cc0c65b6c57)를 먼저 확인했다. 기존 보고서가 이미 다룬 Dunnett 원전, 공통 난수 이론, stochastic kriging, 쌍 입력 교차검증 논문, SimOpt 재고 실험을 다시 문헌 리뷰하지 않는다. 공분산 항등식 등 구현에 필수적인 식은 실무 도구의 입력과 출력에 연결하기 위해 필요한 만큼만 재기술했다. 기존 문서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E102/webgpt.md

일반 웹 검색으로 국제/국가/협회 표준, 벤더 매뉴얼, 공식 벤치마크, 산업 적용 사례를 탐색했다. NASA 원문 및 사용 목적 페이지 이미지, Autodesk 교재 본문, MATLAB 및 Minitab 공식 문서, AIcrowd 대회 규칙, BOPTEST API 문서 등을 확인했다. VDI/ISO/ASME/SEMI는 공개 서지·초록·기관 설명 범위만 사용했다. 유료 표준 전문을 읽었다고 주장하지 않는다. FlexSim 구버전 HTML 문서는 재열람 시 legacy 안내로 전환되었고, 교재의 해당 페이지 이미지 요청도 실패했으므로 검색에 반환된 공식 문서 및 교재 추출 텍스트 범위로 인용했다. AnyLogic, SAS 고객지원, CityLearn 일부 개발 문서, Siemens 사례의 직접 재열람은 실패하여 검색에서 반환된 공식 문서 내용만 사용했다. BOPTEST 출판사 페이지 원문 재열람은 403으로 실패했고 LBNL 공식 서지 및 검색에 반환된 논문 내용으로 확인했다. 수치 표 원문 전수 및 보조자료 파일 직접 실행은 하지 않았다. Deep Research 미사용.

프로젝트 내부 원시 실행 원장, 실제 배포의 고장 빈도, 시드 독립성 및 정책 지원 영역은 제공되지 않았다: **not found**. 첨부 프로젝트 요약의 잠정 내부 관찰(30초/틱, Leipzig 24,780틱, AMS 후보 평가 약 79초 등)은 외부 실증 결과가 아니다. 첨부 내부 자료의 공개 URL: **not found**. 따라서 본 문서의 예제 수치·판정 규칙은 별도 명시한 합성 실험의 가정 또는 계산 결과이며, 산업 전반의 합격점으로 전용하지 않는다.

## 1. (a) 현장에서 승인할 대상을 먼저 정의하기

### 1.1 표준 및 지침의 적용 범위

| 기관/연도/문서 | 직접 확인한 내용 | E102에서의 적용과 한계 | 원문 URL |
|---|---|---|---|
| VDI, 2014-12, VDI 3633 Blatt 1, 물류·물류흐름·생산 시스템 시뮬레이션 | 기획자·제조자·운영자를 위한 시뮬레이션 연구의 준비·실행·평가 기본 지침 | 실험 설계, 판/팔/반복 원장 및 모델 사용 범위의 근거. 공유 기준판 대리모형 분할을 직접 규정한다는 증거 not found. 유료 전문 미열람. | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals |
| VDI, 2020-07, VDI 3633 Blatt 12, Simulation and optimisation | 의사결정 지원을 위해 최적화와 시뮬레이션의 결합을 분류하고 현실 적용성을 고려 | 후보 탐색과 확증 평가를 분리하는 운영 설계에 적합. 특정 surrogate 승인 점수는 not found. | https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-3633-blatt-12-simulation-von-logistik-materialfluss-und-produktionssystemen-simulation-und-optimierung |
| NASA, 2024-03-05, NASA-STD-7009B, §4.1.1 및 Appendix E | M&S 40 사용 목적 기록, M&S 43 검증·불확실성 등 수용 기준 기록; E.3.4에서 고충실도 모델을 대리모형의 참조값으로 허용 | 시뮬레이터 대비 대리모형 검증과 실제 공장 대비 시뮬레이터 검증을 별개로 관리. NASA 프로젝트용 표준을 참조하는 것이며 인증 주장은 아님. | https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf |
| ISO/IEC JTC 1/SC 42, 2024, ISO/IEC 5259-2:2024 | 분석·ML 데이터 품질 모형, 측정 및 보고 지침 | 데이터 계보·중복·누락·지원영역 검사 항목을 품질 측정 대상으로 명시. 정확히 이 열 이름을 규정한다는 근거 not found. | https://www.iso.org/standard/81860.html |
| NIST, 2023, AI RMF 1.0, Measure 1.3, 2.1, 2.3, 2.4 및 Playbook | 독립 평가자 참여, 시험 집합과 도구·지표 기록, 배포와 유사한 조건 평가, 운영 모니터링 | 모델 작성자와 시험 원장 판정자 역할 분리, 분포 변경 시 재검증. 자발적 사용. | https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ ; https://airc.nist.gov/airmf-resources/playbook/measure/ |
| ASME, V&V 40 (2018), 의료기기 모형 V&V 신뢰성 프레임워크 | 모형에 의존하는 정도와 잘못된 결정의 결과에 맞춰 V&V 충분성을 평가; 단일 정량 합격선을 제시하는 절차가 아님 | 위험한 자동 레버 조작과 저위험 화면상 후보 제안을 다른 수준으로 검증. 의료기기 문서의 유추 적용. | https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices |
| FDA CDRH, 2023-11, CM&S credibility guidance | 물리·기구·제1원리 모델에 위험 기반 신뢰성 검토를 권고 | 공통 물리 엔진의 검증 참고용. 독립 ML 대리모형에는 직접 적용되지 않음. | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://www.fda.gov/medical-devices/medical-device-regulatory-science-research-programs-conducted-osel/credibility-computational-models-program-research-computational-models-and-simulation-associated |
| ISO, 2014, ISO 22400-2:2014 | 제조운영 KPI의 공식·구성요소·시간특성·단위·대상 업무를 명시 | 비용/실행, 정시율 분모, 평가기간, 설비 상태와 생산량의 정의 고정에 참고. 공개 페이지 기준 제2판은 개발 중. | https://www.iso.org/standard/54497.html ; https://www.iso.org/standard/87563.html |
| SEMI, E10 RAM·Utilization (최초 발행 1986, 공개 설명) | 설비 상태와 신뢰성·가용성·정비성·이용률의 공통 측정 체계; 6개 기본 상태 | AMS의 상태 시간·고장 및 정비 KPI를 동일 정의로 계측. E10은 ML 학습/시험 분할 규격이 아님. 현행 유료판 조문 not found. | https://www.semi.org/en/Standards/CTR_031244 ; https://www.semi.org/en/products-services/standards/standardsfaq |

위 표에서 표준의 실제 내용, 제품 기능 및 프로젝트 적용 제안은 서로 다른 수준의 근거이다. IEC/ISO/SEMI/VDI/VDA/SAE/ASTM 범위에서 공유 기준판 대비를 대상으로 한 구체적 학습/시험 분할 규격, 허용 부호 오류율 및 공통 최소 독립 시드 수는 이번 검색에서 **not found**. 특정 인증 또는 표준 준수 여부를 판정하려면 적용판과 계약 범위 및 전문 검토가 필요하다.

### 1.2 결정 계약과 시간 경계

본 프로젝트에서 대리모형의 사용을 다음 세 가지로 나눈다. 이는 제안 계약이며 표준 원문의 의무 조항이 아니다. 근거: NASA intended use 및 acceptance criteria, NIST Measure 2.3. https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf ; https://airc.nist.gov/airmf-resources/airmf/5-sec-core/

| 사용 수준 | 질문 | 허용 정보 | 확증 수준 |
|---|---|---|---|
| L1 오프라인 분석 | 이 정책은 새 판·시드에서 얼마나 절감하는가? | 초기 상태, 수요분포, 레버 설정 및 명시한 외생 입력 | 고충실도 실험에 대한 수치 예측오차 및 불확실성 |
| L2 온라인 후보 선별 | 지금 이 레버를 실행할지 hold할지 어떤 후보를 먼저 검토할까? | 결정 시점 t까지 기록된 센서/재고/배차 상태, 현재 정책, 허용 레버 | 제한시간 내 적중률, 선택 후 실제 시뮬레이션 통과율, 보류율 |
| L3 자동 채택/제어 | 추천을 검증 실행 없이 적용해도 되는가? | L2와 동일하며 미래 실현값 불허 | 독립 실험, 제약/안전/경제적 손실의 사전 기준, 운영 중 감시 및 fallback. 이번 증거로 승인 불가. |

기준판의 완주 비용을 미리 계산해 두는 배포 모드가 실제로 있다면 이를 입력으로 쓰는 실험을 별도로 허용할 수 있다. 그렇지 않으면 미래 기준판 장부는 결과 레이블일 뿐 입력이 아니다. 원장에는 feature_available_at, decision_time, baseline_precomputed, compute_budget_seconds를 명시한다. 학습 자료의 숨은 고장 주입 참값은 실제 센서에서 알 수 없는 경우 온라인 특징에서 제외한다. NIST의 배포 유사 조건 및 측정 문서화 원칙을 적용한 설계다. https://airc.nist.gov/airmf-resources/playbook/measure/

비용을 줄이는 경우의 제안 대비 정의:

$$
D_{g,a}=Y_{g,b}-Y_{g,a},\qquad
m(x,b,a)=E[D_{g,a}\mid X_t=x],\qquad
p_\delta(x,b,a)=P(D_{g,a}>\delta\mid X_t=x).
$$

g는 독립 외생 경로/초기 상태 묶음, b는 기준 팔, a는 후보 팔, Y는 같은 장부와 평가기간의 총비용(비용 단위/실행), D는 후보 절감(동일 단위, 양수 유리), X_t는 t에 관측 가능한 특징, δ는 최소 의미 있는 절감액(비용/실행)이다. m은 새 난수에 대한 평균 효과, p는 개별 실현의 개선확률이다. 상대비용 개선율을 보고하려면 기준 비용 양수 조건에서 100D/Y_b (%), 정시율 차이는 100(OTIF_a−OTIF_b) (퍼센트포인트)로 분리한다. 0인 기준 비용은 별도 처리하며 분모가 다른 KPI는 합산하지 않는다. 이 식은 프로젝트 장부에 맞춘 정의로 ISO 22400-2의 KPI 명시 원칙에 연결된다. https://www.iso.org/standard/54497.html

예: OTIF는 내부 정의에 맞춰 평가기간 내 due인 작업지시 수를 N_due, 그중 기한 내 완료한 수를 N_on이라 할 때 N_on/N_due (0~1)로 정의한다. 미완료 주문을 분모에서 제거하지 않으며 N_due=0일 때 NA와 분모 0을 보고한다. 프로젝트 고유 정의이지 ISO 표준 OTIF 정의라고 주장하지 않는다. 지각 비용이 종료된 주문에만 발생하는 현 장부에서는 종료시점 미완료가 달라질 때 정책 비교가 달라질 수 있으므로 장부 버전과 terminal rule을 봉인한다. 내부 원본 장부 검증 결과: not found (첨부 프로젝트 요약의 잠정 이슈). 외부 참고: https://www.iso.org/standard/54497.html ; https://ibpsa.github.io/project1-boptest/docs-userguide/api.html (warmup 제외 등 KPI 경계의 사례).

### 1.3 실험 단위와 원장: 현장 벤더의 개념을 그대로 매핑

FlexSim 22.0 Experimenter는 Job, Scenario, Replication, 결과 DB의 구조를 제공한다. VDI 3633의 실험 관리 취지와 NASA의 자료 계보 기록을 합쳐 아래 구조를 제안한다. https://docs.flexsim.com/en/22.0/Reference/Tools/Experimenter/Experimenter.html ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals ; https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf

| 테이블/키 | 한 행의 단위 | 반드시 기록할 사항 |
|---|---|---|
| job | 사전에 고정한 시험 계획 | intended_use, population_id, simulator 및 ledger version, horizon, 허용오차, split_version, 승인자 |
| scenario | 한 외생 조건 조합 | board, fault_type, severity, operating_state, demand/weather profile, 분포·가중치 |
| replication_block | 공유 초기 상태와 외생 경로 | block_id, seed family, stream/substream, exogenous_trace_hash, checkpoint ancestry |
| run | 실제 시뮬레이터 실행 | run_id, block_id, arm_hash, 시작/종료 시각, KPI와 분모, 오류·실패·실행시간 |
| contrast | 기준 실행과 후보 실행의 간선 | baseline_run_id, candidate_run_id, metric_id, D, decision_time |
| split | 시험 목적과 분할 명세 | train/calibration/test, 격리 축, 원시 실행 ID, 조합·시나리오 목록 및 해시 |
| claim | 결과 주장 한 건 | 독립 블록 수, 원시 실행 수, 대비 수, 층별 표본수, 분모, 오차 및 CI, 적용 금지 범위 |

행 수, 실행 수, 독립 블록 수는 서로 다르다. 기준판 1회 및 후보 4회가 같은 난수 블록이면 실행은 5회, 대비는 4개, 독립 블록은 1개다(정의에 따른 산술). 같은 난수 정수뿐 아니라 실제 난수 스트림·외생 입력·저장 상태의 계보가 일치하는지 확인해야 한다. 하나의 기준판을 복제 저장하여 run_id만 바뀌면 분할 검사를 통과시키지 않는다. 공통 스트림이 동기화되었는지는 실행 기록에서 확인하며 벤더의 fixed seed 옵션만으로 보장하지 않는다. 참고: https://docs.flexsim.com/en/19.2/GettingData/AdvancedDataGathering/KeyConceptsExperiments/KeyConceptsExperiments.html ; https://www.anylogic.help/anylogic/experiments/compare-runs-experiment.html

## 2. (b) 벤더가 제공하는 방법을 공유 대비에 적용하는 법

### 2.1 시뮬레이션 도구의 실제 기능과 남는 일

| 도구·발행처 | 문서화된 기능 | E102의 실행 규칙 | 출처 |
|---|---|---|---|
| Autodesk/FlexSim, 19.2 legacy 문서 | 시나리오별 동일한 반복 번호에 동일 스트림 시퀀스를 사용. 예제 5시나리오×30반복 | 같은 반복 번호를 대응 블록으로 저장. 150실행이 150독립 비교라는 뜻은 아님. 스트림 분리와 소비 순서 감사. | https://docs.flexsim.com/en/19.2/GettingData/AdvancedDataGathering/KeyConceptsExperiments/KeyConceptsExperiments.html |
| FlexSim, 22.0/24.2 | 결과 DB, 반복별 자료 저장 옵션, Excel 내보내기, 일부 실행 재실행 | 요약 평균만 아니라 원시 KPI를 보존하고 코드 변경 시 동일 Job의 다른 실행에도 영향이 없는지 확인. 불명확하면 전체 재실행. | https://docs.flexsim.com/en/22.0/Reference/Tools/Experimenter/Experimenter.html ; https://docs.flexsim.com/en/24.2/GettingData/AdvancedDataGathering/RunningJobs/RunningJobs.html |
| AnyLogic, Parameter variation 및 Compare runs | 고정·가변 반복 수, 최소/최대 반복·신뢰수준·오차비율, 난수 초기화 및 스냅샷 사용 | 실험 간 비교 시 고정 H, 동일 장부, 명시한 난수 블록; 적응적 중단은 학습/선별에서 쓰되 최종 시험 반복 계획을 별도 고정. | https://www.anylogic.help/anylogic/experiments/parameter-variation.html ; https://www.anylogic.help/anylogic/experiments/compare-runs-experiment.html |
| MathWorks, MATLAB Statistics and Machine Learning Toolbox | cvpartition의 CustomPartition(R2023b), GroupingVariables(R2025a) | 원천 공유 연결성 기준 그룹을 만든 후 CV. 복수 열을 지정할 때 동일한 열 조합만 묶이는 점 주의. | https://www.mathworks.com/help/stats/cvpartition.html |
| SAS, PROC MIXED 고객지원 | REPEATED에서 subject=실험 단위, repeated effect=반복을 구별하는 키, type=공분산 구조 | subject=block_id, repeated=arm, raw run KPI로 모형화. 새 그룹의 결과를 학습 시 랜덤효과로 미리 제공하지 않음. | https://service.sas.com/csm/en/when-can-i-omit-the-repeated-effect-preceding-the-slash-in-the-repeated?id=kb_article_view&sysparm_article=KB0057022 |
| Minitab, Mixed Effects Model Comparisons | 대조군과의 다중 비교에서 Dunnett, Bonferroni, Sidak 등 선택 및 동시 구간 | 사전 고정한 정책군을 같은 기준과 비교할 때 공분산 반영된 모형으로 확인. 대비 행을 독립 집단으로 입력하지 않음. | https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/using-fitted-models/how-to/comparisons/methods-and-formulas/comparisons-with-a-control/ |
| Minitab, Power and Sample Size for Paired t | 의미 있는 효과, 대응차 표준편차, 표본 수와 검정력을 입력/계산 | 과거 파일럿에서 독립 블록의 대응차 표준편차를 얻고 신규 블록 예산 산정. | https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/power-and-sample-size/how-to/hypothesis-tests/power-and-sample-size-for-paired-t/perform-the-analysis/enter-your-data/ |

이 표의 적용 규칙은 본 보고서의 제안이다. 벤더 매뉴얼은 사용 기능을 증명하나 각 기능이 TAKT의 부호 일반화를 개선했다는 산업 측정치가 아니다. 특히 FlexSim 시나리오는 레버의 조합을 뜻하기도 하므로 내부 scenario(외생 조건)와 arm(정책)을 분리해서 기록하는 것을 권장한다.

### 2.2 공분산이 들어가는 지점: 실제 입력은 원시 실행 또는 블록 벡터

한 블록 g에서 기준 및 후보 실행 결과를 Y_g=(Y_g0,...,Y_gk)^T, 대비 행렬을 L이라 하자. L의 각 행은 기준 위치 +1 및 후보 위치 −1이다. 그러면

$$
D_g=L Y_g,\qquad V_g=L\Sigma_{Y,g}L^T,\quad
\Sigma_{Y,g}=\operatorname{Cov}(Y_g).
$$

특히 D_j=Y_0−Y_j, D_k=Y_0−Y_k에 대해

$$
\operatorname{Cov}(D_j,D_k)=
\operatorname{Var}(Y_0)-\operatorname{Cov}(Y_0,Y_k)
-\operatorname{Cov}(Y_j,Y_0)+\operatorname{Cov}(Y_j,Y_k).
$$

이는 공분산의 대수 항등식이다. 단위는 비용/실행의 제곱이다. 독립적이고 등분산인 원시 실행만 가정하면 서로 다른 대비의 상관은 0.5이지만, 공통 난수 실행에서는 그 값을 강제로 적용하지 않는다. 기존 일반 보고서 §2에 이 식의 이론 근거가 있으며 여기서는 SAS/Minitab의 실무 입력 구조와 연결한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E102/webgpt.md ; https://service.sas.com/csm/en/when-can-i-omit-the-repeated-effect-preceding-the-slash-in-the-repeated?id=kb_article_view&sysparm_article=KB0057022

완전 블록 G개가 독립이고 모든 블록에 동일 k개 후보가 있으면, D_g 벡터의 평균과 표본 공분산은

$$
\bar D=G^{-1}\sum_{g=1}^G D_g,\qquad
S_D=(G-1)^{-1}\sum_g(D_g-\bar D)(D_g-\bar D)^T.
$$

계획된 동일 후보 j의 평균 절감 표준오차는 sqrt(S_D,jj/G)이고, 대비 평균 벡터 공분산은 S_D/G이다. 특정 선형 결합 w^T D의 SE는 sqrt(w^T S_D w/G)이며 w는 후보 가중치(무차원)이다. 시나리오·고장 층을 고정할 경우 층 내부 블록만 공동 추출한다. 누락된 팔이 있으면 균형 완전블록 가정을 확인하고 단순 공분산 행렬 계산을 자동 적용하지 않는다. 근거는 표본 공분산 정의와 위 항등식, 대응 비교 벤더 문서이다. https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/power-and-sample-size/how-to/hypothesis-tests/power-and-sample-size-for-paired-t/methods-and-formulas/methods-and-formulas/

**방법 A: 원시 실행 기반 혼합모형/반복측정 모델.** SAS PROC MIXED의 개념을 사용해 동일 시나리오·블록 내 원시 KPI를 다음과 같이 모형화할 수 있다.

$$
Y_{g,a}=f(x_g,a)+u_g+\varepsilon_{g,a},\quad
\operatorname{Cov}(\varepsilon_g)=R_g .
$$

u_g는 공통 블록 효과, R_g는 팔 간 잔차 공분산. 구현에서 단순 등공분산(CS)은 모든 팔 쌍의 공분산이 동일하다고 가정한다. UN(비구조화)은 k+1개 원시 팔에 대해 (k+1)(k+2)/2개 대칭 공분산 항을 가진다(행렬 자유도 계산). u_g와 R_g를 모두 무제약으로 적합하면 공통 성분을 구분하기 어려울 수 있으므로 아래 SAS 예시는 반복측정 공분산만 쓴다. 그룹 크기가 작거나 결측이 많으면 구조를 단순화하고 민감도 및 held-out 오차를 비교한다. SAS의 문서에 있는 반복 측정 예시는 다음 링크에 있다. https://service.sas.com/csm/en/when-can-i-omit-the-repeated-effect-preceding-the-slash-in-the-repeated?id=kb_article_view&sysparm_article=KB0057022

~~~sas
/* 제안: 한 run당 한 행, 모든 block에 같은 arm 레벨이 있을 때 */
proc mixed data=raw_runs method=reml;
  class block_id arm scenario;
  model cost = scenario arm scenario*arm / solution;
  repeated arm / subject=block_id type=un;
  lsmeans arm / diff=control('baseline') adjust=dunnett;
run;
/* 비용 평균의 후보-기준 방향과 본 문서 D=기준-후보 방향을 변환한다.
   scenario/arm 상호작용이 크면 각 scenario별 추정량을 별도로 구성.
   위 코드는 구문 적용 예시이며 SAS에서 실행하지 않았다. */
~~~

이 모형은 관측된 고정 팔 간 차이를 추론하는 도구이지 범주형 arm을 넣었을 때 처음 보는 조합에 수치 예측을 만들어 주는 도구는 아니다. 새 조합을 예측하려면 레버의 실제 수치·구성요소와 상호작용을 입력하여 별도 응답표면을 구성한다. 훈련에 쓰지 않은 팔에 대한 예측 성능은 실제 신규 실험에서 확인한다.

**방법 B: 직접 대비 회귀 + 공분산.** 필요하면 D_g~X_gβ의 블록 GLS 또는 군집 강건 표준오차를 적용한다. 추정 공분산 V_g와 모델 파라미터는 훈련 그룹에서만 추정한다.

$$
\hat\beta=\arg\min_\beta\sum_g(D_g-X_g\beta)^T\hat V_g^{-1}(D_g-X_g\beta).
$$

비용 D, 설계 행렬 X, 계수 β의 단위를 관리한다. 공분산 행렬의 역행렬이 불안정한 경우 축소 또는 원시 응답 모델을 비교한다. 이 식은 일반 GLS의 적용안이다. 공분산을 고려한 추론과 예측력 개선은 별도 주장이다. 근거: 기존 E102 §2.3, SAS 반복 측정 구현 문서. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E102/webgpt.md ; https://service.sas.com/csm/en/when-can-i-omit-the-repeated-effect-preceding-the-slash-in-the-repeated?id=kb_article_view&sysparm_article=KB0057022

**방법 C: 여러 후보를 한 기준판과 비교할 때 동시 판정.** Minitab mixed model의 공통 대조군 비교는 동시 오류율을 설정한다. 후보 수 K, 각 평균 차이 추정량 d_j와 표준오차 SE_j일 때 구간은 일반적으로 d_j±c SE_j 형태이며 c는 선택한 다중비교 방법과 자유도에 따른 임계값이다. 예를 들어 Bonferroni 양측 구간은 c=t_(1−α/(2K),ν). α는 가족 오류율, ν는 모형에 따른 자유도. 유효한 개별 구간을 전제로 하는 보수적인 방법이며 고전 독립군 Dunnett의 분포를 CRN 대비에 그대로 적용하지 않는다. https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/using-fitted-models/how-to/comparisons/methods-and-formulas/comparisons-with-a-control/

자동으로 가장 좋아 보이는 정책을 골라 같은 시험에 대해 사후 성능을 주장하지 않는다. 별도 확증 Job에서 현재 켜진 정책과 선정된 후보를 비교한다. 이 규칙은 VDI 최적화 결합, NASA 수용 기준 및 NIST 독립 TEVV 원칙을 결합한 프로젝트 적용안이다. https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-3633-blatt-12-simulation-von-logistik-materialfluss-und-produktionssystemen-simulation-und-optimierung ; https://airc.nist.gov/airmf-resources/airmf/5-sec-core/

### 2.3 그룹 분할: MATLAB의 편리한 기능이 충분하지 않은 이유

MathWorks 공식 문서는 GroupingVariables를 지정하면 같은 **그룹 레이블 조합**의 관측이 같은 fold에 놓인다고 명시한다. 여러 열을 함께 넣어도 어느 열 하나만 공유하는 행들 전체가 같은 fold로 연결된다는 뜻은 아니다. 그룹 레이블 누락 행이 제외될 수도 있으며 그룹화와 stratvar의 병용도 지원되지 않는다. https://www.mathworks.com/help/stats/cvpartition.html

예: 행 (seed=1,baseline=A,arm=P)과 (seed=1,baseline=A,arm=Q)는 조합이 다르다. seed,baseline,arm을 묶어 하나의 문자열 그룹으로 만드는 것만으로는 A를 격리하지 못한다. 이 예시는 문서의 그룹 조합 의미에서 도출한 논리적 반례이다.

| 시험 Job | 학습/보정/시험 간 격리 축 | 답하는 질문 |
|---|---|---|
| T1 새 기준판·새 시드 | 원시 실행, RNG/외생 경로 및 checkpoint root 분리, scenario와 arm 설정은 공유 가능 | 기존 판 및 정책군의 새 난수에서 유효한가 |
| T2 새 판/고장 상황 | T1 조건 + 지정 scenario 또는 board/fault family 분리 | 신규 상황으로 전이되는가 |
| T3 새 정책 조합 | T1 조건 + baseline policy 및 candidate policy canonical 조합 분리 | 새로운 레버 조합이 입력될 때 유효한가 |
| T4 strict joint | T1+T2+T3, 전처리와 보정도 봉인 | 기준판·시드·시나리오·정책 조합 동시 cold start |
| T5 배포 분포 시험 | 실운영 목표 가중치, 필요 시 별도 희귀 위험층 시험 | 실제 정책 사용 모집단에서 평균/위험은 얼마인가 |

각 Job은 별도 의미를 가진다. T1을 통과해도 T4 통과를 뜻하지 않는다. 같은 board와 seed를 공유하는 모든 정책을 묶어 평가하는 방식, 새로운 레버 조합의 구성요소 자체가 처음 등장하는 더 엄격한 시험, 단지 새로운 조합이지만 구성요소는 이미 알려진 조합 시험도 분리한다. 모든 축의 교집합이 0인 시험이 불가능할 정도로 데이터가 연결되어 있으면 기존 행을 임의로 나누지 말고 새 실행을 생성한다. NIST의 배포유사 평가 및 MATLAB CustomPartition에 근거한 제안이다. https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ ; https://www.mathworks.com/help/stats/cvpartition.html

~~~text
split audit:
  1. raw_run_id / baseline_run_id / candidate_run_id / checkpoint_root /
     동일 외생 trace 또는 RNG family를 공유하면 union-find로 연결
  2. 각 원시 실행 및 대비를 그 connected component에 배정
  3. Job별로 추가 금지하는 scenario/arm set을 사전 선택
  4. train, calibration, test 사이 금지된 key의 교집합을 검사
  5. 누락 key, 중복 hash, 실패 실행을 별도 보고; 겹침이 있으면 시험 무효
  6. split 해시와 모델/전처리/코드/seed manifest를 고정
~~~

고장별 층화는 원천 묶음을 쪼개지 않은 상태에서 block allocation 단계에 실시한다. 다음은 MATLAB에서 이미 생성한 connected component를 분할하는 구문 예시(실행 미확인)이다.

~~~matlab
assert(~any(ismissing(T.component_id)));
cv = cvpartition(height(T),KFold=5,GroupingVariables=T.component_id);
% T4는 사전 선정된 scenario와 arm 조합을 추가로 검사한 testSets
% (논리 인덱스 행렬)을 사용하거나 외부 고정 test set으로 평가.
% CustomPartition은 주어진 분할의 독립성을 자동 증명하지 않음.
~~~

출처: https://www.mathworks.com/help/stats/cvpartition.html

## 3. (c) 현장에서 실제로 쓰는 숫자와 그 전이 조건

### 3.1 반복 수, 검정력, 공통 평가규격

| 수치 | 단위/분모/조건 | 증거 유형 및 전이 제한 | 출처 |
|---|---|---|---|
| 10–30 반복 | 한 확률 시뮬레이션 시나리오당 실행 횟수 | Allen G. Greenwood, 2025, Autodesk/FlexSim Simulation Software Primer 5th ed., ch.18 (p.176). 교육용 경험적 권장 범위. 변동성 및 계산비용에 의존한다고 밝히며 승인 최소값 아님. | https://www.flexsim.com/wp-content/uploads/2025/03/FlexSim-Software-Primer_5th-ed.pdf |
| 5 scenarios × 30 repetitions = 150 runs | 각 시나리오에서 같은 30개 스트림 조합, 예시 | FlexSim legacy 도움말 교육 예제. 5팔의 30 대응 블록 예로 해석 가능. 실제 현장 정확도 자료 아님. | https://docs.flexsim.com/en/19.2/GettingData/AdvancedDataGathering/KeyConceptsExperiments/KeyConceptsExperiments.html |
| 신뢰수준 95%, 낮은 정밀도 목적 90% 또는 85% | AnyLogic Calibration 도움말에서 설명하는 평균 목적값의 신뢰수준 설정 | 벤더의 설정 안내. 미래 단일 결과의 95% 예측구간이 아님. 그 문서의 확률 해석은 엄밀한 빈도주의 CI 해석과 구분. | https://www.anylogic.help/anylogic/experiments/calibration.html |
| 검정력 0.8 또는 0.9 | 지정한 실제 평균 대응차에서 귀무가설을 기각할 확률 | Minitab이 제시하는 일반 설정 사례. 위험/효과 크기에 따라 달라짐. | https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/power-and-sample-size/how-to/hypothesis-tests/power-and-sample-size-for-paired-t/perform-the-analysis/enter-your-data/ |
| G=10/20/50, power=0.395918/0.721005/0.986031 | 독립 대응쌍 수; 효과 3 lb, 대응차 SD 5 lb, 양측 α=0.05 | Minitab의 계산 예제, 표준화 효과 0.6. 실제 물류 성능 아님. 독립 대응 블록의 효과/SD가 같은 경우에만 동일 검정력 계산이 전이. | https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/power-and-sample-size/how-to/hypothesis-tests/power-and-sample-size-for-paired-t/before-you-start/example/ |
| 17건물, 5/5/7 건물 분할, 8,760 시간스텝 | CityLearn 2022 대회; 건물당 1년, 시간 단위 관측 | 공개 시험의 그룹 분할 선례. 시간 행을 독립 건물로 세지 않음. 신규 정책 조합 격리는 별도 필요. | https://www.aicrowd.com/challenges/neurips-2022-citylearn-challenge |
| 6개 시험 시나리오, MPC 예측기간 12/24/48 h, 제어스텝 15/30/60 min | BOPTEST 논문 §4.3의 3×3 제어 설정 및 동일 내장 PI 기준 비교 | 실제 공개 비교 사례. 시뮬레이션 제어 결과이며 대리모형 시험 성능 아님. | https://doi.org/10.1080/19401493.2021.1986574 ; https://www.tandfonline.com/doi/full/10.1080/19401493.2021.1986574 |

일반적인 대응 표본 반복 수 계획에는 다음 계산을 쓸 수 있다.

$$
\lambda=\frac{\delta\sqrt G}{\sigma_D},\quad \nu=G-1,\qquad
\mathrm{Power}=1-F_{\nu,\lambda}(t_{1-\alpha/2,\nu})+F_{\nu,\lambda}(-t_{1-\alpha/2,\nu}).
$$

F는 비중심 t 누적분포, δ는 실제 평균 대응차(비용/실행), σ_D는 독립 대응차 표준편차(같은 단위), G는 독립 대응쌍 수, α는 양측 제1종 오류 확률. 가정한 독립·정규 대응차 또는 정규 근사 하의 계획식이다. Minitab의 공식 문서는 이 비중심 t 계산을 설명한다. https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/power-and-sample-size/how-to/hypothesis-tests/power-and-sample-size-for-paired-t/methods-and-formulas/methods-and-formulas/

여러 후보의 부호 정확도, 희귀 고장, 복수 KPI에는 이 반복수 공식 하나로 충분하지 않다. 각 고장 층에서 독립 기준판 수와 위험 오류의 허용 폭을 별도 설계해야 한다. 최종 고장 빈도가 알려지지 않으면 전체 배포 평균의 독립 추론도 할 수 없다. 구체적 TAKT 표준편차/비중심성 및 필요한 반복수: **not found**. NASA 수용 기준의 프로젝트별 정의 및 Minitab 파일럿 표준편차 사용 안내에 근거한 권고. https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf ; https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/power-and-sample-size/supporting-topics/what-value-do-i-use-for-standard-deviation/

### 3.2 희귀 고장 과대표집과 현장 모집단의 연결

SEMI E10이 제공하는 공통 설비 상태·RAM 정의는 관측 상태의 일관성을 높이는 데 참고할 수 있지만, 시험용 고장 주입의 빈도를 실제 현장의 고장 발생 빈도로 바꾸지는 않는다. https://www.semi.org/en/Standards/CTR_031244

제안: 배포 모집단에서 유형 h의 비중 π_h=P(H=h)를 정의하고, 독립 블록 내 평가 손실 평균을 구한 뒤 층별 평균으로 결합한다.

$$
\hat L_{\rm deploy}=\sum_{h=1}^{J}\pi_h\frac1{G_h}\sum_{g=1}^{G_h}
 \frac1{K_{hg}}\sum_{a=1}^{K_{hg}}\ell_{hga},\quad
 \sum_h\pi_h=1 .
$$

J는 고장/운영층 수, G_h는 해당 층 독립 블록 수, K_hg는 블록에서 평가한 후보 수, ℓ은 MAE이면 비용/실행, 부호 오분류이면 0 또는 1이다. 위 식의 목표는 층별로 블록을 같은 비중으로, 블록 내 후보도 균등하게 고르는 배포 목적이다. 실제 운영 선택 확률이 다르면 후보별 가중치를 사전 정의한다. π_h를 실측 고장 사건 비중으로 할지, 운영 시간 비중으로 할지, 결정 요청 건수 비중으로 할지 명시해야 한다. 서로 다른 분모를 섞지 않는다.

이것은 가중 평균의 정의로, NIST의 실제 배포 조건 평가와 ISO 데이터 품질 문서의 원칙을 연결한 제안이다. https://airc.nist.gov/airmf-resources/playbook/measure/ ; https://www.iso.org/standard/81860.html

가상 예: 고장 A/B 시험에서 각 50블록, 부호 정확도 90%/60%이면 시험 균등평균 75%. 실제 배포 비중 95%/5%라는 가정하에서는 88.5%. 이 숫자는 산술 예시이지 실측 빈도가 아니다. 안전상 중요한 B의 60%를 가중 평균 뒤에 숨기지 않는다. 실제 배포 비중 및 분포 이동 여부: **not found**. 비중이 달라질 때의 민감도와 각 층별 분모를 원장에 보관한다.

### 3.3 실무 사례가 보여주는 검증 단계 차이

Siemens Digital Industries Software의 TMS 자동차 생산설비 사례(기업 사례 페이지, 게시 연도 not found)는 공정 시뮬레이션 이후 실제 제어기와 모형을 연결하는 가상 시운전, hardware-in-the-loop 확인을 서술한다. 본 보고서에서는 벤더가 보고한 프로세스만 인용한다. 대리모형 공유 기준판, 독립 시드 수, sign accuracy, 확률 보정 구간, 실측 정책 효과의 원시 대조군은 **not found**. 따라서 이 사례는 자동 제어 승격에 추가 검증이 필요하다는 설계 참고이지 성능 보장이 아니다. https://resources.sw.siemens.com/en-GB/case-study-tms-tecnomatix/

미국 DOE Building Technologies Office의 BOPTEST 프로젝트 소개는 표준화된 건물 모델·경계·해석기·KPI를 통한 제어 알고리즘 비교 환경을 설명한다. 연구/현장 비교에서 장부와 참조 환경을 표준화하는 사례로 유용하다. DOE 공식 소개의 산업 전반 surrogate 부호 정확도 합격 기준: **not found**. https://www.energy.gov/cmei/buildings/boptest-building-operations-testing-framework

## 4. (d) 공개 검증 재료: 완전 일치 자료와 근접 자료를 구분

### 4.1 CityLearn — 공개된 건물 홀드아웃, 공통 기준 운전 및 평가 분모

2022 NeurIPS CityLearn Challenge(AIcrowd 공식 규칙)는 캘리포니아 Fontana의 17개 주택에서 1년의 전력 수요 및 PV 자료를 사용한다. 참가 제어기는 배터리 충방전을 조절하여 구역 전기비 및 CO2 배출을 줄인다. 공식 대회는 5개 훈련 건물, 5개 검증 건물, 7개 시험 건물로 구분했다. 최종 리더보드 점수는 이미 노출된 훈련/검증과 신규 시험 결과를 각각 20%, 30%, 50%로 결합한다. Phase II는 훈련/검증 40%/60%다. 이는 대회 순위를 위한 계약이지 오직 완전 신규 데이터에서의 오차 추정량이 아니다. https://www.aicrowd.com/challenges/neurips-2022-citylearn-challenge

공식 점수의 전기비/배출 성분을 아래처럼 정리할 수 있다(한 평가 에피소드의 단순 표기, 대회 점수는 실제 규칙의 집계에 따름).

$$
S=\tfrac12(C_a/C_0+G_a/G_0).
$$

C_a와 C_0는 후보 제어와 배터리 전력 저장을 하지 않는 기준 제어의 구역 전기비(화폐/동일 평가기간), G_a와 G_0는 각각 CO2 배출량(동일 물리 단위/동일 평가기간), S는 무차원, 낮을수록 유리. 두 분모 양수일 때 사용하며 예외를 별도로 처리한다. 건물 간 합과 시간 합의 경계를 유지한다. https://www.aicrowd.com/challenges/neurips-2022-citylearn-challenge

공개된 CityLearn 개발 가이드(Baselines, 버전 3.6.0으로 검색된 페이지)는 BAU 평가에 사용되는 환경 구성의 reset 시점 일치 확인 및 난수 고장(outage)에 대한 동일 조건 사용, 에피소드/틱 기준 BAU 결과 캐시, delta/ratio 제공을 설명한다. reset 이후 변경이 검출되지 않는다는 제한도 문서에 명시된다. **이것이 E102의 공유 기준판과 가장 직접적으로 유사한 현장용 벤치마크 설계 패턴**이다. 단, 해당 가이드의 최근 기능을 2022 대회 당시에도 동일하게 제공했다고 주장하지 않는다. https://www.citylearn.net/dev/guides/baselines.html

| 접근·한계 | 확인 결과 |
|---|---|
| 소프트웨어 | 공개 MIT 라이선스 저장소: https://github.com/citylearn-project/CityLearn |
| 실제 데이터 | 공식 카탈로그에서 2022 phase_1/phase_2/phase_3 각각 5/5/7 건물, 1시간 간격, 365일, CSV를 확인: https://www.citylearn.net/dev/guides/dataset_catalogue.html |
| 접근 조건 | 원래 대회 참가/제출은 AIcrowd 계정 및 starter kit 기반. 현재 공개 카탈로그 이용 가능성을 확인했지만 실제 다운로드·설치 실행은 하지 않았다. 원천 측정자료의 모든 재배포 조건 및 대회 기간 이후 비공개성 보장: not found. 코드 MIT를 데이터 재배포 허가로 확대하지 않는다. |
| 독립성 | 서로 다른 건물 분할은 있음. 같은 지역·연도에 따른 공통 환경, 배터리 정책 조합 및 기준판 원시 실행 ID에 대한 완전 격리 선언은 not found. 현재 공개된 분할을 새 비밀 시험으로 간주하지 않는다. |
| 권고 | phase_1 train, phase_2 calibration, phase_3 locked test로 활용할 수 있으나 신규 RNG 경로와 서로 겹치지 않는 baseline 및 candidate 설정을 추가로 생성하고, 각 에피소드의 모든 대비를 같은 그룹으로 관리. 공식 대회와 다른 E102용 분할임을 명시. |

표의 접근 근거: https://www.aicrowd.com/challenges/neurips-2022-citylearn-challenge ; https://www.citylearn.net/dev/guides/baselines.html ; https://www.citylearn.net/usage/rl_training.html

### 4.2 BOPTEST — 표준화한 공통 기준, 제어 입력/출력 및 비용 장부

David Blum, Javier Arroyo, Sen Huang, Ján Drgoňa, Filip Jorissen, Harald Taxt Walnum, Yan Chen, Kyle Benne, Draguna Vrabie, Michael Wetter, Lieve Helsen (2021), Building optimization testing framework (BOPTEST) for simulation-based benchmarking of control strategies in buildings, Journal of Building Performance Simulation, 14(5), 586–610. DOI: https://doi.org/10.1080/19401493.2021.1986574 ; LBNL 공식 기록: https://eta.lbl.gov/publications/building-optimization-testing

BOPTEST는 테스트 건물 에뮬레이터, REST API 및 공통 KPI를 제공한다. 논문 §4.3 사례는 내장 PI 제어와 여러 MPC 조합의 성능을 6개 시나리오에서 비교한다. 예측 horizon 12, 24, 48시간, 제어스텝 15, 30, 60분을 바꾼다. 논문은 모든 핵심 KPI의 보조자료 존재를 안내하지만 이번 조사에서 그 파일의 실제 행과 기준판 ID를 다운로드/감사하지 않았다. 이 결과에 공유 기준판 대리모형의 훈련/시험 분할이 포함된다는 증거: **not found**. https://www.tandfonline.com/doi/full/10.1080/19401493.2021.1986574 ; https://ibpsa.github.io/project1-boptest/index.html

BOPTEST v0.9.0 API의 현장적으로 중요한 부분:

| API/필드 | 단위 또는 역할 |
|---|---|
| GET /version, /name | 시험 버전 및 건물 에뮬레이터 |
| GET /measurements, /inputs | 센서/조작 이름, 단위, 범위 |
| PUT /initialize | 시작 시각 및 warmup 길이, 초; KPI 초기화 |
| PUT /scenario | 전기 요금 시나리오 constant/dynamic/highly_dynamic, 시험기간 설정 |
| GET /kpi | cost_tot: $/m² 또는 EUR/m², ener_tot: kWh/m², tdis_tot: K·h/zone, idis_tot: ppm·h/zone, time_rat: 무차원 |

근거: https://ibpsa.github.io/project1-boptest/docs-userguide/api.html

KPI의 예: HVAC 에너지 E와 온도 불쾌도 T_dis를 아래처럼 정의한다.

$$
E=\frac{\sum_i\int_{t_0}^{t_f}P_i(t)\,dt}{A},\qquad
T_{\rm dis}=\frac1{N_z}\sum_{z=1}^{N_z}\int_{t_0}^{t_f}
 \max(T_{\min,z}(t)-T_z(t),T_z(t)-T_{\max,z}(t),0)\,dt.
$$

P_i는 에너지 벡터의 전력(kW), t는 시간(h), A는 바닥면적(m²), E는 kWh/m². N_z는 구역 수, 온도 및 상하한은 K(온도차는 °C와 동일 크기), T_dis는 K·h/zone. API는 warmup 제외 기간의 KPI를 반환한다. 근거: https://github.com/NatLabRockies/boptest-service/blob/develop/boptest/docs/design/source/core_kpi.rst ; https://ibpsa.github.io/project1-boptest/docs-userguide/api.html

표준화된 시험도 버전 변경 시 다시 검증할 필요가 있다. 예를 들어 BOPTEST 공식 release notes의 singlezone_commercial_hydronic 변경에서 v0.7.1 대비 Peak Heat Day의 에너지 +3.26%, 일정요금 비용 +3.32%, Typical Heat Day의 에너지 +8.01%, 일정요금 비용 +16.6%를 보고했다. 분모는 해당 이전 버전의 같은 이름 KPI 값으로, 모델·제어·기간 변경이 함께 들어간 비교이다. 정책의 효과 수치 또는 새 버전의 오류율이 아니다. 이는 benchmark version 및 참조조건의 변경을 원장에 보존할 실무 근거다. https://github.com/ibpsa/project1-boptest/blob/master/releasenotes.md

접근: https://github.com/ibpsa/project1-boptest (소스, 예제, testcases); 라이선스는 변경된 BSD 3-clause에 개선사항 제출 관련 조항을 추가한 형태이며 여러 구성요소의 별도 라이선스를 포함한다. https://github.com/ibpsa/project1-boptest/blob/master/license.md ; 공개 API 및 로컬 실행을 위한 환경은 공식 가이드를 참조한다. 공개 서비스의 현재 계정/할당량/가동 상태를 실측하지 않았다: **not found**. 실제 제어기별 원시 실행 및 고충실도 실행결과의 완전 cold-start 데이터 파일: **not found**.

### 4.3 실무에서 만들 strict split의 형태

BOPTEST/CityLearn에서 재사용할 수 있는 것은 baseline 정의, 배포 시나리오, 고정 KPI, 실행 버전 및 분할 규칙이다. 두 플랫폼 모두 이번 검색으로 확인한 범위에서는 요구된 E102의 완성된 엄격 대리모형 학습 데이터는 아니다.

**공개 벤치마크를 활용한 추가 검증 설계(미실행):** CityLearn의 5/5/7 건물 공식 구분을 사용하되 각 phase에 새로운 정책 파라미터 조합 집합 B_i, A_i 및 seed 집합 R_i를 지정한다. (B_i∪A_i)∩(B_j∪A_j)=∅, R_i∩R_j=∅, building_i∩building_j=∅ (i≠j). 고장 시나리오/프로파일과 checkpoint 계보도 분리한다. 동일 블록에서는 모든 팔에 공통 외생 입력을 사용한다. 이후 한 phase의 기준판을 다른 phase에서 재사용하지 않는다. 코드와 실행 결과 공개 조건을 별도로 확인한다. 건물별 같은 날씨처럼 공통 외생 요인이 있으면 이를 별도 군집 또는 고정 조건으로 설명한다. 근거: https://www.aicrowd.com/challenges/neurips-2022-citylearn-challenge ; https://www.citylearn.net/dev/guides/baselines.html ; https://www.mathworks.com/help/stats/cvpartition.html

## 5. (e) 현장 검증 지표와 불합격 판정

### 5.1 계약할 지표

S는 시험 대비 집합, n은 대비 행 수, G는 독립 블록 수, i는 행, d_i는 실제 대비(비용/실행), d̂_i는 예측(같은 단위), e_i=d̂_i−d_i, [l_i,u_i]는 예측구간이다. 아래는 본 연구의 지표 정의이며, 산업용 문서에서 직접 명시한 공통 합격선이 아니다. 시험에서 그룹 크기가 다르면 §3.2와 같이 블록별 평균 또는 배포 후보 가중치를 먼저 적용한다. NIST의 테스트 문서화 및 예측/신뢰구간 구분을 근거로 한다. https://airc.nist.gov/airmf-resources/playbook/measure/ ; https://itl.nist.gov/div898/handbook/pmd/section1/pmd132.htm

$$
\begin{aligned}
SA_\delta&=\frac1n\sum_{i\in S}1[(\hat d_i>\delta)=(d_i>\delta)],\\
MAE&=\frac1n\sum_i|e_i|,\qquad RMSE=\sqrt{\frac1n\sum_i e_i^2},\\
Bias&=\frac1n\sum_i e_i,\\
C_{\rm row}&=\frac1n\sum_i1[l_i\le d_i\le u_i],\\
C_{\rm block}&=\frac1G\sum_g1[\text{block }g\text{의 모든 평가대비가 구간 안}],\\
W&=\frac1n\sum_i(u_i-l_i).
\end{aligned}
$$

SA 및 coverage는 0~1(표에는 %); MAE, RMSE, Bias, W는 비용/실행. δ=0이면 비용 개선 여부의 이진 부호 정확도이며 실제 0은 비개선으로 분류한다. 운영상 무시할 차이를 δ로 지정할 수 있다. 참 개선 사건만 분모로 하는 recall과 예측 개선 사건만 분모로 하는 precision을 추가 기록한다. 분모 0이면 NA. 안전상 중요한 지표는 악화 팔을 개선으로 잘못 추천한 횟수/예측 개선 수와 그 최악 손실이다. 평균 SA가 높은 것과 위험한 추천 오류율이 낮은 것은 다르다.

확률을 제공할 경우

$$
BS=\frac1n\sum_i(p_i-1[d_i>\delta])^2,\quad
\widehat{\operatorname{freq}}_B=
\frac{\sum_{i\in B}1[d_i>\delta]}{|B|}.
$$

p_i는 개선확률, BS는 무차원 Brier 점수, B는 사전 정의한 확률 구간의 행 집합. 평균 p와 실제 빈도를 비교하고 각 구간에서 블록 수와 층별 분모를 표시한다. 이 보고서의 실행 예는 점예측과 예측구간 보정만 비교하며 확률모형의 Brier 검증은 **not found**. 이론 근거는 이미 일반 보고서 §6에 기록되어 있다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E102/webgpt.md

**예측구간과 평균 CI의 구분:** NIST/SEMATECH e-Handbook의 Prediction 절은 신규 단일 관측의 예측구간과 평균 함수의 신뢰구간, 미래 모집단의 일부를 포함하는 허용구간을 구분한다. 본 보고서에서 개별 기준판 대비의 구간 coverage를 평균효과 CI로 대체하지 않는다. https://itl.nist.gov/div898/handbook/pmd/section1/pmd132.htm

### 5.2 보정 절차 및 paired test

독립 calibration 블록마다 최대 절대잔차 q_g=max_a |d_ga−d̂_ga|를 계산한다. G_c개 보정 블록에서 α를 설정하고 k=ceil((G_c+1)(1−α))번째 순서통계량 q를 선택한다(k>G_c이면 무한대로 처리). 예측구간은 [d̂−q,d̂+q]. 그룹 전체에 대한 명목 보정 방식이다. 이는 일반 보고서 §6의 그룹 보정 아이디어를 새로운 제어 사례에 적용한 것이며, 서로 다른 시나리오와 팔 조합으로 이동할 때 교환가능성을 주장하지 않는다. 실제 엄격 시험에서 coverage와 구간 폭을 측정한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E102/webgpt.md ; https://itl.nist.gov/div898/handbook/pmd/section1/pmd132.htm

두 모델 A,B의 독립 시험 블록마다 평균 손실 차이 Δ_g=(1/K_g)Σ_a(ℓ_B,ga−ℓ_A,ga)를 계산한다. 같은 블록의 두 모델을 항상 함께 보존하며 bootstrap은 블록 전체를 추출한다. 사전 고정 시나리오 층의 독립 블록을 각각 복원 추출하면 그 고정 조건에 대한 불확실성을 구할 수 있다. 이때 시나리오 모집단 자체에 대한 CI나 학습자료의 변화에 의한 불확실성은 포함하지 않는다. 대응 분석의 실무 참고: https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/power-and-sample-size/how-to/hypothesis-tests/power-and-sample-size-for-paired-t/perform-the-analysis/enter-your-data/

### 5.3 승인 기준 제안

| 관문 | 불합격 또는 보류 |
|---|---|
| 데이터 무결성 | 금지한 key 겹침 1건 이상, 미래 특징 사용, 분모/버전 상이, 누락 원장 등은 평가 무효 |
| 수치 대리모형 | 같은 strict test에서 기준 예측기 대비 사전 최소 MAE 개선 및 최대 허용오차 미충족 |
| 방향/선별 | 방향 정확도 또는 실질 개선 탐지율이 현재 점수법보다 낫다는 불확실성 근거 부족; 잘못된 추천의 비용 위험이 허용값 초과 |
| 보정 | 목표 배포 조건에서 coverage가 낮거나 필요한 구간 폭이 과도. 시나리오 이동 시 보정의 경험적 유효성 재점검 |
| 고장/안전 | 필수 위험층에 시험 데이터 부족 또는 해당 층의 제약 위반, 원인·실행 가능 레버 구별 실패 |
| 승격 | 새로운 독립 full simulation이 현재 정책 대비 비용·정시율·품질·법규 제약을 만족하지 못함 |
| 운영 후 | 입력/정책/시뮬레이터 버전 이동, 오류 발생, 성능 하락 시 fallback 또는 재검증 |

정량 승인값은 사전에 운영 주체가 정해야 하며 공유 기준판 대리모형에 대한 산업 공통 합격점은 **not found**. 위 관문은 NASA M&S 43 및 NIST Measure의 프로젝트 적용안이다. https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf ; https://airc.nist.gov/airmf-resources/airmf/5-sec-core/

## 6. 실제 실행한 별도 재현 비교 — 단순 배터리 제어, 완전 신규 기준판과 조합

기존 E102 일반 조사에서 이미 재고 (s,S) 실험 및 GLS를 수행했으므로, 이번에는 CityLearn의 실무 배터리 제어/BAU 비교 개념에서 착안해 **독립적으로 작성한 합성 배터리 시뮬레이터**를 사용했다. 공식 CityLearn 건물 데이터나 엔진, BOPTEST는 실행하지 않았다. 따라서 아래 수치는 공개 벤치마크 성능이 아니라 본 보고서의 재현 가능한 작은 시험이다. 실제 벤더 성능 데이터: **not found**. 모델 개념 참고: https://www.aicrowd.com/challenges/neurips-2022-citylearn-challenge ; https://www.citylearn.net/dev/guides/baselines.html

### 6.1 물리·장부 및 분할 계약 (가정)

시점 t는 1시간 단위, H=96시간. net load n_t는 소비−PV (kWh/시간스텝), p_t는 가격($/kWh), e_t는 저장량(kWh), c_t와 d_t는 충방전 에너지(kWh/스텝)이다. 충·방전 효율 η=0.95, 저장 용량 5 kWh, 최대 1.5 kWh/스텝. 정책 a=(lo,hi)는 현재 가격의 충전/방전 문턱($/kWh). p≤lo이면 충전, p≥hi이면 방전하고 역송은 하지 않는다. PV 잉여는 수익으로 계산하지 않는다. 다음은 실험의 가정이며 실제 배터리 보증조건/요금 범위가 아니다.

$$
e_{t+1}=e_t+\eta c_t-d_t/\eta,\quad 0\le e_t\le5,
\quad Y(a)=\sum_{t=0}^{95}[p_t\max(0,n_t+c_t-d_t)+0.045(c_t+d_t)].
$$

Y의 단위는 $/96h episode; 0.045는 합성 순환비용($/kWh). 초기 저장량 0이고 종료 잔존 에너지의 보상은 0(동일 기간 장부). 이 경계 때문에 단기 최적 정책이 장기간 최적이라는 주장을 하지 않는다. 같은 블록의 모든 팔은 동일 합성 demand/PV/price 경로를 사용한다. 대리모형은 명목 수요계수 s, 양 정책의 설정만 보고 미래 가격·수요와 실제 기준 비용을 보지 않는다.

| split | 시나리오 s | seed 범위(포함) | baseline 조합 (lo,hi) | candidate 조합 | 독립 블록/원시 실행/대비 |
|---|---|---|---|---|---|
| Train | 0.8,1.0,1.2 | 100–171 | (.12,.29),(.16,.34) | (.10,.25),(.14,.28),(.18,.32),(.20,.36) | 72 / 360 / 288 |
| Calibration | 0.9,1.1 | 1000–1047 | (.13,.30) | (.11,.27),(.17,.33),(.19,.35) | 48 / 192 / 144 |
| Test | 0.85,1.15 | 2000–2047 | (.15,.31) | (.12,.26),(.16,.29),(.21,.37) | 48 / 192 / 144 |

모든 시나리오 값, seed, 전체 baseline 및 candidate 정책 조합의 교집합을 검사한다. 동일 파라미터 구성요소 값은 일부 반복되므로 완전히 새로운 **전체 조합** 검증이지 모든 요소 수준 신규 검증은 아니다. 평가 분포는 두 시험 시나리오 동일 가중치, 각 24블록, 블록당 3후보 균등이며 실제 공장 분포가 아니다.

M0는 훈련 대비 평균만 예측하는 기준 예측기. M1은 원시 실행의 cost를 수요 및 정책 파라미터의 2차 특징으로 ridge 회귀한 후 기준−후보로 차감한다. λ=1(정규화된 특징, 절편 제외)로 지정했으며 calibration/test에서 선택하지 않는다. λ가 최적이라는 주장 없음. 훈련에서 원시 실행을 중복하지 않는다. 이번 예에서는 모든 그룹의 원시 실행 수가 같아 그룹 가중치가 동일하다. 공분산의 관찰 및 paired 평가를 수행하지만 ridge 적합에 full GLS 가중을 사용하지 않으므로 GLS의 우월성을 검증하는 시험이 아니다.

### 6.2 실행 가능한 코드

Python, NumPy 2.3.5에서 실제 실행한 코드. 경로별 합성 원시 실행과 대비를 생성하고 split 교집합을 검사한다. 원본 데이터 다운로드가 필요 없으며 이 문서 자체가 재현 명세다. 공개 라이브러리 접근: https://numpy.org/ ; CityLearn의 원래 자료를 사용하지 않으므로 해당 데이터의 실측값과 섞지 않는다.

~~~python
import numpy as np
from math import ceil
# scenario = nominal demand multiplier; arm = (charge threshold, discharge threshold)
parts=[([.8,1.,1.2],100,[(.12,.29),(.16,.34)],[(.10,.25),(.14,.28),(.18,.32),(.20,.36)]),
       ([.9,1.1],1000,[(.13,.30)],[(.11,.27),(.17,.33),(.19,.35)]),
       ([.85,1.15],2000,[(.15,.31)],[(.12,.26),(.16,.29),(.21,.37)])]
N=24; T=96
for k in (0,):
    assert sum(len(p[k]) for p in parts)==len(set(sum([p[k] for p in parts],[])))
assert sum(len(p[2]+p[3]) for p in parts)==len(set(sum([p[2]+p[3] for p in parts],[])))
seeds=[set(range(o,o+N*len(ss))) for ss,o,_,_ in parts]
assert all(not seeds[i]&seeds[j] for i in range(3) for j in range(i))

def inputs(s,seed):
    rng=np.random.default_rng(seed); h=np.arange(T)%24
    demand=np.maximum(0,s*(1.4+1.2*((h>=17)&(h<22)))+rng.normal(0,.35,T))
    pv=np.maximum(0,1.7*np.sin(np.pi*(h-6)/12))*rng.uniform(.4,1.1,T)
    price=np.maximum(.04,np.where((h>=17)&(h<22),.34,np.where(h<6,.13,.21))+rng.normal(0,.045,T))
    return demand-pv,price

def sim(a,net,price):
    lo,hi=a; e=0.; cost=0.
    for n,p in zip(net,price):
        c=d=0.
        if p<=lo: c=min(1.5,(5-e)/.95)
        elif p>=hi: d=min(1.5,e*.95,max(n,0))
        e+=.95*c-d/.95
        cost+=p*max(0,n+c-d)+.045*(c+d)
    return cost

def phi(s,a):
    x=(a[0]-.15)/.05; y=(a[1]-.30)/.05; z=(s-1)/.2
    return np.array([1,z,z*z,x,y,x*x,y*y,x*y,x*z,y*z])

def make(spec):
    ss,o,bs,aa=spec; X=[]; D=[]; rawX=[]; rawY=[]; cases=[]
    for i,s in enumerate(ss):
        for j in range(N):
            seed=o+i*N+j; net,p=inputs(s,seed); b=bs[j%len(bs)]; cb=sim(b,net,p)
            cs=np.array([sim(a,net,p) for a in aa]); f=phi(s,b); fa=np.array([phi(s,a) for a in aa])
            X.append(f-fa); D.append(cb-cs); rawX.append(np.vstack([f,fa])); rawY.append(np.r_[cb,cs]); cases.append((s,seed,b,cb,cs))
    return tuple(map(np.array,(X,D,rawX,rawY))),cases
(A,_),(C,_),(H,cases)=map(make,parts)
X,Y,R,S=A; XC,YC,_,_=C; XT,YT,_,_=H
# equal weights by block (same number of runs per block in training)
F=R.reshape(-1,R.shape[-1]); lam=1.; P=np.eye(F.shape[1]); P[0,0]=0
beta=np.linalg.solve(F.T@F+lam*P,F.T@S.ravel())
M={'mean':(np.full_like(YC,Y.mean()),np.full_like(YT,Y.mean())), 'raw_ridge':(XC@beta,XT@beta)}
for name,(pc,pt) in M.items():
    err=YT-pt; g=np.max(abs(YC-pc),axis=1); k=ceil((len(g)+1)*.9); q=np.sort(g)[k-1]; hit=abs(err)<=q
    print(name,'SA',np.mean((pt>0)==(YT>0)),'MAE',np.mean(abs(err)),'RMSE',np.sqrt(np.mean(err**2)),'bias pred-truth',-err.mean(),'q',q,'row',hit.mean(),'group',hit.all(1).mean(),'width',2*q,'case',pt[0])
    print('scenarios',[(np.mean((pt[i:i+N]>0)==(YT[i:i+N]>0)),np.mean(abs(err[i:i+N]))) for i in (0,N)])
print('numpy',np.__version__,'counts',Y.shape,YC.shape,YT.shape,'train mean',Y.mean(),'positive',sum(YT.ravel()>0),'case',cases[0],'true',YT[0]); print('train residual corr',np.corrcoef((Y-X@beta).T))
# paired independent-block bootstrap, fixed test scenario strata
rng=np.random.default_rng(8801); idx=np.concatenate([rng.integers(0,N,(9999,N)),rng.integers(N,2*N,(9999,N))],axis=1)
a=M['mean'][1]; b=M['raw_ridge'][1]
for v in [((b>0)==(YT>0)).astype(float)-((a>0)==(YT>0)).astype(float),abs(YT-b)-abs(YT-a)]:
    print('difference',v.mean(),np.quantile(v.mean(1)[idx].mean(1),[.025,.975]))
~~~

### 6.3 실제 출력과 해석

훈련 대비 평균 −0.39975966 $/episode, 시험에서 개선 양수 19/144, 비개선 125/144. 표는 위 코드에서 실제 나온 값을 반올림한 것이다. q는 G_c=48 보정 블록의 k=ceil(49×0.9)=45번째 그룹 최대 절대오차. 점예측과 구간의 보정은 개별 새 실행의 D에 대한 것이고 평균 기대효과 자체의 검증이 아니다.

| 모델 | 시험 부호 정확도 | MAE $/96h | RMSE $/96h | Bias $/96h | q $/96h |
|---|---:|---:|---:|---:|---:|
| M0 훈련 평균 | 86.806% (125/144) | 0.80097 | 1.09472 | +0.54481 | 1.63508 |
| M1 원시 run ridge | 78.472% (113/144) | 0.30984 | 0.40544 | +0.10872 | 1.21559 |

| 모델 | 명목 90% 구간의 행 포함률 | 그룹 전체 포함률 | 구간 폭 $/96h |
|---|---:|---:|---:|
| M0 | 78.472% (113/144) | 35.417% (17/48) | 3.27015 |
| M1 | 99.306% (143/144) | 97.917% (47/48) | 2.43117 |

훈련 대비 잔차의 후보별 상관행렬(72개 훈련 블록, 열 순서는 train 후보 목록):

~~~text
1.00000 0.75868 0.47271 0.33672
0.75868 1.00000 0.58819 0.40580
0.47271 0.58819 1.00000 0.54876
0.33672 0.40580 0.54876 1.00000
~~~

최소 0.33672, 최대 0.75868(비대각, 무차원). 훈련 기준판 정책이 두 종류이고 시나리오가 섞여 있으므로 이 수치는 순수 기준판 재사용 분산 성분만을 분리한 추정은 아니다. 실제 TAKT의 공분산 범위로 해석할 수 없다.

| 시험 시나리오 | 모델 | SA (72대비, 24블록) | MAE $/96h |
|---|---|---:|---:|
| s=0.85 | M0 | 86.111% | 0.79495 |
| s=0.85 | M1 | 77.778% | 0.29028 |
| s=1.15 | M0 | 87.500% | 0.80699 |
| s=1.15 | M1 | 79.167% | 0.32940 |

대응 블록 bootstrap 결과(9,999회, RNG 8801, 두 고정 scenario 내 각각 24개 블록 복원추출):

| 지표 차이 M1−M0 | 점 추정 | 95% percentile 구간 |
|---|---:|---:|
| SA 차이 (%p) | −8.333 | [−16.667,+1.389] |
| MAE 차이 ($/96h) | −0.49114 | [−0.56024,−0.40964] |

이는 같은 시험 모집단의 모델 차이에 대한 조건부 불확실성이다. 시나리오 자체가 임의 추출된 전체 산업 모집단이 아니며, 학습 샘플 및 하이퍼파라미터 선택의 불확실성도 반영하지 않는다. bootstrap 회수는 독립 기준판 수가 아니다.

### 6.4 처음 보는 기준판 사례

s=0.85, seed=2000, 신규 baseline=(0.15,0.31), 실제 기준 비용 23.411246 $/96h. 모든 아래 후보 전체 조합 역시 train/calibration에 없다.

| 후보 (lo,hi), $/kWh | 실제 비용 $/96h | 실제 D $/96h | M0 예측 | M1 예측 |
|---|---:|---:|---:|---:|
| (.12,.26) | 23.985063 | −0.573817 | −0.399760 | −0.414137 |
| (.16,.29) | 23.236753 | +0.174493 | −0.399760 | +0.152849 |
| (.21,.37) | 25.712303 | −2.301057 | −0.399760 | −2.205511 |

두 번째 후보는 M1이 개선 부호를 맞혔으나 M1의 보정구간은 약 [−1.06274,+1.36844] $/96h로 0을 포함한다. 이 사례에서 적중하였더라도 확증적인 개선 판정은 아니다. M0는 전체 시험에서 다수 비개선 부호를 맞히는 전략으로 높은 SA를 얻었다. M1은 오차의 크기를 감소시켰으나 SA를 낮추었다. 따라서 "정책 선택 정확도를 개선했다"는 주장에는 **불합격/보류**이다. 90% 그룹 구간 포함률은 이 특정 시험에서는 목표를 상회하였으나 다른 정책 조합/시나리오로 전이되는 보장은 없다. 구간 폭의 업무상 허용한계가 지정되지 않았으므로 구간 합격까지 주장하지 않는다.

이 실험의 결과를 반증하거나 제한하는 조건은 다음과 같다. 신규 Job에서 같은 추정량의 ΔMAE 구간이 개선을 지지하지 않으면 수치 보조 용도 주장도 철회한다. strict test에서 방향 적중이나 비용 위험이 현 정책 기준을 개선하지 못하면 후보 순위 자동화로 승격하지 않는다. 새로운 기준판과 팔의 제약을 평가하지 않았으므로 원래 정책 실제 효과에 대한 승인도 불가하다. 실제 프로젝트와 같은 기계 설비·물류 장부에서의 외적 검증: **not found**. NASA 검증 영역 원칙과 NIST 운영 위험 평가의 적용이다. https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf ; https://airc.nist.gov/airmf-resources/airmf/5-sec-core/

## 7. 실무와 학술 검증 사이의 간극 및 TAKT 운영 절차

현장 벤더는 반복 Job, 평균 정밀도, 최적화 및 비교 보고서의 자동화 기능을 제공한다. 학술적으로 필요한 새로운 그룹의 표본 밖 일반화, 공유 기준판에 의한 대비 공분산, 모집단 가중, 신규 조합의 외삽과 보정 문제는 해당 기능을 켜는 것만으로 해결되지 않는다. 반대로 정교한 모형을 도입해도 §6처럼 비용오차가 줄면서 방향 정확도는 낮아질 수 있다. 소프트웨어 기능을 증거로 사용하되 결과의 독립성과 사용 목적별 판정은 프로젝트가 직접 수행한다. https://www.anylogic.help/anylogic/experiments/parameter-variation.html ; https://www.mathworks.com/help/stats/cvpartition.html ; https://airc.nist.gov/airmf-resources/airmf/5-sec-core/

제안하는 운영 흐름:

1. 기준판과 후보 원시 실행에 안정적 ID와 상태/외생 입력 계보를 붙이고 기존 대비의 공유 관계를 추출한다. 실험 실행 수와 독립 블록 수를 따로 보고한다.
2. 고정된 simulator/ledger version 및 현재 정책을 명시하고, 사용 목적별로 T1~T4 시험과 희귀층 T5를 등록한다. 고장·운영상태/판별 목표 모집단, 후보 가중치, 비용/정시율/해결 제약을 정한다.
3. 예측 시점 특징과 금지 특징을 검사하고, 훈련 그룹에 대해서만 전처리·튜닝한다. 단순 평균, 현행 점수 및 수치 응답표면을 비교한다. 후보를 선택하는 시간까지 측정한다.
4. 새 기준판·새 시드·새 판·새 조합을 쓰는 별도 Job으로 봉인 시험을 실행한다. SAS/Minitab 방식의 대응/동시 판정과 블록별 손실 차이, 구간 보정을 출력한다.
5. 결과 카드에는 분모, 실패·누락 수, 적용 범위, 원시 실행/대비/독립 그룹 수, 기준 모델 성능과 paired 차이 CI를 표시한다. 결론 미확정과 불합격을 지식베이스에 별도로 기록한다.
6. 선별에 성공한 정책만 새 고충실도 실행으로 판정하고, 위험층 및 생산 KPI에 맞는 독립 승인 후 적용한다. 운영 환경이나 장부 버전이 바뀌면 사용 범위를 축소 또는 재검증한다.

이는 본 보고서의 권장 운영 순서이며 규제기관이 그대로 요구한 절차는 아니다. 관련 근거: https://docs.flexsim.com/en/24.2/GettingData/AdvancedDataGathering/RunningJobs/RunningJobs.html ; https://www.iso.org/standard/81860.html ; https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf ; https://airc.nist.gov/airmf-resources/playbook/measure/

### 7.1 지식베이스의 한 주장에 붙일 검증 기록 예시

아래는 실제 §6 결과의 예시 record이며 TAKT의 평가 결과는 아니다.

~~~yaml
claim_id: E102-practice-battery-raw-ridge
use: offline_numerical_screening_only
decision_info: nominal_demand_and_policy_thresholds
future_baseline_cost_available: false
reference: synthetic_96h_battery_simulator_in_this_report
units: USD_per_96h_episode
direction: higher_D_is_better
population: fixed_scenario_0.85_and_1.15_equal_weight
independent_unit: exogenous_seed_baseline_block
train: {blocks: 72, runs: 360, contrasts: 288}
calibration: {blocks: 48, runs: 192, contrasts: 144}
test: {blocks: 48, runs: 192, contrasts: 144, scenarios: 2}
test_positive_contrasts: 19
forbidden_overlap: zero_scenario_seed_full_arm_combination
baseline: training_mean
model: raw_run_ridge
sign_accuracy: 0.7847222
baseline_sign_accuracy: 0.8680556
paired_delta_sign_accuracy_pp: -8.3333
paired_delta_sign_accuracy_CI95_pp: [-16.6667, 1.3889]
MAE: 0.3098363
baseline_MAE: 0.8009733
paired_delta_MAE_CI95: [-0.5602391, -0.4096435]
nominal_coverage: 0.90
group_coverage: 0.9791667
row_coverage: 0.9930556
interval_width: 2.4311738
uncertainty_scope: fixed_models_fixed_test_scenarios_paired_block_bootstrap
population_weights_for_real_factory: not_found
external_validation: not_found
direction_promotion: inconclusive_or_fail
automatic_control_promotion: not_approved
~~~

이 record에 실제 프로젝트의 source code hash, split manifest hash, KPI 버전, 물리/경제적 제약, failure count, 접근 조건, 사용 모드, 독립 판정자 정보를 더한다. 이 스키마는 NASA M&S 40/43 및 NIST Measure 2.1의 기록 취지와 ISO/IEC 5259의 데이터 품질 취지를 실무적으로 구현하는 제안이다. https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf ; https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ ; https://www.iso.org/standard/81860.html

## 8. 최종 근거표 — 이 시각으로 우리 사례에서 바꾸는 것

| 변경/권고 | 근거 출처 (전문 미확인/조건부 사항은 본문 참조) |
|---|---|
| 대리모형의 사용 목적·검증영역·승격 조건을 먼저 등록하고 full simulator 검증과 실공장 검증 분리 | NASA, 2024, NASA-STD-7009B M&S 40/43 및 E.3.4: https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf ; ASME V&V 40: https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices |
| 판/팔/반복/기준판/대비를 별도 원장으로 만들고 CRN의 반복 스트림을 보존 | VDI 3633-1: https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals ; FlexSim: https://docs.flexsim.com/en/19.2/GettingData/AdvancedDataGathering/KeyConceptsExperiments/KeyConceptsExperiments.html ; https://docs.flexsim.com/en/22.0/Reference/Tools/Experimenter/Experimenter.html |
| 그룹·시나리오·팔 조합의 홀드아웃을 목적별 Job으로 나누고 connected component와 금지 key를 검증 | MATLAB cvpartition R2023b/R2025a: https://www.mathworks.com/help/stats/cvpartition.html ; NIST Measure 2.1, 2.3: https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ |
| 공분산을 원시 실행/블록에서 추정하고 공통 대조군 다중 비교에 적용 | SAS PROC MIXED: https://service.sas.com/csm/en/when-can-i-omit-the-repeated-effect-preceding-the-slash-in-the-repeated?id=kb_article_view&sysparm_article=KB0057022 ; Minitab mixed-model comparisons: https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/using-fitted-models/how-to/comparisons/methods-and-formulas/comparisons-with-a-control/ |
| 반복수는 10–30을 만능 규칙으로 삼지 말고 파일럿 대응차 및 최소 의미 효과로 정함 | Greenwood, 2025, FlexSim Primer ch.18: https://www.flexsim.com/wp-content/uploads/2025/03/FlexSim-Software-Primer_5th-ed.pdf ; Minitab: https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/power-and-sample-size/how-to/hypothesis-tests/power-and-sample-size-for-paired-t/before-you-start/example/ |
| 희귀 고장의 시험 비중과 실제 배포 비중을 구별하고 상태/KPI 단위·분모를 고정 | ISO/IEC 5259-2: https://www.iso.org/standard/81860.html ; ISO 22400-2: https://www.iso.org/standard/54497.html ; SEMI E10: https://www.semi.org/en/Standards/CTR_031244 ; NIST: https://airc.nist.gov/airmf-resources/playbook/measure/ |
| 공개 시험 재료는 CityLearn 건물 분할·공통 BAU 및 BOPTEST 제어 benchmark를 활용하되 strict 조합 분할을 새로 생성 | CityLearn 공식 규칙: https://www.aicrowd.com/challenges/neurips-2022-citylearn-challenge ; https://www.citylearn.net/dev/guides/baselines.html ; Blum et al., 2021, Journal of Building Performance Simulation: https://doi.org/10.1080/19401493.2021.1986574 ; BOPTEST API: https://ibpsa.github.io/project1-boptest/docs-userguide/api.html |
| 부호·MAE·예측구간 coverage와 폭·위험 오류의 각각에 승인 계약을 부여 | NIST/SEMATECH e-Handbook: https://itl.nist.gov/div898/handbook/pmd/section1/pmd132.htm ; 본문 §6의 재현 결과 (합성 데이터, 산업 수치 아님) |
| 선별 대리모형의 결과가 실제 자동 승격 증거를 대신하지 않게 함; 독립 검증 및 버전 변경 재시험 | VDI 3633-12: https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-3633-blatt-12-simulation-von-logistik-materialfluss-und-produktionssystemen-simulation-und-optimierung ; Siemens/TMS 사례: https://resources.sw.siemens.com/en-GB/case-study-tms-tecnomatix/ ; BOPTEST release notes: https://github.com/ibpsa/project1-boptest/blob/master/releasenotes.md ; NIST: https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ |
| E102 전용 공개 strict benchmark와 범용 산업 합격선은 not found로 기록; 실무 승인값은 별도 결정 | NASA 프로젝트별 acceptance criteria: https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf ; NIST 자발적 Playbook: https://www.nist.gov/itl/ai-risk-management-framework/nist-ai-rmf-playbook |
