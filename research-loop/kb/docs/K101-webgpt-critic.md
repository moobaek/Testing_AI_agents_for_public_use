---
id: K101-webgpt-critic
question_id: K101
domain: knowledge-retrieval
source: webgpt-critic
title: 규칙이 읽을 수 있는 값과 실행에서 실제 읽은 값
origin: platform_all/factory_automation_mvp_web/claude/backward-graph-ontology-mapping-20261128.md — 선언과 판에서 활성화된 조건의 불일치
---
# K101 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# K101 비판 보고서 — 조건부 의존성 그래프가 맞아도 실행 사실 조회는 틀릴 수 있다

조사일: 2026-11-29. 대상: 한·영 연구 라이브러리 및 버전별 시뮬레이션 결정 그래프. 관점: 반대 증거, 실패 사례, 재현 실패, 숨은 가정 및 기존 방법보다 단순한 대안이 유리해지는 조건만 조사한다. Deep Research 미사용.

기존 일반 보고서(직접 GitHub에서 읽음): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/K101/webgpt.md (조회 blob SHA 779ae3cd301959ecf041a91d2ab832357bd40fa7). 일반 보고서의 RDF/PROV/OWL/SKOS 등 표준 소개를 되풀이하지 않고, 그 보고서의 합성 정밀도 6/6, 재현율 6/6이라는 성공 사례가 어떤 조건에서 성립하지 않는지 검토한다. 이는 일반 보고서의 수치이지 현장 독립 실측값이 아니다. 본 보고서의 외부 신규 근거는 별도로 명시한다.

## 0. 판정 요약: 표현 가능성은 증명되었더라도 검색 개선은 보장되지 않는다

**채택 보류 조건:** 잠재 간선과 관측 사용을 분리하는 표현은 유지할 수 있지만, 그래프를 도입하면 활성 의존성 조회의 정확도나 실행 계보 신뢰도가 향상된다는 강한 주장은 아직 채택할 수 없다. 이유는 다음과 같다.

- **재현 불일치가 보고됨:** Hernández, Gutierrez, Angles(2018, arXiv/CoRR)는 같은 상관 SPARQL 질의에 당시 Fuseki, Virtuoso, Blazegraph, rdf4j가 세 종류의 결과 집합을 반환함을 보고했다. 이는 역사적 구버전 결과이며 현재 모든 구현에 동일 문제가 있다는 뜻은 아니다. https://arxiv.org/abs/1801.04387
- **버전 격리 실패:** Apache Jena의 공식 설정은 named graph 합집합을 기본 조회 그래프로 사용할 수 있게 한다. 그래프 이름을 붙였다는 것만으로 격리된 조회가 보장되지 않는다. https://jena.apache.org/documentation/tdb/datasets.html ; https://jena.apache.org/documentation/fuseki2/fuseki-configuration.html
- **실행 상태 혼동의 실제 이슈:** Argo Workflows는 Skipped와 Omitted의 조건이 다르다. 해당 구버전에서 누락된 선행 작업의 결과를 조건에 참조하는 데 실패했다는 재현 설정이 공개되어 있다. https://argoproj.github.io/argo-workflows/enhanced-depends-logic/ ; https://github.com/argoproj/argo-workflows/issues/9153
- **계측 부재:** OpenTelemetry의 trace 모델 및 sampling 문서는 sampling, export 실패, 필터, 지연 등으로 실행 흔적이 빠질 수 있음을 명시한다. 관측된 모든 부모가 있다고 해도 모든 자식 실행을 관측했다는 증거는 아니다. https://opentelemetry.io/docs/specs/otel/trace/data-model/ ; https://opentelemetry.io/docs/concepts/sampling/
- **정확도 역전 가능:** Wadden et al.(2022, Findings of EMNLP)은 과학 주장 검증을 더 넓은 문헌 집합으로 옮길 때 기존 시스템의 F1이 적어도 15점 하락한다고 보고했다. 주장과 근거의 적용 범위가 달랐던 사례도 다수 확인했다. https://aclanthology.org/2022.findings-emnlp.347/
- **자체 실행 반례:** 아래 7절의 합성 시험에서는 한정 그래프 조회의 개발 재현율 4/4가 보류 사례에서 7/9로 하락한다. 같은 입력 정보로 만든 평면 비교군과 결과가 정확히 일치한다. 따라서 단순 정적 그래프 대비 개선만으로 RDF 방식 자체가 우월하다고 주장할 수 없다.

판정 수준: [확립]은 표준의 명시 규정 또는 인용 연구에서 확인한 결과에만 사용한다. [실무 사례]는 특정 제품의 설정·이슈·구현에 한정한다. [쟁점]은 의미론이나 방법의 우위가 조건에 따라 달라지거나 외부 전이 근거가 부족함을 뜻한다. [제안/반례]는 이 보고서의 수학적 구성, 자체 실험 또는 채택 계약이며 외부 연구의 결과가 아니다. not found는 이번 조사에서 직접 확인하지 못했다는 의미이다.

## 1. 조사 방법과 제한

기존 보고서의 출처 목록과 합성 실험·평가 계약을 확인하였다. 새로 검색한 범위는 SPARQL correlation/substitution implementation discrepancy, default graph union, RDF reification and identity misuse, decision model ternary logic conformance, workflow skipped/omitted regression, incomplete traces, process-mining event-log imperfections, open-domain claim verification 및 incomplete relevance judgments이다. 공개 표준/프로젝트 공식 문서, 원 논문, 원 이슈, 테스트 목록을 중심으로 확인했다. 특히 기존 보고서에서 인용되지 않은 2018 SPARQL 기술보고서, 2016 Wikidata DB 비교, 2022 SciFact-Open, NIST 2004 불완전 판정 연구, Argo 및 DMN TCK, OpenTelemetry를 우선했다.

가정과 제한:
- 이 연구에서는 실제 대상 라이브러리의 전체 스키마, 질의 서버 설정, 원시 계측 파일, 엔진 버전 및 독립 심사 정답을 감사하지 않았다. 실험의 run은 결정 인스턴스로 구별된 합성 자료이며 실제 제조 판의 측정값이 아니다.
- '활성'은 결정 당시 적용 가능한 의존성, '실행 사용'은 그 결정에서 실제 읽기·호출·전달 등이 관측된 관계이다. 둘은 효과 크기나 인과성의 추정치가 아니다. 일반 보고서의 정의를 유지하되 확인 가능한 활성과 잠재 실제 활성의 목표를 분리한다.
- 본 보고서의 gate 식은 합성 불리언 예제로 한정한다. 실수형 물리량은 단위, 오차, 시간 창, 비교 연산, 동률, 정책 버전 등을 추가해야 한다.
- 문헌별 공개 초록·본문·표 및 공식 문서 열기를 수행했다. SciFact-Open의 Table 4 및 그림이 포함된 원 PDF 페이지를 화면으로도 확인했다. Wikidata 비교 원 PDF의 텍스트와 결론 부분은 확인했지만 페이지 이미지 조회는 cache miss로 실패하였다. OpenTelemetry trace data model은 검색에 반환된 공식 본문을 사용했고 직접 열기 실패로 세부 조항 전수 확인은 못했다. DMN TCK 개별 원시 XML 및 라이선스 원문 직접 열기 실패, SciFact-Open 저장소의 세부 자료별 재배포 라이선스 미확인. 확인 범위를 넘는 재현·라이선스 보장은 하지 않는다.
- 원 논문의 모든 실험 및 공개 workflow/DMN TCK를 다시 실행하지 않았다. 실제로 실행한 실험은 7절의 RDFLib 7.5.0 합성 조회와 동일 데이터 평면 비교, default_union 설정 반례뿐이다. 원문 URL은 각 절 및 마지막 표에 기재한다.

## 2. (a) 무엇을 관측하나: 결정 단위 자체에 오류가 있을 때

### 2.1 적용 가능성, 사용, 효과의 구별은 필요조건일 뿐

[제안] 관측 단위를 (run_id, decision_occurrence_id, policy_version, dependency_id) 네 필드의 고유 조합으로 고정한다. 동일한 물리 설비 또는 gate 이름을 사용하는 여러 결정이 있을 때 이름만으로 기록을 결합하는 것을 금지한다. decision_occurrence_id가 run 내부에서만 고유하다면 run_id를 생략하지 않는다. 원시 관측에는 event_id, 이벤트 발생 순번, sim_time, available_at, recorded_at, snapshot_hash, observer_id, evaluator_version 및 기록의 직접성(원시/파생/사후 재구성)을 기록한다. 시뮬레이션의 시간과 서버의 실제 시각은 같은 단위로 섞지 않는다.

한 결정 d, 버전 v, 간선 e의 상태를 다음처럼 구별한다.

| 양 | 관측 단위 | 부정 증거가 필요한 지점 |
|---|---|---|
| g(d,e) | 결정·간선당 적용 가능성; T/F/U | gate가 False인지, 평가 결과가 없었는지 |
| x(d,e) | 결정·간선당 실제 사용 상태; Used/NotUsed/Unobserved | 명시적 skip, 미실행 보증, sampling 및 로그 손실 구분 |
| y(d,a) | 결정·실험 팔·시드당 결과량 | 물리량 단위·비용 정의·대조조치 고정 |
| j(c,s) | 주장 버전 c 및 근거 구간 s의 독립 심사 | 원 문헌의 조건, 분모, 주장 적용 범위의 일치 |

