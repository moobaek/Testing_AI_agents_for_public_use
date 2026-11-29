---
id: R011-webgpt
question_id: R011
domain: requirements-engineering
source: webgpt
title: 요구사항 추적 정보 모델
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #11 — 요구사항에서 결정·설계 조각·구현·시험으로 이어지는 간선의 의미와 허용 경로를 정한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R011 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# R011 연구보고서 — 요구사항 추적성 참조모형과 근거 중심 개발 지식 그래프

- 조사일: 2026-11-29
- 연구 질문: 이해관계자의 필요, 요구사항 버전, 목표, 결정 근거, 설계 요소, 구현 및 검증 산출물의 연결 의미를 정의할 고전 요구공학 정보모형은 무엇인가?
- 적용 대상: AI 에이전트 중심 개발 관리 시스템. 한 명의 사람이 최종 채택 여부를 판정하고, 대화·결정·설계 조각·체크리스트·코드·시험·판정이 지식 그래프에 기록되는 환경.
- 조사 방식: 일반 웹 검색, 제시된 세 출발 자료 확인, 고전 논문 원문 및 저자 공개 원고, 후속 실증 연구, NASA 지침, OASIS 및 W3C 공개 명세 교차 검토. 딥리서치 미사용.
- 판정 구분: **정립** = 문헌에서 정의되었거나 공개 명세에 규정된 내용(효과의 보편적 입증과는 구별); **관행** = 지침 또는 특정 산업·조직에서 보고된 방식; **실증** = 특정 표본·조건의 측정 결과; **제안** = 우리 시스템을 위한 설계 선택; **미확정** = 보편화·효과 크기·인과성 등을 입증할 자료 부족.
- 가정: RDF 기반 그래프, 산출물의 불변 버전 및 작업별 동기화를 도입할 수 있다. 실제 기존 클래스·속성·식별자 규칙을 읽어 마이그레이션한 것은 아니다. 예제 ID, 임계값, 그래프 이름은 설명용이며 운영 데이터가 아니다.

## 0. 요약 및 최종 선택

**추천하는 고전적 골격은 Bala Ramesh와 Matthias Jarke의 2001년 요구사항 추적성 참조모형(Toward Reference Models for Requirements Traceability)이다.** 이 모형은 추적 대상(Object), 이해관계자(Stakeholder), 기록 출처(Source)를 구분하고, 단순 추적과 풍부한 추적의 참조모형을 제시한다. 풍부한 모형에는 요구 관리, 설계 배정, 준수 검증, 결정 근거 관리가 포함된다. 이론적으로 가능한 모든 연결을 먼저 정한 것이 아니라 26개 소프트웨어 개발 조직의 실무 조사에 기반했다는 점이 우리 문제와 부합한다. [정립·실증의 범위] Ramesh & Jarke, 2001, IEEE Transactions on Software Engineering 27(1), 58–93. https://doi.org/10.1109/32.895989 ; 저자 선행 원고(1999): https://csis.pace.edu/~marchese/CS775/Papers/Ram_Jar.pdf

그 참조모형을 그대로 전부 구현하기보다는 다음을 결합한다.

| 역할 | 채택 근거 | 우리 시스템에서의 선택 |
|---|---|---|
| 추적 대상 및 링크 계열 | Ramesh–Jarke, 2001, https://doi.org/10.1109/32.895989 | 기본 TIM(Traceability Information Model, 추적성 정보모형)의 골격 |
| 요구 명세 이전/이후 | Gotel–Finkelstein, 1994, https://discovery.ucl.ac.uk/id/eprint/749/ | 발화→필요→요구사항 생성과 요구사항→설계→구현→검증을 모두 관리 |
| 추적할 범위 선택 | Lago–Muccini–van Vliet, 2009, https://doi.org/10.1016/j.jss.2008.08.026 | 목적별 핵심 경로만 의무화 |
| 링크 논리 | Goknil 등, 2011, https://doi.org/10.1007/s10270-009-0142-3 | 방향·관계별 논리 및 허용 합성 규칙 |
| 통제·출처·변경 | NASA SE Handbook §6.2, https://www.nasa.gov/reference/6-2-requirements-management/ | 기준선·출처·독립 검토·고아 요구 관리 |
| 교환 가능한 관계 및 버전 | OASIS OSLC RM/QM/Configuration Management, https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/requirements-management-vocab.html ; https://docs.oasis-open-projects.org/oslc-op/qm/v2.1/os/quality-management-vocab.html ; https://docs.oasis-open-projects.org/oslc-op/config/v1.0/oslc-config-mgt.html | 명확한 관계 명칭, 테스트 명세와 결과 분리, 개념 ID와 버전 ID 분리 |
| 그래프 구현 | W3C RDF, PROV-O, SHACL, SPARQL, https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/sparql11-query/ | 출처가 붙은 관계, 기계 판정, 버전별 질의 |

중요한 결정은 **링크가 존재한다는 사실, 연결의 의미가 타당하다는 판단, 요구사항을 실제로 충족했다는 검증 결과, 최종 채택 결정은 서로 다른 사실**로 관리하는 것이다. 문자열 검색이나 벡터 유사도는 추적 후보를 찾는 용도로만 쓴다. 설계에 요구 ID가 적혀 있다고 해서 구현·시험의 충족성이 자동 성립하지 않게 한다. 이 구분은 위 문헌을 바탕으로 한 우리 시스템의 설계 제안이지 기존 논문이 동일한 AI 개발 환경에서 입증한 결론은 아니다.

## 1. 요구사항 추적성의 정의와 고전 모형

### 1.1 Gotel–Finkelstein: 명세 전후를 분리해야 한다

[정립] Gotel, O. C. Z.; Finkelstein, A. C. W. (1994), “An Analysis of the Requirements Traceability Problem”, 1st IEEE International Conference on Requirements Engineering, 94–101. DOI: https://doi.org/10.1109/ICRE.1994.292398 ; UCL 서지 및 공개 원문: https://discovery.ucl.ac.uk/id/eprint/749/ ; https://discovery.ucl.ac.uk/id/eprint/749/1/2.2_rtprob.pdf

논문의 정의를 한국어로 옮기면 요구사항의 기원에서 출발하여 개발·명세·배포·사용 및 그 사이의 지속적인 개선과 반복을 양방향으로 설명하고 따라갈 수 있는 능력이다. 원문 §5.2는 요구사항이 요구 명세(RS, requirements specification)에 포함되는 시점을 경계로 두 종류를 구별한다.

| 구분 | 다루는 내용 | 앞으로 따라가기 | 뒤로 따라가기 |
|---|---|---|---|
| Pre-RS traceability | 명세에 포함되기 전 요구사항의 생성 | 발화·자료·이해관계자 의견 → 도출된 요구사항 | 요구사항 → 필요·출처·논의·가정·결정 근거 |
| Post-RS traceability | 명세에 포함된 결과로 발생하는 요구사항의 배치·실현 | 요구사항 → 설계·코드·시험·배포 | 구현·시험·결함 → 요구사항·기준선 |

이는 두 축의 구분이다. pre/post는 명세 기준의 생애주기 위치이고 forward/backward는 탐색 방향이다. pre를 backward의 동의어, post를 forward의 동의어로 쓰면 안 된다. [정립] https://discovery.ucl.ac.uk/id/eprint/749/1/2.2_rtprob.pdf (§5.2–5.4)

[실증] 1994년 연구는 100명 넘는 실무자가 참여한 조사와 지원 기술 평가를 바탕으로, 당시 추적성 문제의 상당 부분이 명세 이전 단계의 기록 부족에서 기인했다고 보고했다. 기록을 만드는 사람과 후에 사용하는 사람이 다르다는 이해관계 불일치도 지적했다. 이는 현재 AI 팀의 문제를 이해하는 역사적 근거이지, AI 시대 전체의 실패 비율을 추정할 표본은 아니다. https://discovery.ucl.ac.uk/id/eprint/749/

[제안] 발화는 요구사항 그 자체가 아니다. 예를 들어 “실험 결과가 바뀌었으면 알아서 판을 다시 칠해”는 원본 Request/Utterance로 보존한다. 그 발화에서 도출한 Need에는 사용자가 왜 변경을 알아야 하는지를 기록하고, RequirementVersion에는 변경 판단 대상, 비교 기준 버전, 색 상태, 예외, 관측 가능한 결과와 합격 기준을 적는다. 사용자 말에 없는 동작은 추정으로 표시한다. 최종 승인 또는 보류의 근거도 버전 단위로 연결한다. 근거: https://discovery.ucl.ac.uk/id/eprint/749/ ; https://www.nasa.gov/reference/6-2-requirements-management/

### 1.2 Ramesh–Jarke: 실증적 참조모형

[정립] Ramesh, Bala; Jarke, Matthias (2001), “Toward Reference Models for Requirements Traceability”, IEEE Transactions on Software Engineering 27(1), 58–93. https://doi.org/10.1109/32.895989 ; 저자 원고 https://csis.pace.edu/~marchese/CS775/Papers/Ram_Jar.pdf

저자 선행 원고(1999) §3 및 그림 1을 기준으로 해석한 기본 메타모형은 다음과 같다.

~~~mermaid
flowchart TD
  A[STAKEHOLDER 이해관계자] -->|HAS ROLE IN| O[OBJECT 추적 대상]
  A -->|MANAGES| S[SOURCE 기록 출처]
  S -->|DOCUMENTS| O
  O -->|TRACES TO| O2[OBJECT 다른 추적 대상]
~~~

이 그림에서 TRACES TO는 일반 관계의 자리를 표현한다. 실제 추적에 쓸 구체적인 의미는 세분화된 관계로 정의해야 한다. 예컨대 요구사항, 가정, 결정, 설계, 부품, 대안, 결정 근거가 Object가 되고, 파일·문서·회의 기록 등의 Source가 이 개념을 기록한다. 우리 시스템에서는 생성자·수정자·검토자·판정자 등을 Stakeholder 역할의 세분화로 보고, 에이전트와 사람을 Agent 하위 유형으로 둘 수 있다. 마지막은 우리 설계 선택이다. https://csis.pace.edu/~marchese/CS775/Papers/Ram_Jar.pdf ; https://www.w3.org/TR/prov-o/

원 논문은 저수준(low-end)과 고수준(high-end) 사용 양상을 구별한다. 저수준 모형에서는 요구 간 도출, 구성요소 배정·충족, 검증 절차 연결 등 제한된 관계가 중심이다. 고수준 모형에서는 요구사항 관리, 설계 배정, 준수 검증 및 근거 관리로 기능이 확대된다. 저수준과 고수준은 LLM의 지능 등급이나 조직 규모를 뜻하지 않는다. 조사에서 관찰한 추적 관행의 유형이며 동일 조직 안에서도 분야별 성숙도가 다를 수 있다. https://doi.org/10.1109/32.895989 ; https://csis.pace.edu/~marchese/CS775/Papers/Ram_Jar.pdf (§4–5)

| 원 모형의 관계 계열 | 의미(한국어 해석) | 우리 그래프의 예 |
|---|---|---|
| Satisfaction | 시스템 또는 산출물이 요구를 충족하는지 추적 | designSatisfies, plannedVerification, verifiedByAssessment |
| Dependency | 산출물 간 의존성 및 영향 추적 | requires, dependsOn, allocatedTo |
| Evolution | 생애주기에서 대상이 변화·도출된 이력 추적 | supersedes, derivedFrom, changedBy |
| Rationale | 왜 특정 산출물·결정·대안이 생겼는지 추적 | addresses, justifiedBy, selects, rejects |

위 4개 계열은 원 모형의 범주를 요약한 것이며 우측 속성명은 로컬 제안이다. 특히 원 논문의 그림별 화살표 표기를 우리 이름에 기계적으로 복사하지 않고, 아래 §4에서 별도의 정규 방향을 선언한다. https://csis.pace.edu/~marchese/CS775/Papers/Ram_Jar.pdf (§7) ; https://doi.org/10.1109/32.895989

[제안] 우리 팀에는 저수준 모델만으로 부족하다. 코드와 요구 ID를 연결하더라도 왜 요구가 생겼는지, 어떤 대안을 버렸는지, 무엇이 최종 판정의 근거인지를 보존하지 못하기 때문이다. 그렇다고 고수준 모형의 모든 세부 관계를 곧바로 도입할 이유도 없다. 고수준 참조모형을 개념적 기반으로 삼고, 핵심 경로를 정해 필요한 부분만 구현한다.

### 1.3 Lago–Muccini–van Vliet: 목적별 핵심 추적 경로

[정립·관행] Lago, Patricia; Muccini, Henry; van Vliet, Hans (2009), “A Scoped Approach to Traceability Management”, Journal of Systems and Software 82(1), 168–182. https://doi.org/10.1016/j.jss.2008.08.026 ; 출판사 https://www.sciencedirect.com/science/article/pii/S0164121208002033 ; 저자 기관 https://research.vu.nl/en/publications/a-scoped-approach-to-traceability-management/

모든 산출물의 모든 관계를 추적하는 대신, 이해관계자의 특정 업무에 필요한 핵심 경로(core traceability paths)를 정하는 방식이다. 연구는 소프트웨어 제품군과 소프트웨어 프로세스 관리 두 예를 제시했다. 릴리스 계획 산업 사례에서는 이 접근을 지원한 신규 프로젝트의 진행 시간이 이전 프로젝트보다 짧아졌다고 보고했다. 공개 출판사 소개와 기관 초록에서 확인한 결과이며, 정확한 표별 효과 크기 및 통제 조건은 전문을 충분히 확보하지 못해 **not found**로 둔다.

