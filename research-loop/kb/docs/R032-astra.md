---
id: R032-astra
question_id: R032
domain: requirements-engineering
source: astra
title: 다중 대화의 의도 변경과 확정
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-agents.json #2 — 사용자의 마지막 확정 의도와 에이전트가 임의로 해석한 중간 제안을 구별할 수 있게 한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R032 · 다중 대화의 의도 변경과 확정

- 조사: gpt-6.2-astra(high) · 2026-11-29 14:48 KST
- 질문 문서: queue/R032-scout-requirements-agents-02.md

## 요약

- 관행(제안) · 사람의 정정은 새 판본과 그 대상 판본을 함께 기록한다. 정정 전 이력, 현재 승인 집합, 답을 기다리는 쟁점을 각각 복원할 수 있어야 한다.[1][2]
- 확립(연구 관측) · 실제 코딩 대화 자료에는 도구·하위 에이전트 사건도 섞인다. 모의 사용자가 마음을 바꾸는 벤치마크의 문서 정렬 점수는 실제 사용자의 턴별 승인 정확도로 환산할 수 없다.[3][4][5]

## (a) 턴별 상태와 정확도의 정의

| 개념 | 이 작업의 판정 규약 |
|---|---|
| 대화 상태(dialogue state) | 관행 · 턴 t까지 접수한 사건으로부터 도출한 요구별 현재 후보, 승인 판본, 보류 사유, 열린 질문의 집합이다. 같은 입력 접두부와 정책 판본이면 같은 상태를 얻어야 한다.[1][4] |
| 의도 변경(intent revision) | 관행 · 동일 목표에 대해 행위·대상·조건·범위 중 하나 이상을 변경한 사건이다. 어느 필드를 바꿨는지, 이전 값을 유지한 필드는 무엇인지 적는다.[2][5] |
| 대체(supersession) | 관행 · 새 판본이 지정된 기존 판본의 승인 효력을 넘겨받는 상태 전이다. 출처 모델의 개정 간선만으로는 승인 권한을 증명할 수 없어 결정 사건을 추가한다.[1][2] |
| 확약(commitment) | 관행 · 권한 있는 사람이 대상 판본과 범위를 식별할 수 있게 수락한 사건이다. 에이전트의 제안·실행·시험 성공에는 각각 별도 사건 유형을 준다.[1][2][4] |
| 턴별 정확도(turn-level accuracy) | 관행 · A=Σₜ𝟙[Ŝₜ=Sₜ]/T. T는 채점할 사용자 턴 수, Sₜ는 해당 턴까지의 정답 상태, Ŝₜ는 예측 상태다. 요구 ID·판본·승인 여부·보류 집합을 모두 비교하며 T=0이면 미산출이다. 최종 턴만 맞아도 중간 오승인은 오류로 남는다.[1][4][5] |

## (b) 실제 로그와 모의 대화의 증거 범위

| 자료 | 수치와 비교 대상 |
|---|---|
| 확립 · SWE-chat 공개 자료 카드, 2026년 11월 열람 | 저장소 707개, 세션 17,968개, conversations 표 11,607,572행 중 사용자 프롬프트 229,909건이다. 대화행에는 추론·도구·메타데이터도 포함된다. is_conversational과 역할을 적용한 뒤 세며 자료 릴리스를 고정한다.[3] |
| 확립 · Dialogue-SWEBench(2026), 인격 설정을 가진 모의 사용자와 실행 시험 | 모델 평균 해결률은 OpenHands 32.9%, 대화형 OpenHands 44.1%, 스키마 기반 방법 46.9%였다. 분모는 평가 대화, 성공 조건은 해당 문제의 실행 시험 통과다. 사람 대화 자연스러움과 자동 판정 간 가중 κ=0.70, 일관성은 0.51이었다.[4] |
| 확립 · ReqClarifyBench(2026), 세 출처의 341과제, 과제당 평균 원자 요구 193개 | 여섯 모델 평균 요구 정렬(ReqAlign)은 상세히 답하는 모의 사용자 0.609, 모호하게 답하는 사용자 0.433, 의견을 바꾸는 사용자 0.439였다. 생성 문서와 기준 원자 요구의 대응을 측정한 값이다.[5] |

