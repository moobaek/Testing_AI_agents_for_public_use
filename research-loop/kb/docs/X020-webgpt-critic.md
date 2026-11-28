---
id: X020-webgpt-critic
question_id: X020
domain: simulation-evaluation
source: webgpt-critic
title: 동시 부족의 인과 기여 배분
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #20 — 동시에 모자란 부품 때문에 발생한 정지 비용을 특정 품목이나 배송에 자의적으로 몰아주는 오류를 줄여야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X020 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X020 반대 증거 보고서 — 보존하는 인과 귀속이 반드시 올바른 인과 설명은 아니다

작성일: 2026-11-28. 판정: **정확 연합 귀속은 조건부 연구 도구로 유지하되, 실제 원인 식별 및 운영 개선을 보장한다는 해석은 보류.**

## 0. 조사 범위와 결론

기존 일반 조사본(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X020/webgpt.md, 읽은 blob ac cc의 전체 SHA accc1fbb11a2d73b5cc28702957dc3847f358834)은 전역 저장상태 재생, Shapley 수식, 공동 필요성, 데이터·공개 구현 및 실험 계약을 이미 제안했다. 이 보고서는 그 방식을 다시 소개하는 것이 아니라 **그 방식이 합격으로 보이면서도 틀릴 수 있는 상황을 찾는 반증 보고서**다. 요청된 시드 3개를 다시 확인하고, 별도로 Shapley 비판, 실제 인과 식별 한계, 제조업 인과 발견 벤치마크, 데이터 지지영역, 모형 검증, 반복 단위와 선택 편향을 탐색했다. 기존 보고서에 없던 문헌을 우선 사용했다. 전수 체계적 문헌고찰이나 외부 공장 현장 감사는 아니다.

핵심은 세 가지 명제를 분리하는 것이다.

1. 계산 정리: 하나의 완전히 정의된 게임에서 정확 Shapley의 합은 연합의 차이에 일치한다.
2. 모형 내부 인과: 그 연합별 결과가 정말로 같은 외생 사건 아래에서 해당 메커니즘만 정상화한 결과인지 검증해야 한다.
3. 실제 운영 인과: 해당 모형과 정상화가 실제 세계 및 배차 의사결정에 적합한지는 별도 증거가 필요하다.

첫째가 맞아도 둘째·셋째가 틀릴 수 있다. **양의 귀속을 실제로 제거 가능한 손실로, 음의 귀속을 고장이 유익하다는 결론으로, 0을 무원인으로 해석하면 실패한다.** 아래 반례는 모형의 총계가 정확해도 그러한 결론이 성립하지 않음을 보인다. 방법론적 근거: Sundararajan & Najmi (2020), ICML, https://proceedings.mlr.press/v119/sundararajan20b.html ; Bilodeau et al. (2024), PNAS, https://doi.org/10.1073/pnas.2304406120 ; Sargent (2013), Journal of Simulation, https://doi.org/10.1057/jos.2012.20 .

| 근거 분류 | 이 보고서의 판단 |
|---|---|
| 확립된 수학 | 정해진 연합 게임의 합계 보존; 서로 다른 가치함수의 같은 Shapley 벡터; 관측 및 개입 주변분포만으로 개별 반사실을 일반적으로 식별할 수 없음 |
| 공개 논문의 반대 결과 | Bosch 기반 causalAssembly의 전체 라인에서 기본 인과 발견 방법들이 빈 그래프의 SHD보다 낫지 않음; SHAP 계열의 완전성·선형성이 특정 설명 과제를 보장하지 못한다는 정리 |
| 일반 검증 관행 | 음성 대조, 독립 검증, 모형 검증과 현실 타당성 구별, 독립 실험 단위, 공동 기준 보존, 개입 명세 |
| 논쟁 또는 선택 의존 | 어떤 정상화·플레이어 정의·목적량·시계를 택할지, 조건부 대 주변분포 설명, 제약형 연합에 어떤 분배 규칙을 쓸지 |
| 직접 입증되지 않은 주장 | 실제 자동차 네트워크 손실에 대한 개별 사건 인과 귀속 정확도, 출하량 개선 및 실차량 손실비용 개선의 일반적 보장 |
| not found | 이 프로젝트 실제 엔진의 연합별 독립 재현, 실공장 동일 상태 반복 개입, 공개 BMW/Škoda/Toyota/Hyundai 다품목 결품 및 배송 밀어내기 연합별 완성차 자료, 배치 원인 빈도, 독립 외부 재현으로 확인된 해당 적용법의 실패율 |

출처: https://proceedings.mlr.press/v119/sundararajan20b.html ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10786278/ ; https://proceedings.mlr.press/v236/gobler24a.html ; https://escholarship.org/uc/item/44s6x4c7 ; https://doi.org/10.1057/jos.2012.20 . 마지막 두 행은 본 조사에서의 증거 부족이며 방법 전체가 틀렸다는 실증은 아니다.

### 0.1 내부 전제 및 범위

내부 00-PROJECT-BRIEF.md(2026-11-28, 잠정 자료)에 따르면 Leipzig 판은 24,780틱, 1틱 30초, 조립은 BOM 모든 부품·수요·유휴 라인이 충족되어야 시작한다. 공장/품목별 집계 재고만 있고 로트 정체성이 사라지며, 저장/복원·분기 재생 기능은 있지만 전역 결합 때문에 경로가 조기 분기한다. 기존 장부는 정지 비용, 작지 종료시 지각 비용, 차량/재고 등 비용을 포함한다. 외부 수요, 판별 법규 검사, 기존 장부와 판정 계약은 본 비교에서 변경하지 않는다. 내부 자료의 독립 외부 URL 및 실제 재생 코드의 확인: **not found**. 기존 공개 가능한 연구 문서 위치는 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X020/webgpt.md 이며 외부 실증은 아니다.

아래 두 소형 사례의 정수, 틱, 용량, 수요는 연구자가 설계한 검증용 가정이며 실제 공장 측정값이 아니다. Python 표준 라이브러리로 실행해 얻은 수치를 포함한다. 실 엔진에서 이 모형을 구현하거나 검증한 것은 아니다.

## 1. 가장 위험한 반대 증거: 수학적 공리와 원인 식별 사이의 간극

### 1.1 유일성은 게임에만 해당한다

Sundararajan, Mukund & Najmi, Amir (2020), The Many Shapley Values for Model Explanation, ICML 37, PMLR 119:9269–9278. https://proceedings.mlr.press/v119/sundararajan20b.html . 모델 설명에서 참조 데이터와 게임을 구성하는 방법에 따라 서로 다른 값이 나오고, 모델이 사용하지 않는 특징도 조건부 설명에서 값을 받을 수 있음을 논증한다. Kumar, I. Elizabeth, Venkatasubramanian, Suresh, Scheidegger, Carlos & Friedler, Sorelle (2020), Problems with Shapley-value-based explanations as feature importance measures, ICML 37, PMLR 119:5491–5500. https://proceedings.mlr.press/v119/kumar20e.html . 설명 목적과 게임의 수학적 성질이 일치하지 않는 문제 및 인과 가정 도입의 필요성을 분석한다.

이는 예측 특징 귀속에 대한 비판이지 정확한 DES 반사실의 가법성 정리를 반박하지 않는다. 우리 경우에 필요한 대응은 다음과 같다. 하나의 결과량으로 정해진 v에서 유일한 분배를 얻었더라도, 다른 정상화 함수·다른 시간창·다른 플레이어 단위의 v에 대해 유일한 물리적 손실 분배라고 말하지 않는다.

Bilodeau, Blair, Jaques, Natasha, Koh, Pang Wei & Kim, Been (2024), Impossibility theorems for feature attribution, PNAS 121(2):e2304406120. https://pmc.ncbi.nlm.nih.gov/articles/PMC10786278/ . 비교적 풍부한 모델 클래스에서 완전하고 선형인 특징 귀속이 국소 반사실 행동 추론·recourse·허위 특징 발견 등의 특정 과제에서 무작위 추측을 일반적으로 이길 수 없다는 불가능성 결과를 제시한다. 과제별 직접 모델 평가가 유리한 경우를 보인다. **적용 한계:** 우리 정확 연합 재생이 무작위보다 못하다고 이 정리가 증명한 것은 아니다. 다만 귀속 벡터만 저장하고 원래 연합 결과를 폐기하는 방식에 직접적인 경고다.

### 1.2 두 개의 서로 다른 게임이 동일한 결과 벡터를 만든다

직접 구성한 수학 반례. 두 원인 A, B. v는 기준판 대비 완성 대수[대/구간]이다.

