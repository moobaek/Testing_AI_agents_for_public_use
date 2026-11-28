---
id: Q129-webgpt
question_id: Q129
domain: logistics
source: webgpt
title: 야드 · 도크 순서 시스템 — 슬롯 준수와 라인 커버 중 무엇이 먼저인가
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q129 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 자동차 공장 야드·도크 하역 순서 최적화: 예약, 도착, 자재 커버리지와 생산 손실

- 조사일: 2026-11-28
- 대상: TAKT의 자동차 인바운드 물류 이산사건 시뮬레이션
- 방법: 일반 웹 검색으로 공급업체 공식 문서, 논문 출판사 및 저자 기관 저장소, 공개 벤치마크와 소프트웨어 문서를 확인했다. 영어와 독일어 검색어(automotive inbound truck scheduling, dock reassignment, material-critical deliveries, Reichweite, Entladereihenfolge 등)를 사용했다. 딥리서치 미사용.
- 근거 구분: [확립]은 정의·수학적 결과·공식 문서에 실제 명시된 기능, [사례]는 특정 업체/시설의 자체 보고, [연구]는 논문 내 모형/계산실험, [제안]은 이번 보고서에서 TAKT에 맞게 구성한 미검증 규칙이다. 업체 기능의 문서화와 성과의 독립적 입증은 별개다.
- not found: 조사한 공개 자료에서 확인하지 못했다는 뜻이며, 존재하지 않는다는 뜻은 아니다.

## 1. 핵심 결론

INFORM SYNCROSUPPLY는 예약 슬롯 순서나 선착순 하나만 따르는 시스템이 아니다. 예약 슬롯, 실제 도착, 램프 점유, 작업 인력, 화물별 우선순위를 실시간으로 조합한다. 공식 브로슈어는 조기·지연·미예약 도착, 다른 하역장용 자재, 생산 병목에 긴급히 필요한 자재를 예외 상황으로 열거한다. Daimler Truck Wörth 사례에서는 배송 지연, 자재 긴급성, 대기료를 실제 우선순위 고려 항목으로 명시한다. [확립: 공개 제품 기능] https://www.inform-software.com/en/news/syncrosupply/SYNCROSUPPLY-at-automotive-manufacturer-in-North-America ; https://www.inform-software.com/en/success-stories/daimler-truck-yard-management ; https://www.inform-software.com/_Resources/Persistent/7/3/4/b/734b2a89f75262e5b22497b88f8ce6f7abf3d7b1/INFORM_Brochure_SYNCROSUPPLY_EN.pdf

| 입력 | 판정 | TAKT 적용 |
|---|---|---|
| 예약 슬롯 | 명시적 입력 | 예약 순서/준수 여부를 보존하되 무조건적 선후관계로 취급하지 않음 |
| 실제 도착·ETA | 명시적 입력 | 도착한 트럭만 즉시 하역 후보; ETA는 예측에만 사용 |
| 적재 자재 긴급도 | 명시적 입력 | 품목·목적지·수량·소진 예측으로 산출하는 후보 |
| 실시간 정량 라인 커버리지 | SAP의 독립적인 재고 커버리지 개념은 확인; INFORM 내부 계산식 not found | 별도 검증할 TAKT 규칙 |
| 도크·인력·장비 가용성 | 명시적 입력 | 우선순위 계산 이전의 물리적 가능 조건 |
| 가중치·최적화 목적함수 | SYNCROSUPPLY 내부 수식 not found | 실제 비용과 비교해 사전 등록 |
| 전체 물류망 정지·작지 지각 개선량 | 업체 사례에 독립적으로 분해된 값 not found | 짝지은 실험으로 측정 |

표의 출처: 위 INFORM 공식 문서 3개 및 SAP Stock Days' Supply and Receipt Days' Supply, https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/fe39e10a9a864a8f8dc9537704f0fa13/2f53ba53422bb54ce10000000a174cb4.html?locale=en-US

**결론적 권고 [제안]**: 기존 도크 수·하역시간·트럭 배차·빈 복귀/머무름 정책을 바꾸지 않은 채, 도크가 빌 때의 선택만 바꾸는 실험을 먼저 한다. 기본 규칙은 선착순, 슬롯 우선순, 커버리지 여유시간 순으로 분리한다. 그다음 필요하면 BOM 결합 및 상류-조립 공장 간 전파를 반영하는 한계 정지비용/지각비용 기준으로 확장한다. 슬롯이 없는 판에 예약을 만들어 성과를 섞지 않는다.

## 2. (a) 의사결정의 경계 및 시점에 이용 가능한 정보

### 2.1 현장의 운영 절차와 의사결정

[확립: 문헌] Boysen, Emde, Hoeck, Kauderer (2015), Part logistics in the automotive industry: Decision problems, literature review and research agenda, European Journal of Operational Research 242, 107–120, 공장 입고의 게이트 등록→필요시 대기장→도크 배정과 트레일러 분리/야드 보관/이동 방식을 기술한다. https://www.sciencedirect.com/science/article/pii/S0377221714008042

[연구] Martin Wirth, Simon Emde (2018), Scheduling trucks on factory premises, Computers & Industrial Engineering 126, 175–186. 한 트럭이 복수의 지정 도크를 방문할 수 있고, 각각 도착 및 기한을 가진다. 공장 내 트럭 처리 순서가 연구 대상이며 목적은 총 가중 지각 최소화이다. https://doi.org/10.1016/j.cie.2018.09.023 ; 저자 데이터 https://zenodo.org/records/5196634

[확립: 제품] 북미 사례(2025-09-04)는 예약과 실제 도착을 통합하고 상황 변화에 따라 트레일러 이동 순서를 재계산한다. 사우스캐롤라이나에서는 외부 트럭의 도착과 실제 하역을 분리하고 내부 야드 운전자에게 이동 작업을 배정하는 구조가 강조된다. 고객 실명 및 해당 시설의 전후 KPI 수치는 not found. Spartanburg가 TAKT의 판이라고 하여 이 익명 고객이 BMW라고 단정하지 않는다. https://www.inform-software.com/en/news/syncrosupply/SYNCROSUPPLY-at-automotive-manufacturer-in-North-America

[제안] TAKT에서는 다음 시간을 별도로 기록한다. 모든 시간 단위는 tick이며 1 tick = 30초이다.

| 기호 | 정의 | 기록/이용 시점 |
|---|---|---|
| \(g_i\) | 트럭 i의 게이트 또는 공장 대기장 도착 | 도착 이벤트 |
| \(a_i\) | 등록·안전조건이 완료된 하역 가능 시각 | 그 시각부터 후보 |
| \([l_i,u_i]\) | 예약된 도착 슬롯, 없으면 null | 예약이 주어진 경우에만 |
| \(\hat a_i(t)\) | t 시점에서 알고 있는 도착 ETA | 미래 예측 |
| \(b_{id}\) | 트럭 i의 도크 d에서 실제 하역 시작 | 실행 후 기록 |
| \(p_{id}\) | 점유 시간(준비·실제 하역·도크 해제까지) | 결정 시에는 예측값 |
| \(c_i\) | 해당 하역 작업 완료 시각 | 실행 후 기록 |
| \(r_{ik}\) | 적재품 k가 사용 가능한 재고로 전환되는 시각 | 결정 시 예측, 실행 후 기록 |
| \(e_i\) | 야드 출구 시각 | 실제 출차 후 기록 |
| \(q_{ipk}\) | 트럭 i가 공장 p에 인도할 품목 k의 수량 | ASN 또는 확인된 적재 명세 |
| \(I_{pk}(t)\) | 공장 p의 실제 사용 가능 재고 | 의사결정 시 스냅샷 |
| \(D_{pk}(t,h)\) | t부터 t+h까지 알려진 계획 누적 필요량 | BOM·작지·생산계획 |
| \(R_{pk}(t,h)\) | 같은 구간의 알려진 확정/예측 입고량 | 확실성 구분 |
| \(E_{id}(t)\) | 도크 적합성·안전·인력·공간·차량 조건 충족 여부(0/1) | 결정 시점 |

