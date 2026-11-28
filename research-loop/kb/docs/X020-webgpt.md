---
id: X020-webgpt
question_id: X020
domain: simulation-evaluation
source: webgpt
title: 동시 부족의 인과 기여 배분
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #20 — 동시에 모자란 부품 때문에 발생한 정지 비용을 특정 품목이나 배송에 자의적으로 몰아주는 오류를 줄여야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X020 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X020 연구 보고서 — 동시 결품·상류 배송 밀어내기에 대한 개입 기반 인과 귀속

**작성일:** 2026-11-28  
**판정:** 조건부 채택 권고. 실제 생산량을 결과로 삼는 전역 상태 재생 기반 Shapley를 1차 검증 대상으로 채택한다. DoWhy-GCM은 비교 연구·분포 변화 진단에 사용한다. 본 보고서는 외부 문헌 확인과 별도로 작성·실행한 작은 결정론적 모형의 결과이며, 실제 TAKT 엔진에서의 정확성·성능 합격을 선언하지 않는다.

## 0. 요약 및 근거의 수준

**답은 가능하다. 단, 무엇을 복구하는 반사실 세계인지 먼저 정의해야 한다.** 조립 라인의 A와 B가 동시에 부족해 어느 하나만 공급해도 생산이 회복되지 않는다면, 두 공급 메커니즘을 각각, 함께 복구해 실제로 완성된 차량 수의 차이를 구한다. 두 순서의 한계효과를 평균하면 한쪽 결품에 정지 전체를 임의 배분할 필요가 없다. 총 회복량을 초과하지 않는 정확한 분해는 Shapley의 효율성 성질에서 나온다. 출처: L. S. Shapley (1953), *A Value for n-Person Games*, Contributions to the Theory of Games II, Princeton University Press, pp. 307–318, https://doi.org/10.1515/9781400881970-018 ; 재록 https://doi.org/10.1017/CBO9780511528446.003 .

다만 이것은 자연적으로 존재하는 유일한 물리적 책임 비율이 아니다. 플레이어의 정의, 정상화할 메커니즘, 대체 배송 규칙, 관측 시점, 시간창, 결과량에 의해 값이 달라진다. Shapley의 공리는 **주어진 게임**의 배분 규칙을 정할 뿐이다. 구조적 인과 가정과 별개이다. 출처: Pearl (2009), *Causal inference in statistics: An overview*, Statistics Surveys 3, https://escholarship.org/uc/item/6d71p32b ; Heskes, Sijben, Bucur, Claassen (2020), NeurIPS 33, https://proceedings.neurips.cc/paper_files/paper/2020/hash/32e54441e6382a7fbacbbbaf3c450059-Abstract.html .

| 구분 | 판정 |
|---|---|
| 확립된 수학 | 완전한 연합 가치함수에 대한 효율성, 대칭성, 더미 성질, 순열 평균; 동일 사건을 고정하는 구조적 반사실의 정의 |
| 확립된 문헌 결과 | 2021년 AISTATS의 메커니즘 교체에 의한 분포 변화 귀속, 2022년 ICML의 이상치 귀속, 2024년 ICML의 다중 강건 추정 |
| 일반 실험 관행 | 동일 시드 짝비교, 독립 반복, 전체 네트워크 재생, 층별 평균과 신뢰구간, 공통 기준판의 공분산 보존 |
| 본 연구 설계/가정 | 생산 완성 수량을 가치함수로 정의; 자원·법규 제약을 만족하는 복구 조합, 전역 재생, 독립 메커니즘 그룹화, 계측 구조 |
| 논쟁/미확립 | 제약으로 불가능한 연합을 어떻게 정의할 것인가, 반사실 개입의 현실적 구현, 시간창·플레이어 분할의 선택, 실제 공장에의 외적 타당성 |
| not found | 자동차 인바운드 다품목 동시 결품 및 상류 배송 밀어내기의 모든 연합을 실제 공장 자료로 재생해 완성 차량 단위 Shapley를 검증한 공개 연구·데이터; TAKT 실제 엔진의 검증 결과·연합별 실행시간 |

수학·인과·문헌 근거: https://doi.org/10.1515/9781400881970-018 ; https://proceedings.mlr.press/v130/budhathoki21a.html ; https://proceedings.mlr.press/v162/budhathoki22a.html ; https://proceedings.mlr.press/v235/quintas-martinez24a.html ; https://doi.org/10.1287/mnsc.38.6.884 ; https://miguelhernan.org/whatifbook .

### 0.1 조사 범위 및 내부 전제

일반 채팅에서 웹 검색으로 지정 시드 3개를 열고, 원 논문 PDF의 가정·방법·실험·한계 부분, 공식 라이브러리 코드/문서, 생산 병목과 공급망 파급 실증, 시뮬레이션 실험 방법을 추가 탐색했다. 검색어 계열은 causal structure-based RCA, distribution change attribution, causal/asymmetric Shapley, feasible coalition/precedence constraints, manufacturing throughput sensitivity, supply chain disruptions/input specificity, common random numbers, stratified sampling, RCA benchmark였다. 체계적 문헌고찰의 전수검색이나 실제 공장 감사는 아니다. 일부 DOI 본문 및 PDF 페이지 이미지가 열리지 않아 확인 가능한 초록/저자 기관 페이지 및 PDF 텍스트 범위만 사용했다. 확인 불가한 수치는 추정하여 채우지 않았다.

프로젝트 제공 자료 00-PROJECT-BRIEF.md(2026-11-28, 내부 잠정 기록)에 따르면 물류 판은 허브, 상류 부품 공장, 조립 공장 및 트럭으로 구성되며, 조립은 모든 BOM 부품·수요·유휴 생산설비 조건을 충족할 때 배치를 시작한다. 1틱=30초, Leipzig 판 24,780틱(약 8.6일), 재고는 (공장, 품목)별 단일 수량, 저장/복원·분기 재생 기능은 존재하나 전역 결합으로 빠른 경로 분기가 발생한다. 기존 장부는 정지·지각·트럭·재고 등 비용, 기존 판정 계약은 비용/정시율/법규/신규 막힌 작지 등이다. 이 내부 설명은 외부 출판 근거가 아니며 독립 검증 URL은 **not found**. 본 보고서는 내부 코드·실행 로그의 실제 재현을 수행하지 않았다.

모든 숫자 중 논문 수치는 해당 URL을, 아래 작은 모형의 숫자는 본 보고서의 재현 코드와 가정을 근거로 한다. 운영 권고 수치(연합 크기, 허용 오차 등)는 검증 계약 초안으로서 문헌상 보편 기준이 아니다.

## 1. 인과 단위, 관측, 개입과 자원 제약

### 1.1 단위의 세 층

| 층 | 정의 및 단위 | 금지 |
|---|---|---|
| 결과 귀속 단위 | 하나의 판 × 외생 사건 실현값 × 개입 전 저장 상태 × 고정 종료시각; 전역 네트워크 하나의 반사실 결과 | 정지 틱 하나를 독립 인과 단위로 취급 |
| 메커니즘 단위(플레이어) | 예: 공급업체 A의 특정 출고 지연 사건, 공유 트럭의 우선순위 변경 사건, 도크 장애, 상류 생산 장애; 지속 구간·복구 규칙까지 명시 | 동일 원인의 파생 결품, 생산 감소, 지연 수치까지 별개 원인으로 합산 |
| 통계 반복 단위 | 독립 생성한 판-시드 또는 공통 외생 충격을 공유하는 시드 묶음; 같은 묶음의 모든 연합/정책을 함께 보관 | 틱·작지·차량·연합·순열을 독립 반복으로 세어 표준오차를 축소 |

한 트럭의 배송이 다른 공장의 배송에 영향을 주므로 개별 공장/부품 간 간섭(interference)은 모델 안에 포함해야 한다. 한 시드의 전체 연결망을 묶는 이유이다. 출처: Zhang, Mohan, Pearl (2023), *Causal Inference under Interference and Model Uncertainty*, CLeaR, PMLR 213:371–385, https://proceedings.mlr.press/v213/zhang23a.html ; Hernán & Robins (2020), *Causal Inference: What If*, Chapman & Hall/CRC, https://miguelhernan.org/whatifbook .

### 1.2 동적 구조모형

프로젝트용 정의(구조적 인과 모델의 동적 확장):

$$
X_{t+1}=F_{M,t}(X_t,A_t,U_t),\qquad
A_t=\pi_t(H_t^{obs}),\qquad Y=G(X_{0:T}).
$$

- $t$는 틱, $T$는 고정 종료 틱. $X_t$는 전역 상태: 재고, 공정 WIP, 수요/작지, 차량 위치·적재·운전자 시계, 도크/예약, 이벤트 큐, 누적 장부 등.
- $M$은 메커니즘 집합(생산 가능량, 출고, 운송, 정책 선택, 도크 서비스 등). $F_{M,t}$는 사건 전이 함수. $A_t$는 배차·출고 등 행동, $H_t^{obs}$는 그때 실제로 관측 가능한 이력.
- $U_t$는 외부 수요 실현, 고장 발생, 교통 충격 등 명시적 외생변수. 통제할 수 없는 외생 수요·법규는 고정한다. $Y$는 완성량(대).
- 시간 전개 그래프에서 같은 틱 내 사건은 실제 엔진의 순서(event phase, priority, tie-break)를 기록하여 방향을 정한다. 반복 연결은 다음 시간층의 원인으로 표현한다. 생산·운송·배차 상호작용은 제거하지 않는다.

개념 근거: Pearl (2009), https://escholarship.org/uc/item/6d71p32b ; Budhathoki et al. (2022), §1, https://proceedings.mlr.press/v162/budhathoki22a/budhathoki22a.pdf . 동적 상태 구조 자체는 본 보고서 제안이다.

### 1.3 물리 제약을 명시한 개입

품목 $k$, 공장 $p$, 배치 제품 $j$, 차량 $r$에 대해 아래는 엔진의 모델을 바꾸라는 제안이 아니라 **재생 검증용 제약의 예**이다.

$$
I_{pk,t+1}=I_{pk,t}+R_{pk,t}+P_{pk,t}-L_{pk,t}
-\sum_j b_{jk}z_{pj,t}-W_{pk,t}.
$$

$I$ 재고[개], $R$ 입고[개/틱], $P$ 생산 입고[개/틱], $L$ 출고[개/틱], $W$ 폐기 등 기타 실제 기록된 차감[개/틱], $b_{jk}$ 배치당 BOM[개/배치], $z$ 시작 배치 수[배치/틱]. 틱 경계 안에서도 잔고가 음수가 되어서는 안 된다. BOM 공급 가능 조건, 배치 시작 직전 재고 $I^{pre}$:

$$
z_{pj,t}\le \min_{k:b_{jk}>0}\left\lfloor I^{pre}_{pk,t}/b_{jk}\right\rfloor
$$

동시에 유휴 설비, 미충족 수요, 생산능력과 기타 배치의 소비 제한을 적용한다(여러 제품이면 합산 차감 제약).

$$
\sum_k w_k q_{rk,t}\le W_r,\quad
\sum_k a_k q_{rk,t}\le V_r,\quad
\sum_{r} 1\{r\text{가 도크 }d\text{ 점유}\}\le D_d.
$$

