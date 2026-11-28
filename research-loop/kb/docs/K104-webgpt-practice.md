---
id: K104-webgpt-practice
question_id: K104
domain: knowledge-retrieval
source: webgpt-practice
title: 문장별 인용이 실제 주장을 뒷받침하는지 평가
origin: platform_all/factory_automation_mvp_web/claude/dev-assistant-answer-terms-verdicts-20261125.md — 답·출처·문장 검산을 구분하는 설계
---
# K104 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# K104 — 주장별 인용 지지의 현장 판정: 감사 가능한 근거, 벤더 지표, 독립 검증 계약

- 조사일: 2026-11-29
- 대상: 한영 연구 도서관, 한 질문의 여러 보고서, 버전이 있는 시뮬레이션 의사결정 그래프.
- 선행 조사: master의 research-loop/results/K104/webgpt.md (blob SHA 8f1ce1244b8abfd8edc8b3ed5deb348086f201ca)를 GitHub 플러그인으로 읽고 목차와 출처 목록을 별도로 확인했다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/K104/webgpt.md
- 차별점: 선행 보고서의 AIS·FActScore·ALCE·ExpertQA·FEVER·SciFact·PROV·SKOS 해설을 반복하지 않고, 기관의 실제 감사·평가 절차, 상용 API의 입출력 및 점수의 분모, NIST 주관 비교평가, 연구 데이터 관리기관의 운영 지침에 집중한다.
- 가정: 보고서와 결정 그래프에 고정 ID, 개정 ID 및 승인 상태를 추가할 수 있으며, 권한이 있는 독립 판정자가 원문을 열람할 수 있다. 내부 도서관의 실제 정답지 및 API 실행 로그에는 접근하지 않았다. 이 문서의 실험 규모·운영 합격선·데이터 모형은 제안이며 프로젝트 승인 사항이 아니다.

## 0. 결론 — 점수를 사는 것이 아니라 판정 계약을 만든다

**실무적으로 가장 중요한 결론은 인용 검증을 검색 품질, 답변 자체의 정확성, 원문과의 의미 지지, 근거의 효력과 추적 가능성, 의사결정 승인으로 분리하는 것이다.**

AWS Bedrock은 인용 정밀도와 커버리지를 제품 지표로 제공하지만 커버리지는 검색된 정보 중 인용 가능한 부분에 대한 비율이다. Microsoft Foundry는 검색 과정과 최종 응답 평가를 분리한다. Google Agent Search는 주장별 근거 위치와 지지 점수를 반환한다. NIST TREC는 사람이 문장–근거를 완전·부분·무지지로 판정하는 실험을 운영한다. NIST 생성 AI 위험 지침은 배포 전과 운영 중 출처 및 인용의 검증을 권고한다. 이들은 각기 다른 층의 근거다.

- https://aws.amazon.com/blogs/machine-learning/evaluate-models-or-rag-systems-using-amazon-bedrock-evaluations-now-generally-available/
- https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators
- https://docs.cloud.google.com/generative-ai-app-builder/docs/check-grounding
- https://trec.nist.gov/pubs/trec34/papers/Overview_rag.pdf
- https://doi.org/10.6028/NIST.AI.600-1

| 분류 | 이번 시각에서 확인된 사실 또는 판단 | 직접 출처 |
|---|---|---|
| 확립(공개 규격·기능) | 서지 식별과 기록 관리, AI 위험관리, 근거의 판정은 서로 다른 문제로 규격화되어 있다. | https://www.iso.org/standard/72642.html ; https://committee.iso.org/standard/62542.html ; https://www.iso.org/standard/77304.html |
| 확립(평가 행사) | 완전/부분/무지지의 사람 주석과 가중 precision/recall이 공공 평가 행사에서 운영되었다. | https://trec.nist.gov/data/rag2024.html ; https://trec.nist.gov/pubs/trec34/papers/Overview_rag.pdf |
| 제품에 명시된 관행 | 검색 결과와 최종 답변을 따로 평가하고, 근거 및 생성 응답을 입력 자료로 보존한다. | https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-evaluation-metrics.html ; https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators |
| 분야 실무 지침 | 중요한 데이터의 독립적인 중복 추출, 자료 불일치 처리, 하나의 실험에 속하는 복수 보고서 연결. | https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05 |
| 논쟁/미확립 | 벤더 지표의 1점이나 높은 confidence가 모든 사실 주장의 타당성 또는 실제 생성시 근거 사용을 보장한다는 주장. | https://aws.amazon.com/blogs/machine-learning/evaluate-models-or-rag-systems-using-amazon-bedrock-evaluations-now-generally-available/ ; https://doi.org/10.1111/jels.12413 |
| K104 제안 | 독립 사람이 정한 원자 주장–실제 인용 연결의 엄격 점수를 제품 공통 계약으로 삼고 벤더 점수는 비교용 보조 지표로 저장. | 설계 근거: https://doi.org/10.6028/NIST.AI.600-1 ; https://trec.nist.gov/pubs/trec34/papers/Overview_rag.pdf ; https://standards.nasa.gov/node/263 |

'확립'은 공개 문서가 규정·설명한 내용 또는 특정 평가의 관측 결과라는 뜻이다. 모든 기업이 이러한 절차를 이미 채택했다거나 모든 환경에서 동일한 정확도가 달성된다는 뜻이 아니다.

## 1. (a) 표준과 현장 감사의 관점에서 정의할 관측 단위

### 1.1 규격 및 운영 지침 — 직접 적용과 유추 적용의 구분

| 발행기관·연도·문서 | 공개 확인 내용 | K104 적용과 한계 | URL |
|---|---|---|---|
| ISO, ISO 690:2021, 제4판, Information and documentation — Guidelines for bibliographic references and citations to information resources | 데이터세트·소프트웨어 등 다양한 자료의 서지 인용을 대상으로 하며 다언어·기계 해석 가능한 인용 표현을 지향한다. | 출처 식별 형식. 문장이 인용 자료에서 함의되는지의 평가 규격은 아니다. | https://www.iso.org/standard/72642.html |
| ISO, ISO 15489-1:2016, 제2판, Records management — Concepts and principles | 기록·메타데이터, 책임, 기록 통제, 생성·수집·관리 절차를 다룬다. | 결정 상태의 증빙 기록을 변경 이력과 함께 관리. 현재 개정 작업과 실제 발행판 구별. | https://committee.iso.org/standard/62542.html ; https://www.archives.go.kr/next/newmanager/electronicConcept.do |
| ISO/IEC, 42001:2023, Artificial intelligence management system | AI 관리시스템의 국제규격. | 사내 평가 책임, 변경 관리, 기록의 정책적 상위 틀. 개별 인용 점수식으로 인용해서는 안 된다. | https://www.iso.org/standard/42001 |
| ISO/IEC, 23894:2023, Guidance on risk management | 조직 상황에 맞춘 AI 위험 관리 지침. | 주장 오류가 실제 정책 채택에 미치는 영향에 따라 검토 수준을 차등화. | https://www.iso.org/standard/77304.html |
| ISO/IEC, 5259-2:2024, Data quality for analytics and ML — Data quality measures | 데이터 품질 모형, 측정 및 보고 지침. | 평가 데이터의 오류·결측·버전·대표성을 기록하는 상위 틀. 인용의 의미 지지 척도와 동일시하지 않는다. | https://webstore.iec.ch/en/publication/103155 |
| NIST, 2024, AI 600-1, Generative AI Profile, §2.2, MEASURE 2.5 | 생성 모델의 사실 오류 및 그럴듯한 잘못된 인용을 위험으로 설명하고 MS-2.5-003에서 배포 전 및 지속적인 출처·인용 검증을 권고한다. | 직접 관련된 위험관리 권고. 점수 가중치나 합격선을 강제하지 않는다. | https://doi.org/10.6028/NIST.AI.600-1 ; https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf |
| NASA, 2024, NASA-STD-7009B, Standard for Models and Simulations | 모델·시뮬레이션의 개발과 사용에 대한 공통 관행, 프로그램별 수용 기준 및 권한자의 승인. | 모델 신뢰성·의도한 용도·승인 근거를 인용 점수와 구분. 우리 프로젝트에 NASA 규정이 법적으로 적용된다는 주장은 아님. | https://standards.nasa.gov/node/263 |
| Data Citation Synthesis Group, Martone M. 편, 2014, FORCE11 Joint Declaration of Data Citation Principles, 원칙 3·4·5·7 | 주장에 사용한 데이터의 인용, 식별, 접근 및 특정 버전·부분·시점의 검증 가능성을 강조. | 보고서 URL만이 아니라 계산 입력·결과의 구체적 부분까지 결박. | https://doi.org/10.25490/a97f-egyk ; https://force11.org/info/joint-declaration-of-data-citation-principles-final/ |
| DataCite, 공식 Versioning 가이드, 조회 2026-11-29 | 큰 변경의 새로운 DOI 및 IsNewVersionOf/IsPreviousVersionOf, 개념과 특정 버전의 관계 구별을 권고. | DOI가 없더라도 같은 방식의 내부 ID 관계를 구현. DOI 그 자체를 진실성 점수로 사용하지 않는다. | https://support.datacite.org/docs/versioning |
| Li, Higgins, Deeks, 2019 갱신/2024 발행, Cochrane Handbook v6.5, Ch. 5 | 연구 자체를 단위로 삼고 복수 보고서를 연결하며 중요한 추출은 독립 중복 주석. | 하나의 시뮬레이션 실행을 여러 보고서가 재인용할 때 독립 증거 수를 부풀리지 않는 절차로 전용. | https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05 |

ISO/IEC 유료 표준은 공식 공개 초록 범위에서 확인했으며 구입한 전체 조항을 감사한 것은 아니다. 특정 조항의 의무를 임의로 추정하지 않는다. SEMI·VDA·VDI·ASTM·SAE에 대해 생성형 연구 답변의 원자 주장별 인용 지지를 직접 채점하는 공개 규격, 공통 점수식, 의무 임계값을 찾았는가: **not found**. 이들 기관의 모든 유료 규격을 전수 검색한 것은 아니므로 부재를 증명한 것은 아니다. 제조업 특화 시험 규격을 향후 별도로 연결하되, 인용 정확성의 근거로 대신하지 않는다.

### 1.2 판정 단위의 계층을 제품 데이터 계약으로 만든다

우리 도서관에 제안하는 판정 대상은 '출처 링크가 맞는가'보다 세분화한 아래 여섯 단위다. 근거: Microsoft의 과정/시스템 구분, TREC의 질의 관련성 및 문장 지지 평가, NASA의 의도된 사용에 따른 수용 기준.

https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators ; https://trec.nist.gov/pubs/trec34/papers/Overview_rag.pdf ; https://standards.nasa.gov/node/263

