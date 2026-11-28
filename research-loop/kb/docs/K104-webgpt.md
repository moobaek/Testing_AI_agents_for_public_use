---
id: K104-webgpt
question_id: K104
domain: knowledge-retrieval
source: webgpt
title: 문장별 인용이 실제 주장을 뒷받침하는지 평가
origin: platform_all/factory_automation_mvp_web/claude/dev-assistant-answer-terms-verdicts-20261125.md — 답·출처·문장 검산을 구분하는 설계
---
# K104 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# K104 연구 보고서 — 개별 사실 주장에 대한 인용 근거의 지지 여부를 어떻게 계측할 것인가

- 조사일: 2026-11-28
- 연구 대상: 한영 이중언어 연구 도서관, 질문별 복수 보고서, 버전이 있는 시뮬레이션 의사결정 그래프.
- 연구 질문: 인용이 개별 사실 주장을 실제로 지지하는지 어떻게 판정하고, 사람의 독립 판정을 기준으로 어떤 방법을 검증할 수 있는가?
- 조사 방식: 일반 웹 검색으로 ACL Anthology 원문, 저자 공개 원문·데이터 설명서·저장소, W3C 권고안 및 정보검색 교재를 확인했다. Deep Research는 사용하지 않았다. 문헌의 수치를 인용하는 경우 발표 당시 조건을 병기한다.
- 범위: 문장/주장–인용–근거의 의미 관계를 중심으로 한다. 논문의 존재 여부나 서지 메타데이터의 정확성, 과학적 측정의 진실성, 검색 문서의 관련성, 인용이 실제 생성 과정에서 사용되었는지는 별도의 문제로 분리한다.
- 가정: 도서관은 각 보고서·결정 노드·원천 근거의 버전 또는 스냅숏을 고정할 수 있다고 가정한다. 실제 도서관의 인덱스, 평가 로그, 사람 주석 원본은 이번 작업에서 접근·측정하지 않았다. 따라서 사내 성능 수치는 not found이며, 아래 제시하는 내부 표본 규모와 합격선은 제안이지 이미 확정된 프로젝트 요구사항이 아니다.

## 0. 결론 및 근거의 강도

**권고: 인용 완전성(citation completeness/recall)과 인용 정확성(citation correctness/precision)을 각각 기록하되, 평가 단위를 문장보다 세밀한 원자 주장(atomic claim)으로 하고 근거 집합의 공동 지지 여부도 판정한다.** 단순 링크 개수나 검색 유사도로 대체하지 않는다. 원자 주장 분해는 Min et al. (2023, EMNLP), 근거 집합과 인용별 지지는 Liu et al. (2023, Findings of EMNLP) 및 Gao et al. (2023, EMNLP), 식별된 독립 근거에 대한 지지 판정은 Rashkin et al. (2023, Computational Linguistics)의 근거가 있다.

- https://aclanthology.org/2023.emnlp-main.741/
- https://aclanthology.org/2023.findings-emnlp.467/
- https://aclanthology.org/2023.emnlp-main.398/
- https://aclanthology.org/2023.cl-4.2/

| 판정 | 내용 | 근거 |
|---|---|---|
| 확립된 결과(해당 연구의 실험 범위) | 인용의 존재와 주장의 충분한 지지는 다르며, 완전성과 정확성을 별도로 계측할 수 있다. | https://aclanthology.org/2023.findings-emnlp.467/ |
| 확립된 결과(해당 연구의 실험 범위) | 복합 주장에 대한 개별 근거의 부분 지지와 집합의 충분한 지지는 서로 다른 문제다. | https://aclanthology.org/2023.emnlp-main.398.pdf |
| 일반적 연구 관행 | 인간 판정 지침, 분리된 시험 집합, NLI 또는 LLM 기반 자동 판정, 사람 판정과의 비교를 사용한다. | https://aclanthology.org/2023.cl-4.2/ ; https://aclanthology.org/2022.naacl-main.287/ |
| 논쟁/미확립 | 이진 NLI만으로 출처의 품질, 중복, 더 좋은 근거의 존재, 인용의 필요성까지 충분히 평가할 수 있다는 주장. CiteEval은 그 한계를 제기하고 더 넓은 문맥과 다단계 평가를 제안한다. | https://aclanthology.org/2025.acl-long.1574/ |
| 논쟁/미확립 | 영어 벤치마크에서 측정한 자동 평가기의 정확도나 임계값을 한영 제조·물류 시뮬레이션 그래프에 그대로 적용할 수 있다는 주장. 직접 검증: not found. | https://aclanthology.org/2023.emnlp-main.10/ ; https://aclanthology.org/2024.findings-acl.886/ |
| K104 제안 | 버전·언어·측정 조건·결정 시점의 이용 가능성까지 엄격히 확인하며, 사람 정답지와 비교해 채택한다. | 설계 근거: https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/skos-reference/ ; https://aclanthology.org/2023.findings-emnlp.467/ |

이 보고서에서 '확립'은 모든 분야에 적용된 보편 법칙을 뜻하지 않는다. 위 논문에서 실제로 정의·실험·공개한 사실과 본 도서관용 설계 제안을 구별하는 표현이다.

## 1. (a) 판정 대상, 관측 단위, 결정 시점 정보

### 1.1 네 가지 평가 문제를 구분한다

| 질문 | 관측 단위 | 정답지 | 예시(가상) |
|---|---|---|---|
| 이 문서를 검색 결과로 보여주는 것이 적절한가? | (질의, 문서 버전) | 관련성 qrel | 옛 용어로 검색했을 때 옛 보고서와 신 보고서가 모두 관련될 수 있다. |
| 지정된 출처가 개별 주장을 지지하는가? | (원자 주장, 근거 구간/집합, 기준 시점) | 지지 관계 판정 | 문서에는 비용 감소가 나오지만 해당 조건이 다른 경우 불충분하다. |
| 이 주장은 실제로 옳은가? | (주장, 독립 검증 근거, 실제 조건) | 사실성·물리 검증 판정 | 측정 보고서가 사실을 잘못 기록했을 수 있다. |
| 이 주장은 채택된 결정이나 실험 결과를 정확히 설명하는가? | (주장, 결정/실험 노드의 버전, 기준 시점) | 상태 및 조건 판정 | 제안된 규칙을 이미 채택한 규칙이라고 쓰면 상태를 잘못 기술한다. |

첫 번째 문제는 정보검색의 질의–문서 관련성 평가에 해당한다. 표준적인 테스트 컬렉션은 문서 집합, 질의 집합, 관련성 정답지로 구성된다(Manning, Raghavan, Schütze, 2008, Cambridge University Press, Introduction to Information Retrieval, Ch. 8). https://nlp.stanford.edu/IR-book/html/htmledition/information-retrieval-system-evaluation-1.html

두 번째와 세 번째의 분리는 ExpertQA에서도 확인된다. ExpertQA는 주장과 근거의 지지, 주장 자체의 정확성, 출처 신뢰성을 별도 속성으로 주석했다(Malaviya et al., 2024, NAACL). https://aclanthology.org/2024.naacl-long.167/ ; https://huggingface.co/datasets/cmalaviya/expertqa

네 번째는 본 연구의 적용 요구에서 도출한 설계 제안이다. 표준 PROV-O가 표현하는 개체·활동·개정·시간 관계를 재사용할 수 있지만, PROV-O가 문장의 진실성이나 해당 결정의 채택 여부를 자동 보장하는 것은 아니다. https://www.w3.org/TR/prov-o/

### 1.2 조작적 정의(operational definition)

원자 주장에 대해 다음 질문을 한다.

> 동일한 대상, 조건, 단위, 시점과 주장 강도를 유지했을 때, 읽을 수 있는 지정 근거만으로 합리적인 독자가 그 주장이 성립한다고 판정할 수 있는가?

이는 AIS의 명시적 독립 출처에 대한 검증 개념과 FActScore의 원자 사실 단위에서 출발한 K104용 정의다. https://aclanthology.org/2023.cl-4.2/ ; https://aclanthology.org/2023.emnlp-main.741/

다음은 새로 제안하는 자료구조와 단위다.

| 기호/필드 | 의미 | 단위·형식 |
|---|---|---|
| $q$ | 사용자 질의(원문과 해석을 보관) | 문자열, 언어 태그 |
| $t_q$ | 질의 실행 또는 평가 동결 시점 | UTC timestamp |
| $t_a$ | 질문이 요구하는 as-of 기준 시점(없으면 $t_q$) | UTC timestamp 또는 명시된 그래프 개정 |
| $c_i$ | i번째 검증 필요 원자 주장 | 독립적으로 참/거짓/불충분 판정 가능한 명제 |
| $d_v$ | 보고서/문헌/그래프 노드의 고정 버전 | ID, commit SHA 또는 콘텐츠 hash |
| $e_{ij}$ | 주장 i에 연결된 j번째 근거 구간 | 문서 버전 + 페이지/문단/표 셀/노드/경로 |
| $C_i$ | 실제로 주장 i에 붙은 인용 근거들의 집합 | 유한 집합 |
| $A_i$ | 주장 i에 필수인 의미 성분 | 대상, 술어, 값, 단위, 조건, 시간, 상태 등 |
| $G_i$ | 독립 판정자가 적은 충분한 근거 집합들의 집합 | OR-of-AND 집합 구조 |
| $J(c_i,E)$ | 사람 또는 검증기가 근거 집합 E를 주어진 정보 조건에서 판정한 값 | 범주형 레이블 |
| $V_q$ | 해당 질의에서 판정 가능한 시점/버전 집합 | 버전·시간 제약 |
| $L$ | 개별 주장–인용 연결 총수 | 연결 건수, 중복 규칙 사전 고정 |
| $N$ | 평가 응답의 인용 필요 원자 주장 수 | 주장 건수(무인용 주장 포함) |

출처 URL의 존재만으로는 지지 여부를 알 수 없으므로 URL과 그 안의 실제 근거 위치를 분리한다. 구간 고정 구현에는 W3C Web Annotation Data Model(2017 W3C Recommendation)의 TextQuoteSelector와 TextPositionSelector를 참고할 수 있다. https://www.w3.org/TR/annotation-model/

### 1.3 원자 주장의 분해 규칙

가상 문장: '규칙 R을 적용하면 공장 A의 재고 비용이 5% 줄고 처리량이 증가하며, 모든 시드에서 채택 가능하다.'

분해 결과:

1. 규칙 R의 특정 비교 조건에서 공장 A 재고 비용이 5% 감소했다.
2. 같은 비교 조건에서 처리량이 증가했다.
3. 같은 비교 조건의 모든 시드에서 규칙 R이 채택 계약을 충족했다.

단, '5%'의 기준 분모, 시뮬레이션 버전, 처리량 측정 구간, 대조군, 전칭 양화사 '모든'은 없애면 의미가 달라지므로 원자화 이후에도 보존한다. '모든 시드에서'를 '평균적으로'로 바꾸면 분해가 아니라 주장 변경이다. 가상 예시의 수치는 설명용이지 실제 프로젝트 계측값이 아니다.

원자화는 복합 문장에 지지된 정보와 지지되지 않은 정보가 공존하는 문제를 완화하는 방법이다. Min et al. (2023, EMNLP) FActScore 및 Malaviya et al. (2024, NAACL)의 원자성 한계 논의가 근거다. https://aclanthology.org/2023.emnlp-main.741/ ; https://arxiv.org/html/2309.07852

### 1.4 결정 시점에 관측 가능한 자료를 동결한다

제안: 질의 시각 $t_q$, 질의가 요구하는 과거 시각 $t_a$, 문서 작성·효력 발생 시각, 실제 도서관 수집 시각을 구별한다. 역사적 설명과 당시 결정 가능 정보는 다른 문제이므로 평가 모드도 분리한다.

- 당시 판단 재현 모드: 당시 실제 사용 가능했던 자료 및 승인된 그래프만 판정 입력에 허용한다.
- 역사 회고 모드: 나중에 확보한 자료도 사용할 수 있으나, 그것이 과거 시점의 상태를 직접 입증하는지 명시한다.
- 현재 판단 모드: 현재 버전의 채택 상태를 판단한다. 폐기된 자료는 역사적 설명용으로만 인정한다.

당시 판단 재현 모드의 제안 식:

$$
E^{\mathrm{allowed}}_i =
\{e\in C_i:\operatorname{available}(e,t_a)=1,\ \operatorname{scope}(e,c_i)=1\}.
$$

available은 해당 버전이 그때 실제로 조회 가능했는지(0/1), scope는 대상·조건·버전이 주장에 합치하는지(0/1)이다. 단위는 없다. 버전 정보가 불명확하면 1로 추정하지 않고 별도 U/V 판정으로 보내며, 원래 인용 연결은 분모에서 제거하지 않는다.