[제안] 다음 다섯 가지 질문에서 출발한다. 요구사항·설계·코드·검증의 모든 쌍을 직접 연결하는 것이 아니라 각 질문의 최소 근거 경로만 필수로 만든다.

| 질의 목적 | 반드시 답해야 하는 질문 | 최소 경로(논리적 이동 순서) |
|---|---|---|
| 기원 감사 | 왜 이 요구가 생겼나? | 요구 버전 → 필요 → 발화 → 원본 출처 |
| 변경 영향 | 무엇을 다시 판단해야 하나? | 변경된 버전 ← 의존 설계 ← 구현; 요구 버전 ← 검증 명세 ← 시험 결과 |
| 설계·구현 추적 | 설계 조각이 어디에 구현되었나? | 요구 버전 ← 설계 ← 구현 위치 |
| 검증·채택 | 무엇이 합격 근거인가? | 요구 버전 ← 검증 의무 ← 시험 결과 ← 독립 판정 |
| 결정 기억 | 왜 그 대안으로 정했나? | 요구 버전 ← 결정 → 근거·대안; 결정 ← 설계 |

표는 우리 용도의 제안이며 화살표 이동과 실제 저장 술어 방향은 §4에 정의한다. 출처: https://doi.org/10.1016/j.jss.2008.08.026 ; https://doi.org/10.1109/32.895989

### 1.4 TIM의 현대적 확인

[정립·실증] Steghöfer, Jan-Philipp; Koopmann, Björn; Becker, Jan Steffen; Törnlund, Mikaela; Ibrahim, Yulla; Mohamad, Mazen (2021), “Design Decisions in the Construction of Traceability Information Models for Safe Automotive Systems”, IEEE RE 2021, 185–196. https://doi.org/10.1109/RE51729.2021.00024 ; https://research.chalmers.se/en/publication/530430

TIM은 추적할 산출물의 유형, 관계의 유형, 다중성(multiplicity) 같은 제약을 명시하는 모형이다. 이 연구는 자동차 안전 관련 TIM 두 사례와 문헌의 비교를 통해 모형 설계의 주요 의사결정을 조사했다. 특정 도메인에서 목적에 맞는 TIM을 고르는 일이 중요하다는 근거이지 동일한 관계 세트가 모든 팀에서 최적이라는 증명은 아니다.

[제안] TIM 버전 자체를 기준선에 포함한다. 요구사항 변경과 관계 의미 변경은 다른 종류의 변경이다. 예를 들어 implements의 의미를 부분 구현에서 완전 충족으로 변경하는 것은 단순 리네임이 아니다. 기존 링크를 새 의미로 해석하기 전에 마이그레이션·재검토가 필요하다.

## 2. 표준 및 지침: 관계 의미, 다중성, 검증

### 2.1 NASA 요구사항 관리 지침

[관행·권위 지침] NASA Systems Engineering Handbook §6.2 Requirements Management, 웹 페이지 최종 갱신 2023-07-26. https://www.nasa.gov/reference/6-2-requirements-management/

NASA 지침은 요구사항의 분해와 배정, 양방향 추적성, 기준선 변경 통제를 요구관리 활동의 중심에 둔다. 특히 §6.2.1.2.3은 문서화한 요구의 출처 또는 부모 요구를 기록하고, 스스로 도출한 요구(self-derived requirement)라면 상위 요구의 책임자와 합의를 구하는 절차를 설명한다. 가능한 경우 추적 관계를 독립적으로 평가하고, 부모 요구가 여러 하위 요구에 의해 완성되는 상황을 고려하라고 권고한다. 요구 출처가 없고 승인된 자체 도출도 아닌 경우 추적 오류 또는 불필요한 기능 추가를 조사한다.

NASA의 양방향 추적 정의는 특히 부모와 배정된 자식 요구를 따라갈 수 있는 능력을 포함한다. 문서·설계·시험 사이의 관계도 관리 활동의 범위다. 양방향이라고 물리적으로 두 RDF 간선을 독립 작성해야 한다는 뜻은 아니다. 우리 방식에서는 한 방향의 정본을 보관하고 역방향 질의를 제공한다. 근거 및 적용 차이: https://www.nasa.gov/reference/6-2-requirements-management/ ; https://www.w3.org/TR/sparql11-query/

### 2.2 OASIS OSLC의 공개 관계 어휘

[정립·규격] OASIS Open, OSLC Requirements Management v2.1 Part 2, Vocabulary (2021), https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/requirements-management-vocab.html

다음은 RM 어휘에서 사용하는 실제 속성명과 방향을 한국어로 설명한 것이다. namespace: http://open-services.net/ns/rm#

| 속성 | RDF 주어 → 목적어 | 관계의 요지 |
|---|---|---|
| decomposes | 분해하는 엔터티 → 분해되는 엔터티 | 하위 요구들의 집합 등이 상위 요구를 분해 |
| decomposedBy | 상위 → 분해하는 엔터티 | 위의 반대 방향 |
| satisfies | 충족하는 엔터티 → 충족 대상 | 예: 시스템 요구가 사용자 요구를 충족 |
| satisfiedBy | 충족 대상 → 충족하는 엔터티 | 위의 반대 방향 |
| elaborates / specifies | 구체화하는 엔터티 → 대상 | 예: 모델 요소가 요구를 구체화 |
| implementedBy | 요구 등 → 구현에 필요한/바람직한 엔터티 | 구현 연결; 그 자체로 시험 합격은 아님 |
| constrains | 제약하는 엔터티 → 제약 대상 | 예: 안전 요구가 기능 요구를 제약 |
| constrainedBy | 제약 대상 → 제약하는 엔터티 | 위의 반대 방향 |
| trackedBy | 요구 등 → 진화 관리 엔터티 | 예: 변경 요청이 요구를 관리 |
| validatedBy | 요구 등 → 검증/타당화에 관한 엔터티 | 예: 요구 집합과 시험 계획 연결 |

이 어휘의 예시·설명은 로컬 시스템에서 채택할 관계의 출발점이다. OSLC가 위 모든 연결의 추이성이나 우리식 승인 조건을 선언한다고 해석해서는 안 된다. https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/requirements-management-vocab.html

[정립·규격] OSLC Quality Management v2.1 Part 2, Vocabulary (2022)는 Test Case, Test Script, Test Execution Record, Test Result 등을 구별하고, runsTestCase, executesTestScript, producedByTestExecutionRecord, reportsOnTestCase, validatesRequirement 등의 관계를 기술한다. 따라서 시험 설계, 실행, 결과를 별개 산출물로 모델링할 근거가 있다. https://docs.oasis-open-projects.org/oslc-op/qm/v2.1/os/quality-management-vocab.html

[제안] OSLC는 교환용 의미를 참고하되 내부 adoption·verification 관계는 더 좁게 정의한다. OSLC validatesRequirement가 시험 사례와 요구를 연결한다 해도 실제 특정 버전의 코드가 합격했다고 해석하지 않는다. 또한 verification(명세 충족 확인)과 validation(의도·필요에 부합하는지 판단)을 내부 판정에서 구별한다. NASA는 두 결과를 요구 데이터베이스에 매핑하는 활동을 설명한다. https://www.nasa.gov/reference/6-2-requirements-management/ ; https://docs.oasis-open-projects.org/oslc-op/qm/v2.1/os/quality-management-vocab.html

### 2.3 버전 및 변경의 의미

[정립·규격] OASIS OSLC Configuration Management v1.0의 개념 자원(concept resource)은 특정 버전과 독립된 산출물 정체성이고, 버전 자원(version resource)은 구체적인 상태를 나타낸다. Configuration은 구성요소에 포함된 자원의 특정 버전들을 식별한다. 개념 URI를 읽을 때 configuration context에 의해 버전이 결정될 수 있다. 버전 자원과 개념 자원의 연결은 dcterms:isVersionOf를 사용한다. https://docs.oasis-open-projects.org/oslc-op/config/v1.0/oslc-config-mgt.html ; https://docs.oasis-open-projects.org/oslc-op/config/v1.0/ps01/versioned-resources.html ; https://docs.oasis-open-projects.org/oslc-op/config/v1.0/config-resources.html

[제안] 우리 시스템의 개념 ID R-017은 기능 정체성이고 R-017@3은 특정 요구 내용이다. 링크의 정본 및 검증 결과에는 개념 ID만 저장하지 말고 버전 URI를 박는다. 이 선택은 OSLC의 일반적인 개념 URI 중심 링크 운용과 동일하다고 주장하는 것이 아니라, 감사 재현성을 높이기 위해 로컬에서 더 엄격한 규칙을 부여한 것이다.

## 3. 효과, 유지 비용, 실제 채택: 실증 근거와 한계

### 3.1 연구별 증거표

| 연구·연도·발표처 | 실제 관측 또는 설계 | 결과 | 해석상 제한·출처 |
|---|---|---|---|
| Gotel & Finkelstein, 1994, ICRE | 100명 이상 실무자 조사와 도구 평가 | pre-RS 부실이 당시 핵심 문제로 확인 | 관찰·정성적 진단; 인과 효과량 아님. https://discovery.ucl.ac.uk/id/eprint/749/ |
| Ramesh & Jarke, 2001, IEEE TSE | 26개 주요 개발 조직의 인터뷰 및 집단 논의, 사례 검증 | 서로 다른 추적 관행을 토대로 참조모형 구성 | 참조모형을 쓰면 생산성이 몇 % 오른다는 비교 실험은 아님. https://doi.org/10.1109/32.895989 |
| Egyed, Grünbacher & Biffl, 2007, IEEE RE | 세 사례의 가치 기반 추적 | 먼저 링크를 확보하고 가치에 따라 정교화하는 전략을 제안 | 세 사례에 기반; 비용 최적점 일반화 불가. https://repositum.tuwien.at/handle/20.500.12708/52102 |
| Lago, Muccini & van Vliet, 2009, JSS | 제품군 예제 및 네덜란드 소규모 IT 기업의 릴리스 계획 사례 | 목적별 핵심 경로 활용 사례, 신규 프로젝트 기간 개선 보고 | 관찰된 개선 방향 확인, 정량 효과 및 모든 교란 요인: not found. https://doi.org/10.1016/j.jss.2008.08.026 ; https://www.sciencedirect.com/science/article/pii/S0164121208002033 |
| Goknil, Kurtev, van den Berg & Veldhuis, 2011, SoSyM | 요구 모델의 관계 논리·도구, 사례 | 관계 추론 및 오류 검출, 수정 후 주어진 118개 관계에서 112개 새 관계 추론 | 추론 수는 링크 정확도·현장 생산성 보증이 아님. https://publications.uni.lu/bitstream/10993/12556/1/art%253A10.1007%252Fs10270-009-0142-3.pdf |
| Mäder & Egyed, 2012, ICSM | 학생 52명, 2개 프로젝트의 실제 유지보수 유형 과제 총 315건 | 추적 지원 시 논문 표현으로 평균 21% 더 빠름, 올바른 해법 평균 60% 더 많음 | 특정 시스템과 과제, 실제 장기 운영 비용 아님. https://www.patrickmaeder.de/pdf/ICSM2012_maeder_egyed_AssessingEffectOfRequirementsTraceability.pdf ; https://doi.org/10.1109/ICSM.2012.6405269 |
| Mäder & Gotel, 2012, Information and Software Technology, “Towards automated traceability maintenance” | UML 모델 수정 과제; 학생 16명을 8명씩 배정, 미완료자 각 그룹 1명 제외 | 반자동 도구 그룹의 추정 수작업량이 대조군의 29%; 링크 갱신 정확도 측정 차이는 유의하지 않음 | 작업시간 직접 측정이 아닌 가중 작업수. https://pmc.ncbi.nlm.nih.gov/articles/PMC3587459/ |
| Mäder & Egyed, 2015, Empirical Software Engineering 20(2), 413–441 | 71명, 2개 프로젝트 유지보수 과제; 종이에 해법 작성 | 논문 표현으로 평균 24% 더 빠름, 올바른 해법 평균 50% 더 많음 | 2012 연구와 별개의 독립 재현이라고 간주하지 않음. https://doi.org/10.1007/s10664-014-9314-z ; https://research.jku.at/en/publications/do-developers-benefit-from-requirements-traceability-when-evolvin/ |
| Steghöfer 등, 2021, IEEE RE | 자동차 안전 관련 TIM 두 사례와 문헌 비교 | TIM 설계 결정 및 목적 적합성 분석 | ISO 26262 관련 사례의 시사점; AI 팀 직접 효과량 아님. https://doi.org/10.1109/RE51729.2021.00024 |
| Tian, Wang, Liang, Wang, Khan & Babar, 2021, Journal of Software: Evolution and Process 33(10), e2374 | 2000년~2020년 5월 연구 63건의 매핑 연구 | 11개 유지·진화 활동, 주요 이익은 변경 관리 지원, 주된 비용은 링크 생성·유지 | 강한 산업 실증이 더 필요하다는 저자 결론. https://doi.org/10.1002/smr.2374 ; https://arxiv.org/abs/2108.02133 |
| Ruiz, Hu & Dalpiaz, 2023, Requirements Engineering 28, 619–637 | 온라인 설문 55명, 후속 심층 인터뷰 14명(8명 설문 응답자와 중복) | 47명은 때때로 또는 항상 추적 사용; 비용은 장벽이나 응답자는 예상 효익을 높게 평가 | 자발적 표본의 자기 보고; 전 산업 보급률이 아님. https://doi.org/10.1007/s00766-023-00408-9 |
| Ahrens & Nagel, 2023, IEEE RE 77–88 | 실무자 20명 인터뷰 | 추적 실무의 수작업 부담·도구 지원 및 자동 수집 요구 조사 | 안구 추적의 광범위한 경제 효과를 입증한 연구가 아님. https://doi.org/10.1109/RE57278.2023.00017 ; https://research.uni-hannover.de/en/publications/all-eyes-on-traceability-an-interview-study-on-industry-practices/ |

