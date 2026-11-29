---
id: R047-astra
question_id: R047
domain: requirements-engineering
source: astra
title: 요구사항 온톨로지와 추적 관계 설계
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-agents.json #17 — 문자열 일치 대신 의미가 정의된 관계와 안정적인 식별자로 요구사항의 경로를 표현한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R047 · 요구사항 온톨로지와 추적 관계 설계

- 조사: gpt-6.2-astra(high) · 2026-11-29 15:08:28 KST
- 질문 문서: queue/R047-scout-requirements-agents-17.md

## 요약

[관행·제안] 요구사항의 지속 식별자와 개별 판본을 분리하고 설계·구현·시험·판정은 모두 정확한 판본을 가리키게 한다. [1][2][3]
[확립·표준] OSLC RM은 상세화·구현·충족·검증 관련 관계를, PROV-O는 산출물·활동·책임 주체와 파생 관계를 제공한다. 같은 그래프에 쓰되 각 관계의 방향과 의미를 보존한다. [1][2]
[관행·제안] 후보 연결의 탐색, 시험이 실행된 증거, 독립 검토자가 내린 채택 결정을 분리해 질의할 수 있게 한다. [1][2][4][7]

## (a) 최소 개념과 간선 방향

[확립] 자원 기술 프레임워크(Resource Description Framework, RDF)에서 사실은 주어·술어·목적어 트리플이다. 국제화 자원 식별자(IRI)는 이름을 제공하며, RDF 데이터세트는 기본 그래프와 이름 있는 그래프(named graph)로 구성된다. 그래프 이름에 ‘승인’이 들어간 것만으로 개별 주장의 증명이나 발행 권한이 생기지는 않는다. [2][3]

| 의미 | 우리 프로필의 주어 → 술어 → 목적어 |
|---|---|
| 요구 신원·판본 | [관행·제안] 판본 → `prov:specializationOf` → 지속 요구. 개정판 → `prov:wasRevisionOf` → 바로 전 판본. 신원은 공통 측면을 표현하며 실행은 판본을 참조한다. [2][3] |
| 이해관계자 출처 | [확립·프로필] 발화 기록(Entity) → `prov:wasAttributedTo` → 발화자(Agent). 요구 판본 → `prov:wasDerivedFrom` → 그 내용을 반영한 발화 기록. 단순 열람은 활동(Activity) → `prov:used` → 자료로 따로 남긴다. [2] |
| 정제(refinement)·할당(allocation) | [관행·제안] 상세 설계 → `rm:elaborates` → 요구 판본. 증명된 논리적 정제가 필요하면 별도 의무로 둔다. 요구 판본 → 지역 어휘 `ex:allocatedTo` → 책임 컴포넌트. OSLC의 분해는 상위 요구와 구성 부분을 잇는 별도 관계다. [1] |
| 구현·충족(satisfaction) | [확립·프로필] 요구 판본 → `rm:implementedBy` → 구현 산출물. 하위 요구 또는 적합한 산출물 → `rm:satisfies` → 상위 요구. ‘구현했다’에서 ‘충족했다’ 간선을 자동 생성하지 않는다. [1][2] |
| 검증(verification)과 산출 경위(provenance) | [관행·제안] 시험 정의 → 지역 어휘 `ex:verifies` → 요구 판본. OSLC의 `rm:validatedBy`는 요구에서 검증 관련 자원으로 향하는 넓은 관계다. 실제 실행은 시험 정의·코드 판본을 사용하고 결과를 생성한 활동으로 기록한다. [1][2] |
| 최종 판단 | [관행·제안] 판정 기록 → `prov:wasGeneratedBy` → 검토 활동. 활동은 실행 결과·요구 판본을 사용하고 검토자와 연결된다. 생성·파생은 산출 경위이며 시험 성공이나 의도 충족은 각각 별도의 판단이다. [1][2] |

## (b) 적용·평가 근거

[확립·연구 범위] Mosquera 등은 2025년 3회 준실험, 참가자 총 70명에게 사용자 스토리와 개념 모델 사이의 추적 링크를 찾게 했다. OntoTraceV2.0을 쓰면 수작업 대비 발견 속도가 1.41~2.55배였고 정밀도 중앙값이 높아졌지만 평균 재현율은 7% 감소했다고 보고했다(저자 표기). 정밀도는 발견 링크 중 정답 비중, 재현율은 정답 링크 중 찾아낸 비중이다. [4]

