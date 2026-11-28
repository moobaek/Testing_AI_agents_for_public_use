---
id: X055-webgpt-critic
question_id: X055
domain: knowledge-retrieval
source: webgpt-critic
title: 온톨로지 제약 위반의 적재 전 차단
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #32 — 그래프에 자료가 들어갔다는 사실과 자료가 의미·구조 제약을 충족한다는 사실을 구별해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X055 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X055 비판적 연구 보고서 — 검증기를 통과한 그래프가 틀릴 수 있고, 검증에 실패한 그래프가 옳을 수 있는 이유

조사일: 2026-11-29 KST. 일반 채팅과 직접 웹 검색, 공개 원문, 표준, 구현 이슈 및 소규모 반례 실험. Deep Research 미사용.

## 0. 결론: 출판 게이트 자체를 검증하지 않으면 출판 게이트가 새로운 오류 원천이다

기존 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X055/webgpt.md , 읽은 blob SHA 8e27544d2aec89c57a27b59a7f0bb1a7b88a3374)는 TBox/RBox/ABox와 shapes의 분리, 원본/추론 검증 뷰, W3C 121개 시험의 역사적 결과, Ke 등 2024년의 추론 성능, Trav-SHACL, 2026년 OWL-aware 재작성 연구, 독립 골드와 13개 기본 변이를 다룬다. 이번 보고서는 그 결론을 재서술하지 않고 반증을 위한 조건을 추가한다. 공통 규범 및 필수 seed는 재확인하되, 철도 실데이터 벤치마크, Wikidata 실제 제약의 예외, 재귀 SHACL의 정적 분석 한계, 구현 결함 보고, 불완전 판정 및 무오류 표본의 통계적 한계를 새 근거로 우선 사용한다.

**핵심 결론 [제안]:** 출판 시점에 강제할 것은 특정 버전의 레코드를 해석·추적·재현할 수 있는 최소 계약이지 세계의 완전성이나 모든 주장의 사실성이 아니다. 검증기의 무결성, 검사 대상 누락, 스키마의 과잉 제약, 추론 전후의 의미 차이, 예외 및 운영 비용을 함께 측정하지 않으면 SHACL을 도입한 뒤 오히려 정보 손실이 커질 수 있다.

| 반대 가설 | 실제 반증 또는 검토 경계 | 실무 결정 |
|---|---|---|
| 표준을 준수하면 모든 실제 자료를 동일 판정한다 | ERA 실데이터 시험에서 표준 소형 시험과 다른 실패 발생 | 표준 시험은 입장권, 운영 승인과 분리 |
| 추론을 많이 하면 검증 품질이 단조 증가한다 | 값의 추가·target 증가·동일성·경로 변화가 서로 다른 방향의 위반을 만든다 | raw/semantic 모드별 독립 gold |
| 필수 속성을 많이 만들수록 연구 품질이 오른다 | 조건·시기·예외가 있는 Wikidata single-value와 같은 반례 | 명시적 상태·조건·예외가 있을 때만 강제 |
| 모든 엔진이 일치하면 정답이다 | 공통 오해·동일한 데이터 손실·공통 미검사 가능 | 독립 oracle와 양성·음성 대조 |
| 무오류 시험 결과는 실제 오류율 0을 증명한다 | 유한 표본, 상관성, 미검사 경계 | known FN/FP 0 계약과 모집단 추정 분리 |

근거: https://www.semantic-web-journal.net/system/files/swj3972.pdf ; https://journals.sagepub.com/doi/full/10.3233/SW-243611 ; https://www.w3.org/TR/shacl/ ; https://jamanetwork.com/journals/jama/article-abstract/385438 . 표의 업무 결정은 본 연구 제안이다.

가정: 도서관에는 동일 질문에 여러 상충 보고서, 한·영 용어와 역사적 용어, 조건부 규칙, 측정 근거, 결정의 버전 및 미해결 주장이 존재한다. 기존 실제 graph/schema URI, 프로덕션 크기, 실제 판단자 목록, 단위 레지스트리 및 SLA는 이번 조사에서 확보하지 못했다: **not found**. 예제 URI와 규칙은 설계용이며 저장소의 현재 스키마를 추출한 것이 아니다. 범위는 RDF 1.1과 2017 SHACL Recommendation. 이후 SHACL 1.2 Working Draft는 안정 규범으로 가정하지 않는다. https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/shacl12-core/ .

증거 구분: [확립] 표준 또는 명시된 논리 형식의 정리, [실측] 특정 자료·버전·실험의 결과, [보고] 이슈 작성자·구현 문서의 보고(독립 재현 아님), [실무] 적용 선례, [논쟁/미확립] 미결 의미·일반화, [제안] 우리 시스템에 대한 결정 또는 가상 반례. 공개 철도 연구는 확인한 2025년 제출 원고를 인용하며 최종 게재 확정 여부는 **not found**. 별도의 동료심사 논문과 혼동하지 않는다.

## 1. TBox/RBox/ABox: 닫아야 할 범위를 잘못 정하면 정상 데이터를 지운다

### 1.1 존재와 명시적 기록, 논리적 동일성과 기록 동일성은 별개

[확립] OWL Direct Semantics에서 모델의 모든 해석을 대상으로 함의를 정의하며, SHACL은 제공된 데이터 그래프의 대상과 값에 대해 제약을 검사한다. 표준: https://www.w3.org/TR/owl2-direct-semantics/ ; https://www.w3.org/TR/shacl/#validation . 따라서 다음은 서로 대체할 수 없는 판정이다.

$$ O\models C(a),\qquad G\models_{S} \mathrm{Conforms},\qquad \mathrm{TrueInExperiment}(a). $$

O는 TBox/RBox/ABox의 공리 집합, G는 실제 검증할 유한 RDF 그래프, S는 shapes, a는 기록 또는 개체의 식별자, C는 클래스이다. 첫째는 논리 함의, 둘째는 지정한 검사 절차의 적합, 셋째는 실험의 사실성 판정(본 보고서 정의)이다. 각각 참/거짓 또는 미판정이며 물리 단위가 없다. 앞의 두 항이 참이어도 세 번째는 자동으로 참이 되지 않는다.

[확립] TBox의 클래스 포함관계 및 RBox의 역할 관계, ABox의 개체 주장은 의미를 기술한다. 그러나 domain/range는 RDF 속성의 사용 금지 규칙이 아니다. 데이터의 타입이 추론되는 상황에서 원시 타입 누락을 문제 삼을지 여부는 업무 계약의 결정이다. https://www.w3.org/TR/rdf-schema/#ch_domain ; https://www.w3.org/TR/owl2-direct-semantics/ . 예를 들어 측정값이 없는 연구 중 주장에 OWL 존재 공리를 적용해서 추상적인 증거 존재를 함의했다고 해도 원문 파일의 실제 근거 위치가 만들어진 것은 아니다.

[실측 선례/논쟁] Harry Halpin, Patrick J. Hayes, James P. McCusker, Deborah L. McGuinness, Henry S. Thompson, 2010, ISWC 2010 Part I, 305–320, When owl:sameAs isn't the Same: An Analysis of Identity in Linked Data. 저자 기관의 공개 서지와 초록은 무작위로 선택한 sameAs 진술을 연구하고, 완전 동일성이 단순 유사성이나 참조 관계에 지나치게 강할 수 있음을 논한다. https://dspace.rpi.edu/items/9b1c4b6d-dacc-4c25-a040-da68c3d9b1c2 . 이번 조사에서 이 논문의 세부 오류율 원문 표를 확보하지 못했으므로 숫자를 인용하지 않는다: **not found**.

[제안] 예를 들어 옛 명칭 A와 신 명칭 B는 특정 시기·언어에 같은 개념을 가리킬 수 있어도 각각의 용어 레코드는 같은 문서 버전이 아니다. 동일 연구의 한국어 보고서와 영어 보고서는 번역 관계라도 동일 바이트·출처·수정 이력을 가진 파일이 아니다. 같은 결정의 v1과 v2는 서로 다른 판정과 적용 조건을 가져야 한다. 이들을 owl:sameAs로 합쳐 maxCount 위반을 제거하지 말고 alias, translationOf, supersedes 같은 범위가 제한된 관계를 사용한다. SKOS의 exactMatch조차 식별자 동일성의 업무 계약과 구분한다. https://www.w3.org/TR/skos-reference/#mapping ; https://www.w3.org/TR/owl2-direct-semantics/ .

### 1.2 추론은 검증 통과 여부에 대해 단조적이지 않다

[확립에서 도출한 반례] RDF 경로 p의 도달 값 집합을

$$ V_p(f,G)=\{x\mid (f,x)\in [[p]]_G\},\quad n_p=|V_p(f,G)| $$