위 수치들은 각 연구의 표본·분모를 유지했다. “빠름”과 “더 많은 올바른 해법”은 저자가 초록에서 사용한 비교 표현으로, 성공률이 각각 21 또는 60 퍼센트포인트 올랐다는 뜻이 아니다. 2015년 수치도 실제 구현·배포의 시간 단축을 뜻하지 않는다. 우리 에이전트의 속도나 비용 절감 예상값으로 사용해서는 안 된다. https://doi.org/10.1109/ICSM.2012.6405269 ; https://doi.org/10.1007/s10664-014-9314-z

### 3.2 측정된 채택률과 잘못된 분모

Ruiz 등(2023)의 설문 §4, Table 3을 기준으로 한다. 55명 중 47명이 때때로 또는 항상 추적을 사용한다고 응답했다. 따라서 이 표본에서의 사용 응답 비율은 다음과 같다.

$$
A_{\text{survey}}=\frac{47}{55}\approx 0.8545=85.45\%.
$$

이는 링크가 하나라도 있는 응답자의 자기보고 비율이며 완전한 TIM을 운용하는 비율이 아니다. 47명에 대한 복수응답 질문에서 예상 효익 57%, 의무 48%가 채택 이유로 보고되었다. 각각의 분모는 사용 응답자 47명이며 이유가 중복 선택되므로 합계가 100%일 필요는 없다. 원 논문은 55명 표본의 지역·기업 규모·개발 방식 편중을 한계로 기술한다. https://link.springer.com/article/10.1007/s00766-023-00408-9 (§4, §6.2)

[미확정] 고수준 Ramesh–Jarke TIM을 실제 도입한 전체 산업의 비율, 명세 이전·이후 모두를 버전 단위로 관리하는 조직 비율, 한 명의 승인자와 여러 AI 에이전트로 구성된 팀에서의 도입률: **not found**. 공개 연구의 응답자 사용률을 이 수치의 대체값으로 사용하지 않는다.

### 3.3 유지 작업량의 실제 수식: Mäder–Gotel (2012)

원 논문 §6.3.1의 지표를 보존한다. 반자동 도구 조건은 tM, 대조군은 no-tM이다. 링크 생성 및 삭제를 합산한 수작업 횟수는

$$n_M=n_{M+}+n_{M-}.$$

$$
\mathrm{rel.}\,n_M(tM)=
\frac{n_M(tM)-n_M(no\!-\!tM)}
     {n_M(no\!-\!tM)}\times 100\%.
$$

10명의 보조 실험에서 수작업 링크 생성 시간과 삭제·사용자 상호작용 시간에 대해 다음 근사 관계를 얻었다.

$$t_{M+}\approx 2t_{M-}\approx 2t_{UI}.$$

따라서 논문의 상대 작업량 근사는

$$
\mathrm{rel.}\,E(tM)=
\frac{n_{M+}(tM)+0.5n_{M-}(tM)+0.5n_{UI}(tM)}
{n_{M+}(no\!-\!tM)+0.5n_{M-}(no\!-\!tM)}.
$$

- n_M+ : 수동으로 추가한 관계의 수(건).
- n_M- : 수동으로 삭제한 관계의 수(건).
- n_UI : 도구와의 사용자 상호작용 수(건).
- t_M+, t_M-, t_UI : 각각 관계 추가, 삭제, 사용자 응답의 소요 시간(같은 시간 단위).
- rel. n_M : 대조군 대비 수작업 건수의 상대 변화율(%).
- rel. E : 대조군 대비 가중 수작업량의 비율(무차원).
- 분모가 0인 경우 상대값을 계산하지 않는다.

원문은 전체 과제에서 rel. E = 29%를 보고했다. 이에 따른 감소 추정량은 71%다. 그러나 실제 소요시간을 직접 분리 측정한 값이 아니다. 특히 자동화를 사용한 그룹은 일부 과제에서 수동 보완을 놓쳤으며, 두 조건 간 정확도·재현율 차이는 통계적으로 유의하지 않았다. 초기 링크 오류가 큰 프로젝트와 규칙 누락 상황에는 적용을 주의하라고 논의한다. [실증·한계] https://pmc.ncbi.nlm.nih.gov/articles/PMC3587459/ (§6.3–7)

우리 시스템의 시사점은 자동 동기화와 규칙 검증이 보완 대상의 식별을 도울 수 있지만, 자동화가 처리하지 않은 누락을 에이전트가 알아서 해결했다고 간주할 수 없다는 것이다. 작업 완료 화면에 자동 생성·사람/검토 에이전트 확인·미해결 링크를 따로 나타낸다. [제안]

### 3.4 경제성은 별도 실험으로 판정할 문제

[미확정] 특정 TIM의 도입이 모든 상황에서 수익을 낸다는 결론, 적절한 링크 수의 보편적 상한, 소규모 AI 팀에서의 순비용 절감율, 요구 1건당 최적 간선 수: **not found**. 매핑 연구의 산업 실증 부족 및 가치 기반 추적 연구를 근거로 이를 열린 문제로 둔다. https://doi.org/10.1002/smr.2374 ; https://repositum.tuwien.at/handle/20.500.12708/52102

[제안] 같은 단위를 사용해 비교한다. 비교 단위는 한 작업 또는 한 릴리스이며 다음은 우리 측정 모형이다.

$$
\Delta C=C_{\mathrm{control}}-
(C_{\mathrm{task}}+C_{\mathrm{capture}}+C_{\mathrm{maint}}+C_{\mathrm{review}}+C_{\mathrm{infra}}).
$$

- C_control: 대조군의 동일 작업 전체 비용.
- C_task: TIM을 쓴 그룹의 개발·시험 자체 비용.
- C_capture, C_maint: 링크 생성·유지 비용.
- C_review: 근거 검토·오류 수정 비용.
- C_infra: 해당 기간에 배분한 저장·실행·도구 비용.
- 모든 항은 원 또는 동일한 인시 환산 단위로, 중복 계상하지 않는다. 양의 ΔC가 순절감이다. 품질은 별도 지표(오판·회귀·누락률)로 보고한다.

통제군은 기존 문자열 기반 조회 방식, 처리군은 typed/versioned TIM 방식이다. 동일 과제, 동일 저장소 초기 스냅샷, 동일 시험 계약, 모델 및 실행 조건을 고정하고 순서를 교차하거나 독립 복제한다. 변경 영향의 누락, 근거가 없는 채택, 작업시간과 사람 검토시간을 따로 기록한다. 실제 시행하지 않았으므로 효과 크기는 not found. 방법의 동기: https://doi.org/10.1007/s10664-014-9314-z ; https://pmc.ncbi.nlm.nih.gov/articles/PMC3587459/

## 4. 우리 시스템의 관계 계약: 의미, 방향, endpoint, 다중성

이 절은 문헌의 완전한 원형을 재현하는 것이 아니라 **도입 제안 TIM v0.1**이다. 근거는 고전 참조모형, 목적별 경로, 관계 논리, NASA 및 OSLC이다. https://doi.org/10.1109/32.895989 ; https://doi.org/10.1016/j.jss.2008.08.026 ; https://doi.org/10.1007/s10270-009-0142-3 ; https://www.nasa.gov/reference/6-2-requirements-management/ ; https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/requirements-management-vocab.html

### 4.1 용어집(Glossary) 및 추적 대상

| 유형 | 정의 및 최소 식별 근거 |
|---|---|
| Utterance | 원래 채팅 발화. 메시지 ID, 발화자 ID, 시각, 원문 또는 원문 위치·해시 |
| StakeholderNeedVersion | 이해관계자가 원하는 결과 또는 해결할 문제의 특정 버전. 필요 설명·소유자·문맥·근원 |
| GoalVersion | 달성하고자 하는 상태 또는 목적의 특정 버전. 측정 가능하면 목적 지표, 범위, 제약·성공 조건 |
| RequirementConcept | 버전에 독립적인 요구의 논리 정체성 |
| RequirementVersion | 특정 시점에 검증 가능한 요구문 및 조건. 개념 ID, 버전 ID, 본문, 적용 범위, 수용 기준, 근원 |
| DecisionVersion | 어떤 대안을 선택·보류·거절했는지의 변경 불가능한 결정 기록 |
| Rationale | 결정이나 도출을 정당화하는 주장·가정·근거 문서. 결정과 분리 |
| Alternative | 비교 대상으로 검토한 선택지. 선택되지 않아도 남겨야 할 근거를 보존 |
| DesignVersion | 요구 구현에 관한 설계 조각의 특정 버전. 설계 계약·경계·입출력·관련 요구 및 근거 |
| ImplementationVersion | 구현 위치와 정확한 코드 버전. 저장소, 커밋, 경로, 심벌 및 필요 시 blob/hash |
| VerificationObligationVersion | 하나의 요구를 검증하기 위한 구체적 의무. 기준, 방법, 조건, 기대값 및 비교 규칙 |
| TestCaseVersion | 의무를 시험·분석·검사·시연 등으로 다루는 절차의 특정 버전 |
| TestRun | 특정 절차와 대상 버전·환경을 사용한 실행 활동 |
| TestResult | 관측값·비교·상태 및 원본 실행 기록을 담은 산출물 |
| Assessment | 하나의 검증 의무에 대한 pass/fail/unknown 등 근거 판정. 실행 사실과 구별 |
| AdoptionVerdict | 특정 변경 묶음 또는 기준선의 최종 채택·거절·보류 판정 |
| ChangeSet / Baseline | 변경 묶음 / 특정 구성의 승인된 스냅샷 |
| Agent | 역할을 가진 사람 또는 소프트웨어 에이전트의 실제 실행 주체 ID |
| Source | 원본 로그·문서·커밋·시험 파일 등 추적 대상의 근거가 있는 기록 |

목표는 구현 방법과 구별하며, 요구사항은 검증 가능한 계약을 뜻한다. 예를 들어 “검토 시간을 줄인다”는 목표이지만 얼마나 줄일지, 어떤 상황에서, 어떤 결과가 적합한지는 별도 요구 또는 측정 계획에 포함한다. 위 용어들은 우리 시스템에 맞춘 정의다. 기반: https://csis.pace.edu/~marchese/CS775/Papers/Ram_Jar.pdf ; https://discovery.ucl.ac.uk/id/eprint/749/ ; https://docs.oasis-open-projects.org/oslc-op/qm/v2.1/os/quality-management-vocab.html

### 4.2 정규 방향 및 cardinality 표

아래 A→B는 저장 술어의 정규 방향이다. 역질의를 지원하지만 역관계를 별도로 독립 저장하지 않는다. 다중성 m..n은 **하나의 A가 연결할 수 있는 서로 다른 B의 수**이며 역다중성은 하나의 B를 가리키는 서로 다른 A의 수다. *는 상한 미지정이다. 표의 최소 다중성은 원칙적으로 활성화 또는 채택 게이트에서 적용한다. 초안과 보류 상태는 누락 진단만 수행한다. 제시한 다중성 값은 보편적 표준 수치가 아니라 우리 정책 초안이다.

