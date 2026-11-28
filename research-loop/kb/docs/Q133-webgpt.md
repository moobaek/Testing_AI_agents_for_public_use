---
id: Q133-webgpt
question_id: Q133
domain: logistics
source: webgpt
title: 백프레셔 · MaxWeight 스케줄링 — 조립(동기화) 제약과 공용 차량이 있는 망에서
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — Claude 가 이웃 연구 갈래에서 뽑음(그록 탐색은 시간 초과)
---
# Q133 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q133 연구 보고서 — 조립 동기화 및 공유 트럭 자원 제약이 있는 물류망의 Backpressure·MaxWeight

조사일: 2026-11-28. 조사 방법: 일반 채팅에서 웹 검색, 원 논문·저자 공개 원고·학술지·공식 저장소 확인. Deep Research 미사용. 이 보고서의 수식 중 문헌의 정리를 설명하는 수식과 TAKT용으로 새로 정의한 수식은 구분한다. 외부에서 확인하지 못한 자료·수치는 **not found**로 표시한다. 문헌의 성능 수치, 프로젝트 내부 잠정 계측치, 본 보고서가 제안하는 시험 설정은 서로 다른 종류의 증거다.

## 0. 결론과 채택 판정

**권고: 조건부 시험 채택. 단순 재고 차이 Backpressure를 곧바로 실운영 배차 규칙으로 채택하지 않는다.** BOM(자재명세서) 완결 조건을 포함한 활동 기반 최대 압력(Maximum Pressure)을 비교 기준으로 먼저 구현하고, 안전재고 중심의 교란 MaxWeight(Perturbed MaxWeight, PMW)와 조립 완결·유한 기간 장부를 고려하는 공동 투어 선택기를 별도 실험 팔로 검증한다.

핵심 판단 근거는 다음과 같다.

| 판정 | 문헌에서 확립된 것 | TAKT에 대한 의미 | 출처 URL |
|---|---|---|---|
| 확립·조건부 | 일반적인 전송망 Backpressure는 제약된 동시 서비스 배치에서 처리량 최적성을 얻을 수 있다. | 트럭이 충돌하는 배차 선택을 수학적 문제로 만드는 출발점이다. | https://doi.org/10.1109/9.182479 |
| 확립·조건부 | 확률적 처리망 최대 압력의 정리에는 EAA(극단 배치 가용성)와 정책 종류에 관한 가정이 있다. | 조립 입력 부족이나 운행 중 비선점 제약에 정리를 자동 적용하면 안 된다. | https://www.isye.gatech.edu/~dai/publications/daiLin05.pdf |
| 반례 확립 | EAA가 실패하는 조립망 및 비선점 공유 자원망에는 최대 압력 불안정 사례가 존재한다. | 자원 총량이 충분해 보이더라도 운영상 교착·굶김이 가능하다. | https://doi.org/10.1287/opre.1040.0170 |
| 반례 확립 | 출발 큐만 보는 일반 multihop MaxWeight도 최대 안정 영역을 달성하지 못할 수 있다. | 상류의 큰 대기량만 따라가는 정책은 비교 대상으로는 유용하나 보장은 없다. | https://arxiv.org/abs/1909.10825 |
| 확립·조건부 | PMW는 특정 무고갈 조건 아래 장기 평균 효용 격차와 재고 규모 사이의 절충을 제공한다. | 목표 재고를 가진 압력 점수를 시험할 근거다. | https://doi.org/10.1016/j.peva.2011.07.009 |
| 적용 연구 | 실제 화물 네트워크 문제에 Backpressure와 최대 가중 매칭을 결합한 BPLS 연구가 있다. | 트럭 배치와 수송망 압력의 관련성이 확인되나 자동차 조립 장부 최적화는 입증되지 않았다. | https://doi.org/10.1109/ACCESS.2024.3452276 |
| 미검증 | 위 정리로 8.6일 TAKT의 총비용 또는 정시율 개선을 보장할 수 있다는 직접 증거 | not found. 같은 시드의 유한 기간 비교가 필요하다. | 비교 범위: https://doi.org/10.1287/13-SSY097 |

안정성(stability), 처리량 최적성(throughput optimality), 비용 최적성(cost optimality), 기한 준수(service level)는 별개의 주장이다. 특히 장기 안정성을 얻었다고 해서 특정 납기 집합에서 총비용이 낮아진다는 결론은 나오지 않는다. Gurvich–Ward는 매칭 큐 자체에서 유한 기간 보유비용을 별도 목적함수로 다루었다. https://doi.org/10.1287/13-SSY097

## 1. 조사 범위 및 프로젝트 경계

### 1.1 내부 모델

프로젝트 제공 설명 및 내부 자료 00-PROJECT-BRIEF.md에 따른다. 이 자료는 내부 잠정 결과이며 외부 독립 검증 자료가 아니다. 공개 출처 URL: not found.

- 공급업체/허브 → 부품 공장 → 조립 공장으로 이어지는 물류 네트워크. EU-LEIPZIG(BMW Leipzig/Regensburg 모사)를 주판으로 하고 Škoda Mladá Boleslav, Mikawa, Hyundai Asan, BMW Spartanburg 모사판을 보유한다.
- 1틱=30초. Leipzig의 기준 기간은 24,780틱, 정확히 206.5시간(8.604166…일, 주어진 틱으로부터 계산)이다.
- 작지는 발행 시점, 수량, 납기를 갖는다. 조립 시작에는 수요, 유휴 라인, BOM 전량이 동시에 필요하다.
- 트럭은 위치·수송 용량·도크·남은 운전시간과 휴식·이미 약속된 투어의 제약을 받는다. 내부 구현에서는 연속 운전 540틱, 일일 운전 1,080틱, 휴게 90틱, 일일 휴식 1,320틱이라고 설명한다. 이는 시뮬레이터 설정을 기록한 것이며 본 연구는 실제 법률 적합성의 별도 판정을 하지 않는다.
- 장부에는 매 틱 자재 부족에 따른 정지비, 작지 종료시 한 번 기록하는 수량 가중 지각비, 임금·연료·감가·보유비 등이 있다.
- 내부 주판의 정지비 약 54%, 지각비 약 32%라는 비중 및 빈 복귀 제거 실험의 결과는 잠정치다. 이것을 외부 문헌의 성능으로 제시하지 않는다.
- 재고에 로트 정체성이 없으므로 물리적인 개별 부품의 생산·납기 기여 경로를 사후 복원했다고 주장하지 않는다. BOM 수량 예약은 회계·제어상의 배분이다.

본 보고서는 운송 정책 비교를 다루며 실공장의 실제 도크 수, OEM별 BOM, 트럭 운행 자료를 새로 확보하지 않았다. 프로젝트 엔진 코드나 실제 판별 로그를 실행·검증하지 않았다.

### 1.2 용어와 판정 수준

| 용어 | 이 보고서에서의 정의 |
|---|---|
| 큐 | 처리 또는 수송을 기다리는 물량. 물리 재고 큐, 미완료 작지 큐, 가상 결손 큐를 구별 |
| 서비스 | 큐에서 실제 물량을 제거하는 활동. 수송 완료·조립 소비 등을 의미 |
| 압력 | 서비스 후보가 만드는 가중 큐 변화량의 음수 또는 이를 근사한 점수 |
| 보완성(complementarity) | 같은 작지를 위해 여러 투입물이 동시에 있어야 하는 성질 |
| 동기화(synchronization) | 부품·작지·자원·도착 시각이 맞춰져야 하는 제약 |
| 매칭 | 차량과 투어의 양자 매칭 또는 여러 부품을 함께 소비하는 다자 매칭. 서로 다른 문제 |
| 안정성 | 문헌마다 정의가 다르므로 rate/pathwise stability, positive recurrence, strong stability를 따로 명기 |
| 확립 | 논문에 정리나 반례가 있고 가정을 확인한 경우 |
| 적용 연구 | 특정 데이터·모사·사례에서 보고된 결과로 범용 보장은 없는 경우 |
| 제안 | TAKT용 설계 또는 시험 계약. 문헌 정리의 직접 귀결로 주장하지 않음 |

모델 분류의 근거: J. G. Dai, J. Michael Harrison (2020), Processing Networks: Fluid Models and Stability, Cambridge University Press, Ch. 2, 9. https://doi.org/10.1017/9781108772662.003 ; https://www.cambridge.org/core/books/abs/processing-networks/stochastic-processing-networks/A30B07BBB8315620CD911165B1134569

## 2. (a) 운영상의 결정·상태·관측 정보

### 2.1 상태와 단위 — TAKT용 제안

| 기호 | 의미 | 단위 | 결정 당시 접근 |
|---|---|---|---|
| t, T | 현재 틱, 실행 종료 틱 | tick | 현재 시계·실험 계약 |
| I_{pi}(t) | 공장 p의 품목 i 실제 가용 재고 | 부품 개 | 실제 입고 및 이미 예약한 출고 반영 |
| R_{pi}(t) | 생산 또는 출고용으로 예약된 물량 | 부품 개 | 상태 원장 |
| Y_{pi}(t,h) | 이미 확정된 운송의 h 이내 도착 예정 물량 | 부품 개 | 현재 알려진 ETA; 미래 실제 지연은 알 수 없음 |
| b_{ri} | 제품/배치 r의 품목 i BOM 투입 수량 | 개/배치 | 제품 명세 |
| U_o(t) | 발행됐지만 닫히지 않은 작지 o의 잔여량 | 제품 또는 배치 | 작지 상태 |
| q_o,d_o,r_o | 작지 원수량, 납기, 발행 틱 | 제품, tick, tick | 발행 이후 관측 가능 |
| Q_{pi}^{ship} | 확정 수송 수요에서 아직 수송 서비스되지 않은 물량 | 개 | 수송요청 원장 |
| s_v(t) | 차량 v의 위치, 적재, 도크, 운행·휴식 시계, 임무 | 혼합 상태 | 현재 상태 |
| \tau_a | 후보 투어 a의 차량 점유 예상 시간 | truck-tick | 예상 주행·대기·하역 모델 |
| c_a | 후보 투어의 예상 직접 증분 비용 | 장부 비용 단위 | 현재 비용 규칙 |
| A(t), B(t) | 물량 유입/유출·BOM 생산 소비 등 상태 변화 | 개/tick | 의사결정 이후 실현 |

