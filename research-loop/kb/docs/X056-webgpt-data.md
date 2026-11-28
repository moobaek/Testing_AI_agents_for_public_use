---
id: X056-webgpt-data
question_id: X056
domain: knowledge-retrieval
source: webgpt-data
title: 온톨로지 정렬의 논리 충돌과 버전
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #33 — 서로 다른 산업의 용어를 연결할 때 비슷한 뜻을 완전한 동치로 바꾸어 잘못된 추론을 만들지 않도록 해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X056 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X056 데이터 연구 보고서 — 거짓 동치 승격을 막기 위한 공개 검증 자산과 재현 실험

조사일: 2026-11-29 (한국 시간). 대상: 한영 연구 자료집, 독립 큐레이션 제조 TBox/RBox/ABox, 버전이 있는 시뮬레이션 의사결정 그래프.

## 0. 결론과 조사 범위

기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X056/webgpt.md (master에서 읽은 blob SHA 657c69350778a59704932ea3a3b30a3935655250)를 먼저 확인했다. 기존 보고서가 상세히 다룬 OWL/SKOS 의미론, 매핑 원장 설계, 일반 성능 수식, 클래스 합성 충돌 실험은 여기서 최소한으로만 다시 사용한다. 본 보고서는 **실제 검증에 사용할 수 있는 공개 파일, 정답 관계 분포, 다운로드 식별자, 라이선스, 결함, 재현 가능 범위**에 집중한다. Deep Research는 사용하지 않았다.

핵심 발견은 다음과 같다.

- 산업 제품 분류의 비동치 대응을 직접 평가할 수 있는 2025 Beyond Equivalence benchmark가 존재한다. 하지만 공개 다운로드와 상업적 재배포 권한은 같지 않다. Zenodo의 CC BY 4.0 표기와 연구용 명시, eClass 별도 조건을 동시에 보존해야 한다. https://zenodo.org/records/17091043 ; https://oaei.ontologymatching.org/2025/beyondequivalence/index.html
- 기존 보고서에 없던 특히 유용한 자료는 Biomappings의 사람이 판정한 true/false/unsure 매핑, LargeBio의 논리 충돌이 있는 원래 정답과 unknown 처리 정책, IOF 실제 제조 릴리스 변경 기록, CEON의 모듈별 버전과 competency questions, 한국어 MIRACL qrels이다. https://github.com/biopragmatics/biomappings ; https://www.cs.ox.ac.uk/isg/projects/SEALS/oaei/dataset/oaei_umls_reference.html ; https://github.com/iofoundry/ontology/releases ; https://liusemweb.github.io/CEON/dev/ ; https://github.com/project-miracl/miracl
- 하나의 공개 gold가 본 제품 전체를 평가하는 것은 불가능하다고 판단한다. 공개 benchmark는 각각 매핑, 관계 타입, 논리 검사, 이력 변화, 검색 관련성, 주장 근거라는 서로 다른 검증 역할을 담당한다. 자체 제조 정답지로 결합 검증해야 한다. 이는 아래 자료의 비교에서 도출한 권고다.

증거 구분: **확립**은 확인한 공식 명세·공개 파일·논문에 보고된 사실, **관행/권고**는 재현 실험 및 제품 적용 제안, **쟁점**은 원본 정답의 완전성·정합성과 자동 복구 결과의 사실적 의미 등에 관한 문제다. not found는 이번 조사로 확인하지 못했음을 의미한다. 파일 크기는 압축 배포 크기 또는 명시된 건수이며 서로 다른 단위를 합하지 않는다.

가정: 실제 사내 보류 온톨로지 파일, 전문가 판정 쌍, 버전별 원본 의사결정 그래프는 제공되지 않았다. 공개 자료는 접근 페이지와 메타데이터를 확인했으나 대규모 ZIP, 온톨로지 전체, 모델 가중치의 실제 내려받기/재실행까지 완료했다고 주장하지 않는다. 일부 ZIP 링크는 웹 도구에서 바이너리를 읽지 못했고 Bio-ML의 Zenodo는 접근 제한(429)을 반환했다. 정확한 압축 내부 파일 목록, 실제 파일별 크기, 미확인 라이선스, 전체 논리 검증 및 사내 성적은 not found로 남긴다. 별도로 §7의 제한된 합성 관계 검사는 직접 실행했다. 이번 커밋은 보고서 하나뿐이며 외부 데이터 자체를 저장소에 복사하지 않는다.

## 1. 재사용 자산의 우선순위와 라이선스 판정

아래 표에서 G는 기준 매핑이 제공되는 평가 자료, O는 참조 원본 온톨로지(별도 gold 필요), N은 음성/보류 판정 자료, T는 실행 도구, Q는 query–document, E는 claim–evidence 검증 자료다. 이 표의 우선순위는 프로젝트 권고이며 외부의 공인 순위가 아니다.

| 우선순위 / 종류 | 자산 | 실제 입수 단위 | 권한/크기 요약 | 가장 중요한 검증 대상 | 근거 URL |
|---|---|---|---|---|---|
| P0 G | GeneralRelation / Beyond Equivalence 2025 | benchmark.zip 및 결과 alignment ZIP | 11.6 MB, CC BY 4.0 표기이나 연구용 및 eClass 제한 | 비동치 관계를 동치로 잘못 승격하는가 | https://zenodo.org/records/17091043 ; https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html |
| P0 O | IOF 릴리스 | 태그별 RDF/소스 ZIP, imports catalog | MIT; 모듈별 클래스 수 not found | 실제 제조 개념 이동·개정·imports 고정 | https://github.com/iofoundry/ontology/releases ; https://github.com/iofoundry/ontology/blob/master/LICENSE |
| P0 N | Biomappings | positive/negative/unsure/predictions TSV | 데이터 CC0, 코드 MIT; 2023 논문 9,274 curated, 40,691 predicted | 판정 보류와 명시적 false를 분리 | https://doi.org/10.1093/bioinformatics/btad130 ; https://github.com/biopragmatics/biomappings |
| P0 G | LargeBio의 UMLS 기반 참조 | 원본 및 unknown 표시 참조 | 데이터셋 별도 라이선스 확인 필요; 전체 크기 not found | 정답 자체가 논리 충돌할 수 있음 | https://www.cs.ox.ac.uk/isg/projects/SEALS/oaei/dataset/oaei_umls_reference.html |
| P0 T | SSSOM/sssom-py, MELT, LogMap, ROBOT | 스키마, Python/Java 코드, test fixtures | BSD-3-Clause/MIT/MIT/Apache-2.0/BSD-3-Clause 순서 | 평가 파이프라인과 검증 자동화 | https://github.com/mapping-commons/sssom ; https://github.com/mapping-commons/sssom-py ; https://github.com/dwslab/melt ; https://github.com/ernestojimenezruiz/logmap-matcher ; https://github.com/ontodev/robot |
| P1 G/O | OAEI CE + CEON | ce_track v2, CEON 개별 모듈 및 ZIP | CEON CC BY 4.0; CE benchmark 통합 라이선스 not found; CEON 2026 ZIP 32.9 MB | 제조와 가까운 프로세스·재료·제품 개념 | https://oaei.ontologymatching.org/2025/ce/index.html ; https://liusemweb.github.io/CEON/ ; https://zenodo.org/records/18411651 |
| P1 Q | MIRACL 한국어 | ko topics/qrels + corpus | qrels Apache-2.0 표시, 한국어 corpus 1,486,752 passages | 한국어 검색과 독립 qrels 형식 | https://huggingface.co/datasets/miracl/miracl ; https://huggingface.co/datasets/miracl/miracl-corpus |
| P1 E | SciFact-Open | claims/corpus/candidates/prediction + 평가 스크립트 | 500,000 abstracts; 데이터/코드 별도 이용 조건 not found | 문헌 관련성 vs 실제 지지/반박 | https://github.com/dwadden/scifact-open ; https://github.com/dwadden/scifact-open/blob/main/doc/data.md |
| P1 G/T | Bio-ML/DeepOnto | relation별 raw/test/train + 평가 코드 | 코드 Apache-2.0; 2025 자료 접근 링크, 데이터 라이선스/압축 크기 not found | 동치와 subclass의 별도 검증 | https://bio-ml.oaei-ml.org/2025/index.html ; https://github.com/KRR-Oxford/DeepOnto |
| P2 G | Conference, Anatomy, MultiFarm, Complex, KG | MELT Track Repository의 버전별 케이스 | 트랙별 원본/정답 라이선스 확인 필요 | 단순 회귀, 속성/개체, 다국어 및 복합 대응 | https://dwslab.github.io/melt/track-repository ; https://oaei.ontologymatching.org/2025/ |

권고: 라이선스 미확인 자료는 URL과 해시, 라이선스 상태만 원장에 적고 원본을 공개 저장소에 vendoring하지 않는다. 연구용 평가와 제품 번들링의 권한을 별도 판정한다. 원본, 정답, 참가자 결과, 코드, 모델 가중치, 외부 사전, imports는 각각 라이선스 필드를 가진다. 참고: https://zenodo.org/records/17091043 ; https://github.com/ontodev/robot (dependencies의 개별 라이선스 명시).

## 2. 산업 관계형 정답지: Beyond Equivalence 2025

### 2.1 가장 먼저 내려받을 재현 패키지

- 공식 task: https://oaei.ontologymatching.org/2025/beyondequivalence/index.html
- Liu, Xianhao 등 주최자(공식 task에는 Sven Hertling, Michael R. Hansen도 명시), 2025, Benchmark Datasets for Ontology Alignment with General Relation Types, Zenodo, DOI https://doi.org/10.5281/zenodo.17091043 ; 기록 https://zenodo.org/records/17091043
- 파일: benchmark.zip, 11.6 MB, 공개된 MD5 3ad20fe713d112140dcae7af56f0e381. Zenodo 표기 CC BY 4.0, 동시에 description은 research use only라고 명시한다. eClass 부분은 별도 라이선스 https://eclass.eu/ (공식 task의 eClass License 링크 참조)를 따라야 한다. 이 표기 간 권한 관계에 대한 법률적 확정 해석: not found. 보수적으로 연구 평가용으로만 분류한다.
- 결과 페이지 https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html 의 raw alignments 링크는 https://oaei.ontologymatching.org/2025/beyondequivalence/OAEI2025-beyondequivalence-alignments.zip 이다. 링크는 확인했으나 웹 열기에서 바이너리 fetch 실패(400)했으므로 실제 ZIP 내부 및 SHA-256: not found. 입수 후 별도 원본 digest 계산을 권고한다.
- MELT repository의 suite/version은 generalrelation/v1로 등록되어 있다. https://dwslab.github.io/melt/track-repository . MELT 캐시 자료와 Zenodo 파일의 byte identity를 가정하지 않는다.
- 관련 연구: Arnold, Patrick & Rahm, Erhard (2014), Enriching ontology mappings with semantic relations, Data & Knowledge Engineering 93:1–18; Hertling, Sven & Paulheim, Heiko (2023), Transformer based semantic relation typing for knowledge graph integration, ESWC 2023, pp.105–121. 두 연구에 기반한 STROMA/TaSeR 자료가 공식 트랙에 포함되었다. 서지 및 자료 연결: https://oaei.ontologymatching.org/2025/beyondequivalence/index.html . 개별 TaSeR 재현 저장소 및 그 코드 라이선스: not found.

