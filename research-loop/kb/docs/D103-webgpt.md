---
id: D103-webgpt
question_id: D103
domain: development-management
source: webgpt
title: 지식 그래프 적재 영수증과 종단 질의의 검증력
origin: platform_all/factory_automation_mvp_web/claude/vcca-decisions-apply-v932-20261110.md — 저장 수는 확인했지만 직접 질의는 못 한 한계
---
# D103 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# D103 연구 보고서 — 새로 발행된 지식 그래프 스냅숏을 내용 질의로 검증하는 방법

조사일: 2026-11-28. 연구 범위: 에이전트 보조 소프트웨어 개발에서 변경, 요구사항, 검증 시험, 리뷰 판정, 발행 산출물 사이의 추적성과 근거의 최신성, 기록된 판정의 복원 가능성.

## 0. 결론과 근거의 등급

**결론: 내용 질의 기반 검증을 발행 계약의 일부로 채택하되, 단순 레코드 수 확인이나 SHACL 적합성만으로 발행 성공을 판정하지 않는 것이 타당하다.** 독립 원천에서 동결한 기대 목록과 버전, 그래프의 구조적 제약, 업무 질문에 대한 정확한 결과 집합, 원천 근거의 동일성과 시점, 판정의 복원을 서로 다른 층으로 검사한다. 각 층의 실패를 독립적으로 기록하고, 검사 대상이나 원천을 확인하지 못했을 때는 성공이 아닌 UNKNOWN으로 처리한다.

이 결론은 다음 근거를 결합한 **D103의 설계 권고**이며, 단일 선행논문에서 개발 프로젝트 전체에 대해 성능이 검증된 방식이라는 의미가 아니다.

| 근거 등급 | 내용 | 출처 URL |
|---|---|---|
| 확립: 표준 | RDF 데이터셋과 명명 그래프, SPARQL 질의의 결과 의미론, SHACL 제약과 적합성 보고, PROV 출처 표현, DCAT 버전 관계, RDFC-1.0 정규화 | https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/sparql11-query/ ; https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/vocab-dcat-3/ ; https://www.w3.org/TR/rdf-canon/ |
| 확립: 실증된 방법 | SPARQL 위반 질의로 링크드 데이터의 구체적인 문제를 검출하고, 버전별 질의 결과를 비교하며, 제약 검증 실행 순서를 최적화할 수 있음 | https://doi.org/10.1145/2566486.2568002 ; https://aic.ai.wu.ac.at/qadlod/bear.html ; https://doi.org/10.1145/3442381.3449877 |
| 실무 사례 | 온톨로지 발행 과정의 ROBOT verify/report, 소프트웨어 빌드 출처의 SLSA provenance, 데이터 발행 시 버전 정보와 이력 공개 권고 | https://robot.obolibrary.org/verify.html ; https://robot.obolibrary.org/report ; https://slsa.dev/spec/v1.2/build-provenance ; https://www.w3.org/TR/dwbp/ |
| 제한적·논쟁적 | 이전 버전보다 데이터가 감소하면 오류라는 가정, 제약을 통과하면 사실이 모두 참이라는 해석, 유한한 CQ를 통과하면 모든 질문이 옳다는 해석, 자동 생성된 출처 링크가 실제 의사결정 이유를 보증한다는 해석 | https://doi.org/10.3233/SW-180324 ; https://www.w3.org/TR/owl-primer/ ; https://doi.org/10.1016/j.websem.2019.100534 ; https://www.w3.org/TR/prov-constraints/ |
| 미확립 | 에이전트 보조 개발의 요구→변경→시험→리뷰→결과→발행 그래프에 대해 검증층별 결함 검출률과 지연 시간을 독립적으로 측정한 공개 연구: not found | 위 문헌들은 인접 문제를 다룸. 이 도메인에 직접 대응하는 수치는 본문 합성 실험 외에는 not found. |

### 0.1 조사 방법과 전제

일반 채팅의 웹 검색으로 RDF snapshot validation, RDFUnit, SHACL graph updates, competency question SPARQL, RDF archive benchmark, evolving KB quality, Wikidata missing/obsolete facts, software regression selection 및 provenance를 조사하였다. W3C 권고안, 저자 논문 본문 또는 원문 텍스트, 저자/기관 공식 벤치마크 페이지와 데이터 저장소를 열어 대조했다. 논문 원문은 가능한 경우 표와 실험 조건을 읽었다. PDF 페이지 스크린샷 요청은 캐시 오류로 실패하여 해당 수치는 접근 가능한 원문 추출 텍스트를 사용했다. CQ 분석 논문의 출판사 전체 페이지 직접 열기는 403, Data in Brief의 PMC 직접 열기는 CAPTCHA였으므로 해당 논문은 공개 서지·초록과 저자 데이터 레코드에서 확인 가능한 부분만 사용했다.

체계적 문헌고찰의 완전성을 주장하지 않으며, 실제 대상 프로젝트의 그래프 형상·현재 스키마·원천 장부·운영 SLA·실제 결함 이력은 제공되지 않았다고 가정한다. 따라서 아래의 예시 어휘, 합격 조건, 실험 분할, 수치 기준은 프로젝트에서 확정한 사양이 아니라 **제안**이다. RDF/명명 그래프/SPARQL 1.1을 구현 가정으로 선택한다. 속성 그래프인 경우 Cypher 등으로 동등한 의미의 질의와 검증을 구성할 수 있으나, 이번 조사에서 그 구현 간 성능 동등성은 검증하지 않았다. 공개 대용량 자료는 배포 페이지와 문서를 확인했으나 다운로드 전체와 실행은 하지 않았다. 별도로 작은 합성 RDF 실험은 이 채팅의 로컬 Python 환경에서 실제 실행했다. 이 보고서에서 not found는 검색 범위에서 해당 자료 또는 수치를 확인하지 못했다는 뜻이지 존재하지 않는다는 단정이 아니다.

## 1. (a) 조작적 정의 — 무엇을 관측하며, 무엇을 언제 알고 있는가

### 1.1 검증 대상 및 판정 단위

RDF 데이터셋의 명명 그래프는 그래프 이름과 RDF 그래프의 쌍이다. 이름만으로 그래프 내용이나 최신 버전이라는 사실은 보증되지 않는다. 따라서 발행된 그래프를 검증한다는 말의 의미를 발행 대상과 사용 목적에 맞추어 제한해야 한다. 표준 근거: W3C RDF 1.1 Concepts (2014), https://www.w3.org/TR/rdf11-concepts/#section-dataset ; W3C SPARQL 1.1 Query (2013), https://www.w3.org/TR/sparql11-query/ .

**제안 정의:** 스냅숏 S_v는 발행 버전 v에 귀속된 불변 RDF 데이터셋이며, 원천 스냅숏 M_v는 그래프 생성기와 별도 경로에서 취득한 원천 레코드의 기대 목록(manifest)이다. 원천은 Git commit SHA, 요구사항 revision, 테스트 run ID와 시험 대상 SHA, 리뷰 ID와 리뷰 대상 SHA, 산출물 digest, 판정 규칙 revision을 포함한다. 그래프를 원천으로 하여 기대 목록을 재생성하면 독립성이 사라지므로 금지한다. 출처와 버전의 표현 모델에는 W3C PROV-O, DCAT 3, SLSA build provenance를 참고한다: https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/vocab-dcat-3/ ; https://slsa.dev/spec/v1.2/build-provenance .

| 관측 단위 | 키와 단위 | 질문 및 관찰값 |
|---|---|---|
| 발행 스냅숏 | graphVersion + graph IRI + source commit + digest, 발행 1건 | 올바른 원천 범위로부터 생성된 버전인가 |
| 레코드 | (type, stableID, revision), 레코드 수 [건] | 기대 ID가 모두 존재하고 뜻하지 않은 ID는 없는가 |
| RDF 문장 | (graph, subject, predicate, object), quad 수 [개] | 추가·삭제·치환이 기대 delta와 일치하는가 |
| 필수 제약 | (shape, focus node, constraint component, path), 검사 의무 [건] | 필수 연결·자료형·카디널리티 등 위반이 있는가 |
| 업무 질문 CQ | (queryID, parameter set, graphVersion, oracleVersion), 시험 [건] | 기대 결과 집합과 일치하는가 |
| 근거 | (decisionID, role, sourceID, revision, digest), 근거 의무 [건] | 원천을 읽을 수 있는가, 버전·해시·사용 시점이 맞는가 |
| 판정 | (decisionID, decision revision, policy revision, target revision), 판정 [건] | 판정 상태뿐 아니라 당시 사용된 원천과 이유를 복원할 수 있는가 |
| 재검증 작업 | (changeID, affected productID, checkID), 재검증 의무 [건] | 변경 이후 선택된 검사와 전체 검사 결과가 일치하는가 |

이 표는 D103의 조작적 정의다. 제약 결과의 구조적 단위는 SHACL validation report, 출처 엔터티·활동·행위자는 PROV-O, 결과 조회는 SPARQL에서 근거를 얻는다. https://www.w3.org/TR/shacl/#validation-report ; https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/sparql11-query/ .

### 1.2 시간과 정보집합: 과거 판정과 현재 유효성을 분리

다음 기호를 사용한다(제안, 모든 시각은 UTC로 정규화).

- t_d: 원래 판정 시각 [UTC timestamp]; t_c: 원천 절단 시각(cutoff); t_p: 스냅숏 발행 시각; t_a: 검증 실행 시각; t_ing: 원천 근거를 시스템이 실제 관측/수집한 시각. 시간차는 초 또는 밀리초로 통일.
- v_e(t_c): 원천 e가 계약상 대상으로 삼아야 하는 revision. 단순 최신 HEAD가 아니라 target branch/제품 revision/판정 scope에서 t_c까지 도달할 수 있는 정확한 revision.
- I(t_d): 원래 판정자에게 t_d까지 알려졌고 보존된 원천 레코드, 당시 규칙·도구·설정·필요 시 모델/프롬프트 버전. t_d 이후 도착한 근거는 과거 복원에서 제외한다.
- M_v: t_c에서 동결한 기대 ID, 기대 연결과 버전, 원천 내용 digest, 알려진 제외 사유, 삭제·대체 기록, 질의와 shape의 버전.