g가 T여도 x는 NotUsed일 수 있다. g가 F인데 x가 Used이면 잠재적인 정책 위반 또는 계측 오류이므로 실제 사용 기록을 삭제하면 안 된다. x가 Used라 해도 입력 변화에 따른 y의 차이가 0일 수 있다. 이 세 값의 등치관계는 표준에서 보장하지 않는다. 실행 관계의 표준 경계: https://www.w3.org/TR/prov-o/ ; 실제 workflow에서 사용 불가 출력의 의미 차이: https://argoproj.github.io/argo-workflows/enhanced-depends-logic/ . 위 네 필드 및 라벨은 우리 프로젝트의 제안이다.

### 2.2 정보 가용 시점과 재구성 시점을 혼동하는 반례

[제안] 결정 d의 컷오프 t_d는 동일 simulation clock에서 비교 가능한 정수 tick 및 tick 내 순서로 표현한다. o의 현상 시각을 t_event(o), 결정에서 읽을 수 있게 된 시각을 t_available(o), 감사 저장소에 도착한 시각을 t_ingest(o)라고 둔다. 세 시각은 의미가 다르며, 앞의 둘과 달리 감사 저장소의 도착은 wall-clock일 수 있다. 그 경우 서로 직접 비교하지 않는다.

I_d = { o : scope(o)=scope(d), t_event(o) ≤ t_available(o) ≤ t_d, validity(o)=T }

여기서 scope는 run/decision/version 및 적용 대상이다. t_event와 t_available의 단위는 tick(필요 시 정수 순번)이고 validity는 무차원 논리 상태이다. 시간 기준 선택은 제안이다. 관측 시점과 결과 시점의 구분에 대한 표준 근거는 W3C/OGC SOSA/SSN https://www.w3.org/TR/vocab-ssn/ 이며, 지연된 export 및 아직 완료되지 않은 trace의 문제는 OpenTelemetry https://opentelemetry.io/docs/specs/otel/trace/data-model/ 에서 명시한다.

반례 1: 실제 승인 센서가 9 tick에 바뀌었지만 결정은 10 tick, 데이터 전달은 11 tick. 사후 보고서에서 센서 변화 시각만 보면 허용되었다고 잘못 판정한다. 반례 2: 결정 시각까지 원래 읽을 수 있던 상태가 사후 로그 변환에서 빠졌다. 이때 감사용 I_d의 복원이 불완전할 뿐 실행 엔진이 정보가 없었다고 결론 내려서는 안 된다. 반례 3: v2에서 승인 flag의 의미가 바뀌었는데 v1의 동명 flag에 있는 T 기록을 재사용한다. 이름이 동일한 것과 규칙의 뜻이 동일한 것은 다르다.

감사 상태를 별도 기재한다: 당시 정보 부족, 당시 정보 존재·사후 기록 손실, 사후 알게 됨, 충돌 기록, 비적용, 미심사. 한 Unknown 코드로 UI 표시할 수는 있어도 원인을 저장하지 않으면 수정할 위치를 찾기 어렵다. 이 구분은 설계 제안이며 해당 유형들의 실제 발생 비율: not found.

### 2.3 관측 누락은 추론으로 복구할 수 없는 정보 한계

[반례, 직접 유도] E={e}인 두 실행의 규칙이 동일하고 e의 gate는 조건부라 하자. 세계 W_T에서는 gate가 참이어서 사용되었고, 세계 W_F에서는 거짓이어서 건너뛰었다. 수집기 장애 때문에 두 실행에서 gate/usage 사건이 모두 사라지고 동일한 그래프 O만 남았다고 가정한다. 그러면 observation(W_T)=observation(W_F)=O이다. 모든 결정적 질의 f에서 f(O)는 동일하므로 실제 활성 정답 T/F 모두에 맞을 수 없다. 이는 온톨로지 모델링의 문제가 아니라 입력 정보가 식별 불가능한 반례이다.

후향적 감사에서는 '가능성'의 상한과 하한, 확정 불가 사유만 정직하게 제공한다. 독립 원시 기록 또는 상태 재생 없이는 단일 답을 복원할 수 없다는 점이 반증 조건이다. 관련 실무 근거: OpenTelemetry trace data model https://opentelemetry.io/docs/specs/otel/trace/data-model/ ; Suriadi, Andrews, ter Hofstede, Wynn(2017), Event log imperfection patterns for process mining: Towards a systematic approach to cleaning event logs, Information Systems 64, DOI https://doi.org/10.1016/j.is.2016.07.011 . 후자는 로그 품질 문제를 분류하고 사례에 적용한 연구이며, 본 수학적 반례의 수치나 대상 프로젝트 장애율을 제공하지 않는다.

## 3. (b) 이름 붙은 그래프와 한정 관계: 구현과 의미론의 실패 모드

### 3.1 명시적 graph 이름이 있어도 default graph union 때문에 버전이 섞인다

