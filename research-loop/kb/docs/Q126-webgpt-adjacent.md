---
id: Q126-webgpt-adjacent
question_id: Q126
domain: logistics
source: webgpt-adjacent
title: 납입 계획의 확정 구간과 예측 구간 — 운송 용량은 어느 수량으로 잡나
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q126 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q126 · 이웃 분야 · 최근 동향
## 자동차 인바운드 물류의 firm/forecast horizon과 희소 운송능력 예약을 다른 산업은 어떻게 푸는가

- 조사 기준일: 2026-11-29
- 범위: 2021~2026년 운영연구(OR), 생산계획, 항공·해상 화물, 항공사 수익관리, 클라우드 용량계약, 통계·기계학습, 재고·서비스 부품 분야
- 제외: DELFOR/DELJIT, VDA 4905/4915, Odette 메시지 필드와 OEM별 표준 비교의 재서술. 그 내용은 기존 일반 조사인 [Q126 webgpt.md](https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q126/webgpt.md) 및 [Odette Ordering](https://www.odette.org/process/ordering)을 기준으로 한다.
- 증거 표기:
  - **확립된 정의/수학적 구조**: 공식 문서 또는 널리 쓰이는 OR 정의가 직접 뒷받침함.
  - **산업 관행/사례**: 특정 항공사·포워더·선사·클라우드 사업자 사례. 보편 표준이라는 뜻은 아님.
  - **연구 제안/미확정**: 논문 실험·프리프린트·시뮬레이션 결과. 자동차 인바운드에 그대로 적용되었다는 뜻은 아님.
  - **not found**: 공개 자료에서 근거를 확인하지 못함.

## 0. 요약 결론

1. **Firm horizon과 forecast horizon은 같은 개념이 아니다.** 제조계획 시스템에서 planning time fence는 가까운 계획을 자동 변경하지 않도록 보호하는 규칙이고, demand time fence는 그 구간의 수요 계산에서 예측치를 배제하고 실제 주문을 쓰는 규칙이다. Oracle은 두 fence를 별도로 정의한다. SAP는 planning time fence와 firming type으로 조달 제안의 자동 확정·변경 동작을 제어한다. 따라서 전 산업에 공통인 “firm은 3일, forecast는 30일” 같은 숫자는 **not found**다. 자재·리드타임·계획변경 비용에 따라 정해야 한다. [S1][S2]

2. **운송능력 예약량은 수요 예측량 그 자체가 아니라, 운송자원이 소비하는 물리적 용량 단위다.** 항공사는 좌석을 운임등급별로, 항공화물 포워더는 편별 pallet allotment와 minimum chargeable weight(MCW)를, 해운사는 항차별 TEU slot을 관리한다. 클라우드 사업자는 컴퓨팅 용량을 기본 계약과 보충 계약으로 나눈다. 자동차 부품에서는 부품 개수만 예약량으로 삼기보다 pallet position, m³, kg, loading meter, 전용장비, dock time, 차량·운전자 시간을 연결해야 한다. 단일 truck-equivalent로 축약할 수 있는지는 적재·중량·부피 제약을 검증한 뒤 결정해야 한다. [S5][S6][S7][S8]

3. 가장 직접적으로 전이할 수 있는 설계는 **장기 기본 용량(base allotment) + 단기 보충 용량(spot/ad-hoc) + 실제 정보가 들어올 때마다 재배분하는 rolling horizon**이다. 2025년 항공화물 포워더 연구는 여러 운송사에 대한 장기 allotment와 일별 항공편 배분을 분리하고, 수요는 확률적으로, 운송시간은 불확실성 집합으로 다룬다. 2026년 태국 포워더 사례는 BSA 용량과 ad-hoc 공급을 함께 모델링해 현재 관행 대비 평균 비용 약 35% 감소를 보고했다. 다만 이는 한 포워더·한 노선의 사례다. [S9][S10]

4. **예약 의사결정에는 평균 예측보다 수요분포와 부족·초과 비용의 비대칭이 중요하다.** 단일 자원·단일 기간의 newsvendor 근사에서는 최적 예약량이 \(F_D^{-1}(C_u/(C_u+C_o))\)가 된다. 여기서 \(C_u\)는 용량 부족의 한계비용, \(C_o\)는 미사용 예약 용량의 한계비용이다. 자동차 공장의 line-stoppage는 모든 구성품이 동시에 있어야 batch가 시작되는 구조 때문에 일반적인 선형 단위 부족비용이 아니다. 따라서 이 식은 초기 기준선으로만 쓰고, 최종 평가는 실제 시뮬레이션 장부로 해야 한다. [S3][S8][S11]

5. **예측 정확도 개선이 곧 운영비용 개선을 뜻하지는 않는다.** M5 데이터 기반 재고 연구는 예측 정확도와 재고 비용의 관계가 비용 구조와 수요 특성에 따라 달라짐을 보고한다. 2024년 integrated forecasting/inventory control 연구는 예측치를 먼저 만든 뒤 최적화하는 방식 대신, 재고 비용을 직접 최소화하는 정책을 학습한다. TAKT에서는 forecast MAE만 최적화하지 말고, 예약·미사용·spot surcharge·정지·지각을 포함한 비용을 직접 평가해야 한다. [S12][S13]

6. 8.6일 시뮬레이션은 6~48시간 재계획이나 1~7일 예측창의 단기 정책을 비교하기에는 적합하지만, 항공화물의 6~12개월 계약이나 연간 capacity allotment의 가치를 검증하기에는 짧다. 장기 계약을 시험하려면 예약 용량과 계약비를 초기 상태로 주입하거나, 여러 booking cycle을 포함하도록 시뮬레이션 기간을 늘려야 한다.

---

## 1. 운영상 의사결정의 정의와 의사결정 시점 정보

### 1.1 시간축: forecast horizon, planning time fence, demand time fence

다음 세 구간을 분리한다.

| 기호 | 정의 | 구간의 역할 | 자동 변경 가능성 |
|---|---|---|---|
| \(H\) | forecast/planning horizon | 현재 시점부터 계획·예측을 내다보는 전체 기간 | 먼 미래일수록 예측과 계획 변경이 가능 |
| \(F\) | firm/planning time fence | 가까운 계획을 자동 변경하지 않거나, 기존 제안을 firm 처리하는 구간 | 시스템 설정에 따라 제한됨 |
| \(D\) | demand time fence | 수요 산정에서 forecast 대신 실제 sales order/firm schedule을 쓰는 구간 | 수요 신호의 선택 규칙이지, 그 자체가 용량 확정 규칙은 아님 |

Oracle Supply Planning은 Demand Time Fence와 Planning Time Fence를 별도 속성으로 제공한다. Demand Time Fence 안에서는 forecast demand 대신 sales orders를 사용하도록 수요 계산을 제한할 수 있고, Planning Time Fence는 계획 제안의 변경을 제한한다. Planning Time Fence의 길이는 누적 제조 리드타임, 전체 리드타임 또는 사용자가 지정한 값 등으로 설정할 수 있다. 즉 \(D\)와 \(F\)를 같은 숫자로 둘 필요가 없다. [S1]

SAP의 MRP 문서도 planning time fence와 firming type을 구분한다. firming type은 fence 안의 기존 procurement proposal을 자동 firm 처리할지, 신규 제안을 어떻게 만들지 등 시스템 동작을 결정한다. SAP 문서에는 material/MRP group의 planning time fence와 firming 설정이 설명되어 있지만, 모든 업종·모든 자재에 적용할 보편적 일수는 제시하지 않는다. [S2]

**해석:** firm/frozen은 “미래를 정확히 안다”는 뜻이 아니라 “계획 변경을 제한하거나 이미 전달·확정된 제안을 보호한다”는 운영 규칙이다. 확정 schedule도 실제 공급자 생산·출하·운송 이행을 보장하는 물리적 사실과는 다르다. 확정 상태와 실제 도착 불확실성을 분리해 기록해야 한다.

### 1.2 결정 시점에 이용 가능한 정보

의사결정 epoch \(\tau\)에서 정보집합을 다음과 같이 정의한다.

\[
\mathcal I_\tau =
\{F_{i,r,t},\ \widehat D_{i,r,t+h|\tau},\
\mathcal P(D_{i,r,t+h}|\mathcal I_\tau),\
B_{r,t},\ S_{r,t},\ p_{r,t},\
T_{r,t},\ I_{i,p},\ W_{i,p},\ K_{p,t}\}
\]

- \(F_{i,r,t}\): 현재 시점에 firm 상태인 품목 \(i\), lane \(r\), 시간 bucket \(t\)의 수량. 단위는 parts, packages 또는 shipment lines.
- \(\widehat D_{i,r,t+h|\tau}\): 시점 \(\tau\)에 예측한 forecast-only 추가 수요. 단위는 firm 수요와 동일.
- \(\mathcal P(D|\mathcal I_\tau)\): forecast-only 수요의 조건부 분포 또는 시나리오 집합.
- \(B_{r,t}\): 이미 예약·할당된 운송능력.
- \(S_{r,t}\): 운송사에서 추가로 살 수 있는 spot/ad-hoc 용량과 그 가용성.
- \(p_{r,t}\): 기본 계약·spot 운임, 취소료, 최소사용료 등 가격.
- \(T_{r,t}\): 이동시간 또는 도착시간 분포/불확실성 집합.
- \(I_{i,p}\): 공장 \(p\)의 품목 \(i\) 재고.
- \(W_{i,p}\): 품목별 작업지시·due time·batch 요구량.
- \(K_{p,t}\): dock, line, 보관공간, 차량·운전자 등 현장 자원 상태.

**중요한 구분:** firm schedule은 시점 \(\tau\)에 관측 가능한 committed quantity이고, forecast는 그 외 추가 수요의 분포다. 다만 firm schedule 자체의 취소·수정·미출하 가능성이 계측된다면 firm 수요도 실현 시나리오에서 변동시킨다. firm을 무조건 확정 실현량으로 간주하지 않는다.

### 1.3 예약 의사결정과 물리적 수량

예약 결정은 단순히 “부품 1만 개를 예약한다”가 아니다. 운송자원 \(k\)의 소비량 벡터를 만든다.

\[
a_j = (a_{j,\mathrm{pallet}}, a_{j,\mathrm{m^3}},
a_{j,\mathrm{kg}}, a_{j,\mathrm{lm}},
a_{j,\mathrm{equipment}}, a_{j,\mathrm{dock-min}})
\]

- pallet: pallet position 또는 표준 적재단위
- m³: 적재 부피
- kg: 총중량 또는 적용되는 chargeable weight
- lm: loading meter
- equipment: 냉장·위험물·특수 랙 등 전용 장비 슬롯
- dock-min: 상하차 작업에 필요한 dock 점유 시간

lane \(r\), 시간 bucket \(t\), 차량 유형 \(v\), 자원 차원 \(k\)의 용량을 \(C_{r,t,v,k}\)라 하면, 적재된 요청 집합 \(J\)는 다음을 모두 만족해야 한다.

\[
\sum_{j\in J} a_{j,k} \le C_{r,t,v,k}
\qquad \forall k
\]

부피와 중량을 단순 합산해 한 개 숫자로 만들면, 한 차원은 남는데 다른 차원이 먼저 소진되는 상황을 놓친다. 단일 vehicle-equivalent를 쓰려면 실제 적재 규칙·차량 유형·팔레트 적재 가능성으로 환산식을 검증해야 한다.

### 1.4 다른 산업의 실제 예약 단위

| 산업/사례 | 용량을 세는 단위 | 예약·배분 의사결정 | 자동차 인바운드에 주는 시사점 |
|---|---|---|---|
| 여객 항공 | 좌석 수, 운임등급별 booking limit | 낮은 운임 예약을 받을지, 미래 고운임 수요를 위해 좌석을 보호할지 결정 | 미래 수요를 위해 일부 용량을 보호한다는 구조만 전이. 운임을 자동차의 우선순위로 그대로 쓰면 안 됨. [S14][S15] |
| 항공화물 | 편별 pallet allotment, MCW(최소 청구 중량) | 장기 BSA(block space agreement)와 단기 ad-hoc 용량을 결합 | pallet/중량·최소사용 계약을 분리해 모델링. [S10] |
| 해상 컨테이너 | 항차·구간별 TEU slot, 컨테이너 유형 | 계약 slot과 spot slot을 동적으로 배분하고 empty container도 재배치 | 적재 slot과 빈 장비의 위치를 함께 최적화. [S6][S7][S16] |
| 클라우드 | VM/instance 수, vCPU·메모리 등 compute capacity와 사용기간 | 기본 예약계약 + 간헐적 급증을 위한 보충계약 | 안정적 기본수요와 급증분을 구분. 단, 클라우드 자원은 도로차량보다 훨씬 fungible함. [S17] |
| 자동차 인바운드(권고) | 위의 다차원 load vector + route/vehicle-hour/dock-time | 기본 차량·운송사 allotment와 spot/flexible reserve를 별도 결정 | parts 수량은 수요 입력, 예약량은 검증된 물리 용량 단위로 표현 |

공개 자료에서 “모든 OEM이 운송능력을 pallet 수로만 예약한다”거나 “모든 운송사가 truck-equivalent 하나만 쓴다”는 공통 규칙은 **not found**다. 이 보고서의 load vector는 표준 메시지 필드에 대한 주장이 아니라, 시뮬레이션 모델링 권고다.

---

## 2. 인접 분야에서 사용하는 방법과 수식

### 2.1 2단계 확률계획: 기본 용량을 먼저 사고, 실제 수요 뒤에 보충

항공화물 포워더와 여러 운송사 capacity management에서 직접 나타나는 구조다. 1단계에서는 장기 allotment를 선택하고, 2단계에서는 수요와 spot 공급이 드러난 뒤 항공편·운송사별로 배분한다. 2025년 Amaruchkul 연구는 shipment demand를 stochastic으로, flight travel time을 robust uncertainty set으로 다루는 다중 운송사 모델을 제시한다. 2026년 air-cargo 연구는 BSA와 ad-hoc capacity의 공급 불확실성을 실제 포워더 사례에서 함께 다룬다. [S9][S10]

자동차 물류에 맞춘 단순화 모델:

\[
\min_{x\ge0}\ c_B^\top x+
\sum_{\omega\in\Omega}p_\omega
\min_{z_\omega,s_\omega,u_\omega\ge0}
\left[
c_{A,\omega}^\top z_\omega+
L(s_\omega)+c_U^\top u_\omega
\right]
\]

제약:

\[
A(f+d_\omega-s_\omega)\le x+z_\omega
\]

\[
z_\omega\le S_\omega,\qquad
u_\omega\ge x+z_\omega-A(f+d_\omega-s_\omega)
\]

변수와 단위:

- \(x\): 불확실성이 드러나기 전에 확보하는 기본 예약 용량. pallet-slot, truck-hour, vehicle-equivalent 등.
- \(f\): 현재 firm shipment 수요.
- \(d_\omega\): 시나리오 \(\omega\)에서 실현되는 forecast-only 추가 수요.
- \(p_\omega\): 시나리오 확률, 합은 1.
- \(A\): shipment quantity를 물리 용량 벡터로 바꾸는 적재·자원 소모 행렬.
- \(z_\omega\): 수요 실현 뒤 사는 spot/ad-hoc 용량.
- \(S_\omega\): 시나리오별 spot 공급 가능량.
- \(s_\omega\): 미충족·지연 수요. 단위는 shipment 또는 part quantity.
- \(u_\omega\): 예약했지만 사용하지 않은 용량.
- \(c_B\): 기본 용량 단가.
- \(c_{A,\omega}\): 시나리오별 spot 단가.
- \(c_U\): 미사용 예약 용량 비용 또는 minimum-use/MCW 유사 비용.
- \(L(s_\omega)\): 미충족 때문에 생기는 정지·지각 등 시뮬레이션 장부 비용.

여기서 \(L\)은 TAKT의 실제 line-stoppage와 tardiness 구조를 반영해야 한다. line-stoppage는 구성품 하나가 부족해 batch가 시작되지 않을 때 전체 line에 영향을 줄 수 있으므로, part별 고정 부족비용으로 단순화하면 오차가 커질 수 있다. 최종 비교에서는 \(L\)을 대리함수로만 쓰고 전체 시뮬레이션 장부로 검증한다.

**확장:** 운송시간·spot 공급이 확률분포로 안정적으로 추정되지 않으면, \(T_\omega\in\mathcal U\) 같은 불확실성 집합을 두고 worst-case 또는 budgeted-robust 제약을 붙일 수 있다. Amaruchkul(2025)은 수요 확률성과 항공 운송시간 robust uncertainty를 결합한 예다. 자동차에서는 교통·기상·운전자 규정이 여행시간을 바꾸지만, 실제 규정 위반을 허용하는 방향으로 robust 해를 만들면 안 된다. [S9]

### 2.2 Rolling horizon / model predictive control

매 시점 전체 미래를 한 번에 확정하지 않는다.

1. 현재 정보 \(\mathcal I_\tau\)로 앞으로 \(H\) 기간의 용량·배분 문제를 푼다.
2. 첫 번째 실행 구간의 결정만 실제 예약·배차에 반영한다.
3. 다음 forecast update, firm schedule revision, 차량 위치 변화가 들어오면 상태를 갱신한다.
4. 남은 horizon을 다시 최적화한다.
5. 이미 출발·확정된 용량은 firm 상태로 고정하고, 아직 확정하지 않은 미래 부분만 재배분한다.

2021년 SteadieSeifi, Dellaert, van Woensel의 perishable multimodal transport 연구는 트럭·철도·바지선과 빈 장비 재배치를 포함한 scenario-based rolling-horizon 프레임워크를 제시한다. 계획 horizon은 며칠이다. 논문은 6·12·24·48시간 roll interval을 비교하며, main scenario experiment는 24시간 interval로 90회 rolling re-optimization을 수행한다. 20개 위치, 3개 운송수단, 90회의 rolling re-optimization을 포함한 실험에서 stochastic model의 평균 비용은 deterministic benchmark보다 약 4.20~12.24% 낮았고, 시나리오 크기에 따라 66~80%의 roll에서 개선되었다. 전체 재최적화를 하지 않는 부분 계획은 fixed cost 약 10.57%, total cost 약 12.18% 증가했다. [S3]

이 숫자는 농산물·다중운송·빈 장비가 포함된 논문 시나리오의 결과이지 자동차 부품의 보장된 절감률이 아니다. 전이 가능한 것은 **매번 모든 미래를 고정하지 않고, 새 정보가 들어올 때 남은 계획을 재계산하는 구조**다. 12시간을 TAKT의 정답 주기로 복사하면 안 된다.

### 2.3 동적 예약·booking limit·MDP/ADP

항공사와 해운사는 예약 요청이 순차적으로 들어오는 상황에서, 현재 요청을 수락하면 미래의 더 가치 있는 요청을 받을 공간이 줄어든다는 점을 모델링한다.

일반적인 MDP의 Bellman 식은 다음과 같다.

\[
V_t(s)=\min_{a\in\mathcal A(s)}
\left\{g(s,a)+
\mathbb E[V_{t+1}(S')\mid s,a]\right\}
\]

- \(s\): 남은 용량, firm bookings, accepted spot bookings, 취소·no-show 상태, empty vehicle/container 위치, 재고, due date, forecast 분포, 시간.
- \(a\): 수락·거절·수량 배정·예약 해제·재배치·차량 repositioning.
- \(g(s,a)\): 즉시 운송비·예약비·미사용비용·서비스 실패 비용.
- \(V_t(s)\): 현재 상태에서 남은 기간 동안 기대되는 최소 총비용.

상태공간이 커지면 정확한 dynamic programming 대신 approximate dynamic programming(ADP), value-function approximation, policy learning을 사용한다. 2024년 Wang, Meng, Tian의 liner-shipping 연구는 MDP의 차원 문제를 ADP와 stochastic-programming subproblem으로 근사해 동적 slot allocation을 만든다. 2025년 Gu, Wang, Wang은 spot container의 random arrivals, cancellations, no-shows를 포함한 ADP를 연구한다. [S6][S8]

**자동차에 필요한 상태:** 남은 truck-hour만이 아니라 차량의 현재 위치, 빈 복귀 여부, 다음 pickup 후보, 작업지시 due, 모든 구성품의 공장 재고, dock queue를 함께 넣어야 한다. 차량을 단순히 허브로 강제 복귀시키는 규칙은 빈 차량의 미래 pickup 기회를 상태에서 제거하는 정책이 된다.

### 2.4 항공사 수익관리의 protection level을 비용 기반 용량 보호로 바꾸기

항공사는 좌석 수 \(C\)를 여러 운임등급에 나누고, 낮은 운임의 현재 요청을 받을지 미래 높은 운임 수요를 위해 좌석을 남길지 결정한다. 2등급 단일 구간의 Littlewood rule은 미래 고운임 수요 \(D_H\), 고운임 \(r_H\), 저운임 \(r_L\)에 대해 보호 좌석 수 \(y\)를 다음과 같이 둔다.

\[
y=F_{D_H}^{-1}\left(1-\frac{r_L}{r_H}\right),
\qquad
B_L=C-y
\]

- \(F_{D_H}\): 미래 고운임 수요의 누적분포.
- \(y\): 미래 고운임 수요를 위해 보호하는 좌석 수.
- \(B_L\): 현재 저운임에 판매할 수 있는 booking limit.
- \(C\): 총 좌석 용량.

자동차에서는 운임 대신 shipment를 실어 나름으로써 줄어드는 downstream ledger cost를 가치로 쓸 수 있다. 일반화한 수락 규칙은 다음과 같다.

\[
V_j \ge \lambda^\top a_j+c_j
\]

- \(V_j=\mathbb E[C(\text{hold})-C(\text{accept }j)]\): shipment \(j\)를 수락했을 때의 기대 장부 절감액.
- \(a_j\): shipment가 소비하는 용량 벡터.
- \(\lambda\): 용량 제약의 shadow price(각 용량 단위의 한계 가치).
- \(c_j\): 운송·처리·예약 비용.

이 규칙은 “부품 가치가 높은 순서”나 “due가 빠른 순서”와 다르다. assembly batch가 모든 구성품을 동시에 요구하므로, 특정 shipment의 \(V_j\)는 다른 구성품 재고와 공장 line 상태에 따라 바뀐다. 따라서 부품별 고정 점수보다 batch/plant 영향을 재시뮬레이션해 추정하는 것이 맞다.

2026년 Balseiro, Kroer, Kumar의 single-leg revenue management with advice 연구는 예측·조언을 이용하는 온라인 예약 정책과 예측이 틀릴 때의 robustness를 함께 다룬다. 이 관점은 TAKT에도 적용된다. 예측이 좋은 구간에서는 advice를 활용하되, 예측이 틀려도 firm-only 또는 robust baseline보다 크게 나빠지지 않는 fallback을 유지한다. 항공 좌석의 수익 최대화 문제를 자동차의 정지·지각 비용 최소화 문제로 그대로 옮길 수는 없다. [S18]

### 2.5 Newsvendor quantile: 평균 forecast를 예약량으로 바로 쓰지 않기

단일 lane·단일 기간·한 가지 용량단위에서 forecast demand \(D\)를 예약량 \(B\)로 덮는 문제를 생각한다.

\[
\min_B\quad
C_o\,\mathbb E[(B-D)^+]+
C_u\,\mathbb E[(D-B)^+]
\]

최적 예약량은

\[
B^*=F_D^{-1}\left(\frac{C_u}{C_u+C_o}\right)
\]

- \(C_u\): 한 단위 부족의 한계비용. 예: spot surcharge, late delivery, line-stoppage의 기대 한계비용.
- \(C_o\): 한 단위 초과 예약의 한계비용. 예: 빈 차량·미사용 pallet allotment·예약료·minimum-use 비용.
- \(F_D^{-1}\): 수요분포의 quantile 함수.
- \(x^+=\max(x,0)\).

따라서 예약량은 일반적으로 forecast mean과 같지 않다. 부족이 초과보다 훨씬 비싸면 높은 quantile을 예약하고, 미사용 예약비용이 크면 낮은 quantile을 예약한다.

단, 자동차 공장의 line-stop은 부족 수량에 비례하지 않을 수 있다. 예를 들어 1개 품목이 부족해도 batch 전체가 시작되지 않을 수 있다. 이 경우 \(C_u\)는 단순한 “부품 1개당 정지비용”이 아니라, 그 품목·시간·재고 상태에서 추가 용량 1단위가 실제 장부를 얼마나 줄이는지로 추정해야 한다. newsvendor는 초기 기준선이고, 다품목·다공장·다자원 문제는 2단계 확률계획 또는 시뮬레이션 기반 평가가 필요하다. [S3][S12][S13]

꼬리위험을 별도로 관리하려면 loss \(L\)의 CVaR를 목적함수나 제약에 붙일 수 있다.

\[
\operatorname{CVaR}_{\alpha}(L)
=\eta+\frac{1}{1-\alpha}\mathbb E[(L-\eta)^+]
\]

여기서 \(\alpha\)는 신뢰수준, \(\eta\)는 VaR 경계값이다. 평균비용만 낮추고 드문 대규모 line-stop을 악화시키는 정책을 막는 보조 지표로 쓸 수 있다. 이는 권고하는 위험측정 확장이지, 인용한 모든 사례 논문이 동일한 CVaR식을 사용했다는 뜻은 아니다.

### 2.6 통계: point forecast 대신 quantile·분포·온라인 calibration

예약량을 결정하려면 평균 \(\mathbb E[D]\)만이 아니라 \(q_{0.5},q_{0.8},q_{0.9},q_{0.95}\) 같은 분위수 또는 전체 예측분포가 필요하다.

Quantile \(\alpha\)의 pinball loss는

\[
\rho_\alpha(y-q)=
(\alpha-\mathbf 1\{y<q\})(y-q)
\]

이다. \(y\)는 실제 수요, \(q\)는 예측 quantile이다. 평균 오차만 평가하는 MAE/RMSE와 달리, 예약량 결정에 필요한 비대칭 quantile 오차를 평가한다. M5 Uncertainty 대회는 9개 분위수 예측을 요구했다. [S19]

시간에 따라 수요분포가 변하면 과거의 quantile 예측이 과소·과대 커버될 수 있다. Adaptive Conformal Inference(ACI)는 관측된 interval miss를 이용해 miscoverage 수준을 온라인으로 조정한다. 단순한 형태는

\[
\alpha_{t+1}=
\operatorname{clip}\bigl(
\alpha_t+\gamma(\alpha-e_t),\
\epsilon,1-\epsilon
\bigr)
\]

- \(\alpha\): 목표 miscoverage.
- \(e_t=1\): 실제값이 예측구간 밖에 있으면 1, 안에 있으면 0.
- \(\gamma\): 업데이트 속도.
- \(\epsilon\): \(\alpha_t\)가 0 또는 1에 붙지 않게 하는 제한값.

실제 miss가 목표보다 많으면 \(\alpha_t\)를 낮춰 다음 예측구간을 넓히는 방향으로 움직인다. 이는 장기 평균 coverage를 조정하는 방법이지, 각 lane·각 품목의 조건부 coverage를 자동으로 보장하지 않는다. 자동차에서는 horizon별·lane별로 calibration을 확인해야 한다. [S20]

### 2.7 Forecast stability/congruence: 예측 수정이 예약 변경을 얼마나 흔드는가

같은 미래 날짜 \(t+h\)를 여러 forecast origin \(o\)에서 예측했을 때, 예측값이 얼마나 흔들리는지 별도 측정한다.

\[
\operatorname{Congruence}_{t+h}
=
\operatorname{Var}_{o\in\mathcal O}
\left(\widehat D_{t+h|o}\right)
\]

- \(t+h\): 동일한 미래 대상 기간.
- \(o\): 그 대상 기간을 예측한 서로 다른 시점(origin).
- \(\mathcal O\): 비교할 forecast origin 집합.

이 값이 크면 실제 수요가 아직 바뀌지 않았는데도 매 forecast update마다 예약량이 크게 바뀔 수 있다. 2025년 Pritularga, Kourentzes, Fildes의 forecast stability 연구는 예측 정확도와 안정성의 trade-off를 분석하고, 두 속성을 함께 고려하는 방법을 제안한다. [S21]

자동차에서는 안정성 자체를 무조건 높이면 안 된다. 실제 수요 급증·공급중단을 늦게 반영하는 부작용이 생길 수 있다. 따라서 forecast revision penalty는 운송사 취소료·예약 변경 비용을 반영하는 수준으로 두고, 실제 firm schedule revision이나 공급 차질은 즉시 반영해야 한다.

### 2.8 Decision-focused learning: forecast 정확도 대신 운영비용을 직접 학습

2024년 van der Haar, Wellens, Boute, Basten의 연구는 Supervised Learning for Integrated Forecasting and Inventory Control을 제안한다. 전통적인 forecast-then-optimize는 forecast loss를 줄인 뒤 재고정책을 최적화하지만, 이 연구는 주문량 결정과 forecast를 통합한 학습을 사용해 재고비용을 직접 목표로 삼는다. 실험 결과는 수요 특성·비용비율에 따라 달랐다. 모든 데이터셋에서 통합학습이 이기는 것은 아니며, 일부 범주에서는 feature-driven base-stock 정책이 더 낮은 비용을 냈다. [S12]

TAKT 적용 후보:
- 입력: firm schedule, forecast distribution, inventory, due date, lane capacity, carrier availability.
- 출력: base allotment, flexible reserve, spot booking limit 또는 후보 shipment의 accept/reject.
- 손실: forecast MAE가 아니라 전체 simulation ledger cost.
- 안전장치: 기존 정책과 동일한 legal constraints, no-new-blocked-order 조건, fallback 정책.

2026년 van der Haar, van Jaarsveld, Basten, Boute의 ASML spare-parts 연구는 deep reinforcement learning의 운영 배치를 다룬다. 60개 위치·약 10,000개 SKU 규모에서 기존 정책을 대체하기보다 기존 운영 알고리즘을 보강해 critical material shortage를 10% 넘게 줄였다고 보고한다. 이는 자동차 운송 예약에 대한 직접 검증은 아니지만, 학습 정책을 전체 운영 의사결정 시스템에 단번에 대체 적용하기보다, 기존 정책의 보완·후보 추천·가치 추정기로 넣는 접근을 지지한다. [S22]

### 2.9 경제학: 확정 구매와 capacity option을 구분

항공화물 route capacity 계약 연구는 wholesale 계약과 option 계약을 비교한다. wholesale은 용량을 확정 구매해 미사용 물량의 부담을 지고, option은 option premium을 먼저 내고 실제 필요할 때 exercise price를 지불하는 방식으로 예약권을 확보한다. Shaban, Chan, Chung, Qu(2021)는 서로 대체 가능한 항공화물 노선의 수요 불균형에 대해 mixed wholesale-option contract를 분석한다. 논문에서 제시한 long-term·medium-term·spot 구간은 특정 항공화물 계약 맥락의 사례이지, 모든 업종의 보편 기간은 아니다. [S4]

자동차에 맞춘 단순 계약비용 표현은 다음과 같다.

\[
C_{\mathrm{option}}(B,U)=
\Omega B+eU+c_{\mathrm{unused}}(B-U)^+
\]

- \(B\): 옵션으로 확보한 용량.
- \(U\): 실제 호출한 용량.
- \(\Omega\): 용량 1단위당 옵션 premium.
- \(e\): 호출 시 exercise price.
- \(c_{\mathrm{unused}}\): 미사용 옵션에 별도 비용이 있을 때의 비용. 없으면 0.

이 계약은 “미래 수요를 예측해 전량 확정 구매”하는 대신, 일부 용량을 호출할 권리로 확보한다. 그러나 자동차 운송사에서 동일한 option contract가 보편적으로 제공된다는 공개 근거는 **not found**다. 실제 carrier contract에 cancellation fee, minimum truck commitment, take-or-pay, capacity release가 있는지 확인해야 한다.

클라우드 분야의 Chen, Lei, Moinzadeh(2024)는 안정적인 base demand에 대한 기본 capacity contract와 간헐적 demand surge를 위한 supplementary contract를 결합한다. 일정 기간의 기본 용량과 급증 시 보충 용량을 분리하고, 계약의 구매·갱신·취소 기준을 최적화한다. 자동차에서는 월간 기본 운송능력과 단기 spot/flexible truck을 구분하는 설계로 전이할 수 있지만, 클라우드의 자원 탄력성·대체 가능성은 트럭보다 훨씬 크다. [S17]

---

## 3. 2021~2026년 인접 분야의 주요 진전

### 3.1 제조계획: firming은 “기간”만이 아니라 시스템 변경 규칙이다

SAP와 Oracle의 공식 문서는 firming/planning fence와 demand fence를 서로 다른 제어로 둔다. 이는 OEM이 forecast schedule과 firm schedule을 구분할 때도, “며칠까지 확정”이라는 숫자 하나만 저장하지 말고 다음을 별도 필드로 관리해야 함을 뜻한다.

- forecast/firm schedule status
- schedule line의 last-transmitted time
- schedule line의 last-confirmed time
- planning fence 길이
- demand fence 길이
- firming type / 자동 reschedule 허용 여부
- 예외 변경·취소 승인 기록

**수치 범위:** 보편적인 firm fence 일수는 SAP·Oracle 문서에서 **not found**. SAP는 material/MRP group 설정, Oracle은 user-defined 또는 lead-time 기반 설정을 제공한다. [S1][S2]

### 3.2 해상운송: slot allocation과 empty repositioning을 함께 결정

Liang, Ma, Wang, Liu, Tan(2024)은 stochastic demand 아래에서 loaded container slot과 empty container repositioning을 각 단계에서 함께 배분하는 dynamic programming 모델을 제시한다. 현재 empty-container stock, 이미 실현된 demand, 미래 평균 demand를 이용해 단계별 slot allocation을 결정한다. 자동차 트럭으로 옮기면 “현재 빈 트럭의 위치”와 “다음 pickup 가능성”을 함께 보고 복귀 여부를 결정하는 구조와 유사하다. 해상 컨테이너와 도로 트럭은 이동시간·적재·운전자 규정이 다르므로 정책 자체를 그대로 옮길 수는 없다. 공개된 논문 초록에서 자동차에 적용할 수 있는 일반 절감률은 **not found**다. [S7]

Wang, Meng, Tian(2024)은 liner shipping의 동적 slot allocation을 MDP로 표현하고, 상태공간 문제를 approximate linear programming으로 줄인다. booking request에는 컨테이너 수, 컨테이너 유형, 출발항, 도착항, booking horizon이 포함되며, 요청을 수락할지 거절할지를 순차적으로 결정한다. 공개 초록에서 TAKT로 일반화할 수 있는 수치 개선률은 **not found**다. [S6]

Gu, Wang, Wang(2025)은 spot container 요청의 random arrivals, cancellations, no-shows를 포함한 ADP를 연구한다. 논문 서론은 일부 컨테이너 시장에서 월간 취소가 30%를 넘고, 예시로 예약 19,309 TEU 중 11,593 TEU만 남아 약 40%가 취소된 사례, 일부 월의 no-show가 최대 30%에 이르는 사례를 인용한다. 논문의 ADP 실험은 slot utilization 최대 91.36%, 여러 실무 slot-allocation 정책 대비 profit 최대 33.26% 개선을 보고한다. 이 숫자는 해상 spot container의 배경·시뮬레이션 결과이며 자동차 OEM의 취소율이나 TAKT의 예상 개선률로 전이하면 안 된다. 자동차에서는 실제 취소·수정·미출하 로그를 먼저 측정해야 한다. [S8]

2026년 Li, Lei의 spot container 연구는 stochastic demand와 time-varying freight rates를 결합해 booking period를 세분화한 dynamic slot allocation을 제시한다. spot 수요가 들어오는 시간대와 운임이 변하는 구조를 고려한다는 점은 자동차의 carrier quote·spot availability가 시간에 따라 바뀌는 상황과 유사하다. 공개 초록에서 자동차에 전이 가능한 보편적인 수치 범위는 **not found**다. [S23]

### 3.3 항공화물: 기본 allotment와 ad-hoc capacity를 분리

Amaruchkul(2025)은 여러 항공사와 거래하는 freight forwarder의 capacity management를 다룬다. 장기 carrier allotment를 먼저 결정하고, 이후 매일 실제 shipment demand가 드러날 때 flight별로 배분한다. demand는 stochastic, flight travel time은 robust uncertainty set으로 모델링한다. 이 연구는 자동차 물류에서도 “수요 불확실성”과 “운송사 공급·운송시간 불확실성”을 분리해야 한다는 근거다. 공개 초록에서 구체적인 일반화 가능한 절감률은 **not found**다. [S9]

Amaruchkul(2026)은 태국의 대형 포워더 한 곳에서 2023년 1월 1일~10월 29일 Bangkok–Narita(BKK–NRT) 한 노선의 daily booking records를 사용해 BSA와 ad-hoc capacity를 함께 최적화했다. BSA는 편별 pallet allotment와 minimum chargeable weight(MCW)를 포함하고, ad-hoc capacity는 가용량·가격이 불확실한 추가 공급으로 취급한다. 2023년 10월의 4주 평가에서 현재 관행 대비 평균 비용 약 35% 감소, 완전정보 기준과의 gap을 56.4%에서 2.4%로 줄였다고 보고한다. 단일 포워더·단일 노선·짧은 평가창이므로 TAKT의 절감률 예측값으로 사용하면 안 된다. [S10]

이 사례에서 자동차로 옮길 핵심은 다음이다.

- 장기 기본 용량과 단기 ad-hoc 용량은 다른 비용·가용성 곡선을 가진다.
- 공급 가능량이 항상 확정되어 있다고 가정하지 않는다.
- 예약 단위는 부품 개수보다 carrier resource unit(pallet/flight, MCW 등)이다.
- 실제 수요 예측을 개선하기 전에, 공급 용량이 언제·얼마나·어떤 가격으로 उपलब्ध한지부터 기록해야 한다.

### 3.4 항공사 수익관리: 예약 업데이트 빈도는 출발일에 가까울수록 빨라질 수 있다

Wang, Wen, Lin, Pan, Wu, Zhuang(2025)은 단일 노선 항공사의 booking data로 demand forecast updating과 capacity control을 결합했다. 연구의 booking horizon은 출발 전 60일이며, 183개의 decision control points를 사용한다. 60~12일 전은 daily update, 11~4일 전은 3시간 간격, 3~0일 전은 hourly update로 세분한다. 8개 일일 항공편과 2년 booking data에서 Table 4의 dynamic policy 대 benchmark 차이는 항공편별로 약 1.63~14.53% 범위로 보고된다. 이 값은 해당 연구의 revenue metric과 데이터에 한정된다. [S14]

이 결과는 자동차에서 “30초 tick마다 재예약”을 권하지 않는다. 다만 firming·dispatch decision cadence를 고정값 하나로 두지 말고, due time이 가까워질수록 schedule update가 더 자주 들어오는지, 변경 비용이 커지는지 실험하라는 시사점이다.

항공사는 capacity가 소진되면 실제 수요가 관측되지 않는 censoring을 겪는다. 이미 booking limit에 도달한 이후의 요청은 관측된 판매량에 포함되지 않으므로, 단순히 실제 판매·출하량만 학습하면 잠재수요를 과소추정한다. 자동차에서도 운송능력 부족 때문에 출하되지 못한 수요, 부분 출하, 지연, 거절된 예약을 기록하지 않으면 forecast target이 capacity-censored 된다. [S14]

### 3.5 클라우드: 기본 수요와 간헐적 급증을 서로 다른 계약으로

Chen, Lei, Moinzadeh(2024)는 cloud capacity reservation에서 base contracts와 supplementary contracts를 결합한다. 장기 기본 용량으로 안정적 수요를 덮고, 짧고 간헐적인 surge에는 보충 용량을 사용한다. 연구는 계약 구매·갱신·취소를 threshold policy로 결정한다. 이는 자동차의 base carrier allotment + spot/flexible reserve와 구조적으로 유사하다. 그러나 cloud VM은 물리적 트럭처럼 특정 위치·시간·적재 제약에 묶이지 않으므로, 계약기간이나 용량의 fungibility를 그대로 옮길 수 없다. 공개 초록에서 자동차로 옮길 수 있는 정량 절감률은 **not found**다. [S17]

### 3.6 예측과 비용: forecast metric과 실제 의사결정 비용을 분리

van der Haar et al.(2024)은 integrated forecasting and inventory control에서 cost-sensitive learning을 연구한다. Theodorou, Spiliotis, Assimakopoulos(2025)는 M5 competition data로 forecasting accuracy와 inventory performance의 관계를 실험한다. 핵심은 forecast score의 순위가 재고비용 순위와 항상 같지 않다는 점이다. underage/overage 비용비, demand intermittency, lead time에 따라 더 정확한 point forecast가 더 낮은 비용을 보장하지 않는다. [S12][S13]

Ono et al.(2026)은 M5 기반 inventory cost reduction을 위한 forecast model selection에서 시계열 특성과 shortage cost를 함께 사용한다. 연구는 underage cost를 unit shortage cost의 1~25% 범위로 바꿔 모델 선택을 분석한다. 이는 예측모델을 MAPE 하나로 고르지 말고, 부족비용과 수요 특성에 맞춰 선택하라는 최근 방향이다. 다만 자동차 line-stoppage 비용은 SKU별 underage cost보다 더 비선형이므로, TAKT에서는 simulator ledger 기반 평가가 필요하다. [S24]

### 3.7 산업 적용형 강화학습: 기존 정책을 대체하기보다 보강

van der Haar et al.(2026)은 ASML spare-parts inventory management에서 deep reinforcement learning의 산업 적용을 연구한다. 약 10,000 SKU와 60개 location에서 critical material shortages를 10% 넘게 줄였다고 보고한다. 연구의 시사점은 대규모 의사결정에서 학습 정책을 기존 운영 규칙과 결합해 검증하는 것이다. TAKT에서는 바로 dispatch policy 전체를 DRL로 대체하기보다, 예약량 후보 생성·marginal value 추정·spot capacity 우선순위 보조부터 시험하는 편이 안전하다. [S22]

---

## 4. 수치 결과와 TAKT로의 전이 가능성

| 연구/산업 | 보고된 수치 | 실험 조건 | TAKT 전이 판정 |
|---|---:|---|---|
| SteadieSeifi et al. (2021), perishable multimodal transport | stochastic rolling model이 deterministic 대비 평균 비용 약 4.20~12.24% 낮음; 66~80%의 roll에서 개선 | 20 locations, truck/train/barge, 90 rolls, 6/12/24/48h roll 비교, 며칠 planning horizon | **구조 전이 가능.** rolling re-optimization·scenario demand는 전이. 절감률·12h 주기는 전이 불가. [S3] |
| Wang, Meng, Tian (2024), liner shipping | 공개 초록에서 일반화 가능한 수치 개선률 not found | 동적 container booking request 수락·거절, MDP와 approximate linear programming | **방법 전이 가능.** 요청 단위와 순차 수락·거절 구조를 전이. [S6] |
| Gu et al. (2025), spot containers | ADP 실험 slot utilization 최대 91.36%, profit 개선 최대 33.26%; 배경자료에서 월간 취소 30% 초과·40% 취소 사례·일부 월 no-show 최대 30% 인용 | 해상 spot container booking, random arrivals/cancellations/no-shows | **취소상태 변수와 ADP 구조만 전이.** 비율과 성과 숫자는 자동차에 전이 금지. TAKT 실제 로그로 추정. [S8] |
| Wang et al. (2025), airline forecast updating | 60일 horizon; 183 decision points; daily → 3-hourly → hourly update; dynamic policy gap 약 1.63~14.53% | 8개 일일 항공편, 2년 booking data, 항공사 단일 노선 | **update cadence의 방향만 전이.** 60일과 update interval은 자동차 표준이 아님. [S14] |
| Amaruchkul (2026), air cargo forwarder | 현재 관행 대비 평균 비용 약 35% 감소; full-information gap 56.4% → 2.4% | 2023 BKK–NRT 한 노선, 한 포워더, 4주 평가; BSA+ad-hoc supply | **가장 직접적인 구조 유사성.** base allotment와 불확실 spot 공급을 분리. 35%는 TAKT 예상 절감률이 아님. [S10] |
| van der Haar et al. (2024), inventory control | 비용 기준 직접학습의 성능은 수요 유형·비용비에 따라 다르고, 모든 범주에서 기존 heuristic을 이기지 않음 | 실제 소매점 일별 수요와 합성 실험, 재고정책 비교 | **평가 원칙 전이.** forecast metric 대신 장부 비용으로 학습·판정. [S12] |
| van der Haar et al. (2026), ASML spare parts | critical material shortage 10% 초과 감소 | 약 10,000 SKU, 60 locations, 기존 운영정책 보강 | **운영 통합 원칙 전이.** DRL 전체 대체가 아니라 정책 보조부터 시험. [S22] |

### 4.1 수치의 경계

- 항공사의 60일 booking horizon은 자동차 OEM의 frozen horizon을 뜻하지 않는다.
- 항공화물 BSA의 pallet allotment와 MCW는 특정 포워더 계약의 단위다. 자동차 carrier contract의 minimum-use 조건이 같다는 근거는 **not found**.
- 해상 컨테이너의 취소·no-show 비율을 자동차의 출하취소율로 쓰면 안 된다.
- 클라우드 기본·보충 계약은 fungible compute capacity라는 전제가 강하다. 도로 트럭은 위치·차량형식·운전자시간·적재조건 때문에 같은 방식으로 풀 수 없다.
- M5·소매재고 데이터의 28일 horizon은 TAKT의 8.6일 simulation horizon과 시간 구조가 다르다.
- 2026년 BSA 연구의 35% 절감은 특정 단일 노선·단일 포워더·2023년 기록의 실험 결과다. 자동차에 대한 기대효과 추정치로 사용하지 않는다.

---

## 5. 공개 데이터·벤치마크·오픈소스

### 5.1 공개 데이터

| 데이터/벤치마크 | 접근·라이선스 | 포함 내용 | 이 과제에서 가능한 용도 | 한계 |
|---|---|---|---|---|
| M5 Forecasting Accuracy / Uncertainty | Kaggle에서 데이터 다운로드. 라이선스 표기는 “Subject to Competition Rules”; Kaggle 계정·대회 규칙 확인 필요. [S19] | Walmart 3,049개 상품, 42,840개 계층 시계열, 일별 판매, 가격·달력·프로모션, 28일 forecast; uncertainty track은 9개 분위수 | quantile forecast, intermittent demand, hierarchical aggregation, pinball loss 검증 | 소매 판매량이지 자동차 출하·차량 capacity가 아님. 경쟁 규칙을 일반 상업 재배포 라이선스로 간주하지 말 것. |
| U.S. Freight Analysis Framework 6 (FAF6) | BTS가 CSV/MS Access 다운로드 제공. 2026년 release, 2022 base year. 별도 재사용 라이선스 표기는 페이지에서 **not found**. [S25] | 미국 지역 OD, 42 commodity types, mode별 tonnage·value | lane-level prior, commodity/mode 분포, 거시 수요 시나리오 | 연 단위·지역 단위 집계. 일별 booking, carrier별 available capacity, firm/frozen schedule은 없음. |
| Eurostat European Road Freight Survey | 집계 데이터는 공개 데이터브라우저에서 조회 가능. EU 데이터 재사용은 출처 표시 조건으로 상업·비상업 이용 허용(예외·제3자 데이터 확인). 익명 microdata는 scientific-use file로 신청·인정 절차 필요. [S26] | 차량·여정·화물 관련 변수, 적재·공차 km, tonnes, tonne-km, journey, loading/unloading region; microdata는 연도별 조사자료 | empty/loaded movement 비율, 운행거리·화물량의 외부 sanity check | 분기 조사·연간 공개 통계. 자동차 OEM의 EDI schedule line이나 실시간 carrier booking data가 아님. |
| 2021~2026 항공·해상 논문 사례 데이터 | 논문별로 포워더·항공사·선사 제공 데이터가 다수. 원자료 공개는 확인되지 않은 사례가 많음. | 항공 booking, BSA, TEU slot, cancellations, empty-container stocks | 정책 구조와 실험 설계 참고 | 실제 booking-level data 접근은 **not found** 또는 저자·기업 승인 필요. |
| 공개 OEM DELFOR/DELJIT firm/forecast history | **not found** | OEM별 schedule line revision history, carrier reservation, 실제 출하/도착의 결합자료 | 직접 benchmark에 가장 필요한 데이터 | 공개 검색에서 상업용·재현 가능한 데이터셋을 찾지 못함. 내부 EDI/운송사 기록이 필요. |

### 5.2 오픈소스 구현

| 프로젝트 | 용도 | 공개 라이선스/접근 | 주의점 |
|---|---|---|---|
| Microsoft ProbTS — https://github.com/microsoft/ProbTS | point 및 distributional forecasting을 여러 horizon에서 비교하는 benchmark toolkit | MIT | benchmark pipeline이지 자동차 booking optimizer는 아님. 개별 dataset license는 따로 확인. [S27] |
| Amazon Chronos — https://github.com/amazon-science/chronos-forecasting | pretrained time-series forecasting, probabilistic forecast baseline | 저장소 Apache-2.0 | model checkpoint별 사용조건·데이터 출처도 별도 확인. 도메인 calibration 필요. [S28] |
| Google TimesFM — https://github.com/google-research/timesfm | time-series foundation model baseline | 저장소 Apache-2.0 | zero-shot 성능이 자동차 수요분포의 calibration을 보장하지 않음. quantile/interval coverage를 별도 측정. [S29] |
| van der Haar et al. integrated forecasting/inventory control code — https://github.com/JFvdH/SL-for-Int-FC-and-IC | cost-sensitive supervised learning 재현·정책학습 참고 | MIT | README는 실제 retailer data를 기밀로 인해 공개하지 않는다고 설명. 코드 공개가 원자료 공개를 뜻하지 않음. [S30] |
| Pyomo — https://github.com/Pyomo/pyomo | 2-stage stochastic/MIP/robust formulation 작성 | BSD-3-Clause | scenario generation·nonanticipativity·decomposition은 사용자 구현 필요. [S31] |
| HiGHS — https://github.com/ERGO-Code/HiGHS | LP/MIP solver | MIT | 전체 stochastic model을 자동으로 만들어 주는 것은 아님. Pyomo 등 모델링 계층 필요. [S32] |
| StableForecasting — https://github.com/rakshitha123/StableForecasting | forecast stability 논문 실험 참고 | 공개 저장소는 확인했으나 root license **not found** | 라이선스 확인 전 제품 코드에 복사·재배포하지 말 것. [S33] |
| Industrializing DRL for OSPIM — https://github.com/JFvdH/Industrializing-DRL-for-OSPIM | spare-parts DRL 연구 구현 참고 | 공개 저장소 root license **not found** | 읽기·재현 참고와 상업적 재사용 권한을 구분. [S34] |

### 5.3 데이터 공백

- 공개 OEM DELFOR/DELJIT schedule history와 firm/forecast status change log: **not found**.
- 공개 자동차 운송사의 lane/day별 available truck capacity·spot quote·rejection history: **not found**.
- 자동차 인바운드에서 firm schedule이 실제 도착으로 이행되는 확률, 취소율, no-show율의 공개 범용 수치: **not found**.
- 항공화물·해상 컨테이너의 취소율을 자동차에 대신 적용할 근거: **not found**.

따라서 TAKT의 시뮬레이션 계측 데이터가 가장 적합한 초기 benchmark다. 외부 데이터는 수요 시계열의 특성, 운송량 단위, 운송거리·공차 이동의 sanity check로 사용하고, 자동차의 예약 취소율이나 firm horizon을 대체하지 않는다.

---

## 6. TAKT에서 재현할 실험

### 6.1 계측: 의사결정 당시의 정보만 저장

각 booking/dispatch decision epoch에 다음 snapshot을 남긴다.

1. firm schedule line: 품목, 공장, 수량, due, status, last revision time, confirmation time.
2. forecast-only demand: forecast origin, horizon, point forecast, quantiles 또는 scenario ID.
3. carrier supply: route, date/time bucket, vehicle class, booked capacity, remaining capacity, spot quote, quote expiry, acceptance/rejection.
4. shipment conversion: parts → packaging → pallet/volume/weight/loading meter → truck/vehicle-hour.
5. cancellations/revisions: 요청 취소, 수량 변경, firm↔forecast status change, supplier no-show, carrier cancellation.
6. actual execution: pickup, departure, arrival, partial delivery, dock wait, empty movement, legal driving/rest state.
7. downstream effect: plant inventory, batch start/block, line-stoppage ticks, work-order closure, tardiness.

각 snapshot은 그 시점까지 알려진 데이터만 포함한다. 미래 schedule revision이나 미래 실제 출하량을 입력으로 쓰면 leakage다.

### 6.2 비교 정책

| 팔 | 예약 규칙 | 역할 |
|---|---|---|
| B0 — firm-only | 현재 firm 수요를 물리 용량으로 환산해 예약. forecast-only 수요는 기본 용량에 넣지 않음. | 가장 단순한 기준선 |
| B1 — mean forecast | firm + forecast mean으로 기본 용량을 예약. spot recourse는 기존 방식 유지. | 평균 예측 기반 기준선 |
| B2 — quantile/news-vendor | firm + 비용비로 계산한 quantile 예약량. 부족·미사용 비용은 validation seed에서 추정하고 test seed에서는 고정. | 분포·비대칭 비용 기준선 |
| B3 — two-stage rolling | 기본 allotment를 1단계로 예약하고, 실제 schedule update/수요·공급 관측 후 spot capacity와 배분을 재최적화. | 주 검증 대상 |
| PI — perfect-information diagnostic | 미래 수요·공급을 미리 아는 upper/lower bound 계산. 실제 운영정책으로 사용하지 않음. | regret 상한/하한 확인 |

B3는 처음부터 full MDP/DRL일 필요가 없다. 먼저 2-stage scenario model + rolling horizon으로 기준 성능을 만든 다음, 계산량이 문제가 될 때 ADP/value-function surrogate로 근사한다.

### 6.3 horizon과 업데이트 주기 실험

시뮬레이션 tick은 30초지만, 예약 결정을 30초마다 바꾸는 것은 권하지 않는다. 예약 변경은 schedule revision, booking cutoff, 출발·도착 이벤트, 또는 운영자가 정한 control interval에서 실행한다.

초기 실험 grid(표준값이 아니라 비교용 설정):

- firm/planning fence \(F\): 6h, 12h, 24h, 48h.
- forecast lookahead \(H\): 1일, 3일, 5일, 7일.
- rolling interval: 6h, 12h, 24h 또는 schedule revision event-driven.
- forecast outputs: mean, 0.5/0.8/0.9/0.95 quantile, full scenario set.
- spot supply: deterministic baseline과 stochastic availability 두 조건.

6~48시간의 roll interval은 SteadieSeifi et al.의 비교 범위에서 가져온 실험 후보일 뿐, TAKT의 최적 interval이라는 뜻은 아니다. [S3]

### 6.4 학습·검증·held-out 구성

- Train/validation: 네 개 board의 과거 simulation seeds 또는 event snapshots.
- Held-out: BMW Spartanburg board 전체를 policy tuning에서 제외하고 최종 일반화 시험으로 사용. board 간 차이가 너무 크다면, 별도로 각 board 안에서 시간순 마지막 구간과 seed pair를 held-out으로 둔다.
- Stress case: held-out board에서 forecast demand가 training distribution의 상위 꼬리이고, ad-hoc capacity가 하위 꼬리인 scenario를 선택한다. 임의로 “수요 +20%”를 정하지 말고 training distribution의 empirical quantile로 정의한다.
- 모든 정책은 같은 random seed, 같은 exogenous demand, 같은 travel-time shock, 같은 supplier/vehicle failure를 공유한다.
- 정책 파라미터와 최소 경제효과 \(\delta\)는 test seed를 보기 전에 고정한다.

### 6.5 평가 지표

Primary outcome:
- total cost = line-stoppage + tardiness + truck wages/fuel/depreciation/wear + inventory holding + booking/spot/unused capacity costs.
- paired seed별 total cost difference.

Secondary:
- OTIF.
- line-stoppage ticks.
- tardiness quantity-weighted ticks.
- reserved capacity utilization = used capacity / booked capacity.
- spot capacity share와 spot surcharge.
- unused base allotment.
- empty truck time / empty repositioning.
- dock waiting, blocked work orders, legal driving/rest violations.

Forecast diagnostics:
- pinball loss by quantile.
- CRPS 또는 weighted interval score.
- quantile coverage.
- forecast congruence/revision variance.
- booking revision count와 변경 비용.

Forecast MAE 개선만으로 B3를 채택하지 않는다. primary outcome은 전체 시뮬레이션 장부다.

### 6.6 paired test와 표본 수

seed \(s\)별 비용차를

\[
d_s=C_{\mathrm{new},s}-C_{\mathrm{base},s}
\]

로 둔다. 평균 paired difference는

\[
\bar d=\frac{1}{n}\sum_{s=1}^{n}d_s
\]

이고, paired t-interval의 기본 형태는

\[
\bar d\pm t_{n-1,0.975}\frac{s_d}{\sqrt n}
\]

이다. 비용분포가 심하게 비대칭이면 paired bootstrap을 병행한다.

표본 수는 임의로 15쌍 또는 30쌍을 정답으로 삼지 말고, pilot에서 얻은 paired standard deviation \(\sigma_d\)와 최소 의미효과 \(\delta\)로 계획한다.

\[
n \approx
\left(
\frac{(z_{1-\alpha/2}+z_{1-\beta})\sigma_d}{\delta}
\right)^2
\]

여기서 \(\alpha\)는 1종 오류, \(1-\beta\)는 검정력이다. 현재 프로젝트의 paired-seed 비교 방식을 유지하되, 정책 선택 전 표본 수·신뢰구간·경제적 최소 효과를 사전등록한다.

### 6.7 이 방법을 기각해야 하는 결과

다음 중 하나라도 발생하면 B3 또는 선택한 forecasting/control method를 채택하지 않는다.

1. held-out board에서 B3의 total cost가 B0/B1/B2보다 낮지 않고, paired confidence interval이 사전등록한 최소 경제효과 \(-\delta\)를 넘지 못한다.
2. total cost는 줄어도 OTIF가 사전등록한 비열등성 margin보다 악화된다.
3. line-stoppage 또는 tardiness가 증가하고, 그 증가가 truck/holding cost 절감으로 정당화되지 않는다.
4. held-out demand quantile의 coverage가 목표에서 벗어나거나, forecast update가 바뀔 때 booking decision이 과도하게 흔들린다.
5. forecast metric만 좋아지고 total ledger cost가 좋아지지 않는다.
6. 실제 시점에 이용 가능하지 않은 미래 schedule, 미래 carrier availability, 미래 realized demand를 사용해야만 성능이 좋아진다.
7. container/airline의 취소율·no-show율을 자동차에 그대로 넣어야만 효과가 발생한다.
8. 신규 legal violation, 신규 blocked work order, 물리적으로 불가능한 적재·dock allocation이 발생한다.
9. 8.6일 finite horizon의 끝에서 미완료 주문·미사용 예약비용을 누락해야만 비용이 좋아 보인다.

**Finite-horizon 주의:** 8.6일 run만으로 6~12개월 계약의 가치를 검증할 수 없다. 장기 allotment를 시험하려면 그 용량과 계약비를 run 시작 시점의 초기 상태로 주입하거나 여러 booking cycle을 포함하도록 horizon을 연장한다. run 끝에서 열린 work order의 지각비용이 누락되지 않도록 terminal accounting도 고정한다.

---

## 7. TAKT로 전이할 것과 전이하지 않을 것

### 전이할 것

1. **시간 fence를 별도 변수로 관리:** forecast horizon, demand time fence, firm/planning fence, 실제 dispatch cutoff를 분리한다. 길이는 supplier·carrier lead time, schedule revision 빈도, 변경 비용으로 결정한다. [S1][S2]
2. **기본 용량 + flexible/spot reserve:** 장기 allotment를 firm 수요 전체에 무조건 맞추기보다, 안정적 base와 불확실한 surge를 분리한다. [S9][S10][S17]
3. **운송사 공급 불확실성을 수요 불확실성과 분리:** spot capacity availability, price, cancellation, travel time을 scenario로 모델링한다. [S9][S10]
4. **예약 단위는 물리 용량:** parts → package/load vector → vehicle/resource capacity로 환산한다. [S6][S10]
5. **rolling re-optimization:** 새 firm schedule, forecast revision, carrier quote, vehicle position이 들어올 때 남은 계획만 다시 푼다. [S3][S7]
6. **빈 차량 repositioning을 loaded allocation과 공동 결정:** 고정된 empty return 규칙을 먼저 강제하지 말고 다음 pickup의 기대가치와 위치를 상태로 둔다. [S7]
7. **forecast distribution과 cost-sensitive policy:** 평균 예측이 아니라 quantile·scenario를 쓰고, forecast accuracy가 아니라 total ledger cost로 판단한다. [S8][S12][S13][S19]
8. **fallback/robustness:** forecast advice가 틀리면 firm-only 또는 robust baseline으로 되돌아갈 수 있게 한다. [S18]

### 전이하지 않을 것

1. 항공사 좌석 보호공식의 fare ratio를 자동차 부품 우선순위에 그대로 적용하지 않는다. 자동차에서는 marginal ledger savings와 assembly dependency가 중요하다.
2. 해상 컨테이너 취소 30~40%, no-show 30%를 자동차 supplier/carrier cancellation rate로 사용하지 않는다. 실제 데이터는 **not found**.
3. 항공사의 60일 horizon, 항공화물의 6~12개월 contract window, 클라우드 1년 base contract를 TAKT의 firm horizon으로 복사하지 않는다.
4. cloud VM의 fungible capacity 가정을 truck·driver·dock·temperature-controlled load에 적용하지 않는다.
5. foundation model의 zero-shot benchmark score를 자동차 수요 quantile의 calibration으로 간주하지 않는다.
6. 항공화물 BSA 사례의 35% 비용 절감, 해운 slot 사례의 33.26% profit 개선, ASML spare-parts의 10% shortage 감소를 TAKT의 기대효과로 사용하지 않는다.

---

## 8. 최종 권고: 이 관점이 TAKT에 바꾸는 것

| TAKT에 대한 권고 | 왜 바꾸는가 | 지원 출처 |
|---|---|---|
| Forecast horizon, demand time fence, firm/planning fence를 별도 변수로 구현 | forecast는 정보, fence는 계획 변경 규칙이므로 동일 필드로 관리하면 안 됨 | SAP·Oracle 공식 문서 [S1][S2] |
| 예약량을 part count가 아니라 검증된 load/capacity vector로 저장 | 항공화물 pallet/MCW, 해운 TEU, 항공 좌석처럼 carrier resource 단위가 다름 | [S6][S10] |
| 장기 base allotment와 단기 spot/flexible reserve를 분리 | 여러 carrier·불확실 공급을 가진 forwarder의 2단계 구조가 직접 유사 | [S9][S10][S17] |
| firm demand는 1단계, forecast-only demand와 spot supply는 시나리오 recourse로 모델링 | 수요와 운송사 공급의 불확실성을 구분 | [S9][S10] |
| schedule update/booking cutoff에서 rolling horizon으로 재최적화 | 다중운송·빈 장비 연구가 순차 정보와 재배분의 가치를 보임 | [S3][S7] |
| 빈 트럭 복귀를 미래 pickup/차량 위치와 함께 최적화 | 해상 empty-container repositioning과 같은 reusable-capacity 문제 | [S7] |
| mean forecast가 아닌 cost-derived quantile을 예약 기준선으로 추가 | 부족·초과 비용이 비대칭 | [S3][S12][S19] |
| forecast MAE 대신 total ledger cost로 정책을 선택 | 예측 순위와 재고·운영 비용 순위가 다를 수 있음 | [S12][S13][S24] |
| 취소/no-show는 외부 비율을 가져오지 말고 TAKT에서 별도 계측 | 해상 spot 시장의 수치는 자동차에 전이 불가 | [S8] |
| 8.6일 run에서는 short-term policy만 우선 검증 | 장기 계약 horizon은 현재 simulation window보다 길다 | [S4][S10] |

---

## 9. 참고문헌 및 원문 URL

### 표준·공식 시스템 문서

**[S0] Odette. Ordering process.** 공식 프로세스 진입점.  
URL: https://www.odette.org/process/ordering

**[S0a] Q126 기존 일반 조사.** 이번 보고서에서 반복하지 않은 기존 Q126 survey.  
URL: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q126/webgpt.md

**[S1] Oracle. Oracle Fusion Cloud Supply Planning — Plan Time Fences / Demand Time Fence.** Demand Time Fence와 Planning Time Fence를 구분하고, forecast와 sales order 수요 사용 범위를 제어하는 공식 문서.  
URL: https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26d/faupc/how-the-planning-time-fence-date-is-calculated.html
URL: https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26d/fapim/item-planning-attributes.html

**[S2] SAP. SAP S/4HANA Cloud MRP — Planning Time Fence and Firming Procurement Proposals.** planning time fence와 firming type 관련 공식 문서.  
URL: https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/cc11ab8ac2144ae7b6e8b4154f5c9075.html?locale=en-US  
URL: https://help.sap.com/docs/SAP_S4HANA_CLOUD/af9ef57f504840d2b81be8667206d485/c798b6535fe6b74ce10000000a174cb4.html

### 운영연구·운송·계약

**[S3] SteadieSeifi, M., Dellaert, N. P., & van Woensel, T. (2021). “Multi-modal transport of perishable products with demand uncertainty and empty repositioning: A scenario-based rolling horizon framework.” European Journal of Transport and Infrastructure Research.**  
URL: https://doi.org/10.1016/j.ejtl.2021.100044

**[S4] Shaban, A., Chan, F. T. S., Chung, S. H., & Qu, T. (2021). “A mixed wholesale-option-contract to fix the demand imbalance between substitutable air cargo routes.” Expert Systems with Applications, 182, 115300.**  
URL: https://doi.org/10.1016/j.eswa.2021.115300

**[S6] Wang, Y., Meng, Q., & Tian, X. (2024). “Dynamic container slot allocation for a liner shipping service.” Transportation Research Part B: Methodological.** ADP-based dynamic slot allocation; reported utilization up to 91.36% and profit improvement up to 33.26%.  
URL: https://doi.org/10.1016/j.trb.2023.102874

**[S7] Liang, J., Ma, Z., Wang, S., Liu, H., & Tan, Z. (2024). “Dynamic Container Slot Allocation with Empty Container Repositioning under Stochastic Demand.” Transportation Research Part E, 187, 103603.**  
URL: https://doi.org/10.1016/j.tre.2024.103603

**[S8] Gu, Y., Wang, Y., & Wang, T. (2025). “An Approximate Dynamic Programming Approach to Dynamic Slot Allocation of Spot Containers with Random Arrivals, Cancellations, and No-Shows.” Transportation Research Part E, 193, 103837.**  
URL: https://doi.org/10.1016/j.tre.2024.103837

**[S9] Amaruchkul, K. (2025). “Capacity management of forwarder with multiple carriers under uncertain flight travel time and stochastic shipment demand.” International Transactions in Operational Research.**  
URL: https://doi.org/10.1111/itor.13613

**[S10] Amaruchkul, K. (2026). “Capacity planning for an air cargo freight forwarder under demand and ad hoc supply uncertainty.” Journal of Air Transport Management, 137, 103073.**  
URL: https://doi.org/10.1016/j.jairtraman.2026.103073

**[S14] Wang, S., Wen, K., Lin, J., Pan, H., Wu, L., & Zhuang, W. (2025). “Airline revenue management with demand forecast updating: a case study of single-leg data.” Enterprise Information Systems.**  
URL: https://doi.org/10.1080/17517575.2025.2492760

**[S16] Choi, J., Na, S., & Shin, Y. (2026). “Empty container repositioning under demand uncertainty with multiple transportation speed options: An approximate dynamic programming approach.”**  
URL: https://doi.org/10.1016/j.cie.2026.112219

**[S17] Chen, X., Lei, Q., & Moinzadeh, K. (2024). “Cost Optimization in Cloud Computing: Capacity Reservation for Intermittent Random Demand Surges.” Production and Operations Management, 33(6), 1265–1284.**  
URL: https://doi.org/10.1177/10591478241251614

**[S18] Balseiro, S. R., Kroer, C., & Kumar, R. (2026). “Single-Leg Revenue Management with Advice.” Operations Research, 74(1), 243–259.**  
URL: https://doi.org/10.1287/opre.2022.0363

**[S23] Li, L., & Lei, C. (2026). “Dynamic Slot Allocation for Spot Containers under Stochastic Demand and Time-Varying Freight Rates.” Transportation Research Record.**  
URL: https://doi.org/10.1177/03611981261481821

**[S24] Ono, K., et al. (2026). “Forecasting model selection for inventory cost reduction: insights on time-series features and model selection.” International Journal of Production Research.**  
URL: https://doi.org/10.1080/21681015.2026.2750831

**[S23a] Li, F., Xie, W., Zhong, Y., & Zhou, Y.-W. (2026). “Capacity Configuration and Allocation Under Capacity Risk: Trade-Offs Between Fill Rates and Costs.” Production and Operations Management, 35(6), 2146–2165.**  
URL: https://doi.org/10.1177/10591478251399287

### 통계·예측·의사결정 학습

**[S12] van der Haar, J. F., Wellens, A., Boute, R. J., & Basten, R. J. I. (2024). “Supervised Learning for Integrated Forecasting and Inventory Control.” European Journal of Operational Research.**  
URL: https://doi.org/10.1016/j.ejor.2024.07.004

**[S13] Theodorou, E., Spiliotis, E., & Assimakopoulos, V. (2025). “Forecasting accuracy and inventory performance: Evidence on their relationship from the M5 competition data.” European Journal of Operational Research.**  
URL: https://doi.org/10.1016/j.ejor.2024.12.033

**[S19] Makridakis, S., Spiliotis, E., & Assimakopoulos, V. (2022). “The M5 accuracy competition: Results, findings, and conclusions.” International Journal of Forecasting.**  
URL: https://doi.org/10.1016/j.ijforecast.2021.11.013  
M5 Accuracy data: https://www.kaggle.com/c/m5-forecasting-accuracy/data  
M5 Uncertainty data: https://www.kaggle.com/c/m5-forecasting-uncertainty/data

**[S20] Gibbs, I., & Candès, E. J. (2021). “Adaptive Conformal Inference Under Distribution Shift.” NeurIPS 2021.**  
URL: https://arxiv.org/abs/2106.00170

**[S21] Pritularga, D., Kourentzes, N., & Fildes, R. (2025). “On forecast stability.” International Journal of Forecasting.**  
URL: https://doi.org/10.1016/j.ijforecast.2025.01.006

**[S22] van der Haar, J. F., van Jaarsveld, W., Basten, R. J. I., & Boute, R. N. (2026). “Industrializing Deep Reinforcement Learning for Operational Spare Parts Inventory Management.” European Journal of Operational Research, 334(1), 128–140.**  
URL: https://doi.org/10.1016/j.ejor.2026.04.006  
Code: https://github.com/JFvdH/Industrializing-DRL-for-OSPIM

**[S27] Zhang, J., Wen, X., Zhang, Z., Zheng, S., Li, J., & Bian, J. (2024). “ProbTS: Benchmarking Point and Distributional Forecasting across Diverse Prediction Horizons.” Advances in Neural Information Processing Systems 37, Datasets and Benchmarks Track.**  
URL: https://papers.nips.cc/paper_files/paper/2024/hash/55f2a27b1ac39dbfdd0fc83742dc87d7-Abstract-Datasets_and_Benchmarks_Track.html  
Code: https://github.com/microsoft/ProbTS

**[S28] Ansari, A. F., et al. (2024). “Chronos: Learning the Language of Time Series.” Transactions on Machine Learning Research.**  
URL: https://arxiv.org/abs/2403.07815  
Code: https://github.com/amazon-science/chronos-forecasting

**[S29] Das, A., et al. (2024). “A decoder-only foundation model for time-series forecasting.” International Conference on Machine Learning (ICML 2024).**  
URL: https://arxiv.org/abs/2310.10688  
Code: https://github.com/google-research/timesfm

### 공개 데이터·코드 라이선스

**[S25] U.S. Department of Transportation, Bureau of Transportation Statistics (2026). Freight Analysis Framework 6 (FAF6).** 2022 base-year regional OD, 42 commodity types, modes, tonnage/value; CSV/MS Access download.  
URL: https://www.bts.gov/faf  
Dataset DOI: https://doi.org/10.21949/fhgm-g335

**[S26] Eurostat. European Road Freight Transport Survey microdata and road freight statistics.** Microdata는 scientific-use files; aggregate data reuse policy는 출처 표시와 예외조건 확인.  
URL: https://ec.europa.eu/eurostat/web/microdata/collections-research/european-road-freight-transport-survey  
URL: https://ec.europa.eu/eurostat/web/transport/information-data/road-transport  
URL: https://ec.europa.eu/eurostat/about/policies/copyright

**[S30] van der Haar et al. integrated forecasting/inventory-control implementation.**  
URL: https://github.com/JFvdH/SL-for-Int-FC-and-IC  
저장소 MIT license; README는 실제 retailer data가 기밀로 공개되지 않는다고 설명.

**[S31] Pyomo.**  
URL: https://github.com/Pyomo/pyomo  
License: BSD-3-Clause.

**[S32] HiGHS.**  
URL: https://github.com/ERGO-Code/HiGHS  
License: MIT.

**[S33] StableForecasting implementation.**  
URL: https://github.com/rakshitha123/StableForecasting  
저장소 공개 여부는 확인했으나 root license는 **not found**.

**[S34] Industrializing DRL for OSPIM implementation.**  
URL: https://github.com/JFvdH/Industrializing-DRL-for-OSPIM  
저장소 공개 여부는 확인했으나 root license는 **not found**.

---

## 10. 최종 판단

이웃 분야의 최근 연구는 firm/forecast horizon을 고정된 날짜 숫자로 정하기보다, **firming rule, demand signal, booking cutoff, carrier capacity availability, re-optimization cadence를 별도 제어변수로 분리**하는 쪽을 지지한다.

TAKT의 다음 구현 단계는 새로운 forecasting model을 먼저 붙이는 것이 아니다.

1. firm/forecast 상태와 schedule revision을 시간순으로 계측한다.
2. shipment quantity를 물리적 capacity vector로 변환한다.
3. carrier의 base capacity와 ad-hoc capacity를 분리하고, 공급 불확실성을 기록한다.
4. firm demand + forecast scenarios + spot recourse의 2단계 rolling baseline을 만든다.
5. quantile/news-vendor와 현재 dispatch 정책을 baseline으로 비교한다.
6. paired seeds와 held-out board에서 total ledger cost, OTIF, legal compliance로 판정한다.

이 실험에서 비용·서비스 개선이 재현되지 않으면 복잡한 ADP/DRL로 넘어가지 않는다. 반대로 2단계 rolling baseline이 안정적으로 이기면, 그때 forecast stability, decision-focused learning, ADP를 추가해 계산량과 예측 갱신 비용을 줄이는 것이 합리적이다.
