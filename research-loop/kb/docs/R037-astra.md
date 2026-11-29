---
id: R037-astra
question_id: R037
domain: requirements-engineering
source: astra
title: 모호성과 요구사항 악취 검출
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-agents.json #7 — 용어 자체의 오해와 실제로 설계 선택이 갈리는 모호성을 구분해 수정 대상으로 표시한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R037 · 모호성과 요구사항 악취 검출

- 조사: gpt-6.2-astra(high) · 2026-11-29 14:45:52 KST
- 질문 문서: queue/R037-scout-requirements-agents-07.md

## 요약

[확립·평가 범위 내] 금융 요구사항에서는 용어집과 구문 규칙을 결합한 도구가 악취를 정밀도·재현율 각각 89%로 검출했다. 우주망원경 요구사항에서는 문맥을 제공한 대규모 언어 모델(large language model, LLM)이 오경보를 줄였지만 놓친 결함까지 줄이지는 못했다.[1][2]
[관행·권고] 경보에는 원문의 문제 구간과 서로 다른 인수시험 결과를 만드는 해석을 붙인다. 승인된 정의로 해석이 하나로 좁혀지면 그 정의를 남기고 경보를 닫는다.[1][2]

## (a) 무엇을 검출하는가

[확립] 요구사항 악취(requirements smell)는 결함 가능성을 나타내는 표지다. 문장에 표지가 있어도 실제 독자가 같은 의미로 해석할 수 있다.[3] 아래 예시는 이 차이를 검사하기 위한 설계 예다.[1][2][3]

| 범주 | 판별 기준과 예시 | 적절한 검출 범위 |
|---|---|---|
| 어휘 모호성(lexical ambiguity) | 한 단어에 여러 뜻이 있다. ‘셀’이 생산 단위인지 표의 칸인지 묻는다. | 사전 규칙은 후보를 빠짐없이 열거하기 좋다. 적용 설비와 용어집 버전으로 후보를 줄인다.[2][4] |
| 구문 모호성(syntactic ambiguity) | 수식어·접속사의 결합 위치에 따라 뜻이 갈린다. ‘정지한 장비와 차량’에서 정지가 차량에도 걸리는지 검사한다. | 구문 분석으로 두 구조를 제시하고, 활성 차량을 넣은 시험의 기대 결과를 비교한다.[1][2] |
| 지시 모호성(referential ambiguity) | ‘그 장치’처럼 표현이 가리키는 대상이 여러 개다. | 대명사의 선행 대상이 여럿인지를 탐지한 독립 연구에서는 최고 방식인 지도학습의 평균 P≈0.60, R=1.00이었다. 선행사를 고르는 별도 과제는 SpanBERT의 평균 성공률이 약 98%였다. 두 과제의 분모가 다르다.[5] |
| 화용 모호성(pragmatic ambiguity) | 단어와 문법은 명확해도 운전 상황·관측자·관행에 따라 시험 결과가 달라진다. | ‘복구 후 재개’에서 재개 권한자가 결정됐는지 연결 결정을 조회한다. 문장 단독 검사에는 그 결정이 보이지 않는다.[2] |

[확립] 같은 평가 단위에서 참 경보 TP, 오경보 FP, 놓친 결함 FN이라 두면 정밀도(precision) P=TP/(TP+FP), 재현율(recall) R=TP/(TP+FN), F1=2PR/(P+R)이다. 문장별 결함 유무와 경보 구간별 적중은 분모가 다르다. 분모가 0이면 우리 집계에서는 미정으로 둔다.[2][3]

## (b) 얼마나 맞았나

| 연구·평가 단위 | 관찰값과 유효 범위 |
|---|---|
| [확립] Femmer 등, 2016년 공개본 | 산업 세 곳과 대학 한 곳의 사례에서 Smella 평균 P=0.59, R=0.82로 악취별 편차가 컸다. 오경보 표본의 평가자 간 Cohen κ는 첫 표본 0.53, 논의 후 다른 표본에서 0.72였다. κ는 우연에 의한 일치를 보정한다.[3] |
| [확립] Veizaga 등, 2024 | 금융 13개 프로젝트의 요구사항 2,725건을 포함한 사례연구다. Paska의 검출 P/R=0.89/0.89, Rimay 문형 추천 P/R=0.96/0.94였다. 추천 적중의 단위는 고쳐 쓸 문형이다.[1] |
| [확립] Poulsen 등, 2026 | JWST의 채택 문장 246개를 정상으로 간주하고 변형 246개를 합쳤다. Llama 3.3 70B의 문맥 전→후 P=0.57→0.75, R=0.61→0.59, F1=0.59→0.66, 정상 문장 경보 107→62건이었다. 유형별 F1은 구문 0.56→0.64, 화용 0.58→0.72였다. 이 전체 표본의 독립 인간 평가자 κ는 찾지 못함.[2] |
| [확립] Zakeri-Nasrabadi·Parsa, 2024 | 산업·학술 프로젝트 6개의 약 1,000개 요구사항에서 임베딩으로 확장한 사전을 사용했다. Smella 대비 악취 검출 평균 P 차이 +0.03, R 차이 +0.33이었다. 985건의 시험 가능성 점수에 대한 평균절대오차 0.12는 별도 예측 과제의 값이다.[4] |

[확립·표 4] 같은 JWST 실험에서 문맥 제공 전→후의 (정밀도, 재현율)은 어휘 (0.53, 0.83)→(0.68, 0.67), 구문 (0.60, 0.52)→(0.79, 0.53), 의미 (0.61, 0.55)→(0.75, 0.54), 화용 (0.52, 0.64)→(0.77, 0.67)이었다. 의미 유형의 결과를 지시 대상 검출 성적으로 대신 쓰지 않는다.[2][5]

