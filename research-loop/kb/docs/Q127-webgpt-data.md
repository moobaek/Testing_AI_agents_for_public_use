---
id: Q127-webgpt-data
question_id: Q127
domain: logistics
source: webgpt-data
title: 서플라이어 파크 — 라인 옆 버퍼의 하한 · 상한과 2시간마다 다시 짜는 배송
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q127 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q127 — 공개 데이터 · 벤치마크 · 오픈소스 관점 보고서

## 1. 범위와 결론

### 1.1 이번 보고서의 범위

같은 저장소의 기존 일반 조사본인 [Q127/webgpt.md](https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q127/webgpt.md)를 먼저 읽었다. 그 문서는 IRP의 일반 정의, 시간-재고 우선순위, BOM/키팅 관련 문헌, 단일제품 IRP 벤치마크와 기본 실험 논리를 이미 다루고 있으므로 여기서는 그 이론 조사를 반복하지 않는다. 이번 문서는 **실제로 내려받거나 실행할 수 있는 데이터·인스턴스·경쟁 과제·코드·재현 패키지**에 초점을 둔다. [S00]

### 1.2 핵심 결론

1. **공개 자료에서 TSS(time-to-safety-stock) 우선순위와 같은 차량 BOM 부품을 묶는 우선순위를 동일한 자동차 라인피딩 데이터에서 직접 비교한 연구·벤치마크는 not found.** 공개 자료는 대체로 재고·운송(IRP) 축, BOM·다단계 제품 축, 경로 최적화 축 중 하나만 강하게 검증한다.
2. 사용자가 제시한 Wang & Chen(2019)의 supplier-park packed-parts delivery 문제는 현장 문제와 가장 가깝다. 그러나 이 조사에서 그 논문의 재사용 가능한 원시 인스턴스, 코드, 재현 패키지, 별도 데이터 라이선스는 not found. [S01]
3. 자동차 BOM을 실제 구조로 검증할 수 있는 가장 유용한 공개 자료는 Quetschlich, Moetz, Otto의 Volkswagen 생산 네트워크 데이터다. 28,049개 제품 항목, 12개 노드, 11개 네트워크 간선, 14일 수요, 중첩 BOM을 제공하며 데이터는 CC BY 4.0으로 공개되어 있다. 다만 시간 해상도는 일 단위이고, 30초·2시간 재계획·실제 트럭 경로를 직접 검증하지는 못한다. [S03][S04]
4. 재고·운송을 함께 검증하는 공개 자료 중 규모가 큰 것은 Renault의 71개 다품목 IRP 인스턴스와 ROADEF/EURO 2016, DIMACS 2021, 연속시간 IRP 자료다. 이들은 안전재고·재고용량·운송시간·차량 제약을 검증하는 데 쓸 수 있지만 BOM 완결성은 표현하지 않는다. [S05][S06][S07][S16][S17][S18]
5. 오픈소스 구현은 용도가 나뉜다. InventoryRoutingLNS.jl은 다품목 IRP의 참고 구현이고, PyVRP는 경로 하위 문제의 고성능 솔버이며, DIMACS IRP verifier는 대회 해답 검증기다. 어느 것도 공급자 파크·라인사이드 재고·차량별 BOM 완결성을 모두 구현한 완제품은 아니다. [S08][S09][S19][S20][S23][S24]
6. 따라서 현재 가장 타당한 실험 가설은 **TSS를 안전 제약/긴급도 게이트로 두고, 그 게이트를 통과한 후보 사이에서 BOM-window 완결 기여도를 보조 우선순위로 쓰는 하이브리드**다. 이것은 공개 연구로 입증된 우월성이 아니라, 공개 자료의 검증 범위를 결합해 도출한 실험 제안이다.

### 1.3 증거 수준 구분

| 구분 | 이번 조사에서 확인된 것 | 해석 |
|---|---|---|
| 확립된 모델 요소 | 재고 수지, 하한/상한 재고, 시간별 수요, BOM 소요량, 다품목 운송, 차량 용량은 각각 공개 연구와 벤치마크에 존재한다. [S02][S03][S11][S16][S18][S22] | 각 요소를 별도로 검증할 수 있다. |
| 일반적 구현 관행 | 재고 하한까지의 예상 시간으로 품목 긴급도를 계산하고, BOM 충족/키트 준비도를 차량·주문 단위로 계산하는 방식은 이 문제에 자연스럽다. | 다만 점수식과 우선순위 조합은 구현별 선택이다. |
| 직접 검증되지 않은 주장 | TSS-only와 BOM-cohesion-only 중 어느 것이 더 낮은 정지·지각 비용을 만드는지, 또는 최적 가중치가 얼마인지 공개 head-to-head 결과는 not found. | 프로젝트 시뮬레이터에서 paired-seed 실험이 필요하다. |
| 자료상의 불확실성 | 일부 벤치마크는 데이터 라이선스 미표기, BKS 누락, 논문 preprint와 최종본의 수치 차이, 설명서 변수명 오류가 있다. | 원본 파일·버전·체커를 고정해야 재현 가능하다. |

## 2. (a) 의사결정 단위와 의사결정 시점의 정보

### 2.1 두 우선순위는 서로 다른 단위를 본다

- **TSS 우선순위**는 품목/라인사이드 버퍼 \(i\) 단위다. 현재고와 예측 소비, 확정 입고를 이용해 재고가 안전 하한 \(L_i\)에 처음 도달하는 시점을 계산한다. 가장 먼저 하한을 건드릴 품목을 먼저 보충하는 방식이다.
- **BOM cohesion 우선순위**는 차량·작업지시 \(v\) 또는 같은 생산 순서 구간의 BOM 묶음 단위다. 어떤 배송이 들어오면 그 차량/작업지시의 부족 부품 중 몇 개가 충족되고, 그 결과 조립 시작 가능 상태가 얼마나 늘어나는지를 본다.
- 따라서 두 정책은 동일한 점수의 경쟁이 아니다. TSS는 품목별 안전재고 위험을, BOM은 다품목 상호보완성과 조립 가능성을 측정한다. Wang et al.(2025)은 자동차 조립 순서, BOM, TAKT를 이용해 품목별 시변 수요를 구성하지만, TSS 우선순위와 차량별 BOM 묶음 우선순위를 직접 비교하지는 않는다. [S02]

### 2.2 2시간 재계획에서 사용할 수 있는 정보

사용자 시뮬레이터의 1틱은 30초이므로 2시간 재계획 주기는 240틱이다. 매 의사결정 시점 \(t\)에서 다음 항목을 **그 시점에 이미 알 수 있는 정보**와 **예측/미확정 정보**로 나눠 고정해야 한다.

| 정보 | 결정 시점에 이용할 값 | 자료 근거와 한계 |
|---|---|---|
| 버퍼 재고 | 품목별 현재고 \(I_i(t)\), 안전 하한 \(L_i\), 용량 상한 \(U_i\) | ROADEF는 탱크 안전수준과 최대 용량을, 연속시간 IRP는 연속시간 재고 상태와 용량을 모델링한다. [S16][S17][S11] |
| 소비 수요 | 확정된 생산 순서·차종·TAKT·스테이션별 BOM 소요량, 또는 해당 구간의 예측 소비 | Wang et al.(2025)은 120개 작업장, 6개 기본 차종, 1.5분 TAKT와 1~2시간 전에 확정되는 생산계획을 설명한다. [S02] |
| BOM 관계 | 차량/작업지시별 부품 소요량 \(a_{iv}\), 다단계 하위 BOM, 품목별 필요 시점 | Quetschlich et al.의 공개 데이터는 중첩 BOM과 다단계 공급 네트워크를 제공하지만 일 단위다. [S03][S04] |
| 입고 파이프라인 | 확정 출발·도착 예정 시각, 입고 수량, 공급자·경유지 | Renault IRP, ROADEF는 재고와 운송을 결합하지만, Renault 데이터는 자동차 부품의 차량별 BOM이 아니다. [S05][S06][S16][S17] |
| 포장·차량 | 포장 단위, 품목 부피/중량, 차량 용량, 적재 가능 품목 | Wang & Chen(2019) 및 Wang et al.(2025)은 포장 단위/차량 용량을 다루지만 공개 원시 데이터는 not found. [S01][S02] |
| 경로·인력 | 공급자 위치, 주행시간, 도크/적재시간, 운전자·차량 가용성 | ROADEF는 분 단위 운송·운전자·트레일러 제약을 포함한다. PyVRP는 경로 하위 문제를 다룰 수 있으나 시간의존 이동시간과 일부 운행시간 규칙은 기본 공개 기능의 범위 밖이다. [S16][S17][S26][S27] |
| 미래 정보 | 결정 시점에 확정된 1~2시간 생산 순서만 확정값으로 사용하고, 이후는 예측값으로 구분 | 2025 자동차 IRP 논문은 생산계획이 1~2시간 전에 확정된다고 설명한다. 그 이후의 실제 생산순서·지연을 미리 아는 것으로 취급하면 정보 누출이다. [S02] |