| 게임 | v(∅) | v(A) | v(B) | v(AB) | φA | φB | δAB |
|---|---:|---:|---:|---:|---:|---:|---:|
| 공동 필요형 | 0 | 0 | 0 | 2 | 1 | 1 | 2 |
| 독립 회복형 | 0 | 1 | 1 | 2 | 1 | 1 | 0 |
| 중복 회복형 | 0 | 2 | 2 | 2 | 1 | 1 | -2 |

모두 보존식을 만족한다. 첫 게임에서는 어느 단독 행동도 생산을 회복하지 않는다. 둘째는 단독 행동이 가능하다. 셋째는 어느 한 개입이면 충분하다. 따라서 결과 막대그래프의 1:1만으로는 최소 복구 집합, 보완성, 중복성을 알아낼 수 없다. 이것은 본 보고서에서 구성한 정확한 반례이며 공식 근거는 Shapley (1953), Contributions to the Theory of Games II, https://doi.org/10.1515/9781400881970-018 및 Sundararajan & Najmi (2020), https://proceedings.mlr.press/v119/sundararajan20b.html .

### 1.3 원인 ID 분할의 취약성: 실제 손실은 같은데 점유율이 변한다

동일한 복구 A를 A1, A2라는 두 개의 별칭으로 등록하고 OR 조건으로 둘 중 하나가 A를 정상화한다고 하자. v는 두 메커니즘 모두 필요할 때만 6대를 회복하는 게임으로 시작한다.

- 원래 A AND B: φA=3, φB=3.
- (A1 OR A2) AND B: 3개 플레이어의 6개 순열에서 B는 4회, A1과 A2는 각각 1회 pivotal하므로 φA1=1, φA2=1, φB=4. 같은 물리적 A의 합은 2로 줄어든다.
- 반대로 A OR B인 대체 복구 게임(v=6 if at least one restored)에서 A 복구를 A1/A2로 중복 등록하면 각각 2, B=2로 되어 A의 합이 원래 3에서 4로 증가한다.

합계는 모두 6이다. 원인 ID만 바꿔 기여가 변할 수 있다. Han, Dongge, Wooldridge, Michael, Rogers, Alex, Ohrimenko, Olga & Tschiatschek, Sebastian (2023), Replication Robust Payoff Allocation in Submodular Cooperative Games, IEEE Transactions on Artificial Intelligence 4(5):1114–1128, https://doi.org/10.1109/TAI.2022.3195686 는 중복 자원을 가진 부분모듈 게임에서 Shapley가 복제 조작에 강건하지 않음을 분석했다. 위 OR 예시는 해당 방향의 직접 산술 예시이고 AND 예시는 본 보고서의 별도 보완성 반례다. 이 논문에서 연구한 복제 견고성과 독립 논문 재현 실패는 다른 개념이다.

**프로젝트 변경:** 물류 이벤트 그래프의 간선 수나 결품 SKU 수를 플레이어 수로 삼지 말고 실제 복구 함수와 주입 메커니즘의 의미를 기준으로 중복을 제거한다. 상류 원인과 그 파생 결품을 한 게임에서 무조건 동등한 독립 원인으로 넣는 것을 금지한다. 그룹 단위 게임과 세부 게임의 차이를 별도 민감도로 기록한다. 그룹/개별 게임의 결과가 같다는 일반 정리는 없다.

### 1.4 실제 원인과 분배율, 책임, 최선의 레버는 다른 개념이다

Chockler, Hana & Halpern, Joseph Y. (2003), Responsibility and Blame: A Structural-Model Approach, IJCAI 18:147–152, https://ijcai.org/proceedings/2003/21 ; 확장판(2004), Journal of Artificial Intelligence Research 22:93–115, https://www.cs.cornell.edu/home/halpern/abstract . 실제 인과의 책임 개념을 다른 변수의 조건 변경이 얼마나 필요한지로 확장하며, 행위자 정보에 관한 blame과 구별한다.

본 적용에서는 공동 필요형에서 단독 복구가 무효라고 해서 A, B의 원인 참여를 부정하지 않는다. 또한 원인 참여가 있더라도 그 원인의 예방 조치가 현재 의사결정 시점에 가능하다는 보장이 없다. 제품별 귀속, 실행가능 최적 레버, 사고 사후 책임 및 물리적 재고 추적을 별도 열로 관리한다. 같은 주입 원인이 있었는데 시간창 내 실제 순손실 기여가 0일 수 있다.

## 2. 개입이 존재하지 않거나 식별되지 않는 반례

### 2.1 지원영역 밖의 보간은 증거가 아니다

Petersen, Maya L., Porter, Kristin E., Gruber, Susan, Wang, Yue & van der Laan, Mark J. (2012), Diagnosing and responding to violations in the positivity assumption, Statistical Methods in Medical Research 21(1):31–54, https://pmc.ncbi.nlm.nih.gov/articles/PMC4107929/ . 어떤 하위집단에 처치가 희박하거나 존재하지 않는 경우 편향·분산 문제와 추정 대상의 변경을 다룬다. 구조적 불가능성은 표본수를 늘려도 해소되지 않는다. VanderWeele, Tyler J. & Hernán, Miguel A. (2013), Causal Inference Under Multiple Versions of Treatment, Journal of Causal Inference 1(1):1–20, https://doi.org/10.1515/jci-2012-0002 는 같은 처치명이 여러 시행 버전을 숨길 때의 식별 문제를 다룬다.

관측 학습으로 어떤 상태 h에서 행동 a의 효과를 알아내려면 관련 행동이 실제로 가능한지, 그 상태에서 데이터로 지지되는지를 구분해야 한다. 이산 행동의 관측적 positivity 조건은 목표 집단의 상태 h에 대해 P(A=a|H=h)>0이다. A는 행동, H는 사전 관측 이력, 확률은 무차원. 시뮬레이터에서 가능한 미관측 행동을 정확히 계산할 수는 있지만 이는 모형 구조에 의존하는 외삽이지 관측 실증이 아니다.

예: 운전자 휴식 중인데 즉시 출발하는 경우는 단순히 희귀한 행동이 아니라 허용되지 않는 행동이다. 재고를 +100개 덮어쓰는 행위도 정상 공급과 같지 않다. 어떤 판의 '배송 지연 제거'에는 조기 발주, 재고 이동, 차량 우선순위 조정, 공급자 장애 예방이라는 서로 다른 버전이 있다. 비용, 다른 배송 및 실제 의사결정 정보가 다르므로 각각 다른 게임이다. 실제 엔진에서 지원되는 버전은 **not found**. 법규 근거는 EU Regulation (EC) No 561/2006, https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; 해당 판의 기존 법규 검사 유지가 실험 조건이지 이 문서의 자체 법률 적합성 인증이 아니다.

### 2.2 상관·무작위 실험·개별 반사실은 동일하지 않다

Tian, Jin & Pearl, Judea (2000), Probabilities of causation: Bounds and identification, Annals of Mathematics and Artificial Intelligence 28:287–313, https://ftp.cs.ucla.edu/pub/stat_ser/r271-A.pdf (저자 기관 요약 https://escholarship.org/uc/item/44s6x4c7 ). 필요/충분 원인의 확률을 식별하려면 조건이 필요하며, 일반적으로 상·하한만 식별할 수 있음을 보인다.

다음은 그 원리에 따른 본 보고서의 직접 구성 반례. A∈{0,1}은 무작위 운송 행동, U∈{0,1}은 독립이고 두 값의 확률이 각각 1/2인 숨은 충격, Y∈{0,1}은 완성 여부[대]. 두 구조모형 M0, M1:

$$
M_0:Y=U,\qquad M_1:Y=U\oplus A.
$$

$\oplus$는 XOR. 양쪽 모두 모든 a에서 P(Y=1|do(A=a))=1/2이고 관측 P(A,Y)도 동일하다. 사실 세계 A=0,Y=0이면 U=0이다. 그러나 M0에서 Y(1)=0, M1에서 Y(1)=1이다. 따라서 같은 관측 자료와 같은 집단 평균 개입 효과(0)에서도 이 개별 실패의 회복 여부가 다르다. 두 모형이 모두 물리적 물류 모델이라는 주장이 아니라 개별 반사실의 식별 한계를 보여주는 이진 예제다.

결론: 실제 사건 단위 결과에는 구조적 외생 사건의 동일성이 필요하다. 시뮬레이터는 구조가 주어진 실험실이므로 동일 의미의 U를 저장할 수 있으나 실제 공장 U를 정확히 측정했다는 뜻은 아니다. 집단 분포 이동을 정확히 설명해도 개별 사건 손실을 재현했다고 간주하지 않는다.