ASN에 해당하는 데이터가 없어 엔진 내부의 미래 적재 상태를 훔쳐보는 방식은 금지한다. 다만 이미 도착한 트럭의 manifest가 엔진 상태에 존재하고 운영자도 확인 가능하다고 정의했다면 사용할 수 있다. 실제 미래 고장, 미래 소비 실적, 미래 랜덤 도착시간은 결정 시점에 이용하지 않는다. 예측용 시나리오 난수는 현실 실행의 숨은 미래 난수와 분리한다.

### 2.2 의사결정의 형태

[제안] 이벤트는 (1) 도크 해제, (2) 신규 트럭 도착·등록, (3) 확정 입고 및 긴급도 변경, (4) 자원 가용성 변경이다. 단, 이미 진행 중인 하역은 중단하지 않고 다음 작업만 재배정한다. 시각 t에 즉시 시작 가능한 후보 집합은 다음과 같다.

$$
\mathcal A(t)=\{(i,d):a_i\le t,\ i\text{는 대기 중},\ d\text{는 비어 있음},\ E_{id}(t)=1\}.
$$

도크까지 이동하는 시간이 있으면 실제 점유 예약 및 출발 시간은 기존 엔진의 규칙을 따르며 중복 예약을 금지한다. 같은 틱에 복수 도크가 비면 하나의 스냅샷에서 중복 트럭 배정을 막고 순차 갱신 또는 매칭을 수행한다. 후보가 0이면 대기; 1이면 선택 정책의 차이가 없다. 후보 2 이상인 기회 수 및 비율을 먼저 계측한다. 도크 예약 변경과 긴급도 선택이 결합된 실시간 방식의 근거: INFORM 공식 브로슈어 https://www.inform-software.com/_Resources/Persistent/7/3/4/b/734b2a89f75262e5b22497b88f8ce6f7abf3d7b1/INFORM_Brochure_SYNCROSUPPLY_EN.pdf

### 2.3 시간 슬롯 준수는 게이트와 도크를 분리

[제안: 정확한 계측 정의] 예약 방문 집합 \(\mathcal B\)를 고정하고, 예약 시 허용된 도착 구간을 그대로 사용한다(허용 오차는 계약값; 범용 수치는 not found). 관측된 도착에 대해 다음을 계산한다.

$$
A_i=1\{l_i\le g_i\le u_i\},\quad
L_i=(g_i-u_i)_+,\quad E_i=(l_i-g_i)_+.
$$

여기서 \(x_+=\max(x,0)\). 게이트 정시율은 관측된 예약 도착 중 \(A_i=1\)인 수/관측된 예약 도착 수이며, 별도로 예약 전체에 대한 미도착·종료 시점 미관측을 보고한다. 슬롯이 도착 약속이 아니라 하역 시작 약속이면 \(g_i\) 대신 \(b_{id}\)를 쓰고 두 KPI의 이름을 분리한다. 조기 도착을 정시로 합치는 고객 규정이 있으면 그 정의를 추가 지표로 보고한다. 출처: SAP의 예약 및 도크 부하 계획 기능 https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9832125c23154a179bfa1784cdc9577a/b01229f30240482f9a1acd4ac553bb8a.html ; INFORM 제품 브로슈어(도착-슬롯 대조) 위 URL. 수식은 본 보고서의 계측 계약이며 해당 소프트웨어 내부 공식으로 주장하지 않는다.

## 3. (b) 표준 방법, 수식, 변수 및 적용 한계

### 3.1 FCFS/FIFO, 예약 우선, EDD, 가중 지각

[확립: 연구 문제] Falsafi et al. (2022), European Journal of Industrial Engineering 16(3), 268–293, FCA 논문은 FCFS에 대비되는 통합 재배정 문제를 명시한다. https://doi.org/10.1504/EJIE.2022.121895 ; https://iris.cnr.it/retrieve/44d937fa-6615-4c8e-9048-5b5f8c9e9e5c/EJIE%20Postprint.pdf (결론 및 §4)

[제안: 동일 후보 집합에서 실행할 규칙]

| 정책 | 선택 키(오름차순) | 유의점 |
|---|---|---|
| FCFS | \((a_i,g_i,id_i)\) | 등록 후 대기 선착순; 현재 엔진이 다른 방식이면 기준판은 현재 엔진 자체 |
| 예약 순 | \((l_i,u_i,a_i,id_i)\) | 이미 도착한 예약 차량에 한해 비교; 미예약·조기도착 처리 규정 별도 고정 |
| EDD | \((d_i,a_i,id_i)\) | \(d_i\)는 작업 완료 기한이지 도착 슬롯 끝이 아님 |
| 최소 여유시간 | \((d_i-t-\hat p_{id},a_i,id_i)\) | 시간변수 차이의 단위는 tick |
| 짧은 하역 우선(SPT) | \((\hat p_{id},a_i,id_i)\) | 단순 효율 대조군; 긴급 자재와 장시간 작업을 굶길 수 있음 |

[연구] Wirth & Emde (2018)의 목적은 트럭의 총 가중 지각이다. 재구성한 표준 목적함수는 다음과 같다(논문 원문 전체 수식의 전재가 아님).

$$
\min \sum_i w_i T_i,\qquad T_i=(C_i-d_i)_+ .
$$

\(C_i\): 트럭의 정해진 작업 완료 시각, \(d_i\): 트럭 처리 기한, \(w_i\): 비용/tick, \(T_i\): tick. 실제 TAKT의 작지 기한과 트럭 자체 처리 기한은 서로 다른 변수다. 하역 순서의 모든 조건에서 EDD나 FCFS가 최적이라는 주장은 하지 않는다. Wirth & Emde는 도크 방문이 복수이고 시간창·이동·배정이 중요하다고 보고한다. https://doi.org/10.1016/j.cie.2018.09.023 ; https://zenodo.org/records/5196634

### 3.2 자재 커버리지(재고로 버틸 수 있는 시간)

[확립: 공식 개념] SAP Material Requirements Planning의 stock days' supply는 현재 재고만으로 미래 수요를 충족할 수 있는 기간, receipt days' supply는 예상 입고까지 고려한 기간이다. 확정 입고만 포함하는 유형과 가능한 모든 입고를 포함하는 유형을 구분할 수 있다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/fe39e10a9a864a8f8dc9537704f0fa13/2f53ba53422bb54ce10000000a174cb4.html?locale=en-US ; https://help.sap.com/docs/PRODUCT_ID/0bad972d62de4005822fdcbce98f8748/97484d507008937de10000000a44176d.html

[제안: TAKT의 이산 수요 버전] 양의 일정 소비율 \(v_{pk}\) [개/tick]인 경우에 한해 \(I_{pk}/v_{pk}\) [tick]을 간편 커버리지로 사용할 수 있다. 배치·교대·작지 release가 있는 TAKT에서는 다음 누적형을 기본으로 한다.

$$
\tau_{pk}^{stock}(t)=\inf\{h\ge0:D_{pk}(t,h)>I_{pk}(t)\}.
$$

$$
\tau_{pk}^{rec,-i}(t)=\inf\{h\ge0:D_{pk}(t,h)>I_{pk}(t)+R_{pk}^{-i}(t,h)\}.
$$

