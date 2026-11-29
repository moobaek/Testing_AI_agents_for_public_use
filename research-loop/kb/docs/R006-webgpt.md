---
id: R006-webgpt
question_id: R006
domain: requirements-engineering
source: webgpt
title: 인수 기준과 예제로 명세하기
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #6 — 요구사항과 인수 기준 및 실행 사례를 별도 노드로 연결해 무엇을 만족해야 하는지 명확히 한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R006 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# R006 연구 보고서 — 예제 기반 명세(Specification by Example)와 Gherkin으로 검증 가능한 인수 기준을 만드는 방법

조사일: 2026-11-29  
대상: 요청·결정·설계 조각·체크리스트·코드·시험·채택 판정을 지식 그래프로 관리하는 소규모 AI 에이전트 개발 조직.

## 0. 결론과 조사 범위

**권고: 요구사항의 일반 규칙과 구체적 예제를 분리해서 저장하고, 규칙에서 도출한 검증 의무를 먼저 확정한 뒤 Gherkin을 생성하라. Gherkin의 실행 성공 자체를 채택 조건으로 삼지 말라.**

좋은 인수 기준은 구현물이 이해관계자의 요구를 충족했는지 판단할 수 있는 조건이다. 예제는 그러한 조건이 특정 상황에서 어떤 결과를 요구하는지 보여 준다. BDD의 협업·발견·명세화·자동화 절차에서 예제는 중요한 매개체이지만 Gherkin은 그중 하나의 표현 형식이다. ISTQB는 규칙 중심 형식과 시나리오 중심 형식을 모두 인정한다. 출처: https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf (4.5.2–4.5.3); https://cucumber.io/docs/bdd/

실증 연구의 핵심은 다음과 같다. 예제 표를 추가한 요구사항은 학생 대상 연구에서 이해를 개선했지만, Gherkin과 Fit 표를 직접 비교한 실험에서는 작성 시간 차이는 관찰되었어도 명세 정확도 및 구현 정확도의 우위는 통계적으로 확인되지 않았다. BDD 실무자 설문은 의사소통의 이점과 동시에 중복·유지보수 문제를 보고했다. 출처: https://doi.org/10.1016/j.infsof.2008.01.007 ; https://link.springer.com/chapter/10.1007/978-3-319-91602-6_7 ; https://doi.org/10.1109/SANER.2018.8330207

본 시스템에 적용할 핵심 산출물은 다음과 같다(연구자의 설계 제안).

- 요구사항 버전, 인수 기준 버전, 검증 의무, 구체 시나리오, 독립적인 판정 근거, 시험 결과, 최종 채택을 별도 개체로 보존한다.
- 정상/경계/실패/반례를 필수 탐색 범주로 삼되 적용 불가 여부를 명시한다. 단순히 각 범주마다 한 건씩 기계적으로 작성하는 것으로 끝내지 않는다.
- 의무 집합을 명세화 이전에 정하고 이를 분모로 삼는다. 작성된 시나리오 개수나 글자 수를 완전성의 대리 지표로 쓰지 않는다.
- 사람이 모든 단계에 참여하지 않는 대신 에이전트별 권한과 독립 검토를 구분하고, 불확실성은 질문 노드로 보존한다. 최종 인간 채택은 시험 통과와 별개의 사건이다.
- 동일 시나리오에서 코드, 테스트, 기대 결과가 동시에 생성되더라도 서로 맞는다는 사실만으로 요구 충족이 입증되지 않는다.

### 0.1 조사 방법과 근거 분류

제시된 Cucumber Gherkin Reference, O'Reilly의 Adzic 저서 항목, IREB 다운로드 센터를 직접 확인하고, 공식 문서·출판사 원문·대학 저장소 저자 원고·표준을 대상으로 일반 웹 검색을 수행했다. 검색어는 specification by example / Gherkin / Fit tables / acceptance criteria / requirements comprehension / empirical BDD / defect detection / maintenance / duplication / test oracle / SHACL / OSLC 등의 조합이다. Deep Research는 사용하지 않았다. 이는 서술적 문헌 조사이지 PRISMA 방식의 전수 체계적 리뷰가 아니다.

| 분류 | 이 보고서에서의 뜻 |
|---|---|
| 확립(정의/규범) | 공식 문법·용어·표준에 명시된 내용. 효과를 입증한 실험이라는 의미는 아님 |
| 실증(직접) | 해당 방법 자체를 조사·비교한 실험, 사례 조사 또는 설문. 설계에 따른 한계 표시 |
| 실증(인접) | Fit, 상태 기반 시험, 속성 기반 시험 등 관련 방법. Gherkin의 직접 효과로 전이하지 않음 |
| 실무 관행 | 방법 창안자·공식 사용 지침·경험 보고. 인과효과는 별도 검증 필요 |
| 논쟁/불확실 | 우월성이 입증되지 않았거나 다른 결과·조건·해석이 존재함 |
| 프로젝트 제안 | 본 과제에 맞춘 계약, 수식, 예시, 정책. 기존 표준의 규범으로 오인하지 말 것 |
| not found | 본 검색에서 해당 근거 또는 검증 가능한 수치를 확보하지 못함. 존재하지 않는다는 뜻은 아님 |

가정: 사용자가 설명한 개발 관리 시스템을 대상으로 하며, 실제 코드·현재 온톨로지·기존 채택 정책을 감사한 결과가 아니다. 예시의 URI, ID, 오류 코드, 수치 및 테스트 결과는 모두 가상이다. 사람은 최종 채택권자이고 AI의 중간 제안은 승인된 사실과 구별된다. 아래 계약은 기존 TBox/RBox/ABox 구조에 적용할 제안이며 실제 저장소 스키마 변경을 요청하거나 수행하지 않는다. 규제상 인수·안전 인증을 대체하는 방법도 아니다.

## 1. 정의와 방법: 규칙, 예제, 실행을 구분

### 1.1 요구공학 용어

IREB CPRE Online Glossary의 Acceptance criteria 중 첫 번째 정의는 “The criteria that a work product must satisfy to be accepted by the stakeholders.”이다. 한국어로 이해관계자가 작업 산출물을 인수하기 위해 충족되어야 하는 기준이다. 애자일의 경우 백로그 항목 구현이 수용되기 위해 만족할 조건에 해당한다. 출처: IREB, https://cpre.ireb.org/en/downloads-and-resources/glossary ; 자료 접근점 https://cpre.ireb.org/en/downloads-and-resources/downloads .

ISTQB Foundation Level Syllabus v4.0.1(2024-09-15), §4.5.2, 4.5.3은 인수 기준의 목적을 범위 정의, 합의, 긍정·부정 상황 설명, 인수 시험의 기반, 계획·추정 지원으로 설명한다. 기준은 시나리오 또는 규칙 중심으로 작성할 수 있으며 모호하지 않으면 다른 형식도 사용할 수 있다. 출처: https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf .

| 용어(권고 번역) | 의미와 구분 | 근거 URL |
|---|---|---|
| Requirement, 요구사항 | 필요한 능력·성질 또는 충족 조건을 명시하는 개체. 원래의 대화 발화와 동일하지 않음 | https://cpre.ireb.org/en/downloads-and-resources/glossary |
| Acceptance criterion, 인수 기준(AC) | 산출물의 수용 여부를 판단하는 조건. 본 프로젝트에서는 일반 규칙으로도 별도 저장 | https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf |
| Acceptance test, 인수 시험 | 요구 충족을 판단하기 위해 실행하거나 수동 평가하는 시험 | https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf |
| Scenario, 시나리오 | Gherkin에서는 업무 규칙을 보여 주는 구체적 예제이며 단계들의 순서로 기술 | https://cucumber.io/docs/gherkin/reference/ |
| Test oracle, 시험 판정 근거 | 입력에 대한 관측 행위가 올바른지 구별하는 기준 또는 방법 | https://discovery.ucl.ac.uk/id/eprint/1471263/ |
| Step definition, 단계 정의 | Gherkin 단계 텍스트를 실행 코드에 연결하는 함수/메서드 및 표현식 | https://cucumber.io/docs/cucumber/step-definitions/ |
| Verification / Validation, 검증 / 타당성 확인 | 명시 요구 충족 여부 / 사용자의 필요 충족 여부의 구별 | https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf (§1.1) |
| Adoption verdict, 채택 판정 | 프로젝트 고유 개념: 검증 근거와 남은 위험을 검토해 특정 변경 버전을 채택하는 의사결정. 테스트 결과와 다른 노드 | 본 과제의 제안; 비교: https://cpre.ireb.org/en/downloads-and-resources/glossary |

인수 기준과 시나리오는 도구에 따라 동일 문서에 표현될 수 있다. 본 프로젝트에서 둘을 분리하는 이유는 일반 규칙의 적용 범위를 명확히 하고 여러 시나리오와 역추적할 수 있도록 하기 위해서다. 이는 IREB나 Cucumber가 특정 RDF 클래스 구성을 요구한다는 뜻이 아니다.

### 1.2 Specification by Example(SbE), ATDD, BDD

Gojko Adzic, 2011, *Specification by Example: How Successful Teams Deliver the Right Software*, Manning Publications, ISBN 9781617290084. 출판사 설명과 공개 목차에서 협업을 통해 요구·시험을 명세하고 이를 지속 검증하는 접근과 50건 이상의 사례 자료를 확인했다. 목차상 핵심 과정은 목표에서 범위를 도출하기, 협력 명세, 예제로 설명, 명세 정제, 명세를 바꾸지 않고 검증 자동화, 빈번한 검증, 문서 체계 진화이다. 사례의 수는 방법 효과의 통제실험 수가 아니다. 출처: https://www.oreilly.com/library/view/specification-by-example/9781617290084/ ; https://www.manning.com/books/specification-by-example?experiment=C ; 공개 저자 본문(3장) https://livebook.manning.com/book/specification-by-example/chapter-3/1 .

ATDD(Acceptance Test-Driven Development)는 구현 전에 여러 역할이 인수 시험을 도출하는 시험 우선 접근이다. BDD(Behaviour-Driven Development)는 협업하여 예제로 행동을 발견하고, 명세화하고, 실행 가능한 시험으로 연결하는 개발 방법이다. Cucumber는 BDD 실천을 Discovery(발견), Formulation(명세화), Automation(자동화)으로 구분한다. Gherkin 파일만 생성하거나 구현 후 시험을 작성한다고 해서 이 의미의 BDD가 성립하지 않는다. 출처: ISTQB §4.5.3 https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf ; Cucumber https://cucumber.io/docs/bdd/ ; https://cucumber.io/docs/bdd/myths/ .

| 단계 | 기존 BDD 관행 | 우리 시스템의 제안 |
|---|---|---|
| Discovery | 역할 간 구체 사례 탐색, 규칙 및 질문 발굴 | 발화의 출처·의도·범위·반례·미결정 사항을 그래프에 저장 |
| Formulation | 이해 가능한 구조화된 명세 작성 | 규칙과 검증 의무를 고정하고 구체 Gherkin 및 기대값을 버전으로 생성 |
| Automation | 실행 코드에 연결하고 구현으로 시험을 통과 | 독립 판정 근거와 시험 결과를 연결; 코드 버전·환경 고정 |
| Review/adoption | 팀·이해관계자의 검토와 피드백 | 기계적 검증 + 독립 검토 + 최종 인간 채택; 이 마지막 분리는 프로젝트 고유 정책 |

관행 근거: https://cucumber.io/docs/bdd/ ; https://cucumber.io/docs/bdd/example-mapping/ .

### 1.3 Gherkin 공식 문법과 의미

공식 Cucumber Gherkin Reference(웹 문서, 접속일 기준): https://cucumber.io/docs/gherkin/reference/ .

