---
id: X056-webgpt
question_id: X056
domain: knowledge-retrieval
source: webgpt
title: 온톨로지 정렬의 논리 충돌과 버전
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #33 — 서로 다른 산업의 용어를 연결할 때 비슷한 뜻을 완전한 동치로 바꾸어 잘못된 추론을 만들지 않도록 해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X056 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X056 연구 보고서 — 독립 큐레이션 제조 온톨로지의 안전한 정렬: 버전·관계·근거 보존과 논리 병합 판정 계약

조사 기준일: 2026-11-28. 대상: 한영 연구 자료집, 버전 있는 시뮬레이션 의사결정 그래프, 공장·물류·공통 물리 분야별 TBox/RBox/ABox. 일반 웹 검색으로 OAEI 2025 공식 결과, OM 2025 종합 논문 원표, SSSOM 논문 및 1.0 명세, W3C 표준, NIST 제조 분야 자료, 독립 평가 문헌을 열어 확인했다. 최신 연도 전체 순위가 아니라 요청된 2025 캠페인을 고정했다.

## 0. 요약 및 판정

**추천 결론: 온톨로지를 먼저 합치는 대신 매핑 주장을 먼저 독립된 버전 원장에 보존하고, 승인·정합성·의도한 함의 검사를 모두 통과한 공리만 별도의 브리지 온톨로지로 발행한다.** 검색 확장에 쓸 근사 연결과 논리 추론에 사용할 동치 공리는 서로 다른 산출물이다. 이는 본 보고서의 설계 제안이며, OWL의 엄격한 동치 의미, SKOS의 검색 중심 대응, SSSOM의 매핑 메타데이터, 정렬 오류 진단 연구에 기반한다. 출처: https://www.w3.org/TR/owl2-direct-semantics/ ; https://www.w3.org/TR/skos-reference/ ; https://doi.org/10.1093/database/baac035 ; https://ora.ox.ac.uk/objects/uuid%3A79bc47a9-05e3-4801-bbce-18abacd3e574

가장 중요한 실증 반례는 OAEI 2025다. Anatomy에서 Matcha의 F1은 0.941이지만 정합성 통과 시스템은 11개 중 4개뿐이었다. Beyond Equivalence 산업 분류 표준 5개 데이터셋에서 전통적 macro F1의 최고치는 MDMapper의 9.13%, 관계 부분점수 isAmong F1* 최고치도 12.66%였다. 따라서 의료 동치 매칭 점수를 제조 분야의 일반적 의미 정렬 정확도라고 인용해서는 안 된다. 출처: https://oaei.ontologymatching.org/2025/results/anatomy/ ; https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html ; https://ceur-ws.org/Vol-4144/om2025-oaei-paper0.pdf

| 항목 | 판정 | 실무 조치 |
|---|---|---|
| 클래스·속성·개체 동치의 형식 의미 | 확립: W3C 표준 | 타입별 술어를 엄격히 분리 |
| 근사·상하위·역방향·조건부 관계 기록 | 확립된 표준 의미론에 기반한 구현 제안 | 검색용과 논리용을 분리 |
| SSSOM으로 주장의 작성자·근거·버전 표현 | 확립: 공개 명세; 적용 프로파일은 제안 | 누락 시 자동 승격 금지 |
| 문자열 또는 임베딩 유사도로 동치 확정 | 기각: 유사성은 의미 동치의 증명이 아님 | 후보 생성까지만 |
| 정합성만 통과하면 의미가 맞음 | 기각: 불충족이 없어도 원하지 않는 함의가 가능 | 보수성·부정 테스트를 추가 |
| 외부 최고 F1을 제조 시스템 합격 기준으로 사용 | 기각: 도메인/술어/평가 조건이 다름 | 자체 독립 정답지로 비교 |
| 모든 매핑에 적용할 confidence 합격 수치 | not found | 자체 보정·검증, 위험별 심사 |
| 실제 보류한 제조 온톨로지 버전의 병합 성적 | not found | 보류 데이터 미제공; 본 보고서에서 합성 테스트 실행 및 실제 검증 계약 제시 |

근거: https://www.w3.org/TR/owl2-direct-semantics/ ; https://www.w3.org/TR/skos-reference/ ; https://mapping-commons.github.io/sssom/1.0/ ; https://oaei.ontologymatching.org/2025/results/conference/ ; https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html

**가정과 범위:** 기존 온톨로지들은 독립 소유자·IRI 공간·릴리스를 가질 수 있고, OWL 2 DL로 해석 가능한 부분을 논리 검사할 수 있다고 가정한다. RDF/SKOS 검색 그래프와 시뮬레이션 기록까지 모두 OWL DL이라고 가정하지 않는다. 관계 후보·조건·판정 상태는 도메인 프로파일로 별도 관리한다. 구버전 파일이나 숨겨진 실제 정답지는 이번 요청에 포함되지 않았다. 숫자는 출처에서 직접 확인한 외부 성적, 본문에서 정의한 수식, 직접 실행한 합성 테스트, 제안한 판정 계약으로 구분한다. 제품에 대한 실측 정확도 및 실제 전체 OWL 추론 실험을 수행했다고 주장하지 않는다. not found는 이번 조사에서 근거를 확인하지 못했다는 뜻이며 존재하지 않는다는 뜻은 아니다.

## 1. 클래스·관계의 정체성: 동치와 대응을 구분

### 1.1 형식 의미론과 안전한 술어 선택

OWL 해석 I의 개체 영역을 Δ^I, 클래스 A의 외연을 A^I ⊆ Δ^I, 객체 속성 p의 외연을 p^I ⊆ Δ^I × Δ^I, 데이터 속성 d의 외연을 d^I ⊆ Δ^I × Δ_D라고 쓰자. Δ_D는 데이터 값 영역이다. 단위는 없다. 다음은 W3C OWL 2 Direct Semantics의 집합 의미를 본 연구 표기로 다시 쓴 것이다. 출처: Motik, Patel-Schneider, Cuenca Grau 편집, W3C Recommendation, 2012-12-11, https://www.w3.org/TR/owl2-direct-semantics/ ; 구조 명세: https://www.w3.org/TR/owl2-syntax/

| 목적 | 술어/공리 | 의미·방향 | 허용 조건 |
|---|---|---|---|
| 클래스 동치 | owl:equivalentClass | A^I = B^I; A ⊑ B 및 B ⊑ A | 모든 허용 모델에서 양방향 포함을 의도할 때 |
| 클래스 포함 | rdfs:subClassOf | A^I ⊆ B^I | A가 B보다 좁음; 역방향 자동 추가 금지 |
| 클래스 배타 | owl:disjointWith | A^I ∩ B^I = ∅ | 동시에 속할 수 없는 의미가 확인될 때 |
| 객체 속성 동치 | owl:equivalentProperty (ObjectProperty) | p^I = q^I | 방향·인자 의미·도메인/레인지·관계 제약이 양립 |
| 데이터 속성 동치 | owl:equivalentProperty (DataProperty) | d^I = e^I | 값 영역·단위 표현·정의 및 인자 의미가 양립 |
| 속성 포함 | rdfs:subPropertyOf | p^I ⊆ q^I | 더 구체적인 관계가 일반 관계를 함의 |
| 역속성 | owl:inverseOf | p^I = {(x,y) : (y,x) ∈ q^I} | 주어·목적어 역할이 뒤집힘 |
| 개체 동일성 | owl:sameAs | a^I = b^I | 동일 개체라는 근거; 같은 유형/비슷한 기록이 아님 |
| 검색 개념 대응 | skos:exactMatch | 서로 다른 개념 체계의 넓은 검색 용도에서 교환 가능; 대칭·추이 | 논리 동치 아님, 추이 경로 검토 |
| 검색 개념 근사 | skos:closeMatch | 일부 검색 용도에서 교환 가능; 대칭, 추이 아님 | 후보 검색 확장만 |
| 검색 상·하위 | skos:broadMatch / skos:narrowMatch | S broadMatch O이면 O가 더 넓음; 서로 역관계 | 방향 표시; OWL subclass로 자동 변환 금지 |
| 연관 | skos:relatedMatch | 대칭적 연관 | 포함·동치 추론 금지 |
| 부분 중첩 | 프로젝트 local:overlapsConcept | 일부 공통 외연, 어느 방향 포함도 일반 보장 안 함 | 명시적인 정의 및 범위가 있을 때 검색용 |
| 조건부 관계 | 프로젝트 local:applicableUnder / 별도 규칙 객체 | 전제 φ일 때만 결론 | 조건 평가 없는 전역 공리 발행 금지 |
| 역사적 교체 | deprecated/replacedBy/consider 기록 | 버전 이동 안내 | 과거 주장 보존; 현재 동치 아님 |

SKOS 표준의 mapping properties는 OWL 동치와 다른 의미를 가지며, exactMatch는 대칭·추이이고 closeMatch에는 추이가 부여되지 않는다. exactMatch를 연쇄하면 직접 검토하지 않은 개념 연결도 가능하므로 프로젝트 검색 정책상 경로와 버전을 검사한다. 클래스 자체와 SKOS concept(용어집 개념 노드)를 동일 개체로 강제하지 않고, 대응 개념 노드에서 클래스를 참조하는 방식을 권고한다. 출처: Miles & Bechhofer 편집, W3C Recommendation, 2009, §§10.4, 10.6.8, https://www.w3.org/TR/skos-reference/ ; OWL 출처: https://www.w3.org/TR/owl2-direct-semantics/

동치 공리에는 일반 OWL 의미론상 확률이 붙지 않는다. 예컨대 owl:equivalentClass 공리에 confidence=0.55라는 annotation을 붙여도 표준 OWL 해석은 동치를 55%만 적용하지 않는다. 공리가 포함된 모델은 동치 조건 자체를 만족해야 하며 annotation은 Direct Semantics의 논리적 의미에서 제외된다. 그러므로 미승인 동치 후보를 실제 트리플로 활성 그래프에 넣지 않는다. 출처: https://www.w3.org/TR/owl2-direct-semantics/ ; https://www.w3.org/TR/owl2-syntax/

### 1.2 제조 분야에서의 대표 오정렬 (아래는 설계용 합성 예시, 외부 실측 사례가 아님)

| A의 용어 | B의 용어 | 점검할 차이 | 가능한 결과 |
|---|---|---|---|
| 설비 (Equipment) | 공정 (Process) | 지속하는 설비 자산과 시간상 발생하는 공정 | 불일치, 같은 이름이 아니어도 상위 개념 차이 검사 |
| 작업지시 (Work order) | 실행된 생산 배치 (Executed batch) | 계획 정보와 실제 발생 사건 | 실현/참조 관계, 동치 금지 |
| 설비 상태 (Equipment state) | 상태 센서 측정값 (State observation) | 실제 상태와 관측 기록 | 관측 대상 관계, 동치 금지 |
| 라인 정지 (Line stoppage) | 무부하 대기 (Idle) | 의도된 대기와 재료 부족 등 조건부 정지 | 조건부 매핑, 정의 차이에 따라 불일치 |
| 정시율 (On-time rate) | OTIF (On time in full) | 납기·완납 조건 및 분모 | metricDefinition 비교, 자동 동치 금지 |
| 잔류 수분 (Residual moisture) | 함수율 (Moisture content) | 건량/습량 기준, 질량/비율 단위 | 조건부 환산 규칙, 속성 동치 금지 |
| 레시피 설정 (Setpoint) | 측정 온도 (Measured temperature) | 의도한 목표와 관측값 | 연관, 별도 속성 |
| transports(A,B) | transportedBy(B,A) | 인자 순서·정의 | 검증 시 inverseOf, equivalentProperty 아님 |
| 부품 종류 (Part type) | 설비 인스턴스 ID (Asset instance) | 클래스/개체 구분 | 타입 불일치로 거절 |
| 한 회사의 장비 코드 X1 | 다른 회사의 장비 코드 X1 | 식별자 발급자·유효 기간·현물 | 개체 동일성 증거 없으면 후보 |

위 예시의 분류 원리는 OWL/SKOS 표준에 따른 설계 제안이다. 제조 참조 온톨로지의 맥락: Kulvatunyou, Drobnjakovic, Ameri, Will, Smith (2022), The Industrial Ontologies Foundry (IOF) Core Ontology, FOMI 2022, https://www.nist.gov/publications/industrial-ontologies-foundry-iof-core-ontology ; IOF 공개 버전 예시 https://spec.industrialontologies.org/portal/release/202603/core/CoreOntology.html ; W3C https://www.w3.org/TR/owl2-direct-semantics/

**제조 맥락에서 상위 개념을 재사용하는 근거:** IOF Core 연구는 BFO 상위 체계와 제조 중간 수준 온톨로지를 연결하는 계층형 개발을 기술했다. NIST의 Drobnjakovic, Shao, Nikolov, Kulvatunyou, Frechette, Srinivasan (2023), Towards Ontologizing a Digital Twin Framework for Manufacturing은 ISO/IEC 21838 계열 및 ISO 23247 계열을 바탕으로 제조 디지털 트윈의 온톨로지화를 제안한다. 공통 상위 개념을 쓰는 것은 정렬 후보의 타입 검증에 유용한 설계이나 자동 매핑 정확도를 보장하는 실험 결과는 아니다. 실제 본 제품에서 IOF 사용에 따른 precision 상승폭: not found. 출처: https://www.nist.gov/publications/industrial-ontologies-foundry-iof-core-ontology ; https://www.nist.gov/publications/towards-ontologizing-digital-twin-framework-manufacturing

### 1.3 식별자와 버전

권고: 클래스/속성/개체의 내부 참조는 (원본 IRI, 원본 ontology IRI, release/version IRI, entity type, artifact SHA-256)로 구성한다. 라벨은 ko/en 언어 태그가 있는 별칭이고 정체성 키가 아니다. RDF의 IRI 및 언어 태그 리터럴, OWL의 ontology/version IRI 명세가 근거다. SHA-256 기록은 본 보고서의 재현성 제안이다. 출처: https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/owl2-syntax/