\(D\): 현재 미충족분과 이후 알려진 계획상의 배치 자재 요구량[개]; \(R^{-i}\): 평가 중인 트럭 i를 제외한 입고[개]. 이미 현재 재고로 반영된 양은 중복 합산 금지. 확정 입고 버전과 확률적 ETA를 반영한 버전을 분리한다. 계산 범위 H 내 부족이 없다면 우측 검열(>H)로 기록하고 무한 커버리지 또는 확정 안전으로 오인하지 않는다. t 시점의 처리 순서에 따라 같은 틱의 입고와 소비 선후관계를 엔진과 일치시킨다.

현재 물량의 예측 사용 가능 시간 \(\hat r_{ipk}=t+\ell_{id}+\hat p_{id}+\hat m_{ipk}\), \(\ell\): 도크 이동, \(p\): 작업 시간, \(m\): 입고 검사/운반/사용 가능까지 추가 소요 시간. 공장 재고로 즉시 합산하는 TAKT라면 \(m=0\)으로 놓되 실제 모델 경계를 명시한다.

$$
s_{id}(t)=\min_{p,k:q_{ipk}>0}\{t+\tau_{pk}^{rec,-i}(t)-\hat r_{ipk}(t)\}.
$$

여유시간 \(s\)가 작을수록 긴급하며, 음수이면 즉시 처리해도 해당 부족 시점을 넘길 것으로 예측한다. 동률은 FCFS. 적재 수량이 0이거나 수요가 없는 품목은 제외한다. 단순 커버리지의 한계: 극소량만 싣거나 함께 필요한 다른 부품이 부족한 경우 이 트럭을 먼저 내려도 배치를 시작할 수 없다. 따라서 이 규칙은 진단용 비교 팔이지 최종 가치 함수가 아니다. SAP 정의에서 착안했지만 INFORM의 실제 내부 수식/실시간 커버리지 사용 방식 및 임계치에 대한 공개 증거는 not found.

### 3.3 배치 완결성·공급망 한계 가치

[연구] Emde & Gendreau (2017), Scheduling in-house transport vehicles to feed parts to automotive assembly lines, European Journal of Operational Research 260(1), 255–267, 라인 결품 방지와 재고 최소화를 목표로 공장 내부 견인차 공급 스케줄을 다룬다. 도크 큐 자체의 현장 실험은 아니다. https://doi.org/10.1016/j.ejor.2016.12.012

[제안] TAKT는 배치 하나를 시작하려면 모든 BOM 구성품이 필요하다. 배치 j의 요구 \(B_{jpk}\) [개], 사용 가능 재고 \(I_{pk}\)에 대해 (라인 자유·작지 release·수요 충족을 별도 검사):

$$
F_j(I)=\prod_{k:B_{jpk}>0}1\{I_{pk}\ge B_{jpk}\}.
$$

도착 자재에 대해 다음 배치를 시작할 수 있게 만드는지 \(F_j(I+q_i)-F_j(I)\)를 계측한다. 복수 트럭을 합쳐야 완결되는 경우, 각 트럭 단독의 이 차이는 모두 0일 수 있다. 복수 배치 또는 복수 품목의 재고를 독립적으로 반복 사용한 것처럼 계산해서는 안 된다. 상류 공장의 생산품이 조립 공장에 도착하는 효과는 생산·운송 선행조건을 통과한 시점 이후에만 인정한다.

비교 가능한 두 실행: \(A_i\)=지금 트럭 i를 하역하고 이후 고정된 정책을 사용, \(A_0\)=동일 시점에 대안 트럭을 먼저 하역하고 이후 동일 정책(단순히 무기한 hold하지 않음). 같은 상태·예측 시나리오 \(\omega\)에서 짧은 H틱을 재생한다.

$$
V_i(t,H)=\mathbb E_{\omega|\mathcal F_t}
[J_{t:t+H}(A_0,\omega)-J_{t:t+H}(A_i,\omega)] .
$$

\(J\)는 정지·누적 지각·트럭 실비·재고 등 동일 경계의 비용. \(V_i\) [비용 단위]가 가장 큰 가능 후보를 선택한다. 다중 도크에서는 배정 조합의 가치가 개별 합과 같지 않을 수 있다. 필요하면 두 후보의 순서를 교환한 2단계 비교를 먼저 구현한다. 도크 점유시간당 가치 \(V_i/\hat p_{id}\)는 별도 팔로만 검증하며 최적이라고 가정하지 않는다. H는 예측 지평으로 60, 240, 720틱(30분, 2시간, 6시간)을 사전 선언한 탐색 예시로 사용한다. 문헌의 실측 최적값이 아니다. H의 경계에서 열린 작지의 발생 지각 및 미완료량을 포함한다. 예측 H 내에 상류의 결과가 조립에 도달하지 않는 경우 값이 0으로 잘릴 수 있으므로 경계 민감도를 측정한다.

근거 연결: FCA의 조립 투입 기한과 도크·MHE 통합 https://doi.org/10.1504/EJIE.2022.121895 ; Emde & Gendreau 위 DOI; TAKT의 BOM·장부 정의는 사용자 제공 프로젝트 브리프(공개 URL 없음; 내부 자료). 위 \(F,V\)는 TAKT에 맞춘 제안이며 어느 논문의 공식이라고 주장하지 않는다.

### 3.4 비용·제약 기반 도크 스케줄링

[연구] Falsafi, Masera, Mascolo & Fornasiero (2022), A decision-support model for dock and transport management after inbound logistics disruptions in the automotive sector, European Journal of Industrial Engineering 16(3), 268–293, FCA 산업 사례. 예비 도크 사용, MHE를 통한 시간 버퍼 활용, 야드 대기, 대체 운송수단을 비용으로 결합한다. 조립에 필요한 컨테이너별 기한을 지키는 것이 목표다. 동일 트럭 내 컨테이너의 조립 기한이 달라 서로 다른 버퍼 전략을 선택할 수 있다. https://www.inderscience.com/info/inarticle.php?artid=121895 ; 저자 postprint §3–6 https://iris.cnr.it/retrieve/44d937fa-6615-4c8e-9048-5b5f8c9e9e5c/EJIE%20Postprint.pdf

[제안: 축약 MILP/CP-SAT] 현재 시점부터 H 내의 단일 하역 작업들을 우선 모델링한다. \(x_{id}\in\{0,1\}\)는 도크 배정, \(S_i,C_i\)는 시작과 완료[tick], \(p_{id}\)는 도크 점유[tick], \(a_i\)는 release 시각, \(E_{id}\)는 호환성, \(w_i\)는 대기 비용률이다. 모든 포함 작업을 처리하도록 설정한 유한 최적화에서는

$$
\sum_d x_{id}=1,\quad x_{id}\le E_{id},\quad
S_i\ge\max(t,a_i),\quad C_i=S_i+\sum_d p_{id}x_{id}.
$$

같은 도크에 배정된 서로 다른 i,j는

$$
C_i\le S_j\quad\lor\quad C_j\le S_i.
$$

가동 중 작업과 도크 휴무/휴게 시간은 고정 점유 구간으로 삽입. 공유 인력·지게차는 동시 요구 합이 가용량 이하인 cumulative 제약. 안전, 재고 공간, 운전/휴식 법규는 하드 제약. 조기 도착의 승인 제약은 계약이 있다면 별도. 복수 도크 방문에는 작업 인덱스 (i,o) 및 방문 순서/도크 간 이동시간을 추가한다. 지평 내 모든 작업을 시작할 수 없는 실시간 문제라면 미배정 선택 변수와 명시적 이월 비용/기한을 추가한다. 지평 초과를 0비용으로 취급하지 않는다.

예시 목적:

$$
\min \left[
\sum_i w_i(S_i-a_i)
+\sum_i v_i(C_i-d_i)_+
+\sum_{p,t'}c_p^{idle}z_{pt'}
+\sum_{j,t'}c_j^{late}q_j u_{jt'}
\right].
$$

\(z\): 수요가 있고 라인 자유이나 BOM 부족인 틱 지시자, \(u\): 기한 경과 미완료 작지 틱 지시자, \(v_i\): 트럭 처리 기한 계약 비용률, \(c_p^{idle}\): 정지비용/tick, \(c_j^{late}\): 비용/(개·tick), \(q_j\): 작지 주문량. 실제 장부에서 별도 계약 지각료가 없다면 \(v_i=0\)이다. 임의의 슬롯 위반 벌점을 비용으로 새로 만들어 기존 총비용에 더하지 않는다. 배치 BOM의 재고 수지·생산 시간·출고 선행관계를 제약으로 표현하지 못하면 \(z,u\)는 별도 시뮬레이션에서 평가하고 도크 MILP의 대리 목적만 사용한다. 이는 제안 모형이지 FCA 모형의 복제가 아니다. 구현 참조 Google OR-Tools Job Shop(구간·NoOverlap·선행관계) https://developers.google.com/optimization/scheduling/job_shop

### 3.5 통합 최적화·트레일러 야드와 불확실성

- Bajpai, Rajendran, Agarwal, Paul & Balakrishnan (2025), Integrated inbound and inplant logistics scheduling of containers via heterogeneous material-handling resources, International Journal of Production Economics, https://doi.org/10.1016/j.ijpe.2025.109651 : 도크 배정, 트럭 순서, 운반장비, 컨테이너의 공장 내 이동을 동시에 계획. 순차 계획의 한계를 비교하며 대규모 해법의 최적성 격차 3% 이내를 보고한다. 이 수치는 라인 정지 감소율이 아니다.
- Tadumadze, Boysen & Emde (2020), Robust spotter scheduling in trailer yards, OR Spectrum 42, 995–1021, https://doi.org/10.1007/s00291-020-00599-5 : 트레일러 이동을 내부 야드 차량에 배정하는 별도 문제, 작업 사이 버퍼로 지연 전파에 대비한다. TAKT에서 드롭트레일러·스위처가 구현되어 있을 때 별도 적용; 현재 연결 트럭 하역 큐에 없는 자원을 추가했다고 가정하지 않는다.
- Serrano, Delorme & Dolgui (2017), Scheduling of truck arrivals, truck departures and shop-floor operation in a cross-dock platform, based on trucks loading plans, International Journal of Production Economics 194, 102–112, https://doi.org/10.1016/j.ijpe.2017.09.008 : 자동차 산업의 중간 크로스도크 실제 자료를 바탕으로 작업부하 불균형 관련 벌점 최소화. 완성차 공장의 라인 커버리지 우선하역과는 다르다.
- Yang, Wang, Hao, Che & Punnen (2026년 저장소 인용 기준), A Simheuristic for the Cross-Docking Scheduling Problem under Uncertain Truck Arrival Times, INFORMS Journal on Computing, https://doi.org/10.1287/ijoc.2025.1515 ; 저장소 https://github.com/INFORMSJoC/2025.1515 : 불확실 도착시간을 고려하는 유전·지역탐색 기반 시뮬레이션 최적화. 고정 순서 및 release time을 최적화하는 벤치마크로, 실시간 라인 결품 정책 그 자체는 아니다.

[제안] 처음에는 이벤트 기반 그리디 규칙을 구현하고, 혼잡 시 동시 도크 매칭으로 확장한다. 계산비용이 큰 짧은 재시뮬레이션은 별도 팔로 유지한다. 런타임 상한, 동일 틱에서 점수 재평가 순서, 타임아웃시 기준 정책 복귀를 기록한다. 실세계 최적화가 수초 내 갱신된다는 제품 주장만으로 TAKT의 계산시간 상한을 정당화하지 않는다.

## 4. (c) 보고된 수치, 근거 수준, 전이 가능성

### 4.1 자동차 인바운드/공장 야드

| 출처 및 수준 | 보고 값 | 조건과 해석 |
|---|---|---|
| INFORM 북미 도입 기사, 2025-09-04 [공급사 사례] | 유럽 OEM 사이트에서 일일 트럭 도착 20,000건 이상 관리; gate-to-gate·대기 감소 방향 | 여러 사이트 처리 규모이지 개선율 아님. SC 현장 전후 수치·관찰 기간·표본·고객 실명 not found. https://www.inform-software.com/en/news/syncrosupply/SYNCROSUPPLY-at-automotive-manufacturer-in-North-America |
| Daimler Truck Wörth [공급사 사례] | 2015년부터 도입, 6개 사이트 확산 | SAP 연계, QR 체크인, GPS/텔레매틱스, 지연·자재 긴급도·대기료 반영. 대기 분/트럭·라인 정지 감소율·가중치 not found. https://www.inform-software.com/en/success-stories/daimler-truck-yard-management |
| FCA, Falsafi et al., 2022 [산업 자료 기반 계산 연구] | 표준 도크 3 + 예비 1, 평균 표준 도크 포화 81%, 고정 트럭 55%, 평균 33 컨테이너/트럭, 범위 12–460, 준비 포함 트럭 하역 1시간, 운영 06–22시 | 두 작업일 예시. Table 5는 1대→7대 지연을 포함한 7개 예시; 지연 0.5–16시간. §6은 최대 10대 지연, 1주까지 계산 분석. 실제 도입 후 정지 절감율 아님. https://iris.cnr.it/retrieve/44d937fa-6615-4c8e-9048-5b5f8c9e9e5c/EJIE%20Postprint.pdf |
| Mahindra & Mahindra, The AnyLogic Conference 2025 [기업 발표] | 자재 가용성 약 +10%, 평균 대기 약 −30%, 도크 간 이용률 표준편차 약 −20% | 트럭 일정 재계획 및 부하 평준화 모델의 테스트 공장 결과. 정확한 KPI 분모, 개별 시드·실측 전후 원시 로그, 개선의 통계 유의성 및 하역 우선순위 단독 효과 not found. https://www.anylogic.com/upload/pdf/alc-2025/Mahindra%20and%20Mahindra%20-%20Optimization%20of%20Inbound%20Truck%20Turnaround%20Time%20at%20Mahindra%20and%20Mahindra%20Plants.pdf |
| MDロジス, 2026-08-17 [물류 운영사 자체 보고, 일본] | 대기시간 76% 감소(공식 기사 제목); 개선 전 평균 17분, 하역/적재 평균 18분, 1시간 초과 대기 주 6대, 30분당 평균 입장 6.1대, 접차 공간 5대 | 자동차 전동화·운전자 보조 부품 제조시설. 야드 공간 확충과 전체 차량 예약제의 동시 개선. 우선순위 변경 단독 성과가 아님. 공개 검색 결과에서 확인; 원문 직접 열기 실패로 상세 사후 분포/기간 not found. https://note.com/mdlogis_official/n/nbdf6eb2faa55 |
| Wirth & Emde, 2018 [연구] | 1분 미만 계산에서 작은 최적성 격차라는 초록의 정성적 설명; 독일 OEM 사례 규모 400 트럭/일(BMW Dingolfing), 다른 사례 500 트럭/일·70 도크 | 규모는 도크 큐 성과 수치 아님. 해당 논문의 정확한 개선율·최적성 격차 표는 원문 접근 제한으로 not found. https://doi.org/10.1016/j.cie.2018.09.023 ; https://www.sciencedirect.com/science/article/pii/S036083521830439X |

