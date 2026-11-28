---
id: K104-webgpt-data
question_id: K104
domain: knowledge-retrieval
source: webgpt-data
title: 문장별 인용이 실제 주장을 뒷받침하는지 평가
origin: platform_all/factory_automation_mvp_web/claude/dev-assistant-answer-terms-verdicts-20261125.md — 답·출처·문장 검산을 구분하는 설계
---
# K104 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# K104 연구 보고서 — 개별 사실 주장에 대한 인용 지지 판정의 공개 검증 재료와 재현 패키지

- 조사일: 2026-11-29
- 관점: 공개 데이터, 인간 주석, 재현 코드, 공개 평가 대회와 그 이용 조건.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/K104/webgpt.md (master의 blob SHA 8f1ce1244b8abfd8edc8b3ed5deb348086f201ca, GitHub 플러그인으로 내용 및 출처 목록 확인).
- 조사 방식: 일반 채팅의 웹 검색으로 논문, 학술대회 공식 페이지, 저자 데이터 카드, 데이터 라이선스, 코드 README, 공유 평가 과제의 규정을 교차 확인했다. Deep Research는 사용하지 않았다.
- 범위: 이미 선행 보고서에 소개된 AIS, FActScore, ALCE, AttrScore, AttributionBench, ExpertQA, HAGRID, XOR-AttriQA, CiteEval, FEVER, SciFact 등의 개론은 반복하지 않는다. 그것들과 결합할 새로운 공개 검증 재료를 우선한다.
- 가정: 한영 도서관에서 질문, 문서·결정 노드 버전, 근거 구간, 원문 언어, 결정 당시 접근 가능 여부를 동결할 수 있다고 가정한다. 실제 도서관의 원본 로그와 독립 주석 정답지는 제공되지 않았다. 따라서 내부 실측 결과는 not found. 아래 내부 시험 크기·합격 조건·라벨 매핑은 연구 제안이다.

## 0. 결론 — 하나의 벤치마크를 고르는 것이 아니라 오류 유형별 시험 세트를 구성한다

**1순위는 SciCiteVal의 과학 인용 쌍, VitaminC의 개정 전후 대조쌍, ContractNLI의 예외 조건, SciFact-Open의 범위 불일치·충돌, FEVEROUS의 표 셀 및 복수 근거다.** 이를 기존 K104의 실제 인용 주석 자료와 결합한다. MIRACL 한국어 부분은 검색 관련성 정답지에만 쓴다. RAGTruth는 원자화에서 빠진 정보가 있는지 확인하는 보조 재료로 활용한다. AVeriTeC의 대회 방식은 정답뿐 아니라 근거까지 충족해야 통과하는 봉인 시험 구조의 참고 사례다.

| 새로운 공개 자료 | 무엇을 직접 시험하는가 | 우선순위 | 원천 URL |
|---|---|---|---|
| SciCiteVal | 과학 인용 문맥과 인용된 본문 구간의 부합, 왜곡·무관 인용 | P0 | https://aclanthology.org/2026.lrec-1.125/ ; https://huggingface.co/datasets/birdie0111/SciCiteVal |
| VitaminC | 같은 주장에 대한 거의 같은 두 근거 버전의 상반된 판정 | P0 | https://aclanthology.org/2021.naacl-main.52/ ; https://github.com/TalSchuster/VitaminC |
| ContractNLI | 규칙과 멀리 떨어진 예외, 불연속 근거 구간 | P0 | https://stanfordnlp.github.io/contract-nli/ |
| SciFact-Open | 과학적 주장과 더 좁거나 넓은 근거의 차이, 상반 근거, 미주석 문헌 | P0, 권리 확인 후 | https://aclanthology.org/2022.findings-emnlp.347/ ; https://github.com/dwadden/scifact-open |
| FEVEROUS | 본문·표 셀 공동 지지, 근거 주소 정확성 | P0 | https://fever.ai/dataset/feverous.html |
| MIRACL | 한국어·영어 각각의 질의–문서 관련성 | P0(검색만) | https://github.com/project-miracl/miracl |
| QASPER | 논문 내 질문·답변·근거 문단, 답을 찾을 수 없는 질문 | P1 | https://aclanthology.org/2021.naacl-main.365/ ; https://huggingface.co/datasets/allenai/qasper |
| RAGTruth | 생성 응답의 근거 부족·모순 구간 탐지 | P1 | https://aclanthology.org/2024.acl-long.585/ ; https://github.com/ParticleMedia/RAGTruth |
| RefChecker | 주장 삼중항 추출·참조 대비 판정, 도구 기준선 | P1, 데이터 권리 확인 후 | https://aclanthology.org/2024.emnlp-main.395/ ; https://github.com/amazon-science/RefChecker |
| SourceCheckup | 실제 생성 인용에 대한 전문가 판단과 자동 검사 비교 | P1, 비상업 연구만 | https://doi.org/10.1038/s41467-025-58551-6 ; https://github.com/kevinwu23/SourceCheckup |
| AVeriTeC | 실세계 주장, 증거 조합, 상충 근거 및 봉인 대회 | P1, 비상업 연구만 | https://fever.ai/dataset/averitec.html ; https://fever.ai/2024/task.html |

P0/P1은 본 보고서의 도입 순서 제안이다. 공개된 자료가 곧 재배포 가능한 자료인 것은 아니다. 특히 연구용 비상업 제한 및 원천 논문의 권리를 분리해서 보관해야 한다.

**근거 강도의 구분:** 위 연구들이 해당 과제의 데이터와 실험을 발표했다는 것은 확인된 사실이다. 여러 독립 데이터로 오류 유형을 분리하고 개발/시험 집합을 동결하는 것은 연구 관행에 부합한다. 공개 영어 벤치마크 성능이 우리 한영 버전 그래프에서도 성립한다는 것은 미확립 가설이다. 이 프로젝트와 정확히 같은 공개 인간 주석 자료: not found.

## 1. (a) 자료별 관측 단위와 결정 시점

### 1.1 하나의 공통 레코드로 정규화하되 원천의 과제 차이를 지우지 않는다

| 입력·단위 | 원천 예시 | 독립 판정자가 보는 정보 | 무엇이 정답인가 |
|---|---|---|---|
| 질의 × 문단 | MIRACL | 질의, 해당 언어 문단 | 검색 관련/비관련 |
| 인용 문맥 × 인용된 본문 | SciCiteVal | 인용 문맥과 원천 구간 | 정확/부정확/무관 |
| 주장 × 근거 버전 | VitaminC | 고정된 주장, 개정된 텍스트 | 지지/반박/불충분 |
| 가설 × 전체 계약 및 구간 | ContractNLI | 문서, 규칙, 예외 | 함의/모순/미언급 및 근거 |
| 주장 × 논문 초록 | SciFact-Open | 주장, 초록, 범위 | 지지/반박/불충분, 범위 불일치 |
| 주장 × 문장/셀의 근거 집합 | FEVEROUS | 문장, 행·열 및 셀 문맥 | 판정 + 충분 근거 |
| 질의 × 논문 × 답 | QASPER | 질문과 논문 본문 | 답·근거·답 없음 |
| 응답 구간 × 전체 검색 문맥 | RAGTruth | 생성 응답, 주어진 원천 | 오류 구간 및 유형 |
| 주장 삼중항 × 참조 | RefChecker | 분해 주장, 참조 | 함의/모순/중립 |
| 의학 진술 × 출처 텍스트 | SourceCheckup | 진술, 출처 본문 | 지지 여부 |
| 주장 × QA 근거 집합 | AVeriTeC | 주장, 메타데이터, 근거 QA | 지지/반박/불충분/충돌 |

