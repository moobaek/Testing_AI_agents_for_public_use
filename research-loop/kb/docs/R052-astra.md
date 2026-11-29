---
id: R052-astra
question_id: R052
domain: requirements-engineering
source: astra
title: 요구사항에 연결된 설계 근거와 대안
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-agents.json #22 — 채택한 설계뿐 아니라 요구사항 때문에 검토하고 버린 대안과 판단 기준을 남길 수 있게 한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R052 · 요구사항에 연결된 설계 근거와 대안

- 조사: gpt-6.2-astra(high) · 2026-11-29 15:03 KST
- 질문 문서: queue/R052-scout-requirements-agents-22.md

## 요약

- [확립] IBIS는 쟁점과 입장·논거를, QOC는 설계 질문과 선택지·평가 기준을 드러낸다. ADR은 한 결정을 효력과 함께 보존하고, MADR은 이를 마크다운 양식으로 기록하게 한다.[1–4]
- [확립·연구 내] 학생 설계 보고서 28건 중 22건에는 명확한 근거가, 27건에는 정보가 빠진 근거가 있었다. 한 문서에 두 종류가 함께 들어갈 수 있어 문서 단위의 ‘작성 완료’로는 공백을 찾기 어렵다.[5]
- [관행·제안] 요구 개정에서 출발해 각 대안이 어떤 기준을 충족하거나 희생했는지, 그 판단 당시 무슨 증거가 있었는지 조회할 수 있게 한다.[2][4][5][8]

## (a) 무엇을 하나의 기록으로 삼는가

| 방법 | 표현 단위와 의미 | 우리 경우에 답하는 질문 |
|---|---|---|
| [확립] 쟁점 기반 정보 시스템(Issue-Based Information System, IBIS) | 쟁점(issue)은 풀어야 할 문제, 입장(position)은 제안된 답, 논거(argument)는 특정 입장을 지지하거나 반박하는 이유다. 해결 과정에서 새 쟁점이 생길 수 있다. | ‘그때 누가 무엇을 문제 삼았고 어떤 반대가 남았나?’[1] |
| [확립] 질문·대안·기준(Questions, Options and Criteria, QOC) | 질문(question)은 설계 선택의 범위를 정한다. 대안(option)은 가능한 답, 기준(criterion)은 대안을 평가하는 바람직한 성질이다. 대안 하나가 한 기준에는 유리하고 다른 기준에는 불리할 수 있다. | ‘같은 기준으로 비교하면 어디서 상충하는가?’[2] |
| [관행] 아키텍처 결정 기록(Architecture Decision Record, ADR) | 맥락, 결정, 상태, 결과를 짧은 기록으로 보존한다. 결정 근거(rationale)는 선택에 영향을 준 제약과 이유다. 상태(status)는 제안·수락·대체 등 결정의 효력을 나타낸다. | ‘현재 어느 결정이 유효하며 이전 결정은 왜 바뀌었나?’[3] |
| [관행] 마크다운 아키텍처 결정 기록(Markdown Architectural Decision Records, MADR) | 결정 동인, 검토한 선택지, 선택 결과와 결과의 이유를 기록할 수 있다. 필요한 곳에서 대안별 장단점과 확인 방법을 더한다. | ‘검토자가 원문·대안·결과를 한 기록에서 확인할 수 있는가?’[4] |

[관행·제안] ‘대안 A 기각’과 ‘결정 D 대체’를 다른 사실로 저장한다. 전자는 특정 질문·시점에서의 비교 결과이고, 후자는 한때 유효했던 결정의 효력 변경이다. 실험 결과는 증거, 그 결과에서 선택을 정당화하는 해석은 논거로 분리한다.[1–5]

## (b) 실제 기록의 양과 품질

