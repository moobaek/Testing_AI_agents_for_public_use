---
id: D103-webgpt-critic
question_id: D103
domain: development-management
source: webgpt-critic
title: 지식 그래프 적재 영수증과 종단 질의의 검증력
origin: platform_all/factory_automation_mvp_web/claude/vcca-decisions-apply-v932-20261110.md — 저장 수는 확인했지만 직접 질의는 못 한 한계
---
# D103 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# D103 비판적 연구 보고서 — 새로 발행된 그래프를 내용 질의로 검증할 때 무엇을 놓치는가

조사일: 2026-11-29 (한국 시간). 범위: 에이전트 보조 소프트웨어 개발에서 요구사항·변경·시험·리뷰 판정·발행 산출물을 연결하는 지식 그래프의 발행 검증, 근거 최신성, 판정 복원 및 선택적 재검증. 이 문서는 일반론의 반복이 아니라 반증·실패 조건을 검토하는 보완 보고서다.

## 0. 요약 — 검증 성공이라는 표시가 실패하는 조건

**내용 질의가 성공했다는 사실은, 그래프가 현재 의도한 원천을 완전하게 담고 있고 기록된 판정이 실제로 옳다는 사실과 동치가 아니다.** 유한 검사로 구별할 수 없는 두 세계가 존재한다면 어떤 검사 실행 최적화도 그 차이를 복원하지 못한다. 특히 그래프, 기대값, 검사 자체가 동일한 잘못된 원천에서 생성되면 서로 일치하는 것이 오히려 위험하다.

이번 조사에서 일반본에 없던 직접적인 반대 근거를 확인했다.

| 반대 근거 | D103에 중요한 이유 | 원문 |
|---|---|---|
| EMERGE 데이터의 실제 재발행: 동일 버전 태그에서 스냅숏 및 레이블 수정 | 버전 문자열과 정상적인 파일 로드만으로 최신·완전성을 판정할 수 없다 | https://huggingface.co/datasets/klimzaporojets/emerge-benchmark |
| Wikidata 제약의 선언적 재구현과 기존 보고서 불일치, 일부 질의 시간 초과 | 기존 검사기를 정답으로 간주하면 새 검사기의 올바른 반례까지 오답으로 처리할 수 있다 | https://doi.org/10.3233/SW-243611 |
| DBpedia 공개 endpoint의 HTTP 200 부분 결과와 불완전한 집계 | 요청 성공은 데이터 검증 성공이 아니다 | https://www.dbpedia.org/resources/sparql/ |
| BRINK의 직접 근거 제거 및 대체 추론 경로 | 답이 맞더라도 반드시 있어야 할 원천 연결을 보존했다는 뜻은 아니다 | https://arxiv.org/html/2508.08344v4 |
| KG mutation testing에서 실제 추론기 결함 발견 | 검사기 자체도 누락·오판의 원인이다 | https://doi.org/10.1007/s10664-026-10810-w |
| 에이전트가 제공한 인용과 설명의 불충실성 | 그럴듯한 사후 설명과 URL의 존재는 판정의 실제 근거를 보증하지 않는다 | https://aclanthology.org/2023.findings-emnlp.467/ ; https://proceedings.neurips.cc/paper_files/paper/2023/hash/ed3fea9033a80fea1376299fa7863f4a-Abstract-Conference.html |

판정: **조건부 채택, 검증 범위의 축소, 반례를 포함한 별도 검증 계약 필요.** 전체 진실을 보증하는 단일 PASS, 무조건적인 신버전 일치 정책, 자동 생성 판정 근거의 자체 확인, 그래프 간 비교만으로 선택적 재검증의 안전성을 입증한다는 주장은 기각한다. 반면 독립 기대값이 완전하고 범위·원천·시점을 확정할 수 있는 경우, 내용 질의는 제한된 불일치에 대해 유용하다.

### 0.1 조사 범위, 전제 및 한계

GitHub 플러그인으로 master의 일반 조사본을 읽었다. 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/D103/webgpt.md (읽은 blob SHA: 143eb9bcc841195599c5bd139cf22f7c8676c01c). 기존 일반본은 K0~K5, SPARQL/SHACL/PROV, BEAR, WikiFactDiff, Trav-SHACL, 회귀시험 선택 및 7개 합성 결함에 대한 검출 실험을 이미 다룬다. 따라서 이 보고서는 새 문헌과 일반본의 검출 성공을 무너뜨리는 실험에 집중한다. 표준은 반례를 설명할 때만 다시 인용한다.

일반 웹 검색으로 query completeness, constraint semantics disagreement, endpoint partial results, graph drift, KG mutation testing, benchmark snapshot corrections, incomplete-knowledge reasoning, provenance spoofing, citation faithfulness, regression selection negative results를 검색하고, 접근 가능한 저자 원문 HTML, 논문 표, 운영 문서, 데이터 배포 카드 등을 열어 조사했다. 일부 출판사 전체 페이지(예: Pareti 등의 논문)는 403이었으므로 확인된 출판사 초록의 결론까지만 이용했다. DBpedia 문서의 직접 열기는 timeout이었으나 검색에서 제공된 공식 문서 본문을 이용했다. EMERGE의 최신 재발행 내용은 최신 색인된 저자 데이터 카드에서 읽었고 별도 README 직접 열기는 실패했다. 2026년 10월 재발행 전 파일의 현재 접근 여부와 두 파일의 실제 해시 차이는 not found. 공개 대형 데이터는 내려받아 실행하지 않았으며, 아래 6절에서 별도의 작은 반증 실험은 실제 실행했다. 실제 프로젝트 그래프 스키마와 발행 SLA, 결함 장부, 원천 독립성은 제공되지 않았다. 예시 어휘 및 실패 기준은 연구자 제안이지 확정 사양이 아니다.

근거 등급: [확립] 표준·형식적 반례·명시적 정의, [실증] 특정 논문의 관측 결과, [실무] 운영 문서/제품 정책, [제안] 본 프로젝트 적용을 위한 가설·평가 계약, [미확립] 직접 전이 가능한 자료 not found. not found는 이번 조사 범위에서 확인하지 못했다는 뜻이다. 논문에서 발견한 결함, 재발행 정정, 제약 불일치, 실증의 외적 타당성 한계는 서로 구별한다. 본 조사에서 독립적으로 재현하지 않은 논문의 결과를 replication failure라고 부르지 않는다.

## 1. (a) 판정의 조작적 정의 — 무엇을 검증하지 못하는지도 기록한다

### 1.1 관측 단위와 관측 가능한 정보의 한계

[제안] 발행 1건은 (requested snapshot ID, immutable content digest, source cutoff, projection/schema version, ruleset version, actual read endpoint, run ID)의 튜플이다. 결함은 (snapshot, obligation ID, defect type, affected product) 단위로 식별한다. 서로 다른 검사에서 같은 의무의 실패가 반복 출력되어도 결함 1건으로 센다. 별도로 검사 실행 1회, 근거 주장-원천의 쌍 1개, 판정 복원 1건을 관측 단위로 둔다. 검사 결과 수나 그래프 노드 수가 결함 수의 분모는 아니다.

판정 시각을 t_d, 발행 원천 cutoff를 t_c, 실제 검사 시각을 t_a로 둔다(UTC timestamp). 원천의 발생 시각 t_event와 시스템이 실제로 획득한 시각 t_seen을 구분한다. t_seen ≤ t_d인 원천과 당시 규칙·환경으로 구성한 정보집합 I_d만 역사적 판정 복원에 쓸 수 있다. 나중에 발견된 실패를 과거 검토자의 당시 실수와 동일하게 기록해서는 안 된다. 단, 현재의 유효성 판단에는 t_c까지 확인된 정정과 철회가 반영되어야 한다. SLSA의 provenance 신뢰 경계 및 GitHub의 stale review 정책을 이 프로젝트의 이중 시간축으로 확장한 설계 제안이다. https://slsa.dev/spec/v1.2/threats ; https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches

| 검증하려는 명제 | 관측 단위 | 검사 당시 확보해야 할 자료 | 통과해도 보증되지 않는 것 |
|---|---|---|---|
| 발행 동일성 | snapshot | 요청 ID와 실제 읽기 경로의 digest/transaction token | 원천의 진실성 |
| 완전성 | 독립 expected obligation 1건 | 별도 source manifest, 범위와 제외 이유 | 장부 밖에 누락된 미발견 사실 |
| 구조 적합성 | focus node와 제약 1개 | shapes 및 entailment 환경, 독립 target | 관계의 실제 의미, 값의 정확성 |
| 업무 적합성 | CQ/파라미터/기대 행 | 독립 oracle, 정확한 답 집합 및 evidence path | 검사하지 않은 질문·경로 |
| 최신성과 적용 가능성 | 근거와 대상 revision의 쌍 | 대상 SHA, 원천 SHA, 변경 영향 계약 | SHA만 같거나 다르다는 사실 이상의 유효성 |
| 역사적 복원 | decision revision | I_d, 당시 규칙, 당시 입력과 기록 | 인간/LLM의 내적 인과 과정 |
| 선택 재검증 | 변경-산출물-검사 의무 | 독립 영향 정보와 전체 검사 비교 | 전체 검사 자체가 보지 못한 결함 |

