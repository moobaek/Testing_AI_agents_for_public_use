---
id: X020-webgpt-data
question_id: X020
domain: simulation-evaluation
source: webgpt-data
title: 동시 부족의 인과 기여 배분
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #20 — 동시에 모자란 부품 때문에 발생한 정지 비용을 특정 품목이나 배송에 자의적으로 몰아주는 오류를 줄여야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X020 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X020 보충 연구 보고서 — 동시 결품과 상류 배송 밀어내기의 인과 귀속을 검증할 수 있는 공개 증거

작성일: 2026-11-28  
시각: 공개 데이터 · 벤치마크 · 오픈소스 · 재현 패키지 · 대회  
판정: **정확한 연합 산술은 채택 가능, 실제 물류 인과 귀속은 조건부 검증 대상으로 채택.** 공개 자료를 조합해 여러 층의 검증을 만들 수 있으나 자동차 조립 손실의 현장 반사실 정답을 대체할 수는 없다.

## 0. 범위와 요약

기존 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X020/webgpt.md (읽은 blob SHA accc1fbb11a2d73b5cc28702957dc3847f358834)를 먼저 읽었다. 이미 정리된 Shapley 공리, SCM 이론, 상류 파급 실증, DoWhy 공급망 예제, RCAEval, UCI Adult, UK 하천, 작은 2인 오라클을 재서술하는 것이 목적이 아니다. 필요한 수식 및 지정 시드만 짧게 연결하고, 이번에는 **서로 독립적인 구현·자료를 어디서 구하고 어떤 검증 주장에 사용할 수 있는가**에 집중했다.

핵심 신규 발견은 shapiq의 정확 게임/근사 벤치마크, Causal Chambers의 실제 물리 개입, Stockpyl의 다단계 BOM 및 장애 모의, Willems의 38개 실무 공급망 구조, Renault ROADEF 자동차 시퀀싱 대회, Amazon 실제 배송 경로 대회, BPI 구매 주문 로그, SimOpt의 동결 재현 패키지 및 Random123의 의미별 난수 결합이다. 이들 각각은 서로 다른 검증 단계를 담당한다. 출처: https://papers.nips.cc/paper_files/paper/2024/hash/eb3a9313405e2d4175a5a3cfcd49999b-Abstract-Datasets_and_Benchmarks_Track.html ; https://www.nature.com/articles/s42256-024-00964-x ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://doi.org/10.1287/msom.1070.0176 ; https://roadef.org/challenge/2005/en/sujet.php ; https://doi.org/10.1287/trsc.2022.1173 ; https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 ; https://doi.org/10.1287/ijoc.2023.1273 ; https://github.com/DEShawResearch/random123 .

| 근거 구분 | 이번 보고서의 판정 |
|---|---|
| 확립 | 고정된 모든 연합 값에 대한 Shapley 효율성; 실측 개입이 있는 물리 벤치마크 및 정확 정답이 있는 협력 게임 코드의 존재 |
| 공개 연구에서 확인 | Causal Chambers의 구조 탐색 실패 사례; Stockpyl의 순서·장애 의미 차이; ROADEF 공식 정규화의 순위 문제; Amazon 경로 자료의 비식별화와 비상업 라이선스 |
| 일반 실험 관행 | 버전·난수·실험 단위·데이터 분할 봉인, 독립 구현 대조, 시드 묶음별 불확실성. SimOpt가 직접 제공하는 재현 사례를 참고 |
| 본 보고서의 가정/제안 | 완성 대수 게임, 물리 제약 검사를 갖춘 연합 재생, 공개 자료별 시험 층, 작은 결정론적 fixture 두 개, 목표 모집단별 가중치 설계 |
| 논쟁/미확립 | 물리적으로 불가능한 연합 처리, 모듈 독립성, 개입 범위·시계·목표량 선택, 원인 집합의 정의와 추정 그래프의 정확성 |
| not found | 특정 자동차 조립라인에서 동시 결품과 상류 배송 밀어내기의 모든 반사실 연합, 공유 자원 상태, 실제 양품 완성량, 주입된 원인 정답을 함께 공개한 데이터. 동일 문제를 직접 평가하는 공개 대회. TAKT 실제 엔진의 해당 재생 검증·시간 및 현장 배치 비중 |

출처: Shapley (1953), *A Value for n-Person Games*, Contributions to the Theory of Games II, https://doi.org/10.1515/9781400881970-018 ; Budhathoki et al. (2022), https://proceedings.mlr.press/v162/budhathoki22a.html ; 자료 및 한계의 세부 URL은 아래 각 절에 명시했다.

검색 및 검토 방법: Deep Research 없이 일반 채팅 웹 검색으로 지정 논문/공식 문서 및 위 자료의 저자 논문 페이지, 데이터 저장소, 공식 라이선스, API 문서, 대회 규칙과 재현 패키지 메타데이터를 확인했다. 검색 범위는 cooperative game benchmark, intervention dataset, causal discovery physical testbed, multi-echelon BOM inventory simulator, real supply chain instance, car sequencing challenge, routing challenge, purchase order event log, simulation optimization testbed, common random numbers 및 counter-based RNG. 웹에서 조회 가능한 메타데이터와 코드 문서의 확인이지 전 자료 다운로드·재실행이나 체계적 전수 문헌고찰은 아니다. 일부 파일/웹 페이지는 캐시 오류·접근 제한이 있었으며, 확인하지 못한 수치·권한은 not found로 둔다. 직접 수행한 실험은 §5의 표준 라이브러리 Python 오라클뿐이다.

프로젝트 내부 가정: 제공된 00-PROJECT-BRIEF.md(2026-11-28, 내부 잠정 기록), 위 기존 보고서에 따르면 한 판은 30초 틱 기반, Leipzig 24,780틱, 모든 BOM 부품·수요·가용 설비가 있어야 조립 시작, 재고는 공장×품목 단일 수량, 트럭·도크·법규·기존 장부가 결합되고 저장/복원은 존재한다. 외부 공개 원천 데이터 URL 및 실제 엔진 재현 결과는 not found. 기존 장부·외부 수요·법규를 바꾸는 실험은 본 기본 비교에서 제외한다.

## 1. 재사용 가능한 증거의 등급과 시험의 계약

데이터가 공개되어 있다는 사실과 실제 사건의 반사실 정답이 있다는 사실은 다르다. 이 보고서에서는 다음 등급을 제안한다.

| 층 | 필요한 정답 | 자료 | 합격 시 주장 가능한 범위 |
|---|---|---|---|
| E0 산술 | 모든 연합 값 또는 닫힌형 해 | shapiq SOUM, DoWhy exact, 자체 Fraction 오라클 | 효율성, 대칭, 더미, interaction, 근사 오차 |
| E1 구조·개입 | 물리적 조작 ID, 알려진 간선, 개입/관측 표본 | Causal Chambers | 원인 후보·그래프·메커니즘 변화 추정의 한정된 성능 |
| E2 BOM·장애 | 재고·투입·출고·입고 상태와 개입 규칙 | Stockpyl, 자체 fixture | 공동 필요성, 재고 흐름, 시간순서, 장애 유형별 검증 |
| E3 자원·산업 인스턴스 | 알려진 수요/제약, 일정/경로 checker, 네트워크 구조 | ROADEF, Willems, Amazon | 제약 충족, 구조/경로 스트레스 및 전이 범위 |
| E4 관측 이벤트 | 주문·입고·시간·연결 키 | BPI 2019 | 사건 로그/코호트/시간 누락 검사; 인과 정답 아님 |
| E5 실험 설계 | 독립 반복, CRN·오차 추정, 동결된 실행 환경 | SimOpt, Random123 | 통계 비교 절차와 의미상 난수 재현 |
| E6 현장 반사실 | 동일 자동차 생산 상태의 실행 가능한 전체 연합과 실제 완성량 | not found | 외적 타당성; 현재 미통과 |

자료 근거: https://shapiq.readthedocs.io/en/latest/api_reference_benchmark.html ; https://www.pywhy.org/dowhy/v0.14/_modules/dowhy/gcm/shapley.html ; https://github.com/juangamella/causal-chamber ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://roadef.org/challenge/2005/en/procedure_eval.php ; https://doi.org/10.1287/msom.1070.0176 ; https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/ ; https://github.com/INFORMSJoC/2022.0011 ; https://github.com/DEShawResearch/random123 .

### 1.1 공개 벤치마크에서도 동일한 인과 단위 사용