로 두고 f는 focus node, p는 RDF 경로, n은 서로 다른 RDF 값 노드의 개수(노드 수)이다. G가 확장되어 G'가 되며 해당 양의 경로의 도달 값이 보존된다면 n' ≥ n이다. 그러나 제약의 결과는 단조적이지 않다. minCount 1은 n=0→1에서 실패→통과이고 maxCount 1은 n=1→2에서 통과→실패이다. target의 변화까지 허용하면 검사해야 할 노드의 수도 달라진다. 이 반례는 연구 결과의 정확도 수치가 아니라 W3C 제약 정의에 대한 직접 구성이다. https://www.w3.org/TR/shacl/#MinCountConstraintComponent ; https://www.w3.org/TR/shacl/#MaxCountConstraintComponent ; https://www.w3.org/TR/shacl/#targetClass .

| 그래프 구성(가상 예) | raw 검사 | RDFS 확장 검사 | 올바른 결론 |
|---|---|---|---|
| m :oldEvidence e, :oldEvidence subPropertyOf :evidence, 명시 evidence 없음 | evidence minCount 1 위반 | 추론된 evidence가 있으면 통과 | 명시 출처 링크가 필수라면 raw 실패 유지 |
| m :evidence e1, m :oldEvidence e2 | evidence maxCount 1 통과 | e1,e2가 다르면 실패 | 구체 의미 계약에서만 판단 |
| :evidence range :Evidence, m :evidence ghost, ghost의 실재 레코드 없음 | IRI가 있다는 것만 확인하면 잘못 통과 | ghost의 클래스만 보충할 수 있음 | 승인 레지스트리 및 실재 출처 내용 검사 필요 |
| :parent와 그 역관계 공리 | 직접 이력 검사 | 파생된 역관계 포함 | 원본 이력과 파생 탐색 관계 혼동 금지 |
| 서로 다른 버전 ID를 sameAs로 선언 | 별도 원시 ID 두 개 | 엔진·정책에 따라 동일 개체 처리 또는 트리플 확장 | 기록 ID와 논리 개체를 분리 |

근거: https://www.w3.org/TR/rdf-schema/ ; https://www.w3.org/TR/owl2-direct-semantics/ ; https://www.w3.org/TR/shacl/#property-paths ; https://www.w3.org/TR/shacl/#shacl-rdfs . 이 표의 결과는 명시된 조건을 가정한 논리 반례이며 특정 엔진의 실행 결과는 아니다.

### 1.3 ingest 당시의 완전성 계약이 없으면 닫힌 세계는 부당하다

[제안] predicate별 완전성 표시 K(v,p,scope)를 도입한다. v는 ingest에 사용 가능한 schema/shape version, p는 검사 대상 속성 또는 규칙, scope는 승인된 named graph와 dependency snapshot 집합이다.

$$ \mathrm{BlockMissing}(f,p,v)=\mathrm{Required}(f,p,v)\land K(v,p,scope)\land(n_p(f)=0). $$

K는 참/거짓/불명이다. K가 불명이고 p가 출판 필수이면 누락을 거짓으로 선언하지 말고 staging에서 의존성 확인 대기로 둔다. K가 거짓이고 p가 선택적이라면 미수집을 허용한다. 출판 차단과 원자료 삭제를 절대 같은 작업으로 취급하지 않는다. 이 수식은 SHACL 규범 자체가 아닌 닫힌 범위를 제어하기 위한 업무 제안이다. 표준의 data graph와 ontology version 근거: https://www.w3.org/TR/shacl/#data-graph ; https://www.w3.org/TR/owl2-syntax/#Ontology_IRI_and_Version_IRI ; https://www.w3.org/TR/rdf11-concepts/#section-dataset .

| 층 | 잘못된 강제 | 강제할 최소 계약 및 반대 조건 |
|---|---|---|
| TBox | 새 용어 정의가 없으면 과거 보고서도 오류 | ingest v의 클래스 선언·프로파일, migration witness. 미정 용어는 매핑 대기 |
| RBox | 모든 그래프 경로는 비순환이어야 함 | 직접 결정 선행 버전 관계만 DAG로 강제; 관련성·역관계 순환은 허용 |
| ABox | 모든 주장에 확정 근거와 한·영 번역 필수 | ID·원문·상태·버전 필수, 실제 측정/확정 상태일 때만 해당 근거 필수 |
| 외부 참조 | 외부 IRI가 로컬에 없으면 언제나 고아 | 의존성 경계가 완결된 참조만 강제; 승인된 외부 원문 링크와 내부 엔터티 참조 구분 |
| 추론 regime | 모든 관계를 OWL-RL로 보충 후 한 번 검사 | 명시 계약 먼저, 선택 추론 뷰 별도; 모드마다 대상과 정답 별도 |
| 버전 | 최신 shapes에 통과하면 이전 판정 유효 | 당시 schema/shape/imports/units/dependency hash와 당시 판정 유지; 최신 검사 결과는 별도 버전 |

추론 모드, 실제 엔진 및 의존 라이브러리 버전뿐 아니라 graph union 범위, imports 네트워크 허용 여부, 입력 파서/serialization, target 필터와 오류 정책도 manifest에 넣는다. 최신 schema로 과거 레코드를 덮어쓰면 당시의 결정을 재현하는 것이 아니라 다른 실험을 하는 셈이다. 근거 및 설계 선례: https://www.w3.org/TR/owl2-syntax/ ; https://www.w3.org/TR/prov-o/ ; https://github.com/rdflib/pyshacl . 프로젝트의 ingest 버전별 실제 오류 분포와 마이그레이션 손실률: **not found**.

## 2. Cardinality, datatype, path의 반대 사례: 구조를 검사하지만 의미를 자동 보증하지 않는다

### 2.1 조건별로 다른 카디널리티

[확립] 일반 SHACL 카디널리티는 m ≤ n_p ≤ M이며 m,M은 음이 아닌 정수 개수이다. https://www.w3.org/TR/shacl/#core-components . [제안] 그러나 버전 또는 적용 조건 k를 분리하는 경우 다음 식이 맞을 수 있다.

$$ \forall k\in K_f:\quad 0\le |\{x\mid (f,p,x,k)\in E\}|\le 1. $$

E는 조건이 달린 주장 레코드의 집합, K_f는 해당 레코드에 대해 명시한 조건 키(버전, 실험 seed, regime, 시간 구간 등)이다. 이는 RDF 직접 4항 관계를 가정하지 않고 reified/별도 assertion node로 구현한다. 같은 조건에서 두 값은 충돌할 수 있으나 다른 조건의 두 측정값은 정상이다. 조건의 겹침 여부는 별도 계산이다.

**실세계의 반례 [실측/논쟁]:** Nicolas Ferranti, Jairo Francisco De Souza, Shqiponja Ahmetaj, Axel Polleres, 2024, Semantic Web 15(6):2333–2380, Formalizing and validating Wikidata's property constraints using SHACL and SPARQL, https://journals.sagepub.com/doi/full/10.3233/SW-243611 . §2.2–2.4는 수도 속성의 single-value 규칙에 서로 다른 시간 qualifier 및 명시 예외(공동 수도)가 존재함을 보여 준다. 저자들은 separator 설명의 해석이 모호하여 실제 항목의 위반 여부를 관찰해 해석을 결정했고, 예외의 집계 여부와 dump/endpoint 표현 차이도 논의했다. 전체 32개 제약 유형에 직접 SPARQL 표현을 제안했지만 모든 것을 Core로 옮길 수 없었으며 당시 72K 이상 제약 정의의 전체 그래프 검사는 확장성 문제라고 판단했다. 이것은 모든 엔진을 실행해 불가능을 증명한 정리가 아니다. 연구의 예외 처리·의미 선택은 도메인 규칙과 구현 가능성이 구분되어야 한다는 근거다.

따라서 하나의 주장에 복수 증거가 있을 때 maxCount 1을 강제하지 않는다. 같은 결정 레코드에서 스키마 버전 또는 상태 코드 하나를 요구하는 것과 연구 질문에 하나의 확정 결론을 강제하는 것은 다른 일이다. 예외 허용에는 rule version, 조건, 승인자, 만료/재판정 조건을 남긴다. 예외 없는 shape의 normal witness가 없다면 배포를 보류한다.

### 2.2 datatype 적합과 물리적 적합은 다르다

[확립] datatype 조건은 RDF 리터럴과 지정된 datatype 및 표준의 ill-typed 조건에 관한 검사이다. decimal은 단위를 포함하지 않는다. sh:nodeKind sh:IRI는 IRI의 형식을 검사할 뿐 링크 대상의 외부 실재를 보증하지 않는다. https://www.w3.org/TR/shacl/#DatatypeConstraintComponent ; https://www.w3.org/TR/shacl/#NodeKindConstraintComponent .

[제안] 측정에 대한 업무 계약은 다음처럼 분리한다.

$$ \mathrm{MeasurementOK}=\mathrm{TypeOK}(x)\land\mathrm{DimOK}(u,q)\land\mathrm{AllowedUnit}(u,v,q)\land\mathrm{ContextOK}\land\mathrm{SourceOK}. $$

