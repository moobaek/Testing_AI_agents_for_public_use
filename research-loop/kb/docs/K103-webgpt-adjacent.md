---
id: K103-webgpt-adjacent
question_id: K103
domain: knowledge-retrieval
source: webgpt-adjacent
title: 한 질문에 정답 문서가 여럿인 다국어 검색 평가
origin: research-loop/README.md — 질문 ID별 복수 결과와 영문 질문·한영 원문 검색
---
# K103 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# K103 연구 보고서 — 한 질문의 복수 보고서와 한·영 검색: 이웃 분야의 검증 방법과 2021–2026년 동향

- 조사 기준일: 2026-11-29.
- 범위: 의학·체계적 문헌고찰, 산업 특허, 법률 문헌, 국제 팩트체크, 통계·생명정보학의 누출 방지, 조건 인식 검색과 관점 다양성 평가. Deep Research를 사용하지 않았다.
- 선행 조사: GitHub master의 research-loop/results/K103/webgpt.md를 읽었다(원본 blob SHA 95cf057f0f0beb63d00e195d903e228240b7d2e0). 기존 보고서의 MIRACL, NTCIR, HC4, NeuCLIR, SciFact, 기본 qrels 및 nDCG, α-nDCG와 paired bootstrap 설명은 반복하지 않고 새로운 적용 사례를 우선했다. 원본: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/K103/webgpt.md
- 판정 표기: **확립**은 표준·지침 또는 인용한 연구 내 관찰, **관행**은 해당 분야에 실제 쓰이는 절차, **논쟁/한계**는 일반화가 불명확하거나 평가 구성에 의존하는 결과, **제안**은 우리 라이브러리로의 전이 설계, **not found**는 이 조사에서 직접 근거를 찾지 못했다는 의미다.
- 가정: 한·영 보고서와 그래프가 동일 검색 범위에 있고, 보고서마다 시간·버전·출처·원문 위치를 추적할 수 있도록 계측을 추가할 수 있다고 가정한다. 실제 데이터 스키마, 권한, 검색 실행 결과, 독립 사람 판정 원장은 제공되지 않았다. 따라서 아래 인공 시험의 결과 외에 K103 실측 점수와 CI는 not found이다.

## 0. 결론 — 일반 검색의 정확도보다 연구 판단의 회수 가능성을 측정할 것

이웃 분야의 공통점은 문서 그 자체와 실제 판단 대상의 단위가 다르다는 데 있다. 의학은 하나의 연구를 여러 보고서에서 추출한다. 산업 특허는 여러 국가의 출원·공개문서를 하나의 특허 가족으로 묶고 다른 기술 영역의 선행기술을 별도로 평가한다. 법률은 문서 전체의 유사성이 아니라 특정 법리·문단에 연결된 근거를 찾으며, 새로운 법리 주제로 전이되는지를 검증한다. 팩트체크는 이미 검증된 주장 검색과 그 주장에 대한 증거 및 판결을 구별한다. 각 분야 근거: Cochrane Handbook 2025 §4.2.3/4.6.2 https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-04 ; Ayaou et al. 2026 https://doi.org/10.1016/j.array.2026.100720 ; Upadhya & Santosh 2025 https://aclanthology.org/2025.acl-long.683/ ; Schlichtkrull et al. 2023 https://proceedings.neurips.cc/paper_files/paper/2023/hash/cd86a30526cd1aff61d6f89f107634e4-Abstract-Datasets_and_Benchmarks.html

**우리 사례의 추가 권고(제안)**

1. 검색 결과를 문서, 보고서의 내용 복제군, 독립 연구·실험 계보, 개별 근거 단위로 나누고, 검색기 개선이 연구 판단에 새로운 정보를 가져오는지 확인한다. 보고서 자체를 없애거나 하나의 연구를 한 문서로 강제하지 않는다.
2. 한국어와 영어 외에 자연스럽게 섞어 쓴 질의를 별도 시험한다. 단일언어 검색과 교차언어 검색, 공통 혼합 corpus 검색을 구별한다.
3. 같은 명사·숫자를 쓰면서 조건만 바꾸는 최소 대조 질의로 조건 판별을 직접 검사한다.
4. 주제군뿐 아니라 출처·측정·그래프 계보를 추적하여 훈련·개발·평가 경계의 누출을 기록한다. 시점이 다른 과거 결정 재생과 신규 연구 영역 외삽을 분리한다.
5. 미판정 문서를 무작위 감사하여 qrels의 회수율 분모 자체가 얼마나 불완전한지 점검한다. 양쪽 언어의 개선과 반대 근거 회수, 조건 판단을 따로 판정한다.

이 권고의 직접적인 결합 검증은 not found. 개별 근거는 아래의 의료·특허·법률·조건 인식·다국어 연구에서 가져오되, K103의 통합 성능이라고 주장하지 않는다.

## 1. (a) 무엇을 측정하는가: 의료·법률·제어에서 가져오는 관측 단위

### 1.1 체계적 문헌고찰: record, report, study는 서로 다르다

**확립/관행.** Page et al. (2021), The PRISMA 2020 statement, BMJ 372:n71 및 explanation and elaboration, BMJ 372:n160에서는 검색 및 선별 과정에서 기록, 전문 보고서, 최종 포함 연구의 수를 구분한다. 출처: https://www.bmj.com/content/372/bmj.n71.long ; https://www.bmj.com/content/372/bmj.n160?authuser=0

Lefebvre, Glanville, Briscoe, Featherstone, Littlewood, Metzendorf, Noel-Storr, Paynter, Rader, Thomas & Wieland (2025), Cochrane Handbook v6.5.1, chapter 4, §4.6.2–4.6.4의 MECIR C39/C42는 동일 연구의 여러 보고서를 연결하며, 최종 포함 판정에는 독립적으로 일하는 최소 두 사람을 요구한다. 후속 보고서는 새 결과를 담을 수 있으므로 제거해서는 안 된다. Li, Higgins & Deeks, Handbook chapter 5도 같은 단위와 자료 충돌 해결을 설명한다. 출처: https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-04 ; https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05

K103 전이(제안):

| 층 | 관측 단위 | 예시 | 집계 방법 |
|---|---|---|---|
| 검색 노출 | query ID × 실제 문서 revision | 한글 요약, 영어 논문, 반대 사례 보고서 | 각 순위 슬롯이 시간과 읽기 비용을 사용 |
| 동일 내용 | query ID × content group | 원문과 거의 그대로 번역한 문서 | 첫 유효 노출만 신규 정보로 인정 |
| 독립 근거 | query ID × evidence origin × condition | 같은 시드 실험의 두 설명 vs 새 독립 검증 | 실험/측정/데이터 계보로 식별 |
| 명제 | claim ID@revision × evidence span | 조건 X에서만 정책 A 채택 | 조건, 비교군, 단위, 분모, 방향, 원문 위치 판정 |
| 정책 비교의 독립 단위 | topic family × language × policy | 한 질문의 구·신 조건, 한·영·혼용 표현 | 가족 내부 평균을 먼저 계산 |

가령 실험 E1에서 같은 효과량을 보고서 4개가 재인용했다면 문서 단위 정답은 4개가 될 수 있지만 독립 실험이 4번 이루어진 것은 아니다. 반면 같은 실험에서 최초 문서가 효과량을, 후속 문서가 실패 조건을 보고했다면 두 보고서를 모두 보여줄 수 있어야 한다. content group과 evidence origin의 매핑은 다대다로 허용한다. 독립 연구의 공유 원자료·시드·보정계수도 의존 관계로 남긴다. 근거의 동일성 판정은 Cochrane의 연구-보고서 연결 원칙을 응용한 것이다. https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-04

### 1.2 결정 시점에 아는 것과 나중에 아는 것

**제안.** 의학의 eligibility criteria와 팩트체크의 시간 제한, 법률의 주제 단위 평가를 합쳐 다음 평가 사건을 고정한다.

$$
q=(f,\ell,x,t,a,b),\qquad I_t=(C_t,G_t,V_t,M_t).
$$

- f: 주제 가족 ID, ℓ: ko/en/mix, x: 실제 질의 문자열, t: 검색 시점, a: 적용 조건(범위·제약·질의 의도), b: 검색/검토 예산(문서 슬롯, 원문 조회 수 또는 초).
- C_t: t까지 접근 가능한 문서 버전, G_t: 해당 시점 결정 그래프, V_t: 당시 용어 및 별칭, M_t: 당시 사용 가능한 검색 설정.
- 평가자가 확인하는 라벨은 검색기에게 공개하지 않으며, 질의 시점 이후에 입수한 근거나 결정은 그 과거 시점의 답으로 사용하지 않는다. 과거 시점에 존재했지만 현재는 폐기된 문서는 역사적 질의에서만 그 의미에 맞게 다룬다.
- 검색 정책의 출력은 정렬 문서 목록과 원출처 위치, 출처/조건 판정 요청이다. 답변 생성과 실제 정책 승인 여부는 별도 계측한다.

제어의 관측가능성과 비슷하게, 현재 입력에서 알려지지 않은 조건을 알고 있다고 가정하지 않는다는 원칙을 적용한다. 이 유추가 검색이 물리적인 제어 시스템이라는 뜻은 아니다. AVeriTeC의 시간 제한 자료 작성이 직접적인 근거다(Schlichtkrull, Guo, Vlachos, 2023, NeurIPS Datasets and Benchmarks). https://proceedings.neurips.cc/paper_files/paper/2023/hash/cd86a30526cd1aff61d6f89f107634e4-Abstract-Datasets_and_Benchmarks.html