PROV-O(2013, Lebo, Sahoo, McGuinness eds.)의 prov:generatedAtTime, prov:invalidatedAtTime, prov:wasRevisionOf, prov:wasDerivedFrom을 참고하되, 효력 발생 시점과 수집 시점은 도서관의 별도 속성으로 추가한다. https://www.w3.org/TR/prov-o/

옛 한영 용어에 대해서는 SKOS(Miles, Bechhofer eds., 2009, W3C Recommendation)의 prefLabel, altLabel, hiddenLabel, exactMatch, closeMatch를 이용할 수 있다. 단순 문자열 유사성이 동일 개념의 동일 조건을 뜻하지는 않는다는 것을 명시적 개념 ID 및 버전 비교로 처리한다. 정확 일치 매핑과 유사 매핑을 동일하게 취급하지 않는다. https://www.w3.org/TR/skos-reference/

### 1.5 평가 데이터 레코드(제안)

~~~json
{
  "query_id": "q-example",
  "query_language": "ko",
  "as_of": "2026-01-10T00:00:00Z",
  "mode": "decision_time",
  "corpus_snapshot": "snapshot-example",
  "claim_id": "c-example",
  "claim_language": "ko",
  "claim_text": "조건 K에서 규칙 R의 효과가 관측되었다",
  "claim_type": "measurement",
  "requires_citation": true,
  "slots": {
    "entity_id": "rule-R",
    "predicate": "measured_effect",
    "condition_id": "K",
    "epistemic_status": "observed"
  },
  "citation_edges": [
    {
      "document_id": "doc-example",
      "document_version": "v1",
      "source_url": "https://example.org/report",
      "content_hash": "fixture-only",
      "passage_id": "p3",
      "source_language": "en",
      "available_at_as_of": true,
      "label": "P",
      "supported_slots": ["entity_id", "predicate"],
      "contradicted_slots": [],
      "missing_slots": ["condition_id"],
      "rationale": "조건 K의 명시가 없음"
    }
  ],
  "set_label": "P",
  "gold_evidence_sets": [],
  "adjudication_status": "unreviewed"
}
~~~

위 레코드의 URL·날짜·ID는 실제 자료가 아니라 형식 예시다. 실데이터에서는 원문과 번역, 숫자와 단위, 출처 문단, 그래프 경로, 판단 이유, 독립 주석자 기록, 판정 시점도 저장한다. 설계 참조: https://www.w3.org/TR/annotation-model/ ; https://www.w3.org/TR/prov-o/ ; https://github.com/nelson-liu/evaluating-verifiability-in-generative-search-engines

## 2. (b) 원자 주장, 부분 함의, 반박, 미인용을 다루는 표준 연구 및 수식

### 2.1 기존 연구가 제공하는 기준

| 연구 및 출판 정보 | 핵심 측정 대상 | K104에 적용할 부분 | URL |
|---|---|---|---|
| Hannah Rashkin, Vitaly Nikolaev, Matthew Lamm, Lora Aroyo, Michael Collins, Dipanjan Das, Slav Petrov, Gaurav Singh Tomar, Iulia Turc, David Reitter (2023), Computational Linguistics 49(4), 777–840, Measuring Attribution in Natural Language Generation Models | AIS, 해석 가능성 확인 후 독립 출처 지지 판정 | 사람 주석 지침의 출발점 | https://aclanthology.org/2023.cl-4.2/ |
| Nelson F. Liu, Tianyi Zhang, Percy Liang (2023), Findings of EMNLP, 7001–7025, Evaluating Verifiability in Generative Search Engines | 인용 recall, precision, F1; 문장–페이지 및 집합 판정 | 완전·부분·무지지 및 사람 판정 | https://aclanthology.org/2023.findings-emnlp.467/ |
| Tianyu Gao, Howard Yen, Jiatong Yu, Danqi Chen (2023), EMNLP, 6465–6488, Enabling Large Language Models to Generate Text with Citations | ALCE, NLI 기반 자동 recall/precision | 공동 근거와 불필요한 인용 평가 기준선 | https://aclanthology.org/2023.emnlp-main.398/ |
| Sewon Min, Kalpesh Krishna, Xinxi Lyu, Mike Lewis, Wen-tau Yih, Pang Wei Koh, Mohit Iyyer, Luke Zettlemoyer, Hannaneh Hajishirzi (2023), EMNLP, 12076–12100, FActScore | 원자 사실별 지지된 비율 | 원자 주장 단위와 사실성 분리 | https://aclanthology.org/2023.emnlp-main.741/ |
| Xiang Yue, Boshi Wang, Ziru Chen, Kai Zhang, Yu Su, Huan Sun (2023), Findings of EMNLP, 4615–4635, Automatic Evaluation of Attribution by Large Language Models | AttrScore, attributable / extrapolatory / contradictory | 불충분과 반박을 분리 | https://aclanthology.org/2023.findings-emnlp.307/ |
| Or Honovich et al. (2022), NAACL, 3905–3920, TRUE | 사람 사실 일관성 라벨에 대한 자동 평가기의 예제별 비교 | NLI 및 질의응답 기반 검증기를 기준선으로 비교 | https://aclanthology.org/2022.naacl-main.287/ |
| Yifei Li, Xiang Yue, Zeyi Liao, Huan Sun (2024), Findings of ACL, AttributionBench | 복수 데이터셋의 attribution 이진 분류 및 OOD 평가 | 자동 판정 일반화와 오류 분석 | https://aclanthology.org/2024.findings-acl.886/ |
| Chaitanya Malaviya, Subin Lee, Sihao Chen, Elizabeth Sieber, Mark Yatskar, Dan Roth (2024), NAACL, ExpertQA | 전문가의 주장·근거·출처 신뢰성 주석 | 전문 도메인 사람 정답지 설계 | https://aclanthology.org/2024.naacl-long.167/ |
| Yumo Xu, Peng Qi, Jifan Chen, Kunlun Liu, Rujun Han, Lan Liu, Bonan Min, Vittorio Castelli, Arshit Gupta, Zhiguo Wang (2025), ACL, 32759–32778, CiteEval | 문맥 귀속, 인용 수정, 1–5 등급 | 충분한 지지 외에 중복·누락·출처 품질을 따로 점검 | https://aclanthology.org/2025.acl-long.1574/ |

이들은 연구 평가법이지 단일 국제 인용 점수 표준은 아니다. 한영 버전 그래프용 의무적 합격선을 정의한 국제 표준: not found.

### 2.2 관계 레이블: 지지와 반박은 다른 축이다

다음은 K104의 권고 레이블. 원천 개념은 AIS, Liu et al., AttrScore, FEVER에서 가져왔으나, V/X 등의 별도 처리와 우선순위는 본 보고서의 제안이다.

| 코드 | 뜻 | 판정 조건 | 엄격 완전성 기여 |
|---|---|---|---:|
| E | 완전 지지(entailment) | 필수 의미 성분과 관계, 조건, 시점 모두 함의 | 1 |
| P | 부분 지지(partial support) | 일부 의미 성분은 실제 지지, 나머지는 부족하며 직접 모순은 없음 | 단독 0 |
| N | 불충분/무관(neutral/no support) | 충분한 지지 없음; 관련성이 있어도 근거 부족 | 0 |
| C | 반박(contradiction) | 동일 범위에서 핵심 술어·값·조건을 명시적으로 부정 | 0 |
| X | 지지와 반박의 공존(conflict) | 근거 집합에 양쪽의 유효한 근거가 함께 있음 | 0 |
| M | 인용 없음(missing citation) | 검증 필요 주장인데 인용 연결이 전혀 없음 | 0 |
| U | 검증 불가(unavailable/unclear) | 링크 소실, 근거 접근 불가, 주장 해석 불가 등 | 0, 별도 표시 |
| V | 버전/조건 비적용(version/scope mismatch) | 과거 결정의 미래 버전, 다른 실험 조건 등 | 0, 별도 표시 |
| NA | 평가 비대상(not applicable) | 인사말·질문·명시적 제안 등 외부 사실 주장이 아님 | 분모 제외 |

참조: Liu et al.의 공개 지침에는 전체/부분/무지지, 접근 불가, 지지하면서 반박하는 사례, 불명확한 주장 등이 명시된다. FEVER는 support/refute/not enough info를 구별한다. Yue et al.은 extrapolatory와 contradictory를 구별한다. https://aclanthology.org/2023.findings-emnlp.467.pdf ; https://github.com/nelson-liu/evaluating-verifiability-in-generative-search-engines ; https://aclanthology.org/N18-1074/ ; https://aclanthology.org/2023.findings-emnlp.307/

권고 판정 순서: (1) 인용 필요성, (2) 인용 없음, (3) 조회 가능성과 버전, (4) 동일 범위 여부, (5) 지지·반박의 존재, (6) 집합 충분성. 부분 지지와 반박이 한 근거에 섞이면 C 또는 X 및 부분 지지 슬롯을 함께 기록한다. P는 순수한 불충분 사례에 한정한다. 여러 근거가 충돌할 경우 더 새롭다는 이유만으로 채택하지 말고, 적용 범위와 상태를 확인한 후 명시적 이유와 함께 판정한다. 구버전이 현재 주장을 반박하는지 여부는 같은 유효 범위인지 먼저 판단한다.

**불충분은 거짓이 아니다.** N, M, U, V의 의미는 이 인용만으로는 판정할 수 없다는 뜻이다. C와 X는 별도 조치가 필요한 상태다. 이 구분은 FEVER 및 AttrScore를 참고한 것이다. https://fever.ai/dataset/fever.html ; https://aclanthology.org/2023.findings-emnlp.307/

### 2.3 AIS와 FActScore

AIS(Attributable to Identified Sources)는 출력이 특정 독립 출처를 근거로 해석되고 지지되는지를 판정하는 프레임워크이다. Rashkin et al. (2023, Computational Linguistics)의 주석 절차는 해석 가능성과 출처 지지를 나누며, 여러 생성 과제에서 사람 평가를 검증했다. https://aclanthology.org/2023.cl-4.2/

원자 사실 집합 $F(y)$와 검증 지식원 $K$가 주어졌을 때, FActScore의 기본 아이디어를 다음과 같이 표현한다.

$$
\operatorname{FS}(y;K) =
\frac{1}{|F(y)|}\sum_{f\in F(y)}\mathbf 1[K\text{ supports }f].
$$

여기서 y는 하나의 생성 답변, f는 원자 사실, K는 검증에 사용하는 지식원, 지시함수는 참이면 1, 거짓이면 0이다. 단위는 비율이고 100을 곱하면 %. 분모는 생성된 원자 사실의 수다. 이 식은 사실 정밀도를 설명하며, 원래 응답에 붙은 인용이 올바른지 그 자체를 측정하는 식은 아니다. K를 실제 인용 집합으로 제한하면 인용 지지율에 가까운 별도의 변형이 된다. https://aclanthology.org/2023.emnlp-main.741/ ; https://arxiv.org/html/2305.14251

### 2.4 인용 완전성과 정확성: Liu 방식

검증 필요한 문장 $s_i$와 인용 집합 $C_i$, 단일 인용 $e_{ij}$를 두자.

$$
R_{\mathrm{Liu}}=\frac{\sum_i \mathbf1[J(s_i,C_i)=E]}{N_s}.
$$

$N_s$는 검증 가치가 있는 문장 수이다. 인용이 없거나 인용 집합이 충분하지 않으면 해당 문장의 분자는 0이다.

$$
P_{\mathrm{Liu}}=\frac{T_{fs}+T_{ps}}{L_s}.
$$

$L_s$는 인용 연결 수, $T_{fs}$는 문장 전체를 지지하는 개별 인용 수, $T_{ps}$는 그 문장에 대해 (i) 전체 인용 집합이 충분하고 (ii) 개별 인용이 부분 지지하고 (iii) 어떤 단일 인용도 문장 전체를 혼자 지지하지 않는 경우에 해당하는 부분 지지 인용 수이다. 이 규칙은 공동 인용을 허용하면서도 이미 단독 완전 지지가 있는 경우의 부분 인용을 달리 취급한다.

$$
F_{1,\mathrm{cite}}=\frac{2P_{\mathrm{Liu}}R_{\mathrm{Liu}}}{P_{\mathrm{Liu}}+R_{\mathrm{Liu}}}.
$$

세 지표 모두 무차원 비율이다. Liu, Zhang, Liang (2023), §2.3–2.5 및 Appendix G를 참조했다. https://aclanthology.org/2023.findings-emnlp.467.pdf

### 2.5 ALCE: 자동 NLI 및 인용 제거 실험