x는 수치, u는 단위 식별자, q는 quantity kind, v는 schema version이다. TypeOK 등은 boolean이다. DimOK는 시간·길이·질량 등 물리 차원 벡터가 일치하는지 여부이고 AllowedUnit은 도메인 정책이다. 단위 호환이면 정규화 수식 x_ref = a_u x + b_u 를 적용한다. a_u는 기준 단위/원 단위의 환산 계수, b_u는 기준 단위에서의 오프셋이다. 시간의 초/분 허용 정책이라면 1 min = 60 s이지만 단위가 K인 값은 시간 측정으로 차단한다. 차원 일치만으로도 모든 quantity kind를 구별할 수는 없으므로 별도 종류 및 실험 조건을 기록한다. 단위 근거: BIPM SI Brochure https://www.bipm.org/en/publications/si-brochure ; QUDT https://qudt.org/ ; SHACL 표준 위 링크. 예제의 단위 허용 규칙은 프로젝트 정책 제안이다.

프로젝트의 물리 시뮬레이션에서 30초 tick의 근거 레코드와 30분 측정값은 숫자가 같아도 값의 뜻이 다르다. 반대로 초만 허용하고 변환 가능한 분 기록을 차단한다면 올바른 원본을 잃는다. 입력 단위·원값·정규화 값·환산 정책 버전을 함께 유지하고, 환산 근거가 없는 단위는 미판정으로 격리한다. 단위 변이에는 틀린 차원뿐 아니라 맞는 차원·다른 단위, 값과 단위의 동시 변환, 잘못된 숫자 문자열, 허용되지 않은 구체 quantity kind를 포함한다.

### 2.3 경로의 문법적 합법성과 업무 의미 및 엔진 구현은 서로 다르다

[확립] SHACL의 inverse path와 sequence/alternative/repetition path는 SPARQL path 대응 규칙을 가진다. https://www.w3.org/TR/shacl/#property-paths ; https://www.w3.org/TR/sparql11-query/#propertypaths .

$$ [[p^{-1}]]=\{(y,x)\mid(x,y)\in[[p]]\},\quad [[(p^{-1})^{-1}]]=[[p]],\quad [[p^*]]\supseteq \{(x,x)\mid x\in G\text{의 노드}\}. $$

마지막 항은 SPARQL zero-or-more의 0회 도달 의미에 관한 표현이다. 따라서 :predecessor*를 사용해 모든 노드가 선행 기록을 가진다고 판단하면 자기 자신이 증인일 수 있다. 선행 기록의 존재에는 직접 p 또는 의미가 맞는 p+와 명시적 시간/버전 제약이 필요하다. p+는 실제 순환이 있으면 자기 자신에 도달할 수 있으므로 DAG 여부는 별도 검사다. 수식의 관계는 모두 무차원 노드 쌍 집합이다.

[보고] GitHub 사용자 gorczyca, 2026-01-09, pySHACL issue #306, 버전 0.30.1: 단일 트리플 a0 r0 a1과 두 번 감싼 inversePath를 minCount 1로 검증했을 때 예상은 정상이나 실제 출력은 Conforms False와 MinCount 위반 1건이었다. 원본 재현 입력 및 결과: https://github.com/RDFLib/pySHACL/issues/306 . 이것은 현재 모든 버전에서 재현된 결함이 아니라 특정 보고된 반례다. 최신 고정 릴리스의 재현 여부: **not found**. 본 연구에서 RDFLib 7.5.0의 독립 경로 평가로 두 번 역전한 경로가 a1을 반환하는 것은 확인했다(§6 코드). pySHACL 실행은 별도이다.

출판 그래프에서 Claim→Evidence→Source와 Source→Evidence→Claim 역탐색을 모두 사용한다면 단일 경로 예제만 통과시키지 말고 역전의 역전, 경로 순서 변화, alternative 합류의 중복 제거, 0회 도달, 누락된 중간 노드, 그래프 경계 횡단을 변이 시험으로 포함해야 한다.

## 3. 스키마 자체가 오류를 낳는다: meta-SHACL, 재귀 및 버전 회귀의 한계

### 3.1 공허한 적합과 만족 불가능한 제약

[확립에서 도출] SHACL target에 들어오지 않는 노드는 그 shape의 검증 대상이 아니다. 단일 shape의 제약을 모든 f∈F에 대해 검사할 때 F=∅이면 위반이 없는 결과가 나올 수 있다. https://www.w3.org/TR/shacl/#targets ; https://www.w3.org/TR/shacl/#validation .

예제: Measurement 타입을 삭제하면 targetClass만 사용한 shape가 해당 데이터를 검사하지 않는다. targetSubjectsOf만 사용해도 그 속성까지 삭제하면 놓칠 수 있다. 따라서 ingest가 전달한 대상 ID의 독립 목록 M을 기준으로 target coverage를 계산한다. shape가 아무 것도 찾지 못했을 때 M의 비어 있음이 독립적으로 검증되지 않으면 합격하지 않는다. 단, 진짜 신규 레코드가 없는 batch라면 빈 집합 자체를 오류로 판정하지 않는다.

[확립/논쟁] meta-SHACL이 구문 검사에 성공했다고 해서 모든 업무 제약이 동시에 충족될 수 있다는 결론은 나오지 않는다. 예를 들어 동일한 focus/path에 minCount 2 및 maxCount 1을 선언하면 두 개의 제약을 각각 표현할 수는 있어도 해당 focus가 만족할 수는 없다. 문법적 well-formedness와 만족가능성은 다른 문제다. Paolo Pareti, George Konstantinidis, Fabio Mogavero, 2022, Journal of Web Semantics 74:100721, Satisfiability and Containment of Recursive SHACL, https://doi.org/10.1016/j.websem.2022.100721 ; 저자 공개 원고 초록 https://arxiv.org/abs/2108.13063 . 연구는 전체 언어의 만족가능성·포함 판단의 비결정가능성을 제시하고 결정 가능한 부분 언어도 식별한다. 이것을 고정 유한 그래프의 모든 Core 검증이 비결정가능하다는 주장으로 확대하면 잘못이다.

$$ \mathrm{Sat}(S)=\exists G:\mathrm{Valid}(G,S),\quad S_{old}\preceq S_{new}\Longleftrightarrow \forall G:\mathrm{Valid}(G,S_{old})\Rightarrow\mathrm{Valid}(G,S_{new}). $$

S_old≼S_new는 기존 정상 그래프를 신규 스키마가 허용한다는 포함 조건으로 정의했다. 각 G는 검사할 그래프이다. 이 방향은 새 스키마가 기존보다 더 엄격해지는 일반적인 migration에서는 깨질 수 있다. Sat는 target 없는 빈 그래프로도 공허하게 성립할 수 있으므로 업무 witness는 특정 대상 존재 및 의미 있는 필드 구성을 요구해야 한다.

### 3.2 재귀 shape가 있는 이력 그래프를 자동 검증하는 위험

[확립] SHACL 2017 §3.4.3은 재귀 shape에 대한 검증 의미를 규정하지 않는다. https://www.w3.org/TR/shacl/#recursive-shapes . 이는 재귀 데이터 경로 자체가 금지된다는 뜻이 아니다. 데이터의 순환과 shape 참조의 순환은 다르다.

가상 반례: S(x) iff not S(x)는 일관된 2값 판정이 불가능하다. S(x) iff S(x)는 추가 의미 규칙 없이는 참·거짓 어느 쪽도 고유하게 정하지 않는다. 이런 구성을 규범상 일반 SHACL 적합률로 판정할 수 없다.

[확립: 특정 형식] Anouk Michelle Oudshoorn, Magdalena Ortiz, Mantas Šimkus, 2026, KR 2026 Main Track, 523–533, Static Analysis of Recursive SHACL, https://proceedings.kr.org/2026/50/ ; https://doi.org/10.24963/kr.2026/50 . 연구는 target을 포함한 문서 containment에 대해 해당 ALCIO 표현 fragment에서 supported 및 stable-model 의미는 비결정가능하지만 well-founded 의미에서는 단일 지수시간으로 결정 가능하다는 대조를 보인다. [논쟁] 어느 의미를 생산 SHACL 프로파일로 채택할지는 표준이 일률적으로 해결하지 않는다.

[제안] 출판 핵심에는 비재귀·명시적으로 지원된 Core를 우선 사용하고, 이력 DAG 검사와 조건부 상충 검사 등은 독립 응용 코드 또는 제한된 SPARQL에 둔다. 재귀 shape를 금지해도 탐색용 데이터 관계의 재귀 검색은 가능하다. 허용할 shape subset과 엔진의 recursion/depth/error 정책을 schema registry에 적고, 개발 시 shape-dependency graph의 strongly connected components를 검사한다. 생산에서 recursive shape를 임의로 통과시키는 최적화는 채택 금지. 반대로 전체 스키마 표현을 금지할 필요가 없는 경우는 승인된 의미와 별도 oracle를 제공하여 필요한 재귀 패턴을 검증할 수 있을 때이다.

## 4. 새로 확인한 실증적 실패와 적합성·추론 성능 전이의 한계

### 4.1 철도 ERA: 작은 규범 시험과 실제 업무 검증의 불일치

