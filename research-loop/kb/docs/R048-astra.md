---
id: R048-astra
question_id: R048
domain: requirements-engineering
source: astra
title: 역량 질문으로 요구사항 범위 정의
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-agents.json #18 — 온톨로지가 표현해야 할 요구사항의 범위와 질의를 설계 전에 명시적으로 정의한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R048 · 역량 질문으로 요구사항 범위 정의

- 조사: gpt-6.2-astra(high) · 2026-11-29 15:10:10 KST
- 질문 문서: queue/R048-scout-requirements-agents-18.md

## 요약

[관행] 역량 질문(competency question, CQ)은 온톨로지를 사용하는 사람이 어떤 답을 얻어 어떤 결정을 내릴지 자연어로 명시한다. 구현 전에 질문·허용 근거·예상 답을 정하면 새 모듈의 범위를 검수할 수 있다. [1][2][3]
[확립·사례] 21개 질문을 사용한 질의 번역 연구에서는 실행 성공률이 95%를 넘었어도 정답 결과와 일치한 비율은 약 5분의 1이었다. [4]
[관행·제안] 요구 판본이 다른 경우, 같은 사람이 두 역할을 맡은 경우, 성공 기록이 없는 경우를 음성 자료에 넣어 빈 결과가 갖는 뜻을 검증한다. [3][4][5][6]

## (a) 질문의 범위와 성공 정의

| 항목 | 우리 모듈의 정의 |
|---|---|
| 역량 질문 | [관행] “이 판본을 검증한 성공 실행은 무엇인가?”처럼 역할·정보 요구·출력 대상을 담는다. 질문은 함수명이나 현재 화면의 이름에 종속시키지 않는다. [1][2][3] |
| 답변 가능성(answerability) | [관행·제안] 지정한 어휘와 추론 체계로 질문을 표현하고, 주어진 데이터 범위에서 기대 답을 계산할 수 있는가를 본다. 개념을 표현할 수 있는지와 실제 개체가 적재되어 있는지를 따로 판정한다. [3][5] |
| 범위(scope) | [관행·제안] 업무 역할, 요구·코드 판본, 기준시점, 참조할 이름 있는 그래프, 조회할 수 있는 근거, 금지된 추론을 고정한다. 답 형태는 참·거짓, 행 집합, 수량 중 하나를 지정한다. [3][5] |
| 역량 포괄률(competency coverage) | [관행·제안] U를 승인된 범위 내 정보 요구의 집합으로 하고, 각 u에 독립 검토된 질의와 양·음성 픽스처가 있으면 covered(u)=1로 둔다. 포괄률=Σcovered(u)/|U|. 질문 문구의 바꿔쓰기 여러 개도 같은 u는 한 번 센다. [1][2][3] |
| 역량 시험 성공률(competency-test success) | [관행·제안] P는 모든 의무 픽스처에서 답 형태와 내용이 일치한 CQ 수, N은 해당 판본에 계획한 필수 CQ 수다. 성공률=P/N이며 미실행·오류·미결은 P에서 제외하고 사유를 표시한다. 두 지표 모두 분모 0은 미측정이다. [3][4][5] |

## (b) 생성·평가·번역의 실측 근거

| 연구 | 무엇을 측정했는가 |
|---|---|
| RevOnt, 2024 | [확립·사례] Wikidata의 20개 영역에서 트리플을 추상화·문장화해 질문 후보를 생성했다. 사람 기준 질문과 생성 질문은 BLEU로 비교했고, 필터링 단계의 분류 정확도는 86% 초과였다. 이는 업무 질문에 대한 질의 정답률과 평가 대상이 다르다. [1] |
| Alharbi 등, 2024 | [확립·사례] 기존 온톨로지에서 질문을 역생성했다. Video Game 사례에서 온도 0일 때 프롬프트 간 후보 중첩률은 Llama-2-70b 64%, Flan-T5-xl 63.69%, Mistral 7B 81.24%였다. 반복되는 후보가 사용자의 범위를 빠짐없이 포괄하는지는 별도 평가 대상이다. [2] |
| Potoniec 등, 2020 | [확립·데이터] 234개 CQ와 131개 SPARQL-OWL 질의를 연결한 수작업 기준 자료는 온톨로지의 개념 층(TBox)에 초점을 둔다. 두 개수의 비를 자동 번역 성공률로 환산할 수 없다. [3] |
| Birgersson·Andarzig, 2025 석사 연구 | [확립·제한 표본] Onto-DESIDE에서 도출한 21개 CQ를 설정별 3회 평가했다. 예시 없는 프롬프트와 예시 1개 모두 실행 성공률이 95%를 넘었으나, 결과가 기준과 동일한 질의는 약 5분의 1이었다. 나머지에는 과다·과소 조회가 있었다. [4] |