각 행은 한 정지 틱이 아니라 하나의 전역 판-외생 시드-저장 상태-시간창이다. 원인 후보는 부품의 이름이 아니라 출고 지연, 경로 우선순위, 실제 가공 장애 등 교체 가능한 메커니즘이다. 공유 트럭의 정책 변경으로 여러 품목이 영향을 받으면 한 원인 그룹으로 넣는다. 결정 시점의 재고, 예정 입고, 이미 알려진 작지 및 가용 자원과 사후의 실제 입고, 주입 레이블, 반사실 완성량을 분리한다. BPI나 Amazon에는 정책이 실제로 알았던 정보의 완전한 스냅샷이 없으므로 사후 로그를 그대로 현재 정보처럼 쓰지 않는다. 프로젝트용 설계이며, SCM의 메커니즘 교체 전제는 https://proceedings.mlr.press/v130/budhathoki21a.html ; 공개 관측 자료의 범위는 https://doi.org/10.1287/trsc.2022.1173 ; https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 참조.

고정된 상태 $x_0$, 외생 실현 $u$, 종료 $T$에서 $F^S$는 원인 집합 $S$를 정상화하는 전이 함수다.

$$x_{t+1}^{S}=F_t^{S}(x_t^{S},\pi_t(H_t^{obs,S}),u_t),\qquad
Y_p(S;u)=\sum_{e\in C_p(S;u),\,t_0<t_e\leq T}q_e.$$

$C_p$는 공장 $p$의 양품 완료 사건 집합, $q_e$는 대수[대], $t_e$는 완료 틱, $H^{obs}$는 해당 연합에서 결정 시점에 관측한 이력이다. $Y=\sum_p Y_p$[대/판]로 전체 조립량을 측정한다. 하나의 차량이 2개 배송에 동시에 배정되면 안 되고, 입고·생산·소비 및 종료 잔고의 물질수지와 BOM, 도크, 중량, 경로, 법규가 모두 성립해야 한다. 동일 외부 수요를 고정한다. $S$가 허용되지 않는다면 정상적인 값으로 대체하지 않고 그 이유를 저장하고, 실제 공동 개입 그룹화 또는 명시적인 대안 스케줄 규칙으로 게임을 재정의한다. 법규의 기존 검사와 별개로 EU 공식 법령은 https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ . 이러한 제약이 들어간 자동차 반사실 공개 데이터 자체는 not found.

### 1.2 공개 구현 교차 검사에 사용할 수식

$$
v(S)=Y(S)-Y(\varnothing),\qquad
\phi_i=\sum_{S\subseteq N\setminus\{i\}}\frac{|S|!(m-|S|-1)!}{m!}
[v(S\cup\{i\})-v(S)]
$$

$$
\sum_{i\in N}\phi_i=v(N)-v(\varnothing)=Y(N)-Y(\varnothing),\qquad
\delta_{ij}(S)=v(S+i+j)-v(S+i)-v(S+j)+v(S).
$$

$m=|N|$ 원인 수, $S$ 연합, $i,j$ 원인, $v,\phi,\delta$ 모두 대/판, 식의 가중치는 무차원. 두 원인일 때 $\phi_i=v(\{i\})+\delta_{ij}(\varnothing)/2$. 전체 손실을 독립 기준 $Y_{\rm ref}$에 대해 정의했다면 $Y_{\rm ref}-Y(\varnothing)=\sum_i\phi_i+Y_{\rm ref}-Y(N)$. 상호작용을 이미 나눈 Shapley 합에 재가산하지 않는다. Shapley (1953) https://doi.org/10.1515/9781400881970-018 ; interaction의 구현 및 여러 지표 구분 https://shapiq.readthedocs.io/en/latest/ . 위 식을 정지 틱이 아니라 양품 완료 대수로 쓰는 것은 프로젝트 설계다.

정확 오라클의 독립 검사: 효율성 오차 $e_{\rm eff}=|\sum_i\hat\phi_i-(Y(N)-Y(\varnothing))|$[대], 근사 오차 $e_1=\sum_i|\hat\phi_i-\phi_i|$[대], $e_{\max}=\max_i|\hat\phi_i-\phi_i|$[대]. 정수 게임에서 Fraction으로 계산한 값의 허용오차는 정확히 0. 부동소수점 구현에 대해서는 데이터 생성 전에 수치 허용오차를 선언한다. 부호가 있는 총량이 0이면 총량 대비 상대오차는 정의하지 않는다. 계산기 효율성 합격이 물리 feasibility 또는 원인 발견의 합격을 뜻하지 않는다.

## 2. 인과 귀속 구현과 정답 벤치마크

### 2.1 DoWhy-GCM — 기존 보고서와 겹치는 필수 대조군, 버전 고정

| 필드 | 확인 |
|---|---|
| 논문 | Patrick Blöbaum, Peter Götz, Kailash Budhathoki, Atalanti A. Mastakouri, Dominik Janzing (2024), *DoWhy-GCM: An Extension of DoWhy for Causal Inference in Graphical Causal Models*, JMLR 25(147):1–7. https://www.jmlr.org/papers/v25/22-1258.html |
| 얻는 방법/권리/규모 | pip install dowhy==0.14 또는 저장소 https://github.com/py-why/dowhy ; PyPI MIT, Python 3.9 이상 3.14 미만, v0.14 wheel 403.1 kB, sdist 13.2 MB. https://pypi.org/project/dowhy/ . 크기는 패키지 파일 자체이며 의존성과 데이터 제외 |
| 실행 계약 | gcm.shapley.estimate_shapley_values에 미리 봉인한 set function과 EXACT 모드를 전달, n_jobs=1로 시작; EXACT_FAST/순열 등은 별도 실험. https://www.pywhy.org/dowhy/v0.14/_modules/dowhy/gcm/shapley.html |
| 검증 가능 | 동일 4/8/16개 연합 값에 대한 산술 대조, 별도 GCM 데이터에서 원인 추정 |
| 검증 불가·한계 | 입력 게임의 물리적 가능성, 진짜 공장의 인과 구조, 과거 경로를 복구하는 트럭 정책; v0.14 테스트 파일 직접 열기 실패, 테스트 전체 수 not found, 현장 성능 not found |

시드 논문 확인:
- Kailash Budhathoki, Lenon Minorics, Patrick Bloebaum, Dominik Janzing (2022), *Causal structure-based root cause analysis of outliers*, ICML, PMLR 162:2357–2369. 그래프 및 함수형 인과모형이 주어진 이상치 기여 분석; 합성 시뮬레이션과 하천 사례. 이는 완성차 수량으로 된 모든 연합의 실제 공장 실측 패키지가 아니다. https://proceedings.mlr.press/v162/budhathoki22a.html .
- Kailash Budhathoki, Dominik Janzing, Patrick Blöbaum, Hoiyi Ng (2021), *Why did the distribution change?*, AISTATS, PMLR 130:1666–1674. https://www.amazon.science/publications/why-did-the-distribution-change ; https://proceedings.mlr.press/v130/budhathoki21a.html .
- 문서의 distribution_change는 기본 KL 변화, distribution_change_robust는 평균 변화; 전자는 무차원 분포 거리, 후자는 대상 변수의 단위를 갖는다. 메커니즘 교체 자료를 학습하는 것과 저장 상태의 물리 재생은 다른 증거다. https://www.pywhy.org/dowhy/main/user_guide/causal_tasks/root_causing_and_explaining/distribution_change.html .

기존 보고서의 합성 공급망 노트북 https://www.pywhy.org/dowhy/v0.11.1/example_notebooks/gcm_supply_chain_dist_change.html 을 실제 공장 자료로 분류하지 않는다. 실험을 다시 실행할 때는 수요 변화가 포함된 원 예제와 수요 고정 TAKT 게임을 분리한다. 새 실측 반사실 자료는 not found.

### 2.2 shapiq — 협력 게임의 정확 정답과 근사 계산 비용

Maximilian Muschalik, Hubert Baniecki, Fabian Fumagalli, Patrick Kolpaczki, Barbara Hammer, Eyke Hüllermeier (2024), *shapiq: Shapley Interactions for Machine Learning*, NeurIPS 37 Datasets and Benchmarks Track. 논문에 11개 응용의 사전 계산 게임 및 정답을 갖춘 벤치마크가 제시되어 있다. https://papers.nips.cc/paper_files/paper/2024/hash/eb3a9313405e2d4175a5a3cfcd49999b-Abstract-Datasets_and_Benchmarks_Track.html .