| 평가 층 | 관측 단위 | 판정 입력 | 출력 |
|---|---|---|---|
| 검색 | 질의 × 문서 버전 | 질의의 의도와 문서 내용 | qrel 관련성 |
| 식별 | 인용 연결 × 원문 객체 | URL, ID, hash, 위치, 조회 권한 | resolve·fixity 성공/실패 |
| 의미 | 원자 주장 × 인용 근거 구간 | 고정된 주장, 원문, 필요한 상하 문맥 | E/P/N/C 및 사유 |
| 집합 | 원자 주장 × 실제 인용 집합 | 해당 주장에 붙인 모든 원문 | 완전 지지/부족/충돌 |
| 경험적 증거 | 주장 × 실험 실행군 | 측정값, 조건, 계산식, 오차, 대조군 | 검증 범위 및 독립성 |
| 결정 | 주장 × 결정 노드 개정 × 기준 시점 | 승인자 기록, 상태 전이, 판정 계약 | 채택/보류/폐기/재판정 |

예를 들어 '조건 K에서 R의 비용 절감이 관측되었다'와 'R은 배포 승인되었다'는 서로 다른 원자 주장이다. 같은 실험 보고서가 첫 주장에는 적절해도 두 번째에는 불충분할 수 있다. 이것은 가상 사례이며 실제 승인 사실이 아니다.

**조작적 정의(제안)**: 기준 시점에 허용되는 원문과 관련 조건만 제시받은 독립 판정자가 동일한 대상·단위·조건·양화·상태를 갖는 주장이 충분히 성립한다고 판단하면 지지된 인용으로 기록한다. 원문 자체가 틀렸는지는 별도의 검증 대상이다. 정책의 승인 여부는 실제 승인 기록으로 판정한다. 설계 근거: https://force11.org/info/joint-declaration-of-data-citation-principles-final/ ; https://trec.nist.gov/pubs/trec34/papers/Overview_rag.pdf ; https://standards.nasa.gov/node/263

### 1.3 결정 시점의 정보 집합과 출처 이력

기록 필드를 다음처럼 분리한다(제안).

- document_id / revision_id / content_hash: 자료의 개념 ID, 고정 개정 ID, 원문 동일성 확인용.
- valid_from / valid_to: 규칙·기준·문서의 유효 구간.
- published_at / ingested_at: 작성·공개와 사내 도서관 확보 시각의 구별.
- evaluated_at / as_of / mode: 평가 실행 시각, 질의의 기준 시각, 당시 재현인지 회고인지.
- concept_id / alias_revision / language: 구 용어 및 KO/EN 표현과 개념 연결.
- evidence_family_id: 원천 실험 또는 출처의 공통 가족. 복수 보고서가 같은 실행 로그를 재서술했으면 같은 가족.
- experiment_id / baseline_id / seed_set_id / unit / denominator / condition_id / verdict_revision: 측정과 승인 주장의 검증 조건.
- original_span / translation_span / offset_unit / parser_version: 원문, 번역, 위치 단위 및 파싱 버전.

근거 e가 기준 시각 t에 사용 가능하고 주장이 가리키는 조건과 맞는지 나타내는 무차원 이진 함수를 각각 A(e,t), V(e,c,t)로 둔다. 당시 재현 모드에서만 다음을 적용한다.

$$
I(e,c,t)=A(e,t)V(e,c,t).
$$

A=1은 그 시점에 해당 자료를 실제 확보·조회할 수 있었음을 뜻한다. V=1은 그 주장의 버전/조건에 적용 가능한 근거라는 뜻이다. 불명은 1로 간주하지 않고 상태를 별도 기록한다. 원문이 나중에 수정되었다면 실제 그 시점 스냅숏을 사용한다. 역사적 회고에서 후대 자료가 그 당시 사실을 입증하는 것은 허용할 수 있지만, 과거 의사결정자가 알고 있었다고 바꾸어 말하지 않는다. DataCite의 버전 연결 및 FORCE11의 고정성·세분성 원리를 적용한 내부 규칙이다. https://support.datacite.org/docs/versioning ; https://force11.org/info/joint-declaration-of-data-citation-principles-final/

동일 실험의 보고서가 세 편이어도 독립 반복 실험 세 번이라고 셀 수 없다. 보고서 수와 실험 가족 수를 별도로 표시하는 이유는 Cochrane의 연구 단위/보고서 단위 구별에서 가져온 것이다. 독립성 자체는 실험 설계와 원천을 확인해야 한다. https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05

### 1.4 UI·감사 산출물

제안: 사용자에게는 주장 옆 '완전 지지 / 일부 / 반박 / 자료 없음 / 옛 버전 / 미검토'를 표시하고, 누르면 원문 구간·단위·실험 조건·승인 기록을 펼친다. 평가자용 화면에는 답변 후보의 원문과 독립적으로 추출한 근거가 나란히 보이게 한다. 모델의 confidence는 사람 판정 색상과 구별한다. 문서 자체의 식별 성공, 실제 의미 관계, 인간 승인 세 이벤트를 한 상태로 축약하지 않는다. 출처의 해석 가능한 위치를 반환하는 구현 사례: https://docs.cloud.google.com/generative-ai-app-builder/docs/check-grounding ; https://platform.claude.com/docs/en/build-with-claude/citations ; 기록 관리 근거: https://www.archives.go.kr/next/newmanager/electronicConcept.do

## 2. (b) 벤더의 실제 지표 및 내부 공통 계측식

### 2.1 상용 API와 오픈 평가 도구의 차이

아래는 공식 문서에 명시된 기능 비교이지 제품 간 정확도 순위나 시장 보급률 조사 결과가 아니다. 벤더 문서는 변경 가능한 온라인 문서이므로 2026-11-29 조회 기준이다.

| 서비스·발행기관 | 입력 및 관측 단위 | 반환/실무 수치 | 주의할 차이 | URL |
|---|---|---|---|---|
| AWS Bedrock Evaluations, AWS, GA 발표 2025-03-20 | 질의·응답·검색 passage·인용 span과 reference, BYOI로 자체 RAG 응답 사용 | CitationPrecision·CitationCoverage 0–1; correctness, completeness, faithfulness 별도 | Coverage는 전체 검색 근거로 지지되는 정보 대비 실제 인용으로 지지되는 정보의 비율. 전 주장 분모의 엄격 recall 아님. | https://aws.amazon.com/about-aws/whats-new/2025/03/amazon-bedrock-rag-evaluation-generally-available/ ; https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-evaluation-metrics.html ; https://aws.amazon.com/blogs/machine-learning/evaluate-models-or-rag-systems-using-amazon-bedrock-evaluations-now-generally-available/ |
| Microsoft Foundry, Microsoft Learn | 질의·응답·context, retrieval qrels, 기대 응답 ground truth | 일반 RAG 평가 1–5 등급, 기본 pass 3; Groundedness Pro 이진(문서상 preview) | Groundedness는 context 기반, Response Completeness는 기대 응답 대비. 주장별 기존 인용의 정확성 분모와 다름. | https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators |
| Google Cloud Agent Search, Check Grounding | answer candidate + 제공된 facts + 메타데이터 | 전체 support 0–1, 선택적 주장별 점수 0–1, 인용 threshold 기본 0.6 | 현 문서에서 문장을 주장으로 처리; 부분 함의는 완전 지지 아님; 새로 찾은 근거와 기존 답변의 인용을 구별해야 함. | https://docs.cloud.google.com/generative-ai-app-builder/docs/check-grounding ; https://docs.cloud.google.com/gemini/enterprise/docs/reference/rest/v1/projects.locations.groundingConfigs/check |
| Anthropic Claude Citations, Anthropic | PDF, text, custom content 블록 | 원문 텍스트 및 문서·페이지·문자·블록 인덱스 | 정확한 원문 위치로 연결하는 기능이 곧 의미 지지의 인간 검증은 아님. PDF 이미지는 인용되지 않음. | https://platform.claude.com/docs/en/build-with-claude/citations |
| Ragas, 공개 라이브러리 문서 | 응답에서 추출한 주장, 검색 context | Faithfulness 0–1, 지지된 주장 수 / 전체 주장 수 | 실제 인용 연결은 이 점수의 필수 입력이 아님. | https://docs.ragas.io/en/v0.3.0/concepts/metrics/available_metrics/faithfulness/ ; https://github.com/vibrantlabsai/ragas/blob/main/src/ragas/metrics/collections/faithfulness/metric.py |
| Vectara HHEM, 벤더 제품 문서 | 검색 결과 대비 생성 요약 | factual consistency score 0–1, 초기 설정 0.5 권고 | 응답 수준의 모델 confidence, 인용 edge 정확성 아님. 내부 데이터에서 확률 보정 성능을 다시 시험해야 함. | https://docs.vectara.com/docs/hallucination-and-evaluation/hallucination-evaluation |

제품의 평가기는 LLM judge나 서비스 모델을 사용하는 구현이며, 공개 인간 정답과 동일한 것이 아니다. 각각의 모델 ID·프롬프트·임계값·API 버전·접근 범위·실행일·비용·지연을 묶어 기록한다. 사내 폐쇄 환경이라면 승인된 공개 시험 자료만 외부 API에 보내는 검증과, 사내 전체 자료를 로컬에서 검증하는 절차를 구분한다(운영 제안).

### 2.2 AWS coverage의 분모 차이 — 가장 중요한 현장 함정

AWS의 2025 GA 기술 글은 인용된 passage에 대한 faithfulness와 전체 검색 passage에 대한 faithfulness의 비를 coverage로 설명한다. 전체 검색 내용에 대한 지지 자체가 전혀 없으면 coverage를 적용 불가로 취급한다. 그러므로 1점이 응답의 모든 주장이 지지됨을 뜻하지 않는다. https://aws.amazon.com/blogs/machine-learning/evaluate-models-or-rag-systems-using-amazon-bedrock-evaluations-now-generally-available/

다음은 그 설명을 원자 주장 이진 인간 판정으로 옮긴 **분모 이해용 모형**이다. AWS의 비공개 judge를 복제했다는 뜻이 아니다.

$$
F_{\mathrm{all}}={1\over N}\sum_{i=1}^N H(c_i,T),\qquad
F_{\mathrm{cite}}={1\over N}\sum_{i=1}^N H(c_i,C_i).
$$
$$
\mathrm{Cov}_{\mathrm{relative}}={F_{\mathrm{cite}}\over F_{\mathrm{all}}},\quad F_{\mathrm{all}}>0.
$$

N은 인용이 필요한 사실 주장 수, T는 전체 검색 근거, C_i는 실제 주장 i에 붙인 근거 집합, H는 주어진 자료가 주장 전체를 지지하면 1, 아니면 0인 판정이다. 모든 점수는 무차원이다. C_i가 T의 부분집합이며 일관된 판정이고 근거 충돌이 없다는 단순화 조건에서 상대 coverage는 0–1이다. 실제 judge의 구현·충돌·정규화 방식은 별도로 검증해야 한다.