| 키워드 | 공식 의미의 요약 |
|---|---|
| Feature | 관련 시나리오를 그룹화하는 기능 설명 |
| Rule | 여러 예제가 설명하는 하나의 업무 규칙; Gherkin 6에서 도입 |
| Example / Scenario | 서로 동의어이며 하나의 규칙을 구체화하는 단계들의 목록 |
| Given | 사건 이전의 초기 맥락·알려진 상태·전제 |
| When | 사용자 또는 외부 시스템 등에서 발생하는 사건/행위 |
| Then | 기대되는 결과; 단계 정의가 실제 관측과 기대를 비교하도록 작성 |
| And / But | 같은 의미 유형의 단계들을 자연스럽게 연결 |
| Background | 해당 Feature 또는 Rule에 공통인 초기 단계; 각 시나리오 실행 전에 적용 |
| Scenario Outline / Scenario Template | 값만 바뀌는 시나리오의 템플릿 |
| Examples / Scenarios | 헤더와 데이터 행; 각 데이터 행으로 Outline이 한 번씩 실행됨 |
| Tags | 시나리오 등의 분류·실행 선택 등에 사용되는 @ 표기 |
| Data Table / Doc String | 단계에 전달되는 표·여러 줄 텍스트 인자 |

공식 문서의 권장 사항은 예제당 3–5개 단계이지 문법상 필수 단계 수 또는 완전성 기준이 아니다. Given/When/Then의 의미와 달리 Cucumber가 단계 정의를 찾을 때는 키워드 자체를 구별하지 않고 단계 텍스트를 매칭한다. 따라서 Gherkin 텍스트 매칭은 런타임의 단계 바인딩 용도이고, 요구사항과 코드·시험의 의미 연결은 고유 URI/ID 및 명시적 그래프 관계로 관리해야 한다. 출처: https://cucumber.io/docs/gherkin/reference/ ; https://cucumber.io/docs/cucumber/step-definitions/ .

공식 문서에서는 Then 결과를 사용자 또는 외부 시스템이 관측할 수 있는 출력(예: 보고서, UI, 메시지)으로 기술하고 구현 세부는 숨기도록 권고한다. 다만 우리 시스템에서 감사 조회 API나 공개된 그래프 조회 결과 자체가 기능 계약이면 그 출력은 관측 결과가 될 수 있다. 내부 테이블 명칭, CSS 셀렉터, 함수명 등은 그것 자체가 계약인 특별한 경우가 아니라면 단계 정의/테스트 어댑터로 숨긴다. 출처: https://cucumber.io/docs/gherkin/reference/ ; https://cucumber.io/docs/bdd/better-gherkin/ .

### 1.4 의미를 정형화하는 수식(프로젝트 제안, Gherkin 공식 의미론은 아님)

시스템 상태 공간 S, 입력/사건 공간 E, 관측 가능한 결과 공간 Y를 정의한다. s∈S는 초기 상태, e∈E는 사건, y∈Y는 응답·상태 조회·이벤트를 포함하는 관측 결과이며, 시스템의 한 실행에서 얻는 결과를 y=M(s,e)로 쓴다. 비결정적 시스템이면 실행 조건 θ(시드, 환경, 스케줄 등)를 포함하여 y=M(s,e;θ)로 확장한다.

인수 기준 a를 적용 범위 D_a⊆S×E, 사전 조건 P_a(s,e), 기대 조건 Q_a(s,e,y)로 나타내면, 규칙의 의도는 다음과 같다.

$$
\forall (s,e)\in D_a:\ P_a(s,e)\Rightarrow Q_a(s,e,M(s,e)).
$$

시나리오 i는 구체적인 입력 (s_i,e_i)와 명시한 기대 판정 함수 O_i(y)∈{true,false}로 표현한다.

$$
\operatorname{Pass}_i =
\mathbf 1[P_a(s_i,e_i)\land O_i(M(s_i,e_i))].
$$

실제 구현에서는 전제 불충족 또는 관측 불가능한 상황을 단순 false와 분리하여 ERROR/UNKNOWN/BLOCKED로 기록한다. 위 수식은 실행 및 관측이 정상이고 해당 전제를 만족하는 경우의 개념적 이진 판정이다. Q는 일반 규칙이며 O_i는 구체 시나리오의 판정 근거(오라클)이다. 유한한 모든 예제의 통과는 일반 전칭 명제를 증명하지 않는다. 인수 시험의 한계와 오라클 문제의 근거: https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf (§1.3); Barr et al., 2015, https://discovery.ucl.ac.uk/id/eprint/1471263/ .

## 2. 실증 근거: 효과를 어디까지 주장할 수 있는가

### 2.1 직접 비교 및 인접 실험

| 연구(저자/연도/venue) | 설계와 표본 | 관찰 결과 | 한계 및 판정 | 원문 URL |
|---|---|---|---|---|
| Filippo Ricca, Marco Torchiano, Massimiliano Di Penta, Mariano Ceccato, Paolo Tonella (2009), *Using acceptance tests as a support for clarifying requirements: A series of experiments*, Information and Software Technology 51(2), 270–283 | 두 대학에서 도서관 시스템의 텍스트 요구만 제공하는 조건과 Fit 예제 표를 추가한 조건 비교; 각 15명, 총 30명 학생 | 올바른 이해의 오즈가 평균 약 4배; 이해 과제에 통계적으로 유의한 추가 노력은 확인하지 못함 | 인접 실증; Gherkin이 아닌 Fit. 이해 시간이지 표 작성·장기 유지 비용이 아님 | https://doi.org/10.1016/j.infsof.2008.01.007 ; https://profs.scienze.univr.it/~ceccato/papers/2009/ist2009.html ; 저자 논문 사본 https://www.academia.edu/19900372/Using_acceptance_tests_as_a_support_for_clarifying_requirements_A_series_of_experiments |
| Ernani César dos Santos, Patrícia Vilain (2018), *Automated Acceptance Tests as Software Requirements: An Experiment to Compare the Applicability of Fit Tables and Gherkin Language*, XP 2018, LNBIP 314, 104–119 | 컴퓨터과학 학부생 18명, 인사 관리 Java 프로그램 요구사항; Fit/Gherkin 작성 및 교차 구현 | 작성시간 평균 Fit 64분, Gherkin 40분(p=0.0291; 부정확 명세 제외 p=0.0334); 정확한 명세 Fit 17/18 대 Gherkin 13/18(p=0.1774); 정확한 구현 Fit 13/18 대 Gherkin 10/18(p=0.4887) | 직접 실험; 소표본, 반복 과제를 독립으로 취급, 시간 자기기록, 오류 명세 교체 후 구현. 작성시간 차이 외에 우월성 입증 실패 | https://link.springer.com/chapter/10.1007/978-3-319-91602-6_7 |
| Jianwei Shi, Jonas Mönnich, Jil Klünder, Kurt Schneider (2024), *Organizing Graphical User Interface tests from behavior-driven development as videos to obtain stakeholders' feedback*, Journal of Software: Evolution and Process 36(12), e2721 | 22명, Gherkin만 제공한 조건 대 Gherkin과 GUI 시연 영상 등을 제공한 조건 | 영상 등을 추가한 쪽에서 요구와 행동 불일치를 더 잘 찾아내는 경향 | 직접 관련 실증; 영상은 실험에서 수동 제작, 연결 그래프도 함께 제공. 실제 운영 결함 감소율 아님. 전체 효과 크기·p값: not found(확인 가능 본문에서 정확히 재검증 못함) | https://doi.org/10.1002/smr.2721 ; https://onlinelibrary.wiley.com/doi/full/10.1002/smr.2721 ; https://research.uni-hannover.de/en/publications/organizing-graphical-user-interface-tests-from-behaviordriven-dev/ |
| Abdullah Alshammari (2025), *On the use of user interface specific domain Gherkin in behaviour driven development*, University of Glasgow PhD thesis | 3개 사례 및 통제 실험; 업무 도메인 Gherkin 대 UI 도메인 Gherkin | 비소프트웨어 실무자는 UI 도메인 Gherkin을 문서화하기 유의하게 더 쉬워했고 이해도는 근소하게 더 쉬운 경향; 소프트웨어 실무자도 근소한 경향 | 반대 조건의 증거. UI가 요구의 핵심인 경우 높은 추상화가 항상 최선은 아님. 표본수·효과량·정확 p값 not found(학위논문 PDF 다운로드 제한, 초록 확인) | https://theses.gla.ac.uk/85190/ |
| Dillan Wyatt Sears, Konstantinos Tsilionis, Yves Wautelet (2025), *Improving Behavior-Driven Development Scenarios: Empirical Evaluation of a Quality Assessment Framework*, PROFES 2025, 303–318 | QABAGE 프레임워크 미사용/사용 시나리오 분석과 반구조화 인터뷰 | 필수성 및 완전성 개선 시사, 단일성(복합 기능 분해) 적용 어려움 | 직접 관련 실증; 효과량·표본 수 not found(출판 원문 PDF 접근 거부, 대학 출판 레코드 초록 확인) | https://doi.org/10.1007/978-3-032-12089-2_19 ; https://research.tue.nl/en/publications/improving-behavior-driven-development-scenarios-empirical-evaluat/ |

Ricca 연구의 오즈비를 해석할 때 p_1을 Fit 조건의 정답 확률, p_0를 텍스트만의 정답 확률이라 하면 정의는 다음과 같다.

$$
OR=\frac{p_1/(1-p_1)}{p_0/(1-p_0)}.
$$

OR≈4는 정답률이 4배라는 의미가 아니다. 예를 들어 가상으로 p_0=0.5이면 OR=4일 때 p_1=0.8이다. 해당 논문의 원자료를 이용해 독립적으로 재추정한 것이 아니며 예시는 수식 설명용이다. 출처: https://doi.org/10.1016/j.infsof.2008.01.007 ; 저자 논문 사본 https://www.academia.edu/19900372/Using_acceptance_tests_as_a_support_for_clarifying_requirements_A_series_of_experiments .

dos Santos와 Vilain 연구에서는 작성 시간의 단순 상대 차이가 (64−40)/64=0.375, 즉 약 37.5%이다(보고된 평균으로 본 보고서에서 계산). 동일 참가자의 여러 과제를 독립 관측치로 취급한 분석이므로 군집 효과를 무시할 수 있는지 불확실하다. Fit보다 우수하다는 명제는 두 정확도 결과에서 성립하지 않았다. 오히려 관측 비율은 Fit이 높지만, 표본이 작고 p값은 우월성 증거가 아니다. 유의하지 않음은 동등성 입증도 아니다. 특히 연구자는 잘못 작성된 인수 시험을 올바른 시험으로 바꾸어 구현 단계에 제공했다. 그러므로 부실 명세가 그대로 다음 에이전트에게 전달될 때의 실패율을 이 연구로 추정할 수 없다. 출처: https://link.springer.com/chapter/10.1007/978-3-319-91602-6_7 (4.5, 5.1–5.3, 6절).

이 직접 비교 연구가 본 프로젝트에서 중요한 이유는 약한 에이전트에게 Gherkin 문법만 제공해 정확도를 보장할 수 없다는 점이다. 작성이 쉬운 형식과 타당한 요구를 전달하는 형식은 별개의 평가 대상이어야 한다.

### 2.2 실무자 조사: 협업과 유지보수의 양면성

Leonard Peter Binamungu, Suzanne Embury, Nikolaos Konstantinou (2018), *Maintaining Behaviour Driven Development Specifications: Challenges and Opportunities*, IEEE SANER 2018, 175–184. 26개국 75명 BDD 실무자를 조사했다. 아래 수치는 저자 원고 Table II 및 §IV-D의 응답 비율이며, 서로 배타적인 선택지가 아니므로 합이 100%일 필요가 없다. 정확한 모집단 효과가 아닌 자기보고 응답이다. 출처: https://doi.org/10.1109/SANER.2018.8330207 ; 저자 최종 승인 원고 https://pure.manchester.ac.uk/ws/portalfiles/portal/181992545/SANER2018BinamunguKonstantinouEmbury.pdf .