정책의 정보집합 \(\mathcal F_t\)에는 위 상태와 현재까지 이미 공개된 작업·운송 계획, 알려진 일정 및 미래 확률분포(사용한다면)를 포함한다. 숨은 난수, 아직 발생하지 않은 실제 고장·수요·교통시간, 실제 미래 완성 틱은 포함하지 않는다. 비교 정책들이 동일한 정보에 접근하도록 한다. 문헌의 현재 상태 기반 정책 및 처리망 모형이 이 구분의 근거이고 구체적인 상태 스키마는 본 연구 제안이다. https://www.di.ens.fr/~busic/mar/projets/TE92.pdf ; https://arxiv.org/pdf/1010.1862

### 2.2 물리적 실행 가능성

활동 \(a\)는 (차량, 출발지, 경유지 순서, 품목별 적재·하역량, 예약 시각)의 조합이다. 조립 활동도 같은 표현으로 투입·산출과 자원 요구량을 가진다. 시점 \(t\)의 모든 공동 실행 가능 배치를 \(\mathcal A(s_t)\)로 둔다.

각 후보 투어의 선택을 \(x_a\in\{0,1\}\)라 하면 최소 제약은 다음과 같다(제안).

$$
\sum_{a:v(a)=v}x_a\le1,\quad
\sum_a l_{api}x_a\le I_{pi}(t)-R_{pi}(t),\quad
\sum_{a\in\mathcal A_d(k)}x_a\le m_d(k).
$$

- \(l_{api}\): 후보가 장소 p에서 출발시 확약하는 품목 i 수량(개). 이후 픽업은 해당 시점 재고 가용성·예약으로 별도 검사.
- \(m_d(k)\): 미래 슬롯 k의 도크 d 가용 수. 이미 확정된 사용은 차감한다.
- \(\mathcal A_d(k)\): 슬롯 k에 도크 d를 점유할 후보 집합.
- 차량 적재 부피·중량과 휴식, 운행 시간, 노드 연결, 기존 예약, 순서 제약은 hard constraint로 둔다.
- 정확한 미래 도크 도착은 모를 수 있으므로 계획 충돌 검사와 실제 도착 시 재검사를 구분한다.
- 수송 시작과 수송 완료를 분리하고 운송 중 재고는 별도 상태에 둔다. 출발과 동시에 도착 재고를 증가시키지 않는다.

조립 시작량 \(y_{pr}(t)\in\mathbb Z_+\)에 대해

$$
\sum_r b_{ri}y_{pr}(t)\le I_{pi}^{free}(t),\qquad
\sum_r y_{pr}(t)\le m_p^{free}(t)
$$

에 더해 남은 수요, 배치 크기, 공정 소요시간을 검사한다. \(I^{free}\)는 중복 예약을 제외한 실제 물량, \(m_p^{free}\)는 그 시점에 시작 가능한 병렬 라인 수다. 제품별 공정시간이 다르면 단순 병렬 라인 부등식만으로 종료까지의 예약을 표현할 수 없으므로 시간별 자원 제약을 추가한다. 이것은 Dai–Lin의 활동-버퍼-자원 표현을 구체화한 제안이며 논문의 정리를 그대로 구현한 것은 아니다. https://www.isye.gatech.edu/~dai/publications/daiLin05.pdf

### 2.3 무엇을 안정화하는가

공장에 적치된 품목의 절대 재고 I가 크다는 이유로 해당 공장에 서비스를 더 주어야 하는 것은 아니다. 수송 대기량 \(Q^{ship}\)과 재고 부족 \(D=[S-I]_{+}\)의 의미가 반대일 수 있기 때문이다. 물리 큐와 결손 큐를 같은 변수로 중복 집계하지 말아야 한다. 트럭은 반복 순환하는 자원(차량 보존), 부품은 생산으로 변환되는 물량, 작지는 소진되는 수요라는 서로 다른 회계 상태를 갖는다. 이 구분은 TAKT용 제안이며 PMW의 재고 목표점·가상 큐와 SPN의 활동 모형에서 동기를 얻는다. https://arxiv.org/pdf/1004.0479 ; https://arxiv.org/pdf/1010.1862 ; https://doi.org/10.1287/opre.1040.0170

## 3. (b) 표준 수학적 방법

### 3.1 원형 MaxWeight와 Backpressure

Leandros Tassiulas, Anthony Ephremides (1992), Stability Properties of Constrained Queueing Systems and Scheduling Policies for Maximum Throughput in Multihop Radio Networks, IEEE Transactions on Automatic Control 37(12), 1936–1948. 원문 https://www.di.ens.fr/~busic/mar/projets/TE92.pdf ; DOI https://doi.org/10.1109/9.182479

단일 홉 스위치형 문제의 표준 표현:

$$
s^*(t)\in\arg\max_{s\in\mathcal S(t)}\sum_i Q_i(t)s_i,
\qquad Q_i(t+1)=[Q_i(t)-s_i(t)]_++A_i(t).
$$

여기서 \(Q_i\)는 대기 고객/작업 수, \(s_i\)는 틱당 서비스 시도 용량, \(A_i\)는 외부 도착, \(\mathcal S(t)\)는 동시 허용 서비스 벡터 집합, \([u]_+=\max(0,u)\)이다. 큐에서 실서비스가 대기량을 초과하지 못한다. 전송망에서 목적지별 클래스 c에 대해

$$
W_{ij}^c(t)=Q_i^c(t)-Q_j^c(t),\qquad
\mu^*(t)\in\arg\max_{\mu\in\Gamma(t)}
\sum_{(i,j),c}\mu_{ij}^c(t)W_{ij}^c(t).
$$

목적지 큐는 0으로 놓고 필요하면 idle을 선택한다. \(\mu\)는 링크별 할당 서비스(개/틱), \(\Gamma\)는 동시 실행 가능한 링크·클래스 조합. 차압이 큰 방향으로 수송이 이루어진다. 이는 하나의 물량이 한 입력 큐에서 한 출력 큐로 이동하는 경우의 설명이다.

단일 홉의 충분 조건 표현: 평균 도착률 \(\lambda\)가 달성 가능한 평균 서비스 영역 내부에 있고 어떤 평균 서비스 \(\bar s\)가 모든 관련 클래스에서 \(\bar s_i\ge\lambda_i+\epsilon\)을 만족한다. 고정 서비스집합이면 \(\bar s\)는 \(\operatorname{conv}\mathcal S\)에서 찾는다(랜덤 상태이면 상태별 가용 집합의 확률가중 평균). 적절한 도착·서비스 모멘트 및 상태 가정 아래,

$$
L(Q)=\frac12\sum_iQ_i^2,\qquad
\mathbb E[L(Q(t+1))-L(Q(t))\mid Q(t)]\le B-\epsilon\sum_iQ_i(t).
$$

\(B<\infty\)는 2차 증가량을 제어하는 상수, \(\epsilon>0\)은 용량 여유다. 이 부등식을 합하면 강한 안정성의 한 형태인 \(\limsup_{n\to\infty}n^{-1}\sum_{t<n}\sum_i\mathbb E Q_i(t)<\infty\)를 얻는다(표준 충분조건 설명). 이것은 유한 기간 내 모든 주문의 종료나 납기 보장이 아니다. 일반 멀티홉에서 출발 큐만 보는 MaxWeight와 차압을 보는 Backpressure를 구분해야 한다. 근거: https://doi.org/10.1109/9.182479 ; https://arxiv.org/pdf/1909.10825 ; https://arxiv.org/pdf/1010.1862

### 3.2 확률적 처리망의 Maximum Pressure

J. G. Dai, Wuqin Lin (2005), Maximum Pressure Policies in Stochastic Processing Networks, Operations Research 53(2), 197–218. https://doi.org/10.1287/opre.1040.0170 ; 저자 원문 https://www.isye.gatech.edu/~dai/publications/daiLin05.pdf

정리의 핵심은 개별 링크가 아니라 여러 버퍼를 동시에 소비하고 여러 자원을 함께 사용할 수 있는 활동이다. 기호를 TAKT 관점으로 정리하면 다음과 같다.

- \(Z_i\): 내부 버퍼 i의 수량.
- \(B^-_{ij}, B^+_{ij}\): 활동 j 한 번 완료에 따른 버퍼 i의 소비와 평균 산출 수량.
- \(\mu_j\): 활동 j의 완료율(완료/시간).
- \(R_{ij}=\mu_j(B^-_{ij}-B^+_{ij})\): 활동 j의 순유출률(개/시간). 이 표기는 원 논문의 무작위 라우팅 행렬을 기대 산출량으로 재표현한 것이다.
- \(A_{kj}\): 활동 j가 사용하는 자원 k. 원문은 0/1 자원 요구 행렬을 사용한다.
- \(a_j\): 활동 j의 순간 자원 배치 비율.
- \(\mathcal E\): 자원 용량 다면체의 극점 집합, \(\mathcal E(t)\): 현재 버퍼로 실행 가능한 극점 집합.

$$
p_j(Z)=(R^\top Z)_j
=\mu_j\sum_i (B^-_{ij}-B^+_{ij})Z_i,\qquad
a^*(t)\in\arg\max_{a\in\mathcal E(t)}Z(t)^\top Ra.
$$

따라서 A+B→C라는 활동에서 소비량이 각각 1, 산출량이 1인 경우 압력은 \(\mu(Z_A+Z_B-Z_C)\)다. 단, \(Z_A,Z_B\)가 실제로 필요량을 충족하지 않으면 이 활동은 실행 불가능하다. 트럭 이동은 두 장소의 해당 품목 버퍼 사이 활동으로, 부품 공장과 조립 공장의 가공은 변환 활동으로 표현할 수 있다(제안).

