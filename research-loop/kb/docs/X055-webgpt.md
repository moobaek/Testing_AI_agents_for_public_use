---
id: X055-webgpt
question_id: X055
domain: knowledge-retrieval
source: webgpt
title: 온톨로지 제약 위반의 적재 전 차단
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #32 — 그래프에 자료가 들어갔다는 사실과 자료가 의미·구조 제약을 충족한다는 사실을 구별해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X055 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X055 연구 보고서 — 연구 지식 그래프 출판 전 강제할 온톨로지 제약과 독립 검증 계약

**조사일:** 2026-11-28 (KST). **연구 방법:** 일반 웹 검색, W3C 규범 문서·공개 시험 명세·구현 저장소·학술 원문 및 저자 공개 자료 확인. Deep Research 미사용. **대상:** 한·영 병기 연구 도서관, 질문별 복수 출처 보고서, 버전별 시뮬레이션 결정 그래프 및 검색·근거 평가 데이터.

## 0. 결론과 적용 범위

**권고 결론:** TBox/RBox/ABox의 의미 추론과 출판 허용 계약을 분리한다. 출판에 필요한 식별자, 버전, 필수 참조, 상태별 필수 속성, 카디널리티, 데이터형, 측정값의 단위·맥락, 평가 표본의 참조 무결성은 SHACL과 제한된 응용 검증으로 강제한다. 반면 클래스 분류, 상하위 관계 및 명시적으로 정의한 관계의 파생은 OWL/RDFS 추론에 맡긴다. 불확실한 주장, 아직 번역되지 않은 용어, 선택적 자료의 누락, 독립 판정 대기는 그 자체로 거짓이나 무효가 아니다. 원문·판정·증거를 분리해 기록하고 상태에 맞는 제약만 적용한다.

표준 근거: Holger Knublauch, Dimitris Kontokostas(편집), 2017, W3C Recommendation, Shapes Constraint Language (SHACL), https://www.w3.org/TR/shacl/ ; Pascal Hitzler, Markus Krötzsch, Bijan Parsia, Peter F. Patel-Schneider, Sebastian Rudolph(편집), 2012, W3C Recommendation, OWL 2 Primer, https://www.w3.org/TR/owl2-primer/ ; Boris Motik, Ian Horrocks, Ulrike Sattler, 2009, Journal of Web Semantics 7(2), 74–89, Bridging the Gap between OWL and Relational Databases, https://doi.org/10.1016/j.websem.2009.02.001 ; 공개 서지/초록 https://ora.ox.ac.uk/objects/uuid%3A0bef5b93-d5e5-47c5-bf4e-632f266910d1 .

| 구분 | 출판 허용 계약 | 의미 추론·후속 연구 |
|---|---|---|
| 문서·판·결정의 정체성 | 정확한 버전, 식별자, 출처, 허용된 상태 | 관련 개념 탐색 및 분류 |
| 주장과 증거 | 링크 대상 실재, 근거 위치, 판정 상태의 일관성 | 증거의 사실성, 타당성, 반례, 인과성은 사람/실험 판정 |
| 측정 | 값의 형식, 단위 종류, 실험 조건·측정 대상 연결 | 보정, 물리적 정확도 및 일반화의 독립 검증 |
| 조건부 규칙 | 조건·결론·유효 범위의 표현과 참조 | 규칙 적용 가능 여부, 추가 자료 탐색 |
| 다국어 용어 | 필수 언어 정책, 언어 태그, 버전 유효성 | 별칭·과거 용어를 의미적으로 연결 |
| 평가 | 질문·문서 및 주장·증거 쌍의 식별자, 판정 출처, 분리된 시험 집합 | 검색 결과 및 증거 적합성 판정 |

위 표는 SHACL의 데이터 제약과 OWL의 선언적 의미론을 활용한 **본 보고서의 설계 권고**이며 도메인 표준의 의무 조항은 아니다. 근거: https://www.w3.org/TR/shacl/#introduction ; https://www.w3.org/TR/owl2-primer/ ; https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/skos-reference/ .

가정 및 용어: 출판이란 전체 인터넷의 사실을 완결한다는 뜻이 아니라 특정 버전의 검토된 스냅샷을 이용자 조회 대상으로 승격하는 행위다. RDF 1.1 그래프 및 SHACL 2017 Recommendation을 기본 호환 계약으로 택한다. 2026-11-26 SHACL 1.2 Core는 공개 Working Draft로 확인했으며 이 보고서는 그 초안을 안정 규범으로 가정하지 않는다. https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/2026/WD-shacl12-core-20261126/ . 실제 저장소의 현재 온톨로지 IRI, 그래프 크기, 기존 shapes, 단위 정책, 배포 SLA, 판정 데이터는 이 연구 요청에 주어지지 않았다: **not found**. 아래 예제의 URI, 속성, 상태 코드, 합격 기준은 제안이지 기존 구현에서 추출한 내용이 아니다.

증거 등급: [확립] 규범·정의 또는 정리; [실측] 특정 연구의 실험 결과; [실무] 구현 문서에 있는 접근법; [논쟁/미확립] 의미론 선택 및 성능 전이 등 연구 중 문제; [제안] 도메인 적용 설계·판정 계약. 실측과 제안의 수치를 섞지 않는다.

## 1. TBox, RBox, ABox 및 닫힌 검증 경계

### 1.1 지식 표현의 세 층과 별도 제약 층

Markus Krötzsch, František Simančík, Ian Horrocks, 2012, CoRR abs/1201.4089, A Description Logic Primer, SROIQ 구문·의미 절: https://arxiv.org/abs/1201.4089 ; 저자 페이지 https://www.korrekt.org/page/A_Description_Logic_Primer . OWL의 공리 구조: Boris Motik, Peter F. Patel-Schneider, Bijan Parsia(편집), 2012, W3C Recommendation, OWL 2 Structural Specification and Functional-Style Syntax, https://www.w3.org/TR/owl2-syntax/ .

| 층 | 정의 및 대표 수식 | 프로젝트 적용 | 출판 전 검사 |
|---|---|---|---|
| TBox | 개념 공리. $C\sqsubseteq D$, $C^I\subseteq D^I$ | Measurement, Claim, DecisionVersion, Report, Term 등 클래스 정의 | 스키마 문법·프로파일, 클래스 일관성/필요 클래스 만족가능성, 변경 영향 |
| RBox | 역할 공리. $R\sqsubseteq S$, $R^I\subseteq S^I$; $R_1\circ R_2\sqsubseteq S$ | derivedFrom, supports, supersedes, 적용 관계 | 속성 선언, 역관계/전이/체인 공리, 순환 금지 대상 별도 검사 |
| ABox | 개체 주장. $C(a)$, $R(a,b)$ | 특정 보고서 버전, 실험 결과, 결정과 원문 링크 | 필수 필드, 실제 값, 참조 무결성, 상태 조건, 단위 |
| Shapes (별도) | 유한 검증 그래프의 focus node와 value node 제약 | ReportShape, ClaimShape, EvidenceShape, MeasurementShape, JudgmentShape | meta-SHACL, 실행 가능성, 변경 회귀, 업무 규칙 검증 |

$I$는 논리 해석, $C,D$는 개념, $R,S$는 이항 역할, $a,b$는 개체명, $C^I$는 개념의 외연, $R^I$는 관계의 외연이다. 논리식은 무차원이며 수치 측정 단위와 무관하다. TBox와 RBox를 별도 파일로 관리하는 것은 프로젝트 설계 선택이다. RDF 파일 물리 분할이 논리 의미를 자동 결정하지 않는다. 출처: https://arxiv.org/abs/1201.4089 ; https://www.w3.org/TR/owl2-syntax/ ; https://www.w3.org/TR/shacl/#shapes .

### 1.2 OWL 추론과 무결성 검사는 왜 동일하지 않은가

[확립] OWL의 열린 세계에서는 부재한 진술이 반드시 거짓인 것은 아니다. OWL 개체명은 일반적으로 서로 다른 대상을 가리킨다고 가정되지 않는다. OWL 2 Primer의 3장과 4장 및 Motik 등(2009)의 구분을 참조한다. https://www.w3.org/TR/owl2-primer/ ; https://doi.org/10.1016/j.websem.2009.02.001 .

예를 들어 $C=\mathrm{MeasuredClaim}$, $R=\mathrm{hasEvidence}$, $E=\mathrm{Evidence}$라 두고 TBox에서

$$C\sqsubseteq\exists R.E$$

를 선언하더라도 C(a)만 있는 그래프가 곧 OWL 비일관인 것은 아니다. 모델 안에 아직 이름 붙지 않은 증거 대상이 존재할 수 있기 때문이다. 하지만 공개 자료를 실제로 찾아갈 수 있어야 하는 연구 도서관에서는 SHACL의 sh:minCount 1로 명시적 링크 또는 승인된 폐쇄 그래프의 실제 값을 요구해야 한다. 또 기능 속성이나 OWL 최대 카디널리티 1은 두 IRI의 동일성을 함의할 수 있고, 구별되는 것으로 입증되면 비일관을 유발한다. SHACL sh:maxCount 1은 검사하는 경로의 서로 다른 RDF 값 노드 개수를 검사하므로 두 IRI를 별도 값으로 볼 수 있다. 따라서 원문 링크의 정체성과 물리적 버전의 구별은 자동 owl:sameAs 병합 이전에도 확인한다. 근거: https://www.w3.org/TR/owl2-direct-semantics/ ; https://www.w3.org/TR/owl2-primer/ ; https://www.w3.org/TR/shacl/#MinCountConstraintComponent ; https://www.w3.org/TR/shacl/#MaxCountConstraintComponent .

RDFS domain/range는 유효하지 않은 속성 사용을 거부하는 규칙이 아니다. 예컨대 R의 domain을 C로 정하면 R(a,b)로부터 C(a)가 함의될 수 있다. 그러므로 누락된 타입을 추론해 주는 편의와 명시적 타입 선언을 요구하는 출판 계약은 다르다. 근거: W3C RDFS 1.1, https://www.w3.org/TR/rdf-schema/#ch_domain ; https://www.w3.org/TR/rdf-schema/#ch_range .

[제안] 출판에서 의도한 상태가 불충분·미판정이면 자료 구조가 정상인 한 허용한다. 증거가 없음을 반드시 거짓으로 바꾸거나 출판을 막지 않는다. 단, 상태가 Established/Adopted 또는 Measured인데 필수 근거가 없으면 막는다. 상충된 주장 A와 not-A를 도서관에 인용하는 것은 허용하되 둘 모두 동일 상황·동일 버전의 확정 사실로 승격하는 것은 별도 계약으로 검토한다. 주장 노드와 직접적인 논리 공리를 구분하는 이유다. 근거: https://www.w3.org/TR/owl2-primer/ ; https://www.w3.org/TR/shacl/#OrConstraintComponent ; https://www.w3.org/TR/prov-o/ .

### 1.3 ingest 시점의 버전 및 검증 대상 그래프

[확립] RDF 데이터셋은 기본 그래프와 명명 그래프를 구분한다. OWL의 ontology IRI와 version IRI는 온톨로지 시리즈와 특정 버전을 식별하는 표준 수단이다(버전 IRI 자체는 OWL에서 필수가 아니지만, 이 연구에서는 업무 계약상 필수로 제안). RDF 1.1 Concepts, Richard Cyganiak, David Wood, Markus Lanthaler(편집), 2014, W3C Recommendation, https://www.w3.org/TR/rdf11-concepts/#section-dataset ; OWL 2 Syntax §3.1–3.4, https://www.w3.org/TR/owl2-syntax/#Ontology_IRI_and_Version_IRI .

[제안] 다음의 고정 입력이 없으면 정상 출판을 중지하고 staging/quarantine에 원본을 저장한다. 이미 출판한 이전 버전은 새 스키마가 들어왔다고 덮어쓰지 않는다.