| 응답 항목 | 보고 비율 |
|---|---:|
| 도메인 용어로 이해하기 쉬운 명세 | 67% |
| 이해관계자 간 소통 개선 | 61% |
| 명세 실행으로 문제 행위를 드러낼 수 있음 | 52% |
| 유지보수 개발자가 코드 의도를 이해하기 쉬움 | 50% |
| 기존 개발 방식 변화가 어려움 | 51% |
| 이점 정량화가 어려움 | 35% |
| 학습 곡선이 가파름 | 28% |
| 팀 생산성이 낮아질 수 있음 | 20% |
| 중복 때문에 확장/변경이 어려움 | 61% |
| 중복 때문에 실행 시간이 증가할 수 있음 | 49% |
| 중복 때문에 이해가 어려워짐 | 43% |
| 중복 탐지·관리 수작업 | 40% |
| 중복 탐지·관리를 포기 | 17% |

위 표의 마지막 항목은 모든 산업팀의 포기율이 아니다. 해당 응답자들이 명세 중복의 관리 방법에 대해 응답한 결과다. 논문에는 표면의 예제가 읽기 쉬워도 그 아래 실행 코드가 이해하기 어려워져 BDD 자체를 중단한 사례와, 과도한 중복 제거가 업무 의도를 바꿀 수 있다는 응답이 있다. 출처: 동일 논문 §IV–V, https://pure.manchester.ac.uk/ws/portalfiles/portal/181992545/SANER2018BinamunguKonstantinouEmbury.pdf .

Binamungu, Embury, Konstantinou (2020), *Characterising the Quality of Behaviour Driven Development Specifications*, XP 2020, LNBIP 383, 87–102. 129명 열람, 56명 응답. 네 원칙의 각 문항은 55, 54, 55, 56명의 응답을 얻었고, 각 원칙에서 찬반 의사를 분명히 밝힌 응답자 중 최소 75%가 찬성했다. 제안한 원칙은 단계 재사용/보존, 도메인 어휘의 일관성, 불필요한 기술 어휘의 제거, 적절한 추상화의 보존이다. 응답자들은 재사용보다 명료성과 가독성을 우선할 수 있다고 강조했다. 표본은 편의 표본이며 실제 결함 감소를 측정하지 않았다. 출처: https://link.springer.com/chapter/10.1007/978-3-030-49392-9_6 (§4.2–4.4, 결론).

Binamungu (2020), *Detecting and Correcting Duplication in Behaviour Driven Development Specifications*, University of Manchester PhD thesis. 3개 오픈소스 시스템에서 실행 경로를 이용한 중복 검출을 평가했다. 텍스트가 달라도 같은 행위를 수행할 수 있으며, 추적 경로 비교가 연구의 다른 비교 방법보다 좋은 정밀도와 재현율을 기록했다는 결과다. 정확 수치 not found(학위논문 초록 확인). 이 결과는 그래프 기반 중복 후보 탐지의 방향을 지지하지만, 실행 경로가 같다는 이유만으로 업무 규칙이 동일하다고 결론 내리면 안 된다. 출처: https://research.manchester.ac.uk/en/studentTheses/detecting-and-correcting-duplication-in-behaviour-driven-developm/ .

Leonard Peter Binamungu, Salome Maro (2023), *Behaviour driven development: A systematic mapping study*, Journal of Systems and Software 203, 111749. 2006–2021년의 연구 166편을 매핑했다. 산업 현장의 근거와 BDD 명세·과정 측정 지표가 부족하다는 결과를 보고했다. 이는 모든 연구가 무효라는 뜻이 아니라 장기간의 비용/결함 성과에 대해 일반화할 근거가 부족하다는 뜻이다. 출처: https://doi.org/10.1016/j.jss.2023.111749 ; https://www.sciencedirect.com/science/article/pii/S0164121223001449 (출판사 검색 색인의 초록·결론 확인, 전체 열람은 403).

### 2.3 결함 발견, 유지 비용의 증거 공백

| 질문 | 확인된 근거 | 직접적인 효과 추정 가능 여부 |
|---|---|---|
| 요구 이해가 나아지는가? | Fit 표 비교 실험에서 이해 오즈 개선 | 예제 표에 대해서는 조건부 가능; Gherkin 전체에 대한 일률 수치 not found |
| Gherkin이 다른 예제 표기보다 좋은가? | XP 2018 직접 비교; 작성시간 차이, 정확도 우위 불확실 | 특정 학생 실험에서 시간 차이만 확인 |
| 협업이 나아지는가? | SANER 2018 자기보고 61% | 조직별 인과 효과, 실제 협업 시간 감소량 not found |
| 결함을 더 발견하는가? | SANER 응답자의 인식, GUI 영상+Gherkin 비교에서 불일치 발견 경향 | Gherkin 단독 도입 전후 실제 결함 검출·유출 결함률의 신뢰할 수 있는 일반화 수치 not found |
| 유지 비용이 줄어드는가? | 중복, 변경, 속도, 취약한 단계에 관한 실무 보고 | 통제된 장기 인력시간/금액 절감률 not found |
| 사람 1명 + AI 다수에서 효과가 재현되는가? | 본 조사에서 해당 조건과 동일한 통제 연구 미확인 | not found |
| BDD/Gherkin의 최적 시나리오 수/규칙 | Cucumber 단계 수 권장 및 시험 기술 | 규칙당 보편적 최적 사례 수 not found |

근거 URL: https://doi.org/10.1016/j.infsof.2008.01.007 ; https://link.springer.com/chapter/10.1007/978-3-319-91602-6_7 ; https://doi.org/10.1109/SANER.2018.8330207 ; https://doi.org/10.1002/smr.2721 ; https://doi.org/10.1016/j.jss.2023.111749 ; https://cucumber.io/docs/gherkin/reference/ .

주의: TDD 연구의 단위 시험 효과나 다른 시험 방법의 결함 감소율을 Gherkin 효과라고 인용하지 않는다. 작성시간, 이해, 구현 정확성, 실제 결함 검출, 운영 결함률, 유지비는 다른 종속 변수이다. 통제 실험이 부족한 항목은 임의 숫자로 채우지 않는다.

## 3. 정상·경계·실패·반례를 고르는 방법

### 3.1 먼저 예제 지도(Example Mapping)를 만들기

Matt Wynne(2015), Cucumber, *Introducing Example Mapping*은 스토리(노랑), 규칙(파랑), 예제(초록), 질문(빨강)으로 대화를 구조화한다. 결과를 모르는 상황은 기대 결과를 만들어내지 말고 질문으로 남긴다. 저자의 25분 권고는 소규모의 잘 이해된 스토리에 대한 경험적 운영 지침이지 검증된 시간 상한이 아니다. 출처: https://cucumber.io/blog/bdd/example-mapping-introduction/ ; https://cucumber.io/docs/bdd/example-mapping/ .

우리의 그래프 번역: Request/Requirement는 노랑, AcceptanceCriterion은 파랑, Scenario는 초록, OpenQuestion 및 Assumption은 빨강에 대응한다. 단, 별도로 Decision과 CaseObligation을 추가한다. 이유는 규칙이 확정되지 않은 상태에서 예제를 만들거나 예제 수를 늘려 누락이 없는 것처럼 보이는 문제를 막기 위해서다.

권고 워크플로:

1. 대화 원문을 불변의 Request에 보존하고 목적·주체·대상·제약·비범위를 추출한다. 원문이 단정하지 않은 내용은 추측이 아니라 Assumption 또는 OpenQuestion에 기록한다.
2. 이해관계자가 수용할 규칙을 후보로 작성한다. 각 규칙의 출처(원문 또는 결정), 적용 범위, 관측 채널을 기록한다.
3. 규칙의 입력 공간·상태·권한·시간·예외를 분석해 검증 의무 목록을 작성한다. 테스트 방법과 적용 불가 근거도 기록한다.
4. 각 의무의 구체값과 기대 관측을 만든다. 정책이 미결정인 행은 기대 결과를 채우지 말고 질문을 생성한다.
5. 서로 다른 역할이 입력·기대값·규칙 간 일관성을 검토한 다음, 기준 버전을 고정하고 Gherkin을 렌더링한다.
6. 자동화가 가능한 경우 검증 어댑터를 구현한다. 새 기능이 아직 없을 때는 의도한 이유로 실패하는지 확인한다. 이미 구현된 기능은 역사적 증거가 없다고 RED 단계를 꾸며내지 않는다. 결함 변형 등으로 검출력을 점검한다.
7. 실제 결과와 근거를 그래프에 연결하고 변경 후 영향받은 규칙·사례를 재검증한다.

근거: https://cucumber.io/docs/bdd/ ; https://cucumber.io/docs/bdd/example-mapping/ ; https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf (§4.2, 4.5); https://discovery.ucl.ac.uk/id/eprint/1471263/ . 상세 저장 방식은 프로젝트 제안.

### 3.2 사례 선택의 기술

ISTQB CTFL v4.0.1 §4.2, 4.4, 4.5는 동등 분할, 경곗값, 결정표, 상태 전이, 경험 기반·협업 기반 시험 설계를 설명한다. 예제 분류와 구체적인 적용은 다음과 같이 제안한다. 출처: https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf ; https://astqb.org/4-2-black-box-test-techniques/ .

| 범주 | 선택 규칙 | 개발 관리 시스템 예 |
|---|---|---|
| 정상(normal) | 성공하는 동등 분할의 대표값; 업무 목표가 실제 달성되는 경우 | 독립 검토와 시험 근거가 있는 변경에 최종 채택 요청 |
| 경계(boundary) | 정렬 가능한 영역의 끝점 및 이웃; 수치뿐 아니라 상태·개수·시간 경계 | 필수 근거 2건 중 1/2/3건(3건이 유효하다는 뜻은 아님; 집합으로 확인), 허용 마감시간 직전/동일/직후 |
| 실패(failure) | 잘못된 입력, 전제 불충족, 의존 서비스 실패; 오류와 비변경을 함께 확인 | 근거 없음, 권한 없음, 잘못된 ID, 검증 저장소 조회 실패 |
| 반례(counterexample) | 그럴듯하지만 잘못된 일반 규칙 또는 구현을 반박하는 구체 상황 | 시험은 모두 통과했으나 변경 작성자가 승인하려는 경우; 같은 제목이지만 다른 요구 ID |
| 전이(sequence) | 허용 및 금지 상태 전이, 재시도, 순서 차이 | 채택 이후 코드가 변경되면 기존 근거가 새 버전을 증명하지 못함 |
| 교호작용(interaction) | 다중 조건의 결정표와 위험 기반 조합 | 독립 승인자라도 시험 버전이 오래되거나 근거가 누락된 경우 |

동등 분할은 동일 방식으로 처리될 것으로 기대하는 입력 클래스에 대해 대표값을 선택한다. 그 기대가 잘못되면 분할을 추가로 세분해야 한다. 경곗값 분석(BVA)에서 2-value는 경계와 인접 분할의 가장 가까운 이웃, 3-value는 경계와 양쪽 이웃을 포함한다. 실수 영역에서 이웃은 정밀도·허용오차 또는 이산화 정책을 먼저 정의해야 한다. 결정표의 적용 가능한 열(각 조건 조합)과 상태 전이 시험은 수치 경계만으로 찾을 수 없는 누락을 보완한다. 출처: ISTQB CTFL v4.0.1 §4.2.1–4.2.4, https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf .

### 3.3 검증 의무와 분모

ISTQB의 커버리지 정의를 집합 형태로 옮기면 다음과 같다(표기와 집합 중복 제거는 본 보고서의 표현).

$$
C_{\mathrm{EP}}=\frac{|E_{\mathrm{covered}}|}{|E_{\mathrm{identified}}|}\times100\%,\quad
C_{\mathrm{BVA}}=\frac{|B_{\mathrm{exercised}}|}{|B_{\mathrm{identified}}|}\times100\%.
$$

