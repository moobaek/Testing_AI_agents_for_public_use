---
id: R036-astra
question_id: R036
domain: requirements-engineering
source: astra
title: 검증 가능한 명세 문장 작성
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-agents.json #6 — 약한 에이전트도 요구사항 종류별 필수 항목을 채우고 검증 가능한 문장을 작성하도록 한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R036 · 검증 가능한 명세 문장 작성

- 조사: gpt-6.2-astra(high) · 2026-11-29 14:56 KST
- 질문 문서: queue/R036-scout-requirements-agents-06.md

## 요약

- 관행(제안) · 승인된 의무에 식별자를 주고 ‘언제, 어느 시스템이, 무엇을 해야 하는가’를 EARS로 쓴다. 시험 조건과 합격 경계를 별도 필드로 두어 개정 시 어떤 시험을 다시 해야 하는지 찾는다.[1][2][3]
- 확립(연구 관측) · 이슈 제목에서 만든 명세는 문장 품질 점수가 높아도 평가자 사이에 의견 차이가 컸다. 이해관계자의 실제 의도, 구현 가능성, 시험 근거에는 각각 별도 확인이 필요하다.[1][4][5]
- 확립 · ISO/IEC/IEEE 29148:2018 공개 개요는 생명주기 요구공학 절차와 정보 항목의 범위를 제시한다. 아래 필드명과 전이 규칙은 팀 제안이다.[3]

## (a) 문장 품질·EARS 패턴·측정 가능성

| 속성 | 작성자가 통과시켜야 할 질문 |
|---|---|
| 원자성(atomicity, singularity) | 관행 · 독립적으로 실패 가능한 의무가 하나인가? 목적·근거는 별도 필드로 옮긴다. 공유 조건이 있는 의무를 나누면 그 조건을 양쪽 판본에 연결한다.[1][4] |
| 필요성(necessity) | 관행 · 이 의무를 빼면 어느 상위 목표·승인 결정이 달성되지 않는가? 상위 근거의 식별자와 영향을 남긴다.[1] |
| 실현 가능성(feasibility) | 관행 · 제약된 자원·예산·기술·환경에서 달성할 증거가 있는가? 성능 여유나 외부 의존성이 미확인이라면 조사 항목을 열고 근거를 기다린다.[1][5] |
| 검증 가능성(verifiability) | 관행 · 시험·분석·검사·시연 중 어떤 방법으로 관찰자가 합격과 불합격을 구별하는가? 같은 입력·환경에서 같은 판정 기준을 적용할 수 있어야 한다.[1][4] |
| 측정 가능한 품질 속성(measurable quality attribute) | 관행 · 지표, 단위, 시작·종료 사건, 환경·부하, 모집단/시간창, 집계, 비교 연산자, 경계값·허용오차, 출처를 기록한다. “빠르게”만 있으면 임계값은 미결이다.[1][3] |

확립 · EARS(Easy Approach to Requirements Syntax)는 전제조건 0개 이상, 발생 사건 최대 1개, 시스템 이름 1개, 응답 1개 이상을 허용한다. 아래는 원저자의 패턴을 우리 필드 기호로 표시한 것이며 S는 책임 시스템, R은 응답이다. 팀의 원자성 규약은 독립 시험이 가능한 응답을 나누는 추가 제약이다.[1][2]

| 패턴 | 구조 | 적용 범위 |
|---|---|---|
| 상시 | S SHALL R | 모든 해당 운용 상황에서 성립하는 의무.[2] |
| 사건 | WHEN 사건, S SHALL R | 한 사건의 발생이 응답을 촉발한다.[2] |
| 상태 | WHILE 상태, S SHALL R | 상태가 참인 기간 동안 의무가 성립한다.[2] |
| 선택 기능 | WHERE 기능 포함, S SHALL R | 그 기능을 탑재한 구성에서만 적용한다.[2] |
| 원치 않는 상황 | IF 비정상 사건, THEN S SHALL R | 실패·오입력 등 지정한 조건에서의 응답이다.[2] |
| 복합 | WHILE 상태, WHEN 사건, S SHALL R | 상태 안에서 사건이 발생하는 경우다. 조건의 결합과 적용 범위를 보존한다.[2] |

## (b) 명세 작성 실험의 점수와 한계

