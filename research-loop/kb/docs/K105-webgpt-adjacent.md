---
id: K105-webgpt-adjacent
question_id: K105
domain: knowledge-retrieval
source: webgpt-adjacent
title: 옛 용어의 단방향 검색 확장이 정밀도에 미치는 영향
origin: platform_all/factory_automation_mvp_web/tools/claude-dev/v321-decisions/DECISIONS.md — 한쪽 방향 동의어 표의 허용 표기 제외 결정
---
# K105 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# K105 보완 연구 — 이웃 분야에서 가져온 비대칭 용어 확장, 선택적 검색 및 검증 방법

조사 기준일: 2026-11-29. 일반 웹 검색과 GitHub 자료 열람을 수행했다. 딥리서치 도구는 사용하지 않았다. 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/K105/webgpt.md 를 먼저 읽었다(열람 당시 blob SHA f36b86ebd7b1365cc44d442a0dd183aa7c8b2a70). 기존 조사에 있는 SKOS, SNOMED CT, MeSH, HGNC, 통계 번역, BM25, TREC Genomics, UQV100, SciFact 원판의 종합 설명은 반복하지 않는다. 이 보고서는 의약품 개정 이력, 특허 분류, 건축 규정, 소비자 의료 질의, 전자상거래, 다국어 검색, 약어 판별, 통계적 위험 제어 및 최근 검색 모델을 대상으로 한다.

표기: **[확립]**은 표준·기관 규칙, 수학적 귀결 또는 명시된 연구 조건에서 확인한 결과(보편적 효과를 뜻하지 않는다), **[관행]**은 운영 중인 자원·시스템의 사례, **[논쟁/미검증]**은 일반화가 불확실하거나 성능이 상충하는 결과, **[제안]**은 이 연구 도서관에 대한 설계 가설이다. **not found**는 조사 범위 내 해당 형태의 근거를 확보하지 못했다는 뜻이다. 공개되지 않았다는 단정은 아니다.

가정: 한영 보고서 및 버전별 시뮬레이션 의사결정 그래프를 함께 검색하며 용어 사전과 원문 버전을 고정할 수 있다. 실제 내부 코퍼스, 검색 로그, 독립 평가자 정답지는 제공되지 않았다. 내부 용어 예시는 설계 상황을 설명할 뿐 독립 실측값이 아니다. 최신이라는 표현은 2021~2026년 확인 가능한 자료를 우선했다는 의미이며 전수조사·메타분석은 아니다. 논문 원문·표를 우선했으나 일부 PDF 화면과 유료 원문 접근에 실패하여 검색 가능한 본문 또는 저자 초록에만 근거한 부분을 구분했다.

## 0. 결론: 이웃 분야가 추가하는 것은 방향 자체보다 '비가역성·조건·검색 채널·실패 비용'이다

- **[확립]** 개정된 식별자의 매핑은 반드시 역변환 가능한 동의어가 아니다. 의약품 RxNorm과 국제특허분류 IPC는 개정 이력과 이동·삭제·복수 대응을 표현한다. 따라서 과거 명칭의 존재와 현재 적용 가능성을 분리할 이유가 있다. https://lhncbc.nlm.nih.gov/RxNav/APIs/api-RxNorm.getRxcuiHistoryStatus.html ; https://www.wipo.int/en/web/classification-ipc/faq
- **[확립: 연구 조건 한정]** 2023년 건축 규정 검색 연구에서는 동일한 과제에서도 질의 확장과 문서 확장의 효과가 달랐다. 2024년 Weller 등의 연구에서는 질의·문서 확장 효과의 부호가 모델과 데이터셋에 따라 바뀌었다. 용어 확장을 어느 채널에 얼마나 적용할지 결정하는 것은 별도 문제이다. https://www.ucl.ac.uk/bartlett/construction/sites/bartlett_construction/files/document_and_query_expansion_for_information_retrieval_on_building_regulations.pdf ; https://aclanthology.org/2024.findings-eacl.134/
- **[관행]** 특허 용어 자원의 신뢰 등급, 쇼핑 검색의 exact/substitute/complement 구분, 다국어 검색의 언어별 평가 자료는 '표현 관련성'과 '동일 목적 충족'이 다를 수 있음을 운영 구조에 반영한다. https://www.wipo.int/en/web/wipo-pearl/guide ; https://www.amazon.science/code-and-datasets/shopping-queries-dataset-a-large-scale-esci-benchmark-for-improving-product-search ; https://aclanthology.org/2023.tacl-1.63/
- **[이번 조사에서 실제 수행]** 공개 CLEF eHealth 2016의 질의, 사람 관련성 판정, 과거 BM25 순위를 사용한 재생 실험에서 보류 사례 2개에 대해 일상어→전문어 확장을 강하게 하고 역방향을 약하게 한 가중 순위 융합이 무확장 대비 정방향 평균 관측 P@10 +15.00pp, R@10 +7.77pp, 역방향 두 지표 변화 0pp였다. 그러나 약한 대칭 확장과 역방향 무확장을 이겼다는 증거는 없으며, 미판정 문서가 많다. 이는 역사적 폐기 용어가 아닌 대리 과제이며, 2개 사례로 일반화를 주장할 수 없다. 원자료: https://github.com/CLEFeHealth/CLEFeHealth2016Task3/blob/master/eng_queries/queries2016.xml ; https://github.com/CLEFeHealth/CLEFeHealth2016Task3/blob/master/qrels/task2.qrels ; https://github.com/CLEFeHealth/CLEFeHealth2016Task3/blob/master/runs_t1/baselineterrierBM25spam90_EN_Run1.txt
- **[논쟁/미검증]** 한영 제조·물류 연구 문서에서 실제 구용어↔현행 용어 쌍, 독립된 방향별 문서 관련성 판정 및 주장–근거 판정을 동시에 만족하는 공개 완성형 벤치마크와 우리 내부의 방향별 개선 수치: **not found**.
- **[제안]** 구→현행을 일률적으로 강제하지 않는다. 명칭만 변경된 정확한 동의어는 대칭 허용 후보로 두고, 범위가 바뀐 용어·약어·폐기 용어는 별도 위험 모형으로 다룬다. 검색 확장과 주장 유효성 판단, 현행 조회와 역사 조회, 사전 규칙과 랭킹 채널을 분리한다.

## 1. (a) 운영 문제를 다시 정의: 이웃 분야의 손실 함수 관점

### 1.1 관측 단위와 시점

[제안] 한 번의 확장 결정은 질의 전체가 아니라 (정보 요구 ID, 질의 표현 ID, 원용어 span, 후보 표현/개념 ID, 언어, 질문 기준 시점, 사전 버전, 검색 채널, 조회 모드)로 식별한다. 같은 질문의 구용어 표현과 현행 표현, 한글과 영어를 각각 묶어서 비교한다. 문서의 실제 표기가 어느 용어인지와 질의가 어떤 용어에서 출발했는지를 구분하여 기록한다.

| 관측 단위 | 시점에 관찰되는 정보 | 평가 분모 |
|---|---|---|
| 용어 변경 관계 | 승인 시각, 적용 기간, 이전/새 개념, 분할·폐기 사유 | 독립 검토한 방향별 관계 수 |
| 질의→후보 확장 행동 | 원문 문맥, 대상 공정, 언어, 조회 시점, 사전 및 모델 버전, 원검색 점수 | 결정 기회 수, 자동 실행 수 각각 |
| 질의–문서 | 문서 버전과 원문, 후보 순위, 관련성 판정 | 반환 문서 수 및 판정된 관련 문서 수 |
| 주장–근거 | 주장 버전, 원문 구간, 측정 또는 추정 여부, 조건, 시점, 지지/반박 | 판정된 근거 쌍 또는 주장 수 |
| 검색 단계 | 질의 확장, 문서 확장, 랭커, 재정렬, 사람 확인의 순서 | 요청 수, 호출 수, 시간 및 비용 |

근거가 된 운영 선례: RxNorm 이력 https://lhncbc.nlm.nih.gov/RxNav/APIs/api-RxNorm.getRxcuiHistoryStatus.html ; 쇼핑 쌍 등급 https://arxiv.org/abs/2206.06588 ; 개방 코퍼스 주장 검증 https://aclanthology.org/2022.findings-emnlp.347/ ; 건축 규정 검색 https://www.ucl.ac.uk/bartlett/construction/sites/bartlett_construction/files/document_and_query_expansion_for_information_retrieval_on_building_regulations.pdf . 표의 실제 필드와 분모는 우리를 위한 제안이다.

[제안] 검색 실행 시각 T와 사용자가 묻는 지식 기준 시각 t를 다르게 둔다. T 이전에 등록된 버전만 정책 입력으로 허용한다. (1) 현재 알려진 어휘로 과거 원문을 회고 검색하는 모드, (2) 과거 시점에 알려진 사전과 결정만 재현하는 모드를 분리한다. 후자의 경우 승인 시각도 t 이하여야 한다. 검색 후 생성한 후보 문서의 문맥은 2차 재정렬에서만 쓸 수 있으며, 정답·미래 승인을 질의 단계에서 사용하면 안 된다. 이 설계는 RxNorm 이력 API와 IPC 개정 자료의 시점 구분에서 착안했다. https://lhncbc.nlm.nih.gov/RxNav/APIs/api-RxNorm.getRxcuiHistoryStatus.html ; https://www.wipo.int/en/web/classification-ipc/faq

### 1.2 경제학·운용과학·제어의 전이: 불확실하면 확장하지 않는 것이 하나의 행동이다

[제안: 수학적 결정 모형] 방향 s(구→현행, 현행→구), 문맥 x, 후보 u에 대하여 p_s(x,u)를 의미·적용 조건을 보존하는 확장의 확률로 둔다. 이 값은 독립 라벨로 보정하기 전에는 확률이 아니라 점수일 뿐이다. 잘못 확장했을 때 손실 c_FP,s, 안전한 확장을 하지 않았을 때 손실 c_FN,s, 실행 자체의 추가 비용 l_s를 같은 비용 단위(예: 예상 검토 분을 비용으로 환산)로 둔다. 단순 이항 결정에서

$$
L_{\mathrm{expand}}=c_{FP,s}(1-p_s)+l_s,\qquad
L_{\mathrm{hold}}=c_{FN,s}p_s.
$$