E_identified는 식별한 적용 가능 동등 분할의 집합, E_covered는 실행해 확인한 분할. B_identified는 선택한 BVA(2-value 또는 3-value)의 전체 고유 경계 항목 집합, B_exercised는 시험한 항목. 단위는 개수 및 %, 분모 0이면 N/A(분할을 탐색하지 않은 상태면 UNKNOWN). 이는 코드 분기 커버리지와 다르며 입력 분할 자체의 완전성을 보장하지 않는다. 출처: https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf (§4.2.1–4.2.2).

조건이 많다면 NIST SP 800-142, Richard Kuhn, Raghu Kacker, Yu Lei (2010), *Practical Combinatorial Testing*의 t-way 조합 시험을 참고할 수 있다. t는 동시에 고려하는 입력 인자 수다. 각 인자의 가능한 값·제약을 명시하고 적용 가능한 t개 인자의 값 조합을 포함하도록 시험을 선택한다. 2-way는 모든 유효한 쌍을 다루지만 3개 이상 조건의 교호작용을 보장하지 않는다. 우리 정책의 핵심 거부 조건은 조합 축소 전에 우선 포함한다. 출처: https://csrc.nist.gov/pubs/sp/800/142/final ; https://doi.org/10.6028/NIST.SP.800-142 .

제안: 사례를 단순 생성하는 것보다 각 CaseObligation이 어떤 규칙 분기/경계/위험을 검증하는지 명시한다. 유효 조합이 아니면 불가능성 근거를 남긴다. 검증 의무 자체가 미확정이면 100% 커버리지라는 표기를 금지한다.

### 3.4 기대 결과를 관측 가능한 형태로 바꾸는 템플릿

다음은 프로젝트 제안이다. Gherkin의 공식 문법에 맞춰 렌더링할 수 있는 구조를 정의하는 것이지 Gherkin 공식 요구 필드가 아니다.

| 필드 | 의미 | 좋은 값의 예 |
|---|---|---|
| criterionRef | 승인/후보 인수 기준 버전 URI | ac:AC-01-v1 |
| obligationRef | 시험이 만족할 검증 의무 URI | ob:SELF-APPROVAL |
| actorRef | 사건 실행 주체의 고유 ID 및 역할 | agent:A, change-author |
| given | 초기 상태 및 고정된 관련 객체 버전 | change:C7-v2, status=pending |
| when | 사건 하나와 입력의 값·단위 | request adoption of change:C7-v2 |
| expectedObservation | 관측 지점, 데이터 경로, 비교식, 기대값 | Adoption API response code=SELF_APPROVAL |
| forbiddenEffect | 발생하면 안 되는 관측 가능한 결과 | 변경의 adoption status가 adopted로 바뀌지 않음 |
| oracleRef | 기대값의 근거 규칙/결정/독립 계산식 | rule:AC-01-v1, decision:D1 |
| fixtureRef | 재현 가능한 환경·초기 데이터 버전 | fixture:approval-fixture-v1 |
| scope & risk | 해당 의무가 다루는 범위 및 중요도 | identity; critical |
| verificationMethod | 자동 시험/수동 검토/분석 등 | API acceptance test |

정량 허용오차를 예로 들면 실제 값 m, 기대값 m_0, 절대 오차 허용치 ε_abs, 상대 오차 허용치 ε_rel을 사전에 정의하고(동일 물리 단위 및 상대 오차 무차원):

$$
|m-m_0|\le \max(\epsilon_{\rm abs},\epsilon_{\rm rel}|m_0|).
$$

이 수식은 예시적인 판정 정책이지 보편 표준이 아니다. 성능, 통계적 시험, 부동소수점 오차는 해당 목적에 맞게 별도 정의한다. m_0=0에서 상대 오차만 사용하면 실용적이지 않을 수 있어 절대 오차를 별도로 명시할 수 있다. 기준 없는 “빠르게”, “정상적으로”, “일치한다”, “충분히”는 미결정 상태로 남긴다. 수치 한도는 에이전트가 임의 설정하지 않는다. 근거: 오라클의 필요성 https://discovery.ucl.ac.uk/id/eprint/1471263/ ; 관측 결과 https://cucumber.io/docs/gherkin/reference/ .

## 4. 실패 양상과 반대 증거

### 4.1 실행 가능한 문장과 타당한 명세는 다르다

다음 두 문장은 구문상 실행 가능하지만 업무 조건이 없다.

~~~gherkin
Scenario: 변경을 확인한다
  Given 변경이 준비되어 있다
  When 에이전트가 확인한다
  Then 정상적으로 처리된다
~~~

무엇이 준비이고 누가 확인하며 어떤 관측이 성공인지 알 수 없다. 단계 정의에서 true를 반환하게 만들면 테스트 러너가 통과를 보고할 수 있어도 요구를 증명하지 않는다. 이는 본 보고서의 반례로, 실제 프로젝트에서 이 코드가 발생했다는 주장이 아니다. Cucumber의 Then은 관측 결과 비교를 권고하며 오라클 자체의 정확성은 별도의 문제다. 출처: https://cucumber.io/docs/gherkin/reference/ ; https://discovery.ucl.ac.uk/id/eprint/1471263/ .

### 4.2 주요 실패 표

| 실패 | 징후 | 대응책(프로젝트 제안) | 근거 |
|---|---|---|---|
| 예제 과적합 | 특정 ID, 이름, 수량에 대해서만 정답 반환 | 일반 술어 보존, 다른 ID·값, 생성 시험, 변이 시험 | https://research.chalmers.se/en/publication/237427 ; https://doi.org/10.1109/TSE.2010.62 |
| 모든 사례를 열거했다고 착각 | 전부 PASS라며 입력 공간 전체의 보장을 주장 | 의무·분할·위험 분모, 미식별 위험·범위 공개 | https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf (§1.3, 4.2) |
| 취약한 단계(brittle steps) | 클릭 순서, DB 컬럼, UI 셀렉터 변경 때마다 많은 사례 수정 | 업무 의미의 선언형 단계 및 안정적 API; UI 자체 요구는 별도 | https://cucumber.io/docs/bdd/better-gherkin/ ; https://doi.org/10.1109/SANER.2018.8330207 |
| 중복·상충 | 문장은 달라도 동일 행위를 검사하거나, 동일 입력에 상이한 기대값 | 규칙·의무·의미 ID·실행 경로를 함께 비교하고 사람/독립 리뷰로 결정 | https://research.manchester.ac.uk/en/studentTheses/detecting-and-correcting-duplication-in-behaviour-driven-developm/ ; https://link.springer.com/chapter/10.1007/978-3-030-49392-9_6 |
| 과도한 공통화 | 파라미터와 조건 분기가 많은 만능 단계; 다른 요구의 문맥이 사라짐 | 가독성과 업무 의미 우선; 도메인 개체별 단계 구성 | https://cucumber.io/docs/gherkin/step-organization/ ; https://link.springer.com/chapter/10.1007/978-3-030-49392-9_6 |
| 숨은 전제 | 이전 시나리오 결과, 현재 시각, 특정 실행 순서에 의존 | 시나리오별 독립 초기 상태, 명시적 시계·환경·버전 | https://cucumber.io/docs/gherkin/reference/ ; https://cucumber.io/docs/cucumber/state/ |
| 요구와 실행이 동시에 틀림 | 구현 에이전트가 만든 실제 출력으로 기대값도 다시 생성 | 기준 버전 고정, 별도 오라클 작성자/검토자, 변경은 재결정 | https://discovery.ucl.ac.uk/id/eprint/1471263/ ; https://cucumber.io/docs/bdd/myths/ |
| 거짓 합의 | 하나의 에이전트가 발견·명세·테스트·채택을 모두 선언 | 역할 구분 및 인간 최종 채택; 질문 노드 보존 | https://cucumber.io/docs/bdd/ ; https://cucumber.io/docs/bdd/example-mapping/ ; https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final (AC-5) |
| 형식상 연결 | 동일 제목이나 키워드가 있으면 추적 링크가 있다고 인정 | 버전 URI와 명시적 관계, 그래프 경로 검사 | https://www.w3.org/TR/sparql11-query/ ; https://docs.oasis-open-projects.org/oslc-op/qm/v2.1/os/quality-management-vocab.html |
| 생활 문서의 드리프트 | 실행 결과가 다른 커밋인데 현재 문서에 PASS 표시 | 내용 해시·코드 SHA·데이터 스냅샷·환경 묶음 및 stale 판정 | https://www.w3.org/TR/prov-o/ ; https://cucumber.io/docs/bdd/ |

Cucumber 공식 단계 조직 지침은 실제 필요한 단계만 만들고 개념별로 구성하도록 권고한다. 그러나 UI 도메인 Gherkin이 일부 참가자에게 문서화하기 더 쉬웠다는 Glasgow 학위논문의 결과처럼, 기술 어휘 제거는 절대 규칙이 아니다. 최종 사용자가 확인할 UI 동작 자체가 요구이면 관측 가능한 UI 요소를 기술할 수 있다. 개발 관리 시스템의 UI라면 상태의 의미·표시 값·접근성·상호작용은 제품 계약이고, DOM 구현 위치는 일반적으로 그렇지 않다. 근거: https://cucumber.io/docs/gherkin/step-organization/ ; https://theses.gla.ac.uk/85190/ .

### 4.3 예제 과적합에 대한 수학적 반례와 보완 시험

가상 규칙 y=f(x)=2x가 모든 정수 x에 대해 성립해야 한다고 하자. 두 사례 x=1,2에 대해서만 올바른 값을 반환하는 잘못된 구현 g는 다음과 같다.

$$
g(x)=2x+(x-1)(x-2).
$$

x=1,2에서는 g=f이지만 x=3에서는 f(3)=6, g(3)=8이다. 따라서 제한된 예제를 모두 만족하는 구현이 일반 규칙까지 만족한다는 논리적 함의가 없다. 이는 자체 구성한 반례다.

보완:
- 속성 기반 시험(property-based testing): 모든 생성 입력에서 불변 조건/관계를 검사한다. Koen Claessen, John Hughes (2000), *QuickCheck: a lightweight tool for random testing of Haskell programs*, ACM ICFP, 268–279. 사용자 정의 입력 생성기와 속성 시험 접근을 제공한다. 생성한 유한 입력에서 통과해도 증명은 아니다. 출처: https://research.chalmers.se/en/publication/237427 .
- 변이 시험(mutation testing): 의도적으로 결함을 도입한 구현을 사례가 검출하는지 확인한다. Yue Jia, Mark Harman (2011), *An Analysis and Survey of the Development of Mutation Testing*, IEEE Transactions on Software Engineering 37(5), 649–678. 출처: https://doi.org/10.1109/TSE.2010.62 .
- 독립 판정 근거: 구현 출력만 참조하지 않고 규칙·모델·관계·전문가 판단에 따라 기대값을 생성한다. Earl T. Barr, Mark Harman, Phil McMinn, Muzammil Shahbaz, Shin Yoo (2015), *The Oracle Problem in Software Testing: A Survey*, IEEE TSE 41(5), 507–525. 출처: https://doi.org/10.1109/TSE.2014.2372785 ; https://discovery.ucl.ac.uk/id/eprint/1471263/ .

실무적으로 원본 정상 실행이 확인된 경우에 한해 변이 검출력을 다음과 같이 정의할 수 있다.

$$
MS=\frac{K}{T-E}\times100\%.
$$

T=유효하게 만들어 실행한 변이체 수, E=그중 동등 변이체(원본과 관측 의미가 같은 변이체) 수, K=시험이 검출한 비동등 변이체 수. 컴파일 불가·실행 환경 오류를 제외하여 별도 집계하며 E 분류가 불명확한 경우 그 수를 공개한다. 분모가 0이면 N/A. 이것은 변이 연산 집합에 대한 시험 강도이지 실제 결함률이 아니다. 출처: https://doi.org/10.1109/TSE.2010.62 . 우리 시스템 예: 독립 승인 조건 제거, ID 대신 제목 비교, 필수 의무 한 건을 무시, 현재 버전 대신 과거 버전의 시험 결과 선택 등을 변이로 사용한다.

