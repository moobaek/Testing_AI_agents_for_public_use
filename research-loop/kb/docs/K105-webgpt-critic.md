---
id: K105-webgpt-critic
question_id: K105
domain: knowledge-retrieval
source: webgpt-critic
title: 옛 용어의 단방향 검색 확장이 정밀도에 미치는 영향
origin: platform_all/factory_automation_mvp_web/tools/claude-dev/v321-decisions/DECISIONS.md — 한쪽 방향 동의어 표의 허용 표기 제외 결정
---
# K105 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# K105 비판적 연구 보고서 — 비대칭 동의어 확장은 언제 실패하고, 언제 채택하지 말아야 하는가

- 조사 기준일: 2026-11-29 (한국 시간)
- 시각: 반대 증거, 무효 효과, 적용 범위 밖의 실패, 재현성, 평가 오류.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/K105/webgpt.md (master, 583줄, blob f36b86ebd7b1365cc44d442a0dd183aa7c8b2a70). GitHub 플러그인으로 열람했다. 기존 보고서는 SKOS, SNOMED CT, HGNC, MeSH, Elasticsearch, 통계 번역, TREC Genomics, UQV100, SciFact, 방향별 검색 계약과 가상 예제를 이미 다루므로, 이번 보고서는 그 설명을 반복하기보다 별도의 실패 문헌과 반증 실험에 집중한다.
- 조사 방법: Deep Research 미사용. 일반 웹 검색으로 IR 원 논문, 연구기관 자료, 저자 기술보고서, 평가 컬렉션 운영기관과 공개 구현의 정정 기록을 확인했다. 일부 PDF 화면 확인과 원문 접속은 실패하여 검색 가능한 논문 텍스트 또는 출판사 초록에 한정했다. 체계적 문헌고찰이나 메타분석은 아니다.
- 판정: **[확립]** 수학적 성질 또는 명시된 표준/기관 규칙. **[실증·조건부]** 특정 데이터에서 직접 관찰한 결과. **[관행]** 공개 시스템이 사용하는 구현. **[논쟁/미검증]** 일반화나 인과적 해석이 아직 검증되지 않음. **[제안]** 우리 프로젝트에 대한 검증 계약·설계. **not found** = 이번 조사에서 요구 조건을 충족하는 근거를 확보하지 못했다는 뜻이지 부재의 증명이 아니다.
- 가정: 한영 연구 도서관은 원문, 보고서 관점, 결정 그래프의 버전, 구용어·현행 용어 및 주장 상태를 유지할 수 있다. 내부 검색 로그, 실제 코퍼스, 독립 전문가의 qrels는 이번 과제에 제공되지 않았다. 실제 독립 평가와 수학적으로 구성한 반례를 엄격하게 분리한다.

## 0. 요약 — 반대 측 결론

**비대칭 확장이라는 기능의 존재는 타당하지만, 구→정식 자동 확장과 정식→구 제한이라는 정책을 기본값으로 채택할 충분한 직접 실증은 not found.** 기존 검색의 질이 높고 질의가 상세하다면 무확장이 이길 수 있다. 정식 용어의 과거 실험 근거를 찾아야 한다면 오히려 정식→구 확장을 더 강하게 해야 할 수 있다. 모호한 약어의 경우 방향보다 의미 판별이 효과의 대부분을 설명할 수 있다.

서로 다른 연구가 가리키는 위험을 구분해야 한다.

| 반대 증거 | 관측 결과 | 우리에게 반증하는 주장 |
|---|---|---|
| Voorhees (1994), SIGIR | 상세 질의에서는 사람이 확장 개념을 골라도 개선이 미미했고 자동 선택은 악화 가능 | 정교한 사전이면 항상 도움이 된다 |
| Cronen-Townsend, Zhou, Croft (2004), CIIR TR IR-338 | 확장 여부 선택 규칙도 일부 컬렉션에서 전부 확장보다 나빴다 | 문맥·점수 게이트가 언제나 손실을 줄인다 |
| Weller 외 (2024), Findings EACL | 강한 검색기에서 생성 확장이 오히려 순위 품질을 낮추는 경향 | 확장 효과가 검색기의 기존 성능과 독립적이다 |
| Chen, Liu, Friedman (2005), Bioinformatics | 유전자 별칭을 포함하면 모호성이 크게 늘었다 | 승인된 사전의 모든 별칭은 안전하다 |
| Buckley 외 (2007), ACM TOIS | 작은 풀은 원 질의 제목 단어를 포함한 관련 문서에 편향될 수 있다 | 기존 qrels로 새 별칭 검색을 공정하게 평가할 수 있다 |
| Wadden 외 (2022), Findings EMNLP | 대규모 과학 근거 컬렉션으로 전이하면서 F1 하락 및 범위 불일치 관찰 | 관련 문서를 회수하면 주장 검증도 잘된다 |

출처 순서대로: https://www.iro.umontreal.ca/~nie/IFT6255/voorhees-94.pdf ; https://ciir.cs.umass.edu/pubfiles/ir-338.pdf ; https://aclanthology.org/2024.findings-eacl.134/ ; https://doi.org/10.1093/bioinformatics/bth496 ; https://www.nist.gov/publications/bias-and-limits-pooling-large-collections ; https://aclanthology.org/2022.findings-emnlp.347/

중요한 구별: 위 연구들은 각각 어휘 확장, 통계적 확장, 생성 확장, 개체 식별, 관련성 평가 또는 주장 검증에 관한 근거이다. 이들이 우리 K105의 비대칭 규칙 자체를 독립적으로 기각하거나 입증한 것은 아니다. 이 보고서는 그 실패 조건을 내부 시험에 옮기는 것이다.

## 1. (a) 무엇이 실패했다고 말할 것인가

### 1.1 관측 단위와 결정 시점

[제안] 검색 정책의 효과는 사전 등록 건수나 번역 정확도가 아니라 동일한 정보 요구에서 달라진 검색 결과로 정의한다. 사전에는 관계가 존재하더라도 실제 질의에서 그 관계를 활성화할 필요가 없을 수 있다.

| 관측 단위 | 기록해야 할 키 | 독립 판정·분모 | 대표 실패 |
|---|---|---|---|
| 방향 규칙 발동 | original term, candidate term, concept, language, scope, rule version, as-of | 의미와 조건 보존을 판정한 발동 건수 | 의미 변경을 단순 개명으로 처리 |
| 짝지은 정보 요구 | need_id, old/canonical, KR/EN, historical/current | 독립 검토로 같은 요구임이 확인된 쌍 수 | 구 표현과 현행 표현의 질문 자체가 다름 |
| 질의–문서 | query_id, doc_id, doc_version | 문서별 relevant/nonrelevant/unjudged | 검색 모델 결과를 그대로 정답으로 씀 |
| 주장–근거 | claim_id/version, evidence span, source/version, condition, polarity | 지지·반박·범위 제한·불충분으로 사람이 검토한 근거 쌍 수 | 단순 용어 일치로 근거를 승인 |
| 발동의 사용자 비용 | need_id, arm, top-k, review seconds | 판단 시간(초), 실제 검토 문서 수(건) | 후보는 늘지만 중요한 원문은 뒤로 밀림 |

결정 시각 T의 정보 집합 I_T에는 원 질의, 사용자가 명시한 대상·시점·조건·언어, 현재 이용 권한, T까지 공개·승인된 사전/문서/그래프와 검색 단계에서 실제 접근 가능한 통계만 넣는다. 시험의 정답지, 이후 채택된 용어, 미래 문서와 나중에 판명된 오류는 게이트 입력에서 배제한다. 현대 사전을 이용한 과거 문헌 회고 검색과 당시 지식 상태 재현은 서로 다른 요구로 등록한다. 동적 시험 컬렉션에서 문서 및 판정 시점의 혼동이 실제 문제가 된 사례는 NIST TREC-COVID의 Chronological qrels와 Cumulative qrels 설명에 있다. https://ir.nist.gov/trec-covid/data.html

### 1.2 방향성·의미·검색 효과를 분리한 반증 대상