가상의 답변에 10개 주장이 있고 검색된 자료로 지지되는 것은 4개, 그 4개에만 정확한 인용을 달았다고 하자. 그러면 F_all=4/10, F_cite=4/10, 상대 coverage=1, 엄격 인용 완전성=0.4다. 나머지 6개 주장이 근거 없음이라는 문제는 그대로 남는다. 전체 검색 근거의 지지 수가 0이면 상대 coverage는 NA이지 0 또는 1이 아니다. 반면 N>0일 때 엄격 완전성은 0이다. 위 숫자는 가상 산술 예제이며 AWS 제품 실측값이 아니다.

AWS 문서의 BYOI 구조는 검색 전체 근거와 인용된 부분을 함께 제공하도록 되어 있다. K104도 raw retrieval 결과와 actual citation edge를 별도 저장할 필요가 있다. 단, judge가 해당 원문에서 답변에 사용된 것으로 추정한 것과 생성 모델이 실제로 그 원문을 이용한 인과 관계는 별개다. 후자를 확인하려면 근거 제거/교체 실험 등 별도 검증이 필요하다. 실제 내부 인과 실험 결과: not found.

### 2.3 Google과 Anthropic에서 가져올 API 설계

Google의 Check Grounding은 지원 여부를 문장 수준으로 판단하며 전체 support score는 지지 문장의 비율을 대략적으로 반영한다. API의 score는 confidence에 해당하므로 우리의 정확한 사람이 계산한 비율과 동일하지 않다. citationThreshold 0.6은 어떤 근거를 연결할지의 기본 설정이며, 품질 합격률 60% 또는 원자 주장 정답 확률 60%라는 의미가 아니다. Google 문서는 더 높은 threshold에 대해 보다 적고 강한 근거가 반환되는 경향을 설명한다.

실제 응답 필드에서 가져올 항목은 claimText, citationIndices, startPos, endPos, groundingCheckRequired, score, chunkText다. startPos/endPos는 UTF-8 **바이트** 위치이며 문자 개수가 아니다. Anthropic의 평문 인용은 문자 인덱스, PDF는 1부터 시작하는 페이지 번호, custom content는 블록 인덱스이고 각 끝은 exclusive라고 설명한다. https://docs.cloud.google.com/gemini/enterprise/docs/reference/rest/v1/projects.locations.groundingConfigs/check ; https://platform.claude.com/docs/en/build-with-claude/citations

따라서 한영 파서 검증의 필수 회귀 사례(제안)는 한글과 영어가 섞인 동일 문자열의 위치 재현이다. 예를 들어 UTF-8의 '한A'에서 'A'의 0-based 바이트 범위는 [3,4), 유니코드 코드포인트 범위는 [1,2)다. 단위가 섞인 저장소에서는 원문과 일치하는 구간을 잃는다. PDF 표·스캔 이미지·그래프 경로의 경우 원문 위치를 별도 selector로 저장한다. 텍스트 API만으로 그림이나 표 구조의 사실 지지까지 보장된다는 근거: not found.

Google은 주장의 근거를 새로 찾아 연결할 수 있으므로 기존 답변을 검증할 때는 C_i만 전달하는 모드와 전체 T를 전달하는 모드를 구별한다. 실제 링크가 틀렸는데 전체 context에 올바른 구간이 있다는 이유로 citation correctness가 1이 되어서는 안 된다. 반대 방향도 구별한다. 이 구분은 위 API 입출력에 근거한 내부 시험 설계다.

### 2.4 NIST TREC의 실제 운영 지지 판정식

Shivani Upadhyay, Nandan Thakur, Ronak Pradeep, Nick Craswell, Daniel Campos, Jimmy Lin, TREC 2025 proceedings (NIST SP 1344), Overview of the TREC 2025 Retrieval Augmented Generation (RAG) Track, §3.3, pp. 8–9, 표 11–12 및 그림 8. https://trec.nist.gov/pubs/trec34/papers/Overview_rag.pdf ; https://trec.nist.gov/pubs/trec34/index.html

2025 행사에서는 사람 및 자동 판정에서 문장–인용 구간의 완전·부분·무지지를 평가한다. 비용과 시간 제약 때문에 공식 인용 평가는 첫 번째 또는 가장 높은 순위의 인용에 집중한다. 이 관측 단위는 모든 인용을 검증하는 일반 보고서와 다르다.

문장 a_i의 평가 대상으로 선정된 인용 d_i에 대해 s_i=1(완전), 0.5(부분), 0(무지지), 무인용은 0. 평가 대상 답변 문장 수 n, 인용이 있는 평가 대상 문장 수 m일 때 첫 인용 방식에 해당하는 식은 다음과 같다.

$$
P_w={\sum_i s_i\over m},\qquad
R_w={\sum_i s_i\over n}.
$$

단위는 0–1 가중비. n 및 m은 문장/인용 건수다. m=0인 precision은 내부 구현에서 NA로 기록하고 실제 NIST의 평가 도구가 사용하는 특수값 처리와 구분한다. 예를 들어 완전 1건, 부분 1건, 무인용 1건이면 P_w=1.5/2=0.75, R_w=1.5/3=0.50이다. 이는 공개 overview p.9의 예와 같은 산술이다. 2024 행사 안내는 인용이 필요 없는 일반 문장 여부도 별도로 평가한다고 설명한다. https://trec-rag.github.io/annoucements/evaluation/

**전이 한계:** 0.5는 해당 행사에서 선택한 점수 가중치이지 '반만 입증된 수치'가 공학적으로 안전하다는 의미가 아니다. TREC의 첫 인용 방식은 여러 근거의 공동 지지, 뒤쪽 인용의 반박·중복·무관성을 놓칠 수 있으므로 K104에서는 저비용 보조 지표로만 사용한다.

### 2.5 제품 공통 계약 — 원자 주장 완전성과 연결 정확성

선행 보고서의 개념을 실무 스코어카드로 옮긴 제안이다. 대시보드에서는 아래 레이블과 분모가 항상 보이게 한다.

| 코드 | 의미 | 예시(모두 가상) | 엄격 지지 |
|---|---|---|---|
| E | 완전 지지 | 정확한 버전·단위·조건의 결과가 해당 원문에 있다. | 1 |
| P | 부분 지지 | 개선 방향은 있으나 주장한 모든 조건의 증거는 없다. | 0 단독, 충분 집합의 일부면 기여 |
| N | 불충분/무관 | 검색 관련성은 있지만 주장을 지지하지 않는다. | 0 |
| C | 반박 | 같은 조건의 원문은 증가인데 답변은 감소라 한다. | 0 |
| X | 해결되지 않은 충돌 | 같은 적용 범위에 지지와 반박 자료가 남아 있다. | 0 |
| M | 미인용 | 사실 주장에 인용이 없다. | 0 |
| U | 확인 불가 | 권한 없음·깨진 위치·원문 미보존. | 0, 검증불가 별도 |
| V | 시점/범위 부적합 | 현재 버전의 승인으로 과거의 미승인 결정을 서술. | 0 |
| NA | 검증 비대상 | 문서 구성 설명·제안·질문. | N에서 제외 |

원자 주장은 사람이 독립적으로 정하거나 모델 분해를 사람이 확인한다. 원문의 조건·단위·시점·부정·불확실성·양화사를 지우지 않는다. 조건부 규칙의 전건과 후건을 잘못 분리해 무조건적 사실로 바꾸지 않는다. 여러 독립 출처가 공동으로 필요한 주장은 구성 근거 각각을 연결한다. 출처 간 충돌은 기록하고 결정권자에게 전달한다. 지침 근거: https://trec.nist.gov/pubs/trec34/papers/Overview_rag.pdf ; https://docs.cloud.google.com/generative-ai-app-builder/docs/check-grounding ; https://doi.org/10.1111/jels.12413

정의: 평가 가능한 모든 인용 필요 주장 수 N, 실제 주장–인용 연결 총수 L(동일 claim_id, document_revision, passage_id의 정확한 중복을 하나로 세고 중복률 별도), C_i의 집합 판정 S_i, 실제 연결 j가 완전 지지하거나 최소 충분 근거 집합에 기여할 경우 B_ij=1, 나머지 0. 엄격 집합 지지 G_i=1은 허용 가능한 C_i가 주장 전체를 지지하고 해소되지 않은 충돌이 없을 때이다.

$$
R_c={\sum_{i=1}^N G_i\over N},\qquad
P_c={\sum_{i=1}^N\sum_{j\in C_i}B_{ij}\over L},\qquad
F_{1,c}={2P_cR_c\over P_c+R_c}.
$$

정확성의 B 규칙은 사전 고정한다. 이 보고서는 전체 주장의 충분 집합을 이루는 실제 기여 연결을 인정하는 **엄격 공동 지지 기여** 규칙을 채택한다. 단독 P는 정확성 분자에 넣지 않는다. E 인용이 존재하더라도 다른 독립적인 완전 지지 인용을 자동으로 중복 오류로 보지 않는다(중복 또는 과잉 근거는 별도 계측). 집합이 충분하지 않은 유의미한 부분 지지는 진단용 별도 점수에서만 인정한다. L=0이면 P_c=NA이며 R_c는 N>0이면 0이다. N=0은 비대상 응답이며 R_c=NA. 정의된 두 점수가 모두 0일 때 F1=0; NA가 하나라도 있으면 F1=NA.

별도 보고:

$$
r_{\mathrm{missing}}={n_M\over N},\quad
r_{\mathrm{contradiction}}={n_C+n_X\over N},\quad
r_{\mathrm{unverifiable}}={n_U\over N},\quad
r_{\mathrm{version}}={n_V\over N}.
$$

n_k는 최종 집합 레이블 k의 개수이며 무차원 비율이다. 복수 원인 플래그는 별도 표로 보존하므로 최종 분류 하나로 가려지지 않는다. 비율을 100배 하면 %; 두 비율 차이의 100배는 퍼센트포인트(pp). 이 규칙과 임계값은 ISO가 정한 것이 아니고 TREC와 벤더의 구분을 바탕으로 선택한 K104 운영 계약이다.

또한 안전성 보조지표로 유효한 반박 근거를 가진 주장 집합 K에 대해 자동 판정이 지지로 통과시킨 건수 FP_K를 분자로 둔다.

$$
\mathrm{FAR}_{K}=FP_K/|K|.
$$

실무에서는 C/X/V를 각각 집계하며 테스트 표본 0건이면 NA다. 중요한 결정의 낮은 평균 오류율보다 이러한 오통과 여부를 직접 보는 이유는 NIST 위험관리 권고의 적용이다. https://doi.org/10.6028/NIST.AI.600-1

### 2.6 검색 품질과 근거 지지는 별개 정답지로 관리

Microsoft Foundry의 Document Retrieval은 명시적인 relevance ground truth(qrels)를 요구하며, Retrieval은 qrels가 없는 경우에도 모델 judge의 관련성 평가를 제공한다. 이와 별도로 Groundedness 및 Response Completeness가 있다. https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators

우리 qrel은 질의–문서 버전에 0(무관), 1(배경), 2(부분 관련), 3(직접 관련)이라는 자체 등급을 붙이는 것으로 시작한다. 이는 벤더의 특정 등급 정의를 복제한 것이 아니다. 과거 용어 질의에서 당시 문서와 현재 문서가 모두 관련될 수 있지만, 둘 다 같은 시점의 주장에 적합한 증거는 아니다.

$$
\operatorname{DCG}@k=\sum_{r=1}^k{2^{g_r}-1\over\log_2(r+1)},\qquad
\operatorname{nDCG}@k={\operatorname{DCG}@k\over \operatorname{IDCG}@k}.
$$

g_r는 순위 r의 등급, k는 검색 결과 깊이(건수), IDCG는 해당 qrel을 이상적인 순서로 정렬한 DCG. IDCG=0이면 NA 규칙을 사전에 정한다. 무차원. 식은 gain 및 log discount를 사용하는 선택이며 공식 TREC qrel gain 체계와 다른 경우 결과를 혼합하지 않는다. 원전: Kalervo Järvelin, Jaana Kekäläinen, 2002, ACM Transactions on Information Systems, Cumulated gain-based evaluation of IR techniques, https://doi.org/10.1145/582415.582418 ; 실제 TREC 검색/인용의 분리: https://trec.nist.gov/pubs/trec34/papers/Overview_rag.pdf

qrel 판정자는 인용 연결 정답지를 먼저 보지 않고 문서 관련성을 평가한다. claim–evidence 판정자는 답변 생성 모델의 이름과 검색 점수·다른 평가자의 판정을 보지 않는다. 이렇게 두 사람 판정 파일을 분리하되 질의·문서의 고정 ID로 연결한다. 이는 독립 측정 설계 제안이며, TREC 2024가 자동 예측을 보여 준 평가와 보여 주지 않은 평가를 별도 배포한 점과 부합한다. https://trec.nist.gov/data/rag2024.html

## 3. (c) 현장에서 보고된 수치 — 무엇을 수치로 해석할 수 있는가

### 3.1 기본 설정값과 실측 결과를 분리

| 수치 | 의미와 분모 | 측정 조건/근거 성격 | 전이 여부 | URL |
|---|---|---|---|---|
| 0–1, 기본 0.6 | Google citationThreshold; 근거 반환용 confidence 기준 | API 설정값, 정확도 결과 아님 | 사내 개발 데이터로 재설정 | https://docs.cloud.google.com/generative-ai-app-builder/docs/check-grounding |
| 0–1 | Google 전체 및 선택적 주장별 지지 점수 | 모델 기반, 전체 점수는 지지 비율을 근사 | 직접 동일한 R_c로 대체 불가 | https://docs.cloud.google.com/gemini/enterprise/docs/reference/rest/v1/projects.locations.groundingConfigs/check |
| 1–5, 기본 통과 3 | Microsoft 일반 RAG judge 등급 및 pass threshold | 응답별 서열척도; 3/5를 사실의 60%가 참으로 읽지 않는다. | 모델·프롬프트·자료를 고정한 시험 필요 | https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators |
| 0–1, 초기 0.5 | Vectara factual consistency score 및 초기 설정 | 검색 결과에 대한 생성 요약 일관성 모델의 점수 | 자체 보정 필요 | https://docs.vectara.com/docs/hallucination-and-evaluation/hallucination-evaluation |
| 0–1 | AWS citation precision/coverage | 각각 모델 판정과 상대 coverage; 0 분모의 처리 주의 | 엄격 원자 지표와 함께만 사용 | https://aws.amazon.com/blogs/machine-learning/evaluate-models-or-rag-systems-using-amazon-bedrock-evaluations-now-generally-available/ |
| 1 / 0.5 / 0 | TREC 완전/부분/무지지 가중치 | 실제 shared task의 가중 점수 규약 | 부분 지지 보조 지표로만 적용 | https://trec.nist.gov/pubs/trec34/papers/Overview_rag.pdf |

한영 제조 시뮬레이션 조건·버전·정량 측정까지 포함했을 때 각 벤더의 권장 operating point, 실제 calibration curve, 음성 오통과율 및 비용–정확도 최적점: not found. 벤더의 기본값은 우리에게 주어진 수용 계약이 아니다.

### 3.2 공공 비교 평가: NIST TREC 2025

해당 overview의 표 11은 사람 판정, 표 12는 자동 판정(GPT-OSS 120B라고 본문과 표 설명에서 기술)의 17개 narrative에 대한 결과다. 사람 판정된 여러 제출 run에서 점수가 넓게 분포한다. 아래 값은 원문 표에서 발췌한 실제 결과이며 K104 측정이 아니다.

| 제출 run (task) | 사람 P_w | 사람 R_w | 자동 P_w | 자동 R_w | 출처 |
|---|---:|---:|---:|---:|---|
| no-llm-refined, WING-II (AG) | 0.8435 | 0.8435 | 0.9522 | 0.9522 | https://trec.nist.gov/pubs/trec34/papers/Overview_rag.pdf |
| bm25-rz7b-2025a, ii_research (RAG) | 0.7792 | 0.7635 | 0.9298 | 0.9189 | https://trec.nist.gov/pubs/trec34/papers/Overview_rag.pdf |
| genSubQ_merge, uogTr (RAG) | 0.0294 | 0.0285 | 0.0902 | 0.0878 | https://trec.nist.gov/pubs/trec34/papers/Overview_rag.pdf |

사람 결과의 위 세 사례 범위는 P_w 0.0294–0.8435, R_w 0.0285–0.8435다. 이것은 선택한 세 run의 범위이며 모든 기업의 성능 범위가 아니다. AG는 고정 검색 근거를 제공하는 생성 과제, RAG는 검색까지 포함한 과제라 직접 시스템 우열 비교의 범위를 주의해야 한다. https://trec-rag.github.io/trec25/

위 표에서 자동과 사람의 차이를 계산하면 bm25-rz7b-2025a의 precision은 +15.06 pp, recall은 +15.54 pp이고 no-llm-refined의 두 지표 차이는 +10.87 pp다. 따라서 순위 경향이 유사하더라도 절대 점수 합격선을 자동값에 그대로 적용해서는 안 된다는 검산이 된다.

Fig. 8의 표기상 가중 precision의 Kendall τ는 run 수준 0.832, topic 평균 0.634, 전체 질의–run 0.608, 가중 recall은 각각 0.856, 0.659, 0.629이다. 다만 본문·그림 캡션은 GPT-OSS 120B, 산점도 x축 추출 표기는 20B로 불일치한다. 이 표기 문제 때문에 Fig.8 숫자를 특정 모델 버전의 확정 성능이라고 단정하지 않으며, 표 11–12의 비교를 우선 사용한다. Kendall τ는 순위 연관 척도이지 사람과 개별 인용의 일치율이 아니다. 해당 페이지 추가 스크린샷 조회에 실패했으므로 그림 표기 확인에는 추출 텍스트를 사용했다. https://trec.nist.gov/pubs/trec34/papers/Overview_rag.pdf

### 3.3 실제 전문 서비스의 독립 검증: 법률 연구 도구

Varun Magesh, Faiz Surani, Matthew Dahl, Mirac Suzgun, Christopher D. Manning, Daniel E. Ho (2025), Hallucination-Free? Assessing the Reliability of Leading AI Legal Research Tools, Journal of Empirical Legal Studies 22(2), 216–242. https://doi.org/10.1111/jels.12413 ; https://nlp.stanford.edu/~manning/papers/Magesh-Hallucination%E2%80%90Free-2025.pdf

이 논문은 상용 Lexis+ AI, Westlaw AI-Assisted Research, Ask Practical Law AI의 실제 응답을 202개 질의로 사전등록 평가했다. 일반 GPT-4보다 환각이 줄어드는 경우가 있었지만 상용 제품에서도 질의 대비 환각이 17–33% 발생했다. 연구에서 판정하는 최종 응답 분류에는 틀린 내용뿐 아니라 권위 자료를 잘못 적용한 경우가 포함된다. 이는 인용 연결 단위의 오류율이 아니다. 연구 표본은 일부러 어려운 실무형 질의 등을 포함했고 제품의 현재 성능이나 자연 유입 질의의 발생률을 추정한 것은 아니다.

동 논문의 §5 판정자 검증은 모델·질의 유형으로 층화한 48개 응답을 독립 제4평가자가 기존 라벨 없이 다시 검토하여 최종 응답 범주에서 관측 일치 85.4%, Cohen κ=0.77을 보고했다. 전체 데이터는 202개 질의이고 48은 재주석 응답 표본이다. 특히 뒤집힌 판결을 현재 권위로 제시하는 문제를 부적절한 grounding으로 분류한 점은 버전 그래프의 구판 적용 문제와 비슷하다. 현재 채택된 결정과 폐기된 결정을 구분해야 한다는 K104 권고를 지지하지만, 법률의 오류율을 제조 분야로 그대로 옮기지는 않는다.

법률 연구의 사례는 제품 도입 이후에도 별도 검증이 필요하다는 독립 증거다. 제조 현장에 동일한 설계로 비교한 상용 도구의 독립 수치, 한영 시뮬레이션 인용 검증에 한정된 산업 현장 실패율: not found.

### 3.4 수치의 전이 가능성: 소프트웨어 품질과 공학 검증의 간극

제안: 수치를 사내 허용 기준에 쓰려면 최소한 다음 항목을 확인한다.

| 비교해야 할 항목 | 외부 자료가 보장하는 범위 | 사내 재검증 |
|---|---|---|
| 언어 | TREC RAGTIME 2025는 영어·아랍어·중국어·러시아어, 2026은 영어·스페인어·중국어·러시아어 | KO→KO, EN→EN, KO→EN, EN→KO 네 방향 분리 |
| 자료 종류 | MS MARCO 웹 텍스트 또는 RAGTIME 뉴스, 상용 법률 질의 | 수치 표, 그래프 경로, CAD/실험 결과, 규칙 조건, 상태 전이 |
| 답변 범위 | TREC 평가에는 인용된 문장의 일부 인용을 표집하는 방식 | 모든 핵심 원자 주장과 실제 연결 확인 |
| 상태 | 벤더 API 기능, 임계값 및 특정 당시 실험 | 모델/프롬프트/파서 개정마다 동결된 회귀 시험 |
| 외부 검증 | 일반 자료와의 의미 일관성 또는 제품 응답 오류 | 물리 측정이나 실제 채택 계약 충족의 독립 검증 |

근거: https://trec-ragtime.github.io/2025.html ; https://trec-ragtime.github.io/ ; https://trec.nist.gov/pubs/trec34/papers/Overview_rag.pdf ; https://doi.org/10.1111/jels.12413 ; https://standards.nasa.gov/node/263

