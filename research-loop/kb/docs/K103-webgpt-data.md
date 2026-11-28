---
id: K103-webgpt-data
question_id: K103
domain: knowledge-retrieval
source: webgpt-data
title: 한 질문에 정답 문서가 여럿인 다국어 검색 평가
origin: research-loop/README.md — 질문 ID별 복수 결과와 영문 질문·한영 원문 검색
---
# K103 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# K103 보완 연구 — 복수 보고서가 존재하는 한·영 연구 검색의 재사용 가능한 검증 자산

조사일: 2026-11-29. 기존 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/K103/webgpt.md (조회 blob SHA 95cf057f0f0beb63d00e195d903e228240b7d2e0)를 먼저 읽었다. 기존 보고서의 MIRACL, NTCIR-4/5 CLIR, HC4, NeuCLIR, SciFact, FEVER, 기본 검색 지표와 인공 예제는 다시 상세히 설명하지 않는다. 이번 관점은 **실제 내려받아 재사용할 수 있는 평가 자산, 그 판정의 정체, 권리, 원본과 파생본의 계보, 재현 가능성**이다.

표기: **확립**은 해당 논문/배포처에서 확인한 정의·관측 결과(해당 조건에서만), **관행**은 공개 평가 구현 및 배포 관례, **논쟁/한계**는 외삽·라벨 적합성·접근성에 대한 제한, **제안**은 K103을 위한 미검증 선택이다. **not found**는 이번 조사에서 해당 근거를 확인하지 못했다는 뜻이며 부재 증명이 아니다. 공개 웹 문서, 논문 본문, 데이터 카드, 배포 저장소를 확인했지만 실행 환경의 외부 네트워크 연결이 되지 않아 대규모 corpus/모델 다운로드와 실제 검색 실험은 수행하지 못했다. 따라서 공개 저자의 실측값, 본문의 산술 파생값, 실행 제안 및 미측정값을 분리한다.

## 0. 핵심 결론

기존 보고서가 찾아낸 한·영 직접 검색 자료를 바꾸기보다 다섯 종류의 **서로 다른 평가 자산**을 결합하는 편이 좋다.

| 보완할 결손 | 우선 자료 | 직접 확인할 수 있는 것 | 직접 확인할 수 없는 것 |
|---|---|---|---|
| 규칙의 조건이 바뀌면 관련 문서도 바뀌는가 | mFollowIR | 동일 질의의 수정된 조건에 대한 재판정, 순위 이동 | 한국어, 조건 완화에 대한 양성 추가, 처음부터 후보 검색 |
| 같은 정보 요구의 표현·번역이 여러 개인가 | UQV100, MultiEup-v2, Ko-StrategyQA | 패러프레이즈 가족, 다언어 질의, 부분적인 근거 회수 | 모두 동일 수준의 독립 사람 qrels인 것은 아님 |
| 관련 문서의 서로 다른 관점을 평가할 수 있는가 | TREC Web Diversity, NTCIR WWW | 하위주제별 판정, 복수 평가자의 등급 집계 | 원출처 실험이 독립인지 여부 |
| 검색 풀이 바뀌면 새로운 근거가 나타나는가 | SciFact-Open | 과학 주장에 대한 추가 근거 탐색 및 새 판정 | 한국어·버전 결정 그래프 전체 |
| 시점·미해결·측정 근거가 있는가 | LongEval, AVeriTeC, TSVer, MultiClaim | 시간 변화, 사실검증 근거, 시계열 증거, 다언어 사실검증 검색 | 시뮬레이션 결정의 시점별 유효성과 실제 물리 정확성 |

근거: https://arxiv.org/html/2501.19264v1 ; https://www.microsoft.com/en-us/research/publication/uqv100-a-test-collection-with-query-variability/ ; https://aclanthology.org/2024.mrl-1.23/ ; https://huggingface.co/datasets/NomaDamas/Ko-StrategyQA ; https://ir-datasets.com/clueweb12.html ; https://link.springer.com/chapter/10.1007/978-981-15-5554-1_1 ; https://aclanthology.org/2022.findings-emnlp.347/ ; https://clef-longeval-2023.github.io/data/ ; https://fever.ai/dataset/averitec.html ; https://aclanthology.org/2025.emnlp-main.1519/ ; https://aclanthology.org/2023.emnlp-main.1027/

**판정:** 한·영 혼합 기술 보고서, 동일 의도의 독립 다중 관련성 판정, 개별 원출처 증거 구간, 과거 별칭, 조건 변화, 버전 결정 그래프를 한꺼번에 검증하는 공개 통합 평가집은 not found. 공개 자료를 합쳐도 이것이 자동으로 해결되지는 않는다. 공개 평가 성적을 우리 시스템 합격선으로 복사하지 않고, 구성요소 단위 검증과 실제 연구 도서관의 독립 평가를 분리한다.

## 1. (a) 평가 결정과 관측 단위 — 공개 자료를 어떤 단위로 가져오는가

K103 제안: 검색 대상은 단일 정답 보고서가 아니라 요청 시점 t에 허용된 전체 문서 버전 중 관련 보고서 및 원출처 근거다. 원칙은 기존 보고서의 스냅샷·주제군·독립 근거군을 유지한다. 공개 자산을 합칠 때는 다음 레코드의 의미가 서로 다른 것을 먼저 확인한다.

| 단위 | 키/관측값 | 공개 자산 예 | 금표준으로 사용할 수 있는 범위 |
|---|---|---|---|
| 질의–문서 버전 | qid, doc_id@revision, r, assessor, condition | mFollowIR, NTCIR WWW | 사람이 특정 조건에서 판정한 관련성 |
| 같은 정보 요구의 질의 변형 | family_id, qid, language, variant | UQV100, MultiEup-v2 | 가족 분할·표현 강건성; 자동으로 의미가 정확히 같은 것은 아님 |
| 하위주제–문서 | qid, intent_id, doc_id, grade | TREC Diversity | 특정 관점 또는 요구 충족 여부 |
| 주장–근거 구간 | claim_id, source_id, locator, polarity, sufficient_set | SciFact-Open, AVeriTeC | 원문 지지·반박·충분성; 검색 관련성과 별개 |
| 수치·시간 근거 | claim_id, series_id, window, unit, value | TSVer | 구간에 맞는 시계열 근거를 고르는 능력 |
| 시점별 검색 | qid, corpus_snapshot, observed_at, label_source | LongEval | 문서 변화에 대한 검색 점수 안정성; 클릭 추정치이지 진실 판정 아님 |

각 공개 자료의 근거는 §2–4의 원문이다. 위 공통 스키마는 본 보고서 제안이다. 결정 당시 정보 I_t는 (허용 문서 스냅샷, 당시 그래프, 당시 용어집, 동결된 모델/인덱스)로 한정한다. 이후 결정·실험·미래 별칭은 입력 금지. 판정자는 질의 의도와 기준 시점·원출처를 보되 검색기 종류·순위 및 다른 평가자의 원판정은 보지 않는다. 과거 유효 조건을 묻는 질의에는 과거 버전을 검색할 수 있어야 한다. 제안의 배경: 버전·출처 표현 표준 https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/skos-reference/ ; 조건에 따른 재판정 https://arxiv.org/html/2501.19264v1 ; 시간 검색 자료 https://clef-longeval-2023.github.io/data/

### 1.1 '복수 판정'을 혼동하지 않기

세 가지는 별개다.

- 하나의 질의에 여러 문서의 관련성 판정이 있다: multi-qrels.
- 한 질의–문서 쌍을 여러 사람이 독립적으로 판정했다: inter-assessor raw judgments.
- 하나의 문서가 여러 주장 또는 하위주제를 지지한다: multi-intent/evidence labels.

NTCIR WWW의 복수 심사자 등급 합계, mFollowIR의 조건 전후 재판정, MultiEup-v2의 의회 토론 메타데이터, Ko-StrategyQA의 번역된 근거는 서로 다른 종류다. 이를 같은 '독립 관련성 라벨'로 합산해서는 안 된다. 특히 여러 자동 판정자나 같은 모델의 재샘플링은 사람 독립 판정의 대체 근거가 아니다. 출처: https://link.springer.com/chapter/10.1007/978-981-15-5554-1_1 ; https://arxiv.org/html/2501.19264v1 ; https://aclanthology.org/2024.mrl-1.23/ ; https://huggingface.co/datasets/NomaDamas/Ko-StrategyQA

## 2. (b)(d) 새로 추가할 검색 컬렉션과 공개 판정 자료

### 2.1 mFollowIR — 조건을 좁힐 때 관련성이 유지되는 잘못된 검색을 잡는다

Weller, Chang, Yang 등 (2025), ECIR, *mFollowIR: a Multilingual Benchmark for Instruction Following in Retrieval*. 출판 기록 https://eprints.gla.ac.uk/343694/ ; 원문 https://arxiv.org/html/2501.19264v1 (특히 §3–5 및 표 2–3).

HC4를 기반으로 기존 질의의 지시·서술 조건을 수정하고 기존 관련 문서들이 수정 조건도 만족하는지 다시 판정한다. 페르시아어 40개, 중국어 43개, 러시아어 40개, 합계 123 topic. 영어 지시로 외국어 문서를 찾는 CL 조건과 대상 언어로 지시한 동일 언어 조건을 구분한다. 고정 후보 풀 1,000 문서/질의의 reranking 문제이며 한국어 및 한·영 혼합 corpus 문제는 아니다.