따라서 확장이 더 낮은 기대 손실을 갖는 조건은 (양의 비용합을 가정)

$$
p_s>\frac{c_{FP,s}+l_s}{c_{FP,s}+c_{FN,s}}.
$$

p는 무차원, c와 l은 결정 한 건당 비용이다. 이 식은 두 손실을 비교해 직접 유도한 것으로, 논문에서 측정한 방향별 임계값이 아니다. l이 커서 우변이 1 이상이면 자동 확장하지 않는 정책이 합리적이다. 역사적 문헌의 누락 손실과 현행 결정에 오래된 폐기 조건을 적용하는 손실은 서로 다를 수 있으므로 방향·조회 모드별 비용을 추정한다. 고위험 조건에서는 보류/복수 후보/사람 확인이라는 추가 행동도 둔다.

더 직접적으로는 랭킹 행동 a에 대하여 아래의 기대 증분 이익을 최적화할 수 있다.

$$
\max_a \ E[b_s\Delta TP_a-c_s\Delta FP_a-h_s\Delta H_a-\ell_a\mid x,s],
\quad \text{subject to } E[L_a]\le L_{\max},\ R_{\mathrm{history}}\ge r_{\min}.
$$

TP, FP는 같은 top-k 안의 관련/비관련 문서 수(건), H는 잘못된 조건·상태·버전 적용 수(건), b,c,h는 건당 비용 또는 가치, ℓ은 추가 호출비 등 비용, L은 응답 시간(초), R_history는 역사 조회의 관련 문서 회수율(무차원), r_min은 합의된 최소값이다. 순위에서 기존 결과가 밀려나면 ΔFP는 음수일 수도 있다. 고위험 H는 기대 효용의 상쇄 항목으로만 취급하지 않고 별도 차단 규칙으로 둘 수 있다. 숫자 보정의 외부 일반값: **not found**. 이 방식은 최근 통계적 위험 제어의 선택적 의사결정 구조를 검색 비용에 맞게 변형한 것이다. Angelopoulos, Bates, Fisch, Lei, Schuster(2024), ICLR, Conformal Risk Control, https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html .

**전이되지 않는 것:** 손실 함수를 정의했다고 안전성이 보장되는 것은 아니다. 확장 유발 오답의 인과 비용, 문맥별 정확도, 적정 지연 예산은 내부 실험으로 추정해야 한다. 수식은 정책을 명확히 선언하는 계약이며 관측된 공장 비용과 동일한 장부가 아니다.

## 2. (b) 분야별 방법: 방향을 달리 두는 이유와 한계

### 2.1 의약품 식별자 및 특허분류: 변경은 동치가 아니라 이력이다

[확립/관행] 미국 NLM RxNorm의 getRxcuiHistoryStatus는 Active, Obsolete, Remapped, Quantified, NotCurrent, Unknown 등의 상태를 구분한다. Obsolete는 유효한 동등 개념이 없는 경우를 포함하며 Remapped는 하나 이상의 다른 식별자로 연결될 수 있다. 2023년 3월 이력 상태 변경 안내는 이전에 NotCurrent로 보고하던 일부 식별자를 Remapped로 보고하게 된 경위를 명시한다. https://lhncbc.nlm.nih.gov/RxNav/APIs/api-RxNorm.getRxcuiHistoryStatus.html ; https://lhncbc.nlm.nih.gov/RxNav/news/HistoryStatus-Changes-202303.html

[확립/관행] WIPO의 IPC 개정 자료인 Revision Concordance List(RCL)는 이전 판과 새 판 사이 주제의 이동을 안내한다. 분류 삭제, 범위 조정, 분할은 용어의 정확한 동의어 집합과 다른 성격이다. IPC 개정 가이드라인 §126bis와 §129의 이동·범위 변경 규칙은 개념 변경 시 기존 코드 유지 여부와 새 코드 사용을 구분한다. https://www.wipo.int/en/web/classification-ipc/faq ; https://www.wipo.int/export/sites/www/classifications/ipc/en/general/guidelines_revision_ipc.pdf

[제안] 구개념의 외연을 C_o, 현재 개념의 외연을 C_n(대상 사례의 집합)이라 놓고 전이 관계를 분류한다. 문서의 검색 적합성은 이 집합 관계와 별도로 판단한다.

| 관계 | 집합 조건 | 과거→현행 조회 | 현행→과거 조회 |
|---|---|---|---|
| 명칭만 변경 | C_o=C_n | 현행 후보 및 원문 허용 | 과거 후보 허용 |
| 분할/좁아짐 | C_n⊂C_o | 하위 후보 분리, 자동 동치 금지 | 옛 넓은 개념은 해당 조건 확인 후 검색 |
| 병합/넓어짐 | C_o⊂C_n | 넓어진 부분의 주장까지 옛 근거로 간주 금지 | 옛 하위 자료의 적용 범위 보존 |
| 부분 중첩 | C_o∩C_n≠∅, 양쪽 포함관계 없음 | 조건을 명시한 제한 검색 | 같은 조건으로 제한 검색 |
| 동등 대체 없음 | C_o와 승인된 C_n의 동치 없음 | 원문·폐기 안내 | 자동 역확장하지 않음 |

위 표는 집합 관계를 이용한 우리 정책의 제안이다. 근거: https://lhncbc.nlm.nih.gov/RxNav/APIs/api-RxNorm.getRxcuiHistoryStatus.html ; https://www.wipo.int/en/web/classification-ipc/faq . 문서 제목에 과거 코드가 있다고 그 문서가 현행 분류 정의에 맞는다고 볼 수 없듯, 과거 결정의 제목과 현행 결정의 제목이 일치해도 채택 상태나 조건이 같은 것은 아니다.

[제안] 노드의 안정 ID와 변경 관계를 분리한다. old→new edge에 relation, cardinality, valid_from, valid_to, recorded_at, scope_condition, evidence_url, reviewer, status를 보존한다. 역방향은 관계의 탐색이지 동일한 정책을 반전한 것이 아니다. 현재 검색에서 obsolete 표기를 찾더라도 배지/원문은 폐기 상태 그대로 보여 준다. 이행 로그를 삭제하거나 원문을 현행 용어로 덮어쓰지 않는다.

### 2.2 특허 언어 자원과 산업별 전문어: 번역 신뢰 등급은 검색 정확도와 다르다

[관행] WIPO Pearl은 한국어와 영어를 포함한 다국어 과학·기술 용어 자원이며 WIPO 용어 검토 및 전문가 검증과 기계 번역에 의한 후보 제안의 차이를 사용자에게 표시한다. 사용자 가이드의 신뢰도 등급은 1~4의 순서 척도로 신뢰할 수 있는 출처 확인과 내부/외부 검토의 조합을 표현한다. https://www.wipo.int/en/web/wipo-pearl/ ; https://www.wipo.int/en/web/wipo-pearl/guide

[제안] 이 척도를 우리 사전의 근거 등급 설계에 활용하되, 등급 4가 적합 문서 검색 확률 100%라는 식으로 해석하지 않는다. 출처의 신뢰성과 방향별 검색 효과를 각기 기록한다. 동일한 영어 전문어에 한글 현장 용어가 여럿 대응할 때도 대상 산업과 장비 문맥을 보존한다. WIPO 용어의 공개 웹 조회와 API·재이용 조건은 별개다. https://www.wipo.int/en/web/wipo-pearl/terms-wipopearl

[확립: 연구 조건 한정] Kim Bosung, Choi Hyewon, Yu Haeun, Ko Youngjoong(2021), ACM CIKM, Query Reformulation for Descriptive Queries of Jargon Words Using a Dictionary-based Graph Neural Network, 사전의 설명과 전문어 표제어를 활용하여 설명형 질의를 전문어 탐색으로 연결하는 방법을 제안했다. 확장 연구는 2023년 Expert Systems with Applications 214, 119149에 발표되었다. 해당 연구는 일상 표현→전문어 후보 생성의 선례이다. 동일한 정보 요구를 가진 과거·현행 명칭을 양방향으로 비교한 성능과 전문어→일상 표현 역방향의 수치: **not found**. 열람한 저자·출판 정보/초록에 한정한다. https://pure.skku.edu/en/publications/query-reformulation-for-descriptive-queries-of-jargon-words-using/ ; https://doi.org/10.1145/3459637.3482382 ; https://doi.org/10.1016/j.eswa.2022.119149

### 2.3 약어: 후보 의미의 추론과 확장된 문서의 실제 의미 확인을 이중으로 한다

[확립: 연구 조건 한정] Veyseh, Dernoncourt, Nguyen, Chang, Celi 등(2021), AAAI Scientific Document Understanding 워크숍, Acronym Identification and Disambiguation Shared Tasks for Scientific Document Understanding은 약어 식별과 의미 판별을 분리했다. 공개 AD 과제 자료는 문장, 약어 위치 및 풀이 후보/정답을 제공한다. MadDog(2021 EACL Demonstrations)는 약어 식별/해소 도구의 사례이다. https://research.adobe.com/publication/acronym-identification-and-disambiguation-shared-tasks-for-scientific-document-understanding/ ; https://github.com/amirveyseh/AAAI-21-SDU-shared-task-2-AD ; https://aclanthology.org/2021.eacl-demos.20/

[확립: 연구 조건 한정] Veyseh 등(2022), COLING, MACRONYM은 여러 언어와 법률·과학 문서를 대상으로 약어와 풀이 표현의 식별 자료를 구축했다. 이 데이터의 문장 내 식별 성능은 짧은 검색 질의의 의미 판별이나 관련 문서 P/R과 동일하지 않다. https://aclanthology.org/2022.coling-1.292/

[제안] 검색 용어 a의 의미 후보 z에 대해 query context x와 문서 context y를 분리한다. 분류기가 반환하는 p_Q(z|a,x), p_D(z|a,y)는 각각 질의와 문서의 의미 확률 후보이고, 서로 다른 모델로 보정할 수 있다. 질의가 이미 정식 용어 c이면 z_c가 알려져 있다고 가정하더라도 약어 a가 들어간 문서의 실제 의미는 여전히 미확정이다.

$$
g(q,d,a)=\sum_z p_Q(z\mid a,x)\,p_D(z\mid a,y).
$$