### 1.3 경제적·운영적 목적 함수: 문서 수를 늘리는 것과 검토 가치

**제안(운영연구적 모델).** 무조건 상위 k개를 반환하는 대신 검토 비용과 중요한 근거 누락을 별도 기록한다. 근거 e가 포함된 문서 d의 포함 관계를 A_ed∈{0,1}, 선택 문서를 x_d∈{0,1}, 확인 가능한 근거를 z_e∈{0,1}로 둔다.

$$
\max_{x,z}\ \sum_{e\in E_q}w_e z_e-\lambda\sum_{d\in C_t}c_d x_d,\quad
z_e\le\sum_d A_{ed}x_d,\quad
\sum_d c_d x_d\le B .
$$

E_q는 독립 판정된 관련 근거의 집합(평가용), w_e는 중요도 점수, c_d는 검토 시간(초), B는 검토 예산(초), λ는 초당 비용을 점수로 환산하는 비율이다. 운영에서 E_q 및 A_ed의 참값을 미리 알 수 없으므로 이 식은 **오라클 상한 또는 사후 평가용**이다. 모델이 추정한 값으로 탐색을 최적화하더라도 실제 판정집으로 별도 검증한다. 반증을 담은 문서는 높은 w_e를 가질 수 있다. 문서 선택 최적화가 최종 주장 진실을 판정하지는 않는다.

근거: 체계적 문헌고찰은 높은 회수율과 검토 부담의 균형을 명시적으로 논의한다. Cochrane §4.1 및 §4.4 https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-04 ; Callaghan & Müller-Hansen, 2020, Systematic Reviews 9:273 https://doi.org/10.1186/s13643-020-01521-4 . 위 정수최적화의 K103 직접 실험, w_e/λ/B의 적정 수치, 비용 절감 효과는 not found. 물류 장부의 화폐 비용과 직접 합산하지 않는다.

## 2. (b) 이웃 분야에서 가져올 평가 방법

### 2.1 의학의 높은 회수율과 검색 종료 감사

**확립.** 의학의 체계적 고찰은 최종적으로 선택할 연구를 가능한 한 누락하지 않도록 민감도를 우선한다. Cochrane Handbook 2025 §4.4 및 §4.6 https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-04

Callaghan & Müller-Hansen (2020), Systematic Reviews 9:273의 통계적 종료 방식은 아직 검토하지 않은 문헌에서 무작위 추출하여 회수율 목표를 충족했는지 판단한다. 최근 Kempny, Annac, Wahidie, Yilmaz-Aslan & Brzoska (2026), BMC Medical Research Methodology 26:109는 ASReview의 간단한 종료 기준들이 자료에 따라 불안정함을 보고했다. https://doi.org/10.1186/s13643-020-01521-4 ; https://doi.org/10.1186/s12874-026-02866-5

K103에서는 풀링이 끝났다고 전체 관련 문서 분모를 확정하지 않는다. **제안**: 검색기 결과와 전문가의 알려진 관련 문서 집합을 합쳐 판정한 뒤, 남은 자료에서 무작위 표본을 별도로 판정한다. 고정된 1회 감사의 유한 모집단 모형:

$$
P(X=x\mid N,K,n)=
\frac{\binom Kx\binom{N-K}{n-x}}{\binom Nn}.
$$

N은 아직 판정하지 않은 문서 또는 독립 근거군 수, K는 그중 실제 관련 단위 수(미지수), n은 비복원 무작위 표본 크기, X는 표본에서 발견한 관련 단위 수다. 네 수의 단위는 동일해야 한다(문서 수끼리 또는 독립 근거군 수끼리). 모집단은 고정된 검색 시점 corpus 내부다.

목표 회수율 τ와 이미 발견한 관련 단위 A에 대해, 감사 전 회수율은 A/(A+K)다. 미달 조건 A/(A+K)<τ의 최소 정수 경계는 K0=floor[A(1/τ−1)]+1이다. 관찰값 x_obs에 대해 다음 단측 p-value로 미달 가설을 검사할 수 있다.

$$
p=\sum_{x=0}^{x_{obs}}
\frac{\binom{K_0}{x}\binom{N-K_0}{n-x}}{\binom{N}{n}} .
$$

불가능한 조합의 확률은 0으로 두며 K0>N이면 미달 가설 자체가 불가능하다. A=0인 경우에는 이 검사를 무조건 통과시키지 말고 answerability 검사를 한다. 감사 도중 얻은 관련 항목은 최종 qrels에 추가하되 위 식은 감사 전 회수율 판정이므로 계산 시점의 A를 고정한다. 반복적으로 감사하고 중간에 결과를 보고 중단할 경우 사전 설계된 순차검정 또는 다중검정 보정이 필요하다. 참조한 원 논문의 반복 종료 절차를 그대로 옮긴 것은 아니다.

예시(수학적 계산, 실측 아님): A=19, N=100, 목표 τ=0.95이면 K0=2다. n=10에서 관련 항목 0개를 찾았다면 P(X=0)=C(98,10)/C(100,10)=90×89/(100×99)≈0.8091이다. 이는 미달 가설을 5% 유의수준에서 기각할 수 없다. 상위 결과를 잘 봤다는 이유로 완전 회수라고 부를 수 없음을 보여준다.

언어별·시기별 표본 감사가 필요한 경우 층별로 N_h,K_h,n_h를 관리한다. 각 층에 대해 단측 상한을 얻고 동시 신뢰수준을 제어한 합계를 보수적인 전체 상한으로 사용할 수 있다. 작은 라이브러리는 전수 판정 우선이다. K103에서 실제 미판정 누락량과 필요한 감사 표본 크기는 not found.

### 2.2 산업 특허: 문서 집합이 아니라 특허 가족, 영역 밖 성능

Ayaou, Cavallucci & Chibane (2026), Array 100720, DAPFAM: A Domain-Aware Family-level Dataset to benchmark cross domain patent retrieval은 가족을 단위로 검색하고 국제적 중복을 줄인다. 동일 IPC 3자리 범주가 공유되는 IN과 공유되지 않는 OUT을 나누며, 인용을 관련성의 대리값으로 쓴다. 출처: https://doi.org/10.1016/j.array.2026.100720 ; 출판사 본문 https://www.sciencedirect.com/science/article/pii/S2590005626000433 ; 데이터 https://huggingface.co/datasets/datalyes/DAPFAM_patent

**제안**: K103은 문서 언어가 달라지는 효과와 주제 영역이 달라지는 효과를 분리한다. 예를 들어 물류 장부→공장 AMS→공통 물리로 넘어가는 사례는 용어가 비슷해도 학습된 관련성 기준이 달라지는 OUT 시험으로 구성한다. 실제 동일 물리 원리가 쓰이면 단순 분야 분류만으로 비관련이라고 판정하지 않는다. IPC 분류를 그대로 도입할 필요는 없다.

다음은 K103 진단 지표(제안):

$$
Gap_{\ell,\text{domain}}=\bar m_{\ell,IN}-\bar m_{\ell,OUT},
\qquad Gap_{\ell,\text{cross}}=\bar m_{\ell,\ell}-\bar m_{\ell,\neg\ell}.
$$

m은 Recall@k 또는 nDCG@k, ℓ은 질의 언어이며 두 번째 아래첨자는 문서 후보 언어 또는 영역이다. 단위는 0–1 점수 차이, ×100이면 percentage points. 언어별 후보 수·정답 수·주제 난이도를 통제한 짝 비교가 아니라면 Gap에는 구성 차이가 섞인다. 다국어 혼합 corpus에서는 문서별 원 언어와 실제 번역 렌더링 언어를 분리 기록한다.

특허 가족의 문서/문단 검색 비교는 같은 문서에서 반복되는 단락을 독립 증거처럼 더하는 방식의 위험을 보여주는 유용한 유추지만, DAPFAM의 인용 링크는 사람의 독립 graded relevance와 동치가 아니다. 영어로 통일된 텍스트이므로 DAPFAM을 한국어 교차언어 품질 기준으로 사용하는 것도 부적절하다.

### 2.3 법률 검색: 주제 구조와 문단 ID, 보지 못한 법리

Upadhya & Santosh (2025), ACL Long Papers, 13971–13993, LexCLiPR는 유럽인권재판소의 다국어 판례 안내서의 개념 계층과 영어 판결문 문단 참조를 연결한다. 법률 개념을 질의로 구성하고, 인용된 문단을 관련 자료로 표시하며, 학습 때 접하지 않은 개념에 대한 평가 분할을 제공한다. 논문 §3, §4: https://aclanthology.org/2025.acl-long.683/ ; https://aclanthology.org/2025.acl-long.683.pdf ; 데이터 및 코드 https://github.com/rohit-upadhya/lexclipr

**전이 가능:** 전체 보고서 회수 뒤 해당 주장에 필요한 문단·표·그림·그래프 간선까지 검색하는 2단계 평가. 질의에 판 번호, 정책 조건, 단위, 상태가 묶이면 그 경로를 정보 요구의 일부로 둔다. 개발 중 이미 본 주제와 처음 만나는 개념을 구분한다.