**중요한 BOM 해석:** 한 차량의 BOM 전체 부품이 같은 시각에 소비되는 것은 아니다. 엔진·변속기·시트·배터리 등은 라인상의 서로 다른 위치와 시점에서 필요할 수 있다. 그러므로 “같은 차량 BOM을 함께”라는 정책은 차량의 모든 BOM을 한 트럭에 무조건 동시 적재하는 규칙이 아니라, **다음 2시간 또는 다음 조립 시작 시점까지 필요한 BOM 부분집합을 함께 충족시키는 규칙**으로 정의해야 한다. Wang et al.(2025)의 TAKT·작업장별 소비 모델이 이 구분의 근거다. [S02]

## 3. (b) 재현 가능한 운영 정의와 수식

이 절의 수식은 공개 모델의 재고 수지·BOM·용량 요소를 사용자가 30초 틱·2시간 재계획 시뮬레이터에 옮길 수 있게 정리한 **실험용 정의**다. \(P^{TSS}\)와 \(P^{BOM}\)은 문헌에서 통일된 표준 점수라고 주장하지 않는다.

### 3.1 재고 궤적과 time-to-safety-stock

품목 \(i\)의 결정 시점 \(t\) 이후 예측 재고를 다음처럼 둔다.

\[
\widehat I_i(t+\tau\mid t)
=
I_i(t)
+
\sum_{k:\,ETA_{ki}\le t+\tau} q_{ki}
-
\sum_{u=t+1}^{t+\tau}\widehat d_i(u\mid t)
\]

기호와 단위:

| 기호 | 정의 | 단위 |
|---|---|---|
| \(I_i(t)\) | 시점 \(t\)의 품목 \(i\) 현재고 | 개/세트 |
| \(L_i\) | 품목 \(i\)의 안전재고 하한 | 개/세트 |
| \(U_i\) | 품목 \(i\)의 라인사이드 버퍼 용량 상한 | 개/세트 |
| \(q_{ki}\) | 입고 \(k\)가 공급하는 품목 \(i\)의 수량 | 개/세트 |
| \(ETA_{ki}\) | 입고 \(k\)의 품목 \(i\) 도착 시각 | 틱 |
| \(\widehat d_i(u\mid t)\) | 시점 \(t\)에서 예측한 틱 \(u\)의 품목 \(i\) 소비량 | 개/틱 |
| \(\tau\) | 현재 시점 이후 경과 시간 | 틱 |

안전재고 도달 시간은 첫 하한 교차 시점으로 정의한다.

\[
TSS_i(t)
=
\min\{\tau\ge 0:\widehat I_i(t+\tau\mid t)\le L_i\}
\]

- 이미 \(I_i(t)\le L_i\)이면 \(TSS_i(t)=0\).
- 평가 구간 안에 하한을 넘지 않으면 \(TSS_i(t)=+\infty\) 또는 관측 구간 끝에서 우측 검열된 값으로 기록한다.
- 입고가 없고 소비가 일정한 \(r_i>0\) 개/틱이면 다음 단순식으로 환산된다.

\[
TSS_i(t)=\frac{I_i(t)-L_i}{r_i}
\]

실제 정책에서는 확정 입고를 재고 궤적에 포함해야 한다. 단순히 현재고를 평균 소비율로 나누면 예정 입고가 임박한 품목을 과도하게 긴급하다고 판단할 수 있다. 연속시간 IRP와 ROADEF 모델은 각각 연속시간 재고/용량 및 시간별 재고/안전수준을 명시적으로 다룬다. [S11][S16][S17]

배송 후보 \(s\)의 예상 도착 시각을 \(ETA_s\)라 하면, 품목별 안전재고 여유는 다음과 같다.

\[
Slack_i(s)=TSS_i(t)-ETA_s
\]

\(Slack_i(s)<0\)이면 해당 배송이 도착하기 전에 안전 하한을 침범할 것으로 예측된다. 이는 배송을 실제로 실행할 수 있는지 판단하는 데 TSS 자체보다 직접적인 값이다.

TSS-only 기준선은 후보 품목을 \(TSS_i\) 오름차순으로 정렬한다. 동률이면 기존 정책의 거리·트럭 시간·비용 기준을 적용한다. 선택 가능한 점수식 예시는 다음과 같지만, 이것은 표준 문헌 점수가 아니라 구현 선택이다.

\[
P_i^{TSS}=\frac{1}{TSS_i+\epsilon}
\]

여기서 \(\epsilon\)은 0으로 나누는 것을 막는 1틱 등의 작은 양수다.

### 3.2 BOM-window readiness와 배송의 한계 기여

차량/작업지시 \(v\)에 대해 품목 \(i\)가 필요한 수량을 \(a_{iv}\)개/차량, 작업지시 수량을 \(Q_v\)대라고 둔다. 부품이 필요한 시각은 스테이션·생산순서·TAKT로 정한다.

\[
Need_{iv}= \text{차량/작업지시 }v\text{에 대한 품목 }i\text{의 필요 시각}
\]

현재 의사결정 구간 \(H=240\)틱(2시간)에서 평가할 BOM 부분집합은 다음과 같다.

\[
B_v(t,H)=\{i: t<Need_{iv}\le t+H\}
\]

시점 \(t\)의 재고와 \(Need_{iv}\)까지 도착할 확정 입고를 고려해 차량/작업지시 \(v\)에 배분 가능한 수량을 \(Avail_{iv}(t,Need_{iv})\)라 둔다. 이 값은 물리적 로트 추적이 아니라 품목별 재고를 작업지시별로 나누어 보는 회계상 배분량이다.

\[
R_v(t)=
\mathbf 1
\left[
\forall i\in B_v(t,H):
Avail_{iv}(t,Need_{iv})\ge a_{iv}Q_v
\right]
\]

\(R_v(t)=1\)이면 해당 시간창에서 필요한 BOM이 모두 충족되어 차량/작업지시가 준비된 상태다. 배송 후보 \(s\)를 실행했을 때 새로 준비되는 작업지시 수를 다음처럼 정의한다.

\[
\Delta K_s
=
\sum_v w_v
\left[
R_v(t\mid s)-R_v(t\mid \text{hold})
\right]
\]

여기서 \(w_v\)는 작업지시 가중치(기본값 1 또는 due-time 가중치), \(s\)는 후보 배송/투어, hold는 해당 후보를 실행하지 않는 분기다. 경로시간으로 정규화한 예시 점수는 다음과 같다.

\[
P_s^{BOM}=\frac{\Delta K_s}{\Delta T_s+\epsilon}
\]

\(\Delta T_s\)는 후보 배송을 실행하는 데 추가되는 트럭 시간(틱)이다. 이 점수는 “같은 차량 BOM 부품을 묶어 운송한다”는 문구를 **같은 2시간/조립 시작 창에서 실제로 준비 가능한 작업지시 수를 얼마나 늘리는가**로 바꾼 것이다.

Quetschlich et al.(2021)은 다단계 BOM의 부모·자식 제품 소요량, 품목 그룹, 작업의 입력/출력 그룹, 동시 출력 제약을 일반 모델로 표현한다. 이 구조는 BOM 관계를 데이터로 검증하는 데 유용하지만, 논문이 \(\Delta K_s\)라는 dispatch priority score를 제안하거나 TSS와 비교한 것은 아니다. [S03]

### 3.3 포장 단위와 버퍼 상·하한

품목별 원포장 단위가 \(p_i\)이고 배송 후보가 \(m_{si}\)개 포장을 싣는다면,

\[
q_{si}=m_{si}p_i,\qquad m_{si}\in\mathbb Z_{\ge0}
\]

트럭 용량 제약은 예를 들어 부피 기준으로,

\[
\sum_i v_iq_{si}\le Cap_s
\]