g는 두 분포가 독립적인 조건부 표본이라고 근사했을 때 같은 의미에 속할 점수(0~1, 무차원)이다. 독립 가정은 검증되지 않았으므로 이를 직접 의미 일치 확률로 주장하지 않는다. 정식→약어 검색에서는 p_Q가 특정 의미에 집중되더라도 p_D가 낮은 문서를 제거하거나 낮은 가중치로 재정렬한다. 약어→정식에서는 질의 측 p_Q의 불확실성이 큰 경우 복수 후보 또는 추가 조건을 제시한다. 단순히 query 확장만 하는 것과 달리 역방향에서는 문서 문맥 판별이 필요하다. 위 식은 AD 과제의 의미 판별 구조를 검색에 응용한 제안이며, 원 연구에서 이 식의 방향별 P/R을 입증한 것은 아니다. https://github.com/amirveyseh/AAAI-21-SDU-shared-task-2-AD ; https://aclanthology.org/2021.eacl-demos.20/

### 2.4 건축 규정 및 최신 검색 모델: 질의 확장과 문서 확장은 다른 조작이다

[확립: 연구 조건 한정] Kruiper, Konstas, Gray, Sadeghineko, Watson, Kumar(2023), EG-ICE, Document and Query Expansion for Information Retrieval on Building Regulations는 실제 기술 규정 검색에서 sparse/dense 검색 및 질의/문서 확장을 비교했다. §3의 실험 설정과 표 3의 결과는 3개 상위 결과에 대한 검색 평가로, 문서 확장이 질의 확장보다 유리했던 설정을 포함한다. https://www.ucl.ac.uk/bartlett/construction/sites/bartlett_construction/files/document_and_query_expansion_for_information_retrieval_on_building_regulations.pdf

[확립: 연구 조건 한정] Weller 등(2024), Findings of EACL, When Do Generative Query and Document Expansions Fail? A Comprehensive Study Across Methods, Retrievers, and Datasets는 생성형 확장 기법을 여러 데이터셋 및 검색 모델에서 비교했다. 표 1에서 일부 약한 검색 모델은 크게 개선되지만 강한 재랭커의 확장이 손해를 낳는 경우도 있다(수치는 §3). https://aclanthology.org/2024.findings-eacl.134/ ; https://aclanthology.org/2024.findings-eacl.134.pdf

[논쟁/미검증] Wang, Yang, Wei(2023), EMNLP, Query2doc은 언어 모델이 생성한 의사 문서로 질의를 확장하여 기존 BM25 개선을 보고했으나, Weller 등의 다른 평가 조건에서는 BM25에도 음의 변화가 관측되었다. 보편적인 확장 이익은 확정되지 않았다. https://aclanthology.org/2023.emnlp-main.585/ ; https://aclanthology.org/2024.findings-eacl.134/

[제안] 하나의 용어 변화에 대해 다음 채널을 별개의 팔로 평가한다.

| 채널 | 구현 | 보호 장치 | 전이 근거 |
|---|---|---|---|
| 원문 sparse | 원래 토큰·숫자·식·버전 문자열 유지 | 원문 삭제 금지 | 건축 규정의 sparse 비교, Weller 표 1: https://aclanthology.org/2024.findings-eacl.134/ |
| 질의 확장 | 승인된 방향·문맥의 후보로 추가 검색 | 원질의 병렬 유지, 조건과 단위 보호 | https://aclanthology.org/2023.emnlp-main.585/ |
| 문서 확장 | 원문 외 별도 메타데이터에 정의·별칭·언어·시기 저장 | 원문과 생성/검토 표기를 구분 | https://www.ucl.ac.uk/bartlett/construction/sites/bartlett_construction/files/document_and_query_expansion_for_information_retrieval_on_building_regulations.pdf |
| dense 검색 | 의미 후보 생성·문맥 매칭 | 고유 ID·버전·수치 매칭은 별도 | https://aclanthology.org/2024.findings-eacl.134/ |
| 재랭킹 | 확장 이유, 원문 문맥, 질문 조건 비교 | 근거 미확정은 보류 | https://aclanthology.org/2022.findings-emnlp.347/ |

2026년 공개 프리프린트 Chunran Zhang, https://arxiv.org/abs/2608.15851 은 dense 채널의 확장과 sparse 원질의 앵커를 분리하는 channel-asymmetric 접근을 제시한다. 이 연구의 채널 비대칭은 용어 방향 비대칭과는 다르다. 일부 실험의 검색 깊이 개선과 반대 사례가 보고되지만 우리 시스템에서의 방향별 P/R과 동료심사 확정 상태는 **not found**. 이 보고서는 최신 아이디어로만 취급한다.

Tian, Ganguly, Macdonald의 2026년 RAQG-QPP 연구는 검색 결과를 고려한 질의 변형을 검색 품질 예측에 사용한다. 이 연구의 대상은 질의별 성능 예측이지 구/현행 명칭의 동치 판정이 아니다. https://eprints.gla.ac.uk/385540/ ; https://doi.org/10.1145/3815198 . Chifu, Déjean 등의 QPP 기반 재구성 선택 연구(2025 프리프린트)는 질의 재구성 선택이 컬렉션과 예측기의 영향을 받음을 보여준다. https://arxiv.org/abs/2504.01101 . 따라서 검색 품질 예측 점수를 용어 확장 승인 확률로 해석하지 않는다. 우리 내부에서 실제 P/R 개선을 예측하는 성능: **not found**.

### 2.5 통계적 위험 제어: 확장 승인 위험과 전체 검색 재현율을 분리

[확립: 정리 조건 한정] Angelopoulos, Bates, Fisch, Lei, Schuster(2024), ICLR, Conformal Risk Control은 교환가능한 관측에서 일정한 단조 손실에 대해 유한 표본 보정을 제시한다. https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://proceedings.iclr.cc/paper_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf

[제안] 검색 확장 후보가 고정되어 있고 보수성 λ가 커질수록 허용 규칙의 집합이 중첩되며 줄어든다고 한다. 독립 검토한 질의 또는 정보 요구 묶음 i에 대하여 L_i(λ)=1{해당 묶음에서 잘못된 자동 확장이 하나라도 발생}, 아니면 0으로 둔다. 확장을 전혀 하지 않으면 이 손실은 0이다. L_i는 무차원, B=1은 상한, n은 보정 묶음 수이다.

$$
\widehat R_n(\lambda)=\frac{1}{n}\sum_{i=1}^n L_i(\lambda),
\quad
\hat\lambda=\inf\left\{\lambda:
\frac{n}{n+1}\widehat R_n(\lambda)+\frac{B}{n+1}\le\alpha
\right\}.
$$

정리의 조건인 교환가능성, 유계·단조·우연속 손실 및 최대 보수성에서 안전한 선택을 만족할 때, 논문은 새 표본의 기대 주변 손실 제어를 제공한다. 집합이 비어 있으면 최대 보수 설정을 사용한다. α는 목표 위험(무차원)이다. 자동 실행한 건만의 조건부 오류율, 모든 방향·언어 그룹의 위험, 시기 변화 이후의 위험까지 보장하지는 않는다. 동적으로 후보를 다시 생성하거나 상위 k 랭킹을 바꾸면 P/R 손실의 단조성이 보장되지 않아 이 정리를 바로 적용할 수 없다. 원 정리 URL은 위 ICLR 원문이다.

[제안] 따라서 다음 두 지표를 동시에 공개한다.

$$
Coverage_s=\frac{N_{\rm auto,s}}{N_{\rm eligible,s}},
\quad Error_{s\mid auto}=\frac{N_{\rm wrong,s}}{N_{\rm auto,s}}.
$$

분자는 각각 자동 확장 건수, 잘못 확장한 건수; 분모는 해당 방향의 확장 기회 수와 실제 자동 확장 수(건)이다. 미판정은 따로 표시하고 분모 0은 미정으로 한다. 보류가 늘어 오류가 줄어들더라도 관련 문서 재현율이 손실되면 채택할 이유가 없을 수 있다. 별도로 역사 조회의 누락률을 측정한다. 단순한 독립 베르누이 모형에서 오류가 0건인 n건의 시험이 갖는 단측 95% 상한은 1−0.05^(1/n)이다(0건 확률 (1−p)^n=0.05에서 직접 유도). 예를 들어 n=59이면 약 4.95%, n=299이면 약 1.00%다. 이 계산은 독립·동일 분포 가정의 예이며 시스템 실측치가 아니다. 같은 용어의 변형들을 독립 사건으로 세면 과신하므로 정보 요구/개념 단위로 평가한다.

## 3. (c) 2021~2026 정량적 증거: 측정 대상 및 분모를 섞지 않는다

### 3.1 가장 직접적인 기술 문서 비교 — 건축 규정

Kruiper 등(2023), EG-ICE, 위 논문 표 3의 상위 3개 검색 비교. 논문은 42개 질의 및 407개 문서의 평가 설정을 보고한다. 아래는 표의 MRR, MAP를 0~100 표기 그대로 옮긴 것이며, 행의 변화량은 직접 뺄셈한 pp이다. MRR은 최초 관련 결과의 역순위 평균, MAP는 각 질의의 average precision 평균이다. 논문의 평가 절단과 관련성 기준을 따라야 하며 P@3 또는 Recall@3과 동일하지 않다. 출처: https://www.ucl.ac.uk/bartlett/construction/sites/bartlett_construction/files/document_and_query_expansion_for_information_retrieval_on_building_regulations.pdf

| 검색기 | 방식 | MRR | MAP | 같은 검색기 기준 ΔMAP |
|---|---|---:|---:|---:|
| sparse | 원래 검색 | 56.35 | 54.96 | 0 |
| sparse | 질의 확장 QE | 50.00 | 50.00 | −4.96 |
| sparse | 문서 확장 DE | 66.27 | 65.28 | +10.32 |
| sparse | QE+DE | 65.48 | 64.48 | +9.52 |
| dense | 원래 검색 | 49.21 | 47.82 | 0 |
| dense | 질의 확장 | 51.98 | 52.78 | +4.96 |
| dense | 문서 확장 | 61.51 | 61.71 | +13.89 |
| dense | 양쪽 확장 | 63.89 | 63.10 | +15.28 |