[논쟁·한계] 위 연구는 질문 필터, 모델 출력 안정성, 개념 질의 정답집, 사례 데이터에 대한 답 일치도를 각각 평가한다. 이 결과로 우리 요구 추적 그래프에서 필요한 합격률 또는 자동 번역 기대 정확도를 산출한 근거는 찾지 못함. [1][2][3][4]

## (c) 이해관계자의 질문을 실행 픽스처로 바꾸기

[관행·제안] 검토자의 필요를 “판본 R2의 시험을 통과한 변경만 보고 싶다”로 가정한다. CQ-TEST-01/v1의 답은 ‘지정 그래프에서 R2를 검증하는 시험·대상 변경을 함께 사용해 성공 결과를 낸 실행의 IRI 집합’이다. 다른 버전의 성공과 이 버전의 실패가 섞여 있어도 정답은 같아야 한다. [3][4][5]

[관행·제안] 아래 고정 자료 `fx1`은 명시 트리플만 사용한다. 기대 답은 가상 승인 기록을 읽은 검토자가 먼저 정한 `{d:runOK}`이다. `runOld`와 `runFail`은 독립적인 제외 근거를 가진다. [3][5]

~~~trig
@prefix d: <https://example.org/id/> .
@prefix s: <https://example.org/schema/> .
@prefix prov: <http://www.w3.org/ns/prov#> .

d:fx1 {
  d:testOld s:verifies d:req17v1 .
  d:testNew s:verifies d:req17v2 .
  d:runOld a s:TestRun ; prov:used d:testOld, d:change52 .
  d:runFail a s:TestRun ; prov:used d:testNew, d:change52 .
  d:runOK a s:TestRun ; prov:used d:testNew, d:change52 .
  d:r1 prov:wasGeneratedBy d:runOld ; s:outcome d:pass .
  d:r2 prov:wasGeneratedBy d:runFail ; s:outcome d:fail .
  d:r3 prov:wasGeneratedBy d:runOK ; s:outcome d:pass .
}
~~~

~~~sparql
PREFIX d: <https://example.org/id/>
PREFIX s: <https://example.org/schema/>
PREFIX prov: <http://www.w3.org/ns/prov#>
SELECT DISTINCT ?run WHERE {
  GRAPH d:fx1 {
    ?test s:verifies d:req17v2 .
    ?run a s:TestRun ; prov:used ?test, d:change52 .
    ?result prov:wasGeneratedBy ?run ; s:outcome d:pass .
  }
}
~~~

[관행·제안] 음성 시험은 위 질의와 같은 입력에서 성공 r3의 결과만 fail로 바꾼 독립 사본을 사용한다. 기대 집합은 ∅이며, runOK의 대상 변경만 다른 판본으로 바꾼 사본도 ∅다. 양성에서 runOK 누락은 과소 조회, runOld 또는 runFail 혼입은 과다 조회로 기록한다. 픽스처와 기준 답의 판본을 묶고 엔진·추론 방식도 고정한다. [3][4][5]

## (d) 시험이 스스로 정답이 되는 일을 피하기

[관행·제안] “등록된 요구는 등록되어 있는가?” 같은 동어반복을 “이 승인 절을 구현한 변경이 실제 사용된 마지막 성공 실행은 무엇인가?”로 바꾸면, 설계·시험·실행 중 끊긴 간선이 결과를 바꾼다. ‘마지막’에 동률이 있으면 시각·정렬·동률 처리까지 계약에 넣는다. [3][5]

[관행·제안] 생성 질의 출력으로 정답을 저장하면 오류가 그대로 기준이 된다. 독립된 업무 기록으로 기대 IRI를 수기로 정하고, 질의에서 판본 조인이나 성공 조건을 제거한 경우 음성 데이터가 실제로 오답을 드러내는지 확인한다. [3][4][5]

[확립·표준] SPARQL의 ASK는 지정 패턴의 해 존재를, FILTER NOT EXISTS는 현재 바인딩과 데이터세트에서 해당 패턴의 부재를 검사한다. 반환값 false나 빈 집합은 외부 세계에서도 사실이 거짓이라는 결론까지 함의하지 않는다. SHACL의 conforms는 대상 데이터 그래프가 실행한 형상 제약을 만족했는지 보고한다. [5][6]

