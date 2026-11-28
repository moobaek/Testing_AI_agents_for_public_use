---
id: Q134-webgpt-critic
question_id: Q134
domain: logistics
source: webgpt-critic
title: 끌어당기기 통제(CONWIP · POLCA · 간반) — 운송 용량이 모자란 다단계 공급에서
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — Claude 가 이웃 연구 갈래에서 뽑음(그록 탐색은 시간 초과)
---
# Q134 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q134 · 반대 증거 · 실패 사례
## Pull control(CONWIP, POLCA, Kanban)은 다단계 공급망의 WIP를 균형화하는가, 아니면 상류를 굶기는가?

**관점:** 회의적 검토. 일반적인 장점이나 성공 사례를 반복하지 않고, 과도한 제한, 병목 이동, starvation, blocking, 잘못된 카드 배정, 운송 변동성, 실험의 숨은 가정과 결과가 뒤집히는 조건을 우선한다.

## 0. 결론부터

**WIP 상한은 생산능력을 균형화하는 장치가 아니라 작업의 투입·보충·생산 승인을 제한하는 제어 게이트다.** 상한이 적절하면 공정 내 재공과 대기열을 줄일 수 있지만, 그 자체로 병목 용량을 늘리거나 트럭·도크·공급업체의 운송능력을 만들지는 않는다. 상한이 너무 낮거나 카드가 긴 공정·운송 루프에 묶이면, 상류 공정은 작업을 받지 못하고, 병목 공정은 투입을 받지 못하며, 조립은 BOM의 한 부품이 빠져 정지할 수 있다. [Marek, Elkins & Smith (2001), WSC](https://informs-sim.org/wsc01papers/122.PDF); [Fernandes, Thürer & Stevenson (2023), Production Planning & Control](https://doi.org/10.1080/09537287.2021.1995635); [Thürer et al. (2020), International Journal of Production Research](https://doi.org/10.1080/00207543.2019.1685701)

회의적 결론은 “pull은 작동하지 않는다”가 아니다. 더 정확한 결론은 다음과 같다.

1. **상한이 낮아질수록 현장 WIP는 줄 수 있지만, 대기가 사라지는 것이 아니라 사전 작업장(backlog), 공급업체, 운송 중 재고로 이동할 수 있다.** 총 주문 리드타임과 납기 성과는 오히려 나빠질 수 있다. [Marek et al. (2001)](https://informs-sim.org/wsc01papers/122.PDF); [Fernandes et al. (2020)](https://doi.org/10.1080/00207543.2019.1685701)
2. **작업 수 기준 카드 수는 작업량·경로·BOM 수량이 다른 시스템을 균형화하지 못한다.** 작업량 기준 CONWIP도 작은 작업을 먼저 통과시키는 편향을 만들 수 있다. [Thürer et al. (2019), “On the Meaning of ConWIP Cards”](https://doi.org/10.1080/21681015.2019.1576784); [Fernandes et al. (2020)](https://doi.org/10.1080/00207543.2019.1685701)
3. **POLCA 카드가 downstream에 묶여 있으면 upstream에 대기 작업이 있어도 공정이 놀 수 있다.** 이를 막는 starvation-avoidance 카드는 WIP 상한을 일시적으로 초과하도록 허용한다. 즉, 현장에서는 상한 자체보다 상한 예외 규칙이 중요할 수 있다. [Fernandes et al. (2023)](https://doi.org/10.1080/09537287.2021.1995635)
4. **외부 운송이 제한된 공급망에서는 평균 보충시간만으로 카드 수를 정하면 위험하다.** 실제 milk-run Kanban이 물류 변동성 때문에 처음에 실패한 사례가 있고, 개선 후 지각 경로 비율과 경로시간 변동계수가 크게 감소했다. [Silva, Ferreira, Thürer & Stevenson (2016), Production Planning & Control](https://doi.org/10.1080/09537287.2016.1165302)
5. 공개 연구 중 자동차 다단계 공급망의 BOM, 유한 트럭, 도크 대기, 운전·휴식 규칙, 외부 공급업체, 30초 이산시간을 한 모델에 함께 넣고 CONWIP·POLCA·Kanban을 독립 비교한 검증 사례는 **not found**. 따라서 내부 공장 flow-shop의 최적 카드 수를 현재 시뮬레이터에 그대로 이식할 근거는 없다.

---

## 1. 범위와 판정 기준

기존 일반 조사인 [research-loop/results/Q134/webgpt.md](https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q134/webgpt.md)는 방법의 개요와 적용 사례를 다뤘다. 이 보고서는 그 문서가 이미 사용한 주요 일반 리뷰·운송 시뮬레이션 자료를 반복하기보다, 다음의 새로운 반대 증거와 원문을 우선한다.

- 카드 상한을 낮추었을 때 총 리드타임이나 납기가 악화되는 실험
- 작업장에 대기 작업이 있는데도 카드가 없어 공정이 쉬는 현상
- POLCA의 authorization 날짜와 카드 배정이 dispatching을 방해하는 결과
- Kanban이 실제 보충 물류 변동성 때문에 실패한 사례
- multi-stage assembly에서 Kanban의 순위가 병목 조건에 따라 뒤집히는 실험
- 기존 논문에서 원자료·모델 파일·독립 재현이 제공되지 않는 문제

판정 용어는 다음과 같다.

- **확립된 결과:** 연구에서 직접 관찰되거나 모델 정의상 분명한 사실. 단, 그 연구의 가정 범위 안에서만 확립된 것으로 취급한다.
- **조건부 결과:** 특정 라우팅, 작업량, 병목, 카드 수, dispatching 규칙에서만 나타난 결과.
- **일반적 관행:** 카드 수를 평균 수요×보충 리드타임으로 정하거나, 안전재고율을 더하는 등 실무에서 사용하는 방식. 보편적 최적값이라는 뜻은 아니다.
- **반대 증거:** pull 방식의 성능이 악화되거나, 다른 방식이 이기는 결과.
- **not found:** 공개 자료에서 직접 확인할 수 없었던 값·데이터·독립 재현.

프로젝트의 실험 조건은 질문에 제시된 그대로 취급한다. 즉, 자동차 부품의 공급업체·부품 공장·조립 공장·트럭 네트워크, 30초 tick, 약 8.6일(24,780 ticks)의 유한 horizon, 모든 필수 BOM 부품이 재고에 있어야 조립 batch가 시작되는 구조, 운송·재고·정지·지각 비용 및 paired seed 비교다.

## 2. 무엇을 제한하는가: 서로 다른 세 가지 결정

“WIP 제한”이라는 말로 세 제어 문제를 하나로 합치면 잘못된 비교가 된다. Thürer, Fernandes, Lödding & Stevenson의 2025년 MFC 연구는 material-flow control을 **order generation, order release, production authorization**으로 나누고, Kanban·CONWIP·POLCA가 서로 다른 의사결정 수준을 주로 통제한다고 설명한다. [Thürer et al. (2025), Flexible Services and Manufacturing Journal](https://doi.org/10.1007/s10696-024-09532-2)

| 제어 문제 | 결정 시점 | 대표 방법 | 제어하는 것 | 직접 제어하지 않는 것 |
|---|---|---|---|---|
| Order generation | 소비·보충 신호가 발생할 때 | Kanban | 어떤 품목을 얼마만큼 보충 주문할지 | 공급업체 생산능력, 트럭 배차, 실제 도착 |
| Order release | 주문이 작업장에 들어가기 전 | CONWIP | 작업장에 새 작업을 투입할지 | 작업장 내부의 다음 공정 선택, 운송차량의 용량 |
| Production authorization | 공정 셀 또는 station에서 작업을 시작할 때 | POLCA | downstream 셀 용량을 고려해 upstream 작업을 승인할지 | 고객 주문 자체의 생성·해제, 외부 운송 용량 |

이 구분은 단순한 용어 문제가 아니다. Kanban만 적용해 보충 주문을 통제하고도 supplier 생산능력이나 truck dispatch를 그대로 두면, 주문은 줄어도 납품 지연은 줄지 않을 수 있다. 반대로 CONWIP만 적용하면 공장 안의 작업장 WIP는 줄어도, 사전 작업장 pool이나 외부 공급업체 backlog가 커질 수 있다. POLCA만 적용하면 개별 공정 시작은 제어하지만, 최초 작업장에 주문을 언제 넣을지는 별도 결정으로 남는다. [Thürer et al. (2025)](https://doi.org/10.1007/s10696-024-09532-2); [Fernandes et al. (2023)](https://doi.org/10.1080/09537287.2021.1995635)

다만 이 2025년 논문이 평가한 자체 시뮬레이션은 make-to-stock shop이며, assembly를 포함하지 않고 제품 운송시간을 생략하며, 모든 주문이 수락되고 자재와 필요한 공정 정보가 사용 가능하다고 가정한다. 따라서 세 의사결정의 분류는 유용하지만, 이 논문의 성능 결과를 외부 트럭 네트워크의 직접 증거로 보면 안 된다. [Thürer et al. (2025)](https://doi.org/10.1007/s10696-024-09532-2)

### 2.1 의사결정의 수학적 정의

시뮬레이터의 tick \(t\)에서 관측 가능한 정보 집합을 \(\mathcal F_t\)라고 둔다. 정책은 미래에 실제로 발생할 운송시간·고장·수요를 미리 알 수 없으며, 현재 상태와 명시적으로 제공된 예측만 사용해야 한다.

\[
a_t=\pi(\mathcal F_t)
\]

주요 결정 변수는 다음과 같다.

- \(x_{j,t}\in\{0,1\}\): 작업지시 \(j\)를 tick \(t\)에 작업장으로 release할지.
- \(y_{i,A,B,t}\): 품목 \(i\)를 공장·셀 \(A\)에서 \(B\)로 보충 또는 이동하도록 승인할 수량.
- \(z_{v,r,t}\in\{0,1\}\): 트럭 \(v\)에 경로 \(r\)을 배정할지.
- \(c_{A,B,t}\): POLCA 루프 \(A\rightarrow B\)에서 사용 가능한 카드 수.
- \(K_t\): CONWIP 또는 기타 상한에서 허용하는 총 WIP.

결정 시점에 이용할 수 있는 정보는 최소한 다음을 분리해 기록해야 한다.

| 정보 | 결정 시점에 사용 가능한 값 | 주의점 |
|---|---|---|
| 수요 | 공개된 주문, 수량, due tick, release tick | 미래에 아직 발생하지 않은 수요를 실제값으로 사용하지 않는다 |
| BOM | 작업지시별 필요 품목·수량 | 모든 부품이 동시에 필요한 batch 조건을 보존한다 |
| 재고 | 공장·품목별 실제 on-hand | 운송 중 수량은 실제 재고와 구분한다 |
| 생산 | station별 대기 작업, 잔여 작업량, 설비 상태 | 작업 수와 표준 작업량을 별도 기록한다 |
| 운송 | 트럭 위치, 적재량, 남은 운전 가능시간, 휴식 상태 | 실제 미래 이동시간은 알 수 없고 추정치만 사용한다 |
| 도크 | 현재 대기열, 적재·하역 중 차량, 처리능력 | 카드가 있어도 도크가 막히면 물류는 진행되지 않는다 |
| Pull 제어 | 카드 수, 카드 위치, 카드 반환 예정·실제 tick | 카드가 어느 공정·차량·품목에 묶였는지 기록한다 |
| 예측 | 평균·분위수 보충 리드타임, ETA | 예측값과 실제 도착시간을 혼동하지 않는다 |

### 2.2 WIP를 하나의 숫자로 취급하지 말 것

이 네트워크에서는 최소 네 가지 양을 별도로 계측해야 한다.

\[
WIP_{\mathrm{job}}(t)=\text{release 이후 아직 완료되지 않은 작업지시 수}
\]

\[
WIP_{\mathrm{work}}(t)=\sum_{j\in\mathrm{released,\ open}} w_j
\]

\[
WIP_{\mathrm{material}}(t)=
\sum_{\text{공장 재고}}q+
\sum_{\text{운송 중}}q
\]

\[
WIP_{\mathrm{transport}}(t)=
\sum_{\text{트럭 적재}}q+
\sum_{\text{운송 대기}}q
\]

여기서 \(w_j\)는 작업지시의 표준 잔여 작업량(예: 표준 처리시간)이다. \(q\)는 품목 수량이다. 미출고 backlog, 공급업체 backlog, 공장 내 재고, 운송 중 재고는 같은 숫자로 합치지 않는다.

**핵심 함정:** 작업장 WIP만 측정하면, 상한을 낮춘 정책이 실제 대기시간을 줄인 것이 아니라 사전 작업장 pool이나 공급업체 대기열로 옮긴 것처럼 보일 수 있다. CONWIP 연구에서도 현장 WIP와 pre-shop pool 대기시간을 별도 측정하며, 지나치게 낮은 상한에서는 pool 대기시간이 현장 체류시간 감소분을 상쇄하고 총 throughput time을 악화시킨다. [Marek et al. (2001)](https://informs-sim.org/wsc01papers/122.PDF); [Fernandes et al. (2020)](https://doi.org/10.1080/00207543.2019.1685701)

### 2.3 Starvation과 blocking은 구분해야 한다

- **Starvation:** 설비가 가동 가능하고 처리할 수요·대기 작업이 있지만, 투입 자재나 유효한 생산 승인 카드가 없어 쉬는 시간.
- **Blocking:** 공정은 작업을 완료했지만 downstream buffer·카드·운송·도크가 없어 다음 단계로 내보내지 못하는 시간.
- **Intentional release hold:** 상한 때문에 새 작업을 투입하지 않는 시간. 비병목 공정에서는 의도된 제어일 수 있지만, 병목 공정에서 발생하면 처리량 손실이 될 수 있다.
- **BOM-kit shortage:** 조립에 필요한 여러 품목 중 하나라도 부족해 batch를 시작하지 못하는 상태.

공정 \(i\)에 대한 지표를 다음과 같이 정의할 수 있다.

\[
S_i=
\frac{\text{가동 예정시간 중 입력 자재 또는 카드 부족으로 인한 idle ticks}}
{\text{가동 예정 ticks}}
\]

\[
B_i=
\frac{\text{가동 예정시간 중 완료품이 downstream으로 이동하지 못한 ticks}}
{\text{가동 예정 ticks}}
\]

조립 batch \(o\)의 BOM 필요량을 \(b_{op}\), batch 수량을 \(q_o\), 조립 공장 재고를 \(I_{p,t}\)라 하면:

\[
KitReady_o(t)=
\mathbf 1\left[
I_{p,t}\ge q_o b_{op}
\quad \forall p\in BOM(o)
\right]
\]

운송 중 물량은 도착 전까지 \(KitReady\)의 실제 on-hand 수량으로 계산하지 않는다. ETA는 별도 예측 변수다.

---

## 3. 표준 방법과 수식: 실패 조건을 이해하는 데 필요한 범위

### 3.1 Kanban

Kanban은 downstream 소비 또는 인출이 upstream 보충 신호를 발생시키는 방식이다. 카드 또는 컨테이너가 보충 허가량을 제한한다. 2025년 MFC 연구는 이를 주로 order-generation 제어로 분류한다. [Thürer et al. (2025)](https://doi.org/10.1007/s10696-024-09532-2)

실무에서 사용하는 일반적인 카드 수 산정식은 다음과 같이 쓸 수 있다.

\[
N_K=
\left\lceil
\frac{\bar d L(1+\alpha)}{C}
\right\rceil
\]

- \(N_K\): 필요한 카드 수(개)
- \(\bar d\): 평균 소비율(단위/tick)
- \(L\): 보충 리드타임(tick)
- \(\alpha\): 안전계수(무차원)
- \(C\): 컨테이너 또는 카드 1개가 나타내는 수량(단위/카드)

Marek et al.의 시뮬레이션에서는 하나의 카드가 생산과 이동을 함께 승인하는 구현을 사용하며 다음 형태를 쓴다.

\[
N_K=\frac{\bar D L+w}{2a}
\]

여기서 \(\bar D\)는 평균 수요율, \(L\)은 replenishment lead time, \(w\)는 안전재고 수량, \(a\)는 컨테이너 용량이다. 그 연구의 \(w=0.1\bar D L\)은 해당 모델의 설정값이지 보편적 안전재고율이 아니다. 카드 한 장이 생산과 이동을 함께 승인하는 구조도 다른 구현에 그대로 적용할 수 없다. [Marek et al. (2001)](https://informs-sim.org/wsc01papers/122.PDF)

**운송 네트워크에 적용할 때의 문제:** \(L\)을 단순한 평균 생산시간으로 놓으면 안 된다. 실제 보충 리드타임은 공급업체 대기·생산, 출고 대기, 트럭 배차 대기, 적재, 주행, 법정 휴식, 도크 대기, 하역, 카드 또는 신호 반환을 포함할 수 있다. 전자 Kanban이면 신호 반환은 빠를 수 있지만 물리적 부품 운송시간은 없어지지 않는다.

수요와 리드타임이 변동하면 평균값만 넣은 식은 꼬리 위험을 숨긴다. 테스트용 대안은 보충 리드타임 동안의 누적 수요 분포를 직접 사용해 다음처럼 정의할 수 있다.

\[
N_{K,i}=
\left\lceil
\frac{Q_{1-\epsilon}\left(D_i(L_i)\right)}{C_i}
\right\rceil
\]

이는 본 보고서의 실험 설계 제안이며, 모든 업종에 적용되는 표준 공식이라고 주장하지 않는다. \(\epsilon\)은 허용할 결품 위험이고, \(Q_{1-\epsilon}\)은 해당 누적수요의 분위수다.

### 3.2 CONWIP

CONWIP은 작업장 전체 또는 정의된 흐름 구간에 WIP 상한을 두고, 완료 작업이 카드를 반환해야 새 작업을 release하는 방식이다. Kanban의 품목별 재고 상한과 달리, 기본 CONWIP은 하나의 흐름 구간에 걸친 총 작업 수를 제한한다. [Marek et al. (2001)](https://informs-sim.org/wsc01papers/122.PDF); [Thürer et al. (2025)](https://doi.org/10.1007/s10696-024-09532-2)

작업 수 기준 구현:

\[
\text{release }j
\quad\text{iff}\quad
N_{\mathrm{active}}(t)+1\le K
\]

작업량 기준 구현:

\[
\text{release }j
\quad\text{iff}\quad
WIP_{\mathrm{work}}(t)+w_j\le K_W
\]

- \(K\): 허용 작업 수(개)
- \(K_W\): 허용 표준 작업량(표준시간)
- \(w_j\): 작업지시 \(j\)의 표준 작업량
- \(N_{\mathrm{active}}\): 통제 경계 안에서 release되어 아직 완료되지 않은 작업 수

Marek et al.은 CONWIP 처리량을 설명하는 근사 관계로 다음 식도 제시한다.

\[
TH(K)=\frac{K r_b}{K+W_0-1},
\qquad
W_0=r_b T_0
\]

- \(TH(K)\): 카드 수 \(K\)에서의 처리율(작업/시간)
- \(r_b\): 병목 처리율(작업/시간)
- \(T_0\): 원시 처리시간(raw processing time)
- \(W_0\): critical WIP

이 관계는 카드 수와 병목·원시 처리시간의 관계를 설명하는 단순 flow-line 근사다. 공급업체별 라우팅, BOM 분기, 외부 트럭, 도크 대기, 변동하는 카드 반환시간을 포함하는 자동차 공급망의 정확한 성능식은 아니다. [Marek et al. (2001)](https://informs-sim.org/wsc01papers/122.PDF)

**중요한 차이:** 작업 수 기준 CONWIP은 1개짜리 짧은 작업과 여러 공정을 거치는 긴 작업을 모두 카드 1개로 셀 수 있다. 작업량 기준은 이 차이를 줄이지만, 작업량이 작은 작업을 먼저 통과시키는 편향을 만들 수 있다. 이 문제는 뒤의 실험 결과에서 실제로 관찰된다. [Thürer et al. (2019)](https://doi.org/10.1080/21681015.2019.1576784); [Fernandes et al. (2020)](https://doi.org/10.1080/00207543.2019.1685701)

### 3.3 POLCA

POLCA는 station 또는 cell 쌍 사이에 겹치는 카드 루프를 두어 downstream 용량이 있을 때 upstream 작업을 승인한다. 카드가 특정 작업에 영구적으로 붙는 Kanban과 달리, POLCA 카드는 기본적으로 공정 쌍의 루프를 나타낸다. upstream 공정에서 작업을 시작하려면 해당 downstream 루프의 카드가 있어야 한다. [Fernandes, Thürer & Stevenson (2023)](https://doi.org/10.1080/09537287.2021.1995635)

Wang et al. (2021)의 POLCA 사례 연구는 Suri의 카드 산정 구조를 다음과 같이 제시한다.

\[
N_{AB}=
\left\lceil
\frac{
\left(LT_A+MT_{AB}+LT_B+RT_{BA}\right)
NUM_{AB}
}{D}
(1+S)
\right\rceil
\]

- \(N_{AB}\): A→B POLCA 루프의 카드 수(장)
- \(LT_A\): A 셀의 계획 리드타임(시간)
- \(MT_{AB}\): A에서 B로 자재를 이동하는 시간(시간)
- \(LT_B\): B 셀의 계획 리드타임(시간)
- \(RT_{BA}\): B에서 A로 카드가 돌아오는 시간(시간)
- \(NUM_{AB}\): 기간 \(D\) 동안 A→B로 흐를 카드 단위 작업량(카드 상당 작업 수)
- \(D\): 계획 기간(시간)
- \(S\): 안전계수(무차원)

같은 논문은 이동시간·반환시간·안전계수를 생략한 단순화식도 함께 제시한다.

\[
N_{A/B}=(LT_A+LT_B)\frac{NUM_{A,B}}{D}
\]

두 식은 동일한 식이 아니다. 공장 사이 트럭 운송을 포함하는 모델에서 \(MT_{AB}\)와 \(RT_{BA}\)가 무시할 수 없으면 단순화식을 그대로 사용해서는 안 된다. 반대로 전자 카드가 즉시 반환되는 구조라면 카드 반환시간과 물리적 빈 용기·트럭 복귀시간을 구분해야 한다. [Wang et al. (2021), Sustainability](https://doi.org/10.3390/su13063452)

POLCA의 Authorization(A)은 카드만 있는 시스템과 구분되는 추가 승인 조건이다. 작업은 카드가 있어도 계획된 earliest release/authorization date가 도달하지 않으면 시작하지 못할 수 있다. 이 조건이 성능을 떨어뜨리는지 여부는 뒤의 POLC-A 연구가 직접 검토한다. [Thürer et al. (2019), “POLC-A”](https://doi.org/10.1007/s10845-018-1402-2)

---

## 4. 반대 증거와 실패 메커니즘

### 4.1 Kanban: 카드 수보다 보충 물류가 먼저 실패할 수 있다

#### 4.1.1 실제 milk-run Kanban의 초기 실패

Silva, Ferreira, Thürer & Stevenson(2016)은 domestic water-heating equipment 제조업체의 constant order-cycle Kanban을 조사했다. 논문 초록은 기존 구현이 처음에 실패했고, 원인이 물류 과정의 높은 변동성이었다고 보고한다.

개선 후 보고된 수치는 다음과 같다.

| 지표 | 개선 전 | 개선 후 |
|---|---:|---:|
| 지각 보충 경로 비율 | 50% | 3% |
| 경로시간 변동계수(CV) | 40% | 16% |
| 평균 경로시간 | 31분 | 25분 |
| 경로 수 | 3개 | 2개 |

이 사례는 Kanban 카드 자체의 수량보다 **정해진 주기로 물건을 회수·보충하는 물류 프로세스의 변동성**이 시스템 성패에 영향을 줄 수 있음을 보여준다. 개선 후 기존 경로 하나를 없애고 작업자 두 명을 절감했다고 보고하지만, 이는 한 회사의 DMAIC 사례이며 자동차 공급망 전체의 일반적 효과 크기로 해석하면 안 된다. [Silva et al. (2016), Production Planning & Control, 27(7–8), 650–659](https://doi.org/10.1080/09537287.2016.1165302)

**프로젝트 적용:** 트럭 수가 고정되어 있고, 도크·휴식·주행시간이 변하면 평균 \(L\)만으로 계산한 Kanban 수량이 실제 보충 주기를 보장하지 않는다. 카드가 돌아왔더라도 트럭이 없으면 부품은 이동하지 않는다. 반대로 카드가 트럭보다 더 많이 발행되면 운송 대기와 재고가 늘 수 있다.

#### 4.1.2 자동차 외부 Kanban의 현장 위험: 카드 분실과 운송 주기

Roger William Zaenglein의 MIT 석사학위 논문(2000), “External Kanban Systems in Automotive Assembly”는 Ford Saarlouis 자동차 조립 환경의 외부 Kanban을 다룬다. 이 자료는 동료심사 학술논문이 아니라 단일 현장에 대한 석사 논문이므로 일반화에는 주의가 필요하다. [MIT DSpace 기록](https://hdl.handle.net/1721.1/34710); [열람 가능한 문서 사본](https://studylib.net/doc/11276101/kanban--systems-automotive)

이 사례에서 중요한 운영 위험은 다음과 같다.

- 외부 공급업체 Kanban은 공유 트럭·도크·입고 인력을 일정한 주기로 운영하기 위해 constant-cycle 형태로 운용될 수 있다.
- 카드 분실 또는 미회수는 시스템이 인식하는 유효 카드 수를 줄여, 실제 물리 재고가 충분해도 이후 보충 승인을 막을 수 있다.
- 하역 지연은 트럭의 다음 왕복 운행을 늦추고, 도크 앞 대기열을 만들 수 있다.
- 수요가 급증하면 카드 수만으로는 공급업체의 생산량이나 트럭의 운송능력을 늘릴 수 없다. 버퍼 재고 또는 운송능력 조정이 필요하다.

이 자료의 장점은 자동차 조립의 외부 공급 물류를 다룬다는 점이고, 약점은 단일 현장 관찰이며 무작위 대조실험이나 독립적인 정량 재현이 아니라는 점이다. 지연·결품의 정확한 통계적 효과 크기는 **not found**.

#### 4.1.3 다단계 조립에서 Kanban은 병목 유무에 따라 순위가 바뀐다

Thürer, Fernandes & Stevenson의 multi-stage assembly 시뮬레이션 연구는 Kanban, MRP, OPT/DBR, DDMRP를 비교한다. 여러 subassembly와 end-product를 갖는 조립 구조를 사용하지만, 원자재는 upstream에서 항상 사용 가능하다고 가정하고 외부 트럭 용량·운송 지연을 모델링하지 않는다. [“Production planning and control in multi-stage assembly systems” (2022), International Journal of Production Research](https://doi.org/10.1080/00207543.2021.1965107)

연구의 중요한 결과는 다음과 같다.

- 병목이 없는 조건에서는 Kanban이 좋은 성능을 보일 수 있다.
- 병목이 존재하면 OPT/DBR 또는 DDMRP가 Kanban보다 나은 결과를 낼 수 있다.
- 병목 위치나 정도가 변하면 상대적 순위가 다시 달라질 수 있다.
- 카드 수가 적으면 서비스 수준이 낮아지고, 카드 수를 늘리면 서비스 수준은 좋아지지만 WIP·재고가 증가한다.

따라서 “Kanban이 multi-stage assembly에 적합하다” 또는 “Kanban이 병목을 해결한다”는 보편적 주장은 성립하지 않는다. 이 연구는 내부 공정의 병목 조건을 비교한 것이지, 외부 트럭이 제한된 공급망의 직접 검증은 아니다.

#### 4.1.4 부품 공급과 조립 kit 동기화는 별도 문제다

Thürer et al.(2019)의 “Parts feeding in two-stage assembly system: an assessment by simulation”은 2단계 조립에서 kitting과 line stocking을 비교한다. 연구는 부품 공급 문헌이 upstream 생산능력 제약을 충분히 다루지 않는다는 점을 지적한다. [Journal of Industrial and Production Engineering, 36(7)](https://doi.org/10.1080/21681015.2019.1695152)

이 연구의 조건부 결과는 다음과 같다.

- Make-to-stock 조건에서는 kitting과 line stocking의 성능 차이가 작을 수 있다.
- Make-to-order 조건에서는 모든 subassembly가 모일 때까지 기다리는 kitting이 line stocking보다 불리할 수 있다.
- 큰 보충량은 특정 품목 재고를 늘리면서 다른 품목의 부족을 만들 수 있다.
- 부품별 재고 상한이 맞더라도 조립 주문의 전체 kit가 준비된다는 보장은 없다.

이는 프로젝트의 “모든 필수 부품이 있어야 batch 시작” 조건과 직접 관련된다. 품목별 Kanban은 각 부품의 보충을 통제할 뿐, BOM 전체의 동시 준비를 자동 보장하지 않는다.

### 4.2 CONWIP: 너무 낮은 상한은 대기를 이동시키고 병목을 굶긴다

#### 4.2.1 카드 1장 차이로 목표 처리량이 깨진다

Marek, Elkins & Smith(2001)의 WSC 논문은 4개 작업장과 2개 제품을 갖는 생산 라인을 Kanban과 CONWIP으로 비교한다. 이 논문은 교육·시뮬레이션용 benchmark 성격이 강하며, 외부 운송·공급업체 결품·트럭 제약을 포함하지 않는다. [원문 PDF](https://informs-sim.org/wsc01papers/122.PDF)

보고된 CONWIP 결과:

| CONWIP 카드 수 | 완료 수량 | 목표 1,767 대비 |
|---:|---:|---|
| 30 | 1,770 | 목표 달성 |
| 12 | 1,770 | 목표 달성 |
| 11 | 1,759 | 목표 미달 |

12개에서 11개로 한 장 줄였을 때 처리량이 목표 아래로 내려갔다. 이 수치는 특정 모델의 결과이며 자동차 네트워크에 적용할 카드 수가 아니다. 중요한 것은 **상한이 특정 임계점 아래로 내려가면 처리량이 불연속적으로 악화될 수 있다**는 메커니즘이다.

같은 논문은 Kanban 카드 총량을 72에서 19로 낮춰도 완료 수량은 비슷하게 유지되는 설정을 보였지만, 사전 작업장 paperwork queue 대기시간은 크게 늘었다. 즉, 현장 WIP만 보면 개선처럼 보이지만 대기 위치가 공정 밖으로 이동할 수 있다. 또한 downstream 카드가 없어 완료품을 넘기지 못하면, upstream station은 원자재가 있어도 blocking될 수 있다. [Marek et al. (2001)](https://informs-sim.org/wsc01papers/122.PDF)

#### 4.2.2 정적 조건에서 잘 작동해도 환경이 바뀌면 순위가 바뀐다

Jodlbauer & Huber(2008)는 MRP, Kanban, CONWIP, DBR을 parameter stability와 environmental robustness 관점에서 비교했다. 모델은 6개 station, 10개 제품을 포함하며, 기본 조건에서 설비 가용성 95%, MTTR 4시간, scrap 5%, 수요 CV 0.1 등을 사용한다. 실험은 42개 기간(각 5일), 앞의 2개 기간 warm-up, 데이터 포인트별 10회 반복으로 수행했다. [International Journal of Production Research, 46(8), 2179–2195](https://doi.org/10.1080/00207540600609297)

기본 환경에서는 CONWIP이 높은 서비스 수준을 보였지만, setup time이 50% 증가하면 결과가 바뀐다.

| 테스트 조건 | WIP 한도 | MRP 서비스 수준 | Kanban | CONWIP | DBR |
|---|---:|---:|---:|---:|---:|
| 기본 환경 | 150 | 0.675 | 0.625 | 0.927 | 0.625 |
| 기본 환경 | 200 | 0.932 | 0.873 | 0.988 | 0.895 |
| Setup time +50% | 150 | 0.695 | 0.543 | 0.418 | 0.821 |
| Setup time +50% | 200 | 0.743 | 0.826 | 0.742 | 0.754 |
| Setup time +50% | 250 | 0.943 | 0.901 | 0.854 | 0.896 |

이는 CONWIP이 항상 나쁘다는 증거가 아니다. 오히려 기본 조건에서 우수할 수 있지만, 환경·WIP 한도 변화에 대한 강건성이 보장되지 않는다는 증거다. 해당 연구는 raw material을 항상 사용할 수 있는 내부 제조 모델이며, 외부 유한 트럭 네트워크를 검증하지 않는다.

#### 4.2.3 작업 수 기준 카드가 고다양성 흐름을 균형화하지 못한다

Thürer et al.(2019)은 “On the Meaning of ConWIP Cards”에서 카드가 작업지시 수를 나타내는 방식과 작업량을 나타내는 방식을 비교했다. 6개 station, 무작위 라우팅, 90% 이용률, 작업별 1~6개 공정, 절단된 2-Erlang 처리시간을 사용했다. 재료는 항상 사용 가능하고 작업 라우팅·처리시간 정보는 주문 도착 시점에 모두 알려져 있다고 가정했다. [원문 PDF](https://eprints.lancs.ac.uk/131607/1/Manuscript.pdf)

실험은 96개 시나리오(4개 backlog 규칙 × 4개 workload 측정 × 6개 WIP 한도)와 각 시나리오 100회 반복, warm-up 3,000 time units 이후 13,000 time units 결과로 구성됐다.

결과:

- 작업 수가 아닌 shop load를 제한하면 여러 성능지표가 개선됐다.
- 그러나 작업량 기준은 작은 작업을 더 쉽게 통과시키고 큰 작업을 늦출 수 있다.
- backlog sequencing rule과 WIP 한도의 상호작용이 통계적으로 유의했다.
- 저자들은 자신들의 연구가 처리시간 변동성의 한 수준과 dispatching 규칙 한 가지에 한정된다는 점을 한계로 제시했다.

따라서 “작업량 기준 CONWIP이면 균형이 해결된다”도 과장이다. 작업량 정의, backlog 순서, 라우팅, 카드 반환 경계가 함께 설계되어야 한다.

#### 4.2.4 Lot 동기화가 상한과 맞물리면 blocking이 발생한다

Fernandes, Thürer, Stevenson & Carmo-Silva(2020)는 CONWIP으로 제어하는 고다양성 make-to-order job shop에서 lot release와 lot transfer의 동기화 방식을 비교했다. 6개 station, 89.2% 이용률, 작업당 2·3·4개 lot, 432개 시나리오, 시나리오당 100회 반복, warm-up 3,000 후 13,000 time units를 사용했다. [International Journal of Production Research](https://doi.org/10.1080/00207543.2019.1685701)

주요 결과:

- 지나치게 낮은 WIP 한도에서는 pre-shop pool 대기가 현장 리드타임 감소를 상쇄한다.
- 현장 lot 진행을 동기화하면서 release는 비동기화하면, WIP 한도 때문에 필요한 lot가 release되지 않아 blocking이 생길 수 있다.
- 이 blocking의 위험과 심각도는 WIP 한도가 낮아질수록 커진다.
- starvation avoidance release는 상한을 초과하더라도 첫 station이 굶을 때 작업을 투입할 수 있어 성능을 유지하거나 개선한다.
- 무동기화 lot transfer가 동기화 방식보다 percentage tardy에서 19.1~26.4% 개선된 실험 조건이 있었다.

이 결과는 모든 lot를 강제로 한 번에 묶어 움직이는 것이 항상 좋은 것이 아님을 보여준다. **release 시점의 동기화와 공정 내부의 lot 이동 동기화는 서로 다른 결정**이다.

### 4.3 POLCA: 카드가 downstream에 묶이면 upstream에 작업이 있어도 쉰다

#### 4.3.1 POLCA의 A(Authorization) 요소가 지각 성능을 악화시킬 수 있다

Thürer et al.(2019)의 “POLC-A: An Assessment of POLCA’s Authorization Element”는 POLCA 카드 루프와 authorization date를 분리해 평가했다. 연구는 420개 시나리오와 각 시나리오 100회 반복으로, 처리시간 변동성 및 계획 리드타임 오차를 변화시켰다. [Journal of Intelligent Manufacturing, 30, 2435–2447](https://doi.org/10.1007/s10845-018-1402-2)

결과는 POLCA의 authorization 요소를 의심하게 만든다.

- 카드 기반 POLC가 POLCA(카드 + authorization)보다 throughput, percentage tardy, mean tardiness에서 나은 조건이 있었다.
- POLCA authorization date는 작업이 카드가 있어도 계획된 날짜에 도달할 때까지 대기하게 할 수 있다.
- 높은 처리시간 변동성에서는 POLC와 POLCA 모두 추천하기 어렵다는 결론이 보고됐다.
- 일부 연구는 POLCA를 비교한다고 하면서 authorization 요소를 구현하지 않은 POLC를 비교했다는 문제가 있다.

따라서 논문 제목에 POLCA가 적혀 있어도 실제 모델에 A 요소가 구현되었는지 확인해야 한다. 2025년 MFC 연구도 authorization 요소가 simulation 및 practice에서 종종 무시되는 이유로 tardiness에 대한 부정적 영향을 지적한다. [Thürer et al. (2025)](https://doi.org/10.1007/s10696-024-09532-2)

#### 4.3.2 카드 배정과 dispatching을 분리하면 긴급 작업을 놓칠 수 있다

Fernandes, Thürer & Stevenson의 POLCA 시뮬레이션은 카드가 upstream으로 돌아오자마자 가장 긴급한 작업에 붙는 관행을 비판한다. 카드가 일찍 특정 작업에 붙으면, 나중에 도착한 더 긴급한 작업은 카드를 받을 수 없어 dispatching 선택지가 인위적으로 제한된다. [원문 PDF](https://eprints.lancs.ac.uk/160513/1/PURE_Fernandes_et_al_PPC.pdf)

실험 결과:

- 40개 시나리오 × 100회 반복, 13,000 time units(3,000 warm-up 이후).
- 단순 ERD 규칙에서는 카드 배정과 dispatching 통합이 뚜렷한 개선을 보이지 않았다.
- 더 강한 MERD 규칙과 통합 결정을 함께 사용하면, 16개 카드 설정에서 percentage tardy가 11.31%에서 2.64%로, mean tardiness가 1.06에서 0.50 time units로 감소했다.
- 저자들은 해당 shop 환경에서 적절한 우선순위 규칙을 사용하면 POLCA 자체를 생략할 수 있다는 결과도 보고했다.

중요한 제한: 이 연구는 POLCA의 authorization date 요소를 모델링하지 않았고, 카드 기반 요소와 dispatching을 평가했다. 따라서 이 결과를 완전한 POLCA의 성능이라고 부르면 안 된다. 또한 공장 내부 flow-shop 실험이지 외부 트럭 네트워크는 아니다.

#### 4.3.3 POLCA에는 starvation-avoidance 예외가 필요할 수 있다

같은 연구는 station에 대기 작업이 있는데도 모든 POLCA 카드가 downstream station에 묶여 있으면 upstream station이 굶을 수 있다고 명시한다. 이를 방지하려면 starvation-avoidance 카드를 사용해 해당 루프의 WIP 한도를 초과하도록 허용한다. [Fernandes et al. (2023)](https://doi.org/10.1080/09537287.2021.1995635)

이는 pull 상한의 중요한 역설이다.

- 카드가 적으면 WIP 제한은 강해진다.
- 그러나 카드가 downstream에 오래 머물면 upstream은 처리할 작업이 있어도 시작하지 못한다.
- 이를 막는 예외 카드를 사용하면 상한이 일시적으로 깨진다.
- 예외 카드가 너무 많으면 상한의 WIP 제어 기능이 약해진다.

즉, “상한을 지킨다”와 “병목을 굶기지 않는다”가 항상 동시에 가능한 것은 아니다.

### 4.4 방법의 순위는 부하와 정보 갱신 방식에 따라 뒤집힌다

#### 4.4.1 다품종 다단계 생산에서 CONWIP·POLCA가 항상 최선은 아니다

Xanthopoulos & Koulouriotis(2021)는 5단계 다제품 제조시스템에서 Base Stock, CONWIP, POLCA 및 hybrid 제어를 discrete-event simulation으로 비교했다. 이 모델은 원자재 buffer가 비지 않는다고 가정하고, 정보 전달은 즉시 이뤄진다고 가정한다. 따라서 외부 공급망과 유한 운송능력은 평가하지 않는다. [Advances in Production Engineering & Management, 16(4), 473–484](https://doi.org/10.14743/apem2021.4.414)

보고된 조건부 결과는 다음과 같다.

- 수요 도착률이 높고 setup이 큰 조건에서는 Base Stock이 좋은 성능을 보였다.
- 낮은 부하에서는 여러 방법 간 차이가 작았다.
- CONWIP은 finished-goods inventory가 가장 높게 나타난 조건이 있었다.
- hybrid 방식은 workload가 높을 때 민감하게 악화될 수 있었다.

이는 하나의 pull 제어를 모든 공정·부하 조건에 적용할 수 없음을 보여준다.

#### 4.4.2 실시간 정보를 더 자주 갱신해도 항상 좋아지지 않는다

Woschank, Dallasega, König & Hoffelner(2024)는 production control 시스템의 정보 갱신 빈도를 높이는 실험을 했다. 단일 제품의 4단계 생산라인에서 CONWIP, POLCA, Kanban 등을 비교했고, 총 8,100회 시뮬레이션 실행을 보고한다. [Flexible Services and Manufacturing Journal](https://doi.org/10.1007/s10696-024-09550-0)

논문은 갱신 주기를 더 짧게 할 때 다음과 같은 방향 차이를 보고한다.

- WIP는 비교한 제어 방식 모두에서 증가했다.
- CONWIP과 POLCA는 lead time이 증가하는 방향이었다.
- Kanban은 lead time이 감소하는 방향이었다.

따라서 정보 갱신 주기를 줄이는 것 자체가 모든 pull 제어에 유리하다고 볼 수 없다. 또한 논문은 추가 2,700회 실험이 “유의한 차이가 없었다(p<0.05)”고 적는다. 통상적인 0.05 유의수준 해석과 문장 표현이 서로 모순되므로, 이 문구는 원자료 확인 없이 재현 성공 또는 null 결과로 간주하지 않는다. 독립된 원자료와 실행 코드도 확인되지 않았다.

#### 4.4.3 고정 WIP 상한 대신 용량에 맞춰 동적으로 조정하면 개선될 수 있다

Bokor & Altendorfer(2025)는 multi-item, multi-stage make-to-order flow-shop에서 flexible capacity와 dynamic WIP cap을 결합했다. 4개 기계, stochastic demand·processing time, workload 기준 WIP를 사용하고, 959,616개 parameter combination에 각 10회 반복을 수행했다고 보고한다. [Flexible Services and Manufacturing Journal](https://doi.org/10.1007/s10696-024-09547-9)

이 연구는 고정 상한을 옹호하는 증거가 아니라, **용량이 바뀌면 WIP 상한도 조정해야 할 수 있다**는 반대 증거다. 논문은 workload-based ConWIP에 비해 flexible capacity와 WIP-cap adjustment를 함께 적용한 조건에서 비용이 최대 51~63% 개선된 결과를 보고한다. 다만 이 수치는 해당 연구의 parameter range에서 나온 값이다. 모델은 균형 flow-shop이며, 외부 트럭의 유한 용량이나 공급업체별 BOM 분기, 도크 대기를 별도 모델링하지 않는다. 따라서 51~63%를 자동차 inbound network의 기대 효과로 사용하면 안 된다.

동적 WIP 상한의 한 가지 형태는 다음과 같이 표현할 수 있다.

\[
W_c(t_c)=W_{\mathrm{norm}}
\left[
1+
\left(
\frac{C(t_c)-C_{\mathrm{norm}}}{C_{\mathrm{norm}}}
\right)R
\right]
\]

- \(W_c(t_c)\): 시점 \(t_c\)의 동적 WIP 한도
- \(W_{\mathrm{norm}}\): 정상 용량에서의 기준 WIP 한도
- \(C(t_c)\): 현재 사용 가능한 용량
- \(C_{\mathrm{norm}}\): 정상 용량
- \(R\): 용량 변화에 대한 WIP 한도 조정 비율

이 식은 해당 논문의 동적 조정 개념을 나타낸다. 트럭 수·도크 용량·공급업체 용량을 \(C(t_c)\)에 어떻게 통합할지는 프로젝트에서 별도로 정의해야 한다.

---

## 5. 숫자와 적용 가능 범위 요약

| 출처·방법 | 실험 또는 현장 조건 | 반대 증거·관찰 | 프로젝트에 직접 이식 가능한가? |
|---|---|---|---|
| Marek et al. 2001, Kanban/CONWIP | 4 station, 2 products, WSC 시뮬레이션 | CONWIP 12→11 cards에서 목표 처리량 미달; Kanban WIP 감소가 pre-shop 대기 이동을 동반 | 카드 임계점과 대기 경계 개념만 적용. 외부 운송은 미포함 |
| Jodlbauer & Huber 2008 | 6 stations, 10 products, 설비 가용성·setup·scrap 변화 | 기본 환경에서 CONWIP 우수, setup +50%에서는 DBR·Kanban·MRP가 일부 WIP 한도에서 역전 | 환경 변화에 따른 순위 역전만 적용. 유한 트럭은 미포함 |
| Thürer et al. 2019, load-based CONWIP | 6 stations, 90% 이용률, random routing, 96 scenarios×100 | 작업 수 대신 shop load를 제한하면 성능 개선; 작은 작업 선호 편향과 변수 상호작용 존재 | 작업 수와 표준 작업량을 분리하는 설계에 적용. 재료는 항상 존재한다고 가정 |
| Fernandes et al. 2020, lot synchronization | 6 stations, 89.2% 이용률, 432 scenarios×100 | 상한이 너무 낮으면 pool 대기 증가; lot synchronization 조합에서 blocking; starvation-avoidance가 개선 | release·공정 내 이동을 별도 제어하는 데 적용. 트럭은 미포함 |
| Thürer et al. 2019, POLC-A | 420 scenarios×100, 처리시간 변동성·계획 리드타임 오차 | authorization 날짜가 카드 기반 제어보다 납기 성능을 악화시킬 수 있음 | POLCA의 A 요소를 카드만 있는 구현과 분리해 테스트 |
| Fernandes et al. 2023, POLCA card allocation | 40 scenarios×100, 6 station, 90% 이용률 | 카드 배정·dispatching 통합과 MERD에서 지각률 11.31%→2.64% | 카드 배정 타이밍과 우선순위의 상호작용에 적용. A 요소·운송은 미포함 |
| Silva et al. 2016, milk-run Kanban | 실제 제조업체의 constant order-cycle Kanban | 지각 경로 50%→3%, CV 40%→16%, 평균 경로 31→25분 | 물류 변동성의 중요성에 직접 적용. 단일 제조업체 사례 |
| Thürer et al. 2022, multi-stage assembly | 다단계 assembly, Kanban·MRP·DBR·DDMRP 비교 | 병목 유무에 따라 최선 방법이 달라짐 | BOM·병목 민감성에 적용. 외부 운송은 미포함 |
| Xanthopoulos & Koulouriotis 2021 | 5단계 다제품, Base Stock·CONWIP·POLCA | 부하와 setup에 따라 순위가 달라짐; 원자재는 항상 사용 가능 | 다제품 부하 민감성만 적용. 공급망 제약은 미포함 |
| Woschank et al. 2024 | 단일 제품 4단계, 8,100 runs | 갱신 빈도를 높이면 WIP가 모든 방식에서 증가; lead time 방향은 방식별 상이 | 정보 갱신 실험 설계에 적용. 운송망은 미포함 |
| Bokor & Altendorfer 2025 | 4-machine multi-item flow-shop, 959,616 parameter combinations×10 | 용량 변화에 맞춘 dynamic WIP cap이 특정 조건에서 비용 개선 | 동적 상한 후보의 근거. 외부 트럭 용량은 미포함 |

### 숫자를 읽을 때의 주의

- 12개·11개 카드, 50%·3% 지각 경로, 51~63% 비용 개선은 각각 서로 다른 모델·현장·정의에서 나온 값이다. 서로 직접 비교할 수 없다.
- 문헌에서 자동차 inbound network에 대한 최적 카드 수, 보편적 안전계수, 최적 WIP/throughput 비율은 **not found**.
- 문헌의 많은 시뮬레이션은 6개 station 안팎의 flow-shop/job-shop이며, raw material이 항상 존재하거나 운송을 모델링하지 않는다. 프로젝트의 8.6일 유한 horizon, 트럭 휴식·도크 대기·다중 BOM 조건과 동일하지 않다.
- 별도 연구에서 보고한 효과 크기를 프로젝트의 예상 비용 절감률로 사용하면 안 된다.

---

## 6. 공개 데이터·benchmark·오픈소스 구현

### 6.1 공개적으로 재사용할 수 있는 자료

| 자료 | 접근·라이선스 | 재사용 가능 범위 | 제한 |
|---|---|---|---|
| Marek et al. (2001) WSC PDF | 공개 PDF: https://informs-sim.org/wsc01papers/122.PDF | Kanban/CONWIP의 4-station benchmark와 Arena/SIMAN 코드가 논문에 수록 | 코드의 별도 오픈소스 라이선스는 not found; Arena/SIMAN 실행환경 필요; 외부 트럭 없음 |
| Thürer et al. (2020) lot synchronization | 공개 저자 원고: https://eprints.lancs.ac.uk/id/eprint/138358/1/Fernandes_et_al_Text_Tables_Figures_Appendices_2019.pdf | 432 scenarios×100의 실험 구조와 결과를 확인 가능 | 온라인 supplement DOI가 언급되지만 원시 seed 데이터·실행 가능한 모델의 공개 여부는 not found |
| Xanthopoulos & Koulouriotis (2021) | 공개 논문: https://doi.org/10.14743/apem2021.4.414 | 5-stage 다제품 pull control 비교 결과; JaamSim 사용 | 논문에서 실행 가능한 JaamSim 모델 파일은 not found |
| Thürer et al. (2025) MFC | CC BY 4.0 공개 논문: https://doi.org/10.1007/s10696-024-09532-2 | order generation·release·authorization 구분과 통합 제어 실험 | 자체 모델은 운송·assembly를 생략; 원시 데이터·실행 코드 not found |
| Wang et al. (2021) POLCA | CC BY 공개 논문: https://doi.org/10.3390/su13063452 | POLCA 카드 산정식과 현장 사례 | 원자료는 “on demand”; 독립 실행 모델은 not found |
| Bokor & Altendorfer (2025) | CC BY 공개 논문: https://doi.org/10.1007/s10696-024-09547-9 | dynamic WIP cap 실험과 parameter range | 데이터는 합리적 요청 시 제공한다고 기재; 완전한 실행 코드 공개는 not found |
| Zaenglein (2000) MIT thesis | MIT DSpace: https://hdl.handle.net/1721.1/34710 | 자동차 외부 Kanban 현장 관찰 | 학위논문, 단일 현장, 별도 오픈 데이터·코드 라이선스 not found |

### 6.2 오픈소스 엔진과 구현

**1. prodsys**

- Repository: https://github.com/sdm4fzi/prodsys
- License: MIT, https://github.com/sdm4fzi/prodsys/blob/main/LICENSE
- 명시적 CONWIP 예제: https://github.com/sdm4fzi/prodsys/blob/main/examples/modelling_and_simulation/conwip_example.py
- 생산 시스템을 모델링하는 오픈소스 시뮬레이션 프레임워크이며, CONWIP 예제가 있어 baseline 재현의 출발점으로 쓸 수 있다.
- 이 저장소에서 명시적인 POLCA 또는 Kanban 예제는 **not found**. 예제 하나가 자동차 공급망 benchmark를 의미하지 않는다.

**2. JaamSim**

- Repository: https://github.com/jaamsim/jaamsim
- License: Apache-2.0, https://github.com/jaamsim/jaamsim/blob/master/LICENSE
- 범용 discrete-event simulation 엔진이다. Xanthopoulos & Koulouriotis(2021)가 JaamSim을 사용했다.
- 범용 엔진 자체가 검증된 CONWIP·POLCA·Kanban 구현을 제공하는 것은 아니다. 이 보고서에서 확인한 공개 자료 중 해당 논문의 완전한 실행 모델 파일은 **not found**.

**3. POLCA 공개 구현**

GitHub 검색과 공개 논문 조사에서, 외부 공급업체·유한 트럭·다중 BOM·도크·카드 반환시간을 모두 포함하는 재사용 가능한 오픈소스 POLCA 구현은 **not found**. 공개 논문은 대체로 Arena, Plant Simulation, SIMIO 또는 자체 시뮬레이션 모델을 사용하며, 실행 코드나 원시 seed 결과를 공개하지 않는 경우가 있다.

### 6.3 데이터 공개에 대한 결론

공개적으로 읽을 수 있는 논문과 재현 가능한 benchmark는 같은 것이 아니다.

- 논문 PDF에 카드 수와 시나리오가 기록되어 있어도 원시 이벤트 로그, seed, 모델 파일이 없으면 독립 재현은 어렵다.
- 오픈소스 DES 엔진이 있어도 pull 정책의 구현·검증은 별도 작업이다.
- 현재 확인한 자료에서 프로젝트와 동일한 자동차 inbound network의 공개 데이터셋(공장별 BOM, 공급업체 수요, 트럭 용량, 경로시간 분포, 도크 대기, 카드 위치, seed 포함)은 **not found**.

---

## 7. 프로젝트용 재현 실험

목표는 “WIP가 감소했는가?”만 확인하는 것이 아니다. **WIP 감소가 전체 비용과 OTIF를 개선하면서 병목·상류·조립을 굶기지 않았는가?**를 검증해야 한다.

### 7.1 Baseline

기준은 현재 사용 중인 dispatch·tour bundle·replenishment ranking 정책으로 한다.

- pull 카드·상한을 새로 적용하지 않는다.
- 트럭 수, 적재량, 운전·휴식 규칙, 도크, 공급업체·공장 용량, 초기 재고, 작업지시, BOM은 고정한다.
- 30초 tick, 24,780 ticks의 원래 8.6일 horizon을 유지한다.
- 각 실험 팔은 같은 seed 쌍과 같은 초기 상태를 사용한다.
- 난수는 수요·처리시간·운송시간·고장 등 외생 요인별 독립 stream으로 분리한다. 정책 변경으로 이벤트 발생 순서가 달라져도 한 stream의 난수 소비가 다른 stream을 바꾸지 않도록 한다.

### 7.2 비교 실험 팔

| 실험 팔 | 정책 정의 | 반드시 고정·기록할 것 |
|---|---|---|
| B0 | 현재 기준 정책 | 기존 dispatch 및 보충 순위 |
| K1 | 품목·공장·소비 지점별 Kanban | 카드 수, 컨테이너 크기, 소비 신호, 보충 주기 |
| C1 | 네트워크 또는 공장 구간 CONWIP | 카드 경계, 완료 시 카드 반환 시점 |
| C2 | 작업량 기준 CONWIP | 표준 작업량 정의, 작업량 한도, backlog 순서 |
| P1 | 공정 쌍 POLCA | A→B 카드 수, 실제 이동시간, 카드 반환시간 |
| P2 | POLCA + authorization date | A 요소의 earliest release date 계산 방식 |
| H1 | Kanban upstream + CONWIP 또는 POLCA downstream | 각 정책이 통제하는 의사결정 수준과 중복 통제 여부 |

K1, C1, C2, P1, P2를 한꺼번에 적용해 어떤 요소가 효과를 냈는지 알 수 없게 하지 않는다. 먼저 각각 단독 비교하고, 마지막에만 hybrid를 평가한다.

### 7.3 카드 수 sweep

한 가지 카드 수를 정답처럼 선택하지 말고 범위를 탐색한다. 아래 배수는 **이 프로젝트에서 제안하는 실험 격자**이며 문헌의 보편적 권장값이 아니다.

**Kanban**

\[
K_i(\alpha)=
\left\lceil
\frac{\bar d_i L_i(1+\alpha)}{C_i}
\right\rceil
\]

- \(\alpha\in\{0,0.1,0.25,0.5\}\)를 시험한다.
- \(L_i\)는 생산·출고·트럭 대기·주행·휴식·도크·하역을 반영한 실제 보충 리드타임 분포로 추정한다.
- 평균값 기반과 90·95 분위수 기반 산정 결과를 비교한다.
- 품목별 카드 수뿐 아니라 모든 BOM 구성품의 kit-ready 비율을 측정한다.

**CONWIP**

- 기준 WIP 또는 critical-WIP 추정치를 \(W_0\)로 두고, \(K_W\in\{0.75,1.0,1.25,1.5\}W_0\)를 시험한다.
- 작업 수 기준과 표준 작업량 기준을 분리한다.
- release pool 대기시간을 WIP 성과와 별도로 기록한다.
- 작업량 기준이 소형 작업만 통과시키는지, 긴 경로 작업이 계속 대기하는지 확인한다.

**POLCA**

- 실제 공정 쌍별 \(LT_A+MT_{AB}+LT_B+RT_{BA}\)로 기준 카드 수를 계산한다.
- 기준 카드 수의 0.8, 1.0, 1.2, 1.4배를 시험한다.
- authorization date가 있는 P2와 카드 기반 P1을 별도 비교한다.
- starvation-avoidance 예외를 별도 실험 팔로 둔다. 예외 카드를 썼을 때 상한을 초과한 시간과 이후 카드 회수시간을 기록한다.

### 7.4 Held-out case

- **보정용:** EU-LEIPZIG에서 카드 수·안전계수·dispatching을 보정한다.
- **Held-out:** BMW Spartanburg board를 보정에 사용하지 않고 별도 평가한다. held-out seed는 보정 seed와 분리하고, 결과를 보기 전 카드 수를 동결한다.
- **운송 스트레스:** held-out 평가에 트럭 가용 대수를 기준 대비 20% 줄이고, 운송시간 CV를 기준 대비 1.5배로 높인 별도 stress arm을 추가한다. 이 수치는 문헌의 최적값이 아니라 프로젝트에서 사전에 고정할 스트레스 테스트 설정이다.
- **일반화 확인:** 한 board에서 찾은 카드 수를 다른 board에 재튜닝 없이 적용해 성능이 유지되는지 확인한다. 각 board에 맞춰 카드를 다시 최적화한 결과와도 비교한다.

### 7.5 반드시 수집할 결과

**비용·납기**

- 총 비용과 구성요소(정지, 지각, 트럭, 재고)
- OTIF
- due date가 run 안에 있는 작업의 완료 여부
- 완료된 작업과 run 종료 시 미완료 작업의 분리
- 운송비·재고비 감소가 정지·지각 비용 증가를 상쇄하는지

**공정별 흐름**

- station별 starvation ticks와 원인
- station별 blocking ticks와 원인
- 병목 공정 이용률
- 작업장 WIP와 pre-shop backlog
- 작업 수 기준 WIP와 표준 작업량 기준 WIP
- BOM kit-ready 비율 및 품목별 부족시간

**운송**

- 트럭별 busy/idle/대기/휴식 시간
- 적재율과 빈 운행률
- 도크 대기열·하역 대기시간
- 카드 반환시간과 실제 부품 도착시간의 차이
- 카드가 downstream 또는 운송 중에 묶여 있는 시간

### 7.6 종료 시점의 미완료 작업을 따로 평가

프로젝트의 지각 비용은 작업지시가 닫힐 때 한 번 부과된다. 따라서 horizon 종료 때 미완료인 작업은 이미 due date를 넘겼더라도 해당 장부에서 지각 비용이 0일 수 있다. 이 구조에서는 어떤 정책이 작업을 미완료 상태로 남겨 비용을 뒤로 미루는 효과가 생길 수 있다.

원래 장부는 유지하되, 비교용 보조 지표로 다음 terminal accrued lateness를 별도 계산한다.

\[
C_{\mathrm{late,open}}(H)=
\sum_{j\in\mathcal O_H}
\max(0,H-d_j)\,q_j\,r_j
\]

- \(\mathcal O_H\): horizon \(H\) 종료 시 미완료 작업 집합
- \(d_j\): 작업지시 due tick
- \(q_j\): 작업 수량
- \(r_j\): 단위 지각 비용률

이 값은 기존 장부를 대체하는 것이 아니라, run 종료로 인한 우측 검열(right censoring)을 드러내는 보조 결과다. OTIF·완료율·미완료 작업 수도 함께 보고한다.

### 7.7 사전 등록할 무효화 조건

다음 중 하나가 나타나면 해당 pull 정책 또는 그 고정 상한을 채택하지 않는다.

1. WIP는 감소하지만, 총 비용이 사전 등록한 허용 범위를 넘어서 증가한다.
2. OTIF가 사전 등록한 허용 마진보다 악화된다.
3. 병목 또는 조립 공정의 starvation ticks가 늘고, 그 원인이 카드·운송 승인 부족으로 확인된다.
4. 대기시간이 공장 내부에서 pre-shop pool, 공급업체 backlog, 운송 대기열로 이동했을 뿐 전체 주문 리드타임이 줄지 않는다.
5. 트럭·도크·운전·휴식 제약 위반이나 새 blocked work order가 생긴다.
6. 보정 board에서는 성능이 좋지만 held-out board에서 비용·OTIF·starvation이 악화된다.
7. 하나의 고정 카드 수가 board마다 크게 다른 최적값을 요구하고, 공통 상한으로 판정 계약을 통과하지 못한다.
8. 미래 운송시간이나 미래 수요를 알아야만 성능이 좋아지는 것으로 나타난다.

프로젝트의 판정 계약에 있는 상대 비용 한도, OTIF 허용 마진, 신규 법규 위반 금지, 신규 blocked work order 금지를 그대로 hard gate로 둔다. 이 보고서는 임의의 비용·OTIF 합격 수치를 추가하지 않는다.

---

## 8. 확립된 결과와 논쟁 중인 주장

### 확립된 결과

- CONWIP·Kanban·POLCA는 서로 다른 제어 결정을 제한한다. 하나의 WIP 숫자로 동일시하면 공정한 비교가 아니다. [Thürer et al. (2025)](https://doi.org/10.1007/s10696-024-09532-2)
- 상한을 낮추면 공정 내부 WIP는 감소할 수 있지만, pre-shop pool 대기가 늘어 총 리드타임이 악화될 수 있다. [Marek et al. (2001)](https://informs-sim.org/wsc01papers/122.PDF); [Fernandes et al. (2020)](https://doi.org/10.1080/00207543.2019.1685701)
- POLCA 카드가 downstream에 묶여 있으면 upstream에 작업이 있어도 starvation이 발생할 수 있고, starvation avoidance는 상한 초과를 허용한다. [Fernandes et al. (2023)](https://doi.org/10.1080/09537287.2021.1995635)
- 실제 constant-cycle Kanban 사례에서 물류 변동성이 초기 실패의 원인으로 확인됐다. [Silva et al. (2016)](https://doi.org/10.1080/09537287.2016.1165302)
- 카드 수, 작업량 측정, backlog sequencing, lot transfer policy는 서로 상호작용한다. [Thürer et al. (2019)](https://doi.org/10.1080/21681015.2019.1576784); [Fernandes et al. (2020)](https://doi.org/10.1080/00207543.2019.1685701)

### 조건부·논쟁 중인 결과

- Kanban, CONWIP, POLCA 중 어느 것이 가장 좋은지는 병목·수요·setup·제품 믹스·라우팅·정보 갱신 빈도에 따라 달라진다. [Jodlbauer & Huber (2008)](https://doi.org/10.1080/00207540600609297); [Thürer et al. (2022)](https://doi.org/10.1080/00207543.2021.1965107); [Xanthopoulos & Koulouriotis (2021)](https://doi.org/10.14743/apem2021.4.414)
- 작업량 기준 CONWIP은 작업 수 기준보다 나을 수 있지만, 작은 작업 우선 통과와 평균 지각시간 증가가 나타날 수 있다. [Thürer et al. (2019)](https://doi.org/10.1080/21681015.2019.1576784); [Fernandes et al. (2020)](https://doi.org/10.1080/00207543.2019.1685701)
- POLCA authorization 요소는 카드만 있는 POLC보다 지각 성능을 악화시킬 수 있다. 그러나 모든 공정·dispatching 조건에서 같은 결과가 보장되는 것은 아니다. [Thürer et al. (2019)](https://doi.org/10.1007/s10845-018-1402-2)
- 동적 WIP 상한과 유연 용량은 일부 균형 flow-shop 조건에서 효과적이지만, 외부 트럭 용량 제한이 있는 공급망에서도 같은 개선이 나타날지는 not found. [Bokor & Altendorfer (2025)](https://doi.org/10.1007/s10696-024-09547-9)

### 일반적 관행이지만 보편 법칙은 아닌 것

- Kanban 카드 수를 평균 수요×보충 리드타임÷컨테이너 용량으로 정하는 방식.
- POLCA 카드 수를 셀 간 계획 리드타임과 이동·반환시간을 이용해 산정하는 방식.
- 안전계수를 평균 수요에 곱해 카드 수를 늘리는 방식.
- 고정 CONWIP 상한을 기준 WIP나 critical WIP에 맞춰 정하는 방식.

이 관행들의 보편적 최적 안전계수, 트럭 네트워크용 최적 카드 수, 여러 board에 공통으로 쓸 수 있는 최적 상한은 **not found**.

### 독립 재현 실패에 대한 판정

공개 자료에서 동일한 자동차 다단계·유한 트럭 benchmark를 서로 독립된 연구팀이 별도 코드로 재현해 pull 방법의 효과가 실패한 사례는 **not found**. 현재 확인한 것은 독립 재현 실패보다는 모델 가정이 바뀌면 결과가 악화되거나 순위가 역전되는 조건부 결과, 원자료가 공개되지 않은 연구, POLCA 요소가 생략된 비교다.

---

## 9. 참고문헌 및 원문 링크

1. Marek, R. P., Elkins, D. A., & Smith, D. R. (2001). “Understanding the Fundamentals of Kanban and CONWIP Pull Systems Using Simulation.” Proceedings of the Winter Simulation Conference. https://informs-sim.org/wsc01papers/122.PDF
2. Jodlbauer, H., & Huber, A. (2008). “Service-level performance of MRP, Kanban, CONWIP and DBR due to parameter stability and environmental robustness.” International Journal of Production Research, 46(8), 2179–2195. https://doi.org/10.1080/00207540600609297
3. Thürer, M., et al. (2019). “On the Meaning of ConWIP Cards: An Assessment by Simulation.” Journal of Industrial and Production Engineering. https://doi.org/10.1080/21681015.2019.1576784
4. Thürer, M., et al. (2019). “Parts feeding in two-stage assembly system: an assessment by simulation.” Journal of Industrial and Production Engineering, 36(7). https://doi.org/10.1080/21681015.2019.1695152
5. Thürer, M., Fernandes, N. O., Stevenson, M., Silva, C., & Carmo-Silva, S. (2019). “POLC-A: An Assessment of POLCA’s Authorization Element.” Journal of Intelligent Manufacturing, 30, 2435–2447. https://doi.org/10.1007/s10845-018-1402-2
6. Fernandes, N. O., Thürer, M., Stevenson, M., & Carmo-Silva, S. (2020). “Lot Synchronization in Make-to-Order Shops with Order Release Control: An Assessment by Simulation.” International Journal of Production Research. https://doi.org/10.1080/00207543.2019.1685701
7. Fernandes, N. O., Thürer, M., & Stevenson, M. (2023; online first 2021). “On the Integration of Card-Allocation and Dispatching Decisions in POLCA Systems: An Assessment by Simulation.” Production Planning & Control. https://doi.org/10.1080/09537287.2021.1995635
8. Thürer, M., Fernandes, N. O., & Stevenson, M. (2022). “Production planning and control in multi-stage assembly systems: an assessment of Kanban, MRP, OPT (DBR) and DDMRP by simulation.” International Journal of Production Research. https://doi.org/10.1080/00207543.2021.1965107
9. Xanthopoulos, D., & Koulouriotis, D. (2021). “A comparative study of different pull control strategies in multi-product manufacturing systems using discrete event simulation.” Advances in Production Engineering & Management, 16(4), 473–484. https://doi.org/10.14743/apem2021.4.414
10. Silva, C., Ferreira, L. M., Thürer, M., & Stevenson, M. (2016). “Improving the logistics of a constant order-cycle kanban system.” Production Planning & Control, 27(7–8), 650–659. https://doi.org/10.1080/09537287.2016.1165302
11. Zaenglein, R. W. (2000). “External Kanban Systems in Automotive Assembly.” MIT Master’s Thesis. https://hdl.handle.net/1721.1/34710
12. Wang, W. et al. (2021). “Implementation of POLCA Integrated QRM Framework for Optimized Production Performance—A Case Study.” Sustainability, 13(6), 3452. https://doi.org/10.3390/su13063452
13. Woschank, M., Dallasega, P., König, A., & Hoffelner, M. (2024). “Potentials of using real-time data to increase the update frequency of production control systems.” Flexible Services and Manufacturing Journal. https://doi.org/10.1007/s10696-024-09550-0
14. Bokor, T., & Altendorfer, K. (2025). “Extending ConWIP by flexible capacity and WIP-cap adjustment for a make-to-order multi-item multi-stage production system.” Flexible Services and Manufacturing Journal. https://doi.org/10.1007/s10696-024-09547-9
15. Thürer, M., Fernandes, N. O., Lödding, H., & Stevenson, M. (2025). “Material flow control in make-to-stock production systems: an assessment of order generation, order release and production authorization by simulation.” Flexible Services and Manufacturing Journal. https://doi.org/10.1007/s10696-024-09532-2

---

## 10. 이 관점이 프로젝트 판단을 바꾸는 것

| 프로젝트에 대한 권고 | 근거 출처 |
|---|---|
| WIP 상한을 생산능력 균형화로 부르지 말고, release·보충·승인 제어로 구분한다. | [Thürer et al. (2025)](https://doi.org/10.1007/s10696-024-09532-2) |
| 공장 WIP, pre-shop backlog, 재고, 운송 중 재고를 따로 측정한다. | [Marek et al. (2001)](https://informs-sim.org/wsc01papers/122.PDF); [Fernandes et al. (2020)](https://doi.org/10.1080/00207543.2019.1685701) |
| CONWIP은 작업 수 기준과 표준 작업량 기준을 모두 시험하고, 작은 작업만 먼저 통과시키는 편향을 확인한다. | [Thürer et al. (2019)](https://doi.org/10.1080/21681015.2019.1576784); [Fernandes et al. (2020)](https://doi.org/10.1080/00207543.2019.1685701) |
| Kanban은 품목별 보충 리드타임 분포와 트럭·도크 변동성을 포함해 카드 수를 산정한다. | [Silva et al. (2016)](https://doi.org/10.1080/09537287.2016.1165302); [Zaenglein (2000)](https://hdl.handle.net/1721.1/34710) |
| POLCA 카드 수에는 공정 이동시간과 카드 반환시간을 반영하고, Authorization 날짜는 별도 실험한다. | [Wang et al. (2021)](https://doi.org/10.3390/su13063452); [Thürer et al. (2019)](https://doi.org/10.1007/s10845-018-1402-2) |
| 카드 부족으로 병목이 굶는 상황을 측정하고, starvation-avoidance 예외를 별도 실험한다. | [Fernandes et al. (2023)](https://doi.org/10.1080/09537287.2021.1995635); [Fernandes et al. (2020)](https://doi.org/10.1080/00207543.2019.1685701) |
| 모든 BOM 부품의 kit-ready 상태와 품목별 부족시간을 측정한다. | [Thürer et al. (2019), parts feeding](https://doi.org/10.1080/21681015.2019.1695152); [Thürer et al. (2022)](https://doi.org/10.1080/00207543.2021.1965107) |
| 고정 상한을 채택하기 전에 다른 board와 운송 스트레스 held-out에서 재검증한다. | [Jodlbauer & Huber (2008)](https://doi.org/10.1080/00207540600609297); [Bokor & Altendorfer (2025)](https://doi.org/10.1007/s10696-024-09547-9) |
| WIP 감소만으로 성공 판정하지 않고, 총 비용·OTIF·미완료 작업·정지·운송 대기까지 함께 판정한다. | [Marek et al. (2001)](https://informs-sim.org/wsc01papers/122.PDF); [Fernandes et al. (2020)](https://doi.org/10.1080/00207543.2019.1685701) |

**최종 판단:** 현재 프로젝트에서 pull control은 도입 여부를 먼저 결정할 만능 정책이 아니라, 기준 정책과 비교해 검증해야 할 후보 레버다. 가장 위험한 구현은 공장 전체에 단일 WIP 숫자를 두고, 운송 중 재고·BOM 동기화·카드 반환시간·병목 starvation을 무시하는 것이다. 우선 작업량 기준 CONWIP, 품목별 Kanban, 공정 쌍 POLCA를 각각 분리해 시험하고, 유한 트럭과 BOM-kit readiness를 포함한 held-out 결과에서만 채택 여부를 결정해야 한다.