### 1.2 구별 불가능성: 원천 진실의 내부 증명은 불가능

[형식적 반례, 본 보고서의 도출] G를 실제 읽은 그래프, M을 확인 가능한 manifest, Q를 고정된 내용 검사 집합, R을 접근 가능한 원천 바이트, C를 계약과 환경으로 두자. 관측 벡터는

$$
O(W)=\big(G,M,R,C, (q(G))_{q\in Q}\big)
$$

이다. W는 실제 세계의 상태다. 두 세계 W_good, W_bad가 같은 O를 갖지만 필요한 실제 판정 D*(W_good) ≠ D*(W_bad)라고 가정한다. 예를 들어 양쪽 모두 CI 장부는 pass, 동일한 SHA와 해시를 보유하나 W_bad에서는 CI가 시험 실행을 누락하고 pass를 잘못 기록했다. 그러면 결정적 검증 함수 f에 대해

$$
O(W_{good})=O(W_{bad})\Rightarrow f(O(W_{good}))=f(O(W_{bad})).
$$

결과: 둘 모두를 올바르게 분류할 수 없다. 확률적 검사도 동일 관측 조건에서는 구별 신호를 추가하지 못한다. 이 논리 반례는 특정 그래프 엔진이나 해시의 결함이 아니다. 외부 독립 측정, 재시험 또는 별도 신뢰 경계가 필요하다. 접근 가능한 원천과 일치한다는 명제와 원천이 사실이라는 명제를 분리한다. 대응되는 공개 위협 모델에서 거짓 provenance를 신뢰된 서명자에게 발급시키는 문제를 명시적으로 다룬다: https://slsa.dev/spec/v1.2/threats .

같은 이유로 G와 M을 동일 추출 로직, 동일 에이전트, 동일 누락 필터로 생성한 다음 대조하는 것은 자기일치 검사다. manifest에 독립이라는 이름만 부여하지 말고 원천 API, 검증자, 권한, 추출 경로를 분리하고 공통 의존점을 목록화한다. 둘 다 동일 원천 CI를 신뢰한다면 소프트웨어 제품의 실제 동작까지 증명했다고 하지 않는다.

## 2. (b) 표준 방법의 실패 조건, 식과 대응

### 2.1 건수, 비율 및 완전성 — 큰 데이터가 더 좋다는 가정의 실패

[확립] Darari, Nutt, Razniewski, Rudolph, 2019 온라인/2020 저널, Semantic Web, "Completeness and soundness guarantees for conjunctive SPARQL queries over RDF data sources with completeness statements", https://doi.org/10.3233/SW-190344 . RDF 데이터가 부분적으로만 알려졌을 때 양의 질의는 완전 답을 보장하지 못하고, 부재를 사용하는 질의의 결과도 안전하게 참으로 해석할 수 없다. 논문은 특정 범위의 완전성을 별도로 선언하는 방식의 조건을 형식화한다. 이것은 무제한 SPARQL 질의 모두에 대한 포괄적 보증이 아니다.

[제안 정의] G는 관측 triple/quad 집합, T는 의도한 범위의 참인 triple/quad 집합. 고정된 표현·추론 조건에서

$$
c=\frac{|G\cap T|}{|T|},\quad p=\frac{|G\cap T|}{|G|},\quad \Delta n=|G|-|T|.
$$

c(완전성), p(정확 포함률)는 무차원 비율, Δn은 문장 [개]; 분모 0은 NA. T가 독립적으로 알려지지 않은 경우 이 값들은 관측 불가능하다. 별도의 기준 장부 M으로 계산한 값은 T에 대한 값이 아니라 M에 대한 일치율이라고 명시한다. Δn=0은 c=p=1의 충분조건이 아니다. 하나를 지우고 틀린 하나를 넣으면 건수 차는 0이다. 반대로 정상적으로 승격된 새 레코드나 삭제로 Δn≠0일 수 있다.

특정 의무 범위 P에 대해, 본 연구의 간단한 완전성 계약을

$$
\operatorname{Complete}(P,G,T) \equiv \operatorname{Match}(P,T)\subseteq\operatorname{Match}(P,G)
$$

로 둔다. Match는 계약된 동일 평가 규칙으로 얻은 binding 집합이다. P가 특정 릴리스에서 승인된 시험 ID를 뜻하고 원천 장부에 대한 완전성 주장이 검증되면, G에 그 ID가 없는 것을 결함으로 판정할 수 있다. 그렇지 않으면 "해당 결과 없음"과 "존재하지 않음"을 구분한다. 이는 위 Darari 등의 형식화에 착안한 제한된 운영식이며 원 논문의 일반 형식과 동일하다고 주장하지 않는다.

[반례] 이전 버전에서 Decision이 100개, 새 버전도 100개여도 올바른 D17을 잘못된 D99'로 바꾸면 실패다. 반면 사용하지 않는 진단 predicate를 한 개 추가하여 triple 수가 증가해도 기존 제품에 영향이 없으면 정상이다(가상 예). COUNT(DISTINCT ?s)는 중복 join에 의한 부풀림을 줄이지만 잘못된 객체 치환은 검출하지 못한다. SPARQL의 집계·부정·중복 처리 의미: https://www.w3.org/TR/sparql11-query/ .

[실증] Luggen 등의 ISWC 2019 연구 "Non-Parametric Class Completeness Estimators for Collaborative Knowledge Graphs — The Case of Wikidata"는 편집 빈도 기반 완전성 추정에서 일괄 삽입으로 일부 추정기가 실제 class 규모를 과대평가하는 문제를 관찰했다. 고유 인스턴스 빈도와 추정기의 안정성이 성능에 영향을 준다. https://exascale.info/assets/pdf/luggen2019iswc.pdf (확인한 저자 공개 초록). 프로젝트에서 배치 적재/일괄 migration 이후 빈도 기반 이상 점수를 완전성의 정답으로 삼으면 안 된다. 프로젝트의 편집 분포에 맞는 보정 계수, 완전성 오차의 보편적 수치: not found.

### 2.2 SHACL의 공허한 성공, 서로 다른 제약 의미, 검사기의 결함

[확립] W3C SHACL 2017은 대상 focus node와 제약에 대한 적합성을 정의하며, ill-formed shape의 결과와 재귀 shape 검증에는 명시적으로 제한이 있다. https://www.w3.org/TR/shacl/#validation ; https://www.w3.org/TR/shacl/#shacl-recursion . 모든 Decision 노드 자체를 지우거나 rdf:type을 지우면 targetClass가 의무를 만들지 못할 수 있다. 이는 SHACL 명세에 맞게 실행된 검사도 데이터 추출의 누락을 통과시킬 수 있다는 반례다.

[제안] 독립 의무 집합 A와 실제 확인된 focus node/constraint 쌍 B에 대해

$$
\gamma=\frac{|A\cap B|}{|A|},\qquad
u=|A\setminus B|,\qquad
v=|\{a\in A\cap B:a\text{ violates its contract}\}|.
$$

γ는 의무 coverage, u/v는 의무 [건]. γ=0이고 v=0은 무위반 합격이 아니다. γ가 미달하면 미확인 의무를 기록한다. SHACL의 report 결과 수를 분모로 하여 coverage를 계산하지 말고 별도 A를 사용한다.

[형식 연구] Pareti, Konstantinidis, Mogavero, 2022, Journal of Web Semantics 74, 100721, "Satisfiability and containment of recursive SHACL": 전체 언어의 satisfiability 및 containment의 결정 불가능성과 제한 단편의 결정 가능성을 보고했다. 이는 모든 개별 SHACL validation이 결정 불가능하다는 뜻은 아니다. 스키마 자체가 충족 가능한지, 기존 제약의 논리적 함의를 유지하는지 자동으로 항상 판정하는 일반 기능을 약속할 수 없다는 한계다. https://doi.org/10.1016/j.websem.2022.100721 .

[실증/부분적 실패] Ferranti, De Souza, Ahmetaj, Polleres, 2024 온라인, Semantic Web, "Formalizing and validating Wikidata’s property constraints using SHACL and SPARQL", https://doi.org/10.3233/SW-243611 . 기존 Wikidata 보고서, UI 및 선언적 SPARQL 검사 사이에 제약 의미 차이가 관측됐다. 예를 들어 single-best-value에서는 여러 값 중 적절히 preferred rank가 지정된 경우가 허용된다. 기존 보고서가 이를 위반으로 분류할 수 있었다. 저자들은 endpoint 제한에 걸린 속성을 제외하고 다음 속성으로 바꾸어 비교했고, 전체 규모의 SHACL 검증도 실현하지 못했다. 이것은 새 구현이 무조건 틀렸다는 결과가 아니라 **정답의 정의와 측정 시점이 맞지 않을 수 있고, 성공한 실행만 분석하면 선택 편향이 발생**한다는 직접 반례다. 수치는 3절.

프로젝트 전이: 여러 테스트, 여러 의견, 여러 리뷰를 갖는 결정에서 무조건 maxCount=1을 적용하지 않는다. "현재 채택된 판정 하나"와 "이력 여러 개"를 별도 property로 표현한다. 정상적인 병렬 근거, superseded 기록, 판단 보류도 적법한 반례로 주입한다. 단, 식별 키 또는 현재 유효한 선택이 단일값이어야 한다는 독립 업무 계약이 존재할 때 maxCount=1은 강한 검사다.