| 자료 | 표본과 관찰 | 해석 범위 |
|---|---|---|
| [확립·연구 내] Mirabito 등, 2024 | 116명이 참여한 학생팀 보고서 28건을 분석하고 산업 보고서 5건으로 프레임워크를 검토했다. 학생 보고서에서 명확한 근거 109개(22/28건), 정보 누락 근거 115개(27/28건)를 분류했다. | 특징(feature), 명세(specification), 증거(evidence)의 연결을 살폈다. 소프트웨어 ADR 작성의 절약 시간을 측정한 결과는 아니다.[5] |
| [확립·연구 내] Buchgeher 등, 2023 | 공개 GitHub 저장소 921개에서 ADR 사용을 식별했다. 가장 많이 사용하는 양식 기준으로 Nygard형이 723개 저장소, MADR이 129개였다. 단일 ADR 기여자가 있는 저장소는 453개였다. | 공개 저장소의 기록 행태다. 커밋 간 기간은 실제 작성 노동 시간과 다르며, 기여자 수가 심사 독립성을 보장하지 않는다.[6] |
| [확립·연구 내] Ahmeti 등, 2024 | 마이크로서비스 조직의 인터뷰 7회와 도입 후 3개월 관찰. 문서화 지침에 대한 평균 동의는 연구진의 1–4점 환산에서 2.0→2.9, 문서화 만족도는 2.5→3.1이었다. | 단일 현장의 인식 변화다. 공유 구성요소의 지식을 여러 팀이 찾는 문제까지 해결됐다고 볼 수 없다.[7] |
| [확립·문헌 지도] Hyun·Hurtado, 2023 | 체계적 매핑 연구는 결정과 산출물 사이 지식이 암묵적이거나 명시적으로 남지 않아 기존 문서와 도구에서 추출하는 접근이 많다고 보고했다. | 직접 관찰한 ADR 도입 효과와 구분해, 추적해야 할 관계를 고르는 근거로 사용한다.[8] |

[논쟁·근거 한계] 위 연구들에서 우리처럼 한 사람이 승인하는 에이전트 팀에 적용할 결정당 표준 작성 시간 또는 근거 검색 소요 시간의 인과적 감소량은 찾지 못함. 현장에서는 작성·심사에 실제 사용한 분과, 제3자가 기각 이유를 정확히 찾아내는 데 걸린 분을 따로 잰다.[5–8]

## (c) 기각된 대안까지 도달하는 그래프

[관행·제안] 예를 들어 승인 요구 R은 ‘작업 재시작 뒤에도 판정 경위를 재구성할 수 있어야 한다’이다. 질문 Q는 ‘판정 사실을 어디에 보존할까’, 대안 O₁은 추가 전용 사건 기록, O₂는 최신 상태 스냅샷이다. 기준 K₁은 이전 결정의 재현, K₂는 복원 단순성이다. 어느 쪽이 유리한지는 이 팀의 측정 또는 재현 자료로 채운다.[1][2][4][5]

| 출발 → 관계 → 도착 | 쓸 수 있는 사실 |
|---|---|
| 요구 개정 → 제기한다 → 질문, 질문 → 검토한다 → 대안 | 요구에서 당시의 대안 전체를 찾는다. 요구가 승인됐다는 사실은 특정 설계를 승인했다는 뜻이 아니다.[1][2][4] |
| 요구 개정 → 제약한다 → 기준, 평가 → 대상대안/적용기준 → 대안/기준 | ‘대안·기준’ 쌍마다 평가 ID를 부여한다. 지지·반대·미측정, 조건·단위·근거 위치를 평가에 붙인다.[2][5] |
| 증거 개정 → 뒷받침한다 → 논거, 논거 → 지지/반박한다 → 평가 | 벤치마크 결과와 사용자의 우선순위 판단을 따로 조회한다. 서로 반대되는 주장도 근거를 유지한다.[1][2][5] |
| 결정 → 해결한다 → 질문, 결정 → 선택/기각한다 → 대안, 설계 조각 → 실현한다 → 결정 | 선택과 기각 이유를 결정 시점에 묶는다. 새 결정 → 대체한다 → 옛 결정으로 효력을 추적한다.[3][4][8] |

[관행·제안] 예시 질의는 ‘R의 승인 개정 → 질문 → 기각 대안 ← 평가 → 기준’에서 출발하여 해당 평가의 근거 위치와 당시 결정 ID를 반환한다. 설계 조각이 이름을 바꿔도 개정 ID와 관계 방향으로 같은 질문에 답할 수 있다.[2][4][8]

## (d) 기록의 부작용을 줄이는 방법

[관행·제안] 사후 합리화(post-hoc rationalization)를 줄이려면 선택 전에 제기된 기준·반론·증거에 시점을 남기고, 회고에서 복원한 이유는 회고 출처를 표시한다. 숨은 기준이 새로 발견되면 새 평가를 추가해 기존 결정 당시 정보와 구분한다.[1–5]

