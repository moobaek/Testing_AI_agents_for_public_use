---
id: K102-webgpt-data
question_id: K102
domain: knowledge-retrieval
source: webgpt-data
title: 관측 누락을 지식 그래프에 기록하는 방법
origin: platform_all/factory_automation_mvp_web/claude/backward-graph-ontology-mapping-20261128.md — 빠진 간선이 문서에만 존재
---
# K102 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# K102 연구 보고서 — 누락 의심 관계의 개정 가능 주장화: 재사용 가능한 공개 검증 자산

작성일: 2026-11-29. 관점: 공개 데이터·벤치마크·오픈소스에 한정. 조사 방식: 일반 채팅에서 웹 검색, 학술지·학회 공식 원문 페이지, 데이터 카드, 배포처 및 라이선스 문서 확인. Deep Research 미사용.

## 0. 요약 및 조사 범위

**결론: 조건부 채택.** 데이터가 부족한 관계를 가설로 저장하고 추후 증거로 상태를 갱신하는 과정의 각 부분을 검사할 공개 자산은 있다. 가장 설득력 있는 외부 선례는 생물학의 CAFA3 시간차 예측 대회와 Gene Ontology(GO) 장기 아카이브, 독립 실험 재수행 자료인 Reproducibility Project: Cancer Biology(RP:CB)이다. 하지만 실제 제조 시뮬레이션 연구 도서관에서 별도 주장 객체가 버전이 있는 사실 그래프보다 질의 오류를 줄인다는 직접 비교는 **not found**. https://doi.org/10.1186/s13059-019-1835-8 ; https://geneontology.org/docs/go-archives/ ; https://doi.org/10.7554/eLife.71601

기존 일반 조사본을 GitHub 플러그인으로 읽었다(읽은 blob SHA 45587077067e2f49b9f547e2d2a735a60158248b): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/K102/webgpt.md . 기존에 설명한 OWL/PROV, AMIE, FEVER, SciFact, MIRACL, EMERGE, OGB, WikidataEvolve, Mayers 의약 그래프 및 RECOVERY 사례의 일반론을 재서술하지 않는다. 이번에는 새 자산을 우선한다.

| 검증 층 | 권장 자산 | 검증되는 것 | 검증되지 않는 것 |
|---|---|---|---|
| A. 후속 외부 실험 | CAFA3 + GO, RP:CB | 미래 실험/주석, 독립 재실험, 실패 또는 미시험의 구별 | 제조 인과관계, K102 방식의 우월성 |
| B. 버전 변화와 질의 | WikiFactDiff, BEAR | 실제 지식베이스 변화, 그래프의 과거 재생·변경·대조 질의 | 편집 결과의 현실 진실성 |
| C. 근거 판정 | VitaminC, TSVer, XOR-TyDi QA | 증거 변경에 대한 판정 민감도, 수치·시간 조건, 교차언어 근거 탐색 | 제조 전체 관계의 참/거짓, 실제 한국어 전문 용어의 정확성 |
| D. 철회·정정 | Retraction Watch, GO NOT/obsolete | 출처의 철회, 명시적 음성, 조건별 충돌, 이력 보존 | 모든 철회된 원 논문의 개별 주장 부정 |
| E. 도구 | BEAR, OSTRICH, CAFA assessment tool, trec_eval | 평가 실행·버전 질의·표준화된 계산 | 독립 정답 자체를 만들어 주지 않음 |

층별 출처: https://aclanthology.org/2024.lrec-main.1532/ ; https://aic.ai.wu.ac.at/qadlod/bear.html ; https://aclanthology.org/2021.naacl-main.52/ ; https://aclanthology.org/2025.emnlp-main.1519/ ; https://aclanthology.org/2021.naacl-main.46/ ; https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/ ; https://geneontology.org/docs/go-annotations/ ; https://github.com/rdfostrich/ostrich ; https://github.com/usnistgov/trec_eval .

표기: [확립]은 공개 자료의 실제 규격·데이터 또는 직접 관측 결과, [관행]은 해당 구현이나 대회에서 사용되는 방식, [한계]는 이식 전제가 불충족하거나 실증 미확인, [제안]은 K102에서 별도로 검증할 설계다. 데이터 크기는 행/주장/실험/단백질/트리플/압축 파일을 구별한다. 라이선스는 코드와 데이터를 분리하고 웹 페이지 열람 가능성과 재배포 권리를 구별한다. 데이터 카드가 가변이므로 인용 수치는 확인한 버전 또는 조회 시점에 한정한다. 한국어·영어의 동일 의미 질의는 한 군으로 집계하고, 독립 심사 및 실험이 없으면 이를 주장하지 않는다. 전 분야를 포괄하는 체계적 문헌고찰이나 대용량 자료 전체 실행은 아님.

## 1. (a) 관측 단위 및 데이터 취득 계약

### 1.1 자산별 관찰 단위의 대응

[제안] K102 후보는 h=(s,p,o,C,v,π)로 식별한다. s,p,o는 안정적인 주체·관계·객체 ID, C는 판/장비/버전/레시피/측정법 등 적용 조건, v는 유효 시간(UTC 또는 명시된 시뮬레이션 틱), π는 주장 극성이다. 관계의 존재 여부 자체는 무차원이다. 수치 주장에서는 객체에 물리량, 단위, 분모와 부등호 및 측정 오차를 추가한다. 이 정의는 K102 자체 제안이며 기존 표준으로 주장하지 않는다.

| 자료 | 원자료 관측 단위 | K102 대응 | 결정 시점에 가용한 정보 |
|---|---|---|---|
| GO/CAFA3 | 단백질–GO term–증거 코드·출처·주석 시점 | 후보 간선–개별 근거 | 예측 제출 마감 이전 공개 주석/논문/온톨로지 |
| RP:CB | 논문–실험–효과–원/재실험 | 결정–관측 결과 및 반복 실험 | 사전 등록 보고서와 원 연구; 재실험 결과는 비공개 |
| VitaminC | case_id–claim–evidence–revision | 주장–문서 버전–근거 구간 | 개정 전 문서, 개정 후는 별도 단계 |
| WikiFactDiff | 주체–관계–객체의 old/new/static 변화 | 버전별 활성 사실과 후보 | 초기 덤프에 있는 사실, 공개 일자 |
| XOR-TyDi | 질문–검색 언어–답변 구간 | 질의–문서 관련성 판정 | 고정 Wikipedia corpus |
| TSVer | 주장–시계열–시간 구간–판정·근거 설명 | 측정 증거–질의의 단위/시점 조건 | 그 시점까지의 허용 시계열 및 관측 범위 |

원자료 규격 출처: https://geneontology.org/docs/go-annotation-file-gaf-format-2.2/ ; https://doi.org/10.1186/s13059-019-1835-8 ; https://elifesciences.org/articles/71601 ; https://huggingface.co/datasets/tals/vitaminc ; https://huggingface.co/datasets/Orange/WikiFactDiff ; https://nlp.cs.washington.edu/xorqa/ ; https://github.com/marekstrong/TSVer .

### 1.2 데이터 계약(제안)

다음 4개 시간을 분리한다. observation_time(실험/사건 시각), publication_time(외부 원자료 공개), available_time(우리 도서관의 이용 가능 일시), decision_time(후보 생성/검토 결정). 실제 파일의 수정일이나 DB 적재 날짜를 원 실험 시점으로 대입하지 않는다. 후속 DB에 추가된 이미 공개된 실험은 후속 새 실험과 다른 등급으로 기록한다. CAFA에서 새 논문뿐 아니라 지연 큐레이션으로 주석이 늘어나는 점, GO GAF의 주석 생성 날짜 정의를 참조했다. https://doi.org/10.1186/s13059-019-1835-8 ; https://geneontology.org/docs/go-annotation-file-gaf-format-2.2/

내보내기 파일의 최소 단위는 아래와 같이 제안한다.

| 파일 | 키와 필수 필드 |
|---|---|
| graph_manifest | snapshot_id, cutoff_utc, sha256, ontology_version, software_commit, parent |
| claims | claim_id@version, s,p,o, polarity, context_id, valid_interval, candidate_reason |
| evidence | evidence_id, origin_experiment_id, source_url, source_version/hash, location, observation/publication/available_time, evidence_type, license |
| erels | claim_id@version, evidence_id, adjudication_id, support/refute/insufficient/conflict, scope_match, assessor |
| qrels | meaning_id, query_id, language, document_id@version, relevance_grade, cutoff, assessor |
| transitions | claim_id, previous_version, new_version, action, timestamp, evidence_ids, reviewer, justification_sets |
| run | run_id, arm, seed, query_id, cutoff, answer, citations, latency_ms, model/config_hash |

독립 정답은 qrels(문서 관련성)와 erels(증거가 주장을 정당화하는지)를 별개로 저장한다. 관련 문서라도 반박하거나 범위가 불일치할 수 있다. 출처 연결은 근거의 독립성을 보장하지 않으므로 origin_experiment_id 또는 원 출처 계보 기준으로 중복 제거한다. 이 계약은 XOR의 질문–근거 구간과 VitaminC/TSVer의 주장–증거 판정 구조에서 착안했다. https://github.com/AkariAsai/XORQA ; https://github.com/TalSchuster/VitaminC ; https://aclanthology.org/2025.emnlp-main.1519/ .

## 2. (b,d) 독립적인 후속 관측을 가진 공개 자료

### 2.1 CAFA3: 실제 시간차 예측 대회 및 실험

[확립] Zhou 등(2019), The CAFA challenge reports improved protein function prediction and new functional annotations for hundreds of genes through experimental screens, Genome Biology 20:244. https://doi.org/10.1186/s13059-019-1835-8