[논쟁] 서로 다른 산업·언어·레이블을 쓴 연구 사이의 성적 차이로 모델 순위를 정할 수 없다. 특히 [2]의 정상 레이블은 수용된 문장이라는 가정이며, 변형은 모델이 만들었다. 사람이 실제로 다르게 구현한 자연 발생 결함에서 같은 효과가 나는지는 별도 문제다.[1][2][3]

## (c) 용어집·문맥·수정 후보

[관행·설계안] 요구사항 버전에서 용어 ID, 승인된 별칭, 인터페이스·역할·단위, 근거 결정으로 이어지는 경로만 우선 조회한다. 검출기는 원문 구간, 적용 규칙, 두 해석, 각 해석을 구별하는 입력, 참조한 정의의 ID·버전을 반환한다. [1]은 용어집 검색·구문 분석·수정 문형을, [2]는 프로젝트 문맥 블록을 검증했다. 그래프 경로 조회는 이 팀의 구현 제안이다.[1][2]

[관행·예시] ‘정상 상태가 되면 그 장치를 재시작한다’에서 후보 장치 둘이 서로 다른 설비 ID라면 질문은 ‘재시작 대상은 어느 설비인가?’이다. 수정 후보에는 승인된 ID를 넣을 자리만 남긴다. 팀 사전에 정상 상태의 정의가 있어도 대상 장치의 지시 문제는 별개다.[1][2]

## (d) 실패와 반례

[관행] 산업 용어의 일부에 금칙어가 포함되면 일치 구간과 정의가 같은 대상을 가리키는지 확인한다. 반대로 악취 단어가 없어도 두 운영 모드에서 같은 문장이 상반된 조치를 뜻하면 양성 사례로 보존한다.[1][2][4]
[논쟁] 우회 표현이나 의도적으로 매끄럽게 쓴 모호한 문장을 대상으로 한 공격적 바꿔쓰기의 검출률은 위 실험에서 찾지 못함. 시험 세트에는 동의어 치환, 부정·예외 위치 변경, 정상 전문 용어와 결함 예문을 쌍으로 넣는다.[1][2][3]
[관행] 수정 전후 행위자·의무 강도·단위·조건을 비교한다. ‘신속히’를 근거 없는 초 단위 상한으로 바꾸는 제안은 새 결정으로 보낸다. 문형을 정확히 추천해도 그 수치를 승인할 근거는 생기지 않는다.[1][2]

## (e) 그래프 린터와 명확화 절차

| 심각도(팀 설계안) | 발생 조건 | 조치 및 닫는 근거 |
|---|---|---|
| 안내 | 표면 일치가 있으나 승인 용어 하나로 해석된다. | 근거 정의를 달고 표시한다. 해당 정의가 바뀌면 다시 검사한다.[1][2] |
| 검토 | 복수 해석이 남지만 현재의 인수 예시로 결과 차이를 재현하기 어렵다. | 후보 의미·검색 범위·부족한 문맥을 기록하고 검토 대기열로 보낸다.[2][3] |
| 결정 필요 | 같은 입력에서 해석별 합격·불합격 또는 행위자가 달라진다. | 원문을 보존하고 판별 질문 하나를 만든다. 독립 결정자의 답과 시험 예시가 연결되면 새 버전을 검사한다.[1][2] |

[관행·평가안] 경보를 낸 문장과 내지 않은 문장을 모두 독립 표집해 사람이 구간·해석·운영상 차이를 표시한다. 같은 표본에서 규칙 단독, 문맥 모델 단독, 결합 검사를 비교하며 유형별 P/R, 검토량, 미탐을 함께 보고한다. 경보 표본만 검토하면 재현율의 FN을 셀 수 없다.[2][3]

## 출처

[1] Á. Veizaga, S. Y. Shin, L. Briand · Automated Smell Detection and Recommendation in Natural Language Requirements · 2024, FSE 저자 발표 · <https://2024.esec-fse.org/details/fse-2024-journal-first/5/Automated-Smell-Detection-and-Recommendation-in-Natural-Language-Requirements>

[2] V. V. Poulsen 등 · Context-aware large language models for ambiguity detection in requirements · 2026 · <https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S2732527X26106075>

[3] H. Femmer 등 · Rapid quality assurance with Requirements Smells · 2016 공개본 · <https://arxiv.org/abs/1611.08847>

[4] M. Zakeri-Nasrabadi, S. Parsa · Natural Language Requirements Testability Measurement Based on Requirement Smells · 2024 · <https://arxiv.org/abs/2403.17479>

[5] S. Ezzini 등 · Automated Handling of Anaphoric Ambiguity in Requirements: A Multi-solution Study · 2022 · <https://conf.researchr.org/details/icse-2022/icse-2022-papers/120/Automated-Handling-of-Anaphoric-Ambiguity-in-Requirements-A-Multi-solution-Study>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 용어집 규칙과 문맥 모델의 경보를 같은 요구사항 버전에서 비교한다. | [[1]](https://2024.esec-fse.org/details/fse-2024-journal-first/5/Automated-Smell-Detection-and-Recommendation-in-Natural-Language-Requirements) · [[2]](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S2732527X26106075) · [[4]](https://arxiv.org/abs/2403.17479) |
| 해석이 실제 시험을 바꾸는 경보부터 독립 검토한다. | [[2]](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S2732527X26106075) · [[3]](https://arxiv.org/abs/1611.08847) |
| 수정 후보와 최종 채택 문장을 별도 버전으로 보관한다. | [[1]](https://2024.esec-fse.org/details/fse-2024-journal-first/5/Automated-Smell-Detection-and-Recommendation-in-Natural-Language-Requirements) · [[2]](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S2732527X26106075) |