| 정규 술어 | A → B | A당 B / B당 A | 의미와 필수 증거 |
|---|---|---|---|
| expresses | Utterance → NeedVersion | 0..* / 0..* | 발화 일부가 해당 필요를 표현; 원문 span 및 해석 이유. 채팅 기원 Need는 역방향 1..* |
| hasSource | NeedVersion 또는 기타 ArtifactVersion → Source | 1..* / 0..* | 원문 위치·버전·해시. Source 자체에는 소급 적용하지 않음 |
| motivates | NeedVersion → GoalVersion | 0..* / 0..* | 필요를 목표로 삼는 해석과 범위 |
| derivedFromNeed | RequirementVersion → NeedVersion | 0..* / 0..* | 필요에서 요구가 도출된 이유와 수용 기준 |
| advancesGoal | RequirementVersion → GoalVersion | 0..* / 0..* | 목표에 어떻게 기여하는지; 완전 달성 주장 아님 |
| derivedFromRequirement | RequirementVersion → RequirementVersion | 0..* / 0..* | 도출·배정 근거, 같은 기준선 호환성 |
| authorizedSelfDerivedBy | RequirementVersion → DecisionVersion | 0..* / 0..* | 자체 도출의 필요성·상위 책임자의 동의 |
| refines | RequirementVersion → RequirementVersion | 0..* / 0..* | 주어가 더 구체화; 전체 논리 함의와 개념 차이 검토 |
| containsReq | RequirementVersion → RequirementVersion | 0..* / 0..* | 전체 요구가 부분 요구를 포함; 분해 집합의 완전성은 별도 |
| requires | RequirementVersion → RequirementVersion | 0..* / 0..* | A 충족이 B 충족을 필요로 함; §5의 엄격 의미 |
| conflictsWith | RequirementVersion → RequirementVersion | 0..* / 0..* | 동일 조건에서 동시 충족 불가; 반례 또는 논증 |
| isVersionOf | RequirementVersion → RequirementConcept | 1..1 / 1..* | 동일 개념에 대한 불변 버전 식별 |
| supersedes | ArtifactVersion → ArtifactVersion | 0..* / 0..* | 같은 개념·분기 이력에서 새 버전이 구 버전을 대체; 변경 이유. 이력을 비순환으로 유지 |
| addresses | DecisionVersion → RequirementVersion | 0..* / 0..* | 어떤 요구의 쟁점을 결정했는지 |
| justifiedBy | DecisionVersion → Rationale | 1..* / 0..* | 근거의 명시적 주장, 관련 출처·가정 |
| selects / rejects | DecisionVersion → Alternative | 0..* / 0..* | 선택/거절 및 이유; 선택형 결정은 채택 대안 최소 1건 또는 보류 사유 |
| basedOnDecision | DesignVersion → DecisionVersion | 0..* / 0..* | 설계 조각이 결정에 따르는 구체적 부분 |
| designSatisfies | DesignVersion → RequirementVersion | 0..* / 0..* | 설계상 충족 주장. 합격 기준별 설계 설명; 부분 기여는 범위를 명시 |
| allocatedTo | RequirementVersion → DesignVersion | 0..* / 0..* | 해당 설계에 책임 배정; 구현 및 실제 충족과 별개 |
| implements | ImplementationVersion → DesignVersion | 0..* / 0..* | 코드 위치·심벌이 설계 계약의 어떤 부분을 구현하는가 |
| dependsOn | DesignVersion 또는 ImplementationVersion → 호환 ArtifactVersion | 0..* / 0..* | 호출·입력·인터페이스·데이터·물리적 의존의 종류와 범위 |
| verifiesRequirement | VerificationObligationVersion → RequirementVersion | 1..1 / 0..* | 검증 의무의 정확한 대상과 수용 기준 |
| coversObligation | TestCaseVersion → VerificationObligationVersion | 0..* / 0..* | 절차가 의무를 다루는 구체적 assertion/관측 지점 |
| executesCase | TestRun → TestCaseVersion | 1..* / 0..* | 실행 ID·시각·실행 명령·절차 버전 |
| executesOn | TestRun → Baseline | 1..1 / 0..* | 시험 대상 구성의 정확한 커밋·환경·설정 |
| generatedBy | TestResult → TestRun | 1..1 / 1..* (완료된 실행) | 실행 로그, 결과 파일, 결과 분류 |
| assesses | Assessment → VerificationObligationVersion | 1..1 / 0..* | 관측값과 합격 규칙 비교. 실패 또는 모름도 기록 |
| supportedBy | Assessment → TestResult 또는 검증 근거 | 1..* / 0..* | 실제 실행 산출물·분석 증거. unknown 평가에서는 누락 사유로 별도 표기 |
| evaluatedBaseline | Assessment → Baseline | 1..1 / 0..* | 평가 적용 구성 |
| decidesOn | AdoptionVerdict → ChangeSet 또는 Baseline | 1..1 / 0..* | 채택 대상과 적용 버전 |
| reliesOnAssessment | AdoptionVerdict → Assessment | 0..* / 0..* | 필요한 모든 의무별 최신 유효 판정; 비시험 사유가 있으면 별도 예외 근거 |
| authoredBy | ArtifactVersion 또는 ChangeSet → Agent | 1..* / 0..* | 생성·수정의 실행 주체 |
| reviewedBy | Review 또는 Assessment → Agent | 1..* / 0..* | 검토 주체와 검토 내용 |
| decidedBy | AdoptionVerdict → Agent | 1..1 / 0..* | 최종 승인권자 ID |
| candidateSimilarTo | ArtifactVersion → ArtifactVersion | 0..* / 0..* | 검색 점수와 모델 버전; 정식 추적 링크가 아님 |

추가 규칙(제안):

- 활성 요구 R은 derivedFromNeed, derivedFromRequirement 중 적어도 하나 또는 승인된 authorizedSelfDerivedBy를 갖는다. 순환하는 요구끼리 연결한 것만으로 근원이 충족되지 않는다. 실제 Need/원본 또는 자체 도출 승인에 이르는 유효한 경로가 있어야 한다.
- 구현 대상 활성 leaf 요구마다 검증 의무 최소 1개와 배정된 설계 또는 예외 기록이 있어야 한다. 상위 요구는 검증 의무의 분해가 완전하다는 평가를 별도로 가진다.
- 하나의 시험이 여러 의무를 검증할 수 있고 하나의 의무에 여러 시험이 필요할 수 있다. 결과가 하나의 거대한 테스트 스위트 전체 pass인 경우에도 의무별 assertion 식별 및 실제 관측값이 없으면 각 의무의 pass를 만들지 않는다.
- 공통 모듈·인프라·테스트 보조 도구처럼 직접 사용자 요구로 돌아가지 않는 산출물은 별도 maintenance requirement 또는 승인된 자체 도출 근거를 요구한다. 모든 파일에 기계적으로 사용자 요구를 붙이지 않는다.
- 명칭이나 방향을 OSLC와 호환시키려면 명시적 crosswalk를 유지한다. 내부 implements는 코드→설계, OSLC implementedBy는 대상→구현 관계이므로 이름이 비슷해도 방향과 endpoint 계약을 확인해야 한다.
- 관계의 상태, 검토 및 채택은 속성 이름이나 노드 색으로 대체하지 않는다.

설계 근거: https://www.nasa.gov/reference/6-2-requirements-management/ ; https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/requirements-management-vocab.html ; https://docs.oasis-open-projects.org/oslc-op/qm/v2.1/os/quality-management-vocab.html ; https://doi.org/10.1109/RE51729.2021.00024

### 4.3 관계의 증거를 1급 대상으로 다루기

[제안] 링크 하나를 다음 튜플로 표현한다.

$$
e=(id,s,p,o,b,\sigma,j,E,a,t,v_{\mathrm{TIM}}).
$$

id는 관계 주장 자체의 불변 ID, s/o는 정확한 주어/목적어 버전 URI, p는 허용된 술어 URI, b는 기준선 또는 적용 구성, σ는 상태, j는 관계의 정당화 문장 및 대응 범위, E는 근거 Source ID 집합, a는 주장 생성자, t는 생성 시각, v_TIM은 적용한 TIM 버전이다. 검토 결과는 별도 Review 노드로 관계 ID에 연결한다.

관계의 정본은 주장 노드로 기록한다. accepted 관계로부터 직접 triple을 읽기 전용으로 물질화하거나 질의에서 계산할 수 있다. 중복 정본을 허용하면 둘의 내용이 갈라질 수 있으므로 주장을 정본으로 정한다. 관계의 후보, 인정, 반박, 재검토 필요 상태를 구분하고 이력 사건을 덧붙여 기록한다. 같은 endpoint에 복수 의미가 성립하면 서로 다른 관계 주장을 둔다.

[정립] PROV-O는 Entity, Activity, Agent 및 생성·사용·유도·책임 관련 관계를 RDF/OWL로 표현한다. 이 어휘를 활용해 링크의 출처와 작성자를 기록할 수 있다. 다만 PROV 기록만으로 주장 내용의 참이 보장되는 것은 아니다. https://www.w3.org/TR/prov-o/

[제안] 관계를 인정하는 검토자는 s와 o의 실제 내용, p의 정의, 해당 부분의 비교 근거를 확인해야 한다. Source 파일이 존재하는 것과 그 Source가 연결 주장을 입증하는 것은 별개다.

## 5. 형식 의미 및 추이 규칙

### 5.1 논리적으로 정의된 요구-요구 관계

[정립] Goknil, Arda; Kurtev, Ivan; van den Berg, Klaas; Veldhuis, Jan-Willem (2011, online 2009), “Semantics of trace relations in requirements models for consistency checking and inferencing”, Software & Systems Modeling 10, 31–54. https://doi.org/10.1007/s10270-009-0142-3 ; 원문 https://publications.uni.lu/bitstream/10993/12556/1/art%253A10.1007%252Fs10270-009-0142-3.pdf

논문의 요구 표현을 기준으로 한다. 동일 적용 범위의 가능한 시스템 집합 U를 놓고 요구 R_i=(P_i,S_i)로 표현한다. P_i는 시스템 s에 대해 요구사항의 성질을 표현하는 논리식, S_i={s∈U | P_i(s)}는 그 요구를 충족하는 시스템의 집합이다. S_i는 물리 단위가 없는 집합이다. 모든 요구가 동일한 정의역 U에 속한다는 것이 아래 합성의 전제다.

**requires.** 논문의 §4.2.1은 R_1 requires R_2가 충족 시스템 집합의 진부분집합 관계 S_1⊂S_2가 되도록 정의한다(동일성 제외). 즉 R_1을 충족하는 모든 시스템은 R_2를 충족하며, 반대는 항상 성립하지 않는다. 같은 의미로 식으로 쓰면

$$
S_1\subsetneq S_2
\iff
[\forall s\in U,\ P_1(s)\Rightarrow P_2(s)]\land
[\exists s\in U,\ P_2(s)\land\neg P_1(s)].
$$

**refines.** 원 논문 §4.2.2는 P_2의 각 논리절을 더 강한 논리절로 바꾸고 필요하면 추가 절을 넣어 같은 시스템 속성을 구체화하는 관계를 정식화한다. CNF(conjunctive normal form, 논리합 절들의 논리곱 형태)로 P_2=p_1∧…∧p_n일 때 그 조건은

$$
P_1=(p'_1\land\cdots\land p'_n)\land(q_1\land\cdots\land q_m),
\quad n\ge1,\ m\ge0,
$$

$$
p'_j\Rightarrow p_j\quad(1\le j\le n),\qquad
\exists s\in S_2:\ s\notin S_1.
$$

여기서 p_j와 p'_j는 논리절, q_j는 새로 추가된 절이다. 즉 세분화는 일반적인 유사도나 임의의 기능 추가가 아니다. refines ⇒ requires가 성립한다.

**contains.** §4.2.4는 전체 요구의 논리식이 부분 요구들의 논리곱과 남은 성질 P'로 구성되는 경우를 기술한다.

$$
P_1=P_2\land P_3\land\cdots\land P_k\land P',\qquad k\ge2.
$$

P'는 해당 분해가 포착하지 못한 나머지 성질이다. 전체를 충족하면 각 부분을 충족하지만 각 부분을 충족한다고 해서 P'까지 충족하는 것은 아니다. 따라서 분해 완전성은 따로 증명해야 한다.

**conflicts.** §4.2.5의 의미는 동시에 만족하는 시스템이 존재하지 않는 것이다.

$$
\neg\exists s\in U:\ P_1(s)\land P_2(s).
$$

충족 가능한 개별 요구를 대상으로 할 때 대칭이며 반사적이지 않고, 추이적이지 않다. 원 논문은 requires, refines, contains에 대해 추이성을 기술한다. 부분 구체화(partially refines)에도 별도의 논리절 조건을 둔다. 단순한 집합 교차만으로 부분 구체화를 판정하지 않으므로 본 최소 TIM에서는 부분 구체화의 자동 추론을 보류한다. 원문 정의와 식의 근거: https://publications.uni.lu/bitstream/10993/12556/1/art%253A10.1007%252Fs10270-009-0142-3.pdf (§4.2)

우리의 자연어 요구에서 P_i를 완전히 자동 추출할 수 있다는 근거는 not found. 형식 술어는 범위와 논리 함의에 대한 검토된 근거가 있을 때만 사용한다. 소프트웨어 호출 관계를 requires의 엄격한 충족 집합 의미와 혼동하지 않도록 별도의 dependsOn을 사용한다.

### 5.2 허용된 합성, 금지된 합성

[제안] 표의 관계 경로 합성은 검토된 버전·범위·기준선의 호환성을 전제로 한다. 직접 주장과 추론 결과는 다른 상태로 표시하고, 모든 추론에 사용한 규칙 ID와 입력 링크 ID들을 보존한다. 아래 규칙의 논리적 근거는 §5.1과 목적별 추적 경로 개념이다. https://doi.org/10.1007/s10270-009-0142-3 ; https://doi.org/10.1016/j.jss.2008.08.026

| 전제 | 허용 결과 | 금지 또는 조건 |
|---|---|---|
| requires(A,B), requires(B,C) | inferred requires(A,C) | 동일 U, 엄격 관계, 확인된 입력 링크일 때 |
| refines(A,B), requires(B,C) | inferred requires(A,C) | refines ⇒ requires 근거. A가 C를 refines한다고 단정하지 않음 |
| refines(A,B), refines(B,C) | inferred refines(A,C) | 같은 속성·형식 조건이 성립함을 확인할 때만 |
| containsReq(A,B), containsReq(B,C) | inferred containsReq(A,C) | 원 논문 의미의 논리 분해일 때. 단순 폴더 포함은 별도 술어 |
| conflictsWith(A,B) | conflictsWith(B,A) | 대칭만; conflicts(A,B)∧conflicts(B,C)로 conflicts(A,C)를 추론 금지 |
| A requires B, B conflicts C | inferred conflicts(A,C) | 동일 U에서 P_A⇒P_B이면 논리적 모순이 보존됨 |
| C implements D, D designSatisfies R | candidateImplementationFor(C,R) | 구현 기여 또는 영향 경로일 뿐 C가 R을 검증했다는 증거 아님 |
| TestCase coversObligation O, O verifiesRequirement R | plannedCoverageFor(TestCase,R) | 계획 추적일 뿐 실행·합격 아님 |
| TestRun executesCase T, T coversObligation O | candidateRunFor(TestRun,O) | 의무별 실제 측정과 결과가 필요 |
| new supersedes old | historicalPredecessor | 새 버전으로 옛 시험 합격이나 승인 상태 복사 금지 |
| A dependsOn B, B dependsOn C | candidateImpact(A,C) | 영향 탐색의 후보만; 실제 직접 의존이나 실패 전파를 단정하지 않음 |
| A candidateSimilarTo B | 검색 후보 | 인정 그래프·채택 점수·논리 추론에 넣지 않음 |