## 5. 요구→인수 기준→시나리오 그래프 계약(프로젝트 제안)

### 5.1 기존 표준으로부터 재사용할 것

OSLC Quality Management v2.1 Part 2 Vocabulary(OASIS Open, 2022)에는 TestCase에서 Requirement로 이어지는 oslc_qm:validatesRequirement, 실행 기록의 runsTestCase 및 TestResult 관련 용어가 있다. W3C RDF 1.1은 RDF 그래프와 named graph를 포함하는 dataset을 정의한다. SPARQL 1.1은 그래프 패턴, property path, negation 및 GRAPH 조회를 제공한다. W3C SHACL(2017)은 데이터 그래프의 조건 검증을 위한 shapes를 정의한다. W3C PROV-O(2013)는 Entity/Activity/Agent 및 provenance 관계를 정의한다. 출처: https://docs.oasis-open-projects.org/oslc-op/qm/v2.1/os/quality-management-vocab.html ; https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/sparql11-query/ ; https://www.w3.org/TR/2017/REC-shacl-20170720/ ; https://www.w3.org/TR/prov-o/ .

다음 클래스와 정책 전체를 규정하는 표준은 이번 검색에서 not found. 따라서 OSLC/PROV-O 등은 교환 어휘와 출처 관리에 재사용하고, 프로젝트의 인수 기준·의무·채택 정책은 별도 namespace로 정의한다.

### 5.2 그래프 계층과 방향

- TBox: Request, RequirementVersion, CriterionVersion, CaseObligation, ScenarioTemplate, ScenarioCase, ExpectedObservation, TestCase, TestRun, DesignPieceVersion, ChecklistItem, CodeRevision, Decision, AdoptionVerdict, OpenQuestion, Agent, GlossaryConcept 등의 클래스 및 유형 정의.
- RBox: 아래 표의 속성 정의, 방향, 정의역/치역, 관계 의미. 동일 이름의 간선을 여러 의미로 쓰지 않는다.
- ABox: 개별 프로젝트 요청, 규칙, 시나리오, 결과 및 출처 데이터.
- Named graph: ex:g/request, ex:g/spec, ex:g/design, ex:g/implementation, ex:g/evidence, ex:g/verdict, ex:g/glossary 및 검증용 shape graph. 실제 URI는 프로젝트 namespace에 맞춘다.

이 구분과 명칭은 제안이며 사용자 시스템의 확정 구조를 조사한 것이 아니다. 특히 named graph 이름만으로 권한 또는 사실의 진위를 보장하지 않는다. 쓰기 권한·검증 스냅샷·서명/출처 정책을 별도로 구성한다.

~~~mermaid
flowchart TD
  U[Request 원문] -->|interpretedAs| R[RequirementVersion]
  R -->|hasCriterion| A[CriterionVersion]
  A -->|requiresCase| O[CaseObligation]
  A -->|hasScenario| S[ScenarioCase]
  S -->|coversObligation| O
  S -->|expects| X[ExpectedObservation]
  S -->|verifiedBy| T[TestCase]
  T -->|hasRun| E[TestRun]
  R -->|hasDesignPiece| D[DesignPieceVersion]
  D -->|implementedBy| C[CodeRevision]
  E -->|testedRevision| C
  A -->|hasChecklistItem| L[ChecklistItem]
  A -->|hasQuestion| Q[OpenQuestion]
  V[AdoptionVerdict] -->|evaluates| R
  V -->|usesEvidence| E
  J[Decision] -->|authorizes| A
  X -->|groundedIn| J
~~~

| 간선(제안) | 정의역→치역 | 필수 규칙 |
|---|---|---|
| interpretedAs | Request→RequirementVersion | 원 발화의 URI와 오프셋 또는 근거 링크 보존 |
| hasCriterion | RequirementVersion→CriterionVersion | 활성 요구마다 1개 이상; 독립적으로 검증 가능한 조건 단위 |
| authorizes | Decision→CriterionVersion | 규칙에 대한 권한 있는 결정. 후보와 채택 결정의 상태 구분 |
| requiresCase | CriterionVersion→CaseObligation | 위험/분할/결정표 분석으로 도출된 적용 가능 의무 |
| hasScenario | CriterionVersion→ScenarioCase | 구체 사례가 설명하는 정확한 기준 버전 |
| coversObligation | ScenarioCase→CaseObligation | 동일 기준의 의무; 적용 이유를 기록 |
| expandsTo | ScenarioTemplate→ScenarioCase | Outline의 행마다 안정적인 ID 부여 |
| expects | ScenarioCase→ExpectedObservation | 하나 이상의 관측 가능한 기대 조건 |
| groundedIn | ExpectedObservation→CriterionVersion 또는 Decision | 기대값 출처; 실행 출력만으로 생성하지 않음 |
| verifiedBy | ScenarioCase→TestCase | 자동화, 수동 확인 또는 다른 검증 방식 |
| hasRun | TestCase→TestRun | 실행의 식별자 및 결과. 역방향은 OSLC runsTestCase로 매핑 가능 |
| testedRevision | TestRun→CodeRevision | 실제 실행된 코드 SHA |
| hasDesignPiece | RequirementVersion→DesignPieceVersion | 설계 근거, 책임·영향 분석 |
| implementsCriterion | DesignPieceVersion→CriterionVersion | 특정 설계 조각이 구현하려는 정확한 규칙 |
| implementedBy | DesignPieceVersion→CodeRevision | 커밋뿐 아니라 변경 모듈/함수/파일 근거 선택 가능 |
| hasChecklistItem | CriterionVersion→ChecklistItem | 체크 항목은 의무와 연결, 자체 체크 표시로 증거 대체 불가 |
| hasQuestion | CriterionVersion→OpenQuestion | 정책 모호성·의무 미결정 |
| evaluates | AdoptionVerdict→RequirementVersion | 최종 평가 대상 버전 |
| usesEvidence | AdoptionVerdict→TestRun | 해당 판정 시점에 사용한 실행 증거 |
| derivedFrom / attributedTo | 버전 개체→원천 또는 작성 주체 | PROV-O에 대응; 실제 provenance는 prov:wasDerivedFrom, prov:wasAttributedTo 등 |

참고: Gherkin 문법은 단계 텍스트 매칭을 사용하지만 위 업무 추적은 명시 관계로 처리한다. OSLC의 validatesRequirement는 전체 요구 수준의 교환 링크로 둘 수 있으나, 연결 이유가 없으면 인수 기준별 커버리지의 증거가 되지 않는다.

### 5.3 데이터 계약과 역할

| 노드 | 최소 필수 정보(제안) |
|---|---|
| RequirementVersion | stableId, version, contentHash, sourceRequest, actor, goal, scope, nonScope, status, glossaryRefs, supersedes(optional) |
| CriterionVersion | stableId, version, contentHash, requirementRef, rulePredicate, scope, oracleMethod, status, originRefs |
| CaseObligation | stableId, criterionRef, dimension, partition/transition/conditionTuple, applicability, risk, derivation, status |
| ScenarioCase | stableId, criterionRef, coveredObligations, givenStateRef, trigger, typedInputs, expectedObservationRefs, status, templateRowId(optional) |
| ExpectedObservation | channel, selector, operator, typedExpected, unit(해당 시), tolerance(해당 시), oracleRef, forbiddenEffects(해당 시) |
| TestCase | stableId, scenarioRef, adapterVersion, testContentHash, verificationMethod, oracleRef |
| TestRun | runId, testedRevision, criterionVersion, scenarioVersion, fixtureHash, testContentHash, environmentRef, startedAt, result, actualObservations, artifactHash, runnerAgent |
| AdoptionVerdict | verdictId, targetRevision, requirementVersion, evidenceRefs, reviewerId, reviewerDecision, policyVersion, unresolvedRiskRefs, timestamp |
| OpenQuestion | questionId, blocking, affectedCriterion, affectedObligation, ownerRole, evidence, resolution 또는 open 상태 |

공통 용어는 GlossaryConcept URI로 연결하고 표기명은 별도 literal로 둔다. 동의어는 검색 보조에 쓸 수 있지만 승인자, 코드 개체, 요구사항의 동일성 판정은 권한 있는 ID와 버전으로 한다. 표준 RDF 및 PROV-O에서 근거를 얻되 이 필드 목록·의무 수준은 자체 제안이다. 출처: https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/prov-o/ ; https://cpre.ireb.org/en/downloads-and-resources/glossary .

권한: 발화/요구 분석 에이전트, 설계·구현 에이전트, 시험/반례 에이전트, 그래프 검증기, 채택권자를 논리적으로 분리한다. 서로 다른 프롬프트를 썼다는 것만으로 독립성은 보장되지 않는다. 승인 API 권한을 구현 주체에게 주지 않고, 검증 근거를 변경할 수 있는 역할도 구별한다. 최종 채택의 사람 1명 모델에서는 여러 사람의 동의 대신 독립 시험 증거와 본인의 검토를 사용한다. 본 정책의 개념적 근거는 NIST SP 800-53 Rev.5의 AC-5 직무 분리(2020, NIST), https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final ; 구체 적용은 이 연구의 제안이다.

## 6. Worked example — 변경 작성자의 자기 승인 방지 및 누락 근거 처리

### 6.1 대화부터 규칙까지

가상 발화 U-17: “검증이 끝나면 채택 표시를 하되, 만든 애가 자기 변경을 승인하면 안 돼. 근거 빠진 것도 채택하면 안 돼.”

가상 요구 R-17-v1: 변경 버전에 대한 채택은 권한 있는 인간이 요청하고, 변경 작성자와 동일한 주체가 아니며, 그 변경 버전에 대해 독립 검토된 모든 필수 검증 의무의 유효한 통과 증거가 존재할 때만 허용한다. 그 외에는 채택 전 상태가 유지되고 실패 이유가 외부 관측 가능해야 한다.

가상 결정 D-17-v1: 역할 및 상태의 의미를 위와 같이 구체화한다. 다만 여러 거부 조건이 동시에 참일 때의 응답 우선순위, 동시 채택 요청에서 멱등 키 의미 및 시간 초과 시 API 동작은 아직 합의되지 않았다고 설정한다. 테스트 예제를 통해 사실을 발명하지 않고 질문으로 남긴다.

| 기준 | 규칙 | 관측 |
|---|---|---|
| AC-17A | 작성자와 요청자 ID가 같으면 거부 | SELF_APPROVAL 및 상태 불변 |
| AC-17B | 필수 의무마다 현재 변경 버전의 독립 검토된 PASS 근거가 있어야 함 | 근거가 없으면 EVIDENCE_MISSING, 과거 버전 또는 검토 부재도 유효 근거 없음 |
| AC-17C | 권한 있는 인간이며 A와 B 조건이 충족되고 상태 pending이면 채택 허용 | ADOPTED, 상태 adopted 및 현재 대상 버전의 채택 기록 |
| AC-17D | 채택 요청 시 요구·설계·코드·시험의 정확한 버전 경로를 확인 | 같은 제목인 다른 개체로 대체하면 EVIDENCE_MISSING |

코드와 상태값은 가상 계약이다. SELF_APPROVAL과 EVIDENCE_MISSING은 실제 제품의 오류 코드가 아니다.

정의: 변경 c의 필수 의무 집합을 U(c), 유효 증거가 확인된 의무 집합을 V(c)라 한다. H(a)는 요청자 a가 채택 권한 있는 인간임을 나타내고, maker(c)는 변경 작성자의 정규화된 ID, status(c)는 상태, L(c)는 유효한 버전 경로의 성립을 나타낸다. U(c)는 식별이 완료된 비어 있지 않은 필수 집합이라고 가정한다.

