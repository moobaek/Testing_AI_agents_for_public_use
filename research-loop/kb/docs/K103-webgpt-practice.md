---
id: K103-webgpt-practice
question_id: K103
domain: knowledge-retrieval
source: webgpt-practice
title: 한 질문에 정답 문서가 여럿인 다국어 검색 평가
origin: research-loop/README.md — 질문 ID별 복수 결과와 영문 질문·한영 원문 검색
---
# K103 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# K103 현장 실무 보고서 — 한·영 연구 라이브러리의 검색 품질을 운영·감사·배포 가능한 평가 계약으로 만드는 방법

- 조사일: 2026-11-29 (한국 시간).
- 범위: 산업 및 공공기관의 평가 운영, 국제 표준, 검색 제품의 공개 문서, 벤더 연구와 공개 실무 데이터. Deep Research 미사용.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/K103/webgpt.md (master에서 GitHub 플러그인으로 읽음; blob 95cf057f0f0beb63d00e195d903e228240b7d2e0). 그 보고서의 MIRACL·NTCIR·HC4·SciFact·학술 지표·통계 설명을 반복하기보다는 실제 제품 및 운영 통제와의 차이를 보완한다. NTCIR 및 MIRACL은 한·영 적합성 판단을 위해 최소한으로 다시 참조한다.
- 표기: **확립** = 공개 표준의 범위 또는 공개 구현에서 확인한 정의; **실무** = 특정 기관/벤더가 공개한 운영 방법(업계 전체의 보급률을 의미하지 않음); **보고** = 원저자가 보고한 해당 연구의 수치; **한계/논쟁** = 불명확한 외삽 또는 상이한 정의; **제안** = 본 프로젝트에 맞춘 미승인 선택; **not found** = 이번 조사에서 요구하는 직접 근거를 확인하지 못함.
- 전제: 한·영은 모두 검색 대상이 될 수 있고, 사용자의 질의 언어와 문서 언어가 반드시 일치할 필요는 없다. 출처 원문에 대한 권한과 연구 라이브러리의 스냅샷을 보존할 수 있다고 가정한다. 실제 K103 평가용 qrels, 두 독립 심사자의 원판정, 운영 클릭 로그 및 실측 검색 실행 결과는 제공되지 않았다. 아래 실제 계산은 인공 시험 자료를 대상으로 한 점검이며 실서비스 성능이 아니다.

## 0. 결론 — 검색 시스템을 구매하거나 모델을 바꾸기 전에 판정 장부를 운영하라

**권고: 독립적인 검색 정답집을 제품 밖에서 보유하고, 두 단계 검색(다언어 후보 회수 → 조건·버전·중복을 고려한 순위/표시)을 동일 스냅샷에서 평가한다. 최종 배포는 언어별 검색 점수뿐 아니라 원출처·시점·주장 상태의 무결성과 사람이 확인한 실제 업무 수행 결과를 함께 판정한다.**

이 관점이 선행 보고서에 추가하는 핵심 사항:

1. ISO/IEC의 품질·테스트 체계, ISO의 기록관리와 용어집 표준, NIST의 독립 검증 지침을 **평가 책임과 버전 관리**로 연결한다. 단, 이 표준들은 K103용 nDCG 합격값이나 한·영 평가집 규모를 정하지 않는다. https://www.iso.org/standard/82570.html ; https://www.iso.org/standard/84127.html ; https://committee.iso.org/standard/62542.html ; https://www.iso.org/standard/53657.html ; https://airc.nist.gov/airmf-resources/playbook/measure/
2. Elasticsearch는 수동 질의–문서 평점에 근거한 평가 및 미판정 결과의 반환 기능을 실제 API로 제공한다. Azure Foundry는 검색 정답집 기반 평가와 생성 응답의 근거성 평가를 별개로 제공한다. https://www.elastic.co/docs/api/doc/elasticsearch/operation/operation-rank-eval ; https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators
3. **가장 중요한 벤더 기본값 충돌:** Databricks AI Search의 공개 평가 문서는 질의와 다른 언어의 문서를 비관련으로 처리하는 사례를 명시한다. 그 문서가 정확한 답을 포함하더라도 그러하다. 같은 언어 검색의 제품 정책은 될 수 있으나 한·영 교차언어가 목적인 K103의 정답 정의와는 정면으로 충돌한다. 이 기본 자동판정을 수정하거나 별도 평가기를 써야 한다. https://docs.databricks.com/aws/en/ai-search/retrieval-quality-eval
4. 실제 산업 다국어 검색의 공개 판정집인 Amazon ESCI는 영어·스페인어·일본어의 질의당 여러 제품에 사람이 관련성 범주를 부여한 자료를 제공한다. 다른 언어의 동일 정보 요구나 한국어 기술 보고서에 대한 직접 검증은 아니나, 질의–다중 후보 평가 장부를 만들 수 있다는 강한 운영 사례다. https://www.amazon.science/code-and-datasets/shopping-queries-dataset-a-large-scale-esci-benchmark-for-improving-product-search ; https://github.com/amazon-science/esci-data

단일 정답 보고서 ID, 검색 모델의 자체 점수, 클릭 수, 보고서 개수 중 어느 하나도 독립적으로 검증한 증거 회수율의 대체값으로 채택하지 않는다. 이는 본 프로젝트의 제안이며 아래에서 운영 계약으로 구체화한다.

## 1. (a) 현장 운영에서 측정할 대상과 시점

### 1.1 관련 표준과 실제 적용 범위

| 기관·규격(발행연도) | 공개 범위에서 확인한 사항 | K103 적용 제안 / 하지 말아야 할 해석 | 원출처 |
|---|---|---|---|
| ISO/IEC 25059:2023, SQuaRE AI quality model | AI 시스템 품질 특성에 대한 공통 용어와 평가 틀 | 검색 정확성, 견고성, 사용 맥락별 품질 요구 분리. 검색 Recall 최저값을 규정한 표준은 아님 | https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso-iec%3A25059%3Aed-1%3Av1%3Aen |
| ISO/IEC TS 25058:2024 | AI 품질 모델을 이용한 품질 평가 지침 | 요구사항→측정→평가 기록. K103 전용 점수표로 오인 금지 | https://www.iso.org/standard/82570.html |
| ISO/IEC TS 42119-2:2025 | ISO/IEC/IEEE 29119 계열의 AI 테스트 적용 및 위험 기반 테스트 지침 | 미래 정보 누출, 잘못된 규칙 채택 등 위험별 테스트 케이스와 재시험 | https://www.iso.org/standard/84127.html |
| ISO/IEC 5259-2:2024, 5259 계열 | ML·분석 데이터 품질 모델 및 측정; 품질 관리와 거버넌스의 별도 부분 | 정답집의 출처 누락, 버전 누락, 평가자 판정 공백, 그룹 분할 누출을 자체 품질 변수로 삼음 | https://www.iso.org/standard/81860.html?browse=tc ; https://www.iso.org/publication/PUB200525.html |
| ISO/IEC 42001:2023; ISO/IEC 23894:2023 | AI 관리체계 표준 및 AI 위험관리 지침 | 누가 정답집을 승인하고 누가 배포 결정을 내리는지 구분. 제품 인증을 이 보고서로 주장하지 않음 | https://www.iso.org/standard/42001 ; https://www.iso.org/standard/77304.html |
| ISO 15489-1:2016 | 기록의 생성·포착·관리, 메타데이터 및 책임과 통제 | 결정 revision, 원문 위치, 검색 스냅샷과 판정 기록을 변경 이력과 함께 관리 | https://committee.iso.org/standard/62542.html |
| ISO 704:2022 | 개념, 대상, 정의, 명칭 사이의 관계 및 용어 작업 원리 | 명칭 변경과 개념 변경을 구분. 과거 명칭으로 들어온 질문의 정답도 유지 | https://www.iso.org/standard/79077.html |
| ISO 25964-1:2011 | 단일·다국어 검색용 시소러스의 개발·유지 및 교환 모델 | 현행·과거·한·영 별칭 사전을 검색 인덱스와 별도로 버전 관리 | https://www.iso.org/standard/53657.html ; https://www.niso.org/schemas/iso25964 |
| NIST AI RMF 1.0, 2023; Playbook Measure 1.3, 2.5 | 개발 최전선에 속하지 않았던 내부 전문가 또는 독립 평가자 참여, 유효성·전이 한계 기록 | 검색팀과 판정자를 분리하고 적용 범위 밖 테스트와 배포 전후 평가를 별도 관리 | https://airc.nist.gov/airmf-resources/playbook/measure/ |
| Autio, Schwartz, Dunietz, Jain, Stanley, Tabassi, Hall, Roberts (2024), NIST AI 600-1, Generative AI Profile | AI RMF의 생성 AI 적용을 위한 자발적 위험관리 보완 자료 | 검색 오류가 생성 답변이나 시뮬레이션 의사결정으로 전파되는 위험을 별도 계측 | https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence ; https://doi.org/10.6028/NIST.AI.600-1 |

판본 주의: 조사 시점 ISO 공개 페이지에는 ISO 25964-1 제2판이 출판 진행 중, ISO/IEC 25059 제2판이 FDIS 단계로 표시되어 있다. 따라서 발행 완료가 확인되지 않은 문서를 이미 시행된 새 표준으로 취급하지 않는다. https://www.iso.org/standard/86713.html ; https://www.iso.org/standard/88234.html . ISO 15489-1 제3판 역시 개발 중이다. https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/09/57/95702.html

**근거 한계:** ISO 표준 전문을 구입해 조항별 적합성 심사를 수행한 것이 아니라 공개 초록·미리보기·위원회 설명을 확인하였다. SEMI·VDA·VDI·ASTM·SAE에서 한·영 복수 보고서 검색의 graded qrels, 중복 처리 또는 Recall/nDCG 합격값을 직접 규정하는 문서: not found. 제조 설비 검증 규격을 정보검색 성능의 근거로 억지로 연결하지 않는다.

