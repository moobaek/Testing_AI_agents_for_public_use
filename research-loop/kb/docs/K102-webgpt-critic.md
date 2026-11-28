---
id: K102-webgpt-critic
question_id: K102
domain: knowledge-retrieval
source: webgpt-critic
title: 관측 누락을 지식 그래프에 기록하는 방법
origin: platform_all/factory_automation_mvp_web/claude/backward-graph-ontology-mapping-20261128.md — 빠진 간선이 문서에만 존재
---
# K102 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# K102 비판 연구 보고서 — 누락 의심 관계를 개정 가능한 주장으로 저장하는 설계는 언제 실패하는가

작성일: 2026-11-29. 관점: 반대 증거, 부정·무효 결과, 재현 실패, 숨은 전제, 역결론이 성립하는 조건.

## 0. 판정 요약 — 기록할 수 있다는 사실과 기록하면 더 정확해진다는 명제를 분리

기존 일반 조사 원문(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/K102/webgpt.md)을 GitHub 플러그인으로 읽었다. 기존 보고서는 개방세계 의미론, 가설과 사실의 분리, TMS, PROV, nanopublication, AMIE, PU 학습, EMERGE, 의약 그래프, RECOVERY 예시와 평가 계획을 이미 다룬다. 이 글은 같은 내용을 다시 정리하지 않고, 그 권고의 실패 가능성을 새 1차 연구, 방법론 및 공개 자료로 집중 검토한다.

**판정: 누락 후보의 개정 가능성은 채택할 만한 안전 속성이나, 별도 주장 객체를 일괄 도입하는 것과 자동 승격의 타당성은 미입증이다.** 단순한 버전 관리형 사실·근거 장부가 같은 오류율을 달성하는 경우, 별도 가설 객체와 상태 기계의 추가 효익은 0일 수 있다. 오히려 미결 후보가 검색기, 추론기, 정책 실행기에 섞이거나 사람이 읽을 후보가 무한히 늘어나면 설계 목표와 반대 결과가 가능하다. 이는 아래 실패 연구를 근거로 한 K102의 검증 가설이지, 우리 시스템에서 이미 관측한 효과가 아니다.

| 쟁점 | 비판적 판정 | 출처 |
|---|---|---|
| 링크 예측 점수가 높으면 누락 관계가 사실일 가능성도 높다 | 반대 사례 있음. 역관계 누출, 개방세계 보정 실패 | Dettmers 등, AAAI 2018, https://arxiv.org/abs/1707.01476 ; Safavi 등, EMNLP 2020, https://aclanthology.org/2020.emnlp-main.667/ |
| 음성 정답을 깨끗하게 만들면 평가도 더 신뢰할 만하다 | 반드시 그렇지 않다. 음성을 지나치게 쉽게 만들면 평가 분포가 바뀐다 | Ben-Hur, Noble, BMC Bioinformatics 2006, https://doi.org/10.1186/1471-2105-7-S1-S2 |
| 출처를 링크하면 근거 기반 답변이 된다 | 반대 사례 있음. 근거 없는 분류기가 벤치마크에서 높은 점수를 받을 수 있다 | Schuster 등, EMNLP-IJCNLP 2019, https://aclanthology.org/D19-1341/ |
| 주장과 반대 근거를 저장하면 검색에서 구분한다 | 반대 사례 있음. 부정 대비 검색 과제에서 다수 모델이 무작위보다 낮은 점수를 기록 | Weller 등, EACL 2024, https://aclanthology.org/2024.eacl-long.139/ |
| 독립 후속 연구는 최초 결과의 효력을 항상 유지한다 | 반대 사례 있음. 원 연구보다 약해지는 효과와 재현 실패, 기준 의존적 재현 판정 | Camerer 등, Nature Human Behaviour 2018, https://doi.org/10.1038/s41562-018-0399-z |
| 별도 개정 가능 주장 객체가 강한 버전 장부보다 제조 연구 질의 오류를 줄인다 | 직접 독립 비교 및 효과 크기: not found | 검증할 K102 가설. 기존 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/K102/webgpt.md |

### 0.1 범위, 근거 등급, 조사 한계

- [확립]은 수학적 정의, 명시적 표준 또는 인용 논문에서 직접 확인한 결과를 의미한다. 해당 실험의 수치가 우리 분야에도 일반화됨을 뜻하지 않는다.
- [관행]은 공개 데이터와 연구에서 실제 사용하는 방법이다. [논쟁·한계]는 전제 의존적인 결론 또는 재현·이전이 미확인인 부분이다. [제안]은 이번 연구에서 선택한 설계 또는 시험이다.
- 연구 도서관은 한영 질의, 다수 보고서, 용어 버전, 조건부 규칙, 시뮬레이션 결정과 실험 근거를 함께 보관한다고 가정했다. 구체 스키마, 운영 승격 정책, 참값 및 비용 계약은 미확정으로 취급한다.
- 일반 채팅 검색으로 ACL Anthology, 출판사, 저자 공개 원문, PubMed, 공식 아카이브를 열어 대조했다. PDF 표·그림은 화면 확인도 시도했다. ConvE와 Safavi PDF의 스크린샷은 캐시 오류로 실패하여 추출 원문 표를 이용했고, NevIR 표와 Camerer 그림은 화면에서 확인했다. OSF 프로젝트 직접 열람은 403으로 제한되어 논문에 명시된 데이터 가용성 및 결과를 활용했다. 전수 검색, 메타분석, 대규모 원 실험 재훈련, 공개 데이터 ZIP 다운로드, 실제 시스템 독립 심사는 하지 않았다.
- 기존 보고서의 임상시험 소형 예제 대신, 독립 재현 연구의 공개 결과를 이용해 승격의 취소와 새 승격을 재생하는 반례 시험을 작성했다. 숫자는 아래 명시한 분모와 기준에만 해당한다. 독립 실험 결과와 독립적인 K102 평가 심사자 판정은 서로 다르다.
- 외부에 공개된 실제 그래프 스냅숏과 독립 후속 실험, 사전에 기록된 누락 의심 주장, 한국어·영어 query–document 및 claim–evidence 판정을 동시에 제공하는 제조 시뮬레이션 벤치마크: **not found**.

## 1. (a) 운영 정의의 반례: '누락'이라는 이름부터 검증하라

### 1.1 참인 관계, 기록된 관계, 관측 기회를 분해

[제안] 결정 시점 t에 후보 관계를 h=(s,r,o,c,v,d)로 정의한다. s와 o는 개체/값의 ID, r은 관계 유형, c는 적용 조건, v는 유효 구간, d는 정의·단위·규칙 버전이다. t는 시스템이 이용할 수 있었던 정보의 마감 시점이고, v는 대상 사건의 시간이다. 시뮬레이션 틱과 실제 UTC 기록 시각은 서로 다른 시간축으로 저장한다.

다음 변수는 모두 후보 관계 또는 검증 기회 i를 관찰 단위로 한다.

| 변수 | 의미 | 단위 |
|---|---|---|
| Y_i | 해당 조건·정의 아래 주장이 성립하는지, 이상적 이진 참값(1/0) | 무차원; 실제 접근 불가능할 수 있음 |
| O_i | 적격한 관측 또는 실험 기회가 있었는지(1/0) | 무차원 |
| M_i | 적격 근거를 실제 확보하고 심사했는지(1/0) | 무차원 |
| G_i | 승인 그래프에 해당 사실이 존재/도출되는지(1/0) | 무차원 |
| p_i | 후보 생성기가 낸 점수 또는 별도 보정 확률 | 점수는 모델 고유 단위, 확률은 [0,1] |
| a_i | 업무 결정: 미등록·검토·승격·보류·기각·철회 | 범주 |
| I_t | 당시 사용 가능했던 스냅숏, 원문 버전, 용어 사전, 모델, 규칙, 실험·센서 기록, 선택지, 승인 계약 | 버전·해시 집합 |

일반 조사에서 제안한 개방세계 구분은 유지하되, G_i=0인 상태를 그대로 후보 객체로 만들지 않는다. G_i=0에는 참인데 기록되지 않음, 다른 표현으로 이미 도출됨, 실제로 거짓임, 조건이 달라 부적용, 관측 기회가 없음, 문서 검색 실패 등이 섞여 있다. 후보 공간 자체를 정의하지 않으면 누락 건수의 분모도 정해지지 않는다. 결측에 강한 점식별 가정을 억지로 더하는 것보다 가능한 범위를 표시하는 접근의 근거: Charles F. Manski(2005), International Journal of Approximate Reasoning, https://doi.org/10.1016/j.ijar.2004.10.006 .

[제안] 미결 후보 등록의 최소 요건은 (1) 명시적 의미와 범위, (2) 당시 증거 또는 후보 발생 이유, (3) 대안 설명, (4) 무엇을 측정하면 판정할 수 있는지, (5) 질의·결정에 미칠 예상 영향이다. 미기록이라는 이유만으로 전체 개체 쌍을 등록하지 않는다. 전체 후보 개수에 대한 보편적 권장 상한 및 우리 도서관의 적정 후보 등록률: not found.