FCA의 7번째 실험은 여러 지연 화물과 기존 정시 화물의 도크 재배정을 동시에 포함한다. 일부 화물은 빠른 대체 운송으로 먼저 도착하더라도 더 높은 우선순위 작업 때문에 야드에서 기다린다. 따라서 ETA 단축 자체를 도착즉시 하역과 동일시할 수 없다. 출처: FCA 논문 Table 5–6 및 설명, 위 postprint URL.

### 4.2 인접 산업의 상용 시스템 보고

| 출처 | 보고 값 | 전이 조건 |
|---|---|---|
| MTU Aero Engines, INFORM 고객 사례 [공급사] | 평균 트럭 체류 처리시간 56→46분, 절대 10분, 상대 17.86% 감소(보고값으로부터 산술 계산) | 항공엔진 제조, 약 60회/일·램프 4개, 보안 등록 및 자원 평준화 포함, 2021년 도입. 자동차 JIT 라인 정지 효과로 변환 불가. https://www.inform-software.com/en/success-stories/mtu-yard-management |
| Coca-Cola HBC Austria, INFORM 고객 사례 [공급사] | throughput time −45%, 사이트 출하 트럭 최대 200대 | 음료 시설, 예약·차량 유도·계량·화물 준비·잔여 운전시간 등 통합. 입고 하역만 분리한 결과/라인 결품 결과 not found. https://www.inform-software.com/en/success-stories/coca-cola |

위 수치들을 묶어 자동차 도크 순서 최적화의 일반적인 기대 효과를 예컨대 18–76%라고 제시하지 않는다. 비교 대상 KPI(대기, 총 체류, 자재 가용, 도크 균형), 산업, 조치 패키지 및 측정 범위가 서로 다르기 때문이다. 현재 확인된 자료에서 **라인 커버리지 기반 하역 순서만 변경했을 때의 공통 효과 범위, 비용 개선률 및 95% 신뢰구간은 not found**.

### 4.3 적용 범위와 용량

[제안: 단위 검산] 60분 하역은 TAKT에서 120틱, 18분은 36틱, 17분 대기는 34틱이다. FCA의 81% 포화는 해당 시설의 상태이지 TAKT의 도크 목표값이 아니다. FCA에서 확인된 3+1 도크를 모든 공장에 복사하지 않는다. 큐 부하를 설명하기 위한 단순 지표는

$$
\rho_{p}=\frac{\lambda_p\,\mathbb E[P_p]}{m_p}
$$

여기서 \(\lambda\)는 동일 시간단위당 도착 횟수, \(P\)는 도크 점유 시간, \(m\)은 동시 사용 가능한 동일 도크 수이다. 균일 자원/단일 클래스의 제공 부하이며 이종 호환성, 휴게, 야드 이동, 배치 도착을 무시하므로 실제 이용률과 같지 않을 수 있다. 실측 도크 이용률은 \(\sum busy\ ticks/\sum available\ ticks\), 대기장 이용률도 용량 대비 점유틱으로 별도 계산한다. 도크가 충분히 비어 대부분 후보가 1대 이하이면 순서 정책의 효과는 구조적으로 작을 수 있다. 반대로 적합 도크, 공간 또는 장비가 영구 부족하면 순서만으로 용량을 해결할 수 없다. 현장별 도크 점유시간 분포·상관·ETA 오차·자재 수요에 대한 직접 공개 값(Leipzig/Regensburg, Mladá Boleslav, Mikawa, Asan, Spartanburg 각각)은 not found. TAKT에서는 기존 설정과 독립된 계측으로 검증하고 외부 사례 수치를 임의로 보정하지 않는다.

## 5. (d) 데이터·벤치마크·오픈소스와 접근 조건

| 자원 | 포함 데이터/활용 | 접근과 한계 |
|---|---|---|
| Simon Emde (2021), Instance data for Scheduling Trucks on Factory Premises | 54개 텍스트 파일(소/중/대 각 18), 트럭 수, 도크 수, 도크 방문 행렬, 처리시간, 도크 거리, release/due dates, 비용 가중치. Wirth & Emde 모형의 외부 테스트에 가장 직접적 | Zenodo 공개 다운로드 목록 https://zenodo.org/records/5196634 ; DOI https://doi.org/10.5281/zenodo.5196634 . 라이선스 항목의 실제 명칭은 검색 결과와 원문 접근 실패로 확인 못함(not found); 재배포·상업 사용은 권리 확인 전 보류. BOM, 실재고, 라인 정지 데이터는 없음. |
| Yang et al., INFORMS JoC 2025.1515 | C++ SimHGS, 72개 벤치마크(A/B/C 각 24), raw 결과, 분석 노트북. README의 재현: 방법·인스턴스당 독립 10회, 후보 재평가 1,000 시나리오, 최종 표본외 평가 20,000 시나리오 | MIT, 제3자 MIT 고지 유지. https://github.com/INFORMSJoC/2025.1515 ; https://doi.org/10.1287/ijoc.2025.1515.cd . 크로스도크이므로 조립의 동시 BOM 제약을 추가해야 함. |
| FCA 연구의 Tables 3–6 | 산업 입력 요약, 2일 스케줄, 7개 교란 및 재배정 예시. 소규모 리플레이·수식 확인 가능 | 저자 postprint 공개 열람 https://iris.cnr.it/retrieve/44d937fa-6615-4c8e-9048-5b5f8c9e9e5c/EJIE%20Postprint.pdf ; CNR 레코드 https://iris.cnr.it/handle/20.500.14243/396837 . 전체 현장 트랜잭션 및 코드 공개 다운로드와 데이터 재사용 라이선스 not found. |
| Google OR-Tools | Job shop 구간 변수, 기계/도크 배타·선행관계 예제, CP-SAT 구현 기반 | 공개 문서와 코드 https://developers.google.com/optimization/scheduling/job_shop ; https://github.com/google/or-tools . 일반 스케줄러, 자동차 실제 자료가 아님. 코드 사용 시 해당 버전의 LICENSE 확인. |
| INFORM 및 Mahindra | 제품 기능, KPI 정의 후보 및 산업 도입 사례 | 공식 공개 페이지/PDF는 읽을 수 있지만 제품 내부 목적함수, 도크별 원시 데이터, 제품 소스코드, 재배포 라이선스 not found. INFORM https://www.inform-software.com/en/success-stories/daimler-truck-yard-management ; Mahindra https://www.anylogic.com/upload/pdf/alc-2025/Mahindra%20and%20Mahindra%20-%20Optimization%20of%20Inbound%20Truck%20Turnaround%20Time%20at%20Mahindra%20and%20Mahindra%20Plants.pdf |

[제안] 외부 검증 순서: Wirth 데이터에서 도크 시간·호환성·거리·release/due·가중 지각을 파싱하고 모델 입력과 단위 매핑을 문서화한다. 예를 들어 small_1–12를 개발, small_13–18을 고정 테스트, medium/large를 확장성 평가로 선언한다. 문제에 실제 다중 도크 방문 순서 결정이 포함되어 있으므로 단일 도크 규칙만으로 논문 전체 목적함수를 재현했다고 하지 않는다. 수작업으로 열거 가능한 2–5대 소형 합성 문제로 최적성/제약 먼저 검증한다. 원문 표의 최적 해/코드를 얻지 못했으므로, 독립 소형 열거를 기준으로 삼고 원 논문의 수치 재현 여부는 미확인으로 남긴다. INFORMS JoC의 난수 시나리오 분리와 결과 저장 방식을 참고한다.

**공개 데이터 공백**: 같은 실제 공장의 truck arrival/slot/door/unload begin/end/manifest/라인 수요/재고/작지 기한/라인 정지를 모두 연결한 식별 가능한 원시자료는 not found. 따라서 현장 직접 효과 검증은 불가능하며, TAKT 합성 실험은 메커니즘에 대한 검증이지 실제 OEM의 효과 재현이 아니다.