### 2.2 관계 분포 — 전체 F1보다 먼저 정답지의 구성 확인

공식 트랙에 기재된 클래스·속성·reference 관계 건수를 아래에 옮겼다. 열 ≡는 동치, ≥는 source가 target의 상위, ≤는 source가 target의 하위, ≈는 포함관계가 아닌 일부 중첩이다. source/target class/property는 해당 트랙의 집계 수이며 RDF triple 수가 아니다. 공식 설명에는 다섯 번째 관계 disjoint도 있으나 공개 건수 표에는 disjoint 열이 없다. 따라서 아래 합계는 표시된 네 관계만의 합계이며 배타 정답 수는 not found. 출처: https://oaei.ontologymatching.org/2025/beyondequivalence/index.html .

| 데이터셋 | S 클래스 | T 클래스 | S 속성 | T 속성 | ≡ | ≥ | ≤ | ≈ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GPC–UNSPSC | 1,151 | 30,707 | 839 | 3 | 255 | 1,377 | 250 | 17,738 |
| GPC–UNSPSC+ | 5,342 | 30,707 | 839 | 3 | 381 | 3,306 | 1,293 | 23,600 |
| ETIM–eClass | 2,877 | 5,565 | 10,746 | 8,932 | 2,371 | 380 | 636 | 291 |
| eClass–UNSPSC | 7,349 | 19,600 | 4,009 | 3 | 329 | 1,533 | 351 | 55,573 |
| eClass–GPC | 3,459 | 1,210 | 2,027 | 2,064 | 251 | 431 | 1,199 | 11,014 |
| G1 web | 728 | 1,132 | 0 | 0 | 175 | 26 | 29 | — |
| G2 diseases | 1,109 | 5,146 | 0 | 0 | 316 | 11 | 27 | — |
| G3 text | 335 | 260 | 0 | 0 | 70 | 267 | 425 | — |
| G5 groceries | 60 | 335 | 0 | 0 | 29 | 113 | 14 | — |
| G7 literature | 41 | 155 | 0 | 0 | 12 | 52 | 18 | — |

—는 원표의 공란/대시이며 명시적인 음성 관계가 0개라는 뜻은 아니다. 원표에 속성 수가 있더라도 모든 속성에 관계별 독립 gold가 있다는 뜻이 아니다. 클래스/속성별 별도 gold coverage와 작성자별 독립 판정 횟수는 not found.

자료 조성의 직접 계산(새 실측 아님): \(N_4=n_=+n_\ge+n_\le+n_\approx\), \(q_=n_=/N_4\). \(n_r\)는 원표에서 r로 표시된 매핑 수(건), \(N_4\)는 네 관계 정답의 합(건), \(q_=\)는 동치 분율(무차원). GPC–UNSPSC는 255/19,620 ≈ 1.30%, GPC–UNSPSC+는 381/28,580 ≈ 1.33%, ETIM–eClass는 2,371/3,678 ≈ 64.46%, eClass–UNSPSC는 329/57,786 ≈ 0.57%, eClass–GPC는 251/12,895 ≈ 1.95%이다. 원자료: https://oaei.ontologymatching.org/2025/beyondequivalence/index.html .

모든 정답 엔티티 쌍을 완벽히 알아낸 뒤 관계를 전부 equivalence로 출력하는 가상의 방법을 생각해 보자. 평가 집합을 위 네 관계에 한정하고, 쌍이 중복되지 않는다고 가정할 때 정확한 관계의 precision과 recall은 모두 \(q_=\), F1도 \(q_=\)다. 이는 외부 도구 성적이 아니라 관계를 무시하면 얼마나 심각하게 틀릴 수 있는지 나타내는 산술 대조군이다. 정답 쌍도 모르는 실제 matcher는 이보다 더 낮을 수 있다. 반대로 동치가 대부분인 자료에서는 동치 전용 방법이 높게 나올 수 있으므로 산업 분류 전체를 하나의 수치로 요약하지 않는다.

### 2.3 원시 참가 alignment를 어떻게 평가할 것인가

Abd Nikooie Pour, Mina; Blomqvist, Eva; Giesteira Cotovio, Pedro 등 (2025), Results of the Ontology Alignment Evaluation Initiative 2025, OM 2025/ISWC, CEUR-WS 4144. 캠페인 https://oaei.ontologymatching.org/2025/results/ ; 트랙 결과 https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html . 기존 일반 조사에 기재된 전체 순위는 다시 나열하지 않는다. 대신 공개 데이터별 편차를 비교한다.

| 데이터·방법 | 정확 P (%) | 정확 R (%) | 정확 F1 (%) | 부분 F1* (%) | 해석 |
|---|---:|---:|---:|---:|---|
| GPC와 eClass의 쌍, LogMap | 32.35 | 0.09 | 0.17 | 1.83 | 반환 쌍의 일부가 맞아도 전체 정답 대부분을 놓침 |
| GPC와 eClass의 쌍, MDMapper | 12.83 | 0.19 | 0.37 | 6.29 | 부분 관계 활용 여지, 엄격 매핑과 구분 |
| eClass–UNSPSC, LogMap | 17.34 | 0.04 | 0.07 | 1.74 | 극소 recall |
| eClass–UNSPSC, MDMapper | 11.56 | 0.11 | 0.21 | 5.56 | 부분점수 상승, 동치 안전성 근거 아님 |
| 산업 5쌍 macro, MDMapper | 29.74 | 5.87 | 9.13 | 12.66 | 제조 제품 분류 가까운 공개 실험 |
| STROMA/TaSeR 5쌍 macro, LogMap-bio | 54.18 | 25.56 | 30.73 | 27.34 | 데이터 군이 달라짐 |

전 행의 출처와 방향: https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html (eclass-gpc, eclass-unspsc 및 macro tables). 단위 %; macro F1은 그룹별 F1의 평균이지 macro P와 R에서 다시 계산한 조화평균이 아니다. 빈 결과/미참가 매핑의 정확한 집계 구현은 not found. 공식 관계별 gold 건수는 있으나 모든 matcher별 ≡, ≥, ≤, ≈, disjoint 각각의 정확한 2025 precision/recall/confidence calibration 표는 이 공개 페이지에서 not found. raw alignment와 gold를 가져와 직접 관계별 계산할 수 있는 문제로 전환한다. 모든 원시 파일을 확보하지 않았으므로 본 보고서는 그 재계산 결과를 제시하지 않는다.

관련 자료: MDMapper Results for OAEI 2025, OM 2025, https://ceur-ws.org/Vol-4144/om2025-oaei-paper2.pdf 의 출판 페이지는 산업 제품 분류에서 relation typing의 어려움을 설명한다. 저자 전체 및 현재 다운로드 가능한 코드 라이선스/재현 package: not found(이번 조사에서 추가 확인 못함). 기존 공식 결과의 MDMapper 점수를 즉시 통합 가능한 오픈소스로 분류하지 않는다.

### 2.4 STROMA 독립 원자료

Leipzig Database Group의 STROMA 프로젝트는 대응에 대한 의미관계 refinement 도구 및 평가 자료를 공개한다. source/target concept path 및 선택적 confidence를 입력으로 사용하고, WordNet·UMLS·ConceptNet 등 배경지식을 활용한다고 명시한다. 코드 AGPL(세부 버전 not found), benchmark 별도 다운로드 링크 제공; benchmark 자체 라이선스, 파일 크기 및 다운로드 실행 확인: not found. https://dbs.uni-leipzig.de/research/projects/stroma .

활용: (a) 기존 매칭 결과의 관계 타입을 다시 판정하는 별도 단계의 비교군; (b) 제안한 relation-aware scorer의 소형 입력. 한계: 과거 도구/외부 사전 접근 및 라이선스, 한국어·현대 제조 정의 전이는 별도 검증이 필요하다. AGPL 코드의 재사용 형태는 독립적으로 검토한다. 최신 프로젝트 실행 성공률 not found.

## 3. OAEI 2025 자료 취득표 — 점수표가 아니라 파일 계약

OAEI 2025의 공식 페이지는 대부분 MELT, Interactive는 SEALS, SPIMBENCH/Link discovery는 HOBBIT를 사용한다고 명시한다. 공식 캠페인과 결과 페이지는 https://oaei.ontologymatching.org/2025/ ; https://oaei.ontologymatching.org/2025/results/ 이다. 공식 페이지 소스 저장소 https://github.com/oaei/2025 도 공개되어 있다. 페이지 저장소가 공개되었다고 개별 제3자 데이터까지 포괄 재사용 허용된다고 간주하지 않는다.

### 3.1 직접 재현할 우선 트랙

MELT 문서 https://dwslab.github.io/melt/track-repository 의 repository URL은 http://oaei.webdatacommons.org/tdrs/ 이며 suite 및 version 식별자로 자료를 가져오고, ZIP 링크 또는 TrackRepository API를 사용한다. 기본 캐시 경로는 ~/oaei_track_cache. 아래 파일 단위와 평가 목표는 공통 문서와 개별 트랙에서 확인했다.