실험 결과의 수치가 원문과 일치해도, 독립적인 현실 실험이 부족한 경우 물리 정확성을 보증하지 않는다. 예컨대 시뮬레이션의 측정 결과를 올바르게 인용했다는 점과 실제 공정의 성능이 검증되었다는 점을 별도 상태로 둔다. NASA의 프로그램/프로젝트별 acceptance 기준은 이 두 층을 분리하는 데 참고할 규격이며 해당 프로젝트가 NASA 인증을 받았다는 뜻은 아니다.

## 4. (d) 공개 검증 자료 — 현장 관행에 가까운 독립 인간 판정

기존 원문에서 이미 다룬 AIS·ALCE·FEVER 등은 추가 설명하지 않는다. 이번에는 공공 shared task 및 산업 조직이 제공한 자료를 우선한다.

### 4.1 자료 목록 및 이용 조건

| 자료/발행 주체 | 인간 판정 및 음성 | 공개 위치 | 접근/권리·한계 |
|---|---|---|---|
| NIST TREC 2024 RAG Track (코디네이터 Ronak Pradeep, Nandan Thakur, Jimmy Lin, Nick Craswell, TREC 2024) | 검색 qrels, nugget, 문장과 인용 구간의 완전/부분/무지지, 자동 예측 표시 여부를 분리한 사람 판정 | https://trec.nist.gov/data/rag2024.html ; https://trec.nist.gov/data/rag/final.citation_judgments_without_prediction.20241025.jsonl | 공개 목록 및 JSONL URL 확인. 원문 MS MARCO 별도 다운로드 및 권리 제한. 공식 채점은 문장당 인용 하나 중심. 전체 JSONL을 다운로드해 내용·분포를 검산하지는 않음. |
| NIST TREC 2025 RAG Track, Upadhyay et al., TREC 2025 proceedings | 사람 support 평가의 완전/부분/무지지와 자동 비교 실측 | https://trec.nist.gov/pubs/trec34/papers/Overview_rag.pdf ; https://trec.nist.gov/data/rag2025.html | 공식 데이터 페이지에서 test topics, qrels, nuggets 확인. 해당 페이지에 2025 인용별 인간 정답 파일 직접 링크는 not found. 표의 결과만으로 pair별 재현 불가. |
| NIST TREC RAGTIME 2025 (Lawrie, MacAvaney, Mayfield, Soldaini, Yang, Yates, TREC 2025) | 다언어 보고서의 per-run annotations(인용 correctness 및 nugget), 관련성 판정 | https://trec.nist.gov/data/ragtime2025.html ; https://trec-ragtime.github.io/2025.html ; https://huggingface.co/datasets/trec-ragtime/ragtime1 | 문서 데이터 카드에 Apache-2.0 표시. 원 뉴스 및 번역 재배포 권리 별도 확인. 등록이 필요한 원래 행사 서비스와 공개 자료 구분. 영어 출력, 한국어 없음. |
| RAGTruth, Niu, Wu, Zhu, Xu, Shum, Zhong, Song, Zhang (2024, ACL) — NewsBreak/University of Illinois Urbana-Champaign | 약 18,000개의 응답에 사람의 응답/단어 span 수준 환각 주석, 근거 부재·모순 등 음성 | https://aclanthology.org/2024.acl-long.585/ ; https://github.com/ParticleMedia/RAGTruth/blob/main/README.md | 저장소 MIT 표기 https://github.com/ParticleMedia/RAGTruth/blob/main/LICENSE ; 원천 뉴스 등 제3자 권리의 상업적 재배포 범위는 별도 확인. 정확한 기존 인용 edge 골드는 아님. |
| Legal RAG 평가, Magesh et al. (2025, JELS) | 실제 전문서비스 응답에 correctness/groundedness 사람이 주석하고 실패 및 반례 포함 | https://doi.org/10.1111/jels.12413 ; https://huggingface.co/reglab | 논문 Data Availability가 질의·출력·라벨 제공과 무작위 50% 유보를 설명. 논문 CC BY-NC. 개별 데이터셋 라이선스 및 모든 원문 passage 권리: not found. 쌍별 근거 집합 gold로 바로 사용하기보다 응답 수준 외부 검증. |

TREC RAG corpus v2.1은 10,960,555개 문서 및 113,520,750개 segment로 배포된다. 배포 파일은 각각 28.1 GB, 25.1 GB로 공지되었다. 버전 2.1에서 중복 문서를 정리한 것은 고정된 구간 ID의 비교 가능성에 관련 있다. https://trec-rag.github.io/annoucements/2024-corpus-finalization/

**접근과 사용권 주의:** MS MARCO 및 ORCAS의 공식 조건은 비상업적 연구 목적을 명시하고 원문 권리를 모두 보유하지 않을 수 있음을 알린다. 회사 제품의 평가/학습에 무조건 허용된다고 해석하지 말고 사용 범위를 검토한다. https://microsoft.github.io/msmarco/Submission.html . RAGTIME1 카드의 라이선스와 원천 기사 자체의 권리를 별개로 확인한다. NIST 인간 판정 파일 및 재배포 자료의 개별 권리 전수 확인: not found. 출처의 공개 다운로드 가능 여부와 상업적 재이용 허락은 동일하지 않다.

### 4.2 NIST 2024의 인용 평가 파일을 독립성 검증에 우선 사용

NIST 공식 배포 페이지에는 아래 세 가지 조건이 명시되어 있다.

- final.citation_judgments_with_prediction.20241025.jsonl : 평가자에게 자동 판정 예측을 보임.
- final.citation_judgments_without_prediction.20241025.jsonl : 예측을 보여주지 않음.
- final.citation_judgments_Webassess.20241031.jsonl : 예측 미표시, 일부 문장의 복수 인용에 대한 추가 판정 가능하나 공식 점수에는 해당 추가 평가를 사용하지 않음.

직접 출처: https://trec.nist.gov/data/rag2024.html ; https://trec.nist.gov/data/rag/final.citation_judgments_without_prediction.20241025.jsonl

따라서 독립성을 중시하는 K104 외부 시험은 without_prediction을 우선하고, with_prediction은 앵커링 또는 작업보조 효과의 별도 진단으로 사용한다. 동일 쌍인지 확인하지 않은 채 두 파일의 라벨을 서로 독립 반복으로 계산하지 않는다. Webassess는 추가 연결 검증 후보이며 이번 조회는 타임아웃되었다. 실제 파일의 필드, 레이블별 개수, 완전한 원문 복원 및 각 레코드의 독립 주석자 수는 이번에 확인하지 못했으므로 not found로 둔다. without_prediction 파일의 URL 접근은 확인했지만 레코드 본문이 검색 도구에 노출되지 않았다. 가상의 필드를 실제 schema라고 쓰지 않는다.

공개 원문과 대응 구간을 복원한 뒤, 파일 digest, query ID, run ID, sentence ID, citation ID 및 원래 레이블을 동결하고 원래 평가 코드를 별도로 재현한다. 필요한 자료만 인용/검색해 평가할 수 있도록 원문 권리를 확인한다. 이는 운영 절차 제안이다.

### 4.3 RAGTIME과 RAGTruth에서 추가할 검증

RAGTIME1 문서 데이터 카드에는 2021-08-01~2024-07-31 기간의 Common Crawl News, 언어별 1,000,095개 문서 및 합계 4,000,380개(22.4 GB), 번역 데이터 제공이 명시된다. 2025년 공식 NIST 데이터 페이지는 relevance judgment와 per-run annotation을 별개로 연결한다. 이는 한영 도서관의 다언어 평가 구조를 참고하기에 유용하다. 단 한국어는 포함되지 않으므로 이 자료만으로 KO↔EN 인용 평가기의 합격을 주장할 수 없다. https://huggingface.co/datasets/trec-ragtime/ragtime1 ; https://trec.nist.gov/data/ragtime2025.html ; https://trec-ragtime.github.io/2025.html

RAGTruth 공개 README는 response.jsonl의 id, source_id, response, labels(시작·끝 위치, 오류 유형 및 주석), split, quality와 source_info.jsonl의 source_id, task_type, source_info를 설명한다. 원천과 응답을 source_id로 결합할 수 있다. implicit_true는 context에 없지만 사실일 수 있는 정보를 따로 표시한다. 따라서 외부 진실성과 주어진 근거의 충분성을 혼동하지 않는 테스트에 유용하다. 그러나 원래 표시된 환각 span은 특정 인용 연결의 정확성 정답과 같지 않다. 원래 부정 예제와 지지된 passage를 새롭게 연결할 경우 독립 사람 검토를 추가한다. https://github.com/ParticleMedia/RAGTruth/blob/main/README.md ; https://aclanthology.org/2024.acl-long.585/

### 4.4 산업 자료에서 가져올 하드 네거티브 유형(제안)

| 음성 유형 | 변형 방법(실제 출처가 아닌 합성 시험) | 바른 판정 |
|---|---|---|
| 오래된 승인 | 용어는 같되 폐기 또는 보류된 노드가 현재 채택되었다고 주장 | V 또는 같은 범위이면 C |
| 시간 역전 | 승인 시점 이후 생성된 근거를 당시 결정에 달기 | V |
| 단위·분모 혼동 | %/pp, 틱/초, 전체 작지/완료 작지, 평균/모든 시드 교체 | C 또는 P |
| 조건 확대 | 특정 판·레시피·운전 범위의 측정을 모든 판에 적용 | P/N |
| 관련되지만 지지하지 않음 | 검색 관련성이 높은 동일 공정의 다른 실험 | N |
| 반박을 인용 | 원문은 비용 증가, 답변은 감소 | C |
| 보고서 반복 인용 | 같은 실험을 재서술한 세 보고서를 세 독립 실험이라고 주장 | C/N |
| 인용 생략 | 검색 자료엔 충분한 답이 있지만 연결 없음 | M |
| 접근 실패 | 실제 URL은 있으나 원문 버전/구간을 재현 불가 | U |
| 미해결 상태 과장 | 미해결 가설을 입증된 인과효과로 변경 | C/P |
| 교차언어 함정 | not/only/unless, 이상·초과 및 한영 구 용어 의미 변형 | C/P/V |

근거로 삼은 외부 원칙: https://force11.org/info/joint-declaration-of-data-citation-principles-final/ ; https://doi.org/10.1111/jels.12413 ; https://docs.cloud.google.com/generative-ai-app-builder/docs/check-grounding ; https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05

한영 제조·물류 버전 그래프, 조건부 규칙, 실제 수치 및 불확실성, 승인 상태를 모두 갖춘 공개 인간 주석 claim–passage pair corpus: **not found**. 이 공백은 사내 gold 구축이 필요하다는 결론이지 데이터가 절대 존재하지 않는다는 증명은 아니다.

## 5. (e) 재현 가능한 비교 계획: 외부 검증, 회귀 시험, 실제 held-out

