---
id: K101-astra
question_id: K101
domain: knowledge-retrieval
source: astra
title: 규칙이 읽을 수 있는 값과 실행에서 실제 읽은 값
origin: platform_all/factory_automation_mvp_web/claude/backward-graph-ontology-mapping-20261128.md — 선언과 판에서 활성화된 조건의 불일치
---
# K101 · 규칙이 읽을 수 있는 값과 실행에서 실제 읽은 값
- 조사: gpt-6.2-astra(high) · 2026-11-28 11:05:56 KST
- 질문 문서: queue/K101-conditional-reads.md

## 요약

- **확립** — RDF 이름 있는 그래프(named graph)는 명세 버전과 실행 기록을 나눠 조회할 수 있게 한다. 그래프 이름만으로 그 내용의 진위나 출처가 정해지지는 않는다. [1]
- **확립** — PROV-O의 한정 사용 관계(qualified usage)는 어느 실행이 어떤 실체를 어떤 역할로 사용했는지 표현한다. OWL의 열린 세계 가정(open-world assumption)에서는 기록 누락만으로 조건이 꺼졌다고 결론지을 수 없다. [2,3]
- **관행** — ‘읽을 수 있음’, ‘이번 실행에서 조건이 성립함’, ‘실제 읽음’을 각각 조회하고, 미관측 실행에 대한 응답률도 평가한다. [1–4,7]

### (a) 무엇을 질의하며 언제 판정하는가

**관행 · 정의** — 관측 단위는 ‘규칙 버전 × 실행 ID × 평가 시점 × 입력 항목’이다. 정적 후보 \(D_v\)는 버전 \(v\)에서 규칙이 읽을 수 있는 항목, 조건부 활성 \(A_r\)는 실행 \(r\)에서 관측한 조건이 참인 후보, 실제 사용 \(U_r\)는 같은 실행의 읽기 이벤트로 확인한 항목이다. 한 실행에 같은 입력이 여러 번 읽히면 집합 질의에서는 한 건, 횟수 질의에서는 이벤트 ID별로 센다. [1,2,4]

**관행 · 시간 범위** — 실행 전에는 규칙과 조건식만, 실행 중에는 그 시점까지 수집된 게이트 값과 읽기 이벤트만 쓸 수 있다. 참인 분기에 진입해도 조기 종료할 수 있으므로 조건 참과 실제 읽음은 독립 열에 둔다. 반대로 게이트 로그가 없어도 읽기 이벤트 자체가 있으면 실제 사용은 보고한다. [2–4]

### (b) 그래프, 한정 관계, 미관측

**확립** — RDF 데이터셋은 기본 그래프 하나와 이름 있는 그래프 0개 이상으로 구성된다. PROV-O의 `prov:Activity → prov:qualifiedUsage → prov:Usage → prov:entity`에 `prov:hadRole`, `prov:atTime`을 붙여 실행당 사용을 기술할 수 있다. 조건식·계측 범위·버전 식별은 응용 어휘로 선언한다. [1,2]

**관행 · 조회 계약** — 규칙 버전, 실행 ID 및 게이트 관측을 같은 키로 결합한다. \(g_r\in\{T,F,?\}\)에서 \(A_r=\{d\in D_v:g_r(d)=T\}\)이다. 거짓 관측은 비활성, 기록이 없으면 미관측이다. `FILTER NOT EXISTS`는 해당 데이터셋에서 패턴이 맞지 않는다는 뜻이므로 이를 전 세계에서의 부정으로 해석하지 않는다. 참과 거짓이 같은 키에 함께 들어오면 상충으로 표시해 판정에서 분리한다. [1,3,4]

**관행 · 재현 입력** — 다음은 이 연구에서 구성한 최소 TriG 데이터다. 각 실행에 규칙 평가가 한 번뿐인 예이며, 다회 실행에서는 평가 ID·시각을 키에 추가한다. 세 실행 모두 같은 명세를 가리키므로 미관측 실행도 후보 집합에 남는다. [1–4]