[제안] q의 원표기를 t, 확장표기를 u, 질의 문맥을 x, 사전 버전을 v라 하자. A(t,u|x,v)는 확장 발동의 0/1 결정, w(t,u|x,v)는 확장 가중치(무차원)다. 비교 대상은 같은 의미를 표현하는 방향이 다른 질의이다. 서로 다른 정보 요구까지 방향성 효과로 합산하지 않는다.

검증하고 싶은 것은 단지 A(t,u)와 A(u,t)가 다르다는 사실이 아니라, 그런 차이가 동일 예산의 대칭 문맥 제어 대비 실질적인 개선을 만든다는 것이다. 반대 가설은 다음과 같다.

- H0a: 방향 없이 의미·조건만 제어하면 충분하다.
- H0b: 안정적인 concept ID로 원문과 색인에 올바르게 연결했다면 질의 확장은 중복이다.
- H0c: 현행 문서 중심의 작은 컬렉션에서 좋은 검색기는 추가 확장 없이도 필요한 문서를 찾는다.
- H0d: 역사 문헌을 찾을 때는 정식→구 확장을 억제하는 정책이 반대로 손해를 낸다.
- H0e: 문서 P/R의 개선이 있어도 근거·결정 판정은 악화될 수 있다.

이 가설들은 사전 판정 계약을 위한 제안이다. 선택적 확장 및 과학 근거 평가의 실패 선례: https://ciir.cs.umass.edu/pubfiles/ir-338.pdf ; https://aclanthology.org/2022.findings-emnlp.347/

## 2. (b) 표준적 방법과 그 숨은 전제

### 2.1 폐기·변경 명칭: 문자열의 역사 방향과 의미의 동일성을 혼동하지 말 것

[확립·기관 규칙] WHO는 2020-02-11에 질병 COVID-19와 원인 바이러스 SARS-CoV-2의 명칭이 각각 공식화되었다고 설명한다. 2019 novel coronavirus는 바이러스의 이전 명칭이며 질병명과 바이러스명은 다른 개체이다. 공식 명명 이전 자료는 혼란 방지에 필요한 경우가 아니면 갱신하지 않는다는 안내도 있다. https://www.who.int/emergencies/diseases/novel-coronavirus-2019/technical-guidance/naming-the-coronavirus-disease-%28COVID-2019%29-and-the-virus-that-causes-it

[실증·관행] HGNC의 2020 개정 지침은 스프레드시트의 자동 날짜 변환 및 일반 단어와의 충돌을 피하기 위해 SEPT1→SEPTIN1, MARCH1→MARCHF1, WARS→WARS1 등 실제 개명을 기록한다. 같은 승인 기호가 다른 유전자를 뜻하는 문헌도 있을 수 있어 안정 ID를 함께 사용하는 것을 권고한다. 기존 기호가 이전 기호 필드에 남으므로 스프레드시트 오염이 과거 필드에는 여전히 발생한다. 출처: Bruford 외(2020), Nature Genetics, Guidelines for human gene nomenclature, https://pmc.ncbi.nlm.nih.gov/articles/PMC7494048/ ; HGNC FAQ https://hgnc.genenames.org/help/faq/ ; HGNC/VGNC 2021 리소스 논문 https://doi.org/10.1093/nar/gkaa980

[제안] 우리 시스템의 결론은 오히려 개명을 무조건 한쪽으로 축소하지 말라는 것이다. 용어 사건을 다음 구조로 분리한다.

| 관계 | 사례 및 실패 | 허용되는 검색 동작 |
|---|---|---|
| 정확한 동일 개념의 개명 | 과거 문서 원문이 그대로 남음 | 두 방향을 비교; 구표기 역사 문서 별도 회수 |
| 표기가 바뀌었지만 과거 의미가 복수 | 구 기호가 다른 대상에도 사용 | 개체·시기·정의로 판별하고 보류 가능 |
| 다른 개체의 관련 관계 | 바이러스와 질병처럼 관련되지만 동의어 아님 | 관계 검색 후보로 표시하되 대체 금지 |
| 의미 분할·병합 | 이전 정의가 현행 하나의 개념과 일치하지 않음 | 관계 방향·이력·범위를 보존; 자동 동치 금지 |
| 역사 시점에 아직 현행명이 없었음 | 나중에 생긴 사전으로 옛 검색을 재현 | 회고 모드에서만 사용, 당시 모드에서 금지 |

표는 설계안. 기존 보고서에서 이미 검토한 SKOS 및 SNOMED CT의 관계 구분을 전제로 하되 실증적 검색 우월성을 부여하지 않는다. https://www.w3.org/TR/skos-reference/ ; https://docs.snomed.org/snomed-ct-specifications/snomed-ct-release-file-specification/reference-set-release-file-specification/5.2-reference-set-types/5.2.1-content-reference-sets/5.2.1.4-association-reference-set/5.2.5.1-historical-association-reference-sets

### 2.2 약어 확장: 정확한 사전도 낮은 정밀도를 만들 수 있다

[실증·조건부] Chen, Liu, Friedman(2005; 온라인 2004), Bioinformatics 21(2), 248–256은 진핵생물 명명 체계를 비교했다. 대소문자를 보존한 공식 기호의 종 내부 모호성은 낮았으나, 종 사이 모호성은 높고 동의어를 포함하면 종 내부 모호성이 크게 증가했다. 자세한 수치는 3절. https://doi.org/10.1093/bioinformatics/bth496

[관행·한계] Schuemie(2010; 온라인 2009), Bioinformatics 26(1), 147–148의 GeneE는 모호한 유전자 기호를 문맥 키워드와 AND로 묶고 다른 별칭은 OR로 검색한다. PubMed의 자동 확장이 정밀도를 낮춘다는 저자의 관찰 때문에 명시 필드를 사용한다. 실제 프로젝트에서 긴 OR 질의는 검색 엔진 길이 제한에 맞추어 일부 이름을 제거할 수도 있다. 따라서 동의어 사전의 포함 관계가 검색 결과 포함 관계를 보장하지 않는다. https://doi.org/10.1093/bioinformatics/btp597 ; https://academic.oup.com/bioinformatics/article/26/1/147/181050

[제안] 안전성 측정은 다음과 같이 방향별 모호성 오탐률을 분리한다.

$$
FAR_{d,h} = \frac{N_{wrong,d,h}}{N_{auto,d,h}},\quad
Cov_{d,h}=\frac{N_{auto,d,h}}{N_{eligible,d,h}}.
$$

d는 old→canonical 또는 canonical→old 방향, h는 동일 개명/다의 약어/분할 등 층이다. N_wrong은 독립 검토에서 의미 또는 조건을 바꾼 자동 확장 건수, N_auto는 판정 완료된 자동 확장 건수, N_eligible은 판정 대상 전체 적격 건수다. 단위는 건/건(0~1). 분모 0이면 NA. 모든 자동 발동이 사람 판단을 받지 못했다면 미판정 건수와 판정 선택 편향을 별도 보고한다. 게이트를 극단적으로 닫아 FAR=0만 만드는 것은 성공이 아니다. Cov와 누락된 관련 문서를 함께 본다. 방향별 안전 임계값의 공개 표준 또는 제조 분야 실증은 not found.

### 2.3 어휘가 맞아도 순위가 깨지는 이유 — 수학적 반례

[확립: 정의와 대수] 원 질의의 검색 집합 B, 관련 문서 집합 R, 순수 OR 추가로 새로 찾은 집합 E(기존 B와 겹치지 않음)를 놓자. n=|B|, e=|E|, t=|B∩R|, r=|E∩R|, M=|R| 모두 문서 수(건), n,e,M>0.

$$
P_B=t/n,\qquad P_{B\cup E}=(t+r)/(n+e)
$$

$$
\Delta P=\frac{e}{n+e}\left(\frac{r}{e}-\frac{t}{n}\right),\qquad
\Delta Recall=r/M.
$$

따라서 전체 집합을 OR로 넓힐 때 재현율은 감소하지 않지만, 새 문서의 관련 문서 비율 r/e가 기존 정밀도보다 낮으면 정밀도는 반드시 떨어진다. r=0이면 재현율은 개선되지 않고 기존에 TP가 있으면 정밀도는 낮아진다. 이 성질은 완전 정답지와 원 결과 보존, 무제한 집합이라는 가정에 한한다. 관련성 지표의 정의 출처: Manning, Raghavan, Schütze(2008), Introduction to Information Retrieval, https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html ; 위 차분식은 직접 유도.