| 자료·비교 조건 | 결과와 해석 |
|---|---|
| 확립 · Paiva 등(2026). 공개 저장소 5곳에서 기능 요청 제목 150개를 뽑아 o3-mini와 DeepSeek R1에 무예시·소수 예시·전문가 역할 지시를 적용했다. 후보 900개를 별도 모델이 5점 척도로 평가했다.[4] | 비모호성·검증 가능성·단일성의 전체 평균은 각각 4.25점을 넘었다. o3-mini 소수 예시 조건의 단일성 평균은 4.77/5였다. 문장과 근거 제목에서 판정할 수 있는 품질에 한정된다.[4] |
| 확립 · 같은 연구의 사람 검증. 층화 표본 50개에 평가자 5명이 참여했다.[4] | 사람 평균 대 모델 점수의 순위상관 ρ는 비모호성 0.326, 검증 가능성 0.424, 단일성 0.488이었다. 사람 사이의 순서형 Krippendorff α는 0.150~0.394로 낮았다. 유의한 순위상관은 개별 명세에 대한 동일 판정을 보장하지 않는다.[4] |
| 확립 · Ronanki 등(2023). 동일 여섯 질문에 전문가 5명과 ChatGPT가 쓴 응답 총 36개를 다른 전문가 5명이 7개 속성으로 평가했다.[5] | 질문×속성 조합 42개 중 사람 평균이 앞선 4개는 실현 가능성 또는 비모호성에 속했다. 산출물이 요구의 실질적 구현에 성공했는지를 재는 실험은 아니었다.[5] |
| 관행 · 제품 적용 사례 | Kiro의 요구 우선 흐름은 요구 문서, 기술 설계, 구현 과제를 연결하고 요구 문서에 EARS를 사용한다. 위 연구와 동일 입력에서 ‘EARS 템플릿만 적용’ 대 ‘LLM으로 작성’의 생산 시스템 결함률을 비교한 실험은 찾지 못함.[4][5][6] |

## (c) 에이전트가 채울 필드와 시험 경계

| 필드 | 형식·확인 규칙 |
|---|---|
| identity / provenance | 요구 ID·불변 판본 ID·승인 결정 ID·출처 구간·용어집 판본. 원문에서 정한 의무와 설계자가 선택한 방법을 추적할 수 있어야 한다.[1][3] |
| actor / system / boundary | 행위자는 요청을 시작하는 주체, 시스템은 응답 의무의 주체, 경계는 외부 시스템·관찰 위치·책임 범위다.[1][2] |
| state / trigger / response | 상태는 지속 조건, 사건은 순간 변화, 응답은 관찰 가능한 결과다. ‘요청 시’와 ‘요청이 처리 중인 동안’은 다른 패턴으로 기록한다.[1][2] |
| exception / relatedId | 예외 조건·기대되는 복구·적용 우선순위를 적고 독립 실패 행동은 별도 요구에 연결한다. 승인되지 않은 복구 방안은 미결 항목이다.[1][2] |
| acceptance / evidence | 사전 상태·자극·관찰·합격 술어·환경·시험 ID를 기록한다. 정량 기준에는 단위, 집계와 경계값 출처가 있어야 한다. 수행 전 계획과 실제 결과에 다른 ID를 쓴다.[1][3][6] |

관행 · 가상으로 승인된 입력이 “승인된 요청만 실행 대기열에 들어간다”라면 상시 규칙 ‘실행 대기열은 승인된 요청만 포함해야 한다’를 작성한다. 검증 술어는 ‘대기열의 모든 원소에 대해 등록 당시 유효한 승인 판본이 존재’다. 미승인 요청을 입력한 뒤 해당 ID 부재를 확인하는 음성 사례를 둔다. 승인된 모든 요청의 즉시 등록, 거절 사유 표시, 자동 재시도는 이 발화로 정해지지 않는다.[1][2][4]

관행 · 정량 예시는 별도로 ‘승인된 목표가 p95≤T ms’라고 가정한다. 시작·종료 사건 차이를 ms로 측정하고, 지정 부하·시험창에서 유효 표본 n개를 오름차순으로 정렬한다. 팀이 최근접 순위 방식을 선택한 경우 p95=x⌈0.95n⌉(1부터 색인), 합격은 p95≤T이다. 실패·시간초과·표본 0 처리 규칙, 부하, T가 미합의이면 시험을 통과로 판정할 수 없다. 이는 설계 예시이며 T의 값을 추정하지 않는다.[1]

## (d) 잘 쓴 문장이 숨길 수 있는 세 가지 결함