| 트랙 | 공개 suite/version 또는 파일 접근 | 크기·정답 범위 | 검증하는 것 / 검증하지 못하는 것 | 라이선스 및 알려진 한계 |
|---|---|---|---|---|
| Anatomy | anatomy_track / anatomy_track-default; https://oaei.ontologymatching.org/2025/anatomy/index.html | mouse 2,744 클래스, human 3,304 클래스 | 클래스 동치, nontrivial recall, coherence / 제조·조건·버전 변화 아님 | benchmark 통합 라이선스·ZIP 바이트 not found; 기존 용어 조화 작업이 문자열 매칭을 쉽게 만들 수 있음 |
| Conference | conference / conference-v1; conference-v1-all; https://oaei.ontologymatching.org/2025/conference/index.html | 16 ontology, 기준 정렬 대상 7 ontology; 21 쌍(7 choose 2) | 서로 독립적인 모델링, 클래스 및 속성, 보수성 위반 / 실제 공장 아님 | 원래 ra1, entailed ra2(공식 페이지에서 제공되지 않음), 수정 rar2 구별; 파일 라이선스/크기 not found |
| CE | ce_track / v2; https://oaei.ontologymatching.org/2025/ce/index.html | CEON–BiOnto, CEON–MatOnto, 2 tasks | 순환경제와 재료의 독립 모델 / 물리 시뮬레이션 조건, 한영, 버전별 gold 아님 | ZIP 통합 라이선스/크기 not found; CEON 자체 모듈 라이선스는 §4 참조 |
| MultiFarm | multifarm / [pair-language]-v2, all-v2, 추가 언어 all-v3; https://oaei.ontologymatching.org/2025/multifarm/index.html | 공식 기본 공개 45 언어쌍 × 25 정렬; 2025 Hindi 추가 쌍은 MELT 문서 별도 표기 | 번역 라벨 변형, 언어 불일치 / 한국어-영어 gold 아님 | 공개와 blind 분리(edas, ekaw translations 제외), 라이선스/ZIP 크기 not found |
| Complex | geolink-v1, hydrography-v1, popgeolink-v1, popenslaved-v1, popconference-{0,20,40,60,80,100}-v1 등 문서 제공, https://oaei.ontologymatching.org/2025/complex/index.html ; https://dwslab.github.io/melt/track-repository | 여러 복합 평가 사례; 전체 2025 gold 및 수/크기 not found | 단순 쌍 이상의 대응, 표현식·구조 / 제조 recipe 실행 조건 정답 아님 | 해당 연도 task에서 실제 적용 suite를 확인하고 과거 데이터 혼용 금지; 라이선스 not found |
| KG | knowledgegraph / v3, v4; https://dwslab.github.io/melt/track-repository ; https://oaei.ontologymatching.org/2025/ | 9개 독립 KG라는 공식 설명, 2025 pair/triple별 수 not found | schema와 instance 정렬 / 사내 설비 ID 발급자 및 실제 개체 동일성 미검증 | 원천 KG/버전/라이선스 별도 확인, 통합 라이선스 not found |
| Bio-ML | 2025 링크 https://bio-ml.oaei-ml.org/2025/index.html ; https://doi.org/10.5281/zenodo.13119437 | OMIM, ORDO, NCIT, DOID, FMA, SNOMED CT; 2025 전체 ZIP 크기 not found | equivalence global 및 ranking, subsumption / 제조 의미 전이 미검증 | UMLS/Mondo와 source terms의 권한을 별도 확인; Zenodo 접근 실패로 데이터 라이선스 not found |
| Beyond Equivalence | generalrelation / v1, Zenodo https://zenodo.org/records/17091043 | §2의 10 pairs, 11.6 MB | subclass/superclass/overlap vs equivalence / 시간·공리 provenance·조건 미검증 | 연구용 및 eClass 제한 |

Conference의 정확한 서지: Zamazal, Ondřej & Svátek, Vojtěch (2017), The Ten-Year OntoFarm and its Fertilization within the Onto-Sphere, Web Semantics 43:46–53. Cheatham, Michelle & Hitzler, Pascal (2014), Conference v2.0: An Uncertain Version of the OAEI Conference Benchmark, ISWC 2014, pp.33–48. 공식 reference 설명: https://oaei.ontologymatching.org/2025/conference/index.html . 2025 참가 결과 ZIP과 일부 자가 제출 결과의 사유는 https://oaei.ontologymatching.org/2025/results/conference/index.html 에서 확인할 수 있다. 사람이 평가한 uncertain reference가 매핑의 여러 판단을 표현하는 참고 자료지만 현 제품의 확률 보정 gold와는 별개다.

MultiFarm의 45와 Hindi 관련 추가 10 조합은 MELT 문서 https://dwslab.github.io/melt/track-repository 와 2025 task의 문구가 완전히 동일하지 않다. 공식 2025 task 기본 공개 테스트는 45×25이고 MELT repository는 2025 Hindi 추가 pair 및 비공개 hi-it를 표시한다. 따라서 전체 평가 크기를 단순 55×25라고 단정하지 않으며 다운로드 후 manifest의 실제 pair 목록을 기록한다. 두 문서 모두 한국어 pair를 제공하지 않는다. 한영 제조 정렬 공식 gold: not found.

### 3.2 기타 2025 트랙도 목록에 보존하되 역할 제한

| 트랙 | 입수 및 범위 | 본 문제에 대한 역할 / 결여 |
|---|---|---|
| Digital Humanities | 공식 https://oaei.ontologymatching.org/2025/ 에 수작업 gold 설명, MELT dh/2024all, 2024arch, 2024cult, 2024dhcs | 특수 용어와 언어 이질성; 2025 실제 파일 버전·규모·라이선스 not found |
| Archaeology multiling | 공식 캠페인 및 MELT archaeology/2024all | 언어별 용어 대응; 한국 제조 조건·크기·라이선스 not found |
| Biodiversity and Ecology | 공식 캠페인 및 MELT biodiv/2018, 2021, 2021owl, 2022, 2023 | 독립 개발 대형 ontology; 2025 결과 링크는 공식 index에서 비활성, 성적·라이선스 not found |
| Interactive | 공식 캠페인 SEALS/oracle | 제한된 검토 횟수 비교; 실제 제조 전문가 오류/확신도 재현 불가; 2025 다운로드 크기·라이선스 not found |
| Pharmacogenomics | MELT pharmacogenomics/v1, https://oaei.ontologymatching.org/2025/ | n-ary tuple 및 성분 대응; 공정 조건의 삼항·다항 구조 설계 참고; 전체 크기·라이선스 not found |
| SPIMBENCH 및 Link Discovery | https://hobbit-project.github.io/ ; 캠페인 링크 | 개체 식별 및 합성 변화, 궤적 링크; 제조 동치의 논리 안전성 직접 자료 아님; 2025 공개 성적/정확한 ZIP 및 권한 not found |
| SemTab/TD→KG | 공식 캠페인 | 표 헤더/셀의 의미 태깅; 측정값 및 근거 스팬의 진실성 판단 대체 불가; 해당 2025 결과 링크·규모·권한 not found |

자료 출처: https://oaei.ontologymatching.org/2025/ ; https://oaei.ontologymatching.org/2025/results/ ; https://dwslab.github.io/melt/track-repository . 2025 결과 인덱스에 올라온 이름과 실제 평가 완료/공개 파일 제공 여부를 구별했다.

### 3.3 성적의 전이 한계

Anatomy 결과에서 Matcha F1 0.941에도 coherence가 실패했고, LogMap F1 0.881은 coherence를 통과했다. Conference에서는 LogMap의 불정합 정렬은 없지만 보수성 위반이 보고되었다. Bio-ML의 semi-supervised global 평가에서는 train 30%와 test 70%를 분리하며 unsupervised global 전체 정답 평가와 local ranking은 평가 분모가 다르다. 출처: https://oaei.ontologymatching.org/2025/results/anatomy/ ; https://oaei.ontologymatching.org/2025/results/conference/ ; https://bio-ml.oaei-ml.org/2025/index.html . 기존 보고서에 상세 수치가 있으므로 다시 나열하지 않는다.

Bio-ML의 원 resource: He, Yuan; Chen, Jiaoyan; Dong, Hang; Jiménez-Ruiz, Ernesto; Hadian, Ali; Horrocks, Ian (2022), Machine Learning-Friendly Biomedical Datasets for Equivalence and Subsumption Ontology Matching, ISWC 2022, pp.575–591. https://krr-oxford.github.io/DeepOnto/bio-ml/ . 문서에는 2022 Mondo/UMLS ZIP의 raw_data, equiv_match, subs_match 구조 및 2023 pruning 후 locality module로 문맥을 보충하고 새 클래스에 use_in_alignment=false를 표시하는 조치가 설명되어 있다. **이것은 규모 조정 과정에서 문맥이 사라질 수 있다는 실제 자료 제작 문제**이며, 2022/2023의 구성과 2025를 혼동하면 안 된다. 2025 per-relation P/R 집계 및 압축 파일 라이선스, 동일 제조 테스트에서의 전이 효과 not found. 비교의 원칙: 동일한 reference·relation·후보군·gold 버전·실행 조건에 대해서만 F1을 비교한다.

## 4. 실제 제조 원본과 버전 보류용 자료

### 4.1 IOF: 버전 변화가 문서로 확인되는 실제 제조 ontology

IOF 공개 repo https://github.com/iofoundry/ontology ; 릴리스 https://github.com/iofoundry/ontology/releases ; MIT 라이선스 https://github.com/iofoundry/ontology/blob/master/LICENSE ; Core README https://github.com/iofoundry/ontology/blob/master/core/README.md . 관련 논문: Drobnjakovic, M.; Kulvatunyou, B.; Ameri, F.; Will, C.; Smith, B.; Jones, A. (2022), The Industrial Ontologies Foundry (IOF) Core Ontology, FOMI/CEUR-WS 3240 (repo 인용 정보). NIST 기록 https://www.nist.gov/publications/industrial-ontologies-foundry-iof-core-ontology .

| 실제 릴리스 | 공개 식별자 | 확인된 변경의 예 | 보류 시험 제안 |
|---|---|---|---|
| 202601 | Release_202601 / f0329b4 | IRI 구성 변경, ERPCode deprecated, duration modeling 알려진 이슈 | 레거시 IRI의 자동 치환 및 historical query |
| 202602 | Release_202602 / 4c905ad | material trade item, container 등의 모듈 재배치, recipe 모듈 변경 | source module이 바뀌어도 실제 identity가 보존되는가 |
| 202603 | Release_202603 / 0c5af08 | Container가 Supply Chain에서 Core로 이동, maintenance/supply chain/production planning/certification이 Released로 전환, imports에서 버전 번호 제거 및 catalog 조정 | 잘못된 버전 import 방지, 이전 승인 재검토, 모듈 이동 provenance |

