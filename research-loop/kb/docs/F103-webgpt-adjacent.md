---
id: F103-webgpt-adjacent
question_id: F103
domain: factory-sim
source: webgpt-adjacent
title: 피시본 가지에서 서로 바꿔 쓸 수 있는 레버의 검증
origin: research-loop/context/files/01-FACTORY-SIM-BRIEF.md — 군집 내부 레버 대체 가능 가정
---
# F103 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F103 보완 연구보고서 — 원인 가지의 유사성과 조치의 대체성: 제어·운영연구·인과 추상화·약물 및 유전자 개입의 교훈

- 조사일: 2026-11-29
- 대상: TAKT 반도체 공장 시뮬레이터 / AMS
- 관점: 이웃 분야의 문제 해결 방법과 2021~2026년의 진전, 우리 사례로 옮길 수 있는 요소와 옮길 수 없는 요소.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F103/webgpt.md (master, 읽은 blob b5f1a1750d78773975c0b86b7db342aeda04d011). 해당 보고서의 전 절 제목과 참고 URL을 확인했다. 피시본 정의, PCA, 일반 TOST, 4수조 계산, Causal Chamber, Tennessee Eastman 자료와 기본 실험 계약은 이미 다루므로 여기서는 신규 근거를 중심으로 확장한다. 필요한 비교 정의만 짧게 재사용한다.
- 조사 방법: Deep Research 없이 일반 채팅에서 검색. 검색 키워드: actuator allocation, state-specific action masks, causal abstraction consistency, fixed-budget ranking selection, Bayesian optimization common random numbers, perturbation response similarity, cross-cell line perturbation, paired multivariate equivalence, bioequivalence guidelines, BOPTEST, Grid2Op. 출판사 본문, 기관 문서, 저자 제공 코드·데이터 문서 및 논문 초록을 구분해 읽었다. 체계적 문헌고찰이나 실공장 실험은 아니다.
- 표기: **확립** = 명시된 수학적 조건에서 성립하거나 권위 있는 문서가 정한 정의·규칙, **경험 근거** = 특정 연구 조건의 측정/벤치마크, **관행** = 채택 가능한 방법이지만 성능 보장은 아님, **제안** = 이 보고서에서 AMS에 맞춰 설계한 방법, **not found** = 조사 범위 내 확인하지 못한 직접 근거. 외부 분야의 실험 규모, 효과량, 허용오차는 AMS의 실측 수치가 아니다.

## 0. 결론: 피시본 가지를 '목표 달성 가능한 조치 집합'으로 다시 검사하라

이웃 분야에서 가장 직접적으로 대응하는 개념은 항공기의 **control allocation(구동기 제어 할당)**, 강화학습의 **state-specific action equivalence(상태별 행동 동등성)**, 인과 모델의 **interventional abstraction(개입을 보존하는 추상화)**, 생물학의 **perturbation response similarity(개입 응답 유사성)**, 제약하 **policy learning(정책 학습)**이다.

공통적인 핵심은 조작의 이름이나 관측 신호가 아니라, 명시된 상태에서 달성할 목표·실제 결과·실행 제한을 기준으로 조작을 비교한다는 점이다. 단, 각 분야의 정확한 정의와 동등성 수준은 서로 다르다. 직접 출처: Blaha, Smeur & Remes (2023), Actuators, https://doi.org/10.3390/act12070282 ; Wang et al. (2024), Algorithms, https://doi.org/10.3390/a17020060 ; Zennaro, Turrini & Damoulas (2023), IJCAI, https://www.ijcai.org/proceedings/2023/638 ; Peidli et al. (2024), Nature Methods, https://www.nature.com/articles/s41592-023-02144-y ; Athey & Wager (2021), Econometrica, https://doi.org/10.3982/ECTA15732 .

**판정 제안:** 피시본은 그대로 원인 가설을 조직하는 구조로 유지한다. 그러나 레버 대체는 진단 가지의 속성이 아니라, 의사결정 시점의 상태·조치량·가용성·비용·응답·다음 결정에 미치는 영향을 조건으로 한 검증 관계로 옮긴다. 이를 승인하기 전 다음 질문에 답해야 한다.

1. 두 조치가 현재 상황에서 모두 가능한가?
2. 동일한 외생 조건에서 목표 효과, 비용 및 제약이 허용 범위 안인가?
3. 평균적으로 동등할 뿐 아니라, 한 조치로 해결되는 사례를 다른 조치로 바꿔 실패시키는 비율이 작다는 근거가 있는가?
4. 다음 단계의 재고·정비·품질·제어 상태가 달라져 이후 정책을 훼손하지 않는가?
5. 그 관계를 이용할 때 실제 120초 예산 내 해결률과 의사결정 가치가 향상되는가?

세 번째 질문은 이번 보고서의 특히 중요한 추가 사항이다. 개별 사례의 대응 관계를 버리면, 서로 다른 조치의 평균과 주변분포가 유사해도 실제 대체가 위험할 수 있다. 6절에서 이 사실을 짝지은 재현 계산으로 보여준다. 상태별 보상·전이의 동등성에 관한 근거: Wang et al. (2024) https://www.mdpi.com/1999-4893/17/2/60 ; 다변량 짝 비교의 최근 근거: Hu & Chinchilli (2026) https://doi.org/10.1080/10543406.2026.2663455 .

피시본 가지로 묶인 AMS 레버가 실제 상호 대체 가능함을 직접 입증한 반도체 실공장 연구, 범용 동등성 허용폭, 허용 가능한 잘못된 대체 비율, F103 적용 후 실제 해결률 개선: **not found**. 따라서 연구 실험은 채택하되, 확인되지 않은 가지 단위 축약은 배포하지 않는다.

## 1. (a) 결정량 및 관측 단위: 원인 발견이 아닌 조치 선택의 문제로 정식화

프로젝트 내부 브리프 01-FACTORY-SIM-BRIEF.md(2026-11-28, 내부 잠정 수치, 공개 원시 로그 URL: not found)에 따르면 62개 고정 시점과 81개 채점 이벤트가 있으며 검출 59/65, 설비 정답 14/71(복수 허용 42/71), 원인 정답 8/71, 레버 연결 7/71, 실제 해결 0/81이다. 최고 순위 설비 정답은 별도 집계 16/92, 진짜 고장 설비 직접 정비는 5/5 물리 해소다. 표적 실험에서는 소모품 5건 중 4건이 이미 정비 승인 상태였다. 79초/후보, 120초 제한도 내부 측정이다. 분모가 다른 단계의 비율을 곱하거나 단일 사건의 인과 결과처럼 해석하지 않는다. 물리 해소와 경제 조항의 동시 통과를 요구하는 기존 판정 계약을 변경하지 않는다.

### 1.1 조치와 정보

**제안**: 하나의 의사결정은 다음 요소를 가진다.

$$i=(e,s,t_0,r,I_{t_0},S_{t_0},H,\pi_0).$$

- e: 사건/스냅샷 블록 ID, s: 독립 난수 시드 또는 외생 시나리오 ID.
- t0: 의사결정 시점(물리 초), r: 결정 당시 식별된 운전 상태(off, idle, full power, ramp-up 등).
- I: 결정 시점까지 관측된 센서·분석·정비 예약·권한·가용 자원·조치 목록. 추천기는 이 정보만 사용.
- S: 평가기 내부의 완전 상태, 추천기에는 노출 금지. 고장 주입기의 참값, 실제 고장 설비, 잠재 소모품 수명, 사건의 미래 종료 시각은 평가 전용.
- H: 동일 평가 지평(초), π0: 후속 정책과 현행 자동제어 버전. 공장 틱 길이와 H의 현행 실제 값: not found.
- a: 대상·구동/정비/설정 동작·변경량(물리 단위)·시작·지속시간·가용 전제 조건을 포함한 조치 버전. 0은 이미 예약된 조치와 현행 제어를 유지하는 비교 팔이다.

조치의 실행 가능 집합을 $A(I_{t_0})$로 둔다. 상태별 행동 마스크와 실제 보상/전이의 정의는 Wang et al. (2024), Algorithms 17(2):60, https://www.mdpi.com/1999-4893/17/2/60 에서 확인된다. 제약과 의사결정 규칙의 정보 제한을 명시하는 정책 최적화 근거는 Athey & Wager (2021), Econometrica 89:133–161, https://doi.org/10.3982/ECTA15732 이다. 위 i의 상세 필드는 AMS를 위한 제안이다.

### 1.2 응답을 세 층으로 분리

| 층 | 관측 단위 | 정의 및 단위 | 결정 시점의 가용성 |
|---|---|---|---|
| 진단 유사성 | 센서/원인 가설, 과거 관측창 | 기존 AMS 상관·군집 거리(보통 무차원; 현행 구현 정확한 공식 not found) | 가능 |
| 단일 조치 효과 | 같은 사건·시드·시작 상태의 0/a/b 실행 | 손실 감소(해당 물리 단위), 시간(초), 비용(장부 단위), 양품(개 또는 로트), 실제 해소(0/1) | 미래 실행 결과이므로 불가 |
| 이후 결정 영향 | 같은 짝의 평가 지평 이후 상태 | 정비/예약/재고/대기열/품질 제약 등의 벡터 또는 분포 | 평가기에만 가용, 추천 시에는 추정치만 |

위 구분은 제안이며, 전이와 보상을 각각 요구하는 행동 동등성 및 여러 입력을 목표 제어량으로 연결하는 제어 할당과 연결된다. https://doi.org/10.3390/a17020060 ; https://doi.org/10.3390/act12070282 .

각 지표 k의 결과를 $Y^a_{i,k}$라 하고 이익 방향으로 정렬한 변환을 $g_k$로 둔다.

$$R^a_{i,k}=g_k(Y^a_{i,k})-g_k(Y^0_{i,k}),\qquad D^{ab}_{i,k}=R^a_{i,k}-R^b_{i,k}.$$

R은 유지 대비 이익, D는 a 대신 b로 대체했을 때 잃는 이익이다. 예컨대 손실 L이 작을수록 좋으면 $g(L)=-L$, $D=L^b-L^a$이다. D가 양수면 b가 더 나쁘다. 확률은 비율 또는 %p로 명시한다. 고장 해소 여부 C 및 경제 계약 E는 각각 0/1로 기록하고, 최종 해결 $Z=C\land E\land$ 필수 제약 통과로 정의한다(내부 기존 계약의 의미 유지).

독립적인 관측 단위는 외생 시나리오/독립 사건 블록이다. 한 이벤트에 100개 센서 또는 1000개 틱이 있어도 독립 반복 수를 늘린 것으로 처리하지 않는다. 동일 이벤트 안에 여러 시드와 후보가 있으면 계층 및 블록 ID를 보존한다. 사후 정책 평가의 paired rollout은 동일 외생 이벤트열을 연결하는 것이 중요하고, 무작위 시드 번호만 같은지보다 실제 외생 요인의 공유 여부를 계측한다. 관련 최근 연구: Pearce, Poloczek & Branke (2022), Operations Research 70:3457–3472, https://doi.org/10.1287/opre.2021.2208 .

