---
id: K105-webgpt
question_id: K105
domain: knowledge-retrieval
source: webgpt
title: 옛 용어의 단방향 검색 확장이 정밀도에 미치는 영향
origin: platform_all/factory_automation_mvp_web/tools/claude-dev/v321-decisions/DECISIONS.md — 한쪽 방향 동의어 표의 허용 표기 제외 결정
---
# K105 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# K105 연구 보고서 — 기술 문서 검색에서 비대칭 동의어 확장의 근거와 검증 설계

- 조사 기준일: 2026-11-28
- 연구 질문: 이중 언어 연구 도서관에서 구용어, 정식 용어, 약어, 조건부 규칙, 계측 근거 및 미해결 주장을 검색할 때 어떤 근거에 따라 동의어 확장을 방향별로 다르게 적용해야 하는가?
- 조사 방법: 일반 웹 검색으로 표준 제정기관, 논문 저자·출판사, 평가 데이터 제공기관의 자료를 탐색하고 본문·표·데이터 설명·접근 조건을 확인했다. 일부 논문은 원문 접근 차단으로 저자 초록만 확인했다. 체계적 문헌고찰이나 메타분석은 아니다. 딥리서치 도구는 사용하지 않았다.
- 판정 표기: **[확립]** 표준의 명시 규칙, 수학적 성질 또는 특정 조건에서 원문으로 확인된 연구 결과. **[관행]** 실제 검색 제품·기관이 채택한 방법. **[논쟁/미검증]** 효과의 일반화가 불확실하거나 연구 간 결론이 상충하는 경우. **[제안]** 본 연구 도서관에 대한 설계·평가 계약이며 외부에서 검증된 성능이나 규격이 아니다. **not found** 조사 범위 내 요청한 형태의 근거를 확보하지 못함을 뜻하며, 존재하지 않음을 증명하지 않는다.
- 가정: 검색 문서는 한영 텍스트, 여러 출처의 보고서와 버전별 결정 그래프를 포함한다. 현행·역사적 질문을 구별할 수 있는 메타데이터를 추가할 수 있다고 가정한다. 실제 내부 코퍼스·검색 로그·독립 정답지는 제공되지 않았으므로 내부 시스템의 성능은 측정하지 않았다. 예제의 약어와 문서는 설명을 위한 가상 데이터이다.

## 0. 요약 및 결론

**비대칭 동의어 확장은 도입할 근거가 충분한 설계 후보이나, 항상 대칭 확장보다 우월하다는 실증 법칙은 아니다.** 확립된 사실은 (i) 표기 차이 때문에 검색 어휘 불일치가 발생하고, (ii) 구용어의 의미가 복수이거나 새 용어의 적용 범위와 다를 수 있으며, (iii) 확장 용어의 신뢰성과 가중치가 검색 결과에 영향을 미친다는 점이다. 기술적 구현의 선례는 SNOMED CT의 과거 개념 매핑, MeSH의 이전 색인 안내, Elasticsearch의 방향 지정 규칙에 있다. 그러나 이러한 선례는 곧바로 우리 연구 도서관에서의 방향별 정밀도·재현율 개선을 보장하지 않는다.
근거: https://nlp.stanford.edu/IR-book/html/htmledition/query-expansion-1.html ; https://www.eecis.udel.edu/~hfang/pubs/irj09.pdf ; https://docs.snomed.org/snomed-ct-specifications/snomed-ct-release-file-specification/reference-set-release-file-specification/5.2-reference-set-types/5.2.1-content-reference-sets/5.2.1.4-association-reference-set/5.2.5.1-historical-association-reference-sets ; https://www.nlm.nih.gov/pubs/techbull/nd20/nd20_medline_data_changes_2021.html ; https://www.elastic.co/docs/reference/text-analysis/analysis-synonym-graph-tokenfilter

| 질문 | 판정 |
|---|---|
| 구용어 → 현행 용어를 추가해야 하는가? | 동일 개념·적용 조건이 확인되면 원문을 보존하면서 추가하는 방안을 시험할 가치가 있다. |
| 현행 용어 → 구용어는 금지하는가? | 아니다. 과거 근거가 필요한 경우 꼭 필요할 수 있다. 다의적 구용어는 문맥 제한·감쇠 가중치 또는 별도 탐색 후보로 사용한다. |
| 완전히 같은 의미인 두 표기는? | 대칭 확장을 강력한 비교 기준으로 삼는다. 비대칭을 강제할 이유는 없다. |
| 이전 개념이 둘 이상으로 분할·폐기됐으면? | 자동 동의어 처리 금지. 이전 정의와 적용 조건을 보여주고 후보를 분리한다. |
| 약어만 입력됐다면? | 문맥과 도메인으로 의미를 추정하되 결정 불가이면 복수 후보를 제시하거나 확장 보류한다. |
| 검색 적합성이 주장 입증을 의미하는가? | 아니다. 문서 검색, 주장–근거 판정, 현행 결정의 유효성은 별도 평가한다. |
| 내부 성능 개선의 확정 수치? | not found. 직접 실험한 독립 판정 데이터가 없다. |
| 공개된 구용어↔정식 용어 쌍마다 독립 검색 판정 및 방향별 P/R까지 함께 제공하는 완성형 기술 문서 벤치마크? | not found. 공개 TREC, HGNC, UQV100, SciFact 및 패러프레이즈 자료를 조합하여 검증할 수 있다. |

위 표의 권고는 설계 제안이다. 근거: https://www.w3.org/TR/skos-reference/ ; https://www.nlm.nih.gov/mesh/intro_entry.html ; https://pubmed.ncbi.nlm.nih.gov/help/ ; https://aclanthology.org/2020.emnlp-main.609/ ; https://trec.nist.gov/data/t14_genomics.html ; https://www.genenames.org/help/symbol-report/index.html

## 1. (a) 무엇을 결정하고 무엇을 측정하는가

### 1.1 어휘 관계와 검색 동작의 분리

[제안] 하나의 개념 c에 정식 표기 t_c와 역사적 표기 t_o가 연결될 수 있다. 용어 의미의 동일성 자체와 사용자의 질의를 확장하는 동작은 다른 관계로 저장한다. 예컨대 동일 개념의 정확한 번역은 양방향일 수 있으나, 약어가 다른 의미도 지닐 때 검색 확장 동작은 방향·문맥에 의존한다. 이 보고서에서 비대칭(asymmetric)은 관계의 논리적 비대칭을 반드시 뜻하는 것이 아니라 검색 정책 A(t,u,x,v)와 A(u,t,x,v)의 결정 또는 가중치가 다를 수 있음을 뜻한다. 여기서 x는 문맥, v는 시점/사전 버전이다.

[확립] 표준 SKOS에서 개념과 표기는 분리되고, 선호·대체·숨김 표기를 각각 정의한다. SKOS의 exactMatch는 대칭·추이적 개념 매핑이고 closeMatch는 대칭이나 추이적이라고 선언되지 않는다. 대체 표기에는 엄밀한 동의어 이외의 약어나 유사어도 포함될 수 있으므로 이를 전부 논리적 동치로 해석하는 것은 적절하지 않다.
출처: Alistair Miles, Sean Bechhofer 편집(2009), W3C Recommendation, SKOS Reference 및 Primer. https://www.w3.org/TR/skos-reference/ ; https://www.w3.org/TR/skos-primer/

[확립] 엄밀하게 동치인 개념도 표기 빈도나 의미 혼동 위험은 다를 수 있다. 두 사건의 결합분포에서 P(B|A)=P(A∩B)/P(A), P(A|B)=P(A∩B)/P(B)이다. P(A), P(B)가 다르면 조건부 값도 일반적으로 다르다. 이는 수학적 가능성의 설명이지 어휘 빈도만으로 의미 동치 또는 검색 개선이 입증된다는 뜻은 아니다. 방향성 있는 검색 모델의 문헌상 선례는 문서 표현으로부터 질의 표현을 생성하는 통계 번역 모델이다.
출처: Adam Berger, John Lafferty(1999), ACM SIGIR, Information Retrieval as Statistical Translation. https://www.cse.iitb.ac.in/~soumen/readings/papers/BergerL1999xlate.pdf ; Christopher D. Manning, Prabhakar Raghavan, Hinrich Schütze(2008), Cambridge University Press, Introduction to Information Retrieval, 12장. https://nlp.stanford.edu/IR-book/

### 1.2 관측 단위 및 결정 시점

| 단위 | 키(제안) | 관측량/분모 | 독립 판정 |
|---|---|---|---|
| 용어 확장 | (t,u,concept_id,context,dictionary_version) | 자동 허용·조건부·제안·차단; 판정된 방향별 규칙 수 | 용어 전문가가 의미, 범위, 시대, 언어를 판정 |
| 질의 표현 | (need_id,query_id,direction,language,as_of) | 구→정식 또는 정식→구 질의 수 | 정보 요구가 같은지 별도 검토 |
| 질의–문서 | (query_id,doc_id,doc_version) | relevant / nonrelevant / unjudged; 독립 판정 문서 수 | 검색 방법을 모르는 평가자 |
| 주장–근거 | (claim_id,claim_version,evidence_id,span,source_version,condition) | SUPPORT / REFUTE / INSUFFICIENT 및 근거 위치 | 원문과 조건을 대조하는 독립 평가자 |
| 순위 결과 | (query_id,arm,rank,doc_id) | top-k 문서 수, 관련 문서 수, 정밀도·재현율 | 동일 qrels(관련성 정답지) |
| 결정 그래프 | (decision_id,version,valid_from,valid_to) | 채택·기각·미해결·대체 여부 | 권한 있는 실제 결정의 기록, 검색 엔진 점수와 분리 |

이 표는 운영 명세 제안이다. 평가 단위를 문서 및 근거로 구분하는 선례: https://trec.nist.gov/data/reljudge_eng.html ; https://aclanthology.org/2020.emnlp-main.609/ ; 버전·출처 표현의 선례: https://www.w3.org/TR/prov-o/

검색 시각 T에서 사용할 수 있는 정보는 원질의 q, 질의 언어, 질문에 표시된 대상 공정·설비·시간·버전·의도, 접근 권한, T까지 등록된 사전 G_T, T에 조회 가능한 원문과 메타데이터 및 해당 코퍼스 통계다. 1차 검색 결과는 재검색 단계에서만 쓸 수 있다. T 이후의 승인, 최종 결과, 정답 레이블, 미래에 생긴 별칭은 입력할 수 없다. 역사적 질문이라면 지식의 기준 시점 as_of와 검색 실행 시각 T를 따로 기록한다. 현재 용어 사전으로 과거 문서를 찾는 현대적 회고 검색과 당시 알려진 지식만 재현하는 검색을 별도 모드로 둔다.