NLI 모델을 $\phi(E,s)\in\{0,1\}$라 정의한다. E는 전제(premise), s는 가설(hypothesis), 1은 전제가 가설을 함의한다는 예측이다. ALCE는 인용된 구간을 연결해 다음을 계산한다.

$$
r_i=\mathbf1[C_i\ne\varnothing]\phi(\operatorname{concat}(C_i),s_i),
\qquad
R_{\mathrm{ALCE}}=\frac{\sum_i r_i}{N_s}.
$$

불필요한 인용은 단독으로는 함의하지 않으면서, 그 인용을 제거해도 나머지로 전체 주장을 함의하는 경우다.

$$
z_{ij}=\mathbf1[\phi(e_{ij},s_i)=0
\ \land\ 
\phi(\operatorname{concat}(C_i\setminus\{e_{ij}\}),s_i)=1].
$$

$$
p_{ij}=r_i(1-z_{ij}),\qquad
P_{\mathrm{ALCE}}=\frac{\sum_i\sum_j p_{ij}}{\sum_i |C_i|}.
$$

분자는 적절한 인용 건수, 분모는 전체 인용 건수다. 예를 들어 두 근거가 함께 있어야 성립하는 주장에서는 각각을 제거했을 때 함의가 깨지므로 둘 다 인정될 수 있다. ALCE는 TRUE 모델을 자동 판정에 사용한다. 원문 §3.3, Fig. 3, Appendix E에서 정의와 부분 지지 처리 한계를 확인했다. https://aclanthology.org/2023.emnlp-main.398.pdf ; https://aclanthology.org/2022.naacl-main.287/

주의: ALCE의 제거 규칙은 이미 다른 인용이 제공하는 일부 정보만 반복하는 진짜 부분 지지를 무관한 인용처럼 벌점 줄 수 있다. 또한 개별 근거의 부분 지지 자체를 3분류 NLI가 항상 제대로 판정한다는 보장은 없다. Liu 방식, ALCE 자동 방식, 사람 주석의 부분 지지 처리가 완전히 같은 점수는 아니다. https://aclanthology.org/2023.emnlp-main.398.pdf

### 2.6 K104 권고: 원자 주장 및 적합한 근거 집합의 엄격 지지

본 도서관에서는 다음 지표들을 동시에 저장한다. 원자 주장 $i=1,\ldots,N$에서 $J_i=J(c_i,E^{\mathrm{allowed}}_i)$이다. 단, 접근 불가 또는 비적용 인용만 있는 경우는 U/V로 기록하고, 그런 인용은 정확성의 원래 분모에 남긴다.

$$
R_{\mathrm{present}}=\frac{\sum_i\mathbf1[|C_i|>0]}{N}.
$$

$$
R_{\mathrm{strict}}=\frac{\sum_i\mathbf1[J_i=E]}{N}.
$$

$R_{\mathrm{present}}$는 단순 표기율(links present), $R_{\mathrm{strict}}$는 근거 지지에 따른 엄격 완전성이다. 후자를 주 지표로 한다. 두 분모는 모두 인용이 필요한 원자 주장 수이며, 무인용은 0으로 들어간다.

인용 j가 올바른 근거로 기능하는지에 대해 다음을 제안한다.

$$
b_{ij}=\mathbf1[\exists S\subseteq C_i:
e_{ij}\in S,\ J(c_i,S)=E,\ 
S\text{ is an eligible inclusion-minimal sufficient set}].
$$

여기서 eligible은 해당 주장에 적용 가능한 버전·조건·접근성을 갖추고 동일 범위에서 반박하지 않는 근거라는 뜻이다. 포함-최소(inclusion-minimal)는 S에서 어느 원소를 빼도 충분하지 않다는 뜻이다. 동일 주장을 각각 단독으로 입증하는 독립적인 출처는 각각 별도의 충분 집합으로 인정할 수 있다.

$$
P_{\mathrm{strict}}=\frac{\sum_{i,j} b_{ij}\mathbf1[J_i=E]}{L},
\qquad L=\sum_i |C_i|.
$$

이 방식은 충분 집합이 있더라도 전체 인용 집합에 실제 모순이 있으면 그 주장의 엄격 인용 정확성은 0이 되도록 정한 보수적 제안이다. 정확성의 의미가 '개별 지지'인지 '완결된 주장에 실제로 기여한 올바른 인용'인지 구분하기 위해 다음 진단값도 병기한다.

$$
P_{\mathrm{edge}}=
\frac{\sum_{i,j}\mathbf1[J(c_i,\{e_{ij}\})\in\{E,P\}]}{L}.
$$

$P_{\mathrm{edge}}$는 단독 완전 또는 부분 지지를 제공한 연결 비율이다. 일부 지지를 실제 완전 지지로 과대 계산하지 않도록 $R_{\mathrm{strict}}$를 동시에 보고한다. 모든 척도는 0–1(또는 %)이다.

별도 지표:

$$
F_{1,\mathrm{strict}}=\frac{2R_{\mathrm{strict}}P_{\mathrm{strict}}}
{R_{\mathrm{strict}}+P_{\mathrm{strict}}},\quad
r_M=\frac{n_M}{N},\quad r_C=\frac{n_C+n_X}{N}.
$$

$n_M,n_C,n_X$는 주장 수준 M/C/X의 수이다. $r_M$는 누락률, $r_C$는 모순·충돌률이다. 접근 불가와 버전 위반은 각각 연결 수준과 주장 수준의 분모를 구별해 보고한다. $N=0$일 때 recall은 NA, $L=0$일 때 precision은 NA로 저장한다. 별도의 전체 답변 무응답률을 집계하고 NA를 100%로 간주하지 않는다. F1도 두 값이 모두 정의되고 합이 0이면 0, 정의되지 않은 경우 NA이다.

이 식들은 Liu/ALCE의 아이디어를 K104용으로 확장한 것이지 해당 논문의 공식 지표와 동일하지 않다. 본 제안의 수식 자체에 대한 산업 검증: not found. 이론적 설계 근거: https://aclanthology.org/2023.findings-emnlp.467.pdf ; https://aclanthology.org/2023.emnlp-main.398.pdf

### 2.7 부분 함의를 연속 지표로 보조 계측

한 원자 주장에도 조건·단위·수치·시간 등 필수 성분 $A_i$가 남아 있을 수 있다. 각 필수 성분의 가중치 $w_{ik}>0$와 지지 여부 $h_{ik}\in\{0,1\}$를 정하여:

$$
g_i=\frac{\sum_{k\in A_i}w_{ik}h_{ik}}{\sum_{k\in A_i}w_{ik}},
\qquad R_{\mathrm{slot}}=\frac{1}{N}\sum_i g_i.
$$

단위는 비율이고 1이면 모든 필수 성분이 지지됐다는 뜻이다. 인용 없음이면 모든 $h_{ik}=0$. 반드시 원문 근거 위치와 대응시킨다. 기본 제안은 모든 가중치 1이다. 다만 성분별로 1이라도 성분의 관계 자체가 근거에서 성립하지 않는 경우 엄격 지지 $J_i$는 E가 아니다. 동일 범위 반박/충돌이 있으면 별도 표기하며 엄격 통과를 허용하지 않는다.

예: 대상, 값, 조건 중 대상과 값만 근거에 있으면 $g_i=2/3$이라도 $J_i=P$. 이런 연속 점수는 오류 원인을 찾는 진단값이지 실제 주장의 참일 확률이 아니다. 0.5 같은 보편적 부분 지지 가중치가 검증됐다는 자료: not found. 참고: https://aclanthology.org/2023.emnlp-main.741/ ; https://aclanthology.org/2025.acl-long.1574/

### 2.8 반박의 수치적 판정 및 명시적 불확실성

다음은 공학 연구 도서관용 제안이다. 원문에 수치가 있으면 $x_c$와 $x_e$를 동일 단위 및 동일 측정 조건으로 변환하고 반올림 허용폭 $\epsilon$을 확인한다.

$$
D=|x_c-x_e|,\qquad
J_{\mathrm{num}}=\mathbf1[D\le\epsilon].
$$

$D$ 및 $\epsilon$은 비교 대상 물리량과 동일 단위다. 허용폭은 해당 측정 또는 표의 정밀도에 맞게 사전에 정한다. 일반적인 NLI 문헌에서 산업 시뮬레이션의 수치별 보편 허용폭은 not found. $\epsilon$이 정의되지 않으면 원문의 정확한 수치 및 반올림 표기만 비교하고 불명확하면 사람 검토로 보낸다.

보고서에 신뢰구간이 있는 경우 그 구간과 표본 수, 단위, 추정 대상(평균, 차이, 비율 등)을 주장에 보존한다. 신뢰구간이 0을 포함하는 효과 추정치를 무조건 '효과 없음' 또는 '확실히 개선'으로 바꾸지 않는다. 여기서는 통계적 결론의 타당성을 새로 검정하는 것이 아니라 원문이 주장에 부여한 의미와 강도를 유지하는 데 초점을 둔다. 가설 검정과 p값의 해석에는 Wasserstein & Lazar (2016), The American Statistician, ASA Statement on p-Values를 참고할 수 있다: https://doi.org/10.1080/00031305.2016.1154108

조건부 규칙 $A\Rightarrow B$는 A가 확인되지 않은 상황에서 B를 무조건 단정하는 근거가 아니다. '개선 후보', '실험에서 관측', '채택됨', '외부 실험으로 검증됨'을 다른 술어로 관리한다. 이 설계는 귀속과 사실성을 나누는 ExpertQA와 맥락을 나누는 CiteEval의 원리를 적용한 것이다. https://aclanthology.org/2024.naacl-long.167/ ; https://aclanthology.org/2025.acl-long.1574/

### 2.9 출처 선택의 품질 및 인용의 인과적 사용

Xu et al. (2025, ACL) CiteEval은 인용의 단순 지지 여부 외에 전체 검색 문맥, 사용자가 준 정보, 응답 내부 문맥 등을 고려하고, 인용을 추가하거나 제거해야 하는 이유를 분류한다. 따라서 다음 진단 열을 두는 것을 권고한다: 근거 부족, 오해를 일으키는 인용, 더 적합한 근거, 출처 신뢰성, 중복 여부. https://aclanthology.org/2025.acl-long.1574/ ; https://arxiv.org/html/2506.01829

한편 이 보고서의 지지 판정은 '인용된 근거가 사후에 해당 주장을 뒷받침하는가'라는 관측적 속성이다. 생성 모델이 실제로 그 근거를 사용했는지를 입증하는 것은 별도 문제다. 생성 후 인용을 붙이는 기준선은 ALCE에서 독립적으로 실험한 방식이다. 따라서 출처 지지 점수를 높였다는 이유로 모델 내부의 인과적 근거 활용을 입증했다고 쓰지 않는다. https://aclanthology.org/2023.emnlp-main.398.pdf

### 2.10 검색 관련성의 별도 측정

질의–문서 정답지와 주장–근거 정답지를 섞지 않는다. 검색 관련성 $rel(q,d)$를 독립적으로 0(무관), 1(배경), 2(부분적으로 유용), 3(직접 답변에 유용)으로 주석하는 것은 K104 제안이다. 관련 문서는 주장을 반박하는 문서도 포함할 수 있다.

$$
\operatorname{P@k}=\frac{\sum_{j=1}^k\mathbf1[rel(q,d_j)\ge 2]}{k},
\quad
\operatorname{Recall@k}=\frac{\sum_{j=1}^k\mathbf1[rel(q,d_j)\ge2]}
{|\{d:rel(q,d)\ge2\}|}.
$$

$q$는 질의, $d_j$는 j번째 검색 문서, k는 순위 깊이(문서 수)다. 고정된 관련성 정답지에서 분모가 0이면 recall은 NA다. 불완전한 풀링 정답지라면 분모는 알려진 관련 문서만임을 명시한다. 표준 정보검색 평가 및 graded relevance의 근거: Manning et al. (2008, Cambridge UP) https://nlp.stanford.edu/IR-book/html/htmledition/information-retrieval-book.html ; Kekäläinen & Järvelin (2002, JASIST) https://doi.org/10.1002/asi.10137

등급 관련성을 사용하는 nDCG의 한 가지 정의:

$$
DCG@k=\sum_{j=1}^k\frac{2^{rel(q,d_j)}-1}{\log_2(j+1)},
\quad nDCG@k=\frac{DCG@k}{IDCG@k}.
$$

$IDCG@k$는 동일 판단 집합을 이상적 순서로 배열한 DCG이며 0이면 NA. 모든 값은 무차원. nDCG는 높은 관련 문서를 높은 순위에 올리는가의 지표이지, 검색된 문서가 특정 주장을 지지하는 확률은 아니다. 순위 할인 기반 평가의 참고: https://doi.org/10.1002/asi.10137 ; https://nlp.stanford.edu/IR-book/information-retrieval-book.html

