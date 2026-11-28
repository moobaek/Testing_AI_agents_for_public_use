---
id: X055-webgpt-data
question_id: X055
domain: knowledge-retrieval
source: webgpt-data
title: 온톨로지 제약 위반의 적재 전 차단
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #32 — 그래프에 자료가 들어갔다는 사실과 자료가 의미·구조 제약을 충족한다는 사실을 구별해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X055 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X055 — 출판 전 온톨로지 검증을 재현할 공개 자료와 독립 시험 패키지

조사일: 2026-11-29 KST. 방법: 일반 웹 검색, 공개 원문·저자 저장소·데이터 레코드·라이선스·공개 시험 결과 및 일부 실제 RDF 보고서 검사. Deep Research 미사용.

## 0. 이 시각의 결론 및 조사 경계

기존 총괄 보고서(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X055/webgpt.md, 읽은 blob SHA 8e27544d2aec89c57a27b59a7f0bb1a7b88a3374)를 GitHub 플러그인으로 읽었다. TBox/RBox/ABox의 일반 이론, OWL과 SHACL의 차이, 2017 규범의 제약 목록, Re-SHACL 및 Trav-SHACL의 상세 논문 성능표, 13개 자체 fixture의 독립 oracle 실험, NIST TREC와 FEVER의 기본 설명은 이미 있다. 본편은 그 내용을 재작성하지 않고 **실제로 확보하여 반복할 수 있는 시험 자산, 재배포 조건, 기존 공개 결과의 결함과 독립 판정의 빈틈**을 중심으로 보강한다.

결론은 단일 벤치마크를 채택하는 것이 아니다. W3C 규범 시험, 철도 실데이터의 정상/위반 시험, 추론 스트레스 데이터, 자체 도메인 돌연변이, 별도의 사람 판정 검색·근거 데이터로 나누어야 한다. 특히 ERA의 공개 결과 CSV와 원시 검증 보고서를 직접 대조한 결과, 동일한 위반을 반환한 것처럼 보이는데도 불일치로 기록된 사례가 발견되었다. 검증기와 함께 결과 비교기 자체도 검증 대상으로 삼아야 한다.

| 증거 자산의 역할 | 우선 확보할 자산 | 검증 대상 |
|---|---|---|
| 규범 및 의미 | W3C SHACL/OWL 2 시험 | 구문, Core, SPARQL, 논리 일관성, entailment |
| 현실의 데이터 오류 | ERA-SHACL-Benchmark | 경로·데이터형·논리 제약 및 결과 형식 |
| 추론·확장 성능 | Re-SHACL, Trav-SHACL, 2026년 수정 데이터 | 그래프 크기, 관계 구조, 물질화 효과 |
| 스키마·단위 관리 | ROBOT, QUDT | TBox/RBox 변경, 단위 참조, 폐기 어휘 |
| 독립 검색 | MIRACL 한국어·영어 | 관련성 판정, 검색 평가 도구 |
| 독립 근거 | SciFact, SciFact-Open, SciVer | 주장과 증거 문장, 반박·특수 조건 |
| 업무 판정 | 자체 고정 fixture 및 mutation suite | 누락된 링크, 잘못된 단위, 상충 카디널리티, 정상 선택 자료 |

근거 URL: https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/owl2-test/ ; https://github.com/oeg-upm/ERA-SHACL-Benchmark/ ; https://zenodo.org/records/12806052 ; https://data.uni-hannover.de/en/dataset/trav-shacl-benchmarks-experimental-settings-and-evaluation ; https://zenodo.org/records/20728918 ; https://github.com/ontodev/robot ; https://github.com/qudt/qudt-public-repo ; https://github.com/project-miracl/miracl ; https://github.com/allenai/scifact ; https://github.com/dwadden/scifact-open .

표기: [규범] 확립된 표준·정의, [공개 실측] 특정 저자가 공개한 결과, [재집계] 이번에 공개 파일에서 직접 계산한 결과, [실무] 구현 문서 또는 실행 방법, [미확립] 일반화·논쟁·미확인, [제안] 우리 프로젝트에서 새로 결정할 사항. 공개 접근은 재배포 허가와 다르다. 각 자산에서 라이선스가 명확하지 않으면 **not found**로 기록하고 파일을 재배포하지 않는 것을 제안한다.

가정: RDF 1.1 및 SHACL 2017을 호환 기준으로 삼으며, 도서관의 실제 스키마 IRI·원본 데이터 규모·출판 SLA·승인된 단위 사전·독립 판정 데이터는 이 요청의 자료에서 **not found**. 따라서 아래 시험 설계는 현재 제품에서 이미 실행되거나 채택된 사실이 아니다. 대용량 데이터를 실제로 다운로드하여 벤치마크를 재실행한 것은 아니다. 직접 확인한 것은 웹 원문, GitHub의 파일·메타데이터, ERA CSV 및 일부 원시 보고서이다.

## 1. 규범을 시험 파일로 바꾸는 방법

### 1.1 W3C SHACL 시험을 수정하지 않은 층과 변이한 층으로 분리

[규범] Holger Knublauch, Dimitris Kontokostas (eds.), 2017, W3C Recommendation, Shapes Constraint Language (SHACL), https://www.w3.org/TR/shacl/ . 시험 입력과 기대 결과는 https://w3c.github.io/data-shapes/data-shapes-test-suite/ 및 https://github.com/w3c/data-shapes/tree/gh-pages/data-shapes-test-suite/tests 에서 제공한다. manifest를 출발점으로 case ID, data graph, shapes graph, expected report, status를 보존한다. 공개 구현 결과는 역사적 제출 결과이고 현재 엔진을 다시 실행한 결과가 아니다.

[라이선스] W3C는 시험의 개발용 변경과 공식 적합성 주장에 서로 다른 라이선스 조건을 둔다. W3C 시험 라이선스 정책 설명: https://www.w3.org/copyright/test-suites-licenses/ . 개발용 3-clause BSD 조건에서 변경된 시험을 이용할 수 있으나 변경·부분 집합을 공식 W3C 적합성 증명으로 홍보해서는 안 된다. 공식 성능·적합성 주장을 위한 무변경 시험에는 W3C test suite license의 조건이 적용된다. 구체적인 고정 SHACL fixture revision의 개별 라이선스 파일 및 저작권 고지는 반입 시 확인해야 하며 이번에는 전수 확인하지 않았다(not found). 정책 문서 자체가 과거 모든 시험의 라이선스를 소급 변경한다고 가정하지 않는다.

| 확보 및 검사 항목 | 실제 공개 위치 | 확인할 수 있는 것 | 확인하지 못하는 것 |
|---|---|---|---|
| 원본 manifest + TTL + 보고서 | https://github.com/w3c/data-shapes/tree/gh-pages/data-shapes-test-suite/tests | 특정 Core/SPARQL 입력의 기대 결과 | 생산 업무 계약의 타당성 |
| 전체 구현 비교 | https://w3c.github.io/data-shapes/data-shapes-test-suite/ | 과거 표에 표시된 121개, pySHACL 119개 완전 통과(2018-09-24) | 현 릴리스의 적합성 |
| ill-typed datatype | https://github.com/w3c/data-shapes/blob/gh-pages/data-shapes-test-suite/tests/core/property/datatype-ill-formed.ttl | 잘못된 lexical form | 숫자의 물리적 단위·측정 정확도 |
| Core cardinality | https://github.com/w3c/data-shapes/blob/gh-pages/data-shapes-test-suite/tests/core/property/minCount-001.ttl | 결손값 검출 | 필수 필드 선정의 업무 타당성 |
| inverse path | https://github.com/w3c/data-shapes/blob/gh-pages/data-shapes-test-suite/tests/core/path/path-inverse-001.ttl | 관계를 역방향으로 검사 | 실제 결정 이력의 인과성 |

W3C suite 전체 다운로드 바이트 크기, 모든 구현의 최신 버전별 재실행 결과: not found. 기존 보고서의 119/121은 역사적 숫자이며 분수의 산술값은 약 98.35%이다. 원표에 표시된 99%와 구분한다. 본편의 주된 추가 사항은 **변경한 내부 시험을 원본 시험과 별도의 디렉터리·판정표로 관리하는 것**이다.

### 1.2 TBox, RBox에는 SHACL과 다른 공개 시험을 사용

[규범] W3C, 2012, OWL 2 Web Ontology Language Conformance (Second Edition), https://www.w3.org/TR/owl2-test/ . §3의 공개 시험 유형에는 구문·의미 시험이 있으며 의미 시험에는 consistency/inconsistency 및 entailment/non-entailment 등이 포함된다. 표준은 승인된 시험 전체 통과도 일반적인 완전 적합성의 증명이 아님을 설명한다. 승인된 시험은 이 문서의 OWL 2 Test Case Repository 링크로 접근한다. 실제 승인 시험의 현재 다운로드 용량, 모든 파일 라이선스 고지 및 본 연구의 실행 결과: not found.

[제안] TBox/RBox와 ABox를 별도 테스트 레이어에 둔다. TBox는 선언·클래스 관계·만족가능성, RBox는 관계 공리의 의미·프로파일·의도한 파생을 검증하고, ABox는 실제 RDF record와 값·링크의 존재를 검증한다. OWL 공리가 허용하는 익명 개체나 동일성 파생을 물리적 레코드의 명시성으로 대체하지 않는다. OWL 구문/의미의 기준 URL: https://www.w3.org/TR/owl2-syntax/ ; https://www.w3.org/TR/owl2-direct-semantics/ ; SHACL 경계: https://www.w3.org/TR/shacl/#validation .