### 1.2 운영 업무의 단위: 검색 히트와 근거 카드와 결정은 다르다

Elastic의 수동 평가 절차는 대상 인덱스, 대표 질의, 질의마다 부여한 문서 관련성 평점을 요구한다(실무). https://www.elastic.co/docs/reference/elasticsearch/rest-apis/search-rank-eval . Azure의 RAG 평가에서는 검색 단계와 생성 응답 단계가 구별된다(실무). https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators .

이에 따라 다음의 운영 객체를 정한다(제안). 기존 보고서의 논리적 데이터 모델을 대체하지 않고 물리 운영 필드를 보강한다.

| 관측 단위 | 입력·판정 정보 | 산출량·단위 | 책임자(제안) |
|---|---|---|---|
| 검색 요청 사건 | qid, 원문, 언어, 사용자 의도, 기준시점 t, 권한, snapshot ID, intent/family ID | 질의당 상위 k개 반환 슬롯 및 순위 | 검색 운영자 |
| 질의–보고서 revision | doc@rev, source URL, 언어, 원출처 구간, 조건, 평가자 ID | 0–3 등급 또는 U | 독립 한·영 심사자 |
| 질의–내용군 | 번역·동일 내용 복제 판정, 내용군 ID, 대표 문서 | 중복 슬롯 수 및 관련 내용군 회수 비율 | 자료 관리 및 독립 심사 |
| 주장–근거 구간 | claim@rev, source@rev/locator, 비교 대상, 단위·분모·조건, 입수시각 | 지지·반박·조건부·부족·비관련·U | 해당 도메인 전문가 |
| 업무 사건 | 사람이 실제 근거를 열고 조건 및 결정 상태를 확인 | 완료 여부, 걸린 시간(초), 잘못된 근거 선택 횟수 | 검색 이용자/검증 담당 |
| 배포 판단 | 동결 qrels, run ID, 설정 hash, 판정 계약, 회귀 테스트 | 승인/기각/보류와 서명 | 모델 튜닝과 분리된 승인자 |