[확립: 해당 실험 한정] sparse의 QE는 MAP를 낮추고 DE는 올렸다. dense에서는 양쪽 확장이 더 좋았다. 이는 검색 단계와 검색기 선택에 관한 실측 증거이지 구→현행과 현행→구의 정책 방향에 관한 수치가 아니다. 논문 초록의 약 85%는 상위 3개 결과에 관련 항목이 적어도 하나 나타나는 질의 비율에 관한 결과이며 전체 관련 문서 재현율로 인용하면 안 된다. 상기 URL의 표·초록 참조. PDF 화면 렌더링은 실패했고 검색 가능한 표 본문을 사용했다. 원문 문서 사용 제약과 데이터/코드 접근: https://github.com/rubenkruiper/IRReC .

### 3.2 확장 이익의 부호가 바뀌는 최신 연구

Weller 등(2024), Findings of EACL, 표 1. 논문은 11개 확장 기법, 12개 데이터셋 및 24개 검색 모델을 연구 범위로 보고한다(모든 조합이 같은 설정에서 수행됐다는 뜻은 아니다). 아래 수치는 논문 표 1의 nDCG@10×100 기준점과 변화량이며, 원문에 제시된 값을 발췌했다. 출처: https://aclanthology.org/2024.findings-eacl.134/ ; https://aclanthology.org/2024.findings-eacl.134.pdf

| 데이터셋 / 모델 | 기준 nDCG@10×100 | QE Δ | DE Δ | 양쪽 Δ |
|---|---:|---:|---:|---:|
| TREC DL19 / DPR | 38.4 | +6.6 | +3.1 | +10.8 |
| TREC DL19 / MonoT5-3B | 71.7 | −2.8 | −2.0 | −5.0 |
| FiQA / DPR | 14.4 | +4.7 | +1.7 | +5.7 |
| ArguAna / DPR | 34.9 | −7.1 | +1.6 | −4.4 |
| TREC DL19 / BM25 | 51.2 | −4.0 | 이 보고서 발췌 안 함 | 이 보고서 발췌 안 함 |

지표의 일반 정의(계산 규약을 고정할 것):

$$
DCG@k=\sum_{j=1}^k\frac{2^{g_j}-1}{\log_2(j+1)},\quad
nDCG@k=\frac{DCG@k}{IDCG@k}.
$$

g_j는 j위 문서의 등급 관련성, IDCG는 이상적으로 정렬한 상위 k의 DCG이다. 값은 무차원, 표의 값은 100배이며 Δ는 이 척도의 포인트다. 실제 평가 구현의 gain 규약이 다를 수 있으므로 이 식을 그대로 사용했다고 원 논문에 소급 주장하지 않는다. 표의 nDCG 수치는 정밀도·재현율 또는 승인 안전성의 변화량이 아니다. 순위 평가 근거: https://aclanthology.org/2024.findings-eacl.134/ .

[논쟁/미검증] 2023 Query2doc 초록은 BM25의 3~15% 개선을 보고한다. 이는 원문 조건에 따른 검색 평가 개선 범위로, 우리 P@10의 3~15pp 증가가 아니다. https://aclanthology.org/2023.emnlp-main.585/ . 상기 Weller 결과에는 BM25 악화의 사례가 있으므로, 'LLM으로 확장하면 무조건 좋다'는 주장은 채택할 수 없다.

### 3.3 다른 산업의 숫자: 무엇이 분모인가

| 연구/기관, 연도 및 venue | 보고된 규모·수치 | 실제 단위와 전이 제한 | 출처 |
|---|---|---|---|
| NLM RxNorm, 2023년 3월 이력 변경 | 약 27,000 RxCUI 상태 변경; 안내에서 약 53%의 obsolete 개념에 대한 변경 영향 언급 | 식별자 수, 해당 시기 obsolete 집단의 비율; 정확한 절대 분모 not found. 검색 적합성 개선률 아님 | https://lhncbc.nlm.nih.gov/RxNav/news/HistoryStatus-Changes-202303.html |
| WIPO Pearl 운영 가이드 | 신뢰 등급 1~4 | 순서 척도; 확률·P/R 아님 | https://www.wipo.int/en/web/wipo-pearl/guide |
| Veyseh 등, 2022 COLING MACRONYM | 약 27,200 주석 문장, 6개 언어 | 약어/풀이 식별 문장 수·언어 수; 기술 문서 검색 결과의 분모가 아님 | https://aclanthology.org/2022.coling-1.292/ |
| Reddy 등, 2022 Shopping Queries Dataset(ESCI) | 질의당 최대 40개 후보, 3개 언어, 4개 관련성 등급 | 후보 상품 수·언어·레이블 종류; 전체 카탈로그 재현율의 분모 아님 | https://arxiv.org/abs/2206.06588 ; https://www.amazon.science/code-and-datasets/shopping-queries-dataset-a-large-scale-esci-benchmark-for-improving-product-search |
| Zhang 등, 2023 TACL MIRACL | 18개 언어, 약 78,000 질의, 726,000건 이상 사람 관련성 판정 | 질의 및 질의–문단 쌍; 각 언어의 단일언어 검색. 한영 구/현행 쌍 아님 | https://aclanthology.org/2023.tacl-1.63/ |
| MIRACL 한국어 공개 분할 | train 868 질의/12,767 판정, dev 213 질의/3,057 판정 | 공식 저장소의 분할 규모; 한국어 검색의 평가 출발점 | https://github.com/project-miracl/miracl |
| Wadden 등, 2022 Findings EMNLP SciFact-Open | 약 500,000 논문 초록; 원 소규모 자료 대비 개방 검색 조건에서 15 F1 포인트 이상 하락 보고 | 코퍼스 초록 수, 주장 검증 F1 변화; 어휘 방향별 문서 재현율 아님 | https://aclanthology.org/2022.findings-emnlp.347/ |
| Ayaou, Cavallucci, Chibane, 2026 Array DAPFAM | 1,247 질의 특허 패밀리, 45,336 대상 패밀리, 49,869 평가 레코드 | 패밀리 단위, 평가 레코드는 선정 후보; 인용 기반 관련성 대리값, 독립 사람 판정이 아님 | https://doi.org/10.1016/j.array.2026.100720 ; https://www.sciencedirect.com/science/article/pii/S2590005626000433 |

DAPFAM은 분야 내/외 평가와 패밀리 단위 검색의 차이를 연구한다. 공개 초록에서 확인한 범위로만 기술하며 전체 원문은 접근 제한으로 열지 못했다. 분야 밖의 정확한 방향별 P/R 표와 자료 라이선스는 **not found**. 특허 패밀리를 단위로 묶는 구조는 같은 연구 질문의 여러 버전/보고서를 함께 분할하는 설계에 참고할 수 있다. 특허 인용을 인간의 근거 지지 판정으로 바꾸어 사용할 수는 없다. https://doi.org/10.1016/j.array.2026.100720

### 3.4 무엇이 전이되고 무엇이 안 되는가

[제안] 다음은 일반화 판정이지 외부 수치의 내부 보증이 아니다.

| 근거 | 전이 가능 | 전이 불가 또는 추가 실험 |
|---|---|---|
| 의약품/특허 개정 | 이력·비가역 전이·범위 조건 | 식별자 변경을 검색 개선으로 환산 |
| 건축 규정 | 규정처럼 조건이 중요한 문서, 질의/문서 확장 분리 | 구용어 방향별 효과나 한국어 품질을 그대로 이전 |
| 약어 공유과제 | 문장 내 뜻 판별, 미등록 뜻 대비 | 짧은 질의·문서 관련성·한국어 동등성의 정확도 |
| 쇼핑 등급 | 정확한 요구 충족과 관련된 후보 구별 | 상품 대체를 주장 동치로 간주 |
| 다국어 검색 | 언어별 독립 판정, 영문 근거 회수 | 번역 방향과 개정 방향을 동일한 축으로 처리 |
| 특허 패밀리 검색 | 질문·개념·버전별 그룹 분할 | 인용 관계를 독립 인간 근거 판정으로 사용 |
| 위험 제어 | 단조적인 자동 승인 오류에 대한 보정 | 비단조적인 P/R 및 시간·산업 이동 보장 |

근거 URL: https://lhncbc.nlm.nih.gov/RxNav/APIs/api-RxNorm.getRxcuiHistoryStatus.html ; https://www.wipo.int/en/web/classification-ipc/faq ; https://www.ucl.ac.uk/bartlett/construction/sites/bartlett_construction/files/document_and_query_expansion_for_information_retrieval_on_building_regulations.pdf ; https://aclanthology.org/2022.coling-1.292/ ; https://arxiv.org/abs/2206.06588 ; https://aclanthology.org/2023.tacl-1.63/ ; https://doi.org/10.1016/j.array.2026.100720 ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html .

## 4. (d) 공개 검증 자원과 접근 조건

### 4.1 공개 쌍 자료의 엄밀한 구분