출처: https://github.com/iofoundry/ontology/releases (실제 공개 릴리스 설명). 태그별 총 triple 수, 클래스/속성/instance 수, 정답 매핑 수 및 ZIP 크기: not found. 각 원본을 받아 imports closure까지 RDF/OWL 도구로 측정할 계획을 명시한다. 릴리스 노트는 202603에서 Protégé/HermiT 일관성 및 만족가능성 검증을 보고하지만, 이 보고서에서 해당 reasoner 실행을 재현한 것은 아니다. 202601 일부 상세 변경 지침·migration 자료는 회원용이라는 노트가 있다. 공개 설명만으로 변경 전후 모든 의미가 동일한지 판단할 수 없다.

직접 활용: 202601/202602를 개발/검증으로 두고 202603을 시간상 holdout의 후보로 둔다. 공개 릴리스의 자료를 이미 학습한 matcher/LLM은 진정한 unseen으로 단정하지 않는다. 공개 버전은 회귀 검증, 미공개 내부 버전은 최종 독립 시험에 사용한다. IOF 릴리스 간 identity diff와 독립 ontology 간 의미 alignment는 별개다. 동일 커뮤니티의 버전 간 mapping을 독립 도메인 정답으로 재사용하지 않는다.

### 4.2 CEON: 실제 모듈별 온톨로지와 질의 자료

CEON 공개 portal https://liusemweb.github.io/CEON/ 는 actor, plan, process, material, product, quantity, statement 등 독립적인 모듈과 TTL/RDF/JSON-LD 직렬화, CC BY 4.0을 제공한다. 예: full 0.2의 version IRI http://w3id.org/CEON/ontology/full/0.2/ , priorVersion 0.1, 발행 2025-06-30. https://liusemweb.github.io/CEON/ontology/full/latest/index.html .

Li, Huanyu & Blomqvist, Eva (2026), Circular Economy Ontology Network (CEON), Zenodo https://doi.org/10.5281/zenodo.18411651 . 공개 CEON.zip 32.9 MB, MD5 55f0ccc40c822651c9b8a8a214a538b2. 소스 https://github.com/LiUSemWeb/CEON . 2025 OAEI에서 사용한 CEON과 2026 archive는 동일하다고 가정하지 않는다.

개발 문서 https://liusemweb.github.io/CEON/dev/ 는 요구사항, competency questions, SPARQL queries를 제공한다. 이 자료를 제조 시뮬레이션의 부정/긍정 entailment regression을 설계하는 시드로 사용할 수 있다. 현 제품의 실제 쿼리–문서 쌍 또는 전문가가 독립 판정한 IOF–CEON 대응은 아니다. 정답 수, 전체 클래스 수, 두 독립 ontology 사이 version-conditioned mapping: not found. CE benchmark는 이 중 일부에 실제 외부 참조 alignment를 제공하므로 별도로 확보한다. 논문: Blomqvist, E.; Li, H.; Keskisärkkä, R.; Lindecrantz, M.; Abd Nikooie Pour, M.; Li, Y.; Lambrix, P. (2023), Cross-domain Modelling – A Network of Core Ontologies for the Circular Economy, WOP/ISWC 2023 (공식 CE track 서지 https://oaei.ontologymatching.org/2025/ce/index.html ).

### 4.3 QUDT와 SAREF: 관계의 논리와 수치 표현을 분리할 원본

| 자료 | 입수·권한 | 검증할 수 있는 것 | 검증 못하는 것 |
|---|---|---|---|
| QUDT | https://qudt.org/ 의 최신 release catalog, 이전 2.1 catalog 및 public repo 링크, CC BY 4.0 표기; 규모 not found | quantity kind/unit/dimensional data를 확인하여 온도·수분율·유량 같은 물리 측정 매핑 후보 검토 | 단위가 맞더라도 정의/관측 조건/분모가 동일하다는 증거는 아님; 제조 gold not found |
| ETSI SAREF | https://saref.etsi.org/ 의 개별 버전이 있는 core와 도메인 extensions; 배포 파일별 권한/클래스 수 not found | IoT 센서·관측·장치와 제조 자산 표현의 독립 용어 비교 | 실제 센서 ID sameAs 및 보정 실험값 정답 없음 |

활용은 원본을 앵커로 참조하는 설계 권고다. IOF, CEON, SAREF, QUDT 간 제품 분야 전체의 independently judged equivalence/subsumption/property/inverse gold 및 한영 번역별 정답: not found.

### 4.4 역사 변화에 대한 보완 자료

Kirsten 등 (2011), GOMMA: a component-based infrastructure for managing and analyzing life science ontologies and their evolution, Journal of Biomedical Semantics 2:6, https://pmc.ncbi.nlm.nih.gov/articles/PMC3198872/ . Leipzig Evolution of Ontologies and Mappings 프로젝트는 OnEX가 16종 생명과학 ontology에 대해 2002년 이후 최대 500개 버전까지 접근할 수 있다고 설명하고 COnto-Diff 소스 연결을 제공한다. https://dbs.uni-leipzig.de/index.php/research/projects/evolution-of-ontologies-and-mappings . 현재 웹 서비스의 실제 작동/ZIP 크기, 원본별 사용 권리, 변경 gold의 독립 판정 여부 not found.

Diaz Benavides, Sara; Cardoso, Silvio D.; Da Silveira, Marcos; Pruski, Cédric (2023), Analysis and implementation of the DynDiff tool when comparing versions of ontology, Journal of Biomedical Semantics 14:15, https://doi.org/10.1186/s13326-023-00295-7 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10537977/ . 논문 CC BY 4.0, 평가 원본은 https://bioportal.bioontology.org 에 있다고 밝히며 변경 규칙을 https://git.list.lu/dynaccurate/change-ontology/-/blob/master/Comparison.pdf 로 연결한다. 코드 라이선스, 일괄 재현 bundle 및 gold 전체 크기: not found. 이 연구는 version diff(삭제, 이동, split/merge 등의 추출)와 그 이후 의미 매핑 재검토를 분리하는 실험 시드다. 자동 diff가 올바른 신규 동치를 입증하지 않는다.

## 5. 부정 매핑·출처 손실·논리 충돌에 특화된 검증 자산

### 5.1 Biomappings — false와 unsure를 실제 데이터로 확보

Hoyt 등 (2023), Prediction and curation of missing biomedical identifier mappings with Biomappings, Bioinformatics 39(4):btad130, https://doi.org/10.1093/bioinformatics/btad130 ; https://academic.oup.com/bioinformatics/article/39/4/btad130/7077133 . 논문 당시 사람이 큐레이션한 매핑 9,274개와 자동 예측 40,691개를 공개했다. 이는 2023 snapshot의 규모이며 현재 master의 행 수가 아니다.

입수: https://github.com/biopragmatics/biomappings (src/biomappings/resources/ 아래 파일들), https://biopragmatics.github.io/biomappings/download/ . 데이터 CC0 1.0, 코드 MIT. 다음 네 가지를 실제로 분리하는 구조다.

| 배포 파일 이름 | 의미 | 우리 시험의 사용 |
|---|---|---|
| positive.sssom.tsv | 사람이 맞다고 확인 | 안전 양성 유지율 |
| negative.sssom.tsv | 사람이 검토한 비자명 오답 | 동치 과잉 승격률, hard negative |
| unsure.sssom.tsv | 사람이 보았으나 미결정 | 보류/abstention 처리, active bridge 제외 |
| predictions.sssom.tsv | 자동 후보 | 아직 독립 gold가 아니므로 평가 정답으로 직접 사용 금지 |

네 파일의 현재 개별 행 수·압축 용량·버전별 전문가 판정자 수: not found(현재 checkout에서 직접 집계하지 않음). aggregate 접근 PURL https://w3id.org/biopragmatics/biomappings/sssom/biomappings.sssom.tsv 는 이동 가능하므로 실험에는 git commit과 파일 hash를 고정한다. 원본 ontology의 라이선스는 매핑 파일 CC0와 별개다. 출처: https://github.com/biopragmatics/biomappings ; https://biopragmatics.github.io/biomappings/download/ .

검증 가능: 긍정/부정/미결을 혼동하는 매퍼, 수동 검토의 trace, TSV read/write roundtrip, 후보 랭킹 및 독립 판정에 대한 보정. 검증 불가능: 제조의 조건부 공리 및 실제 설비 동일성; 모든 가능한 음성의 완전 열거. 어려운 음성은 일반 후보 모집단을 대표하지 않을 수 있으므로 보정기는 운영 샘플 분포에서도 검증한다. unsure를 negative로 합치면 질문이 해결되지 않은 상태를 거짓 판정으로 바꾸는 것이므로 금지한다.

### 5.2 Mapping Commons Registry — provenance completeness의 공개 반례

https://mapping-commons.github.io/ 는 SSSOM 매핑 세트의 registry이다. 확인한 공개 화면에는 Mondo의 mondo.sssom.tsv가 metadata completeness 27% 및 license Unspecified로, mondo_hasdbxref_icd10cm.sssom.tsv가 44%와 버전 PURL로, Biomappings 집계가 48%로 표시되어 있었다. 이는 해당 화면의 시점별 registry 표시값이지 매핑 accuracy나 모든 필드에 대한 제품 요구사항 충족률이 아니다. 전체 세트 수/각 세트 다운로드 바이트 및 scoring의 정확한 분모 구현: not found. 위 수치 재현은 해당 registry 코드/버전을 고정해야 한다.

입수: 각 registry item의 content URI, mapping_set_id, version, subject/object source, license를 읽는다. 공개 예: http://purl.obolibrary.org/obo/mondo/mappings/mondo.sssom.tsv ; https://w3id.org/biopragmatics/biomappings/sssom/biomappings.sssom.tsv . 각 매핑의 원래 권리와 버전 정보를 원장에 저장하고, Unspecified를 자동 허용하지 않는다. 실제 파일 접근 및 해시 확인 not found. 제품의 provenance UI를 검증할 때 점수 하나가 아니라 누락 필드와 근거 locator의 복원 가능성을 점검한다.

### 5.3 LargeBio — 전문가 용어 통합 자료도 논리적 gold가 아닐 수 있음