[관행·제안] “검토 기록이 없음”, “검토자가 거부함”, “적재 상태 미상”을 서로 다른 답으로 정의한다. 아직 기록되지 않은 사용자 의도나 출처를 재구성할 수 없으면 범위 밖 또는 근거 부족으로 표시하고 생성 모델이 이유를 보충하지 않도록 한다. [1][3][5][6]

## (e) 요구사항 모듈의 최소 카탈로그

| CQ와 담당 결정 | 양성 기준 | 혼동시키기 위한 음성 예 |
|---|---|---|
| SRC-01 승인 절의 출처는 어느 발화인가? | 출처 발화와 승인 결정의 IRI 쌍 | 같은 문구를 다른 사람이 남긴 미승인 발화 제외. [3][5] |
| DESIGN-01 해당 판본을 상세화한 설계와 체크 항목은? | 명시 상세화·체크 경로의 쌍 | 같은 제목인 이전 판본의 조각 제외. [3][5] |
| TEST-01 특정 요구·변경을 함께 검증한 성공 실행은? | 위 고정 자료의 runOK | 타 판본, 실패, 타 코드 판본 제외. [3][4][5] |
| GOV-01 누가 제작자와 독립적으로 판정했는가? | 근거 실행에 연결된 검토 기록·검토자 | 동일 주체의 별칭, 작성자 자신의 판정 제외. [3][5][6] |
| GAP-01 필수 체크 중 증거가 아직 없는 것은? | 적재 완료한 스냅샷 내에서만 미연결 체크 IRI 반환 | 미적재 그래프는 답변 보류, 명시 거부는 별도 결과. [3][5][6] |

[관행·제안] 모듈 등록 단위는 `CQ 판본, 이해관계자 역할, 지원할 결정, 범위·추론 모드, 질의 판본, 양성 자료, 음성 자료, 기준 답, 검토자`다. 스키마 변경 때 필수 CQ 전체와 다른 모듈에서 이 모듈을 거쳐 가는 회귀 질의를 함께 실행한다. 형상 위반, 실행 오류, 정답 불일치, 범위 결정 대기를 각각 세고 승인 절의 필수 질문 중 하나라도 미결이면 보류한다. [3][4][5][6]

## 출처

[1] F. Ciroku 외 · RevOnt: Reverse Engineering of Competency Questions from Knowledge Graphs via Language Models · 2024, 저자 공개본 · <https://www.albertmeronyo.org/wp-content/uploads/2024/05/RevOnt_Revisions__Jongmo_-3.pdf>

[2] R. Alharbi 외 · Investigating Open Source LLMs to Retrofit Competency Questions in Ontology Engineering · AAAI Fall Symposium, 2024 · <https://livrepository.liverpool.ac.uk/3184941/1/AAAI_Fall_Symposium_2024-3.pdf>

[3] J. Potoniec 외 · Dataset of ontology competency questions to SPARQL-OWL queries translations · 2020 · <https://pubs.cs.uct.ac.za/id/eprint/1394/>

[4] E. Birgersson·K. Andarzig · Enabling Natural Language Interaction With Decentralized Data Sources Using Large Language Models · Linköping University, 2025 · <https://liu.diva-portal.org/smash/get/diva2%3A2015002/FULLTEXT01.pdf>

[5] W3C · SPARQL 1.1 Query Language · 2013 · <https://www.w3.org/TR/sparql11-query/>

[6] W3C · Shapes Constraint Language (SHACL) · 2017 · <https://www.w3.org/TR/shacl/>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 인수할 정보 요구를 먼저 합의하고 생성 CQ는 보완 후보로 검토한다. | [1](https://www.albertmeronyo.org/wp-content/uploads/2024/05/RevOnt_Revisions__Jongmo_-3.pdf), [2](https://livrepository.liverpool.ac.uk/3184941/1/AAAI_Fall_Symposium_2024-3.pdf), [3](https://pubs.cs.uct.ac.za/id/eprint/1394/) |
| 질의와 독립적으로 기준 답을 정하고 양·음성 자료에서 집합을 비교한다. | [3](https://pubs.cs.uct.ac.za/id/eprint/1394/), [4](https://liu.diva-portal.org/smash/get/diva2%3A2015002/FULLTEXT01.pdf), [5](https://www.w3.org/TR/sparql11-query/) |
| 형상 적합, 답변 가능, 정답 일치를 각각 판정한다. | [3](https://pubs.cs.uct.ac.za/id/eprint/1394/), [4](https://liu.diva-portal.org/smash/get/diva2%3A2015002/FULLTEXT01.pdf), [5](https://www.w3.org/TR/sparql11-query/), [6](https://www.w3.org/TR/shacl/) |