확립 · 같은 연구팀의 SWE-chat 논문 v2에서 Claude Code 턴의 45.7%에 사용자의 이의 제기(pushback), 4.5%에 실행 중단이 관찰됐다. 부록 F 표 6에서 사람 두 명의 독립 주석 90건에 대한 이의 제기 4분류 일치율은 80/90, κ=0.832였다. 실패 보고·정정·중단을 포괄하는 관측을 승인 판본 정답으로 치환하면 안 된다.[7]

찾지 못함 · 위 자료에서 같은 실제 대화를 턴별로 독립 주석하여 ‘이전 승인을 잘못 유지함’과 ‘맞장구를 승인으로 오인함’의 발생률을 보고한 결과는 확인하지 못했다. 현장 승인 오류율은 별도 주석이 필요하다.[3][4][5]

## (c) 제안·정정·철회·확정의 사건 원장

관행 · 사건 소싱(event sourcing)은 순서가 정해진 변경 사건을 저장하고 이를 재생하여 현재 상태를 계산한다. 이 설계는 사건을 추가할 때만 권한을 검증하고, 재생에는 그 시점의 역할·정책 판본을 입력으로 쓴다.[1][2]

| 사건 | 입력·효과 |
|---|---|
| Proposed | 작성자·후보 판본·출처 턴을 저장한다. 승인 집합은 그대로다.[1][2] |
| Corrected | 대상 판본, 기준 판본, 바뀐 필드, 새 판본, 정정 구간을 기록한다. 승인된 내용에 대한 사람의 명시적 이의는 그 부분을 보류한다. 모델의 추측은 기존 승인을 정지시키지 않는다.[1][2][5] |
| Withdrawn | 권한자의 철회가 가리키는 원자 요구에만 효력을 준다. 복합 요구 중 하나의 철회는 형제 요구로 전파하지 않는다.[1][2] |
| Confirmed | 독립 승인자, 명시적 수락 턴, 검토한 정확한 판본, 범위를 기록한다. 새 판본 승인과 지정한 구판의 대체를 원자적으로 반영한다.[1][2] |

관행 · 공통 필드는 eventId(재시도 키), streamId(대상 요구 계열), sequence(스트림 순번), expectedVersion(기대한 직전 판본), actorRole, sourceTurnId, sourceRevision, evidenceSpan, targetIds[], policyVersion이다. 상호 배타적인 여러 요구를 한 번에 바꾸는 승인은 배치 ID로 묶어 전체 성공 때만 적용한다.[1][2][3]

## (d) 자주 틀리는 네 장면

| 위험 | 판정 예 |
|---|---|
| 최근성 편향(recency bias) | 확립 · 긴 문맥의 검색·질의응답 실험에서 관련 사실의 위치를 옮기면 결과가 달라졌다. 관행 · 최신 발화의 적용 대상을 먼저 해석한다. “표만 바꿔”는 해당 표 밖의 기존 승인을 삭제할 근거가 없다.[6][1] |
| 모순 | 관행 · 같은 필드에 둘 이상의 값이 남고 대체 범위가 불명확하면 conflict 사건을 남기고 그 원자 요구의 실행을 보류한다. 다른 승인 요구는 계속 조회할 수 있다.[1][2][5] |
| 문맥 절단 | 관행 · 모델 입력이 잘리더라도 원장의 순번은 유지한다. 스냅숏이 참조하는 끝 사건 이후를 재생하고 순번 누락·선행사 누락이면 부분 상태로 표시한다.[1][3][6] |
| 잘못된 동의 | 관행 · “응”이 바로 앞의 단일·판본 고정 확인 질문에 답하고 화자 권한이 확인될 때만 그 판본을 확정한다. 제안 두 개 뒤의 “좋아”는 복수 대상의 범위를 묻는 열린 질문으로 둔다.[1][2][5] |

## (e) 같은 로그에서 같은 승인 집합 만들기

