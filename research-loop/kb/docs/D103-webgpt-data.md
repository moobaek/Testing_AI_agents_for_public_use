---
id: D103-webgpt-data
question_id: D103
domain: development-management
source: webgpt-data
title: 지식 그래프 적재 영수증과 종단 질의의 검증력
origin: platform_all/factory_automation_mvp_web/claude/vcca-decisions-apply-v932-20261110.md — 저장 수는 확인했지만 직접 질의는 못 한 한계
---
# D103 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# D103 연구 보고서 — 공개 데이터로 발행 그래프의 내용 검증을 시험하는 방법

조사일: 2026-11-29. 관점: 재사용 가능한 데이터, 정답 인스턴스, 공개 코드, 재현 패키지, 대회 및 실제 발행 결함. 일반 설계론의 반복은 제외한다.

## 0. 결론 및 기존 조사와의 차이

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/D103/webgpt.md 를 GitHub 플러그인으로 읽었다(읽은 blob SHA: 143eb9bcc841195599c5bd139cf22f7c8676c01c). 기존 보고서의 BEAR, WikiFactDiff, WikiKG90Mv2, Trav-SHACL, RDFUnit, CQ/SPARQL-OWL, ROBOT 및 합성 34-triple 실험을 재서술하지 않고, 다른 자료를 우선한다. 표준은 실험 인터페이스의 정의에 필요한 범위에서만 다시 사용한다.

**핵심 결론(본 보고서 권고):** 발행 후 SPARQL 질의를 실제로 수행했다는 사실보다, 그 응답을 그래프 외부에 동결한 기대 결과와 비교했는지가 중요하다. 공개 재현 자료는 크게 네 층으로 나누어 활용한다.

| 자료 유형 | 우선 선택 | 무엇을 입증할 수 있는가 | 무엇은 입증하지 못하는가 | 근거 URL |
|---|---|---|---|---|
| 표준 정답이 있는 전후 그래프 | W3C SPARQL Update test suite | 갱신의 정확한 결과, 이전 그래프 재발행 및 부분 갱신의 검출 | 업무적으로 올바른 의사결정 | https://w3c.github.io/rdf-tests/sparql/sparql11/index-sparql11-update.html |
| 발행 이력과 실제 결함 | Software Heritage Graph Dataset, DBpedia Archivo | 알려진 edge 누락, 버전별 보고서 재조회, 발행 동일성과 원천 복원 | 모든 실제 누락의 완전한 정답 | https://docs.softwareheritage.org/devel/swh-dataset/graph/dataset.html ; https://github.com/dbpedia/archivo |
| 개발 의미가 있는 독립 자료 | SEOSS 33, SWE-bench | 이슈-변경-시험의 원천 레코드 및 기대 관계를 재구성 | 전체 리뷰 판단 이유와 미기록 추적 관계 | https://doi.org/10.7910/DVN/PDDZ4Q ; https://www.swebench.com/original.html |
| 시간·성능과 재현 도구 | WDVC-16, RDF4J, SPB, OpenCitations | 당시 정보 제약, 선택 검증, 부하와 이력 복원 | 우리 제품의 검출률·지연에 대한 보편 수치 | https://www.wsdm-cup-2017.org/vandalism-detection.html ; https://rdf4j.org/documentation/programming/shacl/ ; https://ldbcouncil.org/benchmarks/spb/ ; https://opencitations.github.io/time-agnostic-library/ |

근거 구분: **확립** = 표준 의미론 또는 실제 공개 정답/측정; **실무 사례** = 실제 도구·공개 운영 프로젝트에서 확인된 구현(전체 산업에서의 보급률을 뜻하지 않음); **제한적/논쟁적** = 간접 라벨, 정답 불완전성, 성능 전이 또는 인과적 복원에 관한 과도한 해석; **제안** = D103에 맞춰 선택한 자체 실험 및 계약. 외부 자료를 기반으로 한 권고는 외부 결과와 동일하지 않다.

조사 방법: 일반 채팅의 웹 검색으로 W3C 갱신 적합성, RDF 아카이브, 공개 소프트웨어 그래프의 발행 오류, 소프트웨어 traceability 데이터, 시간 분리 대회 및 부하 벤치마크를 탐색하고 원 제작자의 논문·공식 배포 문서·소스 파일을 대조했다. W3C의 작은 테스트 원본 파일과 manifest는 GitHub 플러그인으로 직접 읽고, 동등한 triple을 로컬에서 재구성하여 실제 실행했다(§6). 대규모 아카이브 파일 전체의 다운로드, 현재 시스템에 대한 연결 및 독립 검증은 하지 않았다. SEOSS 논문의 PMC 직접 열기는 CAPTCHA였지만 검색에 노출된 본문 표와 저자 Dataverse 레코드를 확인했다. WDVC Zenodo 직접 열기는 실패했으며 대회 공식 파일 안내 및 데이터 카탈로그에서 확인했다. 라이선스가 불명확한 항목은 재배포 가능하다고 가정하지 않는다. not found는 이번 조사에서 근거를 확인하지 못했다는 뜻이다.

## 1. (a) 공개 자료에서 무엇을 검증해야 하는가

가정: 제품 그래프는 RDF/SPARQL 1.1로 조회할 수 있으며, 원천 Git/이슈/시험/리뷰/산출물 저장소에는 최소한 불변 ID 또는 revision이 있다. 실제 프로젝트의 스키마, 원천 전체 및 허용 지연 시간은 제공되지 않았으므로 아래 어휘와 실험 정책은 제안이다. 표준 RDF graph/dataset의 의미는 https://www.w3.org/TR/rdf11-concepts/ , 질의 결과 의미는 https://www.w3.org/TR/sparql11-query/ 에 따른다.

공개 자료의 원래 관측 단위를 바꾸어 성능 수치를 혼합하지 않는다.

| 관측 단위 | 기대값을 제공하는 독립 자료 | 판정 시점에서 알 수 있는 정보 | 사후에만 쓰는 정보 |
|---|---|---|---|
| W3C 갱신 사례 1건 | pre 파일, update 요청, 별도 post 파일 | pre와 요청, 발행 대상 버전, 미리 고정된 검사 | post 정답(검증기 설계의 개발 단계에는 공개되지만 실제 평가 시 oracle 담당자만 제공) |
| SWH 발행 그래프의 edge 1개 | 원천 snapshot/branch/revision 조회, 별도 export, 공식 erratum | 해당 crawl 관측 시점과 기대 발행 scope | 사후 알려진 export 결함 |
| SEOSS 이슈-commit 연결 1개 | SQLite 관계 테이블과 원천 commit 메시지 | cutoff까지 기록 및 관측된 이슈·commit | 사후 링크, 이후 이슈 상태 |
| SWE-bench 인스턴스 1건 | base_commit, test_patch, FAIL_TO_PASS/PASS_TO_PASS | 해당 개발/검증 단계까지 공개된 코드와 실제 테스트 입력 | 미래 patch 및 숨겨 둔 판정 정답 |
| WDVC revision 1건 | revision XML 및 별도 rollback 라벨 | 해당 revision과 과거 관측치 | 이후 rollback 라벨 |
| OpenCitations entity snapshot 1건 | 연속 이력 및 source/agent/time | cutoff까지 보존된 이력 | 이후 수정·병합 |

각 행의 자료 출처: https://www.w3.org/2009/sparql/docs/tests/README.html ; https://docs.softwareheritage.org/devel/swh-dataset/graph/dataset.html ; https://doi.org/10.1016/j.dib.2019.104005 ; https://huggingface.co/datasets/princeton-nlp/SWE-bench/blob/main/README.md ; https://www.wsdm-cup-2017.org/vandalism-detection.html ; https://zenodo.org/records/20970244 .

제안 정의: target snapshot v, source cutoff t_c, 실제 관측 t_seen, 검사 시각 t_a, 원래 판정 시각 t_d, 기대 그래프 E_v, 관측 그래프 G_v, 외부 기대 업무 행 R_q(v). E_v는 공개 benchmark에서는 별도 post 파일/SQLite에서 산출하며 운영에서는 생성기와 독립된 manifest를 사용한다. 검증 대상 v가 명시되지 않았거나 원천을 읽지 못하면 UNKNOWN으로 한다. 미래 정답은 사후 평가에만 사용한다. 과거 판단 기록의 복원과 현재 target에서의 유효성을 구분한다. 출처 모델의 표준은 https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/prov-constraints/ 이며 시점 누출 통제의 실제 사례는 WDVC 대회 규칙 https://www.wsdm-cup-2017.org/vandalism-detection.html 이다.

## 2. (b) 측정 규약 — 공개 정답에서 실제 실행 가능한 검사

제안: 아래 K는 일반 조사와 대응시키되 공개 fixture가 지원하는 범위에 한정한다. W3C SPARQL의 집합/다중집합 의미론 및 SHACL 제약 정의는 https://www.w3.org/TR/sparql11-query/ ; https://www.w3.org/TR/shacl/ ; 시험 manifest 규격은 https://www.w3.org/2009/sparql/docs/tests/README.html .