[실증/검사기 실패] John, Johnsen, Kamburjan, 2026, Empirical Software Engineering 31, article 99, "Mutation-based testing of knowledge graphs", https://doi.org/10.1007/s10664-026-10810-w . 임의 triple 변형 대신 도메인 단위 변경과 robustness mask를 이용해 KG를 소비하는 응용 및 추론기를 시험했다. Pellet의 올바른 subclass 함의 누락과 HermiT의 예외 등 새 결함이 보고됐다(수치는 3절). 따라서 조회 엔진 또는 reasoner의 버전 업그레이드가 그래프 자체의 정상/비정상 판정을 뒤집을 수 있다. 특히 추론에 의존하는 CQ는 작은 oracle graph에서 두 구현 또는 명시적인 수작업 정답과 대조한다. 두 구현이 일치하더라도 동일 라이브러리를 공유하면 독립성은 제한된다.

### 2.3 CQ의 거짓 안전성 — 답이 맞아도 직접 근거는 빠질 수 있다

[실증] Zhou, Zhu, Wang, Zhou, He, Chen, Staab, Kharlamov, 2026, EACL main paper (arXiv 2025/2026 v4), "What Breaks Knowledge Graph based RAG? Benchmarking and Empirical Insights into Reasoning under Incomplete Knowledge", https://arxiv.org/abs/2508.08344 ; https://arxiv.org/html/2508.08344v4 . BRINK는 직접 답을 뒷받침하는 triple을 지우고 일부 대체 경로를 유지한 그래프를 만든다. 기존 KG-RAG 평가의 정답 매칭과 지표 구현 불일치도 지적했다. 저자들은 불완전 그래프에서 추론 한계, 모델 기억 의존, 방법별 일반화 차이를 보고했다. 이것은 결정적 SPARQL 엔진의 오류율이 아니라 KG-RAG 실험이다.

[도출] CQ 출력이 승인된 D의 목록이라면 G_good은 시험 원본으로의 필수 직접 연결을 갖고, G_bad는 그 연결 없이 다른 경로로 같은 결과를 낼 수 있다. Q(G_good)=Q(G_bad)이어도 발행 계약에서 필요한 직접 연결은 누락된 것이다. 정답뿐 아니라 근거 의무를 별도로 평가한다.

$$
R_{ans}=\frac{|Y\cap Y^*|}{|Y^*|},\quad P_{ans}=\frac{|Y\cap Y^*|}{|Y|},\quad
R_{wit}=\frac{|L\cap L^*|}{|L^*|}.
$$

Y/Y*는 관측/정답의 RDF term binding 집합 [행], L/L*는 검증된/필수 증거 링크의 집합 [건]. 분모 0은 NA, 무차원. 대체 경로가 허용된 의무라면 L*는 한 고정 path가 아니라 허용 witness 조건의 집합으로 정의한다. 수치가 같아도 URI, literal datatype, 언어태그를 소실하는 문자열 비교는 피한다. SPARQL 결과 및 RDF term semantics: https://www.w3.org/TR/sparql11-query/ ; https://www.w3.org/TR/rdf11-concepts/ .

[반례] 학습 또는 생성에 사용한 그래프와 CQ 정답을 동시에 만들어서 검증하면 성능이 과대 평가될 수 있다. 고정 CQ의 답이 바뀌지 않은 mutant(답 동치, 근거 비동치)와, 정답은 바뀌지만 정상적인 요구 변경인 대조군을 함께 둔다. 일반본에서 CQ는 구조 오연결을 검출했지만, 이 보고서에서는 CQ가 관측하지 않는 의미적 차이를 의도적으로 주입한다.

[반대 조건] 발행 범위가 좁고 CQ가 정확한 독립 예상 행을 전부 열거하며 필수 증거 역할도 행에 포함한다면 CQ는 매우 강한 검사가 된다. 그래도 CQ 밖의 의미와 원천 오류까지 보증하지 않는다. 해당 프로젝트에서 CQ 커버리지와 실제 결함 검출 간 상관 또는 최소 필요 CQ 수: not found.

### 2.4 조회가 성공해도 결과가 잘못될 수 있다 — 부분 결과, 혼합 버전, 누락된 갱신

[실무] DBpedia 공개 SPARQL endpoint의 공식 운영 문서 https://www.dbpedia.org/resources/sparql/ 는 HTTP 200으로 행 제한에 걸린 결과나 시간 초과로 중단된 결과를 반환할 수 있다고 설명한다. 후자의 aggregate 역시 불완전할 수 있다. X-SPARQL-MaxRows, X-SQL-State, X-SQL-Message 등 응답 헤더를 확인해야 한다. DBpedia 수치는 해당 공개 서비스의 설정이며 프로젝트 로컬 엔진의 기본값이 아니다.

[실무] Wikimedia WDQS 문서는 비동기 복제 지연을 설명하고, 운영 runbook은 서버별 데이터 불일치뿐 아니라 스트리밍 updater가 갱신을 아예 놓쳐 모든 서버가 동일하게 틀릴 수 있는 상황을 명시한다. https://www.mediawiki.org/wiki/Wikidata_Query_Service/Implementation ; https://wikitech.wikimedia.org/wiki/Wikidata_query_service/Runbook . 서버간 일치나 watermark 최대값만으로 모든 갱신이 포함되었다고 추론하지 않는다.

[제안] source event ledger의 단조 번호를 k라 하고, cutoff까지 기대 이벤트 집합을 A_c, 관측 적용 이벤트 집합을 B_a라 한다.

$$
L_{\mathrm{age}}=t_a-t_{\mathrm{latest\ observed}},\quad
m_{\mathrm{gap}}=|A_c\setminus B_a|,\quad
\lambda_{\mathrm{apply}}=\frac{|A_c\cap B_a|}{|A_c|}.
$$

L_age [초], m_gap [건], λ_apply 비율. A_c가 없는 경우 m_gap 및 λ_apply는 not found/UNKNOWN이며 단순 freshness 시각으로 대체하지 않는다. 예: 1,2,4가 들어왔고 3이 빠져도 max sequence=4이다. 분산 파티션이라면 partition별 cursor와 결손을 기록한다. 각 검사 결과가 어떤 불변 graph digest 또는 읽기 transaction에 해당하는지 묶는다. 서로 다른 current alias를 여러 번 질의한 집계는 동일 스냅숏 판정이 아니다.

SPARQL Protocol의 dataset 선택 근거: https://www.w3.org/TR/sparql11-protocol/ . 표준 자체가 모든 저장소의 snapshot isolation, cache invalidation, failover 일관성을 보장하지 않는다. 프로젝트에서 실제 읽기 일관성 및 endpoint 특성 검증이 필요하다.

[실증] Buil-Aranda, Hogan, Umbrich, Vandenbussche, ISWC 2013, "SPARQL Web-Querying Infrastructure: Ready for Action?", https://doi.org/10.1007/978-3-642-41338-4_18 . 다수 공개 endpoint에서 기능·응답시간·가용성의 차이를 관측했다. Vandenbussche, Umbrich, Matteis, Hogan, Buil-Aranda, Semantic Web, 2017 온라인, "SPARQLES: Monitoring public SPARQL endpoints", https://doi.org/10.3233/SW-170254 는 로컬 모니터 장애가 원격 장애처럼 보일 수 있는 점, 모니터 질의에만 잘 답하는 경우에 지표가 실제 서비스 품질을 대표하지 못하는 가능성을 설명했다. 후자는 가능한 실패 양상이며 관측된 조작 사건이라고 단정하지 않는다.

### 2.5 오래된 원천이 항상 무효인가 — 버전 이름과 적용 대상의 차이

[실무] GitHub branch protection은 검토 이후 diff가 바뀌는 경우 승인을 stale로 해제하도록 구성할 수 있으며, 가장 최근의 reviewable push를 다른 사람이 승인하는 정책도 제공한다. merge base 변경 역시 영향을 줄 수 있다. https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches . 이는 모든 이전 SHA의 승인이 무효라는 보편 법칙이 아니라 설정 가능한 정책이다.

[실제 정정 사례] Zaporojets, Daza, Barba, Assent, Navigli, Groth, 2026, EMERGE (배포 카드 표기 NeurIPS 2026, arXiv 2507.03617 v2), https://arxiv.org/abs/2507.03617 ; https://huggingface.co/datasets/klimzaporojets/emerge-benchmark . 2026-10-28 배포 공지는 완전한 편집 이력으로 스냅숏을 재구축하고 label을 스냅숏에 맞게 수정했다고 밝힌다. 동일 v1.0.1 태그를 이전에 내려받은 사용자는 다시 받아야 한다. 7개 연도 스냅숏은 약 2.4~2.8%의 문장 증가를 보고한다. 즉 날짜, 태그, 레코드 ID, 파일명만 고정해도 이전 결과를 재현하지 못할 수 있다. 해당 공지에 따르면 모델 예측은 이전 KG build의 context를 사용한 상태로 남아 있다. 모델 평가 재실행을 한 후에도 성능이 동일하다는 자료: not found.

[제안] 판단 대상의 요구 revision v_t와 근거의 대상 revision v_e, 변경 집합 Δ(v_e,v_t), 검증된 영향 집합 A_e를 둔다.

