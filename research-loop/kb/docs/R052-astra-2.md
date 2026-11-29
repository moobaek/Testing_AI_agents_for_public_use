---
id: R052-astra-2
question_id: R052
domain: requirements-engineering
source: astra-2
title: 요구사항에 연결된 설계 근거와 대안
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-agents.json #22 — 채택한 설계뿐 아니라 요구사항 때문에 검토하고 버린 대안과 판단 기준을 남길 수 있게 한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R052 · 요구사항에 연결된 설계 근거와 대안
- 다시 받음: 얇은 원문 보강
- 조사: gpt-6.2-astra(high) · 2026-11-29 15:50 KST
- 질문 문서: queue/R052-scout-requirements-agents-22.md

## 요약

관행 · 요구 한 건에서 설계 질문, 실제 검토한 대안, 평가 기준, 증거, 결정을 각각 찾아갈 수 있게 한다. 채택되지 않은 대안을 지우면 나중에 같은 요구가 바뀌었을 때 무엇을 재검토해야 할지 알기 어렵다. [1][2][3][4]  
확립 · 학생 보고서 28편 중 22편에는 명료하게 설명한 근거가 적어도 한 곳 있었다. 이것은 문서 전체 근거의 79%가 완전했다는 뜻으로 해석할 수 없다. [5]  
권고 · 선택을 앞둔 시점의 기록과 이후 확보한 증거를 날짜로 구별한다. 팀에 유용한지 확인할 때는 옛 기각 사유를 다시 찾는 성공률과 작성에 쓴 인시를 함께 잰다. [3][5][7][8]

## (a) 질문·기준·논거·결정의 의미

|표현|원자료의 구성 요소|요구공학에서 답할 수 있는 질문|
|---|---|---|
|쟁점 기반 정보 체계(Issue-Based Information System, IBIS)|쟁점(issue)은 응답할 문제, 입장(position)은 제시된 답, 논거(argument)는 그 입장을 지지하거나 반대하는 이유다. gIBIS에서는 입장이 쟁점에 응답하고, 논거가 입장에 찬성·반대한다.|누가 어떤 답을 냈고 어떤 반론이 남았는가? 반대 의견을 기각 결정과 구별할 수 있다. [1][9]|
|질문·대안·기준(Questions, Options and Criteria, QOC)|질문(question)이 설계 선택의 범위를 정하고 대안(option)이 가능한 답을, 기준(criterion)이 답을 비교할 속성을 표현한다.|어느 기준에서는 A가, 다른 기준에서는 B가 왜 유리한가? 기준을 명시하면 선택되지 않은 대안도 같은 축에서 읽을 수 있다. [2][4]|
|아키텍처 결정 기록(Architecture Decision Record, ADR)|맥락(context), 결정, 상태, 결과·영향(consequences)을 짧은 기록 하나에 묶는다. 근거(rationale)는 왜 그 맥락에서 그 선택을 했는지 설명한다.|무엇을 언제부터 따르는가? 제안 중, 수락, 폐기 또는 후속 결정으로 대체를 구별한다. 부정적 영향도 남긴다. [3][4]|
|마크다운 결정 기록(MADR)|결정 요인, 고려한 대안, 선택과 이유, 대안별 장단점, 이행 확인 방법을 적을 수 있다. 원본 양식에는 선택 항목이 있다.|의사결정자가 중시한 기준·차선책·확인 시점을 다시 읽을 수 있다. 양식이 존재하는 것만으로 충실히 작성됐다고 판단할 수 없다. [4][6]|

관행 · 기준 ‘유지보수 부담’ 자체는 찬반이 없다. ‘B는 별도 색인을 관리해야 한다’가 논거이고, 이를 뒷받침하는 원자료가 증거다. ‘부담을 감수하고 B를 택한다’가 결정이며 ‘색인 재구성 절차를 추가한다’가 그 결과다. 이는 아래 팀 예시에서 쓰는 구분이다. [2][3][4][5]

## (b) 기록을 조사한 연구와 수치의 분모