외부 입력을 명시한 TAKT용 정적 용량 계획의 형태:

$$
\begin{aligned}
\min_{x,\rho}\quad &\rho\\
\text{s.t.}\quad &Rx=\lambda,\\
&Ax\le\rho\mathbf1,\quad x\ge0.
\end{aligned}
$$

\(x_j\)는 평균 활동 배치 비율이며, \(\lambda\)는 별도로 표현한 외부 순유입(개/시간)이다. 원 논문 식 (9)–(13)은 입력 활동을 R의 열에 포함하여 \(Rx=0\), 입력 자원별 할당 합 1, 서비스 자원별 할당 합 \(\le\rho\)로 둔다. 따라서 위 변형과 원문을 혼동하지 않는다. 트럭의 경우 시간당 차량 가용량과 운행·휴식을 반영한 실행 가능한 공동 활동들의 convex hull을 쓰는 것이 더 적합하다. 단순한 \(Ax\le\rho\)는 그 경우 낙관적 용량 상한일 수 있다.

**EAA(Extreme-Allocation-Available) 가정**: 모든 비음수 버퍼 수준 벡터 \(z\)에서, 자원 제약만을 고려해 최대 압력을 달성하는 극단 배치 중 적어도 하나는 그 배치의 모든 소비 입력 버퍼에서 \(z_i>0\)를 만족해야 한다. 버퍼가 충분한 양의 물량을 갖는 유체 스케일의 조건이다. 원문의 정리 2는 EAA와 정적 계획 \(\rho\le1\)을 전제로 선점·자원분할 가능한 최대 압력 정책의 경로별 안정성(pathwise stability, 큐가 시간에 비례해 증가하지 않음)을 보인다. 이는 경계 \(\rho=1\)에서 정상분포나 유한 평균 재고를 보장한다는 말이 아니다.

원문의 §7, 정리 8은 비분할 자원에는 정수 배치들의 볼록결합을 이용하는 별도 정적 배치 문제 및 그 극점 집합에 대한 EAA에 상당하는 조건이 필요함을 설명한다. §8은 비선점의 제한된 구조에 대해 별도 결과를 준다. 일반적인 복합 자원 투어에 무조건 확대할 수 없다. 출처: https://www.isye.gatech.edu/~dai/publications/daiLin05.pdf

### 3.3 교란 최대 가중치(Perturbed MaxWeight)

Longbo Huang, Michael J. Neely (2011), Utility Optimal Scheduling in Processing Networks, Performance Evaluation 68(11), 1002–1021. https://doi.org/10.1016/j.peva.2011.07.009 ; 공개 저자 원고 https://arxiv.org/pdf/1010.1862

일반 slotted 처리망에서 \(q_i(t)\)는 실제 물량, \(S(t)\)는 관측 가능한 랜덤 환경 상태, \(a(t)\)는 제어, \(\alpha_i(S,a)\) 및 \(\beta_i(S,a)\)는 입고/생성 및 소비, \(f(S,a)\)는 즉시 효용이다. 무고갈(no-underflow) 제약은 각 i에 대해 \(\beta_i(S,a)\le q_i(t)\)이다. 입고와 소비의 순서를 지키면

$$
q_i(t+1)=q_i(t)-\beta_i(S(t),a(t))+\alpha_i(S(t),a(t)).
$$

가중치 \(w_i>0\), 목표 교란 벡터 \(\theta_i\)를 사용하여

$$
L_\theta(q)=\frac12\sum_iw_i(q_i-\theta_i)^2,
$$

$$
a^*(t)\in\arg\max_a
\left[V f(S(t),a)+
\sum_iw_i(q_i(t)-\theta_i)(\beta_i-\alpha_i)\right].
$$

여기서 \(V>0\)은 효용 대비 재고 압력의 절충 파라미터다. 비용 \(g=-f\)를 사용할 때는 \(-Vg\)로 바꾼다. 정상 입력을 늘리거나 줄일 수 있는 정책은 목표 재고보다 부족하면 입고를 장려하고, 초과하면 소비를 장려한다.

정리 2의 식 (45), (46)의 구조:

$$
\bar f^{PMW}\ge f^*-\frac{B+C}{V},\qquad
\bar q^{PMW}\le \frac{B+C+2V\delta_{\max}}{\eta}
+\sum_i w_i\theta_i.
$$

\(f^*\): 논문 모델의 최적 장기 평균 기대 효용, \(C\): 무고갈을 만족하는 근사 정책이 완화 최적화 점수에서 잃는 유한 상수, \(B=\delta_{\max}^2\sum_iw_i\), \(\delta_{\max}\): 유한한 슬롯별 변화량에 관한 상한, \(\eta>0\): 엄격한 용량 여유, \(\bar q\): 가중 평균 기대 큐량이다. 논문의 Condition 1과 (25) 등의 가정이 필요하다. \(\theta_i=O(V)\)이고 기타 상수가 제어될 때 \(O(1/V)\) 효용 격차와 \(O(V)\) 평균 큐량 절충을 얻는다. 구체적 구성은 비순환 처리 구조 등을 사용한다. 순환 트럭, 긴 비선점 투어, 강제 수요, 납기 상태를 포함하는 TAKT에서 동일 상수와 정리를 그대로 쓸 수 있다는 증거는 not found.

또 다른 직접적인 제조 적용: Michael J. Neely, Longbo Huang (2010), Dynamic Product Assembly and Inventory Control for Maximum Profit, 49th IEEE Conference on Decision and Control. 저자 공개 논문 https://ee.usc.edu/stochastic-nets/docs/inventory-cdc2010.pdf ; 상세 저자 원고 https://arxiv.org/pdf/1004.0479 . 여러 원재료가 여러 제품 BOM으로 변환되는 제조 시스템의 구매·판매 가격 제어를 연구하며 목표 재고 중심의 제어로 시간평균 이익과 버퍼 크기의 절충을 제시한다. TAKT는 가격에 따라 수요를 억제할 수 없으므로 이러한 제어 가능성을 동일하게 가정하면 안 된다.

### 3.4 다자 매칭·가상 큐·기다림

Itai Gurvich, Amy Ward (2014), On the Dynamic Control of Matching Queues, Stochastic Systems 4(2), 479–523. https://doi.org/10.1287/13-SSY097 ; 원문 https://pubsonline.informs.org/doi/epdf/10.1287/13-SSY097

매칭 행렬 \(M\)의 각 열을 한 조립/매칭 방식의 투입 수량이라고 하면, 누적 매칭 \(N(t)\), 누적 도착 \(A(t)\)에 대해

$$
Q(t)=Q(0)+A(t)-MN(t)\ge0.
$$

\(Y\)의 열들이 \(Y^\top M=0\)을 만족하는 불균형 공간 기저라면

$$
S(t)=Y^\top[Q(0)+A(t)]=Y^\top Q(t).
$$

따라서 누가 매칭 결정을 내리더라도 이 불균형은 물리 매칭으로 제거할 수 없다. 순간 보유비 하한은

$$
\min_{q\ge0}\{C(q):Y^\top q=S(t)\},
$$

유한 기간 목적은 \(\int_0^u C(Q(t))dt\)이다. 이 하한을 모든 문제에서 실현할 수 있는 것은 아니며 dedicated-item 조건과 큰 도착률 스케일에서 저자들의 discrete-review 정책이 하한에 접근한다. 실제 트럭 이동과 조립 소요시간을 추가한 하한은 별도 문제다.

Mohammadreza Nazari, Alexander L. Stolyar (2019), Reward Maximization in General Dynamic Matching Systems, Queueing Systems 91, 143–170. https://doi.org/10.1007/s11134-018-9593-y ; https://arxiv.org/pdf/1608.01646 . 이들은 물리 큐 대신 음수가 될 수 있는 가상 큐를 제어하고, 선택된 가상 매칭을 실제 투입물이 모인 뒤 실행하는 방식을 제안한다. 도착률을 사전에 알지 않고 장기 보상을 점근적으로 최대화하는 조건부 정리가 있다. TAKT에서 가상 예약은 실제 출고가 아니며 보류된 매칭을 취소·정정할 때 중복 약속이 발생하지 않게 해야 한다. 본 연구에서는 이를 운영 설계의 참고로 두고 초기 배차 실험에 전체 가상 시스템을 도입하지 않는다.

### 3.5 비용 및 자원 전환

Michael J. Neely의 drift-plus-penalty 계열에서 비용은 안정화 목적에 별도 항으로 들어간다. PMW 연구의 일반 표현이 그 예다. https://arxiv.org/pdf/1010.1862

G. Celik, S. C. Borst, P. A. Whiting, E. Modiano (2016), Dynamic Scheduling with Reconfiguration Delays, Queueing Systems 83, 87–129. https://doi.org/10.1007/s11134-016-9471-4 ; 저자 최종 원고 및 이용조건 https://dspace.mit.edu/entities/publication/8a3b7a31-a826-41d1-ba21-56272d36cd3b . 전환 지연이 있는 스케줄에서 매 시점 새 최댓값을 선택하는 방식이 처리량 최적성을 잃을 수 있음을 보이며 일정 기준까지 기존 스케줄을 유지하는 적응형 정책을 분석한다.

Chang-Heng Wang, Tara Javidi (2017), Adaptive Policies for Scheduling With Reconfiguration Delay: An End-to-End Solution for All-Optical Data Centers, IEEE/ACM Transactions on Networking 25(3), 1555–1568. https://doi.org/10.1109/TNET.2016.2644617 ; https://arxiv.org/abs/1511.03417 . 이 연구의 적응형 최대 가중치는 특정 통신 스위치의 재설정 지연을 다룬다. 트럭에는 이동시간, 도크, 운전·휴식 상태와 임무 수행이 있으므로 이미 출발한 투어는 강제 재할당하지 않고 유휴 또는 적법한 변경 지점에서만 재계획하는 원칙을 적용하는 것이 타당하다(제안). 해당 논문이 자동차 트럭의 안정성을 증명한 것은 아니다.