공식 LargeBio 참조 생성 설명 https://www.cs.ox.ac.uk/isg/projects/SEALS/oaei/dataset/oaei_umls_reference.html 은 2009AA UMLS에서 FMA/NCI/SNOMED CT 사이 alignment를 추출했을 때 수많은 unsatisfiable classes를 일으켰다고 보고한다. 이전에는 Alcomo, LogMap 등으로 자동 repair한 자료를 제공했다. 그러나 어떤 repair를 gold로 삼느냐에 따라 참가자에게 편향된 평가가 될 수 있다는 이의가 제기되어, 이후에는 충돌 원인 매핑을 '?'로 표시하여 양성도 음성도 아닌 채점 제외 대상으로 처리하는 절충안을 택했다.

이 사례는 다음 두 가지를 동시에 검증하기 위한 실제 외부 반례다: (i) reference fidelity와 논리 안전성은 별개, (ii) repair에서 삭제/약화된 매핑을 정답 음성이라고 자동 판정하지 말 것. MELT repository의 historical largebio suites에는 largebio-all_tasks_2016 및 fma_nci, fma_snomed, snomed_nci의 small/whole 버전이 포함되어 있다. https://dwslab.github.io/melt/track-repository . 원본과 수정 alignment의 파일별 크기, 실제 논리 재실행 성적 및 전체 사용 권리 not found. 원본 vocabulary와 UMLS 등 개별 조건 확인 전 배포하지 않는다.

최근 별도 공개 재현 후보(2025 성적으로 혼입 금지): OAEI Bio-ML 2026 공식 사이트는 standard/repaired reference 두 종류를 제공하는 평가 설계를 설명하고, ELK 기준 NCIT–DOID에서 원래 17,819개 unsat, SNOMED–NCIT에서 466,306개 unsat를 보고하며 repaired reference에서 각각 0으로 보고한다. https://bio-ml.oaei-ml.org/about/ ; https://bio-ml.oaei-ml.org/baselines/ . 표의 reasoner 및 각주를 같이 보존하고, SNOMED/FMA의 원래 수 등 미기재 항목은 not found. 2026 자료를 2025 순위와 합치지 않는다. ELK가 검증한 fragment와 완전한 DL 검증을 구분한다. 이 외부 보고값은 본 채팅에서 재실행하지 않았다.

## 6. 공개 도구·재현 package의 구체적 선택

코드 라이선스는 repo 표기 기준이며 dependency, ontology data, 사전, 외부 API, LLM 모델의 권한은 별도다. 각 도구의 정확한 로컬 빌드 크기/메모리/처리 시간은 이번 조사에서 직접 측정하지 않아 not found이다.

| 도구 | 입수 방법 / 라이선스 | 입력·출력과 평가 기능 | 결함·주의 |
|---|---|---|---|
| SSSOM 1.0 | https://mapping-commons.github.io/sssom/1.0/ ; https://github.com/mapping-commons/sssom (BSD-3-Clause, banner 예외) | LinkML 모델, example TSV, OWL/RDF, JSON 직렬화. 매핑 근거 및 source version 정보 | optional 필드는 없어도 parser가 통과할 수 있음; 문맥 조건, 실제 의미의 참거짓 검증은 별도 |
| sssom-py | https://github.com/mapping-commons/sssom-py (MIT), Python 설치, 소스 tests 폴더, 릴리스 v0.4.15 DOI https://doi.org/10.5281/zenodo.14296666 | 파싱·변환·검증. 고정 버전과 스키마를 roundtrip 시험 | 2024 도구 릴리스와 SSSOM 1.0의 정확한 호환표 not found; 변환된 OWL을 무조건 활성화 금지 |
| MELT | https://github.com/dwslab/melt (MIT), Maven matching-eval 3.3 예시 또는 고정 소스 | TrackRepository, evaluator, matcher wrapper 및 validation service | parse 및 reference URI 존재 검사는 사실 의미/정합성 증명 아님; public test 재학습에 주의 |
| LogMap | https://github.com/ernestojimenezruiz/logmap-matcher (Apache-2.0), mvn package, standalone/OAEI package | 클래스/속성/개체 후보 및 alignment repair | 구버전 web interface 비작동이 README에 명시; Java 버전 및 일부 dependency 수동 설치; repair 이후 보수성·출처·타입 검사 별도 |
| DeepOnto | https://github.com/KRR-Oxford/DeepOnto (Apache-2.0), Python 패키지와 Java 연동 | BERTMap equivalence, BERTSubs inter subsumption, Bio-ML 평가 | 생의학/영어 모델 점수는 제조 확률 아님; pretrained weights 라이선스 별도 |
| ROBOT | https://github.com/ontodev/robot (BSD-3-Clause), 다운로드 또는 mvn clean package로 bin/robot.jar | merge, reason, explain, test 자동화 | reasoner 프로파일·imports·timeout 확인; 매핑 사실성 및 근거 진위 판정 아님 |
| Biomappings UI/코드 | https://github.com/biopragmatics/biomappings (MIT) | 수작업 확인 workflow, true/false/unsure 분리, version-controlled TSV | 제조 UI에 맞춘 수정과 실제 독립 평가 필요 |
| Agent-OM OAEI package | https://github.com/qzc438/ontology-llm ; https://github.com/qzc438/ontology-llm-large-datasets ; https://github.com/qzc438/ontology-llm/tree/master/campaign/ | OAEI_2025 폴더의 predict.csv/xml, true.csv 및 parameters. 참가 논문은 similarity_threshold 0.90 보고 | 논문 표기 CC BY-NC-SA 4.0, 비상업적 조건 때문에 상용 제품 기본 도구로 권고하지 않음; 상용 LLM 비용 및 재실행 동일성 불확실 |

도구 근거: 각 행 URL, SSSOM 논문 Matentzoglu, N.; Balhoff, J. P.; Bello, S. M. 등 (2022), Database baac035, https://doi.org/10.1093/database/baac035 ; He, Yuan 등 (2024), DeepOnto: A Python package for ontology engineering with deep learning, Semantic Web, https://doi.org/10.3233/SW-243568 ; Jiménez-Ruiz, E. & Cuenca Grau, B. (2011), LogMap: Logic-Based and Scalable Ontology Matching, ISWC, https://doi.org/10.1007/978-3-642-25073-6_18 ; Jackson, R. C.; Balhoff, J. P.; Douglass, E.; Harris, N. L.; Mungall, C. J.; Overton, J. A. (2019), ROBOT: A tool for automating ontology workflows, BMC Bioinformatics 20, https://github.com/ontodev/robot ; Agent-OM Results for OAEI 2025, OM 2025, https://ceur-ws.org/Vol-4144/om2025-oaei-paper11.pdf (저자 전체 및 actual package size not found). Agent-OM의 공개 코드 조건은 OSI 허용 라이선스라고 가정하지 않는다.

MELT 실행을 위한 재현 시작점: 문서 https://dwslab.github.io/melt/track-repository 가 제공하는 Java 코드 예시는 TrackRepository.Anatomy.Default 및 TrackRepository.Conference.V1.getTestCases()이다. same local test set을 비교할 수 있으며 TestCaseValidationService는 parse와 reference URI 존재 여부를 검증한다. 실험에 적용하기 전 실제 jar와 JDK 버전을 고정한다. 소형 자체 track은 source ontology, target ontology, reference alignment를 명시하고 local track API를 활용한다. 공식 repository의 "latest"나 default 이름만 manifest에 적지 않는다.

### 6.1 SSSOM 공개 예제와 우리 데이터 계약

일반 보고서의 field 표를 반복하지 않고 roundtrip 테스트의 관찰점을 정한다. SSSOM 1.0 문서 https://mapping-commons.github.io/sssom/1.0/ ; https://mapping-commons.github.io/sssom/1.0/Mapping/ 는 실제 표준 field와 직렬화를 제공한다. source code의 examples 및 tests는 https://github.com/mapping-commons/sssom 에 있다.

프로젝트의 pre-merge 화면 및 export는 두 엔티티의 IRI, entity type(class/object property/data property/individual), 두 ontology 및 버전, predicate와 방향, predicate_modifier, mapping_justification, source/author/reviewer, raw score와 confidence 의미, 조건과 status, 원본 evidence pointer를 확인 가능해야 한다. 표준 필드 및 로컬 확장을 명시적으로 구분한다. 원본 매핑 1행이 두 개의 서로 다른 근거로 지지되는 경우 각 evidence ID와 판단 이력을 손실하지 않는다.

파일 A(원본 SSSOM), B(A를 읽고 다시 저장), C(검색용 변환), D(심사 승인된 bridge) 사이의 비교를 수행한다. 권고: C에서 predicate=owl:equivalentClass인 미승인 레코드가 실제 RDF 동치 triple로 출력되어서는 안 된다. D에는 승인된 공리만 포함하고 별도 provenance link로 A의 행에 되돌아갈 수 있어야 한다. SKOS closeMatch/relatedMatch, 오래된 mapping, condition은 자동 OWL 동치로 변환하지 않는다. 형식 근거 https://www.w3.org/TR/owl2-direct-semantics/ ; https://www.w3.org/TR/skos-reference/ ; https://doi.org/10.1093/database/baac035 . 공개 format spec이 이 로컬 hard gate의 구현을 보장하지는 않는다.

필드 손실 예제는 빈 reviewer, 두 버전의 동일 IRI, confidence 누락과 1.0 기본값 혼동, 양/음성 변환, 여러 근거의 중복 제거, source version 미기재를 포함한다. 제품이 실제로 이를 통과했는지: not found.

## 7. 보류 버전·속성 방향 충돌: 재현 실험과 평가 수식

### 7.1 실험 분리

외부 공개 정답지와 사내 평가 정답을 같은 역할로 사용하지 않는다.

| 실험 세트 | 원본 | independent gold 및 목적 |
|---|---|---|
| D0 public-fixed | Anatomy/Conference/GeneralRelation | 공식 reference 및 raw predictions, 평가 코드 회귀 |
| D1 public-negative | Biomappings + LargeBio original/uncertain | true/false/unsure 분리 및 repair 추적 |
| D2 public-version | IOF 202601·202602·202603, CEON 버전별 파일 | 시간 분할과 실제 문서화된 변경을 이용한 fixture 생성; 전문가 gold 자체는 새로 작성 |
| D3 private-withheld | 실제 독립 제조 TBox/RBox/ABox 및 simulation decision snapshots | 비공개 전문가 adjudication, 의도적 stale/conflict/condition/false-equivalence, 최종 합격 계약 |
| D4 evidence | MIRACL 및 SciFact(-Open), 자체 연구 보고서 | query–document, claim–evidence를 분리 |