| 대상 문서 언어 | topic 수 | 수정 전 평균 관련 문서/질의 | 수정 후 평균 관련 문서/질의 |
|---|---:|---:|---:|
| 페르시아어 | 40 | 10.8 | 5.4 |
| 중국어 | 43 | 10.7 | 5.9 |
| 러시아어 | 40 | 10.0 | 5.6 |

단위: 관련 문서 수/질의, 해당 데이터의 평균. 전후 조건이 달라진 동일 문서에 대한 라벨 변화라는 점이 중요하다. 감소율은 대략 44–50% (각 행에서 1−수정후/수정전 계산, 원 보고값은 반올림). 우리 데이터에서 그만큼 감소한다는 예측은 아니다. 영어에 능통한 두 작업자가 조건 수정·판정 작업을 수행했고, 현지어 표현 작성에 원어민/유창한 번역자가 참여했다. 동일 쌍 전체를 두 사람이 독립 평가한 원라벨 제공은 not found. 수정 지시는 원 관련성 범위를 좁히도록 설계되어, 원래 음성인 문서가 새로운 양성이 되는 조건 완화의 검증에는 적합하지 않다. 기존 관련 등급은 유지되거나 비관련으로 바뀌는 설계이다. 작업자의 조건 편집 및 판정에 30–60분/주제가 보고되었지만 기술 보고서 독립 판정 시간으로 옮겨서는 안 된다. 출처: https://arxiv.org/html/2501.19264v1

접근: https://huggingface.co/datasets/mteb/mFollowIRCrossLingual 및 원 배포 연결 https://huggingface.co/datasets/jhu-clsp/mFollowIR-cross-lingual-parquet-mteb ; FollowIR 코드 https://github.com/orionw/FollowIR (영어 기본판도 함께 있는 저장소이므로 mFollowIR의 명령/데이터 경로를 별도 확인). MTEB 배포 카드 ODC-BY 표기; DB 라이선스와 개별 뉴스 원문 권리는 구분. 배포 카드의 뷰어 오류가 관찰되었으므로 직접 파일 다운로드 후 스키마 검사 권고. 실제 압축 바이트 크기, raw 독립 판정자 레코드 제공, 원 뉴스의 재배포 일괄 허가 및 해당 코드의 명시적 라이선스 확인은 not found. 데이터와 코드 다운로드 실행 자체도 not found.

K103에 가져올 테스트: '빈 복귀 폐지 규칙'이라는 명칭이 같아도 특정 판·차량·대기 조건을 추가하면 관련성이 바뀌는 문제, 이전 버전과 새 버전이 동시에 검색되는 문제. 조건을 완화하거나 다른 비교군으로 바꿀 때 새 관련 문서가 생기는 별도 테스트를 직접 구축한다.

### 2.2 UQV100 — 동일 정보 요구에 대한 다양한 질의

Bailey, Moffat, Scholer & Thomas (2016), SIGIR, *UQV100: A Test Collection with Query Variability*. https://www.microsoft.com/en-us/research/publication/uqv100-a-test-collection-with-query-variability/ ; 배포 DOI https://doi.org/10.4225/49/5726E597B8376

확립: TREC Web 2013/2014의 100개 topic/subtopic backstory를 바탕으로 263명에게서 10,835개 질의를 모으고 정규화 및 철자 보정한 5,764개 질의 변형을 구성한다. 산술 평균 57.64개 변형/정보 요구. 모든 변형이 별도 topic이라는 해석은 금지한다. 후보 풀 구성과 판정 자료, 질의 변형, 설명, 검색 결과 및 judging instructions가 공개 자산의 핵심이다. 같은 정보 요구에 서로 다른 표현이 다량 존재할 때 랜덤 qid 분할 대신 backstory 단위 분할을 실험할 수 있다. 영문 검색이며 한국어·교차언어 질의 또는 개별 원출처 근거를 제공하지 않는다. 풀에서 발견하지 못한 관련 문서는 남을 수 있다.

접근: 위 DOI의 공개 자료, 원문 corpus는 ClueWeb12 관련 사용 계약을 별도 확인. https://lemurproject.org/clueweb12/index.php . 원 사이트가 안내하는 B13 데이터는 약 5천만 웹 페이지, 저장공간 500 GB, 연구용 비용 US$185, 전체 ClueWeb12는 약 7.33억 페이지, 8 TB, US$380 안내(배포처 표기 기준이며 결제/배송 실제 조건은 not found). 계약은 연구기관·사용자 권한과 원문 재배포 제한을 포함한다. 공개 질의/qrels만 이용하는 점수 평가와 corpus를 인덱싱하는 검색 재현은 별개다. UQV100 파생 데이터의 명시적 라이선스, 정확한 현재 다운로드 크기 및 모든 판정 쌍의 raw 심사자별 라벨은 not found.

### 2.3 MultiEup-v2 — 같은 질의가 여러 언어에 존재하지만 정답은 사람 검색 판정이 아니다

Yang, Jiang & Baldwin (2024), MRL workshop, 280–292, *MultiEup-v2* 관련 다국어 검색 연구. https://aclanthology.org/2024.mrl-1.23/ ; 논문 https://aclanthology.org/2024.mrl-1.23.pdf ; 배포 https://huggingface.co/datasets/unimelb-nlp/MultiEup-v2 ; 코드 안내 https://github.com/jrnlp/MLIR_language_bias

| 공식 논문 split | 발언 문서 수 | topic 수 |
|---|---:|---:|
| Train | 44,961 | 1,623 |
| Dev | 2,787 | 100 |
| Test | 2,589 | 100 |
| 합계 | 50,337 | 1,823 |

24개 유럽 언어를 다루며 여러 언어 표현의 질의와 혼합 문서를 비교할 수 있다. 원래 토론/태그 등의 메타데이터에서 관련성을 유도하므로 K103처럼 각 보고서의 내용과 조건을 독립적으로 읽어 부여한 graded qrels가 아니다. 토론 소속 정보가 검색 타당성의 대리 라벨일 수는 있으나 개별 조건 또는 독립 증거의 충분성을 증명하지 못한다. 한국어는 포함되지 않는다. 위 수치는 논문 표의 문서·topic 단위이다.

접근: HF 배포 카드 CC BY 4.0. corpus 원문 출처의 조건도 확인해야 한다. 카드 뷰어에서 Irish title 파싱 타입 불일치(ArrowInvalid)가 관찰되었다. 데이터 ID와 다언어 제목은 문자열 dtype으로 읽고 빈 제목 및 언어별 누락을 점검한다. HF 원시 split 표기와 논문의 실험 split을 동일하게 간주하지 말 것. 저장소에서 정확한 공식 split manifest 및 코드 실행 재현본, 전체 독립 raw 판단, 압축 크기는 이번 확인에서 not found. 논문 표는 원문 텍스트로 읽었고 PDF 페이지 화면은 캐시 오류로 확인하지 못했다.

### 2.4 Ko-StrategyQA — 실제 한국어/영어의 짝을 만들 수 있지만 번역 독립성은 없다

원자료: Geva, Khashabi, Segal, Khot, Roth & Berant (2021), TACL, *Did Aristotle Use a Laptop? A Question Answering Benchmark with Implicit Reasoning Strategies*. https://aclanthology.org/2021.tacl-1.21/ ; 코드와 데이터 안내 https://github.com/eladsegal/strategyqa . 2,780개 예제, 질문의 암묵적 추론을 하위 질문과 Wikipedia 근거 문단으로 구조화. 보고된 QA 정확도는 검색 Recall/nDCG가 아니다.

| 배포본 | 획득/권리/크기 | 판정의 한계 |
|---|---|---|
| 원 영어 StrategyQA | 저자 repo 및 논문, 별도 공개 JSON mirror https://huggingface.co/datasets/voidful/StrategyQA/tree/main (파일 약 12.8 MB 표기); 원 데이터 일괄 라이선스 세부 확인 not found | 선택된 근거 문단과 분해 질문; 모든 문단을 전수 관련성 판정한 corpus 아님 |
| NomaDamas/Ko-StrategyQA | https://huggingface.co/datasets/NomaDamas/Ko-StrategyQA ; 카드 Apache-2.0, 27.3 MB 표기; DeepL로 질문과 문단 번역 | 새 한국어 독립 심사 결과 아님; 원 근거의 번역 품질·ID 대응을 검증해야 함 |
| whooray/Ko-StrategyQA | https://huggingface.co/datasets/whooray/Ko-StrategyQA ; 검색용 BEIR 형식, 카드상 전체 qrels 약 5.52k 행, train 약 4.38k 행, 전체 subset 표시 약 41,774 행, 저장소 약 15 MB | qrels 행 수는 질문 수 아님. 분해 및 근거 그룹에 따른 qid suffix를 갖고 일부 근거 없는 예제를 제거; 원 QA의 train/test와 같다고 가정 금지 |
| MTEB용 Ko-StrategyQA | https://leaderboard.mteb.org/tasks/Ko-StrategyQA ; https://huggingface.co/datasets/taeminlee/Ko-StrategyQA | MTEB task 카드 CC BY 4.0 표기와 번역본 카드 Apache-2.0의 차이를 확인할 필요; 이번 원 배포 카드 일부 열기 오류, exact row/권리 계보 not found |