|연구·대상|측정하거나 관찰한 것|허용되는 해석|
|---|---|---|
|Mirabito 등, 2024. 학생 116명이 속한 28팀의 보고서 846쪽과 산업 보고서 코딩.|학생 문서 22/28편(79%)에서 명확한 근거 109개를 찾았다. 기능(feature), 명세(specification), 증거(evidence)의 결합이 명료한 구간에 나타났다. 산업 사례는 포화 후 5편에서 코딩을 마쳤다.|한 문서가 좋은 근거와 누락된 근거를 함께 담을 수 있다. 페이지 수는 분석 자료의 규모다. 팀이 적용했을 때의 완전성 개선량은 측정하지 않았다. [5]|
|Buchgeher 등, 2023. GitHub의 ADR 파일 6,362개를 분석한 저장소 채굴 연구.|조사한 저장소 중 약 75%는 Nygard 양식을 사용했다. ADR 10개 이상인 저장소 198개 중 165개(약 84%)에는 복수 기여자가 있었다.|표본은 공개 저장소에서 탐지된 기록이다. 복수 기여가 모든 결정의 독립 검토를 보증하지 않는다. 템플릿의 어느 절이 실제로 채워졌는지는 후속 과제로 남았다. [6]|
|Chalmers 연구진의 기업 실행 연구, 2024. 마이크로서비스 개발 조직.|도입 전 인터뷰 7회, 도입 후 관찰 3개월. 지식 전달·기록 문화·기록 우선순위에 도움이 되었다는 현장 관찰과 공유 구성요소 기록의 어려움을 함께 보고했다.|추적 기간은 3개월이며 검색 한 건당 절약된 분이나 올바른 답을 찾은 비율은 공개 초록에서 찾지 못함. [7]|
|van Heesch 등, 2011년 공개 원고. 앞선 연구의 비용 비교 사례.|산업 프로젝트에서 결정을 복원하고 상세·관계·시간순 뷰를 구성하는 데 24인시, 프로젝트 3,696인시 대비 0.65%. 처음 보는 검토자가 뷰를 공부한 시간은 평균 1시간을 조금 넘었다.|세 뷰를 만든 사례의 비용이다. ADR 한 건 작성 시간 또는 검색 응답 시간으로 환산하지 않는다. [8]|

논쟁 · 기록이 많을수록 좋은가를 판단하려면 무엇이 빠졌는지 독립적으로 알아야 한다. 2023년의 추적성 지도 연구는 여러 접근의 기록·연결 방식이 다르다고 보고한다. 이 연구는 문헌 분류이며, 위의 기업 관찰이나 원문 코딩과 같은 단위의 팀 생산성 실험으로 세지 않았다. [5][6][10]

## (c) 승인 요구에서 기각 대안까지 가는 경로

관행 · 요구의 의미 버전을 고정하고 질문 단위로 대안을 묶는다. ‘A가 빠르다’처럼 비교 대상과 조건이 빠진 간선을 피하려고 평가를 별도 노드로 둔다. 아래 관계명은 우리 제안이며 IBIS나 MADR가 정한 직렬화 형식은 아니다. [1][2][4][8]

|시작 → 관계 → 끝|조회할 때 보존하는 뜻|
|---|---|
|승인 요구 버전 → raises → 설계 질문|같은 승인 요구에 여러 결정이 달릴 수 있다. 질문에는 적용 범위·단계가 있다. [1][2][8]|
|설계 질문 → considers → 대안, 설계 질문 → judgedBy → 기준|대안은 해당 시점에 실제 고려한 것만 등록한다. 필수 제약·선호·미결정 기준을 구분한다. [2][4]|
|평가 → evaluates → 대안, 평가 → against → 기준, 평가 → cites → 증거 버전|평가에 찬성·반대·중립·미측정, 조건, 측정값·단위 또는 정성 이유, 작성 시각을 둔다. 시험 링크에는 결과가 기준과 어떻게 이어지는지 한 문장을 붙인다. [2][4][5]|
|결정 → resolves → 질문, 결정 → selects / rejects / defers → 대안|기각과 보류를 구별한다. 기각 사유는 결정 당시의 평가 ID에 연결한다. 요구가 바뀌면 과거에 유효했던 판단을 그대로 복원할 수 있다. [3][4][8]|
|설계 조각 → implementsDecision → 결정 버전, 새 결정 → supersedes → 옛 결정|구현 증거와 선택 이유를 분리한다. 후속 기록은 이전 기록의 ID를 유지한다. [3][4][8]|

