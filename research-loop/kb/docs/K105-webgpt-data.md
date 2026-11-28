---
id: K105-webgpt-data
question_id: K105
domain: knowledge-retrieval
source: webgpt-data
title: 옛 용어의 단방향 검색 확장이 정밀도에 미치는 영향
origin: platform_all/factory_automation_mvp_web/tools/claude-dev/v321-decisions/DECISIONS.md — 한쪽 방향 동의어 표의 허용 표기 제외 결정
---
# K105 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# K105 보완 연구 — 기술 문서의 비대칭 동의어 확장을 검증할 수 있는 재사용 자료

- 조사 기준일: 2026-11-29.
- 범위: 공개 데이터, 독립 관련성 판정, 경쟁 과제, 재현 패키지, 오픈소스 평가 도구에 한정한다. 검색 알고리즘의 일반론을 다시 조사하지 않는다.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/K105/webgpt.md (master, 읽은 blob SHA f36b86ebd7b1365cc44d442a0dd183aa7c8b2a70). 이미 다룬 TREC Genomics/HGNC, UQV100, BMQExpander, NFCorpus, SciFact 원판, UMLS, SKOS, SNOMED CT, MeSH 및 Elastic 설명은 원칙적으로 재사용만 하고 중복 서술하지 않는다. 아래에서는 추가 자원을 우선한다.
- 방법: GitHub 플러그인으로 선행 파일을 읽고 일반 웹 검색으로 저자/기관 자료, 데이터 카드, 저장소 README 및 라이선스 설명을 대조했다. 딥리서치 미사용. 전체 코퍼스를 실행 환경으로 다운로드할 수 없었고 일부 자료는 XML/접근 제한 또는 오래된 링크로 열리지 않았다. 다운로드 가능하다는 제공자 설명과 실제 다운로드 성공은 구별한다. 체계적 문헌고찰은 아니다.
- 표기: [확립]은 특정 공개 자료의 문서화된 사실/실험 관측 또는 수학적 정의, [관행]은 벤치마크·도구가 채택한 방법, [논쟁/미검증]은 전이 및 인과적 해석의 불확실성, [제안]은 내부 검증 계약이다. not found는 이번 조사에서 확인하지 못했다는 뜻이며 부존재 증명이 아니다.
- 가정: 연구 도서관은 한영 보고서, 원출처, 용어 사전, 시점이 있는 결정 그래프를 가진다. 내부 원문과 독립 판정은 제공되지 않았다. 문서·질의·근거의 버전 ID와 사전 스냅샷을 고정할 수 있다고 가정한다. 논문에서 보고한 수치와 본 보고서가 새로 제안하는 기준을 혼동하지 않는다.

## 0. 핵심 결론: 한 개의 완성형 벤치마크 대신 네 종류의 독립 정답을 결합

**판정: 검증 후보로 채택, 효과는 미검증.** 기존 자료 중 TREC-COVID는 실제 명칭 변경과 전문가 문서 판정이 만나는 가장 유력한 추가 자료다. WHO는 임시 바이러스 이름과 정식 이름을 분명히 구분하며 바이러스와 질병은 서로 다른 개체임을 명시한다. NIST는 시간대별 문서 집합 및 판정을 제공한다. 그러나 기존 판정은 정보 요구(topic)에 대한 것이지 새로 만든 구/현행 질의별 별도 판정이 아니다. 방향 자체의 개선을 주장하려면 표현 쌍의 의도 동일성 및 신규 회수 문서를 독립적으로 재판정해야 한다.
근거: https://www.who.int/emergencies/diseases/novel-coronavirus-2019/technical-guidance/naming-the-coronavirus-disease-%28COVID-2019%29-and-the-virus-that-causes-it ; https://ir.nist.gov/trec-covid/data.html ; https://ir.nist.gov/trec-covid/about.html

| 필요한 정답 | 우선 사용할 추가 자원 | 입증 가능 | 그 자원만으로 입증 불가 |
|---|---|---|---|
| 용어·시점·대체 관계 | EDAM 버전 파일, NASA Thesaurus, WHO 명칭 변경 | 관계 유형, 변경 사례, 공식 표기 | 검색 정밀도·재현율 |
| 질의–문서 | TREC-COVID Complete, bioCADDIE, MIRACL, CLEF-IP, TechQA | 판정 문서의 회수·순위, 특정 과제의 적합성 | 내부 기술 질문 및 구/현행 방향별 보편적 효과 |
| 질의 표현의 동치 | Penha 외 질의 변형, SDU SciAD, ReQue | 변형의 의미 보존/약어 판별, 특정 랭커에서 개선된 변형 | 모두가 역사적 명칭 동치라는 주장 |
| 주장–근거 | SciFact-Open, CLEF-IP claim-to-passage 보조 자료 | 근거 회수, 지지·반박/구간 평가 또는 특허 관련 구절 | 내부 조건·결정 상태·시간적 효력의 자동 진실 판정 |

표의 자원 출처: https://edamontology.org/ ; https://www.sti.nasa.gov/nasa-thesaurus/ ; https://ir.nist.gov/trec-covid/data.html ; https://doi.org/10.1093/database/bax061 ; https://aclanthology.org/2023.tacl-1.63/ ; https://www.ifs.tuwien.ac.at/~clef-ip/ ; https://aclanthology.org/2020.acl-main.117/ ; https://github.com/Guzpenha/query_variation_generators ; https://github.com/amirveyseh/AAAI-21-SDU-shared-task-2-AD ; https://github.com/hosseinfani/ReQue ; https://aclanthology.org/2022.findings-emnlp.347/

요청 조건을 모두 만족하는 공개 자료, 즉 한영 제조/물류/물리 기술문서에 대해 같은 의도의 구용어–정식용어 질의 쌍, 방향별 독립 문서 정답, 조건부 규칙 및 결정 버전, 독립 주장–근거 판정까지 한꺼번에 제공하는 자원: **not found**. 이미 구축한 내부 사전으로 자동 생성한 관련성 레이블을 독립 정답으로 사용할 수 없다는 것이 이 관점의 핵심이다.

## 1. (a) 공개 자료에서 관측할 단위와 의사결정 시점

[제안] 기존 보고서의 개념/표기 분리를 유지하되, 공개 데이터 실험의 조인 키를 우선 정의한다.

| 테이블 | 기본 키/필수 필드 | 데이터 출처/레이블 작성자 |
|---|---|---|
| term_history | concept_id, term_id, language, spelling, role, valid_from, valid_to, source_release, relation, target_id | 공식 용어 사전 및 릴리스 변경 기록 |
| needs | need_id, intent, domain, temporal_mode, as_of, source_topic_id | 공개 topic/narrative, 내부 평가자가 동등성 검토 |
| queries | query_id, need_id, direction, language, surface, pair_id, equivalence_status | 원 질의·구/현행 변형; 별도 표현 평가자 |
| qrels | query_id 또는 need_id, doc_id, version_id, relevance, assessor_id, adjudication | 공개 독립 판정 및 새 독립 평가 |
| claims | claim_id, claim_version, scope, condition, status, as_of | 연구 원문에서 추출, 결정 상태는 원장과 연결 |
| evidence_qrels | claim_id/version, doc_id/version, span, polarity, condition_match, assessor_id | 원문 확인 평가자 |
| runs | run_id, corpus_hash, dictionary_hash, query_id, arm, doc_id, rank, score | 검색 실행기; 판정 레이블은 랭킹 입력 금지 |

이는 내부 제안이다. 외부의 실재하는 스키마 예: TREC-COVID의 topic/cord-id/judgment, MIRACL의 qid/docid/relevance, SciFact-Open의 claim id/문헌 id/근거 출처 및 문장. https://ir.nist.gov/trec-covid/data.html ; https://huggingface.co/datasets/miracl/miracl ; https://github.com/dwadden/scifact-open/blob/main/doc/data.md

방향 d=O→C 또는 C→O는 구표기 O를 입력하여 정식 C를 검색 후보에 추가하는 것, 또는 그 역이다. 관측 단위는 한 정보 요구의 두 표현에 대한 동일한 문서 집합·순위 결과와 독립 판단이다. 실제 사용 시점 T에서 입력으로 허용되는 것은 원질의, 도메인·언어·역사/현행 모드, 당시 승인된 사전 및 접근 가능한 문서 버전, 그 문서 집합의 통계뿐이다. 미래 사전, 보류 qrels, 확장 후 채택 결과를 넣으면 안 된다. 연구용 회고 검색과 당시의 정보만으로 수행하는 재현은 별개다. 시간에 따라 문서 식별자와 판단이 바뀌는 실제 사례: https://ir.nist.gov/trec-covid/data.html

[제안] 동일 정보 요구라는 판단 자체도 정답으로 저장한다. 예를 들어 "SARS-CoV-2의 단백질 구조"를 "COVID-19의 단백질 구조"로 고치면 바이러스와 질환이라는 대상이 뒤섞인다. 이런 변형을 똑같은 qrels에 무조건 붙이면 안 된다. WHO가 두 명칭의 대상과 공식 발표일을 구분한다. https://www.who.int/emergencies/diseases/novel-coronavirus-2019/technical-guidance/naming-the-coronavirus-disease-%28COVID-2019%29-and-the-virus-that-causes-it

## 2. (b) 용어의 방향, 폐기 및 약어를 검증할 원자료

### 2.1 EDAM: 실제 버전 파일과 폐기 관계 — 기술 온톨로지에 가장 가까운 신규 자료

[확립] Jon Ison, Matúš Kalaš, Inge Jonassen 외 (2013), Bioinformatics 29(10), 1325–1332, EDAM: an ontology of bioinformatics operations, types of data and identifiers, topics and formats. DOI https://doi.org/10.1093/bioinformatics/btt113 ; 원문 https://academic.oup.com/bioinformatics/article/29/10/1325/255660

