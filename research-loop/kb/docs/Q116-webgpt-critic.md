---
id: Q116-webgpt-critic
question_id: Q116
domain: logistics
source: webgpt-critic
title: 부품 보완성이 있는 동적 배차의 근사 동적계획 — 결정 뒤 상태와 가치 함수
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q116 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q116 비판 보고서 — 조립 상보성을 고려한 PDS-ADP/VFA가 실패하는 조건과 반증 실험

조사일: 2026-11-29 (한국 시간). 일반 채팅에서 직접 웹 검색을 실시하였다. Deep Research는 사용하지 않았다.

## 0. 연구 범위와 판정

**결론: 사후결정 상태(PDS)는 계산을 정리하는 표현일 뿐 성능을 보장하지 않는다. 상보적 조립에 신경망 또는 결합 특징을 추가했다는 것만으로 기존 배차보다 낫다고 판단할 수 없다. 오히려 후보 행동 제한, 말기 장부, 미래 정보 누출, 표본 밖 상태, 잘못된 도착 확률, 최적화에 의한 추정 오차 확대가 결합하면 정책이 더 나빠질 수 있다.**

기존 총론인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q116/webgpt.md (master, 확인한 blob SHA 0688da0921b85ff0d2560fc264de168c5f9b6065)를 GitHub 플러그인으로 확인했다. 기존 보고서의 기본 Bellman/PDS 설명, 차량 자원 ADP 성공 사례, ATO 결합 특징, 단순 A+B 반례, 말기 지각 보정, 기존 실험 팔과 판정 계약은 재서술하지 않는다. 여기서는 그 결론의 적용 범위를 줄이거나 뒤집는 자료와 별도의 공격적 검증을 다룬다.

새로운 주요 근거는 Akkerman·Mes·van Jaarsveld(2025)의 학습 정책 비교, Ulmer·Goodson·Mattfeld·Hennig(2019)의 저표본 롤아웃 및 계산시간 실험, Powell·Topaloglu의 다종 자원 분리 근사에 대한 경고, Lan 등의 시나리오 기반 경쟁 방법, Baird의 함수 근사 불안정성, Fujimoto 등의 표본 밖 추정 실패, Pardo 등의 시간 제한 연구, Brown 등의 정보 완화, Smith·Winkler의 최적화 저주, Agarwal 등의 재현성 연구이다.

근거 등급:

- **확립(조건부)**: 명시된 가정의 수학적 결과 또는 직접 구성한 반례로 성립하는 항등식.
- **관측**: 저자들이 해당 실험에서 보고한 결과. TAKT에서 재현했다는 뜻이 아니다.
- **가설/제안**: 우리 엔진에 옮기는 반증 실험, 임계값, 해석.
- **not found**: 조사한 자료에서 해당 직접 근거를 찾지 못했다. 부재의 증명은 아니다.

직접적인 독립 재현 실패 논문, 즉 자동차 공장망의 BOM 동시 충족·공유 차량·도크·유한기간 종료 시 지각비용까지 동일하게 구현한 PDS-VFA를 재실행하여 실패한 논문은 **not found**. 따라서 일반 RL 반례를 자동차 ADP의 실증적 실패로 둔갑시키지 않는다. 비교 논문의 수치는 각각의 목표와 분모를 명시한다. 일부 원문은 공개 초록만 확인했고, PDF 원문은 텍스트 추출로 확인했으며 웹 PDF 화면 캡처 요청은 캐시 오류로 실패하였다. 코드 실행, OEM 원시 데이터 검증, TAKT 코드 감사 및 시뮬레이션 실행은 하지 않았다. 문헌 목록은 체계적 전수 조사나 메타분석이 아니다.

## 1. 기존 채택 논리에서 취약한 가정

프로젝트 내부 자료 00-PROJECT-BRIEF.md(2026-11-28, 공개 URL 없음)에 따르면 Leipzig 판의 한 실행은 24,780틱, 30초/틱이고, 부품을 전부 보유하며 수요·설비 가용 조건이 성립할 때 배치가 시작된다. 정지 비용과 종료 시 인식하는 지각비용이 중요하다. 내부 잠정 결과에서 빈 복귀를 제거했을 때 15짝의 정시율 변화는 +3.06%p [2.07, 4.11], 총비용 변화는 +3.27% [-2.31, 8.82]이다. 이는 유효한 경제성 개선이 확인되지 않은 내부 사례이지 ADP가 실패했다는 증거는 아니다. 출처: 위 프로젝트 브리프, 공개 원자료 URL **not found**. 기존 총론에도 해당 측정이 인용되어 있다.

다음은 문헌과 우리 적용 가설을 구분한 비판 목록이다.

| 채택 주장 | 숨은 가정 | 그 가정이 무너질 때 | 근거 |
|---|---|---|---|
| PDS로 미래 기대값을 밖으로 뺐으니 최적화가 쉽다 | 가치 근사와 행동 최적화가 모두 계산 가능 | 결합항이나 후보 조합이 어려우면 계산 복잡성은 다른 곳으로 이동 | Ulmer et al. §4, https://justin-goodson.com/papers/OfflineOnlineStochasticRequests.pdf |
| 차량과 품목의 가격을 따로 학습하면 충분하다 | 여러 자원의 미래 비용이 거의 분리 가능 | 동시 충족과 공유 도크에서 상호작용 누락 | Powell & Topaloglu 저자 원고 §8, https://people.orie.cornell.edu/huseyin/publications/tutorial_powell_topaloglu_2.pdf |
| 신경망이면 상호작용을 해결한다 | 학습 데이터가 필요한 상태·행동을 포함하며 추론 비용도 적절 | 분포 밖 추정 및 모델 규모 확대 시 순위 역전 | https://doi.org/10.1016/j.cie.2024.110747 ; https://proceedings.mlr.press/v97/fujimoto19a.html |
| 롤아웃이면 반드시 기존 정책보다 좋다 | 정확한 기대값, 동일한 제약, 순차 일관성, 기준 행동 포함 | 적은 표본과 가지치기, 시간 초과로 악화 | https://doi.org/10.1287/trsc.2017.0767 |
| 동일 시드에서 이겼으니 일반화된다 | 시험에 쓰인 난수·판이 학습/선택에 독립 | 모형 시드와 환경 시드 선택 효과, 과적합 | https://papers.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html |
| 시뮬레이터가 장부를 잘 계산하니 가치가 올바르다 | 장부 자체가 목적과 일치 | 미완료 작지 지각 미인식 등으로 잘못된 행동을 보상 | 사용자 장부 정의로부터의 도출; 기존 총론 URL 위 참조 |

## 2. (a) 의사결정·정보 정의의 실패: 무엇을 평가하는지부터 반증하라

### 2.1 비예견적 정책과 시드 재생 oracle을 분리

(확립/정의) 현재 관측 가능한 정보 집합을 \(\mathcal F_t\)라 하자. 배차 행동 \(x_t\)는 \(\mathcal F_t\)-가측이어야 한다. \(\mathcal F_t\)에는 공개 작지, 현재 재고, 이미 예약한 운송, 관측한 도크와 차량 운행 가능 상태, 당시 제공된 확률 예측을 넣을 수 있다. 미래 주문, 실제 이동시간, 실제 고장, 미공개 상류 완료시점, PRNG의 미래 실현은 넣지 않는다. 전체 저장 스냅샷과 정책 관측 스냅샷을 별도로 둔다. PDS \(S_t^x=f^x(S_t,x_t)\) 역시 미관측 미래 사건을 실현시켜서는 안 된다.

Brown, David B.; Smith, James E.; Sun, Peng (2010), *Information Relaxations and Duality in Stochastic Dynamic Programs*, Operations Research 58(4), 785–801은 비예견성 제약을 완화하고 위반을 벌하는 방식으로 최소비용의 하계/최대가치의 상계를 구성한다. 미래를 본 해는 배포 정책이 아닌 정보 완화 비교값이다. https://doi.org/10.1287/opre.1090.0796 ; https://scholars.duke.edu/publication/762575 .

우리 용어의 비용 최소화에서:

$$L_{\mathrm{PI}}=\mathbb E_\omega[\min_{x_{0:H-1}\text{ feasible with }\omega} J(x,\omega)]\le J^*=\min_{\pi\text{ nonanticipative}}\mathbb E_\omega[J(\pi,\omega)]\le J(\pi_0).$$