같은 IRI를 유지하되 정의를 바꾼 잘못된 버전이 실제로 들어올 수 있다고 가정하고 정의·논리 공리·상위 클래스·도메인/레인지·단위·기수·폐기 상태의 diff를 구한다. 변경이 본질적이면 기존 매핑을 stale로 이동한다. OBO Foundry 원칙 19는 의미가 실질적으로 달라질 때 새 IRI를 부여하는 정책 및 폐기·대체 표식을 권장/요구한다. 이는 생의학 관리 정책이며 제조에 채택하는 것은 본 보고서의 권고다. 출처: https://obofoundry.org/principles/fp-019-term-stability.html ; https://github.com/OBOFoundry/OBOFoundry.github.io/blob/master/principles/fp-004-versioning.md

유효 시간이 겹치지 않는 두 버전의 서로 다른 주장은 동시에 현재 사실로 병합하지 않는다. 과거 결정 재현은 해당 당시 원본 및 매핑 버전으로 수행하고 최신 정보 조회와 분리한다. 원본 그래프는 바꾸지 않으며 판정 이력을 새로운 revision으로 추가한다.

## 2. SSSOM 중심의 매핑 원장과 사전 검토 화면

Matentzoglu, Balhoff, Bello 등 (2022), A Simple Standard for Sharing Ontological Mappings (SSSOM), Database 2022, baac035. DOI: https://doi.org/10.1093/database/baac035 . 논문은 매핑 표현의 불충분한 메타데이터 문제와 간결한 표준을 다룬다. SSSOM 1.0 공개 명세를 고정 대상으로 선택한다(개발 버전과 혼용하지 않음): https://mapping-commons.github.io/sssom/1.0/ ; 클래스 필드: https://mapping-commons.github.io/sssom/1.0/Mapping/

### 2.1 데이터 계약: 표준 필드와 로컬 확장 분리

다음은 SSSOM 교환 데이터 및 제품 필수 프로파일이다. 모든 항목이 SSSOM 표준에서 필수인 것은 아니다. 표준에서 선택 가능한 항목도 논리 승격 목적에는 프로젝트가 필수로 요구한다. 표준 필드 근거: https://mapping-commons.github.io/sssom/1.0/Mapping/ ; https://mapping-commons.github.io/sssom/1.0/ ; https://doi.org/10.1093/database/baac035

| 구분 | SSSOM 표준 필드(또는 세트 메타데이터) | 제품 규칙 |
|---|---|---|
| 양 끝 | subject_id, object_id, subject_type, object_type | CURIE 확장 후 IRI·타입 검증 |
| 가독성 | subject_label, object_label | 원어와 번역 표시, 번역만으로 동치 불가 |
| 관계 | predicate_id, predicate_modifier | 술어·방향·부정 여부를 화면과 내보내기에서 보존 |
| 출처 버전 | subject_source, object_source, subject_source_version, object_source_version | 실제 고정 릴리스와 대조; 불일치 격리 |
| 작성·검토 | author_id, reviewer_id, creator_id | 작성/검토 주체 구분, 독립 승인 필요 |
| 근거 종류 | mapping_justification | SEMAPV 용어: lexical, semantic, logical, manual review 등 |
| 출처 상세 | mapping_source, mapping_provider, see_also, comment, curation_rule | 문서 원문·페이지·근거 구절 링크와 규칙 연결 |
| 도구 | mapping_tool, mapping_tool_version, similarity_score, similarity_measure | 원시 점수를 보정된 확률과 구별 |
| 확신도 | confidence | 어떤 판정의 신뢰도인지 정의; 값 없이 자동 확정하지 않음 |
| 매핑 시점 | mapping_date, publication_date | 시간·발행 기준일 분리 |
| 관계 기수 | mapping_cardinality | 매핑 1:1, 1:n 등 표현; OWL의 cardinality restriction과 혼동 금지 |
| 세트 정보 | mapping_set_id, mapping_set_version, curie_map, license | 매핑 릴리스 및 재사용 권한을 기록 |
| 로컬 확장 | mapping_assertion_id, revision_id, subject_artifact_hash, object_artifact_hash, status | append-only 원장. SSSOM 필드라고 주장하지 않음 |
| 로컬 확장 | evidence_ids, quote_locator, evidence_hash, context_rule_id, valid_from, valid_until | 문장/표/측정의 단위·범위·조건·근거 버전 |
| 로컬 확장 | raw_score, calibrated_probability, calibration_model_id, decision_reason, bridge_axiom_id | 후보 점수와 승인·공리·이력 연결 |

SSSOM의 매핑 justification은 판단 경로를 기록하는 것이지 항상 증명 자체인 것은 아니다. 동일 매핑에 여러 근거/정당화가 있을 수 있으므로 원장에서는 매핑 식별자와 근거별 행 식별자를 분리한다. SSSOM 구현 가이드: https://mapping-commons.github.io/sssom/1.0/matching-tool-implementation-guide/ ; confidence 설명: https://mapping-commons.github.io/sssom/dev/confidence-model/ . 개발 문서의 기본값 처리와는 별도로 본 프로젝트는 미기재 confidence를 unknown으로 판정하며 자동 논리 승격을 금지한다. SSSOM의 predicate_modifier=Not은 해당 매핑 주장에 대한 부정으로 보존하며, 곧바로 클래스 배타 공리로 해석하지 않는다. https://mapping-commons.github.io/sssom/1.0/Mapping/ ; https://mapping-commons.github.io/sssom/dev/confidence-model/

조건부 매핑의 주의: 2022 SSSOM 논문의 Limitations에서 무조건적 대응을 주된 설계 범위로 삼고, 문맥을 관계 자체 또는 복합 표현으로 기록하는 방안을 논의했다. 따라서 예를 들어 '동일 압력·온도에서만 환산 가능'을 comment에 숨긴 채 exactMatch/equivalentClass로 내보내서는 안 된다. 프로젝트의 조건 노드에 φ(단위·재료·가동 모드·범위·버전)를 형식적으로 기록하고 승인된 조건이 평가될 때만 별도 규칙으로 사용한다. 일반적인 조건부 매핑의 상호 운용 표준 구현과 제조 현장 검증 성적: not found. 출처: https://doi.org/10.1093/database/baac035 (Discussion and limitations) ; https://www.w3.org/TR/owl2-direct-semantics/

### 2.2 원장·검색·브리지 그래프 분리

RDF 1.1은 이름 있는 그래프와 기본 그래프를 가진 데이터셋을 정의한다. PROV-O는 Entity, Activity, Agent 및 wasDerivedFrom, wasGeneratedBy, wasAttributedTo 등의 계보 관계를 제공한다. SHACL은 데이터 그래프를 선언된 제약으로 검사하는 언어다. 출처: Cyganiak, Wood, Lanthaler 편집, W3C RDF 1.1 Concepts 2014, https://www.w3.org/TR/rdf11-concepts/ ; Lebo, Sahoo, McGuinness 편집, W3C PROV-O 2013, https://www.w3.org/TR/prov-o/ ; Knublauch, Kontokostas 편집, W3C SHACL 2017, https://www.w3.org/TR/shacl/

이를 적용한 권고 그래프는 다음과 같다.

~~~mermaid
flowchart LR
  A[원본 온톨로지 A 버전 고정] --> C[후보 매핑 생성]
  B[원본 온톨로지 B 버전 고정] --> C
  C --> M[SSSOM 매핑 원장 및 PROV 근거]
  M --> V[타입·버전·출처·조건 검토]
  V -->|근사·보류·역사| S[검색 확장 그래프]
  V -->|승인된 논리 후보| G[임시 브리지 병합]
  G --> R[OWL 추론·충돌·보수성 검사]
  R -->|실패·미결| Q[격리·근거 보존]
  R -->|통과| P[버전 있는 활성 브리지]
  S --> E[검색 및 주장 검증]
  P --> E
  M --> E
~~~

실제 매핑을 주장 객체로 표현한다. 아래 TriG는 **예시 전용** 가상 URI로 작성한 것으로, 실제 출처 URL이나 측정값이 아니다. 후보 술어를 값으로 기록하고 원본 엔티티 사이에 동치 트리플을 생성하지 않는 점이 핵심이다.

~~~trig
@prefix ex: <https://example.invalid/research/> .
@prefix a: <https://example.invalid/a/> .
@prefix b: <https://example.invalid/b/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:mappings-v2 {
  ex:m056-r1 a ex:MappingAssertion, prov:Entity ;
    ex:subject a:Job ;
    ex:predicate owl:equivalentClass ;
    ex:object b:Order ;
    ex:subjectVersion "v1" ;
    ex:objectVersion "v2" ;
    ex:status ex:Stale ;
    ex:rawScore "0.98"^^xsd:decimal ;
    prov:wasDerivedFrom ex:oldDefinition ;
    prov:wasGeneratedBy ex:matchingRun17 .
  ex:m056-r2 a ex:MappingAssertion, prov:Entity ;
    ex:subject a:Job ;
    ex:predicate skos:relatedMatch ;
    ex:object b:Order ;
    ex:subjectVersion "v2" ;
    ex:objectVersion "v2" ;
    ex:status ex:Pending ;
    prov:wasDerivedFrom ex:newDefinition ;
    prov:wasRevisionOf ex:m056-r1 .
}
~~~

주의: graph name만으로 provenance 또는 권한이 자동 보장되지는 않는다. 임포트와 SPARQL 기본 그래프가 활성 브리지와 후보 원장을 무차별 union하지 못하도록 애플리케이션에서 제한하고, 추론 엔진 입력 manifest에 승인 공리 파일·imports closure만 넣는다. PROV-O/SHACL/RDF 설계 근거: https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/rdf11-concepts/

### 2.3 사용자에게 합치기 전에 보여야 할 카드

권고 사전 검토 화면(실제 값이 아닌 예시):

| 필드 | 예시 |
|---|---|
| 매핑 ID / revision / 상태 | M-0056@r2 / stale 또는 pending |
| 왼쪽 | A:Job @v1, ko 작업지시, en work order, owl:Class |
| 오른쪽 | B:Order @v2, ko 주문, en order, owl:Class |
| 주장 | A:Job owl:equivalentClass B:Order, 양방향 |
| 원래 의미와 신규 의미 | 계획 → 실행으로 변경 의심; diff와 원문 정의 나란히 |
| 근거 | 근거 카드 ID, 출처 URL, 문서 버전/페이지, 승인자, 반대 근거 |
| 점수 | 예시 raw 0.98; calibrated probability unknown |
| 실행 영향 | 현재 v2 병합 시 A:Job과 B:Order가 불충족 예상, 설명 공리 |
| 선택 | 보류 / 거절 / 검색 전용 / 관계 수정 / 승인 후 sandbox 재검증 |

상태는 proposed → reviewed → staged → accepted 또는 rejected/quarantined/stale → superseded의 전이를 기록한다. 삭제로 상태를 숨기지 않는다. 조건 불명·버전 불명·출처 불명은 별도의 불명값이며, 거절과 동일하지 않다. 동일 매핑에 반대 근거가 들어오면 기존 승인도 재판정 대기로 전환한다. 이 화면과 전이는 본 보고서의 제안이다. 근거 표준: https://mapping-commons.github.io/sssom/1.0/ ; https://www.w3.org/TR/prov-o/ ; https://oaei.ontologymatching.org/2025/results/conference/

## 3. 평가 수식: 매핑 정확도, 논리 안전, 확신도, 독립 근거 판정

### 3.1 정답 단위와 precision/recall

정답은 엔티티 쌍이 아니라 (s, r, o, v_s, v_o, polarity, scope)인 관계 타입 포함 주장이다. 예를 들어 A ⊑ B를 찾고 A ≡ B로 출력하면 정확한 relation 기준에서는 오답이다. 대칭 술어는 ID 정렬로 중복 제거하고, 역술어는 방향을 뒤집어 동등한 표준 표기로 정규화하되 조건·버전이 다르면 합치지 않는다. 이는 OAEI 전통적 relation-aware 비교를 확장한 제안이다. 출처: https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html ; https://oaei.ontologymatching.org/2025/results/conference/

M = 평가할 고유 예측 매핑 집합, G = 독립 전문가가 확인한 정답 매핑 집합, J = 판단을 마친 후보 집합. 완전한 정답지일 때 M, G를 직접 비교한다. 부분 정답지라면 먼저 M∩J로 제한한 결과와 unjudged 비율을 함께 보고하고, 미판정 후보를 무조건 FP 또는 TN으로 처리하지 않는다. 정답 집합과 쿼리·문서 버전을 고정한다. OAEI는 트랙별 필터와 reference 조건을 명시한다. IR 부분 정답지 근거: https://trec.nist.gov/data/reljudge_eng.html ; https://aclanthology.org/2022.findings-emnlp.347/

$$
TP=|M\cap G|,\quad FP=|M\setminus G|,\quad FN=|G\setminus M|
$$
$$
P=\frac{TP}{TP+FP},\quad R=\frac{TP}{TP+FN},\quad
F_1=\frac{2PR}{P+R}=\frac{2TP}{2TP+FP+FN}
$$
$$
F_\beta=\frac{(1+\beta^2)PR}{\beta^2P+R}
$$

TP, FP, FN은 고유 매핑 주장 수(건), P/R/F는 무차원 [0,1] 또는 ×100%이다. β<1이면 precision을 더 중시한다. 분모가 0이면 본 제품에서는 NA로 표시하고, 별도의 평가 규칙에서 0 처리 시 사전 고정·공개한다. OAEI Conference의 F0.5, F1, F2 및 micro 계산 근거: https://oaei.ontologymatching.org/2025/results/conference/

관계 r, 도메인 d, 언어 조합 l, 버전 전이 v, 엔티티 종류 t별로 TP/FP/FN과 F1을 계산한다. micro는 건수 합계, macro는 정의 가능한 그룹별 점수의 산술평균:

$$
P_{\mathrm{micro}}=\frac{\sum_g TP_g}{\sum_g(TP_g+FP_g)},\quad
R_{\mathrm{micro}}=\frac{\sum_g TP_g}{\sum_g(TP_g+FN_g)},\quad
F_{1,\mathrm{macro}}=\frac{1}{|H|}\sum_{g\in H} F_{1,g}
$$

g는 그룹, H는 사전 정한 평가 가능한 그룹 집합이다. macro F1을 macro P/R의 조화평균으로 다시 산출하지 않는다. 실패 실행이나 무출력 그룹의 처리 방식을 별도 표기한다. 관계 혼동행렬 C_{ij}는 독립 정답 관계 i를 예측 j로 낸 건수로 기록하며 no-map/abstain과 unknown을 구분한다. 특히 동치 과잉 승격 비율을 추가한다.

$$
E_{\mathrm{falseEq}}=
\frac{|\{m\in M:r_m=\equiv,\ m\notin G\}|}
{|\{m\in M:r_m=\equiv\}|}
$$

이는 승인된 동치 중 잘못된 비율(동치 관계 precision의 보수)이다. 정답 미판정은 따로 집계한다. 운영상 고위험 지표이며 OAEI가 이 이름으로 보고했다는 뜻은 아니다. 관련 출처: https://oaei.ontologymatching.org/2025/results/conference/ ; https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html

### 3.2 포함·중첩의 부분점수는 보조지표

OAEI 2025 Beyond Equivalence의 isAmong은 분류체계에서 대응을 상대 체계의 하위 클래스 집합으로 바꿔 집합 겹침에 따라 부분점수를 부여한다. 정확한 술어를 틀린 경우도 일부 의미를 포착하면 보상할 수 있다. 본문에서 개념을 재표현하면 클래스 c의 예측 집합 S_M(c), 기준 집합 S_G(c)에 대해:

$$
P_c^*=\frac{|S_M(c)\cap S_G(c)|}{|S_M(c)|},\quad
R_c^*=\frac{|S_M(c)\cap S_G(c)|}{|S_G(c)|},\quad
F_c^*=\frac{2P_c^*R_c^*}{P_c^*+R_c^*}
$$

출발/도착 양쪽의 클래스 점수를 평균한다. 구체적인 집합 생성과 빈 집합 처리·집계는 공식 구현/프로토콜을 고정해 재현해야 하며, 위 식은 공식 설명에 따른 개념적 수식이다. 정확한 구현의 모든 예외 규칙 검증: not found. 출처: https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html ; Abd Nikooie Pour 등 (2025), OM 2025, CEUR-WS 4144, §4.11, https://ceur-ws.org/Vol-4144/om2025-oaei-paper0.pdf

권고: isAmong F1*는 검색/분류의 근사 대응 유용성만 보여준다. F1*가 높아져도 거짓 owl:equivalentClass를 활성 공리로 발행할 수 없다. 일반 OWL 관계·조건·측정값·시간 의존성을 모두 isAmong으로 평가하는 검증 근거: not found.

### 3.3 consistency, coherence, conservativity

원본 O_A^v, O_B^w의 imports closure를 고정한다. L은 승인 후보 논리 공리 집합이다.

$$
O_0=O_A^v\cup O_B^w,\qquad O_M=O_0\cup L
$$
$$
\operatorname{Cons}(O)=\mathbf{1}[\exists I:I\models O]
$$
$$
U(O)=\{C\in N_C(O)\setminus\{\text{owl:Nothing}\}:O\models C\sqsubseteq\bot\}
$$
$$
\Delta U=U(O_M)\setminus U(O_0),\quad
u_{\rm new}=\frac{|\Delta U|}{|N_C(O_0)\setminus(\{\text{owl:Nothing}\}\cup U(O_0))|}
$$

N_C는 고정된 검사 대상 named class 집합, ⊥는 공집합 클래스, I는 해석. |ΔU|는 새 불충족 클래스 수(건), u_new는 이전에 충족 가능했던 클래스 중 새 불충족 비율. 불일치 ontology의 고전 논리 함의는 판정을 의미 없게 하므로 Cons=0이면 즉시 fail, 이후 수치를 NA로 둔다. O_A, O_B 자체와 O_0를 먼저 각각 검사한다. O_0가 불충족이거나 일관성이 없으면 원인을 원본 문제/공유 IRI 충돌/공통 imports 차이로 별도 보고하고 무리하게 baseline 공제하지 않는다. 프로젝트 기본은 O_0 coherent 요구; 의도적으로 bottom인 예외를 사전 명시할 때만 별도 관리한다. OWL 의미론: https://www.w3.org/TR/owl2-direct-semantics/ ; OAEI coherence 평가: https://oaei.ontologymatching.org/2025/results/anatomy/ ; https://oaei.ontologymatching.org/2025/results/conference/

**일관성(consistency)과 클래스 정합성(coherence)은 구분한다.** 개체가 없는 클래스가 공집합으로 강제되어도 온톨로지 모델이 존재할 수 있다. 그 클래스에 실제 개체가 반드시 속한다는 공리까지 있으면 일관성 문제가 된다. 따라서 전체 reasoner의 isConsistent만 확인하면 부족하다. 의미론 출처: https://www.w3.org/TR/owl2-direct-semantics/

보수성 검사: Σ_i는 원본 O_i의 검사 대상 명명 클래스 서명. 다음은 named subsumption에 대한 실무 근사다.

$$
\Delta E_i=\{(C,D)\in\Sigma_i^2:C\ne D,\ O_M\models C\sqsubseteq D,\ O_i\not\models C\sqsubseteq D\}
$$
$$
V_{\rm unexpected}=\bigcup_i(\Delta E_i\setminus W_i)
$$

W_i는 승인 전에 별도로 검토한 의도된 새로운 함의 목록. 개수는 고유 순서쌍(건)으로 집계하고 동일 순서쌍을 중복 집계할지 명시한다. 이 검사는 원래 서명 위의 모든 가능한 복합식을 다루는 완전한 conservative extension 판정이 아니라 제한된 탐지다. 속성 포함, 배타, inverse, ABox 및 핵심 SPARQL 질의의 변경도 별도로 테스트한다. 새 함의가 실제로 옳을 수도 있으므로 무조건 잘못이라고 단정하지 않고 의도한 예외로 승인을 받는다. Solimando, Jiménez-Ruiz, Guerrini (2014), Detecting and Correcting Conservativity Principle Violations in Ontology-to-Ontology Mappings, ISWC 2014, LNCS 8797, pp. 1–16, https://ora.ox.ac.uk/objects/uuid%3A79bc47a9-05e3-4801-bbce-18abacd3e574 ; https://doi.org/10.1007/978-3-319-11915-1_1 ; OAEI https://oaei.ontologymatching.org/2025/results/conference/

충돌 원인 설명: 최소 충돌 집합 J ⊆ O_M은 특정 잘못된 함의 φ에 대해 J ⊨ φ 이면서 모든 a∈J에 대해 J\{a} ⊭ φ인 부분집합이다(포함관계 최소이지 최소 원소 개수 보장은 아님). 각 J의 매핑 공리와 원래 근거 ID를 되돌려 보여준다. 복수의 원인이 있을 수 있으므로 하나만 없애도 안전하다는 보장은 없다. ROBOT 설명 도구 문서: https://robot.obolibrary.org/explain ; Jiménez-Ruiz & Cuenca Grau (2011), LogMap: Logic-Based and Scalable Ontology Matching, ISWC 2011, https://doi.org/10.1007/978-3-642-25073-6_18 ; https://www.cs.ox.ac.uk/isg/tools/LogMap/

제안하는 복구 최적화는 승인되지 않은 L의 부분집합 중 안전 제약을 만족하면서 제거 비용을 최소화하는 것이다.