| 검사 | 측정값과 기준 | 공개 정답 | 사각지대 |
|---|---|---|---|
| C0 전체 건수 | COUNT(*) = 기대 triple 수 | W3C post | 같은 건수의 오연결 및 stale |
| C1 술어/타입별 건수와 ID | GROUP BY, COUNT(DISTINCT), 외부 목록과 차집합 | W3C post, SEOSS 원천 행 | 같은 키에 잘못된 내용 |
| C2 shape | 위반 focus/constraint, 미검사 대상 | Archivo SHACL 보고서, 표준 SHACL suite(기존 조사) | 전체 노드 소실, 올바른 타입의 오연결 |
| C3 CQ | 기대 결과와 actual binding 차집합 | W3C 쿼리 결과, SEOSS SQL 독립 oracle | CQ가 관찰하지 않는 사실 |
| C4 delta/version | 새 추가가 모두 존재, 삭제가 남지 않음, source revision 대조 | W3C pre/post, OpenCitations, SWH | 변경 범위 밖 오염, 메타만 최신인 스냅숏 |
| C5 전체 대조/원천 복원 | 정확 RDF 내용, 원천 ID·해시·대상·시점 재확인 및 규칙 재실행 | W3C post, SWH source ID, SWE-bench 시험 | oracle의 공통 오류 및 사람의 미기록 이유 |

### 2.1 집합과 검사 의무 지표(본 보고서 제안)