\(J\)는 실제 전체 비용(비용단위/실행), \(\omega\)는 외생 경로, \(H\)는 종료 틱, \(\pi_0\)는 기존 합법 정책이다. 정확하게 풀린 완화 문제에 해당한다. 휴리스틱으로 푼 hindsight 경로는 정확 하계라고 부를 수 없다. 참조: Brown et al. (2010), 위 DOI; Lan et al. (2024), §3.2 및 §6 https://doi.org/10.1287/trsc.2023.0111 (hindsight를 휴리스틱으로 계산).

**자체 구성 반례(문헌의 수치 아님):** 차량 1대가 두 공장 중 하나로 출발해야 하며, 이후 어느 공장의 마지막 부품이 부족해질지 각각 1/2 확률로 드러난다. 올바른 공장에 차량이 도착하면 손실 0, 틀리면 100, 도중 변경 불가. 완전정보 정책의 비용은 0, 사전에는 어느 쪽을 택해도 기대비용 50이다. 완전정보와 비예견적 정책 사이 차이 50을 ADP 개선 가능분이라고 부르면 잘못이다.

TAKT 반증 검사:

- 동일 현재 관측 \(S_t\)를 가진 복제 상태에 미래 난수만 다르게 심는다. 결정적 정책의 입력 해시, 후보, 값, 선택 행동은 동일해야 한다.
- 공개되지 않은 미래 도착표/고장을 바꾸었는데 즉시 정책 점수가 달라지면 해당 실험을 무효 처리한다.
- 학습용 반사실 분기에서 미래를 실제로 진행하여 얻은 결과를 지도 신호로 쓰는 것은 가능하지만, 시험 의사결정에 그 결과 자체를 넣거나 시험 미래 시드를 검색하면 정보 누출이다.
- 완전정보 팔은 upper/lower bound 진단 전용이며 기준 정책 승격에 사용하지 않는다.

### 2.2 집계 상태가 같은데 정답 행동이 다를 수 있다

(확립/자체 도출) 특징 함수 \(\phi(s)\)로 집계한 PDS에 대해 \(\bar V(s)=g(\phi(s))\)라 하자. 서로 다른 두 상태 \(s_1,s_2\)가 같은 특징으로 매핑되지만 정확 비용 \(V(s_1)\ne V(s_2)\)이면, 임의의 \(g\)에 대해

$$\max_{j=1,2}|\bar V(s_j)-V(s_j)|\ge \frac{|V(s_1)-V(s_2)|}{2}.$$

삼각부등식의 직접 결과다. 큰 신경망도 이 하한을 넘을 수 없다. 시간의 생략이 이런 상태 혼동을 일으키는 사례의 출처: Pardo, Fabio; Tavakoli, Arash; Levdik, Vitaly; Kormushev, Petar (2018), *Time Limits in Reinforcement Learning*, ICML, PMLR 80, 4045–4054, https://proceedings.mlr.press/v80/pardo18a.html .

새 반례 세 가지(합성 설계, 외부 수치 없음):

1. 재고와 차량 수는 동일하지만 A가 2틱 뒤, B가 80틱 뒤에 도착하는 상태와 B가 2틱 뒤, A가 80틱 뒤인 상태를 만든다. 동일한 총 inbound와 평균 ETA를 갖더라도 어느 차량/품목을 서둘러야 할지가 뒤바뀌도록 마감과 대체 후보를 설계한다.
2. 물리 재고와 ETA가 같지만 도크에 앞선 예약 1건이 있는 경우와 없는 경우를 비교한다. 도착 ETA가 하역 완료까지 반영하지 않으면 PDS가 유효 가용성을 잘못 표현할 수 있다.
3. 동일한 물리 상태에서 종료까지 1틱 또는 100틱 남은 경우의 행동 가치를 각각 구한다. 유한기간 장부에서는 시간 지표를 빠뜨려서는 안 된다.

상태를 과도하게 세분하면 희소 표본 문제가 생기고, 과도하게 집계하면 위 하한이 생긴다. 둘 중 하나를 신경망만으로 해결했다고 주장하지 않는다. 다종 자원 및 선행 정보의 상태 차원 문제: Powell & Topaloglu, 저자 튜토리얼 원고(표지 2005), §8, https://people.orie.cornell.edu/huseyin/publications/tutorial_powell_topaloglu_2.pdf ; 출판 서지(2006), *Approximate Dynamic Programming for Large-Scale Resource Allocation Problems*, INFORMS TutORials in Operations Research, 123–147, https://doi.org/10.1287/educ.1063.0027 .

### 2.3 평균 도착시점으로 조립 완료 확률을 대신하면 안 된다

(자체 확률 반례) 두 부품의 실제 사용 가능 시각을 \(T_A,T_B\)(틱)라 하고 \(d\)는 배치 시작 가능한 마지막 틱이라고 하자. 두 부품 외 다른 제약이 없을 경우

$$P(\mathrm{kit\ ready\ by}\ d)=P(T_A\le d,T_B\le d).$$

일반적으로 \(P(A\cap B)\ne P(A)P(B)\)이며 \(\max(E[T_A],E[T_B])\le E[\max(T_A,T_B)]\)이다. 후자는 각 확률변수보다 최대값이 크거나 같다는 사실로 도출된다.

| 동일한 주변분포, 합성 예제 | \(T_A,T_B\)의 값(각 경로 1/2) | 평균 ETA(A,B) | 마감 5틱의 동시 충족 확률 | 평균 kit 가용 틱 |
|---|---|---|---:|---:|
| 공통 지연 | (0,0), (10,10) | (5,5) | 0.5 | 5 |
| 엇갈린 지연 | (0,10), (10,0) | (5,5) | 0 | 10 |

두 경우 평균 ETA와 각 부품의 단독 정시 도착 확률은 같지만 공동 가용 확률이 다르다. 독립을 임의 가정하면 둘 다 0.25로 잘못 추정한다. 이 표는 두 점 분포에서 직접 계산한 반례이며 실제 OEM 관측이 아니다. 실제 공동 지연 구조는 물류 엔진에서 측정해야 한다. 선행 정보 및 변동 큰 이동시간을 단순 평균으로 치환하는 문제에 관한 관련 경고: Powell & Topaloglu §8, https://people.orie.cornell.edu/huseyin/publications/tutorial_powell_topaloglu_2.pdf .

실행 시 공통 교통·도크·상류 생산 차질 요인을 독립 ETA와 분리하여 스트레스 실험한다. 현실의 상관계수 범용값은 **not found**.

## 3. (b) 방법론의 실패: VFA의 구조와 행동 최적화

### 3.1 다종 자원 분리 근사의 직접 경고

Powell, Warren B.; Topaloglu, Huseyin의 위 튜토리얼 §8은 단일 자원 유형에서 여러 유형으로 확장할 때 단순 분리 VFA가 잘 작동하지 않는 연구 경험을 명시한다. 독립 자원 속성별 수량 \(R^x_{ta}\)를 이용한 전형적 형태는

$$\bar V^x_t(R_t^x)=\sum_{m=1}^M\sum_{a\in\mathcal A_m}f_{ta}(R_{ta}^x).$$

\(m\)은 자원 유형, \(a\)는 속성(위치/가용시간 등), \(R\)은 해당 자원의 수량, \(f\)는 비용 단위의 근사이다. 동일 원고 §4는 선형 근사가 불안정할 수 있으며 속성별 수량이 거의 0 또는 1인 경우에는 복잡한 구간선형 근사의 추가 가치가 작다는 경험을 서술한다. 이 언급은 직접 TAKT 비교나 수치가 아니며 해당 단락의 정량 개선/악화 범위는 **not found**. 출처: https://people.orie.cornell.edu/huseyin/publications/tutorial_powell_topaloglu_2.pdf .

Godfrey, Gregory A.; Powell, Warren B. (2002), Transportation Science 36(1), 40–54, *An Adaptive Dynamic Programming Algorithm for Dynamic Fleet Management, II: Multiperiod Travel Times*의 저자들은 앞선 단일기간 이동 방법을 다기간 이동에 바로 적용한 실험에서 매우 낮은 성능이 나타났다고 설명한다. 변경 후 개선되었다. 총론에 이미 등장한 출처지만 구조적 실패의 직접 사례라 재인용한다. 실패 버전의 구체적인 정량 범위는 이번 접근에서 **not found**. https://doi.org/10.1287/trsc.36.1.40.572 .