실제로 사용자가 k개만 검토한다면 다른 식이 적용된다. 두 시스템이 반환한 top-k를 L_B, L_A라 하고, D^-=(L_B\L_A), D^+=(L_A\L_B), a=|D^+∩R|, b=|D^-∩R|로 정의한다. 부족한 결과는 빈 순위(비관련)로 처리하여 분모를 k로 고정한다.

$$
\Delta P@k=(a-b)/k,\qquad \Delta Recall@k=(a-b)/M.
$$

새 후보 전체에 관련 문서가 있어도 top-k에 들어오지 못하면 a=0이다. 기존 관련 문서가 밀려나면 두 지표 모두 악화될 수 있다. 역으로 불필요한 별칭 제한은 b를 늘릴 수 있다. 실제 순위에서 어떤 방향이 더 좋은지는 코퍼스 분포와 정보 요구에 의존한다. 이 수학은 BM25의 특정 점수식에 종속되지 않는다.

[제안] 검색 결과 변동 감시에는 Jaccard 거리와 검색기별 원질의 대비 손실을 사용한다.

$$
D_J=1-\frac{|L_B\cap L_A|}{|L_B\cup L_A|}.
$$

분모는 두 결과의 합집합 문서 수, 값은 무차원. 결과가 둘 다 비어 있으면 NA로 처리한다. 높은 D_J는 결과 변화를 알려줄 뿐 의미 왜곡이라는 증거는 아니다. 특히 구용어로만 검색하던 사용자의 정식 문헌 회수가 성공하면 겹침이 낮을 수도 있다. 실제 문서 ID 겹침이나 순위 모델 비교로 나쁜 확장을 예측하려 했지만 좋은 확장과 나쁜 확장의 값이 중첩된 사례: Cronen-Townsend 외(2004), CIIR 기술보고서 IR-338 §3.2, https://ciir.cs.umass.edu/pubfiles/ir-338.pdf

### 2.4 고정 게이트가 실패하는 이유

[실증·조건부] Cronen-Townsend 외(2004)의 선택적 확장 연구는 원 검색과 확장 검색의 순위 결과에서 언어모델을 추정하고 성능 저하 가능성을 탐지한다. 제안은 합리적이지만 일부 컬렉션에서는 게이트로 인해 전부 확장하는 경우보다 낮은 MAP가 나왔다. 연구의 Table 1 임계값은 시험 집합의 전체 관련성 정보를 활용해 추정했다. 이는 실제 운영에서 보지 못할 정답을 이용한 분석 상한과 엄격한 전향 시험을 구분해야 한다는 사례다. 출처: https://ciir.cs.umass.edu/pubfiles/ir-338.pdf ; 학회 발표 짧은 논문 Cronen-Townsend, Zhou, Croft(2004), CIKM, 236–237, https://doi.org/10.1145/1031171.1031220 ; 기술보고서 목록 https://ciir-publications.cs.umass.edu/search_authors_results.php?fname=Steve&id=2031&lname=Cronen-Townsend

[제안] 기존 사전과 검색 후보를 사용한 게이트의 이익을 비용으로 정의한다. 임계값을 학습할 때는 훈련 집합만 사용한다.

$$
\Delta U(q)=v_R\Delta Recall@k(q)+v_P\Delta P@k(q)-c_W W(q)-c_L\Delta L(q).
$$

v_R,v_P는 0~1 검색 지표에 부여한 사전 합의 효용 가중치, W는 잘못된 근거/조건/판정 연결의 발생 건수, c_W는 건당 효용 손실, L은 지연(초), c_L은 초당 손실이다. U는 내부 효용 단위. 안전성 위반은 가중 평균으로 상쇄하지 않고 독립 차단 기준으로 둘 수 있다. 가능한 선택은 무확장/대칭/비대칭/확장 보류이다. 효용 계수는 프로젝트 사용자 검토로 정할 값으로 외부 표준값 not found.

### 2.5 한영 번역: 번역 방향과 역사 방향을 따로 실험할 것

[실증·조건부] Seo, Kim, Rim, Myaeng(2005), Information Processing & Management 41(3), 507–522는 영어→한국어 질의 번역의 복수 번역 후보 모호성을 연구했다. 개별 단어 단위의 선택 대신 전체 번역 조합을 검토하는 접근이다. https://doi.org/10.1016/j.ipm.2004.06.011

Lee, Kageura, Choi(2004), Information Processing & Management 40(1), 145–159는 한국어/일본어→영어 사전 번역 후 검색된 문서의 클러스터를 이용해 재순위화했다. 이 연구의 이득은 모호성 해소 없는 번역 질의 대비 성능 향상으로 보고되었으며, 폐기 용어의 단방향 확장을 시험한 것이 아니다. https://www.sciencedirect.com/science/article/abs/pii/S0306457303000281 ; https://kci.go.kr/kciportal/landing/article.kci?arti_id=ART001183140

[제안] 언어 L_q, L_d와 역사 방향 d를 교차한 별도 층을 구성한다. 예: 한국어 구용어→영어 현행 용어의 성과와 영어 구용어→한국어 현행 용어의 성과를 합치지 않는다. 단일 사전 조회로 여러 언어 후보가 생기더라도 다단계 경로(t→u→v)를 자동 동치로 간주하지 않는다. 국문 형태소 분석, 띄어쓰기 및 영문 약어의 대소문자 처리가 확장과 함께 변경되면 효과 분리가 불가능하므로 분석기·토크나이저는 비교군에서 고정한다.

## 3. (c) 실제 수치 — 부정적 효과, 무효 효과, 그리고 전이의 한계

### 3.1 확장 방식의 반례

| 연구 / 조건 | 기준값과 실패 또는 상반된 결과 | 지표·해석 제한 | 원문 |
|---|---|---|---|
| Ellen M. Voorhees(1994), SIGIR, 61–69 | 상세 질의에서 사람이 고른 WordNet 개념 확장도 효과 미미. 짧은 질의의 수동 선택은 개선 가능하나 자동 선택은 악화 가능 | 일반 TREC, 당시 어휘 사전과 벡터 검색. 동일 기술 용어의 방향별 P/R은 not found | https://www.iro.umontreal.ca/~nie/IFT6255/voorhees-94.pdf ; https://doi.org/10.1007/978-1-4471-2099-5_7 |
| Cronen-Townsend 외(2004), IR-338 Table 1, TREC 7 topic 351–400 | 모든 질의 relevance model MAP 0.2524; clarity 0.2229; overlap 0.2005; model comparison 0.2212; 사후 완전 선택 상한 0.2711 | MAP, 50개 주제. 게이트가 모두 확장하는 기준보다 나쁨. 상한은 정답을 아는 비현실적 선택 | https://ciir.cs.umass.edu/pubfiles/ir-338.pdf |
| 같은 연구, TREC 6 topic 301–350 | 전부 확장 0.2013; clarity 0.2168; overlap 0.2141; model comparison 0.2115; 완전 선택 0.2468 | 같은 기법이 다른 50개 주제에서는 개선. 임계값 전이 불확실 | https://ciir.cs.umass.edu/pubfiles/ir-338.pdf |
| Weller, Lo, Wadden, Lawrie, Van Durme, Cohan, Soldaini(2024), Findings EACL, Table 1 | DL Track 2019에서 DPR 무확장 nDCG@10=38.4, 질의 확장 +6.6점; BM25 51.2, 질의 확장 −4.0점; MonoT5-Large 72.2, 질의 확장 −4.0점, 문서 확장 −1.8점 | 점수는 0~100 환산 nDCG@10의 절대 차이. 질의 확장은 Q-LM PRF, 단순 동의어 OR 실험 아님 | https://aclanthology.org/2024.findings-eacl.134.pdf |
| 같은 연구, FiQA | BM25 23.6, 질의 확장 +4.5점; MonoT5-Large 42.8, 질의 확장 −2.3점 | 동일 모델군의 도메인 변화 및 기존 검색 성능의 영향. 특정 문턱값 일반화 금지 | https://aclanthology.org/2024.findings-eacl.134.pdf |