PROV-O에는 entity, activity, agent, 생성·사용·파생·revision 관계를 표현할 어휘가 있다. PROV Constraints는 유효한 provenance 기록의 제약과 사건 순서를 정의한다. 그러나 이 표준들은 실제 리뷰 당시 사람이 읽고 숙고한 모든 내용을 자동으로 보장하지 않는다. https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/prov-constraints/ .

구별해야 할 두 질문:

1. 역사적 복원: 당시 근거에 비추어 판정 D가 무엇이었고 어떻게 정당화되었는가? 판정 뒤에 새 근거가 생겼다고 과거 판정 기록을 덮어쓰면 안 된다.
2. 현재 유효성: 새 변경으로 D가 적용되던 전제 또는 시험 대상이 바뀌었는가? 바뀌었다면 과거 판정은 보존하고 현재 적용 상태를 REVALIDATE/STALE로 표시한다.

예: 테스트가 commit A에서 통과했고 commit B를 대상으로 판정하려 한다면, 시험 결과의 출처가 A라는 사실 자체는 틀린 데이터가 아니다. B에 대해 유효함을 주장하려면 변경 영향이 없다는 증거 또는 B에 대한 새 시험이 필요하다. 반대로 B에 맞는 시험을 과거 A 판정의 근거로 끼워 넣는 것도 오류다. 이는 본 보고서의 설계 예이며 소프트웨어 의존성 추적의 근거는 https://slsa.dev/spec/v1.2/build-provenance , 회귀시험 선택의 조건부 안전성 근거는 Rothermel & Harrold, 1998, IEEE Transactions on Software Engineering, 24(6), https://digitalcommons.unl.edu/csearticles/11/ 이다.

### 1.3 발행 합격 조건과 상태

다섯 층 K1~K5의 결과를 PASS/FAIL/UNKNOWN/NOT_APPLICABLE로 구분한다. NOT_APPLICABLE은 사전에 계약으로 명시한 경우만 허용한다. 필수 검사 집합을 K_req라 할 때 제안 합격 조건은 다음과 같다.

$$
PublishPass(v) = IdentityOK(v) \land \bigwedge_{k\in K_{req}} [status(k,v)=PASS].
$$

IdentityOK는 검사한 endpoint의 실제 데이터셋이 요청한 v와 일치한다는 독립 확인이다. 오류 응답, 타임아웃, 빈 결과와 정상적인 0건 결과는 다른 상태로 관리한다. 모든 필수 검사가 성공해도 정의된 범위만 검증된 것이며 실제 세계 사실의 전부를 증명한 것은 아니다. SPARQL dataset 지정의 근거: https://www.w3.org/TR/sparql11-protocol/#specifyingDataset ; SHACL failure 및 report: https://www.w3.org/TR/shacl/#validation .

## 2. (b) 검증 방법과 식

### 2.1 K0: 스냅숏 동일성 및 발행 직후 실제 조회

발행 절차 제안: 생성기 output의 바이트 해시와 manifest를 기록 → 새 version 전용 named graph에 적재 → 독립 읽기 경로에서 버전 IRI 및 내용 검증 → 검증 완료한 불변 버전을 current pointer로 노출 → 실제 소비 endpoint에서 같은 version ID를 다시 읽어 확인. current alias가 바뀌는 동안 다수 질의가 섞이지 않도록 같은 immutable graph를 조회한다. 구체적인 트랜잭션/원자적 포인터 갱신은 저장소 구현 사항으로 본 연구에서는 검증하지 않았다.

W3C Data on the Web Best Practices (2017), BP 7, 8, 11은 버전 표시·이력·버전 URI를 다룬다. DCAT 3(2024)은 dcat:version, dcat:previousVersion, dcat:hasCurrentVersion, dcat:hasVersion 등의 표현을 제공한다. https://www.w3.org/TR/dwbp/#dataVersioning ; https://www.w3.org/TR/vocab-dcat-3/#dataset-versions .

정규화된 RDF 내용 동일성은 다음처럼 운영할 수 있다.

$$
H_v=\mathrm{SHA256}(\mathrm{UTF8}(\mathrm{RDFC1.0}(S_v))).
$$

H_v는 256비트 digest; RDFC1.0은 W3C RDF Dataset Canonicalization(2024)에 정의된 정규화 알고리즘; S_v의 범위, blank node 처리, 명명 그래프 이름 및 추론 적용 여부를 동일하게 고정해야 한다. 직렬화 원본 바이트 해시와 정규화 내용 해시를 분리한다. RDFC는 RDF 데이터셋의 구조적 동일성에 관한 것으로, OWL 논리적 동치 또는 사실의 참을 검증하는 것이 아니다. 해시가 동일하더라도 신뢰할 수 없는 원천이 잘못 작성되었을 수 있다. https://www.w3.org/TR/rdf-canon/ .

**중요:** 기대 해시를 독립적으로 만들 수 있다면 매우 강한 비교 기준이다. 다만 생성기 스스로 계산한 해시만 다시 확인하는 경우 적재 무결성만 검사한다. RDF 데이터셋 전체 정규화 비용이 크거나 보존 형태가 다르면 K1~K5로 검증 범위를 명시하는 것이 대안이지, 해시가 필요 없다는 뜻이 아니다. 이 비용과 최적 전환 크기: not found.

### 2.2 K1: 레코드·문장 수, 타입 및 ID 대조

타입 c에 대해 E_c를 독립 manifest의 기대 레코드 ID 집합, O_c를 스냅숏에서 관측한 ID 집합으로 둔다. E/O가 RDF triple 수와 같은 단위가 아님에 유의한다. 다음은 D103 제안 지표이다.

$$
\Delta N_c=|O_c|-|E_c|,\quad
C_c=\frac{|O_c\cap E_c|}{|E_c|},\quad
X_c=\frac{|O_c\setminus E_c|}{|O_c|}.
$$

ΔN은 레코드 [건]; C는 기대 레코드 포함률, X는 예상 밖 레코드 비율 [0~1]. 누락 수 FN_c=|E_c \ O_c|, 과잉 수 FP_c=|O_c \ E_c|, 각각 [건]. 분모가 0이면 NA로 기록하고 원시 건수를 별도로 공개한다. 전체를 합산할 때 타입 중복을 허용하는지 명시한다.

RDF 그래프는 triple의 집합이며 SPARQL SELECT 결과는 중복을 포함할 수 있으므로 목적별로 COUNT(*)와 COUNT(DISTINCT ?s)를 구분해야 한다. 출처: https://www.w3.org/TR/rdf11-concepts/#section-rdf-graph ; https://www.w3.org/TR/sparql11-query/#aggregates .

예시 질의(사용하는 그래프와 namespace는 제안 가상값):

```sparql
PREFIX x: <urn:d103:>
SELECT ?type (COUNT(DISTINCT ?s) AS ?n)
WHERE {
  GRAPH <urn:d103:graph:v2> { ?s a ?type }
}
GROUP BY ?type
```

```sparql
PREFIX x: <urn:d103:>
SELECT ?id
WHERE {
  GRAPH <urn:d103:manifest:v2> { ?id a x:ExpectedDecision }
  FILTER NOT EXISTS {
    GRAPH <urn:d103:graph:v2> { ?id a x:Decision }
  }
}
```

두 번째 질의의 반대 방향도 실행한다. 100건 기대, 100건 관측이라도 1건 누락과 1건 잘못된 삽입이 상쇄되는 반례는 계산상 가능하다. 이전 버전의 단순 건수와 같아야 한다는 조건 대신 기대 delta와 비교한다. 빈 클래스, 완전히 빠진 named graph, 타입이 탈락한 노드는 명시적으로 별도 manifest에서 검사한다.

동적 변화량의 제안:

$$
A_i=G_i\setminus G_{i-1},\quad B_i=G_{i-1}\setminus G_i,\quad
J_i=\frac{|A_i|+|B_i|}{|G_i\cup G_{i-1}|}.
$$

G_i는 버전 i의 triple 집합(quad를 사용할 경우 두 집합을 quad로 통일); A_i/B_i 추가/삭제 [개], J_i는 대칭차 비율 [0~1]. 합집합이 비면 NA. 이 정의는 Jaccard distance의 집합식이며 D103에서 선택한 것으로, BEAR의 보고된 change ratio와 동일한 분모라고 가정하지 않는다. 실제 삭제가 승인되었는지를 기대 delta/삭제 승인 기록과 비교한다. 버전별 materialization, diff, version query의 실증 근거: Fernández, Umbrich, Polleres, Knuth (2016), SEMANTICS '16, pp.41–48, Evaluating Query and Storage Strategies for RDF Archives, https://aic.ai.wu.ac.at/qadlod/bear.html .

### 2.3 K2: SHACL 구조와 참조 무결성

W3C Shapes Constraint Language(2017)는 data graph를 shapes graph에 대해 검증하고 결과 보고를 RDF로 표현한다. sh:minCount, sh:maxCount, sh:datatype, sh:class, sh:nodeKind, sh:in 등 제약을 이용한다. OWL의 개방세계 의미론에서 사실 누락은 그 사실이 거짓이라는 뜻이 아니며, SHACL의 기대 제약을 통한 데이터 검증과 OWL 추론은 다른 문제이다. https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/owl-primer/ .

제안 shape 예시: 실제 도메인의 결정이 여러 테스트/리뷰에 의존할 수 있으므로 아래에서는 최소 1개로 설정하되, 1개로 제한하는 경우는 단일 판정 키 등 계약이 명시한 곳뿐이다.

```turtle
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix x: <urn:d103:> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
x:DecisionShape a sh:NodeShape ;
  sh:targetClass x:Decision ;
  sh:property [ sh:path x:req ; sh:minCount 1 ;
                sh:class x:Requirement ] ;
  sh:property [ sh:path x:change ; sh:minCount 1 ;
                sh:class x:Change ] ;
  sh:property [ sh:path x:test ; sh:minCount 1 ;
                sh:class x:Test ] ;
  sh:property [ sh:path x:review ; sh:minCount 1 ;
                sh:class x:Review ] ;
  sh:property [ sh:path x:artifact ; sh:minCount 1 ;
                sh:class x:Artifact ] ;
  sh:property [ sh:path x:outcome ; sh:minCount 1 ;
                sh:maxCount 1 ; sh:in ("accept" "reject" "pending") ] .
x:TestShape a sh:NodeShape ;
  sh:targetClass x:Test ;
  sh:property [ sh:path x:version ; sh:minCount 1 ;
                sh:maxCount 1 ; sh:datatype xsd:string ] .
```