$$
Allow(a,c)=H(a)\land[a\ne maker(c)]\land[status(c)=pending]\land[U(c)\subseteq V(c)]\land L(c).
$$

V의 원소 인정은 현재 요구·기준·시나리오·변경 버전의 PASS와 권한 있는 독립 검토 근거가 모두 있을 때뿐이다. 계산할 수 없거나 분모가 미확정이면 UNKNOWN → 채택 보류이다. 코드와 시험을 한 에이전트가 작성한 경우라도 독립 검토 증거가 반드시 있어야 한다. 여기서 에이전트 A와 인간 H는 다른 정규 ID이며 별칭/표시명은 동일성 판정에 사용하지 않는다.

### 6.2 사례 의무와 결정표

아래 9개 O1~O9는 예시의 의무 후보 목록이다. 1~7은 기대 결과를 가정한 명세이고, O8·O9는 미결정이므로 사례 작성 단계에서 차단한다. 이 목록은 예시의 위험 탐색 결과일 뿐 전체 상태 공간을 완전 탐색했다는 주장이 아니다. 실제 적용 시 권한 없음 단독 조건, 이미 adopted 상태, 독립 검토 없음, 검사 실패, 요청 동시성 등도 별도 분기 의무로 확정해야 한다.

| 의무 | 상황 | 기대 결과(가상) | 종류 |
|---|---|---|---|
| O1 | 권한 있는 인간, 작성자와 다름, 두 의무 모두 현재 버전 PASS, 경로 유효 | ADOPTED / adopted | 정상 |
| O2 | 필수 의무 2건 중 1건만 유효 PASS | EVIDENCE_MISSING / pending | 개수 경계 |
| O3 | 근거 0건 | EVIDENCE_MISSING / pending | 실패 |
| O4 | 작성자가 채택 요청, 나머지 근거는 유효 | 거부 / pending; 복수 거부 이유의 우선순위는 질문 Q1 | 반례·권한 |
| O5 | 유효했던 근거가 이전 코드 버전을 검사 | EVIDENCE_MISSING / pending | 버전 반례 |
| O6 | 같은 제목이지만 다른 의무 URI의 결과를 가져옴 | EVIDENCE_MISSING / pending | 동일성 반례 |
| O7 | PASS 증거가 여러 건이지만 같은 의무를 중복 검사해 다른 의무가 빠짐 | EVIDENCE_MISSING / pending | 집합/중복 반례 |
| O8 | 동일 작성자가 요청하고 근거도 누락 | 거부는 결정됨; 세부 오류 코드 우선순위 미결정 | 교호작용, Q1 |
| O9 | 두 채택 요청이 동시에 들어옴 | 최종 상태/응답/기록 중복 정책 미결정 | 동시성, Q2 |

O4의 작성자를 인간 겸 변경 작성자로 설정하면 H=true, a=maker(c)라는 단일 거부 조건을 독립적으로 시험할 수 있다. 실제 AI 작성자가 승인 요청하는 경우 H=false도 동시에 적용되므로 O8과 별도로 권한 및 오류 우선순위에 대한 의무를 추가한다. 경계 조건은 단순 건수가 아니라 필수 ID별 집합 포함 관계로 판단한다. 예를 들어 두 필수 의무 u1,u2 중 u1의 시험 결과가 3건이라도 V={u1}이면 누락이다.

### 6.3 Gherkin 명세 예시

다음은 위 가상 계약의 영어 키워드와 한국어 도메인 단계 혼합 예이다. 실제 step definition은 구현하지 않았다. 공식 문법 출처: https://cucumber.io/docs/gherkin/reference/ .

~~~gherkin
Feature: 변경 버전에 대한 채택 판정

  Rule: 모든 필수 검증 의무가 현재 변경 버전에 대해 입증되어야 한다

    @AC17B @outline_evidence
    Scenario Outline: 필수 의무별 근거 집합을 검사한다
      Given 변경 C7-v2는 pending이고 필수 의무는 u1과 u2이다
      And 권한 있는 독립 채택 요청자가 있으며 근거 유형은 "<evidence>"이다
      When 요청자가 변경 C7-v2의 채택을 요청한다
      Then 채택 응답은 "<result>"이다
      And 변경 C7-v2의 공개 상태는 "<state>"이다

      Examples:
        | evidence             | result           | state   |
        | both_current_pass    | ADOPTED          | adopted |
        | u1_only              | EVIDENCE_MISSING | pending |
        | none                 | EVIDENCE_MISSING | pending |
        | u1_current_u2_stale  | EVIDENCE_MISSING | pending |
        | u1_other_id          | EVIDENCE_MISSING | pending |
        | u1_triplicate        | EVIDENCE_MISSING | pending |

  Rule: 작성자의 자기 채택은 허용하지 않는다

    @AC17A @O4
    Scenario: 권한이 있더라도 작성자는 자신의 변경을 채택할 수 없다
      Given 권한 있는 인간 H1이 작성한 변경 C8-v1이 pending이고 모든 근거가 유효하다
      When H1이 변경 C8-v1의 채택을 요청한다
      Then 채택 응답은 "SELF_APPROVAL"이다
      And 변경 C8-v1의 공개 상태는 "pending"이다
~~~

Outline의 데이터 행은 6개 사례로 전개한다. 각 행의 안정적인 별도 ID와 obligationRef는 그래프 또는 별도 매니페스트에서 관리하며 행 순서나 텍스트만으로 매칭하지 않는다. 예: SC17-01~SC17-06을 O1,O2,O3,O5,O6,O7에 순서대로 연결하고 SC17-07을 O4에 연결한다. 템플릿 상단 태그가 각 행의 의미 ID를 대신하지 않는다.

evidence 값은 마법 문자열이 되어서는 안 된다. Fixture manifest에 실제 구성을 명시한다. 다음은 예시 계약의 일부다.

| fixture value | 유효/무효 근거 구성 |
|---|---|
| both_current_pass | u1→PASS@C7-v2, u2→PASS@C7-v2 |
| u1_only | u1→PASS@C7-v2, u2 없음 |
| none | u1,u2 모두 없음 |
| u1_current_u2_stale | u1→PASS@C7-v2, u2→PASS@C7-v1 |
| u1_other_id | 동일 제목의 다른 ID u9→PASS@C7-v2, u2→PASS@C7-v2; u1 없음 |
| u1_triplicate | u1→PASS@C7-v2 세 건, u2 없음 |

모든 PASS에는 유효한 시나리오·테스트 버전 및 독립 검토가 있다고 가정한다(오래된 버전/다른 ID 예외). 해당 시나리오가 단순 상태·응답에 그치지 않도록 채택 감사 API의 기록 대상 ID와 상태 변경 기록에 대한 별도 의무를 추가한다. 성공 상태만 검사하면 유효하지 않은 근거를 채택 기록에 붙여도 놓칠 수 있다.

O8, O9는 아직 완전한 기대 결과가 없으므로 실행 가능한 시나리오처럼 자동 생성하지 않는다. 단, O8의 거부 자체는 명확하므로 우선순위와 독립적인 부분 검증은 별도 의무로 표현할 수 있다. 미결정 답을 확정한 다음 오류 코드를 명시한 시나리오를 새 버전에 추가한다.

### 6.4 RDF/TriG 작업 예(축약된 가상 데이터)

다음은 표준 TriG 구문으로 표현한 제안이다. 실제 전체 데이터가 아니며 한 사례 및 의무를 나타낸다. 출처(문법/데이터 모델): https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/trig/ ; https://www.w3.org/TR/prov-o/ .

~~~trig
@prefix ex: <https://example.invalid/devkg/> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix qm: <http://open-services.net/ns/qm#> .

ex:gRequest {
  ex:U17 a ex:Request ;
    ex:text "근거 누락과 자기 채택 금지" ;
    ex:interpretedAs ex:R17v1 .
}
ex:gSpec {
  ex:R17v1 a ex:RequirementVersion ; ex:hasCriterion ex:AC17Bv1 .
  ex:AC17Bv1 a ex:CriterionVersion ;
    ex:requiresCase ex:O2, ex:O8 ;
    ex:hasScenario ex:SC17_02 ;
    ex:hasQuestion ex:Q1 .
  ex:O2 a ex:CaseObligation ;
    ex:applicability ex:Required ; ex:kind ex:Boundary .
  ex:O8 a ex:CaseObligation ;
    ex:applicability ex:Required ; ex:kind ex:Interaction .
  ex:Q1 a ex:OpenQuestion ; ex:status ex:Open ;
    ex:blocking true ; ex:affectsObligation ex:O8 .
  ex:SC17_02 a ex:ScenarioCase ;
    ex:coversObligation ex:O2 ;
    ex:expects ex:Expected02 ;
    ex:verifiedBy ex:TC02 .
  ex:Expected02 a ex:ExpectedObservation ;
    ex:channel ex:AdoptionAPI ;
    ex:selector "/code" ; ex:operator ex:Equals ;
    ex:expectedValue "EVIDENCE_MISSING" ;
    ex:groundedIn ex:AC17Bv1 .
}
ex:gDesign {
  ex:R17v1 ex:hasDesignPiece ex:DP17v1 .
  ex:DP17v1 ex:implementsCriterion ex:AC17Bv1 ;
    ex:implementedBy ex:C7v2 .
}
ex:gEvidence {
  ex:TC02 a ex:TestCase ; qm:validatesRequirement ex:R17v1 ;
    ex:hasRun ex:Run02 .
  ex:Run02 a ex:TestRun ; ex:testedRevision ex:C7v2 ;
    ex:testedCriterion ex:AC17Bv1 ; ex:testedScenario ex:SC17_02 ;
    ex:result ex:Pass ; ex:reviewStatus ex:IndependentReviewed ;
    ex:actualValue "EVIDENCE_MISSING" ;
    prov:wasAttributedTo ex:TestAgent .
}
~~~

이 데이터에서 O8은 어떤 시나리오도 덮지 않으며 Q1이 blocking이다. Run02는 가상 통과 증거일 뿐 실제 시험을 수행했다는 뜻이 아니다. 완전한 도입에서는 금지 부작용 관측, 테스트 해시, 독립 리뷰 주체 및 권한 증거 등을 추가해야 한다.

### 6.5 SHACL과 SPARQL로 기계 검증

SHACL은 명시된 데이터 그래프가 shape의 조건에 부합하는지 검사한다. RDF의 named graph를 사용하므로 어떤 그래프들의 합집합 또는 승인된 스냅샷을 validation data graph로 삼을지 애플리케이션이 명시해야 한다. 여러 그래프의 과거/현재 데이터를 무조건 합치면 stale 증거까지 인정할 수 있다. W3C 표준: https://www.w3.org/TR/2017/REC-shacl-20170720/ ; https://www.w3.org/TR/sparql11-query/ .

다음 shape는 승인 대상 기준의 최소 연결 요건에 대한 축약 예이다. Draft에는 미결정/누락이 허용되어야 하므로 실제로는 채택 후보만을 대상으로 적용하거나 별도 엄격성 프로필을 둔다. 실행·검증하지 않은 설계 예시다.

~~~turtle
@prefix ex: <https://example.invalid/devkg/> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:CriterionShape a sh:NodeShape ;
  sh:targetClass ex:CriterionVersion ;
  sh:property [
    sh:path ex:requiresCase ;
    sh:minCount 1 ;
    sh:class ex:CaseObligation
  ] .

ex:ScenarioShape a sh:NodeShape ;
  sh:targetClass ex:ScenarioCase ;
  sh:property [
    sh:path [ sh:inversePath ex:hasScenario ] ;
    sh:minCount 1 ;
    sh:maxCount 1 ;
    sh:class ex:CriterionVersion
  ] ;
  sh:property [
    sh:path ex:coversObligation ;
    sh:minCount 1 ;
    sh:class ex:CaseObligation
  ] ;
  sh:property [
    sh:path ex:expects ;
    sh:minCount 1 ;
    sh:class ex:ExpectedObservation
  ] .