로 둔다. \(v_i\)는 품목 1개당 부피, \(Cap_s\)는 트럭의 적재 부피다. 배송 후 모든 이벤트 시점에서,

\[
L_i\le I_i(\tau)\le U_i
\]

를 확인한다. 실제 시뮬레이터에서 배송이 소비보다 먼저 재고에 반영되는지, 하역 완료 후 반영되는지에 따라 상한 검사의 이벤트 순서가 달라진다. DIMACS IRP 문서는 배송/소비 순서를 명시하지만, 그 문서에는 재고수지 변수 설명과 수식 사이의 기호 불일치가 있으므로 원문 기호를 그대로 복사하지 말고 프로젝트 이벤트 순서로 다시 정의해야 한다. [S18]

### 3.4 비교할 정책의 의미

| 정책 | 의사결정 우선순위 | 장점 | 실패 모드 |
|---|---|---|---|
| TSS-only | \(TSS_i\)가 짧거나 \(Slack_i(s)\)가 작은 품목 우선 | 품목별 안전재고 하한 침범을 직접 방어 | 다음 차량의 마지막 부족 부품이 아니더라도 재고가 낮은 품목을 먼저 배송할 수 있음 |
| BOM-window-only | \(\Delta K_s\) 또는 \(P_s^{BOM}\)가 큰 배송 우선 | 여러 부품이 거의 준비된 차량/작업지시를 완결해 조립 시작 가능성을 높임 | 안전 하한을 곧 침범할 다른 품목을 미룰 수 있고, 필요 시점보다 너무 일찍 배송해 상한·보유비용을 악화시킬 수 있음 |
| TSS gate + BOM tie-break | \(Slack_i(s)\le 0\) 또는 안전 마진 미만인 후보를 먼저 보호하고, 나머지에서 BOM 기여도 우선 | 안전재고와 다품목 상호보완성을 분리해 처리 | 안전 마진과 BOM 가중치가 잘못 설정되면 TSS-only 또는 BOM-only보다 나쁠 수 있음 |

**표준 여부:** 재고 수지, 안전재고 하한, 저장 용량, BOM 소요량은 확립된 모델 요소다. 반면 \(P_i^{TSS}\), \(P_s^{BOM}\), 이 둘을 결합하는 가중치/사전식 규칙은 이 보고서의 실험 정의다. 공개 문헌에서 통일된 표준 점수나 직접 비교 결과는 not found. [S02][S03][S11][S16]

## 4. (c) 공개된 수치 범위와 전이 가능성

| 자료/연구 | 공개된 수치 | 이 프로젝트로 옮길 수 있는 것 | 그대로 옮길 수 없는 것 |
|---|---|---|---|
| Wang et al.(2025), 자동차 부품 IRP | SAIC 사례: 120개 작업장, 6개 기본 차종, 1.5분 TAKT, 생산계획은 1~2시간 전에 확정. 제안한 BPL은 best-known lower bound 대비 평균 gap 4.42%, 직접 CPLEX 풀이보다 계산시간 90% 이상 감소, ML 보조가 평균 계산시간을 13% 줄였다고 보고한다. [S02] | BOM·생산순서·TAKT로 품목별 시변 수요를 만들 수 있다는 점. 1.5분은 이 프로젝트의 30초 틱으로 3틱이며, 1~2시간 계획확정은 2시간 재계획과 유사한 정보창이다. | 4.42%는 알고리즘의 lower-bound gap이지 TSS 대 BOM 정책의 비용 개선율이 아니다. 실험은 무작위 생성 인스턴스이며 공개 원시 데이터/코드는 not found. |
| Quetschlich et al.(2021) Volkswagen 생산 네트워크 | 28,049개 제품 항목(28,000대 차량 + 49개 부품), 12개 노드, 11개 간선, 14일 수요, 7개 제품 그룹. Mendeley 파일 1.01MB, CC BY 4.0. [S03][S04] | 실제 자동차 공급망의 다단계 BOM, 부모/자식 품목, 부품 수량, 네트워크 흐름을 이용한 BOM-window 검증 | 일 단위 수요이므로 30초 틱·2시간 도착시간·실제 트럭 경로를 검증할 수 없다. 데이터 생성 과정에 실제 데이터의 무작위 변형과 누락 보완이 포함된다. |
| Bouvier et al.(2024), Renault multi-attribute IRP | 71개 인스턴스, 30개 commodity, 16개 depot, 약 600개 customer, 약 21일 계획기간. Zenodo 인스턴스 83.2MB, 솔루션 13.8MB. [S05][S06][S07] | 다품목 재고·수요·경로·차량 적재를 한꺼번에 검증하는 대규모 IRP 기준 | Renault의 빈 포장재 회수/역물류 문제이며 차량 BOM은 없다. 2시간 재계획·라인사이드 스테이션 순서와도 다르다. |
| Bouvier & Parmentier(2023), Renault 동적 IRP 적용 | 3주 연속 실제 운영 자료의 사례에서 동적 접근이 운송비 4.6%, shortage 비용 57%, 추정 총비용 29% 절감을 보고한다. [S10] | 실제 산업 데이터에서 재고 부족 비용과 운송비가 서로 상쇄될 수 있음을 보여주는 사례 | 해당 3주 실제 이력·예측 자료는 공개 71개 고정기간 인스턴스와 동일한 공개 패키지로 확인되지 않았다. 이 효과를 자동차 라인피딩이나 TSS/BOM 비교의 예상 개선율로 쓰면 안 된다. |
| ROADEF/EURO 2016 Air Liquide IRP | 1~8명의 운전자/트레일러, 고객 50~300개, 계획기간 1주~1개월. 시간별 소비/재고와 분 단위 운송·작업 스케줄을 결합한다. [S16][S17] | 안전재고·탱크 용량·다중 공급원·운전자/차량 제약을 포함한 TSS 중심 검증 | 단일 벌크 제품 문제라 BOM·다품목 포장·자동차 생산순서는 없다. |
| DIMACS 2021 IRP | small 800개 + large 240개 = 1,040개 파일, 이 중 2개 small은 infeasible로 표시되어 1,038개 feasible. small horizon 3 또는 6기간, large horizon 6기간. BKS 표는 small 800개 중 600개만, large 240개 전부를 다룬다. [S18] | 하한/상한 재고와 배송 경로를 결합한 반복 가능한 단일품목 벤치마크 | 단일 공급자·단일 제품·일정한 생산/소비이므로 다품목 BOM과 2시간 생산순서를 검증하지 못한다. |
| Continuous-time IRP benchmark | CIRPLIB의 90개 인스턴스와 ROADEF에서 파생한 63개 인스턴스. 63개는 9개 중간 규모 원본(고객 53~89개)에서 5, 7, 10, 12, 15, 17, 20개 고객 부분집합을 만들고 차량 수 1~6을 조합한다. [S11][S13][S15] | 연속시간 재고 하한/상한, 배송 시점, 다회 방문/다회 운송을 검증 | 단일 제품·단일 공급원·일정 소비·동질 차량이며 BOM은 없다. |
| Coelho & Laporte(2013) MMIRP | 675개 합성 인스턴스: 고객 10/20/30/40/50, 제품 1/3/5, 차량 1/3/5, 기간 3/5/7, 각 조합당 5개. [S21][S22] | 다품목 공동 적재, 차량 용량, 다기간 재고/수요 알고리즘의 검증 | 제품은 독립 commodity로 취급되며 한 차량의 BOM 완결성이나 차량별 부품 필요시점은 없다. |
| PyVRP 0.14.0 공개 벤치마크 | 10개 시드 평균으로 CVRP 0.31%, VRPTW 0.65%, MDVRPTW 0.81% 등의 BKS gap을 공개한다. [S28] | 경로 하위 문제의 재현 가능한 품질 기준 | 재고·BOM·라인정지·지각 비용을 포함하지 않는다. 이 gap을 정책 성능으로 해석하면 안 된다. |

### 4.1 수치 전이의 원칙

- 1.5분 TAKT는 30초 틱 기준 3틱이라는 시간 단위 변환만 가능하다. SAIC의 생산속도·차종 수가 BMW/Škoda/Toyota/Hyundai 보드의 실제 생산속도라는 뜻은 아니다. [S02]
- Renault의 4.6%/57%/29%는 한 기업의 3주 동적 IRP 사례 결과다. 이는 동적 재고·운송 의사결정이 shortage 비용을 크게 바꿀 수 있다는 근거이지, BOM 그룹 우선순위의 효과크기가 아니다. [S10]
- DIMACS·ROADEF·CIRPLIB는 TSS/재고 수지와 경로를 검증하는 데 유용하지만, 단일 제품 데이터에 BOM 그룹 점수를 적용해도 그 결과는 BOM 성능 검증이 아니다. [S11][S16][S18]
- 공개 자료 어디에서도 TSS-only 대비 BOM-cohesion-only의 평균 비용 차이, OTIF 차이, 안전재고 위반 차이를 동일 조건에서 보고한 수치는 not found.