**전이 불가:** 법원의 판례 안내서가 선별한 인용을 연구 라이브러리의 원문 진실로 대체하지 않는다. LexCLiPR는 이미 인용 관계가 있는 판결문 내부의 문단 검색을 주로 다루므로 판결문 전체 corpus에서 시작하는 end-to-end 연구 검색보다 후보 범위가 좁다. 인용되지 않은 문단이 반드시 비관련인 것도 아니다.

K103에서는 다음 두 분모를 구분한다.

$$
SpanRecall@k(q)=
\frac{\left|E_q\cap\bigcup_{i\le k}E(d_i)\right|}{|E_q|},
\qquad
Hit_{span|doc}=\frac{N_{doc\ found,\ required\ span\ found}}{N_{doc\ found}} .
$$

E_q는 독립 판정한 요구 근거 위치 집합, E(d_i)는 실제 노출된 문서·문단에서 접근 가능한 평가상 회수된 근거 위치 집합이다. 첫 식은 근거 위치 회수율, 둘째 식은 정답 문서를 찾은 평가 사건에 조건부로 필요한 문단까지 찾은 사건의 비율이다. 둘째 식은 검색 실패를 분모에서 제외하므로 반드시 전체 사건 성공률도 함께 공개한다. 분모 0은 N/A. 평가 이벤트를 query 단위로 일관되게 설정한다. 이 두 지표는 LexCLiPR에서 착안한 K103 제안이며 동일 식의 검증된 공개 성능 범위는 not found이다.

### 2.4 정보검색·제어의 최소 대조: 조건 한 개만 바꾸는 실험

Weller, Chang, Yang, Yarmohammadi, Barham, MacAvaney, Cohan, Soldaini, Van Durme & Lawrie (2025), ECIR, 295–310의 mFollowIR는 원래 질의와 조건 문구를 조금 변경한 질의의 순위를 비교한다. 원래 관련 문서 일부는 조건 변경 후 비관련이 된다. 일반 nDCG가 높아도 조건에 반응하지 않는 모델이 관찰되었다. https://doi.org/10.1007/978-3-031-88711-6_19 ; https://arxiv.org/html/2501.19264 ; 영문 선행 FollowIR, Weller et al. (2025), NAACL 11926–11942 https://aclanthology.org/2025.naacl-long.597/

K103에는 제어의 입력 변화에 대한 응답 시험처럼 같은 질의에서 하나의 조건만 반전하는 시험을 추가한다. 이는 물리적인 제어 안정성이나 인과 추론을 입증하는 것이 아니라 **조건에 대한 검색 순위의 민감도**를 검증한다.

| 원질의 | 대조 질의 | 기대 변화(독립 판정 필요) |
|---|---|---|
| 과거 명칭의 채택 규칙 | 현재 명칭의 적용 규칙 | 과거 설명 문서는 역사적 참고로 남되 현행 적용 순위는 낮아짐 |
| 강제 빈 복귀가 존재할 때 평가 | 강제 빈 복귀 제거 상태의 평가 | 다른 기준판의 결론을 그대로 가져오지 않음 |
| 고정 유량에서 성립한 압력 손실 | 가변 유량에서 성립하는가 | 고정 유량 한정 결과가 직접 지지한다는 판정이 사라짐 |
| 미해결 주장에 대한 반증 | 그 주장에 대한 지지 증거 | 근거 방향은 바뀌되 중립 검색에서 두 방향 모두 보존 |
| 동일 측정에서 수량당 비용 | 동일 측정에서 전체 비용 | 단위와 분모가 다른 결과를 직접 정답으로 표시하지 않음 |

위 문장은 시험 설계 예시이지 해당 시뮬레이션의 결론을 말하는 것이 아니다. K103용 단순 대조 지표:

$$
D^-_q=\{d:r(q,d)\ge2,\ r(q',d)=0\},\quad
FlipDown=\frac{1}{|D^-_q|}\sum_{d\in D^-_q}
\mathbf1[rank(q',d)>rank(q,d)] .
$$

q'는 조건만 바꾼 질의, r은 독립 관련성 등급, rank는 1부터 시작하는 실제 고정 깊이 L에서의 순위이며 미회수는 L+1로 둔다. 분모가 0이면 N/A. q와 q'에서 둘 다 미회수인 것은 성공이 아니다. 새로 관련이 된 문서 D^+에 대해서도 FlipUp을 대칭 정의한다. 또한 두 상태 모두 관련인 근거의 유지율을 별도로 측정한다. FlipDown이 높지만 새 관련 자료를 모두 못 찾는 모델은 탈락한다.

이는 mFollowIR의 p-MRR을 단순화한 자체 진단이고 p-MRR과 수치 비교할 수 없다. 원 논문의 p-MRR은 역순위 변화의 방향과 상대적 크기를 반영하며 질의별 매크로 평균을 사용한다. 원문 §4.1 및 식(1) 참조 https://arxiv.org/html/2501.19264 . 이 보고서는 제안 지표와 원 지표를 혼용하지 않는다.

### 2.5 생명정보학과 통계: 유사도·계보를 이용한 분할

Kapoor & Narayanan (2023), Patterns 4(9):100804는 여러 과학 분야의 ML 누출 문제와 모델 기록지를 제시하고, 내전 예측에서 누출 교정 이후 복잡한 모델의 우위가 실질적으로 사라진 사례를 보고했다. https://doi.org/10.1016/j.patter.2023.100804 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10499856/

Joeres, Blumenthal & Kalinina (2025), Nature Communications 16:3337, DataSAIL은 생물학 자료의 유사성 기반 분할을 조합최적화로 표현하고 군집화 및 정수선형계획을 활용한다. 2026-02-13 addendum이 있는 논문이므로 실제 소프트웨어 도입 시 수정판도 확인해야 한다. https://www.nature.com/articles/s41467-025-58606-8 ; https://pubmed.ncbi.nlm.nih.gov/40199913/

K103 전이(제안): 질의-문서 관련성 행을 임의 분할하는 대신 **고정된 강한 연결 관계**를 먼저 묶는다. 정보 요구 번역/패러프레이즈, 같은 보고서의 revision, 동일 결정의 후속 변경, 같은 측정 자료·실험의 파생물을 식별한다. 이후 약한 의미 유사성은 가중 간선으로 저장한다. 모든 일반 개념 연결을 동일 가족으로 강제하면 거대 연결요소가 될 수 있으므로 강한 등가/파생 관계와 단순 개념 참조를 구별한다.

$$
L_{cross}=\frac{\sum_{i<j}w_{ij}\mathbf1[s_i\ne s_j]}{\sum_{i<j}w_{ij}},
\quad
\min_s \sum_{i<j}w_{ij}\mathbf1[s_i\ne s_j]
$$

s_i∈{train,dev,test}는 가족 또는 항목의 분할, w_ij≥0은 사전 정한 유사도/계보 간선 가중치(무차원). 강한 연결은 s_i=s_j 제약, 언어·주제·질의 유형·분할 크기는 균형 제약으로 둔다. 분모가 0이면 L_cross는 N/A이다. 이 식은 DataSAIL의 정확한 구현을 재현한 것이 아니라 유사도 누출 최소화의 K103 간략형이다.

독립 평가의 두 과업을 분리한다.

- 신규 질의 평가: 기존 인덱스의 공개 문서를 찾는 것이 목적이다. 같은 corpus를 인덱싱했다고 자동으로 누출은 아니다. 다만 테스트 qrels, 테스트 쌍의 랭킹 라벨 및 파생 훈련쌍을 사용하면 무효다.
- 신규 연구 영역 평가: 이전에 정답 판단을 학습하지 않은 가족·측정·자료의 신규 유입 시점으로 분할한다. 테스트 문서는 결정 시점에 실제 존재하는 경우에만 인덱스에 추가한다. 새 자료가 들어왔지만 검색기가 그 관련성 정답을 보지 못한 상태를 재현한다.

일반 참조문서가 여러 연구에서 공유되는 경우에는 원출처 교집합률과 직접 파생 쌍 누출을 나누어 보고한다. 모든 동일 원출처를 훈련과 테스트에서 제거하는 것은 운영 시나리오와 불일치할 수 있다. K103의 실제 분할에 따른 점수 부풀림량과 최적 유사도 cutoff는 not found. 생물 분자 유사도나 그 논문의 점수 자체를 이식하지 않는다.

### 2.6 팩트체크와 관점 검색: 같은 주장, 여러 보고서, 서로 다른 근거

**확립(연구 범위 내).** Pikuliak, Srba, Moro, Hromadka, Smoleň, Melišek, Vykopal, Simko, Podroužek & Bieliková (2023), EMNLP 16477–16500의 MultiClaim은 여러 언어에 나타난 주장을 과거 검증 기록과 매칭한다. 2025년 MultiClaim v2는 관계 종류와 원 출처·시각을 제공한다. https://aclanthology.org/2023.emnlp-main.1027/ ; https://zenodo.org/records/15413169

Peng et al. (2025), SemEval 2498–2511, Task 7은 단일언어 및 교차언어 주장의 매칭을 평가했다. https://aclanthology.org/2025.semeval-1.323/ ; https://aclanthology.org/2025.semeval-1.323.pdf . 그 논문의 success@10은 다음과 같은 적어도 한 개의 정답을 찾는 사건 비율이다.

$$
Success@k=\frac1N\sum_{q=1}^N\mathbf1[R_q\cap L_q^k\ne\varnothing].
$$

N은 평가 질의(소셜 게시물) 수, R_q는 알려진 매칭 집합, L_q^k는 상위 k개 목록, 지표는 무차원 비율이다. 이는 K103의 복수 독립 근거 회수율을 대신할 수 없다. 정답이 5개인데 1개만 찾은 질의에서 Success=1, Recall=1/5이다(산술 예시). 최신 MultiClaimNet(Panchendrarajan, Míguez Pérez & Zubiaga, 2025, Findings EMNLP 11203–11215)은 여러 언어의 비슷한 주장을 군집화하나 대규모 군집에는 자동 유사성·LLM 판정도 사용한다. https://aclanthology.org/2025.findings-emnlp.599/ ; https://zenodo.org/records/15100352

AVeriTeC(Schlichtkrull, Guo & Vlachos, 2023, NeurIPS 36)와 2024 FEVER 공유 과업은 실제 웹 근거를 질문-답으로 분해하고 지지/반박/증거 불충분/상충 증거와 같은 결론을 검토한다. https://proceedings.neurips.cc/paper_files/paper/2023/hash/cd86a30526cd1aff61d6f89f107634e4-Abstract-Datasets_and_Benchmarks.html ; https://fever.ai/2024/task.html

Chen & Choi (2025), NAACL 8508–8528, BERDS는 다양한 관점이 필요한 질의에서 여러 관점을 회수하는 과업을 평가했다. 자동 판정기를 사용한다는 제한이 있다. https://aclanthology.org/2025.naacl-long.431/ . Song, Kim & Kim (2026), EMNLP 59459–59478, MULTI3IR도 여러 관점, 도메인, 모달리티의 검색을 다루며 한 관점에 집중하는 검색기를 개선하는 방법을 연구했다. https://aclanthology.org/2026.emnlp-main.2617/ ; https://arxiv.org/abs/2608.30949

K103 전이(제안): 다각도 보고서에 대해서는 독립 판정된 요구 관점 집합 P_q(예: 적용 조건, 정량 실험, 반대 증거, 비용/제약, 외부 유추)를 정의한다. 한 관점에 몇 개 보고서가 있더라도 다른 관점의 대체품은 아니다.

$$
Coverage_P@k(q)=\frac{\sum_{p\in P_q}w_p\mathbf1[\exists d\in L_q^k:\ H(q,d,p)=1]}{\sum_{p\in P_q}w_p}.
$$

H는 독립 평가자가 해당 관점의 실질 근거를 제공한다고 판정한 이진값, w_p>0은 사전 등록된 중요도 가중치(무차원). 분모는 해당 질의에서 요구되는 관점 가중치 총합이다. 주장 방향 y(c,e)를 support/refute/conditional/insufficient/unrelated로 따로 기록한다. 반대 근거가 실제로 존재하는 경우에만 반대 근거 회수율 분모에 넣는다. 증거가 없는 곳에서 억지로 양쪽 입장을 만들어내지 않는다. 중립 질의에서는 증거의 방향에 관계없이 relevant일 수 있다. 한 방향을 명시한 질의에서는 별도 관련성 규칙을 적용한다. BERDS의 주관적 논쟁에서 관점을 균등 노출하는 것과 기술 연구에서 근거의 질을 평가하는 것은 같지 않다.

## 3. (c) 2021–2026년 실제 수치: 무엇을 옮길 수 있는가

### 3.1 산업 기술 텍스트: 2026년 교차언어 격차

Astaraki, Khodadad, Namazi, Saloot, Moghadam, Mahyar & Samiee (2026), EMNLP Industry, ChemCLIR-Bench: Benchmarking Cross-Lingual Information Retrieval in Multilingual Chemical Patents는 5개 언어, 8개 임베딩 모델을 대상으로 화학 특허 검색을 조사했다. 저자 초록의 최고 성능 모델 Recall@10은 단일언어 0.72, 교차언어 0.53이다. 원 출처: https://aclanthology.org/2026.emnlp-industry.175/ ; https://arxiv.org/abs/2609.23231

- 차이 = 0.53−0.72=−0.19 점수(−19 percentage points).
- 단일언어 점수 대비 상대 감소 = 0.19/0.72≈26.4%.
- 순위 컷오프는 문서 10개, Recall 단위는 비율이다. 논문 PDF/HTML 본문과 배포처의 직접 열람은 캐시 오류였다. 따라서 정확한 언어별 qrels 작성 절차·평균 분모·신뢰구간·한국어 포함 여부·라이선스는 not found로 둔다. 초록의 수치만 보고한다.
- 이는 산업 텍스트의 교차언어 격차를 독립 시험할 필요성을 뒷받침한다. K103에서 19점 하락할 것이라는 예측, 모델의 구매·채택 기준, 한국어 성능 근거로는 쓰지 않는다.

### 3.2 가족 단위 특허 벤치마크

Ayaou et al. (2026), Array DAPFAM: 1,247개 질의 가족, 45,336개 대상 가족, 49,869개 평가 관계, 249개 실험 설정이다. 논문의 대략적인 영역 밖 성능은 영역 안의 약 1/5 수준이다. 논문은 Recall@100 및 nDCG@100과 문단 점수 가족 집계 방식 비교를 제공한다. 판정 링크는 인용 기반이며 영어 텍스트로 통일되어 있다. https://doi.org/10.1016/j.array.2026.100720 ; https://arxiv.org/abs/2506.22141 ; https://huggingface.co/datasets/datalyes/DAPFAM_patent

이 비율은 도메인 분류와 인용 표본 추출에 의존하므로 보편적 효과 크기가 아니다. OUT의 관련성 난이도와 데이터 구성 차이를 단순한 모델 결함으로 귀속하지 않는다. 원문 개별 설정별 수치·CI를 다시 계산하지 않았다. K103에 전이되는 것은 가족 회수 단위 및 IN/OUT 성능 분리다.

### 3.3 혼용 질의: MiLQ의 언어별 실험

Kim, Kang, Hwang, Kim, Ok & Lee (2025), EMNLP 22643–22659, MiLQ. 저자들은 CLEF와 NeuCLIR22의 기존 질의를 토대로 자연스러운 혼용 표현을 구성하고 3명의 이중언어 평가자가 질의 품질/선호를 심사했다. 이는 새로운 문서별 관련성 판정을 세 사람이 했다는 뜻이 아니다. 8개 원 언어 중 한국어는 없다. 논문 Table 3 (p.22646)의 영어 문서 검색 MAP@100(%)을 옮기면:

| 모델 | 저자 분류 low resource: 원언어 | low resource: 혼용 | high resource: 원언어 | high resource: 혼용 | 영어 단일언어 |
|---|---:|---:|---:|---:|---:|
| BM25 | 12.35 | 38.35 | 8.56 | 34.92 | 48.71 |
| 번역→BM25 | 41.07 | 48.10 | 46.01 | 47.08 | 같은 영어 기준 비교 |
| Mono-Distill | 9.53 | 36.34 | 41.32 | 52.26 | 57.93 |
| 번역→Mono-Distill | 50.14 | 56.92 | 56.25 | 56.78 | 같은 영어 기준 비교 |

표 원출처(페이지 이미지 확인): https://aclanthology.org/2025.emnlp-main.1153.pdf ; 서지 https://aclanthology.org/2025.emnlp-main.1153/ . 해당 열은 논문이 정의한 언어 집단의 집계이고 한국어 데이터로 산출된 값이 아니다.

AP@100의 통상적인 표현은 순위 i에서 관련 문서를 얻을 때의 Precision@i를 관련 문서 수로 정규화한 값이고 MAP은 유효 질의 평균이다. 이를 이 보고서의 Recall@k 및 nDCG와 동일시하지 않는다. MiLQ는 논문 부록 B에 MAP@100과 nDCG@20을 명시한다. AP의 구체적인 cutoff 분모 구현은 사용한 evaluator에 고정한다. 표의 %는 평균 AP×100이다.

전이: 사용자가 'idle cost 장부', 'wafer 건조 residual moisture'처럼 핵심 기술 명칭을 영어로 유지한 실제 한·영 혼용 질의를 평가한다. 번역 검색 팔과 원문 보존 팔을 같은 의도 짝으로 비교한다. MiLQ 수치에서 혼용이나 번역이 특정 설정에서 도움이 되었다고 해서 모든 언어·문서 언어·전문 용어에 동일한 이점이 있다는 결론은 내릴 수 없다. 한국어를 포함한 동일 설계의 수치 not found.

### 3.4 조건 인식 검색: nDCG와 조건 순위 변화의 분리

mFollowIR (Weller et al., ECIR 2025) Table 2: Persian 40, Chinese 43, Russian 40개 질의, 총 123개. 질의당 평균 관련 문서가 원 조건 10.0–10.8개에서 변경 조건 5.4–5.9개로 달라졌다. 원래 qrels 및 변경 qrels가 쌍을 이룬다. Table 3/4의 언어별 평가에서 예시 모델의 집계 수치:

| 설정 | 모델 | 평균 nDCG@20 | 평균 p-MRR(논문 표, ×100 표시) |
|---|---|---:|---:|
| 영어 질의→외국어 문서 | Jina-reranker-v2-multi | 0.503 | −2.7 |
| 영어 질의→외국어 문서 | FollowIR-7B | 0.287 | 7.6 |
| 각 외국어의 같은 언어 검색 | mE5-large | 0.453 | −4.6 |
| 각 외국어의 같은 언어 검색 | Promptriever-Llama3.1 | 0.541 | 5.2 |

출처: 논문 Table 2–4 및 §4.1, §5 https://arxiv.org/html/2501.19264 . nDCG는 무차원 점수, p-MRR은 조건 때문에 비관련이 된 문서의 원/변경 순위 변화에 기반한 −1~1 지표를 논문 표에서 ×100 표시한 값이다. 해당 과업은 검색 전체가 아니라 주로 1,000개 풀 재순위화이며 한국어 없음. p-MRR이 더 높다고 전체 검색 recall이 더 높은 것은 아니다.

전이: 현재 검색기가 조건을 이해하는지 별도 계측할 이유가 충분하다. 우리 데이터의 이 수치나 p-MRR 합격 기준은 not found.

### 3.5 법률과 팩트체크의 판정량·의존성

| 연구 | 보고된 숫자 및 분모 | 전이와 한계 |
|---|---|---|
| LexCLiPR, Upadhya & Santosh, ACL 2025 | 7개 질의 언어, 고유 질의 7,313개, 질의–판결문 27,718쌍; 판결문당 28–942개 문단, 질의–판결문당 평균 관련 문단 비율 약 2.36%(문단 수 분모), 범위 0.11–19.64% | 문단 회수 난이도 및 주제 unseen split. 법리 안내서 인용 기반, 영어 판결문 한정. https://aclanthology.org/2025.acl-long.683.pdf |
| EUR-LexRD, Koolen, Natural Legal Language Processing Workshop 2026, 101–118 | 영어 판결 20,697개, 질의 100개, 7개 후보 생성 전략, 12,365개 질의–후보 쌍을 법률 전문가 9명이 4단계 관련성으로 심사 | 긴 문서의 도메인 전문가 qrels 사례; 모든 쌍에 9명이 각각 판정한 것은 확인되지 않음. 영어 전용. https://aclanthology.org/2026.nllp-1.11/ ; https://doi.org/10.48804/TK4IER |
| MultiClaim v2, Moro et al., Zenodo 2025 | 약 435k 검증 주장, 89k 게시물, 105k 연결 쌍; 각 게시물에 최소 1개 매칭(반올림된 총수) | 평균 약 1.18 연결/게시물(105/89의 계산), 여러 매칭은 가능하나 전문가가 독립 판정한 완전한 qrels 아님. https://zenodo.org/records/15413169 |
| AVeriTeC, Schlichtkrull et al., NeurIPS 2023 | 실제 주장 4,568개, 50개 검증 기관, verdict 일치도 κ=0.619(무차원) | 주장과 웹 근거를 분리하고 시간 제한, 다단계 심사. 한국어 retrieval 성능으로 전이 불가. https://proceedings.neurips.cc/paper_files/paper/2023/hash/cd86a30526cd1aff61d6f89f107634e4-Abstract-Datasets_and_Benchmarks.html |
| BERDS, Chen & Choi, NAACL 2025 | 기존 검색기의 모든 요구 관점 회수 성공 사례 33.74%(평가 예제 분모) | 관점 완전 회수를 별도로 점검할 이유. 자동 평가 및 논쟁 질문 기반이므로 과학적 증거의 진실/정확도와는 다름. https://aclanthology.org/2025.naacl-long.431/ |
| MULTI3IR, Song, Kim & Kim, EMNLP 2026 | 약 104.9k Stack Exchange 질의에 관점 설명 부여 | 다관점 retrieval 데이터 구축 참고. 독립 한·영 기술 전문가 qrels 및 라이선스 확인 not found. https://aclanthology.org/2026.emnlp-main.2617/ |

### 3.6 희소한 관련성과 판정 누락: 최근 의료 결과 및 과학 ML

| 자료 | 관측 수치 | 전이 조건 |
|---|---|---|
| SYNERGY, ASReview 공개 데이터 | 26개 문헌고찰의 169,288개 기록 중 2,834개 포함(1.67%); 저장소 표에서 Nelson_2002 80/366=21.9%, Brouwer_2019 62/38,114≈0.2%(반올림) | 관련성 희소도가 주제별로 다르므로 평가 양성 수와 풀 깊이를 공개. 연구 선정 라벨은 기술 주장 진실이나 한·영 graded qrels가 아님. https://github.com/asreview/synergy-dataset |
| Kempny et al., BMC Med Res Methodol 2026 | 5개 SYNERGY 자료에 35,000회 자동화 제목·초록 선별 시뮬레이션. 모든 기존 양성을 찾을 때까지 평균적으로 선별한 문서 비율이 자료별 2.9–76.9%. 첫 종료 기준은 2% 시뮬레이션에서만 신뢰 가능했다고 보고. | 고정된 상위 몇 %를 봤다는 것만으로 완전 회수 선언 금지. 연구 내 모델·데이터에서의 수치. https://doi.org/10.1186/s12874-026-02866-5 |
| Kapoor & Narayanan, Patterns 2023 | 선행 문헌 조사에서 17개 과학 분야 294편에 누출 문제가 확인됐다고 보고 | 이 수는 전체 과학 ML 논문을 분모로 한 발생 확률이 아니다. K103도 가족·시간 누출 감사를 기록. https://doi.org/10.1016/j.patter.2023.100804 |

요약: 산업/법률 자료의 순위 성능, 관점 완전성, 의료의 문서 회수율, 팩트체크의 매칭 성공률, 일치도는 서로 다른 양이다. 단위와 분모가 같아도 corpus와 판정 조건이 다르면 효과량을 직접 합산하지 않는다.

## 4. (d) 공개 검증 자료 — 독립 관련성 판정과 접근 조건을 구별

'복수 관련성 판정'의 의미를 두 가지로 나눈다. (i) 한 질의에 복수 관련 문서/문단 및 다수의 질의-문서 판정이 있는가, (ii) 동일한 질의-문서 쌍을 복수 독립 사람이 판정했고 개별 판정까지 공개하는가. (i)는 검색 평가에 필요한 기본 요건, (ii)는 판정 자체의 변동성을 연구하기 위한 더 강한 조건이다. 둘을 혼동하지 않는다.

| 자료·배포처 | 판정 성격 및 언어 | 접근 조건 및 검증할 것 | K103 용도 |
|---|---|---|---|
| MiLQ 2025 https://catalogue.elda.org/en-us/repository/browse/ELRA-E0047/ ; https://github.com/jonghwi-kim/milq | 1,782개 혼용 질의, 8개 원 언어+영어; CLEF/NeuCLIR 기존 문서 qrels 재사용. 3인 질의 품질 판정은 문서 relevance 다중 독립 판정이 아님 | ELRA Evaluation Use 무료, underlying CLEF corpus 별도. CLEF 2000–2003 E0008은 다언어 qrels 및 corpus를 포함하고 카탈로그 평가 라이선스 150–1,000유로(기관·회원 조건별), https://catalogue.elra.info/en-us/repository/browse/ELRA-E0008/ . NeuCLIR 부분의 원 자료 권리 별도. 한국어 없음 | 혼용 질의·번역 시험, 여러 관련 판정 재사용. 원문 qrels 권리 확인 |
| mFollowIR 2025 https://github.com/orionw/FollowIR ; https://huggingface.co/datasets/mteb/mFollowIR ; https://arxiv.org/html/2501.19264 | 원/변경 조건 쌍, 다수 관련 문서 qrels, Persian/Chinese/Russian 및 영어 질의. 원 TREC 자료 및 조건 변경 심사 | 공개 코드 및 데이터. HF 전처리판·원문 corpus의 전체 재배포 라이선스와 동일 쌍 복수 raw 판정은 not found, 필요 시 원 수집 자료 조건 확인 | 조건별 qrels flip, 언어별 비교. 공개 풀에서 같은 후보로 재순위화 |
| MultiClaim v2 https://zenodo.org/records/15413169 | 다언어 주장-게시물 다중 연결, claimreview schema/backlink/유사성 관계. 전체 독립 수작업 pair 판정이 아님 | 공개 메타데이터, 파일 제한. 기관 이메일로 비상업 연구용 요청, 재공유·재식별 금지; 원 fact-check 전문 미제공 | 번역·재게시·동일 주장 그룹의 약한 판정/오류 분석; 기업 제품 학습에 그대로 사용하지 않음 |
| MultiClaimNet https://zenodo.org/records/15100352 | 3개 주장 군집 데이터, 대규모 부분 자동판정, 78언어 85.3k 주장이라는 논문 보고 | 제한 접근, 상세 이용 허가 확인 필요. 독립 인간 qrels 아님 | 의미 중복 연결 후보 생성 및 독립 감사. https://aclanthology.org/2025.findings-emnlp.599/ |
| LexCLiPR https://github.com/rohit-upadhya/lexclipr | 7언어 질의→영어 판결 문단 다중 인용 관계. 간접 감독, seen/unseen 분할 | 공개 데이터/코드 저장소; 명시 데이터 라이선스와 원문 재배포 조건 not found. HUDOC 원문 https://hudoc.echr.coe.int/ | 근거 문단 ID, 새 주제 평가; 독립 graded qrels 대체 불가 |
| EUR-LexRD https://doi.org/10.48804/TK4IER | 4단계 전문가 판정 다수, 영어만 | KU Leuven RDR 공개 CC BY 4.0, 표기 의무. 데이터 버전 2.0; 실제 압축본 다운로드 미실행. https://rdr.kuleuven.be/dataset.xhtml?persistentId=doi%3A10.48804%2FTK4IER | 기술 전문 문서 qrels 작성 절차, 섹션별 검색; 다국어 검증은 아님 |
| DAPFAM https://huggingface.co/datasets/datalyes/DAPFAM_patent | 가족 단위 인용 양성/추출 음성, 영어, IN/OUT 분류 | HF 카드 CC BY-NC-SA 4.0, 비상업 조건 및 동일조건 배포. 개별 판정 독립 전문가 라벨 아님 | 독립 근거 가족 집계 및 도메인 분할 연습 |
| ChemCLIR-Bench https://github.com/MohammadKhodadad/Multi-Lingual-QAC | 다언어 산업 특허 검색, 초록에서 5언어 확인 | 저자 논문은 데이터·코드 공개를 명시하나 repo 및 PDF 직접 열람 캐시 오류, 실파일·라이선스·판정 방법 not found | 권한과 qrels 내용 확인한 뒤 교차언어 외삽 시험 후보 |
| SYNERGY https://github.com/asreview/synergy-dataset | 문헌고찰별 원 저자 포함/제외 이진 판정, 여러 관련 기록. 한·영 교차언어 집합 아님 | CC0 1.0, OpenAlex 메타데이터 기반, 원 논문 전문 권리 별도. 다운로드 명령 pip install synergy-dataset 및 python -m synergy_dataset get | 미판정 풀의 통계적 감사 및 희소 관련성 |
| AVeriTeC https://fever.ai/2024/task.html ; https://proceedings.neurips.cc/paper_files/paper/2023/hash/cd86a30526cd1aff61d6f89f107634e4-Abstract-Datasets_and_Benchmarks.html | 웹 출처·QA evidence와 verdict, 다단계 사람 심사. 한·영 다언어 qrels는 아님 | 공유 과업 공개 페이지; 전체 웹 문서 재배포 권리 not found | 주장-증거 분리 및 시점·충분성 절차 |
| Extended CLEF eHealth, Saleh & Pecina 2019(최근 연구 이전의 의료 비교 자료) https://ufal.mff.cuni.cz/biblio/attachments/2019-saleh-p6352524232017549874.pdf ; http://hdl.handle.net/11234/1-2925 | 영어 의료 웹 약 100만 문서, 166 질의의 8언어판, 추가 pooling qrels. 한국어 없음 | 논문 초록 및 배포 식별자는 찾았으나 handle 접근 및 상세 라이선스 확인 not found | 의료의 다언어 다중 문서 관련성 참고; 취득 조건 검증 전 실행 금지 |

실제 한국어/영어가 모두 있고 다중 문서 사람 판정이 있는 기존 MIRACL/NTCIR는 선행 보고서의 자료에 연결한다(중복 설명 생략): https://aclanthology.org/2023.tacl-1.63/ ; https://research.nii.ac.jp/ntcir/permission/ntcir-5/perm-en-CLIR.html . MIRACL은 각 언어 단일언어 검색, NTCIR에는 교차언어 자료가 있다는 차이가 있다. 새 자료만으로 한·영 혼합 corpus의 versioned claim/evidence 평가를 완전히 충족하는 공개 컬렉션은 not found이다. 또한 나열한 자료 전체에서 동일한 pair의 독립 복수 사람 원시 판정이 모두 공개된다는 근거도 not found. 별도로 자체 판정집을 구축한다.

## 5. (e) 비교 실험 설계와 실제 실행한 작은 계산 검증

### 5.1 공개 데이터와 자체 held-out 시험을 구별한 실험 계약(제안)

공개 데이터 목적: mFollowIR의 Persian/Chinese/Russian과 영어 질의 조건 쌍에서 조건 변경 관련성 판단을 확인한다. MiLQ는 혼용 질의의 평가법, LexCLiPR는 문단 및 unseen split, DAPFAM은 가족/영역 단위 집계, SYNERGY는 감사 방법을 점검한다. 한국어와 영어 검색 성능은 자체 qrels 및 선행 보고서의 한국어 자료로 평가한다. 출처: https://arxiv.org/html/2501.19264 ; https://aclanthology.org/2025.emnlp-main.1153/ ; https://aclanthology.org/2025.acl-long.683/ ; https://doi.org/10.1016/j.array.2026.100720 ; https://github.com/asreview/synergy-dataset

운영 시험:

| 팔 | 설명 | 통제 변수 |
|---|---|---|
| B0 | 현재 운영 검색기를 그대로 동결(없으면 BM25와 명시된 한·영 분석기) | 실제 사용 인덱스, 필터, 언어, latency 예산 |
| B1 | B0 + 동결된 별칭/번역 경로, 원문 보존 | 같은 corpus, 같은 후보 예산, 모델/번역 버전 |
| B2 | B1 + 조건/시점 기반 rerank | 조건 미기록은 unknown, 미래 revision 차단 |
| B3 | B2 + 원 근거군·관점 중복 억제/다양성 rerank | 동일 k, 순위 슬롯과 문서 예산을 유지 |

추가 실험은 번역, 조건, 중복을 하나씩 꺼서 효과를 분리한다. B0를 현재 시스템이 아니라 의도적으로 약한 기준으로 바꾸지 않는다. 공통 qrels 판정에 검색 팔의 이름·랭킹을 감춘 두 평가자가 각 쌍을 독립 심사하고, 불일치 원판정을 보존한다. Cohen κ와 혼동행렬은 원판정 품질 진단용이다. 의료의 독립 심사 지침 https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-04 .

질의 언어별로 ko→ko, ko→en, en→ko, en→en과 ko/en→공통 혼합 corpus를 별도 시험한다. mix→혼합 corpus는 추가 독립 진단 계층으로 둔다. 같은 의도에 대해 실제 이중언어 작성자가 확인한 쌍을 쓰고 기계 번역을 유일한 기준으로 삼지 않는다. 각 문서/근거의 가용성을 스냅샷으로 봉인한다. 한 평가 가족의 구·신 조건과 번역 및 파생 qrels를 같은 split에 둔다. 새 주제군에 대한 held-out 사례는 예컨대 '고정 총유량 검증에서 가변 유량으로 외삽 가능한가?'라는 질문의 한국어·영어·혼용과 최소 조건 변경들을 함께 묶는다. 이는 **제안된 시험 질문**이지 특정 물리 엔진의 정답을 미리 지정한 것이 아니다.

공개 mFollowIR 재현의 구체 순서: 원 논문 코드 https://github.com/orionw/FollowIR 의 커밋 및 HF https://huggingface.co/datasets/mteb/mFollowIR 의 revision을 고정 → 언어별 corpus/원 질의/변경 질의/qrels와 동일 후보 풀을 보존 → 원 조건과 변경 조건 각각 동일 baseline과 후보 모델을 재순위화 → 각 질의별 Recall@k/nDCG@k 및 원문 p-MRR을 내보냄 → 질의 쌍으로 bootstrap. 문서 원본과 이용 조건을 확인하고 qrels 관계의 키를 실제 스키마에 맞춘다. 모델·데이터 파일 다운로드와 실제 공개 벤치마크 재실행은 하지 않았다. 최신 실행 명령 및 개별 query run은 not found. 공개 자료 결과는 한국어 성능을 대신하지 않는다.

### 5.2 공통 점수·언어별 구간

기본 지표 정의는 선행 보고서와 호환한다. Järvelin & Kekäläinen (2002), ACM TOIS 20(4):422–446 https://doi.org/10.1145/582415.582418 ; NIST 구현 https://raw.githubusercontent.com/usnistgov/trec_eval/main/m_recall.c ; https://raw.githubusercontent.com/usnistgov/trec_eval/main/m_ndcg_cut.c .

$$
Recall@k(q)=\frac{|\{d_1,\dots,d_k\}\cap R_q|}{|R_q|},
\quad R_q=\{d:r(q,d)\ge2\},
$$

$$
nDCG@k(q)=\frac{\sum_{i=1}^{k}r(q,d_i)/\log_2(i+1)}
{\sum_{i=1}^{k}r^\downarrow_i(q)/\log_2(i+1)} .
$$

r=0,1,2,3은 확정 관련성 등급, r_i^↓는 같은 qrels에서 내림차순 정렬한 이상 등급, k는 문서 슬롯, Recall 분모는 **전체 판정 관련 문서 수**이며 미판정 U와 비관련 0을 저장상 구별한다. nDCG는 선형 gain, 로그 할인으로 고정한다. 분모 0인 질의는 N/A로 건수를 공개한다. 지표는 무차원 [0,1], 점수차 ×100=percentage points. 실제 k=10/20 등 운영 계약을 개발 자료에서 확정한다. 이는 제안값이다.

추가 독립 근거 회수율은 같은 실제 k개 문서에 노출된 관련 독립 근거군 수를 전체 판정 관련 근거군 수로 나눈다. 판정 기준과 source group mapping의 버전을 봉인한다. 조건에 맞지 않는 문서는 원 근거군이 같더라도 그 조건의 성공에 자동 포함하지 않는다.

통계 단위는 질의 행보다 가족이다. 비교 가능한 가족 f의 해당 언어 질의 수 n_{fℓ}에 대해

$$
x_{A,f,\ell}=n_{f\ell}^{-1}\sum_{q\in f,\ell}m_A(q),\quad
\delta_{f,\ell}=x_{B_j,f,\ell}-x_{B_0,f,\ell},
\quad \widehat\Delta_\ell=F_\ell^{-1}\sum_f\delta_{f,\ell}.
$$

F_ℓ는 두 팔에서 해당 지표가 유효한 가족 수다. 동일 가족의 모든 질의/언어/조건/팔을 함께 복원추출하며 언어마다 95% percentile CI, 양 언어 공통 가족의 언어 차이 CI를 계산한다. 실제 언어 차이는 동일 bootstrap draw에서 Δ_ko−Δ_en을 계산한다. 질의의 빈도를 운영상의 가중치로 활용하고 싶다면 가족균등 결과와 별도 보고한다. Bootstrap/paired 비교의 일반 근거: Smucker, Allan & Carterette (2007), CIKM https://doi.org/10.1145/1321440.1321528 ; 가족 의존 구조·외삽 평가 참고 DataSAIL https://www.nature.com/articles/s41467-025-58606-8 . 소수 군집의 percentile CI는 보장된 정확한 구간이 아니며 실제 K103의 분산 및 필요한 표본 수는 not found. 개발 가족에서 효과 크기와 분산을 추정해 계획을 봉인한다.

### 5.3 실행 결과가 있는 인공 held-out 계산 검증

아래는 **인공 fixture, 실제 문자열 검색 계산**이다. 실데이터·공개 벤치마크·독립 인간 평가 결과는 아니다. 기존 일반 조사와 달리 사전 지정 순위가 아니라 작은 corpus를 실제 문자열 일치 정책으로 정렬했다. 가상 4개 test 가족(각각 조건 2개, 언어 2개), 24개 가상 문서, 언어당 8개 질의·4개 가족, k=3을 사용한다. 훈련은 없으며 4개 가족 전체를 평가 전용으로 간주한다. 가상 사전은 입력과 함께 정의한 설정이어서 독립 hold-out 학습 검증이라고 부를 수 없다. 한 별칭을 의도적으로 누락시키고 한 문서의 조건 메타데이터는 unknown으로 두어 failure path를 남겼다.

각 가족의 첫 조건에는 직접 보고서 a와 번역 복제 b(관련성 3, 동일 S1), 독립 근거 c(등급 2, S2)가 있다. 둘째 조건에는 d(3, S3), e(2, S4)가 있고 배경 g는 양 조건에서 1이다. 상대 조건 및 다른 가족의 문서는 0이다. 첫 조건의 문서 Recall 분모=3, 둘째=2, 양 조건 모두 독립 근거군 분모=2이다. a/b 중 하나의 회수로 같은 증거군의 회수가 충족된다. 실제 사람이 이렇게 라벨을 부여했다는 주장은 아니다.

- P0: 정확히 일치하는 토큰 집합의 교집합 수(단순 baseline, BM25라고 부르지 않음).
- P1: 사전 별칭 정규화 + 알려진 다른 조건의 문서는 3점 감점. 조건 없음 '*'와 unknown '?'는 감점하지 않는다. 원본과 번역 중복을 rerank하지 않아 일부 순위 슬롯을 함께 차지한다.
- 전체 corpus를 검색 대상으로 하고, 동점은 가족 번호·문서 문자 순이다. 메타데이터 외의 정답 라벨은 랭킹 점수에 사용하지 않는다. 인공 사전과 조건 표기 자체가 fixture에서 만든 것이므로 점수는 방법 효과의 독립 증거가 아니다.

다음 Python 3 표준 라이브러리 코드로 순위, 지표, CI를 재현할 수 있다. 이번 조사에서 실제 실행하였다. 고정 4개 가족의 4^4=256개 모든 순서 있는 복원추출을 열거하고 선형 보간한 분위수를 사용했다. 수식 근거는 §5.2이며 그룹 지표는 제안 정의다.

~~~python
from itertools import product
from math import log2
from statistics import mean

F = [
    ('idle','정지','legacy','구형','current','현행'),
    ('drying','건조','dry','건기','humid','습윤'),
    ('pump','펌프','low','저압','high','고압'),
    ('fault','고장','open','미해결','closed','해결')
]
# 가상 고정 사전: 고장 별칭 누락
alias = {ko: en for f in F for en,ko in zip(f[::2],f[1::2])
         if ko != '고장'}

def toks(s, expand=False):
    return {alias.get(t,t) if expand else t for t in s.split()}

docs = []
for f,(en,ko,x,xk,y,yk) in enumerate(F):
    rows = [
        ('a',f'{ko} {xk}',x,'S1'),
        ('b',f'{en} {x}',x,'S1'),
        ('c',f'{en} evidence {x}',x,'S2'),
        ('d',f'{en} {y}',y,'S3'),
        ('e',f'{ko} evidence {yk}',y,'S4'),
        ('g',f'{en} {ko} background','*','S5')
    ]
    if f == 2:
        rows[2] = ('c',f'{en} evidence {x}','?','S2')
    docs += [(f,*r) for r in rows]

def grade(doc,f,state):
    j,d,*_ = doc
    if f != j:
        return 0
    return ({'a':3,'b':3,'c':2,'g':1} if state == 0 else
            {'d':3,'e':2,'g':1}).get(d,0)

def run(f,lang,state,arm):
    en,ko,x,xk,y,yk = F[f]
    c,ck = (x,xk) if state == 0 else (y,yk)
    q = f'{ko} {ck} evidence' if lang=='ko' else f'{en} {c} evidence'
    def score(d):
        s = len(toks(q,arm==1) & toks(d[2],arm==1))
        if arm and d[3] not in (c,'*','?'):
            s -= 3
        return s
    top = sorted(docs,key=lambda d:(-score(d),d[0],d[1]))[:3]
    gs = [grade(d,f,state) for d in top]
    ideal = sorted([grade(d,f,state) for d in docs],reverse=True)[:3]
    r = sum(g>=2 for g in gs)/sum(grade(d,f,state)>=2 for d in docs)
    nd = sum(g/log2(i+2) for i,g in enumerate(gs))/sum(
        g/log2(i+2) for i,g in enumerate(ideal))
    gr = len({d[4] for d,g in zip(top,gs) if g>=2})/2
    return (r,nd,gr),[(d[0],d[1]) for d in top]

def qtile(v,p):
    v = sorted(v)
    t = (len(v)-1)*p
    j = int(t)
    return v[j]+(t-j)*(v[min(j+1,len(v)-1)]-v[j])

for l in ['ko','en']:
    a = [[mean(run(f,l,s,arm)[0][m] for s in range(2))
          for f in range(4)] for arm in range(2) for m in range(3)]
    for m in range(3):
        d = [b-a for a,b in zip(a[m],a[m+3])]
        bs = [mean(d[i] for i in idx)
              for idx in product(range(4),repeat=4)]
        print(l,m,mean(a[m]),mean(a[m+3]),mean(d),
              qtile(bs,.025),qtile(bs,.975),d)
    for f in range(4):
        for s in range(2):
            print(l,f,s,run(f,l,s,0)[1],run(f,l,s,1)[1])
~~~

실제 계산 출력(소수점 6자리 반올림; 차이는 P1−P0):

| 질의 언어 | 지표 | P0 | P1 | 짝 차이 | 95% 가족 bootstrap CI |
|---|---|---:|---:|---:|---:|
| ko | Recall@3 | 0.458333 | 0.958333 | +0.500000 | [0.416667, 0.583333] |
| ko | nDCG@3 | 0.485763 | 0.847961 | +0.362198 | [0.290783, 0.430836] |
| ko | 독립 근거군 Recall@3 | 0.562500 | 1.000000 | +0.437500 | [0.312500, 0.500000] |
| en | Recall@3 | 0.583333 | 0.958333 | +0.375000 | [0.291667, 0.416667] |
| en | nDCG@3 | 0.529046 | 0.860131 | +0.331085 | [0.272394, 0.389777] |
| en | 독립 근거군 Recall@3 | 0.750000 | 1.000000 | +0.250000 | [0.250000, 0.250000] |

실패 사례도 기록한다. 가족 번호 2의 둘째 조건에서 P1은 ko/en 모두 [(2,e),(2,c),(2,d)]를 반환한다. c는 첫 조건 근거인데 메타데이터가 '?'로 누락되어 순위 슬롯을 차지한다. 가족 번호 3의 첫 조건에서는 누락 별칭과 'evidence'라는 범용 영어 토큰으로 인해 P1이 두 언어 모두 다른 가족 (2,c)를 포함하며, 문서 Recall이 2/3으로 제한된다. 그럼에도 독립 근거군은 두 개 모두 회수한다. 반대로 가상 첫 조건에서 번역 복제 a,b는 순위 두 칸을 사용하므로 독립 근거군을 더 찾는 목적에는 추가 이익이 없다.

영어 그룹 차이 CI가 한 점인 이유는 이 인공 설계의 모든 가족 차이가 정확히 0.25라 복원추출 분산이 0이기 때문이다. 실제 불확실성이 0이라는 뜻이 아니다. 작은 인공 집합, 의도적으로 만들어진 사전 및 조건 메타데이터, 범용 단어의 동점 처리로 인해 효과가 크게 나타났다. **이 표를 성능 측정 보고서나 채택의 근거로 사용해서는 안 된다.** 독립 평가자의 실제 qrels와 고정된 제품 baseline에서 언어별 paired 결과를 새로 산출해야 한다. 실제 held-out 검색 결과 및 신뢰구간: not found.

### 5.4 반증 조건 및 배포 판정

실제 운영에서 다음 중 하나가 확인되면 제안 방법의 우위를 기각하거나 보류한다(사전 등록 권고).

| 검사 | 반증·무효 조건 |
|---|---|
| 독립 근거 회수 | 문서 Recall/nDCG는 상승하지만 독립 근거군 및 필수 조건/반대 근거 회수는 하락. 원문과 번역 복제에 의한 개선만 존재 |
| 대조 조건 | 원/변경 두 질의에서 순위가 사실상 같거나 조건 위반 문서의 상위 노출이 증가. 높은 nDCG로 덮지 않음 |
| 언어별 영향 | ko 또는 en의 짝 차이 CI 상한이 0 미만이면 그 언어 개선 주장을 기각. 허용 손실 마진을 사전 정한 경우 그 기준을 별도로 사용. CI가 기준을 교차하면 증거 부족 |
| 실제 미판정 | 독립 무작위 감사에서 발견한 양성을 추가한 뒤 순위 우위가 역전하거나, 누락 상한을 제한할 수 없음. 동일 qrels revision으로 재평가 |
| 주제 일반화 | 개발/랜덤 split에서 이기지만 계보 및 시간 held-out에서 역전. 두 시험의 추정 대상 차이를 확인 |
| 시간·출처 | 미래 보고서, 훈련 qrels, 정답 메타데이터가 검색에 들어갔거나 출처/단위가 바뀜. 해당 run 무효 |
| 운영 예산 | 문서 슬롯은 같지만 후보 모델이 훨씬 많은 원문 조회·검토 시간을 쓰거나 원문이 접근 불가한데 성공으로 집계. 비용과 지표를 함께 공개 |
| 조건·증거 상태 | 미해결이 해결로 바뀌거나 지지/반박 방향이 오류인데 검색 점수만 개선. 주장–근거 별도 통과 요구 |

예시 채택 계약(제안, 수치는 사용자 미승인): ko와 en 각각 독립 근거군 Recall@20의 개선 하한이 0을 넘고 Group/nDCG@10의 손실 하한이 사전 합의한 비열등 마진보다 크며, 조건 반전과 실제 출처 점검이 통과해야 한다. 여러 동시 판단에는 사전 등록한 family-wise 보정 또는 공동검정을 적용한다. 실제 운영에 적절한 k, 중요도, 비열등 마진, 최소 가족 수, 허용 latency는 not found. 기준은 개발자료에서만 정하고 고정된 test에 적용한다.

## 6. 연구상 공백과 직접 확인 범위

| 항목 | 결과 |
|---|---|
| 한·영 혼합 corpus, 복수 보고서, 측정 계보, 조건부 결정 및 과거 그래프를 함께 판정한 공개 통합 컬렉션 | not found |
| 독립적 두 명 이상의 원판정자가 동일 pair를 판정하고 raw label까지 공개한 모든 요건 충족 한·영 데이터(새로운 자료) | not found |
| MiLQ의 실제 한국어 질의 결과 | not found; 해당 공개 패키지는 한국어 미포함 |
| ChemCLIR-Bench 원문 내 언어별 세부 수치/판정 방법/라이선스 | not found; 초록의 집계 결과만 확인, PDF 및 저장소 캐시 오류 |
| LexCLiPR의 데이터 라이선스와 모든 원문 재배포 권한 | not found |
| mFollowIR의 모든 데이터 파일과 원 corpus 재배포 라이선스의 상세 확인 | not found |
| 실제 K103 독립 전문가 qrels, query–document 및 claim–evidence 평가 실행, 모델별 Recall/nDCG/CI | not found |
| 실제 K103의 경제 가치, 고정 후보 예산과 목표 허용손실, 필요 가족 수 | not found |
| 의미 유사성·중복군 연결의 자동화 임계값 | not found |
| 공개 벤치마크 사전학습 오염의 완전 배제 | not found |

조사 과정에서 기존 보고서 원문을 읽고 새 출처를 우선했다. MiLQ 표와 LexCLiPR의 범위는 PDF 원문 및 페이지 이미지로 확인했다. SemEval 원문의 텍스트는 확인했으나 페이지 이미지 로딩에 실패했다. ChemCLIR-Bench 및 DAPFAM 등의 일부 출판사 본문은 캐시 또는 접근 제한으로 직접 열리지 않아 색인된 저자 초록·본문 발췌 및 공개 배포처를 사용했다. PRISMA, Cochrane, 데이터 저장소 및 mFollowIR HTML 원문을 참고했다. 이용 허가는 신청하지 않았고, 데이터 다운로드·모델 실행도 하지 않았다. 새로 만든 계산 fixture만 실제 실행했다. 운영 임계값, 학습-평가 분할 제약, 중요도, 감사 방법은 이 보고서의 설계 선택이며 기존 프로젝트의 승인된 결정이 아니다. 2026년 신자료의 출판 상태/라이선스는 실제 사용 시 다시 점검한다.

## 7. 이 시각이 우리 사례에 바꾸는 것 → 원출처(최종 권고 매핑)

| ID | 우리 사례에 추가할 것 | 근거 수준·전이 조건 | 지원 원출처 URL |
|---|---|---|---|
| A01 | PRISMA형 기록→보고서→실험/연구→근거 위치 계수, 중복 번역과 독립 실험 분리 | 의료 관행 확립, 데이터 계보 판정은 자체 적용 | https://www.bmj.com/content/372/bmj.n160?authuser=0 ; https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-04 |
| A02 | 두 독립 판정자와 불일치 원판정, 근거 충돌 기록 | Cochrane 지침; 기술 relevance는 별도 판정 | https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05 ; https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-04 |
| A03 | 미판정 후보 무작위 감사, 회수율 분모 상한과 종료 근거 | 유한 모집단 통계; 반복/층화 조건 검증 필요 | https://doi.org/10.1186/s13643-020-01521-4 ; https://doi.org/10.1186/s12874-026-02866-5 ; https://github.com/asreview/synergy-dataset |
| A04 | 영역 안/밖과 언어 안/밖을 분리, 가족 집계 | 산업 특허 실험, 인용 대리판정 주의 | https://doi.org/10.1016/j.array.2026.100720 ; https://huggingface.co/datasets/datalyes/DAPFAM_patent ; https://aclanthology.org/2026.emnlp-industry.175/ |
| A05 | 문서 회수와 요구 근거 문단 회수 분리, 새 개념 held-out | 법률 문단 검색 및 전문가 판정 자료 | https://aclanthology.org/2025.acl-long.683/ ; https://aclanthology.org/2026.nllp-1.11/ ; https://doi.org/10.48804/TK4IER |
| A06 | 실제 한·영 혼용 질의를 원어/영어 짝과 함께 추가 | MiLQ 효과는 8개 비한국어 자료에서만 보고 | https://aclanthology.org/2025.emnlp-main.1153/ ; https://catalogue.elda.org/en-us/repository/browse/ELRA-E0047/ |
| A07 | 최소 조건 변경 질의, FlipDown/Up과 원·변경 nDCG | mFollowIR 조건 민감도; 우리 지표는 제안 | https://arxiv.org/html/2501.19264 ; https://aclanthology.org/2025.naacl-long.597/ |
| A08 | 계보·유사도 분할 누출 감사, 신규 가족 및 시점 평가 | 생명정보학/과학 ML 근거; 임계값 자체 측정 | https://www.nature.com/articles/s41467-025-58606-8 ; https://doi.org/10.1016/j.patter.2023.100804 |
| A09 | 주장 매칭, 증거 방향, 충분성, 시간 제한을 분리 | 팩트체크 자료의 적용; 자동 매칭은 gold 아님 | https://aclanthology.org/2023.emnlp-main.1027/ ; https://zenodo.org/records/15413169 ; https://aclanthology.org/2025.semeval-1.323/ ; https://proceedings.neurips.cc/paper_files/paper/2023/hash/cd86a30526cd1aff61d6f89f107634e4-Abstract-Datasets_and_Benchmarks.html |
| A10 | 관점 완전성, 반증 회수 및 중요 근거 검토 예산 | 관점 검색 연구, 의견 균형과 과학적 질은 구분 | https://aclanthology.org/2025.naacl-long.431/ ; https://aclanthology.org/2026.emnlp-main.2617/ ; https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-04 |
| A11 | ko/en 별 Recall/nDCG, 가족 짝 CI, 실제 baseline 및 독립 hold-out, 보류 계약 | 표준 지표 및 통계 비교; 본 인공 수치는 채택 근거 아님 | https://doi.org/10.1145/582415.582418 ; https://raw.githubusercontent.com/usnistgov/trec_eval/main/m_recall.c ; https://raw.githubusercontent.com/usnistgov/trec_eval/main/m_ndcg_cut.c ; https://doi.org/10.1145/1321440.1321528 ; https://www.nature.com/articles/s41467-025-58606-8 |