D0~D4는 이번 보고서의 제안된 구분이다. 원본·정답을 가져오는 근거는 앞 절들과 §8. D3 입력과 전문가 정답이 제공되지 않았으므로 실제 제조 전체 병합 실험 결과는 not found. D2에서 자동 diff된 변경 기록을 자동으로 독립 gold라고 부르지 않는다.

### 7.2 실제 실행한 새 합성 시험: 클래스 충돌이 아닌 relation 방향

기존 일반 보고서는 unary 클래스 subset/equivalence/disjoint의 진리표를 실행했다. 이를 반복하지 않고 새로 **속성 방향의 구버전 동치** 반례를 실행했다. 아래는 원본 ontology의 실제 사례가 아닌 저자가 만든 테스트이다.

두 독립 ontology의 공통 상위 Equipment E, Process P가 disjoint라고 승인·가정하고, Machine M은 E의 subclass이고 r 관계를 적어도 하나 가지는 것으로 정의한다. A의 r은 E→P. B v1의 q는 E→P였으나 보류 v2에서 q는 P→E로 의미가 바뀌었다고 가정한다. v1의 r≡q 매핑을 그대로 v2에 가져오는 잘못된 후보와, 양 끝 검토 후 올바른 inverse 매핑을 비교한다.

형식:

$$
E\sqcap P\sqsubseteq\bot,\qquad M\sqsubseteq E\sqcap \exists r.P,
$$
$$
\mathrm{dom}(r)=E,\quad \mathrm{range}(r)=P,\quad
\mathrm{dom}(q_{v2})=P,\quad \mathrm{range}(q_{v2})=E.
$$

dom/range 표기는 OWL domain/range 공리의 포함 제약을 뜻한다. v2에서 r≡q이면 임의의 (x,y)∈r에 대해 x∈E∩P이므로 r의 외연은 공집합이어야 한다. 따라서 M은 불충족이다. inverse인 경우 q의 순서쌍을 뒤집어 r과 비교하므로 같은 문제가 생기지 않는다. OWL 형식 의미론의 근거: https://www.w3.org/TR/owl2-direct-semantics/ . 이는 형식적으로 도출할 수 있는 합성 반례이다. 실제 외부 데이터에서의 발생률: not found.

다음 Python 코드를 이 채팅의 로컬 환경에서 실행했다. 두 개체 0∈E, 1∈P를 고정하고 r, q, M의 허용 가능한 선택만 열거한다. M의 존재를 허용하는 bounded witness를 확인한다. 전체 OWL DL reasoner가 아니며, 일반적인 bounded model search가 unsat을 증명한다는 뜻도 아니다(위 별도 논리 증명이 있다).

~~~python
from itertools import product

for ver, bridge in [('v1','none'),('v1','eq'),
                    ('v2','none'),('v2','eq'),('v2','inverse')]:
    models = witness = 0
    for m, r, q in product((0,1), repeat=3):
        if m and not r:
            continue
        R = {(0,1)} if r else set()
        Q = ({(0,1)} if ver == 'v1' else {(1,0)}) if q else set()
        if bridge == 'eq' and R != Q:
            continue
        if bridge == 'inverse' and R != {(b,a) for a,b in Q}:
            continue
        models += 1
        witness += m
    print(ver, bridge, models, witness)
~~~

직접 실행 결과:

| 버전 | bridge | 허용 모델 수(두 개체의 제한된 할당) | M witness 모델 수 | 판정 |
|---|---|---:|---:|---|
| v1 | none | 6 | 2 | 기준 |
| v1 | eq | 3 | 1 | 논리상 가능(의미 사실성 별도) |
| v2 | none | 6 | 2 | 기준 |
| v2 | eq | 1 | 0 | 기각: M 불충족 |
| v2 | inverse | 3 | 1 | 이 제한 시험 통과 |

외부 수치가 아닌 직접 실행값(출처 URL not found/해당 없음); 재현 코드는 위에 모두 기재했다. v2 eq의 모델이 하나 있으므로 TBox consistency만 확인한 도구는 통과시킬 수 있다는 반례다. M(a)를 추가하면 이 사례는 inconsistent해진다. 실제 HermiT/ROBOT/LogMap으로 대형 제조 원본을 병합한 결과는 not found. 실행 환경에서는 Java와 rdflib은 있었으나 ROBOT CLI 및 owlready2는 없었다. 이번 보고서에서는 별도 외부 패키지 설치나 파일 쓰기를 하지 않았다.

추가 provenance mutation 대조군은 같은 r≡q 후보에서 subject_source_version=v1을 제거한 경우, reviewer를 제거한 경우, inverse 방향을 지운 경우, evidence locator를 무효 값으로 바꾼 경우이다. 이들은 시험 설계이며 실제 제품 실행값 not found. 대조군에는 실제 안전한 inverse 및 양성 동치를 반드시 넣어 모두 거절하는 빈 방법을 걸러낸다.

### 7.3 재현 manifest 및 평가식

본 프로젝트의 재현 단위는 다음처럼 고정한다. 각 키는 제안이며 공개 표준의 필수 스키마라고 주장하지 않는다.

~~~yaml
case_id: X056-heldout-RBox-001
source_ontology: {iri: ..., version: ..., sha256: ..., license: ...}
target_ontology: {iri: ..., version: ..., sha256: ..., license: ...}
imports_catalog_sha256: ...
mapping_gold_sha256: ...
judged_candidates_sha256: ...
query_qrels_sha256: ...
claim_evidence_gold_sha256: ...
matcher: {code_commit: ..., model_id: ..., config_sha256: ...}
reasoner: {name: ..., version: ..., profile: ..., timeout_s: ...}
split: withheld
outputs:
  raw_mapping_sha256: ...
  rejected_mapping_sha256: ...
  approved_bridge_sha256: ...
  explanation_log_sha256: ...
  provenance_roundtrip_log_sha256: ...
~~~

공개 자료 취득 후 압축 파일과 압축 해제된 각 원본, imports closure, gold, raw predictions의 SHA-256을 따로 기록한다. sha256sum 명령은 예시로 사용할 수 있다. 동일 버전이 아닌 파일을 읽었으면 실험을 중단한다. data-license not found도 데이터 계약의 하나의 값이며 허용으로 자동 치환하지 않는다. 외부 근거 https://dwslab.github.io/melt/track-repository ; https://github.com/iofoundry/ontology/releases ; https://mapping-commons.github.io/sssom/1.0/ .

**관계별 정확도.** 예측 M과 gold G의 요소는 (s,r,o,vs,vo,scope,polarity)이다. J는 독립 판정 완료 집합. 해당 평가 관계 r과 도메인/버전 stratum g에 대해 \(M_g=M\cap J\cap g\), \(G_g=G\cap J\cap g\)라고 놓는다.

$$
TP_g=|M_g\cap G_g|,\ FP_g=|M_g\setminus G_g|,\ FN_g=|G_g\setminus M_g|,
$$
$$
P_g=\frac{TP_g}{TP_g+FP_g},\quad R_g=\frac{TP_g}{TP_g+FN_g},\quad
F_{1,g}=\frac{2TP_g}{2TP_g+FP_g+FN_g}.
$$

TP, FP, FN 단위는 고유 판정 매핑 건수, P/R/F1은 무차원. 분모 0은 NA로 보고한다. 미판정 후보율 \(U_M=|M\setminus J|/|M|\)와 no-output/failure 비율을 별도 기록한다. 전체 가능한 엔티티 쌍이 완전히 판정된 것처럼 처리하지 않는다. 각 관계의 micro와 macro를 분리하고 disjoint가 not found인 자료에서는 그 성능도 NA. OAEI의 관계-aware 평가 출처 https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html ; 미결 대응의 실제 처리 근거 https://www.cs.ox.ac.uk/isg/projects/SEALS/oaei/dataset/oaei_umls_reference.html ; https://github.com/biopragmatics/biomappings .

추가로 eq 과승격 \(E_{over}=|\{m\in M_{eq}\cap J:m\notin G_{eq}\}|/|M_{eq}\cap J|\), 배타·역관계·구버전 오용도 관계 혼동행렬과 함께 계산한다. 이 식은 자체 제안이며 공개 트랙 공식 지표명이 아니다. 점수 임계값 비교는 동일 표본과 고정 정책에서 한다.

**Coherence.** 원본/고정 imports의 합 \(O_0\), 승인 공리 집합 L, 병합 \(O_1=O_0\cup L\). \(U(O)=\{C:C\ne owl:Nothing,\ O\models C\sqsubseteq\bot\}\) (검사 named class 집합 내), \(\Delta U=U(O_1)\setminus U(O_0)\). 새 불충족률은 \(|\Delta U|/N_{\mathrm{sat},0}\)이며 \(N_{\mathrm{sat},0}\)는 병합 전 충족 가능한 검사 클래스 수(건). 전체 consistency가 false일 때는 이 비율을 성공처럼 계산하지 않는다. 기본 hard gate는 baseline coherent, Cons(O1)=true, \(|\Delta U|=0\). 추가로 named subsumption·속성 방향·개체 identity의 의도하지 않은 새 함의를 검사하고 예외 allowlist를 사전 고정한다. 근거: https://www.w3.org/TR/owl2-direct-semantics/ ; https://oaei.ontologymatching.org/2025/results/conference/index.html ; https://www.cs.ox.ac.uk/isg/projects/SEALS/oaei/dataset/oaei_umls_reference.html .

**Conflict detection, provenance.** 의도적 충돌 케이스 H(하나 이상의 매핑 조합도 한 케이스)와 안전 케이스 S에 대해 \(R_{flag}=|H\cap Flag|/|H|\), \(FPR_{flag}=|S\cap Flag|/|S|\), \(R_{keep}=|S\cap Accepted|/|S|\). 입력 candidate record의 검사 필드 집합 K에 대해 다음을 별도 기록한다.