Weller 외의 총 비교는 11가지 확장 기법, 12개 데이터셋, 24개 검색 모델이다. 기본 성능과 확장 개선량 사이의 부정적 연관성을 관찰했다. 이 관계를 인과 법칙이나 모든 강한 검색기의 실패로 읽으면 안 된다. 기본 점수가 높은 모델은 개선 여지가 작다는 천장효과도 별도 검토할 필요가 있다. 방향별 사전 동의어만의 결과는 not found. https://aclanthology.org/2024.findings-eacl.134/

[확립: 지표 정의] MAP와 nDCG는 정밀도 P 또는 재현율 R의 절대값과 다르다.

$$
AP(q)=\frac{1}{M_q}\sum_{i=1}^{n} P@i(q)\,y_i,\qquad MAP=\frac{1}{Q}\sum_q AP(q).
$$

M_q는 정답지의 관련 문서 수, y_i는 i번째 반환 문서의 이진 관련성, n은 평가하는 반환 목록 길이, Q는 유효 질의 수. 모든 지표 무차원. M_q=0인 질의는 사전 규약에 따라 제외하거나 별도 집계한다.

$$
DCG@k=\sum_{i=1}^{k}\frac{2^{g_i}-1}{\log_2(i+1)},\qquad nDCG@k=DCG@k/IDCG@k.
$$

g_i는 i번째 문서의 관련성 등급, IDCG는 같은 정답지를 이상적으로 정렬한 DCG. 이 식은 명시적 구현 선택이며 평가 패키지의 gain 정의가 다를 수 있으므로 실험에서는 버전을 고정한다. 0~1 무차원이며 100을 곱해 점수로 표기할 수 있다. IDCG=0은 사전 정책에 따라 별도 처리한다. 참고: https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-ranked-retrieval-results-1.html ; https://aclanthology.org/2024.findings-eacl.134.pdf

### 3.2 약어·한영 변환: 숫자의 분모를 혼용하면 안 된다

Chen 외(2005)의 초록에서 확인한 수치:

| 측정 | 관측값 | 분모 및 조건 |
|---|---:|---|
| 공식 기호 종 내부 모호성 | 0.02% | 대소문자 보존 공식 기호의 사전 수준 충돌 비율 |
| 일반 영어 단어와 모호성 | 0.57% | 같은 공식 기호 집합과 영어 단어의 충돌 |
| 의학 용어와 모호성 | 1.01% | 같은 공식 기호 집합과 의학 용어의 충돌 |
| 종 사이 모호성 | 14.20% | 여러 생물 종의 기호 간 충돌 |
| 문자열 검색 후 올바르게 찾은 마우스 유전자 중 다른 유전자명과 모호한 비율 | 85.1% | 21개 생물의 어휘 자원과 마우스 관련 초록 45,000개; 대소문자 무시, 영어 단어와 같은 기호 제외 |
| 영어 단어와 겹치는 이름을 다시 포함했을 때 추가 검출 | 233% | 이전 검출 발생 건수 대비 추가 gene instance; 추가분 대부분 오탐이라고 보고 |

출처: Lifeng Chen, Hongfang Liu, Carol Friedman(2005), Bioinformatics, https://pubmed.ncbi.nlm.nih.gov/15333458/ ; https://doi.org/10.1093/bioinformatics/bth496 . 원문 접속 제한으로 초록에 표시된 비율만 인용한다. 각 사전 충돌 분자의 절대 건수와 정확한 표별 집계는 not found. 마지막 두 값은 검색 시스템 P/R이 아니라 개체명 식별 결과다. 모호한 85.1%를 오탐률 85.1%로 읽으면 틀린다. 이 수치를 우리 제조 약어에 적용할 근거도 not found.

[실증·조건부] Lee 외(2004)의 한국어→영어 CLIR에서 모호성 해소 없는 번역 질의 대비 클러스터 방식 성능 향상이 벡터 모델 39.41%, 확률 모델 36.79%로 보고되었다. 초록 확인에 한정되므로 이 수치를 precision 또는 recall의 퍼센트포인트로 변환하지 않는다. 상대 성능 향상이며 절대 기준값, 구↔정식 방향별 분모 및 제조 문서 전이값은 not found. https://kci.go.kr/kciportal/landing/article.kci?arti_id=ART001183140 ; https://www.sciencedirect.com/science/article/abs/pii/S0306457303000281

### 3.3 실제 재현 작업에서도 평가가 깨진다

[실증·조건부 / 정정 기록] Mekonnen, Li, Tang, Lupart, de Rijke(2026), SIGIR Reproducibility Track, 2994–3005, Lost in Decoding?는 PAG 생성형 검색의 재현과 질의 교란을 조사했다. 저자 공개 저장소에 RQ2 평가 경로가 검증된 기본 재현과 달랐고 출력 경로 재사용 문제도 있었다는 정정이 올라와 있다. 수정 후 TREC-DL 2019의 clean nDCG@10 0.7003, synonym replacement 평균 0.5745(표준편차 0.0316), Recall@10 clean 0.2650, 교란 평균 0.2049(표준편차 0.0145)이다. TREC-DL 2020에서는 각각 nDCG@10 0.7021→0.5592, Recall@10 0.2370→0.1894. 다섯 교란 시드에 대한 평균이며 동일한 조건에서 재디코딩한 비교다. 정정은 출판본의 오류에 대한 저자 공개 기록이지 별도의 독립 검증이 아니다. 또한 동의어 치환 교란이지 비대칭 검색 확장의 시험이 아니다. 출처: https://doi.org/10.1145/3805712.3808567 ; https://github.com/kidist-amde/lost-in-decoding

우리 사례에 대한 제안: 후보 사전 버전, query_id, arm, corpus_hash, engine_version, 실행 seed와 결과 경로를 불변 키로 관리하고 다른 실험 팔의 출력 파일을 절대 재사용하지 않는다. 시드 제어 불가능한 모델은 반복 실행 변동을 보고한다. K105 그 자체의 독립 재현 실패 논문과 재현 성공/실패율은 not found.

### 3.4 관련 문서 회수와 주장 검증의 분리 — 대규모 검증의 실패

[실증·조건부] Wadden, Lo, Kuehl, Cohan, Beltagy, Wang, Hajishirzi(2022), Findings EMNLP, 4719–4734의 SciFact-Open은 약 50만 초록에서 기존 작은 컬렉션에 개발된 모델을 평가했고 적어도 15 F1점 하락을 보고했다. Table 4a의 206개 evidence-containing abstract–claim pair(ECAP) 중 범위 일치 115건, 근거가 더 좁음 53건, 더 넓음 18건, 밀접하지만 범위가 다름 20건이다. 불일치는 91/206≈44.2%이다. 이 수치는 주석된 ECAP 표본에서의 비율이며 모든 과학 주장이나 우리 문서에 대한 발생률이 아니다. 출처: https://aclanthology.org/2022.findings-emnlp.347.pdf ; https://aclanthology.org/2022.findings-emnlp.347/

[실증·조건부] Weller, Lawrie, Van Durme(2024), EACL, NevIR는 부정 여부만 다른 문서 쌍의 순위를 시험하여 많은 신경 검색 모델이 무작위 순위 수준 또는 그보다 낮은 결과를 보였다고 보고했다. 검색기 구조에 따라 결과가 달랐다. 이는 용어가 맞아도 부정·조건을 반대로 읽을 수 있다는 별도 스트레스 테스트의 선례다. https://aclanthology.org/2024.eacl-long.139/

[제안] 아래는 내부 기술 문장에 대한 합성 반례이지 실제 프로젝트 결정이 아니다.

- 주장: 특정 정책은 총비용을 줄인다.
- 근거 A: 특정 판·특정 시드에서는 비용이 줄었다.
- 근거 B: 다른 판에서는 비용이 늘었다.
- 근거 C: 이전 버전에서만 성립하며 현행 버전에는 적용 불가.
- 근거 D: 비용이 아닌 정시율이 상승했다.
- 근거 E: 효과의 부호가 미결정이라는 검토 결과.

A~E는 모두 같은 용어를 포함할 수 있으나 원 주장에 동일한 지지를 제공하지 않는다. 근거 A를 일반 명제의 지지로 자동 승격하거나 E를 효과가 없다는 증명으로 기록하면 실패이다.