### 2.3 그래프 방향·숨은 공통원인·메커니즘 변화의 오인

DoWhy 공식 GCM 평가 문서는 X→Y→Z와 역방향 X←Y←Z가 동일한 조건부 독립 제약을 만족할 수 있어 그래프 오류는 발견할 수 있어도 일반적으로 정답을 확증할 수 없다고 설명한다. https://www.pywhy.org/dowhy/main/user_guide/modeling_gcm/model_evaluation.html .

본 모형의 적대적 예제: 공통 도크 폐쇄 C로 A/B 입고가 함께 지연되고 Y가 줄어든다. 측정 로그에 C가 빠진 채 A/B와 Y만 있으면 별개 공급자 장애, 도크 공통원인, 선후관계가 다른 대체 설명을 구별하기 어려울 수 있다. 조건부 분포 P(B|A) 변화를 B 자체 메커니즘 고장으로 해석하면 C를 누락한다. 또 이미 배차 선택에 의해 결정된 사후 ETA나 완성 결과를 사전 입력으로 사용하면 원래 선택과 다른 정보 구조가 생긴다.

관련 근거: Budhathoki et al. (2021), AISTATS §5, https://proceedings.mlr.press/v130/budhathoki21a/budhathoki21a.pdf ; Budhathoki et al. (2022), ICML §3.4, https://proceedings.mlr.press/v162/budhathoki22a/budhathoki22a.pdf ; DoWhy 공식 평가 문서 https://www.pywhy.org/dowhy/main/user_guide/modeling_gcm/model_evaluation.html .

추가로 Shah, Rajen D. & Peters, Jonas (2020), The hardness of conditional independence testing and the generalised covariance measure, Annals of Statistics 48(3):1514–1538, https://doi.org/10.1214/19-AOS1857 는 연속 조건변수를 가진 일반적인 조건부 독립 검정에서 강한 제한이 있음을 보인다. 따라서 메커니즘 변화 검정에서 비유의 결과를 '변화 없음의 증명'이라고 보지 않는다. 해당 정리는 모든 제한된 모형의 검정력이 0이라는 말이 아니며 표본 수·모형 가정·검정력을 별도로 평가한다.

## 3. 원래 시드 문헌과 외부 반대 실증의 교차 검토

### 3.1 지정 문헌이 주장하지 않은 것

| 원문 | 확인한 내용 | 우리 적용에서 부정하는 과대해석 |
|---|---|---|
| Budhathoki, Janzing, Blöbaum, Ng (2021), Why did the distribution change?, AISTATS, PMLR 130:1666–1674. https://proceedings.mlr.press/v130/budhathoki21a.html ; https://www.amazon.science/publications/why-did-the-distribution-change | 조건부 메커니즘을 교체하고 두 분포 변화에 기여량을 계산. §5에서 그래프의 Markov 동치류 문제 및 조건부 독립 검정 사용 | 분포 비교만으로 동일 실현 사건의 손실을 복구했다고 볼 수 없음; 각 모듈의 교체 가능성을 물리 자원 제약에서 별도 검증해야 함 |
| Budhathoki, Minorics, Bloebaum, Janzing (2022), Causal structure-based root cause analysis of outliers, ICML, PMLR 162:2357–2369. https://proceedings.mlr.press/v162/budhathoki22a.html ; https://proceedings.mlr.press/v162/budhathoki22a/budhathoki22a.pdf | 함수형 모형과 그래프 및 외생잡음의 복원 가정; §3.4는 인과 발견 문제 자체를 해결하지 않으며 그래프/FCM 오지정 가능성을 인정. §5.1은 제한된 시뮬레이션 순위 평가 | 완성 차량 단위 또는 법규 내 복구 조치의 검증이 아님. 일부 간선 누락의 결과를 모든 오지정에 일반화하지 않음 |
| DoWhy 공식 distribution_change 문서 https://www.pywhy.org/dowhy/main/user_guide/causal_tasks/root_causing_and_explaining/distribution_change.html | 두 데이터 집합에서 분포를 바꾼 노드 메커니즘을 식별; 병렬→직렬 변경의 합성 예제 | 해당 함수 출력은 별도 차이 함수와 그래프를 명시하지 않는 한 차량 대수나 동일 checkpoint의 반사실 순생산량이 아님 |

2022 논문의 §5.1은 생성한 그래프 1,000개, 그래프당 학습 2,000 표본, 테스트 10개, 사건당 주입 원인 1~5개의 합성 평가를 실시했다. 원인 순위를 구조적 영향과 주입 정도에 근거해 구성하며 자체 휴리스틱의 역설도 언급한다. 단위는 NDCG 순위 품질이며 차량 생산량이 아니다. §3.4의 invertibility 및 인과 발견 한계가 실질적인 전제다. 원문: https://proceedings.mlr.press/v162/budhathoki22a/budhathoki22a.pdf . 제한된 오지정 실험에서의 성능이 우리 차량·도크 결합 구조의 무조건적 안전성을 보장한다는 해석은 배제한다. 두 시드 논문의 독립 재현으로 확인된 자동차 인바운드 실패율: **not found**.

### 3.2 가장 직접적인 추가 반대 근거: Bosch의 제조 조립라인 기반 벤치마크

Göbler, Konstantin; Windisch, Tobias; Drton, Mathias; Pychynski, Tim; Roth, Martin; Sonntag, Steffen (2024), causalAssembly: Generating Realistic Production Data for Benchmarking Causal Discovery, 3rd Conference on Causal Learning and Reasoning, PMLR 236:609–642. 원문 https://proceedings.mlr.press/v236/gobler24a.html ; https://proceedings.mlr.press/v236/gobler24a/gobler24a.pdf (Fig. 6–7, Appendix D, Table 3). 코드 https://github.com/boschresearch/causalAssembly .

실제 제조 조립라인 측정에서 일부 물리적 인과 관계를 정하고 조건부 분포를 추정해 만든 반합성 데이터다. 완전한 실공장 ground truth를 직접 측정한 것은 아니다. Fig. 6의 전체 라인(98변수, 반복 100회, 각 5,000 표본)에서 기본 설정 방법들은 구조 Hamming 거리(SHD)로 빈 그래프보다 낫지 않았다. NOTEARS의 상대적으로 낮은 SHD/SID는 희소한 출력과 낮은 recall도 함께 고려해야 한다. 반면 Fig. 7의 Station 3(16변수, 반복 100회, 각 500 표본)에서는 다수 방법이 random regress보다 나았고 DirectLiNGAM이 여러 지표에서 좋은 성능을 보였다. Appendix D에는 CPDAG 비교도 실려 있다. Fig. 6/19 전체 라인 벤치마크 계산량은 8코어·32 GB Linux에서 16.90시간(표 3의 전체 작업 시간이지 단일 개입 시간 아님). 원문 그림과 표 텍스트 확인; 표 3 페이지 이미지는 도구 오류로 열리지 않아 텍스트만 사용했다. 출처: https://proceedings.mlr.press/v236/gobler24a/gobler24a.pdf .

이 결과는 인과 발견 알고리즘에 대한 부정 결과이며, 이미 정확한 구조와 실행 가능한 개입을 확보한 DES Shapley의 직접 실패를 뜻하지 않는다. 그러나 구조를 로그에서 자동 학습한 뒤 그 그래프의 귀속을 실제 원인이라고 믿는 경로에 특히 중요하다. 국소 모형에서 통과했다는 이유만으로 전역 결합 모델에 통과 표시를 할 수 없다.

정의: E*는 정답 방향 간선 집합, Ehat는 추정 간선 집합. Precision=|E*∩Ehat|/|Ehat|, Recall=|E*∩Ehat|/|E*|, F1=2PR/(P+R). 모두 무차원, 분모 0은 NA 처리 규칙 사전 명시. SHD는 간선 삽입·삭제·방향 반전으로 정답 그래프에 도달하는 수정 개수[간선 변경 수]. SID는 구조가 암시하는 개입 추론의 불일치에 관한 지표로 구조적 정확성과 구별된다. 정의·실험 출처: https://proceedings.mlr.press/v236/gobler24a/gobler24a.pdf .

### 3.3 인접 분야에서의 실제 실패와 한계