$q$ 차량 내 적재[개], $w_k$ 개당 질량[kg/개], $W_r$ 중량 한도[kg], $a_k$ 개당 체적[m³/개], $V_r$ 체적 한도[m³], $D_d$ 동시 도크 용량[대]. 실제 적재 단위·혼적·하역·부품 호환성·운전자·도로·근무 시간 제약은 엔진 정의를 따른다. 같은 차량/운전자가 같은 시간에 두 운송을 할 수 없다. 법규는 국가·판별 기존 검사를 그대로 실행한다. EU 근거는 Regulation (EC) No 561/2006, 특히 Articles 6–9, https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ . 프로젝트 내부 구현 숫자는 법령 자체의 완전한 구현으로 간주하지 않는다.

| 개입 ID | 적법한 의미(예) | 불가능/잘못된 개입 |
|---|---|---|
| M1 공급 출고 지연 복구 | 지연 발생 전 상태에서 정상 출고 함수 또는 실제 존재하는 안전재고 사용 규칙으로 교체; 생산·재고·운송 필요 | 조립 재고를 아무 공급원 없이 +100 |
| M2 상류 배송 밀어내기 복구 | 같은 차량·도크로 대체 우선순위/경로 선택; 밀려난 주문도 다시 계산 | 같은 트럭의 기존 운송을 보존하면서 동시 운송 추가 |
| M3 상류 생산 장애 복구 | 정상 처리율/가동 메커니즘; 투입 원자재와 가용 설비는 필요 | 부품 부족인데 가공품을 순간 생성 |
| M4 운송 정책 비교 | 기존 관측 정보에서 실행 가능한 대안 정책; 재생 중 정책을 다시 호출 | 미래의 실제 고장 시각/배송 실적을 현재 입력으로 사용 |
| M5 외생 사건 정상화 | 사건 발생 메커니즘 자체를 제거하는 설명적 반사실(고장 예방 연구 등) | 실제 운전시간·수요·법규를 몰래 변경 |

M1–M5는 가능한 분류 예시이며 동시에 무조건 플레이어로 등록하는 목록이 아니다. 정책 효과와 사건 예방 효과를 서로 다른 게임으로 보관한다. 복구 후 발생한 모든 하류 사건을 재계산한다. 실제 개입이 well-defined여야 한다는 원칙: Hernán & Robins (2020), https://miguelhernan.org/whatifbook ; 메커니즘 자율성 전제: Budhathoki et al. (2021), https://proceedings.mlr.press/v130/budhathoki21a/budhathoki21a.pdf .

### 1.4 계측 및 시간 정보

| 기록 | 의사결정 시점에 관측 | 사후 재생/평가에만 사용 |
|---|---|---|
| 재고·수요 | 현재 잔고, 공개된 작지·BOM·납기·예정 입고, 센서에서 가용한 정보 | 사후 확정 실제 입고 및 소비, 누락 사건 검증 |
| 운송 | 현재 차량 위치/적재, 운전자 시계, 도크 대기, 당시 알고 있던 예상 경로·ETA | 미래 실제 통행, 고장, 운송 취소, 정상화 시 달라진 이벤트 |
| 배차 | 당시 후보 집합, 점수, 선택/탈락 사유, 알고리즘 버전 | 사건 주입 ID, 반사실의 차이, 미선택 후보의 성과 |
| 상류 생산 | 관측된 WIP·공급·가동 가능성 | 실제 완료 시각, 주입 고장 원인, 반사실에 따른 생산량 |
| 저장 상태 | 정책이 허용된 관측 정보만 사용 | 재생기는 전체 상태·큐·랜덤 테이프에 접근; 정책과 접근 권한 분리 |

권장 event schema: scenario_id, seed_cluster_id, checkpoint_id, tick, phase, stable_event_id, event_type, actor_id, item_id, qty, src, dst, order_id, parent_event_ids, mechanism_id, decision_id, observed_as_of, pre_state_hash, post_state_hash, RNG_key, policy_hash, ledger_delta, constraint_checks. 누락 필드는 unknown으로 기록한다. 정지 사건에는 단일 blocker가 아니라 모든 결품 품목, 부족량, line-free/demand 여부를 저장한다. 관측된 사실, 추론된 경로, 주입 원인 레이블 및 계산된 귀속 값을 서로 다른 자료형으로 보존한다.

상태 복원은 최초 영향을 받은 사건보다 이전이어야 한다. 관찰된 정지 시점에 저장 상태를 고정하고 과거에 일어났어야 할 배송을 수정하는 것은 불일치이다. 미래 외생변수의 같은 실현값을 재사용하는 사후 counterfactual과 현재 이용 가능한 정보에서 조건부 미래를 샘플링하는 prospective action evaluation을 분리한다. 근거: Pearl (2009), https://escholarship.org/uc/item/6d71p32b ; Hernán & Robins (2020), https://miguelhernan.org/whatifbook .

## 2. 가치함수와 보존식

### 2.1 출력, 손실, 분모

고정 구간 $[t_0,T]$에서 완료된 양품 차량만 센다.

$$
Y_p(S;u)=\sum_{e:\,plant(e)=p,\ t_0<t_e\le T,\ e=\mathrm{good\ completion}}q_e(S;u),\quad
Y(S;u)=\sum_{p\in\mathcal P_A}Y_p(S;u).
$$

$S$는 정상화할 플레이어의 부분집합, $u$는 저장 상태와 동일 외생 사건의 실현, $t_e$ 완료 틱, $q_e$ 완성 차량 수[대], $\mathcal P_A$는 대상 조립 공장 전체 집합. 경계 이벤트 처리는 실제 엔진 계약과 일치시키고 사전 고정한다. 시작 배치·부품 수량·정지 틱을 완성차 대수로 환산하지 않는다. 모든 구간에 같은 외부 작지/수요를 유지하고, 계획이 조립 제품·품질을 바꿀 경우 동일 수요 대비 양품 정의를 고정한다. 특정 공장의 기여량은 $Y_p$, 전체 순효과는 $Y$로 별도 보고한다.

기준판은 관측된 고장·정책 그대로 $S=\varnothing$; 모든 대상 메커니즘 복구판은 $S=N$:

$$
v_u(S)=Y(S;u)-Y(\varnothing;u),\qquad
L_N(u)=Y(N;u)-Y(\varnothing;u)=v_u(N).
$$

단위 모두 [대/판] 또는 [대/정해진 구간]. $L_N$은 **선택한 실행 가능한 모든 복구의 반사실 순회복량**이지 무조건 모든 정지로 인한 손실이 아니다. $L_N<0$도 허용(나쁜 개입). 완전 복구판과 독립적인 비교 기준 $Y_{ref}$를 정했다면

$$
Y_{ref}-Y(\varnothing)=\sum_i\phi_i+\underbrace{Y_{ref}-Y(N)}_{R_{unexplained}}.
$$

$R_{unexplained}$는 범위 밖 원인, 제약, 다른 고장, 회복 불가능/비교 기준 차이의 잔차이며 임의 배분하지 않는다. 수요 기준 $D_{eligible}$[대]는 공통 평가 기간에 해당하는 고유 수요 코호트의 요구량으로 별도 고정할 수 있다. 공급 충족률 $Y_{eligible}/D_{eligible}$은 같은 코호트의 양품 완성량을 분자로, 요구량을 분모로 사용하며 분모 0은 NA. 전체 완성량 $Y$는 납기 이전/이후 여부와 독립적으로 기록한다. $Y/D$를 쓰려면 분자도 같은 수요 코호트여야 한다.

구간 내 정지 후 추격 생산으로 종료 시 완성량이 같다면 $v(N)=0$일 수 있다. 시간대별 누적 완성곡선, 납기, 장부에는 차이가 남을 수 있으므로 별도 결과량으로 기록한다. 이 정의는 프로젝트 제안이다. Shapley 효율성 출처: https://doi.org/10.1515/9781400881970-018 ; 반사실 출처: https://escholarship.org/uc/item/6d71p32b .

### 2.2 반사실 생성: 구조적 메커니즘 교체

원래 $X_j=f_j(PA_j,U_j)$, 복구 함수 $f_j^*$:

$$
f_j^S =
\begin{cases}
 f_j^* & j\in S,\\
 f_j & j\notin S.
\end{cases}
$$

$PA_j$는 노드 직접 부모, $U_j$는 외생 입력(동일 시드에서 동일 의미를 가진 사건의 값). 모든 하류 노드 재계산. 관찰 데이터로만 접근할 때의 메커니즘 교체 분포:

$$
P_S(x)=\prod_{j\in S}P_j^*(x_j\mid pa_j)
\prod_{j\notin S}P_j(x_j\mid pa_j),\qquad
v(S)=E_{P_S}[Y]-E_{P_\varnothing}[Y].
$$

이 형태는 Budhathoki, Janzing, Blöbaum, Ng (2021), AISTATS 24, PMLR 130:1666–1674의 방법을 평균 결과량에 적용한 것이다: https://proceedings.mlr.press/v130/budhathoki21a.html ; https://www.amazon.science/publications/why-did-the-distribution-change . 독립적으로 교체 가능한 모듈, 구조 불변성, 부모 지원영역이 전제이다. 네트워크에 공유 자원 등 결합이 있으면 분리 가능한 메커니즘으로 모델링하거나 하나의 그룹으로 합치고, 실제 상태 전이에서 물리 제약을 강제한다. 단일 저장 상태의 실제 외생 실현을 사용하는 $v_u$와 두 모집단의 $E[Y]$ 변화 귀속을 혼용하지 않는다.

### 2.3 Shapley 값, 상호작용, 정확한 보존

플레이어 $N=\{1,\ldots,m\}$; $|S|$는 연합 크기(무차원), $m$은 플레이어 수.

$$
\Delta_i(S;u)=v_u(S\cup\{i\})-v_u(S)
$$

$$
\phi_i(u)=\sum_{S\subseteq N\setminus\{i\}}
\frac{|S|!(m-|S|-1)!}{m!}\Delta_i(S;u).
$$

동치인 순열 정의, $\mathfrak S_m$은 모든 순열, $P_i^\sigma$는 순열 $\sigma$에서 $i$ 앞의 집합:

$$
\phi_i=\frac1{m!}\sum_{\sigma\in\mathfrak S_m}
[v(P_i^\sigma\cup\{i\})-v(P_i^\sigma)].
$$

각 순열을 따라 더하면 망원합으로 $v(N)-v(\varnothing)$, 따라서

$$
\boxed{\sum_{i\in N}\phi_i=v(N)-v(\varnothing)=L_N.}
$$

증명은 동일한 연합 집합이면 같은 재생 결과가 나온다는 전제를 요구한다. 단일 순열 한계기여는 일반적으로 순서에 의존한다(정상); 모든 순열을 평균한 값 및 연합 평가 결과가 평가 순서·ID 순서에 따라 바뀌면 오류이다. 효율성·대칭·더미·가법성은 고정 게임의 성질이며 양수 또는 유일한 근본 원인 검출은 보장하지 않는다. 출처: Shapley (1953), https://doi.org/10.1017/CBO9780511528446.003 .

상호작용은 두 원인 $i,j$의 2차 차분(단위 [대]):

$$
\delta_{ij}(S)=v(S\cup\{i,j\})-v(S\cup\{i\})-v(S\cup\{j\})+v(S).
$$

