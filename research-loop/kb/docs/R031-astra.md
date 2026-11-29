---
id: R031-astra
question_id: R031
domain: requirements-engineering
source: astra
title: 대화 발화에서 요구사항 추출
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-agents.json #1 — 대화 원문과 검증 가능한 요구사항 사이에 출처가 보존되는 변환 절차를 마련한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R031 · 대화 발화에서 요구사항 추출

- 조사: gpt-6.2-astra(high) · 2026-11-29 14:46 KST
- 질문 문서: queue/R031-scout-requirements-agents-01.md

## 요약

- 확립 · 요구 한 건의 근거는 판본이 고정된 발화의 문자 구간으로 지정할 수 있다. 같은 구간에서 독립 검증 가능한 여러 요구가 나올 수 있다.[1][2]
- 확립(연구 관측) · RECOVER는 축구 시스템 대화 133턴에서 관련 턴 51개 중 12개를 놓쳤다. 관련 턴을 찾는 성적과 그 턴의 의무·예외를 정확히 복원하는 성적은 따로 측정해야 한다.[3]
- 관행(우리 제안) · 원문에 없는 조건은 질문으로 남기고, 추출기가 반환하는 것은 근거 있는 후보까지로 한정한다.[1][3][4]

## (a) 무엇을 한 건으로 셀 것인가

| 용어 | 의미와 판정 단위 |
|---|---|
| 요청(request) | 관행 · 이 문서에서는 행위·결과·변경을 바라는 발화 행위다. 희망, 질문, 거절도 원문에는 보존하고 의무성은 따로 표기한다.[3][5] |
| 요구사항(requirement) | 확립 · 이해관계자의 필요, 시스템이 갖출 성질·능력, 또는 이를 문서화한 표현이다. 여기서 원자적 요구는 다른 의무와 독립적으로 만족 여부를 판정할 수 있는 한 가지 의무다.[1][5] |
| 인수 기준(acceptance criterion) | 확립 · 이해관계자가 산출물을 받아들이기 위해 충족해야 하는 조건이다. 관행 · 후보에는 사전 상태, 관찰할 출력, 통과 술어를 연결하고 합의되지 않은 임계값은 비워 둔다.[1][5] |
| 출처 구간(source span) | 확립 · 텍스트 위치 선택자(text position selector)는 논리 순서의 유니코드 코드 포인트로 시작은 포함하고 끝은 제외한다. 관행 · 발화 판본과 정확한 인용 문자열도 보존하여 한글·이모지·중복 구절에서 잘못된 재연결을 검출한다.[2] |

확립 · 정밀도(precision) P=TP/(TP+FP), 재현율(recall) R=TP/(TP+FN), F1=2TP/(2TP+FP+FN)이다. TP는 일치한 예측, FP는 남은 예측, FN은 남은 정답 건수이고 값의 범위는 0~1이다.[3][4] 관행 · 아래 벤치마크는 분모 0을 해당 지표 산출 불가로 표시하고 원계수를 함께 낸다. 턴, 요구, 근거 구간 중 어느 단위를 썼는지 명시한다.[2][3][4]

## (b) 대화 추출 연구에서 확인된 수치

| 자료·비교 기준 | 측정 결과와 해석 |
|---|---|
| 확립 · RECOVER 개정본(2025), 가상 축구협회 대화 한 편, 133턴. 저자 두 명이 관련성을 독립 판정한 뒤 이견을 조정했다.[3] | 표 III의 TP 39, FP 23, FN 12, TN 59에서 P=62.9%, R=76.5%, F1=69.0%를 재계산했다. 이는 턴 이진 분류다. 합의 전 우연보정 일치계수는 찾지 못함.[3] |
| 확립 · 같은 연구의 후속 전문가 평가와 별도 현장 대화.[3] | 관련성이 있다고 남은 51턴 중 31턴은 네 평가자 모두 요구를 도출했다. 별도 대화의 정제 후 규모는 271·143·165턴이었다. 표 VI의 누락 비율은 **버려진 턴**을 재검토한 비율이므로 전체 정답 요구에 대한 누락률로 쓰면 안 된다.[3] |
| 확립 · Almeida 등(2025), 두 사례의 면담 전사, 사람이 만든 기준 요구 WEPGCOMP 46건, +Lugar 34건. GPT-4와 DeepSeek-V3를 같은 사례에서 비교.[4] | 표 3·4의 F1은 각각 WEPGCOMP 44%·42%, +Lugar 68%·56%다. GPT-4의 FP/FN은 각각 25/28건, 7/13건이다. 저자들은 복합 요구가 여러 정답과 대응했다고 설명한다. 따라서 해당 표에서 추출 항목 수와 오류 수를 단순 합산해 새 정확도를 계산하지 않는다.[4] |