Xu, Junjielong; Zhang, Qinan; Zhong, Zhiqing; He, Shilin; Zhang, Chaoyun; Lin, Qingwei; Pei, Dan; He, Pinjia; Zhang, Dongmei; Zhang, Qi (2025), OpenRCA: Can Large Language Models Locate the Root Cause of Software Failures?, ICLR. https://proceedings.iclr.cc/paper_files/paper/2025/hash/d29b8d53678015079e1d245c023e49d2-Abstract-Conference.html ; https://github.com/microsoft/OpenRCA . 원 논문 벤치마크는 기업 소프트웨어 3종의 장애 335개와 68 GB 초과 텔레메트리를 포함한다. 전용 RCA-agent를 써도 당시 최상 모델 Claude 3.5가 해결한 비율이 11.34%라는 결과를 보고했다. 이 숫자는 2025년 논문 조건의 결과이지 2026년 최신 성능이 아니다. 자동차 부품의 인과 귀속이나 Shapley 평가와도 다르다. 단, 로그가 많이 제공된다는 사실 자체가 원인 식별의 합격 증거가 되지 않는다는 인접 부정 사례다. 공개 구현/데이터 접근 경로는 위 저장소이며 이 조사에서 실제 다운로드·평가 재실행은 하지 않았다.

Sargent, Robert G. (2013), Verification and validation of simulation models, Journal of Simulation 7:12–24, https://doi.org/10.1057/jos.2012.20 . 개념모형 타당성, 모형 구현 검증, 운영 타당성, 데이터 타당성을 구별한다. 그 구별을 그대로 적용하면 정확 oracle은 계산 검증이고, 실공장 독립 intervention 자료가 없는 상태에서는 운영 타당성을 부여할 수 없다.

실제 조립라인 동시 결품·상류 트럭 밀어내기에 대해 개입 기반 귀속을 현장 적용했다가 반증된 대조 실험, 독립 재현 실패율, 공개 완성차 단위 causal attribution 벤치마크: **not found**. 반대로 실제 현장에서 성공했다는 충분히 일치하는 공개 실험도 **not found**. 위 논문들은 관련 과제의 실패이지 이 프로젝트에 대한 직접 임상시험에 해당하지 않는다.

## 4. 물리 제약이 있는 반사실: 값이 없는 연합을 숨기지 말라

### 4.1 단위 및 기록 계약(반증에 필요한 최소분)

기존 일반본의 단위 구분을 다음 실패 검사로 좁힌다. 분석 단위는 개입의 최초 인과 영향보다 앞선 저장 상태 c, 전역 판, 동일 의미 외생 사건 테이프 u, 고정 horizon T. 통계 단위는 같은 c/u를 공유하는 연합 전체가 한 묶음인 독립 seed cluster. 설명 대상은 완료된 양품 차량 대수이며 정지틱 및 비용과 구별한다.

$$
X_{t+1}=F_S(X_t,\pi(H_t^{obs}),U_t),\qquad
Y_S=\sum_{p\in P_A}\sum_{e:\,t_0<t_e\le T}q_{p,e}^{good}.
$$

X는 전역 상태, S는 정상화 메커니즘 집합, π는 고정 정보제약의 배차 정책, H^obs는 결정 당시 관측 정보, U는 의미상 동일한 외생 충격, t는 틱, P_A는 평가대상 조립공장 집합, q는 완료량[대], Y는 [대/구간]. 정책이 달라져 새 사건이 생기더라도 같은 외생 사건의 의미를 보존하고 내생 결과는 재계산한다. 원래 외생 수요·기존 장부·법규를 고정한다. 출처 원리: https://escholarship.org/uc/item/6d71p32b ; https://doi.org/10.1057/jos.2012.20 ; https://doi.org/10.1287/mnsc.38.6.884 . 구체적 기록 스키마는 프로젝트 제안이다.

| 시점 | 실제로 알고 있는 정보 | 잘못 사용하는 정보 / 거부 조건 |
|---|---|---|
| 개입 결정 직전 | 재고, 공개된 작지와 납기, 당시 ETA, 차량 위치/운전자 시계, 가용 도크·후보 | 미래에 실제로 일어난 교통·고장·완료값, 주입 정답을 선택에 사용 |
| checkpoint | 전역 재고, 운송 중 재고, WIP, 남은 서비스/운행 시간, 이벤트 순서·큐, 난수 주소, 장부 누계 | 정지 발생 이후 저장하고 그 이전에 일어났어야 할 배송을 되돌리지 않은 채 정상화 |
| 사후 | 원본 사실 로그, 주입 메커니즘 레이블, 비교 연합 결과 | 추론된 경로를 관측된 로트 이동으로 기록; 같은 집계 재고에서 특정 개체의 실제 로트 정체성 주장 |
| 실행 결과 | 전체 네트워크 P/Q 등 공장별 완성량, 비용·정시율, 누락/밀린 배송·재고 | 복구된 공장만 세고 희생된 공장·운전자 위반을 제외 |

보존식의 예(엔진 대체가 아니라 검증 조건): 재고 I, 출고 L, 입고 R, 생산 P, 소비 C 및 폐기 W를 같은 품목의 [개]로 기록할 때 I(t+1)=I(t)+R+P-L-C-W. 운송 중 수량 및 WIP도 포함한 네트워크 잔고, BOM 투입 및 변환 산출의 관계, 차량/도크 용량과 중복 점유, 운전자 법규를 검사한다. 적법성은 기존 법규 모듈에서 판단하고, 사후에 새로 위반된 연합은 숫자에 불가능 플래그를 붙인다. 외부 근거: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; 기존 내부 모델 공개 독립 검증 **not found**.

### 4.2 수식: 합계 보존이 허구의 물량도 보존할 수 있다

N={1,…,m}은 복구 플레이어 집합, v(S)=Y_S-Y_∅ [대]. Δ_i(S)=v(S∪{i})-v(S) [대]. 정확 Shapley는

$$
\phi_i=\sum_{S\subseteq N\setminus\{i\}}
\frac{|S|!(m-|S|-1)!}{m!}\Delta_i(S),\qquad
\sum_i\phi_i=v(N)-v(\emptyset)=v(N).
$$

상호작용:

$$
\delta_{ij}(S)=v(S\cup\{i,j\})-v(S\cup\{i\})-v(S\cup\{j\})+v(S).
$$

두 플레이어에서 a=v(A), b=v(B), c=v(AB), δ=c-a-b, φA=(a+c-b)/2, φB=(b+c-a)/2. 모든 값 [대]. 동일 연합 집합의 값이 일정하다면 각 순열의 합은 망원합으로 c가 된다. 따라서 가짜 재고를 더하거나 다른 라인의 배송을 삭제한 연합값에 대해서도 산술 합계는 보존한다. 수학 근거: Shapley (1953), https://doi.org/10.1515/9781400881970-018 ; https://proceedings.mlr.press/v119/sundararajan20b.html .

**보존 기준은 최소한 이중이어야 한다.** (i) 귀속 총량 보존, (ii) 모든 연합의 물리적 타당성. 독립 참조 Yref가 있으면 Yref-Y∅=Σφ+R, R=Yref-YN [대]. 미설명 R을 0으로 강제하지 않는다. φ와 δ를 동시에 더하지 않는다. 부호를 자르거나 양수로만 다시 정규화하면 설명량이 바뀐다. c=0이면 비율 φ_i/c는 정의되지 않는다.

### 4.3 불가능 연합의 값은 not found/NA이지 0이 아니다

예: 현재 차량 한 대가 고정된 두 노선을 같은 시간에 수행해야 A와 B를 동시에 정상화한다고 정의했다면 두 개입의 결합은 존재하지 않는다. c가 정의되지 않으면 위 표준 Shapley 자체가 정의되지 않는다. '한 대를 더 추가'는 별도 자원 증설 게임으로 명시해야 한다. 물량과 법규를 그대로 유지하면서 스케줄을 재계산하는 방법도 다른 게임으로 명시한다.

일부 연합 결과가 미지수인 경우에는 가능한 출력의 논리적 경계를 사용해 불확실성을 보일 수 있다. 예를 들어 c=4, b=0은 확인됐으나 a가 모델 오지정 때문에 미확인이고 논리적 범위가 -2≤a≤4라면 φA=(a+4)/2∈[1,4], φB=(4-a)/2∈[0,3]. 단위 [대], 숫자는 본 보고서의 가상 예다. 이 경계는 실제로 값이 존재하지만 미지인 연합에만 적용한다. 구조적으로 불가능한 연합에 숫자 경계를 부여해 물리적 가능성을 주장하지 않는다.