## 4. 보완성 및 자원 공유에서 발생하는 실패

### 4.1 명시적 논문 반례: 조립 입력 고갈로 인한 EAA 실패

Dai–Lin (2005) §6.2, Fig. 1은 5개 버퍼와 입력·서비스 활동을 가진 예를 제시한다. 정적 용량 계획에 \(\rho=1/2\)인 해가 있고, 안정적인 다른 할당 정책도 존재하나 최대 압력 정책군은 해당 초기조건에서 안정화하지 못한다. 최대 압력이 요구하는 활동의 입력이 번갈아 비면서 실행 가능하지 않고, 특정 버퍼 3이 처리되지 않는다. 따라서 50% 용량 여유에 해당하는 정적 계획을 가지고도 해당 정책이 실패한다. 저자들은 §6.2에서 가중·교란 최대 압력 형태까지 고려한다. 출처: https://www.isye.gatech.edu/~dai/publications/daiLin05.pdf (pp. 204–205).

TAKT에서의 의미: A가 충분하고 B가 없어 조립하지 못할 때 큰 A 큐를 추가 배송하는 방식은 실행 가능한 조립 배치를 증가시키지 못할 수 있다. 전체 투입의 균형과 함께 가용성을 봐야 한다. 아래 예는 이 현상을 보여주는 별도 합성 사례이지 원 논문의 Fig. 1을 재현한 수치가 아니다.

### 4.2 비선점·자원 비분할

같은 논문의 §7–8, Fig. 2–3에는 자원 분할 가능성을 바꾸면 용량영역이 달라지는 사례와 비선점 최대 압력 정책이 실패하는 사례가 있다. §8의 예에서는 정적 계획 \(\rho=11/12\), 선점 허용 시 EAA 만족에도 비선점 정책에서 버퍼 2의 출발률은 1/2, 도착률은 2/3으로 불안정하다. 출처: https://www.isye.gatech.edu/~dai/publications/daiLin05.pdf (pp. 205–207).

트럭이 동시에 두 투어를 할 수 없다는 점뿐 아니라 이미 적재해 출발한 트럭의 미래 사용 가능 상태가 현재 행동에 종속된다는 점이 중요하다. 따라서 매 틱의 0/1 차량 매칭만으로 원문의 비선점 보장을 주장할 수 없다. 대안은 명시적 시간 확장 투어 모델과 검증된 실행기다(제안).

### 4.3 조립이 없어도 출발 큐만 보는 MaxWeight는 실패

Maury Bramson, Bernardo D’Auria, Neil Walton (2021), Stability and Instability of the MaxWeight Policy, Mathematics of Operations Research 46(4), 1611–1638. https://doi.org/10.1287/moor.2020.1106 ; 저자 원고 https://arxiv.org/pdf/1909.10825 .

Theorem 1의 스위치망에서는 두 구성요소에 각각 J개의 외생 유입 큐 및 하나의 내부 유입 큐가 있다. 각 구성요소에서 내부 큐 하나를 서비스하거나 외생 큐들을 최대 \(\nu\)단위 서비스하는 제약이 있다. 외생 유입 총률 \(a\)와 서비스 배율 \(\nu\)를 사용한 부하 조건은

$$
r_\rho=a(1+1/\nu)<1.
$$

논문에 기재된 구체적 반례 \(a=7/12,\nu=6,J=30\)는 이 조건을 만족한다. 계산하면 \(r_\rho=49/72\approx0.68056\)이다. 그럼에도 출발 큐량만 가중하는 MaxWeight는 transient이다. 논문 Fig. 2의 초기조건은 \(Q_{A0}(0)=1722\), 나머지 0이다. 다른 조건의 가중 정책 \(\max_{\sigma\in\mathcal S}\sum_j Q_j\sigma_j/\rho_j\)는 논문의 단일 클래스 switched network에서 안정성을 얻지만 \(\rho_j\)를 알아야 한다. 이 결과는 조립 하이퍼엣지·차량 순환에 대한 해결책이 아니라, 일반 MaxWeight와 Backpressure를 같은 것으로 간주하면 안 된다는 추가 근거다.

### 4.4 단순 매칭과 다자 조립의 차이

Jean Mairesse, Pascal Moyal (2016), Stability of the Stochastic Matching Model, Journal of Applied Probability. https://arxiv.org/abs/1404.6677 ; 학술지 레코드 https://www.cambridge.org/core/journals/journal-of-applied-probability/article/abs/stability-of-the-stochastic-matching-model/0A7064995A1A9EDE90512984B4BC4E73 .

일반 그래프에서 도착 품목이 두 개씩 즉시 매칭되어 함께 떠나는 모델에 대해, 독립집합 \(I\)의 도착률 합은 그 이웃집합 \(N(I)\)의 합보다 작아야 한다는 자연스러운 필요조건 NCOND를 사용한다.

$$
\lambda(I)<\lambda(N(I))\quad\text{for every nonempty independent set }I.
$$

이것은 독립 도착 품목들의 일대일 소멸 모델에 대한 조건이지 생산량·트럭·외부 소비가 있는 공급망의 용량 공식이 아니다.

Pascal Moyal, Ohad Perry (2017), On the Instability of Matching Queues, Annals of Applied Probability 27(6), 3385–3434. https://doi.org/10.1214/17-AAP1283 ; https://arxiv.org/abs/1511.04282 . 특정 그래프에는 NCOND 충족에도 우선순위 등의 매칭 정책이 불안정해지는 경우가 있다. 따라서 실행 가능한 첫 매칭을 항상 수행하는 정책을 당연히 안정적인 것으로 간주할 수 없다.

Matthieu Jonckheere, Pascal Moyal, Claudia Ramírez, Nahuel Soprano-Loto (2022 온라인 공개), Generalized Max-Weight Policies in Stochastic Matching, Stochastic Systems. https://doi.org/10.1287/stsy.2022.0098 . Poisson 품목 도착과 일부 품목의 이탈을 포함하는 그래프형 매칭의 일반화 MaxWeight에는 안정성과 정상 큐량에 관한 조건부 결과가 있다. 이는 앞 반례를 반박하는 것이 아니라 정책과 가정이 다르다는 뜻이다.

다자 하이퍼그래프에 관한 최신 참고문헌으로 Fabien Mathieu (2026), Online Stochastic Matchings: Stability on Hypergraphs, arXiv:2607.18935가 있다. https://arxiv.org/abs/2607.18935 . 원문 전체 검증에 실패했으므로 초록에 보고된 도착률 콘 및 가상 큐 정책, 탐욕 정책 실패 주장은 후속 확인 대상이며 본 보고서의 채택 근거 정리에는 넣지 않는다. 동료 심사 확정 여부: not found.

### 4.5 두 독립 품목의 균형만으로 안정성을 주장할 수 없다

Gurvich–Ward (2014)의 두 품목 예에서 매칭 시 양쪽에서 1개씩 제거한다면

$$
Q_A(t)-Q_B(t)=Q_A(0)-Q_B(0)+A_A(t)-A_B(t).
$$

평균 도착률이 다르면 불균형의 선형 증가가 가능하고, 독립 확률 도착이 동일 평균이어도 불균형 과정은 null recurrent일 수 있다. 공급 제어·폐기·대체품·외부 소비 등이 있는 공장의 재고 정책은 이 차이를 제어할 수 있지만, 무조건 같은 수량의 평균 공급을 넣는 것만으로 정리의 충분조건을 충족했다고 보면 안 된다. https://pubsonline.informs.org/doi/epdf/10.1287/13-SSY097

### 4.6 중량·희소부품·단위 오류 — 프로젝트 제안

부품의 물리 수량이 제품마다 다르므로 \(10,000\)개의 나사와 \(100\)개의 모듈을 단순히 같은 압력으로 비교하면 나사 쪽에 유리한 스케일링이 될 수 있다. BOM 환산 배치 수, 비용 가중치 또는 검증한 목표 재고를 사용하되 물량 단위 변환을 명시한다. 상류의 수송 가치가 여러 공장을 거쳐 나타나는 경우 바로 다음 버퍼의 압력만으로는 최종 비용 기여를 재현하지 못할 수 있다. 이 단락은 모델상 추론이며 외부 자동차 판별 실증 수치 not found. 모델 근거: https://doi.org/10.1287/opre.1040.0170 ; https://arxiv.org/pdf/1010.1862

## 5. (c) 문헌의 수치·범위·전이 가능성

문헌에서 명시적으로 기재된 수치만 기록한다. 그래프에서 눈대중으로 좌표를 읽지 않았고, 이론상 상수 미확정치를 실제 공장 추정치로 바꾸지 않는다.