확립(서지) · 세 번째 시드 DOI `10.1016/j.dte.2026.100098`는 저자 소속 기관의 목록에서 저자·제목·권호를 확인했다. 출판사 본문 접근이 제한되어 이 연구의 성능 수치는 인용하지 않았다.[7] 위 두 연구의 한국어 코딩 대화에 대한 동일 조건 성능도 찾지 못함.[3][4]

## (c) 발화에서 후보와 근거까지

1. 관행 · 발화 ID, 화자, 순서, 판본과 원문을 먼저 고정한다. 편집본·요약본의 좌표를 원문 좌표로 간주하면 안 된다. 각 후보의 근거 목록에는 주된 의무 구간과 조건·선행사 구간을 구별한다.[2][3]
2. 관행 · 절을 나눈 뒤 독립적인 실패 사례를 구성한다. 두 동작 중 하나만 실패할 수 있다면 두 후보를 만든다. 공동 조건·부정·예외는 필요한 양쪽에 연결하고, 선택지 “A 또는 B”의 논리합은 보존한다.[1][4]
3. 관행 · 상호참조 해소(coreference resolution)에서는 “그 화면”의 후보 선행사를 이전 턴에서 찾아 ID로 연결한다. 가능한 화면이 여럿이면 후보 집합을 그대로 남긴다. 화자의 예시, 추측, 확정, 철회에는 다른 발화행위 유형을 준다.[2][3]
4. 관행 · 예시 발화 “작업표를 저장하고, 실패하면 그 화면에 이유를 보여줘”에서 저장과 실패 이유 표시를 따로 세며, 두 번째에 실패 조건과 화면의 선행사를 연결한다. 선행사가 없다면 화면만 미해결로 둔다. “3초 안에” 같은 수치를 보강하지 않는다.[1][2][4]

## (d) 누락·과잉 약속·분포 변화

| 실패 | 재검토할 관찰 증거 |
|---|---|
| 관행 · 추출기가 예외 절을 누락 | 각 출처 절을 후보, 배경, 질문, 철회, 무관 중 하나에 대응시킨다. 어느 곳에도 대응하지 않는 절은 검토함으로 보낸다.[1][3] |
| 관행 · “가능할까?”를 납품 약속으로 승격 | 화자의 질문 구간과 답변 구간을 따로 보존하고 승인은 별도 결정 노드로 요구한다. 인사·맞장구를 양성으로 분류한 실제 사례가 있다.[2][3] |
| 관행 · 서로 다른 변경을 하나로 합침 | 조건과 결과가 독립적으로 바뀌는지 검사하고, 분할 전후의 근거 연결을 비교한다. 평가에서도 한 예측의 중복 득점을 막는다.[1][4] |
| 논쟁 · 연구 수치를 현장에 이전 가능하다는 가정 | 면담 전사, 실제 개발 회의, 한국어 명령·생략형 채팅을 별도 층으로 측정한다. 관찰된 실험 범위를 벗어난 목표 성능은 미정이다.[3][4] |

## (e) 이름 있는 그래프와 재현 가능한 평가

관행(설계 가정) · 자원 기술 프레임워크(RDF)의 이름 있는 그래프(named graph)에 안정적 식별자를 부여한다. 아래 이름과 제약은 이 팀의 제안이며 기존 저장소의 어휘와 대응표를 만들어 적용한다.[2][6]