제안하는 세 가지 처리: (1) 값 정의와 모든 연합 실행 가능성이 확보될 때까지 표준 귀속 보류, (2) 항상 함께 실행되는 메커니즘을 복구 가능한 한 그룹으로 정의, (3) 사전 고정한 전체 스케줄러 g(S)로 일부 요청이 지연/거부되어도 각 S에 대해 실제 수행 결과를 계산; 이 경우 귀속은 '복구 요청 정책'에 대한 것이며 모든 요청이 충족된 세계에 대한 것이 아니다. 선행 제약형 대안: Faigle & Kern (1992), International Journal of Game Theory 21:249–266, https://ideas.repec.org/a/spr/jogath/v21y1992i3p249-66.html . 이 방법을 일반적인 공유 자원 불가능 연합에 그대로 적용할 수 있다는 보장은 **not found**. 현실적 지지영역과 복수 시행버전 근거 https://pmc.ncbi.nlm.nih.gov/articles/PMC4107929/ ; https://doi.org/10.1515/jci-2012-0002 .

## 5. 공개 구현을 반증 도구로 사용하는 법

| 도구/데이터 | 확인된 공개 자료 | 잘못된 사용 / 검증할 것 |
|---|---|---|
| DoWhy GCM | https://github.com/py-why/dowhy ; https://www.pywhy.org/dowhy/main/user_guide/causal_tasks/root_causing_and_explaining/distribution_change.html | distribution_change의 기본 분포 차이를 완료대수로 바꿔 부르지 않는다. 그래프의 방향, 조건부 메커니즘, 목표 함수와 샘플링 오차를 먼저 검증 |
| DoWhy counterfactuals | https://www.pywhy.org/dowhy/v0.12/user_guide/causal_tasks/what_if/counterfactuals.html | 관측으로부터 외생 잡음 복원에는 더 강한 가정 필요. 해당 버전 문서상 연속 관측 데이터의 point counterfactual 지원을 정수 재고 및 이산 이벤트에 자동 확대하지 않음. 실제 외생 noise_data를 가진 경우와 새로 표집한 경우 구별 |
| DoWhy 모델 평가 | https://www.pywhy.org/dowhy/main/user_guide/modeling_gcm/model_evaluation.html | 그래프 반증 실패가 참인 그래프의 증명이 아님. 적합도와 인과 식별을 별도 검사 |
| causalAssembly | https://github.com/boschresearch/causalAssembly ; https://proceedings.mlr.press/v236/gobler24a.html | 생산라인 반합성 그래프와 hard/soft intervention 지원. 관측 그래프 검색의 실패 평가에는 유용, 자동차 물류 공유 자원 및 전체 손실 정답은 없음. 저장소 AGPL-3.0 표시, 제품 통합 전 별도 라이선스 검토 |
| OpenRCA | https://github.com/microsoft/OpenRCA ; https://proceedings.iclr.cc/paper_files/paper/2025/hash/d29b8d53678015079e1d245c023e49d2-Abstract-Conference.html | 대규모 로그 기반 원인 검색 대조, 물류·수량 귀속 성능으로 이식 금지 |
| 정확 연합 오라클 | 본 보고서 §6의 표준 Python 코드; 수학 출처 https://doi.org/10.1515/9781400881970-018 | 후보가 맞다는 전제에서 게임 계산을 검증, 자동 원인 발견을 증명하지 않음 |

추가 공개 구현의 자동차 동시 결품 + 배송 밀어내기 + 법규 + 로트 없는 재고를 모두 담은 직접 실행 benchmark, 독립 재현 자료: **not found**. 이번 조사에서는 DoWhy와 causalAssembly 패키지 설치 및 전체 데이터 실행은 하지 않았다.

### 5.1 계산량 때문에 원인 누락을 숨기는 실패

완전 게임의 고유 연합은 2^m개, 각 플레이어 주변효과 항 수는 2^(m-1), 모든 순열을 직접 열거하면 m!개다. m=2,5,10,20이면 연합 수는 각각 4,32,1,024,1,048,576(조합 산술). 재생 비용 c_S[초/연합], 반복 r개이면 순차 walltime의 단순 모형 W=Σ_rΣ_S c_{rS}. 원본 기준 재생 캐시, 병렬 실행 및 공유 prefix에 의한 실제 절감은 별도 측정해야 한다. 참고: Budhathoki et al. (2022) §3.4, https://proceedings.mlr.press/v162/budhathoki22a/budhathoki22a.pdf ; DoWhy 정확/근사 Shapley 코드 https://www.pywhy.org/dowhy/v0.14/_modules/dowhy/gcm/shapley.html . 실제 TAKT 재생 비용: **not found**. 이 수치에 공장 AMS 후보 평가의 시간을 대입하지 않는다.

희귀 공동작용이 있을 때 단독 정상화 값이 0이라는 이유로 후보를 없애면 v(N)이 잘못 정해진다. 순열 추정량 \hat φ_i=K^{-1}Σ_k Δ_i(P_i^k)에서 K는 순열 샘플 개수, P_i^k는 선행 플레이어 집합. 독립 균등 순열 및 고정 정확 v라는 가정에서 조건부 MC 표준오차는 s(Δ_i)/√K [대]다. 같은 순열로 모든 플레이어를 평가하면 합계는 K가 작아도 정확할 수 있다. 따라서 합계 오차 0을 근사 정확도 기준으로 사용할 수 없다. 독립 정확 oracle 대비 각 i 오차, 상호작용 오차 및 반복별 MC 변동을 측정해야 한다. 위는 순열 평균식의 직접 유도다.

## 6. 추가 반증용 소형 저장상태 재생: 유한 시간창과 순손실 취소

기존 일반본이 기본 보완성 및 한쪽 공장 손실을 설명했으므로 여기서는 **종료시각을 바꾸면 결과가 사라지는 대조**, 그리고 **표적 공장의 회복이 전체 순회복 0인 대조**를 실제 실행했다. 합성 fixture의 외생 입력은 고정, 난수 없음. 수량은 모두 정수, 생산 사이클 1틱, 입고 후 해당 틱 끝에 양품 완료, 사전 정의된 경로·이동/대기 시간·트럭 용량 가정. 결정론적 저장 상태를 매 연합 deep copy하고 이벤트 큐를 비워 두는 t=0에서 재시작한다. 아래는 실제 공장 단가·법규·재생 엔진을 호출하지 않는 독립 소형 모형이다. 합법 운행 가능 시간 안에 있다고 가정한 고정 배송이며 법규 검사기 실행 **not found**; 전체 실제 장부/OTIF 계산 역시 미구현. 실제 제품에서는 이를 우회하지 않고 기존 장부와 모든 제약을 실행해야 한다.

### 6.1 사례 I — 독립 공급 지연 A와 B, 추격 생산으로 영구 손실이 아닌 경우

저장 상태: P 수요 4대, A/B 재고 0, 공급처 A/B 각각 4개, 각각 전용 차량 한 대(용량 4), 두 부품 각 1개가 BOM. 고장 A와 B는 해당 입고가 정상 1틱에서 4틱으로 지연되는 독립 사건이다. 정상화 요청을 수용하면 전용 차량과 물량은 그대로이며 지연만 없앤다. 별도 공유차량 없음. 생산율 1대/틱. 먼저 H=4틱 종료를 고정한다.

| 연합 | A/B 도착 틱 | P 완료 대수 | P 결품 정지 틱 | v[대] |
|---|---|---:|---:|---:|
| ∅ | 4/4 | 1 | 3 | 0 |
| A | 1/4 | 1 | 3 | 0 |
| B | 4/1 | 1 | 3 | 0 |
| AB | 1/1 | 4 | 0 | 3 |

φA=φB=3/2, δ=3. 둘 다 복구할 때만 회복된다. 단일 순서 A→B 한계기여 (0,3), B→A 한계기여 (3,0)는 예상대로 다르다. 최종 평균은 순서 무관해야 한다.

명시적 대안 실험 H=7틱(동일 수요, 같은 물류 조건, 평가 종료만 변경): 네 연합 모두 4대를 완성하므로 v 모두 0, φ 모두 0. 결품 정지 틱은 ∅/A/B 3, AB 0 그대로다. **실제 생산량 손실이 3대라는 명제는 H=4에서만 성립하고, 영구 폐기량으로 해석하면 틀린다.** H 변경 결과를 기존 판단에 소급 적용하지 않는다. 기존 시간창 및 납기 비용은 계속 별도로 평가해야 한다. 수치 출처: §6.4 실행 코드 및 출력. 개입 및 시간 한정 해석의 근거: https://doi.org/10.1057/jos.2012.20 .

### 6.2 사례 II — A 결품 + 상류 배송 밀어내기 D, 표적 회복이 전역 손실을 가림