엄격한 근거 회수에서는 정답 쌍 집합 E*의 요소를 (claim_version, source_version, span_id, condition_id, stance)로 식별한다.

$$
P_E=\frac{|\widehat E\cap E^*|}{|\widehat E|},\quad R_E=\frac{|\widehat E\cap E^*|}{|E^*|},\quad F1_E=\frac{2P_E R_E}{P_E+R_E}.
$$

분모는 각각 반환 및 정답 근거 쌍 수(건), 값은 무차원. 두 값의 합이 0이면 F1=0, 해당 집합이 비었으면 보류·무근거 판정에 대한 별도 지표를 사용한다. 위의 조건·버전 포함은 내부 제안이다. 반대 증거 회수율도 지지 근거와 별도로 계산한다. 동일 보고서가 여러 개 복제되어 있는 경우에는 원 출처·실험 ID를 묶어 복제 문서가 표본 수를 부풀리지 않게 한다.

## 4. (d) 공개 검증 자료 — 무엇이 없고 무엇을 대신 쓸 수 있는가

### 4.1 자료의 실제 기능과 권리

| 자료 | 독립 검증에 제공하는 것 | 접근 조건·한계 | 출처 |
|---|---|---|---|
| TREC-COVID Complete / Chronological qrels | 50개 주제, 69,318개 수동 관련성 판단, 시점별 문서 집합과 qrels. 같은 주제의 keyword query/question/narrative | NIST 자료 무료 접근, CORD-19 원문은 데이터 마이닝 라이선스 및 개별 논문 권리 확인. 주제 단위 관련성이지 모든 구명/정식명 별도 독립 판정 아님 | https://ir.nist.gov/trec-covid/data.html ; https://ir.nist.gov/trec-covid/about.html ; https://doi.org/10.1016/j.jbi.2021.103865 ; https://github.com/allenai/cord19/blob/master/LICENSE |
| NTCIR-5 CLIR | 한·영·중·일 병렬 주제 50개, 각 문서 언어별 관련성 판정; rigid/relaxed qrels | 과제 데이터 다운로드, 문서 데이터는 연구 목적 신청 및 이용계약, 비용 무료. 2000~2001년 뉴스 코퍼스이지 제조 기술 문서 아님. 역사명 방향 주석 없음. 공식 BLIR 표에는 K→E가 있지만 E→K 전용 조합은 나열되지 않으므로 별도 평가 설계 필요 | https://research.nii.ac.jp/ntcir/permission/ntcir-5/perm-en-CLIR.html ; https://www.nii.ac.jp/dsc/idr/en/ntcir/ntcir-taskdata.html |
| SciFact-Open | 과학 주장–근거의 독립 주석과 부분적 범위 일치 사례, 약 50만 초록 평가; 재현 스크립트 및 예측 공개 | README의 데이터 다운로드 및 평가 스크립트 제공. 코드/데이터/초록 각각의 포괄적 상업 재배포 허용 조건은 not found; 원 자료의 권리를 별도 확인해야 함. 역사명 짝 쿼리 없음 | https://github.com/dwadden/scifact-open ; https://aclanthology.org/2022.findings-emnlp.347/ |
| WHO 공식 명명·HGNC 개정 지침 | 검증된 이전 표기와 새 표기의 실재 사례 및 관계 타입 | 공개 열람. 자체적으로 query–document qrels는 제공하지 않음. 재배포 허용 조건은 별도 확인 | https://www.who.int/emergencies/diseases/novel-coronavirus-2019/technical-guidance/naming-the-coronavirus-disease-%28COVID-2019%29-and-the-virus-that-causes-it ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7494048/ |
| NevIR | 부정의 최소 차이 문서 쌍을 구분하는 검색 스트레스 시험 | 논문 공개, 별도 배포 라이선스 확인 필요. 폐기명·정식명 짝과 제조 코퍼스의 독립 판정은 없음 | https://aclanthology.org/2024.eacl-long.139/ |

TREC-COVID 연구자: Roberts, Alam, Bedrick, Demner-Fushman, Lo, Soboroff, Voorhees, Wang, Hersh(2021), Journal of Biomedical Informatics 121:103865. https://doi.org/10.1016/j.jbi.2021.103865 . NTCIR 데이터 이용 신청과 문서별 조건은 기관의 공식 문서가 우선한다. 공개 다운로드 가능하다는 이유로 자유로운 재배포를 가정하지 않는다.

### 4.2 가장 가까운 실제 역사 용어 자료와 반례 쌍

TREC-COVID에서 실제 topic 25의 keyword query는 coronavirus biomarkers이고 question에는 2019-nCoV infection의 중증 경과를 예측하는 biomarker가 등장한다. 이 두 필드는 같은 정보 요구의 다른 상세 수준으로 제공되었지만, 구/정식 명칭만 교체한 엄격한 최소쌍은 아니다. 출처: https://www.jmir.org/2021/9/e30161/ (Table 1); https://ir.nist.gov/trec-covid/round5.html

다음은 공식 명명 및 원주제에서 유도한 **새 시험 후보**다. 이 표현의 실제 독립 쌍 판단은 아직 수행되지 않았다.

| ID | 구표기 질의 | 현행표기 질의 | 판정·사용법 |
|---|---|---|---|
| COVID-25 | biomarkers predicting severe clinical course of 2019-nCoV infection | biomarkers predicting severe clinical course of SARS-CoV-2 infection | 같은 조건과 범위가 유지되는지 두 평가자가 확인한 후 topic 25 qrels 재사용 가능성을 검토. 기존 주제의 모든 관련 문서가 양 표현에서 여전히 관련이라고 단정 금지 |
| COVID-25-KR | 2019 신종 코로나바이러스 감염 중증 경과 예측 생체표지자 | SARS-CoV-2 감염 중증 경과 예측 생체표지자 | 새 국문 표현, 독립 의미 판정 필요; 영문 qrels를 자동 승계하지 않음 |
| COVID-neg | SARS-CoV-2 infection | COVID-19 disease | 바이러스/질병 개체 차이를 검토할 음성 대조, 엄격한 동일 개념 쌍 아님 |
| HGNC-W | WARS | WARS1 | 실제 명칭 변경이나 일반 단어 충돌; 관련 문서 독립 qrels는 not found |
| HGNC-S | SEPT1 | SEPTIN1 | 개명·스프레드시트 변환 위험; 실제 관련 문서 쌍 정답지는 not found |

명칭 근거: https://www.who.int/emergencies/diseases/novel-coronavirus-2019/technical-guidance/naming-the-coronavirus-disease-%28COVID-2019%29-and-the-virus-that-causes-it ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7494048/ . 원 TREC 주제와 qrels 제공: https://ir.nist.gov/trec-covid/data.html

요청된 모든 조건, 즉 기술 문서에서 공식 폐기명과 현행명이 각각 명시된 쌍, 양쪽 정보 요구의 동일성 검토, 쌍별 독립 관련성 판단, 양방향 비대칭/대칭 결과, 주장–근거의 조건 및 버전까지 갖춘 공개 자료는 **not found**. 위 자료들은 쪼개진 검증 요소를 제공할 뿐 하나의 완성형 K105 벤치마크가 아니다.

### 4.3 미판정 문서를 비관련으로 간주하면 신규 확장이 불리해질 수 있다

[실증·조건부] Buckley와 Voorhees(2004), SIGIR, Retrieval Evaluation with Incomplete Information은 관련성 판단이 크게 불완전해질 때 기존 지표가 안정적이지 않다는 것을 보여주고 더 견고한 지표를 제안했다. Buckley, Dimmick, Soboroff, Voorhees(2007), ACM Transactions on Information Systems, Bias and the Limits of Pooling for Large Collections는 풀 크기가 전체 문서 수에 비해 작아질 경우 주제 제목에 포함된 어휘가 있는 문서의 판정이 유리해질 수 있음을 보고했다. https://www.nist.gov/publications/retrieval-evaluation-incomplete-information ; https://www.nist.gov/publications/bias-and-limits-pooling-large-collections

[확립: 대수] top-k에서 이미 관련으로 판정된 문서 a건, 미판정 u건이라면 실제 P@k는 완전한 추가 판단 전에는 다음 경계 내에 있다(이진 관련성, 기판정 오류 없음).

