---
id: Q106-webgpt-adjacent
question_id: Q106
domain: logistics
source: webgpt-adjacent
title: JIS 순서 변경에 대비한 라인사이드 버퍼
origin: platform_all/factory_automation_mvp_web/claude/research-remaining-optimizations-20261109.md — 고정 버퍼 분과 교란 레버의 현실화
---
# Q106 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 순서 변경에 대응하는 라인사이드 버퍼: 항만·철도·창고·제어·통계·경제학에서 가져올 수 있는 방법

조사 기준일: 2026-11-29. 조사 범위: 2021–2026년 연구를 중심으로, 필요한 경우 그 이전의 정립된 수학을 사용한다. Deep Research는 사용하지 않았다.

## 0. 요약과 근거의 등급

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q106/webgpt.md 를 master에서 읽었다. 기존 보고서의 자동차 JIS EDI, 차체 순서 변위, 랜덤 접근 AS/RS, FIFO/mix-bank, OEM 사례와 공개 정적 자동차 벤치마크를 다시 조사하는 대신, 이번에는 **순서의 불확실성과 제한된 공간을 함께 처리하는 다른 산업의 접근법**에 집중했다.

**결론:** TAKT에서 산정할 대상은 차량 순번 변위 하나가 아니라, 확정 이후 변경된 필요 variant의 **시간별 최대 부족량, 필요한 접근 가능 공간, 허용 가능한 재배열 작업량, 그리고 그 결과의 라인 정지 위험**이다. 공간을 더 주는 것과 같은 공간에서 꺼낼 수 있는 위치를 늘리는 것은 별개의 레버다. 이 결론은 항만의 불확실한 반출 순서를 고려하는 적재 최적화, 창고의 버퍼·순서 공동 최적화, 공유자전거의 최대 누적 수요 부족 기반 재고 산정에서 도출한 TAKT용 제안이다. 근거: https://doi.org/10.1016/j.ejor.2023.02.034 ; https://doi.org/10.1016/j.aei.2025.103112 ; https://www.zgglkx.com/EN/10.16381/j.cnki.issn1003-207x.2024.0255 ; https://doi.org/10.1016/j.ijpe.2022.108509

우선순위는 다음과 같다.

1. 기존 재고량 외에 실제 부품 단위, 접근 순서, 변경을 인지한 시점, 실행 가능 동작을 표현한다. 이미 확정한 행동은 재계획으로 소급 취소하지 않는다.
2. variant별 누적 부족량의 최대값을 낙관적 하한으로 계산하고, 그 다음 실제 랙 접근·공간·인력·시간 제약을 포함한 DES 재생으로 설계를 고른다.
3. 버퍼 크기뿐 아니라 빈 재배열 공간, upstream 사전 분류, 제한적 재시퀀싱, 신호 지연과 freeze 정책을 동일한 비용 및 안전 제약 아래 비교한다.
4. calibration 단계의 목표 서비스 수준을 실제 held-out의 달성률로 검증한다. 평균뿐 아니라 disruption 단위의 꼬리 손실을 계산한다. 가능한 경우 교환 가능한 독립 시나리오 단위에서 통계적 보정을 시행한다.

이는 아래 문헌을 결합한 설계 권고이며 실제 자동차 공장 효과를 확인한 것은 아니다. 근거: https://doi.org/10.1016/j.ejor.2023.02.034 ; https://doi.org/10.11221/jima.75.172 ; https://doi.org/10.1016/j.ijpe.2022.108509 ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://doi.org/10.1186/s12544-024-00643-3

| 구분 | 이번 보고서에서의 의미 |
|---|---|
| 확립된 수학 | 누적 부족량의 최대값, 비선견성, 조건을 충족하는 확률·CVaR·conformal 위험 제어. 해당 전제하의 수학적 결과이지 TAKT 성능 보장이 아님 |
| 연구에서 확인된 결과 | 항만 ADP/확률적 반출, 공유자전거 DRO, 철도 rolling horizon, 창고 버퍼 공동 최적화의 각 연구 조건에서 보고된 결과 |
| 실무·설계 제안 | 실제 접근 가능한 variant와 변경 가능 영역의 계측, DES 기반 공간–서비스 Pareto 곡선, held-out 반증 실험 |
| not found | 자동차 JIS의 범용 안전 버퍼 크기, 공장별 순서 변경 분포와 연결된 공개 dated release–assembly 원자료, 본 제안의 실제 TAKT 효과 |

조사 방법: container relocation / pre-marshalling / online retrieval, pick-and-sort / rack buffer, railway trackwork instability / train rescheduling, conformal risk control / adaptive conformal inference, distributionally robust newsvendor, object-centric event logs, public planned-versus-actual datasets를 검색했다. 출판사·학회·저자 코드·기관 데이터 카탈로그를 우선했다. 일부 Elsevier 및 데이터 다운로드 페이지는 403 또는 접근 제한을 반환했으므로, 그 자료는 확인된 출판사 검색 본문 또는 기관 공개 서지·초록 수준으로만 인용한다. 모든 원시 로그를 내려받아 분석한 것은 아니다. 2026년 동향은 실제 확인된 논문·공개 자료만 포함하고, 전체 분야를 망라했다거나 미래 호 발행을 완료했다고 주장하지 않는다.

## 1. 관찰 대상과 의사결정 시점: 계획의 틀림과 실행 불능을 분리한다

### 1.1 세 개의 다른 실패

항만에서 적재된 물건의 존재 여부와 당장 꺼낼 수 있는 여부를 구별한다는 점이 자동차 JIS와 닮았다. Boschma, Mes, de Vries (2023), European Journal of Operational Research 310(1), 328–342는 제한된 적재구조와 불확실한 반입·반출 순서를 동시에 고려했다. Zhang, Tan, Qin, Chew, Li (2025), Advanced Engineering Informatics 65, 103112는 확정된 반출 순서가 아니라 실제 운영기록 기반 확률적 순서를 모델링했다. https://research.utwente.nl/en/publications/approximate-dynamic-programming-for-container-stacking/ ; https://doi.org/10.1016/j.aei.2025.103112

이 관점을 TAKT에 적용하면 다음 세 실패를 별개로 정의해야 한다(본 보고서 제안).

- **계획 불일치:** 이미 릴리스된 순서와 새 순서가 다르다. 재고와 작업 여유가 충분하면 손실은 없을 수 있다.
- **물리적 결품:** 필요한 적합 부품이 물리적 경계 안에 없다.
- **접근 결품:** 적합 부품이 경계 안에 있지만 다른 부품·용기에 막혔거나 허용된 시간 안에 꺼낼 수 없다.

예를 들어 A, B 순으로 준비했고 실제로 B, A가 필요해졌을 때 B가 이미 독립적으로 접근 가능한 위치에 있다면 순서 변경은 있었으나 라인사이드 실패는 없다. B가 뒤에 막혀 있다면 같은 재고량에서도 실패할 수 있다. 반대로 A와 B가 실제로 호환되는 부품이면 차량 ID 순번이 바뀌어도 부품 불일치는 없다. 이 예는 수학적 반례이며 산업 측정값이 아니다. 출처가 되는 유사 문제: https://doi.org/10.1016/j.ejor.2023.02.034 ; https://doi.org/10.1016/j.tre.2022.102938

### 1.2 상태, 관측, 단위

프로젝트 내부 brief(2026-11-28)는 30초/tick, Leipzig 기준 24,780 ticks, 공장별 모든 필요 부품 동시 가용 시 batch 시작, 현재 (plant,item) 단일 재고량과 lot identity 부재를 명시한다. 이는 외부 산업 사실이 아닌 내부 설명이다. 사용자 제공 조건 및 기존 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q106/webgpt.md

다음 표는 TAKT용 제안 스키마이다. 객체와 사건을 동시에 표현하는 모델의 참고는 OCEL 2.0(https://www.ocel-standard.org/)이고, 변경 이력은 Ivina & Ma(2024)의 rolling-horizon 기록 비교(https://doi.org/10.1186/s12544-024-00643-3)를 응용한다.

| 개체/변수 | 단위·키 | 의사결정 시 사용 가능 조건 |
|---|---|---|
| i, k, v | 차량/작지 ID, 부품 family ID, variant ID | 해당 주문·BOM이 유효하게 공개된 경우 |
| u | 물리 부품 또는 동질 그룹/용기 ID, 수량 q_u [개] | 해당 ID 또는 묶음이 공급사/물류에서 생성된 경우 |
| \(\pi^r\), \(r\) | release revision 및 유효 순서, 차량 순번 | 메시지 수신 시각이 결정 시각 이하인 것만 |
| \(t^{issue},t^{recv},t^{commit},t^{use}\) | tick, 실제 데이터에서는 UTC 또는 일관된 timezone timestamp | 발행, 공급사 수신, 비가역 단계, 사용 예정/실제 시각을 구별 |
| \(s_u(t)\) | 적치 위치, 상태, 접근 가능 여부 | 관측/센서/이벤트 기록에 나타난 상태만 |
| \(a_u,h_u,w_u\) | footprint [m²], 높이 [m], 하중 [kg] | 용기·적재 규격에 근거. 모르는 값 not found |
| \(m_t\) | 재배열 동작 수 [회/tick] | 작업자·장비·물리 접근 제약으로 결정 |
| \(D_{kv}(t)\) | 누적 사용 요청 [개] | 미래 실제 요청은 평가에만 사용 |
| \(A_k,H_k\) | 허용 footprint [m²], 추가 작업시간 [worker-min 또는 equipment-min] | 안전·통로·작업 제약을 반영한 설계 변수 |

조립 완료 기록을 수요로 대체하면 재고가 없어서 아직 시작하지 못한 주문의 수요가 누락될 수 있다. 따라서 **요청/계획 시계와 실제 완료 시계**를 둘 다 기록한다. 실제의 미래 순번이나 실제 종료 시각을 dispatch 입력으로 사용하면 평가가 아니라 사후 오라클이다. 이 구별은 항만 benchmark에서 계획 단계에서 배치 내 반출 순번을 숨기고 평가 단계에서 실현시키는 방식과 일치한다. https://github.com/boschma2702/ContainerStacking/

### 1.3 Freeze의 층과 비선견성

\(t_0\)에 알고 있는 정보 집합을 \(\mathcal F_{t_0}\)라 두고, 행동은 \(a_t=\mu_t(\mathcal F_t)\)로 제한한다. 시나리오 \(\omega,\omega'\)가 시각 t까지 동일한 관측을 제공하면,

\[
a_t^\omega=a_t^{\omega'}\quad
\text{if }\mathcal F_t^\omega=\mathcal F_t^{\omega'}.
\]

이는 본 보고서의 stochastic planning 제약 표현이며, 사전/사후 정보 구별의 근거는 위 항만 benchmark와 실시간 MPC 연구이다. https://github.com/boschma2702/ContainerStacking/ ; https://proceedings.mlr.press/v242/stamouli24a.html

일률적인 freeze 기간 대신 다음 세 경계를 상태별로 계측한다.

| 경계 | 의미 | 변경 비용 |
|---|---|---|
| 정보 freeze \(t^I\) | supplier가 기준 신호를 받음 | 수정 메시지와 확인 필요 |
| 물리 freeze \(t^P\) | 피킹/전용 생산/포장/적재가 진행되어 정상 변경 불가 | 작업 취소, 재배열, 추가 포장 |
| 실행 freeze \(t^E\) | 차량 출발·도크 출고·라인 투입과 같이 되돌리기 어려운 행동 | 물리적으로 허용되는 예외만 |

세 경계가 항상 동일하거나 고정된 시간 차를 갖는다고 가정하지 않는다. 차량/부품별 예정 필요 시각 \(\hat t^{use}\)에 대해 \(F^I=\hat t^{use}-t^I\), \(F^P=\hat t^{use}-t^P\), \(F^E=\hat t^{use}-t^E\)로 정의한다(단위 tick, 분 변환은 ×0.5). 실제 필요시각으로 사후 계산한 노출 구간은 평가용으로 별도 저장한다. Freeze 이후 신호가 갱신된 것과 이미 실행한 행동이 바뀌는 것은 동일하지 않다. 이는 철도에서 변경이 허용된 구간과 예외적 긴급 변경을 분리하는 방식의 전이다. https://doi.org/10.1186/s12544-024-00643-3

## 2. 이웃 산업의 연구 및 2021–2026년 변화

### 2.1 항만: 적재량보다 반출 가능성이 중요하다 — 2022–2025

**(A) 작업 여유 시간의 선제 재배열.** Jin, Yu, Yu (2022), Transportation Research Part E 168, 102938, Inbound container remarshaling problem in an automated container terminal. 미래 반출 순서의 불확실성과 정리 작업에 사용할 수 있는 최대 시간을 함께 고려하여 사전에 컨테이너를 옮기는 두 ILP를 제안했다. 논문은 한 모델이 실용 크기 사례에서 수백 밀리초 수준으로 최적해를 구했다고 보고한다. 정확한 사례 크기/장비 사양 및 TAKT 처리시간 전이: not found. https://doi.org/10.1016/j.tre.2022.102938 ; https://www.sciencedirect.com/science/article/pii/S1366554522003155

전이: 출하 전 staging에서 남는 작업자 시간을 사용하여 후속 불확실성에 취약한 용기를 옮겨 둔다. 긴급 재배열만 허용하는 방식과 비교한다. 전이하지 않는 것: 항만 크레인 처리속도, 일 단위 체류시간, 항만의 반출을 기다려도 되는 서비스 계약.

**(B) Approximate Dynamic Programming(ADP).** Boschma, Mes, de Vries (2023), EJOR 310(1), 328–342, Approximate dynamic programming for container stacking. 반입과 반출의 불확실성, 실제 장비 접근 제약을 함께 MDP로 구성하고 근사 가치함수로 결정한다. 연구진은 문헌 휴리스틱 대비 개선을 보고했고, 두 가상 소형 배치에서 조정한 뒤 네덜란드 중소 규모 터미널 7곳을 참고한 문제에서 평가했다. 논문과 공개 코드가 있다. https://doi.org/10.1016/j.ejor.2023.02.034 ; https://research.utwente.nl/en/publications/approximate-dynamic-programming-for-container-stacking/ ; https://github.com/boschma2702/ContainerStacking/

아래는 해당 접근법의 TAKT용 일반 Bellman 표현이며 논문 식을 그대로 전사한 것이 아니다.

\[
V_t(s)=\min_{a\in\mathcal A(s)}\left[c(s,a)+E\{V_{t+1}(S')\mid s,a\}\right].
\]

\(s\): 용기 위치, 수량, 승인된 순서, line clock, 재배열 인력, 미도착 부품. \(a\): 입고할 위치, 선제 이동, 접근 가능한 부품 피킹, 정상/긴급 교체. \(c\): 해당 tick 발생 비용. \(\mathcal A(s)\): 안전·물리적으로 가능한 행동. \(V_t\): 남은 기간 기대비용 [cost units]. finite horizon이므로 \(V_T\)에는 평가 계약에 따라 남은 미완료·운송 중 재고와 미처리 손실을 포함하거나 별도 표시한다.

정확한 가치함수 계산이 곤란하다면 다음과 같이 특징을 사용한 근사 모델을 후보로 삼는다.

\[
\widehat V_t(s)=\theta_t^\top\phi(s),
\]

\(\phi\)의 후보는 접근 가능한 적합 variant 부족량 [개], blocked part count [개], 가장 가까운 대체 가능 공급까지 남은 tick, 잔여 빈 위치 수 [slots], 현재 미완료 작업 수이다. 학습된 값은 구조적 하한 또는 hard constraint를 대신하지 않는다.

**(C) Retrieval probability matrix.** Zhang et al. (2025), Advanced Engineering Informatics, 65, 103112. 운영기록에서 반출 확률을 예측하고 결정트리 및 적응형 MCTS로 평균 재배열 수를 낮추는 방법을 제안한다. 확인된 학습자료 설명은 216척 수출선의 40ft 컨테이너 운영기록 280,542건이며, 20ft와 40ft를 별도 적재한다는 조건 아래 40ft만 예시로 학습했다. 원시 운영기록의 공개 접근 및 재사용 허가, 실제 개선율 수치: not found(이번 조회로 확인 못 함). https://www.sciencedirect.com/science/article/pii/S1474034625000059 ; https://doi.org/10.1016/j.aei.2025.103112

TAKT 전이 제안: 출발 또는 마지막 정상 변경 시점에

\[
P_{ij}(t)=\Pr(i\prec j\mid\mathcal F_t)
\]

라는 pairwise 우선 사용 확률, 또는 향후 위치 \(p_{ih}(t)=\Pr(pos_i=h\mid\mathcal F_t)\)를 추정한다. 이는 원 논문의 RPM의 구체적 정의를 복제한 식이 아니라 우리가 사용할 대안이다. 확률을 독립 Bernoulli로 샘플링하면 순환(A<B<C<A), 중복 위치, 동시 사건의 군집이 발생할 수 있으므로 가능한 전체 permutation/삽입·취소/군집 disruption을 생성한 다음 DES에 전달한다. 두 probability matrix 중 어느 것이 유리한지 TAKT에서의 증거는 not found.

**(D) 금융 꼬리위험이 항만에 전이된 실제 사례.** Ikuma, Ikeda, Sukegawa, Takano (2025), Journal of Japan Industrial Management Association 75(4E), 172–182. 선박 도착 시각의 공동 확률분포에서 여러 시나리오를 생성하고, 잘못 배치된 컨테이너 수의 CVaR을 최소화하는 MILP 및 cutting-plane을 연구했다. 합성 데이터 실험이다. 실제 현장 개선치와 JIS 버퍼 절감률: not found. https://www.jstage.jst.go.jp/article/jima/75/4E/75_172/_article/-char/en ; https://doi.org/10.11221/jima.75.172

전이: 평균 OOS 최소화에 그치지 않고 큰 장애의 line-minutes를 꼬리위험으로 다룬다. 전이 금지: 선박 지연분포나 실제 크레인 이동 횟수를 라인 정지 분으로 바로 환산.

### 2.2 전자상거래 창고: 용량·피킹 순서·재배열 정책의 공동 설계 — 2022, 2026

Jiang, Sun, Zhang, Hu (2022), Expert Systems with Applications 187, 115943, Order batching and sequencing for minimising the total order completion time in pick-and-sort warehouses. 주문 배치가 피킹→유한 버퍼→분류를 지나며, 유한 버퍼 때문에 upstream blocking과 downstream starving이 발생하는 문제를 다룬다. 본 연구가 JIS line-side 최소 크기를 제시한 것은 아니다. https://doi.org/10.1016/j.eswa.2021.115943

Han, Wang, Li (2026), Chinese Journal of Management Science 34(4), 168–177, Study on the Order and Rack Sequencing Problem with Rack Buffer Zones. 제한된 이동식 랙 버퍼에서 주문 피킹 순서, 랙 반출 순서, 버퍼 배치 정책을 동시 최적화한다. 논문은 정확해 대비 평균 상대 차이 약 5.4%, 기준 알고리즘 대비 목적함수 약 9.6% 개선, 버퍼 없는 휴리스틱과의 비교에서 랙 운반 횟수 약 14.1% 감소를 보고한다. 작은 계산 사례는 주문 4/6, 랙 8/10, 상품 종류 10/15, 버퍼 3이고, 큰 계산 사례는 주문 100/150/200, 랙 400/500/600, 상품 종류 1,000/1,500/2,000, 버퍼 10이다. 단위는 주문·랙·상품 종류 수이며, 해당 연구 표에서 설정한 인스턴스 규모이지 실공장 안전재고 범위가 아니다. https://www.zgglkx.com/EN/10.16381/j.cnki.issn1003-207x.2024.0255

TAKT에 유용한 점은 세 결정을 서로 고정하지 않는 것이다. 버퍼만 늘리면 실제로 어디에 어떤 랙을 놓을지, 언제 재배열할지에 따라 성능 차이가 생긴다. 그러나 전자상거래 연구가 주문 피킹 순서를 결정변수로 둔다는 사실은 중요한 차이다. 자동차의 실제 assembly sequence가 외부로부터 주어지는 실험에서는 이를 임의로 바꾸면 안 된다. OEM 변경 가능 범위를 명시한 별도 실험에서만 순서 변경을 제어 레버로 허용한다. 근거: 위 Han et al.의 문제 설정.

창고의 품종별 다품목 주문은 자동차 variant 조합과 비슷하나, 랙 운반 감소율은 라인 정지 감소율과 같지 않다. 따라서 본 연구 수치를 TAKT 성과 목표로 쓰지 않는다.

### 2.3 철도와 항공: freeze를 취소 불가능한 약속과 rolling repair로 해석 — 2021–2025

Ivina, Ma (2024), European Transport Research Review 16, article 27, Stability assessment of railway trackwork scheduling in Sweden. 스웨덴 철도 8개 노선의 2020년 5–12월 주별 계획 32개를 같은 요일·시각에 추출했다. 자유 수정 구간은 12–4주 전, frozen 구간은 마지막 4주이며 긴급 보수 예외가 있다. 실제로 frozen 구간에서도 새 작업·취소·기간 수정이 발생했다. 이전 변경 이력, 선로 유형, 작업 위치, 작업 시간과 같은 변수를 변경 예측에 이용했다. https://doi.org/10.1186/s12544-024-00643-3

원 연구의 식 (1)을 개념적으로 쓰면,

\[
I(t,j)=\sum_x Q^t(x,j,i).
\]

\(t\)는 planning cycle, \(j\)는 horizon 기간(0–12주), \(x\)는 고유 선로 점유 작업, \(i\)는 점유시간 증가 또는 감소 유형, \(Q^t\)는 해당 유형으로 바뀐 점유시간 길이이다. 증감 유형을 구별해 집계해야 한다. 원 연구 식 (2)는 변경 여부를 설명변수로 예측하는 logistic regression이다.

\[
\log\frac{P(Y=1)}{P(Y=0)}=\beta_0+\sum_j\beta_j x_j.
\]

\(Y=1\)은 직전 주 대비 작업 길이가 변경된 경우, \(x_j\)는 설명변수, \(\beta_j\)는 추정계수. 근거는 원문 방법론 §3.3–3.4. https://link.springer.com/article/10.1186/s12544-024-00643-3

우리에게는 동일한 원리로 release snapshot을 이전 버전과 비교하여 변경 이력을 보존하는 것이 중요하다. \(p_{chg}(h,x)\)에서 \(h\)는 남은 사용 예정 시간, \(x\)는 결정 당시 확인된 과거 변경 횟수, 공급사 단계, 부품군 등의 특징이다. 변경 가능성, 변경 크기, 연쇄 길이를 분리한다. 철도 4주 수치는 사용하지 않는다. JIS의 freeze 구간이 몇 tick인지와 변경 hazard 계수는 not found.

항공의 유사 연구: Windhorst, Lauderdale, Sadovsky, Phillips, Chu (2021), AIAA AVIATION Forum, Strategic and Tactical Functions in an Autonomous Air Traffic Management System. 사전 전략 스케줄과 비행 중 전술적 충돌 해결·도착 스케줄링을 구분하여 시뮬레이션 평가했다. NASA 공개 발표 자료: https://ntrs.nasa.gov/citations/20210017703 ; 공개 연구 PDF 검색 본문: https://aviationsystems.arc.nasa.gov/publications/2021/20210016859_Windhorst_Aviation2021.pdf . 검색 본문상 전술 계획의 20분 horizon과 freeze boundary가 설명된다. 해당 수치는 그 항공 시스템 시나리오의 시간 범위로서 JIS 적용값이 아니다.

전이 가능한 것은 전략(정적 용량·공간)과 전술(이미 약속된 물류를 보존하는 짧은 주기 repair)의 분리다. 전이할 수 없는 것은 항공기가 공중에서 속도/경로를 자유롭게 조절하는 모델을 부품 용기의 자유 이동으로 해석하는 것이다.

2021년 공개 철도 제어 benchmark도 의미가 있다. Laurent et al. (2021), NeurIPS 2020 Competition and Demonstration Track, PMLR 133, 275–301, Flatland Competition 2020. 교통망에서 고장 후 재스케줄하는 과제를 grid simulator로 비교했으며 상위 제출 중 OR 접근법이 가장 좋은 성과를 보였다고 논문이 보고한다. MARL도 유망하지만 복잡한 학습기가 반드시 우세하지 않다는 해당 대회의 관찰이다. https://proceedings.mlr.press/v133/laurent21a.html . 이 결과는 자동차 버퍼 성능 비교가 아니며, TAKT에서 exact/heuristic을 건너뛰고 RL을 기본으로 삼을 근거도 아니다.

### 2.4 경제학·재고 관리: 평균 demand가 아니라 최대 경로 부족과 서비스 목표 — 2022

van der Laan, Teunter, Romeijnders, Kilic (2022), International Journal of Production Economics 249, 108509, The data-driven newsvendor problem: Achieving on-target service-levels using distributionally robust chance-constrained optimization. 기존 데이터 기반 재고 최적화의 표본 내 과적합으로 서비스 수준이 낮아지는 문제를 분석하고, 분포강건 확률제약(DRO) 방법을 공유자전거 실데이터와 수치실험에서 평가했다. 특히 실제 사례에서는 95개 대여소에 대해 하루 전체 무결품 확률 목표 90%를 두고, 대여와 동일 지점 반환의 누적 카운터가 하루 중 취하는 최대값을 필요한 시작 재고로 사후 계산했다. 다른 지점의 반환은 해당 대여소 결품이 다른 지점 결품을 유발할 수 있어 제외했고, 수요 검열 가능성도 한계로 언급한다. https://doi.org/10.1016/j.ijpe.2022.108509

이 연구의 핵심은 우리가 sequence displacement를 그대로 재고 수량으로 바꾸지 않고, **각 variant에 대해 시간 경로 전체에서 필요한 여유를 산정**하는 직접적 아이디어를 얻는다는 것이다. 단, 자전거는 동일 지점 내 대체 가능한 단위라는 가정이 JIS 전용 모듈과 다르다.

정립된 단일 기간 newsvendor의 간단한 비용 구조를 적으면,

\[
J(b)=c_o E[(b-X)_+]+c_u E[(X-b)_+],
\qquad b^*=\inf\{b:F_X(b)\ge c_u/(c_o+c_u)\}.
\]

\(X\): 불확실한 요구량 [개], \(b\): 준비량 [개], \(c_o,c_u\): 한 단위 초과/부족 비용 [cost/개], \(F_X\): 누적분포, \(x_+=\max(x,0)\). 이는 선형 초과·부족 비용, 한 기간, 단일 대체가능 품목이라는 제한적 전제에서의 표준식이다. 이 접근과 제약형 newsvendor의 관계는 위 논문 및 https://www.sciencedirect.com/science/article/pii/S0925527322001025 참조.

JIS에서는 line stop이 누락 부품 수에 선형 비례하지 않을 수 있다. 예컨대 여러 부품 중 하나만 없어도 batch 시작이 불가능하고, 동시에 두 부품이 없다고 두 배의 line-minutes가 발생하지 않는다(프로젝트 설정). 그러므로 \(c_u\)를 자동차 라인 정지 단가로 임의 환산한 뒤 단일 quantile을 구매량으로 쓰지 않는다.

### 2.5 통계·머신러닝·제어: 불확실성 보정과 닫힌 루프의 구별 — 2021–2026

**분포와 예측기의 불확실성을 검증하는 통계.** Gibbs & Candès (2021), NeurIPS 34, Adaptive Conformal Inference Under Distribution Shift, https://proceedings.neurips.cc/paper_files/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; Gibbs & Candès (2024), Journal of Machine Learning Research 25(162), 1–36, Conformal Inference for Online Prediction with Arbitrary Distribution Shifts, https://jmlr.org/papers/v25/22-1218.html . 시계열의 예측 분포가 변화하는 경우에 장기 또는 국소 시간구간의 보정 오류를 다루는 접근이다. 우리의 variant mix나 장애 유형이 바뀌는 상황에서 calibration 성능을 감시하고 다시 보정한다는 아이디어가 전이된다. 장기 coverage가 맞는다고 개별 교대 또는 심각한 장애의 조건부 안전을 보장하는 것은 아니다.

**손실을 직접 제어하는 conformal risk control(CRC).** Angelopoulos, Bates, Fisch, Lei, Schuster (2024), ICLR, Conformal Risk Control. 손실이 단조인 경우 기대 손실 제어로 split conformal을 일반화했다. 본 논문에서 예시로 다룬 것은 영상·언어의 예측 문제이며, JIS 최적화 검증은 아니다. https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://arxiv.org/abs/2208.02814 ; 공식 구현(MIT): https://github.com/aangelopoulos/conformal-risk

**제어에서의 재계획 가능성.** Stamouli, Lindemann, Pappas (2024), Proceedings of the 6th Learning for Dynamics & Control, PMLR 242, 1330–1342. 예측 영역으로 안전 제약을 설정해도 다음 시점의 최적화가 계속 feasible하다고 자동으로 보장되지 않는다는 문제를 연구하고, 새로운 예측영역을 이용하는 shrinking-horizon MPC와 조건부 재귀 실행가능성을 제시한다. https://proceedings.mlr.press/v242/stamouli24a.html . 같은 학회의 Chee, Silva, Hsieh, Pappas (2024), PMLR 242, 528–540는 모델 불확실성의 conformal 영역으로 제약을 tightening하는 방법을 평가했다. https://proceedings.mlr.press/v242/chee24a.html

TAKT는 불확실성 영역을 업데이트할 때 이미 출하한 부품, 이미 소비한 작업, 트럭 법규, 물리적 적치 한계가 변경되지 않도록 해야 한다. 후보가 모두 infeasible하면 검증된 예외 대응(예: 승인된 긴급운송/line hold/상류 재계획)을 사용하거나 실행불능을 기록한다. 로봇의 collision guarantee를 자동차 라인 무정지 보장으로 전이하지 않는다. 위 MPC 결과는 해당 제어계와 가정 안의 이론이다.

**2026년 최근 동향의 제한적 관찰.** Shahbazi & Baheri (2026), Forecasting 8(5), 77, Heterogeneous-Horizon Conformal Ensembles for Online Prediction Under Distribution Shift. 다른 보정 기간을 가진 모델의 앙상블을 사용해 급변 구간 coverage를 비교했다. 2개 합성, 3개 실제 시계열에서 연구했으며, PACE는 일부 비교에서 극단구간 coverage를 높이는 대신 구간이 더 넓고 SAOCP와 같은 형식적 regret 보장은 없다고 설명한다. https://doi.org/10.3390/forecast8050077 . 이는 2026년 현재 예측구간의 폭과 coverage를 함께 비교하는 연구가 계속되고 있다는 사례이지, JIS 버퍼 절감의 실증은 아니다. TAKT는 단기/장기 calibration window를 후보로 둘 수 있으나 효과 크기와 최적 길이는 not found. 2026년 12월호로 표시된 논문은 조사일 이후 발행호이므로 여기서 완료된 출판 성과로 사용하지 않았다.

## 3. TAKT에 적용할 수 있는 수학적 방법

아래 식은 제안 모델로서, 위 산업 연구의 목적과 제약을 프로젝트에 맞게 연결한 것이다. 기존 자동차 보고서의 완전 랜덤 접근 순서변위식은 이미 조사되어 있으므로 반복하지 않는다.

### 3.1 1단계 — 이상적 접근을 가정한 prefix deficit

family \(k\)의 variant \(v\)에 대해 freeze 직후 \(t_0\)부터 \(t\)까지,

\[
D_{kv}(t)=\sum_{n:t_0\le \tau_n\le t}q_{nkv},
\qquad
G_{kv}(t)=\sum_{u:t_0<r_u\le t}q_u\,1[k_u=k,v_u=v].
\]

\(\tau_n\)은 외생 사용 요청 tick, \(q_{nkv}\)는 요청 수량 [개], \(r_u\)는 실제 라인 경계에 도착 가능한 tick, \(q_u\)는 해당 입고 수량 [개], \(G\)는 시각 \(t_0\)의 초기 재고를 제외한 누적 입고량이다. 동시 tick에서 입고가 사용보다 먼저인지 반대인지 규칙을 고정한다.

초기 정상 운용 재고 \(I^0_{kv}\)와 추가 준비 수량 \(b_{kv}\)를 둔다.

\[
I_{kv}(t)=I^0_{kv}+b_{kv}+G_{kv}(t)-D_{kv}(t).
\]

재고의 음수를 허용하지 않고, 이후 \(D,G\)가 고정되어 있으며 모든 적합한 재고에 즉시 접근할 수 있고, 품종 대체가 없다고 가정하면 필요한 최소 추가 준비량은

\[
b_{kv}^{min}(\omega)=
\max_{t\in W}\big[D_{kv}(t;\omega)-G_{kv}(t;\omega)-I^0_{kv}\big]_+ .
\]

이 식은 위 보존식에서 모든 t에 대해 \(I_{kv}\ge0\)을 요구하여 직접 유도한 것이다. 모든 \(t\)의 부족량보다 \(b\)가 크면 충분하고, 최대 부족량을 달성한 \(t\)에서 그보다 작으면 실패한다. 공유자전거의 하루 중 최대 누적 카운터와 같은 구조이다. https://doi.org/10.1016/j.ijpe.2022.108509

**주의:** 이 결과는 고정 외생 요청·입고 경로와 즉시 접근 조건에 대해서만 정확하다. 실제 정책이 도착·수요 시각을 바꾸면 동일 하한을 다른 정책에 그대로 비교하지 않는다. 용기 단위 정수 반올림, returnable packaging, 선택 접근 및 역순 부품의 점유는 따로 계산한다. 부족분을 미래 실제 순서로 채우는 초기 준비량은 사후 오라클 하한일 뿐이다. 실제 운용은 \(\mathcal F_{t_0}\)만 이용하여 \(b\)를 정해야 한다.

variant가 공유 공간을 사용할 때 시나리오별 동시 점유 공간을 평가한다.

\[
A^{peak}(\omega)=\max_t\sum_u a_u z_u(t;\omega),
\]

\(z_u=1\)이면 물리 단위 \(u\)가 공간에 존재한다. 각 variant의 개별 peak를 단순 합하면 피크 시각이 다를 경우 지나치게 보수적일 수 있다. 반대로 이미 도착한 불필요 부품을 무시하면 공간을 과소평가한다. 슬롯·랙 규격 및 동시 점유를 다룬 창고 연구가 전이 근거다. https://www.zgglkx.com/EN/10.16381/j.cnki.issn1003-207x.2024.0255 ; https://doi.org/10.1016/j.ejor.2023.02.034

### 3.2 2단계 — 접근 제약과 빈 공간을 포함한 compact DES

공간을 연속 면적만으로 대체하지 않는다. 물리 위치 집합 \(\mathcal L\), 각 용기 \(u\)의 현재 위치 \(\ell_u\), 랙/통로/작업자의 접근 가능 집합 \(\mathcal A(s_t)\)를 둔다. 용기에서 필요한 부품이 나오기까지 걸리는 시간 \(d(u,s_t)\) [tick]도 포함한다.

\[
x_{u\ell t}\in\{0,1\},\quad \sum_\ell x_{u\ell t}\le1,
\quad \sum_u x_{u\ell t}\le1
\]

(한 위치에 한 용기인 단순 슬롯의 예). 실제 공유 랙은 packing/하중 제약으로 확장한다.

\[
\sum_u a_u z_u(t)\le A_{physical}-A_{aisle}-A_{reserved},
\quad
\sum_{a\in\mathcal M_t}h_a\le H_t.
\]

\(A_{physical}\)는 허용 전체 면적 [m²], \(A_{aisle}\)는 고정 통로 [m²], \(A_{reserved}\)는 운영상 확보한 빈 이동 공간 [m²], \(\mathcal M_t\)는 선택 재배열 동작, \(h_a\)는 동작 시간 [worker-min], \(H_t\)는 그 tick의 자원 공급량. 예약 빈 공간을 별도 공간으로 관리할 경우 이동 중 점유 가능 상태를 따로 모델링하여 이중 차감하지 않는다. 높이·하중·용기 형태의 적합성은 \(\mathrm{fit}(u,\ell)=1\)인 위치에만 할당한다. 이 식들은 TAKT용 제약이며 기존 산업의 수치 계수는 아니다. 근거: https://doi.org/10.1016/j.tre.2022.102938 ; https://doi.org/10.1016/j.ejor.2023.02.034 ; https://www.zgglkx.com/EN/10.16381/j.cnki.issn1003-207x.2024.0255

허용 재시퀀싱 한계의 예:

- FIFO: 첫 용기만 피킹, head blockage는 물리 이동 없이는 해소하지 못한다.
- \(r\)-deep: 실제 장비나 작업자 규칙으로 정의된 \(r\)개 위치 중 선택.
- 여러 lane: 각 lane의 head만 선택 가능.
- side pocket: 비어 있고 이동 동작을 수행한 경우에만 임시 보관 가능.
- 고정/유효한 작업순서 내 선택: 재배치에 필요한 작업시간과 작업 중 접근 제약 적용.

\(r\), 이동 가능한 lane 수, \(H_t\)의 실제 BMW/Škoda/Toyota/Hyundai 값은 not found. 설계 입력 또는 실제 측정으로 채울 것. 출처가 되는 대응 구조: https://doi.org/10.1016/j.ejor.2023.02.034

이 모델은 중요한 두 가지를 판별한다. (i) 같은 면적이라도 접근 형태에 따라 OOS가 달라질 수 있다. (ii) 재고 공간을 최대한 채울수록 재배열 여유가 사라질 수 있으므로 추가 재고가 고정 정책의 실제 성능을 항상 단조롭게 개선한다고 가정할 수 없다. 두 진술은 제한 접근 모델의 논리적 결과/가능성이지 TAKT에서 관측된 성능 수치가 아니다.

### 3.3 3단계 — 시나리오 생성 및 rolling-horizon repair

신호를 받을 때마다 새로운 시나리오를 구성한다. 각 시나리오에는 취소, 삽입, 차량 위치 변경, 동일 시간에 발생한 quality hold나 여러 supplier 동시 장애, 배송 지연을 시간 순서대로 넣는다. 교환 가능한 범위에서 실제 차량 및 variant를 유지하며, 단순 독립 변위 샘플만으로 실제 sequence를 생성하지 않는다.

다음 방식의 rolling optimization을 권한다.

\[
\min_{a_{t:t+H-1}}\ 
E_\omega\left[\sum_{\tau=t}^{t+H-1}
(c^{stop}_\tau+c^{hold}_\tau+c^{move}_\tau+c^{extra}_\tau)
+\Phi(s_{t+H})\right]
+\kappa J_{\text{revision}}.
\]

\(H\): 계획 horizon [ticks], \(c\): 해당 tick의 비용 [cost units], \(\Phi\): horizon 이후 미처리 상태의 proxy [cost units], \(\kappa\): 변경 비용의 환산 계수. \(J_{\text{revision}}\)은 예를 들어 이미 약속된 동작과 새 계획의 차이에 대한 비용화 지표로 둔다.

\[
J_{\text{revision}}=\sum_{i,k}w_{ik}\mathbf1[
\text{기존에 승인한 행동을 변경함}].
\]

\(w_{ik}\)를 변경 노력의 물리적 비용으로 만들 경우 \(\kappa=1\)로 사용 가능하다. 이미 비가역적인 행동에 대해서는 penalty가 아니라 hard constraint로 바꾸고, 다른 시나리오에서 동일 관측이면 현재 동작을 같게 둔다. 실행은 첫 구간의 행동만 시행한 뒤 새 신호와 실제 상태를 입력받는다. 이 식은 본 보고서의 제안이며 철도 rolling horizon, MPC, 항만 remarshalling에서 구조를 전이했다. https://doi.org/10.1186/s12544-024-00643-3 ; https://proceedings.mlr.press/v242/stamouli24a.html ; https://doi.org/10.1016/j.tre.2022.102938

중요: planning horizon \(H\), replan cycle, 실제 supplier freeze \(F\), 시뮬레이터 전체 horizon \(T\)는 각각 별도 레버/상태이다. 외부 연구에서 그 최적 비율은 not found. 그리고 end-to-end 정책 검증에서는 원래 8.6일의 ledger를 동일하게 사용하여 내부 planning proxy와 외부 성과를 혼동하지 않는다.

### 3.4 4단계 — 서비스 목표, 경제성과 꼬리 위험

선형화 가능한 독립 단일 variant에는 prefix deficit quantile이 첫 후보가 될 수 있다. 하지만 실제 다품종 설계는 \(x=(A,\text{rack topology},b,\mu)\)로 표현한다.

\[
\min_x K(x)+E_\omega[C(x,\omega)]
\quad\text{s.t.}\quad
P_\omega(L_d(x,\omega)>\ell_{\max})\le\epsilon,
\quad x\in\mathcal X .
\]

\(K(x)\)는 설비·예약 공간·기간 환산 비용, \(C\)는 운영비용, \(L_d\)는 disruption당 정지분, \(\ell_{\max}\)는 사전 허용 손실 [line-min/disruption], \(\epsilon\)은 초과 허용 확률, \(\mathcal X\)는 물리/법적/작업 제약이다. \(d\)의 분포를 반드시 정의한다. 완전히 무장애 episode에서의 발생 확률과 장애가 발생한 episode에서의 조건부 손실은 다르다. 본 제안의 통계적 근거: https://doi.org/10.1016/j.ijpe.2022.108509

분포강건 최적화(DRO)에서는 관측 분포 \(\widehat P\) 근방에 ambiguity set \(\mathcal P_\rho\)를 두고

\[
\sup_{P\in\mathcal P_\rho}P(L_d>\ell_{\max})\le\epsilon
\]

를 만족시키도록 한다. 예컨대 Wasserstein 거리 \(W(P,\widehat P)\le\rho\)를 사용할 수 있다. 다만 permutation의 거리, variant별 공간 단위, 동시 장애를 보존하는 시나리오 거리 및 반경 \(\rho\)는 별도로 정의하고 calibration해야 한다. 위 연구의 반경을 JIS에 직접 적용하는 근거는 not found. https://doi.org/10.1016/j.ijpe.2022.108509

꼬리위험에는 다음 표준 시나리오 CVaR 표현을 쓴다.

\[
\mathrm{CVaR}_{\alpha}(L)
=\min_{\eta\in\mathbb R}\left\{
\eta+\frac{1}{1-\alpha}\,E[(L-\eta)_+]\right\}.
\]

동일 확률 n개 시나리오에서는 기대값을 \(n^{-1}\sum_i(L_i-\eta)_+\)로 바꾼다. \(\alpha\)는 신뢰수준(예: 비교용 0.90/0.95), \(\eta\)는 임계 손실, \(L_i\)와 CVaR은 동일 단위(line-min/disruption 또는 cost/episode)이다. 이는 금융에서 확립된 Rockafellar & Uryasev (2000), Journal of Risk 2(3), 21–41의 CVaR 최적화 표현이다. https://doi.org/10.21314/JOR.2000.038 . 2025년 항만 연구로의 직접적인 전이 사례: https://doi.org/10.11221/jima.75.172

서비스 수준·CVaR·평균 비용 세 가지가 모두 같은 목표는 아니다. CVaR 최소화가 희귀 장애의 무정지를 보장하지 않으며, 선형 부족비용이 비례 line stop과 같지도 않다. 본 연구에서는 Pareto 표(공간, 처리시간, OOS, line-minutes, 기존 비용, OTIF)를 먼저 내고, 채택을 위한 경제·안전 판정 계약을 사전에 고정한다.

### 3.5 5단계 — finite-sample calibration 및 비단조성 문제

교환 가능한 독립 episode \(i=1,\ldots,n\)을 calibration에 사용한다. 예측 모형과 물리 동작 정책을 먼저 fit 데이터로 고정하고, calibration에서 목표를 충족하는 크기를 선택한다. 각 episode에서 이상적 prefix deficit 또는 고정 정책군에서 요구된 최소 feasible buffer를 scalar score \(S_i\)로 잡는 경우 split conformal의 순서통계량 아이디어를 사용할 수 있다.

\[
k=\lceil(n+1)(1-\epsilon)\rceil,\qquad
q=S_{(k)},
\]

단 \(k>n\)이면 \(q=+\infty\)로 처리한다. ties는 보수적인 coverage가 가능하며, exchangeability 및 score가 평가와 동일하다는 조건 아래 새로운 episode의 marginal coverage가 최소 \(1-\epsilon\)이다. 예측 모형에 기반한 upper residual score를 사용할 경우 \(S_i=B_i^{req}-\widehat B(X_i)\), 결정량은 \(\widehat B(X_{new})+q\)로 구성할 수 있다. 음수·정수·공간 제약을 고려한 후 실제 정책을 평가해야 한다. 근거: https://arxiv.org/abs/2208.02814 ; https://proceedings.neurips.cc/paper_files/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html

CRC 일반화의 식(Angelopoulos et al. 2024)을 용량 후보로 해석하면,

\[
\widehat R_n(b)=\frac1n\sum_{i=1}^n L_i(b),\qquad
\hat b=\inf\{b:\frac{n}{n+1}\widehat R_n(b)+\frac{M}{n+1}\le\alpha\}.
\]

\(L_i(b)\in[0,M]\)는 증가하는 보호 수준 b에 따라 단조 비증가하는 손실, \(\alpha\)는 기대손실 목표(여기서는 CVaR의 신뢰수준과 별개의 기호), \(M\)은 확정 상한. 논문의 교환가능성·단조성·극단 보호 수준의 조건 등을 충족할 때 새로운 episode의 기대손실을 제어할 수 있다. https://arxiv.org/abs/2208.02814 ; https://github.com/aangelopoulos/conformal-risk

적용상 함정:

- 한 episode에서 수천 tick이 나와도 독립 episode 수가 수천인 것은 아니다. 같은 시드의 연쇄 장애를 독립 표본으로 세지 않는다.
- FIFO와 고정 dispatch의 조합에서 공간 b를 늘리는 것만으로 실제 손실 \(L_i(b)\)가 단조 감소하는지는 검증이 필요하다. 큰 버퍼에 작은 버퍼 정책을 포함하는 중첩된 **실행 가능 정책 집합**의 사후 최적값은 단조적일 수 있지만, 사후 최적값은 온라인 정책의 실제 손실이 아니다.
- 그래서 비단조 정책에는 CRC 공식을 직접 쓰지 않는다. 고정 후보를 독립 calibration/test로 평가하고 다중 후보 선택을 별도 처리한다. 물리 최대 공간에서 목표를 충족하지 못하면 infeasible을 표시하며 허구의 infinite rack을 만들지 않는다.
- \(M=1\)인 사건 실패 지시변수에서 \(\alpha=0.05\), calibration episode n=15이면 최소 보정항 \(1/16=0.0625\)가 목표를 초과한다. 경험상 실패가 없어도 위 식은 통과하지 못한다. 이는 산술 결과이지 외부 공장의 측정치가 아니다. 95% marginal quantile을 유한 rank로 만들려면 적어도 19개의 독립 calibration score가 필요하다. 실제 희귀사건 효과 검정에는 더 많은 샘플이 필요할 수 있으며, 필요한 수는 효과크기/군집상관/신뢰수준에 따라 별도 산정한다.

온라인 분포 변화의 후보인 ACI의 개념적 업데이트는 \(\alpha_{t+1}=\alpha_t+\gamma(\alpha-e_t)\), \(e_t=1\)이면 새 관측이 예측영역 밖에 있다는 뜻이다. \(\gamma\)는 업데이트 크기이다. 목표 \(\alpha\)와 실제 오차 \(e_t\) 차이로 다음 예측구간의 보수성을 바꾼다. 이것은 Gibbs & Candès의 ACI에서 가져온 개념이며 실제 필요한 variant가 아직 밝혀지지 않았을 때는 feedback을 소급 삽입하지 않는다. 구현의 경계 처리, 지연된 label, 분포 변화의 허용 범위가 중요하다. https://proceedings.neurips.cc/paper_files/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://jmlr.org/papers/v25/22-1218.html

## 4. 정량 근거 및 조건부 전이

서로 다른 산업의 수치를 평균 내거나 차량 등가 버퍼로 환산하지 않는다. 아래는 논문 또는 공개 자료에서 확인한 값이다. 수치가 없는 경우 not found라고 한다.

| 출처·연도·venue | 보고값과 분모 | 조건 / 전이 한계 | 원문 URL |
|---|---|---|---|
| Jin et al., 2022, Transportation Research E 168 | 모델 중 하나가 실용 크기 문제에서 수백 ms로 최적해를 구했다는 저자 보고; 상세 분포 not found | 항만 사전 재배열; 계산시간은 컴퓨터와 문제 크기 종속. TAKT tick budget이 아님 | https://doi.org/10.1016/j.tre.2022.102938 |
| van der Laan et al., 2022, IJPE 249 | 수치실험 목표 90/95/99%, 반복 1,000회; 60개 설정(고정 목표·거리 규칙별) | 합성 분포 및 회귀 특징에 따른 비교. service level은 재고 결품 확률이지 OTIF가 아님 | https://doi.org/10.1016/j.ijpe.2022.108509 |
| 동일 연구 Table 2, 정규 수요 CV=0.3 | 목표 95%, N=10: SAA 83%, WD 91%, KLN 97%; N=20: SAA 85%, WD 95%, KLN 98% | sample size는 수요 관측 수; 저자가 보고한 추정 달성 수준. 더 보수적인 방식의 평균 초과재고도 함께 비교해야 함 | https://doi.org/10.1016/j.ijpe.2022.108509 |
| 동일 연구 공유자전거 | 95개 station, 목표 90% station-days 동안 하루 전체 무결품 | 관측된 이용 및 같은 대여소 반환, 미관측 수요 검열 가능. JIS의 다품종 조합이 아님 | https://doi.org/10.1016/j.ijpe.2022.108509 |
| Boschma et al., 2023, EJOR 310 | 두 가상 소형 layout으로 조정; 7개 네덜란드 터미널 참고; 공개 문제별 training/evaluating realizations 각각 250 | 접근/반출 불확실성 구조와 calibration 분리만 전이. 자동차의 적정 슬롯 수 not found | https://research.utwente.nl/en/publications/approximate-dynamic-programming-for-container-stacking/ ; https://github.com/boschma2702/ContainerStacking/ |
| Ivina & Ma, 2024, ETRR 16 | 8개 노선, 32개 주별 schedule snapshot, rolling 13주 분석; 12–4주 자유 수정 / 마지막 4주 freeze | 철도 보수 작업 계획; 변경 이력 예측 구조만 이전. JIS freeze 값으로 사용하지 않음 | https://doi.org/10.1186/s12544-024-00643-3 |
| Zhang et al., 2025, AEI 65 | 216척 수출선, 40ft 운영기록 280,542건; 20/40ft 분리 적재 | real terminal training records, 원시 파일 공개 not found. 부품 footprint·작업시간 이전 불가 | https://doi.org/10.1016/j.aei.2025.103112 ; https://www.sciencedirect.com/science/article/pii/S1474034625000059 |
| Ikuma et al., 2025, JJIMA 75(4E) | 합성 시나리오에서 CVaR 최적화와 비교; 실제 라인 손실 개선 범위 not found | risk objective 전이만 가능 | https://doi.org/10.11221/jima.75.172 |
| Han et al., 2026, CJMS 34(4) | 소형/대형 rack buffer 3/10; 평균 정확해 차이 5.4%; 기준 대비 9.6%, 무버퍼 대비 랙 운반 14.1% 감소 | computational case, 목적함수는 랙 반출/운반. OEM 라인 손실이나 buffer %가 아님 | https://www.zgglkx.com/EN/10.16381/j.cnki.issn1003-207x.2024.0255 |
| Shahbazi & Baheri, 2026, Forecasting 8(5) | 합성 2개/실제 시계열 3개 비교; JIS 적용 결과 not found | 극단 coverage와 폭의 trade-off, heuristic 보정의 근거 | https://doi.org/10.3390/forecast8050077 |

**우리 공장에 대한 필요한 숫자:** Leipzig, Regensburg, Mladá Boleslav, Mikawa, Asan, Spartanburg별 변경 후 variant 피크 부족량, 실제 line-side footprint, rack 접근 깊이, 긴급 피킹/재배열 시간 분포, freeze 이후 변경 확률과 군집 길이, 기준 OOS parts/disruption과 lost line minutes/disruption은 이웃 산업 자료로부터 not found. 프로젝트 보드는 공장 이름에서 영감을 받았을 뿐 외부 원자료가 없으면 공장 실측으로 주장할 수 없다.

## 5. 공개 검증자료: 계획과 실제의 짝을 찾되 실제 JIS 로그로 오인하지 않는다

### 5.1 요구되는 직접 자료

검증 단위는 동일 차량/작지와 부품군에 연결된 날짜가 붙은 supplier release revision 및 실제 assembly sequence이다. 다음 최소 조건을 만족해야 한다.

- release의 생성·송신·수신 timestamp와 revision, 취소/삽입 상태;
- supplier의 생산·포장·적재·출발 commitment와 수량;
- 실제 부품 variant 및 소비 순번, 소비 timestamp;
- 접근 제약·용기 크기와 위치·라인 정지 원인;
- 누락·비가역 행동·최종 미완료 작업의 표시;
- 연구 사용, 재배포, 재식별 제한에 대한 허가.

**공개적으로 다운로드 가능한 실제 dated assembly sequence와 supplier release records를 주문 단위로 결합한 데이터: not found.** 기존 일반 보고서의 결론을 재확인했으나, 이는 세상에 그러한 자료가 없다는 증명이 아니다. 공개 EDI 예시, 전용 정적 벤치마크, 이웃 산업 로그가 이 조건을 충족하지 못한다. 기존 검토 링크: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q106/webgpt.md

### 5.2 이웃 산업에서 확인한 검증자료

| 자료 / 관리기관 | 제공 범위와 observation unit | 접근 조건 및 한계 | TAKT에서 사용 |
|---|---|---|---|
| ContainerStacking, Boschma et al. (2023) 저자 코드 | JSON의 반입/반출 batches, container ID, 반출 batch ID, batch 내 순번; 계획 시 -1, 학습/평가에서 순번 실현. 문제별 training/evaluating 250 realizations | 공개 GitHub README와 코드. 논문 CC BY, 코드·데이터의 별도 라이선스는 확인 못함(not found); 공개 열람이 재배포 권한은 아님. 실제 달력 timestamp 및 자동차 JIS release 없음 | 비선견성, 제한 적치·재배열 알고리즘 단위 검증 | https://github.com/boschma2702/ContainerStacking/ ; https://research.utwente.nl/en/publications/approximate-dynamic-programming-for-container-stacking/ |
| Flatland, Laurent et al. (2021) | grid 기반 열차 조정 문제와 장애 시뮬레이션 | PMLR 논문 공개. 사용하려는 simulator 버전별 라이선스 확인 필요; 실제 OEM 이벤트 없음 | planning deadline, 실행 실패, 비교 기준 검증 | https://proceedings.mlr.press/v133/laurent21a.html |
| OCEL Logistics, Knopp & Graves (2023 자료; 2026 v3) | 35,761 events, 14,013 objects, 14 event types, 7 object types(표준 사이트 설명). 컨테이너·transport document·truck·handling unit 등과 재예약 사건 | 표준 사이트와 Zenodo 공개 synthetic log 및 CPN. v3 메타데이터 공개, 정확한 라이선스 조건은 이번 접근에서 확인되지 않음(not found). 실제 공장 운영이 아니라 simulation | 다객체 event ledger, 놓친 출발과 재예약 이력의 구조 검증 | https://www.ocel-standard.org/event-logs/simulations/logistics/ ; https://zenodo.org/records/18373888 |
| BPI Challenge 2019, Boudewijn van Dongen, 4TU.ResearchData | 2018년 purchase-to-pay: 76,349 구매문서, 251,734 item cases, 1,595,923 events, 42 activities; 익명 vendor ID 등 | 챌린지 사이트가 공개 데이터 및 CSV를 안내, 공식 저장소 직접 열기는 403. 별도 데이터 미러는 CC BY 4.0으로 명시하나 재배포 전 원본 라이선스 확인 필요. 승인 workflow 및 실제 자동차 조립순번 없음 | 공급사/주문/시각의 join, revision 이벤트 처리의 기초 검증 | https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/ ; https://research.tue.nl/p/en/datasets/bpi-challenge-2019 ; https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 ; https://frosch.cosy.sbg.ac.at/datasets/eventlogs/bpi2019/-/blob/main/README.md |
| US DOT BTS Reporting Carrier On-Time Performance | 국내 항공편별 계획 및 실제 출발·도착, 결항·우회, 지연 분; 월별 개별 항공편 자료 | 공식 공개 다운로드. 개별 데이터 이용/재배포 조건은 원 사이트 확인, 실제 freeze revision stream·부품 release 없음 | 실제 dated scheduled-vs-realized 순서·시간 변경의 hold-out pipeline을 검증(단 항공 데이터의 의미만) | https://www.transtats.bts.gov/ot_delay/ ; https://www.transtats.bts.gov/TableInfo.asp?QO_fu146_anzr=b0-gvzr&gnoyr_VQ=FGJ ; https://www.transtats.bts.gov/DL_SelectFields.aspx?QO_fu146_anzr=b0-gvzr&gnoyr_VQ=FGJ |
| INFORMS RAS Problem Solving Competition 2026 | 철도 최적화용 공식 문제·데이터·평가 자료 | 등록 이후 접근 링크 제공, 대회 목적에 한정한다는 명시적 조건. 범용 공개 데이터가 아님 | 명시적인 held-out 채점 설계의 참고만; 무단 데이터 사용 금지 | https://connect.informs.org/railway-applications/new-item3/problem-solving-competition682 |

### 5.3 데이터 모델: OCEL 2.0을 빌려 쓰는 이유

OCEL 2.0은 timestamp가 있는 event와 여러 객체, 객체의 시간별 속성, qualified event/object relationship을 표현한다. https://www.ocel-standard.org/ . 위 Logistics 사례는 동일 운송 문서에 원래 차량과 대체 차량을 구별하여 연결하는 방식으로 재예약을 표현한다. https://www.ocel-standard.org/event-logs/simulations/logistics/

TAKT에서 최소 객체는 work_order, vehicle, part_unit/container, supplier_release, truck, line, buffer_location, disruption이고, event는 release_received, revision_received, packed, loaded, departed, arrived, placed, moved, request_due, picked, consumed, blocked_start, blocked_end, recovered이다. 모든 시뮬레이션 이벤트의 미래 생성시각이 decision feature로 들어가지 않도록 event_time과 observed_at, effective_at을 구별한다. 이 표준을 채택하더라도 데이터가 실제로 계측되어야 하며 현재 단일 재고량의 사후 배분은 물리적 identity의 대체물이 아니다.

검증 등급을 사전에 표시한다: (1) synthetic micro-case로 논리 검증, (2) 이웃 산업 benchmark로 접근/재계획 구조 검증, (3) TAKT 시뮬레이션 로그로 내부 효과 검증, (4) 실제 자동차 release–assembly pair로 외부 효과 검증. 이번 작업에서는 4번 원자료는 not found이며 2–3번 실험도 실제 실행하지 않았다.

## 6. 재현 가능한 비교와 반증 계획

### 6.1 분석 단위와 사건 정의

**Disruption ID를 정책 외생적으로 생성**한다. 예를 들어 revision/quality-hold/재투입 묶음을 동일 근본 incident로 기록하고, 두 팔에서 동일한 exogenous event ID와 발생 예정 tick을 공유한다. 사건 종료는 동일한 사전 규칙(고정 평가 window 또는 외생 signal 해소+고정 후속 창)으로 결정한다. 실제 복구 시각과 길이는 별도의 결과이다. 버퍼 정책이 달라진 뒤 발생한 정지마다 새 incident ID를 만들어 분모가 달라지면 안 된다.

겹치는 disruption은 line×tick 집합의 합집합으로 총 손실을 계산하고, disruption별 손실 배분은 고정된 귀속 규칙 또는 joint event 단위로 보고한다. 이 설계는 우리 paired 비교를 위한 제안이다. 외생적 동적 고장 benchmark의 참고: https://proceedings.mlr.press/v133/laurent21a.html . 동시 공급사 충격의 실제 분포는 not found.

### 6.2 1차 지표: 실제 부품 접근 실패와 line-minutes

부품 수량까지 포함하는 OOS를 다음처럼 정의한다. 수요 요청 \(j\)는 부품군·variant·차량/작지와 첫 요청 tick \(\tau_j\), 수량 \(q_j\)를 갖는다. 해당 요청의 필요 시간 안에 합법적으로 접근·할당 가능한 수량을 \(q_j^{acc}\)라 둔다.

\[
OOS_d=\sum_{j\in J_d}(q_j-q_j^{acc})_+,
\qquad
\overline{OOS}=\frac{\sum_d OOS_d}{N_D}.
\]

단위는 parts/disruption. \(J_d\)는 사전 귀속된 고유 요청 집합, \(N_D\)는 공통 외생 disruption 수. 같은 요청의 반복 재시도를 OOS 신규 부품으로 세지 않는다. 초기 예약/정상 시퀀스 대비 단순 순번 불일치 수는 별도 \(M_d^{seq}\)로 표시한다. OOS를 전체 결품과 혼동하지 않기 위해 physical absence와 access blocked를 별도로 분해한다. **이 정의는 기존 보고서의 accessible-variant 실패를 수량 수준으로 확장한 제안**이다. 근거가 된 접근 문제: https://doi.org/10.1016/j.ejor.2023.02.034 .

라인 손실은 30초 tick이므로,

\[
LM_d=0.5\sum_{\ell,t\in W_d} \mathbf1[
\text{line }\ell\text{ has demand, is otherwise ready, and is blocked by JIS at }t],
\]

단위 line-min/disruption이다. 한 공장 다중 라인이 동시에 멈추면 plant wall-clock minutes와 line-minutes를 구별한다. 기존 시뮬레이터의 일반 line-stop 장부 정의와 JIS attribution을 구분한다. 한 line×tick에서 여러 missing components가 있더라도 총 line-minutes는 한 번만 계산한다. JIS가 단독 병목인 경우와 다른 결품과 공동 병목인 경우를 분리한다. 현 상태에서 해당 JIS 제약만 완화한 local shadow check로 start 가능 여부를 계측하거나, 별도 twin replay로 전 기간 차이를 측정한다. 이 둘은 서로 다른 causal estimand이다. 실제 귀속 정확도 검증은 not found.

추가로 \(\overline{LM}=\sum_d LM_d/N_D\), line-minutes/100 due vehicles, \(P(LM_d>\ell_{\max})\), empirical CVaR, 물리 결품률, buffer peak occupancy, 이동 횟수/작업분, 미완료 주문 수, 기존 장부 비용과 OTIF를 병기한다. 사건이 0건인 run은 ratio를 0으로 꾸미지 않고 NA로 표시하며 총 분자/분모는 보존한다.

### 6.3 팔 구성: 공간의 효과와 동작의 효과를 분리

모든 팔의 시작 stock 및 공간/인력 투자 차이를 기록한다. 아래 arm 명칭은 실험 제안이며 현행 TAKT가 이미 JIS를 구현했다는 뜻이 아니다.

| 팔 | 물리 용량 | 동작 / 정보 |
|---|---|---|
| I0 | 기존 동일 재고와 공간 | 기존 engine에 identity/revision 계측만 추가, 원래 집계 정책 변경 없음 |
| B0 | 현행 합법적 line-side 공간 \(A_0\) | 측정된 실제 기본 접근·재배열 규칙 \(R_0\), 별도 예측 없음 |
| B1 | \(A_0+\Delta A\) | \(R_0\) 동일. 단순 prefix 또는 고정 시간 커버 기반 여유 수량, 추가 인력 없음 |
| B2 | \(A_0\) | 합법적 제한 resequence/빈 위치 확보/선제 재배열, 인력·시간 명시 |
| P | calibration으로 선택한 \(A^*,b^*,R^*\) | revision 조건부 시나리오, rolling repair, 사전 서비스 및 꼬리 목표 |
| O | 물리 제약을 유지하거나 명시적으로 완화 | 미래 sequence를 알고 있는 oracle은 낙관적 하한 진단용. 채택 후보 아님 |

B0가 현장 FIFO인지 여부는 입력으로 측정하며 알 수 없으면 가정한 FIFO를 별도 synthetic baseline이라고 표시한다. I0는 기존 동작 보존 검증용이다. I0가 원래 수량·배치·비용을 재현하지 못하면 JIS 성능 비교 전에 계측 구현을 고친다. B1/B2의 효과 분리는 Han et al.(2026)의 공동 순서·버퍼 구조와 Jin et al.(2022)의 선제 재배열 동기에서 착안했다. https://www.zgglkx.com/EN/10.16381/j.cnki.issn1003-207x.2024.0255 ; https://doi.org/10.1016/j.tre.2022.102938

### 6.4 작은 수치 검증: 같은 순번 변위라도 필요한 공간이 다르다

다음은 재현용 **인공 사례**이며 논문 실측도 실제 시뮬레이터 실행 결과도 아니다. 첫 요청 실패와 라인 복구까지의 2 tick만 보는 최소 unit test를 설계한다. 각 disruption은 독립된 초기 상태로 리셋한다.

- 동일한 초기 release: A 다음 X. 공급사는 A와 X를 미리 line-side 경계까지 가져온다. A는 2 면적 단위(설명용 가상 단위), X는 calibration에서는 B(2), held-out에서는 C(3).
- \(t=0\)에 assembly 첫 요청이 X로 바뀐다. 변경 전 A가 먼저 배치되고, X는 공간이 허용되면 독립 접근 가능한 위치에 미리 배치된다. 그렇지 않으면 upstream staging에 대기한다.
- 공간 B0=3, B1=4. 모든 부품은 단독으로 기존 공간에 들어간다. 추가 이동으로 외부 staging의 X를 들이고 A를 밖으로 교체하는 데 정확히 2 ticks가 든다고 가정한다. 이를 완료하는 t=2에서 X를 꺼낼 수 있다. 교체 과정의 물리 용량은 준수한다. 이후 두 번째 요청은 이 최소 실험 범위 밖이며 full DES에서 평가해야 한다.
- 첫 요청 X에 대해 즉시 가용하지 않으면 OOS=1, 두 tick(t=0,1) 동안 다른 제약 없이 line blocked라고 가정하면 LM=1.0 min.
- calibration으로 B0/B1 중 첫 disruption을 해결하는 최소 후보 B1을 선택한 뒤, C held-out에는 변경하지 않는다.

| case | 준비 순서 → 첫 실제 요청 | \(a_A+a_X\) | B0: OOS, LM | B1: OOS, LM |
|---|---|---:|---:|---:|
| calibration | A,B → B | 4 | 1, 1.0 min | 0, 0.0 min |
| held-out | A,C → C | 5 | 1, 1.0 min | 1, 1.0 min |

수치가 재현되는 아래 Python 3 코드는 명시적 규칙에 대한 실행 가능한 oracle fixture이다. 이 보고서 작성 시 코드를 실제 실행한 것은 아니고 결과는 식을 직접 계산했다.

    def first_request(space, a_A, a_X, emergency_ticks=2):
        # A is staged first; X can be stocked if and only if it fits.
        in_buffer = (a_A + a_X <= space)
        if in_buffer:
            return (0, 0.0)
        assert a_X <= space and a_A <= space
        return (1, 0.5 * emergency_ticks)

    cal = (2, 2)
    holdout = (2, 3)
    assert first_request(3, *cal) == (1, 1.0)
    assert first_request(4, *cal) == (0, 0.0)
    chosen = min(b for b in (3, 4)
                 if first_request(b, *cal)[1] == 0.0)
    assert chosen == 4
    assert first_request(3, *holdout) == (1, 1.0)
    assert first_request(chosen, *holdout) == (1, 1.0)

이 예의 역할은 단순한 sequence displacement가 동일해도 variant 크기에 따라 필요한 공간이 달라진다는 논리 검증이다. 실제 부품 종류와 크기를 이 숫자로 초기화하라는 뜻이 아니다. 같은 면적에서 B가 다른 용기 뒤에 막힌 예제를 추가하면 접근 가능성의 별도 중요성도 검증할 수 있다. 참조 구조: https://doi.org/10.1016/j.ejor.2023.02.034 ; https://www.zgglkx.com/EN/10.16381/j.cnki.issn1003-207x.2024.0255

### 6.5 실제 TAKT 평가 절차

1. 기존 코드 revision, board, 30초 tick, 실행 horizon, truck/dock 제약, 현 장부 식, 정책 파라미터, 동일 이벤트 tie-breaker, RNG 방식, 외생 disturbance manifest를 seal한다. tick 순서와 종료 처리 규칙을 명문화한다. 초기 buffer stock은 horizon 이전 발생한 release와 함께 기록한다.
2. 훈련/정책 개발 시드, calibration(크기/목표 위험 선택) 시드, held-out evaluation 시드를 완전히 분리한다. seed 번호 예시는 서로 겹치지 않는 집합을 고정하되 n은 필요한 효과 검출력과 계산 예산을 평가 후 사전 등록한다. 한 공장 내부 seed hold-out과 다른 공장 board transfer는 구분한다. 실제 데이터에서는 chronological split 및 연쇄 episode의 동일 split 유지가 필요하다.
3. 공통 난수는 차량 수요·변경·quality·운송 지연 등 외생 사건 별 keyed streams 또는 event tape로 고정한다. 정책 분기 때문에 난수 호출 순서가 달라져 다른 장애가 나오지 않도록 한다. 정책 자체가 원인인 정지와 대기, 운송시각의 변화는 결과로 남긴다.
4. calibration에서 \(A,r,H_t,b\) 및 reserve 조합을 사전 유한 후보로 만들고, 각 candidate에서 phase-specific freeze, actual access, capacity 및 안전 위반을 검증한다. 그 뒤 공간–평균 손실–꼬리 손실의 Pareto를 계산한다. 최종 한 후보를 freeze하고 test를 보고 다시 선택하지 않는다.
5. 동일 seed의 B0/B1/B2/P를 end-to-end 재생한다. 외생 sequence change, 동일 부품 요구, 같은 시작 조건을 유지하고, 실제 접근·변경·복구 이벤트를 저장한다. 고정 assembly demand replay는 sizing 분리 시험이며 정책이 실제 조립 시계와 상류 수요를 바꾸는 full DES는 별도 시험이다.
6. 시뮬레이션 종료 시 잘린 disruption은 모든 팔에 공통 처리한다. 종료 전 시작한 장애의 loss는 관측 horizon 내 손실과 미복구 표시를 함께 기록한다. 필요시 미리 고정한 follow-through window를 별도 평가하되 원래 8.6일 ledger 결과와 혼합하지 않는다. 종료 시 미완료 overdue work order는 기존 close-only tardiness가 0일 수 있다는 프로젝트 의심사항을 별도 표시한다.

외생 사건과 계획 변경의 불확실성을 결합한 구조에 대한 참고: https://github.com/boschma2702/ContainerStacking/ ; https://doi.org/10.1186/s12544-024-00643-3 ; https://proceedings.mlr.press/v133/laurent21a.html . 위 절차 자체는 TAKT용 실험 설계이다.

### 6.6 집계와 통계 판정

각 held-out seed pair \(s\)의 외생 disruption 수 \(D_s\)를 고정하고, P와 baseline B0의 총 line-minutes 및 OOS 부품 차이를 각각 \(\Delta LM_s,\Delta OOS_s\)라 둔다. 음수는 개선이다.

\[
\widehat{\Delta}_{LM}
=\frac{\sum_s(LM_s^P-LM_s^{B0})}{\sum_s D_s},
\quad
\widehat{\Delta}_{OOS}
=\frac{\sum_s(OOS_s^P-OOS_s^{B0})}{\sum_s D_s}.
\]

단위는 line-min/disruption과 parts/disruption. 이는 모든 disruption을 동일 가중하는 estimand다. run을 동일 가중하려면 \(D_s>0\)인 run의 paired ratio 차이 평균을 별도로 보고한다. 서로 다른 추정량을 섞지 않는다.

신뢰구간의 한 후보는 seed pair(또는 독립 shock block)를 단위로 재표집하는 paired cluster bootstrap이다. 양쪽 팔을 같은 cluster index로 재표집하며 ratio의 분자·분모를 재계산한다. 정상 근사가 합리적이고 각 seed에 한 개 독립적 손실 차이 \(Z_s\)를 부여하는 단순 사례에서는 \(\bar Z\pm t_{n-1,0.975}s_Z/\sqrt n\)을 보조로 사용한다. 여기서 \(s_Z\)는 pair 차이 표준편차이다. 신뢰수준 95%는 보고용 설계 예시이고 기존 project 판정 계약을 우선한다. 데이터가 없어 실제 CI, power, 적정 n은 not found. exchangeability와 shift에 따른 통계 보정 한계의 참고: https://jmlr.org/papers/v25/22-1218.html ; https://arxiv.org/abs/2208.02814

희귀사건 무실패를 확정 안전으로 해석하지 않는다. 독립 Bernoulli episode \(n\)개에서 실패 0건일 때 \(P(0\text{ failures})=(1-p)^n\)를 0.05로 놓으면 95% 단측 정확 상한은

\[
p_U=1-0.05^{1/n}.
\]

예를 들어 n=15이면 약 18.1%, n=59이면 약 4.95%이다(수학 계산값, 산업 보고값 아님). 동일 seed에 반복된 tick과 장애를 독립 n으로 세면 이 계산은 무효이다. 이 계산은 이항분포의 0건 확률에서 직접 유도했다. 95% 목표를 정할 경우 이 정도로 독립 episode 확보가 중요하다는 뜻이며, n=59가 모든 비교의 검정력에 충분하다는 뜻은 아니다.

다음 표의 빈 칸은 실제 실행이 필요하다. 숫자를 만들어 채우지 않는다.

| metric | B0 | B1 | B2 | P | P−B0 paired estimate & CI |
|---|---:|---:|---:|---:|---:|
| 외생 disruptions N | not found | not found | not found | not found | 동일 N 요구 |
| OOS parts/disruption | not found | not found | not found | not found | not found |
| lost line-min/disruption | not found | not found | not found | not found | not found |
| CVaR(line-min/disruption) | not found | not found | not found | not found | not found |
| peak area m² / peak usable slots | not found | not found | not found | not found | not found |
| movement labor-min/disruption | not found | not found | not found | not found | not found |
| total ledger / OTIF | not found | not found | not found | not found | not found |
| open overdue / unrecovered | not found | not found | not found | not found | not found |
| legal/physical violations | not found | not found | not found | not found | not found |

### 6.7 어떤 결과가 방법을 반증하는가

다음은 판정 계약의 초안으로, 허용 margin/비용 단가/목표 위험은 실제 평가 전에 project owner가 결정할 사항이다. 명확한 개선 증거가 없는 것과 악화를 입증한 것은 구분한다.

- held-out에서 P의 LM 차이가 개선 방향으로 의미 있게 움직이지 않거나 CI가 사전에 정한 개선 기준을 충족하지 않으면 **채택 근거 부족**. 명백하게 더 악화되면 해당 조건의 방법을 기각한다.
- OOS 감소에도 line-minutes가 감소하지 않으면 운영 목적 실패. 반대로 OOS가 늘어도 line-minutes가 감소할 수 있으므로 trade-off 원인을 공개하고 사전 정의한 OOS guardrail로 판정한다.
- 예측 coverage나 validation risk가 목표를 충족하지 못하거나 특정 variant/공장의 큰 장애에서 반복 실패하면 transfer가 검증되지 않은 것이다. 전체 평균으로 subgroup 실패를 감추지 않는다.
- P가 B1/B2보다 추가 가치가 없으면 복잡한 예측·ADP/MPC를 채택하지 않는다. B1이 공간을 적게 사용하고 유사 서비스 수준이면 더 단순한 정책을 우선한다.
- 추가 비용·인력·면적을 누락하거나 접근 불가능한 부품을 즉시 피킹했거나 미래 release를 사용했다면 실험 자체가 무효다.
- freeze, variant mix, 공급 지연 상관구조를 바꾸면 효과가 사라지는 경우 그 운용 범위를 좁혀야 한다. 공장별 실제 로그가 없는 한 외부 검증 완료를 주장하지 않는다.
- 기존 장부가 미완료 지각을 누락하는 문제로 총비용 방향이 바뀌는 경우, close-only ledger 결과와 terminal overdue 진단을 병기한다. 기존 scoring과 수정 scoring의 효과를 한 숫자로 합치지 않는다. 내부 프로젝트 설정에 대한 참조는 기존 Q106 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q106/webgpt.md

방법론의 직접 근거는 out-of-sample service 검증 연구(https://doi.org/10.1016/j.ijpe.2022.108509), 물리 제약 및 uncertain retrieval benchmark(https://doi.org/10.1016/j.ejor.2023.02.034), 재계획 실행가능성 연구(https://proceedings.mlr.press/v242/stamouli24a.html)이다. 실제 TAKT 결과는 not found.

## 7. 설계 선택의 우선순위와 남은 불확실성

| 선택 | 지금 할 일 | 하지 않을 일 |
|---|---|---|
| E0 계측 | release revision × variant × physical identity × location × observed_at, 공통 disruption ID | 수량을 사후 분할한 것을 실제 JIS lot으로 간주 |
| E1 간단한 모델 | prefix-deficit 하한, 고정 공간·접근 구조, 작은 반례와 conservation test | 대여소 서비스 수준·철도 4주·창고 랙 10개를 JIS default로 복사 |
| E2 보수적 설계 | 여러 capacity/빈 슬롯/작업량 조합을 같은 장애 tape에서 비교 | 단일 평균 rank displacement만으로 용량 결정 |
| E3 위험 검증 | independent episode calibration, held-out pair, CVaR 및 OOS/line-minutes | 상관된 tick을 독립 표본으로 사용, 성능 향상 미리 가정 |
| E4 고급 제어 | 단순 arm의 한계를 확인한 뒤 stochastic rolling repair/ADP/MCTS를 고려 | 처음부터 불투명한 RL이나 사후 오라클로 실행 정책 대체 |

위 표는 본 보고서의 단계 제안이다. 기술의 전이 근거는 공유자전거 DRO(https://doi.org/10.1016/j.ijpe.2022.108509), 항만 ADP(https://doi.org/10.1016/j.ejor.2023.02.034), 항만 확률 모델(https://doi.org/10.1016/j.aei.2025.103112), 철도 rolling horizon(https://doi.org/10.1186/s12544-024-00643-3), conformal risk control(https://arxiv.org/abs/2208.02814), OCEL(https://www.ocel-standard.org/)이다.

### 알려진 조사·제안의 한계

- 실제 OEM의 동기화된 날짜별 조립 순서 및 공급사 revision log, 실제 랙 물리 제약, 재배열 작업시간, 각 board의 정량 위험 분포는 not found.
- 논문 중 일부는 공개 초록·출판사 검색 본문까지만 확인했다. 특히 항만 논문의 전체 실험 테이블/코드 라이선스, 데이터 파일 내부를 실행 검증하지 않았다. 숫자는 확인된 범위로 제한했다.
- JIS 관련 직접 사례는 기존 일반 보고서에 맡겼다. 본 보고서의 식 중 prefix 모델, 물리 접근 compact DES, multi-object schema, 팔 구성 및 판정 계약은 본 조사에서의 설계 제안이다. 문헌의 정리와 프로젝트 검증 결과를 혼동하지 않는다.
- 2021–2026년의 대표 사례를 선택한 서술적 조사이며 systematic review나 메타분석은 아니다. 2026년 논문으로부터 TAKT 성능 향상치를 추정하지 않았다.
- 실제 buffer capacity 결정은 비용·안전·허용 면적·정지 위험 허용치를 필요로 한다. 이 값은 명시적 지시가 없어 고정하지 않았고, micro-case의 숫자는 오로지 논리 검증용 인공 값이다.

## 8. 이 시각이 우리 경우에 바꾸는 것 → 근거

| 권고 / 기존 조사에 추가되는 변화 | 지지하는 원문 URL |
|---|---|
| 차량 변위의 단일 수치 대신 variant별 최대 누적 부족량과 동시 공간 peak를 하한으로 계산 | van der Laan et al. (2022), https://doi.org/10.1016/j.ijpe.2022.108509 |
| 빈 이동 공간·실제 접근성·작업시간·용기 footprint를 함께 모델링; 재고 공간과 접근 형태를 별개 레버로 검증 | Jin et al. (2022), https://doi.org/10.1016/j.tre.2022.102938 ; Boschma et al. (2023), https://doi.org/10.1016/j.ejor.2023.02.034 ; Han et al. (2026), https://www.zgglkx.com/EN/10.16381/j.cnki.issn1003-207x.2024.0255 |
| Freeze 이후 revision의 확률·군집 및 실제 수신 시점을 조건화; 약속된 행동을 보존하는 rolling repair | Ivina & Ma (2024), https://doi.org/10.1186/s12544-024-00643-3 ; Zhang et al. (2025), https://doi.org/10.1016/j.aei.2025.103112 ; Stamouli et al. (2024), https://proceedings.mlr.press/v242/stamouli24a.html |
| 평균 비용 외 disruption당 정지분 꼬리위험과 무결품 확률을 명시 | Rockafellar & Uryasev (2000), https://doi.org/10.21314/JOR.2000.038 ; Ikuma et al. (2025), https://doi.org/10.11221/jima.75.172 |
| 독립 episode의 held-out 위험 보정, 비단조 정책에는 단조 conformal 보장 적용 금지 | Angelopoulos et al. (2024), https://arxiv.org/abs/2208.02814 ; Gibbs & Candès (2024), https://jmlr.org/papers/v25/22-1218.html |
| 이벤트–객체–revision 계측을 표준 구조로 설계하고 공개 proxy와 자동차 실데이터 검증을 구별 | https://www.ocel-standard.org/ ; https://www.ocel-standard.org/event-logs/simulations/logistics/ ; https://github.com/boschma2702/ContainerStacking/ |
| 학습 기반 고급 정책보다 먼저 동일 공간/동일 인력의 OR·휴리스틱 비교, 실패 사례를 포함한 held-out OOS 및 line-minutes 채점 | Laurent et al. (2021), https://proceedings.mlr.press/v133/laurent21a.html ; Boschma et al. (2023), https://doi.org/10.1016/j.ejor.2023.02.034 |