시점 원칙(제안; 기록 관리의 근거 https://committee.iso.org/standard/62542.html): C_t를 당시 입수되고 권한이 있었던 모든 문서 revision의 집합, G_t를 그때 접근 가능했던 결정 그래프, V_t를 당시 용어집, θ_t를 당시 모델 및 분석기 설정으로 정의한다.

$$
I_t=(C_t,G_t,V_t,\theta_t),\qquad
L_A(q,t)=A(q;I_t).
$$

A는 검색 정책, L은 순서 있는 결과 목록, t는 ISO 8601 시각으로 기록한다. 실제 적용 기간과 기록의 입수 시각은 별개다. 역사 질의는 당시의 옛 결정을 검색할 수 있어야 하며, 현행 규칙 질의에 폐기 버전을 현행처럼 제시하는 것은 오류다. 비교 대상 시스템은 동일 I_t를 이용하고 정답 및 판정자의 사유, 나중에 확인된 별칭을 입력받지 않는다.

운영 로그에 질의 언어와 문서 언어를 별개로 적는다. ko→ko, ko→en, en→en, en→ko의 네 경로와 mixed-index 결과를 집계한다. 같은 언어로 보기 편한 자료를 제공하는 UI 기능과 교차언어 근거의 관련성은 분리한다. 직접 참고할 제품 사례: https://learn.microsoft.com/rest/api/searchservice/language-support ; https://docs.databricks.com/aws/en/ai-search/retrieval-quality-eval .

### 1.3 무엇을 실제로 검증할 것인가 — 검색 성공과 업무 성공을 구별

아래는 K103 설계안이다. NIST Playbook의 construct validity 및 사용 맥락별 유효성 평가, 독립 검증을 실제 계약으로 옮긴다. https://airc.nist.gov/airmf-resources/playbook/measure/

- 업무 티켓을 '명칭 찾기', '조건/예외 확인', '실측 수치 및 분모 확인', '미해결·반박 근거 찾기', '결정 변경 이력 확인'으로 분류한다.
- 사용자가 질문한 언어로 정리된 답이 편리해도 원 근거가 다른 언어면 찾을 수 있어야 한다. 원문을 지우지 말고 번역을 표시용으로 붙인다.
- 보고서 요약을 인용해도 되나 실측을 단정할 때는 출처의 실제 측정 내용과 비교군을 열어 확인할 수 있어야 한다. 동일 논문·실험을 세 번 재인용한 것은 독립 실험 세 번이 아니다.
- 과거 명칭이 여러 개념을 가리키는 경우 서로 다른 개념 ID 및 적용 기간을 둔다. 동음 약어를 하나로 합치면 실패하는 음성 예시를 둔다.
- 지지 증거와 반박 증거를 모두 검색하는 것은 성공일 수 있으나, 그 둘이 존재한다고 미해결 상태를 채택으로 바꾸어서는 안 된다.

현장 사용성 보조지표(제안):

$$
TaskSuccess=\frac{\sum_{j=1}^{N}1(\text{업무 }j\text{의 독립 검토 통과})}{N},\qquad
TimeToEvidence_j=t_{verified,j}-t_{query,j}.
$$

N은 실제 또는 블라인드 모의 업무 사건 수, 시간 단위는 초. 제한 시간 내 미완료는 완료 사례의 시간 평균에서 단순 삭제하지 말고 미완료율을 별도 제시한다. 잘못된 근거 제시를 완료로 세지 않는다. 업무시간 목표, K103 사용자의 실제 평균 및 분포는 not found.

## 2. (b) 벤더 제품에서 구현 가능한 평가와 중복·누출 제어

### 2.1 관련성의 공통 계약을 제품 점수에 종속시키지 않는다

| K103 등급(제안) | 사람 판정의 기준 | 독립 주장 판정과의 관계 |
|---:|---|---|
| 3 | 해당 요구를 직접 해결하며 필요한 조건 및 버전을 식별 가능 | 지지 또는 반박 어느 쪽도 가능 |
| 2 | 필수 부분, 비교군, 반례 또는 정확한 근거 일부 | 결론 확정 여부와 별개 |
| 1 | 유용한 배경 또는 명칭 단서만 제공 | 근거로 충분하지 않음 |
| 0 | 의도 또는 적용 범위 불일치 | 같은 키워드라도 비관련 |
| U | 아직 판정 안 함 | 0과 다른 상태 |

등급값은 자체 제안이다. Elastic은 사용자 정의 정수 평점을 허용한다(실무). https://www.elastic.co/docs/reference/elasticsearch/rest-apis/search-rank-eval . Databricks는 0–3 네 등급의 LLM 자동평가를 제공한다(실무). **그러나 다른 문서 언어를 0으로 처리하는 예시가 있으므로 이 점을 K103 qrels 규칙으로 받아들이면 안 된다.** https://docs.databricks.com/aws/en/ai-search/retrieval-quality-eval . Azure AI Search의 semantic rerankerScore 0–4는 모델이 산출한 검색 점수이지 사람의 독립 정답 라벨이 아니다. https://learn.microsoft.com/en-us/azure/search/semantic-search-overview . 점수 범위가 같더라도 판정 주체와 의미가 다르다.

실무 판정 운영안:

- 검색 결과와 평가자 화면을 분리한다. 대표 업무를 작성한 뒤 검색 후보를 모으고, 다른 검색 시스템의 결과라는 정보를 숨겨 순서를 섞는다.
- 사람 2인이 독립적으로 두 종류의 pair를 판정하고 불일치는 중재한다. 원판정, 이유, 최종 판정, 심사 시각을 함께 보존한다. 2인은 자체 선택이며 ISO 의무 인원이라는 근거는 not found.
- 평가자는 원문 언어를 이해하고 측정·기술 내용을 검토할 수 있어야 한다. 필요하면 검증된 번역본을 사용하되 번역본 여부를 기록한다. 같은 번역기/LLM의 자동 판정 두 번은 사람 두 명의 독립 판정이 아니다.
- 최종 qrels에 U를 0으로 변환해 저장하지 않는다. 표준 평가 계산에서 미판정 처리 방식은 별도 선언한다.
- 클릭/열람/좋아요/정답 채택은 별도 이벤트다. Elastic LTR 문서에는 행동 데이터 또는 사람·기계 생성 judgment list의 활용이 소개되나 이는 독립 정답과 동일하지 않다. https://www.elastic.co/docs/solutions/search/ranking/learning-to-rank-ltr
- 중재 전 등급 혼동행렬 및 원시 일치율을 언어와 질의 유형별로 기록한다. 두 판정자 공통 N쌍, 일치 n쌍이면 Agreement=n/N. N=0이면 N/A. 필요하면 기존 보고서에 정의된 가중 카파를 적용한다. 확정된 합격값 not found. NIST 독립 검증 운영 근거: https://airc.nist.gov/airmf-resources/playbook/measure/ .

### 2.2 핵심 산식 및 벤더 구현에서 생기는 차이

질의 q, 판정집 J_q, 실제 상위 k 슬롯의 문서 ID 집합 S_q(k), 등급 r(q,d), 임계값 τ를 사용한다. R_q(τ)={d∈J_q:r(q,d)≥τ}는 **모든 판정 관련 문서**의 집합이다. k는 문서 슬롯 수, τ는 무차원 관련성 등급이다. 다음은 표준 지표의 명시적 계약이다. NIST 구현 https://raw.githubusercontent.com/usnistgov/trec_eval/main/m_recall.c ; https://raw.githubusercontent.com/usnistgov/trec_eval/main/m_ndcg_cut.c ; Elastic 설명 https://www.elastic.co/docs/reference/elasticsearch/rest-apis/search-rank-eval .

$$
Recall_\tau@k(q)=\frac{|S_q(k)\cap R_q(\tau)|}{|R_q(\tau)|},
\qquad Precision_\tau@k(q)=\frac{|S_q(k)\cap R_q(\tau)|}{k}.
$$

$$
DCG_g@k(q)=\sum_{i=1}^{k}\frac{g(r(q,d_i))}{\log_2(i+1)},\qquad
nDCG_g@k(q)=\frac{DCG_g@k(q)}{IDCG_g@k(q)}.
$$

IDCG는 같은 qrels 및 같은 k에서 등급별 gain 내림차순으로 배치한 이상값. 본 보고서의 공통 주 계산기는 선행 보고서와 일치하는 g(r)=r (linear)을 사용한다. Databricks 문서의 운영 주 지표는 g(r)=2^r-1 (exponential)이다. https://docs.databricks.com/aws/en/ai-search/retrieval-quality-eval . 두 계산을 같은 이름으로 섞어 비교하지 않는다. Recall과 nDCG는 0–1 무차원 비율, DCG는 gain 점수 합이다. τ=2와 k=10/20은 프로젝트 초기 제안값이며 표준 합격선이 아니다. 관련 문서 분모 또는 IDCG가 0인 질의는 별도 N/A/answerability 집계한다. 미판정은 평가 시 gain 0을 부여하더라도 별도 공백으로 남긴다.

$$
Holes@k=k-|S_q(k)\cap J_q|,\qquad
Judged@k=\frac{|S_q(k)\cap J_q|}{k}.
$$

여기서 정확히 k개의 서로 다른 문서가 반환된 경우 Holes는 미판정 문서 수(개)다. k개 미만 반환 시 실제 미판정 문서 수는 |S_q(k)\setminus J_q|, 빈 슬롯은 k-|S_q(k)|로 따로 보고한다. Azure의 Holes 개념을 참조한 자체 계약이다. https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators .

**벤더 DCG 수치에서 확인한 혼용 위험.** Databricks 문서는 exponential gain 기준의 이론 최대 DCG@10 31.80을 제시한다. 그런데 같은 페이지의 예시 [3,2,0,0,0]의 4.26 및 [3,3,3,2,2]의 8.02는 linear gain으로 계산되는 값이다(본 보고서의 산술 대조). 공식 문서의 사례 수치라도 식과 단위의 일치를 확인해야 한다. 각각 다른 이상 분모를 갖는 목록의 nDCG는 둘 다 1일 수 있으나, 같은 질의·고정 qrels·같은 k에서 이상 분모를 바꾸면 안 된다. https://docs.databricks.com/aws/en/ai-search/retrieval-quality-eval . 문서 내 설명 불일치가 실제 서비스 코드에도 존재하는지는 not found. 실제 API 결과를 fixture로 검증할 필요가 있다.

### 2.3 제품별 구현 비교

| 제품 또는 도구 | 공개 문서상 기능·기본값(실무) | 프로젝트 적용과 주의 | 원출처 |
|---|---|---|---|
| Elasticsearch Rank Evaluation | _rank_eval에 질의·문서 평점·metric 입력, 질의별 점수·소요 ms·미평가 문서 반환. Recall 기본 k=10, relevance threshold=1; DCG normalize 기본 false | τ=2, k=10/20, normalize=true 명시. 두 지표 별도 요청. 사용자 평점과 검색 점수 분리, unrated_docs를 판정 작업함으로 | https://www.elastic.co/docs/api/doc/elasticsearch/operation/operation-rank-eval |
| Elastic LTR | judgment list의 평점으로 학습. 행동 데이터를 사용할 수 있음 | train qrels와 승인용 test qrels 별도 접근 권한; 클릭 자동 라벨은 후보일 뿐 | https://www.elastic.co/docs/solutions/search/ranking/learning-to-rank-ltr |
| Elastic collapse | 지정한 키별 최고 순위 결과 하나를 표시, inner_hits로 그룹 내부 문서 확장. total hits는 원 문서 수이고 그룹 수가 아님 | 내용군 ID로 UI 중복 감소. 같은 질문의 모든 보고서를 collapse하지 않음. 실제 반환 슬롯과 별도 원시 순위를 모두 기록 | https://www.elastic.co/docs/reference/elasticsearch/rest-apis/collapse-search-results |
| Elastic Nori | 한국어 형태소, 사용자 명사 사전, 복합어 분해 discard(기본), none, mixed | 과거 용어·전문 약어의 분해 회귀 시험, 사전 버전 동결, exact ID 필드 유지 | https://www.elastic.co/docs/reference/elasticsearch/plugins/analysis-nori-tokenizer |
| Azure AI Search | ko.microsoft, ko.lucene, en.microsoft, en.lucene 분석기; 언어별 필드 설정 가능 | 필드별 분석기 및 교차언어 의미 검색의 차이를 별도 비교 | https://learn.microsoft.com/rest/api/searchservice/language-support |
| Azure semantic ranker | BM25/RRF 후보 중 최대 상위 50개 재순위화; 문서별 요약 입력 최대 2,000토큰, 순위기용 요약 문자열 최대 2,048토큰(문서 설명, 2024-11 변경 사항 포함) | 긴 연구보고서의 끝에 붙은 반례·조건이 잘리지 않는지 확인. 재순위기는 후보에 없는 자료를 새로 회수하는 장치가 아님 | https://learn.microsoft.com/en-us/azure/search/semantic-search-overview |
| Microsoft Foundry document_retrieval evaluator | 사람 판정과 검색 결과를 별도 필드로 입력하여 Fidelity, NDCG, XDCG, Max Relevance, Holes 산출. 생성 답변 Groundedness는 별도 | 독립 qrels 기반 오프라인 검사와 claim-evidence 검사를 분리. 벤더 pass/fail의 기본 임계값을 자체 승인 계약으로 자동 채택 금지 | https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators |
| Databricks AI Search retrieval quality evaluation (2026-06 공개 문서, beta) | 생성 질의로 ANN/hybrid/full-text 각각 재순위화 유무 비교, 4단계 LLM 평점과 CI, 결과 보존 | 진단용으로 유용. 언어 불일치 0 규칙·LLM 판정 편향·질의 자동생성 편향 때문에 독립 한·영 승인에는 별도 사람 정답집 필요 | https://docs.databricks.com/aws/en/ai-search/retrieval-quality-eval |

Azure RRF 구현 설명의 식도 현업 파라미터와 평가 지표의 k 혼동을 예방하는 예이다.

$$
RRF(d)=\sum_{j:d\in L_j}\frac{1}{c+\mathrm{rank}_j(d)}.
$$

L_j는 j번째 후보 목록, rank_j는 1부터 시작하는 문서 순위(슬롯), c는 무차원 순위 완화 상수. Azure 공개 문서는 c≈60을 예시로 제시하며 이 상수와 벡터 검색 이웃 수 k는 다른 파라미터라고 설명한다. https://learn.microsoft.com/en-us/azure/search/hybrid-search-ranking . c=60이 K103 최적값이거나 관련성 등급이라는 근거는 not found.

### 2.4 중복: 검색 UI의 그룹 접기와 평가의 중복 제거를 구분

Elastic에서 collapse key는 단일값 keyword 또는 numeric 필드와 doc_values를 요구한다. inner_hits로 그룹 확장을 지원하며, 그룹 수가 hits.total에 직접 나오지 않고 추가 그룹 검색은 지연을 늘릴 수 있다. rescore와 함께 쓸 때 동일 키를 동일 shard에 routing하도록 안내한다. https://www.elastic.co/docs/reference/elasticsearch/rest-apis/collapse-search-results .

따라서 (제안) 다음 ID를 물리 저장소에 분리한다.

| 키 | 의미 | 사용 위치 |
|---|---|---|
| report_id@revision | 보고서 버전 | 개별 문서 qrels |
| equivalent_content_id | 거의 같은 내용·번역·복제본 | UI collapse, 중복 슬롯 평가 |
| primary_source_id@revision | 원 논문·규격·실측 원본 | 근거 원장 |
| independent_evidence_id | 독립 실험/관측/논거의 판정 단위 | 독립 근거 회수율 |
| topic_family_id | 동일 문제의 변형·번역·결정 계보 | train/dev/test, CI |

내용군과 원출처 그룹은 서로 다르다. 한 보고서가 서로 다른 원출처를 여럿 인용할 수 있고 한 원출처라도 개별 실험이 다를 수 있다. 같은 질문에 대한 상반된 결론과 독립 실측은 collapse하지 않는다. 자동 군집이 이 판단을 정확히 수행하는 최적 threshold는 not found. 첫 운영에서는 명시 provenance와 사람이 확인한 군집을 사용한다.

내용군 h(d) 및 qrels에서의 군집 최고 등급 r_h(q)=max_{d:h(d)=h} r(q,d)를 정의한다. 단, 군집 등급은 해당 qrels의 검색 가능 버전만 대상으로 한다. 실제 반환 문서 r(q,d_i)는 대표가 부족한 정보만 담았을 가능성을 보존하기 위해 그대로 사용한다.

$$
GroupRecall_\tau@k(q)=\frac{|\{h(d):d\in S_q(k),r(q,d)\ge\tau\}|}{|\{h:r_h(q)\ge\tau\}|}.
$$

$$
GroupDCG_g@k=\sum_{i=1}^k\frac{g(r(q,d_i))\,1[h(d_i)\notin\{h(d_1),\ldots,h(d_{i-1})\}]}{\log_2(i+1)},\qquad
GroupnDCG_g@k=\frac{GroupDCG_g@k}{GroupIDCG_g@k}.
$$

GroupIDCG는 관련 군집별 최고 등급을 하나씩 이상 순서에 배치한 값이다. 0 분모는 N/A. 이 지표는 K103 제안이며 Elastic의 collapse 자체가 이 계산을 수행한다는 의미가 아니다. 중복 대표만 첫 순위에서 점수를 얻으며 나중에 더 정확한 같은 군의 문서가 있어도 해당 슬롯은 중복이다. 이는 보수적 선택으로, 더 좋은 대표 선택 여부는 별도 분석한다.

보고서의 복수 출처 연결을 별도로 평가한다. E_q는 독립 심사자가 확정한 관련 근거 ID 집합, E(L) 는 상위 k의 실제로 접근 가능한 관련 근거 구간 ID들의 합집합이다. 문서가 출처 URL만 포함하고 핵심 근거 구간을 확인할 수 없다면 해당 근거는 회수 성공으로 세지 않는다.

$$
EvidenceRecall@k=\frac{|E(L_A^k)\cap E_q|}{|E_q|},\qquad
DuplicateSlots@k=|S_q(k)|-|\{h(d):d\in S_q(k)\}|.
$$

근거 수와 슬롯 수는 개, 비율은 무차원. 내용군 Recall과 EvidenceRecall을 같다고 간주하지 않는다. 이 구분은 벤더의 그룹 접기 기능과 Foundry의 문서 검색 평가 및 독립 근거 판단의 간극을 메우는 프로젝트 제안이다. https://www.elastic.co/docs/reference/elasticsearch/rest-apis/collapse-search-results ; https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators .

### 2.5 주장–근거 pair의 별도 장부

제품의 문서 relevance와 생성 응답 Groundedness 분리 사례는 독립적인 claim-evidence 평가를 운영할 실무 근거다. 그러나 제품이 제공하는 Groundedness 자동 평가만으로 조건, 측정 단위 및 현재 채택 여부가 확인되는 것은 아니다. https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators .

각 claim–evidence 행에 (c@rev,e@rev,stance,condition,unit,denominator,source_url,locator,assessor_id) 보존. stance는 supports/refutes/conditional/insufficient/irrelevant/U, conditional에는 어떤 조건에서 어떤 방향인지 적는다. 원문이 지지하더라도 다른 설비·시나리오에 외삽하는 것은 별도 판정이다. 독립 확인자에게 URL, 필요한 원문 구간, 버전 정보 및 명제를 제시하고 검색기/생성기의 결론을 가린다.

$$
VerifiedPairPrecision=\frac{\#(\text{제시된 근거 pair 중 사람에게 적절하다고 확인된 pair})}{\#(\text{사람이 판정한 제시 pair})},
\quad PairCoverage=\frac{\#(\text{사람이 판정한 제시 pair})}{\#(\text{제시 pair 전체})}.
$$

제시한 pair가 없으면 N/A 및 미제시 건수 별도 기록. 적절함은 stance 방향뿐 아니라 근거가 해당 명제·조건·시점·단위·분모를 뒷받침하는지를 확인하는 것. 조건부/반박이 답의 핵심인 질문에서 무조건 supports를 정답으로 두지 않는다. 결론이 보류되어야 하는 질문의 경우 상태가 unresolved로 남았는지도 기록한다. K103용 pair precision 및 coverage 실제값, 공식 산업 합격선: not found. NIST의 측정 가능 범위와 제한 기록 권고: https://airc.nist.gov/airmf-resources/playbook/measure/ .

### 2.6 topic-family 누출을 코드에서 차단

Scikit-learn GroupKFold는 같은 그룹을 서로 다른 fold의 학습 및 평가에 나누지 않는 구현을 제공한다(실무; 기본 5 folds, 그룹 수는 fold 수 이상). https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupKFold.html . 다만 시간 순서를 동시에 보장하지는 않는다. 시간·주제 누출을 막는 것은 운영 설계자의 역할이다.

- train/dev/test 질의 family가 교차하지 않는지 assert한다. 번역·패러프레이즈·동일 원질의·조건만 바꾼 변형·직계 결정의 검증 질문을 동일 family로 묶는다.
- 개발용 학습 자료가 검색 corpus와 별개라는 점을 명시한다. held-out 질문의 정답 문서를 검색 인덱스에서 없애면 정상 검색 평가가 아니라 별도 문서 부재 시험이 된다.
- 운영 인덱스에서 허용된 사전과 지식 그래프는 접근 가능하되 test qrels를 보고 튜닝한 alias, 임베딩, 유사도 임계값, reranker를 금지한다.
- 시점 t의 인덱스·용어집·그래프·ACL snapshot hash를 남기고 t 이후 자료 유입을 검사한다. 주제 family 및 시간 cutoff의 결합 조건을 만족하지 못하는 행은 별도 검토한다.
- 새로운 배포마다 같은 frozen panel 및 새로 수집한 post-cutoff panel을 별개로 평가한다. frozen panel만 반복 튜닝하면 그 자체로 dev가 된다.

실제 K103 누출률과 family 자동 분류 정확도, 그룹 수 최적값: not found. 위는 scikit-learn의 그룹 분할과 NIST의 유효성/독립 테스트 지침을 결합한 자체 운영 계약이다. https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupKFold.html ; https://airc.nist.gov/airmf-resources/playbook/measure/

## 3. (c) 현장에서 공개한 수치와 적용 가능 범위

### 3.1 Amazon 실제 검색 판정집: 판정 깊이는 문서 개수와 다르다

Reddy, Màrquez, Valero, Rao, Zaragoza, Bandyopadhyay, Biswas, Xing, Subbian (2022), Shopping Queries Dataset, arXiv:2206.06588, KDD Cup 2022용 공개 과제. https://arxiv.org/abs/2206.06588 ; https://www.amazon.science/code-and-datasets/shopping-queries-dataset-a-large-scale-esci-benchmark-for-improving-product-search ; https://github.com/amazon-science/esci-data .

공개 배포처의 Task 1(reduced, 순위화) 표를 전사한 값:

| locale(언어) | 전체 질의 수 | 전체 query–product 판정 쌍 수 | 평균 판정 쌍/질의 | test 질의 수 | test 판정 쌍 수 |
|---|---:|---:|---:|---:|---:|
| US(영어) | 29,844 | 601,354 | 20.15 | 8,956 | 181,701 |
| ES(스페인어) | 8,049 | 218,774 | 27.18 | 2,417 | 65,883 |
| JP(일본어) | 10,407 | 297,883 | 28.62 | 3,123 | 88,789 |
| 전체 | 48,300 | 1,118,011 | 23.15 | 14,496 | 336,373 |

출처(표 1 및 공개 파일 설명): https://github.com/amazon-science/esci-data#dataset . 실제 질의당 후보는 최대 40개라는 배포 설명이다. https://www.amazon.science/code-and-datasets/shopping-queries-dataset-a-large-scale-esci-benchmark-for-improving-product-search . 평균 판정 깊이 D=J/Q, J는 판정된 질의–제품 쌍의 수, Q는 질의 수. 예컨대 전체 1,118,011/48,300≈23.15쌍/질의. 심사자 수나 독립 출처 수가 아니다. 20.15–28.62쌍/질의의 locale 차이는 판정 깊이가 언어 간 다를 수 있음을 보여 주는 해당 데이터의 관측이며 K103 목표 범위가 아니다.

ESCI의 큰 버전은 130,652 질의이며 README의 설명 문장에는 2,621,738 판정, 바로 아래 표에는 2,621,288 판정으로 기재되어 450쌍 차이가 있다. 본 보고서는 작은 버전만 실험 대상으로 권고하고 큰 버전의 정확한 행 수는 다운로드 후 검증하기 전까지 not found로 표시한다. https://github.com/amazon-science/esci-data#dataset . 이는 학술 자료에서뿐 아니라 벤더 배포 문서에서도 denominator를 원 데이터와 대조해야 하는 실례다.

공개 README의 Task 1 기준 점수 nDCG=0.83(전체 공개 테스트 요약). locale별 학습 모델은 US에 MS MARCO cross-encoder, ES/JP에 multilingual MPNet을 사용했다고 명시한다. 평가 구현은 Terrier 5.5를 참조한다. https://github.com/amazon-science/esci-data#baselines . 이 점수의 동일 조건 한국어 기술 문헌 전이, 해당 README 요약의 언어별 CI와 k: not found. e-commerce에서 Complement와 Substitute를 구별하는 분류는 조건부 기술 증거의 grade와 동일하지 않다. 자신의 relevance gain 규칙을 명시한 경우에만 새 계산값을 비교한다.

### 3.2 Spotify의 운영 사용자 정보 기반 평가 사례

Vardasbi, Penha, Palumbo, Hauff, Bouchard, Lalmas (2026), SIGIR, As It Was: Aligning LLM Search Evaluation with Historical User Preferences. Spotify 공식 연구 발표(2026-07-27): https://research.atspotify.com/publications/aligning-llm-search-evaluation-historical-user-preferences .

| 공개 연구 발표의 관측 | 값 및 분모/조건 | K103의 해석 |
|---|---|---|
| 음악 검색 평가 결과 페이지 | 6,000개 재구성 SERP | 사용자 행동을 이용한 실무 규모의 사례 |
| 행동 기반 정보를 LLM 판정에 추가 | 전체 Spearman 순위 상관 약 +5%; 불일치 사례에서 상대 +91% | 절대 score/정확도/Recall 증가로 읽지 않음 |
| 사람 판정 다국어 집합 | 5개 언어에서 사람 관련성 판정과의 상관 +15% 보고 | 그 언어들이 K103 ko/en을 포함하는지, 언어별 표본과 CI는 공식 발표에서 확인하지 못함 |
| live A/B 비교 | 관측 승자와 정렬 개선을 보고, 절대 정렬 수준은 여전히 중간 정도라고 명시 | 클릭 기반 사용자 선호가 과학적 명제의 참/거짓은 아님 |

수치 출처는 위 Spotify 공식 초록이며 원시 로그와 세부 표는 본 조사에서 확인하지 못했다. Spearman은 순위 상관으로, 동순위가 없다면 ρ=1−6Σ_i d_i²/[n(n²−1)] (d_i는 두 순위 차이, n은 짝지은 항목 수, 무차원; 동순위에는 평균순위의 Pearson 상관을 사용). 공식 발표가 표시한 개선율은 발표 표현을 유지했으며 정확한 기저 상관, 다국어 절대 분모와 신뢰구간은 not found. 따라서 이 결과를 K103의 정확도 +5% 또는 +15 percentage points로 옮기면 안 된다. 제안: 열람 후 업무 완료/정정 로그로 질의 표집을 개선하되 독립 심사의 대체에는 쓰지 않는다.

### 3.3 제품 기본값·기술 제약의 숫자

| 실제 문서 수치(조건) | 단위/분모 | 권고 |
|---|---|---|
| Elastic Recall k=10 및 관련 평점 threshold=1 기본; DCG normalize=false 기본 | 결과 슬롯·등급·boolean | 명시 override; 서로 다른 평가기의 값 비교 전 fixture 검산. https://www.elastic.co/docs/api/doc/elasticsearch/operation/operation-rank-eval |
| Azure semantic reranker 상위 50개 후보 | 쿼리당 후보 문서 슬롯 | 최종 10개 정답의 손실이 첫 후보 단계인지 재순위화인지 분해. https://learn.microsoft.com/en-us/azure/search/semantic-search-overview |
| Azure semantic 입력 최대 2,000토큰, title/keywords 각각 128토큰, 나머지 content; 순위기용 summary 2,048토큰 | 문서/요약 토큰 수; 한국어 글자 수와 동일 아님 | 실측 표·반례·조건이 끝에 있는 긴 보고서의 구간별 실험. https://learn.microsoft.com/en-us/azure/search/semantic-search-overview |
| Azure semantic model 점수 0–4 | 모델 산출 무차원 score | 인간 qrels 0–3과 직접 등치 금지. https://learn.microsoft.com/en-us/azure/search/semantic-search-overview |
| Databricks relevance 0–3, DCG@10 exponential theoretical max 31.80 | 등급, gain 점수 합 | 선형/지수 gain 명시, 언어 불일치 규칙 수정, 전체 판정집 독립화. https://docs.databricks.com/aws/en/ai-search/retrieval-quality-eval |
| SciPy bootstrap 기본 9,999 resamples, confidence_level=0.95, method=BCa, paired=false | 복원추출 반복 횟수, 신뢰 수준, 옵션 | 기본값이 paired가 아니므로 가족 단위 차이 벡터를 직접 복원추출하거나 paired=true 명시. https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html |

조건부 추론: 벤더의 문서 제한·기본값은 구체적 API 또는 당시 공개 제품 설명에만 해당한다. 자체 검색기의 토큰 제한이나 인덱스 크기, 연구자 판정 비용, 언어별 실제 지연 및 처리량, 평가에 필요한 최소 family 수, 특정 목표 nDCG/Recall 보증값은 not found. ISO 규격이나 벤더 기본값에서 이를 도출할 수 없다.

## 4. (d) 실제 사용 가능한 공개 검증 자료와 접근 조건

'다중 판정'은 (i) 같은 질의에 여러 문서가 판정됨, (ii) 같은 질의–문서 pair에 여러 평가자가 독립 판정한 원시 라벨이 공개됨으로 나눈다. 전자가 후자를 보장하지 않는다. 아래 자료를 실무 목적별로 분리한다.

| 데이터/기관 | 언어·판정 단위·용도 | 접근/권리 | 직접적인 한계와 원출처 |
|---|---|---|---|
| Amazon ESCI, Reddy et al. (2022), arXiv/KDD Cup | en/es/ja, query–product의 E/S/C/I, 다중 후보; 소형 48,300질의 1,118,011쌍 | 공개 GitHub parquet 및 코드, 프로젝트 Apache-2.0 명시. 데이터별 NOTICE와 원자료 권리를 이용 전에 확인 | 한국어 없음, 기술 문헌 및 실제 교차언어 검색 아님, 전체 제품 retrieval의 exhaustive qrels 아님. 동일 pair 복수 원판정 공개 not found. https://github.com/amazon-science/esci-data ; https://github.com/amazon-science/esci-data/blob/main/LICENSE ; https://arxiv.org/abs/2206.06588 |
| CLEF 2000–2003 Evaluation Package, ELRA-E0008, 2006 배포 | 영어·프랑스어·독일어·이탈리아어·스페인어·네덜란드어·스웨덴어·핀란드어·러시아어·포르투갈어, 다언어/이중언어/단일언어 문서, topic, relevance assessments, 결과 및 평가 도구 | ELRA Evaluation Use: 카탈로그 표시 회원 학술 EUR 150/상업 EUR 500; 비회원 학술 EUR 300/상업 EUR 1,000. 가격/재고 최종 확인 필요, 무료 개방 corpus 아님 | 한국어 없음, 구형 문서와 평가 캠페인, 동일 pair 원심사자 라벨은 not found. 공개 카탈로그는 검색 결과로 확인했으나 직접 페이지 재열기는 캐시 오류. https://catalog.elra.info/en-us/repository/browse/ELRA-E0008/ |
| NIST TREC 비영어 qrels 아카이브 | 캠페인별 topic–문서 이진 qrels, 풀링 기반; collection/qrels 일치 검증에 적합 | qrels/topic은 공개 페이지 안내, 원문 문서는 별도 지적재산권 계약 및 공급처 | 이 일반 아카이브의 이진 등급과 최신 NeuCLIR의 graded label을 혼동하지 않음; exhaustive 보증 아님. https://trec.nist.gov/data/reljudge_noneng.html |
| NTCIR-5 CLIR, NII, 2005(기존 보고서에서 상세 조사) | 50개 topic, 중국어 번체·일본어·한국어·영어, 2000–2001 뉴스, rigid/relaxed qrels; 한·영 혼합 및 ko→en 검증의 우선 후보 | 연구 목적 데이터 이용 절차; 실제 승인 및 전문 확보 not found | 신문 문체/옛 자료, 라이브러리 기술 결정 그래프와 다름. 공급처 문서의 bilingual run 조합을 확인하고 en→ko는 별도 실험 정의가 필요함. https://research.nii.ac.jp/ntcir/permission/ntcir-5/perm-en-CLIR.html ; https://research.nii.ac.jp/ntcir/permission/perm-en-DocumentData.html |
| MIRACL, Zhang et al. (2023), TACL 11(기존 보고서 상세 조사) | ko/en 포함 언어별 동일언어 passage qrels. 여러 후보의 판정과 언어별 집계 코드 검증 | 공개 데이터 배포; 해당 dataset/corpus 라이선스와 버전 확인 | 영어 질의→한국어 문서 또는 혼합 인덱스 결과의 검증으로 등치 금지. https://aclanthology.org/2023.tacl-1.63/ ; https://huggingface.co/datasets/miracl/miracl ; https://huggingface.co/datasets/miracl/miracl-corpus |
| mFollowIR, Weller, Chang, Yang, Yarmohammadi, Barham, MacAvaney, Cohan, Soldaini, Van Durme, Lawrie (2025), arXiv:2501.19264 | NeuCLIR의 러시아어·중국어·페르시아어 narrative에서 지시를 바꿔 세밀한 검색 의도 변화 평가 | 논문 초록 공개, 자체 확인한 완전한 배포 파일 라이선스 및 다운로드 절차 not found | 한국어 없고 원 데이터의 기술 증거/버전은 아님. 관련성 의도 변화 사례 설계에만 참조. https://arxiv.org/abs/2501.19264 |

새로운 직접 자료 중 ESCI를 즉시 코드 점검의 우선 대상으로, CLEF와 TREC 아카이브를 권리 확보 후 평가 계약 비교 대상으로 한다. K103의 ko/en 자체 근거를 가장 잘 검증하려면 NTCIR과 자체 판정집을 별도 진행한다. NTCIR-5 공개 명세가 주제 원문에서 관련/비관련 조건, 용어 정의, 배경을 분리하는 narrative 예를 제공한다는 점은 현장 평가자에게 명확한 채점표를 주는 데 유용하다. https://research.nii.ac.jp/ntcir/permission/ntcir-5/perm-en-CLIR.html .

완전한 한국어·영어 혼합 기술 보고서 + 복수 출처 + 조건부 규칙 + 독립적인 claim–evidence 복수 평가자 raw judgment + 버전 결정 그래프를 함께 갖춘 공개 검증 자료: **not found**. 기존 자료는 부분적으로만 요구를 만족한다. 공개 qrels가 있다는 이유로 원문 또는 독립 판정자의 raw label까지 모두 재배포 가능하다고 가정하지 않는다.

## 5. (e) 재현 가능한 비교 실험 — 실제 운영 baseline과 감사용 fixture

### 5.1 실서비스용 시험 설계 및 실험 팔

다음은 프로젝트 제안. 제품 기능 근거: https://www.elastic.co/docs/reference/elasticsearch/rest-apis/search-rank-eval ; https://www.elastic.co/docs/reference/elasticsearch/plugins/analysis-nori-tokenizer ; https://www.elastic.co/docs/reference/elasticsearch/rest-apis/collapse-search-results ; https://learn.microsoft.com/en-us/azure/search/hybrid-search-ranking ; https://docs.databricks.com/aws/en/ai-search/retrieval-quality-eval .

| 팔 | 수행 | 동결할 것 |
|---|---|---|
| B0 (현재 운영 baseline) | 현재 활성화된 검색 방식과 실제 기본 UI. 현재 실구성은 not found이므로 기록 후 확정 | 현재 검색 모델, dictionary, 필드, chunk, UI budget |
| B1 (lexical 강한 기준) | 한국어 Nori/영어 분석기 + BM25 + 원문 exact ID/단위 필드 | 분석기 및 설정, B0와 동일 snapshot/ACL |
| A1 | B1 + 당시 승인된 한·영 및 과거 용어 매핑 | 개념 ID와 유효기간, alias 버전 |
| A2 | A1 + multilingual dense 후보 및 rank fusion | 모델 hash, 언어별 후보수, c 상수, 총 후보 깊이 |
| A3 | A2 + 내용군 대표 선택 및 접기 | 내용군 manifest, 중복 채점, 원시 목록 |
| A4 | A3 + 그래프의 유효 조건/버전/출처 연결로 후보 재순위화 | 그래프 snapshot, 조건 필터와 추론 규칙 |

B0와 A4를 배포 비교의 주 팔로 두되 B1–A3으로 손익 원인을 분해한다. hard constraint인 ACL 및 기준시각은 모든 팔에 동일하게 적용한다. 예를 들어 후보 예산 50개, 표시 10개, 보조 recall depth 20개를 초기 비교값으로 정할 수 있다(제안; Azure 50은 특정 제품의 제약일 뿐 K103 최적값은 not found). 중복 접기 때문에 후보를 더 많이 읽게 되면 후보 제한, unique content 개수 및 지연의 실제 차이를 보고한다. 서로 다른 후보 예산의 비교는 별도 실험으로 적는다.

각 실행은 최소 다음을 출력한다.

- 평가 manifest: run_id, qrels_version, corpus_snapshot_hash, graph_revision, taxonomy_revision, retrieval_engine_build, model_hash, candidate_k, display_k, ACL fixture, score/gain definition, timestamp.
- 질의별 raw candidates와 post-filter/representative 목록, 개별 문서 등급, 독립 근거 ID, rank/score, 미판정/빈 슬롯, 검색 지연 ms.
- 평가자가 검토한 claim-evidence 원판정 및 중재 상태, 정답 변경 사유. 승인 test는 읽기 전용으로 운영한다.

Elastic _rank_eval 사용 시 JSON의 requests 배열에 qid, 실제 request, ratings의 _index/_id/rating을 보낸다. 다음은 구조 예시이며 사내 인덱스에 실행하지 않았다.

~~~json
{
  "requests": [
    {
      "id": "F-holdout-ko",
      "request": {"query": {"match": {"body_ko": "빈복귀 조건"}}},
      "ratings": [
        {"_index": "research-frozen", "_id": "R01@v2", "rating": 3},
        {"_index": "research-frozen", "_id": "R02@v1", "rating": 2},
        {"_index": "research-frozen", "_id": "R03@v4", "rating": 0}
      ]
    }
  ],
  "metric": {"recall": {"k": 20, "relevant_rating_threshold": 2}}
}
~~~

POST /research-frozen/_rank_eval에 보내고 nDCG용으로 metric을 {"dcg":{"k":10,"normalize":true}}로 바꾼 별도 요청을 실행한다. 실제 index, query body와 평점은 예시 문자열 대신 독립 심사 데이터로 교체한다. 지표 구현의 차이를 독립 계산기로 대조하고 unrated_docs를 판정 작업 목록에 편입한다. API 원출처: https://www.elastic.co/docs/api/doc/elasticsearch/operation/operation-rank-eval .

### 5.2 외부 공개 자료의 재현 절차

**ESCI — 사람이 판정한 제품 후보 재순위화 검증.** 데이터 및 baseline 원출처: https://github.com/amazon-science/esci-data ; https://arxiv.org/abs/2206.06588 . 내려받을 파일은 examples.parquet와 products.parquet이며 실제 이름은 shopping_queries_dataset_examples.parquet 및 shopping_queries_dataset_products.parquet. 저장소 커밋 SHA와 parquet SHA-256을 고정한다. product_locale 및 product_id로 merge, small_version==1, split=='test'를 평가. 학습이 필요한 경우 train만 사용한다. 원문의 baseline은 저장소 ranking/launch-experiments-task1.sh 및 ranking/launch-predictions-task1.sh와 Terrier 5.5로 재현할 수 있는 절차가 제공된다.

프로젝트 지표 교차 검증용 독립 추가 실험(아래 설정은 제안, 이번 조사에서 parquet 다운로드·실행하지 않음):
- 평가 후보는 각 query_id에 제공된 모든 판정 제품. 이 실험의 Recall은 **제공된 후보 내의 판정 관련 제품 회수율**이지 모든 Amazon 제품의 검색 Recall이 아니다.
- B: 제목과 질의의 공백 토큰 집합 교집합 크기 순위. A: 제목 및 설명의 문자 2/3-gram cosine similarity. 동점은 product_id 문자열로 고정. 비교 모델은 학습하지 않으므로 test 라벨을 볼 이유가 없다.
- qrels의 프로젝트 변환 E=3,S=2,C=1,I=0, τ=2, k=10, linear gain. 이 변환은 교육용 선택이며 원 저자의 nDCG 0.83과 동일 정의라고 주장하지 않는다. 원 논문의 성능 재현과 별개.
- 아래 코드에서 정규화된 질의 텍스트를 최소 그룹키로 사용한다. 번역/유사 의도 family 정보를 이 데이터가 제공하지 않으므로 진정한 family 독립성 보장은 not found. 언어별 결과의 CI는 해당 locale의 질의 문자열 그룹이라는 가정하의 조건부 CI다. 최종 K103에서는 사람이 정의한 topic_family_id 사용.

~~~python
# Python 3 + pandas + pyarrow + numpy; local parquet, no model API.
import pandas as pd, numpy as np, re, unicodedata, math
from collections import Counter
from pathlib import Path
p = Path("shopping_queries_dataset")
e = pd.read_parquet(p / "shopping_queries_dataset_examples.parquet")
d = pd.read_parquet(p / "shopping_queries_dataset_products.parquet")
x = e[(e.small_version == 1) & (e.split == "test")].merge(
    d, on=["product_locale", "product_id"], how="left",
    validate="many_to_one")
assert not x.duplicated(["product_locale", "query_id", "product_id"]).any()
x["grade"] = x.esci_label.map({"E":3,"S":2,"C":1,"I":0})
assert x.grade.notna().all()
def norm(s):
    return " ".join(unicodedata.normalize("NFKC",str(s)).casefold().split())
def grams(s):
    s=norm(s)
    return Counter(s[i:i+n] for n in (2,3) for i in range(len(s)-n+1))
def cosine(a,b):
    den=math.sqrt(sum(v*v for v in a.values())*sum(v*v for v in b.values()))
    return sum(v*b.get(k,0) for k,v in a.items())/den if den else 0.
def dcg(g):
    return sum(float(v)/math.log2(i+2) for i,v in enumerate(g))
def score(g,k=10):
    g=list(g); rel=sum(v>=2 for v in g); ideal=dcg(sorted(g,reverse=True)[:k])
    return np.array([sum(v>=2 for v in g[:k])/rel if rel else np.nan,
                     dcg(g[:k])/ideal if ideal else np.nan])
rows=[]
for (loc,qid),z in x.groupby(["product_locale","query_id"],sort=True):
    z=z.copy(); q=norm(z["query"].iloc[0])
    title=z.product_title.fillna("").map(norm)
    desc=z.product_description.fillna("").map(norm)
    z["b"]=title.map(lambda t:len(set(q.split()) & set(t.split())))
    qg=grams(q)
    z["a"]=[cosine(qg,grams(t+" "+s)) for t,s in zip(title,desc)]
    b=score(z.sort_values(["b","product_id"],ascending=[False,True]).grade)
    a=score(z.sort_values(["a","product_id"],ascending=[False,True]).grade)
    rows.append((loc,qid,q,*b,*a))
v=pd.DataFrame(rows,columns=["locale","qid","group","B_R","B_N","A_R","A_N"])
v.to_csv("esci_per_query.csv",index=False)
for loc,z in v.groupby("locale",sort=True):
    for m in ["R","N"]:
        zz=z.dropna(subset=["B_"+m,"A_"+m])
        by=zz.groupby("group")[["B_"+m,"A_"+m]].mean()
        if len(by)==0: continue
        delta=(by["A_"+m]-by["B_"+m]).to_numpy()
        rng=np.random.default_rng(103); bs=[]
        for _ in range(10000):
            ii=rng.integers(0,len(delta),len(delta))
            bs.append(delta[ii].mean())
        print(loc,m,"queries",len(zz),"groups",len(delta),
              "excluded",len(z)-len(zz),"B,A",by.mean().tolist(),
              "delta",delta.mean(),"95% CI",np.quantile(bs,[.025,.975]))
~~~

주의: 동일 후보를 두 정렬에서 사용하므로 분모는 동일하다. 실제 데이터 중 제품 ID 중복, null, 판정 라벨 충돌 또는 제공된 예상 행 수 불일치가 발견되면 중지하고 명세를 재확인한다. 원문과 원데이터 권리, 해시, 실행 버전, 측정 결과를 함께 남긴다. 한국어는 이 스크립트로 검증되지 않는다.

**NTCIR-5와 MIRACL — 한·영 검증.** NTCIR 연구 이용 허가 후 50개 topic의 한·영 짝 및 CJKE 혼합 qrels를 확인한다. ko/en query language별 Recall/nDCG를 구하고 한국어/영어 문서 범위의 qrels만 쓰는 경우 분모를 그 대상 범위로 재정의한다. 주제 전체에서 얻은 평균 및 n=50의 불확실성을 보고하되 짝을 독립 표본 두 개로 계산하지 않는다. MIRACL은 동일언어 계산기 smoke test로만 사용한다. 원자료: https://research.nii.ac.jp/ntcir/permission/ntcir-5/perm-en-CLIR.html ; https://aclanthology.org/2023.tacl-1.63/ . 이 외부 실험의 실제 수치: not found(미실행).

### 5.3 블라인드 현장 hold-out 운영 계약과 신뢰구간

주제군 f 내 언어 ℓ의 유효 질의에 대한 지표 m을 평균하여 x_{A,f,ℓ}를 구한다. Q_{f,ℓ}는 해당 질의 집합이며 n_{f,ℓ}는 그 수. 동일 질의에서 B와 A를 모두 실행한다.

$$
x_{A,f,\ell}=\frac{\sum_{q\in Q_{f,\ell}}m_A(q)}{n_{f,\ell}},\qquad
\Delta_{f,\ell}=x_{A,f,\ell}-x_{B,f,\ell},\qquad
\widehat\Delta_{\ell}=\frac1F\sum_{f=1}^{F}\Delta_{f,\ell}.
$$

F는 양 언어와 양 팔 모두 유효한 공통 family 수, 언어 하나만 평가 가능한 family는 보조 언어별 집계로 표시한다. 원 질의/번역 짝 및 패러프레이즈는 함께 family 단위 복원추출한다.

$$
\widehat\Delta_\ell^{*(b)}=\frac1F\sum_{j=1}^F\Delta_{f_j^*,\ell},\qquad
CI_{95,\ell}=[Q_{0.025}(\widehat\Delta_\ell^*),Q_{0.975}(\widehat\Delta_\ell^*)].
$$

공통 family의 같은 index를 사용해 ko/en 차이의 CI도 구한다. 점수 차이×100은 percentage points. 10,000 반복, seed 103, percentile CI(제안값)를 고정한다. SciPy의 paired bootstrap은 입력 배열에 같은 복원 index를 적용할 수 있으나 기본은 paired=false, 기본 방법은 BCa이다. https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html . family의 독립성·대표성에 한계가 있거나 F가 매우 작으면 이 CI가 실서비스 불확실성을 제대로 추정하지 못한다. 실제 효과 분산 및 최소 표본수는 not found.

권고 hold-out 구성: 빈 복귀의 조건/예외, 작지 정시율의 분모, 정지 비용의 미해결 주장, 건조 수분확산의 실측 범위 등 질문 유형을 포함하는 새 family를 독립 담당자가 선택. 실제 결정의 채택 여부·수치 및 판정 결과는 이 보고서에서 단정하지 않는다. 연구 라이브러리에 실제로 존재하는 보고서·원출처의 버전을 확인하여 gold를 작성한다. 한·영 자연질의는 각각 독립 작성한 질의와 의미를 맞춘 번역 짝을 구분한다. 같은 정보 요구의 데이터로 튜닝한 뒤 hold-out이라고 부르지 않는다.

### 5.4 이 채팅에서 실제 실행한 작은 회귀 fixture

아래 값들은 모두 **인공 자료**이고 실제 물류/공장/공통 물리의 측정이나 사람이 만든 독립 정답이 아니다. 이전 보고서의 수동 순위 예제와 달리 여기서는 텍스트로부터 두 검색 규칙을 실제 실행했다. 사용자 미승인 가정: 사전은 모든 평가 family에 대해 미리 주어졌다고 가정한 fixture이며 실제 개발 중에 해당 사전이 이미 있었는지 검증하지 않았다. 이 때문에 아래 CI는 산술 검산용이지 hold-out 전이 성능의 증거가 아니다.

4개 가상 family, 각각 한·영 질의, 6개 로컬 문서(그중 미래 revision 1개 제외), a/b는 번역 복제군 s1, c는 별도 관련 내용군 s2, d는 배경, e는 키워드가 같아도 다른 조건, z는 미래 자료. 각 질의에서 grade 3/3/2/1/0/(제외)로 설정. 사전의 명칭 매핑은 단순 토큰 예시이며 실제 용어집에 채택하지 않는다. B=공백 단어 정확 교집합 점수, A=별칭 공통 개념 매핑 후 교집합 점수 및 내용군 접기. 둘 모두 시점 필터, 동일 depth, ID 동점 처리. k=3. fixture는 작은 폐쇄 후보 집합으로 점수 0 문서도 뒤에 반환할 수 있다. 실제 검색 엔진의 BM25를 모사한다고 주장하지 않는다.

~~~python
import math,itertools
import numpy as np
# (id, text, group, relevance, available)
F={
'F1':('빈복귀 조건','empty-return condition',[
('a','빈복귀 조건','s1',3,1),('b','empty-return condition','s1',3,1),
('c','forced-return condition exception','s2',2,1),('d','빈복귀','s3',1,1),
('e','empty-return condition other-board','x',0,1),
('z','empty-return condition','z',3,0)]),
'F2':('작지 정시율 실측','work-order OTIF measured',[
('a','work-order OTIF measured','s1',3,1),('b','작지 정시율 실측','s1',3,1),
('c','작업지시 정시율 실측 comparison','s2',2,1),('d','work-order OTIF','s3',1,1),
('e','work-order OTIF synthetic','x',0,1),('z','작지 정시율 실측','z',3,0)]),
'F3':('미해결 정지비용','unresolved stoppage-cost',[
('a','unresolved stoppage-cost','s1',3,1),('b','미해결 정지비용','s1',3,1),
('c','미해결 line-stop-cost counterexample','s2',2,1),('d','정지비용','s3',1,1),
('e','unresolved stoppage-cost another-model','x',0,1),('z','미해결 정지비용','z',3,0)]),
'F4':('건조 수분확산','drying moisture-diffusion',[
('a','drying moisture-diffusion','s1',3,1),('b','건조 수분확산','s1',3,1),
('c','건조 moisture-diffusion measured','s2',2,1),('d','drying','s3',1,1),
('e','건조 수분확산 other-material','x',0,1),
('z','drying moisture-diffusion','z',3,0)])}
sets=['빈복귀 empty-return forced-return','조건 condition','작지 작업지시 work-order',
      '정시율 otif','실측 measured','미해결 unresolved',
      '정지비용 stoppage-cost line-stop-cost','건조 drying','수분확산 moisture-diffusion']
D={w:str(i) for i,s in enumerate(sets) for w in s.split()}
def toks(t,expand):
    return {D.get(w,w) if expand else w for w in t.lower().split()}
def run(q,rows,expand,collapse):
    r=sorted((x for x in rows if x[4]),
             key=lambda x:(-len(toks(q,expand)&toks(x[1],expand)),x[0]))
    seen=set();out=[]
    for x in r:
        if collapse and x[2] in seen:continue
        out.append(x);seen.add(x[2])
    return out[:3]
def metrics(rows,r):
    gold=[x for x in rows if x[4]];g={}
    for x in gold:g[x[2]]=max(g.get(x[2],0),x[3])
    def dcg(a):return sum(x/math.log2(i+2) for i,x in enumerate(a))
    grades=[x[3] for x in r];seen=set();gg=[]
    for x in r:
        gg.append(x[3] if x[2] not in seen else 0);seen.add(x[2])
    return (sum(x>=2 for x in grades)/sum(x[3]>=2 for x in gold),
            dcg(grades)/dcg(sorted([x[3] for x in gold],reverse=True)[:3]),
            len({x[2] for x in r if x[3]>=2})/sum(v>=2 for v in g.values()),
            dcg(gg)/dcg(sorted(g.values(),reverse=True)[:3]))
for j,l in enumerate(('ko','en')):
    a=[];b=[]
    for f,(qko,qen,rows) in F.items():
        q=(qko,qen)[j];x=run(q,rows,False,False);y=run(q,rows,True,True)
        a.append(metrics(rows,x));b.append(metrics(rows,y))
        print(l,f,''.join(i[0] for i in x),''.join(i[0] for i in y))
    a=np.array(a);b=np.array(b);d=b-a
    ii=np.array(list(itertools.product(range(len(d)),repeat=len(d))))
    print(l,'B',a.mean(0),'A',b.mean(0),'delta',d.mean(0),
          'CI',np.quantile(d[ii].mean(1),[.025,.975],axis=0))
~~~

실제로 얻은 순위:

| family | ko B | ko A | en B | en A |
|---|---|---|---|---|
| F1 과거 용어/조건 | a d b | a c e | b e c | a c e |
| F2 작지 정시율 측정 | b c a | a c d | a d e | a c d |
| F3 미해결 주장 | b c d | a c e | a e b | a c e |
| F4 공정 범위 | b e c | a c e | a c d | a c e |

동일 4 family를 복원 추출하는 모든 4^4=256개 순서열, 선형 분위수 보간에 의한 percentile CI 계산. 언어별 n=4 질의/4 가족이다. 결과값은 위 코드 실행에서 산출한 값이며 소수 넷째 자리 반올림.

| 언어 | 지표 @3 | B | A | 차이 A−B | 95% CI(차이) |
|---|---|---:|---:|---:|---:|
| ko | Document Recall | 0.7500 | 0.6667 | −0.0833 | [−0.2500, 0.0000] |
| ko | Document nDCG | 0.8338 | 0.7444 | −0.0894 | [−0.1586, −0.0035] |
| ko | GroupRecall | 0.8750 | 1.0000 | +0.1250 | [0.0000, 0.3750] |
| ko | GroupnDCG | 0.8744 | 0.9212 | +0.0469 | [−0.0525, 0.1187] |
| en | Document Recall | 0.5833 | 0.6667 | +0.0833 | [0.0000, 0.2500] |
| en | Document nDCG | 0.7167 | 0.7444 | +0.0278 | [−0.0626, 0.1338] |
| en | GroupRecall | 0.7500 | 1.0000 | +0.2500 | [0.0000, 0.5000] |
| en | GroupnDCG | 0.8081 | 0.9212 | +0.1131 | [−0.0250, 0.2512] |

계산 결과의 해석(인공 자료의 범위에서만): 내용군 Recall 점 추정은 양 언어 모두 증가하지만 한국어 문서 nDCG는 하락하고, 양 언어 GroupnDCG 차이 CI는 0을 포함한다. 또 A는 일부 family에서 조건이 다른 e를 상위에 올려 d 배경을 밀어낸다. **과거 용어 확장과 중복 접기가 언제나 도움이 된다는 주장은 이 작은 계산에서조차 성립하지 않는다.** 보고서 번역 복제본도 사용자가 읽을 필요가 있을 수 있으므로 원 문서의 검색 품질을 보고하지 않고 그룹 점수만 공개하는 것도 금지한다. 실제 claim-evidence 회수 및 안전성에 대한 결과는 not found.

### 5.5 무엇이 이 방법을 반증·무효화하는가

다음은 사전 등록할 배포 결정 계약의 예시(사용자 승인 필요). 수치상의 기준은 국제 규격이 정한 합격선이 아니다. 기존 활성 설정(B0)을 실측하고, 같은 예산에서 비교하는 것이 원칙이다. 근거: NIST의 독립·위험 기반 평가 https://airc.nist.gov/airmf-resources/playbook/measure/ ; 벤더의 실제 다중 전략 비교 https://docs.databricks.com/aws/en/ai-search/retrieval-quality-eval .

| 판단 | 기각·보류 기준(제안) |
|---|---|
| 언어별 실제 효과 | ko/en 각각 EvidenceRecall@20 및 GroupnDCG@10 차이와 95% CI를 보고. 개선 주장에는 양 언어 하한>0 등을 사전 결정; 하한이 기준을 지나지 못하면 보류. 두 언어 상쇄 평균으로 합격 금지 |
| 비열등성 | 사용자와 허용 감소 δ를 별도 확정. 예: 문서 nDCG 차이 하한≥−0.02를 보조 보호선으로 논의하되 아직 미승인. CI 상한<−δ이면 유해 열화 근거 |
| 조건·버전 위험 | 미래 revision 노출, 조건 없는 일반화, 미해결→채택 오기, 출처·분모 오류를 새로운 심각 회귀로 발견하면 배포 중단 후 조사 |
| 중복 효과 | raw 문서 nDCG만 증가하고 EvidenceRecall/업무 성공 개선이 없거나 감소하면 정보 다양성 개선 주장을 기각. GroupRecall 상승만으로 원문·번역본 접근성 악화 무시 금지 |
| 평가집 공백 | 새 모델 상위 미판정 비율 증가 및 qrels 추가 판정 후 결과 역전, group 심사자 변경에 따른 승자 역전이면 승인 보류 |
| family·시점 누출 | test family의 훈련/튜닝 포함, 미래 사전/판정 노출이면 개선 여부와 무관하게 실험 무효 |
| 지연/비용 | 동일 사용자의 후보 예산, 인덱스 조건, 응답 지연 분포(p50/p95 ms)를 함께 측정. 개선이 승인 예산을 초과하면 별도 판단. 실제 예산 not found |
| 외부 검증 | ESCI/MIRACL 결과가 좋아도 실제 한·영 기술 보고서 hold-out에서 이익 소실/역전이면 전이 주장 기각 |
| 다중 판단 | 여러 지표를 동시에 합격 기준으로 쓰는 경우 주 지표 및 다중 비교 제어를 미리 고정. 단순 반복 p-value 사냥 금지 |

## 6. 운영에서 학술 평가를 넘어서는 간극과 수행상 제한

| 간극 | 현장 적용 |
|---|---|
| qrels와 UI가 다른 단위 | 원문 chunk와 보고서 revision, UI 카드, 근거 구간의 매핑을 별도로 저장 |
| 언어별 제품 기본값 | ko/en qrels를 문서 언어 일치 여부가 아니라 의도와 근거로 판정; 자동 판정은 감사 표본으로 교정 |
| 벤더 점수와 사람 평가 | 모델 score(유사도, BM25, RRF, rerankerScore)를 gold label로 재사용 금지 |
| 업무상의 중요한 예외 | 평균 점수 외에도 미래 버전, 단위/분모 오류, 반박 누락, 잘못된 채택 상태를 개별 회귀 테스트 |
| 제품 자동판정 규모와 독립성 | 비용을 낮추기 위한 LLM/행동 기반 triage는 가능하나 승인용 정답집은 독립 검토 |
| 문서의 수치와 실행 결과 | 공식 예시도 gain/분모/판정 깊이를 실제 코드와 대조하고 버전을 동결 |

실무 근거: https://www.elastic.co/docs/api/doc/elasticsearch/operation/operation-rank-eval ; https://docs.databricks.com/aws/en/ai-search/retrieval-quality-eval ; https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators ; https://airc.nist.gov/airmf-resources/playbook/measure/ . 표의 운영 적용은 본 프로젝트 제안이다.

명시적으로 남는 not found:
- ISO/IEC/SEMI/VDA/VDI/ASTM/SAE가 규정한 한·영 기술 검색의 고정 Recall/nDCG 합격값, 언어별 최소 표본 수.
- 한국어·영어·혼합 질의를 모두 사용한 버전형 공장 시뮬레이션 연구 보고서의 독립 공개 원판정 qrels 및 claim–evidence 쌍.
- 공개 산업 자료에서 동일 pair에 대한 독립 복수 평가자 원시 라벨의 완전한 공개 및 K103 동일 조건 재현.
- Spotify 운영 연구의 원시 로그, 절대 상관 기저값, 언어별 CI; ESCI README의 큰 버전 행 수 불일치 원인과 K103의 독립 실측 성능.
- 벤더의 자동평가 언어 편향이 자체 corpus에서 몇 점을 만들며, alias expansion/군집 접기/그래프 확장이 각각 독립적으로 얼마나 개선하는지.
- 자체 운영 실제 baseline 구성, 실제 쿼리 분포, 정답 구축 비용·판정 시간·평가자 일치도, 배포 임계값, 실제 hold-out 결과.

수행상 제한과 임의 선택: 공개 표준 요약/미리보기, 벤더 원문 웹 문서 및 데이터 배포 명세를 확인했다. 전문 유료 표준은 구매하지 않았고 ELRA 카탈로그 직접 재열기는 캐시 오류가 발생하여 검색 결과의 카탈로그 명세를 사용했다. 공개 자료 parquet와 제한된 뉴스 corpus를 내려받아 실제 검색기를 실행하지 않았다. 재현 코드 및 인공 fixture 외 실제 시스템 성능 결과는 없다. ISO 판본과 제품 기본값은 확인 날짜 이후 바뀔 수 있다. 선형 gain, τ, k, 2명 심사, 10,000회 bootstrap 및 seed, fixture 사전, 분할 방법과 보호선은 프로젝트 적용을 위한 제안으로 선택했으며 사용자 승인 전 확정하지 않는다.

## 7. 이 시각이 우리 사례에 바꾸는 것 → 지원 원출처

| 권고 | 우리 K103에서 달라지는 실무 | 원출처 URL |
|---|---|---|
| 품질 계약·위험 기반 시험·독립 승인 | 검색 모델 변경자가 정답/합격도 임의 변경하지 못하게 함 | https://www.iso.org/standard/82570.html ; https://www.iso.org/standard/84127.html ; https://airc.nist.gov/airmf-resources/playbook/measure/ |
| 기록·용어집 버전 동결 | 옛 명칭, 당시 결정, 원출처 위치를 복원할 수 있게 함 | https://www.iso.org/standard/79077.html ; https://www.iso.org/standard/53657.html ; https://committee.iso.org/standard/62542.html |
| 독립 질의–문서 평점 및 U 추적 | 벤더 수동 평가 API를 쓰되 qrels는 제품 외부에서 관리 | https://www.elastic.co/docs/api/doc/elasticsearch/operation/operation-rank-eval ; https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators |
| 언어 불일치 비관련 규칙 금지 | 한국어 질의에서 정확한 영어 근거, 영어 질의에서 정확한 한국어 근거를 관련으로 판정 | https://docs.databricks.com/aws/en/ai-search/retrieval-quality-eval ; https://research.nii.ac.jp/ntcir/permission/ntcir-5/perm-en-CLIR.html |
| 언어별 lexical baseline과 alias 사전 | Nori/영문 분석기, 과거 용어·복합어·ID 회귀 시험 | https://www.elastic.co/docs/reference/elasticsearch/plugins/analysis-nori-tokenizer ; https://learn.microsoft.com/rest/api/searchservice/language-support |
| raw 후보·표시 그룹·독립 근거 구분 | 중복 접기 효과와 독립 증거 회수를 별개 판정, total hits를 그룹 수로 해석하지 않음 | https://www.elastic.co/docs/reference/elasticsearch/rest-apis/collapse-search-results |
| 검색 후보 및 재순위화 단계 계측 | 긴 문서 잘림과 첫 단계 recall 손실의 위치 확인 | https://learn.microsoft.com/en-us/azure/search/semantic-search-overview ; https://learn.microsoft.com/en-us/azure/search/hybrid-search-ranking |
| gain/threshold/분모 구현 계약 | 선형·지수 DCG 혼용 금지, Recall 및 nDCG와 Holes를 함께 기록 | https://raw.githubusercontent.com/usnistgov/trec_eval/main/m_recall.c ; https://raw.githubusercontent.com/usnistgov/trec_eval/main/m_ndcg_cut.c ; https://docs.databricks.com/aws/en/ai-search/retrieval-quality-eval |
| 독립 claim–evidence 및 업무 성공 확인 | 반박·조건부·미해결을 구별하고 관련성 향상이 실제 결정 품질 향상인지 따로 검증 | https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators ; https://airc.nist.gov/airmf-resources/playbook/measure/ |
| 외부 자료를 부분 검증에만 사용 | ESCI 사람 판정 다중 후보, CLEF 평가 패키지, NTCIR ko/en 교차언어, MIRACL 단일언어 검산 | https://github.com/amazon-science/esci-data ; https://catalog.elra.info/en-us/repository/browse/ELRA-E0008/ ; https://research.nii.ac.jp/ntcir/permission/ntcir-5/perm-en-CLIR.html ; https://aclanthology.org/2023.tacl-1.63/ |
| family hold-out 및 짝지은 언어별 CI | 유사 질문 누출 통제 및 동일 family의 복원 index 유지 | https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupKFold.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html |
| 자동평가·클릭은 진단 보조 | 사용자 행동과 자동 판정의 확장성은 활용하지만 독립 검증은 유지 | https://research.atspotify.com/publications/aligning-llm-search-evaluation-historical-user-preferences ; https://www.elastic.co/docs/solutions/search/ranking/learning-to-rank-ltr ; https://airc.nist.gov/airmf-resources/playbook/measure/ |