표의 크기는 페이지에 표시된 저장소/데이터 용량으로 같은 측정 방식의 다운로드 파일 크기 비교는 아니다. 원 Wikipedia 출처의 조건은 별도로 확인한다. HF 원문 JSON의 혼합 자료형 때문에 뷰어 파싱 오류가 있을 수 있어 원 JSON을 직접 읽는 방법을 권고한다. 한국어 번역은 같은 원 자료에서 파생되므로 훈련/검증 split을 양언어 별도로 랜덤 분할하면 안 된다. 한국어 질의의 자연스러움과 영어 의도 동등성은 독립 한국어 평가로 검토해야 한다. 사용자 데이터에 없는 문서를 음성으로 취급하는 것과 명시적 비관련 판정은 구분한다. 이 자료를 **양언어 정렬과 복수 근거 회수의 smoke test**로 사용하고, 한국어 graded gold로 사용하지 않는다.

### 2.5 TREC Web Diversity — 다른 관점을 읽게 하는지 검증

Collins-Thompson, Bennett, Diaz, Clarke & Voorhees (2013), TREC Web Track. 평가 자료 https://ir-datasets.com/clueweb12.html (clueweb12/trec-web-2013/diversity). 2013 세트 50질의, 46,985개 하위주제 판정 레코드; 이는 문서쌍 고유 개수와 다르다. 배포 메타데이터의 원 관련성 코드 -2,0,1,2,3,4를 구분한다. -2 junk는 단순 양성으로 변환하지 않는다. 동일 문서의 다른 하위주제 레코드는 별도 유지한다.

접근: ir_datasets에서 corpus 등록 및 qrels 획득, corpus 권한은 ClueWeb12 계약 https://lemurproject.org/clueweb12/index.php 에 따름. 2012 TREC data의 공식 ndeval 소스와 qrels도 참고할 수 있다: https://trec.nist.gov/data/web2012.html ; https://pages.nist.gov/trec21/overview/ . 2012는 ClueWeb09 계열이므로 2013의 문서 ID와 혼용 금지. qrels의 별도 라이선스와 압축 크기는 not found. 영어 웹 검색 데이터다. 실제 보고서의 동일 원출처 그룹, 과거 별칭, 물리 조건은 없다.

재현 용도: 한 질문의 하위 요구(조건/측정/반례/판정 상태)를 intent로 분리할 때 평가 엔진의 novelty 감점이 작동하는지 확인한다. 독립 원출처 회수 여부는 별도 evidence group gold를 필요로 한다. 공개 diversity qrels를 우리 연구 보고서 간 독립 실험 여부의 라벨로 해석하지 말 것.

### 2.6 NTCIR-13 WWW — 여러 심사자가 같은 쌍에 등급을 매기는 구조

Luo, Sakai, Liu, Dou, Xiong & Xu (2017), NTCIR-13 WWW task overview, https://ir.webis.de/anthology/publications/rec%2Bconf%2Bntcir%2B0001S0DXX17 ; 공식 논문 위치 https://research.nii.ac.jp/ntcir/workshop/OnlineProceedings13/pdf/ntcir/01-NTCIR13-OV-WWW-LuoC.pdf ; Sakai의 평가 개설 (2020) https://link.springer.com/chapter/10.1007/978-981-15-5554-1_1 .

확립: 중국어 과제에서는 3명의 평가자가 각각 0–3의 등급을 매겨 합산 0–9를 구성하고, 영어 과제는 2명의 0–2 등급 합산 0–4를 구성한다(오류 등급 처리 포함, 상세 원문 확인 필요). 이는 단순히 질의마다 문서가 여러 개라는 것과 다른 복수 심사자 구조다. 영어 데이터에 대해 ir_datasets의 clueweb12/b13/ntcir-www-1 항목은 100 topic과 25,465 qrels 행을 표시(평균 254.65행/topic, CENTRE 추가 판정 포함). https://ir-datasets.com/clueweb12.html

주의: 집계 2점이 두 사람이 각각 1점 준 경우인지 2점과 0점인지 집계만 보고 알 수 없다. 따라서 공개 합산 qrels를 역산해 독립 평가자 간 일치도(κ)를 계산할 수 없다. 원평가자별 전체 raw labels 접근, 별도 qrels 라이선스, 원 평가와 CENTRE 추가 데이터의 현 배포별 exact version 및 파일 크기는 not found. 중국어와 영어는 독립 언어별 과제이며 한·영 교차언어 검색 자료는 아니다. corpus는 위 ClueWeb12 사용 계약에 따른다. 이 자료의 역할은 심사자 점수를 보존하는 qrels.raw와 합의 qrels.final을 구분하고, 합산 등급의 범위가 언어별로 다를 때 nDCG gain 함수를 명시하는 것이다.

## 3. (c)(d) 주장–근거 및 시점 검증을 위한 새 공개 자산

### 3.1 SciFact-Open — 가장 직접적인 근거 풀 확장 검증

Wadden, Lo, Kuehl, Cohan, Beltagy, Wang & Hajishirzi (2022), Findings of EMNLP, 4719–4734. https://aclanthology.org/2022.findings-emnlp.347/ ; https://aclanthology.org/2022.findings-emnlp.347.pdf (표 2 확인). 기존 SciFact의 작은 corpus를 보다 큰 약 50만 생의학 초록으로 확대하고, 279개 주장에 대한 복수 시스템의 후보 claim–abstract pair(CAP)를 전문가가 판정한다.

| 후보가 나온 시스템 수 | 새로 심사한 CAP 수 | 그중 근거인 CAP 수 | 양성률(본 보고서 산술) |
|---:|---:|---:|---:|
| 1 | 528 | 154 | 29.17% |
| 2 | 150 | 71 | 47.33% |
| 3 | 44 | 20 | 45.45% |
| 4 | 10 | 6 | 60.00% |
| 전체 | 732 | 251 | 34.29% |

원래 209개 근거 CAP에 새로 찾은 251개를 합쳐 460개 근거 CAP. 새 근거의 154/251 = 61.35%는 단 하나의 시스템만 제시했던 후보였다. 따라서 둘 이상의 검색기에서 동시에 발견된 후보만 판정하는 규칙을 적용했다면 그 154개를 심사하지 못했을 것이다. 기존 근거의 후보 풀 포함 171/209(약 82%), 검색 발견 187/209(약 89%)라는 논문 보고값은 서로 다른 분모/단계를 구분한다. 시스템 성능은 원래 SciFact 환경 대비 적어도 15 F1 점 하락하는 것으로 보고됐다. 34개 집중 연구된 주장(전체 약 12%)에 근거의 절반가량이 집중되는 현상도 보고됐다. 정확히 같은 조건과 지지 관계가 아니라 특수한 하위 사례·충돌하는 증거를 해석해야 하는 문제가 관찰된다. 수치·조건의 출처는 위 논문이며 이 F1은 우리 Recall/nDCG가 아니다.

접근 및 재현:
- https://github.com/dwadden/scifact-open
- https://github.com/dwadden/scifact-open/blob/main/doc/data.md
- 저장소 안내의 bash script/get_data.sh, python script/run_eval.py (제공된 데이터/예측 평가 경로; 이번 조사에서는 실행하지 못함).
- 원 문헌 corpus 계보 https://github.com/allenai/s2orc .

데이터에는 주장, 초록, 판정 및 근거 관련 자료가 있고 저자의 예측 결과로 점수 검증이 가능하다. README는 논문 표가 1,000회 bootstrap 평균을 사용하므로 raw script 결과와 약 0.1 F1 차이가 날 수 있다고 밝힌다. 세 전문가 중 한 명의 초기 판정과 잠재 근거의 추가 검토/합의 절차가 있으나 모든 쌍 독립 2인 원판정은 not found. 원 배포 전체를 포괄하는 명시적 데이터/코드 라이선스 및 다운로드 크기는 이번 확인에서 not found; S2ORC 및 개별 원문 이용권을 별도로 확인한다. 공개 repo가 상업 재배포 권리를 자동 부여하지 않는다.

**우리에게 가장 중요한 발견:** 모든 보고서가 같은 질문에 답할 때 다수 검색기 합의, 다수 보고서 일치, 또는 인용 횟수에 따라 평가 후보를 걸러 버리면 단독 검색기가 가져오는 반례·새 근거를 제거할 수 있다. 이를 막으려면 기존 정답에 없는 새 근거 후보를 시스템 출처를 가리고 독립 심사한다. 이는 SciFact-Open에서 관찰한 실패에 대응하는 제안이다. K103에서 동일한 61.35%가 발생할지는 not found.

### 3.2 AVeriTeC, TSVer, MultiClaim — 충돌, 시계열, 교차언어의 보완 자료