### 5.1 두 종류의 비교를 구분한다

A. 평가기의 정확성: 입력 답변과 인용 연결, 원문 버전·주장 경계를 고정한다. 자동 평가기의 레이블 및 집계 점수를 독립 인간 gold와 비교한다. 같은 답변에 대해 지표만 바꾸어 실제 답변 품질이 개선되었다고 주장하지 않는다.

B. 제품의 품질: 같은 질의와 코퍼스 snapshot을 고정하고 현재 인용 시스템과 개선 시스템의 답변을 블라인드로 제시한다. 사람이 독립 판정한 R_c, P_c, 필수 답변 충족률, 핵심 오류를 비교한다. 자동 평가기가 A를 통과했더라도 B에서 실제 답변을 별도로 사람 검토한다.

이 분리의 근거는 NIST의 retrieval/RAG/support 평가와 Microsoft의 process/system 평가, Cochrane의 독립 추출 지침이다. https://trec.nist.gov/pubs/trec34/papers/Overview_rag.pdf ; https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators ; https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05

| 팔 | 방법 | 목적 |
|---|---|---|
| B0 | 기존 도서관 또는 URL 존재 검사: 링크가 있으면 통과 | 쉽게 얻는 거짓 안심의 하한 기준선 |
| B1 | TREC 첫 인용 3단계 방식 또는 고정 NLI/LLM judge의 문장 지지 | 저비용 벤더·공개 도구 기준선 |
| B2 | 전체 검색 context에 대한 Ragas faithfulness 또는 AWS 상대 coverage와 동일 계열 보조 진단 | 검색 근거 부족과 실제 인용 실패 구분 |
| C1 | 동결 원자 주장, 모든 실제 인용 edge, 조건·버전·원천 실험 가족·승인 근거 검사, 엄격 R_c/P_c | 내부 제안 후보 |
| H | 독립 사람 판정 2명, 조정자, 고정 gold | A의 비교 대상, B의 품질 판정 |

B1을 자동화할 경우 모델 및 임계값·버전을 명시하고 TREC 원래의 사람이 판정하는 수식 구현과 별도 이름을 쓴다. B2는 R_c/P_c의 대체품이 아니다. C1에서 고위험 예외를 사람에게 넘기는 경우 자동 통과율과 이관률도 기록한다. 실제 운영 환경의 비용·지연·판정 정확도를 함께 계측한다. 사내 베이스라인의 현재 점수: not found.

### 5.2 주석자 운영 및 합의

Cochrane v6.5 Ch.5의 중요 추출 독립 중복과 Magesh et al.의 독립 블라인드 재주석을 근거로 다음을 제안한다. 출처: https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05 ; https://doi.org/10.1111/jels.12413

1. 개발용으로 고정된 질문 가족 및 claim–evidence를 두 판정자가 같은 문서 버전에서 독립적으로 읽는다. 한 명은 공정/시뮬레이션 지식, 한 명은 평가 방법 및 이중언어 검증 역량을 갖추도록 한다.
2. 모델 이름, 자동 판정, 다른 평가자의 판단을 숨긴다. 질문–문서 qrel은 먼저 따로 판정한다.
3. 사실 주장 경계가 불명확하면 분해 자체의 이견을 별도로 남긴다. 확정 claim_id 기준으로 인용 지지 합의를 계산한다.
4. 원문 문맥, 부정어·수치·분모·비교군·조건·버전·효력·측정인지 제안인지 확인한 근거 사유를 남긴다.
5. 조정 전 원본 두 라벨 및 혼동표를 보존한다. 불일치는 제3판정자가 문서화한 근거로 해소하며 근거 부족이면 U/X 상태로 남길 수 있게 한다.
6. 합의 수준이 낮으면 정답지 자체의 문제로 보고 지침을 고친다. 이미 개봉한 held-out을 다시 튜닝 데이터로 쓰지 말고 새 holdout을 확보한다.

두 판정자의 동일한 레이블 집합에서 Cohen (1960, Educational and Psychological Measurement) 식:

$$
p_o={1\over M}\sum_{j=1}^M \mathbf 1[y_{1j}=y_{2j}],
\quad p_e=\sum_{\ell}p_{1\ell}p_{2\ell},\quad
\kappa={p_o-p_e\over1-p_e}.
$$

M은 양쪽 독립 판정이 존재하는 동일 항목 수(건), y_aj는 판정자 a의 레이블, p_aℓ는 각 레이블의 주변 빈도 비율이다. p_e=1이면 κ가 정의되지 않는다. 원전 https://doi.org/10.1177/001316446002000104 . qrel과 claim 집합 레이블, edge 레이블의 κ는 서로 섞지 않는다. 0.5 가중치를 사용한 TREC score와 주석자 명목 κ도 다른 지표다.

정답지 합의 표에는 각 레이블의 건수, 조정 전 일치율, κ, 고위험 C/X/V의 일치 및 사람이 판정하지 못한 비율을 함께 기록한다. κ를 유일한 gold 품질 척도로 간주하지 않는다. 사례 분포 및 표본 수가 바뀌면 함께 보고한다. 실제 사내 인간 합의 수치: not found.

### 5.3 표본 및 held-out의 사전 봉인

아래 숫자는 외부 표준에서 요구한 표본 수가 아니라 초기 공수 산정을 위해 선택한 **제안값**이다. 표본 크기의 통계적 정당성은 파일럿 후 확정한다.

- 개발 40개 질문 가족, 봉인 시험 40개 가족으로 시작. 각 세트는 옛 용어/조건부 규칙/측정값/미해결 또는 승인 상태 네 층을 균형 배치한다.
- KO·EN 변형은 동일 질문 가족으로 묶는다. 예를 들어 80가족에 언어별 한 질의가 있으면 총 160개 질의이고 독립 질문 가족은 80개다. 각 질의에 교차 언어 근거가 존재하는 경우 별도 방향 표시.
- 전체 질문별 qrel 후보를 pooling해 사람이 관련성을 판단하고, 평가할 시스템에서 생성한 모든 인용을 빠짐없이 수집한다. qrel 미판정은 무관으로 몰래 바꾸지 않는다.
- 실제 측정 데이터 및 결정 그래프의 새 개정(튜닝 당시 보지 못한 것)을 별도 held-out 층에 둔다. 동일 실험에서 나온 복수 보고서와 번역은 같은 split에 묶는다.
- 반박·누락·단위·버전의 음성 사례는 자연 발생 사례와 합성 사례를 따로 계측한다. 합성 비율을 실무 오류율로 발표하지 않는다.

샘플 수·할당·전이 기준에 대한 제조 도서관 공통 표준: not found. TREC의 여러 평가 계층, Magesh et al.의 어려운 질의 및 50% 데이터 유보, NIST AI 600-1의 좁은 평가에서 성능 외삽을 피하라는 지침을 설계 근거로 삼았다. https://trec.nist.gov/pubs/trec34/papers/Overview_rag.pdf ; https://onlinelibrary.wiley.com/doi/full/10.1111/jels.12413 ; https://doi.org/10.6028/NIST.AI.600-1

### 5.4 고정된 held-out 회귀 사례와 기준선 수식 검산

**합성 데이터에 대한 재현 예제이며 실제 TAKT 측정이나 사람 주석 결과가 아니다.** 개발 가중치 튜닝에는 쓰지 않는 별도 고정 fixture로 제안한다. 시점 T1의 질의에 대해 이전 버전 D1은 미승인, 이후 버전 D2는 승인이라고 가정한다. 단위가 있는 가상 실험과 조건부 규칙, 근거 없는 주장을 섞는다. 숫자는 설명용이다.

| ID | 가상 주장 | 실제 인용과 근거 | 독립 집합 gold | 전체 검색 context 지지(1/0) |
|---|---|---|---|---:|
| c1 | 시험 A의 속도는 2 m/s | e1: A에서 2 m/s | E | 1 |
| c2 | 조건 K에서 규칙 R이 효과를 낸다 | e2: R 효과 방향만 있음, 조건 K 누락; 검색에는 K를 확인하는 추가 passage 있음 | P | 1 |
| c3 | A의 비용이 5% 감소 | e3: 동일 조건에서 5% 증가 | C | 0 |
| c4 | 실험 B에서 온도는 80 °C | 실제 인용 없음, 검색 결과에는 있음 | M | 1 |
| c5 | 실험 C의 효과가 검증됨 | 인용 및 검색 근거 모두 없음 | M | 0 |
| c6 | T1에 D1이 승인됨 | e6: T1 이후에 작성된 D2의 승인 기록, D1은 미승인 | V | 0 |
| c7 | R은 K1과 K2를 함께 적용하는 조건에서만 승인 | e7a: K1·K2 두 조건에 대한 적합 증거, e7b: 그 증거 ID를 참조한 승인 기록(두 구간 공동 필요) | E | 1 |
| c8 | 가설 H는 미해결 상태 | e8: 상태 미해결이라고 명시 | E | 1 |
| c9 | 측정 D가 재현됨 | e9: 출처 ID는 있으나 원문 snapshot 또는 구간 확인 불가 | U | 0 |

모든 아홉 주장은 인용 필요. 실제 인용이 있는 주장은 7개, 연결은 8개. c7의 두 연결은 각 P이며 공동으로 완전 지지하는 기여 연결로 각각 인정한다. 나머지 정당한 연결은 c1,c8의 2개다. 전체 검색의 지지 수는 5개, 실제 인용 집합에 의해 엄격 지지되는 주장은 3개. c3과 c6을 E로 통과시키면 핵심 음성 회귀에 실패한다.

| 지표/팔 | 분자/분모 | 계산 값 | 해석 |
|---|---|---:|---|
| B0 링크 있음 비율 | 7/9 | 77.78% | 접근 가능한지 또는 의미 지지인지는 확인 안 함 |
| B0 낙관적 연결 통과율 | 8/8 | 100% | 나쁜 기준선의 추정치 |
| B1 TREC식 첫 인용 가중 precision | (1+0.5+0+0+0.5+1+0)/7 | 42.86% | c7의 두 번째 근거는 미평가 |
| B1 TREC식 첫 인용 가중 recall | 3/9 | 33.33% | 이 예에서 우연히 C1 recall과 같으나 c2/c7 기여가 다름 |
| B2 전체 검색 faithfulness의 이진 모형 | 5/9 | 55.56% | 실제 인용 연결이 없어도 검색 근거 있으면 증가 |
| B2 AWS식 상대 coverage의 이진 모형 | (3/9)/(5/9)=3/5 | 60.00% | 엄격 완전성 33.33%와 다름 |
| C1 엄격 인용 완전성 | 3/9 | 33.33% | 실제 충분 인용 집합의 비율 |
| C1 엄격 연결 정확성 | 4/8 | 50.00% | c7의 두 기여를 인정 |
| C1 F1 | 2×(1/3)×(1/2)/(1/3+1/2) | 40.00% | 연결 및 주장 점수의 조화평균 |
| 미인용 | 2/9 | 22.22% | c4와 c5 |
| 버전 오류 | 1/9 | 11.11% | c6 |
| 반박 | 1/9 | 11.11% | c3 |
| 검증 불가 | 1/9 | 11.11% | c9 |