| 출처·실험 조건 | 보고 수치 또는 수식 | 무엇이 전이 가능한가 | 출처 URL |
|---|---|---|---|
| Dai–Lin (2005), §6.2, 조립형 EAA 실패 사례 | \(\rho=1/2\)인 정적 해에도 최대 압력 실패 | 자원 총량만으로 안정성을 판단할 수 없다는 반례. 수치 자체를 트럭 적정부하로 전이 금지 | https://www.isye.gatech.edu/~dai/publications/daiLin05.pdf |
| Dai–Lin (2005), §8 비선점 사례 | \(\rho=11/12\), 문제 버퍼의 서비스 1/2 대 도착 2/3 | 비선점 활동의 구조를 별도 시험할 근거 | https://www.isye.gatech.edu/~dai/publications/daiLin05.pdf |
| Bramson et al. (2021), Fig. 1–2 | \(a=7/12,\nu=6,J=30\), 초기 내부 큐 1722. 부하 \(49/72\)는 계산치 | 출발 큐형 MaxWeight 불안정 단위시험. 실제 물류 성능과는 별개 | https://arxiv.org/pdf/1909.10825 |
| Huang–Neely (2011), §VIII에 대응하는 공개 원고 | \(V\in\{5,7,10,15,20,50,100\}\), \(\theta=6V\), 각 5,000,000 슬롯 | 파라미터 스윕을 재현할 수 있음. 물류의 V 절대값은 단위·보상·용량과 달라 전이 불가 | https://arxiv.org/pdf/1010.1862 |
| 동일 PMW 합성 실험 | 입력 공급 0 또는 2가 각각 확률 1/2, 내부 처리 비용 1 또는 10(확률 0.3/0.7), 출력 단가 1 또는 3(0.6/0.4); 투입 큐별 1 소비, 2 산출, 처리기 간 충돌 없음 | BOM 무고갈 제어를 실험적으로 비교. 공유 트럭 실험과 달리 처리기가 동시에 작동 가능 | https://arxiv.org/pdf/1010.1862 |
| Stai et al. (2023), SMAP, 합성 화물망 | 링크 용량 5 packet/step; 독립 소스; 긴급 5 대 일반 11개 흐름에서 거의 0 지연 및 100% 처리율 보고. 긴급 10·일반 11개 흐름에서 소스 발생 확률 0.8 초과 시 긴급 지연이 일반 지연보다 커지는 경우 보고 | 우선순위 부여가 모든 부하에서 긴급 납기를 보장하지 않는다는 관찰. packet 처리율은 TAKT 작지 정시율과 다름 | https://doi.org/10.1109/SMAP59435.2023.10255185 ; https://www.researchgate.net/publication/374206025_A_Backpressure-Based_Algorithm_for_Optimal_Scheduling_in_Freight_Management_Systems |
| Stai et al. (2024), BPLS | 저자 소속기관의 공개 초록에 기존 BP 대비 최대 100배 이상 개선 보고 | 지표·분모·실험 조건별 정확한 배수는 본 조사에서 2024 본문 접근 실패로 not found. 총비용 절감률이나 OTIF로 해석 금지 | https://doi.org/10.1109/ACCESS.2024.3452276 ; https://isdlab.di.ionio.gr/publication/a-scalable-and-efficient-backpressure-based-scheduling-framework-for-supply-chain-networks/ |
| Florian Klug (2022 권호, 2021 온라인), 남독일 자동차 JIS 사례 | 공급업체와 조립 공장 18 km; 평균 15분마다 15좌석 세트 FTL; 3교대 주 6일 | 근거리 동기화 수송과 적은 완충재고를 가진 사례. TAKT 전 판의 보정값이나 MaxWeight 성능 증거 아님 | https://doi.org/10.1007/s11573-021-01049-6 |

추가 수치: 자동차 OEM 인바운드에서 Backpressure 도입에 따른 정지비 %, 지각비 %, 총비용 %, OTIF %p, 트럭 수 절감 %, V의 최적 범위, 안전재고 최적 일수 — **not found**. 위 조건들과 동일한 BMW·Škoda·Toyota·Hyundai 실제 공개 페어 실험도 **not found**.

Huang–Neely 실험의 500만 슬롯은 TAKT Leipzig의 24,780틱보다 훨씬 긴 순서의 실험이다. 시간 단위가 같다고 가정할 수도 없다. 이 연구가 보고한 효용-재고 절충은 유한 장부에 대한 직접적인 수치 예측이 아니다.

### 5.1 공급망 직접 적용 논문

Eleni Stai, Vasileios Karyotis, Panos E. Kourouthanassis (2024), A Scalable and Efficient Backpressure-Based Scheduling Framework for Supply Chain Networks, IEEE Access 12, 122047–122060. DOI https://doi.org/10.1109/ACCESS.2024.3452276 ; 연구실 공식 소개 https://isdlab.di.ionio.gr/publication/a-scalable-and-efficient-backpressure-based-scheduling-framework-for-supply-chain-networks/

BPLS는 화물의 공동 경로·스케줄 선택에 Backpressure와 최대 가중 매칭을 결합하고 저장공간·운송수단 용량과 가변 가용성을 압력 함수에 반영하는 적용 연구다. 저자 측 초록은 운영 정보시스템에서의 구현 및 이해관계자 평가도 보고한다. 단, 2024 본문을 DOI 경로에서 직접 열지 못했으므로 세부 식, 알고리즘 번호, 수치표, 실제 운송기간, 현장 데이터 접근조건은 **not found**. 이를 독립된 자동차 운송 실증 결과라고 주장하지 않는다.

선행 원문을 확인한 연구: Eleni Stai, Vasileios Karyotis, Panos Kourouthanasis, Phivos Mylonas (2023), A Backpressure-Based Algorithm for Optimal Scheduling in Freight Management Systems, 18th International Workshop on Semantic and Social Media Adaptation & Personalization (SMAP). https://doi.org/10.1109/SMAP59435.2023.10255185 ; 저자 업로드 본문 https://www.researchgate.net/publication/374206025_A_Backpressure-Based_Algorithm_for_Optimal_Scheduling_in_Freight_Management_Systems . 비교에서는 일반/긴급 화물 흐름을 가정하고, 평균 지연, 평균 큐 점유량, 생산 화물 대비 처리량을 계측한다. 미처리 화물도 평균 지연 정의에 포함한다고 명시한다. 여기서 분석 대상은 운송 화물 자체이며 여러 부품이 같은 BOM을 충족해야 시작되는 생산 활동까지 포함한 TAKT 모델의 전체 상태는 아니다.

## 6. (d) 공개 데이터·벤치마크·오픈소스

| 자원 | 사용 가능 범위·검증 상태 | 접근·이용조건 | URL |
|---|---|---|---|
| Stochastic Network Control (SNC) toolbox | 확률적 큐·처리 네트워크 환경, MaxWeight·BackPressure 기준 알고리즘, 예제 및 비교 실행기 | 공개 GitHub, Apache-2.0 표시 확인. 설치·소스 실행은 하지 않음 | https://github.com/stochasticnetworkcontrol/snc |
| Dai–Lin 논문 §6.2·§7–8 | 반례 구성과 정적계획 데이터. 수식을 독자 구현해 단위시험 가능 | 저자 공개 PDF; INFORMS 저작권. PDF 공개 열람과 소스 재배포 허가는 다름 | https://www.isye.gatech.edu/~dai/publications/daiLin05.pdf |
| Bramson et al. (2021) | Fig. 1–2와 Theorem 1의 파라미터로 스위치망 합성 시험 | arXiv 공개 읽기. 저자 코드/난수 원본·재현 실행파일 not found | https://arxiv.org/abs/1909.10825 |
| Huang–Neely PMW | Fig. 2–4 및 §VIII에 구성·파라미터가 있어 합성 시험 설계 가능 | 공개 arXiv 논문; 시뮬레이션 원본 코드·시드 및 원시 수치표 not found | https://arxiv.org/abs/1010.1862 |
| Gurvich–Ward 매칭 큐 | 불균형 하한, 조건부 discrete-review 정책 | 논문 공개 열람 경로, 범용 구현 라이선스는 not found | https://pubsonline.informs.org/doi/epdf/10.1287/13-SSY097 |
| Stai et al. BPLS | 화물 배차 연구, 2023 원문 및 2024 공식 초록 | 2024 IEEE Access 논문 정보. 실제 구현 공개 Git, 원시 실험 데이터, 데이터 라이선스 not found | https://doi.org/10.1109/ACCESS.2024.3452276 |
| Klug 자동차 JIS 연구 | 좌석세트 전달 간격 및 사례 구조 | Springer 오픈액세스 원문; 개별 OEM 로그 및 원시 운송 이벤트 not found | https://link.springer.com/article/10.1007/s11573-021-01049-6 |
| TAKT 내부 판들 | 동일 시드로 정책 간 비교 가능하다는 프로젝트 설명 | 프로젝트 자체 자산. 외부 공개 접근 URL·라이선스 not found | not found |

SNC 저장소 README에서 예제 환경으로 simple_reentrant_line을 사용하고 maxweight 에이전트를 동일 실험에서 비교하는 실행 명령을 제공한다. 문서에 맞춰 설치한 뒤 경로를 실제 구성으로 대체한다(명령의 실행 성공 여부는 확인하지 않음).

    python snc/simulation/validation_script.py -ns 2000 --discount_factor 0.99999 --seed 0 --agents "bs_hedgehog maxweight" -hhp "/path_to_file/hedgehog.json" -mwp "/path_to_file/maxweight.json" --env_name "simple_reentrant_line" -ep "/path_to_file/simple_reentrant_line.json"

출처: https://github.com/stochasticnetworkcontrol/snc . SNC의 명명에서는 BackPressure와 비용 가중 MaxWeight를 구분하는 방식이 사용되므로 다른 논문의 명명과 비교할 때 목적함수를 직접 확인해야 한다.

자동차 OEM 실제 데이터로 검증하는 데 필요한 스키마: 품목별 BOM·제품별 발행/납기·운송 출발/도착/도크 기록·트럭 위치/용량·완료시각·라인 자재 정지 원인·예약 및 재고. 이 모든 것을 공통 ID 및 시간축으로 연결한 공개 BMW Leipzig/Regensburg·Škoda·Mikawa·Asan·Spartanburg 데이터: **not found**. 따라서 모사판의 성능을 실공장 개선률로 광고하지 않는다.

## 7. TAKT용 세부 알고리즘 제안

이 절의 구체적인 점수·정규화·시험 계약은 문헌을 바탕으로 본 연구에서 새로 설계한 것이며 검증된 정리로 분류하지 않는다.

### 7.1 P0/P1/P2: 기준과 압력의 분리

P0: 현행 봉인 배차(투어 묶음 및 보충 랭킹). 기존 판정 계약과 동일한 입력·출력·시간순서·행동 생성기를 유지한다.

P1: raw differential Backpressure. 물리 품목별 버퍼 또는 수송 대기 큐의 기존 단위로

$$
W_a^{BP}=\sum_{(p,q,i)\in a}l_{apqi}(Q_{pi}-Q_{qi})
$$