## 3. (c) 문헌의 수치, 분모, 적용 조건 및 전이 가능성

### 3.1 실제 생성 검색 답변에 대한 사람 판정

Liu, Zhang, Liang (2023, Findings of EMNLP)은 2023년 2월 말~3월 말 당시의 상용 생성 검색 엔진 응답을 평가했다. 부록 G Table 7–8의 전체 질의 평균을 확인했다.

| 2023년 연구 대상 | 인용 recall (%) | 인용 precision (%) |
|---|---:|---:|
| Bing Chat | 58.7 | 89.5 |
| NeevaAI | 67.6 | 72.0 |
| perplexity.ai | 68.7 | 72.7 |
| YouChat | 11.1 | 63.6 |
| 연구의 시스템 평균 | 51.5 | 74.5 |

출처: Liu et al. (2023), Appendix G, Tables 7 and 8, pp. 7023–7024. https://aclanthology.org/2023.findings-emnlp.467.pdf

따라서 이 실험에서 시스템별 평균 범위는 recall 11.1–68.7%, precision 63.6–89.5%였다. 분모는 각각 검증이 필요한 문장 및 해당 인용 연결이며 위 수치는 논문의 질의 평균이다. 시점·질의 분포·응답 거부율·근거 판정 정의가 달라지므로 2026년 제품의 성능이나 K104의 기대 성능으로 사용하지 않는다. 동일 논문 §3, §4 및 Appendix G: https://aclanthology.org/2023.findings-emnlp.467.pdf

### 3.2 ALCE: 자동 평가와 사람 평가 간 차이

Gao et al. (2023, EMNLP), §6 Tables 8–9에서 보고한 수치(원문 표의 반올림 값).

| 질의 집합 / 모델 구성 | 사람 recall (%) | 사람 precision (%) | ALCE recall (%) | ALCE precision (%) |
|---|---:|---:|---:|---:|
| ASQA / ChatGPT Vanilla | 74.7 | 76.6 | 75.3 | 74.4 |
| ASQA / ChatGPT Rerank | 79.3 | 81.9 | 83.9 | 80.8 |
| ASQA / Vicuna-13B Vanilla | 51.6 | 51.5 | 50.3 | 50.1 |
| ELI5 / ChatGPT Vanilla | 50.8 | 52.4 | 52.8 | 50.4 |
| ELI5 / ChatGPT Rerank | 59.7 | 60.6 | 63.0 | 60.6 |
| ELI5 / Vicuna-13B Vanilla | 13.4 | 19.2 | 13.6 | 18.1 |

출처: https://aclanthology.org/2023.emnlp-main.398.pdf (Tables 8, 9, §6, Appendix F, G.5). Appendix F는 ASQA와 ELI5에서 100개 예제를 무작위 표집해 선정 모델 출력을 주석했다고 설명한다.

위 결과는 사람과 자동 점수가 동일하지 않아도 일부 비교에서 시스템 순위가 맞을 수 있음을 보여주는 사례다. 그러나 문장/인용 개별 오분류는 평균 점수에 숨을 수 있다. 같은 연구가 인간 판정을 정답으로 할 때 보고한 개별 판정 정확도는 recall 85.1%, precision 77.6%; Cohen κ는 각각 0.698, 0.525다. 이는 사람–자동 판정 일치이지 독립 사람–사람 일치가 아니다. https://aclanthology.org/2023.emnlp-main.398.pdf

본 프로젝트에 그대로 전이할 수 없는 이유: 공개 QA 텍스트와 제조·물류 그래프의 언어, 수치, 버전, 조건부 규칙이 다르고, 사람이 정한 동일한 의미 단위로 판정하지 않을 가능성이 있다. 이는 본 보고서의 전이 위험 분석이며, 직접적인 도메인 검증치는 not found.

### 3.3 원자 사실 평가와 자동 판정 성능의 범위

| 연구 | 보고된 결과 | 분모/조건과 한계 | 원문 |
|---|---|---|---|
| Min et al. (2023), EMNLP, FActScore | ChatGPT 약 58% 원자 사실 지지; 자동 점수 추정 오차 2% 미만이라는 보고 | 사람 전기 생성 및 해당 지식원에서의 사실 정밀도와 시스템 평균 추정 오차. 인용 관계별 정확도가 아니다. | https://aclanthology.org/2023.emnlp-main.741/ |
| Li et al. (2024), Findings of ACL, AttributionBench | 미세조정 GPT-3.5의 이진 macro-F1 약 80% | 여러 기존 사람 판정 자료를 이진화한 평가; 실제 분포의 적중률이나 K104 점수가 아니다. | https://aclanthology.org/2024.findings-acl.886/ |
| Li et al. (2024), AttributionBench, Table 2 | TRUE zero-shot ID 평균 macro-F1 72.2; fine-tuned 77.2 | 4개 ID 시험 집합 평균, 단위는 0–100 점. 도메인별 편차가 남는다. | https://arxiv.org/html/2402.15089 |
| Honovich et al. (2022), NAACL, TRUE | 11개 데이터셋에서 NLI와 질의 생성–응답 기반 접근이 강하고 상호 보완적인 결과 | 여러 사실 일관성 과제의 예제별 평가. 단일 제조 인용 벤치마크 수치가 아니다. | https://aclanthology.org/2022.naacl-main.287/ |
| Thorne et al. (2018), NAACL-HLT, FEVER | 정답 근거까지 포함한 기준선 31.87%, 근거 무시 시 label accuracy 50.91% | 2018년 기준선; 두 지표의 요구 사항이 다르다. | https://aclanthology.org/N18-1074/ |
| Wadden et al. (2020), EMNLP, SciFact | 도메인 적응이 위키피디아/정치 뉴스에서 학습한 모델 대비 유용하다는 보고 | 과학 초록 중심. 직접적인 사내 지표 전이는 not found. | https://aclanthology.org/2020.emnlp-main.609/ |
| Muller et al. (2023), EMNLP, XOR-AttriQA | 정확히 정답 문자열과 일치하는 답변 중에도 최대 약 절반이 검색된 구간에서 지지되지 않았음 | 5개 언어의 교차언어 짧은 QA; 논문 초록/출판 버전에 47% 및 약 50% 표현 차이가 있어 정밀 단일값을 일반화하지 않는다. | https://aclanthology.org/2023.emnlp-main.10/ ; https://aclanthology.org/2023.emnlp-main.10.pdf |

Macro-F1은 범주별 F1의 산술평균이며 FActScore의 원자 사실 지지율, 시스템의 citation F1, Pearson 상관, 정확도와 서로 다른 값이다. 동일 열로 순위를 매겨서는 안 된다. AttributionBench의 이진화 및 평가 설정은 https://arxiv.org/html/2402.15089 에 명시돼 있다.

### 3.4 인간 판정과의 일치 및 더 넓은 인용 품질

| 연구/지표 | 값 | 분모 및 해석 | 원문 |
|---|---:|---|---|
| Liu et al. 2023, citation supports 사람 쌍별 일치 | 82.0% | 무작위 250 질의–응답 표본에 대한 주석 쌍의 동일 판정 비율 | https://aclanthology.org/2023.findings-emnlp.467.pdf |
| Liu et al. 2023, statement supported 사람 쌍별 일치 | 82.2% | 인용 집합의 문장 지지 판정 | https://aclanthology.org/2023.findings-emnlp.467.pdf |
| Liu et al. 2023, 다수 합의 대비 F1 | 91.0 / 91.1 | 앞 두 항목의 개별 판정과 다수결 간 F1, 0–100 점. κ가 아니다. | https://aclanthology.org/2023.findings-emnlp.467.pdf |
| Thorne et al. 2018, FEVER | Fleiss κ = 0.6841 | 사람의 3분류 주장 검증 | https://aclanthology.org/N18-1074/ |
| Malaviya et al. 2024, ExpertQA | 대부분 라벨에서 >85% 일치 | Engineering & Technology, Medicine 각각 60 질의를 뽑아 저자들이 기준 라벨과 비교 | https://arxiv.org/html/2309.07852 |
| Gao et al. 2023, ALCE–사람 | κ 0.698 / 0.525 | recall/precision의 사람–자동 일치 | https://aclanthology.org/2023.emnlp-main.398.pdf |
| Xu et al. 2025, CiteEval-Auto | Pearson 0.731(문장), 0.668(응답) | CiteBench metric test, 사람의 인용 품질 등급과 상관; 정확도나 지지율 아님 | https://arxiv.org/html/2506.01829 |
| Xu et al. 2025, AutoAIS recall 기준선 | Pearson 0.409(문장), 0.223(응답) | 같은 시험에서 사람 등급과의 상관; T5-XXL 기반 | https://arxiv.org/html/2506.01829 |

위 비교의 핵심은 인간 합의 자체도 계측해야 하며, 인용 품질의 정의를 넓히면 단순 NLI가 다른 지표를 측정하게 된다는 점이다. CiteEval의 점수와 ALCE의 완전 지지율은 목적이 다른 측정치이므로 하나를 다른 하나의 대체로 채택하지 않는다. https://aclanthology.org/2025.acl-long.1574/ ; https://aclanthology.org/2023.emnlp-main.398/

### 3.5 언어 및 버전 전이 조건

Muller et al. (2023, EMNLP)는 Bengali, Finnish, Japanese, Russian, Telugu의 XOR-AttriQA를 대상으로 질의 언어 및 영어로 평가하는 시나리오를 비교했다. 한국어는 해당 5개 언어에 포함되지 않는다. https://aclanthology.org/2023.emnlp-main.10.pdf

Park et al. (2021, NeurIPS Datasets and Benchmarks), KLUE는 한국어 NLI를 포함한다. 이것은 한국어 문장 수준의 함의/모순 진단을 위한 재료이나, 한영 과학 문서 인용 및 버전 그래프에 대한 직접적인 평가셋은 아니다. https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/98dce83da57b0395e163467c9dae521b-Abstract-round2.html ; https://github.com/KLUE-benchmark/KLUE

Cruz Blandón, Talur, Charron, Liu, Mansour, Federico (2025, ACL), MEMERAG은 번역된 평가 자료만 사용하는 한계를 지적하고 원어 질의와 전문가 주석을 사용하는 다국어 RAG 메타평가를 제시했다. https://aclanthology.org/2025.acl-long.1101/

따라서 아래 비교를 권고한다(제안).

| 평가 층 | 고정 조건 |
|---|---|
| KO 주장–KO 근거 | 한국어 원문 판정 |
| KO 주장–EN 근거 | 이중언어 판정자가 원문 확인 |
| EN 주장–KO 근거 | 역방향 별도 평가 |
| EN 주장–EN 근거 | 영어 원문 기준선 |
| 버전 정상/구버전/미래 버전 | 문서 버전, 효력, 조회 가능 시점 동결 |
| 정량/조건부/보류/결정 상태 | 항목별 정답 및 오류 유형 |
| 번역 경유/직접 다국어 판정 | 같은 원천·같은 주장에 대해 방법만 변경 |

특히 단위 변환, 부정 표현, 필요조건과 충분조건, '미검증'과 '실패', 시뮬레이션 결과와 현장 실험 결과의 차이를 검증한다. 국내외 제조 시뮬레이션 결정 그래프에 대해 위 여섯 이상의 층을 함께 포함하는 공개 독립 주석 자료와 검증된 계수: not found. 이 언어 층별 설계는 Muller et al.과 MEMERAG 및 PROV-O에 근거한 내부 적용 제안이다. https://aclanthology.org/2023.emnlp-main.10/ ; https://aclanthology.org/2025.acl-long.1101/ ; https://www.w3.org/TR/prov-o/

## 4. (d) 공개 검증 자료: 사람 주석 주장–근거 쌍과 부정 예제

### 4.1 우선 사용 자료와 접근 조건

공개 접근 가능과 상업적 사용 가능은 같은 뜻이 아니다. 아래 저장소의 프로젝트 라이선스와 근거 문서의 원저작권을 분리해 검토한다. 공개 링크는 확인했으나 이 채팅에서 모든 데이터 파일을 다운로드하거나 라이선스의 개별 문서별 권리관계를 전수 감사하지는 않았다. 이에 따라 권리 확인이 부족한 것은 not found로 적었다.