- 내용 및 규모: 과학 데이터 처리의 주제, 연산, 데이터, 형식을 표현한다. EBI OLS의 1.25-20260626T1230Z 표시는 클래스 3,539개, 속성 75개다. 클래스 수는 용어 문자열 수나 실제 이름 변경 쌍 수가 아니다. https://www.ebi.ac.uk/ols4/ontologies/edam
- 획득: https://github.com/edamontology/edamontology/releases 의 고정 릴리스 OWL을 두 개 이상 저장한다. 전체 변경 이력 https://github.com/edamontology/edamontology/blob/main/changelog.md ; 공식 안내 https://edamontology.org/
- 라이선스: CC BY-SA 4.0. 파생 사전의 배포 시 저작자 표시 및 동일조건변경허락을 검토한다. https://edamontologydocs.readthedocs.io/en/latest/license.html
- [확립] 데이터 작성 규칙에서 확실한 대체는 replacedBy, 불확실한 제안은 consider로 구분하고, 폐기된 클래스의 정의는 남기되 많은 기존 주석·동의어는 제거 또는 다른 적합한 개념으로 옮기도록 한다. 그래서 최신 파일 한 장만으로 예전 표기를 복원하려 하면 잃어버릴 수 있다. https://edamontologydocs.readthedocs.io/en/latest/developers_guide.html
- 문서화된 결함·변화: 변경 로그 1.19에는 28개 개념 폐기(데이터 1, 연산 27), 계층/관계 변경 71개가 기록된다. 1.13의 수정 기록은 폐기 개념마다 대안을 넣고 활성 개념을 향하도록 정비한 사실을 기록한다. 이는 검색 실패 수가 아니다. https://github.com/edamontology/edamontology/blob/main/changelog.md
- 검증 가능: 릴리스 차분이 동일 ID의 이름 변경과 폐기 ID의 대체를 구별하는지, 대체 후보만 있는 개념을 자동 동의어로 처리하지 않는지, 오래된 이름이 최신 파일에서 빠져도 원래 릴리스를 복원할 수 있는지.
- 검증 불가: EDAM에서 제공한 mapping이 실제 질의 문맥에서 언제나 의미 동치인지 및 문서 회수 효과. 구/현행 paired query qrels: not found. 다운로드 바이트 크기 및 폐기 관계 총수의 독립 검산: not found.

[제안] 두 릴리스 v0, v1을 비교하여 old(c,v0)≠preferred(c,v1)인 동일 개념 쌍과 다른 c'로 연결된 폐기 쌍을 서로 다른 테스트 집합으로 만든다. 정확 동의어, 좁은/넓은 동의어를 구분하는 EDAM의 문서에 맞추되 의미가 달라질 수 있는 이전 표기는 필히 사람 검토를 거친다. https://github.com/edamontology/edamontologyDocs/blob/main/technical_details.rst

### 2.2 NASA Thesaurus: 생의학 편중을 줄이는 엔지니어링 용어 자료

[확립] NASA STI Program, NASA Thesaurus(기관 인용 양식은 2012 data file). 공학·물리·항공우주 및 인접 분야의 승인된 색인용 표기와 USE 참조를 제공한다. 제공기관 표기상 주제어 18,400개 초과, 정의 4,300개, USE 교차 참조 4,500개 초과다. 공식 다운로드는 SKOS 약 66 MB, OWL 약 103 MB, ZThes 약 66 MB, CSV/Text 약 32 MB로 안내한다. CSV에는 정의·scope note가 포함되지 않는다고 명시한다. https://www.sti.nasa.gov/nasa-thesaurus/

- 접근: 위 페이지의 데이터 파일 및 PDF 목록. NTRS 공개 메타데이터는 기관 OpenAPI 안내 https://sti.nasa.gov/harvesting-data-from-ntrs/ 에서 획득할 수 있다.
- 권리: NASA 일반 이용 조건은 미국 정부 저작물의 미국 내 저작권 비보호 원칙, 제3자 권리 예외, NASA 출처 인정 및 보증 배제를 명시한다. Thesaurus 개별 배포본의 독립 SPDX 라이선스: not found. 무조건 전부 퍼블릭 도메인이라고 선언하지 않는다. https://sti.nasa.gov/disclaimers/
- 적용: USE 링크에서 비선호어→선호어를 추출하는 테스트 및 인접 물리 개념의 혼동 사례를 작성. USE 참조 자체는 시간적 폐기, 논리적 동치, 문서 qrel을 의미하지 않으므로 역방향 자동 허용 여부는 별도 시험.
- 알려진 한계: CSV의 정의 누락, PDF 갱신일 2012년이라는 점, 자동 조회 가능한 공개 NTRS 레코드와 별도로 독립 관련성 판단이 필요함. 시간별 파일의 완전한 이력, paired qrels 및 방향별 P/R 보고: not found. https://www.sti.nasa.gov/nasa-thesaurus/

### 2.3 SciAD와 수정본: 약어 의미 판별을 별도로 시험

Amir Pouran Ben Veyseh, Franck Dernoncourt, Quan Hung Tran, Thien Huu Nguyen (2020), COLING, 3285–3301, What Does This Acronym Mean? Introducing a New Dataset for Acronym Identification and Disambiguation. https://aclanthology.org/2020.coling-main.292/

| 자원 | 크기·형식 및 획득 | 접근·라이선스 | 무엇을 검증하는가 |
|---|---|---|---|
| SciAI | 원 논문 17,506 문장, short/long-form BIO 주석. https://github.com/amirveyseh/AAAI-21-SDU-shared-task-1-AI | 해당 과제의 LICENSE/README 확인; AD의 조건을 무조건 전용하지 않음 | 문서에서 약어/정의 구간 찾기 |
| SciAD / SDU@AAAI 2021 task 2 | 원 논문 62,441 표본(문장·약어 위치·정답 확장), 후보 사전 diction.json, train/dev JSON, scorer. https://github.com/amirveyseh/AAAI-21-SDU-shared-task-2-AD | 데이터 CC BY-NC-SA 4.0, 기준 모델·평가 코드 MIT로 명시 | 문맥에 따른 후보 의미 선택 |
| SciAD-dedupe / AuxAI / AuxAD | https://github.com/PrimerAI/sdu-data ; 원자료에서 충돌 중복을 처리한 수정판과 원격감독 자료. 정확한 각 파일 행수 및 별도 라이선스 확인: not found | 공개 저장소, 명시적 재배포 허가는 이번에 확인 못함. 원 자료 권리도 준수 | 중복/충돌이 없는 조건과 원격감독 자료의 영향 분리 |
| SDU@AAAI 2022 task 2 | 영어 과학/법, 불어, 스페인어; 사전 및 train/dev. 분할 간 약어가 겹치지 않도록 한다고 명시. https://github.com/amirveyseh/AAAI-22-SDU-shared-task-2-AD | 저장소 MIT 표시. 데이터별 재배포 조건·정확 행수는 not found | 보지 못한 약어의 일반화 시험 설계 |

[확립: 알려진 결함] Nicholas Egan, John Bohannon (2021), SDU@AAAI 워크숍, Primer AI's Systems for Acronym Identification and Disambiguation은 SciAD에서 중복 충돌을 발견했고 이를 줄인 SciAD-dedupe를 공개했다. https://arxiv.org/abs/2012.08013 ; https://github.com/PrimerAI/sdu-data

[논쟁/미검증] 긴 과학 문장에서 의미를 판별한 정확도를 짧은 한영 제조 질의의 정확도로 옮길 수 없다. 약어 위치와 정답 후보를 이미 제공한 과제의 결과는 원 질의에서 후보를 탐색하는 작업의 결과도 아니다. 방향별 문서 검색 qrels 및 한국어 약어의 동일한 데이터: not found. [제안] 동일 약어/동일 문장을 학습·시험에 동시에 두지 않는 그룹 분할, 정의 문장을 제거한 축약 질의, 사전에 없는 뜻(unknown)을 포함한 평가를 추가한다. 근거: https://github.com/amirveyseh/AAAI-22-SDU-shared-task-2-AD ; https://arxiv.org/abs/2012.08013

### 2.4 방향 결정의 데이터 기반 점수

[제안] 한 방향의 용어 추가에서 발생하는 독립 판정 이득/손해를 직접 센다. B(q)는 무확장 검색 결과, X_d(q)는 방향 d의 확장 결과(동일 top-k), J(q)는 판정된 문서 집합, G(q)⊆J(q)는 관련 문서 집합이다.

$$
H_d(q)=|(X_d(q)\setminus B(q))\cap G(q)|,\quad
F_d(q)=|(X_d(q)\setminus B(q))\cap(J(q)\setminus G(q))|,
$$
$$
M_d(q)=|(B(q)\setminus X_d(q))\cap G(q)|,\qquad
U_d(q)=|(X_d(q)\setminus B(q))\setminus J(q)|.
$$

H=새로 들어온 관련 문서, F=새로 들어온 비관련 문서, M=기존 관련 문서가 밀려난 수, U=새로 들어왔지만 판정하지 않은 문서 수, 모두 건. 실제 이득은 H만이 아니라 H−M이며 U를 비관련 정답으로 바꾸지 않는다. 추가된 판정 문서의 정밀도 h=H/(H+F)는 분모가 0이면 NA. 정책 점수의 한 후보:

$$
g_d(q) = \alpha_d H_d-\beta_d F_d-\gamma_d M_d-\eta_d U_d.
$$

각 가중치는 판정 문서 한 건당 비용/효용(같은 단위, 예: 내부 평가점/건), g는 평가점이다. 미판정 문서의 패널티는 불확실성 비용이지 거짓이라고 단정한 비용이 아니다. α,β,γ,η의 실측 또는 보편적 권장 범위: not found. 비교 전에 결정해야 한다. 기존 qrels를 쓰는 풀링의 선례와 한계: https://ir.nist.gov/trec-covid/data.html ; https://doi.org/10.1093/database/bax061