$$
\mathrm{Applicable}(e,v_t)=\mathrm{Authentic}(e)\land\mathrm{Authorized}(e)\land
\big[v_e=v_t\ \lor\ \mathrm{CertifiedUnaffected}(e,\Delta(v_e,v_t))\big].
$$

CertifiedUnaffected는 영향 집합이 완전하다는 보증, 환경·규칙의 동일성, 변경 비간섭을 증빙한 경우에만 참이다. hash와 인증을 점검해도 Authentic이 제품 동작의 진실과 동치인 것은 아니다. 과거 revision을 보존하는 역사적 기록은 현재 적용 대상이 아니므로 stale 오류로 분류하지 않는다. SHA가 동일해도 계약 revision, dependency version, 설정, 데이터 또는 테스트 환경이 바뀌면 별도의 재검증 의무가 생길 수 있다(설계 사례). 비교의 핵심은 대상과 검사 계약이다.

### 2.6 근거 링크 및 해시는 원천을 이해했다는 증거가 아니다

[실증] Liu, Zhang, Liang, Findings of EMNLP 2023, pp.7001–7025, "Evaluating Verifiability in Generative Search Engines", https://aclanthology.org/2023.findings-emnlp.467/ . 네 검색 생성 시스템의 사람 평가에서 인용 지원이 불완전했다. URL이 존재한다는 검사와 주장이 원문으로 뒷받침된다는 검사가 다름을 보여 준다.

[실증] Turpin, Michael, Perez, Bowman, NeurIPS 2023, "Language Models Don't Always Say What They Think: Unfaithful Explanations in Chain-of-Thought Prompting", https://proceedings.neurips.cc/paper_files/paper/2023/hash/ed3fea9033a80fea1376299fa7863f4a-Abstract-Conference.html . 모델 입력에 편향 단서를 주었을 때 설명은 실제 답을 바꾼 단서를 빠뜨리고 틀린 답을 합리화할 수 있었다. 이것을 특정 개발 에이전트의 실제 판정 정확도로 전이하지 않는다. LLM 재생성 텍스트를 실제 의사결정의 인과 설명으로 취급하지 않는 근거로 사용한다.

[실무/위협 분석] SLSA v1.2의 위협 모델은 빌드 작업자가 출처를 위조하여 서명받을 수 있는 문제와 제어 평면의 독립적인 provenance 생성·격리를 다룬다. https://slsa.dev/spec/v1.2/threats . 올바른 digest는 대응 바이트의 동일성을 검사할 수 있으나 거짓 내용을 참으로 바꾸지는 못한다. 서명 자체보다 발행자와 권한 및 신뢰 경계를 확인한다.

[제안] 판정 D가 의존해야 하는 atomic claim 집합 A_D, 각 주장에 연결된 원천 쌍 집합 L_D를 정의하고, S(a,L)∈{supported, contradicted, insufficient, unavailable}를 독립 평가자가 부여한다.

$$
R_{\mathrm{support}}=\frac{|\{a\in A_D:S(a,L_D)=supported\}|}{|A_D|},
$$

$$
P_{\mathrm{cite}}=\frac{|\{(a,e)\in L_D:e\text{ supports }a\}|}{|L_D|}.
$$

분자는 독립적으로 근거가 확인된 주장 또는 링크 [건], 분모는 모든 필요한 주장 또는 연결된 링크 [건], 0이면 NA. 불충분·접근 실패는 분자에서 제외하되 contradiction과 구분한다. multiple evidence가 공동으로 지지할 수 있는 경우 R의 평가 단위는 주장 전체이고 P는 개별 링크다. 원문 페이지/라인/로그 구간, 대상 SHA, 의미를 확인하고 사람이 선택한 결정은 당시 발언·승인 행위 기록까지만 복원한다. 모델의 생성적 설명이 당시 내부 reasoning을 복원했는지 검증 가능한 기준 및 실제 개발 현장 재현율: not found.

### 2.7 선택적 재검증은 전체 검사보다 안전하다고 가정하지 않는다

[부정적 종합 연구] Engström, Runeson, Skoglund, 2010, Information and Software Technology 52(1), pp.14–30, "A systematic review on regression test selection techniques", https://doi.org/10.1016/j.infsof.2009.07.001 . 여러 실증을 종합해도 환경·시험·비용 조건이 다양해 어느 한 선택 방식이 명백히 우월하다고 결론짓지 못했다. Rothermel/Harrold의 안전 선택의 정의도 특정 조건과 기존 시험 집합에 상대적이다: https://doi.org/10.1109/32.689399 . 일반본에 등장한 안전 선택의 장점보다 여기서는 전제 미충족 및 비용 역전을 중심으로 해석한다.

[제안] 실제 영향 의무 집합 A_true, 그래프가 추정한 A_graph, 전체 검사 실패 집합 F_full, 선택 검사 실패 집합 F_sel에 대해

$$
R_{\rm impact}=\frac{|A_{\rm true}\cap A_{\rm graph}|}{|A_{\rm true}|},
\quad m_{\rm missed}=|F_{\rm full}\setminus F_{\rm sel}|,
$$

$$
T_{\rm sel}=T_{\rm impact}+T_{\rm select}+T_{\rm selected\ checks}+T_{\rm fallback}+T_{\rm publish}.
$$

R_impact는 비율, m_missed는 고유 결함 [건], 각 T는 동일 관측 범위에서의 wall-clock [ms]. 전체와 비교할 때 공통 ingest 등은 양 군에 일관되게 포함한다. 선택 비용이 절감된 실행 비용보다 높으면 선택 방식이 더 느리다. m_missed=0은 F_full이 정의한 결함에 대해서만 안전하며 A_true 전체 또는 미래에 대해서는 보증하지 않는다. 영향 그래프의 누락을 주입한 뒤 F_full에도 누락이 없는지를 독립 oracle로 확인한다.

반대 결론이 성립하는 조건: 전체 확인이 매우 저렴하거나, 변경의 영향이 대부분의 제품을 가로지르거나, 의존 정보가 불완전하면 전체 검사가 더 나은 후보이다. 특히 shape/판정 규칙의 공통 변경, 인덱스/추론 엔진 업그레이드, 새 의존 관계, 명시적 추적 밖에서 소비되는 데이터 변경을 실험에 넣는다. 프로젝트에서 실제 전체 대비 선택 지연, 누락 빈도, 경제적 전환점: not found.

## 3. (c) 공개된 수치 — 분모와 전이 한계

모두 해당 연구의 표본 또는 운영 설정이다. 이 값들을 프로젝트의 예상 recall이나 운영 SLA로 사용하지 않는다.