| 우선순위 / 자료 | 사람 주석 및 부정 사례 | 크기·단위 | 공개 경로·접근 조건 | 한계 |
|---|---|---|---|---|
| A / Stanford GenSearch (Liu et al., 2023, Findings EMNLP) | 실제 검색 답변의 문장–인용 페이지에 완전/부분/무지지. 근거 구간을 지정하며 전체 주석에는 접근 불가·상호 모순도 존재 | 8,834 train / 1,106 dev / 1,097 test 판단 예제 | https://github.com/nelson-liu/evaluating-verifiability-in-generative-search-engines ; 저장소 MIT; 웹페이지 원문 권리 별도 | 영어 중심, 문장 단위; 전체 웹페이지와 텍스트 추출 간 차이, 무인용은 쌍 데이터만으로 평가 불가 |
| A / ExpertQA (Malaviya et al., 2024, NAACL) | 전문 분야 전문가가 주장별 지지·정확성·인용 필요성·출처 신뢰성·누락 사유를 기록하고 수정 | 2,177 질의/예제, 32 분야, 484 질문 참여자 | https://github.com/chaitanyamalaviya/ExpertQA ; https://huggingface.co/datasets/cmalaviya/expertqa ; 프로젝트 MIT | 일부 근거는 URL만 포함, 모든 쌍이 엄격한 원자 명제가 아님; 원출처 권리 별도 |
| A / SciFact (Wadden et al., 2020, EMNLP) | 전문 작성 과학 주장, 근거 초록의 지지/반박과 rationale 문장; 관련 없는 초록도 진단에 활용 | 약 1.4k 주장 | https://github.com/allenai/scifact ; https://scifact.s3-us-west-2.amazonaws.com/release/latest/data.tar.gz ; https://github.com/allenai/scifact/blob/master/LICENSE.md ; 데이터 CC BY-NC 2.0 | 비상업 제한, 과학 초록 위주, 일부 시험 정답 공개 제약; 무관 초록을 모두 인간이 검토한 반박으로 취급 금지 |
| A / FEVER (Thorne et al., 2018, NAACL-HLT) | support/refute/NEI 및 지지·반박의 문장 ID 집합 | 185,445 주장 | https://fever.ai/dataset/fever.html ; https://zenodo.org/records/4925954 ; 위키피디아 적용 약관 또는 CC BY-SA 3.0(해당 배포 조건) https://huggingface.co/datasets/fever/fever/blob/main/README.md | 위키 기반 수정 주장; NEI는 null evidence로 실제 부정 passage 쌍과 다름; 블라인드 시험 정답 비공개 |
| A / ALCE (Gao et al., 2023, EMNLP) | ASQA/ELI5의 사람 citation recall 및 개별 citation precision 판정. 부정·부분 지지 포함 | Appendix F의 표집 100 예제 및 선정 모델 응답 | https://github.com/princeton-nlp/ALCE ; human_eval 폴더, eval.py 및 download_data.sh; 저장소 MIT | 공개 QA 및 추출 구간; 원 데이터별 라이선스 별도, 사람 라벨 없는 전체 데이터와 주석 부분을 혼동 금지 |
| B / AIS (Rashkin et al., 2023, CL) | CNN/DM, QReCC, Wizard of Wikipedia, ToTTo의 사람 귀속 판정; 비지지 사례 | 네 개 원천 데이터셋 | https://github.com/google-research-datasets/AIS ; CC BY 4.0 저장소, 원 데이터셋 별도 다운로드/매핑 필요; 2026-02-13 archive 표시 | 원 입력/원문이 CSV에 모두 들어 있지 않음; 요약·대화·표 설명 등이 포함되므로 개별 citation edge와 동일하지 않음 |
| B / AttrScore (Yue et al., 2023, Findings EMNLP) | attributable, extrapolatory, contradictory; 실제 New Bing 대상 수동 큐레이션 시험 세트 및 재가공 훈련 자료 | 12 도메인 수동 큐레이션 시험 자료 | https://github.com/OSU-NLP-Group/AttrScore ; https://aclanthology.org/2023.findings-emnlp.307/ ; 개별 데이터 사용 조건의 완전 확인 not found | 사람 평가 시험과 재가공 학습 자료를 분리; 모든 샘플에 독립 직접 주석이 있는 것으로 간주 금지 |
| B / AttributionBench (Li et al., 2024, Findings ACL) | 기존 7개 자료 통합, 균형 이진 귀속 라벨, ID/OOD | 단위는 claim–evidence instance; 4 ID/3 OOD 원천 | https://osu-nlp-group.github.io/AttributionBench/ ; https://huggingface.co/datasets/osunlp/AttributionBench ; https://github.com/OSU-NLP-Group/AttributionBench ; 통합 자료의 일괄 재배포 조건 확정 not found | 부분/반박 등 원래 세분류를 이진화, 출처 자료와 중복되므로 독립 시험으로 이중 사용 금지 |
| B / HAGRID (Kamalloo, Jafari, Zhang, Thakur, Lin, 2023, arXiv preprint) | MIRACL 관련 구간에 GPT-3.5 답변 생성 후 사람의 informativeness/attributability 판정 | train 1,922 질의, 3,214 답변, 754 attribution 주석; dev 716 질의, 1,318 답변, 826 attribution 주석(저장소 표의 건수) | https://github.com/project-miracl/hagrid ; https://huggingface.co/datasets/miracl/hagrid ; 저장소 Apache-2.0, 원문 권리 별도 | 영어 MIRACL 부분, 후보 구간이 주어진 생성 평가; 모든 답변에 attribution 판정이 있는 것은 아님 |
| B / XOR-AttriQA (Muller et al., 2023, EMNLP) | 질의–답변–검색 구간의 교차언어 귀속, 사람 긍정/부정 판단 | 약 10,000 주석 예제, 5개 언어 | https://github.com/google-research/google-research/tree/master/xor_attriqa ; 논문 https://aclanthology.org/2023.emnlp-main.10.pdf ; 개별 자료의 재배포 조건 확인 not found | 한국어 없음, 짧은 QA 중심, 번역 경유 시 의미 변형 가능 |
| B / CiteBench (Xu et al., 2025, ACL) | 인용 수정·문맥 귀속·품질 등급, 누락과 부적절한 인용을 세분류 | 3,948 질의; metric dev 200 응답, metric test 1,000 응답 | https://github.com/amazon-science/CiteEval ; 저장소 README의 Google Drive 배포, CC BY-NC 4.0 표시; 원천별 조건은 https://arxiv.org/html/2506.01829 Appendix C.3 | full dev/test는 사람 주석 없는 부분 포함; 사람 주석이 있는 metric dev/test만 메타평가, 비상업 제한 |
| C / KLUE-NLI (Park et al., 2021, NeurIPS D&B) | 한국어 premise–hypothesis의 NLI 주석, 중립 및 모순 부정 사례 | 8개 KLUE 과제 중 NLI; 별도 인용 관계가 아님 | https://github.com/KLUE-benchmark/KLUE ; https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/98dce83da57b0395e163467c9dae521b-Abstract-round2.html ; 구체적인 사용 조건은 저장소 확인 | 한국어 문장 단위의 진단 자료; 실제 연구 보고서 인용 쌍의 대체 정답지 아님 |

추가 원문: HAGRID https://arxiv.org/abs/2307.16883 ; AttributionBench https://arxiv.org/html/2402.15089 ; ExpertQA https://aclanthology.org/2024.naacl-long.167/ ; SciFact https://aclanthology.org/2020.emnlp-main.609/ ; ALCE https://aclanthology.org/2023.emnlp-main.398/ ; CiteEval https://aclanthology.org/2025.acl-long.1574/

### 4.2 가장 직접적으로 재현할 수 있는 공개 자료: Stanford GenSearch

Liu et al. 공개 저장소의 verifiability_judgments 파일에 있는 라벨 분포를 그대로 정리했다.

| 분할 | complete_support | partial_support | no_support | 합계 |
|---|---:|---:|---:|---:|
| train | 6,415 | 1,552 | 867 | 8,834 |
| dev | 830 | 165 | 111 | 1,106 |
| test | 797 | 183 | 117 | 1,097 |

출처: 저자 공개 저장소의 Verifiability Judgments 절. https://github.com/nelson-liu/evaluating-verifiability-in-generative-search-engines

공개 gzipped JSONL은 질의, 전체 답변, 평가 대상 문장, 출처 제목과 텍스트, 원문 URL, source_supports_statement, source_localized_evidence를 포함한다. 근거 위치의 원문 문자열이 추출 텍스트에서 누락될 수 있다는 점도 README에서 경고한다. 동일 질의가 서로 다른 분할에 들어가지 않도록 나눴다고 명시되어 있다. https://github.com/nelson-liu/evaluating-verifiability-in-generative-search-engines

중요: 이 파일은 인용이 붙어 있는 문장–출처 쌍의 자료다. 인용이 없는 문장까지 포함하는 완전성은 별도 human_evaluation_annotations.jsonl의 statement_is_verification_worthy, statement_supported, citation_annotations에서 복원해야 한다. 원래 쌍 데이터만으로 문서 전체 citation recall을 계산해서는 안 된다. https://github.com/nelson-liu/evaluating-verifiability-in-generative-search-engines

### 4.3 실제 부정 자료의 사례와 형식

FEVER 공식 데이터 설명은 예제로 claim ID 62037의 영화배우 관련 주장에 복수 충분 문장 집합, ID 78526의 인물 아버지 이름 관련 주장에 refutes 문장 ID, ID 137637의 궁전 건설 관련 주장에 NEI와 null evidence를 보여준다. 원문 문구를 여기 복제하지 않고, ID로 확인하도록 한다. https://fever.ai/dataset/fever.html

K104에 적용 시 다음을 구별한다.

- 명시적 반박: FEVER refutes, SciFact refutes, AttrScore contradictory.
- 자료 부족 또는 무관: Stanford no_support와 AttrScore extrapolatory 등. 원 라벨의 정의 차이를 보존한다.
- 부분 지지: Stanford partial_support, ALCE의 사람 주석. 원자화 이전 복합 문장일 수 있다.
- 누락: 전체 답변 구조에서 검증 필요하지만 인용이 없는 문장/주장을 복원해야 한다.
- 공동 근거: FEVER처럼 한 세트 전체가 필요한 사례를 포함한다.
- 서로 모순되는 인용 및 접근 불가: Stanford의 원래 전체 주석 구조를 사용한다.

출처: https://fever.ai/2018/task.html ; https://github.com/allenai/scifact ; https://aclanthology.org/2023.findings-emnlp.307/ ; https://github.com/nelson-liu/evaluating-verifiability-in-generative-search-engines ; https://aclanthology.org/2023.emnlp-main.398.pdf

### 4.4 내부에서 추가해야 하는 어려운 부정 사례

다음은 문헌에서 확인된 관계 레이블을 적용한 내부 테스트 제작 제안이지 실제 사람 주석 결과가 아니다.

| 음성 유형 | 구성 방법 | 기대 판정 |
|---|---|---|
| 같은 주제의 틀린 대상 | 다른 장비·공장·보드·공정의 측정 보고서 | V 또는 N |
| 값만 변경 | 10을 100으로, ms를 s로 잘못 옮기되 범위는 동일 | C 또는 U |
| 조건 제거 | A일 때 B를 항상 B로 바꿈 | P/N |
| 분모 변경 | 시드 평균을 모든 시드 통과로 바꿈 | P 또는 C |
| 상태 변경 | 제안을 채택, 시뮬레이션을 실측으로 바꿈 | C 또는 V/N |
| 구·신버전 혼용 | 과거 결정 시점에 없던 노드를 인용 | V |
| 반박 출처만 첨부 | 동일 조건에서 반대 효과를 보고한 출처 | C |
| 두 출처 충돌 | 동일 조건의 지지와 반박 근거를 모두 제공 | X |
| 미인용 | 주장만 남기고 링크 삭제 | M |
| 링크만 존재 | DOI는 유효하나 해당 주장과 무관 | N |
| 한영 의미 변형 | 'may'를 '반드시'로 번역, 부정 또는 조건을 누락 | P/C |
| 충분한 다중 근거 | 서로 다른 구간이 공동으로 근거를 완성 | 집합 E, 개별 P |

합성 음성은 실제 실패 유형을 충분히 포함하는지 별도 검토하고, 합성 시험 점수를 자연 발생 오류에 대한 성능으로 과장하지 않는다. 설계 근거: https://aclanthology.org/2023.findings-emnlp.307/ ; https://aclanthology.org/N18-1074/ ; https://aclanthology.org/2023.emnlp-main.398.pdf ; https://www.w3.org/TR/prov-o/

## 5. (e) 재현 가능한 비교: 기준선, 봉인 사례, 주석자 합의, 무효화 조건

### 5.1 두 가지 실험을 분리

실험 A — 평가기 검증(meta-evaluation): 같은 질문, 같은 답변, 같은 실제 인용, 같은 원문 구간을 여러 자동 평가기에 준다. 사람이 독립 판정한 정답과 일치하는지 검증한다. 실제 인용은 고정한다.