| 검사 층 | 재사용할 공개 시험 또는 도구 | ingest에서 고정할 것 |
|---|---|---|
| TBox | OWL 2 conformance, ROBOT reason | ontology IRI/version IRI, imports 및 각 hash, 허용 프로파일 |
| RBox | OWL 2 entailment 시험과 자체 관계 체인 witness | subPropertyOf, inverse, chain, sameAs 허용 계약 |
| ABox raw | W3C SHACL Core + ERA + 자체 fixture | 원본 그래프, 허용 참조 그래프, shape version, 명시성 정책 |
| ABox semantic | Re-SHACL/OWL 2 시험의 파생 사례와 자체 gold | entailment regime, closure 방법·버전, 추론 보고서 |
| shapes | W3C meta-SHACL + 정상 witness + 비교기 시험 | shape revision, 활성 target, 각 rule ID, 허용 기능 |

출처: https://www.w3.org/TR/owl2-test/ ; https://robot.obolibrary.org/reason ; https://w3c.github.io/data-shapes/data-shapes-test-suite/ ; https://github.com/oeg-upm/ERA-SHACL-Benchmark ; https://github.com/DE-TUM/Re-SHACL .

닫힌 검증 범위는 제안한 유한 스냅샷에 한정한다. $G_{raw}=A_v\cup D_v$, $G_{sem}=Cl_e(G_{raw}\cup T_v\cup R_v)$로 놓는다. $A_v$는 원본 ABox, $D_v$는 승인된 의존 그래프, $T_v,R_v$는 고정 공리, $e$는 지정 entailment regime, $Cl_e$는 그 구현이 제공하는 검사 뷰이다. 각 그래프 크기는 RDF 트리플 수로 표시한다. 인터넷 전체가 닫힌 세계라는 뜻이 아니다. 원본의 명시적 버전/근거/단위 검사와 파생 허용 검사를 각각 실행하며, 불명 버전과 미지원 regime은 성공으로 간주하지 않는다. 근거: https://www.w3.org/TR/shacl/#shacl-rdfs ; https://www.w3.org/TR/rdf11-concepts/#section-dataset ; https://www.w3.org/TR/owl2-syntax/#Ontology_IRI_and_Version_IRI .

## 2. 새로 찾은 실데이터 적합성 벤치마크: ERA-SHACL-Benchmark

### 2.1 자료 획득, 라이선스, 크기 및 재현 방법

Edgar Martinez, Edna Ruckhaus, Jhon Toledo, Daniel Doña, Oscar Corcho, 2025, ERA-SHACL-Benchmark: A real-world benchmark to assess the performance and quality of in-memory SHACL engines, Semantic Web Journal 공개 투고 원고. 공개 심사 페이지의 상태는 Major Revision으로 표시되었다. 정식 게재 승인 확인: not found. https://www.semantic-web-journal.net/node/3972 ; 저자 저장소 https://github.com/oeg-upm/ERA-SHACL-Benchmark/ .

[실무] 유럽 철도 인프라 RINF 그래프의 오류와 합성 위반을 결합한 benchmark이다. 공개 README는 전체 약 55 million triples, 3개 크기의 그래프와 3개 shape 부분 집합, 엔진별 9개 성능 조합을 설명한다. 데이터는 European Union Agency for Railways(ERA), 2025-01-06, Zenodo v1, DOI 10.5281/zenodo.14605744, https://zenodo.org/records/14605744 의 407.6 MB 압축 N-Quads 파일이다. 파일명 2025-01-05-rinf-xml-combined.nq.xz, 게시 MD5 d4cc6012a3193408916de0c96cfc609c.

[실무] 저자 저장소는 tests/core, tests/sparql, shapes, engines, results, analysis를 제공한다. get_data.sh는 고정 덤프를 다운로드하고 N-Triples 형태로 바꾸며, 줄 번호로 ES/FR subset을 추출하고 vocabulary를 결합한다. 실행 예제와 정확한 절차는 https://github.com/oeg-upm/ERA-SHACL-Benchmark/blob/main/get_data.sh ; https://github.com/oeg-upm/ERA-SHACL-Benchmark/blob/main/run_test.sh ; https://github.com/oeg-upm/ERA-SHACL-Benchmark/blob/main/run_benchmark.sh .

제안 재현 절차(원본 스크립트를 검토·격리한 후 실행):

~~~bash
git clone https://github.com/oeg-upm/ERA-SHACL-Benchmark.git
cd ERA-SHACL-Benchmark
git rev-parse HEAD
# get_data.sh의 고정 URL, TLS 설정, 줄 범위, 입력 해시를 검토.
# 승인된 다운로드 방법으로 원본 파일을 확보하고 MD5 및 자체 SHA-256 기록.
bash get_data.sh
# engines/build_images.sh와 requirements 및 이미지 버전을 검토하고 빌드.
bash run_test.sh
bash run_benchmark.sh
~~~

주의: get_data.sh의 curl -k는 TLS 인증 검사를 끈다. 그 명령을 신뢰된 배포 절차에 그대로 넣지 않고 인증서 검증·해시 확인을 별도 적용할 것을 제안한다. 줄 기반 변환으로 명명 그래프의 의미를 버리는 경우가 우리 도서관의 버전 경계와 다르므로 재현 용도 외에 그대로 적용하지 않는다. 두 번째 실행에서 vocabulary 결합 파일을 어떻게 재생성할지도 검토해야 한다. 근거: 위 get_data.sh 원문. 코드 저장소 루트 파일 목록에는 명시적인 LICENSE 파일을 찾지 못했고 원본 Zenodo 기록의 구체 라이선스 표기도 확보하지 못했다: **not found**. 공개 접근으로부터 복사·재배포 권리를 추정하지 않는다. 논문과 결과를 링크하고 라이선스 확인 후 사내 반입/재배포를 결정한다.

### 2.2 이번 연구의 직접 재집계: 공개 CSV의 39개 시험

[재집계] GitHub 플러그인으로 https://github.com/oeg-upm/ERA-SHACL-Benchmark/blob/main/results/tests_report.csv 를 읽었다. 읽은 blob SHA: 1a8fbe25ff43dd7111c4d2a82609bcfd45fd1329. 각 줄의 engine, case, True/False를 분류했다. 파일은 346개 행, 서로 다른 case 경로 39개였다. 아래의 분모는 기록된 행과 전체 관측된 case 집합 39개를 구별한다. 엔진이 실제로 이 시험을 다시 수행한 것이 아니며, False는 **저자 CSV상 비교 불일치**이지 반드시 엔진의 의미적 FN은 아니다.

| 엔진 | 기록 행 | True | False | 39개 기준 미기록 | True/기록 행 |
|---|---:|---:|---:|---:|---:|
| maplib | 38 | 33 | 5 | 1 | 86.84% |
| Jena | 39 | 37 | 2 | 0 | 94.87% |
| TopBraid | 39 | 37 | 2 | 0 | 94.87% |
| RDF4J | 38 | 31 | 7 | 1 | 81.58% |
| RDFUnit | 39 | 31 | 8 | 0 | 79.49% |
| dotnet_rdf | 39 | 35 | 4 | 0 | 89.74% |
| pySHACL | 39 | 37 | 2 | 0 | 94.87% |
| Corese | 39 | 26 | 13 | 0 | 66.67% |
| Trav-SHACL | 36 | 0 | 36 | 3 | 0% |

출처(직접 계산의 입력 전체): https://github.com/oeg-upm/ERA-SHACL-Benchmark/blob/main/results/tests_report.csv . 합계 검산: 기록 행 346개, 39×9=351개와의 차이 5개. Trav-SHACL은 CSV에는 있지만 현재 README/run_test.sh에 나열한 8개 실행 엔진과 일치하지 않는다. 해당 행의 실험 버전 및 현재 비교에 포함된 이유: not found. 따라서 표는 선정 순위가 아니며 동일한 엔진 모드·버전·실행의 비교라고 단정할 수 없다.

[실무] 다른 공개 결과인 https://github.com/oeg-upm/ERA-SHACL-Benchmark/blob/main/results/completeness.csv 는 engine/experiment/type/count 형태의 550개 데이터 행과 헤더를 포함한다. 여기서 type=ValidationResult의 count는 결과의 수이지 독립 gold에 대한 TP가 아니다. 각 엔진별 원시 reports와 비교 코드를 보존하고 비교 기준부터 확인한다.

### 2.3 불일치 2건을 원시 보고서에서 직접 검사

[재집계/관찰] pySHACL, Jena, TopBraid에서 공통으로 False인 아래 두 case를 찾았다. 특히 pySHACL의 저장된 결과는 실제 기대 위반의 핵심 필드와 육안상 일치한다.