| ingest 명세 항목 | 제안 내용 | 실패 처리 |
|---|---|---|
| dataSnapshot | 후보 named graph IRI, 원본 파일 식별자 및 바이트 해시, ingest 시각 | 없으면 격리 |
| ontologyIRI / versionIRI | 해당 ingest에서 사용 가능한 TBox·RBox 버전, 승인된 imports 목록 및 해시 | 불명/불일치 격리 |
| shapeVersion | Shapes graph IRI, Git commit/hash, 규칙 ID 목록 | 불명/변조 격리 |
| dependencySnapshot | 허용된 다른 그래프·출처 레지스트리·단위 사전의 고정 버전 | 누락을 추론으로 은폐하지 않음 |
| entailmentProfile | none, RDFS, OWL-RL, both, 또는 별도 사전 물질화 계약 | 미지원이면 실패 |
| validatorProfile | 엔진 버전, rdflib/owlrl 버전, 옵션, 지원 기능, 리소스 한도 | 재현 불가능 상태 격리 |
| publicationStatus | draft, reviewed, published, superseded 등의 허용 전이 | 무단 상태 전이 차단 |
| validationReport | 검증 보고서 ID, 실행 시각, 원본/폐쇄 그래프 해시·건수, verdict | report 누락/실행 실패는 통과 아님 |

근거: OWL 버전 및 imports https://www.w3.org/TR/owl2-syntax/ ; RDF 그래프 경계 https://www.w3.org/TR/rdf11-concepts/ ; PROV-O (Timothy Lebo, Satya Sahoo, Deborah McGuinness 편집, 2013 W3C Recommendation) https://www.w3.org/TR/prov-o/ ; SHACL §3 https://www.w3.org/TR/shacl/#validation .

닫힌 범위의 수학적 표현(제안):

$$G_0=A_v\cup D_v,\qquad G_e=\operatorname{Cl}_e(G_0\cup T_v\cup R_v),\qquad \operatorname{Publish}(v)=\operatorname{ManifestOK}\land\operatorname{SchemaOK}\land\operatorname{RawOK}\land\operatorname{SemanticOK}\land\operatorname{ApplicationOK}.$$

$A_v$: 버전 v의 원본 ABox, $D_v$: 승인된 참조 그래프·사전의 고정 스냅샷, $T_v,R_v$: 해당 버전의 공리 집합, $e$: 명시된 entailment regime, $\operatorname{Cl}_e$: 명시된 추론 프로파일에 의해 제공되는 검사 뷰(유한 구현이 가능한 범위에서), $G_0$: 주장 보존 검사 뷰, $G_e$: 의미적 검사 뷰. 모두 RDF 트리플 집합이며 크기는 트리플 수로 기록한다. RawOK는 명시적 데이터 계약, SemanticOK는 규범적으로 허용한 의미적 계약, SchemaOK는 스키마 문법·프로파일·일관성 검사, ApplicationOK는 상태 전이/파일 해시/독립 판정 등 업무 제약이다. 각 항은 참·거짓 판정이다. 시간 초과나 예외는 unknown/error로 별도 기록하고 최종 허용에는 false로 처리한다.

원본 명명 그래프와 의존 그래프를 합칠 때 다른 버전의 데이터를 무조건 UNION하지 않는다. 서로 다른 버전의 claim/source/decision이 합쳐져 필수 카디널리티가 거짓 양성·음성을 만들 수 있으므로 현재 그래프, 허용 참조 그래프, schema graph, entailment view를 명시한다. 동일 원문을 마이그레이션하려면 이전 판정을 보존하고 새 버전의 검사 보고서를 생성한다. 근거: https://www.w3.org/TR/rdf11-concepts/#section-dataset ; https://www.w3.org/TR/shacl/#data-graph ; https://www.w3.org/TR/owl2-syntax/#Ontology_IRI_and_Version_IRI .

### 1.4 entailment regime의 선택

[확립] SHACL 2017 §1.5는 전체 RDFS 추론을 필수로 요구하지 않는다. 단, sh:targetClass와 sh:class 등에서 정의된 SHACL 인스턴스는 rdfs:subClassOf 경로를 고려하므로 'none'도 단순 문자열 동일성 검사라는 뜻이 아니다. Shapes graph의 sh:entailment 요구를 지원하지 못하면 규범상 failure가 필요하다. 지원한다면 데이터 질의는 요구된 함의를 제공해야 한다. SHACL Core와 SHACL-SPARQL 지원도 구분된다. 출처: https://www.w3.org/TR/shacl/#shacl-rdfs ; https://www.w3.org/TR/shacl/#targetClass ; https://www.w3.org/TR/shacl/#ClassConstraintComponent ; Birte Glimm, Chimezie Ogbuji(편집), 2013, W3C Recommendation, SPARQL 1.1 Entailment Regimes, https://www.w3.org/TR/sparql11-entailment/ .

| 검사 모드 | 제안 용도 | 주의 |
|---|---|---|
| asserted / none | 필수 명시값, 식별자, 원본 링크, 스키마 버전, 단위, 직접 선행 버전 | 클래스·경로의 SHACL 정의된 동작은 여전히 적용; 명시 타입 여부는 별도 sh:hasValue 또는 원본 검사 |
| RDFS | 상위 클래스·상위 속성 등 업무상 인정한 파생 | domain/range에 따른 타입 보충이 원본 누락을 감출 수 있음 |
| OWL-RL | 승인된 RL 규칙, 관계 체인·동일성 등의 파생을 계약상 필요할 때 | OWL DL 전체 reasoner가 아님; sameAs, 파생 값의 증폭, 카디널리티 변동 |
| both | pySHACL의 명시 옵션으로 비교 실험 | 기본 생산값으로 자동 채택 금지 |
| 사전 물질화 | 고정 TBox/RBox 버전과 데이터의 폐쇄를 별도 생성·검증·캐시 | 원본과 추론 근거 구분, 무효화 및 원래와 동일한 판정 입증 |
| OWL DL reasoner 별도 | 스키마 일관성, 만족가능성 검토 | SHACL의 유한 값·닫힌 세계 검사 대체 아님 |

OWL RL은 제한된 구문 및 규칙 기반 추론을 위한 프로파일이다. W3C OWL 2 Profiles, Boris Motik 등 편집, 2012, https://www.w3.org/TR/owl2-profiles/#OWL_2_RL ; pySHACL 모드 https://github.com/RDFLib/pySHACL ; 실제 사례 비교 Jin Ke 등(2024) https://www.vldb.org/pvldb/vol17/p3589-acosta.pdf .

[논쟁/미확립] 전체 OWL 열린 세계의 익명 개체·존재 제한을 SHACL의 닫힌 검증 의미와 어떻게 통합할지는 하나의 표준 물질화 알고리즘으로 확정된 문제가 아니다. Anouk Oudshoorn, Magdalena Ortiz, Mantas Šimkus, 2026, Artificial Intelligence 352, 104483, SHACL Validation in the Presence of Ontologies: Semantics and Rewriting Techniques, https://doi.org/10.1016/j.artint.2026.104483 ; 저자 원고 https://arxiv.org/abs/2507.12286 . 이 연구는 Horn-ALCHIQ 및 core universal model 기반 의미론과 재작성의 계산 복잡도를 분석하고 일부 간단한 온톨로지에서도 ExpTime-complete, 데이터 복잡도 PTime-complete 결과를 제시한다. 특정 형식화의 결과이지 모든 SHACL Core 실행 시간에 대한 하한이나 초 단위 SLA가 아니다. 본 프로젝트의 초기 운영은 제한된 비재귀 shape와 고정 entailment를 택한다. 전체 OWL+SHACL의 보편 상호운용성 보증: **not found**.

## 2. 어떤 제약을 실제로 강제할 것인가

### 2.1 SHACL Core의 정의와 수식

[확립] focus node f, shape s, 경로 p를 둔다. $F_s(G)$는 검사 대상 노드 집합이다. $V_p(f,G)=\{x\mid f\xrightarrow{p}_G x\}$는 p를 따라 도달하는 서로 다른 RDF 값 노드 집합이다. $n_p(f)=|V_p(f,G)|$는 무차원 개수(단위: 노드 수). 중복 트리플은 RDF 집합에 중복 저장되는 두 값으로 세지 않으며, 여러 경로를 통해 같은 값에 도달해도 값 노드는 집합으로 판단한다. 제약의 의미는 W3C SHACL §2.3.1, §4에 따른다. https://www.w3.org/TR/shacl/#property-paths ; https://www.w3.org/TR/shacl/#core-components ; https://www.w3.org/TR/rdf11-concepts/#section-rdf-graph .

| 제약 | 수식/조건 | 실무 적용 | 출처 |
|---|---|---|---|
| sh:minCount m | $n_p(f)\ge m$ | 최소 하나의 원문 참조 | https://www.w3.org/TR/shacl/#MinCountConstraintComponent |
| sh:maxCount M | $n_p(f)\le M$ | 하나의 결정 버전 ID, 복수 상충 값 금지 | https://www.w3.org/TR/shacl/#MaxCountConstraintComponent |
| min/max 동시 | $m\le n_p(f)\le M$ | 정확히 하나라면 m=M=1; 선택이면 m=0 또는 생략 | https://www.w3.org/TR/shacl/#core-components |
| sh:datatype d | $\forall x\in V_p: \mathrm{Literal}(x)\land\mathrm{datatype}(x)=d\land\mathrm{LexValid}_d(x)$ (LexValid는 지원되는 XSD 타입의 ill-typed 검사 조건에 맞춤) | decimal, integer, dateTime, langString 등. 문자열 '30'을 숫자로 자동 통과시키지 않음 | https://www.w3.org/TR/shacl/#DatatypeConstraintComponent |
| sh:nodeKind / sh:class | 값 노드의 RDF 유형/SHACL 인스턴스 검사 | 링크는 IRI, target은 Evidence/DecisionVersion | https://www.w3.org/TR/shacl/#NodeKindConstraintComponent ; https://www.w3.org/TR/shacl/#ClassConstraintComponent |
| sh:in / sh:hasValue | $V_p\subseteq A$ 또는 $a\in V_p$ | 허용된 상태/단위, 필수 명시 값 | https://www.w3.org/TR/shacl/#InConstraintComponent ; https://www.w3.org/TR/shacl/#HasValueConstraintComponent |
| sh:node | 모든 값이 지정된 노드 shape를 만족 | 링크 대상이 출처를 가진 증거 레코드인지 검사 | https://www.w3.org/TR/shacl/#NodeConstraintComponent |
| sh:qualifiedMinCount / MaxCount | $m_q\le |\{x\in V_p:x\text{ conforms to }q\}|\le M_q$ (disjoint 옵션에 따른 집합 조정) | 독립 판정된 증거 또는 승인 증거 수 | https://www.w3.org/TR/shacl/#QualifiedValueShapeConstraintComponent |
| sh:equals / disjoint | 값 집합의 동일/서로소 | 상충하는 값 집합, 동일 정규 식별자 검사 | https://www.w3.org/TR/shacl/#EqualsConstraintComponent ; https://www.w3.org/TR/shacl/#DisjointConstraintComponent |
| sh:lessThan / lessThanOrEquals | 한 경로의 각 값이 비교 경로의 각 값보다 작거나 이하 | 시작·종료 시간, 범위 하한·상한 | https://www.w3.org/TR/shacl/#LessThanConstraintComponent ; https://www.w3.org/TR/shacl/#LessThanOrEqualsConstraintComponent |
| sh:languageIn / uniqueLang | 언어 범위 일치, 비어 있지 않은 동일 언어 태그의 중복 방지 | 한·영 선호 명칭, 언어 태그 중복 | https://www.w3.org/TR/shacl/#LanguageInConstraintComponent ; https://www.w3.org/TR/shacl/#UniqueLangConstraintComponent |
| sh:and / or / xone / not | 조건의 교집합/합집합/정확히 한 가지/부정 | 상태별 제약, 명시적 대안 | https://www.w3.org/TR/shacl/#logical-components |
| sh:closed / ignoredProperties | 명시 허용 술어 집합 외 트리플 차단 | 폐쇄된 작은 제어 레코드에 한정 | https://www.w3.org/TR/shacl/#ClosedConstraintComponent |