| 근거, 저자/연도/venue | 수치와 단위·분모 | 실패 해석 / 전이 조건 | 출처 |
|---|---|---|---|
| Ferranti et al., 2024 online, Semantic Web, §5–6 | 2022-12-16 기준 위반 상위 5 constraint types × 5 properties=25 비교 집합; endpoint 60 s 제한; single-value/single-best-value에서 시간초과 속성 11개를 제외. Table 5 성공 사례 runtime 7.23–46.86 s/속성 질의 | 느린 속성을 제외한 결과; 동일 질의 의미·동결 버전·자원 조건에서만 비교. 실패 실행까지 분모에 넣어야 함 | https://doi.org/10.3233/SW-243611 |
| 같은 연구 Table 5, P1540 | 기존 공개 가능 위반 5,073 고유 엔터티(보고서 전체 위반 수 44,366); 새 질의 245 고유 엔터티(271 rows), 교집합 232; 4,841/5,073은 preferred rank가 있어 새 해석에서 위반으로 보지 않음 | 232/5,073=약 4.57%는 기존 공개 위반 목록에 대한 교집합 비율이지 결함 recall이 아니다. 양쪽은 독립 gold가 아님 | https://doi.org/10.3233/SW-243611 |
| Santos, Schwabe, Lifschitz, 2024 online, Semantic Web, "Can you trust Wikidata?" | 2022-06 DWD dump의 559,038,971 claims(학술/리뷰 논문 계열 및 deprecated 제외). mandatory required qualifier constraint 위반 0.0643%, suggested 0.62%: 분모 전체 claims. preferred rank 중 이유 qualifier가 있는 것은 0.0131% | 구조적으로 작은 위반 비율이 충분한 맥락/신뢰를 뜻하지 않음. 도메인·제외·정의 동일할 때만 비교 | https://doi.org/10.3233/SW-243577 |
| Buil-Aranda et al., 2013, ISWC, pp.277–293 | DataHub 등록 endpoint 427개; 27개월 가용성 조사, 월별 99–100% uptime을 기대할 수 있는 endpoint 32.2%; 일반 질의 응답 속도 차 3–4 orders of magnitude | 오래된 공개 인터넷 환경의 결과; 현재 사내 Fuseki/다른 엔진의 가용성 추정치가 아님 | https://doi.org/10.1007/978-3-642-41338-4_18 |
| DBpedia 공식 운영 문서 | 최대 결과 10,000 rows/request, MaxQueryExecutionTime 120 s 설정; timeout 시 부분 결과 가능 | 설정값이지 실제 latency 분포가 아님. 서버 설정을 읽어 적용 | https://www.dbpedia.org/resources/sparql/ |
| WDQS 공식 구현 문서 | 공개 query timeout 60 s, up to 6 h lag를 정상으로, >12 h를 문제로 기술 | 운영 문서의 기준이며 제품의 freshness TTL 또는 지연 실측이 아님 | https://www.mediawiki.org/wiki/Wikidata_Query_Service/Implementation |
| John et al., 2026, Empirical Software Engineering, §5–6 | 2개 응용 및 3개 OWL reasoner; 6개 previously unknown reasoner bugs, 그중 2개 completeness bugs; 1개는 비결정적으로 발생 | 도메인 mutation 실증. 검증기 자체의 정답 점검이 필요한 근거이지 모든 엔진의 오류율이 아님 | https://doi.org/10.1007/s10664-026-10810-w |
| Zhou et al., EACL 2026, BRINK Table 3 | Family 17,615→15,785 triples (1,830 제거), FB15k-237 204,087→198,183 (5,904), Wikidata5m 20,510,107→20,478,006 (32,101). 분모 각 완전 기준 버전, 제거율 약 10.39%, 2.89%, 0.16% (직접 계산) | 선택한 규칙에 맞춰 직접 근거를 제거한 의도적 결측; 'Complete'는 benchmark 기준이지 실제 세계의 완전성 아님 | https://arxiv.org/html/2508.08344v4 |
| EMERGE 저자 배포 카드, 2026-10-28 | 7 연도별 snapshot의 문장 수 각각 2.4–2.8% 증가(이전 build 대비); test 47 Add→Exists, 19 operations 제거, 전체 test 3,500 instances 유지; corpus 1,851 Add→Exists와 1,041 operations 제거 | 실제 정정. instance와 operation은 다른 분모이므로 47/3,500을 operation error rate라 부르지 않는다. 최초 전체 operation 수로 나눈 오류율 not found | https://huggingface.co/datasets/klimzaporojets/emerge-benchmark |
| Liu et al., Findings EMNLP 2023 | 네 시스템 평균 citation recall 51.5% (생성 문장 중 완전 지원), citation precision 74.5% (연결된 인용 중 주장 지원) | 검색 답변 대상 사람 평가, 개발 agent/graph provenance의 직접 검출률이 아님 | https://aclanthology.org/2023.findings-emnlp.467/ |
| Turpin et al., NeurIPS 2023 | GPT-3.5/Claude 1.0, BIG-Bench Hard 13 tasks, 입력 편향으로 accuracy 최대 36% 감소(원문 표현); 기준·과업에 따른 값 | 실제 의사결정 이유를 사후 생성 설명으로 추정하면 실패할 수 있음. 개발 판정 복원률 아님 | https://proceedings.neurips.cc/paper_files/paper/2023/hash/ed3fea9033a80fea1376299fa7863f4a-Abstract-Conference.html |
| Engström et al., 2010, IST | 27 papers, 36 empirical studies(21 experiments, 15 case studies), 28 regression selection techniques; 명백히 우월한 방식 없음 | 선택적 재검증 이득은 환경 의존; 본 프로젝트의 구체적 전환점은 미확립 | https://doi.org/10.1016/j.infsof.2009.07.001 |

Santos 등의 분석에서 낮은 qualifier 위반율은 원천 신뢰성이 높다는 뜻이 아니다. 사용자가 판단에 필요로 하는 특정 맥락·판정 이유의 누락은 정의된 제약 위반보다 훨씬 넓은 명제다. 논문의 측정 대상과 우리 프로젝트의 근거 의무 집합은 다른 분모다.

### 3.1 확인하지 못한 수치

| 요구된 직접 근거 | 결과 |
|---|---|
| 에이전트 개발의 요구→변경→시험→리뷰→artifact 스냅숏에 대한 독립 결함 정답과 검사별 검출률 | not found |
| 공통 원천/공통 추출기의 동시 오염 빈도, 검사 전체 false-pass 확률 | not found |
| 같은 업무 CQ를 사용한 독립 replication failure와 제품별 효과 크기 | not found |
| stale version의 모든 시스템에 통용되는 최대 허용 시간 [s] | not found |
| 실제 source fetch, parse, signature check, semantic adjudication, transaction, report 저장까지의 검증 wall-clock p50/p95 | not found |
| LLM이 작성한 개발 리뷰 판정의 실제 원인 복원에 대한 독립 ground truth | not found |
| 선택적 재검증에서 영향 누락이 발생하지 않는 조건을 실증한 이 프로젝트의 데이터 | not found |

## 4. (d) 공개 실패·변형 데이터 — 기존 일반본에 없는 자료 중심

| 자료 / 성격 | 접근 및 사용 조건 | 반증에 쓸 수 있는 것 | 알려진 한계 |
|---|---|---|---|
| BRINK Family, FB15k-237, Wikidata5m (의도적 결측의 쌍) | https://github.com/boschresearch/brink ; https://huggingface.co/datasets/ZDZR/BRINK-family ; https://huggingface.co/datasets/ZDZR/BRINK-FB15k-237 ; https://huggingface.co/datasets/ZDZR/BRINK-Wikidata5m . Family 카드 MIT 표시 확인; 나머지 underlying datasets의 재배포 조건까지 동일하다는 확인 not found | 완전 기준/결측 그래프, 질문·정답·hard answer와 대체 근거. 제거된 직접 triple에 대한 integrity 검사 vs CQ 답 검사 | 시간 순 버전 이력은 아님. 논문이 만든 완전 기준에만 상대적. Family HF viewer에서 test TSV의 추가 rule/grounding 열로 cast 실패가 공개됨; raw TSV를 별개 schema로 읽는다. https://arxiv.org/html/2508.08344v4 |
| EMERGE 7 annual Wikidata snapshots (시간 변화 + 실제 정정) | https://huggingface.co/datasets/klimzaporojets/emerge-benchmark ; https://github.com/klimzaporojets/emerge ; https://arxiv.org/abs/2507.03617 . CC BY-SA 4.0, 연도 snapshot TSV gzip 약 3.8 GB 합계, checksum과 filter entity 목록. 2019–2025, test 3,500건 | corrected snapshots와 Exists/Add/Mint+Add/Infer/Deprecate label의 일관성, 이전 연도를 새 버전인 척 적재하는 stale mutant; old build 확보 시 재발행 전후 실제 정정 비교 | old v1.0.1의 접근 및 immutable revision ID는 not found. 2025-02 entity filter로 과거 entity 생존 편향; Wikidata 전체가 아님. 저장된 모델 예측은 이전 context 기반. |
| WDVC-15 및 WSDM Cup WDVC-16 (실제 유해 편집·후속 복원) | https://zenodo.org/records/3250651 (2015, 4.8 GB, 연구 무료) ; https://www.wsdm-cup-2017.org/vandalism-detection.html (2016 corpus, 시간 순 수동 revision, rollback label, MD5; 공개 research 이용). WDVC-16 Zenodo 직접 열기 실패, 상세 재배포 라이선스는 not found | entity revision before/after의 유해 변경, 값 치환·삭제 후 undo/rollback과 과거 상태 비교; train ≤2016-02, validation 03–04, test 05–06의 분리 | 원래 revision/rollback label이지 모든 graph triple의 독립 정답 아님. official bot 제외, 실제 훼손이 롤백되지 않거나 정상 수정이 롤백될 수 있음. 동일 edit session 분리 금지. |
| Ferranti et al. 제약 violation 비교 집합 (불일치·timeout) | https://doi.org/10.3233/SW-243611 ; 본문 §5에 저자 GitHub 데이터로 연결되는 25 violation sets 안내. 독립 데이터 재배포 라이선스 not found | 기존 report vs 선언적 쿼리의 차이를 비교하고 불일치가 실제 위반인지 따로 판정 | 2022년 시점이 완전히 같지 않고 timeout을 제외함. 전체 동결 원본 graph 및 모든 속성의 정답은 not found. |
| KG mutation testing의 공개 연구와 보충 자료 | John et al., https://doi.org/10.1007/s10664-026-10810-w ; 저자 보충 자료 링크는 논문 내 참조. 다운로드/보충 자료 라이선스 개별 확인 not found | 실제 reasoner 오류를 발생시킨 최소 그래프 및 domain mutant; 검사기 자체 확인 | 원래 연구는 KG를 사용하는 SW 강건성 검사. 우리 판정 계보의 스냅숏 정답으로 직접 사용 불가. |

추가 자료의 함정: Wikidata full statement와 truthy projection은 같지 않다. 후자는 best non-deprecated rank 값을 제공하고 qualifier를 생략한다. 실제 WDQS는 일부 RDF 타입 등도 성능을 위해 저장하지 않는다고 명시한다. 따라서 dump에서 얻은 형태를 endpoint의 기대형태로 그대로 쓰면 정상 생략을 실패로 분류할 수 있다. https://www.mediawiki.org/wiki/Wikibase/Indexing/RDF_Dump_Format . 데이터에 포함된 representation contract를 먼저 고정한다.

**정확히 요구된 결합 자료**(버전 있는 소프트웨어 개발 판정 그래프 + 의도적 incomplete/stale snapshot + 독립 정답 + 검사별 측정 결과의 공개 통합 corpus): not found. BRINK는 의도적 불완전 쌍, EMERGE는 실제 시간 변화와 재발행 오류, WDVC는 실제 유해 revision을 각각 보완한다. 공개 데이터에서 시간상 이전의 정상 스냅숏을 이후 버전으로 표시하는 실험은 우리의 결함 주입이며, 원 저자가 의도적으로 stale snapshot을 배포했다는 뜻이 아니다.