약어의 자동 확장 안전성을 별도 측정한다. A_i=1이면 자동 확장, Y_i=1이면 의미/범위 보존 성공(독립 판단), N=판정된 약어 사례 수, 모두 개수 또는 이진값이다.

$$
Coverage=\frac{\sum_i A_i}{N},\quad
Risk=\frac{\sum_i A_i(1-Y_i)}{\sum_i A_i}.
$$

둘 다 무차원 비율이다. 자동 확장이 한 건도 없으면 Risk는 NA이며 0이 아니다. 약어 원문에 대한 의미 레이블의 선례: https://aclanthology.org/2020.coling-main.292/ . 내부 권고: coverage-risk 곡선을 방향별로 보고하고 문서 P/R과 혼합하지 않는다.

## 3. (c,d) 독립 문서 판정이 있는 공개 자료·경쟁 과제

### 3.1 TREC-COVID Complete — 공식 명칭 변경에 대한 가장 직접적인 후보

[확립] Kirk Roberts, Tasmeer Alam, Steven Bedrick, Dina Demner-Fushman, Kyle Lo, Ian Soboroff, Ellen Voorhees, Lucy Lu Wang, William R. Hersh (2021), Journal of Biomedical Informatics 121, 103865. DOI https://doi.org/10.1016/j.jbi.2021.103865 ; 기관 https://www.nist.gov/publications/searching-answers-pandemic-overview-trec-covid ; 저자·주제 자료 https://pubmed.ncbi.nlm.nih.gov/34245913/

- 경쟁: 2020년 4~7월 다섯 라운드, 92팀, 556 제출, 30개 주제로 시작해 최종 50 주제. 논문은 전체 판정 규모 69,318건을 기술한다. 수치의 대상은 대회/논문 집계이며 아래 BEIR 재포장 행수와 동일하다고 간주하지 않는다. https://www.sciencedirect.com/science/article/pii/S1532046421001945
- 원본: NIST Complete는 2020-07-16 CORD-19 릴리스, 50개 주제, 누적 판정(변경된 문헌 ID 조정 및 일부 재판정 포함). 주제·판정·라운드 정보는 https://ir.nist.gov/trec-covid/data.html 에서 다운로드 링크 제공. XML 주제 원본은 현재 웹 열기 도구로 파싱되지 않았다. 기관이 명시한 qrels 형식은 topic-id, iteration, cord-id, grade. grade 0=무관, 1=부분 관련, 2=완전 관련.
- 실용적 파생본: BEIR의 trec-covid는 171,332 문헌 레코드, 50 질의, 66,336 판정 행. https://huggingface.co/datasets/irds/beir_trec-covid ; https://github.com/beir-cellar/beir/blob/main/README.md ; 로더 https://ir-datasets.com/beir.html . BEIR 자료 카드가 corpus/queries 약 111 MB라고 표시한다. https://huggingface.co/datasets/BeIR/trec-covid . 이는 원본 전체 PDF/JSON 용량이 아니다.
- 원본 문헌 라이선스: CORD-19는 공개 접근 가능하나 개별 논문 및 원본 데이터 이용조건이 다르므로 메타데이터의 권리 항목을 확인해야 한다. https://registry.opendata.aws/cord-19/ ; https://pages.semanticscholar.org/coronavirus-research ; https://zenodo.org/records/3813567 (예전 릴리스의 이용조건 설명). BEIR 카드의 CC BY-SA 4.0 표시는 개별 기사 권리를 대체하지 않는다. NIST qrels의 별도 SPDX 표기: not found. 경쟁 사이트 Kaggle Round 3 데이터는 약 12.73 GB로 표시하고 경쟁 규칙 동의가 필요하다. 최종 Complete와 혼합하지 않는다. https://www.kaggle.com/competitions/trec-covid-information-retrieval/data?select=qrels.csv
- 독립 판정: 전문 지식을 갖춘 NLM/OHSU/UTHealth 등의 평가자가 제출 시스템의 풀에서 문서를 평가했다. https://ir.nist.gov/trec-covid/about.html
- 알려진 결함: NIST는 초기 누적 qrels가 항상 최신 재판정을 반영하지 않았다고 명시하며, 문헌 ID와 콘텐츠 변경·재판정이 발생했다. 과거 라운드 qrels로 학습하고 중복 주제의 이후 누적 qrels로 시험하면 누수다. 대회 당시 residual 평가와 Complete 점수를 직접 비교할 수 없다. 미판정 문헌의 관련성은 알 수 없다. https://ir.nist.gov/trec-covid/data.html
- 검증 가능: 시간 고정 코퍼스에서 정확 동치 별칭과 넓은 범주 표현의 차이, 문서 회수율 및 순위, 최신 용어 검색 시 과거 문헌 누락 여부.
- 검증 불가: 이 자료는 한영 제조 데이터가 아니다. 질의마다 공식 구/현행 표현을 모두 제출받고 각 표현에 독립 판정한 자료가 아니다. 즉 50개 주제 또는 66,336개 qrels를 50개 방향 쌍 혹은 66,336개의 용어 판단이라고 세어서는 안 된다.

[확립] WHO는 2020-02-11 바이러스 SARS-CoV-2, 질병 COVID-19 명칭이 공식화되었음을 설명하며 이전 바이러스 명칭을 2019 novel coronavirus로 안내한다. NIST 대회 개요에서도 2019-nCoV, 더 일반적인 coronavirus, 바이러스/질병 이름 사용 변화가 논의된다. https://www.who.int/emergencies/diseases/novel-coronavirus-2019/technical-guidance/naming-the-coronavirus-disease-%28COVID-2019%29-and-the-virus-that-causes-it ; https://doi.org/10.1016/j.jbi.2021.103865

### 3.2 실제 쌍 후보: 원 topic을 고정하고 공식 명칭만 바꾸기

다음은 원 데이터의 주제에 근거해 새로 작성한 질의이다(원문 전체를 인용한 것이 아니다). 원 qrels는 독립적이나 아래 새 표현의 동치 판정 및 독립 재판정은 아직 없다. 원 주제 참고: https://pmc.ncbi.nlm.nih.gov/articles/PMC8264272/ ; https://huggingface.co/datasets/BeIR/trec-covid/viewer/queries/queries ; NIST 원본 https://ir.nist.gov/trec-covid/data.html

| 역할 | topic | 구표기 질의 (제안) | 현행표기 질의 (제안) | 주요 위험 |
|---|---:|---|---|---|
| 개발/스모크 | 36 | 2019-nCoV spike protein structure | SARS-CoV-2 spike protein structure | 같은 개체라도 단백질 구조라는 제약을 유지 |
| 보류 주제 | 3 | immunity in people infected with 2019-nCoV and cross protection | immunity in people infected with SARS-CoV-2 and cross protection | 사람 감염 및 교차 보호 질문 유지 |
| 보류 도전 사례 | 5 | drugs active against SARS-CoV or 2019-nCoV in animal studies | drugs active against SARS-CoV or SARS-CoV-2 in animal studies | SARS-CoV와 SARS-CoV-2를 섞지 말 것; 동물 연구 보존 |

동일한 topic에서 old/canonical 변형 두 개는 독립 관측 두 개가 아니다. 주제 3, 5는 36과 정보 요구는 다르지만 동일 바이러스 개념을 공유하므로 개념 미관측 검증은 아니다. EDAM에서 별도 폐기/개념군, TechQA의 다른 용어군으로 외부 보류 실험을 추가해야 한다. 한국어 질의를 영어로 번역해 붙이는 경우 역시 새 쌍으로 독립 검토한다. WHO가 구별하는 질환명 COVID-19와 상위어 coronavirus를 단순 동의어로 인정하는 정책은 시험용 오염 대조군으로만 쓴다.

### 3.3 bioCADDIE 2016: 조건을 만족하는 데이터셋을 찾아야 하는 검색

Trevor Cohen, Kirk Roberts, Anupama E. Gururaj, Xiaoling Chen, Saeid Pournejati, George Alter, William R. Hersh, Dina Demner-Fushman, Lucila Ohno-Machado, Hua Xu (2017), Database, bax061. https://doi.org/10.1093/database/bax061 ; https://pubmed.ncbi.nlm.nih.gov/29220453/ . Kirk Roberts 외 (2017), Database, bax068 (대회 개요). https://doi.org/10.1093/database/bax068

[확립] 원 대회 코퍼스는 20 저장소의 데이터셋 메타데이터 794,992건(XML/JSON)이며 15개 시험 질의에 대해 20,184개 문서-질의 관련성 판정이 있다. 판정 분포는 완전 관련 812, 부분 관련 3,069, 무관 16,303이다. 초기 판정 풀은 18,417건; 후속 제출에서 추가 판정했다. 판정자는 검색 확장어를 전달받지 않고 직접 관련 개념의 동의어를 고려할 수 있었으며 필요한 경우 메타데이터 밖도 확인했다. 초기 평가자 일치도 unweighted κ=0.67(참고 논문에 기술된 조건). https://academic.oup.com/database/article/doi/10.1093/database/bax061/4085942