ex:ExpectedShape a sh:NodeShape ;
  sh:targetClass ex:ExpectedObservation ;
  sh:property [ sh:path ex:channel ; sh:minCount 1 ] ;
  sh:property [ sh:path ex:operator ; sh:minCount 1 ] ;
  sh:property [ sh:path ex:expectedValue ; sh:minCount 1 ] ;
  sh:property [ sh:path ex:groundedIn ; sh:minCount 1 ] .
~~~

같은 기준 소속 의무인지, 외부 권한이 유효한지, 최신 버전이 맞는지, 상충 여부를 위 카디널리티 shape 하나가 해결해 주지 않는다. 도메인 형식이나 정량 기대값의 정확성도 이 shape로 증명할 수 없다.

미커버 의무 탐지(예시 named graph):

~~~sparql
PREFIX ex: <https://example.invalid/devkg/>
SELECT DISTINCT ?criterion ?obligation WHERE {
  GRAPH ex:gSpec {
    ?criterion a ex:CriterionVersion ;
               ex:requiresCase ?obligation .
    ?obligation ex:applicability ex:Required .
    FILTER NOT EXISTS {
      ?criterion ex:hasScenario ?s .
      ?s ex:coversObligation ?obligation ;
         ex:expects ?expected .
      ?expected ex:channel ?channel ;
                ex:operator ?operator ;
                ex:expectedValue ?value ;
                ex:groundedIn ?origin .
    }
  }
}
~~~

가상 데이터에 대해 위 쿼리가 반환해야 할 행은 AC17Bv1/O8이다. 이는 예상 결과이며 실제 엔진에서 실행한 것이 아니다. 이 쿼리는 최소 연결 검사이며 기대값 자체의 타당성 및 승인 여부는 별도 검증한다. 미커버 의무를 수집해야지 문자열의 유사도를 세는 것이 아니다.

현재 코드 버전에 대해 근거가 없는 의무를 탐지하는 예:

~~~sparql
PREFIX ex: <https://example.invalid/devkg/>
SELECT DISTINCT ?criterion ?obligation WHERE {
  VALUES ?target { ex:C7v2 }
  GRAPH ex:gSpec {
    ?criterion ex:requiresCase ?obligation .
    ?obligation ex:applicability ex:Required .
  }
  FILTER NOT EXISTS {
    GRAPH ex:gSpec {
      ?criterion ex:hasScenario ?scenario .
      ?scenario ex:coversObligation ?obligation ;
                ex:verifiedBy ?test .
    }
    GRAPH ex:gEvidence {
      ?test ex:hasRun ?run .
      ?run ex:testedRevision ?target ;
           ex:testedCriterion ?criterion ;
           ex:testedScenario ?scenario ;
           ex:result ex:Pass ;
           ex:reviewStatus ex:IndependentReviewed .
    }
  }
}
~~~

운영에서는 대상 요구사항과 정책 버전으로 범위를 제한하며, reviewStatus 하나가 아니라 검토 활동·검토 주체·권한 및 해시를 확인한다. 의무에 여러 시나리오가 필수이면 모든 필수 시나리오의 유효 근거를 요구하는 중첩 NOT EXISTS를 사용해야 한다. 위 쿼리는 의무별 최소 1개 유효 증거의 예시이지 전체 채택 판정기가 아니다.

경로 추적은 같은 그래프의 경우 SPARQL property path로 간결하게 표현할 수 있다. 서로 다른 named graph를 건너는 경우 GRAPH 패턴을 조인하거나 명시적 승인 스냅샷의 통합 그래프를 만든다. 문자열 CONTAINS, 제목 일치, 벡터 유사도는 후보 검색에만 허용한다. 본 계약의 출처: https://www.w3.org/TR/sparql11-query/ ; https://docs.oasis-open-projects.org/oslc-op/qm/v2.1/os/quality-management-vocab.html .

### 6.6 누락 사례 및 예외 처리 규칙

| 코드 | 조건 | 처리 |
|---|---|---|
| GAP-01 | 요구 버전에 기준 없음 | 요구 후보; 자동 채택 차단 |
| GAP-02 | 기준에 검증 의무 없음 | 분할/위험 탐색 필요. 예외는 이유와 독립 승인 기록 |
| GAP-03 | 필수 의무에 유효 시나리오 없음 | MissingCase 생성; 약한 에이전트에 구체 입력 생성 작업 배정 |
| GAP-04 | 기대 결과의 근거가 없거나 미결정 | OpenQuestion 생성; 추측 Then 금지 |
| GAP-05 | 시나리오에 실행 또는 수동 검증 계획 없음 | Unverified 상태 |
| GAP-06 | 실행이 FAIL/ERROR/SKIPPED/BLOCKED/UNKNOWN | PASS로 인정하지 않음 |
| GAP-07 | 코드·시험·기준·환경 버전의 불일치 | STALE; 영향을 분석하고 재실행 |
| GAP-08 | 요구/설계/코드/시험의 연결이 이름 일치에만 의존 | 링크 미확정; 고유 ID 검증 필요 |
| GAP-09 | 작성자=채택자 또는 독립 검토의 권한 근거 부재 | 채택 차단 |
| GAP-10 | 동일 범위·전제에서 상충하는 기대값 | Conflict 생성; 상충 규칙의 우선순위 결정 |
| GAP-11 | 추가 사례를 제외했으나 이유 없음 | 적용 불가 또는 위험 수용 판단을 독립 검토 |
| GAP-12 | 정의가 다른 용어/동일 ID의 충돌 | 용어집에 근거해 해결하거나 질문 생성 |
| GAP-13 | 원래 기준이 수정되었으나 테스트·설계가 이전 버전 | 영향 경로 표시, 재판정 요청 |
| GAP-14 | 검증 의무 집합 자체가 승인되지 않았음 | completeness=UNKNOWN; 빈 분모로 성공 처리 금지 |

정책과 코드 번호는 자체 설계다. 개념 근거: https://cucumber.io/docs/bdd/example-mapping/ ; https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf ; https://www.w3.org/TR/2017/REC-shacl-20170720/ ; https://www.w3.org/TR/prov-o/ ; https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final .

## 7. 측정식과 채택 게이트

### 7.1 명세 완전성, 검증 완전성의 분리

다음 지표는 프로젝트 제안이며 표준 지표로 실증적으로 검증된 것은 아니다. 출처가 되는 원칙은 ISTQB의 coverage items, 시험 판정 및 추적, IREB 용어집과 Example Mapping이다. 출처: https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf ; https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://cucumber.io/docs/bdd/example-mapping/ .

특정 동결 스냅샷에서 요구사항 r의 적용 가능한 필수 의무 집합 U_r, 올바른 시나리오와 기대값 근거를 가진 집합 F_r⊆U_r, 요구된 검증(여러 건이면 모두)을 유효한 증거로 완료한 집합 P_r⊆F_r를 정의한다.

$$
C_{\rm formulation}(r)=|F_r|/|U_r|\times100\%,\qquad
C_{\rm verified}(r)=|P_r|/|U_r|\times100\%.
$$

분자는 의무의 고유 ID 개수이며 동일 의무에 대한 여러 테스트는 중복 계수하지 않는다. 분모는 독립 검토된 의무 집합이며 자동 생성된 사례 수가 아니다. 분모가 미확정 또는 0이면 일반 요구에 대해서는 UNKNOWN/N/A로 표시하고 별도 면제 정책 없이 자동 채택하지 않는다. 설계·코드 추적만 있고 검증이 없으면 P에 포함시키지 않는다. 테스트가 모두 PASS여도 분모에 시나리오가 없는 의무가 남으면 낮은 점수다.

기준 r에 대한 기대 사실 집합 K_r을 정의하고, 요구/결정/용어집의 특정 버전에서 확정된 각 사실 f의 문서 표현 여부를 W(f)∈{0,1}로 평가한다.

$$
C_{\rm fact}=\frac{\sum_{f\in K_r}W(f)}{|K_r|}\times100\%.
$$

K_r은 승인된 사실의 고유 ID 집합(정의, 조건, 단위, 범위, 금지 결과 등)이다. W(f)=1은 문서에 사실의 의미가 정확히 표현되고 근거 URI를 보유하는 경우에만 인정한다. 동일 개념의 반복 문장은 새로운 사실로 계수하지 않는다. 사실 자체가 틀렸거나 미결정이면 이 지표로 해결되지 않으므로 별도의 정확도 검토 및 미결정 목록을 유지한다. 이는 사용자의 길이 대신 사실 기재 여부를 판단하라는 요구를 구현한 제안이다.

추적 커버리지: 요구되는 경로 의무 집합 L_r(예: 기준→시나리오→시험→현재 코드, 기준←설계 조각→코드)에 대해 완성·타당한 경로가 있는 부분집합 L_ok를 정의한다.

$$
C_{\rm trace}=|L_{\rm ok}|/|L_r|\times100\%.
$$

승인되지 않은 ID, 버전 불일치, 그래프 범위 오류 및 링크 의미가 다른 경우 제외한다. 그래프 경로 존재는 의미 타당성의 필요조건이지 충분조건이 아니다.

가상 §6의 최초 9개 의무 중 7개가 명세화되고 1개만 실행/리뷰했다고 가정하면 C_formulation=7/9≈77.8%, C_verified=1/9≈11.1%. 앞서 발견한 추가 의무들이 아직 분모에 확정되지 않았으므로 이 숫자는 부분 집합에 대한 예시이고 전체 요구의 정식 완전성은 UNKNOWN이다. 가상의 계산 결과이지 저장소 측정값이 아니다.

### 7.2 게이트의 불리언 규칙

$$
Adopt(r,c)=ApprovedScope(r)\land KnownObligations(r)\land
(C_{\rm formulation}=100\%)\land(C_{\rm verified}=100\%)\land
TraceValid(r,c)\land FactsValid(r)\land NoBlockingQuestion(r)
\land SeparationOfDuties(c)\land HumanApproval(r,c).
$$

위 모든 기호는 불리언이다. c는 변경 버전, ApprovedScope는 권한자가 기준 및 적용 범위를 확정, KnownObligations는 해당 범위의 의무 분모 확정, TraceValid는 필요한 ID/버전 경로 유효, FactsValid는 근거 있는 사실이 정확하게 기록되었음을 검토, NoBlockingQuestion은 필수 판단에 영향을 주는 미결정 질문 부재, SeparationOfDuties는 작성 및 승인 권한의 분리, HumanApproval은 특정 버전·증거 묶음에 대한 인간의 최종 채택 결정이다.

100%는 본 프로젝트가 선언한 적용 가능 필수 의무에 대한 제안 정책이며 모든 실제 입력을 검사했다는 의미가 아니다. 우회 예외는 정책을 조용히 완화하지 않고 별도의 Waiver(위험 수용)로 처리하며 권한자, 사유, 적용 범위, 만료 조건을 기록한다. 직무 분리 같은 금지 조건은 무단 예외를 허용하지 않는다. 가역적인 탐색용 프로토타입은 후보로 존재할 수 있지만 adopted로 기록하지 않는다.

### 7.3 실증 부족을 보완하는 자체 도입 시험

다음 지표와 연구 설계는 권고이며 현재 프로젝트의 측정 결과는 not found이다. 문헌의 효과량을 도입 목표로 복사하지 않는다.