여기서 $m,M,m_q,M_q$는 음이 아닌 정수, $A$는 허용 RDF 값 집합, $d$는 데이터형 IRI, $a$는 필수 RDF 값, $q$는 qualified shape다. 단위는 모두 노드/값의 개수 또는 불리언이다. 중요한 경계: datatype, class, nodeKind 등 모든 값에 대한 조건은 값이 없으면 공허하게 만족할 수 있다. 필수 여부는 minCount로 별도로 적는다. maxCount가 없는 복수 보고서와 증거는 금지하지 않는다. RDF value node 동일성과 수치 동등성(예: 변환된 초/분) 또는 OWL 개체 동일성은 구분한다. 근거: https://www.w3.org/TR/shacl/#core-components .

SHACL path는 단순 술어뿐 아니라 시퀀스, 역방향, 대안, 0회 이상, 1회 이상, 0/1회를 표현한다. 예: sh:path ex:hasEvidence; sh:path (ex:hasEvidence ex:source); sh:path [sh:inversePath ex:hasDecision]; sh:path [sh:alternativePath (ex:oldTerm ex:currentTerm)]; sh:path [sh:oneOrMorePath ex:supersedes]. 도달가능성과 술어 자체의 존재는 별개다. 예를 들어 시퀀스 경로 끝에 source가 하나 이상 있어도 모든 Evidence 노드가 source를 가진다는 뜻이 아니다. 각 중간 노드 shape도 검사한다. 0회 이상 경로에는 자기 자신이 포함되므로 순환 검사는 1회 이상 경로로 별도 수행한다. 출처: https://www.w3.org/TR/shacl/#property-paths ; W3C SPARQL 1.1 Query https://www.w3.org/TR/sparql11-query/#propertypaths .

### 2.2 도메인별 제약 명세

아래는 본 프로젝트에 제안하는 초기 constraint registry다. 개수의 1·0 및 상태 값은 도메인 계약 제안이다. 새 언어, 추가 보고서, 예외 상태의 확장이 허용되어야 하며 이 수치가 W3C가 정한 도메인 요구라는 뜻은 아니다.

| ID | 대상 및 강제 규칙 | 예외·비강제 영역 | 근거 URL |
|---|---|---|---|
| C01 | PublishedReport: 보고서 ID·버전 ID·원문 source 최소 1, 작성/ingest provenance | 질문당 보고서 개수 상한 없음; DOI는 없는 문서도 존재할 수 있어 선택 | https://www.w3.org/TR/shacl/#core-components ; https://www.w3.org/TR/prov-o/ |
| C02 | DecisionVersion: stable decision ID, version IRI, graph snapshot, 상태 각각 1, 선행 링크 대상 실재 | 첫 버전 predecessor 0 허용; 병합 버전은 명시 정책으로 복수 허용 | https://www.w3.org/TR/owl2-syntax/#Ontology_IRI_and_Version_IRI ; https://www.w3.org/TR/prov-o/ |
| C03 | Evidence: 유형, source IRI, 해당 버전의 위치(페이지·절·행·표·실험 ID 중 알맞은 것), 근거 방향 | 원문 링크를 포함하더라도 진실성은 독립 판정 | https://www.w3.org/TR/prov-o/ ; https://aclanthology.org/N18-1074/ |
| C04 | Claim: 상태 정확히 1. Established/Measured/Adopted에서 필수 Evidence 링크; Unresolved는 근거 0 허용 | 근거 없는 주장도 상태와 이유를 명시해 미해결로 보존; 반박 근거 동시 저장 가능 | https://www.w3.org/TR/shacl/#OrConstraintComponent ; https://aclanthology.org/N18-1074/ |
| C05 | Measurement: 값, 단위(무차원은 명시 코드), quantity kind, 대상, 관측 조건/출처; 수치 유효성, 허용 단위 | 동일 차원의 합법적 단위 허용; 변환은 명시 정책·원본 보존 | https://qudt.org/ ; https://www.w3.org/TR/vocab-ssn/ ; https://www.w3.org/TR/shacl/#DatatypeConstraintComponent |
| C06 | ConditionalRule: 조건·결론·대상 버전·유효 범위 참조, 비정상 범위 순서 차단 | 근거가 부족한 규칙은 proposed/unresolved; 조건부를 무조건 사실로 변환 금지 | https://www.w3.org/TR/shacl/#logical-components ; https://www.w3.org/TR/prov-o/ |
| C07 | Term/Concept: IRI, 개념 체계 및 버전, 선호 레이블의 언어별 중복 금지, 과거 명칭·alias 연결 | 한·영 번역이 모두 필요하다고 명시한 출판 상태에서만 각 언어 최소 1; 그 외 선택 | https://www.w3.org/TR/skos-reference/#labels ; https://www.w3.org/TR/shacl/#UniqueLangConstraintComponent |
| C08 | Query–DocumentJudgment: query 버전·문서 버전·판정자/판정 출처·관련성 코드, 중복키 통제 | unjudged는 irrelevant와 분리, 동일 쌍의 독립 복수 판정 허용 | https://trec.nist.gov/data/reljudge_eng.html ; https://www.w3.org/TR/prov-o/ |
| C09 | Claim–EvidenceJudgment: 주장 및 근거 버전, supports/refutes/insufficient 등 구별, 근거 위치, 판정자 | 근거 부족과 반박은 다름. 동일 주장에 복수 독립 판정 허용 | https://aclanthology.org/N18-1074/ ; https://www.w3.org/TR/prov-o/ |
| C10 | 직접 참조의 referent 존재, 허용된 버전, 금지된 자기 참조/순환 | 모든 도메인 관계에 DAG 강제하지 않음; 직접 supersedes/인과 실행 이력 등 선정한 관계에 한정 | https://www.w3.org/TR/shacl/#sparql-constraints ; https://www.w3.org/TR/sparql11-query/#propertypaths |
| C11 | 값이 들어온 선택 필드도 타입/언어/단위 맞는지 검사. 알려진 확장 속성 허용 | 별도 제어 레코드에 한해 closed shape 사용 | https://www.w3.org/TR/shacl/#ClosedConstraintComponent |
| C12 | published graph의 승인된 상태 전이, 검증 보고서, ontology/shape 버전, 원본 해시 | 원문 수정 금지 대신 새 버전 생성; 초안 격리와 역사적 판정 보존 | https://www.w3.org/TR/owl2-syntax/ ; https://www.w3.org/TR/prov-o/ |
| C13 | 샘플 분할·시드·평가 데이터 버전과 판정 provenance | 검색·근거 판정 그 자체는 SHACL이 만들어내지 않음 | https://trec.nist.gov/data/reljudge_eng.html ; https://aclanthology.org/N18-1074/ |

[확립/제안 구별] SKOS Reference (Alistair Miles, Sean Bechhofer 편집, 2009 W3C Recommendation)는 prefLabel의 언어별 유일성 및 altLabel 등 의미를 규정한다. 그 제약과 달리 보고서마다 ko/en 두 번역을 강제로 요구하는 정책은 별도 사업 결정이다. 단순 유사명에 owl:sameAs를 무조건 부여하지 말고 역사적 명칭 및 개념 매핑을 관리한다. https://www.w3.org/TR/skos-reference/#labels ; https://www.w3.org/TR/skos-reference/#mapping ; https://www.w3.org/TR/owl2-primer/ .

QUDT는 측정 단위, quantity kind, dimension을 표현하는 공개 사전/온톨로지다. SOSA/SSN은 관측 대상, 속성, 절차·결과 등을 표현한다. 그 자체가 측정의 물리적 정확도를 검증하지는 않는다. 출처: https://qudt.org/ ; Maxime Lefrançois 등 W3C/OGC SSN 편집진의 Semantic Sensor Network Ontology, https://www.w3.org/TR/vocab-ssn/ . 예로 duration의 단위는 초 또는 분을 허용하지만 kg은 차원 불일치다. 선형 변환의 제안 계약은 $x_{\mathrm{ref}}=a_u x_u+b_u$로 기록한다. $x_u$는 입력 단위 u의 수치, $x_{\mathrm{ref}}$는 정규 단위 수치, $a_u$는 단위 변환 배율(정규 단위/입력 단위), $b_u$는 정규 단위의 오프셋. 차원 비교만으로 시간과 무차원 count 등의 업무 의미가 모두 정해지지는 않으므로 quantity kind 및 조건도 대조한다. 변환계수는 고정된 단위 사전에서 읽으며 유효 범위가 다른 비선형 변환에는 이 식을 일반화하지 않는다. 실제 시뮬레이션의 단위 레지스트리와 변환 허용 목록은 **not found**.

### 2.3 고아 링크, 버전 순환, 조건부 규칙과 target 누락

[제안] IRI 형태만 정상이라고 참조 무결성이 증명된 것은 아니다. 값에 sh:class와 sh:node를 결합하고 참조된 노드가 승인된 의존 그래프의 버전별 레지스트리에 실재하는지 검사한다. 단순 range 추론으로 ex:Evidence 타입만 생성될 수 있으므로 원본 증거 대상의 존재와 필수 source는 원본 뷰에서 검사한다. 외부 원문 URL은 연결 가능성 또는 해시/페이지 스냅샷을 별도 검사한다. 접근 실패를 사실 오류로 단정하지 말고 unavailable로 분류한다. 출처: https://www.w3.org/TR/shacl/#NodeConstraintComponent ; https://www.w3.org/TR/shacl/#ClassConstraintComponent ; https://www.w3.org/TR/prov-o/ .

targetClass만 쓰면 악성/오류로 rdf:type이 삭제된 개체를 놓칠 수 있다. ingest manifest에서 검사 대상 ID를 가져와 sh:targetNode 또는 별도 coverage 점검을 수행하고, 업무 식별 속성에 대한 sh:targetSubjectsOf를 추가한다. 오타로 필수 술어가 모두 사라진 경우까지 막으려면 manifest에 포함된 대상과 실제 F 집합의 대조가 필수다. 예시 sh:targetSubjectsOf는 대상 속성이 특정 유형에만 쓰인다는 가정에서 안전하며 일반 공용 속성에는 무차별 적용하면 오탐이 생긴다. 출처: https://www.w3.org/TR/shacl/#targets .

직접 supersedes의 순환을 금지하는 제안 SPARQL 제약(해당 predicate가 직접 버전 이력이라는 계약에 한정):

~~~turtle
@prefix ex: <https://example.org/x055/> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
ex:VersionCycleShape a sh:NodeShape ;
    sh:targetClass ex:DecisionVersion ;
    sh:targetSubjectsOf ex:supersedes ;
    sh:sparql [
        sh:message "Direct version history must not contain a cycle" ;
        sh:select """
          PREFIX ex: <https://example.org/x055/>
          SELECT $this WHERE { $this ex:supersedes+ $this . }
        """
    ] .
~~~

이 규칙은 원본 버전 그래프에 적용한다. 일반 의미 관계에 일괄 적용하거나 전이적으로 파생된 관계에 대해 직접 선행 수를 세지 않는다. 출처: https://www.w3.org/TR/shacl/#sparql-constraints ; https://www.w3.org/TR/sparql11-query/#propertypaths .

상태별 예제는 sh:or로 표현할 수 있다. 아래 계약에서 주장 상태는 정확히 하나이며, 미해결은 evidence 누락 허용, established는 최소 하나 요구한다. 기타 상태는 실제 레지스트리에 맞추어 확장해야 한다.

~~~turtle
@prefix ex: <https://example.org/x055/> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
ex:ClaimShape a sh:NodeShape ;
    sh:targetClass ex:Claim ;
    sh:targetSubjectsOf ex:claimStatus ;
    sh:property [ sh:path ex:claimStatus ; sh:minCount 1 ;
                  sh:maxCount 1 ; sh:in (ex:Unresolved ex:Established) ] ;
    sh:or (
      [ sh:property [ sh:path ex:claimStatus ; sh:hasValue ex:Unresolved ] ]
      [ sh:property [ sh:path ex:claimStatus ; sh:hasValue ex:Established ] ;
        sh:property [ sh:path ex:evidence ; sh:minCount 1 ] ]
    ) .
