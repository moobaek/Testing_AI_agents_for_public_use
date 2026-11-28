---
id: K103-webgpt
question_id: K103
domain: knowledge-retrieval
source: webgpt
title: 한 질문에 정답 문서가 여럿인 다국어 검색 평가
origin: research-loop/README.md — 질문 ID별 복수 결과와 영문 질문·한영 원문 검색
---
# K103 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# K103 연구 보고서 — 하나의 질문에 복수 보고서가 존재하는 한·영 이중언어 연구 지식 검색의 평가

- 조사일: 2026-11-28
- 조사 방식: 일반 웹 검색으로 논문 원문, 데이터 배포처, 평가 코드, 표준 문서를 직접 확인. Deep Research 미사용.
- 평가 대상: 한·영 보고서, 원출처, 개별 주장 및 버전이 있는 시뮬레이션 결정 그래프를 함께 검색하는 연구 라이브러리.
- 근거 표기: **확립** = 표준 정의 또는 해당 논문에서 직접 입증·보고한 사실(그 연구의 범위 내); **관행** = 연구 평가에서 사용되는 절차 또는 공개 구현; **논쟁/한계** = 결과가 조건에 의존하거나 외삽할 근거가 부족한 부분; **제안** = K103용 설계 선택, 아직 검증되지 않은 가설. **not found** = 이번 조사에서 요청에 맞는 직접 근거를 찾지 못함. 검색 실패가 존재하지 않는다는 증명은 아니다.
- 한계: 이번 작업은 문헌 조사와 작은 인공 예제의 계산이다. 실제 라이브러리 전체, 판정 원장 및 검색 실행 결과를 확보해 실험하지 않았다. K103의 실측 검색 점수, 신뢰구간, 효과 크기는 not found. 공개 벤치마크 표의 수치를 실제 TAKT/연구 라이브러리 성능으로 간주하지 않는다.

## 0. 요약과 판정

**권고: 질문 하나에 정답 보고서 하나를 강제로 지정하지 말고, 질문–보고서의 다중 관련성 판정(qrels), 질문–독립 증거군의 관련성 판정, 주장–근거 구간의 지지/반박/조건부 판정을 분리한다.** 최종 성능은 한·영 질의별 Recall@k 및 nDCG@k로 표시하며, 복제본이 차지한 순위를 그대로 비용으로 계산하는 증거군 지표와 주제군 단위의 짝지은 신뢰구간을 함께 사용한다.

확립된 근거는 다음과 같다.

1. 다단계 관련성 및 순위 할인: Järvelin & Kekäläinen (2002), ACM Transactions on Information Systems (TOIS), 20(4), 422–446. https://doi.org/10.1145/582415.582418
2. 중복 내용과 새로운 정보의 분리 평가: Clarke, Kolla, Cormack, Vechtomova, Ashkan, Büttcher & MacKinnon (2008), SIGIR, 659–666. https://doi.org/10.1145/1390334.1390446 ; 저자 원문 https://cormack.uwaterloo.ca/novelty.pdf
3. 한국어·영어를 포함하는 사람이 판정한 다중 문서 검색: Zhang, Thakur, Ogundepo, Kamalloo, Alfonso-Hermelo, Li, Liu, Rezagholizadeh & Lin (2023), TACL 11, 1114–1131, MIRACL. 다만 이는 언어마다 독립적인 단일언어 검색이다. https://aclanthology.org/2023.tacl-1.63/
4. 한·영을 포함하는 실제 교차언어 및 혼합언어 평가: NTCIR-4/5 CLIR. 다단계 판정과 복수 문서 qrels가 있지만 문서 데이터는 연구목적 이용 계약 대상이다. https://research.nii.ac.jp/ntcir/permission/ntcir-4/perm-en-CLIR.html ; https://research.nii.ac.jp/ntcir/permission/ntcir-5/perm-en-CLIR.html
5. 최신 신경 검색에 적합한 교차언어 및 다국어 평가 예: HC4 및 NeuCLIR. 한국어를 포함하지 않으므로 방법 검증에만 사용한다. https://arxiv.org/abs/2201.09992 ; https://trec.nist.gov/data/neuclir2024.html
6. 주장–근거 분리: Wadden et al. (2020), EMNLP, SciFact. https://aclanthology.org/2020.emnlp-main.609/
7. 의존성이 있는 관측치의 집단 분할: Roberts et al. (2017), Ecography 40, 913–929. https://doi.org/10.1111/ecog.02881 ; IR 시스템 짝비교: Smucker, Allan & Carterette (2007), CIKM. https://doi.org/10.1145/1321440.1321528

**직접 검증의 공백:** 한·영 혼합 보고서에서 복수 출처, 과거 용어, 결정 그래프의 시점·버전, 조건부 판정 및 미해결 주장까지 모두 독립 평가한 공개 데이터와 성능 범위는 not found. 따라서 아래의 조합은 표준을 응용한 K103 평가 계약 제안이지 이미 검증된 통합 표준이 아니다.

## 1. (a) 관측 단위·결정 변수·결정 시점의 정보

### 1.1 문제 정의

정보검색의 일반적인 평가 단위는 정보 요구(topic), 검색 대상 문서, 관련성 판정이다(확립). 출처: Manning, Raghavan & Schütze (2008), Introduction to Information Retrieval, Cambridge University Press, ch. 8. https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-ranked-retrieval-results-1.html ; NeuCLIRBench 저자 논문 https://arxiv.org/abs/2511.14758

K103에서는 이를 다음으로 구체화한다(제안).

- 질의 발생 사건 q = (qid, family_id, intent_id, text, lang, t, snapshot_id, scope). 한 사건은 한 언어로 제시된 하나의 정보 요구다. lang은 ko/en, 혼용은 별도 진단 계층; t는 검색 요청의 정보 기준 시점(UTC ISO 8601)이다. 동일 질문 번역·패러프레이즈는 같은 family_id를 갖고 개별 qid를 갖는다.
- 문서 d = (doc_id, revision_id, content_hash, lang, source_url, published_at, ingested_at, valid_from, valid_to, source_group_id). 보고서 버전은 개별 검색 대상이며 출처의 정체성과 구별한다.
- 근거 e = (evidence_id, source_id, source_version, page/section/offset, content_hash, measurement_context, availability_time). 보고서 자체가 원출처가 아닐 수 있으므로 페이지·표·문단 등 구체적 위치를 붙인다.
- 주장 c = (claim_id, proposition, condition, quantity, unit, comparator, uncertainty, graph_revision, status). 조건과 비교 대상이 달라지면 다른 주장으로 보며, 단위 및 분모를 보존한다.
- 결정 D = 검색 정책 A가 q와 해당 시점의 정보 I_t에 대해 반환한 순서 있는 후보 목록 L_A(q) = (d_1,...,d_k) 및 연결된 e와 c. 선택/추천 결과의 정당성은 검색 관련성과 별도 평가한다.
- 관측 단위: (qid, doc_id@revision_id)와 (claim_id, evidence_id@source_version); 통계 독립 단위는 주제군 family_id. 언어 비교의 단위는 같은 정보 요구의 ko/en 짝이며, 두 질의를 독립 표본으로 두 번 계산하지 않는다.

시점/출처 구조의 표준 근거: W3C PROV-O (2013-04-30 Recommendation)는 prov:wasDerivedFrom, prov:wasRevisionOf, prov:generatedAtTime, prov:invalidatedAtTime 등 출처와 생성·폐기 표현을 제공한다. https://www.w3.org/TR/prov-o/ ; W3C SKOS Reference (Miles & Bechhofer 편집, 2009-08-18 Recommendation)는 언어 태그가 있는 prefLabel, altLabel, hiddenLabel 등을 제공한다. https://www.w3.org/TR/skos-reference/ . K103의 시간 필터나 주장 상태 기계 자체가 W3C 표준으로 정해진 것은 아니다.

### 1.2 시점 스냅샷과 검색 범위