| 지표 | 수식/정의 | 주의 |
|---|---|---|
| 요구 이해 정확도 | 정답 수 / 사전에 확정한 이해 질문 수 ×100% | 동일한 질문 난도와 독립 판정자 |
| 새 누락 발견률 | 독립 검토로 확인한 신규 누락 수 / 검토한 요구 수 | 수치 증가가 초기 품질 저하인지 검출력 개선인지 구분 |
| 결함 검출률 | 검출한 사전 주입 결함 수 / 평가 가능한 주입 결함 수 | 결함 유형/난도 분포와 실제 유출 결함을 별도 기록 |
| 잘못된 채택률 | 기준 불충족인데 채택한 변경 수 / 실제 불충족 변경 수 | 음성 검증이 없으면 분모 0; N/A |
| 잘못된 거부율 | 기준 충족인데 거부한 변경 수 / 실제 충족 변경 수 | 채택 승인 대기와 오류 거부를 구분 |
| 변경 유지 노력 | 기준/사례/어댑터/연결 수정·재검토·재실행에 소요된 인력시간 및 에이전트 시간 | 실행 지연, 사람 시간, 토큰/비용을 별도 기록 |
| 증거 드리프트율 | 최신 변경에 대해 무효화된 근거 중 재검증되지 않은 수 / 무효화 대상 근거 수 | 무효화 대상 집합을 추적 |
| 질의 누락률 | 판정자가 확인한 누락 의무 중 GAP 검사가 찾지 못한 수 / 확인된 누락 의무 수 | 전체 미식별 누락은 관측 불가 |

동일 과제에 현재 방식(A)과 새 그래프 계약(B)을 적용하고 난도·변경 규모·에이전트 모델·토큰/도구 예산을 통제한다. 가능하면 과제별 짝을 만들고 실행 순서를 무작위화 또는 균형화하며, 서로의 결과를 보지 않는 독립적인 검토 조건을 둔다. 정답이 미확정인 과제는 따로 기록하고 임의의 성공으로 처리하지 않는다.

과제 j에서 지표의 값 x_Aj, x_Bj를 관측하면 짝 차이 d_j=x_Bj−x_Aj, 평균 차이는 다음과 같다.

$$
\bar d=\frac{1}{n}\sum_{j=1}^n d_j .
$$

n=평가 가능한 과제 짝 수. 원시 값, 차이 분포, 누락·실패 처리, 신뢰구간 또는 적절한 통계적 불확실성을 공개한다. 과제가 서로 의존한다면 독립 관측치로 단순 처리하지 않는다. 최적 표본 수, 채택 효과의 기대 범위 및 운영 비용 절감률은 not found이며 기준 측정 후 결정한다. 실험 설계의 비교 참고: https://link.springer.com/chapter/10.1007/978-3-319-91602-6_7 ; https://doi.org/10.1016/j.infsof.2008.01.007 ; 연구 공백 https://doi.org/10.1016/j.jss.2023.111749 .

## 8. 약한 에이전트도 기계적으로 보완하게 하는 운영 지침

에이전트별로 다음 입력을 전달한다. 이것은 도구별 출력과 권한을 분리하는 자체 정책이다.

~~~yaml
task: fill_missing_acceptance_case
requirementVersion: R17-v1
criterionVersion: AC17B-v1
missingObligation: O2
allowedTerms:
  - pending
  - adopted
  - EVIDENCE_MISSING
fixtureManifest: approval-fixture-v1
oracle:
  source: D17-v1
  rule: all-required-obligations-have-valid-evidence
requiredOutput:
  - scenarioId
  - criterionRef
  - obligationRef
  - givenStateRef
  - event
  - expectedObservations
  - forbiddenEffects
  - oracleRef
  - assumptions
prohibited:
  - invent_unknown_policy
  - reuse_unrelated_ids_by_title
  - alter_approved_expected_value
  - approve_own_change
ifMissingOracle: emit_OpenQuestion
~~~

권고는 약한 에이전트에게 창작을 맡기는 것이 아니라 제한된 타입의 입력에서 정해진 변환을 수행하게 하는 것이다. 기존 기준에서 도출 가능한 입력만 생성하며, 의무 추가가 필요하면 독립된 제안으로 저장한다. 자동 검증기는 스키마·ID·경로·타입·누락을 확인하며, 의미 검토자는 일반 규칙과 반례의 정합성을 검토한다. 인간은 최종적으로 변경의 의도, 새로운 질문, 증거 요약과 위험 수용을 판단한다. 근거: https://cucumber.io/docs/bdd/ ; https://cucumber.io/docs/bdd/example-mapping/ ; https://www.w3.org/TR/2017/REC-shacl-20170720/ ; https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final .

운영 화면에는 (1) 고정 기준과 미확정 기준, (2) 의무별 커버리지와 누락, (3) 실제 실행 코드와 시험 버전, (4) 작성/검토/채택 주체, (5) 충돌 및 질문을 함께 나타내도록 제안한다. 긴 문서나 대량의 PASS 로그가 의무 누락을 가리지 않도록 한다. 단계 정의 자체의 코드 품질, 중복 및 실행 비용도 주기적으로 평가한다. 근거: https://doi.org/10.1109/SANER.2018.8330207 ; https://link.springer.com/chapter/10.1007/978-3-030-49392-9_6 .

## 9. 근거의 한계와 판정

확립: Gherkin 키워드 및 Outline 행의 실행 방식, IREB/ISTQB의 인수 기준 및 시험 기술 정의, W3C/OSLC/PROV-O/SHACL이 제공하는 데이터 및 검증 어휘. 출처: https://cucumber.io/docs/gherkin/reference/ ; https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf ; https://www.w3.org/TR/2017/REC-shacl-20170720/ ; https://docs.oasis-open-projects.org/oslc-op/qm/v2.1/os/quality-management-vocab.html .

실무 관행: 협업 명세와 Example Mapping, 의도 중심의 단계 작성, 도메인 용어 통일과 빈번한 검증. 출처: https://www.oreilly.com/library/view/specification-by-example/9781617290084/ ; https://cucumber.io/blog/bdd/example-mapping-introduction/ ; https://cucumber.io/docs/bdd/better-gherkin/ .

조건부 실증: Fit 예제 표는 제한된 실험에서 이해를 개선했고 Gherkin은 Fit보다 작성 시간이 짧게 관찰되었다. BDD의 소통 효과는 설문에서 보고되었지만 유지보수 문제도 공존한다. 출처: https://doi.org/10.1016/j.infsof.2008.01.007 ; https://link.springer.com/chapter/10.1007/978-3-319-91602-6_7 ; https://doi.org/10.1109/SANER.2018.8330207 .

논쟁/불확실: Gherkin이 항상 더 이해하기 쉬운지, 높은 추상화가 모든 도메인에서 좋은지, 장기 유지 비용이나 실제 결함 유출이 줄어드는지, 사람 1명과 AI 에이전트 조직에서 어떤 효과가 있는지. 일부 논문 원문은 접근 제한이 있어 출판사 색인 또는 저자 초록으로 범위를 제한했으며 통계적으로 검증하지 못한 수치는 not found로 표시했다. 출처: https://theses.gla.ac.uk/85190/ ; https://doi.org/10.1016/j.jss.2023.111749 ; https://doi.org/10.1002/smr.2721 .

프로젝트 제안: 검증 의무 분모와 게이트, 명명 및 URI, 오류 코드, 그래프 구조, SHACL/SPARQL, 예시의 수치는 본 연구에서 새로 설계했다. 실제 프로젝트 코드 실행·스키마 적합성 시험·성능 측정·통제 실험은 수행하지 않았다. 정식 채택 전에 기존 온톨로지와 역할/권한 계약에 맞추고 실제 도구로 검사해야 한다.

최종 판단: Gherkin은 도입하되 단일 진실 원천을 Gherkin 문자열로 삼지 않는다. 규칙과 기대값의 출처가 있는 버전 그래프를 중심으로, 사례를 사람과 에이전트에게 읽히고 실행되는 표현으로 제공한다. 작성자와 독립 검토자 및 채택권자를 분리하고, 모르는 것은 질문으로 유지한다. 유효한 사례는 구체적이면서도 일반 규칙의 분기나 위험을 겨냥해야 한다.

## 10. 우리 시스템 권고 ↔ 근거 URL 매핑

| 권고 | 구체 구현 | 근거 URL |
|---|---|---|
| R006-01 발화와 요구 및 기준 분리 | Request→RequirementVersion→CriterionVersion; 승인 전 추측 표시 | https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf |
| R006-02 예제 지도부터 작성 | 규칙/예제/질문을 분리하고 합의 안 된 Then 금지 | https://cucumber.io/docs/bdd/example-mapping/ ; https://cucumber.io/blog/bdd/example-mapping-introduction/ |
| R006-03 Gherkin의 의미 중심 사용 | Given 초기 상태, When 사건, Then 관측·판정; Outline 행을 개별 ID로 연결 | https://cucumber.io/docs/gherkin/reference/ ; https://cucumber.io/docs/bdd/better-gherkin/ |
| R006-04 예제와 일반 규칙 병기 | 일반 술어와 위험 기반 의무를 별도 저장 | https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf ; https://livebook.manning.com/book/specification-by-example/chapter-3/1 |
| R006-05 사례 선정 체계화 | 동등 분할, 경계, 결정표, 상태 전이, 반례, 조합 시험 | https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf ; https://doi.org/10.6028/NIST.SP.800-142 |
| R006-06 유효 오라클과 금지 부작용 | 실제 출력과 독립적으로 기대값을 결정하고 관측 채널 명시 | https://discovery.ucl.ac.uk/id/eprint/1471263/ ; https://cucumber.io/docs/gherkin/reference/ |
| R006-07 과적합 방지 | 속성 기반 시험, 변이 시험, 고정되지 않은 값과 미공개 사례 | https://research.chalmers.se/en/publication/237427 ; https://doi.org/10.1109/TSE.2010.62 |
| R006-08 ID/버전 경로 추적 | 명시 edge 및 OSLC 연동, SPARQL 조인; 문자열 매칭은 검색 후보에만 | https://docs.oasis-open-projects.org/oslc-op/qm/v2.1/os/quality-management-vocab.html ; https://www.w3.org/TR/sparql11-query/ |
| R006-09 누락 기계 탐지 | SHACL 최소 구조 검증, SPARQL NOT EXISTS, 분모 고정 | https://www.w3.org/TR/2017/REC-shacl-20170720/ ; https://www.w3.org/TR/sparql11-query/ ; https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf |
| R006-10 설계/코드/시험 드리프트 처리 | 버전·내용 해시·실행 출처 연결, 변경 영향에 따른 재판정 | https://www.w3.org/TR/prov-o/ ; https://cucumber.io/docs/bdd/ |
| R006-11 직무 분리 및 사람 최종 채택 | 구현자 권한과 채택권한 분리, 별도 독립 검토 및 인간 결정 | https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final ; https://cucumber.io/docs/bdd/myths/ |
| R006-12 용어/단계 사전과 중복 관리 | 도메인 URI 및 단계 정의 재사용; 가독성을 희생하는 과도한 일반화 금지 | https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://cucumber.io/docs/gherkin/step-organization/ ; https://link.springer.com/chapter/10.1007/978-3-030-49392-9_6 |
| R006-13 길이 대신 사실·의무 완전성 | 사실 ID 분모, 기대값 근거, 적용 가능 의무별 계수; 정확성 별도 검토 | https://cucumber.io/docs/bdd/example-mapping/ ; https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf ; https://doi.org/10.1007/978-3-032-12089-2_19 |
| R006-14 도입 효과 자체 실험 | 짝 비교로 이해·결함·채택 오류·유지 비용 측정; 효과량 미확정 | https://doi.org/10.1016/j.infsof.2008.01.007 ; https://link.springer.com/chapter/10.1007/978-3-319-91602-6_7 ; https://doi.org/10.1109/SANER.2018.8330207 ; https://doi.org/10.1016/j.jss.2023.111749 |
| R006-15 최종 검토에 관측 결과 제시 | 실제 응답, 상태, 필요 시 UI 시연과 근거를 함께 표시 | https://doi.org/10.1002/smr.2721 ; https://cucumber.io/docs/gherkin/reference/ |