간단한 반례: 요구 A가 x=0, B가 x=1, C가 x=0을 요구한다고 하자. A와 B, B와 C는 충돌하지만 A와 C는 충돌하지 않는다. conflicts의 추이 폐쇄는 잘못이다. 또 “로그 저장” 코드와 “버전 비교 후 상태 표시” 요구가 동일 DesignVersion에 연결되어 있더라도 모든 기능을 그 코드가 구현한 것은 아니다. 같은 설계 조각을 공유한다는 사실과 해당 요구의 수용 기준 충족을 구별한다. [논리 반례·제안]

### 5.3 다대다 관계의 AND/OR 의미

요구 하나를 여러 설계 또는 검증 의무가 분담할 수 있다. 표준의 다중성만으로는 다음을 구별할 수 없다.

- AND: 모든 구성요소 또는 모든 필수 의무가 충족되어야 함.
- OR: 승인된 대안 그룹 중 하나가 해당 조건에서 충족하면 됨.
- 조건부: 구성·사용자 역할·설정에 따라 필요한 그룹이 달라짐.
- 부분 충족: 일부 절 또는 일부 운영 범위만 포착함.

[제안] CoverageGroup 또는 SatisfactionSet 노드를 둔다. groupType=all/any/conditional, applicableWhen, members, requirementVersion, completenessJustification, reviewer를 기록한다. 그룹별 판정은 다음과 같이 정의한다.

$$
\operatorname{Pass}_{all}(g,b)=\bigwedge_{o\in O_g(b)}\operatorname{Pass}(o,b),
$$
$$
\operatorname{Pass}_{any}(g,b)=\bigvee_{o\in O_g(b)}\operatorname{Pass}(o,b).
$$

g는 그룹, b는 기준선, O_g(b)는 b에서 적용되는 비어 있지 않은 검증 의무 집합, Pass는 의무의 유효 합격을 뜻한다. 적용 의무가 없거나 그룹 완전성이 확인되지 않으면 unknown이다. 실제 상태는 pass/fail/unknown 3값으로 계산한다. all에서 하나라도 fail이면 fail, 전부 pass면 pass, 그 외 unknown. any에서는 하나라도 허용된 pass이면 pass, 전부 fail이면 fail, 그 외 unknown. 대안 시험 1건의 통과가 모든 필수 조건의 통과를 의미하지 않는다.

원 논문의 contains 분해는 미포착 조건 P'를 허용한다. 따라서 자식들이 전부 pass라 해도 P'의 부재 또는 검증 여부가 확인되지 않으면 부모 pass는 만들 수 없다. https://doi.org/10.1007/s10270-009-0142-3 ; https://www.nasa.gov/reference/6-2-requirements-management/

## 6. 추적 커버리지, 고아 비율, 정확성 및 완전성

이 절의 커버리지·고아·신선도 수식은 NASA의 추적 지침과 추적 연구에 동기를 둔 **로컬 운영 정의**이다. 원 논문이 동일한 공식과 임계값을 표준화했다고 주장하지 않는다. 표준화된 범용 orphan ratio 수식과 AI 팀의 적정 수치: not found. 근거: https://www.nasa.gov/reference/6-2-requirements-management/ ; https://doi.org/10.1109/RE51729.2021.00024 ; https://doi.org/10.1002/smr.2374

### 6.1 집합과 유효성

기준선 b에서 R_b는 활성화되어 이번 판정 대상인 요구 버전 집합이다. T_b는 그중 구현 또는 배정 의무가 적용되는 요구, O_b는 적용 검증 의무 집합, D_b는 추적 대상 설계 버전, I_b는 추적 대상 구현 버전이다. 승인된 제외·비적용 항목은 별도 집계하며 사유와 분모에서 빠진 수를 공개한다. |X|는 집합의 중복 제거 원소 개수(건)이고 모든 비율의 단위는 무차원 또는 백분율이다.

V_b(e)=1은 관계 e가 endpoint 유형, 정확한 버전, 기준선 범위, 증거·검토 상태 및 무효화 여부의 모든 검사를 통과함을 뜻한다. 그렇지 않으면 0이다. 단, 이 조건은 정책에 따른 수용 상태이며 논리적 진리의 절대 보증은 아니다.

경로 P=(e_1,…,e_k)의 구조적 유효성은

$$
V_b(P)=\mathbf1[k\ge1]\cdot
\mathbf1[\operatorname{grammar}(P)\in L_{\mathrm{purpose}}]\cdot
\prod_{i=1}^{k}V_b(e_i).
$$

L_purpose는 목적별로 허용한 방향·술어·endpoint 타입의 경로 문법 집합이다. 경로의 중간 노드가 같은 버전 URI로 이어지는 조건도 grammar에 포함한다. 그래프 연결의 유효성은 실제 검증 충족의 필요조건일 수 있으나 충분조건이 아니다.

### 6.2 단계별 추적 커버리지와 고아

origin(r,b)는 요구 r에서 검토된 발화/필요 또는 승인된 자체 도출 근원에 이르는 경로가 존재하면 1, 아니면 0이다. design(r,b), implementation(r,b)는 각 단계의 인정된 경로 존재 여부로 동일하게 정의한다. planned(o,b)는 검증 의무 o에 대한 승인된 절차가 있는지를, validPass(o,b)는 해당 구성·조건에서 통과 근거가 있는지를 뜻한다.

$$
C_{origin}(b)=\frac{\sum_{r\in R_b}origin(r,b)}{|R_b|},
$$
$$
C_{design}(b)=\frac{\sum_{r\in T_b}design(r,b)}{|T_b|},
\qquad
C_{impl}(b)=\frac{\sum_{r\in T_b}implementation(r,b)}{|T_b|}.
$$
$$
C_{plan}(b)=\frac{\sum_{o\in O_b}planned(o,b)}{|O_b|},
\qquad
C_{evidencePass}(b)=\frac{\sum_{o\in O_b}validPass(o,b)}{|O_b|}.
$$

검증 의무를 전혀 만들지 않아 분모를 줄이는 편법을 방지한다. 별도의 C_obligation = |{r∈R_b : 요구별 적용 의무·그룹 완전성 계약이 존재함}| / |R_b| 를 함께 보고한다.

요구의 근원 고아 비율:

$$
O_R(b)=\frac{|\{r\in R_b:origin(r,b)=0\}|}{|R_b|}=1-C_{origin}(b).
$$

설계 고아와 구현 고아의 분모는 서로 다르다.

$$
O_D(b)=\frac{|\{d\in D_b:\text{유효한 요구/승인 근거 경로가 없음}\}|}{|D_b|},
$$
$$
O_I(b)=\frac{|\{i\in I_b:\text{유효한 설계·요구/승인 근거 경로가 없음}\}|}{|I_b|}.
$$

다른 요구와의 연결만 있고 근원 경로가 없는 순환 고아도 분자로 센다. 분모가 0이면 N/A(not applicable)로 나타내고 100% 성공으로 처리하지 않는다. 고아는 곧 삭제 대상이라는 뜻이 아니다. 승인된 자체 도출 요구, 공통 인프라와 비적용 산출물을 구별하고 검토해야 한다.

### 6.3 유효 경로 기반 채택 가능성

eligible(r,b)는 다음이 모두 성립하면 1이다.

1. origin 및 요구문 완전성 확인
2. 필요한 설계/구현 배정 및 인정 경로
3. 분해 그룹·검증 의무의 완전성 확인
4. 해당 기준선의 모든 필수 그룹 pass 또는 정당한 승인 예외
5. 미해결 충돌 없음, 독립 검토 및 정본 증거

$$
C_{ready}(b)=\frac{\sum_{r\in R_b}eligible(r,b)}{|R_b|}.
$$

이는 사람이 최종 채택할 수 있도록 준비된 비율이다. 사람이 실제로 채택한 비율은 별도 상태 집합 Adopted_b를 사용해 |Adopted_b|/|R_b|로 보고한다. 준비 비율이 100%라고 자동 승인하지 않는다. 예외가 있는 경우 일반 합격과 분리하여 개수 및 사유를 표시한다.

예를 들어 설명용 기준선에 요구 10건, 근원 9건, 설계·구현 적용 대상 8건, 설계 연결 7건, 구현 연결 6건, 검증 의무 12건, 계획된 의무 10건, 유효 합격 8건이라고 하자. C_origin=90%, O_R=10%, C_design=87.5%, C_impl=75%, C_plan≈83.3%, C_evidencePass≈66.7%이다. 이는 가상의 산술 예이고 프로젝트 실측이 아니다. 요구별 결과를 보지 않고 8/12를 요구사항 합격률이라고 부르면 안 된다.

### 6.4 추적 링크 정확도와 재현율

[정립] Hayes, Jane Huffman; Dekhtyar, Alex; Sundaram, Senthil Karthikeyan (2006), “Advancing Candidate Link Generation for Requirements Tracing: The Study of Methods”, IEEE Transactions on Software Engineering 32(1), 4–19은 추적 후보 생성과 분석가에 의한 평가를 구별하며 precision과 recall을 사용한다. https://citeseerx.ist.psu.edu/document?doi=906003e7398545d362b485e63fbc0c278c2c68c9&repid=rep1&type=pdf ; 관련 원 연구 Hayes, Dekhtyar, Osborne (2003), IEEE RE, https://doi.org/10.1109/ICRE.2003.1232745 ; https://selab.netlab.uky.edu/homepage/publications/RE_hayes_dekhtyar_2003.pdf

정답 링크 집합 G, 후보 또는 평가 대상 집합 H를 동일 기준선, endpoint 버전 및 관계 유형을 고정한 상태에서 비교한다.

$$
TP=|H\cap G|,\quad FP=|H\setminus G|,\quad FN=|G\setminus H|,
$$
$$
Precision=\frac{TP}{TP+FP},\quad Recall=\frac{TP}{TP+FN},
\qquad
F_1=\frac{2Precision\cdot Recall}{Precision+Recall}.
$$

TP/FP/FN은 참양성·거짓양성·거짓음성 링크 수(건), precision은 생성된 링크 중 정답 비율, recall은 정답 중 찾아낸 비율, F1은 조화평균이다. F1은 위 두 정의에서 유도한 보조 지표다. 분모가 0인 경우 N/A를 따로 표기한다. 정답은 독립 검토자가 근거를 보고 평가하고, 이견은 기록한다. 키워드나 문자열 일치 여부를 정답으로 만들면 순환 평가다.

커버리지가 100%이면서 precision이 낮은 경우는 쉽게 구성할 수 있다. 각 요구에 무작위 설계 링크를 하나씩 넣으면 구조적 연결률은 높아져도 실제 대응 관계는 틀릴 수 있다. 따라서 구조적 경로 커버리지와 의미상 검토된 커버리지 및 표본 precision/recall을 함께 나타낸다. [논리적 반례·제안]

### 6.5 관계 신선도 및 사실 완전성

[제안] L_b는 현재 기준선에서 사용 대상으로 선언된 관계 주장 집합, S_b는 그중 endpoint 변경·근거 변경·TIM 변경·해결되지 않은 의존 변경으로 재검토가 필요한 관계 집합이다.

$$
StaleRatio(b)=\frac{|S_b|}{|L_b|}.
$$

오래된 역사 그래프에 있는 링크 전체를 분모에 넣지 않는다. 예컨대 R-017@2의 관계는 그 역사 기준선에서는 맞을 수 있지만 @3의 판정에는 재확인 전 사용할 수 없다.

문서 완전성은 글자 수가 아니라 사전에 정한 필수 사실 항목 F(r,b)와 확인된 작성 사실 W(r,b)의 비교로 판정한다.

$$
C_{fact}(r,b)=\frac{|F(r,b)\cap W(r,b)|}{|F(r,b)|}.
$$

F는 범위, 기능, 입력, 결과, 실패 조건, 수용 기준, 용어 ID, 출처 등 적용 대상의 필수 사실 키 집합이다. W에는 단순히 필드명이 있는 항목이 아니라 값·버전·근거가 확인된 항목만 포함한다. 비적용은 근거가 있는 예외로 별도 분리한다. 어떤 문서가 짧더라도 이미 아는 필수 사실이 정확히 들어 있으면 해당 부분의 완전성이 높고, 긴 반복 문서는 누락을 보완하지 못한다. 이 공식은 로컬 제안으로서 100%가 전체 요구의 절대적 완전성을 의미하지 않는다. F 자체에 빠진 사실을 발견하는 별도의 검토가 필요하다. 근거: https://www.w3.org/TR/shacl/ ; https://www.nasa.gov/reference/6-2-requirements-management/ ; https://discovery.ucl.ac.uk/id/eprint/749/

## 7. 최소 RDF 온톨로지 및 그래프 구현

### 7.1 TBox·RBox·ABox 및 목적별 named graph

[정립] W3C RDF 1.1 Concepts (2014)는 RDF dataset을 기본 그래프와 0개 이상의 named graph로 구성되는 것으로 정의한다. OWL 2 (2012)는 클래스·속성 및 정식 의미를 제공한다. SHACL (2017)은 데이터 그래프에 대한 형상 제약 검사를 명세한다. SPARQL 1.1 (2013)은 그래프 패턴과 경로 질의를 제공한다. https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/owl2-primer/ ; https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/sparql11-query/

[제안] 기존 TBox/RBox/ABox 용어를 유지한다. TBox는 산출물 유형·분류, RBox는 술어 의미·역관계·허용 합성, ABox는 실물 인스턴스와 버전별 주장이다. 아래 명칭은 예시이며 실제 그래프 배치는 사내 용어집에 맞춘다.