다음은 권고하는 형식적 계약이다(제안, PROV-O 및 HC4의 시점 제한 자료 작성에서 착안: https://www.w3.org/TR/prov-o/ ; https://arxiv.org/abs/2201.09992).

$$
I_t=(C_t,G_t,V_t,M_t),\qquad
C_t=\{d: published\_at(d)\le t,\ ingested\_at(d)\le t,\ ACL(d,q)=1\}.
$$

- C_t: 시점 t까지 공개 및 라이브러리 입수된 문서 버전 집합; G_t: 그때 존재했던 그래프 revision; V_t: 당시 용어집 및 별칭; M_t: 당시 동결한 검색기 모델/설정. ACL은 접근 권한의 이진 지시자이다.
- 검색 결과의 적합성은 질의가 현재 채택된 결정인지, 과거 결정을 묻는지, 역사적 변경 경로를 묻는지에 따라 결정한다. 과거 버전은 역사 질의에 유효할 수 있다. 현재 질의에서 만료된 규칙을 현재 적용 가능한 것처럼 제시하면 오류다.
- 생성시각과 유효기간은 별도 관리한다. 뒤늦게 기록한 과거 측정은 검색시점 당시 입수되지 않았다면 평가 정답에 넣지 않는다. 실제 날짜와 단위가 없는 근거는 보완 필요로 표시한다.
- 평가자가 보는 자료: 원 질의, 평가용 의도 설명, t 시점 자료, 출처 원문, 평가 지침. 검색기가 보는 자료: 원 질의와 I_t 중 운영에서 허용된 필드만. 판정 설명이나 qrels, 미래 결정, 숨긴 정답 ID는 검색기 입력 금지.
- 평가 로그: snapshot manifest, 모델 체크포인트 hash, 검색 엔진/형태소 분석기 버전, 언어·번역 경로, 인덱스 hash, 검색 깊이, 각 점수와 검색 시각, 그래프 revision 및 URL을 함께 남긴다.

### 1.3 정보 요구 유형과 반례

| 질의 유형 | 기대 관련 문서/근거 | 반드시 포함할 어려운 음성 예시 |
|---|---|---|
| 과거 용어 | 과거 명칭↔현 명칭 매핑과 해당 버전 자료 | 같은 약어지만 다른 개념, 당시 아직 승인되지 않은 별칭 |
| 조건부 규칙 | 적용 전제와 예외를 명시한 결정 및 실험 | 수치가 같지만 다른 설비·시나리오·경계조건 |
| 실측 증거 | 측정 결과, 단위, 분모, 비교군, 불확실성, 원출처 | 시뮬레이션 결과를 외부 실측처럼 표시, 평균과 개별값 혼동 |
| 미해결 주장 | 지지/반박/부족 근거와 열린 상태 | 검토 제안을 확정 판정으로 표시 |
| 버전 간 변경 | 구·신 결정, 변경 근거, 연결 간선 | 미래 버전 누출, 관계 방향 반전 |
| 복수 보고서 비교 | 상호 독립적인 결과와 서로 다른 조건·논거 | 한 원 논문의 번역, 요약, 재인용을 독립 재현으로 중복 집계 |

표는 K103의 제안이며 실제 빈도는 not found. 근거 설계의 참고: SKOS https://www.w3.org/TR/skos-reference/ ; PROV-O https://www.w3.org/TR/prov-o/ ; SciFact https://aclanthology.org/2020.emnlp-main.609/ ; Clarke et al. https://cormack.uwaterloo.ca/novelty.pdf

## 2. (b) 다중 관련성 판정과 중복 및 누출을 고려한 평가

### 2.1 정답집을 두 층으로 분리

확립: SciFact는 과학적 주장에 대해 문헌 초록을 검색하고 지지·반박 여부와 그에 해당하는 근거 문장을 식별한다. Wadden, Lin, Lo, Wang, van Zuylen, Cohan & Hajishirzi (2020), EMNLP, 7534–7550. https://aclanthology.org/2020.emnlp-main.609/ . FEVER는 문장 기반 주장과 지지·반박·정보 부족 및 필요한 근거를 분리한다. Thorne, Vlachos, Christodoulopoulos & Mittal (2018), NAACL-HLT. https://fever.ai/dataset/fever.html

K103 제안: 검색 관련성 r과 주장 지지관계 y는 다른 라벨이다. 반대 증거도 질의 관련성은 높을 수 있다. 원문에 언급되어 있다는 이유만으로 주장이 참이라고 판정하지 않는다.

| r(q,d) | 관련성 등급(제안) | 판정 규칙 |
|---:|---|---|
| 3 | 직접 관련 | 요청한 결정·양 또는 핵심 근거를 명시, 조건/버전 식별 가능 |
| 2 | 실질 관련 | 질의의 일부를 직접 해결하거나 필수 비교 자료·반대 근거 제공 |
| 1 | 배경 관련 | 용어, 맥락, 탐색 단서이나 해당 요구 자체를 해결하지 않음 |
| 0 | 비관련 | 동일 키워드뿐, 적용 범위 불일치 등 |
| U | 미판정 | 아직 사람이 심사하지 않음; 0과 저장상 구분 |

이 0–3 체계는 K103용이다. NTCIR-5에는 S/A/B/C 네 관련성 범주가 있고 rigid(S+A)와 relaxed(S+A+B)를 별도 정의한다. https://research.nii.ac.jp/ntcir/permission/ntcir-5/perm-en-CLIR.html . 그대로 같다고 가정하지 않는다.

| y(c,e) | 의미(제안) | 판단 조건 |
|---|---|---|
| supports | 주장과 적용 조건을 지지 | 원문 데이터/논증 및 단위·분모 확인 |
| refutes | 같은 조건의 주장을 반박 | 반대 결과, 반례 또는 불일치 근거 |
| conditional | 일부 또는 명시된 제한 하에서만 지지/반박 | 조건을 구조화해 기록 |
| insufficient | 관련 있으나 결론을 도출할 정보 부족 | 데이터/조건 부족, 비교 불가 |
| irrelevant | 주장 판정에 관계없음 | 주제 또는 명제 불일치 |
| U | 미판정 | 심사하지 않음 |

한 주장에 복수의 y가 가능하며, 동일 evidence_id를 참조하는 여러 보고서의 투표를 독립 근거 수로 해석하지 않는다. 조건부 y의 6범주 체계 및 통합 운영에서의 판정 정확도는 not found; FEVER/SciFact의 확장 제안이다. 서로 다른 출처가 지지·반박한다면 주장 상태를 unresolved/conflicting으로 둘 수 있고, 검색 성공과 결론 채택을 분리한다.

### 2.2 독립 판정, 풀링, 불완전 정답

관행: TREC에서 여러 시스템의 상위 결과를 모아 심사하는 pooling은 전체 문서를 전수 판정할 필요를 줄인다. 얕은 풀은 새 검색 방법을 불공정하게 평가할 수 있다. Buckley, Dimmick, Soboroff & Voorhees (2007), Information Retrieval, Bias and the Limits of Pooling for Large Collections. https://www.nist.gov/publications/bias-and-limits-pooling-large-collections

제안 절차:

1. 도메인 전문가가 시스템 결과를 보기 전에 질의·의도·시점·주제군·필수 하위요구를 작성한다. 한·영 번역 짝과 자연스럽게 독립 작성된 질의 모두 포함하되 표시한다.
2. 원시 BM25, 번역 BM25, 다국어 임베딩, 혼합 방식, 그래프 경로 탐색의 후보 상위 집합을 합친다. 사람이 알고 있는 양성 자료 및 동일 용어의 다른 버전·조건의 어려운 음성 후보도 포함한다. 소형 라이브러리는 가능한 범위 전수 판정이 우선이다.
3. 사람 평가자 2인이 문서/근거를 독립 판정하도록 한다(2인은 제안값). 시스템명·순위·점수와 다른 평가자의 판정을 가린다. 질의 의도와 필요한 시점 메타데이터는 가리지 않는다. 출처 신뢰도를 판단해야 하므로 원출처·측정 맥락은 제공한다.
4. 불일치 기록을 보존하고 제3 평가자 또는 합의 절차로 최종 qrels를 확정한다. 보고서 생성 모델, 검색기, 그래프 자동 판정 결과를 정답으로 그대로 사용하지 않는다. 새 모델의 상위 미판정 문서가 많으면 동일 절차로 추가 심사하고 양 시스템을 동일 qrels 버전으로 재평가한다.
5. 원질의 언어, 문서 언어, 평가자 언어, 번역본 여부를 저장한다. 판정 예시를 만들되 테스트 패밀리 정답을 훈련용 예시에 포함하지 않는다.

Voorhees (2000), Information Processing & Management 36(5), 697–716은 TREC에서 판정 차이에도 시스템 순위가 비교적 안정적이었다고 보고했다. 이는 모든 개인 판정이 같거나 작은 연구 지식 컬렉션에서도 안정적이라는 보증은 아니다. https://doi.org/10.1016/S0306-4573(00)00010-8 ; https://www.nist.gov/publications/variations-relevance-judgments-and-measurement-retrieval-effectiveness

판정 일치도(Cohen, 1960, Educational and Psychological Measurement 20(1), 37–46; Cohen, 1968, Psychological Bulletin 70(4), 213–220): https://doi.org/10.1177/001316446002000104 ; https://doi.org/10.1037/h0026256

$$
p_o=\frac{\sum_i n_{ii}}{N},\qquad
p_e=\sum_i p_{i+}p_{+i},\qquad
\kappa=\frac{p_o-p_e}{1-p_e}.
$$

N은 두 평가자가 모두 판정한 쌍 수, n_ij는 첫 번째 평가자의 i 등급 및 두 번째의 j 등급 동시 빈도, p_i+와 p_+i는 주변 비율이다. 등급 0–3은 순서형 가중 카파도 병기한다. 불일치 비용 w_ij=(i-j)^2/9, 관측 비율 O_ij=n_ij/N 및 기대 비율 E_ij=p_i+p_+j를 사용하면:

$$
\kappa_w=1-\frac{\sum_{ij}w_{ij}O_{ij}}{\sum_{ij}w_{ij}E_{ij}}.
$$

y는 순서가 없는 범주이므로 가중치 없는 카파 및 혼동행렬을 사용한다. 두 평가자의 일치도는 최종 중재 전 원판정에서 계산한다. 분모 0이면 정의 불가로 보고하고 원자료 수를 공개한다. K103 판정 일치도 목표치 및 실제값은 not found; 언어·질의형별 확인 후 사전 등록한다.

### 2.3 기본 지표: Recall, nDCG, 판정 커버리지

확립: 관련 문서 회수율은 전체 관련 문서 중 찾아낸 비율이고, nDCG는 등급별 gain을 순위에 따라 할인한 뒤 이상 순위의 gain으로 정규화한다. Järvelin & Kekäläinen (2002), TOIS. https://doi.org/10.1145/582415.582418 ; Manning et al. (2008) https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-ranked-retrieval-results-1.html ; NIST trec_eval의 실제 구현 https://raw.githubusercontent.com/usnistgov/trec_eval/main/m_recall.c ; https://raw.githubusercontent.com/usnistgov/trec_eval/main/m_ndcg_cut.c

질의 q에 대해 J_q는 판정 완료 문서 집합, R_q^(τ)={d∈J_q:r(q,d)≥τ}, L_q^k는 실제 상위 k개 문서 목록, S_q^k는 그 문서 ID 집합이다. k 단위는 문서 슬롯 수, τ는 관련성 기준 등급이다. 문서 ID 반복은 사전 제거하며 서로 다른 보고서 버전은 중복 증거군 판정에서 별도 처리한다.

$$
Recall^{(\tau)}@k(q)=\frac{|S_q^k\cap R_q^{(\tau)}|}{|R_q^{(\tau)}|},\quad
Precision^{(\tau)}@k(q)=\frac{|S_q^k\cap R_q^{(\tau)}|}{k}.
$$

K103 주 지표 τ=2, 완화 진단 τ=1(제안값). 분모는 현재 qrels에 존재하는 판정 관련 문서 수이지 전체 세상의 관련 문서 수가 아니다. k보다 적게 반환하면 빈 슬롯을 gain 0으로 계산한다. 관련 문서 수 0인 질의는 Recall 정의 불가(N/A); answerability 별도 계층에서 보고하고 지표 평균 제외 건수 공개.

$$
DCG@k(q)=\sum_{i=1}^k\frac{g(r(q,d_i))}{\log_2(i+1)},\qquad
nDCG@k(q)=\frac{DCG@k(q)}{IDCG@k(q)}.
$$

IDCG는 동일 시점 및 동일 qrels에서 가능한 이상 순위(관련 등급 내림차순)를 사용한다. 주 gain g(r)=r(선형, NIST 구현과 일치); 민감도 g(r)=2^r-1(상위 등급 강조)도 별도로 계산한다. 0≤Recall,nDCG≤1, 단위는 무차원 비율, 백분율 표시는 ×100. IDCG=0은 N/A. 평가기가 자동으로 0을 반환하더라도 제외/포함 계약을 먼저 고정한다.

**MIRACL 원문 식의 오류 가능성:** Zhang et al. TACL 2023, p.1118, 식 (3)의 Recall@k 표기 분모가 k이다. 그대로라면 Precision@k 정의다. p.1125 표 5의 수치와 공개 재현 명령은 trec_eval recall.100을 사용한다. NIST 소스는 분모를 res_rels.num_rel(전체 판정 관련 문서 수)로 명시한다. 따라서 K103에서는 이 코드 정의를 채택하고 원 논문 식 (3)을 복사하지 않는다. 수치 재현 문서가 논문과 일부 달라지는 문제도 §3에서 별도 기록한다. https://aclanthology.org/2023.tacl-1.63.pdf ; https://castorini.github.io/pyserini/2cr/miracl.html ; https://raw.githubusercontent.com/usnistgov/trec_eval/main/m_recall.c

미판정 U는 저장상 비관련이 아니지만 표준 점수 산출 시 gain 0으로 취급한다. 보조 지표로:

$$
Judged@k(q)=\frac{|S_q^k\cap J_q|}{k}.
$$

K103 제안: 미판정 비율 1−Judged@k와 언어별 qrels 양성 수 분포를 함께 공개한다. 미판정 다수에 대한 낮은 Recall은 진짜 낮은 검색력과 구분하기 위해 블라인드 추가 심사를 한다. 풀링의 편향 근거: https://www.nist.gov/publications/bias-and-limits-pooling-large-collections

### 2.4 중복 보고서, 번역본, 서로 다른 증거의 구분

확립: 일반 관련성 지표는 문서별 관련성을 독립적으로 더하며 내용 중복·새로운 정보량을 직접 모델링하지 않는다. Clarke et al. (2008), SIGIR, 위 원문 §4–5는 이를 보완하는 novelty/diversity 측정 프레임을 제시했다. https://cormack.uwaterloo.ca/novelty.pdf . HC4는 근접 중복 제거 후에도 남은 뉴스 재전재를 판정 중 표시했다. https://arxiv.org/abs/2201.09992

K103에는 세 가지 식별자가 필요하다(제안).

| 식별자 | 같은 그룹으로 볼 것 | 다른 그룹으로 유지할 것 |
|---|---|---|
| doc_id@rev | 동일 버전의 문서 | 변경된 내용을 가진 새 버전 |
| duplicate_group | 동일 내용의 복사·번역·의미 보존 재서술 | 새로운 조건·수치·근거·반론이 추가된 부분 |
| evidence_source_group | 동일 실험/데이터셋/원 논문에서 나온 동일 근거 단위 | 독립 실험·다른 데이터, 또는 원출처가 달라도 입증되지 않은 동일 데이터 의존성은 별도 검토 |

문서 수준의 중복과 근거 수준의 의존성은 다르다. 한 보고서에 서로 다른 두 논문의 근거가 있으면 근거 관계는 다대다로 저장한다. 텍스트 hash는 정확 중복 후보 탐지, 정규화·유사도는 근접 중복 후보 생성에만 쓰고, 최종 그룹은 원출처·실험 ID·판정 구간·번역 관계를 사람이 확인한다. 보편적인 중복 임계값 및 그룹 자동화 정확도는 not found.

중복을 처리하는 지표를 명시적으로 정의한다(아래는 K103 제안, 표준 nDCG와 별도 이름 사용). 여기서 h(d)는 내용 중복 그룹, G_q^τ는 적어도 한 관련 문서가 있는 그룹 집합이다.

$$
GroupRecall^{(\tau)}@k=\frac{|\{h(d):d\in S_q^k,\ r(q,d)\ge\tau\}|}{|G_q^\tau|}.
$$

$$
a_i=\mathbf{1}\{h(d_i)\notin\{h(d_j):j<i\}\},\qquad
GroupDCG@k=\sum_{i=1}^k\frac{a_i g(r(q,d_i))}{\log_2(i+1)}.
$$

$$
GroupnDCG@k=\frac{GroupDCG@k}{GroupIDCG@k}.
$$

GroupIDCG는 그룹별 최대 판정 gain을 내림차순으로 이상 배치한다. 원래 k 슬롯을 그대로 사용하며 중복 후순위 gain=0(첫 표시본이 저품질이면 나중 복제본은 gain을 회복하지 못하게 하는 보수적 정의). 별도의 후보군 dedup 후 재랭킹 성능은 사용자에게 실제로 제공하는 목록을 기준으로 계산한다. 고정 슬롯 결과와 중복 제거 후 k개를 다시 채운 결과를 혼합하지 않는다.

이 지표는 내용 그룹에 대한 것이다. 독립 근거군의 회수율은 문서마다 검증된 e의 집합 E(d)를 이용한다. H_q는 질의의 필수 독립 근거군 집합, h_e(e)는 근거 원천 그룹, E_A^k(q)는 상위 k 문서에서 시스템이 실제로 제공한 근거 구간 집합이다.

$$
EvidenceGroupRecall@k(q)=\frac{|H_q\cap\{h_e(e):e\in E_A^k(q),\ e\text{ is judged relevant for }q\}|}{|H_q|}.
$$

문서가 관련 있더라도 해당 근거 링크/구간을 검색 결과에서 제공하지 않았다면 이 지표에서 자동 가산하지 않는다. 분모는 독립적으로 판정한 필수 근거군 수; 0이면 N/A.

### 2.5 하위 요구별 새 정보 평가: α-nDCG

Clarke et al. (2008), SIGIR, Eq. (7), §5.2에서 도입한 방식(확립된 지표): https://doi.org/10.1145/1390334.1390446 ; https://cormack.uwaterloo.ca/novelty.pdf

질의의 하위 요구 u=1,...,m (예: 과거 용어, 조건, 실측, 반례, 판정 상태), J(d_i,u)∈{0,1}은 해당 문서가 하위 요구를 충족한다는 독립 판정이고, n_{u,i-1}=Σ_{j<i}J(d_j,u)는 앞선 문서에서 해당 요구를 충족한 횟수이다. α∈[0,1]은 반복 정보의 가치 할인 계수이다.

$$
Gain_\alpha(i)=\sum_{u=1}^m J(d_i,u)(1-\alpha)^{n_{u,i-1}},
$$

$$
\alpha DCG@k=\sum_{i=1}^k \frac{Gain_\alpha(i)}{\log_2(i+1)},\qquad
\alpha nDCG@k=\frac{\alpha DCG@k}{\alpha IDCG@k}.
$$

0^0=1로 첫 충족을 계산한다. α=0이면 반복 할인 없음, α=1이면 처음 충족 이후 동일 하위 요구에 가산하지 않음. 원 논문은 이상 순서 계산의 어려움과 탐욕 근사를 논한다. 탐욕 기준을 이용하면 구현 및 예외 처리까지 동결해야 한다. K103 소규모 풀은 가능한 경우 정확 ideal을 계산하고, 큰 풀은 표준 구현의 greedy ideal을 명시한다. 제안: α=0.5를 보조 기본값으로 하고 0, 1 민감도를 기록한다. 최적 α의 사내 추정치는 not found. 동일 하위 요구를 충족하는 독립 실험도 중요한 질문에서는 α-nDCG만으로 평가하지 말고 EvidenceGroupRecall을 병기한다.

### 2.6 주장–근거 품질 및 미해결 상태

근거 구간까지 함께 평가하는 FEVER/SciFact 방법에 근거한 K103 제안. https://fever.ai/dataset/fever.html ; https://aclanthology.org/2020.emnlp-main.609/

주장 c의 gold 근거 세트 목록을 S_c={S_c1,...,S_cn}로 두며, 각 S_cj는 그 자체로 충분한 독립 판정 근거들의 AND 집합이다. 목록 내 여러 세트는 OR 관계다. P_c^k는 검색기가 제시한 상위 k개 구간의 집합이다.

$$
CompleteEvidence@k(c)=\mathbf{1}\{\exists S_{cj}\in S_c:S_{cj}\subseteq P_c^k\}.
$$

$$
JointSuccess@k(c)=CompleteEvidence@k(c)\cdot\mathbf{1}\{\hat y_c=y_c\}.
$$

여기서 y_c는 시점 고정 주장 상태 또는 해당 검증과제에서 사전 정의한 결론 라벨이다. y(c,e)와 구분한다. 부분 관련 근거만 제공하거나 원출처 없는 주장 반복으로는 충분성 판정 통과 불가. 필요한 지지와 반박 양측이 존재하는 미해결 주장에서는 양쪽을 세트에 포함한다. 근거 불충분/답 없음 계층은 빈 gold 집합을 완전 회수로 자동 가산하지 않고 별도로 평가한다.

추가로 증거가 실제 지지하지 않는 단정에 대해:

$$
UnsupportedAssertionRate=\frac{\#\text{단정했으나 충분한 근거 없는 판정 사건}}{\#\text{단정한 판정 사건}}.
$$

유효 후보가 없다는 판단과 미판정은 구분하고, 사람이 충분히 판정하지 않은 질문은 U로 둔다. 답 없음 금표준을 만들기 어려운 대규모 개방 컬렉션에서 absence를 증명할 수 없는 문제는 MIRACL의 제외 질의 논의와 관련된다. https://aclanthology.org/2023.tacl-1.63.pdf . K103의 조건부/미해결 주장 검색·판정 통과율은 not found.

### 2.7 주제군 누출 방지 및 시간 분할

확립된 일반 원리: 관측치가 공간·시간·계층 등으로 의존하는 경우 단순 랜덤 분할은 일반화 오차를 과소평가할 수 있다. Roberts, Bahn, Ciuti, Boyce, Elith, Guillera-Arroita, Hauenstein, Lahoz-Monfort, Schröder, Thuiller, Warton, Wintle, Hartig & Dormann (2017), Ecography 40, 913–929. https://doi.org/10.1111/ecog.02881 . 이 연구는 생태학 자료 중심이며 K103의 누출 크기를 직접 측정하지 않았다.

IR 관련 근거: MIRACL Test-B는 새 질의를 수집해 당시 미공개 test로 설계하였다. https://aclanthology.org/2023.tacl-1.63.pdf . HC4는 Train/Eval을 명시적으로 나누고, 날짜 직전의 문서 맥락을 별도 작성했다. https://arxiv.org/abs/2201.09992 . 공개 테스트라는 이유만으로 이후의 모델 사전학습 오염 가능성이 없다고 보장할 수 없다.

K103 제안: 질의의 동의어·번역·재작성, 같은 연구 질문에서 파생한 후속 질문, 같은 결정의 버전 계보, 평가 대상 결과에서 파생한 템플릿 및 의미상 가까운 실험의 관계를 먼저 그래프로 묶는다. 이 관계의 연결 성분을 기본 split family로 검토한다. 거대 연결 성분이 발생하면 독립 검증 목표에 맞게 사람이 경계를 검토하고 공유하는 결정·결과가 분할을 가로지르지 않도록 한다.

$$
F_{train}\cap F_{dev}=F_{train}\cap F_{test}=F_{dev}\cap F_{test}=\varnothing.
$$

동일 family에 속한 모든 언어 질의와 라벨을 같은 split에 배치한다. 인덱스에 실제로 검색할 대상 문서를 넣는 것은 정상적인 IR 평가이며, 테스트 qrels/질의 템플릿·미래의 파생 결정·튜닝용 정답을 학습에 노출하는 것과 구별한다. 별도 out-of-domain 평가에서는 완전히 새로운 주제/결정 자료를 인덱싱 후 제로샷 검색하되 해당 qrels는 숨긴다.

시간 시험은 t_cut 시점까지의 모델·별칭·그래프만 사용하여 미래에 작성된 질의 중 질의 시점에 합법적으로 입수된 문서만 검색하는 별도 패널로 둔다. 단순 랜덤 분할 결과는 누출 진단용으로 비교할 수 있으나 합격 판정에는 사용하지 않는다. split 간 family, canonical qid, 정답에서 유도한 문장 hash 및 판단 자료의 교차를 점검한다.

## 3. (c) 공개 수치·조건·외삽 한계

### 3.1 MIRACL: 한국어와 영어의 실제 판정량

Zhang et al. (2023), TACL, 표 2. https://aclanthology.org/2023.tacl-1.63.pdf ; 배포 통계 https://project-miracl.github.io/

| 언어 | Train 질의/판정 | Dev 질의/판정 | Test-A 질의/판정 | Test-B 질의/판정 | corpus passage 수 |
|---|---:|---:|---:|---:|---:|
| 한국어 | 868/12,767 | 213/3,057 | 263/3,855 | 1,417/14,161 | 1,486,752 |
| 영어 | 2,863/29,416 | 799/8,350 | 734/5,617 | 1,790/18,241 | 32,893,221 |

판정은 양성과 음성을 합한 query–passage label 수다. Dev의 판정 밀도는 한국어 3,057/213≈14.35, 영어 8,350/799≈10.45 판정/질의(표 수치에서 계산). 관련 문서 수/질의와 동일하지 않다. 모든 언어에서 원어민 판정; 18개 언어 약 78,000개 질의 및 726,000개 이상 판정이라는 저자 설명은 전체 컬렉션 규모다. 공개 split/최종 버전의 실제 사용 가능 범위는 배포처에서 확인해야 한다. §5의 실험에서는 dev qrels를 예제로 사용한다. https://aclanthology.org/2023.tacl-1.63/ ; https://github.com/project-miracl/miracl

### 3.2 MIRACL 실제 점수: 동일 dev 판정집에서 BM25, mDPR, hybrid 비교

아래 값은 TACL 최종 논문 표 5의 원 보고값이다(확립: 그 실험의 관측값). 출처: https://aclanthology.org/2023.tacl-1.63.pdf (p.1125). nDCG@10, Recall@100은 무차원 점수이다.

| 질의/문서 언어(동일) | BM25 nDCG@10 | mDPR nDCG@10 | Hybrid nDCG@10 | BM25 Recall@100 | mDPR Recall@100 | Hybrid Recall@100 |
|---|---:|---:|---:|---:|---:|---:|
| 한국어 | 0.419 | 0.419 | 0.609 | 0.783 | 0.737 | 0.900 |
| 영어 | 0.351 | 0.394 | 0.549 | 0.819 | 0.768 | 0.882 |
| 18개 언어 평균(논문 Avg) | 0.385 | 0.418 | 0.566 | 0.772 | 0.790 | 0.880 |

표 5에서 직접 산출한 18개 언어 최소–최대 범위(동일 연구 조건, 신뢰구간 아님):

| 지표 | BM25 | mDPR | Hybrid |
|---|---:|---:|---:|
| nDCG@10 | 0.180–0.551 | 0.272–0.512 | 0.374–0.673 |
| Recall@100 | 0.560–0.909 | 0.573–0.944 | 0.715–0.965 |

Hybrid는 각 점수를 [0,1] 정규화 후 BM25와 mDPR을 0.5:0.5로 합친 논문 설정이다. 한국어 nDCG 변화 0.609−0.419=0.190, Recall 변화 0.900−0.783=0.117. 영어는 각각 0.198, 0.063. 점수 ×100 시 각각 19.0, 11.7, 19.8, 6.3 percentage points이다. 인도네시아어 hybrid nDCG 0.443은 BM25 0.449보다 작고, Recall 0.768도 BM25 0.904보다 작다. 따라서 hybrid의 일률적인 우월성은 성립하지 않는다. 출처와 계산 기준: https://aclanthology.org/2023.tacl-1.63.pdf

**재현 시 주의:** 공개 Pyserini 재현 페이지에는 한국어 BM25 Recall@100 0.858 및 hybrid 0.903으로 원 논문 0.783/0.900과 다른 값이 실려 있다. 두 표를 혼용하지 않는다. 차이의 정확한 원인(판정집 버전/토크나이저/인덱스/실행 변경 중 무엇인지는) not found. 재현 시 데이터·코드·인덱스 버전을 고정하고 편차를 기록한다. https://castorini.github.io/pyserini/2cr/miracl.html

MIRACL의 원어민 판정은 다국어 평가의 좋은 출발점이지만 한국어 질의가 영어 보고서를 찾는 능력을 직접 측정하지 않는다. 이 수치는 Wikipedia passage, 이진 관련성, 해당 dev 질의 및 검색 방식에 대한 결과이다. 한·영 혼합 기술보고서에서 예상할 효과 크기와 nDCG/Recall 합격 목표, 언어별 paired CI는 not found. https://aclanthology.org/2023.tacl-1.63/

### 3.3 HC4: 교차언어에서 실제로 여러 문서 및 여러 언어를 판정

Lawrie, Mayfield, Oard & Yang (2022), ECIR, HC4: A New Suite of Test Collections for Ad Hoc CLIR, 표 1–2 및 §4. https://arxiv.org/abs/2201.09992 ; https://github.com/hltcoe/HC4

| 대상 언어 | 문서 수 | Train/Eval topic 수 | Eval 판정 문서쌍 | Eval 부분 관련 | Eval 매우 관련 |
|---|---:|---:|---:|---:|---:|
| 중국어 | 646,305 | 10/50 | 2,751 | 192 | 282 |
| 페르시아어 | 486,486 | 10/50 | 2,522 | 215 | 206 |
| 러시아어 | 4,721,064 | 4/50 | 2,970 | 411 | 262 |

Eval qrels 판정쌍/질의 평균은 각각 55.02, 50.44, 59.40; 양성(두 관련 등급) 평균은 9.48, 8.42, 13.46(표 1 산술). 이는 뉴스 문서, 해당 active-learning 판정 풀에 관한 수치다. 논문 §4에는 질의당 판정 28–112개가 보고되며, 세 언어 모두에서 판정된 Eval topic은 4개이다. 언어 간 겹치는 topic은 통계 독립 관측치로 합산하지 않는다. https://arxiv.org/abs/2201.09992

HC4는 해당 문서들을 주제별로 검색/선택한 뒤 관련성을 사람이 판정한다. 다수의 문서 판정이 있다는 것과 모든 문서쌍에 독립 복수 평가자 원판정이 있다는 것은 다르다. 이 논문은 품질 확인을 위해 일부 주제를 복수 평가자가 재판정하였다. 전체 pair에 대해 독립 2인 raw labels가 배포되는지는 not found. https://arxiv.org/abs/2201.09992

### 3.4 판정자 일치도와 노동량(직접 관측)

| 연구 | 수치 및 분모 | 조건 및 한계 |
|---|---|---|
| MIRACL, TACL 2023 §5.3 | 원판정/검토자 중복 표본에서 평균 일치율 80% 초과 | 무작위 일부 query–passage의 이진 라벨 비교; 전체 쌍 독립 이중 판정 아님 |
| HC4, ECIR 2022 표 8 | 공동 판정 intersection: 중국어 5 topic raw agreement 0.85/ Fleiss κ 0.69; 페르시아어 4 topic 0.73/0.40; 러시아어 3 topic 0.69/0.33 | 이진화 및 모든 평가자가 공통 판정한 문서; 작은 topic 수 |
| HC4, ECIR 2022 표 8 | 판정 union: 중국어 0.84/κ 0.62, 페르시아어 0.69/0.35, 러시아어 0.69/0.33 | union에서 미판정 문서를 비관련으로 취급하므로 intersection과 구별 |
| HC4, ECIR 2022 표 3 | 관련 문서 판정 시간 중앙값 0.79–1.35분/문서; 비관련 0.69–0.80분/문서 | 중국·페르시아·러시아어 뉴스 문서; 상위 5% 시간값은 중앙값 대체, 재판정 등 포함 |
| FEVER, NAACL-HLT 2018 | Fleiss κ=0.6841 | 영문 Wikipedia 주장 상태 판정; 관련성 등급과 동일한 문제 아님 |

각 행 원출처: MIRACL https://aclanthology.org/2023.tacl-1.63.pdf ; HC4 https://arxiv.org/abs/2201.09992 ; FEVER 저자 자료 https://www.amazon.science/code-and-datasets/fever-fact-extraction-and-verification .

위 값은 보편 합격선이 아니다. 기술보고서 원문 확인은 데이터·수식·조건·출처를 확인해야 하므로 HC4의 분/문서를 그대로 인력 산정에 사용하지 않는다. K103 평가자 작업시간, κ 및 언어별 일치도 범위는 not found.

### 3.5 자동판정 및 모델 비교에 관한 논쟁

Voorhees의 사람 판정 안정성 연구는 해당 TREC에서 시스템 비교가 견고했다는 관찰이지 자동 라벨 대체의 보증이 아니다. https://doi.org/10.1016/S0306-4573(00)00010-8

Thomas et al. (2025), SIGIR, System Comparison Using Automated Generation of Relevance Judgements in Multiple Languages, 표 1: NeuCLIR 2022 이진 qrels와 GPT-4o 평가의 중앙 κ는 topic 언어별 0.51–0.55, prompt 언어별 0.55–0.60, 문서 언어별 0.50–0.58. 모델·프롬프트·데이터 설정에 한정된 비교로, 사람 판정을 전부 대체할 충분성이나 K103 한국어에서의 일치도를 입증하지 않는다. https://www.microsoft.com/en-us/research/wp-content/uploads/2025/04/CAMERA_READY_SIGIR25_Short___Thomas_et_al____Generate_qrels_for_CLIR_eval.pdf

따라서 자동 판정은 후보 분류/검토 보조로 한정하고 최종 평가 qrels 및 claim-evidence는 독립 사람 판정을 권고한다(제안). BGE-M3 등 다국어 임베딩은 후보 시스템으로 유용하지만, 한·영 조건부 기술 지식에 대한 우월성은 not found. Chen, Xiao, Zhang, Luo, Lian & Liu (2024), Findings of ACL, 2318–2335. https://aclanthology.org/2024.findings-acl.137/

## 4. (d) 공개 검증 자료 — 접근 조건, 실제 판정 범위와 결함

공개 데이터라는 말은 다운로드 가능, 연구 신청 가능, 공개 검증용 라벨 제공 여부, 상업 이용 가능 여부가 서로 다르다. 아래 표의 원 배포 약관을 확인해야 한다. 특히 여러 관련성 판정(q–d 여러 쌍)과 동일 쌍 복수 평가자 raw label 여부를 혼동하지 않는다.

| 컬렉션 / 논문 | 질의·문서 언어와 판정 구조 | 접근/권리 | K103 활용 및 한계 | 원출처 URL |
|---|---|---|---|---|
| MIRACL — Zhang et al., TACL 2023 | ko/en 포함 18 언어, 언어별 monolingual, Wikipedia passage, 사람 이진 다중 qrels | topics/qrels와 corpus 배포 카드 Apache-2.0 표기; 원 Wikipedia 콘텐츠 조건도 확인; dev 라벨 공개, 대회 test 라벨의 현재 완전 공개 여부 not found | 한국어/영어 검색기를 따로 점검; 혼합 검색 및 동일 intent 언어 짝 비교 불가; 검토자 독립 원판정 전체 공개 not found | https://aclanthology.org/2023.tacl-1.63/ ; https://huggingface.co/datasets/miracl/miracl ; https://huggingface.co/datasets/miracl/miracl-corpus ; https://github.com/project-miracl/miracl |
| NTCIR-4 CLIR — NII, 2004 | 중국어·일본어·한국어·영어, 60 topic, 1998–1999 뉴스, 다중 문서·4등급; CJKE/CJE 혼합 | task data는 다운로드, 문서 자료는 신청 및 이용 동의, 연구목적 제한; NII 제공 자료는 무료 | ko/en 실제 비교에 적합, 뉴스라는 도메인·시대 차이; 한·영만으로 줄이면 원 공식 CJKE 결과와 다름 | https://research.nii.ac.jp/ntcir/permission/ntcir-4/perm-en-CLIR.html |
| NTCIR-5 CLIR — Kishida, K.-H. Chen, Lee, Kuriyama, Kando, H.-H. Chen & Myaeng, NTCIR-5 2005 | CJKE 50 topic, 2000–2001 뉴스, SLIR/BLIR/MLIR; qrels dummy S,A,B,C와 판단 사유 일부 | task data 공개 다운로드, 문서 데이터 신청 및 agreement, 연구목적 한정, 저작권 유지 | 한·영 질의와 다국어 관련성; 영어→한국어 공식 BLIR 행이 별도로 없는 등 제공 조합 확인; 모든 원평가자 독립 라벨은 not found | https://research.nii.ac.jp/ntcir/permission/ntcir-5/perm-en-CLIR.html ; https://research.nii.ac.jp/ntcir/workshop/OnlineProceedings5/data/CLIR/NTCIR5-OV-CLIR-KishidaK.pdf |
| HC4 — Lawrie et al., ECIR 2022 | 영어 및 대상 언어 topic, 중국/페르시아/러시아 뉴스, 다수 문서의 3등급, 일부 주제 다국어 판정 | repo에서 qrels/수집 자원, Common Crawl 재구성 스크립트 및 해시 검증; 모든 원문 재배포에 대한 일괄 허용 라이선스 not found | 교차언어 평가, 중복·시점 고려; ko 없음; 재수집 누락·풀 편향 주의 | https://arxiv.org/abs/2201.09992 ; https://github.com/hltcoe/HC4 ; https://ir-datasets.com/hc4.html |
| TREC NeuCLIR 2022–2024 — NIST/트랙 | 영어 질의→중/페/러 CLIR, 2023/24 혼합 MLIR, 중국어 기술문서; graded qrels와 topic, run 자료 | NIST 데이터 페이지에 corpus, 기계번역, topic, qrels 링크; 별도 원문 저작권/재배포 허용 범위는 not found | 여러 언어를 동일 풀에 놓고 비교, 기술 초록 과제 참고; ko 없음; 뉴스·초록이지 내부 결정 그래프 아님 | https://trec.nist.gov/data/neuclir2022.html ; https://trec.nist.gov/data/neuclir2023.html ; https://trec.nist.gov/data/neuclir2024.html ; https://neuclir.github.io/2023 |
| NeuCLIRBench — Lawrie, Mayfield, Yang, Yates, MacAvaney, Pradeep, Miller, McNamee & Soldani, 2025 arXiv 공개본 | 2022–24 topic 결합, 250,128 judgments, 단일/교차 약 150 topic 및 MLIR 100 topic, 1천만 문서 | 논문 공개, 데이터 및 융합 기준 run 안내; 세부 재배포 라이선스 not found | 현대 신경검색 강한 baseline/reranker 비교; 한국어 없음; arXiv 본문 기준, 최종 출판 venue는 이번 확인에서 not found | https://arxiv.org/abs/2511.14758 |
| CLIRMatrix — Sun & Duh, EMNLP 2020, 4160–4170 | BI-139, MULTI-8, Wikipedia 자동 추출, 19,182 방향 언어쌍, 약 4,900만 질의·340억 triplet | 논문 공개, 논문에서 공개 데이터 접근 안내; 현재 전량 다운로드/라이선스 확인 not found | 다국어 자동 라벨을 사용한 부하/전이 실험 후보; 독립 사람 판정이 아니므로 금표준 대체 금지 | https://aclanthology.org/2020.emnlp-main.340/ |
| Mr. TyDi — Zhang, Ma, Shi & Lin, MRL workshop 2021 | 11개 언어 단일언어 검색, QA 기반의 passage 정답 | 논문 공개; 데이터 저장소 라이선스 이번 확인 not found | MIRACL 이전 비교용; 복수 관련 문서 판정이 풍부한 금표준으로 대체하지 않음 | https://aclanthology.org/2021.mrl-1.12/ |
| XOR-TyDi — Asai et al., 2021 | 7개 언어 정보 요구 및 교차언어 open-retrieval QA, 영어 답 포함 구간 평가 | CC BY-SA 4.0, train/dev 및 question-only test 배포 | ko→en QA 회수 보조; 문서 전체 graded qrels/독립 복수 근거군과 다름 | https://nlp.cs.washington.edu/xorqa/ |
| SciFact — Wadden et al., EMNLP 2020 | 영문 과학 주장 약 1,400개, evidence abstract와 rationale 및 지지/반박 | 저자 repo: claims/evidence CC BY 4.0, abstracts ODC-By 1.0, code Apache-2.0; test gold 비공개; HF 카드의 CC BY-NC 2.0 표기와 충돌하므로 원 배포 조건 재확인 | claim–evidence 정답 구조 검증; ko 및 결정 시간 그래프 없음; 실제 라이브러리 정확도 추정 불가 | https://aclanthology.org/2020.emnlp-main.609/ ; https://github.com/allenai/scifact ; https://github.com/allenai/scifact/blob/master/LICENSE.md ; https://huggingface.co/datasets/allenai/scifact |
| FEVER — Thorne et al., NAACL-HLT 2018 | 영문 185,445 주장, supported/refuted/not enough info, 필요한 sentence evidence | 공식 사이트 train/dev 공개, blind test 질문/라이선스 링크; 라이선스 세부 유형 이번 확인 not found | 충분 근거와 판단 정확도 분리; Wikipedia 변형 주장, 한·영 기술 근거와 차이 | https://fever.ai/dataset/fever.html |
| X-Fact — Gupta & Srikumar, ACL-IJCNLP 2021, 675–682 | 25 언어 자연 발생 주장, 전문가 fact-check veracity 라벨; 검색엔진 수집 증거 사용 | 논문 공개, 공개 데이터라고 보고; 원문 라이선스 확인 not found | 다국어 주장 판정 연구; 모든 evidence pair의 독립 수동 지지/반박 판정으로 간주 불가 | https://aclanthology.org/2021.acl-short.86/ |

NTCIR의 데이터 이용 확인: https://research.nii.ac.jp/ntcir/permission/perm-en-DocumentData.html ; task data 안내 https://www.nii.ac.jp/dsc/idr/en/ntcir/ntcir-taskdata.html . NTCIR-4와 -5의 raw 4등급이 qrels의 dummy 필드에 있다. Rigid/Relaxed 파일에 동일한 판정이 반복되는 것을 두 평가자가 독립 판정한 것으로 오인하지 말 것. https://research.nii.ac.jp/ntcir/permission/ntcir-5/perm-en-CLIR.html

2023 NeuCLIR의 qrels는 0,1,3(2 없음) 값을 사용하도록 명시했다. 이를 임의로 0,1,2로 변환한 nDCG를 공식 점수처럼 비교하면 안 된다. https://neuclir.github.io/2023 . 2024의 news/technical/report pilot은 자료가 서로 다르다. https://trec.nist.gov/data/neuclir2024.html

### 4.1 우선순위 및 접근성 판정

- 먼저 MIRACL ko/en dev: 공개 문서별 판정으로 평가 코드와 언어별 파이프라인 확인.
- NTCIR-4 또는 -5: 실제 한·영 교차언어/혼합 비교에 가장 직접적인 방법 검증 자료. 문서 이용 권한이 확보되지 않으면 full retrieval을 실행했다고 쓰지 않고, qrels 및 공개 run만으로 가능한 평가기 검증에 한정. 실제 다운로드·허가 여부: not found.
- HC4/NeuCLIR: 한국어 없는 교차언어 실험을 통해 여러 관련 문서, graded qrels, 다국어 풀 운영 방식을 시험. NTCIR 이후 시대의 신경 검색 전이성 점검.
- SciFact/FEVER: 주장–근거 pair 데이터 구조와 충분 근거 판정 테스트. 한국어와 시뮬레이션 조건은 자체 평가집에서 추가.
- CLIRMatrix 및 QA 데이터: 보조 스트레스 테스트; 사람 qrels 대체 금지.

한·영 동일 주제 질의 + 복수 사람이 각각 판정한 동일 문서쌍 raw label + 독립 실험 계보 + versioned simulation decision graph + 접근이 무제한인 공개 컬렉션: not found. 위의 자원들을 합쳐도 해당 결손을 자동 충족하지 않는다.

## 5. (e) 재현 가능한 비교 실험 및 판정 계약

### 5.1 비교 팔과 검색 조건

문헌 근거: Robertson & Zaragoza (2009), Foundations and Trends in Information Retrieval, The Probabilistic Relevance Framework: BM25 and Beyond, https://doi.org/10.1561/1500000019 ; Cormack, Clarke & Büttcher (2009), SIGIR, Reciprocal Rank Fusion, https://doi.org/10.1145/1571941.1572114 ; Zhang et al. (2023) https://aclanthology.org/2023.tacl-1.63/ ; Chen et al. (2024) https://aclanthology.org/2024.findings-acl.137/

다음 설정값은 K103 실험 제안이며 공개 연구의 최적값으로 주장하지 않는다.

| 팔 | 정책 | 목적 |
|---|---|---|
| B0 | 현재 운영 검색기(설정·버전 고정); 재현 참조가 필요하면 원문 BM25 | 현재 상태 대비 효과 |
| B1 | 언어별 BM25 + 고정 한↔영 번역 질의 + RRF | 교차언어 어휘 기준 |
| D | 고정 공개 다국어 임베딩(BGE-M3 dense 예) cosine 검색 | 의미 기반 교차언어 기준 |
| H | B1과 D를 RRF로 융합, 그래프·버전/용어 필터 미사용 | hybrid 효과 |
| H+ | H에 동결된 과거 용어 별칭 및 해당 시점 그래프 후보 연결, 증거 중복 억제 | 평가 대상 시스템 |
| H-ablation | H+에서 별칭/그래프/중복 제어를 각각 한 가지 제거 | 개선 원인과 실패 모드 분리 |

모든 팔은 동일 스냅샷과 접근 권한, 동일 최종 k, 동일 쿼리 입력, 동일 qrels로 비교한다. 기존 검색기가 없거나 구현이 알려지지 않은 경우 B0=원문 BM25라고 사전 명시한다. B0의 실제 운영 구현과 성능은 not found.

BM25의 재현 가능한 한 형태(제안 구현, Robertson & Zaragoza 기반):

$$
s_B(q,d)=\sum_{w\in q}\log\left(1+\frac{N-df(w)+0.5}{df(w)+0.5}\right)
\frac{f(w,d)(k_1+1)}{f(w,d)+k_1(1-b+b|d|/\overline{|d|})}.
$$

N 문서 수, df(w)는 용어 w가 나타나는 문서 수, f(w,d)는 문서 내 용어 빈도, |d|는 토큰 수, 평균 문서 길이도 토큰 단위, k1>0와 b∈[0,1]은 무차원 매개변수. 고정 예 k1=1.2,b=0.75, 중복 query term은 한 번 계산하도록 명시한다(제안값). ko 형태소 분석기 및 en tokenizer의 실제 버전/stopwords는 manifest에 기록.

$$
s_D(q,d)=\frac{\mathbf v_q^\top \mathbf v_d}{\|\mathbf v_q\|_2\|\mathbf v_d\|_2}.
$$

v는 같은 동결 모델에서 계산한 임베딩 벡터(무차원); zero norm인 경우 검색 실패로 로깅. 후보 추출 깊이 100, chunk 정책 및 최대 문서 길이/overlap/문서 score aggregation을 dev에서 고정. chunk가 여러 개여도 최종 보고서 점수는 예컨대 가장 높은 chunk 점수로 집계하며 보고서 ID를 중복 반환하지 않는다.

$$
s_{RRF}(d)=\sum_{j:d\in L_j}\frac{1}{K+r_j(d)}.
$$

j는 후보 생성기, r_j(d)는 1부터 시작하는 순위, K는 양의 rank smoothing 상수(제안 기본 60), 미반환은 항 0. 점수 동률은 doc_id@rev 사전순으로 재현 가능하게 해소한다. 순위 융합은 해당 연구에서 여러 시스템 결합에 효과가 보고됐으나 K103에서의 우월성은 가설이다. https://doi.org/10.1145/1571941.1572114

그래프 후보는 snapshot G_t에 존재하는 승인된 관계 유형만 따라 확장하고, 미래 판정/정답 라벨은 읽지 않는다. 후보군 예산을 통제한 실험과 동일 latency 예산 실험을 구별해 보고한다. 그래프 경로의 사실성과 관련성 판정은 별도다.

### 5.2 공개 자료에서 실행 가능한 기준 명령

Pyserini의 공식 재현 페이지에서 확인한 명령을 한국어·영어로 적용하는 예이다. 설치 버전/인덱스 및 qrels의 hash를 먼저 기록한다. 출처: https://castorini.github.io/pyserini/2cr/miracl.html ; https://github.com/usnistgov/trec_eval

~~~bash
# MIRACL의 ko/en dev 단일언어 기준 실험(실행 예시; 이번 조사에서는 실행하지 않음)
for lang in ko en; do
  python -m pyserini.search.lucene \
    --threads 16 --batch-size 128 --language "$lang" \
    --topics "miracl-v1.0-$lang-dev" \
    --index "miracl-v1.0-$lang" \
    --output "bm25.$lang.run" --bm25 --hits 1000
  python -m pyserini.eval.trec_eval -c -q -m ndcg_cut.10 \
    "miracl-v1.0-$lang-dev" "bm25.$lang.run"
  python -m pyserini.eval.trec_eval -c -q -m recall.100 \
    "miracl-v1.0-$lang-dev" "bm25.$lang.run"
done
~~~

H/D run을 동일 topic qrels로 평가한다. 논문 표와 재현 페이지의 일부 값 차이를 확인한 상태이므로 정확히 동일한 수치가 나온다고 약속하지 않는다. 실제 공개 컬렉션 검색 재실행 및 검색기별 query-level 점수·CI는 not found.

NTCIR 사용 권한을 얻은 경우 원 qrels의 S/A/B/C를 3/2/1/0으로 매핑하고 rigid Recall은 τ=2, relaxed Recall은 τ=1로 별도 계산한다. 이 0–3 변환 nDCG는 K103 실험 정의이며 NTCIR의 기존 공식 점수라고 하지 않는다. 한·영만 포함한 pool에서 원 CJKE qrels를 문서 언어에 맞게 제한하고 분모 및 IDCG도 그 풀에서 다시 계산한다. 같은 topic의 양언어 질의를 독립 표본으로 중복 계산하지 않는다. 원 qrels 형식: https://research.nii.ac.jp/ntcir/permission/ntcir-5/perm-en-CLIR.html

### 5.3 자체 평가집과 재현 파일 규격

제안: 총 독립 주제군 100개를 초기 목표로 두고(예: train 40/dev 20/test 40, 각 주제군에서 ko/en 질의 짝 1개 이상), 조건부·측정·역사·미해결·버전·복수 보고서 유형을 층화한다. 이 수는 설계 예시이지 근거가 입증한 최소 표본 수가 아니다. 실제 통계 power는 dev에서 가족별 차이 분산과 원하는 최소 효과를 이용해 정하며, 해당 분산은 not found. 작으면 더 모으거나 불확실 판정을 한다. 주제군 편중 여부 확인.

| 논리적 파일 | 핵심 열 |
|---|---|
| corpus.jsonl | doc_id, rev, hash, lang, source_url, time, duplicate_group, ACL, source provenance |
| queries.jsonl | qid, family_id, lang, text, intent_id, t, snapshot_id, split, type |
| qrels.raw.tsv | qid, doc_id@rev, assessor_id, grade/U, rationale, assessed_at |
| qrels.final.tsv | qid, 0, doc_id@rev, grade; U 및 판정 사유는 sidecar |
| evidence.raw.jsonl | claim_id, evidence_id@version, assessor_id, stance, source_url, locator, condition, unit, rationale |
| evidence.final.jsonl | adjudicated stance, gold sufficient sets, source_group, availability |
| split_manifest.json | family 단위 train/dev/test, seed, cutoff, hashes |
| run.A.tsv | qid, Q0, doc_id@rev, rank, score, run_tag |
| per_query_metrics.tsv | qid, family_id, lang, arm, k, τ, metric, value, denominator, Judged@k |
| paired_ci.json | 각 언어 표본/가족 수, 평균, 짝차이, CI, seed, bootstrap 방법, undefined/coverage |

TREC run/qrels의 형태 참고: https://neuclir.github.io/2023 ; 출처 메타데이터 참고 https://www.w3.org/TR/prov-o/ . 위 파일명은 구현 계획이다. 이 보고서 커밋에서 이 파일들을 생성하지 않는다.

### 5.4 언어별 평균, 짝차이 및 신뢰구간

IR 분야의 실제 비교 근거: Smucker, Allan & Carterette (2007), CIKM, 623–632, TREC 3 및 5–8의 MAP 비교에서 paired t, bootstrap, randomization 결과가 대체로 유사했다고 보고했다. https://doi.org/10.1145/1321440.1321528 ; 저자 공개 원문 https://maroo.cs.umass.edu/getpdf.php?id=744 . 이것은 MAP 실험에 대한 경험적 결과이며 K103의 모든 지표나 군집 CI에 대한 직접 검증은 아니다. 군집 분할 근거: https://doi.org/10.1111/ecog.02881

언어 ℓ∈{ko,en}별 질의 집합 Q_ℓ 및 해당 유효 질의 수 n_ℓ, 지표 m_A(q)∈[0,1]에 대해 일반 query macro mean:

$$
\overline m_{A,\ell}=\frac{1}{n_\ell}\sum_{q\in Q_\ell} m_A(q).
$$

family가 여러 패러프레이즈를 포함하면 기본 통계량은 먼저 가족 내 평균을 구한 후 가족별 동일 가중치를 부여한다.

$$
x_{A,f,\ell}=\frac{1}{n_{f,\ell}}\sum_{q\in Q_{f,\ell}}m_A(q),\qquad
\Delta_{f,\ell}=x_{H+,f,\ell}-x_{B0,f,\ell},
$$

$$
\widehat{\Delta}_\ell=\frac{1}{F_\ell}\sum_{f=1}^{F_\ell}\Delta_{f,\ell}.
$$

F_ℓ는 유효한 양 시스템 결과가 있는 test 주제군 수, n_f,ℓ는 그 주제군의 해당 언어 유효 질의 수. 양 팔에 동일 분모·qrels를 사용한다. 언어 균형 요약은 두 언어 평균의 1/2 합이며 두 언어 개별 결과가 기본이다.

제안 bootstrap 계약: family ID를 복원 추출하여 각 반복 b에서 F개 군집을 뽑고 그 안의 모든 언어/패러프레이즈 및 두 팔 결과를 함께 복원한다. B=10,000, seed=103, percentile 95% CI를 초기 계획으로 채택한다.

$$
\Delta^{*(b)}_\ell=\frac{1}{F}\sum_{j=1}^F\Delta_{f_j^*,\ell},\qquad
CI_{95,\ell}=[Q_{0.025}(\Delta_\ell^*),Q_{0.975}(\Delta_\ell^*)].
$$

여기서 F는 공통 ko/en 짝이 모두 유효한 가족 패널의 수; 한 언어만 유효한 가족은 언어 단독 분석에 별도 표시하고 언어 차이에는 쓰지 않는다. 같은 family bootstrap index로 언어차(Δ_ko−Δ_en) CI도 계산한다. 지표 단위는 점수, percentage points로 바꾸려면 차이×100. k별/언어별/유형별 다중 비교에서 주 지표와 보조 지표를 사전 구분한다. 동시 4개 주 판단을 채택할 경우 가족오류율 제어를 위해 Bonferroni 98.75% 개별 CI 또는 사전 등록한 공동 bootstrap 방식 등으로 보완하고, 95% CI는 기술 보고에 남긴다. 이 선택의 실제 적합성, 최적 반복 수, 표본 수는 not found. 작은 F에서 bootstrap CI의 안정성은 낮을 수 있어 짝 무작위화 민감도 및 원시 가족 차이를 함께 공개한다.

### 5.5 완전히 재현 가능한 held-out 인공 예제 (계산 검증만)

이 절의 모든 수치/텍스트는 **인공 fixture** 및 산술 결과다. 실제 프로젝트 측정도 공개 벤치마크 실측도 아니다. 수식의 근거는 §2의 NIST trec_eval 및 Järvelin & Kekäläinen이고 group 변형은 본 보고서 정의이다. 이 예제는 순위 목록, 분모, CI 계산을 확인하기 위한 것이며 후보 시스템 B0/H+를 실제 검색한 결과가 아니다.

가상 F1: 과거 용어의 조건부 규칙을 묻는 두 질의:
- ko: '옛 명칭 규칙 R은 경계조건 X를 만족할 때만 채택됐나? 근거와 반례는?'
- en: 'Was legacy rule R adopted only under boundary condition X? Which evidence and counterexample exist?'
- A: r=3, 직접 규칙+조건, source S1; A2: r=3, A의 번역본, 동일 내용 그룹/증거 S1.
- B: r=2, 독립 검증 및 반례, S2. C: r=1, 용어 배경. X: r=0, 다른 조건.
- 미래 revision Z는 검색 시점 이후 생성, I_t에서 제외. 독립 평가자가 B를 반박으로 판정해도 질의–문서 grade=2. A의 S1과 B의 S2가 모두 있어야 조건부 결론을 검토할 수 있는 것으로 fixture 설정한다. F1 전체는 train/dev에서 제외한다.

가상 F2는 measured evidence, F3는 unresolved claim, F4는 version/decision family로 가정한다. 각각의 A/A2/B/C/X는 서로 다른 가족 내부 로컬 ID이고 등급/그룹만 같은 테스트 패턴이다. 각 가족의 관련 증거 내용 그룹은 τ=2에서 A, B 두 개다. 평가용 상위 k=3(작은 fixture 한정), linear gain, duplicate zero gain/원 순위 보존, r≥2 기준 GroupRecall 사용.

$$
GroupIDCG@3=3+\frac{2}{\log_2(3)}+\frac{1}{\log_2(4)}\approx4.76186.
$$

F1-ko B0의 [A,A2,X]는 GroupRecall=1/2=0.5, GroupnDCG=3/4.76186≈0.630006. 반면 H+ [A,B,C]는 두 지표 모두 1. 일반 문서 Recall(관련 문서 A,A2,B 세 개)은 두 방식 모두 2/3이며, 순수 문서 nDCG에서는 중복 A2가 있는 B0가 더 유리할 수 있다(이것이 그룹 지표의 필요를 보여주는 계산상 반례). 실제 효과를 입증하는 예는 아니다.

| family | ko B0 | ko H+ | en B0 | en H+ |
|---|---|---|---|---|
| F1 | A A2 X | A B C | A X B | A B C |
| F2 | X B A | A C B | A A2 B | A B X |
| F3 | A X B | A B X | C X B | B A C |
| F4 | B A C | A X B | A B C | B A C |

각 언어 4 질의/4 가족, qrels 동일 구조. 4^4=256개의 모든 순서 있는 군집 복원추출을 열거한 percentile 95% CI(선형 분위수 보간)로 계산한 결과:

| 언어 | 지표 | B0 평균 | H+ 평균 | Δ(H+−B0) | Δ 95% CI |
|---|---|---:|---:|---:|---|
| ko | GroupRecall@3 | 0.875000 | 1.000000 | +0.125000 | [0.000000, 0.375000] |
| ko | GroupnDCG@3 | 0.743126 | 0.926878 | +0.183752 | [-0.013748, 0.381251] |
| en | GroupRecall@3 | 0.875000 | 1.000000 | +0.125000 | [0.000000, 0.375000] |
| en | GroupnDCG@3 | 0.775005 | 0.934997 | +0.159992 | [-0.018131, 0.390616] |

실제 계산에 사용한 구조를 재현하는 코드(Python 3 + NumPy, 사전 지정 순위 목록; 검색 모델 실행 아님):

~~~python
import math
import itertools
import numpy as np

grades = {"A": 3, "A2": 3, "B": 2, "C": 1, "X": 0}
group = {"A": "A", "A2": "A", "B": "B", "C": "C", "X": "X"}
ranks = {
    "ko": [
        ("A A2 X", "A B C"),
        ("X B A", "A C B"),
        ("A X B", "A B X"),
        ("B A C", "A X B"),
    ],
    "en": [
        ("A X B", "A B C"),
        ("A A2 B", "A B X"),
        ("C X B", "B A C"),
        ("A B C", "B A C"),
    ],
}
ideal = 3 + 2 / math.log2(3) + 1 / math.log2(4)
def metric(s):
    seen, relevant = set(), set()
    dcg = 0.0
    for i, d in enumerate(s.split()[:3], 1):
        h = group[d]
        if grades[d] >= 2:
            relevant.add(h)
        if h in seen:
            continue
        seen.add(h)
        dcg += grades[d] / math.log2(i + 1)
    return np.array([len(relevant) / 2, dcg / ideal])

indices = np.array(list(itertools.product(range(4), repeat=4)))
for lang, rows in ranks.items():
    a = np.array([metric(a) for a, b in rows])
    b = np.array([metric(b) for a, b in rows])
    d = b - a
    bs = d[indices].mean(axis=1)
    print(lang, a.mean(0), b.mean(0), d.mean(0),
          np.quantile(bs, [0.025, 0.975], axis=0))
~~~

모든 점 추정은 개선됐지만 95% CI에 0이 포함되어 확실한 개선이라고 판정하지 않는다. 실제 held-out case의 qrels와 검색 run은 not found. 이 예의 목적은 수치 계약이 중복, 분모, 불확실성을 제대로 처리하는지 점검하는 데 있다.

### 5.6 합격·기각·보류 기준(사전 등록할 제안)

합격선은 이번 조사에서 프로젝트가 확정한 값이 없으므로 아래는 예시 정책이다. 현재 시스템 대비 비교가 우선이며 문헌의 벤치마크 수치를 목표로 복사하지 않는다.

| 주 판단 | 제안 판정 |
|---|---|
| 정확한 근거 회수 | ko/en 각각 EvidenceGroupRecall@20의 H+−B0 차이에서 하한>0 (공동 판단 보정 적용); 일반 document Recall@20도 보고 |
| 관련성·순위 | ko/en 각각 GroupnDCG@10 차이의 하한≥−δ (예시 δ=0.02 점수, 2 percentage points); 문서 nDCG@10 및 완화 τ=1 결과도 공개 |
| 다언어 차이 | 동일 질문의 ko/en 짝 차이를 공개, 한 언어 개선만으로 양 언어 개선이라고 선언하지 않음 |
| 조건/버전/출처 안전 | 미래 버전 노출·출처 위조·미해결을 확정으로 단정한 신규 사례는 조사 후 개선판 보류; 정확한 수치·판정 규칙을 원장에서 관리 |
| qrels 건전성 | 미판정 다수, 평가자 불일치, 의도 번역 불일치가 결론에 영향을 주면 판정 보류 및 양 팔 재평가 |
| 비용 | 같은 후보 예산 및 실제 latency/비용을 공개; 목표 운영 예산은 별도 사전 확정 |

다음 결과는 제안 방법의 실용적 유효성을 반박한다.

- 중복 제거 전 raw document 점수만 상승하고 독립 근거 회수는 증가하지 않거나 하락: 복제에 의한 허위 개선으로 기각/수정.
- 랜덤 질의 분할에서는 개선되나 family/time hold-out에서는 소실 또는 역전: 주제 누출 또는 도메인 전이 실패 가설을 지지. 가족별 홀드아웃 결과를 최종 판단으로 사용.
- ko 또는 en의 상한까지 0보다 작거나 허용 비열등 마진보다 작음: 해당 언어 열화의 근거. 두 언어 모두 개선 주장은 기각. CI가 기준을 가로지르면 증거 부족/보류이지 동일 효과의 증명은 아님.
- claim-evidence CompleteEvidence/JointSuccess가 좋아지지 않고 unsupported assertion이 증가하면 검색 점수만으로 배포 합격 금지.
- 사람이 재판정한 qrels, 풀 깊이, 관련성 threshold, 독립 근거 그룹 재검토에 따라 비교 순위가 쉽게 뒤집히면 평가집의 신뢰성이 부족하므로 방법 채택 보류.
- 정답 자료의 누출, 미래 revision 입력, 분모 누락이 발견되면 해당 실험 자체를 무효화하고 동일 조건에서 다시 실행.

합격 기준의 δ=0.02, k=10/20, 가족 표본 및 95% CI는 운영 설계의 선택지다. 산업 기술 보고서에서 이 수치의 합리성을 직접 검증한 연구나 K103의 승인된 판정 계약은 not found. 근거는 다단계 관련성, 중복 평가, 짝 비교 및 blocked validation 문헌을 응용한 것이다. https://doi.org/10.1145/582415.582418 ; https://cormack.uwaterloo.ca/novelty.pdf ; https://doi.org/10.1145/1321440.1321528 ; https://doi.org/10.1111/ecog.02881

## 6. 구현 판단과 증거 공백

확립된 부분: 다중 문서 관련성, graded nDCG, Recall 분모, 출처·버전 표현, 문서 중복/정보 novelty 평가, IR 짝비교와 독립 group hold-out의 일반 원리는 근거가 있다. 실제 한·영 교차언어 qrels의 존재는 NTCIR-4/5에서 확인되었고, 현대적 한국어 및 영어의 단일언어 복수 관련 판정은 MIRACL에서 확인했다. 각 원출처는 아래 최종 매핑 표 참조.

관행이나 조건부 효과: BM25, 다국어 dense 및 rank fusion을 비교하는 것은 타당한 기준 설계다. 그러나 검색 도메인, 언어, 풀의 품질에 따라 hybrid가 항상 이기는 것은 아니며, 단일언어 자료의 점수는 혼합 검색 성능이 아니다. MIRACL 원문 표와 Pyserini 재현 페이지의 한국어 점수 차이도 존재한다. https://aclanthology.org/2023.tacl-1.63.pdf ; https://castorini.github.io/pyserini/2cr/miracl.html

| 요청된 직접 근거 | 조사 결과 |
|---|---|
| 실제 라이브러리의 한·영 질의별 Recall/nDCG 및 CI | not found |
| 같은 질문의 복수 한국어·영어 기술 보고서와 버전 결정 그래프를 독립 판정한 공개 통합 자료 | not found |
| 독립 source/evidence-group 자동 묶음의 최적 유사도 임계값 | not found |
| 최신 모델 사전학습/공개 평가집 오염을 배제할 수 있는 보증 | not found |
| 주제군 누출이 K103 점수를 몇 점 부풀리는지 | not found |
| 최적 k, α, 가중치, 비열등 마진 및 표본 수 | not found |
| MIRACL 한국어 원논문·재현 페이지 점수 차이의 정확한 원인 | not found |
| NTCIR 문서 사용 허가 취득 및 실제 corpus 다운로드 | not found (이 연구에서 수행하지 않음) |
| 공개 qrels 전체의 동일 pair 독립 복수 판정자 raw label 제공 | 위 컬렉션에 대해 전면 충족 근거 not found; 일부 재판정/합의 qrels와 구별 |

연구 수행상 한계 및 결정: 공개 문헌과 배포 페이지에 의존했고 일부 논문의 공개 초록/HTML·일부 본문만 확인하였다. NTCIR-5 overview PDF는 텍스트 원문을 열었지만 페이지 이미지 확인은 캐시 오류가 발생해 NII 데이터 명세와 텍스트를 사용했다. MIRACL 표 2/5 및 Clarke의 α-nDCG 식은 PDF 페이지 이미지로도 대조하였다. 일부 데이터 라이선스가 배포처별로 다르거나 전체 corpus 권리까지 확인되지 않아 해당 항목을 not found로 표시했다. 한국어/영어 외 언어 컬렉션은 방법 검증의 보조 자료로 택했다. 본 보고서에서 지정한 임계값·실험 팔·샘플 수·그룹화 계약은 사용자 승인 전 제안이다. 실제 평가 실행 및 별도 데이터 구축 없이 이를 채택/성공으로 기록하면 안 된다.

## 7. 최종 권고 ↔ 원출처 매핑 (추적 가능성 표)

| ID | K103 권고 | 근거 수준/전이 조건 | 지원 원출처 URL |
|---|---|---|---|
| R01 | 질문–문서 multi-qrels, 단일 정답 보고서 강제 금지 | 확립/공개 다중 문서 판정, 자체 corpus 재판정 필요 | https://aclanthology.org/2023.tacl-1.63/ ; https://research.nii.ac.jp/ntcir/permission/ntcir-5/perm-en-CLIR.html ; https://arxiv.org/abs/2201.09992 |
| R02 | 0–3 관련성 및 strict/relaxed Recall 별도 | 다단계 관련성 확립; K103 등급은 제안 | https://doi.org/10.1145/582415.582418 ; https://research.nii.ac.jp/ntcir/permission/ntcir-5/perm-en-CLIR.html |
| R03 | Recall 분모 전체 판정 관련 문서 수, linear nDCG 구현 고정 | 확립/실제 평가 코드, MIRACL 식 (3) 분모 주의 | https://raw.githubusercontent.com/usnistgov/trec_eval/main/m_recall.c ; https://raw.githubusercontent.com/usnistgov/trec_eval/main/m_ndcg_cut.c ; https://aclanthology.org/2023.tacl-1.63.pdf ; https://castorini.github.io/pyserini/2cr/miracl.html |
| R04 | 문서 버전/중복 그룹/독립 증거군 분리, 원 슬롯 고정 그룹 지표 | novelty 연구 기반 제안, 실제 그룹 평가 필요 | https://cormack.uwaterloo.ca/novelty.pdf ; https://arxiv.org/abs/2201.09992 ; https://www.w3.org/TR/prov-o/ |
| R05 | α-nDCG와 독립 EvidenceGroupRecall 병기 | α-nDCG 확립; 최적 α와 증거군 확장 미검증 | https://doi.org/10.1145/1390334.1390446 ; https://cormack.uwaterloo.ca/novelty.pdf |
| R06 | 독립 두 평가자/중재, κ·혼동행렬·분모 보고 | 판정 변이 및 일치도 연구 기반 절차 제안 | https://doi.org/10.1177/001316446002000104 ; https://doi.org/10.1037/h0026256 ; https://doi.org/10.1016/S0306-4573(00)00010-8 ; https://arxiv.org/abs/2201.09992 |
| R07 | 복수 검색 방식 pooling, U와 0 분리, 추가 블라인드 심사 | pooling 편향 확립; K103 풀 깊이 미확정 | https://www.nist.gov/publications/bias-and-limits-pooling-large-collections ; https://arxiv.org/abs/2201.09992 |
| R08 | 주장–근거 구간의 지지·반박·충분성, 미해결 상태 분리 | SciFact/FEVER 확립; conditional 확장은 제안 | https://aclanthology.org/2020.emnlp-main.609/ ; https://fever.ai/dataset/fever.html ; https://github.com/allenai/scifact |
| R09 | 시점 스냅샷·버전·원출처·과거 용어 별칭을 유지 | W3C 표준 + 시점 제한 연구의 응용 | https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/skos-reference/ ; https://arxiv.org/abs/2201.09992 |
| R10 | 번역·패러프레이즈·결정 계보를 동일 family split에 배치 | 집단 분할 근거 확립; K103 누출량 not found | https://doi.org/10.1111/ecog.02881 ; https://aclanthology.org/2023.tacl-1.63.pdf |
| R11 | BM25/번역 BM25/dense/hybrid와 그래프 추가 팔 비교 | 공개 기준 설정 근거, K103 개선은 검증 대상 | https://doi.org/10.1561/1500000019 ; https://doi.org/10.1145/1571941.1572114 ; https://aclanthology.org/2024.findings-acl.137/ ; https://aclanthology.org/2023.tacl-1.63/ |
| R12 | MIRACL ko/en dev로 언어별 평가 코드 검증 | 실제 수치 및 공개 재현 명령; 교차언어 아님 | https://aclanthology.org/2023.tacl-1.63.pdf ; https://castorini.github.io/pyserini/2cr/miracl.html ; https://huggingface.co/datasets/miracl/miracl |
| R13 | NTCIR-4/5로 한·영 교차언어/혼합 검증 | 실제 CJKE 평가 자료; 연구 이용 권한 확보 필요 | https://research.nii.ac.jp/ntcir/permission/ntcir-4/perm-en-CLIR.html ; https://research.nii.ac.jp/ntcir/permission/ntcir-5/perm-en-CLIR.html |
| R14 | HC4/NeuCLIR로 현대 교차언어 graded qrels 검증 | 공개 다국어 방법 근거, 한국어 없음 | https://arxiv.org/abs/2201.09992 ; https://trec.nist.gov/data/neuclir2024.html ; https://arxiv.org/abs/2511.14758 |
| R15 | 공개 주장 자료로 pair/충분 근거 형식 검증 | 영문 중심, 원 데이터 권리 조건 확인 | https://aclanthology.org/2020.emnlp-main.609/ ; https://github.com/allenai/scifact/blob/master/LICENSE.md ; https://fever.ai/dataset/fever.html |
| R16 | 언어별 paired family bootstrap CI, 고정 분모와 샘플 수 | IR 짝 비교 및 의존 구조 근거; 군집 CI는 K103 제안 | https://doi.org/10.1145/1321440.1321528 ; https://maroo.cs.umass.edu/getpdf.php?id=744 ; https://doi.org/10.1111/ecog.02881 |
| R17 | 독립 held-out에서 기각/보류 계약; 자동 판정 단독 금지 | 공개 연구의 한계에서 도출한 제안; 자체 실험 필요 | https://www.nist.gov/publications/variations-relevance-judgments-and-measurement-retrieval-effectiveness ; https://doi.org/10.1111/ecog.02881 ; https://aclanthology.org/2020.emnlp-main.609/ ; https://www.microsoft.com/en-us/research/wp-content/uploads/2025/04/CAMERA_READY_SIGIR25_Short___Thomas_et_al____Generate_qrels_for_CLIR_eval.pdf |