CAFA는 기능이 충분히 주석화되지 않은 단백질을 먼저 제시하고 예측 제출을 마감한 뒤 이후 실험 주석이 늘어난 단백질을 평가한다. CAFA3는 2016–2017년 진행되었으며 별도의 실제 생물학 실험도 수행했다. 원 연구는 일부 평가의 개선에도 불구하고 세포 구성 요소 예측의 개선을 확인하지 못했다. https://link.springer.com/article/10.1186/s13059-019-1835-8

| 항목 | 입수·규모·조건 |
|---|---|
| 평가 자료 | Zhou, 2019, Supplementary data, Figshare v3: https://doi.org/10.6084/m9.figshare.8135393.v3 ; 모든 익명화 예측 결과와 보조 자료가 있다고 논문에 명시. Figshare 직접 페이지는 이번 조회에서 cache miss; 파일별 바이트와 별도 데이터 라이선스: not found. |
| Python 평가기 | Zhou, Gerten, Friedberg(2019), CAFA_assessment_tool v1.0-beta, 14.5 MB ZIP, https://zenodo.org/records/3401694 ; 소스 https://github.com/ashleyzhou972/CAFA_assessment_tool/tree/v1.0-beta . 논문은 GPLv3로 명시하고 Zenodo 화면은 Other(Open)로 표시하므로 실제 배포본 LICENSE 확인 후 적용. |
| MATLAB 평가기 | Jiang(2019), https://doi.org/10.5281/zenodo.3403452 ; 원 논문의 코드 설명 GPLv3. 설치·재실행 및 전체 파일 크기: not found. |
| 비교 교집합 | CAFA1/2 target과 CAFA3 benchmark의 공통 단백질 MFO 377, BPO 717, CCO 548개 서열(온톨로지별, 중복 가능). 전체 대회 표본 수가 아님. |
| 신규 실험 | C. albicans biofilm 관련 신규 240 genes, P. aeruginosa biofilm 532 genes 및 motility 403 genes. 서로 독립 유전자 수의 합으로 해석하지 않음. 연구는 1,000개 이상 유전자 신규 기능 주석을 보고. |

수치·대회 설계 출처: https://doi.org/10.1186/s13059-019-1835-8 ; https://escholarship.org/uc/item/0zt8n2q8 ; https://zenodo.org/records/3401694 .

[관행] No knowledge(NK)와 Limited knowledge(LK)를 나눈다. 후속 실험 주석을 얻기 전 해당 범주에 실험 주석이 없던 경우와 기존 실험 지식 일부가 있던 경우는 예측 난이도가 다르다. K102도 아무 증거 없는 후보, 다른 조건에서만 증거 있는 후보, 이미 확정된 다른 관계에서 유도한 후보를 분리해 채점할 수 있다. https://doi.org/10.1186/s13059-019-1835-8

[한계] 벤치마크는 후속에 실제로 주석이 붙은 단백질에 조건부로 구성되므로 미주석 전체를 거짓이라 할 수 없다. 논문 자체가 사전 공개됐던 Candida 주석 및 지나치게 일반적인 protein binding 단독 주석을 제외한 사례를 설명한다. 따라서 예측 마감일 뒤의 주석 날짜만으로 진정한 외부 미래 증거라고 선언하지 않는다. 신규 실험이 후보 생성자의 선택을 따라 수행될 수 있으므로 실험 대상을 선택하는 과정과 실험 판정을 구별한다. https://doi.org/10.1186/s13059-019-1835-8

[제안] GO의 날짜별 파일을 초기 G0와 후기 G1로 정하고, CAFA 제출 확률을 사전 후보에 연결한다. 신규 논문/실험의 원자료를 E1으로 별도 저장하며 논문 발행일, 실험일 및 주석 날짜를 교차 확인한다. 후보를 승인할 때는 evidence code, 적용 범위, 원 논문을 함께 확인한다. 실제 graph snapshot과 후속 실험 근거를 합칠 수 있는 재사용 경로로 우선순위 1. 단, K102에서 직접 가져온 레코드를 독립 심사한 결과는 not found.

### 2.2 GO Archive: 음성·상충·조건·옛 용어를 한 자료에 연결