| 그래프 | 주된 역할 |
|---|---|
| g:schema | TBox, RBox, glossary 및 TIM 버전 정의 |
| g:shapes | 다중성, endpoint 타입, 필수값 등 검증 제약 |
| g:observed | 원문 발화·원본 저장소·실제 실행에서 추출된 기록 |
| g:claims | 링크 주장과 이력; 검토 전후 상태 포함 |
| g:candidates | 텍스트·임베딩·LLM이 제안한 링크 |
| g:reviews | 독립 검토·채택/보류/거절 판정 |
| g:accepted/B001 | 기준선별 유효 관계 조회용 투영 |
| g:derived/B001 | 허용 규칙으로 계산한 파생 관계 및 증명 기록 |

그래프 이름 자체만으로 신뢰나 승인 권한이 보장되는 것은 아니다. 그래프 발행 절차·접근 권한·검토 이력·버전 검증을 따로 정의한다. 기계 생성 후보와 인정 그래프를 기본 union에 넣어 판정하는 질의를 금지한다. 근거: https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/sparql11-query/

### 7.2 최소 TBox와 RBox 조각 (Turtle, 제안)

아래 예는 작은 조각이며 전체 §4.2 관계 표가 제품 도입 시 RBox/레지스트리의 규범이 된다. namespace example.org는 설명용이다. 코드는 실행 검증하지 않았다.

~~~turtle
@prefix ex: <https://example.org/dev-trace#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix dcterms: <http://purl.org/dc/terms/> .

ex:ArtifactVersion a owl:Class ;
  rdfs:subClassOf prov:Entity .
ex:RequirementConcept a owl:Class .
ex:RequirementVersion a owl:Class ;
  rdfs:subClassOf ex:ArtifactVersion .
ex:Utterance a owl:Class ; rdfs:subClassOf prov:Entity .
ex:NeedVersion a owl:Class ; rdfs:subClassOf ex:ArtifactVersion .
ex:GoalVersion a owl:Class ; rdfs:subClassOf ex:ArtifactVersion .
ex:DesignVersion a owl:Class ; rdfs:subClassOf ex:ArtifactVersion .
ex:ImplementationVersion a owl:Class ;
  rdfs:subClassOf ex:ArtifactVersion .
ex:DecisionVersion a owl:Class ; rdfs:subClassOf ex:ArtifactVersion .
ex:Rationale a owl:Class ; rdfs:subClassOf prov:Entity .
ex:VerificationObligationVersion a owl:Class ;
  rdfs:subClassOf ex:ArtifactVersion .
ex:TestCaseVersion a owl:Class ; rdfs:subClassOf ex:ArtifactVersion .
ex:TestRun a owl:Class ; rdfs:subClassOf prov:Activity .
ex:TestResult a owl:Class ; rdfs:subClassOf prov:Entity .
ex:TraceClaim a owl:Class ; rdfs:subClassOf prov:Entity .
ex:Assessment a owl:Class ; rdfs:subClassOf prov:Entity .
ex:AdoptionVerdict a owl:Class ; rdfs:subClassOf prov:Entity .
ex:Baseline a owl:Class .
ex:Source a owl:Class ; rdfs:subClassOf prov:Entity .
ex:Agent a owl:Class ; rdfs:subClassOf prov:Agent .
ex:Review a owl:Class ; rdfs:subClassOf prov:Entity .

ex:RequirementConcept owl:disjointWith ex:RequirementVersion .
ex:TestCaseVersion owl:disjointWith ex:TestRun, ex:TestResult .

ex:derivedFromNeed a owl:ObjectProperty ;
  rdfs:domain ex:RequirementVersion ; rdfs:range ex:NeedVersion .
ex:designSatisfies a owl:ObjectProperty ;
  rdfs:domain ex:DesignVersion ; rdfs:range ex:RequirementVersion .
ex:implements a owl:ObjectProperty ;
  rdfs:domain ex:ImplementationVersion ; rdfs:range ex:DesignVersion ;
  owl:inverseOf ex:implementedBy .
ex:implementedBy a owl:ObjectProperty ;
  rdfs:domain ex:DesignVersion ; rdfs:range ex:ImplementationVersion .
ex:verifiesRequirement a owl:ObjectProperty ;
  rdfs:domain ex:VerificationObligationVersion ;
  rdfs:range ex:RequirementVersion .
ex:coversObligation a owl:ObjectProperty ;
  rdfs:domain ex:TestCaseVersion ;
  rdfs:range ex:VerificationObligationVersion .
ex:requires a owl:ObjectProperty ;
  rdfs:domain ex:RequirementVersion ; rdfs:range ex:RequirementVersion .
ex:conflictsWith a owl:ObjectProperty, owl:SymmetricProperty ;
  rdfs:domain ex:RequirementVersion ; rdfs:range ex:RequirementVersion .
ex:supersedes a owl:ObjectProperty ;
  rdfs:domain ex:ArtifactVersion ; rdfs:range ex:ArtifactVersion .

ex:subject a owl:ObjectProperty ; rdfs:domain ex:TraceClaim .
ex:predicate a rdf:Property ; rdfs:domain ex:TraceClaim .
ex:object a owl:ObjectProperty ; rdfs:domain ex:TraceClaim .
ex:status a rdf:Property .
ex:justification a owl:DatatypeProperty .
ex:evidence a owl:ObjectProperty ; rdfs:range ex:Source .
ex:inBaseline a owl:ObjectProperty ; rdfs:range ex:Baseline .
~~~

주의: OWL의 domain/range는 추론에서 타입을 이끌어내는 의미도 가진다. 잘못된 타입의 간선을 단순히 데이터 입력 오류로 거절하는 검사 도구를 대신하지 않는다. OWL의 열린 세계 가정 아래 기록이 없다고 해서 일반적으로 해당 사실이 거짓임이 자동 도출되지 않는다. 이를 운영 데이터의 폐쇄적 필수값 검사와 혼동하면 안 된다. https://www.w3.org/TR/owl2-primer/ (§2, §4.6, §5) ; https://www.w3.org/TR/shacl/

이 예제에서 requires를 무조건 TransitiveProperty로 선언하지 않은 것은 의도적이다. 논문 의미의 추이성이 성립하더라도 여러 기준선·후보 상태를 섞은 RDF union 전체에서 자동 합성을 하면 안 되기 때문이다. 필요한 시점에 인정 그래프·같은 기준선에서만 §5.2의 규칙으로 추론하고 증명을 기록한다. 이 또한 로컬 설계 선택이다.

### 7.3 SHACL 검증 조각

[제안] 다음은 shape 예시다. 데이터 그래프는 검증하려는 기준선의 산출물 및 주장 스냅샷을 명시적으로 구성한 것이다. 스키마 추론으로 잘못된 endpoint 타입이 덧붙기 전에 asserted 타입과 허용된 하위 클래스에 대한 검사도 시행한다.

~~~turtle
@prefix ex: <https://example.org/dev-trace#> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix dcterms: <http://purl.org/dc/terms/> .

ex:RequirementShape a sh:NodeShape ;
  sh:targetClass ex:RequirementVersion ;
  sh:property [
    sh:path dcterms:isVersionOf ;
    sh:class ex:RequirementConcept ;
    sh:minCount 1 ; sh:maxCount 1
  ] ;
  sh:property [
    sh:path ex:versionId ;
    sh:datatype xsd:string ; sh:minCount 1 ; sh:maxCount 1
  ] ;
  sh:property [
    sh:path ex:statement ;
    sh:datatype xsd:string ; sh:minLength 1 ; sh:minCount 1
  ] ;
  sh:property [
    sh:path ex:acceptanceCriterion ;
    sh:minCount 1
  ] .

ex:ClaimShape a sh:NodeShape ;
  sh:targetClass ex:TraceClaim ;
  sh:property [
    sh:path ex:subject ; sh:nodeKind sh:IRI ;
    sh:minCount 1 ; sh:maxCount 1
  ] ;
  sh:property [
    sh:path ex:predicate ; sh:nodeKind sh:IRI ;
    sh:minCount 1 ; sh:maxCount 1
  ] ;
  sh:property [
    sh:path ex:object ; sh:nodeKind sh:IRI ;
    sh:minCount 1 ; sh:maxCount 1
  ] ;
  sh:property [
    sh:path ex:inBaseline ; sh:class ex:Baseline ;
    sh:minCount 1 ; sh:maxCount 1
  ] ;
  sh:property [
    sh:path prov:wasAttributedTo ; sh:class ex:Agent ; sh:minCount 1
  ] ;
  sh:property [
    sh:path ex:status ;
    sh:in (ex:proposed ex:accepted ex:rejected ex:suspect) ;
    sh:minCount 1 ; sh:maxCount 1
  ] ;
  sh:sparql [
    sh:message "accepted trace requires justification and evidence" ;
    sh:select """
      PREFIX ex: <https://example.org/dev-trace#>
      SELECT $this WHERE {
        $this ex:status ex:accepted .
        FILTER (
          NOT EXISTS { $this ex:justification ?j .
                       FILTER(STRLEN(STR(?j)) > 0) }
          || NOT EXISTS { $this ex:evidence ?e . ?e a ex:Source }
        )
      }
    """
  ] ;
  sh:sparql [
    sh:message "implements must link implementation and design versions" ;
    sh:select """
      PREFIX ex: <https://example.org/dev-trace#>
      SELECT $this WHERE {
        $this ex:predicate ex:implements ;
              ex:subject ?s ; ex:object ?o .
        FILTER (
          NOT EXISTS { ?s a ex:ImplementationVersion }
          || NOT EXISTS { ?o a ex:DesignVersion }
        )
      }
    """
  ] .
~~~

위 코드는 예시 관계 하나의 endpoint 검사만 구체적으로 작성했다. 전체 제품에서는 관계별 registry로 동일 제약을 생성한다. 초안에는 누락 경고, 채택 게이트에는 오류로 적용하도록 shape 세트를 분리한다. evidence와 justification의 존재 여부는 기계적으로 검사할 수 있으나 의미적 충분성은 근거를 검토해야 한다. 나머지 필요한 조건(버전 호환성, 리뷰 인증, 고아·순환 검사, 의무별 관측값·실행 계약)을 통과하지 않은 링크는 accepted 투영에 넣지 않는다. 명세 근거: https://www.w3.org/TR/shacl/

### 7.4 경로 예시 — 충분한 추적과 부족한 추적

아래는 실제 저장소에서 발췌한 데이터가 아니라 가상의 UI 개발 예시다. 발화: “새 결과가 오면 설계도 판에서 달라진 칸이 표시됐으면 좋겠어.”

| 단계 | 예시 ID | 내용과 해당 endpoint의 필요 증거 |
|---|---|---|
| 원본 발화 | U42 | 원문, 발화자, 메시지 앵커 |
| 필요 | N12@1 | 사용자가 이전 판 대비 변경을 알아볼 필요; U42의 인용 범위 |
| 목표 | G03@1 | 변경 인지 가능성 개선; 적용 화면 및 측정 계획 |
| 요구 | R17@3 | 기준선 B001과 새 승인 결과를 비교해 상태가 다른 칸에 변경 표시를 한다. 동일 상태에는 표시하지 않는다; 판/칸/상태의 용어 정의 |
| 결정 | DEC09@1 | 문자열 제목 대신 고정 칸 ID와 상태 enum 비교; 대안·근거 |
| 설계 | D8@2 | 입력: 기준선 상태 맵과 대상 상태 맵. 출력: 고정 ID별 변경 상태. 누락 ID는 unknown 처리 |
| 구현 | I4@7 | 예시 파일 src/statusDiff.ts, 심벌 diffStatus, 커밋 c7 (실제 커밋이 아닌 설명용 표기); 코드 구간 |
| 검증 의무 | O31@1, O32@1 | 변경 칸 표시, 동일 칸 미표시 각각의 수용 기준. 추가 unknown 처리 의무도 별도 필요 |
| 시험 명세 | TC20@2 | 초기 상태·입력·기대 결과·assertion ID |
| 실행 | RUN99 | TC20@2, 정확한 대상 baseline, 실행 명령과 환경 |
| 결과 | OUT99 | assertion별 실제값·기대값·원시 로그·결과 파일 hash |
| 판정 | AS31, AS32 | 각 의무별 결과와 근거; 아직 미검증이면 unknown |
| 채택 | V10 | 변경 묶음과 대상 기준선, 모든 필수 평가, 독립적 사람 승인 |

정규 방향을 표현한 그림:

~~~mermaid
flowchart LR
  U[U42 발화] -->|expresses| N[N12@1 필요]
  N -->|motivates| G[G03@1 목표]
  R[R17@3 요구] -->|derivedFromNeed| N
  R -->|advancesGoal| G
  DEC[DEC09@1 결정] -->|addresses| R
  DEC -->|justifiedBy| RA[근거]
  D[D8@2 설계] -->|basedOnDecision| DEC
  D -->|designSatisfies| R
  I[I4@7 구현] -->|implements| D
  O[O31@1 검증 의무] -->|verifiesRequirement| R
  TC[TC20@2 시험] -->|coversObligation| O
  RUN[RUN99 실행] -->|executesCase| TC
  RUN -->|executesOn| B[B001 기준선]
  RES[OUT99 결과] -->|generatedBy| RUN
  AS[AS31 의무 평가] -->|assesses| O
  AS -->|supportedBy| RES
  V[V10 채택 판정] -->|reliesOnAssessment| AS
  V -->|decidesOn| B