$m=2$에서 $v(\varnothing)=0$, $a=v(\{i\})$, $b=v(\{j\})$, $c=v(N)$:

$$
\delta_{ij}=c-a-b,\qquad \phi_i=a+\delta_{ij}/2,\quad\phi_j=b+\delta_{ij}/2.
$$

상호작용의 대안적 전체 분해(직접 유도, Möbius/연합 배당):

$$
d(K)=\sum_{S\subseteq K}(-1)^{|K|-|S|}v(S),\quad
v(N)=\sum_{\varnothing\ne K\subseteq N}d(K),\quad
\phi_i=\sum_{K\ni i}d(K)/|K|.
$$

둘 중 하나를 총계로 사용한다. $\sum_i\phi_i+\sum_{i,j}\delta_{ij}$는 상호작용을 중복 계산한다. 상호작용 표와 Shapley 표는 별도의 대체 표시이다. 상호작용 정의에는 여러 공리 체계가 있다. 출처: Grabisch & Roubens (1999), *An axiomatic approach to the concept of interaction among players in cooperative games*, International Journal of Game Theory 28:547–565, https://ideas.repec.org/a/spr/jogath/v28y1999i4p547-565.html ; Sundararajan, Dhamdhere, Agarwal (2020), *The Shapley Taylor Interaction Index*, ICML, PMLR 119:9259–9268, https://proceedings.mlr.press/v119/sundararajan20a.html . 이 보고서의 $d(K)$는 완전 분해이지 일반 Shapley-Taylor의 임의 차수 절단과 동일하다고 주장하지 않는다.

기여율 $100\phi_i/L_N$[%]는 $L_N>0$이고 분모를 표시하는 경우에만 제공한다. 음수 기여와 100% 초과 기여가 가능하다. $L_N=0$일 때 비율은 NA. 절댓값 정규화나 음수 클리핑을 하면 signed 보존식이 바뀌므로 금지한다.

### 2.4 정지 장부, 지각 장부와 물리 추적을 분리

기존 장부를 수정하지 않고 별도 결과 벡터를 계산한다. 내부 전제에 따른 예시:

$$
C_{idle}=\sum_{p,t}c_{p,t}^{idle}B_{p,t},\qquad
C_{late}=\sum_{o:\,closed_o\le T}q_o\,c_o^{late}\max(0,closed_o-due_o).
$$

$c^{idle}$[비용/틱], $B_{p,t}$는 기존 엔진의 정지비용 부과 여부, $q_o$[작지 수량], $c^{late}$[비용/(개·틱)], $closed,due$[틱]. 실제 장부의 부과 조건·범위·경계는 기존 코드를 그대로 사용한다. $C_{total}$에는 트럭·연료·감가·임금·보유 등 기존 항목 포함. 비용 절감 귀속을 원하면 새로운 게임 $v^C(S)=C_{total}(\varnothing)-C_{total}(S)$[비용 단위]를 별도 계산한다. 완성량 기여를 비용 기여와 더하지 않는다.

