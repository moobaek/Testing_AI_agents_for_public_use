---
id: F103-webgpt
question_id: F103
domain: factory-sim
source: webgpt
title: 피시본 가지에서 서로 바꿔 쓸 수 있는 레버의 검증
origin: research-loop/context/files/01-FACTORY-SIM-BRIEF.md — 군집 내부 레버 대체 가능 가정
---
# F103 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F103 연구보고서 — 피시본 가지에 속한 레버의 상호 대체 가능성을 어떻게 검증할 것인가

- 조사일: 2026-11-28
- 대상: TAKT 반도체 공장 시뮬레이터 / AMS
- 조사 방법: 일반 채팅에서 직접 웹 검색. 품질관리 기관의 정의, 인과추론, 실험설계, 다변량 공정제어, 시뮬레이션 비교, 동등성 검정, 공개 실험 데이터의 원문·저자 제공 문서 중심으로 교차 확인. 검색어는 fishbone cause effect, intervention equivalence, action redundancy, paired TOST, common random numbers, quadruple tank, causal chamber, Tennessee Eastman, semiconductor controlled interventions 등. 체계적 문헌고찰이나 전체 데이터베이스 전수 검색은 아님.
- 표기: **확립** = 문헌이 뒷받침하는 정의·수학·조건부 결과, **관행** = 널리 사용되는 도구나 절차이지 해당 목적의 성능 보증은 아님, **제안** = 본 연구가 AMS에 적용하기 위해 설계한 규칙, **미확립 / not found** = 이번 조사로 직접 증거를 확인하지 못함. 수치 예제의 가상 가정은 문헌의 측정 결과가 아니다.

## 0. 요약 및 판정

**피시본의 가지는 원인 탐색을 위한 분류로 유지하고, 레버의 대체 가능성은 운전상태·조치량·응답·비용·실행 가능 조건을 명시한 독립적인 검증 관계로 관리할 것을 권고한다.** ASQ의 피시본 정의는 가능한 원인을 조직하는 품질 도구이지, 같은 가지에서 나온 시정 조치들이 같은 효과를 낸다는 정리가 아니다. 관측분포에서의 관계와 개입분포의 관계는 일반적으로 다르다. 출처: ASQ https://asq.org/quality-resources/fishbone ; Judea Pearl (2009), Statistics Surveys 3, 96–146, https://escholarship.org/uc/item/6d71p32b .

직접적인 방법론 근거는 다음 세 축이다.

1. 인과추론: 동일한 시작 상태와 명시된 개입에서 어떤 결과가 나오는지 비교한다. Hernán & Robins (2020), Causal Inference: What If, Chapman & Hall/CRC, https://miguelhernan.org/whatifbook .
2. 다변량 제어: 입력이 서로 비슷해 보이더라도 전달함수의 열, 시간응답, 교차영향은 운전점에 따라 달라질 수 있다. Johansson (2002), Automatica 38, 1045–1051, https://people.kth.se/~kallej/papers/mimo_zero_automat02.pdf .
3. 통계: 차이를 검출하지 못한 것과 사전에 정한 차이 한계 내에 있음을 입증한 것은 서로 다르다. Schuirmann (1987), Journal of Pharmacokinetics and Biopharmaceutics 15, 657–680, https://pubmed.ncbi.nlm.nih.gov/3450848/ ; Lakens (2017), Social Psychological and Personality Science 8, 355–362, https://doi.org/10.1177/1948550617697177 .

AMS의 피시본 가지에서 대체 가능성을 직접 검증한 공개 산업 연구, 반도체 12개 공정 전반의 표준 동등성 한계, 대체 가능 쌍의 보편적 비율: **not found**. 관련 수학과 공정실험은 충분히 강한 검증 필요성의 근거이지만, AMS에서 실제 대체가 가능하다는 증거는 아니다.

권고 판정은 **실험 채택, 무조건적 가지 단위 레버 병합 보류**다. 처음에는 가지 내 후보 쌍을 오프라인으로 실험하고, 독립 검증에 통과한 쌍만 평가 예산을 절약하는 데 사용한다. 대체성이 불명확하면 후보를 제거하지 않는다.

## 1. 연구의 출발점: 현재 AMS가 실제로 검증해야 하는 것

사용자 제공 현황 및 프로젝트 내부 01-FACTORY-SIM-BRIEF.md (2026-11-28, 내부 잠정 측정, 공개 URL: not found): 공장 지도는 세정, 레지스트 도포, DUV 노광, 현상, 플라즈마 식각, 식각 후 계측, 다이싱, 다이 접착, 와이어 본딩, 몰딩, 최종 전기시험, 마크·포장으로 구성된다. AMS는 상태 식별, 정보 간격, 패턴 구분, PCA 대표 센서, 랭킹, 피시본, 확률 트리, 관리경로·최적값, 레버 추천을 수행한다. 상태별 학습 원칙과 현재 켜져 있는 방법을 기준판으로 삼는 원칙을 유지한다.

| 내부 측정 항목 | 관측치 | 해석상의 주의 |
|---|---:|---|
| 고정 시점 / 채점 이벤트 | 62 / 81 | 분석 단위와 이벤트 단위가 다름 |
| 검출 | 59/65 | 이 분모로 다른 단계의 조건부 확률을 계산하지 않음 |
| 설비 정답 | 14/71 | 복수 허용 시 42/71 |
| 원인 정답 | 8/71 | 가지가 맞아도 레버가 맞는 것은 아님 |
| 레버 연결 | 7/71 | 조치 실행 가능 여부 별도 |
| 실제 해결 | 0/81 | 최종 계약의 물리 및 경제 요건 포함 |
| 최고 순위 설비 정답 | 16/92 | 진단 랭킹의 별도 평가 |
| 실제 고장 설비 직접 정비 | 5/5 물리 해소 | 작은 표적 실험; 대체 레버 효능이나 경제성 입증 아님 |
| 후보 평가 | 약 79초/회, 120초 예산 | 순차 평가만 고려하면 두 번의 완전 평가 약 158초; 병렬화·공유 계산 효과 미측정 |

내부 브리프의 추가 분해: 20 이벤트/60 물리평가에서 설비 6건 중 5건 물리 해소 및 1건 경제 조항까지 통과, 소모품 5건 중 1건만 후보 존재, 사람 4건 중 1건 물리 해소, 사고 3건 및 차량 2건은 물리 해소 0건. 물리 해소 6건 중 5건은 경제 요건 실패. 소모품 5건 중 4건은 이미 정비 승인이 이루어진 상태였다. 이 표와 수치는 내부 측정이며 논문 결과로 인용하지 않는다. 공개 원시 자료 및 레버별 비용·응답 로그: not found.

**제안:** F103의 표적은 피시본 자체의 원인 분류 정확도가 아니라, 동일한 가지에 있는 두 개입 a, b를 실제 추천에서 하나의 대표 조치로 대체해도 결정 품질이 실질적으로 유지되는지다. 따라서 설비 조준, 조치 가능 여부, 물리 효과, 경제 효과를 분리한다. 전반적 성공률 0/81을 가지 병합만으로 해결할 수 있다고 주장하지 않는다.

## 2. (a) 결정량·관측 단위·결정 시점 정보의 조작적 정의

### 2.1 결정 및 개입

**제안:** 결정 시점 t0에서 고정된 공장 스냅샷 S, 운전상태 r, 당시 관측 가능한 정보 I를 사용해 실행 가능한 조치 집합 A(I)에서 조치 하나 또는 현행 유지 0을 선택한다. 스냅샷은 내부 실험용이고, 추천 정책에는 I만 전달한다. 조치는 센서 이름이 아니라 다음 튜플로 버전 관리한다.

$$a=(\mathrm{equipmentID},\mathrm{actuatorID},\mathrm{operation},\mathrm{dose},\mathrm{start},\mathrm{duration},\mathrm{controllerVersion},\mathrm{preconditions}).$$

예를 들어 정비 시작, 소모품 교체 승인, 레시피 설정값 변경, 환경 제어값 변경은 서로 다른 조치이다. 동일한 센서가 여러 조치에 연결될 수 있다. 같은 레버라도 조치량이나 조치의 시점이 달라지면 별도 처리 버전이다. 이는 개입의 일관성(정의된 처치) 원리를 AMS에 적용한 설계다. 출처: Hernán & Robins (2020), 위 교재 1–4장, https://miguelhernan.org/whatifbook .

| 구분 | 관측 또는 사용 단위 | 결정 시점에 사용할 수 있는가 |
|---|---|---|
| 원시 센서 | 센서·시간 샘플·단위 | t0 이전의 계측값만 |
| 상태 및 패턴 | 상태 r, t0까지의 관측창 | 가능; 미래 구간 이용 금지 |
| 조치 대상 | 설비, 레버, 조치 버전 | 당시 자원·권한·승인 상태가 허용하는 경우만 |
| 실험 짝 | 시작 스냅샷/이벤트 e, 시드 s, 운전상태 r, 공통 평가 지평 H | 평가기에서만 전체 결과 관측 |
| 독립 추론 단위 | 독립 생성된 시드 또는 독립 이벤트/운전 로트 블록 | 동일 이벤트의 틱·센서를 독립 반복으로 세지 않음 |
| 잠재 결과 | 같은 짝에서 실행한 유지·a·b의 미래 결과 | 결정 당시 불가, 사후 평가에만 사용 |
| 정답 고장 위치·실제 소모품 수명·사건 종료시각 | 주입기 또는 숨은 물리 상태 | 정책 입력 금지; 오라클 평가에만 허용 |