```trig
@prefix : <urn:example:> .
@prefix prov: <http://www.w3.org/ns/prov#> .
:spec { :ruleV1 :mayRead :humidity ; :guard :useHumidity . }
:r1 { :r1 :rule :ruleV1 ; :useHumidity true ;
          prov:qualifiedUsage [ a prov:Usage ; prov:entity :humidity ;
                                prov:hadRole :sensorInput ] . }
:r2 { :r2 :rule :ruleV1 ; :useHumidity false . }
:r3 { :r3 :rule :ruleV1 . }
```

**관행 · 두 질의** — 아래 첫 질의는 ‘관측상 활성’을, 둘째 질의는 ‘관측상 실제 읽음’을 반환한다. 둘 다 이 예에서는 r1만 반환하지만 r1의 사용 이벤트만 지우면 첫 결과는 유지되고 둘째 결과는 비게 된다. 두 질의의 반환값이 항상 같다는 잘못된 구현을 검출하는 변형이다. [2,4–6]

```sparql
PREFIX : <urn:example:>
SELECT DISTINCT ?run ?input WHERE {
  GRAPH :spec { ?rule :mayRead ?input ; :guard ?guard }
  GRAPH ?run { ?run :rule ?rule ; ?guard true }
}
```

```sparql
PREFIX prov: <http://www.w3.org/ns/prov#>
PREFIX : <urn:example:>
SELECT DISTINCT ?run ?input WHERE {
  GRAPH ?run { ?run prov:qualifiedUsage ?event .
               ?event prov:entity ?input ; prov:hadRole :sensorInput }
}
```

### (c) 수치·분모와 전이 조건

| 수준 | 값 또는 분모 | 해석 |
|---|---|---|
| 확립 · 검색 지표 | 정밀도(precision) \(P=TP/(TP+FP)\), 재현율(recall) \(R=TP/(TP+FN)\), 두 비율 모두 0–1이다. [7] | TP는 독립 판정에서 활성이며 반환된 실행–항목 쌍이다. 동일 정답 범위와 집계 단위에서 비교한다. [5–7] |
| 관행 · 예시 산술 | 위 3건에서 판정 가능한 게이트는 2/3, 그중 활성은 1/2이다. 명세 후보를 모두 반환하면 판정 가능 2건에서 TP=1, FP=1, FN=0이므로 P=1/2, R=1이다. [3–7] | 조건을 결합하면 같은 분모에서 P=1, R=1이다. 미관측 반환 수는 기준선 1/1, 후보 0/1로 따로 낸다. 이는 예시의 손계산이다. [3–7] |
| 논쟁 · 적용 효과 | 실제 이중언어 규칙 저장소에서 기대할 정밀도 개선 범위는 **찾지 못함**. [1–7] | 실제 버전 분포·게이트 계측률·판정자 일치도에 따라 달라지는 수치다. [3,5–7] |

### (d) 공개 시험과 세 가지 게이트 상태

**확립** — W3C DAWG 공개 모음은 질의, 기본·이름 있는 그래프 입력, 예상 결과를 매니페스트로 연결한다. 공개 R2 자료는 W3C Software License로 제공된다. 이 모음은 SPARQL 언어 동작을 확인하며, 공장 규칙의 조건 의미는 별도로 명세해야 한다. [5,6]

| 이 문서의 예시 입력 | 조건부 활성 질의의 기대값 | 실제 사용 질의의 기대값 |
|---|---|---|
| r1 · 참, 읽기 이벤트 있음 | humidity 활성 [2,4] | humidity 관측 [2] |
| r2 · 거짓, 읽기 이벤트 없음 | humidity 비활성 [3,4] | 관측한 읽기 0건. 미실행을 증명하려면 해당 구간 로그의 완전성 근거가 필요하다. [2,3] |
| r3 · 조건·읽기 미관측 | 판정 미상 [3,4] | 관측한 읽기 0건, 실제 읽었는지는 미상 [2,3] |