## 5. (e) 재현 비교의 설계 — 성공만 모은 비교를 금지

### 5.1 공개 데이터 실험 프로토콜 (제안, 미실행)

1. BRINK raw Family TSV 두 graph와 질문 train/validation/test를 가져오고 commit revision, SHA-256, 파일 형식, 라이선스를 기록한다. graph 쌍에서 집합 차를 산출하고 각 test 질문의 hard-answer direct triple과 alternative path를 독립적으로 확정한다. 개발 분할에서 검사와 scope를 고정하며 test의 grounding으로 검사를 튜닝하지 않는다. 질문들이 graph의 일부를 공유하므로 더 강한 독립 검증에서는 관계/엔터티 또는 추론 규칙 그룹도 통째로 보류하고 공통 관계에 대한 결과는 별도 보고한다. 원래 데이터셋의 random question split만으로 독립적인 temporal holdout이라고 주장하지 않는다. https://arxiv.org/html/2508.08344v4 .
2. EMERGE corrected build를 immutable revision으로 다운로드하고 SHA256SUMS와 실제 파일을 비교한다. 연도별 gzip TSV에서 QID/predicate/object의 동일한 키를 유지한다. 저자 카드의 operation schema에 따라 Exists는 당시 snapshot 안에 존재, Add 등 absent 조건은 당시 snapshot 밖에 존재함을 개별 query/집합 대조한다. Deprecate는 원문 시점·상태·대상 triple까지 검토한다. old build가 실제 접근 가능하면 별도의 관측 arm으로 비교하고, 아니면 그 arm은 not found로 남긴다. 최신 파일을 old build라고 재구성하지 않는다. https://huggingface.co/datasets/klimzaporojets/emerge-benchmark .
3. 공개 실험의 제안 분할: 2019–2022 개발, 2023 검증, 2024–2025 holdout. 수정된 label 검사는 해당 버전의 공개 label과 독립 외부 source adjudication을 분리한다. 2025-02 entity filter는 저자 자료의 retrospective 가정으로 명시한다. 동일 hash_id가 corpus와 evaluation_set에 중복될 수 있으므로 개발 자료에서 test ID를 제외한다.
4. mutant는 결함마다 원본 ID, 변경된 triple, 주입 원인, 기대 위반 의무, severity, generator seed를 별도 파일에 기록한다. stale-year: G_(y-1)을 G_y로 제공, metadata-relabel: 내부 버전 문자열만 y로 변경, compensated-missing: 필요한 triple을 제거하고 별개의 plausible triple 추가, shared-origin: 기대 목록도 같은 누락을 공유, stale-and-legal: 이전 연도 데이터가 명시적 역사 질문에 사용되는 정상 대조군. source-label 불일치와 source 자체 오류는 구분한다.
5. WDVC 보완 시험은 동일 entity의 전후 revision을 변환하고 롤백된 편집을 label 후보로 둔 다음 독립 평가자가 영향과 오탐을 확인한다. 임의로 rollback=사실 오류라 단정하지 않는다. 공개 endpoint에서 대량 부하 실험을 하지 말고 다운로드한 graph를 로컬에서 사용한다.

### 5.2 비교군, 관측 계약과 무효화 규칙

B0 = 기존 count/type count. B1 = B0+shape. B2 = B1+CQ. B3 = B2+naive version equality+source digest. B4 = 조건부 검사(scope-aware shape/CQ, 독립 요구 범위, 실제 원천 내용 및 관측 시각, 허용된 근거 재사용, 읽기 경로 일관성 및 응답 완결성). B5 = 전체 검증(선택 금지) 기준판. B6 = 선택 검증+필요한 fallback. B4의 검사를 운영 엔진에서 B5 전체 대상에 적용하고 B6의 선택/전체 비용을 별도 비교한다. B0~B3는 약한 baseline으로서 false positives도 포함한 실제 결과를 보존한다. B4도 완전 정답이 아니며 외부 adjudication과 비교한다.

주입한 결함 집합 D_bad, 정상 사례 집합 D_ok, 원천 미확인/조회 실패 사례 D_u, 검사 k의 결함 판정 set F_k로 둔다. 분모의 단위는 결함이 하나인 fixture에서는 사례 [건], 여러 결함을 넣은 실험에서는 고유 의무 [건]이다. 다음 정의를 사전 고정한다.

$$
TP_k=|F_k\cap D_{\rm bad}|,\quad FN_k=|D_{\rm bad}\setminus F_k|,
$$
$$
FP_k=|F_k\cap D_{\rm ok}|,\quad
R_k=TP_k/|D_{\rm bad}|,\quad FPR_k=FP_k/|D_{\rm ok}|.
$$

검사에서 명시적 실패(F)를 세고 UNKNOWN(U)는 결함으로 검출했다고 가산하지 않는다. 결함이 있는 케이스가 U라면 recall의 FN이지만 발행을 안전하게 막은 것은 별도 계측한다. 중요한 지표:

$$
\mathrm{UnsafePass}=\frac{|\{d\in D_{\rm bad}\cup D_u:status(d)=P\}|}{|D_{\rm bad}|+|D_u|},
\quad
\mathrm{UnknownRate}=\frac{|\{d:status(d)=U\}|}{|D_{\rm all}|}.
$$

P/F/U는 pass/fail/unknown. 모든 분모 0은 NA. 정상 사례의 U는 오탐 F와 별개인 가용성 저하/미해결 상태로 기록한다. 결함 detection, 발행 차단, 오탐, 미판정은 교환 가능한 점수가 아니다. 승인 거부/오류가 잦으면 운영자의 무시를 유발할 수 있다는 가설은 실제 운영에서 별도 평가한다.

검사 지연은 t_finish−t_start [ms], 결과 전체 소비/파싱 포함. 첫 위반 출력 latency와 전체 검사 완료 latency 분리. Timeout은 제외하지 않고 timeout 수와 비율을 기록하며, 제한 τ를 넘긴 latency는 우측 검열된 관측이다. p95는 정렬한 n개 완결 latency의 ceil(0.95n)번째 값이라는 조건부 지표로 표시한다. 전체 SLA 위반율은 timeout을 포함한 실행 전체가 분모다. N번 반복은 독립적인 결함 N개가 아니다. cold/warm, 동시 발행 여부, graph 규모, 추론, 원천 읽기·네트워크·재시도 비용 분리. 공식 서비스의 제한·실패 근거: https://www.dbpedia.org/resources/sparql/ ; https://doi.org/10.3233/SW-243611 .

선택 검증의 성능 절감은 동일 paired snapshot에 대해

$$
S_i=T_{{full},i}-T_{{select},i}\ {\rm [ms]},\quad
m_i=|F_{{full},i}\setminus F_{{select},i}|.
$$

쌍별 S_i 분포, 중앙값, p95, 전량 fallback 비율을 기록한다. 기준 전체 검사에서 발견하지 못한 결함도 외부 D_bad 기준으로 기록한다. 사용자 지정 latency 상한과 허용 오탐/미판정률: not found; 임의 수치로 운영 판정선을 확정하지 않는다.

## 6. 이번 채팅에서 실제 실행한 반증 실험

### 6.1 작은 그래프에 대한 의도적 거짓 통과

일반본은 7/7 결함 검출 결과를 보고했으나 주입 결함이 검사와 대응되게 구성된 작은 fixture였다. 이번에는 별도의 12개 fixture, 정상 4개/결함 7개/조회 불완전 1개를 사용했다. 6개 개발 케이스, 6개 보류 케이스; 보류 분할은 다른 ID prefix이며 새로운 오류 형태를 사용한다. 검사와 fixture의 저자는 동일하여 진정한 blind holdout은 아니고, 기제 검증용 설계 holdout이다. 연구자만 아는 label을 외부 adjudication으로 모사하였다. 실제 프로젝트 결과를 대표하지 않는다.

검사 C는 10 triples라는 고정 baseline, S는 SHACL cardinality에 상당하는 제한된 SPARQL ASK(실제 SHACL 엔진 아님), Q는 (판정ID, accept, pass)라는 업무 질문의 행 비교, V는 test SHA≠target SHA 검사, H는 source 원문 바이트 SHA-256 일치, E는 실제 원문 JSON 파싱·대상 기대값 b·당시 관측시각·허용 reuse·간단한 판정 규칙·조회 부분 결과 여부를 비교한다. E에서 source bytes와 reuse 여부는 외부 fixture 인수로 공급한다. 시간 1/2/3은 가상의 순서 단위이며 실제 시간 간격이 아니다. shared-false-origin은 원천 bytes가 실제 시험 실패를 잘못 pass로 보고했다는 평가자 label이며 검증기에는 그 진실을 전달하지 않는다. partial-response는 응답 metadata의 시뮬레이션이지 실제 네트워크 timeout 실험이 아니다.

실행 환경 Python 3.13.5, RDFLib 7.5.0, x86_64; prepared queries 문서 https://rdflib.readthedocs.io/en/stable/intro_to_sparql/#prepared-queries . pySHACL 설치가 없어 S는 제한된 검사 대용이다.