| case | 기대 결과의 핵심 | pySHACL의 공개 원시 보고서 관찰 |
|---|---|---|
| path-sequence-era-001 | trackPhaseInfo → phaseInfoLength 경로, 빈 lexical xsd:integer, DatatypeConstraintComponent, conforms=false | 동일 focus node, 경로, value, component, sourceShape, severity와 conforms=false를 기록 |
| or-era-002 | trackPhaseInfo → phaseInfoDistanceType 경로, 빈 문자열, OrConstraintComponent, conforms=false | 동일 focus node, 경로, value, component, sourceShape, severity와 conforms=false를 기록 |

기대 파일: https://github.com/oeg-upm/ERA-SHACL-Benchmark/blob/main/tests/core/path/path-sequence-era-001.ttl ; https://github.com/oeg-upm/ERA-SHACL-Benchmark/blob/main/tests/core/property/or-era-002.ttl . 실제 보고서: https://github.com/oeg-upm/ERA-SHACL-Benchmark/blob/main/results/pyshacl/reports/core/path/path-sequence-era-001-report.ttl ; https://github.com/oeg-upm/ERA-SHACL-Benchmark/blob/main/results/pyshacl/reports/core/property/or-era-002-report.ttl .

공개 비교 스크립트 https://github.com/oeg-upm/ERA-SHACL-Benchmark/blob/main/analysis/earl_tests_report.py 를 읽었다. CONSTRUCT로 report의 주요 필드를 투영한 다음 RDFLib graph isomorphism을 비교하고, 불일치에 EARL cantTell을 사용한다. 경로가 blank node인 RDF list 구조 자체를 CONSTRUCT가 복사하지 않고 sh:resultPath의 객체만 복사하는 구조가 관찰되었다. 이 경우 구조적으로 다른 list를 동일시하거나, 다른 공유 구조를 가진 보고서의 비교에 영향을 줄 수 있는 비교기 설계상 위험이 있다. 또한 이 코드의 현재 버전은 불일치를 cantTell로 표현한다. CSV를 생성한 정확한 코드·환경·실행 버전과 두 불일치의 원인: **not found**. 육안 관찰만으로 True로 다시 쓰거나 엔진이 완전히 맞다고 단정하지 않는다.

[제안] 결과 비교기 자체를 대상으로 다음 반례를 실행해야 한다. 경로의 RDF list blank node 이름만 변경한 정상 동치 report는 같아야 하고, 두 predicate 순서가 바뀐 경로는 달라야 한다. 메시지 언어만 다른 report는 업무 위반 key로는 같아야 하되 규범 시험에서는 요구 필드에 맞춰 별도 비교한다. 기대 0개 결과인 report도 conforms와 결과의 유무가 보존되어야 한다. sh:sourceShape가 blank node일 경우 안정적인 rule ID나 구조적 식별을 도입한다. 근거: https://www.w3.org/TR/shacl/#validation-report ; https://www.w3.org/TR/shacl/#property-paths ; 위 공개 비교 스크립트.

### 2.4 이 벤치마크가 주는 추가 가치와 한계

- 검증 가능: 실제 인프라 데이터에서 추출된 오류와 합성 오류, Core/SPARQL 기능, 원시 validation report의 비교, load/validation time 및 memory 측정 절차. 출처: https://github.com/oeg-upm/ERA-SHACL-Benchmark/ .
- 검증 불가: 공장 물리 단위의 정당성, 연구 주장 사실성, 한영 검색, 버전 전이 정책, 특정 inference regime에서 모든 위반을 정확히 검출하는가. 이 자산에 그런 gold가 있는지: not found.
- 기존 시험의 알려진 한계: subset이며 일부 데이터·결과 기록이 불완전하고, 위의 두 report 불일치 원인이 미확인이다. 따라서 benchmark 비교기 검증과 원본 report 보존을 필수로 한다. 출처: 공개 tests_report.csv 및 비교 코드, §2.3.
- 원고의 확정 게재와 독립 재현: not found. 현재 단계에서 논문의 숫자를 독립적 산업 표준으로 인용하지 않는다.

## 3. 추론과 규모를 재현하는 공개 데이터: 구체적인 획득 목록

### 3.1 Re-SHACL (2024): 전체 추론을 한 숫자로 요약하지 않는다

Jin Ke, Zenon Zacouris, Maribel Acosta, 2024, Proceedings of the VLDB Endowment 17(11), 3589–3601, Efficient Validation of SHACL Shapes with Reasoning. https://doi.org/10.14778/3681954.3682023 ; https://www.vldb.org/pvldb/vol17/p3589-acosta.pdf . 기존 총괄 보고서에 상세 결과 표가 있으므로 이곳에서는 artifact 단위로 기록한다.

- 데이터: Zenodo v4, DOI 10.5281/zenodo.12806052, https://zenodo.org/records/12806052 . 게시 전체 6.8 GB. 개별 파일과 MD5 제공.
- 코드: https://github.com/DE-TUM/Re-SHACL . requirements.txt, run.py, run_experiment.py, source/ShapesGraphs 및 Outputs. README는 EnDe와 LUBM 선택, pyshacl, pyshacl-rdfs, pyshacl-owl, reshacl 선택을 설명한다.
- 라이선스: Zenodo 레코드의 명시 라이선스 및 코드의 SPDX/license 파일 확인: not found. GitHub 메타데이터에도 명확한 SPDX가 표시되지 않았다. 코드와 데이터 모두 재배포는 확인 후 결정.

| 획득할 파일 | 게시 파일 크기 | 사용 목적 |
|---|---:|---|
| dbpedia_ende50.ttl | 34.1 MB | 첫 실데이터 추론 사례 |
| dbpedia_ende100.ttl | 58.1 MB | 크기 확장 |
| dbpedia_ende1000.ttl | 202.0 MB | 대형 closure와 timeout |
| dbpedia_shape30.ttl | 333.0 kB | 고정 shape 입력 |
| wikidata_wds.ttl | 479.5 MB | 다른 그래프 구조 |
| wikidata_wdm.ttl | 1.7 GB | 중간 규모 |
| wikidata_wdl.ttl | 4.3 GB | 큰 그래프 |
| wikidata_shape100.ttl | 51.9 MB | 고정 shape 입력 |

크기 출처: https://zenodo.org/records/12806052 . MB/GB는 게시자의 파일 단위이지 RAM 요구량이나 triple 수가 아니다.

[공개 실측] 기존 보고서가 확인한 논문 표의 대표 수치로 DB50 약 534,696 triples, DB1000 약 3,382,528 triples, Wikidata WDL 약 29,101,498 triples이다. DB1000 full OWL closure 대비 target reasoning+병합 사례의 약 175M 대 4.12M triples는 논문 §5의 특정 방법 비교이며, 다른 비교 기준의 116M 수치와 혼합하면 안 된다. pySHACL OWL의 큰 그래프 timeout이 보고되었다. 출처: https://www.vldb.org/pvldb/vol17/p3589-acosta.pdf (기존 총괄 보고서가 확인한 §5와 표의 범위). 이 데이터는 추론을 추가했을 때의 graph expansion, 보고 수 변화, 시간·메모리의 비교를 재현하는 자산이지 독립 위반 gold의 모집단은 아니다.

[한계] sameAs 병합 후 보고 수 감소를 곧바로 precision 향상으로 해석할 수 없다. 연구 그래프에서는 동일 개체와 서로 다른 출판 레코드 ID가 별개 업무 의미를 가진다. 각 모드의 독립 violation gold, 공개 자료 전체의 현재 검증기별 재현 결과, 업무적 정합성 증명은 not found. 저자 README에는 TODO 표기가 남아 있으므로 실행 의존성과 데이터 경로를 실제 확인한다. 출처: https://github.com/DE-TUM/Re-SHACL ; https://www.vldb.org/pvldb/vol17/p3589-acosta.pdf .

### 3.2 Trav-SHACL: 재현 자료 라이선스가 확인된 합성 데이터

Mónica Figuera, Philipp D. Rohde, Maria-Esther Vidal, 2021, Proceedings of the Web Conference 2021 (WWW), Trav-SHACL: Efficiently Validating Networks of SHACL Constraints, https://doi.org/10.1145/3442381.3449877 . 데이터 레코드 DOI 10.25835/0035739, https://data.uni-hannover.de/en/dataset/trav-shacl-benchmarks-experimental-settings-and-evaluation .

[공개 자료] 데이터 레코드는 CC BY 3.0, 총 4.7 GByte라고 명시한다. 8/32/256 대학을 모사하는 SKG/MKG/LKG가 각각 세 변형씩 있어 총 9개 그래프를 제공한다. 대학 연결 triple을 조작하여 유효 대학 비율을 달리한다. 아래 파일은 각각 다운로드 가능하다.

| 파일 | 게시 크기 | 목적 |
|---|---:|---|
| rdf-turtle.zip | 1.6 GByte | Turtle 데이터 |
| virtuoso-db.zip | 3.1 GByte | Virtuoso 7.20.3229에 적재된 데이터 |
| shape-schemas.zip | 11.0 KByte | 3개 계열 제약 |
| Evaluation-WWW2021.zip | 141.2 KByte | 평가 재현 스크립트 |

출처: https://data.uni-hannover.de/en/dataset/trav-shacl-benchmarks-experimental-settings-and-evaluation . 코드 https://github.com/SDM-TIB/Trav-SHACL 는 GPL-3.0, 2021 결과 재현용 branch eval-www2021을 안내한다. 데이터의 CC BY와 코드 GPL을 분리한다.