[확립·사례] IBM은 요구·변경·시험 관리 애플리케이션을 연결하는 상용 제품에 읽기·쓰기 연결 데이터(Linked Data)를 적용했다고 2012년에 보고했다. 서로 다른 도구가 같은 자원을 식별하는 방식을 설계한 사례이며, 위의 링크 발견 실험과는 평가 단위가 다르다. [5]

[논쟁·한계] 두 자료에서 우리 규모의 에이전트 팀이 OSLC를 도입한 뒤 추적 누락률이나 채택까지 걸린 시간이 얼마나 줄었는지는 찾지 못함. 이관 전후 표본에서 누락 링크와 엉뚱한 판본 연결을 각각 실측할 필요가 있다. [4][5]

## (c) 그래프별 RDF 예시

[관행·제안] 아래 TriG 예시는 가상 자원만 사용한다. `s:`는 스키마 이름공간, `d:`는 데이터 이름공간이다. 그래프를 나눠도 같은 IRI는 같은 자원을 가리키며, 정식 용어와 별칭은 SKOS(Simple Knowledge Organization System)의 한 개념에 부착한다. [1][2][3][6]

~~~trig
@prefix s: <https://example.org/schema/> .
@prefix d: <https://example.org/id/> .
@prefix rm: <http://open-services.net/ns/rm#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

d:schema1 {
  s:RequirementRevision rdfs:subClassOf rm:Requirement, prov:Entity .
  s:TestRun rdfs:subClassOf prov:Activity .
  s:verifies a rdf:Property ; rdfs:domain s:TestCase ; rdfs:range s:RequirementRevision .
}
d:terms1 {
  d:independentReview a skos:Concept ;
    skos:prefLabel "독립 검토"@ko ; skos:altLabel "제3자 검토"@ko .
}
d:baseline2 {
  d:req17 a rm:Requirement, prov:Entity .
  d:req17v2 a s:RequirementRevision ;
    prov:specializationOf d:req17 ; prov:wasRevisionOf d:req17v1 ;
    prov:wasDerivedFrom d:utterance7 ; s:term d:independentReview ;
    s:allocatedTo d:ledger ; rm:implementedBy d:change52 .
  d:utterance7 a prov:Entity ; prov:wasAttributedTo d:requester .
  d:approval8 a prov:Entity ; s:approves d:req17v2 .
  d:piece9v1 rm:elaborates d:req17v2 ; prov:wasDerivedFrom d:approval8 .
  d:check4 s:checksPiece d:piece9v1 .
  d:change52 s:implementsPiece d:piece9v1 ; prov:wasAttributedTo d:maker .
  d:test3v2 a s:TestCase ; s:verifies d:req17v2 ; s:coversCheck d:check4 .
}
d:evidence2 {
  d:run32 a s:TestRun ; prov:used d:test3v2, d:change52 .
  d:result32 a prov:Entity ; prov:wasGeneratedBy d:run32 ; s:outcome d:pass .
  d:review9 a prov:Activity ; prov:used d:result32, d:req17v2 ;
    prov:wasAssociatedWith d:reviewer .
  d:verdict9 a prov:Entity ; prov:wasGeneratedBy d:review9 ; s:outcome d:pending .
}
~~~

[관행·제안] 조회는 판정에서 검토 활동과 사용한 결과를 거쳐 실행·시험 정의로 이동한다. 시험이 가리키는 요구 판본과 검토에서 사용한 판본을 같은 변수로 조인한다. 코드 변경의 제작자와 검토자의 정규 식별자를 비교하고, 서로 다른 문자열 별칭만으로 독립성을 인정하지 않는다. [1][2][3][6]

## (d) 실패 예와 방지 규칙