| 자원/발표 | 제공하는 것 | 접근 및 이용 조건 | 정확히 요청한 구/현행 양방향 평가인가? |
|---|---|---|---|
| NLM RxNorm history API, 버전 배포 | RxCUI 상태·변경·대체 식별자, 개정 이력 | API·배포판 접근 조건과 UMLS/포함 원천의 라이선스를 각각 확인. https://lhncbc.nlm.nih.gov/RxNav/APIs/api-RxNorm.getRxcuiHistoryStatus.html ; https://mainweb.awsprod.nlm.nih.gov/research/umls/rxnorm/docs/techdoc.html ; https://lhncbc-portal.lhcaws-prod-pub.nlm.nih.gov/RxNav/APIs/RxNormAPIs.html | 아니오. 이력은 있으나 독립 질의–문서 qrels not found |
| WIPO IPC RCL, Pearl | 연도별 분류 변경·기술 용어와 검토 등급 | 공개 웹 조회 가능; API 및 재이용은 별도 조건. https://www.wipo.int/en/web/classification-ipc/faq ; https://www.wipo.int/en/web/wipo-pearl/guide ; https://www.wipo.int/en/web/wipo-pearl/terms-wipopearl | 아니오. 용어/분류 자료이며 방향별 검색 qrels not found |
| CLEF eHealth 2016 Task 3 | 동일 시나리오의 여러 소비자/전문 표현, 사람 qrels, 참가 및 기준 검색 순위 | GitHub에서 질의·판정·순위 열람 가능. 원 ClueWeb12 코퍼스는 별도 접근·라이선스가 필요하다. 저장소 전체 재배포 라이선스는 이번 조사에서 확정하지 못함. https://github.com/CLEFeHealth/CLEFeHealth2016Task3 ; https://clefehealth.imag.fr/clefehealth.imag.fr/index7e89.html?page_id=308 | 가장 가까운 대리 자료. 공식 deprecated/canonical 라벨은 없음. 시나리오 qrels는 각 표현에 대한 독립 재판정이 아님 |
| IRReC, 2023 | 건축 규정 검색 질의와 평가용 자료·코드 | 저장소 설명에 원문 규정은 사용자가 준비하도록 안내. README의 CC BY와 코드 LICENSE의 적용 범위를 구별할 것. https://github.com/rubenkruiper/IRReC | 질의·문서 확장의 비교 자료, 실제 역사적 명칭 쌍 not found |
| SDU AD 2021 및 MACRONYM 2022 | 문장, 약어, 의미 후보/풀이 및 정답 | 공개 GitHub 및 논문. 개별 데이터의 재배포 조건은 별도 확인; 확정 라이선스 not found. https://github.com/amirveyseh/AAAI-21-SDU-shared-task-2-AD ; https://aclanthology.org/2022.coling-1.292/ | 아니오. 의미·식별 라벨은 문서 관련성 판정이 아님 |
| ESCI 2022 | 질의–상품 exact/substitute/complement/irrelevant 판정 | 공개 저장소 Apache-2.0 명시; 제3자 원천에 대해 해당 조건 확인. https://github.com/amazon-science/esci-data ; https://arxiv.org/abs/2206.06588 | 아니오. 원 표현이 구/현행인지 분리하지 않음 |
| XOR QA, Asai 등 2021 NAACL | 한국어 포함 비영어 질의로 영어 근거 회수 및 답변 평가 | 공개 코드/데이터 접근; 코퍼스 원천 조건과 데이터 분할 확인. https://aclanthology.org/2021.naacl-main.46/ ; https://github.com/AkariAsai/XORQA | 아니오. 비영어→영어 중심이며 역방향 쌍 및 모든 관련 문서의 독립 판정이 없음 |
| MIRACL, Zhang 등 2023 TACL | 여러 언어의 사람 평가 질의–문단 | 공개 train/dev, 저장소의 Apache-2.0과 Wikipedia 원문 이용 조건 구별. https://github.com/project-miracl/miracl ; https://project-miracl.github.io/ ; https://huggingface.co/datasets/miracl/miracl-corpus/blob/main/README.md | 아니오. 한국어와 영어가 동일 요구의 paired query라는 보장은 없음 |
| SciFact-Open, Wadden 등 2022 Findings EMNLP | 개방 논문 코퍼스의 주장–근거 판정, 상위 후보 풀 | 공개 코드/자료. 개별 원문·데이터 라이선스 세부 not found. https://github.com/dwadden/scifact-open ; https://aclanthology.org/2022.findings-emnlp.347/ | 주장–근거 별도 평가용. 역사적 구용어 쌍은 없음 |
| DAPFAM, 2026 Array | 특허 패밀리 검색, 인용 기반 관련성 | 논문 DOI 확인. 데이터 다운로드 및 재이용 라이선스 확정 not found. https://doi.org/10.1016/j.array.2026.100720 | 분야 간 이전성 참고. 인용 기반으로 독립 사람 판정 조건 불충족 |

### 4.2 실제 이전 용어의 데이터와 실제 쌍 질의의 차이

RxNorm 2023년 이력 안내에서 예시 식별자 541862→207346 및 1000022→1048306 등의 과거 매핑 사례를 확인할 수 있다. 두 번째처럼 연결 대상 자체의 상태가 obsolete인 경우까지 이력 API가 처리한다. 이 식별자 예는 변경 추적을 보여주지만 구 명칭과 정식 명칭을 사용한 두 검색 질의의 관련성 판정이 있는 것은 아니다. https://lhncbc.nlm.nih.gov/RxNav/news/HistoryStatus-Changes-202303.html

[제안] 직접 검증용 후보 쌍을 만드는 경우 다음을 함께 고정한다.

1. RxNorm 또는 IPC의 전후 판을 고정하고 같은 개념 명칭 변경, 분할·병합, 폐기/대체 없음으로 층화한다.
2. 두 질의에 숫자·조건·부정·조회 기간·의도를 동일하게 유지하고 명칭 구간만 변경한다. 동등한 질문을 만들 수 없는 분할·폐기 사례는 억지로 긍정 쌍으로 만들지 않고 위험 사례로 둔다.
3. 공개 문서 코퍼스 및 평가 대상 문서 ID를 고정하고 각 표현의 결과 합집합과 미검색 표본을 얻는다.
4. 용어 관계 판정자와 질의–문서 판정자를 분리한다. 두 표현의 의미가 실제로 같은지, 문서가 관련되는지 각각 독립 판단한다.
5. 주장–근거는 문서 관련성의 등급과 별도 판정한다. 조건이 다르면 같은 논문도 직접 지지 근거가 아닐 수 있다.
6. 양쪽 표현, 한영 번역, 개정된 같은 개념 및 모든 문서 버전을 동일 분할로 묶는다. 개발/시험은 개념 및 시기 단위로 분리한다.

이 절의 설계는 WIPO 및 RxNorm의 이력과 CLEF의 변형 질의, SciFact-Open의 주장 근거 평가를 조합한 제안이다. https://www.wipo.int/en/web/classification-ipc/faq ; https://lhncbc.nlm.nih.gov/RxNav/APIs/api-RxNorm.getRxcuiHistoryStatus.html ; https://github.com/CLEFeHealth/CLEFeHealth2016Task3 ; https://aclanthology.org/2022.findings-emnlp.347/ . **해당 조합을 완료하여 사람이 판정한 공개 실제 구↔현행 쌍 자료는 not found.**

## 5. (e) 공개 판정 자료를 이용해 이번 조사에서 실제로 수행한 재현 비교

### 5.1 실험 성격과 원자료

기존 일반 보고서는 작은 가상 코퍼스 예제와 TREC Genomics 실험 계획을 제공했다. 여기서는 이웃 분야의 실제 사람 qrels와 공개된 과거 검색 순위로 추가 실험을 수행했다. 소비자 의료 질의 변형의 선례인 CLEF eHealth 2016 Task 3를 사용했다. 2016년 과제 설명: Zuccon, Palotti, Goeuriot, Kelly, Lupu, Pecina, Müller, Budaher, Deacon 등, CLEF 2016 eHealth IR task overview, https://ufal.mff.cuni.cz/~pecina/files/clef-2016-ehealth-a.pdf ; 공식 과제 https://clefehealth.imag.fr/clefehealth.imag.fr/index7e89.html?page_id=308 ; 2017년 후속 설명 https://ceur-ws.org/Vol-1866/invited_paper_16.pdf . 연도상 2021 이전 자료이지만 2021~2026 방법과 연결하는 공개 독립 판정 기준으로 선택했다.

**중요: 이것은 구용어↔현행 용어 실험이 아니라 일상어↔전문어 및 약어↔풀네임의 대리 실험이다.** 주제 ID가 같은 실제 질의도 미묘한 정보 요구 차이를 지니므로 완전 동치라고 주장하지 않는다. 원래 과제의 독립 사람 판정 qrels를 재사용했으며 새로운 판정자를 모집하지 않았다. Task 2의 주제 단위 qrels를 Task 1의 질의 변형 순위에 적용한다. 따라서 개별 표현별 새로운 사람 판정이 아니다. 순위 융합 실험이지 실제 질의에 동의어 토큰을 넣어 BM25 인덱스를 다시 조회한 실험이 아니다.

이번에 GitHub 플러그인으로 실제 읽고 파싱한 자료:

| 파일 | 내용 및 읽어낸 규모 | Git blob SHA-1 |
|---|---|---|
| https://github.com/CLEFeHealth/CLEFeHealth2016Task3/blob/master/eng_queries/queries2016.xml | 원 질의와 ID | c715b379efd59e5ac5d624d9fb4d102af50e2a52 |
| https://github.com/CLEFeHealth/CLEFeHealth2016Task3/blob/master/qrels/task2.qrels | 25,000 행, 50개 주제, grade 0/1/2 | 672fddc97a12e9daa2369ce55330797076977729 |
| https://github.com/CLEFeHealth/CLEFeHealth2016Task3/blob/master/runs_t1/baselineterrierBM25spam90_EN_Run1.txt | 31,168 순위 행, 300개 질의 ID | dbd81b09699ce8d1baf39c6e9f5d5fa3b1c60dec |

수치는 위 원자료를 JavaScript로 읽고 계산한 값이다. 보존된 Terrier BM25 spam90 기준 실행을 접근 가능한 공개 순위로 선택했다. 해당 스팸 필터 설정의 단일 실행이므로 순수 BM25 일반 기준으로 확대하지 않는다. 원 ClueWeb12 코퍼스는 내려받거나 재색인하지 않았다. 파일은 큰 순위 텍스트에 대한 일반 contents 조회에서 읽기 실패했으나 blob 조회로 원문을 확보했다.

### 5.2 쌍의 선정과 보류

[제안/이번 실행] 질의 XML에서 기술어 대비가 뚜렷해 보이는 쌍을 사람이 아닌 본 조사 작성자가 선택했다. 표현의 역할은 단어 선택을 근거로 붙인 것이며, 과제 참가자의 전문성 라벨은 아니다. 개발 예시 125, 보류 136 및 128의 세 주제를 별도로 둔다. 가중치는 시험 점수를 이용해 학습하지 않고 1 및 0.25로 고정했다. 사전 등록된 독립 실험은 아니며 보류 사례는 작은 탐색적 평가임을 명시한다.