저장 상태: P 조립 수요 2대(A/B 각 1개), Q 조립 수요 4대(C 1개). 초기 조립 재고 0. 공급처 A 2개, C 4개, 원자재 R 2개, 완성 부품 B 0. 전용 A 차량 용량 2. 공유차량 한 대 용량 4(단위 화물 크기가 같다는 fixture 가정), 0틱 출발→1틱 도착→2틱 복귀 및 다음 출발→3틱 도착. R 수령 후 상류 U에서 1틱 가공(1 R→1 B, 동시 2개 처리), 고정 전용 로컬 차량 용량 2가 다음 1틱에 P로 B를 이동한다. 가공/로컬 운송에는 Q의 차량을 사용하지 않는다. A의 지연은 정상 도착 틱 3을 5로 미룬다. D 주입은 공유차량의 우선순위를 R 먼저에서 C 먼저로 바꾼다. D 정상화는 순서를 R→C로 되돌리고 C 배송을 2틱 늦춘다. 두 배차 모두 같은 차량, 물량, 트립 수를 사용한다. P/Q 동일 외부 수요 및 생산율 1대/틱.

H=4 결과:

| 연합 | 공유 배송 순서 | A 도착 | B 도착 | P 완료 | Q 완료 | P+Q | v_P | v_net |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| ∅ | C→R | 5 | 5 | 0 | 4 | 4 | 0 | 0 |
| A | C→R | 3 | 5 | 0 | 4 | 4 | 0 | 0 |
| D | R→C | 5 | 3 | 0 | 2 | 2 | 0 | -2 |
| AD | R→C | 3 | 3 | 2 | 2 | 4 | 2 | 0 |

P만 보면 φA=1, φD=1, δ=2. Q만 보면 φA=0, φD=-2, δ=0. 전역 순효과 φA=1, φD=-1, δ=2, Σφ=0. P에 대한 두 메커니즘은 모두 주입 정답이고 둘 다 제거해야 P 생산이 회복된다. 그러나 전체 완료 대수 개선은 0이다. D는 전역 기준에서 음수이지만 P에 대한 실제 주입 원인이다. 이 값으로 '고장이 이롭다'고 단정할 수 없다. 정책으로 D를 단독 선택하면 실제로 전체 생산량을 줄인다. 합계 보존 및 P/Q 기여의 가법성은 정확히 성립한다.

H=7 대안에서는 모든 연합 P=2,Q=4, 전역 v=0, 모든 φ=0. P 결품 정지 틱은 ∅/A/D=4, AD=2. 이 예시에서 정지 비용, 지각 비용, 유휴 트럭 시간, 기존 OTIF의 총계는 직접 검증하지 않았다. 기존 판정 계약으로 AD가 유리한지 여부는 **not found**. 수치 출처: §6.4의 실행 코드. 원리는 모델 검증과 개입 조건 https://doi.org/10.1057/jos.2012.20 ; https://doi.org/10.1515/jci-2012-0002 .

### 6.3 실패 주입을 추가하면 검출해야 할 오류

| 변조 | 잘못된 처리 | 기대되는 반증 |
|---|---|---|
| D 복구 시 C 배송도 1틱 유지 | 같은 공유차량의 동시 출발 또는 물량 복제 | 자원/물질 제약으로 연합 폐기. 이때 계산된 양수 φ는 증거 아님 |
| D와 파생된 B 지연을 독립 원인으로 넣음 | B를 별도 마법 입고로 정상화 | 주입 ID 및 선행 경로 검사, 대체 게임임을 명시 |
| S={D} 재생 후 같은 상태에서 A 추가 | 최초 저장상태로 복원하지 않음 | AB를 직접 재생한 결과와 비교하여 상태 오염 검출 |
| A/B 가용 여부만으로 사전 후보 필터 | 단독 효과 0 제거 | 사례 I/II의 정답 원인 recall 하락 |
| 음수 φ 제거 후 정규화 | 전역 v=0인데 A에 1대 귀속 | 원본 부호·절대량 보존 위반 또는 분모 0 오류 |
| H=4만 고르고 H=7 결과를 숨김 | 선택한 시간창의 차이를 영구 생산 손실로 해석 | 사전 고정 H 및 분리된 horizon 민감도 결과 공개 |
| 무관 플레이어 E, 동일 A의 복제 ID | E에 양의 귀속, 복제 ID로 순위 변화 | 더미 성질·의미 중복 확인 및 그룹화 전후 차이 표시 |

표는 설계한 오류 주입 계획이다. 실제 TAKT 변조 실험 수행 여부: **not found**. 사례 I/II에서는 정확 연합과 기본 수량/역순 검사를 실행했지만 자동 원인 검색을 실행한 것은 아니다.

### 6.4 실행한 작은 exact oracle (Python 표준 라이브러리)

아래 독립 코드가 위의 정수 결과를 생성했다. 큐는 이동/대기 중 물량, R은 상류 원자재, wip은 가공 중 물량이다. R 소비와 B 변환 생산을 별도 반영해 각 틱에 수량 검사를 수행한다. 고정 차량 경로는 코드로 구성했지만 전체 법규 및 차량 자원 검사 모듈을 구현한 것은 아니다. P 결품 정지만 계수하며 전체 실제 장부 검증을 대신하지 않는다.

~~~python
from copy import deepcopy
from fractions import Fraction
from itertools import permutations

def save(case):
    return dict(case=case, t=0, stock=dict(A=0,B=0,C=0,R=0),
                src=dict(A=4 if case==1 else 2,
                         B=4 if case==1 else 0,
                         C=0 if case==1 else 4,
                         R=0 if case==1 else 2),
                output=dict(P=0,Q=0),
                demand=dict(P=4 if case==1 else 2,Q=0 if case==1 else 4),
                queue=[])

def replay(saved, S, H):
    x=deepcopy(saved)
    I=x['stock']; Z=x['src']; Y=x['output']; D=x['demand']; Q=x['queue']
    def dispatch(k,n,depart,arrival,truck):
        assert Z[k]>=n
        Z[k]-=n; Q.append((arrival,k,n,depart,truck))
    if x['case']==1:
        dispatch('A',4,0,1 if 'A' in S else 4,'a')
        dispatch('B',4,0,1 if 'B' in S else 4,'b')
    else:
        dispatch('A',2,0,3 if 'A' in S else 5,'a')
        first,second=('R','C') if 'D' in S else ('C','R')
        dispatch(first,Z[first],0,1,'shared')
    idle=0; wip=0; used={k:0 for k in I}
    initial={k:Z[k]+sum(n for _,kk,n,_,_ in Q if kk==k) for k in I}
    for t in range(1,H+1):
        for e in Q[:]:
            a,k,n,_,_=e
            if a==t:
                I[k]+=n; Q.remove(e)
        if x['case']==2:
            if t==2: dispatch(second,Z[second],2,3,'shared')
            if wip:
                Q.append((t+1,'B',wip,t,'local')); wip=0
            if I['R']:
                wip=I['R']; I['R']=0; used['R']+=wip
        if Y['P']<D['P']:
            if I['A'] and I['B']:
                I['A']-=1; I['B']-=1; used['A']+=1; used['B']+=1
                Y['P']+=1
            else: idle+=1
        if Y['Q']<D['Q'] and I['C']:
            I['C']-=1; used['C']+=1; Y['Q']+=1
        for k in I:
            produced=used['R']-wip if k=='B' else 0
            assert initial[k]+produced==Z[k]+I[k]+used[k]+sum(
                n for _,kk,n,_,_ in Q if kk==k)
    return Y['P'],Y['Q'],idle

def oracle(saved, names, H):
    a,b=names
    coal=[frozenset(),frozenset([a]),frozenset([b]),frozenset(names)]
    result={s:replay(saved,s,H) for s in coal}
    assert result=={s:replay(saved,s,H) for s in reversed(coal)}
    for k in [0,1,'net']:
        v={s:(sum(y[:2]) if k=='net' else y[k]) for s,y in result.items()}
        v={s:y-v[coal[0]] for s,y in v.items()}
        phi={i:Fraction(0) for i in names}
        for p in permutations(names):
            s=frozenset()
            for i in p:
                q=s|{i}; phi[i]+=Fraction(v[q]-v[s],2); s=q
        assert sum(phi.values())==v[coal[-1]]
        print(k,list(v.values()),list(phi.values()),
              v[coal[-1]]-v[coal[1]]-v[coal[2]])
    print('rows',list(result.values()))

for c,n in [(1,('A','B')),(2,('A','D'))]:
    for H in (4,7):
        print(c,H); oracle(save(c),n,H)
~~~

실행 출력 요약(열 순서 ∅, A, 둘째 원인, 모두; φ는 A, 둘째 원인 순):