[실측, 제출 원고] Edgar Martínez-Sarmiento, Edna Ruckhaus, Jhon Toledo, Daniel Doña, Oscar Corcho, 2025, ERA-SHACL-Benchmark: A real-world benchmark to assess the performance and quality of in-memory SHACL engines. Semantic Web Journal 제출 기록: https://semantic-web-journal.net/node/3972 ; 원고: https://www.semantic-web-journal.net/system/files/swj3972.pdf ; 공개 재현 코드와 시험: https://github.com/oeg-upm/ERA-SHACL-Benchmark .

원고 §3–5: 유럽 철도 RINF 실제 데이터에 실제·변형 shape 및 실제·합성 위반을 결합했다. 24-core Xeon, RAM 124 GB, Ubuntu 22.04.4, 6회 실행 중 첫 회 제외, 엔진별 9조합. pySHACL 0.30.1, Jena 5.4.0, TopBraid 1.4.4, RDF4J 5.1.3, dotNetRDF 3.3.2 등. 완전 ERA 그래프 55,785,091 triples; 전체 shapes 215 Core + 60 SPARQL, timeout 172,800초, 메모리 제한 약 120 GB.

| 논문의 Table 4 시험 | 보고된 결과 중 반대 증거 |
|---|---|
| core/property/minCount-era-002 | RDF4J 실패, 다른 비교 엔진 통과 |
| core/path/path-sequence-era-001 | Maplib 실패, pySHACL 등 통과 |
| core/property/disjoint-era-001 | dotNetRDF 실패, pySHACL 등 통과 |
| sparql/misc/message-era-002 | 8개 엔진 모두 실패 |
| pattern 시험 | pySHACL 등의 소형 시험 통과에도 전체 데이터 위반 건수가 다른 엔진보다 적게 보고된 사례 |

출처: 위 ERA 원고 Table 4 및 §5.2. 저자들은 W3C 합성 시험에서 통과했던 일부 제약도 새 사례에서 실패했다고 보고하며, 특히 SPARQL 기능 범위 차이를 지적한다. 마지막 행은 상대 비교이며 실제 FN의 독립 확인이 아니다. 전체 그래프의 위반 건수에 독립 ground truth가 없다고 §4.2에서 명시한다. 다수 엔진의 공통 건수는 진실의 증명이 아니다. message 시험 실패도 모든 업무 제약을 검출하지 못했다는 뜻이 아니다.

[실측] 같은 원고 §5.4에서 ES 약 1M triples 전체 shape 구성의 Jena 검증 시간은 pySHACL의 약 1/8500로 보고되었다. 완전 ERA의 pySHACL은 로딩 단계 메모리 한도를 넘었다. 가장 적은 shape 집합의 완전 그래프 로딩+검증에도 5분 이상이 필요했다고 보고한다. 이는 특정 버전·인메모리 설정의 결과이며 최신 엔진 및 우리 데이터의 예측값이 아니다. inference flag별 독립 비교 및 full gold의 precision/recall: **not found**. 전체 연구를 재실행하지 않았으며 이 논문 PDF의 스크린샷 요청은 접근 오류로 실패해 표와 수치는 공개 PDF 텍스트 추출을 기준으로 기록했다.

**이 연구가 바꾸는 결정:** 표준 적합률 대신 엔진별로 필요한 제약의 report key와 내용까지 비교한다. 실제 실데이터의 대규모 위반 건수 차이는 샘플링해서 독립 판정하고, 엔진을 단순히 빠른 순으로 정렬하지 않는다.

### 4.2 ICDD: 추론 물질화와 다중 경로 재작성의 성능 순서는 뒤집힐 수 있다