- 획득: 논문의 공식 링크 https://biocaddie.org/benchmark-data 및 https://biocaddie.org/biocaddie-2016-dataset-retrieval-challenge . 이번 조사에서는 첫 링크를 열 수 없었다. 전체 원본과 qrels를 실제로 내려받아 체크섬을 확인하는 것: not found. 자료 접근을 완료했다고 주장하지 않는다.
- 보완 재현 자료: Peter Cotroneo (2017), Mendeley Data v1, DOI https://doi.org/10.17632/zd9dxpyybg.1 , https://data.mendeley.com/datasets/zd9dxpyybg/1 . Elsevier의 다섯 제출 run과 사전/처리 설정에 대한 설명. 이 패키지는 전체 원본 코퍼스가 아니고 일부 구현은 별도 Aspire 처리 환경을 전제로 한다. 별도 파일 라이선스·압축 크기: not found.
- 라이선스: bax061 논문은 CC BY 4.0이나 개별 저장소에서 수집된 메타데이터의 일괄 상업 재배포 허가와 전체 판정 파일의 별도 라이선스는 not found. https://academic.oup.com/database/article/doi/10.1093/database/bax061/4085942
- 대회 결과: 10 참가팀, 45 run, 최고 inferred nDCG 0.513, 최고 P@10 0.827. 두 최고값이 같은 시스템인지 및 방향별 결과인지는 여기서 확정하지 않는다. https://academic.oup.com/database/article/doi/10.1093/database/bax068/4237583
- 알려진 한계: 풀 대부분은 참가 제출 전 기준 시스템의 결과로 조성되었고, 나중에 들어온 새 문서의 판정은 제한적인 추가 표본화로 수행했다. 저장소별 필드가 달라 메타데이터의 내용이 충분하지 않을 수 있다. https://doi.org/10.1093/database/bax061 ; https://doi.org/10.1093/database/bax068
- 적용: 조건과 관계까지 만족하는 자료를 완전 관련으로 인정하고 부분 관련을 분리하는 판정 지침이 우리 측 계측 근거 검색과 가깝다. 독립적인 확장 방향별 P/R와 구/정식 쌍은 not found. 전체 파일의 실제 회수 여부를 먼저 검증해야 하므로 TREC-COVID보다 후순위.

[제안] κ의 정의: κ=(p_o−p_e)/(1−p_e), p_o는 관측 일치 비율, p_e는 평가자별 주변 레이블 빈도의 곱으로 계산한 우연 일치 기대 비율, 단위 없음. 이 논문의 0.67을 내부 판정의 예상 일치도로 전용하지 않고 우리 판정자의 κ와 원시 일치행렬을 새로 계산한다. 해당 수치 출처: https://doi.org/10.1093/database/bax061

### 3.4 MIRACL / WSDM 2023 Cup: 한국어 평가가 있는 자원

Xinyu Zhang, Nandan Thakur, Odunayo Ogundepo, Ehsan Kamalloo, David Alfonso-Hermelo, Xiaoguang Li, Qun Liu, Mehdi Rezagholizadeh, Jimmy Lin (2023), Transactions of the ACL, MIRACL: A Multilingual Retrieval Dataset Covering 18 Diverse Languages. https://aclanthology.org/2023.tacl-1.63/

[확립] 논문 전체 집계는 18 언어, 약 78,000개 질의, 726,000개 초과의 원어민 관련성 판단. 하지만 언어별 평가에서는 원어 질의와 같은 언어 위키 문서를 검색하는 단일언어 과제다. 아래 공개 카드의 한국어/영어 train/dev만 따로 표기한다. https://huggingface.co/datasets/miracl/miracl ; https://huggingface.co/datasets/miracl/miracl-corpus

| 언어 | train 질의 | train 판정(양+음성) | dev 질의 | dev 판정 | 위키 문단 | 위키 문서 |
|---|---:|---:|---:|---:|---:|---:|
| 한국어 | 868 | 12,767 | 213 | 3,057 | 1,486,752 | 437,373 |
| 영어 | 2,863 | 29,416 | 799 | 8,350 | 32,893,221 | 5,758,285 |

표의 모든 수치: https://huggingface.co/datasets/miracl/miracl ; https://huggingface.co/datasets/miracl/miracl-corpus

- 획득: https://github.com/project-miracl/miracl (WSDM 2023 Cup 안내) 및 위 두 HF 저장소. topics TSV와 qrels 파일을 직접 고정하고, docid로 문단 연결. 원래 topic/qrel 카드에 로딩 스크립트와 토큰 인자가 제시되어 있으나 최신 datasets 환경에서 스크립트 실행/인증 정책이 달라질 수 있으므로 TSV 직접 취득이 안전한 후보. 본 조사에서는 파일 다운로드 미실행.
- 라이선스: 원 repo 및 두 원 데이터 카드의 표기는 Apache-2.0. Wikipedia 원문/파생 문단의 원래 라이선스와 표시 의무도 별도로 검토한다. 제3자 재포장의 CC BY-SA 표기를 원 qrels 코드 라이선스와 혼동하지 않는다. https://github.com/project-miracl/miracl ; https://huggingface.co/datasets/miracl/miracl ; https://huggingface.co/datasets/miracl/miracl-corpus ; https://huggingface.co/datasets/mteb/MIRACLRetrieval
- 적용: 한국어 토큰화, 한글/영문 혼용 질의, 검색 모델/확장 비교를 보조 검증. 원어민이 평가한 실제 negative passages가 있다는 장점을 활용한다.
- 한계: 위키백과 일반 지식이지 기술 원문/결정 그래프가 아니다. 서로 다른 언어의 동일 질문 짝 및 동일 문서에 대한 교차언어 relevance를 제공한다고 볼 수 없다. 원질의–구용어–현행용어 한국어 쌍 라벨: not found. 영어/한국어 점수를 같은 질의에 대한 방향 효과처럼 빼지 말 것. https://aclanthology.org/2023.tacl-1.63/

### 3.5 TechQA: 실제 산업 IT 기술지원 질문과 기술문서

Vittorio Castelli, Rishav Chakravarti, Saswati Dana 외 (2020), ACL, 1269–1278, The TechQA Dataset. https://aclanthology.org/2020.acl-main.117/ ; https://research.ibm.com/publications/the-techqa-dataset

[확립] 논문은 기술 포럼의 실제 질문에서 채택된 답을 IBM Technote와 연결한 QA 자료와 2019-04-04 기준 801,998 Technotes의 보조 코퍼스를 발표했다. 질문/답 쌍은 train 600, dev 310, evaluation 490이다. 이 숫자는 문서 쌍의 완전 relevance 판단 수가 아니다.

- 획득: https://github.com/IBM/techqa 의 안내를 따라 train/dev 데이터와 기술문서 압축본을 얻는다. 작성자 README에서 기존 리더보드 종료를 명시한다. 최종 evaluation 정답 공개 여부, 파일 바이트 크기, 현재 모든 링크의 실제 다운로드 성공, 데이터·코드 개별 라이선스: not found. 무조건 상업 사용이 가능하다고 보지 않는다.
- 가능한 실험: 제품명 변경·버전이 섞인 기술지원 질의에서 답 문서 또는 구절을 회수하는지. 원 질문의 답과 답 위치를 보조 positive로 쓰고, 다른 문서의 비관련 판정은 추가 평가자가 작성.
- 불가능한 실험: 선택된 답 문서 외 모두 무관하다는 가정에 근거한 절대 재현율, 질문→반대 방향 검색 효과. 제조 도메인 및 한영 쌍은 별도 필요. 출처: https://aclanthology.org/2020.acl-main.117/ ; https://github.com/IBM/techqa

### 3.6 CLEF-IP: 공학 문서·특허 구절의 보조 검색 시험

[확립] TU Wien의 CLEF-IP는 2009년에 시작해 2010–2013 CLEF 평가 활동으로 진행한 특허 검색 과제다. 기관은 2013년 claim-to-passage 관련성 판정 공개 및 이후 데이터 이전을 안내한다. https://www.ifs.tuwien.ac.at/~clef-ip/

| 버전 | 규모(기관 표기) | 접근 |
|---|---|---|
| 2009 | 약 190만 문서, 약 100만 개별 특허 | https://ifs.tuwien.ac.at/~clef-ip/download-central.shtml |
| 2010 | 약 260만 문서, 약 130만 개별 특허; 보존 저장소의 문서 압축 9.3 GiB, 주제 43.9 MiB | https://ifs.tuwien.ac.at/~clef-ip/download-central.shtml ; https://researchdata.tuwien.ac.at/records/jqrsc-jbq51 |
| 2011–2013 | 2011 코퍼스 EPO 250만 초과 문서, WIPO 관련 문서 40만 초과 추가; 2012·2013은 같은 코퍼스 사용 | https://ifs.tuwien.ac.at/~clef-ip/download-central.shtml |

- 라이선스: MAREC 추출 코퍼스 CC BY-NC-SA 3.0 Unported(기관 다운로드 안내). 상업 게임/제품 배포에 직접 포함하지 말고 별도 허락 확인. 개별 qrels 라이선스·claim-to-passage 행수: not found. https://ifs.tuwien.ac.at/~clef-ip/download-central.shtml
- 검증 가능: 실제 기술 분야 특허에서 용어 변형에 따른 회수, 관련 문단 탐색의 비용과 효과를 보조 평가.
- 한계: 특허 청구항의 관련 구절은 과학적 주장 지지/반박이나 물리 계측 사실과 같은 레이블이 아니다. 특허 패밀리 및 출원/공개 시점 중복으로 동일 발명의 문서가 train/test에 들어가지 않게 한다(제안). 기존 기술을 찾아내는 목적과 일반 기술 설명 검색 목적도 다르므로 전이를 검증해야 한다. 정확한 구/현행 paired query와 각각 독립 판정: not found. 출처: https://www.ifs.tuwien.ac.at/~clef-ip/ ; https://researchdata.tuwien.ac.at/records/jqrsc-jbq51

## 4. 질의 변형·검색 개선·근거 판정의 재현 패키지

### 4.1 Query Variation Generators — 의미를 유지한 질의 변형

Gustavo Penha, Arthur Câmara, Claudia Hauff (2022), ECIR, 397–412. DOI https://doi.org/10.1007/978-3-030-99736-6_27 ; 기관 자료 https://repository.tudelft.nl/record/uuid%3Adf9e880f-61eb-4444-947c-546a787aac8f