| 사례 / H | 결과 | v | φ | δ |
|---|---|---|---|---:|
| I / 4 | P 및 전역 | [0,0,0,3] | [3/2,3/2] | 3 |
| I / 7 | P 및 전역 | [0,0,0,0] | [0,0] | 0 |
| II / 4 | P | [0,0,0,2] | [1,1] | 2 |
| II / 4 | Q | [0,0,-2,-2] | [0,-2] | 0 |
| II / 4 | 전역 | [0,0,-2,0] | [1,-1] | 2 |
| II / 7 | P, Q, 전역 각각 | [0,0,0,0] | [0,0] | 0 |

수량 잔고·역순 동일 결과·합계 assert는 모두 통과했다. H=7은 별도 대안, 원본 H=4의 결과를 수정하지 않는다. 직접 실행 근거는 위 코드 및 결과이며 외부 논문에서 측정된 수치가 아니다.

## 7. 실험 평가에서의 거짓 양성: 독립 단위, 과표집, 선택 편향

### 7.1 동일 baseline 재사용을 독립 반복으로 셀 때

Hurlbert, Stuart H. (1984), Pseudoreplication and the Design of Ecological Field Experiments, Ecological Monographs 54(2):187–211, https://doi.org/10.2307/1942661 . 독립 반복이 아닌 관측들을 처치 반복처럼 사용하면 부적절한 오차항이 생긴다는 문제를 체계화했다. 자동차 DES의 효과 수치와 동일한 연구는 아니지만 독립 단위의 논리가 그대로 중요하다. Nelson, Barry L. & Matejcik, Frank J. (1995), Using Common Random Numbers for Indifference-Zone Selection and Multiple Comparisons in Simulation, Management Science 41(12):1935–1945, https://doi.org/10.1287/mnsc.41.12.1935 는 공동난수를 사용한 시뮬레이션 선택·다중 비교 절차를 연구했고 특정 의존구조 가정에서 정확한 방법이 그 외에는 다소 liberal할 수 있음을 명시한다.

D_ar=Y_ar-B_r, D_br=Y_br-B_r [대/판]. r은 독립 외생 테이프 묶음, a,b는 두 정책, B는 공통 기준. 공분산:

$$
\operatorname{Cov}(D_a,D_b)=\operatorname{Cov}(Y_a,Y_b)
-\operatorname{Cov}(Y_a,B)-\operatorname{Cov}(Y_b,B)+\operatorname{Var}(B).
$$

단위 [대²/판²]. 가령 Y_a,Y_b,B가 서로 독립이고 분산이 모두 σ²라는 가상 사례에서는 Var(D_a)=Var(D_b)=2σ², Cov(D_a,D_b)=σ². 두 효과의 평균 분산은 (2σ²+2σ²+2σ²)/4=1.5σ². 독립 효과로 오인하면 σ²라고 추정하여 실제보다 작다. 반대의 공분산 구조에서는 과대추정도 가능하다. 이는 직접 유도이며 가상 숫자다. 각 반복에서 동일 기준과 정책들의 벡터를 함께 재표집한다. 동일 판에서 발생한 수천 틱, 여러 fault와 연합은 독립 n이 아니다. 외생 테이프 독립성 검증이 되지 않으면 seed 문자열 수만으로 n을 정하지 않는다.

CRN 차이 분산 Var(Y1-Y0)=Var(Y1)+Var(Y0)-2Cov(Y1,Y0). 공분산 음수라면 오히려 독립 실행보다 분산이 클 수 있다. 난수 소비 순서가 분기마다 달라지는 모형에서는 단순 동일 seed만으로 동일 개별 외생 사건을 보장하지 않는다. 동일 사건의 주소/난수 스트림을 별도 고정해 replay 한다. 출처: Glasserman & Yao (1992), Management Science 38(6):884–908, https://doi.org/10.1287/mnsc.38.6.884 .

### 7.2 희귀 원인 과표집 때문에 전체 결론 부호가 뒤집힌다

본 보고서의 가상 수치: 일반 상태의 평균 순효과 -1대, 희귀 동시 결품 상태 +9대. 실험이 두 층을 50:50으로 평가하면 평균 +4대. 배치에서 희귀 상태의 비중 p=0.05라면 평균 -0.5대. 전환점은 μ(p)=(-1)(1-p)+9p=10p-1이므로 p=0.1이다. 배치 비중이 10% 미만이면 개선 결론이 반대로 바뀐다. 실제 p는 **not found**. 이런 상황에서 균형 벤치마크에서의 개선을 배치 평균으로 보고하지 않는다. 층화 표집 원리: https://online.stat.psu.edu/stat506/Lesson06 .

층 h는 판/장애 종류·심도/수요·차량부하, w_h는 배치 비중, n_h는 독립 시드 수, D_hr은 짝 효과[대/판]. \bar D_h=Σ_r D_hr/n_h, s_h²=Σ_r(D_hr-\bar D_h)²/(n_h-1). 알려진 고정 가중치와 독립 층의 경우 \hat μ=Σ_h w_h\bar D_h, Varhat(\hat μ)=Σ_h w_h²s_h²/n_h. 층 간 시드를 재사용했다면 공분산 항을 더하거나 공통 묶음 부트스트랩을 한다. n_h<2이면 층 분산 not found/NA. 실제 배치 빈도가 불명일 때는 가능한 w 범위별 부호 및 층별 결과만 보고한다. 각 시드의 여러 연합과 원인 기여는 하나의 벡터다. 근거: 위 층화 표집 URL 및 https://doi.org/10.2307/1942661 ; https://doi.org/10.1287/mnsc.41.12.1935 .

### 7.3 같은 실험에서 원인 선택·개입 선택·평가를 모두 하면

Cawley, Gavin C. & Talbot, Nicola L. C. (2010), On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation, JMLR 11:2079–2107, https://www.jmlr.org/beta/papers/v11/cawley10a.html . 유한 표본으로 모형 선택 기준을 최적화할 때 기준 자체에 과적합하여 이후 성능 평가가 편향될 수 있음을 보인다. 적용 제안: 탐색 시드에서 원인 그룹, 시간창, 스케줄러, 근사 샘플 수를 고르고, 별도의 독립 봉인 시드에서 평가한다. 실험 종료·추가 여부 및 핵심 결과량을 사전 등록한다. 같은 기준판을 보고 후보를 버리고 가장 유리한 조합만 골랐다면 신뢰구간을 단일 사전 지정 비교의 것처럼 쓰지 않는다.

단순 수학 예: 모든 후보 실제 효과가 0이고 독립인 추정 오차가 비퇴화·평균 0인 대칭분포이면 K>1에서 E[max_k \hat μ_k]>0. 따라서 최대 개선 추정치를 선택하면 순수 잡음에서도 양의 개선이 생긴다. K개 테스트가 독립이며 각 제1종 오류 α이면 적어도 하나의 거짓 양성 확률은 1-(1-α)^K; 공동 기준이면 일반적으로 독립 가정이 깨져 이 수치를 그대로 사용할 수 없다. 단일 또는 동시 CI인지 명시한다. 근거는 직접 확률 유도 및 https://doi.org/10.1287/mnsc.41.12.1935 ; https://www.jmlr.org/beta/papers/v11/cawley10a.html .

### 7.4 불확실성은 네 층으로 분리한다

| 불확실성 | 표본 및 측정 | 해결하지 못하는 것 |
|---|---|---|
| 연합 근사 | 같은 시드/게임 내 순열 추정의 MC 오차, exact 대비 최대/평균 절대 오차[대] | 틀린 그래프, 누락 원인 |
| 시드/시나리오 | 독립 seed cluster의 paired effect, 층별 n, 평균 및 공동 CI | 불명 배치 비중 |
| 정의/구조 | 동일 사실을 설명하는 대체 그래프·정상화·플레이어 그룹·고정 시간창별 결과 범위 | 표준오차를 줄이는 것만으로 해소 불가 |
| 외적 타당성 | 실제 운영에서 독립 개입/검증, 물질수지 및 이벤트 비교 | 시뮬레이터의 결정론적 재현이 실제 세계 정확도를 보장하지 않음 |

근거 https://doi.org/10.1057/jos.2012.20 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC4107929/ ; https://doi.org/10.1287/mnsc.38.6.884 . 실제 표본수 산정에 필요한 pilot 분산 및 배치 가중치: **not found**. 임의로 보편적 n 또는 목표 적중률을 제시하지 않는다.

## 8. 우리 엔진에 대한 엄격한 기각 계약