[실측] Álvaro García-Fernández, Samuel Bustamante-Larriet, Jose Emilio Labra-Gayo, Oscar Corcho-García, 2026, 2nd International Workshop on Data Management for Knowledge Graphs (DMKG'26, ISWC), Extending and Optimizing the rudof SHACL validator. 저자 공개 논문 https://labra.weso.es/pdf/2026_shacl_rudof_DMKG26.pdf ; 서지 https://labra.weso.es/publication/2026_shacl_rudof_dmkg/ ; 공개 결과 https://github.com/rudof-project/rudof-shacl-benchmarks/tree/master/results/iswc-2026 .

ICDD V1은 사전 물질화된 inference triples, V2는 원시 링크셋에서 복잡한 다중-hop SPARQL로 계산한다. 실험은 Ubuntu 24.04 VM, 16 logical CPUs, 98 GiB RAM, 4 GiB swap, 4 warm-ups 후 10 timed iterations, 조합당 6시간 제한. pySHACL 0.31.0의 두 빌드를 평가했다. 논문 Table 1의 해당 pySHACL 열 및 Jena 결과 일부(단위 ms, median iteration time):

| ICDD case | Jena 6.0.0 | pySHACL 표의 pySHACL 열 | rudof v2 0.3.7 |
|---|---:|---:|---:|
| 1-V1 | 15.206 | 574.121 | 4.511 |
| 2-V1 | 40.975 | 4651 | 45.031 |
| 2-V2 | 68.352 | 109047 | 152.476 |
| 3-V2 | 209.632 | — | 522.141 |
| 4-V2 | 1926 | — | 10160 |

출처: 위 논문 §4.1–4.4, Table 1 및 Fig. 2. —는 성공적인 측정 결과가 없는 사례이지 0ms가 아니다. 해당 pySHACL의 2번 V2/V1 비율은 109047/4651≈23.45이다(직접 산술 계산). 3-V2 및 4-V2에서는 두 pySHACL 구성 모두 성공한 실행 없음으로 Fig.2에 표시된다. 논문의 §4.3에서 완료된 benchmark variant의 데이터는 모두 적합했고 TopBraid를 reference로 삼았다. 따라서 이 시험은 known positive violation의 recall을 추정하지 못한다. V1에서 별도로 수행한 추론 물질화 전체 비용은 이 표의 시간만으로 알 수 없다: **not found**. PDF 스크린샷 접근은 실패하여 원문 텍스트의 수치를 사용했다.

논문 저자들이 개선한 rudof는 shape 참조 순환을 컴파일 시 오류로 거절한다고 기술한다(§2.2). 따라서 소형 Core 시험의 완전 지원을 곧 재귀 shape 지원으로 바꾸어 읽으면 안 된다. 위 연구는 엔진 개발팀의 비교 실험이므로 독립 재현된 제품 순위로 취급하지 않는다.

### 4.3 기존 추론 결과에 대한 교차 검토 및 성능 공정성

기존 조사에서 이미 검토한 Jin Ke, Zenon Zacouris, Maribel Acosta, 2024, PVLDB 17(11):3589–3601, Efficient Validation of SHACL Shapes with Reasoning, https://www.vldb.org/pvldb/vol17/p3589-acosta.pdf 는 RDFS/OWL reasoning과 sameAs 병합으로 위반 개수 및 비용이 달라짐을 보였다. 새 ERA·ICDD 결과는 이 기존 연구의 정확한 수치를 독립적으로 재현한 것이 아니다. 데이터, 제약, 버전, 하드웨어가 다르다. 반대 방향의 중요한 지점은 사전 물질화가 검증 시의 다중 hop을 줄일 수 있는 반면 closure 생성/저장 비용을 다른 단계로 이동시키며, 모드별 판정 계약이 다르면 속도 자체를 비교할 수 없다는 것이다. 기존 일반 보고서의 측정 숫자 전체를 여기서 반복하지 않는다.

[제안] 동등한 업무 의미 계약에서 비용을 다음처럼 정의한다.

$$ T_{e2e}=T_{parse}+T_{snapshot}+T_{materialize}+T_{validate}+T_{report}+T_{publish},\quad E=|G_e|/|G_0|. $$

각 T는 순차 실행의 wall time 초, E는 추론 후/전 같은 포함 범위의 트리플 개수 비(무차원)이다. 병렬 시 합계 대신 실제 wall-clock을 기록한다. Peak RSS(MiB)와 disk(바이트), 완료율, timeout 원인을 따로 기록한다. 성공한 실행만으로 median을 계산하고 전체 실패율을 숨겨서는 안 된다. 비교에는 올바른 위반 집합을 충족한 경우의 latency와 실패·오류·timeout을 포함한 전체 처분을 함께 제시한다.

$$ C_{exec}=N_{complete}/N_{required},\qquad C_{correct}=N_{correct\ report}/N_{required}. $$

분모는 사전 등록한 모든 요구 실행/시험 수이며 분자는 완료, 완전한 정답 보고서 생성 수(각각 건)이다. 완료율과 정답률은 무차원이다. 이 프로젝트의 실제 none/RDFS/OWL-RL/both 성능 및 메모리 상한, 새 ERA 실험의 mode별 정답 위반률, ICDD를 이 도서관의 inference latency로 환산할 수 있는 자료: 모두 **not found**.

## 5. 공개 conformance 및 pySHACL 사용에서 발견되는 부당한 합격

### 5.1 W3C 시험의 목적과 범위

[확립] Holger Knublauch, Dimitris Kontokostas(편집), 2017, W3C Recommendation, SHACL, https://www.w3.org/TR/shacl/ . 공식 시험 보고서 https://w3c.github.io/data-shapes/data-shapes-test-suite/ 는 테스트 manifest에서 dataGraph, shapesGraph, 기대 결과를 읽으며, boolean만 맞는 partial과 보고서를 맞추는 full을 구별한다. 보고서 비교 시 blank node 정규화와 중첩 details 등 정규화 규칙도 있다. 시험 원본: https://github.com/w3c/data-shapes/tree/gh-pages/data-shapes-test-suite/tests .

기존 일반 보고서의 2018년 pySHACL 119/121 역사적 제출은 완전 통과율 약 98.35%(119/121 직접 계산)로 읽되 최신 버전의 운영 정확도로 읽지 않는다. 당시 실패한 datatype-ill-formed 및 shapesGraph-001을 보존한다. 새로운 ERA 사례에서도 모든 엔진이 실패하는 message 시험이 존재한다. 즉 표준 시험 전체 성공과 업무 시험 전체 성공은 별개이다. 출처: W3C 위 보고서 ; https://www.semantic-web-journal.net/system/files/swj3972.pdf .

| 고정해야 할 공개 시험 | 무엇을 반증할 수 있는가 | 원문 |
|---|---|---|
| datatype-ill-formed | 잘못된 lexical form을 통과시키는 파서/검증기 | https://github.com/w3c/data-shapes/blob/gh-pages/data-shapes-test-suite/tests/core/property/datatype-ill-formed.ttl |
| minCount-001 및 maxCount | 누락/초과의 구체 report | https://github.com/w3c/data-shapes/tree/gh-pages/data-shapes-test-suite/tests/core/property |
| path-inverse-001 및 #306 double inverse | 직접·역경로 구현 차이 | https://github.com/w3c/data-shapes/blob/gh-pages/data-shapes-test-suite/tests/core/path/path-inverse-001.ttl ; https://github.com/RDFLib/pySHACL/issues/306 |
| shapesGraph-001 | SPARQL pre-binding 한계 | https://github.com/w3c/data-shapes/blob/gh-pages/data-shapes-test-suite/tests/sparql/pre-binding/shapesGraph-001.ttl |
| ERA의 실제/합성 변이 | 업무 스키마와 보고서 완전성 차이 | https://github.com/oeg-upm/ERA-SHACL-Benchmark |

이번에 W3C manifest 설명과 구현 결과 페이지는 열었으나 모든 개별 TTL을 다시 다운로드·실행하지는 않았다. 공개 시험의 최신 고정 릴리스 재실행 결과: **not found**. 표의 연결은 공개 시험 원본 위치 및 기존 보고서의 시험 ID를 이용한 실행 계획이다.

### 5.2 구현 문서와 실패 이슈

[실무] pySHACL README는 inference none/rdfs/owlrl/both를 명시하고, allow_infos/allow_warnings, abort_on_first, meta_shacl, do_owl_imports 등의 옵션과 오류 종류를 제공한다. https://github.com/rdflib/pyshacl . 문서에 있는 기능 이름의 존재가 모든 조합을 검증했다는 뜻은 아니다. 아래 이슈는 특정 버전의 공개 보고 또는 질문이며, 최신 릴리스의 결함으로 단정하지 않는다.

| 사례 | 공개 증거의 성격 | 우리 실패 방지 |
|---|---|---|
| #306, gorczyca, 2026-01-09, 0.30.1 | 이중 역경로의 false minCount 보고 | 직접 경로와 이중 inverse metamorphic 대조. https://github.com/RDFLib/pySHACL/issues/306 |
| #221, ajnelson-nist, 2024-02-15 | 당시 feature 표의 sh:entailment 미지원 지적 및 --advanced, inference mode와의 관계 질문. 오류 재현을 입증한 논문이 아님 | 명시 sh:entailment와 실제 CLI 프로파일 일치 여부를 별도 테스트. https://github.com/RDFLib/pySHACL/issues/221 |
| #301, 2025년 공개 이슈 | SPARQL property path가 금지 VALUES 절로 오인된다는 작성자 보고. 정확한 현재 상태 및 독립 재현은 not found | list traversal query와 triple pattern 대조, parser error 별도 처리. https://github.com/RDFLib/pySHACL/issues/301 |
| #313, siebe-kapernikov, 2026-01-29, pySHACL 0.31.0, RDFLib 7.1.4 | SHACL-AF sh:condition의 작동에 대한 이슈 보고. Core 조건문 전체의 결함으로 일반화 금지 | AF rule 적용 조건을 Core 검증 논리와 혼동하지 말고 필요 기능만 시험. https://github.com/RDFLib/pySHACL/issues/313 |

특히 표준 §1.5는 shapes가 요구한 entailment regime을 지원하지 못하면 failure를 요구한다. https://www.w3.org/TR/shacl/#shacl-rdfs . 따라서 아래는 pySHACL 자체의 동작을 추측하는 대신 호출자에게 요구하는 계약이다. 알 수 없는 entailment IRI, 선언된 sh:Rules와 advanced off, 필요한 의존 ontology 불명, 지원하지 않는 extension, 결과 graph 아닌 ValidationFailure, timeout은 모두 정상 publish가 아니다. 실제 구현이 무시하는지 또는 예외를 내는지 고정 릴리스에서 확인할 것. feature 표: https://github.com/RDFLib/pySHACL/blob/master/FEATURES.md ; AF 문서 https://www.w3.org/TR/shacl-af/ .

또한 report severity와 업무 차단 상태를 분리한다. 경고가 허용되어야 하는 유효한 자료와 알려진 심각 위반을 모두 동일 오류로 처리하지 않는다. 보고서 완전 검출 시험에서 abort_on_first를 켜면 조기 종료로 검출률이 낮아질 수 있다. 실제 업무 경고 정책이 있는 경우에도 원래 보고서를 보존하고 exception rule ID를 따로 기록한다. 근거: https://www.w3.org/TR/shacl/#validation-report ; https://github.com/rdflib/pyshacl .

## 6. 실패를 실제로 드러내는 변이 실험: 강제 제약이 느슨할 때와 지나칠 때

### 6.1 독립 정답과 일부러 잘못 만든 비교 검사기

[본 연구 실측: 합성 반례, 상용 검증기 실측이 아님] RDFLib 7.5.0으로 14개 fixture를 구성하고, 먼저 수작업으로 기대 규칙 집합을 고정한 후 좁은 Python oracle로 각 기대 집합과 대조했다. 정상 5, 위반 9, 기대 위반 규칙 건수 11. 비교 대상은 결함을 의도적으로 삽입한 naive 함수로서 pySHACL이 아니다. 기존 일반 조사 기본 변이와 다른 목적은 누락된 조건부 링크, 과잉 닫힘, target 소실, 타입만 있고 출처가 없는 고아 및 결합 위반이 aggregate verdict에 어떻게 숨는지 보여 주는 것이다. 원자료가 단일 측정 레코드라는 가정을 사용한다. 실제 프로젝트 데이터 사용 안 함. 표준 및 도구 근거: https://www.w3.org/TR/shacl/#core-components ; https://www.w3.org/TR/shacl/#targets ; https://rdflib.readthedocs.io/ ; https://github.com/RDFLib/pySHACL .

| fixture | 수정 | 고정 gold | naive 실제 결과 |
|---|---|---|---|
| base | 원본 | ∅ | ∅ |
| wrong-unit | Second→Kelvin | unit | ∅ |
| compatible-unit | Second→Minute | ∅ | ∅ |
| orphan | ev→ghost IRI | link | ∅ |
| typed-orphan | ev의 source 삭제, type 유지 | link | ∅ |
| two-values | 31 decimal 추가 | count | count |
| duplicate-triple | 동일 트리플 다시 삽입 | ∅ | ∅ |
| string-number | decimal→문자열 30 | datatype | datatype |
| optional-added | 선택 ko note 추가 | ∅ | unknown-property |
| pending-no-evidence | Measured→Pending 및 링크 제거 | ∅ | link |
| measured-no-evidence | Measured 유지, 링크 제거 | link | link |
| untyped-target | Measurement type 삭제 | target | ∅ |
| schema-mismatch | v1→v2 | version | ∅ |
| combined | 틀린 단위·고아·값 초과 동시 | unit, link, count | count |

∅는 위반 없음이다. 기준 fixture의 원문 출처는 합성 코드 아래에 있으며, 외부 실험 자료를 사용하지 않았다. 각 gold는 도메인 설계의 가정이지 W3C의 일반적인 측정 레코드 정의가 아니다.

### 6.2 동일 실행을 재현하는 코드

아래 Phase A는 작성 환경에서 실행했다. fixture 변경은 원본을 수정하지 않고 매번 새 그래프를 만든다. BASE의 RDF triple set과 수작업으로 작성된 각 gold가 독립 검증기의 출력에 의해 수정되지 않는다. oracle은 이 특정 fixture만을 대상으로 하며 임의 RDF/SHACL에 대한 완전한 구현이 아니다. 단위 호환 대조는 변환 가능 단위인지 여부의 시험이며 30 s와 30 min가 같은 물리량이라는 시험이 아니다.

~~~python
from rdflib import Graph, Namespace, RDF, XSD, Literal
from rdflib.paths import InvPath
E=Namespace('https://example.org/x055-critic/')
D=Literal('30', datatype=XSD.decimal)
BASE={(E.m,RDF.type,E.Measurement),(E.m,E.value,D),
      (E.m,E.unit,E.Second),(E.m,E.evidence,E.ev),
      (E.ev,RDF.type,E.Evidence),(E.ev,E.source,E.src),
      (E.m,E.status,E.Measured),(E.m,E.schema,E.v1)}
CASES={
 'base':(set(),set(),set()),
 'wrong-unit':({(E.m,E.unit,E.Second)},{(E.m,E.unit,E.Kelvin)},{'unit'}),
 'compatible-unit':({(E.m,E.unit,E.Second)},{(E.m,E.unit,E.Minute)},set()),
 'orphan':({(E.m,E.evidence,E.ev)},{(E.m,E.evidence,E.ghost)},{'link'}),
 'typed-orphan':({(E.ev,E.source,E.src)},set(),{'link'}),
 'two-values':(set(),{(E.m,E.value,Literal('31',datatype=XSD.decimal))},{'count'}),
 'duplicate-triple':(set(),{(E.m,E.value,D)},set()),
 'string-number':({(E.m,E.value,D)},{(E.m,E.value,Literal('30'))},{'datatype'}),
 'optional-added':(set(),{(E.m,E.note,Literal('검토 중',lang='ko'))},set()),
 'pending-no-evidence':({(E.m,E.status,E.Measured),(E.m,E.evidence,E.ev)},
                        {(E.m,E.status,E.Pending)},set()),
 'measured-no-evidence':({(E.m,E.evidence,E.ev)},set(),{'link'}),
 'untyped-target':({(E.m,RDF.type,E.Measurement)},set(),{'target'}),
 'schema-mismatch':({(E.m,E.schema,E.v1)},{(E.m,E.schema,E.v2)},{'version'}),
 'combined':({(E.m,E.unit,E.Second),(E.m,E.evidence,E.ev)},
             {(E.m,E.unit,E.Kelvin),(E.m,E.evidence,E.ghost),
              (E.m,E.value,Literal('31',datatype=XSD.decimal))},
             {'unit','link','count'}),
}
def make(rm,add):
    assert rm <= BASE
    g=Graph()
    for t in BASE-rm|add:
        g.add(t)
    return g

def oracle(g):
    v=lambda p:set(g.objects(E.m,p))
    bad=set()
    if (E.m,RDF.type,E.Measurement) not in g:
        bad.add('target')
    if len(v(E.value))!=1:
        bad.add('count')
    if any(not isinstance(x,Literal) or x.datatype!=XSD.decimal
           or x.ill_typed for x in v(E.value)):
        bad.add('datatype')
    if len(v(E.unit))!=1 or not v(E.unit)<={E.Second,E.Minute}:
        bad.add('unit')
    if v(E.status)=={E.Measured} and (
        not v(E.evidence) or any(
          (x,RDF.type,E.Evidence) not in g or
          not set(g.objects(x,E.source)) for x in v(E.evidence))):
        bad.add('link')
    if v(E.schema)!={E.v1}:
        bad.add('version')
    return bad

def naive(g):
    # Intentionally flawed anti-pattern; NOT pySHACL.
    if (E.m,RDF.type,E.Measurement) not in g:
        return set()
    bad=set()
    v=lambda p:set(g.objects(E.m,p))
    if len(v(E.value))!=1:
        bad.add('count')
    if any(not isinstance(x,Literal) or x.datatype!=XSD.decimal
           or x.ill_typed for x in v(E.value)):
        bad.add('datatype')
    if not v(E.unit): bad.add('unit')
    if not v(E.evidence): bad.add('link')
    if v(E.note): bad.add('unknown-property')
    return bad

TP=FP=FN=FA=FB=0
for name,(rm,add,gold) in CASES.items():
    g=make(rm,add)
    assert oracle(g)==gold,(name,oracle(g),gold)
    pred=naive(g)
    TP+=len(gold&pred)
    FP+=len(pred-gold)
    FN+=len(gold-pred)
    FA+=bool(gold) and not pred
    FB+=not gold and bool(pred)
    print(name,sorted(gold),sorted(pred))
print('TP FP FN FA FB',TP,FP,FN,FA,FB)

# Metamorphic oracle for the reported double inverse.
g=Graph()
g.add((E.a,E.p,E.b))
assert set(g.objects(E.a,InvPath(InvPath(E.p))))=={E.b}
print('double inverse reference OK')
~~~

実際 출력: TP FP FN FA FB = 4 2 7 5 2. double inverse reference OK. Oracle의 14개 기대 집합 대조 assertion 모두 성공. pySHACL 및 owlrl은 작성 환경에서 import 가능한 설치를 발견하지 못했으므로 pySHACL 실측은 **not found**. 이 결과를 pySHACL의 오류율이나 타 엔진의 오류율로 인용하지 말 것.

### 6.3 Phase B: 실제 SHACL 후보에게 독립 정답을 강제하는 예제

다음은 동일 fixture에 적용할 고정 shape 제안이다. targetNode는 테스트 manifest의 m을 사용해 삭제된 타입도 검사한다(생산에서는 manifest에서 타겟을 주입). Measured일 때의 evidence 필수 조건과 source 검사, 단위 허용 및 schema 고정을 명시한다. Pending에서는 evidence 자체를 강제하지 않으며 선택 note도 닫지 않는다. 실제 graph 전체에 대한 업무 규칙은 별도이다.

~~~turtle
@prefix e: <https://example.org/x055-critic/> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

e:Main a sh:NodeShape ;
  sh:targetNode e:m ;
  sh:property e:Type, e:Count, e:Datatype, e:Unit, e:Version, e:Status ;
  sh:node e:LinkPolicy .

e:Type a sh:PropertyShape ; sh:path rdf:type ;
  sh:hasValue e:Measurement .
e:Count a sh:PropertyShape ; sh:path e:value ;
  sh:minCount 1 ; sh:maxCount 1 .
e:Datatype a sh:PropertyShape ; sh:path e:value ;
  sh:datatype xsd:decimal .
e:Unit a sh:PropertyShape ; sh:path e:unit ;
  sh:minCount 1 ; sh:maxCount 1 ; sh:in (e:Second e:Minute) .
e:Version a sh:PropertyShape ; sh:path e:schema ;
  sh:minCount 1 ; sh:maxCount 1 ; sh:hasValue e:v1 .
e:Status a sh:PropertyShape ; sh:path e:status ;
  sh:minCount 1 ; sh:maxCount 1 ; sh:in (e:Measured e:Pending) .

e:LinkPolicy a sh:NodeShape ;
  sh:or (
    [ sh:property [ sh:path e:status ; sh:hasValue e:Pending ] ]
    [ sh:property [ sh:path e:status ; sh:hasValue e:Measured ] ;
      sh:property [ sh:path e:evidence ; sh:minCount 1 ;
                    sh:nodeKind sh:IRI ; sh:node e:EvidenceShape ] ]
  ) .
e:EvidenceShape a sh:NodeShape ;
  sh:property [ sh:path rdf:type ; sh:hasValue e:Evidence ] ;
  sh:property [ sh:path e:source ; sh:minCount 1 ; sh:nodeKind sh:IRI ] .
~~~

아래 실제 엔진 대조 계획은 이번에는 미실행이다. 본 시험에서 sourceShape의 named ID를 업무 rule로 정규화한다. LinkPolicy의 실패는 Main의 sh:node 또는 details 안의 LinkPolicy를 확인하여 link 하나로 센다. production에서는 링크별로 별도 key와 상세 원시 보고서를 보존한다. 동일 rule의 min/max/hasValue 복수 보고는 합의한 단위로 묶되 원시 결과를 숨기지 않는다.

~~~python
from pyshacl import validate
from rdflib import Namespace, Graph
SH=Namespace('http://www.w3.org/ns/shacl#')
shapes=Graph().parse('critic-shapes.ttl',format='turtle')
mapping={E.Type:'target',E.Count:'count',E.Datatype:'datatype',
         E.Unit:'unit',E.Version:'version',E.Main:'link',
         E.LinkPolicy:'link',E.Status:'status'}

for name,(rm,add,gold) in CASES.items():
    g=make(rm,add)
    conforms,report,_=validate(
        g,shacl_graph=shapes,inference='none',meta_shacl=True,
        abort_on_first=False,allow_infos=False,allow_warnings=False,
        advanced=False,js=False,do_owl_imports=False,inplace=False)
    assert isinstance(report,Graph), (name,'validation error')
    predicted=set()
    for root in report.subjects(RDF.type,SH.ValidationReport):
        for r in report.objects(root,SH.result):
            source=report.value(r,SH.sourceShape)
            if source==E.Main:
                assert report.value(r,SH.sourceConstraintComponent)==SH.NodeConstraintComponent
            assert source in mapping,(name,'unmapped result',r,source)
            predicted.add(mapping[source])
    assert predicted==gold,(name,predicted,gold)
    assert conforms==(not gold),(name,conforms,gold)
    report.serialize(destination=name+'.ttl',format='turtle')
~~~

위 코드는 Phase A의 변수 및 별도 저장한 TTL을 사용한다. 보고서 구조, root 수, target, path, severity 등 production의 전체 key 검사는 추가되어야 한다. 이 코드는 미실행 제안으로서 실제 엔진이 통과했다는 주장이 아니다. 정상 Pending인데 존재하는 evidence 링크 자체가 고아인 추가 사례는 별도 업무 계약에서 결정해야 하며, 이 예제는 Pending에 evidence가 없는 경우만 허용 여부를 시험한다. 추가로 상태 자체가 두 값, 허용되지 않은 값, 동일 출처의 다른 버전 등을 변이로 넣는다. 이 제한을 인정한 뒤 확대한다. 근거: https://www.w3.org/TR/shacl/#logical-components ; https://www.w3.org/TR/shacl/#validation-report ; https://github.com/RDFLib/pySHACL .

## 7. 위반 precision/recall의 함정과 독립 평가 데이터

### 7.1 그래프 boolean의 일치가 규칙별 검출의 일치는 아니다

정답 위반 집합 Y_i 및 엔진 반환 집합 H_i를 각각 사전 고정된 fixture i·schema·regime·focus·rule·path·필요 시 값 key로 정규화한다. 단위는 위반 key 수이다. 기준: https://www.w3.org/TR/shacl/#validation-report ; https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html .

$$ TP=\sum_i|Y_i\cap H_i|,\quad FP=\sum_i|H_i\setminus Y_i|,\quad FN=\sum_i|Y_i\setminus H_i|. $$

$$ P_v=\frac{TP}{TP+FP},\quad R_v=\frac{TP}{TP+FN},\quad F_1=\frac{2TP}{2TP+FP+FN}. $$

P_v는 반환된 위반 중 정답 위반 비율, R_v는 실제 위반 중 검출 비율이다. 모든 점수는 무차원이며 분모 0인 항은 N/A로 기록한다. 다중 위반 fixture에서 하나만 보고해도 boolean은 맞을 수 있으므로 그래프 단위 정확도만 사용하지 않는다.

$$ FAR=\frac{\#\{i:Y_i\ne\varnothing,H_i=\varnothing\}}{\#\{i:Y_i\ne\varnothing\}},\qquad FBR=\frac{\#\{i:Y_i=\varnothing,H_i\ne\varnothing\}}{\#\{i:Y_i=\varnothing\}}. $$

FAR은 실제 위반 그래프 중 false accept, FBR은 실제 정상 그래프 중 false block이며 분모 단위는 각각 그래프 수. 실행 실패는 빈 결과로 바꾸지 않는다. 운영상 차단으로 처리한 오류는 정상 자료의 운영 false block 집계에도 포함한다.

| §6의 실제 naive 대조 결과 | 직접 계산 |
|---|---:|
| 위반 정밀도 | 4/6 = 66.67% |
| 위반 재현율 | 4/11 = 36.36% |
| F1 | 8/17 = 47.06% |
| 그래프 false accept | 5/9 = 55.56% |
| 그래프 false block | 2/5 = 40% |

이 수치는 특정 14개 합성 fixture에 대한 고의적 결함 대조기의 실측이며 후보 SHACL 엔진의 실측이 아니다. 결합 위반에서는 차단 verdict가 맞지만 unit/link가 검출되지 않았다. 그래서 정상 데이터 과잉 차단과 known violation 누락을 함께 기각 조건으로 두는 것이 필요하다.

### 7.2 유한 시험에서 오류 0은 모집단 오류 0이 아니다

[확립/통계] James A. Hanley, Abby Lippman-Hand, 1983, JAMA 249(13):1743–1745, If Nothing Goes Wrong, Is Everything All Right? Interpreting Zero Numerators, https://jamanetwork.com/journals/jama/article-abstract/385438 ; DOI https://doi.org/10.1001/jama.1983.03330370053031 . 무오류 표본의 해석에는 표본 크기와 가정이 필요하다. 독립이고 동일 오류확률 p인 Bernoulli 표본 n개에서 오류 0 확률은 (1-p)^n이다. 한쪽 95% 상한을 직접 유도하면

$$ p_U=1-0.05^{1/n}\approx 2.996/n. $$

p와 p_U는 오류 확률(무차원), n은 독립 표본 수. 예를 들어 독립 무작위 표본 121개에서 오류가 없으면 p_U≈2.45%, 1000개에서 0이면 약 0.299%이다. 수치는 수식의 계산 예이지 W3C suite가 모집단에서 무작위 추출됐다는 주장이 아니다. W3C 및 우리의 합성 mutation은 설계된 사례로서 서로 독립·동일 분포라는 전제가 없다. 그러므로 이 계산을 W3C 적합률에 직접 적용해 생산 오류 상한을 주장할 수 없다.

[제안] 필수 fixture는 FN=FP=0의 결정적 회귀 기준을 사용하되, 운영 오류 추정은 별도의 층화 무작위 샘플에서 계산한다. 언어, 문서 종류, 주장 상태, schema 버전, graph dependency, 큰 경로, 오류 종류별로 표본을 층화하며 같은 보고서의 변이는 독립 사건으로 부풀리지 않는다. 실제 운영 오류율과 CI: **not found**.

### 7.3 query–document와 claim–evidence 골드의 불완전성과 자기검증 오류

[실측] Chris Buckley, Ellen M. Voorhees, 2004, ACM SIGIR 2004, Retrieval Evaluation with Incomplete Information, NIST 원문 서지 및 초록 https://www.nist.gov/publications/retrieval-evaluation-incomplete-information . 기존 검색 평가 척도는 관련성 판정이 크게 불완전해질 때 견고하지 않으며 불완전 판정을 고려한 대안 척도를 제시한 연구다. 이것은 우리 도서관의 한국어/영어 쌍에 대해 특정 편향 크기를 측정한 자료가 아니다.

[제안] 검색 평가의 qrel 상태를 Relevant, NotRelevant, Unjudged로 구분하고, 증거 평가에서 supports, refutes, insufficient, context-only, unjudged를 구별한다. 엔진 결과로 자동 생성한 골드를 그대로 사용하면 동일한 오류를 비교 양쪽에 넣는다. 한 보고서가 검색 질문에 적합해도 해당 수치에 대한 인용 근거가 아닐 수 있다. 평가자가 source span과 조건·대상·버전까지 확인하도록 한다. 같은 출처의 번역본과 옛 명칭으로 구성한 쌍은 같은 그룹으로 분리하여 train/test 누출을 줄인다.

$$ C_{judge}=\frac{N_{judged}}{N_{candidate}},\qquad P@k_{lower}=\frac{r_k}{k},\quad P@k_{upper}=\frac{r_k+u_k}{k}. $$

k는 반환할 상위 문서 수, r_k는 그 안에서 독립적으로 관련 판정된 문서 수, u_k는 미판정 문서 수, N_candidate는 고정된 후보 쌍 수, N_judged는 그중 판정된 쌍 수이다. 모두 건 또는 비율이다. 후보 상위 k가 존재하고 판정된 라벨이 맞다는 가정 아래 이 구간은 모든 미판정을 비관련 또는 관련으로 두는 극단 경계이다. 모집단 recall의 추정치는 아니다. 판정이 없는 상태를 자동으로 부정 증거로 바꾸면 이 하한을 실제 precision으로 오인한다. 독립 evidence 판정의 부족은 retrieval score와 별도 보고한다. 이 공식은 불완전 판정 문제를 반영한 본 보고서의 단순 경계 제안이며 Buckley/Voorhees의 bpref 공식 그 자체가 아니다.

추가로 물리 실험의 원문 오류나 불일치, 상반된 연구 결과는 ontology consistency 오류와 별개이다. 주장을 인용 레코드로 표현하고, 해당 주장의 사실성과 채택 결정을 따로 관리한다. 주장·근거의 독립 골드, 판정자 간 일치도, 실제 두 언어별 retrieval 성능: **not found**.

## 8. 운영 기각 계약: 불확실한 경우 자동 출판 허용도 자동 삭제도 금지

[제안] 출판 승인 단위를 validator binary가 아니라 (parser, validator version, dependencies, shapes revision, entailment regime, graph scope, manifest targets, options) 튜플로 고정한다. 이번 조사에서 후보 제품 전체를 인증하지 않았다.

| 실패 모드 | 기각 조건 | 반대로 허용하는 조건 |
|---|---|---|
| schema overconstraint | 정상 witness가 없거나 승인된 optional fixture 오차단 | 조건부·예외 shape에 정상 witness 존재 |
| target escape | manifest 대상 누락 1개 이상 | 대상이 실제 없는 batch는 정상 |
| unit/orphan/count | 알려진 규칙 위반 FN 1건 이상 | 호환 단위·승인 외부 링크·버전 분리 정상 |
| 보고서 불완전 | boolean 일치해도 기대 key 누락/추가 | 합의된 report normalization 후 일치 |
| inference | 명시 모드 무시, unsupported regime, raw 위반 은폐 | 선언된 파생값이 업무적으로 충분한 semantic gate만 허용 |
| 오류/성능 | timeout, 예외, 미실행을 success로 기록하거나 필수 SLA 위반 | 오류는 staging 격리 및 재검증, 완료·정확성 동시 충족 |
| 과거 버전 | 정상 과거 데이터를 최신 shapes로 무단 차단 | 원래 판정 보존, 명시 migration 및 차이 기록 |
| 독립 골드 | 자동 추천·검색 출력으로 평가 라벨을 생성하고 자기 평가 | 원문 기반 독립 판정, 미판정·불일치 보존 |

이 기각 기준의 0건/1건은 프로젝트의 결정적 fixture 계약으로 제안하는 것이지 문헌의 산업 평균이 아니다. 릴리스 전에 W3C 필수 기능 시험, ERA에서 관련 있는 실데이터 case, §6 domain mutation, 경로 metamorphic, 실제 운영 스냅샷의 독립 판정, 성능 시험을 모두 수행한다. production SLA가 정해지지 않았으므로 초 단위 목표는 제시하지 않는다. 근거: https://w3c.github.io/data-shapes/data-shapes-test-suite/ ; https://github.com/oeg-upm/ERA-SHACL-Benchmark ; https://www.w3.org/TR/shacl/#failures ; https://github.com/rdflib/pyshacl .

반대 조건을 명시한다. (a) 연구 메모처럼 구조가 유동적이고 링크가 미완결인 자료라면 최소 ingest만 하고 공개 확정층과 분리하는 것이 더 낫다. (b) 추론으로 보충된 관계를 동등한 출판 증거로 인정할 근거가 있고, 원본 요구가 없는 의미 계약이라면 semantic gate가 불필요한 false block을 줄일 수 있다. (c) 조회용 탐색 별칭이나 관련성 관계에는 OWL/RDFS 추론을 이용할 수 있으며 이를 금지할 근거는 없다. (d) 복잡한 SPARQL/재귀 검증의 비용과 유지보수성이 지나치면 좁은 Core+독립 응용 검사를 선택하되 같은 gold에서 검증한다. (e) 작은 그래프·단순 제약에서는 최적화나 두 엔진 동시 실행 비용이 더 클 수 있으므로 기본 방식이 적합할 수 있다. 보편적인 이득 크기는 **not found**.

## 9. 근거의 강도 및 조사 한계

| 찾은 증거 | 분류 | 해석 한계 |
|---|---|---|
| 2017 SHACL Recommendation 및 OWL 의미론 | 확립 | 특정 도메인의 사실성·완전성 보증 아님. https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/owl2-direct-semantics/ |
| Pareti 등 2022, Oudshoorn 등 KR 2026 | 확립된 특정 형식 연구 | 전체 생산 실행 시간이나 모든 SHACL dialect의 결과가 아님. https://doi.org/10.1016/j.websem.2022.100721 ; https://proceedings.kr.org/2026/50/ |
| Ferranti 등 2024 Wikidata | 동료심사 실증·형식화 | 도메인 제약 및 당시 endpoint/dump 의존. https://journals.sagepub.com/doi/full/10.3233/SW-243611 |
| ERA 2025 원고 | 공개 실측, 최종 게재 not found | 대형 전체 gold 없음, 현재 버전 재실행 not found. https://www.semantic-web-journal.net/system/files/swj3972.pdf |
| ICDD 2026 DMKG | 공개 학술 실험 | 개발자 비교, 완료 사례의 정상 데이터 위주; recall not found. https://labra.weso.es/pdf/2026_shacl_rudof_DMKG26.pdf |
| pySHACL 이슈 | 보고된 실패/질문 | 최신 고정 버전 재현과 수정 여부 not found. https://github.com/RDFLib/pySHACL/issues/306 ; https://github.com/RDFLib/pySHACL/issues/221 |
| Buckley/Voorhees 2004 | 동료심사 검색 평가 연구 | 우리 bilingual 도메인 편향 크기 not found. https://www.nist.gov/publications/retrieval-evaluation-incomplete-information |
| 합성 변이 14개와 naive 대조 | 이번 실행 | RDFLib 기반 독립 대조 및 고의 결함 실험; pySHACL/OWL-RL 미실행 |
| 실제 운영 독립 골드, 모든 피처·모드의 엔진간 동일 검출률, production latency | not found | 데이터와 시험 환경 확보 전 합격 또는 제품 순위 단정 금지 |
| 이 도서관에서 SHACL 도입이 검색 성능·물리 정확도를 개선한다는 독립 통제실험 또는 null 결과 | not found | 구조적 무결성과 연구 성과를 독립 측정 |

조사 중 일부 원문 출판사 페이지에 접근 제한(403), ERA와 ICDD PDF 화면 캡처에 캐시/접근 오류가 있었다. 논문 표는 접근 가능한 PDF 텍스트 및 공개 원문을 확인했고, Pareti 논문은 저자 공개 초록과 서지를 중심으로 읽었다. 외부 논문의 실험을 이번에 재실행하지 않았으며 최신 pySHACL release의 모든 이슈 상태를 확정하지 않았다. 실제 프로젝트 schema/shape를 수정하지 않았다. 이 보고서의 예제 프로파일, 수치 합격 기준, 조건부 허용은 설계 제안이고 현재 구현에 적용됐다는 주장이 아니다.

## 10. 이 시각이 우리 사례에서 바꾸는 것 → 원문 출처 대응표

| 변경할 결정 | 출처 URL |
|---|---|
| C01. TBox/RBox/ABox의 의미적 완결과 출판 계약 분리; past schema와 imports·그래프 범위 고정 | https://www.w3.org/TR/owl2-direct-semantics/ ; https://www.w3.org/TR/owl2-syntax/ ; https://www.w3.org/TR/shacl/#data-graph |
| C02. 번역·과거 명칭·결정 버전을 sameAs로 합치지 않음 | https://dspace.rpi.edu/items/9b1c4b6d-dacc-4c25-a040-da68c3d9b1c2 ; https://www.w3.org/TR/skos-reference/#mapping |
| C03. 명시 필수값과 inference 값 분리, 지원 regime을 실행 시험 | https://www.w3.org/TR/shacl/#shacl-rdfs ; https://github.com/RDFLib/pySHACL/issues/221 ; https://www.vldb.org/pvldb/vol17/p3589-acosta.pdf |
| C04. 조건·버전별 카디널리티, 미해결·선택 번역·승인 예외 정상 보존 | https://journals.sagepub.com/doi/full/10.3233/SW-243611 ; https://www.w3.org/TR/shacl/#core-components |
| C05. 숫자 datatype 외 quantity kind·단위·실재 출처 검사; 호환 단위 대조 | https://qudt.org/ ; https://www.bipm.org/en/publications/si-brochure ; https://www.w3.org/TR/shacl/#DatatypeConstraintComponent |
| C06. 이중 역경로, zero-length, 중복 도달, orphan 및 target 소실을 회귀 시험 | https://github.com/RDFLib/pySHACL/issues/306 ; https://www.w3.org/TR/shacl/#property-paths ; https://www.w3.org/TR/shacl/#targets |
| C07. meta-SHACL 성공을 충분조건으로 보지 말고 정상 witness·migration 대조, 핵심 shape 비재귀 | https://doi.org/10.1016/j.websem.2022.100721 ; https://proceedings.kr.org/2026/50/ ; https://www.w3.org/TR/shacl/#recursive-shapes |
| C08. W3C 적합성에 추가로 실데이터 단위시험 및 보고서 key 정확성 시험 | https://w3c.github.io/data-shapes/data-shapes-test-suite/ ; https://github.com/oeg-upm/ERA-SHACL-Benchmark ; https://www.semantic-web-journal.net/system/files/swj3972.pdf |
| C09. 추론 물질화·다중 hop·raw 모드의 실제 비용을 완전 판정 조건에서 비교 | https://labra.weso.es/pdf/2026_shacl_rudof_DMKG26.pdf ; https://www.vldb.org/pvldb/vol17/p3589-acosta.pdf |
| C10. 필수 알려진 위반 FN/FP 0 및 정상 optional 오차단 0, 단 모집단 무오류로 과장 금지 | https://www.w3.org/TR/shacl/#validation-report ; https://jamanetwork.com/journals/jama/article-abstract/385438 ; 본 보고서 §6 합성 실측 |
| C11. 검색·근거·위반 gold 분리, unjudged를 false로 변환 금지 | https://www.nist.gov/publications/retrieval-evaluation-incomplete-information ; https://aclanthology.org/N18-1074/ |
| C12. 오류·미지원·미실행·timeout은 격리, 현재 엔진 인증은 운영 계약 시험 이후 | https://www.w3.org/TR/shacl/#failures ; https://github.com/rdflib/pyshacl ; https://www.semantic-web-journal.net/system/files/swj3972.pdf |