를 구한다. \(l_{apqi}\)는 투어가 실제 옮길 품목 수량, \(Q\)는 비교 전 명시적으로 정의한 버퍼 종류다. 물리 재고형과 수송대기형을 동일 결과로 합치지 않는다. 운행 중인 운송 물량은 실제 상태에서는 transit으로 기록한다. 이 점수는 투어 완료 시 변화를 당장 계산한 기준선일 뿐 실제 시점 상태를 바꾸지 않는다. 공동 투어 배치는 \(\max_{x\in\mathcal A}\sum_ax_aW_a^{BP}\)로 결정한다.

P2: PMW-inspired inventory pressure. 보충 목표 \(S_{pi}\), 확약 도착·예약을 반영한 재고 위치 \(IP_{pi}=I_{pi}^{free}+Y_{pi}\)를 사용한다. 다음은 원 논문의 정리가 아니라 운송 후보용 근사 구현이다.

$$
z_{pi}=w_{pi}(IP_{pi}-S_{pi}),\qquad
W_a^{P2}=\sum_{pqi}l_{apqi}(z_{pi}-z_{qi})-V_c c_a.
$$

- \(S_{pi}\): 목표 수량(개); 판별 조정은 개발판에서만.
- \(w_{pi}>0\): 수량 환산 또는 정규화 가중치. 예를 들어 고정 참조 배치량 \(s_{pi}^{ref}>0\)로 나누어 비용 단위를 일치시킬 수 있도록 설계한다.
- \(V_c\): 비용 항의 크기를 맞추는 파라미터(압력 단위/장부 비용 단위).
- \(Y\): 같은 확정 입고를 여러 후보에 중복 반영하지 않는다. 이미 확약한 출고 차감과 transit 입고 집계의 보존성을 검증한다.

목표 재고에 의한 pressure 사용 근거 https://arxiv.org/pdf/1010.1862 ; https://arxiv.org/pdf/1004.0479 . 이 방식에 원문 PMW라는 이름을 그대로 부여하지 않고 PMW-inspired라고 기록한다.

### 7.2 P3: 조립 완결을 고려하는 압력 및 공동 배차

제품 r만 소비하는 경우, 공장 p에서 실제로 즉시 사용할 수 있는 배치 수는

$$
K_{pr}(I)=\min_{i:b_{ri}>0}\left\lfloor I_{pi}^{free}/b_{ri}\right\rfloor.
$$

수요가 N배치만큼 있을 때 실제 유용 배치수는 \(\min(N,K)\)다. 여러 제품이 같은 부품을 공유하면 단순히 각 K를 합하면 재고 중복 할당이 된다. 공동 할당은 정수 변수 \(y_{pr}\)를 사용하여 \(\sum_r b_{ri}y_{pr}\le I_{pi}^{free}\)로 제한한다.

공동 선택된 투어 집합 \(x\)의 예측 경로에서, 후보 도착시점별 예약/소비를 반영하고 다음을 계산한다.

$$
J(x)=\sum_a x_aW_a^{P2}
+\gamma\left[\Phi(\widehat S_{t+h}^{x})-\Phi(\widehat S_{t+h}^{hold})\right].
$$

\(\widehat S\)는 상태 예측(가상 복제본), \(\Phi\)는 일정한 공개 규칙으로 계산한 납기·자재 완결 이익, \(h\)는 예측 길이(tick), \(\gamma\)는 압력과 완결 가치의 단위 환산 계수다. 예를 들어 미래 작지별로 BOM을 순서대로 배분하여 예상 기한 내 시작 배치 수에 공장별 정지비·납기 가중치를 곱한다. 이때 같은 배치를 여러 투어에 각각 귀속하지 않는다. \(\Phi\)가 비가산이므로 단순히 투어별 점수를 더한 최댓값으로 해결하지 않고 공동 제약/예측으로 계산한다. 가상 예약된 부품이 아직 오지 않았으면 실제 조립 시작은 금지한다.

문헌의 보완성·불균형·목표 재고 근거: https://www.isye.gatech.edu/~dai/publications/daiLin05.pdf ; https://doi.org/10.1287/13-SSY097 ; https://arxiv.org/abs/1608.01646 .

### 7.3 P4: 유한 기간 반사실 장부 차이(프로젝트 내부 제안의 비교 팔)

현재 프로젝트에서 제안된 do-vs-hold 점수를 같은 검증에 포함한다. 후보 공동 투어를 실행하는 예측과 잠시 보류하는 예측의 나머지 정책, 초기상태, 공개 미래분포를 동일하게 둔다.

$$
W^{ledger}(x)=
\mathbb E\left[
C_{\mathrm{idle+late}}^{hold}(t,t+h)-C_{\mathrm{idle+late}}^x(t,t+h)
-\Delta C_{\mathrm{other}}^x(t,t+h)
\mid \mathcal F_t
\right].
$$

\(\Delta C_{\mathrm{other}}^x=C_{\mathrm{other}}^x-C_{\mathrm{other}}^{hold}\), 모두 비용 단위다. h가 너무 짧으면 상류의 지연된 이익이나 두 트럭이 함께 완결하는 이익을 못 볼 수 있다. h는 개발판에서 후보 최대 예정 도착과 후속 공정의 범위를 고려해 사전 결정하고 held-out에서는 동결한다. 상태 재시뮬레이션에서 실제 미래 난수 스트림을 미리 노출시키지 않는다. 기존 상태 저장·복구 및 부분 분기 기능에 관한 정보는 프로젝트 내부 설명(공개 URL not found)이고 본 연구는 이를 실험에서 검증하지 않았다.

권장 운영: 먼저 P0/P1/P2, 이후 보완성 P3, 최종 비교 P4. P2와 P3의 차이는 조립 완결 항만 되도록 유지하며, P3의 추가 비용 항을 포함한 전체 정의를 사전 고정한다.

### 7.4 점수/트럭시간과 공동 최적화

투어당 점수 \(W_a\)가 양수라고 해서 서로 다른 점유시간을 가진 투어를 항상 큰 W부터 선택하는 것이 최선이라는 보장은 없다. 반대로 \(W_a/\tau_a\)만 사용하는 탐욕도 공동 자원 할당의 최적해를 일반적으로 보장하지 않는다. 비율을 곧바로 목적함수로 바꾸는 대신 비교 팔에서 그 영향을 검증한다.

시간확장 표현의 예:

$$
\max_x \sum_a x_a W_a-\sum_{v,k}\pi_{vk}\sum_a \mathbf1_{\{a\ uses\ v,k\}}x_a
$$

$$
\sum_a \mathbf1_{\{a\ uses\ v,k\}}x_a\le1
\quad\forall v,k.
$$

\(\pi_{vk}\)는 시점별 차량 점유의 기회비용 후보(압력 단위/truck-tick); 이미 \(W_a\)에 동일 비용을 포함했다면 중복 차감하지 않는다. 시작/종료 위치 연속성과 도크·품목 재고·운행 가능성도 만족해야 한다. 같은 차량에서 장래 후보가 여러 개이면 앞 후보가 만드는 종료 위치·시간과 후속 후보의 시작 조건이 맞아야 한다. 이 최적화는 차량 배차용 제안이다. 관련 이론의 공유 자원·비선점·전환 지연 근거: https://doi.org/10.1287/opre.1040.0170 ; https://doi.org/10.1007/s11134-016-9471-4

## 8. (e) 재현 시험: 단위시험 → 실판 paired 비교 → 반증

### 8.1 시험 0: 재고 차압의 실패를 가시화

합성 fixture T0. 아래 값은 문헌 계측이 아닌 본 연구의 단위시험 설정이다.

- 허브 H, 조립 공장 P, 공급 품목 A/B, 한 제품 r의 BOM A=1, B=1. 작지 1배치가 t=0에 발행, 납기 3틱, 공정 1틱.
- t=0에 P의 A=1, B=0. H의 A=10, B=1. 한 유휴 트럭의 탑재량 1개, 왕복 중 배달까지 1틱. 출발 직후 물량은 transit, t=1의 입고 이벤트 다음 생산 시작을 허용한다.
- 두 후보 비용 및 도착시간이 동일하고, 허브 재고가 허용하는 양은 한 개씩. 순수 물리 차압은 A=9, B=1. A를 배송해도 조립은 시작할 수 없다. B를 배송하면 \(K:0\to1\).

기대 결과: P1은 A를 우선할 수 있다는 의도된 실패를 보여야 하고, 조립 완결을 정확히 반영하는 P3의 \(\Delta K\) 또는 P4의 장부 감소는 B를 우선한다. P3의 혼합 가중치가 P1을 덮지 못하면 그 설정은 fixture에서 불합격이다. 원문 조립 가용성 반례의 동기: https://www.isye.gatech.edu/~dai/publications/daiLin05.pdf

### 8.2 시험 1: 한 배송만 보면 가치가 없는 보완성

합성 fixture T1:

- 조립 공장 P의 재고 A=B=0, BOM 각 1, 수요 1배치, 정지 비용 100 비용단위/tick, 제품 배치시간 1틱.
- 독립 차량 2대가 각각 A 1개 또는 B 1개를 같은 시각 t=1에 배송할 수 있다. 두 배송의 비용은 각각 1. 가용 차량 2대를 공동 선택할 수 있다.
- 별도 후보는 비긴급 저장 작업으로 비용상 순이익 2라고 부여한다(합성 점수이며 실제 장부 아님).
- t=1에 두 부품이 동시에 들어오면 t=1 시작 가능, t=2 완료. 각각 하나만 들어올 때는 t=1에 시작 불가능. 단일 후보만 평가하는 방식은 \(\Delta K(A)=\Delta K(B)=0\)으로 공동 가치가 보이지 않는다.
- \(K(A+B)-K(0)=1\)이며, 공동 투어 선택은 B가 없을 때 A의 증가가 납기 성과에 기여한다고 이중 집계해서는 안 된다.

검증: 단순 1-candidate 탐욕, 조립 완결 점수의 가산 근사, 실제 공동 선택의 순위·완료·정지 장부를 기록한다. 적법한 공동 선택을 제공했는데 P3/P4가 둘을 모두 선택하지 못하면 보완성 처리 구현을 반증한다. 근거 https://doi.org/10.1287/13-SSY097 ; https://arxiv.org/abs/1608.01646 .