TAKT에서는 재고 수량, 차량, 도크, 라인 능력이 서로 다른 자원이다. 차량이 1대 더 있다는 사실은 다른 모든 조건을 고정하더라도 그 한계가치의 부호와 크기를 알려주지 않는다. 특히 추가 차량을 사용하지 않아도 되는 행동 집합에서는 고정비 없는 추가 가용성의 최적비용은 증가하지 않지만, 추가 차량의 구매/유지비가 포함되거나 강제 운행한다면 같은 단조성을 적용할 수 없다. 이는 행동집합 포함 관계로부터 도출되는 조건부 결과다.

### 3.2 상보성만 강조해도 틀린다: 공유 도크·부품 때문에 상호작용은 음수가 될 수 있다

기존 총론의 단일 BOM AND 반례는 반복하지 않는다. 여기에 반대 방향의 반례를 추가한다. 기준 상태에서 실행할 운송 묶음 \(A\), \(B\)가 있을 때 양의 절감값을

$$G(X)=Q(\varnothing)-Q(X),\quad \Gamma(A,B)=G(A\cup B)-G(A)-G(B)$$

로 정의한다. \(Q(X)\)는 묶음 \(X\)를 현재 실행하고 이후 동일 기준 정책을 쓰는 기대 총비용(비용단위), \(\varnothing\)는 보류. \(\Gamma\)의 부호가 양이면 상보, 음이면 대체/경합 효과다(분석용 정의). 조립 가능량이라는 물리적 단조성과 순비용 절감 함수의 단조성은 다르다.

| 합성 반례 | \(G(A)\) | \(G(B)\) | \(G(A\cup B)\) | \(\Gamma\) | 의미 |
|---|---:|---:|---:|---:|---|
| 두 부품 모두 필요, 추가 운송 자체의 비용 생략 | 0 | 0 | 100 | +100 | 분리 모델 과소평가 |
| 각각 독립적으로 같은 긴급 배치를 충족 | 100 | 100 | 100 | -100 | 분리 모델 중복 평가 |
| 같은 도크에서 두 투어의 경합으로 둘 다 마감 실패, 운송비 2씩 | 98 | 98 | -4 | -200 | 결합항을 양수로 고정하면 틀림 |

세 행은 별개의 명시적 장난감 비용 구조이며 현장 수치가 아니다. 마지막 행은 단독 실행 시 손실 100을 회피하고 운송비 2가 들지만, 동시 배차 시 고정된 도크 순서/교착 조건 때문에 둘 다 마감 내 생산에 실패한다고 가정했다. 두 행동이 실행 가능하지만 생산 성과가 악화되는 상태를 의도한다. 실제 엔진에서 그 상태가 가능한지 확인해야 한다. 독립 VFA와 양의 상보성 고정 VFA를 모두 반증할 수 있다.

일반 다중 제품에서는 공통 부품 할당이 결과를 바꾸므로 차량 정책에 단순 kit 보상만 추가하는 것은 부족하다. Lu, Yingdong; Song, Jing-Sheng; Zhao, Yao (2010), *No-Holdback Allocation Rules for Continuous-Time Assemble-to-Order Systems*, Operations Research 58(3), 691–705는 독립 base-stock 보충 가정에서 즉시 완제품을 만들 수 있을 때에만 공통 부품을 할당하는 NHB 규칙을 분석하고, 특정 비용/제품 구조/평가지표에 한해 우위를 확인했다. https://doi.org/10.1287/opre.1090.0785 ; https://research.ibm.com/publications/no-holdback-allocation-rules-for-continuous-time-assemble-to-order-systems . 이를 모든 마감 있는 작지에 적용할 수 있다는 증명은 아니다.

또 다른 ATO 연구 Cheng, T.C.E.; Gao, Chunyan; Shen, Houcai (2011), *Production planning and inventory allocation of a single-product assemble-to-order system with failure-prone machines*, International Journal of Production Economics 131(2), 604–617은 전용 생산기의 고장이 자신의 부품뿐 아니라 다른 부품의 최적 보충·할당 결정에도 영향을 준다는 결과를 보고한다. https://doi.org/10.1016/j.ijpe.2011.02.005 . 단일 제품·lost sales 조건으로 TAKT의 지각 주문 및 공유 트럭에는 직접 전이되지 않는다.

### 3.3 결합 점수가 완벽해도 후보 생성기가 묶음을 잘라내면 실패

(확립/자체 도출) 전체 실행 가능 행동 집합을 \(\mathcal X(s)\), 실제 생성된 부분집합을 \(\mathcal C(s)\subseteq\mathcal X(s)\)라 하자. 정확한 행동 비용 \(Q^*(s,x)\)에 대해

$$r_{\mathrm{prune}}(s)=\min_{x\in\mathcal C(s)}Q^*(s,x)-\min_{x\in\mathcal X(s)}Q^*(s,x)\ge0.$$

여기에 예측값으로 선택한 \(\hat x\in\mathcal C\)의 추가 손실을

$$r_{\mathrm{rank}}(s)=Q^*(s,\hat x)-\min_{x\in\mathcal C(s)}Q^*(s,x)\ge0$$

로 두면 총 한 단계 기회손실은 \(r_{\mathrm{prune}}+r_{\mathrm{rank}}\)이다. 두 항을 독립 계측해야 한다. VFA가 좋아졌는데 성능이 안 좋을 때 모델, 후보, 최적화 제한을 분해할 수 있다.

예: 3개 운송 후보 중 당장 가치가 7인 C와 개별 가치가 0인 A,B가 있고 차량 2대가 있으며 A+B는 가치 20이다. 단독 상위 2개만 남기면 A,B 중 하나가 탈락한다. 아무리 정확한 결합 VFA라도 A+B를 고를 수 없다. 수치는 반례를 위한 임의 값이다. 실제 최적화에서는 비용과 실행 제약을 포함해야 한다.

Ulmer et al. (2019) §4는 계산 가능성을 위해 대기 행동을 제외하고 cheapest insertion으로 경로를 결정하는 등 가능한 행동을 제한하였다. 이 결과를 모든 투어와 대기 선택이 있는 TAKT의 보장으로 인용하면 잘못이다. https://justin-goodson.com/papers/OfflineOnlineStochasticRequests.pdf .

실험에서는 기준 후보에서 제거된 이유를 저장하고, 작은 판에서만 전체 후보를 열어 \(r_{\mathrm{prune}}\)을 검산한다. 대규모 판에서는 정확 최적값을 모를 경우 확대 후보 또는 별도 MIP/열거에서 찾은 개선 행동으로 하한 증거만 제시한다. 정확한 regret이라고 부르지 않는다.

### 3.4 낮은 RMSE, Bellman 오차, 안정적인 수렴이 좋은 정책을 보장하지 않는다

비용 최소화에서 \(Q^*(s,x)=c(s,x)+V^x(f(s,x))\), \(\hat Q=c+\hat V^x\)이다. 비용과 전이 정의가 정확하고 후보 내 균일오차가 \(|\hat Q-Q^*|\le\epsilon\)이라 가정한다. \(\hat x\)가 근사 최소점, \(x^*\)가 참 최소점이면

$$Q^*(s,\hat x)\le\hat Q(s,\hat x)+\epsilon\le\hat Q(s,x^*)+\epsilon\le Q^*(s,x^*)+2\epsilon.$$

두 행동의 실제 격차가 \(2\epsilon\) 이하이면 순위가 뒤집힐 수 있다. \(k\)번째 이벤트의 균일오차 \(\epsilon_k\)와 근사 행동 최적화 오차 \(\eta_k\ge0\)에 대해, 전체 행동집합과 유한 고정 결정 단계에서 위 부등식을 적용하고 기대값으로 망원경 합을 취하면 \(J(\hat\pi)-J^*\le\sum_k(2\epsilon_k+\eta_k)\). 후보 제한 시 별도 \(r_{\mathrm{prune}}\) 상계가 필요하다. 이 유도는 실제 TAKT에 균일오차가 작다는 주장이 아니다. \(\gamma=1\)인 유한기간에 무한기간 할인정리의 \(1/(1-\gamma)\)를 기계적으로 넣으면 안 된다. 할인 문제의 별도 근사 정리와 차이: Dimitri P. Bertsekas (2011), *Approximate policy iteration: a survey and some new methods*, Journal of Control Theory and Applications 9, 310–335, https://doi.org/10.1007/s11768-011-1005-3 .