$$
a/k\ \le P@k\ \le (a+u)/k.
$$

두 팔의 차분 경계는

$$
\frac{a_A-a_B-u_B}{k}\ \le \Delta P@k\ \le \frac{a_A+u_A-a_B}{k}.
$$

모두 문서 건수/순위 슬롯 수. 겹치는 미판정 문서에 동일 판단을 적용하면 더 좁은 경계를 구할 수 있어 이 식은 보수적이다. 전체 관련 문서 수 M을 알지 못하면 전체 재현율의 참값을 이 식만으로 얻을 수 없다. qrels에 알려진 M_j에 대한 Recall@k를 보고할 때는 known-relevant recall임을 명시한다.

TREC-COVID의 chronological qrels는 이후 판단에서 얻은 관련성 정보를 포함할 수 있고, 문서가 개정·제거·재식별될 수 있다는 설명이 있다. 시간 순서 연구에서 이 qrels를 결과 평가에 쓰는 것과 당시 검색 알고리즘 입력으로 쓰는 것을 구분해야 한다. https://ir.nist.gov/trec-covid/data.html

[제안] 모든 팔의 상위 결과 합집합과 비검색 문서의 표본을 방법을 모르는 별도 평가자에게 섞어 제공한다. 언어별 판단 능력과 전문 지식을 확보하고 두 사람의 판정이 다른 경우 제3자가 조정한다. 기존 qrels가 새 팔의 결과를 미판정으로 표시하면 미판정률 U@k=u/k를 보고한다. 미판정이 높은 팔을 자동 기각하지 않고 추가 판단 이후 같은 봉인된 qrels로 모든 팔을 재평가한다.

## 5. (e) 재현 가능한 실패 실험 — 직접 실행한 합성 단위 시험

### 5.1 실험 목적과 고정 조건

이 절은 기존 K105 보고서의 가상 집합 시험을 그대로 복사하지 않는다. **전체 집합의 성공이 고정된 검토 깊이에서는 실패할 수 있다는 별도 반례**와 개발 게이트의 역전 사례를 계산한다. 입력과 코드로 재현 가능하나, 사람 독립 정답지에 대한 외부 실증은 아니다.

O=구용어, C=현행 용어. 각 문서에는 문자열 O 또는 C 또는 어느 것도 없음(-), 게이트 단서 g(1/0), 관련성 y(1/0)가 있다. 질의는 동일 정보 요구에 대해 O, C 각각 한 건. DEV와 TEST의 O/C는 실제로는 다른 개념 계열로 간주한다. TEST는 정책 변경 없이 실행하는 합성 보류 사례이다. 6문서씩, 각 관련 4문서. 분리된 실제 개발·검증 집합의 통계적 대리물이 아니라 정책의 논리적 한계를 보여주기 위해 구성했다.

| split | ID | term | g | y | 사례 설명 |
|---|---|---|---:|---:|---|
| DEV | d1 | O | 0 | 0 | 다른 의미의 구표기 |
| DEV | d2 | O | 1 | 1 | 단서 있는 역사 근거 |
| DEV | d3 | O | 1 | 1 | 단서 있는 역사 근거 |
| DEV | d4 | C | 1 | 1 | 현행 근거 |
| DEV | d5 | C | 1 | 1 | 현행 근거 |
| DEV | d6 | - | 0 | 0 | 무관 |
| TEST | t1 | O | 0 | 1 | 과거 문서에 단서가 생략됨 |
| TEST | t2 | O | 0 | 1 | 다른 언어 또는 표기로 단서가 없음 |
| TEST | t3 | O | 1 | 0 | 문맥 단서는 있지만 다른 의미 |
| TEST | t4 | C | 1 | 1 | 현행 근거 |
| TEST | t5 | C | 1 | 1 | 현행 근거 |
| TEST | t6 | O | 0 | 0 | 무관 |

고정 팔:

- B: 무확장, 원 문자열만 조회.
- S: 대칭 OR 확장, 원 문자열 보존.
- U: O→C만 허용하는 단방향 확장.
- A: O→C 무조건 허용, C→O는 g=1인 문서에만 허용하는 비대칭 확장.
- G: 양방향에서 확장으로 추가되는 문서에 g=1을 요구하는 대칭 문맥 게이트.

모든 팔에서 원 문자열 점수 2, 추가 문자열 점수 1, 미검색 0, 동률은 ID 오름차순이다. 이 단순 점수는 실험을 투명하게 하기 위한 고안이며 BM25나 신경 검색기의 실측 점수가 아니다. 전체 반환 집합 P, R 및 고정 k=4에서 P@4, R@4를 계산한다. 4개 미만 반환 시 P@4 분모는 4, 전체 정밀도 분모는 실제 반환 수다.

### 5.2 재현 코드

아래 Python 3 코드는 외부 패키지나 데이터 없이 실행 가능하다. 동일 입력·규칙의 JS 계산을 실제 실행하여 아래 수치와 일치함을 확인했다. Python 코드 자체는 실행한 JS와 같은 알고리즘을 옮겨 적은 것으로 Python 실행까지 했다고 주장하지 않는다.

~~~python
data = {
    "DEV": [
        ("d1", "O", 0, 0), ("d2", "O", 1, 1),
        ("d3", "O", 1, 1), ("d4", "C", 1, 1),
        ("d5", "C", 1, 1), ("d6", "-", 0, 0)
    ],
    "TEST": [
        ("t1", "O", 0, 1), ("t2", "O", 0, 1),
        ("t3", "O", 1, 0), ("t4", "C", 1, 1),
        ("t5", "C", 1, 1), ("t6", "O", 0, 0)
    ]
}

def score(term, g, q, arm):
    if term == q:
        return 2
    if term == "-" or arm == "B":
        return 0
    if arm == "U" and q == "C":
        return 0
    if (arm == "G" or (arm == "A" and q == "C")) and not g:
        return 0
    return 1

for split, docs in data.items():
    M = sum(d[3] for d in docs)
    for q in ("O", "C"):
        for arm in ("B", "S", "U", "A", "G"):
            ranked = [(score(t,g,q,arm),i,y) for i,t,g,y in docs]
            ranked = sorted((z for z in ranked if z[0] > 0),
                            key=lambda z: (-z[0],z[1]))
            tp = sum(z[2] for z in ranked)
            tp4 = sum(z[2] for z in ranked[:4])
            print(split,q,arm,[z[1] for z in ranked],
                  tp, len(ranked), M,
                  round(100*tp/len(ranked),2) if ranked else None,
                  round(100*tp/M,2), 25*tp4, 100*tp4/M)
~~~

### 5.3 직접 계산 결과

단위 %, Δ는 퍼센트포인트. TP/N은 전체 관련 반환 수/전체 반환 수(건). 모든 행의 전체 관련 문서 분모 M=4건, P@4 분모 4.

| Split | 질의 방향 | 팔 | 전체 순위 | TP/N | P | R | P@4 | R@4 |
|---|---|---|---|---:|---:|---:|---:|---:|
| DEV | 구→정식 | B | d1 d2 d3 | 2/3 | 66.67 | 50 | 50 | 50 |
| DEV | 구→정식 | S/U/A/G 각각 | d1 d2 d3 d4 d5 | 4/5 | 80 | 100 | 75 | 75 |
| DEV | 정식→구 | B/U 각각 | d4 d5 | 2/2 | 100 | 50 | 50 | 50 |
| DEV | 정식→구 | S | d4 d5 d1 d2 d3 | 4/5 | 80 | 100 | 75 | 75 |
| DEV | 정식→구 | A/G 각각 | d4 d5 d2 d3 | 4/4 | 100 | 100 | 100 | 100 |
| TEST | 구→정식 | B | t1 t2 t3 t6 | 2/4 | 50 | 50 | 50 | 50 |
| TEST | 구→정식 | S/U/A/G 각각 | t1 t2 t3 t6 t4 t5 | 4/6 | 66.67 | 100 | 50 | 50 |
| TEST | 정식→구 | B/U 각각 | t4 t5 | 2/2 | 100 | 50 | 50 | 50 |
| TEST | 정식→구 | S | t4 t5 t1 t2 t3 t6 | 4/6 | 66.67 | 100 | 100 | 100 |
| TEST | 정식→구 | A/G 각각 | t4 t5 t3 | 2/3 | 66.67 | 50 | 50 | 50 |