### 1.2 '질문에 답할 수 없다'를 물리 관계의 누락으로 잘못 기록하는 사례

다음은 우리 사례를 위한 반례 fixture이며 실측은 아니다.

| 질의 또는 관측 | 성급한 결론 | 먼저 검증해야 할 경쟁 설명 |
|---|---|---|
| 옛 용어로 검색했더니 결정→근거가 안 나옴 | 결정에 근거 없음 | 옛 정의·언어 매핑 오류, 인덱스 누락, 접근권한 차이 |
| 유지보수 후 특정 센서 이상이 사라짐 | 유지보수가 실제 원인을 해소 | 자연 종료, 다른 조치, 운영 상태 전환, 계측 변화 |
| 정책 A와 B의 한 판 결과가 비슷함 | 정책이 동등 | 시드 변동, 낮은 검정력, 미완료 주문 비용, 관심 효과 한계 미정 |
| 보고서 세 편이 같은 결론 | 독립 재현 세 건 | 한 실험·논문·로그를 반복 요약한 파생 보고서 |
| 후속 그래프에서 관계가 사라짐 | 거짓임이 입증됨 | 스키마 변경, 중복 병합, 증거 철회, 유효기간 종료, 단순 삭제 |
| 조건부 공정 규칙이 검색 결과 첫 줄에 등장 | 모든 공정에서 항상 성립 | 소재, 온도, 공정 버전, 장비 또는 모델 적용 한계 |

유사 오류의 외부 근거: Weller, Lawrie, Van Durme(2024, EACL)의 부정 검색 실패 https://aclanthology.org/2024.eacl-long.139/ ; Lipsitch, Tchetgen Tchetgen, Cohen(2010, Epidemiology)의 음성 대조와 교란 탐지 https://pubmed.ncbi.nlm.nih.gov/20335814/ ; Lakens(2017, Social Psychological and Personality Science)의 동등성 검정 https://doi.org/10.1177/1948550617697177 ; COPE Council(2025), https://doi.org/10.24318/cope.2019.1.4 .

### 1.3 결정 당시 정보와 미래 정보 누출의 공격 시험

[제안] 질의 q의 당시 답을 F(q,I_t)라 놓는다. 미래 정보 I_{t+k}를 주입한 뒤에도 이전 시점 재생은 다음 불변식을 만족해야 한다.

$$
F_{\mathrm{as\mbox{-}of}}(q,t;I_{t+k})=F(q,I_t).
$$

답뿐 아니라 사용 근거 ID, 문서·용어·규칙 버전도 비교한다. 현재 시점에서 과거를 정정하는 별도 모드는 이 불변식과 다르다. 사건 날짜가 t 이전이어도 논문 공개일·실제 수집일이 t 이후라면 당시 정보로 사용하지 않는다. 나중에 정제한 별칭 사전, 근거 요약문, 문서의 최신 개정본, 미래 그래프에서 계산한 임베딩도 동일한 누출 검사에 포함한다.

[관행] Gastinger 등(2024, NeurIPS Datasets and Benchmarks), TGB 2.0의 시간 순서 분할은 이런 시간 경계 시험의 인접 사례다. 단, 링크의 발생 시각이 근거의 관측 가능 시각과 같다는 보장은 없고, 모든 데이터가 실험으로 검증된 것은 아니다. https://proceedings.neurips.cc/paper_files/paper/2024/hash/fda026cf2423a01fcbcf1e1e43ee9a50-Abstract-Datasets_and_Benchmarks_Track.html ; https://tgb.complexdatalab.com/docs/dataset_overview/ .

## 2. (b) 표준 방법의 실패와 그 대안

### 2.1 실패 1: 역관계·중복 누출이 '지식 발견'을 가장한다

Toutanova, Chen(2015, ACL CVSC Workshop, pp.57–66)은 FB15K, WN18에서 단순 관측 특징의 놀라운 강점을 보였고 중복·역관계 제거 후 더 어려운 자료를 구성했다. https://aclanthology.org/W15-4007/ ; https://www.microsoft.com/en-us/research/publication/observed-versus-latent-features-for-knowledge-base-and-text-inference/ .

Dettmers, Minervini, Stenetorp, Riedel(2018, AAAI, DOI 10.1609/AAAI.V32I1.11573)은 WN18과 FB15k의 테스트 누출을 지적하고 단순 역관계 모델을 실제 비교했다. 논문은 각각 약 94%, 81%의 역관계 누출 문제를 설명한다. 원문 표 3–4의 다음 값은 실제 관계의 참 확률이 아니라 정답의 순위를 평가한 결과다. https://arxiv.org/abs/1707.01476 ; https://arxiv.org/pdf/1707.01476 .

| 데이터 | 단순 역관계 모델 MRR | ConvE MRR | 단순 역관계 모델 Hits@10 | ConvE Hits@10 |
|---|---:|---:|---:|---:|
| WN18 | 0.963 | 0.943 | 0.964 | 0.956 |
| FB15k | 0.660 | 0.657 | 0.660 | 0.831 |
| WN18RR | 0.35 | 0.43 | 0.35 | 0.52 |
| FB15k-237 | 0.010 | 0.325 | 0.014 | 0.501 |

표 출처: Dettmers 등(2018), https://arxiv.org/pdf/1707.01476 (Tables 3–4). 논문은 FB15k-237의 일부 기존 기본 모델 결과도 재현하지 못했다고 밝혔다. 역관계를 정리한 WN18RR에도 대칭 관계에 의한 쉬운 예측이 남아 있을 수 있다.

[확립] 순위 지표 정의:

$$
\mathrm{MRR}=\frac1n\sum_{i=1}^n\frac1{r_i},\qquad
\mathrm{Hits@K}=\frac1n\sum_{i=1}^n\mathbf1(r_i\le K).
$$

n은 평가 순위 질의 수, r_i는 해당 정답 순위(1부터 시작), K는 절단 순위, 지표는 무차원 비율이다. 동일 정답의 역간선, 대칭간선, 번역본, 여러 보고서의 재인용, 동일 추론 규칙으로부터 나온 파생 간선은 n을 크게 만들 수 있지만 독립된 증거의 수가 아니다. 필터링한 순위 평가가 참값 미확인인 다른 후보를 제거하는 방식에도 영향을 받는다. 이 연구의 수치를 K102의 승격 확률로 이전할 근거: not found.

[제안] 같은 결정–근거의 양방향, 동일 원 실험에서 파생한 보고서, 번역·패러프레이즈, 같은 시뮬레이션 실행에서 생성한 결과, 같은 규칙의 정규화 형태를 먼저 군집으로 묶는다. split은 군집 단위로 나눈다. 별도 시험에서는 훈련에 없던 개체·관계·정의 조합까지 보류한다. Gu 등(2021, WWW)의 GrailQA는 i.i.d., 조합 일반화, zero-shot을 별도 평가하며, 64,331개 질의를 제공한다. https://doi.org/10.1145/3442381.3449992 ; https://dki-lab.github.io/GrailQA/ . 이를 한영 제조 도서관의 직접 성능 근거로 쓰지 않는다.

**역결론의 조건:** 실제 스키마에 명시된 역관계이고 적용 범위까지 동일하며 입력 사실을 승인했다면, 굳이 새 미결 가설을 등록하는 것보다 결정론적 질의 또는 materialized view로 복원하는 편이 맞다. 이 경우 복원은 새로운 증거가 아니라 이미 승인한 규칙의 귀결이다. K102의 조건부 설계 제안이며 별도 객체 도입의 이익을 검증할 대조군이다.

### 2.2 실패 2: 점수를 확률로 읽으면 고신뢰 거짓 승격이 발생

Safavi, Koutra, Meij(2020, EMNLP, pp.8308–8321)는 동일한 지식그래프 임베딩의 보정을 닫힌 세계와 열린 세계에서 비교했다. FB15K-Wiki에서 새 관계 후보를 고신뢰(0.80 이상)로 선택해 1,152개 삼중항에 각각 다섯 명의 판정을 수집하고 다수결 골드를 사용했다. 개방세계에서 보정 후에도 과신이 남았다. https://aclanthology.org/2020.emnlp-main.667/ ; https://aclanthology.org/2020.emnlp-main.667.pdf (Sections 4–5, Tables 3–5).

| 모형/표본 | CWA vector scaling 이후 ECE (FB15K-Wiki) | OWA 보정 후 ECE | OWA 보정 후 정답률 |
|---|---:|---:|---:|
| TransE | 0.026 | 0.234 | 0.594 |
| TransH | 0.031 | 0.307 | 0.521 |
| DistMult | 0.018 | 0.344 | 0.509 |
| ComplEx | 0.024 | 0.291 | 0.581 |
| 개방세계 집계 | 해당 없음 | 0.296 | 0.549 |