근거 및 문법: https://www.w3.org/TR/shacl/#core-components . 누락된 판정 노드 전체에 대해서는 targetClass shape가 발동하지 않을 수 있다. 이를 보완하는 방법은 기대 ID를 manifest에서 열거한 뒤 K1에서 대조하거나 해당 ID를 targetNode로 생성하는 것이다. 추론의 유무, imports, severity 정책, 검증기의 버전과 지원 기능을 고정한다. 재귀 shape의 처리 방식은 SHACL 2017에서 정의하지 않는 영역이므로 임의 구현에 기대지 않는다. https://www.w3.org/TR/shacl/#shacl-recursion .

K2의 정량 평가(제안): E_shape를 사전에 정의된 (focusNode, constraintID) 의무 집합으로, Z를 검사 완료한 의무, V를 하나 이상의 위반이 있는 의무 집합으로 둔다.

$$
Coverage_{shape}=\frac{|Z|}{|E_{shape}|},\qquad
Rate_{violation}=\frac{|V\cap Z|}{|Z|}.
$$

단위는 의무 [건] 또는 비율. 같은 노드에서 복수의 결과가 나온 경우 report row 개수와 위반한 고유 의무 수를 별도로 표시한다. 대상 노드 자체가 없는 경우 coverage 누락으로 분류한다. SHACL report는 상세 결과와 sh:conforms를 제공하지만 이 커버리지 분모 자체를 자동으로 보장하지 않으므로 독립 목록이 필요하다. https://www.w3.org/TR/shacl/#validation-report .

### 2.4 K3: 업무 적합성을 검증하는 competency question(CQ)

Wiśniewski, Potoniec, Ławrynowicz, Keet (2019), Journal of Web Semantics 59, 100534은 CQ와 SPARQL-OWL formalization을 분석했다. 공개 자료의 주 대상은 TBox이다. 실제 레코드의 연결과 판정 복원은 별도의 ABox CQ를 정의해야 한다. https://doi.org/10.1016/j.websem.2019.100534 ; Potoniec et al. (2020), Data in Brief 29, 105098, https://doi.org/10.1016/j.dib.2019.105098 .

다음은 개발 그래프에 대한 제안 CQ 계약이다. 모든 CQ는 queryID, 자연어 의미, 입력 parameter, graph/version, expected result, entailment regime, fixture source, severity, timeout, query revision을 보관한다.

| CQ ID | 업무 질문 | 기대 결과/비교 |
|---|---|---|
| CQ-01 | 이번 변경이 수정한 요구사항은 무엇인가? | changeID, requirementID, requirementRevision의 정확한 집합 |
| CQ-02 | 어떤 검증이 어떤 변경 revision을 대상으로 실행되었는가? | testRunID, codeSHA, testRevision, result, runTime |
| CQ-03 | 승인 판정이 어떤 리뷰와 검증을 근거로 삼았는가? | decisionID, reviewID, testRunID, policyRevision |
| CQ-04 | 발행 artifact가 어떤 원천과 판정을 참조하는가? | artifactID, digest, codeSHA, decisionID |
| CQ-05 | t_d에 알려진 판정 근거와 이유를 찾을 수 있는가? | sourceID, sourceRevision, anchor, digest, rationale |
| CQ-06 | 변경 후 무효가 된 판정/근거/산출물은 무엇인가? | 영향받은 ID와 이유, 재검증 의무 |
| CQ-07 | 필요한 검증이나 리뷰가 없는 승인 판정이 있는가? | 정상 fixture에서는 빈 위반 집합, 결함 fixture에서 기대 위반 ID |
| CQ-08 | 새로 변경되어야 할 연결이 실제로 바뀌었고, 무관한 연결은 보존되었는가? | 기대 added/removed/unchanged answer rows |

질의 예시(완전한 실제 스키마는 미정):

```sparql
PREFIX x: <urn:d103:>
SELECT DISTINCT ?d ?r ?c ?t ?review ?artifact ?outcome
WHERE {
  GRAPH <urn:d103:graph:v2> {
    ?d a x:Decision ; x:req ?r ; x:change ?c ;
       x:test ?t ; x:review ?review ;
       x:artifact ?artifact ; x:outcome ?outcome .
  }
}
```

**빈 결과만 검사하지 말고 기대 행과 비교해야 한다.** SELECT DISTINCT를 써서 의도한 단위의 집합을 비교하는 예이다. 실제 CQ가 bag semantics를 요구하면 각 행 multiplicity를 보존한다. IRI, literal datatype, language tag, blank-node canonicalization 규칙을 동결한다. LIMIT이나 정렬의 우연한 결과를 정확성으로 보지 않는다. https://www.w3.org/TR/sparql11-query/#solutionModifiers ; https://www.w3.org/TR/rdf-canon/ .

질의 q의 기대 결과 집합 E_q와 관측 결과 O_q에 대해 다음 제안 지표를 사용한다.

$$
P_q=\frac{|O_q\cap E_q|}{|O_q|},\quad
R_q=\frac{|O_q\cap E_q|}{|E_q|},\quad
EM_q=\mathbf 1[O_q=E_q].
$$

P/R은 행 단위 precision/recall, EM은 질의 단위 exact match. 분모 0이면 precision/recall을 NA로 두고 EM을 보고한다. E=O=∅는 EM=1이지만 결함이 있을 때 비어서는 안 되는 음성/양성 fixture를 함께 넣어 vacuous success를 방지한다. 전체 CQ 정확 일치율은 Σ EM_q / 실행 가능한 기대 CQ 수 [질의 비율]; UNKNOWN도 별도 분모로 보고하고 필수 CQ가 UNKNOWN이면 발행을 막는다.

버전 비교:

$$
Mat(q,i)=q(G_i),\quad
Diff^+(q,i,j)=Mat(q,j)\setminus Mat(q,i),\quad
Diff^-(q,i,j)=Mat(q,i)\setminus Mat(q,j).
$$

단위는 결과 행 [개]. Ver(q)는 행이 성립한 버전과 행의 쌍 집합이다. BEAR의 세 질의 유형을 D103의 set semantics로 옮긴 것이다. https://aic.ai.wu.ac.at/qadlod/bear.html .

### 2.5 K4: 버전 노후화, 근거의 최신성과 유효성

**최신 날짜와 올바른 버전은 동일하지 않다.** 계약이 요구한 원천 snapshot에서 선택한 버전, 변경된 범위, 유효 기간을 구분한다. PROV revision 및 invalidation과 DCAT version chain을 사용할 수 있다. https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/vocab-dcat-3/ .

각 필수 근거 의무 e∈E_v에 대해 판정 시점/검증 scope에 맞는 기대 (sourceID, revision, digest, targetSHA)와 실제 값을 대조한다. I_e는 검증 결과로 확인된 일치이면 1, 확인된 불일치이면 0, 원천 접근 실패 또는 기대값 미정이면 ?로 둔다.

$$
StaleRate=\frac{N_{stale}}{|E_v|},\quad
UnknownRate=\frac{N_{unknown}}{|E_v|},\quad
CurrentCoverage=\frac{N_{current}}{|E_v|}.
$$

세 분류는 상호 배타적이다. N_stale은 필수 근거의 버전 불일치 또는 계약상 무효인 것이 확인된 건수, N_unknown은 존재 여부·동일성을 확정할 수 없는 건수, N_current는 계약상 일치하는 건수. 단위 [건] 또는 [0~1]. 누락이 명백하면 별도 Missing subtype으로 FAIL이며, 위 식에서는 N_stale을 포함한 N_invalid로 확장해 집계하고 stale-only 수치를 별도 보고한다. Missing을 미확인과 섞지 않는다. 정확한 분모는 관측된 링크 수가 아니라 기대 의무 수다. 분모가 비면 NA. 시간 관련 측정은 다음과 같다.

$$
L_{ingest}=t_{ing}-t_{source},\quad
L_{publish}=t_p-t_c,\quad
Age_e(t_a)=t_a-t_{lastVerified,e}.
$$

L 및 Age 단위는 초; t_source는 해당 source revision의 공개/기록 시각, t_lastVerified는 동일 내용을 성공적으로 대조한 시각. 음수는 시계 또는 메타데이터 오류로 조사하며 임의 보정하지 않는다. 시간차가 작아도 잘못된 SHA를 참조할 수 있고, 시간차가 커도 불변 원천은 여전히 유효할 수 있다.

관련 선행 지표: Zaveri, Rula, Maurino, Pietrobon, Lehmann, Auer, Quality assessment for Linked Data: A Survey, Semantic Web, 2015 온라인 공개, DOI 10.3233/SW-150175, https://doi.org/10.3233/SW-150175 의 timeliness 지표 TI1:

$$
Timeliness = \max(0,1-currency/volatility).
$$

currency는 이용자에게 전달될 때 데이터의 나이 [시간], volatility는 데이터가 유효하게 남는 기간 [같은 시간 단위, 양수]. 0~1 범위의 점수다. 이는 TTL/변동 주기가 의미 있는 데이터에서 참고할 수 있는 지표이며, Git revision 기반 근거의 정확한 적합성을 대체하지 않는다. D103의 보편 TTL 또는 허용 노후화 기간: not found.

예시(원천 manifest가 의무별 기대 버전을 제공하는 경우):

```sparql
PREFIX x: <urn:d103:>
SELECT ?t ?expected ?actual
WHERE {
  GRAPH <urn:d103:manifest:v2> { ?t x:expectedVersion ?expected }
  OPTIONAL {
    GRAPH <urn:d103:graph:v2> { ?t x:version ?actual }
  }
  FILTER(!BOUND(?actual) || !sameTerm(?expected, ?actual))
}
```

버전 값의 자료형과 중복은 K2에서 검사한다. sourceID와 digest 및 테스트 대상 SHA에도 같은 검사를 시행한다. 원천의 동일 버전이라도 실제 바이트가 변조되면 실패 처리한다. Git branch 이동 및 merge 관계를 단순 숫자나 시간 대소 관계로 판정하지 않는다.

### 2.6 K5: 기록된 판정의 근거 복원