| 항목 | 재사용 방법/한계 |
|---|---|
| 코드/설치 | pip install shapiq, https://github.com/mmschlk/shapiq ; 공식 문서 https://shapiq.readthedocs.io/en/stable/ 는 MIT 및 Python 3.12+ 표기. 논문 당시 버전과 문서 최신 구조를 혼동하지 말고 버전 잠금 |
| 크기 | 논문 응용 11종. 현재 문서의 예시 SOUM(n=12,n_basis_games=30,random_state=0)은 4,096개 가능한 연합의 합성 게임(2^12, 산술값), 30개 기저 게임을 합성. 전체 배포 용량 및 모든 캐시 게임 수 not found. https://shapiq.readthedocs.io/en/stable/api_reference_benchmark.html |
| 정확 기준 | SOUM(unanimity game의 합)은 이미 알려진 뫼비우스 계수로 생성; 임의 게임용 Benchmark와 brute force, 구조 특화 알고리즘 및 근사 비교. https://shapiq.readthedocs.io/en/latest/auto_examples/benchmarking/plot_games_tour.html ; https://shapiq.readthedocs.io/en/latest/api_reference_benchmark.html |
| 벤치마크 실행 | 문서의 budget=[200,1000], seeds=[0,1]은 예제일 뿐. 우리의 $v$를 boolean mask를 받는 사용자 게임으로 제공하여 정확 SV·SII 등 지표 구분, 동일 호출 예산, 소요 시간 및 오차를 CSV/JSON으로 출력하는 시험을 제안 |
| 알려진 범위 한계 | 구조가 없는 게임의 정확 계산은 지수적; 구조 특화 알고리즘이 임의 DES의 시간을 단축한다고 보장하지 않음. 벤치마크 자체는 인과 증명이나 물리 개입 생성기가 아님. 하위 데이터 라이선스는 개별 확인; 전 데이터 일괄 권한 not found. 실제 TAKT 연결 미실행 |

새로운 교차검사 벡터를 닫힌형으로 만들 수 있다(본 보고서 직접 유도). $g(S)=\sum_{K\subseteq N}a_K1[K\subseteq S]$에서 계수 $a_K$[대]가 알려져 있으면 $\phi_i=\sum_{K\ni i}a_K/|K|$. 예를 들어 $a_{\{A,B\}}=3$, 나머지 0이면 $(1.5,1.5)$이고, $a_{\{D\}}=-1,\ a_{\{A,D\}}=2$이면 $(1,0)$. 똑같은 배열을 DoWhy·shapiq·독립 조합 계산기에 제공한다. 게임 값 자체에 오류를 주입하는 검사(예: 모든 정상화 조합을 동일하게 0으로 만드는 구현)는 단순 합계 보존만으로 발견할 수 없으므로 정확한 기대값과 독립 재생을 모두 검사한다. SOUM 모델 근거: https://shapiq.readthedocs.io/en/latest/auto_examples/benchmarking/plot_games_tour.html .

비용 기록: $m$개 원인당 $2^m$ mask, 이미 기준판이 검증·캐시됐으면 신규 실행 최대 $2^m-1$. 모든 순열 $m!$을 별도 반복 재생할 필요는 없다. $K$개의 완전 순열 근사이면 호출 수 최대 $\min(2^m,1+Km)$; 각 순열 완결 시 망원합으로 합계는 맞더라도 개별 오차가 남는다. 이 숫자들은 조합 계산이지 외부 라이브러리 실행시간 측정이 아니다. 실제 엔진의 $c(S,u)$ 초를 별도 기록하고 시간 예산에는 최초 복원·검증·캐시·직렬화·실행 및 전체를 나누어 기록. 기준 예산에서 $e_1$와 $e_{\max}$ 및 원인 집합 오류를 측정한다. 일반적인 지수 복잡도 및 근사 알고리즘 출처: 위 NeurIPS 논문. TAKT 벽시계 시간 not found.

### 2.3 실제 물리적 개입 — Causal Chambers

Juan L. Gamella, Jonas Peters, Peter Bühlmann (2025), *Causal chambers as a real-world physical testbed for AI methodology*, Nature Machine Intelligence. https://www.nature.com/articles/s42256-024-00964-x . 사전에 설계한 광학 터널과 풍동이라는 두 실제 물리 장치에서 조작과 측정을 수행하고 물리 모델 및 인과 그래프를 검증한다. 이 자료는 합성 게임과 실제 물리의 간극을 평가할 수 있는 가장 좋은 추가 후보이다.

| 항목 | 내용 |
|---|---|
| 획득 | https://github.com/juangamella/causal-chamber 의 dataset별 ZIP 및 checksum, 또는 pip install causalchamber ; 논문 재현 노트북 https://github.com/juangamella/causal-chamber-paper |
| 라이선스 | CSV/이미지 CC BY 4.0, 논문 재현 코드 MIT. 각각 저장소의 Licenses 섹션 참조. 하드웨어 전체 재배포 세부 권리 not found |
| 규모 | 논문 a1/a2의 uniform_reference 10,000 관측, a2는 각 대상 개입 실험 1,000 관측, a3 시간열 예시 10,000 관측. 전체 아카이브 바이트·관측 합계 not found. https://www.nature.com/articles/s42256-024-00964-x |
| 실제 자료 | lt_interventions_standard_v1 https://github.com/juangamella/causal-chamber/tree/master/datasets/lt_interventions_standard_v1 ; wt_walks_v1 https://github.com/juangamella/causal-chamber/tree/master/datasets/wt_walks_v1 ; lt_validate_v1 및 wt_validate_v1 등 randomized control 자료는 데이터 저장소 목차 참조 |
| 재현 | 논문 저장소 requirements.txt, causal_validation.ipynb, case_studies의 인과 탐색 노트북. 저장소 자체 데이터셋 로드 API 사용; 명시된 실험 ID 및 버전 고정 |
| 검증 가능 | 주입 개입의 위치, 직접/간접 경로 구분, 인과 그래프의 간선 precision/recall, 관측 모델과 개입 실측의 예측 오차 |
| 검증 불가 | 트럭·BOM·운송 충돌·작지·자동차 완료량, 동일 외생 실현의 모든 조립 연합 반사실. 실측 개입 표본과 같은 개체의 정확 짝반사실은 별개 |
| 논문에서 보고된 실패 | GES와 UT-IGSP가 약하고 비선형인 광학 효과에 어려움을 보였고, 풍동 PCMCI+는 낮은 recall로 무작위 추측과 비슷했다. 또 실제 Malus 법칙 자료와 합성 자료의 symbolic regression 재현 차이를 보고했다. 작은 장치에서 성공해도 큰 시스템 전이는 보장되지 않는다. https://www.nature.com/articles/s42256-024-00964-x (Fig. 5/6, Discussion) |

원 논문 간선 비교 정의를 올바른 집합의 크기로 적으면, $\hat E$는 추정 간선 집합, $E^*$는 알려진 방향 간선 집합:

$$P_E=\frac{|\hat E\cap E^*|}{|\hat E|},\qquad R_E=\frac{|\hat E\cap E^*|}{|E^*|}.$$

단위 무차원, 분모 0은 NA. 이 점수와 생산량 귀속 오차는 독립적으로 보고한다. 예를 들어 공개 데이터에서 개입 ID를 숨긴 채 메커니즘 후보를 제안하고, 전체 실험을 나눈 holdout으로 검증한다. 행 랜덤 분할로 같은 시간열/개입 실험이 학습과 테스트에 섞이지 않게 한다. 이 분할 방식은 프로젝트 권고이며 논문의 완전한 재현이라고 주장하지 않는다. 출처: 위 논문의 Methods와 https://github.com/juangamella/causal-chamber-paper .

## 3. 물류·제조에 가까운 공개 자료와 경쟁 인스턴스

### 3.1 Stockpyl — 다단계 재고와 BOM, 장애 발생 위치 구분

Lawrence V. Snyder (2023), *Stockpyl* 소프트웨어, https://github.com/LarrySnyder/stockpyl ; https://pypi.org/project/stockpyl/ . 이론/예제의 근간: Snyder & Shen (2019), *Fundamentals of Supply Chain Theory*, 2판(문서 명시), https://stockpyl.readthedocs.io/en/latest/ .

| 항목 | 구체적인 확보 및 사용 |
|---|---|
| 코드·권리 | pip install stockpyl, MIT. https://pypi.org/project/stockpyl/ |
| 규모 | 단일·다단계, 다품목 BOM, 확률수요와 공급 장애, 기간×노드 상태 CSV 제공. 공식 예제는 2노드 직렬 시스템, 100기간; 또 다른 단일 노드 예제는 10,000기간. 전체 내장 인스턴스 개수, 설치 용량 not found. https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html |
| 획득 | 소스 및 load_instance의 named FoSCT 예제, network 생성 API, 시뮬레이션 결과 출력. https://github.com/LarrySnyder/stockpyl ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html |
| 검증 | 서로 다른 장애 위치의 연쇄 영향, BOM의 부족량, 미출고/미입고 시간 순서, 품목별 물질수지 |
| 검증 불가 | 실제 자동차 조립 완료, 트럭의 물리적 경로·운전자 법규·도크, 우리 엔진의 비용 장부. 외부 운송을 같은 게임으로 자동 결합하는 기능과 정확 연합 패키지 not found |