## 5. (d) 공개 데이터·벤치마크·오픈소스 자산 상세

### 5.1 자동차 BOM 공개 데이터 — Quetschlich et al. / Mendeley Data

**논문:** Quetschlich, Moetz, Otto (2021), “A generic optimization model for multi-item, multi-echelon supply chains with nested multi-level products,” *European Journal of Operational Research*, 290(1), 144–158. DOI: 10.1016/j.ejor.2020.08.005. [S03]

**데이터 취득:** Mendeley Data의 버전 1 페이지에서 파일을 받는다. 파일명은 2020_dataset_OfAutomotiveProductionNetwork.xlsb로 기재되어 있다. [S04]

- 라이선스: CC BY 4.0.
- 크기: 1.01MB.
- 구성: 28,049개 제품 항목(28,000대 차량과 49개 부품), 12개 노드, 11개 네트워크 간선, 14일 수요, 7개 제품 그룹. [S03][S04]
- BOM 특성: 차량 부모 제품과 엔진·변속기·시트·배터리 등 자식 제품, 배터리 셀 같은 하위 부품이 중첩된 구조를 제공한다. 논문 모델은 부모-자식 BOM 수량, 작업의 입력/출력 제품 그룹, 복수 출력의 동시성 등을 표현한다. [S03]
- 검증 가능: 차량/제품별 BOM 폭과 깊이, 품목별 소요량, 다단계 공급 네트워크, 특정 부품 부족이 완성차/하위 조립에 미치는 영향, BOM-window 준비도 지표.
- 검증 불가: 30초 틱에서의 소비 순서, 2시간 재계획, 실제 도로 주행시간, 트럭 배차·도크·운전자 제약, 공개 실측 라인사이드 버퍼의 정확도.
- 알려진 결함/주의: 사례는 Volkswagen 생산 네트워크다. 실제 현장 데이터의 누락·중복을 정리하고, 불완전한 재고/흐름 정보를 보완한 뒤 실제 데이터의 무작위 변형을 사용해 일관된 부족 시나리오를 구성한다. 따라서 28,049개 항목을 완전한 원시 MES 이벤트 로그로 해석하면 안 된다. 시간축도 일 단위다. [S03]
- 코드: 논문에 최적화 모델은 있으나 별도 공개 실행 코드 저장소는 not found. 논문에서 사용한 상용 CPLEX 실행을 그대로 재현할 수 있는 패키지도 not found.
- 권장 용도: BOM cohesion 지표의 데이터 검증용 1순위. TSS의 30초/2시간 검증에는 별도 시간축·운송 시나리오가 필요하며, 그 추가 생성값은 synthetic이라고 표시한다.

### 5.2 자동차 supplier-park 직접 연구 — Wang & Chen(2019)

**논문:** Wang & Chen (2019), “Packed parts delivery problem of automotive inbound logistics with a supplier park,” *Computers & Operations Research*, 101. [S01]

- 문제 적합성: supplier park에서 원포장 단위의 여러 부품을 라인사이드 버퍼로 배송하고, 버퍼 하한/상한·트럭 용량·운송을 함께 다루는 직접 관련 연구다. 사용자가 지정한 2시간 재계획 맥락을 설명하는 핵심 원전이다. [S01]
- 데이터 취득: 공개 원시 인스턴스 링크 not found.
- 공개 코드: not found.
- 재현 패키지/컨테이너/시드 파일: not found.
- 데이터 라이선스: not found.
- 데이터 파일 크기와 인스턴스 수: not found.
- 검증 가능: 논문에 기술된 문제 구조와 정책 비교의 모델 설계 참조.
- 검증 불가: 논문 수치의 독립 재실행, 데이터 기반의 TSS 대 BOM 우선순위 재비교.
- 결론: 문제 정의는 가장 직접적이지만, 공개 데이터 관점에서는 재사용 가능한 benchmark로 취급하지 않는다.

### 5.3 자동차 BOM 수요와 TAKT를 결합한 후속 연구 — Wang et al.(2025)

**논문:** Wang et al. (2025), “Inventory routing problem of automotive parts considering time-varying demands: A machine learning enhanced branch-and-price approach,” *Transportation Research Part E*, 202, 104297. DOI: 10.1016/j.tre.2025.104297. [S02]

- 사례 설명: 120개 작업장, 6개 기본 차종, 1.5분 TAKT, BOM 및 생산순서로부터 품목별 시변 수요를 만든다. 생산계획은 1~2시간 전에 확정되는 것으로 설명한다. [S02]
- 알고리즘 수치: 평균 4.42% gap, 직접 CPLEX보다 90% 이상 적은 계산시간, ML 보조로 평균 계산시간 13% 감소를 보고한다. 이 값은 branch-and-price/ML 알고리즘의 계산 성능이지 TSS와 BOM dispatch policy의 성능 차이가 아니다. [S02]
- 데이터: 논문 실험은 real-scale이라고 설명하지만, 계산 실험의 test instances는 무작위 생성 자료로 기술된다. 공개 다운로드 가능한 원시 MES·BOM·생산순서 데이터는 not found.
- 코드/라이선스/데이터 크기: not found.
- 검증 가능: BOM+TAKT+생산순서로 시간별 품목 수요를 생성하는 모델링 원리, 패키지 단위 배송, 1~2시간 생산정보 창의 타당성.
- 검증 불가: 실제 공개 데이터에서의 재현, TSS-only 대 BOM-window-only의 head-to-head 결과.
- 프로젝트 적용: 전체 차량 BOM을 한꺼번에 묶는 대신, 다음 240틱 안에 실제 소비되는 스테이션별 BOM 부분집합을 사용한다.

### 5.4 Renault multi-attribute IRP — 공개 데이터와 재현 코드

**논문:** Bouvier, Dalle, Parmentier, Vidal 등 (2024), “Solving a Continent-Scale Inventory Routing Problem at Renault,” *Transportation Science*, 58(1), 131–151. DOI: 10.1287/trsc.2022.0342. [S05]

**취득 경로:**
- 인스턴스 데이터: https://zenodo.org/records/8177237
- 솔루션 데이터: https://zenodo.org/records/8177271
- 코드: https://github.com/LouisBouvier/InventoryRoutingLNS.jl
- 코드 라이선스: MIT. [S06][S07][S08][S09]

**크기와 구성:**
- 인스턴스 데이터 ZIP: 83.2MB.
- 솔루션 데이터 ZIP: 13.8MB.
- 논문에서 보고한 규모: 71개 고정기간 인스턴스, 30개 commodity, 16개 depot, 약 600개 customer, 약 21일 계획기간. [S05][S06][S07]
- 데이터 라이선스: Zenodo 기록에서 명시적 데이터 라이선스 not found. 코드 MIT가 데이터에 자동 적용되는 것은 아니다. [S06][S07][S09]

**코드 실행·재현:**
- README는 DataDeps를 이용해 두 Zenodo 데이터 아카이브를 자동 취득하도록 안내한다. [S08]
- Julia 패키지의 기본 최적화기는 HiGHS를 사용할 수 있으나, 논문 전체 인스턴스를 도는 test/main.jl은 Gurobi.Optimizer를 명시한다. 그러므로 오픈소스 solver로 실행하는 것과 논문 스크립트를 그대로 재현하는 것은 구분해야 한다. [S08]
- 코드 저장소 라이선스는 MIT다. [S09]

**검증 가능:** 다품목 재고 수지, 다중 depot/customer, 차량 적재, 경로 길이/정지 수, 재고 부족·초과 비용을 포함한 대규모 IRP 알고리즘과 데이터 파이프라인. [S05][S08]

