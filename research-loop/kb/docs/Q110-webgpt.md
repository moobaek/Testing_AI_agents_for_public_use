---
id: Q110-webgpt
question_id: Q110
domain: logistics
source: webgpt
title: 트럭 시간 · 단계별 재고의 쌍대가격(유량 LP)으로 배차 점수 만들기
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q110 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q110 연구 보고서 — 롤링 호라이즌 LP의 그림자가격을 이용한 트럭 시간 및 단계별 재고의 한계가치 산정

조사일: 2026-11-28  
대상: TAKT 자동차 인바운드 물류 이산사건 시뮬레이션  
연구 유형: 문헌 조사 + 수학적 모형 설계 + 반증 가능한 실험 계획. 실제 TAKT 엔진 실행 결과는 포함하지 않는다.

## 0. 요약 및 판정

**권고: 시공간 차량 흐름과 다단계 BOM(자재 명세서) 재고 흐름을 결합한 연속 LP를 짧은 계획창에서 반복 최적화하고, 그 쌍대값을 배차 후보의 기회비용 및 미래 재고 가치로 사용한다. 단, 상보 부품의 동시 부족에서는 쌍대가격만으로 후보를 버리지 않고, 묶음 운송 후보를 LP에서 강제하여 재최적화하는 방식으로 확인한다.**

이는 이미 검증된 세 연구 계열을 결합하는 설계 제안이다. 동적 차량 배분은 미래의 위치·시간별 차량 가치를 근사하는 접근을 사용해 왔고, 조립형 재고(assemble-to-order, ATO)는 부품의 공동 가용성을 재고 배분 LP로 다루며, 자동차 인바운드 최적화는 운송 패턴·재고·입고 처리 제약을 함께 모형화한 실제 사례가 있다. 그러나 이 세 가지를 결합한 본 보고서의 TAKT 정책이 우월하다는 직접 증거는 아직 없다.

- Powell & Topaloglu (2005), *Fleet management*, in *Applications of Stochastic Programming*, SIAM/MPS: https://people.orie.cornell.edu/huseyin/publications/fleet-management.pdf
- Reiman, Wan & Wang (2022), *Asymptotically Optimal Inventory Control for Assemble-to-Order Systems*, Stochastic Systems, 온라인 출판 2022-10-26: https://doi.org/10.1287/stsy.2022.0099
- Baller, Fontaine, Minner & Lai (2022), Transportation Research Part E, 163, 102734: https://doi.org/10.1016/j.tre.2022.102734

핵심 판정:

| 질문 | 답 | 증거 수준 |
|---|---|---|
| LP 쌍대값이 자원 1단위의 기회비용인가? | LP 목적함수의 해당 RHS에 대한 국소 민감도라는 의미에서 그렇다. | 확립: https://docs.gurobi.com/projects/optimizer/en/current/reference/attributes/constraintlinear.html |
| 모든 차량에 공통인 시간당 그림자가격 하나를 사용할 수 있는가? | 제한된 근사로만 가능하다. 위치·시점·차량 상태의 차이를 잃는다. | 동적 차량 모형 근거: https://doi.org/10.1287/trsc.20.2.117 |
| 상류 재고가 조립 정지 위험을 반영할 수 있는가? | BOM, 리드타임, 생산·운송 제약을 연동한 LP에서는 하류 비용이 재고 민감도에 반영된다. 실제 이산 배치에서는 검증이 필요하다. | 조건부: https://doi.org/10.1287/opre.2015.1372 |
| 부품별 가격 합이면 항상 묶음의 가치가 정확한가? | 아니다. 공동 부족·축퇴·정수 제약으로 국소 선형 근사가 실패할 수 있다. | 이론적 한계: https://doi.org/10.1287/mnsc.44.11.1577 ; https://support.gurobi.com/hc/en-us/articles/360034305272-How-do-I-retrieve-the-dual-Pi-values-for-a-MIP-problem |
| 공개된 보편적 €/truck-hour, €/part 그림자가격 범위가 있는가? | not found. 비용 단위와 실제 제약이 일치하는 공개 자동차 공장 데이터도 not found. | 본 조사 범위에서 미확인 |
| 우선 구현 순서 | 장부 교정 → 작은 LP → 쌍대값 계측 → 강제 후보 재최적화 → 동일 시드 짝 비교 → 필요할 때 가치함수 학습. | 설계 제안, 아래 실험으로 판정 |

### 0.1 조사 범위와 증거 표시

일반 웹 검색으로 dynamic fleet management, marginal vehicle value, policy gradient, multi-echelon inventory, assemble-to-order, bid-price controls, inventory routing, production routing, automotive inbound logistics 및 공개 데이터/솔버를 교차 조사했다. 저자 공개 원고(Cornell), 출판사 페이지(INFORMS), 대학 연구 기록(TUM), 연구 데이터 제공자 및 솔버 공식 문서를 열어 확인했다. 일부 Elsevier 본문은 403 또는 기관 구독 제한이 있어 초록과 기관 기록에서 확인되는 결과만 사용했다. Cornell 공개 PDF의 텍스트는 열람했으나 페이지 이미지 조회는 실패했으므로 수치 표는 추출 텍스트 기준이다. 모든 논문의 전체 원문·부록·실행 코드에 접근했다고 주장하지 않는다. 검색은 체계적 문헌고찰(PRISMA)이나 전수조사가 아니다.

이하 [확립]은 명시된 수학적 전제에서의 정리 또는 원저자 결과, [보고]는 해당 사례에서 보고된 실험 수치, [관행/방법]은 알려진 모형 또는 계산법, [제안]은 TAKT에서 검증해야 할 새 설계, [미확인]은 not found를 뜻한다. 사용자 제공 시스템 조건은 외부 출처가 아닌 과제의 가정이다. 공개 저장소에 쓰는 보고서이므로 별도 내부 측정값이나 공장 비공개 운영 데이터를 전재하지 않았다.

## 1. (a) 운영 정의: 무엇에 가격을 붙이는가?

### 1.1 의사결정 및 정보 경계

[과제 조건] 공급사·부품 생산공장·조립공장·허브로 구성되는 네트워크. 한 틱은 30초, 실험창은 약 8.6일. 정지 비용은 수요가 있고 재료 부족으로 배치를 시작할 수 없는 틱마다 청구된다. 지각 비용은 작지 종료 시 지각 틱 × 작지 수량 × 단가로 청구된다. 운송 장부에는 임금·연료·감가상각 등이, 재고 장부에는 보유비가 들어간다. 정시율은 실험창 안에 납기가 있는 작지 중 납기 이내 종료한 작지의 비율이다.

[제안] 의사결정 시점 t에서 정책이 열람하는 정보 집합을 F_t라 한다. 반드시 그 시점에 운영자가 알 수 있는 정보만 포함한다. 다음 이벤트에서 새로 생성될 난수, 시뮬레이터의 미래 정답, 미공개 고장 시간 등은 금지한다. 이 정보 제한의 관련 연구는 Bertazzi, Chagas, Coelho, Laganà & Vocaturo (2025), Transportation Research Part C, 170, 104892, 실시간 수요가 점진적으로 공개될 때 반복적으로 정수 최적화하는 온라인 IRP이다: https://doi.org/10.1016/j.trc.2024.104892

| F_t의 필드 | 단위 / 정의 | 가격 산정 역할 |
|---|---|---|
| I_{ik}(t) | 노드 i의 품목 k 가용 실물 수량 [개] | 현재 재고의 한계가치 |
| X^{pipe}_{ik}(t,a) | 도착 예정 시각 a별 확정 운송 중 수량 [개] | 이미 출발한 화물의 중복 발주 금지 |
| 차량 v의 위치, 운송 중 상태, 현재 화물 | 노드, ETA, 적재 수량 | 지금 가능한 배차 및 이후 차량 위치 |
| 운전자/차량 이용 가능 시각, 잔여 운전·근무 예산 | 틱 또는 시간 | 법규와 가용량 제약 |
| 작지 o: 릴리스, 납기 d_o, 원수량 q_o, 잔량, 진행 상태 | 틱, 개 | 수요·지각 계수·생산 순서 |
| 생산 recipe/BOM, 배치 크기, 공정시간, 설비 상태 | 개/배치, 틱/배치 | 상보성 및 상류→하류 가치 전파 |
| 도크 예약, 대기열, 입출고 속도 | 틱, 차량/시간 또는 도크시간 | 차량 가용시간 및 혼잡 |
| 거리, 주행시간 예측, 수요 예측 및 그 발표 시각 | km, 틱, 개 | 미래 계획창 입력 |
| 비용 장부의 실제 단가 | CU(시뮬레이션 비용단위) | 목적함수 |
| 운송 후보 집합 A_t, 실행 가능성 검증 결과 | 후보 ID, 출발·도착·경유·상하차 계획 | 첫 행동 선택 |

각 행은 TAKT에 대한 데이터 계약 제안이며 해당 실제 스키마를 확인했다는 의미는 아니다. 선행 동적 차량 연구에서 시공간 흐름과 빈 차 이동을 고려하는 근거: Powell (1986), Transportation Science 20(2), 117–129, https://doi.org/10.1287/trsc.20.2.117. 입고 처리량, 저장공간, 적재율 제약을 함께 사용하는 근거: Baller et al. (2022), https://doi.org/10.1016/j.tre.2022.102734.

### 1.2 서로 다른 세 종류의 가격

[제안/정의] 최적화 문제의 최소 비용을 V_t(s_t)라 하자. 위치·시점·품목이 없는 전역 단일 가격 대신 아래 가격을 분리한다.

| 기호 | 정의 | 단위 | 해석 |
|---|---|---|---|
| \lambda_{g\tau} | 차량 그룹 g, 미래 구간 \tau의 별도 가용 차량시간 상한 B_{g\tau}에 대한 -\partial V/\partial B_{g\tau} | CU/truck-hour | 해당 제약을 1 차량시간 완화하는 국소 비용 절감 |
| \pi^V_n | 시공간 차량 상태 노드 n의 가용 차량 공급 b_n에 대한 -\partial V/\partial b_n | CU/vehicle | 특정 위치·시각·상태에 차량 한 대가 더 있는 가치 |
| \pi^I_{ik\tau} | 노드 i, 품목 k, 시각 \tau의 외생 가용 재고를 1개 더 투입했을 때 -\partial V/\partial b^I_{ik\tau} | CU/part | 그 단계에서 한 개의 추가 공급이 가져오는 비용 절감 |
| \mu_{i\tau} | 도크 처리 가능 시간을 1 도크시간 늘리는 가치 | CU/dock-hour | 차량 부족과 입고 병목을 분리 |
| \sigma_{i\tau} | 저장 가능 부피의 상한을 완화하는 가치 | CU/m³ | 재고 보유 가격과 저장공간 부족 가격의 차이 |

LP RHS 민감도의 정의와 부호 근거: https://docs.scipy.org/doc/scipy/reference/optimize.linprog-highs.html ; https://docs.gurobi.com/projects/optimizer/en/current/reference/attributes/constraintlinear.html

**주의:** \pi^V는 트럭 한 대가 향후 여러 번 일할 수 있는 자원의 가치이고, \lambda는 명시적인 시간 예산의 가치이다. 둘은 차원이 다르다. 예를 들어 트럭 1대 증차의 가치를 단순히 24시간으로 나눈 값은 그 시간 전체를 자유롭게 배정할 수 있다는 가정을 요구하므로 보편적 시간당 단가가 아니다. 또한 차량 시간의 그림자가격은 지급 임금·연료비·감가상각 등 회계상 직접비가 아니라 추가적인 기회비용이다. 동일 제약을 두 번 가격화하거나 실제 장부에 그림자가격을 더하지 않는다. 근거는 Powell & Topaloglu (2005) 시공간 자원 가치 모형 및 LP 정의에서의 추론: https://people.orie.cornell.edu/huseyin/publications/fleet-management.pdf