- 관행 · **실현 불가능**. “외부 장비 단절 중에도 즉시 확정 응답”은 문법상 채울 수 있다. 누가 확정할 권한과 관측값을 갖는지, 단절 상태에서 증명할 수 있는지를 확인한다. 원문이 미정이면 설계 조각에 임의 해결책을 고정하지 않는다.[1][2][5]
- 관행 · **빠진 품질 제약**. 정상 사례만 채워져 있다면 지연·부하·예외·권한 중 상위 결정이 언급한 사실을 요구·기준·시험으로 추적한다. 근거가 없는 항목은 열린 질문으로 남긴다. 문서 길이로 완전성을 판정하면 이 누락을 발견할 수 없다.[1][3][4]
- 관행 · **과도한 구현 지정**. “상태 변경을 통지”하기만 승인됐을 때 특정 큐 제품이나 저장 포맷을 선택하면 그 선택의 대안과 근거를 설계 결정에 기록한다. 원문이 인터페이스 형식을 강제할 때에만 그 형식을 요구 제약에 포함한다.[1][3][6]

## (e) 버전 있는 템플릿과 변환 규칙

관행 · 제안 템플릿 v1의 한 행은 `ReqVersion(id, rev, parentIntent, decision, sourceSpan, glossaryRev, pattern, actor, system, scope, state, trigger, response, exceptionRefs, acceptanceRefs, openIssues, supersedes)`이다. 인수 기준은 `Criterion(id, reqRev, setup, stimulus, observation, predicate, method, environment, testRef)`로 개별 관리한다. 필수 값 미상이면 명세 초안 상태를 유지한다.[1][2][3]

1. 관행 · 승인 의도 판본의 상태·조건·수치·부정을 추출하고 독립적으로 실패 가능한 의무마다 ID를 부여한다. 팀 용어집에 대응하지 않는 이름은 근거와 함께 검토 대상으로 남긴다.[1][2]
2. 관행 · 패턴을 선택해 문장을 만들고 원문과 양방향 점검한다. ‘원문에 있으나 명세에 빠진 사실’과 ‘명세에 있으나 출처가 없는 사실’을 각각 기록한다. 측정 절차에 필요한 새 결정도 승인을 참조해야 한다.[1][3][4]
3. 관행 · 설계 조각→요구 판본, 체크 항목→인수 기준, 시험 실행→시험 사례 간선을 만든다. 수정 시 새 판본이 구판을 대체하고 의존 간선을 역조회해 영향받는 설계·시험을 표시한다.[1][3][6]
4. 관행 · 독립 검토자가 필요성·실현 가능성·측정 가능성을 따로 확인한다. 자동 문법 검사, 실제 시험 통과, 사람의 채택 결정은 별도 상태와 근거로 남긴다. 완료율은 승인 원문에서 확인한 사실 중 검증 경로가 연결된 사실 수/확인된 대상 사실 수로 계산하며 분모 0은 미산출이다.[1][3][4]

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 승인 의무를 EARS 문장과 독립 시험 가능 단위로 작성한다. | [1](https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/) · [2](https://alistairmavin.com/ears/) |
| 측정 경계·예외·필요성·실현 가능성의 증거를 별도로 검토한다. | [1](https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/) · [3](https://committee.iso.org/standard/72089.html) · [4](https://link.springer.com/article/10.1007/s00766-026-00462-z) · [5](https://arxiv.org/pdf/2307.07381) |
| 판본별로 요구·설계·과제·시험과 승인 결정을 잇는다. | [1](https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/) · [3](https://committee.iso.org/standard/72089.html) · [6](https://kiro.dev/docs/specs/feature-specs/) |

## 출처

[1] NASA · Systems Engineering Handbook, Appendix C: How to Write a Good Requirement · 2016년 개정 2판 · <https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/>

[2] A. Mavin · EARS, The EARS Patterns · 기법 최초 발표 2009, 저자 웹판 2026년 열람 · <https://alistairmavin.com/ears/>

[3] ISO/IEC/IEEE · 29148:2018, Systems and software engineering — Life cycle processes — Requirements engineering · 2018년 제2판 공개 개요 · <https://committee.iso.org/standard/72089.html>

[4] G. Paiva·E. D. Canedo·G. P. R. Filho · From issue titles to requirements: an empirical study of large language models and prompt engineering strategies · 2026 · <https://link.springer.com/article/10.1007/s00766-026-00462-z>

[5] K. Ronanki·C. Berger·J. Horkoff · Investigating ChatGPT’s Potential to Assist in Requirements Elicitation Processes · 2023 · <https://arxiv.org/pdf/2307.07381>

[6] Kiro · Feature Specs · 제품 문서, 2026년 열람 · <https://kiro.dev/docs/specs/feature-specs/>