공식 장애 분류: OP(order pausing), SP(shipment pausing), TP(transit pausing), RP(receipt pausing). 단순히 입고량 0으로 뭉치지 않고 주문·출고·이동·수령 상태를 분리한다. 예제는 Markov 장애 발생/복구 확률 0.04/0.25, 결정적 수요 2,000/기간(단일 노드 예제), 10,000기간이며 자동차 실측 수치가 아니다. 출처: https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html#supply-disruptions .

2상태 Markov 가정에서 정상→장애 확률 $p$, 장애→정상 확률 $q$ (기간당 무차원 확률), $p,q>0$일 때 정상상태 장애 비율 $p/(p+q)$; 기대 장애 길이 $1/q$[기간], 본 보고서 직접 유도. 위 공식 예제는 $0.04/0.29\approx0.138$ 및 4기간이 된다. 실제 TAKT 희귀 고장 비중에 대입하면 안 된다.

**알려진 중요한 함정**: 공식 문서의 periodic review 사건 순서는 수요 관측→주문→입고→출고→장부이며, 일반적인 order-first 관행과 앞 두 단계가 반대일 수 있다. 문서는 주문 lead time을 한 기간 조정하는 예를 명시한다. 따라서 동일 시드여도 시계와 사건 단계가 맞지 않으면 일찍 공급되는 오류가 생긴다. 이 차이를 명시한 어댑터를 만들고, tick 경계 회귀 시험에 사용한다. 단순 복제 금지. https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html#sequence-of-events ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html#lead-times .

제안: 양품 조립 결과를 내는 작은 TAKT 어댑터와 Stockpyl은 각각 같은 주문·BOM과 고정 장애 테이프를 받는다. 목적은 두 구현의 재고 및 완료가능 키트 수를 비교하는 것, 원문 전체 비용과 우리 장부를 동일시하지 않는 것. $b_k$[개/대], 조립 전 재고 $I_k$[개]면 $K=\min_{k:b_k>0}\lfloor I_k/b_k\rfloor$[대]는 다른 자원제약 적용 전의 키트 상한이다. 실제 완료량은 이 상한과 다르며, 완성 이벤트를 따로 계산한다.

### 3.2 Willems 실무 공급망 38개 — 그래프 구조용, 인과 정답 없음

Sean P. Willems (2008), *Data Set—Real-World Multiechelon Supply Chains Used for Inventory Optimization*, Manufacturing & Service Operations Management 10(1):19–23, https://doi.org/10.1287/msom.1070.0176 (온라인 2007년 12월). 공급망 38개가 실무에 사용된 모델에서 수집되었고, 저자는 계량 연구를 목적으로 수집하지 않았다고 명시했다.

- 획득: 논문 페이지 Supplemental Material / e-companion. 원본 자료의 워크북 접근 경로는 https://pubsonline.informs.org/doi/10.1287/msom.1070.0176 . 이 조사에서 워크북 실제 다운로드·checksum 검증은 하지 못했다.
- 크기 및 필드: 38개 공급망. 후속 공개 데이터 설명은 stage 속성(깊이, 비용, 처리시간, 수요 평균/표준편차, 서비스 수준)과 연결 목록을 설명한다. https://pmc.ncbi.nlm.nih.gov/articles/PMC13320427/ . 이 페이지 재열람 시 접근 제한 발생; 워크북 내 총 노드·간선 수 not found.
- 라이선스: 논문은 공개 데이터라고 명시. 명시적인 MIT/CC 상업 재배포 허가 not found. 인용하고 연구 사용 전 원본 조건 확인; 저장소에 무단 재배포하지 않는다.
- 가능: 네트워크 깊이·합류·분기·공급자 구조로 테스트 계층 확장, 새로운 후보 조합 폭발의 강건성 검사. 그래프를 가져온 뒤 물류 이벤트·공유 자원은 별도 synthetic 층으로 추가하고 표시한다.
- 불가: 실제 장애 빈도, 자동차 개별 부품 수요 및 실제 미완성량, 배송 우선순위 반사실. topology benchmark의 결과가 배치 모집단 표본이라고 해석하지 않는다. 출처: 위 원 논문의 초록.