~~~

sh:or 분기에서 미해결이라고 해서 잘못된 Evidence 링크가 허용되는 것은 아니다. 공통 Evidence 링크 검사는 분기 밖에서 별도로 적용한다. 반대로 established에 근거 링크가 하나 있다고 과학적 확립이 자동 판정되지는 않는다. 출처: https://www.w3.org/TR/shacl/#OrConstraintComponent ; https://www.w3.org/TR/shacl/#HasValueConstraintComponent .

[제안] SHACL 문법이 정상이라도 동일 target/path에 minCount 2와 maxCount 1이 동시에 부여된 정책은 만족 불가능하다. meta-SHACL은 문법/형태 검증에 사용하되 shape 전체의 업무적 만족가능성을 자동 보증한다고 간주하지 않는다. 단순 제약 충돌의 경우 $L=\max_i m_i$, $U=\min_j M_j$로 두고 $L>U$면 스키마 출판을 차단한다(동일 conjunctive target, path, regime, count 대상의 경우). $m_i,M_j$는 각 최소·최대 개수, L/U는 유효 하한/상한. 논리 분기나 qualified count의 경우 이 단순식만으로 판단하지 않고 정상 witness fixture를 둔다. SHACL 2017에서 재귀 shape 검증 의미는 표준으로 정의되지 않은 부분이 있으므로 재귀 shape 채택은 별도 지원 계약을 요구한다. 근거: https://www.w3.org/TR/shacl/#shapes-graph ; https://www.w3.org/TR/shacl/#recursive-shapes ; https://www.w3.org/TR/shacl/#MinCountConstraintComponent ; https://www.w3.org/TR/shacl/#MaxCountConstraintComponent .

## 3. 정답과 지표: 위반 검출과 검색 품질을 분리

### 3.1 위반 precision, recall 및 합격 지표

[확립] Christopher D. Manning, Prabhakar Raghavan, Hinrich Schütze, 2008, Cambridge University Press, Introduction to Information Retrieval, §8.3, https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html 의 집합 precision/recall/F-measure를 위반 검출에 적용한다. SHACL 자체는 평가용 정답 집합을 제공하는 알고리즘이 아니며 검사 결과는 focusNode/resultPath/sourceShape/sourceConstraintComponent/severity 및 해당 시 value 등의 구조로 표현된다. https://www.w3.org/TR/shacl/#validation-report .

[제안] 각 fixture i와 검사 모드 e, schema v에 대해 독립적으로 고정한 위반의 집합 $Y_{i,e,v}$, 실제 검증기가 반환한 정규화 집합 $\hat Y_{i,e,v}$를 비교한다. 단위는 위반 key 수. 키는 다음으로 정한다.

- fixture ID, 데이터/shape 버전, 검사 모드, focus node stable ID, 업무 rule ID(또는 source shape와 component), 경로, 필요 시 문제 값 stable ID.
- 카디널리티는 focus/path/rule 단위로 한 건. 값별 datatype/unit 위반은 규칙에 따라 값별로 센다. 중첩 sh:node 결과는 합의한 top-level/상세 규칙 매핑으로 정규화한다.
- blank node ID, 메시지 번역, 보고서 순서로 동일성을 판단하지 않는다. 엔진별 반복·sameAs 중복은 정규화한 것과 원시 건수를 각각 보존한다.
- 시스템 오류·시간 초과는 별도 상태로 저장하며 empty report로 바꾸지 않는다.

$$TP=\sum_i|Y_i\cap\hat Y_i|,\quad FP=\sum_i|\hat Y_i\setminus Y_i|,\quad FN=\sum_i|Y_i\setminus\hat Y_i|.$$

$$P_v=\frac{TP}{TP+FP},\qquad R_v=\frac{TP}{TP+FN},\qquad F_1=\frac{2P_vR_v}{P_v+R_v}=\frac{2TP}{2TP+FP+FN}.$$

$TP$: 실제 위반을 올바르게 검출한 key 수, $FP$: 정상임에도 보고된 위반 key 수, $FN$: 놓친 위반 key 수. $P_v,R_v,F_1$은 무차원 0–1 또는 ×100%로 표현한다. precision 분모는 보고된 위반, recall 분모는 독립 정답 위반이다. 분모가 0이면 N/A로 기록하고 별도 정상 대조 통과율을 보고한다(0이나 1로 임의 대치하지 않음). 집합의 거대 크기가 정상 사례까지 대표하지 못하므로 규칙별/심각도별 micro 및 macro 수치를 제시한다. macro는 정의 가능한 규칙별 점수의 산술 평균, 제외 규칙 수 별도 보고.

그래프 단위는 실제 malformed/정상 판정에 따라 $TP_g,FP_g,FN_g,TN_g$를 정의한다(검증 오류/시간 초과는 별도 error; 출판 차단 집계에서는 block으로 취급).

$$\mathrm{FalseAcceptRate}=\frac{FN_g}{TP_g+FN_g},\quad \mathrm{FalseBlockRate}=\frac{FP_g}{TN_g+FP_g},\quad A_{valid}=\frac{TN_g}{TN_g+FP_g}.$$

양성은 규칙 위반으로 정의한다. 분모는 각각 실제 위반 그래프 수, 실제 정상 그래프 수, 실제 정상 그래프 수다. 시간 초과를 누락시키면 지표가 부풀려질 수 있으므로 실행 성공률과 실제 출판 차단의 false block을 별도 공개한다.

$$C_{suite}=\frac{N_{\mathrm{full\ passed}}}{N_{\mathrm{required}}},\quad
C_{rule}=\frac{|\{r:\text{적어도 1개 양성 및 1개 정상 시험으로 평가됨}\}|}{|\{r:\text{출판 계약 필수 규칙}\}|},\quad
C_{target}=\frac{|F_{\mathrm{checked}}\cap F_{\mathrm{expected}}|}{|F_{\mathrm{expected}}|}.$$

$C_{suite}$: 전체 요구 시험 대비 완전 적합 시험 비율(일부 적합은 따로), $C_{rule}$: 검사된 업무 규칙 범위, $C_{target}$: 명세상 대상 대비 실제 검사 대상 비율. 필수 대상이 비어야 하는 시험은 별도 정상 대조. W3C 시험의 부분 적합과 완전 적합의 근거: https://w3c.github.io/data-shapes/data-shapes-test-suite/ . 위반 precision/recall의 개념적 근거: https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html . 위의 추가 지표는 본 연구의 판정 계약 제안이다.

예시(가상 수치): 정답 위반 20개, 반환 21개, 교집합 19개라면 TP=19, FP=2, FN=1, P=19/21≈90.48%, R=19/20=95%, F1=38/41≈92.68%. 이는 계산 예시이지 pySHACL의 실측 성능이 아니다.

### 3.2 독립 검색·근거 평가 데이터

NIST TREC는 검색 질의의 관련성 판정(qrels)을 검색 실험에 이용하고 corpus와 qrels 일치를 요구한다. https://trec.nist.gov/data/reljudge_eng.html . James Thorne, Andreas Vlachos, Christos Christodoulopoulos, Arpit Mittal, 2018, NAACL-HLT, pp.809–819, FEVER: A Large-scale Dataset for Fact Extraction and VERification, https://aclanthology.org/N18-1074/ ; 공개 데이터 https://fever.ai/dataset/fever.html . FEVER는 185,445개 주장과 supported/refuted/not enough info 판정, 전자의 두 범주에 대한 증거 위치를 공개한다. 이것은 텍스트 사실 확인 연구의 데이터 구조 선례이며 이 프로젝트의 도메인 정확도 수치는 아니다.

[제안] 독립 평가에는 두 표를 분리한다. 검색 결과의 relevance와 특정 주장을 뒷받침하거나 반박하는 evidence relation은 다르다. 한 보고서가 질문에는 관련 있지만 해당 수치 주장에는 근거가 아닐 수 있다.

| 독립 정답표 | 복합 키와 레이블 | 판정 계약 |
|---|---|---|
| qrels | queryId, queryVersion, docId, docVersion, assessorId | relevant/not relevant 또는 사전 정의한 graded relevance; unjudged 별도 |
| claimEvidenceGold | claimId/version, evidenceId/sourceVersion, spanId, assessorId | supports/refutes/insufficient/context-only; 조건 충족 여부와 근거 위치 |
| violationGold | fixtureId, schemaVersion, regime, focusId, ruleId, path, value | SHACL 출판 위반 여부, 정상 대조 기대 결과 |

질문·주장 버전 단위로 train/dev/test를 분리하고, 동일 사건/동일 원문·번역쌍의 leakage를 차단한다. 판정자는 검증기/검색기 출력과 독립적으로 원문을 보며, 복수 판정이 불일치하면 adjudication 기록을 남긴다. 판단 불능 및 아직 판정하지 않음은 별개다. 검색·근거 골드는 자동으로 파생한 그래프의 답을 그대로 복사하지 않는다.

검색 성능은 $P@k=|D_k\cap D^+|/k$, $R@k=|D_k\cap D^+|/|D^+|$ (충분한 수의 결과를 반환하는 계약, $D_k$는 상위 k 문서, $D^+$는 해당 질의의 독립 관련 문서 집합; 분모는 각각 k 및 관련 문서 수)로 따로 측정한다. 판정 누락에 대한 처리 규칙을 사전 등록하며 평가 자료가 미완결이면 recall 분모의 한계를 표시한다. 근거 검색은 독립 적합 증거 집합에 동일 개념을 적용하되 주장 방향과 조건 적합성 및 출처 위치를 별도 판정한다. 출처: Manning 등 https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html ; NIST https://trec.nist.gov/data/reljudge_eng.html ; FEVER https://aclanthology.org/N18-1074/ .

본 프로젝트의 독립 한국어·영어 query–document 및 claim–evidence 정답표와 실제 평가 수치: **not found**. SHACL 통과율을 검색 품질이나 사실성 점수로 사용하지 않는다.

## 4. 공개 적합성 및 추론 성능의 실증 근거

### 4.1 W3C SHACL Test Suite and Implementation Report

W3C 구현 보고서의 공개 표 및 시험 날짜를 직접 확인했다. 전체 121개 표에 대한 과거 제출 결과다. 시험 manifest는 dataGraph, shapesGraph, 기대 결과 및 상태를 지정하고, EARL 보고서로 구현의 결과를 제출한다. 완전 적합은 기대 보고서와의 비교를 요구하고, 부분 적합은 conformance boolean 일치에 제한된다. 출처: https://w3c.github.io/data-shapes/data-shapes-test-suite/ .

| 구현 | 공개 시험 결과 갱신일 | 완전 통과/전체 표시 | 보고서 표시 % |
|---|---|---:|---:|
| Corese | 2017-05-04 | 98/121 | 81% |
| dotNetRDF | 2019-07-01 | 121/121 | 100% |
| Netage | 2017-05-23 | 100/121 | 83% |
| pySHACL | 2018-09-24 | 119/121 | 99% |
| RDFUnit | 2017-10-18 | 82/121 | 68% |
| shaclex | 2018-08-11 | 98/121 | 81% |
| TopBraid | 2017-10-24 | 121/121 | 100% |

출처(표 전체): https://w3c.github.io/data-shapes/data-shapes-test-suite/ . pySHACL 119/121=98.35% 산술값과 표의 99% 표시에는 반올림 방식 등 차이가 있다. 원표 수치와 직접 계산을 구분한다. 이는 당시 제출한 표준 시험 결과이며 현재 각 라이브러리 버전의 합격률이 아니다. 아래 두 과거 pySHACL failed 사례를 운영 회귀 시험에 포함한다.