PROV-O(2013, editors Timothy Lebo, Satya Sahoo, Deborah McGuinness)와 PROV Constraints(2013, editors James Cheney, Paolo Missier, Luc Moreau)는 근거 생성·사용의 기록과 그 제약을 표준화한다. SLSA v1.2 Build Provenance는 artifact subject와 build definition, resolved dependencies, run details를 기록하는 사례다. https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/prov-constraints/ ; https://slsa.dev/spec/v1.2/build-provenance .

D103의 제안은 판정 재현을 두 종류로 나누는 것이다.

- 기록 복원: decisionID, revision, actor/agent, decisionTime, outcome, policyID@revision, candidate alternatives, evidenceID@revision, source URI와 위치(anchor), digest, rationale를 복구하여 원천 바이트와 대조. 원천이 소실되었거나 승인 시점의 정보인지 확인할 수 없으면 UNKNOWN.
- 규칙 재실행: 기록된 규칙 f_p와 당시 정보 I(t_d)를 입력으로 주어 다시 얻은 결과 d'와 실제 기록 d를 비교. 임의 자유서술, 사람 판단 및 비결정적인 에이전트는 동일 토큰/같은 결정을 보장하지 않으므로 원래 출력, 근거, 설정과 허용된 비교 방법을 보존하고 재실행 가능 범위를 명시한다.

$$
\hat d_i=f_{p_i}(I_i(t_{d_i})),\qquad
R_{record}=\frac{\sum_{i\in D}\mathbf1[allRequiredSourcesVerified_i]}{|D|},
$$

$$
R_{replay}=\frac{\sum_{i\in D_{det}}\mathbf1[\hat d_i=d_i\land evidenceVerified_i]}{|D_{det}|}.
$$

D는 기대 manifest 내 감사 대상 판정 집합 [건]; D_det는 그 중 사전 지정된 결정적 규칙의 대상 집합; f_p는 고정 policy revision p의 평가 함수; d_i와 hat d_i는 판정 상태 또는 사전 정의한 결과 튜플. 분모 0은 NA, 복원 불능은 성공으로 계산하지 않는다. 기록 복원율과 규칙 재실행 일치율을 구분하며 주관적 판단의 타당성/설명 인과성은 독립 리뷰 대상이다. 근거 문서가 조회된다는 것만으로 그 근거가 원래 실제로 사용되었다는 보증은 없다.

권장 감사 레코드(예시):

```text
snapshotID, decisionID@revision, targetProduct@revision
recordedOutcome, decisionTime, policyID@revision
inputCutoff, evidenceRole, evidenceID@revision
immutableSourceURI, exactSourceAnchor, contentDigest
sourceObservedTime, evidenceGeneratedTime
actualQueryResultHash, expectedQueryResultHash
decisionRationale, replayOutcome, validationStatus
```

그래프의 검증 결과도 새 provenance entity로 저장하고 원천 판정을 변조하지 않는다. 측정 기록의 표현으로 W3C Data Quality Vocabulary(2016 Working Group Note)를 참고할 수 있으나, 이는 모든 품질 측정값의 보편 정의를 강제하는 Recommendation이 아니다. https://www.w3.org/TR/vocab-dqv/ .

### 2.7 선택적 재검증: 변경 영향과 안전성

Rothermel & Harrold (1998), IEEE TSE 24(6), Empirical Studies of a Safe Regression Test Selection Technique는 전체 재시험 대비 선택적 회귀시험의 조건부 안전성과 비용 효과의 편차를 실증적으로 다룬다. https://digitalcommons.unl.edu/csearticles/11/ . 그래프 제약 자체가 변경 아래 보존되는지를 정적으로 분석하는 접근으로 Ahmetaj, Konstantinidis, Ortiz, Pareti, Simkus (2025), SHACL Validation under Graph Updates (Extended Paper), arXiv preprint, https://arxiv.org/abs/2508.00137 이 있다. 이 연구의 정적 안전 조건이 대상 제품에서 자동으로 성립한다고 가정하지 않는다.

제안: 변경 delta Δ와 검사 의존성 R을 기록한다. R은 (원천/술어/클래스/업무 규칙/graph scope → check) 방향의 의존성이다. 변경에서 도달 가능한 검사와 발행 핵심 invariant를 선택한다.

$$
K_{sel}(\Delta)=K_{mandatory}\cup \{k\in K:Dep(k)\cap Closure_R(\Delta)\ne\emptyset\}.
$$

K는 전체 검사 집합, K_mandatory는 버전/manifest/핵심 판정 등 매번 필요한 검사; Dep(k)는 해당 검사가 읽거나 영향을 받는 입력; Closure_R는 변경의 추이적 영향 범위. 단위는 검사 [개].

안전 조건(제안):

$$
Fail(K_{all},G_v)\subseteq K_{sel}(\Delta)
$$

여기서 Fail은 전체 실행에서 발견된 실패 검사 ID의 집합이며, 이전 버전은 검증되어 있었고 원천·query·shape·추론·외부 정책 변경이 모두 delta에 들어간다는 전제가 필요하다. 선택되지 않은 검사가 실제로 실패하면 이 안전 조건의 반례다. SPARQL FILTER NOT EXISTS, COUNT, OPTIONAL, property path, subquery, 전역 유일성, class inference, 삭제와 규칙 변경은 영향 범위를 넓힐 수 있으므로 단순 변경 노드의 이웃만으로 안전하다고 판단하지 않는다. 의존성이 불명확하면 전체 검증을 실행한다. 표준 질의 의미론: https://www.w3.org/TR/sparql11-query/ ; SHACL 변화 연구: https://arxiv.org/abs/2508.00137 .

## 3. (c) 보고된 수치와 이전 가능 조건

다음 표는 실제 공개 연구/공식 데이터 페이지의 숫자를 문맥과 함께 옮겼다. 프로젝트의 허용 기준 또는 예상 성능으로 간주하지 않는다.

| 연구 및 수치 | 단위·분모와 조건 | 해석·이전 한계 | 원문 URL |
|---|---|---|---|
| Kontokostas, Westphal, Auer, Hellmann, Lehmann, Cornelissen, Zaveri (2014), WWW, Test-driven Evaluation of Linked Data Quality, Table 5: 5개 데이터셋, triple 수 60,017,091~817,467,330, 검사 536~6,064개, 보고 오류/고유 subject 0.18~3.74 | 자료별 질의 수, 오류 결과 수/고유 subject 수. 예: DBpedia 63,644,169 오류 / 24,922,670 subject ≈ 2.55 | 오류 행은 서로 중복될 수 있고 수치가 1을 넘어갈 수 있다. 검출률·실제 오류 확률이 아님. 데이터와 규칙에 따라 다름. 논문 표의 DBpedia 검사 세부 합계가 일치하지 않아 pass/fail 비율 재계산은 하지 않음 | https://jens-lehmann.org/files/2014/www_test_driven_ld_quality.pdf ; https://doi.org/10.1145/2566486.2568002 |
| Figuera, Rohde, Vidal (2021), The Web Conference, Trav-SHACL: 27 testbed, 약 1M~34M triples, 164 constraints, 최고 28.93배 빠른 검증 | 9개 데이터셋×3 shape schema; 11 엔진 구성, 297 조합 각각 5회; 캐시 flush; Virtuoso 7.20.3229, Xeon E5-1630v4, 64 GiB RAM. wall-clock seconds. 원문 Fig.5와 §4.2에서 작은 그래프/낮은 무효 비율의 경우 baseline이 1.18배 빠른 반례 | 최적화 결과는 그래프 크기, 제약 의존성, 무효 대상 비율과 저장소에 의존; 28.93을 D103의 속도 향상 목표나 평균으로 사용하지 않음 | https://arxiv.org/pdf/2101.07136 ; https://doi.org/10.1145/3442381.3449877 ; https://doi.org/10.25835/0035739 |
| Wiśniewski et al. (2019), J. Web Semantics; Potoniec et al. (2020), Data in Brief: 234 CQ, 131 SPARQL-OWL 질의, 5개 온톨로지 | 질문과 formalization의 개수, TBox 중심; 131/234는 자료의 개수 관계이지 ABox 질의 통과율이 아님 | 자연어 CQ가 모두 하나의 실행 가능한 질의로 매핑된다고 가정하지 말 것. 업무별 ABox oracle 필요 | https://doi.org/10.1016/j.websem.2019.100534 ; https://doi.org/10.1016/j.dib.2019.105098 ; https://data.mendeley.com/datasets/pp6hmfxgfg/1 |
| Fernández et al. (2016), SEMANTICS '16, BEAR-A: 58 주간 버전, 시작 약 30M/마지막 약 66M triples, 평균 change ratio 31% | 원 저자 사이트의 데이터 통계 기준; 변화율은 해당 사이트 정의에 따름. 문맥 제거 및 중복 제거, blank node Skolem IRI 치환 | 데이터 수의 큰 변화가 정상일 수 있음; D103 J_i와 혼용 금지 | https://aic.ai.wu.ac.at/qadlod/bear.html |
| BEAR-B: 21,046 instant/1,299 hour/89 day 버전, 처음 33,502/마지막 43,907 triples. 평균 change ratio 0.011%, 0.304%, 1.778% 순 | 2015년 8~10월 DBpedia Live의 가장 변동이 큰 100 resource; 업데이트 집계 주기별 수치. 집계 주기가 다르면 중간 변경이 사라짐 | 버전마다 발생하는 변화 규모 차이를 시험하는 적절한 자료이나 프로젝트의 대표 변경률은 아님 | https://aic.ai.wu.ac.at/qadlod/bear.html |
| BEAR-B 버전 조회 평균 지연: day 0.43~1,775 ms, hour 2.49~6,473 ms (저자 사이트 Ver(Q) 표의 엔진·저장 정책별 최솟값~최댓값) | 질의 평균 ms. Jena TDB 3.2.0/HDT, 2× Xeon E5-2650v2, RAM 171 GB, 4 HDD RAID5, Ubuntu 14.04.5 VM; Jena warm 조건 | 전체 발행 검증 지연이 아니며 캐시·인덱스·버전 보존 방식에 의존. 원격 endpoint로 직접 이전 불가 | https://aic.ai.wu.ac.at/qadlod/bear.html |
| Ngonga Ngomo, Fundulaki, Krithara, Rashid, Torchiano, Rizzo, Mihindukulasooriya, Corcho (2019), Semantic Web, A quality assessment approach for evolving knowledge bases, DBpedia 201510→201604 Table 9: foaf:Person 396 common properties 중 265 complete(66.92%), 131 incomplete; 10 class 보고된 비율 66.92~94.35% | 비교된 클래스별 속성 개수 기준. 빈도 감소를 문제 후보로 보는 진화 기반 heuristic | 모든 제거가 잘못이라는 전제가 성립하지 않으므로 실제 완전성·결함 검출 recall과 다름. 원문 Place 행의 표에 소폭 합계 불일치가 있어 해당 행 재계산은 하지 않음 | https://doi.org/10.3233/SW-180324 |
| Ammar Khodja, Béchet, Brabant, Nasr, Lecorvé (2024), LREC-COLING, WikiFactDiff, Table 2: 454,365 triples, 327,688 updates, 32,875 ReplaceObject, 2,798 Archive | 2021-01-04/2023-02-27 Wikidata 상태 비교. 원문의 업데이트 유형별 개수; triple과 업데이트의 단위가 다름 | stale·missing 반례 구축에 직접 유용. 단, 필터링·단순화된 내용이며 실제 세계 진실의 독립 확증은 아님 | https://aclanthology.org/2024.lrec-main.1532/ ; https://aclanthology.org/2024.lrec-main.1532.pdf |
| Stanford OGB WikiKG90Mv2: 91,230,610 entities, 1,387 relations, 601,062,811 triples, 2021-05-17/06-07/06-28 시점 split | 프로젝트 공식 benchmark 문서의 개수; 초기 시점 entity/relation을 대상으로 후속 추가 triple을 분리 | 실제 시간 기반 누락 자료에 강점, RDF 명명 그래프·삭제·판정 복원 검증용은 아님; 일부 테스트 정답의 접근 제한 주의 | https://ogb.stanford.edu/docs/lsc/wikikg90mv2/ |

### 3.1 수치가 전이되는 조건

제약 문법 및 집합 비교의 정의는 동일한 RDF/SPARQL 의미론에서 적용 가능하다. 그러나 검출률의 이전에는 defect type 분포, oracle 완전성, 타입/술어/형상/질의 분포, 실제 변경 이력과 실패 정의가 유사해야 한다. 지연 비교에는 엔진 및 버전, 인덱싱, 데이터 크기, query result cardinality, graph scope, warm/cold cache, 서버·네트워크, 동시성, 결과 물질화 여부가 일치하거나 차이를 통제해야 한다. Trav-SHACL과 BEAR의 조건별 실험이 이 제한을 뒷받침한다: https://arxiv.org/pdf/2101.07136 ; https://aic.ai.wu.ac.at/qadlod/bear.html .

검증 대상인 개발 그래프에서 층별 평균/95백분위 지연 시간, 실제 stale 비율, 오류 종류별 탐지율, 보편적으로 적절한 최소 CQ 수, 보편적인 허용 지연, 실제 의사결정 복원율: **not found**. 실제 프로젝트에서 별도의 계측이 필요하다.

### 3.2 확립·실무·논쟁 구분

- 확립: 표준화된 질의와 제약은 주어진 데이터에 대해 위반 또는 기대 행 불일치를 계산한다. RDFUnit 논문은 도메인 규칙을 담은 위반 질의의 활용을 보였다. https://doi.org/10.1145/2566486.2568002 ; https://www.w3.org/TR/shacl/ .
- 실무: ROBOT의 verify는 위반 행이 나오면 실패시키며, report는 품질 검사 수준을 설정하는 사례다. Jackson, Balhoff, Douglass, Harris, Mungall, Overton (2019), BMC Bioinformatics 20, 407, https://doi.org/10.1186/s12859-019-3002-3 ; https://robot.obolibrary.org/verify.html ; https://robot.obolibrary.org/report . 이러한 구현이 개발 그래프에서 보편적으로 쓰인다는 도입률: not found.
- 제한/논쟁: shape 적합성으로 데이터 사실의 완전성·진실을 보장한다는 결론은 개방세계 의미론과 검증 범위의 구별을 놓친다. 이전 버전보다 레코드가 감소했다고 오류로 간주하는 것은 삭제 승인, 데이터 정정, 실제 범위 변화의 반례가 존재한다. https://www.w3.org/TR/owl-primer/ ; https://doi.org/10.3233/SW-180324 . CQ 통과의 해석은 지정된 질문과 oracle 범위에 제한한다. https://doi.org/10.1016/j.websem.2019.100534 .

## 4. (d) 공개 검증 자료와 의도적 incomplete/stale 스냅숏

### 4.1 접근 가능한 공개 자료

| 자료 / 성격 | 얻을 수 있는 것과 접속 | 접근 조건/한계 |
|---|---|---|
| BEAR-A/B/C — 버전 그래프 원본 + 질의 workload | https://aic.ai.wu.ac.at/qadlod/bear.html ; 코드 https://github.com/webdata/BEAR . A 58 snapshots; B 89 day versions부터 시작 가능, 사이트의 day 독립 사본 다운로드 표 32 MB 압축, change-based 1.1 MB. B의 단순 lookup 62개, join 20개, C의 10개 복합 질의. A/B에는 결과 다운로드 표 제공 | 코드 LGPL-3.0 표시. 원천 데이터 전체에 동일한 라이선스가 적용된다는 근거: not found. 원천별 재배포 조건 확인. 실제 snapshot은 의도적 불량이 아니라 자연 변화이며 이전 버전은 자기 시점에서는 정상. 다운로드 링크 및 설명을 확인했으나 파일 무결성/실제 다운로드 성공은 미검증 |
| Trav-SHACL testbeds — 의도적인 잘못된 관계 | https://data.uni-hannover.de/dataset/trav-shacl-benchmarks-experimental-settings-and-evaluation ; https://doi.org/10.25835/0035739 . LUBM 기반 소/중/대 × 3개 variant, data Turtle, shape, 실행 스크립트. 8/32/256 universities | CC BY 3.0. 대학 연결 변경을 통해 무효 대상 비율을 만든 자료; 동일 시점의 fault variants이지 실제 개발 버전 역사나 stale digest 데이터가 아님 |
| W3C SHACL test suite — 표준 검증기 적합성 시험 | https://w3c.github.io/data-shapes/data-shapes-test-suite/ . manifest가 dataGraph, shapesGraph, 기대 report를 지정. 정상/위반/검증 실패 구별 | 공개 웹 접근; 개별 파일 재배포 라이선스는 이번 조사에서 not found. 작은 제약 시험으로 실제 snapshot version이나 판정의 의미를 담지 않음 |
| WikiFactDiff — 공개 시점 쌍의 stale/누락 정답 구축용 | https://huggingface.co/datasets/Orange/WikiFactDiff ; 논문 https://aclanthology.org/2024.lrec-main.1532/ ; 생성 코드 https://github.com/Orange-OpenSource/WikiFactDiff . 20210104-20230227_legacy 권장 configuration, new/static/obsolete 라벨 triple | 데이터 카드 CC BY-SA 4.0. 원래는 LLM 지식 갱신 벤치마크; 전체 원본 RDF graph dump가 아니라 필터링된 triple/업데이트 데이터이다. 원문 사실의 qualifier 대부분을 단순화했으므로 의미 유효 시점과 실제 기록 시점을 주의. 비권장 개발 configuration과 legacy를 섞지 말 것 |
| WikiKG90Mv2 — 의도적으로 미래 추가 사실을 training에서 분리한 시간 split | https://ogb.stanford.edu/docs/lsc/wikikg90mv2/ . 날짜가 다른 Wikidata dump에서 초기 사실과 나중의 추가 사실을 분리. Python dataset interface | CC0. 전체 해제 후 약 159 GB(공식 문서). 숨겨진 테스트 정답은 공개 검증 자료로 직접 사용하지 말고 공개 validation 사용. 추가 사실에 집중하여 obsolete 삭제와 provenance는 충분치 않음 |
| CQ/SPARQL-OWL corpus | https://data.mendeley.com/datasets/pp6hmfxgfg/1 ; https://doi.org/10.1016/j.dib.2019.105098 . 공개 버전 1, CQ와 formalization | CC BY-NC 3.0. 영리 서비스/재배포에 이용하기 전 조건 확인. TBox 중심; ABox의 소실·stale을 판정하는 버전 자료 아님 |
| Wikidata 원천 | https://www.wikidata.org/wiki/Wikidata:Data_access ; https://www.wikidata.org/wiki/Wikidata:Licensing ; 이력 질의 서비스 https://www.wikidata.org/wiki/Wikidata:History_Query_Service | 구조화 데이터 CC0, 기타 namespace 텍스트 CC BY-SA 4.0. History Query Service는 공식 페이지에 종료 표시. 현재 live endpoint를 과거 revision의 보증으로 사용하지 말 것 |

요구→변경→시험→리뷰→발행 artifact와 당시 판정 원천이 전부 포함되어 있고, 의도적 누락/노후화 버전의 정답 및 검사별 지연이 공개된 하나의 통합 개발 벤치마크: **not found**. 공개 자료를 결합해 문제별 검증은 가능하나 통합 벤치마크가 이미 존재하는 것처럼 말하지 않는다.

### 4.2 재현 가능한 공개 데이터 기반 결함 주입 프로토콜(제안, 이번 채팅에서 미실행)

A. BEAR-B day의 89개 독립 복사 버전(저자 사이트 다운로드 표)을 사용한다. 각 파일에서 버전 index 및 checksum을 기록하고 query와 정답 결과가 있는 것부터 사용한다. 0~59를 개발, 60~74를 검증, 75~88을 홀드아웃으로 사전 고정한다(분할은 D103 제안이며 원 논문 분할이 아님). 버전 쌍을 경계 밖으로 공유하지 않는다. 개발 세트에서 질의 종류/정답 비교 방식을 동결한 뒤 홀드아웃을 실행한다. 자료와 정답: https://aic.ai.wu.ac.at/qadlod/bear.html .

B. 각 최신 G_j를 깨끗한 control로 사용한다. 이전 G_(j-1)을 G_j의 이름/발행 label 아래 잘못 제시한 stale mutant를 구성한다. 또 G_j \ G_(j-1)에서 추가될 triple을 일부 누락시키고, 삭제 대상 triple을 과거 버전에서 복사해 남기는 partial refresh mutant를 구성한다. 차이가 없는 쌍은 해당 mutation을 제외하고 이유를 적는다. 삭제된 사실이 정상적으로 없어지는 버전은 반드시 clean control로 유지한다.

C. 결함 표본: 무작위/필수 연결/전 노드 삭제, 같은 개수의 잘못된 추가와 누락, 이전 값 유지, 잘못된 그래프 이름, 올바른 타입의 다른 연결 대상, 원천 digest 불일치, 판정 시점 이후 근거 사용을 구분한다. 순수 RDF 버전 자료에서 존재하지 않는 source digest나 판정 시점은 합성 metadata layer로 추가하고 실제 원천 제공 정보와 구분한다. 난수 seed 103, triple 정렬 및 추출 알고리즘 버전 고정. 누락 비율 0.1%, 1%, 5%는 제안 실험 강도이며 공개 자료의 관측된 결함률이 아니다. 각 강도에서 ceil(rate×대상 triple 수)의 삭제 수를 기록한다.

D. WikiFactDiff legacy의 subject-relation-object를 정규화하여 new는 G_new에만, static은 양쪽, obsolete은 G_old에만 존재하는 **투영된 시험 그래프**를 만든다. 실제 데이터의 객체가 literal인 경우 IRI로 만들지 않고 datatype/lexical value를 명시한다. G_new와 같아야 하는 후보를 G_old로 대체하면 stale, new 일부를 누락하면 incomplete, obsolete을 그대로 둔 경우 삭제 누락이 된다. 원문 라벨을 oracle로 사용하되 미지의 실제 세계 사실까지 완전하다고 가정하지 않는다. 서로 다른 subject가 개발/홀드아웃에 섞이지 않도록 stable hash로 subject 기반 분할을 고정한다. https://aclanthology.org/2024.lrec-main.1532/ ; https://huggingface.co/datasets/Orange/WikiFactDiff .

E. Trav-SHACL의 기존 변형 자료 및 W3C test suite로 K2의 적합성, BEAR로 K1/K3/K4의 version query, WikiFactDiff로 K4의 stale/missing, 실제 프로젝트의 독립 manifest와 인위적인 provenance layer로 K5를 따로 시험한다. 홀드아웃은 제안 방법을 설계하는 사람이 결함 라벨을 볼 수 없도록 별도 담당자가 생성해야 한다. 이번 조사에서는 실제 공개 대용량 시험을 실행하지 않았으므로 위 실험의 수치 결과는 not found. 출처: https://doi.org/10.25835/0035739 ; https://w3c.github.io/data-shapes/data-shapes-test-suite/ ; https://aic.ai.wu.ac.at/qadlod/bear.html ; https://aclanthology.org/2024.lrec-main.1532/ .

## 5. (e) 재현 비교 — 결함 검출과 검증 지연

### 5.1 실험 설계와 판정 계약

아래는 대상 프로젝트의 현재 수치가 없으므로 선택한 설계안이다. 비교군의 검사 집합은 공개 표준과 논문에서 착안했지만 군 간 순서는 D103 제안이다.

| 비교군 | 실행 검사 | 목적 |
|---|---|---|
| B0 | K1, 건수와 타입별 수 | 최소 baseline |
| B1 | K1 + K2 | 구조 검증의 증가분 |
| B2 | K1 + K2 + K3 | 업무 CQ의 증가분 |
| B3 | K1 + K2 + K3 + K4 | 최신성 검사 증가분 |
| Full | K1~K5 전체 + K0 실운영 신원 확인 | 근거 및 판정 복원의 증가분 |
| Selective | 필수 검사 + 변경 영향에 따른 일부 검사 | Full 대비 누락 없는지, 전체 시간 절감 여부 |

각 clean snapshot과 mutant를 동일 엔진·환경에서 모든 군에 입력하는 paired design. 결함 케이스별로 독립 라벨, expected check hit, defect severity, graph digest를 보존한다. 여러 결함을 주입한 경우 instance-level 정답과 case-level 실패를 구분한다. 같은 graph를 반복 실행한다고 독립 결함 표본 수가 증가하는 것은 아니다. 캐시 cold/warm 분리, 순서 randomization, query compilation/적재/manifest 읽기/원천 읽기/결과 물질화 및 감사 기록 시간을 별도 기록한다. 이 실험 설계의 참고는 Trav-SHACL의 환경 고정·반복 측정과 Rothermel & Harrold의 전체 시험 대비 선택시험 비교이다. https://arxiv.org/pdf/2101.07136 ; https://digitalcommons.unl.edu/csearticles/11/ .

### 5.2 검출 지표 및 지연 정의

케이스 수준의 참 양성 TP: 결함 있는 snapshot을 FAIL로 검출; FN: 결함 있는데 PASS; FP: clean인데 FAIL; TN: clean인데 PASS. UNKNOWN은 네 칸에 자동 합산하지 않고 U_bad, U_clean으로 별도 집계한다. 보수적인 발행 안전성 분석에서는 결함 snapshot의 UNKNOWN을 통과한 것으로 보지 않되 확인된 검출 성과에도 포함하지 않는다.

$$
Recall_{strict}=\frac{TP}{TP+FN+U_{bad}},\quad
Precision=\frac{TP}{TP+FP},\quad
FPR_{strict}=\frac{FP}{FP+TN+U_{clean}}.
$$

단위는 case 수 [건] 및 비율. 분모 0이면 NA. UNKNOWN rate=(U_bad+U_clean)/전체 case 수, 원시 counts를 함께 보고한다. 별도로 blocked rate(FAIL 또는 UNKNOWN)를 보고하면 불확실해서 막은 경우와 확인된 결함을 분리할 수 있다. 결함 종류별 recall과 severity별 recall도 동일 분모 정의를 사용한다.

독립 결함 ID의 정답 집합 D_bad와 검사 k가 실제 진단한 결함 ID 집합 D_k가 있을 때:

$$
Recall_k=\frac{|D_k\cap D_{bad}|}{|D_{bad}|},\quad
Novel_k=\frac{|(D_k\setminus\bigcup_{j<k}D_j)\cap D_{bad}|}{|D_{bad}|}.
$$

Novel_k는 고정 실행 순서에서 추가 검출 기여율. 순서 의존적이며 체크 간 중복을 단순 합산하지 않는다. 이번 미니 실험은 각 mutant당 알려진 단일 결함을 주입했으며 검사 결과는 그 케이스를 검출했는지 여부다. 상세 진단 ID 정확성은 따로 실증하지 않았다.

검사 지연:

$$
T_{k,i,r}=t^{end}_{k,i,r}-t^{start}_{k,i,r},\qquad
p95_k=T_{k,(\lceil0.95n\rceil)}.
$$

i는 케이스 ID, r은 반복 ID, n은 검사 k의 성공적으로 완료된 지연 관측치 수, 순서통계 T_(j)는 정렬한 j번째 지연. 단위 ms(또는 초). 평균, median, p95, max, timeout 수를 함께 기록한다. time-to-first-defect는 최초 확인된 FAIL까지의 경과 시간이며, 결함을 검출하지 못한 경우 right-censored/미검출로 별도 보고한다.

$$
Speedup_i=\frac{T_{full,i}}{T_{selective,i}},\quad
Saving_i=1-\frac{T_{selective,i}}{T_{full,i}},\quad
Miss_{sel}=\frac{|D_{full}\setminus D_{sel}|}{|D_{full}|}.
$$

시간은 전체 wall-clock [ms], 비율은 무차원. D_full/D_sel은 동일 후보에서 확인된 결함 집합이다. 전체 검사조차 놓친 결함은 독립 oracle의 recall로 따로 평가한다. paired 케이스 기준으로 차이 ΔT_i=T_selective,i−T_full,i를 계산하고, 표본 수가 충분하면 케이스 또는 실제 릴리스 단위 paired bootstrap으로 불확실성을 평가한다. 대안 방법의 latency가 빨라도 필수 결함 누락이 있으면 채택하지 않는다. 직접 참고: Trav-SHACL은 validation wall-clock과 최초/연속 결과에 대한 성능을 평가함, https://arxiv.org/pdf/2101.07136 .

### 5.3 이번 채팅에서 실제 실행한 소규모 합성 실험