## 6. (e) TAKT 재현 실험: 기준판·홀드아웃·반증 계약

### 6.1 현재 조건과 비용 장부

사용자 제공 문맥 및 00-PROJECT-BRIEF.md(2026-11-28, 내부 자료, 공개 URL 없음)에서 Leipzig 24,780틱, 1틱 30초, 약 8.6일이라고 명시. 이에 따라 기준 시계는 T=24,780이며 약 206.5시간(8.604일)이다. 기존 장부의 정지 비용·작지 종결시에만 부과되는 지각 비용·트럭 임금/연료/감가·재고 등 실비를 유지한다. 프로젝트 브리프의 과거 머무름 정책 실험에서 도크 대기가 약 1.7배가 되었지만 해당 수치는 잠정이며 이번 하역 정책 실험 결과가 아니다. 프로젝트 브리프는 재고가 공장-품목별 수량 하나라고 설명하므로 lot 식별이 있는 것처럼 가정하지 않는다.

[제안: 평가 편향 차단] 모든 팔에서 기존 장부와 함께 관측 종료까지 발생한 지각을 다음 식으로 계산한다. \(T\)는 종료 경계, \(d_j\)는 작지 due tick, \(C_j\)는 실제 종결 tick(미종결이면 \(+\infty\)), \(q_j\)는 주문량, \(c_j\)는 단위 지각률이다. 실행 시작 시점부터 발생한 비용만 계산할 때:

$$
L^{accr}(T)=\sum_j c_j q_j[\min(C_j,T)-\max(0,d_j)]_+.
$$

위 식은 실행 중 release되는 작지의 due가 release 이후이고, 시작 전 종결된 작지는 집합에서 제외한다는 전제다. 동일한 비용을 기존 종결 지각에 통째로 더하면 중복 계산되므로, 기존 지각 항을 대체한 별도 그림자 총비용 \(J^*=J^{old}-L^{closed}+L^{accr}\)를 기록한다. 실행 전 연체분이 기존 장부에 포함된다면 opening balance를 분리하여 동등 경계로 비교한다. 이산 이벤트의 종료 직전/직후 convention은 엔진 기준으로 고정한다. 종결하지 못한 작지의 T 이후 미래 지각은 포함되지 않으므로 잔여량·미종결·연체 backlog 및 추가 drain 민감도도 보고한다. 기존 장부를 직접 수정하는 것은 Q129 구현 범위 밖이다.

$$
J^{idle}=\sum_{p}\sum_{t=0}^{T-1}c_p^{idle}1\{\text{수요 있음, 라인 자유, BOM 부족}\}.
$$

기존 엔진이 다른 정지 정의를 쓰면 원 장부를 그대로 보고하고 재료 부족만 분리한 진단 지표를 추가한다. 유한 지평·독립 반복·짝 차이 분석의 통계 근거: Averill M. Law (2023), Design and Analysis of Simulation Experiments Using Three Simple Statistical Formulas, Proceedings of the Winter Simulation Conference, §§3,6, https://www.informs-sim.org/wsc23papers/124.pdf . 지각 산식은 사용자 정의 장부의 대수적 확장이며 Law 논문에서 인용한 것이 아니다.

### 6.2 A/A 계측 및 1차 결정 기회 검증

[제안] 기존 정책을 전혀 바꾸지 않는 A/A를 먼저 실행한다. 도크 수와 종류, 하역 시간, 대기장, 출발·머무름 규칙, 생산 수요 및 seed stream을 고정한다. 로그 필드:

    board, seed, tick, plantId, eventId, eventType, dockId,
    candidateTruckIds, candidateCount, chosenTruckId, reason,
    gateArrivalTick, readyTick, slotStart, slotEnd, ETA,
    cargoManifest, stockSnapshot, plannedDemandSnapshot, confirmedReceipts,
    eligibleDockIds, predictedUnloadTicks, predictedUsableTick,
    minCoverageTicks, slackTicks, deltaCost, policyVersion,
    unloadBeginTick, unloadEndTick, goodsAvailableTick, gateExitTick,
    queueLength, pendingAtHorizon, runtimeMs, timeoutFlag

트럭/도크/시간 매칭과 BOM에 관한 원본 이벤트를 그대로 보존하고 계측만 추가했을 때 기존 비용·OTIF·종료 상태가 재현되는지 체크한다. 후보 2대 이상이 한 번도 없거나, 현재 정책과 후보 규칙 선택이 늘 같으면 해당 판에서는 우선순위 시험을 중단하고 적용 기회 부족으로 분류한다. 두 팔이 같은 seed를 사용하더라도 정책에 따라 난수 호출 횟수가 달라질 수 있으므로 수요/외생 도착/장애/공통 서비스 등의 난수를 안정적 식별자별로 매핑하거나 분리한 스트림을 사용하고 공통 입력 해시를 검사한다. 처리 정책이 내생적으로 바꾸는 도착·배송을 강제로 같게 고정하지 않는다(큐 격리 리플레이와 전체 네트워크 실험을 분리).

### 6.3 소형 반증 케이스(모두 합성; 실측값 아님)

| 케이스 | 결정 입력 | 기대 결과/실패 기준 |
|---|---|---|
| C1: 긴급도 역전 | 도크 1, A 도착 tick 0, B 도착 tick 2, 도크 free tick 2. 두 하역 4틱, B 자재 재고 소진 tick 7, A 소진 tick 30, 다른 BOM 충분 | FCFS는 A:2–6, B:6–10, B 부족 7–10의 3틱; 긴급도는 B:2–6, A:6–10, B 부족 0틱. 실제 이벤트 선후를 가정(입고 완료부터 사용). B 우선인데도 구현상 부족이 같으면 점검. |
| C2: 커버리지 오판 | A에 재고 0인 품목 X, X와 동시에 필요한 Y는 20틱 뒤 도착; B의 Z는 지금 받으면 즉시 다른 작지 배치 실행 가능 | 단순 최소 커버리지 A를 고를 수 있으나 배치·비용 한계값 정책은 B의 실현 이득을 평가해야 함. |
| C3: 배치 보완성 | 동일 배치에 X,Y 모두 필요; 대기 트럭이 X와 Y를 각각 한 종류만 운반 | 단독 완결 점수 0이라도 두 순서 조합의 이득을 검출. 도크·트럭 중복 배정 금지. |
| C4: 도크 비호환 | 긴급 트럭은 현재 빈 도크의 장비와 호환되지 않음 | 우선순위와 관계없이 배정 불가. 다른 가능 작업 처리 또는 기존 안전 대기. |
| C5: 미종결 지각 | 같은 작지 due 10, T=20, q=1, c=1. 한 팔 C=18, 다른 팔 미종결 | 기존 지각 8 대 0; 발생 지각 8 대 10. 보고 방향이 종료 장부에 의해 뒤집힐 수 있음을 검출. |
| C6: 슬롯 미준수 | 정시 일반 트럭과 늦었으나 결품 예방 가능 트럭 | 슬롯 고정 계약이 없는 경우 자재 팔이 늦은 트럭을 선택할 수 있어야 함. 슬롯 준수·대기·작지 KPI를 별도 기록. |
| C7: 상태 제약 | 재고 미반영, 입고예정 중복, 공유 지게차, 휴게 중 도크 또는 용량 부족 | 미래정보 누출, 이중 재고 반영, 물리 제약 위반은 무조건 실패. |