| 분할/주제 | 일상 표현 L의 질의 ID | 전문 표현 C의 질의 ID | 차이 및 보류 사유 |
|---|---|---|---|
| DEV 125 | 125003: thyroid removal weight loss | 125001: thyroidectomy compensating weight loss | 수술을 일상 표현으로 바꾼 것에 가깝지만 compensating이라는 추가 조건 존재 |
| TEST 136 | 136002: reducing very high blood pressure quickly | 136001: severe hypertension correct management | 빠른 혈압 감소와 일반 관리의 범위 차이 |
| TEST 128 | 128005: why did I perform better academically after mono? | 128002: concentration better after mononucleosis | 약어 vs 풀네임, 학업과 집중력의 의미 차이 |

실제 질의 문자열 출처: https://github.com/CLEFeHealth/CLEFeHealth2016Task3/blob/master/eng_queries/queries2016.xml . 방향 표기 L→C는 일상/짧은 표현에서 전문 표현으로의 확장이고 C→L은 그 역이다. 이 세 쌍에는 공식 과거/현행 라벨이 없다. 쌍의 의미 차이를 확장 실패의 가능한 교란 요인으로 둔다.

### 5.3 고정한 비교군과 지표

질의 q의 기존 검색 순위 r_q(d)를 1부터 센다. 각 표현의 보관된 검색 결과에서 상위 50개까지 사용한다(실제 136002는 45개뿐). 다른 표현의 검색 순위 q'를 추가 검색 채널의 대리로 사용한다. 점수는 가중 역순위 융합의 단순 변형이다.