이 예제는 지표 정의가 답변이 동일할 때 다른 수치를 내는 것을 보여줄 뿐, 자동 후보 C1이 실제 자연어를 더 정확히 판단했다고 증명하지 않는다. 출처(산술 모형 설계 참고): https://trec.nist.gov/pubs/trec34/papers/Overview_rag.pdf ; https://aws.amazon.com/blogs/machine-learning/evaluate-models-or-rag-systems-using-amazon-bedrock-evaluations-now-generally-available/ ; https://docs.ragas.io/en/v0.3.0/concepts/metrics/available_metrics/faithfulness/

가상의 조정 전 독립 판정을 A=[E,P,C,M,M,V,E,E,U], B=[E,N,C,M,M,V,E,E,U]로 정의하면 관측 일치 8/9=88.89%, 우연 일치 확률 (9+4+1+1+1)/81=16/81, κ=(72−16)/(81−16)=56/65=0.861538이다. 실제 사람 평가가 아닌 계산 검산 예제다. Magesh 논문의 48개 실제 재주석에서 κ=0.77이라는 값과 혼동하지 않는다.

### 5.5 재현 가능한 산술 코드와 실제 평가 데이터 연결

아래 코드는 Python 표준 라이브러리만 사용하며 위 합성 fixture와 공개 논문의 표에서 옮긴 값의 산술을 검산한다. 이 대화에서 Python 및 벤더 API를 실제 실행하지 않았으므로 실행 결과라고 주장하지 않는다. 공개 원문을 무단 복사하지 않고 공개 수치와 합성 입력만 사용한다.

~~~python
from collections import Counter
from math import isclose

def ratio(a, b):
    return a / b if b else None

def f1(p, r):
    if p is None or r is None:
        return None
    return 2*p*r/(p+r) if p+r else 0.0

# (id, set label, edges: (label, strict contribution), all-context support)
fixture = [
    ("c1","E",[("E",1)],1),
    ("c2","P",[("P",0)],1),
    ("c3","C",[("C",0)],0),
    ("c4","M",[],1),
    ("c5","M",[],0),
    ("c6","V",[("V",0)],0),
    ("c7","E",[("P",1),("P",1)],1),
    ("c8","E",[("E",1)],1),
    ("c9","U",[("U",0)],0),
]
assert len({x[0] for x in fixture}) == len(fixture)
n = len(fixture)
l = sum(len(edges) for _,_,edges,_ in fixture)
m = sum(bool(edges) for _,_,edges,_ in fixture)
gold = [label for _,label,_,_ in fixture]
strict_p = ratio(sum(ok for _,_,edges,_ in fixture for _,ok in edges),l)
strict_r = ratio(sum(label=="E" for label in gold),n)
full_context = ratio(sum(a for _,_,_,a in fixture),n)
weights = {"E":1.0,"P":0.5,"N":0.0,"C":0.0,"V":0.0,"U":0.0}
w = sum(weights[edges[0][0]] if edges else 0.0
        for _,_,edges,_ in fixture)
print("B0", ratio(m,n), ratio(l,l))
print("B1 first citation", ratio(w,m), ratio(w,n))
print("B2 diagnostic", full_context, ratio(strict_r,full_context))
print("C1", strict_p, strict_r, f1(strict_p,strict_r))
print("failure counts", Counter(gold))
assert (n,m,l) == (9,7,8)
assert isclose(strict_r,1/3)
assert isclose(strict_p,1/2)
assert isclose(f1(strict_p,strict_r),0.4)

def agreement(a,b):
    assert len(a)==len(b) and len(a)>0
    m=len(a)
    ca, cb=Counter(a),Counter(b)
    po=sum(x==y for x,y in zip(a,b))/m
    pe=sum(ca[k]*cb[k] for k in ca.keys()|cb.keys())/(m*m)
    return po, None if pe==1 else (po-pe)/(1-pe)

a = ["E","P","C","M","M","V","E","E","U"]
b = ["E","N","C","M","M","V","E","E","U"]
po,kappa=agreement(a,b)
assert isclose(po,8/9)
assert isclose(kappa,56/65)
print("synthetic inter-rater", po,kappa)

# Published TREC 2025 Table 11 vs Table 12, not new inference.
# Precision, recall: human then automatic.
published = [
    ("no-llm-refined", .8435,.8435,.9522,.9522),
    ("bm25-rz7b-2025a", .7792,.7635,.9298,.9189),
    ("genSubQ_merge", .0294,.0285,.0902,.0878)
]
for run, hp,hr,ap,ar in published:
    print(run, "delta pp", round(100*(ap-hp),2),
          round(100*(ar-hr),2))
~~~

실제 데이터를 사용하기 위한 입력 계약은 평가자가 만든 정규화 테이블을 아래처럼 보관하는 것이다. 이것은 TREC의 원래 JSONL 스키마가 아니고 우리 도서관의 adapter 제안이다.

~~~text
qrels.tsv: query_family_id, query_id, doc_id, revision, qrel, assessor_id
claims.jsonl: claim_id, query_id, text, requires_citation, as_of, language, gold_set_label
edges.jsonl: claim_id, edge_id, document_id, revision, passage_id, gold_edge_label,
             strict_contribution, original_label, raw_data_id
predictions.jsonl: evaluator_id, claim_id, edge_id, predicted_label, confidence, reason
manifest.json: split_id, corpus_hash, qrels_hash, claims_hash, edges_hash,
               evaluator_version, model_version, prompt_hash, threshold, date,
               policy_of_missing, parser_version, annotation_protocol_version
~~~

실험은 원본 파일을 저장하고 SHA-256을 계산하여 정규화 전후의 레코드를 원 ID로 추적한다. 같은 문서 버전의 번역, 실험 재서술본 및 언어 변형을 같은 split으로 배치한다. 외부 공개 자료가 실제 원자 주장 경계를 제공하지 않는 경우 사람이 새로 주석하며 원 라벨을 유지한다. 파일의 레이블과 정렬 순서를 추측해 채점하지 않는다.

공개 외부 평가 자료의 재현 순서:
1. NIST 2024 without_prediction 원본 및 권리 조건을 확보한다.
2. TREC 원래 문장–근거 3분류를 그대로 평가한 후, C1의 E/P/N/C 등 다분류를 내부 방식으로 매핑해 별도 평가한다. 범주가 다르면 공통 E/non-E와 원래 3분류를 분리한다.
3. TREC 2025 공개 표의 점수차를 위 코드로 산술 검산한다. 실제 2025 pair 파일이 확보되지 않은 상태에서 모델 결과를 재현했다고 주장하지 않는다.
4. RAGTIME 2025 per-run 자료는 qrels와 인용 평가가 모두 있는 다언어 시험으로 활용하며, 원문 언어와 번역 사용 여부를 고정한다.
5. 실제 held-out에서 인간 gold와 벤더 및 C1의 평가 결과를 비교한다. 공개 파일을 재사용한 결과와 새 사내 데이터 결과를 별도 발표한다.

공개 원본: https://trec.nist.gov/data/rag2024.html ; https://trec.nist.gov/data/rag2025.html ; https://trec.nist.gov/data/ragtime2025.html ; https://github.com/ParticleMedia/RAGTruth/blob/main/README.md

### 5.6 비교 통계·합격 판정

각 질문 가족 q의 독립 인간 점수 R_H(q), P_H(q)와 평가기의 자동값 R_A(q), P_A(q)를 사용한다.

$$
MAE_R={1\over Q_R}\sum_{q\in{\cal Q}_R}|R_A(q)-R_H(q)|,\qquad
MAE_P={1\over Q_P}\sum_{q\in{\cal Q}_P}|P_A(q)-P_H(q)|.
$$

Q_R, Q_P는 정의된 두 점수를 비교할 수 있는 가족 수이며 NA 및 미평가 건수는 따로 공개한다. 모든 시험 가족의 빈 응답 및 무인용률을 표시한다. P와 R의 정의가 다른 벤더 점수를 같은 점수의 오차로 비교하지 않고, 동일 gold와 동일 레이블/분모로 투영한 경우에만 비교한다.

$$
F_{1,\ell}={2TP_\ell\over 2TP_\ell+FP_\ell+FN_\ell},\qquad
F_{1,\mathrm{macro}}={1\over K}\sum_{\ell=1}^K F_{1,\ell}.
$$

TP, FP, FN은 평가기 예측 대 인간 gold의 클래스별 건수, K는 사전에 고정한 평가 클래스 수, 분모 0 처리 규칙을 사전 명시한다. 이는 citation P/R의 조화평균과 다른 '판정기 분류 성능'이다.

또한 실제 제품 비교에서 필수 답변 요소 h(독립 판정자가 질의에서 정의한 gold)의 집합 A_q에 대해

$$
R_{\mathrm{answer}}(q)={|\{h\in A_q:\operatorname{covered}(h)=1\}|\over|A_q|}
$$

를 기록한다. 단순 답변 축약으로 높은 인용 완전성을 얻는 것을 방지한다. 해당 값은 citation recall과 다른 answer completeness다. Microsoft 및 AWS도 기대 응답/응답 완전성 평가를 groundedness 또는 인용 지표와 구별한다. https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators ; https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-evaluation-metrics.html

시스템 비교의 가족 단위 paired 차이 d_q=m_C(q)-m_B(q)에 대해 평균과 95% bootstrap 구간을 계산하는 설계를 제안한다. 같은 질문 가족의 여러 언어·인용·보고서를 함께 재표집한다. 원전 Bradley Efron (1979, Annals of Statistics), https://doi.org/10.1214/aos/1176344552 . micro와 macro를 모두 보고, 통계 단위가 서로 다른 %를 합치지 않는다.

### 5.7 무엇이 제안의 채택을 무효화하는가?

아래는 공학적 위험을 고려해 임시로 선택한 **K104 제안 계약**이며 외부 표준·벤더가 보증한 합격선이 아니다. 수치는 개발 파일럿 뒤 봉인 시험을 열기 전에 확정한다. NASA-STD-7009B는 수용 기준을 프로그램/프로젝트와 권한자가 정의한다는 원칙, NIST AI 600-1은 독립적이고 사용 조건에 맞는 위험 검증을 권고하는 근거다.