| 자산/저자·출판 | 크기·내용·라벨 | 다운로드·권리 | 무엇을 검증하지 못하는가 |
|---|---|---|---|
| AVeriTeC — Schlichtkrull, Guo & Vlachos, NeurIPS Datasets and Benchmarks 2023 | 실제 50개 fact-check 기관의 4,568개 주장, 질문–답과 웹 증거, 지지/반박/정보 부족/충돌·cherry-picking. verdict κ=0.619 | https://fever.ai/dataset/averitec.html ; https://github.com/MichSchli/AVeriTeC ; CC BY-NC 4.0, train/dev 및 blind test/공유과제. 압축 크기 not found; 제3자 웹 원문 권리는 별도 | 한국어 및 공장 측정값의 독립 검증 아님; 모든 후보 근거쌍의 독립 라벨, 질의 시점 당시 모든 URL의 실제 내용 보존은 not found |
| TSVer — Strong & Vlachos, EMNLP 2025 | 최종 논문 304개 주장, 41개 기관, 400개 시계열, 근거의 time frame 및 verdict. κ=0.77(해당 라벨 절차) | https://github.com/marekstrong/TSVer ; CC BY-SA 4.0 저장소, dev/test JSONL·CSV·기준 평가 도구. 원 시계열 자료 권리 별도 확인, 다운로드 바이트 크기 not found | 영문 공개 통계 사실 검증으로 실제 공장 시뮬레이션의 수치 물리 정확성을 보증하지 않음 |
| MultiClaim — Pikuliak, Srba, Moro 등, EMNLP 2023 | 약 28,000 게시물(27 언어), 약 206,000 사실검증 기사(39 언어), 약 31,000 연결; 여러 언어의 검증 기사 회수 문제 | https://zenodo.org/records/7737983 연구 접근 신청 제한; https://github.com/kinit-sk/multiclaim ; 원문 재배포와 상업 이용 권리 및 전체 크기 not found | 링크가 해당 게시물의 검증 자료라는 것과 기사 내 모든 주장–증거의 독립 entailment 판정은 다름. 한국어 직접 지원 확인 not found |
| FEVEROUS — Aly 등, NeurIPS Datasets and Benchmarks 2021 | 87,026 주장, Wikipedia 문장 및 표의 셀·헤더 증거 | https://fever.ai/dataset/feverous.html ; https://doi.org/10.5281/zenodo.4911508 ; 라이선스 세부·바이트 크기는 이번 확인에서 not found | 표에 근거가 있다는 것과 측정이 실제로 검증됐다는 것은 다름; 한국어 gold 없음 |

논문 및 판정 기준 출처(행 순서):
- AVeriTeC: https://papers.neurips.cc/paper_files/paper/2023/hash/cd86a30526cd1aff61d6f89f107634e4-Abstract-Datasets_and_Benchmarks.html ; https://fever.ai/dataset/averitec.html
- TSVer: https://aclanthology.org/2025.emnlp-main.1519/ ; https://arxiv.org/abs/2511.01101
- MultiClaim: https://aclanthology.org/2023.emnlp-main.1027/
- FEVEROUS: https://fever.ai/2021/task.html

TSVer의 초기 arXiv 버전/저장소 설명과 최종 논문의 주장 수·기관 수·κ는 다를 수 있다. 초기 공개본의 287개·38개·κ 약 0.745와 최종 논문의 304개·41개·κ 0.77을 섞지 않는다. 저장소에는 test 유래 합성 300개 및 dev 유래 합성 100개가 안내되어 있다. test 유래 합성 데이터를 훈련에 사용하면 독립 검증이라는 주장을 할 수 없으므로 원 주장 계보와 함께 분할한다. https://arxiv.org/abs/2511.01101 ; https://aclanthology.org/2025.emnlp-main.1519/ ; https://github.com/marekstrong/TSVer

AVeriTeC의 공유과제 및 스코어러는 충분한 근거와 verdict를 함께 검증하는 구조 참고용이다. MultiClaim 계열의 공개 대회 SemEval-2025 Task 7 (Peng 등, SemEval 2025) 역시 다언어 사실검증 검색을 다룬다: https://aclanthology.org/2025.semeval-1.323/ . 참가자 수나 순위를 직접 성능 합격선으로 사용하지 않는다. 대회 추가 자료의 상세 이용 권리는 not found. FEVEROUS는 공유과제에서 처음 5개 문장/25개 셀 및 NEI 증거 관련 판정 계약이 존재하므로 공개 scorer와 자체 evaluator의 결과를 혼합하지 않는다: https://fever.ai/2021/task.html .

### 3.3 LongEval — 검색 시점의 문서 변화를 실험할 수 있다

Galuscakova, Deveaud, Gonzalez-Saez, Mulhem, Goeuriot, Piroi & Popel (2023), CLEF LongEval. 공식 배포 https://clef-longeval-2023.github.io/data/

| 시점/자료 | 질의 수 | 문서 또는 판정 수 |
|---|---:|---:|
| 2022-06 train | 672 | 9,656 qrels |
| 2022-06 held-out | 98 | 1,420 qrels |
| 2022-06 corpus | — | 1,570,734 문서 |
| 2022-07 | 882 | 1,593,376 문서 |
| 2022-09 | 923 | 1,081,334 문서 |

원 프랑스어 문서·질의와 영어 기계번역 자료. 클릭 모델 유도 0/1/2 등급이며 예컨대 6월 train의 9,656 판정 중 등급별 7,030/2,028/598. 여기서 사람 독립 판정으로 이 수치를 표현하면 안 된다. 문서의 마지막 인덱싱·업데이트 시각 등을 사용할 수 있어 같은 검색기를 시간 스냅샷에서 평가하는 연습이 가능하다. 원 배포 페이지의 LINDAT 연결로 획득하며 별도 다운로드 라이선스의 정확한 조건, 전체 byte 크기, 초기 진행 중이던 수동 판정의 현재 완전 공개 여부는 not found. 한국어와 결정 그래프는 포함하지 않는다. 클릭 추정치의 시점 drift는 검증할 수 있지만 시뮬레이션 결정이 그 시점에 유효했다는 사실의 직접 검증은 아니다. 모든 수치 출처는 위 배포 페이지이다.

## 4. 공개 숫자와 지표 계약 — 서로 다른 데이터의 분모를 맞춘다

### 4.1 직접 보고된 검색 결과를 옮길 수 있는 범위

mFollowIR 표 3의 예: Jina-reranker-v2-multi의 평균 nDCG@20 0.503, p-MRR -2.7(×100 표기, 원 점수 -0.027); Promptriever-Llama3.1 평균 nDCG@20 0.521, p-MRR +10.4(원 점수 +0.104). 논문에서 비교한 bi-encoder 평균 nDCG는 대략 0.08–0.52 범위. 출처: https://arxiv.org/html/2501.19264v1 . 같은 정답집 및 고정 후보 1,000개 reranking에서만 비교 가능한 범위이다. 전후 조건에 대한 순위 변화를 보지 않으면 비슷한 nDCG로도 서로 다른 instruction following 능력을 가질 수 있다. 한·영 전이 성능, 산업 보고서 Recall 및 언어별 paired CI는 not found.

또 다른 기술 도메인 후보: Astaraki 등, EMNLP Industry 2026, ChemCLIR-Bench, https://aclanthology.org/2026.emnlp-industry.175/ . 초록은 5개 언어 화학 특허 자료, 8개 임베딩 모델을 비교하고 최선의 단일언어 Recall@10 약 0.72와 교차언어 약 0.53을 보고(차이 약 0.19점)한다. 다만 원문 표와 라벨/denominator 상세, 한국어 포함 여부, repo https://github.com/MohammadKhodadad/Multi-Lingual-QAC 의 정확한 데이터 크기와 권리 확인은 이번 웹 접근 오류로 not found. 이 후보는 참고만 하고 정량 합격선의 근거로 사용하지 않는다.

| 수치의 출처 | 수치가 의미하는 단위 | 전이에서 바뀌는 조건 |
|---|---|---|
| mFollowIR | nDCG@20, 조건 전후의 문서 reciprocal rank | 언어, 후보 풀 생성, 수정 방향, 기술 조건 |
| SciFact-Open | CAP 수, 풀 내 양성률, F1 | 영문 생의학 초록, 주장과 근거 판정 방식 |
| UQV100 | variant/topic | 영어 질의 수집 방식과 도메인 |
| LongEval | qrels 등급 빈도/클릭 추정 | 시간·문서 변화, 판단 원천 |
| NTCIR WWW | 쌍의 심사자 등급 합계 | 언어별 등급 상한 및 심사자 수 |

이 수치를 한 줄의 모델 성적 순위표로 합치지 않는다. 원출처: §2–3 각 논문/배포 URL.

### 4.2 Recall, nDCG 및 판정 완료율

표준 정의를 실제 재현 도구에 맞춘다. Järvelin & Kekäläinen (2002), TOIS https://doi.org/10.1145/582415.582418 ; NIST 구현 https://raw.githubusercontent.com/usnistgov/trec_eval/main/m_recall.c ; https://raw.githubusercontent.com/usnistgov/trec_eval/main/m_ndcg_cut.c ; ir_measures 정의 https://ir-measur.es/en/latest/measures.html .

$$
R_\tau(q)=\{d:r(q,d)\ge\tau\},\quad
Recall_\tau@k(q)=\frac{|L_k(q)\cap R_\tau(q)|}{|R_\tau(q)|}.
$$

L_k는 상위 k개 서로 다른 문서 ID 집합, r은 사람이 판정한 관련성 등급, τ는 양성 기준(공개 이진 qrels에서는 1, K103 자체 0–3 계약에서는 기본 2 제안). k는 문서 슬롯, 분모는 **판정된** 관련 문서 수. gold 양성 0이면 정의 불가(N/A), 평균에 0으로 넣지 않고 수량을 별도 표시한다.

$$
DCG@k(q)=\sum_{i=1}^{k}\frac{g(r(q,d_i))}{\log_2(i+1)},\qquad
nDCG@k(q)=\frac{DCG@k(q)}{IDCG@k(q)}.
$$

IDCG는 같은 qrels에서 gain 내림차순 이상 목록; 기본 g(r)=r(선형), 민감도 g(r)=2^r−1 별도. 관련성 등급·기준·gain 규약이 다른 데이터끼리 원 점수를 직접 비교하지 않는다. IDCG=0은 N/A. 두 지표 범위는 유효 분모에서 [0,1], 무차원 비율. k보다 적게 반환한 경우 빈 슬롯은 gain=0이다.

$$
Judged@k(q)=\frac{|\{d\in L_k(q):d\in J(q)\}|}{k}.
$$

