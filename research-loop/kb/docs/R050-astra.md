---
id: R050-astra
question_id: R050
domain: requirements-engineering
source: astra
title: 누락된 요구사항 추적 링크 복원
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-agents.json #20 — 끊어진 추적 관계를 후보로 복원하되 근거와 검토 없이 확정하지 않게 한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R050 · 누락된 요구사항 추적 링크 복원

- 조사: gpt-6.2-astra(high) · 2026-11-29 15:00 KST
- 질문 문서: queue/R050-scout-requirements-agents-20.md

## 요약

- [확립·연구 내] 그래프를 쓴 DSDR에서 상위 20개 후보의 재현율은 eTour 0.870, Dronology 요구→코드 0.446이었다. 같은 설정의 정밀도는 각각 0.231과 0.136이었다. 후보를 넓게 찾는 능력과 검토 없이 확정할 만한 정확도는 별도 지표다.[2]
- [관행·제안] 검색은 누락 후보를 제시하고, 독립 검토자는 같은 버전의 행동·설계·검증 근거를 보고 관계 유형별로 결정한다.[1][2][4]

## (a) 관계 유형과 분모

[관행·제안] 가정은 각 질의 q가 버전이 고정된 승인 요구 한 건이라는 것이다. C(q,t)는 시점상 유효하고 목표 유형 t에 맞는 **전체** 대상 집합, G(q,t)⊆C는 독립 판정으로 관련성이 확인된 정답, A⊆C는 시스템이 반환한 중복 없는 대상 집합이다. ‘설계가 요구를 구체화’, ‘코드가 의무를 구현’, ‘시험이 수용 조건을 검증’을 각각 독립된 t로 측정한다. 문장·파일·함수의 비교 단위도 고정한다.[1][2][3]

| 지표 | 정의와 해석 |
|---|---|
| [확립] 정밀도(precision), 재현율(recall) | P=TP/(TP+FP), R=TP/(TP+FN). TP=｜A∩G｜, FP=｜A∖G｜, FN=｜G∖A｜. G에 등재되지 않은 쌍을 모두 음성으로 보는 수치는 ‘기존 정답 기준’이라고 적는다.[1][2] |
| [확립] 조화평균(F1) | F1=2TP/(2TP+FP+FN). 유형별로 합산한 TP·FP·FN에서 구하는 미시 평균과, 질의별 값을 평균하는 거시 평균을 구분한다.[1][2] |
| [관행·평가 정의] 상위 k개 재현율(recall@k) | Tₖ는 C 전체에서 검색한 순위 상위 min(k,｜C｜)개다. R@k=｜Tₖ∩G｜/｜G｜. 되살릴 정답이 있는 질의에서 계산한다. 1단계 후보에 들지 않은 정답도 분모에 둔다.[1][2] |
| [관행·평가 정의] 평균 역순위(mean reciprocal rank, MRR) | 평가 질의 집합 Q에서 MRR=Σ(q∈Q) RR(q)/｜Q｜. RR은 첫 정답의 1기반 순위 r에 대해 1/r, 검색 한도에서 정답이 없으면 0이다. 여러 정답 중 첫 번째만 평가하므로 R@k와 함께 본다.[8] |

[관행·제안] 분모가 0인 지표는 미정으로 표시하고 제외 건수를 기록한다. 정답 없는 질의에는 거짓 후보 제시율을 별도 집계한다. 미판정 후보는 심사 대기에 두고, 새 정답을 추가할 때 비교하는 모든 방법을 같은 판본으로 재채점한다.[1][2][4]

## (b) 실험 결과의 적용 범위