실험 B — 도서관 시스템의 인용 품질 비교: 기준 시스템과 새 시스템이 같은 질의와 문서 스냅숏을 사용하여 서로 다른 인용을 생성할 수 있다. 사람 판정에 따른 실제 $R_{\mathrm{strict}},P_{\mathrm{strict}}$의 차이를 검증한다. 평가기가 자기 자신이 생성한 근거에 유리하게 채점하는 것을 막기 위해 사람 평가를 독립시킨다.

이 구분은 ALCE의 시스템 생성 평가와 TRUE·AttributionBench의 자동 평가기 비교 목적을 구분해 도출한 실험 설계다. https://aclanthology.org/2023.emnlp-main.398/ ; https://aclanthology.org/2022.naacl-main.287/ ; https://aclanthology.org/2024.findings-acl.886/

### 5.2 비교 팔과 기준선

| 팔 | 고정할 방법 | 목적 |
|---|---|---|
| B0 | 모든 실제 인용을 정답으로 처리하고 인용 표시가 있는 주장만 '완전'으로 처리 | 존재만 검사하는 나쁜 기준선; 실제 부정 예제에서 과대평가되는지 확인 |
| B1 | ALCE 방식: 문장 + TRUE NLI, 근거 연결, 인용 제거 규칙 | 공개 재현 가능한 의미 판정 기준선 |
| B2 | 동일 원자 주장/근거 구간을 사용하는 3분류 NLI 또는 AttrScore, 다국어 직접 판정과 번역 경유를 분리 | 분해 및 반박 라벨의 기여 |
| C1 | 원자 주장 + 버전/조건 확인 + 개별 관계 및 충분 집합 + U/V/X 별도 표기 | 제안 방식 |
| C1-ablation | C1에서 원자화·버전 검사·공동 근거 검사 중 하나씩만 비활성화 | 각 구성 요소의 효과 분리 |
| Gold | 평가기 출력을 보지 않은 두 독립 주석자와 제3 조정자 | 성능 비교용 정답지 |

B1은 ALCE 원문 및 저자 저장소, B2는 AttrScore, TRUE 및 XOR-AttriQA에서 참조한다. https://github.com/princeton-nlp/ALCE ; https://github.com/OSU-NLP-Group/AttrScore ; https://aclanthology.org/2022.naacl-main.287/ ; https://aclanthology.org/2023.emnlp-main.10/

평가기 이름만 같아도 모델 체크포인트, 입력 절단, 문장 분해기, 프롬프트, 임계값, 문맥 크기, 온도, seed, 출력 파서가 바뀌면 다른 구성으로 기록한다. 테스트 후 임계값을 다시 맞추지 않는다. 정보검색 테스트 데이터에 맞추어 조정하는 문제는 Manning et al. (2008)에서 지적한다. https://nlp.stanford.edu/IR-book/html/htmledition/information-retrieval-system-evaluation-1.html

### 5.3 표본, 독립 정답지 및 시간 누출 차단

초기 내부 설계안(모두 제안 수치이며 검증된 표본 규모가 아님):

- 질문 가족 100개를 우선 구성하여 옛 용어, 조건 규칙, 계측 수치, 결정 상태, 미해결 주장 등 5개 층에 각각 20개씩 배치한다.
- 40개 가족은 개발, 20개 가족은 튜닝, 40개 가족은 봉인 시험으로 나눈다. 가능하면 마지막 버전 및 한 영역(예: 하나의 독립 공정 분야)을 OOD 시험으로 추가 보류한다.
- 가족마다 KO/EN 표현을 함께 묶어 동일 가족이 다른 분할에 걸치지 않게 한다. 동일 논문의 번역·보고서 재작성·공통 원천 근거·결정 계보도 누출 검사에 포함한다.
- 각 질문에서 전체 답변의 모든 검증 필요 주장을 수집하고, 근거 긍정·부분·반박·무관·버전오류·무인용을 포함한다. 음성 보강표본과 자연 빈도 표본은 따로 기록한다.
- 질문–문서 관련성은 후보 결과의 합집합을 시스템명을 가린 채 평가하고, 주장–근거 지지는 별도의 판정 화면에서 평가한다. 근거 판정 시 검색 순위는 숨긴다.

위의 숫자는 초기 예산을 정하기 위한 선택이며 합격을 보장하는 통계적 검정력 수치가 아니다. 질문 가족의 변동성·실제 차이·상관을 파일럿으로 측정하고 이후 독립 시험 규모를 결정해야 한다. 본 도서관에 필요한 검정력 기반 정확한 표본 수: not found. 방법론적 근거: https://nlp.stanford.edu/IR-book/html/htmledition/information-retrieval-system-evaluation-1.html ; https://arxiv.org/html/2402.15089

### 5.4 사람 주석 절차 및 판정자 일치

권고 절차:

1. 사람 주석자 A/B가 답변 작성자와 평가기 예측을 보지 않은 채 독립적으로 주장 경계, 인용 필요 여부, 관계 레이블, 근거 위치를 기록한다.
2. A/B는 각각 고정된 원문 버전과 기준 시점, 동일한 평가 지침을 사용한다. 번역은 보조 도구이며 원문 판정 이유를 남긴다.
3. 근거 집합이 필요할 때 가능한 충분 집합을 기록한다. 단일 구간 판정과 집합 판정을 각각 수행한다.
4. 합의율은 제3자 조정 전 자료에서 계산한다. 불일치는 조정자가 근거를 확인해 해결한다. 해결되지 않은 사례는 U/X로 남기거나 어려운 시험 층으로 따로 표시한다.
5. 원자 주장 경계 자체의 일치와 인용 관계의 일치를 분리한다. 동일 원자 주장 ID를 부여하기 전의 segmentation 성능도 별도 보고한다.

AIS 및 Liu et al.의 주석 지침, CiteEval의 blind passes와 품질 관리가 선행 근거다. https://aclanthology.org/2023.cl-4.2/ ; https://aclanthology.org/2023.findings-emnlp.467.pdf ; https://arxiv.org/html/2506.01829

두 판정자의 동일 판단 비율:

$$
p_o=\frac{1}{m}\sum_{u=1}^{m}\mathbf1[a_u=b_u].
$$

$a_u,b_u$는 u번째 동일 관측 단위의 A/B 판정, m은 두 사람이 모두 판정한 관측 단위 수다.

Cohen's kappa:

$$
p_e=\sum_{\ell\in\mathcal{L}}p_{A,\ell}p_{B,\ell},
\qquad \kappa=\frac{p_o-p_e}{1-p_e}.
$$

$p_{A,\ell},p_{B,\ell}$는 각 판정자가 범주 $\ell$을 선택한 주변 비율, $\mathcal{L}$은 레이블 집합이다. κ는 무차원이며 $p_e=1$이면 정의되지 않는다. 두 사람 모두 한 범주만 사용하는 경우 높은 원시 일치만으로 충분한 판정 품질을 주장하지 않는다. 출처: Jacob Cohen (1960), A Coefficient of Agreement for Nominal Scales, Educational and Psychological Measurement 20(1), 37–46. https://doi.org/10.1177/001316446002000104

평가자가 3명 이상일 때 동일 문항을 여러 명이 독립 평가하는 설계라면 Fleiss κ 등의 지표를 선택하고, 누락 주석 및 평가자 배정 방식도 명시한다. 우연 일치 보정 지표의 다평가자 비교 및 불균형 문제 참고: https://pmc.ncbi.nlm.nih.gov/articles/PMC5965565/ ; FEVER의 Fleiss κ 적용 사례 https://aclanthology.org/N18-1074/

### 5.5 자동 평가기 자체의 판정 정확성

사람 Gold의 E를 양성으로, 나머지 평가 대상 레이블을 음성으로 놓는 이진 진단을 추가한다. TP는 실제 E이며 자동도 E, FP는 실제 E가 아닌데 자동 E, FN은 실제 E인데 자동 E가 아님, TN은 나머지 건수다.

$$
\operatorname{Acc}=\frac{TP+TN}{TP+FP+FN+TN},
\quad
P_+=\frac{TP}{TP+FP},\quad
R_+=\frac{TP}{TP+FN}.
$$

$$
F_{1,\ell}=\frac{2P_\ell R_\ell}{P_\ell+R_\ell},
\qquad
\operatorname{MacroF1}=\frac{1}{|\mathcal L|}\sum_{\ell\in\mathcal L}F_{1,\ell}.
$$

위 식의 분모는 평가된 쌍 또는 근거 집합의 건수다. 레이블별로 one-vs-rest를 적용한다. 예측과 실제가 모두 없는 레이블의 처리(NA 또는 0)는 사전에 고정한다. 이 보고서의 공개 기준선 계산은 실제 존재하는 클래스만 포함하고, 클래스 정답이 존재하나 모델이 한 건도 맞히지 못하면 0으로 처리한다. AttributionBench의 macro-F1 사용 근거: https://arxiv.org/html/2402.15089

특히 모순 오통과율을 별도 공개한다.