부품 가격 역시 구매가격과 다르다. 한 개를 해당 위치에서 추가할 때의 목적함수 변화이며, 추가 물량을 반드시 받게 하는 등식에서는 재고 보유비·저장제약 때문에 음수가 될 수 있다. 자유롭게 거절할 수 있는 추가 공급 상한으로 모형화하면 기존 해가 여전히 가능하므로 최소 비용은 증가하지 않는다. 이 구별은 제약의 방향과 feasible set 포함관계에서 직접 유도된다(공식 LP 부호 정의: https://docs.gurobi.com/projects/optimizer/en/current/reference/attributes/constraintlinear.html).

### 1.3 단위 변환

[과제 조건에서 계산] 1 tick = 30 s = 1/120 h. 따라서 시간 예산을 틱으로 기록할 경우

$$
B^{h}=B^{tick}/120,\qquad
\lambda^{tick}=\lambda^{h}/120.
$$

CU/truck-tick로 표시된 가격을 CU/truck-hour로 바꾸려면 120을 곱한다. 이는 동일한 자원과 목적함수의 단위 변환일 뿐, 가용 차량 한 대의 가치에서 자동으로 산출되는 값은 아니다.

## 2. (b) 선행 방법과 수학적 토대

### 2.1 LP 쌍대성 및 reduced cost

[확립] 연속 LP의 정준형을

$$
V(b)=\min_{x\ge0} c^\top x \quad\text{s.t.}\quad Ax\ge b
$$

로 두면 쌍대는

$$
\max_{y\ge0} b^\top y\quad\text{s.t.}\quad A^\top y\le c.
$$

x는 의사결정량, c는 의사결정 단위당 비용, A는 자원 또는 수지 계수, b는 RHS, y는 제약별 쌍대변수다. 유한 최적해와 강한 쌍대성이 성립하는 조건에서 최적 목적값은 같다. 부호는 최소화/최대화 및 제약 방향에 따라 바뀐다. 출처: Gurobi Optimizer Reference Manual, Pi: https://docs.gurobi.com/projects/optimizer/en/current/reference/attributes/constraintlinear.html

차량시간 상한이 있는 실제 형태를 따로 쓰면

$$
V(B)=\min_{x\in X} c^\top x,\qquad Gx\le B.
$$

해당 제약의 라그랑지 승수 \lambda\ge0를 쓰면

$$
L(x,\lambda)=c^\top x+\lambda^\top(Gx-B),\quad
\max_{\lambda\ge0}\inf_{x\in X}L(x,\lambda).
$$

해당 국소 구간에서

$$
V(B+\Delta B)-V(B)\simeq-\lambda^\top\Delta B.
$$

상보성 조건은 \lambda_j(B_j-(Gx)_j)=0이다. 양의 여유가 있는 제약의 최적 승수는 0이나, 제약이 꽉 찼다고 반드시 양의 가격인 것은 아니다. 퇴화·기저 전환으로 한계값이 비유일할 수 있다. RHS 민감도는 동일 모형에서 다른 조건을 고정했을 때의 값이다. 근거 및 부호: https://docs.scipy.org/doc/scipy/reference/optimize.linprog-highs.html ; https://docs.gurobi.com/projects/optimizer/en/current/reference/attributes/constraintlinear.html

일반 혼합 방향의 행 제약을 포함할 때 솔버가 반환한 RHS 미분값을 y라 하면, 하한이 0인 변수 j의 reduced cost는 (상한 및 별도 bound dual은 필요시 포함)

$$
r_j=c_j-A_{:j}^{\top}y.
$$

정준형, 부호, bound의 위치를 확인하지 않고 솔버의 raw dual을 그대로 양수 가격으로 사용해서는 안 된다.

[한계] 혼합정수계획(MILP)의 이산적 차량·투어·배치 수에 대해 연속 LP와 같은 의미의 일반 쌍대 미분값은 정의되지 않는다. MILP에서 정수변수를 최적값으로 고정한 LP의 쌍대값도 정수결정이 변하는 상황의 민감도가 아니다. Gurobi의 공식 설명: https://support.gurobi.com/hc/en-us/articles/360034305272-How-do-I-retrieve-the-dual-Pi-values-for-a-MIP-problem

### 2.2 방법 1: 시공간 차량 배분 및 근사 동적계획(ADP)

[확립/방법] Powell (1986)은 확률적 차량 배분을 시공간 네트워크 흐름으로 표현한다. 차량의 출발 위치, 도착 위치, 이후 사용 가능 시각이 자원의 미래 분포를 결정한다. 현재 운송 이익에 미래 차량 가치를 더해 오늘의 배차를 결정하는 구조다.

- Warren B. Powell (1986), *A Stochastic Model of the Dynamic Vehicle Allocation Problem*, Transportation Science 20(2), 117–129. https://doi.org/10.1287/trsc.20.2.117
- Powell & Topaloglu (2005), *Fleet management*, in Wallace & Ziemba (eds.), *Applications of Stochastic Programming*, SIAM/MPS. 저자 원고 https://people.orie.cornell.edu/huseyin/publications/fleet-management.pdf

[본 보고서의 표기] 상태 s_t, 행동 a_t, 비용 C_t, 다음 상태 S_{t+1}, 조건부 기댓값을 이용한 비용 최소 Bellman 식:

$$
V_t(s)=\min_{a\in A(s)}
 \{C_t(s,a)+E[V_{t+1}(S_{t+1})\mid s,a]\}.
$$

미래 가치를 연속 근사한 경우 예를 들어 post-decision state s^+의 차량 수 R_i를 이용해

$$
\widehat V_t(s^+)=\sum_i f_{it}(R_i)+\widehat V^I_t(I,\text{pipeline},\text{BOM context})
$$

로 쓸 수 있다. 비용 최소화 부호를 사용한 차량 한 대 추가 가치는 f_{it}(R)-f_{it}(R+1)이다. 기댓값의 미래 비용을 여러 표본에서 학습하고, 저자 원고에 나타난 쌍대 기울기 평활화와 유사하게

$$
\widehat g^{(m)}=(1-\alpha_m)\widehat g^{(m-1)}+\alpha_m g^{(m)},\quad 0<\alpha_m\le1
$$

로 갱신할 수 있다. 위 식의 첫 번째 항만으로 상보 부품의 상호작용이 표현되는 것은 아니므로, 재고 항을 독립 SKU 선형 합으로 제한할 경우 검증이 필요하다.

[보고/조건부] Godfrey & Powell (2002), Transportation Science 36(1), 21–39, 단일 기간 이동시간의 ADP를 확률적 차량 문제에서 결정론적 롤링 호라이즌과 비교해 더 좋은 결과를 보고했다. 후속 논문은 기존 방법을 다기간 이동에 그대로 적용하면 성능이 나쁘다고 보고하고 수정 방법을 제시한다. 따라서 빈 복귀 및 다기간 이동이 있는 TAKT에는 단일기간 가정이 적절하지 않다.

- Gregory A. Godfrey & Warren B. Powell (2002), *An Adaptive Dynamic Programming Algorithm for Dynamic Fleet Management, I: Single Period Travel Times*. https://doi.org/10.1287/trsc.36.1.21.570
- 같은 저자 (2002), *II: Multiperiod Travel Times*, Transportation Science 36(1), 40–54. https://doi.org/10.1287/trsc.36.1.40.572

[보고] Topaloglu & Powell (2007), Operations Research 55(2), 319–331, 주어진 배차 정책의 차량·화물 가용량 변화에 대한 경로별 민감도를 직접 반복 재시뮬레이션보다 효율적으로 계산하는 방법을 제시했다. 이 논문에서의 policy gradient는 단순 LP raw dual과 같은 것이 아니다. 본 보고서의 §5는 그 직접 재실행 대조 방식을 차용한다. DOI: https://doi.org/10.1287/opre.1060.0347 ; 저자 원고(§4 및 Table 2): https://people.orie.cornell.edu/huseyin/publications/gradient.pdf

### 2.3 방법 2: bid price 및 라그랑지 분해

[관행/방법] 네트워크 수익관리에서 여러 자원을 함께 소비하는 요청의 수익이 자원별 bid price 합보다 클 때 승인하는 정책을 연구한다. Talluri & van Ryzin (1998)은 일반적으로 이 정책이 최적이 아님을 보였으며, 적절한 가격을 쓰고 수요와 용량을 함께 키우는 특정 점근 조건에서 최적성을 보였다.

Kalyan Talluri & Garrett van Ryzin (1998), *An Analysis of Bid-Price Controls for Network Revenue Management*, Management Science 44(11), 1577–1593. https://doi.org/10.1287/mnsc.44.11.1577 ; 저자 소속 대학 연구 기록: https://business.columbia.edu/faculty/research/analysis-bid-price-controls-network-revenue-management

[응용식] 운송 후보 a의 회피 가능 기대 손실 R_a [CU], 증가 직접비 c_a [CU], 자원별 추가 사용량 g_{ja} [해당 자원 단위]에 대해

$$
R_a-c_a-\sum_j\lambda_j g_{ja}>0
$$

이면 긍정적 후보로 취급할 수 있다. 그러나 차량이 재사용되고 운송이 출발지의 부품을 줄이며 도착지의 부품을 늘리는 TAKT에서는 단순 소비재 승인식 대신 §3의 상태 이동을 포함해야 한다. 이는 수익관리 문헌에서 TAKT로의 설계적 확장이지 동일 정리의 직접 적용이 아니다.

[방법] 네트워크를 풀기 어려울 때 공용 차량시간 제약에 승수를 부여하고, 공장별 생산·재고 subproblem과 차량 배차 subproblem으로 분리할 수 있다. 최소화 문제의 라그랑지 dual은 하한을 준다. 제안 갱신식:

$$
\lambda^{(m+1)}=[\lambda^{(m)}+\eta_m(Gx^{(m)}-B)]_+.
$$

\eta_m은 반복 단계 크기이며 초과 사용에 따라 가격을 올리는 형태다. 분해 해가 원래 문제의 실행 가능해라는 보장은 없으므로 마지막에 전역 자원제약을 만족시키는 복원 과정이 필요하다. 근접 연구: Sumit Kunnumkal & Huseyin Topaloglu (2008), *A Duality-Based Relaxation and Decomposition Approach for Inventory Distribution Systems*, Naval Research Logistics 55, 612–631, 저자 공개 원문 https://people.orie.cornell.edu/huseyin/publications/clark_scarf_published.pdf. 단, 그 논문의 창고–소매 네트워크와 TAKT의 조립 네트워크는 서로 다르다.

### 2.4 방법 3: 단계별 재고와 상보적 조립(ATO)

[확립/조건부] Clark & Scarf (1960)은 직렬 다단계 재고 문제의 토대를 제공한다. Rosling (1989)은 특정 장기 균형 조건을 만족하는 조립 시스템을 직렬 모형으로 재구성했다. Axsäter & Rosling (1993)은 직렬/조립 시스템에서 설치 재고와 echelon stock 정책을 비교했다. 이 결과들은 각각 특정 재고 구조·비용·균형 가정 아래의 결과이며, 이동 차량과 도크가 제한된 혼합 네트워크에서 동일 정책의 최적성을 보장하지 않는다.

- Andrew J. Clark & Herbert Scarf (1960), *Optimal Policies for a Multi-Echelon Inventory Problem*, Management Science 6(4), 475–490. https://doi.org/10.1287/mnsc.6.4.475
- Kaj Rosling (1989), *Optimal Inventory Policies for Assembly Systems Under Random Demands*, Operations Research 37(4), 565–579. https://doi.org/10.1287/opre.37.4.565
- Sven Axsäter & Kaj Rosling (1993), *Installation vs. Echelon Stock Policies for Multilevel Inventory Control*, Management Science 39(10), 1274–1280. https://doi.org/10.1287/mnsc.39.10.1274

[정의/제안] 설치 재고는 해당 노드의 실물 재고다. 직렬의 동일 품목 네트워크에서는 하류에 있는 재고도 함께 고려한 echelon 단위의 상태를 쓸 수 있다. TAKT처럼 SKU가 공정에서 변환되고 여러 하류 제품에서 공용으로 쓰이는 경우 각 단계의 실물 재고·공정 중 재고·운송 중 물량을 분리하고 BOM으로 연결한다. 물량 단위가 다른 완제품과 원재료를 그냥 합산하지 않는다. ATO 연구의 BOM·배분 구조 근거: https://doi.org/10.1287/stsy.2022.0099

[확립/조건부] ATO의 기본적인 조립 배분 LP를 본 보고서 표기로 나타내면

$$
\max_{z\ge0}\ \sum_p w_p z_p
\quad\text{s.t.}\quad
\sum_p a_{kp}z_p\le I_k,\quad z_p\le D_p.
$$

z_p는 생산/배분 제품 수량 [개], a_{kp}는 제품 p 한 개에 필요한 부품 k 수량 [개/제품], I_k는 가용 부품 수량, D_p는 충족할 제품 수요, w_p는 제품 단위당 회피할 결품 손실 [CU/제품]. 쌍대 \theta_k,\gamma_p\ge0는

$$
\min_{\theta,\gamma\ge0} \sum_k I_k\theta_k+\sum_p D_p\gamma_p,
\quad \sum_k a_{kp}\theta_k+\gamma_p\ge w_p.
$$

따라서 \theta_k는 부품별 부족 비용 회피에 대한 국소 가치이며, 부품을 실제로 모두 투입할 수 있어야 z_p가 양수가 된다. 이 식은 ATO의 일반적인 recourse allocation 구조를 단순화한 것으로 TAKT의 시간·운송·생산능력은 추가해야 한다.

- Mustafa K. Doğru, Martin I. Reiman & Qiong Wang (2010), *A Stochastic Programming Based Inventory Policy for Assemble-to-Order Systems with Application to the W Model*, Operations Research 58(4), 849–864. 세 부품·두 제품에서 공통 부품과 제품별 전용 부품을 다룬다. https://doi.org/10.1287/opre.1090.0772 ; 저자 선행 원고 https://ssrn.com/abstract=1332685
- Martin I. Reiman & Qiong Wang (2015), *Asymptotically Optimal Inventory Control for Assemble-to-Order Systems with Identical Lead Times*, Operations Research 63(3), 716–732. 동일 리드타임·일반 BOM 조건에서 2단계 확률계획 및 recourse LP를 사용. https://doi.org/10.1287/opre.2015.1372
- Reiman, Wan & Wang (2022), Stochastic Systems, 일반 BOM 및 서로 다른 결정론적 리드타임에 대해 다단계 확률계획으로 확장. 조립시간 무시, 부품 공급 능력 비제약, 장기 평균 비용 및 점근 스케일 등 전제가 있다. https://doi.org/10.1287/stsy.2022.0099

[직접 유도한 반례 — 핵심] 제품 1개를 생산하는 데 A와 B가 각각 한 개씩 필요하고, 미생산 손실이 100 CU라고 가정한다(설명을 위한 인공 수치, 산업 추정치 아님). 차량·시간은 충분하고 수요는 한 개다.

$$
V(I_A,I_B)=100\{1-\min(1,I_A,I_B)\}.
$$

| 초기 재고 | 행동 | 비용 절감 |
|---|---|---:|
| A=0, B=0 | A 한 개만 추가 | 0 CU |
| A=0, B=0 | B 한 개만 추가 | 0 CU |
| A=0, B=0 | A와 B를 동시에 한 개씩 추가 | 100 CU |
| A=0, B=1 | A 한 개 추가 | 100 CU |
| A=1, B=0 | B 한 개 추가 | 100 CU |

공동 부족점에서는 최적 쌍대가격이 유일하지 않다. 생산량 최대 문제에서 \theta_A+\theta_B=100인 여러 가격 배분이 가능하다. 따라서 어떤 솔버가 한 부품에 100, 다른 부품에 0을 반환해도 두 부품의 각 단독 추가 효과가 각각 100과 0이라는 뜻은 아니다. 반대로 각 부품에 대한 단독 유한차분은 둘 다 0이어도 묶음 효과는 100이다. 상보성이 있는 경우 부품별 scalar score를 독립적으로 평가하는 정책이 잘못된 결정을 할 수 있음을 보이는 산술적 반례다. LP 일반 이론 근거: https://docs.gurobi.com/projects/optimizer/en/current/reference/attributes/constraintlinear.html ; BOM 근거: https://doi.org/10.1287/opre.2015.1372

## 3. TAKT용 제안: 시공간 차량 흐름 + 다품목·다단계 생산 LP

이 절의 식은 문헌에서 그대로 복사한 완성 모형이 아니라 TAKT 적용을 위해 구성한 연구 가설이다. 시공간 흐름은 Powell (1986), 조립 배분은 Reiman & Wang (2015), 자동차 제약은 Baller et al. (2022), 생산–재고–운송의 다단계 연결은 Schenekemberg et al. (2021)에서 구조적 근거를 가져왔다.

- https://doi.org/10.1287/trsc.20.2.117
- https://doi.org/10.1287/opre.2015.1372
- https://doi.org/10.1016/j.tre.2022.102734
- Cleder M. Schenekemberg, Cassius T. Scarpin, José E. Pécora Jr., Thiago A. Guimarães & Leandro C. Coelho (2021), *The Two-Echelon Production-Routing Problem*, European Journal of Operational Research 288(2), 436–449. https://doi.org/10.1016/j.ejor.2020.05.054

### 3.1 시간과 공간, 변수

현재 실제 틱 t, 계획 구간 길이 \delta [tick/bucket], 계획창 H [bucket], 실제 종료 틱 T. 절대 틱 t+\delta\tau, \tau=0,\ldots,H를 사용한다. 실제 종료가 계획창보다 먼저면 구간을 T에서 절단한다. 내부 이산사건 엔진의 시간 단위는 변경하지 않는다. LP의 집계 격자에서 도착을 앞당기지 않도록 하며, 확정 물량의 정확한 ETA와 실행 가능성은 엔진에서 보존한다.

| 기호 | 정의 및 단위 |
|---|---|
| i,j \in N | 공급사, 상류 부품공장, 조립공장, 허브 노드 |
| k \in K | 실제 구분되는 품목, 단위 개 |
| r \in R_i | 노드 i에서 가능한 생산 recipe |
| A_{ikr}, O_{ikr} | recipe r의 부품 소비량 및 제품 산출량 [개/배치] |
| P_{ir\tau} | \tau에 시작하는 생산량 [배치, LP에서 연속] |
| L_{ir} | 생산시간을 계획 구간으로 올림한 lead time [bucket] |
| I_{ik\tau} | \tau 말 가용 재고 [개] |
| X_{ijka\tau} | 후보 운송 a의 시각 \tau 출발 화물 [개] |
| z_a | 차량 운송/대기/재배치 후보 a의 채택량 [대, LP에서 연속] |
| \ell_{ij a} | 해당 화물 구간의 운송·상하차 완료시간 [bucket] |
| Q_{a,m} | 후보 a의 구간별 적재 용량 [kg, m³ 등 차원별] |
| W_{g\tau a} | 후보 a가 차량 그룹 g의 구간 \tau에서 점유하는 시간 [truck-hour/대] |
| B_{g\tau} | 별도로 정의된 차량시간 자원 예산 [truck-hour] |
| b^I_{ik\tau} | 확인된 외생 투입·기존 운송 중 도착 [개] |
| h_{ik} | 재고 보유 비용 [CU/개/tick] |
| p_i | 재료 부족 정지 비용 [CU/tick] |
| \rho_o | 작지 o의 지각 단가 [CU/개/tick] |

모든 입력은 그 단위를 메타데이터에 저장한다. 시간 집계 시 \delta를 비용식에 넣는 곳과 이미 시간 단위로 표현된 곳을 구분한다.

### 3.2 차량 시간과 시공간 상태 보존

차량 노드 n=(위치, 사용 가능 절대 시각, 차량/운전자 상태 클래스)로 두고, 실행 가능한 운송·빈차 이동·대기·휴식 arc 또는 tour column a를 그 노드 사이에 연결한다. n에서 시작하는 후보 집합 out(n), 끝나는 집합 in(n), 외생 차량 공급 b^V_n에 대해

$$
\sum_{a\in out(n)}z_a-\sum_{a\in in(n)}z_a=b^V_n.
$$

초기 가용 차량과 이미 운행 중인 차량이 다시 이용 가능해지는 시점만 양의 공급으로 넣고, 최종 시각의 흐름을 sink로 연결한다. 도착·상하차·휴식이 완료된 후에 다음 후보를 시작할 수 있어야 한다. 집계 상태가 법적 가용성을 서로 바꿔 쓰게 하면 오류가 발생하므로 실행 단계는 차량 ID별로 검사한다.

적재량은 투어의 각 실제 주행 구간 m에서

$$
\sum_k w_k L_{akm}\le Q^{mass}_{a,m}z_a,\qquad
\sum_k v_k L_{akm}\le Q^{vol}_{a,m}z_a
$$

로 둔다. L_{akm}은 후보 a가 구간 m에서 운반 중인 품목 k 수량 [개], w_k [kg/개], v_k [m³/개]. L은 픽업 및 배송에 의해 변하며 음수가 될 수 없다. 밀크런이면 최초 출발 시의 총량만 검사하지 말고 각 구간을 검사한다.

별도의 시간 제약이 있는 경우에만

$$
\sum_a W_{g\tau a}z_a\le B_{g\tau}.
$$

예를 들어 별도 계약 차량시간, 운전자 노동시간 예산 또는 집계된 추가 서비스 가용량. 차량 보존이 동일한 시간 점유 제약을 이미 완전히 표현한다면 중복 행을 추가하지 않는다. 중복 행은 가격 귀속을 임의로 분산시킬 수 있다. 주행시간과 도크 대기시간은 차량을 점유할 수 있으나 운전자 법정 운전시간과 동일하지 않다. EU의 일반 운전 규칙은 Regulation (EC) No 561/2006, Articles 6–8의 적용 범위와 예외를 따로 확인한다: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ . 이 연구는 법규 구현 자체를 변경하지 않는다.

시공간 재사용 차량 근거: https://doi.org/10.1287/trsc.20.2.117 ; 자동차 적재·입고 제약 근거: https://doi.org/10.1016/j.tre.2022.102734

### 3.3 다단계 재고·생산 수지

각 품목과 노드에서의 재고 수지는 다음과 같이 구성한다. 합의 범위는 해당 노드에서 들어오거나 나가는 운송 후보, 해당 노드의 recipe이다. 음수 시간 인덱스의 생산/운송은 기존 pipeline 데이터에 별도 포함한다.

$$
\begin{aligned}
I_{ik\tau}={}&I_{ik,\tau-1}+b^I_{ik\tau}
+\sum_{j,a}X_{jika,\tau-\ell_{ji a}}
-\sum_{j,a}X_{ijka\tau}\\
&+\sum_{r\in R_i} O_{ikr}P_{ir,\tau-L_{ir}}
-\sum_{r\in R_i} A_{ikr}P_{ir\tau}.
\end{aligned}
$$

$$
I_{ik\tau}\ge0,\qquad
\sum_k v_k I_{ik\tau}\le S_{i\tau}.
$$

S_{i\tau}는 저장공간 [m³]. 초기 I_{ik,-1}은 관측값으로 고정한다. 도착한 부품은 현장 이벤트 순서에 맞춰 사용 가능 시점에만 소비한다. 구간 내 도착 전 소비나 동일 구간에서의 비현실적 생산 연쇄를 피하려면 시작/종료 재고를 별도 두거나 정확한 이벤트 경계에 맞춰 분할한다.

생산라인의 시간 점유는 예를 들어

$$
\sum_{r\in R_i}\sum_{\nu:\,\nu\le\tau<\nu+L_{ir}}
\beta_{ir}P_{ir\nu}\le M_{i\tau}
$$

로 둔다. \beta_{ir}는 배치당 동시 점유 설비수, M_{i\tau}는 가용 설비수다. 실제 배치 크기, recipe, 장비 점유가 이산이므로 LP는 분수 생산을 허용하는 완화 모델이다. 확정된 진행 중 배치 점유시간은 미리 차감한다.

조립에는 A와 B를 동시에 소비해야 한다는 BOM을 별도 행으로 둔다. 원자재 X를 넣으면 상류 공장 생산 lead time 이후 부품 A가 산출되고, A는 운송 lead time을 지나 조립 재고가 된다. 위 수지와 목적함수가 결합되면 조립의 한계 비용이 상류 X의 민감도에 영향을 준다. 이를 상류의 즉시 생산가치 또는 모든 경로의 독립 가치 합으로 잘못 계산하지 않는다.

BOM·재고 배분 근거: https://doi.org/10.1287/opre.2015.1372 ; 생산–라우팅 결합: https://doi.org/10.1016/j.ejor.2020.05.054

### 3.4 정지·지각 장부와 LP 목적함수

실제 평가 장부의 정지 비용은 과제 정의에 따라 다음과 같이 기록한다.

$$
C_{stop}=\sum_{t=0}^{T-1}\sum_i p_i\,
1\{\text{수요 존재, 해당 배치 시작이 가능해야 하나 자재 부족으로 불가}\}.
$$

설비가 정상 생산 중·정기 휴식 중인 시간까지 잘못 포함하지 않도록 엔진의 기존 정지 판정과 대조한다.

[제안] LP에서는 수요가 있고 설비가 생산에 투입 가능한 것으로 예측된 슬롯의 수 E_{i\tau}와 실제 계획 생산량 P로 정지 손실을 근사할 수 있다. 단일 배치/슬롯 기준으로

$$
u_{i\tau}\ge E_{i\tau}-\sum_r P_{ir\tau},\qquad u_{i\tau}\ge0.
$$

u의 단위는 미사용 가능 시작 슬롯 [배치], E는 기준 스케줄에서 산정한 가능한 시작 기회 [배치]. \omega_{i\tau} [tick/미사용 슬롯]를 곱해 정지 틱을 근사한다. 이 항은 실제 정지 지시함수가 아니다. 특히 대기 중인 작지가 모두 끝났거나 설비 고장·혼잡·계획 재배치가 있는 경우 E의 예측이 틀릴 수 있다. \omega는 시뮬레이션 trace에서 검증해야 하며 공개 공통 범위는 not found. 우선 작은 상태에서는 틱 단위 reference 계산과 오차를 대조한다. 대안으로 0~1의 재료 공급으로 커버된 수요·설비 활성 시간 비율을 구간별로 사용하되 정의를 고정한다.

**종료된 작지만 지각 비용을 청구하는 현 장부의 위험.** 납기 d_o, 완료 틱 c_o, 원수량 q_o, 단가 \rho_o로 정의하면 기존 장부는

$$
C_{late}^{close}(T)=\sum_{o:c_o\le T}\rho_o q_o[c_o-d_o]_+.
$$

완료되지 않은 작지는 c_o=\infty로 표기한다. 그 작지에 대한 청구액은 0이다. 따라서 같은 작지가 실제로 늦어졌는데도 미종료로 남는 정책이 유리할 수 있다. 이는 외부 실증 주장이라기보다 과제의 장부식에서 바로 도출되는 결과다.

장부를 비교할 때 최소한 다음 누적 발생 비용을 별도로 계산한다. 실험 시작 이전부터 지각한 작지는 이미 경과한 비용을 빼거나 공통 상수로 처리한다.

$$
C_{late}^{acc}(T)=\sum_{o:r_o\le T}\rho_o q_o[\min(c_o,T)-d_o]_+.
$$

동일 종료점에 있는 열린 작지의 누적 비용은 정확히 \rho_o q_o[T-d_o]_+이다. c_o\le T이면 원래의 종료 청구액과 같다. 이 식은 원 장부가 작지 전체 수량을 완료 시점까지 비용화한다는 조건에서 일치하며 부분 납품 기준 장부와는 다르다. 열린 작지의 미래 지각은 별도의 잔여 비용/후속 관측으로 취급한다. 무한 미래 비용을 이미 확정한 값으로 부르지 않는다.

LP 내부에서 작지를 분수 완료로 완화하는 경우 Q_{o\tau} [개]를 작지의 미완료 잔량으로 두고 완료량 f_{o\tau} [개]에 따라

$$
Q_{o\tau}=Q_{o,\tau-1}+D_{o\tau}-f_{o\tau},\quad
Q_{o\tau}\ge0.
$$

D는 새로 공개된 작지 수량, f는 해당 작지에 실제로 연결 가능한 완료 수량이며, 생산 완료량과 연결한다. 납기 이후 각 구간의 비용은 \rho_o Q_{o\tau} times 납기 이후 구간 틱 수로 근사한다. 원 장부는 전체 작지 완료 여부를 기준으로 하므로 부분 완료 허용 LP 비용은 대체 지표일 뿐이다. 필요하면 작지 종료 상태의 0–1 변수로 작은 MILP를 만들어 오차를 계측한다.

[제안] 전체 LP 최소화 목표:

$$
\begin{aligned}
J_H={}&\sum_a c_a z_a+
\sum_{ik\tau}h_{ik}\delta_\tau I_{ik\tau}\\
&+\sum_{i\tau}p_i\omega_{i\tau}u_{i\tau}
+\sum_{o\tau}\rho_o\delta^{late}_{o\tau}Q_{o\tau}\\
&+\Phi_H(s_H).
\end{aligned}
$$

c_a [CU/대]는 후보의 직접 증가비. 이미 발생한 sunk cost, 정책 간 동일한 고정 임금은 비교 차이에서 상수로 제거할 수 있지만 원 평가 장부에는 남긴다. \delta_\tau는 해당 구간의 실제 틱 수, \delta^{late}_{o\tau}는 해당 구간 중 납기 이후 틱 수, \Phi_H는 계획창 밖의 잔여 상태 비용 [CU]. 재고 수준의 구간 내 변화가 클 때는 구간 시작/말 평균이 아니라 이벤트에 맞춘 적분 또는 더 작은 격자로 확인한다.

정지 및 지각을 합산하는 것은 과제에서 정한 평가 목적의 반영이다. 실제 경제 손실 중복 여부에 대한 독립적인 공장 회계 검증: not found. 운송·재고 통합 최적화의 근거: https://doi.org/10.1111/itor.12076 ; ATO 보유·backlog 비용 구조: https://doi.org/10.1287/stsy.2022.0099

### 3.5 롤링 호라이즌과 말단 효과

[확립/보고] 유한 계획창은 차량 배분에서 말단 왜곡을 발생시킬 수 있다. Hughes & Powell (1988)은 이러한 왜곡을 줄여 초기 단계 결정을 개선하는 방법을 제안했다.

Richard E. Hughes & Warren B. Powell (1988), *Mitigating End Effects in the Dynamic Vehicle Allocation Model*, Management Science 34(7), 859–879. https://doi.org/10.1287/mnsc.34.7.859

[제안] 계획창 안에서 미래 시각의 차량 가치를 0으로 고정하면 마지막에 차량을 잘못된 위치에 남겨도 손해가 보이지 않을 수 있다. 마지막에 도착하지 못한 부품 또는 준비되지 않은 상류 물량도 가치가 0으로 왜곡될 수 있다. 초기에는 아래 대안을 별도 실험팔로 비교한다.

- H를 상류 생산 + 이동 + 조립의 유의미한 누적 리드타임까지 연장한다.
- 끝 재고에 대해 안전 재고 부족 slack의 벌점 및 위치별 차량 잔여가치 근사를 사용한다. 보유물량을 늘릴수록 무제한 보상을 받는 선형 salvage를 금지한다.
- 필요한 경우 수요·운송시간 시나리오에서 terminal cost-to-go를 추정한다. 같은 시드의 미래 실제 난수는 온라인 입력으로 제공하지 않는다.
- 계획창 끝과 실제 평가창 끝 T를 분리한다. T보다 앞선 내부 계획창에서는 잔여가치가 필요하지만, T에서 실제 과제 장부와 다른 임의 잔존가치가 정책 성능을 좋게 보이게 해서는 안 된다. T의 누적 미결 지각과 후속 비용을 별도 보고한다.

Baller et al.의 실제 자동차 사례에서 사용한 cyclic inventory constraint는 반복적 전술 계획에서 말단과 초기를 잇는 방법의 사례다. 약 8.6일의 비정상 수요/고장 실행에 초기 재고=끝 재고를 무조건 강제할 근거는 아니다. https://doi.org/10.1016/j.tre.2022.102734

### 3.6 가격을 배차 선택에 실제 사용하는 방법

[제안] 먼저 F_t에서 LP를 풀고 해당 시공간별 가격을 추출한다. 현 상태에서 출발하는 후보 a의 효과는 출발지 i, 시각 \tau에서 수량 q를 소비하고 목적지 j, 도착 시각 \tau+\ell에서 수량 q를 공급하는 것으로 표현된다. 차량은 현재 노드 n에서 사라지고 다음 사용 가능 노드 n'에 나타난다. 즉시 증가 직접비를 c_a로 두고, 동일 hold 행동 대비 가격 차이를 비교한다.

단순 한 방향 운송의 상태 변화가 hold 대비 별도 정의되어 있을 때 직관적인 선형 점수는

$$
\widehat S(a)=
\sum_k q_{ak}(\pi^I_{jk,\tau+\ell}-\pi^I_{ik,\tau})
+(\pi^V_{n'}-\pi^V_{n})
-c_a-\sum_{g,s}\lambda_{gs}W_{gs a}
-\sum_{i,s}\mu_{is}D_{is a}.
$$

D_{is a} [dock-hour]는 후보가 별도로 사용하는 도크 자원량이다. 높은 점수가 바람직하다는 부호다. 위 식은 출발·도착 상태, 직접비, 별도 제약만을 한 번씩 넣은 개념식이다. 실제 LP에 후보가 column으로 존재하면 전체 제약의 reduced cost와 대조해 부호와 중복 여부를 검사한다. 이미 차량 시공간 가격에 완전히 포함된 점유시간을 별도의 \lambda W로 다시 빼지 않는다. \pi^I가 이미 보유비·지각·정지 손실을 포함하는데 같은 회피 비용을 점수에 다시 더하지 않는다.

실제 실행할 첫 행동을 기준으로는 hold도 미래 차량 위치 및 미래 재고에 영향을 주므로 위 식을 후보의 절대 가치처럼 쓰지 말고 공통 기준 행동 대비 \Delta s,\Delta B,\Delta c로 구성한다. 이미 LP가 후보 a를 채택했거나 여러 후보가 함께 실행되는 상황에서는 개별 reduced cost가 서로 다른 전체 결정의 순위를 항상 제공하는 것도 아니다.

[권고하는 정확도 개선] 동일 상태·예측·계획창에서 두 개의 제약조건부 LP를 푼다.

$$
S^{LP}(a\mid a_0)=J_H^*(s_t;a_0)-J_H^*(s_t;a).
$$

여기서 a_0는 동일 차량의 합법적 대기(다음 결정 시점까지) 또는 기존 정책 행동, a는 첫 행동을 강제한 후보, 나머지 미래 결정은 각 경우 최적화한다. 차량을 대기시킨다고 전체 공장·다른 차량을 멈추지 않는다. 이미 원 LP에 들어 있는 직접비는 중복 가산하지 않는다. 후보 간 동일 예측을 사용한다.

특히 다음 경우에는 반드시 단순 가격식 대신 강제 재최적화 후보에 포함한다.

1. 하나의 조립 배치에 필요한 두 개 이상의 부품이 함께 부족한 경우.
2. 상류 원재료를 공급해야만 하류 부품 생산이 가능한 경우.
3. 배치/차량 정수화로 LP 수량이 실행 불가능한 경우.
4. 도크 대기나 차량 재배치로 실제 다음 사용 가능 시각이 크게 바뀌는 경우.
5. 쌍대값의 부호·순위가 허용 perturbation에 불안정한 경우.

후보 묶음은 임의로 고정 top-N 부품만 사용하지 말고 BOM의 공동 결핍 구조와 운송 가능성으로 생성한다. 실행 가능한 묶음에 대한 직접 재평가가 계산 예산을 초과하면, 탈락된 후보 수·사유와 baseline fallback을 기록한다. 근거: 상보성은 §2.4 반례 및 ATO 문헌, 국소 가격 한계는 https://doi.org/10.1287/mnsc.44.11.1577 ; 정수 민감도 한계는 https://support.gurobi.com/hc/en-us/articles/360034305272-How-do-I-retrieve-the-dual-Pi-values-for-a-MIP-problem

### 3.7 불확실성, 다중 시나리오 및 가격 안정성

[제안] 초기 판은 결정론적 예측 LP로 구현하되, 예측치와 실제 미래를 명확히 분리한다. 다음 단계에서 현재 행동은 시나리오 공통으로 고정하고 미래 recourse를 달리하는 시나리오 LP를 비교한다.

$$
\min_{a_0\in A(F_t)} c_0(a_0)+\sum_{m=1}^M p_m Q_m(s_t,a_0),\quad \sum_m p_m=1.
$$

m은 가능한 미래의 수요·운송시간·도크 처리 시나리오, p_m은 그 확률, Q_m은 이후 최적 비용. 아직 정보가 공개되지 않은 단계의 의사결정에도 nonanticipativity 제약을 적용한다. 단순히 미래 시나리오마다 처음부터 최적 배차를 따로 구하면 미래 정보가 누출된 비교가 된다.

평균값으로 결정론적 모형을 푸는 경우와 시나리오의 최적값을 평균하는 경우는 일반적으로 다르다. ATO 연구에서 확률계획과 recourse LP를 사용한 사례: https://doi.org/10.1287/opre.2015.1372 ; https://doi.org/10.1287/stsy.2022.0099. 자동차 납기 불확실성을 다룬 관련 연구의 출판사 초록: *Optimal Assignment of Shipments to Milk Runs for Just-in-Time Part Supply Under Uncertain Due Dates*, Transportation Science, https://doi.org/10.1287/trsc.2025.0189. 이 후자의 원문 전체 및 저자별 상세 수치는 이번 조사에서 충분히 확인하지 못했으므로 정량 비교에 사용하지 않았다.

가격 자체를 smoothing하는 경우에도 시각·위치·품목 ID·제약 단위를 일치시키고, 갑작스러운 결품에 대응해야 하는 가격을 과도하게 평활하지 않도록 한다. 부품별 가격의 공동 결핍 문제가 해결되는 것은 아니다. 학습의 참고: https://people.orie.cornell.edu/huseyin/publications/fleet-management.pdf

### 3.8 실행 절차 및 인터페이스

[제안] 다음과 같은 단일 decision adapter를 사용한다. 실제 저장소에 해당 API가 구현되어 있다고 주장하지 않는다.

~~~text
snapshot = read_observable_state(t)
freeze_in_transit_and_started_jobs(snapshot)
forecast = forecast_as_of(snapshot, t)
candidates = enumerate_legal_tours(snapshot)
lp = build_sparse_time_expanded_lp(snapshot, forecast, candidates)
result = solve_continuous_lp(lp)
if not result.optimal or not dual_checks_pass(result):
    execute_baseline()
else:
    prices = extract_rhs_marginals_with_units(result)
    scores = score_relative_to_hold(prices, candidates)
    bundles = generate_bom_complementary_candidates(snapshot, candidates)
    finalists = select_within_predeclared_compute_budget(scores, bundles)
    for each feasible finalist:
        gain = resolve_lp_forced_hold_minus_forced_action()
    action = choose_best_feasible_joint_action_or_hold()
    execute_only_committed_first_actions(action)
    log_prices_scores_and_actual_decision()
advance_to_next_decision_event()
~~~

동시 여러 차량의 후보를 각자 독립 승인하지 않고, 공용 재고·도크·차량을 예약하거나 조합 최적화해서 중복 사용을 방지한다. 실행 엔진은 기존 법규와 배치 정수 제약을 강제한다. 가격 계측 모드에서는 실제 배차를 변경하지 않아야 한다.

## 4. (c) 문헌의 수치, 조건 및 전이 한계

### 4.1 보고된 수치

아래 수치는 각각의 원문 또는 저자/대학 공개 자료에서 확인한 것이다. 방법의 성능 수치와 실제 그림자가격의 크기는 완전히 다른 종류이므로 구분한다. 오차·절감률을 TAKT의 CU/truck-hour로 환산하지 않는다.

| 연구 및 측정량 | 공개 보고 수치 | 해당 조건·분모 | TAKT로의 전이 |
|---|---|---|---|
| Topaloglu & Powell (2007), Operations Research 55(2), 저자 원고 §4 Table 2 | 차량 가용량 policy-gradient 평균 상대오차 0.77–6.78%; 상관계수 0.97–1.00; 25% 이내 상대오차에 해당하는 비율 92–100% | 표에 제시된 24개 설정의 최소–최대. 40개 위치, 41개 이동 모드, 계획기간 10 또는 30, 기대 화물 1,000 또는 3,000, 차량 100 또는 200, 차량 유형 20 또는 40. 주어진 정책을 직접 교란한 기준 민감도와 비교. | 민감도 대조 실험의 설계 근거. 단순 LP dual의 정확도도, 상보 BOM의 정확도도 아님. https://people.orie.cornell.edu/huseyin/publications/gradient.pdf ; https://doi.org/10.1287/opre.1060.0347 |
| 같은 연구, 저자 원고 Table 1 | 화물 가용량 민감도에서 약 90%가 실제값 대비 25% 오차 이내라는 저자 설명 | 비영(0이 아닌) 기준값을 분모로 둔 상대오차. 표본 경로 기반. 0인 사례는 해당 상대오차 집계에서 제외. | 0 가치 사례를 별도로 분류해야 한다는 근거. https://people.orie.cornell.edu/huseyin/publications/gradient.pdf |
| Kunnumkal & Topaloglu (2008), Naval Research Logistics 55, Table 1 | 세 수요 패턴 D1/D2/D3에서 LR 대 BA의 평균 기대 비용 비교 차이 -0.04%, 4.58%, 9.58%; LR 대 RS는 0.00%, 7.98%, 20.64%; D3의 개별 LR 대 RS 차이는 최대 25.15% | 21개 시험문제, 패턴별 7개. 양수는 LR 우세라는 저자 표의 비교 기준이며 일반적인 baseline 절감률과 동일하다고 가정하지 않음. 저자는 1% 미만 차이의 통계적 유의성을 보장하지 않는다. | 다단계 분해의 조건 의존적 성능 근거. 창고–소매 재고 모델이지 조립+트럭 통합 문제는 아니다. https://people.orie.cornell.edu/huseyin/publications/clark_scarf_published.pdf |
| 같은 연구, Table 2·3 | 창고 보유비 매개변수 0.1–0.9, 소매점 backlog 비용 매개변수 1–39 | 원 논문 수치 실험의 비용 설정이며 자동차 실측 가격이 아니다. | 비용비율 변화의 실험축 예시로만 사용. 위 절대값을 TAKT 단가로 이식 금지. https://people.orie.cornell.edu/huseyin/publications/clark_scarf_published.pdf |
| Baller, Fontaine, Minner & Lai (2022), Transportation Research Part E 163 | 독일 자동차 공장, 공급사 570개, SKU 3,927개, 기존 상태 대비 총비용 33.86% 감소, CO₂ 74.66% 감소 | 사례의 기존 인바운드 운송 계획과 새로운 MILP 계획 비교. 저장·입고·적재·운송 패턴 제약을 포함한다. | 자동차 분야 통합 계획의 가능성 근거. 8.6일의 온라인 배차나 stop/tardy 장부의 개선율이 아님. https://portal.fis.tum.de/en/publications/optimizing-automotive-inbound-logistics-a-mixed-integer-linear-pr/ ; https://doi.org/10.1016/j.tre.2022.102734 |
| Reiman & Wang (2015), Operations Research 63(3) | 리드타임이 커지는 점근적 체제에서 하한 대비 상대 비용 차이가 0에 수렴 | 동일 부품 리드타임, ATO 재고 비용, 논문의 확률·스케일 조건. 이는 수치적 고정 임계값이 아닌 이론적 극한. | finite-horizon TAKT에서 오차 0%라는 의미가 아니다. https://doi.org/10.1287/opre.2015.1372 |
| Reiman, Wan & Wang (2022), Stochastic Systems | 일반 결정론적 리드타임 중 최장 리드타임이 커지는 체제에서 점근적 최적성 | 장기 평균 보유/미충족 비용, 즉시 조립과 부품 공급능력 조건 등을 전제로 한다. | 상류 리드타임 동기화의 근거; 제한된 트럭시간과 이산 설비에서 보장되지 않음. https://doi.org/10.1287/stsy.2022.0099 |
| Skålnes, Ben Ahmed, Hvattum & Stålhane (2024), EJOR 313(3), 992–1014 | 새 IRP 인스턴스 270개, 고객 10–200, 최대 12 기간 | 현실성을 높인 생성형 인스턴스, 차량 용량·수요 구조 등 변화, 최적화 하한 및 상한 비교 | 수송·재고 제약 규모 검증. BOM·정지 장부의 외부 실증은 아님. https://doi.org/10.1016/j.ejor.2023.08.010 ; https://ideas.repec.org/a/eee/ejores/v313y2024i3p992-1014.html |

### 4.2 요청한 절대 가격 범위의 확인 여부

| 필요한 수치 | 확인 결과 | 필요한 추가 정보 |
|---|---|---|
| 자동차 인바운드에서의 일반적인 그림자가격 €/truck-hour | not found | 목적함수 단가, 위치·시간별 가용량, 대체 운송·도크 처리 및 증차 가능 범위 |
| BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Mikawa, Asan, Spartanburg의 실제 공장별 트럭 그림자가격 | not found | 각 현장의 목적함수·차량 스케줄·실제 비용 및 제약별 dual 기록 |
| 다단계 부품별 그림자가격 €/part | not found | SKU·BOM·조립 takt·공급·대체 가능성·납기·다른 부품 상태 |
| 상류 대 하류 재고 그림자가격의 보편적인 비율 | not found | 품목 수지·생산 및 이동 리드타임, 실제 공급 능력 |
| 이 시뮬레이션에 적용할 보편적 최적 LP bucket 및 H | not found | 실제 이벤트·리드타임 분포, 계산 예산, held-out 검증 |
| 본 질문에 정확히 대응하는 공개 raw dual 로그와 동일 상태의 실제 비용 교란 결과 | not found | 원시 스냅샷, LP row map, paired action outcomes |
| 특정 듀얼 스무딩 계수나 단일 자원 가격에 대한 자동차 실증 보정 범위 | not found | 독립 검증 표본과 운영 상태별 결과 |

가격 절대값에 근거 없는 범위를 설정하는 대신 직접 추정한다. [수학적 귀결] LP의 목적함수 비용계수 전체를 양의 상수 \kappa만큼 배율 변경하면 목적값과 해당 최적 쌍대해도 \kappa배로 스케일할 수 있다. 제약·단위가 다른 공장 간 절대값 비교는 의미가 달라진다. 제약 스케일도 영향을 준다. 예를 들어 시간 RHS를 시간에서 틱으로 바꾸면 §1.3과 같이 가격이 변환된다. 근거: https://docs.gurobi.com/projects/optimizer/en/current/reference/attributes/constraintlinear.html

### 4.3 무엇이 확립되었고 무엇이 논쟁적/미확인인가?

| 분류 | 내용 | 근거 |
|---|---|---|
| 확립 | 연속 LP의 최적 쌍대값은 지정 RHS의 국소 목적함수 민감도이다. | https://docs.scipy.org/doc/scipy/reference/optimize.linprog-highs.html |
| 확립 | 일반적 bid-price 정책은 항상 최적이지 않으며 특정 점근 조건에서만 최적성 결과가 성립한다. | https://doi.org/10.1287/mnsc.44.11.1577 |
| 확립(조건부) | ATO 재고 배분 LP와 다단계 확률계획에 대한 점근 보장이 존재한다. | https://doi.org/10.1287/stsy.2022.0099 |
| 보고 | ADP가 특정 확률 차량 배분 실험에서 결정론적 롤링 호라이즌보다 우수했다. 다기간 이동에는 추가 처리가 필요하다. | https://doi.org/10.1287/trsc.36.1.21.570 ; https://doi.org/10.1287/trsc.36.1.40.572 |
| 관행/연구 방법 | 운송·재고 통합 IRP/MILP, 반복 온라인 최적화, 라그랑지 분해, 말단 가치. | https://doi.org/10.1111/itor.12076 ; https://doi.org/10.1016/j.trc.2024.104892 ; https://doi.org/10.1287/mnsc.34.7.859 |
| 검증 필요 | 집계 LP의 듀얼이 실제 트럭 1시간 확보나 정수 배치 출고의 회피 비용을 잘 예측하는지. | not found; §6의 반증 실험 |
| 검증 필요 | TAKT에서 쌍대가격만 사용해도 후보 재시뮬레이션보다 비용·정시율·속도가 우수한지. | not found; §6의 반증 실험 |

## 5. (d) 공개 데이터, 벤치마크 및 구현

### 5.1 재현용 자원

| 자원 및 원저자 | 접근 URL | 접근 조건 / 라이선스 | 쓸 수 있는 검증 및 부족한 부분 |
|---|---|---|---|
| Coelho, IRP 벤치마크 배포(Archetti et al. 2007/2012 인스턴스 등) | https://www.leandro-coelho.com/instances/inventory-routing/ | 공개 다운로드 링크. 명시적인 재배포 라이선스 not found. 배포 전 권리 확인. | 기본 수송–재고 제약, 작은 문제에서 최적해 대조. 단일 품목의 기본 문제는 BOM이 없다. |
| Coelho & Laporte 다품목·다차량 IRP | https://www.leandro-coelho.com/instances/multi-product-multi-vehicle-inventory-routing-problem/ | 인스턴스·솔루션·README 및 C++ 읽기 파일 링크 공개. 데이터/코드별 명시 라이선스 not found. | 품목별 적재/재고 보존, 공유 차량 용량 테스트. 조립 상보성은 별도 추가. |
| Coelho, Cordeau & Laporte, stochastic/dynamic IRP | https://www.leandro-coelho.com/instances/stochastic-and-dynamic-inventory-routing/ | 저자 사이트의 인스턴스 및 해 공개. 라이선스 not found. | 수요의 미래 공개 제한과 온라인 재계획 테스트. 단일 차량·단일 품목 인스턴스이므로 확장 필요. |
| Schenekemberg, Scarpin, Pécora Jr., Guimarães & Coelho (2020), Computers & Operations Research 121, 104944, two-echelon IRP with fleet management | https://doi.org/10.1016/j.cor.2020.104944 ; https://www.leandro-coelho.com/two-echelon-inventory-routing-problem-with-fleet-management/ | 인스턴스 ZIP 및 결과 XLS 공개. 개별 데이터의 재배포 조건 not found. | 두 단계 차량·재고 및 차량 반환 제약. 석유화학 사례 기반이므로 자동차 BOM과 동일하지 않다. |
| Bertazzi et al. (2025), 실시간 다차량 IRP | https://doi.org/10.1016/j.trc.2024.104892 ; https://www.leandro-coelho.com/online-irp-algorithms/ | 논문 공개 사본 CC BY 4.0 확인: https://iris.unical.it/retrieve/b1c2ca77-f2c1-481c-9c4f-afa55e981e17/Bertazzi%20et%20al.%20%282025%29.pdf . 저자 사이트는 Archetti·Skålnes 데이터에 대한 상세 결과 제공, 그 결과 파일의 별도 라이선스 not found. | 온라인 정책의 비교, 미래 정보 제한. 차종별 시간 가격·조립 정지 검증은 별도 필요. |
| DIMACS Inventory Routing Implementation Challenge | https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing | small/large ZIP 제공 안내 확인. 명시 라이선스 not found. 이번 조회에서 페이지 재열람은 실패. | 정적 IRP 성능 비교; 일정 수요/공급을 사용하는 시험 인스턴스. |
| Çelik, Archetti & Süral (2021), University of Bath, SRRP dataset | https://researchdata.bath.ac.uk/976/ ; https://doi.org/10.15125/BATH-00976 | CC BY 4.0, 620개 생성 인스턴스의 ZIP | 재고–이동 용량의 독립 코드 테스트. 창고 보충용이므로 실제 인바운드 차량을 직접 검증하지 않음. |
| SciPy linprog + HiGHS | https://docs.scipy.org/doc/scipy/reference/optimize.linprog-highs.html ; https://github.com/ERGO-Code/HiGHS ; https://ergo-code.github.io/HiGHS/stable/ | HiGHS MIT, SciPy BSD 계열 라이선스는 공식 https://github.com/scipy/scipy/blob/main/LICENSE.txt 참조(버전 고정 시 재확인). | 희소 LP, 행 RHS marginals, reduced cost에 해당하는 bound 민감도. 수치 부호 대조. |
| Lawrence V. Snyder (2023), Stockpyl, INFORMS TutORials in OR, 156–197 | https://github.com/LarrySnyder/stockpyl ; https://pypi.org/project/stockpyl/ ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html | MIT(저자 PyPI 기록 확인). | BOM, 다단계 재고, stochastic demand·disruption 및 기간별 상태 대조. 차량·도크·법규는 자체 모델 추가 필요. |

관련 논문: Claudia Archetti, Nicola Bianchessi, Stefan Irnich & M. Grazia Speranza (2014), *Formulations for an Inventory Routing Problem*, International Transactions in Operational Research 21(3), 353–374: https://doi.org/10.1111/itor.12076.

**데이터 접근에 대한 결론:** 공개 다운로드 링크와 오픈소스 라이선스는 동일하지 않다. 라이선스가 확인되지 않은 인스턴스와 원문 PDF를 공개 저장소에 그대로 복제하는 것은 권고하지 않는다. 본 보고서는 URL만 제시한다. 실제 자동차 공장의 SKU·BOM·발주·도크·차량 상태·비용·dual·대응 결과가 결합된 공개 데이터: not found. 위 데이터의 원시 ZIP을 다운로드하거나 코드를 실제로 실행하지는 않았다.

### 5.2 솔버 및 가격 추출

[관행/방법] SciPy HiGHS에서 부등식은 A_ub x <= b_ub로 정의되고, ineqlin.marginals는 RHS에 대한 목적함수 민감도를 제공한다. 따라서 최소화의 차량시간 상한에 대해서는 다음과 같이 계산한다.

~~~python
from scipy.optimize import linprog

res = linprog(c, A_ub=Aub, b_ub=bub,
              A_eq=Aeq, b_eq=beq, bounds=bounds,
              method="highs")
assert res.success
truck_hour_price = -res.ineqlin.marginals[truck_hour_rows]
stock_injection_price = -res.eqlin.marginals[stock_rhs_rows]
vehicle_supply_price = -res.eqlin.marginals[vehicle_rhs_rows]
~~~

위 stock/vehicle 부호는 §3의 수지를 외생 공급이 RHS에서 양수로 증가하는 방식으로 작성했을 때만 유효하다. 수지 방향을 반대로 써 놓으면 부호도 반대가 된다. 원래 행의 label, 단위, 방향과 스케일을 별도로 저장한다. 연속 모델에서만 위 가격을 해석한다. 문서: https://docs.scipy.org/doc/scipy/reference/optimize.linprog-highs.html ; Gurobi 대안의 Pi 설명: https://docs.gurobi.com/projects/optimizer/en/current/reference/attributes/constraintlinear.html

[제안] 가격 저장 레코드:

~~~text
snapshot_hash, board_id, seed, policy_version, LP_schema_version
decision_tick, forecast_as_of_tick, grid_ticks, horizon_end_tick
solver_name_version, solver_status, objective_CU, solve_ms
row_id, constraint_type, resource_key, absolute_bucket
rhs_value, rhs_unit, lhs_value, slack, raw_dual, price_CU_per_unit
basis_or_algorithm, primal_residual, dual_residual
perturbation_amount, perturbation_unit, re_solve_cost, marginal_error
candidate_id, hold_id, estimated_gain, actual_gain_when_tested
~~~

LP의 행별 가격을 현재 물류 그래프의 위치·시간·품목 노드와 연결하되, 그 값은 해당 스냅샷과 예측 모델에 종속된 것으로 보관한다. 이 레코드는 계측 용도이며 새 평가 비용 항목이 아니다.

### 5.3 최소 공개 재현 예제(외부 데이터가 필요 없는 단위시험)

[제안] 제품 z를 한 개까지 생산할 수 있고, 한 개당 부품 A/B 각 1개 및 차량시간 2시간이 필요하다. 미생산 손실 100 CU/제품, 운송 직접비 20 CU/제품을 가정한다. 모든 수치는 의도적으로 설정한 합성값이다.

$$
V(A,B,H)=\min_{0\le z\le1}\ 100(1-z)+20z
\quad\text{s.t. }z\le A,\ z\le B,\ 2z\le H.
$$

A=B=1, H=1이면 z=0.5, V=60, 차량시간 그림자가격은 40 CU/h이다. H=2이면 z=1, V=20. H>2에서는 차량시간 증가 가치가 0이다. A=B=0, H=2이면 두 부품을 동시에 한 개씩 늘릴 때 80 CU를 절약하지만 하나씩 독립 증가하면 절약액은 0이다.

~~~python
from scipy.optimize import linprog

def solve(A, B, H):
    r = linprog(
        [-80.0],
        A_ub=[[1.0], [1.0], [2.0]],
        b_ub=[A, B, H],
        bounds=[(0, 1)],
        method="highs",
    )
    assert r.success
    return 100 + r.fun, -r.ineqlin.marginals

v, prices = solve(1, 1, 1)
assert abs(v - 60) < 1e-7
assert abs(prices[2] - 40) < 1e-7
assert abs(solve(1, 1, 2)[0] - 20) < 1e-7
assert abs(solve(1, 1, 3)[1][2]) < 1e-7

v0 = solve(0, 0, 2)[0]
assert abs(v0 - solve(1, 0, 2)[0]) < 1e-7
assert abs(v0 - solve(0, 1, 2)[0]) < 1e-7
assert abs(v0 - solve(1, 1, 2)[0] - 80) < 1e-7
~~~

이 코드는 계산 가능한 예시이며 이번 보고서 작성 중 실행하지 않았다. 기대값은 위 LP에서 손으로 직접 유도했다. A=B=0인 점의 개별 쌍대값이 특정한 분배를 가져야 한다는 assert는 의도적으로 넣지 않았다. 솔버 인터페이스 근거: https://docs.scipy.org/doc/scipy/reference/optimize.linprog-highs.html

## 6. (e) TAKT 재현 실험 설계와 반증 조건

모든 수치 설정(시드 개수, 예시 bucket, stress 강도, 잠정 판정 기준)은 본 연구의 실험 제안이지 문헌에서 확인된 운영 최적값이 아니다. 사용자가 확정한 기존 판정 계약이 있는 경우 그것을 우선 적용하고 차이를 사전에 기록한다. 현재 실제 엔진 결과: not found.

### 6.1 사전 준비: 장부 및 정보 동일성

[제안] 먼저 다음 항목을 동결한다.

1. 엔진 커밋 SHA, 지도·수요·BOM·차량·정지/지각 단가·기존 정책 설정, run length, tick 단위, 실험 초기 상태 및 seed 목록.
2. 정책별 동일한 외생 주문과 수요 발생, 주행시간/장애/고장 난수의 의미. 같은 seed 숫자만 같고 행동 차이로 RNG 소비 순서가 달라지는 경우, 사건별 공통 난수 스트림 또는 외생 사건 ID 기반 난수를 사용한다.
3. 작지 납기 안의 고정 평가 cohort. 정책별 완료 작지만 분모로 쓰지 않는다. 생성/릴리스가 정책에 의해 달라지면 공통 외생 수요 cohort를 고정하고 생성 불가능한 작지도 별도 기록한다.
4. 기존 지각 장부, 발생 누적 지각 장부, 종료 시 미결 작지 비용을 나란히 출력한다. 가격 정책이 미결 작지를 늘려서 절감하는 효과는 채택하지 않는다.
5. 정책의 F_t 및 forecast API가 미래 난수·실험 정답을 노출하지 않는지 확인한다.
6. 솔버 실패, time budget 초과, 실행 불가능한 LP 후보의 처리 규칙을 미리 정한다. fallback은 기존 정책으로 고정한다.

공통난수(CRN)로 두 정책 차이의 분산을 줄이는 방법 및 그 효과가 조건부임을 분석한 원문: Paul Glasserman & David D. Yao (1992), *Some Guidelines and Guarantees for Common Random Numbers*, Management Science 38(6), 884–908. https://doi.org/10.1287/mnsc.38.6.884

### 6.2 A/B 실험팔

| 팔 | 변경 내용 | 검증하는 가설 |
|---|---|---|
| B0 | 현재 켜진 정책 및 설정 그대로. 모든 로그만 동일 계측. | 실질 baseline |
| B1 | B0와 동일 행동 + LP 계산/가격/예측 계측만 수행. | 그림자가격이 참조 반사실 비용과 상관되는가? 계측으로 행동이 바뀌지 않는가? |
| D1 | 시간·위치·품목별 dual 점수로만 후보 순위 변경. 동일 후보 생성기·법규 검사. | 단순 한계가격만으로 정책이 개선되는가? |
| D2 | D1 + BOM 공동 결핍에 의한 묶음 생성 + forced LP do/hold 재평가. | 상보성 때문에 D1이 놓친 후보가 회복되는가? |
| R1 | 동일 후보의 제한된 실제 엔진 do/hold 분기 재시뮬레이션 기준. 온라인 시점 이후 미공개 미래를 사용하지 않는 예측 버전과, 사후 평가용 공통 난수 재생을 구분. | LP의 근사 정확도 및 추가 연산의 가치 |
| O (소형 진단만) | 아주 작은 문제에서 정수배치/차량 제약을 포함한 완전 탐색 또는 MILP. | 실제 정수 최적해와 LP 완화 차이 확인 |

채택 검증의 주 비교는 B0 대 D2로 미리 정한다. D1은 ablation, R1은 정확도/계산비용 비교다. 후보 개수/허용 시간·fallback·예측 정보를 가능한 한 맞춘다. 공통난수 근거: https://doi.org/10.1287/mnsc.38.6.884 ; 차량 민감도 대조의 근거: https://doi.org/10.1287/opre.1060.0347.

### 6.3 학습/검증 지도와 홀드아웃

[제안] 예시 사전등록:

| 구간 | 지도 및 설정 | 시드(예시) | 목적 |
|---|---|---|---|
| 소형 합성 | A/B 공동 부족, W형 공용부품, 상류 생산 지연, 차량 다기간 이동, 도크 병목 | 결정론 또는 고정 seed | 부호·물량 수지·상보성 정확도 |
| 개발 | Leipzig/Regensburg를 모사한 판 | 개발 시드 110001–110015 | 시간 격자, H, 비용근사, 후보 생성 및 compute budget 선택 |
| 같은 지도 확인 | 같은 판, 설정 잠금 | 110101–110130 | 개발 시드 과적합 점검 |
| 지리 홀드아웃 | Hyundai Asan 모사판, 잠금 설정 | 110201–110230 | 다른 네트워크 구조로 전이 |
| 스트레스 홀드아웃 | Asan 또는 미사용 Spartanburg 모사판, 동시 필수부품 부족·도크 혼잡을 독립 변경 | 110301–110330 | 가격이 특정 병목 유형에서 실패하는가? |

위 시드는 예시다. 기존 사용 seed와 겹치면 실험 전에 미사용 seed로 교체한 뒤 목록을 동결한다. 데이터에 대한 교차 검증이므로 훈련에서 홀드아웃 지도/수요/시드의 결과를 보아 파라미터를 수정하지 않는다. 홀드아웃 지도의 상태와 단가는 운영 입력으로 제공할 수 있지만 그 결과를 사용한 튜닝은 금지한다.

시간 격자 \delta 후보를 10, 30, 60틱(5, 15, 30분), 계획창 길이를 관측/계획 누적 상류–조립 리드타임의 1배, 2배, 4배 및 실제 종료까지로 후보화하는 것은 실험용 설정 제안이다. 동일 후보를 정수틱 reference와 비교해 시간 집계가 도착을 앞당기거나 생산량을 부풀리는지 검사한다. 실제 최적 격자와 창 길이: not found. 불확실한 도착시간은 ETA 예측 및 보수적/다중 시나리오로 따로 실험한다.

### 6.4 1단계: LP 내부 유한차분 검증

행 j의 원 RHS b, 수정량 \varepsilon [그 행의 단위]에서

$$
\lambda^{FD}_{j,+}(\varepsilon)
=\frac{V(b)-V(b+\varepsilon e_j)}{\varepsilon}.
$$

용량 상한 및 양의 외생 공급 RHS에 대해 -raw marginal과 비교한다. 필요하면 감소 방향도 가능한 범위에서 계산한다.

$$
\lambda^{FD}_{j,-}(\varepsilon)
=\frac{V(b-\varepsilon e_j)-V(b)}{\varepsilon}.
$$

예시 perturbation은 차량시간 1틱(1/120 h), 15분, 1시간; 부품 1개, 실제 포장단위 1개, 배치에 필요한 수량; 차량 노드 공급은 작은 분수 변화와 한 대 정수 변화. 작은 값은 수치 허용오차에 묻힐 수 있어 단위와 솔버 스케일을 기록한다. 활성 기저가 변하지 않는 작은 구간에서의 일치와, 물리적으로 의미 있는 큰 변화에서의 근사오차를 분리한다. 차량 한 대 증가 실험과 가용시간 상한 완화 실험은 동일하지 않다.

반드시 점검할 내용:

- 동일 단위에서 primal–dual 목적값 오차와 제약 위반, 물량 보존을 검증.
- 여유 제약 가격=0 및 승수 부호 검증. 중복 행을 제거할 때 정책 순위가 바뀌는지 검사.
- 상보 부족점처럼 좌우 미분이 다르거나 dual이 비유일하면 단일 값 일치 조건을 강제하지 말고 방향별 비용차를 기록.
- 공동 변화 \Delta b에서 V(b)-V(b+\Delta b)와 \lambda^\top\Delta b의 오차를 별도 측정.
- 노드 supply 가격에 CU/h를 붙이는 등 단위 오류를 검출.

공식 정의 근거: https://docs.scipy.org/doc/scipy/reference/optimize.linprog-highs.html

### 6.5 2단계: 실제 엔진 do/hold의 사후 반사실 검증

[제안] 개발 지도에서 각 병목 상태를 대표하는 결정 스냅샷을 사전에 샘플링한다. 예시로 정상, 차량 포화, 조립 단일 부품 결핍, 동시 결핍, 상류 생산 부족, 도크 포화의 여섯 계층을 두고 계층당 20개(총 120개) 스냅샷을 고정한다. 부족한 계층은 가능한 전량을 기록하고 부족 수를 보고한다. 이는 제안한 표본설계이지 실제 발생 건수 아니다.

동일 스냅샷 s, 동일 공통 외생 난수 스트림 \omega에서 행동 a 및 a_0를 첫 결정으로 강제한 후 동일 후속 정책 \pi를 적용한다. 실제 비교 종료점 T'는 후보마다 동일하며 최소한 운송·상류 생산·조립 효과가 도달할 수 있는 창까지 확장하거나 별도의 짧은/긴 창을 함께 둔다.

$$
G^{sim}(a;s,\omega)=C^{acc}_{sim}(s,a_0,\pi,\omega;T')
-C^{acc}_{sim}(s,a,\pi,\omega;T').
$$

기준 비용은 미래 정지, 누적 발생 지각 및 직접비를 포함한 공통 평가 장부. G>0은 후보가 기준보다 유리함이다. 전체 후보의 실행 가능한 집합에서 여러 차례 공통 외생 표본을 사용해 기대 절감액을 추정한다. 행동 이후 정책은 두 분기에서 동일한 규칙을 사용하되 상태가 달라져 행동까지 똑같을 필요는 없다. 말단 효과를 동일하게 관리한다.

차량 시간 민감도의 실측에서는 같은 스냅샷에 합법적으로 사용 가능한 1시간의 계약 서비스나 별도 자원을 실제로 추가하는 개입을 정의한다. 운전시간 제한을 무시해 불법으로 1시간 연장한 실험을 트럭시간 가치라고 부르지 않는다. 같은 개입의 직접 증가비를 포함하는지 여부를 고정한다. 단계별 재고의 경우 실제 해당 SKU를 정확한 위치·시각에 1개 또는 1포장단위만 주입하고, 같은 운송/생산 조건을 유지한다. 이때 재고 주입은 민감도 측정용 실험이며 실제 공짜 공급을 허용하는 운영 정책은 아니다.

가격 예측 \widehat G와 실제 G의 지표:

$$
MAE=\frac{1}{N}\sum_{j=1}^N|\widehat G_j-G_j|\quad[\mathrm{CU}],
$$

$$
RMSE=\sqrt{\frac{1}{N}\sum_{j=1}^N(\widehat G_j-G_j)^2}\quad[\mathrm{CU}],
$$

$$
\mathrm{SignAccuracy}=\frac{\sum_j 1\{\operatorname{sgn}_\epsilon(\widehat G_j)=\operatorname{sgn}_\epsilon(G_j)\}}{N}.
$$

\operatorname{sgn}_\epsilon은 사전 고정한 CU 허용오차 안에서는 0, 양/음 방향은 각각 +1/-1로 분류한다. 0에 가까운 참값을 임의 분모로 써서 MAPE를 만들지 않는다. 실제 절대 손익 순위의 Spearman 상관은 평균 순위 및 tie 규칙을 고정한 뒤 계산한다. 스냅샷별 regret:

$$
\mathrm{Regret}(s)=\max_{a\in A(s)} E[G^{sim}(a;s)]-E[G^{sim}(\widehat a;s)].
$$

A(s)에 hold를 포함하며 같은 후보 집합에 대해서만 비교한다. 모든 가능한 운송 행동에 대한 진정한 전역 regret과 같다고 주장하지 않는다. 상보 묶음의 단독/동시 개입 효과, false-negative, 최우수 후보 누락을 별도 집계한다. 차량 정책 민감도를 직접 교란과 비교한 선행 근거: https://people.orie.cornell.edu/huseyin/publications/gradient.pdf

### 6.6 3단계: 전체 판 paired run

실험 창의 due cohort:

$$
\mathcal O_T=\{o:0\le d_o\le T\},
\qquad
OTIF=\frac{\sum_{o\in\mathcal O_T}1\{c_o\le d_o\}}{|\mathcal O_T|}.
$$

위 정의는 본 과제의 정시율이며 작지 완료가 수량 완결을 뜻한다는 가정이다. 분모가 0이면 NA(not applicable)로 기록한다. OTIF 차이는 퍼센트 포인트로 보고한다.

각 seed s에서 baseline 비용 C^B_s, 후보 비용 C^D_s를 동일 평가 장부로 산출한다.

$$
D_s=C^D_s-C^B_s,\quad
\overline D=\frac{1}{n}\sum_s D_s,
$$

$$
r_s=100(C^D_s-C^B_s)/C^B_s,\qquad C^B_s>0.
$$

평균 paired percentage를 쓰는 경우 분모는 각 시드 baseline, ratio of sums를 쓰는 경우 분모는 baseline 합이라는 점을 구분하고 둘을 섞지 않는다.

$$
\Delta OTIF_s=100(OTIF^D_s-OTIF^B_s)\quad[\mathrm{pp}].
$$

독립적인 seed pair n개 및 근사적 정규성 조건하에서 차이 평균의 t 신뢰구간:

$$
\overline D\pm t_{n-1,0.975}\frac{s_D}{\sqrt n},
\quad s_D^2=\frac{1}{n-1}\sum_s(D_s-\overline D)^2.
$$

정규 근사가 부적절하면 seed pair 단위 bootstrap 또는 미리 지정된 paired randomization 방법을 검토한다. 정책 행동으로 난수 소비가 바뀌는 경우 CRN이 효과를 보장하지 않으므로 실제 짝 차이 분산을 보고한다. 분산 항등식은

$$
\operatorname{Var}(C^D-C^B)=\operatorname{Var}(C^D)+\operatorname{Var}(C^B)-2\operatorname{Cov}(C^D,C^B).
$$

근거: Glasserman & Yao (1992), https://doi.org/10.1287/mnsc.38.6.884. t 구간은 표본 평균·표본 표준편차에 대한 표준 통계식이며 본 실험의 판정 설계에 사용한다.

| 필수 보고 지표 | 단위/분모 |
|---|---|
| 원 장부 총비용 및 누적 지각 교정 총비용 | CU/run, paired 차이 및 상대차 |
| 정지 비용과 지각 비용 | CU/run, 각각 별도 |
| 정지 시간 | material-starved tick 또는 plant-hour, 전체 설비시간과 분리 |
| 정시율 | 공통 due cohort의 완료 작지 비율, pp 변화 |
| 미결/지각 미결 작지 | 건, 수량, 종료 시 누적 발생 지각 CU |
| 법규 위반·불가능 배차·중복 할당 | 건/run, 실제 baseline 대비 |
| 차량 이용 및 대기 | truck-hour, 총 차량시간·주행·빈 이동·도크 점유·휴식 분리 |
| 재고 | SKU·단계별 시간 적분, 단위 개·시간 |
| 가격 품질 | §6.4–6.5의 지표 및 단위별 분포 |
| 계산비용 | LP p50/p95 wall time [ms], 실행 결정 이벤트당 비용, fallback 비율 |
| 완료 및 잔여 비용 후속 확인 | 같은 due cohort를 추적한 추가 관찰, 평가창과 분리 |

말단 장부는 최소한 누적 발생 지각과 미결 작업을 포함해 비교한다. 후속 관찰을 한다면 모든 정책에 동일 drain 규칙과 외생 입력을 사용한다. 완료 정책에만 추가 시간을 허용하지 않는다.

### 6.7 무엇이 방법을 무효화하는가? (사전등록 제안)

그림자가격에 대한 수학적 정의 자체와 TAKT에서의 채택 여부를 구분한다.

| 검증 대상 | 실패·반증 결과 | 후속 조치 |
|---|---|---|
| LP 구현 | 물량/차량 보존 위반, 부호 오류, 충분히 작은 동일 기저 perturbation에서 유의한 민감도 불일치, 불가능 ETA | 구현 기각, 원인 수정 전 전체 정책 시험 중단 |
| 정보 경계 | 미래 실제 난수, 홀드아웃 결과 또는 미공개 작지를 배차가 참조 | 실험 무효, 해당 seed 재사용 여부를 명시하고 새 홀드아웃 재설계 |
| 상보성 | D1이 공동 부족 상태에서 유효한 묶음을 구조적으로 누락하며 regret 증가 | D1 단독 정책 기각; D2 평가 유지 |
| 예측적 타당성 | held-out 스냅샷에서 dual 또는 D2 점수의 regret가 기존 후보 순위보다 개선되지 않고, 비용이 큰 공동 부족 상태의 손익 방향 오류가 반복됨 | 가격을 단독 제어에 사용하지 말고 진단 정보로만 제한하거나 다른 가치함수 도입 |
| 경제성 | 사전등록한 허용 총비용 한계 \eta를 넘거나 비용 감소의 통계적 증거를 얻지 못함 | 우월성 주장 불가; 비용 악화가 명확하면 채택 기각 |
| 서비스 | OTIF 비열등성 한계 -m을 넘는 악화, 또는 새로운 미결/차단 작지 증가 조건 위반 | 채택 기각 또는 더 엄격한 실행 제약 추가 |
| 장부 | 원 장부만 좋아지고 교정 장부는 악화, 또는 미결 작지 지각을 은닉 | 정책 우월성 무효 |
| 실행성 | 새 법규 위반, 재고 중복 예약, 불가능한 차량 경로, 미결 작지 안전 조건 위반 | 즉시 채택 기각 |
| 연산량 | 사전등록한 실행 시간 예산을 초과하거나 fallback 때문에 개선 효과가 소멸 | 운영 배포 기각; 더 작은 문제/캐시/분해 비교 |
| 전이성 | Leipzig에서는 개선되나 고정 Asan/스트레스 홀드아웃에서 명확한 악화 | 공통 가격 정책 주장 기각, 적용 범위 한정 |

\eta [상대 비용 허용 %], m [OTIF pp 허용 하락], 계산시간 및 차단 허용량의 공식 TAKT 판정 계약 값: not found. 새로운 수치를 사실처럼 설정하지 않는다. **잠정 연구 계약 예시**로 비용 우월성이 목표라면 corrected paired 상대 비용의 95% CI 상한 < 0, OTIF의 95% CI 하한 ≥ 0 pp, 신규 법규 위반 0건, 신규 불가능/차단 작지 0건을 사용할 수 있다. 이는 보수적인 제안이며 기존 계약보다 엄격할 수 있다. 사용자가 정한 비열등성 여유가 있으면 사전등록 단계에서 교체한다. CI가 0을 포함하는 경우 개선 미입증이지 자동으로 정책이 해롭다는 증거는 아니다.

복수 홀드아웃 및 복수 결과를 보고 주 결과를 사후 선택하지 않는다. 비용의 주 검정과 서비스/안전 보조 조건을 사전에 정하고, 부차 비교는 탐색적이라고 표시한다. 실제 paired run 결과, 실측 개선율, 원본 엔진에서의 계산시간: not found.

## 7. 최종 구현 순서와 제한 사항

[제안] 우선 작은 예제에서 LP 수지와 쌍대 부호를 고정하고, 실제 판에서는 계측만 수행하는 B1을 거친다. 그 뒤 D1과 D2를 분리해 정책을 비교한다. D2가 실제 비용을 줄이지 못할 경우 dual을 진단·병목 표시용으로 남길 수 있으나 그 자체의 제어 효과를 주장하지 않는다. 단순 rolling LP가 검증을 통과하지 못하는 경우에만 시나리오 recourse, ADP/구간별 가치함수, 라그랑지 분해 등의 추가 복잡도를 고려한다.

핵심 위험은 (1) 상보 부품의 가치 비가산성, (2) LP 완화와 실제 정수 행동의 차이, (3) 재사용 차량의 시공간 가치와 별도 시간 상한의 중복, (4) 계획창 말단과 실제 평가창 말단의 혼동, (5) 종료된 작지만 청구하는 비용 장부, (6) 미래 정보 누출이다. 본 보고서의 통합 모델과 시험 계약은 명시적으로 제안한 설계이며 실제 코드를 열어 구현 일치성을 검증하거나 시뮬레이션을 실행한 결과가 아니다. 산업별 절대 가격 범위·실측 BOM/트럭/도크 자료·전체 결합 벤치마크·현재 판정 계약의 수치는 not found. 일부 논문은 초록·공개 원고 접근에 제한이 있었고, Cornell PDF의 표는 페이지 이미지가 아닌 텍스트 기반으로 확인했다.

## 8. 권고–근거 대응표

| 우리 시뮬레이션에 대한 권고 | 근거 원문 URL |
|---|---|
| 차량 위치·시간·가용 상태별 공급 가격과 별도 시간 예산 가격을 분리 | Powell (1986) https://doi.org/10.1287/trsc.20.2.117 ; Powell & Topaloglu (2005) https://people.orie.cornell.edu/huseyin/publications/fleet-management.pdf |
| BOM과 다단계 생산·운송 수지로 하류 조립 부족 가치를 상류까지 전파 | Reiman & Wang (2015) https://doi.org/10.1287/opre.2015.1372 ; Reiman et al. (2022) https://doi.org/10.1287/stsy.2022.0099 ; Schenekemberg et al. (2021) https://doi.org/10.1016/j.ejor.2020.05.054 |
| 부품별 dual만으로 공동 부족 묶음을 삭제하지 말고 do/hold LP 재최적화 | Talluri & van Ryzin (1998) https://doi.org/10.1287/mnsc.44.11.1577 ; Gurobi MILP 민감도 한계 https://support.gurobi.com/hc/en-us/articles/360034305272-How-do-I-retrieve-the-dual-Pi-values-for-a-MIP-problem ; ATO https://doi.org/10.1287/opre.2015.1372 |
| 실제 자동차의 입고·저장·적재·운송 패턴을 제약으로 두기 | Baller et al. (2022) https://doi.org/10.1016/j.tre.2022.102734 |
| 계획창의 말단 가치를 교정하고 실제 종료 시 미결 지각은 따로 발생 비용으로 기록 | Hughes & Powell (1988) https://doi.org/10.1287/mnsc.34.7.859 ; 미결 지각 식은 과제의 종료 청구식에서 직접 유도 |
| SciPy/HiGHS의 연속 LP로 구현하고 RHS 유한차분 검증 | https://docs.scipy.org/doc/scipy/reference/optimize.linprog-highs.html ; https://ergo-code.github.io/HiGHS/stable/ |
| 먼저 공개 IRP 및 BOM 재고 예제에서 검증하고, 실제 자동차 자료가 없는 한 자체 보드에서 홀드아웃 시험 | https://www.leandro-coelho.com/two-echelon-inventory-routing-problem-with-fleet-management/ ; https://www.leandro-coelho.com/instances/multi-product-multi-vehicle-inventory-routing-problem/ ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html |
| 차량·부품 가용량의 경로별 민감도를 직접 엔진 재생으로 비교 | Topaloglu & Powell (2007) https://doi.org/10.1287/opre.1060.0347 ; https://people.orie.cornell.edu/huseyin/publications/gradient.pdf |
| 동일 외생 시드 짝 비교, 통계적 불확실성 및 held-out 실패를 명시 | Glasserman & Yao (1992) https://doi.org/10.1287/mnsc.38.6.884 |
| 미래 정보 없이 온라인 재계획하고 실제 실행은 정수·법규 제약 검증 | Bertazzi et al. (2025) https://doi.org/10.1016/j.trc.2024.104892 ; EU 규정 https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |

