---
id: K101-webgpt
question_id: K101
domain: knowledge-retrieval
source: webgpt
title: 규칙이 읽을 수 있는 값과 실행에서 실제 읽은 값
origin: platform_all/factory_automation_mvp_web/claude/backward-graph-ontology-mapping-20261128.md — 선언과 판에서 활성화된 조건의 불일치
---
# K101 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# K101 연구 보고서 — 조건부 의존성과 관측된 실행 사실의 표현 및 검증

- 조사일: 2026-11-28
- 조사 방법: 일반 웹 검색, 표준 본문·학술 출판 페이지·공개 테스트 목록 및 데이터 라이선스 확인, 소규모 RDFLib 재현 실험. Deep Research 미사용.
- 적용 대상: 여러 출처의 한·영 연구 보고서와 버전별 시뮬레이션 결정 그래프를 함께 관리하는 연구 라이브러리.
- 판정 용어: **확립** = 표준의 명시적 규정 또는 논문의 정리·해당 실험에서 입증된 결과; **실무 패턴** = 실제 표준 활용 사례 또는 구현 관행의 사례(보편적 채택률을 뜻하지 않음); **제안** = 본 보고서의 설계·판정 계약; **쟁점/미확립** = 대안 의미론이 존재하거나 대상 시스템으로의 효과 전이가 입증되지 않음. **not found** = 이번 조사 범위에서 요구한 직접 증거를 찾지 못했음(존재하지 않는다는 뜻이 아님).

## 0. 요약 및 판정

**권고: 버전이 명시된 잠재 의존성 그래프, 결정 당시의 조건 평가 사실, 실제 실행의 출처 추적 그래프, 연구 주장 및 근거 그래프를 구분한다. 조건이 참인 간선과 실행에서 실제로 사용된 간선은 별도의 조회 결과로 제공한다. 조건이 관측되지 않았거나 상충하면 Unknown으로 남긴다.**

근거는 세 종류로 나뉜다.

1. **확립된 표현 근거:** RDF 1.1 데이터셋은 기본 그래프와 이름 붙은 그래프(named graph)를 구분할 수 있다. 다만 그래프 이름은 그 그래프의 사실성이나 승인 여부를 자동으로 결정하지 않는다. RDF 데이터셋의 일반 의미론에는 여러 설계 선택지가 있다. W3C RDF Concepts `4 및 RDF Datasets Working Group Note: https://www.w3.org/TR/rdf-concepts/#section-dataset ; https://www.w3.org/TR/rdf11-datasets/
2. **확립된 실행 근거:** PROV-DM/PROV-O는 계획, 실행 활동, 입력·산출 엔터티와 한정된 사용 관계를 표현할 수 있다. 조건부 실행 자체는 CWL의 명시적 when/skip 규칙 같은 도메인 계약으로 정의해야 한다. https://www.w3.org/TR/prov-dm/ ; https://www.w3.org/TR/prov-o/ ; https://www.commonwl.org/v1.2/Workflow.html
3. **확립된 평가 방법과 미확립 효과:** 정밀도·재현율은 정답 집합과 예측 집합 비교에 적용 가능하다. 독립 판정된 실제 제조 시뮬레이터의 활성 의존성 검색에서 이 방법의 정밀도 향상 폭은 **not found**. 본 보고서에서는 별도로 합성 사례를 실행하여 정적 조회의 정밀도 6/9, 제안 조회의 정밀도 6/6을 확인했다. 이것은 작은 설계 적합성 검사이지 독립 외부 검증이나 생산 성능 추정치가 아니다. 평가 정의: Manning, Raghavan, Schütze (2008), Introduction to Information Retrieval, Cambridge University Press, https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html ; 실제 계산은 `7.

결정 그래프의 구조적 연결만으로 어떤 실행에서 그 관계가 활성화되거나 실제 사용되었다고 판정하지 않는다. 논문의 존재와 해당 논문이 특정 주장에 대한 증거라는 판단도 구분한다. 최종적으로 이 연구가 뒷받침하는 것은 **표현·검증의 계약**이며, 검색 정확도나 시뮬레이션의 물리 정확도에 대한 보편적 수치 보장은 아니다.

## 1. 조사 범위, 가정, 증거 수준

본 질문의 'dependency'는 기본적으로 시뮬레이션 결정의 정보·제어·데이터 의존성이다. 예컨대 특정 설정을 사용하는 것이 허용되는지, 현재 정책에서 어느 입력이 계산에 들어갔는지, 어떤 결정이 후속 결과 생성에 관여했는지를 뜻한다. 확률적 조건부 독립성, 통계적 상관, 개입에 따른 인과효과는 이와 구별한다.

**가정(설계 선택):**

- 현재 저장소의 실제 스키마, 모든 정책 코드, 실행 로그, 독립 판정 데이터가 검토 대상으로 제공된 것은 아니므로 아래는 이식 가능한 계약이다. 프로젝트 내부 수치를 외부 공개 실험 결과로 인용하지 않는다.
- 각 실행에서 한 결정 인스턴스는 식별 가능하며, 정책 버전과 입력 스냅숏이 고정되어 있다고 가정한다. 한 실행에 여러 결정이 있으므로 실제 식별자는 run_id, decision_id, 발생 순번의 조합 또는 고유 IRI를 사용한다.
- 조건 평가 기록은 해당 결정에 대한 권위 있는 평가 결과이며 단순한 임의 시점의 센서 표본이 아니다. 여러 상충 결과가 있으면 승인된 수정·대체 규칙이 없는 한 미결 상태로 둔다.
- 활성(active)은 '결정 당시의 증거를 기준으로 적용 가능한 잠재 의존성'을 뜻한다. 실제 사용(observed used)은 별도이다. 질의가 '실제로 사용된' 의존성을 물으면 활성 집합 대신 관측 실행 집합을 반환한다.
- 실시간 엔진을 RDF reasoner로 대체한다는 가정을 하지 않는다. 엔진의 기존 실행 결과를 관측 사실로 기록하고 RDF는 설명·검색·검증에 사용한다.
- 본 보고서의 합성 예시에서 시간 단위는 정수 tick이다. 물리 초로 환산하는 tick 길이는 예시에서 지정하지 않았다. 실제 판에 적용할 때 tick 길이, 단위와 시계를 명시한다. 합성 실험의 10, 9, 11 등은 문헌 수치가 아닌 예제 입력이다.
- 공개 자료 검색어는 named graphs, qualified relations, RDF/SPARQL open-world completeness, prospective/retrospective provenance, dynamic dependence graph, CWL conditional conformance, relevance judgments 및 scientific claim verification이었다. 표준 규정과 공개된 논문의 결과를 우선했다. ACM DOI의 일부 본문 열기와 CWL 원시 매니페스트 직접 열기는 접근 제한으로 실패했다. 해당 자료는 확인 가능한 출판사 초록·표준 본문·사용자 가이드 범위로만 인용했다. 전체 문헌의 체계적 검토나 모든 외부 테스트의 재실행은 하지 않았다.

## 2. (a) 조작적 정의, 관측 단위, 결정 시점 정보

### 2.1 결정과 관계의 단위

다음은 대상 라이브러리에 제안하는 스키마다. 표준의 그대로인 어휘와 자체 업무 어휘를 분리해야 한다. 결정·입력·계획을 구분하는 근거는 OMG DMN의 결정 요구사항 및 결정 논리 구조(Decision Model and Notation v1.5, OMG, https://www.omg.org/spec/DMN/1.5 ; https://www.omg.org/spec/DMN/1.5/PDF), 실행과 계획을 구분하는 근거는 W3C PROV-DM/O (2013, https://www.w3.org/TR/prov-dm/ ; https://www.w3.org/TR/prov-o/)이다.

| 대상 | 관측 단위와 키 | 시간·단위·상태 |
|---|---|---|
| 결정 정의 DecisionDefinition | 안정적 개념 ID + 정책 버전 | 입력 스키마, 후보 집합, 제약, 목적 함수 |
| 결정 발생 DecisionOccurrence | 실행 ID, 결정 ID, 발생 순번 | 시뮬레이션 tick, 동일 tick 내부 순서, 결정 당시 입력 스냅숏 |
| 잠재 의존성 DependencySpec | 정책 버전 + 간선 고유 ID | 출발점, 도착점, 관계 종류, gate 또는 명시적 Always |
| 조건 평가 GateEvaluation | 결정 발생 ID + 규칙 버전 + gate ID + 평가 기록 ID | 참/거짓/판정 불가, 평가·가용 시각, 근거, 평가기 버전 |
| 관측 실행 ObservedUse / Execution | 실행 ID + 결정 발생 ID + 간선 또는 조치 ID + 사건 ID | 실제 읽기·호출·선택·시작·종료·건너뜀을 구분 |
| 측정 Measurement | 대상, 관측 속성, 관측 ID | 수치, 단위, 측정 시점, 가용 시점, 방법, 불확실성 |
| 주장 Claim | 주장 ID + 내용 버전 | 주장 범위, 조건, 수량·단위·분모, 근거, 채택/기각/미결 판정 |
| 문헌 ReportVersion / EvidenceSpan | 보고서 ID + 버전/해시, 해당 문단·표·행·페이지 | 출처 URL, 판본, 접근일, 연구·표준·측정 종류 |
| 평가 Judgment | 평가 단위 ID + 심사자 ID + 평가 지침 버전 | 관련성 또는 근거 지지/반박/부족, 독립 판정 시점 |

관측을 물리 현상의 시점과 기록 결과가 준비된 시점으로 구분하는 데에는 W3C/OGC Semantic Sensor Network Ontology(SOSA/SSN, 2017)의 Observation, phenomenonTime, resultTime이 좋은 표준 출발점이다(https://www.w3.org/TR/vocab-ssn/). 단, 결정 모듈이 해당 결과를 실제로 읽을 수 있게 된 시점 availableAt은 본 보고서가 추가하는 계약이며 resultTime과 동일하다고 가정하지 않는다.

### 2.2 결정 당시의 정보집합

결정 발생을 d, 그 실행을 r, 정책 버전을 v, 결정 직전 컷오프를 t_d, 관측 기록을 o라 한다. t는 하나의 시뮬레이션 시간축에서 비교 가능한 tick 또는 초이고, 동일 tick 내 동시 사건에는 순번을 추가한다. t_event(o)는 현상 발생 시각, t_available(o)는 결정에 사용 가능한 시각이다. s_d는 당시 상태의 불변 스냅숏, R_v는 고정 정책이다.

본 보고서의 제안 정의:

$$
I_d=\{o:\operatorname{scope}(o)=(r,d,v),\ t_{event}(o)\le t_{available}(o)\le t_d,\ \operatorname{valid}(o)=1\}\cup\{s_d,R_v\}.
$$

$$
A_d=\{a\in C_v(s_d):h_j(a,I_d)=1\ \forall j\},\qquad
a_d=\pi_v(I_d,A_d).
$$

- I_d: 결정 때 이용할 수 있었던 정보집합. 미래 실행 결과나 뒤늦은 연구 판정은 포함하지 않는다.
- C_v: 버전 v의 후보 생성 함수, A_d: 해당 결정에서 제약을 만족하는 후보 집합.
- h_j: j번째 허용 제약에 대한 무차원 논리 판정. 미확정 제약을 허용할지 보류할지는 명시된 정책에 따른다.
- π_v: 실제 정책. 최적화 정책이면 명시한 목적 함수, 동점 규칙 및 난수 상태까지 저장하되, 모든 정책이 최적화 문제라고 가정하지 않는다.
- a_d: 선택된 조치 또는 보류 결과. 나중에 실행된 조치 a_exec와 동일하다고 미리 가정하지 않는다.

위 식은 본 보고서가 제안하는 시간적 데이터 누출 방지 계약이다. 표준 자체가 위 식이나 특정 최적화 정책을 강제하지 않는다. 근거가 되는 구분: SOSA/SSN의 관측 시간, PROV의 usage/generation 및 ordering constraints. https://www.w3.org/TR/vocab-ssn/ ; https://www.w3.org/TR/prov-constraints/

예를 들어 '정비 승인 플래그가 참일 때만 직접 정비 후보를 사용한다'는 규칙과 '실제로 정비 명령이 발행됐다'는 사실은 두 기록이다. 승인 이후 변경된 상태를 이전 결정의 근거로 보강해서는 안 된다. 로그 누락이 발견되면 사후 감사에 별도로 보관하되 당시 I_d에는 편입하지 않는 것을 제안한다.

### 2.3 잠재·활성·실행의 분리

E_v를 v에서 선언한 잠재 간선 집합, e=(u,w,k,g)∈E_v를 출발 u, 도착 w, 종류 k, 조건 g인 관계로 두자(방향은 'w가 u에 의존한다'의 입력 u→소비자 w로 고정). A(d)는 활성으로 확인된 간선, D(d)는 비활성으로 확인된 간선, U(d)는 미확정 간선, X(d)는 실제 사용이 기록된 간선이다.

$$
E_v=A(d)\ \dot\cup\ D(d)\ \dot\cup\ U(d).
$$

$$
X(d)=\{e\in E_v:\exists o,\ o\text{ records an actual use of }e\text{ in }d\}.
$$

여기서 dot-union은 서로소 합집합이며, 관측되지 않은 실제 사용은 자동으로 X에 포함되지 않는다. X는 선언 밖 실제 사용까지 감사하기 위해 원시 로그에서 따로 수집할 수 있고, 위 식은 선언과 매핑된 부분만 뜻한다. 정상적인 허용 규칙에서는 X가 A의 부분집합일 것으로 기대하지만, X∩D, X∩U, E_v 밖의 실행은 숨기지 말고 정책 위반·누락·계측 불일치 후보로 표시한다. 활성이나 사용은 원인 효과의 크기를 의미하지 않는다.

**확립된 유사 연구:** Hiralal Agrawal, Joseph R. Horgan (1990), Dynamic Program Slicing, ACM SIGPLAN PLDI, pp. 246–256, 정적 슬라이스의 잠재 영향과 특정 입력에서 실제 영향을 준 동적 슬라이스를 구분하고 Dynamic Dependence Graph를 논의했다. 출판 초록: https://doi.org/10.1145/93542.93576 . 이 논문의 개념은 정적/동적 그래프 분리의 근거이지, 본 연구 라이브러리의 모든 실행 관측이 완전하다거나 활성 의존성이 곧 동적 슬라이스와 일치한다는 증거는 아니다.

## 3. (b) 표현 방법과 표준

### 3.1 이름 붙은 그래프: 범위는 명시하되 진리는 따로 판정

**확립:** RDF 데이터셋의 구조는 다음과 같이 요약할 수 있다.

$$
\mathcal D=(G_0,\{(n_i,G_i)\}_{i=1}^{m}).
$$

G_0는 기본 그래프, G_i는 RDF triple의 집합, n_i는 데이터셋 내 고유 그래프 이름(IRI 또는 RDF 1.1이 허용하는 blank node), m은 이름 붙은 그래프 수(개)이다. SPARQL 조회와 운영상 식별을 위해 여기서는 IRI만 사용한다. W3C RDF 1.1 Concepts and Abstract Syntax (2014), `4: https://www.w3.org/TR/rdf-concepts/#section-dataset .

Jeremy J. Carroll, Christian Bizer, Pat Hayes, Patrick Stickler (2005), Named Graphs, Provenance and Trust, WWW '05, pp. 613–622는 그래프에 대한 설명 및 출처별 신뢰 정책 활용을 제시했다. https://doi.org/10.1145/1060745.1060835 . 같은 저자의 확장 연구 Named Graphs, Journal of Web Semantics 3(4), 247–267, 2005: https://doi.org/10.1016/j.websem.2005.09.001 . 다만 그 논문의 선택한 의미론과 후속 RDF 데이터셋 표준을 동일시하면 안 된다.

**쟁점/미확립:** W3C의 2014년 RDF 1.1: On Semantics of RDF Datasets는 가능한 데이터셋 의미론들을 설명하는 Note이며, 그래프 이름의 지시 대상이나 모든 그래프의 진리 조건을 단일 의미로 확정하지 않는다. https://www.w3.org/TR/rdf11-datasets/ . 예를 들어 이름이 source:A라는 사실만으로 A가 내용을 보증하거나 모든 triple이 참인 것은 아니다. 프로젝트에서 기본 그래프를 전체 union으로 사용할지, 승인 그래프만 조회할지는 별도로 고정한다.

**제안하는 레이어:**

| 레이어 | 예시 그래프 식별자 | 내용 | 쓰기 규칙 |
|---|---|---|---|
| 스키마·용어(TBox/RBox) | urn:k101:schema:v1 | 타입, 관계 어휘, 형태 제약, 용어집 | 개정 시 새 버전 |
| 잠재 규칙 | urn:k101:rule:v1 | DecisionDefinition, DependencySpec, gate 표현 | 정책 릴리스마다 고정 |
| 관측 실행 | urn:k101:run:R42:events | 평가 사실, 사용/선택/실행 사건, 입력·출력 | 추가 기록, 수정은 명시적으로 추적 |
| 문헌별 주장 | urn:k101:report:S7:v3 | 원문 주장, 근거 위치, 원 출처, 연구 방법 | 출처·버전 보존 |
| 판정/파생 결과 | urn:k101:judgment:J4:v1 | 독립 판정, 주장 상태, 활성 간선 캐시 | 원본과 분리, 재생성 가능 |
| 레지스트리 | 기본 그래프 또는 명시적 catalog graph | 그래프 이름-역할-버전-출처-해시-실행 연결 | 질의 시 고정할 스냅숏 지정 |

규칙 그래프와 관측 그래프가 서로 같은 gate URI를 사용해도 반드시 결정 ID·정책 버전·가용 시점이 모두 일치해야 한다. 규칙 개정은 과거 사실을 덮어쓰지 않는다. 그래프 단위의 메타데이터와 개별 주장 단위의 메타데이터를 모두 관리한다. RDF/PROV는 구조를 제공하되 위 레이어 명칭과 불변 정책은 본 보고서의 설계안이다. 출처: https://www.w3.org/TR/rdf-concepts/ ; https://www.w3.org/TR/prov-o/

### 3.2 한정 관계(qualified relation)와 n-ary relation

**확립된 모델링 패턴:** Natasha Noy, Alan Rector (eds., 2006), Defining N-ary Relations on the Semantic Web, W3C Working Group Note, https://www.w3.org/TR/swbp-n-aryRelations/ . 이 문서는 RDF/OWL의 이항 속성만으로 여러 참여자 또는 관계의 속성을 표현할 때 중간 관계 자원을 두는 패턴을 설명한다. 관계 ID가 있으면 조건, 버전, 단위, 유효기간, 출처를 그 관계 자체에 붙이는 모델을 구현할 수 있다.

Timothy Lebo, Satya Sahoo, Deborah McGuinness (eds., 2013), PROV-O, W3C Recommendation, `3.3, https://www.w3.org/TR/prov-o/#qualified-terms ; Luc Moreau, Paolo Missier (eds., 2013), PROV-DM, https://www.w3.org/TR/prov-dm/ . PROV의 qualifiedUsage/Usage/entity, qualifiedGeneration/Generation/activity 및 Association/hadPlan은 단순 관계에 시각·역할·계획 등의 상세 정보를 연결할 수 있는 표준 패턴이다.

다음 예는 원문을 복제한 것이 아니라 본 보고서에서 만든 TriG 표현이다. urn:k101: 접두어의 자체 어휘는 표준 어휘가 아니다.

```trig
@prefix : <urn:k101:> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:rulesV7 {
  :edge7 a :DependencySpec ;
    :from :approvalFlag ; :to :maintenanceDecision ;
    :kind :InformationDependency ; :gate :approved ;
    :ruleVersion :rulesV7 .
  :approved :expression "approvalFlag == true" .
}
:run42 {
  :decision42 a prov:Activity ;
    :ruleVersion :rulesV7 ;
    :cutoffTick 120 ;
    prov:qualifiedAssociation [
      a prov:Association ;
      prov:agent :policyEngine ;
      prov:hadPlan :planV7
    ] ;
    prov:qualifiedUsage :actualUse42 .
  :planV7 a prov:Plan .
  :evaluation42 a :GateEvaluation ;
    :decision :decision42 ; :ruleVersion :rulesV7 ;
    :gate :approved ; :value :True ;
    :eventTick 119 ; :availableTick 119 ;
    :evidence :snapshot42 .
  :snapshot42 a prov:Entity .
  :actualUse42 a prov:Usage ;
    prov:entity :snapshot42 ;
    :observedEdge :edge7 ;
    :observedTick 120 ;
    :evidence :trace42 .
  :trace42 a prov:Entity .
  :result42 a prov:Entity ;
    prov:wasGeneratedBy :decision42 .
}
```

관계 :edge7은 잠재 규칙이고 :evaluation42는 조건 평가, :actualUse42는 실제 사용의 주장이다. 관측에서 확인되지 않은 :actualUse42를 만들어 넣으면 안 된다. 특히 :edge7이 있다는 이유로 prov:used나 prov:wasInformedBy를 바로 생성하지 않는다. 필요하면 실제 사용에 대한 한정 관계와 단순 관계를 함께 저장할 수 있으나, 조회의 entailment regime 및 매핑 규칙을 선언한다. PROV-O 관계 의미: https://www.w3.org/TR/prov-o/

**실무 패턴의 공개 사례:** Wikibase의 statement node는 main value, qualifier, reference와 rank를 구분하며 no value와 unknown value를 별도 모델링한다. RDF dump에서 단순 truthy 경로와 상세 statement 경로가 다르다. https://www.mediawiki.org/wiki/Wikibase/Indexing/RDF_Dump_Format ; https://www.wikidata.org/wiki/Wikidata:Data_model . 여기서 rank는 본 시스템의 '조건 활성' 또는 통계적 신뢰도와 동일한 의미가 아니다.

**대안:** RDF reification, 자체 관계 자원, RDF-star 계열 등으로 표현할 수 있으나 K101의 요구사항에는 RDF 1.1 n-ary + PROV-O의 명시적 IRI 관계 자원을 기준으로 선택한다. 특정 최신 엔진의 RDF-star 지원 상태 또는 성능 우위에 대한 실측 비교는 not found. 선택 이유는 본 예제의 이식 가능한 SPARQL 1.1 조회 계약에 맞추기 위해서다. RDF 1.1 표준의 reification 용어와 의미: https://www.w3.org/TR/rdf11-mt/ .

### 3.3 조건 평가: 활성, 비활성, 미확정의 3상태

**확립:** OWL 2 Primer, Hitzler, Krötzsch, Parsia, Patel-Schneider, Rudolph (eds.), W3C Recommendation 2012는 데이터 부재를 거짓으로 보는 닫힌 세계와 달리 OWL의 열린 세계에서는 빠진 사실이 참일 가능성을 열어 둔다. https://www.w3.org/TR/owl2-primer/ . OWL 2 NegativeObjectPropertyAssertion, NegativeDataPropertyAssertion은 명시적 부정의 표현이며 단순 결측과 다르다. https://www.w3.org/TR/owl2-syntax/

SPARQL 1.1 Query Language, Harris, Seaborne (eds., 2013), `6 Optional, `8 Negation, `13 RDF Dataset, `18 Algebra: https://www.w3.org/TR/sparql11-query/ . OPTIONAL의 미바인딩이나 NOT EXISTS의 데이터셋 내 부재는 현실의 부정 사실을 증명하지 않는다. 조회 대상 그래프를 고정하더라도 데이터 자체의 완전성은 별도 조건이다.

**제안하는 조건 평가식:** V(d,g) = 결정 d의 정보집합에 포함되고 규칙 버전이 맞는 권위 있는 gate g의 평가값들의 집합. T/F/?는 무차원 범주로 숫자 확률이 아니다. 명시적 Always는 별도로 처리한다.

$$
z(d,e)=
\begin{cases}
T & g_e=\mathrm{Always},\\
T & V(d,g_e)=\{T\},\\
F & V(d,g_e)=\{F\},\\
? & \text{otherwise}.
\end{cases}
$$

$$
A(d)=\{e:z(d,e)=T\},\quad D(d)=\{e:z(d,e)=F\},\quad U(d)=\{e:z(d,e)=?\}.
$$

| 입력 상태 | 활성 판정 | 설명 |
|---|---|---|
| Always | T | 조건 없음이 명시된 규칙. gate 누락과 다름 |
| 동일 버전의 유효한 평가가 True만 존재 | T | 활성 확인 |
| 유효한 평가가 False만 존재 | F | 비활성 확인 |
| 평가 기록 없음 | ? | 미관측 |
| 명시적인 Unknown 또는 평가 실패 | ? | 미확정; 실패 사유 유지 |
| True와 False 상충 | ? | 충돌; 임의 다수결 금지 |
| 다른 버전의 True 또는 결정 이후 True만 존재 | ? | 현재 결정의 증거가 아님 |

이 계약은 평가 기록이 정당하게 인증되고, 완전한 권위 기록이라는 가정 아래에서 작동한다. 로그에서 일부 충돌 기록이 누락되면 T가 잘못 확정될 수 있으므로 완전성 표지와 원천 계측 점검이 필요하다. 관측 데이터가 유효한지 판단하는 SHACL 형태 검사를 병행한다.

복합 조건의 제안: AND는 하나라도 F이면 F, 전부 T일 때 T, 나머지는 ?; OR는 하나라도 T이면 T, 전부 F이면 F, 나머지는 ?; NOT은 T/F를 교환하고 ?는 보존한다. 빈 조건은 구문상 금지하고 Always만 허용한다. 이는 보수적인 부분 평가 계약이지 OWL이 이러한 gate 연산자를 제공한다는 주장이 아니다. 여러 조건에서 상호 의존·단락 평가·예외가 있는 프로그램은 실제 평가기의 결과와 입력 기록을 보존해야 한다.

### 3.4 부분 완전성과 닫힌 범위의 부정

**확립된 이론:** Fariz Darari, Werner Nutt, Giuseppe Pirrò, Simon Razniewski (2013), Completeness Statements about RDF Data Sources and Their Use for Query Answering, ISWC, LNCS 8218, pp. 66–83, https://doi.org/10.1007/978-3-642-41335-3_5 . 후속 Darari, Nutt, Razniewski, Sebastian Rudolph (2020; online 2019), Completeness and Soundness Guarantees for Conjunctive SPARQL Queries over RDF Data Sources with Completeness Statements, Semantic Web 11(3), 441–482, https://doi.org/10.3233/SW-190344 ; 공개 출판 본문 https://journals.sagepub.com/doi/10.3233/SW-190344 .

논문의 요지는 특정 패턴의 완전성 정보를 추가하면 그 범위에서 질의의 완전성 및 부정 포함 질의의 건전성 보장이 가능한 경우가 있다는 것이다. 본 연구에서는 다음과 같은 단순화된 형태를 사용한다.

$$
\operatorname{Complete}(P,S)\implies
\operatorname{Match}(P,G_{obs}|_S)
=\operatorname{Match}(P,G_{ref}|_S).
$$

P는 관측 패턴, S는 명시된 실행·결정·규칙 버전·기간·사건 종류의 범위, G_obs는 관측 그래프, G_ref는 검증 대상의 완전한 기준 그래프이다. Match는 바인딩의 집합을 반환한다. 위 등식은 본 보고서의 간략한 범위 계약이며 논문의 전체 정리나 복잡도 결과를 대체하지 않는다. 실제로 G_ref를 확보하지 못한 경우 Complete 표지의 근거 자체를 검사해야 한다.

예: '정비 실행 모듈의 모든 명령 발행 이벤트가 run R, ticks 0…100, logger 버전 L에 대해 손실 없이 기록됨'을 별도 감사로 확인할 수 있다면, 그 범위의 명령 발행 부재를 명시적 NotExecuted로 파생할 수 있는 계약을 둔다. 그러나 조건 자체를 평가하지 않은 것은 False가 아니다. 적재 건수, 시퀀스 결손, 중복, 잘못된 clock, 재시도·종료 상태를 확인한다. 완전성 표시가 없으면 부정 질의는 데이터셋 안의 부재만 반환한다.

**실무 검증:** W3C SHACL, Holger Knublauch, Dimitris Kontokostas (eds., 2017), https://www.w3.org/TR/shacl/ . sh:minCount, sh:maxCount, sh:datatype, sh:in, 필요시 SHACL-SPARQL으로 입력 자료의 형태와 교차 필드 조건을 확인할 수 있다. SHACL 비준수는 검증 지침에 맞지 않는 데이터라는 뜻이지 열린 세계의 모든 사실에 대한 부정이 아니다. 운영안: gate 누락, 정책 버전 불일치, 잘못된 자료형, 중복 키, 승인 불가 시간 역전은 격리한다. 명시적 Unknown 기록 자체는 유효할 수 있다.

### 3.5 실행 출처와 인과효과, 확률적 조건의 경계

**확립된 출처 추적 근거:** Farah Zaib Khan, Stian Soiland-Reyes, Richard O. Sinnott, Andrew Lonie, Carole Goble, Michael R. Crusoe (2019), Sharing Interoperable Workflow Provenance: A Review of Best Practices and Their Practical Application in CWLProv, GigaScience 8(11), giz095. https://doi.org/10.1093/gigascience/giz095 ; https://academic.oup.com/gigascience/article/8/11/giz095/5611001 . 이 연구는 워크플로 실행의 재현과 교환을 위한 provenance 프레임워크를 제안·구현했다. CWLProv PROV profile도 실행 trace와 계획 파일의 식별 및 직렬화를 설명한다. https://github.com/common-workflow-language/cwlprov/blob/main/prov.md . 해당 사례는 워크플로 계보의 구현 근거이나 본 프로젝트의 임의 조건 판정을 독립 검증하지 않는다.

OpenLineage의 공개 사양은 job 정의와 run 인스턴스, START/완료/실패/중단 등의 이벤트를 구분하는 또 다른 구현 사례다. https://github.com/OpenLineage/OpenLineage/blob/main/spec/OpenLineage.md ; https://openlineage.github.io/apidocs/openapi/ . 본 연구에서는 시작/완료/실패/취소/스킵/미관측을 명시적으로 기록한다. SKIPPED는 본 업무 어휘이며 해당 표준의 모든 상태가 그것을 포함한다고 주장하지 않는다.

관측된 데이터 흐름이 있다고 해서 물리적 인과효과가 정량적으로 확인된 것은 아니다. 예를 들어 입력 변수의 읽기 여부와 그 변수를 변화시켰을 때 목적 함수가 달라지는지는 서로 다른 테스트로 정의한다. 본 프로젝트의 개입 시험을 다음과 같이 정의할 수 있다.

$$
\Delta Y_{d,s}=Y(d,s,\operatorname{do}(a))-Y(d,s,\operatorname{do}(a_0)).
$$

여기서 Y는 같은 정의·단위를 가진 결과량(예: 비용 단위 또는 생산 수량), s는 동일 초기 상태 및 난수 시드, a와 a_0는 비교할 조치·대조 조치이다. 이 식은 프로젝트에 제안하는 paired what-if의 정의이다. 여러 조치가 함께 바뀌거나 시드 제어가 불가능하면 단일 간선의 인과효과라고 해석하지 않는다. 실행에서 데이터가 사용됐다는 PROV 기록과 인과효과의 실험 기록을 별개로 보관한다.

**관련되지만 다른 연구:** Craig Boutilier, Nir Friedman, Moisés Goldszmidt, Daphne Koller (1996), Context-Specific Independence in Bayesian Networks, UAI, pp. 115–123, https://research.google/pubs/context-specific-independence-in-bayesian-networks/ ; 저자 공개본 https://ai.stanford.edu/~nir/Papers/BFGK1.pdf . 특정 변수 할당의 맥락에서 성립하는 독립성을 정적 네트워크만으로 표현하기 어려운 문제를 다룬다. 확률 모형의 조건부 독립은 다음과 같이 표현할 수 있다.

$$
P(X=x\mid Y=y,C=c)=P(X=x\mid C=c)
$$

이는 이산형 변수 X,Y,C에서 조건 사건의 확률이 양수인 모든 관련 x,y에 대한 정의이다. P는 무차원 확률, c는 주어진 맥락이다. 이 통계적 관계는 gate가 실행되었다는 사건이 아니며, 관계 삭제의 근거로 쓰려면 해당 모형과 독립성 가정의 검증이 추가로 필요하다. 시뮬레이터 gate에 적용할 일반적인 효과 크기 또는 조건부 확률 범위: **not found**.

## 4. 이중 언어·버전별 문헌과 주장-근거 관계

이 절의 데이터 구조는 제안이다. 근거가 되는 표준은 Alistair Miles, Sean Bechhofer (eds., 2009), SKOS Simple Knowledge Organization System Reference, https://www.w3.org/TR/skos-reference/ ; PROV-O의 revision·derivation 관계, https://www.w3.org/TR/prov-o/ ; 관계 자체의 자원화, https://www.w3.org/TR/swbp-n-aryRelations/ .

- 안정적인 Concept ID에 한국어·영어 우선 표제어를 각각 붙이고, 과거 명칭은 의미가 실제로 동일한 경우 altLabel로 연결한다. SKOS의 언어별 prefLabel 제한을 따른다. 뜻이 바뀐 과거 용어는 단순 동의어 처리하지 않고 별도 Concept와 유효 버전, 변경 이유, mapping을 보관한다. skos:exactMatch와 owl:sameAs를 무분별하게 대체 사용하지 않는다.
- 보고서는 논문·표준·내부 실험의 원본과 보고서 자체의 버전을 분리한다. report@version에는 작성일, 원 출처 URL, 내용 해시, 원문 페이지 또는 표 위치, 소스 판본을 보관한다. 원문 저작권과 접근 조건을 준수하며 전문이 허용되지 않으면 위치와 요약·해시만 보존한다.
- Claim은 문헌의 존재와 별개로 식별한다. ClaimEvidenceLink라는 관계 자원에 방향(지원/반박/불충분/관련 없음), 원문 구절 ID, 문헌 버전, 조건, 측정량 단위, 심사자, 판정일을 붙인다. 서로 다른 조건에서 나온 상반된 수치를 평균하거나 단일 결론으로 덮어쓰지 않는다.
- 사용자 질문의 타입을 명확히 한다. '구 용어가 현재 어떤 용어인가', '활성 가능한 간선은 무엇인가', '실제로 실행된 간선은 무엇인가', '어떤 측정이 주장을 지지하는가', '아직 해결되지 않은 주장은 무엇인가'에 각각 별도의 조회 계약을 둔다.
- Claim.status=unresolved는 미해결 상태라는 감사 판정이다. 근거가 부족함, 조사 미실시, 서로 상충, 재현 실패, 판정 대기를 각각 구분한다. 조건이 비활성이라는 결정과 연구 주장이 반박되었다는 판정을 같은 코드로 사용하지 않는다.

문헌 검색의 q–document relevance와 주장-근거 판정은 독립이다. 관련 있는 보고서가 그 주장을 직접 뒷받침하지 않을 수 있으므로 연결 관계를 두 개의 판정으로 저장한다.

| 평가 종류 | 한 행의 단위 | 정답 라벨·범위 |
|---|---|---|
| 질의–문헌 qrels | query ID, query version, document ID@version | 관련/비관련/미심사; 언어·시간 범위 지정 |
| 주장–근거 | claim ID@version, evidence span 또는 evidence set ID@version | supports/refutes/insufficient/not relevant, 미심사 별도 |
| 활성 의존성 | query ID, run/decision ID, rule version, edge ID | active/inactive/unknown; 관측 기준 |
| 실제 사용 | run/decision ID, edge ID, event ID | observed-use/observed-not-use/unknown, 관측 완전성 범위 |

**공개 연구 근거:** James Thorne, Andreas Vlachos, Christos Christodoulopoulos, Arpit Mittal (2018), FEVER: a Large-scale Dataset for Fact Extraction and VERification, NAACL-HLT, https://aclanthology.org/N18-1074/ ; David Wadden, Shanchuan Lin, Kyle Lo, Lucy Lu Wang, Madeleine van Zuylen, Arman Cohan, Hannaneh Hajishirzi (2020), Fact or Fiction: Verifying Scientific Claims, EMNLP, https://aclanthology.org/2020.emnlp-main.609/ . 두 데이터의 주석 방식은 근거와 주장 라벨을 분리하는 평가의 구체적 선례다. 실제 제조 주장에 동일한 판정 일치도나 자동 검증 정확도가 나온다는 증거는 not found.

## 5. (c) 보고된 정량 결과·단위·분모와 이식 조건

이 분야에서 중요한 양은 물리 상수보다는 조회 건수, 판정 단위, 검색 정확도, 검증 시간, 기록 완전성이다. 표의 문헌 수치는 해당 원 연구에 한정되며 합성 사례 결과나 제조 시스템의 예측값이 아니다.

| 연구·조건 | 보고 수치(단위·분모) | 전이 조건 및 한계 | 출처 URL |
|---|---|---|---|
| Darari et al. (2020, online 2019), Semantic Web, `6. Wikidata 기반 설정에서 단순 완전성 검사와 조회 | 완전성 확인 평균 약 15 s/검사, 조회 약 1 ms/질의 | 단순 구현의 사례. 데이터 크기, completeness 문장과 쿼리 구조, 구현이 다르면 전이 불가 | https://journals.sagepub.com/doi/10.3233/SW-190344 |
| 같은 논문 `7.2, 5가지 soundness 시험, 결과 0개인 질의 제외, 각 측정 15회 반복의 중앙값 후 사례 중앙값 | 질의 평가 20–89 ms/질의, 패턴 건전성 검사 <0.3 ms/검사, 답변 건전성 검사 2–592 ms/질의, 답변당 <0.4 ms/답변 | Intel Core i7 3.6 GHz, 16 GB RAM, 1 TB HDD 설정. 답변이 많을 때 비용 증가. 제안한 단순 gate SPARQL이나 대상 엔진 성능과 동일시 금지 | https://journals.sagepub.com/doi/10.3233/SW-190344 |
| FEVER (Thorne et al., 2018, NAACL-HLT) | 185,445개 주장; 주석자 Fleiss κ=0.6841(무차원); 논문 초록의 해당 모델은 올바른 근거를 동반한 라벨 정확도 31.87%, 근거를 무시하면 50.91% | 위키피디아에서 생성한 주장 및 당시 평가 설정. 논문의 숫자는 동일 기준의 단순 전후 정확도 향상이 아니라 근거 요구 여부가 다른 평가임. 제조 사례의 기대 정확도로 사용 금지 | https://aclanthology.org/N18-1074/ ; https://fever.ai/dataset/fever.html |
| SciFact (Wadden et al., 2020, EMNLP) | 약 1.4K개 전문가 작성 과학 주장(주장 수); 근거 초록·판정·rationale | 과학 문헌 검증 방식의 선례. 언어·분야·증거 범위가 다르며 제조 실행 로그의 활성 간선 정답이 아님 | https://aclanthology.org/2020.emnlp-main.609/ |
| RDF/OWL/PROV 표준 | 활성 간선 정확도, 지연 시간의 규범적 수치 범위: not found | 표준은 구조·의미·제약을 규정하나 프로젝트별 정확도와 성능을 보장하지 않음 | https://www.w3.org/TR/rdf-concepts/ ; https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/owl2-primer/ |
| 제조 시뮬레이션에서 버전·gate·미관측을 모두 포함한 독립 active-dependency 벤치마크 | 정밀도, 재현율, 미관측 비율, 실측 범위: not found | 생산 로그를 별도 독립 판정해야 함 | 직접 근거 not found; 관련 원 연구 https://doi.org/10.1145/93542.93576 ; https://doi.org/10.3233/SW-190344 |
| 한·영 구 용어/조건/실측/미결 질의와 독립 claim–evidence를 함께 제공하는 해당 도메인 벤치마크 | 표본 수, 일치도, 검색 효과 범위: not found | 번역 등가성 및 버전 변화 포함한 자체 독립 주석 필요 | 직접 근거 not found; 관련 데이터 https://aclanthology.org/2020.emnlp-main.609/ ; https://trec.nist.gov/data/reljudge_eng.html |

### 5.1 평가 지표와 분모

Manning, Raghavan, Schütze (2008), Introduction to Information Retrieval, Cambridge University Press, https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html 의 집합 검색 정의를 본 작업에 적용한다. 질의 q의 판정 대상 버전·실행을 고정한다. G_q는 독립 판정자가 활성이라고 확인한 간선 쌍의 집합, P_q는 시스템이 활성이라고 반환한 집합이다. ID가 같아도 실행/결정/버전이 다르면 다른 쌍이다.

$$
TP_q=|P_q\cap G_q|,\quad FP_q=|P_q\setminus G_q|,\quad FN_q=|G_q\setminus P_q|.
$$

$$
Precision_q=\frac{TP_q}{TP_q+FP_q},\qquad
Recall_q=\frac{TP_q}{TP_q+FN_q},\qquad
F1_q=\frac{2TP_q}{2TP_q+FP_q+FN_q}.
$$

각 항은 개수이며, 지표는 무차원 0–1(백분율은 ×100)이다. 분모가 0인 경우 NA로 기록하고 '반환 없음/정답 없음'을 별도 집계한다. 정밀도는 반환 간선 쌍이 분모이고 재현율은 정답 활성 간선 쌍이 분모이다. 집계 단위가 실행인지 간선인지 명시한다.

$$
P_{micro}=\frac{\sum_q TP_q}{\sum_q(TP_q+FP_q)},\quad
R_{micro}=\frac{\sum_q TP_q}{\sum_q(TP_q+FN_q)}.
$$

macro는 지표가 정의된 질의별 값의 산술 평균이며 정의되지 않은 질의 수를 함께 보고한다. 문헌 검색은 q–document@version, claim–evidence retrieval은 claim@version–evidence set@version 쌍을 동일 형태로 계산한다. 여러 문장이 함께 필요한 근거는 근거 집합 전체가 확인되어야 하는 엄격 평가와 개별 문장 적중을 별도로 표시한다. 관련성 라벨 없이 문헌을 전부 오답 취급하지 않는다. 근거: NIST TREC 관련성 풀링 및 문헌 컬렉션과 qrels 일치 요구 https://trec.nist.gov/data/reljudge_eng.html ; FEVER 근거 주석 https://aclanthology.org/N18-1074/ .

활성의 정답 집합은 '확인된 활성'을 뜻한다. 미확정 간선을 활성이라고 확정해서 반환하면 이 **확인된 활성 조회 계약**에서는 FP가 되지만, 실제 세계에서 그 간선이 반드시 False였다는 뜻은 아니다. 독립 심사가 아예 이루어지지 않은 후보는 unjudged로 분리하고 FP에 넣을지 여부를 미리 정한다. 본 합성 시험에는 의도된 unknown을 포함하여 모든 후보를 설계자가 판정했다.

추가로 제안하는 운영 지표:

$$
u=\frac{|U(d)|}{|E_v|},\qquad
c=\frac{N_{observed}}{N_{expected}},\qquad
r_U=\frac{N_{predicted\ active\ among\ gold\ unknown}}{N_{gold\ unknown}}.
$$

u는 미확정 후보 비율, c는 계측 범위가 확정된 경우에만 계산할 기록 커버리지(예상 고유 사건 수가 분모), r_U는 미확정 과잉 활성화 비율이다. 모두 무차원이다. N_expected를 독립적으로 확정하지 못하면 c는 not found/NA이며 100%라고 가정하지 않는다. 검색 지표만 높이기 위해 미확정 출력을 숨기거나 모두 보류하는 정책을 피한다.

독립 주석의 판정 일치도는 두 명 이상 심사자 간의 우연 일치를 보정해 다음처럼 보고하도록 제안한다. J는 대상, M은 동일 대상의 심사자 수, K는 범주 수, n_ik는 대상 i의 범주 k 투표 수이다.

$$
P_i=\frac{\sum_{k=1}^{K}n_{ik}(n_{ik}-1)}{M(M-1)},\quad
\bar P=\frac{1}{J}\sum_i P_i,\quad
p_k=\frac{\sum_i n_{ik}}{JM},\quad
\kappa=\frac{\bar P-\sum_k p_k^2}{1-\sum_k p_k^2}.
$$

고정된 동일 M명의 심사 조건에서의 Fleiss κ이며 완전 단일 범주 등 분모 0은 NA다. 원 논문: Joseph L. Fleiss (1971), Measuring Nominal Scale Agreement Among Many Raters, Psychological Bulletin 76(5), 378–382, https://doi.org/10.1037/h0031619 ; 실증 사례 FEVER(2018) https://aclanthology.org/N18-1074/ . 위 공식의 적용은 제안이고 실제 K101 독립 판정 κ는 not found.

## 6. (d) 공개 검증 자료와 접근 조건

### 6.1 실제 공개 자료 조사 결과

단일 자료에서 버전별 규칙, 조건 참/거짓/미관측, 결정 당시 정보, 관측 실행, 독립 정답 active-dependency SPARQL fixtures를 모두 제공하는 제조 시뮬레이터용 공개 자료: **not found**.

다만 아래 자료는 각 하위 기능의 독립적 표준 검증과 데이터 설계의 출발점으로 사용할 수 있다.

| 자료 | 실제로 확인한 검증 내용 및 사용 방식 | 접근·라이선스 | 한계 |
|---|---|---|---|
| W3C SPARQL 1.1 Test Suite | 공개 manifest와 query/data/result의 목록. exists/exists01.rq는 특정 triple 패턴 존재에 의한 선택, negation/subsetByExcl01.rq는 NOT EXISTS 사례. named graph·집계·부정 관련 테스트로 조회 엔진을 검증. https://www.w3.org/2009/sparql/docs/tests/summary.html ; https://w3c.github.io/rdf-tests/sparql/sparql11/ ; https://github.com/w3c/rdf-tests/blob/main/sparql/sparql11/manifest-all.ttl | W3C Test Suite License와 W3C 3-clause BSD License, 공개 페이지에 명시. https://w3c.github.io/rdf-tests/sparql/sparql11/ | SPARQL 패턴 부재 검증이지 의미상 거짓이나 제조 gate 미관측의 독립 정답이 아님. 이번에는 테스트 목록과 예시를 읽었으나 전체 suite 실행하지 않음 |
| W3C SPARQL 1.1 표준 `6, `8, `13 | OPTIONAL 미바인딩, EXISTS/NOT EXISTS, GRAPH 질의의 입력과 결과 예시. https://www.w3.org/TR/sparql11-query/ | W3C 공개 권고, 문서 이용 조건 적용. https://www.w3.org/TR/sparql11-query/ | open-world 사업 의미를 표준 테스트 자체가 규정하지 않음 |
| CWL Workflow v1.2.1, Conditional execution | when 평가가 True일 때 실행, False이면 skip과 null 결과. scatter 후 각 작업별 평가. Boolean이 아니면 오류. 공개 사용자 가이드 conditional-workflow.cwl은 step1이 val<1, step2가 val>2일 때 실행된다. 따라서 테스트 입력을 val=0/2/3으로 선택하면 step1의 활성/비활성 및 대체 분기를 확인할 수 있다(이 입력별 기대는 본 보고서의 계산). https://www.commonwl.org/v1.2/Workflow.html ; https://www.commonwl.org/user_guide/en/topics/workflows.html#conditional-workflows | CWL 작업반 산출물 Apache-2.0, 표준 본문 명시. https://www.commonwl.org/v1.2/Workflow.html ; https://github.com/common-workflow-language/cwl-v1.2 | CWL when은 실행시 Boolean 평가를 요구한다. 관측 로그를 삭제한 Unknown은 CWL 실행 의미가 아니라 감사 데이터의 결측 사례로 별도 구성해야 함. 가이드 예제 읽음; 원시 conformance_tests.yaml 직접 본문과 runner 실행은 확인하지 못함 |
| PROV Constraints 및 CWLProv | 계획·실행 관계, 사용/생성의 유효성 검사, provenance 직렬화 및 연구 객체. https://www.w3.org/TR/prov-constraints/ ; https://doi.org/10.1093/gigascience/giz095 ; https://github.com/common-workflow-language/cwlprov/blob/main/prov.md | 공개 표준/논문 및 코드 문서. 개별 연구 객체별 라이선스와 의존 데이터 확인 필요 | 세 가지 gate 상태에 대한 직접 정답 SPARQL benchmark: not found |
| Wikibase/Wikidata | statement qualifier/reference, no value와 unknown value의 구분, RDF dump 스키마. https://www.mediawiki.org/wiki/Wikibase/Indexing/RDF_Dump_Format ; https://www.wikidata.org/wiki/Wikidata:Data_model | 구조화 데이터 CC0, 기타 문서 CC BY-SA 4.0 정책. https://www.wikidata.org/wiki/Wikidata:Licensing | 사용자가 편집하는 지식 데이터. 제조 실행 또는 gate의 정답 판정 아님. no value와 missing을 동일시하면 안 됨 |
| NIST TREC qrels | 질의와 관련 문헌의 독립적인 정답 파일, pooling 및 collection 일치 원칙. https://trec.nist.gov/data/reljudge_eng.html | qrels 공개 페이지; 영어 문헌 컬렉션은 지적재산 약정에 따라 별도 구매가 필요한 경우가 있음. 같은 URL | 풀 밖 미판정 문헌과 참조 컬렉션 판본 문제. 한영 제조 연구 라이브러리 정답 없음 |
| FEVER | Supported/Refuted/NotEnoughInfo 및 앞 두 범주의 근거 문장, 공개 train/dev/test 구조. https://fever.ai/dataset/fever.html ; https://zenodo.org/records/4925954 | 공개 다운로드. 상세 라이선스 페이지 https://fever.ai/download/fever/license.html 의 조항 본문을 이번에 확인하지 못함: 정확한 재배포 조건 not found, 재사용 전 별도 확인 | NEI는 전체 현실의 거짓이 아닌 지정 근거에서 부족함. 위키피디아 기반으로 제조 실행이 아님 |
| SciFact | 전문가 과학 주장, 지원/반박 근거 초록과 rationale. https://aclanthology.org/2020.emnlp-main.609/ ; https://github.com/allenai/scifact | 주장·근거 주석 CC BY 4.0, corpus abstracts ODC-By 1.0, 코드 Apache-2.0. https://github.com/allenai/scifact/blob/master/LICENSE.md | 과학 주장-근거 평가에 적합하나 이중언어 정책 그래프 gate fixtures는 없음 |

공개된 CWL 조건 분기를 기준으로 다음 네 작업을 설계한다. 원 CWL의 정답과 프로젝트용 파생 사례의 정답을 혼동하지 않는다.

| 파생 fixture | 원 입력과 조건 | 실행/활성의 기대 | 근거 |
|---|---|---|---|
| Gate enabled | val=0, step1 val<1 | step1 활성, 정상적으로 진행하면 실행 | CWL 표준과 가이드의 조건식; https://www.commonwl.org/user_guide/en/topics/workflows.html#conditional-workflows |
| Gate disabled | val=2, step1 val<1 | step1 비활성; skip. 이 입력의 전체 workflow 산출 성공 여부는 별개 | https://www.commonwl.org/v1.2/Workflow.html |
| Gate unobserved | 활성 사례의 결정 시점 평가 기록과 이를 추론할 수 있는 증거를 감사 그래프에서 제거 | 관측 활성 Unknown; 원 실행의 실제 gate와 다를 수 있음 | 본 연구 제안; OWA 근거 https://www.w3.org/TR/owl2-primer/ |
| Held-out alternative | val=3, step2 val>2 | step2 활성, step1 비활성 | 같은 가이드; 실제 독립 엔진 실행은 수행하지 않음 |

이 자료들은 표준 동작·공개 예제 및 데이터 평가의 근거를 제공한다. 공개 외부의 독립 3상태 gate 정답이 없다는 점을 보완하기 위해 다음 절에 원본 합성 TriG fixture와 실행 가능한 정답 비교 코드를 모두 제공한다. 공개 저장소로 배포하는 이 보고서의 합성 fixture는 독립 심사 데이터라고 주장하지 않는다.

## 7. (e) 재현 가능한 활성 의존성 조회 비교

### 7.1 시험 설계 및 동등성

비교 단위는 (decision ID, edge ID) 쌍이며 각 edge는 특정 버전에 속한다. 기준 방법 B0는 같은 규칙 버전의 선언 간선을 전부 활성으로 반환하는 정적 adjacency 질의이다. 실제 정적 구조 조회로는 유용하지만 질문이 '확인된 활성 간선'일 때 과잉 반환이 예상된다.

제안 B1은 동일 데이터셋의 동일 규칙·관측 그래프를 사용하며, Always 및 일치하는 평가 기록을 조회한다. 다른 버전과 컷오프 이후의 기록은 제외한다. 유효 기록 중 값 종류가 하나뿐이며 True면 활성, False면 비활성, 그 외는 unknown이다. 이때 단순 긍정 join + 집계로 계산하고 활성/비활성의 차집합으로 unknown을 얻는다. SPARQL 집계·GRAPH·DISTINCT 근거: https://www.w3.org/TR/sparql11-query/ . 집계 시점에 입력 자료형과 열거형이 유효하다는 전제는 `3.4를 따른다.

개발용 세 사례는 on/off/missing이다. hold는 다른 규칙 버전과, 이전 버전의 True 및 늦은 True라는 혼동 요인을 포함하는 논리적 보류 사례다. 이 시험은 설계와 같은 사람이 작성했으므로 통계적으로 독립적인 사전등록 held-out은 아니다. 실제 프로젝트에서는 별도 팀이 만든 데이터와 정답을 보류한다.

| 사례 | 정책 | 활성 정답 G | 비활성 정답 | 미확정 정답 |
|---|---|---|---|---|
| on | v1 | base1, fast1 | 없음 | 없음 |
| off | v1 | base1 | fast1 | 없음 |
| missing | v1 | base1 | 없음 | fast1 |
| hold (보류) | v2 | base2, backup2 | fast2 | 없음 |

hold의 현재 버전 g=False 기록은 t=9에 가용하다. v1의 True는 t=9지만 버전이 틀리고, v2의 True는 t=11로 결정 t=10 이후이다. 백업 gate b=True는 t=8에 가용하므로 backup2가 활성이다. 합성 설계 값이며 실제 물류판 관측 수치가 아니다.

### 7.2 실행 코드 및 입력 전체

환경: Python + RDFLib 7.5.0(이번 실행에서 확인된 버전). 설치 방법 예: pip install rdflib==7.5.0. RDFLib 프로젝트 문서 https://rdflib.readthedocs.io/ ; SPARQL 표준 https://www.w3.org/TR/sparql11-query/ . 아래 스크립트를 k101_fixture.py로 저장하여 실행하면 된다. 외부 네트워크·데이터 파일 없이 입력, 질의, 정답 및 지표 계산을 재현할 수 있다(라이브러리 설치는 별도).

```python
from rdflib import Dataset
from collections import Counter

D=Dataset(default_union=False)
D.parse(data='''@prefix : <urn:k101:> .
:on :ruleGraph :v1; :obsGraph :o1; :cutoff 10 .
:off :ruleGraph :v1; :obsGraph :o2; :cutoff 10 .
:missing :ruleGraph :v1; :obsGraph :o3; :cutoff 10 .
:hold :ruleGraph :v2; :obsGraph :o4; :cutoff 10 .
:v1 { :base1 a :Dependency; :gate :Always . :fast1 a :Dependency; :gate :g . }
:v2 { :base2 a :Dependency; :gate :Always . :fast2 a :Dependency; :gate :g . :backup2 a :Dependency; :gate :b . }
:o1 { :e1 :decision :on; :ruleGraph :v1; :gate :g; :available 9; :value :True . }
:o2 { :e2 :decision :off; :ruleGraph :v1; :gate :g; :available 9; :value :False . }
:o3 { :missing :note :NoGateRecord . }
:o4 {
 :e3 :decision :hold; :ruleGraph :v2; :gate :g; :available 9; :value :False .
 :e4 :decision :hold; :ruleGraph :v1; :gate :g; :available 9; :value :True .
 :e5 :decision :hold; :ruleGraph :v2; :gate :g; :available 11; :value :True .
 :e6 :decision :hold; :ruleGraph :v2; :gate :b; :available 8; :value :True .
}
''',format='trig')

H='''PREFIX : <urn:k101:>
SELECT DISTINCT ?r ?edge WHERE {
 ?r :ruleGraph ?vg; :obsGraph ?og; :cutoff ?t .
 GRAPH ?vg { ?edge a :Dependency; :gate ?gate . }
'''
def rows(q):
    return {tuple(str(x).split(':')[-1] for x in row) for row in D.query(q)}

def select(kind):
    if kind=='baseline': return rows(H+'}')
    if kind=='Always': return rows(H+' FILTER(?gate = :Always) }')
    q=H+''' GRAPH ?og { ?ev :decision ?r; :ruleGraph ?vg; :gate ?gate;
   :available ?at; :value ?val . }
 FILTER(?gate != :Always && ?at <= ?t)
 } GROUP BY ?r ?edge
 HAVING (COUNT(DISTINCT ?val) = 1 && SAMPLE(?val) = :%s)
 '''%kind
    return rows(q)

gold={('on','base1'),('on','fast1'),('off','base1'),
      ('missing','base1'),('hold','base2'),('hold','backup2')}
base=select('baseline'); active=select('Always') | select('True')
disabled=select('False'); unknown=base-active-disabled
print('active',sorted(active)); print('disabled',sorted(disabled))
print('unknown',sorted(unknown))
for group in [{'on','off','missing'},{'hold'},{'on','off','missing','hold'}]:
 for name,pred in [('static',base),('qualified',active)]:
  P={p for p in pred if p[0] in group}; G={p for p in gold if p[0] in group}
  tp=len(P&G); fp=len(P-G); fn=len(G-P)
  print(sorted(group),name,tp,fp,fn,tp/(tp+fp),tp/(tp+fn),2*tp/(2*tp+fp+fn))
assert active==gold and disabled=={('off','fast1'),('hold','fast2')} and unknown=={('missing','fast1')}
```

B1의 단독 SPARQL 질의는 아래와 같이 확인할 수 있다. 위 실행 스크립트의 select('Always') 및 select('True')를 각각 실행하여 결과 집합을 합치는 것이 실제 테스트 방식이다.

```sparql
PREFIX : <urn:k101:>
SELECT DISTINCT ?r ?edge WHERE {
  ?r :ruleGraph ?vg; :obsGraph ?og; :cutoff ?t .
  GRAPH ?vg { ?edge a :Dependency; :gate ?gate . }
  FILTER(?gate = :Always)
}
```

```sparql
PREFIX : <urn:k101:>
SELECT DISTINCT ?r ?edge WHERE {
  ?r :ruleGraph ?vg; :obsGraph ?og; :cutoff ?t .
  GRAPH ?vg { ?edge a :Dependency; :gate ?gate . }
  GRAPH ?og { ?ev :decision ?r; :ruleGraph ?vg; :gate ?gate;
              :available ?at; :value ?val . }
  FILTER(?gate != :Always && ?at <= ?t)
}
GROUP BY ?r ?edge
HAVING (COUNT(DISTINCT ?val) = 1 && SAMPLE(?val) = :True)
```

False 조회는 HAVING의 :True를 :False로 바꾼다. 단순 데이터셋에서는 잘 정의되지만 실제 저장소에서는 레지스트리의 decision별 단일 ruleGraph, obsGraph, cutoff를 반드시 검증한다. 쿼리 결과를 단순 ID 끝 문자열로 줄이는 위 예제 코드는 모든 IRI가 동일한 urn:k101: 접두어를 쓴다는 전제이며, 운영에서는 전체 IRI를 비교한다. 집계 구문으로 얻은 Unknown은 부정 사실이 아니다.

### 7.3 실제 실행 결과

RDFLib 7.5.0으로 위 입력·질의를 실행한 결과(보고서 자체 실험; 외부 문헌 결과 아님):

```text
active [('hold', 'backup2'), ('hold', 'base2'), ('missing', 'base1'),
        ('off', 'base1'), ('on', 'base1'), ('on', 'fast1')]
disabled [('hold', 'fast2'), ('off', 'fast1')]
unknown [('missing', 'fast1')]
```

| 분할 | 방법 | TP(쌍) | FP(쌍) | FN(쌍) | Precision | Recall | F1 |
|---|---|---:|---:|---:|---:|---:|---:|
| 개발 3결정 | B0 정적 | 4 | 2 | 0 | 4/6 = 66.67% | 4/4 = 100% | 80% |
| 개발 3결정 | B1 한정 | 4 | 0 | 0 | 4/4 = 100% | 4/4 = 100% | 100% |
| 보류 1결정 | B0 정적 | 2 | 1 | 0 | 2/3 = 66.67% | 2/2 = 100% | 80% |
| 보류 1결정 | B1 한정 | 2 | 0 | 0 | 2/2 = 100% | 2/2 = 100% | 100% |
| 전체 micro | B0 정적 | 6 | 3 | 0 | 6/9 = 66.67% | 6/6 = 100% | 80% |
| 전체 micro | B1 한정 | 6 | 0 | 0 | 6/6 = 100% | 6/6 = 100% | 100% |

분모 검산: 총 후보 9쌍 = 확인 활성 6 + 확인 비활성 2 + 미확정 1. B0의 FP 3 중 2는 비활성, 1은 미확정을 활성이라고 반환한 계약 위반이다. B1의 미확정 과잉 활성화 비율 r_U=0/1, B0=1/1이다. 전체 정밀도 차이는 +33.33 percentage points이며 이는 이 구성의 정확한 산술 결과이다.

미확정 한 쌍의 잠재 실제 진리는 관측되지 않았으므로 '현실의 모든 활성'이라는 다른 목표로 계산하면, 가능한 두 상태에 따라 B0 precision 6/9~7/9, B1 recall 6/7~6/6의 범위가 된다. 다른 8쌍의 정답을 완전히 안다는 이 합성 조건 아래에서만 성립하는 민감도 계산이다. 즉 B1의 100%는 **확인 활성 정답**에 대한 수치이지 모든 실제 활성에 대한 100% 재현 보장이 아니다.

실행 과정의 결함 공개: 처음에는 GRAPH 변수와 내부 FILTER를 포함하는 상관 EXISTS/NOT EXISTS 질의로 시도했으나 이 RDFLib 환경에서 의도한 True/False 반환이 되지 않아 활성 4쌍만 반환되었다(정답 6, recall 4/6). 원인이 SPARQL 작성 방식인지 엔진 구현의 특성인지는 별도 확인하지 않았다. 이후 위의 명시적 join 및 GROUP BY/HAVING으로 고쳐 전체 assertion을 통과시켰다. 특정 라이브러리에 대한 일반적 버그나 성능 우위로 해석하지 않는다. 상관 negation이 복잡할 때 실제 엔진으로 fixture 검증이 필요하다는 실무적 사례이다. W3C 테스트 목록과 EXISTS 논의: https://www.w3.org/2009/sparql/docs/tests/summary.html ; https://github.com/w3c/rdf-tests/issues/42 .

실제 엔진에서 수행한 독립 제조 사례의 결과, 다중 엔진 교차 검증, 대규모 그래프 latency/메모리 benchmark, 통계적 신뢰구간: **not found**. 이 합성 사례에서 신뢰구간을 산출해 생산 성능을 추정하는 것은 의미가 없어 하지 않았다. 이 스크립트는 gate 상태 조회만 실제 실행했다. PROV 실제 사용의 전체 질의 및 실측 쿼리 성능은 시험 범위에 없으며 아래 별도 시험을 요구한다.

### 7.4 실제 실행 사실 조회와 추가 음성 대조

활성 시험을 통과해도 실제 실행 사용을 보장하지 않는다. 다음은 `3.2의 설계에 대응하는 **추가 검증용 제안 질의**이며 `7.2의 데이터에는 포함하지 않았고 실행하지 않았다. 이 예시에서는 실제 사용 이벤트가 별도 PROV activity의 qualifiedUsage로 관측된 경우만 반환한다.

```sparql
PREFIX : <urn:k101:>
PREFIX prov: <http://www.w3.org/ns/prov#>
SELECT DISTINCT ?decision ?edge ?usage ?trace WHERE {
  GRAPH :run42 {
    ?decision a prov:Activity ;
              :ruleVersion :rulesV7 ;
              prov:qualifiedUsage ?usage .
    ?usage a prov:Usage ;
           :observedEdge ?edge ;
           :evidence ?trace .
  }
  GRAPH :rulesV7 { ?edge a :DependencySpec . }
}
```

실제 판에서는 GRAPH :run42를 결정별 이벤트 그래프 레지스트리로 바인딩하고 이벤트 시간·유효 시점·원천 로그 식별을 조회에 포함한다. 대조 테스트에서 (1) gate True + 명령 실행, (2) gate False + 명시 skip, (3) gate Unknown + 미관측, (4) gate True + 다른 후보 선택으로 미사용, (5) gate False + 실제 사용 로그(정책 불일치)를 각각 구성한다. (4)를 활성 집합에는 포함하되 사용 집합에서는 제외해야 하며, (5)를 모순이라 보고 보존해야 한다. 실제 관측 사용 검증의 외부 gold dataset: **not found**. 표현 근거: https://www.w3.org/TR/prov-o/ ; https://www.commonwl.org/v1.2/Workflow.html .

추가로 충돌하는 True/False가 같은 권위 범위에 들어오는 경우, 명시 Unknown, 중복 이벤트, 다중 gate AND/OR, 시간 역전, 복수 스키마 버전, 수치 단위 불일치, 명시적 Always를 누락 gate와 혼동하는 경우를 테스트한다. 활성 계산에서는 한정된 근거 상태를 보존하고 로그 자체를 재작성하지 않는다.

## 8. 독립 판정과 실제 채택을 위한 사전등록 실험

`7은 최소 적합성 테스트이다. 본 질문이 요구하는 진정한 독립 query–document 및 claim–evidence gold는 이번에 찾지 못했으므로 다음은 실행 전 확정할 제안 프로토콜이다.

### 8.1 데이터 고정 및 평가자의 독립성

1. 현재 구현을 기준 B0로 고정한다. 정적 버전별 조회뿐 아니라 이미 실제 제품에서 쓰는 조건 필터나 키워드 검색이 있으면 그것을 추가 B_prod로 포함한다. 빈약한 비교군만 선택하지 않는다.
2. 두 방법에 같은 원문 보고서, 원시 로그, gate 정의, 버전 범위, 시점 스냅숏을 제공한다. 차이는 조건·출처의 표현 및 조회 방식이다. 실행 데이터의 차이 때문에 성능이 개선된 것인지 구분하기 위해 raw logs를 파싱하여 직접 조건을 적용하는 비교군 B_code도 둔다.
3. 독립 심사자는 후보 시스템 출력과 개발자의 정답을 보지 않고 정책 코드·원시 이벤트·원본 문헌을 바탕으로 정답을 작성한다. 적어도 두 심사자의 최초 판단을 각각 기록한 뒤 불일치를 제3의 합의 절차로 처리하는 것을 권고한다(심사자 수는 본 연구 제안이지 문헌에서 확립된 최적 수치가 아님). 기존 시스템이 만든 관계를 정답으로 재사용하지 않는다.
4. 문헌 qrels는 query ID, doc version, language, relevance, 판단 근거, 판정자 ID와 가용 시각을 동결한다. 주장-근거는 support/refute/insufficient와 evidence-set ID, 원 출처 위치를 별도 동결한다. gate는 active/inactive/unknown, actual-use는 observed-used/observed-not-used/unknown으로 분리한다.
5. 한·영 번역쌍과 동일 의미의 구 용어는 같은 분할에 넣어 정보 누출을 줄인다. 보고서의 복제·번역·개정본, 동일 실행의 반복, 같은 판 및 근접 정책 변형도 그룹으로 묶는다. 보류는 다른 정책 버전, 다른 시나리오 및 새로운 용어 중 일부를 독립적으로 포함한다.
6. 판정 전에 고정할 계약: 오류 범주, 모호한 정답의 처리, 분모가 0인 질의, 미심사 문헌, accepted scope, 추론 regime, 검색 제한 K, 그래프·로그 해시, 시간 기준 및 테스트 종료 규칙. 미확정/미심사는 서로 다르게 기록한다. 풀링 기반 판정 및 컬렉션 일치의 공개 근거는 NIST TREC https://trec.nist.gov/data/reljudge_eng.html , claim evidence 주석의 근거는 FEVER/SciFact https://aclanthology.org/N18-1074/ ; https://aclanthology.org/2020.emnlp-main.609/ 이다.

### 8.2 질의 세트 및 평가

| 질의 가족 | 예시(합성) | gold 단위 |
|---|---|---|
| 구 용어·한영 동의어 | “old maintenance flag”, “과거 정비 허가 플래그” | Concept 및 doc@version |
| 조건 참 | “결정 D에서 활성 정보 의존성은?” | D×edge@v |
| 조건 거짓 | “이 조치가 비활성이었던 조건은?” | D×edge@v×evaluation |
| 미관측 | “당시 알 수 없었던 의존성은?” | D×edge@v×unknown reason |
| 실제 사용 | “결정 D에서 실제로 읽힌 입력은?” | D×edge@v×event |
| 실측 근거 | “이 개선 수치의 원래 분모와 측정 단위는?” | claim×evidence set, 원본 측정 위치 |
| 반박·미결 | “조건 C에서 아직 확인되지 않은 주장?” | claim@version×judgment |
| 시간/버전 교차 함정 | “이전 정책으로 동일 입력을 평가한 결과?” | 정확한 rule version, cutoff |

문헌 검색은 `5.1 Precision/Recall, 주장-근거 검색은 해당 쌍 또는 완전 근거 집합의 Precision/Recall, 결정 조회는 간선 P/R/F1, 미확정과 실제 사용은 별도의 confusion matrix로 평가한다. 같은 질의와 같은 실행의 B0/B1을 짝으로 비교한다.

$$
\Delta P=P_{B1}-P_{B0},\quad
\Delta R=R_{B1}-R_{B0}.
$$

모두 무차원 차이이며 ×100하면 percentage point이다. 독립 실행·정책을 단위로 재표집하는 paired confidence interval 등의 구체적 통계 계획을 실제 데이터 수집 전에 정한다. 동일 실행의 많은 간선을 독립 표본처럼 취급하지 않는다. 여기서는 신뢰구간 방법이나 표본 수를 프로젝트의 데이터 분포를 모른 채 확정하지 않는다. 목표 정밀도·재현율·허용 지연·실제 관측 커버리지의 적정 수치: **not found**. 판정 계약에서 위험 수준과 현재 기준 성능을 보고 정한다.

실측 운영 비용은 다음의 제안 단위로 별도 계측한다: query latency(ms/query), peak memory(MiB/process), 저장 크기(byte/decision 및 byte/observed event), 계측 추가 CPU 시간(ms/decision), 원본 이벤트 재생 일치율(일치 사건 수/검증 대상 사건 수). 그래프 수, 간선 수, 관측 수, 버전 수, warm/cold cache, 엔진·JVM/라이브러리 버전과 하드웨어를 함께 공개한다. Darari et al.의 측정 환경 의존성 및 반복 측정 사례 https://journals.sagepub.com/doi/10.3233/SW-190344 를 근거로 하되 같은 지연을 목표 성능으로 전용하지 않는다.

### 8.3 어떤 결과가 제안을 무효화하는가?

**구조적 반증(필수 조건):** 보류 사례에서 다른 실행·버전 또는 미래 기록 때문에 활성 결과가 바뀌거나, 미관측을 명시적 False로 단정하거나, 확인된 실제 사용을 원래 기록과 다르게 삭제하면 표현/조회 계약이 실패한 것이다. 공개 테스트와 독립 원시 로그를 대조하여 원인을 규칙, 데이터, reasoner, 인덱스, 질의 중 어디에 두어야 하는지 확인한다.

**비교 가설의 반증(사전등록 필요):** 의미 계약을 맞춘 B_prod 또는 B_code와 비교해 독립 보류에서 정밀도가 향상되지 않고 재현율도 개선되지 않거나, 정밀도를 얻는 대신 중요 활성 간선의 재현율이 허용 하한을 벗어나면 B1의 검색 개선 주장을 채택하지 않는다. 단순 기준 B0를 이긴 합성 결과만으로 채택하지 않는다. Unknown을 모두 반환하지 않아 겉보기 정밀도만 개선하는 경우도 실패로 분류한다.

**현장 적합성의 반증:** 동일한 판단을 훨씬 간단한 원시 로그 조회로 정확히 재현할 수 있고 그래프 모델의 유지비·조회 지연이 사전 지정 예산을 초과하면, 그래프의 실행 추론 기능 채택을 보류하고 문헌 출처·설명 전용으로만 제한할 수 있다. 실제 실행의 정보 가용 시점 또는 권위 gate 기록을 계측할 수 없으면 모델을 도입하더라도 그 실행에 대한 확정 판정을 할 수 없다.

위 사항은 본 보고서가 제안하는 반증 가능 계약이다. 문헌 근거는 RDF 데이터셋의 제한 https://www.w3.org/TR/rdf11-datasets/ , completeness 연구 https://doi.org/10.3233/SW-190344 , 평가 정의 https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html 이며 특정 제조 성능 한계가 이미 확인됐다는 뜻은 아니다.

## 9. 구현 순서와 결론

권고 구현은 (i) 규칙 및 관계 식별자와 버전, (ii) 결정 시점의 입력·gate 원시 기록, (iii) PROV 실제 사용/생성, (iv) 한영 용어 및 주장-근거 관계, (v) 독립 판정 및 공개/합성 conformance fixtures의 순서다. 이 순서는 본 보고서의 선택이며 대상 저장소의 구체적 구현 상태를 감사한 결과가 아니다. 기존 온톨로지의 TBox/RBox/ABox 분류는 유지하고 필요하면 각 분류 안에서 그래프 버전과 사실 상태를 나눈다.

핵심은 '정적 간선이 있다'를 '이번 결정에서 활성'으로 해석하지 않고, '활성'을 '실제 실행'으로 해석하지 않으며, '실제 실행'을 '효과가 입증됨'으로 해석하지 않는 것이다. 세 가지를 분리하는 표준 패턴과 공개 검증 선례는 충분히 존재한다. 그러나 동일 도메인의 독립 gold benchmark에서 수치적 개선이 검증됐다는 근거는 not found. 따라서 `7의 합성 테스트를 회귀 테스트로 사용하고 `8의 독립 판정 실험을 실제 채택의 근거로 삼을 것을 권고한다.

## 10. 최종 권고–근거 URL 매핑

| ID | 권고 | 증거 수준 및 남은 제한 | 근거 URL(전체) |
|---|---|---|---|
| K101-R01 | 잠재 규칙, 실행 사실, 문헌 주장, 판정 그래프를 버전별로 분리 | RDF 데이터셋 구조 확립; 그래프 이름의 진리 의미는 자체 계약 | https://www.w3.org/TR/rdf-concepts/#section-dataset ; https://www.w3.org/TR/rdf11-datasets/ ; https://doi.org/10.1145/1060745.1060835 |
| K101-R02 | 관계를 고유 IRI 자원으로 표현하고 gate·조건·버전·출처를 연결 | n-ary와 qualified relation 패턴 확립; 업무 속성은 제안 | https://www.w3.org/TR/swbp-n-aryRelations/ ; https://www.w3.org/TR/prov-o/#qualified-terms |
| K101-R03 | 결정 정의·결정 발생·계획·실행 활동을 분리하고 실제 사용과 생성 기록 | 표준 및 실행 provenance 연구 근거 | https://www.omg.org/spec/DMN/1.5 ; https://www.w3.org/TR/prov-dm/ ; https://www.w3.org/TR/prov-o/ ; https://doi.org/10.1093/gigascience/giz095 |
| K101-R04 | 현상 시점·결과 시점·가용 시점·결정 컷오프를 구분하고 미래 데이터 누출 차단 | 관측 시점 및 PROV 사건 순서 표준 근거; I_d는 자체 정의 | https://www.w3.org/TR/vocab-ssn/ ; https://www.w3.org/TR/prov-constraints/ |
| K101-R05 | Always, True, False, Unknown과 상충·누락을 구분; 부재를 부정으로 자동 해석하지 않음 | OWA 및 명시 부정은 확립; gate 진리표는 제안 | https://www.w3.org/TR/owl2-primer/ ; https://www.w3.org/TR/owl2-syntax/ ; https://www.w3.org/TR/sparql11-query/ ; https://www.wikidata.org/wiki/Wikidata:Data_model |
| K101-R06 | 확인된 완전성 범위에서만 닫힌 세계 부정 허용; SHACL로 필수 필드 검증 | 완전성 연구의 형식 근거 및 SHACL 표준; 제조 로그 완전성 증거 not found | https://doi.org/10.1007/978-3-642-41335-3_5 ; https://doi.org/10.3233/SW-190344 ; https://www.w3.org/TR/shacl/ |
| K101-R07 | 정적 잠재, 활성, 실제 사용, 개입 효과를 별개 평가 | 정적/동적 의존성 연구와 PROV 근거; 제조 인과효과 전이 not found | https://doi.org/10.1145/93542.93576 ; https://www.w3.org/TR/prov-o/ ; https://research.google/pubs/context-specific-independence-in-bayesian-networks/ ; https://www.commonwl.org/v1.2/Workflow.html |
| K101-R08 | 고유 run/decision ID와 실제 시작·종료·실패·skip 기록 보존 | CWL/OpenLineage/PROV 구현 사례; 실제 업무 상태는 추가 계약 | https://www.commonwl.org/v1.2/Workflow.html ; https://github.com/OpenLineage/OpenLineage/blob/main/spec/OpenLineage.md ; https://openlineage.github.io/apidocs/openapi/ ; https://www.w3.org/TR/prov-dm/ |
| K101-R09 | 한영 안정 개념 ID, 구 표제어, 의미 개정과 문헌 버전의 구분 | SKOS 및 PROV 표준 근거; 자체 용어집 효과 수치 not found | https://www.w3.org/TR/skos-reference/ ; https://www.w3.org/TR/prov-o/ |
| K101-R10 | 주장–근거 관계에 원문 위치, 조건, 분모, 단위, 독립 판정 기록 | FEVER 및 SciFact의 공개 선례; 제조 분야 정확도 not found | https://aclanthology.org/N18-1074/ ; https://aclanthology.org/2020.emnlp-main.609/ ; https://github.com/allenai/scifact/blob/master/LICENSE.md |
| K101-R11 | 질의–문헌 qrels를 claim–evidence와 별도 동결하고 미심사를 구분 | NIST TREC와 IR 지표 근거; 해당 이중언어 benchmark not found | https://trec.nist.gov/data/reljudge_eng.html ; https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html |
| K101-R12 | 표준 conformance 자료와 CWL on/off 예제로 엔진을 검증하고 Unknown 파생 fixture를 명시 | 공개 원문/시험 목록 확인; 단일 독립 3상태 benchmark not found | https://w3c.github.io/rdf-tests/sparql/sparql11/ ; https://www.w3.org/2009/sparql/docs/tests/summary.html ; https://www.commonwl.org/user_guide/en/topics/workflows.html#conditional-workflows ; https://www.commonwl.org/v1.2/Workflow.html ; https://www.w3.org/TR/owl2-primer/ |
| K101-R13 | 같은 버전·컷오프에서 정적 조회와 한정 조회 비교; micro P/R/F1 및 Unknown 과잉 활성화 별도 집계 | `7 합성 실행 B0 6/9, B1 6/6 precision, 독립 검증 아님 | https://www.w3.org/TR/sparql11-query/ ; https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html ; https://rdflib.readthedocs.io/ |
| K101-R14 | 별도 심사자 및 보류 버전의 독립 정답·일치도·상대 비교·반증 계약 | 평가 설계 제안, κ의 원 정의 및 공개 주석 선례; 실제 K101 판정값 not found | https://doi.org/10.1037/h0031619 ; https://aclanthology.org/N18-1074/ ; https://aclanthology.org/2020.emnlp-main.609/ ; https://trec.nist.gov/data/reljudge_eng.html |
| K101-R15 | 성능·저장·계측 비용은 대상 환경에서 따로 측정하고 문헌 수치를 이식하지 않음 | Darari et al. 2020의 특정 환경 실측은 확인, 제조 적용 실측 not found | https://journals.sagepub.com/doi/10.3233/SW-190344 |