위 표는 AMS용 실험 설계다. 관측·개입 구분과 정보 시점의 원리: Pearl (2009) https://escholarship.org/uc/item/6d71p32b ; Hernán & Robins (2020) https://miguelhernan.org/whatifbook . 블록 설계: NIST/SEMATECH https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm .

### 2.2 응답의 정의

같은 외생 조건 U_s를 가진 시작 상태 S_e에서 앞으로 H 동안 조치를 적용한 잠재 결과를 다음처럼 둔다.

$$Y_{e,s,r,k}^{a}(H)=g_k(\mathrm{rollout}(S_e,do(a),U_s;H)).$$

k는 평가 지표, g_k는 관측된 궤적에서 단위가 명시된 값을 만드는 함수다. H는 물리시간(초 또는 분)으로 고정하고 실제 틱 환산값을 저장한다. 물류 판의 30초 틱을 공장 판에도 적용한다는 근거는 not found. 현재 공장 평가 지평 H와 지표별 실제 허용오차 역시 not found. 실험 전 확정한다.

| 제안 지표 k | 정의 | 단위·분모 |
|---|---|---|
| 원인 물리 해소 C | 평가 지평 안에 주입된 문제의 물리 상태가 정상 조건으로 복귀하고 정해진 확인 구간 유지하면 1, 아니면 0 | 0/1, 전체 대상 이벤트 또는 짝 |
| 경제 조항 통과 E | 현행 기준판과 비교한 기존 경제 계약 및 생산·안전 조건을 통과하면 1 | 0/1, 전체 대상 짝 |
| 최종 해결 Z | C와 E 및 필수 제약을 모두 통과 | 0/1, 전체 채점 이벤트; 기존 계약 유지 |
| 회복 시간 T | t0부터 최초 지속 정상 복귀까지의 시간 | 초/분; H 내 미회복 여부 별도, 잘린 값은 min(T,H) |
| 이상 누적량 L | $\sum_{j=1}^{J} \Delta t_j \max(0,l_j-l_{\mathrm{lim}})$, l_j는 손실 크기, l_lim은 사전 한계 | l의 단위×시간; J는 평가 샘플 수 |
| 생산량 Q | H 내 양품 완료 수 | 개, 웨이퍼, 다이 또는 로트; 혼용하지 않음 |
| 추가 비용 K | $K_a-K_0$, 같은 평가 지평의 비용 장부 차 | 통화 또는 게임 비용 단위, 짝당 |
| 에너지 W | $\sum_j P_j\Delta t_j$, P는 kW, Δt는 h | kWh/짝 |
| 제약 위반 V | 사전 정의된 금지 조건 발생 여부 및 심각도 | 0/1 및 해당 물리 단위 |

위는 본 연구의 지표 제안이지 외부 표준으로 주장하지 않는다. 시간응답의 정착시간·교차영향 정의를 참고: Johansson (2002), Automatica, https://people.kth.se/~kallej/papers/mimo_zero_automat02.pdf . 비교 기준에 대한 실험설계 근거: NIST/SEMATECH https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm .

각 조치의 현행 유지 대비 효과와 두 조치의 짝지은 차이를 정의한다.

$$R^a_{e,s,r,k}=Y^a_{e,s,r,k}-Y^0_{e,s,r,k},\qquad D^{ab}_{e,s,r,k}=R^a_{e,s,r,k}-R^b_{e,s,r,k}=Y^a_{e,s,r,k}-Y^b_{e,s,r,k}.$$

비용·손실·회복시간은 낮을수록, 양품·해결 여부는 높을수록 좋다. 필요하면 이익 방향으로 부호 변환하되 원래 단위를 보존한다. 0은 아무것도 안 한다는 뜻이 아니라 실제로 이미 작동하는 자동제어·정비 예약·정책을 그대로 두는 현행 팔이다.

**조건부 평균 대체성:** 두 조치가 모두 가능했던 명시된 상태 r 및 정보 범위 B에서

$$\theta_{ab,r,k}=E[D^{ab}_{e,s,r,k}\mid I\in B,r,a,b\in A(I)]$$

가 사전 한계 $(-\delta_{r,k},+\delta_{r,k})$ 안에 있다는 가설이다. 비대칭 한계도 가능하다. δ의 단위는 각 k의 단위와 같다. 확률 차이는 비율 또는 %p(100배)로 표기한다. 모집단은 해당 조건의 이벤트·시드 분포다. 비교 가능 집합의 대체성을 전체 이벤트로 일반화하지 않는다. 조치 효과 정의 근거: Pearl (2009) https://escholarship.org/uc/item/6d71p32b ; 동등성 경계: Lakens (2017) https://doi.org/10.1177/1948550617697177 .

**결정 대체성은 평균 대체성보다 강하다.** AMS의 대표 레버 b로 a를 대체하려면 두 조치의 실행 전제 조건을 지키고, 평균 효과뿐 아니라 중요한 개별 이벤트에서의 실패·위험, 비용 및 다음 시점 상태도 충분히 가깝거나 b가 열등하지 않아야 한다. 동일한 평균을 가진 두 비효과적 조치를 합쳐도 해결률은 오르지 않는다. 따라서 유지 대비 최소한의 유익성, 법·안전·생산 등 하드 제약을 별도 통과해야 한다. 이는 본 연구의 채택 규칙이며, 전이 유사성 개념의 참고 문헌은 Baram, Tennenholtz & Mannor (2021), UAI, https://proceedings.mlr.press/v161/baram21a.html 이다.

## 3. (b) 상관 군집과 개입 응답 유사성을 분리하는 방법

### 3.1 상관 군집은 무엇을 측정하는가

**관행:** ASQ 피시본은 가능한 원인 범주를 탐색·표현하는 도구다. 동일 원인이 여러 가지에 나타날 수도 있다. 따라서 가지는 통계적 인과 식별이나 조치 대체성의 증명으로 읽지 않는다. ASQ, https://asq.org/quality-resources/fishbone .

Pearson 상관 및 상관거리(동일한 시간축의 n개 관측쌍):

$$\rho_{ij}=\frac{\sum_{t=1}^{n}(x_{it}-\bar x_i)(x_{jt}-\bar x_j)}{\sqrt{\sum_t(x_{it}-\bar x_i)^2\sum_t(x_{jt}-\bar x_j)^2}},\qquad d_{\rm obs}(i,j)=1-\rho_{ij}.$$

$x_{it}$는 센서 i의 t번째 값, $\bar x_i$는 평균이다. ρ는 단위가 없으며 [-1,1], d는 [0,2]다(분산이 0이면 정의되지 않음). 절대 상관거리 $1-|\rho|$를 쓰면 반대 방향 신호도 합쳐지므로 제어 방향을 별도로 보존해야 한다. SciPy 공식 정의: https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.distance.correlation.html .

PCA는 공분산 행렬 Σ의 고유벡터를 구한다.

$$\Sigma w_j=\lambda_j w_j,\quad w_j^\top w_j=1,\quad z_j=w_j^\top (x-\bar x).$$

w_j는 성분 가중치, λ_j는 분산, z_j는 점수다. 표준화 여부에 따라 단위 해석이 달라진다. PCA는 큰 분산을 설명하는 방향을 탐색할 뿐 해당 성분을 가장 효과적으로 바꾸는 실제 조치를 식별하지 않는다. 출처: Ian T. Jolliffe & Jorge Cadima (2016), Philosophical Transactions of the Royal Society A 374:20150202, https://doi.org/10.1098/rsta.2015.0202 .

완전 연결 계층군집(complete linkage)의 두 군집 C1, C2 간 거리는

$$d_{\rm complete}(C_1,C_2)=\max_{i\in C_1,j\in C_2}d(i,j).$$

SciPy 공식 구현: https://docs.scipy.org/doc/scipy/reference/generated/scipy.cluster.hierarchy.complete.html .

**제안:** 기존 상관·계층 군집은 그대로 진단 후보를 만드는 데 사용한다. 상태별 중심화, 구간 정렬, 지연 처리, 상수 센서 제거를 학습 데이터에서 고정한다. 공통 부하나 피드백 등으로 관측 상관이 높을 수 있다는 가설은 별도로 개입 실험으로 반증한다. 기준판의 실제 거리와 링크 알고리즘이 Pearson/complete인지 여부는 not found이므로 현행을 그 방식이라고 단정하지 않는다. 위 수식은 비교용 표준 예시다.

### 3.2 개입을 조건부 관측과 혼동하면 안 되는 이유

**확립:** 일반적으로 $P(Y\mid X=x)$와 $P(Y\mid do(X=x))$는 같지 않다. 충분한 인과 가정이 있고 조정 변수 Z가 적절하면 이산 Z에 대해

$$P(Y=y\mid do(X=x))=\sum_z P(Y=y\mid X=x,Z=z)P(Z=z).$$