연구 질문의 답을 '예'로 판정하기 전에 다음을 순서대로 확인한다. 기준은 제안이며 기존 비용·OTIF·법규·막힌 작지 판정 계약을 대체하지 않는다.

| 게이트 | 검정과 분모 | 기각 기준 |
|---|---|---|
| G0 입력·baseline | 같은 seed/초기 상태/수요/ledger/rule/버전 해시, 원본 이벤트와 재생 비교 | 원본 사실 재생이 불일치하면 이후 귀속 전부 보류 |
| G1 원인 후보 | 주입 집합 G와 맹검 예측 Ghat; recall=|G∩Ghat|/|G|, precision=|G∩Ghat|/|Ghat|, exact match=1[G=Ghat]; 0분모 NA | 사례 I A,B 또는 II A,D의 주입 원인을 놓치거나 파생 결품만 보고; 원인이 없는 음성 대조에서 잘못 경보. 단, 0/음수 순기여와 원인 참여는 별도 판정 |
| G2 실행가능성 | 각 연합에 대해 수량 잔고·원자재·운송·도크·법규·작지 검증 | 물리 불가능 연합을 숫자로 채움, 외부 수요/장부 변경, 다른 공장 배송 삭제. 이 상태에서 표준 게임 전체 결과 무효 |
| G3 일관성 | 동일 S의 독립 복원과 순서/ID shuffle; event hash/결과량 | 동일 S가 호출 순서에 따라 달라짐. 개별 순열 한계효과가 서로 다른 것은 실패 아님 |
| G4 보존 | |Σφ_i-v(N)| [대], 별도 수량 보존; 상호작용 이중합산 확인 | exact 정수/Fraction oracle에서 0 아님. 생산 회복량과 원래 ledger 비용을 섞음 |
| G5 상호작용·반대 사례 | 표적과 전역 Y, δ, 0 및 음수 기여, 최소 복구 집합 | I의 단독 효과를 양수라 하거나 II의 전체 순회복을 +2대로 보고, H=7의 0을 놓침 |
| G6 식별 감도 | 공통원인 누락, 파생변수 포함, A 복제, 관측 정보 제거/추가, 정상화 버전 변경 | 값이 바뀌는데 이유/대체 게임을 공개하지 않음; 관측 동치 그래프를 참이라고 확정 |
| G7 근사 계산 | exact 대비 원인별 오차·부호·순위/상호작용, 계산 시간[초] | aggregate conservation만 제시하거나 공동작용 후보를 사전 제거 |
| G8 통계 | 독립 시드 묶음 n, 배치 층 w, paired CI, 공통 기준 ID | 틱/연합을 n으로 사용, 희귀 과표집 단순 평균을 deployment 효과라 선언, 불명 비중·선택 편향 은폐 |
| G9 실제 운영 | 원래 전체 비용·정시율·법규·막힌 작지 판정 계약 및 외부 대조 자료 | 사후 정답을 온라인 정책에 넣음, 회복량만으로 기존 정책보다 좋다고 선언 |

G1의 'true injected mechanism' 검증은 정확 연합이 아니라 **후보 추출** 단계에 가려진 정답을 제공하여 분리 평가한다. 점수 0이라고 목록에서 버리지 않는다. 관측 이력에서 본질적으로 구별할 수 없는 두 구조라면 불확실/식별 불가로 답하는 것이 맞다. 인과 탐색기가 무조건 단일 root를 반환하면 그 요구 자체가 실패 원인이다. G0–G9는 본 보고서의 테스트 계약이며 보편적 공인 합격 기준은 **not found**. 참고: https://proceedings.mlr.press/v236/gobler24a.html ; https://www.pywhy.org/dowhy/main/user_guide/modeling_gcm/model_evaluation.html ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10786278/ .

지식 베이스에는 game_id, source checkpoint 및 exogenous_tape_id, population_id, weights_source, seed_cluster_id, common_baseline_id, candidate_selection_split, graph_and_player_version, intervention_version, feasibility_reason, original ledger/rule/demand hashes, raw coalition values 및 P/Q별 벡터, exact/MC flags, CI 종류, 대체 horizon 결과, ground_truth_hidden, residual, failure_reason, evidence_scope 필드를 보존한다. 실험의 사실·추론·가설·기각 상태를 분리한다. 이 스키마는 연구자 설계이며 외부 표준 schema **not found**.

## 9. 결론과 미확인 사항

표준 Shapley의 합계 보존은 필요한 조건이지 충분한 조건이 아니다. 실제 인과 기여로 승인할 수 있는 조건은 (i) 실제로 실행 가능한 모든 연합의 독립 재생, (ii) 정보 및 외생 사건 정합, (iii) 전역 결과와 시간창·기준의 명시, (iv) 모형 안의 원인 후보 맹검 검증, (v) 독립 표본·배치 모집단·외부 현실 적합성의 별도 평가다. 이 조건을 충족하지 않을 때는 **전체 귀속 수치 제시를 보류하거나 모형 조건부 설명으로 제한**해야 한다.

이번 연구에서 직접 검증한 것은 두 소형 사례의 결정론적 연합 재생·수량 보존·순서 불변성·합계이며, 서로 다른 시간창의 결론 차이와 전역 상쇄가 확인되었다. 하지 않은 일: TAKT 실제 소스/저장상태·법규 검사기·비용 장부 검증, DoWhy 설치/실행, 실제 제조 자료 다운로드·재실험, 독립 현장 재현. 일부 PDF 스크린샷은 캐시 오류로 실패하여 텍스트를 사용했고, Kumar 논문은 출판사 검색 초록과 저자 공개 초록을 확인했으나 해당 본문 URL 열기는 실패했다. 수치가 없는 문헌에서 추정치로 채우지 않았다. 실제 자동차 인바운드 직접 실패 및 성공 실험, 외부 대조 데이터, 배치 비중, 실제 runtime·CI·정답 원인 적중률은 **not found**. 임의로 선택한 두 fixture의 수요·시간창·정상화·자원 배치와 정확 검사 기준은 검증 목적의 설계이며 엔진/장부 변경 제안이 아니다.

## 10. 이 시각이 우리 경우에 바꾸는 것 → 근거 URL

| 변경 권고 | 출처 URL |
|---|---|
| 총계 보존 합격을 인과 합격으로 승격 금지; 연합 원자료와 최소 복구 집합 보존 | https://proceedings.mlr.press/v119/sundararajan20b.html ; https://proceedings.mlr.press/v119/kumar20e.html ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10786278/ |
| 주입 원인과 파생 결품/중복 ID를 구별; 0·음수라도 실제 원인 후보를 보관 | https://doi.org/10.1109/TAI.2022.3195686 ; https://ijcai.org/proceedings/2003/21 ; 본 보고서 §6 |
| 존재하지 않는 연합은 NA/기각, 정상화 버전 및 자원 제약을 명시 | https://pmc.ncbi.nlm.nih.gov/articles/PMC4107929/ ; https://doi.org/10.1515/jci-2012-0002 ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| 분포 변화, 개별 반사실, 관측 상관, 물리 수량 추적 분리 | https://escholarship.org/uc/item/44s6x4c7 ; https://proceedings.mlr.press/v162/budhathoki22a.html ; https://www.pywhy.org/dowhy/v0.12/user_guide/causal_tasks/what_if/counterfactuals.html |
| 그래프를 로그 학습만으로 신뢰하지 않고 빈 그래프/무작위 및 공통원인 대조 | https://proceedings.mlr.press/v236/gobler24a/gobler24a.pdf ; https://github.com/boschresearch/causalAssembly ; https://www.pywhy.org/dowhy/main/user_guide/modeling_gcm/model_evaluation.html |
| 표적 공장과 전역 순효과, 종료시각을 별도 표시; 원래 장부 및 법규 유지 | 본 보고서 §6 실행 결과; https://doi.org/10.1057/jos.2012.20 ; https://doi.org/10.1515/jci-2012-0002 |
| paired seed cluster, 공통 기준 공분산·배치 가중 및 탐색/검증 분리 | https://doi.org/10.2307/1942661 ; https://doi.org/10.1287/mnsc.41.12.1935 ; https://online.stat.psu.edu/stat506/Lesson06 ; https://www.jmlr.org/beta/papers/v11/cawley10a.html |
| DoWhy와 공개 benchmark는 반증 도구로, 독립 현장 검증 전에는 조건부 연구 결과로 유지 | https://github.com/py-why/dowhy ; https://github.com/boschresearch/causalAssembly ; https://github.com/microsoft/OpenRCA ; https://doi.org/10.1057/jos.2012.20 ; 실제 자동차 직접 반사실 benchmark not found |