**검증 공백** — ON/OFF/미관측의 실행 게이트와 독립 읽기 정답을 한꺼번에 제공하는 해당 도메인의 기발표 공개 시험자료는 **찾지 못함**. 위 세 행은 표준의 자료 구조를 따른 자체 고정 사례이며 독립 실측 정답과 구별한다. [1–6]

### (e) 독립 판정과 반증

1. **관행** — 규칙 버전·게이트 이름·시간창·활성의 정의를 고정한다. 두 판정자가 질의 출력을 보지 않고 원 실행 기록과 명세에서 실행–입력별 정답을 작성한다. 근거 문서와 증거 구간을 연결하고 불일치는 제3의 판정 또는 미상으로 남긴다. [2,5–7]
2. **관행** — 기준선은 정적 후보를 무조건 반환하고 후보 방법은 이름 있는 실행 그래프에서 게이트를 결합한다. 같은 판정 집합에서 P·R 및 분자·분모, 미상 비율, 미상을 확정 활성으로 반환한 비율을 보고한다. 분모가 0인 지표는 미정의로 남긴다. [1,3,4,7]
3. **관행** — 개발 예시와 다른 규칙 버전을 통째로 보류한다. 예전 한글·영문 별칭, 게이트 참이나 사용 이벤트 없음, 게이트 미관측이나 사용 이벤트 있음, 다른 실행에만 같은 항목이 있는 경우를 포함한다. 동의어 정규화는 버전 안에서만 적용한다. [1–6]
4. **관행 · 반증** — 끈 게이트의 항목을 활성으로 반환하거나 다른 실행의 읽기를 가져오면 해당 질의는 실패다. 보류 자료에서 기준선보다 정밀도가 오르지 않거나, 판정 가능 활성의 재현율이 사전 합의한 범위를 벗어나거나, 미상을 숨겨 성능을 높이면 일반화 주장을 보류한다. [1–7]

## 우리 경우의 권고

| 권고 | 근거 출처 번호·URL |
|---|---|
| 명세 후보, 관측된 게이트, 계측된 실제 사용을 별도 술어와 실행 그래프로 관리한다. | [1](https://www.w3.org/TR/rdf11-concepts/), [2](https://www.w3.org/TR/prov-o/) |
| 미관측과 명시적 거짓을 구별하고, 독립 판정한 보류 버전에서 P·R와 미상 반환을 함께 집계한다. | [3](https://www.w3.org/TR/owl2-primer/), [4](https://www.w3.org/TR/sparql11-query/), [7](https://scikit-learn.org/stable/modules/model_evaluation.html) |

## 출처

[1] W3C. *RDF 1.1 Concepts and Abstract Syntax*, 2014, §4. https://www.w3.org/TR/rdf11-concepts/

[2] W3C. *PROV-O: The PROV Ontology*, 2013, §3.3 및 Usage. https://www.w3.org/TR/prov-o/

[3] W3C. *OWL 2 Web Ontology Language Primer*, 제2판, 2012, §2. https://www.w3.org/TR/owl2-primer/

[4] W3C. *SPARQL 1.1 Query Language*, 2013, §§8, 13. https://www.w3.org/TR/sparql11-query/

[5] W3C Data Access Working Group. *DAWG Testcases*, R2, 2007년 승인 사례 포함. https://www.w3.org/2001/sw/DataAccess/tests/r2

[6] W3C Data Access Working Group. *DAWG: Test case structure*, 발행연도 확인 못 함. https://www.w3.org/2001/sw/DataAccess/tests/README

[7] scikit-learn 개발진. *Metrics and scoring: quantifying the quality of predictions*, 사용자 지침 §3.4, 정밀도·재현율. 판 연도 확인 못 함. https://scikit-learn.org/stable/modules/model_evaluation.html