실행 환경: Python 3.13.5, RDFLib 7.5.0, x86_64 로컬 컨테이너. RDFLib의 prepared SPARQL query 기능 사용(문서 https://rdflib.readthedocs.io/en/stable/intro_to_sparql/#prepared-queries ). 각 그래프는 2개 판정의 기본 34 triples로 구성했다. 9개 케이스(개발 clean 1+faulty 6, 홀드아웃 clean 1+faulty 1). 홀드아웃은 별도 ID를 사용한다. 단, 이번 미니 시험의 저자와 검사 설계자는 동일하므로 독립적인 blind held-out benchmark가 아니고 다른 결함 유형으로 분리한 개념 증명이다. 다음 결과는 이번 채팅에서 직접 계산·측정한 것이며 외부 논문의 결과가 아니다. 근거는 §5.5의 전체 재현 코드 및 이 문서 내 결과 표이다.

독립 manifest를 흉내 내는 고정 rows fixture를 먼저 만든 뒤 graph 복사에서 결함을 주입하고 manifest를 그대로 둔다. 별도 원천 파일 fetch나 실제 digest 계산은 하지 않았으며 단순 source/hash 문자열로 대체했다. SHACL 전용 엔진이 설치되어 있지 않아 K2는 **제한된 SHACL cardinality/class 제약에 상응하는 SPARQL 위반 질의**로 구현했다. 실제 SHACL 엔진과의 동등성 또는 W3C test suite 적합성을 실증한 것은 아니다. K0·전체 공개 자료·Selective 군의 실제 비교는 미실행이다.

| split | 케이스 | triple 수 | K1 count | K2 shape proxy | K3 CQ | K4 version | K5 source/replay |
|---|---|---:|---:|---:|---:|---:|---:|
| dev | clean | 34 | 0 | 0 | 0 | 0 | 0 |
| dev | drop-edge (필수 test 연결 삭제) | 33 | 1 | 1 | 1 | 0 | 1 |
| dev | drop-record (Decision 전체 삭제) | 25 | 1 | 0 | 1 | 0 | 1 |
| dev | wrong-link (다른 정상 Test로 연결) | 34 | 0 | 0 | 1 | 0 | 0 |
| dev | stale (version 2→1) | 34 | 0 | 0 | 0 | 1 | 0 |
| dev | wrong-result (시험 fail, 판정 accept 유지) | 34 | 0 | 0 | 0 | 0 | 1 |
| dev | bad-type (Test 대신 Requirement를 참조) | 34 | 0 | 1 | 1 | 0 | 1 |
| hold | clean | 34 | 0 | 0 | 0 | 0 | 0 |
| hold | wrong-source (다른 source anchor, 같은 건수) | 34 | 0 | 0 | 0 | 0 | 1 |

1=불일치 확인, 0=해당 검사에서 불일치 없음. K1은 건수·타입별 수 baseline이고 §2.2의 독립 ID 전체 대조까지 포함한 강화 K1은 아니다. K3는 요구→변경→시험→리뷰→artifact→결과의 제한된 CQ 한 개다. K4는 버전 값만 대조한다. K5는 원천 포인터와 저장된 rationaleHash의 기대값, 시험/리뷰 상태와 단순 판정 규칙을 비교한다. 실제 출처 원문 내용을 읽는 구현이 아니라는 점을 재강조한다.

| 검사/누적 군 | 전체 7 결함 중 TP | FN | 2 clean 중 FP | recall(케이스) | 추가 검출 |
|---|---:|---:|---:|---:|---:|
| K1 단독 / B0 | 2 | 5 | 0 | 2/7 = 28.57% | 2 |
| K2 단독 | 2 | 5 | 0 | 2/7 = 28.57% | - |
| K3 단독 | 4 | 3 | 0 | 4/7 = 57.14% | - |
| K4 단독 | 1 | 6 | 0 | 1/7 = 14.29% | - |
| K5 단독 | 5 | 2 | 0 | 5/7 = 71.43% | - |
| B1 (K1~2) | 3 | 4 | 0 | 3/7 = 42.86% | +1 |
| B2 (K1~3) | 4 | 3 | 0 | 4/7 = 57.14% | +1 |
| B3 (K1~4) | 5 | 2 | 0 | 5/7 = 71.43% | +1 |
| K1~5 결합 | 7 | 0 | 0 | 7/7 = 100% | +2 |

UNKNOWN은 발생하지 않았다. Full의 개발 분할은 6/6, hold 분할은 1/1이며 clean 각 1개에서 FP=0. 홀드아웃의 잘못된 출처는 K5만 검출했다. 표본 수가 작고 의도적으로 검사와 대응되게 설계했기 때문에 실제 프로젝트 recall=100%라는 주장은 할 수 없다.

### 5.4 직접 측정한 검사별 지연

동일한 9개 그래프에 검사 5종을 각각 20회 실행했다. 검사별 n=180회, 전체 900회. 난수 seed 103으로 실행 순서를 섞었다. graph 생성, query parsing, 다운로드 및 원천 I/O는 제외하고 prepared query evaluation + 결과 list 물질화 + Python oracle 비교까지의 wall-clock을 perf_counter_ns로 측정하였다. warm in-memory, 다른 실행의 자원 경쟁 및 CPU clock 등은 통제하지 못했다. 실제 발행 전체 시간 또는 cold latency로 해석할 수 없다.

| 검사 | 실행 횟수 | median ms | p95 ms (nearest rank) |
|---|---:|---:|---:|
| K1 (두 질의) | 180 | 0.992 | 1.608 |
| K2 (두 SPARQL 위반 질의) | 180 | 6.870 | 8.421 |
| K3 | 180 | 0.303 | 0.593 |
| K4 | 180 | 0.139 | 0.328 |
| K5 | 180 | 0.323 | 0.576 |

직접 측정 원천: §5.5 코드. 각 검사별 median의 합은 전체 wall-clock median을 의미하지 않으므로 전체 Full 지연으로 더하지 않았다. 반복 측정의 수는 latency 분모이고 독립 결함 표본의 분모는 7이다. 실제 원천 읽기, 검증 보고서 발행, graph upload, 동시성, 원격 API를 포함한 latency는 not found. 실제 운영에서는 이를 별도로 측정한다.

### 5.5 전체 미니 실험 재현 코드

재현 환경: Python 3.13.5, 설치 패키지 rdflib==7.5.0. 아래 코드를 d103_demo.py로 저장하고 python d103_demo.py 실행. pip install rdflib==7.5.0 로 필요한 패키지를 설치할 수 있다(외부 패키지 설치 가능 환경 가정). 문서: https://rdflib.readthedocs.io/en/stable/intro_to_sparql/ . 정답 flag는 같아야 하며 지연은 하드웨어와 부하에 따라 달라진다.

```python
from rdflib import Graph, Namespace, RDF, Literal, URIRef
from rdflib.plugins.sparql import prepareQuery
from time import perf_counter_ns
from statistics import median
import random, platform, rdflib

X = Namespace('urn:d103:')
P = ('PREFIX x: <urn:d103:> '
     'PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> ')

# Independent fixture manifest; one row per decision.
# d, req, change, test, review, artifact, outcome, version, source, rationaleHash
D = [('d'+str(i),'r'+str(i),'c'+str(i),'t'+str(i),
      'v'+str(i),'a'+str(i),'accept','2','src'+str(i),'h'+str(i))
     for i in range(1,4)]

def graph(rows):
    g = Graph()
    for d,r,c,t,v,a,o,z,s,h in rows:
        for n,k in [(d,'Decision'),(r,'Requirement'),(c,'Change'),
                    (t,'Test'),(v,'Review'),(a,'Artifact')]:
            g.add((X[n],RDF.type,X[k]))
        for p,n in [('req',r),('change',c),('test',t),
                    ('review',v),('artifact',a)]:
            g.add((X[d],X[p],X[n]))
        for n,p,val in [(d,'outcome',o),(d,'source',s),
                        (d,'rationaleHash',h),(t,'version',z),
                        (t,'result','pass'),(v,'verdict','approve')]:
            g.add((X[n],X[p],Literal(val)))
    return g

def replace(g,s,p,o):
    g.set((X[s],X[p],o))

def fixture(name,rows):
    g = graph(rows)
    d,r,c,t,v,a,o,z,s,h = rows[0]
    if name == 'drop-edge':
        g.remove((X[d],X.test,X[t]))
    if name == 'drop-record':
        g.remove((X[d],None,None))
    if name == 'wrong-link':
        replace(g,d,'test',X[rows[1][3]])
    if name == 'stale':
        replace(g,t,'version',Literal('1'))
    if name == 'wrong-result':
        replace(g,t,'result',Literal('fail'))
    if name == 'wrong-source':
        replace(g,d,'source',Literal(rows[1][8]))
    if name == 'bad-type':
        replace(g,d,'test',X[r])
    return g

qs = {
'K1a': 'SELECT (COUNT(*) AS ?n) WHERE {?s ?p ?o}',
'K1b': 'SELECT ?type (COUNT(DISTINCT ?s) AS ?n) WHERE {?s rdf:type ?type} GROUP BY ?type',
'K2a': '''SELECT ?s ?p WHERE {
 VALUES (?type ?p) {
 (x:Decision x:req) (x:Decision x:change)
 (x:Decision x:test) (x:Decision x:review)
 (x:Decision x:artifact) (x:Decision x:outcome)
 (x:Decision x:source) (x:Decision x:rationaleHash)
 (x:Test x:version) (x:Test x:result) (x:Review x:verdict)
 }
 ?s rdf:type ?type .
 FILTER(NOT EXISTS {?s ?p ?o} ||
 EXISTS {?s ?p ?o1, ?o2 . FILTER(!sameTerm(?o1,?o2))})
 }''',
'K2b': '''SELECT ?d ?p WHERE {
 VALUES (?p ?type) {
 (x:req x:Requirement) (x:change x:Change)
 (x:test x:Test) (x:review x:Review) (x:artifact x:Artifact)
 }
 ?d a x:Decision; ?p ?e . FILTER NOT EXISTS {?e a ?type}
 }''',
'K3': '''SELECT DISTINCT ?d ?r ?c ?t ?v ?a ?o WHERE {
 ?d a x:Decision; x:req ?r; x:change ?c;
 x:test ?t; x:review ?v; x:artifact ?a; x:outcome ?o
 }''',
'K4': '''SELECT DISTINCT ?t ?z WHERE {?t a x:Test; x:version ?z}''',
'K5': '''SELECT DISTINCT ?d ?s ?h ?o ?tr ?vr WHERE {
 ?d a x:Decision; x:source ?s; x:rationaleHash ?h;
 x:outcome ?o; x:test ?t; x:review ?v .
 ?t x:result ?tr . ?v x:verdict ?vr
 }'''
}
Q = {k:prepareQuery(P+q) for k,q in qs.items()}

def result(g,k):
    return [tuple(str(v) for v in row) for row in g.query(Q[k])]

def check(g,rows,k):
    n = len(rows)
    iri = lambda a: str(X[a])
    st = lambda a: set(a)
    if k == 'K1':
        a,b = result(g,'K1a'),st(result(g,'K1b'))
        return a != [(str(17*n),)] or b != {
            (iri(t),str(n)) for t in
            ['Decision','Requirement','Change','Test','Review','Artifact']}
    if k == 'K2':
        return bool(result(g,'K2a')+result(g,'K2b'))
    if k == 'K3':
        return st(result(g,k)) != {
            tuple(map(iri,row[:6]))+(row[6],) for row in rows}
    if k == 'K4':
        return st(result(g,k)) != {
            (iri(row[3]),row[7]) for row in rows}
    if k == 'K5':
        a = st(result(g,k))
        expected = {(iri(row[0]),row[8],row[9],row[6],
                     'pass','approve') for row in rows}
        return a != expected or any(
            o != ('accept' if tr=='pass' and vr=='approve' else 'reject')
            for d,s,h,o,tr,vr in a)

keys = ['K1','K2','K3','K4','K5']
cases = [('dev',name,D[:2]) for name in
         ['clean','drop-edge','drop-record','wrong-link',
          'stale','wrong-result','bad-type']] + [
          ('hold','clean',D[1:]),('hold','wrong-source',D[1:])]
# Make held-out resource identifiers entirely disjoint from dev.
H = [tuple(v if j in [6,7] else 'H'+v for j,v in enumerate(row))
     for row in D[1:]]
cases = [(split,name,H if split=='hold' else rows)
         for split,name,rows in cases]
fixtures = [(split,name,rows,fixture(name,rows))
            for split,name,rows in cases]
for split,name,rows,g in fixtures:
    print(split,name,len(g),*[int(check(g,rows,k)) for k in keys])

# All checks run, no early stop. Prepared queries and graphs warm.
work = [(i,k) for _ in range(20)
        for i in range(len(fixtures)) for k in keys]
random.Random(103).shuffle(work)
times = {k:[] for k in keys}
for i,k in work:
    _,_,rows,g = fixtures[i]
    start = perf_counter_ns()
    check(g,rows,k)
    times[k].append((perf_counter_ns()-start)/1e6)
print('Python',platform.python_version(),'rdflib',rdflib.__version__,
      platform.machine())
for k in keys:
    t = sorted(times[k])
    print(k,len(t),round(median(t),3),
          round(t[int(.95*len(t)+.999999)-1],3))
```

코드의 실제 실행 버전은 위와 같은 로직이며 보고서에서 줄바꿈과 공백만 가독성 있게 정리했다. 간결화를 위해 문자열 변환 결과를 비교했으므로 일반 RDF term의 datatype/language tag 및 blank node 구분을 보장하는 구현이 아니다. 실제 시스템에서는 RDF term identity 또는 정규화한 binding을 보존해야 한다. 코드의 17 triples/decision은 이 fixture에서만 성립한다. 이 수치를 운영 스키마의 요구 카디널리티로 적용하면 안 된다.

### 5.6 채택을 무효화하는 결과(사전 판정 계약 제안)

- 필수·중대한 injected defect가 clean으로 통과하거나 홀드아웃에서 K1~K5가 독립 oracle과 불일치한다면, 정의된 검사 계약에서 결함 검출 주장은 반증된다.
- Selective가 Full에서 확인된 실패를 한 건이라도 누락하면 조건부 안전성은 반증된다. 실제 데이터에서 영향 관계가 불완전해 발생한 누락도 실패로 취급한다.
- 실제 변경이 없는 기록의 안정된 재현을 방해하거나, 정상적으로 승인된 삭제·정정·새 revision까지 오류로 분류해 실사용 불가능한 false positive가 발생하면 stale/완전성 계약을 수정해야 한다.
- 같은 개수, 같은 shape를 가진 오연결, 기대값까지 함께 오염된 원천, 접근할 수 없는 원천, 시점 이후 근거를 별도로 시험한다. 해당 결함을 검출하지 못하면 전체 그래프의 참을 보증한다는 주장을 금지한다.
- Full 대비 선택적 검증 시간이 줄지 않거나, 사전에 합의한 검증 SLA에 실패하면 성능 목적의 채택 근거가 부족하다. 지연 상한·최소 절감률은 현재 사용자 지정이 없으므로 not found/미정으로 두고 실험 전에 합의한다.
- K5의 원천 재확인이 불가능하면 기록 복원 성공으로 계산하지 않는다. 결정적 재실행 대상에서 기록 결과와 불일치하면 재현 실패다. 사람이 내린 선택의 인과적 이유를 재생성된 LLM 설명만으로 입증하는 방식은 채택하지 않는다.
- 독립 holdout을 반복적으로 확인하면서 규칙을 고친 경우 그 자료는 더 이상 holdout이 아니다. 새 자료를 준비하고 재시험한다.

이들은 D103 제안 실패 조건이다. 직접 성능 근거는 §3과 §5.3~5.5로 제한한다. 전체 검사 대비 조건부 안전 선택의 참고: https://digitalcommons.unl.edu/csearticles/11/ ; 표준 제약과 출처 근거: https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/prov-constraints/ .

## 6. 실행 권고와 조사 한계

실제 시스템 적용 순서(제안): 발행 manifest와 graph version/digest 고정 → 발행 endpoint의 동일성 검사 → 건수·ID/delta → shapes → ABox CQ → version/source/replay → 결과를 별도 검증 레코드로 기록 → 필수 검사 모두 성공한 버전만 current로 승격. 먼저 전체 검사 기준판을 만든 뒤 변경 영향에 의한 선택 검증은 후보 모드로 계측하고 전체 검증과 비교한다. 기존 판정 자체는 그대로 보존하며 현재 재검증 필요 상태를 별도로 갱신한다.

검증 결과 최소 schema 제안:

```text
runID, graphVersion, graphDigest, sourceCutoff, sourceManifestDigest
checkID, checkVersion, oracleVersion, shapeVersion, queryVersion
scope, expectedCount, observedCount, missingCount, unexpectedCount
focusNode, defectID, severity, status, resultDigest
startTime, endTime, elapsedMs, timeout, environmentID
evidenceURI, evidenceRevision, expectedDigest, observedDigest
affectedProductID, revalidateReason, validatorVersion
```

완전한 실제 개발 그래프에 대한 검증 성능과 공개 통합 정답 자료, 실운영의 비용/지연, 보편적인 stale TTL은 not found. 이 조사에서 수행한 실험은 합성 미니 fixture뿐이다. 공개 자료 파일을 직접 받아 반복 실행하지 않았고, PDF screenshot은 캐시 오류였다. 실제 프로젝트의 어휘나 결정 규칙을 조사 없이 확정하지 않았다. 독립 holdout 및 선택적 검증 안전성의 실험은 다음 단계로 남는다. 표준과 공개 실증은 내용 질의의 사용을 지지하지만, 개발 원천의 실제 진실·당시 판단의 타당성·어떤 시스템에서도 동일한 탐지율을 보증하지 않는다.

## 7. 권고 ↔ 근거 URL 최종 대응표

| ID | 채택 권고 | 근거 수준 및 판단 | 지원 출처 URL |
|---|---|---|---|
| R01 | 불변 snapshot IRI, cutoff, 독립 manifest, source/version/digest를 발행마다 보존 | 표준 및 데이터 발행 권고; D103의 구체적 manifest는 제안 | https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/dwbp/ ; https://www.w3.org/TR/vocab-dcat-3/ ; https://slsa.dev/spec/v1.2/build-provenance |
| R02 | 발행 직후 실제 읽기 경로의 버전과 그래프 내용을 대조; 정규화 digest로 동일성 확인 | 표준, 발행 workflow 제안 | https://www.w3.org/TR/sparql11-protocol/ ; https://www.w3.org/TR/rdf-canon/ |
| R03 | 타입별 건수와 독립 ID 집합, 기대 추가/삭제 비교를 함께 적용 | 표준·버전 그래프 연구; count 단독 실패는 §5.3 합성 실험 | https://www.w3.org/TR/sparql11-query/ ; https://aic.ai.wu.ac.at/qadlod/bear.html ; https://doi.org/10.3233/SW-180324 |
| R04 | SHACL 필수 연결/카디널리티/자료형/타입, 독립 target 목록과 coverage | 표준·제약 검증 연구 | https://www.w3.org/TR/shacl/ ; https://w3c.github.io/data-shapes/data-shapes-test-suite/ ; https://doi.org/10.1145/3442381.3449877 |
| R05 | 업무 CQ의 기대 행 동결; 양성/음성 fixture와 정확 집합 비교 | CQ 연구·테스트 기반 데이터 품질·실무 사례 | https://doi.org/10.1016/j.websem.2019.100534 ; https://doi.org/10.1016/j.dib.2019.105098 ; https://doi.org/10.1145/2566486.2568002 ; https://robot.obolibrary.org/verify.html |
| R06 | 버전별 Mat/Diff/Ver 검사 및 정상 삭제의 명시적 처리 | 공개 버전 그래프 benchmark; 빈도 heuristic은 제한 | https://aic.ai.wu.ac.at/qadlod/bear.html ; https://doi.org/10.3233/SW-180324 |
| R07 | source revision/digest/target SHA/유효 시점 대조; stale과 UNKNOWN 구분 | PROV/DCAT/빌드 출처, 품질 조사; 자체 지표는 제안 | https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/vocab-dcat-3/ ; https://slsa.dev/spec/v1.2/build-provenance ; https://doi.org/10.3233/SW-150175 |
| R08 | 역사적 기록 복원과 현재 유효성 분리, 결정적 규칙에 한해 재실행 | PROV 표준, 구체적 복원 지표는 제안 | https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/prov-constraints/ ; https://slsa.dev/spec/v1.2/build-provenance |
| R09 | 전체 검사를 기준으로 먼저 동결, 영향 선택 누락 시 전체로 fallback | 조건부 회귀시험 안전성 및 그래프 갱신 연구 | https://digitalcommons.unl.edu/csearticles/11/ ; https://arxiv.org/abs/2508.00137 |
| R10 | BEAR-B + WikiFactDiff로 실제 시간 차이가 있는 stale/incomplete mutant 구성 | 공개 버전/사실 변화 자료, 결함 주입 protocol은 제안 | https://aic.ai.wu.ac.at/qadlod/bear.html ; https://aclanthology.org/2024.lrec-main.1532/ ; https://huggingface.co/datasets/Orange/WikiFactDiff ; https://ogb.stanford.edu/docs/lsc/wikikg90mv2/ |
| R11 | W3C test suite와 Trav-SHACL 공개 variants로 shape 검사 적합성/검출 비교 | 표준 테스트·공개 실증 | https://w3c.github.io/data-shapes/data-shapes-test-suite/ ; https://doi.org/10.25835/0035739 ; https://arxiv.org/pdf/2101.07136 |
| R12 | 검출률과 지연을 검사별·결함별·누적 군별로 기록하고 독립 holdout 사용 | 실증 설계 참고, 미니 실험은 §5.3~5.5의 자체 결과 | https://arxiv.org/pdf/2101.07136 ; https://digitalcommons.unl.edu/csearticles/11/ ; https://rdflib.readthedocs.io/en/stable/intro_to_sparql/ |
| R13 | 검사 정의·실행 결과·UNKNOWN과 재검증 사유를 별도 감사 레코드로 보존 | 품질 어휘 및 출처 표준, 레코드 형식은 제안 | https://www.w3.org/TR/vocab-dqv/ ; https://www.w3.org/TR/shacl/#validation-report ; https://www.w3.org/TR/prov-o/ |
| R14 | 실제 개발 그래프에서 정답·지연·독립 검증을 측정하기 전에는 제품 성능 주장 금지 | 직접 대응하는 공개 통합 benchmark 및 성능 근거 not found; 인접 연구의 전이 한계 | https://doi.org/10.1145/2566486.2568002 ; https://doi.org/10.1145/3442381.3449877 ; https://aclanthology.org/2024.lrec-main.1532/ ; https://aic.ai.wu.ac.at/qadlod/bear.html |