**검증 불가/알려진 결함:**
- Renault의 반환용 포장재/역물류 문제이므로 자동차 부품 BOM과 라인사이드 조립 준비도를 직접 표현하지 않는다.
- 차량은 동질적이고 사실상 무한한 차량 풀을 사용하며, 적재는 1차원 길이 기반 bin-packing 근사이고 최대 정지 수 제약이 있다. 실제 supplier-park 도크·하역·운전자 휴식·부품별 물리적 적재 제약을 그대로 대체하지 않는다. [S05]
- 논문의 동적 3주 실제 운영 자료는 공개 71개 고정기간 인스턴스와 동일한 다운로드 패키지로 확인되지 않았다. 동적 사례 결과를 공개 데이터로 재현할 수 있다고 가정하지 않는다. [S10]
- 데이터 라이선스는 not found.

**별도 동적 적용 연구:** Bouvier & Parmentier(2023), ROADEF 2023 발표 자료는 3주 연속 실제 Renault 운영 사례에서 동적 접근이 운송비 4.6%, shortage 비용 57%, 추정 총비용 29%를 절감했다고 보고한다. 그러나 이 수치는 해당 기업의 특정 동적 예측·운영 조건에 대한 결과이고, 공개 71개 인스턴스나 자동차 BOM cohesion 정책의 효과크기로 전이하지 않는다. [S10]

### 5.5 Continuous-time IRP: CIRPLIB 90개 + ROADEF 파생 63개

**핵심 논문:** Wang, Li, Arbogast, Wilson, Gounaris (2025), “A novel mixed-integer linear programming formulation for continuous-time inventory routing,” *Computers & Operations Research*, 174, 106883. DOI: 10.1016/j.cor.2024.106883. [S11]

**데이터 취득:**
- 기존 90개 CIRP 인스턴스: https://github.com/felipelagos/cirplib
- ROADEF 파생 63개 인스턴스: https://gounaris.cheme.cmu.edu/datasets/cirp/
- GitHub 저장소의 master 트리에는 90개의 주 인스턴스 파일(.cirp)이 확인된다. 해당 주 인스턴스 파일 합계는 약 60,012 bytes이며, GitHub 저장소 메타데이터 크기는 90KB다. 저장소에는 별도의 243개 .cirpob 파일도 있으므로 논문에서 말하는 90개 CIRP 집합과 혼합하지 않는다. [S13][S14]
- CMU 웹 인덱스에는 000_WangEtal_CIRP_ALL_NEW_INSTANCES.zip이 81KB로 표시되고 63개 파생 인스턴스가 나열된다. [S15]
- 데이터 라이선스: 두 데이터 경로에서 명시적 재사용 라이선스 not found.
- 솔버 코드: 논문에 공개 실행 코드 링크 not found. 논문 계산은 Gurobi 11.0.0에 의존한다. [S11]

**모델·데이터 범위:**
- 90개 기존 인스턴스는 단일 제품 연속시간 IRP 계열이며, 45개 clustered와 45개 random 인스턴스로 구성된다. 고객 수는 5~15, 차량 수는 3~15 범위다. [S11][S13]
- 파생 63개는 ROADEF/EURO 2016의 set A(version 1.1) 중 9개 중간 규모 원본을 사용한다. 원본 고객 수는 53~89이며, 고객 수를 5, 7, 10, 12, 15, 17, 20으로 자르고 차량 수 1~6을 조합한다. [S11][S15]
- 모델은 연속시간 재고 하한/상한, 저장 용량, 배송 시점, 여러 차례 방문/운송을 표현한다. [S11]

**검증 가능:** TSS 첫 하한 도달시간, 연속시간 재고 궤적, 배송 도착시점과 저장 상한, 다회 방문 경로의 단일품목 단위 테스트.

**검증 불가/알려진 결함:**
- 단일 제품/단일 공급원 계열이고, BOM·다품목 적재·차량별 조립 순서는 없다.
- 일정 소비, 동질 차량, 제한된 네트워크 가정이 자동차 supplier park의 여러 공급자·포장 단위·도크 제약과 다르다.
- 63개 파생 자료는 실제 ROADEF 원본 그대로가 아니라 일부 고객만 선택하고 차량·소비·운전자 제약을 단순화한 변형이다. [S11]
- 논문 최종본의 계산 결과와 2023 arXiv 사전판 결과가 다르다. 최종 논문은 63개 중 47개, 90개 중 54개를 최적으로 풀었다고 보고하지만, 사전판은 각각 56개와 56개를 보고한다. 변경 원인(코드, 설정, 수정, 하드웨어 등)은 공개 자료만으로 not found. 재현 결과를 비교할 때는 최종 논문과 데이터 버전을 기준으로 고정한다. [S11][S12]

### 5.6 ROADEF/EURO 2016 Air Liquide IRP 대회

**취득 경로:** 공식 인스턴스 페이지에서 version 2.1 set A, version 2.5 set B를 받을 수 있고, set X는 숨겨진 평가 세트였다. version 2.2 solution checker도 안내되어 있다. [S16]

**문제 정의와 크기:**
- Air Liquide의 벌크 가스 분배 문제다.
- version 2는 단일 제품이지만 여러 생산/공급원에서 적재할 수 있다.
- 1~8명의 운전자/트레일러, 고객 50~300개, 1주~1개월 계획기간의 중대형 인스턴스를 대상으로 한다. [S17]
- 고객별 시간별 소비 예측, 탱크 안전수준, 최대 용량, 최소 배송량, 운전자 근무시간, 차량·트레일러·공급원 적합성, 분 단위 이동/작업시간을 포함한다. [S17]
- 데이터 크기: not found.
- 데이터 라이선스: not found.
- 공식 solver 소스코드: not found. checker 다운로드는 있으나 공개 오픈소스 라이선스 여부 not found. [S16]

**검증 가능:** TSS와 안전재고 하한, 상한 용량, 시간별 소비예측, 다중 공급원, 차량·운전자 가용성, 분 단위 도착시각을 결합한 단일제품 정책.

**검증 불가/알려진 결함:**
- 벌크 가스 단일 제품이므로 다품목 BOM·포장 단위·차량별 조립 준비도를 표현하지 않는다.
- 모델은 시간별 재고 업데이트와 분 단위 운송 스케줄을 함께 사용한다. 배송된 양은 도착 시점에 재고로 반영되며 실제 하역 완료시간을 기다리지 않는 단순화가 있다. 게이트 대기시간의 상한도 명시되지 않아 임의의 대기가 생길 수 있다. [S17]
- 물리적으로는 액체 가스 탱크·하역 설비의 문제이므로 자동차 부품의 도크·포장·라인스테이션을 그대로 대표하지 않는다.
- 이 자료는 TSS-only의 독립적인 검증에 강하고 BOM cohesion 검증에는 약하다.

### 5.7 DIMACS 2021 Inventory Routing Problem 대회

**취득 경로:** DIMACS 12th Implementation Challenge의 IRP 페이지에서 small/large 인스턴스, 설명, BKS 자료와 대회 정보를 확인한다. [S18]

**구성:**
- small 800개, large 240개, 총 1,040개 파일.
- small 2개는 infeasible로 표시되어 feasible 인스턴스는 1,038개.
- small horizon은 3 또는 6기간, large horizon은 6기간.
- 단일 공급자·단일 제품이며 공급자 생산량과 고객 소비량이 기간별 일정한 구조다. [S18]
- BKS 자료는 small 800개 중 600개만 포함하고 large 240개는 전부 포함한다. 나머지 small 200개의 BKS는 not found. [S18]
- 데이터 다운로드 크기: not found.
- 데이터 라이선스: not found.

**검증 가능:** 기간별 재고 수지, 하한·상한 재고, 배송량·차량 경로의 단일제품 baseline. 대회가 제공하는 해답/체커를 이용해 정책과 별도로 해답 feasibility를 검사할 수 있다.

**검증 불가/알려진 결함:**
- BOM·다품목·생산순서·시간별 TAKT가 없다.
- 일/기간 단위 수요이므로 2시간 재계획이나 30초 틱의 이벤트 순서를 직접 검증하지 못한다.
- 공식 설명 페이지에서 \(q_{it}\)를 소비량으로 설명하면서 재고 수지식에서는 더하는 등 변수 설명과 수식 부호가 일치하지 않는 부분이 있다. 자체 코드에서는 배송량과 소비량을 별도 변수로 명시하고, challenge 파일 포맷과 해답 체커를 기준으로 재구현해야 한다. [S18]
- BKS 누락과 infeasible 파일 2개를 테스트셋 관리에 반영해야 한다. [S18]

### 5.8 DIMACS IRP verifier

**코드:** https://github.com/sbeyer/dimacs-irp-verifier