J는 명시적 심사 완료 문서 집합. 미판정 U는 저장상 0과 구별하되 표준 점수 계산에서 미판정 gain을 0으로 두고 Judged@k를 같이 표시한다. 새로운 시스템의 낮은 판정 커버리지는 별도 재심사 사유다. 풀링 편향 근거: Buckley 등 (2007), Information Retrieval https://www.nist.gov/publications/bias-and-limits-pooling-large-collections ; 과학 주장 실제 새 근거 발견 https://aclanthology.org/2022.findings-emnlp.347/ .

### 4.3 중복과 관점

동일 보고서의 번역·복제·재인용에 별개의 독립 원출처 점수를 주지 않는다. K103 평가 제안: h(d)는 중복 내용군, h_e(e)는 독립 원천의 근거군. 질의–보고서 multi-qrels와 증거군 qrels는 별개 원장을 보유한다. H_q는 최소 하나의 양성이 있는 내용군 집합이다.

$$
GroupRecall_\tau@k=\frac{|\{h(d):d\in L_k,\ r(q,d)\ge\tau\}|}{|H_q|}.
$$

$$
a_i=\mathbf{1}[h(d_i)\notin\{h(d_j):j<i\}],\quad
GroupDCG@k=\sum_{i=1}^{k}\frac{a_i g(r(q,d_i))}{\log_2(i+1)}.
$$

분모의 이상 DCG는 그룹별 최대 등급으로 구성, 원 슬롯 유지(이미 노출된 복제는 순위를 차지하지만 gain=0). 독립 evidence group은 실제 제시한 근거 구간 e의 h_e(e)로 별도 회수율을 계산한다. 보고서가 같은 논문을 인용했다는 사실만으로 원 논문의 여러 서로 다른 실험을 하나로 합치지 않는다. 이 내용군 지표는 표준 nDCG와 이름을 구분한다.

관점의 novelty는 Clarke 등 (2008), SIGIR https://doi.org/10.1145/1390334.1390446 및 TREC Diversity 자료로 구현 점검 가능하다. 이진 하위요구 판정 J(d_i,u), 이전 충족 횟수 n_{u,i-1}=Σ_{j<i}J(d_j,u)에 대해 α-DCG의 위치별 gain은 Σ_u J(d_i,u)(1−α)^{n_{u,i-1}} 이다. α는 [0,1]의 무차원 반복 할인 계수, 이상 점수로 정규화한다. 같은 요구를 충족하는 독립 실험도 필요할 수 있으므로 novelty 점수 하나로 독립 근거 회수 여부를 대신하지 않는다. 구현 근거 https://ir-measur.es/en/latest/providers.html ; 자료 https://ir-datasets.com/clueweb12.html .

### 4.4 조건 민감도: p-MRR

mFollowIR의 재판정된 관련→비관련 문서 집합 D^-_q에 대해 원 질의 순위 r_old(d)와 수정 질의 순위 r_new(d)를 비교한다. 두 순위는 동일 고정 후보 풀에서 1부터 시작하는 정수, RR=1/r. 순위가 떨어지는 것이 바람직하다.

$$
p(d)=
\begin{cases}
RR_{old}/RR_{new}-1,&r_{new}<r_{old}\\
1-RR_{new}/RR_{old},&r_{new}\ge r_{old}.
\end{cases}
$$

$$
pMRR(q)=\frac{1}{|D^-_q|}\sum_{d\in D^-_q}p(d).
$$

질의별 점수 평균으로 모델 점수를 구성. 승격은 음, 강등은 양, 동일 순위는 0, 범위 [-1,1]. 논문 ×100 표기와 원 점수 혼용 금지. 조건이 바뀌어도 관련→비관련 문서가 없는 질의는 본 진단에서 별도 표기한다. 후보 풀 밖 문서 때문에 순위가 누락되는 경우는 공개 reranking의 고정 pool과 다른 문제이므로 전체 검색 실험에서의 censored rank 규칙을 먼저 등록한다. K103에서는 수정 후 새로 관련되는 문서도 독립 라벨링하고 그 회수율을 별도 기록한다. 출처: https://arxiv.org/html/2501.19264v1 . 우리 지표 수용 기준값은 not found.

### 4.5 주제 가족 누출의 검증

UQV100 backstory, MultiEup-v2 topic, StrategyQA 원 질문 ID, TSVer 원 주장 ID를 family 키의 출발점으로 삼는다. 교차 언어 번역, 파생 질문, 시뮬레이션 결정 revision 및 동일 측정 결과에서 파생된 설명은 전체를 함께 묶는다. 아래 관계는 K103 제안이며 자료 설계의 근거는 https://doi.org/10.4225/49/5726E597B8376 ; https://aclanthology.org/2024.mrl-1.23/ ; https://aclanthology.org/2021.tacl-1.21/ ; https://github.com/marekstrong/TSVer ; 집단 의존성을 고려한 일반 분할 원리 Roberts 등 (2017), Ecography https://doi.org/10.1111/ecog.02881 .

$$
F_{train}\cap F_{dev}=F_{dev}\cap F_{test}=F_{train}\cap F_{test}=\varnothing.
$$

인덱스에 실제 검색 대상 문서를 넣는 것은 정당하다. 그 문서의 test qrels·시험 의도 설명·gold 증거·시험에서 파생한 합성 질문·미래 판정을 모델 튜닝에 사용하면 누출이다. 공개 pretrained model의 pretraining 오염을 전면 배제하는 증명은 not found; 공개 벤치마크뿐 아니라 공개되지 않은 자체 held-out 가족으로 최종 확인한다.

## 5. 재현 패키지·오픈소스·대회: 설치와 검증을 분리

| 자산 | 얻는 방법/라이선스·크기 | 적용 / 결함 또는 한계 |
|---|---|---|
| ir_datasets — MacAvaney 등 (2021), SIGIR | https://github.com/ir-datasets/ir-datasets ; https://ir-datasets.com/ ; Python 패키지 설치, MIT 코드 표기(https://github.com/allenai/ir_datasets/blob/master/pyproject.toml ); 전체 코드 크기 not found | 자료·qrels 정형화. 원 corpus 접근 권리를 제공하는 것은 아님; 공급원 URL과 라이선스·해시 확인 |
| ir_measures | https://pypi.org/project/ir-measures/ ; 조사에서 확인한 v0.4.3 Apache 소프트웨어 라이선스, wheel 61.3 kB, source 51.2 kB 표기. https://ir-measur.es/en/latest/measures.html | 지표 호출 및 provider 통합; nDCG gain 및 provider별 옵션을 고정하지 않으면 점수 차이 가능 |
| pytrec_eval — Van Gysel & de Rijke (2018), SIGIR | https://doi.org/10.1145/3209978.3210065 ; https://github.com/cvangysel/pytrec_eval ; NIST trec_eval 참조 https://github.com/usnistgov/trec_eval ; 이 연구에서 정확한 pytrec_eval 릴리스 바이트 크기/라이선스 확인 not found | 문서 qrels와 run 교차검증, 별도 source group/조건 label은 자체 구현 필요 |
| TREC Diversity ndeval / ir_measures provider | https://trec.nist.gov/data/web2012.html ; https://ir-measur.es/en/latest/providers.html ; 소스 제공, 별도 코드 라이선스 및 용량 not found | 하위주제 다양성 지표. 일반 문서 qrels와 intent qrels 형식 다름 |
| SciFact-Open 예측·스코어러 | https://github.com/dwadden/scifact-open ; 다운로드/평가 스크립트 안내, 라이선스·용량 not found | 모델을 재학습하지 않고 공개 예측의 근거 점수 점검; 논문 bootstrap 평균과 raw scorer 차이 |
| AVeriTeC 공개 shared task | https://fever.ai/dataset/averitec.html ; https://github.com/MichSchli/AVeriTeC ; 데이터 CC BY-NC 4.0 | 충분 근거+verdict의 공동 평가; blind test에서 시험 정답 재학습 금지, 상업 이용 제한 |
| SemEval-2025 Task 7 | https://aclanthology.org/2025.semeval-1.323/ ; MultiClaim 원 데이터 https://zenodo.org/records/7737983 접근 신청; 추가 대회 자료 라이선스/크기 not found | 다언어 fact-check 검색 비교, 출처 계보 및 언어별 점수 검토. 자체 조건·버전 그래프의 직접 증거 없음 |

설치 명령 예시(관행 및 제안, 이번 설치 실행은 not found):

~~~bash
python -m pip install ir_datasets ir-measures==0.4.3
# 다운로드/권리 확인 후 실행:
ir_datasets export clueweb12/trec-web-2013/diversity qrels --format tsv > diversity.tsv
# 일반 TREC qrels와 run:
ir_measures -q qrels.tsv baseline.run 'nDCG(dcg="log2")@10' R@20 Judged@10
ir_measures -q qrels.tsv candidate.run 'nDCG(dcg="log2")@10' R@20 Judged@10
~~~

CLI 및 provider 설명: https://ir-datasets.com/ ; https://ir-measur.es/en/latest/ ; https://ir-measur.es/en/latest/providers.html . 위 CLI는 일반 문서 평가용이다. diversity.tsv는 qid, doc_id, relevance, subtopic_id 필드를 포함하므로 일반 TREC qrels에 그대로 덮어쓰지 않는다. 이진 기준보다 높은 Recall 임계값은 grade≥τ를 별도 이진 qrels로 내보내 교차검증한다. 미판정 라벨은 TREC 파일에서 제외하되 원장에는 남긴다. 일반 지표는 provider 기본값이 아니라 linear gain/threshold/IDCG 규약을 명시한다. Python·Java 버전, 모델/자료 revision, 파일 SHA256, 실행 명령, qrels 생성 규칙을 manifest에 보존한다. 전체 공개 run을 내려받아 이 명령으로 실측한 결과는 not found.