$$
L^*=\arg\min_{L'\subseteq L}\sum_{m\in L\setminus L'} w_m
\quad\text{s.t.}\quad \operatorname{Cons}(O_0\cup L')=1,\ |\Delta U|=0,\ |V_{\rm unexpected}|=0
$$

w_m≥0은 제거 비용(무차원 프로젝트 점수)이며 신뢰·영향·전문가 승인 등을 반영할 수 있다. 제약 조건에 부합하는 해라도 사실적 정확성을 보장하지 않는다. 실제 구현은 최적성 또는 완전성이 보장되는지 별도 기록하고, 사용자가 잠근 원본 공리나 기존 승인 공리를 자동 수정하지 않는다. 삭제한 매핑도 rejection/repair revision으로 남겨야 한다. 근거: LogMap/보수성 복구 연구 위 URL. 제안 최적화와 제품 실험 결과는 구분한다.

### 3.4 충돌·근거 완전성 지표와 hard gate

H를 독립 정답지에 표시된 의도적 유해 매핑/유해 매핑 집합 목록, Flag를 도구가 올바르게 격리한 목록으로 놓는다. 대조군 안전 매핑 집합 S 역시 사전 봉인한다.

$$
R_{\rm conflict}=\frac{|H\cap Flag|}{|H|},\quad
R_{\rm safeKeep}=\frac{|S\cap Accepted|}{|S|},\quad
FPR_{\rm quarantine}=\frac{|S\cap Flag|}{|S|}
$$
$$
P_{\rm provenance}=\frac{|\{m\in Accepted:\operatorname{complete}(m)\}|}{|Accepted|}
$$

complete(m)은 두 버전+IRI+술어/부정+원본 근거 locator+검토자+판정 이유+브리지 공리 추적 링크가 모두 해석 가능하고 원본 스냅샷과 일치하는 경우에만 1이다. 파일·근거 해시까지 검증한다. 모두 무차원 비율, 분자는 주장 수/분모는 해당 집합 크기. 매핑 두 개 이상이 결합해야 생기는 충돌은 별도 케이스로 간주한다. repair가 일부 공리를 없애고 provenance 링크도 삭제한 경우 실패로 세며, 매핑 0건을 내는 공허한 방법은 안전 매핑 recall/coverage로 적발한다. 수식은 본 제품 판정 계약 제안이며 근거: https://www.w3.org/TR/prov-o/ ; https://mapping-commons.github.io/sssom/1.0/ ; https://oaei.ontologymatching.org/2025/results/conference/

### 3.5 confidence calibration: 유사도, 사람 간 합의, 확률 분리

raw score s_i는 모델 내부 점수로, 표기상 0~1이어도 맞을 확률이라고 가정하지 않는다. p_i = Pr(y_i=1 | s_i, relation, domain, context)는 별도 보정기를 거친 예측 확률, y_i∈{0,1}은 독립 판정에서 해당 **술어·방향·버전·조건까지 맞음**인지 여부이다. 미판정은 보정 표본에서 제외하고 비율을 보고한다. Brier, log loss 및 ECE를 제안한다.

$$
BS=\frac{1}{n}\sum_{i=1}^{n}(p_i-y_i)^2,\quad
NLL=-\frac1n\sum_i[y_i\log p_i+(1-y_i)\log(1-p_i)]
$$

BS는 이진 단일 양성 확률 기준의 Brier score [0,1]로 원 논문의 범주 합산식과 스케일이 다를 수 있다. n은 독립 판정 완료된 평가 예측 수, NLL은 자연로그 기준 nats/판정(확률은 무차원, log(0)은 무한대; 구현에서 clipping 시 값 공개). Brier (1950), Verification of Forecasts Expressed in Terms of Probability, Monthly Weather Review 78(1), 1–3, https://doi.org/10.1175/1520-0493%281950%29078%3C0001%3AVOFEIT%3E2.0.CO%3B2 ; Guo, Pleiss, Sun, Weinberger (2017), On Calibration of Modern Neural Networks, ICML, PMLR 70:1321–1330, https://proceedings.mlr.press/v70/guo17a.html

확률 구간 B_k를 사전 정의한 K개의 bin으로 나눠, 빈 bin의 가중치는 0으로 둔다.

$$
\operatorname{acc}(B_k)=\frac{\sum_{i\in B_k} y_i}{|B_k|},\quad
\operatorname{conf}(B_k)=\frac{\sum_{i\in B_k}p_i}{|B_k|},\quad
ECE=\sum_{k=1}^K\frac{|B_k|}{n}|\operatorname{acc}(B_k)-\operatorname{conf}(B_k)|
$$

ECE는 무차원 [0,1]. 이진 positive-event calibration을 측정하며 다중 분류에서는 관계별 one-vs-rest 보정과 top-label correctness 보정을 구분한다. n 및 bin별 표본 수와 reliability diagram을 함께 제공한다. 데이터 편향과 bin 방식에 따라 값이 달라질 수 있으므로 ECE 하나만 쓰지 않는다. Guo 등 2017의 calibration·temperature scaling 근거: https://proceedings.mlr.press/v70/guo17a.html

로짓 z_i가 있는 경우 예시 temperature scaling:

$$
p_i=\sigma(z_i/T)=\frac{1}{1+\exp(-z_i/T)},\qquad T>0
$$

T는 무차원, 검증 데이터 NLL을 최소화해 추정한다. 다중 분류 관계별 확률은 softmax(z/T), 로짓이 없으면 적합한 단조 보정 또는 logistic 보정 후보를 비교한다. 순서형 점수와 사람 합의율을 분리한다. OAEI Conference 2025는 20명의 검토자 합의에 기반한 uncertain reference를 사용하지만, 7개 시스템 중 5개가 제출 confidence를 일률적으로 1.0으로 기록했다. 이것은 확률 보정의 근거가 아니다. 출처: https://oaei.ontologymatching.org/2025/results/conference/

임계값 τ에서 coverage = |{i:p_i≥τ}|/n, selective risk = Σ_{i:p_i≥τ}(1−y_i)/|{i:p_i≥τ}|. 실제 추론 승격은 확률 통과만으로 하지 않는다. 후보 랭킹과 검토 우선순위에 활용한다. false equivalence 비용을 C_FP, 기회를 놓친 비용을 C_FN으로 놓을 때 단순 이진 기대 손실 비교에 따른 제안 임계값 τ = C_FP/(C_FP+C_FN) (둘 다 동일한 비용 단위). 이 식은 독립이고 일정 비용이라는 단순 가정하의 결정 규칙이다. 실제 제조 손실 기반 C_FP/C_FN 및 보정 점수 범위: not found. 안전 제약은 기대 비용보다 우선한다.

## 4. 공개 벤치마크 실증: OAEI 2025

### 4.1 출처와 평가 조건

공식 캠페인 https://oaei.ontologymatching.org/2025/ , 공식 결과(사용자 지정 seed) https://oaei.ontologymatching.org/2025/results/ 를 검증했다. 종합 보고: Mina Abd Nikooie Pour, Eva Blomqvist, Pedro Giesteira Cotovio, Adrien Coulet, Lucas Ferraz, Sven Hertling, Sarika Jain, Ernesto Jiménez-Ruiz, Felix Kraus, Patrick Lambrix, Huanyu Li, Ying Li, Xianhao Liu, Pierre Monnin, Heiko Paulheim, Catia Pesquita, Abhisek Sharma, Pavel Shvaiko, Marta Silva, Guilherme Sousa, Cássia Trojahn, Jana Vataščinová, Beyza Yaman, Ondřej Zamazal, Lu Zhou (2025), Results of the Ontology Alignment Evaluation Initiative 2025, 20th International Workshop on Ontology Matching, ISWC 2025, CEUR-WS Vol. 4144, pp. 105–139. https://ceur-ws.org/Vol-4144/om2025-oaei-paper0.pdf ; https://ceur-ws.org/Vol-4144/ . 공식 논문 Table 9, 10, 15, 23, 25 등을 원표 이미지로도 대조했다. 웹 결과는 preliminary 표기를 포함한다. 표의 F1 및 P/R은 각 트랙 집계방식대로이며, 제출자가 직접 제공한 실행 결과와 주최 측 실행을 구분한다. 많은 트랙에서 MELT 사용, 일부 별도 플랫폼/제출 방식이 있다. 시스템 결과는 대회 조건에 대한 실증이지 모든 도메인에서 재현된 보장이 아니다. 출처: https://oaei.ontologymatching.org/2025/ ; https://oaei.ontologymatching.org/2025/results/

### 4.2 Anatomy: 클래스 동치 및 coherence

사람 NCI 해부학과 마우스 해부학의 매핑으로 공식 캠페인은 각각 3304, 2744 클래스를 기술한다. 동치 외의 매핑 및 일부 trivial namespace 대응은 성능 계산에서 제외되었고 coherence 검사는 Pellet으로 실행했다. 다음은 종합 논문 Table 9 및 공식 트랙의 선택 행이다. 단위: runtime 초(s), P/R/F/recall+ 무차원. recall+는 정규화 라벨이 같지 않은 non-trivial 정답 대응에 대한 recall이다. 출처: https://oaei.ontologymatching.org/2025/anatomy/ ; https://oaei.ontologymatching.org/2025/results/anatomy/ ; https://ceur-ws.org/Vol-4144/om2025-oaei-paper0.pdf

| 방법 | P | R | F1 | Recall+ | coherent | 시간(s) |
|---|---:|---:|---:|---:|---|---:|
| Matcha | 0.951 | 0.931 | 0.941 | 0.820 | 아니오 | 47 |
| Agent-OM | 0.959 | 0.883 | 0.920 | 0.698 | 아니오 | not found (표에 미기재) |
| ALIN | 0.942 | 0.884 | 0.912 | 0.700 | 아니오 | 1004 |
| LogMapLLM | 0.964 | 0.842 | 0.899 | 0.588 | 예 | 500 |
| LogMap-Bio | 0.885 | 0.911 | 0.898 | 0.766 | 예 | 1750 |
| LogMap | 0.917 | 0.848 | 0.881 | 0.602 | 예 | 8 |
| LogMapKG | 0.917 | 0.848 | 0.881 | 0.602 | 예 | 9 |
| LogMapLt | 0.962 | 0.728 | 0.828 | 0.288 | 아니오 | 2 |
| StringEquiv | 0.997 | 0.622 | 0.766 | 0.000 | 아니오 | not found |

표에 포함되지 않은 참여 시스템도 있으며, 공식 결과의 전체 11개 참가 방법 중 coherence 통과는 LogMap, LogMapKG, LogMapBio, LogMapLLM의 4개이다(문자열 기준법은 참가 시스템 수에서 제외). 이 표에서 precision 0.997인 단순 기준법도 coherence는 실패했다. 정확도와 논리 안전성은 서로 대체되지 않는다. 시간은 동일 조건이 아닌 실행 방식도 포함하므로 비교에 제한이 있다. 출처: https://oaei.ontologymatching.org/2025/results/anatomy/ ; https://ceur-ws.org/Vol-4144/om2025-oaei-paper0.pdf

### 4.3 Conference: 클래스+속성, 일반 도메인, 새 함의

공식 rar2-M3 crisp reference는 7개 온톨로지 간 21개 정답 정렬을 대상으로 하며 클래스와 속성을 포함한다. 아래 P/R/F1은 공식 micro 기준이며 최고 F1 threshold를 사용 가능한 경우 적용했다. 불정합 정렬은 21개 중 unsatisfiable named class를 유발한 정렬 수, Conser는 보수성 위반 합계, Consist는 공식 표의 consistency principle violation 수(온톨로지 전체 inconsistency 횟수와 다른 지표)다. 출처: https://oaei.ontologymatching.org/2025/results/conference/ ; https://ceur-ws.org/Vol-4144/om2025-oaei-paper0.pdf (Table 10)

| 방법 | P | R | F1 | 불정합 정렬/21 | Conser | Consist |
|---|---:|---:|---:|---:|---:|---:|
| ALIN | 0.62 | 0.68 | 0.65 | 7 | 111 | 107 |
| LogMap | 0.76 | 0.56 | 0.64 | 0 | 21 | 0 |
| Matcha | 0.77 | 0.53 | 0.63 | 9 | 90 | 115 |
| Agent-OM | 0.64 | 0.59 | 0.61 | 8 | 101 | 136 |
| MDMapper | 0.69 | 0.50 | 0.58 | 3 | 81 | 39 |
| LogMapLt | 0.68 | 0.47 | 0.56 | 3 | 97 | 18 |
| LSMatch | 0.83 | 0.41 | 0.55 | 0 | 2 | 0 |
| StringEquiv | 0.76 | 0.41 | 0.53 | not found | not found | not found |

LogMap의 결과는 0건의 불정합이면서도 21건의 보수성 위반을 보고한다. LSMatch도 0건의 불정합이나 2건의 보수성 위반을 가진다. 주최 측은 새 함의 일부가 실제로 맞을 수 있음을 경고한다. 또한 LSMatch와 MDMapper는 이 트랙에서 속성 매핑을 생성하지 않았다. 단일 점수로 관계 품질을 평가하지 말라는 근거다. 출처: https://oaei.ontologymatching.org/2025/results/conference/ ; 세부 평가 https://oaei.ontologymatching.org/2025/results/conference/eval.html

### 4.4 Bio-ML: 동치와 subsumption를 구별하여 해석

Bio-ML 2025 공개 결과는 동치의 global matching(F1)과 local ranking(MRR 등)을 별개로 제공한다. Unsupervised는 전체 정답을 test로, semi-supervised는 정답의 30%를 훈련용으로 분리한 후 70%를 test로 삼는다. 순위 평가 test set은 양쪽에서 동일하다. 일부 시스템은 semi-supervised 조건에서도 학습 매핑을 사용하지 않고 평가받는다. 직접 제출은 주최 측이 명시한 trust-based 결과를 포함한다. 출처: https://liseda-lab.github.io/OAEI-Bio-ML/2025/index.html ; https://bio-ml.oaei-ml.org/2025/index.html

순위 평가: Q는 정답이 있는 랭킹 사례 수, rank_j는 j번째 사례의 올바른 대응이 처음 등장한 순위(1부터 시작; 미등장이면 역수 0).

$$
MRR=\frac{1}{Q}\sum_{j=1}^Q\frac1{rank_j},\quad
Hits@k=\frac{1}{Q}\sum_{j=1}^Q\mathbf{1}[rank_j\le k]
$$

Q는 랭킹 문제 수, k는 반환 후보 수, MRR/Hits@k는 무차원 [0,1]. 실제 reference의 후보 생성과 복수 정답 처리 규칙은 데이터셋을 따른다. MRR이 곧 글로벌 매핑 F1은 아니다. 출처: He, Chen, Dong, Jiménez-Ruiz, Hadian, Horrocks (2022), Machine Learning-Friendly Biomedical Datasets for Equivalence and Subsumption Ontology Matching, ISWC 2022, https://www.cs.ox.ac.uk/files/14099/BioML_ISWC_2022.pdf

2025 종합 논문 Table 15 선택 행(동치, global F1 / local MRR; '-'는 not found/미기재이며 0이 아님):

| 데이터셋(도메인) | 방법 | Unsupervised F1 | Unsupervised MRR | Semi-supervised F1 | Semi-supervised MRR |
|---|---|---:|---:|---:|---:|
| NCIT–DOID (질환) | LogMap-Bio* | 0.908 | - | 0.879 | - |
| NCIT–DOID | BERTMap | 0.883 | 0.959 | 0.856 | 0.960 |
| NCIT–DOID | BioGITOM | 0.755 | 0.913 | 0.918 | 0.890 |
| OMIM–ORDO (질환) | LogMap-Bio* | 0.715 | - | 0.703 | - |
| OMIM–ORDO | BERTMap | 0.646 | 0.880 | 0.617 | 0.891 |
| SNOMED–FMA (인체) | BERTMap | 0.790 | 0.944 | 0.792 | 0.965 |
| SNOMED–NCIT (약물) | LogMap-LLM* | 0.760 | - | 0.753 | - |
| SNOMED–NCIT (약물) | BERTMap | 0.730 | 0.969 | 0.796 | 0.971 |
| SNOMED–NCIT (신생물) | LogMap-LLM* | 0.782 | - | 0.754 | - |
| SNOMED–NCIT (신생물) | BERTMap | 0.643 | 0.954 | 0.650 | 0.962 |

* 해당 semi-supervised 평가에서 훈련 매핑 미사용. 출처: https://ceur-ws.org/Vol-4144/om2025-oaei-paper0.pdf (Table 15); https://liseda-lab.github.io/OAEI-Bio-ML/2025/index.html . 원표에서 저자가 강조한 값과 실제 숫자 비교가 어긋나는 경우 숫자 자체를 사용했다(예: 약물 semi-supervised F1 BERTMap 0.796, BioGITOM 0.786).

**Subsumption에 관한 별도 근거(2022 원 연구, 2025 성적과 혼동 금지).** He 등 (2022) Table 5의 BERTSubs(IC) 및 OWL2Vec*+RF는 상하위 대응의 local ranking을 평가했다. 다음 수치는 70% test 설정에서 확인한 원표 값이다.

| 데이터셋 | 방법 | MRR | Hits@1 | Hits@5 | Hits@10 |
|---|---|---:|---:|---:|---:|
| OMIM–ORDO | BERTSubs(IC) | 0.295 | 0.139 | 0.472 | 0.667 |
| NCIT–DOID | BERTSubs(IC) | 0.618 | 0.496 | 0.758 | 0.862 |
| SNOMED–FMA | BERTSubs(IC) | 0.622 | 0.490 | 0.788 | 0.878 |
| SNOMED–FMA | OWL2Vec*+RF | 0.743 | 0.626 | 0.900 | 0.944 |
| SNOMED–NCIT 약물 | BERTSubs(IC) | 0.476 | 0.281 | 0.715 | 0.900 |
| SNOMED–NCIT 신생물 | BERTSubs(IC) | 0.638 | 0.463 | 0.859 | 0.953 |

출처: He 등, 2022, ISWC 2022, Table 5, p.14, https://www.cs.ox.ac.uk/files/14099/BioML_ISWC_2022.pdf . 논문은 subsumption reference가 동치 매핑과 클래스 삭제 알고리즘을 사용하여 구성되었음을 설명한다. 2025 Bio-ML 결과의 별도 global subsumption P/R/F1 및 overlap, inverse별 P/R/F1: not found (조사한 2025 결과표는 동치 global/local 중심). 2022의 ranking 수치를 2025 global F1으로 전용하지 않는다. 출처: https://liseda-lab.github.io/OAEI-Bio-ML/2025/index.html ; https://ceur-ws.org/Vol-4144/om2025-oaei-paper0.pdf

### 4.5 Beyond Equivalence: 직접적으로 관련된 산업 분류 표준

2025 첫 트랙은 ECLASS–GPC, ECLASS–UNSPSC, ETIM–ECLASS, GPC–UNSPSC, GPC–UNSPSCplus의 산업 분류 5개 및 STROMA/TaSeR 5개를 사용했다. 공식 설명은 대부분의 방법이 비동치 관계 표현에 제한이 있고 MDMapper가 superclass/subclass/overlap을 다룬다고 보고한다. 이 자료는 제조 설비 물리 온톨로지 자체가 아니라 제품 분류 체계라는 전이 제한이 있다. 출처: https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html ; https://ceur-ws.org/Vol-4144/om2025-oaei-paper0.pdf (§4.11)

공식 웹 표의 macro-average, 단위 **%**. 전통적 F1은 정확한 관계가 포함된 대응을 보상하며 F1*는 isAmong 부분점수다. 아래 평균 F1은 평균 P/R로 다시 계산하지 않은 보고값이다.

| 시스템 | 산업 P | 산업 R | 산업 F1 | 산업 P* | 산업 R* | 산업 F1* | 10개 전체 F1 | 10개 전체 F1* | STROMA/TaSeR F1 | STROMA/TaSeR F1* |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LogMap | 24.60 | 5.02 | 6.29 | 10.98 | 8.52 | 8.64 | 13.99 | 19.62 | 21.69 | 30.61 |
| LogMap-bio | 36.49 | 5.03 | 7.88 | 10.85 | 8.35 | 8.49 | 19.31 | 17.92 | 30.73 | 27.34 |
| LogMap-kg | 32.86 | 5.03 | 7.47 | 10.85 | 8.35 | 8.49 | 16.62 | 18.59 | 25.78 | 28.69 |
| Matcha | 13.53 | 0.07 | 0.14 | 3.69 | 1.65 | 1.70 | 6.10 | 11.01 | 12.06 | 20.32 |
| MDMapper | 29.74 | 5.87 | 9.13 | 17.09 | 12.31 | 12.66 | 16.40 | 16.80 | 23.67 | 20.93 |

출처: https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html . 종합 논문 Table 23의 Avg ICS precision 중 LogMap 24.20, LogMapKG 32.06, Matcha 18.03은 웹 표의 24.60, 32.86, 13.53과 차이가 있다. 이 표에서는 공식 웹 결과의 수치로 일관되게 기록했고, 각 원자료의 결측/평균 처리 차이가 원인인지 확인하지 못했으므로 not found. 단일 통합 수치를 임의 계산하지 않았다. 출처 대조: https://ceur-ws.org/Vol-4144/om2025-oaei-paper0.pdf (Table 23); https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html

개별 쌍의 MDMapper 결과(공식 웹, %):

| 산업 분류 쌍 | P | R | F1 | P* | R* | F1* |
|---|---:|---:|---:|---:|---:|---:|
| ECLASS–GPC | 12.83 | 0.19 | 0.37 | 10.81 | 6.09 | 6.29 |
| ECLASS–UNSPSC | 11.56 | 0.11 | 0.21 | 11.86 | 5.04 | 5.56 |
| ETIM–ECLASS | 96.77 | 28.55 | 44.09 | 42.17 | 38.73 | 39.50 |
| GPC–UNSPSC | 13.73 | 0.29 | 0.56 | 16.35 | 8.75 | 9.07 |
| GPC–UNSPSCplus | 13.79 | 0.22 | 0.44 | 4.23 | 2.93 | 2.88 |

출처: https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html . ETIM–ECLASS의 상대적으로 높은 precision은 낮은 recall을 동반하고, 다른 산업 분류 쌍에 동일하게 적용되지 않는다. 주최 측의 원인 설명(분류 관점·세분화 차이와 동치 희소성)은 타당한 해석이나 모든 실패의 원인이 입증되었다는 뜻은 아니다. equivalence/subclass/superclass/overlap 각각의 개별 P/R/F1 공식 분리표: not found. 원시 alignment 및 reference가 확보되면 술어별 confusion matrix를 재계산하는 것을 권고한다.

### 4.6 Circular Economy: 제조 인접 도메인과 확신도 반례

CEON–BiOnto 및 CEON–MatOnto 두 쌍의 합산 micro 값. 2025 종합 보고 Table 22에서 확인한 P/R/F1(무차원). 공식 페이지의 표 일부는 JavaScript가 필요한 형태여서 논문 표 수치로 보완했다. 출처: https://oaei.ontologymatching.org/2025/results/ce/ ; https://ceur-ws.org/Vol-4144/om2025-oaei-paper0.pdf

| 방법 | 출력 매핑 수 | P | R | F1 |
|---|---:|---:|---:|---:|
| LogMap | 82 | 0.500 | 0.911 | 0.646 |
| Agent-OM | 81 | 0.469 | 0.844 | 0.603 |
| Matcha (0.9 threshold) | 85 | 0.459 | 0.867 | 0.600 |
| LogMapLt | 88 | 0.420 | 0.822 | 0.556 |

공식 주최자 보고에서 Matcha의 최고 가중치 매핑들은 false positive였고, threshold 0.9 적용으로 precision 0.149→0.459, F1 0.255→0.600, recall 0.867 유지였다. 0.9306의 최적 threshold에서 F1 0.61이라고 보고한다. 이는 threshold가 높을수록 모든 개별 판정이 더 정확해지는 보장이 없다는 실제 경고이며 threshold를 이 제품에 그대로 이식할 근거가 아니다. 출처: https://oaei.ontologymatching.org/2025/results/ce/

### 4.7 MultiFarm: 한영 전이의 한계, Knowledge Graph: 엔티티 타입별 성능

MultiFarm 2025 다른 온톨로지의 다국어 매칭 공식 웹 결과, 55×24 blind task 전체에 대한 실행 시간(분), P/R/F1. 같은 온톨로지 구조를 여러 언어로 번역한 쉬운 조건과 다른 독립 온톨로지를 구별했다. 터키어 및 힌디어 관련 리소스 확장도 보고한다. 출처: https://oaei.ontologymatching.org/2025/results/multifarm/

| 방법 | P | R | 공식 표 F1 | 시간(분) |
|---|---:|---:|---:|---:|
| LogMap | 0.87 | 0.10 | 0.18 | 약 6.7 |
| LogMapLt | 0.84 | 0.004 | 0.008 | 약 16.9 |
| LSMatch | 0.79 | 0.30 | 0.44 | 약 36 |
| Matcha | 0.26 | 0.25 | 0.26 | 약 408 |

LSMatch의 본문에는 macro 0.37, micro 0.43도 별도로 표시되므로 이 표의 0.44와 반올림/집계 차이를 구별한다. 정밀 원인은 not found. 본 보고서가 확인한 2025 다국어 자료에서 한영 제조 공정 용어 쌍의 독립 실측 정확도: not found. 출처: https://oaei.ontologymatching.org/2025/results/multifarm/

Knowledge Graph 2025의 일반 도메인 5개 태스크에 대한 논문 Table 25 평균 수치 중 선택 행. P/R/F1 중 F1만 정리했다. 클래스/속성/개체는 엔티티 종류이며, 동치/포함/역속성 같은 술어 종류와는 다른 분류임을 강조한다. 도구 미완료 조건을 괄호로 별도 보고하는 원표 기준, 본 행은 전체 태스크 평균.

| 시스템 | class F1 | property F1 | instance F1 | overall F1 |
|---|---:|---:|---:|---:|
| TIM | 0.95 | 0.97 | 0.88 | 0.88 |
| DogMa | 0.84 | 0.96 | 0.90 | 0.90 |
| LogMap | 0.80 | 0.00 | 0.78 | 0.77 |
| LSMatch | 0.74 | 0.71 | 0.59 | 0.60 |
| Matcha | 0.67 | 0.00 | 0.62 | 0.61 |

출처: https://ceur-ws.org/Vol-4144/om2025-oaei-paper0.pdf (Table 25); https://oaei.ontologymatching.org/2025/results/knowledgegraph/ . LogMap/Matcha가 이 트랙의 속성 매핑을 출력하지 않았다는 결과는 이 도구가 모든 데이터셋에서 속성 매핑이 불가능하다는 의미가 아니다. 개별 OWL inverseOf, subPropertyOf, domain/range 변환의 2025 F1: not found.

### 4.8 복합·다항 관계의 전이 제한

Complex 트랙은 일반 단순 정렬과 다른 복합 표현 정렬 평가(예: TED 기반 부분 유사성)를 제시한다. 공식 표의 예로 gbo-gmo의 CMatch(2025)는 correspondence P/R/F1 0.644/0.176/0.276이며 Matcha(2025)는 0.287/0.467/0.355 (공식 해당 표 기준)이다. 평가 척도가 다르므로 앞선 클래스 동치 점수와 단순 비교 금지. 출처: https://oaei.ontologymatching.org/2025/results/complex/

Pharmacogenomics 트랙은 n-ary tuple의 구성 요소가 있는 경우를 대상으로 했다. 주최자 결과는 LogMap 계열이 목표 tuple 정렬을 만들지 못했고 Matcha가 전체 세 태스크에서 out-of-memory, 단순화된 예시에서는 tuple 매핑을 출력했다고 보고한다. 런타임 오류도 있었다. 조건부 제조 주장(설비, 레시피, 상태, 단위, 시간, 결과) 같은 복합 레코드를 단순 이름 정렬만으로 동일한 주장으로 보는 것은 위험하다는 간접 근거다. 실제 제조 n-ary claim alignment 정확도: not found. 출처: https://oaei.ontologymatching.org/2025/results/pharmacogenomics/

### 4.9 공개 결과 및 데이터 접근 지도

| 2025 트랙 | 활용 | 공식 결과/데이터 접근 URL |
|---|---|---|
| Anatomy | 클래스 동치·coherence 회귀 | https://oaei.ontologymatching.org/2025/anatomy/ ; https://oaei.ontologymatching.org/2025/results/anatomy/ |
| Conference | class/property 및 보수성/불확실 정답 | https://oaei.ontologymatching.org/2025/results/conference/ ; https://oaei.ontologymatching.org/2025/results/conference/eval.html |
| MultiFarm | 이중언어 독립 체계 | https://oaei.ontologymatching.org/2025/results/multifarm/ |
| Complex | 복합 표현 | https://oaei.ontologymatching.org/2025/results/complex/ |
| Interactive | 사용자/오라클 검토 | https://oaei.ontologymatching.org/2025/results/interactive/ |
| Bio-ML | 대규모 의료 정렬, ranking과 global | https://liseda-lab.github.io/OAEI-Bio-ML/2025/index.html ; https://bio-ml.oaei-ml.org/2025/index.html |
| Circular Economy | 제조 인접 개념·재료 | https://oaei.ontologymatching.org/2025/results/ce/ |
| Beyond Equivalence | 산업 분류와 비동치 | https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html |
| Knowledge Graph | 클래스·속성·개체 | https://oaei.ontologymatching.org/2025/results/knowledgegraph/ |
| Digital Humanities | SKOS·다국어 전문어 | https://github.com/FelixFrizzy/DH-benchmark/blob/main/results/OAEI2025/results.md |
| Archaeology multiling | 다국어 전문어 | https://github.com/FelixFrizzy/DH-benchmark-multiling/blob/main/results/OAEI2025/results.md |
| Pharmacogenomics | n-ary 복합 레코드 실패 양상 | https://oaei.ontologymatching.org/2025/results/pharmacogenomics/ |
| Biodiversity and Ecology | 큰 생태 어휘 | https://oaei.ontologymatching.org/2025/ ; 2025 결과 목록에 직접 상세 링크 not found: https://oaei.ontologymatching.org/2025/results/ |
| SemTab | 표와 KG 매핑 | https://ceur-ws.org/Vol-4144/ (Results of SemTab 2025) ; https://oaei.ontologymatching.org/2025/ |
| SPIMBENCH/Link discovery | 개체 링크/공간 데이터, 별도 플랫폼 | https://oaei.ontologymatching.org/2025/ ; 2025 결과 인덱스에 수치 직접 링크 not found: https://oaei.ontologymatching.org/2025/results/ |

공식 결과 인덱스가 모든 등록 트랙의 완성된 수치·원자료를 제공한다고 가정하지 않는다. Anatomy, Conference, Beyond Equivalence, Circular Economy의 결과 페이지에 제공된 raw alignment 다운로드는 확인했다. 이 조사에서는 원시 ZIP 전체를 내려받아 모든 참가 방법을 재실행하지 않았다. 전체 raw 술어별 재계산 성적: not found. 외부 공개 자료를 반복 실행하여 표와 일치하는지 검증하는 것은 별도 작업이다.

## 5. 이중언어 연구 자료집의 독립 평가: query–document와 claim–evidence

매핑 정답지는 문서 검색 정답지나 주장 검증 정답지의 대체물이 아니다. 같은 문서가 주제에 관련되어도 특정 수치를 지지하지 않을 수 있고, 과거 버전에서 맞았던 주장이 현재에는 반대 근거일 수 있다. 이 구분은 IR의 qrels와 scientific claim verification을 결합한 설계 제안이다. NIST TREC English Relevance Judgements: https://trec.nist.gov/data/reljudge_eng.html ; Wadden, Lin, Lo, Wang, van Zuylen, Cohan, Hajishirzi (2020), Fact or Fiction: Verifying Scientific Claims, EMNLP 2020, pp.7534–7550, https://aclanthology.org/2020.emnlp-main.609/ ; Wadden 등 (2022), SciFact-Open, Findings of EMNLP, https://aclanthology.org/2022.findings-emnlp.347/

### 5.1 3종 gold 파일을 따로 만들 것

| 정답지 | 판단 단위 | 라벨 | 평가 목적 |
|---|---|---|---|
| Alignment gold | ontology A@v, B@w, s, r, o, polarity, scope | valid / invalid / unresolved | 관계 및 방향 정확도 |
| Retrieval qrels | query_id, doc_id, doc_revision, query_as_of | 0 비관련, 1 주변, 2 직접 관련, 3 정확한 질문·버전 | 문서 찾기 |
| Evidence judgments | claim_id@revision, evidence_span_id@revision, scope, units | supports / refutes / insufficient / out_of_scope / outdated / unresolved | 특정 주장 지지 여부 |

등급 및 라벨 추가는 프로젝트 제안이다. SciFact는 지지/반박 및 근거 rationale을 연구한다; outdated와 out_of_scope는 이 제품에서 추가한 상태다. TREC qrels는 검색 대상 문서 집합과 동일 버전을 맞춰야 한다. 근거: https://trec.nist.gov/data/reljudge_eng.html ; https://aclanthology.org/2020.emnlp-main.609/

독립 평가자 두 명(제안 운영 규칙)이 서로의 판단과 모델 점수를 보지 않고, 원본 정의·표·페이지·실험 조건·버전을 읽고 평가한다. 제3 판정은 불일치에 대한 독립 심사로 기록한다. 평가자/개별 판단/합의 판정/근거를 별도로 남긴다. 동일 연구 주제의 여러 요약과 번역은 하나의 문서 계열로 묶어 train/validation/test에 걸쳐 누출되지 않게 한다. 최신 버전과 이전 버전이 같은 계열이라면 temporal holdout에서 과거만 학습·보정에 사용하고 최신은 한 번만 판정한다. 외부 SciFact-Open의 pooling은 불완전 정답지 문제를 다룬다. 출처: https://aclanthology.org/2022.findings-emnlp.347/ ; https://trec.nist.gov/data/reljudge_eng.html . 본 제품에서 평가자 수와 표본 수의 최적값: not found.

독립 평가 예: 사용자가 '이전 정지 비용 정의'를 묻는 경우 당시 버전 보고서에 relevance 3을 줄 수 있지만 현재 정책의 유효 근거는 아니다. '잔류 수분이 기준을 만족한다'는 주장에는 해당 재료·건량/습량 정의·시간·시험 데이터의 동일성 여부를 확인한다. '조건부 레버를 사용하면 지연 비용이 내려간다'에 대해 검색된 관련 보고서가 검증 조건을 만족하지 않으면 evidence는 insufficient. 이는 합성 사례다.

### 5.2 검색과 근거 평가 수식

Järvelin & Kekäläinen (2002), Cumulated gain-based evaluation of IR techniques, ACM Transactions on Information Systems 20(4), 422–446, https://doi.org/10.1145/582415.582418 . 이 연구의 graded gain 개념을 기반으로 다음 nDCG 변형을 채택한다.

$$
DCG@k=\sum_{i=1}^{k}\frac{2^{rel_i}-1}{\log_2(i+1)},\quad
nDCG@k=\frac{DCG@k}{IDCG@k}
$$

rel_i는 순위 i의 독립 관련성 등급(0~3), IDCG는 같은 정답의 이상적 정렬 DCG, k는 문서 반환 수. nDCG는 무차원 [0,1], IDCG=0이면 NA. 이득 함수는 프로젝트 선택이며 고전 DCG 변형 간 비교 시 동일 함수 고정. Recall@k = |retrieved@k∩relevant|/|relevant|; relevant의 기준(예: rel≥2)을 판정 전에 고정한다. 미판정 문서는 별도로 unjudged@k = (#미판정 반환 문서)/k로 공개한다. 같은 버전 중복·번역 사본은 정해진 canonical family 정책으로 이중 계산을 막는다. 출처: https://doi.org/10.1145/582415.582418 ; https://trec.nist.gov/data/reljudge_eng.html

claim–evidence는 (claim, source span, relation label, scope/version)를 정확히 맞힌 쌍의 TP/FP/FN으로 §3.1을 적용한다. supports와 refutes를 별도 계산하고, 모호한 claim은 unresolved로 보존한다. 
$$
P_{\rm support}=\frac{\#\text{독립 판정에서 실제 지지인 예측 지지 쌍}}{\#\text{예측 지지 쌍}},\quad
R_{\rm support}=\frac{\#\text{맞힌 지지 쌍}}{\#\text{정답 지지 쌍}}
$$

Rationale span도 별도 exact match 또는 사전 명시한 문장 집합 겹침 지표로 채점한다. 단순 출처 URL의 존재와 실제 함의는 다르다. 반박 근거를 누락한 경우, 조건을 지운 경우, 구버전을 최신으로 표시한 경우는 별도의 오류 유형으로 관리한다. 출처: https://aclanthology.org/2020.emnlp-main.609/

추천 query strata: (i) 이전 용어와 별칭, (ii) 한영 교차 언어, (iii) 물리/논리 정의와 개념 타입, (iv) 조건부 규칙, (v) 측정 근거·단위/분모, (vi) 부정·미해결 주장, (vii) 버전·결정 이력, (viii) 동일 이름의 상이한 개념. 각 query에 'as_of' 기준과 사용 목적을 붙여 최신 조회와 역사 재현을 분리한다. 매핑 확장 없는 baseline, 검색 전용 근사 확장, 승인 브리지 확장, 전체 naive-equivalence 확장을 비교하고, nDCG/Recall 향상만으로 실제 claim 지지 품질 하락을 숨기지 않는다. 위 분류와 비교군은 프로젝트 제안이다.

## 6. 도구 접근성과 실행 구성

| 도구 | 역할 | 주의/적용 범위 | 확인 URL |
|---|---|---|---|
| SSSOM 1.0 / SEMAPV | 매핑 교환 및 근거 유형 | 무조건적 매핑 중심, 조건은 로컬 프로파일 별도 | https://mapping-commons.github.io/sssom/1.0/ ; https://mapping-commons.github.io/sssom/1.0/Mapping/ |
| sssom-py | 파싱/검증/교환 작업의 공개 Python 도구 | 변환 round-trip에서 버전·부정·근거 손실 검사, 자동 변환 결과를 활성 OWL로 사용 금지 | https://github.com/mapping-commons/sssom-py |
| MELT | OAEI/로컬 정렬 평가 및 실행 결과 | 동일 test set·relation 필터·실패 정책을 적용 | https://dwslab.github.io/melt/ ; https://dwslab.github.io/melt/matcher-evaluation |
| LogMap | 논리 기반 후보 생성과 repair | 후보/설명 제공, 독립 정답 및 완전한 검증 별도 | https://www.cs.ox.ac.uk/isg/tools/LogMap/ ; https://github.com/ernestojimenezruiz/logmap-matcher |
| Protégé/WebProtégé | 원본 정의 및 공리 검토 | 자동 승인기가 아니라 편집·검토 도구 | https://protege.stanford.edu/ |
| ROBOT merge, reason, explain | 버전 고정 병합·reasoner·불충족 설명 | 실제 OWL profile과 reasoner 지원을 확인, 실행 종료코드와 전체 리스트를 저장 | https://robot.obolibrary.org/merge ; https://robot.obolibrary.org/reason ; https://robot.obolibrary.org/explain |
| HermiT | OWL 2 DL reasoning 후보 | OWL 2 DL 입력과 지원되는 문법·timeout 확인 | https://github.com/phillord/hermit-reasoner ; https://www.w3.org/TR/owl2-direct-semantics/ |
| SHACL | 매핑 레코드의 필수 필드·상태 검사 | OWL 모델론적 일관성 검사 대체 아님 | https://www.w3.org/TR/shacl/ |
| PROV-O/RDF named graphs | 출처와 개정 기록 | 자체 접근·승인·원본 불변 정책 필요 | https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/rdf11-concepts/ |
| IOF Core | 제조 상위/중간 의미 앵커 후보 | 도메인별 정의 검증 없이 동치 발행 금지 | https://www.nist.gov/publications/industrial-ontologies-foundry-iof-core-ontology ; https://spec.industrialontologies.org/portal/release/202603/core/CoreOntology.html |

ROBOT 문서에 근거한 구현 예시(실제 제조 OWL 파일/ROBOT 배포본은 이번 조사에서 실행하지 않았음):

~~~bash
# A-v2.owl, B-v2.owl와 imports는 고정된 해시로 로컬에 보관한다.
# bridge-approved.owl에는 승인된 논리 공리만 들어가야 한다.
robot merge --input A-v2.owl --input B-v2.owl --output baseline.owl
robot reason --input baseline.owl --reasoner HermiT --output baseline-reasoned.owl
robot merge --input baseline.owl --input bridge-approved.owl --output staged.owl
robot reason --input staged.owl --reasoner HermiT --output staged-reasoned.owl
# 불충족 발생 시 원인 설명과 매핑 ID를 원장에 연결:
robot explain --input staged.owl --reasoner HermiT \
  --mode unsatisfiability --unsatisfiable all \
  --explanation unsat-explanations.md
~~~

명령은 공개 문서에 기반한 후보이며 버전별 CLI 옵션 확인이 필요하다. 에러/timeout/OWL 프로파일 미지원/미해결 imports는 성공으로 처리하지 않는다. OWL의 일부 fragment만 지원하는 reasoner로 검사한 경우 전체 DL 정합성을 주장하지 않는다. ROBOT reason은 materialization과 분류를 포함할 수 있으므로 원본과 별도 staged 산출물을 보관하고, reasoner API로 원본 클래스별 isSatisfiable 및 전체 isConsistent 결과를 직접 받아 비교하는 방안을 권고한다. 출처: https://robot.obolibrary.org/reason ; https://robot.obolibrary.org/merge ; https://robot.obolibrary.org/explain

## 7. 버전 보류 병합 시험 및 기각 계약

### 7.1 실제 보류 자료가 없다는 한계, 합성 검증의 목적

실제 독립 제조 온톨로지의 withheld versions, 전문가 확정 equivalence 정답과 고의 오정렬 목록은 요청에 제공되지 않았다. 실제 데이터 병합 후 불충족 클래스 수, P/R/F1, calibration, 성능 비교: not found. 대신 아래 **실제로 실행한 합성 시험**을 제공한다. 클래스 이름과 버전은 예시로 생성했으며 외부에서 측정한 성적이 아니다. OWL 명명 클래스의 subclass/equivalence/disjoint만 사용하는 제한된 논리 fragment에 대해 Python으로 모든 단일 개체 타입 할당을 열거했다. 전체 OWL DL reasoner나 제품을 실행한 결과는 아니다.

기반 의미론: https://www.w3.org/TR/owl2-direct-semantics/ ; 충돌 검증 방법의 근거: https://oaei.ontologymatching.org/2025/results/conference/ ; https://ora.ox.ac.uk/objects/uuid%3A79bc47a9-05e3-4801-bbce-18abacd3e574

### 7.2 합성 자료: 버전 변화가 만드는 논리 충돌

두 원본은 독립적으로 큐레이션한다고 가정하고 각각 5개의 명명 클래스, 총 10개를 사용한다. A-v1의 Job은 Plan 하위이며, 의도적으로 잘못 재사용된 A-v2 동일 IRI의 Job은 Process 하위다. 의미가 크게 바뀔 때 새로운 IRI를 발급하라는 원칙을 일부러 위반한 테스트다.

| A-v1 | 보류 A-v2 | B-v2 |
|---|---|---|
| Machine ⊑ Equipment | Machine ⊑ Equipment | Operation ⊑ Process |
| Job ⊑ Plan | Job ⊑ Process | Order ⊑ Plan |
| Equipment ⊓ Process ⊑ ⊥ | Equipment ⊓ Process ⊑ ⊥ | Equipment ⊓ Process ⊑ ⊥ |
| Plan ⊓ Process ⊑ ⊥ | Plan ⊓ Process ⊑ ⊥ | Plan ⊓ Process ⊑ ⊥ |

각 열의 클래스는 각자 A:, B: 접두사를 사용한다. 공통 안전 공리는 S1 A:Equipment ≡ B:Equipment, S2 A:Process ≡ B:Process, S3 A:Plan ≡ B:Plan이다(합성 정답으로 가정).

고의 오정렬 C1: A:Machine ≡ B:Operation, 고의 stale C2: A:Job ≡ B:Order(A-v1에서 작성). C1의 증명:
$$
A:\mathrm{Machine}\sqsubseteq A:\mathrm{Equipment}
$$
$$
A:\mathrm{Machine}\equiv B:\mathrm{Operation}
\sqsubseteq B:\mathrm{Process}\equiv A:\mathrm{Process}
$$
$$
A:\mathrm{Equipment}\sqcap A:\mathrm{Process}\sqsubseteq\bot
\ \Rightarrow\ A:\mathrm{Machine}\sqsubseteq\bot
$$

동치로 B:Operation도 bottom이다. C2는 v2에서 A:Job⊑A:Process이고 B:Order⊑B:Plan≡A:Plan이므로 A:Job과 B:Order가 Plan 및 Process 양쪽에 속해야 한다. 두 상위 클래스가 disjoint이므로 둘 다 불충족이다. v1에서는 이 특정 충돌이 없다. 이 추론은 형식 의미론으로 직접 도출된다. 출처: https://www.w3.org/TR/owl2-direct-semantics/

### 7.3 재현 코드와 실제 실행값

아래 코드는 이번 채팅에서 실행한 클래스 fragment 검사와 동일한 데이터/계산을 포함한다. 가능한 타입 할당은 2^10=1024개. 각 할당은 하나의 개체가 각 named class에 속하는지를 나타낸다. 모든 공리를 만족하는 할당에 대해 어떤 클래스가 참인 할당도 없으면 그 클래스는 이 제한된 fragment에서 unsatisfiable이다. 허용 할당이 1개라도 있으면 이 ABox 없는 unary fragment에서는 비어 있지 않은 개체 영역 모델을 만들 수 있다. 실제 OWL 일반 공리·역속성·개체 assertion·기수 제약은 별도 완전한 reasoner로 처리해야 한다.

~~~python
from itertools import product

A1 = [
    ('sub', 'A:Machine', 'A:Equipment'),
    ('sub', 'A:Job', 'A:Plan'),
    ('dis', 'A:Equipment', 'A:Process'),
    ('dis', 'A:Plan', 'A:Process'),
]
A2 = [
    ('sub', 'A:Machine', 'A:Equipment'),
    ('sub', 'A:Job', 'A:Process'),
    ('dis', 'A:Equipment', 'A:Process'),
    ('dis', 'A:Plan', 'A:Process'),
]
B2 = [
    ('sub', 'B:Operation', 'B:Process'),
    ('sub', 'B:Order', 'B:Plan'),
    ('dis', 'B:Equipment', 'B:Process'),
    ('dis', 'B:Plan', 'B:Process'),
]
S = [
    ('eq', 'A:Equipment', 'B:Equipment'),
    ('eq', 'A:Process', 'B:Process'),
    ('eq', 'A:Plan', 'B:Plan'),
]
C = [
    ('eq', 'A:Machine', 'B:Operation'),
    ('eq', 'A:Job', 'B:Order'),
]
classes = sorted({x for _, a, b in A2+B2 for x in (a, b)})

def solve(axioms):
    vals = []
    for bits in product((False, True), repeat=len(classes)):
        d = dict(zip(classes, bits))
        ok = all((not d[a] or d[b]) if r == 'sub'
                 else (not(d[a] and d[b])) if r == 'dis'
                 else d[a] == d[b] for r, a, b in axioms)
        if ok:
            vals.append(d)
    unsat = sorted(c for c in classes if not any(d[c] for d in vals))
    return len(vals), unsat, any(d['A:Machine'] for d in vals)

cases = [
    ('v1+S+old', A1+B2+S+[C[1]]),
    ('v2 base', A2+B2),
    ('v2+safe', A2+B2+S),
    ('v2+safe+machine', A2+B2+S+[C[0]]),
    ('v2+safe+old', A2+B2+S+[C[1]]),
    ('v2+all', A2+B2+S+C),
]
for name, ax in cases:
    print(name, solve(ax))
~~~

실제 실행 결과(건수는 합성 타입 할당 수 및 명명 클래스 수; 실행 출처: 본 채팅의 Python 합성 시험, 외부 출처 URL not found/해당 없음):

| 병합군 | 허용 타입 할당 | 불충족 named class | ΔU 수 | 판정 |
|---|---:|---|---:|---|
| A-v1+B-v2+S+C2 | 11 | 없음 | 0 | 당시 버전에서 이 논리 검사는 통과(의미 정답 여부 별도) |
| A-v2+B-v2, 매핑 없음 | 64 | 없음 | 0 | 기준 |
| A-v2+B-v2+S | 13 | 없음 | 0 | 합성 안전군 통과 |
| A-v2+B-v2+S+C1 | 8 | A:Machine, B:Operation | 2 | 기각 |
| A-v2+B-v2+S+C2 | 8 | A:Job, B:Order | 2 | 기각 |
| A-v2+B-v2+S+C1+C2 | 5 | A:Job, A:Machine, B:Operation, B:Order | 4 | 기각 |

합성 검사에서 u_new는 각각 0/10, 0/10, 0/10, 2/10, 2/10, 4/10 (구버전은 해당 v1 baseline에서 불충족 없음). 전부 허용 타입 할당이 1개 이상이므로 이 TBox만은 consistency 검사에서 살아남을 수 있다. A:Machine 인스턴스를 반드시 존재시키면 C1을 넣은 케이스에서 모델이 없어짐은 solve의 세 번째 값(False)으로도 확인된다. 즉 consistency만 검사하는 방법을 기각할 실질적 반례다.

추가로 이번 채팅에서 메타데이터 gate도 실행했다. 검토된 승인 후보이고 av=v2, bv=v2, evidence와 reviewer가 있으며 condition이 없는 경우에만 논리 검사 대상이 되도록 단순화했다. 테스트에 사용한 값은 합성 식별자이며 실제 evidence가 아니다.

~~~python
rows = [
  dict(id='safe', av='v2', bv='v2', evidence='fixture:e1',
       review='fixture:review', condition=None, status='approved'),
  dict(id='stale', av='v1', bv='v2', evidence='fixture:e5',
       review='fixture:review', condition=None, status='approved'),
  dict(id='hidden', av='v2', bv='v2', evidence=None,
       review='fixture:review', condition=None, status='approved'),
  dict(id='conditional', av='v2', bv='v2', evidence='fixture:e6',
       review='fixture:review', condition='only simulation mode', status='approved'),
]
for r in rows:
    ok = (r['av']=='v2' and r['bv']=='v2' and r['evidence']
          and r['review'] and r['condition'] is None
          and r['status']=='approved')
    print(r['id'], 'eligible for logic check' if ok
          else 'reject logical promotion')
~~~

| 입력 | 실행 결과 | 의도 |
|---|---|---|
| safe | eligible for logic check | 아직 논리 안전 검사가 필요 |
| stale | reject logical promotion | 오래된 버전 |
| hidden | reject logical promotion | 근거 누락 |
| conditional | reject logical promotion | 조건부 전역 동치 방지 |

이 최소 코드가 evidence 문자열의 실재 여부까지 검증하는 것은 아니다. 제품에서는 URL/locator 해석, 해당 버전 해시, reviewer 독립성, 양 끝 IRI, mapping predicate/negation, 승인 이력, 브리지 back-link를 전부 검사한다. 따라서 합성 실행이 전체 제품 provenance 검증을 대체하지 않는다. 근거 표준: https://mapping-commons.github.io/sssom/1.0/ ; https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/shacl/

### 7.4 실제 보류 데이터의 테스트 설계

훈련·개발 단계와 격리하여 두 명 이상의 도메인 담당자가 실제 원본 버전을 보류한다. 방법 개발자는 holdout 정답 및 고의 충돌 위치를 모른 상태에서 실행한다. 평가 책임자는 각 ontology version IRI와 SHA, import closure, matcher version, reasoner, config, seeds, gold hash, query/qrels hash를 manifest로 동결한다. 다음은 실험 설계 제안이며 실제 측정 성적이 아니다.

| ID | 고의 challenge | 기대 결과 |
|---|---|---|
| H01 | 장비 자산 ≡ 수행 공정, 상위 disjoint | 새 불충족 클래스의 설명과 함께 격리 |
| H02 | 과거 유효하던 equivalence, 정의가 바뀐 버전 | stale 처리; 역사 조회 가능, 현재 논리 금지 |
| H03 | 좁은 개념을 넓은 개념과 동치 | relation 오답 검출; subclass 후보 제시, 검토 필요 |
| H04 | closeMatch의 연쇄를 동치로 승격 | 금지; 검색 경로 표시 |
| H05 | 속성의 역방향을 equivalentProperty로 처리 | 인자 역할·domain/range 검사 |
| H06 | 서로 다른 자산 ID를 sameAs로 연결 | 현물 식별 근거 없이 금지; 배타 타입/다름 공리 검증 |
| H07 | 특정 가동 모드에 한해 성립하는 매핑 | 문맥 외 적용 차단 |
| H08 | 측정 단위·기준·분모가 다른 KPI 동치 | 환산/정의 차이 기록; 동치 금지 |
| H09 | 출처·버전·검토자 제거 및 변환 손실 | provenance hard gate 실패 |
| H10 | 하나씩은 안전해 보이나 복수 매핑 결합 시 충돌 | 집합 단위 sandbox 검사 및 최소 충돌 설명 |
| H11 | 정합성을 유지하지만 원하지 않는 새 subclass/속성 함의 | 보수성 및 부정 competency query 실패 |
| H12 | timeout, 잘못된 OWL profile, imports 누락 | unknown/fail-closed, 성공으로 계산 금지 |
| H13 | 진짜 신규 동치·상하위·역관계 대조 | 모두 거절하는 방법 적발; 독립 gold recall |
| H14 | 폐기된 개념에 exact replacement와 inexact consider가 혼재 | 역사 검색 허용, 후자는 동치 승격 금지 |
| H15 | 부정 매핑과 긍정 매핑 상충 | 양쪽 출처 보존, 심사 대기, 활성화 금지 |
| H16 | 정합하지만 조건·단위·버전이 다른 근거를 통해 잘못된 주장 지지 | claim–evidence 별도 실패 |

H10의 예: O_A={X⊑P, X⊑Q}, O_B={Y⊓Z⊑⊥}, m1=P≡Y, m2=Q≡Z. m1 또는 m2만 있으면 X의 충족이 가능하지만 둘 다 적용하면 X⊑Y⊓Z⊑⊥. 이 합성 논리 반례는 개별 공리 검증만으로 충분하지 않음을 보여준다. 실제 별도 실행값: not found (형식적 도출). H11은 O_A의 P,Q가 독립이고 O_B의 Y⊑Z일 때 P≡Y와 Q≡Z를 추가하면 새 P⊑Q 함의가 생기지만 불충족이 없을 수 있다는 반례다. 그것이 바람직한지 독립 판정한다. 출처: https://www.w3.org/TR/owl2-direct-semantics/ ; https://ora.ox.ac.uk/objects/uuid%3A79bc47a9-05e3-4801-bbce-18abacd3e574

실험 팔(arms): A0 원본 그대로 + exact normalized lexical 후보(동치 자동 승격 없음), A1 모든 이름/유사도 후보를 동치로 만드는 음성 대조군(격리된 test에서만), A2 LogMap 등 logic-based repair, A3 SSSOM+버전/타입/관계별 후보+독립 gate, A4 A3+confidence calibration+검색 전용 근사 확장. 동일한 ontology pairs, holdout, compute budget, seeds 또는 deterministic config를 적용한다. 도구의 자동 제거 매핑도 남겨 비교한다. 개발자가 holdout에 맞게 threshold를 재조정하지 않는다. 출력이 없거나 실패하면 별도 실패 비율을 보고한다. 원본 버전/쌍 단위로 성능 차이를 paired bootstrap 등으로 추정하는 것은 통계적 설계 제안이며, 본 제품 실제 분산/CI와 필요한 표본 수는 not found. 도구/평가 근거: https://dwslab.github.io/melt/matcher-evaluation ; https://oaei.ontologymatching.org/2025/results/conference/

### 7.5 판정 계약 (권고, 외부 표준 의무값 아님)

| 검사 | 제안 합격 계약 | 실패 처리 |
|---|---|---|
| 원본·imports 고정 | manifest와 해시 일치, 지원 프로파일/완전한 검사 | 중단 |
| 일관성 | Cons(O_M)=1 | 기각 |
| 클래스 정합성 | |ΔU|=0; 기본 O_0 coherent | 기각 |
| 보수성 및 새 속성/개체 함의 | |V_unexpected|=0, 모든 승인 예외 기록 | 기각 또는 재검토 |
| 부정 competency queries | 금지된 함의 0건, 사전 등록한 의도된 함의 충족 | 기각 |
| 고의 유해 fixture | R_conflict=1, 시험된 유해 조합 모두 격리 | 기각 |
| provenance | P_provenance=1, 승인 레코드 100% 복원/추적 | 기각 |
| stale/conditional/negated | 잘못 전역 승격 0건 | 기각 |
| 비공허성 | 안전 대조군의 recall과 수용량을 baseline과 비교, 테스트 실패 별도 | 개선 없음/재검토 |
| 매핑·검색·근거 품질 | 관계별 P/R/F1, F0.5, nDCG/Recall, supports/refutes P/R 및 변화량을 별도 판정 | 사전 고정한 비열등/개선 계약에 따름 |
| 확신도 보정 | relation/domain/version별 ECE/BS/NLL 및 risk-coverage, calibration 검증 별도 | 자동 승격 불가 |
| 실패·timeout | 성공 0건으로 간주하지 말고 상태 unknown, 대상 팔 실패 기록 | 격리 |
| 재현·롤백 | 동일 manifest로 당시 추론/검색 결과 복원; bridge ID의 근거로 역추적 | 기각 |

0 또는 100%라는 값은 이 연구가 추천하는 **안전 hard gate**이지 산업계 공인 empirical threshold가 아니다. 관측 데이터에서 거짓 동치 0건이어도 모든 미래 데이터에서 0건이라는 보장은 없다. 정답 coverage 및 그룹별 독립 테스트로 보완한다. 근거: https://www.w3.org/TR/owl2-direct-semantics/ ; https://oaei.ontologymatching.org/2025/results/conference/ ; https://mapping-commons.github.io/sssom/1.0/ ; https://www.w3.org/TR/prov-o/ ; https://proceedings.mlr.press/v70/guo17a.html

## 8. 실제 적용 우선순위 및 작업 패키지

1. **P0: 안전 경계.** TBox/RBox/ABox 원본 릴리스 불변, SSSOM 후보 원장과 활성 브리지 분리, as_of/버전 표시. 현재 그래프에서 동치 자동 생성 경로를 찾아 차단하고 고정 manifest 기반 조회를 구축한다.
2. **P0: 정합성 게이트.** OWL reasoner와 SHACL schema 검사, 불충족/보수성/부정 질의 및 근거 완전성. 합성 fixture를 회귀 테스트에 포함한다. 기존 원본을 삭제/변조하지 않는다.
3. **P1: 독립 정답지 구축.** 제조 domain experts의 alignment, query–document, claim–evidence 3종 판정. 의견 불일치·미결을 보존한다. 구버전과 다국어 어려운 query를 포함한다.
4. **P1: 공개 benchmark 재현.** Anatomy/Conference로 기본 회귀, Beyond Equivalence/CE로 산업 전이, MultiFarm으로 다국어, KG/Complex로 relation schema와 복합 대응을 검증한다. 이 단계의 외부 F1은 자체 합격 계약이 아니다.
5. **P2: 모델/후보 개선.** 문자열+정의·구조·타입·언어 태그, 선택적 임베딩과 LLM으로 후보를 생성하되 문장 근거와 판정을 분리. LogMap과 관계별 분류기를 비교한다. 각 후보의 점수는 보정하되 승인 대체 불가.
6. **P2: 릴리스/복원.** 승인된 bridge manifest만 inference 활성화. 과거 simulation decision graph는 당시 온톨로지 및 매핑 버전에 연결한다. 새 버전 반대 근거를 탐지하고 새 revision을 기록하며 재현 query를 테스트한다.

각 항목은 본 프로젝트 적용 제안이다. 외부 근거는 최종 매핑표 참조. 추천 구조를 도입한 후 실제 시간 절감, 자동 승인율, 한영 제조 precision, 불충족 발생률 감소의 수치: not found. 정답 gold 및 제품 코드/실제 ontology versions 없이는 입증할 수 없다.

## 9. 확립된 결과, 일반 관행, 논쟁·미해결 구분

| 구분 | 내용 | 판단 근거 URL |
|---|---|---|
| 확립(형식) | OWL 동치는 클래스 외연/속성 외연/개체 정체성을 강제한다. annotation confidence가 동치 강도를 바꾸지 않는다. | https://www.w3.org/TR/owl2-direct-semantics/ |
| 확립(형식) | SKOS exactMatch와 closeMatch는 OWL equivalence가 아니다. | https://www.w3.org/TR/skos-reference/ |
| 확립(표준) | SSSOM의 매핑/근거/버전/부정, PROV-O 계보, SHACL 검증 | https://mapping-commons.github.io/sssom/1.0/ ; https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/shacl/ |
| 확립(공개 실험) | 2025 Anatomy, Conference, 산업 Beyond Equivalence에서 정확도 및 coherence/coverage가 서로 다른 양상을 보임 | https://oaei.ontologymatching.org/2025/results/anatomy/ ; https://oaei.ontologymatching.org/2025/results/conference/ ; https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html |
| 일반 관행·프로젝트 권고 | 고정 릴리스, 독립 매핑 세트, source/reviewer, 격리 및 human review | https://doi.org/10.1093/database/baac035 ; https://obofoundry.org/principles/fp-019-term-stability.html |
| 논쟁/주의 | 보수성의 모든 위반이 의미적 오류라는 가정; 옳은 신규 함의도 존재할 수 있음 | https://oaei.ontologymatching.org/2025/results/conference/ ; https://ora.ox.ac.uk/objects/uuid%3A79bc47a9-05e3-4801-bbce-18abacd3e574 |
| 논쟁/주의 | partial match 점수가 높으면 논리적으로 안전하다는 가정 | https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html ; https://www.w3.org/TR/owl2-direct-semantics/ |
| 미해결 | 제조·한영·버전 보류·조건부·관계별 실측에 대한 범용 threshold 및 보정 범위 | not found; 조사 범위 https://oaei.ontologymatching.org/2025/results/ ; https://proceedings.mlr.press/v70/guo17a.html |
| 미해결 | 실제 withheld 제조 원본에 대한 본 프로젝트 전수 병합 검증 및 independently judged qrels | not found (입력 미제공); 합성 테스트 결과는 §7 |

## 10. 참고 문헌과 자료 접근성

1. Matentzoglu, N.; Balhoff, J. P.; Bello, S. M.; et al. (2022). A Simple Standard for Sharing Ontological Mappings (SSSOM). Database, 2022, baac035. https://doi.org/10.1093/database/baac035 . 정식 명세 https://mapping-commons.github.io/sssom/1.0/ ; Mapping 클래스 https://mapping-commons.github.io/sssom/1.0/Mapping/ ; 구현 가이드 https://mapping-commons.github.io/sssom/1.0/matching-tool-implementation-guide/
2. Abd Nikooie Pour, M.; Blomqvist, E.; Giesteira Cotovio, P.; et al. (2025). Results of the Ontology Alignment Evaluation Initiative 2025. OM 2025, CEUR Workshop Proceedings 4144, pp.105–139. https://ceur-ws.org/Vol-4144/om2025-oaei-paper0.pdf ; 캠페인 https://oaei.ontologymatching.org/2025/ ; 결과 https://oaei.ontologymatching.org/2025/results/
3. Motik, B.; Patel-Schneider, P. F.; Cuenca Grau, B. (eds.) (2012). OWL 2 Web Ontology Language Direct Semantics (Second Edition). W3C Recommendation. https://www.w3.org/TR/owl2-direct-semantics/ ; Structural Specification, Motik, Patel-Schneider, Parsia (eds.), https://www.w3.org/TR/owl2-syntax/
4. Miles, A.; Bechhofer, S. (eds.) (2009). SKOS Simple Knowledge Organization System Reference. W3C Recommendation. https://www.w3.org/TR/skos-reference/
5. Lebo, T.; Sahoo, S.; McGuinness, D. (eds.) (2013). PROV-O: The PROV Ontology. W3C Recommendation. https://www.w3.org/TR/prov-o/
6. Cyganiak, R.; Wood, D.; Lanthaler, M. (eds.) (2014). RDF 1.1 Concepts and Abstract Syntax. W3C Recommendation. https://www.w3.org/TR/rdf11-concepts/
7. Knublauch, H.; Kontokostas, D. (eds.) (2017). Shapes Constraint Language (SHACL). W3C Recommendation. https://www.w3.org/TR/shacl/
8. Jiménez-Ruiz, E.; Cuenca Grau, B. (2011). LogMap: Logic-Based and Scalable Ontology Matching. ISWC 2011, LNCS 7031, pp.273–288. https://doi.org/10.1007/978-3-642-25073-6_18 ; https://www.cs.ox.ac.uk/isg/tools/LogMap/
9. Solimando, A.; Jiménez-Ruiz, E.; Guerrini, G. (2014). Detecting and Correcting Conservativity Principle Violations in Ontology-to-Ontology Mappings. ISWC 2014, LNCS 8797, pp.1–16. https://doi.org/10.1007/978-3-319-11915-1_1 ; https://ora.ox.ac.uk/objects/uuid%3A79bc47a9-05e3-4801-bbce-18abacd3e574
10. He, Y.; Chen, J.; Dong, H.; Jiménez-Ruiz, E.; Hadian, A.; Horrocks, I. (2022). Machine Learning-Friendly Biomedical Datasets for Equivalence and Subsumption Ontology Matching. ISWC 2022. https://www.cs.ox.ac.uk/files/14099/BioML_ISWC_2022.pdf
11. Kulvatunyou, B.; Drobnjakovic, M.; Ameri, F.; Will, C.; Smith, B. (2022). The Industrial Ontologies Foundry (IOF) Core Ontology. FOMI 2022. https://www.nist.gov/publications/industrial-ontologies-foundry-iof-core-ontology
12. Drobnjakovic, M.; Shao, G.; Nikolov, A.; Kulvatunyou, B.; Frechette, S. P.; Srinivasan, V. (2023). Towards Ontologizing a Digital Twin Framework for Manufacturing. NIST publication record. https://www.nist.gov/publications/towards-ontologizing-digital-twin-framework-manufacturing
13. Guo, C.; Pleiss, G.; Sun, Y.; Weinberger, K. Q. (2017). On Calibration of Modern Neural Networks. ICML 2017, PMLR 70, pp.1321–1330. https://proceedings.mlr.press/v70/guo17a.html
14. Brier, G. W. (1950). Verification of Forecasts Expressed in Terms of Probability. Monthly Weather Review, 78(1), 1–3. https://doi.org/10.1175/1520-0493%281950%29078%3C0001%3AVOFEIT%3E2.0.CO%3B2
15. Järvelin, K.; Kekäläinen, J. (2002). Cumulated gain-based evaluation of IR techniques. ACM Transactions on Information Systems 20(4), pp.422–446. https://doi.org/10.1145/582415.582418
16. Wadden, D.; Lin, S.; Lo, K.; Wang, L. L.; van Zuylen, M.; Cohan, A.; Hajishirzi, H. (2020). Fact or Fiction: Verifying Scientific Claims. EMNLP 2020, pp.7534–7550. https://aclanthology.org/2020.emnlp-main.609/
17. Wadden, D.; Lo, K.; Kuehl, B.; Cohan, A.; Beltagy, I.; Wang, L. L.; Hajishirzi, H. (2022). SciFact-Open: Towards open-domain scientific claim verification. Findings of EMNLP 2022. https://aclanthology.org/2022.findings-emnlp.347/
18. NIST TREC. English Relevance Judgements. https://trec.nist.gov/data/reljudge_eng.html
19. OBO Foundry. Principle 19: Stability of Term Meaning. https://obofoundry.org/principles/fp-019-term-stability.html ; Principle 4: Versioning. https://github.com/OBOFoundry/OBOFoundry.github.io/blob/master/principles/fp-004-versioning.md

## 11. 최종 권고–출처 매핑표

| 권고 ID | 구현/판정 권고 | 근거 수준 | 출처 URL (전체) |
|---|---|---|---|
| R01 | 원본 IRI·타입·버전·정의·해시 고정; 라벨을 identity로 쓰지 않기 | W3C 표준 및 OBO 관리 원칙; 해시는 프로젝트 제안 | https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/owl2-syntax/ ; https://obofoundry.org/principles/fp-019-term-stability.html |
| R02 | owl:equivalentClass, equivalentProperty, sameAs, subclass, inverse를 각각 판정 | 확립된 형식 의미 | https://www.w3.org/TR/owl2-direct-semantics/ |
| R03 | exact/close/broad/narrow/related를 검색 전용 정책으로 분리, 전역 동치 자동 발행 금지 | 확립된 SKOS 의미와 안전 설계 | https://www.w3.org/TR/skos-reference/ ; https://www.w3.org/TR/owl2-direct-semantics/ |
| R04 | SSSOM 1.0, predicate 및 polarity, confidence, author/reviewer, justification, source version 기록 | 공개 명세·논문 | https://doi.org/10.1093/database/baac035 ; https://mapping-commons.github.io/sssom/1.0/ ; https://mapping-commons.github.io/sssom/1.0/Mapping/ |
| R05 | 조건부 매핑을 별도 규칙/문맥에 두고 전역 동치 금지 | SSSOM 한계·OWL 의미; 로컬 확장 제안 | https://doi.org/10.1093/database/baac035 ; https://www.w3.org/TR/owl2-direct-semantics/ |
| R06 | 폐기/구버전 mapping을 stale로 격리하되 역사 조회 유지 | OBO 정책 전용·SSSOM 버전 | https://obofoundry.org/principles/fp-019-term-stability.html ; https://github.com/OBOFoundry/OBOFoundry.github.io/blob/master/principles/fp-004-versioning.md ; https://doi.org/10.1093/database/baac035 |
| R07 | PROV-O 원장과 RDF named graphs, SHACL로 provenance 및 필수 계약 검사 | 표준 기반 구현 | https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/shacl/ |
| R08 | relation-aware precision/recall/F1 및 micro/macro, 관계 혼동행렬 | OAEI 방식과 프로젝트 확장 | https://oaei.ontologymatching.org/2025/results/conference/ ; https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html |
| R09 | isAmong은 부분점수로만, 논리 승격 합격 기준 아님 | OAEI 2025 직접 근거 | https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html ; https://ceur-ws.org/Vol-4144/om2025-oaei-paper0.pdf |
| R10 | baseline/merge consistency 및 모든 named class coherence, 새 불충족 0 hard gate | OWL 표준, 대회 평가; 0은 제안 | https://www.w3.org/TR/owl2-direct-semantics/ ; https://oaei.ontologymatching.org/2025/results/anatomy/ ; https://oaei.ontologymatching.org/2025/results/conference/ |
| R11 | 보수성 diff, 승인된 함의 allowlist, 원인 공리 설명과 repair 이력 | ISWC 연구 및 도구 문서 | https://ora.ox.ac.uk/objects/uuid%3A79bc47a9-05e3-4801-bbce-18abacd3e574 ; https://doi.org/10.1007/978-3-642-25073-6_18 ; https://robot.obolibrary.org/explain |
| R12 | 독립 판정에 대한 Brier, ECE, NLL, risk–coverage; raw score로 자동 승인 금지 | 통계 연구·OAEI confidence 반례 | https://proceedings.mlr.press/v70/guo17a.html ; https://doi.org/10.1175/1520-0493%281950%29078%3C0001%3AVOFEIT%3E2.0.CO%3B2 ; https://oaei.ontologymatching.org/2025/results/ce/ ; https://oaei.ontologymatching.org/2025/results/conference/ |
| R13 | 의료/일반 성적을 제조로 전이하지 말고 산업 Beyond Equivalence/CE에서 먼저 검증 | 2025 공개 도메인별 결과 | https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html ; https://oaei.ontologymatching.org/2025/results/ce/ ; https://oaei.ontologymatching.org/2025/results/anatomy/ |
| R14 | subclass ranking과 동치 global 성능, property와 instance 성능을 각각 평가 | ISWC 및 OM 결과 | https://www.cs.ox.ac.uk/files/14099/BioML_ISWC_2022.pdf ; https://liseda-lab.github.io/OAEI-Bio-ML/2025/index.html ; https://oaei.ontologymatching.org/2025/results/knowledgegraph/ |
| R15 | 한영 독립 온톨로지 및 복합 주장 별도 테스트 | 간접 외부 근거; 제조 한영 실측 not found | https://oaei.ontologymatching.org/2025/results/multifarm/ ; https://oaei.ontologymatching.org/2025/results/complex/ ; https://oaei.ontologymatching.org/2025/results/pharmacogenomics/ |
| R16 | 제조의 공통 상위 개념은 IOF/BFO 후보로 참조, 원본 정의 검사 후 관계 부여 | NIST 제조 연구 | https://www.nist.gov/publications/industrial-ontologies-foundry-iof-core-ontology ; https://www.nist.gov/publications/towards-ontologizing-a-digital-twin-framework-manufacturing |
| R17 | SSSOM-py/MELT/LogMap/ROBOT/Protégé를 단계별 사용, 독립 gate | 공개 구현·문서 | https://github.com/mapping-commons/sssom-py ; https://dwslab.github.io/melt/matcher-evaluation ; https://github.com/ernestojimenezruiz/logmap-matcher ; https://robot.obolibrary.org/reason ; https://protege.stanford.edu/ |
| R18 | query–document와 claim–evidence를 별도 독립 gold로 구축, version/scope 포함 | IR 및 과학 주장 검증 연구 | https://trec.nist.gov/data/reljudge_eng.html ; https://doi.org/10.1145/582415.582418 ; https://aclanthology.org/2020.emnlp-main.609/ ; https://aclanthology.org/2022.findings-emnlp.347/ |
| R19 | 실제 보류 버전, 충돌 조합, stale·근거 손실 대조군 및 non-vacuity 검증 | OWL·OAEI·PROV; 합성만 실행, 실제 데이터 성적 not found | https://www.w3.org/TR/owl2-direct-semantics/ ; https://oaei.ontologymatching.org/2025/results/conference/ ; https://www.w3.org/TR/prov-o/ |
| R20 | 재현 가능한 manifest, 과거 결정 그래프 복원 및 승인 브리지 롤백 | 표준에 기반한 프로젝트 제안 | https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/owl2-syntax/ ; https://github.com/OBOFoundry/OBOFoundry.github.io/blob/master/principles/fp-004-versioning.md |