| split/방향 | A−B ΔP/ΔR | A−B ΔP@4/ΔR@4 | A−S ΔP/ΔR | A−S ΔP@4/ΔR@4 |
|---|---:|---:|---:|---:|
| DEV 구→정식 | +13.33/+50 | +25/+25 | 0/0 | 0/0 |
| DEV 정식→구 | 0/+50 | +50/+50 | +20/0 | +25/+25 |
| TEST 구→정식 | +16.67/+50 | 0/0 | 0/0 | 0/0 |
| TEST 정식→구 | −33.33/0 | 0/0 | 0/−50 | −50/−50 |

모든 행에서 A−G의 네 지표 차이는 0이다. 이 구성에서는 현행 표기가 모호하지 않아 대칭 문맥 게이트와 비대칭 게이트가 같은 결과를 만든다. 따라서 개발 데이터에서 좋아 보이는 A의 효과를 방향 자체의 장점으로 귀속할 수 없다.

실패 해석:

1. TEST 구→정식에서 전체 R이 50→100%로 상승했지만 top-4 R은 50% 그대로이다. 관련 문서 두 개가 5~6위에 있어 사용자가 4개만 검토한다면 추가 근거를 전혀 얻지 못한다.
2. TEST 정식→구에서 A의 역방향 게이트는 t1/t2를 놓치고 t3만 추가한다. B보다 전체 정밀도는 33.33pp 감소하고 재현율은 그대로다.
3. 같은 보류 사례에서 대칭 S는 top-4 P/R 모두 100%로 A의 50%를 지배한다. 원래부터 정확한 두 문서 뒤에 필요한 역사 문서를 먼저 회수했기 때문이다. S의 전체 정밀도는 66.67%로 A와 동일해, 전체 정밀도 증가라는 주장도 성립하지 않는다.
4. DEV에서 완벽해 보이는 게이트의 성능이 TEST에서 뒤집힌 것은 문맥 단서의 분포가 달라졌기 때문이다. 이것은 연구자가 만들어 넣은 반례로, 실제 현장에서 그런 분포가 발생할 빈도는 not found.

외부 근거와 수치를 혼합하지 않는다. 실험 데이터·순위·수치는 이 절에서 모두 제공한 합성 입력에서 직접 도출했다. 지표의 표준적 정의 참고: https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html

## 6. 공개 자료에서 실제로 재현하려면 — 미실행 외부 평가 명세

[제안] 5절은 반증 가능한 기작에 대한 단위 시험이다. 정책을 채택하려면 최소한 아래의 실제 평가를 완료해야 한다. 이번 조사에서는 외부 대형 코퍼스 색인, 실험 팔 전체 검색 실행, 내부 독립 전문가 재주석을 수행하지 않았다. 해당 성능값은 not found.

### 6.1 데이터 및 실험팔

1. TREC-COVID Complete의 원문(2020-07-16 snapshot), 50개 주제, cumulative qrels를 동일 버전으로 내려받고 해시를 저장한다. 동적 실험은 round별 문서와 판정 버전을 사용한다. https://ir.nist.gov/trec-covid/data.html
2. 별도 명명 사전에서 실제 구명–현행명 관계를 검토한다. topic 25는 보류 후보로 선택할 수 있다. 다만 다른 주제에도 동일 COVID 명칭 계열이 사용되므로 명칭 계열의 일반화를 시험하는 경우 코로나 관련 계열 전체를 동일 split에 묶고 다른 질병/개명 계열을 확보해야 한다. topic 25 하나를 떼어 완전 독립 용어 보류라고 부르지 않는다. 자료 부족이면 외부 검증을 미결정으로 표시한다.
3. 각 원주제마다 정보 요구, 필수 조건, 개체, 시점, 긍정/부정, old/canonical과 KR/EN 변형을 전문가가 사전에 검토한다. 동의하지 않은 쌍은 제외하되 제외율 및 이유를 보고한다. 평가자는 검색 결과를 보기 전에 쌍의 동등성을 판단한다.
4. 비교군은 B, S, U, A, G, N(동일 개념의 concept ID 색인, 별도 질의 확장 없음), R(현재 운영하는 강한 하이브리드 검색, 별도 확장 없음). 가능한 경우 각 검색기 구조별로 동일한 팔을 반복한다. N은 새 의미 판별 비용과 색인 비용을 따로 기록한다. 어떤 팔도 실제 qrels의 문서 ID를 쿼리 확장에 사용하지 않는다.
5. 후보 수, top-k, BM25/embedding/reranker 설정, 필드 가중치, 입력 길이 제한, 동률 규칙 및 지연 예산을 고정한다. 게이트가 문서 본문을 읽을 때 필요한 후보 검색 횟수도 비용에 넣는다. A가 S보다 더 많은 후보 평가를 받는다면 방향의 순수 효과와 추가 비용을 분리한다.
6. 기존 qrels의 모든 미판정 문서는 미판정으로 유지한다. 양방향 및 모든 팔의 상위 결과 합집합을 독립 평가자에게 숨김 조건에서 판단받아 고정된 qrels를 만들고 동일 정답지로 모든 결과를 평가한다.
7. 추가로 NTCIR-5 CLIR의 주제와 rigid/relaxed 판정으로 한영 방향 변화에 민감한지 확인한다. 언어 효과는 역사 용어 효과와 별도로 보고한다. https://research.nii.ac.jp/ntcir/permission/ntcir-5/perm-en-CLIR.html
8. SciFact-Open 및 내부 결정 그래프의 claim–evidence 쌍에서 지지/반박 및 범위 일치, 문서 버전, 판단 상태를 독립 평가한다. https://github.com/dwadden/scifact-open

### 6.2 출력 계약 및 평가 방식

저장할 최소 파일 형식(이 보고서 내 제안이며 별도 저장소 파일을 생성하지 않는다):

~~~text
queries.tsv: need_id, qid, split, term_family, direction, language,
             corpus_asof, dictionary_version, intent, query_text
rules.tsv: rule_id, source_term, target_term, concept_id, relation,
           validity_from, validity_to, context_gate, confidence
qrels.tsv: qid, doc_id, doc_version, relevance, assessor_id, adjudication
run.tsv: qid, arm, doc_id, doc_version, rank, score, latency_ms, run_id
evidence_qrels.tsv: claim_id, claim_version, source_id, source_version,
                    span_id, condition_id, stance, assessor_id
~~~

각 정보 요구 i와 방향 d에서의 지표 M_{i,d}에 대해 팔 A와 비교군 X의 짝차이를 계산한다.

$$
\bar\Delta_{d}(A,X)=\frac{1}{n_d}\sum_{i=1}^{n_d}\left(M_{i,d}^{A}-M_{i,d}^{X}\right).
$$

n_d는 방향 d에서 유효한 독립 정보 요구 수, M은 P@k 또는 Recall@k(0~1). 100을 곱하면 pp. 양방향 같은 요구는 독립 표본으로 세지 않는다. 신뢰구간은 용어 계열 또는 정보 요구의 그룹을 묶어 paired bootstrap으로 추정하는 안을 제안한다. 독립 그룹이 너무 적으면 신뢰구간을 제시하더라도 통계적 판정을 보류한다.

방향 차이의 이득도 평가한다.

$$
I=(\bar U_{old}^{A}-\bar U_{old}^{G})-(\bar U_{canonical}^{A}-\bar U_{canonical}^{G}).
$$

U는 2.4절의 사전 합의 효용; I는 방향별 추가효과의 차이이지 I≠0만으로 A가 유용하다는 뜻은 아니다. 각각의 ΔU 및 P/R 제약을 함께 통과해야 한다. 다른 방향의 큰 개선으로 한쪽의 중요한 근거 누락을 상쇄하지 않는다.

평균 외에 하락 질의 비율을 기록한다.

$$
H_{d,\epsilon}=\frac{\sum_i \mathbf{1}[\Delta M_{i,d}<-\epsilon]}{n_d}.
$$