관행 · 예를 들어 ‘승인된 판의 원발화를 복원할 수 있다’는 가상 요구에서 ‘원문을 어떻게 참조할까?’라는 질문을 꺼낸다. 대안 A는 가변 주소만 보관, B는 판 ID와 원문 구간을 함께 보관하는 방식이다. 원문을 수정하는 시험에서 A로 과거 구간을 복원하지 못했다면 그 시험은 ‘과거 판 재현’ 기준에 대한 A의 반대 근거다. 이 결과만으로 B의 저장 비용이나 조회 시간을 추정할 수 없다. B의 검증과 미측정 비용을 남겨 최종 판단자가 읽을 수 있게 한다. [2][4][5]

## (d) 근거 기록이 그럴듯한 사후 설명으로 굳는 경우

|실패|기록 시점의 대책|점검 방법|
|---|---|---|
|사후 합리화(post-hoc rationalization)|대안 제시·측정·결정의 시각을 분리하고 회고로 복원한 이유에는 ‘회고’와 출처를 붙인다.|결정 이후의 시험을 당시 결정의 선행 근거로 표시한 행을 반환한다. 사후 시험은 결과 검증으로 읽는다. [3][4][8]|
|숨은 기준|선택 이유에 나온 비용·시간·호환성 각각을 기준 노드에 연결하고, 하드 제약이면 권한 있는 요구를 가리킨다.|기각 사유에만 등장한 기준이 다른 대안에도 적용되는지 검토한다. 가중치의 권한 있는 출처가 없으면 비워 둔다. [2][4][5]|
|과잉 기록|반복되는 맥락은 요구 ID로 참조하고 선택을 바꿀 수 있는 차이와 근거를 우선한다. 단일 실현 가능 대안이면 그 제약을 적는다.|내용을 채우려고 허수 대안을 만들지 않는다. 문서 부담은 실측 인시와 옛 결정 복원 성공을 함께 보고 판단한다. [3][4][6][8]|
|효력을 잃은 대안|의존 요구·기준·증거 판이 바뀌면 영향받은 결정을 재검토 대상으로 표시한다.|‘현재 기각’과 ‘이전 판에서 기각’을 구분해 조회한다. 과거 반대 논거를 지워 새 결정을 정당화하지 않는다. [3][4][8]|

## (e) 최소 기록 양식과 팀 측정 방법

|입력 시점|팀 최소 양식|완료 확인|
|---|---|---|
|요구 승인 후|요구 ID·버전 / 질문 / 제안자 / 상태|질문에서 승인된 요구로 역조회된다. [1][3][8]|
|대안 검토 중|실제 대안 ID / 결정 기준과 출처 / 대안별 차이를 만든 논거 / 증거 ID·시각 또는 미측정 이유|반대나 미측정인 항목도 후보와 연결돼 있다. [2][4][5]|
|최종 결정 시|선택·기각·보류 / 이유가 된 평가 / 결정권자·시각 / 감수한 불이익 / 재검토 조건|각 기각 대안의 이유와 선택 대안의 불이익을 요구 ID에서 찾을 수 있다. [3][4][5]|
|이행 확인 시|설계 조각·검사 결과 ID / 적용 판 / 대체 결정 ID(있을 때)|결정 당시 근거와 이행 후 확인 결과의 시간순이 복원된다. [3][4][8]|

