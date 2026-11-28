---
id: K103-webgpt-critic
question_id: K103
domain: knowledge-retrieval
source: webgpt-critic
title: 한 질문에 정답 문서가 여럿인 다국어 검색 평가
origin: research-loop/README.md — 질문 ID별 복수 결과와 영문 질문·한영 원문 검색
---
# K103 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# K103 반대 증거 보고서 — 한 질문에 여러 보고서가 있는 한·영 연구 검색은 어떤 조건에서 높은 평가 점수를 얻고도 실패하는가

- 조사일: 2026-11-29.
- 범위: 한·영 질의와 혼합 언어 질의, 복수 연구 보고서, 출처와 연결된 주장, 시점이 있는 시뮬레이션 결정 그래프. 외부 웹 검색과 원문·배포처 확인만 사용했으며 Deep Research는 사용하지 않았다.
- 선행 조사: master의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/K103/webgpt.md (읽은 blob SHA: 95cf057f0f0beb63d00e195d903e228240b7d2e0). 일반 정의, MIRACL, HC4, NTCIR-4/5, 기본 α-nDCG, PROV, 평가자 일치도, 그룹 bootstrap은 이미 다루었다. 이번에는 반대 증거와 조건부 무효성에 집중하며 필요한 정의만 다시 적는다.
- 근거 구분: **확립(해당 범위)** = 원문에서 관찰·정의되거나 재현된 결과; **관행** = 평가에 흔히 사용되는 절차, 보편적 효용을 뜻하지 않음; **논쟁** = 상충하는 해석 또는 일반화가 불가능한 결과; **제안** = K103에서 시험할 설계로 미승인; **not found** = 이번 조사에서 요구에 부합하는 직접 증거를 찾지 못함(부존재 증명은 아님).
- 중요한 제한: 실제 K103 corpus, 사람 판정 원장 및 동결된 검색 실행 결과를 확보해 모델을 돌리지는 않았다. 공개 컬렉션의 접근 조건을 확인했고, 별도의 인공 hold-out 순위 계산은 실제 실행했다. 실측 정책 성능, 언어별 실제 개선폭, 실제 비용 및 배포 합격 여부는 not found.

## 0. 요약 — 원래 권고가 실패하는 조건

**가장 위험한 평가 오류는 관련 문서 수를 독립적인 근거 수와 동일시하고, 미판정을 비관련으로 확정한 뒤, 누출이 있는 질의로 언어별 nDCG를 평균 내어 성공을 선언하는 것이다.** 다음 결과들은 그 위험이 단순한 상상이 아님을 보여준다.

| 반대 증거 | 원문에서 관찰된 결과 | 우리 평가의 취약점 |
|---|---|---|
| 중복 처리 역설 | Fröbe, Bittner, Potthast & Hagen (2020), ECIR: 중복을 정직하게 제거한 시스템이 혼자 그렇게 할 경우 트랙별 최악의 순위 손실 8–53계단 | 번역·요약·버전 복제를 독립 정답으로 세면 나쁜 검색기가 승리 |
| 정답 풀 보정의 실패 | Sakai (2009), Journal of Information Processing: 무작위 누락에서 강했던 condensed metric의 우월성이 편향된 누락에서는 보장되지 않음 | 미판정 제외나 bpref 하나만으로 새 그래프 검색기의 공정성을 보장 못함 |
| 주제 누출과 무효 결과 | Fröbe, Akiki, Potthast & Hagen (2022), SPIRE: Robust04의 172/250, Common Core 2017의 37/50, 2018의 38/50 주제에 학습 질의 유사본 발견; 성능과 순위가 달라질 수 있지만 현실적인 누출 비중에서는 대부분 작거나 유의하지 않음 | 같은 질문의 한국어·영어판을 분리해 놓고 새로운 정보 요구라고 간주하면 안 됨. 반대로 누출 의심만으로 모든 개선을 거짓이라고 해도 안 됨 |
| 실제 혼용 질의의 반전 | Kim, Kang, Hwang, Kim, Ok & Lee (2025), EMNLP: 영문 자료 검색에 혼용 질의가 원어 질의보다 유리한 경우; 원어 자료는 원어 질의가 최적이며 모델별 순위가 달라짐 | ko/en 두 층만으로 사용자의 영문 전문 용어 혼용 검색을 대변하지 못함 |
| 작은 검증집의 과신 | Wadden, Lo, Kuehl, Cohan, Beltagy, Wang & Hajishirzi (2022), Findings EMNLP: 약 5천→50만 초록 규모의 SciFact-Open에서 기존 모델 F1 하락, 조건 범위 불일치 91/206 | 작은 정답집에서 맞았던 지지·반박 판정을 대규모 지식 원장에 그대로 적용하면 안 됨 |
| 측정 척도 논쟁 | Ferrante, Ferro & Fuhr (2021), IEEE Access: 척도 변환으로 유의성 판단이 평균 약 25% 변경; Moffat (2022), IEEE Access는 기존 지표가 외부 효용으로 정당화될 수 있다고 반론 | nDCG 0.02 차이를 사용자 효용 2% 증가로 읽으면 안 됨 |

각 행 원문: https://doi.org/10.1007/978-3-030-45442-5_2 ; https://doi.org/10.2197/ipsjjip.17.156 ; https://arxiv.org/abs/2206.14759 ; https://aclanthology.org/2025.emnlp-main.1153/ ; https://aclanthology.org/2022.findings-emnlp.347/ ; https://doi.org/10.1109/ACCESS.2021.3116857 ; https://doi.org/10.1109/ACCESS.2022.3211668 .

**이번 관점의 판정:** 기본 Recall/nDCG를 버리자는 것이 아니다. 점수가 실제 의도·근거·버전 충족과 반대 방향으로 움직일 수 있는지를 별도의 반증시험으로 확인하자는 것이다. 특히 복수 보고서가 같은 원문을 재인용하는 구조에서는 문서 회수율, 독립 연구·관측 회수율, 근거 사용의 정확성 세 층을 서로 대체할 수 없다. 최적의 수치 기준은 not found.

## 1. (a) 운영 정의의 숨은 가정과 결정 시점 실패

### 1.1 '질의가 맞았다'는 무엇을 뜻하는가

K103에 적용할 운영 정의(제안):

- 질의 사건 q=(qid, f, ℓ, x, t, intent, snapshot_id). f는 독립 정보 요구/주제 가족, ℓ은 사용자가 작성한 질의 언어 ko/en/mix, x는 원질의, t는 평가 시점.
- 문서 d=(report_id, revision_id, lang, hash, available_at, valid_from, valid_to, source_links). 문서의 출처, 실제 근거의 계보 및 보고서 작성 모델은 각각 다르다.
- 주장 c=(predicate, subject, condition, comparator, unit, denominator, time, status). 근거 e=(source, version, locator, content_hash, experiment_id, conditions, available_at).
- 시스템 A의 결정은 q로부터 순서 있는 문서 목록 L_A(q), 연결된 주장/근거 및 사용자에게 보여준 상태를 선택하는 것이다. 정답 라벨은 입력이 아니다.
- 관측 단위: 질의–문서 버전 쌍 (q,d); 주장–근거 구간 쌍 (c,e); 유효 시점 위반과 상태 단정은 실제 답변 또는 노출 이벤트 단위. 통계 표본은 독립 주제 가족 f이지 보고서·번역 수가 아니다.
- 언어별 평가에는 동일 정보 요구의 번역 짝과 언어별 자연 발생 정보 요구를 구분한다. 동일 의미라는 가정은 독립 이중언어 평가자가 확인한 경우에만 적용한다. 혼용 질의는 ko에 강제로 넣지 않는다.

출처 및 응용의 근거: Yang, Jiang & Baldwin (2024), MRL, pp.280–292는 의미가 같은 서로 다른 언어 질의의 동일 다국어 corpus 순위 일관성을 가정하고 편향을 측정하였다. https://aclanthology.org/2024.mrl-1.23/ . MiLQ는 실제 이중언어 사용자가 만든 혼용 질의를 이용하며 전문화된 모델 성능이 질의 형태에 따라 달라짐을 보였다. https://aclanthology.org/2025.emnlp-main.1153/ . 위 데이터 구조는 K103 자체 제안이며 두 논문이 이를 표준화한 것은 아니다.

정보 집합을 다음과 같이 동결한다(제안).

$$
I_t=\{d,e,G,V,M:\operatorname{available\_at}\le t,\ \operatorname{ACL}=1\}.
$$