[공개 실측/한계] 논문의 27 testbed, 최대 약 34M triples에서의 최적화 효과는 총괄 보고서 참조. 새 엔진의 일반 SHACL Core/SPARQL 적합성이나 추론 전체 지원의 증거로 사용하지 않는다. 코드가 명시하는 shape network/endpoint 기반 방식과 해당 제약 범위에서 평가한다. 출처: https://github.com/SDM-TIB/Trav-SHACL ; https://arxiv.org/abs/2101.07136 . 특정 업무의 수치/단위 오류·출처 참조·한국어 자료의 정답 및 완전 위반 P/R: not found.

### 3.3 자동 shape 추출 원본과 오류 수정판: 2023 → 2026

Kashif Rabbani, Matteo Lissandrini, Katja Hose, 2023, 공개 데이터 Automatically Extracted SHACL Shapes for WikiData, DBpedia, YAGO-4, and LUBM & Associated Coverage Statistics. DOI 10.5281/zenodo.7598613, https://zenodo.org/records/7598613 . 코드 QSE: https://github.com/dkw-aau/qse (GitHub 메타데이터와 공개 조직 페이지에서 MIT 확인). 관련 2022 WWW Companion의 SHACL and ShEx in the Wild 논문 및 웹사이트 https://dl.acm.org/doi/10.1145/3487553.3524253 ; https://relweb.cs.aau.dk/validatingshapes/ ; QSE 설명 https://relweb.cs.aau.dk/qse/ .

Jin Ke, Antoon Bronselaer, Maribel Acosta, 2026-06-17, Zenodo v1, Knowledge Graphs and SHACL Shape Schemas for Validation Experiments (LUBM, DBpedia, Wikidata, YAGO-4), DOI 10.5281/zenodo.20728918, https://zenodo.org/records/20728918 . 새로운 레코드의 설명은 원래 자동 추출 shape의 일부 구문 오류를 수정하고 통계용 비제약 메타데이터를 제거했다고 명시한다. **알려진 데이터 결함을 명시적으로 수정한 판본**이라는 것이 이 자료의 핵심 가치다. 수정 전후의 모든 개별 diff·오류 목록은 not found. 양쪽 Zenodo 데이터 라이선스의 명시 문구는 이번 웹 출력에서 확인하지 못했다(not found). QSE 코드의 MIT를 데이터로 확대 해석하지 않는다.

| 자료 | 크기(게시 값) | 관찰되는 내용 |
|---|---:|---|
| 2023 QSE 레코드 전체 | 2.2 GB | shape TTL 및 실행용 JAR |
| DBpedia_SHACL.ttl | 14.0 MB | 자동 추출 shape |
| LUBM_SHACL.ttl | 167.3 kB | 합성 KG shape |
| WikiData_SHACL.ttl | 1.9 GB | 대규모 shape |
| YAGO-4_SHACL.ttl | 108.6 MB | 자동 추출 shape |
| shacl-generator-program.jar | 163.5 MB | 추출 프로그램 |
| 2026 수정 레코드 전체 | 2.7 GB | 압축 graph 및 shape |
| lubm_skg.zip / lubm_mkg.zip / lubm_lkg.zip | 11.3 / 51.4 / 440.5 MB | 크기별 입력 |
| dbpedia_dbs.zip / dbpedia_dbm.zip / dbpedia_dbl.zip | 43.1 / 97.0 / 140.8 MB | 크기별 입력 |
| wikidata_wds.zip / wikidata_wdm.zip / wikidata_wdl.zip | 20.4 / 119.7 / 313.0 MB | 크기별 입력 |
| yago-4_ygs.zip / yago-4_ygm.zip / yago-4_ygl.zip | 207.3 / 414.0 / 769.3 MB | 크기별 입력 |

출처: https://zenodo.org/records/7598613 ; https://zenodo.org/records/20728918 . 압축 크기 차이를 그래프 크기 또는 메모리 절감율로 읽지 않는다. 두 레코드는 역할이 다르다.

[한계/제안] 2023 레코드의 coverage는 void:entities를 이용한 관측된 shape 만족 개체 수로 표현된다. 원본 Wikidata는 비영어 문자열을 제거한 입력이다. 그러므로 높은 coverage는 필수 제약의 독립적 정확도와 같지 않으며, 이 입력으로 우리 한영 어휘의 coverage를 주장할 수 없다. source: https://zenodo.org/records/7598613 . 자동 shape의 후보 생성에는 사용할 수 있으나 사람이 승인한 필수 규칙으로 승격하기 전 정상 반례와 잘못된 단위/링크/상태를 주입한 반례를 모두 확인한다. 추출기와 검증기가 동일 데이터의 규칙성을 학습하여 만든 gold를 서로 인증하지 않게 한다.

### 3.4 최신 범용 실행 harness 후보: rudof-shacl-benchmarks

https://github.com/rudof-project/rudof-shacl-benchmarks (2026 공개 저장소; LICENSE 원문 MIT, https://github.com/rudof-project/rudof-shacl-benchmarks/blob/master/LICENSE ). 학술 동료 심사 논문의 대응 서지: not found. README의 설정에는 ERA(es/fr/era × core/tds/era), LUBM(5/10/50/100/500 대학), ICDD(크기 1/2/3/4와 binary/direct​​ed 계열) 등이 포함되어 있다. 각 자산의 정확한 생성된 바이트 수·라이선스는 별도 확인 필요(not found). 코드 MIT가 외부 데이터에 대한 권리를 대체하지 않는다.

[실무] 저장소를 recursive clone하고 Taskfile 및 Docker toolchain, data generate, engine image를 구성한다. README의 명령:

~~~bash
git clone --recursive https://github.com/rudof-project/rudof-shacl-benchmarks.git
cd rudof-shacl-benchmarks
task toolchain:docker:build
task data:docker:generate
task engine:docker:build
task docker:engine:bench
~~~

결과 CSV는 warm-up을 제외한 실행별 ms, Turtle은 마지막 validation report로 기록한다고 명시한다. rudof_v1/v2, maplib, pyshacl, corese, jena, rdf4j, rdfunit, topbraid 등을 같은 harness로 시험할 수 있다. 출처: https://github.com/rudof-project/rudof-shacl-benchmarks . [제안] 우리 업무의 모든 반복에 raw report를 보존하는 방식으로 확장하며, 모드·엔진 버전·데이터 해시를 별도 기록한다. 실제 공식 비교 성능 수치, 동일 entailment의 독립 gold 적합성, 특정 버전의 알려진 구현 결함: not found. harness는 후보이지 검증기의 정답을 보증하지 않는다.

## 4. 실제 검증기와 보조 도구 — 라이선스·재사용 범위·실패 사례

### 4.1 도구 등록부

| 도구와 얻는 방법 | 라이선스·크기 | 검사 가능한 범위와 제한 | 출처 |
|---|---|---|---|
| pySHACL, pip install pyshacl 또는 고정 source | Apache-2.0, 정확한 고정 릴리스 설치 크기 not found | Core/SPARQL, RDFLib, OWL-RL 확장. remote 모드는 자체 rdfs/owl inference, ontology mix-in 등을 지원하지 않는다는 README 제한 | https://github.com/RDFLib/pySHACL ; https://github.com/RDFLib/pySHACL/blob/master/LICENSE.txt |
| Apache Jena jena-shacl, CLI 또는 Maven | Apache-2.0, 패키지 크기 not found | Core/SPARQL 및 Fuseki 연동. 자동으로 pySHACL과 같은 entailment가 된다고 가정할 수 없음 | https://jena.apache.org/documentation/shacl/index.html ; https://github.com/apache/jena/blob/main/jena-shacl/src/main/java/org/apache/jena/shacl/ShaclValidator.java |
| TopBraid SHACL API, Java/Maven·배포 파일 | Apache-2.0, 크기 not found | Core/SPARQL/Advanced Features; 일부 과거 Compact Syntax/JS 지원 변경. Jena 기반이므로 Jena와 완전 독립 오류 모델이라고 보지 않음 | https://github.com/TopQuadrant/shacl |
| Eclipse RDF4J ShaclSail | Eclipse Distribution License 1.0(BSD-style), 크기 not found | transaction 단위 검증과 bulk 검증, full 대비 변경 영향 범위 재현 필요 | https://rdf4j.org/documentation/programming/shacl/ ; https://github.com/eclipse-rdf4j/rdf4j/blob/main/pom.xml |
| ROBOT, jar 또는 Docker | BSD-3-Clause, 크기 not found | ontology release용 report, verify, reason; OBO 관행의 default를 한영 도서관의 필수 규칙으로 그대로 적용하지 않음 | https://github.com/ontodev/robot ; https://robot.obolibrary.org/report ; https://robot.obolibrary.org/verify ; https://robot.obolibrary.org/reason |
| QUDT, 고정 tag의 TTL 및 SHACL | CC BY 4.0(QUDT.org 표시), 고정 릴리스 파일 크기/개체 수 not found | quantity kind, 단위, dimension, 폐기된 어휘와 대체 참조. 변환 상수/단위 정책의 물리적 정당성은 별도 실험 필요 | https://github.com/qudt/qudt-public-repo/releases ; https://github.com/qudt/qudt-public-repo/blob/main/LICENSE.md |
| Hypothesis, pip install hypothesis | MPL-2.0(예외 파일 별도), 크기 not found | 속성 기반 입력·반례 생성 및 축소, 독립 gold의 의미를 자동으로 제공하지 않음 | https://github.com/HypothesisWorks/hypothesis ; https://github.com/HypothesisWorks/hypothesis/blob/master/LICENSE.txt |