- 용도: DIMACS IRP 해답 파일의 feasibility/score 검증기이며 최적화 solver는 아니다. [S19][S20]
- 라이선스: verify.py 파일 머리말에 CC0 1.0 표기가 있다. 별도 LICENSE 파일은 not found. [S20]
- 크기: not found.
- 알려진 문서 결함: README는 processor.json을 안내하지만 실행 코드가 읽는 파일명은 processors.json이다. [S19][S20]
- 재현성 결함: CPU 시간 정규화에 PassMark CPU 자료를 조회하는 네트워크 의존성이 있다. 오프라인 실행 시 CPU 점수 파일을 코드가 기대하는 이름으로 미리 준비해야 한다. [S20]
- 권장 용도: DIMACS 단일제품 정책/해답을 검증하는 참고 코드. 프로젝트의 총비용·OTIF 장부를 검증하는 코드로 오해하면 안 된다.

### 5.9 Coelho & Laporte 다품목·다차량 IRP 675개 인스턴스

**논문:** Coelho & Laporte (2013), “A branch-and-cut algorithm for the multi-product multi-vehicle inventory-routing problem,” *International Journal of Production Research*. 관련 기술보고서는 CIRRELT-2012-53이다. [S22]

**취득 경로:** Leandro Coelho의 IRP benchmark 페이지에서 MMIRP.zip, README, C++ 데이터 로더를 제공한다. [S21]

**인스턴스 구성:**
- 고객 수 10/20/30/40/50.
- 제품 수 1/3/5.
- 차량 수 1/3/5.
- 계획기간 3/5/7.
- 각 조합당 5개 인스턴스, 총 675개. [S22]
- 수요는 기간별 이산 균등분포 [10,100], 공급자 제품 가용량의 기초 인자는 [50,140], 고객 초기 재고는 [100,150], 고객 최대 재고 계수는 2/3/4와 [150,200]의 곱으로 생성한다. 좌표는 [0,1000] 범위에서 생성되고 거리비용은 반올림 유클리드 거리다. [S22]
- 파일 크기: not found.
- 데이터 라이선스: not found.
- 데이터 로더: C++ 파일이 제공되지만 로더의 별도 라이선스 not found. 전체 branch-and-cut 소스는 not found.
- 논문 구현은 C++/Concert와 CPLEX 12.4를 사용한다. [S22]

**검증 가능:** 다품목 수요·재고·공급·차량 공동 적재/용량, 기간별 배송 정책과 알고리즘 확장성.

**검증 불가/알려진 결함:**
- 제품은 독립 commodity다. 동일 차량 BOM의 상호보완성이나 한 부품 부족으로 전체 차량이 시작되지 못하는 all-of-set 제약은 없다.
- 단일 공급자·결정론적 미래 수요·짧은 3/5/7기간 구조이므로 2시간 재계획·실제 이동시간·불확실한 도착시간을 직접 검증하지 못한다.
- 기존 Q127 일반 조사본의 단일제품 Coelho 자료와는 다른 **다품목·다차량 675개 데이터셋**이다. [S00][S21][S22]

### 5.10 PyVRP와 공개 VRP 인스턴스 저장소

**논문:** Wouda, Lan, Kool (2024), “PyVRP: A High-Performance VRP Solver Package,” *INFORMS Journal on Computing*, 36(4), 943–955. DOI: 10.1287/ijoc.2023.0055. [S23]

**취득 경로와 라이선스:**
- Solver: https://github.com/PyVRP/PyVRP
- Benchmark instances: https://github.com/PyVRP/Instances
- Solver는 MIT 라이선스다. Instances 저장소도 MIT를 선언하지만, 각 인스턴스는 원 출처가 다를 수 있으므로 재배포 전 원본별 권리를 확인한다. [S23][S24][S25]
- Instances 저장소의 GitHub API size 메타데이터는 27,624KB다. 이는 GitHub 저장소 크기 메타데이터이며 순수 압축 데이터 파일 크기와 동일하다고 보장되지 않는다. [S25]

**지원 기능:** 차량 용량, 시간창, 이종 차량, 복수 depot, reload, shipments, optional clients, client groups 등을 경로 문제로 표현할 수 있다. [S24][S26]

**검증 성능:** 공식 PyVRP 0.14.0 benchmark 페이지는 10개 시드 평균의 BKS gap을 공개한다. CVRP 0.31%, VRPTW 0.65%, MDVRPTW 0.81% 등이다. 버전·인스턴스·시드·종료 조건이 명시된 경로 solver 검증 기준으로 유용하다. [S28]

**검증 불가/알려진 결함:**
- 재고 수지, 안전재고, 상한 용량, BOM, line-stoppage, tardiness는 기본 VRP 모델의 범위가 아니다.
- PyVRP의 client groups는 상호배타적/대안 서비스 등의 제약을 표현하는 것이며, 차량 BOM의 모든 필수 부품이 함께 충족되어야 하는 all-required group과 동일하지 않다. [S26]
- 시간의존 주행시간은 기본 기능 비교표에서 지원되지 않는다. EU/US hours-of-service 자동 break planning 등은 Enterprise 기능으로 구분된다. [S27]
- 따라서 기존 시뮬레이터의 30초 교통/운전자 규칙을 PyVRP에 그대로 맡기기보다, 정적 경로 후보 생성/경로 하위문제 비교에 사용하고 나머지 동적 제약은 기존 엔진에서 검사하는 편이 안전하다.
- 공식 benchmark의 BKS gap은 경로 솔버의 품질 지표이지, TSS/BOM 우선순위의 운영 성능 지표가 아니다. [S28]

## 6. 자료별 검증 범위 요약

| 자산 | TSS/하한·상한 | 다품목 | BOM/차량 완결성 | 시간 해상도 | 경로/차량 | 라이선스·크기 상태 |
|---|---|---|---|---|---|---|
| Quetschlich/Mendeley 자동차 네트워크 | 부분적, 일 단위 재고/흐름 | 예 | **예, 중첩 BOM** | 14일·일 단위 | 네트워크 간선, 실제 도로경로 아님 | CC BY 4.0, 1.01MB |
| Renault 71 IRP | 예 | **예, 30 commodity** | 아니오 | 약 21일 고정기간 | **예, IRP** | 코드 MIT, 데이터 라이선스 not found, 83.2MB+13.8MB |
| CIRPLIB 90 | **예, 연속시간** | 아니오 | 아니오 | 연속시간 | 예 | 라이선스 not found, 90개 주 파일 약 60KB |
| ROADEF 파생 63 | **예, 연속시간** | 아니오 | 아니오 | 연속시간 | 예 | 라이선스 not found, ZIP 81KB |
| ROADEF/EURO 2016 | **예, 시간별 안전수준** | 아니오 | 아니오 | 시간별 재고·분 단위 운송 | **예, 운전자/트레일러** | 라이선스·크기 not found |
| DIMACS IRP 2021 | **예, 기간별** | 아니오 | 아니오 | 3/6기간 | 예 | 라이선스·크기 not found, 1,038 feasible |
| Coelho-Laporte MMIRP | 재고/용량 | **예** | 아니오 | 3/5/7기간 | **예** | 라이선스·크기 not found, 675개 |
| PyVRP | 아니오 | 배송 품목은 경로 모델에 한정 | all-required BOM 아님 | 정적/시간창 중심 | **예, 강함** | MIT, Instances repo 27,624KB |
| Wang & Chen 2019 | 모델상 예 | 예 | BOM 수요 연계 | 2시간 재계획 | 예 | 데이터/코드 not found |

**핵심 공백:** 현재 조사에서 발견한 공개 자산 중 어느 하나도 “차량별 BOM + 스테이션별 30초 소비 + 2시간 재계획 + supplier-park 실제 경로/트럭 + 안전 하한/상한 + 동일 시드 paired cost/OTIF”를 동시에 제공하지 않는다.

## 7. (e) 프로젝트용 재현 실험

### 7.1 실험 목표

같은 생산·운송 시나리오에서 다음 질문을 분리해 답한다.

1. TSS-only가 안전재고 하한 위반과 라인정지를 얼마나 줄이는가?
2. BOM-window-only가 다음 조립 시작 가능한 차량/작업지시 수를 얼마나 늘리는가?
3. TSS gate + BOM tie-break가 두 장점을 결합하고 상한 재고·운송비 증가를 억제하는가?

### 7.2 데이터 조합과 역할