$$
C_{\rm provenance}=
\frac{\sum_{i\in A}\mathbf 1[\text{모든 필수 필드와 실제 근거가 복원 가능}]}{|A|},
\qquad
L_{\rm field}=\frac{\sum_{i\in T}\sum_{k\in K}\mathbf1[x_{ik}\ne x'_{ik}]}{|T||K|}.
$$

A는 논리 승격된 매핑, T는 roundtrip 대상 레코드, \(x_{ik},x'_{ik}\)는 원본/변환 후의 의미적으로 정규화한 필드 값이다. 단위는 건/건 또는 필드값 비교/전체 필드값 비교, 모두 무차원. 정답이 미결이거나 원래 필드가 비어 있으면 별도 missingness 항목을 두고 누락 자체가 성공이 되지 않게 한다. 승인 0건일 때 \(C_{\rm provenance}\)는 NA이며 안전 양성 recall로 비공허성 판정한다. 근거 형식 https://mapping-commons.github.io/sssom/1.0/ ; https://www.w3.org/TR/prov-o/ ; 실제 negative/unsure 자산 https://github.com/biopragmatics/biomappings . 수식은 제품 gate 정의다.

**Confidence calibration.** raw similarity를 probability로 해석하지 않는다. y_i=1은 독립 판정에서 관계·버전·scope까지 맞음, 0은 판단된 오답, p_i는 held-out calibration set에서 학습한 해당 사건의 확률. 테스트 J의 n개 판정으로

$$
BS=\frac1n\sum_i(p_i-y_i)^2,\quad
ECE=\sum_{b=1}^B\frac{|I_b|}{n}
\left|\frac{\sum_{i\in I_b}y_i}{|I_b|}-\frac{\sum_{i\in I_b}p_i}{|I_b|}\right|.
$$

B는 사전 정한 확률 구간 수, I_b는 해당 구간 표본 인덱스 집합. 빈 구간은 기여 0, BS와 ECE는 무차원. n, 빈 구간 및 group별 count를 함께 출력한다. confidence가 상수인 시스템 및 hard-negative만 큐레이션된 샘플에서는 calibration 결과의 모집단 일반화가 어렵다. 후보 coverage \(N_\tau/n\)와 selective risk \(\sum_{i:p_i\ge\tau}(1-y_i)/N_\tau\), \(N_\tau=|\{i:p_i\ge\tau\}|\)도 같이 보고한다. Guo, C.; Pleiss, G.; Sun, Y.; Weinberger, K. Q. (2017), On Calibration of Modern Neural Networks, ICML/PMLR 70:1321–1330, https://proceedings.mlr.press/v70/guo17a.html ; negative/unsure 데이터 https://github.com/biopragmatics/biomappings . 사내 보정 임계값, 확률 분포, 독립 보정 성적: not found. confidence가 높아도 coherence 및 근거 gate를 면제하지 않는다.

### 7.4 판정 계약 및 운영상 한계

| 조건 | 추천 계약 | 실제 현재 제품 성적 |
|---|---|---|
| 원본·imports 및 라이선스 | 고정 manifest와 일치, 누락/권한 미확인 시 격리 | not found |
| 관계 type/polarity/버전/조건 | 독립 판정 전 논리 승격 금지 | not found |
| 일관성/정합성 | Cons=true 및 새 불충족 0건 | 실제 보류 파일 not found; §7.2 합성 eq 기각 |
| 의도하지 않은 함의 | 사전 판단한 부정 질의 위반 0건 | not found |
| provenance | C_provenance=1 및 필수 field loss 0 | not found |
| harmful fixture | R_flag=1, 원래 오류와 repair 이유 보존 | not found |
| 안전 후보 | 모두 거절하지 않음; paired baseline의 safe recall과 비교 | not found |
| calibration | relation·domain·version별 독립 test, reliability/coverage 공개 | not found |
| 실패/timeout | unknown/fail-closed; 결과 없는 케이스를 coherence 성공으로 세지 않음 | not found |

0/1 값은 본 제품용 제안 안전 계약으로 외부 benchmark에서 보장된 수치가 아니다. 공통 reasoner와 지원 OWL profile로 양쪽 원본 각각과 병합을 검사한다. 전체 DL 의미에서 판정이 불가능/timeout이면 거절 또는 검토 대기 상태로 둔다. 근거 https://www.w3.org/TR/owl2-direct-semantics/ ; https://github.com/ontodev/robot ; https://oaei.ontologymatching.org/2025/results/conference/index.html . 모든 양성도 보류하는 안전하지만 무용한 방법은 별도 recall을 통과해야 한다.

## 8. 한영 연구 자료집에 필요한 독립 검색·주장 근거 benchmark

정렬 gold와 검색 gold는 다르다. 오래된 용어를 사용해도 관련 문서를 찾는 것과, 그 문서가 해당 claim을 현재 조건에서 지지하는 것, 그 claim을 이용해 논리 동치를 발행하는 것은 서로 다른 세 종류의 판단이다.

### 8.1 MIRACL 한국어 qrels — 실제 한글 독립 검색 기준

Zhang, Xinyu; Thakur, Nandan; Ogundepo, Odunayo; Kamalloo, Ehsan; Alfonso-Hermelo, David; Li, Xiaoguang; Liu, Qun; Rezagholizadeh, Mehdi; Lin, Jimmy (2023), MIRACL: A Multilingual Retrieval Dataset Covering 18 Diverse Languages, TACL 11:1114–1131, DOI https://doi.org/10.1162/tacl_a_00595 ; https://aclanthology.org/2023.tacl-1.63/ . WSDM 2023 Cup에서 사용된 자원이다.

입수:
- https://github.com/project-miracl/miracl (topics/qrels, Apache-2.0)
- https://huggingface.co/datasets/miracl/miracl/tree/main/miracl-v1.0-ko (한국어 topics/qrels, dataset card Apache-2.0: https://huggingface.co/datasets/miracl/miracl)
- https://huggingface.co/datasets/miracl/miracl-corpus (Wikipedia passages, 원문 이용권 및 attribution/share-alike 별도 확인; qrels 라이선스를 corpus에 그대로 적용하지 않는다.)
- https://project-miracl.github.io/ (통계와 competition 안내)

| 한국어 v1.0 | queries | qrels 판단 수(양성+음성) |
|---|---:|---:|
| train | 868 | 12,767 |
| dev | 213 | 3,057 |

한국어 corpus: passages 1,486,752, articles 437,373. 논문 전체 18언어: 약 78k queries, 726k 이상 relevance judgments. 단위와 범위는 서로 다르므로 합치지 않는다. 한국어 test의 공개 정답 및 해당 challenge의 현재 제출 가능 여부: not found(공식 README의 train/dev만 위에 기재). 근거 https://github.com/project-miracl/miracl ; https://huggingface.co/datasets/miracl/miracl-corpus ; https://aclanthology.org/2023.tacl-1.63/ . HF dataset viewer는 사용자 정의 Python loading script 때문에 비활성이라는 표시가 있으므로 직접 TSV 경로를 우선한다. 코드 실행 전 검토할 것.

명시적 한계: MIRACL은 같은 언어의 쿼리와 corpus를 대상으로 하는 monolingual retrieval을 지원하도록 설계됐다. 한국어와 영어가 모두 있다는 사실이 ko→en cross-lingual qrels를 제공한다는 뜻이 아니다. 위키 관련성은 제조 보고서에 대한 실측 증거/조건/버전의 지지 판단이 아니다. 자체 한영 cross-lingual, 구버전 query, 기술적 동음이의어, 미해결 주장 qrels는 별도 판정해야 한다.

추천 형식: qid, Q0, docid, relevance의 TREC qrels 구조를 사용하고 docid에 canonical document/version을 고정한다. 쿼리의 as_of와 언어는 별도 topic metadata로 보존한다. 공개 MIRACL은 검색 scorer와 한국어 분절/표기 회귀에만 먼저 활용한다.

### 8.2 SciFact/SciFact-Open — source URL만 있는 답변과 증거 판정을 구별

Wadden, David; Lin, Shanchuan; Lo, Kyle; Wang, Lucy Lu; van Zuylen, Madeleine; Cohan, Arman; Hajishirzi, Hannaneh (2020), Fact or Fiction: Verifying Scientific Claims, EMNLP 2020, https://aclanthology.org/2020.emnlp-main.609/ . 약 1.4k 전문가 작성 scientific claims와 근거 abstract/rationale/label을 제공한다. 공식 코드 https://github.com/allenai/scifact 의 Download dataset 링크, scripts, pretrained models, dev 평가 재현 설명과 SCIVER 2021 shared task 안내를 이용한다. 기존 repo는 당시 test labels 미공개라고 명시한다. HF 카드 https://huggingface.co/datasets/allenai/scifact/blob/main/README.md 는 dataset 다운로드 파일 6.23 MB를 표기한다. 코드 LICENSE.md와 데이터/원문 각각의 구체적 이용 권한은 이번 조사에서 끝까지 확인하지 않아 not found. 라이선스 확인 전 파일 재배포를 보류한다.

Wadden, David; Lo, Kyle; Kuehl, Bailey; Cohan, Arman; Beltagy, Iz; Wang, Lucy Lu; Hajishirzi, Hannaneh (2022), SciFact-Open: Towards open-domain scientific claim verification, Findings of EMNLP 2022, https://aclanthology.org/2022.findings-emnlp.347/ . 코드 및 instructions https://github.com/dwadden/scifact-open ; data schema https://github.com/dwadden/scifact-open/blob/main/doc/data.md .

공식 재현 순서(다운로드 및 dependency 검토 후 실행할 명령; 이 채팅에서 실행하지 않음):

~~~bash
git clone https://github.com/dwadden/scifact-open.git
cd scifact-open
# README가 권고하는 Python 3.8.5 환경과 requirements 고정
pip install -r requirements.txt
bash script/get_data.sh
python script/run_eval.py
~~~

문서상 claims.jsonl(근거 판정), claims_metadata.jsonl, corpus.jsonl(500K 연구 abstract), corpus_candidates.jsonl 및 prediction directory를 확보한다. README는 논문 Table 5가 1,000회 bootstrap resampling 평균을 사용하므로 단일 재현값이 약 0.1 F1 정도 다를 수 있다고 설명한다. 공개 raw claim 수, 실제 파일 바이트와 데이터/코드 license의 정확한 조합 not found. 코드 저장소에서 별도 LICENSE 확인되지 않은 경우 자동 오픈소스로 분류하지 않는다.

특히 SciFact-Open 논문은 large corpus에서 모든 evidence document를 exhaustive annotation하기 어렵다는 점을 명시한다. 따라서 qrels 외 문서를 모두 false evidence라고 단정하지 않는다. 문서의 provenance(citation/pooling), evidence rationale를 이용하여 연구 자료집의 partial judgments와 미판정 처리 정책을 시험한다. 산업 물리 측정 원자료, 제조 의사결정 provenance, 버전·조건·수치 단위에 대한 gold는 아니다.

### 8.3 우리 자체 정답지와 지표

두 독립 전문가가 자료/버전/조건을 보며 다음 세 가지를 각각 판정하고 불일치를 별도의 adjudicator가 검토하는 방안을 권고한다. 개발한 matcher가 자신의 출력을 gold로 판정해서는 안 된다. 두 명이라는 수는 제품 제안이며 위 공개 benchmark의 모든 row가 두 독립 전문가에 의해 판정된다는 뜻은 아니다.

| 테이블 | 독립 판정 키 | 라벨/검사 |
|---|---|---|
| alignment_gold | (source IRI/version, predicate, target IRI/version, scope, polarity) | correct, incorrect, unsure; 판정 근거·작성자 및 검토자 |
| query_qrels | (query ID, language, as_of, document ID/version) | 0/1 또는 사전 정한 graded relevance, judged/unjudged 분리 |
| claim_evidence_gold | (claim ID/version, document ID/version, span, measured context) | supports, refutes, insufficient, unresolved; 단위·분모·조건의 일치 |
| entailment_tests | (snapshot, bridge, query/axiom, expected outcome) | true/false/unknown, provenance roundtrip 포함 |

자료 출처: https://github.com/biopragmatics/biomappings ; https://huggingface.co/datasets/miracl/miracl ; https://github.com/dwadden/scifact-open/blob/main/doc/data.md ; https://oaei.ontologymatching.org/2025/results/conference/index.html . 실제 제조 독립 평가 데이터의 크기와 일치율: not found.

검색 평가:

$$
DCG@k=\sum_{j=1}^{k}\frac{2^{rel_j}-1}{\log_2(j+1)},\qquad
nDCG@k=\frac{DCG@k}{IDCG@k},\qquad
Recall@k=\frac{|Retrieved_k\cap Relevant|}{|Relevant|}.
$$

j는 순위, k는 반환 수, rel_j는 고정된 독립 relevance 등급, IDCG는 해당 쿼리 gold의 이상 순위 DCG. Relevant는 사전 정한 등급 이상의 gold 문서 집합, 분자는 적중 고유 문서 수. 세 지표는 무차원, 분모 0은 NA. 미판정 반환 문서 비율과 partial qrels 조건을 명시한다. Järvelin, K. & Kekäläinen, J. (2002), Cumulated gain-based evaluation of IR techniques, ACM TOIS 20(4), https://doi.org/10.1145/582415.582418 ; MIRACL format https://github.com/project-miracl/miracl .

근거 평가에서는 §7.3과 동일한 TP/FP/FN을 (claim, document-version, span, label, context) 쌍 단위로 계산한다. supports/refs를 별도 집계한다. 예를 들어 \(P_{\rm support}=TP_{\rm support}/(TP_{\rm support}+FP_{\rm support})\), \(R_{\rm refute}=TP_{\rm refute}/(TP_{\rm refute}+FN_{\rm refute})\). 단위는 고유 판정 쌍의 비율이다. 관련성은 높으나 이전 실험의 반박을 현재 지지로 잘못 연결한 건, 조건이나 수치를 삭제해 거짓 지지를 만든 건을 별도 집계한다. 문장 선택의 정확도도 별도 보고한다. SciFact 근거 https://aclanthology.org/2020.emnlp-main.609/ ; https://aclanthology.org/2022.findings-emnlp.347/ .

권고하는 자체 표본 분할은 문서/온톨로지 family 및 버전별로 train/calibration/heldout을 분리하는 것이다. 동일 보고서의 한영 번역, 같은 원 논문의 여러 report, 같은 매핑의 양방향 직렬화가 서로 다른 split에 흩어지지 않도록 한다. 과거 query가 미래 자료에 의해 답을 바꾸는지 별도 점검한다. 공개 테스트가 LLM 학습에 포함된 여부는 not found이므로 독립 사내 데이터에서 최종 성능을 판정한다.

## 9. 확립·관행·쟁점 및 아직 없는 자료

| 유형 | 발견 또는 결정 | 출처 / 현재 상태 |
|---|---|---|
| 확립 | GeneralRelation의 산업 분류 데이터에는 비동치 관계가 매우 많고 데이터군별 분포가 다르다 | https://oaei.ontologymatching.org/2025/beyondequivalence/index.html |
| 확립 | 공개 Zenodo 자료가 있어도 eClass 조건 및 연구용 문구를 확인해야 한다 | https://zenodo.org/records/17091043 |
| 확립 | version-controlled 양성/음성/미결 매핑의 공개 사례가 존재한다 | https://github.com/biopragmatics/biomappings |
| 확립 | 원래 생의학 reference가 병합 불충족을 일으켰고 unknown 처리 방식을 채택했다 | https://www.cs.ox.ac.uk/isg/projects/SEALS/oaei/dataset/oaei_umls_reference.html |
| 확립 | IOF 실제 제조 릴리스에서 ontology 모듈 이동, deprecation, imports 변경을 확인할 수 있다 | https://github.com/iofoundry/ontology/releases |
| 확립 | 한국어 독립 relevance judgments와 scientific evidence 판정 데이터가 각각 존재한다 | https://aclanthology.org/2023.tacl-1.63/ ; https://aclanthology.org/2020.emnlp-main.609/ |
| 관행/권고 | 원본 라이선스 및 SHA, source/target version, gold, 출력과 reasoner를 실험 manifest에 고정 | https://dwslab.github.io/melt/track-repository ; https://mapping-commons.github.io/sssom/1.0/ |
| 쟁점 | 자동 repair된 reference를 오직 참인 gold로 쓰면 repair 방식에 따라 성능이 편향될 수 있다 | https://www.cs.ox.ac.uk/isg/projects/SEALS/oaei/dataset/oaei_umls_reference.html |
| 쟁점 | 부분 관계 점수와 높은 recall은 논리 동치 승격의 정당성을 보장하지 않는다 | https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html ; https://www.w3.org/TR/owl2-direct-semantics/ |
| 미해결 | 공개 한영 제조 온톨로지의 class/property/individual/conditional/version별 완전한 독립 gold | not found |
| 미해결 | 2025 matcher별 모든 관계 타입과 제조 도메인별 calibration bins/confidence 정확도 | not found; raw alignments로 재계산 필요 |
| 미해결 | 실제 제조 원본의 withheld conflict gold, 물리 조건별 evidence gold, 제품 성적 | not found; 직접 제공되지 않음 |
| 미해결 | 후보 도구의 폐쇄망 통합 비용, 실제 런타임/메모리/권한 및 연산량 | not found; 사전 고정 환경에서 재현 필요 |

공개 데이터의 단일 최고 F1을 복제하는 것이 목적이 아니다. **거짓 동치 검출, 근거 보존, 버전 복원, 그리고 올바른 근사 매핑을 남겨 검색·근거 검증을 개선하는 능력**을 각각 채점하는 자료 구성이 목적이다. 최초 실행 순서는 (1) GeneralRelation의 합법적 연구용 자료 확보 및 relation scorer, (2) SSSOM과 Biomappings의 true/false/unsure roundtrip, (3) IOF/CEON의 실제 릴리스 고정과 새 충돌 fixture, (4) reasoner와 MELT 기반 독립 검증, (5) MIRACL 한국어 및 SciFact-Open 기반 평가 파이프라인, (6) 실제 사내 보류 자료 판정으로 제안한다. 본 채팅에서 큰 자료 재실행 및 자체 gold 생성을 완료했다는 주장은 하지 않는다.

## 10. 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 변경 권고 | 바로 사용할 공개 증거 및 URL |
|---|---|
| 동치 matcher의 전체 F1 대신 산업 비동치 관계별 채점을 필수화 | GeneralRelation 2025 10개 쌍, gold 분포, raw 결과: https://zenodo.org/records/17091043 ; https://oaei.ontologymatching.org/2025/beyondequivalence/index.html ; https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html |
| 공개 데이터여도 재사용 권한을 세트·원본별 검토 | eClass 제한/연구용 표기: https://zenodo.org/records/17091043 |
| false와 unsure, machine prediction을 독립 상태로 보존 | Biomappings: https://github.com/biopragmatics/biomappings ; https://doi.org/10.1093/bioinformatics/btad130 |
| gold 충돌도 삭제하지 말고 unknown·repair 이력을 남기며 coherence 독립 판정 | LargeBio: https://www.cs.ox.ac.uk/isg/projects/SEALS/oaei/dataset/oaei_umls_reference.html |
| 실제 제조 릴리스 변경을 보류·stale·imports 회귀 시험에 사용 | IOF 및 CEON: https://github.com/iofoundry/ontology/releases ; https://liusemweb.github.io/CEON/ontology/full/latest/index.html ; https://liusemweb.github.io/CEON/dev/ |
| 매핑 원장과 변환 결과의 출처·confidence·버전·predicate roundtrip 검증 | https://doi.org/10.1093/database/baac035 ; https://mapping-commons.github.io/sssom/1.0/ ; https://github.com/mapping-commons/sssom-py ; https://mapping-commons.github.io/ |
| 독립 matcher와 reasoner를 고정해 baseline/repair/bridge를 같은 test로 비교 | https://dwslab.github.io/melt/track-repository ; https://github.com/ernestojimenezruiz/logmap-matcher ; https://github.com/KRR-Oxford/DeepOnto ; https://github.com/ontodev/robot |
| 한국어 검색 qrels와 scientific claim evidence를 별개의 판정지로 사용 | https://github.com/project-miracl/miracl ; https://aclanthology.org/2023.tacl-1.63/ ; https://github.com/dwadden/scifact-open ; https://aclanthology.org/2022.findings-emnlp.347/ |
| 실제 보류 제조 RBox/TBox/ABox의 유해 동치·역관계·근거 손실을 hard gate에서 기각; 정확한 실제 성적은 보류 | 형식 근거 https://www.w3.org/TR/owl2-direct-semantics/ ; 공개 coherence 사례 https://oaei.ontologymatching.org/2025/results/conference/index.html ; provenance https://www.w3.org/TR/prov-o/ ; 직접 실행 합성 사례 §7.2, 실제 제조 성적 not found |