ROBOT 서지: R. C. Jackson, J. P. Balhoff, E. Douglass, N. L. Harris, C. J. Mungall, J. A. Overton, 2019, BMC Bioinformatics 20, ROBOT: A tool for automating ontology workflows, https://github.com/ontodev/robot . Hypothesis 서지: David R. MacIver, Zac Hatfield-Dodds, contributors, 2019, Journal of Open Source Software 4(43), 1891, https://doi.org/10.21105/joss.01891 .

[실무] ROBOT reason은 논리 일관성 및 unsatisfiable class를 검사한 뒤 분류하며, verify는 위반 행을 반환하는 SPARQL SELECT를 사용한다. report 기본은 imports closure를 무조건 포함하지 않아 import에만 있는 label이 누락으로 나타날 수 있다. 우리 프로젝트에서는 승인한 import 스냅샷만 합치고 결과 차이를 검사한다. 출처: https://robot.obolibrary.org/reason ; https://robot.obolibrary.org/verify ; https://robot.obolibrary.org/report . ROBOT을 전체 ABox SHACL 검증기의 대체로 사용하지 않는다.

[실무] QUDT 저장소는 사용자용 폐기 어휘 검사와 기여자용 온톨로지 자체 무결성 검사를 구분한다. https://github.com/qudt/qudt-public-repo . 공개 릴리스 변경 이력에는 2.1.17에서 잘못 구성된 UCUM 코드와 단위/quantity kind 차원 벡터 불일치를 수정한 기록이 있다. https://github.com/qudt/qudt-public-repo/discussions/315 . 따라서 QUDT 최신판의 전체 단위를 무조건 허용하는 것보다 승인한 버전에서 quantity kind·dimension·허용 단위의 조합을 반입하고, 갱신 시 과거 gold를 돌리는 것이 타당하다. 특정 프로젝트 레버에 적합한 단위 허용 목록: not found.

### 4.2 pySHACL의 공개 기능 제한과 새 회귀 사례

[실무] pySHACL README의 CLI는 inference none/rdfs/owlrl/both를 명시한다. 0은 conformant, 1은 non-conformant, 2 runtime error, 3 not-implemented라는 문서 설명이 있다. pySHACL 자체 benchmark는 같은 소형 그래프에서 네 추론 모드를 반복하는 스크립트이다. https://github.com/RDFLib/pySHACL ; https://github.com/RDFLib/pySHACL/blob/master/benchmarks/benchmark.py . 이것은 대형 생산 그래프의 SLA가 아니다.

공개 issue는 아직 결론이 아닐 수 있으므로 결함 확정 대신 재현 후보로 등록한다.

| 공개 issue | 제기된 증상 | 자체 회귀 시험에 추가할 이유 |
|---|---|---|
| #221 (2024-02-15) | sh:entailment 선언과 --advanced/inference 설정 사이 처리 | shapes의 선언을 무시한 채 성공하는지 확인 |
| #306 (2026-01-09) | 중첩 inversePath 처리 문제 보고 | 버전·근거 역경로 검증 |
| #337 (2026-10-26) | pyoxigraph Store와 RDFLib Graph 간 qualifiedValueShape/역경로의 hasValue/in 판정 차이 보고 | backend 변경에도 gold 불변인지 확인 |
| #339 (2026-11-04) | xsd:gYear의 minInclusive/maxInclusive 오류 보고 | 날짜·버전 데이터형 경계 검사 |

출처: https://github.com/RDFLib/pySHACL/issues/221 ; https://github.com/RDFLib/pySHACL/issues/306 ; https://github.com/RDFLib/pySHACL/issues/337 ; https://github.com/RDFLib/pySHACL/issues/339 ; 목록 https://github.com/RDFLib/pySHACL/issues . 각 issue의 현재 수정 여부, 영향을 받는 모든 버전 및 독립 재현: not found. 고정한 릴리스에서 실행하고 결과를 기록할 때까지 합격/불합격 판단을 보류한다. pySHACL --inference 옵션과 sh:entailment IRI 선언이 같다고 가정하지 말고, 사용 가능한 profile을 manifest에 명시하고 미지원 요구를 오류로 처리한다. 규범 출처: https://www.w3.org/TR/shacl/#shacl-rdfs .

## 5. 검색 및 주장-근거 판정용 공개 gold: 기존 TREC·FEVER를 넘어

### 5.1 MIRACL: 한영 검색의 독립 qrel

Xinyu Zhang, Nandan Thakur, Odunayo Ogundepo, Ehsan Kamalloo, David Alfonso-Hermelo, Xiaoguang Li, Qun Liu, Mehdi Rezagholizadeh, Jimmy Lin, 2023, Transactions of the Association for Computational Linguistics 11, 1114–1131, MIRACL: A Multilingual Retrieval Dataset Covering 18 Diverse Languages. https://aclanthology.org/2023.tacl-1.63/ ; https://doi.org/10.1162/tacl_a_00595 ; 프로젝트 https://project-miracl.github.io/ ; 공개 저장소 https://github.com/project-miracl/miracl .

[공개 자료] 논문은 18개 언어, 약 78k 질의 및 726k 이상의 원어민 관련성 판정을 보고한다. GitHub README의 공개 train/dev 표에서 다음을 직접 확인했다. J는 양·음성 판정의 합계, passage는 검색 단위, article은 Wikipedia 원문 기사 수이다.

| 언어 | train Q | train J | dev Q | dev J | corpus passages | corpus articles |
|---|---:|---:|---:|---:|---:|---:|
| 한국어 ko | 868 | 12,767 | 213 | 3,057 | 1,486,752 | 437,373 |
| 영어 en | 2,863 | 29,416 | 799 | 8,350 | 32,893,221 | 5,758,285 |

출처: https://github.com/project-miracl/miracl/blob/main/README.md ; https://project-miracl.github.io/ . 전체 논문의 숫자와 공개 train/dev 부분 집합의 숫자는 서로 다른 분모이다.

[획득·라이선스] 코드 Apache-2.0: https://github.com/project-miracl/miracl/blob/main/LICENSE . 공개 topics/qrels 데이터 카드 Apache-2.0, 저장소 파일 총 15.3 MB: https://huggingface.co/datasets/miracl/miracl/tree/main . corpus 카드도 Apache-2.0 표시, 파일 총 16.2 GB: https://huggingface.co/datasets/miracl/miracl-corpus/tree/main . 한국어 및 영어 하위 폴더를 필요한 split과 함께 받는다. corpus는 Wikipedia에서 파생하므로 원문 저작권·attribution·share-alike 등의 적용을 별도 확인하며, 데이터 카드 라이선스만으로 원본 텍스트 재배포의 모든 권리가 정리됐다고 가정하지 않는다.

[실무] qrels는 qid Q0 docid relevance, topics는 qid와 query, corpus는 docid/title/text를 제공한다. dataset card: https://huggingface.co/datasets/miracl/miracl-corpus ; https://github.com/project-miracl/miracl . README는 WSDM 2023 Cup challenge로 소개한다. 이 경쟁 데이터의 용도는 관련성 검색 baseline 및 평가 코드 교차 검증이다.

[한계] 논문은 monolingual retrieval, 즉 질의와 corpus가 같은 언어인 시험을 목표로 한다. 한국어 질의→영어 보고서, 이전 버전 용어→현재 문서, 물리적 조건부 규칙, 사내 시뮬레이션의 근거까지 검증하는 gold는 아니다. 해당 교차 언어/버전/조건 조합에 대한 독립 gold는 not found. 또한 qrel의 없는 행을 모두 비관련으로 기록하지 않는다. 본 프로젝트에서 교차 언어 쌍을 만들고 평가자가 의미 보존 여부를 독립 검토해야 한다. 출처: https://aclanthology.org/2023.tacl-1.63/ .

### 5.2 SciFact: 과학 주장과 증거 문장

David Wadden, Shanchuan Lin, Kyle Lo, Lucy Lu Wang, Madeleine van Zuylen, Arman Cohan, Hannaneh Hajishirzi, 2020, EMNLP, pp.7534–7550, Fact or Fiction: Verifying Scientific Claims, https://aclanthology.org/2020.emnlp-main.609/ ; https://doi.org/10.18653/v1/2020.emnlp-main.609 . 코드/데이터 https://github.com/allenai/scifact ; 데이터 다운로드 https://scifact.s3-us-west-2.amazonaws.com/release/latest/data.tar.gz .

[공개 자료] 약 1.4K 전문가 작성 과학 주장, 관련 abstract의 지지/반박 판정과 근거 문장 annotation. 원문 공개 자료가 제공하는 것은 문헌 증거 판정의 형식과 평가 방법이지 물리 모델의 독립 실측 결과가 아니다. 패키지 압축 크기 및 이번 연구에서 실제 읽어 검증한 claim 수: not found. 출처: 위 논문·저장소.

[라이선스] claim 및 evidence annotation: CC BY 4.0, corpus abstracts: ODC-By 1.0, 코드: Apache 2.0. 출처: https://github.com/allenai/scifact/blob/master/LICENSE.md . 세 파일군을 동일 라이선스로 등록하지 않는다.