E_v와 G_v를 같은 범위의 RDF triple 집합으로 비교한다. 명명 그래프를 쓰면 graph IRI를 포함한 quad로 통일한다. Blank node가 있는 자료에는 graph isomorphism 또는 RDFC-1.0을 적용한다(https://www.w3.org/TR/rdf-canon/). RDF term의 datatype, language tag, IRI를 문자열 값으로만 비교하지 않는다.

$$
C(E,G)=|E ∩ G|/|E|,   X(E,G)=|G ∖ E|/|G|
$$

C는 기대 사실의 포함률, X는 예상 밖 사실의 비율(무차원); 분자와 분모는 triple 또는 quad 개수. 빈 분모는 NA로 표시. C와 X는 실제 세계 완전성이 아니라 동결 oracle에 대한 일치도를 의미한다. 타입별 레코드는 (type, stableID, revision) 집합으로 별도 계산한다. Count baseline은 n(G)−n(E) [개], 0이라고 집합 동일성을 보장하지 않는다.

$$
A_v=E_v ∖ E_{v-1},   D_v=E_{v-1} ∖ E_v
$$
$$
MissingAdd_v=|A_v ∖ G_v|,   ResidualDelete_v=|D_v ∩ G_v|
$$

두 값의 단위는 triple [개]. 변경이 실제 반영됐는지 판정하려면 두 값이 모두 0이어야 한다. 단, 변화가 없는 사실의 오염은 이 검사로는 검출되지 않는다. 이러한 검사 구조는 W3C Update의 pre/post 별도 정답 제공 방식과 직접 연결된다(https://w3c.github.io/rdf-tests/sparql/sparql11/index-sparql11-update.html). 정상 승인 삭제는 D에 포함되고 오류로 분류하지 않는다.

CQ q의 결과를 R_q(기대), Q_q(관측)라 하고 아래로 기록한다.

$$
Miss_q=|R_q ∖ Q_q|,   Extra_q=|Q_q ∖ R_q|
$$

단위는 바인딩 행 [개]; 집합이 목적일 때 DISTINCT를 사용한다. 다중집합이 목적이면 각 행 r의 multiplicity m_R(r), m_Q(r)를 비교하여 ∑ max(m_R−m_Q,0) 및 역방향을 사용한다. ORDER BY를 계약한 결과만 순서도 비교한다. 표준: https://www.w3.org/TR/sparql11-query/#solutionModifiers . ASK 하나만 true인 것은 해당 존재성 질문만 확인한다.

Shape coverage = 실제 검사된 고유 (focus, constraintID) 쌍 수 / 독립 기대 쌍 수; violation rate = 위반한 고유 쌍 수 / 실제 검사된 쌍 수. report row와 위반 쌍을 구분한다. report가 잘렸으면 누락된 위반의 수는 UNKNOWN이며 단순 0으로 해석하지 않는다. SHACL 보고서 https://www.w3.org/TR/shacl/#validation-report ; RDF4J의 실제 report limit https://rdf4j.org/documentation/programming/shacl/ .

시점과 출처(제안): 근거 의무 집합 O={(decision, sourceRole, stableID, expectedRevision, expectedDigest, targetRevision)}. 각 o에 대해 actual revision과 digest, source 존재, t_seen≤t_d를 각각 대조한다. stale rate = stale로 판정된 의무 / revision을 확인한 의무; unknown rate = 확인 불능 의무 / 전체 필수 의무; historical replay rate = 당시 입력과 결정 규칙으로 정확히 결과를 재계산한 판정 / 재계산을 요구하는 판정. 단위는 각각 근거 의무 [건], 판정 [건], 비율. source URL을 재조회할 수 없는 것은 현재 판정의 false evidence로 단정하지 않고 UNKNOWN으로 별도 표시한다. source age = t_a−t_seen [s]는 정보 수집 이후 경과시간이지 정오 판정이 아니다. 범용 허용 TTL 및 replay 기준치: not found. OpenCitations처럼 entity 이력에서 source/time을 보존하는 모델은 구현 참고 자료다(https://zenodo.org/records/20970244).

## 3. (c,d) 핵심 공개 데이터 카탈로그

### 3.1 W3C RDF/SPARQL Test Suites — 가장 작은 정확 정답 자료 (P0)

- 제작 주체/연도: W3C SPARQL Working Group의 SPARQL 1.1 시험(2013 권고안 관련), RDF Test Curation Community Group 관리. 자료 설명 https://w3c.github.io/rdf-tests/ ; https://www.w3.org/2009/sparql/docs/tests/README.html .
- 취득: git clone https://github.com/w3c/rdf-tests.git ; 또는 https://github.com/w3c/rdf-tests/tree/main/sparql/sparql11/delete-insert 에서 manifest.ttl, pre.ttl, update.ru, post.ttl을 개별 취득한다. query/UPDATE/결과 포맷 테스트도 별도 제공한다. 배포 조건: W3C Test Suite License 또는 W3C 3-clause BSD License(택일), https://w3c.github.io/rdf-tests/sparql/sparql11/ .
- 규모: 전체 저장소의 고정된 총 파일 수/바이트: not found(변경 가능). 이번에 직접 확인한 delete-insert manifest에는 17개 항목이 있으며 negative syntax test도 포함한다. 실행한 3개 UpdateEvaluationTest의 pre/post 크기는 9→9, 9→7, 4→4 triples(원본에서 계산). https://github.com/w3c/rdf-tests/blob/main/sparql/sparql11/delete-insert/manifest.ttl .
- 검증 가능: 정상 갱신, 동일 건수 교체, 삭제, 예상 결과 비교, 갱신 중 자신의 쓰기를 다시 읽어 누적 변경하는 오류의 검출. 표준 query 결과 파일은 쿼리 엔진의 정답 검증에 이용할 수 있다.
- 알려진 한계: 테스트는 특정 SPARQL 기능을 확인하기 위한 작은 인공 데이터이지 운영 데이터 분포가 아니다. pre/post가 별도 파일인 것이 장점이나 원천의 실제 의미나 리뷰 결정 정답은 없다. 부정 구문 시험을 결함 snapshot의 recall 분모에 넣으면 안 된다. 새 릴리스에 따라 test manifest가 변경될 수 있으므로 commit/blob 고정. 명명 그래프·blank node·entailment를 별도로 시험한다.
- 의도적 stale/incomplete 자료 여부: 원래 pre/post는 정답 데이터다. 이전 상태를 현재 발행으로 제시하거나 update의 일부를 반영하지 않는 것은 본 연구의 명시적 mutation이며 W3C가 결함 라벨을 붙인 발행 장애 사례는 아니다.

### 3.2 Software Heritage Graph Dataset — 실제 누락 발행 사례 (P1)

Pietri, Spinellis, Zacchiroli (2019), The Software Heritage Graph Dataset: Public Software Development Under One Roof, IEEE/ACM MSR 2019, pp. 138–142, https://doi.org/10.1109/MSR.2019.00030 ; 공식 발표 https://www.softwareheritage.org/2019/06/06/announcing-the-software-heritage-graph-dataset/ .

- 내용: 소스 파일 내용의 식별자, 디렉터리, revision, release, crawl에서 관측한 snapshot/branch를 연결한 중복 제거 Merkle DAG. 원본 파일 내용은 graph dataset 자체가 아니라 archive API에서 별도로 읽는다. 소프트웨어 원천의 보존 및 재조회 관점에 적합하다.
- 접근: 공개 데이터 목록 https://docs.softwareheritage.org/devel/swh-dataset/graph/dataset.html ; AWS https://registry.opendata.aws/software-heritage/ ; 예: aws s3 cp s3://softwareheritage/graph/2024-08-23-popular-500-python/orc/ ./swh/ --recursive --no-sign-request . Athena의 쿼리 비용/환경은 별도이며 전체 자료를 첫 시험으로 다운로드할 이유는 없다.
- 라이선스: 내부 graph 구조는 CC BY 4.0. 코드 파일 자체는 포함되지 않으며 그 내용의 원 라이선스를 따로 확인한다. archive 윤리 지침과 bulk access 조건 적용, https://registry.opendata.aws/software-heritage/ .
- 크기(공식 버전 목록의 node/edge 및 파일 단위):

| 버전 | 노드 [개] | 간선 [개] | 크기/제한 |
|---|---:|---:|---|
| 2020-05-20 | 17,075,708,289 | 203,351,589,619 | compressed, deprecated |
| 2020-12-15 | 19,330,739,526 | 213,848,749,638 | CSV 또는 compressed |
| 2022-12-07 | 27,397,574,122 | 416,565,871,870 | ORC 13 TiB, compressed 7.1 TiB |
| 2024-08-23-popular-500-python | 60,286,526 | 1,630,768,493 | ORC 36 GiB, compressed 23 GiB |
| 2025-10-08 | 53,529,848,761 | 1,003,518,287,197 | ORC 30 TiB, compressed 15 TiB |

전체 표 및 errata: https://docs.softwareheritage.org/devel/swh-dataset/graph/dataset.html . Teaser는 인기 프로젝트에서 선택된 부분 그래프다. 버전 간 포함 범위와 추출 방법이 동일하지 않으면 간선 수 차이를 결함으로 해석할 수 없다.

**이번 관점의 가장 중요한 실제 결함:** 공식 문서에 2020-05-20 export에서 snapshot edge가 누락된 문제가 기록되어 폐기 대상으로 표시되어 있다. 2022-12-07 export에는 작성자/커미터 시각이 Europe/Paris 시간대 기준 1~2시간 앞당겨진 오류가 기록되어 있다. 또 일부 버전은 그래프 압축 파일과 인덱스가 필요한 크기보다 40% 더 컸으나 내용의 정확성에는 영향이 없었다는 공지가 있다. 2025-10-08 발행 당일 재업로드 사례도 문서에 명시되어 있다. 출처: https://docs.softwareheritage.org/devel/swh-dataset/graph/dataset.html .

이 세 사건은 서로 다른 검사 필요성을 보여준다(본 보고서 해석): 누락 간선은 edge completeness/CQ, 잘못된 시간은 시점 검증, 비효율 압축은 물리 크기/지연 계측의 문제다. 파일 바이트 크기만 보고 내용이 잘못됐다고 판단하면 정상 내용에도 실패를 낼 수 있다. 공식 2020 결함 edge별 독립 정답 목록 및 결함 개수, 동일 cutoff의 수정본, 검사별 탐지율/지연: not found. 따라서 해당 버전을 실제 장애 양성 사례로 쓸 수는 있으나 전체 recall 정답 자료라고 과장하지 않는다. 후속 버전과 비교할 때 신규 crawl에 의해 생성된 edge를 오류로 표시하면 안 된다.

### 3.3 DBpedia Archivo — 발행 버전마다 독립 소비자가 확인할 수 있는 보고서 (P1)

Johannes Frey, Denis Streitmatter, Fabian Götz, Sebastian Hellmann, Natanael Arndt (2020), DBpedia Archivo: A Web-Scale Interface for Ontology Archiving Under Consumer-Oriented Aspects, SEMANTiCS 2020, LNCS 12378, pp.19–35, https://doi.org/10.1007/978-3-030-59833-4_2 ; https://archivo.tools.dbpedia.org/about .

- 접근: https://archivo.tools.dbpedia.org/list 에서 ontology와 개별 버전 선택. https://archivo.tools.dbpedia.org/api 의 o, v(timestamp), f(ttl/owl/nt), dev 파라미터로 다운로드. 최신 별칭 대신 timestamp로 고정한다. 일괄 다운로드용 컬렉션: https://databus.dbpedia.org/jfrey/collections/archivo-latest-ontology-snapshots ; 코드 https://github.com/dbpedia/archivo .
- 재현 자료: 원본 및 parsed RDF, license 관련 SHACL report, LODE 관련 report, OOPS 보고서, reasoner consistency, metadata JSON, 추가/삭제 axiom 파일을 버전별로 제공한다. 저장소의 paper-supplement, shacl-library, tests 폴더를 참고한다. https://github.com/dbpedia/archivo .
- 라이선스: 저장소 LICENSE에서 GNU AGPL v3를 직접 확인했다(https://github.com/dbpedia/archivo/blob/master/LICENSE). 수집된 ontology에는 각 원천별 라이선스가 적용된다. 별점이 없거나 명확한 권리표시가 없는 항목은 자동 재배포 금지; 모든 데이터의 단일 라이선스: not found.
- 크기: 공식 목록 조회 결과 중 한 시점 1,899개 ontology, 다른 도메인 alias의 캐시에는 2,010개로 표시되어 있었다. 이를 동일 시각의 확정 통계로 합치지 않는다. 목록에 공개된 The DBpedia Archivo Test Ontology는 latest timestamp 2020.09.30-155722, semantic version 1.0.2, 8 triples. Cinelab 329 triples, Juso Ontology 841 triples의 항목도 확인했다. https://archivo.tools.dbpedia.org/list ; https://archivo.dbpedia.org/list . 공식 설명의 과거 850개 이상/3.4M triples 이상이라는 규모는 별도 시점의 기록(https://www.dbpedia.org/resources/archivo/). 아카이브 전체 고정 압축 크기: not found.
- 검증 가능: 버전별 report가 같은 버전의 데이터와 맞는지, 정상 ontology가 과거 revision으로 잘못 연결되었는지, license 필수 선언 누락을 검사할 수 있다. 8-triple test ontology를 출발점으로 old/new timestamp를 직접 확보한 후 실험한다(이번 실행에서는 해당 원본 파일 전체 미다운로드).
- 제한: 별 4개는 최소 사용 가능성에 대한 척도이지 높은 의미 품질의 보증이 아니라는 운영자 설명이 있다(https://archivo.tools.dbpedia.org/list). 주로 TBox/ontology metadata 검증으로 ABox 업무 CQ 정답은 없다. 크롤링 확인 주기는 발행과 수집 시점 차이를 만든다. 운영 페이지는 일반 ontology 8시간마다 확인한다고 명시한다(https://archivo.dbpedia.org/list). 이는 모든 변경을 8시간 이내 발견한다는 보증이나 우리 서비스 stale TTL이 아니다. 동일 버전에서 source IRI가 라이선스를 누락한 경우를 보고서로 추적할 수 있지만 intentional mutant의 전체 목록은 not found.

### 3.4 SEOSS 33 — 우리 이슈-변경 연결과 가장 가까운 원천 데이터 (P1)

Michael Rath, Patrick Mäder (2019), The SEOSS 33 dataset — Requirements, bug reports, code history, and trace links for entire projects, Data in Brief 25, 104005, https://doi.org/10.1016/j.dib.2019.104005 ; 공개 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC6557728/ .

- 취득: Harvard Dataverse V1.1, https://doi.org/10.7910/DVN/PDDZ4Q . 각 프로젝트 .sqlite3.bz2와 projects.csv를 제공하며 전체 ZIP 378.4 MB, Archiva 단일 압축 2.7 MB, Axis2 7.4 MB(배포 페이지 표시). CC0 1.0, 출처 인용 권고. bzip2 -dk archiva.sqlite3.bz2 후 SQLite로 읽고 원천 메타의 URL·HEAD와 테이블 schema를 기록한다.
- 규모: 논문 약 30만 issue tracker artifact, 약 35만 VCS artifact, 약 20만 추적 링크, 33 프로젝트. Archiva 1,929 issues / 8,006 changesets / 510 issue links / 2,275 issue-to-changeset links, 162개월. Axis2 5,796 issues / 31,114 changesets / 484 issue links / 2,609 issue-to-changeset links, 164개월. 논문 Table 2, https://pmc.ncbi.nlm.nih.gov/articles/PMC6557728/ . issue-to-changeset 링크 수와 연결된 changeset 비율의 분모를 혼용하지 않는다.
- 실제 정답의 성격: 저자들은 commit message의 Jira 식별자를 탐색해 추적 링크를 만드는 heuristic을 사용했다. 프로젝트마다 issue와 연결된 changeset 비율이 크게 다르며 논문은 Errai 약 8%, Hadoop 약 97%를 예로 든다. 이는 연결 여부의 관측 비율이지 추적 링크의 정확도·recall이 아니다. https://pmc.ncbi.nlm.nih.gov/articles/PMC6557728/ .
- 내용: issue, issue_link, issue_comment, issue_fix_version, change_set, change_set_link, code_change, meta 등을 포함. commit hash 및 변경 파일 경로로 원래 소스에 접근할 수 있으나 소스 파일 내용 자체는 저장하지 않는다(논문의 데이터 수집/후처리 절). 요구사항으로 쓸 feature issue, 결함, 변경, 영향 파일의 ABox CQ를 구축할 수 있다.
- 중요한 한계: 사후 수집한 issue의 현재 상태·설명을 단순 생성 시각 필터로 잘라 과거의 상태라고 간주할 수 없다. 완전한 필드별 변경 이력과 인간 판정 이유, 실제 모든 test run/review approval/artifact digest의 정답은 not found. 원천 commit 자체의 누락 추적 링크는 source-grounded 표본 수동 확인이 필요하다. 모든 link가 사람 검증을 받은 gold standard라는 주장 금지. 코드/이슈 원문을 별도 배포하면 원천의 권리 및 개인정보 처리도 별도로 검토한다.
- 의도적으로 stale/incomplete인 자료: 원 배포에 별도 fault-labelled graph snapshot 세트는 not found. 프로젝트·기간별 원천 SQL 결과를 동결하고 RDF 변환 뒤 candidate에서만 edge/record를 제거하는 방식이 적합하다. commit cutoff는 timestamp뿐 아니라 reachable commit 범위를 함께 사용한다.

실행 제안: sqlite3 archiva.sqlite3 에서 .schema change_set_link, .schema issue, .schema change_set 을 먼저 확인한다. 실제 PK/FK와 별도 manifest를 작성한다. SQL 쪽에서 기대 issue-commit 쌍 및 각 commit의 변경 파일 쌍을 직접 산출하고, RDF importer가 내놓은 SPARQL 결과와 정확히 비교한다. graph export가 만들어낸 count를 SQL oracle에 다시 쓰면 안 된다. 이 실험은 아직 실행하지 않았다. SEOSS 자료 출처 https://doi.org/10.7910/DVN/PDDZ4Q .

### 3.5 SWE-bench — 시험 대상 revision과 결과 연결의 공개 사례 (P2)

Carlos E. Jimenez, John Yang, Alexander Wettig, Shunyu Yao, Kexin Pei, Ofir Press, Karthik R Narasimhan (2024), SWE-bench: Can Language Models Resolve Real-World GitHub Issues?, ICLR 2024 oral, https://www.swebench.com/original.html ; https://github.com/swe-bench/SWE-bench .

- 크기 및 취득: 원 논문 test 2,294 tasks, Python 12 repositories. https://huggingface.co/datasets/princeton-nlp/SWE-bench ; human-validated Verified 500 test rows, 표시 파일 크기 2.1 MB(해당 HF 카드; Docker 실행 환경 제외) https://huggingface.co/datasets/princeton-nlp/SWE-bench_Verified . harness 및 코드 MIT(https://github.com/swe-bench/SWE-bench). 해당 HF 데이터 카드에서 별도로 확정한 원천 이슈/patch 재배포 라이선스: not found; 프로젝트 코드와 원천별 권리를 구분한다.
- 데이터: instance_id, repo, base_commit, patch, test_patch, created_at, environment_setup_commit, FAIL_TO_PASS, PASS_TO_PASS, problem_statement. 원래 목적은 이슈 해결 평가. D103에서는 이미 존재하는 시험 결과를 잘못된 target commit에 재사용하거나 test_patch 연결을 누락하는 negative fixture를 만들 수 있다.
- 정의(원 벤치마크 기준): resolved(i)=1 iff 모든 FAIL_TO_PASS와 PASS_TO_PASS 시험 통과. 해결율 = ∑resolved(i)/평가 instance 수. 본 연구는 이 수치를 graph correctness와 혼동하지 않고, 해당 테스트 의무와 실제 실행 target의 증거 링크만 평가한다. https://openai.com/index/introducing-swe-bench-verified/ .
- 알려진 결함(제작/감사 주체의 보고): Verified에 대한 2026년 OpenAI 분석은 자주 실패한 27.6% 부분집합을 감사했고, 그 감사 문제 중 적어도 59.4%에서 기능상 올바른 해를 거절할 수 있는 시험 결함을 발견했다고 보고했다. 전체 500개 중 59.4%라는 뜻이 아니다. 공개 해답의 훈련 노출도 문제로 지적했다. https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/ . 원인·빈도는 선택된 감사 집단에 한정한다.
- 이 자료는 테스트가 존재하거나 모두 PASS한다고 해서 요구사항 만족을 자동 보증하지 않는 실제 사례를 제공한다. 리뷰 승인, 빌드 digest, 당시 판정 근거의 전체 정답: not found. 공개 test dataset을 blind 평가 자료라고 주장하지 않는다. 각 fixture의 기대 결과를 고정하고 실행환경에서 실제 재현하며, 정상 해가 배제되는 문제는 별도 라벨로 처리한다.

### 3.6 OpenCitations Meta 및 time-agnostic-library — 기록의 복원과 출처 (P2)

Arcangelo Massari, Fabio Mariani, Ivan Heibi, Silvio Peroni, David Shotton (2024), OpenCitations Meta, Quantitative Science Studies 5(1), 50–75, https://doi.org/10.1162/qss_a_00292 .

- 접근: https://download.opencitations.net/ 에서 버전별 RDF metadata+provenance 및 DB dump. 2026-06 provenance QLever index 구체적 레코드 https://zenodo.org/records/20970244 는 creation, deletion, modification, merge snapshot을 연쇄적으로 기록하고 source, agent, timestamp를 포함한다. 사이트 정책 데이터 CC0, 소프트웨어 ISC, 웹 문구 CC BY 4.0: https://opencitations.net/ .
- 크기: 2026-06 dump에 bibliographic entity 147,369,096, publication venue 2,302,011, author 역할 수 422,366,470. author 수는 고유 사람의 수가 아니다. metadata+provenance RDF 45.7 GB 압축/72 GB 해제(다운로드 표); 별도의 QLever provenance index는 Zenodo 설명에 약 39G→192G(다른 포맷·단위 표기이므로 합산하지 않음). https://download.opencitations.net/ ; https://zenodo.org/records/20970244 .
- 도구: https://github.com/opencitations/time-agnostic-library ; pip install time-agnostic-library. 소스 LICENSE.md에서 ISC 확인(https://github.com/opencitations/time-agnostic-library/blob/main/LICENSE.md). Python 3.10 이상 요구 및 Fuseki 등 지원 여부는 README와 문서 https://opencitations.github.io/time-agnostic-library/ . benchmark/bear 및 tests 경로가 존재한다. 코드 총 LOC·고정 test 수·우리 용도 latency: not found.
- 재현 가능 기능: AgnosticEntity.get_history, get_state_at_time, VersionQuery, DeltaQuery로 시간별 엔터티 상태, 특정 버전 SELECT, 변화 조회. 이력 복원 엔진을 자체 개발하기 전에 adapter 후보로 시험할 가치가 있다. 지원하는 provenance 모델은 OCDM 호환 데이터가 전제이며, 임의 PROV-O 그래프가 자동 복원되는 것은 아니다.
- 결함 라벨: 실제 revision/merge 기록은 있으나 intentional stale snapshot gold set 및 개발자 decision replay는 not found. 원천이 변경된 이유나 실제 인간의 숙고까지 자동 복원한다고 해석할 수 없다. 다운로드 가능한 전체 이력의 무결성은 이번에 독립 검사하지 않았다.

### 3.7 WDVC-16 / WSDM Cup 2017 — 시점 누출 및 결함 라벨의 한계 (P2)

Heindorf, Potthast, Engels, Stein (2017), Overview of the Wikidata Vandalism Detection Task at WSDM Cup 2017, WSDM Cup Notebook Papers, https://arxiv.org/abs/1712.05956 ; 대회 소개 Heindorf, Potthast, Bast, Buchhold, Haussmann (2017), WSDM, pp.827–828, https://doi.org/10.1145/3018661.3022762 .

- 취득: https://www.wsdm-cup-2017.org/vandalism-detection.html 에서 revisions XML 7z, meta CSV, truth CSV, MD5. 공식 카탈로그 https://webis.de/data.html 는 WDVC-16 약 30 GB, 83M revisions로 표시한다. DOI https://doi.org/10.5281/zenodo.3905931 ; 라이선스는 데이터 카탈로그의 DOI 연계 메타에서 CC BY 4.0 표시(https://datasetsearch.research.google.com/search?query=wdvc-16); 직접 Zenodo 접속 실패 때문에 파일별 조건은 not found. 원래 Wikidata 데이터 조건도 별도로 확인한다.
- 정답은 privileged editor의 rollback 여부. 봇 수정은 제외되며 revision ID 순으로 정렬된다. 당시 대회는 2016-02-29 이후 데이터/웹 조회를 학습에 사용하지 못하도록 제한했고 테스트 정답은 대회 뒤 공개했다. 대회 페이지에는 2016-03 validation XML 약 3,067 MB, 2016-05 test XML 약 2,726 MB의 압축 파일 예가 있다. validation/test 설명과 파일의 월 표기가 완전히 일치하는지 확인해야 하며 파일명·manifest로 정확한 범위를 고정한다. https://www.wsdm-cup-2017.org/vandalism-detection.html .
- 논문은 2012-10~2016-06 82M 이상 manual revision 및 약 20만 rollback 라벨을 기술한다. 수동 확인에서는 rollback으로 라벨된 수정 중 86%가 Wikidata 정의의 vandalism이었다는 근거를 제시한다. 따라서 rollback이 없다고 무결하다고 말할 수 없고 rollback이 모두 실질적 오염인 것도 아니다. https://cs.uni-paderborn.de/fileadmin-eim/informatik/fg/dbis/Publikationen/2017/heindorf2017_WSDM_CUP.pdf ; https://ris.uni-paderborn.de/record/6722 .
- 대회 결과: 5 submissions 중 최상위 ROC-AUC 0.94702, PR-AUC 0.45757. 공식 표의 세 팀 예에서 ROC-AUC 0.91976–0.94702, PR-AUC 0.33738–0.45757, 실행시간 02:47:50–104:47:30 (hh:mm:ss, 전체 시험 실행; 세 팀 예만이며 전체 5팀 범위라고 주장하지 않음). https://www.wsdm-cup-2017.org/vandalism-detection.html . ROC-AUC는 score가 무작위 양성 revision을 음성보다 높게 정렬할 확률(동점 0.5), PR-AUC는 recall 축에 대한 precision 곡선 면적(적분 구현 명시 필요). recall=TP/(TP+FN), precision=TP/(TP+FP), 단위는 revision 수. 대회 값은 rollback 탐지에 대한 것이지 그래프 검사별 latency나 intentional snapshot 누락 탐지 성능이 아니다.
- 대회 방식은 TIRA에 실행 코드를 제출하고 시간 분리 test로 평가하는 재현 사례다(https://arxiv.org/abs/1712.05956). 소프트웨어 버전, 외부 지식 cutoff 및 test 노출 여부를 기록하도록 D103에 전이한다. WDVC는 revision stream이지 모든 시점의 RDF graph 완전 사본이 아니다. 이전 item revision을 현재 item으로 잘못 publish하는 실험은 우리가 별도로 구성하며, stale 사실 자체의 정답 라벨은 not found.

## 4. 오픈소스 실행기와 성능 벤치마크 (기존 보고서 외 추가)

| 후보 / 이용법 | 라이선스·크기 | 검증 가능 / 한계 | 출처 URL |
|---|---|---|---|
| Eclipse RDF4J ShaclSail, Java/Maven, full standalone validator와 incremental transaction 비교 | BSD 3-clause(저장소 LICENSE); 해당 버전의 jar 크기/벤치마크 총 건수 not found | 변경에 영향을 받는 shape와 데이터 검증, bulk full 검증, report truncation. 지원 기능·추론 설정 고정 필요. 업무 CQ 및 근거 최신성은 별도 | https://rdf4j.org/documentation/programming/shacl/ ; https://github.com/eclipse-rdf4j/rdf4j/blob/main/LICENSE |
| OSTRICH (Taelman, Vander Sande, Van Herwegen, Mannens, Verborgh, 2018, Journal of Web Semantics), versioned triple store; C++ 저장소/Node bindings | MIT; 코드 총 크기 및 해당 workload의 별도 라이선스 not found | 특정 버전, delta, 여러 버전 조회 비교. 독립 oracle가 없으면 archive 자체의 오류를 판별할 수 없음; 구동 의존성 확인 | https://github.com/rdfostrich/ostrich ; https://rdfostrich.github.io/article-jws2018-ostrich/ ; https://www.rubensworks.net/projects/ostrich/ |
| OpenCitations time-agnostic-library | ISC, §3.6 참조 | provenance 기반 역사 조회; 실제 판단 이유나 모든 PROV 그래프 지원은 별개 | https://github.com/opencitations/time-agnostic-library |
| Archivo 코드와 shacl-library | AGPL v3; 원천 ontology 라이선스 별도 | version-specific 품질 보고서 발행; TBox 중심 | https://github.com/dbpedia/archivo |
| LDBC/GDC Semantic Publishing Benchmark (SPB), BBC 기반 RDF/SPARQL 데이터 generator 및 driver | 공식 사용 정책 적용; 코드 LICENSE 및 옵션 데이터별 권리는 직접 확인 실패(not found); 상업 재배포 전 확인. SF별 원천 파일 크기 not found | 동시 editorial CRUD와 aggregation, 추론/복제 failover. audit throughput이지 correctness oracle을 자동 제공하는 통합 결함 시험은 아님 | https://ldbcouncil.org/benchmarks/spb/ ; https://ldbcouncil.org/benchmarks/ ; https://github.com/ldbc/ldbc_spb_bm |

RDF4J 공식 문서는 transaction에서 최소 필요한 shape 및 데이터에 접근하는 incremental 구현을 설명한다. 변경 shape에 대한 full revalidation, Bulk 모드의 full validation, Disabled 모드의 검증 생략을 구분한다. 또한 문서에 report 전체 결과 기본 한도 1,000,000, constraint별 기본 1,000 및 truncated flag가 명시되어 있다. 이는 설정값 [report results/constraint 또는 report]이지 예상 결함률이 아니다. -1은 제한 제거, 0은 검증하되 빈 상세 보고서를 반환하는 설정으로 명시된다. https://rdf4j.org/documentation/programming/shacl/ . 보고서 행이 0인 경우와 실제 위반이 없는 경우를 혼동하지 않도록 D103의 report schema에 truncated와 conforms를 독립 필드로 저장한다. shape 자체 변경과 deleted target, inverse paths, shared references를 holdout에 포함한다. 이 문서에서 우리 전체 snapshot latency 수치: not found.

SPB 공식 감사 결과(2023-01-29, GraphDB EE 10.0.1, SF3 및 SF5)에서는 SF3 16 aggregation/4 editorial agents의 335.48 Q/s, 25.66 Ops/s, 64/4의 1,121.76 Q/s 및 9.53 Ops/s; SF5 16/4의 105.76 Q/s, 10.45 Ops/s, 64/4의 372.56 Q/s, 4.04 Ops/s가 표시된다. https://ldbcouncil.org/benchmarks/spb/ . Q/s = 완료 query 수 / 측정 초, Ops/s = 완료 editorial operation 수 / 측정 초라는 단위 해석으로, 병렬 throughput을 단일 검사의 latency로 역수 변환하면 안 된다. SF3/5는 해당 workload scale factor이며 우리 그래프의 triple 개수를 뜻하지 않는다. 하드웨어와 상세 감사 조건은 공식 FDR로 별도 고정해야 하고 이번 보고서에서는 해당 수치의 상세 환경까지 확인하지 못했다. 원래 감사 대상은 상용 GraphDB이며 OSS 엔진의 수치로 이전할 수 없다. D103에서 동시에 발행 업데이트가 일어날 때 version alias가 혼합된 read를 내는지 시험하는 부하 자료로만 추천한다.

## 5. 공개 자료를 intentional 결함 실험으로 변환하는 방법(제안, §6 제외 미실행)

공개된 실제 과거 스냅숏을 임의로 오류라 부르면 안 된다. 아래 세 범주를 분리한다.

| 범주 | 원본 | 결함 라벨의 생성 경로 |
|---|---|---|
| A. 표준의 before/after | W3C manifest에 명시된 독립 post | 과거 pre를 target post로 바꿈; update 일부만 적용; 오류는 mutation ledger에서 정의 |
| B. 실제 발행 장애 | SWH 2020 snapshot edge 누락, 2022 timestamp 오류 | 공식 erratum(일부 결함만 알려짐); 개별 edge 정답 없으면 정량 recall 제외 |
| C. 도메인별 합성 오염 | SEOSS SQL 원천, SWE-bench source/target, Archivo/OpenCitations 두 revision | 기대 manifest/원천 그래프는 불변, candidate만 변경. 결함별 수정 전/후 tuple을 기록 |

원천: https://github.com/w3c/rdf-tests/tree/main/sparql/sparql11/delete-insert ; https://docs.softwareheritage.org/devel/swh-dataset/graph/dataset.html ; https://doi.org/10.7910/DVN/PDDZ4Q ; https://huggingface.co/datasets/princeton-nlp/SWE-bench ; https://archivo.tools.dbpedia.org/api ; https://zenodo.org/records/20970244 .

제안 mutation taxonomy:

| ID | 조작 | 정상 대조군 | 기대하는 검사 |
|---|---|---|---|
| M1 | 전 버전 전체를 새 version label 아래 제시 | 올바른 pre/post 각 버전 | C4/C5 |
| M2 | 추가 누락 및 삭제 잔존 | 정상 승인 삭제 | C0/C1/C4 |
| M3 | 삭제와 추가를 같은 수로 상쇄 | 올바른 count 보존 갱신 | C3/C4/C5 |
| M4 | 적법 타입의 다른 ID로 연결 | 정상 링크 변경 | C3/C5 |
| M5 | 필수 property 소실·자료형 교체 | 정상 선택 property의 부재 | C2, 독립 target 목록 |
| M6 | revision은 최신이라고 표시하되 실제 source digest는 이전 | 동일 내용의 정당한 재사용 | source 비교 |
| M7 | 미래 review/test 근거를 과거 판정으로 연결 | 이후 판정을 별도로 보존 | as-of cutoff 검사 |
| M8 | 영향을 받지 않는 것으로 표시된 record를 오염 | 변경과 관계 없는 정상 record | full 비교/선택 검증 안전성 |
| M9 | 원천 fetch 오류 또는 query timeout | 정상적으로 0건인 결과 | UNKNOWN |
| M10 | 정상으로 승인된 삭제/병합 | 같은 원천 cutoff의 기대 delta | false positive 평가 |

강도는 후보 graph가 충분할 경우 0.1%, 1%, 5%의 **제안 실험 값**; k=max(1,ceil(r×N_eligible))로 대상 사실 [개]을 정하고 대상이 없으면 mutation 미적용, 사유를 기록한다. 변경 범위 내/밖, 필수/선택 제약, count-preserving/비보존을 층화한다. 그래프 전체 수와 eligible 대상 수를 모두 보고한다. 원래 존재하지 않는 개발 근거는 합성 레이어임을 표시한다.

실행 순서:

1. 원본 다운로드 URI, 데이터/코드 license, Git blob/commit, 파일 SHA-256, 추출 명령, parser 및 entailment 설정을 기록. 기대 원천과 candidate 별도 저장소. 쿼리 결과 행의 RDF term identity 유지.
2. 개발: W3C의 reverse/delete 및 SEOSS Archiva; 검증: Axis2 등 다른 프로젝트; 최종 독립 홀드아웃: 공개 데이터 중 아직 규칙 작성자가 보지 않은 별도 프로젝트와 별도 mutation 담당자가 만든 seed. 이 분할은 제안이지 원 논문 공식 split이 아니다. WDVC는 공식 날짜 분할을 유지한다.
3. 실제 source corpus가 뒤늦게 관측한 과거 정보는 원래 시점에 알려진 것으로 취급하지 않으며 복원 불가능 시 historical replay UNKNOWN.
4. Baseline B0=전체 count; B1=type/predicate counts + ID; B2=B1+shape; B3=B2+CQ; B4=B3+delta/version; F=전체 원천 대조 및 원천/판정 복원. 선택 검증 S는 사전에 정의한 의존 graph에 따라 check scope를 줄인 군. Full과 같은 case/환경/질의 정책을 사용한다.
5. 시간은 fetch, parse, load, compile, query, materialization, oracle comparison, provenance fetch, 결과 발행 및 전체 wall-clock으로 분리한다. cold/warm/동시 부하 별도 층. 각 check를 모두 실행하는 ablation과 fail-fast 운영 모드를 따로 계측한다. 실패로 조기 종료한 실행을 정상 완료보다 무조건 빠르다고 평가하지 않는다.
6. Full과 S의 결함 집합을 비교하고 영향 경로 정보가 비어 있거나 shape/oracle/schema 변경 시 full fallback. 원래 판정은 수정하지 않고 현재 유효 상태만 갱신한다.

## 6. (e) 이번 채팅에서 실제 실행한 공개 fixture 비교

이 절은 기존 일반 보고서의 자체 34-triple 예제와 다르다. W3C 공식 pre/post/update 파일의 triple과 요청을 직접 읽고 이를 로컬 RDFLib에서 동일한 내용으로 재구성했다. 미니 실험의 결함 주입 및 검사는 본 보고서가 작성했다. 실제 공개 fixture의 post 정답은 실행한 update 결과로부터 생성하지 않았다.

### 6.1 정확한 원본 및 재현 계약

출처 manifest https://github.com/w3c/rdf-tests/blob/main/sparql/sparql11/delete-insert/manifest.ttl ; 아래는 GitHub에서 직접 읽은 blob SHA다. 링크의 main은 이동할 수 있으므로 재실행 때 SHA를 비교한다.

| 파일 | Git blob SHA | 원문 URL |
|---|---|---|
| delete-insert-pre-01.ttl | 26090be36842aa627e763f048f0780be00dd3556 | https://github.com/w3c/rdf-tests/blob/main/sparql/sparql11/delete-insert/delete-insert-pre-01.ttl |
| delete-insert-post-01.ttl | fde94a19b492d9574dca67706696dc7574da106f | https://github.com/w3c/rdf-tests/blob/main/sparql/sparql11/delete-insert/delete-insert-post-01.ttl |
| delete-insert-post-02.ttl | 47f99d2f0e8d56fb09b6c7ef6a2892c8853e1e15 | https://github.com/w3c/rdf-tests/blob/main/sparql/sparql11/delete-insert/delete-insert-post-02.ttl |
| delete-insert-01.ru | 40350546b0147ca511e27134578ac95f360c272c | https://github.com/w3c/rdf-tests/blob/main/sparql/sparql11/delete-insert/delete-insert-01.ru |
| delete-insert-02.ru | a8816043ac4571993412f7d2e1e76b30c97140d6 | https://github.com/w3c/rdf-tests/blob/main/sparql/sparql11/delete-insert/delete-insert-02.ru |
| delete-insert-halloween-problem-pre.ttl | 50eb1744a0ad4e7ce7a5ff7c05ea5c72a726ad8e | https://github.com/w3c/rdf-tests/blob/main/sparql/sparql11/delete-insert/delete-insert-halloween-problem-pre.ttl |
| delete-insert-halloween-problem-post.ttl | 5e394780f36e32edf9f3ab82df55da5dd1e73ee7 | https://github.com/w3c/rdf-tests/blob/main/sparql/sparql11/delete-insert/delete-insert-halloween-problem-post.ttl |
| delete-insert-halloween-problem.ru | f7ec556cc1b99864689f0fc9d0d418e497ee91b3 | https://github.com/w3c/rdf-tests/blob/main/sparql/sparql11/delete-insert/delete-insert-halloween-problem.ru |

개발 사례 reverse/delete는 FOAF 관계 변경, hold 사례 halloween은 salary 정수 값 변경으로 다른 vocabulary 및 데이터다. 다만 시험 개발자가 hold 원본도 이미 읽었고 질의를 해당 도메인에 맞게 작성했다. 따라서 이는 분리된 사례의 기술 시연이지 독립 blind holdout이 아니다. reverse는 전체 knows 간선의 방향을 바꾸며 같은 건수로 유지된다. delete는 Alan의 knows를 삭제한다. halloween은 1500 미만 salary를 한 번만 100 증가시키는 요청이다(임의 단위 숫자, 화폐 단위는 원 파일에 명시되지 않아 not found). RDFLib 실제 update 결과는 세 사례 모두 별도 post 정답과 일치했다.

각 사례에 clean, stale(pre를 post로 제시), partial(기대 추가 하나 삭제, 추가가 없으면 삭제돼야 할 사실 하나 복원), untouched-edit(변경 범위 외의 정상 자료형 값 교체), type-error(범위 밖 속성의 자료형 오류)를 만들었다. 총 15 snapshot instances(결함 12, 정상 3). 각 mutation은 한 snapshot에 하나의 결함 유형을 부여했다. 출처 §6.1 및 아래 전체 재현 코드.

### 6.2 실제 측정 결과 — 검사별 검출

1은 결함 경보, 0은 불일치 없음. 이 표의 shape는 실제 SHACL 엔진이 아니라 제한적인 SPARQL shape 위반 proxy(코드에 명시)다. CQ는 개발에서 Alan의 outgoing knows, hold에서 s의 salary만 선택한다. delta는 기대 A/D를 전체 조회 결과에 비교한다. full은 독립 post의 전체 RDF term 집합 비교다.

| split/case | mutation | triples | count | predicate count | shape proxy | CQ | delta | full |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| dev/reverse | clean | 9 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/reverse | stale | 9 | 0 | 0 | 0 | 1 | 1 | 1 |
| dev/reverse | partial | 8 | 1 | 1 | 0 | 0 | 1 | 1 |
| dev/reverse | untouched-edit | 9 | 0 | 0 | 0 | 0 | 0 | 1 |
| dev/reverse | type-error | 9 | 0 | 0 | 1 | 0 | 0 | 1 |
| dev/delete | clean | 7 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/delete | stale | 9 | 1 | 1 | 0 | 1 | 1 | 1 |
| dev/delete | partial | 8 | 1 | 1 | 0 | 1 | 1 | 1 |
| dev/delete | untouched-edit | 7 | 0 | 0 | 0 | 0 | 0 | 1 |
| dev/delete | type-error | 7 | 0 | 0 | 1 | 0 | 0 | 1 |
| hold/halloween | clean | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| hold/halloween | stale | 4 | 0 | 0 | 0 | 1 | 1 | 1 |
| hold/halloween | partial | 3 | 1 | 1 | 0 | 1 | 1 | 1 |
| hold/halloween | untouched-edit | 4 | 0 | 0 | 0 | 0 | 0 | 1 |
| hold/halloween | type-error | 4 | 0 | 0 | 1 | 0 | 0 | 1 |

| 검사 | TP/12 | FN | FP/3 | recall | hold TP/4 |
|---|---:|---:|---:|---:|---:|
| count | 4/12 | 8 | 0/3 | 33.33% | 1/4 |
| predicate count | 4/12 | 8 | 0/3 | 33.33% | 1/4 |
| shape proxy | 3/12 | 9 | 0/3 | 25.00% | 1/4 |
| CQ | 5/12 | 7 | 0/3 | 41.67% | 2/4 |
| delta | 6/12 | 6 | 0/3 | 50.00% | 2/4 |
| count + predicate + shape + CQ + delta (OR) | 9/12 | 3 | 0/3 | 75.00% | 3/4 |
| full | 12/12 | 0 | 0/3 | 100% | 4/4 |

OR 군은 검사별 실제 flag를 표에서 합집합으로 계산했다. precision은 이 작은 표에서는 경보가 있는 각 군에서 1이지만 정상 표본이 3개뿐이므로 일반 false alarm이 0이라는 주장은 금지한다. 모든 통계의 단위는 snapshot case [건]이지 triple이나 질의 횟수가 아니다. 세 untouched-edit는 제한 검사의 결합도 검출하지 못했다. 의도적으로 다른 salary인 boss의 오염을 hold에 넣은 것은 변경 밖 오류에 대한 counterexample이다. 독립 full oracle가 있는 경우 전체 대조가 강력한 근거임을 보이나, oracle 자체가 틀리면 이 장점은 사라진다. 결과 원천: §6.1 공개 fixture와 §6.4 실행 코드(본 보고서 자체 측정).

### 6.3 실제 검사별 latency

환경 Python 3.13.5, RDFLib 7.5.0, x86_64, 로컬 in-memory graph. 15 snapshots × 6 checks × 20 반복=1,800 check 실행, 검사당 n=300. seed 103으로 작업 순서 섞기. query parsing, graph load, oracle 생성 및 source fetch 제외. prepared SPARQL evaluation + 결과 set materialization + oracle 비교의 wall-clock만 측정했다. 각 검사에서 perf_counter_ns로 시작/종료 차이를 ms로 변환. p95 = 정렬된 latency 배열의 ceil(0.95n)번째(1-based). median은 중앙값. 하드웨어 상세 CPU 및 동시 시스템 부하를 통제하지 않았다.

| 검사 | n | median [ms] | p95 [ms] |
|---|---:|---:|---:|
| count | 300 | 0.116 | 0.203 |
| predicate count | 300 | 0.214 | 0.407 |
| shape proxy | 300 | 0.773 | 1.255 |
| CQ | 300 | 0.044 | 0.071 |
| delta | 300 | 0.144 | 0.231 |
| full | 300 | 0.139 | 0.220 |

이 측정에서는 작은 그래프에서 full 조회가 shape proxy보다 빨랐다. 이는 쿼리 복잡도와 결과 크기에 의존하는 한 사례일 뿐, 일반적으로 full이 가장 빠르다는 결론은 아니다. delta는 효율적인 인덱스/선택 질의 구현이 아니라 전체 SELECT 결과를 먼저 읽는 단순 비교다. latency 반복 수를 독립 결함 표본 수로 세지 않는다. 원격 Fuseki, 실제 SHACL 엔진, source fetch/digest/replay, named graph publication, selective 검증의 지연은 미측정/not found. RDFLib prepared query 문서 https://rdflib.readthedocs.io/en/stable/intro_to_sparql/#prepared-queries . 수치의 직접 원천은 다음 코드다.

### 6.4 전체 재현 코드

Python 3.13.5, pip install rdflib==7.5.0, 아래를 d103_public.py로 저장 후 python d103_public.py. 공개 W3C fixture의 RDF triple 및 요청과 동등한 내용을 직접 전사했다. raw byte 해시가 동일한 파일 복사본이라는 의미는 아니다. 원문은 §6.1에서 별도로 받을 수 있으며 W3C test suite의 이용 조건은 https://w3c.github.io/rdf-tests/sparql/sparql11/ . 검사 자체는 본 조사에서 작성. 동일 라이브러리에서 flag와 replay 결과를 재현하고, 지연은 환경에 따라 다시 측정한다.

```python
import rdflib, platform, random, math
from rdflib import Graph, Namespace, URIRef, Literal, XSD
from rdflib.plugins.sparql import prepareQuery
from time import perf_counter_ns
from statistics import median
F=Namespace('http://xmlns.com/foaf/0.1/')
E=Namespace('http://example.org/')
H=Namespace('http://example.com/')

# Triple-equivalent transcription of the independent W3C files.
def foaf(edges):
    g=Graph()
    for k,n in [('a','Alan'),('b','Bob'),('c','Claire')]:
        g.add((E[k],F.name,Literal(n)))
        g.add((E[k],F.mbox,URIRef('mailto:'+n.lower()+'@example.org')))
    for a,b in edges:
        g.add((E[a],F.knows,E[b]))
    return g
def salary(vals):
    g=Graph()
    for k,n in zip(['s','s2','s3','boss'],vals):
        g.add((H[k],H.salary,Literal(n)))
    return g
def clone(g):
    h=Graph()
    h+=g
    return h
pre=foaf([('a','b'),('a','c'),('b','c')])
post1=foaf([('b','a'),('c','a'),('c','b')])
post2=foaf([('b','c')])
hp=salary([1200,1250,1280,1600])
hn=salary([1300,1350,1380,1600])
updates=[
 'PREFIX f:<http://xmlns.com/foaf/0.1/> DELETE {?a f:knows ?b} INSERT {?b f:knows ?a} WHERE {?a f:knows ?b}',
 'PREFIX f:<http://xmlns.com/foaf/0.1/> DELETE {?a f:knows ?b} WHERE {?a f:name "Alan"; f:knows ?b}',
 'PREFIX ex:<http://example.com/> DELETE {?s ex:salary ?o} INSERT {?s ex:salary ?v} WHERE {?s ex:salary ?o FILTER(?o < 1500) BIND(?o+100 AS ?v)}']
P=('PREFIX f:<http://xmlns.com/foaf/0.1/> '
   'PREFIX e:<http://example.org/> PREFIX h:<http://example.com/> '
   'PREFIX xsd:<http://www.w3.org/2001/XMLSchema#> ')
q={k:prepareQuery(P+s) for k,s in {
 'count':'SELECT (COUNT(*) AS ?n) WHERE {?s ?p ?o}',
 'pred':'SELECT ?p (COUNT(*) AS ?n) WHERE {?s ?p ?o} GROUP BY ?p',
 'shapeD':'''SELECT ?s WHERE {
   {?s f:name ?n FILTER(NOT EXISTS {?s f:mbox ?m} || !isLiteral(?n))}
   UNION {?s f:mbox ?m FILTER(!isIRI(?m) || NOT EXISTS {?s f:name ?n})}
   UNION {?s f:knows ?o FILTER(NOT EXISTS {?s f:name ?n} ||
                                     NOT EXISTS {?o f:name ?n2})}
   UNION {?s f:mbox ?m,?m2 FILTER(!sameTerm(?m,?m2))}
 }''',
 'shapeH':'''SELECT ?s WHERE {
   {?s h:salary ?v FILTER(datatype(?v)!=xsd:integer)}
   UNION {?s h:salary ?v,?v2 FILTER(!sameTerm(?v,?v2))}
 }''',
 'cqD':'SELECT ?o WHERE {e:a f:knows ?o}',
 'cqH':'SELECT ?v WHERE {h:s h:salary ?v}',
 'all':'SELECT ?s ?p ?o WHERE {?s ?p ?o}'}.items()}
def rows(g,k):
    return set(map(tuple,g.query(q[k])))
cases=[]
for name,a,b,u,split in [
 ('reverse',pre,post1,updates[0],'dev'),
 ('delete',pre,post2,updates[1],'dev'),
 ('halloween',hp,hn,updates[2],'hold')]:
    actual=clone(a)
    actual.update(u)
    print('replay',name,set(actual)==set(b))
    A=set(b)-set(a)
    D=set(a)-set(b)
    def add(label,g):
        cases.append((name,split,label,g,b,A,D))
    add('clean',clone(b))
    add('stale',clone(a))
    m=clone(b)
    if A:
        m.remove(sorted(A,key=str)[0])
    else:
        m.add(sorted(D,key=str)[0])
    add('partial',m)
    m=clone(b)
    if split=='dev':
        m.set((E.a,F.mbox,URIRef('mailto:other@example.org')))
    else:
        m.set((H.boss,H.salary,Literal(1700)))
    add('untouched-edit',m)
    m=clone(b)
    if split=='dev':
        m.set((E.a,F.mbox,Literal('bad')))
    else:
        m.set((H.boss,H.salary,Literal('bad')))
    add('type-error',m)
checks=['count','pred','shape','cq','delta','full']
# Oracle is evaluated from separate W3C post, never from candidate.
oracles=[(rows(b,'count'),rows(b,'pred'),
          rows(b,'cqH' if split=='hold' else 'cqD'),rows(b,'all'))
         for _,split,_,g,b,A,D in cases]
def check(i,k):
    _,split,_,g,b,A,D=cases[i]
    c,p,cq,all_=oracles[i]
    suf='H' if split=='hold' else 'D'
    if k=='count':
        return rows(g,k)!=c
    if k=='pred':
        return rows(g,k)!=p
    if k=='shape':
        return bool(rows(g,'shape'+suf))
    if k=='cq':
        return rows(g,'cq'+suf)!=cq
    r=rows(g,'all')
    if k=='delta':
        return not (A<=r and not(D&r))
    return r!=all_
for i,(name,split,label,g,*_) in enumerate(cases):
    print(name,split,label,len(g),*[int(check(i,k)) for k in checks])
for k in checks:
    print(k,sum(check(i,k) for i,c in enumerate(cases) if c[2]!='clean'),
            sum(check(i,k) for i,c in enumerate(cases) if c[2]=='clean'))
work=[(i,k) for _ in range(20)
      for i in range(len(cases)) for k in checks]
random.Random(103).shuffle(work)
times={k:[] for k in checks}
for i,k in work:
    t=perf_counter_ns()
    check(i,k)
    times[k].append((perf_counter_ns()-t)/1e6)
print(platform.python_version(),rdflib.__version__,platform.machine())
for k,ts in times.items():
    print(k,len(ts),round(median(ts),3),
          round(sorted(ts)[math.ceil(.95*len(ts))-1],3))
```

제한: 원본에는 blank node가 없으므로 단순 RDF term 집합 비교가 가능했다. 일반 RDF 데이터셋의 blank node, named graph, entailment 또는 SPARQL multiset에는 이 코드가 완전하지 않다. ShapeH는 관측된 salary의 타입 및 복수 값만 검사하고 전체 target 목록의 누락은 다루지 않는다. ShapeD도 SHACL 전체 제약을 구현하지 않는다. pySHACL이 로컬 환경에 설치되지 않아 실제 SHACL 엔진 비교는 수행하지 않았다. oracle query를 동일 RDFLib로 계산했으므로 엔진 공통 query 버그에 대한 독립성은 제한된다(공개 post 자체는 별도 원본). 확대 실험에서는 두 번째 엔진 또는 SQL/정규화 비교를 사용한다.

## 7. 채택 판정 계약 및 반증 조건

다음은 본 보고서가 제안하는 성능 지표로, 원 논문에서 D103에 대해 실증한 값이 아니다.

$$
Recall_k=TP_k/(TP_k+FN_k),   FPR_k=FP_k/(FP_k+TN_k)
$$
$$
Increment_k=|Detected_k ∖ (⋃_{j<k} Detected_j)|
$$

분모는 결함 case와 정상 case 각각의 수. case-level과 defect-ID level을 구분하고, multi-fault는 놓친 각 결함도 집계한다. UNKNOWN은 총 평가 의무에 대해 별도 분모로 보고하며 중요한 positive가 UNKNOWN이면 publish gate에서 PASS로 계산하지 않는다. Δrecall은 동일 case에서 비교하고 Wilson 또는 paired bootstrap 신뢰구간을 사용하도록 사전등록한다. Wilson 구간은 독립 Bernoulli 표본 조건에 한정하고 동일 프로젝트/버전에서 생성한 mutant의 상관은 project/버전쌍 cluster 단위 resampling으로 다룬다. 여기서는 작은 기술 시연이므로 모집단 추정 구간을 제시하지 않는다.

$$
Miss_{S|F}=|Detected_F ∖ Detected_S|,quad
Saving_i=(T_{F,i}−T_{S,i})/T_{F,i}
$$

Miss는 Full 대비 선택 검증 누락 결함 [건]. Saving은 동일 case i의 paired wall-clock 비율(양수면 단축). F 자체도 독립 oracle와 비교해야 한다. Full과 S의 원천 범위 및 보안 권한은 동일하게 한다. 중요한 검사를 하나라도 놓치는 경우 조건부 안전성을 채택하지 않는다. 지연 측정은 최소한 median, p95, timeout rate와 n을 따로 표시하며, 실제 전체 wall-clock을 검사 median 합으로 대신하지 않는다. RDF4J의 incremental/full 비교 설정 근거 https://rdf4j.org/documentation/programming/shacl/ ; 실제 시간 분리 평가 근거 https://www.wsdm-cup-2017.org/vandalism-detection.html .

반증 조건(제안):
- 기대 post에 정상 승인된 삭제가 있을 때 그것을 결함으로 표시하면 단순 이전 건수 기반 규칙은 기각한다.
- 같은 건수 stale, 정상 shape를 가진 wrong-link, 변경 밖 오염에서 필수 검사가 PASS하면 그 검사만으로 발행 무결성을 주장하지 않는다. §6에서는 이미 count/shape/delta 조합의 반례가 실제 확인되었다.
- full 대비 선택 검증에서 하나라도 중요 결함이 누락되면 영향 경로의 안전성 주장을 기각한다. 중요한 관계를 추출할 수 없는 경우 fallback한다.
- 원천과 candidate가 함께 오염되거나 원래 의사결정 당시 이용할 수 없던 자료를 포함하는 경우 검증기가 참인 판정으로 잘못 확정한다면 oracle 및 시점 계약을 수정한다.
- independently held-out case에서 사전 정의한 허용 탐지/오경보/지연을 만족하지 못하면 채택하지 않는다. 실제 프로젝트의 최소 recall, 허용 false positive, P95 SLA 및 cost threshold는 사용자와 사전 합의 필요, not found. 새 threshold를 holdout 결과에 맞추어 사후 조정하지 않는다.
- Full보다 선택 검증 시간이 줄지 않으면 성능 목적 채택은 보류. 도구는 사용 가능하더라도 성능 근거는 별도다.
- 과거 판정 복원은 같은 source revision/digest/당시 이용 가능 정보와 규칙을 읽고 결정적 결과를 일치시킨 경우로 제한. 공개 LLM 설명이 당시 실제 심리적 이유였다는 증거는 not found.

## 8. 공개 근거의 강도, 라이선스 및 조사 한계

확립: W3C의 pre/post 독립 정답은 정확한 graph update 및 query를 재현하는 기준이 된다. SWH 공식 errata는 공개 소프트웨어 graph 발행에도 edge 누락과 시간 오류가 발생했다는 직접 사례다. SEOSS는 이슈 및 코드 추적 원천을 공개하고, Archivo는 실제 version별 검사 report를 제공하며, WDVC는 시간 제약과 독립 사후 라벨의 사례다. 각각의 source는 https://w3c.github.io/rdf-tests/sparql/sparql11/index-sparql11-update.html ; https://docs.softwareheritage.org/devel/swh-dataset/graph/dataset.html ; https://doi.org/10.7910/DVN/PDDZ4Q ; https://github.com/dbpedia/archivo ; https://www.wsdm-cup-2017.org/vandalism-detection.html .

실무 사례: RDF4J transaction 검증, Archivo 보고서의 별도 발행, OpenCitations entity 이력, SPB 감사 방식은 재현 설계에 적용 가능하다. 보급률이나 우리 시스템의 운영 성능은 not found. https://rdf4j.org/documentation/programming/shacl/ ; https://archivo.tools.dbpedia.org/list ; https://opencitations.github.io/time-agnostic-library/ ; https://ldbcouncil.org/benchmarks/spb/ .

제한·논쟁: 자동 추출 trace가 모두 완전한 정답이라는 주장(https://pmc.ncbi.nlm.nih.gov/articles/PMC6557728/), rollback이 모든 실제 오염을 포착한다는 주장(https://arxiv.org/abs/1712.05956), 시험 통과가 기능적 진실의 완전한 판정이라는 주장(https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)은 각각의 라벨 한계 때문에 그대로 수용할 수 없다. 과거 버전은 자신의 시점에서는 정상이며 stale 판단은 요청 target과 독립 cutoff를 알아야 가능하다. 특정 벤치마크의 빠른 조회나 높은 AUC를 D103의 탐지율·지연으로 이전하는 근거는 not found.

라이선스 선택: 먼저 W3C BSD test suite와 CC0 SEOSS를 이용하고, RDF4J BSD와 ISC time-agnostic-library를 도구 후보로 둔다. SWH의 graph CC BY 4.0 조건, Archivo AGPL 및 원천별 ontology 조건, SWE-bench 원천 자료 권리, WDVC 개별 파일 조건, SPB Fair Use Policy 및 옵션 자료 조건을 각각 검토한다. 공개 접근이 곧 동일 라이선스의 무제한 재배포를 의미하지는 않는다. 관련 URL은 §3~4에 명시했다.

발행 그래프에 요구-변경-시험-리뷰 결정-발행 산출물 모두를 연결한 실제 업무 정답, 고의적으로 stale/incomplete인 버전, 독립 원천, 검사별 latency와 선택 검증 비교까지 한꺼번에 제공하는 공개 통합 benchmark: **not found**. 이번에 실제 실행한 것은 세 개의 공개 W3C update test에 대한 작은 변형 사례뿐이다. 완전한 blind holdout, 실제 대용량 데이터 다운로드/검증, 실제 RDF4J SHACL 실행, 실제 원천 digest 검증 및 replay, 선택 검증 부하 비교는 미실행이다. 본 보고서는 공개 데이터에 기반한 기술 시연과 향후 검증 프로토콜을 제공하며 제품 성능의 확정을 주장하지 않는다.

## 9. 최종 대응표 — 공개 데이터 관점에서 우리 사례가 바뀌는 점

| 권고 | 바뀌는 점 | 직접 지원 출처 URL |
|---|---|---|
| D103-D1 | CI에 표준 pre/update/post 정답을 넣고 동일 건수 stale과 변경 외 오염을 회귀시험으로 유지 | https://github.com/w3c/rdf-tests/tree/main/sparql/sparql11/delete-insert ; https://w3c.github.io/rdf-tests/sparql/sparql11/index-sparql11-update.html |
| D103-D2 | 발행 파일 크기·edge count·시간 metadata 결함을 서로 다른 검사로 보존; 실제 SWH erratum은 별도 장애 사례로 활용 | https://docs.softwareheritage.org/devel/swh-dataset/graph/dataset.html ; https://registry.opendata.aws/software-heritage/ |
| D103-D3 | snapshot과 동일 revision의 SHACL/report/diff를 함께 발행하고 소비 경로에서 재검증 | https://github.com/dbpedia/archivo ; https://archivo.tools.dbpedia.org/api |
| D103-D4 | SEOSS의 SQL 원천에서 독립 기대 ID/추적 쌍을 만들고 RDF CQ로 대조, 불완전한 원천 라벨을 명시 | https://doi.org/10.7910/DVN/PDDZ4Q ; https://doi.org/10.1016/j.dib.2019.104005 |
| D103-D5 | 테스트 결과를 정확한 base/target SHA에 고정하고 테스트 oracle 자체의 결함도 감사 | https://huggingface.co/datasets/princeton-nlp/SWE-bench ; https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/ |
| D103-D6 | 과거 source/version/time의 복원에는 명시적 이력과 cutoff를 사용; 미기록 판단 이유는 UNKNOWN | https://zenodo.org/records/20970244 ; https://opencitations.github.io/time-agnostic-library/ |
| D103-D7 | 모든 평가에 시간 분리와 독립 사후 라벨을 적용하고 proxy 라벨의 오류를 분모에 명시 | https://www.wsdm-cup-2017.org/vandalism-detection.html ; https://arxiv.org/abs/1712.05956 |
| D103-D8 | full oracle 검증을 우선 만들고 incremental shape 선택을 별도 군으로 비교하며 truncated flag를 보존 | https://rdf4j.org/documentation/programming/shacl/ ; https://github.com/eclipse-rdf4j/rdf4j/blob/main/LICENSE |
| D103-D9 | 발행과 조회가 동시에 발생하는 부하를 별도 benchmark로 평가; Q/s를 검사 latency로 혼동 금지 | https://ldbcouncil.org/benchmarks/spb/ |
| D103-D10 | 공개 데이터가 직접 지원하지 않는 인간 판정·근거 회복·선택 검증 안전성을 자체 독립 held-out benchmark로 확장하고 측정 전 제품 성능을 주장하지 않음 | https://www.w3.org/TR/prov-constraints/ ; https://doi.org/10.7910/DVN/PDDZ4Q ; https://w3c.github.io/rdf-tests/ ; https://rdf4j.org/documentation/programming/shacl/ |