이는 단순 상관 군집으로 보장되지 않는다. Pearl (2009), Statistics Surveys, https://escholarship.org/uc/item/6d71p32b . 관측 자료로 처치 효과를 추정할 때의 일관성, 조건부 교환가능성 $Y^a\perp A\mid Z$, 양성성 $P(A=a\mid Z=z)>0$ 등 가정은 Hernán & Robins (2020), https://miguelhernan.org/whatifbook .

본 연구의 간단한 반례(수학적 구성, 실제 공장 자료 아님): U가 변화하는 공통 원인이고 $X_1=U,\ X_2=U,\ Y=X_1$이라면 분산이 양수인 한 X1과 X2의 상관은 1이다. 하지만 U를 고정하고 X1만 개입하여 한 단위 올리면 Y가 한 단위 증가하고 X2만 올리면 Y는 변화하지 않는다. 동일한 관측 상관거리 0에서 개입 효과 차이가 생긴다. 반례 구성은 Pearl의 구조적 인과모형 틀을 따른다.

시뮬레이터는 같은 상태에서 조치를 직접 갈라 실행할 수 있으므로 모델 내부에서의 대조가 가능하다. 다만 이는 모델의 반사실 결과이지 실공장 인과 효과의 자동 보증은 아니다. 모델 구조·파라미터·동시 제어 정책의 타당성과 현장 검증이 추가로 필요하다. 외부 전이의 조건에 관한 참고: Pearl & Bareinboim (2014), Statistical Science 29, 579–595, https://doi.org/10.1214/14-STS486 .

### 3.3 응답 행렬·시간응답·운전점

**확립(국소 선형 모델의 조건 아래):** MIMO 공정의 $Y(s)=G_r(s)U(s)$에서 입력 j의 변화는 전달함수 행렬 G_r의 j번째 열에 따라 여러 출력에 전달된다. 여기서 s는 라플라스 변수(s⁻¹), r은 운전점이다. 출력과 입력의 물리단위가 각각 정해지면 G 원소는 출력단위/입력단위이다. Johansson (2002), Automatica, https://people.kth.se/~kallej/papers/mimo_zero_automat02.pdf .

시뮬레이션에 적용할 유한 차분 민감도:

$$\widehat J_{kj,r}(h)=\frac{Y_k^{do(u_j+\Delta u_j)}(h)-Y_k^{0}(h)}{\Delta u_j}.$$

h는 개입 후 시간, u_j는 조작값, Δu_j는 변화량, J 단위는 출력단위/조작단위다. 정비처럼 불연속적인 조치는 미분 대신 이산 R^a를 그대로 사용한다. 미소 변화의 방향이 비슷하다고 해서 큰 조치량에서도 대체된다고 가정하지 않는다.

정착시간·최대 편차·누적 편차·비표적 출력 영향을 함께 사용한다. 예를 들어 $\max_{0\le h\le H}|y_k^a(h)-y_k^0(h)|$는 k의 최대 변화이고 단위는 y_k와 같다. Johansson (2002) Definition 2는 다변량 폐루프에서 정착시간·오버슈트·언더슈트·교차영향을 정의한다(위 URL). RGA(relative gain array)도 입력-출력 연결 구조에 대한 비교용 도구다: 정방 가역 정상상태 이득 G(0)에 대해 $\Lambda=G(0)\circ G(0)^{-T}$, ∘는 원소별 곱. 무차원이다. E. H. Bristol (1966), IEEE Transactions on Automatic Control 11, 133–134, https://doi.org/10.1109/TAC.1966.1098266 . RGA는 대체성 검정 자체가 아니며 G가 특이하거나 평가가 과도응답 중심이면 이를 단독 사용하지 않는다.

### 3.4 응답 군집 및 직접 검정의 결합

**제안:** 레버 a에 대해 훈련 블록에서 측정한 $v_a=(\bar R^a_{r,k,h})_{r,k,h}$를 만든다. 비교하려는 물리 응답·비용·시간과 사전 정의된 해석 가능한 척도 $\delta_{r,k,h}>0$를 사용한다. 상태별로도 계산 가능하다.

$$d_{\rm resp}(a,b)=\max_{r,k,h}\frac{|\bar R^a_{r,k,h}-\bar R^b_{r,k,h}|}{\delta_{r,k,h}}.$$

d_resp는 무차원이고 1은 적어도 하나의 비교 좌표가 지정 한계에 닿았다는 뜻이다. 점추정 거리로 후보 군집을 만들고, 완전 연결 또는 검증된 모든 쌍의 clique 조건으로 임시 군집을 구성한다. 이 거리는 본 연구의 제안이다. 완전 연결 출처: SciPy https://docs.scipy.org/doc/scipy/reference/generated/scipy.cluster.hierarchy.complete.html . 동등성 한계 근거: Lakens (2017) https://doi.org/10.1177/1948550617697177 .

주의: |A−B|<δ 및 |B−C|<δ라고 해서 |A−C|<δ라는 보장은 없다. 연결요소만 보고 전체 가지를 병합하지 않는다. 예를 들어 0, 0.8δ, 1.6δ는 인접 두 쌍은 허용되지만 양 끝은 허용되지 않는다(산술적 반례). 또한 d_resp가 작아도 표본 오차가 크면 미확정이다. 별도의 검증 세트에서 동등성 검정을 해야 한다.

| 방법 | 입력 자료 | 활용 및 한계 |
|---|---|---|
| 관측 상관·계층 군집 | 개입 전 센서 창 | 진단 및 후보 생성, 대체성 보증 없음 |
| 응답 행렬·국소 민감도 | 단일 조치 전후의 통제 응답 | 방향·크기·교차영향을 비교, 범위 밖 비선형 조심 |
| 개입 응답 군집 | 여러 조치량·상태에서의 R | 후보 쌍 압축, 자체로 통계적 입증 아님 |
| 짝지은 동등성 검정 | 같은 시작 상태와 외생 조건의 D | 사전 한계 내 평균 효과 입증 가능 |
| 상태전이·비용 비교 | 미래 상태의 분포와 비용 | 순차 정책 대체에 필요, 추가 데이터 요구 |

표의 방법론 출처: ASQ https://asq.org/quality-resources/fishbone ; Pearl https://escholarship.org/uc/item/6d71p32b ; Johansson https://people.kth.se/~kallej/papers/mimo_zero_automat02.pdf ; Schuirmann https://pubmed.ncbi.nlm.nih.gov/3450848/ ; Baram et al. https://proceedings.mlr.press/v161/baram21a.html .

관련 강화학습 원논문: Baram, Tennenholtz, Mannor (2021), Action redundancy in reinforcement learning, UAI, PMLR 161, 376–385, https://proceedings.mlr.press/v161/baram21a.html 는 여러 행동이 동일한 상태전이를 유도하는 경우의 중복성을 연구한다. Asadi, Talebi, Bourel, Maillard (2019), Model-Based Reinforcement Learning Exploiting State-Action Equivalence, ACML, PMLR 101, 204–219, https://proceedings.mlr.press/v101/asadi19a.html 는 전이 확률의 등가 구조를 알고 있거나 근사적으로 학습하는 조건에서 신뢰집합과 학습을 연구한다. 후자의 상태-행동 전이 유사성은 AMS의 경제·물리적 대체성 정의와 동일하지 않다.

AMS에 적용할 더 강한 조건의 예(제안): 동일 상태 s에서 두 조치의 다음 상태 확률 $P(\cdot|s,a)$ 및 $P(\cdot|s,b)$의 총변동거리