| 1차 연구 | 관측값 및 조건 | 해석 |
|---|---|---|
| [확립·연구 내] LiSSA, ICSE 2025 표 I | 출발 산출물/코드 산출물/정답 링크 수는 SMOS 67/100/1,044, eTour 58/116/308, iTrust 131/226/286, Dronology RE 99/423/602, DD 211/423/740이었다. | DD는 설계 정의→코드다. 상위 요구→설계 정의 복원과 방향이 다르다. 프로젝트별 링크 밀도와 언어 차이를 보존해야 한다.[1] |
| [확립·연구 내] LiSSA, 검색 증강 생성(retrieval-augmented generation) | 벡터 공간 모델(VSM), 잠재 의미 색인(LSI), FTLR, COMET 등을 비교했다. 요구→코드 과제 실험의 GPT-4o 호출은 약 850미국달러, mini는 약 30미국달러였다(2025년 논문, 유의성 반복 제외). | 전체 실험 비용이다. 현행 가격, 링크당 비용, 사람의 확인 비용으로 환산할 근거는 없다.[1] |
| [확립·연구 내] Zhao·Xu, 2026 표 4 | 프로젝트별 정답으로 학습하지 않은 DSDR의 상위 20개 R은 SMOS/eTour/iTrust/Dronology RE/DD에서 0.497/0.870/0.776/0.446/0.505. eTour에서는 의미 기반 이웃 선택을 제거하면 0.396이었다. | 동일한 다섯 과제에서 검색 단계는 LiSSA 검색보다 재현율이 높았다. 후단 GPT-4o 검증의 정밀도 이득과 재현율 변화는 별도로 보고됐다.[2] |
| [확립·연구 내] Vogelsang 등, 2025 | 두 모델에서 요구 표현 결함은 요구의 코드 구현 여부 판정에 작지만 유의한 영향을 보였고, 구현 줄을 찾는 과제에서는 유의한 효과를 관측하지 못했다. | 파일 단위 성공에서 정확한 코드 줄까지 추론하면 안 된다.[3] |
| [확립·연구 내] Dąbrowski 등, 2026 사전 공개본 | 목표→Zulip 대화에서 두 모델 평균 상위 5개 정밀도는 예시 없는 질의 0.59, 단계별 추론 지시 0.73. 이슈→대화에서는 모델별 효과 방향도 달랐다. | 관련 대화 검색의 수치다. 코드 이행·시험 검증 관계의 정답률로 옮길 수 없다.[4] |
| [확립·연구 내] 요구→코드 재현 실험, 2024 | 13개 데이터셋, 6개 방법 비교에서 COEST 계열과 대형 데이터셋의 유리한 방법이 달랐다. | 여러 프로젝트에서 평가한 결과와 한 프로젝트에서 조정한 설정을 미지 프로젝트에서 검증한 결과를 구별한다.[5] |
| [확립·연구 내] Hey 등, 2025, 요구 계층 간 복원 | Dronology 상위 요구 99개·하위 항목 211개·기준 링크 220개. 이 자료에서 GPT-4o와 단계별 추론 조합은 F1=0.575, 재현율에 더 큰 비중을 둔 F2=0.620이었다(저자 본문의 프로젝트별 비교표). | 이 실험은 하위 항목을 저수준 요구로 분류한다. LiSSA의 설계 정의→코드와 함께 읽되 저수준 요구를 일반 아키텍처 결정과 동일시하지 않는다.[1][6] |
| [확립·연구 내] Leon-Quinstedt 등, REST-at, 2026 | 요구→시스템 시험을 직접 비교했다. BTHS는 요구 8개·시험 16개, GBGE는 40개·41개다. 표 4에서 BTHS의 Llama 3는 평균 P/R/F1=73.9%/85.0%/79.1%, GPT-4는 85.6%/60.0%/70.4%였다. | 같은 자료에서 검토 후보를 덜 놓치는 모델과 불필요한 후보를 덜 내는 모델이 달랐다. 시험 설명 간 대응을 평가한 결과이며 시험이 실제로 통과한 증거는 별도로 필요하다.[7] |

[논쟁·근거 한계] 확인한 연구에서 **동일 조건의 요구→설계·코드·시험** 모두에 대해 프로젝트 홀드아웃 성능, 확정 정답 수, 검토 인건비까지 갖춘 비교는 찾지 못함. 설계·시험 유형의 배포 임계값은 별도로 교정해야 한다.[1–5]

## (c) 후보에서 심사 자료까지

1. [관행·제안] 스냅샷에서 ID·유형·개정·언어·허용 관계를 고정한다. 어휘 검색과 임베딩(embedding, 의미 벡터) 검색 결과를 합치고, 이미 확정된 관련 설계의 이웃도 추가한다. 후보가 만들어진 경로를 남긴다.[1][2]
2. [관행·제안] 그래프 이웃은 방향·버전·관계 유형이 맞을 때 가점으로 쓴다. 이웃이 없는 신규 산출물도 텍스트 경로로 검색한다. 역방향 확인에서 원 요구와 관련된 근거를 되찾을 수 있는지도 본다.[2]
3. [관행·제안] 재순위화(reranking)는 후보마다 원 요구의 조건·행위·관찰 결과와 대응하는 설계 절, 코드 분기 또는 시험 단언을 반환한다. 자료에 없는 내용은 ‘근거 없음’으로 두고 제안과 기각 이유도 보관한다.[1–4]

## (d) 그럴듯한 오답과 평가 누수