### 8.3 시험 2: 동적 불안정성과 비선점

T2a: Dai–Lin §6.2의 Fig. 1 원문을 따라 5개 버퍼, 입력 이벤트 위상, 활동별 소비량과 서비스율을 그대로 전사하고 정적 LP 해 \(\rho=1/2\) 및 원문에 명시된 안정적 배치를 재현한다. \(Z_3\)가 증가하는지 비교한다. 정확한 Fig. 1 원본 이미지 스크린샷 요청이 실패했으므로 본 보고서의 재현 기준은 해당 원문의 텍스트·행렬 및 저자 PDF이며 숫자를 추가 추정하지 않는다. https://www.isye.gatech.edu/~dai/publications/daiLin05.pdf

T2b: Bramson et al. Fig. 1의 두 구성요소 A/B, J=30, \(\nu=6,a=7/12\)로 생성한다. 각 외부 큐의 평균 도착률 a/J, 외부 큐 서비스 후 상대 구성요소의 내부 큐로 이동한다. 구성요소 k마다 \(\sigma_{k0}+\sum_{j=1}^J\sigma_{kj}/\nu\le1\), 정수 서비스 벡터와 논문의 사건 순서를 사용한다. \(Q_{A0}(0)=1722\)로 두고 원 논문 무가중 정책과 \(Q_j/\rho_j\) 정책을 동일 도착에 비교한다. 논문 Fig. 2의 정확한 난수 시드 및 원시 로그는 not found; 재현은 동일 모형의 독립 시드로 진행한다. https://arxiv.org/pdf/1909.10825

T2c: 하나의 차량에 두 임무가 경합하는 합성 사건에서 진행 중 임무를 재배치할 수 없게 한다. 남은 차량시간·출발 위치·도크가 서로 다른 후보 및 휴식 경계에 걸린 후보를 포함한다. 모든 시점에서 적재량, 차량당 동시 임무수, 법규 상태 및 재고가 유효해야 한다. 새 압력 정책의 행동 제안 중 불법 행동이 실제 적용되거나 예약 부품 중복 소비가 있으면 즉시 실패 판정이다. 근거 https://doi.org/10.1007/s11134-016-9471-4 .

### 8.4 시험 3: 개발판과 봉인 held-out

아래 설정은 실행 결과가 아닌 권고 시험 계획이다. 사용자가 확정한 기존 판정 계약이 있다면 그것을 우선하고 다음 수치들은 실행 전 승인·고정한다.

| 구분 | 판·시드 | 사용 목적 |
|---|---|---|
| 개발 | EU-LEIPZIG, seed 1001–1015 (15짝 제안) | 점수 정규화, 목표 재고/예측 기간 및 solver time budget 설정, 버그 수정 |
| 주판 봉인 확인 | EU-LEIPZIG, seed 2001–2030 (30짝 제안) | 새로운 시드에서 성능·비용 검정 |
| 구조 held-out | Hyundai Asan, seed 3001–3030 (30짝 제안) | 판 변경 시 재튜닝 없이 전이 평가 |
| 추가 외부검증 후보 | Škoda, Mikawa, Spartanburg; 사전 고정한 별도 시드 | 추가 자료 확보시 교차 구조 검증; Asan과 섞어 평균으로 실패를 숨기지 않음 |
| 스트레스 | 개발판과 held-out의 별도 봉인 시드 | 결손 동시화, 장거리 공급지연, 도크 경합, 높은 차량 이용률, 낮은 완충 재고 |
| 장기 안정성 시험 | 주판과 합성 T2, 반복 수요 생성·H, 2H, 4H, 8H | 정상 부하 하에서 큐 발산 징후 및 자원 시간 평균 관찰; 경제성 판과 분리 |

15/30짝은 실제 표본분산과 최소 중요 효과를 모르는 상태에서 제안한 실험 규모이지 통계적 검정력 보장 표본수는 아니다. 검정력 계산에 필요한 분산: not found. 먼저 개발 시드에서 paired 분산을 측정하고, 봉인판을 열기 전에 목표 표본수를 정한다. 스트레스 설정은 실제 엔진의 합법적/실행 가능 수요·용량 범위 안에서 만들어야 한다. 정책은 지켜야 할 실제 수요를 삭제·미발행하거나 재고를 임의로 만들어 안정성을 보이는 것이 금지된다.

정적 계획으로 하한적인 자원부하를 계측하고, 장기 시험은 도착률이 명확하며 반복 가능한 경우에만 해석한다. 단일 틱 단면의 수치로 용량영역을 추정하지 않는다. 출처: https://doi.org/10.1287/opre.1040.0170 ; https://doi.org/10.1109/9.182479 .

### 8.5 종료 장부 보정 및 정확한 지표

원 장부에서 미완료 지각 작지는 0원이 될 수 있다는 내부 문제 제기가 있다. 따라서 비교 전 두 장부의 정의를 고정한다(프로젝트 제안).

작지 o의 종료 틱 \(C_o\), 납기 \(d_o\), 원수량 \(q_o\), 단위 지각 비용 \(k_o\) (비용/(개·tick)), 발행 틱 \(r_o\). 미완료 \(C_o=\infty\)로 정의하면 원래 비용은

$$
C_{\mathrm{late}}^{old}=\sum_{o:C_o\le T} k_oq_o[C_o-d_o]_+ .
$$

시간 T까지 실제 누적한 지각 노출량을 동일한 종료형 원수량 단위로 보정:

$$
C_{\mathrm{late}}^{accrued}(T)=
\sum_{o:r_o\le T}k_oq_o[\min(C_o,T)-\max(d_o,r_o)]_+.
$$

발행 이전 지각을 과금하지 않으며 정상 입력 \(d_o\ge r_o\)에서는 단순 \(\min(C_o,T)-d_o\)다. 위 보정은 각 오더가 완료될 때까지 원수량 전액에 지각 단가를 부과하는 현행 계약과 일관된다. 잔여수량 단위 지각비로 변경하려면 \(\sum_t k_o U_o(t)\mathbf1_{t\ge d_o}\)라는 다른 계약이 되므로 별도 민감도 분석으로만 시행한다. 원장부에 이미 닫힌 작지 비용을 기록했다면 종료시 미완료 부분만 추가해야 중복 과금이 없다.

정지비 \(C_{\mathrm{idle}}=\sum_{t=0}^{T-1}\sum_p \kappa_p(t)\mathbf1_{\{\text{수요·가용 라인·자재 미충족}\}}\), 단위 \(\kappa_p=\) 비용/tick. 자재 부족과 다른 정지 원인은 기존 원장과 동일한 판정기를 사용한다.