[관행·제안] 영향이 작고 쉽게 되돌릴 수 있는 국소 선택은 이미 있는 결정 링크로 충분한지 먼저 본다. 중요 결정에도 원문을 중복 복사할 필요는 없다. 대안의 전제가 바뀌면 ‘당시 기각’은 유지하고 재검토 질문과 새 결정으로 연결한다.[3][4][6][7]

## (e) 최소 양식과 완료 검사

| 필드 | 채우는 규칙 |
|---|---|
| 식별과 효력 | 결정 ID·개정, 상태, 제안자·승인자, 결정 시점, 승인 요구 ID·개정, 질문 한 문장.[3][4][8] |
| 선택 전 비교 | 실제 검토한 대안 ID들, 적용 기준, 기준마다 관찰할 내용, 근거 위치 또는 ‘미측정’. 대안이 하나뿐이면 그 제약의 출처를 적는다.[1][2][4][5] |
| 결과와 근거 | 선택한 대안, 결정에 영향을 준 같은 기준으로 본 기각 이유, 감수한 불이익, 연결할 설계 조각과 재검토 조건.[2–5] |
| 완료 검사 | 필수 사실 집합 F 중 출처가 확인된 사실 집합 V에 대해 기록률=｜F∩V｜/｜F｜. 분모는 이 결정의 적용 필드로 확정하고 빈 분모는 미정이다. 독립 검토자가 왜 다른 대안을 버렸는지 경로로 답할 수 있어야 한다.[4][5][8] |

## 출처

[1] Kunz·Rittel · Issues as Elements of Information Systems · 1970 · <https://escholarship.org/content/qt5cj786v8/qt5cj786v8.pdf>

[2] MacLean·Young·Bellotti·Moran · Questions, Options, and Criteria: Elements of Design Space Analysis · 1991, 공저자 Bellotti 공개본 · <https://www.researchgate.net/publication/233367028_Questions_Options_and_Criteria_Elements_of_Design_Space_Analysis>

[3] Michael Nygard · Documenting Architecture Decisions · 2011 · <https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions>

[4] MADR 프로젝트 · About MADR · 웹 문서, 발행 연도 확인 못 함 · <https://adr.github.io/madr/>

[5] Mirabito 등 · Feature, specification and evidence framework for communicating design rationale · 2024 · <https://www.cambridge.org/core/journals/design-science/article/feature-specification-and-evidence-framework-for-communicating-design-rationale/324229D6DCBE5CE472AA3F47BC35665D>

[6] Buchgeher 등 · Using Architecture Decision Records in Open Source Projects—An MSR Study on GitHub · 2023 · <https://phaidra.ustp.at/api/object/o:5493/get>

[7] Ahmeti 등 · Architecture Decision Records in Practice: An Action Research Study · 2024 · <https://rebekkaa.github.io/files/2024_ECSA.pdf>

[8] Hyun·Hurtado · Traceability of Architectural Design Decisions and Software Artifacts: A Systematic Mapping Study · 2023 · <https://reference-global.com/article/10.2478/fcds-2023-0018>

## 우리 경우의 권고

| 권고 | 근거 |
|---|---|
| 질문·대안·기준과 평가 근거를 각각 주소가 있는 기록으로 만든다. | [1](https://escholarship.org/content/qt5cj786v8/qt5cj786v8.pdf) · [2](https://www.researchgate.net/publication/233367028_Questions_Options_and_Criteria_Elements_of_Design_Space_Analysis) · [5](https://www.cambridge.org/core/journals/design-science/article/feature-specification-and-evidence-framework-for-communicating-design-rationale/324229D6DCBE5CE472AA3F47BC35665D) |
| 선택·기각·대체의 시점과 요구 개정을 보존한다. | [3](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) · [4](https://adr.github.io/madr/) · [8](https://reference-global.com/article/10.2478/fcds-2023-0018) |
| 문서 길이 대신 기각 이유를 되찾는 데 걸리는 시간과 필수 사실 기록률을 잰다. | [5](https://www.cambridge.org/core/journals/design-science/article/feature-specification-and-evidence-framework-for-communicating-design-rationale/324229D6DCBE5CE472AA3F47BC35665D) · [6](https://phaidra.ustp.at/api/object/o:5493/get) · [7](https://rebekkaa.github.io/files/2024_ECSA.pdf) |