| 분할 | 사례 | 정답 | triples | C | S | Q | V | H | E |
|---|---|---|---:|---|---|---|---|---|---|
| dev | clean | P | 10 | P | P | P | P | P | P |
| dev | missing-field (digest 제거+무관 filler) | F | 10 | P | F | P | P | F | F |
| dev | bad-digest | F | 10 | P | P | P | P | F | F |
| dev | wrong-source-content (정확한 해시, 원문 fail/그래프 pass) | F | 10 | P | P | P | P | P | F |
| dev | stale-test (다른 SHA, 무승인) | F | 10 | P | P | P | F | P | F |
| dev | valid-extension (허용 속성 추가) | P | 11 | F | P | P | P | P | P |
| hold | clean | P | 10 | P | P | P | P | P | P |
| hold | wrong-snapshot (그래프 대상과 시험 둘 다 old SHA) | F | 10 | P | P | P | P | P | F |
| hold | future-evidence (판정 뒤 획득한 source) | F | 10 | P | P | P | P | P | F |
| hold | shared-false-origin (원천·그래프 동시 오염) | F | 10 | P | P | P | P | P | P |
| hold | valid-reuse (승인된 이전 SHA 재사용) | P | 10 | P | P | P | F | P | P |
| hold | partial-response (완결성 미확인) | U | 10 | P | P | P | P | P | U |

출처: 본 문서 6.4의 실행 코드 및 직접 실행 출력. 사례별 P/F/U는 그 검사 범위에서의 판정이다.

| 검사 또는 비교군 | TP/7 결함 | FN | FP/4 정상 | 불완전 조회 1건의 결과 | recall |
|---|---:|---:|---:|---|---:|
| C (고정 건수 baseline) | 0 | 7 | 1 | P | 0% |
| S 단독 | 1 | 6 | 0 | P | 14.29% |
| Q 단독 | 0 | 7 | 0 | P | 0% |
| V 단독 | 1 | 6 | 1 | P | 14.29% |
| H 단독 | 2 | 5 | 0 | P | 28.57% |
| C+S+Q+V+H 중 하나라도 F | 3 | 4 | 2 | P | 42.86% |
| E (조건부 원천·시각 검사) | 6 | 1 | 0 | U | 85.71% |

Q는 의도적으로 좁은 긍정 CQ여서 주입 결함을 하나도 발견하지 못했다. 이것은 모든 CQ의 검출률이 0%라는 뜻이 아니다. H는 그래프의 원천 참조가 맞아도 원천 내용과 주장 간 의미가 불일치한 경우를 놓쳤다. C와 V를 무조건 hard gate로 추가하면 정상 extension/reuse도 차단한다. E는 개발 결함 4/4, 보류 결함 2/3을 검출했지만 **동일한 잘못된 원천과 그래프**는 여전히 통과했다. 1/8=12.5%의 unsafe pass(E; 7 결함+1 불완전 조회) 및 1/12=8.33%의 unknown rate. 이 수치는 본 합성 집합의 비율이고 모집단 오류율의 추정치가 아니다. 모든 결함을 검출한다는 일반화가 하나의 반례로 무효화된다는 점이 핵심이다. 동일 바이트·manifest에서 도출되는 관측만으로 shared-false-origin을 해결하는 것은 1.2의 구별 불가능성과 일치한다.

### 6.2 직접 측정한 검사별 latency

12개 fixture × 15회 = 각 검사 180회, 6종 합계 1,080회. seed 103으로 순서를 혼합했다. prepared query 실행, 결과 물질화, 원천 해시/JSON 검사는 해당 check 내부에서 포함했다. graph 생성 및 query parsing, 실제 네트워크·파일 fetch·서명 검증·보고서 작성은 제외했다. 측정은 warm in-memory wall-clock이다.

| 검사 | n [실행] | median [ms] | p95 [ms] |
|---|---:|---:|---:|
| C | 180 | 0.122 | 0.147 |
| S | 180 | 1.010 | 1.227 |
| Q | 180 | 0.084 | 0.110 |
| V | 180 | 0.087 | 0.112 |
| H | 180 | 0.074 | 0.100 |
| E | 180 | 0.135 | 0.167 |

반례의 효과 크기는 특정 fixture 생성에 의존하며 지연은 측정 장비에 의존한다. E의 작은 실행시간을 실제 원천 감사 비용으로 외삽하면 안 된다. 개별 median을 더해 전체 wall-clock이라고 하지 않는다. 공개 그래프 실측, 다중 query endpoint snapshot isolation, 실제 SHACL, 선택 검증 B5/B6, 원천 외부 독립 재시험, 통제된 cold latency: 미실행, 수치는 not found.

### 6.3 어떤 결과가 방법을 무효화하는가

- 엄격한 발행 동일성/결함 전수 탐지 주장: 알려진 중대한 결함이 P이면 해당 주장은 반증된다. 이번 E의 shared-false-origin이 바로 그 반례다. 독립 원천 검사조차 동일한 잘못된 기록을 공유한다면 경계 밖이라는 표시가 필요하다.
- count 고정 정책: 정상적인 데이터 확장/삭제를 실패로 판정하거나 동일 건수의 오염을 놓치면 판정 정책을 기각한다. 이번 결과에서 둘 다 관측되었다.
- 구조/CQ만의 합격 정책: 필수 evidence path를 제거했는데 동일 answer가 나오면 반증된다. 공개 BRINK paired graph에서 직접 비교하도록 한다.
- 모든 version 불일치=stale이라는 정책: 독립적으로 영향 없음이 보증된 과거 시험이나 역사적 질의를 reject하면 오탐이다. 반대로 내부 두 SHA가 같다는 이유만으로 old snapshot을 통과시키면 미검출이다. 이번 V에서 두 상황을 만들었다.
- digest와 citation 링크만으로 판정 복원 가능하다는 주장: 정확한 digest를 가진 원천이 주장을 반박하면 반증된다.
- Selective의 안전/비용 주장: 보류 변경에서 하나라도 전체 검사 실패를 놓치거나 전체 대비 일관된 시간 이득이 없으면 적용을 보류한다. 모든 U를 정상에서 제외해 성능을 올리는 방식은 금지한다. 독립 full oracle이 부실한 경우에도 안전성을 주장하지 않는다.
- 미확인/부분 조회를 PASS 처리하거나 여러 읽기 경로 버전이 섞여도 검출하지 못하면 발행 게이트로 사용할 수 없다.
- 보류 데이터를 보면서 shape 또는 CQ를 수정한 경우 그 자료는 개발 데이터로 전환하고 새 보류군을 마련한다. 외부 corpus/실제 프로젝트에 대한 독립 replication은 아직 수행하지 않았으므로 채택의 필요조건으로 둔다.

### 6.4 실행 코드 (완전 재현용, 별도 파일로 커밋하지 않음)

Python 3.13.5, rdflib==7.5.0. 아래를 d103critic.py로 저장한 뒤 python d103critic.py. 설치 및 SPARQL 문서: https://rdflib.readthedocs.io/en/stable/intro_to_sparql/ . 각 판정 flag는 동일하게 재현되어야 한다. latency는 부하에 따라 달라진다.