[제안] 문서·그래프 원본을 덮어쓰지 않는다. 질의의 숫자·단위·부정·조건·버전(예: 비용 증가 여부, 특정 시드, 잠정 주장)은 보호 구간으로 표시한다. 용어가 검색된 것과 그 문서가 조건을 만족하는 것을 분리한다. 근거 연결을 통한 provenance 표현은 PROV-O의 wasDerivedFrom, wasRevisionOf, hadPrimarySource 등과 호환되게 하되, 이 속성 자체가 근거의 참·거짓을 판정하는 것은 아니다.
표준: W3C, PROV-O (2013). https://www.w3.org/TR/prov-o/

### 1.3 추천 정책의 정의

다음과 같은 검색 확장 함수를 정의한다.

$$
A_{t,u}(x,v)\in\{0,1\},\qquad
w_{t,u}(x,v)\in[0,1].
$$

- t: 질의 원용어(source term), u: 후보 검색용어(target term). 둘 다 문자열 또는 토큰 구문.
- x: 질의의 의미·도메인·언어·시점·문서 조건의 특징 벡터. 단위 없음.
- v: 고정된 사전·코퍼스 버전 식별자.
- A: 자동 확장 허용 여부, 무차원 이진 변수. w: 원용어 대비 상대 점수 가중치, 무차원. 보류·사용자 선택 상태는 A=0으로 두고 별도 사유 코드를 기록한다.

비대칭은 동일한 비교 조건에서 A_{t,u} ≠ A_{u,t} 또는 w_{t,u} ≠ w_{u,t}가 성립하는 경우다. 언어에 따른 표기 차이도 기록하되 한국어→영어와 영어→한국어를 구→정식, 정식→구와 혼동하지 않는다. 네 축(용어 방향, 언어 방향, 질의 의도, 적용 시점)을 각각 기록한다.

## 2. (b) 방법, 표준, 방정식

### 2.1 통제 어휘·용어 이력·방향성 규칙

| 자원/표준 | 실제 정의 또는 관행 | 우리 적용 제안 |
|---|---|---|
| W3C SKOS / SKOS-XL(2009) | 언어별 prefLabel, altLabel, hiddenLabel; 개념 매핑과 어휘 표기 분리; XL은 표기 자체를 리소스로 표현 | concept ID 고정, 한국어/영어 선호·대체 표기 분리. 검색 방향 정책은 별도 관계로 관리. |
| SNOMED CT Historical Association Reference Sets | 비활성 개념에서 유효 개념으로 SAME AS, REPLACED BY, POSSIBLY EQUIVALENT TO, WAS A 등 관계를 구분 | 대체/분할/폐기 여부를 별도 타입으로 관리. REPLACED BY라도 의미 동일성은 확인 후 적용. |
| NLM MeSH Entry Terms 및 Previous Indexing | 검색용 대체 표기에는 엄밀 동의어가 아닌 항목도 포함될 수 있고, 새 색인어에 대해 과거 색인이 소급 변경되지 않는 경우가 있다 | 역방향 역사 검색은 유지. 과거 상위 범주를 확장할 때는 시대·조건을 필터링하고 동일 개념이라고 선언하지 않는다. |
| HGNC 용어 이력 | 이름·기호 변경에도 안정적인 HGNC ID 사용; 이전 승인 표기와 alias 구별 | 사전 버전·이전 표기·다의성·승인일을 분리한다. |
| Elastic synonym_graph | 명시적 단방향 규칙, 동등 그룹의 대칭 확장, 첫 표기로 정규화하는 설정 및 검색 시점 다중 단어 처리 지원 | 구현 후보. 단방향 치환만으로 원용어가 보존되는지 반드시 테스트. |
| W3C PROV-O(2013) | 파생·개정·출처·무효화의 provenance 관계 | 문서와 결정의 버전 및 근거 위치 연결. |

표 출처: https://www.w3.org/TR/skos-reference/ ; https://www.w3.org/TR/skos-primer/ ; https://docs.snomed.org/snomed-ct-specifications/snomed-ct-release-file-specification/reference-set-release-file-specification/5.2-reference-set-types/5.2.1-content-reference-sets/5.2.1.4-association-reference-set/5.2.5.1-historical-association-reference-sets ; https://www.nlm.nih.gov/mesh/intro_entry.html ; https://www.nlm.nih.gov/pubs/techbull/nd20/nd20_medline_data_changes_2021.html ; https://www.genenames.org/help/symbol-report/index.html ; https://www.elastic.co/docs/reference/text-analysis/analysis-synonym-graph-tokenfilter ; https://www.w3.org/TR/prov-o/

[확립] SNOMED CT의 과거 연관관계는 이전 개념에서 당시 유효한 대상 개념으로 향한다. 중복 개념, 단일 대체 개념, 모호한 복수 후보를 구별한다. 이 구조는 시간에 따른 의미 변경이 동의어의 무조건적인 왕복 매핑과 다름을 보여준다. 검색 효과를 정량 비교한 표준은 아니다.
출처: https://docs.snomed.org/snomed-ct-specifications/snomed-ct-release-file-specification/reference-set-release-file-specification/5.2-reference-set-types/5.2.1-content-reference-sets/5.2.1.4-association-reference-set/5.2.5.1-historical-association-reference-sets

[관행] PubMed의 Automatic Term Mapping은 질의의 태그 여부와 번역 테이블에 따라 표기 변환을 수행하며 Search Details에서 실제 변환을 확인할 수 있다. NLM은 새 MeSH 개념으로 이전 문헌이 통상 소급 재색인되지 않으므로 과거 색인 표현 또는 더 넓은 범주를 검토하라고 안내한다. 따라서 현행 용어에서 이전 용어로의 검색을 무조건 차단하면 역사적 문헌 검색에 불리할 수 있다.
출처: https://pubmed.ncbi.nlm.nih.gov/help/ ; https://www.nlm.nih.gov/pubs/techbull/nd20/nd20_medline_data_changes_2021.html ; https://www.nlm.nih.gov/oet/ed/navigator/mesh/index.html

[관행] Elasticsearch의 search analyzer에서 synonym_graph를 사용할 수 있다. 명시적 규칙 old => canonical은 반대 방향 규칙을 자동 생성하는 동등 그룹과 다르다. expand=false는 동등 그룹을 첫 표기에 모으는 정규화이지 점수 기반 비대칭 확장의 전체 구현이 아니다. 색인이 구용어만 포함하는 문서를 보존해야 한다면 원용어를 별도로 질의하거나 양쪽을 포함한 명시적 규칙을 구성한다. 원용어 보존, 구문 위치, 토큰 필터 순서와 결과를 분석 API 및 검색 테스트로 확인할 필요가 있다.
출처: https://www.elastic.co/docs/reference/text-analysis/analysis-synonym-graph-tokenfilter ; https://www.elastic.co/docs/solutions/search/full-text/search-with-synonyms

### 2.2 관계 타입과 처리 규칙

[제안] 아래 방향별 정책을 초기값으로 두고 정답지로 보정한다. 자동적으로 SKOS 관계를 추이 폐쇄해 검색 규칙을 생성하지 않는다.

| 의미 관계 | 구/약어→정식 | 정식→구/약어 | 보호 장치 |
|---|---|---|---|
| 완전 동일 표기, 검증된 한영 번역 | 허용 | 허용 | 언어·대상 concept_id 확인 |
| 단순 이름 변경, 동일 개념 | 원문 OR 현행 표기 | 원문 OR 이전 표기 | 역사 검색 허용; 일반 검색에서 감쇠 가능 |
| 다의적 약어 | 문맥으로 해당 의미 확정 후 허용 | 해당 의미를 확인할 수 있는 문서에서만 후보 검색 | 대소문자, 단위, 설비, 구문, 정의 패턴 |
| 폐기·단일 대체 | 동일 개념인지 먼저 확인; 아니면 안내 | 자동 확장 기본 보류 | valid_from/to, 적용 조건, 대체 관계 타입 |
| 분할·병합·부분 동치 | 복수 후보를 분리 표시 | 조건 없이 전체 구개념으로 확장하지 않음 | 의미 범위와 역사 시점 |
| 상하위·인과·관련 관계 | 동의어 확장 아님 | 동의어 확장 아님 | 그래프 탐색 탭 또는 별도 쿼리 |
| 채택/기각/미해결 등 상태 | 동의어 처리 금지 | 동의어 처리 금지 | 상태 필터, 원문 확인 |
| 조건부 규칙/수치/측정 단위 | 조건·수치·부정 보존 | 동일 | 측정값과 모델 추정값 구별 |

근거가 된 관계 구분: https://www.w3.org/TR/skos-reference/ ; https://www.nlm.nih.gov/mesh/intro_entry.html ; https://docs.snomed.org/snomed-ct-specifications/snomed-ct-release-file-specification/reference-set-release-file-specification/5.2-reference-set-types/5.2.1-content-reference-sets/5.2.1.4-association-reference-set/5.2.5.1-historical-association-reference-sets ; https://www.w3.org/TR/prov-o/

### 2.3 확률적 방향 가중치 및 약어 의미 판별

[확립: 모델의 수학 구조] Berger와 Lafferty(1999)의 통계 번역 관점에서 문서 d가 질의 단어를 생성하는 조건부 확률을 도입할 수 있다. Manning 외(2008) 교재에 제시된 번역 질의 생성식:

$$
P(q\mid M_d)=\prod_{t\in q}\sum_{u\in V}P(u\mid M_d)T(t\mid u).
$$

M_d는 문서 언어모델, V는 어휘 집합, P(u|M_d)는 문서 모델의 단어 확률, T(t|u)는 문서 표현 u에서 질의 표현 t를 생성하는 조건부 확률이다. 모든 확률은 무차원이며 각 u에 대해 Σ_t T(t|u)=1이다. 반복 질의 토큰은 곱에 반복 포함된다. 독립 단어 생성 가정의 모델이며 조건·부정·순서의 논리적 동일성까지 설명하지 않는다. **문서→질의 생성 방향과 질의→검색 확장 방향의 인덱스를 뒤집어 혼용하면 안 된다.**
출처: https://www.cse.iitb.ac.in/~soumen/readings/papers/BergerL1999xlate.pdf ; https://nlp.stanford.edu/IR-book/