### 5.1 접근 권한과 재현 성숙도

- 바로 다운로드 가능한 카드·공개 repository가 있어도 원문 corpus의 연구·상업 이용·재배포 조건이 다를 수 있다. Ko-StrategyQA의 파생 카드 권리 표기, ClueWeb 계약, MultiClaim 제한 신청, AVeriTeC 비상업 조건을 각각 별도 기록한다.
- 원자료 라이선스가 확인되지 않은 자료는 검증 후보 상태로 두고 사내 미러 재배포나 제품 내 번들링을 승인하지 않는다.
- 재현 성공은 (A) 설명/배포 링크 확인, (B) 파일 획득·해시 확인, (C) 제공된 run 평가 재현, (D) 처음부터 검색·판정 실험 재현으로 단계화한다. 이번 조사는 대부분 A 단계이며 SciFact-Open 및 도구에는 C/D의 실행 경로가 문서화되어 있다. 실제 C/D 성공은 not found.

권리 및 접근 근거: https://huggingface.co/datasets/NomaDamas/Ko-StrategyQA ; https://leaderboard.mteb.org/tasks/Ko-StrategyQA ; https://lemurproject.org/clueweb12/index.php ; https://zenodo.org/records/7737983 ; https://github.com/MichSchli/AVeriTeC ; https://github.com/dwadden/scifact-open . 단계 구분은 본 보고서 제안이다.

## 6. (e) 공개 자료와 우리 자료에서 동일한 평가기를 쓰는 재현 계약

### 6.1 사전 등록할 실험

기존 보고서의 MIRACL 단일언어 실험과는 별도로 **진짜 동일 정보 요구의 언어 짝과 가족별 hold-out**을 검증한다.

| 실험 | baseline | 비교 팔 | held-out 및 평가 |
|---|---|---|---|
| P1: Ko-StrategyQA 원/번역 짝 | 문자 2–4gram TF-IDF cosine | 동결 multilingual-e5-base cosine | 같은 원질문 ID의 ko/en 질의 및 원/번역 근거를 동일 family로 묶고 family hash test. 이진 qrels, Recall@20, nDCG@10, 언어별 CI. 번역 정렬 smoke test |
| P2: mFollowIR | 공개 일반 reranker | instruction-aware reranker | 논문 123 topic의 원/수정 쌍, 고정 1,000 후보. 제공 판정으로 nDCG@20과 p-MRR, 대상 언어별 짝차. 한국어 검증이라고 쓰지 않음 |
| P3: NTCIR-4/5(기존 보고서 직접 근거) | 동결 BM25 및 번역 질의 | 현재 연구 검색기 | 문서 이용 권한 확보 후 공식 한·영 교차언어/혼합 자료의 multi-qrels. 원 corpus 조합·등급·분모를 명시 |
| P4: K103 내부 | 현재 운영 검색기 B0 | 새 검색기 H+ 및 graph/alias/duplicate ablation | 미공개 독립 주제군/시간 스냅샷, 독립 qrels 및 claim–evidence. ko/en Recall, nDCG, group/evidence recall, CI |
| P5: SciFact-Open | 배포 원 예측 | 자체 evidence retriever | 공개 추가 판정 포함·제외 민감도, 후보 풀의 새 증거 검증. 영어 결과만 |

P1의 실제 영어 원 ID와 한국어 번역 qid 대응을 먼저 검사한다. 분해 질문 suffix를 가진 파생본을 원 질문과 무조건 조인하지 않는다. 원 의미와 근거 문단 ID 대응을 검증한 부분집합만 사용하고, 양언어 텍스트를 모두 같은 조건의 corpus에 넣는다. 보고서 복제와 번역본을 같은 내용군으로 묶는 동시에 실제 별개 문서 ID는 유지. 원래 서로 다른 AND/OR 충분 근거 세트는 별도 보존하고, 단순 문서 검색 Recall용으로만 양성 문단을 합집합으로 표시한다. 한국어 번역의 독립 전문가 재판정 전에는 P1의 gold를 translated-proxy로 표시한다. 실제 정렬 가능한 질문 수, 공개 P1 검색 재실행 및 CI는 not found. 출처: https://github.com/eladsegal/strategyqa ; https://huggingface.co/datasets/NomaDamas/Ko-StrategyQA ; https://huggingface.co/datasets/whooray/Ko-StrategyQA ; https://arxiv.org/html/2501.19264v1 ; https://research.nii.ac.jp/ntcir/permission/ntcir-4/perm-en-CLIR.html ; https://research.nii.ac.jp/ntcir/permission/ntcir-5/perm-en-CLIR.html ; https://aclanthology.org/2022.findings-emnlp.347/

비교 팔의 선택은 제안이다. TF-IDF는 문자가 겹치는 표현을 선호하는 단순 lexical sanity baseline이고 현재 운영 시스템과 같다고 가정하지 않는다. 모델 E5의 근거: Wang 등 (2024), Multilingual E5 Text Embeddings technical report https://arxiv.org/abs/2402.05672 ; 모델 https://huggingface.co/intfloat/multilingual-e5-base . 모델을 실제 실행하지 못했으므로 weights의 현재 정확한 라이선스/revision/저장 크기는 not found이며 실행 전에 승인·고정해야 한다. 해당 모델을 우리 최종 시스템으로 채택한다는 결정은 아니다.

### 6.2 입력 계약과 실제 held-out 예

공개 및 자체 평가집을 같은 형식으로 준비하되 출처별 dataset_id, label_origin, 버전은 manifest에 남긴다.

| 파일 | 최소 열 |
|---|---|
| corpus.jsonl | doc_id, text, lang, group, snapshot; doc_id는 버전 포함 |
| queries.jsonl | qid, text, lang, family, split, snapshot |
| qrels.tsv | qid, 0, doc_id, grade (탭 또는 공백; 미판정 U는 별도 파일) |
| raw-labels.jsonl | qid, doc_id, assessor_id, grade, rationale, condition, judged_at |
| evidence.jsonl | claim_id, source_id, locator, condition, stance, sufficient_set, source_group |
| manifest.json | dataset/label_source, URL, license, SHA256, mapping, split, code/model revision, seed, threshold, snapshot |
| run.<arm>.tsv | qid, Q0, doc_id, rank, score, run_tag |

공개 P1 held-out 선택의 예: 원 question ID를 UTF-8 SHA256으로 해시하여 첫 8자리 정수 mod 10 값이 0 또는 1이면 test, 2면 dev, 그 외 train. 같은 family ID에서 반드시 같은 split. 시험 자료는 공개이므로 pretraining 오염을 배제하는 보증이 아니다. 동일 원 질문에서 파생한 질문, 동일 증거 구조의 재작성은 추가 가족 연결이 발견되면 함께 묶는다. 실제 ID와 수량은 매핑 후 manifest에 기록하며 not found.

자체 P4에서 지정할 첫 held-out 가족은 예를 들어 **'빈 복귀/머무름 규칙은 어떤 조건에서 유효했고, 어떤 비교 증거가 있어 아직 결론 내리지 못했는가?'**이다. 대응 영어 질문은 'Under which conditions was the stay-after-tour rule evaluated, and what comparative evidence leaves the decision unresolved?' 정도로 별도 사람 검토를 거친다. 이는 실제 운영 규칙의 채택 여부나 성능을 주장하는 것이 아니라 평가 사례 설계다. 같은 실험의 과거 명칭, 요약, 반례 보고서, graph revision을 모두 이 가족에 포함. 질의 시점 이전 문서와 이후 문서, 조건이 다른 유사 문서를 함께 준비하되 이후 문서는 허용 스냅샷에서 제거. 두 언어의 문서 등급과 각 claim–evidence를 두 사람이 독립 판정하고 이 가족의 라벨을 학습·튜닝에서 완전히 보류한다. 실제 내부 qrels, 보고서 URL별 정답, 시점별 합격 여부는 not found. 이 데이터를 받지 않고 금표준을 임의 생성하지 않는다.

### 6.3 실행 가능한 비교 코드

다음 코드는 **정규화 입력이 준비되면** P1 또는 작은 P4 스냅샷에서 lexical/dense 검색을 실제로 비교한다. raw 공개 corpus를 자동 변환하는 프로그램은 아니며 앞 절의 ID 정렬, 권리 확인 및 gold 검토를 선행해야 한다. 정확한 모델 commit SHA를 E5_REV 환경변수로 전달한다. Python, numpy, scikit-learn, sentence-transformers의 설치 버전은 실행 환경에서 동결한다. 수학 정의의 구현 근거: https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html ; https://numpy.org/doc/stable/reference/random/generator.html ; https://huggingface.co/intfloat/multilingual-e5-base ; https://raw.githubusercontent.com/usnistgov/trec_eval/main/m_recall.c ; https://raw.githubusercontent.com/usnistgov/trec_eval/main/m_ndcg_cut.c .

~~~python
# compare.py — Python 3, numpy, scikit-learn, sentence-transformers
# Requires normalized UTF-8 input described in §6.2.
# E5_REV=<model commit SHA> TAU=1 python compare.py
# For K103 grade 0-3: TAU=2.
import os, json, math
from collections import defaultdict
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sentence_transformers import SentenceTransformer

def jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(x) for x in f if x.strip()]