| 징후 | 무엇을 점검할 것인가 |
|---|---|
| 모든 간선이 relatedTo | [관행·제안] 원천과 목적지의 타입, 방향, 원문 근거를 본다. ‘참고함’만 남아 있으면 이관 대기로 두고 충족 간선을 만들지 않는다. [1][2] |
| 같은 짧은 번호에 두 자원 | [관행·제안] 발급 주체·자원 종류·원본 키를 조합한 대응표를 사용한다. 영문 이름의 대소문자나 한글 제목을 신원으로 쓰지 않는다. [3][6] |
| 옛 시험 성공이 최신 요구를 덮음 | [관행·제안] 실행 시점의 코드·시험·요구 판본이 한 묶음인지 조인한다. 새 판본에는 재검증 필요 상태를 표시한다. [1][2] |
| 파생 간선 또는 추론 타입만으로 증거를 인정 | [관행·제안] 실행 결과와 독립 판단을 조회하고 SHACL(Shapes Constraint Language)에서 필수 간선 개수·타입을 검증한다. RDFS domain/range는 타입 추론용이라 누락 검사에는 별도 형상이 필요하다. [2][7] |

## (e) 스키마와 이관 계약

| 층 | 최소 선언과 이관 규칙 |
|---|---|
| 개념 공리(TBox) | [관행·제안] 지속 요구, 요구 판본, 발화, 결정, 설계 조각, 체크 항목, 코드 변경, 시험 정의, 실행 결과, 판정은 엔터티로 둔다. 시험 실행·검토는 활동, 사람·에이전트는 책임 주체다. [1][2] |
| 관계 공리(RBox) | [관행·제안] 앞 표의 방향, 출발·도착 타입, 의미를 어휘 버전에 고정한다. `s:implementsPiece`는 코드→설계, `s:checksPiece`는 체크→설계, `s:coversCheck`는 시험→체크로 정의한다. 임의 경로의 추이적 충족을 허용하지 않는다. [1][2] |
| 개별 사실(ABox) | [관행·제안] 발화·승인 기록에서 원천 ID와 판본을 발급하고, 설계·체크·변경은 명시된 원본 참조만 연결한다. 시험 정의와 실행 로그를 분리해 이전 실행의 출처를 보존한다. [2][3][5] |
| 이관 검수 | [관행·제안] 작업 한 건을 먼저 변환해 원자료의 승인자·제작자·판본·시험 결과를 왕복 조회한다. 재이관은 같은 원본 키에 같은 IRI를 내야 한다. 깨진 참조·판본 미상은 원본과 함께 대기 목록에 두고, 동명이지만 다른 요구·이전 판본에만 있는 성공 시험을 음성 픽스처로 둔다. [2][3][4][7] |

## 출처

[1] OASIS Open · OSLC Requirements Management Version 2.1, Part 2: Vocabulary · 2021 · <https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/requirements-management-vocab.html>

[2] W3C · PROV-O: The PROV Ontology · 2013 · <https://www.w3.org/TR/prov-o/>

[3] W3C · RDF 1.1 Concepts and Abstract Syntax · 2014 · <https://www.w3.org/TR/rdf11-concepts/>

[4] D. Mosquera·M. Ruiz·O. Pastor · Ontology-based NLP tool for tracing software requirements and conceptual models: an empirical study · 2025 · <https://link.springer.com/article/10.1007/s00766-025-00447-4>

[5] A. Le Hors·S. Speicher, IBM · Case Study: Open Services Lifecycle Collaboration framework based on Linked Data · 2012 · <https://www.w3.org/2001/sw/sweo/public/UseCases/IBM/>

[6] W3C · SKOS Simple Knowledge Organization System Reference · 2009 · <https://www.w3.org/TR/skos-reference/>

[7] W3C · Shapes Constraint Language (SHACL) · 2017 · <https://www.w3.org/TR/shacl/>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 요구 신원과 판본을 분리하고 출처·실행·검토를 독립 기록한다. | [1](https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/requirements-management-vocab.html), [2](https://www.w3.org/TR/prov-o/), [3](https://www.w3.org/TR/rdf11-concepts/) |
| 자동 탐색은 후보로 남기고 누락·오연결을 따로 평가한다. | [4](https://link.springer.com/article/10.1007/s00766-025-00447-4), [5](https://www.w3.org/2001/sw/sweo/public/UseCases/IBM/) |
| 표준 관계 방향·정식 용어를 고정하고 형상과 음성 픽스처로 이관을 검수한다. | [1](https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/requirements-management-vocab.html), [3](https://www.w3.org/TR/rdf11-concepts/), [6](https://www.w3.org/TR/skos-reference/), [7](https://www.w3.org/TR/shacl/) |