[경쟁] David Wadden, Kyle Lo, 2021, Second Workshop on Scholarly Document Processing at NAACL, Overview and Insights from the SCIVER shared task on Scientific Claim Verification, https://aclanthology.org/2021.sdp-1.16/ . 11팀 14제출, 주요 metric에서 +23 F1 초과 개선을 보고한다. 이는 당시 공유 과제 성능이고 현재 도서관의 claim–evidence 정확도는 아니다. 최신 리더보드의 가용성 및 모든 제출 코드의 라이선스는 not found. 데이터·평가 형식은 https://github.com/allenai/scifact 및 https://sdproc.org/2021/sharedtasks.html#sciver 에서 접근한다.

[제안] 본 프로젝트는 claim 원문 버전, source 문헌 버전, sentence/span 위치, support/refute, 조건의 적용 범위, 별도 unjudged를 갖는 평가 fixture를 만든다. SciFact의 구조를 활용하되 영어 생의학 중심 텍스트를 우리 도메인 정답으로 간주하지 않는다.

### 5.3 SciFact-Open: 대규모 검색과 조건부 증거의 결손

David Wadden, Kyle Lo, Bailey Kuehl, Arman Cohan, Iz Beltagy, Lucy Lu Wang, Hannaneh Hajishirzi, 2022, Findings of EMNLP, SciFact-Open: Towards open-domain scientific claim verification. https://aclanthology.org/2022.findings-emnlp.347/ . 데이터 및 평가 코드 https://github.com/dwadden/scifact-open .

[공개 자료] corpus 500K 과학 abstract. 네 개 모델의 후보를 pooling하여 증거를 판정한 시험 데이터다. 공개 데이터 설명은 claims.jsonl, claims_metadata.jsonl, corpus.jsonl, corpus_candidates.jsonl 및 prediction 파일을 구분한다. claim의 evidence provenance는 citation 또는 pooling으로 구분한다. https://github.com/dwadden/scifact-open/blob/main/doc/data.md . README는 다음 명령으로 자료 확보와 논문 주요 평가의 재현을 안내한다.

~~~bash
git clone https://github.com/dwadden/scifact-open.git
cd scifact-open
# README의 요구 환경과 외부 다운로드 URL을 승인 후 고정
bash script/get_data.sh
python script/run_eval.py
~~~

[한계/공개 실측] 논문은 소형 corpus에서 개발한 모델들이 큰 corpus에서 최소 15 F1 감소를 보인다고 보고하며, 특정 조건에서만 주장을 뒷받침하는 evidence 현상을 분석한다. 출처: https://aclanthology.org/2022.findings-emnlp.347/ . 이는 모든 주장에 대한 증거의 완전한 전수 판정이 현실적으로 어렵다는 사례이고, 모델 pooling에 들지 않은 증거가 미판정일 수 있다. SciFact-Open README는 평가 스크립트 출력과 논문 bootstrap 평균 사이 작은 차이가 발생할 수 있음을 설명한다. https://github.com/dwadden/scifact-open/blob/main/README.md . 원본 code/data 각각의 명시 라이선스와 정확한 다운로드 바이트 수, 이번 조사에서 확인한 전체 claim 수: not found. SciFact 원본의 라이선스를 SciFact-Open에 자동 승계하지 않는다.

[제안] unresolved claim은 실패 레코드가 아니라 정상적으로 표현될 수 있는 상태이다. 현재 확보한 evidence가 없다는 판단과 논리적 반박을 구분하고, 조건의 일부만 맞으면 context-only 또는 conditional-support로 별도 판정한다. 단, 검색 결과에 대한 독립 gold가 아직 없는 것과 이미 심사하여 insufficient로 판정한 것은 다른 상태다. 출처: https://aclanthology.org/2020.emnlp-main.609/ ; https://aclanthology.org/2022.findings-emnlp.347/ . 이 도메인에서 그런 gold의 실제 공개 자료는 not found.

## 6. 재현 계약: metric 정의와 결과 비교기의 자체 검증

### 6.1 제약 및 위반 단위

[규범] W3C SHACL, https://www.w3.org/TR/shacl/#core-components ; https://www.w3.org/TR/shacl/#property-paths ; https://www.w3.org/TR/shacl/#validation-report . 집합 기반으로 정의한 path 값 집합을

$$V_p(f,G)=\{x\mid f\xrightarrow{p}_Gx\},\qquad n_p=|V_p(f,G)|$$

로 둔다. $G$는 검증 뷰, $f$는 focus node, $p$는 SHACL path, $x$는 RDF 값 노드, $n_p$의 단위는 서로 다른 RDF 값 노드 개수이다. 카디널리티는 $m\le n_p\le M$, 정확히 하나라면 $m=M=1$이다. 중복 triple 자체는 RDF graph 집합에서 추가 개수로 보지 않는다. datatype은 각 값이 요구 literal/datatype 및 해당 lexical 조건을 충족하는가로 검사하고, unit 적합성은 업무 quantity kind의 승인된 단위 관계를 추가로 확인한다. https://www.w3.org/TR/shacl/#MinCountConstraintComponent ; https://www.w3.org/TR/shacl/#MaxCountConstraintComponent ; https://www.w3.org/TR/shacl/#DatatypeConstraintComponent ; https://www.w3.org/TR/rdf11-concepts/ ; https://github.com/qudt/qudt-public-repo .

[제안] $Y_i$는 fixture i의 독립 gold violation key 집합, $H_i$는 실제 report를 정규화한 집합으로 한다. key는 (fixture, schemaVersion, regime, focusStableId, ruleId, pathAST, 필요 시 value)이다. cardinality는 rule/path/focus 단위, 값별 오류는 value까지 포함한다. 동일 fixture에서 단위와 데이터형의 두 규칙이 모두 적용되면 두 key로 기록할 수 있다. 기준을 실행 전에 정한다.

$$TP=\sum_i|Y_i\cap H_i|,\quad FP=\sum_i|H_i\setminus Y_i|,\quad FN=\sum_i|Y_i\setminus H_i|.$$

$$P_v=\frac{TP}{TP+FP},\quad R_v=\frac{TP}{TP+FN},\quad F_1=\frac{2TP}{2TP+FP+FN}.$$

$TP,FP,FN$의 단위는 정규화한 위반 key 수, 비율은 무차원(또는 100을 곱한 %). 분모가 0인 경우 N/A로 별도 기록한다. 출처: https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html ; SHACL report 구조 https://www.w3.org/TR/shacl/#validation-report .

그래프 단위 정상 오차단과 불량 오허용은 별도로 계산한다. $N_{bad},N_{good}$은 기대 불량/정상 fixture 수, $N_{bad,allow}$는 잘못 허용한 불량 수, $N_{good,block}$은 차단한 정상 수(운영에서 오류로 격리된 정상 포함).

$$FAR=\frac{N_{bad,allow}}{N_{bad}},\quad FBR=\frac{N_{good,block}}{N_{good}},\quad C_{suite}=\frac{N_{fullpass}}{N_{required}}.$$

$C_{suite}$는 완전 일치한 case 수/사전에 선정한 필수 case 수이고 True/기록 행이 아니다. 실행 오류와 누락 보고서는 필수 사례 성공 분자에 포함하지 않는다. 단, 오류를 정상적인 위반 key로 변환하지 않는다. 별도의 완료율 $N_{completed}/N_{required}$을 기록한다. ERA 표의 pySHACL 37/39는 CSV의 True 비율이며 위반 P/R 또는 생산 실패율이 아니다. 출처: https://w3c.github.io/data-shapes/data-shapes-test-suite/ ; https://github.com/oeg-upm/ERA-SHACL-Benchmark/blob/main/results/tests_report.csv .

### 6.2 inference별 성능과 비교 계약

[제안] 원본/추론 뷰를 별도 시험한다. none은 SHACL이 정의한 subclass 처리까지 금지한다는 뜻이 아니다. sh:entailment 요구 미지원은 오류이다. https://www.w3.org/TR/shacl/#shacl-rdfs ; https://www.w3.org/TR/shacl/#targetClass .

$$E_e=\frac{|G_{sem}|}{|G_{raw}|},\quad t_{end}=t_{parse}+t_{closure}+t_{validate}+t_{report}+t_{gate}.$$

$E_e$는 동일 포함 범위에 대한 triple 수의 무차원 비율, $t$는 순차 실행 wall-clock 초, 병렬 실행은 실제 총 wall-clock도 별도 기록한다. RSS peak는 MiB, raw report 크기는 byte, 반복마다 완료/timeout/error 상태를 보존한다. $S=t_{baseline}/t_{candidate}$는 동일 데이터, 동일 업무 gold 및 동일 모드에서만 속도비로 해석한다. 근거: https://github.com/RDFLib/pySHACL/blob/master/benchmarks/benchmark.py ; https://github.com/oeg-upm/ERA-SHACL-Benchmark ; https://github.com/DE-TUM/Re-SHACL .