후속 Data in Brief 데이터 설명은 38개 그래프의 guaranteed-service inventory 해와 solver logs를 제시하며 일부 사례의 25% optimality gap을 언급한다(https://pmc.ncbi.nlm.nih.gov/articles/PMC13320427/ 검색 결과에서 확인; 본문 재접근 실패). 이 경우 최적값이 입증된 것과 best-known 값을 구분해야 한다. 원 데이터의 license·정확 download URL 및 후속 논문 저자·확정 버전은 이번 접근으로 not found라서 해당 결과 자체는 정답 자료로 채택하지 않는다.

### 3.3 Renault ROADEF 2005 — 자동차 산업 대회 및 제약 checker

Christine Solnon, Van Dat Cung, Alain Nguyen, Christian Artigues (2008), *The car sequencing problem: Overview of state-of-the-art methods and industrial case-study of the ROADEF’2005 challenge problem*, European Journal of Operational Research 191(3):912–927, https://doi.org/10.1016/j.ejor.2007.04.033 ; https://www.sciencedirect.com/science/article/pii/S0377221707004468 .

| 필드 | 내용 |
|---|---|
| 다운로드 | A/B/X 각각 ZIP·tar.gz, 문제 정의와 예제, 공식 checker(Windows/Linux) https://roadef.org/challenge/2005/en/sujet.php |
| 권리 | Renault 제공, 대회 및 연구 목적 사용을 명시. 일반 OSI 라이선스·상업 이용·checker 수정 허가 not found |
| 규모 | 공식 최종 판정 페이지 A 15, B 45, X 19 인스턴스, X만 최종 점수, X 각 5회 실행; 동일 인스턴스 중요도. https://roadef.org/challenge/2005/en/procedure_eval.php . 원문에는 A의 다른 집계가 존재할 수 있어 이번에는 최종 판정 페이지 숫자만 고정하고 ZIP을 직접 세지 않았음 |
| 정답 | 검증기는 차량 순서와 제약, 비용 목적을 평가. 전역 최적해가 모든 인스턴스에 있는지는 not found; 순위/당시 결과는 공식 페이지 |
| 검증 가능 | 동일 수요를 유지한 순서 대조, feasibility checker, 학습/검증/봉인 X 세트의 분리, 동일 시간 예산 |
| 검증 불가 | 여러 품목의 도착 장애, 트럭·상류 재고, 실제 조립 손실의 인과 귀속. 차량 순서를 재배열하는 최적화 문제와 반사실 문제는 다름 |

공식 최종 점수 $M=10^6 n_1+10^3 n_2+n_3$ (각 $n$ 목적 위반/계수에 따른 수, 대회 점수), 인스턴스별 정규화 $r=(M-M_{\rm worst})/(M_{\rm best}-M_{\rm worst})$를 제시했다. 공식 페이지는 최하위의 극단값이 상위권 점수를 압축한다는 문제 때문에 별도의 반복 제거 순위 방식을 사용했다고 설명한다. https://roadef.org/challenge/2005/en/procedure_eval.php . 이 대회 공식을 우리 장부에 적용하지 않는다. 같은 오류를 피하기 위해 외부 제출자 최악 점수 대신 고정 기준판의 절대 대수 차이와 기존 장부 차이, 그 불확실성을 보관한다.

### 3.4 Amazon Last Mile Routing Challenge — 관측 경로의 실제 데이터

Daniel Merchán, Jatin Arora, Julian Pachon, Karthik Konduri, Matthias Winkenbach, Steven Parks, Joseph Noszek (2022), *2021 Amazon Last Mile Routing Research Challenge: Data Set*, Transportation Science, https://doi.org/10.1287/trsc.2022.1173 .

| 항목 | 내용 |
|---|---|
| 획득 및 문서 | https://registry.opendata.aws/amazon-last-mile-challenges/ (AWS public dataset resource), 스키마 https://github.com/MIT-CAVE/rc-cli/blob/main/templates/data_structures.md ; 공식 공개 안내 https://routingchallenge.mit.edu/routing-challenge-dataset-now-publicly-available/ |
| 권리 | AWS Registry 명시 CC BY-NC 4.0. https://creativecommons.org/licenses/by-nc/4.0/legalcode.txt ; 상업적 게임 제품·사내 상업 운영 사용은 별도 권리 확인이 필요. 코드 권리와 데이터 권리는 별개 |
| 규모 | 2018년 미국 5개 대도시권 실제 9,184개 경로, 학습 6,112, 평가 3,072. 경로·정차·소포 단위 속성. 전체 파일 크기 not found. https://pubsonline.informs.org/doi/10.1287/trsc.2022.1173 |
| 검증 가능 | 정차 순서·이동 시간 행렬·시간창·소포 크기 파싱, 관측 경로와 실행 가능한 후보 비교, 경로/도시 단위 holdout |
| 검증 불가 | 공장 물류의 공급·조립 BOM과 생산량, 공유 트럭의 다른 경로 밀어내기 인과 정답. 이 문제는 실제 운전자 경로 모방 성능 자료이지 임의 재배차의 실험 효과 아님 |
| 알려진 제한 | 경로/소포 ID 재생성, 위치 교란 처리, 도시의 특정 연도와 마지막 배송 구간; 원래 위치 복구 불가. 실측 경로를 변경한 모든 경로의 실측 결과 not found. https://www.amazon.science/publications/2021-amazon-last-mile-routing-research-challenge-data-set ; https://registry.opendata.aws/amazon-last-mile-challenges/ |

실제 route·stop·package의 계층이 존재한다고 해서 각 stop이 독립 실험이라는 뜻은 아니다. 실제 자동차 다일 판에서 차량이 공유되는 독립 단위는 차량도 아닌 전체 시드 묶음으로 선언한다. 이 자료를 사용하는 경우 경로 특징의 현실성 스트레스에 한정하고, 다른 공장 배송을 동시에 수행할 수 없다는 반사실 검사 정답은 자체 fixture에서 제공한다.

### 3.5 BPI Challenge 2019 — 구매 주문 이벤트의 중복·순서·코호트 시험

Boudewijn F. van Dongen (2019), *BPI Challenge 2019*, 4TU.Centre for Research Data 및 ICPM 대회, https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 ; https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/ .

| 항목 | 내용 |
|---|---|
| 획득 | DOI → https://data.4tu.nl/articles/_/12715853/1 의 XES, 원본 728,558,522 bytes, MD5 4eb909242351193a61e1c15b9c3cc814; 공식 대회 페이지의 CSV 38 MB 옵션 |
| 규모 | 76,349 구매 문서, 251,734 문서×품목 사례, 1,595,923 사건, 42 활동, 627 사용자(일부 사용자 필드 비어 있음). 공식 문서와 DOI |
| 라이선스 | 2차 데이터 이용 안내에 CC BY 4.0이라고 기재(https://frosch.cosy.sbg.ac.at/datasets/eventlogs/bpi2019/-/blob/main/README.md). 이 조사에서 접근한 4TU 원본 페이지에는 명시 라이선스 필드를 찾지 못했으므로 원본 라이선스 최종 확인 not found. 원본 권리 확인 전 재배포 보류 |
| 검증 가능 | 구매 문서/품목과 반복 입고의 구분, 시간 경계, 사건 ID 중복, 주문 단위 denominator, 누락된 user 처리, 관측 로그 파싱 |
| 검증 불가 | 부품별 실제 공급/소비 lot genealogy, 차량 선택 후보, 동일 자원 상태의 반사실, 조립 대수. 도료·코팅 업종 구매-지불 데이터임 |
| 알려진 결함/주의 | 비식별화, user 없음, CSV 자유 텍스트의 쉼표 및 인용부호로 단순 split 오류 가능(대회 페이지 파싱 안내); 구매 품목을 원자재 이동·완성차와 동일시하지 않는다 |

동일 주문 품목의 입고 사건 여러 개가 하나의 주문 완료로 연결될 수 있다는 점을 이용해 idempotent event ingest 시험을 설계한다. 예: 같은 receipt event를 두 번 넣어도 중복 제거 후 $Q=\sum_{e\in E_{\rm unique}}q_e$[개]가 바뀌면 안 된다. 원 자료의 거래 수량/가치의 모든 단위가 조립 부품 개수라는 뜻은 아니며, 키·필드 의미를 스키마에서 확인한다. 위 DOI와 대회 공식 문서가 근거이며, 실제 차량 물질 추적을 복원하는 증거는 not found.

## 4. 시드·독립 표본·재현 실험을 위한 오픈소스

### 4.1 SimOpt — 출판 시점 동결 코드와 실험 재현

David J. Eckman, Shane G. Henderson, Sara Shashaani (2023), *SimOpt: A Testbed for Simulation-Optimization Experiments*, INFORMS Journal on Computing 35(2):495–508, https://doi.org/10.1287/ijoc.2023.1273 .

| 항목 | 내용 |
|---|---|
| 동결 아카이브 | https://github.com/INFORMSJoC/2022.0011 , tag v2022.0011, https://zenodo.org/records/7468744 : 30.4 MB ZIP, MD5 8db9ae6bd93a72ca736bc7f3ece3bf45, 2022-12-21, MIT(저널 저장소 명시) |
| 개발판 | https://github.com/simopt-admin/simopt , pip install simoptlib. 릴리스 간 API 변경이 있으므로 논문 결과 재현에는 아카이브를 사용 |
| 규모 및 예제 | 아카이브 README의 CNTNEWS-1/RNDSRCH: 10 macroreplications, 각 후보 200 postreplications 예시, 초기/최적 정규화도 별도 postreplications. 전체 문제·solver 개수 not found. https://github.com/INFORMSJoC/2022.0011 |
| 검증 | CRN, 최적화 재실행, 별도 후속 표본, 부트스트랩, data farming, 동일 계산 예산, 결과 로그·그래프 |
| 불가 | 제공된 벤치마크가 TAKT의 동시 결품 인과 값을 갖는 것은 아님. 자체 모델을 붙이지 않고 출판 성능을 우리 모델에 전이 불가 |
| 알려진 제한 | 개발판 릴리스는 Python 최소 버전 및 모델/solver 설정 API의 변경, 버그 수정 명시. https://github.com/simopt-admin/simopt/releases ; 재현 패키지와 최신판의 단순 동일성 가정 금지 |

SimOpt의 macroreplication/postreplication 구분을 후보 탐색과 홀드아웃 평가의 분리로 활용한다. 예를 들어 탐색 단계에서 유망했던 원인 그룹과 정책을 고정하고 새로운 독립 시드로 전체 연합을 평가한다. 원 데이터 구조가 정확한 Shapley를 자동 제공하는 것은 아니다. 논문 코드의 세부 결과 재현을 이번에 실행한 것은 아니며, 우리 조건에서의 시간·불확실성 커버리지 not found.

### 4.2 난수 스트림과 이벤트별 결합

David Eckman 유지보수의 mrg32k3a, https://github.com/simopt-admin/mrg32k3a ; https://pypi.org/project/mrg32k3a/ . MIT, PyPI에서 조회된 2.0.2 wheel 14.4 kB, sdist 26.1 kB, Python >=3.11. 스트림·서브스트림·서브서브스트림을 분리할 수 있다. 시드·실험 반복의 난수 분리용, 경로가 분기하면 같은 stream 소비 순서가 의미상 같은 사건이라는 보장은 없다.

John K. Salmon, Mark A. Moraes, Ron O. Dror, David E. Shaw (2011), *Parallel Random Numbers: As Easy as 1, 2, 3*, SC11, ACM, Random123 코드 https://github.com/DEShawResearch/random123 ; 라이선스 https://github.com/DEShawResearch/random123/blob/main/LICENSE . BSD 3-clause 형태(저작권·조건 보존·비보증 및 명칭 사용 제한), C/C++ 헤더 중심, CPU/GPU, known-answer 테스트 및 make check 안내. 전체 소스 크기와 TypeScript 엔진 직접 포트 및 성능 not found. 비암호학적 통계용 생성기이며 보안 용도 아님. 동일 key/counter는 동일 출력이라는 구현 특성을 이벤트별 짝재생에 응용할 수 있다.

프로젝트용 난수 계약(직접 설계): 
$$u_{r,e,k}=G(\operatorname{key}(r,\text{external mechanism}),\operatorname{counter}(e,k)).$$

$r$ 독립 시드 묶음, $e$ 의미상 고정된 사건 ID(예: 외부 작지/기상 구간/차량 고장 과정), $k$ 해당 분포 내 draw index. 동일 원인 실현을 재사용하되 실제 선택에 따라 생성되는 사건은 적절한 키를 별도로 부여한다. 단순 모든 연합에서 동일 seed 설정만으로 충분하다고 가정하지 않는다. 지연으로 이벤트가 사라지거나 생겨도 다른 수요 이벤트의 난수는 바뀌지 않아야 한다. 각 생성기 버전과 key 직렬화, 충돌 검사 및 단위 테스트는 필수. 의사결정에서 미래 난수는 숨긴다. Random123 저장소의 함수형 key/counter 설명이 근거; 위 ID 스키마와 TS 통합은 제안이다.

### 4.3 배치 모집단과 반복 단위를 재현 패키지에 봉인

실험 자료의 모집단은 실제 배치 모집단과 다르다. ROADEF는 X 인스턴스를 동일 가중으로, Amazon은 특정 도시/연도의 역사적 경로를, Causal Chambers는 계획된 조작 조건을 제공한다. 각 출처: https://roadef.org/challenge/2005/en/procedure_eval.php ; https://doi.org/10.1287/trsc.2022.1173 ; https://www.nature.com/articles/s42256-024-00964-x . 그 빈도를 TAKT의 실제 차량·고장 확률로 사용하지 않는다.

다음 식은 동일 시드 짝비교 및 층별 가중의 직접 통계 계산(관련 근거: SimOpt 논문 https://doi.org/10.1287/ijoc.2023.1273 ; Glasserman & Yao (1992), Management Science, https://doi.org/10.1287/mnsc.38.6.884 ; https://online.stat.psu.edu/stat506/Lesson06 ).

층 $h$는 판, 외생 수요 regime, 원인 유형, 심각도, 동시 발생 여부, 자원 포화 상태 등 사전 등록한 분류. $r=1,\ldots,n_h$는 독립 시드 묶음(모든 연합과 정책과 기준판 포함). 관심 결과 $D_{hr}=Y_{\rm new,hr}-Y_{\rm base,hr}$ 또는 해당 $\phi_{i,hr}$[대/판]. 비용/OTIF는 별도 지표.

$$\bar D_h=n_h^{-1}\sum_rD_{hr},\qquad
\hat\mu_{\rm deploy}=\sum_h w_h\bar D_h,\qquad
\widehat{\operatorname{Var}}(\hat\mu)=\sum_h w_h^2 s_h^2/n_h.$$

$w_h$는 배치 모집단의 층 비중, 합 1; $s_h^2=\sum_r(D_{hr}-\bar D_h)^2/(n_h-1)$[대²/판²]. 분산식은 독립 층, 알려진 고정 가중치, 독립 시드 가정이다. 시드 공유 층은 교차 공분산을 포함. $n_h<2$의 층별 분산은 not found/NA. 가중치를 모르므로 실제 배치 평균은 not found; 동일 가중 벤치마크 평균과 구별한다. 랜덤 과표집의 $q_h$가 알려지면 $w_h/q_h$ 중요도 가중 가능(지원영역 조건), 고정 층별 표집에는 위 층평균 사용.

공통 기준판 $B_r$의 재사용을 기록하는 이유:
$$
\operatorname{Cov}(Y_a-B,Y_b-B)=\operatorname{Cov}(Y_a,Y_b)-\operatorname{Cov}(Y_a,B)-\operatorname{Cov}(Y_b,B)+\operatorname{Var}(B).
$$
동일 기준판을 쓴 모든 비교의 묶음을 함께 부트스트랩한다. 각 연합을 새 관측치라고 세면 안 된다. 단일 층의 95% t 구간은 $\bar D\pm t_{.975,n-1}s_D/\sqrt n$ (독립 짝 차이 및 정규/근사 가능 조건). 실제 보장할 표본 수, 통계적 검정력은 독립 pilot 분산 not found라 정하지 않는다. 고장 희귀성의 과표집은 스트레스 시험의 의도적 설계로 별도 표시. 위 통계법은 보편적 가드레일이고 시뮬레이션 자체의 현실 오차를 신뢰구간에 자동 포함하지 않는다.

작은 산술 음성 예시(본 연구 자체 설계): 2층, 참 가중 0.9/0.1, 각 평균 2/8대라면 배치 2.6대, 층 균등 5대. 하나의 seed에 있는 4개 연합 또는 24,780틱을 각각 독립 n으로 보고하면 허위 정밀성이 발생한다. 위 예제 수치는 실제 조사 결과가 아니다.

## 5. 자체 공개 가능 오라클 — 두 개의 알려진 정답과 공유 자원 음성 검사

기존 보고서의 fixture를 그대로 복제하지 않고, 새로운 수량·시간창, terminal WIP, 무관 원인 Z의 더미 검사를 포함한 별도 작은 Python 모델을 구성했다. 이번 채팅에서 Python으로 실제 실행했다. 이는 본 보고서에 작성한 원본 코드이며 외부 데이터가 아니다. 외부 근거는 산술 및 개입 설계 방식뿐이다: https://doi.org/10.1515/9781400881970-018 ; https://shapiq.readthedocs.io/en/latest/auto_examples/benchmarking/plot_games_tour.html ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html . 이 오라클의 숫자는 아래 코드와 가정에서 산출한다.

### 5.1 사전 봉인된 가정 및 두 사례

모든 이동 1틱, 다음 출발 가능 시점은 2틱 후(복귀 포함), 고정 종료 T=4, 완료 사건은 종료 포함, 미완료 WIP은 완료량에서 제외. 각 실행은 같은 pre-dispatch 재고·수요를 깊은 복사로 복원하고 임의 외생 난수 없음(퇴화된 동일 테이프). H=허브, U=상류 가공, P와 Q=두 조립 대상. 모든 수치는 합성 시험용이며 실제 30초 이동 시간이나 생산 속도 주장 아님.

| 사례 | 저장 상태 | 주입 원인 | 허용 복구 | 예상 결과 |
|---|---|---|---|---|
| I | H에 A/B 각각 3개, P 수요 3대, BOM A+B 각 1개; P 조립 1틱, 틱당 1대 | A 및 B 출고가 평가창 이후로 지연 | 각각 실제 기존 재고를 별개 차량 TA/TB로 틱0 출고, 틱1 도착 | 함께 복구해야 틱2/3/4에 3대 완료 |
| II | H에 A 2개, 원료 R 2개, X 1개; P 수요 2대, Q 수요 1대. U가 R→B 1:1 전환 1틱, TU로 B 배송 1틱. P 처리 1틱 최대 2대, Q 처리 2틱 | A 출고 지연과 공유 차량 TR의 우선순위 D(X 우선으로 R을 뒤로 밀기) | A 별개 차량 복구, D는 TR의 두 여행 순서를 R→X로 교체. 차량 수와 수요 불변 | 두 복구가 있어야 P 2대. 하지만 Q는 X의 늦은 도착으로 종료 이후 완료, 전체 순효과 +1대 |

실제 법규와 비용 장부 구현을 갖춘 TAKT의 실험은 별도이다. 여기의 허용 가능한 이동은 작은 모형의 단일 차량 점유·용량(모든 출고가 사전 할당 차량 용량 이내라고 가정)과 비음수 재고를 검사한다. Q 완료가 종료 뒤로 이동해도 외부 주문을 삭제하지 않고 시작된 배치의 완료 사건을 큐에 남긴다. 현실 경로/운전자/도크/기존 비용 장부에 대한 합격을 주장하지 않는다. 실제 엔진에서 비교할 때 기존 판정 계약 및 수요를 그대로 유지해야 한다.

### 5.2 실행한 전체 코드

~~~python
from fractions import Fraction
from itertools import combinations, permutations
from math import factorial
from copy import deepcopy
from collections import Counter, defaultdict

T = 4

def replay(case, S):
    # same frozen pre-dispatch state for every coalition
    state = {
        'stock': {('H','A'): 3 if case == 1 else 2,
                  ('H','B'): 3 if case == 1 else 0,
                  ('H','R'): 0 if case == 1 else 2,
                  ('H','X'): 0 if case == 1 else 1},
        'demand': {'P': 3 if case == 1 else 2,
                   'Q': 0 if case == 1 else 1}}
    stock = Counter(deepcopy(state['stock']))
    d = deepcopy(state['demand'])
    queue = defaultdict(list)
    complete = Counter()
    busy = {}
    movement = []
    used = Counter()
    made = Counter()
    inputs = Counter(stock)

    def send(truck, t, src, dst, k, q):
        assert busy.get(truck, 0) <= t and stock[src,k] >= q
        stock[src,k] -= q
        busy[truck] = t + 2
        queue[t+1].append(('arrival', dst, k, q))
        movement.append((truck,t,src,dst,k,q))

    for t in range(T+1):
        for kind,p,k,q in queue.pop(t, []):
            if kind == 'finish':
                complete[p] += q
            else:
                stock[p,k] += q
        if t == 0:
            if 'A' in S:
                send('TA', t, 'H', 'P', 'A', inputs['H','A'])
            if case == 1 and 'B' in S:
                send('TB', t, 'H', 'P', 'B', 3)
        if case == 2:
            if t in (0,2):
                k = (('R' if t == 0 else 'X') if 'D' in S
                     else ('X' if t == 0 else 'R'))
                send('TR', t, 'H', 'U' if k == 'R' else 'Q',
                     k, inputs['H',k])
            # one tick conversion, one tick local shuttle
            if stock['U','R']:
                q = stock['U','R']
                stock['U','R'] -= q
                used['R'] += q
                made['B'] += q
                queue[t+1].append(('arrival','U','B',q))
            if stock['U','B']:
                send('TU',t,'U','P','B',stock['U','B'])
        # assembly starts with fixed demand/capacity; WIP after T stays queued
        if d['P'] > 0:
            q = min(d['P'],stock['P','A'],stock['P','B'],
                    1 if case == 1 else 2)
            if q:
                for k in ('A','B'):
                    stock['P',k] -= q
                    used[k] += q
                d['P'] -= q
                queue[t+1].append(('finish','P','car',q))
        if d['Q'] and stock['Q','X']:
            q = 1
            stock['Q','X'] -= q
            used['X'] += q
            d['Q'] -= q
            queue[t+2].append(('finish','Q','car',q))
        assert all(v >= 0 for v in stock.values())

    # item balances include in-flight/processing material at T;
    # assembly consumption is accounted for at batch start.
    for k in ('A','B','R','X'):
        pending = sum(q for ev in queue.values()
                      for kind,p,item,q in ev
                      if kind == 'arrival' and item == k)
        assert (sum(q for (p,item),q in inputs.items() if item == k)
                + made[k]
                == sum(q for (p,item),q in stock.items() if item == k)
                + pending + used[k])
    assert made['B'] == used['R']
    return (complete['P'],complete['Q']), tuple(movement)

def exact(values, players):
    n = len(players)
    out = {i: Fraction() for i in players}
    for i in players:
        other = [j for j in players if i != j]
        for k in range(n):
            for s in combinations(other,k):
                s = frozenset(s)
                out[i] += (Fraction(factorial(k)*factorial(n-k-1),
                                    factorial(n))
                           * (values[s|{i}]-values[s]))
    assert sum(out.values()) == (
        values[frozenset(players)]-values[frozenset()])
    return out

for case,players in [(1,('A','B')),(2,('A','D'))]:
    masks = [frozenset(), frozenset([players[0]]),
             frozenset([players[1]]),frozenset(players)]
    traces = {s:replay(case,s) for s in masks}
    assert traces == {s:replay(case,s) for s in reversed(masks)}
    print('case',case,[traces[s][0] for s in masks])
    for target in ['P','net']:
        y = {s:(traces[s][0][0] if target == 'P'
                else sum(traces[s][0])) for s in masks}
        interaction = y[masks[3]]-y[masks[2]]-y[masks[1]]+y[masks[0]]
        print(target,exact(y,players),'interaction',interaction)

# Negative control and independent permutation average.
for case,players in [(1,('A','B','Z')),(2,('A','D','Z'))]:
    masks = [frozenset(s) for k in range(len(players)+1)
             for s in combinations(players,k)]
    y = {s:replay(case,s)[0][0] for s in masks}
    direct = exact(y,players)
    via_perm = {i:Fraction() for i in players}
    for p in permutations(players):
        s = frozenset()
        for i in p:
            via_perm[i] += Fraction(y[s|{i}]-y[s],factorial(len(players)))
            s = s|{i}
    assert via_perm == direct == exact(y,tuple(reversed(players)))
    assert direct['Z'] == 0
    # candidate involvement measured by any nonzero coalition marginal
    identified = {i for i in players
                  if any(y[s|{i}] != y[s] for s in masks if i not in s)}
    assert identified == set(players)-{'Z'}
    print('dummy',case,direct,sorted(identified))
~~~

### 5.3 직접 실행 결과 및 해석

| 사례 | 연합 | P 완료[대] | Q 완료[대] | 전체 완료[대] |
|---|---|---:|---:|---:|
| I | 없음 | 0 | 0 | 0 |
| I | A | 0 | 0 | 0 |
| I | B | 0 | 0 | 0 |
| I | A+B | 3 | 0 | 3 |
| II | 없음 | 0 | 1 | 1 |
| II | A | 0 | 1 | 1 |
| II | D | 0 | 0 | 0 |
| II | A+D | 2 | 0 | 2 |

| 사례/결과량 | 사실판 대비 연합 순서 없음, 첫째, 둘째, 둘 다 [대] | 첫째 Shapley | 둘째 Shapley | interaction [대] |
|---|---|---:|---:|---:|
| I P 및 전체 | 0,0,0,3 | 3/2 | 3/2 | 3 |
| II P | 0,0,0,2 | 1 | 1 | 2 |
| II 전체 | 0,0,-1,1 | 1 | 0 | 2 |

모든 위 연합에서 비음수 재고·트럭 점유 및 품목 수량 균형 assert 통과. 역순 실행의 완료량과 movement tuple이 동일. 무관 Z를 추가한 8연합에서도 조합식과 순열 평균, 원인 ID 역순 결과가 정확히 일치하고 Z의 값은 0이었다. 후보 참여(적어도 하나의 연합에서 비영 한계효과) 집합은 I에서 A/B, II의 P에서 A/D였다. 이 검사는 **후보를 이미 제공한 상태의 조건부 원인 참여**이며, 독립적인 블라인드 근본 원인 추출 알고리즘의 합격이 아니다. 원인을 원래부터 모르는 탐지 시험은 not found(미실행).

II의 D는 P에서는 +1대, Q에서는 -1대, 전체에서는 0대. 따라서 전역 순기여가 0인 원인도 특정 조립 손실의 실제 주입 메커니즘일 수 있다. Q의 X 배송 및 생산 시작이 뒤로 이동한 효과를 숨기거나 전체 손실을 P의 값으로 과장하면 안 된다. 정지 틱 단일 원인 배분을 대체할 수 있지만, 이는 개입 선택의 반사실 차이이지 어느 lot의 실제 이동을 추적했다는 의미가 아니다. 이 수치에는 기존 실제 장부를 대입하지 않았다.

### 5.4 추가 반증 시험(실제 엔진에서 실행할 것)

| 시험 | 기대값/실패 조건 | 자료의 역할 |
|---|---|---|
| exact와 제3자 코드 | 위 배열을 DoWhy와 shapiq에 직접 넣었을 때 표와 일치; e_eff/e_1/e_max=0(유리수 기준) | 외부 구현 대조; 미실행 |
| 없는 메커니즘 / Z | 모든 연합에서 변화 없음, 값 0, 원래 원인의 값 불변 | 이번 작은 오라클 실행 통과 |
| 같은 S를 역순 평가 | 결과량, 사건·자원·장부 hash 동일; 개별 순열의 marginal 자체는 다를 수 있음 | 이번 작은 오라클 완료·movement 검사 통과, 실제 엔진 not found |
| 잘못된 복구 | H의 재고가 없는데 조립 재고를 더하거나 TR에 동시 배송 배정하는 mutant가 반드시 reject | 제약 검사 제안; mutant 전수 실행 not found |
| 잘못된 그래프 | R→U→B→P 경로를 끊거나 D를 결품 B라는 별도 근본 원인으로 중복 등록하면 주입 경로/마스크 정답 불일치 | Causal Chambers 실패 사례 https://www.nature.com/articles/s42256-024-00964-x |
| 같은 전체량·다른 시간 | 조기 추격으로 Y가 같아지는 사례에서는 Y 기여=0이어도 원래 정지·지각 장부 차이를 별도 기록 | Stockpyl 시간순서 예제 https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html |
| 실제 엔진 맹검 | 주입 메커니즘 레이블을 평가자만 보관. 후보 집합을 공통 원인 그룹까지 비교 | 사용자 목표; 실제 결과 not found |
| 시간/통계 | 새 시드별 모든 연합·정책 묶음, 같은 외생 사건과 기존 장부, 기존 법규 검사. 선택 후 독립 holdout과 배치 비중 민감도 | https://github.com/INFORMSJoC/2022.0011 ; https://github.com/DEShawResearch/random123 |

원인 집합의 precision $|\hat G\cap G|/|\hat G|$, recall $|\hat G\cap G|/|G|$, exact-set accuracy $1[\hat G=G]$, 각 분모는 후보 또는 주입 원인 개수(무차원). 무고장 조건에서는 false-positive를 별도 계산. 주입된 고장이 해당 평가 시간창 안에서 Y에 영향을 주지 않을 수도 있어 injection detection과 output attribution을 구분한다. 구조적 검출의 평가 방식 근거: https://www.nature.com/articles/s42256-024-00964-x ; 본 프로젝트 지표는 직접 정의.

## 6. 자료 관리 및 재현 계약 제안

공개 데이터의 라이선스와 재현 단위를 함께 관리할 수 있는 최소 manifest. 파일은 지금 보고서 한 개만 작성하며 별도 코드/데이터 파일은 생성하지 않는다. 다음은 추후 프로젝트가 생성할 자료의 구조 제안이다.

| manifest 항목 | 필수 값 |
|---|---|
| asset_id, source_url, citation | 원저자, 연도, venue, DOI 및 다운로드 URL |
| version, sha256, bytes, acquired_at | 실제 파일의 버전 및 checksum, 없으면 not found; 공개 metadata MD5가 있는 경우 함께 보존 |
| license_code, license_data, use_scope | MIT/CC BY/NC/연구 제한 등을 구분; not found는 권한 허가가 아님 |
| validation_level, cannot_validate | E0–E6, 주장 단위 및 제한 |
| population_id, sampling_unit, stratum, weights | 공개 자료의 관측 모집단, 연구 벤치마크, 배치 모집단, 시드 묶음, 과표집 확률과 가중 출처 |
| checkpoint, exogenous_key, horizon | 동일 상태와 외생 실현, 종료 경계 |
| graph_hash, mechanism_hash, feasibility, observed_as_of | 결정 정보/사후 정보/주입 원인 분리, 모든 연합의 자원 제약 |
| coalition_mask, policy_version, outcome_vector | 완성량(전체·공장), 정지 비용, 지각 비용, 전체 장부, OTIF, 미완료 작업/WIP/재고 및 제약 검사 |
| ground_truth_type | closed form / synthetic injected / physical intervention / historical observation / best-known / not found |
| uncertainty, run_cost | 시드 묶음 n, 분산·CI, 공분산, 정확/근사 차이, 런타임 및 호출 수 |
| split, checks, defects | train/validation/holdout, 알려진 결함, 검사 통과/미실행/실패 및 재실행 커밋 |

출처 및 영감: https://github.com/INFORMSJoC/2022.0011 ; https://github.com/juangamella/causal-chamber (데이터셋별 다운로드/checksum); https://shapiq.readthedocs.io/en/latest/api_reference_benchmark.html ; https://roadef.org/challenge/2005/en/procedure_eval.php . 이 스키마가 기존 공개 표준이라는 근거는 not found.

권장 채택 순서:
1. E0 자체 Fraction 오라클 및 DoWhy/shapiq 교차검사. 잘못된 set function의 효율성 합격을 물리 합격으로 오인하지 않는다.
2. E2 Stockpyl의 장애 의미/시간순서와 작은 BOM 게임; E3 checker/경로 제약의 스트레스 테스트. 모든 후보별 비용과 원인 발견 실패율을 분리.
3. E1 물리 개입 실측에서 원인/간선 복구를 맹검. 실제 물리에서 약한 비선형 효과를 놓친다는 실패 사례를 regression test로 사용.
4. E4 실제 관측 로그는 타임스탬프, 계층 ID, 입고/완료 분모 검증에 사용. 인과 개입 라벨을 꾸며내지 않는다.
5. E5 동결 재현 패키지로 독립 표본·기준판 재사용·희귀 장애 과표집을 처리한다. 실제 판은 전체 법규 및 장부 판정 계약을 함께 검증.
6. E6 자동차 현장 자료를 별도로 확보하기 전에는 실제 공장 정확도, 실차 손실 비용, 보편적 귀속 비율을 주장하지 않는다.

## 7. 최종 판단 및 확인하지 못한 것

이번 시각의 신규 결론은 **공개 데이터 하나를 발견해서 TAKT의 인과 귀속 정확도를 검증하는 방식이 아니라, 산술·물리 개입·BOM·경로·사건 로그·통계 설계의 서로 다른 정답을 독립적으로 조합하는 방식**이 적합하다는 것이다. 특히 실제 물리 개입 자료의 그래프 탐색 실패와 Renault 점수 정규화 문제는 단순 합성 정답과 하나의 순위만으로 품질을 선언하지 말아야 한다는 구체적인 근거를 준다. 직접 실행한 작은 모델에서도 전체 기여 0인 D가 특정 조립 생산의 실제 원인일 수 있다는 점을 검증했다.

다음은 not found 또는 미실행 상태를 유지한다: 실제 BMW/Škoda/Toyota/Hyundai 라인의 전체 개입 연합·공유 트럭 상태·양품 완성량 자료, TAKT 현장 가중치·고장 빈도, 해당 자동차 문제의 공개 causal benchmark/competition, 실제 엔진 상태 복원·법규·기존 장부의 동등성 검증, DoWhy/shapiq 실제 설치 및 교차검사 결과, 외부 데이터 전체 다운로드/checksum 실검사, 현장 실행시간 및 통계 검정력. 원본 라이선스를 확인하지 못한 자료는 재배포하지 않는다. Causal Chambers/Stockpyl 등의 전체 배포 크기나 전체 인스턴스 개수는 위에 표시한 범위 외에 추정하지 않았다. 공개 데이터에서 지원되지 않는 현실적 개입을 모형이 만들어냈다고 해서 실측 반사실로 분류하지 않는다.

설계자의 선택은 두 소형 사례의 재고·수요·고정 시간창·차량/공정 시간 및 우선순위, 원인 그룹, 검증 층과 기록 schema이다. 모두 테스트용 가정이며 기존 엔진을 바꾸지 않았다. 실험 코드는 독립 정답의 출발점이고 후보 자동 탐지·외적 정확성 인증은 아니다.

## 8. 이 시각이 우리 사례에 바꾸는 것 — 권고와 출처 대응표

| 바뀌는 것 | 근거 URL |
|---|---|
| Shapley 산술을 자체 구현 외에 공개 정답 게임과 독립 라이브러리 두 개로 교차 확인 | https://papers.nips.cc/paper_files/paper/2024/hash/eb3a9313405e2d4175a5a3cfcd49999b-Abstract-Datasets_and_Benchmarks_Track.html ; https://shapiq.readthedocs.io/en/latest/api_reference_benchmark.html ; https://www.pywhy.org/dowhy/v0.14/_modules/dowhy/gcm/shapley.html |
| 개입 실제 측정과 관측 상관을 분리, 비선형·누락 경로의 원인 검출 실패를 독립 시험 | https://www.nature.com/articles/s42256-024-00964-x ; https://github.com/juangamella/causal-chamber-paper |
| 결품 원인을 주문/출고/운송/수령 및 BOM 메커니즘별로 기록, 순서 차이 검증 | https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html |
| 그래프 구조·차량 제약·산업 인스턴스 스트레스, 실제 생산 반사실과 혼동 금지 | https://doi.org/10.1287/msom.1070.0176 ; https://roadef.org/challenge/2005/en/sujet.php ; https://doi.org/10.1287/trsc.2022.1173 |
| 순위를 위해 비용을 새롭게 정규화하지 않고 기존 장부와 고정된 기준판 차이 사용 | https://roadef.org/challenge/2005/en/procedure_eval.php |
| 이벤트 로그의 계층 키·분모·중복 수량을 검증하되 lot의 물리적 이력이라고 주장하지 않음 | https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 ; https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/ |
| 독립 시드 묶음, 홀드아웃, 의미상 외생 난수, 공통 기준판 공분산 및 희귀 원인 가중 기록 | https://doi.org/10.1287/ijoc.2023.1273 ; https://zenodo.org/records/7468744 ; https://github.com/DEShawResearch/random123 ; https://online.stat.psu.edu/stat506/Lesson06 ; https://doi.org/10.1287/mnsc.38.6.884 |
| 두 공동 필요 사례의 실제 완성량, 타 공장 상쇄, 0 기여 원인, 더미/역순을 회귀 검사 | 본 보고서 §5의 직접 실행 코드; https://doi.org/10.1515/9781400881970-018 ; https://shapiq.readthedocs.io/en/latest/auto_examples/benchmarking/plot_games_tour.html |
| 자동차 현장 자료와 기존 법규·장부 통과의 실제 독립 검증 전까지 조건부 채택 유지 | 자동차 직접 대응 공개 데이터 not found; https://proceedings.mlr.press/v162/budhathoki22a.html ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X020/webgpt.md |