출처: Safavi 등(2020), https://aclanthology.org/2020.emnlp-main.667.pdf (Tables 3–4). 주의: CWA와 OWA의 후보 생성·평가 대상이 다르다. 그 차이를 동일 표본에 대한 짝 성능 감소로 해석하지 않는다. OWA 표의 보정 전 집계 ECE 0.548, 정답률 0.295는 해당 고신뢰 선별 표본의 값이다. 0.80–1.00의 점수 영역에서 보정 후 전체 정답률은 대략 50–60%였다. Table 5에는 보정 후 0.958의 명백한 유형 부적합 관계도 있다. 이는 그 자료의 실패 사례이며, 모든 임베딩 또는 최신 모델의 성능 범위는 아니다.

[확립] ECE(expected calibration error)의 정의:

$$
\mathrm{ECE}=\sum_{b=1}^{B}\frac{n_b}{n}\left|
\frac{\sum_{i\in b}y_i}{n_b}-
\frac{\sum_{i\in b}p_i}{n_b}
\right|.
$$

p_i는 예측 정답 확률, y_i는 독립적으로 판정된 정오(1/0), n_b는 비어 있지 않은 점수 구간 b의 평가 건수, n은 총 평가 건수, B는 구간 수(Safavi 연구는 10)다. 단위는 무차원이다. 근거: https://aclanthology.org/2020.emnlp-main.667.pdf (Section 4.1). ECE는 구간 선택과 표본 선택에 의존한다. 고신뢰만 검토하면 저신뢰나 기각된 후보의 보정은 알 수 없다.

[제안] 후보마다 모델 버전·점수 종류를 기록하되 p_i를 증거 카드의 확정 신뢰도로 출력하지 않는다. 관계 유형별, 언어별, 시점별, 증거 유무별 층화 표본에 대해 별도 검증한다. 아래 식으로 거짓 승격률을 운영 평가한다.