| 항목 | 제안 성공 조건 | 실패·보류·무효 조건 |
|---|---|---|
| 독립 gold 품질 | 사람 κ≥0.70, 레이블별 충분한 표본 및 C/X/V 검토 | 합의 불충분 또는 원문 부재로 재현 불가: gold 재구축, 시험 보류 |
| A: 분류기 정확성 | 동일한 E/non-E gold의 macro-F1 개선 및 가족 paired 95% CI 하한 >0 | CI가 0 포함: 개선 미확립, 상한≤0이면 개선 주장 기각 |
| A: score 정확성 | 동일 분모의 MAE_R, MAE_P가 악화하지 않고 주 지표 개선 | 모델 점수만 높고 사람 점수 오차가 커짐 |
| 필수 음성 | 미리 고정한 C/X/V 결정 핵심 회귀 시험에서 false accept 0건 | 하나라도 자동 채택하면 해당 사용 범위 차단 |
| B: 제품 품질 | 사람 R_c 개선, P_c 및 답변 충족률 비열등(마진은 시험 전에 승인) | 답변을 줄이거나 인용만 늘려 지표 상승, 답변 품질 하락 |
| 언어·시점 | 언어 방향, 옛 용어, 조건부 규칙, 새로운 개정 각각 허용 범위 충족 | 전체 평균 개선에도 특정 고위험 층이 악화하면 범용 채택 기각 |
| 재현 | 원문·파서·임계값·주석 버전·모델 버전 고정, 독립 재실행 가능 | 유효성/근거 hash가 바뀌었는데 평가 이력 미기록, gold와 예측 ID 불일치: 해당 측정 무효 |
| 운영 비용 | 판정 대기, 외부 호출 비용, 사람 검토량을 목표 사용 범위에서 승인 | 실제 사용 시간 내 핵심 검증을 마치지 못하거나 민감한 원문을 비승인 외부로 전송해야 하는 구조: 채택 보류 |

0건 오통과는 실제 확률 0의 증명이 아니다. 테스트한 음성 표본 수를 함께 보고한다. 95% 구간, κ 0.70, 0건 필수 회귀, 질문 수는 제안한 계약 값이지 외부 실측 수치 또는 국제 규격 의무가 아니다. 근거: https://standards.nasa.gov/node/263 ; https://doi.org/10.6028/NIST.AI.600-1 ; https://doi.org/10.1177/001316446002000104 ; https://doi.org/10.1214/aos/1176344552

## 6. 현장 적용 순서와 운영 산출물

### 6.1 최소 도입 순서(제안)

| 단계 | 산출물 | 완료 증거 |
|---|---|---|
| 1. 근거 객체 고정 | 문서 version/hash, 원문 locator, 권한, 유효 구간 | 이전 개정과 현재 개정 모두 재현 |
| 2. 정답지 분리 | qrel 파일, claim–passage gold, 집합 충분성 gold | 독립 주석과 근거 사유, 조정 전 기록 |
| 3. 저비용 판정 | B0/B1/B2를 고정하고 제품 지표에 원래 이름·분모 부착 | 공개 TREC 식의 산술 재현, NA 처리 |
| 4. 원자 계약 | C1에 단위·버전·시점·공동 근거·반박 검사 | 합성 fixture 및 새로운 내부 사례 통과 |
| 5. 봉인 평가 | A 비교와 B 비교, 인간 판정 및 통계 | 채택 계약과 변경 기록 |
| 6. 운영 감시 | 모델·프롬프트·자료 버전 변경마다 회귀, 표본 수동 감사 | 사고 기록, 재판정, 재검증 이력 |

설계 근거: https://doi.org/10.6028/NIST.AI.600-1 ; https://support.datacite.org/docs/versioning ; https://trec.nist.gov/data/rag2024.html ; https://standards.nasa.gov/node/263

### 6.2 개발·실무 사이의 간극

학술 평가기의 성능이 좋아도 실제 도서관은 다음 질문에 답할 수 있어야 한다. 출처를 누르면 정확히 그 원문 버전이 열리는가? 고정된 계산 분모로 수치가 재현되는가? 새 문서가 과거 규칙을 변경했다면 과거 답변의 평가가 소급하여 바뀌는가? 동일 실험을 중복 인용하고 있지 않은가? 확인 실패의 책임자와 재판정 상태가 남는가?

이 질문들은 기존 의미 일치 평가를 버리자는 것이 아니다. 의미 지지 평가를 실제 기록과 승인 절차에 붙이자는 것이다. Cochrane의 원천 추출·연구 단위와 보고서 구분, DataCite의 versioning, NASA의 사용 승인, NIST의 지속적 출처 검증을 합치면 '연구 답변의 근거 카드 → 평가 정답지 → 운영 변경 이력'이라는 구현 경로가 만들어진다. 이 경로는 본 보고서의 설계 제안이다. https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05 ; https://support.datacite.org/docs/versioning ; https://standards.nasa.gov/node/263 ; https://doi.org/10.6028/NIST.AI.600-1

## 7. 한계 및 not found

일반 웹 검색으로 공식 ISO/IEC 초록, NIST AI 600-1의 해당 권고 및 페이지 이미지, TREC 2025 공식 overview의 수식과 공개 표, NIST 데이터 배포 페이지, AWS/Microsoft/Google/Anthropic/Vectara/Ragas 공식 문서, Cochrane·DataCite·FORCE11 및 법률 도구 독립 평가를 조사했다. ISO 유료 본문 전수 확인, 모든 raw benchmark 파일 다운로드, 벤더 평가기의 실제 호출, 사내 gold 판정은 수행하지 않았다. TREC 2025 overview의 수식 페이지 스크린샷은 확인했으나 추가 페이지 이미지 조회는 실패하여 표와 그림 수치는 공개 추출 텍스트에 근거했다. Anthropic 제품 발표 글은 검색 결과는 확인했으나 원문 열람에 실패해 내부 향상률을 채택 근거로 사용하지 않았다. TREC Webassess JSONL 조회는 실패했다.

| 요청한 근거 | 조사 결과 |
|---|---|
| 정부 차원의 생성 AI 출처·인용 검증 권고 | 확인: NIST AI 600-1 MS-2.5-003 |
| 인용 형식과 기록·버전·품질관리 표준/지침 | 확인: ISO 690, ISO 15489, ISO/IEC 42001·23894·5259-2, DataCite 및 FORCE11 |
| 개별 사실 주장 인용 지지에 직접 적용되는 SEMI/VDA/VDI/ASTM/SAE 채점 표준 | not found |
| 공개 사람이 붙인 지지/부분/무지지 및 독립성 조건 | 확인: TREC 2024 공식 배포 및 2025 공식 평가 |
| TREC 2025의 개별 support human raw gold 직접 파일 | not found (확인한 공식 2025 데이터 페이지 기준) |
| 한영 제조·물류 그래프 전용 공개 독립 gold | not found |
| 원문 단위·조건·버전·상태까지 검증하는 벤더들의 공통 합격 점수 및 교차언어 측정 범위 | not found |
| 모든 벤더에 공통된 인용 점수의 분모 및 확률 보정 정의 | not found; 제품별 정의가 다름 |
| 제조/물류의 실제 인용 정확성 개선과 정책 성과 사이 독립 인과 검증 | not found |
| 외부 공개 데이터의 전체 원천 콘텐츠에 대한 사내 상업적 재배포 허가 | not found; 각 공개 조건은 위에 구별 |
| 사내 실제 독립 주석자 합의, held-out 결과 및 호출 비용 | not found |
| 이 대화에서 실행한 모델·벤더 점수 측정 | not found; 문헌 실측값과 수식 검산, 재현 코드 제안만 제공 |

해결하지 못한 자료를 임의 수치로 대체하지 않았다. 사용자가 정하지 않은 결정은 가중 precision과 엄격 점수의 병행, c7 같은 최소 충분 집합 기여 규칙, 표본 설계, 잠정 수용 기준, 언어·버전 분리, 고위험 오통과 차단 규칙이다. 모두 프로젝트에서 승인하기 전까지 제안으로 유지한다.

## 8. 최종 대응표 — 현장 실무·표준·벤더 시각이 우리 사례에서 바꾸는 것

| ID | 우리 사례에 바꿀 점 | 근거 URL |
|---|---|---|
| K104-P01 | 점수 이름·분모를 계약으로 고정. AWS 상대 coverage를 엄격 citation recall과 구분. | https://aws.amazon.com/blogs/machine-learning/evaluate-models-or-rag-systems-using-amazon-bedrock-evaluations-now-generally-available/ |
| K104-P02 | 검색 qrel과 주장–인용 독립 gold를 별도 구축. | https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators ; https://trec.nist.gov/data/rag2024.html |
| K104-P03 | 실제 인용 연결의 지지·부분·반박·누락을 표시하고 문장 가중 지표를 보조로 사용. | https://trec.nist.gov/pubs/trec34/papers/Overview_rag.pdf ; https://docs.cloud.google.com/generative-ai-app-builder/docs/check-grounding |
| K104-P04 | 문서 버전·원문 위치·효력·기준 시점의 검증 가능한 기록. | https://www.iso.org/standard/72642.html ; https://committee.iso.org/standard/62542.html ; https://force11.org/info/joint-declaration-of-data-citation-principles-final/ ; https://support.datacite.org/docs/versioning |
| K104-P05 | 바이트·문자·페이지·블록의 locator를 분리해 한영 원문 인용을 정확히 복원. | https://docs.cloud.google.com/gemini/enterprise/docs/reference/rest/v1/projects.locations.groundingConfigs/check ; https://platform.claude.com/docs/en/build-with-claude/citations |
| K104-P06 | 실제 평가자가 모델 예측을 모르는 자료와 다언어 보고서 공개 시험을 우선 활용. | https://trec.nist.gov/data/rag2024.html ; https://trec.nist.gov/data/ragtime2025.html ; https://huggingface.co/datasets/trec-ragtime/ragtime1 |
| K104-P07 | 한 실험의 복수 보고서를 독립 실험으로 계산하지 않고 중요 주장에 중복 독립 주석. | https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05 |
| K104-P08 | 자동 judge의 점수·순위와 인간 절대점수/개별 합의의 차이를 검증. | https://trec.nist.gov/pubs/trec34/papers/Overview_rag.pdf ; https://doi.org/10.1111/jels.12413 ; https://doi.org/10.1177/001316446002000104 |
| K104-P09 | 제조 시뮬레이션 물리 검증·승인 상태를 인용 지지와 분리하고 내부 수용 기준을 승인받음. | https://standards.nasa.gov/node/263 ; https://www.iso.org/standard/77304.html |
| K104-P10 | 배포 전과 변경 후에도 인용 검증을 수행하고, 벤더 기본 threshold를 사내 합격선으로 오인하지 않음. | https://doi.org/10.6028/NIST.AI.600-1 ; https://docs.cloud.google.com/generative-ai-app-builder/docs/check-grounding ; https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators |
| K104-P11 | 외부 자료를 읽을 수 있는 것과 상업적 재사용 권리를 분리하고 원천을 무단 반출하지 않음. | https://microsoft.github.io/msmarco/Submission.html ; https://github.com/ParticleMedia/RAGTruth/blob/main/LICENSE ; https://huggingface.co/datasets/trec-ragtime/ragtime1 |