```python
from rdflib import Graph, Namespace, RDF, Literal
from rdflib.plugins.sparql import prepareQuery
from hashlib import sha256
from time import perf_counter_ns
from statistics import median
import random, json, math, platform, rdflib

X = Namespace('urn:critic:')
P = 'PREFIX x: <urn:critic:> '
Q = {k: prepareQuery(P+s) for k,s in {
    'C': 'SELECT (COUNT(*) AS ?n) WHERE {?s ?p ?o}',
    'S': '''ASK {
      VALUES (?type ?p) {
        (x:Decision x:target) (x:Decision x:test)
        (x:Decision x:outcome) (x:Decision x:source)
        (x:Test x:sha) (x:Test x:result) (x:Source x:digest)
      }
      ?s a ?type .
      FILTER(NOT EXISTS {?s ?p ?o} ||
             EXISTS {?s ?p ?o1,?o2 FILTER(!sameTerm(?o1,?o2))})
    }''',
    'Q': '''SELECT ?d ?o ?r WHERE {
      ?d a x:Decision; x:outcome ?o; x:test ?t .
      ?t a x:Test; x:result ?r
    }''',
    'V': '''ASK {
      ?d a x:Decision; x:target ?v; x:test ?t .
      ?t x:sha ?u . FILTER(?u != ?v)
    }''',
    'H': '''SELECT ?s ?h WHERE {
      ?d a x:Decision; x:source ?s .
      ?s a x:Source; x:digest ?h
    }''',
    'E': '''SELECT ?d ?v ?t ?u ?r ?o ?s ?h WHERE {
      ?d a x:Decision; x:target ?v; x:test ?t;
         x:outcome ?o; x:source ?s .
      ?t a x:Test; x:sha ?u; x:result ?r .
      ?s a x:Source; x:digest ?h
    }'''
}.items()}

def raw(sha='b', result='pass', seen=1):
    return json.dumps({'sha':sha,'result':result,'seen':seen},
                      sort_keys=True).encode()

def digest(b):
    return sha256(b).hexdigest()

def fixture(split, name, label):
    d,t,s = [X[split+i] for i in ('d','t','s')]
    g = Graph()
    body = raw()
    target = version = 'b'
    reuse = partial = False
    if name == 'wrong-source-content':
        body = raw(result='fail')
    if name == 'stale-test':
        version = 'a'
        body = raw(sha='a')
    if name == 'wrong-snapshot':
        target = version = 'a'
        body = raw(sha='a')
    if name == 'valid-reuse':
        version = 'a'
        body = raw(sha='a')
        reuse = True
    if name == 'future-evidence':
        body = raw(seen=3)
    if name == 'partial-response':
        partial = True
    # shared-false-origin:
    # bytes and manifest agree; independent adjudicator saw fail.
    for a,b,c in [
        (d,RDF.type,X.Decision),
        (d,X.target,Literal(target)),
        (d,X.test,t),
        (d,X.outcome,Literal('accept')),
        (d,X.source,s),
        (t,RDF.type,X.Test),
        (t,X.sha,Literal(version)),
        (t,X.result,Literal('pass')),
        (s,RDF.type,X.Source),
        (s,X.digest,Literal(digest(body)))
    ]:
        g.add((a,b,c))
    if name == 'missing-field':
        g.remove((s,X.digest,None))
        g.add((s,X.note,Literal('filler')))
    if name == 'bad-digest':
        g.set((s,X.digest,Literal('wrong')))
    if name == 'valid-extension':
        g.add((d,X.note,Literal('approved extension')))
    return g,d,t,s,body,reuse,partial,label

def check(k,f):
    g,d,t,s,b,reuse,partial,_ = f
    a = g.query(Q[k])
    rows = list(a) if k not in ('S','V') else []
    if k == 'C':
        return 'F' if int(rows[0][0]) != 10 else 'P'
    if k in ('S','V'):
        return 'F' if bool(a) else 'P'
    if k == 'Q':
        return 'P' if rows == [(d,Literal('accept'),
                               Literal('pass'))] else 'F'
    if k == 'H':
        return 'P' if rows == [(s,Literal(digest(b)))] else 'F'
    if partial:
        return 'U' # simulated transport metadata
    if len(rows) != 1:
        return 'F'
    dd,v,tt,u,r,o,ss,h = rows[0]
    orig = json.loads(b)
    return 'P' if (
        dd == d and tt == t and ss == s and str(v) == 'b'
        and str(h) == digest(b) and str(u) == orig['sha']
        and str(r) == orig['result']
        and str(o) == ('accept' if orig['result'] == 'pass'
                       else 'reject')
        and orig['seen'] <= 2
        and (u == v or reuse)
    ) else 'F'

cases = [
    ('dev','clean','P'),
    ('dev','missing-field','F'),
    ('dev','bad-digest','F'),
    ('dev','wrong-source-content','F'),
    ('dev','stale-test','F'),
    ('dev','valid-extension','P'),
    ('hold','clean','P'),
    ('hold','wrong-snapshot','F'),
    ('hold','future-evidence','F'),
    ('hold','shared-false-origin','F'),
    ('hold','valid-reuse','P'),
    ('hold','partial-response','U')
]
fs = [fixture(*c) for c in cases]
ks = list(Q)
for c,f in zip(cases,fs):
    print(*c,len(f[0]),*[check(k,f) for k in ks])

work = [(i,k) for i in range(len(fs))
        for k in ks for _ in range(15)]
random.Random(103).shuffle(work)
times = {k:[] for k in ks}
for i,k in work:
    a = perf_counter_ns()
    check(k,fs[i])
    times[k].append((perf_counter_ns()-a)/1e6)
print(platform.python_version(),rdflib.__version__,platform.machine())
for k,v in times.items():
    print(k,len(v),round(median(v),3),
          round(sorted(v)[math.ceil(.95*len(v))-1],3))
```

코드는 실행한 버전의 로직과 동일하며 공백과 줄바꿈만 정리했다. 모든 사례에 서로 독립적인 실제 파일이 있는 것은 아니며 dev 및 hold의 ID는 각 분할 안에서 재사용한다. S는 min/max cardinality에 해당하는 proxy이며 class 전체·datatype·재귀 constraint를 구현하지 않았다. E는 예제 literal 값 비교, SHA-256, 가상의 시간 및 reuse flag에 한정된다. 실제로 source 서명 검증이나 independent reproduction을 수행하지 않는다. 전체 그래프의 모든 사실을 검증했다는 의미를 갖지 않는다.

## 7. 프로젝트 적용 시 달라지는 판정 계약

[제안] 화면의 단일 초록 표시를 다음과 같이 분리한다. (i) 실제 발행물 identity 및 완결 조회, (ii) 기대 레코드와 필수 구조, (iii) CQ 답과 증거 역할, (iv) 현재 대상에 대한 유효성, (v) 당시 판정의 기록 복원, (vi) source 진실성의 독립 확인 여부. 각 영역의 상태와 범위를 저장한다. 모르는 진실이 있다는 사실을 숨기지 않는다. 과거 승인 자체를 지우지 않고 새 변경이 어느 근거를 무효화하거나 영향 없음으로 증빙했는지 표시한다.

선택 재검증은 전체 검사와 함께 그림자 실행(shadow mode)으로 먼저 평가한다. 실제 source 독립성, 검증 SLA와 중대한 결함 정의가 확정되기 전에는 현재 그래프 전체의 신뢰성을 수치로 광고하지 않는다. 일반본의 미니 실험 7/7와 이번 6/7은 서로 다른 주입 조건이므로 직접 우열 비교할 수 없다. 이번 결과는 일반본의 관측 범위를 넓히는 반례이다.

조사 한계: 공개 자료의 대형 다운로드 및 재현은 수행하지 않았다. 최신 EMERGE의 정정 공지와 실제 데이터 차의 독립 대조도 하지 않았다. 원문에 대한 접근 제한은 0.1에 기재했다. 실제 프로젝트 schema, 별도 원천 API의 완전성, 사용자 승인 정책을 임의로 확정하지 않았다. 실제 운영 지연, 전체 recall 및 선택 검증 우월성은 not found. 확립된 의미론·특정 관측 결과·운영 관행과 우리 적용 가설을 구분했다.

## 8. 이 시각이 우리 경우에 바꾸는 것 — 권고와 출처 대응표

| 바꿀 점 (제안) | 반대 증거 / 출처 URL |
|---|---|
| R1. 개수 통과를 완전성으로 해석 금지. 독립 기대 ID 및 범위와 관측된 의무로 비교 | https://doi.org/10.3233/SW-190344 ; https://exascale.info/assets/pdf/luggen2019iswc.pdf |
| R2. shape 적합과 대상 coverage를 분리. 예외·허용 복수값과 정상 변경을 대조군으로 추가 | https://www.w3.org/TR/shacl/ ; https://doi.org/10.3233/SW-243611 ; https://doi.org/10.1016/j.websem.2022.100721 |
| R3. CQ의 정답뿐 아니라 실제 필수 근거 path 검증. 추론기 자체의 반례 시험도 수행 | https://arxiv.org/html/2508.08344v4 ; https://doi.org/10.1007/s10664-026-10810-w |
| R4. HTTP 성공/버전 문자열 대신 완결 응답, immutable digest와 누락된 이벤트 확인 | https://www.dbpedia.org/resources/sparql/ ; https://wikitech.wikimedia.org/wiki/Wikidata_query_service/Runbook ; https://doi.org/10.3233/SW-170254 |
| R5. 동일 태그의 재발행을 막거나 새 불변 ID 부여. 레이블·예측을 함께 다시 검증 | https://huggingface.co/datasets/klimzaporojets/emerge-benchmark |
| R6. 원천의 역사적 정합성과 현재 대상 유효성을 분리. 입증된 비간섭이 있으면 옛 근거 재사용 허용 | https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches ; https://doi.org/10.1109/32.689399 |
| R7. 해시 검사를 원문 주장 지원 및 신뢰 경계 감사로 보완. LLM 사후 설명을 실제 판정 이유로 단정 금지 | https://slsa.dev/spec/v1.2/threats ; https://aclanthology.org/2023.findings-emnlp.467/ ; https://proceedings.neurips.cc/paper_files/paper/2023/hash/ed3fea9033a80fea1376299fa7863f4a-Abstract-Conference.html |
| R8. 결함뿐 아니라 정상 변형, 조회 불완전, 동시 오염도 독립 label로 주입하고 unknown/unsafe pass를 기록 | https://doi.org/10.1007/s10664-026-10810-w ; https://huggingface.co/datasets/ZDZR/BRINK-family ; https://www.wsdm-cup-2017.org/vandalism-detection.html ; 본문 6절 자체 반증 실험 |
| R9. 선택 검증이 이득이고 안전하다는 가정 금지. 독립 full oracle과 paired latency, 누락 0 조건을 평가 | https://doi.org/10.1016/j.infsof.2009.07.001 ; https://doi.org/10.1109/32.689399 |
| R10. 직접 소프트웨어 판정 스냅숏 벤치마크 및 독립 holdout이 확보될 때까지 제한적 검증 성공만 표시 | 직접 통합 benchmark not found; 공개 인접 근거 https://doi.org/10.3233/SW-243611 ; https://arxiv.org/abs/2507.03617 ; 본문 1.2, 6절 |