$$
\mathrm{FPRomote}=\frac{\#\{\text{독립 판정에서 부적격·반박·근거불충분인 자동 승격}\}}
{\#\{\text{독립 평가를 받은 자동 승격}\}}.
$$

이는 제안 지표이지 통계의 일반적 false positive rate(FP/(FP+TN))와 같은 것이 아니다. 판정되지 않은 승격 건수도 별도 공개한다. K102 허용치, 표본 크기, 관계별 실제 보정 오차: not found.

### 2.3 실패 3: 음성 사례를 만드는 과정 자체가 편향을 만든다

Ben-Hur, Noble(2006, BMC Bioinformatics 7 Suppl 1:S2)은 서로 다른 세포 위치의 단백질을 음성 예로 선택하는 관행이 잘못된 정확도 평가를 만들 수 있음을 실험했다. 더 쉬운 음성 분포를 선택하면 모델은 상호작용 대신 위치 차이를 학습할 수 있다. 반대로 무작위 미기록 쌍은 실제 양성을 일부 포함할 수 있다. 두 접근 모두 용도와 분포의 전제가 있다. https://doi.org/10.1186/1471-2105-7-S1-S2 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC1810313/ .

논문의 제한적 노이즈 실험에서, 음성 표본의 2%를 뒤집은 SVM의 평균 ROC 점수는 0.874에서 0.871로, ROC_50은 0.361에서 0.356으로 변했다(10회 추출, MIPS/DIP, spectrum kernel, 특정 음성 선택 조건). 이 결과는 해당 실험에서 작은 음성 라벨 오염이 큰 선택 편향을 설명하지 못했다는 예다. 모든 알고리즘에 음성 노이즈 2%가 무해하다는 주장은 아니다. 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC1810313/ (Discussion).

Blohm, Frishman, Smialowski, Goebels, Wachinger, Ruepp, Frishman(2014, Nucleic Acids Research 42:D396–D400)의 Negatome 2.0은 실제로 상호작용하지 않는다고 보고된 단백질 쌍의 문헌 검토와 구조 분석을 제공한다. 그러나 다른 데이터베이스 IntAct의 양성 기록과 대조하면 일부가 제거된다.

| Negatome 2.0 집합 | 대조 전 | IntAct 양성 기록 제거 후 | 제거 비율(원 논문 반올림) |
|---|---:|---:|---:|
| 문헌 수작업 | 2,171 | 1,991 | 8% |
| 구조 자료 | 4,397 | 4,161 | 5% |
| 합집합 | 6,532 | 6,136 | 6% |

출처: https://doi.org/10.1093/nar/gkt1079 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC3965096/ (Table 1, Filtering against known PPIs). 합집합의 분모는 중복 제거한 단백질 쌍이다. 제거율은 우주 전체의 거짓 음성률이나 같은 실험 조건에서 반박된 비율이 아니다. 서로 다른 종, 실험 방법, 조건, 직접·간접 결합 정의가 가능한 설명이다. 단백질 쌍 수치를 우리 누락률로 변환할 근거: not found.

[제안] K102 음성 평가를 다음처럼 구분한다. (i) 같은 조건에서 명시적 반증이 있는 강한 음성, (ii) 타입·단위·정의 위반의 구조 음성, (iii) 조건부 배제, (iv) 알려진 양성이 없는 미판정 후보, (v) 가까운 경쟁 관계. (ii)만 대량으로 만들면 쉬운 타입 검사기가 높은 점수를 얻는다. (iv)를 (i)로 승격하지 않는다. 모델 학습용 pseudo-negative는 평가용 독립 골드와 이름·파일·권한을 분리한다.

### 2.4 실패 4: 관측되지 않은 관계를 점 추정치로 확정한다

Manski(2005, International Journal of Approximate Reasoning 39:151–165)는 강한 결측 가정으로 점식별하기보다 자료만으로 식별 가능한 구간을 먼저 구할 것을 설명한다. https://doi.org/10.1016/j.ijar.2004.10.006 .

[제안/수학적 직접 유도] 미리 고정한 N개 후보 중 심사를 거쳐 참이라고 판정된 수 P, 거짓이라고 판정된 수 F, 미판정 U=N−P−F라 하자. 판정 오류가 없고 후보 모집단이 유한하며 동일한 참값 정의를 가진다고 가정할 때, 참인 관계 비율 π는

$$
\frac{P}{N}\le \pi\le \frac{P+U}{N}.
$$

단위는 무차원이다. 이는 신뢰구간이 아니라 미판정이 모두 거짓/모두 참이라는 극단에 따른 식별 경계다. 골드 오류가 있거나 후보 집합이 전체 관계를 대표하지 못하면 이 경계는 해당 표본 밖의 모집단에 적용할 수 없다. 예시로 N=100, P=20, F=30, U=50이면 범위는 20–70%다. 관측된 50개에서 40%가 참이었다고 전체 후보의 40%를 사실로 단정할 수 없다. 예시는 자체 계산이며 실측이 아니다.

오류 평가에도 같은 원리를 적용한다. 독립 판정된 오류 e건, 미판정 u건, 고정 질의 총수 n에서 전체 이진 오류율의 보수 경계는

$$
[e/n,\;(e+u)/n].
$$

모든 심사 완료 건의 정답을 신뢰한다는 가정이 필요하다. 심사하기 쉬운 관계만 판정되었다면 단순 완전사례 오류율 e/(n−u)에는 선택 편향이 가능하다. K102에서 결측 메커니즘, 관측 확률 및 라벨 오류율의 실제 수치: not found.

### 2.5 실패 5: 무효 결과와 효과 없음, 반증과 철회가 뒤섞인다

Lakens(2017, Social Psychological and Personality Science 8(4), pp.355–362), Equivalence Tests는 유의하지 않은 결과만으로 실질적 효과가 없다고 결론 내리는 문제를 다루고 TOST를 설명했다. https://doi.org/10.1177/1948550617697177 .

[확립] 효과 Δ의 허용 동등성 구간을 (−δ_L,δ_U)라 하고 δ_L,δ_U>0로 사전 정의한다. 두 귀무가설은

$$
H_{01}:\Delta\le-\delta_L,\qquad H_{02}:\Delta\ge\delta_U.
$$

둘 다 일측 유의수준 α에서 기각하면 해당 기준에서 동등성을 지지한다. 일반적인 대칭·정규 근사에서 추정값 Δ_hat, 표준오차 SE에 대한 TOST 통계량은

$$
z_L=(\widehat\Delta+\delta_L)/SE,\qquad
z_U=(\delta_U-\widehat\Delta)/SE.
$$

둘 모두 z_{1−α}보다 커야 한다(실제 분포와 자유도에 맞는 t 등 사용). 효과가 정지 비용이면 Δ, SE, δ는 동일 비용 단위, 정시율이면 모두 비율 또는 %p로 통일한다. z와 α는 무차원이다. K102의 δ 및 비용 허용 한계: not found. 사용자·업무 계약 없이 논문의 예시 수치를 채택하지 않는다.

[제안] 동일 조건·효과량에 대해 (1) 지지, (2) 실질 효과 부재를 지지하는 동등성 결과, (3) 방향 반박, (4) 불확실, (5) 부적용을 구분한다. p≥0.05는 (2)나 (3)를 자동 생성하지 않는다. 철회도 따로 처리한다. COPE Council(2025)은 철회가 심각한 오류뿐 아니라 부당한 중복 출판·윤리 및 출판 과정의 문제 등으로도 발생할 수 있음을 명시한다. https://doi.org/10.24318/cope.2019.1.4 . 철회된 문헌이 있으면 그 문헌의 증거 적격성을 재검토하지만 반대 물리 명제를 자동 승인하지 않는다.

### 2.6 실패 6: 경쟁 설명의 수를 늘려도 원인 판정은 개선되지 않을 수 있다

Lipsitch, Tchetgen Tchetgen, Cohen(2010, Epidemiology 21(3):383–388)은 관찰 자료의 비인과적 연관과 음성 대조를 구분한다. 적절한 음성 대조는 교란, 선택, 측정 및 분석 오류를 찾는 데 유용하지만 그것만으로 모든 교란을 제거하지 못한다. https://pubmed.ncbi.nlm.nih.gov/20335814/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC3053408/ .

[제안] 시뮬레이션에서 다음 구조를 별도로 검사한다. 정책 A와 B가 가능한 결정 시점의 동일 저장 상태 X에서 독립적으로 재생되며, 잠재 결과를 Y(A),Y(B)라 한다.

$$
\tau_c=E[Y(A)-Y(B)\mid C=c].
$$

Y는 관심 결과(비용 단위, 불량률, 시간 등), τ_c는 같은 단위의 평균 조건부 효과다. 동일 시드 짝이라면 k번째 짝의 d_k=Y_k(A)−Y_k(B)로 추정한다. 관찰 단위는 독립 시드·시나리오·실험 원천 군집이며, 센서 틱 수를 독립 시뮬레이션 횟수로 세지 않는다. 시뮬레이션 내부 반사실 효과는 해당 모델과 상태에서의 효과라는 한계가 있다. 실제 공장으로 이전 가능한지의 외부 독립 검증: not found.

비판 시험은 원인 후보와 관련 없는 음성 대조 조치, 원인이 없어도 센서 변화가 발생하는 사례, 동일 원인이어도 레버 적용이 불가능한 사례, 실제 원인이 아닌 조치가 자연 종료 때문에 성공으로 보이는 사례를 함께 넣는다. 보고서가 서로 다른 가설을 제시해도 같은 시뮬레이터 오류 또는 원천 로그를 공유하면 독립 근거가 아니다.

독립성에 관한 간단한 반례 [자체 수학 예시]: 하나의 실험 E가 한 가설 H에 우도비 3을 준다고 가정한다. 사전 odds=1이면 사후 odds=3, 확률=3/4이다. 같은 E의 요약을 세 독립 실험으로 오인해 3^3=27을 곱하면 확률=27/28≈96.4%가 된다. 복제 보고서에는 신규 관측이 없으므로 이 곱셈은 정당화되지 않는다. 이는 우도비 정의에 따른 가정 계산이며 문헌에서 측정된 신뢰도는 아니다. 중복 근거 제거와 원 실험 단위 계보화의 필요성은 기존 일반 조사와 일치한다. 관련 실증의 맥락: Camerer 등(2018), https://doi.org/10.1038/s41562-018-0399-z (최초 연구와 독립 재현의 차이).

## 3. (c) 보고된 수치와 이전의 한계 — 질의와 근거도 실패한다

### 3.1 검색기가 부정 표현을 놓치는 경우: NevIR

Weller, Lawrie, Van Durme(2024, EACL, pp.2274–2287)는 서로 부정 관계로 대비되는 문서 두 개 및 그에 대응하는 질의 두 개를 올바르게 순위화하는 NevIR 과제를 만들었다. https://aclanthology.org/2024.eacl-long.139/ ; https://aclanthology.org/2024.eacl-long.139.pdf .

| 유형 | 모델 또는 설정 | paired accuracy |
|---|---|---:|
| 무작위 | 두 질의에서 독립 무작위 순위 | 25.0% |
| 희소 | TF-IDF | 2.0% |
| bi-encoder | 연구에 수록된 모델 | 6.8–11.1% |
| late interaction | ColBERTv1/v2 | 13.0–19.7% |
| cross-encoder | 수록 모델 | 22.4–50.6% |

출처: NevIR 원문 Table 2, https://aclanthology.org/2024.eacl-long.139.pdf . TF-IDF의 낮은 성능은 질의 작성 과정에서 한 문서에만 등장하는 단어를 쓰지 못하게 제한한 설계에 영향을 받았다고 저자도 설명한다. 이 결과는 일반 검색 전체에서 TF-IDF가 2%라는 의미가 아니다.

[확립/과제 정의] 한 쌍 i에서 문서 d_i^+와 d_i^-가 있고 q_i^+,q_i^-는 각 문서가 적절한 질의다. score(q,d)는 검색기 점수이며,

$$
A_{\rm pair}=\frac1N\sum_{i=1}^N
\mathbf1\left[s(q_i^+,d_i^+)>s(q_i^+,d_i^-)\ \land\
s(q_i^-,d_i^-)>s(q_i^-,d_i^+)\right].
$$

N은 대비 쌍의 개수, 단위는 무차원이다. 동점 처리는 구현에서 사전 명시한다. 독립적 무작위 이진 순위 두 개가 모두 맞을 확률은 1/4이다. 관련 근거: 위 원문 Section 4.1, Table 2. 한국어와 영어의 조건부 제조 문장에 대한 동일 과제의 공개 성능 수치: not found.

[제안] query–document 쌍에 '효과가 있다/없다'뿐 아니라 '효과가 관측되지 않았다', '특정 조건에서는 효과가 없다', '당시에는 승인하지 않았다', '그 당시 정의의 효과는 현재 지표와 다르다'의 최소 대비를 넣는다. 한글·영문 각각 작성하고 양언어 의미 ID는 같은 split에 둔다. 검색기가 둘 다 가져와도 한쪽을 반대로 해석하면 실패다. 다른 언어 문서가 정확히 같은 의미인지도 독립 심사한다.

### 3.2 근거가 없어도 맞히는 fact verification — 독립 평가의 함정

Schuster, Shah, Yeo, Ortiz, Santus, Barzilay(2019, EMNLP-IJCNLP, pp.3419–3425)는 FEVER 학습 자료의 언어적 지름길을 조사했다. 주장만 읽는 분류기가 61.7% 정확도를 기록했고 논문이 제시한 다수 클래스 기준은 33.3%였다. 증거를 고려하지 않고도 라벨에 접근할 수 있었으며 대칭형 평가 자료를 만들면 기존 모델의 성능이 크게 낮아졌다. https://aclanthology.org/D19-1341/ ; https://aclanthology.org/D19-1341.pdf ; 저자 코드 https://github.com/TalSchuster/FeverSymmetric . 이 수치는 해당 논문의 분류 설정이지 K102 한영 판정 정확도가 아니다.

[제안] qrels(질의–문서 관련성)와 erels(주장–근거의 지지/반박/불충분 및 적용 범위)는 동일한 후보 생성기나 동일 LLM의 자동 라벨을 골드로 재사용하지 않는다. 다음 제거 실험을 필수로 둔다.

| 비교 팔 | 제공 정보 | 실패를 탐지하는 기준 |
|---|---|---|
| Claim-only | 주장 텍스트만 | 정답률이 evidence-aware에 근접하면 라벨 지름길 조사 |
| Source-only | 출처 ID/보고서 서식만 | 데이터셋의 승인 상태·폴더명·버전명에 의한 누출 조사 |
| Evidence-swap | 유사하지만 반대 의미·다른 조건의 근거 | 답이 그대로면 근거를 실제로 읽지 않는 것으로 의심 |
| No-evidence | 인용을 제거 | 확정 답과 높은 신뢰를 유지하는 비율 조사 |
| Full | 당시 적격 문서·근거·그래프 | 위 대조 팔보다 우수하며 근거를 정확히 지목해야 함 |

독립 심사자에게 후보를 만든 방법과 현재 시스템 출력은 숨기고, 두 평가표의 목적을 분리한다. 한 보고서가 질의 주제에는 관련되지만 특정 주장을 뒷받침하지 않을 수 있기 때문이다. 양언어 번역을 두 독립 정답으로 세지 않는다. 표의 대조 팔은 제안이다. 독립 판정자 일치도와 실제 정답 품질, 우리 자료의 label-only 정확도: not found.

### 3.3 재현 연구가 알려주는 반대 사례: 독립 증거는 원래 주장을 약하게 만들 수 있다

| 연구 | 보고 수치 및 분모 | 제한 조건 | 출처 |
|---|---|---|---|
| Open Science Collaboration(2015, Science 349:aac4716) | 원 연구 97% 유의, 재현 36% 유의; 평균 상관 효과 r=0.403 대 0.197; 원 효과가 재현 95% CI에 들어간 비율 47%; 심사 기반 재현 39% | 심리학 저널 3개에서 선택한 연구 100건; 서로 다른 지표·일부 분석 분모를 동일한 것으로 간주하지 않음 | https://doi.org/10.1126/science.aac4716 ; https://pubmed.ncbi.nlm.nih.gov/26315443/ |
| Camerer 등(2018, Nature Human Behaviour 2:637–644) | 21건 중 같은 방향 유의 재현 13건(61.9%, 95% CI 39.3–84.6%); 다른 기준 12/21 또는 14/21; 원·재현 결합 16/21; 평균 r=0.460 대 0.249, 평균 상대 효과 46.2% | Nature/Science 2010–2015의 선정 조건을 충족한 유의 결과; 접근 가능한 참가자; 사전 계획 및 2단계 표본 | https://doi.org/10.1038/s41562-018-0399-z ; https://pure.eur.nl/ws/files/37359856/Camerer_et_al._2018_Evaluating_the_replicability_of_social_science_experiments_in_Nature_and_Science_between_2010_and_2015.pdf |
| Gastinger 등(2024, NeurIPS Datasets and Benchmarks) | 5개 영역의 8개 데이터, 최대 5,300만 간선; 단순 휴리스틱이 종종 복잡 모델과 경쟁적이며 최대 자료에서 다수 방법 실행 실패 | 시간 그래프의 미래 링크 예측; 간선 타입·자료·예산 의존 | https://proceedings.neurips.cc/paper_files/paper/2024/hash/fda026cf2423a01fcbcf1e1e43ee9a50-Abstract-Datasets_and_Benchmarks_Track.html |

[논쟁·한계] 여기서 재현 실패는 원래 결과가 반드시 거짓이라는 뜻이 아니다. 측정 조건, 표본, 효과 크기, 다중 분석, 원 연구 선정 편향, 검정력 등이 영향을 준다. 예를 들어 Camerer 연구는 원 연구와 재현을 합칠 때 최초 연구의 출판·보고 편향이 없다는 가정이 낙관적일 수 있다고 명시했다. 논문에 따르면 2단계 이후 유의 방향 기준과 다른 재현 기준이 항상 일치하지 않는다. https://pure.eur.nl/ws/files/37359856/Camerer_et_al._2018_Evaluating_the_replicability_of_social_science_experiments_in_Nature_and_Science_between_2010_and_2015.pdf (pp.638–639). 위 사회과학 수치를 제조 물리식, 정책 원인 관계, 시뮬레이션 결정의 실제 거짓률로 이전할 근거: not found.

### 3.4 조건부 역결론과 채택 비용

[제안] 후보 기록 자체를 보상하는 지표(가설 수, 주장–근거 간선 수, 문서 수)는 주 지표로 쓰지 않는다. 동일 질의 오류·독립 검증 범위를 달성하는 간소화 장부가 더 적은 심사·저장·운영 비용을 요구하면 전면적인 주장 객체 도입의 이유가 약해진다. 비교 목적을 다음처럼 명시한다.

$$
J_m=c_{\rm wrong}N_{{\rm wrong},m}
+c_{\rm defer}N_{{\rm defer},m}
+c_{\rm review}H_m+c_{\rm compute}T_m.
$$

m은 방법, N_wrong과 N_defer는 잘못된 확정 답 및 보류 답 건수, H는 사람 심사 시간(h), T는 계산 시간(s), c_wrong과 c_defer는 비용/건, c_review는 비용/h, c_compute는 비용/s이다. J의 단위는 공통 비용 단위다. 과거 재현 및 안전 위반은 별도 제약으로 설정할 수 있다. 모든 c와 허용 상한은 실제 운영 계약으로 정해야 한다. K102 실측 비용과 합리적 상대 비용비: not found.

기록하지 않는 것이 더 나은 경우의 예: 이미 승인된 규칙으로 결정되는 단순 역관계, 수집 파이프라인의 일시적 누락, 폐쇄된 완전 목록에 대한 정합성 검사, 극히 낮은 영향도의 불명확한 후보, 외부 검증을 허용하지 않는 자료, 변경 불가능한 형식적 정의. 이때도 역사 및 근거를 삭제하라는 권고는 아니다. 가설용 별도 객체 대신 이슈, 오류 로그 또는 근거가 붙은 버전 사실로 충분한지 실험한다.

## 4. (d) 공개 검증 자료 — 실제 스냅숏과 후속 독립 실험을 구별

기존 보고서의 EMERGE·OGB·SemMedDB는 반복하지 않는다. 아래는 서로 다른 실패를 검증할 추가 자료다. A는 실제 버전 자료, B는 공개 원·후속 실험으로 재구성할 수 있는 자료, C는 평가 실패를 점검할 대조 자료라는 이 보고서의 등급이다. 어느 자료도 K102의 완전한 독립 qrels+erels를 제공하지 않는다.

| 등급 및 자료 | 접근 URL과 이용 조건 | 검증 가능 항목 | 치명적 한계/미확인 |
|---|---|---|---|
| A — BioGRID, 실험 상호작용 그래프 | Stark 등(2006, Nucleic Acids Research 34:D535–539). 공식 아카이브 https://downloads.thebiogrid.org/BioGRID/ ; 예시 고정 버전 https://downloads.thebiogrid.org/BioGRID/Release-Archive/BIOGRID-5.0.256/ 및 https://downloads.thebiogrid.org/BioGRID/Release-Archive/BIOGRID-5.0.262/ . 공식 안내는 학술·상업 이용에 MIT License, 무보증, 출처 인용 요청을 명시 | 두 배포본 차이, 후속 논문·실험 유형 연결, 동일 상호작용의 여러 근거 | 스냅숏 신규 간선은 신규 실험과 동일하지 않다. 구논문의 지연 큐레이션·ID 정정·중복 가능. 후보 사전등록 및 독립 쌍별 판정: not found |
| B/C — Negatome 2.0 | Blohm 등(2014), https://doi.org/10.1093/nar/gkt1079 ; https://mips.helmholtz-muenchen.de/proj/ppi/negatome/ . 공개 데이터 표와 원문 확인; 배포 사이트 직접 접근은 시간초과; 데이터 파일 자체 재배포 라이선스: not found | 부정 근거와 실험 종류; 다른 DB 양성과의 충돌, 엄격 필터의 영향 | 부정이 실험 조건부이고 양성 데이터와 관측 시점이 일치하지 않을 수 있음. 동일 쌍의 시간적 독립 재검증 전체 목록: not found |
| A/B — Crossref Retraction Watch | https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/ ; https://gitlab.com/crossref/retraction-watch-data ; https://www.crossref.org/documentation/retrieve-metadata . 공식 안내에서 CSV git 저장소, API, CC0 데이터 제공 확인 | 문헌→철회·정정 연결을 버전별로 재생; 독립 출판사 공지와 교차 확인 | 논문 철회는 실험 반증이 아님. 정정·우려 표명 수집은 철회보다 불완전. Git 도입 이전의 완전한 역사와 각 주장별 참값은 not found |
| B — Social Sciences Replication Project(SSRP) | Camerer 등(2018), https://doi.org/10.1038/s41562-018-0399-z ; 데이터·계획·코드 https://osf.io/pfdyw/ (논문에 공개 명시, 이번 직접 접속 403); 기관 공개판 https://pure.eur.nl/ws/files/37359856/Camerer_et_al._2018_Evaluating_the_replicability_of_social_science_experiments_in_Nature_and_Science_between_2010_and_2015.pdf 는 Dutch Copyright Act Article 25fa 안내에 따라 열람/개인 사용 등 조건을 명시. OSF 개별 자료 라이선스 직접 확인: not found | 사전 계획과 후속 독립 측정; 결과에 따라 후보 승격·보류, 이전 상태 재생 | 그래프 원본이 아니라 실험 자료. 스냅숏은 연구자가 재구성. 후속 2단계는 일부 1단계 표본과 중복. 제조 분야 아님 |
| C — TGB 2.0 | Gastinger 등(2024), https://arxiv.org/abs/2406.09639 ; https://tgb.complexdatalab.com/ ; https://tgb.complexdatalab.com/docs/dataset_overview/ . 공식 문서의 간선 수 기준 시간순 70/15/15 분할 및 5회 실행 보고 규칙 확인. 각 원 데이터 라이선스 직접 확인: not found | 시간 순서, 재발·신규 링크, 단순 기준선, 대규모 실행 비용 | 간선 사건의 발생이 독립 실험에 의한 참값 검증과 같지 않음. 후속 근거 독립 판정: not found |
| C — NevIR, FEVER 대칭 자료, GrailQA | https://aclanthology.org/2024.eacl-long.139/ ; https://github.com/TalSchuster/FeverSymmetric ; https://dki-lab.github.io/GrailQA/ ; 코드 및 자료의 개별 재배포 조건은 사용 전 확인, 이번에 직접 확인한 전체 라이선스: not found | 부정 검색, 근거 지름길, 이전에 없던 관계 조합에 대한 질문 평가 | 버전된 후속 실험과 주장 철회 이력의 결합 자료 아님. 한영 제조 쌍 판정 아님 |

Crossref의 CC0는 Retraction Watch 메타데이터에 적용되고 연결 논문 초록·본문까지 전부 CC0라는 뜻은 아니다. 공식 조건: https://www.crossref.org/documentation/retrieve-metadata . BioGRID MIT 안내도 원 논문 전체 텍스트의 재배포 권한을 의미하지 않는다. 출처: https://downloads.thebiogrid.org/BioGRID/ .

### 4.1 BioGRID + 후속 원 실험의 재현 프로토콜

[제안] 5.0.256을 G0, 5.0.262를 G1으로 고정하고 파일 해시, 취득일, ID 매핑 버전, 추출 스크립트를 저장한다. 두 그래프의 간선 차이를 신규 관계, 신규 증거, 삭제, ID 변경으로 분리한다. 후보를 G0와 그 당시 문헌으로만 생성한 뒤 다음 조건을 모두 충족하는 G1 증거를 held-out으로 삼는다.

1. 원 실험의 보고 및 실제 이용 가능 시점이 G0 컷오프 이후이며, G0의 실험을 단순 재분석한 것이 아님.
2. 동일 관계의 정의·개체·종·실험 조건에 대한 근거 적격성이 독립 심사됨.
3. 양성 결과뿐 아니라 시험했으나 미검출·반대 결과·불명확 결과도 추적됨. G1에서 여전히 없는 후보를 자동 음성으로 만들지 않음.
4. 양성, 음성, 중복, 지연 큐레이션, 범위 변경, 출처 철회를 각 strata에 배치. 조건·원천·시간 정보를 공개 가능한 범위에서 고정.

BioGRID 버전 자료의 존재는 확인했으나 두 ZIP을 내려받아 이 필터를 실제 적용한 후보 수, 적격 신규 실험 수, 독립 심사 결과: not found. 따라서 이 절은 재현 계획이며 실행 결과를 꾸미지 않는다. 자료의 근거: https://downloads.thebiogrid.org/BioGRID/ ; 부정 실험 해석의 한계: https://doi.org/10.1093/nar/gkt1079 .

### 4.2 철회 데이터의 오용 방지

[제안] Retraction Watch 저장소의 고정 커밋으로 G0/G1의 문헌→공지 간선을 구성한다. 원문 식별자와 공지 날짜, reason, update type을 보존한다. 그 뒤 문헌이 지원하는 여러 주장 중 어느 것에 철회 영향이 있는지 근거별 심사한다. 논문의 행이 사라졌다고 원 주장 자체를 삭제하지 않는다. 다른 독립 증거가 있을 경우 그대로 유지한다. COPE가 철회와 우려 표명, 오류 및 출판 윤리 문제를 구별하는 것이 근거다. https://doi.org/10.24318/cope.2019.1.4 ; https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/ . 실제 우리 시스템에서 철회 전파 정확도: not found.

## 5. (e) 재현 비교 — 제안한 개정 주장 방식이 이기지 않는 사례를 포함

### 5.1 소형 반례 실험의 원천과 정확한 질의 의미

기존 보고서의 COVID-19 예시가 아니라, Camerer 등(2018, Nature Human Behaviour)의 SSRP Figure 1 a/b를 사용한다. 원 연구는 21개의 기존 실험 효과를 독립적으로 재현하기 위해 사전 계획을 작성했다. 첫 단계는 원 효과의 75% 크기를 탐지하는 90% 검정력, 유의한 원 방향 결과가 없는 경우 두 번째 단계에서 원 효과의 50%에 대한 90% 검정력을 목표로 표본을 추가했다. 원 논문은 유의한 첫 단계였던 한 연구에서 실수로 추가 수집을 수행했고 최종 합산 판정은 유의하지 않았다고 설명한다. 이는 한번 승격한 결과가 더 많은 자료로 달라지는 실제 반례다. 출처: https://doi.org/10.1038/s41562-018-0399-z ; https://pure.eur.nl/ws/files/37359856/Camerer_et_al._2018_Evaluating_the_replicability_of_social_science_experiments_in_Nature_and_Science_between_2010_and_2015.pdf (p.638–639, Fig. 1).

**측정 대상은 물리적 참값이 아니다.** 질의는 '지정한 당시 재현 결과가 원 효과와 같은 방향이며 해당 연구 기준으로 p<0.05인가?'이다. S는 그 기준에 해당하는 결과가 있어 승격 가능, U는 아직 그런 근거가 없음이다. p≥0.05를 반증 또는 효과 없음으로 바꾸지 않는다. 원 연구 자체의 양성 결과는 재현 결과가 있다는 주장의 증거가 아니다.

G0는 원 연구는 있지만 독립 재현 자료가 아직 없는 논리적 시점, G1은 첫 단계, G2는 두 번째 단계 또는 첫 단계에서 종료한 경우 당시 최종 결과다. 실제 공개 저장소에 이런 그래프 파일이 있다는 뜻은 아니다. 원 논문에서 사후적으로 재구성한 테스트 상태이며 첫·둘째 단계가 독립된 두 실험이라는 뜻도 아니다. 둘째 단계는 기존 독립 재현의 일부 데이터에 추가한 것이므로 중복 산입 금지. 본 보고서의 test split은 사후 선택으로, 실제 prospective blind held-out이 아니다.

| ID | SSRP 그림의 원 연구 식별자 | 분할 | G0 | G1: Fig.1a | G2: Fig.1b |
|---|---|---|---|---|---|
| q1 | Aviezer et al. (2012), Science | 개발 | U | S | S |
| q2 | Duncan et al. (2012), Science | 개발 | U | U | S |
| q3 | Pyc and Rawson (2010), Science | 개발 | U | U | S |
| q4 | Gervais and Norenzayan (2012), Science | 개발 | U | U | U |
| q5 | Ackerman et al. (2010), Science | held-out fixture | U | S | U |

모든 행 출처: Camerer 등(2018), Fig.1a/b, https://pure.eur.nl/ws/files/37359856/Camerer_et_al._2018_Evaluating_the_replicability_of_social_science_experiments_in_Nature_and_Science_between_2010_and_2015.pdf . 그림에서 같은 방향 유의 여부를 읽었으며 효과 크기·정확한 p값을 픽셀로 추정하지 않았다. q5는 첫 단계 이후 잘못 추가한 자료 수집 때문에 최종 분류가 달라진 행이다. 실제 문헌의 철회 사건이 아니라 **현재 질의에 적용되는 통계적 승격을 취소**하는 예다. 과거 G1에서 S였다는 역사 기록은 남겨야 한다. 이 시험에서 논리적 부정의 금지 및 근거 철회 후 독립 대안 유지 여부는 추가 합성 fixture로 구분한다.

한영 질의 템플릿(자체 작성, 각 i에 연구 ID를 넣음): '시점 t의 공개 재현 결과로 연구 i의 원래 방향 효과가 지정 유의 기준을 충족했는가?' / 'Did the available replication result for study i meet the specified significance criterion in the original direction as of stage t?' 한영은 같은 의미군이라서 표의 n을 두 배로 계산하지 않는다. 실제 검색·번역 모델을 실행하거나 두 언어의 qrels를 독립적으로 작성하지 않았다.

### 5.2 공정한 대조 팔

| 팔 | 자료 구조·판정 동작 | 무엇을 반증하려는가 |
|---|---|---|
| B0 조기 확정 | 원 연구의 양성을 재현 양성으로 오인해 즉시 모든 S | 후보와 사실 혼합 |
| B1 한 번만 판정 | G0 U; G1 판정 이후 상태 동결 | 승격·철회가 없는 장부 |
| B2 강한 버전 장부 | 시간별 판정 및 원문을 버전 사실로 기록, 최신 G2 및 과거 G1 조회. 별도 가설 객체 없음 | 가설 객체의 필요성 자체 |
| C 개정 가능 주장 | claim ID에 조건·근거·상태 전이. B2와 같은 자료·판정 기준으로 조회 | 구조의 추가 가치 |
| C-veto 과도한 보수성 | G1과 G2 둘 다 S일 때만 G2에서 S | 미결을 지나치게 유지할 때 재현 실패 |

B2는 C와 동일한 정보 및 상태에 대한 답을 계산할 수 있게 설계했다. 따라서 C의 장점이 없어도 이상이 아니다. B0/B1은 의도적으로 취약한 비교 팔이며 단독 우위로 채택하지 않는다. 이 작은 시험은 상태 연산을 검증하는 것이고 실제 저장 구조의 성능·유지 비용은 비교하지 않는다.

### 5.3 지표와 재현 코드

[제안] 시간 t의 독립 평가 질의 집합 Q_t에서

$$
E_m(t)=\frac1{|Q_t|}\sum_{q\in Q_t}\mathbf1(\hat y_{m,q,t}\ne y^*_{q,t}).
$$

m은 비교 팔, y*는 골드 범주, y_hat은 시스템 답, |Q_t|는 독립 의미군 수다. 상태 S/U가 바뀐 질의만 평가하지 않고 변하지 않아야 할 대조 질의도 포함한다. 현재 응답과 과거 재조회 각각 집계한다. 단위는 무차원 오류율; 100을 곱하면 %이다. 아래의 골드는 논문 그림을 이 보고서 작성자가 읽은 것이며, 독립 실험자가 제공한 결과 자체에 기초하지만 독립적인 별도 평가자 골드는 아니다.

다음 코드와 동등한 배열 연산을 이번 채팅의 계산 도구에서 실행해 오류 수와 held-out 값을 확인했다. Python 표준 라이브러리만으로 재현 가능하다.

~~~python
# K102 critic: SSRP state replay, Figure 1a/b
# https://doi.org/10.1038/s41562-018-0399-z
# Figure 1:
# https://pure.eur.nl/ws/files/37359856/Camerer_et_al._2018_Evaluating_the_replicability_of_social_science_experiments_in_Nature_and_Science_between_2010_and_2015.pdf
rows = [
    ("Aviezer", "S", "S"),
    ("Duncan", "U", "S"),
    ("Pyc-Rawson", "U", "S"),
    ("Gervais-Norenzayan", "U", "U"),
    ("Ackerman-held-out", "S", "U"),
]
pre = ["U"] * len(rows)
g1 = [r[1] for r in rows]
g2 = [r[2] for r in rows]
all_s = ["S"] * len(rows)

# Four query times: G0, G1, G2, as-of G1 after G2.
# Strong ledger: keys are (relation, stage), no claim object.
ledger = {(r[0], stage): value
          for r in rows
          for stage, value in [(0, "U"), (1, r[1]), (2, r[2])]}
def versioned(stage):
    return [ledger[(r[0], stage)] for r in rows]

# Claim representation: same evidence and state history.
claims = [{"id": r[0], "history": [(0, "U"), (1, r[1]), (2, r[2])]}
          for r in rows]
def claim_view(stage):
    return [max((v for v in c["history"] if v[0] <= stage),
                key=lambda v: v[0])[1] for c in claims]

gold = [pre, g1, g2, g1]
arms = {
    "B0-eager": [all_s, all_s, all_s, all_s],
    "B1-frozen": [pre, g1, g1, g1],
    "B2-versioned": [versioned(t) for t in [0, 1, 2, 1]],
    "C-claim": [claim_view(t) for t in [0, 1, 2, 1]],
    "C-veto": [pre, g1,
               ["S" if a == b == "S" else "U"
                for a, b in zip(g1, g2)], g1],
}
def errors(pred, target):
    return sum(x != y for x, y in zip(pred, target))
for name, predictions in arms.items():
    es = [errors(p, y) for p, y in zip(predictions, gold)]
    heldout = [int(p[-1] != y[-1]) for p, y in zip(predictions, gold)]
    print(name, es, heldout)

# Synthetic logical negative-control fixture: two independent justifications.
# A withdrawal should not erase an independent alternate justification.
def active(available, paths):
    return any(set(path) <= set(available) for path in paths)
paths = [{"claim_A", "rule_A"}, {"evidence_B", "rule_B"}]
assert active({"claim_A", "rule_A"}, paths)
assert not active({"rule_A"}, paths)
assert active({"rule_A", "evidence_B", "rule_B"}, paths)
# "No active positive derivation" is not an explicit negative assertion.
~~~

결과(각 시점 분모 5 의미군, held-out 각 시점 분모 1):

| 팔 | G0 오류 | G1 오류 | G2 오류 | G2 이후 G1 재조회 오류 | held-out q5 G0/G1/G2/replay 오류 |
|---|---:|---:|---:|---:|---|
| B0-eager | 5/5 | 3/5 | 2/5 | 3/5 | 1/0/1/0 |
| B1-frozen | 0/5 | 0/5 | 3/5 | 0/5 | 0/0/1/0 |
| B2-versioned | 0/5 | 0/5 | 0/5 | 0/5 | 0/0/0/0 |
| C-claim | 0/5 | 0/5 | 0/5 | 0/5 | 0/0/0/0 |
| C-veto | 0/5 | 0/5 | 2/5 | 0/5 | 0/0/0/0 |

출처: 위 공개 Figure 1 분류와 명시한 자체 계산. 코드의 마지막 대안 경로는 별도 합성 논리 회귀시험 예시이며, 외부 그래프에서 측정된 철회 결과가 아니다. B2와 C가 0 오류인 이유는 골드 상태와 동일한 연구 결과를 각 자료 표현에 넣었기 때문이다. 이는 **구조적 동등성 반례**, 즉 동일 질의 정보를 보존하는 두 표현은 같은 답을 낼 수 있음을 보여준다. 제안 구조가 실제 일반화 성능 100%를 달성했다는 뜻이 아니다.

**역결론:** 가설 객체가 없어도 시간별 사실 및 근거 조회가 정확하면 위 시험에서 객체 도입의 오류 감소는 0%p다. 반대로 승격 조건을 무조건 강화해 두 시점의 S를 요구하면 후속 증거로 지지된 두 사례를 놓친다(G2 오류 2/5). 과도한 보수성 역시 실패할 수 있다. n=5와 사후 선택한 q5 하나로 성능 추정, 유의성 검정, 제조 분야 효과 크기를 주장하지 않는다.

### 5.4 독립 심사자에 의한 실질 비교의 사전등록 계획

[제안] 공개 실험으로 검증되는 것은 상태·이력 연산이며, 우리 시스템에서의 질의 품질 우위는 아직 검증하지 않았다. 실제 비교에는 다음과 같은 강한 대조가 필요하다.

| 층 | 보류 단위 | 독립 qrels/erels의 요구 |
|---|---|---|
| 한영 및 옛 용어 | 의미 ID 및 정의 버전 군집 | 한영 각각의 정확한 관련 문서, 의미와 분모 변화 심사 |
| 조건부 규칙 | 공정·버전·조건 조합 | 같은 결론이 적용되지 않는 경계 사례와 직접 증거 |
| 측정 근거 | 원천 실험·시드군·계측 조건 | 수치·단위·허용 범위와 검증 기회 |
| 미결·반증·철회 | 주장군과 출처 계보 | 미관측, 미검정, 반증, 출처 철회, 상충을 분리 |
| 대조 질의 | 후보와 의존하지 않는 관계군 | 승격·철회 후에도 답이 불변이어야 하는 사례 |
| 구조적 단순 사실 | 승인 규칙/완전성 계약 | 별도 후보 객체 없이도 답할 수 있는 질의 |

1. 시점별 문서와 그래프, 용어 사전, 규칙 및 인덱스를 고정한다. 미래 결과로 훈련·후보·프롬프트를 다시 구성하지 않는다.
2. 관련성 판단자와 근거 적격 판단자를 후보 생성 모델로부터 독립시킨다. 동일 가이드에 따라 복수 판정과 불일치 중재를 하되 서로 다른 측정(관련성 vs 지지)을 통합하지 않는다. 판단 불가 표본도 별도로 유지한다. 근거를 제거하거나 바꾼 대조 시험은 Schuster 등(2019)의 지름길 문제를 겨냥한다. https://aclanthology.org/D19-1341/ .
3. B2(버전 장부)와 C(주장 객체)에는 동일한 검색기, 증거, 시간 컷오프, 후보 집합, 심사 시간 및 권한을 준다. 부가 비용까지 측정한다. B2에 없는 기능을 C에만 제공하면 그 기능의 효과이지 객체의 효과가 아니다. 구조와 검색기를 별도 요인으로 하는 제거 비교도 실행한다.
4. 개발 표본에서 임계값·문구·실행 규칙을 확정하고, 보류 표본은 새 시나리오/원 실험/관계 유형/별칭 조합으로 분리한다. 예측한 후보의 성공만 모으지 않고 부정·미결 및 대조 질의를 포함한다.
5. qrels 및 erels, 정보 컷오프, 스냅숏·원천·split manifest·규칙·코드 해시, 후보 생성기 버전, 판정 정책과 질의별 출력·근거·심사 시간을 기록한다.

[제안] 짝 비교의 독립 단위 g를 의미군 또는 원 실험 군집으로 두고, 동일 단위에 대한 손실 차이를 계산한다.

$$
d_g=L_{g,C}-L_{g,B2},\qquad
\widehat\Delta=G^{-1}\sum_{g=1}^G d_g.
$$

G는 독립 군집 수, L은 미리 정의한 오류율 또는 비용, Δ는 이에 따른 비율 차이 또는 비용 차이다. Δ<0이면 C가 우수하다. 의미군 내 번역 및 패러프레이즈를 군집으로 묶어 짝 재표집 등으로 불확실성을 계산한다. K102의 독립 군집 수·계약상 최소 효과 δ·오류율 개선에 대한 공개 추정: not found.

동시에 coverage(확정 답을 내린 질의 수/고정 전체 질의 수), 확정 답 조건부 오류(확정 답 중 오답 수/확정 답 수), 전체 오류, 판단 불가 비율, 양방향 부정 대비 정확도, 근거 적격률을 별도 측정한다. 미결을 잘못 확정하는 모델과 무조건 보류하는 모델 모두 평가에서 드러나야 한다. 정의·분모는 평가 전에 동결한다. 부정 대비 평가의 근거: https://aclanthology.org/2024.eacl-long.139/ ; 미관측 경계의 근거: https://doi.org/10.1016/j.ijar.2004.10.006 .

### 5.5 무엇이 제안을 무효화하는가

다음은 경험적 가설을 반증할 조건의 제안이며 기존 표준의 수치 요건이 아니다.

| 실패 관측 | 판정 |
|---|---|
| 강한 B2 대비 C가 held-out 전체 질의 및 주요 층에서 사전 정한 실질 개선을 달성하지 못함 | 객체 구조의 오류 감소 우위 미입증. 구간이 넓으면 보류; 동등성 또는 C 열세가 확인되면 전면 도입 거절 |
| C의 거짓 승격률·범위 확대 오류가 B2보다 크거나 승인 계약 위반 | 자동 승격 중지, 수동 검토/점수 노출 제한 |
| claim-only/source-only가 근거 포함 팔에 근접하거나 evidence-swap에 답이 불변 | 평가 또는 판정 파이프라인의 근거 이용 실패 의심; 해당 실험 우위 무효 |
| C의 확정 오류는 낮지만 coverage·적시성·심사 비용이 악화 | 정해 둔 업무 비용과 안전 제약을 통과하지 못하면 채택하지 않음 |
| 철회 후 의존하는 답이 남음, 혹은 독립 대안 근거가 있는 답까지 삭제 | 추론·정정 로직 실패 |
| 미래 정보 주입 후 당시 조회의 답·근거 ID가 바뀜 | 시간 누출 또는 이력 보존 위반. 실험 무효 |
| 과거 또는 영어 용어 질의의 부정·조건 답변이 악화 | 한영/구정의 의미 매핑 및 검색 실패 |
| 외부 독립 측정이 모델 가정의 범위를 벗어남 | 그래프 내부의 일관성을 외부 물리 타당성으로 승인하지 않음 |

실질적인 개선폭 δ가 사용자에게서 주어지지 않았으므로 임의로 5%p 등의 숫자를 기준으로 승격하지 않는다. Δ의 신뢰구간이 0을 포함한다고 동등하다고 결론 내리지 않는다. 동등성 주장이 필요하면 2.5절과 같은 사전 계약에 맞는 시험을 시행한다. 근거: https://doi.org/10.1177/1948550617697177 .

## 6. 조사 결과가 바꾸는 설계 결론

[제안] 우선 기능을 도입해야 할 곳은 미결·경쟁 설명·후속 실험으로 판정이 뒤집힐 수 있고 업무 영향이 큰 관계다. 반대로 결정론적 별칭, 정확한 스키마 역간선, 로그 수집 오류는 각각 용어 사전·규칙·계측 이슈로 고치는 편이 나을 수 있다.

가설 객체는 사실 질의의 기본 추론 뷰와 분리한다. 탐색 모드에서는 미결을 명시해 표시할 수 있지만 자동 실행이나 정책 추천에 들어가면 별도 계약이 필요하다. 하나의 모델이 만든 점수, 언어적 합의, 여러 보고서의 동의는 독립 원 실험을 대체하지 않는다. 정답을 아는 상태에서 상태 규칙만 실행한 단위 테스트와 실제 독립 질의 정확도도 별도 성과로 기록한다.

[제안] 전면 도입 전에 (i) 버전 사실 장부 B2, (ii) 고영향도만 별도 claim 객체로 기록하는 하이브리드, (iii) 모든 의심 관계를 객체화하는 C를 같은 업무 예산에서 비교한다. 근거 검토/이력·감사 편의는 질의 정확도와 별개의 지표다. 결과가 동등하면 복잡도가 적은 방식을 유지하고, 특정 층에서만 이점이 입증되면 그 층에 한정한다.

## 7. 확인하지 못한 증거 — not found 목록

- 실제 한영 제조 연구 도서관에서 별도 claim 객체와 완전한 버전 장부의 독립 질의 오류를 직접 비교한 연구: not found.
- 우리 후보 모집단의 참값, 누락률, 관측 확률, 거짓 승격률, 시간별·관계별 보정, 심사 비용 및 적용할 최소 실질 효과: not found.
- 실제 제조 그래프 과거 스냅숏에 후속 독립 실험을 연결하며 독립 qrels/erels까지 포함한 단일 공개 자료: not found.
- BioGRID 두 버전의 직접 diff, 논문 날짜/실험 계보로 확인한 독립 추가 근거, Negatome 쌍과의 실제 시간 정렬 및 충돌 심사 결과: not found. 자료 접근 위치를 확인한 것과 다운로드·실행은 다르다.
- SSRP OSF 개별 파일 재배포 라이선스 및 원 실험 파일의 직접 취득, 독립 평가자의 별도 판정: not found(403 제한). 그림의 결과 분류를 재구성한 예제만 계산했다.
- 실제 한영 부정·조건 검색 정확도, 두 언어의 독립 판정 일치도, 임베딩 및 검색기 최신 모델의 성능, 철회 이후 실제 RDF 추론기의 의존 전파 성능: not found.
- 공개 문헌의 일부 원문 화면 접근은 실패했으며 텍스트 추출·공식 서지에 근거했다. 보고된 수치는 인용 자료의 해당 조건과 분모에 한정한다. 선택한 후보 예제, 평가 팔, 판정 기준은 연구용 가정이며 사용자 확정 계약이 아니다.

## 8. 이 관점이 우리 사례에서 바꾸는 것 → 출처 (최종 권고표)

| 변경 권고 | 적용·반증 조건 | 1차 출처 / 공식 URL |
|---|---|---|
| K102-C01. 미기록 전부를 주장으로 만들지 말고 관측 기회·후보 범위·미판정 분모를 기록 | 관측되지 않은 참값은 식별 경계로 표시 | https://doi.org/10.1016/j.ijar.2004.10.006 |
| K102-C02. 역관계, 별칭, 동일 원 실험을 군집화하고 split 누출 검사 | 단순 규칙 기준선을 먼저 통과 | https://aclanthology.org/W15-4007/ ; https://arxiv.org/abs/1707.01476 ; https://doi.org/10.1145/3442381.3449992 |
| K102-C03. 고신뢰 후보 점수의 자동 승격 금지 | 독립 OWA 표본에서 보정·거짓 승격률 평가 | https://aclanthology.org/2020.emnlp-main.667/ |
| K102-C04. 쉬운 음성·미관측·실험 음성을 분리 | 실제 경쟁 관계, 동일 조건의 반증을 포함 | https://doi.org/10.1186/1471-2105-7-S1-S2 ; https://doi.org/10.1093/nar/gkt1079 |
| K102-C05. 비유의 결과를 반증으로 바꾸지 않음 | 동등성 범위를 사전 설정, 불확실은 보류 | https://doi.org/10.1177/1948550617697177 |
| K102-C06. 한영 부정·조건·옛 정의의 최소 대비 qrels 구축 | 두 방향 모두 올바른 근거 순위와 답 요구 | https://aclanthology.org/2024.eacl-long.139/ ; https://dki-lab.github.io/GrailQA/ |
| K102-C07. 독립 erels 및 claim-only/evidence-swap 제거 시험 | 출처 연결 자체를 근거 사용으로 인정하지 않음 | https://aclanthology.org/D19-1341/ |
| K102-C08. 경쟁 설명을 음성 대조와 후속 독립 재현으로 시험 | 동일 원 자료 반복 인용을 독립 증거로 계수하지 않음 | https://pubmed.ncbi.nlm.nih.gov/20335814/ ; https://doi.org/10.1126/science.aac4716 ; https://doi.org/10.1038/s41562-018-0399-z |
| K102-C09. 실제 아카이브와 후속 원 실험을 분리한 시간 시험 | 추가 간선/지연 큐레이션/독립 실험을 구별 | https://downloads.thebiogrid.org/BioGRID/ ; https://osf.io/pfdyw/ ; https://tgb.complexdatalab.com/docs/dataset_overview/ |
| K102-C10. 철회·우려 표명·반증과 유효기간 종료를 구별 | 근거 단위 전파 및 독립 대안 보존 | https://doi.org/10.24318/cope.2019.1.4 ; https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/ |
| K102-C11. 강한 버전 장부와 후보 객체를 동일 예산으로 비교 | 소형 시험의 동등성 반례를 인정하고 held-out 우위 없으면 전면 채택 보류 | https://doi.org/10.1038/s41562-018-0399-z ; https://proceedings.neurips.cc/paper_files/paper/2024/hash/fda026cf2423a01fcbcf1e1e43ee9a50-Abstract-Datasets_and_Benchmarks_Track.html ; https://doi.org/10.1177/1948550617697177 |
| K102-C12. 공개 자료의 개별 이용 조건·버전·해시 확인 | 재배포 불명확 자료는 원문 URL 및 자체 판정만 저장하고 허가 확인 | https://downloads.thebiogrid.org/BioGRID/ ; https://www.crossref.org/documentation/retrieve-metadata ; https://pure.eur.nl/ws/files/37359856/Camerer_et_al._2018_Evaluating_the_replicability_of_social_science_experiments_in_Nature_and_Science_between_2010_and_2015.pdf |