[관행·제안] ‘요구→설계→공용 로거’ 경로는 탐색 단서다. 로거가 요구를 구현한다고 확정하려면 해당 조건에서 필요한 동작을 일으키는 코드 근거가 필요하다. 테스트명에 같은 단어가 있어도 실패 조건에서 무엇을 단언하는지 확인한다.[1][2][3]

[관행·제안] 골드 링크를 숨기면서 그 링크로 만든 역방향 간선·경로 특징·색인 텍스트를 남기면 정답 누수(data leakage)가 생긴다. 그래프 구성 전 프로젝트와 시점을 나누고 동일 산출물 개정과 복제본을 같은 분할에 둔다. 골드 밖 상위 후보와 낮은 점수 후보를 층화 표본으로 이중 판정해 미등재 양성을 찾는다.[1][2][4]

## (e) 확정 권한과 운영 지표

[관행·제안] 제안 레코드에는 (요구 개정, 대상 개정, 관계 유형, 검색기·모델 버전, 순위, 인용 위치, 근거 경로, 상태)를 넣는다. 검색 서비스는 제안 그래프에만 쓸 수 있다. 독립 검토자가 출처 위치와 이행 조건을 확인한 결정 ID를 제출해야 발행기가 승인 그래프에 간선을 쓴다. 낮은 근거, 동률, 불일치는 대기 또는 기각하고 개정 충돌 시 다시 심사한다.[1][2][4]

[관행·제안] 도입 시험에서는 동일 후보 예산에서 어휘만, 벡터만, 그래프 결합, 후단 모델 포함을 비교한다. 유형별 P/R/F1/MRR/R@k 외에 호출 비용, 검토 시간, 새로 확인한 링크 수와 기각률을 남긴다. 승인 간선을 소비하는 하위 시스템은 후보 그래프를 질의 대상에서 제외한다.[1][2][5]

## 출처

[1] Fuchß 등 · LiSSA: Toward Generic Traceability Link Recovery through Retrieval-Augmented Generation · ICSE 2025, 저자 공개본 · <https://publikationen.bibliothek.kit.edu/1000179816/157462526>

[2] Zhao·Xu · A GraphRAG-Based Dual-Path Structural Diffusion Retrieval Framework for Requirement-Code Traceability Link Recovery · 2026 · <https://www.mdpi.com/2078-2489/17/6/541>

[3] Vogelsang 등 · On the Impact of Requirements Smells in Prompts: The Case of Automated Traceability · 2025 · <https://arxiv.org/abs/2501.04810>

[4] Dąbrowski 등 · Large Language Models for Requirements Engineering: A Cross-Task Empirical Evaluation · 2026 · <https://arxiv.org/html/2608.21531v1>

[5] Wang 등 · An empirical study on the state-of-the-art methods for requirement-to-code traceability link recovery · 2024 · <https://link.springer.com/article/10.1016/j.jksuci.2024.102118>

[6] Hey·Fuchß·Keim·Koziolek · Requirements Traceability Link Recovery via Retrieval-Augmented Generation · 2025 · <https://publikationen.bibliothek.kit.edu/1000178589/156854596>

[7] Leon-Quinstedt 등 · REST-at: An LLM-Based Tool for Automating Traceability between Requirements and Test Cases · 2026 · <https://research.chalmers.se/publication/554150/file/554150_Fulltext.pdf>

[8] ranx 프로젝트 · Metrics, (Mean) Reciprocal Rank · 문서 발행 연도 확인 못 함 · <https://amenra.github.io/ranx/metrics/>

## 우리 경우의 권고

| 권고 | 근거 |
|---|---|
| 관계 방향·단위·전체 후보 분모를 평가 전에 고정한다. | [1](https://publikationen.bibliothek.kit.edu/1000179816/157462526) · [2](https://www.mdpi.com/2078-2489/17/6/541) · [3](https://arxiv.org/abs/2501.04810) |
| 어휘·벡터·그래프 결합을 같은 검토 예산에서 비교한다. | [1](https://publikationen.bibliothek.kit.edu/1000179816/157462526) · [2](https://www.mdpi.com/2078-2489/17/6/541) · [5](https://link.springer.com/article/10.1016/j.jksuci.2024.102118) |
| 후보의 원문 근거와 독립 판정을 승인 간선의 발행 조건으로 둔다. | [2](https://www.mdpi.com/2078-2489/17/6/541) · [4](https://arxiv.org/html/2608.21531v1) |
| 설계 구체화와 시스템 시험은 각각의 자료에서 교정하고, 요구→코드 임계값을 전용하지 않는다. | [6](https://publikationen.bibliothek.kit.edu/1000178589/156854596) · [7](https://research.chalmers.se/publication/554150/file/554150_Fulltext.pdf) |