C1 계산은 정해진 batch 수요가 tick 7부터 계속 있고, 라인 가용·대체입고 없음·하역 후 즉시 사용이라는 테스트 전제에 의존한다. 실제 TAKT의 세부 비용 처리 순서에 맞춰 이벤트 정의를 맞춘다.

### 6.4 실험 팔

| 팔 | 하역 정책 | 비교 목적 |
|---|---|---|
| B0 | 현재 스위치 ON인 기준판 그대로 | 프로젝트의 기존 정책 대비 효과 |
| B1 | 가능한 후보 FCFS | 선착순 효과 기준 |
| B2 | 슬롯 예약순 + FCFS 동률 | 예약 자료가 실제 존재하는 판에서만; 슬롯 없다면 not applicable |
| B3 | 최소 커버리지 여유시간 s + FCFS 동률 | 적재 자재 긴급도 증분 |
| B4 | 배치 완결성 및 한계 비용 V + FCFS 동률 | 전체 네트워크 비용 효과 |
| B5(별도) | 도크·자원 동시 매칭/rolling horizon | 자원 배정까지 결합하는 효과; B3/B4와 섞지 않음 |

[제안] 첫 실행은 B0–B3. B4/B5는 B3의 실패 사례와 계산예산을 분석한 후 사전 고정된 별도 비교로 평가한다. 예약 자료가 없으면 B2 생략하고, 예약 생성 자체는 별도 연구 질문으로 둔다. 장기 대기 방지 규칙은 승인된 SLA가 있으면 기존 값으로 제약하고 없다면 보편 기준 not found로 남겨 최대/상위 분위 대기를 비교한다. 현장 계약의 강제 기한이나 운전 법규는 완화하지 않는다.

### 6.5 개발판과 홀드아웃

[제안: 재현 가능한 사전 등록 예시] Leipzig를 개발판, Mladá Boleslav를 지리적으로 별도인 홀드아웃 1차 판으로 지정한다. Mikawa, Asan, Spartanburg 및 Regensburg가 별도 판으로 구현되어 있다면 추가 전이 평가로 사용한다. 홀드아웃 판의 결과를 보기 전 파라미터·tie-break·코드 커밋·판정 계약을 봉인한다. 실제 레포의 판 ID/시드 가용성은 이번 조사에서 실행 확인하지 않았으므로 프로젝트 운영자가 맵핑해야 한다. 예시 seed ID: 개발 129001–129015, 홀드아웃 129101–129130; 기존 기준판이 이미 정의한 seed가 있으면 중복하지 않는 봉인 목록을 우선한다. 15/30은 제안한 시작 표본 수로 통계적 충분성이 검증된 값이 아니다. 개발판 짝 차이의 표준편차 \(s_D\) 및 목표 CI 반폭 \(\epsilon\)으로 다음 홀드아웃 전 고정 표본수를 계획할 수 있다.

$$
n\ \gtrsim\ (z_{0.975}s_D/\epsilon)^2.
$$

정규근사 계획식이며 작은 표본에서는 t 분위수 반복 계산, 여러 가설에는 다중 비교 보정. 홀드아웃 결과를 본 뒤 유리해질 때까지 반복해서 n을 늘리지 않는다. 근거: Law (2023) WSC https://www.informs-sim.org/wsc23papers/124.pdf . 합성 스트레스 케이스는 현재 도크 용량 그대로 부하를 높인 입력, ETA 오류, 부분 적재, 단일 공장과 상류 의존성 강화, 잘못된 긴급도 신호를 포함한다. 기존 수요 분포/확정 입고 상태를 바꿀 때는 동일 스트레스 내에서 팔을 짝지으며 서로 다른 스트레스의 결과를 하나로 합치지 않는다.

### 6.6 결과 지표 및 분모

| KPI | 정확한 TAKT 정의 |
|---|---|
| 도크 대기 | \(W_i=b_i-a_i\) tick; 하역 시작한 방문의 평균/중앙값/p90/p95/max. 종료 시 미시작의 \(T-a_i\) 하한과 수 별도. |
| 전체 gate-to-gate | \(G_i=e_i-g_i\) tick; 완료 방문과 미완료 방문 분리 |
| 도크 이용률 | busy dock-ticks / available dock-ticks; 도크별 이용률과 표준편차 |
| 처리량 | 완료 하역 방문 수 및 실제 사용 가능 전환 수량, 시뮬레이션 일수로 나눈 비율 |
| 재고 부족 | 공장·품목별 예정 수요 미충족 tick 및 배치 기준 정지 tick; 품목별 합은 복수 부족의 중복 가능 |
| OTIF | \(100\sum_{j:d_j\in[0,T]}1\{C_j\le d_j\}/|\{j:d_j\in[0,T]\}|\) [%], due cohort 고정, 미종결은 실패. denominator 0이면 NA. 수량 가중률은 별도 지표이며 기존 OTIF를 대체하지 않음. |
| 지각 | 기존 종결 비용 및 종료까지 발생 비용 \(L^{accr}\) 모두 |
| 총비용 | \(J^{old}\), 그림자 \(J^*\), 정지·지각·임금·연료·감가·재고 등 각 항목 차이 |
| 부작용 | 종료 열린 작지, blocked 작지 ID, 미하역 트럭 및 적재량, 법규·도크·재고 제약 위반, p95 대기, 계산 runtime/timeout |
| 선택 변경 | 결정 가능 기회 수, 후보 2+ 비율, 정책 간 첫 선택 불일치율, 긴급 트럭의 시작시간 변화 |

고정 분모의 관측 예: t=0–T 안에 진입한 방문 집합의 restricted accumulated queue wait는 \( \sum_i(\min(b_i,T)-a_i)_+/N_{arrived}\)로 정의한다(미하역 시작 \(b_i=+\infty\)). 입고 완료 방문만의 평균이 낮아져도 미완료 큐를 늘려 얻은 개선인지 구분한다. Gate-to-gate에도 같은 원리 적용. 지평 이후를 관측한 값으로 실시간 정책을 조정하지 않는다. 수식은 이번 계측 제안이다.

### 6.7 통계와 반증

[확립: 통계 방법] Law (2023), Proceedings of WSC, §6는 동일 조건에서 독립 반복의 짝 차이를 만들고 그 평균의 근사 t 신뢰구간을 이용해 구성 비교를 설명한다. https://www.informs-sim.org/wsc23papers/124.pdf

[제안] 낮을수록 좋은 지표는 seed \(s\)의 차이 \(D_s=Y_{candidate,s}-Y_{baseline,s}\). 총비용 상대차이의 경우 \(100(J^*_{cand,s}-J^*_{base,s})/J^*_{base,s}\)를 별도 보고하고 분모 0은 NA. 절대차이와 평균 상대차이를 혼동하지 않는다. OTIF는 \(D_s=OTIF_{cand,s}-OTIF_{base,s}\) [percentage points].

$$
\bar D=\frac1n\sum_s D_s,\quad
s_D^2=\frac1{n-1}\sum_s(D_s-\bar D)^2,\quad
CI_{95}=\bar D\pm t_{0.975,n-1}\frac{s_D}{\sqrt n}.
$$

시드가 통계 단위; 틱 또는 개별 트럭을 독립 반복처럼 사용하지 않는다. paired 차이 전수와 분포, CI, 상대효과, 각 판별 결과를 공개한다. 정규근사/이상치에 민감한지 seed pair bootstrap(쌍 단위 재표집)으로 보조 검토한다. 기준판 대비 사전 지정 주비교는 B3 vs B0, B4는 별도 채택 단계. 여러 팔 또는 다중 주지표에 동시 유의성 주장 시 사전에 Holm/Bonferroni 등 보정 계획을 정한다. 비용 감소·OTIF 비열등·신규 위반 없음이라는 기존 판정 계약이 우선이다.