epsilon은 사전 지정한 실질적 악화 크기(무차원 지표 차이), 분모는 평가된 요구 수. 보고서 전체 평균이 좋아도 특정 용어군이 실패하는지를 확인한다. NIST Robust Retrieval Track의 저성능 질의 집중 평가가 선례이다. Voorhees(2005), NIST SP 500-261, https://www.nist.gov/publications/overview-trec-2004-robust-retrieval-track

### 6.3 귀무/반증 판정 계약

[제안] 임계값은 예시이며 사용자와 사전에 확정할 운영 계약이다. 독립 평가 전에 정하지 못했다면 탐색 결과로만 보고한다.

| 시험 | 채택을 막는 조건 | 판단 |
|---|---|---|
| 구→정식 개선 | 기준 B 대비 ΔRecall@k가 실질적으로 양수라는 증거 부족, 또는 허용 정밀도 손실 초과 | 무확장 또는 보류 우선 |
| 정식→구 제한 | 대칭 S 대비 역사 근거 Recall@k 손실이 허용 범위 초과, 특히 중요한 원 출처가 누락 | 제한 완화 또는 역사 모드 분리 |
| 방향성 자체의 부가가치 | 같은 비용의 G 또는 N이 A를 지배하거나 사전 설정한 효용 마진만큼 우월하지 않음 | 비대칭 설계 추가 복잡성 승인 불가 |
| 강한 기준선 R | 확장이 현재 강한 검색보다 낮은 P/R 또는 조건·근거 오류 증가 | 자동 확장 해제; 필요 질의만 실험 |
| 의미 안전성 | 승인되지 않은 개명, 조건, 부정, 버전 또는 주장 상태를 잘못 바꾼 자동 발동 관측 | 그 규칙 격리 및 사람 확인 |
| 미판정 편향 | 추가 판단 후 효과 방향이 달라지거나 미판정 경계가 0을 포함 | 결과 미결정, 풀 보강 |
| 반복 실험 | 코퍼스/룰 버전/출력 경로 불일치 또는 정답 누수 | 해당 실행 무효 |
| 통계적 불확실성 | 신뢰구간이 손실 한계 또는 최소 개선 한계를 가로지름 | 합격 아님; 실패 확정과도 구별 |

예시로 k=10, 허용 P 손실 2pp, 허용 역사 R 손실 5pp를 탐색 단계 이전에 정할 수 있지만 이는 표준 수치도 실제 프로젝트 결정도 아니다. 치명적 근거 누락의 허용치, 평균 효용, 검토 깊이 및 최소 표본 수는 not found. 합격이 입증되지 않은 것과 반대로 해롭다는 증거가 확보된 것을 분리한다. 무확장·대칭이 비대칭보다 나을 수 있다는 반증은 위 5절에서 논리적 반례로 직접 계산되었으나 내부 효과의 통계적 기각은 아직 이루어지지 않았다.

## 7. 프로젝트 적용 판단: 이번 시각이 바꾸는 것

[제안] 연구 도서관은 비대칭 확장 기능을 실험 가능한 플래그로 구현할 수 있지만 현재 단계에서 모든 구용어의 자동 정규화 또는 정식→구의 일괄 억제를 기본으로 두지 않는다. 같은 용어를 쓰는 보고서라도 찬성/반대/유보 관점, 원 출처, 판정 버전이 다르면 독립적인 탐색 가치가 있다. 문서 제목의 어휘 일치가 채택된 결정의 유효성과 같지 않으며, 새 근거가 과거의 미해결 주장을 자동 해결하는 것도 아니다.

추천 기본 동작: 원질의와 원문 보존 → 동일 개념의 정확한 매핑은 양방향 후보 → 문맥이 모호한 경우 확장 여부 보류 → 과거 근거 요청은 구표기 회수 허용 → 조건·버전·반증 상태는 별도 검증. 이 순서는 운영 정책의 제안이지 보편 최적 순서로 입증된 것은 아니다.

### 근거와 미확인 사항

- 제조·물류·공통 물리 한영 기술 보고서의 독립 구↔정식 질의–문서 쌍 qrels 및 직접 효과: not found.
- 폐기명·약어별 양방향 precision/recall의 보편 수치, 임계값, 확장 가중치 및 최적 후보 수: not found.
- 단순 개명, 의미 변경, 언어 방향, 문맥 게이트, 기존 검색 성능을 요인 분리한 내부 독립 재현 시험: not found.
- 이전 용어가 포함된 근거를 얼마나 자주 현행 용어가 놓치는지의 실제 비율: not found.
- 모든 공개 자료를 대상으로 새 paired query별 독립 사람 평가를 완료한 결과: not found.
- SciFact-Open의 각 파일에 관한 일괄 상업 재배포 허용: not found.
- 일부 논문은 초록/추출 텍스트까지만 확인했다. Voorhees PDF 및 CIIR 일부 표 화면 확인 실패, WHO 및 일부 출판사 직접 열기 제한을 기록한다. 수치는 확인 가능한 텍스트와 Weller 표 화면 등의 결과에 한정했다. 외부 전체 검색은 실행하지 않았으며 5절의 합성 반례만 직접 계산했다.

**최종 판정:** 이 시각은 비대칭 동의어 확장 기능 자체를 부정하지 않는다. 다만 그것이 우월하다는 기본 가정을 기각하고, 방향과 무관한 문맥 제어·개념 ID·무확장을 동등한 비교 후보로 올린다. 실증적으로 더 큰 위험은 용어가 바뀐 것보다 의미·범위·시점·근거가 바뀐 것을 같은 것으로 판단하는 데 있다.

## 8. 짧은 권고–출처 대응표

| ID | 이 시각이 우리 사례에서 바꾸는 것 | 출처 URL |
|---|---|---|
| K105-C01 | 상세 질의와 강한 현재 검색기에는 무확장 기준을 필수로 유지 | https://www.iro.umontreal.ca/~nie/IFT6255/voorhees-94.pdf ; https://aclanthology.org/2024.findings-eacl.134/ |
| K105-C02 | 모호성 게이트 효과와 방향 효과를 분리하고, 개발에서 정한 임계값을 보류 데이터에서 다시 맞추지 않음 | https://ciir.cs.umass.edu/pubfiles/ir-338.pdf ; https://doi.org/10.1145/1031171.1031220 |
| K105-C03 | 개명·관련 개체·부분 의미·다의 약어를 나누고 구명 삭제 금지 | https://www.who.int/emergencies/diseases/novel-coronavirus-2019/technical-guidance/naming-the-coronavirus-disease-%28COVID-2019%29-and-the-virus-that-causes-it ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7494048/ ; https://doi.org/10.1093/bioinformatics/bth496 |
| K105-C04 | 구→정식뿐 아니라 정식→구의 역사적 증거 누락을 독립 검증 | https://ir.nist.gov/trec-covid/data.html ; https://doi.org/10.1093/bioinformatics/btp597 |
| K105-C05 | 한영 번역 방향과 역사 방향을 교차하여 평가 | https://doi.org/10.1016/j.ipm.2004.06.011 ; https://research.nii.ac.jp/ntcir/permission/ntcir-5/perm-en-CLIR.html |
| K105-C06 | 전체 집합 P/R뿐 아니라 top-k P/R, 하락 질의 비율을 기록 | https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html ; https://www.nist.gov/publications/overview-trec-2004-robust-retrieval-track |
| K105-C07 | 원 질의 어휘 편향을 피하도록 신규 팔의 미판정 문서를 추가 독립 판단 | https://www.nist.gov/publications/retrieval-evaluation-incomplete-information ; https://www.nist.gov/publications/bias-and-limits-pooling-large-collections |
| K105-C08 | 원문·사전·판정 시점, 실행 경로와 버전 해시를 봉인 | https://ir.nist.gov/trec-covid/data.html ; https://github.com/kidist-amde/lost-in-decoding |
| K105-C09 | 주장–근거의 범위·부정·버전과 반대 근거 회수율을 검색 P/R과 별도 판정 | https://aclanthology.org/2022.findings-emnlp.347/ ; https://aclanthology.org/2024.eacl-long.139/ |
| K105-C10 | 실제 사람 판단 및 보류 집합에서 우월성 입증 전 자동 확장 승인을 보류 | https://ciir.cs.umass.edu/pubfiles/ir-338.pdf ; https://ir.nist.gov/trec-covid/data.html ; https://aclanthology.org/2024.findings-eacl.134/ |