[확립: 논문 조건] 저자들은 두 데이터셋과 두 검색 과제에서 의미를 유지하는 변형으로 검색 성능이 평균 약 20% 떨어지는 결과를 보고했다. 이것은 원 질의 대비 상대적 검색 성능 저하의 보고이며 방향별 precision percentage points 또는 recall percentage points가 아니다. 변형별 전체 표의 수치, 해당 평균의 세부 분모와 현행 릴리스 파일 행수는 이 조사에서 별도 재검산하지 못했다. https://repository.tudelft.nl/record/uuid%3Adf9e880f-61eb-4444-947c-546a787aac8f

- 획득/재현: https://github.com/Guzpenha/query_variation_generators . data, anotations, scripts, disentangled_information_needs 디렉터리와 requirements.txt. README는 생성 변형을 수동 검토한 파일을 직접 사용하고 query_rewriting.py, evaluate_weak_supervision.sh, evaluate_rank_fusion.sh로 재현하는 절차를 설명한다.
- 제공 예시 데이터 로더: irds:msmarco-passage/trec-dl-2019/judged. 저장소의 주석 파일과 원 TREC qrels를 함께 고정한다. 변형별 원문/변형/유효 여부를 확인한 후 사용한다.
- 라이선스: 저장소의 명시적 재사용 라이선스는 이번 README·파일 목록 확인에서 not found. 원 TREC 및 MS MARCO 코퍼스의 이용조건은 별도이다. 코드를 열람할 수 있다는 사실과 코드·데이터의 수정/재배포 가능성을 구별한다.
- 한계: 자동으로 만든 변형 중 의미 보존이 확인된 것을 평가하는 설계는 유용하나, 구→정식과 정식→구 방향의 변화가 따로 라벨된 자료가 아니다. 기존 보고서가 다룬 UQV100을 기반으로 한 변형 분류를 활용하므로 UQV100과 독립된 두 증거로 중복 계산하지 않는다. 정확히 어느 변형이 구/현행인지 및 한국어 제조 성능은 not found. https://github.com/Guzpenha/query_variation_generators

### 4.2 ReQue — 랭커의 실제 개선량을 재사용할 수 있는 패키지

Mahtab Tamannaee, Hossein Fani, Fattane Zarrinkalam, Jamil Samouh, Samad Paydar, Ebrahim Bagheri (2020), CIKM, 3165–3172, ReQue: A Configurable Workflow and Dataset Collection for Query Refinement. https://doi.org/10.1145/3340531.3412775 ; 코드 https://github.com/hosseinfani/ReQue . 후속 ECIR 2021 demo https://doi.org/10.1007/978-3-030-72240-1_54

[관행] 기존 TREC의 독립 관련성 판정과 선택한 랭커·지표를 사용해 원 질의보다 더 좋은 점수를 얻는 변형을 생성해 제공한다. 논문은 Robust04, Gov2, ClueWeb09, ClueWeb12 네 자료를, 현재 README는 여기에 Antique, DBpedia까지 포함하는 여섯 코퍼스 선택자를 설명한다. qe/output/ 아래 코퍼스별 CSV(원 질의, 원 점수, 개선 방법 수, 개선 질의·점수); README는 BM25/QLD와 MAP 설정을 설명한다. 파일별 총 행수/바이트는 not found. https://github.com/hosseinfani/ReQue

- 획득: 위 저장소의 qe/output 및 qe/main.py를 고정 커밋에서 가져온다. 원 코퍼스와 qrels는 각 자료의 원 이용조건에 따라 별도로 취득하며 접근 제한이 있을 수 있다.
- 라이선스: README는 CC BY-NC-SA 4.0이라고 명시. 원 코퍼스 라이선스까지 변경하는 것은 아니다. 사내 제품 배포 전 검토. https://github.com/hosseinfani/ReQue
- 실제 공개 예시: README의 Robust04 qid 311에서 원 질의 AP 0.4382, relevance feedback 변형 0.4890(차이 +0.0508, 즉 +5.08pp; 상대 +11.59% =0.0508/0.4382). qid 306은 원 점수 0.1196이고 제공 개선 후보 수 0이다. 이 값들은 qid별 AP에 해당하는 CSV의 MAP 지표 설정 결과이며, 전체 질의 평균 MAP으로 오인하지 않는다. 수치 원자료 https://github.com/hosseinfani/ReQue . 방향별 P/R 수치가 아니다.
- 중대한 구조적 한계: 개선한 변형만을 gold CSV에 담는 정의이므로 전체 후보의 실패율을 그 CSV에서 추정하면 선택 편향이다. 그 랭커/지표/코퍼스/qrels에서 좋았던 변형을 똑같은 qrels에 다시 적용해 평가하면 순환 검증이다. 용어 동치성의 독립 평가도 아니다. https://doi.org/10.1145/3340531.3412775 ; https://github.com/hosseinfani/ReQue
- 적용 제안: 공개된 모든 후보(실패 포함)를 원 결과와 별도로 보존하고, 점수가 좋아진 후보의 역방향을 새로 실행하여 판단한다. 기존 gold 출력은 개발 자료로만 사용하고 별도 개념/주제 시험에서 새로 판정한다.

### 4.3 SciFact-Open — 작은 주장 검증 자료를 큰 문헌 집합으로 확장했을 때

David Wadden, Kyle Lo, Bailey Kuehl, Arman Cohan, Iz Beltagy, Lucy Lu Wang, Hannaneh Hajishirzi (2022), Findings of ACL: EMNLP, 4719–4734, SciFact-Open: Towards open-domain scientific claim verification. https://aclanthology.org/2022.findings-emnlp.347/

[확립: 원 연구] 약 500,000 과학 초록의 집합을 대상으로 네 검증 모델이 제시한 근거를 풀링·주석했다. 작은 자료에서 개발한 시스템의 성능이 적어도 15 F1 포인트 감소했다고 보고하며, 어떤 근거는 주장 전체가 아닌 특수 조건에서만 성립한다는 문제도 분석한다. 이 수치는 기존 SciFact 일반론에 추가되는 open-domain 관측이다. F1을 문서 재현율로 변환할 수 없고 본 프로젝트에 그대로 전이하지 않는다. https://aclanthology.org/2022.findings-emnlp.347/

- 재현 저장소 https://github.com/dwadden/scifact-open ; README의 Python 3.8.5 환경, requirements.txt, bash script/get_data.sh, python script/run_eval.py. 배포 예측으로 논문 Table 5를 재평가할 수 있다고 명시하며 논문의 1,000 bootstrap 반복 평균과 단일 재평가의 작은 차이도 설명한다.
- 내용: claims.jsonl, claims_metadata.jsonl, corpus.jsonl(약 50만 초록), corpus_candidates.jsonl(약 12,000 후보 문헌, 저장소 설명 기준). 주장별 evidence에는 근거 문헌 및 citation/pooling 구분이 있고 원 주장 문헌·연도 등 메타데이터가 있다. https://github.com/dwadden/scifact-open/blob/main/doc/data.md
- 접근/권리: 저장소의 개별 데이터·코드 명시 라이선스와 전체 파일 다운로드 용량, 현재 실제 다운로드 성공: not found. S2ORC 원문/초록의 별도 배포조건을 확인한다. 공개된 재현 스크립트가 원문 전체의 상업적 재배포 권한을 부여한다고 해석하지 않는다.
- 결함: 풀링 평가여서 아직 주석되지 않은 참 근거가 있을 수 있고, 출처 초록 수준만으로 모든 조건/측정값/버전까지 확인할 수 없다. 네 모델의 회수 편향에 묶일 수 있다. https://aclanthology.org/2022.findings-emnlp.347/
- 적용: 실제 검색 결과의 문서 적합성뿐 아니라 주장–근거 지지/반박 및 범위가 일치하는지 별도 평가. 시뮬레이션 의사결정의 채택·기각 상태와 as_of를 포함하는 정답은 자체 구축해야 한다.

## 5. (c) 수치의 의미와 전이 가능성 정리

| 공개 연구/자료 | 보고 수치와 분모 | 주장할 수 있는 것 | 이 수치로 주장할 수 없는 것 |
|---|---|---|---|
| EDAM 변경로그 1.19 | 폐기 28개, 관계/계층 변경 71개(해당 릴리스의 개념 변경 건수) | 실제 용어 자원에는 변경·폐기가 존재 | 확장 P/R 및 내부 폐기 발생률. https://github.com/edamontology/edamontology/blob/main/changelog.md |
| SciAD | 62,441 의미판별 표본(논문 데이터 전체), 원 의미판별 과제 | 약어 문맥 레이블의 규모 | 62,441개의 독립 문서 qrel 또는 짧은 기술질의 성능. https://aclanthology.org/2020.coling-main.292/ |
| TREC-COVID | BEIR 50 topic, 66,336 qrel 행; 별도 원 대회 논문 집계 69,318 | 독립 평가 자료의 규모 | 구/현행 50쌍의 성능 차이. https://huggingface.co/datasets/irds/beir_trec-covid ; https://doi.org/10.1016/j.jbi.2021.103865 |
| bioCADDIE | 812/20,184 완전 관련(약 4.02%), 3,069/20,184 부분 관련(약 15.20%); 최고 P@10 0.827(대회 시스템) | 희소 관련 자료 검색에서 부분 판단의 중요성 | 전체 코퍼스 관련 문서 비율 또는 양방향 확장 효과. https://doi.org/10.1093/database/bax061 ; https://doi.org/10.1093/database/bax068 |
| Penha 외 | 평균 약 20% 상대 성능 저하(저자 발표, 두 과제) | 표현 변경에 대한 랭커 민감성 | 20pp P 또는 R 하락, 제조 분야 보편값. https://doi.org/10.1007/978-3-030-99736-6_27 |
| ReQue 공개 예 | qid311 AP 0.4382→0.4890, qid306 개선 후보 0 | 특정 랭커·기존 qrels에서 개선 가능, 개선 못 찾는 사례 | 실제 구→현행 P/R, 최적 역방향 여부. https://github.com/hosseinfani/ReQue |
| SciFact-Open | 50만 초록에 대해 작은 데이터용 시스템에서 최소 15 F1 포인트 저하 | 검증의 대규모 전이 난점 | 우리 엔진의 근거 정확도 또는 모든 분야의 손실폭. https://aclanthology.org/2022.findings-emnlp.347/ |