**보수적 판정 계약 예시(제안, 사용자 승인된 기존 마진이 있으면 그것이 우선)**: 홀드아웃의 그림자 총비용 차이 95% CI 상한 <0(우월성), OTIF 차이 CI 하한 ≥−δ (δ는 프로젝트의 사전 합의 비열등 마진, 기존 마진 수치 not found; 임의로 정하지 않음), 새 법규/물리 제약 위반 0, 새 blocked 작지 0, backlog와 최대 대기 악화 여부 별도 확인. δ가 제공되지 않았을 때는 0pp의 엄격한 임시 기준을 별도 명시할 수 있으나 사용자 승인 없이 채택 기준으로 바꾸지 않는다. CI가 0을 포함하면 방향 불확실이지 효과 없음의 증명은 아니다.

**무엇이 가설을 반증하는가?**

1. C1에서 올바르게 하역해도 모형이 기대한 재료 부족 차이를 재현하지 못하면 메커니즘/구현 실패. 재고 사용 가능 경계와 배치 이벤트 순서를 수정 검증하기 전 실험 무효.
2. 충분한 후보 경쟁이 있는 홀드아웃에서도 B3가 정지비용을 개선하지 못하고 차이 CI 하한이 0보다 크거나 같으면(엄격한 양의 악화는 하한 >0), 이 설정의 커버리지 우선 개선 가설이 지지되지 않는다. 비용/OTIF에서 유의한 악화 또는 계약 위반이면 정책 기각.
3. 하역 대기만 감소하고 그림자 총비용 또는 정시율이 악화되면 전체 TAKT 개선으로 채택하지 않는다. 대기 자체에 대한 국소 가설과 전체 공급망 가설을 분리한다.
4. 개선이 Leipzig에서만 나타나고 홀드아웃에서 방향 불확실 또는 악화되면 범용 전이 가설 미입증. 홀드아웃을 재튜닝하면 새 홀드아웃이 필요하다.
5. 기존 종결 장부에만 개선이 보이거나 미종결 증가로 비용을 회피하면 장부 결함에 의한 개선으로 분류한다. 반대로 더 많이 완결해서 기존 지각이 증가하는 경우에도 발생 지각과 backlog를 함께 보아야 한다.
6. 동일 입력의 A/A가 다르거나 미래 정보 사용·불가능 도크 배정·트럭 중복 배정이 발생하면 실험 결과를 채택하지 않는다.
7. B4의 계산예산 초과로 대부분 fallback이면 가치함수 자체와 운영 가능한 알고리즘을 구분한다. 실행시간·fallback 비율을 보고하고 배치 완결성의 기대 개선을 실현했다고 주장하지 않는다.

## 7. 미확인 항목·결정 및 작업 한계

- INFORM의 우선순위 함수 계수, 자재 긴급도 생성 알고리즘, 실시간 재고 커버리지 사용 여부와 임계치, 예약 시간 위반을 하드/소프트로 처리하는 고객별 설정: not found.
- 특정 TAKT 모델 공장의 실제 도크별 점유 분포, 트럭·품목·라인 결품 연계 자료, 우선 하역 단독 전후 측정 및 표준 오차: not found.
- 북미 익명 OEM 실명과 성과 원장, Daimler Truck의 전후 수치: not found.
- Falsafi FCA 사례와 Mahindra 발표는 공개 PDF 텍스트를 확인했다. 웹 PDF 페이지 스크린샷 조회도 시도했으나 서버/캐시 오류로 실패하여 그림과 표의 원본 이미지 대조는 못 했다. FCA와 Law의 수식은 판독 가능한 텍스트와 설명을 근거로 요약했고 불명확한 원문 수식 기호를 재현하지 않았다. Wirth/Emde와 Bajpai 등의 출판사 원문은 접근 차단으로 공개 초록·메타데이터 및 저자 데이터로 범위를 제한했다. MDロジス 원문과 Zenodo 원문 직접 열기는 실패하여 공식 검색 결과에 노출된 부분만 사용했다. Zenodo 라이선스 세부 명칭 not found.
- H=60/240/720, Leipzig→Mladá Boleslav 홀드아웃, 예시 시드, 팔 선택, 판정 기준 예시는 사용자가 지정하지 않아 연구 설계로 선택했다. 외부 보정 수치 또는 확정 운영 요구사항이 아니다.
- 이번 작업은 문헌 조사 및 재현 실험 설계이다. 실제 TAKT 코드 변경, 시뮬레이션 실행, 데이터 내려받아 벤치마크 해법 실행, 통계적 효과 확인은 수행하지 않았다. 내부 브리프는 잠정 결과로 취급했다.

## 8. 우리 사례에 대한 최종 권고 → 근거 URL

| 권고 | 근거 |
|---|---|
| 예약·실제 도착·도크/인력·화물 긴급도를 분리해 계측하고 이벤트 기반으로 재정렬 | INFORM 북미 공식 사례 https://www.inform-software.com/en/news/syncrosupply/SYNCROSUPPLY-at-automotive-manufacturer-in-North-America ; Daimler Truck https://www.inform-software.com/en/success-stories/daimler-truck-yard-management |
| FCFS/예약/기한 기준을 분리해 기준선을 만든다 | Wirth & Emde 2018 https://doi.org/10.1016/j.cie.2018.09.023 ; SAP 도크 예약 https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9832125c23154a179bfa1784cdc9577a/b01229f30240482f9a1acd4ac553bb8a.html |
| 현재 재고·확정 입고·예정 수요로 커버리지를 계산하되 단순 최소 커버리지를 가설로 검증 | SAP MRP https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/fe39e10a9a864a8f8dc9537704f0fa13/2f53ba53422bb54ce10000000a174cb4.html?locale=en-US ; INFORM 브로슈어 https://www.inform-software.com/_Resources/Persistent/7/3/4/b/734b2a89f75262e5b22497b88f8ce6f7abf3d7b1/INFORM_Brochure_SYNCROSUPPLY_EN.pdf |
| 배치 완결성과 자재 사용 가능 시각, 상류-조립 전파를 반영한 한계 비용을 시험 | Falsafi et al. 2022 https://doi.org/10.1504/EJIE.2022.121895 ; Emde & Gendreau 2017 https://doi.org/10.1016/j.ejor.2016.12.012 ; Bajpai et al. 2025 https://doi.org/10.1016/j.ijpe.2025.109651 |
| 도크·지게차·야드 차량을 용량과 안전 제약으로 분리 | Tadumadze et al. 2020 https://doi.org/10.1007/s00291-020-00599-5 ; OR-Tools https://developers.google.com/optimization/scheduling/job_shop |
| 공개 사례 수치를 목표로 강제하지 않고 대기·자재 가용·도크 균형을 분리 측정 | Mahindra 2025 https://www.anylogic.com/upload/pdf/alc-2025/Mahindra%20and%20Mahindra%20-%20Optimization%20of%20Inbound%20Truck%20Turnaround%20Time%20at%20Mahindra%20and%20Mahindra%20Plants.pdf ; MTU https://www.inform-software.com/en/success-stories/mtu-yard-management |
| 외부 도크 벤치마크와 불확실 도착 공개 코드 활용 | Emde dataset https://doi.org/10.5281/zenodo.5196634 ; INFORMS JoC MIT repo https://github.com/INFORMSJoC/2025.1515 |
| 발생 지각을 별도 장부로 평가하고 고정 지평·짝 시드·홀드아웃 CI로 채택 판단 | 지각은 사용자 제공 장부의 수학적 확장(외부 원본 not found); 반복/짝 비교 Law 2023 https://www.informs-sim.org/wsc23papers/124.pdf |