G는 그래프 revision, V는 용어집 revision, M은 검색 모델/인덱스/설정의 고정본. ACL은 해당 질의 사용자에게 허용되었는지를 나타내는 이진 지시자다. 문서의 역사적 유효기간은 접근 가능성과 별도로 판정한다. 현재 문서만 허용하라는 규칙은 과거 의사결정을 묻는 경우에는 오히려 틀린다. 예를 들어 11월 10일에 기록된 규칙을 11월 20일에 수정했더라도 11월 15일 당시 사용 가능했던 근거를 묻는 질의에는 과거 규칙이 정답일 수 있다. 날짜는 예시다. 출처·시간의 표현 근거: W3C PROV-O (2013) https://www.w3.org/TR/prov-o/ . 시간 제한과 평가 계약은 K103 제안이다.

**반증시험:** 같은 정보 요구를 현재 상태 질의와 과거 상태 질의로 나눈다. 검색기에는 당시 정보만 보이고 판정자에게도 당시 정보와 역사적 질의 범위를 명시한다. 과거를 묻는 질의에서 무조건 최신만 내놓는 시스템과 현재 질의에 폐기 결정을 노출하는 시스템을 모두 실패 처리한다. 실제 라이브러리에서 이런 오류가 몇 % 발생했는지는 not found.

### 1.2 의미 일치, 관련성 및 진실의 세 가지 분리

예를 들어 '빈 복귀를 없애면 총비용이 감소하는가?'에 대해 비용 감소를 보여 주는 조건부 연구, 증가를 보고한 반례, 효과 불확실 연구가 모두 관련 문서일 수 있다. 다음 표는 프로젝트용 인공 판정 예시이며 실측 판정이 아니다.

| 입력 유형 | 잘못된 성공 처리 | 별도로 관측할 실패 |
|---|---|---|
| 오래된 용어 | 새 용어 문서만 찾아 높은 관련성 점수 | 해당 시점 용어 의미·변경의 근거 누락 |
| 조건부 결정 | 같은 단어와 결론이 있는 보고서 전부 r=3 | 실험 조건·비교군·경계조건 불일치 |
| 측정 증거 | 수치가 등장하면 양성 | 단위·분모·측정 원문 누락, 시뮬레이션값을 실측으로 오인 |
| 미해결 주장 | 지지 보고서가 다수이면 참으로 판정 | 반대·부족 근거 누락, 출처 중복으로 가짜 다수결 |
| 서로 다른 언어 | 번역본이 많으면 동일 사실 반복 노출도 성공 | 독립 증거 회수 부족, 특정 언어에서만 조건부 반례 누락 |
| 판단 불가 질의 | 양성 문서 0개이므로 Recall을 자동 0 처리 | 실제 정답 없음과 아직 판정하지 않음의 혼동 |

SciFact-Open에서 조건 범위 불일치와 상충 증거가 관찰되었다는 사실은 이 분리의 실증적 근거다. Wadden et al. (2022), Findings EMNLP, §3–4, https://aclanthology.org/2022.findings-emnlp.347.pdf .

## 2. (b) 표준 지표와 그 실패 기전

### 2.1 Recall의 '전체' 분모가 실제로는 전체가 아닐 때

기본 정의(확립; Järvelin & Kekäläinen, 2002, ACM TOIS; NIST trec_eval 구현):

$$
R_\tau(q)=\{d:r(q,d)\ge\tau\},\quad
Recall_\tau@k=\frac{|L_k(q)\cap R_\tau(q)|}{|R_\tau(q)|},
$$

$$
DCG_g@k=\sum_{i=1}^{k}\frac{g(r(q,d_i))}{\log_2(i+1)},\qquad
nDCG_g@k=\frac{DCG_g@k}{IDCG_g@k}.
$$

여기서 r은 판정 등급, τ는 이진 관련성 기준, d_i는 i번째 반환 문서, L_k는 최대 k개 서로 다른 ID의 반환 집합, k는 문서 슬롯 수, IDCG는 동일 qrels에 따른 이상 순위 점수, g는 비음수 gain이다. 지표는 무차원이며 0~1, 백분율로 표시할 때 ×100. 분모가 0인 질의는 N/A로 별도 표시하고 평균 제외 건수를 공개한다. 근거: https://doi.org/10.1145/582415.582418 ; https://raw.githubusercontent.com/usnistgov/trec_eval/main/m_recall.c ; https://raw.githubusercontent.com/usnistgov/trec_eval/main/m_ndcg_cut.c .

그러나 실제 관련 집합 R* 전체를 알지 못하고 J=판정된 집합에서만 R을 구성하는 경우, 보고한 Recall은 R*의 회수율이 아니다. 미판정 문서의 처리 관행은 특히 새 검색 방법이 기존 검색 풀과 다른 결과를 반환할 때 위험하다.

Buckley, Dimmick, Soboroff & Voorhees (2007), Information Retrieval: 고정 크기 pooling이 대규모 자료에서 질의 제목 단어가 있는 관련 문서를 과대표집할 수 있음을 AQUAINT 등에서 확인하였다. 기존 일반 보고서에도 있는 문헌이지만 후속 실패 연구의 출발점이다. https://www.nist.gov/publications/bias-and-limits-pooling-large-collections .

**추가 반대 근거** — Sakai & Kando (2008), Information Retrieval 11, 447–470, TREC03/04 및 NTCIR-6 일본어·중국어 네 graded 컬렉션에서 판정량을 인위적으로 감소시킨 실험: 원래 nDCG는 컬렉션에 따라 견고성이 달랐고, 미판정을 제거한 condensed nDCG′/AP′/Q′가 극심한 무작위 누락에 상대적으로 강했다. https://doi.org/10.1007/s10791-008-9059-7 . 하지만 Sakai (2009), Journal of Information Processing 17, 156–166은 pool에 참여한 시스템 수와 pooling 깊이를 줄여 현실적인 편향을 재현했으며, nDCG′/AP′/Q′가 원래 지표보다 반드시 우수하지 않음을 보였다. https://doi.org/10.2197/ipsjjip.17.156 .

따라서 '미판정은 0으로 처리한다'와 '미판정은 순위에서 제거한다'는 서로 다른 가정이다. 둘 다 편향된 qrels를 자동으로 수리하지 못한다. condensed 점수는 판정된 문서끼리의 재순위이며, 실제 화면에서 미판정 문서가 차지한 슬롯 비용을 숨긴다.

작은 폐쇄 corpus에서 확정 가능한 Recall 구간(본 보고서의 대수적 제안, 위 incomplete-qrels 연구에서 착안)을 계산할 수 있다. q에 대해 알려진 전체 양성 수 a, 실제 top-k 안의 알려진 양성 수 x, top-k 안의 미판정 수 u, top-k 밖의 미판정 수 v를 기록한다. 모든 미판정은 실제로 양성 또는 음성이라고만 가정하면 가능한 범위는:

$$
\frac{x}{a+v}\ \le Recall^*@k\le\ \frac{x+u}{a+u}.
$$

a>0인 경우의 식이며 분모는 전체 실제 양성 수(문서 수). 하한은 바깥 미판정을 전부 양성/안쪽 전부 음성으로, 상한은 그 반대로 놓아 얻는다. 예시: a=4,x=2,u=2,v=6이면 하한 2/10=0.20, 상한 4/6=0.667인데 기존 qrels Recall은 2/4=0.50이다. 인공 예시이며 표본 CI가 아니라 미판정으로 인한 식별 범위다. 전체 corpus가 알려지지 않으면 v도 not found이므로 적용 불가. 양 시스템이 다른 top-k를 반환할 경우 각각의 경계는 계산할 수 있지만 공동 미판정의 일관된 할당을 무시한 차이 경계는 보수적일 수 있다.

실용 진단(제안):