### 1.3 세 가지 서로 다른 '같음'

**제안**: 다음은 별도의 판정을 가져야 한다.

- 평균 반응 동등성: $|\mathbb E[D^{ab}_{i,k}\mid r,I\in B]|<\delta_{r,k}$.
- 사건 단위 대체 안전성: $p_{a\rightarrow b}(B)=P(M_{a\rightarrow b}=1\mid I\in B,a,b\in A(I))\le \epsilon_B$. M은 a가 해결하고 b가 실패하거나, 허용 손실을 초과하거나, b가 금지 조건을 일으키는 경우로 사전에 정의하는 위험 지시자.
- 정책 동등성 또는 개선: $\pi_{\rm compressed}$와 현행 $\pi_{\rm current}$를 실제 결정 제약 아래 비교. 평균 동등성은 개별 사건의 대체 안전성이나 전체 정책의 효과를 자동 보장하지 않는다(6절 구성 반례).

$\delta$는 지표별 물리 단위, $\epsilon$은 사건 확률(0~1)이다. 조건 B는 당시 관측 가능한 특성으로 정한 상태 범위이며 표본에 없는 숨은 상태로 승인 키를 만들지 않는다. 모형 완전상태에 대한 행동 동등성 이론을 관측 기반 AMS에 직접 보장할 수 없는 이유다. 근거: Wang et al. (2024) 위 URL; 제약하 정책 가치: Athey & Wager (2021) 위 URL. AMS용 $\delta,\epsilon$의 승인값은 not found.

## 2. (b) 이웃 분야별 방법 및 2021~2026년 진전

### 2.1 항공·자동차·선박: '어떤 구동기가 같은 목표를 달성할 수 있는가' — control allocation

**확립(제어 입력에 선형인 국소 모형 조건부)**: 제어 할당은 원하는 가상 제어량과 실제 구동기 명령을 분리한다. 고전적 Johansen & Fossen (2013), Automatica 49:1087–1103, https://www.sciencedirect.com/science/article/pii/S0005109813000368 ; 2023년의 최근 검토 Blaha, Smeur & Remes, Actuators 12(7):282, https://doi.org/10.3390/act12070282 . 두 문헌은 구동기 포화, 변화율 제한, 결합효과, 고장 상태, 2차 비용을 할당 단계에서 취급한다.

$$\nu=B(x,r)u,\quad u\in\mathcal U(x,r),\quad \mathcal V(x,r)=\{B(x,r)u:u\in\mathcal U(x,r)\}.$$

u는 구동기별 명령 벡터(각각의 물리 단위), $\nu$는 가상 목표 방향의 힘·모멘트 등(m개의 출력 단위), B는 $m\times p$ 효율 행렬(출력단위/입력단위), x는 상태, r은 운전점, $\mathcal U$는 포화·속도·가용 제약을 만족하는 집합, $\mathcal V$는 달성 가능한 목표 집합이다. 항공 문헌의 AMS(Attainable Moment Set)는 우리 분석 방법의 약칭 AMS와 전혀 다른 말이다.

가중 잔차를 최소화하고 그 안에서 비용을 줄이는 계층 최적화의 AMS용 번역:

$$\min_{u\in\mathcal U} \|W(Bu-\nu^\star)\|_2^2,\quad \text{그 최적 허용 집합 안에서 }\min J(u).$$

W는 출력별 단위 환산/중요도, $\nu^\star$는 목표 제어량, J는 에너지·마모·정비 비용 등이다. 이 식은 문헌의 할당 원리를 번역한 것이며 특정 공정에 식별된 B나 J는 아니다. 2023년 리뷰는 정적 역행렬의 한계, 제한을 포함한 최적화, 동적/비선형 할당의 계산 비용 차이를 비교한다. 또한 Mashud & Bera (2022), ISA Transactions 129(A):380–394, https://doi.org/10.1016/j.isatra.2021.12.028 은 포화 구동기를 포함한 고장 허용 제어를 쌍 열교환기 모형으로 시뮬레이션하였다(실공장 검증이라고 주장하지 않음).

**우리에게 새롭게 중요한 점:** 두 레버가 단지 동일한 원인 가지에 들어가는지가 아니라, 같은 목표의 달성 가능한 영역이 겹치는지를 먼저 볼 수 있다.

$$\mathcal V_a(B)=\{g(Y^{a(q)}) : q\in Q_a(B)\},\quad q_a,q_b\text{는 조치량}.$$

a와 b의 허용 조치량에서 어떤 목표가 각각 달성되는지 비교한다. 예를 들어 두 개의 온도 조절 동작이 하나의 온도 목표에 비슷한 정상상태 효과를 갖더라도 각 명령의 허용 상한과 변화율, 다른 공정의 열 영향을 따로 본다. 조치량 대응은 후보 탐색 자료일 뿐 실제 대체 승인 근거는 짝 검증이다. 설비 정비는 연속적 구동 명령과 달라, 단순 열의 선형 결합이나 의사역행렬을 적용하면 안 된다. 정비 a가 다른 고장 설비를 정비하는 b와 물리적으로 동일하다는 가정도 금지한다.

- 옮길 수 있는 것: 목표 효과 분리, 액추에이터의 실행 가능 집합, 포화·가용성·비용 검사, 달성 가능 영역의 비교.
- 그대로 옮길 수 없는 것: 동일 구동기 동특성, 알려진 B, 연속 입력, 역행렬로 유일한 대체 해를 찾을 수 있다는 가정.
- 근거 수준: 제어 할당의 수학·알고리즘은 확립/관행; 실제 AMS의 레버 대체성은 not found.

### 2.2 강화학습: 상태별 행동 마스크를 두되 전이와 보상을 함께 비교

Wang, Li, Sun, Zhang, Liu & Wang (2024), Learning State-Specific Action Masks for Reinforcement Learning, Algorithms 17(2):60, https://www.mdpi.com/1999-4893/17/2/60 . 중국과학원·중국 석유 계획 관련 연구기관 등의 연구로, 이 논문은 전역적 행동 중복 대신 상태에 따른 유효하지 않거나 중복된 행동의 제거를 다룬다.

**확립(해당 MDP의 정확한 정의에서)**: 상태 x에서 a와 b의 행동 동등성은 보상과 다음 상태의 확률분포가 동일함을 요구한다.

$$r(x,a)=r(x,b),\qquad P(\cdot\mid x,a)=P(\cdot\mid x,b).$$

여기서 x는 Markov 상태, r은 1단계 보상(효용/비용 단위), P는 다음 상태의 조건부 확률분포이다. 논문의 Proposition 1은 이 동등성 조건 아래에서 해당 상태의 중복 행동을 제거하는 것이 최적 결정의 가치에 손실을 주지 않는다는 취지다. 원래 행동 이름까지 동일한 최적 정책이라는 의미로 확대하지 않는다. 근사 상태 유사성 및 학습 마스크는 추가 가정이 필요한 알고리즘이다.

AMS용으로 보상 허용차와 전이 허용차를 분리하는 제안:

$$|r(x,a)-r(x,b)|\le \delta_R,\quad d_{\rm TV}(P_a,P_b)\le \eta,\quad d_{\rm TV}(P,Q)=\tfrac12\sum_{x'}|P(x')-Q(x')|.$$

TV 식은 이산 상태 기준이며 0~1의 무차원 척도다. 단위가 다른 두 값을 자의적으로 더하지 않는다. 유한 상태 Markov 모형에서 다음 가치 함수 V의 범위가 $[V_{\min},V_{\max}]$이고 할인율 $\gamma$가 주어지면 다음의 단순 상계가 성립한다.

$$|Q_V(x,a)-Q_V(x,b)|\le \delta_R+\gamma(V_{\max}-V_{\min})\eta.$$

이는 $Q_V=r+\gamma E[V(X')]$의 두 식을 빼고, TV의 정의에 따른 기대값 차이 상계를 적용한 본 보고서의 수학적 도출이다. $\gamma$는 무차원, V는 누적 효용 단위. 같은 V에 대한 한 단계 상계일 뿐이고 부분관측, 연속 상태, 유한 시간 종료, 여러 단계 반복 압축에서는 별도 검증이 필요하다. 이론적 출발점은 Wang et al. (2024) 위 논문이다.

**전이할 아이디어:** 원인 가지의 고정적 대표가 아니라 상태별 마스크를 사용한다. 마스크를 두 층으로 관리한다: 실행 불가(정비 승인 완료, 자원 없음, 제약 위반)와 경험적으로 대체 가능(두 조치가 실제로 유사)을 분리한다. 전자는 후보에서 제거하되 이유를 노출하고, 후자는 독립 자료의 허용 범위를 통과한 후에만 사용한다.

**전이하지 않을 아이디어:** 단순히 현재 센서가 같거나 PCA 점수가 유사하다는 이유로 Markov 상태가 같다고 간주하지 않는다. 다음 시점의 정비 예약·소모품 수명·장비 가용성·품질·WIP의 차이는 현재 목표 하나만으로 사라지지 않는다. 정확한 전이분포 또는 TV 추정에 필요한 표본과 AMS의 유효 상태 축약은 not found. 따라서 처음에는 직접 측정 가능한 후속 상태의 필수 제약과 정책 재생 시험으로 대체한다.

### 2.3 인과추론: 추상화는 '개입 후 결과가 보존되는가'로 평가

Zennaro, Turrini & Damoulas (2023), Quantifying Consistency and Information Loss for Causal Abstraction Learning, IJCAI-23, 5750–5757, https://www.ijcai.org/proceedings/2023/638 ; Felekis, Zennaro, Branchini & Damoulas (2024), Causal Optimal Transport of Abstractions, CLeaR, PMLR 236:462–498, https://proceedings.mlr.press/v236/felekis24a.html .

두 연구의 문제는 미시/거시 구조적 인과모형을 연결할 때 개입의 일관성과 정보 손실을 어떻게 측정·학습할 것인가이다. 2024 COTA는 완전히 알려진 구조적 인과모형을 가정하지 않고 관측·개입 자료에서 여러 수준의 대응을 학습하는 방법을 제안한다. 보고된 결과는 해당 논문의 합성/실제 문제 벤치마크 범위이며 반도체 정비 대체 입증은 아니다.

이를 우리 경우로 단순화한 개념적 도식(아래 식은 논문의 특정 목적함수를 그대로 옮긴 것이 아니라 F103용 정의):

$$\text{상세 결과 }P_L(Y\mid do(a),r)\xrightarrow{\alpha_\#}\text{요약 결과},$$

$$\text{상세 조치 }a\xrightarrow{\omega}\text{추상 조치 }c,\qquad P_H(\widetilde Y\mid do(c),r),$$

$$e(a,r)=d\left(\alpha_\# P_L(Y\mid do(a),r),P_H(\widetilde Y\mid do(\omega(a)),r)\right).$$

L/H는 상세/축약 모델, α는 결과를 요약하는 함수, $\alpha_\#$는 그 함수로 옮긴 분포, ω는 상세 조치를 추상 조치에 대응시키는 함수, d는 사전 선택한 거리이다. 예컨대 피시본 가지를 하나의 추천 레버 c로 요약할 때, 상세 조치별 결과와 그 대표 모델의 결과가 얼마나 다른지 측정할 수 있다.

**옮길 수 있는 것:** 압축 과정에서 개입 결과의 일관성과 잃는 정보를 명시적으로 평가한다. 상태별 결과 공간에 비용·금지조건·해소 여부·회복시간을 포함한다. 누락된 결과를 감추는 방향의 지나친 축약을 막는다.

**옮길 수 없는 것:** OT를 적용했다고 물리적 조치의 인과 식별 또는 개별 이벤트의 대체 안전성이 보장되지는 않는다. 특히 같은 주변분포를 다른 사건에 대응시킬 수 있는 결합 문제(6절)를 조심한다. F103의 초기 자료량과 시간 제약에서는 COTA를 즉시 도입하기보다 명시적인 레버 대응표와 간단한 짝 실험을 우선한다. 실제 공장의 SCM, 개입 대응과 보존해야 할 변수의 완전한 목록: not found.

### 2.4 생물정보학과 약물 연구: 관측 유사성 대신 실제 교란 후 표현형을 군집화

이 분야의 가장 중요한 최근 진전은 많은 개별 유전자/약물 조작에 대해 대조군 대비 세포 반응을 직접 측정하는 것이다.

**경험 근거 1:** Replogle et al. (2022), Mapping information-rich genotype-phenotype landscapes with genome-scale Perturb-seq, Cell 185:2559–2575.e28, https://doi.org/10.1016/j.cell.2022.05.013 ; 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC9380471/ . CRISPRi의 여러 목표에 대한 전사 표현형으로 유전자 기능을 추론했다. K562와 RPE1이라는 다른 세포 조건에서 공통 필수 유전자 표적의 반응을 비교할 수 있다. 여기서 기능 유사성을 추론하는 것과 임상적으로 약물 대체가 가능하다는 판단은 별개다.

**경험 근거 2:** Peidli, Green et al. (2024), scPerturb: harmonized single-cell perturbation data, Nature Methods 21:531–540, https://www.nature.com/articles/s41592-023-02144-y ; 방법 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC12220817/ . 44개 공개 교란-응답 자료를 정리하고 교란의 효과 및 유사성을 E-statistics로 비교했다. 이 자료는 관측 발현 상관을 곧바로 개입 효과로 읽는 것이 아니라 각 교란 후 표현형을 비교하는 직접적인 이웃 분야 사례다.

일반 형태의 경험적 에너지 거리:

$$E_{nm}(X,Y)=\frac{2}{nm}\sum_{i=1}^n\sum_{j=1}^m d(x_i,y_j)-\frac{1}{n^2}\sum_{i,i'}d(x_i,x_{i'})-\frac{1}{m^2}\sum_{j,j'}d(y_j,y_{j'}).$$

X,Y는 각 조치 후 측정한 벡터들의 표본, n,m은 각 표본 수, d는 내부 벡터 거리이다. 통상적인 에너지 거리에서 유클리드 노름을 쓰는 경우 분포 차이를 평가한다. scPerturb 논문의 본문은 세포 간 거리 계산에 제곱 유클리드 거리를 사용했다고 명시한다; 이 경우 위의 V-statistic은 제곱 평균차의 두 배로 축약될 수 있으므로 일반적 에너지 거리의 분포 식별 성질까지 그대로 주장해서는 안 된다. 논문은 대각항을 제외하고 n(n−1), m(m−1)로 나누는 편향 보정형도 설명한다. 본 보고서의 실제 분포 및 꼬리 진단은 제곱거리만으로 대체하지 않는다. 식과 구현 조건 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC12220817/ .

**제안:** 우리도 각 조치의 유지 대비 반응 서명을 구성한다. 훈련 블록에서

$$v_a=(\bar R^a_{r,1},\ldots,\bar R^a_{r,K})_{r\in\mathcal R},\qquad d_{\rm sig}(a,b)=\|W(v_a-v_b)\|_2.$$

W는 사전에 고정한 단위 환산 행렬(예: 각 좌표의 물리 단위에 대한 역수)이다. 이 거리는 후보 탐색용이다. 단순 평균 벡터, 분포 거리, 짝지은 사건의 차이를 서로 구별한다. 여러 반응이 공통으로 정상화되는 부분이 크면, 아래처럼 현재 상태의 공통 반응을 별도의 진단 지표로 분리할 수 있다.

$$R_{i,k}^{a,\rm specific}=R_{i,k}^{a}-\widehat m_{r,k}^{\rm train},$$

여기서 $\widehat m$은 훈련 자료에서만 추정한 공통 반응(예: 실행 가능 조치별 평균 반응의 평균)이다. 이 조정 결과로 후보 검색을 하되 원래 물리 손실·제약·유지 대비 효과의 검증을 대체하지 않는다. 영(0) 반응에 가까운 조치 둘의 유사성을 성공이라고 해석하지 않는다.

**2025~2026년 일반화 연구:** Ahlmann-Eltze, Huber & Anders (2025), Nature Methods 22:1657–1661, https://www.nature.com/articles/s41592-025-02772-6 은 5개 파운데이션 모델과 2개 기타 심층 모델을 단순 기준과 비교했다. 해당 예측 과제에서는 복잡한 모델이 단순 기준보다 일관되게 우수하지 않았다. Viñas Torné et al. (2025 온라인/2026 권호), Nature Biotechnology 44:1050–1059, https://doi.org/10.1038/s41587-025-02777-8 은 Systema를 통해 공통적인 교란 효과와 조작 특유의 효과를 구분하는 검증을 제안했다. Wei, Wang, Gao et al. (2025 온라인/2026 권호), Nature Methods 23:451–464, https://doi.org/10.1038/s41592-025-02980-0 은 27개 방법·29개 자료·6개 지표의 다중 조건 비교를 수행했다.

이것은 AMS에 고급 모델을 도입하지 말라는 정리가 아니다. 현행 상관 가지, 조건별 평균 반응, 선형 반응 모형 등의 작은 기준을 먼저 세우고, 비선형 응답 모델이나 개입 표현 학습이 새 운전점 및 미사용 조치를 실제로 더 잘 예측하는지 검정하라는 경험 근거다. 제조 수치로 일반화할 수 없고, 세포의 분포 비교는 같은 세포의 두 반사실을 동시에 측정한 짝 실험도 아니다.

### 2.5 운영연구: 평가 예산의 배분과 대체성의 인증을 분리

Hong, Jiang & Zhong (2022), Solving Large-Scale Fixed-Budget Ranking and Selection Problems, INFORMS Journal on Computing 34:2930–2949, https://doi.org/10.1287/ijoc.2022.1221 ; Fan, Hong, Jiang & Luo (2025), Review of Large-Scale Simulation Optimization, Journal of the Operations Research Society of China 13:688–722, https://doi.org/10.1007/s40305-025-00599-8 . 많은 후보와 제한된 시뮬레이션 자원 아래 최선의 대안을 선택하기 위한 표본 배분/병렬 계산의 방법을 다룬다. 2025 리뷰는 분할 정복, 차원 축소, 기울기, 병렬화 등을 다룬다.

Pearce, Poloczek & Branke (2022), Bayesian Optimization Allowing for Common Random Numbers, Operations Research 70:3457–3472, https://doi.org/10.1287/opre.2021.2208 ; 저자 원고 https://arxiv.org/abs/1910.09259 . 이 연구는 대안과 시드를 함께 선택하는 knowledge gradient를 제안했다. 기존 시드를 재사용해 후보 간 비교의 정보량을 확보할지, 새 시드로 모집단의 변동을 더 살펴볼지를 적응적으로 결정한다.

우리의 조치 선택 문제를 표현하면:

$$a^\star(I)=\arg\max_{a\in A(I)}E[U(Y^a)\mid I],\quad \sum_j c_j\le B_{\rm wall}.$$

U는 이미 정의된 효용/경제성(기존 계약 및 하드 제약을 우선 적용), c_j는 j번째 평가의 벽시계 초, B_wall은 결정 시간 제한(현재 내부 측정 120초)이다. 다음 평가 후보 $j=(a,s)$의 근사적 가치:

$$\mathrm{VOI}(j)=E[\max_a E(U_a\mid \mathcal D\cup O_j)]-\max_a E(U_a\mid\mathcal D),$$

$$j^\star=\arg\max_{j:c_j\le B_{\rm rem}} \frac{\mathrm{VOI}(j)}{c_j}.$$

$\mathcal D$는 이미 확보한 정보, $O_j$는 아직 보지 않은 평가 결과, B_rem은 잔여 초다. 이 식은 knowledge-gradient 원리에서 착안한 AMS용 제안이며 원 논문의 GP 커널/취득함수 구현과 동일하다는 주장이 아니다. VOI 단위는 효용, VOI/c는 효용/초다.

**옮길 수 있는 것:** 오프라인에서는 가지 내/가지 사이의 대체성 검증에서 시드와 조치량의 실험 배분을 적응적으로 선택한다. 예산을 가장 큰 불확실성이 있거나 잘못 제거했을 때 손실이 큰 후보에 우선 쓴다. 결과 인증은 적응 탐색에 사용하지 않은 블록에서 한다. 실제 온라인에서는 인증된 대표를 이용하고, 현재 정보로 평가 가치가 높은 조치를 선택하는 방식으로 바꿀 수 있다.

**옮길 수 없는 것:** 평균 최선 선택의 이론을 곧바로 안전한 레버 병합의 보증으로 바꿀 수 없다. 79초와 120초라면 순차적으로 79초짜리 호출 두 번은 158초이므로 (부대 비용 전에도) 불가능하다. 하지만 오프라인 결과를 언제 조회할 수 있는지, 후보별 소요시간 분포, 병렬 CPU/GPU 실행 가능성, 공유된 상태 복원 비용은 not found. 따라서 외부 연구의 대규모 R&S 계산 성과를 제품 지연 개선률로 추정하지 않는다. 한 번뿐인 평가를 어느 후보에 쓸지와 후보 쌍이 실제로 대체 가능한지는 별도의 실험이다.

### 2.6 경제학의 정책 학습: 평균 효과보다 실제로 선택할 정책의 후회값

Athey & Wager (2021), Policy Learning With Observational Data, Econometrica 89(1):133–161, https://doi.org/10.3982/ECTA15732 . 관측 자료에서 인과 효과가 식별되는 가정 아래 예산, 정책 규칙의 형태 등 제약을 가진 처치 정책을 학습하고 후회(regret)의 이론적 성질을 연구했다. 주된 직접 적용은 이진 처치 또는 연속 처치의 미소 변화이며 다중 이산 레버의 AMS 문제를 그대로 풀어 준 것은 아니다.

AMS의 평가량(제안):

$$V(\pi)=E[U(Y^{\pi(I)})],\quad \mathrm{Regret}(\pi)=V(\pi^\star)-V(\pi).$$

π는 t0까지의 정보만으로 선택하는 규칙, $\pi^\star$는 정의된 허용 정책 집합의 비교상 최선, U는 고정된 효용이다. 모든 후보를 같은 스냅샷에서 실행한 오프라인 오라클은 실제 운영 가능한 정책보다 더 많은 미래 정보를 이용하므로 '달성 가능한 온라인 정책'과 구분한다. 단일 사건의 후회는 오프라인 비교용으로만 계산한다.

**핵심 전이:** 정책 자체를 비교해야 한다. 반응 차이가 평균적으로 작아도 후보 제거가 실제 좋은 선택을 막는다면 의사결정 가치가 떨어진다. 반대로 작은 차이가 있어도 어느 조치가 항상 실행 가능하고 계약을 만족하며 실질 비용이 낮을 때에는 양방향 동등성 대신 검증된 단방향 대체/지배 관계가 더 적절할 수 있다. 후자의 안전성을 입증하는 AMS 자료: not found.

### 2.7 제약 분야의 2024~2026년 동등성 규정과 다변량 통계

**권위 있는 규정 예:** ICH M13A Bioequivalence for Immediate-Release Solid Oral Dosage Forms(2024 채택, EU 2025-01-25 적용), EMA/CHMP/ICH/953493/2022, https://www.ema.europa.eu/en/scientific-guidelines/ich-guideline-m13a-bioequivalence-immediate-release-solid-oral-dosage-forms ; 원문 2.2.4 https://www.ema.europa.eu/system/files/documents/scientific-guideline/ich-m13a-guideline-bioequivalence-immediate-release-solid-oral-dosage-forms_step-5_en.pdf ; 미국 FDA 2024 지침 https://www.fda.gov/regulatory-information/search-fda-guidance-documents/m13a-bioequivalence-immediate-release-solid-oral-dosage-forms . 일반적인 해당 경구제 PK 지표(AUC 및 최대농도)의 기하평균비에 대한 90% 신뢰구간이 80.00~125.00%에 포함되어야 한다는 기준을 제시한다. FDA의 Statistical Approaches to Establishing Bioequivalence 최종 지침은 2026년 5월 발행되었다: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-approaches-establishing-bioequivalence .

$$GMR=\exp(\overline{\log T-\log R}),\quad CI_{90\%}(GMR)\subseteq[0.8,1.25].$$

이는 양수의 측정값을 갖는 단순 짝 설계에서의 예시 표현이며 실제 교차 시험에서 필요한 기간·순서·피험자 효과의 모형 전체를 대신하지 않는다. T는 시험 제제의 값, R은 비교 제제 값, Cmax는 농도, AUC는 농도×시간, GMR은 무차원이다. 0 또는 음의 손실 개선에는 로그비를 쓰지 않는다.

**전이 가능한 것은 수치가 아니라 승인 절차**다: 비교 기준, 평가 지표, 투여/조치량, 실험 집단, 허용한계, 독립 검증을 사전 명시한다. 80~125%라는 허용폭 자체를 공장 수율, 정비 비용, 환경 변수에 가져오는 것은 부적절하다. 해당 ICH 기준은 약동학적 생물학적 동등성을 위한 것이다. 같은 임상 반응, 동일 사건의 반사실 또는 장기 공장 안전을 입증하는 공식이 아니다.

**2026년 통계적 진전:** Hu & Chinchilli (2026), Multivariate equivalence and component-wise superiority tests for paired samples, Journal of Biopharmaceutical Statistics, online 2026-04-27, 1–18, https://doi.org/10.1080/10543406.2026.2663455 ; https://pubmed.ncbi.nlm.nih.gov/42043890/ . 짝 자료에서 교집합-합집합 검정(IUT)과 우도비 기반 비모수/모수 bootstrap의 다변량 동등성 및 성분별 우월성 검정을 제안했다. 논문은 특정 시뮬레이션 및 실제 자료 예제로 성능을 평가했다. 적용 범위 밖의 블록 의존, 극희소 사건, 비연속 안전 지표 및 다른 후보들을 탐색한 뒤 선택하는 절차까지 자동으로 보장하는 것은 아니다.

우리의 초기 다변량 승인(제안)은 필수 k마다 사전 정의한 절대 경계로 각 짝 차이를 검정하고 모든 조건을 통과해야 한다. 하나의 고정된 전역 동등성 주장에서는 IUT 논리에 따라 개별 성분을 α 수준에서 검정하여 모두 기각하도록 요구할 수 있다. 그러나 여러 후보 쌍 가운데 하나라도 통과하면 승인하는 선택 과정의 다중 오류는 별개이므로 별도 보정/독립 확인이 필요하다. ICH 2.2.5의 all/any 목적 구분 및 Hu & Chinchilli의 방법을 참고한다. 우리 상태별 이진/연속 복합 지표에 대한 새 bootstrap 방법의 실제 검정력: not found. 간단하고 감사 가능한 검정을 우선하고 충분한 데이터가 쌓일 때만 다변량 방법을 비교한다.

## 3. (c) 최근 문헌의 수치, 단위 및 전이 가능 범위

아래 수치는 각 분야에서 실제 보고한 자료 규모·조건·규정·연구 설정이다. AMS의 허용폭, 유사도 기준, 성능 향상 수치로 변환하지 않는다.

| 분야 및 연도 | 보고 수치 | 분모/물리 단위 및 조건 | AMS 전이 범위 | 출처 |
|---|---|---|---|---|
| Perturb-seq, 2022 | >250만 품질 통과 세포, 교란당 중앙 >100세포; K562 표적 발현 억제 중앙 85.5%, RPE1 91.6% | 세포 수 및 표적 발현 knockdown 비율; K562 전장 9,866 표적(8일), 필수유전자 2,057 표적(6일), RPE1(7일) 등 CRISPRi 스크린 | 개입의 실제 강도와 측정 시각을 저장. 이 %는 수율/설비 정비 효과가 아님 | Replogle et al., Cell, https://pmc.ncbi.nlm.nih.gov/articles/PMC9380471/ |
| scPerturb, 2024 | 44 공개 교란 응답 데이터셋 | 자료셋 수; 여러 분석 기법·측정 양식 | 개입-대조 자료 표준화 및 반응 군집 후보 생성 | Peidli et al., Nature Methods, https://www.nature.com/articles/s41592-023-02144-y |
| 단일세포 예측, 2025 | 5 파운데이션+2 심층 모델; 평가 중 어느 것도 단순 기준을 일관되게 능가하지 않음 | 모델 수, 특정 유전자 단일/이중 교란 예측 과제 | 복잡도보다 실제 미사용 조치 성능 확인; 개선률 수치 전이 금지 | Ahlmann-Eltze et al., Nature Methods, https://www.nature.com/articles/s41592-025-02772-6 |
| Systema, 2025/2026 | 10 데이터셋 | 데이터셋 수; 교란과 대조의 공통 변동 및 교란 특유의 효과 비교 | 실제 조치의 특정 반응과 공통 정상화 구분 | Viñas Torné et al., Nature Biotechnology, https://www.nature.com/articles/s41587-025-02777-8 |
| 범용 반응 예측 벤치마크, 2025/2026 | 27 방법 / 29 자료 / 6 지표 | 모델·자료·평가지표 개수, 여러 맥락과 조작 조건 | 복수 지표 및 미사용 맥락/조작 분할 | Wei et al., Nature Methods, https://doi.org/10.1038/s41592-025-02980-0 |
| Tahoe-100M, 2026 | 50 암 세포주, 약 1,100 약물-용량 조건, 전체 필터 9,560만 세포; 중앙 1,287 세포/세포주-약물-용량 조건 | 세포·조건 수, 47세포주가 세포주 간 비교에 포함; 약물 교란의 전사체 측정 | 같은 개입 ID라도 용량 및 상태를 키에 저장; 표본 수를 공장에 이식 금지 | Zhang et al., Cell 189:5945–5961.e8, https://doi.org/10.1016/j.cell.2026.08.035 ; https://www.sciencedirect.com/science/article/pii/S0092867426010081 |
| 제약 규제, 2024~2026 | 90% CI, 80.00~125.00% GMR | 해당 경구제 PK 지표, 비율; 가이드라인의 대상과 예외 조건을 따름 | 사전 정의된 경계 및 비교 대상 승인 방식만 이식 | ICH M13A 2.2.4, https://www.ema.europa.eu/system/files/documents/scientific-guideline/ich-m13a-guideline-bioequivalence-immediate-release-solid-oral-dosage-forms_step-5_en.pdf |
| 건물 HVAC, BOPTEST | bestest_hydronic의 peak_heat_day 311~325일, typical_heat_day 334~348일, 각 2주 시험 및 1주 기준 제어 warmup | 시나리오의 시간축/일; 가스 보일러와 라디에이터의 BESTEST 변형 모델 | 동일 초기화와 미사용 열부하 조건 비교; 공장 시간·비용 계수로는 사용 불가 | https://github.com/ibpsa/project1-boptest/blob/master/testcases/bestest_hydronic/doc/index.html |
| 전력망, 2021 | l2rpn_icaps_2021_small 약 50년 5분 간격 자료 상당 4,838,400 단계; 36 변전소, 59 선로, 22 발전기, 37 부하 | 시계열 단계 및 모델 구성요소 수(실제 독립 실험 수 아님) | 외생 시계열과 행동, 제약, 결과를 함께 분리 저장 | https://grid2op.readthedocs.io/en/stable/available_envs.html |
| 전력망, 2022 | l2rpn_wcci_2022 약 32년, 5분 간격, 118 변전소/186 선로/91 부하/62 발전기 | 가상 모델 구성 및 데이터 규모 | 훈련과 다른 네트워크 규모·운전조건에서 별도 시험 가능 | https://grid2op.readthedocs.io/en/master/available_envs.html |
| 다변량 짝 통계, 2026 | 2변량·3변량 모의실험, 시나리오당 1000 반복 및 1000 bootstrap; 일부 비정규 조건 n=40 | Monte Carlo 및 재표집 수, 논문 실험 설정 | 실제 효과와 오차분포를 반영해 방법 자체를 비교할 때 참고 | Hu & Chinchilli, Journal of Biopharmaceutical Statistics, https://doi.org/10.1080/10543406.2026.2663455 |

수치의 원문 확인 범위에 주의한다. 일부 출판사 페이지 재열기가 막혔지만 검색에서 반환된 해당 논문 본문/초록, 저자 또는 공식 기관 문서가 보여 주는 값만 기록했다. 반도체 현장의 가지별 개입 응답 계수, 허용 교차영향(예: 온도 °C, 압력 Pa, 수율 %p), 개별 대체 실패 상한, 사건/설비/운전점별 필요한 실제 독립 표본 수, 벽시계 개선률은 **not found**. 후보 쌍 수를 그대로 외부 연구 규모에 맞추지 않는다.

## 4. (d) 공개 검증 자료: 단일 조작과 여러 운전 조건을 어디서 구할 것인가

선행 F103 보고서는 4수조·Causal Chamber·TE 등을 이미 다뤘다. 여기서는 새 자료를 추가한다. 실제 단일 조작 자료와 재생 가능한 시뮬레이터를 구분한다. 공개 접근 가능성은 데이터 무제한 재배포 허가와 같지 않다.

| 자료/출처 | 제공되는 개입·조건 및 대조 | 접근과 이용 조건 | 적합성 / 제한 |
|---|---|---|---|
| Replogle Perturb-seq, Cell 2022 | CRISPRi 단일 유전자 표적, 비표적 대조, K562 필수 유전자 및 RPE1 조건 비교; 전체 스크린 별도 | 처리 자료 http://gwps.wi.mit.edu ; SRA BioProject https://www.ncbi.nlm.nih.gov/bioproject/PRJNA831566 ; 논문 CC BY 4.0( https://pmc.ncbi.nlm.nih.gov/articles/PMC9380471/ ); 개별 배포 데이터의 별도 상업 재사용 라이선스는 not found | **실측 군 대조.** 동일 세포의 두 반사실을 관찰한 자료 아님. 시간·CRISPRi 기구 차이와 세포 상태 차이가 함께 변하므로 순수 상태만의 비교로 단정 금지 |
| scPerturb, Nature Methods 2024 | 여러 공개 개입 자료의 h5ad 표준화; 개입/대조 및 일부 중복 개입 | https://www.scperturb.org/ ; https://doi.org/10.5281/zenodo.7041848 ; https://doi.org/10.5281/zenodo.7058381 ; https://github.com/sanderlab/scPerturb/ . 각 원자료의 이용 조건과 배포 파일 버전 확인 필요; 통일 상업 재사용 허가 not found | **실측 군 대조 모음.** 동일 처리 정의·배치·시간·측정법을 확인한 뒤 비교. 세포 ID를 직접 짝으로 연결 불가 |
| Tahoe-100M, Cell 2026 | 여러 세포주와 약물-용량 조건의 전사 응답, 비교 대조 조건 및 샘플 메타데이터 | https://huggingface.co/datasets/tahoebio/Tahoe-100M ; 공개 필터 통과 count 데이터 및 메타데이터 CC0-1.0, parquet. 논문 명시: FASTQ는 규모/계약/IP 때문에 공개 저장소에 미기탁, https://www.sciencedirect.com/science/article/pii/S0092867426010081 | **실측 군 대조.** 대규모이므로 우선 pseudobulk 및 샘플 메타데이터 이용; 세포별 독립 인과 비교/공장 복구 판정과는 다름. 원자료에서 배치별 독립 반복 수 확인 필요 |
| BOPTEST, Blum et al. 2021, Journal of Building Performance Simulation | embedded 제어 유지 vs 한 개 외부 제어 포인트 overwrite; 여러 건물/부하 시나리오 | https://doi.org/10.1080/19401493.2021.1986574 ; https://github.com/ibpsa/project1-boptest ; 공개 서비스 API https://api.boptest.net/ ; 수정된 3-clause BSD(추가 조항 포함) 및 개별 구성요소 조건 https://github.com/ibpsa/project1-boptest/blob/master/license.md | **제어된 모형 실험 생성 가능.** 기성 모든 레버의 실측 paired 데이터가 아님. 모델링된 건물, 날씨, 제어기에 한함 |
| Grid2Op/L2RPN, Marot et al. 2021, PMLR 133 | 동일 외생 발전/부하 chronics에서 다른 단일 전력망 행동; 제약·다음 상태·보상 | https://proceedings.mlr.press/v133/marot21a.html ; https://grid2op.readthedocs.io/en/stable/available_envs.html ; 소프트웨어 https://github.com/Grid2op (별도 표시 제외 MPL-2.0); 환경별 시계열/데이터 라이선스는 각각 확인, 포괄 라이선스 not found | **제어된 모형 실험 생성 가능.** 실전망 실측 검증 아님. forecast 기반 simulate와 실제 step을 구별해야 함 |

Tahoe-100M 관련 2026년 논문 서지: Zhang, Ubas, Svensson et al. (2026-09-17), Tahoe-100M: Mapping drug-induced molecular phenotypes at single-cell resolution, Cell 189(19):5945–5961.e8, https://pubmed.ncbi.nlm.nih.gov/42753697/ . BOPTEST 서지: David Blum, Javier Arroyo, Sen Huang, Ján Drgoňa, Filip Jorissen, Harald Taxt Walnum, Yan Chen, Kyle Benne, Draguna Vrabie, Michael Wetter & Lieve Helsen (2021), Journal of Building Performance Simulation 14(5), https://eta.lbl.gov/publications/building-optimization-testing ; Grid2Op 논문: Antoine Marot et al. (2021), Learning to run a Power Network Challenge: a Retrospective Analysis, Proceedings of NeurIPS 2020 Competition and Demonstration Track, PMLR 133:112–132, https://proceedings.mlr.press/v133/marot21a.html .

### 4.1 외부 검증 A — 실측 개입 서명으로 군집/전이 확인

Replogle의 K562 essential 및 RPE1 자료를 사용한다는 계획(미실행):

1. 원 데이터와 버전·샘플·가이드·대조의 메타데이터를 내려받는다. K562의 별도 전장 스크린을 같은 실험으로 혼합하지 않는다. K562와 RPE1 사이 공통 단일 표적만 우선 선택한다. 대상 표적의 실제 교집합은 다운로드 전이므로 not found.
2. K562 내 개입별, 배치별로 대조군의 반응과 비교한다. 유전자 표현 벡터를 고정된 정규화로 처리하고, 해당 단일 표적 개입에서 측정한 평균 표현형과 비표적 대조의 평균 차이를 구한다.
3. K562에서 효과 서명 유사 쌍을 선택하고 조작량/대상/평가 지표 및 허용 범위를 고정한다. 관측 기반 비교 팔은 대조군에서의 상관 또는 기존 생물학적 기능 묶음으로 만든다. 해당 표적 자신에 대한 knockdown 및 공통 교란 요인 제외/포함 민감도도 따로 기록한다.
4. RPE1에서는 고정된 쌍만 확인한다. 각 조건의 대조군이 같아야 한다는 의미가 아니라 각 조건 내부의 대조 대비 반응을 먼저 추정한다. 서로 다른 세포를 동일한 세포 ID로 인위적으로 매칭하지 않는다. 독립적 처리 반복 또는 배치·가이드 구조가 확인되는 경우에만 그 수준에서 통계적 블록을 만들고, 그렇지 않으면 효과 추정의 기술적 비교로 한정한다.
5. 실제 효과 방향·다중 표현형·필수 제약에 해당하는 지표가 크게 변하면 훈련에서 고른 대체 후보를 해당 홀드아웃에서 인정하지 않는다. 분자 표현형 유사성만으로 치료/정비 대체를 인증하지 않는다.

참고 방법: Replogle https://doi.org/10.1016/j.cell.2022.05.013 ; scPerturb https://www.nature.com/articles/s41592-023-02144-y ; Ahlmann-Eltze et al. https://www.nature.com/articles/s41592-025-02772-6 ; Wei et al. https://doi.org/10.1038/s41592-025-02980-0 . 실제 자료의 통계적 효과량과 짝 실험 결과는 본 조사에서 계산하지 않았다: not found.

### 4.2 외부 검증 B — 건물 제어기의 반복 가능한 단일 레버 시험

BOPTEST는 가장 직접적인 산업 제어 모형 비교 후보 중 하나다. 모델 내부 제어와 외부 overwrite를 구분하고 입력 및 측정의 메타데이터를 조회할 수 있다. 공식 원문: https://doi.org/10.1080/19401493.2021.1986574 ; API https://github.com/ibpsa/project1-boptest ; 테스트 케이스 https://github.com/ibpsa/project1-boptest/blob/master/testcases/README.md .

재현 프로토콜(제안, API 실제 실행 미수행):

- 테스트 케이스를 bestest_hydronic 등의 동일한 시스템으로 고정하고 typical_heat_day를 탐색/검증 조건으로, peak_heat_day를 미사용 부하 조건으로 지정한다.
- 같은 모델·버전·초기화·warmup·제어 주기·전기/연료 가격·날씨 조건에서 실험 팔을 별도로 생성한다.
- API inputs에서 단위·상하한·activation 신호를 확인하고, 동일한 실내온도 유지 목표에 작용하는 서로 다른 단일 조치 후보가 있는지를 조사한다. 실제 조치 이름/두 포인트의 가용성: not found(실행 조회하지 않았음). 둘이 없으면 다른 명시된 테스트 케이스를 선택하되 결과를 본 뒤 대체 기준을 바꾸지 않는다.
- 기준 팔: 모든 overwrite 비활성, 기존 제어. a 팔: a 포인트만 활성화. b 팔: b 포인트만 활성화. 명령 지속시간·조치량·시나리오·seed를 고정한다. 다른 포인트는 내장 제어를 유지한다. 각각 advance 후 results, kpi에서 온도 편차, 열/전기 에너지, 비용 등 해당 모델에 실제 있는 지표를 저장한다.
- 쌍별 비교는 같은 시작 상태와 외생 시나리오를 기준으로 만들고, 서로 다른 계절의 같은 행 번호를 짝으로 보지 않는다. 독립 날짜/외생 시나리오가 부족하면 두 기간을 다수 독립 표본처럼 사용하지 않는다.

예시 반응 정의(제안, 실제 모델에 맞게 단위 확인):

$$L_T=\sum_{j=1}^{J}\Delta t_j\big[(T_{\rm low,j}-T_j)_++(T_j-T_{\rm high,j})_+\big],\quad E=\sum_j P_j\Delta t_j.$$

T는 °C 또는 K로 일관되게 사용한 온도 및 편안함 범위, $(z)_+=\max(z,0)$, $\Delta t$는 시간(h), P는 kW, $L_T$는 K·h(온도차×시간), E는 kWh이다. 조작이 냉난방 목표에는 동등해도 에너지, 제한 조건에서 다르면 대체 실패다. 이 식은 우리 측의 비교 지표이며 BOPTEST 공식 KPI의 정밀 정의를 대체하지 않는다. 확인된 접근 경로 및 라이선스는 위 표를 따른다. 결과와 실측 장치 대비 정확도: not found.

### 4.3 외부 검증 C — 전력망: 같은 미래 환경에서의 후보 평가와 실제 적용 차이

Grid2Op의 공식 API는 시나리오 ID와 seed를 지정하여 reset하는 기능을 설명한다. https://grid2op.readthedocs.io/en/stable/user/environment.html . 또한 observation.simulate는 예측된 다음 계통 상태에 대한 근사이며 실제 env.step과 달라질 수 있다고 명시한다: https://grid2op.readthedocs.io/en/latest/user/observation.html .

이 구분은 AMS에도 중요하다. 값싼 what-if/대체 검증 모델을 사용한다면 그것과 평가기의 실제 실행을 구분하고, 양자의 오차를 검증해야 한다.

재현 프로토콜(제안, 실제 실행하지 않음):
- 하나의 환경 버전, 발전/부하 chronics ID, seed, 동일한 baseline prefix(시간과 이전 행동)를 지정한다. 공식 env.reset의 options 또는 set_id/seed/reset 순서를 사용한다.
- 기준은 no-op, a/b는 서로 다른 단일 조작을 동일한 action_space에서 생성한다. 실제 허용 조작 ID와 명령값은 행동 목록에서 확인한다. 단일 조작 두 개가 존재하는지와 실제 유효 범위를 실행 확인하지 않았으므로 not found. 두 후보가 현재 가능하지 않으면 조건부 쌍 실험에서 제외하고 실행 불가 사유를 기록한다.
- 동일 prefix를 재생한 독립 환경에서 env.step(a), env.step(b), env.step(no-op)를 수행한 후 동일한 후속 정책으로 H 동안 진행. max 선로 부하비, 금지 행동, 종료(정전), 누적 보상 등을 비교한다. forecast simulate 결과는 별도로 기록한다.
- 후보 선택용 chronics와 검증/시험 chronics를 겹치지 않게 한다. 같은 네트워크의 다른 부하 조건 또는 보지 않은 시나리오로 일반화 검증한다. 2022년 다른 규모의 망은 스트레스 테스트이며 같은 레버 ID의 직접 대체로 볼 수 없다.

공개 원 자료의 직접적 반도체 정비 짝 검증 능력: **not found**. 이상의 자료는 시험 방법/개입 응답 알고리즘 검증에 적합한 대리 자료이지 TAKT의 정확도를 대신하는 자료가 아니다.

## 5. (e) 추천하는 짝 비교·동등성·위험 한계 및 운영 계약

선행 보고서의 짝 차이 TOST 및 현재 제품 비교를 유지하면서, 이웃 분야에서 얻은 세 가지 추가 관문을 둔다: (1) 조치량/가용 영역의 비교, (2) 사건 단위 대체 손실, (3) 후속 상태/정책의 차이.

### 5.1 평균 동등성

각 상태 조건 B, 지표 k에서 독립 짝 n개를 얻어

$$\bar D_k=n^{-1}\sum_iD_{i,k},\qquad SE_k=\sqrt{\frac{\sum_i(D_{i,k}-\bar D_k)^2}{n(n-1)}}.$$

$$H_0:\theta_k\le-\delta_k\ \lor\ \theta_k\ge\delta_k,\quad H_1:-\delta_k<\theta_k<\delta_k.$$

독립 짝 차이의 정규 가정 또는 적절한 t 근사가 성립할 때, α=0.05의 TOST는 90% CI $[\bar D_k-t_{0.95,n-1}SE_k,\bar D_k+t_{0.95,n-1}SE_k]$가 경계 안에 포함될 때 통과한다. $\theta_k=E[D_{i,k}]$. 기존 보고서 참고: Schuirmann (1987), Journal of Pharmacokinetics and Biopharmaceutics, https://pubmed.ncbi.nlm.nih.gov/3450848/ ; 신규 규제 및 다변량 자료: ICH M13A https://www.ema.europa.eu/en/scientific-guidelines/ich-guideline-m13a-bioequivalence-immediate-release-solid-oral-dosage-forms ; Hu & Chinchilli (2026) https://doi.org/10.1080/10543406.2026.2663455 . 다중 출력에서 단일 평균 차이만 검정하지 않는다. 이진 지표나 희소 사건을 연속 정규 변수처럼 취급하지 않는다. 사건 내 의존은 독립 블록 기준 재표집 또는 적합한 계층 추론을 사용한다.

경계는 결과를 보기 전에 각 지표의 중요도, 현재 기준판의 반복 변동, 경제/품질/안전 계약과 측정 정밀도를 구분해 합의한다. 측정 오차를 크게 추정했다는 이유만으로 허용 가능한 성능 차이를 확대하지 않는다. 실제 AMS 허용 경계: not found.

### 5.2 방향별 사건 손실과 분포 비교

평균 동등성에 추가하여, 다음의 방향별 지시자를 정의한다.

$$M_{a\rightarrow b,i}=\mathbf1\{(Z_i^a=1\land Z_i^b=0)\ \lor\ \exists k:D^{ab}_{i,k}>\delta_k^{\rm harm}\ \lor\ V_i^b=1\},$$

여기서 V는 금지 제약의 위반(0/1)이고 $\delta_k^{\rm harm}$는 사건 단위 허용 손실이다. 평균 효과 경계 $\delta_k$와 같을 필요는 없다. 분모 n은 해당 상태에서 두 조치 모두 가능했던 독립 사건/시드 블록 수다. 전체 이벤트에 대한 정책의 성공률도 별도 표시하여 선택된 집합의 결과를 전체로 오인하지 않는다. 현재 경제 계약이 시드마다 손실 없음을 요구하면 표본 평균의 동등성으로 그 계약을 완화하지 않는다.

$$\widehat p_{a\rightarrow b}=\frac{\sum_iM_{a\rightarrow b,i}}{n}.$$

독립 Bernoulli 블록에서 단측 exact binomial 상한 U를 사용할 수 있다. 관측 실패 k에 대해 $\Pr_{p=U}(X\le k)=\alpha$를 푼다($X\sim\mathrm{Binomial}(n,p)$, k=n이면 U=1). 즉 $U=F^{-1}_{\mathrm{Beta}(k+1,n-k)}(1-\alpha)$, k=0이면 $U=1-\alpha^{1/n}$. 이는 이항분포 꼬리확률의 역산으로 얻는 계산이며, 같은 사건을 반복 관측하는 경우의 독립성은 보장되지 않는다. 채택하려면 U가 사전 승인된 $\epsilon$ 이하이어야 한다. 안전 금지조건은 이 통계적 허용확률과 별도로 한 건이라도 관측되면 탈락하도록 기존 계약을 적용한다.

방향별 M의 정의는 본 연구 제안이다. 평균과 행동 전이의 차이를 요구하는 배경: https://doi.org/10.3390/a17020060 ; 다변량 짝 동등성 https://doi.org/10.1080/10543406.2026.2663455 ; 여러 조건의 개입 비교 https://www.nature.com/articles/s41592-023-02144-y .

**중요한 분모:** n=독립 짝이지 센서×시간점 수가 아니다. 사건별 성공률과 $P(Z^a=1,Z^b=0)$를 같이 보고하고 필요하면 반대 방향 $P(Z^b=1,Z^a=0)$도 보고한다. 동일 평균 손실이 있는 두 레버의 개별 사건 차이는 주변 분포만 비교해서는 검출되지 않을 수 있다.

### 5.3 분포/다음 상태와 비용

- 조치 종료 후 상태의 스냅샷에서 필수 재고·정비·품질·설비 가용성 지표를 뽑아 각 물리 단위의 허용 한계 및 제약으로 평가한다.
- 후속 정책을 동일하게 유지한 추가 지평 H2에서 누적 비용과 실제 해결/재발을 재생 비교한다. H2는 운영상 관심 범위에 근거해 사전에 정한다.
- 연속 결과는 사건 단위 차이의 분포, 고분위수, 최악의 관측값을 기록한다. 극단 위험의 표본 부족은 '미확정'으로 남긴다. 관측 최악이 절대 최악이라는 뜻은 아니다.
- 거리 기반 검색과 최종 합격 판정을 분리한다. 반응 유사성은 탐색에 사용하되 검증되지 않은 쌍은 제거하지 않는다. 고장 유형이나 장비/상태 변경 때는 승인 범위를 다시 확인한다.

배경: 상태별 행동 동등성 Wang et al. https://www.mdpi.com/1999-4893/17/2/60 ; causal abstraction Zennaro et al. https://www.ijcai.org/proceedings/2023/638 ; 제어 할당 Blaha et al. https://doi.org/10.3390/act12070282 . 위 운영상의 구체 기준은 제안이다.

## 6. 실제 실행한 재현 예제 — 평균의 동등성이 개별 사건의 대체를 보장하지 않는다

**이 절의 자료는 이론 반례를 검증하기 위해 직접 생성하고 Python으로 계산한 합성 자료다. 실공장이나 공개 실험 자료의 결과가 아니다.** 4수조 정상상태 모형의 계산은 선행 보고서에 있으므로 이번에는 사건 단위에서의 대응 차이를 재현한다. 숫자, 단위, 경계, 시드와 표본 수는 방법 차이를 확인하기 위한 임의의 연구 설계다. 실제 AMS 값으로 채택하지 않는다.

### 6.1 생성 모형 및 사전 계약

한 개의 정규화 손실 지표(단위 LU, 가상 loss unit), 유지 팔의 손실 $Y^0=2+w$, 개입 후 손실 $Y^a=Y^0-R^a$, $Y^b=Y^0-R^b$를 정의한다. 큰 R이 이익이다. z는 각 블록의 두 가지 잠재 상황(+1/-1, 동일 확률), w는 공통 외생 잡음($N(0,0.02^2)$ LU), $\eta$는 b의 추가 변동($N(0,0.015^2)$ LU)이다. 독립 블록 내의 0/a/b는 같은 z,w를 가진다.

- 탐색/기준 운전점(train): $R^a=1.2+0.1z+w,\ R^b=R^a-0.02+\eta$.
- 미사용 운전점(held): $R^a=1+0.25z+w,\ R^b=1-0.25z+w+\eta$.
- 각 운전점 128개 독립 생성 블록, PRNG seed 103 / 104. 기준은 항상 현행 유지 0.
- 평균 동등성 경계 δ=0.15 LU, 90% 짝 t 구간.
- 물리 해소의 대리 지시자 $C_a=\mathbf1(R^a\ge0.9)$; 이 예제에서는 경제/안전 지표가 따로 없으므로 C는 실제 AMS의 해결 Z가 아니다.
- 방향별 사건 손실 $M_{a\rightarrow b}=\mathbf1(D>0.15\ \lor\ (C_a=1,C_b=0))$.
- 시연상 허용 위험 ε=0.05, 단측 95% exact binomial 상한 적용. 실제 승인 경계 not found.

held 상태에서는 z가 +1이면 a가 더 크게 개선하고, −1이면 b가 더 크게 개선한다. 따라서 주변 평균 차이는 작아질 수 있지만 같은 블록에 대한 대체는 위험하다. 이 예제는 상태별 행동 유사성(Wang et al. 2024, https://doi.org/10.3390/a17020060 )과 개입 추상화(Zennaro et al. 2023, https://www.ijcai.org/proceedings/2023/638 )의 필요 조건을 설명하기 위해 만든 반례이며 두 논문의 실험 데이터를 재현한 것은 아니다.

### 6.2 실행 결과

| 조건 | n(짝) | 유지 평균 손실 LU | a 평균 개선 LU | b 평균 개선 LU | 평균 D LU | 90% CI LU | 평균 동등성 |
|---|---:|---:|---:|---:|---:|---|---|
| train | 128 | 2.000438 | 1.189500 | 1.169724 | 0.019777 | [0.017457, 0.022096] | 통과 |
| held | 128 | 1.999857 | 0.984232 | 1.015458 | −0.031226 | [−0.104494, 0.042042] | 통과 |

| 조건 | a 해소 | b 해소 | a만 해소 | abs(D)>0.15 LU | 방향 위험 M | 단측 95% 위험 상한 | 사건 대체 판정(ε=5%) |
|---|---:|---:|---:|---:|---:|---:|---|
| train | 128/128 | 128/128 | 0/128 | 0/128 | 0/128 | 2.313% | 통과 |
| held | 60/128 | 68/128 | 60/128 | 128/128 | 60/128 | 54.517% | 실패 |

holdout에서는 b가 평균 개선량 및 해소 건수만 보면 a보다 조금 좋아 보인다. 하지만 a가 해소한 60건은 b가 해소하지 못했다. 평균 동등성은 두 상태 모두 통과한다. 반면 방향 위험 및 절대 사건별 차이는 홀드아웃에서 명확히 악화한다. 60/128(46.875%)의 위험 점추정과 그 95% 단측 하한 39.343%는 시연의 허용 경계 5%를 넘는다. 따라서 데이터가 보여 준 조건부 대체는 train에서만 승인 가능하며 held로 전이하면 실패한다. held 차이 분포는 두 잠재 유형의 혼합이므로 t 구간은 큰 표본에서 사용하는 근사이지 정확한 정규 모델 구간이 아니다. 합성 예제의 모델 자체가 a/b의 효과 방향을 교환하도록 설계돼 있으며, 이 결과를 외부 실험 성능으로 인용하지 않는다.

재현 실행 코드(Python NumPy/SciPy; 외부 다운로드 없이 현재 조사에서 직접 실행):

~~~python
import numpy as np
from scipy.stats import t, beta

delta, epsilon, alpha = .15, .05, .05
for name, seed in [("train", 103), ("held", 104)]:
    rng = np.random.default_rng(seed)
    n = 128
    z = rng.choice([-1, 1], size=n)
    w = rng.normal(0, .02, n)
    eta = rng.normal(0, .015, n)
    y0 = 2 + w

    if name == "train":
        ra = 1.2 + .1*z + w
        rb = ra - .02 + eta
    else:
        ra = 1 + .25*z + w
        rb = 1 - .25*z + w + eta

    ya, yb = y0-ra, y0-rb
    d = (y0-ya) - (y0-yb)
    m = d.mean()
    half = t.ppf(1-alpha, n-1) * d.std(ddof=1)/np.sqrt(n)
    lo, hi = m-half, m+half
    ca, cb = ra >= .9, rb >= .9
    bad = (d > delta) | (ca & ~cb)
    k = int(bad.sum())
    risk_lo = 0 if k == 0 else beta.ppf(alpha,k,n-k+1)
    risk_hi = 1 if k == n else beta.ppf(1-alpha,k+1,n-k)

    print(name, n, y0.mean(), ra.mean(), rb.mean(),
          m, lo, hi, int(ca.sum()), int(cb.sum()),
          int((ca & ~cb).sum()), int((abs(d)>delta).sum()),
          k, risk_lo, risk_hi,
          lo > -delta and hi < delta, risk_hi <= epsilon)
~~~

### 6.3 어떤 방법이 실패했는가

| 판정법 | train | held | 해석 |
|---|---|---|---|
| 같은 원인 가지라는 가정 | 병합 | 병합 | 개입 차이를 입력으로 사용하지 않아 반증할 수 없음 |
| 평균 반응 거리 및 TOST만 | 통과 | 통과 | 이 반례에서 개별 사건의 교환을 놓침 |
| 상태별 평균 + 짝 사건 손실 상한 | 통과 | 거부 | 미사용 조건에서 잘못된 대체를 감지 |
| 주변 분포 유사성만 | 별도 미실행 | 모형상 매우 유사할 수 있음 | a/b의 주변 반응 분포는 거의 대칭이며 사건 대응을 버리면 반례를 놓칠 수 있음 |

위 표의 관측값은 합성 실험이다. 논리적 결론은 평균/주변 분포/짝 대응이 다른 조건이라는 것뿐이다. 실제 AMS에서는 평균 동등성과 대체 위험을 동시에 검사하고 어떤 레버에도 효과가 없는 경우의 대체 인증은 따로 구분한다. 위 code는 독립 짝 자료에 대한 최소 재현이며 다수 상태/쌍의 검정 오류 및 실제 안전 계약 전체를 구현한 것이 아니다.

## 7. 제품에 적용하는 실험 — 오프라인 검증과 120초 온라인 평가

### 7.1 비교 팔 (제안)

| 팔 | 알고리즘 | 검증하는 주장 |
|---|---|---|
| P0 | 현재 켜진 AMS 랭킹·피시본·확률 트리·관리 경로 및 what-if 그대로 | 기존 정책 대비 개선 |
| Pobs | 현재 분석이 생성한 관측 군집 내 대표만 선택(실제 현행 구현이라고 주장하지 않음) | 원인 가지를 대체 단위로 간주했을 때의 손실 |
| Pmean | 상태별 반응 서명 + 평균 동등성을 확인한 대표 | 평균 반응만으로 충분한가 |
| Ppair | Pmean에 방향별 손실·후속 상태·실행 전제 검사를 추가 | 이번 보완 연구의 핵심 |
| Pbudget | Ppair + 오프라인 VOI/평가 자원 배분·온라인 잔여 시간에 맞춘 선택 | 후보 축약이 실제 시간 및 해결률 이득을 주는가 |
| Pall | 오프라인 모든 실행 가능 후보의 단일 조치 평가 | 미래 결과를 아는 비교 상한 및 후보 제거 후회 |
| Oracle | 주입기가 알려 주는 진짜 고장 설비에 직접 조치 | 조준과 실제 작동 모델의 분리, 추천 실적에는 불산입 |
| 0 | 현행 예약 및 제어 유지 | 자연 종료 및 이미 예정된 조치의 대조 |

설계 근거: Wang et al. https://doi.org/10.3390/a17020060 ; Hong et al. https://doi.org/10.1287/ijoc.2022.1221 ; Pearce et al. https://doi.org/10.1287/opre.2021.2208 ; Athey & Wager https://doi.org/10.3982/ECTA15732 . 실제 비교 팔의 실행 결과: not found.

### 7.2 사전 분할과 순서

1. 기존 62 시점/81 이벤트 매핑, 평가 불가 사유 및 현행 채점 계약을 고정한다. 모형·룰·센서 표준화·초기화·RNG 스트림·평가지평·후속정책 버전을 기록한다.
2. 사건/설비/운전 상태의 독립 블록을 묶고 탐색, 독립 대체 승인, 미사용 최종 정책 비교로 분리한다. 주요 홀드아웃은 충분한 자료가 있는 미사용 상태/설비 및 부하 조건으로 사전 선택한다. 예를 들어 full power만으로 학습한 레버를 ramp-up에 시험할 수 있으나 실제 상태별 n은 not found. 시험 데이터를 이용해 경계 또는 대표를 바꾸면 새 홀드아웃을 둔다.
3. 오프라인 0/a/b의 짝 실험과 반응 거리 계산을 수행한다. 단일 조치량의 검증부터 시작하고 조치량 대응이 필요하면 별도 탐색 블록에서 찾는다. 조치량/목표 매핑 역시 검증 데이터 전에 동결한다.
4. 사건 위험, 물리/경제/후속 상태 차이, 유지 대비 실질 효과를 검사한다. 평균은 비슷하나 한 팔이 승인 불가이면 무조건 병합하지 않는다. 허용된 동일 조건에서 방향별 쌍을 기록한다.
5. 독립 시험은 모든 온라인 정책에 120초의 동일 벽시계 제약을 적용한다. 실제 79초가 고정 상수라고 가정하지 않고 후보별 호출, 시간 초과, 캐시, 병렬 계산, 상태 복원, 계획 계산을 모두 기록한다. 오프라인 비용은 온라인과 별도 원장에 기록한다. Pall/Oracle은 참고용이며 운영 예산을 넘어도 된다.
6. 결과는 사건/시드 블록으로 짝 비교하고, 해소율과 경제 계약을 동시에 보되 현재 요구를 임의로 완화하지 않는다. 평가 실패와 불가능 조치를 누락하지 않는다.

오프라인 검정에 사용할 가능한 쌍과 탐색/검증/시험의 실제 표본 수는 not found. 후보 수를 임의 top-N으로 고정하지 않고 기존 AMS가 찾은 원인과 조정 가능한 레버에서 출발한다(내부 프로젝트 설계 원칙).

### 7.3 제품 지표와 채택 여부

$$\mathrm{Coverage}=\frac{\#\{\text{검증된 대체 쌍이 실제 적용 가능한 결정}\}}{\#\{\text{전체 결정}\}},$$

$$\mathrm{UnsafeMerge}=\frac{\#\{\text{독립 시험에서 금지 조건 또는 대체 한계 위반인 승인 쌍}\}}{\#\{\text{재검사한 승인 쌍}\}},$$

$$\mathrm{ResolutionRate}=\frac{\sum_e Z_e}{N_{\rm scorable}},\qquad
\mathrm{TimeGain}=\overline{t_{\rm P0}-t_{\rm Ppair}}.$$

Coverage의 부가 분모는 두 개 이상 가용 레버가 있는 결정 수, UnsafeMerge의 미확정은 별도 집계한다. ResolutionRate의 현재 분모는 내부 81개 채점 이벤트를 기준으로 하되 홀드아웃의 실제 분모를 공개하고 비교 팔은 같은 대상을 사용한다. TimeGain 단위는 초, TimeGain 양수면 시간이 절약된다. 위 네 지표는 보고서의 제품 평가 제안이다.

또한 평가 완료 후보 수/결정, 총 호출 비용, 현행 대비 비용 차이(장부 단위), 기존 경제 요건 통과, 오라클 대비 후회 및 원인 가설 보존 여부를 기록한다. 피시본의 기존 역할을 바꾸거나 경제 계약을 변경하는 문제와 본 연구는 분리한다.

### 7.4 현재 실패 유형에 맞춘 우선 적용

| 내부 관측(잠정) | 우선 검증 | 근거 및 한계 |
|---|---|---|
| 진짜 설비 직접 정비 5/5 물리 해소, top 설비 16/92 | 같은 가지에 다른 설비를 포함하는 레버는 우선 분리 상태로 두고 실제 목표별 조치 반응 검증 | 구동기 가용 목표 및 상태별 동등성 개념: https://doi.org/10.3390/act12070282 ; https://doi.org/10.3390/a17020060 . 내부 물리 해소율을 전체 집단에 일반화 금지 |
| 소모품 5건 중 4건 이미 승인 | 실행 불가 마스크와 대체 마스크 분리; 승인 여부는 결정 정보로 사용 | 제약하 행동/정책: https://doi.org/10.3390/a17020060 ; https://doi.org/10.3982/ECTA15732 . 대체할 새로운 레버 자체의 존재 not found |
| 짧은 사람·사고·차량 사건 | 0 팔과 비교한 이상 누적량/실제 종료 단축 확인, 자연 종료 구분 | 개입 및 대조 비교 방식 https://www.nature.com/articles/s41592-023-02144-y ; 현재 사건 지속시간 분포 not found |
| 현재 79초/후보와 120초 예산 | 오프라인 승인으로 대표 선택 비용 줄일 수 있는지 검증하고, 후보 조회/실행 시간을 측정 | https://doi.org/10.1287/ijoc.2022.1221 ; https://doi.org/10.1287/opre.2021.2208 . 온라인 절약 실측 not found |
| 물리 해소와 경제 계약의 괴리 | 물리·경제·가용성·후속 전이를 별개 필수 지표로 보존 | https://doi.org/10.3390/act12070282 ; https://doi.org/10.1080/10543406.2026.2663455 . 계약 완화 불가 |

내부 수치 출처: 사용자 제공 질문 및 프로젝트 내부 01-FACTORY-SIM-BRIEF.md(2026-11-28, 외부 URL 및 원시 사건 로그 not found).

## 8. 무엇이 이 방법을 무효화하는가

| 반증 결과 | 판정 |
|---|---|
| 승인된 쌍의 미사용 상태에서 필수 지표 차이/금지 제약/대체 위험이 허용 범위를 초과 | 해당 상태의 대체 관계 폐기. 일반화된 가지 대표 가설 반증 |
| 평균 동등성은 확인됐지만 방향별 사건 손실이 경계를 넘음 | 평균만으로 대체한다는 규칙 반증. 합성 예제가 이 경우 |
| 동등성 구간이 한계에 걸치거나 위험 상한이 지나치게 큼 | 미확정. 차이 입증과 구분하되 대표 승인 금지 |
| 0/a/b 모두 자연 종료 또는 기존 예약으로 같은 결과 | 레버가 실제로 유익하다는 근거 부재. 해당 문제에 대한 해결 레버로 승격 금지 |
| Ppair가 Pmean보다 잘못된 병합을 줄이지 못하고 독립 시험 결과도 불량 | 추가 사건 위험/후속 상태 관문의 효용 입증 실패; 데이터 단위와 지표를 재검토 |
| Pbudget이 동일 예산에서 P0 대비 해결/경제/시간 계약을 통과하지 못함 | 온라인 제품 배포 거부. 오프라인 분석 기능의 가치는 별도 판단 |
| 비싼 알고리즘이 단순 조건별 평균/선형 기준보다 미사용 조건에서 정확하지 않음 | 복잡 모델 채택 보류. 단순 기준 대비 추가 비용을 정당화하지 못함 |
| 조치량/구동기 영역의 추정과 실제 물리실행이 다름 | 제어 할당/대리 모형을 후보 검색에만 제한하고 시뮬레이터·현장 실험 재검증 |

반증 규칙은 본 보고서의 제안이며 다음 문헌의 제한 및 검증 원리를 결합했다. 상태별 행동 동등성 https://doi.org/10.3390/a17020060 ; 제어 할당 https://doi.org/10.3390/act12070282 ; 인과 추상화 https://proceedings.mlr.press/v236/felekis24a.html ; 평가 단순 기준 https://www.nature.com/articles/s41592-025-02772-6 ; 다변량 동등성 https://doi.org/10.1080/10543406.2026.2663455 .

## 9. 판정 계약에 추가할 최소 정보 구조

새 데이터 구조는 선행 보고서의 레버 관계 레지스트리를 확장한다(제안, 미구현).

~~~text
action_a_id/version/dose/unit, action_b_id/version/dose/unit,
direction, target_effect_id, observed_context_predicate,
allowed_range_and_feasibility, current_controller_version,
training_block_hash, independent_validation_block_hash,
outcome_k/unit, mean_margin_k, paired_n, paired_mean_ci_k,
harm_margin_k, n_directional_harm, risk_upper_bound,
hard_constraints, efficacy_vs_current, next_state_checks,
holdout_case_id, holdout_result, policy_evaluation_hash,
decision_wall_seconds, verdict, evidence_urls,
expiry_trigger, invalidation_reason
~~~

이 레코드는 피시본 가지를 제거하는 용도가 아니라, 확률 트리에서 실제 선택 가능한 레버를 축약할지 판단하는 데 사용한다. a→b와 b→a를 별도 저장한다. 서로 연결되어 있다는 이유만으로 모든 조치를 같은 대체 그룹으로 승격하지 않는다. 조치량, 상태, 후속정책, 장부, 제어기 또는 센서 정보 정의가 바뀌면 조건부 승인을 검토한다. 검증 자료가 없는 상태에서는 원래 후보로 되돌린다.

근거의 성격: 행동 동등성 Wang et al. https://doi.org/10.3390/a17020060 ; 구동기 제약 Blaha et al. https://doi.org/10.3390/act12070282 ; 개입 정보 일관성 Zennaro et al. https://www.ijcai.org/proceedings/2023/638 . 구체적 필드는 설계 제안이다.

## 10. 확립·경험·관행·미확립의 최종 분리 및 조사 한계

- 확립(조건부): 정확한 상태·보상·전이의 동일성 아래 행동 중복을 제거하는 개념, 제한된 제어 입력으로 목표를 달성하는 제어 할당, 사전 경계 안의 동등성 검정, 평균 차이가 개별 짝 차이를 제한하지 않는다는 수학적 사실(6절의 구성 반례). 각각 https://doi.org/10.3390/a17020060 ; https://doi.org/10.3390/act12070282 ; https://doi.org/10.1080/10543406.2026.2663455 .
- 경험 근거: 여러 세포주에서 측정된 교란 반응, 실제 단일 세포 개입 데이터의 표준화, 2025~2026년 미사용 개입 예측의 일반화 벤치마크. https://doi.org/10.1016/j.cell.2022.05.013 ; https://www.nature.com/articles/s41592-023-02144-y ; https://www.nature.com/articles/s41592-025-02772-6 ; https://doi.org/10.1038/s41587-025-02777-8 ; https://doi.org/10.1038/s41592-025-02980-0 .
- 관행/방법론: 공통 난수의 재사용, 제한된 표본 배분, 제약하 정책 가치 평가, 표준 제어 벤치마크. https://doi.org/10.1287/opre.2021.2208 ; https://doi.org/10.1287/ijoc.2022.1221 ; https://doi.org/10.3982/ECTA15732 ; https://doi.org/10.1080/19401493.2021.1986574 ; https://proceedings.mlr.press/v133/marot21a.html .
- 미확립/not found: AMS의 레버 동등 쌍 목록, 실제 조치량별 응답, 대체 승인 시 허용 가능한 사건 위험, 각 공정별 물리 허용 한계, 실제 120초 내 개선량, 반도체 12단계에서 상태별 paired corrective intervention을 충분히 담은 공개 실측 데이터. 실공장에 대한 외부 타당성도 not found.

조사에서 한계와 독자 확인 사항: GitHub 선행 원문을 읽고 출처 목록을 대조했다. Nature 및 IJCAI/PMLR 원문 페이지, FDA/EMA 문서 및 기관/API 문서와 출판사 제공 검색 본문을 확인했지만 일부 출판사 재열기는 403/429, cache miss 또는 로봇 확인으로 실패했다. EMA M13A PDF는 텍스트와 2.2.4 페이지를 확인했으나 페이지 이미지 조회는 cache miss로 실패했다. BOPTEST 및 Grid2Op는 문서상 프로토콜을 설계했을 뿐 실제 환경을 실행하거나 데이터를 다운로드하지 않았다. 세포 데이터 전체 및 배치별 독립 반복 수, 실제 원시 측정치, 개별 파일의 이용 조건도 분석하지 않았다. 직접 실행한 것은 6절의 합성 반례뿐이다. 6절의 수치·허용폭·시드·모형 및 7절의 실험 팔과 레지스트리 구조는 명시적으로 제안한 설계로, 사용자 승인된 제품 기준이 아니다. 실측 외부 검증과 AMS 내부 실험이 후속으로 필요하다. 본 보고서는 관련 이웃 분야의 방법과 최근 동향에 집중한 표적 조사이며 2026년까지의 전수 검색은 아니다.

## 11. 이 관점이 우리 사례에 바꾸는 것 → 근거 URL

| 권고 | 지지하는 근거 |
|---|---|
| 피시본 진단 분류와 별개로 목표 응답·가용 조치량·포화·비용의 조건부 대체 관계를 둔다 | https://doi.org/10.3390/act12070282 ; https://doi.org/10.1016/j.isatra.2021.12.028 |
| 고정 대표 대신 상태별 마스크를 두고 보상과 후속 상태를 동시에 확인; 실행 불가와 대체 가능 분리 | https://doi.org/10.3390/a17020060 |
| 가지 압축의 개입 일관성과 정보 손실을 측정하고 분포 요약만으로 사건 대응을 보장하지 않는다 | https://www.ijcai.org/proceedings/2023/638 ; https://proceedings.mlr.press/v236/felekis24a.html |
| 관측 상관과 개입 반응 서명을 분리하고 단순 기준과 새 상태의 성능을 검증 | https://doi.org/10.1016/j.cell.2022.05.013 ; https://www.nature.com/articles/s41592-023-02144-y ; https://www.nature.com/articles/s41592-025-02772-6 ; https://doi.org/10.1038/s41587-025-02777-8 ; https://doi.org/10.1038/s41592-025-02980-0 |
| 평균의 짝 동등성에 방향별 사건 손실·금지조건 및 후속 상태를 추가하고, 허용폭은 공장 요구로 결정 | https://doi.org/10.3390/a17020060 ; https://doi.org/10.1080/10543406.2026.2663455 ; https://www.ema.europa.eu/en/scientific-guidelines/ich-guideline-m13a-bioequivalence-immediate-release-solid-oral-dosage-forms ; 본 보고서 6절 합성 반례 |
| 공개 교란 데이터는 반응 서명·전이 검증, BOPTEST/Grid2Op는 실제 제약이 포함된 짝 실험 생성에 사용 | https://huggingface.co/datasets/tahoebio/Tahoe-100M ; https://github.com/ibpsa/project1-boptest ; https://proceedings.mlr.press/v133/marot21a.html ; https://grid2op.readthedocs.io/en/latest/user/observation.html |
| 오프라인 실험의 후보/시드 배분과 독립 대체 인증을 분리하고, 실제 120초 예산의 현행 정책 대비 효용을 시험 | https://doi.org/10.1287/ijoc.2022.1221 ; https://doi.org/10.1287/opre.2021.2208 ; https://doi.org/10.3982/ECTA15732 |