| 역할 | 사용 자료 | 사용 방식 | 합성으로 추가되는 항목 |
|---|---|---|---|
| BOM 구조 | Quetschlich/Mendeley 14일 자동차 네트워크 | 차량/부품 부모-자식 관계, 품목별 소요량, 공급망 노드 | 30초 TAKT 순서와 실제 2시간 생산계획이 공개되어 있지 않으면 synthetic overlay로 명시 |
| TSS 기준 | CIRPLIB 90, ROADEF 파생 63, ROADEF 2016 | 재고 하한/상한, 도착시간, 재고 궤적의 단위 테스트 | 자동차 BOM 연결은 하지 않음 |
| 다품목 운송 기준 | Renault 71, Coelho-Laporte 675 | 다품목 재고·차량 용량·경로 하위문제의 비교 | BOM 완결성은 추가하지 않음 |
| 경로 solver 검증 | PyVRP/Instances | 동일 경로 인스턴스에서 route solver 품질과 feasibility 확인 | 재고·BOM 비용은 별도 계산 |

Quetschlich 데이터의 일 단위 수요를 30초 이벤트로 나누는 작업은 원자료의 실측값이 아니라 **실험용 시간 세분화**다. 이 시간 세분화로 얻은 TSS/BOM 결과를 공개 데이터의 직접 실증 결과라고 보고하지 않는다. [S03][S04]

### 7.3 비교 정책

- **Baseline A — TSS-only:** 각 2시간 재계획 시점에서 확정 입고를 포함한 예측 재고 궤적을 계산하고, \(TSS_i\)가 가장 짧은 품목부터 배송 후보를 평가한다.
- **Treatment B — BOM-window-only:** 다음 240틱 안에 필요한 BOM 부분집합에 대해 배송 후보의 \(\Delta K_s\)를 계산하고, 트럭 추가시간당 완결 기여도가 큰 후보부터 평가한다.
- **Treatment C — Hybrid:** \(Slack_i(s)\le 0\)이거나 사전 정의한 안전 마진보다 작은 품목을 먼저 보호한다. 이 위험 게이트를 통과한 후보들 사이에서 \(P_s^{BOM}\)을 tie-break로 사용한다.
- **Reference D — 기존 운영 정책:** 현재 프로젝트의 dispatch/replenishment 정책을 별도 arm으로 유지한다. 그래야 새 정책이 TSS-only보다 나은지뿐 아니라 현재 기준보다 나은지도 알 수 있다.

모든 arm에서 후보 생성, 패키지 정수성, 트럭 적재, 경로 평가, 도크/운전자 규칙은 동일하게 유지한다. 바뀌는 것은 우선순위 정책뿐이다.

### 7.4 시점별 정보 통제

각 의사결정 시점 \(t\)에서 정책에 제공할 정보는 다음으로 고정한다.

- 현재 품목별 재고 \(I_i(t)\), 안전 하한 \(L_i\), 상한 \(U_i\).
- 현재까지 확정된 생산 순서/BOM 및 다음 240틱의 필요 시점.
- 확정 입고의 수량·도착예정시각.
- 공급자 위치, 현재 트럭 위치, 적재 용량, 포장 단위, 도크/운전자 가용성.
- 결정 시점까지 관측된 수요·주행시간 및 결정 시점에서 생성된 예측값.

다음 240틱 이후의 실제 생산순서, 미래 고장, 미래 주행 지연, 미래 주문 변동을 정책 입력에 넣지 않는다. 예측값은 예측값으로 기록하고 실제 사후 값과 구분한다. 1~2시간 전에 생산계획이 확정된다는 자동차 IRP 연구의 정보 가정을 참고하되, 그 범위를 넘어선 정보는 사용하지 않는다. [S02]

### 7.5 재현 절차

1. 공개 데이터 파일, 논문 버전, 코드 commit, solver 버전, 정책 설정, 데이터 전처리 코드를 고정한다. 각 파일의 SHA-256을 기록한다.
2. 동일한 초기 재고·생산순서·공급자 상태·트럭 상태·랜덤 시드를 사용해 A/B/C/D arm을 paired run으로 실행한다.
3. 30초 틱에서 240틱마다 재계획한다. 각 arm의 재계획 직전 상태를 동일하게 복제하고, 정책이 선택한 배송 후보만 분기시킨다.
4. 배송 후보의 예상 도착 시점과 실제 도착 시점, 각 품목의 \(TSS_i\), \(Slack_i\), 각 작업지시의 \(R_v\), 후보의 \(\Delta K_s\)를 기록한다.
5. 같은 운송 엔진/경로 solver/이벤트 순서로 실행하고, 라인정지·지각·트럭·재고 비용을 같은 장부 정의로 계산한다.
6. seed pair별 차이 \(\Delta C_j=C_{BOM,j}-C_{TSS,j}\), \(\Delta OTIF_j=OTIF_{BOM,j}-OTIF_{TSS,j}\), \(\Delta K_j=K_{BOM,j}-K_{TSS,j}\)를 저장한다. 평균만 제시하지 말고 paired 차이의 신뢰구간과 seed별 분포를 함께 제시한다.

### 7.6 Baseline, held-out, 무효화 조건

**Baseline:** TSS-only를 기준 정책으로 둔다. 현재 프로젝트의 기존 dispatch 정책도 Reference D로 남긴다.

**Held-out 사례:**
- Quetschlich 데이터에서 학습/설정에 쓰지 않은 차량 BOM 변형 또는 부품 그룹/공급자 하위 네트워크를 통째로 남겨둔다.
- 배터리 셀 부족처럼 하나의 하위 부품 부족이 여러 차량의 완성 가능성에 영향을 주는 사례를 별도 held-out stress case로 둔다. 다만 논문에 보고된 사례의 일 단위 수요를 30초로 변환한 값은 synthetic overlay로 표기한다. [S03]
- TSS 수식과 상한/하한 이벤트 순서는 CIRPLIB/ROADEF의 단일제품 인스턴스에서 별도 unit test한다. 이 테스트는 BOM 성능의 증거가 아니라 TSS 계산 오류를 분리하는 테스트다. [S11][S15][S16][S17]

**정책을 무효화할 관측 결과:**

1. BOM-only가 \(\Delta K\)를 높이더라도 held-out에서 정지+지각 비용을 줄이지 못하거나, 기존 판정 계약의 총비용/OTIF 기준을 만족하지 못하면 운영 정책으로 채택하지 않는다.
2. BOM-only 또는 Hybrid가 안전 하한 \(L_i\) 침범 틱이나 상한 \(U_i\) 초과 틱을 새로 만들면, 비용 개선과 관계없이 제약 위반으로 기각한다.
3. TSS-only가 held-out에서 BOM 준비도와 정지·지각 비용을 동등 이상으로 유지하면서 총비용이 더 낮다면, BOM cohesion의 추가 복잡성을 정당화할 증거가 없다.
4. BOM 정책의 개선이 다음 2시간 이후의 실제 생산순서를 미리 알았을 때만 나타나고, 결정 시점에 실제로 알려진 정보만 사용하면 사라진다면 정보 누출에 의존한 방법이므로 기각한다.
5. BOM 준비도는 늘지만 라인정지·OTIF·지각 비용이 변하지 않는다면, 그 지표가 현재 공정의 실제 병목을 설명하지 못하는 것이다. BOM readiness를 목적함수의 독립 목표로 채택하지 않는다.

### 7.7 권장 판정 지표

| 지표 | 정의 | 해석 |
|---|---|---|
| TSS risk ticks | 예측 또는 실제 재고가 \(L_i\) 아래에 있는 틱 수 | 안전재고 보호 |
| Upper-capacity ticks | 재고가 \(U_i\)를 초과한 틱 수 | 조기/과잉 배송 위험 |
| BOM-window ready orders | 다음 생산 창에서 모든 필요 BOM이 충족된 작업지시 수 | 차량/작업지시 완결성 |
| Kit completion lead time | 작업지시의 마지막 부족 부품이 충족된 시점부터 조립 가능 시점까지의 지연 | BOM 준비도 지연 |
| Line-stoppage ticks | 부품 부족으로 배치 시작이 불가능한 틱 수 | 실제 라인 손실 |
| OTIF | run 내 due 작업지시 중 due date까지 완료한 비율 | 납기 성과 |
| Total cost | 프로젝트의 정지·지각·트럭·재고 비용 합계 | 최종 판정 |
| Truck time / distance | 정책별 운송시간과 이동거리 | BOM 묶음의 운송비용 |