| 공개 case | 2018년 pySHACL 표의 상태 | 관련성 |
|---|---|---|
| core/property/datatype-ill-formed | failed | 잘못된 lexical form의 검사 |
| sparql/pre-binding/shapesGraph-001 | failed | SPARQL pre-binding 및 shapes graph 사용 |
| core/property/minCount-001 / maxCount-001 | passed | 누락/초과 값 |
| core/path/path-inverse-001 / path-sequence-duplicate-001 | passed | 역방향/경로 끝 값 집합 |
| core/property/qualifiedMinCountDisjoint-001 | passed | 분류별 값 개수 |
| core/property/uniqueLang-001 | passed | 언어 태그 중복 |

출처: https://w3c.github.io/data-shapes/data-shapes-test-suite/ . 시험 원본 https://github.com/w3c/data-shapes/tree/gh-pages/data-shapes-test-suite/tests ; 직접 파일 https://github.com/w3c/data-shapes/blob/gh-pages/data-shapes-test-suite/tests/core/property/datatype-ill-formed.ttl ; https://github.com/w3c/data-shapes/blob/gh-pages/data-shapes-test-suite/tests/sparql/pre-binding/shapesGraph-001.ttl ; https://github.com/w3c/data-shapes/blob/gh-pages/data-shapes-test-suite/tests/core/property/minCount-001.ttl ; https://github.com/w3c/data-shapes/blob/gh-pages/data-shapes-test-suite/tests/core/path/path-inverse-001.ttl . datatype 파일은 열었고 나머지 일부 개별 GitHub 페이지는 캐시 접근 실패했으나 보고서의 링크 및 결과 행은 확인했다. 최신 pySHACL 고정 릴리스에서 재실행한 121개 결과: **not found**. 이 보고서 작성 과정에서 전체 시험을 실행하지 않았다.

### 4.2 추론에 따른 결과 차이와 실행 시간 — Ke et al. (2024)

Jin Ke, Zenon Zacouris, Maribel Acosta, 2024, Proceedings of the VLDB Endowment 17(11):3589–3601, Efficient Validation of SHACL Shapes with Reasoning, https://doi.org/10.14778/3681954.3682023 ; 원문 PDF https://www.vldb.org/pvldb/vol17/p3589-acosta.pdf ; 코드 https://github.com/DE-TUM/Re-SHACL ; 공개 데이터 및 shapes https://zenodo.org/records/12806052 .

[실측] 이 연구는 합성 LUBM 및 DBpedia/Wikidata 부분 그래프에서 full closure와 target 중심 추론·동일 개체 병합을 비교한다. §5.1 및 표1의 실험 규모는 DBpedia DB50 534,696 triples, DB100 912,108, DB1000 3,382,528, Wikidata WDL 29,101,498, LUBM LKG 34,106,115 등이다. 실험 서버는 AMD EPYC 7713 듀얼 소켓, 128 cores, 1TB RAM, Python 3.8·Virtuoso 7.2 등이다. 논문 §5.1은 구성 수를 33으로 소개하는 한편 반복 설명에는 31로 적고 있어 그 차이를 임의로 보정하지 않는다. 일부 장기 사례는 1회만 실행했다. 출처: 같은 논문 §5.1, p.3596.

아래는 논문 표4의 위반 보고 수 중 대표 행을 그대로 대조한 것이다. 수는 모두 보고된 위반 건수이지 독립 TP/FN이 아니다. —는 결과 미제시/timeout이며 0건이 아니다.

| 데이터/shape | pySHACL 단순 | pySHACL RDFS | Re-SHACL RDFS | pySHACL OWL | Re-SHACL OWL |
|---|---:|---:|---:|---:|---:|
| LUBM SKG1 / Schema1 | 2,136 | 2,136 | 2,136 | 2,136 | 2,136 |
| LUBM SKG1 / Schema2 | 197,784 | 197,784 | 197,784 | 202,250 | 202,250 |
| DB50 / Shape30 | 27,392 | 31,421 | 28,547 | 871,381 | 30,019 |
| DB100 / Shape30 | 49,537 | 56,861 | 51,339 | 1,502,071 | 54,030 |
| DB1000 / Shape30 | 200,730 | 227,303 | 201,638 | — | 213,800 |

출처: https://www.vldb.org/pvldb/vol17/p3589-acosta.pdf (p.3599, Table 4, Fig.7). DB50에서는 추론이 누락 위반을 새로 드러내면서 일부 기존 위반을 제거했다. 저자들은 sameAs에 따른 중복 보고와 반사 관계에 의한 카디널리티 변화도 분석했다. DB1000의 target reasoning에서 병합 여부에 따라 116M에서 4.12M triples로 축소된 사례가 보고된다(§5.2); §5.5의 full OWL closure 비교는 175M 대 4.12M이다. 서로 다른 비교 조건이므로 같은 숫자로 바꾸지 않는다. §5.3에서는 pySHACL OWL의 DB1000 및 Wikidata timeout과 의미 표현력·shape 참조 구조에 따른 성능 차이를 보고한다. 출처: 같은 원문 pp.3596–3599.

[한계] 저자들의 정확성 논의는 연구의 특정 의미 계약 및 중복 제거 의미에 따른다. 모든 카디널리티 위반을 개체 병합 전후 동일하게 취급한다는 표준 보증으로 읽지 않는다. 원본 레코드 ID의 수가 업무적으로 중요하면 raw gate를 유지해야 한다. 독립 라벨로 판정된 이 연구의 모든 위반 precision/recall: **not found**. 본 도서관에 대한 처리 시간 예측: **not found**.

### 4.3 공개 추론 성능 비교 — Oudshoorn et al. (2026)

Anouk Oudshoorn, Piotr Gorczyca, Dörthe Arndt, 2026, Rewrite Once, Validate Anywhere: Producing OWL-Aware SHACL Constraints (Extended Version), arXiv:2608.14104, https://arxiv.org/abs/2608.14104 ; 코드 https://github.com/gorczyca/owl-aware-shacl . 본 보고서에서는 arXiv 공개 원문을 사용한다. 정식 학회 proceedings 서지의 독립 확인: **not found**.

[실측] §6 및 Table 1: 제한된 OWL EL-minus 공리, 15 난이도 × 100 = 1,500 합성 사례, 비순환 TBox, 대부분 비적합 사례, job 당 64 GB RAM, 사례당 총 1,200초 제한. 비교 pySHACL v0.30.1, Jena v4.10.0, TopBraid v1.4.3, Isaitb v1.10.0. 아래는 원문의 일부 행이며 평균은 각 단계의 원문 보고값이다.

| 접근 | 평균 rewrite/추론 시간 | 평균 validation 시간 | validator error | 성공/전체 |
|---|---:|---:|---:|---:|
| 재작성 + Jena | 2.53 s | 1.71 s | 0 | 1500/1500 |
| 재작성 + TopBraid | 2.53 s | 1.93 s | 0 | 1500/1500 |
| 재작성 + pySHACL | 2.53 s | 3.02 s | 892 | 608/1500 |
| pySHACL + OWL-RL | 일체형 | 38.3 s | 107 | 1393/1500 |
| pySHACL + OWL-RL+RDFS | 일체형 | 53.7 s | 107 | 1393/1500 |

출처: https://arxiv.org/abs/2608.14104 (§6, Table 1). 저자는 깊게 중첩된 재작성 shape의 pySHACL depth 제한을 지적한다. 고정 버전에서 발생한 결과를 이후 릴리스의 결함으로 단정하지 않는다. 두 추론 모드의 평균 시간 53.7/38.3≈1.40배는 논문 표의 산술 비교이며 보편 법칙이 아니다. 성공률은 주어진 사례를 성공적으로 해결한 비율이지 독립 정답 위반 recall이 아니다. 또한 어려운 합성 자료 대부분이 비적합이므로 이 결과만으로 정상 선택 필드의 오차단을 추정할 수 없다.

### 4.4 그래프 규모와 shape 네트워크 성능 — Trav-SHACL

Mónica Figuera, Philipp D. Rohde, Maria-Esther Vidal, 2021, The Web Conference 2021 (WWW), pp.3337–3348, Trav-SHACL: Efficiently Validating Networks of SHACL Constraints, https://doi.org/10.1145/3442381.3449877 ; 저자 공개 원문 https://arxiv.org/abs/2101.07136 ; 대학 서지 https://research.uni-hannover.de/en/publications/trav-shacl-efficiently-validating-networks-of-shacl-constraints/ .

[실측] 27개 testbed, 최대 약 34M triples에서 shape 순서 계획 및 query rewriting을 이용해 해당 비교 대상 대비 최대 28.93배 검증 시간 개선을 보고한다. 최대값은 분포 평균이나 모든 Core/SPARQL 제약의 처리 성능이 아니다. 해당 연구를 전체 OWL 추론 포함 성능의 증거로 사용하지 않는다. Ke 등(2024)의 §5.5는 일부 DBpedia/Wikidata shapes에 대해 Trav-SHACL이 필요한 제약을 모두 지원하지 않아 실행할 수 없었던 비교 한계도 기술한다. 출처: https://arxiv.org/abs/2101.07136 ; https://www.vldb.org/pvldb/vol17/p3589-acosta.pdf .

### 4.5 pySHACL 자체의 benchmark와 생산 그래프 전이 한계

pySHACL 개발자가 공개한 benchmark.py는 personexample fixture를 읽어 none/rdfs/owlrl/both 네 방식으로 검증을 반복하고 각 200회 timeit 평균 초를 계산한다. 로딩/파싱 준비 코드를 분리한다. 숫자가 측정되어 저장된 보편적인 latency 표가 아니라 실행용 스크립트다. https://github.com/RDFLib/pySHACL/blob/master/benchmarks/benchmark.py .

[제안] 실제 운영 환경에서 다음 값을 별도로 계측한다.

$$t_{\mathrm{e2e}}=t_{\mathrm{load}}+t_{\mathrm{schema}}+t_{\mathrm{closure}}+t_{\mathrm{validate}}+t_{\mathrm{report}}+t_{\mathrm{publish}}.$$

각 t의 단위는 초, 순차 실행이면 단순합; 병렬 파이프라인에서는 실제 wall-clock을 별도로 기록한다. $E_e=|G_e|/|G_0|$는 동일한 포함 범위와 중복 제거 규칙에서의 그래프 팽창비(무차원), $S_e=t_{base}/t_e$는 같은 판정 계약/동일 데이터에서의 속도비(무차원). 시간 단축이 위반 누락의 결과라면 합격하지 않는다. RSS peak(MiB), 입력 트리플 수, closure 트리플 수, focus nodes 수, shapes 및 property shapes 수, 깊이, 경로 분기, sameAs 밀도, source 링크 수, 수정된 버전 수, 위반 수, 보고서 크기(bytes), timeout/exception 수를 함께 남긴다.

| 실제 성능 계획 (권고, 실측 아님) | 구성 |
|---|---|
| 입력 크기 | 정상 운영 대표 스냅샷, 최대 예상 스냅샷, 그보다 큰 합성 확장; 현재 규모 확인 전 절대 트리플 수 가정 금지 |
| 모드 | none/RDFS/OWL-RL/both, 필요 시 외부 폐쇄+none; 모드별 별도 gold |
| 실행 | cold load 및 warm cache 분리, 같은 버전과 seed/pair, 단일/일괄 수정, 반복 수와 메모리 한도 사전 등록 |
| 성능 | median/p95 wall-clock 및 peak RSS, 완료율, 결과 집합 일치도; 시간 초과를 평균에서 숨기지 않음 |
| 확장 | 직접 전체 검사와 변경 영향 범위 증분 검사 비교; predecessor·역경로·파생 target 포함 |
| 승인 | SLA 내 처리 및 전체 필수 검출 계약 동시 충족; 미충족 시 격리/다른 구현 검토 |

RDF4J ShaclSail의 transaction 기반 변경 분석·관련 데이터 검증·bulk full validation은 실무 구현의 선례다. 증분의 완전성을 별도 증명해야 한다. https://rdf4j.org/documentation/programming/shacl/ . pySHACL의 benchmark https://github.com/RDFLib/pySHACL/blob/master/benchmarks/benchmark.py 및 Ke 등 데이터/shape/추론 구조 의존성 https://www.vldb.org/pvldb/vol17/p3589-acosta.pdf .