[확립] GO Consortium(기원: Ashburner 등, 2000, Nature Genetics 25, 25–29, https://doi.org/10.1038/75556). 공식 아카이브에는 2004년 이후 온톨로지와 주석 기록이 있고 월별 릴리스 및 날짜 지정 파일을 이용할 수 있다. GO 데이터 제품은 CC BY 4.0이며 릴리스 날짜를 밝혀 인용한다. https://geneontology.org/docs/go-archives/ ; https://www.geneontology.org/docs/download-go-annotations/ ; https://geneontology.org/page/use-and-license .

[확립] GAF 2.2는 탭으로 나뉜 17개 필드를 사용한다. 핵심 열은 2 개체 ID, 4 관계(부정은 NOT 포함), 5 GO ID, 6 원 출처, 7 증거 코드, 13 분류군, 14 주석 날짜(YYYYMMDD), 15 작성 기관, 16 조건 확장, 17 개체의 특정 형태이다. 하나의 줄의 원 출처를 동일 문헌의 복수 ID와 혼동하지 않는다. 조건 확장의 쉼표는 AND, 파이프는 OR로 해석된다. https://geneontology.org/docs/go-annotation-file-gaf-format-2.2/

[확립] EXP 계열은 직접 실험적 근거를 포함하는 주석에 사용되며, 계산·계통·자동 주석과 구별된다. GO의 NOT은 조건부로 기능을 명시적으로 부정하며 음성 또는 결론 불충분 실험만을 이유로 자동 부여하지 않는다. 해결되지 않은 충돌 문헌이 있으면 동일 관계에 긍정과 NOT이 공존할 수 있다. 긍정은 일반화 방향, NOT은 특수화 방향의 추론에 관여한다. 이러한 전파 규칙은 GO의 의미론이며 K102의 임의 관계에 자동 복사하지 않는다. https://geneontology.org/docs/guide-go-evidence-codes/ ; https://geneontology.org/docs/go-annotations/

[확립] 용어 폐기 시 안정적 ID와 obsolete 표시가 남고, 가능한 경우 대체 용어를 제안한다. GO validation rule GORULE:0000020은 대체 ID가 있으면 수정하고 없으면 주석을 필터링하는 구현이다. 이것은 원 관계의 사실성 반박이 아니라 용어 체계 개정일 수 있다. https://geneontology.org/docs/ontology-documentation/ ; https://github.com/geneontology/go-site/blob/master/metadata/rules/README.md

입수: https://geneontology.org/docs/go-archives/ 및 https://geneontology.org/docs/faq/ 에서 날짜 고정 릴리스의 ontology/annotation 파일 다운로드. 2026-06-19 전후 파일 배치가 바뀌었다는 FAQ 경고를 반영하여 경로를 고정하지 않고 manifest를 작성한다. 오래된 아카이브의 일부 경로가 비활성일 수 있고, 과거 SPARQL 서비스에 의존하지 말아야 한다. https://geneontology.org/docs/faq/ ; https://geneontology.org/docs/go-archives/

규모: CAFA3 논문의 당시 UniProt-GOA 실험 주석 수는 2011년 259,785, 2014년 341,938, 2017년 434,973(주석 건수)이다. 전체 GO 노드/edge나 독립 실험 수가 아니다. 특정 현대 릴리스의 총 주석 수·NOT 수·압축 바이트: not found(직접 다운로드 집계 미수행). https://doi.org/10.1186/s13059-019-1835-8

[제안] 관계 키를 (DB, entity, relation, GO ID, taxon, extension, form)로 만들고 증거별 출처는 별도 유지한다. ontology의 old/new ID도 저장한다. 두 릴리스의 동일 개체에 대해 긍정 추가, NOT 추가, 조건 변경, 대체 용어, 단순 소실, 변경 없음의 표본을 층화 추출한다. GO 주석을 출처 연결이 있는 큐레이션 골드로 쓰되, 연구자 독립 심사가 필요한 경우 원 논문의 실험 조건까지 확인한다. 실제 GAF 파일의 NOT 사례 전수 검사 및 제조 적용 정확도는 not found.

### 2.3 BioGRID와 Negatome 2.0: 실험 링크 및 음성 대조군

[확립] Stark, Breitkreutz, Reguly, Boucher, Breitkreutz, Tyers(2006), BioGRID: a general repository for interaction datasets, Nucleic Acids Research 34:D535–539. https://doi.org/10.1093/nar/gkj109 ; https://downloads.thebiogrid.org/BioGRID/Release-Archive/ . 아카이브는 릴리스별 자료를 제공하고 MIT License로 학술·상업 사용이 가능하다. 예시 PSI MITAB ZIP: 5.0.262(2026-09-25 편집 완료) 177.21 MB, 5.0.263 178.04 MB(전체 종/실험 시스템의 상호작용 주석, 압축 크기). https://downloads.thebiogrid.org/BioGRID/Release-Archive/BIOGRID-5.0.262/ ; https://downloads.thebiogrid.org/BioGRID/Release-Archive/BIOGRID-5.0.263/

[한계] 배포처는 구버전에 오류·폐기·낡은 상호작용이 포함될 수 있으므로 최신 분석에는 사용하지 말라고 경고한다. 이 연구에서는 구버전 자체가 과거 정보 시점의 재생 대상이다. 증가한 레코드가 새 실험인지 기존 문헌의 새 등록인지 구분해야 한다. 전체 독립 실험 수, 버전별 참 양성/참 음성 수: not found. https://downloads.thebiogrid.org/BioGRID/Release-Archive/

[확립] Blohm, Frishman, Smialowski, Goebels, Wachinger, Ruepp, Frishman(2014), Negatome 2.0, Nucleic Acids Research 42:D396–400. https://doi.org/10.1093/nar/gkt1079 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC3965096/ . 연구진은 문헌에서 기계가 제안한 단백질 비상호작용 후보 2,134건을 검토해 단백질–단백질 895건과 단백질–화합물 119건을 주석화했다. 단순히 그래프에 없는 쌍을 음성으로 삼지 않고 실험 방법과 종을 기록했다. 구조에서 추출한 음성은 특정 구조/조건에 관한 것으로 해석한다. 잘 연구된 단백질에 편향된다는 제한도 원 논문에 있다.

입수 경로(원 논문 제시): http://mips.helmholtz-muenchen.de/proj/ppi/negatome . 논문과 PubMed/PMC 공개 전문은 확인했으나 구 배포 사이트의 현행 다운로드 성공, 데이터 자체의 라이선스, 파일 바이트, 전체 최신 버전 규모: not found. 논문 본문 재사용 조건을 DB 전체 라이선스로 대신하지 않는다. 보조 음성 자료로만 분류한다. https://pubmed.ncbi.nlm.nih.gov/24214996/

[제안] GO NOT을 1차 음성으로, 별도 원문과 출처가 연결되는 Negatome 사례를 2차 음성으로 사용한다. 단백질 상호작용에서조차 방법·종·구조 조건이 중요하듯 우리 설비 A→결함 B의 미관측을 보편적 부정으로 바꾸지 않는다. 출처가 동일하거나 분자/조건이 다르면 대조군으로 쓰지 않는다.

### 2.4 RP:CB: 후속 독립 실험 결과가 있는 공개 재현 패키지

[확립] Errington, Mathur, Soderberg, Denis, Perfito, Iorns, Nosek(2021), Investigating the replicability of preclinical cancer biology, eLife 10:e71601. https://doi.org/10.7554/eLife.71601 . 프로젝트는 원 연구를 반복할 계획을 먼저 심사받고 별도 실험을 수행했다. 재현 결과 메타분석 및 개별 실험 자료는 https://osf.io/e5nvr/ 및 https://osf.io/collections/rpcb/ ; 논문 모음 https://elifesciences.org/collections/9b1e83d1/reproducibility-project-cancer-biology .

| 수치 | 분모·해석 |
|---|---|
| 193개 실험, 53편 | 최초 선정 범위 |
| 50개 실험, 23편 | 완료된 반복 실험. 50/193=25.9% (본 보고서 계산) |
| 158개 독립 구분된 효과(원 긍정 136, 원 귀무 22) | 효과 단위, 논문/실험 내부의 상관을 무시하여 독립 표본 수로 간주하지 않음 |
| 188개 결과 | 일부 효과의 내부 반복까지 별개 결과로 셈 |
| 긍정 효과의 중앙값 85% 감소 | 해당 메타분석의 원 긍정 효과와 반복 효과 중앙값 비교; 제조에 그대로 적용 불가 |
| 193개 중 4개만 효과 크기·검정력 계산에 필요한 공개 자료 존재 | 최초 계획 모집단에서 자료 가용성; 전체 과학 연구의 공개율이 아님 |

출처: https://elifesciences.org/articles/71601 ; https://doi.org/10.7554/eLife.67995 ; https://pubmed.ncbi.nlm.nih.gov/34874005/ ; https://www.cos.io/rpcb .

접근 조건: eLife 원문과 공개 패키지 링크가 존재한다. 이번 OSF 페이지 직접 조회는 HTTP 403, 메타분석 파일별 크기와 전체 재배포 라이선스는 not found. 원문은 공개되어 있으나 다운로드 가능한 모든 외부 파일이 동일 라이선스라고 가정하지 않는다.

[한계] 원 연구 자료·시약·상세 절차가 부족해 많은 반복 실험이 미완료되었다. 미완료 실험을 실패(반박)로 코딩하면 표본의 선택·결측을 왜곡한다. 반복 효과의 변화도 절차 차이, 측정 분산, 조건·대상 차이를 검토해야 한다. 단일 공개 파일에서 원 그래프·후속 그래프가 제공되는 것은 아니므로 원 논문과 등록 보고서에서 초기 그래프를, 반복 결과에서 후기 증거 그래프를 자체 구성해야 한다. https://doi.org/10.7554/eLife.67995 ; https://doi.org/10.7554/eLife.71601 .

[제안] 원 연구에서 예상한 효과를 candidate claim으로 미리 동결하고 반복 연구 결과를 후속 증거로 부착한다. 미완료 143개(193−50, 자체 계산)는 사유별 missing/unassessed로 두며 반박 분모에 넣지 않는다. 효과 크기 기준, 반복 일치 기준, 조건 일치를 사전에 정한다. 논문 단위로 개발/검증을 분리한다. 직접적인 산업 효과 추정은 not found.

## 3. (b,d) 실제 그래프 변화·출처 철회·이력 질의

### 3.1 WikiFactDiff

[확립] Ammar Khodja, Béchet, Brabant, Nasr, Lecorvé(2024), WikiFactDiff: A Large, Realistic, and Temporally Adaptable Dataset for Atomic Factual Knowledge Update in Causal Language Models, LREC-COLING 2024, pp.17614–17624. https://aclanthology.org/2024.lrec-main.1532/

2021-01-04 및 2023-02-27 Wikidata 상태를 비교하여 new, obsolete, static을 분리하고, 대체·삽입·보존 및 인접 사실 검사에 활용한다. 원래는 언어 모델 지식 편집용이지 명시적 RDF 추론기나 현실 진실 평가용은 아니다.

| 입수 | 규모·라이선스·한계 |
|---|---|
| https://huggingface.co/datasets/Orange/WikiFactDiff | 조회한 데이터 카드에서 legacy subset 약 328k rows, 4개 subset 전체 846,439 rows, 421 MB; 전체와 legacy 판을 혼동하지 않음. 데이터 CC BY-SA 4.0. |
| https://github.com/Orange-OpenSource/WikiFactDiff | MIT 소스. 날짜를 바꾸어 두 Wikidata dump로 생성 가능. Ubuntu 22.04, conda, MongoDB 7.0.3 안내. |
| 동일 저장소 README | 원저자의 전체 빌드 예시: 32 CPU 코어, 128 GB RAM, SSD, 다운로드 이후 약 18시간, 저장 폴더 210 GB와 MongoDB 200 GB 필요. 이는 그 환경의 안내이며 우리 환경의 실측이 아님. |
| 평가 소스 | 기존 알고리즘에 대한 포함된 평가 루틴은 replacement 위주이고 entity 삽입·망각 등 모든 변화 유형을 평가하지 않는다고 명시. |

출처: https://huggingface.co/datasets/Orange/WikiFactDiff ; https://huggingface.co/datasets/Orange/WikiFactDiff/tree/main ; https://github.com/Orange-OpenSource/WikiFactDiff/blob/main/README.md

[한계] obsolete 객체가 실제 거짓이거나 새 객체가 최초 실험으로 증명됐다는 뜻이 아니다. 날짜에 유효한 이전 사실을 역사 질의에서 유지해야 한다. 영문 템플릿을 한국어 질의 독립 골드로 간주하지 않는다. 기존 학습 split 및 가변 데이터 카드가 미래 테스트를 오염할 수 있어 날짜·개체·관계 유형으로 추가 분리한다. 독립 증거/원실험 심사 및 실제 K102 성능: not found.

[제안] legacy 배포판의 작은 고정 표본으로 추가·대체·삭제·정적 주변 간선을 구축한다. dataset row와 원 Wikidata revision을 근거로 연결하되 독립 외부 관측이 없으면 status를 source-reported로 유지한다. 새/삭제뿐 아니라 주변 질의의 오염(bleedover)을 계측한다.

### 3.2 BEAR 및 OSTRICH: 과거 버전 질의를 직접 검증하는 벤치마크·도구

[확립] Fernández, Umbrich, Polleres, Knuth(2016), Evaluating Query and Storage Strategies for RDF Archives, SEMANTICS 2016. 공식 벤치마크: https://aic.ai.wu.ac.at/qadlod/bear.html ; 코드 https://github.com/webdata/BEAR (LGPL-3.0). 3가지 자료(A: Dynamic Linked Data Observatory, B: DBpedia Live, C: 오스트리아·독일 데이터 카탈로그 계열)와 질의 예제를 제공한다. 원 자료의 각 재배포 라이선스는 별도 확인 필요; 모든 변환본의 통일 데이터 라이선스: not found.

| 자산 | 공식 통계 및 다운로드 크기 |
|---|---|
| BEAR-A | 주별 58 snapshot; 처음 약 30 million triples, 마지막 약 66 million, 모든 버전에 공통 약 3.5 million. |
| BEAR-B | 2015년 8–10월 가장 자주 바뀐 100개 자원; instant 21,046 versions, hour 1,299, day 89. 첫/끝 트리플 33,502/43,907. |
| BEAR-B instant | 독립 전체 스냅숏 압축 12 GB, 변화분(CB) 16 MB, 변화시점 named graph(CBTB) 5.2 MB. |
| BEAR-B day | 독립 전체 스냅숏 32 MB, CB 1.1 MB, CBTB 1.4 MB(압축). |
| BEAR-B 변경률 | 공식 표의 평균 change ratio instant 0.011%, day 1.778%; 시간 집계 차이가 크다. 원 표의 지표 정의와 단위를 유지하며 아래 별도 제안 지표와 동일하다고 가정하지 않음. |

모든 표 수치·정답 파일 다운로드: https://aic.ai.wu.ac.at/qadlod/bear.html

[확립] BEAR 공식 페이지에서 특정 질의 패턴별 materialization, diff, version 결과 파일을 내려받을 수 있다. BEAR-A에는 컨텍스트 제거, 중복 제거 및 blank node의 skolem 처리라는 전처리가 있고, BEAR-B는 자주 변하는 자원을 일부러 선택했다. 순간 변경을 일별로 집계하면 중간에 추가되고 사라진 트리플이 없어질 수 있다는 공식 설명이 있다. https://aic.ai.wu.ac.at/qadlod/bear.html

[확립] Taelman, Vander Sande, Van Herwegen, Mannens, Verborgh(2018), Triple Storage for Random-Access Versioned Querying of RDF Archives, Journal of Web Semantics. https://rdfostrich.github.io/article-jws2018-ostrich/ ; https://github.com/rdfostrich/ostrich . OSTRICH는 버전별 triple pattern 질의를 제공하는 오픈소스 MIT 코드이다. 전체 SPARQL 엔진 대체나 claim-evidence 독립 판정기가 아니다. 현재 코드 크기, K102 장비에서의 실제 처리량·지연: not found. 상세 한계: BEAR 단일 triple-pattern/단일 graph 중심 workload가 모든 SPARQL 조인이나 named graph와 복합 diff를 대표하지 않는다는 후속 연구의 지적도 있다. https://doi.org/10.3233/SW-210434

[제안] 첫 실행은 BEAR-B day(CB 1.1 MB)로 하고, 이어 instant와 원본 질의 정답을 사용한다. 질의에 영향을 주는 일시적 승격·철회까지 즉시 이벤트 단위로 기록해야 할지 계측한다. 관측 대상은 사실의 과거 DB 상태이지 실제 증거의 진실이 아니다.

### 3.3 Retraction Watch/Crossref: 출처 무효화의 실제 공개 사건

[확립] Crossref 및 Center for Scientific Integrity, 2023년 공개 DB 인수·배포. 당시 공식 공지: Crossref 약 14k, Retraction Watch 약 43k, 겹침 제거 합집합 약 50k retractions. 이는 2023년 기준의 수치이지 현행 전체 데이터 행 수가 아님. https://www.crossref.org/blog/news-crossref-and-retraction-watch

- 입수: git clone https://gitlab.com/crossref/retraction-watch-data ; 매 작업일 업데이트되는 CSV와 저장소 이력을 이용한다. REST: https://api.crossref.org/v1/works?filter=update-type:retraction . 공식 문서: https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/ .
- 라이선스: Crossref의 Retraction Watch 데이터베이스는 CC0. 논문 초록·원문·외부 철회 공지의 저작권은 별도다. https://www.crossref.org/documentation/retrieve-metadata/
- 주요 열: OriginalPaperDOI/PubMedID, OriginalPaperDate, RetractionDOI/PubMedID, RetractionDate, RetractionNature, Reason. 정정·우려 표명·복원도 포함되지만 철회만큼 포괄적이지 않다. 최신 CSV 행 수·고정 파일 크기: not found(이 조사에서 전체 다운로드하지 않음).
- 알려진 결함: 원 DOI나 철회 공지 DOI가 결측될 수 있다. Crossref 공식 커뮤니티의 답변에 따르면 두 DOI가 모두 있는 관계를 API에 통합하며, 2026년 10월 설명 당시 원 DOI가 있지만 철회 DOI가 unavailable인 레코드가 1,100개 이상이었다. REST만 사용하면 이러한 자료를 놓칠 수 있다. https://community.crossref.org/t/rwdb-record-62686-10-33263-briac94-979986-retraction-recorded-in-retraction-watch-but-absent-from-crossref-metadata/16586

[한계] 원 논문을 철회한 사실은 논문의 증거 자격에 관한 이벤트이지 모든 개별 명제가 거짓이라는 의미가 아니다. CSV의 현재 행에서 이전 시점 상태를 사후 재구성할 때 실제 첫 입수 시점과 공지 날짜 차이를 고려한다. 원 출처의 공식 정정/철회문을 읽어 영향 범위를 독립 판정할 필요가 있다.

[제안] 문서 source-status 변경 이벤트를 만들고 해당 출처에만 의존하는 claim의 재검토를 유발한다. 별도 유효한 독립 증거는 유지한다. 우려 표명, 철회, 정정, 복원에서 다른 상태 전이 허용 여부를 실험한다. 전체 주장–개별 철회 공지의 독립 Erels는 not found.

## 4. (b,c) 독립적인 질의 및 주장–근거 판정을 위한 벤치마크

### 4.1 VitaminC: 거의 같은 문장이 한 단어·숫자·시간 변경으로 결론을 바꿀 때

[확립] Schuster, Fisch, Barzilay(2021), Get Your Vitamin C! Robust Fact Verification with Contrastive Evidence, NAACL-HLT 2021, 624–643. https://aclanthology.org/2021.naacl-main.52/ .

원 논문은 Wikipedia의 100,000개 이상 사실 수정과 합성 사례로 400,000개 이상 주장–근거 쌍을 보고한다. 저장소 README는 450,000개 이상, 확인한 배포 카드 전체는 488,904 rows, 256 MB, train 약 371k rows를 나타낸다. 논문 발표 수치와 현재 파일 행 수를 동일 판본 수치로 혼합하지 않는다. https://github.com/TalSchuster/VitaminC ; https://huggingface.co/datasets/tals/vitaminc .

- 입수: 공식 저장소의 fact verification JSONL 링크 또는 Hugging Face 배포판. 필드 case_id, unique_id, wiki_revision_id, label, claim, evidence, page, revision_type 등이 존재한다.
- 라이선스: https://github.com/TalSchuster/VitaminC/blob/main/DATA_LICENSE 는 원 Wikipedia 해당 문서 라이선스(확인 불가 시 CC BY-SA 3.0)를 설명한다. HF 카드 CC BY-SA 3.0. 코드 라이선스 별도 직접 확인: not found.
- 실험 보고: 저자들은 이 방식의 훈련이 적대적 사실 검증 정확도 10%, 적대적 NLI 6% 개선이라고 보고한다. 원 초록의 표기를 그대로 유지하고 상대 %인지 percentage point인지 여기서 임의 재해석하지 않는다. https://aclanthology.org/2021.naacl-main.52/

[한계] 판정 대상은 해당 버전의 텍스트가 주장을 지지하는가이다. Wikipedia 사실의 독립적 물리 측정이나 현실 진위까지 검증한 것은 아니다. 같은 case_id에서 근거 버전만 바뀐 사례를 train과 test로 분리하면 데이터 누출이다. 전체 원 논문 기반 독립 실험 검증 자료로 사용할 수 없다. 합성 및 실제 revision을 분리한다.

[제안] claim 상태를 추론하는 도구에서 과거/현재 버전의 evidence를 각각 주입하고 동일 문장에 대한 판정 변화를 측정한다. 주장의 수치 경계나 적용 연도가 미세하게 바뀌는 사례를 우선 회귀시험으로 사용한다. 6절에 실제 공개 row 기반 소형 실험을 포함했다.

### 4.2 TSVer: 시계열의 구간·수치 조건을 요구하는 주장

[확립] Strong, Vlachos(2025), TSVer: A Benchmark for Fact Verification Against Time-Series Evidence, EMNLP 2025, https://aclanthology.org/2025.emnlp-main.1519/ . 41개 팩트체크 조직에서 얻은 실제 주장 304개와 시계열 400개, 관련 시계열 시간 구간·판정·근거 설명을 제공한다. 판정 심사자 합의 Cohen κ=0.77. 논문에서 Gemini-2.5-Pro의 판정 accuracy 63.57, 근거 설명 Ev²R 48.63을 보고했다(논문의 0–100식 점수; 둘을 오류율로 동일시하지 않음). 표본은 제조 공정 계측이 아니라 여러 사회적 주제의 시계열이다. https://aclanthology.org/2025.emnlp-main.1519/

입수 및 코드: https://github.com/marekstrong/TSVer ; data/tsver_dev.jsonl, data/tsver_test.jsonl, time_series/csv, 관련 메타데이터 및 baseline. 저장소는 CC BY-SA 4.0 표기. 포함된 외부 시계열의 개별 배포 조건은 별도 확인. 파일별 압축 크기 및 전체 원자료에 대한 일괄 재배포 권한: not found.

[한계] 데이터 저자들은 LLM 지원 다단계 주석 절차를 사용했고, 실제 측정 시계열이 모든 가능한 경쟁 설명을 독립 실험으로 판정하는 것은 아니다. 합성 추가 주장 중 test에서 파생한 300건과 dev에서 파생한 100건을 구분하며 test 파생 합성 사례로 훈련하지 말라는 저장소 경고가 있다. https://github.com/marekstrong/TSVer

[제안] 센서값·시간 창·조건·비교 연산자를 evidence 범위로 함께 채점한다. 질의가 옳은 결론을 맞혀도 잘못된 기간·센서·분모를 인용하면 실패다. 예: 한 시뮬레이션 틱과 실시간 초를 구분하고, 서로 다른 레시피·공정 상태의 온도/압력 시계열을 같은 증거로 판정하지 않는다. 제조계수 범위와 실제 에러 감소 효과는 not found.

### 4.3 XOR-TyDi QA: 한국어 질문의 영어 근거 접근

[확립] Asai, Kasai, Clark, Lee, Choi, Hajishirzi(2021), XOR QA: Cross-lingual Open-Retrieval Question Answering, NAACL-HLT 2021. https://aclanthology.org/2021.naacl-main.46/ . 7개 비영어 언어의 약 40k 정보 탐색 질문을 기반으로 했고 동일 언어 답을 찾기 어려웠던 문제를 교차언어 검색으로 구성했다. 한국어가 포함된다. 관련 corpus는 다국어 Wikipedia와 영어이며, 별도 인간 번역 훈련자료 약 30k 질문을 제공한다. https://nlp.cs.washington.edu/xorqa/ ; https://github.com/AkariAsai/XORQA

입수: https://nlp.cs.washington.edu/xorqa/ 에서 v1.1 dev/test(질문만) 및 train 다운로드, https://github.com/AkariAsai/XORQA 의 GoldParagraph 자료, Wikipedia 2019-02-01 dump 안내, 한국어–영어 훈련 번역 자료 ko-en.zip 링크 이용. 데이터 CC BY-SA 4.0. 코드 라이선스 및 현행 모든 파일 바이트, 한국어 단독 질문 수/정답 단락 수: not found(파일 전수 집계 미수행).

[관행] XOR-Retrieve는 영어 증거에서 정답을 찾고 R@2kt 또는 R@5kt처럼 누적 검색 토큰 예산에서 정답을 포함하는 질의 비율을 측정한다. XOR-EnglishSpan과 XOR-Full은 정답 산출을 추가 평가한다. https://huggingface.co/datasets/akariasai/xor_tydi_qa/blob/main/README.md

[한계] gold passage는 관련 답을 제공하는 구간이지만 모든 관련/비관련 문서를 판단한 완전한 qrels는 아니다. 훈련용 oracle translation을 실제 시스템 평가에 제공하면 이점이 생긴다. 제조 구용어, 시점에 따라 바뀌는 지표의 정의 및 영어→한국어의 양방향 전문 검색은 별도 골드가 필요하다.

[제안] 영어 근거에 대한 한국어 질의 성능과 영문 질의 성능의 차이를 측정하고, 번역 동치성 및 오래된 용어의 현재 정의와 과거 정의를 사람이 따로 판단한다. 동일 의미 질의를 서로 다른 독립 샘플로 부풀리지 않는다.

### 4.4 공개 평가 실행 도구와 도입 방법

| 도구/자료 | 입수·라이선스·범위 | 제한 |
|---|---|---|
| trec_eval | https://github.com/usnistgov/trec_eval ; https://github.com/usnistgov/trec_eval/blob/main/LICENSE.md . NIST 사용·복제·배포 허용 고지 및 무보증. qrels/run의 검색 지표 계산. | 사람의 relevance 판단은 별도, 미판정 자료 처리 방식·버전 고정 필요. 크기 not found. |
| pytrec_eval | Van Gysel, de Rijke(2018), SIGIR, https://github.com/cvangysel/pytrec_eval ; MIT wrapper, trec_eval 별도 조건; Python 패키지 https://pypi.org/project/pytrec-eval/ . | Python 개발 헤더/NumPy/SciPy 요구, 구현 및 설치 환경 고정. 바이트·K102 실행 성능 not found. |
| CAFA tool | https://doi.org/10.5281/zenodo.3401694 ; 14.5 MB, 논문 GPLv3 설명. | 생물학 계층·coverage 가정, 일반 산업 그래프의 인과 판정 도구가 아님. |
| BEAR | https://github.com/webdata/BEAR ; LGPL-3.0 코드, 데이터/쿼리 https://aic.ai.wu.ac.at/qadlod/bear.html | version query의 정확도·용량·시간, 현실 참값 아님. |
| OSTRICH | https://github.com/rdfostrich/ostrich ; MIT. | triple pattern용, 복합 추론/명시 claim 상태 기능은 별도 구현. 코드 크기 not found. |

K102 권장: 원 도구는 수정하지 않고 고정된 입력 및 결과 비교를 위한 adapter를 만든다. 원 데이터와 변환 산출물의 출처·라이선스를 별도로 보관한다. 저장소 명성이나 공개 코드 존재 자체를 재현 성공으로 취급하지 않는다.

## 5. (b,c,e) 공통 지표 및 수치 이전의 한계

아래 수식은 명시된 공개 프로토콜에서 착안한 K102 평가 정의 또는 집합의 정의이다. 특정 논문의 수식과 동일하다고 주장하지 않는 것은 [제안]으로 표기했다.

### 5.1 그래프의 변경·시점 질의 정확성

[제안] 동일 스키마 및 정규화된 ID 아래에서 버전 t의 그래프를 G_t라 할 때

$$
A_t=G_{t+1}\setminus G_t,\quad D_t=G_t\setminus G_{t+1},\quad K_t=G_t\cap G_{t+1}
$$

$$
J_\Delta(t)=\frac{|A_t|+|D_t|}{|G_t\cup G_{t+1}|}.
$$

A는 추가 트리플 집합, D는 삭제 트리플 집합, K는 공통 트리플 집합; |.|의 단위는 중복 제거한 트리플 수. J는 합집합이 비지 않을 때 0–1 무차원 비율이다. 메타데이터가 바뀐 동일 주장 ID는 새 원자 간선/삭제로 잘못 집계하지 않도록 claim 버전 diff를 별도로 기록한다. 이 J 정의를 BEAR의 공식 change ratio와 동일시하지 않는다. BEAR의 archive/diff 프로토콜: https://aic.ai.wu.ac.at/qadlod/bear.html .

[제안] 답 집합 R_i와 독립 고정 골드 T_i에 대해

$$
P_i=\frac{|R_i\cap T_i|}{|R_i|},\quad Rcall_i=\frac{|R_i\cap T_i|}{|T_i|},\quad
F1_i=\frac{2P_i Rcall_i}{P_i+Rcall_i}.
$$

분모가 0인 경우의 규칙을 사전등록한다(두 집합 모두 비었으면 exact-match=1; F1의 빈집합 처리 별도 명시). 집합 원소는 반환된 ID/값이며 수치값은 허용 오차 및 단위 정규화 후 비교한다. 시간/변경 질의의 exact-match = Σ_i 1[R_i=T_i]/N_q; N_q는 고정 질의 수. 쿼리 결과에 없는 트리플이 현실 거짓이라는 뜻이 아니라 명시된 archive query 정답에 대한 판정이다. 관련 공개 결과 자료: https://aic.ai.wu.ac.at/qadlod/bear.html .

### 5.2 시간차 증거의 추정량

[제안] t0 후보 집합 H를 동결한다. M_i=1이면 후속 시점에 적격 독립 증거로 판정할 수 있음, 그렇지 않으면 0. L_i∈{S,R,U,C}는 지지, 반박, 정보 불충분, 상충. P_i는 후보 우선순위 점수(확률로 보정했을 때만 0–1 확률). N=|H|, N_j=Σ_i M_i.

$$
\mathrm{coverage}=\frac{N_j}{N},\qquad
\mathrm{promotion\ precision}=\frac{\sum_i M_i1[\hat L_i=S\land L_i=S]}{\sum_i M_i1[\hat L_i=S]}.
$$

이 분모는 판정된 승격 수이고 미판정 승격의 개수를 따로 보고한다. 미판정 후보에 모두 성공 또는 모두 실패의 양 극단을 가정한 민감도 범위를 계산할 수 있다. 확정된 양성뿐 아니라 독립적으로 판정 가능한 음성/상충을 넣는다. CAFA3처럼 후속 주석된 후보에 제한한 값은 모든 미관측 관계의 정확도가 아니다. 관련 실제 평가 구조: https://doi.org/10.1186/s13059-019-1835-8 ; RP:CB 결측의 사례 https://doi.org/10.7554/eLife.67995 .

간단한 미판정 민감도: 승격한 후보 N_p개 중 적격 참 양성 T_p개, 적격 반박/상충 등 실패 F_p개, 결과 미확정 U_p개이면 N_p=T_p+F_p+U_p이고, 이진 성공 여부가 결국 확정된다고 가정한 극단 범위는

$$
T_p/N_p \le p_{\rm success} \le (T_p+U_p)/N_p.
$$

상충을 실패로 셀지 별도 클래스인지 사전에 고정한다. 무차원 범위는 결측의 크기를 드러내는 기술적 경계이지 확률적 신뢰구간이 아니다.

### 5.3 시계열 주장·조건 및 교차언어 검색

[제안] 물리량 x(t)와 기준 y(t)의 비교를 주장으로 만들 때 기준 단위를 맞춘다. 기간 [a,b], 관측 시간 간격 Δt_j(초), 관측값 x_j(예: K, Pa, g/s)라 하면

$$
\bar{x}_{[a,b]}=\frac{\sum_{j\in W}x_j\Delta t_j}{\sum_{j\in W}\Delta t_j}, \qquad
\Delta_\% =100\frac{x_B-x_A}{x_A}\quad (x_A\ne0).
$$

W는 해당 기간의 적격 관측 인덱스; 시간 가중 평균의 분모는 총 관측 노출 시간(초)이며 결과 단위는 x와 동일. 시계열의 보간·부분 구간·누락 처리와 단위 변환을 사전에 지정한다. Δ%는 기준 대비 상대 변화이며, 예를 들어 비율끼리 직접 뺀 percentage point와 구별한다. TSVer의 시간 구간과 판정/설명 자료를 이용해 이 같은 연산이 맞는지 검증할 수 있으나 해당 논문의 공식 수식으로 인용하는 것은 아니다. https://aclanthology.org/2025.emnlp-main.1519/

XOR-Retrieve의 토큰 예산식에 대응하는 [관행] 정의:

$$
R@B=\frac1{N_q}\sum_{i=1}^{N_q}1[\text{골드 정답 구간이 검색한 첫 B 토큰 안에 있음}].
$$

B는 토큰 수(예 2,000 또는 5,000), N_q는 질의 수, 결과는 무차원. 실제 데이터 제공 평가 스크립트의 문자열 정규화와 tokenizer를 고정한다. 출처: https://huggingface.co/datasets/akariasai/xor_tydi_qa/blob/main/README.md .

[제안] 별도 문서 qrels에서는 nDCG@k를 사용하고 claim-evidence 판정으로 대체하지 않는다.

$$
DCG@k=\sum_{j=1}^{k}\frac{2^{rel_j}-1}{\log_2(j+1)},\quad nDCG@k=DCG@k/IDCG@k.
$$

rel_j는 j번째 문서의 사전 정의된 비음수 관련성 등급, IDCG는 동일 등급으로 이상적인 순위의 DCG, k는 문서 수. 결과는 무차원, IDCG=0은 별도 규칙. 구현별 gain/discount 설정을 고정한다. 도구의 근거: https://github.com/usnistgov/trec_eval ; https://github.com/cvangysel/pytrec_eval . 풀 밖 미판정 문서를 무관련으로 처리한 평가와 판정 완료 표본 평가를 구별한다.

### 5.4 주장 상태 갱신에 따른 질의 오류

$$
E_Q(a,t)=\frac{1}{N_q}\sum_i1[\hat y_{i,a,t}\ne y_{i,t}]
$$

[제안] i는 고정 의미군, a는 비교 팔, t는 정보 컷오프; y는 독립 정답, hat y는 시스템 답. 오류율 무차원, 100을 곱하면 %. 한국어·영어 양 방향은 별도 언어층 성능과 의미군 평균을 같이 보고한다. 거짓 승격 오류(FP), 잘못된 철회(FN), 잘못된 조건 확장, 근거 미첨부, 과거 시점 미래 정보 유입을 각각 계산한다. 동일 query의 모든 재조회가 독립 표본은 아니다.

[제안] 주장의 후속 판정을 텍스트로만 맞춘 경우와 적격 근거까지 반환한 경우를 구별한다. y는 데이터베이스의 단일 트리플 존재만이 아니라 명시 부정, 미결, 상충을 포함한다. U가 정답인 경우 부재를 선언한 것이 아니라 정해진 증거 집합에서 불충분한 것임을 기록한다. VitaminC 판정, TSVer 근거 구간, GO NOT 규격의 결합에서 착안했다. https://aclanthology.org/2021.naacl-main.52/ ; https://aclanthology.org/2025.emnlp-main.1519/ ; https://geneontology.org/docs/go-annotations/ .

### 5.5 이전 가능한 범위와 이전 불가능한 수치

| 관측된 수치 | 직접 사용 가능한 조건 | K102에 직접 이식할 수 없는 것 |
|---|---|---|
| CAFA3 공통 비교 377/717/548 단백질 | 해당 온톨로지와 마감일·평가 교집합 | 제조 관계의 신뢰 확률 |
| GO 실험 주석 259,785→434,973(2011→2017) | 해당 자료의 주석 증가량 | 실험 수, 부정 비율, 원인 관계의 확률 |
| BEAR-B 일별/즉시 버전 89/21,046 | 해당 100개 DBpedia 자원의 버전 아카이빙 | 우리 그래프 변경률 및 저장 효율의 절대값 |
| VitaminC 488,904 rows | 조회한 배포판의 claim–evidence 규모 | 독립 물리 실험 수, 실제 논문의 사실률 |
| TSVer κ 0.77, 판정 63.57 | 해당 심사/시계열 평가 분포 | 제조 한국어 심사 합의율, 자동 승격 한계 |
| XOR 약 40k 질문 | 7개 비영어 언어 및 영문 corpus | 한국어 전문 용어의 양방향 검색 정확도 |
| RP:CB 50/193 완료 | 선정된 원 실험의 반복 가능성 | 모든 제조 실험의 반복 성공률 |

출처: https://doi.org/10.1186/s13059-019-1835-8 ; https://aic.ai.wu.ac.at/qadlod/bear.html ; https://huggingface.co/datasets/tals/vitaminc ; https://aclanthology.org/2025.emnlp-main.1519/ ; https://aclanthology.org/2021.naacl-main.46/ ; https://doi.org/10.7554/eLife.67995 .

K102의 최적 승격 threshold, false promotion 허용 비율, 관계별 음성 prevalence, 한국어/영어 검색 오류율, 실제 전이당 검토 비용, 물리 효과의 유효 범위: 모두 not found. 공개 자산으로 시험 방식은 가져올 수 있지만 해당 수치는 독립 제조 관측으로 추정한다.

## 6. (e) 재현 비교 1: 공개 VitaminC 행을 이용한 실제 데이터 기반 소형 시험

### 6.1 실험 계약 및 실제 레코드

기존 K102 보고서는 임상 연구 예제를 썼으므로 이번에는 다른 자료를 사용했다. 출처: https://huggingface.co/datasets/tals/vitaminc (dataset viewer에서 실제 row ID 및 label 확인), 데이터 생성 논문 https://aclanthology.org/2021.naacl-main.52/ . 다음은 논문/위키의 객관적 수치를 이 보고서가 재확정하는 것이 아니라 공개 데이터의 claim–evidence 판정 재현이다.

두 revision group을 선택했다. 개발군 Manchester(case_id 5ec5598dc9e77c000842c3cd, wiki_revision_id 925488060), 별도 보류군 Defy Media(case_id 5ec7d50dc9e77c00084418c7, wiki_revision_id 567579153). 둘 다 공개 train viewer에서 확인한 행이므로 **공식 test split 또는 미래 블라인드 검증이 아니다**. 개발/보류를 이 실험에서만 분리하고 동일 case_id 내 모든 행을 같이 사용한다. 실제 revision의 정밀 publication/availability timestamp: not found. 이 사례의 t0/t1은 데이터의 앞/뒤 근거 슬롯이다.

| ID | 한국어 의미 질의(영어 원 claim의 의미 요약) | t0 근거에 대한 데이터 골드 | t1 근거에 대한 데이터 골드 |
|---|---|---|---|
| m17 / dev | 2017년 인구 540,000 초과이며 5위인가? | S: 545,500, 5위, 2017년 | U: 다른 연도만 언급 |
| m18 / dev | 2018년 인구 540,000 미만이며 4위인가? | U: 다른 연도만 언급 | S: 534,982, 4위, 2018년 |
| reach_lt / hold | 월간 순 방문자 수가 100 million 미만인가? | U: 95 million 초과라는 하한만 있음 | R: 221 million 초과라는 하한 |
| reach_gt / hold | 월간 순 방문자 수가 100 million 초과인가? | U: 95 million 초과라는 하한만 있음 | S: 221 million 초과라는 하한 |

각 case의 _1, _2, _3, _4 suffix 행이 표의 질의1×근거0, 질의1×근거1, 질의2×근거0, 질의2×근거1에 대응한다. 원 공개 라벨 SUPPORTS/REFUTES/NOT ENOUGH INFO를 S/R/U로 매핑했다. 위 숫자와 단위(인구 명, 순 방문자 명/월, million=10^6)는 해당 데이터의 텍스트를 표현한 것이고 별도 인구통계 실측치의 정확성을 주장하지 않는다. 원문에 서로 다른 기업 명칭 표현이 있으며 본 소형 예제에서는 데이터의 비교 범위를 따른다. 실제 제조 적용 때는 조직 변경/명칭과 지표 분모 일치를 독립 검토해야 한다. 출처: https://huggingface.co/datasets/tals/vitaminc .

중요: Manchester의 t1 m17=U는 t1 passage가 이전 연도 정보를 포함하지 않는다는 판정이다. 축적한 역사 문헌 전체를 검색하는 질의에서 m17을 U로 덮어쓰라는 뜻이 아니다. 역사 질의의 경우 old evidence를 명시해 참조해야 한다. Defy 사례에서 U→S 승격과 U→R 기각을 평가하고, Manchester에서 S→U는 주어진 증거 슬롯에서 지지가 없어지는 것을 의미할 뿐 현실의 과거 사실 철회가 아니다. 철회 시 대체 독립 근거를 보존하는 별도 회귀시험을 아래에 둔다.

### 6.2 비교 팔과 규칙

| 팔 | 동작 |
|---|---|
| B0 closed | 현재 적격 근거가 부족한 모든 경우 R로 닫음 |
| B1 eager | 근거 부족인 후보를 S로 먼저 확정. 명시 반박이 있으면 R로 갱신하지만 새 근거에서 부족하면 S를 반환 |
| B2 overwrite | S/R/U를 구분하되 최신 근거만 보관하여 과거 조회에도 최신 결과를 반환 |
| B3 versioned | 근거 버전과 S/R/U 상태를 보존하는 사실 장부, 별도 주장 객체 없음 |
| C claim | 미결 후보 객체 및 상태 전이, 근거 버전 보존; 이 작은 입력에서는 B3와 동일 판정 규칙 |

모든 팔에서 같은 정규화된 숫자와 날짜, 비교 규칙을 이용한다. 영어 원 데이터의 의미에 맞게 수치 범위와 조건을 수동 정규화했다. 검색/LLM이나 자연어 파서는 실행하지 않았다. 날짜가 다르면 U, 알려진 수치가 비교식을 만족/반박하면 S/R, 불충분한 하한만 있으면 U. 예를 들어 x>95는 x<100을 증명하지도 반박하지도 않는다. x>221은 x<100을 반박한다. 이 논리 단위는 현실 진실이 아니라 해당 증거가 주장에 충분한가이다.

### 6.3 재현 코드와 집계

아래 Python 표준 라이브러리만 사용하는 코드로 재현 가능하다. 이번 대화에서 동일한 rule과 골드 배열을 사용한 JavaScript 등가 계산을 실행했다. Python 코드 자체는 별도 실행하지 않았다. 골드 라벨은 원 배포판에서 확인했으며 새 심사자가 따로 판정하지 않았다.

~~~python
# K102 data viewpoint: deterministic replay, not a model benchmark.
# Rows from https://huggingface.co/datasets/tals/vitaminc
# m: 5ec5598dc9e77c000842c3cd; reach: 5ec7d50dc9e77c00084418c7
gold = [
    ("dev",  "m17",      "S", "U"),
    ("dev",  "m18",      "U", "S"),
    ("hold", "reach_lt", "U", "R"),
    ("hold", "reach_gt", "U", "S"),
]
def decide(q, t):
    if q in ("m17", "m18"):
        yr, pop, rank = [(2017, 545500, 5), (2018, 534982, 4)][t]
        target = 2017 if q == "m17" else 2018
        if yr != target:
            return "U"
        ok = (pop > 540000 and rank == 5) if q == "m17" else (
            pop < 540000 and rank == 4)
        return "S" if ok else "R"
    # The evidence states a strict lower bound, not an exact value.
    lower = [95, 221][t]  # million unique visitors per month
    if q == "reach_lt":
        return "R" if lower >= 100 else "U"
    if q == "reach_gt":
        return "S" if lower >= 100 else "U"
    raise ValueError(q)

def predict(arm, q, t):
    y = decide(q, t)
    if y == "U":
        return {"closed": "R", "eager": "S"}.get(arm, "U")
    return y

for arm in ("closed", "eager", "overwrite", "versioned", "claim"):
    errors = []
    for split, q, g0, g1 in gold:
        replay_t = 1 if arm == "overwrite" else 0
        errors.append((split,
            int(predict(arm,q,0) != g0),
            int(predict(arm,q,1) != g1),
            int(predict(arm,q,replay_t) != g0)))
    total = [sum(e[i] for e in errors) for i in (1,2,3)]
    hold = [sum(e[i] for e in errors if e[0]=="hold") for i in (1,2,3)]
    print(arm, total, hold)

# Independent alternative-justification regression (synthetic fixture).
# A derived answer stays supported if any admissible support set survives.
def active(justifications, available):
    return any(set(j) <= set(available) for j in justifications)
J = [{"source_a", "rule"}, {"source_b", "rule"}]
assert active(J, {"source_a", "rule"})
assert not active(J, {"rule"})
assert active(J, {"source_b", "rule"})
~~~

| 팔 | t0 오류(4 질의) | t1 오류(4 질의) | t1 이후 t0 재조회 오류(4 질의) | holdout 오류(각 2질의; t0/t1/replay) |
|---|---:|---:|---:|---|
| B0 closed | 3/4 | 1/4 | 3/4 | 2/0/2 |
| B1 eager | 3/4 | 1/4 | 3/4 | 2/0/2 |
| B2 overwrite | 0/4 | 0/4 | 4/4 | 0/0/2 |
| B3 versioned | 0/4 | 0/4 | 0/4 | 0/0/0 |
| C claim | 0/4 | 0/4 | 0/4 | 0/0/0 |

출처: 위 공개 VitaminC row의 라벨 및 본 보고서의 계산, https://huggingface.co/datasets/tals/vitaminc . t0/t1/replay의 분모는 네 의미 질의, 보류군은 두 의미 질의. 동일 case 내부 질의 및 시점 재조회는 상관된다. 합성 alternative-justification fixture는 외부 데이터 결과가 아닌 회귀시험 예시다.

**결과 해석:** 후보를 강제 확정/부정하지 않는 것과 버전 보존의 필요성을 보여주는 소형 기능 시험이다. B3와 C는 모든 오류에서 동률이다. 별도 claim 객체가 추가로 질의 정확도를 높인다는 결론은 이 시험으로 지지되지 않는다. 판정 규칙이 원자료의 수치 구간을 직접 이용하도록 작성되었고 case도 공개 train에서 수동 선택했기 때문에 모델 일반화, prospective 시험, 독립 심사자의 한영 질의 관련성 평가가 아니다. 공식 held-out split 접근은 이번 브라우징에서 실패했다. 정식 독립 평가 결과 not found.

## 7. (d,e) 재현 비교 2: 후속 독립 관측 및 실제 도서관에 대한 본 실험 계획

### 7.1 공개 데이터에서 세 종류의 정보 변화 경로

[제안] 아래는 아직 실행하지 않은 재현 실험 설계이다.

| 실험 팩 | 초기 상태 | 후속 증거와 독립 골드 | 사전 제외·보류 조건 |
|---|---|---|---|
| P1: GO/CAFA | 제출 시점 이전 annotation + ontology, 후보 예측 | CAFA 새 실험 주석, 실험 논문 및 Figshare 자료 | 마감 이전 공개 연구의 단순 후속 적재, 조건/분류군 불일치 |
| P2: RP:CB | 원 연구의 주장 및 Registered Report, 원 측정 | 다른 연구팀의 반복 실험 결과 및 효과 | 미실행/자료 부족을 R로 코딩 금지; 다른 실험 조건은 conflict/unknown 가능 |
| P3: BEAR/WikiFactDiff + Retraction Watch | 고정 graph/문헌 버전 | 실제 변경 기록 또는 별도 출처 철회 이벤트 | 편집·출처 무효화 자체를 사실 반박으로 판정 금지 |
| P4: VitaminC/TSVer/XOR | 고정 텍스트, 시계열, 질문 언어 | 데이터의 공개 라벨, 구간 및 정답 passage | 동일 case/document/source를 split 간 중복하지 않음 |

원자료 URL: https://doi.org/10.1186/s13059-019-1835-8 ; https://doi.org/10.6084/m9.figshare.8135393.v3 ; https://geneontology.org/docs/go-archives/ ; https://doi.org/10.7554/eLife.71601 ; https://aic.ai.wu.ac.at/qadlod/bear.html ; https://huggingface.co/datasets/Orange/WikiFactDiff ; https://gitlab.com/crossref/retraction-watch-data ; https://huggingface.co/datasets/tals/vitaminc ; https://github.com/marekstrong/TSVer ; https://github.com/AkariAsai/XORQA .

CAFA 재현용 절차: 마감일 T0, 평가 날짜 T1 및 원 예측과 정답 파일의 sha256을 기록한다. 원 연구의 날짜·릴리스에 맞는 GO ontology/GAF 및 대회 prediction과 benchmark를 다운로드한다. GAF parser는 주석 행의 polarity·relation·context·reference를 분리한다. 두 스냅숏 사이 변화량을 계산하고 후속 실험 주석 후보만 추출한다. 원 논문 발행 시점을 독립 확인하고 T0 이후의 원 관측/실험과 기존 실험의 새 큐레이션을 다른 층에 둔다. 후속에 NOT 또는 모순 근거가 없는 후보에 음성 골드를 강제로 만들지 않는다. 별도 대조군은 GO NOT/Negatome 중 조건 일치 및 독립 원자료 심사를 받은 사례만 포함한다. 실제 다운로드·전체 해시·실행 결과 not found.

### 7.2 도서관의 독립 심사 및 실험 팔

[제안] 각 관계 유형별 후보 발생 모집단을 미리 고정한다. 후보 생성 모델과 gold를 만드는 독립 심사자에게 서로 다른 권한을 준다. 2명의 심사자에게 시스템 출력·추천 상태를 숨기고 qrels/erels를 작성하게 한 뒤, 불일치에 대해서만 제3 심사 또는 문서화된 합의를 사용한다. 실제 독립 심사자는 이번에 모집하지 않았다. 공개 자료의 annotation과 내부 전문 심사 결과를 별개 파일로 관리한다.

문서 관련성은 0 무관련/1 부분 관련/2 직접 관련의 예시 등급으로, 근거 방향은 S/R/U/C로 따로 정의한다. 서로 다른 쿼리/라벨을 단일 정확도로 섞지 않는다. 해당 심사 등급은 사용자가 정한 표준이 아니라 본 제안이다. 참고 공개 프로토콜: https://aclanthology.org/2021.naacl-main.46/ ; https://aclanthology.org/2021.naacl-main.52/ ; https://aclanthology.org/2025.emnlp-main.1519/ .

개발 자료와 보류 자료의 분할 단위는 원 연구/실험 계보, subject group, 의미군, 시점 중 가장 큰 공유 정보의 군집으로 한다. 고정 보류 시험은 이후 실제 시뮬레이션의 새 판/정책/버전 또는 독립 실험으로 한다. 예를 들어 특정 레시피의 센서–원인–조치 후보를 동결하고 다른 원 실험에서 동일 조건으로 조치 효과를 측정한다. 같은 시뮬레이션의 출력과 이를 요약한 여러 보고서는 독립적인 현실 검증이 아니다.

실험 팔은 B0/B1을 약한 부정/자동 삽입 대조군으로 유지하되 의사결정에는 가장 강한 B3(양·음·미결 및 출처를 저장하는 버전형 사실 장부) 대비 C를 주 기준으로 사용한다. 동일 검색기, 후보 추출기, 자료, 심사비용 및 실행 예산을 유지한다. C의 별도 candidate queue, 대안 근거 표시, 영향도 검사 같은 기능을 하나씩 제거하는 ablation을 수행한다. 후보를 저장한다는 이유만으로 다른 팔에 없는 미래 증거를 C에 제공하지 않는다.

### 7.3 결과 평가 및 반증 계약

[제안] g는 의미·원 출처 군집, N_g는 독립 군집 수, L_{g,a}는 동일 질의 세트의 평균 오류(무차원). C와 B3 차이는

$$
d_g=L_{g,C}-L_{g,B3},\quad
\hat\Delta=\frac1{N_g}\sum_g d_g .
$$

음수는 C가 오류를 줄였다는 뜻이다. 동일 군집 안에서 연관된 두 언어, 질의 여러 개, 승격 이전/이후 응답을 함께 재표집하는 군집 짝 bootstrap으로 불확실성을 추정한다. 군집 수가 충분하지 않으면 기술통계만 보고한다. 실제 심사 비용 및 독립 사례 수가 불명확하므로 사전에 결정할 실질 개선폭 δ, 허용 오승격율 α, 최대 검토 지연 τ의 제조 적용값: not found.

| 검증 항목 | 제안 방식이 실패 또는 미입증인 결과 |
|---|---|
| 질의 오류 감소 | 사전 지정 δ>0에 대해 C−B3의 신뢰구간 상한이 −δ 이하임을 보이지 못하면 실질 우위 미입증. 신뢰구간 전체가 0 이상이면 오류 감소 주장을 반박하는 결과. |
| 오승격 | 독립 음성 및 미결 사례의 오승격이 기준 계약을 초과하거나 B3보다 악화 |
| 재검토·철회 | 해당 주장만 유효 근거로 가진 파생 결론이 계속 활성화되거나 별도 대체 근거가 있는 결론까지 제거 |
| 과거 재현 | 후기 증거가 입력된 뒤 동일 cutoff의 as-known-at 결과가 달라짐 |
| 조건·용어 | 옛 개념 ID가 단순히 이름이 비슷한 새 정의로 치환되거나 조건/단위가 무단 확대됨 |
| 판단 보류 남용 | U 비율만 늘려 오류를 회피하고 실제 확정 가능한 질의 coverage 또는 evidence recall 악화 |
| 독립성 | 후속 논문, 최신 스키마/사전, 생성 모델의 gold가 초기 정보에 유출되거나 동일 원 실험을 독립으로 중복 집계 |
| 실용성 | B3 대비 심사 시간·지연·저장 증가가 사전 계약을 위반. 별도 주장 객체의 비용 대비 효익 미입증 |

본 표는 K102의 반증 설계 제안이며 공개 데이터에서 산업 성능을 확인했다고 주장하지 않는다. 위 6절에서 이미 C와 B3의 동률이라는 작은 반례(추가 객체가 항상 필요한 것은 아님)를 확인했다. 독립 데이터 사용의 근거: CAFA3 https://doi.org/10.1186/s13059-019-1835-8 ; 독립 실험 RP:CB https://doi.org/10.7554/eLife.71601 ; 역사 질의 BEAR https://aic.ai.wu.ac.at/qadlod/bear.html .

## 8. 실행 우선순위, 입수·라이선스 확인 및 조사 한계

[제안] 다음 3단계로 도입한다.

1. 저비용 회귀시험: VitaminC의 고정 case, BEAR-B day 및 GO GAF 샘플. qrels와 erels의 분리, 과거 조회, NOT/obsolete, 후보의 활성 뷰 격리 및 대체 근거 유지 검사.
2. 범위·언어 시험: TSVer 시간 구간 및 XOR 한국어→영어 검색, WikiFactDiff static-neighbor 대조군. 정답과 개념 ID/단위, split hash를 별도 버전으로 저장.
3. 실제 미래 증거 검증: CAFA3+GO의 실험 주석 및 RP:CB 독립 반복 데이터를 결합한 소형 외부 실험을 수행한 후 내부 판/시뮬레이터의 실제 보류 시나리오에서 B3와 C를 비교. 정답과 실행 코드 및 판정 계약을 잠근다.

입수 검증 원칙: 데이터 카드의 버전 및 SHA256, 취득 일시, 원 URL, 원 데이터 및 파생 데이터의 라이선스, 원 논문 DOI/PMID, 파일별 바이트, code commit, seed, parser/model version, 누락 및 제외 사유를 manifest로 보관한다. 다음은 이 조사에서 확인하지 못한 구체적인 항목이다.

- 한국어·영어 질의와 버전별 제조 의사결정 그래프, 누락 후보, 독립적인 후속 실험/철회, 독립 Qrels와 Erels를 모두 포함한 단일 공개 벤치마크: not found.
- CAFA Figshare 실제 파일 목록·용량·데이터 라이선스(직접 페이지 cache miss), RP:CB OSF 파일별 용량·라이선스(403), Negatome의 오래된 배포 URL에서 현재 파일 다운로드 성공·DB 라이선스: not found. 공개 논문과 배포 링크의 존재 및 문서에 명시된 통계는 확인했으나 개별 패키지를 실제 확보했다고 주장하지 않는다.
- GO/Retraction Watch 등 가변 DB의 특정 최신 릴리스에 대한 전체 행/음성 건수 및 모든 자료의 다운로드 해시: not found. 이 보고서에서는 저장소에 명시된 시점별 크기만 사용했다.
- 원 공개 benchmark 전수 실행 및 독립 전문가가 K102에 대해 만든 qrels/erels: not found. 공식 VitaminC validation/test viewer 접근 불가. 대신 train viewer의 두 서로 다른 case group을 이용한 공개 라벨 기반 규칙 재생을 실행했다. Python 코드는 JS 등가 계산의 재현용이고 실제 Python 실행 또는 원 도구 학습·추론은 하지 않았다.
- 실험 비교 팔, 주장의 운영 키, 심사 등급, 정보 컷오프의 설정 원칙, 소형 예제 선택은 이 보고서 작성자가 정한 연구용 설계이며 사용자 확정 계약이 아니다. 실제 시스템 구현·배포는 하지 않았다.
- 공개 자료의 수치는 제조 분야 성능의 보장이나 실측이 아니다. 별도 claim 객체의 성능 우위, 표본수·효과 크기·승격 임계치 등 직접 검증은 not found.
- 기존 K102 보고서와 중복되는 일반 의미론 및 기존 데이터 검토는 피했다. 새로운 공개 자료만으로 K102의 전 범위가 자동 검증되는 것은 아니다.

## 9. 최종 권고–출처 매핑: 이 관점에서 우리 시스템이 바뀌는 것

| 권고 ID / 변경 | 이유 및 검증 기준 | 근거 URL |
|---|---|---|
| K102-D01. 새 실험을 미래 holdout으로 만들고 기존 문헌의 늦은 등록은 별도 | 대회 마감 후 외부 측정 및 NK/LK 층화, 데이터 누출 방지 | https://doi.org/10.1186/s13059-019-1835-8 ; https://doi.org/10.6084/m9.figshare.8135393.v3 |
| K102-D02. 주장 단위에 조건·근거 종류·부정·상충 저장 | GO GAF/NOT/실험 증거 규격에서 직접 테스트 | https://geneontology.org/docs/go-annotation-file-gaf-format-2.2/ ; https://geneontology.org/docs/go-annotations/ ; https://geneontology.org/docs/guide-go-evidence-codes/ |
| K102-D03. 오래된 용어 ID와 폐기/대체 이력 유지 | 옛 질의 재생, 단순 용어 변경을 사실 반박으로 보지 않음 | https://geneontology.org/docs/go-archives/ ; https://geneontology.org/docs/ontology-documentation/ ; https://github.com/geneontology/go-site/blob/master/metadata/rules/README.md |
| K102-D04. 미관측과 독립 음성 구분 및 실제 반복 실험 | 미완료·실험 조건 불일치를 반박 분모에서 분리 | https://doi.org/10.1093/nar/gkt1079 ; https://downloads.thebiogrid.org/BioGRID/Release-Archive/ ; https://doi.org/10.7554/eLife.67995 ; https://doi.org/10.7554/eLife.71601 |
| K102-D05. 그래프 추가·삭제·정적 이웃 및 과거 시점의 질의 정답 테스트 | 작은 BEAR-B day부터 instant까지, WikiFactDiff 실제 두 날짜 및 주변 간선 검사 | https://aic.ai.wu.ac.at/qadlod/bear.html ; https://aclanthology.org/2024.lrec-main.1532/ ; https://github.com/Orange-OpenSource/WikiFactDiff |
| K102-D06. 출처 철회 시 재심사 및 대체 증거 보존 | Crossref CSV+API, DOI 결측과 철회/정정 구별 | https://gitlab.com/crossref/retraction-watch-data ; https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/ ; https://community.crossref.org/t/rwdb-record-62686-10-33263-briac94-979986-retraction-recorded-in-retraction-watch-but-absent-from-crossref-metadata/16586 |
| K102-D07. 숫자·시간 구간·근거 변화에 민감한 판정 | VitaminC 실제 개정, TSVer 수치 조건 및 설명 | https://aclanthology.org/2021.naacl-main.52/ ; https://huggingface.co/datasets/tals/vitaminc ; https://aclanthology.org/2025.emnlp-main.1519/ ; https://github.com/marekstrong/TSVer |
| K102-D08. 한국어→영어 근거 검색과 독립 Qrels/Erels | XOR gold passage를 출발점으로 내부 양방향 전문 용어 판정 추가 | https://aclanthology.org/2021.naacl-main.46/ ; https://github.com/AkariAsai/XORQA ; https://nlp.cs.washington.edu/xorqa/ |
| K102-D09. 표준 평가 도구·코드 및 데이터 버전 잠금 | BEAR, OSTRICH, trec_eval, pytrec_eval, CAFA 평가기 재사용; 라이선스 구분 | https://github.com/webdata/BEAR ; https://github.com/rdfostrich/ostrich ; https://github.com/usnistgov/trec_eval ; https://github.com/cvangysel/pytrec_eval ; https://zenodo.org/records/3401694 |
| K102-D10. 가장 강한 버전형 사실 장부 B3와 C를 동일 예산 비교 | 공개 4질의 재생에서는 B3=C; 독립 claim 객체의 추가 가치 별도 검증 필요 | https://huggingface.co/datasets/tals/vitaminc ; https://aic.ai.wu.ac.at/qadlod/bear.html ; https://doi.org/10.1186/s13059-019-1835-8 ; 본 보고서 6–7절 자체 계산 및 실험 계획 |