$$d_{\rm TV}=\tfrac12\sum_{s'}|P(s'|s,a)-P(s'|s,b)|$$

와 즉시 보상·비용 차이가 허용 한계 이내인지 확인한다. s'는 다음 상태, TV는 무차원 [0,1]이다. 완전한 Markov 상태가 관측되지 않거나 장기 정책이 서로 다른 경우에는 단기 평균만으로 대체성을 보장하지 않는다. 적용 한계 δ_TV의 AMS 실측 근거: not found.

### 3.5 상호작용·운전상태

NIST/SEMATECH의 공정 실험 지침은 한 인자씩 변경하는 OFAT가 주효과를 보기에는 편하지만 상호작용을 놓칠 수 있음을 설명한다. https://www.itl.nist.gov/div898/handbook/pri/section2/pri212.htm .

두 인자의 조합이 실행 가능한 경우, 예를 들어 다음 2×2 실험으로 효과 변경을 확인한다.

$$\mathcal I_{ab}=Y^{ab}-Y^a-Y^b+Y^0.$$

$\mathcal I_{ab}$는 출력 단위의 상호작용 대비다. a와 b가 서로 배타적인 정비나 제어 모드라면 동시 실행하지 않는다. 본 질문은 단일 레버의 대체성이므로 기본은 0/a/b 세 팔이고, 결합 조치는 별도 연구다. AMS의 off / idle / full power / ramp-up 상태, 고장 유형, 설비 개체, 조치량·포화 상태별로 결과를 보고하며 동일 분포를 가정하지 않는다. 출처: NIST 위 URL ; Pearl & Bareinboim (2014) https://doi.org/10.1214/14-STS486 .

## 4. (c) 보고된 수치·단위·전이 조건

### 4.1 실험 문헌의 수치와 전이 제한

| 출처 | 논문·자료에 보고된 수치 | 분모 또는 조건 | AMS로의 전이 |
|---|---|---|---|
| Johansson (2002), Automatica | 밸브 분할계수 (0.70, 0.60) 및 (0.43, 0.34), 무차원; 정착 약 60 s 및 약 600 s | 4수조 장치, 각각 최소위상/비최소위상, 개별 조정된 분산 PI 제어기의 r1 단위계단 실험 | 상태 변경 시 시간과 교차영향을 다시 검정해야 한다는 근거; 반도체 시간 상수 아님 |
| Johansson (2002), 동일 논문 | 식별된 G− DC 이득 1.71–3.24, G+ 1.69–3.33 (출력 V/입력 V); 모델 분모 시간상수 32.05–111.55 s (두 모델을 합한 최솟값·최댓값) | 실제 수조 장치의 두 평형점 근처 선형 모델, 아래 6절에 정확한 행렬 제시 | 공정별 민감도 단위를 보존해야 한다는 근거; 다른 설비에 그대로 사용할 수 없음 |
| Johansson (2002), 동일 논문 | 비최소위상 경우 우반평면 영점 +0.014 s⁻¹; 다른 제어 방식에서 정착 30–40% 더 빠름 | 논문에 보고된 H∞ 제어와 해당 분산 PI 응답 비교 | 제어기 버전도 개입 정의의 일부여야 함 |
| Gamella, Peters, Bühlmann (2025), Nature Machine Intelligence 7, 107–118 | 참조 10,000 관측; 개별 개입 실험마다 1,000 관측 | light tunnel standard 구성, 논문 인과발견 사례의 자료 | 인과·응답 알고리즘 점검용; AMS 해결 이벤트 수나 paired sample 수 아님 |
| 동일 Causal Chamber 저자 자료 | RGB 참조 명령 0–85, 중간 86–170, 강한 171–255; 각도 참조 −15~25°, 중간 26~65°, 강한 66~105°, 0.1° 간격 | 하나의 목표 변수 분포를 변경하고 다른 조작 변수는 참조와 동일한 방식으로 표본화 | 조치량과 다른 변수의 분포·상태 범위를 구분하는 검증 자료 |
| Ricker (1995), Computers & Chemical Engineering | 6개 운전 모드, 최적화 문제 50변수·44개 비선형 제약 | TE 시뮬레이터의 정상상태, 전체 상태 벡터 사용 | 관측 가능한 정보만 쓰는 AMS와 구별; 상태별 오프라인 대조 생성 |
| NIST/SEMATECH 예시 | 4개 웨이퍼 주입량×3개 퍼니스 실행 블록=12개 관측 | 퍼니스 효과를 차단하기 위한 교육용 실험설계 | 블록 설계 원리 전이 가능; 최소 필요 표본 수나 실제 수율 자료 아님 |

각 행의 직접 출처(순서대로): Johansson, https://people.kth.se/~kallej/papers/mimo_zero_automat02.pdf ; Gamella et al., https://www.nature.com/articles/s42256-024-00964-x ; 데이터 프로토콜 https://github.com/juangamella/causal-chamber/tree/main/datasets/lt_interventions_standard_v1 ; Ricker, https://doi.org/10.1016/0098-1354(94)00043-N 및 저자 아카이브 https://depts.washington.edu/control/LARRY/TE/download.html ; NIST https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm .

위 표는 서로 다른 연구의 범위를 한데 묶어 AMS 계수로 보정한 것이 아니다. Johansson의 두 구간 차이는 단지 한 실험계에서 상태·제어 방식이 바뀔 때 전이 문제가 발생함을 보여준다. 해당 모델의 측정 오차 공분산, 계수별 신뢰구간, AMS 설비별 대응 계수: not found.

### 4.2 허용 오차를 어떻게 정할 것인가

**확립:** TOST는 사전에 실질적으로 허용 가능한 가장 큰 차이(또는 의미 있는 최소 효과의 경계)를 정한다. α=0.05인 각 단측 검정에 대응하는 양측 신뢰구간은 90%이다. Lakens (2017), https://doi.org/10.1177/1948550617697177 ; 저자의 공개 교재 9장 https://lakens.github.io/statistical_inferences/09-equivalencetest.html . 논문의 예시 ±0.3과 같은 값은 일반적인 산업 규격이 아니며 본 연구에 그대로 이식하지 않는다.

| AMS 지표 | 경계 설정 원칙(제안) | 외부 근거에 의한 AMS 수치 |
|---|---|---|
| 물리 해소 확률 차 | 허용할 최대 해결 실패 증가량, 이벤트 기준 %p | not found |
| 회복시간 차 | 품질 이탈 및 공정 지연을 증가시키지 않는 허용 시간, s/min | not found |
| 누적 품질 손실·수율 차 | 해당 공정 검사 규격 및 측정 반복성으로 정함 | not found |
| 비용 차 | 현재 적용되는 경제 계약, 실제 비용 단위 | not found |
| 에너지 차 | 허용 에너지 비용과 측정 불확실성, kWh | not found |
| 안전·금지 제약 | 별도 하드 조건, 통계적 평균 허용으로 대체하지 않음 | 해당 프로젝트 실제 한계 not found |

실질 경계는 도메인 소유자와 현행 채점 계약에 맞춰 동결한다. 계측기의 반복성보다 훨씬 작은 한계를 주장할 경우 필요한 계측·모델 오차 검토가 먼저다. 경계 설정에 대한 비용-편익 접근: Lakens 저자 교재 9.7–9.10 https://lakens.github.io/statistical_inferences/09-equivalencetest.html .

## 5. (d) 공개 검증 자료와 이용 조건

### 5.1 적합성 기준

직접 적합 자료는 (i) 입력이 명확하게 제어된 단일 조치, (ii) 유지 또는 참조 조건, (iii) 서로 다른 운전상태와 조치량, (iv) 측정된 다중 출력, (v) 실험 ID와 시간, (vi) 재현 또는 접근 조건을 제공해야 한다. 동일한 외생 조건을 공유하는 짝이 실제로 존재하면 최상이다. 자료에 fault label만 있고 시정 조치가 없으면 개입 복구 동등성 검증용으로 분류하지 않는다. 아래 분류는 본 연구의 자료 선별 기준이다.

### 5.2 공개 자료 평가

| 자료 / 저자·연도·발표처 | 공개 범위 및 단일 개입 구조 | 이용 조건 및 한계 | F103 활용 |
|---|---|---|---|
| Causal Chamber light tunnel: Juan L. Gamella, Jonas Peters, Peter Bühlmann (2025), Nature Machine Intelligence 7, 107–118 | lt_interventions_standard_v1: 참조 10,000개; 각 목표 개입 조건 1,000개; 중간/강한 RGB, 각도 및 센서 설정. 실제 물리 장치. | CSV/이미지 CC BY 4.0, 코드 MIT. ZIP 및 Python API. 각각 다른 분포에서 뽑은 측정이며 같은 행 번호가 같은 외생 상태라는 증거 not found. 구성은 standard로 고정; 독립적인 공장 운전상태와 동일하지 않음. | 우선 외부 sanity check. 다른 조작 변수의 공통 지지 범위에서 조건부 반응을 추정; 짝지은 검증은 별도 통제 실험으로 수집 |
| Quadruple-tank: Karl H. Johansson (2000), IEEE Transactions on Control Systems Technology 8(3), 456–465; (2002), Automatica 38, 1045–1051 | 저자 페이지에 experimental_data.zip 링크. 2002 논문은 두 밸브 설정의 식별 모델과 단일 참조 계단의 폐루프 실측 응답을 제시. | 공개 링크는 확인; 원 ZIP 다운로드·파일별 스키마·재사용 라이선스는 이번 환경에서 not found. 2000 논문 PDF 재열기 실패. 2002 논문 텍스트 확인, 그림 스크린샷 요청은 캐시 오류. 참조값 계단은 실제 펌프 하나의 고정 개입과 구별해야 함. | 공개 식별 행렬로 재현 계산, 외부 실험을 다시 만들 수 있는 물리적 반례 |
| Leonardo Pedroso & Pedro Batista (2022), Journal of Process Control 118, 82–94, reproducible quadruple-tank setup | CAD, 회로, Arduino/Simulink, 식별·실험 예제. 예를 들어 펌프별 PWM 값을 바꿔 유량 및 분배를 측정하는 절차. | 저장소 CC BY-NC 4.0, 상업 이용 전 별도 허락 검토 필요. 완성된 다중 상태 paired raw table not found. 논문 본문 재열기는 403, 공개 초록 및 저자 저장소를 사용. | 실측 재현·실험 수집 경로, 현장 성능 직접 보증 아님 |
| Tennessee Eastman (TE): J. J. Downs & E. F. Vogel (1993), Computers & Chemical Engineering 17, 245–255; N. L. Ricker (1995/1996); Bathelt, Ricker & Jelali (2015), IFAC-PapersOnLine 48(8), 309–314 | Ricker 아카이브의 시뮬레이터·6개 정상상태 조건·개별 교란 1–15 응답 기록. 조치별 새 대조 팔을 만들 수 있는 생성형 벤치마크. | 공개 다운로드; 아카이브 코드의 포괄적 재사용·상업 라이선스 not found. 원본 코드의 적분기 의존 재현성 문제 때문에 개정판 사용. 기성 교란 응답은 정비 시정 조치가 아님. | 두 번째 시뮬레이션 벤치마크, 상태별 조작값 변경·무조치·짝지은 시드 평가 |
| Cory A. Rieth, Ben D. Amsel, Randy Tran, Maia B. Cook (2017), Harvard Dataverse V1 | TE 이상탐지용 normal/faulty training/testing 시뮬레이션 데이터 | 공개 도메인 헌정, 원자료 ZIP 다운로드 약 1.3 GB. 동일 시드의 시정 레버 a/b 쌍은 not found. | 탐지·원인 군집 단계 참고, F103 정답표로 사용 금지 |
| BOSCH plasma-etch, Zenodo 2025, A Multi-Model Dataset for BOSCH Plasma-Etching | 실제 장치 OES 185–884 nm, 3,648 채널, 25 Hz; 31개 장비 파라미터 5 Hz; 전후 두께 및 단차 측정 지점 9 및 89개. 컨디셔닝 1/3/9회 등 조합. | Zenodo 공개 레코드; 429로 전체 재열기 실패. 데이터 제공자 설명에서 컨디셔닝 효과 자체가 불확실하다고 보고. 정확한 단일 시정 레버의 무작위 짝, 라이선스 원문 재확인, 전 운전상태 자료: not found. | 식각 계측 및 공정응답 구조 참고; 개입 대체성 검증의 직접 증거로 사용 금지 |

자료별 원본 URL:
- Gamella, Peters, Bühlmann: https://www.nature.com/articles/s42256-024-00964-x ; 실험 프로토콜/라이선스 https://github.com/juangamella/causal-chamber/tree/main/datasets/lt_interventions_standard_v1 ; 전체 데이터 https://github.com/juangamella/causal-chamber ; 원격·프로젝트 https://causalchamber.org/ .
- Johansson: https://doi.org/10.1109/87.845876 ; 저자 원문 링크 및 Experimental data https://people.kth.se/~kallej/publication.html ; ZIP https://people.kth.se/~kallej/papers/experimental_data.zip ; 2002 논문 https://people.kth.se/~kallej/papers/mimo_zero_automat02.pdf .
- Pedroso & Batista: https://www.sciencedirect.com/science/article/pii/S0959152422001524 ; 저자 저장소 및 라이선스 https://github.com/decenter2021/quadruple-tank-setup ; https://creativecommons.org/licenses/by-nc/4.0/ .
- TE: https://depts.washington.edu/control/LARRY/TE/download.html ; Ricker (1995), https://doi.org/10.1016/0098-1354(94)00043-N ; Bathelt, Ricker & Jelali (2015), https://doi.org/10.1016/j.ifacol.2015.08.199 .
- Rieth et al.: https://doi.org/10.7910/DVN/6C3JR1 ; https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/6C3JR1 .
- BOSCH: https://zenodo.org/records/17122442 ; https://doi.org/10.5281/zenodo.17122442 . 전체 저자 표기 및 라이선스 원문은 직접 재열기 제한으로 확인하지 못했으므로 not found(검색으로 확인한 데이터 설명만 사용).

특히 Causal Chamber는 이번 질문에 가장 가까운 공개 물리적 **단일 목표 개입 자료**이다. 참조·중간·강한 입력 분포를 별도 파일로 관리한다. 단, 중간/강한 개입은 전체 시스템의 독립적인 운전모드 전환을 뜻하지 않는다. 저자 문서상 참조와 개입의 다른 조작값은 같은 방식으로 추출되지만 정확히 동일한 짝이 보증되지는 않는다. 행별 인덱스를 무조건 대응시키지 말고, 겹치는 개입 전 외생 입력의 조건을 정의하여 비교하거나 원격 장치/재현 장치에서 새로 블록 실험을 생성한다. 물리적 실제 측정과 시뮬레이션 출력은 별도의 증거 층이다. 출처: https://github.com/juangamella/causal-chamber/tree/main/datasets/lt_interventions_standard_v1 ; https://www.nature.com/articles/s42256-024-00964-x .

예시 접근 코드(저자 문서 API 기반, 이번 조사에서 데이터 ZIP 전체 다운로드 및 이 코드 실행은 하지 않음):

~~~python
from causalchamber.datasets import Dataset
ds = Dataset("lt_interventions_standard_v1", root="./", download=True)
frames = {}
for arm in ["uniform_reference", "uniform_red_mid", "uniform_green_mid",
            "uniform_red_strong", "uniform_green_strong"]:
    frames[arm] = ds.get_experiment(name=arm).as_pandas_dataframe()
# 각 파일의 variables.csv와 개입 전 설정을 먼저 확인한다.
# 서로 다른 파일의 행 인덱스만으로 paired difference를 만들지 않는다.
~~~

표준 구성에서 중간 강도 자료로 모델을 정하고 강한 강도 자료로 검증하는 것은 가능한 공개 전이 시험이다. 그러나 단순 평균 비교에는 각각의 RGB 개입이 다른 물리 입력임을 고려해야 하고, 정확한 paired 실험은 새로운 통제 실험으로 수집한다. AMS와 동일한 12단계 공정에서 동일 고장·운전 상태를 공유한 실제 시정 레버 a/b/유지 짝 데이터: **not found**.

## 6. (e) 재현 가능한 paired response 차이와 동등성 시험

### 6.1 표준 검정

Schuirmann (1987)의 두 단측 검정(Two One-Sided Tests, TOST)을 짝지은 차이 D에 적용한다. 논문: https://pubmed.ncbi.nlm.nih.gov/3450848/ ; DOI https://doi.org/10.1007/BF01068419 . 실용 설명: Daniël Lakens (2017), Social Psychological and Personality Science 8(4), 355–362, https://doi.org/10.1177/1948550617697177 ; https://lakens.github.io/statistical_inferences/09-equivalencetest.html .

특정 r,k에 n개의 독립 짝이 있을 때

$$\bar D=\frac1n\sum_iD_i,\quad s_D=\sqrt{\frac{\sum_i(D_i-\bar D)^2}{n-1}},\quad SE=s_D/\sqrt n.$$

n은 독립 짝 수이며, D, 평균, 표준편차 및 SE는 k와 같은 물리 단위다. $\theta=E[D]$라 하고 대칭 한계 δ를 두면

$$H_0:\theta\le-\delta\ \mathrm{or}\ \theta\ge\delta,\qquad H_1:-\delta<\theta<\delta.$$

$$t_L=\frac{\bar D+\delta}{SE},\qquad t_U=\frac{\bar D-\delta}{SE}.$$

p_L = 1 − F_t(t_L), p_U = F_t(t_U), F_t는 자유도 n−1인 t분포의 누적분포함수. 두 단측 p값이 모두 α보다 작은 경우 동등성을 인정한다. 같은 판정:

$$CI_{1-2\alpha}=\bar D\pm t_{1-\alpha,n-1}SE\subset(-\delta,\delta).$$

정규 독립 차이 가정에서 정확한 t 추론이며, 큰 표본의 근사 및 비정규·군집·희소 사건의 다른 추론법은 별도 검토한다. 분산 0이 단지 적은 표본 또는 시뮬레이터 오류에 의한 것인지 점검한다. 완전히 결정론적이고 검증 범위 전수에서 같다면 그 범위의 수학적 결과로 기록하되 t 검정의 무한 통계량을 만들어 내지 않는다.

α=0.05 선택 시 양측 90% CI. 이는 표준적인 예시이지 AMS의 최종 오류율 결정은 아니다. 결과 분류:
- CI가 양 경계 안이면 평균 동등성 입증(다른 제약은 별도).
- CI가 한 경계를 완전히 넘어가면 실질적 비동등성의 증거.
- 경계와 겹치면 증거 불충분, 대표 레버 승인 보류.
- 일반 차이 검정의 p>0.05만으로 동등성을 인정하지 않는다.

출처: Schuirmann, Lakens 위 URL.

이진 물리 해소 지표는 a와 b의 같은 n개 짝에서 $n_{10}$ = a만 성공, $n_{01}$ = b만 성공으로 놓고

$$\widehat{\theta}_{ab}=\frac{n_{10}-n_{01}}{n}.$$

분모는 평가 가능한 성공만이 아니라 비교 모집단의 모든 짝이다. 희소 이진 자료에서 단순 연속 정규 근사만 쓰지 말고 paired proportion 차이의 적절한 score/profile likelihood 구간을 사용한다. Robert G. Newcombe (1998), Statistics in Medicine 17, 2635–2650, https://pubmed.ncbi.nlm.nih.gov/9839354/ . 이벤트가 동일 시드에 중첩된 경우에는 독립 짝으로 세지 않고 시드나 이벤트 군집 단위에서 구간을 구한다.

평균이 같아도 개별 이벤트에서 실패가 상쇄될 수 있다. 그래서 조치 불일치율 $(n_{10}+n_{01})/n$, 대표 b로 바꿀 때만 실패하는 비율 $n_{10}/n$, 심각한 손실의 빈도·상한도 별도 보고한다(제안). 0 대 0은 개입의 이익을 증명하지 않는다.

여러 응답과 상태가 전부 동등해야 승인하는 하나의 교집합 주장에는 각 항목을 모두 통과시키는 intersection-union 논리가 적용된다. 여러 레버 쌍을 탐색하며 각각 별도 승인하는 경우에는 확인용 쌍별 p값(각 쌍의 필수 검정 p값 중 최대)에 Holm 절차 등으로 가족 단위 오류를 제어한다. Sture Holm (1979), Scandinavian Journal of Statistics 6, 65–70, https://www.jstor.org/stable/4615733 . 탐색 후 같은 자료에서 검증하지 않고 독립 검증 세트를 사용한다.

### 6.2 짝지은 실행과 표본 수

동일 시드 공통 난수(CRN)의 분산 관계:

$$\mathrm{Var}(Y^a-Y^b)=\mathrm{Var}(Y^a)+\mathrm{Var}(Y^b)-2\mathrm{Cov}(Y^a,Y^b).$$

Glasserman & Yao (1992), Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 . 공통 난수는 양의 공분산 등 적합한 조건에서 분산을 줄인다. 무조건 이득이 있다는 주장은 아니다. 같은 초기 난수 시드만으로 시뮬레이션 분기 이후 각 외생 사건이 동일하게 대응한다는 보장은 없다. AMS에서는 시드뿐 아니라 외생 사건 ID, 각 난수 스트림 및 키, 상태·대기열·기존 승인 내역을 복원하거나 기록한다. 실제 정책이 유발한 사건 차이는 지우지 않는다. 대조 실험을 위한 이 구현 방식은 본 연구의 제안이다.

표본 수는 파일럿에서 얻은 s_D와 사전 δ로 계산한다. θ=0을 가정한 정규 근사의 목표 검정력 1−β에 대한 대칭 TOST 근사식은 다음과 같이 유도할 수 있다.

$$n\gtrsim \left(\frac{(z_{1-\alpha}+z_{1-\beta/2})\sigma_D}{\delta}\right)^2.$$

여기서 z는 표준정규 분위수, σ_D는 독립 짝 차이의 예상 표준편차. 이는 양쪽 경계 통과 확률을 1−β 이상으로 맞춘 정규 근사이고 t 기반 소표본·비대칭 경계·θ≠0·군집·다중 비교에는 정확한 검정력 계산/모의실험을 권한다. AMS의 실제 σ_D와 δ: not found. 따라서 적정 시드 수는 아직 확정할 수 없다. 방법 근거: Lakens 저자 교재 9.4 https://lakens.github.io/statistical_inferences/09-equivalencetest.html .

실제 공장 실험에서는 같은 로트/설비/시프트를 블록으로 하여 순서를 무작위화하고 이월 영향을 제거하도록 복귀 조건을 명시한다. NIST/SEMATECH randomized block designs https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm . 위험한 조작을 실공장에 직접 적용하라는 권고가 아니다.

### 6.3 공개 모델을 이용한 재현 계산 — 실제 실행한 예제

**문헌 입력:** Johansson (2002), Automatica 38, 1045–1051, section 5, https://people.kth.se/~kallej/papers/mimo_zero_automat02.pdf . 두 수조 운전 설정에서 식별된 전달함수는 다음과 같다.

$$G_-(s)=\begin{pmatrix}
3.11/(1+95.57s)&2.04/[(1+32.05s)(1+95.57s)]\\
1.71/[(1+38.90s)(1+98.67s)]&3.24/(1+98.67s)
\end{pmatrix}.$$

$$G_+(s)=\begin{pmatrix}
1.69/(1+76.75s)&3.33/[(1+52.30s)(1+76.75s)]\\
3.11/[(1+56.36s)(1+111.55s)]&1.97/(1+111.55s)
\end{pmatrix}.$$

G−는 최소위상, G+는 비최소위상 조건의 식별 모델이다. 입력은 펌프 전압 V, 출력은 하부 수조 수위를 나타내는 계측 전압 V, 시간상수 s(초). 식별 모델의 DC 응답 $G_r(0)$을 사용한다. 논문 Fig. 4/5는 별도 폐루프 참조 계단이며, 아래 계산은 그 그림을 재측정한 것이 아니다.

**본 연구에서 정한 예시 가정:** 대표 펌프 레버 A와 B가 한 출력에서 비슷한 효과를 보이는 경우를 만들기 위해 G−만 보고 단일 펌프 전압 증가량 A=(0.10,0) V 및 B=(0,0.15) V를 지정했다. 기준 팔 0=(0,0), 증분 출력은 $Y^a-Y^0=G_r(0)\Delta u_a$. 조치량이 공통 요인 q∼Uniform[0.8,1.2]로 달라지는 가상 블록을 구성했다. 각 운전상태 n=30개의 독립 q, 동일 블록의 A/B/0은 q를 공유한다. 두 출력 모두 δ=0.02 V, α=0.05로 **예시용** 동등성 계약을 고정했다. 해당 경계·조치량·q·n의 산업 규격 근거: not found. 실제 AMS 계약이 아니며 물리 실험으로 보정된 허용 오차도 아니다.

- 기준 비교: 같은 펌프 범주/가지이면 대체 가능하다고 보는 가설(상관 원자료가 없어 실제 상관 군집은 계산하지 못함; 두 펌프를 동일 후보 집합에 두는 비교용 가정).
- 학습 운전점: G−의 DC 이득에서 y1 차가 작도록 조치량 지정.
- 미사용 운전점: G+로 모든 조치량, 한계, 코드 고정 상태에서 평가. 운전점은 연구 예시를 위한 분석적 hold-out이고 문헌이 이미 두 모델을 제공했으므로 실제 블라인드 실험은 아님.
- 평균 효과 차이와 불확실성의 계산은 공개 식별 이득과 가상 q에 대해서만 의미가 있다. 실제 장치 반복 측정 오차는 포함되지 않았다.

**이 채팅에서 Python/NumPy/SciPy로 계산한 결과(단위 V):**

| 구간 | 출력 | 유지 대비 A 평균 | 유지 대비 B 평균 | A−B 평균 | 짝 90% t CI | ±0.02 V 판정 |
|---|---|---:|---:|---:|---|---|
| 학습 G− | y1 | 0.298079 | 0.293287 | 0.004792 | [0.004605, 0.004980] | 동등 |
| 학습 G− | y2 | 0.163896 | 0.465809 | −0.301913 | [−0.313709, −0.290117] | 비동등 |
| 미사용 G+ | y1 | 0.166401 | 0.491819 | −0.325418 | [−0.338510, −0.312326] | 비동등 |
| 미사용 G+ | y2 | 0.306218 | 0.290956 | 0.015262 | [0.014648, 0.015876] | 동등 |

분모는 각 행 동일한 30개의 가상 독립 q 짝이다. 신뢰구간은 q 변동에 대한 통상적인 t 근사이며 균일분포의 선형 변환이므로 엄밀한 정규분포는 아니다. 측정 계수의 불확실성을 포함한 신뢰구간으로 인용하면 안 된다. 근사와 별도로 q 범위 전체에서의 정확한 조건부 차이도 계산할 수 있다.

$$D_-=(0.005,-0.315)q,\qquad D_+=(-0.3305,0.0155)q.$$

따라서 G− y1은 [0.004,0.006] V 범위 전체에서 예시 경계 안이지만 G+ y1은 [−0.3966,−0.2644] V로 완전히 벗어난다. G− y2는 [−0.378,−0.252] V, G+ y2는 [0.0124,0.0186] V다. 전체 응답을 요구하면 두 상태 모두 대체할 수 없다. 이는 공개 식별 모델의 계산 결과이며, 반도체 실제 수치가 아니다. 원래 논문에서 위 A/B 조치의 동등성 실험을 보고했다는 뜻도 아니다.

실행 재현 코드(외부 데이터 다운로드 불필요):

~~~python
import numpy as np
from scipy.stats import t

rng = np.random.default_rng(103)
regimes = [
    ("train", np.array([[3.11, 2.04], [1.71, 3.24]])),
    ("held",  np.array([[1.69, 3.33], [3.11, 1.97]])),
]
alpha, delta, n = 0.05, 0.02, 30
u0 = np.array([0., 0.])
ua = np.array([.10, 0.])
ub = np.array([0., .15])

for name, G in regimes:
    q = rng.uniform(.8, 1.2, n)
    Y0 = q[:, None] * (G @ u0)
    YA = q[:, None] * (G @ ua)
    YB = q[:, None] * (G @ ub)
    RA, RB = YA - Y0, YB - Y0
    D = RA - RB
    for k in range(D.shape[1]):
        x = D[:, k]
        m = x.mean()
        se = x.std(ddof=1) / np.sqrt(n)
        half = t.ppf(1-alpha, n-1) * se
        lo, hi = m-half, m+half
        pL = t.sf((m+delta)/se, n-1)
        pU = t.cdf((m-delta)/se, n-1)
        verdict = ("equivalent" if -delta < lo and hi < delta
                   else "different" if hi < -delta or lo > delta
                   else "inconclusive")
        print(name, k+1, RA[:, k].mean(), RB[:, k].mean(),
              m, lo, hi, max(pL, pU), verdict)
~~~

**의미:** 하나의 지표와 하나의 운전점으로 대표 레버를 정하면 잘못 대체할 수 있다는 구체적 반례다. 이 예제의 단일 조치량은 작게 설정했으나 실제 장치의 선형 범위 여부는 별도 검정되지 않았다. DC만 보았으므로 과도응답, 포화, 안전, 에너지, 비용 및 실제 회복 결과까지 동일하다고 말할 수 없다. 근거: Johansson (2002) 위 URL 및 TOST 문헌 https://lakens.github.io/statistical_inferences/09-equivalencetest.html .

### 6.4 AMS 내부에서의 실험 계약(제안)

**검증 목적:** 가지 내 대체성 검증의 효과가 현행 추천 대비 실제 해결을 악화시키지 않으면서 평가 호출을 절약하는지 판정한다. 초기 실험에서는 단순한 상태별 쌍의 수치 검정을 우선한다. 어떤 가지의 효과가 확인되기 전까지 임의로 후보 수를 상위 고정 개수로 줄이지 않는다.

| 실험 팔 | 동작 | 평가 목적 |
|---|---|---|
| B0 현재 제품 | 현재 랭킹, 피시본, 확률 트리, 추천 및 현재 what-if 예산 그대로 | 정책 비교 기준 |
| B1 상관 가지 대표 | 현재 가지 내 단일 대표를 뽑는 가설적 가지 압축; 현행이 실제로 이를 쓰는지는 별도 확인 | 위험한 단순 가정을 비교하기 위한 오프라인 팔 |
| B2 반응 검증 | 유효한 상태·조치량 범위의 입증된 대체 쌍만 병합, 나머지는 별도 후보 | 제안 방법 |
| B3 무압축 오프라인 | 모든 실행 가능한 단일 레버를 독립 평가 | 의사결정 예산 제한 없는 비교 상한/후회값 기준; 운영 정책 아님 |
| O 표적 정답 정비 | 실제 고장 설비를 정비하되 기존 권한 및 물리 전제 충족 | 오라클; 모델·레버 작동 여부 진단만, 추천 성능 산정과 분리 |
| 0 현행 조치 유지 | 해당 이벤트에서 이미 예약된 조치·자동제어 유지 | 자연 종료 및 기존 정비의 대조 |

실험 계약:
1. 먼저 62 고정 시점과 81 채점 이벤트의 관계, 평가 불가 사유와 기존 경제 계약을 고정한다. 표본 구성이 중첩되면 그룹 ID를 남긴다.
2. 후보는 현행 파이프라인이 발견한 원인-레버 연결 및 당시 조절 가능한 값에서 나온다. 참조 팔과 후보를 실행할 수 없으면 이유를 기록하고 공통 실행 가능 집합을 명시한다. 소모품 승인 중복 금지는 하드 조건이다.
3. 독립 블록을 사건 유형·설비·상태로 구성한다. 같은 스냅샷·시드·외생 사건열에서 0/a/b를 실행한다. 스냅샷 복원 시험과 동일 조치 재실행이 일치하는지 점검한다. 시뮬레이터 정책 버전·커밋·지표 버전·H를 동결한다.
4. 학습에서는 관측 거리, 반응 거리, 상태별 조치량 및 군집 후보를 정한다. 독립 검증에서는 쌍별 동등성·물리 해소·비용·안전 검사를 한다. 최종 정책 비교는 추가로 동결한 사건/시드에서 수행한다. 사건과 시드 묶음이 학습·검증·최종 시험에 교차 유입되지 않도록 한다.
5. 상태별 후보가 희소하면 미검증 표시하고, 오프라인 추가 시험을 진행하되 검증되지 않은 상태에 승격하지 않는다. 예를 들어 충분히 검증된 full power에서만 대체를 허용하고 ramp-up 또는 다른 설비를 홀드아웃으로 남긴다. 각 상태의 실제 사례 수는 not found. 확보한 자료에 따라 구체적인 분할을 사전 등록한다.
6. 현재 제품의 120초 벽시계 예산을 모든 온라인 비교 팔에 공평하게 적용한다. 오프라인 무압축 팔은 운영 예산을 넘길 수 있는 별도 오라클이다. 후보 수, 완료된 시뮬레이션 수, 전체 소요 시간, 실패/timeout, 선택된 조치 및 미평가 후보를 계측한다.
7. 실제 실패율, 해결률, 현행 경제 계약과 비용을 비교한다. 평균 비용이 같은데 특정 시드에서 손해가 발생했다면 현재 계약이 시드마다 무손실을 요구하므로 그대로 실패로 기록한다. 계약 변경이 필요하면 F103 외 별도 승인으로 다룬다.

방법론 근거: NIST 블록/OFAT https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm ; https://www.itl.nist.gov/div898/handbook/pri/section2/pri212.htm ; CRN Glasserman & Yao https://doi.org/10.1287/mnsc.38.6.884 ; 동등성 Lakens https://doi.org/10.1177/1948550617697177 ; 외부 전이 Pearl & Bareinboim https://doi.org/10.1214/14-STS486 . 구체적 팔과 채점 방식은 본 연구 제안이며 AMS에서 실행 완료한 것이 아니다.

### 6.5 최소 기록 형식 및 비교 지표(제안)

한 실행 결과는 다음 스키마를 가지도록 한다.

~~~text
run_id, block_id, snapshot_hash, event_id, seed, rng_stream_version,
operating_state, equipment_id, fault_family_eval_only,
decision_timestamp, observation_window_end, policy_version,
branch_id, action_id, action_version, action_target, action_dose,
action_dose_unit, available_at_decision, unavailable_reason,
baseline_action_id, controller_version, horizon_seconds,
physically_cleared, economic_clause_pass, resolved,
recovery_seconds, censored, quality_loss, quality_loss_unit,
good_units, good_unit_type, cost, cost_unit, energy_kwh,
constraint_violation, simulator_wall_seconds, rollout_status
~~~

비교 자료에는 0/a/b의 동일 블록 ID가 있어야 한다. 권한상 불가·실행 실패와 물리 효과 없음은 별도 상태로 남긴다. 결과를 모르는 후보를 0 효과라고 기록하거나 누락하지 않는다.

정책 수준 지표:
- 최종 해결률 = 기존 판정 계약을 통과한 채점 이벤트 수 / 모든 채점 대상 이벤트 수.
- 대체 허용 범위(coverage) = 최소 한 개의 검증된 대체 후보가 존재하는 결정 수 / 전체 결정 수. 별도로 실행 가능한 후보가 둘 이상인 결정 분모를 표시.
- 잘못 병합 비율 = 검증에서 비동등 또는 필수 제약 위반이 확인된 승인 쌍 수 / 재평가한 승인 쌍 수. 미확정은 별도 집계.
- 선택 후회(regret) = $\max_{a\in A(I)}U(Y^a)-U(Y^{\pi(I)})$, U는 고정된 이익 방향 효용. 단위는 U와 같음. 하드 제약을 어긴 조치에는 효용 계산 이전 탈락 적용.
- 후보 평가 절약률 = $1-\sum_i N^{B2}_i/\sum_i N^{B0}_i$ (B0의 분모가 양수일 때). 실제 절약이 없으면 0이며 평가 호출과 벽시계 시간을 각각 기록.
- 정책 비교는 동일 이벤트/시드의 B2−B0 짝으로 계산한다. 평가 성공한 사례만 남기는 분석을 피한다.

위 지표들은 프로젝트용 정의이며 공개된 AMS 결과가 아니다. 짝 비교 및 상태/행동 중복의 방법론 참고: https://doi.org/10.1287/mnsc.38.6.884 ; https://proceedings.mlr.press/v161/baram21a.html .

### 6.6 무엇이 가설을 무효화하는가

| 관측 결과 | 판단 및 대응 |
|---|---|
| 같은 가지의 어느 쌍이 필수 지표에서 동등성 경계를 명백히 초과 | 가지의 무조건적 대체성 가설 반증. 해당 상태의 레버를 분리 |
| 차이 CI가 동등성 한계와 겹침 | 검증 불충분. 비동등 입증과 구별하되 대표 승격 금지 |
| 평균은 동등하나 특정 상태에서 고장 해소 방향이 반전되거나 위험 조치 발생 | 포괄 대체성 반증. 상태별 분리 또는 중단 |
| a/b가 둘 다 유지 팔과 차이가 없거나 사건이 자연 종료 | 효과 없는 조치의 동등성일 수 있음. 해결 레버로 인증하지 않음 |
| 조치 가능 집합이 다름 | 무조건 병합 불가. 양쪽이 가능한 범위에만 조건부 비교 |
| B2의 검증된 쌍이 최종 미사용 사건에서 반복적으로 비동등 | 일반화 실패; 가지/조건 키 또는 물리 모델 재검증 |
| B2가 현재 B0와 비교하여 경제 계약, 해결률 한계, 안전 조건을 위반 | 온라인 배포 거부 |
| B2가 평가 시간을 줄이지 못하거나 오라클 대비 후회가 증가 | 대체 압축의 제품 가치가 입증되지 않음. 연구 채택과 제품 배포를 분리 |
| 오라클 직접 정비조차 물리 해소하지 못함 | 조준 문제가 아닌 레버·시뮬레이터 또는 측정 오류 가능성 우선 확인 |

위는 사전 반증 계약 제안이다. 통계적 동등성 입증의 방향: Schuirmann https://pubmed.ncbi.nlm.nih.gov/3450848/ ; Lakens https://lakens.github.io/statistical_inferences/09-equivalencetest.html . 운전점 교차응답 문제의 실험 근거: Johansson https://people.kth.se/~kallej/papers/mimo_zero_automat02.pdf .

## 7. 구현 권고 및 기존 AMS 구조와의 연결

기존 피시본에서 원인·설비·레버 후보를 만드는 진단 단계는 유지한다. 그 결과를 받아 별도의 **상태 조건부 레버 대체 관계**를 구성한다. 대체성이 증명된 쌍을 확률 트리/관리경로에서만 축약하며, 원래 진단 가설은 버리지 않는다. 본 연구의 제안 구조:

~~~text
상태 식별 → 정보 간격 → 패턴 → PCA → 랭킹 → 피시본(진단 후보)
                                      ↓
                              실제 실행 가능 조치 매핑
                                      ↓
                      상태별 개입응답 / 동등성 근거 레지스트리
                       ├─ 검증됨: 허용 범위 안에서 대표 선택
                       ├─ 비동등: 별도 후보
                       └─ 미확정: 별도 후보 또는 오프라인 검증
                                      ↓
                          확률 트리 → 관리 경로 → 레버 추천
                                      ↓
                      현행 정책 대비 what-if 및 경제/물리 판정
~~~

확률 트리의 원인 확률 $P(\text{cause}\mid I)$와 조치 성공 확률 $P(Z^a=1\mid I)$를 분리한다. 예컨대 원인 c에 대해 가용한 가정 아래 $\sum_c P(Z^a=1\mid I,c)P(c\mid I)$를 사용할 수 있지만 이는 정확한 조건부 조치 성공 모델이 있어야 한다. 단순히 원인 확률이 비슷하다는 이유로 대체시키지 않는다. 인과 추론 배경: Pearl (2009) https://escholarship.org/uc/item/6d71p32b .

레버 관계 레코드는 state, target class, allowable dose, valid range, pair identifiers, metrics, margins, paired n, interval, feasibility conditions, evidence run hash, model version, verdict, invalidation reason을 가진다. 대체 승인 범위는 모델/제어기/공정 상태 버전이 바뀌면 재검정한다. 대표 선택은 경제성과 실행 가능성, 응답·위험 계약을 반영해야 하며 상관 랭킹만 사용하지 않는다. 검증된 관계라도 이벤트에서 현재 대표가 실행 불가하면 원래 후보로 되돌린다. 이 레코드 구조는 F103 제안이다.

특히 지금의 AMS에 대한 실무 우선순위:
- 설비: 같은 가지의 서로 다른 설비 정비를 대체한다는 가정을 먼저 반증 시험. 표적 정비 5/5 물리 해소라는 내부 증거는 목표 조준 개선의 필요성을 보여주지만 다른 설비를 정비해도 된다는 근거는 없다.
- 소모품: 이미 승인된 정비를 다시 실행할 수 없는 경우에는 대체 레버 존재 여부와 추천 불가를 표시한다. 조치 후보가 없는 사건에 허위 레버를 생성하지 않는다.
- 사람·사고·차량: 자연 종료와 실제 조치 단축을 유지 팔과 비교한다. 이미 끝날 사건의 사후 정상 상태만으로 성공 처리하지 않는다.
- 비용: 물리 해소와 경제 계약을 각각 기록한다. 물리적으로 효과가 동일해도 정비 비용, 정지 시간 등의 차이로 경제적 대체가 불가능할 수 있다.
- 평가 예산: 오프라인에서 대체성 관계를 선행 구축하되, 실제 120초 안의 해결률과 비용이 개선되는지 별도 측정한다. 79초라는 내부 단일 평가 시간을 다른 모든 조치/상태에서 고정값으로 가정하지 않는다.

위 우선순위는 제공된 내부 01-FACTORY-SIM-BRIEF.md를 근거로 한 해석이며 외부 원시 자료 URL: not found. 일반적인 실험 방법론 근거는 NIST https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm 및 Johansson https://people.kth.se/~kallej/papers/mimo_zero_automat02.pdf .

## 8. 확립된 것, 관행, 미확립인 것의 최종 분리

| 분류 | 이번 조사에서 결론 낼 수 있는 범위 |
|---|---|
| 확립 | 관측과 개입의 구분, 상관거리·PCA의 정의, 조건부 짝 비교, 사전 한계 TOST, CRN의 분산 관계, 국소 MIMO 전달함수의 응답 차이 |
| 관행 | 피시본을 통한 원인 조직, OFAT로 개별 입력 탐색, 응답 행렬·블록 설계, 오프라인 시뮬레이션 비교 |
| 조건부 경험 근거 | 4수조에서 밸브 설정·제어기에 따른 동특성 차이; 실제 Causal Chamber에서 단일 목표 개입 자료 제공 |
| 미확립 / not found | 피시본 가지의 보편적 레버 동등성; 12단계 반도체 라인 전반의 레버별 paired 시정 효과; 공장별 허용 오차; F103의 실제 개선률·실패율·필요 표본 수 |
| 본 연구 제안 | 다중 출력과 운전상태별 동등성 레지스트리, 독립 검증, 현재 제품 대비 예산 내 정책 평가 |

출처: ASQ https://asq.org/quality-resources/fishbone ; Pearl https://escholarship.org/uc/item/6d71p32b ; Jolliffe & Cadima https://doi.org/10.1098/rsta.2015.0202 ; NIST https://www.itl.nist.gov/div898/handbook/pri/section2/pri212.htm ; Glasserman & Yao https://doi.org/10.1287/mnsc.38.6.884 ; Schuirmann https://pubmed.ncbi.nlm.nih.gov/3450848/ ; Johansson https://people.kth.se/~kallej/papers/mimo_zero_automat02.pdf ; Gamella et al. https://www.nature.com/articles/s42256-024-00964-x .

조사 한계 및 독자 확인 사항: 일부 논문 원문 재열기가 로봇 확인·접근 오류로 막혀 저자 제공 요약·검색으로 반환된 원문 텍스트·공개 문서로 확인 가능한 부분만 사용했다. 특히 Johansson의 2000 PDF와 ZIP은 다운로드 검증하지 못했고, 2002 PDF 본문은 확인했지만 페이지 이미지 조회가 실패했다. Causal Chamber 프로토콜 및 라이선스는 열어 읽었으나 원 CSV 전체 다운로드·실험 결과 재분석은 하지 않았다. TE와 BOSCH 원시 파일 역시 다운로드하지 않았다. 실제 AMS 소스코드와 이벤트별 원시 로그를 조사하거나 물리 실험을 수행하지 않았으며, 6.3절만 공개 식별 모델에 기반한 가상 블록 수치 계산을 실행했다. 제안한 거리, 지표, 실험 팔, 사례의 조치량·오차·시드 수는 연구 설계상의 선택으로서 프로젝트 승인값이 아니다. 직접적인 AMS 레버 대체성 검증 결과는 not found.

## 9. 최종 권고 → 근거 URL 매핑

| 우리 사례에 대한 권고 | 지지하는 출처 URL |
|---|---|
| 피시본은 진단 가설 분류로 유지하고 가지 내부 레버의 무조건적 대체 가능성을 제거 | https://asq.org/quality-resources/fishbone ; https://escholarship.org/uc/item/6d71k47m |
| 상태·조치량·정보 시점을 고정하고 실행 가능한 단일 개입만 0/a/b 대조 | https://miguelhernan.org/whatifbook ; https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm |
| 관측 상관 거리와 개입 반응 거리를 분리, 직접 검정 전에는 군집을 후보로만 사용 | https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.distance.correlation.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.cluster.hierarchy.complete.html ; https://doi.org/10.1098/rsta.2015.0202 |
| 다중 응답과 상태별 시간 동특성, 교차영향·비용을 확인 | https://people.kth.se/~kallej/papers/mimo_zero_automat02.pdf ; https://doi.org/10.1214/14-STS486 ; https://proceedings.mlr.press/v161/baram21a.html |
| 같은 시작 상태와 외생 조건에서 짝 차이를 계산, 독립 짝 단위 추론 | https://doi.org/10.1287/mnsc.38.6.884 ; https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm |
| 사전 정의된 물리 단위의 한계와 TOST, 이진 결과의 적절한 짝 구간 사용; 다중 승인 오류 제어 | https://pubmed.ncbi.nlm.nih.gov/3450848/ ; https://doi.org/10.1177/1948550617697177 ; https://pubmed.ncbi.nlm.nih.gov/9839354/ ; https://www.jstor.org/stable/4615733 |
| 외부 실제 개입 검증 자료로 Causal Chamber, 재현 수조 실험 활용 | https://www.nature.com/articles/s42256-024-00964-x ; https://github.com/juangamella/causal-chamber/tree/main/datasets/lt_interventions_standard_v1 ; https://github.com/decenter2021/quadruple-tank-setup |
| TE 개정판으로 추가 상태별 대조를 생성하되 기성 fault 데이터와 시정 조치를 혼동하지 않음 | https://depts.washington.edu/control/LARRY/TE/download.html ; https://doi.org/10.1016/j.ifacol.2015.08.199 ; https://doi.org/10.7910/DVN/6C3JR1 |
| 검증된 조건부 쌍만 대표로 압축하고 현재 추천 대비 최종 홀드아웃에서 해결·경제·시간을 평가 | https://proceedings.mlr.press/v101/asadi19a.html ; https://doi.org/10.1214/14-STS486 ; https://lakens.github.io/statistical_inferences/09-equivalencetest.html |