[논쟁/미검증] 비교 조건을 통제한 기술 도서관 구→정식 및 정식→구 정밀도·재현율의 보편적 숫자 범위: not found. 비대칭 확장 가중치의 표준값, 언어별 기대 개선량, 사전의 안전한 transitive closure 깊이: not found. 위 표에서 문헌 수·판정 수·AP·F1을 서로 변환하는 것은 금지한다.

## 6. (e) 재현 가능한 비교 — 공개 TREC-COVID 데이터에 대한 실행 명세

### 6.1 평가 도구와 접근

| 도구 | 취득 및 라이선스 | 입력·출력 규모/기능 | 검증하지 못하는 것 / 유의점 |
|---|---|---|---|
| BEIR / ir_datasets | https://github.com/beir-cellar/beir ; https://ir-datasets.com/beir.html ; Thakur, Reimers, Rücklé, Srivastava, Gurevych (2021), NeurIPS Datasets and Benchmarks, https://openreview.net/forum?id=wCu6T5xFjeJ . 원 코퍼스·로더 코드 라이선스 별도 확인 | 위의 171,332/50/66,336 레코드를 Python 인터페이스로 로딩 | 100% 완전 qrels 및 독립 새 쌍 판정 보장 안 함 |
| Pyserini | https://github.com/castorini/pyserini ; https://pypi.org/project/pyserini/ (Apache-2.0); Jimmy Lin, Xueguang Ma, Sheng-Chieh Lin, Jheng-Hong Yang, Ronak Pradeep, Rodrigo Nogueira (2021), SIGIR 2356–2362, https://doi.org/10.1145/3404835.3463238 | BM25/희소·밀집 재현 파이프라인. 설치 크기는 환경/인덱스별로 달라 not found | 언어 분석기·토큰화·버전이 바뀌면 동일 확장의 비교가 아니다. 최신 PyPI 표기 Python≥3.12이므로 환경 고정 |
| trec_eval | https://github.com/usnistgov/trec_eval ; https://github.com/usnistgov/trec_eval/blob/main/LICENSE.md (NIST 이용/수정/배포 허용, 고지 보존 조건) | qrels와 TREC run 파일을 읽고 P, recall, AP 등을 계산. 코드/바이너리 크기 not found | 정답 누락을 해결하지 않는다; relevance threshold와 미판정 관행을 명시 |

### 6.2 비교군의 최소 요건

[제안] 기존 보고서의 다양한 비교군 중 방향 자체의 효과를 재현하는 최소 세트로 좁힌다.

| arm | 구 입력 O | 정식 입력 C | 목적 |
|---|---|---|---|
| B0 | O 원질의 | C 원질의 | 무확장 기준 |
| S1 | O + C 가중 1.0 | C + O 가중 1.0 | 정확 별칭의 대칭 확장 |
| S03 | O + C 가중 0.3 | C + O 가중 0.3 | 대칭 감쇠 자체의 효과 분리 |
| U | O + C 가중 1.0 | C만 | 일방향 금지 대조 |
| A | O + C 가중 1.0 | C + O 가중 0.3 | 비대칭 후보 |
| S_noise | O + C + 일반 coronavirus | C + O + 일반 coronavirus | 잘못 넓힌 관계의 오염 대조, 운영 적용 아님 |

가중치 0.3과 1.0은 보고된 최적값이 아니라 고정 검증 예제. 시점/역사 모드에서 A가 역방향을 낮추는 것이 손해일 수 있다. 후속 실제 평가에는 동일 문맥 게이트를 양쪽에 건 Sctx 및 원문 필드 보존 정규화 비교군도 포함해야 한다. 여기서는 같은 데이터·점수식·문서 집합·query context로 방향 가중치만 비교한다.

점수식: BM25 형태의 고정 실험 구현. 참고 https://nlp.stanford.edu/IR-book/html/htmledition/okapi-bm25-a-non-binary-model-1.html

$$
s(q,d)=\sum_{t\in Q}w_t\log\left(1+\frac{N-df_t+0.5}{df_t+0.5}\right)
\frac{tf_{t,d}(k_1+1)}{tf_{t,d}+k_1(1-b+b\,L_d/\overline L)}.
$$

N=문서 수, df_t=용어 t 포함 문서 수, tf=문서 내 토큰 등장 횟수, L_d 및 평균 \overline L=토큰 수, k_1=1.2, b=0.75, w_t=질의 가중치(무차원). 모든 점수는 무차원 랭킹 점수다. 반복 질의 토큰은 이 단순 구현에서 한 번만 계산한다. 문서와 질의의 바이러스 이름은 각각 독립 토큰으로 정규화하되 서로 같은 토큰으로 합치지 않는다. 예시 구현은 영문 간이 토큰화로 실제 한영 문장/부정/수치의 의미를 해석하지 않는다. 상용 BM25의 analyzer 및 필드 점수와 동일하다고 주장하지 않는다.

### 6.3 지표, 분모 및 판정 누락

[정의] qrels의 grade≥h를 관련으로 취급(주 분석 h=2; 민감도 h=1). G_h(q)={d:grade(q,d)≥h}. X_k(q)=검색 결과 상위 k개(최대 k), J(q)=판정 문서 전체.

$$
TP_k=|X_k\cap G_h|,\quad
P@k=TP_k/k,\quad
R@k=TP_k/|G_h|,\quad
Unjudged@k=|X_k\setminus J|/k.
$$

P@k에서 결과가 k보다 적으면 빈 자리는 실패로 계산하는 고정 분모; R@k의 분모는 판정된 관련 문서 수이지 우주 전체 참 관련 문서 수가 아니다. 관련 0건이면 R은 NA. 별도로 judged-only precision=TP/|X_k∩J| (0건이면 NA) 및 반환 결과 수를 보고한다. 미판정은 관련 여부가 미상이다. 이는 표준 qrels 기반 평가를 내부 판정 정책과 함께 기록하는 제안. 참고 https://ir.nist.gov/trec-covid/data.html ; https://github.com/usnistgov/trec_eval

방향별 차이는 같은 주제의 동일 방향에서 기준을 뺀다.

$$
\Delta P_{a,d}(k)=\frac{100}{n_d}\sum_{i=1}^{n_d}
(P_{i,a,d}@k-P_{i,B0,d}@k),\quad
\Delta R_{a,d}(k)=\frac{100}{n_d}\sum_{i=1}^{n_d}
(R_{i,a,d}@k-R_{i,B0,d}@k).
$$

n_d=해당 분할·방향·비교에서 양쪽 지표가 정의된 독립 정보 요구 수(건), 단위 percentage points(pp). 구·현행 쌍의 차를 직접 빼기보다 각 방향의 baseline과 비교한다. A의 비대칭 고유 효과는 A−S1, A−S03도 산출한다. 단순한 방향 상호작용 D_P=(P_A,O−P_S1,O)−(P_A,C−P_S1,C)와 D_R도 보고한다. 값은 pp 또는 0~1로 단위를 고정한다. 차이가 있다고 해서 그 자체로 효용 증가가 입증되는 것은 아니다.

주장–근거는 문서가 아니라 주장 ID, 문헌 ID, 구간, stance, 적용 조건의 정답 쌍을 사용한다. TP_E=정확하게 일치한 예측 쌍, FP_E=제시했지만 틀린 것으로 판정한 쌍, FN_E=정답인데 찾지 못한 쌍. P_E=TP_E/(TP_E+FP_E), R_E=TP_E/(TP_E+FN_E), F1_E=2P_ER_E/(P_E+R_E). 분모 0은 NA로 구별하고 평가 가능한 명시적 보류(근거 불충분)를 별도 레이블로 평가한다. 출처 https://aclanthology.org/2022.findings-emnlp.347/ . 문서가 맞아도 조건이 다른 주장이나 이전 버전의 기각 결정을 현행 지지로 읽으면 엄격 평가에서 실패(내부 제안).

### 6.4 외부 데이터 실행용 코드 (제안, 전체 실행 미완료)

아래 코드는 BEIR 파생 자료를 사용하여 3개 주제의 공개 qrels 기준 비교를 실행할 수 있도록 작성한 작은 독립 실행기이다. 실행 전 원본·로더 버전과 다운로드 파일 SHA256, 데이터 이용 조건을 기록한다. 원자료 공개 카드 및 로더 스키마 출처 https://huggingface.co/datasets/irds/beir_trec-covid ; https://ir-datasets.com/beir.html . 공식 주제 원문과 쌍의 의도 동등성은 독립 평가자가 먼저 검토해야 한다.

~~~bash
python -m venv .venv-k105
# activate venv according to OS, then:
python -m pip install ir_datasets
python -m pip freeze > requirements.lock
# save the next block as k105_compare.py and run:
python k105_compare.py > k105_scores.csv
~~~

~~~python
import csv, math, re, sys, hashlib, json
from collections import Counter, defaultdict
from importlib.metadata import version
import ir_datasets