docs = jsonl("corpus.jsonl")
queries = jsonl("queries.jsonl")
tau = int(os.environ.get("TAU", "1"))
assert tau >= 1
families = defaultdict(set)
for q in queries:
    families[q["family"]].add(q["split"])
assert all(len(s) == 1 for s in families.values()), "family leakage"
assert len({d["doc_id"] for d in docs}) == len(docs)
assert len({q["qid"] for q in queries}) == len(queries)
gold = defaultdict(dict)
with open("qrels.tsv", encoding="utf-8") as f:
    for line in f:
        if not line.strip():
            continue
        qid, _, docid, grade = line.split()
        grade = int(grade)
        assert grade >= 0
        assert docid not in gold[qid], "duplicate qrels; adjudicate first"
        gold[qid][docid] = grade

model = SentenceTransformer("intfloat/multilingual-e5-base",
                            revision=os.environ["E5_REV"])
# Snapshot membership precomputed from publication/ingestion/ACL;
# a static public collection uses one snapshot.
by_snapshot = defaultdict(list)
for d in docs:
    by_snapshot[d["snapshot"]].append(d)

# Scores: Recall@20, nDCG@10(linear), Judged@10,
# GroupRecall@20, GroupnDCG@10(linear, fixed slots).
# nDCG undefined if IDCG=0; recall undefined if no relevant label.
def metrics(order, grades, groups):
    r = {d for d, g in grades.items() if g >= tau}
    top20, top10 = order[:20], order[:10]
    recall = len(r & set(top20)) / len(r) if r else np.nan
    def dcg(vals):
        return sum(v / math.log2(i + 2) for i, v in enumerate(vals))
    ideal = dcg(sorted(grades.values(), reverse=True)[:10])
    ndcg = dcg([grades.get(d, 0) for d in top10]) / ideal if ideal else np.nan
    judged = sum(d in grades for d in top10) / 10
    positive_groups = {groups[d] for d in r}
    found_groups = {groups[d] for d in top20 if d in r}
    gr = (len(found_groups) / len(positive_groups)
          if positive_groups else np.nan)
    max_grade = {}
    for d, grade in grades.items():
        g = groups[d]
        max_grade[g] = max(grade, max_grade.get(g, 0))
    gideal = dcg(sorted(max_grade.values(), reverse=True)[:10])
    seen, gains = set(), []
    for d in top10:
        g = groups[d]
        gains.append(0 if g in seen else grades.get(d, 0))
        seen.add(g)
    gndcg = dcg(gains) / gideal if gideal else np.nan
    return np.array([recall, ndcg, judged, gr, gndcg], dtype=float)

rows = []
with open("baseline.run.tsv", "w", encoding="utf-8") as rb, \
     open("dense.run.tsv", "w", encoding="utf-8") as rd:
    for snapshot, bucket in sorted(by_snapshot.items()):
        # No dev/test query fitting; IDF is learned on the permitted corpus.
        bucket = sorted(bucket, key=lambda d: d["doc_id"])
        ids = [d["doc_id"] for d in bucket]
        groups = {d["doc_id"]: d["group"] for d in bucket}
        vec = TfidfVectorizer(analyzer="char", ngram_range=(2, 4),
                              norm="l2", lowercase=True)
        X = vec.fit_transform([d["text"] for d in bucket])
        Y = model.encode(["passage: " + d["text"] for d in bucket],
                         normalize_embeddings=True, convert_to_numpy=True)
        for q in queries:
            if q["split"] != "test" or q["snapshot"] != snapshot:
                continue
            grades = gold[q["qid"]]
            assert grades, f"missing qrels {q['qid']}"
            assert set(grades) <= set(ids), "qrels outside snapshot"
            lex = (X @ vec.transform([q["text"]]).T).toarray().ravel()
            emb = model.encode(["query: " + q["text"]],
                               normalize_embeddings=True,
                               convert_to_numpy=True)[0]
            dense = Y @ emb
            scores = [lex, dense]
            orders = []
            for name, score, out in zip(["lex", "dense"], scores, [rb, rd]):
                assert np.isfinite(score).all()
                idx = sorted(range(len(ids)), key=lambda j: (-float(score[j]), ids[j]))
                order = [ids[j] for j in idx[:1000]]
                orders.append(order)
                for rank, j in enumerate(idx[:1000], 1):
                    out.write(f"{q['qid']}\tQ0\t{ids[j]}\t{rank}\t{float(score[j]):.12g}\t{name}\n")
            rows.append((q["qid"], q["family"], q["lang"],
                         metrics(orders[0], grades, groups),
                         metrics(orders[1], grades, groups),
                         sum(g >= tau for g in grades.values())))
assert len(rows) == sum(q["split"] == "test" for q in queries), "missing test snapshot"
labels = ["Recall@20", "nDCG@10", "Judged@10",
          "GroupRecall@20", "GroupnDCG@10"]
with open("per_query.jsonl", "w", encoding="utf-8") as f:
    def safe(x):
        return [float(v) if np.isfinite(v) else None for v in x]
    for qid, family, lang, a, b, denominator in rows:
        f.write(json.dumps(dict(qid=qid, family=family, lang=lang,
                                labels=labels, baseline=safe(a),
                                dense=safe(b), relevant=denominator),
                           ensure_ascii=False) + "\n")

# Same family weights; within-language average all valid variants.
# Paired bootstrap samples both arms together at the family level.
for j, label in enumerate(labels):
    panels = {}
    for lang in ("ko", "en"):
        by_family = defaultdict(list)
        n = 0
        for _, family, lng, a, b, _ in rows:
            if lng == lang and np.isfinite(a[j]) and np.isfinite(b[j]):
                by_family[family].append((a[j], b[j]))
                n += 1
        panels[lang] = {f: np.mean(v, axis=0) for f, v in by_family.items()}
        fs = sorted(panels[lang])
        if len(fs) < 2:
            print(lang, label, "not found / insufficient families", n, len(fs))
            continue
        data = np.array([panels[lang][f] for f in fs])
        diff = data[:, 1] - data[:, 0]
        rng = np.random.default_rng(103)
        ids = rng.integers(0, len(fs), size=(10000, len(fs)))
        ci = np.quantile(diff[ids].mean(axis=1), [0.025, 0.975])
        print(lang, label, "queries", n, "families", len(fs),
              "baseline", data[:, 0].mean(), "dense", data[:, 1].mean(),
              "delta", diff.mean(), "CI95", ci.tolist())
    common = sorted(set(panels["ko"]) & set(panels["en"]))
    if len(common) >= 2:
        gap = np.array([(panels["ko"][f][1] - panels["ko"][f][0]) -
                        (panels["en"][f][1] - panels["en"][f][0])
                        for f in common])
        rng = np.random.default_rng(103)
        ids = rng.integers(0, len(common), size=(10000, len(common)))
        print("ko-en delta gap", label, len(common), gap.mean(),
              np.quantile(gap[ids].mean(axis=1), [0.025, 0.975]).tolist())
~~~

코드의 선택/제한: 같은 snapshot 문서만 검색, 문자 ngram과 dense 정확 cosine 전체 순위, 동률 doc_id 사전순, 1,000개 run 출력. 전체 corpus를 메모리에 올리므로 수천만 문서에는 적합하지 않으며 대형 자료는 공식 인덱스/run을 사용한다. 여러 시점에 등장하는 동일 버전 문서는 snapshot별 ID를 명확히 구성하거나 별도 corpus 파일로 실행하도록 전처리해야 한다. 긴 보고서의 모델 truncation, chunking, E5 tokenizer의 실제 설정 및 언어별 문서 길이 차이는 별도 민감도 시험 대상이다. 모델의 정확한 revision, 스냅샷 input 파일과 qrels, 실행 결과를 확보하지 못해 이 코드 전체를 실제 자료로 실행·검증하지 않았다. 따라서 이를 완성된 실험 결과나 검증된 제품 코드라고 하지 않는다. H+ 및 운영 B0 run을 동일 평가 함수로 넣을 때는 쿼리/문서/순위 계약을 지킨다. 증거 구간 및 충분 세트 지표는 별도 평가하며 위 그룹은 내용군이다. 

### 6.4 언어별 신뢰구간 및 결과 보고

언어 ℓ의 가족 f에 있는 유효 질의 수를 n_{fℓ}, 시스템 A의 해당 지표를 m_A(q)라 한다.

$$
x_{A,f,\ell}=\frac{1}{n_{f\ell}}\sum_{q\in Q_{f\ell}}m_A(q),\quad
\delta_{f,\ell}=x_{H,f,\ell}-x_{B,f,\ell},\quad
\widehat{\Delta}_\ell=F_\ell^{-1}\sum_{f=1}^{F_\ell}\delta_{f,\ell}.
$$

F_ℓ는 양 시스템에서 유효한 해당 언어의 가족 수. 같은 family를 10,000회 복원추출한 가족별 평균 짝차의 2.5/97.5 percentile을 기술적 95% CI로 사용(제안값, seed=103). ko/en 개선폭 차이는 두 언어에서 모두 유효한 공통 가족의 동일 bootstrap index로 계산한다. 지표 및 차이는 무차원 점수, 차이 ×100은 percentage point. qid 수, family 수, 관련 문서 분모 분포, undefined 수, Judged@k, 각 팔의 평균 및 짝차를 함께 기록한다. 동일 언어 내 다량 패러프레이즈가 있는 가족에 더 높은 가중치를 주지 않는다. 작은 가족 수, 다중 지표 검정, 의존적 가족 경계에서 CI의 적합성은 별도 검토한다. 근거: Smucker, Allan & Carterette (2007), CIKM https://doi.org/10.1145/1321440.1321528 ; Roberts 등 (2017), Ecography https://doi.org/10.1111/ecog.02881 ; UQV100 https://doi.org/10.4225/49/5726E597B8376 .