합성 검산: 10,000개 비용 예측 가운데 9,999개의 오차가 0이고 병목 행동 하나의 오차가 100 비용단위라면 RMSE는 1이다. 해당 행동이 매우 중요하면 전체 평균 오차는 작아도 배차 결과가 나빠진다. 따라서 막힌 작지, 마감 직전, 마지막 결손 품목 및 희귀 경합 상태에서의 행동쌍 순위/비용 regret을 별도로 구한다.

Baird, Leemon (1995), *Residual Algorithms: Reinforcement Learning with Function Approximation*, ICML, 30–37은 표 기반에서는 수렴 성질이 있는 업데이트가 함수 근사로 이동하면 불안정해질 수 있는 반례를 제시한다. 안정적인 잔차경사 방식도 일부 조건에서 느리다는 단점이 있다. https://doi.org/10.1016/B978-1-55860-377-6.50013-X . Bertsekas (2011)는 정책 반복의 진동, 탐색, 특이성, 시뮬레이션 잡음 등의 조건을 검토한다. https://www.mit.edu/~dimitrib/Bertsekas_ApproximatePolicyIteration_2011.pdf .

우리 적용은 비용 학습의 부트스트랩 표적을

$$y_k=C_{k\to k+1}+\hat V_{k+1}(S_{k+1});\qquad
\delta_k=y_k-\hat V_k^x(S_k^x)$$

처럼 구성할 때 관찰되는 문제다. \(C\)는 다음 결정까지 실제 누적 비용, \(k\)는 결정 번호. 모델을 반복적으로 바꾸면 학습 대상도 변한다. Baird 반례는 특정 RL 업데이트의 반례이지 모든 PDS-ADP 및 유한기간 역방향 회귀가 발산한다는 정리는 아니다. 따라서 같은 데이터에 대해 완결된 trajectory 비용합 회귀와 부트스트랩 모델을 대조하고, 파라미터 변화, 비용 예측 범위, greedy 행동의 변화, 실제 held-out 비용을 기록한다. 수렴 판정만으로 정책을 승격하지 않는다.

### 3.5 기존 정책 로그만으로 새 행동의 가치를 학습하는 문제

Fujimoto, Scott; Meger, David; Precup, Doina (2019), *Off-Policy Deep Reinforcement Learning without Exploration*, ICML, PMLR 97, 2052–2062는 고정 데이터에서 현재 정책 분포와 데이터 분포가 어긋날 때 DQN/DDPG의 외삽 오차가 학습을 무력화할 수 있음을 실험했다. https://proceedings.mlr.press/v97/fujimoto19a.html . 이 결과의 직접 대상은 배치 RL이며 TAKT의 지도형 PDS 회귀가 반드시 실패한다는 뜻이 아니다.

우리의 행동 단위 \(x\)는 트럭 수량만이 아니라 운송 묶음 전체다. 데이터에서 발생하지 않은 묶음은 개별 투어가 각각 많이 기록되었더라도 공동 실행 결과가 식별되지 않을 수 있다. 같은 로그를 생성하지만 미관측 행동의 실제 비용만 다른 두 환경을 구성할 수 있으므로 로그만으로 정답을 보장하는 것은 불가능하다(자체 식별성 논증).

반증 지표(제안): 현재 관측 계층별 행동 지원율, 학습 자료와 시험 PDS 간 거리, 같은 후보에 대한 행동쌍 비용 추정 오차, 새로운 묶음에서의 실패율, fallback 비율. 지원율의 분모는 정책이 실제로 고려한 합법 후보 수다. 연속 특징의 정확 일치가 드물면 사전등록한 버킷으로 정의한다. 학습 시드에서만 합법적인 소규모 묶음 탐색을 실시하여 표본 밖 영역을 줄인다. 안전한 fallback을 두되 지원율 임계값의 일반 문헌 수치 **not found**.

### 3.6 유한 표본으로 최솟값을 고르면 선택 오차가 커진다

Smith, James E.; Winkler, Robert L. (2006), *The Optimizer’s Curse: Skepticism and Postdecision Surprise in Decision Analysis*, Management Science 52(3), 311–322는 대안의 가치 추정량이 개별적으로 불편향이어도 최적화에 의해 선택된 대안의 추정값이 낙관적으로 편향될 수 있음을 보였다. https://doi.org/10.1287/mnsc.1050.0451 .

비용 최소화에서 각 후보의 불편향 추정 \(\hat Q_i\)가 있을 때

$$E[\min_i\hat Q_i]\le \min_i E[\hat Q_i]=\min_i Q_i.$$

첫 부등식은 각 후보에 대해 표본별 최소값이 이하라는 데서 나온다. 동일 시나리오 사용으로 잡음 상관을 높이면 대안 차이의 분산이 낮아질 수 있지만 자동 보장은 아니다. 후보 개수 증가가 항상 성능 향상이라는 결론도 아니다. 예시: 두 대안의 실제 비용이 모두 100이며 추정 오차가 독립적으로 \(\pm10\) (각 1/2)라면 최솟값의 기대치는 95다. 실제 기대비용은 여전히 100이다. 자체 계산 예시.

특히 BOM 결합항으로 후보 수를 크게 늘리면 학습 VFA가 낙관적인 희귀 후보를 고를 가능성을 점검해야 한다. 동일 후보를 고르는 데 쓰인 시나리오가 아닌 독립 감사 시나리오에서 승자 비용을 재평가한다. 탐색 예산과 감사 예산을 명시한다. 실제 배포 정책은 감사용 미래 경로를 참조할 수 없다.

## 4. (c) 보고된 부정·무효·순위 역전 수치와 적용 경계

### 4.1 동적 차량경로 정책 비교: 큰 판에서 선형 근사가 신경망을 앞섰다

Fabian Akkerman, Martijn Mes, Willem van Jaarsveld (2025; online 2024), *A comparison of reinforcement learning policies for dynamic vehicle routing problems with stochastic customer requests*, Computers & Industrial Engineering 200, 110747. https://doi.org/10.1016/j.cie.2024.110747 ; 공개 출판 PDF(CC BY) https://research.tue.nl/files/351367438/1-s2.0-S0360835224008696-main.pdf .

원문 §6/Table 5의 SAVE는 해당 설정의 myopic 정책 대비 비용 절감률(양수면 비용 감소)이다. 500 결정 단계, 10,000 반복 평가를 보고했다. LVFA=선형 가치근사, LPFA=선형 정책근사, NNVFA=신경망 가치근사, NNPFA=신경망 정책근사. \(\phi\) 표기된 신경망과 표기 없는 신경망은 특징 입력이 다르므로 섞지 않는다.

| 원문 Table 5의 선택된 행 | LVFA | LPFA | NNVFA(상태 입력) | NNPFA(상태 입력) | PPO |
|---|---:|---:|---:|---:|---:|
| 1-step | 10.8% | 6.2% | 11.4% | 25.6% | 11.6% |
| Assignment | 2.6% | 3.4% | 4.1% | 13.9% | 3.6% |
| Assignment 20×20, 10대 | 28.6% | 25.8% | 14.3% | 20.9% | -0.3% |
| Assignment 50×50, 50대 | 31.6% | 29.8% | 18.5% | 24.2% | -4.5% |

같은 문제라도 행동 공간/규모가 달라지면 우열이 역전되었다. 특히 신경망 VFA의 개선율이 50×50에서 선형 VFA보다 13.1%p 낮았다(31.6−18.5, 표의 직접 계산). PPO의 음의 절감은 myopic 대비 악화다. 이를 PDS-ADP 자체가 실패한 수치로 해석하지 않는다.

§6.3 자동창고(AS/RS) 로봇의 낮은 수요 강도에서 LVFA는 27.3%, LPFA 25.3%, NNPFA 25.5%, PPO 19.1% 절감을 보고하였다. 반대로 High Uniform Demand에서는 로봇과 입출고 지점이 계속 작업/대기열을 가진 조건으로, 어느 정책도 기준보다 유의하게 낫지 않았다고 보고하였다. 이는 **무효 결과(null result)**이지 모든 정책이 같다는 통계적 증명은 아니다.