$$
OTIF=\frac{\#\{o: due_o\in[t_0,T],\ closed_o\le due_o\}}{\#\{o:due_o\in[t_0,T]\}}.
$$

여기서 OTIF는 프로젝트의 기존 작지 기준 명칭이다. 미완료 작지는 분모에 있고 분자에는 없으며 분모 0은 NA. 프로젝트가 이미 제기한 종료 미완료 작지 지각비용 0의 장부 결함 의심은 별도 연구 사항이다. 진단용 종료 미결 수량·초과 지각 틱, WIP, 추격 생산을 추가 기록하되 이번 비교의 장부나 OTIF 정의를 변경하지 않는다. 내부 근거: 00-PROJECT-BRIEF.md, 공개 URL not found. 비용/정시율/법규/신규 막힌 작지 판정 계약을 복구판 모두에서 원형 그대로 평가한다. 반사실 물리 가능성과 정책 채택 판정은 별개의 필드다.

| 질문 | 증거 | 결과 단위 |
|---|---|---|
| 무엇과 함께 변했는가? | 상관/예측 SHAP/조건부 관측 통계 | 모델 예측값 또는 통계량 |
| 왜 결품이 생겼고 고치면 얼마나 회복되는가? | 인과 그래프+동일 외생값의 실행 가능한 개입 재생 | 완성 대수, 비용, 정지 틱 각각 |
| 어느 배송이 어느 배치의 실제 물리 부품인가? | 일련번호, 로트, 이동·혼합·변환 기록 | 물리적 추적 |
| 집계 재고에서 배송량을 어떤 작지에 연결할 것인가? | 명시된 FIFO/비례/최적 흐름 등의 수량 배분 규칙 | 회계적 수량 연결 |

프로젝트 재고는 합산 수량이라는 내부 설명에 따르면 로트 정체성은 저장되어 있지 않으므로 실제 물리 배치 추적을 추론한 것처럼 표시하지 않는다. Shapley는 물리 부품 식별도, 예측 SHAP의 상관 관계도 아니다. 개입에 대한 인과 설명은 모형을 조건으로 한다. 출처: Heskes et al. (2020), https://proceedings.neurips.cc/paper_files/paper/2020/hash/32e54441e6382a7fbacbbbaf3c450059-Abstract.html ; Budhathoki et al. (2022), https://proceedings.mlr.press/v162/budhathoki22a.html .

### 2.5 실행 불가능 연합과 공유 자원: 중요한 설계 선택

일반 Shapley를 쓰려면 모든 $S\subseteq N$에 유일한 $v(S)$가 있어야 한다. 개입이 충돌할 때 다음 순서로 처리한다.

1. **기본 권고**: 플레이어는 재고 값이 아니라 메커니즘 교체로 정의한다. 조합을 정책 플래그로 설치하고 동일한 합법적 스케줄러가 자원 경쟁을 해결한다. 지연된 다른 작지도 계속 실행한다. 모든 연합을 재생 가능하도록 설계하고 실제로 제약 검사한다.
2. 독립 교체가 의미 없는 원인(동일 고장 또는 동일 트럭의 서로 양립 불가 명령)은 하나의 그룹 플레이어로 묶는다. 예: 동일 도크 고장으로 A와 B가 함께 지연된 경우 도크 메커니즘 하나. 그룹별 Shapley와 하위 그룹을 다시 배분할 때에는 그룹 총계와 하위 합을 일치시키며 평면 분해와 비교한다. 그룹화가 달라지면 값이 달라질 수 있으므로 민감도 보고.
3. 제약형 게임을 사용해야 한다면 feasible family $\mathcal F$를 명시한다. 모든 순열 중 접두 집합이 $\mathcal F$에 속하는 순열 집합 $\Omega_\mathcal F$가 비어 있지 않고 전체 $N$도 가능하면,
$$
\psi_i=\sum_{\sigma\in\Omega_\mathcal F}w_\sigma\,[v(P_i^\sigma\cup\{i\})-v(P_i^\sigma)],\quad
\sum_\sigma w_\sigma=1,\quad w_\sigma\ge0.
$$
모든 경로가 동일 시작·종료이면 망원합으로 보존된다. 하지만 표준 Shapley의 대칭/가중치 해석이 바뀐다. 선행제약 Shapley 연구: Faigle & Kern (1992), International Journal of Game Theory 21:249–266, https://ideas.repec.org/a/spr/jogath/v21y1992i3p249-66.html ; Frye, Rowat, Feige (2020), NeurIPS 33, https://proceedings.neurips.cc/paper_files/paper/2020/hash/0d770c496aa3da6d2c3f2bd19e7b9d6b-Abstract.html . 위 식은 본 연구의 명시적 선택이지 모든 제한형 게임의 유일한 해법이라는 주장이 아니다.
4. $N$ 자체가 불가능하고 그룹화로도 해결 불가라면 전체 복구량을 정의할 수 없다. 예산별 실행 가능한 대안 효과, Pareto 표, 또는 최적화 기반 게임 $v(S)=\max_{a\in A(S)}[Y(a)-Y(\varnothing)]$를 별도 표시할 수 있다. 이 마지막 정의는 허용된 선택지의 가치이며 실제 실행된 특정 복구의 원인 귀속과 다르다. 미래 외생값을 알고 최적화하면 사후 오라클이지 배치 가능한 정책이 아니다.
5. 불가능한 연합을 0으로 처리하거나 해당 순열을 조용히 버리지 않는다. NA, 불가능 사유, 영향받는 가정, 대안 estimand를 기록한다.

**공유 자원에 의한 음의 상호작용**도 가능하다. 예: 두 복구가 각각 하나의 트럭을 온전히 필요로 한다면 개별 효과의 합은 전체 효과보다 클 수 있다. $\delta<0$은 자원 대체/중복을 표현할 수 있지만 그 자체가 실물의 원인 관계를 증명하지는 않는다. 기여의 부호와 결합 규칙은 모든 연합의 물리적 재생이 타당할 때 해석한다.

## 3. 원문 및 실증 근거

### 3.1 시드 논문 검증

| 연구(저자/연도/학회) | 실제 결과와 대상 | 적용 가능성 및 제한 | 원문 URL |
|---|---|---|---|
| Budhathoki, Janzing, Blöbaum, Ng (2021), AISTATS, PMLR 130:1666–1674, Why did the distribution change? | 부모 조건부 분포 교체의 Shapley; 선형 합성 데이터 및 미국 소득 자료 | 모집단 분포 변화용. 단일 사고의 생산 대수와 다르며 자율성 필요 | https://proceedings.mlr.press/v130/budhathoki21a.html ; https://proceedings.mlr.press/v130/budhathoki21a/budhathoki21a.pdf |
| 동일 연구의 Amazon Science 공식 소개 | 동일 2021년 연구의 저자 소속 기관 소개 | 독립된 두 번째 실험이 아님 | https://www.amazon.science/publications/why-did-the-distribution-change |
| Budhathoki, Minorics, Blöbaum, Janzing (2022), ICML, PMLR 162:2357–2369, Causal structure-based root cause analysis of outliers | 함수적 인과모형에서 노이즈의 이상치 기여; 합성 그래프와 하천 사례 | 희귀성 점수 귀속이며 차량 손실량 아님; 인과 그래프·구조함수·노이즈 복원 가정 | https://proceedings.mlr.press/v162/budhathoki22a.html ; https://proceedings.mlr.press/v162/budhathoki22a/budhathoki22a.pdf |
| PyWhy DoWhy GCM 공식 문서 | distribution_change 및 distribution_change_robust, 메커니즘별 혼합 그래프 표본 생성 | 사후 데이터 기반 비교 및 맞춤 Shapley 계산에 적합; 물류 시뮬레이터의 자원 제약은 별도로 구현 | https://www.pywhy.org/dowhy/main/user_guide/causal_tasks/root_causing_and_explaining/distribution_change.html |

#### 2021 AISTATS — 변화량 귀속의 직접 근거

논문 §7.1 합성 실험은 독립 정규 노이즈를 더하는 선형 모델 $X_n=\sum_{j=1}^{n}U_j$에서 일부 메커니즘의 평균을 $\lambda_j$만큼 바꾼다. 정답은 $\phi_j=\lambda_j$, $\Delta E[X_n]=\sum_j\lambda_j$. $n=2,3,4,5$, 노드 변화 확률 0.5(적어도 하나 변경), 크기 실험에서 각 $\lambda$에 대해 SCM 100쌍, 표본당 1,000관측. 그림 3–4는 구조에 맞는 선형 회귀가 비선형 트리 기반 추정보다 오차가 작고, XGBoost 추정은 큰 이동에서 오차가 증가하는 경우를 보인다. 손실함수는 $\ell_1=\sum_j|\hat\phi_j-\phi_j|$. 이 실험은 비선형 자원 경쟁이나 BOM 결품을 검증하지 않는다. 수치와 설명: https://proceedings.mlr.press/v130/budhathoki21a/budhathoki21a.pdf (§7, Figures 3–4).

§7.2 소득 사례는 Adult census 자료의 32,561개 기록에서 결측을 제외한 30,718개를 분석하고 교육·직업·소득 그래프에서 직업 조건부 메커니즘이 차이의 주된 설명으로 나타났다고 보고한다(소득은 50,000달러 초과 여부의 이진 변수; 평균은 비율). 관찰 연구의 추정이지 직업 개입을 실행한 실험이 아니다. URL: https://proceedings.mlr.press/v130/budhathoki21a/budhathoki21a.pdf ; 데이터 https://archive.ics.uci.edu/dataset/2/adult .

#### 2022 ICML — 사건별 귀속과 실패 조건

§1의 세 가정: 알려진 DAG, 서로 독립인 외생 노이즈를 가진 함수적 구조모형, 관측으로부터 노이즈를 복원 가능한 invertibility. 정지 여부처럼 비가역적인 집계 관측만 남은 경우 이 가정을 자동으로 충족하지 않는다. 정보이론적 이상치 점수 예:

$$
S_Y(y)=-\log P(g(Y)\ge g(y)).
$$

$g$는 이상치 feature map, 확률은 정상 참조분포에서, 자연로그이면 단위는 nat(무차원 로그 척도). 노이즈 교체로 이 점수의 한계 기여를 구한다. 이상치의 10 nat을 원인별로 분해하는 것과 차량 10대의 미생산량 분해는 다른 문제이다. 출처: https://proceedings.mlr.press/v162/budhathoki22a/budhathoki22a.pdf ; 구현 설명 https://www.pywhy.org/dowhy/v0.10/user_guide/causal_tasks/root_causing_and_explaining/anomaly_attribution.html .

§5.1: 1,000개 선형 무작위 인과 그래프, 그래프당 훈련 2,000 표본 및 10개 시험 사건, 1~5개 노이즈에 이상 주입, 총 10,000개 랭킹. 논문 Figure 6의 NDCG@k에서 정확한 그래프이면 NaiveRCA(z-score 랭킹)보다 높은 평균 성능; 간선 10/20/40% 무작위 누락 시 성능 감소, 그 실험에서는 기준보다 낮지 않았음. 임의로 잘못된 함수/그래프에도 강건하다는 결론은 논문도 부정한다. 그래프당 10 사건은 동일 그래프를 공유하므로 우리 연구에서는 이를 독립 시드 10개로 대체 해석하지 않는다. §5.2: England New Jumbles Rock 하천의 2010–2018년 일별 자료를 참조하고 2019년 1–3월의 z=3 임계 4개 이상 사건을 분석, 상류 세 유량 지점이 주된 설명이라는 결과. 공통 날씨 원인 및 물리 유량의 구조가 중요하며 실제 무작위 하천 개입은 아님. 출처: https://proceedings.mlr.press/v162/budhathoki22a/budhathoki22a.pdf (§5, Figures 6–9).

정확 Shapley 계산에 관하여 저자들은 해당 모형에서 수십 변수 수준까지 분 단위, 그 이상 샘플링을 제안(§3 논의). 그 시간은 비싼 전역 DES 호출 수를 보장하지 않는다. 정확한 자동차 판별 소요 시간: **not found**.

### 3.2 추가 문헌: 예측 설명, 강건성, 생산 네트워크

| 저자/연도/venue | 확인한 결과 | 이번 연구에서의 역할 | URL |
|---|---|---|---|
| Heskes et al. (2020), NeurIPS 33 | 인과관계를 고려한 do-calculus 기반 예측 설명 및 직접/간접 기여 구분 | 조건부/주변 예측 설명과 구별. 인과 구조 없이는 예측 귀속이 물리 원인 증명 아님 | https://proceedings.neurips.cc/paper_files/paper/2020/hash/32e54441e6382a7fbacbbbaf3c450059-Abstract.html |
| Frye, Rowat, Feige (2020), NeurIPS 33 | 순열에 인과 지식을 반영하는 asymmetric Shapley | 제약형 순서·시간적 선후가 필요한 대안; 대칭 게임과 동일하지 않음 | https://proceedings.neurips.cc/paper_files/paper/2020/hash/0d770c496aa3da6d2c3f2bd19e7b9d6b-Abstract.html |
| Quintas-Martinez, Bahadori, Santiago, Mu, Heckerman (2024), ICML, PMLR 235:41821–41840 | 회귀와 재가중 결합; 특정 부분적 모형 오지정 조건에서 일치성, 점근 정규성 | 관측 자료 평균 변화의 대체 추정. 임의 잘못된 DAG, 물리 불가능 연합을 해결하지 않음 | https://proceedings.mlr.press/v235/quintas-martinez24a.html |
| Roser, Nakano, Tanaka (2001), Winter Simulation Conference 2:949–953 | 끊김 없는 설비 활성기간을 이용한 병목 탐지 | 싸게 후보를 찾는 보조 지표. 손실 차량의 근본 원인 귀속과 다름 | https://www.allaboutlean.com/wp-content/uploads/2014/05/2001_Roser_WSC-A-Practical-Bottleneck-Detection-Method_Preprint.pdf |
| Roser, Nakano, Tanaka (2002), WSC 2:1087–1094 | 단일 시뮬레이션으로 생산 처리량 민감도를 추정; 병목이 크게 변하지 않는 변화에 한정 | 후보 선별/국소 최적화 가능; 배차 변경으로 병목이 이동하는 경우 전역 재생 필요 | https://keio.elsevierpure.com/en/publications/throughput-sensitivity-analysis-using-a-single-simulation/ |
| Carvalho, Nirei, Saito, Tahbaz-Salehi (2021), QJE 136(2):1255–1321 | 2011 동일본 대지진 충격의 공급망 상·하류 파급; 모형 기반 일본 실질 GDP 성장 감소 0.47%p(다음 해) | 상류 간접 효과의 실증적 중요성. 국가 GDP 수치를 공장/틱 계수로 이식 불가 | https://doi.org/10.1093/qje/qjaa044 ; 저자 수락 원고 https://www.repository.cam.ac.uk/items/abbc0ebd-b7cc-47bc-af72-b08d9b82f06c |
| Barrot, Sauvagnat (2016), QJE 131(3):1543–1592 | 공급업체 자연재해와 고객 산출 감소; 특수 투입물에서 더 큰 파급 | 대체 불가 부품의 중요성에 대한 실증. 동시 결품 연합 개입 검증 아님 | https://doi.org/10.1093/qje/qjw018 |
| Glasserman & Yao (1992), Management Science 38(6):884–908 | common random numbers(CRN)의 조건부 분산 감소/효과 | 시드 짝비교와 의미 보존 랜덤 테이프 | https://doi.org/10.1287/mnsc.38.6.884 ; https://business.columbia.edu/faculty/research/some-guidelines-and-guarantees-common-random-numbers |

제조 관련 두 병목 연구는 후보 좁히기/민감도 대조 연구이며 다중 BOM 동시 결품의 정확 귀속 실험이 아니다. QJE 논문은 확인된 출판 정보·초록 수준의 결과만 인용했고 세부 효과크기 표의 직접 검증은 not found(접근 제한 포함). 위에서 자동차 조립 차종별 수치, 실제 공장 내 인과 귀속 정확도, 실물 물류 제약 위반율 등 직접 근거는 **not found**.

### 3.3 인과 가정·부정 사례

| 가정 또는 문제 | 깨지는 예 | 방지 및 반증 |
|---|---|---|
| 일관성 / well-defined intervention | 'B 정상화'가 재고 증가인지 도크 수리인지 불명 | 개입 명세와 버전, 정상화 수단을 등록 |
| 메커니즘 자율성 | 한 공유 차량에 걸린 두 명령이 상호 양립 불가 | 하나의 그룹 또는 명시적 스케줄러/제약 게임 |
| DAG/시간 순서/외생값 | 정지 이후 취소된 운송을 정지의 선행 원인으로 처리 | event timestamp, causal parents, 선행 상태 복원 |
| 데이터 식별 / positivity | 드문 장애 조건에서 정상 경로가 관측된 적 없음 | 엔진 개입 검증 또는 not identified; 데이터만으로 외삽 금지 |
| 누락 공통 원인 | 동일 도크 장애가 A와 B 결품을 유발, 두 결품을 독립 고장으로 분류 | 공통 상류 원인 삽입, 주입 진실과 비교 |
| 잘못된 함수 | 하나의 부품만 있으면 조립 가능하다는 OR 규칙 | BOM AND, 수량·용량·WIP 검증 |
| 정보 누수 | 실제 미래 수요/고장으로 출발 시점 선택 | 사후 진단/운영 정책 평가 분리 |
| 부정확한 노이즈 재사용 | 정책 변경 후 RNG 소비 순서가 달라져 동일 seed만으로 다른 수요가 생성 | 사건 유형·대상·발생번호로 키가 지정된 외생 테이프; 외부 demand hash 검증 |
| 추론의 한계 | D가 P에 이익, Q에 손해여서 순 Shapley=0 | 공장별 signed 기여 및 상호작용, 메커니즘 정답과 별도 판정 |
| 전역 분기 | 국소 재생의 배차/재고 변화가 다른 공장으로 전달 | 국소 근사 사용 시 전역 재생 대비 오차를 검증 |

가정의 출처: Hernán & Robins (2020), https://miguelhernan.org/whatifbook ; Pearl (2009), https://escholarship.org/uc/item/6d71p32b ; Budhathoki et al. (2021), https://proceedings.mlr.press/v130/budhathoki21a.html ; Budhathoki et al. (2022), https://proceedings.mlr.press/v162/budhathoki22a.html ; Zhang et al. (2023), https://proceedings.mlr.press/v213/zhang23a.html . 표의 물류 사례는 본 연구의 반증 설계이다.

## 4. 공개 구현 및 데이터

| 구현 | 기능·용도 | URL |
|---|---|---|
| DoWhy / GCM (Blöbaum, Götz, Budhathoki, Mastakouri, Janzing, 2024, JMLR 25(147):1–7) | DAG·메커니즘 학습, 개입, 반사실, RCA | https://www.jmlr.org/papers/v25/22-1258.html ; https://github.com/py-why/dowhy ; https://github.com/py-why/dowhy/tree/main/dowhy/gcm |
| DoWhy gcm.shapley (v0.14 소스) | estimate_shapley_values, ShapleyConfig, EXACT / EXACT_FAST / PERMUTATION / SUBSET_SAMPLING / EARLY_STOPPING; 사용자 정의 set function 가능 | https://www.pywhy.org/dowhy/v0.14/_modules/dowhy/gcm/shapley.html |
| DoWhy attribute_anomalies | 이상치 노이즈 기여 추정 | https://www.pywhy.org/dowhy/v0.10/user_guide/causal_tasks/root_causing_and_explaining/anomaly_attribution.html |
| DoWhy distribution_change 및 distribution_change_robust | 두 데이터셋의 변화 기여; 기본 거리와 평균형 변화는 단위가 다름 | https://www.pywhy.org/dowhy/main/user_guide/causal_tasks/root_causing_and_explaining/distribution_change.html |
| DoWhy unit_change 예제 | 개별 단위의 두 맥락 사이 모델/입력 변화 비교; 물류 ETA 예제 | https://www.pywhy.org/dowhy/main/example_notebooks/gcm_unit_change.html |
| shapr (R) 공식 비네트 | causal/asymmetric Shapley의 예측 설명 비교 | https://cran.csail.mit.edu/web/packages/shapr/vignettes/asymmetric_causal.html |
| RCAEval | RCA 순위 비교 코드와 장애 주입 벤치마크 | https://github.com/phamquiluan/RCAEval ; https://zenodo.org/records/14590730 |

DoWhy 버전 차이 주의: v0.14 소스에서 AUTO는 플레이어 5 이하 EXACT, 그보다 크면 EARLY_STOPPING이다. 이 숫자는 라이브러리 선택 기본값이지 TAKT 최적 기준이 아니다. 릴리스 고정, 환경/버전 기록, set function memoization을 권한다. 본 조사에서 DoWhy를 설치해 실제 엔진과 연결하지는 않았으므로 통합 성공은 not found. 본 보고서의 수치 예제는 자체 표준 라이브러리 코드로 계산했다. API 연결 예시는 다음과 같다(실제 통합 미실행).

~~~python
from dowhy.gcm.shapley import (
    estimate_shapley_values, ShapleyConfig, ShapleyApproximationMethods
)
# players: immutable ordered mechanism IDs
# v_by_mask: all feasible outcomes, same checkpoint and exogenous tape
def value(mask):
    return v_by_mask[tuple(int(x) for x in mask)]
phi = estimate_shapley_values(
    value, len(players),
    ShapleyConfig(approximation_method=ShapleyApproximationMethods.EXACT,
                  n_jobs=1)
)
~~~

API 근거: https://www.pywhy.org/dowhy/v0.14/_modules/dowhy/gcm/shapley.html .

### 4.1 데이터 접근성과 적합성

| 공개 자료 | 관측 단위 / 정답 | 사용할 테스트 | 누락 및 URL |
|---|---|---|---|
| AISTATS 2021 합성 생성식 | SCM 쌍, 알려진 $\lambda_j$ | 분포 평균 변화의 효율성·추정 오차 | 완전한 원 실험 파일 저장소 not found; 식으로 생성 가능. https://proceedings.mlr.press/v130/budhathoki21a/budhathoki21a.pdf |
| ICML 2022 합성 생성식 | 그래프·노이즈 이상 주입, 알려진 주입 위치 | 랭킹 및 간선 누락 스트레스 | 자동차 생산량 정답 not found. https://proceedings.mlr.press/v162/budhathoki22a/budhathoki22a.pdf |
| DoWhy Supply Chain notebook (v0.11.1) | 합성 ASIN 1,000개/주; demand, constraint, submitted, confirmed, received; 두 주 | 알려진 demand/confirmation 함수 변화 검출; 평균 received 차이 6.197 예제 | 실차량·공유 트럭·BOM·로트 데이터 아님. 공개 노트북 끝부분에 생성 코드. https://www.pywhy.org/dowhy/v0.11.1/example_notebooks/gcm_supply_chain_dist_change.html |
| UCI Adult (Becker & Kohavi, UCI ML Repository) | 개인 인구통계, 소득 이진 | AISTATS 관찰 데이터 사례 검토 | 개입 정답 not found. https://archive.ics.uci.edu/dataset/2/adult |
| UK 하천 사례 | 시간별/일별 관측 지점 유량, 논문 데이터 링크 | 물리적 하류 영향에 대한 설명 검토 | 개입 정답 not found; 논문 데이터 URL https://tinyurl.com/ukriverdata (논문에 기재, 리디렉션 데이터 파일 미검증), https://proceedings.mlr.press/v162/budhathoki22a/budhathoki22a.pdf |
| RCAEval (Luan Pham 데이터 관리자, Zenodo v2, 2024 표기) | 3개 마이크로서비스 시스템, 735 장애, 11 종류; 원인 서비스/지표 레이블 | 주입 원인 top-k·누락 원인 테스트, 여러 fault strata | 생산량 및 물류 제약 연합 반사실 not found. https://zenodo.org/records/14590730 ; https://github.com/phamquiluan/RCAEval ; https://huggingface.co/datasets/phamquiluan/RCAEval |
| TAKT 동시 결품 + 배송 밀어내기 | 본 보고서 §5의 공개 가능한 가정·코드 | 정확한 조합별 생산량 및 제약 검증 | 실제 공장 및 실제 엔진 검증 자료 not found |

DoWhy 공급망 예제가 실제 기업 현장 자료라는 해석은 잘못이다. 문서 생성 코드에서 demand_mean 2→4, confirmation alpha 1→2, beta 1 유지; 고정 형식의 합성 예시임을 확인했다. 외부 수요를 고정해야 하는 본 X020 기본 비교에서 이 예제의 demand 변화는 그대로 따라하지 않는다. 출처: https://www.pywhy.org/dowhy/v0.11.1/example_notebooks/gcm_supply_chain_dist_change.html .

### 4.2 계산량 및 실시간/사후 비용 분리

$m$개 원인의 완전 연합 수 $2^m$, 사실판 재사용 시 새 재생 최대 $2^m-1$. 정확식의 한계효과 항 수 $m2^{m-1}$. 순열을 그대로 열거하면 $m!$이나 같은 연합을 캐시하면 최대 $2^m$ 값만 필요하다. 아래 수치는 조합론적 계산값이며 측정된 실행시간이 아니다.

| m | 연합 수 | 기준판 제외 새 재생 | 한계효과 항 |
|---:|---:|---:|---:|
| 2 | 4 | 3 | 4 |
| 3 | 8 | 7 | 12 |
| 5 | 32 | 31 | 80 |
| 8 | 256 | 255 | 1,024 |
| 10 | 1,024 | 1,023 | 5,120 |
| 15 | 32,768 | 32,767 | 245,760 |

재생 한 번의 시간 $c_{S,u}$[초], 기준판 캐시가 있다면 비용 $\sum_{S\ne\varnothing}c_{S,u}$, $R$개의 독립 시드라면 합은 시드별로 계산. 예시 가정 $c=10$초, $m=10$이면 새 재생 1,023회=10,230초(약 2.84시간), 직렬·캐시 기준 산술값; 실제 TAKT 비용 not found. 상태 복원, 해시 기반 캐시, 동일 전개 접두 구간 재사용 가능하나 이후 전역 차이는 실제 전역 재생으로 검증한다. 후보 선별용 surrogate는 계산 비용과 누락율을 함께 검증한다.

$K$개의 완전 순열 표본이면 최대 $1+Km$ 연합 평가(캐시로 $2^m$ 이하). 각 순열을 완전하게 끝까지 계산하면 유한 K에서도 합은 끝점 차이로 보존된다. 개별 근사 오차는 순열 표준오차 및 정확 oracle 비교로 따로 기록한다. 조기종료는 분산/정밀도 기준을 사전 등록하고 고정 시드 판별 성능을 검증한다. DoWhy 구현 출처: https://www.pywhy.org/dowhy/v0.14/_modules/dowhy/gcm/shapley.html ; 원문 계산 논의 https://proceedings.mlr.press/v162/budhathoki22a/budhathoki22a.pdf .

캐시 키 권고: engine_hash, policy_hash, baseline_checkpoint_hash, exogenous_tape_hash, sorted_mechanism_ids, intervention_version, horizon, metric_version, ledger_version, feasibility_version. 값만 캐시하지 않고 이벤트/법규/물질수지 검증 결과도 보존한다. 사후 분석은 exact를 우선하고 실시간 배차는 별도의 예산으로 정확도 검증된 근사만 채택한다.

## 5. 두 개의 정답이 있는 재생 실험(직접 실행)

### 5.1 실행 계약

아래 두 사례는 본 보고서에서 설계한 결정론적 이산시간 소형 모형을 Python으로 실제 실행했다. 실제 TAKT 코드나 저장 상태를 사용한 것은 아니다. 두 사례 모두 시간 경계 T=5, 틱 길이는 프로젝트와 같은 30초로 해석 가능하나 실제 차량 거리/하역/주행 시간의 현실 보정값이 아니다. 동일 구간에 새로 시작하는 배치, 완료 수량, 재고 및 차량 위치를 계산한다. 모든 간선 이동 1틱, 트럭 용량 4개, 하역/적재 처리 0틱(경계 이벤트), 한 틱에 조립 1대, 상류 U는 C 4개를 한 틱에 B 4개로 변환. 운전자는 이미 충분히 휴식했고 각 경로의 짧은 연속 운전은 한도를 넘지 않는다는 모형 가정. 실제 법규 엔진으로의 검증은 not found. 각 연합은 동일 깊은 복사 저장 상태에서 재실행했고, 모든 연합을 역순 재생해 동일 결과 확인, 각 운송의 차량 위치·적재량, 재고 비음수, 종료 시 수량 보존 및 Shapley 합계를 assert로 검증했다. 난수 없음(같은 외생 테이프가 퇴화한 경우); 실제 시드 반복의 통계 검증과 별개다.

시간 규칙: t=0..4에서 입고·공정완료 처리 후 출발·공정 시작; t=5의 도착/완료는 포함하되 새 공정은 시작하지 않는다. 따라서 t=5에 도착한 부품은 해당 구간의 완성 생산에 기여하지 않는다. 두 사례 모두 P의 초기 수요 4대(부품 A와 B 각각 1개). 조립 부품은 재고에서 차감한다. 원래 장부는 재생 결과를 평가하는 별도 소비자이고, 소형 모형은 정지 횟수·생산만 출력한다. 실제 TAKT의 장부 수치/정시율은 미산출이며 not found. 장부를 대체하거나 비용 채택을 주장하지 않는다.

### 5.2 사례 I — 독립 공급 지연 두 건(A, B), 완전 보완성

저장 상태 t=0: 공급처 SA에 A 4개, SB에 B 4개, P에 A/B 0개, 독립 트럭 TA/TB 각 공급처에서 대기. 장애 A와 B는 해당 출발을 t=4로 밀어 도착 t=5; 정상화된 트럭은 t=0 출발, t=1 도착. 수요/차량/설비 모두 동일. A/B는 둘 다 필요하며 가짜 재고 생성 없음.

| 복구 연합 | A 도착 틱 | B 도착 틱 | P 완성[대] | P 결품 정지[틱] | v[대] |
|---|---:|---:|---:|---:|---:|
| ∅ | 5 | 5 | 0 | 5 | 0 |
| {A} | 1 | 5 | 0 | 5 | 0 |
| {B} | 5 | 1 | 0 | 5 | 0 |
| {A,B} | 1 | 1 | 4 | 1 | 4 |

A→B 순서 한계 (A=0, B=4), B→A (A=4, B=0). 평균 $\phi_A=\phi_B=2$대, $\delta_{AB}=4$대; $2+2=4$. 정지 횟수 감소 4틱이 우연히 회복량 4대와 같지만 이는 1대/틱이라는 모형 가정 때문이지 일반 관계가 아니다. 순서별 한계효과가 서로 다르는 것이 정답이고, 평균이 평가 순서와 무관해야 한다. 단일 결품 선택법은 전체를 한쪽으로 귀속하고, 각 단독 복구 효과만 사용하면 둘 모두 0이라는 오류, 양쪽에 각각 4를 주면 합 8이라는 오류가 생긴다. 수치 근거: §5.5 재현 코드의 실행 결과; 수학 근거 https://doi.org/10.1515/9781400881970-018 .

### 5.3 사례 II — 공급 A 지연 + 공유 트럭 배송 밀어내기 D

저장 상태 t=0: SA의 A 4개, 허브 H에 C 4개 및 별도 주문 X 1개, 상류 U의 C/B 0, P의 A/B 0. TA는 A 전용(정상 도착 t=1, 장애 도착 t=5). 공유 TB는 허브에 위치. D는 X 우선 배송으로 C의 상류 입고를 늦추는 메커니즘이다. X의 외부 수요를 없애지 않고 배송 시점을 조정한다. 기본 사례 II의 Q 주문은 t=5에 필요(평가 구간에서는 생산 시작 없음; X가 t=5까지 도착하면 된다는 예시 계약).

| 단계 | 사실판(D 유지) | D 복구판 |
|---|---|---|
| TB 1차 | H→Q, X 1개, 0→1; Q→H 1→2 | H→U, C 4개, 0→1 |
| 상류 B | C H→U 2→3, C→B 3→4 | C→B 1→2 |
| TB B 운송 | U→P 4→5 | U→P 2→3 |
| 남은 배송 | X 이미 배송 | P→H 3→4, X H→Q 4→5 |
| P에서 B 사용 가능 | T=5, 이후 생산 | t=3,4 시작 및 t=4,5 완성 |

모든 구간에서 TB가 단일 위치에 있고 C는 실제로 U의 B 제조에 사용된다. X는 동일 차량에 의해 결국 운송된다. 원인 플레이어 D는 **우선순위/배송 밀어내기 메커니즘**, B 결품은 그 하류 증상이다.

| 복구 연합 | A 도착 | B 도착 | X 도착 | P 완성 | Q 완성(구간) | P 정지 | v(P 및 전역) |
|---|---:|---:|---:|---:|---:|---:|---:|
| ∅ | 5 | 5 | 1 | 0 | 0 | 5 | 0 |
| {A} | 1 | 5 | 1 | 0 | 0 | 5 | 0 |
| {D} | 5 | 3 | 5 | 0 | 0 | 5 | 0 |
| {A,D} | 1 | 3 | 5 | 2 | 0 | 3 | 2 |

실행 결과 $\phi_A=\phi_D=1$대, $\delta_{AD}=2$대. A 단독, D 단독 모두 회복 없음, 함께 고쳤을 때만 2대. 주입 라벨 A/D를 식별하며, 파생 B 결품은 별도 플레이어가 아니라 경로 설명으로 기록한다. T=5 이후 추가 회복은 이번 목표가 아니므로 남은 수요 2대는 귀속 대상 총 손실 2대와 동일하지 않다. T=5의 총수요 미충족량 4대 중 완전 복구가 가능한 비교 기준 차이는 2대; 나머지 2대는 이 시간창에서의 정상 생산 제약에 따른 잔차이다. 숫자 근거: §5.5 실행 결과.

### 5.4 부정 대조 — 같은 D가 다른 조립라인 생산을 희생하는 경우

외부 수요가 다른 별도 시나리오를 사전에 정의: X를 사용하는 조립 Q에 t=0 수요 1대(다른 BOM은 이미 충분), 한 틱 처리. **이 변형의 네 연합에서는 동일한 Q 수요를 유지한다.** 원 사례 II와 섞지 않는다. X가 t=1 도착하면 Q 완성 1대, t=5 도착하면 구간 내 완성 0대.

| 연합 | P | Q | 전역 Y | 전역 v | P 정지 | Q 정지 |
|---|---:|---:|---:|---:|---:|---:|
| ∅ | 0 | 1 | 1 | 0 | 5 | 1 |
| {A} | 0 | 1 | 1 | 0 | 5 | 1 |
| {D} | 0 | 0 | 0 | -1 | 5 | 5 |
| {A,D} | 2 | 0 | 2 | 1 | 3 | 5 |

P의 Shapley는 여전히 (1,1), Q의 Shapley는 (0,-1), 전역 (1,0). 합은 1대로 맞는다. D는 주입된 원인이며 P의 회복에 필요하지만 전역 순기여가 0이라는 취소 효과가 나타난다. D의 한계효과는 -1 및 +1, 따라서 더미가 아니다. 전역 상호작용은 여전히 2대이다. 순기여 0인 원인을 모두 삭제하면 기전을 놓친다. 최종 판정 계약의 신규 막힌 작지/OTIF/비용 조건은 D 복구가 위반할 수 있으므로 물리적으로 가능해도 채택 판정과 분리한다. 이 변형은 생산 Q 손실을 무시하는 잘못된 국소 귀속의 반증이다.

추가 음성 대조(실제 엔진 시험 명세): (a) A/B 모두 같은 공급 지연으로 생성하면 주입 원인은 그 지연 1개; 두 매개변수의 기여를 독립 고장 책임으로 보고하면 실패. (b) 무관한 부품 E/배송의 복구가 모든 연합에서 Y를 바꾸지 않으면 $\phi_E=0$; 추가한 무관 플레이어 때문에 A/B 결과가 바뀌면 실패. (c) T 연장 시 양 판 모두 추격 생산한다면 손실은 작아지거나 0이 될 수 있고, 이때 다른 장부를 변경하지 않는다. (d) D의 기존 X 운송과 B 운송을 동일 TB 시간에 동시에 유지하는 조합을 넣으면 제약 실패여야 한다. (e) 동일 주입 사건에 대한 잘못된 그래프(상류 배송→B 생산 간선 제거)로 D 검출 실패를 계측한다. 이 추가 테스트는 본 소형 코드에서 모두 실행한 것이 아니며 실제 엔진에서의 결과는 not found.

### 5.5 작은 정확 연합 오라클 — 실행 가능한 재현 코드

아래 코드는 본 조사에서 실행한 표준 Python 라이브러리 모형과 같은 계산·검증을 수행한다. 사건 일정을 각 복구 메커니즘 플래그로 컴파일하고 깊은 복사 상태에서 재생한다. 사례 I/II/II-변형은 deterministic fixtures이다. 저장 상태는 메모리 스냅샷이지 실제 프로젝트의 직렬화 포맷이 아니다.

~~~python
from copy import deepcopy
from itertools import combinations, permutations
from fractions import Fraction

def replay(case, fixes, early_x=False):
    T = 5
    base = {'SA': {'A': 4}, 'SB': {'B': 4},
            'H': {'C': 4, 'X': 1}, 'U': {}, 'P': {}, 'Q': {}}
    if case == 'B':
        base['SB'] = {}
    snapshot = dict(stock=base,
                    loc={'TA': 'SA', 'TB': 'SB' if case == 'A' else 'H'},
                    pending=[], out={'P': 0, 'Q': 0},
                    stop={'P': 0, 'Q': 0})
    s = deepcopy(snapshot)
    actions = [(0 if 'A' in fixes else 4, 'TA', 'SA', 'P', 'A', 4)]
    if case == 'A':
        actions += [(0 if 'B' in fixes else 4, 'TB', 'SB', 'P', 'B', 4)]
    elif 'D' in fixes:
        actions += [(0, 'TB', 'H', 'U', 'C', 4),
                    (2, 'TB', 'U', 'P', 'B', 4),
                    (3, 'TB', 'P', 'H', None, 0),
                    (4, 'TB', 'H', 'Q', 'X', 1)]
    else:
        actions += [(0, 'TB', 'H', 'Q', 'X', 1),
                    (1, 'TB', 'Q', 'H', None, 0),
                    (2, 'TB', 'H', 'U', 'C', 4),
                    (4, 'TB', 'U', 'P', 'B', 4)]

    def add(p, k, n):
        s['stock'][p][k] = s['stock'][p].get(k, 0) + n

    for t in range(T + 1):
        for time, tr, dest, k, n in s['pending'][:]:
            if time != t:
                continue
            s['pending'].remove((time, tr, dest, k, n))
            if tr == 'OUT':
                s['out'][dest] += n
            else:
                if tr != 'MAKE':
                    assert s['loc'][tr] is None
                    s['loc'][tr] = dest
                if k:
                    add(dest, k, n)
        if t == T:
            break
        for start, tr, src, dest, k, n in actions:
            if start != t:
                continue
            assert s['loc'][tr] == src and 0 <= n <= 4
            if k:
                assert s['stock'][src].get(k, 0) >= n
                add(src, k, -n)
            s['loc'][tr] = None
            s['pending'].append((t + 1, tr, dest, k, n))
        if case == 'B' and s['stock']['U'].get('C', 0) >= 4:
            add('U', 'C', -4)
            s['pending'].append((t + 1, 'MAKE', 'U', 'B', 4))
        for p, req, demand in [
            ('P', ('A', 'B'), 4),
            ('Q', ('X',), int(case == 'B' and early_x))
        ]:
            if s['out'][p] >= demand:
                continue
            if all(s['stock'][p].get(k, 0) >= 1 for k in req):
                for k in req:
                    add(p, k, -1)
                s['pending'].append((t + 1, 'OUT', p, None, 1))
            else:
                s['stop'][p] += 1
    assert not s['pending']
    if case == 'A':
        assert sum(z.get('B', 0) for z in s['stock'].values()) + s['out']['P'] == 4
    else:
        assert sum(z.get('B', 0) + z.get('C', 0)
                   for z in s['stock'].values()) + s['out']['P'] == 4
    assert sum(z.get('A', 0) for z in s['stock'].values()) + s['out']['P'] == 4
    assert sum(z.get('X', 0) for z in s['stock'].values()) + s['out']['Q'] == 1
    return s['out'], s['stop']

for case, early in [('A', False), ('B', False), ('B', True)]:
    N = ('A', 'B' if case == 'A' else 'D')
    coal = [frozenset(x) for k in range(3) for x in combinations(N, k)]
    data = {S: replay(case, S, early) for S in coal}
    assert data == {S: replay(case, S, early) for S in reversed(coal)}
    print(case, early, data)
    for target in ['P', 'net']:
        def val(S):
            return data[S][0]['P'] if target == 'P' else sum(data[S][0].values())
        v = {S: val(S) - val(frozenset()) for S in coal}
        phi = {i: Fraction(0) for i in N}
        for p in permutations(N):
            S = frozenset()
            for i in p:
                phi[i] += Fraction(v[S | {i}] - v[S], 2)
                S |= {i}
        assert sum(phi.values()) == v[frozenset(N)]
        interaction = v[frozenset(N)] - sum(v[frozenset([i])] for i in N)
        print(target, v, phi, 'interaction', interaction)
~~~

실제 출력 요약(연합 순서 ∅, 첫 원인, 둘째 원인, 둘 다):

| 실행 | 대상 | v 순서 | Shapley | interaction | 물질수지/역순/합계 assert |
|---|---|---|---|---:|---|
| I | P/net | 0,0,0,4 | 2,2 | 4 | 통과 |
| II | P/net | 0,0,0,2 | 1,1 | 2 | 통과 |
| II 변형 | P | 0,0,0,2 | 1,1 | 2 | 통과 |
| II 변형 | net | 0,0,-1,1 | 1,0 | 2 | 통과 |

오라클 코드의 Fraction은 2인 게임의 2개 순열을 정확히 평균한다. 실제 3~5인 오라클에서는 일반 조합 가중식 또는 모든 순열을 사용하고 분모를 $m!$로 변경한다. 동일한 미니 모형에서 네 연합의 수량은 알려진 일정의 결정적 정답이다. 주입 원인의 자동 발견 능력을 독립적으로 검증한 것은 아니고, 올바른 원인 후보를 포함한 가치함수의 배분 및 오류 검출을 검증한 것이다. 실제 검색/후보 추출 알고리즘은 맹검 시험이 필요하다.

## 6. 실제 TAKT 실험 계획과 반증 기준

### 6.1 계측 → 저장 → 재생 → 귀속

1. 기존 배차 및 장부의 동작을 바꾸지 않는 계측 모드부터 실행한다. 정지 사유 전체, 결품량, 가용 차량/도크, 모든 후보 점수 및 배제 사유, 상류 생산의 선행 투입물, 다른 배송을 밀어낸 자원 경쟁 기록을 저장한다. 계측 OFF/ON 동일 시드의 원래 이벤트/장부를 비교해 동작 불변 확인.
2. 원인 추적 그래프를 시간 전개한다. 각 정지에서 부족 품목→입고/출고/생산 이벤트→선행 배차 및 공유자원까지 탐색한다. 단순 근접/상관을 인과 확정으로 승격하지 않는다. 복구 가능한 원인만 후보로 고른다. 동일 주입 사건 그룹화 후 변형 버전을 고정.
3. 최초 후보 영향 시점 이전에 저장. 기준 재생 hash와 실제 원본 event trace/장부 일치 확인. 초기 상태와 외생 테이프 hash, demand cohort, 코드 버전, 개입 명세를 봉인.
4. 모든 부분집합을 재생. 장부·수요·법규 검사는 기존 코드 그대로 호출. 재고, 생산/운송 자원 및 법규의 feasibility를 모든 연합에서 검사. 시뮬레이션이 다른 경로로 분기해도 고정 수요와 의미상 동일한 외생 충격 유지.
5. Y, 공장별 Y, 정지, 작지 결과, 비용, 미결 재고/WIP, displaced deliveries를 기록. Shapley·상호작용·잔차를 계산. 같은 S의 순서 불변성, 합계 확인.
6. 실제 정책에서 실현 가능한 조치만 별도로 운영 채택 판정 계약에 투입. 주입 레이블은 평가 단계에서만 사용하여 root candidate recall/precision을 검증.

근거: https://escholarship.org/uc/item/6d71p32b ; https://proceedings.mlr.press/v162/budhathoki22a.html ; https://doi.org/10.1287/mnsc.38.6.884 ; https://miguelhernan.org/whatifbook .

### 6.2 반증 표(사전 등록 제안)

| 검사 | 지표/분모 | 실패 조건(제안, 보편 기준 아님) |
|---|---|---|
| 기준 재생 | 봉인 event/ledger hash 비교 | 원본과 미설명 차이 1건이라도 발생 |
| 연합 feasibility | 합법·자원 제약 만족 연합 수 / 평가한 연합 수 | 불가능 연합을 정상 수치로 보고; 물질 창조/중복 차량/새 법규 위반 |
| 수량 보존 | 각 품목의 시작+유입+정상 생산−유출−소비−종료 | 정수 개수 기준 불일치 |
| 연합 순서 불변 | 동일 S, 역순/셔플/반복 결과 hash | 같은 입력에서 Y나 사건이 변함 |
| 순열 평균 | 모든 순열의 정확식과 비교 | 개별 순열의 효과를 최종 기여라 주장하거나 평균이 입력 ID 순서에 의존 |
| 총계 보존 | $e=|\sum_i\phi_i-v(N)|$[대] | 정확 oracle에서 e≠0; 부동소수점 구현에서는 사전 고정 수치 허용오차(예: $10^{-9}\max(1,|v(N)|)$대)를 초과 |
| 상호작용 | 사례 I $\delta=4$, II $\delta=2$ | 해당 fixture의 기대값 불일치 |
| 근본 원인 식별 | 주입 원인과 보고된 메커니즘 집합 비교 | I의 A/B 또는 II의 A/D를 누락, 파생 B를 독립 주입 원인이라고 오인. 순기여 0의 취소 경우는 전역·공장별/경로 정답 별도 |
| 무관 플레이어 | 모든 S에서 동일 v일 때 $\phi=0$ | 비영 기여 혹은 원래 기여 변경 |
| 공통원인/중재 | 주입 ID, 부모 경로, 그룹 단위 결과 | 동일 원인의 중복 원인 등록 |
| 외부 수요/법규/장부 | demand/ledger/rule hash 및 판정 계약 | 몰래 변경, 또는 비용/법규/미결 작지 가드레일 실패한 조치를 채택 |
| 근사 | exact 대비 $\ell_1$[대], 최대 절대오차[대], 원인 검출, 시간 | 사전 허용 오차/시간 예산 미달; 근사 성공을 단순 합계 보존으로만 주장 |

근본 원인 순위의 검정은 주입 집합 $G_u$, 알고리즘 제안 집합 $\hat G_u$에 대해

$$
Recall_u=|G_u\cap\hat G_u|/|G_u|,\quad
Precision_u=|G_u\cap\hat G_u|/|\hat G_u|.
$$

분모 0일 때 NA로 별도 집계; 정답 없는 음성 대조는 false positive rate(무고장 사건 중 잘못 경보된 비율)를 별도로 산출. exact-set accuracy $1\{\hat G_u=G_u\}$를 보고, graded ground truth가 있을 때만 NDCG@k를 사용한다.

$$
DCG@k=\sum_{j=1}^k\frac{2^{rel_j}-1}{\log_2(j+1)},\quad
NDCG@k=DCG@k/IDCG@k.
$$

$rel_j$는 사전에 정의한 정답 관련도, IDCG는 이상 정렬의 DCG, 단위 무차원, IDCG=0은 NA. 원인 주입의 유무와 출력 기여량은 서로 다른 정답이다. 주입했지만 해당 시간창에 영향이 없는 사건을 Y 기반 양수 원인으로 강요하지 않는다. 2022 원문의 NDCG 사용 및 정답 구성: https://proceedings.mlr.press/v162/budhathoki22a/budhathoki22a.pdf .

### 6.3 모집단, 재사용 기준판, 희귀 고장 과표집

**배치 모집단 선언:** 고정 Leipzig 판의 8.6일 운영이 목표인지, 다섯 판의 실제 운영일/생산량 비중으로 평균할 것인지, 각 판 동일 가중의 연구 벤치마크인지 명시. 별도 층 $h=(board, fault\ type, severity, fleet/load\ regime,\ldots)$, 배치 비중 $w_h=P_{deploy}(h)$, $\sum_h w_h=1$. 무고장·복합고장·희귀고장 포함 여부와 대상을 사전 고정한다. 실제 배치 빈도는 현재 not found; 실제 운영 빈도를 안다고 가정하지 않는다. 동일 가중 벤치마크 결과와 자연 발생 비중 추정 결과를 다른 estimand로 표시한다.

독립 반복 $r$은 새 외생 테이프/seed cluster. 동일 시드에서 여러 고장, 여러 정책, 여러 연합, 여러 정지 episode가 있으면 하나의 벡터 관측으로 유지. 사건 가중 평균(사건당 효과)과 판당 총 효과를 혼동하지 않는다. 하나의 사건을 다른 사건이 있는 전역 상태에서 평가했을 때 각 사건의 독립 귀속을 더하면 중복될 수 있으므로, 전역 게임으로 합치거나 겹치지 않는 명시적 시간·수요 코호트를 정의해 잔차를 표시한다.

관심량 $D_{hr}$은 독립 시드의 짝 차이(예: $\phi_i$[대], $Y_{new}-Y_{base}$[대], 비용 절감[비용], OTIF 차이[%p]). 층별 $n_h$개 독립 관측:

$$
\bar D_h=\frac{1}{n_h}\sum_{r=1}^{n_h}D_{hr},\quad
s_h^2=\frac{\sum_r(D_{hr}-\bar D_h)^2}{n_h-1}.
$$

독립 층별 표집, 고정 알려진 배치 가중치라는 가정 하에:

$$
\hat\mu=\sum_h w_h\bar D_h,\qquad
\widehat{Var}(\hat\mu)=\sum_h\frac{w_h^2s_h^2}{n_h}.
$$

단일 독립 층의 양측 95% 짝 t 구간(정규 짝 차이 또는 근사 가능 조건):

$$
\bar D\pm t_{0.975,n-1}s_D/\sqrt n.
$$

여기서 $n$은 독립 짝 수, 틱 수나 작업 지시 수가 아니다. 층화 구간은 충분한 반복에서 정규 근사 또는 시드 묶음 재표집을 이용한다. 여러 층이 같은 난수 묶음을 공유하면 위 독립층 분산식에 공분산이 추가되므로 전체 클러스터를 재표집한다. $n_h=1$이면 층내 분산 추정 불가로 표기한다. 근거: Glasserman & Yao (1992), https://doi.org/10.1287/mnsc.38.6.884 ; Penn State STAT 506 stratified sampling, https://online.stat.psu.edu/stat506/Lesson06 ; WSC (2020), *Statistical Analysis of Simulation Output Data: The Practical State of the Art*, https://ieeexplore.ieee.org/abstract/document/9383993 .

희귀 원인의 표집 확률이 $q_h$이고 실제 비중이 $w_h$면 과표집 결과의 단순 평균은 $q$ 모집단을 나타낸다. 독립 혼합 표집에서 $E_q[(w_h/q_h)D]=E_w[D]$ (모든 $w_h>0$에서 $q_h>0$ 필요), 또는 고정 층별 반복에서는 위의 층평균 식 사용. $w_h$ 불명은 조건부 층 결과와 가정된 가중치 민감도만 제공; 배치 평균 개선이라고 단정하지 않는다. 예시(본 연구 가정, 실제 수치 아님): 두 층 실제 비중 0.95/0.05, 평균 회복 1/10대이고 실험은 두 층 50/50 과표집했다면 단순 평균 5.5대, 배치 평균 1.45대이다. 근거: 층화 가중 https://online.stat.psu.edu/stat506/Lesson06 ; positivity 및 표준화 https://miguelhernan.org/whatifbook .

CRN의 분산식:

$$
Var(Y_1-Y_0)=Var(Y_1)+Var(Y_0)-2Cov(Y_1,Y_0).
$$

CRN은 공분산이 양수일 때 독립 실행보다 차이의 분산을 줄일 수 있다. 단순 동일 seed가 난수 소비 순서 차이 때문에 의미상 동일한 외생 상황을 보장하지 않는다. 이벤트별 키 방식은 본 연구의 구현 권고이다. 여러 실험에서 기준판 $B_r$ 재사용 시 $D_{ar}=Y_{ar}-B_r$, $D_{br}=Y_{br}-B_r$:

$$
Cov(D_a,D_b)=Cov(Y_a,Y_b)-Cov(Y_a,B)-Cov(Y_b,B)+Var(B).
$$

따라서 여러 정책 효과를 독립 실험 결과로 합치지 않는다. 원인 벡터도 공동 분산을 보관하며 $\sum_i\phi_{ir}=v_r(N)$의 시드별 합을 직접 검사한다. 여러 정책·원인·지표에 대한 다중 비교는 사전 등록된 주요 비교군, 동시 구간 또는 Holm 등 보정을 계획한다. 공통대조 연구: Dunnett (1955), JASA 50:1096–1121, https://doi.org/10.1080/01621459.1955.10501294 (고전 Dunnett 가정이 의존적인 DES 짝비교에 자동 성립하지 않으므로 그 검정을 그대로 적용하라는 뜻은 아님). 시드 클러스터 부트스트랩 시 기준판과 모든 정책/연합을 같이 뽑는다.

반복 수는 pilot의 독립 짝 분산과 목표 구간 반폭 $e$[대]로 $n\approx (z_{1-\alpha/2}s_D/e)^2$를 시작값으로 정한다(정규 근사·단일 지표·고정 표집 가정). 실제 실험 결과를 본 후 유리할 때까지 반복/종료하는 방식은 별도 순차 설계 없이 사용하지 않는다. 시드 간 변화, 순열 샘플 오차, 모형 오지정/정상화 규칙 민감도, 실제 공장과 모형 차이는 구분한다. 95% CI가 모형 오류를 포함한다는 주장은 하지 않는다. 실제 프로젝트에서 필요한 표본수는 pilot variance not found라서 고정 숫자 추천하지 않는다.

### 6.4 지식 베이스에 저장할 실험 카드 계약

| 키 | 내용 |
|---|---|
| estimand / target_metric / units | 전역 완성 차량 차이[대/판], 공장별, 기존 비용/OTIF 등 서로 다른 결과량 |
| population / strata / weights | 판, 기간, 수요, fault regime, $w_h$ 출처 및 적용 범위, 평가 표집과 배치 표집 차이 |
| independent_unit / pair_key | 독립 시드 묶음 ID, checkpoint family, 동일 기준판 재사용 ID |
| scope / players / causal_graph | 원인 정의, 선후 관계, 그룹화, 개입 버전 및 선택 과정 |
| intervention_contract | 정상화 함수, 관측 정보 한계, feasibility, 대체 스케줄러, 배차 변경과 수요 불변 |
| hashes | engine, policy, ledger, rules, event ordering, baseline, exogenous tape, horizon |
| raw_coalitions | mask, outcome vector, runtime, feasibility, event diffs, residual, trace URL/해시 |
| exact_or_approx | 전체/근사 연합 수, 순열 seed, 정확 oracle 오차, 중단 기준 |
| uncertainty | 층별 n, mean, variance, CI, covariances, bootstrap seed, 다중비교 처리, 가중 민감도 |
| provenance / falsification | 근거 URL, 코드 커밋, 주입 레이블 보관 권한, 검증 결과, not found 항목 |
| adoption | 원래 판정 계약, 비용/OTIF/법규/막힌 작지, 사후 진단/운영 레버 구분 |

이 구조는 본 연구 제안이며 문헌의 직접 제공 schema는 not found. 근거 원리는 https://miguelhernan.org/whatifbook ; https://doi.org/10.1287/mnsc.38.6.884 ; https://proceedings.mlr.press/v162/budhathoki22a.html .

## 7. 최종 권고 및 미확인 사항

**우선순위 1:** 기존 장부 유지, 인과 메커니즘별 현실적 복구, 전역 완료량을 별도 지표로 붙인다. 정지 틱을 한 부품으로 강제 배분하는 방식은 이 연구의 정답으로 사용하지 않는다. 모든 결품 품목을 계측하되 그것을 근본 원인으로 단정하지 않는다.

**우선순위 2:** 두 원인부터 exact 4연합 재생, 주입 사건·무관 플레이어·공통원인·불가능 연합·상류 배송 밀어내기·다른 조립공장의 순손실 대조를 통과시킨다. 이후 3~5인 게임은 정확식과 비교해 샘플링 오류를 확인한다. 후보 개수 고정은 운영 요구사항이 아니라 초기 검증용 범위이다. 전역 재생의 실제 소요 시간과 재사용 가능 구간은 측정 전까지 not found.

**우선순위 3:** 사후 인과 귀속/운영 배차 의사결정을 분리한다. 정상화에 미래를 이용한 진단은 가능하지만 그 값을 온라인 배차 정책 성능으로 주장하지 않는다. 기여가 0이어도 상쇄·공동 필요·제약 때문에 주입 원인일 수 있으므로 정확한 메커니즘 탐지와 출력 기여를 두 지표로 검증한다.

**우선순위 4:** 실제 배치 층 비중 및 독립 시드 단위 정의를 먼저 정하고, 공통 기준판/희귀 고장 과표집을 처리한다. 외적 검증은 실제 공장 자료 없이는 미완료다. 이번 문헌에서 확인되지 않은 항목: 실제 TAKT의 원인 귀속 적중률, 같은 엔진 저장상태 재생 성능, BMW/Škoda/Toyota/Hyundai 조립라인별 동시 결품 반사실 데이터, 현장 주입 실험, 판별 법규·물질 보존 합격률, 런타임의 측정 범위, 배치 모집단 가중치, 특정 원인에 대한 실차량 손실 단가 — 모두 **not found**. 원문의 그래프 누락 실험은 임의 오지정에 대한 일반 보증이 아니다.

연구로 입증한 범위: 문헌의 수학/방법의 조건부 타당성 및 본 보고서의 3개 결정론적 fixture 결과. 검증하지 않은 범위: 실제 프로젝트에서 후보 원인의 자동 검색, DoWhy 설치·통합, 실제 물류 엔진/법규/비용·OTIF 검증, 실제 자동차 생산의 예측·인과 정확도. 선택한 시간창, 목적량, 개입 그룹, 소형 모델의 이동/가공 시간 및 수요는 본 보고서의 설계 결정이다. 실제 엔진과 결과가 다르면 이 정의와 개입을 먼저 검증할 것이며 수치를 그대로 이식하지 않는다.

## 8. 권고–근거 URL 대응표(최종)

| ID | 권고 | 근거 수준과 URL |
|---|---|---|
| R1 | 동시 결품을 단일 blocker가 아니라 메커니즘 연합의 회복량으로 귀속 | 확립된 게임 이론 + 본 적용 제안: Shapley (1953), https://doi.org/10.1515/9781400881970-018 ; Budhathoki et al. (2021), https://proceedings.mlr.press/v130/budhathoki21a.html |
| R2 | 실제 완료 대수 Y와 기존 정지/비용/OTIF 별도 게임, 설명되지 않은 잔차 보존 | 반사실 기반 제안: https://escholarship.org/uc/item/6d71p32b ; https://doi.org/10.1017/CBO9780511528446.003 ; 내부 장부 공개 URL not found |
| R3 | 동일 선행 저장 상태·외생값, 전체 네트워크 재생, 관측/사후 정보 분리 | 인과·간섭·CRN 근거: https://miguelhernan.org/whatifbook ; https://proceedings.mlr.press/v213/zhang23a.html ; https://doi.org/10.1287/mnsc.38.6.884 |
| R4 | 출고·차량·도크·BOM·법규 제약을 통과하는 복구만 평가, 수요·장부 불변 | https://miguelhernan.org/whatifbook ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; 내부 제약 구현 검증 URL not found |
| R5 | 상호작용을 따로 표시하되 총량에 재합산 금지 | https://doi.org/10.1515/9781400881970-018 ; https://proceedings.mlr.press/v119/sundararajan20a.html ; https://ideas.repec.org/a/spr/jogath/v28y1999i4p547-565.html |
| R6 | 불가능 연합은 그룹화/제약형 대안으로 명시; 0 임의대입 금지 | Faigle & Kern (1992), https://ideas.repec.org/a/spr/jogath/v21y1992i3p249-66.html ; Frye et al. (2020), https://proceedings.neurips.cc/paper_files/paper/2020/hash/0d770c496aa3da6d2c3f2bd19e7b9d6b-Abstract.html |
| R7 | 인과 원인, 예측 상관, 집계 재고 수량 배분 구별 | https://proceedings.neurips.cc/paper_files/paper/2020/hash/32e54441e6382a7fbacbbbaf3c450059-Abstract.html ; https://proceedings.mlr.press/v162/budhathoki22a.html |
| R8 | DoWhy exact Shapley를 비교 구현, 분포 변화와 이상치 귀속은 별도 목적 | https://www.jmlr.org/papers/v25/22-1258.html ; https://github.com/py-why/dowhy ; https://www.pywhy.org/dowhy/v0.14/_modules/dowhy/gcm/shapley.html ; https://www.pywhy.org/dowhy/main/user_guide/causal_tasks/root_causing_and_explaining/distribution_change.html |
| R9 | 두 사례 exact oracle, 음성/공통원인/누락 간선/공유자원 대조, 주입 맹검 | §5의 실행 결과(본 연구); https://proceedings.mlr.press/v162/budhathoki22a/budhathoki22a.pdf ; https://zenodo.org/records/14590730 |
| R10 | 상류 지연의 하류 효과와 다른 공장의 밀려난 배송을 동시에 포함 | https://doi.org/10.1093/qje/qjaa044 ; https://doi.org/10.1093/qje/qjw018 ; https://proceedings.mlr.press/v213/zhang23a.html |
| R11 | 병목 활성기간/국소 민감도는 후보 선별용, 실제 효과는 전역 재생 | Roser et al. (2002), https://keio.elsevierpure.com/en/publications/throughput-sensitivity-analysis-using-a-single-simulation/ |
| R12 | 희귀 장애 과표집은 층별/배치 비중으로 가중, 불명 비중은 민감도 | https://online.stat.psu.edu/stat506/Lesson06 ; https://miguelhernan.org/whatifbook |
| R13 | 독립 시드 짝, 공동 기준판 공분산, 동시 구간 및 실제 반복 수 | https://doi.org/10.1287/mnsc.38.6.884 ; https://doi.org/10.1080/01621459.1955.10501294 ; https://ieeexplore.ieee.org/abstract/document/9383993 |
| R14 | 관측 데이터의 다중 강건 방법 검토, 잘못된 그래프/물리 제약에는 독립 검증 | Quintas-Martinez et al. (2024), https://proceedings.mlr.press/v235/quintas-martinez24a.html ; https://proceedings.mlr.press/v162/budhathoki22a.html |
| R15 | 정확한 자동차 현장 적용 근거가 확보되기 전 조건부 채택, 성능 숫자 이식 금지 | 직접 일치하는 공개 자료 not found; 인접 근거 https://www.pywhy.org/dowhy/v0.11.1/example_notebooks/gcm_supply_chain_dist_change.html ; https://www.repository.cam.ac.uk/items/abbc0ebd-b7cc-47bc-af72-b08d9b82f06c |