출처: 각 자료의 공식 논문 및 데이터 설명은 §2의 해당 항목에 명시한다. 관련성은 의미 지지의 대체 정답이 아니다(MIRACL의 과제 정의 https://aclanthology.org/2023.tacl-1.63/ 와 SciCiteVal의 과제 정의 https://aclanthology.org/2026.lrec-1.125/ 비교).

제안하는 내부 관측 단위는 (question_family_id, query_id, as_of, claim_id, evidence_id, source_version)이다. 주장 하나가 둘 이상의 원천 구간을 필요로 하면 별도의 충분 근거 집합 gold_set_id를 둔다. 관측 단위는 주장 건수 또는 주장–근거 연결 건수이며, 물리적 측정값과 달리 무차원 비율로 평가한다.

- 질문의 기준 시점 t, 그래프/보고서 개정 v, 수집 시각, 해당 시점에 조회 가능했던 원문 해시를 기록한다. 현재의 정답을 과거에 알고 있었다고 평가하지 않는다.
- 원문 그대로 보존한 상태에서 KO→KO, EN→EN, KO→EN, EN→KO를 각각 별도 시험한다. 번역문은 원문과 별도의 파생 자료로 관리한다.
- 모든 수치에는 값·단위·분모·조건·비교군·방향·불확실성·측정 버전·상태(제안/실측/채택/폐기)를 유지한다. 원자화 과정에서 이 속성을 떨어뜨리면 추출 오류로 채점한다.
- 평가자에게는 시스템 이름과 자동 점수를 가리고, 자료 자체 및 허용 버전만 제시한다. 생성된 답변을 맞는 것으로 전제하지 않는다.

개정 대조의 경험적 근거: https://aclanthology.org/2021.naacl-main.52/ ; 예외 조건 및 비연속 근거의 경험적 근거: https://aclanthology.org/2021.findings-emnlp.164/ ; 범위 차이: https://aclanthology.org/2022.findings-emnlp.347/ . 이 스키마와 한영 시험 방식은 K104에 대한 설계 제안이다.

### 1.2 데이터 가져오기 단위와 출처 고정

다음 필드는 프로젝트가 제안하는 최소 manifest다. 데이터 자체를 한 라이선스로 합치는 것이 아니라 각 원천 조건을 기록한다.

~~~json
{
  "dataset": "sciciteval",
  "release_or_revision": "PIN_AT_DOWNLOAD",
  "artifact": "experiment_dataset.tsv",
  "artifact_url": "https://huggingface.co/datasets/birdie0111/SciCiteVal/resolve/main/experiment_dataset.tsv",
  "sha256": "COMPUTE_FROM_BYTES",
  "downloaded_at": "RECORD_AT_DOWNLOAD",
  "data_license": "CC-BY-4.0 (publisher card)",
  "underlying_text_rights": "CHECK_ORIGINAL_SOURCES",
  "source_group_id": "ORIGINAL_QASA_ID_IF_RESOLVABLE",
  "native_label": "Correct",
  "mapped_label": "E",
  "label_origin": "human",
  "split_role": "sealed_external_test",
  "mapping_revision": "k104-data-map-v1"
}
~~~

위는 실제 다운로드 기록이 아니다. 원본 주석 레이블을 지우지 않고 변환 라벨을 추가한다. 시점과 파일 해시를 기록하고 출처별 권리 검토 후 가져온다. SciCiteVal 파일 구성 및 원 QASA ID 설명: https://huggingface.co/datasets/birdie0111/SciCiteVal/blob/main/README.md .

## 2. (d) 공개 자료 카탈로그 — 취득 방법, 권리, 규모, 가능한 검증과 한계

### 2.1 SciCiteVal — 과학적 인용 쌍의 직접 평가 재료

Qinyue Liu, Yongxin Zhou, Cyril Labbe (2026), *SciCiteVal: A Multi-Domain Dataset for Scientific Citation Verification*, LREC 2026, pp. 1603–1611. https://aclanthology.org/2026.lrec-1.125/ ; https://doi.org/10.63317/4m84m2k77g97

| 항목 | 확인 내용 |
|---|---|
| 접근 | 데이터 카드 https://huggingface.co/datasets/birdie0111/SciCiteVal ; 입력 TSV https://huggingface.co/datasets/birdie0111/SciCiteVal/resolve/main/experiment_dataset.tsv |
| 규모 | 1,034개 인용 쌍: Correct 302, Incorrect 302, Unrelated 430. 대표 TSV는 표시 용량 1.57 MB, 저장소 전체 표시 7.9 MB(파일 버전에 따라 달라짐). https://huggingface.co/datasets/birdie0111/SciCiteVal/tree/main |
| 권리 | 데이터 카드 CC BY 4.0. 원천 QASA·논문 텍스트의 별도 권리는 전수 확인되지 않았다. 코드 별도 라이선스: not found. https://huggingface.co/datasets/birdie0111/SciCiteVal/blob/main/README.md?code=true |
| 주석 | Correct/Incorrect는 QASA의 자료에서 적응시키고, 부정확 쌍은 NLP 배경의 두 주석자가 문맥을 의도적으로 변형했다. 무관 쌍은 실제 과학 인용에서 수집했다. Incorrect는 5개 세부 유형이 있다. https://huggingface.co/datasets/birdie0111/SciCiteVal/blob/main/README.md |
| 재현 자료 | experiment_dataset.tsv, Qasa_annotated.tsv(원 QASA ID), Results_cleaned, Few_shot_matrix, Zero_shot_matrix 공개. https://huggingface.co/datasets/birdie0111/SciCiteVal/tree/main |
| 검증 가능 | 주제 관련성은 높지만 문장이 틀린 경우, 인용된 문맥이 근거와 맞지 않는 경우, 정확한 근거와 변형된 문맥의 대조. |
| 검증 불가/한계 | 인용 자체가 빠진 주장, 전체 응답의 인용 완전성, 표·그림(무관 인용 수집에서 제외), 한영·버전 그래프. 공식 카드에 단일 train split만 표시되어 있어 봉인 시험 집합으로 자체 분리해야 한다. 정확한 자연 발생 오류율로 볼 수 없다. 사람 일치 수치 및 논문 세부 baseline 표는 원문 PDF 접근 실패로 not found. https://lrec.elra.info/lrec2026-main-125 ; https://huggingface.co/datasets/birdie0111/SciCiteVal |

이 자료는 선행 K104에서 다루지 않았던 가장 직접적인 과학 인용 검증 재료다. 다만 원 QASA 질문을 공유하는 correct/incorrect 쌍이 개발과 시험에 흩어지면 누출이 생긴다. 원 QASA ID로 함께 묶고, 불명확한 쌍은 개발에 섞지 않고 완전 외부 시험으로 두는 것을 권한다. 데이터 카드의 공개 train 표시는 본 프로젝트의 학습 허가가 아니라 파일 split 이름이다.

### 2.2 VitaminC — 근거 버전의 숫자·조건 변경에 민감한지 검사

Tal Schuster, Adam Fisch, Regina Barzilay (2021), *Get Your Vitamin C! Robust Fact Verification with Contrastive Evidence*, NAACL-HLT, pp. 624–643. https://aclanthology.org/2021.naacl-main.52/ ; https://aclanthology.org/2021.naacl-main.52.pdf

- 취득: https://github.com/TalSchuster/VitaminC (다운로드·평가 스크립트); https://huggingface.co/datasets/tals/vitaminc (JSONL).
- 규모: 논문은 10만 건 이상의 위키백과 사실 변경 개정에서 40만 건 이상의 주장–근거 쌍을 구성했다고 보고하며, 저장소 README는 45만 건 초과라고 설명한다. 배포본 수를 다운로드 후 검산해야 한다. https://github.com/TalSchuster/VitaminC ; https://aclanthology.org/2021.naacl-main.52/
- 권리: 코드 MIT, 데이터는 원 위키백과 문서 조건 또는 적용 조건이 없을 때 CC BY-SA 3.0, 합성 주석 일부는 FEVER 기반. https://github.com/TalSchuster/VitaminC/blob/main/DATA_LICENSE ; https://github.com/TalSchuster/VitaminC ; https://huggingface.co/datasets/tals/vitaminc/blob/main/README.md
- 인간 주석 품질: 원 논문 부록 A.2에서 개발/시험·실제/합성에 균등하게 분포시킨 2,000쌍을 추가 3인이 독립 판정했고, 기존 주석 포함 4인의 Fleiss κ는 0.7065였다. https://aclanthology.org/2021.naacl-main.52.pdf
- 대조 결과: FEVER로 학습한 분류기가 근거가 바뀌어 정답도 달라지는 대조 사례에서 출력 판정을 바꾼 비율은 56%, VitaminC 학습 재료 추가 후 86%였다(논문 서론). 이는 뒤집힘 감도이지 양쪽이 모두 정답이라는 비율은 아니다. https://aclanthology.org/2021.naacl-main.52.pdf
- 공개 과제: 변경 탐지, 사실 검증, 근거 단어 표시, 사실에 일치하는 문장 수정; README에 실행 스크립트가 있다. https://github.com/TalSchuster/VitaminC
- 검증 가능: 구버전과 신버전의 유사 문장, 한 숫자나 비교 방향의 변경을 무시하는 평가기를 검출할 수 있다.
- 한계: 영어 위키백과 중심이고 실제 개정과 합성 개정이 섞여 있다. 원 위키백과에 기재된 사실의 진실성, 그래프 승인 효력, 당시 사내 사용 가능성 자체는 검증하지 못한다. 두 문서의 버전만으로 무엇이 채택 상태인지 확정할 수 없다. 실제 개정 그룹과 합성 그룹을 별도 보고해야 한다.

### 2.3 ContractNLI — 조건부 규칙과 예외를 평가하는 문서급 인간 정답지

Yuta Koreeda, Christopher D. Manning (2021), *ContractNLI: A Dataset for Document-level Natural Language Inference for Contracts*, Findings of EMNLP 2021, pp. 1907–1919. https://aclanthology.org/2021.findings-emnlp.164/

- 취득: 공식 사이트의 Download Dataset 및 이용 조건 확인 후 JSON 다운로드. https://stanfordnlp.github.io/contract-nli/
- 규모: 607개 비밀유지계약, 계약마다 고정된 17개 가설(607×17=10,319개의 계약–가설 조합). 원 논문은 문서별 train/dev/test 비율을 70:10:20으로 나눴다. https://aclanthology.org/2021.findings-emnlp.164.pdf
- 권리: 데이터 CC BY 4.0, 사이트의 별도 접근 조건 동의 필요. 코드 링크는 공식 사이트에서 제공하지만 개별 구현 라이선스는 이번 조사에서 검증하지 못했다(not found). https://stanfordnlp.github.io/contract-nli/
- 라벨: Entailment, Contradiction, NotMentioned 및 문장/목록 항목의 근거 구간. 지지/반박에 대한 복수의 비연속 근거를 표시할 수 있다. https://stanfordnlp.github.io/contract-nli/
- 수치: 원 논문 §5.2 및 표 7에서 미언급을 제외한 개발 집합의 분석 대상 문서–가설 쌍 중 국소 예외 12%, 비국소 예외 7%, 비연속 근거 28%를 보고했다. 비국소 예외가 없는 경우와 있는 경우의 소수 라벨 정확도는 각각 0.72, 0.00이었다(선택된 가설·개발 표본·해당 BERT-large 기준선). https://aclanthology.org/2021.findings-emnlp.164.pdf
- 검증 가능: 규칙의 일반 문장만 인용하고 다른 문단의 예외를 빠뜨리는 오류; 충분한 근거 여러 구간을 찾는 능력.
- 한계: 동일 17개 가설이 모든 split에 반복되고 NDA 한 영역이다. 우리의 정책 규칙·단위계·실험 시점의 의미가 동일한 것은 아니다. 예외에 약한 모델이 다른 영역에서도 반드시 동일 비율로 실패한다고 결론 내리지 않는다. 법률 의미 검증 자체와 엔진의 실행 적법성 검증은 별개다.

### 2.4 SciFact-Open — 논문 검색에서 발견하지 못한 근거와 범위 차이

David Wadden, Kyle Lo, Bailey Kuehl, Arman Cohan, Iz Beltagy, Lucy Lu Wang, Hannaneh Hajishirzi (2022), *SciFact-Open: Towards open-domain scientific claim verification*, Findings of EMNLP 2022. https://aclanthology.org/2022.findings-emnlp.347/

| 항목 | 내용 |
|---|---|
| 취득 | https://github.com/dwadden/scifact-open ; 데이터 스키마 https://github.com/dwadden/scifact-open/blob/main/doc/data.md |
| 규모 | 279개 주장, 50만 연구 초록. 원 논문 표 2에서 증거가 있는 주장–초록 쌍(ECAP) 460개=기존 209+pooling 신규 251. https://aclanthology.org/2022.findings-emnlp.347.pdf |
| 주석 | 4개 검증 시스템이 낸 후보를 풀링해 사람이 주석한다. 전체 후보 732쌍 중 251쌍이 근거 포함으로 판정됐다. https://aclanthology.org/2022.findings-emnlp.347.pdf |
| 권리 | SciFact 원본의 권리는 주장/주석 CC BY 4.0, 초록 S2ORC ODC-By 1.0, 코드 Apache-2.0으로 명시된다. 그러나 이것을 SciFact-Open 신규 주석 전체의 허가로 자동 확대하지 않는다. SciFact-Open 저장소에서 독립 명시 LICENSE를 확인하지 못했으므로 신규 데이터·코드 재배포 허가: not found. https://github.com/allenai/scifact/blob/master/LICENSE.md ; https://github.com/dwadden/scifact-open |
| 재현 | 원 저자 제공 모델 예측을 내려받아 script/run_eval.py로 논문의 표 5 재계산 가능. 저자는 단일 평가가 1,000회 bootstrap 평균인 논문 결과와 약간 차이 날 수 있다고 설명한다. https://github.com/dwadden/scifact-open |
| 검증 가능 | 과학적 주장의 적용 범위와 초록 내용 사이 불일치, 상충 연구, 미발견 근거, retrieval 실패와 reasoning 실패 분리. |
| 한계 | 풀링 밖 근거가 없다는 의미가 아니다. 초록만으로 원 논문의 표·실험 조건·한계까지 읽을 수 있는 것도 아니다. 전수 정답지가 아니다. |

특히 표 4 및 §3의 범위 불일치 분석은 우리 사례에 직접적이다. 검토한 206쌍 중 91쌍(44%)에 범위 불일치가 있었고, 세부 분포는 일치 115, 근거가 더 좁음 53, 더 넓음 18, 밀접 관련이나 동일하지 않음 20이다. 최소 두 ECAP이 있는 81개 주장 중 16개(20%)는 지지와 반박이 모두 발견됐다. 이 값은 선택된 하위집합의 분모이지 모든 논문 인용의 오류율이 아니다. 원 논문 pp. 4723–4724: https://aclanthology.org/2022.findings-emnlp.347.pdf

원 논문은 좁은 SciFact 환경에서 개발한 시스템이 열린 환경에서 최소 15 F1 포인트 하락했다고 보고한다. 따라서 사내 검색 후보가 이미 정제되어 있는 쌍 시험과 전체 보고서 도서관 검색 시험을 분리한다. https://aclanthology.org/2022.findings-emnlp.347/

### 2.5 FEVEROUS — 표 셀, 문장, 문맥을 함께 지지해야 하는 근거

Rami Aly, Zhijiang Guo, Michael Sejr Schlichtkrull, James Thorne, Andreas Vlachos, Christos Christodoulopoulos, Oana Cocarascu, Arpit Mittal (2021), *FEVEROUS: Fact Extraction and VERification Over Unstructured and Structured information*, NeurIPS Datasets and Benchmarks Track. https://openreview.net/forum?id=h-flVCIlstW

- 취득: https://fever.ai/dataset/feverous.html ; 데이터 DOI https://doi.org/10.5281/zenodo.4911508 ; Hugging Face 카드 https://huggingface.co/datasets/fever/feverous
- 규모: 87,026개 주장. 2020년 12월 위키백과 덤프, SQLite 전처리 자료, 학습·개발·블라인드 테스트, 평가 스크립트가 공식 사이트에 있다. https://fever.ai/dataset/feverous.html
- 권리: 데이터 카드 및 라이선스는 위키백과의 해당 원문 조건, 조건이 없을 때 CC BY-SA 3.0을 명시한다. 공식 평가 코드 독립 라이선스: not found(도입 전 확인). https://huggingface.co/datasets/fever/feverous
- 라벨 및 근거: SUPPORTS, REFUTES, NOT ENOUGH INFO; 각 자료는 최대 3개의 근거 집합과 content/context를 제공한다. 문장 및 셀의 식별자가 보존된다. https://fever.ai/dataset/feverous.html
- 검증 가능: 표의 값이 맞지만 행 헤더·열 헤더·단위·연도와 다른 경우, 문장만으로는 부족한 경우, 여러 요소의 공동 지지. 우리 프로젝트에서는 성능표의 시드 수, 기준판, 비용 단위, 실험 팔을 표 문맥에 해당시키는 시험을 구성할 수 있다.
- 한계: 위키백과의 표이며 공장 측정 원본이나 물리 모델의 원시 센서 데이터가 아니다. blind test gold가 공개 다운로드 파일에 없다는 점을 존중해야 한다. 개발 데이터만 사용하면 최종 시험의 독립성은 자체 확보해야 한다. NEI를 임의로 실제 거짓으로 바꾸지 않는다.

### 2.6 MIRACL — 한국어·영어 검색 qrel, 인용 지지 gold와 혼동 금지

Xinyu Zhang, Nandan Thakur, Odunayo Ogundepo, Ehsan Kamalloo, David Alfonso-Hermelo, Xiaoguang Li, Qun Liu, Mehdi Rezagholizadeh, Jimmy Lin (2023), *MIRACL: A Multilingual Retrieval Dataset Covering 18 Diverse Languages*, TACL 11, pp. 1114–1131. https://aclanthology.org/2023.tacl-1.63/

- 취득: https://github.com/project-miracl/miracl ; 질의 및 qrel https://huggingface.co/datasets/miracl/miracl ; 문단 corpus https://huggingface.co/datasets/miracl/miracl-corpus
- 규모: 논문 기준 18개 언어, 약 7.8만 질의와 72.6만 건 이상의 관련성 판정. 공개 README의 한국어 train 868질의/12,767판정, dev 213질의/3,057판정이다. 판정 건수는 긍정과 부정을 모두 포함한다. https://aclanthology.org/2023.tacl-1.63/ ; https://github.com/project-miracl/miracl
- 권리: GitHub 및 저자 Hugging Face의 qrels/corpus 카드 표시는 Apache-2.0이다. 위키백과 원문 재배포에는 원천 저작권 조건도 별도로 확인해야 한다. https://huggingface.co/datasets/miracl/miracl ; https://huggingface.co/datasets/miracl/miracl-corpus ; https://en.wikipedia.org/wiki/Wikipedia:Copyrights
- 포맷: topics TSV, TREC qrels(질의 ID, Q0, 문서 ID, 관련성 라벨). 원어민이 질의 및 관련성을 판단했다. https://github.com/project-miracl/miracl
- 접근 주의: Hugging Face 원본의 dataset viewer는 임의 Python 로더 실행 필요 때문에 비활성화되었다는 안내가 있다. 데이터 파일을 직접 읽고 검토하지 않은 로더 실행을 피한다. https://huggingface.co/datasets/miracl/miracl
- 검증 가능: 한국어 질의의 검색 관련성, 영어 검색의 별도 측정, 검색기와 인용 판정기의 오류 분리.
- 한계: 기본 과제는 질의와 corpus가 같은 언어인 단일언어 검색이다. KO→EN 또는 EN→KO 주장 함의 정답지로 사용할 수 없다. 관련성 부정은 모순 라벨이 아니다. 다른 모델이 찾은 미주석 문서가 부정이라는 의미도 아니다.

### 2.7 QASPER — 보고서에 답이 존재하는지, 어떤 문단이 필요한지

Pradeep Dasigi, Kyle Lo, Iz Beltagy, Arman Cohan, Noah A. Smith, Matt Gardner (2021), *A Dataset of Information-Seeking Questions and Answers Anchored in Research Papers*, NAACL-HLT, pp. 4599–4610. https://aclanthology.org/2021.naacl-main.365/

- 취득: https://huggingface.co/datasets/allenai/qasper ; https://allenai.org/data/qasper ; 공개 기준선 https://github.com/allenai/qasper-led-baseline
- 규모: 1,585개 NLP 논문, 5,049개 질문. 질문 작성자는 제목·초록을 읽고 질문을 만들며, 별도 주석자가 답과 지지 근거를 제공한다. https://aclanthology.org/2021.naacl-main.365/ ; https://huggingface.co/datasets/allenai/qasper
- 권리: 데이터 카드 CC BY 4.0. 원 논문/그림 등의 개별 권리 및 코드 라이선스 전수 확인: not found. https://huggingface.co/datasets/allenai/qasper
- 스키마: unanswerable, extractive_spans, free_form_answer, yes_no, evidence, highlighted_evidence. 표·그림은 근거 표시에서 별도 표식으로 나타난다. https://huggingface.co/datasets/allenai/qasper/blob/main/README.md
- 검증 가능: 제목과 초록만 읽고 답을 지어내는지, 원문 근거 문단을 찾는지, 답 없음일 때 유보하는지, 여러 문단이 필요한 질문.
- 한계: 질문과 답의 근거 정답지이지 모든 인용 링크에 대한 지지/반박 쌍이 아니다. 유사하지만 미선택된 문단을 인간이 반박으로 주석한 것이 아니다. NLP 실무자 주석이며 제조 분야 전문가 검증은 아니다. 카드에서 지적된 주석자 전문성 한계: https://huggingface.co/datasets/allenai/qasper .

### 2.8 RAGTruth — 주장 분해·근거 밖 오류 탐지용

Cheng Niu, Yuanhao Wu, Juno Zhu, Siliang Xu, KaShun Shum, Randy Zhong, Juntong Song, Tong Zhang (2024), *RAGTruth: A Hallucination Corpus for Developing Trustworthy Retrieval-Augmented Language Models*, ACL 2024, pp. 10862–10878. https://aclanthology.org/2024.acl-long.585/

- 취득: https://github.com/ParticleMedia/RAGTruth ; dataset 아래 response.jsonl과 source_info.jsonl을 source_id로 연결한다. baseline 폴더 및 공개 모델 링크도 제공한다. https://github.com/ParticleMedia/RAGTruth/blob/main/README.md
- 규모: 저자 README 기준 2,965 입력 인스턴스, 17,790 응답, 환각 구간이 표시된 응답 7,664, 표시 구간 14,289. 입력 인스턴스당 여러 모델 응답이므로 17,790개의 독립 질의로 계산하면 안 된다. https://github.com/ParticleMedia/RAGTruth
- 권리: 저장소 MIT. 다만 원천 뉴스·질문 자료의 권리는 별도 확인해야 하며, 저장소 라이선스가 제3자 저작물을 새로 허가하는 것은 아니다. https://github.com/ParticleMedia/RAGTruth
- 주석 필드: 응답 내 시작·종료 offset, label_type, due_to_null, implicit_true, meta, train/test 구분. implicit_true는 주어진 문맥에 언급되지 않았지만 사실 자체는 맞는 경우를 구분한다. 2024년 2월에 주석 추가 및 implicit_true 메타가 포함된 갱신이 있었다. https://github.com/ParticleMedia/RAGTruth/blob/main/README.md
- 검증 가능: 검색 문맥 전체에 없는 주장·모순 구간, 원자 주장 분해기가 놓친 부분, 표·데이터 설명 중 부정확한 수치의 위치.
- 한계: 구간 라벨을 제공하지만 각 오류에 대한 개별 인용 URL의 정확성 정답지는 아니다. 오류 구간이 없다고 모든 인용이 적절하다고 가정할 수 없다. 답변 단계와 근거 단계의 직접 라벨을 새로 붙여야 한다. 버전별 데이터 수정 때문에 해시와 주석 버전을 고정한다.

### 2.9 RefChecker — 주장 그래프와 친화적인 삼중항 검사 기준선

Xiangkun Hu, Dongyu Ru, Lin Qiu, Qipeng Guo, Tianhang Zhang, Yang Xu, Yun Luo, Pengfei Liu, Yue Zhang, Zheng Zhang (2024), *Knowledge-Centric Hallucination Detection*, EMNLP 2024. https://aclanthology.org/2024.emnlp-main.395/ ; 선행 공개본 https://arxiv.org/abs/2405.14486

- 취득: https://github.com/amazon-science/RefChecker ; https://github.com/amazon-science/RefChecker/tree/main/benchmark 에 data, evaluation, human_annotations_v1, response_collection 디렉터리와 gsutil 다운로드 방법이 있다.
- 규모: 300 입력 사례(문맥 없음/잡음 문맥/정확 문맥 각 100), 7개 생성 모델의 2,100 응답, 약 11,000 삼중항 인간 주석. 공개 README에 따르면 삼중항 23%의 이중 주석에 대해 단순 주석자 일치율 95.0%였다(κ와 다름). 저품질 추출 삼중항을 제거한 뒤 만든 시험이라는 점에 유의한다. https://aclanthology.org/2024.emnlp-main.395/ ; https://github.com/amazon-science/RefChecker
- 권리: 코드 Apache-2.0. 데이터 디렉터리는 공개되어 있으나 독립적인 전체 주석/원천 자료의 권리와 다운로드 성공 여부는 not found. 원천 과제로 Natural Questions, MS MARCO, databricks-dolly-15k를 사용한다. https://github.com/amazon-science/RefChecker ; https://github.com/amazon-science/RefChecker/tree/main/benchmark
- 코드 재사용: claim extractor와 checker를 분리하며 LLM 및 NLI 선택, 집계기를 제공한다. 모델 API나 가중치 라이선스와 실행 비용은 별도다. 2026-04-08 저장소가 archive로 전환된 것으로 표시되어 있어 유지보수 위험이 있다. https://github.com/amazon-science/RefChecker
- 검증 가능: 주어–술어–목적어 단위의 근거 판정, 잡음 근거에 대한 강건성, 추출과 검증의 독립 평가.
- 한계: 삼중항만 추출하면 조건·시점·수량·양화사·서술 문맥을 잃을 수 있다(저자 README의 한계 논의). 문맥 전체에 대한 참조 일치와 개별 인용의 충분성은 다르다. 추출기 미출력 항목을 무조건 유보로 치환하면 원자화 누락을 숨길 수 있다. https://github.com/amazon-science/RefChecker

### 2.10 SourceCheckup — 실제 생성 인용과 전문가 검증, 이용권 제한에 특히 주의

Kevin Wu, Eric Wu, Kevin Wei, Angela Zhang, Allison Casasola, Teresa Nguyen, Sith Riantawan, Patricia Shi, Daniel Ho, James Zou (2025), *An automated framework for assessing how well LLMs cite relevant medical references*, Nature Communications 16, article 3615. https://doi.org/10.1038/s41467-025-58551-6 ; https://www.nature.com/articles/s41467-025-58551-6

- 접근: 논문의 Data availability에 공개 Google Drive https://drive.google.com/drive/folders/1a-i974g3XzLCtZLpTLBbqAwK0olpd5JY?usp=drive_link ; 코드 https://github.com/kevinwu23/SourceCheckup ; 코드 DOI https://doi.org/10.5281/zenodo.15015209 .
- 규모: 발표 논문은 의학 질문 800개, 7개 모델, 약 58,000 진술–출처 쌍을 평가한다. 전문가 검증은 그 전체가 아니라 400쌍에 대한 3명 의사의 독립 판단이다. 별도 파싱 검증은 72개 질문/응답 쌍의 330개 진술을 검사했다. https://www.nature.com/articles/s41467-025-58551-6
- 버전 주의: GitHub README에는 질문 1,200개라고 기재된다. 발표 논문의 800개와 다르므로 같은 모집단으로 합치지 않는다. 배포본 manifest와 논문 표를 확인한 후 적용한다. https://github.com/kevinwu23/SourceCheckup/blob/main/README.md
- 권리: 논문은 연구 데이터 접근을 비상업 연구로 명시적으로 제한한다. 실제 인용 URL의 원문 페이지 파일은 저작권 제한으로 배포되지 않는다. 코드 라이선스는 GitHub 페이지에서 명시를 발견하지 못했으며 Zenodo DOI 열람도 실패했다(not found). 코드 공개를 곧 수정·상업 배포 허가로 간주하지 않는다. https://www.nature.com/articles/s41467-025-58551-6 ; https://github.com/kevinwu23/SourceCheckup
- 검증 가능: URL 접근 가능성과 실제 문장 지지의 분리, 생성 인용에 대해 분야 전문가 다수가 판단한 독립 쌍, 파싱 평가와 지지 평가 분리.
- 한계: 58,000건을 모두 의사 인간 gold라고 볼 수 없다. 인간 gold는 확인된 검증 하위집합에 한정한다. 원문 페이지가 시간에 따라 바뀌거나 접근 제한될 수 있어 동일 입력 재현이 어려울 수 있다. 의학의 주장 유형 및 해당 시기 모델의 성능을 제조·물류에 이전할 수 없다. 원문 회수·재배포가 허가되지 않는 자료는 별도 접근 통제한다.

### 2.11 AVeriTeC — 공개 대회 및 상반 근거를 평가하는 실세계 검증 세트

Michael Sejr Schlichtkrull, Zhijiang Guo, Andreas Vlachos (2023), *AVeriTeC: A Dataset for Real-world Claim Verification with Evidence from the Web*, NeurIPS Datasets and Benchmarks. https://openreview.net/forum?id=fKzSz0oyaI

Michael Schlichtkrull, Yulong Chen, Chenxi Whitehouse, Zhenyun Deng 외 (2024), *The Automated Verification of Textual Claims (AVeriTeC) Shared Task*, 7th FEVER Workshop at EMNLP. https://doi.org/10.18653/v1/2024.fever-1.1 ; https://aclanthology.org/anthology-files/pdf/fever/2024.fever-1.1.pdf

- 취득: https://fever.ai/dataset/averitec.html 에 training/development, evidence knowledge store, blind test, 평가 스크립트 및 FEVER 7/8 자료 경로가 있다. https://fever.ai/2024/task.html ; 과거 대회 https://eval.ai/web/challenges/challenge-page/2285/overview ; 새 리더보드 안내 https://huggingface.co/spaces/fever/Fever8 .
- 규모: 원 데이터 50개 팩트체크 기관의 4,568개 실세계 주장. 2024 대회 논문에서 숨은 시험에 1,215개 추가하여 전체 5,783개, 평가 표 2의 시험 분모 2,214개. https://fever.ai/dataset/averitec.html ; https://aclanthology.org/anthology-files/pdf/fever/2024.fever-1.1.pdf
- 권리: 대회 논문에서 데이터 및 baseline CC BY-NC 4.0 명시. 원천 웹 페이지의 별도 권리는 전수 확인하지 않았다. https://aclanthology.org/anthology-files/pdf/fever/2024.fever-1.1.pdf ; https://creativecommons.org/licenses/by-nc/4.0/
- 주석: Supported, Refuted, Not Enough Evidence, Conflicting Evidence/Cherry-picking의 네 종류와 질문–답변 형태의 근거, 정당화, 원천 URL, 주장 날짜 등이 있다. https://fever.ai/dataset/averitec.html
- 평가 대회: 21개 참가 제출 중 18개가 기준선을 넘었고, 우승은 AVeriTeC score 0.63, baseline 0.11이었다. 원 대회에서는 Q+A Hungarian METEOR 근거 점수 0.25 이상 및 판정 일치를 함께 요구했다. https://aclanthology.org/anthology-files/pdf/fever/2024.fever-1.1.pdf
- **알려진 결함:** 대회 자료의 일부 knowledge store에 정답 팩트체크 글이 포함되는 문제를 주최자가 발견하여 제거한 수정 저장소를 배포했다. 과거 리더보드의 63%를 수정판에 대해 재측정한 동일 수치로 해석하면 안 된다. https://aclanthology.org/anthology-files/pdf/fever/2024.fever-1.1.pdf
- 검증 가능: 상충 근거 명시, 실제 질문과 날짜가 있는 근거, verdict만 맞히고 근거는 틀린 시스템을 통과시키지 않는 경쟁 방식.
- 한계: 사회 이슈 팩트체크와 제조 실험·그래프 결정은 다르다. QA 어휘 유사도 기반 근거 점수는 의미상의 충분성을 완전히 입증하지 않는다. 대회 컷오프 0.25를 내부 NLI 임계값으로 복사하지 않는다. 숨은 시험 정답·모든 원천 스냅숏의 공개 여부: not found.

### 2.12 제외 또는 별도 보관할 자료

| 후보 | 판정 및 이유 | 출처 |
|---|---|---|
| CiteGuard, Choi et al. (2026), ACL | 인용이 인간 저자가 고른 인용과 얼마나 맞는가를 중심으로 평가한다. 같은 논문을 선택했다는 것은 그 구간의 개별 주장 함의를 보장하지 않는다. 직접 entailment gold로 혼합하지 않는다. 이 보고서에서 자료 라이선스와 전체 크기는 not found. | https://aclanthology.org/2026.acl-long.282/ |
| ForceBench, Qian et al. (2026), Findings of EMNLP | 관계·양태·범위·시점·수치 강도를 바꾸는 대조쌍이라는 매우 유용한 후보이나, 검색 결과의 초록만 확인되고 원문·데이터 접근이 실패했다. 라이선스/독립 주석 및 배포본 검증 not found; 확인 전 채택 보류. | https://aclanthology.org/2026.findings-emnlp.1577/ |
| AI Hub 한국어 LLM 평가 자료 | 한국어 정확성 등의 자료 소개는 확인했지만 이 과제에 필요한 출처 구간과 독립 claim–evidence 라벨이라는 조건 충족 여부는 not found. | https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=71760 |
| 한국어 정책브리핑 기반 공개 개인 저장소 | 정부 해명문 기반 쌍이 존재한다는 설명은 확인했으나, 독립적인 다수 주석자 및 산업 적용 검증과 실제 라벨 품질을 확인하지 못했다. 독립 gold로 채택하지 않는다. | https://github.com/chelsseeey/korean-factcheck-dataset |

## 3. (b) 서로 다른 공개 레이블을 연결하는 방법과 수식

### 3.1 라벨 변환은 손실을 기록한다

| 원천 | 원 라벨/구간 | K104 매핑 제안 | 잃는 정보 |
|---|---|---|---|
| SciCiteVal | Correct / Incorrect / Unrelated | E / non-E(세부 재판정) / N | Incorrect 중 P, C, V 구별은 원 라벨만으로 확정하지 않음 |
| VitaminC | Supports / Refutes / NEI | E / C / N | 버전의 실제 효력 및 접근 시점은 별도 |
| ContractNLI | Entailment / Contradiction / NotMentioned | E / C / N | 예외 구간을 별도 저장; 인용 누락 여부는 없음 |
| SciFact-Open | support/refute 및 specificity | 원 라벨과 범위 라벨 유지, 필요하면 엄격 기준 P 또는 V로 재판정 | 원 논문의 일반 지지와 우리 엄격 범위 판정이 다를 수 있음 |
| FEVEROUS | SUPPORTS/REFUTES/NOT ENOUGH INFO, evidence sets | E/C/N, 충분집합 후보 | 셀 context를 버리면 단위와 조건을 잃음 |
| AVeriTeC | Supported / Refuted / NEI / Conflicting | E/C/N/X(충돌) | 전체 사실 판정과 특정 인용 지지는 별개 |
| RefChecker | Entailment / Contradiction / Neutral | E/C/N | 추출하지 않은 원자 주장, 누락 인용은 별도 |
| SourceCheckup | support / not support | E / non-E | 모순·부분·접근 오류의 구분은 재주석 |
| MIRACL | relevance | qrel에만 저장 | E/C/N 매핑 금지 |
| RAGTruth | hallucination span 및 메타 | 분해 오류·근거 부족 검사 | 정상 구간을 자동 E로 간주 금지 |
| QASPER | answerable/unanswerable + evidence | 답변 가능성·근거 찾기 | 미선택 문단을 자동 N/C로 간주 금지 |

원천 라벨 정의: https://huggingface.co/datasets/birdie0111/SciCiteVal ; https://github.com/TalSchuster/VitaminC ; https://stanfordnlp.github.io/contract-nli/ ; https://github.com/dwadden/scifact-open/blob/main/doc/data.md ; https://fever.ai/dataset/feverous.html ; https://fever.ai/dataset/averitec.html ; https://github.com/amazon-science/RefChecker ; https://www.nature.com/articles/s41467-025-58551-6 ; https://github.com/project-miracl/miracl ; https://github.com/ParticleMedia/RAGTruth ; https://huggingface.co/datasets/allenai/qasper .

E=완전 지지, P=부분 지지, C=동일 범위에서 반박, N=정보 부족 또는 무관, X=충돌, V=시점/버전/범위 불적합, M=인용 누락, U=조회·판정 불가. P는 지지되는 슬롯을 갖되 모순이 없는 경우다. 이 통합 라벨은 선행 보고서의 개념을 재사용한 내부 제안이며 데이터셋의 공식 라벨은 아니다.

### 3.2 원자 주장과 부분 지지의 보존

RefChecker의 공개 방식은 텍스트를 삼중항 집합으로 추출하여 각각 참조 대비 E/C/N을 검사한다. https://aclanthology.org/2024.emnlp-main.395/ . 본 도서관에서는 단순 삼중항을 다음 속성으로 확장할 것을 제안한다.

$$
c_i=(s_i,r_i,o_i,A_i,t_i,v_i,\sigma_i)
$$

여기서 s=대상, r=술어, o=값/객체, A=필수 조건 및 단위의 집합, t=기준 시점, v=버전, σ=측정·채택·제안·유보 등의 상태. 주장 건수가 단위이다.

주장 i의 필수 의미 슬롯 집합 $A_i^*$ 에 대해 진단용 부분 점수는

$$
D_i=\frac{|\{a\in A_i^*: a\text{ is supported by the allowed evidence}\}|}{|A_i^*|}.
$$

단위는 0–1. 분모는 해당 주장에 필수인 슬롯 수(0개이면 정의 불가). 이 점수는 내부 진단 제안이며 표준 점수가 아니다. 조건이나 술어 관계가 틀리면 슬롯 수만으로 완전 지지로 올리지 않는다. 예외를 무시한 높은 어휘 중첩을 검출하려면 ContractNLI, 특정 조건만 입증한 경우를 분리하려면 SciFact-Open을 사용한다. https://stanfordnlp.github.io/contract-nli/ ; https://aclanthology.org/2022.findings-emnlp.347.pdf

원자화 손실 점검은 독립 사람이 답변을 분해한 주장 집합 H에 대해 의미 보존 매칭된 항목 수를 세어 $R_{\rm extract}=|H_{\rm matched}|/|H|$ 로 기록한다. 중복 추출은 별도로 표시한다. RAGTruth의 오류 구간은 놓친 정보 위치를 찾는 보조 증거이지 완전한 H를 제공하지 않는다. https://github.com/ParticleMedia/RAGTruth

### 3.3 충분 근거 집합, 인용 완전성 및 정확성

선행 보고서의 정의에 맞춰 다음을 재현용 최소 식으로 고정한다. $N$은 검증 필요 원자 주장 수, $C_i$는 주장 i에 실제 연결된 고유 인용 근거 집합, $L=\sum_i |C_i|$ 는 인용 연결 건수다. $J(c_i,E,t)$ 는 기준 시점 t와 적합 범위에서 독립 판정한 집합 E의 라벨이다. $J$가 E일 때만 엄격 완전 지지로 한다.

$$
R_{\rm cite}=\frac{\sum_{i=1}^N {\bf 1}[J(c_i,C_i,t)=E]}{N}.
$$

분모에는 미인용 주장 M도 포함한다. $N=0$이면 NA이다. 인용 연결 j의 정확성은 $b_{ij}=1$ (해당 인용이 주장 전체를 단독 지지하거나 실제 연결된 완전 지지 근거 집합의 구성원이며 적어도 하나의 포함 최소 충분 집합에 기여)로 정의한다. 그 외는 0.

$$
P_{\rm cite}=\frac{\sum_i\sum_{j\in C_i}b_{ij}}{L},\qquad
F_1=\frac{2P_{\rm cite}R_{\rm cite}}{P_{\rm cite}+R_{\rm cite}}.
$$

$L=0$이면 P와 F1은 NA이고, 두 비율이 정의되고 모두 0이면 F1=0. 단위는 0–1 또는 100을 곱한 %. 대체 가능한 두 개의 독립 완전 근거는 모두 정확할 수 있다. 중복 인용 비용은 별도 측정한다. 반박과 지지가 동시에 존재하여 X가 된 집합은 자동 채택하지 않는다. 위 식의 엄격 버전/범위 제한, 집합의 포함 최소 조건은 K104의 정책 선택이다. 기반 연구: Nelson F. Liu, Tianyi Zhang, Percy Liang (2023), Findings of EMNLP, https://aclanthology.org/2023.findings-emnlp.467/ ; Tianyu Gao et al. (2023), EMNLP, https://aclanthology.org/2023.emnlp-main.398/ ; 충분한 근거 집합 예제 데이터 https://fever.ai/dataset/feverous.html .

다음처럼 문서 골드 목록이 완전하지 않을 수 있으므로 별도의 집합 회수 진단을 둔다.

$$
G_{\rm hit}=\frac{1}{N_G}\sum_{i:G_i\ne\emptyset}{\bf 1}\left[\exists g\in G_i:g\subseteq C_i\right].
$$

$G_i$는 독립 주석자가 기록한 대안적 충분 근거 집합들의 집합, $N_G$는 그 목록이 있는 주장 수이다. 이 식은 본 보고서의 설계이며 공개 gold에 알려진 집합을 회수했는지만 평가한다. gold 밖의 신규 유효 근거는 별도 사람이 재판정한다. SciFact-Open의 풀링 한계와 FEVEROUS의 집합 구조가 이 구분의 이유다. https://aclanthology.org/2022.findings-emnlp.347/ ; https://fever.ai/dataset/feverous.html

### 3.4 버전 대조쌍과 반박 오통과 지표

VitaminC를 재사용한 내부 지표는 판정을 바꾸었는지와 양쪽을 모두 맞혔는지를 구분한다. 서로 다른 정답을 가진 대조쌍 수 $M$에 대해,

$$
S_{\rm flip}=\frac{1}{M}\sum_{k=1}^M{\bf 1}[\hat y_k^+\ne\hat y_k^-],
$$

$$
A_{\rm pair}=\frac{1}{M}\sum_{k=1}^M{\bf 1}[\hat y_k^+=y_k^+\land\hat y_k^-=y_k^-].
$$

$+$, $-$는 실제로 서로 다른 gold 레이블을 갖는 고정 주장과 두 근거 버전, $\hat y$는 자동 판정이다. 모두 무차원 비율. 항상 무작위로 라벨을 바꿔 flip을 높이는 모델을 pair accuracy로 잡는다. 선행 대조 실험: https://aclanthology.org/2021.naacl-main.52.pdf . 두 번째 수식의 채택은 K104 제안이다.

$$
FAR_C=\frac{\#\{\text{gold C 또는 X인데 자동 E로 통과}\}}{\#\{\text{gold C 또는 X}\}},
\qquad
FAR_V=\frac{\#\{\text{gold V인데 자동 E로 통과}\}}{\#\{\text{gold V}\}}.
$$

분모는 해당 오류 유형의 건수이고 분모 0은 NA. 모순과 범위 위반을 전체 평균 F1로 감추지 않는다. 충돌 데이터 근거: https://fever.ai/dataset/averitec.html ; https://aclanthology.org/2022.findings-emnlp.347/ .

### 3.5 대회 점수와 검색 지표는 별개 트랙

AVeriTeC 2024 대회 방식의 핵심을 쓰면

$$
A_{\rm AV}=\frac{1}{n}\sum_{i=1}^n {\bf 1}[\hat y_i=y_i]\cdot{\bf 1}[u_i\ge0.25].
$$

$n$은 대회 주장 수, $u_i$는 제출 QA와 gold QA의 Hungarian matching METEOR 근거 점수, $\hat y_i$는 제출 verdict, $y_i$는 gold verdict. 2024 대회의 임계값은 0.25이고 근거 QA는 최대 앞 10개를 평가했다. 이 수치는 의미적 지지의 보편 임계값이 아니다. https://aclanthology.org/anthology-files/pdf/fever/2024.fever-1.1.pdf

우리 프로젝트의 대응 방식은 METEOR가 아닌 인간 충분 근거 판정을 통과 조건으로 삼는 $A_{\rm decision}=\sum_i {\bf 1}[\hat y_i=y_i \land J(c_i,C_i,t)=E]/n$을 채택 후보로 두는 것이다. 다만 유보/반박이 정답인 질의에서는 올바른 반박 또는 정보 부족 설명이 뒷받침되는지 별도 조건으로 정의하고, E만 요구하는 지지 주장 트랙과 혼합하지 않는다.

MIRACL의 검색 트랙에서는 질의 q의 알려진 관련 문단 집합 $Rel_q$ 및 상위 k개 결과 $Top_k(q)$로

$$
R@k(q)=\frac{|Rel_q\cap Top_k(q)|}{|Rel_q|}.
$$

분모는 알려진 관련 문단 수다. nDCG@k도 기록할 수 있으며, $DCG@k=\sum_{j=1}^k (2^{rel_j}-1)/\log_2(j+1)$, $nDCG=DCG/IDCG$, $rel_j$는 j위 관련성, IDCG는 같은 라벨로 얻는 이상적인 DCG이다. 분모 0은 별도 보고. 이 식의 원 출처: Kalervo Järvelin, Jaana Kekäläinen (2002), JASIST, *Cumulated gain-based evaluation of IR techniques*, https://doi.org/10.1002/asi.10137 ; MIRACL 데이터 https://github.com/project-miracl/miracl . 검색 지표는 citation recall이 아니다.

## 4. (c) 공개 연구의 수치와 전이 가능성

서로 다른 모집단과 평가 단위이므로 아래 수치를 하나의 leaderboard로 순위 매기지 않는다.

| 출처/실험 | 보고된 수치 | 분모·조건·의미 | 적용 가능성 |
|---|---|---|---|
| SciCiteVal, LREC 2026 | 302/1,034 정확, 302/1,034 부정확, 430/1,034 무관 | 인용 쌍의 구성비이며 모델 성능 아님 | 영어 과학 인용 쌍 평가 가능. 자연 오류율 아님. https://huggingface.co/datasets/birdie0111/SciCiteVal |
| VitaminC, NAACL 2021 | 56%→86% | 대조 근거에 따른 판정 뒤집힘, FEVER 학습 대비 VitaminC 추가 | 시점/버전 민감성 검증. 두 판정 동시 정확도와 다름. https://aclanthology.org/2021.naacl-main.52.pdf |
| VitaminC | κ=0.7065 | 2,000쌍, 4명 Fleiss κ | 주석 어려움 참고치, 우리 κ 합격선 아님. https://aclanthology.org/2021.naacl-main.52.pdf |
| ContractNLI, Findings EMNLP 2021 | 12% 국소 예외, 7% 비국소 예외, 28% 비연속 구간 | 선택된 개발 집합 분석; NLI에서 NotMentioned 제외 | 예외 음성 사례 필요. https://aclanthology.org/2021.findings-emnlp.164.pdf |
| ContractNLI, 표 7 | 비국소 예외 유무의 소수 라벨 정확도 0.00 대 0.72 | 선택 가설, BERT-large, 개발 집합 | 일반 규칙만 읽는 평가기 점검. https://aclanthology.org/2021.findings-emnlp.164.pdf |
| SciFact-Open, Findings EMNLP 2022 | 91/206=44% 범위 불일치; 16/81≈20% 상충 | 범위 주석한 쌍 및 두 근거 이상 주장 하위집합 | 측정 범위 및 반대 결과를 별도 기록. https://aclanthology.org/2022.findings-emnlp.347.pdf |
| SciFact-Open | F1 최소 15 포인트 하락 | 작은 corpus에서 개발된 검증기의 열린 corpus 시험 | 검색/근거 검증 분리 필요. https://aclanthology.org/2022.findings-emnlp.347/ |
| RAGTruth, ACL 2024 | 7,664/17,790≈43.08% | 적어도 하나 표시 구간을 가진 생성 응답(저자 README), 복수 모델·과제 | 주어진 문맥 오류 탐지 재료, 인용 정확성 아님. https://github.com/ParticleMedia/RAGTruth |
| RefChecker, EMNLP 2024 | 이중 주석 23%, 단순 일치 95.0% | 추출된 삼중항의 하위집합; κ 아님 | 그래프 친화적 baseline의 참고. https://github.com/amazon-science/RefChecker |
| SourceCheckup, Nature Communications 2025 | 50–90%의 모델 응답이 완전히 지지되지 않음; 웹 검색 GPT-4o에서 약 30% 진술 미지지 | 의학 질문, 해당 자동 검사 및 의사 400쌍 검증; 응답과 진술 분모 상이 | 실제 인용의 검증 필요. 수치를 사내 예상치로 쓰지 않음. https://doi.org/10.1038/s41467-025-58551-6 |
| AVeriTeC 대회, FEVER 2024 | 0.11→0.63(기준선과 우승) | 숨은 시험 2,214건; 판정+근거 통과 조건; 당시 knowledge store | 봉인 대회 참고. 정답 글 누출 수정판과 혼동 금지. https://aclanthology.org/anthology-files/pdf/fever/2024.fever-1.1.pdf |

공개 자료를 실제 사내 도서관에 이전할 때 고정해야 하는 조건은 언어, 도메인, 주장 강도, 근거 버전, 근거 길이, 표/그래프 구조, 원천 접근성, 주석 지침이다. 한영 버전 그래프에 대해 확인된 수치적 NLI 임계값, 기대 F1, 언어 간 성능 격차, 보편 부분 지지 가중치: **not found**. 단일 공개 성능 숫자로 채택하지 않는다.

## 5. (e) 재현 비교 — 실제 공개 분포 기준선, 봉인 fixture 및 독립 평가 계획

### 5.1 시험을 세 트랙으로 나눈다

| 트랙 | 공개 자료 | 고정 비교 | 목적 |
|---|---|---|---|
| A: 검색 | MIRACL KO/EN, QASPER | BM25 대 현재 검색기, 동일 qrel 및 후보 corpus | 자료를 찾는 능력 |
| B: 근거 판정 | SciCiteVal, VitaminC, ContractNLI, FEVEROUS, SciFact-Open | 링크 존재/어휘 중첩/NLI/조건·버전 인지 평가기 | 주어진 쌍·근거 집합의 지지 판정 |
| C: 전체 응답 | 기존 K104 인용 주석, SourceCheckup 전문가 subset(허용 시), 신규 내부 정답지 | 동일 질문, 서로 다른 생성·인용 방법 | 실제 인용 완전성과 정확성 및 답변 요구 충족률 |

B와 C를 구분한다. 자동 평가기의 인간 일치 검증을 먼저 한다. 평가기가 검증되지 않은 상태에서 그 평가기로 새로운 답변 시스템의 승리를 선언하면 순환적이다. A의 qrel과 B의 claim–evidence gold는 독립 작성한다. 이 설계는 본 보고서 제안이며 실제 실행 기록은 없다. 관련 원천: https://github.com/project-miracl/miracl ; https://huggingface.co/datasets/birdie0111/SciCiteVal ; https://github.com/kevinwu23/SourceCheckup .

### 5.2 공개 SciCiteVal 분포로 계산한 무정보 기준선

공개 데이터 카드의 수(302 정확, 302 부정확, 430 무관)만으로 계산한다. 실제 다운로드 행별 추론 결과가 아니다.

| 기준선 | 판정 방식 | 정확도 | macro F1 |
|---|---|---:|---:|
| 3분류 무정보 | 전부 Unrelated | 430/1034 = 41.59% | (2×430/(1034+430))/3 = 19.58% |
| 이진 무정보 | 전부 non-E(Incorrect+Unrelated) | 732/1034 = 70.79% | (2×732/(1034+732))/2 = 41.45% |
| 이진 인용 존재 기준선 | 전부 E | 302/1034 = 29.21% | (2×302/(1034+302))/2 = 22.60% |

출처: https://huggingface.co/datasets/birdie0111/SciCiteVal/blob/main/README.md . 수치는 공개된 분포에서의 산술값이다. 세 레이블 및 이진 macro-F1은 비교 단위가 다르다. gold 클래스가 존재하는데 예측이 전혀 없으면 해당 클래스 F1=0으로 정의했다.

$$
F_{1,k}=\frac{2TP_k}{2TP_k+FP_k+FN_k},\quad
F_{\rm macro}=\frac{1}{K}\sum_{k=1}^K F_{1,k}.
$$

K는 평가 레이블 수(2 또는 3), TP/FP/FN은 쌍 건수. 정확도는 맞은 쌍 건수/전체 쌍 건수. 70.79% 정확도는 실제 지지 사례를 하나도 인정하지 못하는 시스템도 얻을 수 있는 값이다. 그러므로 정확도 단독 채택은 금지한다.

### 5.3 봉인 예제 — 동일 원자 주장과 같은 인용의 계측 비교

아래 수치와 규칙은 이 보고서에서 새로 만든 **가상 fixture**다. TAKT의 실제 실험 결과가 아니며, 실제 독립 주석도 아니다. 개발 이후 봉인할 사례의 형식 및 지표 구현 검산을 보여준다. 공개 자료 설계의 근거: VitaminC https://aclanthology.org/2021.naacl-main.52/ ; ContractNLI https://stanfordnlp.github.io/contract-nli/ ; SciFact-Open https://aclanthology.org/2022.findings-emnlp.347/ ; FEVEROUS https://fever.ai/dataset/feverous.html .

가정: 판 A에 대한 v2 결과의 평균 비용, 특정 시드 결과, 채택 계약, 결정 상태, 용어 사전이 존재한다. 판정 시점 이후 확보된 값도 따로 존재한다.

| 주장 ID | 검증 필요 주장(가상) | 연결 근거(가상) | 기대 집합 라벨 | 정확 연결 수 / 전체 |
|---|---|---|---|---:|
| c1 | v2 판 A 비교 평균 비용 4% 감소 | e1 기준 100비용단위, e2 후보 96비용단위; 동일 조건 | E, 두 인용 공동 필요 | 2/2 |
| c2 | 같은 비교의 모든 시드에서 비용 감소 | e3 일부 시드 비용 증가 기록 | C | 0/1 |
| c3 | 조건 L 및 비용 한도 충족 때 채택 가능 | e4 조건 L만 설명, 비용 한도 없음 | P | 0/1 |
| c4 | 현재 R 규칙 채택 상태 | e5 구버전 v1 승인 기록만 인용 | V | 0/1 |
| c5 | v2 후보의 결정은 보류 | e6 v2 보류 기록 | E | 1/1 |
| c6 | 판 B도 비용 감소 | 인용 없음 | M | 0/0 |
| c7 | 옛 용어 R-old와 새 용어 R-new는 동일 개념 | e7 명시적 용어 사전, e8 관련 없는 문단 | E | 1/2 |
| c8 | 결정 당시에 정시율 0.95가 알려졌다 | e9 결정 이후의 최초 측정 보고서 | V | 0/1 |

c1의 계산은 $(100-96)/100=0.04$이며 비용단위는 가상 단위다. 8개 주장, 9개 연결이며 7개 주장에 인용이 있고, 엄격 E는 3개, 정확 연결은 4개다.

| 방식 | 완전성 | 정확성 | F1 |
|---|---:|---:|---:|
| B0: 링크가 있으면 지지한다고 간주 | 7/8=87.50% | 9/9=100.00% | 14/15=93.33% |
| 사람이 정한 엄격 기대값 | 3/8=37.50% | 4/9=44.44% | 24/59≈40.68% |

B0 값은 정확한 성능이 아니라 링크 존재의 잘못된 대용점수이다. 동일 답변에서 근거 의미를 읽는 것만으로 그 오류가 드러난다. 제안 평가기 B2의 성공은 가상의 기대 라벨을 재현하는 것만으로 끝나지 않고, 새로 수집한 실제 독립 시험에서도 사람 점수와 일치해야 한다.

### 5.4 공개 코드 및 재현 명령

실행 전에 commit SHA, 데이터 해시 및 모델 체크포인트·라이선스를 고정한다. 아래 명령은 저자 README에 있는 재현 경로를 확인하여 적은 것이며, 이 채팅에서 실제 데이터 다운로드나 모델 실행을 수행하지 않았다. 저장소 라이선스가 불분명한 코드는 권리 확인 후에만 재사용한다.

~~~bash
# 직접 인용 쌍: 데이터만 내려받아 검산한다.
curl -L -o experiment_dataset.tsv \
  https://huggingface.co/datasets/birdie0111/SciCiteVal/resolve/main/experiment_dataset.tsv
sha256sum experiment_dataset.tsv

# 대조쌍 (MIT 코드, 데이터 조건 별도)
git clone https://github.com/TalSchuster/VitaminC.git
# 검토·고정한 SHA에서 README의 fact verification 절차 사용:
# sh scripts/run_fact_verification.sh

# SciFact-Open (신규 데이터/코드 권리 확인 후)
git clone https://github.com/dwadden/scifact-open.git
# README의 환경을 고정하고 스크립트를 검토한 후:
# bash script/get_data.sh
# python script/run_eval.py

# RefChecker (Apache-2.0 코드; 주석·원천 자료 이용권 확인)
git clone https://github.com/amazon-science/RefChecker.git
# benchmark/data 에서 검토된 download_data.sh 이용.
# 평가기 및 모델의 의존성과 사용권을 먼저 확인한다.

# RAGTruth (데이터 원천 권리 확인)
git clone https://github.com/ParticleMedia/RAGTruth.git
# response.jsonl과 source_info.jsonl을 source_id로 연결한다.
~~~

출처: https://huggingface.co/datasets/birdie0111/SciCiteVal/blob/main/experiment_dataset.tsv ; https://github.com/TalSchuster/VitaminC ; https://github.com/dwadden/scifact-open ; https://github.com/amazon-science/RefChecker/tree/main/benchmark ; https://github.com/ParticleMedia/RAGTruth .

실제 모델 결과의 재현은 아래의 통합 점수기와 별개로 원 저장소의 native scorer도 실행한다. 예를 들어 FEVEROUS의 공식 평가기 https://fever.ai/dataset/feverous.html , AVeriTeC의 버전별 평가기 https://fever.ai/dataset/averitec.html . 서로 다른 평가 기준을 섞지 않는다.

### 5.5 검산용 최소 코드(표준 라이브러리)

아래 코드는 공개 분포와 가상 예제의 산술 재현 및 공개 SciCiteVal 파일을 받은 이후의 단순 검사 코드이다. 실제 외부 모델 점수는 산출하지 않았다. 파일에서 계산하는 전체 분포의 예상값과 실제 다운로드본이 다를 경우 조용히 수정하지 않고 버전을 조사한다.

~~~python
import csv
import hashlib
from collections import Counter
from pathlib import Path
from math import isclose

def ratio(a, b):
    return a / b if b else None

def f1(p, r):
    if p is None or r is None:
        return None
    return 2 * p * r / (p + r) if p + r else 0.0

def score(gold, pred, labels):
    assert len(gold) == len(pred) and gold
    assert set(gold) <= set(labels) and set(pred) <= set(labels)
    fs = []
    for k in labels:
        tp = sum(a == k and b == k for a, b in zip(gold, pred))
        fp = sum(a != k and b == k for a, b in zip(gold, pred))
        fn = sum(a == k and b != k for a, b in zip(gold, pred))
        fs.append(2*tp/(2*tp+fp+fn) if 2*tp+fp+fn else 0)
    return (sum(a == b for a,b in zip(gold,pred))/len(gold),
            sum(fs)/len(fs))

dist = {"Correct":302, "Incorrect":302, "Unrelated":430}
gold = [k for k,n in dist.items() for _ in range(n)]
print("public count baseline", score(gold, ["Unrelated"]*len(gold), list(dist)))
binary = ["E" if x == "Correct" else "non-E" for x in gold]
for p in ("E", "non-E"):
    print("public binary baseline", p,
          score(binary, [p]*len(binary), ["E", "non-E"]))

def load_sciciteval(path):
    path = Path(path)
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    if not rows:
        raise ValueError("empty dataset")
    # Dataset card names the column Label. If export format changes,
    # inspect the header and explicitly update the adapter.
    label_key = next((k for k in rows[0] if k.strip().lower() == "label"), None)
    if label_key is None:
        raise ValueError("unexpected schema")
    counts = Counter(r[label_key].strip() for r in rows)
    print("release sha256", digest, "counts", counts)
    assert counts == Counter(dist), "release changed: review and pin"
    # No model training here; use original QASA IDs and source families
    # for grouped split, not this file's row order.
    return rows

# After fetching and recording the real release:
# rows = load_sciciteval("experiment_dataset.tsv")
# Predictions must include source-group, stable row ID/hash, and
# the fixed model/prompt version; reject mismatched or missing IDs.

fixture = [
    ("E", [1,1]), ("C", [0]), ("P", [0]), ("V", [0]),
    ("E", [1]), ("M", []), ("E", [1,0]), ("V", [0])
]
n = len(fixture)
l = sum(len(e) for _,e in fixture)
r0 = ratio(sum(bool(e) for _,e in fixture), n)
p0 = ratio(l, l)
r = ratio(sum(y == "E" for y,_ in fixture), n)
p = ratio(sum(sum(e) for _,e in fixture), l)
assert (n,l) == (8,9)
assert isclose(f1(p,r), 24/59)
print("link presence", r0,p0,f1(p0,r0))
print("strict expected", r,p,f1(p,r))

def kappa(a,b):
    assert len(a) == len(b) and a
    n = len(a)
    ca,cb = Counter(a),Counter(b)
    po = sum(x == y for x,y in zip(a,b))/n
    pe = sum(ca[k]*cb[k] for k in ca.keys() | cb.keys())/(n*n)
    return po, (po-pe)/(1-pe) if pe < 1 else None

a = ["E","C","P","V","E","M","E","V"]
b = ["E","C","N","V","E","M","E","V"]
assert isclose(kappa(a,b)[1], 41/49)
print("synthetic agreement", kappa(a,b))
~~~

예상 출력: 공개 3분류 정확도 약 0.4159, macro F1 약 0.1958, 이진 non-E 정확도 약 0.7079, macro F1 약 0.4145, 링크 존재 F1 약 0.9333, 엄격 F1 약 0.4068, 가상 사람 일치율 0.875 및 κ 약 0.8367. 위는 산술 검산 결과이며 코드 전체를 실행하여 원격 파일을 검증한 결과는 아니다. 실제 파일의 라벨 철자와 컬럼을 검사하는 것은 이 코드의 명시적인 실패 조건이다.

### 5.6 독립 주석과 봉인 설계

다음은 사용자와 별도 합의하지 않은 초기 제안이다. 규모는 검정력 분석 후 고정한다.

| 층 | 자료/구성 | 분리 방법 |
|---|---|---|
| 공개 직접 쌍 | SciCiteVal 전량을 외부 시험으로 둔다. 모델 선택에 사용하려면 QASA 원본 그룹별 개발/시험 분리 후 또 다른 공개 시험 확보 | 동일 원 출처·왜곡쌍·가까운 중복은 같은 그룹 |
| 공개 개정쌍 | VitaminC 실제/합성 개정을 구분하고 공식 test 유지 | 개정쌍 및 문서 가족 단위 |
| 공개 조건·표 | ContractNLI 공식 test와 FEVEROUS 공개 dev 중 사전에 봉인한 자료 | 계약/위키 문서 단위 |
| 공개 과학 검색 | SciFact-Open 공개 예측 및 pool | 주장 가족 단위; 미주석 신규 근거는 사람이 재판정 |
| 내부 개발 | 40개 질문 가족(제안) | 각 질문의 양언어·이전 용어·근거 버전은 한 가족 |
| 내부 봉인 | 추가 60개 질문 가족(제안); 구버전, 조건, 측정, 상충/미해결 각 15가족 | 새 결정·새 문서·새 버전 중심; 시험 질문/정답은 개발에 노출하지 않음 |

내부 봉인 60가족은 탐색적 초기 계획이지 통계적 충분성이 확인된 표본 크기가 아니다. 각 가족에 최소 원문·번역/구용어 변형을 포함하고, 검증 필요 주장·실제 인용뿐 아니라 적절한 근거가 없는 경우를 만든다. 모든 질문과 주장/근거 연결에 두 사람의 독립 판정을 받는다. 도메인 전문가와 별도 언어 검토자 등 필요한 역할을 정하되 한쪽 판정을 먼저 보여주지 않는다.

합의는 Cohen, Jacob (1960), *A Coefficient of Agreement for Nominal Scales*, Educational and Psychological Measurement 20(1), pp. 37–46, https://doi.org/10.1177/001316446002000104 의 κ를 사용한다.

$$
p_o=\frac{1}{n}\sum_i{\bf 1}[a_i=b_i],\quad
p_e=\sum_{k=1}^K p_{a,k}p_{b,k},\quad
\kappa=\frac{p_o-p_e}{1-p_e}.
$$

n=두 독립 평가자가 모두 판단한 동일 항목 수, K=라벨 수, a/b=주석자, $p_{a,k}$=주석자 a의 라벨 k 사용 비율. $p_e=1$이면 κ는 정의하지 않는다. 전체 일치율, 라벨별 일치 및 혼동표도 함께 공개한다. 질문–문서 qrel과 주장–인용 pair, 주장–집합 단위 κ를 혼합하지 않는다.

가상 c1–c8의 예에서는 두 평가자가 c3에만 P/N으로 불일치한다고 가정했다. $p_o=7/8$, $p_e=15/64$, $\kappa=41/49\approx0.8367$. 실제 인간 실험이 아니다. 실제 공개 참고치인 VitaminC의 κ=0.7065는 4인 Fleiss κ이므로 이 2인 Cohen κ와 단순 우열 비교하지 않는다. Fleiss, Joseph L. (1971), *Measuring nominal scale agreement among many raters*, Psychological Bulletin 76(5), pp. 378–382, https://doi.org/10.1037/h0031619 ; VitaminC https://aclanthology.org/2021.naacl-main.52.pdf .

### 5.7 평가기 기준선과 검정

| 팔 | 동결 조건 | 기준 |
|---|---|---|
| B0 | 인용 존재 및 링크 유효만 사용 | 나쁜 대용 지표 |
| B1 | 동일 주장·근거의 어휘 중첩 + 임계값(개발만 사용) | 간단한 결정적 기준선 |
| B2 | 기존 K104 NLI 평가기, 동일 고정 모델·프롬프트 | 현재 채택 후보 또는 비교 기준 |
| B3 | B2에 원자 조건/단위/버전·상태 및 충분집합 체크를 추가 | 제안 후보 |

B1의 구체 예로 토큰 집합 Jaccard $|T(c)\cap T(e)|/|T(c)\cup T(e)|$ 을 사용한다(분모 0은 NA). 한국어 토큰화기·영어 정규화를 개발 전에 고정한다. 이는 이 보고서가 정한 단순 기준선이지 인용 검증 표준이 아니다. B3가 어휘 대조에 민감해야 한다는 자료상의 근거: https://aclanthology.org/2021.naacl-main.52/ ; https://stanfordnlp.github.io/contract-nli/ . B2의 기존 실측 성능 및 실제 모델 정보는 not found.

동일 gold가 있는 B2/B3 비교에서 질문 가족별 점수 차이 $\delta_q=m_{B3}(q)-m_{B2}(q)$ 를 계산한다. 평균 차이는 $Q^{-1}\sum_q\delta_q$, Q는 질문 가족 수. 원자 주장/쌍이 여러 개일 때 가족을 함께 재표집하는 paired bootstrap으로 95% 구간을 구한다. 방법 근거: Bradley Efron (1979), Annals of Statistics, *Bootstrap Methods: Another Look at the Jackknife*, https://doi.org/10.1214/aos/1176344552 . pp 차이는 비율 차이에 100을 곱한다.

자동 평가기 자체는 인간 gold에 대한 macro-F1, 클래스별 precision/recall, $A_{\rm pair}$, $FAR_C,FAR_V$와 사람이 평가한 $P_{\rm cite},R_{\rm cite}$에 대한 MAE를 보고한다. $MAE_R=\sum_q|\widehat R(q)-R_{\rm human}(q)|/Q$ 와 동일 방식의 $MAE_P$로 정의한다. 질의별 점수가 NA일 때 분모를 명시하고 제외 건수와 사유를 함께 남긴다. 실제 답변 시스템 비교에서는 답변 필수 항목의 인간 판정 충족률도 별도 보고한다. 짧게 대답하여 검증할 주장을 줄이는 방식이 지표 개선으로 오인되지 않도록 한다.

### 5.8 실패 및 무효화 계약(제안)

| 시험 | 무효화 또는 채택 보류 결과 |
|---|---|
| 인간 gold | 독립 일치가 낮거나 조건·버전·부분/불충분 경계의 판정이 불안정하면 자동 평가 성능 해석 보류. 초기 제안 κ≥0.70은 보편 기준이 아니며 파일럿 후 봉인 전에 결정 |
| 누출 | 원 QASA 변형, 개정쌍, 같은 결정 가족이 개발과 시험 양쪽에 포함되거나 AVeriTeC의 정답 글처럼 gold 설명이 corpus에 포함되면 독립성 주장 무효 |
| 공개 직접 쌍 | B3의 binary 및 native label 점수를 B2와 같은 입력·분모로 비교, macro-F1 개선의 paired 구간이 0을 포함하면 개선 근거 부족 |
| 버전·조건 | B3가 상충/미래 버전/조건을 높은 점수로 통과시키고 사전 선언한 핵심 회귀 사례에서 false accept가 1건이라도 나오면 결정 자동승인 채택 보류 |
| 정확도·완전성 | B3의 사람 P/R에 대한 오차가 줄지 않거나 한 쪽만 개선하고 다른 쪽 악화가 허용 한계를 초과하면 포괄 우월 주장 기각 |
| 언어 | KO↔EN 양방향과 구용어 층에서 성능이 불안정하면 영어 공개 점수가 높더라도 사내 배포 보류 |
| 답변 범위 | 필요한 주장을 삭제하거나 인용을 과다 부착해 R만 개선하면 end-to-end 개선 기각 |
| 재현 및 권리 | 파일 해시, 모델 버전, 판단 시점, 예측 ID 불일치 또는 원천 권리 불명확 시 해당 실험·배포 보류 |

표의 임계값은 내부 초안이다. 핵심 음성 0건 통과 조건은 오류확률이 0이라는 주장과 다르다. 실제 표본 수, 신뢰구간, 판정 오류 분포를 함께 보고한다. 대조 근거와 누출 사례의 문헌 근거: https://aclanthology.org/2021.naacl-main.52/ ; https://aclanthology.org/anthology-files/pdf/fever/2024.fever-1.1.pdf ; https://aclanthology.org/2022.findings-emnlp.347/ .

## 6. 도입 순서, 권리 및 재현성 관리

1. 공개 원천 등록: 데이터/코드/모델/원문 텍스트 권리 각각, 원본 URL, commit 및 파일 해시, 접근 조건, 원 라벨과 단위를 남긴다.
2. CC BY 계열 직접 쌍 및 CC BY-SA 조건을 검토한 대조쌍·표 근거 자료로 사람이 해석 가능한 회귀 fixture를 만든다. 데이터와 코드의 라이선스를 혼동하지 않는다.
3. 비상업 데이터(SourceCheckup, AVeriTeC)는 상업 목적의 제품·배포·학습 데이터로 자동 흡수하지 않는다. 필요하면 별도 허락 또는 내부 자체 주석 자료로 대체한다.
4. MIRACL qrel과 claim–evidence gold를 별도 파일/테이블에 저장한다. 원 자료의 미주석·비관련·반박을 섞지 않는다.
5. 원래 판정 결과와 K104 엄격 판정을 이중 저장한다. 동일 자료의 분해·정규화 결과를 평가 정답으로 자동 채택하지 않는다.
6. 공개 자료로 평가기 결함을 잡은 뒤 내부 봉인 시험에서 적용 가능성을 판단한다. 모델 재학습 이후 동일 외부 시험을 반복 튜닝하지 않고 새 시험을 확보한다.

설계의 근거는 SciCiteVal의 원 출처 ID https://huggingface.co/datasets/birdie0111/SciCiteVal/blob/main/README.md ; VitaminC 데이터 권리 https://github.com/TalSchuster/VitaminC/blob/main/DATA_LICENSE ; SourceCheckup 데이터 제한 https://www.nature.com/articles/s41467-025-58551-6 ; AVeriTeC 공유 과제 규정 https://fever.ai/dataset/averitec.html ; SciFact-Open 풀링 https://aclanthology.org/2022.findings-emnlp.347/ 이다. 실제 기업 환경에서 각 자료의 이용 조건이 충족되는지는 별도로 확인해야 한다.

## 7. 한계와 not found

| 항목 | 조사 결과 |
|---|---|
| 과학 인용의 인간 주석 긍정·부정·무관 쌍 | SciCiteVal에서 확인 |
| 버전 변경·조건·예외·부분 범위·충돌·표 근거 주석 | VitaminC, ContractNLI, SciFact-Open, FEVEROUS, AVeriTeC에서 확인 |
| 실제 생성 인용의 전문가 주석 | SourceCheckup 400쌍, 비상업 연구 제한 및 원문 재현 제한 |
| 한국어 검색 인간 qrel | MIRACL KO에서 확인 |
| 동일한 한영 제조/물류 결정 그래프의 공개 claim–evidence gold | not found |
| 실제 구·신 용어와 결정 시점/효력의 독립 주석 공개 세트 | not found |
| KO→EN/EN→KO의 해당 도서관 성능, κ, 임계값 | not found |
| SciCiteVal 원문 논문 표, 독립 일치 수치 및 공식 봉인 split | not found; 초록, 학술대회 페이지, 데이터 카드, 파일 목록은 확인. 원문 PDF 접근 실패 |
| SciFact-Open 신규 데이터/코드의 독립 명시 라이선스 | not found; 원 SciFact 라이선스와 구별 |
| RefChecker 주석 및 원 자료 전체 이용권, SourceCheckup 코드 라이선스 | not found |
| 원천 기사/논문의 상업 이용·재배포권 전수 검사 | not found |
| 공개 데이터 원격 다운로드 및 실제 자동 모델 실행 | 미실행; 논문·공식 공개 설명 조사와 공개 분포·가상 fixture 산술 검산 |
| 실제 독립 내부 주석 비교 및 통계적 검정 | not found |
| 공개 대회에서 지표 개선이 실제 TAKT 의사결정 안전·경제 성과를 개선한다는 독립 검증 | not found |

조사 중 VitaminC, ContractNLI, SciFact-Open은 원문 PDF 및 관련 페이지 이미지를 확인했다. AVeriTeC 2024 대회는 원문 PDF 텍스트의 규정·표를 확인했으나 페이지 이미지 조회가 실패했다. SciCiteVal은 공식 LREC 원문 PDF 접근에 실패하여 학술대회 초록 및 공개 저자 데이터 카드에 한정했다. SourceCheckup은 논문 DOI 및 원문 검색 결과, Data availability, 저장소를 확인했지만 DOI redirect 및 일부 원문 사이트 접근 제한, Zenodo 코드 DOI 열람 실패가 있었다. 수치와 이용 조건의 증거 강도를 이에 맞춰 표시했다. 논문과 공개 카드의 크기·버전 차이를 숨기지 않았다.

이 조사에서 선택한 P0/P1 순서, 통합 라벨 매핑, fixture, 40/60 가족의 계획, 집합 정확성 규칙 및 채택 계약은 사용자 별도 승인 없이 설계한 연구 제안이다. 어떤 공개 데이터의 결과도 사내 실측이라고 주장하지 않는다.

## 8. 최종 대응표 — 이 관점이 우리 사례에 바꾸는 것

| ID | 우리 사례에서 바꿀 항목 | 권고의 직접 원천 URL |
|---|---|---|
| K104-D01 | 과학 인용 쌍 gold에 정확·왜곡·무관 사례를 넣고 원 QASA 가족을 같이 봉인 | https://aclanthology.org/2026.lrec-1.125/ ; https://huggingface.co/datasets/birdie0111/SciCiteVal |
| K104-D02 | 같은 주장에 구·신 근거를 대입하여 flip과 양쪽 정확도를 분리 평가 | https://aclanthology.org/2021.naacl-main.52/ ; https://github.com/TalSchuster/VitaminC |
| K104-D03 | 조건 및 멀리 떨어진 예외를 포함한 근거를 명시, 단일 규칙 문장만으로 승인하지 않음 | https://stanfordnlp.github.io/contract-nli/ ; https://aclanthology.org/2021.findings-emnlp.164/ |
| K104-D04 | 측정 조건 범위 불일치, 반대 결과 및 미주석 신규 근거를 독립 판단 | https://aclanthology.org/2022.findings-emnlp.347/ ; https://github.com/dwadden/scifact-open/blob/main/doc/data.md |
| K104-D05 | 표의 행·열·단위·문장 공동 근거 및 대안 충분 집합을 고정 | https://fever.ai/dataset/feverous.html ; https://doi.org/10.5281/zenodo.4911508 |
| K104-D06 | KO/EN 검색 qrel을 인용 지지 정답지와 분리 | https://aclanthology.org/2023.tacl-1.63/ ; https://github.com/project-miracl/miracl |
| K104-D07 | 보고서에서 답이 없는 질문과 실제 지지 문단을 별도 시험 | https://aclanthology.org/2021.naacl-main.365/ ; https://huggingface.co/datasets/allenai/qasper |
| K104-D08 | 분해 과정이 버린 오류 구간을 보조 검사, 단순 삼중항에 조건과 상태 보강 | https://github.com/ParticleMedia/RAGTruth ; https://aclanthology.org/2024.emnlp-main.395/ |
| K104-D09 | 생성 인용 지지의 독립 전문가 평가 방법 참고, 비상업 데이터·원천 접근 제한 준수 | https://doi.org/10.1038/s41467-025-58551-6 ; https://github.com/kevinwu23/SourceCheckup |
| K104-D10 | 봉인 시험은 verdict와 충분 근거 모두 요구, 정답 글 유입/시간 누출 차단 | https://fever.ai/2024/task.html ; https://aclanthology.org/anthology-files/pdf/fever/2024.fever-1.1.pdf |
| K104-D11 | 인용 완전성과 정확성, 반박·버전 위반 오통과를 분리하고 독립 인간 판정 및 κ, 가족별 paired 비교로 검증 | https://aclanthology.org/2023.findings-emnlp.467/ ; https://aclanthology.org/2023.emnlp-main.398/ ; https://doi.org/10.1177/001316446002000104 ; https://doi.org/10.1214/aos/1176344552 |
| K104-D12 | 공개 코드와 데이터의 권리를 분리하고 manifest에 원천별 접근 조건·해시 기록 | https://github.com/TalSchuster/VitaminC/blob/main/DATA_LICENSE ; https://huggingface.co/datasets/birdie0111/SciCiteVal ; https://www.nature.com/articles/s41467-025-58551-6 ; https://fever.ai/dataset/averitec.html |