~~~

이 그림의 연결이 모두 있더라도 O32와 누락 ID 의무가 없으면 R17@3 전체 합격은 아직 unknown이다. 그림은 핵심 경로 하나를 제시한 것이며 모든 검증 의무가 채워졌다는 뜻이 아니다.

### 7.5 ABox(관계 주장과 후보의 구별) 예시

~~~trig
@prefix ex: <https://example.org/dev-trace#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:observed {
  ex:R17v3 a ex:RequirementVersion .
  ex:D8v2 a ex:DesignVersion .
  ex:I4v7 a ex:ImplementationVersion .
  ex:AgentMaker a ex:Agent .
  ex:HumanApprover a ex:Agent .
  ex:B001 a ex:Baseline .
  ex:S01 a ex:Source ;
    ex:locator "design D8@2: status comparison contract" .
  ex:S02 a ex:Source ;
    ex:locator "illustrative commit c7, src/statusDiff.ts#diffStatus" .
}

ex:claims {
  ex:CL1 a ex:TraceClaim ;
    ex:subject ex:I4v7 ;
    ex:predicate ex:implements ;
    ex:object ex:D8v2 ;
    ex:inBaseline ex:B001 ;
    ex:status ex:accepted ;
    ex:justification "Implementation compares fixed cell IDs and states." ;
    ex:evidence ex:S01, ex:S02 ;
    prov:wasAttributedTo ex:AgentMaker .
  ex:CL2 a ex:TraceClaim ;
    ex:subject ex:D8v2 ;
    ex:predicate ex:designSatisfies ;
    ex:object ex:R17v3 ;
    ex:inBaseline ex:B001 ;
    ex:status ex:accepted ;
    ex:justification "Design contract addresses changed-cell marking." ;
    ex:evidence ex:S01 ;
    prov:wasAttributedTo ex:AgentMaker .
}

ex:reviews {
  ex:Review1 a ex:Review ;
    ex:reviewsClaim ex:CL1 ;
    ex:status ex:accepted ;
    ex:reviewedBy ex:HumanApprover .
  ex:Review2 a ex:Review ;
    ex:reviewsClaim ex:CL2 ;
    ex:status ex:accepted ;
    ex:reviewedBy ex:HumanApprover .
}

ex:candidates {
  ex:Candidate1 a ex:TraceClaim ;
    ex:subject ex:I4v7 ;
    ex:predicate ex:candidateSimilarTo ;
    ex:object ex:R17v3 ;
    ex:score "0.92"^^xsd:decimal ;
    ex:status ex:proposed .
}
~~~

0.92는 설명용 임의 점수다. 어떤 의미 유사도 모델에서도 0.92이면 정식 관계라고 할 보편적 기준은 not found. 이 후보는 원문 hash, version anchor, 술어 계약, 근거, 검토를 만족할 때 별개의 정식 관계 주장으로 승격한다. 후보를 정본 링크로 덮어쓰지 않는다.

위 예제의 모든 Source·버전 ID는 가상이므로 이 코드를 그대로 실데이터 적합 사례라고 판단해서는 안 된다. 테스트용 fixture로 사용 시 실제 내용 및 해시, 버전 ID, 출처, 필요한 전체 필드들을 채워야 한다.

### 7.6 SPARQL 경로 질의 예시

인정 관계의 두 hop을 노출하고 사용한 링크 주장 ID를 함께 반환한다. 실제 서비스는 별도의 유효성 검사에 합격한 주장만 전용 projection에 넣는다. 다음은 조회 개념을 보여주는 예로, 엄밀한 전체 승인 게이트는 아니다. 예시 그래프에서 기준선과 인정 상태를 명시적으로 제한했다.

~~~sparql
PREFIX ex: <https://example.org/dev-trace#>
SELECT DISTINCT ?r ?d ?code ?c1 ?c2 WHERE {
  GRAPH ex:claims {
    ?c1 a ex:TraceClaim ;
        ex:subject ?code ; ex:predicate ex:implements ;
        ex:object ?d ; ex:inBaseline ex:B001 ;
        ex:status ex:accepted ; ex:evidence ?e1 .
    ?c2 a ex:TraceClaim ;
        ex:subject ?d ; ex:predicate ex:designSatisfies ;
        ex:object ?r ; ex:inBaseline ex:B001 ;
        ex:status ex:accepted ; ex:evidence ?e2 .
  }
  GRAPH ex:observed {
    ?code a ex:ImplementationVersion .
    ?d a ex:DesignVersion .
    ?r a ex:RequirementVersion .
    ?e1 a ex:Source . ?e2 a ex:Source .
  }
  GRAPH ex:reviews {
    ?rv1 ex:reviewsClaim ?c1 ; ex:status ex:accepted .
    ?rv2 ex:reviewsClaim ?c2 ; ex:status ex:accepted .
  }
  FILTER(?r = ex:R17v3)
}
~~~

실제 valid projection이 보장한 직접 triple의 읽기 예:

~~~sparql
PREFIX ex: <https://example.org/dev-trace#>
SELECT DISTINCT ?code WHERE {
  GRAPH ex:acceptedB001 {
    ex:R17v3 ^ex:designSatisfies/^ex:implements ?code .
  }
}
~~~

두 번째 질의의 ^는 역방향 경로를 의미한다. 이는 구현 후보의 경로 도달성을 구한 결과이며 요구 충족 판정이 아니다. SPARQL property path는 지정된 관계의 연결을 탐색할 수 있지만, 의미론적 합격은 별도의 명시적 규칙과 근거가 있어야 한다. https://www.w3.org/TR/sparql11-query/ (§9)

### 7.7 승인 게이트와 제작자·검토자 분리

[제안] 사람이 매 작업 중간에 승인할 필요는 없더라도 어떤 작업의 어떤 버전을 만들었는지와 어떤 근거로 최종 채택했는지는 분리한다. 고전 모형의 이해관계자 역할, NASA 독립 추적 검토 및 변경 승인 지침을 적용한다. https://csis.pace.edu/~marchese/CS775/Papers/Ram_Jar.pdf ; https://www.nasa.gov/reference/6-2-requirements-management/ ; https://www.w3.org/TR/prov-o/

하나의 변경 묶음 c에 대해 Makers(c)를 제작에 실질적으로 참여한 주체 집합, Approver(v)를 최종 판정 v의 주체라고 한다.

$$
\operatorname{Independent}(c,v)=
\mathbf1[\operatorname{Approver}(v)\notin Makers(c)].
$$

서로 다른 에이전트 세션 ID만으로 독립이라고 보지 않는다. 실제 주체·권한·역할 ID를 확인한다. 정책상 마지막 승인자는 사람이어야 하고, 그 사람도 해당 변경을 직접 작성했다면 독립 판정 경로가 없으므로 보류하거나 명시적 예외 절차를 사용한다. 제작·검토 역할 분리는 사용자 요구이며, 특정 AI 에이전트 간 분리가 실제 독립성을 보장한다는 실증값은 not found.

채택 가능 조건(제안):

$$
Ready(c,b)=
ValidGraph(c,b)\land CompleteContract(c,b)\land
Verified(c,b)\land Independent(c,v)\land NoUnresolvedBlocker(c,b).
$$

- ValidGraph: 기준선 내 유형·출처·버전·근거·관계 검토 조건 통과.
- CompleteContract: 필수 사실 및 요구별 검증 의무 그룹 완전성 통과.
- Verified: 적용되는 모든 검증 그룹 합격 또는 명시적으로 허용된 예외.
- Independent: 제작자와 최종 승인자 분리.
- NoUnresolvedBlocker: 해결되지 않은 중대 충돌·차단 사유 없음.

실제 채택은 Ready가 참이고 인증된 승인자가 대상의 정확한 버전과 예외를 보고 의사결정을 기록한 경우에만 성립한다. Ready는 승인 권고이지 승인 자체가 아니다.

## 8. 실패 모드와 방어 규칙

| 실패 모드 | 구체적 반례 및 결과 | 감지·교정 규칙(제안) | 문헌 근거 URL |
|---|---|---|---|
| 무유형 링크 | R→D가 배정인지 충족 주장인지 알 수 없어 질의가 오작동 | 일반 relatedTo는 후보 탐색만; 승인된 RBox 술어 강제 | https://doi.org/10.1007/s10270-009-0142-3 ; https://doi.org/10.1109/32.895989 |
| 부당한 추이성 | A가 B에 의존, B가 C를 사용한다고 A가 C의 요구를 구현한 것은 아님 | 경로 목적별 whitelist, 합성 결과 별도 관계, 추론 증명 | https://doi.org/10.1007/s10270-009-0142-3 ; https://doi.org/10.1016/j.jss.2008.08.026 |
| 다대다 모호성 | 설계 조각 3개 중 1개에 시험 링크만 있어도 전체 요구가 통과한 것처럼 보임 | 의무·분해·대안 그룹과 대응 구간, AND/OR/조건 명시 | https://www.nasa.gov/reference/6-2-requirements-management/ ; https://doi.org/10.1109/RE51729.2021.00024 |
| 오래된 관계 | R@2의 테스트 pass가 R@3 채택 근거로 재사용 | endpoint 버전 고정, 변경 시 suspect, 재검토 또는 근거 있는 재사용 | https://pmc.ncbi.nlm.nih.gov/articles/PMC3587459/ ; https://docs.oasis-open-projects.org/oslc-op/config/v1.0/oslc-config-mgt.html |
| 유사도를 추적 근거로 착각 | 동일한 “status”라는 단어가 UI 표시와 서버 상태를 잘못 연결 | 검색 후보 격리, 해당 요구 절·코드 구간·술어 근거 제출 | https://doi.org/10.1109/ICRE.2003.1232745 ; https://citeseerx.ist.psu.edu/document?doi=906003e7398545d362b485e63fbc0c278c2c68c9&repid=rep1&type=pdf |
| 버전 혼합 | 다른 브랜치의 TestRun과 현재 커밋의 설계를 결합 | 동일 기준선 또는 검토된 구성 호환 계약 | https://docs.oasis-open-projects.org/oslc-op/config/v1.0/config-resources.html |
| 관계 갱신 맹신 | 규칙이 인식하지 못한 구조 변경으로 링크 누락 | 자동/수동 보완 구분, 누락 질의, 도구 규칙 회귀시험 | https://pmc.ncbi.nlm.nih.gov/articles/PMC3587459/ |
| 자체 도출 미기록 | AI가 필요하지 않은 기능을 추가하고 그 이유를 사후 창작 | 근원 추적 또는 별도 자체 도출 승인; 불확실한 추정 표시 | https://www.nasa.gov/reference/6-2-requirements-management/ |
| 검증을 테스트 존재로 대체 | 테스트 파일 존재와 성공, 의무별 관측값이 뒤섞임 | Case/Run/Result/Assessment 분리, 기준선 및 assertion 앵커 | https://docs.oasis-open-projects.org/oslc-op/qm/v2.1/os/quality-management-vocab.html |
| 추적 과잉 | 모든 파일 쌍을 연결해 수정 때 유지비가 폭증 | 목적별 필수 경로와 갱신 비용 계측, 불필요한 직접 간선 삭제 정책 | https://doi.org/10.1016/j.jss.2008.08.026 ; https://doi.org/10.1002/smr.2374 |
| 제작자의 자기 승인 | 같은 작업 주체가 자신의 관계·코드를 확인하고 adopted 처리 | 인증된 독립 검토·최종 사람 판정, 역할 충돌 검증 | https://www.nasa.gov/reference/6-2-requirements-management/ ; https://www.w3.org/TR/prov-o/ |
| 필드 채우기와 진실의 혼동 | 긴 설계가 형식을 통과하지만 입력 경계·예외에 허위 내용 포함 | 사실별 근거, 모르는 값은 unknown, 의미 검토 별도 | https://discovery.ucl.ac.uk/id/eprint/749/ ; https://www.w3.org/TR/shacl/ |

### 8.1 특히 중요한 신선도 처리 절차

1. 작업 완료마다 원본 commit·diff·설계 버전·시험 실행 ID를 확정한다.
2. 이전 기준선과 비교해 실제로 변경된 endpoint의 버전 URI를 추출한다.
3. 역방향 관계를 따라 영향을 받을 링크·요구·검증 의무를 찾고 새 기준선에서 suspect로 표시한다. 이는 영향 후보 집합이지 실제 변경 필요성이 확정된 집합은 아니다.
4. 단순 rename과 의미 변경을 구별한다. AST/구문 앵커 이동처럼 근거가 검증된 경우만 자동 이전 후보를 생성한다.
5. 검토 및 필요 시험을 수행한 뒤 새 버전에 대한 관계·평가를 발행한다. 역사 기준선은 수정하지 않는다.
6. 기준선 발행 시 스키마 검사·필수 경로·관계 근거·검증 의무·승인 역할을 검사한다.
7. 검토 대기 상태를 채택 상태로 자동 전환하지 않는다.

근거: https://pmc.ncbi.nlm.nih.gov/articles/PMC3587459/ ; https://www.nasa.gov/reference/6-2-requirements-management/ ; https://docs.oasis-open-projects.org/oslc-op/config/v1.0/oslc-config-mgt.html

## 9. 약한 에이전트도 기계적으로 보완하도록 만드는 계약

이 절은 로컬 적용 제안이다. 의미를 이해하지 못하는 에이전트도 정해진 조회·입력·검사 절차를 수행할 수 있게 하되, 판단이 어려운 사실은 창작하지 않고 보류한다.

### 9.1 산출물별 보완 작업 템플릿