$$
\mathrm{OTIF}=
\frac{\#\{o:0\le d_o\le T,\ C_o\le d_o\}}{\#\{o:0\le d_o\le T\}} .
$$

판 시작 이전에 발행된 주문을 포함하는지 등 주문 집합의 경계는 기준판과 일치시킨다. 분모가 0인 판에서는 N/A로 표시한다. 완료되지 않았거나 늦게 끝난 주문은 분자에 넣지 않는다. 이는 본 프로젝트의 작지 기준 정시율 정의이며 표준 무역 OTIF 전부를 대표한다는 뜻은 아니다. 분모는 같은 시드에서 동일해야 한다.

보정 장부는 T까지의 지각만 반영하며 종료 후 예상 손실은 포함하지 않는다. 별도 동일 후속 정책으로 새 작지 유입을 차단한 drain 실험, 잔여 미완료·예상 부족량 기록을 보조 지표로 둔다. 미래 예상 가치를 실제 장부와 합산할 때는 별도 명칭을 붙인다.

함께 계측할 지표:
- 수정 총비용, 원 총비용, 개별 장부 비용과 차이.
- 정시율과 납기 집합의 크기, 종료 미완료 작지 수·수량, 종료 초과지각 노출량.
- 시간평균 및 종료 큐량, BOM별 결손 기간, ready-batch 수, 실제 조립 시작·완료량, 공장별 정지 틱.
- 차량 가동·빈 운행·도크 대기·휴식 준수, 유휴차량 0대인 틱 비율, 총 차량-틱, 경합에 따른 배차 실패.
- 후보 수, 최적화 해 및 timeout fallback, 의사결정 계산시간(실제 wall clock), 행동 가용성 위반 횟수. 미래 정보 누출 감사 결과.

장부 수식은 외부 문헌에서 자동차용 수치를 가져온 것이 아니라 프로젝트 계약의 수학적 보정 제안이다. 관련 유한 기간 비용 목적의 근거: https://doi.org/10.1287/13-SSY097 . 내부 장부의 실제 코드·미완료 과금 구현은 검증하지 않았다.

### 8.6 같은 시드와 통계 판정

Paul Glasserman, David D. Yao (1992), Some Guidelines and Guarantees for Common Random Numbers, Management Science 38(6), 884–908. https://doi.org/10.1287/mnsc.38.6.884 ; 저자 PDF https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf .

공통 난수(CRN)는 두 정책의 결과를 서로 연관시켜 차이의 분산을 줄일 수 있다. 효과가 자동 보장되지는 않는다. 정책별 이벤트 수가 달라 RNG 호출 순서가 달라지는 경우 동일한 seed 하나만으로 실제 입력의 짝이 일치하지 않을 수 있다. 외생 주문·공급·고장·교통 등 스트림을 고유 사건 키에 연결하고 정책이 선택한 내부 결과는 독립적으로 재현한다(제안). 동일 seed의 주문 ID/발행/납기/수량 해시를 비교하여 분모와 외생 입력이 맞는지 확인한다.

짝 s에서 \(D_s=(C_s^{new}-C_s^{base})/C_s^{base}\) (기준 비용 양수일 때), \(O_s=OTIF_s^{new}-OTIF_s^{base}\). 비용 변화율은 \(\bar D\cdot100\%\), OTIF 차이는 \(\bar O\cdot100\) percentage points다.

$$
\bar D=\frac1n\sum_{s=1}^nD_s,\quad
s_D^2=\frac1{n-1}\sum_s(D_s-\bar D)^2,\quad
CI_{95}=\bar D\pm t_{0.975,n-1}\frac{s_D}{\sqrt n}.
$$

OTIF도 같은 방식으로 계산한다. 기준 비용이 0인 특수 사례는 절대 비용 차이를 사용한다. 절대 차이와 상대 차이를 둘 다 공개하며 seed 하나를 관측 단위로 둔다. 단순 t 구간의 정규근사가 적절한지 개발 결과에서 확인하고, 비대칭이면 paired bootstrap 등 대체 구간을 사전 지정한다. CRN 차이 분산 공식:

$$
\operatorname{Var}(X-Y)=\operatorname{Var}(X)+\operatorname{Var}(Y)-2\operatorname{Cov}(X,Y).
$$

실험 전 다중 후보 선택 기준, 통계 지표와 허용 마진을 고정한다. 개발판에서 고른 단 하나의 후보를 봉인판의 P0와 1차 비교하고 나머지는 보조 분석으로 표기한다. 짝을 사후 제거하지 않으며 장애 실행은 사전 규칙대로 재실행하거나 실패로 남긴다.

### 8.7 무효화 조건(사전 계약 예시)

실제 프로젝트의 허용 비용 마진 \(m_C\), 허용 정시율 손실 \(m_O\)를 사용한다. 정확한 확정 마진 숫자는 제공 자료에서 확인되지 않아 **not found**. 예시로 엄격한 우월 판정은 비용 차이의 95% CI 상한 < 0, OTIF 차이의 하한 ≥ 0 및 hard constraint 위반 0이다. 실제 마진을 허용하는 계약이라면 \(U_{95}(\bar D)\le m_C\), \(L_{95}(\bar O)\ge-m_O\)로 바꾼다. 의미 있는 최소 개선폭이 따로 필요하면 봉인 전에 확정한다.

| 무효화/보류 조건 | 해석 |
|---|---|
| T0/T1에서 조립 완결 가능성을 반대로 순위화하거나 중복 계상 | 해당 P3/P4의 보완성 구현 실패 |
| 차량·도크 중복, 음수 재고, 존재하지 않는 부품으로 조립 시작, 새 법규 위반 | 구현 또는 정책 즉시 실패 |
| 같은 시드에서 외생 주문의 분모가 달라짐, 미래 실제 난수 이용 | 성능 비교 무효; 데이터·실험기 수정 후 재시험 |
| 보정 장부에서 비용 상한이 계약을 넘거나 OTIF 하한이 허용 손실 미만 | 채택 불가; 특히 held-out 단독 실패를 평균으로 은폐 금지 |
| 미완료 작지가 증가하거나 원 장부에서만 경제성 개선 | 종료효과·정지 장부 역전 의심; 채택 보류 또는 기존 계약상 실패 |
| 통제군은 안정적인 용량 내부 합성/장기 사례에서 후보의 큐가 선형 발산하고 재현 | 해당 사례에 대한 안정성 주장 반증 |
| 우월·열등이 모두 불명확한 CI | 증거 불충분. 성공 판정 금지 |
| 결정 계산시간이 허용량을 초과해 운영 fallback 비중이 높아짐 | 시험 정책은 fallback 포함 실제 동작으로 다시 판단 |

실험은 동일한 난수와 판을 이용한 정책 비교이며 전체 안정성 영역에 대한 수학적 증명이 아니다. 반대로 논문 정리의 가정이 충족되는 합성 반례는 구현 검증에 강력하지만, 전체 실제 판의 비용 최적성을 증명하지도 않는다.

### 8.8 최소 로그 스키마와 재현 순서

각 결정 이벤트마다 다음 레코드를 JSONL 등으로 저장한다(제안).

    runId, boardId, scenarioHash, seed, policyId, policyConfigHash,
    tick, decisionId, stateHash, externalEventHash,
    vehicleState, stockFree, stockReserved, inboundCommitted,
    openOrders, candidateIds, candidateBOMEffects, candidateETA,
    scoreRawPressure, scorePerturbed, scoreAssembly, scoreLedger,
    eligibleFlag, rejectReason, selectedJointPlan,
    predictedTruckTicks, actualTruckTicks, solverStatus, wallTimeMs,
    actionCommitHash, postStateHash

주문별 closeTick·dueTick·quantity·lateCostOld·lateCostAccrued·materialBlockedTicks; 차량별 tripId·load·departure·arrival·dockWait·rest·emptyDrive 기록을 연결한다. 후보 미선택은 점수와 hard constraint를 구분한다. 제약을 나중에 확인하는 탐욕 대신 먼저 feasible set을 구성하고 그 안에서 점수를 비교한다.

재현 순서:
1. 엔진·시나리오 버전, 정책 및 후보 생성기, 계약을 고정.
2. 작은 fixture에서 재고 보존, 투어 상태, 장부 보정, 점수 부호를 assert.
3. P0 재실행 해시 및 외생 난수의 짝을 확인.
4. 개발 시드에서 한 가지 선택 정책을 결정하고 튜닝을 종료.
5. 봉인 시드에서 P0와 후보 비교. 원 장부/보정 장부 동시 출력.
6. 구조 held-out, 스트레스, 장기 시험은 결과를 분리하여 저장.
7. 짝별 CSV와 버전·시드·실행 명령·실패 레코드·선택된 정책의 정의를 보고.

정확한 TAKT 실행 CLI와 기존 설정 파일 경로, 원본 실험 실행 로그는 본 조사에서 확인되지 않았다: not found. 존재하지 않는 CLI를 발명하지 않는다.

## 9. 가정·한계 및 남은 조사

- 웹 검색은 통신, 확률적 처리망, 재고·매칭, 화물 물류 직접 적용, 자동차 JIS 사례, 공개 저장소 및 실험 통계까지 진행했다. 이는 일반 채팅 범위의 문헌 조사이며 체계적 리뷰의 전수 검색은 아니다.
- Tassiulas–Ephremides, Dai–Lin, Huang–Neely, Bramson 등, Gurvich–Ward, Nazari–Stolyar의 원문 텍스트를 열어 관련 부분을 확인했다. PDF 스크린샷은 원형 Backpressure 논문의 첫 페이지에서 성공했고 일부 arXiv 및 저자 PDF 요청은 캐시 오류로 실패했다. 실패한 그림의 점 좌표는 추정하지 않았다.
- BPLS 2024 논문은 저자 기관의 초록 및 서지 기록까지 확인했으나 본문 접근 실패. 100배 이상이라는 보고를 특정 비용/지연 지표로 확정하지 않는다. 2023 선행 원문을 별도로 확인했다.
- PMW의 V, 목표 재고, 실제 공급량, 트럭 수, 운송 지연의 OEM별 경험적 최적 범위는 not found.
- 다자 하이퍼그래프 관련 2026 preprint는 초록 기반 후속 후보이며 원문 세부 정리와 심사 여부는 not found.
- SNC의 공개 README 및 라이선스 표시를 확인했지만 코드 실행·정확한 버전 고정 및 API 호환성 시험은 하지 않았다.
- 이 보고서에는 프로젝트 엔진 실행 결과가 없다. T0–T2 수치 일부 및 시드 구간, 개발/보류판 선택, 목적함수, 통계 판정 예시는 명시적 제안이다.
- 프로젝트의 정확한 판정 계약 마진, 외생 스트림 구현, 현행 후보 생성기의 제약 및 코드 위치는 확인되지 않았다. 이를 실제 정책 구현 완료 또는 안정성 정리 충족으로 해석하지 않는다.
- 다음 조사 우선순위는 2024 BPLS 원문/코드 확보, 실제 엔진에서 입력 상태 및 EAA 실패에 대응하는 작은 fixture 구현, 보정 장부의 단위시험, 고정 기준판과의 검증이다.

## 10. 최종 권고 → 근거 출처 매핑

| 우리 사례의 권고 | 지지하는 원문·공식 출처 |
|---|---|
| 현행 투어 점수와 raw Backpressure를 먼저 비교하고 안정성·비용을 별개 평가 | https://doi.org/10.1109/9.182479 ; https://doi.org/10.1287/13-SSY097 |
| BOM과 공유 자원을 활동 행렬로 모델링하고 EAA 반례를 단위시험에 포함 | https://www.isye.gatech.edu/~dai/publications/daiLin05.pdf |
| 비선점 차량, 도크 경합, 전환 지연 및 투어 전체 시간 제약을 hard constraint로 처리 | https://doi.org/10.1287/opre.1040.0170 ; https://doi.org/10.1007/s11134-016-9471-4 |
| 목표 재고를 쓰는 PMW-inspired 점수를 실험하되 V를 문헌 수치로 고정하지 않음 | https://doi.org/10.1016/j.peva.2011.07.009 ; https://arxiv.org/pdf/1004.0479 |
| 출발 큐형 MaxWeight의 multihop 실패 사례를 대조 단위시험으로 사용 | https://arxiv.org/pdf/1909.10825 |
| 조립의 비가산 가치를 공동 투어 선택과 가상 예약으로 처리 | https://doi.org/10.1287/13-SSY097 ; https://doi.org/10.1007/s11134-018-9593-y |
| 실제 화물 적용 프레임워크 BPLS는 참고하되 자동차 비용 개선률로 전용 금지 | https://doi.org/10.1109/SMAP59435.2023.10255185 ; https://doi.org/10.1109/ACCESS.2024.3452276 |
| 오픈소스 기준 구현 및 논문 합성 벤치마크 활용 | https://github.com/stochasticnetworkcontrol/snc ; https://arxiv.org/pdf/1010.1862 |
| 유한 기간 지각 보정 장부, 동일 시드 및 봉인 구조 판을 사용해 채택/반증 | https://doi.org/10.1287/13-SSY097 ; https://doi.org/10.1287/mnsc.38.6.884 (구체 장부 보정은 내부 계약에서 도출한 제안) |