총비용과 OTIF는 프로젝트의 기존 판정 계약을 그대로 사용한다. 새로운 임의의 가중치로 비용 장부를 바꾸지 않는다.

## 8. 우리 사례에 대한 권고

1. **직접 BOM 검증은 Quetschlich/Mendeley 데이터로 시작한다.** CC BY 4.0이고 실제 자동차 네트워크의 중첩 BOM이 있으므로, BOM-window readiness와 하위 부품 부족의 파급을 테스트할 수 있다. 단, 일 단위 데이터를 30초로 세분화한 부분은 synthetic으로 분리한다. [S03][S04]
2. **TSS 수식은 CIRPLIB·ROADEF로 별도 검증한다.** 연속시간 하한/상한은 CIRPLIB, 시간별 안전수준과 분 단위 차량 일정은 ROADEF가 보완한다. 두 데이터는 BOM 검증 데이터가 아니다. [S11][S15][S16][S17]
3. **다품목 적재/경로의 하위문제는 Renault 71과 PyVRP를 참조한다.** Renault 코드는 MIT지만 데이터 라이선스가 not found이고 역물류 문제다. PyVRP는 MIT이며 경로 solver로 강하지만 재고/BOM 모델이 아니다. [S05][S06][S07][S08][S09][S23][S24]
4. **정책 가설은 TSS를 안전 게이트로, BOM을 보조 우선순위로 둔다.** 안전 하한을 침범할 위험이 있는 품목은 BOM 완결성 점수가 낮아도 우선 보호한다. 그 외 후보 중에서는 다음 2시간에 필요한 BOM을 가장 많이 완결하는 배송을 선택한다. 이 권고는 논문에서 검증된 정답이 아니라, 서로 다른 공개 자료의 검증 범위를 합친 실험 가설이다.
5. **차량 전체 BOM을 한 번에 묶지 않는다.** 스테이션별 필요 시점이 다른 부품은 다음 240틱의 BOM-window로 나누어 평가한다. 그렇지 않으면 늦게 필요한 부품을 너무 일찍 받아 상한 재고와 보유비용을 키울 수 있다. [S02][S03]
6. **공개 자료만으로 직접적인 TSS 대 BOM 우열을 주장하지 않는다.** 같은 시뮬레이터 상태·같은 seed·같은 경로 평가·같은 비용 장부로 paired experiment를 완료한 뒤에만 결론을 내린다.

## 9. 자료 목록 및 원문 URL

- [S00] 기존 Q127 일반 조사본, GitHub master: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q127/webgpt.md
- [S01] Wang & Chen (2019), “Packed parts delivery problem of automotive inbound logistics with a supplier park,” *Computers & Operations Research* 101: https://www.sciencedirect.com/science/article/abs/pii/S0305054818302430
- [S02] Wang et al. (2025), “Inventory routing problem of automotive parts considering time-varying demands: A machine learning enhanced branch-and-price approach,” *Transportation Research Part E* 202, 104297: https://doi.org/10.1016/j.tre.2025.104297
- [S03] Quetschlich, Moetz, Otto (2021), “A generic optimization model for multi-item, multi-echelon supply chains with nested multi-level products,” *European Journal of Operational Research* 290(1):144–158: https://doi.org/10.1016/j.ejor.2020.08.005
- [S04] Mendeley Data, “Automotive production network with nested multi-level products,” version 1: https://data.mendeley.com/datasets/pr3sdy5vp3/1
- [S05] Bouvier et al. (2024), “Solving a Continent-Scale Inventory Routing Problem at Renault,” *Transportation Science* 58(1):131–151: https://doi.org/10.1287/trsc.2022.0342
- [S06] Renault IRP instance data, Zenodo record 8177237: https://zenodo.org/records/8177237
- [S07] Renault IRP solution data, Zenodo record 8177271: https://zenodo.org/records/8177271
- [S08] InventoryRoutingLNS.jl source and README: https://github.com/LouisBouvier/InventoryRoutingLNS.jl
- [S09] InventoryRoutingLNS.jl MIT license: https://github.com/LouisBouvier/InventoryRoutingLNS.jl/blob/main/LICENSE
- [S10] Bouvier & Parmentier (2023), “Dynamic multi-attribute inventory routing problem at Renault: dealing with the continental scale,” ROADEF 2023 conference paper: https://roadef2023.sciencesconf.org/435785/document
- [S11] Wang, Li, Arbogast, Wilson, Gounaris (2025), “A novel mixed-integer linear programming formulation for continuous-time inventory routing,” *Computers & Operations Research* 174, 106883: https://doi.org/10.1016/j.cor.2024.106883
- [S12] Wang et al. (2023) arXiv preprint of the continuous-time IRP formulation: https://arxiv.org/abs/2310.11240
- [S13] CIRPLIB data repository: https://github.com/felipelagos/cirplib
- [S14] CIRPLIB Git tree / file metadata: https://api.github.com/repos/felipelagos/cirplib/git/trees/master?recursive=1
- [S15] CMU continuous-time IRP dataset index, including 63 new instances: https://gounaris.cheme.cmu.edu/datasets/cirp/
- [S16] ROADEF/EURO 2016 instance downloads: https://roadef.org/challenge/2016/en/instances.php
- [S17] ROADEF/EURO 2016 problem subject, updated version 2.2: https://roadef.org/challenge/2016/en/sujet.php
- [S18] DIMACS 12th Implementation Challenge, Inventory Routing Problem: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing
- [S19] DIMACS IRP verifier README: https://github.com/sbeyer/dimacs-irp-verifier/blob/main/README.md
- [S20] DIMACS IRP verifier source: https://github.com/sbeyer/dimacs-irp-verifier/blob/main/verify.py
- [S21] Leandro Coelho, IRP benchmark and instance download page: https://www.leandro-coelho.com/irp-benchmarks/
- [S22] Coelho & Laporte (2012), “A Branch-and-Cut Algorithm for the Multi-Product Multi-Vehicle Inventory-Routing Problem,” CIRRELT-2012-53: https://www.cirrelt.ca/documentstravail/cirrelt-2012-53.pdf
- [S23] Wouda, Lan, Kool (2024), “PyVRP: A High-Performance VRP Solver Package,” *INFORMS Journal on Computing* 36(4):943–955: https://doi.org/10.1287/ijoc.2023.0055
- [S24] PyVRP solver repository: https://github.com/PyVRP/PyVRP
- [S25] PyVRP benchmark instances repository: https://github.com/PyVRP/Instances
- [S26] PyVRP feature documentation: https://pyvrp.org/stable/features.html
- [S27] PyVRP feature comparison: https://pyvrp.org/stable/feature_comparison.html
- [S28] PyVRP benchmark results: https://pyvrp.org/stable/benchmarks.html

## 10. 최종 표 — 이 관점이 우리 사례에 바꾸는 점

| 우리 사례에 대한 권고 | 근거 자료 |
|---|---|
| TSS를 품목별 안전 게이트로 정의하고, 도착예정시각까지의 안전재고 slack을 계산한다. | ROADEF/EURO 2016 [S16][S17], continuous-time IRP [S11] |
| BOM 우선순위는 차량 전체 BOM이 아니라 다음 240틱 안에 필요한 스테이션별 BOM-window의 완결 기여도로 정의한다. | Wang et al. 2025 [S02], Quetschlich et al. 2021 [S03][S04] |
| BOM cohesion의 직접 데이터 검증은 Volkswagen Mendeley 데이터로 시작하되, 30초 시간 세분화는 synthetic overlay로 명시한다. | Mendeley Data [S04], Quetschlich et al. [S03] |
| 다품목 재고·경로·차량 적재는 Renault 71개 인스턴스와 Coelho-Laporte 675개 인스턴스로 별도 검증한다. | Renault [S05][S06][S07][S08], Coelho-Laporte [S21][S22] |
| 경로 solver 품질은 PyVRP로 독립 검증하되 재고/BOM/운전자 규칙을 대신한다고 보지 않는다. | PyVRP 논문·코드·벤치마크 [S23][S24][S25][S26][S27][S28] |
| 최종 정책 후보는 TSS gate + BOM-window tie-break로 두고, TSS-only·BOM-only·기존 정책과 paired seed로 비교한다. | 직접 head-to-head 공개 결과는 not found; BOM 데이터 [S03][S04], TSS/IRP benchmark [S11][S16][S18] |