W3C 121개 소형 시험을 운영 그래프 recall·정밀도·처리 시간으로 전이할 근거: **not found**. 공개 실험에서 사용한 모드, 스키마, 하드웨어, 그래프의 표현력·분포와 우리 프로젝트가 동일하다는 근거: **not found**. 따라서 운영 SLA의 구체 초 단위 수치: **not found**. 소규모 규범 시험은 기능 회귀에 사용하고 운영 그래프 벤치마크를 별도로 통과시킨다.

## 5. 실제 도구, 버전 고정 및 공개 시험

### 5.1 표준 및 구현 출처

| 종류 | 확인한 원문 URL | 용도 |
|---|---|---|
| 규범 | https://www.w3.org/TR/shacl/ | SHACL Core, SPARQL, report, syntax |
| 표준 시험/구현 결과 | https://w3c.github.io/data-shapes/data-shapes-test-suite/ | expected report 및 역사적 합격표 |
| 원본 test manifest/TTL | https://github.com/w3c/data-shapes/tree/gh-pages/data-shapes-test-suite/tests | 다운로드 및 고정 revision |
| 구현 README | https://github.com/RDFLib/pySHACL | Python API, inference modes, 오류 처리 |
| 기능 표 | https://github.com/RDFLib/pySHACL/blob/master/FEATURES.md | 지원 규칙 확인 |
| 구현 benchmark | https://github.com/RDFLib/pySHACL/blob/master/benchmarks/benchmark.py | 추론별 로컬 측정 |
| 공개 재현 artifact | https://github.com/DE-TUM/Re-SHACL ; https://zenodo.org/records/12806052 | 중대형 추론 그래프와 shapes |
| 비교 엔진 | https://rdf4j.org/documentation/programming/shacl/ | 증분·transaction 검증 후보 |

[실무] pySHACL은 RDFLib와 OWL-RL 확장 라이브러리를 이용하는 Python 검증기이며 validate API는 conforms, results_graph, results_text를 반환한다. inference 옵션은 none, rdfs, owlrl, both이다. meta_shacl, abort_on_first, allow_infos, allow_warnings 등의 옵션이 제공된다. 문서상 remote SPARQL graph 모드의 추론 및 일부 확장 기능에는 제한이 있다. 출처: https://github.com/RDFLib/pySHACL . 공개 저장소의 README 및 FEATURES를 확인했으나 특정 최신 릴리스 전체를 실행·인증한 것은 아니다. 설치/테스트 시 승인한 exact package version과 lockfile, test suite git SHA를 고정한다.

명시한 업무 위반 검출 시험은 기본적으로 모든 결과를 보고하게 한다. 제안 API:

~~~python
from pyshacl import validate
from rdflib import Graph, Namespace

SH = Namespace("http://www.w3.org/ns/shacl#")

def check(g, shapes, ont=None, mode="none"):
    conforms, report, text = validate(
        g, shacl_graph=shapes, ont_graph=ont,
        inference=mode, meta_shacl=True,
        abort_on_first=False, allow_infos=False, allow_warnings=False,
        advanced=False, js=False, do_owl_imports=False,
        inplace=False,
    )
    if not isinstance(report, Graph):
        raise RuntimeError("validation failed: " + str(report))
    return conforms, report, text
~~~

원본 gate에는 ont=None, inference=none으로 실행하고, 스키마 계층이 필요한 업무 규칙에서는 정해진 최소 vocabulary를 별도로 제공한다. 의미 gate에는 승인된 ontology snapshot을 전달한다. 소스 파일의 ontology imports는 온라인에서 임의 로딩하지 않고 확정된 로컬 의존성으로 resolve한다. SHACL processor의 sh:entailment 지원 실패나 ShapeLoadError/ConstraintLoadError/ValidationFailure 등을 false-conforms 또는 true-conforms의 단순 불리언으로 삼지 않는다. report graph가 아닌 오류 객체나 예외는 격리하고 실패 상태로 계측한다. 표준의 sh:conforms와 사업용 warning 정책을 혼동하지 않는다. 출처: https://github.com/RDFLib/pySHACL ; https://www.w3.org/TR/shacl/#failures ; https://www.w3.org/TR/shacl/#validation-report .

### 5.2 독립 비교·회귀 실행 순서

[제안] (a) manifest의 요구 사례를 모두 실행하고 boolean뿐 아니라 정규화된 report 비교를 한다. (b) 고정된 정상 업무 fixture를 검증하고 기대 양성/정상 대조 판정표를 별도 작성한다. (c) 모든 변이의 정답은 엔진 결과와 독립적인 업무 판정으로 확인한다. (d) 두 번째 엔진을 비교 후보로 쓰되 서로의 합의를 정답으로 대체하지 않는다. (e) 동일한 graph/schema/regime 및 명시적 raw/semantic gate에서 비교하고 차이는 원본 결과까지 조사한다. (f) 직접 full 검증과 증분 검증의 결과 집합 일치 시험을 수행한다. (g) 버전 업그레이드 시 이전 gold 전체, 새 제약의 정상 witness, 오류 사례를 재실행한다.

출처: W3C 공개 시험 절차 https://w3c.github.io/data-shapes/data-shapes-test-suite/ ; pySHACL 구현 문서 https://github.com/RDFLib/pySHACL ; RDF4J transaction https://rdf4j.org/documentation/programming/shacl/ ; 추론 비교 https://www.vldb.org/pvldb/vol17/p3589-acosta.pdf .

## 6. 변이 시험: 잘못된 단위, 고아 링크, 카디널리티 충돌 및 정상 선택 필드

### 6.1 구체적인 재현용 Turtle fixture

아래는 이 보고서에서 직접 작성한 가상의 기간 측정 데이터다. 실제 시뮬레이션의 측정값이 아니다. ex namespace 및 URL은 예제다. 단위 IRI는 QUDT 어휘를 사용하고 이 fixture의 허용 리스트는 초·분으로 제한한다. 근거: https://qudt.org/ ; https://www.w3.org/TR/shacl/#core-components .

data.ttl:

~~~turtle
@prefix ex: <https://example.org/x055/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix unit: <http://qudt.org/vocab/unit/> .

ex:m1 a ex:Measurement ;
    ex:value "30.0"^^xsd:decimal ;
    ex:unit unit:SEC ;
    ex:evidence ex:e1 ;
    ex:schema ex:v1 ;
    ex:note "optional"@en .
ex:e1 a ex:Evidence ;
    ex:source <https://example.org/test-source> .
~~~

shapes.ttl:

~~~turtle
@prefix ex: <https://example.org/x055/> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix unit: <http://qudt.org/vocab/unit/> .

ex:MShape a sh:NodeShape ;
    sh:targetClass ex:Measurement ;
    sh:targetSubjectsOf ex:unit, ex:value, ex:evidence ;
    sh:property ex:PType, ex:PValue, ex:PUnit, ex:PEvidence,
                ex:PSchema, ex:PNote .

ex:PType a sh:PropertyShape ;
    sh:path rdf:type ; sh:hasValue ex:Measurement .
ex:PValue a sh:PropertyShape ;
    sh:path ex:value ; sh:minCount 1 ; sh:maxCount 1 ;
    sh:datatype xsd:decimal .
ex:PUnit a sh:PropertyShape ;
    sh:path ex:unit ; sh:minCount 1 ; sh:maxCount 1 ;
    sh:in (unit:SEC unit:MIN) .
ex:PEvidence a sh:PropertyShape ;
    sh:path ex:evidence ; sh:minCount 1 ; sh:nodeKind sh:IRI ;
    sh:class ex:Evidence ; sh:node ex:EShape .
ex:PSchema a sh:PropertyShape ;
    sh:path ex:schema ; sh:minCount 1 ; sh:maxCount 1 ;
    sh:hasValue ex:v1 .
ex:PNote a sh:PropertyShape ;
    sh:path ex:note ; sh:uniqueLang true ;
    sh:datatype rdf:langString .
ex:EShape a sh:NodeShape ;
    sh:targetClass ex:Evidence ;
    sh:property ex:PSource .
ex:PSource a sh:PropertyShape ;
    sh:path ex:source ; sh:minCount 1 ; sh:nodeKind sh:IRI .
~~~

이 예제는 의도적으로 소형이다. 실제 도메인 C01–C13 전체를 구현한 shape가 아니다. ex:note는 필수가 아니고 sh:closed는 사용하지 않았다. 명시 rdf:type 검사는 원본 뷰에서 시행하며, ex:evidence가 Measurement 전용 속성이라는 예제 가정이 있다. 실제 Claim에도 공유한다면 targetSubjectsOf 대신 유형에 맞는 고유 식별 속성 및 manifest coverage로 대체한다. 출처: https://www.w3.org/TR/shacl/#targets ; https://www.w3.org/TR/shacl/#core-components .

### 6.2 고정 변이 표 및 기대 결과

각 사례는 B00에서 개별 생성한다. 앞 사례의 변이를 누적하지 않는다. 정답 키는 검증기와 독립적인 업무 규칙 단위로 미리 정한다. 다음 표는 해당 fixture의 합격 계약과 이번 작성 과정에서 RDFLib 기반 독립 oracle로 확인한 결과이며 pySHACL 실행 결과가 아니다.

| ID | 변경 | 기대 결과 | gold 업무 규칙 | 독립 oracle |
|---|---|---|---|---|
| B00 | 변경 없음 | PASS | 없음 | 정상 |
| M01 | unit:SEC 삭제, unit:KiloGM 삽입 | BLOCK | unit | 일치 |
| M02 | evidence ex:e1 삭제, ex:orphan 연결(레코드 없음) | BLOCK | evidence | 일치 |
| M03 | 두 번째 decimal 값 31.0 추가 | BLOCK | value_count | 일치 |
| M04 | 유일한 decimal 값 삭제 | BLOCK | value_count | 일치 |
| M05 | decimal 대신 문자열 "30" | BLOCK | value_type | 일치 |
| M06 | Evidence source 삭제 | BLOCK | source (상위 node 결과는 정규화) | 일치 |
| M07 | m1의 rdf:type Measurement 삭제 | BLOCK | type | 일치 |
| M08 | ex:schema ex:v1을 ex:v0으로 교체 | BLOCK | schema | 일치 |
| V01 | 선택 note 삭제 | PASS | 없음 | 정상 |
| V02 | 선택 한국어 note 추가 | PASS | 없음 | 정상 |
| V03 | SEC 대신 MIN으로 단위 변경(독립 측정 레코드의 구조 적합성만 평가) | PASS | 없음 | 정상 |
| V04 | 미등록 확장 속성 ex:extra 추가 | PASS | 없음 | 정상 |

표의 정상 5개에는 B00을 포함하고 변이 위반 8개가 있다. V03은 동일 실제 측정의 의미 보존 시험이 아니다. 기존 측정량을 단위만 바꾸면서 값 변환을 생략한 행위는 별도 cross-version conversion 검사를 해야 한다. 근거: https://qudt.org/ ; https://www.w3.org/TR/shacl/#core-components .

### 6.3 재현 harness와 독립 oracle

아래는 앞 TTL 파일을 같은 디렉터리에서 읽고 RDFLib로 변이를 생성하는 코드다. oracle은 직접 명시된 업무 검사를 하는 작은 독립 코드이지 SHACL 구현을 자칭하지 않는다. 두 종류의 검사를 분리한다. report normalization에서 M06 같은 하위 source 결함이 상위 node shape 위반으로도 표현될 수 있으므로 실제 보고서와 rule key의 대응은 독립적으로 확인한다.

~~~python
from pathlib import Path
from rdflib import Graph, Namespace, RDF, XSD, Literal, URIRef