| 축 | 최소 비교 설계(제안) |
|---|---|
| 데이터 | W3C small, ERA real-world, Trav-SHACL 크기 변형, Re-SHACL inference, 고정 내부 snapshot |
| regime | none/RDFS/OWL-RL/both 또는 외부 물질화 후 none, 각각 다른 gold |
| 버전 | 동일 data/shape/ontology lock, 원본→이전→새 릴리스 |
| scale | triple 수, focus 수, shape 수, 역경로·체인·fan-out, sameAs 밀도, 오류 비율 |
| 실행 | cold/warm 분리, 반복마다 report와 resource limit 기록, timeout 숨기지 않음 |
| 결과 | 규범 test outcome, 독립 rule P/R/F1, 정상 대조 통과, 시간/메모리 각각 분리 |

작은 W3C 시험의 합격률에서 운영 SLA 및 위반 recall을 산출하는 공개 근거: not found. 2024 실험 결과의 하드웨어·그래프·추론 모드가 우리 환경과 동일하다는 근거: not found. 최신 독립 엔진 비교에서 모든 기능과 inference 모드가 동일한 결과 집합이라는 근거: not found. 성능 수치는 기능 정확도가 확인된 뒤에만 엔진 선택 기준으로 사용한다.

### 6.3 검색과 증거의 분모

[제안] query–document qrel 및 claim–evidence gold는 validator gold와 분리한다. $D_k(q)$는 질의 q의 중복 제거 상위 k 문서, $D^+(q)$는 독립 판정된 관련 문서 집합.

$$P@k=\frac{|D_k\cap D^+|}{k},\quad R@k=\frac{|D_k\cap D^+|}{|D^+|}.$$

$k$는 결과 슬롯 수, 분모는 각각 k와 판정 관련 문서 수이다. 반환량이 부족하면 빈 슬롯을 기록한다. 일부만 판정한 pooling에서는 R@k가 알려진 gold 기준임을 명시한다. claim–evidence의 $TP$는 올바른 방향·조건·문헌 버전·근거 위치의 쌍을 찾았을 때만 세고, 평가되지 않은 후보를 자동 FP로 라벨링하지 않는다. source: https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html ; https://aclanthology.org/2023.tacl-1.63/ ; https://aclanthology.org/2022.findings-emnlp.347/ .

동일한 문서의 한국어/영어 번역과 동일 결정의 여러 버전을 train/test에 무작위로 나누지 않고 문서/결정 계열 단위로 분리한다는 것은 본편의 프로젝트 제안이다. 독립 평가자가 모호한 조건을 보고 미판정으로 남길 수 있게 한다.

## 7. 도메인 fixture와 mutation package: 외부 자산으로 채울 수 없는 부분

기존 총괄 보고서의 13개 fixture 및 독립 oracle을 다시 쓰지 않는다. 여기서는 **검증기·shape·비교기 조합이 오류에 민감하고 정상 선택 데이터를 허용하는지**를 검사하는 재사용 패키지 구조를 제안한다. W3C 원본 사례는 변경하지 않고, ERA에서 관찰된 경로 보고서 비교 문제와 QUDT의 실제 변경 이력, Hypothesis의 반례 생성 기능을 연결한다. 출처: https://w3c.github.io/data-shapes/data-shapes-test-suite/ ; https://github.com/oeg-upm/ERA-SHACL-Benchmark/blob/main/analysis/earl_tests_report.py ; https://github.com/qudt/qudt-public-repo/discussions/315 ; https://github.com/HypothesisWorks/hypothesis .

### 7.1 제안 디렉터리 및 정답표

~~~text
x055-validation/
  lock.json                    # source URL, release/commit, licence, SHA-256
  upstream/w3c/                # 변경하지 않은 규범 시험
  upstream/era/                # 권리 확인 후 고정 시험·결과
  upstream/reasoning/          # 다운로드 절차와 원본 manifest
  schema/v1/{tbox,rbox,shapes}.ttl
  schema/v2/{tbox,rbox,shapes}.ttl
  fixture/base/                # 정상 witness
  fixture/mutants/             # 업무 변이 생성물
  fixture/expected.jsonl       # 독립 판정; 엔진 출력으로 생성하지 않음
  fixture/report-comparator/   # report 자체의 동치/비동치
  retrieval/qrels.tsv
  evidence/claim-evidence.jsonl
  runs/{runId}/                # 엔진/모드/버전/상태와 원시 report
~~~

이는 실제 저장소를 변경하는 작업이 아닌 보고서 내 설계안이다. 기존 원본과 신규 데이터의 권리 확인 전에는 URL·hash·다운로드 절차만 등록한다. lock.json에는 author, venue/year, artifact DOI/URL, revision, licence URL/ID, expected bytes, SHA-256, 입수 일시, 재배포 허용 여부, known defects, data/schema/regime 범위를 포함한다. 해시를 얻지 못한 다운로드 전 자산은 null과 not found를 명시하고, production 테스트 실행 전 실제 해시를 기록한다.

### 7.2 정상과 불량을 쌍으로 만드는 새로운 변이 계약

[제안] 아래 표의 PASS/BLOCK은 외부 벤치마크의 결과가 아니라 업무 정답 제안이다. 각 사례를 독립 검토하여 확정한 뒤 생성한다.

| ID | 정상 원본 → 변이 | 예상 | 포착 대상·공개 선례 |
|---|---|---|---|
| M01 | 시간 quantity kind와 허용 초 단위 → 압력 단위 | BLOCK | QUDT quantity kind/units, SHACL sh:in 또는 사전 join |
| M02 | 초 → 승인된 분 단위 + 정확한 환산 | PASS | 값이 달라져도 정상 단위; 과도한 sh:in을 검출 |
| M03 | 숫자 decimal → 문자열/ill-typed decimal | BLOCK | W3C datatype, ERA ill-typed integer |
| M04 | source에 실제 버전 레코드 → 존재하지 않는 IRI | BLOCK | sh:node/별도 참조 registry, IRI 형식만으로는 부족 |
| M05 | source 링크 대상이 승인된 다른 named graph에 존재 | PASS | closed scope의 허용 의존성 |
| M06 | version 한 개 → 다른 version 값 한 개 추가 | BLOCK | sh:maxCount |
| M07 | 같은 triple을 입력에서 한 번 더 직렬화 | PASS | RDF graph set |
| M08 | optional note 없음 ↔ 정상 note 추가 | PASS/PASS | 선택 필드의 누락을 차단하지 않음 |
| M09 | unresolved이고 evidence 없음 | PASS | 정상 미해결 |
| M10 | established로 상태 변경, evidence 없음 | BLOCK | 상태 조건/경로 |
| M11 | 직접 경로 → 승인된 subProperty/chain 경로만 존재 | raw와 semantic 별도 gold | inference가 원본 필수값을 은폐하는지 확인 |
| M12 | two version IDs + owl:sameAs | raw BLOCK, semantic 별도 | identity merging 이전의 레코드 정체성 |
| M13 | 하나의 path list의 blank node ID만 변경 | PASS(동치 비교) | RDF 구조 동치 |
| M14 | sequence path p→q를 q→p로 변경 | BLOCK(비동치 비교) | ERA에서 발견한 비교기 위험 |
| M15 | 조회 대상의 type과 predicate 삭제 | BLOCK(대상 manifest) | vacuous pass 방지 |
| M16 | 최신 schema로 자동 교체, ingest의 버전 기록 누락 | BLOCK | 재현 불가능 |
| M17 | 단위·고아·카디널리티 오류 동시 주입 | 세 rule 검출 요구 | abort-on-first의 불완전 보고 방지 |
| M18 | 아직 영어 번역 없음, 선택 번역 정책 | PASS | 정상 optional data |
| M19 | 증거는 실제로 조건 A만 지원, claim은 전체 조건으로 확정 | 구조는 PASS 가능; evidence 승격은 사람 판정 BLOCK | SciFact-Open partial support |
| M20 | qrel 미판정 ↔ 독립적으로 nonrelevant 판정 | 두 상태 모두 보존, 임의 전환 BLOCK | MIRACL qrels, 독립 판정 provenance |

근거 URL: https://www.w3.org/TR/shacl/#core-components ; https://www.w3.org/TR/shacl/#validation-report ; https://www.w3.org/TR/shacl/#property-paths ; https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/owl2-syntax/ ; https://github.com/qudt/qudt-public-repo ; https://github.com/oeg-upm/ERA-SHACL-Benchmark/ ; https://aclanthology.org/2022.findings-emnlp.347/ ; https://github.com/project-miracl/miracl . 모든 M 사례의 실제 validator 결과는 not found(이번에는 실행하지 않았다).

### 7.3 데이터뿐 아니라 shape 및 비교기도 돌연변이 대상으로 삼는다

[제안] 정상 fixture는 고정하고 고의로 약화된 shape가 기존 불량을 놓치면 시험 harness가 그 변경을 검출해야 한다. 반대로 정상 optional data를 의도적으로 과도하게 차단하는 shape도 시험 harness에서 검출해야 한다.

| 잘못된 후보 변이 | 기존 test에서 예상 실패 |
|---|---|
| sh:minCount 삭제 | M04/M10 등 필수 링크 결손 검출 실패 |
| sh:maxCount 1 → 2 | M06 누락 |
| datatype 삭제 | M03 누락 |
| unit의 허용 목록을 모든 IRI로 변경 | M01 누락 |
| sh:targetClass 변경/제거 | M15 또는 coverage 감소 |
| optional note에 minCount 1 추가 | M08 false block |
| 모든 미해결 주장에 evidence 필수 | M09 false block |
| 보고서 path를 문자열/blank ID로만 비교 | M13 또는 M14 실패 |
| 오류를 empty report로 바꿈 | 오류 fixture의 false accept |
| abort-on-first로 변경 | M17의 일부 rule 누락 |