$$
\operatorname{FalseAccept}_{C,X,V}
=\frac{\#\{u:y_u\in\{C,X,V\},\hat y_u=E\}}
{\#\{u:y_u\in\{C,X,V\}\}}.
$$

$y_u$는 사람 합의 라벨, $\hat y_u$는 자동 예측이다. 이 식은 K104 제안이고 분모가 0이면 NA이다. 모순과 버전 오류를 실제 지지로 판정하는 오류는 단순 무인용과 구별하여 취급한다.

### 5.6 공개 held-out 기준선: 공개된 인간 라벨 수로 직접 재계산

Stanford GenSearch의 저자 제공 held-out test는 1,097개로 complete 797, partial 183, no_support 117이다. 이 수치는 https://github.com/nelson-liu/evaluating-verifiability-in-generative-search-engines 에서 확인했다.

B0가 모든 쌍을 complete_support로 예측하면, 3분류 혼동표는 다음과 같다. 이는 원문 공개 건수로 산출한 결과이며 새로운 모델 실행 결과가 아니다.

| 실제 \ 예측 | complete | partial | no_support |
|---|---:|---:|---:|
| complete | 797 | 0 | 0 |
| partial | 183 | 0 | 0 |
| no_support | 117 | 0 | 0 |

정확도 $797/1097\approx72.65\%$. Complete F1은 $2\times797/(1097+797)=1594/1894\approx84.16\%$, partial과 no_support F1은 0이므로 3분류 macro-F1은 약 28.05%. 완전 지지 vs 나머지의 이진 macro-F1은 약 42.08%. 불완전/무지지 300건의 오통과는 300/300 = 100%다.

이 수치는 부정 예제가 적은 환경에서 accuracy 하나만 사용할 때의 위험을 보여주는 재현 가능한 산술 기준선이다. 실제 B1/C1 예측을 실행하지 않았으므로 K104의 모델별 정확도 차이: not found.

### 5.7 버전 그래프 가상 봉인 사례: 같은 인용에 대해 두 지표 구현 비교

다음은 채점 계약 자체의 단위 시험으로 설계한 **완전히 가상인 내부 fixture**다. 실측 데이터나 독립 전문가 주석이 아니다. 공개 데이터의 숫자를 전용하지 않았다.

질의: '옛 용어 Old-R에 해당하는 현재 이름, 조건 K에서의 규칙 효과와 채택 여부를 시점 t0 기준으로 알려줘.'

원천 근거:

| 근거 ID | 시점 t0의 원문 내용(가상) | 가용성 |
|---|---|---|
| e1 | Old-R은 R의 구 명칭이다. | 정상 |
| e2 | 조건 K의 비교 실험 ID는 run-17이다. | 정상 |
| e3 | run-17에서 R 적용 후 대조군 대비 비용 차이는 -2 CU였다. | 정상 |
| e4 | 유량 측정값은 10 g/s였다. 온도 기록은 없다. | 정상 |
| e5 | 조건 K에서 정지 시간은 증가했다. | 정상 |
| e6 | 센서 W의 독립 실험 보고서라고 표시됐으나 근거 원문 조회 불가. | 접근 불가 |
| e7 | R은 t1에서 채택되었다. t1은 t0 이후이다. | 미래 버전 |
| e8 | 다른 공장과 다른 규칙의 배경 보고서. | 정상·무관 |

CU는 가상의 cost unit, g/s는 질량 유량 단위다. 모든 값과 ID는 fixture에만 해당한다. 아래 주장은 t0의 동일 스냅숏을 대상으로 한다.

| 주장 | 실제 인용 | 개별 관계 | 집합 판정 |
|---|---|---|---|
| c1: Old-R은 R의 구 명칭 | e1 | E | E |
| c2: 조건 K의 R 적용 비용 차이는 -2 CU | e2, e3, e8 | P, P, N | E (e2+e3 공동 근거) |
| c3: 20 °C에서 유량 10 g/s가 측정됨 | e4 | P | P |
| c4: 조건 K의 정지 시간이 감소 | e5 | C | C |
| c5: R은 별도 현장 실험에서 검증됨 | 없음 | 해당 없음 | M |
| c6: W의 독립 실험값이 0.8임 | e6 | U | U |
| c7: R은 t0 이전에 채택됨 | e7 | V | V |

$c_2$는 동일 run ID를 통해 K와 결과가 연결되어 하나의 원자 관계가 성립하는 multi-hop 사례다. $c_3$은 핵심 측정값을 설명하는 온도 조건이 빠진 사례다. $c_7$은 당시 판단 재현 모드의 미래 정보 누출 검사다.

| 계측 | B0: 표기만 검사 | C1: 엄격 의미·버전 규칙 | 분모 |
|---|---:|---:|---|
| 인용 존재율 | 6/7 = 85.71% | 6/7 = 85.71% | 7개 검증 필요 주장 |
| 주장 완전성 | 6/7 = 85.71% (잘못된 대리값) | 2/7 = 28.57% | 7개 주장 |
| 인용 정확성 | 8/8 = 100% (잘못된 대리값) | 3/8 = 37.50% | 8개 연결 |
| 인용 F1 | 12/13 = 92.31% | 12/37 = 32.43% | 위 비율의 조화평균 |
| 단독 완전/부분 지지 연결률 | 계산하지 않음 | 4/8 = 50.00% | 8개 연결 |
| 누락 주장률 | 1/7 = 14.29% | 1/7 = 14.29% | 7개 주장 |
| 직접 모순 주장률 | 미검출 | 1/7 = 14.29% | 7개 주장 |
| 접근 불가 및 버전 위반 | 미검출 | 각각 1/8 = 12.50% | 8개 연결 |

C1 엄격 정확성의 분자 3은 c1-e1, c2-e2, c2-e3이다. e4는 실제로 일부 성분을 지지하지만 c3 전체는 입증하지 않으므로 엄격 정확성에는 미포함하고 단독 지지 연결률에는 포함한다. 동일 답변에 관한 비교이므로 C1 점수가 낮아지는 것이 실제 시스템의 답변 품질이 악화되었다는 뜻이 아니다. 과대평가를 막는 채점 규칙이 다른 것이다.

이 fixture를 본 보고서에서 설계했으므로 평가기 개발자에게 이미 공개된 사례이며 엄밀한 의미의 독립 봉인 시험으로 부를 수는 없다. 실제 독립 held-out 사례는 주석자와 평가기 개발자에게 분리 보관하고 시험 당시 처음 공개해야 한다. 독립 주석을 완료한 사내 held-out 데이터: not found.

### 5.8 합의율 계산의 가상 검산

위 fixture의 연결 순서에 대해 가상 판정 A = [E,P,P,N,P,C,U,V], B = [E,P,N,N,P,C,U,V]라고 놓는다. 8개 연결 중 7개가 일치하므로 $p_o=7/8=0.875$. A/B의 범주별 주변비율을 곱해 합하면 $p_e=12/64=0.1875$, 따라서 $\kappa=(0.875-0.1875)/(1-0.1875)=0.84615$이다. 이 수치는 수식 검산용이며 실제 주석자 두 사람의 합의 결과가 아니다. Cohen 식의 출처: https://doi.org/10.1177/001316446002000104

### 5.9 재현 코드: 공개 분포 검산, 실제 공개 파일 로드, 고정 입력의 비교

아래 Python 코드는 제안한 재현 스크립트이며 이 대화에서 원격 데이터 다운로드/모델 추론을 실행한 것은 아니다. 공개 분포와 가상 fixture 결과는 위에서 산술로 직접 확인했다. Python 표준 라이브러리만 사용한다. 외부 파일을 실행하지 않고 데이터로만 읽는다.

~~~python
from collections import Counter
from pathlib import Path
import gzip
import hashlib
import json
import math

LABELS = ("complete_support", "partial_support", "no_support")

def macro_f1(gold, pred, labels):
    if len(gold) != len(pred):
        raise ValueError("different lengths")
    scores = []
    for lab in labels:
        tp = sum(g == lab and p == lab for g, p in zip(gold, pred))
        fp = sum(g != lab and p == lab for g, p in zip(gold, pred))
        fn = sum(g == lab and p != lab for g, p in zip(gold, pred))
        denom = 2 * tp + fp + fn
        scores.append(2 * tp / denom if denom else 0.0)
    return sum(scores) / len(scores)

# Reconstruct only the counts published by the dataset maintainers.
gold = [LABELS[0]] * 797 + [LABELS[1]] * 183 + [LABELS[2]] * 117
pred = [LABELS[0]] * len(gold)
assert len(gold) == 1097
print("always-complete accuracy:", sum(g == p for g,p in zip(gold,pred)) / len(gold))
print("always-complete 3-class macro F1:", macro_f1(gold,pred,LABELS))
binary = [int(g == LABELS[0]) for g in gold]
print("always-complete binary macro F1:", macro_f1(binary,[1]*len(binary),[0,1]))

# Optional: download the public files using the links in the authors' README,
# then save them under a frozen data directory. Do not tune on the test split.
def load_jsonl_gz(path):
    path = Path(path)
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    with gzip.open(path, "rt", encoding="utf-8") as f:
        rows = [json.loads(line) for line in f if line.strip()]
    print(path.name, "sha256", digest, "rows", len(rows))
    return rows

def validate_public_splits(train, dev, test):
    sets = [{row["query"] for row in split} for split in (train,dev,test)]
    assert not (sets[0] & sets[1] or sets[0] & sets[2] or sets[1] & sets[2])
    for name, rows in zip(("train","dev","test"), (train,dev,test)):
        print(name, Counter(row["source_supports_statement"] for row in rows))
    assert Counter(row["source_supports_statement"] for row in test) == Counter({
        "complete_support": 797,
        "partial_support": 183,
        "no_support": 117
    })

# An evaluator's predictions must be serialized one-to-one with rows.
# Example actual evaluation after obtaining data:
# train = load_jsonl_gz("frozen/verifiability_judgments_train.jsonl.gz")
# dev = load_jsonl_gz("frozen/verifiability_judgments_dev.jsonl.gz")
# test = load_jsonl_gz("frozen/verifiability_judgments_test.jsonl.gz")
# validate_public_splits(train, dev, test)
# gold = [r["source_supports_statement"] for r in test]
# preds = json.loads(Path("frozen-predictions.json").read_text(encoding="utf-8"))
# assert len(preds) == len(gold)
# assert set(preds) <= set(LABELS)
# print(macro_f1(gold, preds, LABELS))
# For a real experiment also require stable row ID or content hash per prediction,
# not just same length; document versions and model/prompt hashes in manifest.

def ratio(n,d):
    return n/d if d else None

def harmonic(a,b):
    if a is None or b is None:
        return None
    return 2*a*b/(a+b) if a+b else 0.0

# Each row: (set_label, [(edge_label, strict_correct), ...])
fixture = [
    ("E", [("E",1)]),
    ("E", [("P",1),("P",1),("N",0)]),
    ("P", [("P",0)]),
    ("C", [("C",0)]),
    ("M", []),
    ("U", [("U",0)]),
    ("V", [("V",0)])
]
n = len(fixture)
l = sum(len(edges) for _,edges in fixture)
present = ratio(sum(bool(edges) for _,edges in fixture),n)
strict_recall = ratio(sum(label == "E" for label,_ in fixture),n)
strict_precision = ratio(sum(ok for label,edges in fixture
                             for _,ok in edges if label == "E"),l)
edge_support = ratio(sum(label in ("E","P") for _,edges in fixture
                         for label,_ in edges),l)
print("B0", present, 1.0, harmonic(present,1.0))
print("C1", strict_recall, strict_precision,
      harmonic(strict_recall,strict_precision), edge_support)
assert n == 7 and l == 8
assert math.isclose(harmonic(strict_recall,strict_precision),12/37)

def cohen_kappa(a,b):
    assert len(a) == len(b) and a
    m = len(a)
    ca,cb = Counter(a),Counter(b)
    po = sum(x==y for x,y in zip(a,b))/m
    pe = sum(ca[k]*cb[k] for k in ca.keys()|cb.keys())/(m*m)
    return po, None if pe == 1 else (po-pe)/(1-pe)

print("synthetic agreement",cohen_kappa(
    ["E","P","P","N","P","C","U","V"],
    ["E","P","N","N","P","C","U","V"]
))
~~~

公开模型复现入口：

~~~bash
git clone https://github.com/princeton-nlp/ALCE.git
cd ALCE
# 실제 실험 전 검토한 commit SHA로 checkout하고 의존성 버전을 기록한다.
# README에 따라 데이터 및 요구 모델을 설치한 후:
bash download_data.sh
python eval.py --f path/to/asqa_result.json --citations --qa
python eval.py --f path/to/eli5_result.json --citations --claims_nli
~~~

이는 원 저장소 README의 공개 평가 명령을 참고한 실행 예시다. 실제 파일명·필수 의존성·모델 라이선스·외부 API 요구를 확인해야 한다. https://github.com/princeton-nlp/ALCE

주의: ALCE의 원래 점수와 C1의 원자 주장 점수는 다른 단위다. 동일 인간 gold 경계에서도 비교하고, 추가적으로 원래 문장 수준으로 투영한 결과도 별도 보고한다. Stanford의 3분류 쌍 시험을 이진 NLI 기준선과 비교할 때는 complete vs noncomplete로 통일하고, C1 다분류 자체의 성능은 별도의 원래 라벨 시험으로 비교한다. 동일 라벨 정의가 아닌 것을 순위 비교하지 않는다.

### 5.10 실제 비교를 수행할 때의 집계 및 불확실성

각 질문 가족 $q$에 대해 기준선 B와 후보 C의 점수 차이 $d_q=m_C(q)-m_B(q)$를 계산한다.

$$
\overline{\Delta}=\frac{1}{Q}\sum_{q=1}^{Q}d_q.
$$

$Q$는 비교 가능한 질문 가족 수, $m$은 0–1 단위 지표이다. $\overline{\Delta}\times100$은 퍼센트포인트(pp) 차이다. 같은 질문 가족의 KO/EN, 여러 주장 및 여러 인용은 함께 묶어 재표집한다. 본 제안은 질문 가족 단위 paired bootstrap으로 95% 구간을 구하고 micro와 macro를 함께 공개하는 것이다. Bootstrap의 고전적 방법 출처: Bradley Efron (1979), Bootstrap Methods: Another Look at the Jackknife, Annals of Statistics 7(1), 1–26, https://doi.org/10.1214/aos/1176344552

$$
R_{\mathrm{micro}}=\frac{\sum_q \sum_i \mathbf1[J_{qi}=E]}{\sum_q N_q},\quad
R_{\mathrm{macro}}=\frac{1}{|\mathcal Q_R|}\sum_{q\in\mathcal Q_R}R(q).
$$

$N_q$는 해당 응답의 검증 필요 주장 수, $\mathcal Q_R$은 지표가 정의된 질의 집합이다. precision도 각 분모를 인용 연결 수 $L_q$로 바꿔 계산한다. 무응답·인용 없음·접근 실패 빈도를 별도 표기하고 macro의 분모를 고정·공개한다. 실험 A의 평가기는 고정 주장 경계를 사용하므로 paired 비교가 직접 가능하다. 실험 B에서는 응답이 달라지므로 질문 가족별 점수 및 별도 gold 답변 요구 항목 충족률을 사용한다.

인용 완전성만 높이는 시스템이 어려운 주장 자체를 빼는 문제를 감시한다. Gold 필수 답변 항목 집합 $H_q$에 대하여 독립 평가자가 확인한 충족 건수로 다음 진단값을 기록한다.

$$
R_{\mathrm{answer}}=\frac{|\{h\in H_q:\operatorname{addressed}(h)=1\}|}{|H_q|}.
$$

이것은 별도의 답변 완전성 진단이며 citation recall이 아니다. 분모는 Gold 요구 항목 수다. ALCE의 correctness 평가와 citation quality 분리 및 shortcut 분석(§3.2–3.4)이 설계 근거다. https://aclanthology.org/2023.emnlp-main.398.pdf

제안: 자동 점수의 절대 오차도 계산한다.

$$
MAE_R=\frac{1}{Q}\sum_q|\widehat R(q)-R_{\mathrm{human}}(q)|,\qquad
MAE_P=\frac{1}{Q}\sum_q|\widehat P(q)-P_{\mathrm{human}}(q)|.
$$

단위는 비율 또는 pp. 사람이 평가 불가능한 항목은 이유와 함께 분리하며, 자동 평가 실패를 사후에 제외하지 않는다. 평균 차이 외에 클래스별 macro-F1, 혼동표, 언어·버전 층별 차이 및 모순 오통과도 보고한다. 산업 분야에서 통용되는 MAE 합격 한계: not found.

### 5.11 무엇이 제안 방식을 무효화하는가?

아래 조건은 사전등록할 **제안 채택 계약**이다. 프로젝트에서 승인된 기존 합격선이 아니라 운영 위험을 드러내기 위해 본 보고서가 선택한 초기 기준이다. 수치는 검정력 및 사람 판정 파일럿 후 시험 개봉 전에 고정한다.

| 평가 항목 | 제안 성공 조건 | 제안이 실패/무효 또는 보류되는 결과 |
|---|---|---|
| Gold 자체 | 사람–사람 κ ≥0.70 및 클래스별 일치 확인 | κ가 낮거나 사람이 버전·조건을 일관되게 판정하지 못함: 점수 비교 자체 보류, 지침 수정 후 새 시험 |
| 실험 A / E vs non-E | C1 macro-F1이 B1보다 높고 질문 가족 paired 95% CI 하한이 0 초과 | 차이 CI가 0을 포함: 개선 근거 부족; 차이 상한도 0 이하이면 개선 주장을 기각 |
| 실험 A / 엄격 완전성·정확성 오차 | C1 MAE_R 및 MAE_P가 둘 다 B1 이하; 적어도 주 지표의 개선 확인 | 한 지표만 개선하고 다른 지표가 악화: 전체 우월성 기각 또는 제한적 채택 |
| 고위험 음성 | 동일 범위 직접 반박·시점 위반의 오통과가 줄고, 사전 정의된 결정 핵심 fixture에서 false accept 0건 | 모순/미래 버전을 높은 점수로 통과: 해당 결정 자동 채택 금지, 필수 회귀 시험 실패 |
| 교차언어 OOD | KO↔EN 각 방향의 성능과 오류가 별도 계약 충족 | 영어 평균만 좋아지고 KO↔EN 또는 구버전 층에서 크게 악화: 범용 채택 주장 기각 |
| 실험 B / 실제 답변 품질 | 사람 평가의 엄격 recall 개선, precision과 답변 요구 항목 충족률의 비열등성 | 인용 붙은 쉬운 주장만 남겨 recall 상승, 답변 완전성 하락 또는 인용 폭증으로 precision 하락: 개선 기각 |
| 재현 | 동결 근거와 평가 설정으로 같은 판정 및 통계 재생성 | 근거 URL/버전 변경, 평가기 출력 비재현, 사람 gold와 자동 예측의 ID 불일치: 측정 무효 |

κ 0.70, 95% CI, 핵심 음성 0건은 모두 여기서 정한 초기 연구 계약 값이다. 문헌이 제조·물류 도서관에 권장한 보편적 합격선이라는 의미가 아니다. 0건 관측이 실제 오류 확률 0을 증명하지 않으며, 반드시 그 시험 분모와 함께 보고한다. Cohen κ 출처 https://doi.org/10.1177/001316446002000104 ; 재표집 출처 https://doi.org/10.1214/aos/1176344552 ; 벤치마크 일반화 한계 https://aclanthology.org/2024.findings-acl.886/

### 5.12 구현 순서 및 산출물

1. 문서·개념·결정의 ID와 버전을 동결한다. 원문 구간과 URL, 접근 시각·효력·출처 메타데이터를 기록한다.
2. 사람 쌍 정답지의 주석 지침을 정하고 대표 사례를 독립 주석한다. 불일치의 원인별 분석을 실시한다.
3. Stanford의 공개 pair 시험과 ALCE 사람 주석 응답 시험을 별도로 재현한다. SciFact의 반박 및 다중 근거 자료를 보완한다(사용 조건 확인 후).
4. B0/B1/B2/C1 평가기를 고정하고 개발 집합에서만 임계값과 분해 규칙을 맞춘다.
5. 봉인 질의 가족과 새로운 그래프 버전에서 실험 A를 수행한다. 사람 판정과 자동 평가 간 confusion matrix, κ, macro-F1, MAE를 비교한다.
6. 실험 A가 통과된 후에만 실험 B에서 새 검색/인용 시스템을 비교한다. 결과 문서에 사람 판정에 의한 엄격 완전성·정확성, 답변 완전성, 오류 유형을 함께 남긴다.

이 절차는 K104용 제안이며 현재 프로젝트 저장소에 해당 구현이 존재하거나 이미 실행된 것으로 주장하지 않는다. 근거: https://github.com/nelson-liu/evaluating-verifiability-in-generative-search-engines ; https://github.com/princeton-nlp/ALCE ; https://aclanthology.org/2024.findings-acl.886/ ; https://www.w3.org/TR/prov-o/

## 6. 조사 범위, 한계, not found 목록

일반 웹 검색을 통해 실제 공개된 연구, 데이터 설명 및 표준을 확인했다. 주요 핵심 원문인 Liu et al. 및 ALCE의 PDF 해당 페이지와 표를 읽었고, CiteEval·AttributionBench·ExpertQA·FActScore의 공개 원문 또는 저자 설명을 확인했다. XOR-AttriQA의 PDF 텍스트는 확인했으나 페이지 이미지 조회는 실패했다. 2025년 이후 인용 평가 연구도 탐색했지만 이 보고서는 위 문제에 직접 맞는 자료를 선별한 것으로, 체계적 문헌고찰(PRISMA)이나 전수조사는 아니다.

| 요청한 근거 | 확인 상태 |
|---|---|
| 완전/부분/무지지 인간 주석 공개 데이터 | 발견: Stanford GenSearch 및 ALCE 사람 주석 |
| 반박 근거가 명시된 과학 주장 공개 데이터 | 발견: SciFact, FEVER, AttrScore 관련 자료 |
| 외부 연구에서 사람 일치와 자동 성능 수치 | 발견: Liu et al., FEVER, ExpertQA, ALCE, CiteEval |
| 한영 제조·물류 버전 결정 그래프를 포함한 독립 판정 공개 데이터 | not found |
| 해당 도서관의 실제 qrel 및 claim–evidence 정답지 | not found |
| 해당 도서관의 실제 자동 평가기의 성능, 사람 κ, 최적 NLI 임계값 | not found |
| 해당 도서관의 실제 held-out B0/B1/C1 실측 결과 | not found; 공개 자료 라벨 분포 계산과 가상 fixture 검산만 제공 |
| 부분 지지에 대한 보편 가중치, 수치·조건 허용오차 | not found |
| 시뮬레이션 그래프에서 인용 정확성 지표가 실제 의사결정 안전·경제 성과를 개선하는 독립 실험 | not found |
| 공개 자료 모든 원천 문서의 상업 이용/재배포 권리 전수 확인 | not found; 저장소·공식 설명에 명시된 조건만 제공 |

해당 연구의 실험 결과는 출판된 당시 환경에서의 근거다. 보고서의 내부 임계값, 원자 의미 성분 가중치, 오류 레이블 우선순위, 질문 표본 수, 미래 버전 엄격 차단 방식은 사용자와 별도로 합의하지 않은 설계 결정임을 명시한다. 공개 자료를 직접 추론해 자동 모델 성능을 측정한 것이 아니므로 문헌의 결과와 내부 제안, 산술 재현 예제를 분리하였다.

## 7. 최종 권고와 근거 URL 대응표

| ID | 권고 | 채택 판단 | 직접 근거 URL |
|---|---|---|---|
| K104-R01 | 질의–문서 관련성과 주장–근거 지지를 별도 정답지로 만들 것 | 확립된 평가 문제 구분을 채택 | https://nlp.stanford.edu/IR-book/html/htmledition/information-retrieval-system-evaluation-1.html ; https://aclanthology.org/2023.cl-4.2/ ; https://aclanthology.org/2024.naacl-long.167/ |
| K104-R02 | 원자 주장 단위를 쓰되 조건·수치·단위·시간·양화사·상태를 보존할 것 | 연구 근거를 적용한 내부 설계, 검증 후 채택 | https://aclanthology.org/2023.emnlp-main.741/ ; https://arxiv.org/html/2309.07852 |
| K104-R03 | 원자 주장 완전성 R과 인용 연결 정확성 P를 따로 계측할 것 | 채택 권고, 분모 고정 | https://aclanthology.org/2023.findings-emnlp.467.pdf ; https://aclanthology.org/2023.emnlp-main.398.pdf |
| K104-R04 | 단일 근거와 공동 충분 근거 집합을 따로 평가하고 부분 지지를 표시할 것 | 채택 권고 | https://aclanthology.org/2023.emnlp-main.398.pdf ; https://fever.ai/2018/task.html |
| K104-R05 | 반박, 충돌, 불충분, 미인용, 접근 불가를 분리할 것 | 채택 권고 | https://aclanthology.org/2023.findings-emnlp.307/ ; https://aclanthology.org/N18-1074/ ; https://github.com/nelson-liu/evaluating-verifiability-in-generative-search-engines |
| K104-R06 | 버전·효력·수집 시점을 동결하고 구·신 용어를 개념 ID로 구분할 것 | 표준 기반의 K104 제안 | https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/skos-reference/ |
| K104-R07 | URL에 원문 근거 구간과 콘텐츠 버전을 연결할 것 | 표준 기반의 K104 제안 | https://www.w3.org/TR/annotation-model/ ; https://github.com/nelson-liu/evaluating-verifiability-in-generative-search-engines |
| K104-R08 | 한국어/영어 각 방향의 원문 및 번역 경유를 독립 시험할 것 | 전이 검증 필요 | https://aclanthology.org/2023.emnlp-main.10/ ; https://aclanthology.org/2025.acl-long.1101/ ; https://github.com/KLUE-benchmark/KLUE |
| K104-R09 | Stanford GenSearch 쌍, ALCE 사람 주석, ExpertQA를 1차 공개 검증 재료로 사용할 것 | 이용 조건 검토 후 활용 | https://github.com/nelson-liu/evaluating-verifiability-in-generative-search-engines ; https://github.com/princeton-nlp/ALCE ; https://huggingface.co/datasets/cmalaviya/expertqa |
| K104-R10 | SciFact/FEVER/AttrScore의 부정 사례를 활용해 반박·불충분을 진단할 것 | 원래 레이블·권리 조건 보존 | https://github.com/allenai/scifact ; https://github.com/allenai/scifact/blob/master/LICENSE.md ; https://fever.ai/dataset/fever.html ; https://github.com/OSU-NLP-Group/AttrScore |
| K104-R11 | NLI/LLM 평가기를 사람이 판정한 독립 held-out 사례와 비교하고 자동 판정만으로 채택하지 말 것 | 검증 후 채택 | https://aclanthology.org/2022.naacl-main.287/ ; https://aclanthology.org/2024.findings-acl.886/ ; https://aclanthology.org/2023.emnlp-main.398.pdf |
| K104-R12 | 독립 두 사람의 일치율·κ와 조정 전 혼동표를 공개할 것 | 연구 관행 기반 | https://doi.org/10.1177/001316446002000104 ; https://aclanthology.org/2023.findings-emnlp.467.pdf ; https://aclanthology.org/N18-1074/ |
| K104-R13 | 명시적 충분 집합, 부적절 인용·중복·누락 진단을 별도로 유지할 것 | 보조 지표, 실제 검증 필요 | https://aclanthology.org/2025.acl-long.1574/ ; https://github.com/amazon-science/CiteEval ; https://aclanthology.org/2023.emnlp-main.398.pdf |
| K104-R14 | 질문 가족 단위 paired 비교, macro/micro 및 불확실성 구간을 사용할 것 | 사전등록 권고 | https://doi.org/10.1214/aos/1176344552 ; https://nlp.stanford.edu/IR-book/html/htmledition/information-retrieval-system-evaluation-1.html ; https://arxiv.org/html/2402.15089 |
| K104-R15 | 실제 답변의 필수 항목 충족률을 인용 완전성과 함께 보고할 것 | 축약으로 점수 올리기 방지 | https://aclanthology.org/2023.emnlp-main.398.pdf |
| K104-R16 | 미확인·미해결·실측 아닌 수치를 사실로 승격하지 말고 not found를 유지할 것 | 내부 판정 계약, 독립 검증까지 보류 | https://aclanthology.org/2023.cl-4.2/ ; https://aclanthology.org/2024.naacl-long.167/ ; https://aclanthology.org/2023.findings-emnlp.307/ |