$$
S_w(d;q,q')=\frac{\mathbf{1}[d\in A_q]}{60+r_q(d)}
+w\frac{\mathbf{1}[d\in A_{q'}]}{60+r_{q'}(d)}.
$$

A_q는 q의 상위 50개 이하 문서 집합, r는 해당 순위(양의 정수), 문서가 없으면 해당 항 전체가 0, 60은 고정 rank smoothing 상수, w는 추가 검색의 무차원 상대 가중치이다. 계산 결과도 무차원 순위 점수이다. 점수 내림차순, 동점은 문서 ID 사전식 오름차순으로 정렬한다. 이 식은 기존 RRF 계열의 가중 변형이며, 참고: Cormack, Clarke, Büttcher(2009), ACM SIGIR, Reciprocal Rank Fusion, https://doi.org/10.1145/1571941.1572114 . 실험의 60, 50, 10, 1, 0.25는 작성자가 정한 비교 조건이지 도서관의 확정 운영값이 아니다.

| 팔 | L→C 가중치 | C→L 가중치 |
|---|---:|---:|
| B0 원 질의 | 0 | 0 |
| S 강한 대칭 확장 | 1 | 1 |
| S025 약한 대칭 확장 | 0.25 | 0.25 |
| A 비대칭 | 1 | 0.25 |

같은 문서가 두 순위에 있으면 두 점수를 합산한다. w=0이면 원 순위와 동일하다. A는 각 방향에서 S 또는 S025와 정의상 같은 팔이다. A의 장점은 어느 방향에 어떤 팔을 배치했는지에서만 나오며 새로운 랭커의 성능이 아니다.

qrels의 grade>0인 문서를 관련으로 두고, 주제별 판정된 관련 문서 수를 G_t, 상위 10개 중 관련인 수를 TP, 판정되지 않은 수를 U로 센다.

$$
P_{\mathrm{obs}}@10=\frac{TP}{10},\quad
R_{\mathrm{judged}}@10=\frac{TP}{G_t},\quad
U@10=\frac U{10}.
$$

단위는 무차원 비율이고 표에는 100을 곱한 %로 표시한다. 이는 미판정을 관련으로 세지 않는 보수적 관측 P이며, 실제 P는 완전 판정 하에서 TP/10부터 (TP+U)/10 사이일 수 있다. R의 분모는 **판정된** 관련 문서 수로 전체 코퍼스 실제 관련 문서 수가 아니므로 실제 절대 재현율이 아니다. 모든 팔은 동일 qrels와 grade 규칙을 사용했다. 원자료: https://github.com/CLEFeHealth/CLEFeHealth2016Task3/blob/master/qrels/task2.qrels .

### 5.4 실제 계산 결과

각 셀은 TP/U(건); 관측 P%, 판정 기준 R%이다. 해당 주제 G는 별도 표시한다. 모두 정확히 10개를 반환했다. 입력은 §5.1의 공개 qrels와 순위 파일이다.

| 분할 / 주제 / 방향 | G_t | B0 | S | S025 | A |
|---|---:|---|---|---|---|
| DEV 125 L→C | 61 | 1/0; 10, 1.64 | 1/0; 10, 1.64 | 1/0; 10, 1.64 | 1/0; 10, 1.64 |
| DEV 125 C→L | 61 | 1/3; 10, 1.64 | 1/0; 10, 1.64 | 1/2; 10, 1.64 | 1/2; 10, 1.64 |
| TEST 136 L→C | 11 | 2/5; 20, 18.18 | 3/3; 30, 27.27 | 2/4; 20, 18.18 | 3/3; 30, 27.27 |
| TEST 136 C→L | 11 | 4/3; 40, 36.36 | 3/3; 30, 27.27 | 4/3; 40, 36.36 | 4/3; 40, 36.36 |
| TEST 128 L→C | 31 | 0/7; 0, 0.00 | 2/2; 20, 6.45 | 0/7; 0, 0.00 | 2/2; 20, 6.45 |
| TEST 128 C→L | 31 | 2/4; 20, 6.45 | 2/2; 20, 6.45 | 2/4; 20, 6.45 | 2/4; 20, 6.45 |

자료: https://github.com/CLEFeHealth/CLEFeHealth2016Task3/blob/master/qrels/task2.qrels ; https://github.com/CLEFeHealth/CLEFeHealth2016Task3/blob/master/runs_t1/baselineterrierBM25spam90_EN_Run1.txt .

보류 2개 주제에 대한 방향별 macro 평균(관련 문서 수의 합으로 가중하지 않고 각 주제를 동등하게 가중, 계산은 반올림 전 값 사용):

| 방향 | 지표 (%) | B0 | S | S025 | A | A−B0 (pp) | A−S (pp) | A−S025 (pp) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| L→C | P@10 | 10.00 | 25.00 | 10.00 | 25.00 | +15.00 | 0.00 | +15.00 |
| L→C | R@10 | 9.09 | 16.86 | 9.09 | 16.86 | +7.77 | 0.00 | +7.77 |
| C→L | P@10 | 30.00 | 25.00 | 30.00 | 30.00 | 0.00 | +5.00 | 0.00 |
| C→L | R@10 | 21.41 | 16.86 | 21.41 | 21.41 | 0.00 | +4.55 | 0.00 |

**해석.** DEV 125에서는 어느 팔도 관측 P/R을 개선하지 못했다. TEST 136에서는 강한 양방향 확장이 L→C에 도움을 주고 C→L에는 손해를 주었다. TEST 128에서는 L→C에 도움을 주나 C→L 관측 P/R은 대칭 팔과 동일했다. 보류 자료의 역방향에서 A는 B0와도 같다. 그러므로 역방향 0.25 자체의 추가 이익은 입증되지 않았으며 역방향 무확장 팔을 반드시 추가 비교해야 한다. 또한 128의 C→L에서는 S가 미판정 2개, A가 4개다. 관측 정밀도가 같아도 실제 우열이 바뀔 수 있다. 원 데이터의 판단 깊이와 두 표현의 내용 차이, 스팸 필터, 해당 랭커의 성능이 결과에 영향을 줄 수 있다.

이 결과는 비대칭 가중치의 기전과 방향별 손익의 가능성을 보여주는 실제 공개 자료 재생이다. 그러나 시험 단위가 두 주제뿐이고 선택된 일상↔전문어 사례이므로 유의성이나 일반적 우월성을 주장하지 않는다. 완전한 독립 명칭 변경 실험, 한국어 보류 실험, 다른 기준 검색기 비교: **not found / 이번에 실행하지 않음**.

### 5.5 재현 코드

아래 Python은 이번에 실제 수행한 JavaScript 파싱·계산과 같은 절차를 재현하도록 작성한 독립 스크립트이다. Python판 자체를 별도 런타임에서 실행 검증하지는 않았다. GitHub 원본 파일의 SHA-1을 검증하도록 했다. 큰 파일의 일반 API 조회에서 실패하면 Git blob API 또는 해당 저장소에서 직접 파일을 받을 수 있다. 외부 네트워크 접근과 원자료 이용 조건을 먼저 확인할 것. 제3자 자료를 이 커밋에 복사하지 않았다.

~~~python
from collections import defaultdict
from urllib.request import urlopen
from hashlib import sha1
import xml.etree.ElementTree as ET

base = "https://raw.githubusercontent.com/CLEFeHealth/CLEFeHealth2016Task3/master/"
files = {
    "eng_queries/queries2016.xml": "c715b379efd59e5ac5d624d9fb4d102af50e2a52",
    "qrels/task2.qrels": "672fddc97a12e9daa2369ce55330797076977729",
    "runs_t1/baselineterrierBM25spam90_EN_Run1.txt":
        "dbd81b09699ce8d1baf39c6e9f5d5fa3b1c60dec",
}
def get(path):
    with urlopen(base + path) as response:
        raw = response.read()
    digest = sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
    assert digest == files[path], (path, digest)
    return raw.decode("utf-8")

xml = ET.fromstring(get("eng_queries/queries2016.xml"))
queries = {q.findtext("id"): q.findtext("title") for q in xml.findall("query")}
judgments = defaultdict(dict)
runs = defaultdict(list)
for line in get("qrels/task2.qrels").splitlines():
    if line.strip():
        t, _, d, grade = line.split()
        judgments[t][d] = int(grade)
for line in get("runs_t1/baselineterrierBM25spam90_EN_Run1.txt").splitlines():
    if line.strip():
        q, _, d, r, _, _ = line.split()
        runs[q].append((d, int(r)))
assert sum(map(len, judgments.values())) == 25000
assert sum(map(len, runs.values())) == 31168

def fuse(q, other, w):
    a = sorted(runs[q], key=lambda z: z[1])[:50]
    b = sorted(runs[other], key=lambda z: z[1])[:50]
    scores = {d: 1 / (60 + r) for d, r in a}
    if w > 0:
        for d, r in b:
            scores[d] = scores.get(d, 0) + w / (60 + r)
    return sorted(scores, key=lambda d: (-scores[d], d))[:10]

cases = [
    ("DEV", "125", "125003", "125001"),
    ("TEST", "136", "136002", "136001"),
    ("TEST", "128", "128005", "128002"),
]
macro = defaultdict(list)
for split, t, lay, tech in cases:
    g = judgments[t]
    pos = sum(v > 0 for v in g.values())
    for direction, q, other in [
        ("L-C", lay, tech), ("C-L", tech, lay)
    ]:
        for arm, w in [
            ("B0", 0), ("S", 1), ("S025", .25),
            ("A", 1 if direction == "L-C" else .25)
        ]:
            top = fuse(q, other, w)
            assert len(top) == 10 and pos > 0
            tp = sum(g.get(d, 0) > 0 for d in top)
            u = sum(d not in g or g[d] < 0 for d in top)
            p, r = tp / 10, tp / pos
            print(split, t, direction, arm, pos, tp, u,
                  round(100*p, 2), round(100*r, 2))
            if split == "TEST":
                macro[direction, arm].append((p, r))

for (direction, arm), values in macro.items():
    print(direction, arm, [round(100*sum(x[i] for x in values)
                                 / len(values), 4) for i in (0, 1)])
~~~

### 5.6 실험에서 실제 구용어↔정식 용어로 넘어갈 때 추가할 통제

[제안] 원 검색과 원문 보존 방식은 일반 보고서의 B0/S/U/A/Sctx/B_norm을 유지한다. 추가로 동일한 모델, 채널, 호출 예산의 대칭 약/강 가중치 팔, 정방향만 확장, 역방향만 확장, 사전 정규화만, 문서 확장만, 질의 확장만, 양쪽 확장을 비교한다. 채널별 확장을 용어 방향의 효과와 교차 분리한다. 표준 대비 추가 호출 비용도 통제한다. 예를 들어 위 재생에서 w=0인 경우 하나의 검색만 썼으나 w>0인 경우 두 순위를 사용하므로 동일 연산비 이익이라고 볼 수 없다.

양쪽 질의에 대해 독립 판단된 고정 qrels에서 각 정책의 paired difference를 정보 요구 i별로 기록한다.

$$
\Delta P_{i,s}=P_{i,s}(A)-P_{i,s}(B),\quad
\Delta R_{i,s}=R_{i,s}(A)-R_{i,s}(B),\quad
\overline{\Delta R}_s=\frac{1}{n_s}\sum_{i=1}^{n_s}\Delta R_{i,s}.
$$

P와 R은 0~1, n_s는 해당 방향 평가 정보 요구의 수(건), 100배하면 pp 변화량이다. 양쪽 표현을 하나의 묶음으로 재표집하는 paired bootstrap 또는 사전 명시한 paired randomization을 이용한다. 여러 비교군 및 여러 지표에서 우연히 유리한 하나만 선택하지 않는다. 이는 우리 평가 설계이며 위 CLEF의 보류 2개 주제에 신뢰구간을 산출해 일반화를 주장하지 않는다.

기준 질의가 현행 정책이나 역사 정책 중 어느 쪽인지, 정보 요구가 단순 찾기인지 근거 검증인지, 언어 방향과 용어 방향이 무엇인지 분리하여 표를 낸다. 대상 코드·시간·조건이 바뀐 경우 관련성 qrels를 양쪽 표현에 자동 복제하지 않는다.

## 6. 주장–근거 쌍과 문서 쌍을 분리하는 산업 선례

[관행] ESCI 쇼핑 검색은 Exact, Substitute, Complement, Irrelevant를 구분한다. 이는 사용자 요청을 직접 충족하는 상품과 관련된 상품을 동일한 긍정 라벨로 처리하지 않는 평가 선례이다. Reddy 등(2022), Shopping Queries Dataset, https://arxiv.org/abs/2206.06588 ; https://www.amazon.science/code-and-datasets/shopping-queries-dataset-a-large-scale-esci-benchmark-for-improving-product-search .

[확립: 연구 조건 한정] Wadden 등(2022), Findings EMNLP, SciFact-Open은 제한된 초록 집합이 아니라 약 500,000개 초록을 대상으로 주장 검증을 평가하며 여러 시스템의 검색 후보를 모아 사람 검토를 수행했다. 제한된 후보 조건의 평가보다 개방 평가에서 성능 하락을 보고하고, 특정 조건에서만 성립하는 근거 사례의 어려움을 다룬다. https://aclanthology.org/2022.findings-emnlp.347/

[제안] 우리 데이터는 문서 관련성의 등급과 근거 판정을 서로 다른 열로 저장한다.

| 질의–문서 등급 | 주장–근거 레이블의 가능성 | 예시(가상) |
|---|---|---|
| exact applicable | SUPPORT, REFUTE, INSUFFICIENT 모두 가능 | 동일 공정·조건에서 비용 증가인지 감소인지에 대한 원 실험 |
| related / historical | 조건부 지지 또는 현재 주장에는 불충분 | 예전 파라미터 범위의 실험 보고서 |
| complement / background | 원칙 설명, 직접 지지 아님 | 일반 연구 방법 문헌 |
| irrelevant | 해당 주장에 대한 근거 없음 | 같은 약어를 쓰는 다른 공정 |

검색 랭킹에서 related/historical을 별도 화면으로 제시하는 것은 유용할 수 있으나 현재 주장의 지지 근거로 승격하면 안 된다. 출처 URL이 맞아도 인용 구간, 버전, 조건, 결과 방향이 틀리면 오답으로 센다. 이 구분은 위 ESCI 및 SciFact-Open으로부터 응용한 정책이며 외부 자료의 기존 레이블을 동일 의미로 바꾸어 읽는 것이 아니다.

엄격 지표를 다음과 같이 둔다. 평가 단위 e는 (claim_id, claim_version, source_id, source_version, evidence_span, applicability_condition, stance)이며 정답 집합 E_c, 출력 집합 \hat E_c에 대해

$$
P_E=\frac{|\hat E_c\cap E_c|}{|\hat E_c|},
\quad R_E=\frac{|\hat E_c\cap E_c|}{|E_c|}.
$$

분모는 각각 제시 근거 쌍 수와 판정된 유효 근거 쌍 수(건), 단위는 무차원. 판정 불충분과 반박을 동일 레이블로 두지 않는다. 근거가 아직 미해결인 질문은 자동으로 확정하지 않는 보류 정확도를 따로 평가한다. 무근거 주장에 대해 분모가 0인 경우 해당 P/R을 정의하지 않고 보류 지표에서 평가한다. SciFact-Open은 근거 평가의 선례이며 이 엄격 버전·조건 필드는 우리 요구에 맞춘 추가이다. https://aclanthology.org/2022.findings-emnlp.347/

## 7. 2021~2026 발전을 적용하는 순서 및 채택을 무효화할 조건

### 7.1 최근 동향을 기술 채택 후보로 정리

| 연도 | 분야/발전 | 우리 시스템에서의 시험 |
|---|---|---|
| 2021 | 사전 그래프 기반 전문어 질의 재구성 및 과학 약어 판별 공유과제; XOR QA | 전문어 후보를 찾되 원문 보호, 약어 문맥 판별, 영문 근거 채널 분리. https://doi.org/10.1145/3459637.3482382 ; https://research.adobe.com/publication/acronym-identification-and-disambiguation-shared-tasks-for-scientific-document-understanding/ ; https://aclanthology.org/2021.naacl-main.46/ |
| 2022 | 다국어 약어 주석, ESCI 등급, 개방 주장 검증 | 의미와 관계 유형, 관련성과 근거 유효성, 대규모 후보의 미판정 분리. https://aclanthology.org/2022.coling-1.292/ ; https://arxiv.org/abs/2206.06588 ; https://aclanthology.org/2022.findings-emnlp.347/ |
| 2023 | 기술 규정의 질의/문서 확장 실험, MIRACL, Query2doc, RxNorm 상태 변경 | 검색 단계의 분리, 언어별 정답지, 생성 확장 비교 및 용어 이력. https://www.ucl.ac.uk/bartlett/construction/sites/bartlett_construction/files/document_and_query_expansion_for_information_retrieval_on_building_regulations.pdf ; https://aclanthology.org/2023.tacl-1.63/ ; https://aclanthology.org/2023.emnlp-main.585/ ; https://lhncbc.nlm.nih.gov/RxNav/news/HistoryStatus-Changes-202303.html |
| 2024 | 광범위한 생성 확장 비교 및 conformal risk control | 약한/강한 검색기별 확장 손익, 자동 승인 오류의 조건부 보정 실험. https://aclanthology.org/2024.findings-eacl.134/ ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html |
| 2025 | QPP에 의한 질의 재구성 선택 연구(프리프린트), IPC 개정 지침 | 질의별 확장 선택의 효과와 분야별 전이 여부 검증; 개정 scope 관리. https://arxiv.org/abs/2504.01101 ; https://www.wipo.int/export/sites/www/classifications/ipc/en/general/guidelines_revision_ipc.pdf |
| 2026 | 결과를 고려하는 질의 품질 예측, 채널 비대칭 확장(프리프린트), 특허 패밀리 검색 | 사전 승인 대신 품질 예측을 쓰지 않고, 별도 채널과 도메인 보류 실험으로 검증. https://doi.org/10.1145/3815198 ; https://arxiv.org/abs/2608.15851 ; https://doi.org/10.1016/j.array.2026.100720 |

최근 발표의 직접적인 구→현행/현행→구 P/R의 보편적 우위 또는 한영 제조 연구 자료에서의 신뢰 가능한 임계값: **not found**.

### 7.2 우리 연구 도서관의 구현 우선순위

[제안] 첫 번째는 의미 관계와 검색 행동을 분리한 용어 이력이다. 단순 철자 변경·검토된 번역·동일 개념 명칭 변경에 대해선 대칭 후보를 보존한다. 범위 변경은 구개념과 현행 개념을 함께 표시한다. 예컨대 프로젝트에서 쓰는 '빈 복귀'와 '머무름'은 가상 설명에서 상반된 정책으로 취급하며 동의어 처리하지 않는다. '축약 장부'를 총비용의 동의어로 처리하지 않고 구성 항목과 관계로 연결하는 식이다. 이러한 내부 용어 예시의 실제 정의를 확정할 공개 출처는 **not found**이며 프로젝트의 승인된 용어 정의를 기준으로 검증해야 한다. 이 원칙의 외부 전이 근거: https://www.wipo.int/en/web/classification-ipc/faq ; https://lhncbc.nlm.nih.gov/RxNav/APIs/api-RxNorm.getRxcuiHistoryStatus.html .

두 번째는 원질의 sparse 앵커와 검토된 메타데이터/의미 검색을 병렬로 실행할 수 있는 구조이다. 이 단계에서 숫자, 단위, 시간 조건, 부정, 고유 식별자, 미해결/채택 상태가 의도치 않게 변하지 않도록 검사한다. 생성된 텍스트는 원문·근거와 구분해 보관한다. 직접 근거: 건축 규정과 Weller 비교, https://www.ucl.ac.uk/bartlett/construction/sites/bartlett_construction/files/document_and_query_expansion_for_information_retrieval_on_building_regulations.pdf ; https://aclanthology.org/2024.findings-eacl.134/ .

세 번째는 실제 구/정식 쌍과 한영 쌍의 독립 정답지이다. 내부의 동일 연구 질문에 속한 여러 보고서를 하나의 정보 요구 그룹으로 묶고, 개정 전후의 결정 기록을 포함해 완전히 다른 시기·개념을 보류한다. 같은 논문이 여러 보고서에 인용되어 있더라도 검색 문서 중복과 근거 출처 중복은 다른 분모에서 제거한다. 근거 평가와 관련성 평가의 정답지는 분리하며 각 검토자가 방법 이름과 순위를 보지 않도록 한다. 전이 근거: https://github.com/CLEFeHealth/CLEFeHealth2016Task3 ; https://aclanthology.org/2023.tacl-1.63/ ; https://aclanthology.org/2022.findings-emnlp.347/ .

네 번째는 방향별 증분 가치와 위험의 사전 등록이다. 자동 확장 승인 임계값은 독립 보정 집합으로 정하고, 역사 조회에서는 누락 위험을 별도 관리한다. 같은 문서/개념의 쌍들을 독립 표본 수로 부풀리지 않는다. https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html .

### 7.3 반증/실패 판정

수치는 사전에 정할 정책 계약으로 두고 임의의 보편 임계값을 주장하지 않는다. 실제 오류 비용과 허용 재현율 손실: **not found**. 다음 조건을 사전 등록한다.

| 무효화 조건 | 해석 및 조치 |
|---|---|
| 완전 동의어 층에서 A가 대칭 확장보다 낮은 R 또는 동일 비용에서 더 낮은 효용 | 불필요한 방향 제한; 대칭 후보 복구 |
| 구→현행 방향의 보류 시험에서 강한 대칭/약한 대칭/무확장 중 최선보다 실질적 이익 없음 | 비대칭 규칙 자체의 추가 가치 불입증 |
| 현행→구에서 폐기·약어 오류를 줄이더라도 역사 근거 R 손실이 사전 허용 범위를 초과 | 역방향 정책 실패, 역사 모드 보강 |
| 동일 비용·채널·문맥의 대칭 방식이 두 방향 모두 지배 | 방향별 별도 가중치의 복잡성을 제거 |
| P/R 개선이 미판정 문서의 구성 차이, 다른 검색 비용 또는 쌍 의미 변화로 설명됨 | qrels 보강 및 동등 비용 실험이 완료되기 전 결론 보류 |
| 용어 확장으로 인해 조건이 변하거나 반박/미해결 주장을 지지/채택으로 바꿈 | 해당 규칙의 자동 적용 차단, 평균 검색 성능 개선으로 상쇄하지 않음 |
| 보정·시험 사이 개정/언어/산업 이동으로 교환가능성 조건 깨짐 | 위험 보장 주장 철회, 별도 층의 재보정 |
| 비교 구간이 사전 합격 경계를 가로지르거나 독립 표본 부족 | 미결정, 결과를 성공으로 승격하지 않음 |

위 판정 계약의 근거는 확장의 성능 이질성(https://aclanthology.org/2024.findings-eacl.134/), 기술 규정의 채널별 성능(https://www.ucl.ac.uk/bartlett/construction/sites/bartlett_construction/files/document_and_query_expansion_for_information_retrieval_on_building_regulations.pdf), 이력의 비동치 가능성(https://lhncbc.nlm.nih.gov/RxNav/APIs/api-RxNorm.getRxcuiHistoryStatus.html), 위험 제어의 가정(https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html), 실제 개방 근거 검색의 어려움(https://aclanthology.org/2022.findings-emnlp.347/)이다.

## 8. 근거 한계 및 최종 판단

직접 확인되지 않은 항목:

- 실제 제조/물류 구용어와 현행 용어를 양 방향 질의로 만들고 독립 사람 qrels까지 포함한 공개 정답지: **not found**.
- 공개 약어 의미 정답을 검색 관련성 및 주장–근거 정답과 동시에 연결한 완성형 한영 자료: **not found**.
- 서로 다른 질문의 각 보고서와 결정 그래프를 실제 내부 시스템에서 검색한 성능: **not found**.
- 적정 방향별 가중치·안전 임계값 및 재현율의 보편적 손실 허용치: **not found**.
- 2026년 특허 검색 논문의 원문 상세 표, 데이터 재이용 조건, 최신 프리프린트의 독립 재현 결과: 해당 확인 범위에서 **not found**.
- 일부 원문은 본문/표 텍스트 또는 저자 초록을 확인했으나 PDF 화면 열람 제한(IPC 가이드라인, 건축 규정, CLEF 후속 설명) 및 출판사 접근 제한(DAPFAM)이 있었다. 공개 자료 전수조사 및 저자 접촉은 하지 않았다.
- 공개 CLEF 비교는 실제 순위와 기존 독립 qrels를 이용했지만 연구자가 선택한 3개 사례 중 보류 2개, 일상/전문어 대리 문제, 단일 BM25 보관 실행, 그룹 단위 qrels, 미판정 다수라는 한계가 있다. 가중치 및 분할은 탐색적 설계로서 실제 시스템에서 합의된 기준이 아니다. Python 재현 코드는 실제 수행한 JavaScript 계산의 이식본이며 별도 실행 검증은 하지 않았다.

**최종 판단 [제안]:** 비대칭 확장은 구용어를 표준 용어로 강제 치환하는 기능이 아니라, 개념의 변경 범위와 검색 의도, 양쪽 언어와 문맥, 검색 채널 및 실패 비용을 제어하는 정책 후보로 정의한다. 확장 성능 자체의 비대칭 가능성은 실측한 공개 대리 실험과 기술 규정의 채널 비교에서 뒷받침된다. 그러나 정확한 구↔현행 쌍에서 비대칭이 우월하다는 강한 결론은 확보되지 않았다. 독립 정답지를 만들고 비교군과 실패 조건을 고정하기 전에는 채택을 유보한다.

## 9. 이웃 분야 관점에서 우리 사례가 달라지는 점 → 직접 근거

| 변경할 설계 | 근거 URL |
|---|---|
| K105-A01. 명칭 변경·범위 변경·복수 대체·폐기와 역방향 이력 탐색을 분리 | https://lhncbc.nlm.nih.gov/RxNav/APIs/api-RxNorm.getRxcuiHistoryStatus.html ; https://lhncbc.nlm.nih.gov/RxNav/news/HistoryStatus-Changes-202303.html ; https://www.wipo.int/en/web/classification-ipc/faq |
| K105-A02. 번역/전문어 후보의 근거 등급과 검색 성능을 별도로 측정 | https://www.wipo.int/en/web/wipo-pearl/guide ; https://doi.org/10.1145/3459637.3482382 |
| K105-A03. 약어→정식은 질의 의미, 정식→약어는 문서 실제 의미까지 확인 | https://github.com/amirveyseh/AAAI-21-SDU-shared-task-2-AD ; https://aclanthology.org/2022.coling-1.292/ |
| K105-A04. 질의·문서·sparse·dense 확장을 교차 시험하고 원질의를 앵커로 보존 | https://www.ucl.ac.uk/bartlett/construction/sites/bartlett_construction/files/document_and_query_expansion_for_information_retrieval_on_building_regulations.pdf ; https://aclanthology.org/2024.findings-eacl.134/ ; https://arxiv.org/abs/2608.15851 |
| K105-A05. 약어·개정 방향별 확장 비용 및 보류 위험을 보정하되 위험 정리의 가정을 확인 | https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://doi.org/10.1145/3815198 |
| K105-A06. 공개 실제 질의와 독립 qrels에서 대칭 강/약·무확장·비대칭의 양방향 비교를 반복 | https://github.com/CLEFeHealth/CLEFeHealth2016Task3/blob/master/eng_queries/queries2016.xml ; https://github.com/CLEFeHealth/CLEFeHealth2016Task3/blob/master/qrels/task2.qrels ; https://github.com/CLEFeHealth/CLEFeHealth2016Task3/blob/master/runs_t1/baselineterrierBM25spam90_EN_Run1.txt |
| K105-A07. 한국어/영어 평가를 독립 운영하고 번역 방향을 개정 방향과 분리 | https://aclanthology.org/2021.naacl-main.46/ ; https://aclanthology.org/2023.tacl-1.63/ ; https://github.com/project-miracl/miracl |
| K105-A08. 정확한 적용 가능성, 관련 배경, 대체 후보, 반박 및 미해결 근거를 구별 | https://arxiv.org/abs/2206.06588 ; https://aclanthology.org/2022.findings-emnlp.347/ |
| K105-A09. 동일 연구 질문·개념·버전 그룹의 개발/보류 누수를 차단하고 다른 분야 평가를 별도 실시 | https://doi.org/10.1016/j.array.2026.100720 ; https://github.com/CLEFeHealth/CLEFeHealth2016Task3 ; https://aclanthology.org/2024.findings-eacl.134/ |
| K105-A10. 공개 원자료의 이용 조건을 지키며 내부 구/현행 쌍을 별도 판정; 외부 수치의 직접 전이를 금지 | https://www.wipo.int/en/web/wipo-pearl/terms-wipopearl ; https://github.com/rubenkruiper/IRReC ; https://clefehealth.imag.fr/clefehealth.imag.fr/index7e89.html?page_id=308 ; https://github.com/project-miracl/miracl |