E = Namespace("https://example.org/x055/")
U = Namespace("http://qudt.org/vocab/unit/")
SH = Namespace("http://www.w3.org/ns/shacl#")
D = lambda v: Literal(v, datatype=XSD.decimal)
base = Path("data.ttl").read_text(encoding="utf-8")
shapes = Graph().parse("shapes.ttl", format="turtle")
m, e = E.m1, E.e1
cases = {
    "B00": ([], [], set()),
    "M01": ([(m,E.unit,U.SEC)],[(m,E.unit,U.KiloGM)],{"unit"}),
    "M02": ([(m,E.evidence,e)],[(m,E.evidence,E.orphan)],{"evidence"}),
    "M03": ([],[(m,E.value,D("31.0"))],{"value_count"}),
    "M04": ([(m,E.value,D("30.0"))],[],{"value_count"}),
    "M05": ([(m,E.value,D("30.0"))],[(m,E.value,Literal("30"))],{"value_type"}),
    "M06": ([(e,E.source,URIRef("https://example.org/test-source"))],[],{"source"}),
    "M07": ([(m,RDF.type,E.Measurement)],[],{"type"}),
    "M08": ([(m,E.schema,E.v1)],[(m,E.schema,E.v0)],{"schema"}),
    "V01": ([(m,E.note,Literal("optional",lang="en"))],[],set()),
    "V02": ([],[(m,E.note,Literal("선택",lang="ko"))],set()),
    "V03": ([(m,E.unit,U.SEC)],[(m,E.unit,U.MIN)],set()),
    "V04": ([],[(m,E.extra,Literal("extension"))],set()),
}

def mutate(rm, add):
    g = Graph().parse(data=base,format="turtle")
    for t in rm:
        assert t in g, t
        g.remove(t)
    for t in add:
        g.add(t)
    return g

def oracle(g):
    bad = set()
    vals = lambda s,p: set(g.objects(s,p))
    if (m,RDF.type,E.Measurement) not in g:
        bad.add("type")
    v = vals(m,E.value)
    if len(v)!=1:
        bad.add("value_count")
    if any(not isinstance(o,Literal) or o.datatype!=XSD.decimal
           or o.ill_typed for o in v):
        bad.add("value_type")
    u = vals(m,E.unit)
    if len(u)!=1 or not u.issubset({U.SEC,U.MIN}):
        bad.add("unit")
    links = vals(m,E.evidence)
    if not links or any(not isinstance(o,URIRef)
        or (o,RDF.type,E.Evidence) not in g for o in links):
        bad.add("evidence")
    for o in g.subjects(RDF.type,E.Evidence):
        ss = vals(o,E.source)
        if not ss or any(not isinstance(a,URIRef) for a in ss):
            bad.add("source")
    if vals(m,E.schema)!={E.v1}:
        bad.add("schema")
    return bad

# Phase A: gold consistency check; no SHACL engine.
for cid,(rm,add,gold) in cases.items():
    g = mutate(rm,add)
    assert oracle(g)==gold, (cid,oracle(g),gold)

# Phase B: run the candidate validator in the approved environment.
# Never use oracle as a substitute for candidate execution.
from pyshacl import validate
for cid,(rm,add,gold) in cases.items():
    g = mutate(rm,add)
    conforms, report, text = validate(
        g, shacl_graph=shapes, inference="none",
        meta_shacl=True, abort_on_first=False,
        allow_warnings=False, allow_infos=False,
        advanced=False, js=False, do_owl_imports=False,
        inplace=False,
    )
    assert isinstance(report,Graph), (cid, "validator error")
    assert conforms == (not gold), (cid,text)
    report.serialize(destination=f"{cid}.report.ttl", format="turtle")
    # Review sh:result, sh:focusNode, sh:sourceShape,
    # sh:sourceConstraintComponent, sh:resultPath and sh:value.
    # Compare normalized rule-level keys to the fixed gold, not just boolean.
~~~

**실행 사실과 한계:** 이 연구 작성 환경에서 RDFLib 7.5.0으로 동일 TTL·13개 변이/대조 fixture의 파싱 및 Phase A의 독립 oracle 일치를 실제 확인했다. shapes graph 파싱 결과 50 triples였다. 8개 불량 변이는 각각 기대 규칙과 일치했고 정상 5개는 빈 위반 집합이었다. 이 oracle은 fixture에 특화된 좁은 검사로서 선택 note의 모든 언어 오류나 임의 그래프에 대한 완전한 SHACL 의미를 검증하지 않는다. 실행 환경에 pySHACL/OWL-RL이 설치되어 있지 않았으며 pySHACL 설치 시 배포 패키지를 찾지 못했다. 따라서 Phase B의 실제 검증기 conformance, 위반 정밀도/재현율, 처리 시간: **not found (미실행/미측정)**. pySHACL을 합격 처리하지 않는다. 보고서의 재현 코드는 실행할 환경에서 시험을 시작하기 위한 것으로, 실제 validator report key 정규화 및 해당 gold 대조 구현은 추가해야 한다. 구현 API 근거: https://github.com/RDFLib/pySHACL ; 규범 근거: https://www.w3.org/TR/shacl/#validation-report .

### 6.4 추가 운영 변이 및 추론 모드별 정답 계약

| 시험 ID | 변이 또는 정상 경계 | 기대 판정 | 검증 포인트 |
|---|---|---|---|
| X01 | 서로 다른 값 두 개 또는 동일 triple 중복 입력 | 두 값 BLOCK; 동일 triple 중복만은 PASS | RDF set, maxCount |
| X02 | shapes graph에 동시에 minCount 2 및 maxCount 1 (같은 conjunctive target/path) | schema BLOCK | 단순 제약 satisfiability, 정상 witness |
| X03 | "abc"^^xsd:decimal lexical 오류 | BLOCK | parser 보존, ill-typed literal |
| X04 | 외부 graph에만 있는 참조, 승인 dependency에는 없음 | BLOCK/격리 | 참조 경계, 허용 그래프 |
| X05 | 승인 dependency에 실제 Evidence/source가 존재 | PASS | 합법적 cross-graph 링크 |
| X06 | ex:Unresolved, evidence 없음 | PASS | 정상 미해결 |
| X07 | ex:Established, evidence 없음 | BLOCK | 상태 조건 |
| X08 | 상호 충돌하는 상태 두 값 | BLOCK | status cardinality |
| X09 | v1 supersedes v2, v2 supersedes v1 | BLOCK | 직접 버전 순환 |
| X10 | 최초 version, predecessor 없음 | PASS | 정상 최초 버전 |
| X11 | 동일 ko prefLabel 2개 | BLOCK | uniqueLang |
| X12 | en 번역 없음, 선택 번역 프로필 | PASS | 과도한 강제 금지 |
| X13 | 원래 query가 과거 용어를 사용하고 승인 매핑이 존재 | PASS | 검색 의미 별칭, 원문 보존 |
| X14 | 독립 평가 링크 대상 doc/evidence 버전이 존재하지 않음 | BLOCK | 판단 레코드 무결성 |
| X15 | 미판정 qrel을 irrelevant로 임의 기록 | BLOCK(응용 판정/변경 검토) | 독립 판정의 provenance |
| X16 | 원래 source가 없으나 RDFS range로 Evidence 타입 생성 | raw BLOCK | 추론 은폐 방지 |
| X17 | 승인된 subPropertyOf를 통해 required semantic relation 도달 | raw/semantic 각각 사전 정의한 결과 | 모드별 gold |
| X18 | owl:sameAs로 서로 다른 원본 버전 IRI 연결 | raw ID 충돌/업무 정책 BLOCK, semantic 별도 | 원본 개수와 동일 개체 구분 |
| X19 | targetClass의 rdf:type 및 알려진 모든 predicate 삭제 | BLOCK by manifest coverage | 공허한 통과 방지 |
| X20 | 잘못된 단위, 링크 오류, 값 초과 동시 주입 | BLOCK 및 모든 필수 rule 검출 | abort_on_first 방지 |
| X21 | 두 독립 판정자가 같은 쌍에 다른 견해, 아직 adjudication 없음 | PASS as pending; 최종 평가 골드 승격은 BLOCK | 독립판정 보존 |
| X22 | 스키마 버전 불명, validator timeout, unsupported entailment | 모두 publish BLOCK, 각각 error reason | 실패 시 허용 금지 |

모든 X 사례는 실행 계획으로서 이번 실제 실행 결과는 **not found**. 적용 근거: https://www.w3.org/TR/shacl/#core-components ; https://www.w3.org/TR/shacl/#shacl-rdfs ; https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/skos-reference/ ; https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/owl2-syntax/ ; https://www.vldb.org/pvldb/vol17/p3589-acosta.pdf ; https://trec.nist.gov/data/reljudge_eng.html .

## 7. 채택/기각 계약과 운영 설계

[제안] 다음은 도메인 출판 게이트로서 안전한 초기 정책이다. 기준 100%/0건은 문헌에서 도출한 산업 평균이 아니라 이번 요구의 'known violation을 놓치거나 valid optional data를 막으면 기각'을 엄밀하게 표현한 합격 계약이다.

| 기준 | 채택 조건 | 실패 시 |
|---|---|---|
| 규범 시험 | 사용 기능에 해당하는 고정 W3C required cases 완전 통과, unsupported feature는 사용 금지 | 해당 모드/기능 미채택 |
| known violation | 모든 필수 변이의 예상 위반 key를 찾음, FN=0; 불필요 위반 key FP=0 | 검증기·설정·shape 조합 기각 |
| 정상 대조 | 정상 graph 전부 통과, false block=0 | 과도한 제약 수정 후 재검증 |
| 모드 차이 | 해당 모드·버전 gold와 각각 일치, 예상 밖 차이 0 | 추론/shape 정책 검토 |
| 오류 | required fixture에서 예외/timeout/미지원/미실행 0 | 격리, 합격 불가 |
| target coverage | 필수 manifest 대상 누락 0 | shape target 또는 ingest 보완 |
| 성능 | 독립 production-representative benchmark의 합의 SLA 충족 | 최적화·다른 엔진/사전 물질화 비교 |
| 회귀 | 이전 허용·차단 판정과 의도치 않은 변경 0 | schema migration 중단 |
| 출처 및 골드 | 문서/주장/증거의 버전과 독립 판정 계보 검증 | 평가 승격 중단 |

P/R은 유효 분모가 있을 때 필수 fixture에 대해 각각 1을 요구한다. 위반 집합이 빈 정상 대조에는 위반 recall을 임의 100%로 넣지 않고 정상 그래프 통과율을 평가한다. 테스트 유한 집합에서 FN=0이 모집단 오류율 0이라는 뜻은 아니다. 운영 분포의 독립 검증을 확대하고 표본 수, 규칙별 분모, 누락 범위를 함께 공개한다. 근거: https://w3c.github.io/data-shapes/data-shapes-test-suite/ ; https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html ; https://www.vldb.org/pvldb/vol17/p3589-acosta.pdf .

권장 파이프라인(제안):

~~~text
ingest -> 원본 불변 저장 / manifest 확인
       -> schema & imports snapshot 고정
       -> meta-SHACL + OWL profile/consistency + shape 충돌 witness
       -> raw gate (직접 필수값, 출처/버전/단위/ID)
       -> 승인된 추론 뷰 생성
       -> semantic gate (의미적 클래스/관계/경로)
       -> 응용 검사 (버전 참조, 단위 환산, 독립 판정 출처)
       -> report + provenance + target coverage
       -> 실패/오류: quarantine; 허용: snapshot 단위 atomic publication
       -> 이후 검색·실험·주장 검증은 별도 연구/평가
~~~

추론 엔진이 생성한 사실, 원저자가 주장한 사실, 평가자가 승인한 사실을 같은 신뢰 수준의 트리플로 취급하지 않는다. raw gate와 semantic gate는 별도 violation report를 보관하며 미해결 주장을 표준상 구조적으로 유효한 레코드로 보존한다. 구현체를 선택할 때 필수 기능이 작은 경우 pySHACL을 후보로, 대량 변경의 트랜잭션 검증에서는 RDF4J 등도 후보로 검토한다. 단, 2018 W3C 표·2024 논문·2026 제한 실험으로 제품 채택을 확정하지 않는다. 출처: https://github.com/RDFLib/pySHACL ; https://rdf4j.org/documentation/programming/shacl/ ; https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/shacl/ .