# Fix BEFORE evaluating held-out topics. Both directions share intent.
# These are newly proposed query paraphrases, not additional NIST qrels.
templates = {
    "36": ("dev", "{v} spike protein structure"),
    "3": ("test", "immunity in people infected with {v} and cross protection"),
    "5": ("test", "drugs active against SARS-CoV or {v} in animal studies"),
}
names = {"O": "2019-nCoV", "C": "SARS-CoV-2"}
arms = ("B0", "S1", "S03", "U", "A", "S_noise")
# Do not conflate SARS-CoV with SARS-CoV-2 or disease COVID-19.
old = re.compile(r"\b(?:2019[\s-]*ncov|2019 novel coronavirus)\b", re.I)
canon = re.compile(r"\bsars[\s-]*cov[\s-]*2\b", re.I)

def toks(text):
    text = old.sub(" zoldvirus ", text)
    text = canon.sub(" zcanonvirus ", text)
    return re.findall(r"[a-z0-9]+", text.lower())

def weights(template, direction, arm):
    src = "zoldvirus" if direction == "O" else "zcanonvirus"
    dst = "zcanonvirus" if direction == "O" else "zoldvirus"
    w = dict.fromkeys(toks(template.format(v=names[direction])), 1.0)
    assert src in w and dst not in w
    if arm in ("S1", "S_noise"):
        w[dst] = 1.0
    elif arm == "S03":
        w[dst] = .3
    elif arm == "U" and direction == "O":
        w[dst] = 1.0
    elif arm == "A":
        w[dst] = 1.0 if direction == "O" else .3
    if arm == "S_noise":
        w["coronavirus"] = 1.0
    return w

plans = {}
for qid, (split, template) in templates.items():
    for direction in names:
        for arm in arms:
            plans[(qid, split, direction, arm)] = weights(template, direction, arm)
vocab = {t for w in plans.values() for t in w}
ds = ir_datasets.load("beir/trec-covid")

# Build postings against ALL docs, never only the judged or relevant docs.
# Store postings only for candidate query terms; df and avgdl still use full corpus.
post = {t: [] for t in vocab}
lens = {}
doc_hash = hashlib.sha256()
for doc in ds.docs_iter():
    did = str(doc.doc_id)
    title = doc.title or ""
    body = doc.text or ""
    assert did not in lens, did
    doc_hash.update((json.dumps([did, title, body], ensure_ascii=False) + "\n").encode())
    ts = toks(title + " " + body)
    lens[did] = len(ts)
    for t, f in Counter(ts).items():
        if t in vocab:
            post[t].append((did, f))
N = len(lens)
avg = sum(lens.values()) / N
assert N == 171332, ("Unexpected corpus version", N)

# Read held-out judgments only for evaluation, not scoring or tuning.
qrels = defaultdict(dict)
allq = set()
relrows = 0
rel_hash = hashlib.sha256()
for r in ds.qrels_iter():
    qid, did, g = str(r.query_id), str(r.doc_id), int(r.relevance)
    relrows += 1
    allq.add(qid)
    rel_hash.update((json.dumps([qid, did, g]) + "\n").encode())
    if qid in templates:
        if did in qrels[qid]:
            assert qrels[qid][did] == g, ("conflicting qrel", qid, did)
        qrels[qid][did] = g
assert len(allq) == 50 and relrows == 66336, (len(allq), relrows)
for qid in templates:
    assert qrels[qid]
    missing = set(qrels[qid]) - set(lens)
    assert not missing, ("Unmatched qrels", qid, len(missing))
print("ir_datasets", version("ir_datasets"), "docs", N, "qrels", relrows,
      "doc_stream_sha256", doc_hash.hexdigest(),
      "qrel_stream_sha256", rel_hash.hexdigest(), file=sys.stderr)

def rank(w, k=100):
    scores = defaultdict(float)
    for t, wt in sorted(w.items()):
        df = len(post[t])
        idf = math.log1p((N-df+.5)/(df+.5))
        for did, f in post[t]:
            z = 1.2*(1-.75+.75*lens[did]/avg)
            scores[did] += wt*idf*f*2.2/(f+z)
    return [d for d, s in sorted(scores.items(), key=lambda x: (-x[1], x[0]))[:k]]

def measure(ids, judged, k, h):
    xs = set(ids[:k])
    gold = {d for d,g in judged.items() if g >= h}
    hit = len(xs & gold)
    j = len(xs & set(judged))
    unknown = len(xs) - j
    return (hit/k, hit/len(gold) if gold else None, unknown/k,
            hit/j if j else None, hit, len(gold), len(xs), j)

def change(a, b):
    return None if a is None or b is None else 100*(a-b)

# Each ranking uses the same full corpus and fixed scorer.
result = {key: rank(w) for key,w in plans.items()}
wr = csv.writer(sys.stdout)
wr.writerow(["qid","split","direction","arm","k","grade_threshold",
             "P","R","unjudged","judged_P","TP","gold","returned","judged",
             "dP_vs_B0_pp","dR_vs_B0_pp","dP_vs_S1_pp","dR_vs_S1_pp",
             "dP_vs_S03_pp","dR_vs_S03_pp"])
for (qid, split, direction, arm), ids in result.items():
    for h in (2,1):
        for k in (10,100):
            x = measure(ids, qrels[qid], k, h)
            b0 = measure(result[(qid,split,direction,"B0")],qrels[qid],k,h)
            s1 = measure(result[(qid,split,direction,"S1")],qrels[qid],k,h)
            s03 = measure(result[(qid,split,direction,"S03")],qrels[qid],k,h)
            wr.writerow([qid,split,direction,arm,k,h,*x,
                         change(x[0],b0[0]),change(x[1],b0[1]),
                         change(x[0],s1[0]),change(x[1],s1[1]),
                         change(x[0],s03[0]),change(x[1],s03[1])])
# Save full ranked results (for independent judging of method union).
with open("k105_runs.tsv","w",encoding="utf-8") as f:
    f.write("qid\tsplit\tdirection\tarm\trank\tdoc_id\n")
    for (qid,split,direction,arm),ids in result.items():
        for i,did in enumerate(ids,1):
            f.write(f"{qid}\t{split}\t{direction}\t{arm}\t{i}\t{did}\n")
~~~

운영 주의: 스크립트의 스트림 해시는 파싱된 입력의 순서 의존 해시로 원 다운로드 아카이브 SHA256과 다르다. 원본 해시도 별도 기록한다. 시험은 qrels 로딩 후에도 랭킹에 qrels를 쓰지 않으며 결과 파일의 문서 ID로 독립 판정 풀을 만든다. 공식 TREC run 형식으로 변환해 trec_eval과 수치 대조할 수 있다. 현재 실행 환경에서 인터넷 DNS가 막혀 데이터셋 설치/전체 다운로드 및 이 코드의 실행을 수행하지 못했다. NIST 원본과 BEIR 행수 차이도 실파일 수준에서 재검산하지 못했다. 따라서 다음 표는 실제 결과가 아니라 결과 채움 계약이다.

| 분할 | 방향 | B0 P@10/R@100 | S1 P@10/R@100 | S03 P@10/R@100 | A P@10/R@100 | A−B0, A−S1, A−S03 ΔP/ΔR |
|---|---|---|---|---|---|---|
| DEV 36 | O→C | not found | not found | not found | not found | not found |
| DEV 36 | C→O | not found | not found | not found | not found | not found |
| TEST 3,5 각각 | O→C | not found | not found | not found | not found | not found |
| TEST 3,5 각각 | C→O | not found | not found | not found | not found | not found |

U와 S_noise, h=1 민감도, P/R@10 및 P/R@100 양쪽, 미판정률과 judged-only 수치도 코드의 CSV에 반드시 기록한다. 표본이 작아 통계적 일반화가 불가능하므로 3개 topic 시험은 스모크/사례 진단일 뿐이다. 현재 공개 결과에서 위 표를 직접 채울 독립 방향별 실측: not found.

### 6.5 독립 보류 평가 및 반증 계약

[제안] 다음 순서로 실험을 확장한다. (1) 용어팀이 구/현행의 동일 의미 여부를 문서와 무관하게 판정하고 폐기·분할·상위어를 별도 표시. (2) 두 표현의 정보 요구 동일성은 다른 평가자가 판정하며 실패 쌍은 qrels 공유 금지. (3) 기준과 모든 비교군의 top-k 합집합 및 무작위 표본을 평가자에게 블라인드 제시한다. (4) 평가자가 원문 버전과 조건까지 확인한 qrels를 봉인하고 모든 arm을 다시 계산한다. (5) 같은 개념·문서 패밀리·같은 질문의 모든 표현을 하나의 분할에 두고 시험을 다시 튜닝하지 않는다. NIST 풀링 및 변경 문헌 처리 근거 https://ir.nist.gov/trec-covid/about.html ; https://ir.nist.gov/trec-covid/data.html ; 독립 동의어 확인 판정 지침 선례 https://doi.org/10.1093/database/bax061 ; 약어 분할 선례 https://github.com/amirveyseh/AAAI-22-SDU-shared-task-2-AD

[제안] 내부 첫 데이터셋의 층: 정확한 이름 변경, 다의 약어, 범위 축소/확대, 폐기 후 불확실한 대체, 조건부 규칙, 계측 근거, 미해결 주장, 언어교차. 각 층의 old/canonical pair를 둘 다 주석한다. 역사 자료 필요 여부도 기록한다. 표본 규모는 사전 실험에서 분산과 허용 오차를 측정 후 정한다. 분야별 최소 독립 표본 수 또는 정밀도/재현율 차이의 현실적 분산: not found.

평가 계약 예시(소유자 결정 전 임시안): O→C에서 baseline 대비 R 개선, 허용 P 손실은 사전 합의; C→O에서는 S 대비 P 개선과 허용 범위 이내 R 손실, 역사 검색에서는 오래된 근거의 회수도 보장해야 한다. 구체 수치의 보편 기준은 not found. 대칭 정확 동의어에 대한 S1이 적어도 같다면 비대칭을 강제하지 않는다. 동일 문맥 게이트 Sctx나 단순 정규화가 A와 같거나 우수하면 비대칭의 추가 복잡성을 기각한다.