~~~yaml
task: fill_trace_gap
tim_version: TIM-0.1
baseline: B001
subject_version: D8@2
expected_relation: designSatisfies
expected_target_type: RequirementVersion
missing:
  - requirement_version
  - matched_acceptance_clause
  - design_anchor
  - justification
  - evidence_uri
allowed_actions:
  - read_exact_versions
  - resolve_glossary_id
  - query_accepted_graph
  - propose_claim
  - mark_unknown
forbidden_actions:
  - invent_missing_evidence
  - replace_approved_requirement
  - approve_own_change
  - promote_candidate_similarity
exit_condition:
  - proposed_claim_with_evidence
  - or_explicit_unknown_with_reason
~~~

작업 지시에는 정확한 ID, 필요한 타입·필수 필드, 허용 행동, 보류 조건을 함께 전달한다. 정규 용어와 ID는 glossary URI로 참조하고 alias는 검색 보조 정보로만 사용한다. 예컨대 “설계도 판”, “설계도 현황판”이 동일 개념인지 사전에 용어집에서 판정해야 하고 LLM이 이름의 유사성만으로 동일 개념 ID를 발급해서는 안 된다.

[근거] 기계 검증 제약은 W3C SHACL, 역할·출처는 PROV-O, 목적별 경로는 Lago 등(2009), 요구 기원 기록은 Gotel–Finkelstein(1994)에 근거한다. https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/prov-o/ ; https://doi.org/10.1016/j.jss.2008.08.026 ; https://discovery.ucl.ac.uk/id/eprint/749/

### 9.2 개발 단계별 출력 및 실패 상태

| 단계 | 에이전트가 제출할 결과 | 게이트/보류 조건 |
|---|---|---|
| 발화 정규화 | Utterance ID, 해석된 Need, 목표, 추정·열린 질문 | 출처 없음 또는 사용자 의도를 불확실하게 확정하면 보류 |
| 요구 작성 | RequirementVersion, 범위, 계약·수용 기준, 출처, 용어 ID | 필수 사실 및 근원 경로가 없으면 draft |
| 결정 및 설계 | Decision, Rationale, 대안, DesignVersion, 대응 요구 절 | 구현 배정과 부분·전체 충족 구별 |
| 변경 실행 | ChangeSet, 정확한 커밋, 바뀐 구현 위치, 영향 후보 | 이전 기준선에만 근거가 있으면 suspect |
| 시험 | 의무별 TestCase, 실행 기록, 결과·실패·미실행 근거 | 미실행은 unknown, 실패는 fail |
| 독립 판정 준비 | 링크 검토·검증 계약·남은 불확실성·사람 승인 요청 | maker와 reviewer/approver 충돌, 근거 미비 시 blocked |
| 최종 채택 | 사람이 특정 baseline/변경 묶음에 대한 결정 기록 | 채택을 그래프 유효성으로 대체하지 않음 |

목적은 사람이 판단할 사안을 줄이고 기계적으로 채울 수 있는 항목을 규칙화하는 것이다. 사람의 승인 책임까지 자동화하는 것이 아니다.

### 9.3 최소 회귀 시험 세트(제안)

| 시험 ID | 삽입 조건 | 기대 판정 |
|---|---|---|
| RT-01 | 요구 개념 ID만 있고 버전 ID 없는 implements 연결 | invalid |
| RT-02 | 문자열 제목만 같은 요구와 코드의 후보 | candidate; accepted 경로에서 제외 |
| RT-03 | 요구→설계→구현은 맞지만 시험 없음 | 설계·구현 연결 있음, 검증 unknown |
| RT-04 | 과거 요구 @2의 pass를 새 @3에 적용 | suspect 또는 invalid |
| RT-05 | A conflicts B, B conflicts C | A conflicts C를 자동 도출하지 않음 |
| RT-06 | A requires B, B requires C, 동일 논리 범위 | 근거 규칙과 함께 inferred requires(A,C) |
| RT-07 | 전체 의무 2개 중 1개만 pass | all 그룹 unknown 또는 fail(나머지 상태에 따라) |
| RT-08 | OR 그룹이지만 적용 조건을 기록하지 않음 | unknown |
| RT-09 | 요구들이 서로만 연결되고 발화·승인 근원 없음 | 고아로 보고 |
| RT-10 | 제작자와 최종 승인자가 동일 | blocked |
| RT-11 | 요구·설계·코드에 다른 baseline 혼입 | invalid/suspect |
| RT-12 | 텍스트가 길지만 필수 사실 항목이 누락 | incomplete |
| RT-13 | 링크 양방향으로 조회 | 같은 정본 관계 ID 반환 |
| RT-14 | 검토자 결정이 reject인 관계 | accepted 투영에 미포함 |
| RT-15 | 시험 스위트 pass지만 개별 요구 assertion 근거 없음 | 의무별 합격으로 승격 금지 |
| RT-16 | 동일 기준선에서 채택된 자체 도출 요구와 승인 출처 | 기원 경로 검사 통과; 자동 검증 합격은 아님 |

이 수와 시험 ID는 설명용 로컬 초기 세트이지 문헌의 최적 시험 건수가 아니다. 실제 적용 전에 우리 그래프 형상·추론기·질의 엔진에서 실행해야 한다. 테스트하지 않은 제안 코드를 실행 완료라고 하지 않는다.

## 10. 불확실성 및 조사상의 한계

- 1994년 UCL 원문, 1999년 Ramesh–Jarke 저자 선행 원고, Goknil 등의 공개 논문 및 2012년 유지보수 실험 원문 텍스트를 확인했다. Ramesh–Jarke 정식 2001년판의 서지·초록은 IEEE에서 확인했으나 정식판 전체의 표와 그림을 직접 대조하지 못했다. 표의 관계 계열과 메타모형 해석은 1999년 원고 및 출판사 초록에 기반하며 정식판과 선행 원고의 세부 술어 차이: not found.
- 출발 자료인 Lago 등(2009)의 원래 abs URL 직접 접근에는 HTTP 429가 발생했다. 출판사 대체 URL의 공개 본문 일부와 저자 기관 자료로 동일 논문을 확인했다. 전체 산업 사례의 수치·표·효과 추정량: not found.
- 일부 PDF 페이지 이미지는 서버 cache miss로 가져오지 못했으나 공개 추출 텍스트는 확인했다. 2015년 유지보수 논문의 세부 실험표와 원자료, 2021년 안전 TIM 연구의 전체 세부 결정표, 2007년 가치 기반 추적 사례 원자료는 직접 완전 확인하지 못했다. 확인한 초록·기관 레코드 이상으로 수치를 만들지 않았다.
- 2012년 Mäder–Gotel 연구는 검색 색인에서 본문의 수식과 결과를 확인했으나 직접 열린 PMC 페이지에 보안 확인이 있었다. 따라서 제시한 지표와 결과 외 세부 표 전체를 검증했다고 주장하지 않는다.
- 체계적 문헌 검토의 검색 프로토콜·전수 선별을 수행한 것이 아니다. 고전 및 주요 후속 실증, 표준의 목적 지향 문헌 조사이다.
- 한 명의 사람이 최종 판정하고 여러 AI 에이전트가 대부분의 개발을 하는 동일 조직 구조에서 이 모형의 독립 효과를 평가한 연구: not found.
- 이 상황에 최적화된 cardinality, 추적성 커버리지 기준, 허용 stale ratio, 필요 링크 수, 금전 ROI, AI 유사도 승격 임계값, 요구 명세 이전/이후의 목표별 정확도 기준: not found. 제안한 수치는 임의의 경험적 표준으로 쓰지 않고 정책·실험을 통해 확정해야 한다.
- ISO/IEC/IEEE 29148 등 유료 규격 전문에 근거한 세부 MUST 문구나 조항 번호는 전문을 확인하지 않았으므로 인용하지 않았다.
- 현재 프로젝트의 실제 ontology URI, 관계 이름, 전체 ABox와 유효한 기존 데이터는 검사하지 않았다. 본 TIM·SHACL·SPARQL은 설계 초안이고 실행 검증되지 않았다. 기존 용어집 및 TBox/RBox와의 충돌, 구 버전 데이터 마이그레이션이 후속 작업이다.
- 독립 판정, 요구 버전의 불변성, 정본 링크 주장, 목적별 named graph와 지표는 선택한 아키텍처 제안이다. 관련 문헌의 원문 규격과 동일한 구현이라거나 사용자 승인 완료라고 주장하지 않는다.

## 11. 최종 권고 — 우리 시스템에서 무엇을 바꿀 것인가

다음 권고 표의 왼쪽은 우리 구현 결정의 제안이고 오른쪽은 그 결정을 뒷받침하는 문헌이다. 문헌이 제안의 모든 세부 필드 또는 정책 임계값을 직접 입증한다는 의미는 아니다.

| 권고 | 구체적 변경 | 근거 URL |
|---|---|---|
| Ramesh–Jarke를 TIM의 고전 참조모형으로 채택 | Object·Stakeholder·Source, satisfaction/dependency/evolution/rationale의 관계 계열을 토대로 schema 정리 | https://doi.org/10.1109/32.895989 ; https://csis.pace.edu/~marchese/CS775/Papers/Ram_Jar.pdf |
| 명세 이전 추적을 먼저 보완 | Utterance→Need 및 요구 버전→Need/목표/원문/자체 도출 근거를 기록 | https://discovery.ucl.ac.uk/id/eprint/749/ ; https://www.nasa.gov/reference/6-2-requirements-management/ |
| 전체 간선 대신 목적별 핵심 경로 | 기원·영향·설계 구현·검증·결정 기억 경로를 정의하고 업무별 유지비 계측 | https://doi.org/10.1016/j.jss.2008.08.026 ; https://repositum.tuwien.at/handle/20.500.12708/52102 |
| TIM의 방향·다중성·endpoint 정의 | 관계 레지스트리 및 SHACL로 강제; 역방향은 하나의 정본에서 조회 | https://doi.org/10.1109/RE51729.2021.00024 ; https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/requirements-management-vocab.html ; https://www.w3.org/TR/shacl/ |
| 의존과 충족과 추론의 분리 | requires/refines/contains/conflicts의 형식 의미, 허용 합성과 금지 합성 기록 | https://doi.org/10.1007/s10270-009-0142-3 ; https://publications.uni.lu/bitstream/10993/12556/1/art%253A10.1007%252Fs10270-009-0142-3.pdf |
| 요구의 정체성과 버전 분리 | 개념 ID + 불변 버전 URI + 기준선; 최신 제목이나 현재 브랜치명을 근거로 사용 금지 | https://docs.oasis-open-projects.org/oslc-op/config/v1.0/oslc-config-mgt.html ; https://docs.oasis-open-projects.org/oslc-op/config/v1.0/ps01/versioned-resources.html |
| 증거와 주장의 분리 | TraceClaim에 source·버전·범위·작성 주체·검토 이력 저장 | https://www.w3.org/TR/prov-o/ ; https://doi.org/10.1109/32.895989 |
| 테스트 설계/실행/결과/의무 평가 분리 | 정확한 대상 버전, 환경, assertion별 결과를 연결하고 시험 파일 존재만으로 합격 금지 | https://docs.oasis-open-projects.org/oslc-op/qm/v2.1/os/quality-management-vocab.html ; https://www.nasa.gov/reference/6-2-requirements-management/ |
| 다대다 관계에 AND/OR 및 적용 범위 | 부모 요구 분해의 잔여 조건과 의무 그룹 완전성을 별도로 확인 | https://doi.org/10.1007/s10270-009-0142-3 ; https://www.nasa.gov/reference/6-2-requirements-management/ |
| 검색 후보와 인정 관계 격리 | IR/LLM 점수는 candidate graph에서만 활용; 독립 근거 판정 뒤 승격 | https://doi.org/10.1109/ICRE.2003.1232745 ; https://citeseerx.ist.psu.edu/document?doi=906003e7398545d362b485e63fbc0c278c2c68c9&repid=rep1&type=pdf |
| 설계·코드 변경 후 관계 재검토 | 이벤트 기반 갱신, 버전별 suspect 상태, 영향 후보 조회, 자동화 오류 회귀검사 | https://pmc.ncbi.nlm.nih.gov/articles/PMC3587459/ ; https://www.nasa.gov/reference/6-2-requirements-management/ |
| 커버리지·고아·정확도·완전성 별도 계측 | 요구·의무·코드의 분모 명시, 정답 링크 표본의 precision/recall, 근원·신선도·필수 사실 지표 | https://www.nasa.gov/reference/6-2-requirements-management/ ; https://doi.org/10.1002/smr.2374 ; https://www.w3.org/TR/shacl/ |
| maker와 approver 분리 | 실제 주체·역할 ID, 채택 근거·버전, 사람 최종 승인, 독립 검토 실패 시 보류 | https://www.nasa.gov/reference/6-2-requirements-management/ ; https://www.w3.org/TR/prov-o/ |
| 약한 에이전트의 보완을 규칙화 | 정확한 그래프 경로·누락 필드·필수 증거로 제한한 작업 템플릿, unknown 허용 | https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/sparql11-query/ ; https://doi.org/10.1016/j.jss.2008.08.026 |
| 현장 효익의 자체 실험 | 기존 방식과 비교해 정확한 추적, 변경 누락, 비용·검토 부담 측정; 외부 평균을 목표치로 강제하지 않음 | https://doi.org/10.1007/s10664-014-9314-z ; https://pmc.ncbi.nlm.nih.gov/articles/PMC3587459/ ; https://doi.org/10.1002/smr.2374 ; https://doi.org/10.1007/s00766-023-00408-9 |