§6.1에서 보고한 학습 소요는 LVFA 약 8분, LPFA 약 4분, NNVFA 약 1시간(3노드), NNPFA 약 9시간(3노드); 추론은 모두 1초 미만이다. 저자 부록 E의 하드웨어와 병렬화가 다르므로 단일 머신 비용으로 변환하지 않는다. TAKT의 학습·추론 시간 범위는 **not found**.

해석: 동적 이동 자원에 학습을 쓰는 근거인 동시에, 특정 VFA 우월성·신경망 우월성·고부하에서의 개선 가능성을 일반화하면 안 된다는 비교 실험이다. AS/RS의 포화 조건은 TAKT의 차량 가용 부족을 시험할 이유지만, 그 결과가 공장 물류에서 그대로 재현되지는 않는다.

### 4.2 롤아웃 보장의 실제 실패: 표본이 적을 때 후퇴

Marlin W. Ulmer, Justin C. Goodson, Dirk C. Mattfeld, Marco Hennig (2019; online 2018), *Offline–Online Approximate Dynamic Programming for Dynamic Vehicle Routing with Stochastic Requests*, Transportation Science 53(1), 185–202. https://doi.org/10.1287/trsc.2017.0767 ; 저자 원고(2017-04-04) https://justin-goodson.com/papers/OfflineOnlineStochasticRequests.pdf .

§4.3 Proposition 1은 결정적 VFA 행동 규칙이 순차 일관성을 만족함을 보인다. 보장에는 정확한 기대 미래 보상 계산이 필요하다고 원문이 설명한다. 비용 최소화로 다시 쓰면, 기준 정책 \(\pi_b\)의 이후 비용을 정확하게 평가하고 해당 기준 행동도 비교하면