[제안] 우리 사전에서는 학습된 방향별 확장 성공률과 의미 판별을 분리한다. 검토자가 특정 문맥 구간 h에서 t를 u로 확장하는 것이 안전한지 독립 판정한 경우,

$$
\hat p_{t,u,h}=\frac{n^+_{t,u,h}}{n^+_{t,u,h}+n^-_{t,u,h}}.
$$

n^+, n^-는 각각 의미·조건 보존 성공/실패로 판정된 방향별 표본 건수. 분모는 판정된 표본의 수(건), 확률은 무차원이다. 미판정은 따로 보고하고 실패나 성공으로 집어넣지 않는다. 분모 0이면 미추정이다. 양방향을 별도로 세고, 표본의 종류 및 편향을 기록한다. 용어 사전 등재 여부를 n^+로 대신하지 않는다.

약어 a의 후보 의미를 z∈Z(a), 질의 문맥을 x라 하면 베이즈 정규화 형태로

$$
P(z\mid a,x)=
\frac{P(x\mid z,a)P(z\mid a)}
{\sum_{z'\in Z(a)}P(x\mid z',a)P(z'\mid a)}.
$$

P(z|a)는 도메인·언어별 의미의 사전확률, P(x|z,a)는 해당 의미에서 문맥이 관찰될 가능도, 분모는 모든 후보 의미의 가능도 가중합이다. 값은 무차원. 미등록 의미를 나타내는 unknown 후보를 포함하거나 OOD(학습 범위 밖)일 때 보류하도록 한다. 실제 값은 학습·검증 없이는 확률로 주장하지 않는다.

예시 정책: 최고 의미 확률이 θ 이상이고 두 번째 후보와 차이가 δ 이상이며 승인된 방향 규칙과 버전 조건을 만족할 때만 자동 확장한다. 다른 경우에는 복수 후보를 사용자 선택지나 탐색 모드로 제공한다. θ,δ는 0~1 사이의 무차원 결정 변수이고 본 코퍼스에 적합한 실증 수치는 **not found**이다. 개발 집합에서 비용 민감하게 선택하고 시험 집합에는 재조정하지 않는다.

[확립: 특정 실험] Schwartz와 Hearst(2003)는 문서의 약어–풀네임 정의 패턴을 찾는 알고리즘을 보고했다. Gaudan, Kirsch, Rebholz-Schuhmann(2005)은 문서 내 문맥으로 약어 의미를 분류했다. 전자는 문서 안에 명시된 정의 추출, 후자는 문서 문맥을 이용한 의미 판별이며, 검색 상자의 짧은 약어 하나를 정확히 해석하는 실험과 같지 않다.
출처: https://pubmed.ncbi.nlm.nih.gov/12603049/ ; https://academic.oup.com/bioinformatics/article/21/18/3658/202307

### 2.4 실제 랭킹: 원질의 유지와 방향별 가중 BM25

[확립] BM25는 단어 빈도, 역문서 빈도, 문서 길이 정규화에 기초한 검색 모델이다. 아래는 양의 IDF를 사용하는 구현 후보 형태다.

$$
B(u,d)=\log\left(1+\frac{N-df_u+0.5}{df_u+0.5}\right)
\frac{f_{u,d}(k_1+1)}
{f_{u,d}+k_1(1-b+bL_d/\bar L)}.
$$

- N: 색인 문서 수(건), df_u: u가 포함된 문서 수(건), f_{u,d}: 문서 d에 나타난 u의 횟수(건).
- L_d: 문서 길이(토큰 수), 평균 문서 길이 bar L(토큰 수), k_1≥0 및 0≤b≤1: 무차원 설정 파라미터.
- B: 무차원 랭킹 점수이며 확률이나 물리량이 아니다. 다중 토큰 기술 용어는 동일한 구문 필드·분석기로 처리한다.
- Robertson 계열 BM25의 개념과 유도는 Manning 외(2008) 교재 11장 참조. IDF의 평활·부호 처리 등 구현 차이가 있으므로 코드와 파라미터를 고정한다.
출처: https://nlp.stanford.edu/IR-book/html/htmledition/okapi-bm25-a-non-binary-model-1.html ; https://nlp.stanford.edu/IR-book/

[제안] 확장 후보가 많을수록 점수가 부당하게 커지는 것을 막기 위해 질의의 개념 구간별 최대값을 사용할 수 있다. 원문 점수와 후보 점수를 다음처럼 정의한다.

$$
S(q,d)=F(q,d)\sum_{i=1}^{m}\max\left(
 B(t_i,d),
 \max_{u\in E_i} A_{t_i,u}(x,v)w_{t_i,u}(x,v)g(u,d,x)B(u,d)
\right).
$$

m은 의미 구간 수, t_i는 i번째 원용어, E_i는 승인된 확장 후보 집합, g는 문서측 의미 문맥 확인값(0 또는 1 또는 보정된 확률), F는 접근 권한·명시 버전·범위 등 필수 필터(0/1)이다. E_i가 비어 있으면 확장 항은 0이다. F=0인 문서는 순위 자체에서 제외한다. 원용어의 점수와 확장 점수는 중복 가산하지 않고 대안 중 최대를 쓴다. 별도 검색 요구에 따라 원문 매칭 분기 자체에도 의미 필터를 적용하는 비교군을 둔다. 이 수식은 본 보고서의 설계 제안이며 BM25 표준의 일부는 아니다.

가중치 예:

$$
w_{t,u}=\lambda_r\hat p_{t,u,h}\,P(z\mid t,x)\,I_{\rm valid}(t,u,x,v).
$$

λ_r∈[0,1]은 관계 유형별 감쇠, I_valid∈{0,1}은 버전·언어·범위의 유효성, 나머지는 앞에서 정의한 추정량이다. 자료가 없는 p를 임의로 1로 대체하지 않는다. 원질의는 항상 후보로 남기되 문맥을 고려한 별도 분기와 비교한다. 이 방법의 근거는 동의어 선택과 가중치에 민감한 Lu, Fang, Zhai 연구 및 실제 검색 엔진의 방향 규칙이며 위 결합식의 검증은 별도 필요하다.
출처: https://www.eecis.udel.edu/~hfang/pubs/irj09.pdf ; https://www.elastic.co/docs/reference/text-analysis/analysis-synonym-graph-tokenfilter

### 2.5 저장 구조 및 처리 흐름

[제안] 아래 필드를 검색 확장 원장에 기록한다.

| 필드 묶음 | 예시 의미 |
|---|---|
| identity | concept_id, surface_form_id, language, preferred_label, alias, normalization |
| semantic | relation_type, old_definition, new_definition, domain, scope, ambiguity_candidates |
| time | valid_from, valid_to, observed_at, dictionary_version, as_of |
| provenance | source_url, source_version, source_span, source_hash, reviewer_id, review_status |
| direction | from_term, to_term, allow_auto, weight, required_context, forbidden_context, policy_version |
| evidence | claim_id@version, evidence_id@version, evidence_span, stance, condition, measurement_unit |
| retrieval_trace | query_original, query_expanded, fired_rules, rejected_rules, rank_before/after, index_version |

처리 순서: 질의 원문 보존 → 조건·범위 및 의도 인식 → 용어 후보 탐색 → 의미·시점 판별 → 방향별 정책 적용 → 구문 유지 검색 → 문서 관련성 평가 → 근거 원문 대조 → 결정 그래프의 버전 및 상태 조회 → 원문 링크와 판단 사유 표시.

구용어가 여러 정식 용어로 분할되었으면 각 후보에 별도 질의·증거 집합을 구성한다. 질문이 '미해결 주장'이라면 해결된 주장으로 치환하지 않고, 반대 근거와 보류 기록을 명시적으로 찾아야 한다. 여러 보고서가 같은 논문/동일 실험을 인용하면 문서 단위 성과와 중복 제거한 원출처 단위 성과를 둘 다 기록한다. 그래프 연결이 존재해도 근거 구간과 조건이 맞는지 추가 확인한다.
표준 기반: https://www.w3.org/TR/skos-reference/ ; https://www.w3.org/TR/prov-o/ ; 근거 평가의 선례: https://aclanthology.org/2020.emnlp-main.609/

## 3. (c) 발표된 수치, 분모와 전이 범위

### 3.1 1차 연구 결과

서로 다른 과제의 결과를 통합 평균으로 해석하지 않는다. 아래 값들은 각 원문이 보고한 해당 실험의 수치이며 방향별 구용어/정식 용어 정책 효과의 직접 추정치는 아니다.

| 연구(저자·연도·발표처) | 실험 조건 및 관측 단위 | 확인된 수치 | 해석 및 출처 |
|---|---|---|---|
| Hersh, Price, Donohoe (2000), Proceedings of AMIA Symposium, 344–348 | MEDLINE OHSUMED 질의와 관련성 정답지; UMLS 동의어·상하위·관련어·정의로 확장 | 전체 집계 성능은 악화. 동의어 확장 질의의 38.6%, 계층 확장의 최대 29.7%에서 개선 보고 | 단위는 개선 질의 비율; 개별 개선 폭이나 방향별 분모는 확인한 초록에서 not found. https://pubmed.ncbi.nlm.nih.gov/11079902/ |
| Lu, Fang, Zhai (2009), Information Retrieval 12:51–68 | TREC Genomics 자료; 단일/복수 질의 언어모델; 동의어 균등·차등 가중치 | 아래 표 참조. 원 질의 종류 및 가중치에 따라 효과가 다름 | MAP, P@30, R@1000을 구분. https://www.eecis.udel.edu/~hfang/pubs/irj09.pdf |
| Yoo, Choi (2010), Journal of Biomedical Informatics 43(5):686–693 | OHSUMED, BM25, PRF 용어 선택 및 그룹 가중 Rocchio 변형 | 원 질의 대비 최대 MAP +20.2%, recall +20.4%, p<0.05 보고 | 상대 개선이며 동의어 방향 비교가 아니다. 최적 방법을 다른 도메인에 그대로 적용 불가. https://pubmed.ncbi.nlm.nih.gov/20394839/ |
| Massonnaud, Lelong, Kerdelhué, Lejeune, Grosjean, Griffon, Darmoni (2021, 온라인 2019), Health Information & Libraries Journal 38(2):113–124 | MeSH 표제 40개; 확장별 첫 20건, 3명의 독립 평가자 | 새 검색 인용의 평균 정밀도 UMLS 74.19%, CISMeF 70.28%; 차이 비유의, 평가자 일치도 0.28 | 표제별 이질성 큼. 이 수치로 전체 recall을 알 수 없다. https://pubmed.ncbi.nlm.nih.gov/31837099/ |
| Schwartz, Hearst (2003), Pacific Symposium on Biocomputing, 451–462 | 생의학 텍스트의 약어 정의 추출; 표준 및 추가 시험 집합 | 정밀도 96%, 95%; 재현율 두 집합 모두 82% | 문서 내 정의 쌍 추출 성능이지 약어 질의 P/R 아님. https://pubmed.ncbi.nlm.nih.gov/12603049/ |
| Gaudan, Kirsch, Rebholz-Schuhmann (2005), Bioinformatics 21(18):3658–3664 | MEDLINE 초록 문맥, SVM, 약어–의미 쌍 발생 40회 이상 조건 | precision 98.9%, recall 98.2%, accuracy 98.5% 보고; 모호한 약어 1,851개 | 분류 관측 단위는 약어 발생/의미 판정. 희소·짧은 질의로 전이 불가. https://academic.oup.com/bioinformatics/article/21/18/3658/202307 |
| Fang, Zhang, Chen, Peng, Weng (2026), JAMIA 33(6):1121–1133 | 다섯 생의학 데이터셋, 여덟 생성형 확장 기법, 세 LLM; Table 2 | BioASQ-Y/N R@10 기준 .491, GPT-4o Q2D .417, Q2D_PRF .509; PubMedQA* P@1 기준 .893, GPT-4o Q2D_ZS .764, Llama-3.1 COT_PRF .914 | 목표 문서 수 및 모델·방법에 따라 손익이 다르다. 수치는 각각의 top-k 지표로 같은 분모가 아님. https://academic.oup.com/jamia/article/33/6/1121/8571780 |
| Al Nazi, Hristidis, McLean, Meem, Chowdhury (2026), Data Mining and Knowledge Discovery 40:55 | UMLS 관계·정의를 선택해 LLM으로 질의 확장, BM25; NFCorpus, TREC-COVID, SciFact | nDCG@10에서 sparse 비교군 대비 최대 22.1%, 가장 강한 비교군 대비 최대 6.5% 개선 보고 | nDCG 상대 개선이며 P/R이나 직접적 비대칭 정책 효과가 아니다. https://link.springer.com/article/10.1007/s10618-026-01220-z |

참고: Hersh 및 일부 PubMed 논문은 원문 재접속이 CAPTCHA로 제한되어 위 표에는 확인 가능한 저자 초록의 결과만 반영하였다. Lu 논문 및 TREC 주제 문서의 PDF 스크린샷 호출은 캐시 오류였고 접근 가능한 PDF 본문 텍스트와 표를 사용했다. 이는 검증의 제한이다.

### 3.2 동의어 가중치에 대한 정량적 핵심 근거

Lu, Fang, Zhai(2009) Table 2에서 단일 질의 언어모델(SQLM)의 NoveltyExp와 무확장 BL을 비교한다. P@30은 상위 30건의 관련 문서 비율, R@1000은 상위 1,000건에 회수된 알려진 관련 문서의 비율, MAP는 질의별 평균정밀도의 평균이다. 아래 수치는 해당 자료의 집계값(0~1 비율), Δ는 원문 수치의 차이에 100을 곱한 퍼센트포인트(pp)이다.

| 자료 | MAP BL→NoveltyExp | P@30 BL→NoveltyExp | ΔP (pp) | R@1000 BL→NoveltyExp | ΔR (pp) | 최적 α, β |
|---|---|---|---:|---|---:|---|
| G03 | .1193→.1648 | .0653→.0800 | +1.47 | .6852→.8411 | +15.59 | .7, 1 |
| G0405 | .2992→.3670 | .3732→.4374 | +6.42 | .6372→.6820 | +4.48 | .4, .3 |
| G0607 | .2755→.3127 | .3264→.3483 | +2.19 | .7288→.6838 | −4.50 | .5, .5 |

출처(모든 수치): Yue Lu, Hui Fang, Chengxiang Zhai(2009), Information Retrieval 12:51–68, DOI 10.1007/s10791-008-9075-7, Table 2. https://www.eecis.udel.edu/~hfang/pubs/irj09.pdf

원문에서 α는 동의어 정보의 혼합 비중, β는 유전자 관련 측면의 비중에 관한 경험적 파라미터다. 제시된 조합은 MAP 기준 최적화된 값으로 독립 보류 집합의 고정 파라미터가 아니다. G03은 유전자 위주의 질의, G0405와 G0607은 보다 서술적인 질의이며 원 논문은 2006/2007 passage 과제에 대해서도 문서 단위 성능을 분석했다. G0607에서는 P@30의 개선과 R@1000의 악화가 함께 나타났다. 동일 논문의 NoExp(유전자 측면 재가중, 동의어 없음)는 G0405 MAP .3653으로 BL .2992에 비해 크게 증가한다. 따라서 위 MAP 차이 전체를 동의어만의 순효과로 귀속하면 안 된다. 원문의 Wilcoxon 검정 및 각 별표를 참고하고 본 표의 계산 차이를 새로운 유의성 결과로 해석하지 않는다.
출처: 동일 원문 Table 2 및 5절. https://www.eecis.udel.edu/~hfang/pubs/irj09.pdf

이 연구에서 확인된 SQLM의 최적 α 범위(.4~.7)와 β 범위(.3~1)는 세 데이터셋의 선택 결과이지 이중 언어 기술 문서에 대한 권장 가중치 범위가 아니다. G03은 원본 문서 집합이 더 이상 제공되지 않고 NIST는 2004/2005 자료 사용을 권고한다. 따라서 그대로의 독립 재현에도 제한이 있다.
출처: https://www.eecis.udel.edu/~hfang/pubs/irj09.pdf ; https://trec.nist.gov/data/t12_genomics.html

### 3.3 무엇이 전이 가능하고 무엇이 불확실한가

| 대상 | 전이 판정 |
|---|---|
| 동일 개념의 다른 표기를 찾는 문제 | [확립] 기술 코퍼스에서도 점검해야 할 어휘 불일치 문제. 사전과 원문 보존의 구조적 원리는 전이 가능. |
| 과거 용어에서 현행 용어 연결 | [확립] SNOMED/MeSH/HGNC의 명칭 이력 관리 원칙을 전이 가능. 검색 효과의 수치는 별도 검증. |
| 약어 문맥 판별의 95~98.9% 정밀도 | [논쟁/미검증] 각각 정의 추출·문서 문맥 분류의 결과. 짧은 한영 기술 질의에 대한 수치 전이 불가. |
| 동의어 확장의 P/R 개선 | [논쟁/미검증] 긍정과 부정 연구가 모두 존재한다. 질의 유형, 관련 문서 분포, 평가 깊이, 사전 품질에 따라 결과가 달라진다. |
| 구→정식과 정식→구의 독립 P/R 개선 범위 | not found. 같은 주제를 양쪽으로 나누어 동일 코퍼스에서 비교한 보편 수치 없음. |
| 한영 제조·물류 연구 라이브러리에서의 최적 방향별 w, θ, δ | not found. 내부 독립 정답지가 필요하다. |
| 동일 주장에 대한 출처별·버전별 증거 판정 효과 | not found. SciFact는 관련한 과제를 제공하나 본 프로젝트 그래프의 효과 검증이 아님. |

근거: https://pubmed.ncbi.nlm.nih.gov/11079902/ ; https://www.eecis.udel.edu/~hfang/pubs/irj09.pdf ; https://academic.oup.com/bioinformatics/article/21/18/3658/202307 ; https://pubmed.ncbi.nlm.nih.gov/12603049/ ; https://academic.oup.com/jamia/article/33/6/1121/8571780 ; https://www.genenames.org/help/symbol-report/index.html ; https://aclanthology.org/2020.emnlp-main.609/

## 4. (d) 공개 검증 자료: 실제 질의·용어·판정의 결합 가능성

### 4.1 데이터셋 목록, 접근 조건, 결측

| 자료 | 공개 구성 및 독립 판단 수준 | 접근 조건 / 제한 | 원문 |
|---|---|---|---|
| TREC Genomics 2004/2005 | 실제 생의학 정보 요구의 주제, 문서, pooled qrels; 2004 및 2005 각각 50주제. 2005는 5개 유형별 10주제 | OHSU는 연구용으로 문서 및 자료를 자유롭게 제공한다고 안내. 무제한 상업 재배포 허용은 not found. 구용어↔정식 표기가 별도 쌍으로 전부 주석된 것은 아님. | https://trec.nist.gov/data/t14_genomics.html ; https://pages.nist.gov/trec-browser/trec13/genomics/data/ ; https://dmice.ohsu.edu/trec-gen/data.html ; https://trec.nist.gov/data/genomics/05/adhoc2005topics.pdf |
| HGNC | 안정 ID, 승인명, 이전 승인 표기, alias, 변경일, 데이터 아카이브. 용어 관계 검증에 적합 | HGNC 데이터 CC0. 단독으로는 질의–문서 qrels가 없다. 생물 종과 이전 표기/단순 별칭 구별 필요. | https://www.genenames.org/help/symbol-report/index.html ; https://www.genenames.org/download/archive/ ; https://www.genenames.org/help/statistics-and-downloads/ ; https://hgnc.genenames.org/about/license/ |
| UQV100 | Bailey, Moffat, Scholer, Thomas(2016), ACM SIGIR. 100개 정보 요구, 263명 작성자, 10,835개 질의, 정규화 후 5,764개 고유 변형; 별도 평가자가 backstory 기준으로 관련성 판단. BM25 초기 깊이 10 및 추가 판단 | 자료 저장소에 CC BY-NC-SA 3.0 AU 조건과 권리 안내. ClueWeb12-B 원문 별도 접근 필요. 용어의 역사 방향 표지는 없고 평가는 정보 요구 단위. | https://www.microsoft.com/en-us/research/publication/uqv100-a-test-collection-with-query-variability/ ; https://researchdata.edu.au/from-uqv100-test-query-variability/1307620 ; https://doi.org/10.4225/49/5726E597B8376 |
| BMQExpander의 NFCorpus-P, SciFact-P, TREC-COVID-P | Al Nazi 외(2026), Data Mining and Knowledge Discovery. GPT-4o 패러프레이즈를 저자들이 의미 보존 검토. 기존 qrels 유지. 공개 저장소에 변형 질의 | 저장소 MIT 표시; 원 코퍼스 권리는 각각 별도. 새 질의별 독립 qrels나 역사 표기 라벨은 없음. 생성 모델 편향 및 저자 검토의 한계. | https://link.springer.com/article/10.1007/s10618-026-01220-z ; https://github.com/zabir-nabil/ontology-guided-query-expansion |
| NFCorpus | Boteva, Gholipour, Sokolov, Riezler(2016), ECIR. 비전문 영어 질의 3,244개, 의학 문서 9,964개, 링크로 자동 도출한 관련성 169,756개 | 학술 목적 무료, 기타 NutritionFacts 데이터 사용은 약관 및 저자 문의. 독립 사람이 판단한 qrels는 아니므로 주 검증이 아닌 보조 시험. | https://webserver.cl.uni-heidelberg.de/statnlpgroup/nfcorpus/ |
| SciFact | Wadden, Lin, Lo, Wang, van Zuylen, Cohan, Hajishirzi(2020), EMNLP. 약 1.4천 전문가 작성 과학 주장, 근거 초록, 지지/반박 레이블과 rationale | 데이터 CC BY-NC 2.0 안내. 코드 및 데이터 링크 공개. 역사 명칭 쌍 및 기술 결정 그래프 전용이 아니고 근거 없는 상태를 모든 문헌에 대한 반증으로 해석 불가. | https://aclanthology.org/2020.emnlp-main.609/ ; https://github.com/allenai/scifact ; https://scifact.s3-us-west-2.amazonaws.com/release/latest/data.tar.gz ; https://huggingface.co/datasets/allenai/scifact/blob/main/README.md |
| TREC Genomics 2003 | 주제와 qrels는 아카이브 | 원 문서 집합 미제공, NIST가 기존 자료에서 유도된 판단의 한계로 2004/05 사용 권고 | https://trec.nist.gov/data/t12_genomics.html |
| UMLS Metathesaurus | 다양한 개념·표기·관계; 매핑의 출처 제공 | NLM 자체 라이선스 무료이나 개인 UTS 계정·계약 필요. SNOMED 등 공급자별 권리·재배포 제한 확인. 쌍별 검색 정답지 자체는 없음. | https://www.nlm.nih.gov/databases/umls.html |

[확립] TREC의 qrels는 검색 시스템과 별도로 수행되는 관련성 평가에 기반하지만 풀링은 모든 문서의 완전 판정을 보장하지 않는다. 특히 새 검색 방법이 기존 풀 바깥에서 찾은 문서를 무조건 오답으로 계산할 경우 평가 편향이 발생할 수 있으므로 추가 판단을 해야 한다. NIST는 사용하려는 문서 집합과 qrels의 일치를 요구한다. TREC 2004 연구의 경우 평가자가 검색 집단 및 검색 문장을 보지 않은 상태에서 문서 관련성을 판정했다.
출처: https://trec.nist.gov/data/reljudge_eng.html ; Hersh 외, Enhancing access to the Bibliome: the TREC 2004 Genomics Track. https://pmc.ncbi.nlm.nih.gov/articles/PMC1440302/

### 4.2 실제 공개 주제에서 만들 수 있는 양방향 쌍

NIST TREC 2005 Genomics의 실제 주제 문서에는 113번의 MMS2와 cancer, 115번의 Nurr-77와 Parkinson's disease, 103번의 GFP와 tagged proteins 등이 나온다. NCBI 및 HGNC 관련 데이터가 공식명과 이전 별칭을 확인하는 독립된 매핑 출처가 된다. 아래 질의 문자열은 원래 정보 요구를 바탕으로 본 보고서가 구성한 짧은 변형이고 데이터셋에서 이미 두 개의 별도 질의로 공개되었다는 뜻이 아니다.

| 주제 | 구표기/약어 방향 질의 | 정식 방향 질의 | 검증해야 할 범위 | 근거 |
|---|---|---|---|---|
| 113 | MMS2 cancer | UBE2V2 cancer | NCBI 인간 UBE2V2의 별칭 MMS2 확인. 종 간 동족 유전자의 범위가 원 정보 요구에 포함되는지 평가자가 판정. MMS2가 이전 승인명이라는 근거는 not found; 과거 사용 alias로 분류. | https://trec.nist.gov/data/genomics/05/adhoc2005topics.pdf ; https://www.ncbi.nlm.nih.gov/gene/7336 ; https://search.clinicalgenome.org/kb/genes/HGNC%3A12495 |
| 115 | Nurr-77 Parkinson disease | NR4A1 Parkinson disease | Nurr-77의 표기 변형 NUR77은 별칭. 정확한 철자 정규화 및 종 조건 확인. | https://trec.nist.gov/data/genomics/05/adhoc2005topics.pdf ; https://www.ncbi.nlm.nih.gov/gene/3164 |
| 115 파생 쌍 | HMR Parkinson disease | NR4A1 Parkinson disease | HMR은 HGNC의 이전 승인 표기로 제공된 기록 확인. 원주제 표기가 HMR은 아니므로 새 역사 질의는 독립 의미 동치 판정 필요. | https://trec.nist.gov/data/genomics/05/adhoc2005topics.pdf ; https://search.clinicalgenome.org/kb/genes/HGNC%3A7980 ; https://www.genenames.org/help/symbol-report/index.html |
| 103 | GFP tagged proteins experiment | green fluorescent protein tagged proteins experiment | 원주제가 약어와 풀네임을 제공. 정확 약어/풀네임 대조군으로 유용하나 폐기 용어 아님. | https://trec.nist.gov/data/genomics/05/adhoc2005topics.pdf |

접근 주소:
- 원 주제: https://trec.nist.gov/data/genomics/05/adhoc2005topics.pdf
- 공식 qrels: https://trec.nist.gov/data/genomics/05/genomics.qrels.large.txt
- NIST 데이터 목록: https://trec.nist.gov/data/t14_genomics.html
- 원문 자료: https://dmice.ohsu.edu/trec-gen/data.html
- 파이썬 로더 문서: https://ir-datasets.com/medline.html
- HGNC 아카이브: https://www.genenames.org/download/archive/

[제안] 동일한 의미라는 독립 검토를 받은 경우에 한해 원 주제의 qrels를 두 표현에 공통 적용한다. 원 주제의 정보 범위(예: 특정 종, 공정 조건, 결과 형태)를 바꿔야 하면 새 qrels를 작성한다. 새로운 검색으로 나온 미판정 문서는 추가 판단한다. 공개 자료를 사용하여 실제 독립 평가에 접근할 수 있는 경로이지만, 이 조사에서는 전체 원문 코퍼스와 qrels를 내려받아 색인·검색을 실행하거나 새 질의에 독립 판정자를 투입하지 못했다. 방향별 실측 P/R은 **not found**. 2026 시점의 사전을 과거 코퍼스에 적용하는 것은 현대의 회고 검색이며 당시 사용 가능했던 사전만을 사용하는 시간 재현 실험과 구분한다.

### 4.3 내부 데이터 수집 규약

[제안] 기존 문서 평가셋과 증거 평가셋을 분리한다.

1. 정보 요구를 먼저 작성하고 구용어와 정식 용어 표현을 독립적으로 구성한다. 한영 표현을 교차시키되 조건, 대상, 버전, 의도가 동일한지 용어 검토자가 확인한다.
2. 정답지는 검색 확장 사전 제작자와 분리된 평가자가 작성한다. 두 명이 독립 판정하고 이견을 제3자가 조정하는 절차를 초기 계약으로 삼는다. 평가자 수는 권고값이지 표준의 강제 요건이 아니다.
3. 문서 qrels를 작성할 때 동일 원문을 번역·재인용한 여러 보고서도 문서 버전 기준으로 평가하며 원출처 단위 중복 제거 집계도 산출한다.
4. 주장–근거 qrels는 주장의 정확한 조건, 수치, 단위, 보고서·그래프 버전, 출처 내 근거 구간을 기록하고 지지·반박·불충분을 구분한다.
5. 구용어의 다른 의미를 포함한 문서, 현행 용어만 나온 문서, 역사 표기만 나온 문서, 동일 단어지만 적용 조건이 틀린 문서, 기각·대체된 결정을 모두 음성 또는 어려운 후보로 포함한다.
6. 동일 concept_id, 동일 결정 계보, 동일 출처 문서의 버전이 개발과 보류 시험에 섞이지 않도록 묶음 분할한다. 한 쌍의 두 질의도 같은 분할에 둔다.

참고 선례: UQV100은 backstory 중심의 별도 질의 생성 및 관련성 판정 자료를 공개한다. https://www.microsoft.com/en-us/research/publication/uqv100-a-test-collection-with-query-variability/ ; TREC 풀링: https://trec.nist.gov/data/reljudge_eng.html ; SciFact 주장 근거: https://aclanthology.org/2020.emnlp-main.609/

## 5. (e) 재현 가능한 비교 및 무효화 조건

### 5.1 평가 지표의 정의

D는 고정된 문서 스냅샷, R_q는 정보 요구 q에 대해 독립 판정된 관련 문서 집합, H_q^{(a)}는 방법 a의 검색 문서 집합(또는 고정된 top-k)이다. TP=|H∩R|, FP=|H\R|, FN=|R\H|로 정의하되 FP는 모두 판정된 자료에서만 해당하며 미판정은 별도 집계한다.

$$
P(q,a)=\frac{TP}{TP+FP}, \quad R(q,a)=\frac{TP}{TP+FN}, \quad
F_1(q,a)=\frac{2PR}{P+R}.
$$

- P(정밀도) 분모는 검색된 문서 수, R(재현율) 분모는 알려진 관련 문서 전체 수, 둘 다 건/건의 무차원 비율이다. F1은 조화평균이다.
- P@k는 상위 k개 자리를 분모 k로 하는 정밀도, R@k는 상위 k개에서 관련 문서를 회수한 수를 관련 문서 전체 수로 나눈 값이다. 결과가 k개 미만이면 빈 자리를 비관련으로 계산하는 계약을 사전에 명시한다.
- 분모 0의 무효 질의는 별도 보고한다. 표준 도구가 0으로 처리하는 경우에도 적용 규약과 제외 개수를 표시한다.
- 모든 문서가 판정된 소형 코퍼스라면 실제 재현율을 계산할 수 있다. 풀 기반 qrels의 경우 알려진 관련 문서를 분모로 한 재현율이라고 보고한다.
- AP(q)=Σ_{i=1}^{n}P@i(q)·rel_i / |R_q|, MAP=Σ_q AP(q)/|Q|. rel_i는 i번째 문서의 이진 적합성, n은 평가하는 순위 길이, |Q|는 유효 질의 수이다. 점수는 무차원이다.

출처: Manning, Raghavan, Schütze(2008), Introduction to Information Retrieval, 8장. https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html ; https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-ranked-retrieval-results-1.html ; NIST qrels 지침: https://trec.nist.gov/data/reljudge_eng.html

방향 s를 old 또는 canonical이라 하고 같은 방향·질의·정답지에서 방법 A와 기준 B0를 비교한다.

$$
\Delta P_s=100\,\frac{1}{|Q_s|}\sum_{q\in Q_s}[P(q,A)-P(q,B0)],
$$
$$
\Delta R_s=100\,\frac{1}{|Q_s|}\sum_{q\in Q_s}[R(q,A)-R(q,B0)].
$$

Q_s는 해당 방향의 유효 질의 집합, 분모는 유효 질의 수, ΔP/ΔR 단위는 퍼센트포인트이다. 상대 변화율은 별도로 100(P_A−P_B0)/P_B0로 계산하며 P_B0=0일 때 정의하지 않는다. 미판정률은 상위 k에서 판단되지 않은 문서 수를 k로 나눈 값이다. 질의 평균(macro)과 문서 수로 집계한 micro를 혼용하지 않는다. 두 방향 평균을 합쳐 한쪽 악화를 숨기지 않는다. 방향 간 차이의 차이 ΔP_old−ΔP_canonical 및 ΔR_old−ΔR_canonical도 기록한다.

### 5.2 비교군 고정

| 방법 | 설명 |
|---|---|
| B0 | 원문 그대로, 동의어 확장 없는 기준 검색. 토크나이저·필터·문서 버전·순위·k 고정. |
| S | 전 동등 표기 대칭 OR 확장, 문맥 감쇠 없음. 동일 개념 사전에서 비교. |
| U | 단방향 구→정식만 추가; 정식→구 확장 없음. 원문 유지. |
| A | 제안 방식. 구→정식에 검증된 후보를 추가하고, 정식→구는 문서 문맥·이력 조건 확인 후 추가. 원질의 유지. |
| Sctx | 문맥/의미 제한을 양쪽에 동일 적용한 대칭 방식. 방향 효과를 단순 문맥 필터 효과와 분리하기 위한 핵심 비교군. |
| B_norm (추가 권장) | 인덱스와 질의를 concept_id로 정규화한 기준. 다의어의 의미 판별을 동일하게 적용. |

실제 구현에서는 BM25 동일 엔진, 같은 k 및 원질의 가중치를 고정한다. 추가적으로 관계 타입 제거, 가중치 제거, 시점 조건 제거 등 한 요인씩 제거하는 ablation을 수행한다. 정확한 동의어로만 만든 S와 모호 후보까지 과잉 포함한 S를 구분한다. 대칭 방식에 불리한 사전을 인위적으로 주지 않는다.

### 5.3 실제 실행한 소형 재현 예제 — 가상 고정 코퍼스

**이 절의 수치는 공개 논문 성능이 아니라 본 채팅에서 Python으로 실제 계산한 결정론적 가상 예제의 결과이다. 독립 인간 평가가 아니다.** 외부 사실을 주장하지 않으므로 데이터와 코드 자체가 재현 근거이다. 아래 데이터는 본 보고서에서 정의한 예시 표이며 약어가 실제 제조 표준이라는 의미는 없다. qrels는 예시 설계자가 부여했다. 목적은 방향을 따로 평가해야 하는 이유 및 실패 양상을 설명하고 계산을 확인하는 것이다.

개발 사례 DEV: 비용(cost)이라는 동일 맥락에서 LST ↔ line stop time. 보류 사례 TEST: 누설(leak)이라는 맥락에서 PDR ↔ pressure decay rate. 개발에서는 assembly, 보류에서는 vessel이 문서 문맥의 표시자로 사용된다. 방향 규칙과 연산 방식은 동일하게 두고 TEST에서 조정하지 않는다. 별도 독립 보류 실험을 모사한 고정 사례이며 독립 연구자가 봉인한 실제 시험이 아니다.

| 구분 | ID | 문서 문자열 | 관련성 |
|---|---|---|---:|
| DEV | d1 | LST cost assembly measured | 1 |
| DEV | d2 | line stop time cost assembly measured | 1 |
| DEV | d3 | line stop time cost assembly repeated | 1 |
| DEV | d4 | LST cost software | 0 |
| DEV | d5 | LST cost lab | 0 |
| DEV | d6 | LST cost assembly historic | 1 |
| TEST | t1 | PDR leak vessel measured | 1 |
| TEST | t2 | pressure decay rate leak vessel measured | 1 |
| TEST | t3 | pressure decay rate leak vessel repeated | 1 |
| TEST | t4 | PDR leak software | 0 |
| TEST | t5 | PDR leak vessel software | 0 |
| TEST | t6 | PDR leak pipeline measured | 1 |

각 사례 총 문서 6건, 관련 4건, 비관련 2건. 모든 문서 판정이 존재하고 랭킹 절단은 적용하지 않는다. 각 질의에 공통 문맥 단어(cost 또는 leak)를 필수 조건으로 둔다. 대소문자만 통일하고 정식 명칭은 문자열 구문, 약어는 공백 구분 완전 단어로 매칭한다. 위 데이터에서는 구문 경계가 분명하다.

다음 코드는 Python 3 표준 문법만 사용하며 외부 라이브러리·네트워크가 필요 없다. 이 코드와 같은 데이터 및 판정 방식으로 본 채팅에서 실제 실행했다.

~~~python
sets = {
    'DEV': ('LST','line stop time','cost','assembly', [
        ('d1','LST cost assembly measured',1),
        ('d2','line stop time cost assembly measured',1),
        ('d3','line stop time cost assembly repeated',1),
        ('d4','LST cost software',0),
        ('d5','LST cost lab',0),
        ('d6','LST cost assembly historic',1)]),
    'TEST': ('PDR','pressure decay rate','leak','vessel', [
        ('t1','PDR leak vessel measured',1),
        ('t2','pressure decay rate leak vessel measured',1),
        ('t3','pressure decay rate leak vessel repeated',1),
        ('t4','PDR leak software',0),
        ('t5','PDR leak vessel software',0),
        ('t6','PDR leak pipeline measured',1)])
}
for name,(o,c,ctx,marker,docs) in sets.items():
    for direction in ('old','canonical'):
        for arm in ('B0','S','U','A','Sctx'):
            ret=[]
            for doc_id,text,r in docs:
                text=text.lower()
                a=o.lower() in text.split()
                b=c in text
                m=marker in text.split()
                orig=a if direction=='old' else b
                hit={
                    'B0':orig,
                    'S':a or b,
                    'U':(a or b) if direction=='old' else b,
                    'A':(a or b) if direction=='old' else (b or (a and m)),
                    'Sctx':b or (a and m)
                }[arm]
                if ctx in text.split() and hit:
                    ret.append((doc_id,r))
            tp=sum(r for _,r in ret)
            n=len(ret)
            total=sum(r for _,_,r in docs)
            print(name,direction,arm,
                  ','.join(i for i,_ in ret),
                  tp,n-tp,total-tp,
                  f'{tp/n:.4f}',f'{tp/total:.4f}')
~~~

직접 실행 결과:

| 자료 | 질의 방향 | 방법 | 검색 문서 | TP | FP | FN | P (%) | R (%) |
|---|---|---|---|---:|---:|---:|---:|---:|
| DEV | 구→정식 | B0 | d1,d4,d5,d6 | 2 | 2 | 2 | 50.00 | 50.00 |
| DEV | 구→정식 | S | d1,d2,d3,d4,d5,d6 | 4 | 2 | 0 | 66.67 | 100.00 |
| DEV | 구→정식 | U | d1,d2,d3,d4,d5,d6 | 4 | 2 | 0 | 66.67 | 100.00 |
| DEV | 구→정식 | A | d1,d2,d3,d4,d5,d6 | 4 | 2 | 0 | 66.67 | 100.00 |
| DEV | 구→정식 | Sctx | d1,d2,d3,d6 | 4 | 0 | 0 | 100.00 | 100.00 |
| DEV | 정식→구 | B0 | d2,d3 | 2 | 0 | 2 | 100.00 | 50.00 |
| DEV | 정식→구 | S | d1,d2,d3,d4,d5,d6 | 4 | 2 | 0 | 66.67 | 100.00 |
| DEV | 정식→구 | U | d2,d3 | 2 | 0 | 2 | 100.00 | 50.00 |
| DEV | 정식→구 | A | d1,d2,d3,d6 | 4 | 0 | 0 | 100.00 | 100.00 |
| DEV | 정식→구 | Sctx | d1,d2,d3,d6 | 4 | 0 | 0 | 100.00 | 100.00 |
| TEST | 구→정식 | B0 | t1,t4,t5,t6 | 2 | 2 | 2 | 50.00 | 50.00 |
| TEST | 구→정식 | S | t1,t2,t3,t4,t5,t6 | 4 | 2 | 0 | 66.67 | 100.00 |
| TEST | 구→정식 | U | t1,t2,t3,t4,t5,t6 | 4 | 2 | 0 | 66.67 | 100.00 |
| TEST | 구→정식 | A | t1,t2,t3,t4,t5,t6 | 4 | 2 | 0 | 66.67 | 100.00 |
| TEST | 구→정식 | Sctx | t1,t2,t3,t5 | 3 | 1 | 1 | 75.00 | 75.00 |
| TEST | 정식→구 | B0 | t2,t3 | 2 | 0 | 2 | 100.00 | 50.00 |
| TEST | 정식→구 | S | t1,t2,t3,t4,t5,t6 | 4 | 2 | 0 | 66.67 | 100.00 |
| TEST | 정식→구 | U | t2,t3 | 2 | 0 | 2 | 100.00 | 50.00 |
| TEST | 정식→구 | A | t1,t2,t3,t5 | 3 | 1 | 1 | 75.00 | 75.00 |
| TEST | 정식→구 | Sctx | t1,t2,t3,t5 | 3 | 1 | 1 | 75.00 | 75.00 |

A와 B0의 방향별 Δ(퍼센트포인트):

| 자료 | 방향 | ΔP | ΔR | A−S의 ΔP | A−S의 ΔR | A−Sctx의 ΔP | A−Sctx의 ΔR |
|---|---|---:|---:|---:|---:|---:|---:|
| DEV | 구→정식 | +16.67 | +50.00 | 0 | 0 | −33.33 | 0 |
| DEV | 정식→구 | 0 | +50.00 | +33.33 | 0 | 0 | 0 |
| TEST | 구→정식 | +16.67 | +50.00 | 0 | 0 | −8.33 | +25.00 |
| TEST | 정식→구 | −25.00 | +25.00 | +8.33 | −25.00 | 0 | 0 |

해석:
- 구→정식에서는 관련된 정식 용어 문서가 새로 들어오므로 R이 50→100%로 증가했다. 원 약어의 비관련 문서도 그대로 남아 있으므로 문제가 완전히 해결되지는 않았다.
- DEV에서는 양방향 문맥 방식 Sctx가 A보다 적어도 같거나 우수하다. 비대칭이 무조건 필요하다는 가설의 반례이다.
- TEST의 정식→구에서는 제안 A가 원 검색 대비 정밀도 25pp를 잃고 재현율 25pp를 얻었다. 대칭 S 대비 정밀도는 8.33pp 높지만 재현율은 25pp 낮다.
- t5는 문맥 표시자 vessel이 있어도 무관한 문서이고 t6는 관련 문서인데 vessel 표시자가 없어서 누락된다. 문맥 필터의 오탐과 누락을 구체적으로 보여준다.
- 방향별 필요가 다른 경우에만 A의 trade-off를 선택할 수 있다. 예를 들어 두 방향에 P 손실 불허라는 정책을 적용하면 TEST는 실패한다. 개발 사례의 좋은 결과로 보류 실패를 덮어서는 안 된다.
- 이 가상 예제의 작은 분모(관련 4건, 방향별 질의 1개)를 실제 시스템 개선률이나 신뢰구간으로 확대 해석해서는 안 된다.

지표 출처: https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html ; 수치 근거: 이 절의 완전 공개 가상 입력과 실행 코드.

### 5.4 실제 공개 자료 비교의 실행 계획

[제안] 실제 독립 판정 자료의 반복 실험은 아래 계약대로 수행한다. 이 절은 **실행 계획**이며 웹 탐색만으로 수행했다고 주장하지 않는다.

1. TREC 2004/2005 원문·주제·qrels를 고정하고 파일 해시를 기록한다. https://dmice.ohsu.edu/trec-gen/data.html ; https://trec.nist.gov/data/t14_genomics.html
2. HGNC 승인명, 이전명, 별칭 아카이브와 NCBI의 대상 종을 확인한다. https://www.genenames.org/download/archive/ ; https://www.ncbi.nlm.nih.gov/gene/7336
3. 주제의 원 정보 요구를 바꾸지 않고 4.2절과 같이 paired query를 작성하며 두 평가자가 의미 동일성을 확인한다. 이전 승인명과 별칭을 서로 다른 층으로 표시한다.
4. 독립 주제별로 사전 규칙과 개발 집합을 만들고, 예를 들어 주제 115의 NR4A1 계열 전체를 보류로 둔다. 113을 개발 후보로, 103을 완전 약어/풀네임 대조로 사용할 수 있다. 같은 concept_id 및 주제에서 나온 모든 변형은 한 분할에만 존재해야 한다. 이 예시 분할 자체는 확정된 실험계획이 아니며 전체 주제 확인 후 봉인한다.
5. 로더가 사용한 코퍼스 버전과 필드를 NIST의 원래 문서 목록 및 qrels와 맞춘다. ir_datasets의 파싱된 레코드와 원 코퍼스의 포함 범위가 동일한지 확인하고 문서 ID 불일치를 보고한다. https://ir-datasets.com/medline.html
6. 고정한 BM25로 B0, S, U, A, Sctx, B_norm 검색을 동일한 질의 양쪽에 실행한다. top-k 예시 10, 30, 1000은 검증 깊이에 대한 제안이며 서로 다른 k에서의 절대 P/R을 직접 비교하지 않는다.
7. 모든 방법 결과의 합집합과 표본화한 미검색 문서를 평가자에게 방법 이름을 숨긴 상태에서 판단받는다. 새 판단이 반영된 고정 qrels로 모든 비교군을 다시 평가한다. 풀링 밖 문서의 미판정률을 함께 보고한다. https://trec.nist.gov/data/reljudge_eng.html
8. 방향별 ΔP, ΔR, MAP, 미판정률을 출력한다. 개념/정보 요구 단위로 paired bootstrap이나 randomization test를 적용하고 시험 집합으로 재튜닝하지 않는다. 양방향 표현을 독립 표본으로 과대 계산하지 않는다.
9. UQV100 및 BMQExpander의 변형 질의를 사용해 일반적인 질의 표기 변화에 대한 견고성을 보조 검증한다. 이 자료에는 구/정식 라벨이 보장되지 않으므로 방향 실험은 용어를 따로 주석한 부분집합에 한정한다. https://doi.org/10.4225/49/5726E597B8376 ; https://github.com/zabir-nabil/ontology-guided-query-expansion
10. SciFact는 주장–근거 검색 및 판정의 별도 시험으로 사용한다. 원 주장을 임의로 구용어로 변형한 경우 원문 의미 보존을 확인한 뒤 평가한다. https://aclanthology.org/2020.emnlp-main.609/

재현 스크립트 개략(실제 코퍼스 실행에는 별도 다운로드·색인이 필요하다):

~~~python
import ir_datasets
ds = ir_datasets.load("medline/2004/trec-genomics-2005")
# 라이브러리 버전 및 id는 아래 공식 데이터 문서에서 먼저 확인한다.
# https://ir-datasets.com/medline.html
queries = list(ds.queries_iter())
qrels = list(ds.qrels_iter())
# corpus: ds.docs_iter() -> doc_id, title, abstract
# freeze corpus and qrels hashes, index with one BM25 configuration
# paired_queries.tsv: need_id, direction, language, query, as_of
# term_rules.tsv: concept_id, from, to, relation, gate, valid_from, valid_to
# run all arms; output qid Q0 docid rank score arm (TREC run format)
# map each paired query id to its adjudicated qrels.
# calculate direction-specific P@k, Recall@k, MAP and paired differences.
~~~

위 코드는 공개 로더를 이용한 실행의 출발점이며 전체 외부 코퍼스를 실제 색인하는 스크립트로 실행한 것은 아니다. 전체 공개 자료에 대한 완료된 수치, 독립 보류 쌍의 실측 개선, 새 사람 판단 자료는 **not found**.

### 5.5 주장–근거 판정의 별도 지표

[제안] 주장 c의 기준 근거 집합 E_c를 (source_id, source_version, span_id, stance, condition_id)로 식별한다. 검색 결과 \hat E_c에서 같은 근거 구간·방향 레이블·조건을 충족한 쌍만 TP로 본다.

$$
P_E=\frac{|\hat E_c\cap E_c|}{|\hat E_c|},\qquad
R_E=\frac{|\hat E_c\cap E_c|}{|E_c|}.
$$

분모는 각각 제시 근거 쌍 수와 판정된 올바른 근거 쌍 수(건), 단위는 무차원 비율이다. 출처 URL만 일치하는 것은 충분하지 않다. 출처의 결론을 반대로 읽은 경우, 조건이 다른 실험, 이전 버전에서만 유효한 결과를 현재 사실로 제시한 경우는 해당 엄격 지표에서 실패다. 근거 불충분 주장에 대해서는 정확한 보류 판정도 별도로 측정한다. 검색 P/R과 주장 레이블 macro-F1, 조건·버전 일치율을 각각 집계한다. 근거 불충분을 근거가 존재하지 않는다는 증명으로 해석하지 않는다.

Wadden 외(2020)의 SciFact는 지지/반박과 rationale을 갖춘 과학 주장 검증의 선례를 제공한다. 이 보고서의 condition_id·source_version·결정 그래프 필드는 내부 요구에 따른 확장이다.
출처: https://aclanthology.org/2020.emnlp-main.609/ ; https://github.com/allenai/scifact ; https://www.w3.org/TR/prov-o/

## 6. 사전 판정 계약 및 실패 조건

[제안] 방법을 검증하기 전에 합격 기준을 고정한다. 프로젝트 소유자의 실제 비용·사용자 검색 목적이 주어지지 않았으므로 아래 계약은 초기 예시이며 외부 표준의 숫자가 아니다.

- H1: 구→정식 질의의 관련 문서 재현율이 B0보다 실질적으로 높아진다.
- H2: 정식→구의 모호·폐기 표기 확장이 S 대비 정밀도를 개선하면서 재현율 손실을 합의된 범위 안으로 제한한다.
- H3: A가 Sctx 및 B_norm과 비교해 방향 자체의 이점을 갖는다. 그 이점은 두 방향의 비용·위험 요구가 다를 때 나타나야 한다.
- H4: 조건, 부정, 단위, 시점 및 주장 상태를 보존하고 근거 평가를 악화시키지 않는다.

효용을 정하는 경우:

$$
U_s=w_{P,s}P_s+w_{R,s}R_s-w_{W,s}W_s-w_{L,s}L_s.
$$

P_s, R_s는 0~1의 방향별 검색 지표, W_s는 미판정률 또는 위험 매핑 실패율(사전에 하나를 선택하여 정의), L_s는 예를 들어 허용 지연으로 나눈 정규화 검색 지연(초/초), w는 사전에 합의한 무차원 효용 가중치다. 비용 차이는 기존 시스템과 동일한 시점·코퍼스·질의에서 비교한다. 가중치와 허용 손실은 본 시스템에서 **not found**이며 사용자 사용 목적별로 정해야 한다.

초기 합격 계약 예(정책 가정): 구→정식의 ΔR@30 하한이 0pp보다 크고 ΔP@30 하한이 −2pp 이상; 정식→구에서 S 대비 ΔP@30 하한이 0pp보다 크고 ΔR@30 하한이 −5pp 이상; 독립 검토한 중요한 조건/버전/주장 상태의 잘못된 자동 확장은 0건; 또한 Sctx 대비 방향별 효용이 개선되는지 별도 확인한다. 하한은 정보 요구/개념 단위 paired bootstrap 95% 구간 등의 사전 선택된 추정 방법을 사용한다. −2, −5pp 및 95%는 예시 계약값이지 보고된 보편 임계값이 아니며 표본 수 부족이면 미결정이다. 다중 비교 및 시험 집합 선택 편향을 별도 관리한다.

| 무효화/반증 조건 | 판단 |
|---|---|
| 보류 구→정식에서 R이 늘지 않거나 정밀도 손실 제한을 위반 | H1 기각 또는 근거 부족. 사전 자동 적용 확대 금지. |
| 보류 정식→구에서 S 대비 정밀도 개선이 없거나 회수할 역사 근거의 손실이 허용치 초과 | H2 기각 또는 근거 부족. 역방향 정책 재설계. |
| Sctx 또는 B_norm이 양 방향에서 A를 지배 | 비대칭의 추가 복잡성 정당화 실패. 더 단순한 문맥/정규화 방식 채택 고려. |
| 정확히 같은 의미의 검증된 쌍까지 불필요하게 단방향 제한 | 정책이 불필요하게 과도함. |
| 조건·부정·수치·버전 변경 또는 미해결 주장의 자동 확정이 발생 | 해당 자동 규칙 차단. 전체 검색 P/R 개선으로 상쇄 금지. |
| 개선이 새 문서의 미판정률 변화, 동일 주제 누수 또는 사후 튜닝으로만 설명됨 | 해당 비교 무효, 재평가 필요. |
| 표본·qrels 부족, 신뢰구간이 허용경계를 가로지름 | 채택 또는 기각을 단정하지 않고 미결정. |

직접 계산한 5.3절의 TEST는 정식→구 방향에서 S 대비 R이 −25pp로 위의 예시 허용치(−5pp)를 크게 벗어난다. 따라서 예시 제안 A는 합격하지 않는다. 이는 진짜 독립 데이터에서 실패할 가능성까지 고려한 검증이며 실제 내부 시스템의 통계적 결론은 아니다.
평가 구조 근거: https://nlp.stanford.edu/IR-book/ ; https://trec.nist.gov/data/reljudge_eng.html ; 동의어 가중치의 손익 근거: https://www.eecis.udel.edu/~hfang/pubs/irj09.pdf

## 7. 적용 순서, 한계 및 연구 판정

[제안] 첫 단계는 검색 원문과 버전별 용어 사전을 분리하는 것이다. 명칭 변경만 있는 정확한 동의어는 양방향을 허용할 수 있도록 하고, 약어 및 폐기/분할 용어만 조건부 방향 규칙으로 관리한다. 그 다음 내부 데이터에서 문서 관련성 qrels와 주장–근거 qrels를 구축하여 B0/S/U/A/Sctx/B_norm을 동일 데이터로 평가한다. 실제 독립 보류 평가가 끝나기 전에는 '승인된 방법'이 아니라 '검증 대기 후보'로 표시한다. 특히 현행 질문과 역사 검색 모드를 명확히 구분한다.

이번 조사에서 확보되지 않은 항목:
- 한영 제조·물류 기술 도서관에서 구→정식 및 정식→구를 나눠 독립 판정한 수치: not found.
- 폐기 용어, 승인된 현행 용어, 다의적 약어, 조건부 규칙, 계측·미해결 주장을 모두 포함하는 공개 완성형 쌍 데이터셋: not found.
- 방향별 표준 가중치·확장 상한·허용 P/R 손실에 대한 보편 규격: not found.
- 이 도서관에서의 독립 실제 성능 및 주장–근거 P/R: not found.
- 공개 TREC에 HGNC 이력을 결합한 새 paired query별 독립 재판정 결과: not found.
- 일부 원문·PDF 화면 접근이 제한되었고, 공개 전체 코퍼스를 다운로드하여 색인한 외부 실험은 수행하지 못했다. 가상 예제는 실행했으나 독립 인적 판정이 없다.

따라서 문헌 결론은 **용어 확장의 방향·문맥·시간을 분리해 제어하고 검증해야 한다**는 것이다. 그보다 강한 결론인 **구→정식은 항상 넓히고 정식→구는 항상 제한하는 것이 최적**이라는 주장은 현재 근거로 확정할 수 없다. 특히 의미가 정확히 동일하거나 역사 문헌의 회수가 중요한 경우 대칭 확장이 더 적절할 수 있다. 구별해야 할 핵심은 용어를 찾는 검색의 성공과 주장·결정을 입증하는 근거의 성공이다.

## 8. 권고–출처 대응표

| ID | 권고 | 근거 유형 / 한계 | 직접 출처 URL |
|---|---|---|---|
| K105-R01 | concept_id와 한영 선호·대체 표기를 분리 | W3C 표준, HGNC 구현 사례. 검색 개선 수치 미검증 | https://www.w3.org/TR/skos-reference/ ; https://www.w3.org/TR/skos-primer/ ; https://www.genenames.org/help/symbol-report/index.html |
| K105-R02 | 이전 승인명, 일반 별칭, 폐기·분할·대체를 별도 타입으로 관리 | SNOMED CT·HGNC의 방향성 있는 이력 관리 | https://docs.snomed.org/snomed-ct-specifications/snomed-ct-release-file-specification/reference-set-release-file-specification/5.2-reference-set-types/5.2.1-content-reference-sets/5.2.1.4-association-reference-set/5.2.5.1-historical-association-reference-sets ; https://www.genenames.org/download/archive/ |
| K105-R03 | 양방향 정확 동의어는 허용하고 다의·범위 변경 시 방향별 조건 설정 | 표준의 관계 구분 및 혼재된 검색 연구 결과. 정책 효과 검증 필요 | https://www.nlm.nih.gov/mesh/intro_entry.html ; https://www.eecis.udel.edu/~hfang/pubs/irj09.pdf ; https://pubmed.ncbi.nlm.nih.gov/11079902/ |
| K105-R04 | 원문·질의 유지, 검색 시점 명시적 방향 규칙 구현 및 추적 | Elastic 제품 문서, NLM 실제 검색 관행 | https://www.elastic.co/docs/reference/text-analysis/analysis-synonym-graph-tokenfilter ; https://www.elastic.co/docs/solutions/search/full-text/search-with-synonyms ; https://pubmed.ncbi.nlm.nih.gov/help/ |
| K105-R05 | 역사 검색 모드에서 구 색인·별칭을 조건부 포함 | NLM의 과거 색인 지침 | https://www.nlm.nih.gov/pubs/techbull/nd20/nd20_medline_data_changes_2021.html ; https://www.nlm.nih.gov/oet/ed/navigator/mesh/index.html |
| K105-R06 | 약어 의미를 문맥으로 판별하고 불확실할 때 보류 | 정의 추출 및 의미 분류 연구. 짧은 기술 질의 수치는 미검증 | https://pubmed.ncbi.nlm.nih.gov/12603049/ ; https://academic.oup.com/bioinformatics/article/21/18/3658/202307 |
| K105-R07 | 방향별 확률·가중치 및 BM25 확장 후보 검증 | 통계 번역 모형, 가중 동의어 실험, BM25 교재 | https://www.cse.iitb.ac.in/~soumen/readings/papers/BergerL1999xlate.pdf ; https://www.eecis.udel.edu/~hfang/pubs/irj09.pdf ; https://nlp.stanford.edu/IR-book/html/htmledition/okapi-bm25-a-non-binary-model-1.html |
| K105-R08 | 확장 후보를 많이 추가하는 것 자체를 성공으로 간주하지 않음 | 서로 상충하는 생의학 검색 결과, 목표 문서 수 의존성 | https://pubmed.ncbi.nlm.nih.gov/11079902/ ; https://pubmed.ncbi.nlm.nih.gov/31837099/ ; https://academic.oup.com/jamia/article/33/6/1121/8571780 |
| K105-R09 | TREC Genomics와 HGNC를 결합하여 검증 가능한 역사/별칭 쌍을 구성 | 독립 원주제 qrels와 별도 용어 이력; 새 쌍 자체의 판단 필요 | https://trec.nist.gov/data/t14_genomics.html ; https://trec.nist.gov/data/genomics/05/adhoc2005topics.pdf ; https://dmice.ohsu.edu/trec-gen/data.html ; https://www.genenames.org/help/symbol-report/index.html ; https://hgnc.genenames.org/about/license/ |
| K105-R10 | 질의 변형 견고성은 UQV100·BMQExpander-P로 보조 평가 | 공개 질의 변형 및 기존 relevance 판단. 역사 방향 주석 없음 | https://www.microsoft.com/en-us/research/publication/uqv100-a-test-collection-with-query-variability/ ; https://researchdata.edu.au/from-uqv100-test-query-variability/1307620 ; https://link.springer.com/article/10.1007/s10618-026-01220-z ; https://github.com/zabir-nabil/ontology-guided-query-expansion |
| K105-R11 | 독립 문서 qrels 및 미판정 추가 검토, 방향별 P/R·MAP 측정 | NIST 시험 컬렉션과 IR 교재. 내부 독립 판정 필요 | https://trec.nist.gov/data/reljudge_eng.html ; https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html ; https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-ranked-retrieval-results-1.html |
| K105-R12 | 주장–근거와 결정 버전 판정을 검색 관련성과 분리 | SciFact 과학 주장 검증 및 PROV-O provenance 표준 | https://aclanthology.org/2020.emnlp-main.609/ ; https://github.com/allenai/scifact ; https://www.w3.org/TR/prov-o/ |
| K105-R13 | B0/S/U/A/Sctx/B_norm과 보류 주제를 고정하고 반증 조건을 둠 | IR 평가 및 동의어 효과의 이질성이 뒷받침하는 본 보고서 제안. 예제 실측은 가상 데이터 한정 | https://nlp.stanford.edu/IR-book/ ; https://trec.nist.gov/data/reljudge_eng.html ; https://www.eecis.udel.edu/~hfang/pubs/irj09.pdf ; https://pubmed.ncbi.nlm.nih.gov/11079902/ |
| K105-R14 | 외부 자료별 사용 조건을 확인하고 내부 판정·원문은 권한을 보존 | 데이터 제공기관의 사용 조건; 모든 데이터가 무조건 공개 재배포 가능한 것은 아님 | https://www.nlm.nih.gov/databases/umls.html ; https://hgnc.genenames.org/about/license/ ; https://dmice.ohsu.edu/trec-gen/data.html ; https://researchdata.edu.au/from-uqv100-test-query-variability/1307620 ; https://webserver.cl.uni-heidelberg.de/statnlpgroup/nfcorpus/ ; https://huggingface.co/datasets/allenai/scifact/blob/main/README.md |