$$
Judged@k=\frac{|\{d_i:i\le k,d_i\in J\}|}{k},\qquad
NovelPositiveRate=\frac{\#\text{새로 심사한 양성 쌍}}{\#\text{새로 심사한 미판정 쌍}}.
$$

두 수는 무차원 비율. NovelPositiveRate는 추가 심사 후보 선정 방식의 영향을 받으므로 전체 미판정 양성률 추정치로 쓰려면 확률 표본 설계가 필요하다. 모든 모델의 상위 결과 합집합을 순위·모델을 가리고 재심사하고 두 팔을 같은 새 qrels로 평가한다. 하나의 모델을 pool에서 빼고 판정을 만든 뒤 그 모델 성능을 재평가하는 leave-one-system-out stress test도 시행한다. 작은 K103 corpus라면 전수 판정이 가능한 층을 먼저 전수화한다. 유효한 pool 깊이와 허용 누락률은 not found.

### 2.2 중복 제거의 실제 재현 연구: '좋은 검색기가 지는' 조건

Fröbe, Bittner, Potthast & Hagen (2020), Advances in Information Retrieval, ECIR 2020 Part II, pp.12–19, https://doi.org/10.1007/978-3-030-45442-5_2 ; 저자 원문 https://downloads.webis.de/publications/papers/froebe_2020a.pdf . Bernstein & Zobel (2005), CIKM, https://doi.org/10.1145/1099554.1099733 의 연구를 독립 재구현하고 후속 TREC Terabyte/Web/Core까지 확대했다. 선행 연구의 문제를 재확인한 결과지 새로운 실패한 재현이라고 바꾸어 말하면 안 된다.

| 트랙/연도 | 참여 run 수 | 기존 평균 nDCG | 동등 내용 후속 출현 비관련 처리 시 평균 nDCG 상대 변화 | Kendall τ(전체) | 혼자 중복 제거 원칙 적용 시 최악 순위 손실 |
|---|---:|---:|---:|---:|---:|
| Terabyte 2004 | 70 | .425 | -5.1% | .96 | 19 |
| Terabyte 2006 | 80 | .654 | -4.4% | .94 | 53 |
| Web 2010 | 56 | .302 | -14.1% | .49 | 39 |
| Web 2012 | 28 | .295 | -17.3% | .72 | 16 |

수치 출처: Fröbe et al. (2020), 표 1, https://downloads.webis.de/publications/papers/froebe_2020a.pdf . 변화율은 해당 트랙의 평균 nDCG에 대한 상대 %, 순위 손실은 시스템 run의 순위 위치 수, τ는 순위 상관이다. 표 1의 일부 발췌이고 K103에 대한 예상 범위가 아니다. 모든 시스템이 중복 제거를 적용하면 Terabyte 2004에서는 순위 영향이 작아졌지만 Core 2018에서도 상위 5개 τ=.73인 경우가 남았다(같은 원문). 따라서 평균 점수가 비슷하거나 전체 시스템 τ가 높다는 사실만으로 1위/2위 의사결정이 안전하지 않다.

반대 방향도 고려해야 한다. 번역본이 다른 사용자에게 읽을 수 있는 유일한 자료일 수 있고, 같은 원 논문을 인용한 비판 보고서는 원 요약에 없는 제한 조건을 밝혀낼 수 있다. '같은 DOI면 전부 중복'이라는 규칙은 **독립 실험 수를 세는 데는 타당할 수 있어도 보고서 접근성, 새 논거, 버전 변화 평가에는 틀릴 수 있다**. 이 문장은 K103의 논리적 설계 반례로, 실제 한·영 증분 가치의 실측치는 not found. 중복 내용 동등성 연구에 근거한 구분이다.

중복 스트레스 시험을 위해 다음을 분리한다.

| 그룹 | 의미 | 잘못 합치면 |
|---|---|---|
| 동일 content group | 정보 내용이 실질적으로 같은 번역·복제 | 번역 접근성이 필요한 질의를 망침 |
| provenance/experiment group | 같은 원 실험, 원 측정 또는 원출처 | 독립 재현과 재인용 혼동 또는 여러 실험이 있는 논문 통째로 제거 |
| topic family | 같은 정보 요구, 번역·패러프레이즈·근접 주제 및 결정 계보 | 평가 누출 또는 지나치게 큰 그룹으로 테스트가 불가능 |
| claim-condition identity | 동일 명제, 조건·단위·대상·시점까지 일치 | 예외를 본 규칙과 합쳐 반대 근거를 삭제 |

동일 그룹을 g_d(d), 관련성 threshold를 τ라 하면 독립 content group Recall(제안):

$$
GroupRecall_\tau@k=\frac{|\{g_d(d_i):i\le k,r(q,d_i)\ge\tau\}|}{|\{g_d(d):r(q,d)\ge\tau\}|}.
$$

그리고 순위 위치를 그대로 유지하는 중복 할인 nDCG(제안):

$$
GDCG@k=\sum_{i=1}^{k}\frac{g(r(q,d_i))\mathbf1[g_d(d_i)\notin\{g_d(d_j):j<i\}]}{\log_2(i+1)},\quad GnDCG=GDCG/GIDCG.
$$

GIDCG는 그룹별 최대 판정 gain을 내림차순 배치한 이상 점수. 첫 등장 문서가 0점이고 후속 동등 그룹 문서가 양성인 상황은 이 계약의 한계다. 문서 접근성 등급이 그룹 내에서 다르면 최대 gain은 후속 문서를 밀어내는 부당한 비교가 될 수 있다. 그러므로 정확한 동등성일 때만 이 식을 주 지표로 쓰고, 불완전 동등성에는 aspect coverage 또는 독립 실험 ID의 합집합을 별도 측정한다. 출처: 중복의 실제 효과 https://doi.org/10.1007/978-3-030-45442-5_2 ; novelty/diversity의 일반식 https://doi.org/10.1145/1390334.1390446 . 해당 그룹 지표는 K103 응용이지 ECIR 원문의 정의 그대로가 아니다.

### 2.3 관련성 gain의 논쟁: nDCG가 높은 것이 무엇을 뜻하는가

등급이 순서형이라는 점만으로 gain 간격이나 rank discount가 사용자 실제 효용에 비례함은 입증되지 않는다. Ferrante, Ferro & Fuhr (2021), IEEE Access, https://doi.org/10.1109/ACCESS.2021.3116857 ; 저자 원문 https://arxiv.org/abs/2101.02668 은 Recall base와 run 길이 차이도 척도에 영향을 주며 기존 지표와 interval-scaled 지표의 통계 판정이 평균 약 25% 바뀌었다고 보고했다. 이는 모든 연구에서 25%가 틀렸다는 뜻이 아니다.

Moffat (2022), IEEE Access 10, 105564–105577, https://doi.org/10.1109/ACCESS.2022.3211668 ; https://arxiv.org/abs/2207.03103 은 외부 사용자 효용을 정당화하는 이유가 있다면 기존 수치 매핑과 집계가 의미 있을 수 있다고 반박했다. **논쟁 상태:** 모든 nDCG 평균이 무의미하다는 결론도, 어떤 gain을 선택해도 비교가 같다는 결론도 채택하지 않는다.

직접 계산 가능한 인공 반례: 두 시스템 A=[3,0,0], B=[2,2,0], 동일 qrels의 관련 등급 [3,2,2]. 선형 gain에서 DCG(A)=3, DCG(B)=2+2/log₂3≈3.262로 B 우세. 지수 gain 2^r−1에서는 DCG(A)=7, DCG(B)=3+3/log₂3≈4.893으로 A 우세. 각 gain에 따른 공통 IDCG로 나눠도 순위가 역전된다. 이 산술은 지표 선택이 승자에 영향을 줄 수 있음을 증명하는 fixture이지 관측 연구가 아니다. 기본 정의 출처: https://doi.org/10.1145/582415.582418 .

따라서 선형·지수 gain, 관련 기준 τ=1/2/3, k=5/10/20 같은 민감도 분석은 사전 정의하고 양쪽 결과를 기록하되 승자를 사후적으로 선택하지 않는다. 값들은 예시이며 사용자 허용 비용을 근거로 한 최적 k와 gain은 not found. 실제 판단에 필요한 최소 충분 근거 집합, 조건/반대 증거 회수, 출처 접근성 및 읽는 시간과 연결해 utility를 검증한다.

### 2.4 독립 평가자는 서로 교환 가능한가

Bailey, Craswell, Soboroff, Thomas, de Vries & Yilmaz (2008), SIGIR, pp.667–674, https://doi.org/10.1145/1390334.1390447 ; 저자 소속 공개 초록 https://www.microsoft.com/en-us/research/publication/relevance-assessment-are-judges-exchangeable-and-does-it-matter/ . 정보 요구를 만든 전문가, 만들지 않은 과업 전문가, 비전문 평가자 사이의 판정 일치도가 낮았고 시스템 점수·순위에 작지만 일관된 차이가 있었다. 전문 평가자 대신 비전문가를 사용해도 항상 동등하지 않다는 반례다. 단, 모든 시스템 순위가 뒤집힌다는 결과는 아니다.

이 결과가 K103에서 특히 문제인 이유(제안): 한국어 현장 전문가는 조건 및 공정어를 이해해도 영어 원 논문의 실험 범위를 놓칠 수 있고 영어 평가자는 과거 사내 용어에 익숙하지 않을 수 있다. 판정자 고유 편향과 언어 효과가 혼재할 수 있다. 두 평가자를 같은 LLM 또는 같은 초안의 출력으로 대체해 독립인 것처럼 계산하지 않는다. 이중언어 평가자 두 명, 작성자와 별도의 도메인 전문가 중재를 제안하되 동일한 문서만 보게 하고 검색기 이름·순위는 숨긴다. 동일 pair의 독립 이중 판정 원본을 보존한다.

$$
A_o=\frac{\sum_i n_{ii}}{N},\quad
A_e=\sum_i\frac{n_{i+}}{N}\frac{n_{+i}}{N},\quad
\kappa=\frac{A_o-A_e}{1-A_e}.
$$

n_ij는 두 판정자 등급/범주 교차 빈도, N은 두 판정자가 모두 판정한 쌍 수; 카파는 무차원이고 기대 일치가 1이면 정의 불가. 원 정의 Cohen (1960), Educational and Psychological Measurement, https://doi.org/10.1177/001316446002000104 . 다수 합의 qrels만으로 κ를 계산할 수 없으며, 양성 희소성 때문에 전체 일치도만으로 충분하지 않으므로 등급별 혼동행렬과 특히 조건부·반박·미해결 범주의 쌍 수를 공개한다. 신뢰할 수 있는 K103 카파 합격선·판정자 효과 크기는 not found.

## 3. (c) 이중언어/주제 누출/주장 검증에서의 실제 실패 수치

### 3.1 동일한 주제의 번역을 넣은 'zero-shot' 평가

Fröbe, Akiki, Potthast & Hagen (2022), SPIRE, pp.147–161, https://doi.org/10.1007/978-3-031-20643-6_11 ; https://arxiv.org/abs/2206.14759 . MS MARCO/ORCAS와 기존 TREC 질의의 유사 후보를 사람이 심사했다. 저자들의 표 2 및 결론:

| test collection | 유사 학습 질의를 적어도 하나 가진 주제 / 전체 주제 | 비율 |
|---|---:|---:|
| Robust04 | 172/250 | 68.8% (약 69%) |
| Common Core 2017 | 37/50 | 74% |
| Common Core 2018 | 38/50 | 76% |

다섯 신경 ranker를 누출 비중이 다른 훈련 자료에서 비교한 결과, 순위 반전이 가능한 한편 실제 규모에 가까워질수록 nDCG@10 변화는 작아지고 대부분 유의하지 않았다. 이는 누출이 필연적으로 막대한 점수 상승을 일으킨다는 주장에 대한 **negative/null 결과**이기도 하다. 이 비율은 영어 TREC와 두 대규모 학습 자료의 중복 주제 비율이지 한·영 K103에서의 발생 확률이나 점수 부풀림 비율이 아니다. 출처 동일.

K103에서는 다음 두 추정 대상을 구분한다(제안).

$$
\Delta_{\mathrm{seen}}=E[m_H(q)-m_B(q)\mid f\in F_{\mathrm{seen}}],
\quad
\Delta_{\mathrm{new}}=E[m_H(q)-m_B(q)\mid f\in F_{\mathrm{new}}].
$$

m은 해당 고정 지표, H는 후보, B는 기준, F_seen은 실제 운영에서 반복되는 정보 요구, F_new는 학습/조정에 없던 가족. 둘 다 무차원 점수 차이다. 시스템이 자주 반복되는 질의에 기억으로 잘 답하면 운영 측면에서는 실제 이익일 수 있지만 신규 주제 일반화에 대한 근거가 아니다. 두 효과의 차이 L=Δ_seen−Δ_new는 누출 민감도이지 학습 데이터 오염의 인과효과 자체가 아니다. 난이도와 질의 조성 차이가 교란할 수 있다. 통제 실험으로 같은 test 가족과 동일 모델을 사용하되 훈련에 포함되는 paraphrase만 바꾼 팔을 별도로 비교한다.

topic_family는 ID가 아닌 의미 및 실험·결정의 계보를 기준으로 묶고, 번역·alias·질의 재작성·같은 시나리오의 거의 같은 판정은 train/dev/test에 교차시키지 않는다. 정답 보고서를 테스트 시점에 검색 가능 corpus에 포함하는 것 자체는 IR 목표상 허용될 수 있다. 검색기 학습에 test qrels/근거 정답과 test 질의의 파생 라벨을 넣는 것과 혼동하면 안 된다. 시간 hold-out은 공개 체크포인트의 사전학습 오염을 완전 제거한다고 주장할 수 없다. K103 실제 오염률·모델 사전학습 감사 가능성은 not found.

### 3.2 번역 및 혼용 질의: 같은 언어라는 분류가 성능을 설명하지 못할 때

Kim, Kang, Hwang, Kim, Ok & Lee (2025), EMNLP, pp.22643–22659, MiLQ, https://aclanthology.org/2025.emnlp-main.1153/ ; https://aclanthology.org/2025.emnlp-main.1153.pdf . 뉴스 자료의 영어/원어/혼용 질의 시나리오를 비교한다. 중요한 제한: 저자들이 한국 기관 소속이라고 해서 한국어 컬렉션이 아니다. 실제 포함 언어는 영어 및 스와힐리어, 소말리어, 핀란드어, 독일어, 프랑스어, 중국어, 페르시아어, 러시아어이며 한국어는 없다.

영문 문서 검색, 원문 표 3, MAP@100(%, 평균 정밀도; 질의별 AP 평균 ×100). CLIR은 원어 질의로 영문 검색, MQIR은 영어 표현 혼용 질의로 영문 검색, MonoIR은 영문 질의로 영문 검색. NMT는 질의를 영문으로 번역한 팔이다.

| 방법 | 저자 저자원군 CLIR | 저자 저자원군 MQIR | 고자원군 CLIR | 고자원군 MQIR | MonoIR |
|---|---:|---:|---:|---:|---:|
| BM25 | 12.35 | 38.35 | 8.56 | 34.92 | 48.71 |
| NMT→BM25 | 41.07 | 48.10 | 46.01 | 47.08 | 48.71 |
| Mono-Distill | 9.53 | 36.34 | 41.32 | 52.26 | 57.93 |
| NMT→Mono-Distill | 50.14 | 56.92 | 56.25 | 56.78 | 57.93 |

원문 수치 재확인: https://aclanthology.org/2025.emnlp-main.1153.pdf , p.22646 표 3. 저자들이 정한 resource group 집계이며 ko 성능이 아니다. AP의 일반적인 정의는 AP@k=(Σ_i P@i·rel_i)/|R|, P@i는 해당 순위까지의 precision, rel_i는 이진 관련 여부, |R|은 해당 구현에서 사용하는 양성 분모다. MiLQ의 실제 평가 구현 및 cutoff 계약을 따라야 하며 이 표 수치를 Recall/nDCG로 바꾸어 인용하지 않는다.

해석: 저자원군 혼용 질의의 BM25가 Mono-Distill보다 높은 수치(38.35 대 36.34)를 나타낸다. 반면 번역 후에는 후자가 높다. 원어 자료 검색에서는 원어 질의가 최적이라는 분석도 제시한다(동일 원문 §4). '다국어 embedding이면 무조건 번역 불필요', '혼용은 오류', '모든 질의는 영어화' 세 주장 모두 조건부다. K103에서 옛 한국어 용어, 영어 제품·논문명, 수치 기호 등을 원문 그대로 포함한 mix 층을 시험한다. 공식 번역과 실제 자연 발생 질의는 별도 표본으로 둔다. 혼용 한국어에서 실제로 어느 모델이 이기는지는 not found.

추가 반대 근거: Yang, Jiang & Baldwin (2024), MRL, https://aclanthology.org/2024.mrl-1.23/ 은 다국어 자료를 대상으로 의미가 같은 질의의 순위 일치성이 모델마다 달랐음을 보고했다. 같은 순위 자체는 접근성/언어 선호가 없는 의미 동등 질의의 진단으로만 사용한다. 영어 원문과 한국어 해설을 요구한 서로 다른 의도에서는 서로 다른 순위가 정당하다.

Multi-EuP: Yang, Baldwin & Cohn (2023), MRL, pp.282–291, https://aclanthology.org/2023.mrl-1.21/ ; https://arxiv.org/abs/2311.01870 . 유럽의회 발언 corpus에서 BM25 one-vs-many, 동일 100 test topics, 약 22K 문서, 저자 표 2의 MRR@100은 영어 62.79%, 독일어 28.27%, 폴란드어 4.80%. 질의별 첫 관련 문서의 역순위 평균 ×100이다. 중요한 교란: 표의 관련 판정 수가 언어에 따라 영어 2,902, 독일어 1,995, 폴란드어 1,996으로 동일하지 않다. 논문 본문은 동등 topic과 공유 corpus를 강조하지만 표 수치상 판정 수 차이가 있어 언어 자체의 인과효과라고 단정하지 않는다. 라벨도 독립 인적 의미 심사가 아니라 발언의 토론 topic 소속을 binary relevance로 삼는다(원문 §3). 즉, 동일한 topic ID의 자료라 해서 실제 질문에 답하는 것은 아닐 수 있다.

### 3.3 주장 검증의 작은 corpus 효과와 조건 불일치

Wadden, Lo, Kuehl, Cohan, Beltagy, Wang & Hajishirzi (2022), Findings of EMNLP, pp.4719–4734, SciFact-Open, https://aclanthology.org/2022.findings-emnlp.347.pdf ; 배포 https://github.com/dwadden/scifact-open .

작은 SciFact에서 약 5K 초록, 확장 Open에서는 500K 초록의 후보를 두고 네 모델의 예측을 pooling하여 근거를 심사했다. 아래는 원문 표 5의 점 추정 발췌. F1=2PR/(P+R), P=정확한 예측 근거 라벨 쌍/예측 양성 쌍, R=정확히 찾고 라벨을 맞춘 근거 쌍/판정된 양성 근거 쌍, 평가 정의는 원문에 따른다. 표시 값은 ×100, 변화는 점수의 percentage points.

| 모델 | SciFact-Orig F1 | SciFact-Open F1 | 차이 |
|---|---:|---:|---:|
| VerT5erini | 68.2 | 36.4 | -31.8 |
| ParagraphJoint | 69.1 | 50.3 | -18.8 |
| MultiVerS | 72.5 | 52.4 | -20.1 |
| MultiVerS10 | 67.6 | 51.3 | -16.3 |
| ARSJoint | 71.2 | 41.4 | -29.8 |

ARSJoint는 pool 작성에 참여하지 않았으므로 직접 비교 불가하다고 원문 표에 명시되었다. VerT5erini 차이 31.8은 표 수치 직접 차감이며 원문 요약의 대략적 15~30 F1 표현을 기계적으로 적용하지 않는다. 분모와 corpus/평가 범위 변화에 따른 비교이며 corpus 크기만의 통제된 인과 효과로 해석하지 않는다.

또한 원문 표 4와 §3의 조건 구체성 조사에서 206 쌍 중 115는 일치, 53은 근거가 더 구체적, 18은 더 일반적, 20은 밀접 관련 정도였다. 불일치 91/206=44.17% (저자 약 44%). 근거 초록이 2개 이상인 81 주장 중 16(약 20%)은 서로 지지·반박하는 쌍이 있었다. 이는 선택된 조사 쌍 및 근거가 있는 주장의 조건부 비율로, 전체 과학 문헌이나 K103의 오류율이 아니다. 원문 p.4723–4724 표 4–5 및 §3–4: https://aclanthology.org/2022.findings-emnlp.347.pdf .

우리의 반례(인공): 주장 '레버 R을 적용하면 모든 판에서 비용이 감소한다'에 대해 한 판/시드 조건의 감소는 그 일부 조건을 지지할 뿐 전칭 주장을 입증하지 않는다. 다음을 구조화한다.

$$
c: \forall x\in D,\ P(x);\qquad
e: \forall x\in D_e,\ P(x),\quad D_e\subsetneq D.
$$

D는 주장 적용 영역, D_e는 증거의 실제 조건 집합. D_e가 D의 진부분집합이면 e 단독으로 c를 논리적으로 함의하지 않는다. 반대로 동일 정의/조건의 적법한 x₀∈D에서 ¬P(x₀)가 성립하면 전칭 명제를 반박한다. 관찰 결과에 오차·추정 불확실성이 있는 경우에는 관측 하나가 확정 반례인지를 별도 판단해야 한다. 지표의 측정 단위(시뮬레이션 비용/틱/작지 등), 비교군, 신뢰구간, 모델 적용 범위를 함께 기록한다. 일반화 실패의 실증 참고: https://aclanthology.org/2022.findings-emnlp.347/ .

**주장 평가의 별도 실패 지표(제안):**

$$
ScopeError=\frac{\#\text{조건 범위를 넘겨 지지·반박으로 판정한 쌍}}{\#\text{범위를 독립 심사한 제시 쌍}},
$$

$$
UnsupportedAssert=\frac{\#\text{독립 판정에서 근거 부족인 확정 주장}}{\#\text{제시한 확정 주장}},
\quad
CounterRecall@k=\frac{\#\text{top-k에 제시된 독립 반박 근거군}}{\#\text{판정된 독립 반박 근거군}}.
$$

모든 분모 단위는 쌍·주장·근거군 개수이며 각각 서로 다르다. 0 분모는 N/A. 조건이 다른 연구는 강제 support/refute 대신 conditional/insufficient로 남기며, '관련 근거를 찾지 못함'을 '반대 근거 없음' 또는 '주장이 거짓'으로 바꾸지 않는다. 실험에서 문서 nDCG가 상승해도 이 지표가 악화되면 자동 의사결정 승격을 중단한다. K103 합격 마진과 실제 값은 not found.

## 4. (d) 공개 검증 자료: 접근성과 정답의 질을 분리

'여러 relevance judgments'에는 (1) 하나의 질의에 복수 문서 판정, (2) 동일 질의–문서 쌍에 독립 판정자가 복수 존재라는 두 뜻이 있다. 공개 qrels의 줄 수는 (2)를 보장하지 않는다. 정답이 많다고 실제 근거 의미를 독립적으로 판단했다는 뜻도 아니다.

| 자료/원 논문 및 배포 URL | 실제 사용 가능 범위·접근 조건 | 이 관점에서의 제한 및 활용 |
|---|---|---|
| NTCIR-6 CLIR (NII), https://research.nii.ac.jp/ntcir/permission/ntcir-6/perm-en-CLIR.html ; task data https://www.nii.ac.jp/dsc/idr/en/ntcir/ntcir-taskdata.html | NII 명세: 50 CJKE 검색 topics, 4등급 관련 판정, 한국어 신문 85,250+135,124문서. NII task data 공개, 문서는 별도 연구 사용 계약, 무료 제공 | Stage 1 문서 언어 표는 CJK(영어 질의는 있으나 영어 문서 corpus는 해당 표에 없음); Stage 2는 NTCIR-3/4/5 재사용이므로 독립 새 test라 세지 말 것. ko/en 질의로 동일 한국어 corpus 실험 가능. 동일 pair 복수 raw 평가자 데이터 전면 제공 여부 not found |
| CLEF AdHoc-News 2004–2008, ELRA E0036, https://catalogue.elra.info/en-us/repository/browse/ELRA-E0036/ | 뉴스 corpus, topics, qrels 및 지침을 포함한 공개 카탈로그 배포; 실제 문서 이용 약관 계약 필요. 이번 조사에서 해당 패키지 최신 가격/다운로드 조건 확인 not found | 유럽 언어 전이 보조 자료, 한국어 자료가 아님. 동일 pair 독립 원라벨 전면 제공 not found |
| CLEF Domain Specific 2004–2008, ELRA E0037, https://catalogue.elra.info/en-us/repository/browse/ELRA-E0037/ | 사회과학 문서와 관련성 판정 포함. 독일어 151,319문서 및 같은 수의 정보가 축약된 pseudo-English 번역 문서; 다른 사회과학 corpus 포함. 배포 카탈로그에 이용 조건 별도. 현재 가격 not found | 문서가 평행 복제이고 정보량도 달라질 수 있는 사례. 완전 동등 가정이나 자료 독립성의 반증용. ko 없음; 다중 원판정자 공개 확인 not found |
| MiLQ (Kim et al., 2025, EMNLP), https://aclanthology.org/2025.emnlp-main.1153/ ; https://github.com/jonghwi-kim/milq ; https://catalogue.elda.org/en-us/repository/browse/ELRA-E0047/ | ELRA 등록 1,782 혼용 질의(5언어×302 + 94+90+88), title/description 변형. ELRA Evaluation Use, 카탈로그상 학술/상업 0 EUR. 원 corpus 및 qrels는 CLEF/NeuCLIR의 별도 데이터와 조건을 따름 | 사람이 작성한 혼용 질의라는 점이 장점이지 새 독립 문서 판정집 전체가 아니다. 한국어 없음. title/description과 언어별 변형을 독립 주제로 세면 안 됨. 원 qrels가 혼용 의미를 그대로 보존하는지는 재판정 필요 |
| Multi-EuP (Yang et al., 2023, MRL), https://aclanthology.org/2023.mrl-1.21/ ; https://huggingface.co/datasets/unimelb-nlp/Multi-EuP | 약 22K 발언, 24개 유럽 언어, 다언어 topic, 한 질의의 복수 관련 문서. 배포 카드 Apache-2.0 | binary 라벨은 토론 topic 소속으로 정의; 독립 인적 관련성 판단 아님. nDCG의 graded 의미 검증 불가, 언어별 분모 차이, ko 없음. 주제 ID만으로 정답을 만든 평가의 위험을 보여주는 음성 대조 자료 |
| MIRACL (Zhang et al., 2023, TACL), https://aclanthology.org/2023.tacl-1.63/ ; https://huggingface.co/datasets/miracl/miracl | 기존 일반 보고서에서 확인한 ko/en 포함 사람이 판정한 복수 관련 문서 자료 | 비교적 적합한 monolingual smoke test. 한·영 혼합 corpus의 동일 질의 순위나 claim-evidence 검증으로 대체 불가. 실제 이용 전 qrels/corpus 배포 카드 라이선스 별도 확인 |
| NeuCLIR 2023, NIST, https://neuclir.github.io/2023 ; https://trec.nist.gov/data/neuclir2023.html | 3개 문서 언어의 공유 다언어 검색, 0/1/3 관련성 등급, 원칙상 topic별 언어당 한 명의 판정자. qrels 및 corpus 배포 안내 | 동일 pair 독립 복수 평가자 보장 아님. ko 없음. 0/1/3을 우리 0/1/2/3과 무조건 같은 뜻으로 변환하지 말 것; 공식 언어별 pool 구조의 영향을 조사 |
| SciFact-Open (Wadden et al., 2022, Findings EMNLP), https://aclanthology.org/2022.findings-emnlp.347/ ; https://github.com/dwadden/scifact-open | 500K 초록, 한 주장에 여러 근거 쌍, 조건 범위 진단에 사용 가능. 논문 및 공개 코드/데이터 경로 확인 | 영문 과학 초록 중심; 근거 pool 완전성 제한. corpus 개별 초록의 재배포 권리 및 동일 pair 원판정자 전면 공개 확인 not found. 우리 한·영 문서 검색 검증 자료와 역할 분리 |

접근 조건에 대한 주의: '공개'는 카탈로그·논문·코드·qrels의 공개와 원 corpus의 자유 재배포를 구분한다. 라이선스 확인 전 제3자 문서 본문을 저장소에 커밋하지 않는다. NII 및 ELRA 패키지는 이번 조사에서 실제 신청·다운로드하지 않았다. MiLQ 공식 카탈로그 직접 열기는 캐시 오류였지만 검색 결과에 포함된 배포기관 설명 및 공식 코드 저장소 https://github.com/jonghwi-kim/milq 와 식별자 등록 https://www.islrn.org/resources/200-586-423-805-2/ 를 대조했다. CLEF 카탈로그도 일부 원 페이지 재열기 실패로 배포기관 검색 결과를 사용했다. 조건 변경 및 계약 범위를 직접 재확인해야 한다.

**충족되지 않은 요구:** 한·영 혼합 검색, 복수 보고서, 독립 query–document 다중 판정자 raw label, claim–evidence 조건 및 시간 revision을 모두 갖춘 공개 통합 컬렉션은 not found. 공개 컬렉션의 복수 qrels를 그대로 K103의 참값으로 가져오기보다 목적별 결함 시험에 사용한다.

## 5. (e) 비교실험: 방법을 기각할 수 있어야 한다

### 5.1 실험 팔과 독립 hold-out

아래는 실행 가능한 설계 제안이며 K103 구현 실측이 아니다.

| 팔 | 비교할 가설 | 무효 조건 |
|---|---|---|
| B0 | 현행 lexical BM25 및 원질의, 공개 검증용으로는 고정한 형태소 분석기/버전 | 다른 인덱스 시점, 더 낮은 검색 슬롯 예산 |
| B1 | BM25 + 고정 ko/en 번역 경로 | 미래 용어집 또는 test 정답을 번역 prompt에 제공 |
| H | B1과 다국어 dense/rank fusion, 그래프 및 상태 조건 경로 | test 결과를 보고 가중치 수정; source group을 정답에서 미리 가져옴 |
| H− | H와 같지만 source-aware 중복/조건 제어만 끈 ablation | 다른 모델/문서/예산을 동시에 바꿔 원인 식별 실패 |
| H+ | H에 독립 근거 다양성과 조건·시점 보존 추가 | 정확한 번역/조건 차이를 같은 그룹으로 합쳐 검색 누락 |

모든 팔은 같은 snapshot, 동일 k, 동일 접근 권한, 동일 후보 예산/시간 계약으로 비교하되 제어 조건을 별도로 기록한다. 내부 full test의 gold source group은 검색기 입력이 아니며 실제 운영 metadata에서 계산한 그룹화 규칙만 쓴다. 공개 자료에서는 NTCIR-6 ko/en→동일 한국어 corpus에 대해 qrels strict/relaxed를 재현하고, Multi-EuP 또는 MiLQ는 언어/번역/관련성 편향의 음성 대조로 사용한다. 공개 corpus는 원 계약을 먼저 확보해야 한다.

held-out는 '아직 보지 않은 다른 질문 가족'으로 설계한다. 예를 들면 조건부 규칙 A, 비용 분모 변경 B, 소비재 수명 C, 상태 revision D와 같은 가족을 통째로 test에 보존한다. 여기 이름들은 인공 예시이며 실제 데이터 분할이 아니다. 반복 운영 질의의 replay는 separate seen-family panel로 둔다. 주 지표는 언어별 doc Recall@k/nDCG@k, group Recall/nDCG, 조건·반박 회수, 버전 위반. 검사할 구체 k(예: 10,20), τ, gain 및 마진은 dev에서 사용자 목적/읽기 비용에 맞춰 사전 등록한다.

실제 데이터 실행 계약(재현에 필요한 입력; 파일 추가 요구 아님):

- corpus manifest: doc_id@revision, hash, 공개/입수/유효 시점, 언어, 출처 및 실제 독립 실험 ID.
- query manifest: qid, family, lang, 의도, snapshot, 자연 질의/번역/혼용 표시; train/dev/test 명시.
- raw judgment TSV: qid, doc_id, assessor, grade 또는 U, 조건 설명. 최종 TREC qrels는 qid 0 docid grade.
- claim evidence ledger: claim_id, evidence_id/version, locator, scope, stance, independent assessor 및 adjudication.
- run 파일: qid Q0 docid rank score tag, 각 팔 동일 qid 집합. 중복 ID, 잘못된 순위, snapshot 이탈은 실행 실패.
- per-family metric 원장: 팔, lang, k, τ, 판정 수, 양성 수, 판단 불가, 문서/그룹 점수. 구성/모델/인덱스/판정 원장 hash와 코드 버전도 고정.
- 공개 평가 코드 기준: https://github.com/usnistgov/trec_eval ; https://raw.githubusercontent.com/usnistgov/trec_eval/main/m_ndcg_cut.c ; https://raw.githubusercontent.com/usnistgov/trec_eval/main/m_recall.c . 예시 명령: trec_eval -q -m recall.20 -m ndcg_cut.10 qrels.strict.tsv run.B0.tsv . strict qrels가 binary라면 nDCG도 binary임에 주의; graded nDCG는 원래 등급 qrels로 따로 실행. 동일한 판정 분모 및 언어별 query manifest로 두 run을 join. 평가 버전, CLI 출력 및 실제 corpus 사용 허가를 저장한다.

### 5.2 신뢰구간의 함정: 좁은 구간이 좋은 평가를 뜻하지 않는다

Soboroff (2014), EVIA, https://www.nist.gov/publications/computing-confidence-intervals-common-ir-measures 에서는 여러 TREC·NTCIR 자료의 평균 IR 지표에 대해 일반적인 CI 및 bootstrap percentile CI가 대체로 잘 동작했으나 검색 성능이 극히 낮은 상황에서는 예외를 확인했다. Urbano, Lima & Hanjalic (2019), SIGIR, pp.505–514, https://doi.org/10.1145/3331184.3331259 ; https://arxiv.org/abs/1905.11096 은 TREC 기반 모의 실험에서 평균 차이 가설에 paired t-test를 권고하며 작은 표본에서 bootstrap-shift 검정의 문제를 지적한다. 이는 bootstrap percentile CI와 bootstrap-shift 가설검정이 같다는 뜻이 아니다.

K103 paired family 비교(제안):

$$
x_{A,f,\ell}=\frac{1}{n_{f,\ell}}\sum_{q\in f,\ell}m_A(q),\quad
d_{f,\ell}=x_{H,f,\ell}-x_{B0,f,\ell},\quad
\widehat\Delta_\ell=\frac1{F_\ell}\sum_f d_{f,\ell}.
$$

F_ℓ은 해당 언어와 양 팔에서 유효한 독립 가족 수, n_f,ℓ는 그 가족·언어에서 유효한 질의 수. 차이 단위는 무차원 점수 또는 ×100 percentage points. 양 팔의 동일 가족을 복원 추출한다.

$$
\Delta_\ell^{*(b)}=F_\ell^{-1}\sum_{j=1}^{F_\ell} d_{f_j^*,\ell},\quad CI_{95}=[Q_{.025},Q_{.975}](\Delta_\ell^*).
$$

b는 반복 번호, Q는 bootstrap 분포의 분위수. 언어 차이 Δ_ko−Δ_en은 동일 가족 추출을 두 언어에 공유한다. bootstrap이 전제하는 것은 관측 가족이 관심 모집단의 교환 가능한 표본이라는 가정이며, 라벨 오류, 가려진 오염, 잘못된 qrels의 체계적 편향은 그 자체로 반영하지 않는다. 따라서 무작위 표본 불확실성과 annotation uncertainty를 별도 보고한다. 같은 주제를 10번 번역했다고 10배 표본이 늘었다고 하지 않는다.

짝차이의 표준오차 보조 진단:

$$
SE(\bar d)=\sqrt{\frac{\sum_f(d_f-\bar d)^2}{F(F-1)}}.
$$

독립 가족의 표본 분산 및 F>1에 기반한다. 가족별 차이 분포를 함께 공개하고 작은 F에서는 CI의 명목 수준을 과신하지 않는다. 사용자 의사결정의 다중 주 지표에 대해 가족오류율 또는 사전 순서형 gate를 명시한다. CI가 0을 포함하면 우월성을 확정할 수 없지만 동등함이 입증된 것도 아니다. 비열등 주장에는 사전에 정한 마진 δ 및 하한 조건이 필요하다. K103의 독립 가족 분산·최소 실용 효과·적정 F·허용 마진은 not found.

### 5.3 실행한 인공 held-out 반증시험 — 중복, pool 누락, 언어별 CI가 동시에 만드는 역전

이 절은 본 보고서 작성 중 코드로 실행한 **합성 순위 fixture**다. 실제 BM25/dense/그래프를 실행한 결과가 아니다. 실제 검색기의 처리 효과를 추정하는 근거로 사용 금지. 목적은 동일한 순위 목록을 세 가지 평가 방식으로 채점할 때 합격 판단이 뒤집히는지를 산술적으로 검증하는 것이다. 평가 정의는 §2의 표준 지표 및 제안 그룹 지표를 따른다.

네 가족 F1~F4는 전부 인공 held-out으로 둔다. 각 가족에 ko/en 두 질의가 있고 문서 ID는 가족 내부 로컬 ID이다. A는 직접 결론 및 근거, T는 A의 내용 동등 번역, B는 독립 반대/제한 연구, C는 별도 독립 측정 또는 조건, X는 비관련. 양 언어에서 같은 정보 요구/접근성을 가정한다. r=(3,3,2,2,0), τ=2, k=3, 선형 gain. source/content group은 A와 T만 동일하고 B,C,X는 개별이다. 완전 qrels에는 문서 양성 4, 독립 그룹 양성 3. 편향 qrels에는 A,T,X만 심사되어 B,C는 U이고 문서 양성 2다. U를 비관련과 구별하되 계산 시 gain=0. 실제 pool에서 이런 미판정 비율이 나왔다는 주장은 아니다.

| 가족 | 질의 유형 | ko B0 | ko H | en B0 | en H |
|---|---|---|---|---|---|
| F1 | 과거 용어 및 조건 | A B C | A T X | A B X | A T B |
| F2 | 조건부 결정 | B A C | A T B | A T X | A B C |
| F3 | 실측 증거 | A B X | A T B | A C B | A T X |
| F4 | 미해결 주장 | A C X | A T C | B A X | A T B |

예 F1-ko: 문서 Recall B0=3/4=.75, H=2/4=.5, 독립 Recall B0=3/3=1, H=1/3. 편향 qrels로 보면 B0=1/2, H=2/2. 완전 문서 IDCG=3+3/log₂3+2/log₂4, 그룹 IDCG=3+2/log₂3+2/log₂4. 순위 점수의 분모는 다르므로 doc nDCG와 group nDCG의 절대값을 서로 같은 척도의 개선으로 직접 뺄 필요가 없다. 같은 지표 내 팔 차이를 비교한다.

실행 결과, 각 언어 n=4 query, F=4 families. 4^4=256개의 순서 있는 family 복원표본을 전수 열거했고 선형 분위수 보간 95% 구간을 계산했다. 모든 지표는 0~1이며 CI는 H−B0 차이의 표본 분포에 대한 예시이다. (소표본이므로 일반적 95% coverage의 실증 보증 아님.)

| lang | qrels/metric@3 | B0 평균 | H 평균 | Δ | Δ percentile CI |
|---|---|---:|---:|---:|---|
| ko | full doc Recall | .625000 | .687500 | +.062500 | [-.125000,.250000] |
| ko | full doc nDCG | .792425 | .957575 | +.165151 | [.022219,.276767] |
| ko | full group Recall | .833333 | .583333 | -.250000 | [-.500000,.000000] |
| ko | full group nDCG | .887441 | .712676 | -.174766 | [-.334836,-.049766] |
| ko | biased doc Recall | .500000 | 1.000000 | +.500000 | [.500000,.500000] |
| ko | biased doc nDCG | .556574 | 1.000000 | +.443426 | [.386853,.556574] |
| en | full doc Recall | .562500 | .687500 | +.125000 | [-.125000,.250000] |
| en | full doc nDCG | .776767 | .930808 | +.154041 | [.000000,.308082] |
| en | full group Recall | .666667 | .666667 | .000000 | [-.500000,.500000] |
| en | full group nDCG | .779977 | .772629 | -.007348 | [-.317301,.309953] |
| en | biased doc Recall | .625000 | .875000 | +.250000 | [-.250000,.500000] |
| en | biased doc nDCG | .653287 | .903287 | +.250000 | [-.193426,.556574] |

이 표의 핵심 반례: 한국어 full doc nDCG는 양의 구간을 가지지만 group nDCG는 음의 구간을 가진다. 편향 qrels에서는 H의 한국어 Recall이 1이고 CI 폭도 0인데 독립 근거 회수는 나빠졌다. 즉, **높은 점수 + 좁은 CI만으로 평가가 유효하다는 주장 자체를 반박하는 구성적 예**다. 영어 그룹 회수의 점 차이는 0이지만 CI가 넓어 비열등 또는 동등을 증명하지 않는다. 반대로 실제 사용자가 번역본 접근을 중시하거나 B/C가 정말 같은 근거의 재복제였다면 문서 점수가 목적과 맞을 수 있다. 그 여부를 판정자가 별도 확인해야 한다.

재현 코드(JavaScript, 외부 패키지 불필요, Node.js 등에서 실행 가능). 아래 로직을 실제 계산에 사용했고 표는 소수 여섯 자리 반올림이다. 도구의 Python 세션 한도 오류로 실행 언어를 JS로 변경했다.

~~~javascript
const g={A:3,T:3,B:2,C:2,X:0};
const group={A:"A",T:"A",B:"B",C:"C",X:"X"};
const doc=Object.fromEntries(Object.keys(g).map(x=>[x,x]));
const partial={A:3,T:3,X:0};
const rows={
  ko:[["A B C","A T X"],["B A C","A T B"],
      ["A B X","A T B"],["A C X","A T C"]],
  en:[["A B X","A T B"],["A T X","A B C"],
      ["A C B","A T X"],["B A X","A T B"]]
};
function metric(s,q,h) {
  const ids=s.split(" ").slice(0,3);
  const rel=new Set(Object.keys(q).filter(x=>q[x]>=2).map(x=>h[x]));
  const found=new Set(ids.filter(x=>q[x]>=2).map(x=>h[x]));
  const best={},seen=new Set();
  let dcg=0;
  for (const x of Object.keys(q))
    best[h[x]]=Math.max(best[h[x]]||0,q[x]);
  ids.forEach((x,i)=>{
    if(!seen.has(h[x])) dcg+=(q[x]||0)/Math.log2(i+2);
    seen.add(h[x]);
  });
  const idcg=Object.values(best).sort((a,b)=>b-a).slice(0,3)
    .reduce((z,x,i)=>z+x/Math.log2(i+2),0);
  return [found.size/rel.size,dcg/idcg];
}
const mean=a=>a.reduce((x,y)=>x+y,0)/a.length;
function quant(a,p){
  a.sort((x,y)=>x-y);
  const i=(a.length-1)*p,j=Math.floor(i);
  return a[j]+(i-j)*(a[Math.min(j+1,a.length-1)]-a[j]);
}
for(const [lang,r] of Object.entries(rows)){
  for(const [label,q,h] of [
    ["full_doc",g,doc],["full_group",g,group],["biased_doc",partial,doc]
  ]){
    for(let j=0;j<2;j++){
      const a=r.map(x=>metric(x[0],q,h)[j]);
      const b=r.map(x=>metric(x[1],q,h)[j]);
      const d=b.map((x,i)=>x-a[i]),bs=[];
      for(let i=0;i<256;i++){
        bs.push(mean([0,1,2,3].map(k=>d[(i>>(2*k))&3])));
      }
      console.log(lang,label,j,mean(a),mean(b),mean(d),
        quant(bs,.025),quant(bs,.975));
    }
  }
}
~~~

별도 복제 공격 시험(제안): A의 동일 content 복제본을 더해 raw doc nDCG가 커져도 독립 증거 coverage가 커지지 않는지를 확인하고, 다음으로 T에만 새 경계조건을 추가하여 지나친 group merge가 올바른 정보까지 누락시키는지 확인한다. 판정자는 문서·실험 그룹 및 주장 조건을 독립적으로 라벨링한다. 이 둘은 별도 시험으로 fixture 수치와 혼합하지 않는다. 실제 라이브러리 원시 실행 파일 및 실측 CI는 not found.

### 5.4 실패 선언/반대 결론 채택 기준

아래는 사전 등록할 제안이며 기존 보고서의 수치 마진을 승인된 정책이라고 간주하지 않는다.

| 관찰 | 결론/판정 |
|---|---|
| raw document Recall/nDCG만 상승하고 독립 근거·조건 회수 감소 | 실용 개선 주장 기각, 복제 및 그룹 정의 감사 |
| 새 qrels 심사 후 승자 역전 또는 top-k 미판정 다수 | 기존 점수에 근거한 승격 무효/보류, 양 팔 재평가 |
| 무작위 query split만 개선되고 family hold-out에서는 효과 없음/역전 | 새로운 질문 일반화 주장 기각 또는 보류; 반복 질의 효용은 별도 유지 |
| ko/en/mix 중 한 층에서 악화 | 전체 평균으로 은폐하지 않음; 해당 층과 목적에 제한된 결론 |
| 전수 또는 깊은 pool에서도 H−B0 차이가 0 부근이며 CI가 마진을 교차 | 개선 근거 부족. 비열등을 입증하지 않았으며 동일 효과라고 선언하지 않음 |
| 독립 qrels와 충분한 가족에서 상한이 사전 비열등 마진 −δ보다 낮음 | 해당 지표에서 실용 열화의 증거 |
| 지표가 상승해도 미래 revision, 잘못된 단위/분모, 미해결 확정 판정 증가 | 검색 개선과 승인/의사결정 개선 분리. 자동 승격 금지 또는 조사 후 보류 |
| gain, τ, 중복 그룹 합리적 변형에 따라 순위가 역전 | 단일 승자 판정 보류; 목적별 trade-off로 보고 |
| 실제 조사 비용과 지연이 증가하고 사용자가 필요한 독립 근거는 같음 | 더 단순한 baseline을 유지하는 것이 타당할 수 있음 |

마진 δ, 주 지표 및 공동 판단 기준을 정하는 프로젝트 직접 근거는 not found. 효과가 사전 허용 범위 안에서 일정하고 사람 판단으로도 충분 근거가 회수되며 안전 조건도 충족할 때에만 반대 가설을 기각한다. 복잡한 시스템이 더 낫다고 전제하지 않는다.

## 6. 조사 공백과 수행상 한계

| 찾으려 한 증거 | 결과 |
|---|---|
| K103 한·영 기술 보고서·버전 그래프의 실제 baseline/후보 run, 독립 raw qrels, claim–evidence 판정, CI | not found |
| 동일 pair를 독립된 이중언어 현장 전문가가 복수 심사한 공개 통합 corpus 및 언어별 일치도 | not found |
| 한국어/영어 번역·혼용 및 조건부/과거 버전 질의에 대한 MiLQ와 동일 설계의 직접 수치 | not found |
| 한 source에서 인용된 보고서 다수와 실제 독립 관측을 자동 분리할 보편 임계값·오류율 | not found |
| K103에서 topic-family 누출로 인한 인과적인 점수 증가폭 | not found |
| Recall/nDCG 차이가 실제 현장 결정 시간/비용/위험과 연결되는 효용 함수 및 합격 마진 | not found |
| 공개 자료의 모든 원문 재배포 가능 여부와 K103 사용 승인 | not found; 데이터별 별도 이용 조건 확인 필요 |
| 모든 상충 연구를 검토한 체계적 문헌고찰/메타분석 | not found; 이번 조사에서 수행하지 않음 |

수행상 공개: 일반 보고서 원문을 GitHub에서 읽고, 중복 재현·누출·범위 불일치·편향 지표·언어 혼용을 우선했다. MiLQ 및 SciFact-Open의 주요 표는 PDF 페이지 이미지와 본문을 대조했다. 중복 연구 PDF 페이지 이미지 요청은 캐시 오류였으므로 저자 공개 원문 텍스트 표를 사용했다. 일부 ELRA 배포 페이지와 IEEE/Microsoft 원문 재열기에도 오류가 있어 배포기관 검색 결과, 저자 공개 초록/원문 및 DOI를 이용했다. 논문마다 전부를 다운로드해 독립 원실험을 재현한 것은 아니다. 공개 자료를 직접 다운로드하여 모델을 학습/검색시키는 작업을 이번에 수행하지 않았으며, 인공 순위의 JS 산술 계산만 실행하였다. 실제 판정자와 검색기 결과 없는 상태에서 설계 및 fixture의 수치/라벨을 임의로 설정했다. 사용자 승인 전 임계값 또는 정책 채택으로 기록하지 않는다.

## 7. 반대 관점이 바꾸는 것 → 원출처 (최종 추적 표)

| ID | 우리 경우에 바뀌는 평가/결정 | 원출처 URL |
|---|---|---|
| C01 | 번역·복제 때문에 raw nDCG가 올라가는지 반드시 시험; 같은 내용/같은 실험/다른 주장 그룹을 분리 | https://doi.org/10.1007/978-3-030-45442-5_2 ; https://downloads.webis.de/publications/papers/froebe_2020a.pdf ; https://doi.org/10.1145/1099554.1099733 |
| C02 | 미판정 제외·bpref·nDCG′도 편향 pool의 보증이 아님; Judged@k, 재심사 및 풀 제거 실험을 추가 | https://doi.org/10.1007/s10791-008-9059-7 ; https://doi.org/10.2197/ipsjjip.17.156 ; https://www.nist.gov/publications/bias-and-limits-pooling-large-collections |
| C03 | 가족 단위 hold-out 및 seen-family 별도 패널; 누출 발견을 실제 효과량으로 오독하지 않기 | https://doi.org/10.1007/978-3-031-20643-6_11 ; https://arxiv.org/abs/2206.14759 |
| C04 | ko/en/mix와 질의 언어×문서 언어를 분리; lexical+번역을 강한 기준으로 남김 | https://aclanthology.org/2025.emnlp-main.1153.pdf ; https://catalogue.elda.org/en-us/repository/browse/ELRA-E0047/ ; https://aclanthology.org/2024.mrl-1.23/ |
| C05 | 주제 소속 라벨, 실제 의미 관련성, 독립 인적 판정을 구별; 공개 다언어 수치를 그대로 외삽 금지 | https://arxiv.org/abs/2311.01870 ; https://huggingface.co/datasets/unimelb-nlp/Multi-EuP ; https://research.nii.ac.jp/ntcir/permission/ntcir-6/perm-en-CLIR.html ; https://neuclir.github.io/2023 |
| C06 | 출처 원문·조건·단위·비교군·범위가 맞아야 claim 승격; 반박 및 insufficient를 별도 평가 | https://aclanthology.org/2022.findings-emnlp.347.pdf ; https://github.com/dwadden/scifact-open |
| C07 | 작성자/과업 전문가/비전문가 차이를 감사하고 두 독립 raw 판정·불일치 원장 보존 | https://doi.org/10.1145/1390334.1390447 ; https://doi.org/10.1177/001316446002000104 |
| C08 | gain, cutoff, τ, group 정의에 따른 역전 민감도를 제시하고 nDCG를 실제 효용과 동일시하지 않음 | https://doi.org/10.1109/ACCESS.2021.3116857 ; https://doi.org/10.1109/ACCESS.2022.3211668 ; https://doi.org/10.1145/582415.582418 |
| C09 | paired family CI는 표본 불확실성만 나타냄; 작은 표본/낮은 성능/편향에 대한 별도 실패 판정 | https://www.nist.gov/publications/computing-confidence-intervals-common-ir-measures ; https://doi.org/10.1145/3331184.3331259 ; https://arxiv.org/abs/1905.11096 |
| C10 | 공개 자료의 라이선스·raw 판정 범위·재사용 여부를 확인하고, 실제 한·영 기술 보고서에는 자체 독립 held-out 판정집을 구축 | https://research.nii.ac.jp/ntcir/permission/ntcir-6/perm-en-CLIR.html ; https://catalogue.elra.info/en-us/repository/browse/ELRA-E0037/ ; https://aclanthology.org/2023.tacl-1.63/ ; https://aclanthology.org/2022.findings-emnlp.347/ |