## 8. 연구의 확립/실무/논쟁 및 찾지 못한 증거

| 항목 | 분류 | 결론 및 근거 |
|---|---|---|
| OWL open-world, 역할/개념/개체 공리 | 확립 | 출판 필드 검사와 분리. https://www.w3.org/TR/owl2-primer/ ; https://arxiv.org/abs/1201.4089 |
| SHACL Core count/datatype/path/report | 확립 | 고정 그래프의 명시적 검사. https://www.w3.org/TR/shacl/ |
| sh:entailment 지원/실패 | 확립 | 미지원 요구를 조용히 무시하지 않음. https://www.w3.org/TR/shacl/#shacl-rdfs |
| 추론 설정 및 transaction 구현 | 실무 | 엔진별 지원·제한 확인. https://github.com/RDFLib/pySHACL ; https://rdf4j.org/documentation/programming/shacl/ |
| 2018 pySHACL 119/121 | 공개 과거 적합성 | 현재 버전/도메인 성능으로 전이 불가. https://w3c.github.io/data-shapes/data-shapes-test-suite/ |
| 추론으로 위반 수와 실행 시간 변동 | 실측 | 규칙·그래프·추론·동일성에 따라 달라짐. https://www.vldb.org/pvldb/vol17/p3589-acosta.pdf ; https://arxiv.org/abs/2608.14104 |
| 전체 OWL과 닫힌 검증 통합 | 논쟁/연구 중 | 의미론 선택 및 복잡도. https://doi.org/10.1016/j.artint.2026.104483 |
| 121개 시험의 생산 데이터 정확도 보증 | not found | 추가 생산 규모 검증 필요 |
| 현재 프로젝트 ontology/shape version, 운영 그래프 규모·단위 사전·SLA | not found | 실제 입력 확보 후 제안 계약 조정 |
| 독립 query–document/claim–evidence gold 및 실제 점수 | not found | NIST/FEVER 구조를 참고하되 독립 판정 필요 |
| 최신 pySHACL의 현지 실행 결과, 모든 신규 변이의 실제 검증기 결과 | not found | 이 환경은 패키지 설치 실패; Phase A만 확인 |
| 모든 SHACL 제약·추론 모드에서 동일한 precision/recall을 보증하는 독립 비교 | not found | 각 모드의 gold로 반복 검증 |

일부 논문은 출판사 접근 403 또는 HTML 캐시 제한으로 저자 공개 원문/초록과 공개 서지를 이용했다. Ke 등 PVLDB 원문은 실험 표와 페이지 이미지까지 확인했다. W3C seed 및 pySHACL seed를 확인했다. 특정 엔진의 전체 적합성 재시험, 실제 저장소의 기존 스키마 조사, 서비스 성능 시험을 수행했다고 주장하지 않는다. 조사 대상의 모든 숫자는 공개 연구의 조건부 실측 또는 명시한 예제/판정 계약으로 구별하였다.

## 9. 주요 원문 참고문헌

- Knublauch, H.; Kontokostas, D. (eds.), 2017, W3C Recommendation, Shapes Constraint Language (SHACL). https://www.w3.org/TR/shacl/
- Hitzler, P.; Krötzsch, M.; Parsia, B.; Patel-Schneider, P. F.; Rudolph, S. (eds.), 2012, W3C Recommendation, OWL 2 Primer. https://www.w3.org/TR/owl2-primer/
- Motik, B.; Patel-Schneider, P. F.; Parsia, B. (eds.), 2012, W3C Recommendation, OWL 2 Structural Specification and Functional-Style Syntax. https://www.w3.org/TR/owl2-syntax/
- Motik, B.; Horrocks, I.; Sattler, U., 2009, Journal of Web Semantics 7(2):74–89. Bridging the Gap between OWL and Relational Databases. https://doi.org/10.1016/j.websem.2009.02.001
- Krötzsch, M.; Simančík, F.; Horrocks, I., 2012, CoRR abs/1201.4089. A Description Logic Primer. https://arxiv.org/abs/1201.4089
- Glimm, B.; Ogbuji, C. (eds.), 2013, W3C Recommendation, SPARQL 1.1 Entailment Regimes. https://www.w3.org/TR/sparql11-entailment/
- Cyganiak, R.; Wood, D.; Lanthaler, M. (eds.), 2014, W3C Recommendation, RDF 1.1 Concepts and Abstract Syntax. https://www.w3.org/TR/rdf11-concepts/
- Miles, A.; Bechhofer, S. (eds.), 2009, W3C Recommendation, SKOS Reference. https://www.w3.org/TR/skos-reference/
- Lebo, T.; Sahoo, S.; McGuinness, D. (eds.), 2013, W3C Recommendation, PROV-O. https://www.w3.org/TR/prov-o/
- W3C/OGC Semantic Sensor Network Ontology. https://www.w3.org/TR/vocab-ssn/
- QUDT semantic specifications. https://qudt.org/
- Ke, J.; Zacouris, Z.; Acosta, M., 2024, PVLDB 17(11):3589–3601. Efficient Validation of SHACL Shapes with Reasoning. https://doi.org/10.14778/3681954.3682023 ; https://www.vldb.org/pvldb/vol17/p3589-acosta.pdf
- Figuera, M.; Rohde, P. D.; Vidal, M.-E., 2021, The Web Conference, pp.3337–3348. Trav-SHACL. https://doi.org/10.1145/3442381.3449877 ; https://arxiv.org/abs/2101.07136
- Oudshoorn, A.; Ortiz, M.; Šimkus, M., 2026, Artificial Intelligence 352:104483. SHACL Validation in the Presence of Ontologies: Semantics and Rewriting Techniques. https://doi.org/10.1016/j.artint.2026.104483 ; https://arxiv.org/abs/2507.12286
- Oudshoorn, A.; Gorczyca, P.; Arndt, D., 2026, arXiv extended version, Rewrite Once, Validate Anywhere. https://arxiv.org/abs/2608.14104
- Manning, C. D.; Raghavan, P.; Schütze, H., 2008, Cambridge University Press, Introduction to Information Retrieval, §8.3. https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html
- Thorne, J.; Vlachos, A.; Christodoulopoulos, C.; Mittal, A., 2018, NAACL-HLT, pp.809–819, FEVER. https://aclanthology.org/N18-1074/
- NIST TREC qrels. https://trec.nist.gov/data/reljudge_eng.html
- W3C SHACL Test Suite and Implementation Report. https://w3c.github.io/data-shapes/data-shapes-test-suite/
- RDFLib pySHACL implementation and benchmark. https://github.com/RDFLib/pySHACL ; https://github.com/RDFLib/pySHACL/blob/master/benchmarks/benchmark.py

## 10. 최종 권고 ↔ 출처 URL 대응표

아래는 모든 주요 권고의 근거 대응표다. 규범/연구가 도메인 정책의 타당한 선례를 제공하는 경우와 특정 프로젝트 계약으로 본 보고서가 선택한 경우를 구별한다.

| 권고 ID | 권고 | 근거 성격 | 원문 출처 URL |
|---|---|---|---|
| R01 | TBox/RBox/ABox 분리, OWL 추론과 출판 검증 분리 | 규범·DL 이론·IC 연구 | https://arxiv.org/abs/1201.4089 ; https://www.w3.org/TR/owl2-primer/ ; https://doi.org/10.1016/j.websem.2009.02.001 |
| R02 | ingest 당시 ontology/version/shape/의존 그래프 snapshot 고정 | OWL 버전 표준 + 설계 제안 | https://www.w3.org/TR/owl2-syntax/ ; https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/prov-o/ |
| R03 | raw gate와 semantic gate 분리, inference 명시, 미지원은 실패 | SHACL 규범 + 추론 실측 | https://www.w3.org/TR/shacl/#shacl-rdfs ; https://www.w3.org/TR/sparql11-entailment/ ; https://www.vldb.org/pvldb/vol17/p3589-acosta.pdf |
| R04 | 카디널리티, datatype, class, nodeKind, path, hasValue, in 검사 | Core 규범 | https://www.w3.org/TR/shacl/#core-components ; https://www.w3.org/TR/shacl/#property-paths |
| R05 | 상태별 필수 근거, unresolved 보존, 반박과 근거 부족 구분 | 규범·독립 증거 연구 + 설계 | https://www.w3.org/TR/shacl/#logical-components ; https://aclanthology.org/N18-1074/ |
| R06 | 과거 용어·한영 label·alias/version과 optional 번역 허용 | SKOS·OWL 버전 규범 + 설계 | https://www.w3.org/TR/skos-reference/ ; https://www.w3.org/TR/owl2-syntax/ |
| R07 | 측정값 단위·quantity kind·조건 및 출처 검증 | QUDT·SSN 어휘, SHACL 규범 + 도메인 계약 | https://qudt.org/ ; https://www.w3.org/TR/vocab-ssn/ ; https://www.w3.org/TR/shacl/#DatatypeConstraintComponent |
| R08 | 참조 실재/고아 링크/허용 버전 검사 및 직접 이력의 순환 금지 | SHACL-SPARQL·PROV + 업무 제약 | https://www.w3.org/TR/shacl/#sparql-constraints ; https://www.w3.org/TR/sparql11-query/#propertypaths ; https://www.w3.org/TR/prov-o/ |
| R09 | target 누락 방지와 manifest 대비 검사 대상 coverage | 규범 + 업무 제안 | https://www.w3.org/TR/shacl/#targets |
| R10 | meta-SHACL 및 shape 충돌/정상 witness 별도 시험 | 규범·구현 + 설계 | https://www.w3.org/TR/shacl/#shapes-graph ; https://github.com/RDFLib/pySHACL |
| R11 | 위반 precision/recall/F1, graph false acceptance/false block, 규칙별 보고 | IR 지표·SHACL report + 설계 | https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html ; https://www.w3.org/TR/shacl/#validation-report |
| R12 | 독립 query–document 및 claim–evidence qrels/gold 분리 | NIST TREC, FEVER | https://trec.nist.gov/data/reljudge_eng.html ; https://aclanthology.org/N18-1074/ ; https://fever.ai/dataset/fever.html |
| R13 | W3C manifest 및 역사적 failed 사례 고정, 완전 보고서 비교 | 공개 시험 규약 | https://w3c.github.io/data-shapes/data-shapes-test-suite/ ; https://github.com/w3c/data-shapes/tree/gh-pages/data-shapes-test-suite/tests |
| R14 | pySHACL 버전과 모드 고정, 실패·경고·시간 초과 분리 | 구현 문서 및 규범 | https://github.com/RDFLib/pySHACL ; https://www.w3.org/TR/shacl/#failures |
| R15 | 작은 시험의 성능 전이 금지, 운영 크기/형태별 계측 | 동료 심사 실측·공개 연구 | https://www.vldb.org/pvldb/vol17/p3589-acosta.pdf ; https://arxiv.org/abs/2101.07136 ; https://arxiv.org/abs/2608.14104 ; https://github.com/RDFLib/pySHACL/blob/master/benchmarks/benchmark.py |
| R16 | 추론 물질화/재작성/증분은 정확도 동등 확인 후 채택 | 실측·연구 중·실무 | https://doi.org/10.1016/j.artint.2026.104483 ; https://www.vldb.org/pvldb/vol17/p3589-acosta.pdf ; https://rdf4j.org/documentation/programming/shacl/ |
| R17 | 단위/고아/카디널리티 변이 및 valid optional 대조, 필수 FN/FP 0 계약 | Core 규범·시험 선례 + 프로젝트 합격 기준 | https://www.w3.org/TR/shacl/#core-components ; https://w3c.github.io/data-shapes/data-shapes-test-suite/ ; https://qudt.org/ |
| R18 | 오류/미실행/미지원은 출판 차단, 원본 보존 및 재검증 | 규범·PROV + 운영 설계 | https://www.w3.org/TR/shacl/#failures ; https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/owl2-syntax/ |