| 그래프 | 최소 레코드와 무결성 규칙 |
|---|---|
| 원문 | Turn(id, conversation, ordinal, speaker, revision, text), Span(turnRevision, start, end, exact). text[start:end]와 exact가 일치해야 하며, 개정본은 새 ID를 받는다.[2][6] |
| 후보 | Candidate(id, actor, modality, trigger, action, object, exception, criterion, evidence[], unresolved[]). 원문에 없는 값은 미상으로 기록하고 유형·용어에는 사전 ID를 쓴다. 한 후보는 하나 이상의 근거를 가져야 한다.[1][2][5] |
| 결정·검증 | Decision(actor, candidateVersion, outcome), TestCase(checksRequirement), TestRun(exercisedCase, evidence). 승인자와 작성자를 대조하고, 요구→인수 기준→시험 사례→실행의 연결 누락을 질의한다.[1][6] |

관행 · 대화 단위로 학습·개발·시험을 분리하고 원문 판본, 분할 목록, 용어집, 지침, 프롬프트와 모델 판본을 고정한다. 주석자 둘이 독립적으로 후보·근거를 작성하고 제3의 판정 또는 합의로 정답을 봉인한다. 합의 전 턴 관련성 일치율과 구간 일치 F1을 따로 남긴다.[2][3][4]

관행 · 비교군은 모든 요청형 턴을 뽑는 규칙, 문맥 없는 단일 턴 추출, 전체 선행 대화 추출이다. 엄격 채점은 같은 턴 판본·구간 집합·용어 ID·양태·조건·행위·대상이 일치하는 정답과 예측을 최대 일대일 대응한다. 의미상 동등하나 경계만 다른 건은 별도 사람 판정표에 남긴다. 누락, 무근거 추가, 부정 반전, 잘못된 선행사, 분할 오류를 대화별로 내면 다음 검토자가 원문까지 역추적할 수 있다.[1][2][3][4]

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 의무별 후보를 만들고 공동 조건과 원문 좌표를 보존한다. | [1](https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/) · [2](https://www.w3.org/TR/annotation-model/) · [4](https://werpapers.dimap.ufrn.br/papers/WER2025/wer202511.pdf) |
| 관련 턴 탐지·요구 내용·근거 구간을 독립 채점한다. | [2](https://www.w3.org/TR/annotation-model/) · [3](https://arxiv.org/html/2411.19552v2) · [4](https://werpapers.dimap.ufrn.br/papers/WER2025/wer202511.pdf) |
| 후보에서 승인까지는 명시적인 결정 간선을 거친다. | [1](https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/) · [5](https://www.gasq.org/files/content/gasq/downloads/certification/IREB/IREB%20FL/ireb_cpre_glossary_en_2.2.pdf) · [6](https://www.w3.org/TR/rdf11-concepts/) |

## 출처

[1] NASA · Systems Engineering Handbook, Appendix C: How to Write a Good Requirement · 2016년 개정 2판 · <https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/>

[2] W3C · Web Annotation Data Model · 2017 · <https://www.w3.org/TR/annotation-model/>

[3] G. Voria 등 · RECOVER: Toward Requirements Generation from Stakeholders’ Conversations · 2025년 v2 · <https://arxiv.org/html/2411.19552v2>

[4] C. Almeida 등 · From Elicitation Interviews to Software Requirements: Evaluating LLM Performance in Requirement Generation · 2025 · <https://werpapers.dimap.ufrn.br/papers/WER2025/wer202511.pdf>

[5] M. Glinz·IREB · Glossary of Requirements Engineering Terminology, v2.2.0 · 2025 · <https://www.gasq.org/files/content/gasq/downloads/certification/IREB/IREB%20FL/ireb_cpre_glossary_en_2.2.pdf>

[6] W3C · RDF 1.1 Concepts and Abstract Syntax · 2014 · <https://www.w3.org/TR/rdf11-concepts/>

[7] A. Stein·A. Mirzai·J. Axmann·T. Vietor · Integrating the capabilities offered by large language models into the requirements engineering process · 2026, Digital Engineering 10, 100098. TU Braunschweig 기관 서지 · <https://www.tu-braunschweig.de/en/ik/research/publications>