| 실제 결과 원장(이번 조사) | 한국어 | 영어 |
|---|---|---|
| P1: lexical / dense Recall@20 | not found | not found |
| P1: lexical / dense nDCG@10 | not found | not found |
| P1: 가족별 paired Δ 및 95% CI | not found | not found |
| P4: 현재 운영 / H+ Recall@20, nDCG@10 | not found | not found |
| P4: 내용군 및 독립 증거군 회수율, paired CI | not found | not found |
| P4: 조건부 주장/미해결 상태의 충분 근거 성공 | not found | not found |

이 표를 추정 수치로 채우지 않았다. §4.1의 저자 실측 성능과 §3.1의 실제 재판정 수치를 재사용 가능한 경험적 결과로 제공했지만, K103 자체의 검색 실측을 대신하지 않는다. 

### 6.5 기각할 관측과 판정 계약

제안: 후보 시스템이 실제로 개선된다고 주장하려면 언어별 EvidenceGroupRecall@20에서 운영 B0 대비 짝차 CI가 개선을 뒷받침하고, GroupnDCG@10 및 일반 nDCG@10이 사전 승인한 비열등 한계 안에 있어야 한다. 여기서 예시 비열등 한계 δ=0.02(2 percentage points)는 이전 보고서의 제안값과 호환하되 승인된 기준 또는 문헌 최적값은 아니다. 95% 기술 CI와 여러 주 판단의 동시 신뢰수준을 구분한다. k, δ, 필요한 F, 실험비용 목표는 K103 확정값 not found.

| 관찰 결과 | 결론 |
|---|---|
| 랜덤 qid split에서는 개선, family/time split에서는 효과 소실 또는 역전 | 일반화 성공 주장 기각 또는 보류; 원 가족 누출 검사 |
| 문서 Recall/nDCG만 상승, 독립 증거군 회수 감소 | 복제/재인용에 의한 평가 착시 가능; 개선 주장 기각 |
| ko 또는 en에서 개선폭 CI의 상한이 0보다 작음 | 그 언어의 열화 근거; 양언어 우월성 주장 기각 |
| CI가 0 또는 비열등 기준을 가로지름 | 증거 불충분, 보류. 동등성 입증이 아님 |
| mFollowIR와 같은 조건 재판정에서 비관련된 문서가 더 높은 순위로 이동 | 조건 무시 의심; 원 조건 및 조건 완화 별도 재검증 |
| 원 양성 두 그룹 중 하나만 검색하고 다른 보고서 복제본으로 상위 k를 채움 | 주장에 필요한 충분 근거 실패 |
| 새 모델의 상위에 독립적으로 판정되지 않은 문서가 많음 | 동일 풀에 블라인드 추가 심사 후 양 모델 재평가 |
| 이후 그래프 revision, test-derived synthetic claim, 시험 qrels가 학습·입력에 포함 | 실험 무효, 새 hold-out에서 재실행 |

판정 계약은 본 연구 제안. 직접 근거: https://arxiv.org/html/2501.19264v1 ; https://aclanthology.org/2022.findings-emnlp.347/ ; https://github.com/marekstrong/TSVer ; https://doi.org/10.1145/1390334.1390446 ; https://doi.org/10.1111/ecog.02881 ; https://doi.org/10.1145/1321440.1321528 .

## 7. 남아 있는 공백과 실제 구축 순서

| 확인할 항목 | 상태 |
|---|---|
| 한·영 혼합 기술 보고서 + 같은 의도의 가족 + 독립 복수 판정 + 원출처 claim–evidence + 버전 그래프 통합 공개 평가집 | not found |
| 동일 쌍 평가자별 원라벨을 전부 내려받는 한·영 collection | not found (복수 문서 qrels나 집계 판정과 구분) |
| Ko-StrategyQA 한·영 번역 의도 및 근거 ID의 검증된 전체 교집합 | not found |
| 조건 완화로 기존 음성이 양성이 되는 한·영 기술 문서 공개 재판정 자료 | not found |
| mFollowIR 등 공개 자료를 우리 스냅샷에 직접 적용한 전이 효과 | not found |
| 독립 source group 자동 추출의 사내 정확도 및 최적 중복 임계값 | not found |
| 한·영 별칭/과거 결정/미해결 주장의 사람 판정 시간, 일치도, 비용 | not found |
| 실제 K103 Recall/nDCG, evidence recall, CI, 현재 운영 baseline | not found |
| 공개 pretrained 모델에 시험 corpus/라벨이 유입되지 않았다는 보증 | not found |
| 공개 자산의 누락된 권리·파일 크기·실행 버전 및 실제 다운로드 성공 | 각 자산 절의 not found 참조 |

제안 순서: ① 원자료와 파생본의 권리·해시·ID·라벨 원천 기록 → ② 공개 qrels/run으로 평가기 교차검증 → ③ UQV100/MultiEup의 가족 분할 및 mFollowIR 조건 전후 평가 검증 → ④ SciFact-Open의 추가 근거 풀 재심사 절차 도입 → ⑤ Ko-StrategyQA의 검토된 한·영 짝을 smoke test로 실행 → ⑥ 기존 보고서의 NTCIR 직접 CLIR와 자체 미공개 주제군·시점 held-out을 최종 기준으로 비교. 자료를 모두 새로 다운로드하거나 사내에 복제하는 결정을 내린 것은 아니다.

수행상 한계: 기존 GitHub 보고서 확인, 일반 웹 검색과 공개 원문/카드/코드 문서 검토를 실시했다. 일부 PDF 페이지 이미지·HF 카드·저장소의 열기 오류 및 외부 네트워크 미지원 때문에 모든 파일의 실제 접근·압축 크기·라이선스 전문·raw qrels·정확한 model revision을 확인하지 못했다. 특히 공개 자료의 전체 검색 및 코드 실행을 수행하지 않았다. 원 보고서 수치를 조건과 분모에 맞춰 옮겼으며, SciFact-Open의 양성률과 몇몇 판정 밀도는 원 표에서 산술 계산한 값이다. 평가기, baseline, 임계값, 가족 split, 시점 계약과 held-out 예는 본 연구의 설계 선택이며 사용자가 승인한 운영 결정이 아니다. 공개 데이터는 부분 검증 자산이고 K103에 적합한 gold를 직접 만들 필요가 있다.

## 8. 최종 권고 — 이 관점이 우리 경우에 바꾸는 것

| 우리 경우에 바꿀 점 | 재사용할 원출처 URL |
|---|---|
| 조건부 규칙은 원 질의와 조건 수정 질의의 재판정 쌍 및 p-MRR로 별도 시험 | https://arxiv.org/html/2501.19264v1 ; https://huggingface.co/datasets/mteb/mFollowIRCrossLingual |
| 동일 질문의 표현·번역·후속 질의를 family 단위로 묶고 별도 hold-out | https://doi.org/10.4225/49/5726E597B8376 ; https://aclanthology.org/2024.mrl-1.23/ ; https://doi.org/10.1111/ecog.02881 |
| 한·영 정렬 smoke test와 실제 독립 사람 CLIR qrels를 구별 | https://aclanthology.org/2021.tacl-1.21/ ; https://huggingface.co/datasets/NomaDamas/Ko-StrategyQA ; https://research.nii.ac.jp/ntcir/permission/ntcir-4/perm-en-CLIR.html ; https://research.nii.ac.jp/ntcir/permission/ntcir-5/perm-en-CLIR.html |
| 복수 문서 판정과 동일 쌍 복수 심사자 raw 판정을 분리 보관 | https://link.springer.com/chapter/10.1007/978-981-15-5554-1_1 ; https://ir-datasets.com/clueweb12.html |
| 다른 관점의 회수와 독립 원출처 회수를 별도로 평가 | https://doi.org/10.1145/1390334.1390446 ; https://trec.nist.gov/data/web2012.html ; https://aclanthology.org/2022.findings-emnlp.347/ |
| 여러 검색기 합의 후보만 심사하지 말고 단독 후보의 새로운 근거까지 판정 | https://aclanthology.org/2022.findings-emnlp.347/ ; https://github.com/dwadden/scifact-open |
| 미해결/충돌 주장과 충분 근거, 수치의 시간 구간·단위를 별도 판정 | https://fever.ai/dataset/averitec.html ; https://aclanthology.org/2025.emnlp-main.1519/ ; https://github.com/marekstrong/TSVer ; https://fever.ai/dataset/feverous.html |
| 시간별 문서 스냅샷을 고정하고 클릭·번역 파생 라벨을 금표준과 구별 | https://clef-longeval-2023.github.io/data/ ; https://www.w3.org/TR/prov-o/ |
| 대회·공개 코드 재현과 원문/모델 이용 권리를 별도 원장으로 관리 | https://ir-measur.es/en/latest/providers.html ; https://ir-datasets.com/ ; https://lemurproject.org/clueweb12/index.php ; https://zenodo.org/records/7737983 ; https://github.com/MichSchli/AVeriTeC |
| 동일 qrels·분모·gain 규약에서 언어별 Recall/nDCG/가족 짝 CI를 산출하고 미측정은 not found로 기록 | https://raw.githubusercontent.com/usnistgov/trec_eval/main/m_recall.c ; https://raw.githubusercontent.com/usnistgov/trec_eval/main/m_ndcg_cut.c ; https://doi.org/10.1145/1321440.1321528 |