관행 · 팀 측정은 세 값으로 시작한다. 근거 완전성 C=출처까지 연결된 적용 평가 쌍 수/사전에 정한 적용 (대안,기준) 쌍 수, 복원 성공률 R=권한 있는 원결정과 기각 사유를 모두 맞힌 검색 과제 수/배정한 검색 과제 수다. 둘 다 범위 0~1이고 빈 분모는 산출 불가다. 검색 시간은 과제별 초, 작성 비용은 기록당 인분으로 재고 미완 과제와 중도 종료 시각을 별도 공개한다. 이는 문서 길이나 기여자 수를 대신할 현장 지표 제안이다. [2][5][6][7][8]

## 우리 경우의 권고

|권고|근거 출처|
|---|---|
|쟁점·대안·평가를 따로 식별해 반론에서 원요구까지 왕복한다.|[원문 1](https://www.escholarship.org/content/qt5cj786v8/qt5cj786v8.pdf) · [원문 2](https://www.mrc-cbu.cam.ac.uk/bibliography/articles/2693/) · [원문 9](https://csis.pace.edu/~marchese/CS835/Readings/p303-conklin_gibis.pdf)|
|최종 ADR에는 선택과 기각 이유, 손해, 대체 결정을 남긴다.|[원문 3](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) · [원문 4](https://adr.github.io/madr/) · [원문 8](https://web.mit.edu/richh/www/writings/doc-framework-decisions.pdf)|
|각 대안의 중요한 명세와 근거를 연결한 뒤 빠진 곳을 표시한다.|[원문 4](https://adr.github.io/madr/) · [원문 5](https://www.cambridge.org/core/journals/design-science/article/feature-specification-and-evidence-framework-for-communicating-design-rationale/324229D6DCBE5CE472AA3F47BC35665D)|
|도입 비용과 기각 사유 복원 성공을 직접 측정한다.|[원문 5](https://www.cambridge.org/core/journals/design-science/article/feature-specification-and-evidence-framework-for-communicating-design-rationale/324229D6DCBE5CE472AA3F47BC35665D) · [원문 6](https://phaidra.ustp.at/api/object/o%3A5493/get) · [원문 7](https://research.chalmers.se/en/publication/542849) · [원문 8](https://web.mit.edu/richh/www/writings/doc-framework-decisions.pdf)|

## 출처

1. Kunz & Rittel · Issues as Elements of Information Systems · 1970 · https://www.escholarship.org/content/qt5cj786v8/qt5cj786v8.pdf
2. MacLean 외 · Questions, Options, and Criteria · 1991 · https://www.mrc-cbu.cam.ac.uk/bibliography/articles/2693/
3. Michael Nygard · Documenting Architecture Decisions · 2011 · https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions
4. MADR 프로젝트 · About MADR 및 공식 양식 · 계속 갱신, 열람 2026 · https://adr.github.io/madr/
5. Yakira Mirabito 외 · Feature, specification and evidence framework for communicating design rationale · 2024 · https://www.cambridge.org/core/journals/design-science/article/feature-specification-and-evidence-framework-for-communicating-design-rationale/324229D6DCBE5CE472AA3F47BC35665D
6. G. Buchgeher 외 · Using Architecture Decision Records in Open Source Projects · 2023 · https://phaidra.ustp.at/api/object/o%3A5493/get
7. B. Ahmeti, M. Linder, R. Groner, R. Wohlrab · Architecture Decision Records in Practice: An Action Research Study · 2024 · https://research.chalmers.se/en/publication/542849
8. U. van Heesch, P. Avgeriou, R. Hilliard · A documentation framework for architecture decisions · 2011 원고 · https://web.mit.edu/richh/www/writings/doc-framework-decisions.pdf
9. Conklin & Begeman · gIBIS: A Hypertext Tool for Exploratory Policy Discussion · 1988 · https://csis.pace.edu/~marchese/CS835/Readings/p303-conklin_gibis.pdf
10. S. Hyun, J. A. Hurtado · Traceability of Architectural Design Decisions and Software Artifacts: A Systematic Mapping Study · 2023 (문헌 분류) · https://reference-global.com/article/10.2478/fcds-2023-0018