[확립/실무 사례] RDF dataset 구조와 그 이름의 의미를 고정하는 것은 별개이다(일반 보고서의 표준 근거 https://www.w3.org/TR/rdf11-datasets/ ). Jena TDB 및 Fuseki의 실제 설정 문서는 unionDefaultGraph를 선택할 수 있다고 설명하며, TDB의 동적 dataset에서는 FROM NAMED만 지정했을 때 설정에 따라 기본 그래프 동작이 달라진다. https://jena.apache.org/documentation/tdb/datasets.html ; https://jena.apache.org/documentation/tdb/dynamic_datasets.html ; https://jena.apache.org/documentation/fuseki2/fuseki-configuration.html

[반례] G_old={(g,value,T)}, G_new={(g,value,F)}, G_default=∅라고 가정한다. 질의 ASK{g value T}의 의도는 최신 그래프의 상태를 묻는 것이라고 하자.

- 기본 그래프가 빈 집합이면 False가 나온다. 이 False는 ASK 패턴이 없다는 뜻이지 실제 gate False라는 뜻은 아니다.
- 기본 그래프가 G_old∪G_new이면 True가 나온다. 현재 버전에서는 T가 없는데도 참을 반환한다.
- ASK{GRAPH G_new {g value T}}는 False이고, 별도 ASK{GRAPH G_new {g value F}}는 True이다.

7절 코드로 동일 반례를 실제 RDFLib에서 실행하였다. RDFLib의 default_union 실험은 Jena를 직접 실행한 것이 아니며 Jena 설정에 관한 위 주장은 공식 문서 근거이다.

**실패 조건:** 그래프 명명 규칙이나 버전 ID가 존재해도 SPARQL endpoint의 기본 그래프 합집합 정책, FROM/FROM NAMED, query routing, reasoner의 입력 그래프 선택, 캐시 키를 명시하지 않으면 버전 누출이 가능하다. named graph는 인증·권한·정확성 경계라고 가정하지 않는다. query contract에는 dataset hash, registry graph, 승인된 graph IRI 집합, entailment regime, engine/version, union 설정을 고정하고 이를 교차 변경한 테스트를 둔다. 제안의 근거는 위 공식 문서이다.

### 3.2 상관 EXISTS와 OPTIONAL에서 이미 교차 구현 재현 불일치가 있다

[보고된 반대 증거] Daniel Hernández, Claudio Gutierrez, Renzo Angles(2018), The Problem of Correlation and Substitution in SPARQL — Extended Version, arXiv/CoRR 1801.04387, https://arxiv.org/abs/1801.04387 . 동 연구는 FILTER EXISTS 내부와 외부에서 같은 변수명이 등장하고 OPTIONAL 때문에 일부 바인딩이 없는 경우의 상관 치환 의미를 다룬다. 동 논문의 예시에서는 6명에 대한 이메일 데이터로 다음처럼 다른 결과를 보고한다(표의 ID는 그 논문의 사람 ID, 실제 개인 식별 정보가 아님).

| 엔진 버전(당시) | 반환 사람 ID | 결과 행 수 |
|---|---|---:|
| Fuseki 2.5.0 | 1, 3, 5 | 3 |
| Blazegraph 2.1.1 | 1, 3, 5 | 3 |
| Virtuoso 7.2.4.2 | 1, 3 | 2 |
| rdf4j 2.2.1 | 3, 5 | 2 |

출처: 위 논문 §1 및 §5.2, https://arxiv.org/abs/1801.04387 . 두 사람이 반환된 엔진끼리도 집합이 다르므로 행 개수만 비교하면 실패를 놓친다. 이 논문은 기술보고서이며 동료심사를 거친 출판 논문으로 표시하지 않는다. 특정 의미론이 현재 표준에서 채택되었는지와 현재 엔진 버전의 재현 여부는 별도 문제이다. 현재 SPARQL 1.2 문서의 EXISTS 평가 규정도 참조하되 과거 구현에 소급하지 않는다: https://www.w3.org/TR/sparql12-query/ . 2026년 현재 해당 네 엔진의 동일 fixture를 실행한 교차 검증값: not found.

일반 보고서 자체에서도 상관 EXISTS/NOT EXISTS를 썼다가 RDFLib 7.5.0에서 예상 활성 6개 중 4개만 반환한 뒤 집계 join으로 바꿨다고 기록했다(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/K101/webgpt.md). 그 실패는 원인 확정이 안 되었으므로 라이브러리 버그라고 단정할 수 없다. 그러나 query result set에 대한 회귀 테스트가 필요한 직접적인 프로젝트 기록이다.

[제안] 집계 기반 대안은 간단한 단일 gate에 대해 COUNT(DISTINCT value)=1 AND SAMPLE(value)=T를 사용할 수 있으나 입력의 권위·버전·시점·정정 규칙을 먼저 제한해야 한다. 서로 다른 결정, 두 gate, 폐기된 기록을 섞어 집계하면 모두 정상인 데이터도 U가 된다. 집계식 그 자체가 참·거짓의 신뢰성을 정하는 것은 아니다. 엔진별 fixture에서 빈 집합, 중복, unbound, 상충, 상관 EXISTS를 포함해 결과 IRI 전체 집합의 동등성을 확인한다. 위 2018년 논문 및 https://www.w3.org/TR/sparql11-query/ 에서 직접적인 문제와 구문 근거를 확인할 수 있다.

### 3.3 한정 관계의 존재를 원 관계의 진리로 잘못 투영한다

[확립] W3C RDF 1.1 Semantics는 triple의 reification이 그 triple 자체를 함의하지 않는다고 규정한다. 역방향 역시 성립하지 않는다. https://www.w3.org/TR/rdf11-mt/ . 이는 일반 보고서에서도 언급한 표준이지만 이번에는 실패 경계만 사용한다. R(e,s,p,o)라는 관계 기술과 T(s,p,o)라는 주장된 triple을 분리한다면 일반적으로 R ⊬ T이고 T ⊬ R이다. ⊬는 entailment가 성립하지 않음을 뜻한다.

[반례] 같은 (A, dependsOn, B)에 대한 두 statement resource가 각각 v1 gate=T, v2 gate=F를 붙인다. 검색의 편의를 위해 둘을 단순 (A, dependsOn, B)로만 투영하면 두 한정 관계의 구별 정보가 사라진다. source 문헌의 claim 기록을 만들고 동시에 asserted triple로 승격하는 파이프라인도 같은 오류를 낸다. RDF 1.2 Schema의 triple-term 기반 reification 설명 역시 표현된 명제를 자동 assertion으로 간주하지 않는다(공개 문서 https://www.w3.org/TR/rdf12-schema/ ; 최신 문서의 상태와 엔진 지원을 채택 시 다시 확인할 것).

실행용 materialized view가 필요할 수 있지만 (d,v,e) 범위, 시점, view 생성 규칙 버전, raw source hash와 판정 유형을 포함하여 재생성 가능한 캐시로 취급한다. 잠재 간선의 단순 투영은 별도 검색용으로만 허용한다. 실제 사용을 자동 추론할 수 있는지는 엔진 이벤트 스키마에 의존하므로 보편적 PROV→실행 검증 정리: not found.

### 3.4 과거 용어의 동일성 과잉 추론

[실증 연구] Harry Halpin, Patrick J. Hayes, James P. McCusker, Deborah L. McGuinness, Henry S. Thompson(2010), When owl:sameAs isn't the Same: An Analysis of Identity in Linked Data, ISWC 2010, pp. 305–320, https://hdl.handle.net/20.500.13015/4610 ; https://dspace.rpi.edu/items/9b1c4b6d-dacc-4c25-a040-da68c3d9b1c2 . 저자들은 웹의 동일성 연결 표본을 조사하고, 동일성의 의미가 실제 사용에서 과도하게 강해질 수 있음을 논의했다. Li Ding, Joshua Shinavier, Tim Finin, Deborah L. McGuinness(2010), owl:sameAs and Linked Data: An Empirical Study, Web Science Conference, https://ebiquity.umbc.edu/paper/html/id/473/owl-sameAs-and-Linked-Data-An-Empirical-Study 역시 단순 집계가 항상 적절한 것은 아니라고 지적한다. 이 두 연구의 표본 오류율을 이번에는 원 표에서 독립 확인하지 못해 수치: not found.

[반례] v1의 '승인'은 사람의 정비 승인, v2의 '승인'은 자동 안전 조건 통과라고 하자. 표면 철자나 번역어가 같아도 별개 업무 개념일 수 있다. 동일성 추론을 허용하면 v1 승인자의 기록이 v2 자동 승인 근거로 잘못 붙을 수 있다. 후보 검색에서 구 용어를 포함하는 행위와 논리적 동치 추론을 구분한다. source@version과 의미 변경 이력을 보관하고, oldTerm→newTerm은 관계 유형(동의어, 후속 용어, 의미 축소, 의미 확대, 불확정)을 구별한다. 어느 정도의 번역·구 용어 불일치가 해당 라이브러리에 존재하는지: not found. 실무 제안의 근거는 위 동일성 연구와 SKOS 표준 https://www.w3.org/TR/skos-reference/ 이다.

## 4. (b 추가) Open-world Unknown의 함정: 논리, 업무 상태, 실행 증거를 섞지 않는다

### 4.1 복합 gate에서 무조건 Unknown도 오류다

[제안/수학적 반례] 두 원자 p,q가 T,F,U(미확정)인 경우 강한 Kleene 방식의 3값 평가를 선택할 수 있다. 순서 F<U<T에서 conjunction=min, disjunction=max, negation은 T↔F, U→U로 정의한다. 모든 상태는 무차원 범주이다. 다음은 해당 규칙에서 직접 계산한 진리표이며 실제 엔진의 언어 명세와 다르면 그 언어의 계약을 우선한다. 공개 DMN FEEL 삼값 논리 시험의 존재는 DMN TCK https://dmn-tck.github.io/tck/tests.html 의 0106/0107 시험군에서 확인했다.

| p | q | p AND q | p OR q | NOT p |
|---|---|---|---|---|
| T | T | T | T | F |
| T | F | F | T | F |
| T | U | U | T | F |
| F | T | F | T | T |
| F | F | F | F | T |
| F | U | F | U | T |
| U | T | U | T | U |
| U | F | F | U | U |
| U | U | U | U | U |

따라서 허용식이 p OR q이고 p=T, q=미관측이면 확정 가능하다. 일반 보고서의 단일 gate 평가 결과가 항상 직접 기록된다는 가정이 무너지면 '기록이 없으니 Unknown'이라는 방식은 확인 가능한 활성을 놓친다. 반대로 승인 관련 조건에서 U를 임의로 F로 대체한 뒤 NOT을 취하면 U가 T로 바뀌어 위험한 허용 판정을 할 수 있다. 실제 업무 계약이 fail-closed라면 실행 차단 자체는 맞을 수 있지만 그때도 차단 이유가 F인지 관측 불능인지는 보존한다.

### 4.2 3값 논리와 가능한 모든 세계의 판단은 다르다

[수학적 반례] 원자 평가에서 U를 확정하지 못한 값이라고 두고 W를 결정 시점 정보 및 상관 제약을 만족하는 가능한 Boolean 할당의 집합이라 한다. W가 비어 있으면 Conflict를 별도로 반환한다. g가 모든 w∈W에서 T이면 확정 T, 모두 F이면 확정 F, 그 외에는 U이다. 즉 확정 T iff ∀w∈W,g(w)=1. 이 정의를 선택한 경우 p∨¬p는 가능한 두 세계에서 T이지만 위 3값의 조성적 방식에서는 U가 된다. p∧¬p도 가능한 세계에서는 F, 3값 조성 방식에서는 U이다. 따라서 단일 표준 데이터 타입 null이 곧 open-world unknown의 유일한 올바른 의미는 아니다.

또한 g=p XOR q이고 둘이 U일 때 (F,F)와 (T,T)만 평가하면 모두 F이다. 하지만 (T,F)에서는 T이다. 두 극단에서 같은 결과가 나왔다는 이유로 모든 중간 세계에서 동일하다고 단정할 수 없다. 이 반례는 본 보고서의 논리적 구성이지 특정 workflow의 구현 결함을 재현한 것이 아니다. 독립 변수의 단조 Boolean 함수에 대해서는 전부 F와 전부 T의 극단을 확인하는 접근이 성립하지만, 부정·XOR·상호 제약에서는 단조성 증명이 필요하다. 두 모델의 차이는 DMN의 삼값 시험 https://dmn-tck.github.io/tck/tests.html 및 OWA 표준 https://www.w3.org/TR/owl2-primer/ 와 별도로 설계한 계약이다.

[제안] gate formula hash, 원자별 evaluation 결과, evaluation status(평가됨/short-circuit로 미평가/기록 손실/대상 아님), evaluator semantics(version 및 truth table), final result를 저장한다. 기록이 없을 때 그 원자가 읽혔다고 생성하지 않는다. 조건의 전체 결과를 논리적으로 재구성하더라도 observed event가 아니라 derived judgment로 표시한다. 예를 들어 p OR q를 p=T에서 단축 평가했다면 q가 실제 읽혔다는 증거가 아니다. 가능한 세계 해석과 논리 재구성은 효율 및 업무 계약에 맞는 선택지이지 모든 시뮬레이션에 권장되는 하나의 표준은 아니다.

### 4.3 실제 실패 사례: Skipped, Omitted, Error, pending은 서로 다른 상태

[실무 사례] Argo Workflows Enhanced Depends 공식 설명 https://argoproj.github.io/argo-workflows/enhanced-depends-logic/ 에서는 when 조건 F에 의한 Skipped와 depends 조건 F에 의한 Omitted를 구분한다. 상태를 생략한 depends는 성공 이외에 Skipped와 Daemoned를 허용하는 호환 규칙을 갖는다. 따라서 간선에 merely dependsOn이라는 단순 라벨만 붙인 모델은 실행 허용 여부를 복원하지 못한다.

실제 사례:
- 2022년 #8654는 3.3.1 환경의 누락/skip된 선행 task 조건 문제를 제기했다. https://github.com/argoproj/argo-workflows/issues/8654
- 후속 #9153은 3.3.8에서 Omitted 조건 참조를 쓸 때 유효하지 않은 task result 오류가 발생했다는 재현 설정을 공개했다. https://github.com/argoproj/argo-workflows/issues/9153
- #9370은 Skipped는 기본 depends의 허용 집합에 포함되는데 Omitted는 포함되지 않아 후속 task 실행이 달라지는 비대칭을 지적했다. 이 요청은 unimplemented/stale로 닫힌 기록이며 문제 제기가 곧 수정이나 전 버전 버그 확정은 아니다. https://github.com/argoproj/argo-workflows/issues/9370
- 공식 업그레이드 설명은 v4.0.7/v3.7.16의 변경에서 skip/omit 작업의 output reference 처리 문제를 다룬다. 이전에는 단순 reference가 진행을 기다리거나 expression이 실패할 수 있었다. 이후 fallback/default 및 부재 처리 규칙을 설명한다. https://argo-workflows.readthedocs.io/en/latest/upgrading/

이 네 자료는 서로 독립적인 실험 표본 4개를 뜻하지 않는다. 동일 기능의 관련 이슈와 문서이다. 최신 구현의 모든 버전에서 해당 오류가 재현된다는 증거는 not found. 특히 공식 페이지의 버전별 출력 부재 규칙이 달라질 수 있으므로 읽어 온 문서의 최신 문구만 기준으로 과거 실행을 판정하지 않는다.

우리 판에 대응시키면 '승인 플래그 False로 정비 후보 제외', '선행 후보 생성 실패로 평가 안 됨', '비용 예산 초과로 실행 안 됨', '아직 평가 대기', '결과 기록 유실'을 모두 같은 False로 저장하면 어떤 레버를 바꿔야 하는지 잘못 도출할 수 있다. 제안: eligibility state, evaluation state, execution state, observation status를 각각 별개 필드로 두고 이들 조합의 금지·허용 규칙은 버전별로 정의한다.

## 5. (c) 외부 정량 반대 증거: 분모 및 전이 경계

### 5.1 보고된 수치

| 출처와 조건 | 반대 증거 및 수치 | 단위·분모·전이 한계 |
|---|---|---|
| Hernández, Gutierrez, Angles(2018), arXiv/CoRR https://arxiv.org/abs/1801.04387 | 4개 구버전 SPARQL 구현에서 3종류의 결과 집합, 결과 행 수 2–3 | 6명 합성 데이터 및 1개 제시 질의의 결과 행 수, 엔진 수 4. 오류 발생률의 모집단 추정이 아니다. |
| DMN TCK 공개 결과 https://dmn-tck.github.io/tck/ | jDMN 10.0.0 제출(2026-04-27) 성공 3391/3391; Trisotech 12.12.4 제출(2026-01-29) 3390/3391 성공, 1 missing; IBM BAMOE 9.5.0-ibm-0005 제출(2026-06-30) 3388/3391 성공, 3 failed | 분모는 해당 공개 페이지에 표시된 3391 테스트. 제출자/버전별 전체 적합성 결과이지 ternary gate만의 실패 건수도, 독립 검증의 현장 신뢰구간도 아니다. |
| Wadden, Lo, Kuehl, Cohan, Beltagy, Wang, Hajishirzi(2022), SciFact-Open, Findings of EMNLP https://aclanthology.org/2022.findings-emnlp.347/ ; https://aclanthology.org/2022.findings-emnlp.347.pdf | 약 500,000개 연구 초록 대상으로 확장 시 기존 시스템 F1 최소 15점 하락, 4개 시스템의 상위 후보를 풀링하여 심사 | F1 점수(0–100 스케일); 데이터/평가 구성의 변화 결과. K101의 예상 하락 폭이 아니다. |
| 같은 SciFact-Open, Table 4 및 §3.3 https://aclanthology.org/2022.findings-emnlp.347.pdf | 범위 불일치 91/206(44%); 일치 115, 근거가 더 구체적 53, 더 일반적 18, 인접 주제 20; 복수 근거가 있는 주장 중 상충 16/81(약 20%) | 전자는 심사한 claim–abstract evidence 사례 206건, 후자는 evidence pair가 2개 이상인 주장 81건. 모든 문헌·모든 주장의 비율이 아니다. |
| Hernández, Hogan, Riveros, Rojas, Zerega(2016), Querying Wikidata: Comparing SPARQL, Relational and Graph Databases, ISWC, pp. 88–103, §5 https://criveros.ing.uc.cl/papers/iswc16.pdf ; https://doi.org/10.1007/978-3-319-46547-0_10 | 단순 한정 관계 조회 31 패턴×300개=9300 인스턴스에서 PostgreSQL은 3 패턴을 제외하고 가장 빨랐다. 다른 다중 join 시험에서는 Virtuoso n-ary/named graph 방식이 timeout 0, PostgreSQL timeout 약 15–19%로 상대 순서가 역전됨 | 각 다중 join 유형 300 질의, timeout 60 s/query, 결과 상한 10000. 캐시 초기화 및 해당 DB·클라이언트·인덱스 구성. 60 s를 timeout의 평균 계산에 대입하여 평균은 하한이다. K101의 성능이나 현재 DB 순위를 추정할 수 없다. |
| Suriadi et al.(2017), Information Systems https://doi.org/10.1016/j.is.2016.07.011 | 로그 불완전성 패턴 분류 및 사례 연구 | 우리 실행 gate 관측률, false negative, 계측 비용 수치: not found. |
| Buckley, Voorhees(2004), SIGIR https://www.nist.gov/publications/retrieval-evaluation-incomplete-information | 관련성 판단의 심한 불완전성에서 기존 평가 지표가 견고하지 않음 | 논문 원문 실험의 세부 수치 재현은 이번 범위 밖. K101 qrels에 대한 예상 순위 역전률: not found. |

위 수치는 각 원 연구의 분모 및 환경을 벗어나서는 적용하지 않는다. Wikidata 비교의 원문 실험 자료 식별자 https://doi.org/10.6084/m9.figshare.3219217 ; 2015년 표현 방식 비교 연구는 Hernández, Hogan, Krötzsch(2015), Reifying RDF: What Works Well With Wikidata?, SSWS 2015, pp.32–47, https://fis.tu-dresden.de/portal/en/publications/reifying-rdf-what-works-well-with-wikidata%280c717802-8f94-4e0e-bec5-cf28c25654d2%29.html 이며 4개 표현 방식과 5개 SPARQL 구현을 비교하였다. 이번에는 2015 연구의 결과 수치 원 표를 확인하지 않아 개별 latency 등은 not found. 이 연구들은 그래프 저장과 한정 정보 표현의 비용을 실제 workload로 비교할 근거이나 제조 gate 정확도의 수치 근거가 아니다.

### 5.2 전체 계측이 아니라 샘플링한 실행의 관측 편향

[확립/실무] OpenTelemetry 문서는 sampling을 명시적으로 설명한다. trace ID를 이용한 일관 확률 sampling은 일정 비율의 trace를 선택하는 방식이고, tail sampling은 오류·지연·속성 등에 따라 선택할 수 있다. https://opentelemetry.io/docs/concepts/sampling/ . trace가 일부 또는 모두 유실되는 이유는 같은 프로젝트의 trace data model https://opentelemetry.io/docs/specs/otel/trace/data-model/ 에 나온다.

[직접 유도] 후보 의존성 쌍의 실제 활성 비율을 p=P(A=1), 활성일 때 관측 기록이 생존할 확률을 q1=P(M=1|A=1), 비활성일 때 q0=P(M=1|A=0)라고 둔다. A는 실제 활성 지시변수, M은 관측 여부 지시변수, 모든 확률은 무차원이고 관측 단위는 결정·간선 쌍이다.

P(A=1|M=1) = p q1 / [p q1+(1−p)q0]    (분모가 양수일 때)

q1=q0인 경우 관측 자료의 활성 비율이 전체 활성 비율 p와 같다. 다를 경우 전체 자료의 비율과 관측 자료의 비율은 달라진다. 예컨대 p=0.5, q1=0.9, q0=0.1이면 관측 자료에서는 0.9가 된다. 이 수치는 합성 계산 예제이고 실측값이 아니다. 의도적으로 실패 trace나 비용이 큰 실행을 보존하는 sampling이라면 편향의 가능성을 검토해야 한다. 사라진 기록을 미실행으로 세면 R이 올라가는 것이 아니라 정답 자체가 바뀐다.

실제 프로젝트의 q1/q0, 간선별 관측 확률, 누락의 원인별 분포: not found. 이를 역확률 가중치로 교정할 수 있는지 여부는 관측 확률과 표본추출 설계가 알려져야 한다. 본 보고서에서는 수치 보정을 시행하지 않는다. 계측 시 시작/종료 watermark, sequence gap, exporter drop count, run 종료 상태, 해당 종류 사건의 독립 예상 건수 및 raw hash를 보관하는 것을 제안한다.

### 5.3 평가 지표가 만들어 내는 가짜 성공

[정의] G_A를 독립 심사로 확인된 활성 간선 쌍 집합, G_F를 확인된 비활성 쌍, G_U를 심사 결과 미확정인 쌍, G_J를 미심사 쌍이라 한다. P_A는 방법이 확정 활성으로 반환한 집합이다. 엄격한 확인-활성 조회에서 G_U는 FP로 기록할 수 있지만 이는 물리적으로 거짓이라는 진술은 아니다. G_J는 별도 미심사로 보고하며 자동 FP 처리할 때의 민감도도 별도 계산한다.

TP=|P_A∩G_A|, FP=|P_A∖G_A|, FN=|G_A∖P_A| (모든 후보가 심사된 경우).

Precision=TP/(TP+FP), Recall=TP/(TP+FN), F1=2TP/(2TP+FP+FN).

모든 항은 고유 결정·간선 쌍의 수이며 비율은 0–1, ×100은 %이다. 분모 0인 질의는 NA 및 빈 답변 건수로 따로 보고한다. 정의 근거: Manning, Raghavan, Schütze(2008), Introduction to Information Retrieval, https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html .

[직접 유도] 모든 G_U에 숨은 실제 상태 T/F가 있고 다른 후보의 실제 상태는 확인되었다고 하자. a=|G_A|, b=|G_U|, k=|P_A∩G_A|, m=|P_A∩G_U|, n=|P_A|, n>0, a>0이라 한다. 미확정 쌍의 숨은 진리를 제약할 추가 정보가 없다면 실제 활성 기준 precision은 k/n에서 (k+m)/n까지 가능하다. 실제 활성 기준 recall의 하한은 k/(a+b−m), 상한은 (k+m)/(a+m)이다. 이는 예측에 포함된 unknown을 전부 F 또는 T, 포함되지 않은 unknown을 각각 T 또는 F로 배치해 직접 구한 경계이다. 가능한 진리 조합이 서로 제약되어 있다면 이 경계는 보수적일 수 있다. 미심사 G_J는 이 식에서 제외했다. 실제 누락이 a 자체의 산출에 영향을 주었다면 이 경계도 정답 보증이 아니다.

극단적으로 P_A가 확인된 쉬운 간선만 포함하면 P=1이어도 R은 감소한다. 따라서 precision과 함께 recall, Unknown 반환 비율, 명시적 F를 U로 바꾼 비율, query별 미심사율, 실제 사용 계측 coverage 및 중요도별 FN을 보고한다. micro 평균이 빈번한 시나리오에 지배되는지 scenario/run별 macro를 확인한다. 수식 및 지표 결합은 본 보고서 제안이다.

## 6. (d) 공개 validation material: 실행 재현과 질의 정답을 혼동하지 말 것

기존 일반 보고서가 W3C SPARQL/CWL 테스트와 Wikidata/FEVER/SciFact를 다뤘으므로 다른 자료를 우선한다. 다음은 실제로 접근한 자료 및 한계이다.

| 공개 자료 | 확인 가능한 입력·기대·반례 | 접근 조건·제한 |
|---|---|---|
| DMN TCK 0106-feel-ternary-logic-test-01, 0107-feel-ternary-logic-not-test-01, 0032-conditionals-test-01, https://dmn-tck.github.io/tck/tests.html ; https://github.com/dmn-tck/tck | 0106에 T/F/null의 9가지 조합, 0107에 3가지 부정 입력, 0032에 true/false/null 분기가 목록에 있다. 공개 결과 https://dmn-tck.github.io/tck/ | 공개 테스트·결과, 저장소에 LICENSE-ASL-2.0.txt 파일이 보이지만 원문 직접 열기 실패; 정확한 배포 조건 원문은 not found. 테스트 입력의 null은 감사 로그 미관측과 동일하지 않다. 개별 XML 기대값 재실행하지 않음. |
| Argo 공식 예제 https://github.com/argoproj/argo-workflows/blob/main/examples/dag-enhanced-depends.yaml ; https://argoproj.github.io/argo-workflows/enhanced-depends-logic/ | A/B 성공, C 실패를 구성하여 성공/실패 조합의 실행/미실행을 예시한다. #9153의 구버전 실패 재현 설정은 skip/omit 구별용 음성 fixture https://github.com/argoproj/argo-workflows/issues/9153 | 프로젝트 코드 Apache-2.0 https://github.com/argoproj/argo-workflows/blob/main/LICENSE ; 실행에는 해당 workflow 환경 및 컨테이너 이미지 필요. issue 본문은 보고된 실패이지 본 연구가 재실행한 공식 통과 결과가 아니다. |
| Hernández et al. 2018 §1, §5 https://arxiv.org/abs/1801.04387 | 동일 쿼리/6행 예제와 엔진별 상이한 출력이 명시됨. 최신 구현 간 동등성을 검증하는 음성 회귀 입력으로 사용 | 공개 기술보고서. 원문에 실린 모든 테스트 파일의 패키지 라이선스와 현재 버전 실행 결과 not found. |
| Wikidata DB 비교 artifact https://doi.org/10.6084/m9.figshare.3219217 ; 원 논문 https://criveros.ing.uc.cl/papers/iswc16.pdf | 서로 다른 물리 데이터 표현과 여러 질의 패턴의 성능 비교 선례 | 공개 논문과 artifact 식별자 확인, 전체 artifact 다운로드 및 파일별 라이선스 검증은 못함. 제조 gate 정답 없음. |
| SciFact-Open https://github.com/dwadden/scifact-open ; https://aclanthology.org/2022.findings-emnlp.347/ | claim–abstract evidence pooling, 상충 및 범위 불일치 검토의 선례 | 공개 프로젝트/논문, 데이터·코드·원문별 상세 이용조건 not found. 링크 제공에 그치고 자료 재배포 전 확인. 한·영 제조 원시 실행 사실 또는 SPARQL gate 정답 없음. |

**질문이 요구한 단일 공개 독립 자료**: gate enabled/disabled/unobserved, versioned decision, 실제 사용, query–document/claim–evidence의 독립 gold, 그리고 active-dependency 질의 입력·기대 결과를 모두 같은 제조 도메인에서 제공하는 자료는 not found.

공개 테스트의 의미를 다음처럼 제한하여 파생 fixture를 만들 수 있다. 이 표는 신규 제안이며 공개 자료에 동일 형태의 RDF fixture가 이미 존재한다는 뜻이 아니다.

| 자체 파생 사례 | oracle 작성 방법 | 기대 결과 |
|---|---|---|
| enabled | Argo/DMN 조건을 정해 실행 및 결과 확인 | Active=T, usage는 독립 실행 기록으로 판정 |
| disabled | 조건 F 및 명시적 skip/omit 기록 확인 | Active=F, 실제 NotUsed는 해당 작업의 명시적 종료 증거가 있을 때 |
| unobserved | 같은 실행의 결과를 봉인한 뒤 감사 projection에서 gate 사건만 제거 | 감사 Unknown, 실제 gate oracle은 별도 봉인 유지 |
| short-circuit | p=T, q 미평가인 p OR q | 논리적으로 활성 T, q 사용은 미평가/미관측 구분 |
| conflict | 권위가 동일한 T/F 기록 주입 | Conflict/Unknown, 원본 두 기록 유지 |
| late | available_at>cutoff인 T 기록 주입 | 결정 당시 확정 활성 아님 |
| version leak | 과거 graph T와 현재 F, union 설정 변경 | 현재 버전 F, 다른 graph가 정답을 바꾸지 않음 |
| policy violation | gate F인데 독립 actual-use 사건 존재 | Active=F 및 Used=T를 동시에 표시, 오류 조사 대상 |

실제 Argo/DMN을 실행하여 oracle을 독립적으로 얻는 단계는 이번 연구에서는 미실행이다. 7절은 별도 자체 작성 합성 fixture로 결과를 실제 계산했으며 위 공개 테스트의 독립 oracle을 대체하지 않는다.

## 7. (e) 재현 가능한 실패 실험 — 개발 100%가 보류에서 붕괴

### 7.1 비교 설계, 입력과 손실 시나리오

[자체 실험] Python 및 RDFLib 7.5.0 사용. 결정 9개, 각각 unconditional base와 conditional 2간선, 고유 후보 쌍 18개. 개발 3결정(6쌍), 보류 역할 6결정(12쌍)으로 분리하였다. 진짜 독립 blind test가 아닌, 반례를 만들기 위해 작성자가 알고 설계한 보류 사례임을 명시한다. 모든 결정 cutoff=10 tick, 관측 at은 단순화한 가용 tick이다. v1 및 v2의 간선 IRI를 구분하고 명시적 catalog와 관측 graph로 scope를 제한한다.

- B0 static: 해당 정책의 모든 잠재 간선 반환.
- Bn naive: base와 T 기록이 존재하는 간선을 반환(버전·시점·충돌 검사를 생략).
- Bq qualified: 명시적 named graph, 버전, 시점, 한정 평가, 중복 제거 및 충돌 처리로 활성 반환. 원시→RDF 변환에서 정보가 일부 빠진 상황이다.
- Bf flat-projected: Bq와 정확히 같은 관측 projection을 Python 평면 레코드로 검사한다. 이 비교는 표현 형태의 효과를 구분한다.
- Br flat-raw: 원시 기록 및 h_or의 원자 관측을 직접 검사한다. 두 개 사례에서 projection이 정보 손실을 일으켰는지 확인하는 더 강한 end-to-end 비교군이다. Bq와 정보량이 다르므로 이것만으로 RDF 표현의 본질적 열세를 결론 내리지 않는다.
- Bc qualified-complete: 원시 기록을 손실 없이 표현하고, h_or의 결정 시점 원자 기록에서 gate 최종 상태를 파생해 추가한 양성 대조군. 파생 사실을 실제 관측 사건으로 승격해서는 안 된다. 이 예제는 정확도에만 초점을 두고 실제 운영의 provenance 필드는 생략한다.

| 결정 | 정책 | 원시 평가(v,t,val) 또는 원자 | graph projection | conditional 독립 입력 기반 수동 gold |
|---|---|---|---|---|
| on | v1 | (v1,9,T) | 동일 | T |
| off | v1 | (v1,9,F) | 동일 | F |
| missing | v1 | 없음 | 없음 | U |
| h_or | v2 | p=T, q=U; p OR q | 최종 평가 없음 | T |
| h_drop | v2 | (v2,9,T) | 변환 중 누락 | T |
| h_late | v2 | (v2,11,T) | 동일 | U |
| h_old | v2 | (v2,9,F),(v1,8,T) | 동일 | F |
| h_conf | v2 | (v2,9,T),(v2,9,F) | 동일 | U |
| h_repeat | v2 | (v2,9,T) 두 건 | 동일 | T |

base는 전 결정에서 활성이다. gold는 작성자가 수동으로 결정한 값이며 독립 심사자에 의한 gold는 아니다. h_or에서 q가 미관측이어도 OR가 T인 것은 4.1의 선택한 진리표를 따른다. h_drop은 실행 전체에서 원시 데이터가 없다는 가정이 아니라 데이터 변환에서 일부 사라졌다는 반례이다. 평가 목표는 raw 기준 당시 확인 가능한 활성이지 손실된 graph 자체의 자기 일치가 아니다. graph 자체로만 정답을 생성했다면 h_drop과 h_or를 U라고 판정하여 재현율 100%처럼 보일 수 있다.

### 7.2 재현용 코드 전체

설치: python -m pip install rdflib==7.5.0 . 아래 파일을 k101_critic.py로 저장하고 python k101_critic.py 실행. 원 라이브러리: https://rdflib.readthedocs.io/ . SPARQL 구문 근거: https://www.w3.org/TR/sparql11-query/ . 본 코드는 보고서 작성자가 새로 작성한 fixture이며 외부 benchmark를 복제하지 않았다. 실제 실행한 코드와 아래 코드는 동일하다.

    from rdflib import Dataset, Namespace, Literal
    import rdflib
    N=Namespace('urn:k101crit:')
    # decision: (version, raw evaluations (version,time,value), projected evaluations, gold)
    rows={
     'on': ('v1',[('v1',9,'T')],[('v1',9,'T')],'T'),
     'off': ('v1',[('v1',9,'F')],[('v1',9,'F')],'F'),
     'missing': ('v1',[],[],'U'),
     'h_or': ('v2',[],[],'T'), # raw atom p=T, q=unobserved; p OR q
     'h_drop': ('v2',[('v2',9,'T')],[],'T'),
     'h_late': ('v2',[('v2',11,'T')],[('v2',11,'T')],'U'),
     'h_old': ('v2',[('v2',9,'F'),('v1',8,'T')],[('v2',9,'F'),('v1',8,'T')],'F'),
     'h_conf': ('v2',[('v2',9,'T'),('v2',9,'F')],[('v2',9,'T'),('v2',9,'F')],'U'),
     'h_repeat': ('v2',[('v2',9,'T')]*2,[('v2',9,'T')]*2,'T'),
    }
    atoms={'h_or':('T','U')}
    def status(v, events):
        s={x for ver,t,x in events if ver==v and t<=10}
        return next(iter(s)) if len(s)==1 else 'U'
    def direct(d):
        v,raw,_,_=rows[d]
        if d in atoms and not raw:
            p,q=atoms[d]
            return 'T' if 'T' in (p,q) else 'F' if p==q=='F' else 'U'
        return status(v,raw)
    def graph(complete=False):
        ds=Dataset(default_union=False)
        c=ds.graph(N.catalog)
        for v in ['v1','v2']:
            for e in ['base','conditional']:
                ds.graph(N[v]).add((N[v+'_'+e],N.gate,N[e]))
        for d,(v,raw,projected,_) in rows.items():
            c.add((N[d],N.version,N[v])); c.add((N[d],N.cutoff,Literal(10)))
            c.add((N[d],N.observations,N['obs_'+d]))
            if complete:
                projected=raw if d not in atoms else [(v,9,direct(d))]
            for i,(ver,t,x) in enumerate(projected):
                g=ds.graph(N['obs_'+d]); ev=N[d+'_event'+str(i)]
                for p,o in [('decision',N[d]),('version',N[ver]),('gate',N.conditional),('at',Literal(t)),('value',N[x])]:
                    g.add((ev,N[p],o))
        return ds
    prefix='PREFIX : <urn:k101crit:>\n'
    head='''GRAPH :catalog { ?d :version ?v; :cutoff ?cut; :observations ?og . }
    GRAPH ?v { ?edge :gate ?gate . }'''
    def query(ds, q):
        return {(str(d).split(':')[-1],str(e).split(':')[-1]) for d,e in ds.query(prefix+q)}
    base='SELECT DISTINCT ?d ?edge WHERE { '+head+' FILTER(?gate=:base) }'
    static='SELECT DISTINCT ?d ?edge WHERE { '+head+' }'
    naive='SELECT DISTINCT ?d ?edge WHERE { '+head+''' FILTER(?gate=:conditional)
    GRAPH ?og { ?ev :decision ?d; :gate ?gate; :value :T . } }'''
    qualified='SELECT ?d ?edge WHERE { '+head+''' FILTER(?gate=:conditional)
    GRAPH ?og { ?ev :decision ?d; :version ?v; :gate ?gate; :at ?t; :value ?val . }
    FILTER(?t<=?cut) } GROUP BY ?d ?edge HAVING(COUNT(DISTINCT ?val)=1 && SAMPLE(?val)=:T)'''
    def flat(which):
        return {(d,v+'_'+e) for d,(v,raw,proj,gold) in rows.items() for e in ['base','conditional'] if e=='base' or (gold if which=='gold' else direct(d) if which=='raw' else status(v,proj))=='T'}
    ds=graph(); full=graph(True)
    methods={'static':query(ds,static),'naive':query(ds,base)|query(ds,naive),'qualified':query(ds,base)|query(ds,qualified),'flat-projected':flat('projected'),'flat-raw':flat('raw'),'qualified-complete':query(full,base)|query(full,qualified)}
    gold=flat('gold')
    assert methods['qualified']==methods['flat-projected']
    assert methods['qualified-complete']==methods['flat-raw']==gold
    print('RDFLib',rdflib.__version__)
    for part,ids in [('dev',[d for d in rows if not d.startswith('h_')]),('hold',[d for d in rows if d.startswith('h_')]),('all',list(rows))]:
        g={x for x in gold if x[0] in ids}
        for name,s in methods.items():
            p={x for x in s if x[0] in ids}; tp,fp,fn=len(p&g),len(p-g),len(g-p)
            print(part,name,tp,fp,fn,round(tp/(tp+fp),4),round(tp/(tp+fn),4),round(2*tp/(2*tp+fp+fn),4))
    print('lost',sorted(gold-methods['qualified']))
    # graph scope counterexample: same IRI, incompatible facts in two contexts
    z=Dataset(default_union=False); z.graph(N.old).add((N.g,N.value,N.T));z.graph(N.new).add((N.g,N.value,N.F))
    for mode in (False,True):
        z.default_union=mode
        print('union',mode, bool(z.query(prefix+'ASK { :g :value :T }').askAnswer),bool(z.query(prefix+'ASK { GRAPH :new { :g :value :T } }').askAnswer))

코드 제한: ID 축약은 예제 namespace가 고정되어 있을 때만 안전하다. 운영에서는 전체 IRI 비교를 사용한다. h_repeat의 동일 값 두 이벤트는 중복의 효과를 검사하지만 원시 시스템의 event UUID 중복을 검증하지는 않는다. h_conf는 정정 기록이 없는 동일 권위 충돌이라는 가정이다. 실제로 승계된 정정이라면 effective revision을 선별한 뒤 계산해야 한다. 코드가 관측 사용/PROV 사실 조회, 복잡한 gate parser, 물리 인과성, 권한 통제, 독립 qrels/claim evidence retrieval을 직접 실행하지는 않는다.

### 7.3 실행 결과 — 반례 및 무효화

실제 실행 환경에서 RDFLib 7.5.0 확인. 두 집합 동등성 assertion 통과. TP/FP/FN은 고유 결정×간선 쌍 수, P/R/F1은 분율이다. 표에 없는 수치는 추정하지 않았다.

| 분할 | 방법 | TP | FP | FN | P | R | F1 |
|---|---|---:|---:|---:|---:|---:|---:|
| 개발 | B0 static | 4 | 2 | 0 | .6667 | 1 | .8000 |
| 개발 | Bn naive | 4 | 0 | 0 | 1 | 1 | 1 |
| 개발 | Bq qualified | 4 | 0 | 0 | 1 | 1 | 1 |
| 개발 | Bf flat-projected | 4 | 0 | 0 | 1 | 1 | 1 |
| 개발 | Br flat-raw | 4 | 0 | 0 | 1 | 1 | 1 |
| 개발 | Bc qualified-complete | 4 | 0 | 0 | 1 | 1 | 1 |
| 보류 | B0 static | 9 | 3 | 0 | .7500 | 1 | .8571 |
| 보류 | Bn naive | 7 | 3 | 2 | .7000 | .7778 | .7368 |
| 보류 | Bq qualified | 7 | 0 | 2 | 1 | .7778 | .8750 |
| 보류 | Bf flat-projected | 7 | 0 | 2 | 1 | .7778 | .8750 |
| 보류 | Br flat-raw | 9 | 0 | 0 | 1 | 1 | 1 |
| 보류 | Bc qualified-complete | 9 | 0 | 0 | 1 | 1 | 1 |
| 전체 micro | B0 static | 13 | 5 | 0 | .7222 | 1 | .8387 |
| 전체 micro | Bn naive | 11 | 3 | 2 | .7857 | .8462 | .8148 |
| 전체 micro | Bq qualified | 11 | 0 | 2 | 1 | .8462 | .9167 |
| 전체 micro | Bf flat-projected | 11 | 0 | 2 | 1 | .8462 | .9167 |
| 전체 micro | Br flat-raw | 13 | 0 | 0 | 1 | 1 | 1 |
| 전체 micro | Bc qualified-complete | 13 | 0 | 0 | 1 | 1 | 1 |

실제 stdout의 나머지 핵심 결과:

    lost [('h_drop', 'v2_conditional'), ('h_or', 'v2_conditional')]
    union False False False
    union True True False

union의 첫 값은 default_union 설정, 두 번째는 기본 그래프 ASK의 T 조회 결과, 세 번째는 명시 :new GRAPH ASK의 T 조회 결과이다. 기본 union을 켜자 동일 ASK의 답이 False→True로 변하였지만 명시한 현재 그래프 질의는 False로 유지되었다.

보류 재현율 저하는 2/9=22.22 percentage points이다. 분모 9에는 항상 활성 base가 6개 들어 있다. conditional만 평가하면 Bq는 1/3=33.33% 재현율, Br/Bc는 3/3=100%이다. 따라서 전체 micro만 보면 핵심 기능 실패를 작게 보이게 만들 수 있다. conditional의 gold T 3개는 h_or, h_drop, h_repeat이며 Bq는 h_repeat만 맞혔다. 이 산술 결과는 위 입력에서 직접 유도한 것이지 실제 시스템 측정값이 아니다.

해석:
1. Bq가 B0보다 FP는 줄였지만 FN이 증가한다. 중요 활성 간선을 놓치는 것이 더 위험한 질의에서는 B0의 높은 recall 또는 후보 검색 용도가 더 유리할 수 있다. B0는 확정 답변으로 쓰면 부적절하다.
2. Bq와 Bf의 결과 집합은 일치했다. 동일한 정보로 비교했을 때 한정 RDF 표현 자체의 검색 정확도 순이익이 0인 null result이다. 성능이나 유지비의 순이익이 0이라는 뜻은 아니다.
3. Bq와 Br의 차이는 정보 보존 및 gate 계산의 차이이다. Bc가 Br의 100%를 회복했다는 것은 복구 가능성을 보여주는 양성 대조이며, 독립 구현 검증이 아니고 Bc는 direct 함수를 이용하므로 Br과 독립적인 증명이 아니다.
4. 실제 제조 로그, 별도 심사, 현재 Fuseki/Neo4j/SQL 엔진 교차 시험, latency 및 계측 비용 추정은 not found. 이 합성 성능의 신뢰구간을 생산 환경에 외삽하지 않는다.

## 8. (a–e 연결) 문헌·주장 검색의 음성 대조: 관련 있다고 증명한 것은 아니다

### 8.1 범위 불일치 및 상충 근거의 실제 실증

[보고된 결과] Wadden et al.(2022, Findings of EMNLP), SciFact-Open, https://aclanthology.org/2022.findings-emnlp.347/ ; https://aclanthology.org/2022.findings-emnlp.347.pdf . 5절의 범위 불일치 및 상충 수치는 이 연구에서 얻은 것이다. 핵심 문제는 특정 하위 조건에만 해당하는 근거를 포괄적 주장 전체의 지지로 취급하는 것이다. 동일 주장의 지지/반박 초록이 함께 존재할 수 있다. 작은 후보 corpus에서 훈련·평가한 시스템의 성능이 open-domain에서도 유지된다는 보장은 없다.

[우리 사례 반례] claim C가 '모든 시나리오에서 조건부 의존성 방식이 정적 방식보다 정확하다'라고 주장하고, 증거 s가 'v1의 승인 참/거짓/누락 3개 개발 결정에서 확인 활성 precision 개선'만 측정했다면 s는 C의 적용 범위 전부를 검증하지 않는다. 적용 범위를 S_C, 근거의 관측 범위를 S_s로 두고 S_s⊂S_C라 하자. 동일한 평가량과 정의가 있는 경우 S_s에서 참이더라도 S_C∖S_s에서 참이라는 결론은 나오지 않는다. 주장에 보편 양화가 있다면 한 반례만으로 반증될 수 있지만, 평균 개선 주장에는 표본 대표성·가중치가 필요하다. 이는 논리적 반례이며 우리 프로젝트의 실제 효과 측정은 아니다.

제안하는 claim evidence edge 판정:
- supports-within-scope, refutes-within-scope, scope-mismatch, insufficient, irrelevant, unjudged를 분리한다. 서로 다른 범위에 대한 support/refute를 무조건 상충이라고 처리하지 않는다.
- Claim의 주장 대상·버전·조건·단위·분모·효과 지표와 Evidence의 동일 필드를 비교한다. 원문 링크만 있으면 source-linked는 맞지만 support가 맞는지는 미판정 상태이다.
- 연구 보고서 번역/요약/재인용은 source lineage를 따라 같은 원 측정의 증거군으로 묶는다. 원 논문 한 편을 여러 보고서에서 인용한 것은 독립 재현 횟수가 늘어난 것이 아니다.
- 한·영 검색에서 번역 동등성과 과거 표제어 유사성은 독립적으로 심사한다. 옛 용어가 의미가 변했다면 동등성을 적용하지 않는 음성 쌍을 포함한다. 관련 근거: Halpin et al. 2010 https://hdl.handle.net/20.500.13015/4610 ; Wadden et al. 2022 https://aclanthology.org/2022.findings-emnlp.347/ .

### 8.2 불완전 qrels가 방법의 우위를 왜곡하는 반례

[확립된 해당 연구 결과] Chris Buckley, Ellen M. Voorhees(2004), Retrieval Evaluation with Incomplete Information, ACM SIGIR 2004, https://www.nist.gov/publications/retrieval-evaluation-incomplete-information . 저자들은 관련성 판정이 크게 불완전할 경우 기존 평가 방법이 강건하지 않음을 보고했다. 본 연구에서 새로운 지표 bpref의 수식을 그대로 평가하지는 않았으므로 보고된 효과 크기나 K101 적합성은 not found.

[직접 유도] 2개 보고서가 관련이 있다고 이미 판정되고, 후보 A는 그 2개만, 후보 B는 그중 1개와 미심사 문서 2개를 반환한다고 하자. 미심사를 오답으로 취급하면 P_A=2/2=1, P_B=1/3이다. 뒤의 두 문서가 모두 실제 관련이라 판정되면 전체 gold=4개, P_B=3/3=1이고 R_B=3/4, R_A=2/4가 된다. 일부만 심사한 초기 qrels가 후보 B의 발견 능력을 심하게 과소평가할 수 있다. 이 수치는 본 보고서의 합성 반례로 외부 연구 결과가 아니다.

우리 사례에서는 다음을 별도 gold로 동결한다.
- query–document: 질의 원문/언어/버전 및 독립 심사 relevance, 문서 ID@version, 원 출처군.
- claim–evidence: claim ID@version, evidence span 또는 필요한 evidence set, 조건과 분모, 지지/반박/불충분 및 범위 관계, 독립 심사자.
- active–dependency: run/decision/version/edge, 당시 정보와 raw 로그 및 applicability oracle.
- observed-use: 실제 사건 ID와 재생 증거, 로그 완전성 계약.

같은 문서가 관련성 판단에는 양성이지만 주장 근거에는 음성인 사례를 의도적으로 포함한다. 언어, 버전, 시나리오, 주장 범위별 macro 및 micro를 따로 보고, 미심사 후보를 선별적으로 재심사한 뒤 민감도 분석을 한다. 양쪽 방법의 상위 후보뿐 아니라 독립 검색/무작위 후보도 심사 풀에 포함하는 설계를 권고한다. 근거: 위 NIST 연구 및 SciFact-Open의 pooling 한계 https://aclanthology.org/2022.findings-emnlp.347/ . 우리 연구 라이브러리에 대한 독립 이중언어 qrels와 claim–evidence 정답 공개 자료 및 성능: not found.

## 9. 실제 도입에 앞서 등록할 반증 계약

[제안] 채택 질문은 '그래프가 표현 가능한가'가 아니라 '동일한 관측 정보와 동일한 의미 계약에서 현재 방법보다 결정적으로 오류를 줄이는가'이다. 다음은 본 보고서가 제안하는 별도 검증 절차이며 아직 완료된 현장 실험이 아니다.

1. baseline을 고정한다. 현재 제품 구현, 정적 후보 그래프, 원시 event table에 대한 직접 조회, 동일 의미론을 구현한 평면 SQL/코드 방법을 비교군으로 둔다. 강한 baseline을 이기지 못하면 RDF 형식 자체의 개선 주장을 기각한다.
2. 동일 원시 자료의 완전한 보존 팔과 의도적 손실 팔을 구별한다. 전자는 같은 정보의 표현/질의 차이, 후자는 전체 pipeline의 변환 견고성 시험이다. 실제 logging 실패율을 모르므로 인위적 누락률의 최적 범위: not found. 임의 수치를 채택 기준으로 권장하지 않는다.
3. 보류 case를 policy family/run/source family로 그룹화한다. 같은 raw 로그의 번역, 같은 논문을 인용한 여러 보고서, 같은 simulation replay의 여러 view를 train/test 양쪽에 나누지 않는다. 독립 심사자는 시스템의 답변을 보지 않고 원시 로그·실행 규칙·원 논문을 사용한다. 불일치는 별도 심사하고 미확정 라벨을 유지한다.
4. 조건식의 NOT/AND/OR/동률, 단위 변경, 복합 조건, 단축 평가, late data, duplicate, conflict, version leakage, 그래프 합집합 모드, 계측 손실, 미실행/정책 위반을 음성 대조군에 둔다. 위 SPARQL 및 workflow 사례를 사용하되 엔진별 fixture 결과를 실제로 다시 검증한다.
5. actual-use의 gold는 동일 그래프에서 파생하지 않고 엔진의 독립 원시 기록, 직접 instrumentation 또는 검증된 재생 trace로 작성한다. 계측 로그 자체가 불완전하면 정답 Unknown을 반환해야 한다. 판정자는 후향적 재구성과 당시 관측을 구분한다.
6. 쌍별 차이를 계산한다. ΔP=P_new−P_base, ΔR=R_new−R_base, ΔF1=F1_new−F1_base. 단위는 무차원 또는 ×100 percentage point. 독립 단위를 run/policy/source family로 정의하고 이 단위에서 짝 비교의 신뢰구간을 사전 계획한다. 한 run의 수천 개 간선을 독립 실험 수로 취급하지 않는다. 대상 데이터에서의 적정 표본 수와 오차 마진: not found.
7. cost 측정: wall-clock ms/query, timeout 수/전체 query 수, peak MiB/process, 저장 byte/decision, 원시 기록 byte/event, instrumentation의 ms/decision. 조회 결과가 시간 초과이면 빈 집합이나 비활성으로 변환하지 않는다. percentile 및 캐시 모드, engine 버전, 하드웨어 및 query pattern별로 보고한다. Wikidata DB 비교의 workload별 역전 근거 https://criveros.ing.uc.cl/papers/iswc16.pdf 를 적용하되 수치를 이식하지 않는다.

구체적인 반증 조건:

| 검증 대상 | 실패로 판정할 관측 |
|---|---|
| scope 안전성 | 다른 정책·run·미래 기록 또는 승인되지 않은 named graph를 추가하자 현재 활성 답이 바뀜 |
| 관측 사실 | 명시적 skip 없이 로그 부재를 NotUsed로 단정; gate F인 실제 사용을 삭제; 파생 기록을 원시 관측으로 위장 |
| gate 논리 | p=T, q=U인 OR를 U로 반환하여 계약상 확정 활성 FN을 만듦; 또는 U를 F로 강제해 NOT(U)를 T로 반환 |
| 정보 보존 | raw에서 확인 가능한 gate/조건을 RDF projection이 유실하여 B_raw보다 recall이 낮아짐 |
| 그래프 방법 고유 효능 | B_flat과 동일한 정보로 평가할 때 동일 P/R 및 오류 유형을 보이면서 사전 정한 운영 비용을 초과함 |
| 문헌 근거 검증 | 관련 문헌이지만 범위가 다른 근거를 universal claim의 직접 지지로 잘못 채택; 상충 증거 미노출 |
| 독립 검증 | 자기 생성 그래프의 qrels만 정답으로 썼을 때 성공하고 원시 독립 심사로 바꾸면 실패; 또는 미심사율에 따른 방법 순위가 불안정 |

정밀도 개선량 및 재현율 허용 하한의 특정 수치는 사용자와 실제 위험 계약이 확정된 이후 사전등록한다. 여기서는 임의 threshold를 정하지 않는다. 구조적 안전성 위반은 합성 fixture의 계약 자체를 깨는 것이므로 평균 성능으로 상쇄하지 않도록 제안한다.

### 9.1 반대 결론이 성립할 수 있는 조건

- 조건이 모두 명시되고 실제 실행 이벤트가 완전하며 결정 단위 키로 직접 조회 가능할 때, 평면 event table은 같은 정답을 제공할 수 있다(7절 동일 입력의 null result). 그래프는 문헌 출처·용어 관계·설명용으로 유지하되 활성 판정은 검증된 직접 실행기/조회로 남기는 선택지가 있다.
- 완전성·명시적 부정 계약을 증명할 수 있는 제한된 scope에서는 closed-world 조회가 적합할 수 있다. 전체 라이브러리를 닫힌 세계라고 취급하는 것과는 다르다.
- 조건 탐색의 목표가 확정 활성의 고정밀 조회가 아니라 가능한 후보의 누락 최소화라면 정적 간선 집합이 recall을 더 잘 보전할 수 있다. 7절에서 B0 보류 recall=1, Bq=.7778이었다. 다만 후보 목록을 확정 실행 결과로 표시하는 것은 오류이다.
- 한정 관계의 RDF 저장 방식이 더 우수한지는 실제 질의 형태와 물리 인덱스의 영향을 받는다. 위 2016 Wikidata 연구에서 원자적 조회와 다중 join의 우위가 반전되었다. https://criveros.ing.uc.cl/papers/iswc16.pdf
- 그래프가 누락된 입력을 스스로 복구하거나 관측과 진리를 동일하게 만들어 주지는 않는다. 2.3의 식별 불가능성 반례가 성립할 때에는 독립 계측이나 재생이 없으면 어떤 표현을 선택해도 확정 답을 보장할 수 없다.

## 10. 결론 및 이 관점이 바꾸는 권고–출처 표

이 관점은 일반 보고서의 구조 분리(잠재/활성/실행/근거)를 폐기하자는 것이 아니다. 정확도가 높아진다는 주장에 필요한 조건을 강화한다. 원시 기록을 손실 없이 보존하고, 조건의 의미론 및 엔진별 dataset scope를 고정하며, 미관측을 거짓으로 처리하지 않고, 같은 정보의 강한 기준 방법과 대조할 때만 개선을 논할 수 있다. 본 연구의 합성 반례는 정밀도 100%가 보류 사례의 낮은 재현율을 숨길 수 있고, 그래프와 평면 표현의 정확도 차이가 0일 수 있음을 보여준다. 독립 제조 데이터, 실제 한·영 연구 라이브러리 gold 및 외부 3상태 통합 fixture는 not found. 실제 채택은 독립 심사 이후로 남긴다.

| ID | 이 관점이 우리 사례에서 바꾸는 것 | 근거 URL |
|---|---|---|
| K101-C01 | named graph만으로 버전 격리를 인정하지 않고 union 설정과 실제 질의 scope를 교차 검증 | https://jena.apache.org/documentation/tdb/datasets.html ; https://jena.apache.org/documentation/tdb/dynamic_datasets.html |
| K101-C02 | 상관 EXISTS 및 OPTIONAL의 의미 불일치를 구버전 근거로 삼아 현행 엔진 교차 fixture 요구 | https://arxiv.org/abs/1801.04387 ; https://www.w3.org/TR/sparql12-query/ |
| K101-C03 | 관계 기술·주장·실행 관측을 자동 투영하지 않고 각 assertion의 권위와 종류를 보존 | https://www.w3.org/TR/rdf11-mt/ ; https://www.w3.org/TR/rdf12-schema/ |
| K101-C04 | 구 용어/번역 유사성과 강한 동일성을 분리; 의미 변경의 음성 쌍 추가 | https://hdl.handle.net/20.500.13015/4610 ; https://ebiquity.umbc.edu/paper/html/id/473/owl-sameAs-and-Linked-Data-An-Empirical-Study |
| K101-C05 | 복합 gate의 단축 평가와 3값 의미를 고정; 전체 평가 누락과 원자 미평가를 분리 | https://dmn-tck.github.io/tck/tests.html ; https://dmn-tck.github.io/tck/ |
| K101-C06 | Skipped/Omitted/Error/pending을 합치지 않으며 policy version별 실행 의미 회귀 시험 | https://argoproj.github.io/argo-workflows/enhanced-depends-logic/ ; https://github.com/argoproj/argo-workflows/issues/9153 ; https://github.com/argoproj/argo-workflows/issues/9370 ; https://argo-workflows.readthedocs.io/en/latest/upgrading/ |
| K101-C07 | 로그가 없다는 사실로 미실행을 판정하지 않고 예상 이벤트·watermark·sampling·원시 trace 검증 | https://opentelemetry.io/docs/specs/otel/trace/data-model/ ; https://opentelemetry.io/docs/concepts/sampling/ ; https://doi.org/10.1016/j.is.2016.07.011 |
| K101-C08 | 그래프와 동일 정보의 평면 baseline을 포함하고 원시→그래프 변환 손실을 별도 평가 | 본 보고서 7절 자체 실행; 비교 연구 https://criveros.ing.uc.cl/papers/iswc16.pdf ; https://doi.org/10.1007/978-3-319-46547-0_10 |
| K101-C09 | 단순/복합 workload별 지연, timeout 및 저장 비용 측정; DB의 일률적 우위 금지 | https://criveros.ing.uc.cl/papers/iswc16.pdf ; https://doi.org/10.6084/m9.figshare.3219217 |
| K101-C10 | 주장과 근거의 적용 조건·범위 불일치 및 상충에 대해 별도 독립 심사 | https://aclanthology.org/2022.findings-emnlp.347/ ; https://aclanthology.org/2022.findings-emnlp.347.pdf |
| K101-C11 | 미심사 문헌을 자동 오답으로 만들지 않고 독립 qrels 및 후보 풀 확장 민감도 확인 | https://www.nist.gov/publications/retrieval-evaluation-incomplete-information ; https://github.com/dwadden/scifact-open |
| K101-C12 | 전체 P/R 외 conditional-only, Unknown, 실제 사용 및 정보 손실 지표를 분리하고 보류 사례에서 반증 가능하게 검증 | 본 보고서 5·7·9절의 정의 및 실행; 지표 근거 https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html ; 공개 조건 시험 https://dmn-tck.github.io/tck/tests.html ; https://github.com/argoproj/argo-workflows/blob/main/examples/dag-enhanced-depends.yaml |