| 관측 | 반증 또는 판정 |
|---|---|
| O→C에서 관련 문서의 순증 H−M≤0이고 P 또는 R 개선도 없음 | 확장 방향의 이득 없음 |
| C→O에서 A가 S1보다 정밀도를 높이지 못하거나 잃은 구 문헌이 허용량 초과 | 감쇠 정책 실패 |
| S03 또는 Sctx가 동일 위험에서 A와 동등하거나 양 방향 모두 더 좋음 | 방향 특화가 필요하다는 가설 기각/보류 |
| 정확한 동치 별칭에서는 S1이 더 좋은 반면 모호 별칭에서만 A가 유리 | 관계 유형별 제한 적용, 전체 용어에 일괄 적용 금지 |
| 용어를 바꾸어 조건·부정·시점·계측과 주장 상태를 틀리게 표현 | 해당 확장 규칙 실패. 검색 점수 증가로 상쇄하지 않음 |
| 보류 쌍의 새 회수 문서가 대다수 미판정이거나 qrel 버전이 일치하지 않음 | 비교 무효/추가 판정 |
| 시험 자료가 훈련 자료의 같은 개념, 문헌, 주제의 변형이었음 | 누수로 성능 일반화 결론 무효 |

신뢰구간은 충분한 독립 개념/정보 요구 단위 paired bootstrap 또는 사전 선택한 randomization test로 구한다. 양방향 질의와 동일 주제 변형을 독립 샘플로 늘리지 않는다. 이는 내부 검증 제안이며 데이터 규모와 계약 조건이 확정되기 전에는 유의성을 주장하지 않는다. 기존 독립 판단의 불완전성에 관한 근거: https://ir.nist.gov/trec-covid/data.html ; https://aclanthology.org/2022.findings-emnlp.347/

## 7. 자료 확보 우선순위와 검증 산출물

[제안] 먼저 NASA/EDAM 버전 사전으로 관계 분류 검사를 만들고 TREC-COVID를 고정 코퍼스 스모크 테스트로 사용한다. 다음 SciAD-dedupe/SDU에서 약어 게이트, MIRACL에서 한국어 검색 회수, SciFact-Open에서 근거 조건을 평가한다. 기술지원 자료·특허는 라이선스와 실제 다운로드 확인 후 별도 기술 영역 스트레스 테스트로 쓴다. 공개 자료는 내부 성능의 대리증거일 뿐이며 최종 채택은 내부 독립 보류 정답으로 한다.

| 산출물(제안) | 보존 필드 | 독립 검토 여부 |
|---|---|---|
| acquisition_manifest | 원 URL, 고정 버전/해시, 파일 크기, 확인 날짜, 접근조건·라이선스, 원 저자 | 라이선스·데이터 담당 확인 |
| term_pairs.tsv | pair_id, old, canonical, concept, relation, language, version, scope, direction | 용어 평가자, 원문 URL |
| paired_queries.tsv | need_id, qid, pair_id, 방향, 의도, as_of, dev/test, equivalence | 별도 표현 평가자 |
| doc_qrels.tsv | qid, docid/version, grade, assessor, judgment source | 독립 관련성 평가 |
| evidence_qrels.jsonl | claim/version, source/version, span, stance, condition, adjudication | 근거 평가 |
| scorecards.csv | arm별 방향 P/R, 신규 관련/무관/미판정 수, 실행 해시 | 자동 집계 + 담당 판정 |
| defects.md | 중복, 충돌, 권리, 링크 만료, 미판정, ID 불일치, 누수, 반증 | 재현 검토 |

라이선스는 다음 원칙으로 처리한다. 명시적으로 허용되지 않은 공개 저장소의 자료는 자동으로 오픈소스/상업 사용 허용으로 판정하지 않는다. CC BY-NC-SA 자료는 상업 프로젝트와 분리하고 별도 사용 허락을 확인한다. CC BY-SA 파생물의 공유 조건 및 원문 권리도 확인한다. 근거: https://edamontologydocs.readthedocs.io/en/latest/license.html ; https://github.com/amirveyseh/AAAI-21-SDU-shared-task-2-AD ; https://github.com/hosseinfani/ReQue ; https://ifs.tuwien.ac.at/~clef-ip/download-central.shtml ; https://sti.nasa.gov/disclaimers/ ; https://registry.opendata.aws/cord-19/

확인하지 못한 점을 최종적으로 남긴다.

- 구·현행 용어가 쌍으로 제공되며 한영 기술문서 관련성 및 주장–근거 판정을 독립적으로 제공하는 완성 자료: not found.
- TREC-COVID 주제에 새로 만든 양방향 표현에 대한 추가 인적 동치 판단과 풀링 밖 문서의 새 qrels: not found.
- 위 공개 코퍼스에 대한 이번 보고서의 실제 방향별 precision/recall 측정: not found. 전체 데이터 다운로드/코드 실행이 막혔으며 스크립트는 실행 명세로 제공한다.
- EDAM/NASA의 정답 관계를 문서 관련성 정답으로 직접 환산하는 방법: not found.
- 개별 파일 라이선스, 크기, 접근이 확인되지 않은 경우는 각 항목에 명시했다. TechQA leaderboard 종료 및 bioCADDIE 원 링크 접근 실패를 포함한다.
- 내부 도서관의 기계적으로 생성된 정답과 독립 사람 판정의 일치도, 실제 성능 변화, 선택한 가중치의 효과: not found.
- 공개 자료를 원 출처와 독립성에 따라 결합하는 구조와 예시 비교군/가중치/분할은 본 보고서의 제안이며 외부에서 검증된 기준이 아니다.

## 8. 이 시각이 우리 사례에서 바꾸는 것 — 권고·출처 대응표

| 권고 | 공개 자료가 제공하는 근거와 제한 | 출처 URL |
|---|---|---|
| K105-D01: 용어 이력과 실제 검색 판정을 별도 저장 | EDAM의 버전 및 replacedBy/consider, NASA 공학 USE 참조. qrels와는 다름 | https://edamontologydocs.readthedocs.io/en/latest/developers_guide.html ; https://github.com/edamontology/edamontology/releases ; https://www.sti.nasa.gov/nasa-thesaurus/ |
| K105-D02: 실제 명칭 변경의 첫 스모크 데이터는 TREC-COVID Complete | 공식 바이러스 명칭과 독립 문서 판정. 새 쌍은 별도 판단 필요 | https://www.who.int/emergencies/diseases/novel-coronavirus-2019/technical-guidance/naming-the-coronavirus-disease-%28COVID-2019%29-and-the-virus-that-causes-it ; https://ir.nist.gov/trec-covid/data.html ; https://ir-datasets.com/beir.html |
| K105-D03: 서로 다른 시점의 qrels 및 문서 버전을 섞지 않음 | 실제 ID 조정, 재판정, residual 평가의 한계 | https://ir.nist.gov/trec-covid/data.html |
| K105-D04: 약어 자동 확장은 별도 판별 정답과 coverage/risk 시험 | SciAD, 충돌 중복 수정본, 미관측 약어 분할. 문서 P/R와는 다름 | https://aclanthology.org/2020.coling-main.292/ ; https://github.com/PrimerAI/sdu-data ; https://github.com/amirveyseh/AAAI-22-SDU-shared-task-2-AD |
| K105-D05: 부분 관련과 완전 관련을 구분, 조건을 충족해야 엄격 TP | bioCADDIE 판정 지침과 풀링 제한 | https://doi.org/10.1093/database/bax061 ; https://doi.org/10.1093/database/bax068 |
| K105-D06: 한영 질의는 실제 한국어 정답으로 별도 평가 | MIRACL 원어민 판정, 단일언어 과제라는 한계 | https://aclanthology.org/2023.tacl-1.63/ ; https://huggingface.co/datasets/miracl/miracl |
| K105-D07: 기술문서 사례 추가, 자료 권리와 정답 범위 먼저 확인 | TechQA, CLEF-IP의 기술 QA/관련 구절, 일반 근거 판정과는 다름 | https://aclanthology.org/2020.acl-main.117/ ; https://github.com/IBM/techqa ; https://www.ifs.tuwien.ac.at/~clef-ip/ ; https://ifs.tuwien.ac.at/~clef-ip/download-central.shtml |
| K105-D08: 표현 변형을 독립 확인하고 대칭·비대칭 비교군을 고정 | 질의 변형 수동 주석 및 ReQue의 개선된 쿼리 선택 편향 | https://github.com/Guzpenha/query_variation_generators ; https://doi.org/10.1007/978-3-030-99736-6_27 ; https://github.com/hosseinfani/ReQue |
| K105-D09: 관련 문서만이 아니라 주장·근거 범위까지 별도 판정 | SciFact-Open 큰 코퍼스와 특수 조건 증거 문제 | https://aclanthology.org/2022.findings-emnlp.347/ ; https://github.com/dwadden/scifact-open/blob/main/doc/data.md |
| K105-D10: 재현 산출물에 원본/코퍼스/정답/랭커 버전과 해시, 방향별 P/R 및 미판정률 기록 | 공개 로더와 trec_eval; 미판정 정답은 추가 작성 | https://ir-datasets.com/beir.html ; https://github.com/usnistgov/trec_eval ; https://ir.nist.gov/trec-covid/data.html |
| K105-D11: A가 대칭 감쇠 및 문맥 게이트보다 우월하지 않으면 채택하지 않음 | 본 보고서의 반증 계약; 원자료는 실험 기반 제공일 뿐 직접 성능 보증 아님 | https://github.com/hosseinfani/ReQue ; https://github.com/Guzpenha/query_variation_generators ; https://ir.nist.gov/trec-covid/data.html |