$$Q^{\pi_b}(s,x)=E[c(s,x,W)+V^{\pi_b}(S')],\quad
\pi_r(s)=\arg\min_{x\in\mathcal X(s)} Q^{\pi_b}(s,x).$$

따라서 \(Q^{\pi_b}(s,\pi_r(s))\le V^{\pi_b}(s)\)이고 유한기간 역방향 논증으로 기대비용의 비악화가 성립한다(동일 모형·제약, 정확 평가, 정책의 순차 일관성). 유한 표본, 불완전 탐색 또는 다른 비용 목표에서 이 보장을 주장할 수 없다.

저자 원고 Table 4, 대형 서비스 지역·두 군집·높은 도착률, 250 실현의 평균 보상(서비스된 늦게 공개된 요청 수):

| 오프라인 AVI 반복 | 기본 정책(롤아웃 없음) | 온라인 2회 | 온라인 4회 | 온라인 16회 | 온라인 128회 |
|---:|---:|---:|---:|---:|---:|
| 0(myopic) | 47.7 | 46.0 | 47.2 | 50.5 | 52.0 |
| 100,000 | 49.4 | 47.4 | 48.6 | 51.0 | 52.3 |
| 5,000,000 | 50.1 | 48.5 | 49.5 | 51.7 | 52.7 |

2~4회 표본의 여러 설정에서 기본 정책보다 결과가 낮았다. 학습을 5백만 번 한 경우에도 온라인 2회의 평균 보상은 48.5로 기본 50.1보다 낮다. 상대 하락률은 약 3.19%(1.6/50.1, 직접 계산). 개별 신뢰구간을 검증하지 못했으므로 통계적 유의 하락으로 단정하지 않는다.

같은 저자 원고 Table 3에서 두 군집·대형 지역·높은 도착률의 시간 VFA와 myopic은 평균 최대 CPU 시간이 각각 0.1초인 반면, 시간 VFA 기반 롤아웃은 247.1초, 공간 VFA 기반 롤아웃은 74,884.9초였다. Table 4의 가장 높은 보상 설정은 특정 결정에서 1,864 CPU초를 요구할 수 있다고 저자들이 명시한다. CPU 시간은 실제 벽시계 시간과 동일하지 않으며 2017 원고의 알고리즘/하드웨어에 의존한다. 원문 출처 동일: https://justin-goodson.com/papers/OfflineOnlineStochasticRequests.pdf .

TAKT 적용: 30초 물리 틱에 맞춰 무조건 16회 롤아웃이면 된다는 결론은 틀리다. 우리 엔진의 결정 SLA, 분기 복원 비용, 행동 수, 상보 효과의 분산을 먼저 계측해야 한다. 표본 수별 역전율과 p95/p99/최대 wall-clock을 동시에 보고한다.

### 4.3 시간·비용 예산이 맞으면 비학습 시나리오 기반 정책도 경쟁한다

Leon Lan, Jasper M. H. van Doorn, Niels A. Wouda, Arpan Rijal, Sandjai Bhulai (2024), *An Iterative Sample Scenario Approach for the Dynamic Dispatch Waves Problem*, Transportation Science 58(4), 726–740. https://doi.org/10.1287/trsc.2023.0111 ; 공개 열람 원문 https://pure.rug.nl/ws/files/1096038946/lan-et-al-2024-an-iterative-sample-scenario-approach-for-the-dynamic-dispatch-waves-problem.pdf .

ICD(iterative conditional dispatch)는 미래 주문을 여러 시나리오로 표본추출하고 각 시나리오의 경로 해에서 지금 보낼 주문/보류할 주문을 반복 분류한다. 해당 연구는 당일 배송의 총 경로 비용 최소화 및 정시 서비스 제약으로, BOM과 차량 자원 가치함수를 직접 학습하지 않는 비교 방법이다.

원문 §6/Table 2, hindsight를 PyVRP로 휴리스틱하게 계산한 비용 대비 평균 퍼센트 격차(작을수록 좋음):

| 전체 기대 요청 수 | rolling horizon(RH) | DSHH | ICD-Hamming | ICD-double |
|---:|---:|---:|---:|---:|
| 300 | 12.58% | 10.57% | 9.93% | 10.03% |
| 450 | 11.12% | 9.61% | 9.36% | 8.96% |
| 600 | 9.58% | 8.76% | 8.83% | 8.05% |

원문에서 36개 문제 유형 중 ICD-double의 우위가 다른 모든 방법 대비 보정된 짝별 t-test로 유의한 것은 14개였다. 이는 나머지 22개에서 모든 방법이 동등함이 증명됐다는 뜻이 아니다. Table 2에서는 300 요청에서 Hamming이 double보다 평균 격차가 작다. 단일 CPU 스레드의 시간 예산과 600초 hindsight 계산에 의존하며, 정시 제약 중심 목적을 TAKT 총비용과 동일시할 수 없다. 해당 연구는 경쟁 대회의 학습 기반 우승 방법에 근접했지 그것을 모든 경우에 이겼다고 주장하지 않는다.

대회 공식 보고서: Wouter Kool, Laurens Bliek, Danilo Numeroso, Yingqian Zhang, Tom Catshoek, Kevin Tierney, Thibaut Vidal, Joaquim Gromicho (2022), *The EURO Meets NeurIPS 2022 Vehicle Routing Competition*, NeurIPS 2022 Competitions Track, PMLR 220, 35–49. https://proceedings.mlr.press/v220/kool23a.html . 고전 VRPTW와 동적 요청 문제를 동일 대회에서 비교했으며 OR·ML 혼합 방법이 여러 상위 결과에 기여했다. 이는 VFA를 쓰지 않아도 경쟁력 있는 기준 정책을 반드시 준비해야 한다는 인접 근거이다.

### 4.4 조건부로 반대 결론이 성립하는 범위

| 조건(우리 가설 또는 문헌의 조건 명시) | 복잡한 PDS-VFA 대신 고려할 접근 | 왜 반대 결론이 가능할까 |
|---|---|---|
| 대부분의 합법 선택이 이미 강제되거나 하나만 존재 | 기존 정책, 빠른 명시적 규칙 | 실제 행동 공간이 singleton이면 어떤 가치모형도 결과를 바꾸지 못한다(정의). |
| 포화 수요에서 기다리기·재배치 같은 유연성의 가치가 작음 | 선형/기존 정책 | Akkerman et al.의 AS/RS 고수요 null 관측, https://doi.org/10.1016/j.cie.2024.110747 |
| 복잡한 모델보다 선형 특징이 충분하고 표본/계산이 비쌈 | 선형 VFA | 규모별 순위 역전, 동일 논문 Table 5 |
| 불확실성을 포함한 짧은 계획이 충분히 좋은 후보를 생성 | rolling horizon/ICD형 비교 | Lan et al., https://doi.org/10.1287/trsc.2023.0111 |
| 희귀 상태의 미래 비용을 표본 2~4회로 최솟값 선택 | 기존 결정적 정책, 독립 검증 또는 더 나은 표본 배분 | Ulmer et al. Table 4, https://doi.org/10.1287/trsc.2017.0767 ; Smith & Winkler, https://doi.org/10.1287/mnsc.1050.0451 |
| 공통 부품 할당 규칙이 이미 잘 맞는 제한된 ATO 구조 | 독립 base-stock + 적절한 할당을 기준으로 검증 | Lu et al., https://doi.org/10.1287/opre.1090.0785 |

우리 판의 기대 개선율, 훈련 반복 수, 신경망 크기, 차량 수별 손익분기점, 최소 롤아웃 수, 도크 상관계수 및 위험 계수: **not found**. 위 보고 범위를 TAKT의 0~31.6% 개선 가능 범위로 옮기지 않는다.

## 5. 말기 장부가 정책을 타락시키는 방식 — 교정도 완결된 해법은 아니다

Pardo et al. (2018)은 진짜 유한기간 문제의 시간 제한과 연속 문제를 잘라 학습하는 인위적 제한을 구별한다. 전자에는 남은 시간이 상태의 일부이며, 후자는 절단 지점에서 가치로 bootstrap해야 한다. https://proceedings.mlr.press/v80/pardo18a.html .

사용자 장부에서 \(C_j\)는 작지 \(j\)의 완료 틱, \(d_j\)는 마감 틱, \(q_j\)는 수량, \(r_j\)는 비용/(수량·틱) 단가, \(H\)는 종료 틱이다. 원래 비용과 누적 지각 비용의 관계를 기존 총론에 따라 검사한다.

$$L_{\rm old}(H)=\sum_{j:C_j\le H}r_jq_j(C_j-d_j)_+,$$
$$L_{\rm accr}(H)=L_{\rm old}(H)+\sum_{j\in O_H}r_jq_j(H-d_j)_+.$$

\(O_H\)는 종료 시 이미 릴리스되어 미완료인 작지 집합이며 취소/부분 완료 회계는 기존 엔진 규칙으로 고정한다. 이는 주어진 장부로부터의 대수적 교정이며 미래 지각분 전체의 가격은 아니다. 공개 사용자 장부 URL **not found**.

**새로운 반증:** 누적 지각까지 교정해도 종료 후 조립 가능성 차이는 남는다. 다음 합성 사례에서 종료 시각 \(H=100\), 마감 90, 두 정책 모두 동일한 미완료 작지 1개, 단가×수량=1 비용/틱이라고 하자. P는 마지막 부품이 101에 도착하여 102에 완료되고 Q는 도착이 200이라 201에 완료된다. 종료까지의 누적 지각은 둘 다 10이다. 실제 끝까지 추적한 지각비용은 12와 111로 99 차이가 난다(다른 비용은 생략). 종료 시 kit와 남은 운송 시간의 가치가 누락되는 문제다. 반대로 진짜 8.6일 계약이 목적이라면 종료 이후 비용을 무조건 추가하는 것도 목적 변경이다.

세 평가 관점을 분리한다:

1. 기존 장부 \(J_{\rm old}\): 기존 점수와의 호환.
2. 누적 지각 포함 \(J_{\rm accr}\): 종료 이전 이미 발생한 지각 부담.
3. 별도 계속운영/청산 평가 \(J_{\rm ext}\): 정해진 이후 정책과 외생 경로에서 추가 구간의 비용까지 보고. 종료 후 신규 주문 허용 여부, 미완료 작지 집합, 연장 길이/종료 규칙을 사전에 고정한다.

계속운영과 청산은 서로 다른 목적이며 연장 비용에 이미 계상한 지각을 중복 가산하면 안 된다. 평가 목적이 다르므로 세 값 중 가장 유리한 것을 골라 승격하지 않는다. 같은 정책 비교에서 인위적으로 종료점을 옮겼을 때 순위가 크게 뒤집히는지 보고하되 정시율 분모도 달라질 수 있음을 명시한다.

또한 정지 비용과 지각 비용이 같은 사건의 서로 다른 경제적 손실인지 실제 엔진의 단가 정의를 확인해야 한다. 둘을 더하는 것이 현실에서 정당한지에 관한 공개 OEM 비용 감사 자료는 **not found**. 이번 과제는 단가 개정을 요구하지 않으므로 기존 비용을 유지하고 민감도 진단만 제안한다.

## 6. (d) 재현 자료·접근 조건: 실패 사례도 다시 돌릴 수 있게

| 신규 참고 자료 | 접근/라이선스 확인 | 검증할 항목 | 적용하지 못하는 범위 |
|---|---|---|---|
| Akkerman et al. 비교 코드 https://github.com/frakkerman/dynamic_vrp_rl | 공개 README: MIT, C++20, DynaPlex 서브모듈 포함; https://github.com/frakkerman/dynamic_vrp_rl/blob/main/README.md | 모델 종류·격자 규모·수요 강도별 순위 역전과 null 결과 재현 | BOM/공장 생산 장부 미포함; 서브모듈 별도 조건과 데이터 파일별 라이선스 확인 필요 |
| EURO–NeurIPS quickstart https://github.com/ortec/euro-neurips-vrp-2022-quickstart | README: 코드 MIT, instances 데이터 CC BY-NC 4.0 (https://creativecommons.org/licenses/by-nc/4.0/); 공식 https://ortec.github.io/euro-neurips-vrp-2022/ | 숨긴 문제, 동적 공개 주문, 실제 평가 controller, 기존 최적화 baseline | 상업 목적 데이터 사용은 NC 조건 때문에 별도 허락 검토 필요. 조립 자재 공동 충족 아님 |
| Lan et al. ICD https://github.com/leonlan/dynamic-dispatch-waves | 논문 §6에서 공개 Python 코드 MIT라고 명시. https://doi.org/10.1287/trsc.2023.0111 | 짧은 선행 탐색을 학습 없는 강한 기준으로 구현 | 종속 솔버/인스턴스 데이터 조건 별도 확인; TAKT 통합 아님 |
| Ulmer et al. 저자 원고 https://justin-goodson.com/papers/OfflineOnlineStochasticRequests.pdf | 공개 열람; 논문 실험 코드 및 원시 랜덤 시나리오의 별도 공개 라이선스 **not found** | Table 4의 2~4 표본 후퇴, 충분 표본과 시간 절충 | 원 저자 실험의 완전 재실행은 확인하지 않음 |
| Agarwal et al. 통계 방법 https://github.com/google-research/rliable | 공개 코드 링크가 NeurIPS 논문에 제시됨, 코드 라이선스 원문 별도 확인 **not found**; https://agarwl.github.io/rliable/ | 훈련 시드 및 평가 시드 분리, 불확실성·분포 보고 | Atari/RL 결과를 자동차 물류 개선율로 옮길 수 없음 |

모든 공개 저장소의 실행 환경/의존성 설치, 파일 단위 라이선스 검토 및 실험 재실행은 이번 조사의 범위 밖이다. 따라서 재현 성공이라고 표기하지 않는다. OEM이 공개한 공장별 BOM, 작지별 납기, 운송 예약 및 도크 타임라인과 동일한 비용 장부를 포함하는 이 과제 전용 공통 데이터/실행 구현: **not found**.

## 7. (e) 기존 Q116 실험을 더 강하게 반증하는 사전등록 계획

기존 보고서에는 A0 기존 정책, A1 단기 탐색, A2 분리형, A3 결합형, 소형 판과 held-out 판, 계약이 있다. 아래는 그 실험을 대체하지 않고 실패 원인을 분리하는 추가 팔/시험이다. 명칭 C는 critic용 실험 팔이다. 비용/OTIF 마진과 시드 수는 확정 계약이 있으면 그 계약을 따르며, 아래 예시는 독립적으로 확정되지 않았다.

### 7.1 평가 팔

| 팔 | 구현 | 반증 대상 |
|---|---|---|
| C0 | 봉인된 기존 정책 | 기준 |
| C1 | 결합 가용성의 짧은 규칙 기반 점수 + 공동 합법 투어 최적화, 학습 없음 | 학습 자체의 부가가치 |
| C2 | 선형/구간선형 차량 + BOM VFA, 기존 후보 | 복잡한 모델 필요성 |
| C3 | 비선형 결합 VFA, C2와 동일 정보/후보 | 비선형 모델 부가가치 |
| C4 | C3 + 소형 판에서만 후보 완전 열거, 대형 판에서는 사전등록한 확대 후보 | 후보 누락 vs 순위 오차 |
| C5 | C1 또는 C0 기준의 표본 롤아웃/시나리오 계획; 같은 wall-clock 한도 | 학습 없이 경쟁 가능한 정책인지 |
| C6 | 정확 소형 비예견적 DP 및 별도 완전정보 oracle | 정보 격차·최적성 진단 전용 |

C1과 C5의 정책은 동일한 법규, 출고 재고, 용량, 도크 및 행동 제약을 사용한다. C3의 의사결정 총 wall-clock 예산을 더 늘리거나 더 많은 후보를 평가한다면 별도의 비교로 명시한다. 완전 탐색 C4/C6의 비용과 성과는 배포 가능한 수치와 분리한다. 방법적 근거: https://doi.org/10.1016/j.cie.2024.110747 ; https://doi.org/10.1287/trsc.2023.0111 ; https://doi.org/10.1287/opre.1090.0796 .

### 7.2 작은 판의 공격적 정답 시험

(제안) 2~3공장, 1~3차량, 2~3부품, 소수의 정수 수량, 4~12 결정 단계, 2~3개의 명시된 외생 분기인 합성 판을 작성한다. 전수 행동과 확률 분기 열거가 가능할 때만 정확 DP라고 부른다. 범위는 구현 시작 후보일 뿐 산업 수치가 아니다. 최적 비용의 기준은 비예견적 Bellman 역산이다. 정확한 상태/행동/사건 표와 의사결정 시점, 동률 처리, 비용을 fixture로 함께 버전 관리한다.

| 테스트 ID | 상태/변경 | 예상되는 실패 신호 |
|---|---|---|
| F01 | §2.1 미래 경로 교체, 동일 현재 관측 | 즉시 선택 행동 또는 값 변화 → 누출 |
| F02 | §2.2 평균 ETA 동일, 마지막 부족 품목 교체 | 상태 해시가 같고 참 행동 순위가 반대 → 특징 불충분 |
| F03 | §2.3 주변분포 고정, 동시 도착 상관만 변경 | 독립 ETA 기반 정책이 공동 가용 확률을 잘못 계산 |
| F04 | §3.2 공유 도크 및 공통 부품 경쟁 | 양의 결합항 제약이 손해인 동시 투어 선택 |
| F05 | §3.3 단독 상위 후보 pruning | \(r_{\rm prune}>0\); 완전 후보에서만 회복 |
| F06 | \(H-t\)만 변화, 1/100틱 | 시간 없는 모델의 동일 값 또는 잘못된 행동 |
| F07 | 종료 직전 완료/미완료와 종료 후 비용 §5 | 장부별 순위 반전; 부정 목적 탐지 |
| F08 | 외생 사건 없는 결정적 충분 재고/차량 사례 | C2/C3 복잡성의 이익이 없거나 계산비만 증가 |
| F09 | 2개 동률 비용 후보, ±10 추정오차 | 선택된 예측비용 95 vs 실제 100의 합성 검산 |
| F10 | 후보 최적화 timeout, 기준 행동은 항상 가능 | 기존 행동이 빠지거나 불법 행동 실행 → 무효 |

특히 F02의 경우 두 상태의 정답 차이뿐 아니라 동일 \(\phi\)에서 각 후보를 선택한 regret을 같이 저장한다. F03의 결합확률은 0과 0.5가 정답이다. F08은 학습을 지지하지 않는 음성 대조군이다. F09는 최적화 저주를 재현하는 통계 단위 테스트이며, F10은 성능보다 안전성을 먼저 판정한다. 합성 fixture를 실제 프로젝트 판의 개선 근거로 세지 않는다.

### 7.3 대형 판의 스트레스: 기존 held-out 분할을 보존

총론의 판·시드 분할을 변경하지 않는다. 예를 들어 Leipzig 훈련, Leipzig 신규 시드, Asan/Spartanburg 미학습 판을 이미 지정했다면 그 선언을 유지한다. 아직 지정되지 않았다면 Leipzig/나머지 판의 학습·개발·시험 명단을 먼저 봉인한다. 사용자가 실제로 확정한 분할 상태는 **not found**(코드 감사하지 않음). 새 정책을 고르는 데 시험 판 결과를 재사용하지 않는다.

추가 스트레스 조건은 개발 판에서 임계값을 정하고 시험 판에서는 변경 없이 실행한다:

- **포화/여유**: 기존 차량 수와 이미 정의된 차량 가용 수준으로 층화. 수요량 변화와 차량 수 변화를 동시에 섞지 않는다.
- **상보성 약화 대조**: 소형 판에서 단독 입력 배치 또는 다른 부품이 항상 충분한 경우를 따로 둔다. 복잡한 결합항이 반드시 이겨야 하는 것은 아니다.
- **상보성 강화**: 마지막 결손 부품 비율·ETA 지연 상관·공유 도크 병목을 제어한 별도 판.
- **분포 이동**: 미래 수요 강도, 이동시간 분산, 상류 생산 지연을 각 축에서 변경; 정책에 공개된 정보와 실제 생성 분포의 차이를 기록.
- **시간 예산**: 후보 수 고정 후 rollout 표본 2/4/8/16 등의 예시, 또는 동일 wall-clock 안에서 동적으로 표본 배분. 실제 SLA와 표본 범위는 실측 후 사전등록한다.
- **말기 목적**: 원래 H의 장부와 누적 지각 장부는 항상 병기하고 사전 지정한 별도 연장 평가를 실시.

부하가 높다는 이유만으로 ADP를 폐기하지 않는다. 포화 상태에서도 다른 차량·부품 간 선택 기회가 존재할 수 있다. 반대로 자유 차량이 많다는 사실만으로 ADP가 개선한다고 가정하지 않는다. 다음 결정까지 선택 가능한 행동 수와 실제 선택 변경 빈도를 계측하여 기회가 있는지부터 검증한다. 근거: Akkerman et al. §6.3, https://doi.org/10.1016/j.cie.2024.110747 .

### 7.4 통계: 난수 짝만 맞추면 재현성이 확보되는 것은 아니다

Agarwal, Rishabh; Schwarzer, Max; Castro, Pablo Samuel; Courville, Aaron; Bellemare, Marc G. (2021), *Deep Reinforcement Learning at the Edge of the Statistical Precipice*, NeurIPS 34는 소수 훈련 반복으로 얻은 점 추정이 순위 판단을 왜곡한 사례를 재평가하고, 불확실성 구간 및 분포 보고를 제안하였다. https://papers.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; 저자 해설 https://research.google/blog/rliable-towards-reliable-evaluation-reporting-in-reinforcement-learning/ .

우리 데이터에는 두 독립 변동 원인이 있다. 학습 반복 \(m\)과 시험 외생 시드 \(i\)를 구별한다.

$$D_{mi}=J_{\rm accr}(\pi_{\theta_m},\omega_i)-J_{\rm accr}(\pi_0,\omega_i).$$

\(D\)의 단위는 비용/실행. 학습 결과의 변동까지 주장할 때 동일 모델을 30개 환경 시드에서 평가한 것을 독립 학습 30회라고 세면 안 된다. 같은 학습 시드에서 튜닝한 후보들을 시험 시드로 고르면 시험이 오염된다. 학습 시드·판·비교 시드를 봉인하고, 교차된 \(m,i\) 설계에서는 같은 학습 모델과 같은 시험 시드로 유발되는 의존성을 고려한 구간 추정을 사용한다(제안: 두 축 재표본화 또는 계층적 모형). 한 고정 모델에 대한 환경 일반화만 검증하는 경우에는 그 제한을 적는다. 실제 필요한 독립 훈련 수와 검정력은 **not found**.

짝별 비용의 1차 비교, OTIF 비열등 조건 및 안전조건은 기존 총론의 계약을 유지한다. 신뢰구간이 0을 포함한다고 동등성을 선언할 수 없다. 최소 실용 효과 \(\delta>0\)를 먼저 정한 뒤 비용차 평균의 구간이 \([-\delta,\delta]\) 안에 전부 들어오는지 등 사전에 정한 동등성 절차를 사용한다. 다수 팔/판/스트레스에서 우승한 것만 보고하지 않는다. Lan et al. §6은 다중 비교에서 Bonferroni 보정을 사용한 실제 예이다. https://doi.org/10.1287/trsc.2023.0111 .

### 7.5 배포 효과를 무효화하는 사전 판정

다음은 판정 제안이며, 원래 사용자의 확정 계약이 우선한다. 효과의 절대 임계값을 새로 확정하지 않는다. \(J\)는 지정된 1차 장부, \(D=J_C-J_{\rm baseline}\); \(L_D,U_D\)는 사전에 정한 평균 짝차 신뢰구간의 하한/상한이다.

| 관측 | 판정 |
|---|---|
| 미래 누출, 불법 예약, 중복 재고, 비용 이중계상, 기준 행동 제거 | 실험 무효. 정책 비교 이전의 구현 결함 |
| 정확 소형 판에서 \(r_{\rm prune}>0\)가 대부분의 손실을 설명 | VFA 추가 학습 대신 후보 생성기 수정 |
| 정확 소형 판에서 후보 충분하지만 \(r_{\rm rank}\)가 큰 상태가 지속 | 선택한 특징/가치근사 또는 학습법 기각 |
| C3와 C2의 차이가 실용 동등성 범위에 들어가고 C3의 비용/연산량만 증가 | 비선형 모델의 부가가치 가설 기각 |
| C5가 C3와 같거나 우수한 경제성/서비스와 SLA를 충족 | 복잡한 학습이 필요하다는 가설 기각; 비교 계약으로 판정 |
| held-out 판에서 \(L_D>0\)이고 비용/서비스 계약 실패 | 그 판의 우월성 반증; 전 판 공통 배포 금지 |
| \(U_D\)가 사전등록한 개선 마진보다 작지 않음, 열등성도 입증 안 됨 | 우월성 미입증; 보류. null과 동등성을 구별 |
| 원래 장부에서만 이기고 누적 지각/연장 평가에서 반대로 악화 | 목적 취약점 의심; 원인 분석 및 승격 보류 |
| p95/p99, timeout 또는 fallback이 사전 SLA를 위반 | 현재 구현 배포 가설 기각. 방법 자체의 불가능 증명은 아님 |
| 모든 조건에서 차이가 없으나 표본이 적어 구간이 넓음 | 증거 부족. 우월/열등/동등 모두 확정 금지 |

기존 총론에서 예시로 둔 비용 -1%, OTIF -0.5%p 등의 문턱이 실제 사용자 승인값이라는 근거는 **not found**. 이 보고서는 임의 숫자를 승격 기준으로 확정하지 않는다.

### 7.6 재현 실행 절차와 추가 로그

~~~text
seal board/engine/candidate/ledger versions and existing judging contract
run exact synthetic F01-F10; record complete feasible-action table
if information/ledger/legal test fails: invalidate, do not train
freeze C0-C6 action definitions and runtime/fallback contract
train C2/C3 using development seeds only; repeat training seeds if claiming robustness
select parameters on development data; freeze model hashes
for held-out board and environment seed:
    generate exogenous stream(s) without exposing future outcomes to policy
    replay each arm with matched exogenous events and identical initial state
    record selected actions, candidate rejection reasons, policy runtime and fallback
    log old/accrued ledger, OTIF, unfinished orders, and prescribed extended evaluation
    audit selected-action predictions using independent audit scenarios, not policy inputs
aggregate per-board paired differences; separate training/environment randomness
report all arms and all failures, including null results
apply the pre-registered contract without selecting a favorable metric afterward
~~~

추가 로그 제안: observed_state_hash, full_snapshot_hash(정책 입력 금지), remaining_ticks, candidate_origin, removed_candidate_reason, chosen_bundle_id, exact_or_audit_best_candidate_id, r_prune, r_rank, value_estimate, audited_value_estimate, scenario_count, scenario_seed_domain, training_seed, policy_hash, timeout_ms, fallback_reason, shared_dock_conflict, kit_ready_joint_prob, completed_order_ids, accrued_unclosed_late, extended_ledger, per-board paired metrics. 정확 해가 없으면 regret 필드는 null로 기록하고 감사 추정값은 다른 필드로 유지한다. 관측 및 저장 스냅샷 해시가 동일해야 한다는 뜻이 아니라 각각 고정한 스키마에서 같은 관측이면 정책 행동이 같아야 한다는 뜻이다. 실제 엔진 필드명과 연결 API는 **not found**(코드 미검증).

## 8. 결론: 반대 증거의 무게와 남은 연구 공백

직접 관련 문헌에서 확인된 것은 (i) 여러 자원 및 여러 기간 이동의 표준 분리 근사에 대한 경고, (ii) 동적 차량경로의 알고리즘 우열이 규모에 따라 뒤집히고 높은 수요 조건에서 학습 우위가 확인되지 않은 실험, (iii) 낮은 표본의 롤아웃이 기존 정책에 못 미친 실험, (iv) 비학습 시나리오 계획이 강한 비교군이 될 수 있다는 사례다. 이와 별개로 수학적 반례와 일반 RL/통계 연구는 정보 누출, 상태 별칭, 표본 밖 외삽, 목표 오정의, 선택 편향을 설명한다.

자동차 인바운드 공장의 상보적 BOM과 동일한 지각 장부로 독립 재현한 정량 실패율·성공률, 원 보고서의 코드나 데이터가 재실행되지 않는다는 직접 증거, 판별 최적 VFA 구조, 특정 학습 횟수나 현장 파라미터 범위, 실제 OEM 장부 비용 단가의 검증 자료는 **not found**. 공개 자료의 라이선스는 표에 명시한 범위만 확인했으며, PDF 화면 캡처 실패로 표는 원문 텍스트로 읽었다. 합성 반례는 직접 계산한 구성이지 공개 현장 실험이 아니다. 사용자 지시 없이 정한 C0~C6 팔, F01~F10 fixture, 세 가지 장부 진단, 후보 분해 및 감사 방법은 아직 채택 사양이 아니며 실제 구현·실행 결과가 아니다.

이 시각의 결론은 ADP를 포기하자는 것이 아니라 **단순 정책이 이기는 조건을 보존하고, 결합형 VFA가 정말 필요한 상태와 후보 및 정보 구조를 먼저 증명한 뒤에만 승격하자**는 것이다.

## 9. 이 시각이 우리 사례에서 바꾸는 것 → 근거

| 변경할 판단/검증 | 근거 URL |
|---|---|
| 분리형·양의 결합항을 보편 가정하지 않고 음/양 상호작용·후보 누락 regret을 검산 | https://people.orie.cornell.edu/huseyin/publications/tutorial_powell_topaloglu_2.pdf ; https://doi.org/10.1287/opre.1090.0785 ; §3 자체 반례 |
| 신경망 VFA를 기본 승자로 두지 않고 선형 및 고부하 null 대조군을 유지 | https://doi.org/10.1016/j.cie.2024.110747 ; https://research.tue.nl/files/351367438/1-s2.0-S0360835224008696-main.pdf |
| 적은 표본 롤아웃과 선택 편향을 별도 반증; wall-clock 예산을 실제 평가에 포함 | https://doi.org/10.1287/trsc.2017.0767 ; https://justin-goodson.com/papers/OfflineOnlineStochasticRequests.pdf ; https://doi.org/10.1287/mnsc.1050.0451 |
| 강한 비학습 시나리오/rolling horizon 비교 팔을 반드시 둠 | https://doi.org/10.1287/trsc.2023.0111 ; https://proceedings.mlr.press/v220/kool23a.html |
| 완전정보 oracle은 진단 하계로만 분리, 정책 미래 정보 누출 검사 | https://doi.org/10.1287/opre.1090.0796 |
| 남은 시간·공동 도착 분포를 검사하고 기존·누적·연장 장부 구별 | https://proceedings.mlr.press/v80/pardo18a.html ; 사용자 장부 정의와 §2/§5 자체 계산(공개 URL 없음) |
| 로그 밖 새 묶음에 대한 예측을 감사하고 부트스트랩 수렴과 실제 정책 결과를 분리 | https://proceedings.mlr.press/v97/fujimoto19a.html ; https://doi.org/10.1016/B978-1-55860-377-6.50013-X ; https://doi.org/10.1007/s11768-011-1005-3 |
| 시험 시드와 학습 시드를 구별하고 모든 판/실패/무효 결과를 공개 | https://papers.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; https://doi.org/10.1287/trsc.2023.0111 |