1. 관행 · 원문·사건·상태 투영(projection)을 별도 그래프에 두고, 사건은 원문 턴과 판본에 연결한다. 자료 카드의 turn_id는 릴리스 간 안정적이지 않으므로 원문 반입 시 릴리스와 세션을 함께 식별한다.[1][2][3]
2. 관행 · 검증된 원장 순서로 사건을 읽는다. 같은 ID·내용의 재전송은 한 번만 적용하고, 동일 ID의 다른 내용이나 예상 판본 불일치는 충돌로 보낸다. 화면 표시 시각이나 모델이 읽은 순서는 권위 순서로 사용하지 않는다.[1]
3. 관행 · 이전 상태와 유효 사건에 위 표의 전이 하나를 적용한다. 대상이 불명확하면 열린 질문을 기록한다. 이전 승인에 명시적 이의가 제기된 범위만 보류하고 어떤 근거가 더 필요한지 저장한다.[1][2]
4. 관행 · 출력 집합은 ‘해당 시점에 유효한 Confirmed가 있고, 그 뒤 대체·철회·보류가 없는 원자 판본’이다. 결정→판본→원문과 설계 조각→판본의 경로를 저장해 구판에 연결된 설계·시험을 재검토 대상으로 찾는다.[1][2]

관행 · 재생 예시에서 T1의 “표와 그래프를 내자”는 독립 후보 A·B를 만든다. T2에서 사람이 A와 B를 각각 승인하면 {A₁,B₁}, T3 “그래프는 빼줘” 뒤에는 {A₁}이다. T4의 에이전트 제안 “표도 이미지로?”만으로는 집합이 변하지 않는다. T3 재전송과 원장 전체 재생 양쪽에서 같은 집합, 같은 근거 턴이 나와야 한다.[1][2]

관행 · 프로젝트별 분리 시험에서 접두부마다 정답 상태를 봉인한다. 전체 턴 정확도와 함께 정정 턴만의 정확도, 철회 후 재등장 건수, 무권한 승인 건수, 모호한 동의가 보류된 비율을 원계수와 함께 보고한다. 비교군은 최신 문장만 사용, 전체 대화 자유 요약, 사건 재생이다.[1][3][4][5][6]

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 정정 대상·출처 턴·승인자를 명시하고 구판 이력을 보존한다. | [1](https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing) · [2](https://www.w3.org/TR/prov-o/) · [3](https://huggingface.co/datasets/SALT-NLP/SWE-chat/blob/main/README.md) |
| 실제 대화와 모의 인격별 성적을 따로 보고한다. | [3](https://huggingface.co/datasets/SALT-NLP/SWE-chat/blob/main/README.md) · [4](https://arxiv.org/html/2606.13995v1) · [5](https://arxiv.org/html/2610.13022v1) |
| 중간 턴의 오승인·철회·문맥 절단을 접두부별로 채점한다. | [1](https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing) · [5](https://arxiv.org/html/2610.13022v1) · [6](https://arxiv.org/abs/2307.03172) |

## 출처

[1] Microsoft Azure Architecture Center · Event Sourcing pattern · 웹판, 2026년 열람 · <https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing>

[2] W3C · PROV-O: The PROV Ontology · 2013 · <https://www.w3.org/TR/prov-o/>

[3] SALT-NLP · SWE-chat: Coding Agent Interactions From Real Users in the Wild, dataset card · 2026년 열람 · <https://huggingface.co/datasets/SALT-NLP/SWE-chat/blob/main/README.md>

[4] B. King·J. Flanigan · Dialogue-SWEBench: A Benchmark for Dialogue-Driven Coding Agents · 2026 · <https://arxiv.org/html/2606.13995v1>

[5] M. Chen 등 · Don’t Guess, Just Ask: Evaluating Interactive Requirement Clarification for Repository-Level Software Development · 2026 · <https://arxiv.org/html/2610.13022v1>

[6] N. F. Liu 등 · Lost in the Middle: How Language Models Use Long Contexts · 2023 · <https://arxiv.org/abs/2307.03172>

[7] J. Baumann 등 · SWE-chat: Coding Agent Interactions From Real Users in the Wild · 2026년 v2 · <https://arxiv.org/html/2604.20779v2>