mutation score를 다음으로 정의한다.

$$MS=\frac{N_{killed}}{N_{nonEquivalent}}.$$

$N_{nonEquivalent}$는 정답에 실제 영향을 주는 것으로 독립 판정한 변이 수, $N_{killed}$는 테스트가 그 변이로 발생한 차이를 검출한 개수. 둘 다 mutant 개수이고 MS는 무차원이다. 의미상 동치 변이·판정 불능·실행 실패 수는 따로 기록한다. 이는 본 프로젝트용 제안 metric이며 외부 SHACL 엔진의 측정된 점수가 아니다. 도구 근거: https://github.com/HypothesisWorks/hypothesis ; https://www.w3.org/TR/shacl/#core-components ; https://github.com/oeg-upm/ERA-SHACL-Benchmark/blob/main/analysis/earl_tests_report.py .

### 7.4 실행 및 기각 규칙

[제안] 승인 후보 engine/version/backend/mode별로 다음을 실시한다. 최초에는 pySHACL과 Jena를 후보로 비교하되, 같은 오류를 공유할 수 있으므로 엔진 간 일치만을 gold로 삼지 않는다. 엔진이 아닌 독립 판정 표, 원본 data, canonicalized path AST를 기준으로 검증한다.

~~~python
# 의사 코드: adapter, report_normalizer, fixture loader는 구현할 대상
for case in locked_cases:
    assert case.gold_reviewed
    result = adapter.run(
        data=case.data, shapes=case.shapes,
        ontology=case.ontology, regime=case.regime
    )
    save_raw_report(case.id, result)
    if result.status != "completed":
        record_execution_error(case.id, result.status)
        reject_candidate(case.id)
        continue
    observed = normalize_violation_keys(result.report)
    assert observed == case.expected_keys
    assert result.conforms == case.expected_conforms
    assert case.expected_targets <= result.checked_targets
    assert (not result.publish_allowed) == case.expected_block
~~~

여기서 checked_targets는 표준 SHACL 결과 보고서만으로 항상 모든 검사 대상을 증명할 수 없으므로 manifest와 별도의 target coverage 계측이 필요하다. 출처: https://www.w3.org/TR/shacl/#targets ; https://www.w3.org/TR/shacl/#validation-report . pySHACL API의 실제 반환·오류 동작은 https://github.com/RDFLib/pySHACL 에 따라 adapter가 처리한다.

기각 계약: 필수 규칙에서 FN>0, 정상 선택 데이터 차단 1건 이상, 보고 key의 FP>0, 필수 case 미실행/오류, 비교기 path 반례 실패, 알 수 없는 schema/regime, 승인한 자원 한도 위반 중 하나라도 있으면 그 엔진·설정·shape 조합은 채택하지 않는다. 이는 사용자 요구를 엄밀하게 표현한 **초기 합격 기준 제안**이지 공개 연구에서 얻은 보편적인 산업 합격률이 아니다. 필수 gold에서 P/R=1이어도 전체 운영 분포에서 오류율 0을 증명하는 것은 아니다.

## 8. 실제 확보 순서, 반입 비용과 조사 제한

[제안] 1차는 W3C 원본 시험, ERA의 소형 사례 및 결과 비교기, ROBOT의 ontology release 검사, QUDT 고정 단위 사전을 대상으로 한다. 단, ERA 등 라이선스 미확인 자산은 반입 정책에 따라 링크 및 비교 설계만 먼저 확보한다. 2차는 명시 CC BY 3.0의 Trav-SHACL 재현 데이터와 Re-SHACL 공개 데이터의 라이선스 확인 후 작은 입력부터 실행한다. 3차는 2026 수정 shape 자산 및 rudof harness로 확대한다. 검색·근거 평가는 별도 track으로 MIRACL ko/en 및 SciFact의 공개 annotation을 사용하고, 현장 도메인 gold를 새로 판정한다.

| 미확인 또는 한계 | 현재 상태 |
|---|---|
| 공식 W3C 전체 121개 및 현재 각 엔진 재실행 | not found; 과거 표만 확인 |
| ERA의 코드·원본 데이터 라이선스와 원고 최종 게재 | not found |
| ERA 두 CSV 불일치의 확정 원인 | not found; 원시 보고서와 비교 코드 관찰만 수행 |
| Re-SHACL, QSE 데이터, 2026 수정 데이터의 명시 라이선스 | not found |
| SciFact-Open 별도 code/data 라이선스 | not found |
| 모든 패키지의 정확한 설치 크기, 현재 운영 하드웨어에서 측정 시간 | not found |
| 실제 도서관의 독립 한영 cross-lingual, 과거 용어, 조건부 주장, 결정 버전, 잘못된 단위의 공동 gold | not found |
| 이번 연구에서 pySHACL/OWL-RL 실실행 | not found; 작성 환경에서 패키지가 설치되어 있지 않음을 확인했으며 설치 및 대규모 시험을 수행하지 않음 |
| 전체 production graph 검증 P/R 및 SLA | not found; 별도 사전등록 실행 필요 |

직접 읽은 원본은 규범 웹 문서와 공개 저장소의 README/라이선스/코드·CSV·Turtle, 데이터 공개 메타데이터, 학술 초록 및 기존 보고서에서 확인된 성능 실험을 포함한다. 일부 웹 페이지의 open 요청은 cache miss, Zenodo는 timeout/429를 반환했으므로 공개 검색 결과에 나타난 게시 메타데이터를 활용했고, 미확인 라이선스를 채우지 않았다. 이번에 독립적으로 재집계한 결과는 ERA CSV이고, 실제 validator를 실행했다거나 수정판의 모든 오류를 검증했다고 주장하지 않는다.

## 9. 최종 권고 ↔ 출처 대응: 이 시각으로 우리 사례에서 바뀌는 것

| 우리 사례에서 바뀌는 것 | 직접 근거 URL |
|---|---|
| 규범 시험 원본과 자체 mutation을 별도 관리하고 공식 적합성 주장과 구분 | https://www.w3.org/TR/shacl/ ; https://w3c.github.io/data-shapes/data-shapes-test-suite/ ; https://www.w3.org/copyright/test-suites-licenses/ |
| TBox/RBox 논리 시험·ABox raw/semantic gate를 구분하고 ingest 스키마 버전 고정 | https://www.w3.org/TR/owl2-test/ ; https://www.w3.org/TR/owl2-syntax/ ; https://robot.obolibrary.org/reason ; https://www.w3.org/TR/shacl/#shacl-rdfs |
| ERA의 실제 오류 시험을 추가하고 validator뿐 아니라 report 비교기 자체도 시험 | https://github.com/oeg-upm/ERA-SHACL-Benchmark/blob/main/results/tests_report.csv ; https://github.com/oeg-upm/ERA-SHACL-Benchmark/blob/main/analysis/earl_tests_report.py ; https://github.com/oeg-upm/ERA-SHACL-Benchmark/blob/main/results/pyshacl/reports/core/path/path-sequence-era-001-report.ttl |
| 단위 사전의 버전과 폐기/변경 이력을 고정, 잘못된 단위와 올바른 대체 단위를 쌍으로 시험 | https://github.com/qudt/qudt-public-repo ; https://github.com/qudt/qudt-public-repo/discussions/315 |
| 추론 모드별 오류·팽창비·시간을 독립 gold와 함께 측정, 작은 시험으로 SLA 추정 금지 | https://zenodo.org/records/12806052 ; https://www.vldb.org/pvldb/vol17/p3589-acosta.pdf ; https://data.uni-hannover.de/en/dataset/trav-shacl-benchmarks-experimental-settings-and-evaluation |
| 자동 추출 shape는 candidate에 한정, 구문 수정판도 회귀 시험 후 반입 | https://zenodo.org/records/7598613 ; https://zenodo.org/records/20728918 ; https://github.com/dkw-aau/qse |
| pySHACL·Jena 등의 exact version/backend/지원 기능 고정, 공개 issue를 회귀 사례로 등록 | https://github.com/RDFLib/pySHACL ; https://github.com/RDFLib/pySHACL/issues ; https://jena.apache.org/documentation/shacl/index.html ; https://github.com/rudof-project/rudof-shacl-benchmarks |
| 한국어/영어 query–document 평가를 MIRACL로 시작하되 교차 언어·과거 버전 gold 직접 제작 | https://aclanthology.org/2023.tacl-1.63/ ; https://github.com/project-miracl/miracl |
| claim–evidence 방향·span·조건 범위 및 미판정 구분, 사람 독립 판단 | https://aclanthology.org/2020.emnlp-main.609/ ; https://aclanthology.org/2022.findings-emnlp.347/ ; https://aclanthology.org/2021.sdp-1.16/ |
| 누락 위반 또는 정상 optional 차단 시 기각, validator 및 shape/report comparator 변이 시험 | https://www.w3.org/TR/shacl/#core-components ; https://www.w3.org/TR/shacl/#validation-report ; https://github.com/HypothesisWorks/hypothesis |
