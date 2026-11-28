---
id: Q123-webgpt
question_id: Q123
domain: logistics
source: webgpt
title: 학습 기반 배차(강화학습)의 실제 근거 — 이기는 기준선과 실패 방식
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q123 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q123 연구 보고서 — 자동차 인바운드 물류에서 학습형 배차는 강한 기준 정책보다 우수한가?

- 조사 기준일: 2026-11-28
- 조사 범위: 공장 간 자동차 부품 운송, 제조 물류 AGV, 동적 차량경로계획(DVRP), 트럭 fleet management, 광산 운반차량 배차 및 실제 승차 호출 배차의 비교 연구.
- 방법: 일반 웹 검색으로 논문 출판사, 저자 공개 원문, 대학 저장소, 공식 벤치마크 및 코드 저장소를 확인했다. 체계적 문헌고찰이나 메타분석은 아니다. 공개 원문을 읽을 수 없는 경우 초록·저자 기관 설명에 한정했으며, 수치 또는 조건을 확인할 수 없는 곳은 not found로 표시한다. PDF 원문의 텍스트는 확인했으나 일부 PDF 페이지 스크린샷 호출은 실패했다. 논문의 원문 표를 텍스트로 확인한 수치만 사용하며 독립 재실행은 하지 않았다.
- 표기: [확립]은 수학적 정의·확인한 정리·해당 연구에서 직접 관찰된 사실, [조건부]는 특정 실험의 관측 결과, [제안]은 우리 판을 위한 설계 선택이다. [조건부] 결과를 일반화된 보장으로 해석하지 않는다.
- 내부 자료: 00-PROJECT-BRIEF.md (2026-11-28, 프로젝트 내부 검토 요약, 공개 URL 없음). 아래 내부 계측은 잠정 결과이며 외부 논문 수치와 구분한다.

## 0. 요약 및 판정

**강화학습(RL) 또는 지도학습으로 만든 선견적 배차 정책이 특정 동적 물류 문제에서 강한 휴리스틱과 일부 온라인 최적화 기준을 능가한다는 근거는 있다. 그러나 우리와 동일한 자동차 다단 공급망·조립라인 정지·작지 지각 장부를 사용하여, 실제 운영에서 강한 온라인 최적화까지 이겼다는 공개 근거는 not found이다.**

가장 설득력 있는 설계는 차량의 모든 의사결정을 신경망으로 대체하는 방식이 아니라, 현재 실행 가능한 운송 묶음을 기존 규칙 또는 최적화기로 생성하고, 학습한 미래 비용 또는 가치로 순위를 재조정하는 방식이다. 이 판단은 실제 승차 호출에서의 학습 가치+매칭 최적화, 동적 VRPTW 대회에서의 지도학습+조합최적화, 선형 및 신경망 정책 간 직접 비교에서 비롯된다. (Qin et al., 2020, INFORMS Journal on Applied Analytics, https://doi.org/10.1287/inte.2020.1047 ; Baty et al., 2024, Transportation Science, https://doi.org/10.1287/trsc.2023.0107 ; Akkerman et al., 2025, Computers & Industrial Engineering, https://doi.org/10.1016/j.cie.2024.110747 )

| 핵심 질문 | 조사 판정 | 직접 근거 |
|---|---|---|
| 제조 물류에서 학습형이 현행 실무 규칙을 이기는가? | 조건부 yes. AGV 배차 사례에서 총 모델 비용 감소 | Singh et al. (2024), https://doi.org/10.1016/j.cie.2023.109678 |
| 강한 온라인 최적화를 이기는가? | 일부 문제에서 yes. 특히 학습+최적화 결합; 순수 RL의 일반 우위는 아님 | Baty et al. (2024), https://arxiv.org/abs/2304.00789 ; Kullman et al. (2022), https://doi.org/10.1287/trsc.2021.1042 |
| 신경망이 선형 학습보다 우수한가? | 일률적으로 no. 문제 크기·수요 강도·행동 공간에 의존 | Akkerman et al. (2025), https://doi.org/10.1016/j.cie.2024.110747 |
| 트럭 배차에서 실패 근거가 있는가? | yes. 고정 학습 예산의 Mining-Gym에서 최강 비학습 기준을 결정적으로 능가하지 못함 | Banerjee et al. (2026), https://doi.org/10.1016/j.asoc.2026.116153 |
| 실운영에서의 개선은 있는가? | 인접 영역인 DiDi 승차 호출에서 실제 A/B 결과 존재. 자동차 부품 운송으로 직접 전이 불가 | Eshkevari et al. (2022), KDD, https://doi.org/10.1145/3534678.3539095 |
| 우리 판에서의 기대 개선율 | not found. 외부 결과를 수입하지 않고 직접 paired test로 측정 | 위 자료 및 내부 자료 |

권고 우선순위: (1) 평가 장부의 종료 편향 제거, (2) 현행 규칙 및 비학습 선견 기준 강화, (3) 선형 가치·지도학습 잔차 순위, (4) 같은 행동 공간의 DQN/필요시 PPO 비교, (5) 다른 판 및 현장 검증. 연구 목적은 RL 도입 자체가 아니라 다음 운송 결정을 개선하는 것이다.

## 1. 우리 문제의 조작적 정의 (a)

### 1.1 무엇을 배차하는가

[내부 조건] 허브·상류 부품공장·조립공장 사이의 트럭 운송을 다룬다. EU-LEIPZIG 판의 길이는 24,780 ticks, 1 tick=30 s, 따라서 743,400 s=206.5 h≈8.604일이다. 작지(작업 지시)는 수량, 발생 틱, 납기 틱을 가지고, 조립 배치는 필요한 부품 종류 전부가 확보되어야 시작할 수 있다. 현행 규칙은 투어 묶음과 보충 우선순위이며, 상태 저장·복구 및 부분 재실행 기반이 있다. 출처: 00-PROJECT-BRIEF.md §§What the system is, Findings so far.

[확립/범위] AGV 논문의 배차란 운송요청을 차량에 할당하는 제어를 뜻하는 경우가 있고, 동적 VRPTW에서는 어떤 요청을 지금 발송하고 어떤 경로를 택할지를 함께 결정한다. 이를 재고관리, 전략적 차량대수 결정, 도로 경로탐색, 차량 충돌회피와 구별한다. 우리 판은 배차·보충·도크·재고·생산이 연결된 문제이며 어느 한 논문의 목적함수와 동일하지 않다. (Wei et al., 2024, IEEE Transactions on Neural Networks and Learning Systems, https://doi.org/10.1109/TNNLS.2022.3222206 ; Baty et al., 2024, https://arxiv.org/abs/2304.00789 )

[제안] 한 번의 의사결정은 '차량 v가 배차 가능한 사건에서 실행 가능한 투어 b를 시작, 대기 또는 재배치할지'이다. 투어는 적재 원천, 방문 순서, 목적지별·품목별 수량, 예정 도크/휴식, 종료 위치를 가진다. 처음부터 개별 도로 링크와 모든 적재 수량을 RL이 직접 생성하지 않는다. 기존 투어 생성기를 유지해야 어떤 부분이 개선되었는지 식별할 수 있다.

시간은 물리 엔진의 틱 t와 배차 사건 번호 k를 구별한다. 의사결정 시각은 t_k, 다음 시각까지의 길이는 Δ_k=t_{k+1}-t_k ticks. 예를 들어 차량 하역 종료, 차량 가용화, 신규 보충 요청, 재계획 시점에서 결정을 허용한다. 모든 팔에 같은 사건 스케줄/재계획 권한과 동률 처리 규칙을 준다.

### 1.2 관측 상태와 금지 정보

[제안] 관측 o_k를 아래 표로 고정한다. 전체 시뮬레이터 상태 S_k와 정책에 실제로 제공하는 o_k를 분리한다. 실제 가용 데이터가 일부뿐이라면 관측 이력 h_k 또는 추정 상태를 쓰고, 완전한 MDP라고 과장하지 않는다.

| 관측 블록 | 결정 시점에 허용할 내용 | 미래 정보 누수로 금지할 내용 |
|---|---|---|
| 시각 | t_k, 시간대, 교대, 잔여기간 H-t_k | 미래 사건의 실제 타임스탬프 |
| 차량 | 현재 위치/운송 중 여부, 현재 적재, 잔여 용량, 이미 약정된 방문, 운행·휴식 누적, 이용 가능 ETA 추정 | 앞으로 발생할 고장·정체·미래 차량 가용성의 실현값 |
| 물류 | 현재 도크 예약/대기, 현재 재고 I_{pi}, 이미 이동 중인 수량/ETA 추정, 공개된 요청 | 아직 공표되지 않은 미래 수요·실제 하역시간 |
| 생산 | 공개된 작지 r_j,d_j,q_j, 조립 BOM, 공정 상태, 공표된 생산계획 | 숨겨진 전체 미래 생산/수요 파일, 미래 작지 종료시각 |
| 불확실성 | 훈련 자료의 확률분포·과거 추정오차·정상적 예측 | 평가 시드 자체, 평가 난수 스트림, 테스트 자료로 재학습한 모수 |
| 행동 | 동일 후보 생성기의 실행 가능 목록 A(o_k) | 미래를 알고 사후에 만든 최선 후보를 온라인 정책에만 제공 |

동적 요청을 다룬 Baty et al. (2024)은 요청의 사후 공개와 온라인 배차의 구분을 명시한다. Singh et al. (2024)은 과거와 현재의 차량 상태에 기초해 운송요청에 차량을 할당하고, 미래를 아는 MILP를 별도 비교군으로 둔다. (https://arxiv.org/abs/2304.00789 ; https://pure.tue.nl/ws/portalfiles/portal/317341628/1-s2.0-S0360835223007027-main.pdf )

### 1.3 재고 보완성: 단일 배송 가치가 아닌 조립 병목 가치

[제안/수학적 표현] 공장 p에서 품목 i의 가용 재고 I_{pi}(t) [개], 배치당 필요량 b_{pi} [개/배치]이면, 다른 제약을 제외하고 재고로 시작 가능한 완전 배치 수는 다음과 같다.

$$B_p(t)=\min_{i:b_{pi}>0}\left\lfloor\frac{I_{pi}(t)}{b_{pi}}\right\rfloor.$$

실제 시작은 작업수요와 라인 가용성이 있을 때만 가능하다. 어떤 품목을 추가해도 다른 품목이 병목이면 B_p가 증가하지 않는다. 예를 들어 A와 B가 각각 1개 필요하고 재고가 모두 0이면 A만 1개 주거나 B만 1개 주어도 완전 배치는 0, 둘을 함께 주면 1이다. 따라서 단일 배송 가치의 합으로 결합 투어의 가치를 계산하면 틀릴 수 있다. 이 식은 내부 조건에서 도출한 것이지 특정 OEM의 측정 결과가 아니다.

같은 문제 때문에 상류의 배송 편익은 생산·운송 리드타임을 거쳐 하류 조립에 나타난다. 이 점은 내부 프로젝트 요약의 value/time 순위 실패와 일치한다(00-PROJECT-BRIEF.md, Findings 1, 5). 자동차 네트워크에서 서로 연결된 조달·재고·시간 제약의 중요성에 관한 외부 참고: Baller et al. (2022), Transportation Research Part E, https://doi.org/10.1016/j.tre.2022.102734 ; Meyer & Amberg (2018), Transportation Research Part E, https://doi.org/10.1016/j.tre.2017.07.004 .

### 1.4 법적·물리 제약

[제안] 후보 집합 A(o_k)는 차량/트레일러 적합성, 중량·부피·품목별 재고 예약, 상하차 선후, 도크·시설 운영시간, 이미 수락된 운송, 운전자 운행·휴식 제약을 확인하고 구성한다. 대기·합법적 휴식 등 안전 대안을 포함한다. 최종 실행 직전 재확인하여 경합으로 상태가 바뀐 후보를 제거한다.

EU 규정의 일반 운행시간은 4.5시간 후 45분 휴식, 일반 일일 운전 9시간, 일반 일일 휴식 11시간이며 별도 연장/단축·주간·격주 규정이 존재한다. 30초 틱이면 각각 540, 90, 1,080, 1,320 ticks이다. 이는 내부 자료의 일부 구현 수치와 맞지만 전체 법규 검증을 의미하지 않는다. 특히 8.6일의 판은 주간 경계를 지나므로 초기 근무 이력 및 주간·격주 제약을 별도 확인해야 한다. 한국·일본·미국 판에 EU 규정을 법규로 그대로 적용해도 된다는 근거는 not found. 각 판의 규칙을 명시한 후 동일한 팔끼리 비교할 것. 출처: EU Regulation (EC) No 561/2006, Arts. 6–8, https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; European Commission, https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en .

## 2. 비용·보상·유한기간의 정의

### 2.1 원 장부와 종료 편향

내부 정의를 수식화한다. t는 틱 경계, H는 평가 종료 경계, j는 작지, r_j는 발생 틱, d_j는 납기 틱, C_j는 완료 틱(미완료라면 +∞), q_j는 작지 수량 [개], u_j는 지각 단가 [비용단위/(개·tick)], l_p는 정지 단가 [비용단위/tick]이다. s_p(t)는 demand 존재, 라인 가용, 부품 부족으로 배치를 시작 못하는 경우의 0/1 지시자이며 정확한 판정은 현행 엔진과 동일하게 고정한다. [x]_+=max(0,x).

$$J_{\rm old}=\sum_{t=0}^{H-1}\sum_p l_p s_p(t)+\sum_{j:C_j\le H}u_jq_j[C_j-d_j]_+ +J_{\rm truck}+J_{\rm hold}+J_{\rm other}.$$

[확립/내부 정의의 수학적 귀결] 미완료 작지는 C_j>H이면 두 번째 합에서 사라진다. 예: d=H-10, q=1, u=1인 작지를 H-1에 완료하면 9 비용단위가 기록되지만, 미완료로 두면 0이다. 다른 비용이 같다면 정책 평가의 방향이 뒤집힐 수 있다. 이는 RL의 실증 연구에서 확인한 우리 판의 결과가 아니라 현행 장부 정의 자체의 논리적 결함이다. 내부 검토에서도 같은 편향을 의심한다(00-PROJECT-BRIEF.md, Finding 4).

[제안] 발생한 지각을 기간 안에서 누적하는 대칭적 장부로 먼저 평가한다.

$$J_{\rm late}^{H}=\sum_{j:r_j\le H}u_jq_j[\min(C_j,H)-d_j]_+.$$

납기≥발생이라는 일반적인 작지 조건을 가정한다. 이 식은 납기 이후 완료 또는 종료까지 경과한 틱을 정산한다. C_j=∞이면 min(C_j,H)=H이다. 원 장부와의 차이는 종료 때 아직 열려 있고 이미 지각한 작지의 비용이다. 완료 시 기존 지각을 또 부과하면 중복 계산이므로, 한 가지 방식만 쓰거나 정산 상쇄를 한다. 시간 경계를 half-open [0,H)로 두고 완료 사건의 처리 순서를 고정하여 off-by-one 오류를 검증한다.

같은 수량 전체가 작지 닫힘 시 완료된다는 정의 아래 증분 보상은 다음과 같다.

$$c_t=\sum_p l_p s_p(t)+\sum_{j:r_j\le t,\ d_j\le t<C_j}u_jq_j+c^{\rm truck}_t+c^{\rm hold}_t+c^{\rm other}_t.$$

$$J_{\rm corrected}=\sum_{t=0}^{H-1}c_t.$$

부분 완료를 장부에 반영하는 것은 별도 계약 변경이다. 일부 수량 납품과 조립 작지 종료를 혼용하지 않는다. 납기 경과 이전 부분 물량에 대한 추가 비용이 없다면 원 정의의 q_j 전체를 유지한다. 단가·수량·정지와 지각 간 경제적 중복의 현장 검증은 not found; 원 단가는 고정하고 원 항목별 장부도 보존한다.

[주의] 수정 장부도 H 이후 실제 지각을 포함하지 않는다. 진짜 목적이 해당 8.6일의 발생비용이면 그 정의는 적절하다. 지속 운영 정책을 원한다면 동일한 종료 후 정책으로 drain을 수행한 별도 지표 또는 터미널 잔존가치 Φ_H(S_H)를 추가한 민감도 평가가 필요하다. 예: H 이전 발생 작지에 대해 동일 후속 dispatch로 마감하고 잔존 지각 및 후속 운영비를 분리 보고한다. 마감이 안 되는 작지는 검열 상태로 보고한다. 기간 종료 이후 수요의 처리 규칙과 최대 추적기간은 사전에 고정한다.

시간 제한을 실제 작업의 종료로 보는지 훈련을 위한 절단으로 보는지 구분하고, 전자이면 남은 시간을 상태에 포함하며 후자이면 부트스트랩을 해야 한다는 근거: Pardo, Tavakoli, Levdik & Kormushev (2018), ICML, PMLR 80:4045–4054, https://proceedings.mlr.press/v80/pardo18a.html . 이 연구는 우리 지각 장부의 수정식 자체를 제시한 것은 아니며 위 식은 내부 장부의 유도다.

### 2.2 OTIF와 보조 지표

[내부 정의] 평가 기간에 납기가 있는 작지 집합 D_H={j:0≤d_j≤H}를 사용한다. 실제 평가의 경계 포함 여부를 기존 계약과 일치시킨다.

$$OTIF_H=\frac{\sum_{j\in D_H}\mathbf 1(C_j\le d_j)}{|D_H|}.$$

분모는 완료 건만이 아니라 납기가 도래한 모든 작지이다. q_j를 분자·분모에 가중하지 않는 order-count 정시율이다. 기간 내 납기 작지가 0건이면 N/A 처리하고 100%로 채우지 않는다. 일반 고객 납품의 OTIF와 내부 작지 OTIF는 같은 이름이라도 의미가 다르므로 보고서에서 구별한다.

[제안] 함께 저장할 지표: 완료·미완료·미완료 지각 작지 수, 종료 시 backlog 수량 및 발생 지각, 정지 ticks와 비용, 완성 배치 수, 차량당 적재·빈차·대기·휴식 시간, 도크 대기 평균/p95, 총 운송거리, 비용 항목, 시도한 불법 행동과 실제 위반 건수, 막힌 작지 ID, 의사결정 지연 p50/p95/p99 및 fallback 비율. 총비용의 개선이 OTIF 악화나 미완료 작지 증가에서 나온 경우 이를 별도 드러낸다.

## 3. 표준 접근법과 수식 (b)

### 3.1 순위 규칙: 단순하지만 튜닝된 기준을 요구

[제안] EDD(가장 이른 납기), FIFO(가장 먼저 발생한 요청), nearest/earliest available truck, slack(납기-현재시각-예상 리드타임), 도크 혼잡 회피, 재고 고갈 임박도와 기존 투어 묶음 정책을 비교한다. EDD나 FIFO가 이 다공장 조립 문제에서 최적이라는 정리는 주장하지 않는다.

후보 b에 대해 예상 운송시간 τ_b [tick], 물류비 k_b [비용단위], 예상 감소하는 정지·지각 비용 ΔL_b [비용단위], 잔여 재고·도크 혼잡 특징 f_b를 사용한 규칙 예시는 다음과 같다.

$$score_{\rm rule}(b)=\frac{\Delta L_b-k_b}{\max(1,\tau_b)}-\lambda^\top f_b.$$

이때 λ는 점수 단위에 맞춘 가중치. 단순비율 규칙은 내부에서 결합 부품 및 상류 편익 문제를 겪었으므로 자체 baseline을 넘어야 할 최종 기준으로 단독 사용하지 않는다. [제안] 공통 관측을 이용해 look-ahead 기대비용 규칙도 별도 설계한다.

제조 AGV의 다속성 규칙 사례: Singh et al. (2024), https://doi.org/10.1016/j.cie.2023.109678 . 실제로 사용하는 근접·ETA 기반 다속성 비교와 동일한 차량 배치·재충전 규칙을 통해 학습형 할당 부분을 비교한다.

### 3.2 온라인 조합최적화: 배차에서 차량 경쟁을 함께 고려

가용 차량 집합 V_t, 후보 투어 집합 B_v(t), 이진변수 x_{vb} (차량 v가 후보 b를 시작하면 1), 후보별 근사비용 g_{vb}, 공유 요청/자원의 사용량 a_{ivb}, 가용량 R_i에 대해 간단한 선택 모델은 다음과 같다.

$$\min_x\sum_{v\in V_t}\sum_{b\in B_v(t)}g_{vb}x_{vb}$$
$$\sum_{b\in B_v(t)}x_{vb}=1\quad \forall v,\qquad \sum_{v,b}a_{ivb}x_{vb}\le R_i\quad\forall i,\qquad x_{vb}\in\{0,1\}.$$

각 차량에 대기 후보를 포함하면 =1이 가능하다. 각 i는 중복 할당 금지 요청, 재고, 예약된 도크 구간 등의 자원이다. 위는 후보 기반 집합 선택 근사이며 완전한 다단 생산 MILP가 아니다. 공유 자원 간 시간 중첩, 합배송의 비가산 정지 편익, 선후 제약을 필요에 따라 추가한다. 단순 bipartite matching은 단일 요청 할당 및 가산적 비용에 적절하지만 다중 투어와 조립 상호작용은 더 큰 조합문제다.

[확립/연구 사례] Baller, Fontaine, Minner & Lai (2022), Transportation Research Part E 163:102734, 는 자동차 공급업체 조달계획을 MILP로 모델링하고 순환 재고 제약과 유효부등식을 사용한다. Meyer & Amberg (2018), Transportation Research Part E 113:147–169, 는 운송방식 선택과 정기 밀크런을 통합한다. 두 연구는 우리 틱별 온라인 RL의 비교군과 동일하지 않지만 자동차 맥락에서 최적화 기준이 필요함을 보여준다. (https://doi.org/10.1016/j.tre.2022.102734 ; https://doi.org/10.1016/j.tre.2017.07.004 )

### 3.3 Rolling horizon, ALNS, scenario sampling

[제안] 시각 t의 공표된 계획과 예측 분포에서 M개 미래 시나리오 ξ_m을 생성한다. 모두 동일한 첫 행동을 공유하게 하고 이후 시나리오별 recourse를 허용한다.

$$a_t^*=\arg\min_{a\in A(o_t)}\frac1M\sum_{m=1}^M \widehat J_{t:t+L}(o_t,a,\xi_m).$$

L은 전망 길이 [tick], M은 예측 시나리오 수, J_hat은 축약 장부와 잔존비용의 근사값이다. 선택한 첫 행동 또는 이미 약정한 구간만 실행한 후 다음 사건에서 재계획한다. 시나리오에는 평가판의 실제 미래 난수값을 넣지 않는다.

ALNS는 해의 일부 요청/방문을 제거(destroy)하고 다시 삽입(repair)하여 시간 예산 내 후보를 개선한다. Ropke & Pisinger (2006), Transportation Science 40(4):455–472, 는 선후·시간창·용량을 지키는 pickup-and-delivery 벤치마크에서 이를 비교했다. https://doi.org/10.1287/trsc.1050.0135 . Baty et al. (2024)의 rolling horizon, Monte Carlo 및 학습 결합 비교는 우리 기준의 직접적인 방법론 참고다. https://arxiv.org/abs/2304.00789 .

[조건부] Chen, Hai & Lang (2026), Computers & Industrial Engineering 214:111826, 은 트럭 배차와 cross-dock 도크 할당의 rolling-horizon ALNS 사례에서 실제 LTL 허브 사례를 다루고 60분 계획당 CPU 158초를 보고한다. 물류 허브의 지연 및 도크 makespan 목적이며 우리 판의 연산시간은 not found. https://doi.org/10.1016/j.cie.2026.111826 .

### 3.4 MDP/SMDP와 Q-learning

정책 π(a|o)로 선택하는 사건 기반 모델의 정의:

$$S_{k+1}=F(S_k,a_k,W_{k+1}),\qquad o_k=O(S_k),\quad a_k\in A(o_k).$$

W는 새로운 수요·이동·하역·고장 등 외생 불확실성. 모델 상태 S와 정책 입력 o의 정보 차이를 유지한다. 실제 물리 시간에 따른 할인율 γ∈(0,1]을 틱당 적용하면 사건 보상은

$$R_k=-\sum_{h=0}^{\Delta_k-1}\gamma^h c_{t_k+h},$$

$$Q^*(s,a)=\mathbb E[R_k+\gamma^{\Delta_k}\max_{a'\in A(s')}Q^*(s',a')\mid s,a].$$

고정 종료 H에서 미래가치 0을 두는 경우 Γ=1(즉 γ=1)의 합이 수정 장부의 음수와 일치한다. 실제 종료비용 Φ_H를 쓰면 마지막 보상에 한 번만 부과한다. 감가·기회비용 등을 이미 원 장부에 포함했다면 임의 할인으로 미래 손실을 과소평가하지 않는다. 사건 번호마다 같은 γ를 곱하면 사건 빈도가 다른 정책에 서로 다른 실시간 할인을 부여한다.

DQN은 Q_θ(s,a)를 신경망으로 근사하고 다음과 같은 TD 손실을 최소화한다.

$$y_k=R_k+(1-done_k)\gamma^{\Delta_k}\max_{a'\in A(s')}Q_{\bar\theta}(s',a'),$$
$$\mathcal L(\theta)=\mathbb E[(Q_\theta(s,a)-y_k)^2].$$

Double DQN은 온라인 네트워크로 argmax를 찾고 별도 target network로 그 행동을 평가한다. 위 식은 우리 사건 기반 모델에 맞춘 표준 Q-learning의 변형이며 DQN의 일반 원전은 Mnih et al. (2015), Nature 518:529–533, https://doi.org/10.1038/nature14236 ; Sutton & Barto (2018), Reinforcement Learning: An Introduction, 2nd ed., MIT Press, https://mitpress.mit.edu/9780262039246/reinforcement-learning/ . AGV 실용 사례는 Singh et al. (2024), https://doi.org/10.1016/j.cie.2023.109678 .

PPO 같은 정책경사 방식은 직접 정책 π_θ를 학습할 수 있다. 다만 Akkerman et al. (2025)의 비교에서 PPO가 다른 선견 정책을 항상 이기지 못했다. 행동 수와 가용 후보가 변할 때 mask된 확률을 사용한다. (https://doi.org/10.1016/j.cie.2024.110747 ; Huang & Ontañón, 2022, FLAIRS 35, https://doi.org/10.32473/flairs.v35i.130584 )

$$\pi_\theta^M(a\mid o)=\frac{\mathbf1(a\in A(o))e^{z_\theta(o,a)}}{\sum_{b\in A(o)}e^{z_\theta(o,b)}}.$$

z는 점수(logit). A가 빈 집합이면 안전 대기 등 합법적 fallback을 처리한다. mask는 물리 엔진의 실행 검증을 대체하지 않는다. 학습 때 mask를 사용하고 실행 때 제거하는 조건을 기본값으로 허용하지 않는다.

### 3.5 가치학습과 최적화 결합: 가장 우선적인 후보

[제안] 현재 비용 최소화와 장기 가치 근사를 분리한다. s^x는 현재 행동 a를 반영하되 아직 다음 외생 사건은 반영하지 않은 post-decision state라고 한다.

$$a^*=\arg\min_{a\in A(o)}\{g(o,a)+\widehat V_\theta(s^x)\}.$$

g는 지금 결정을 실행하는 직접 및 모델상 단기 비용, V_hat은 그 이후 예상 비용. g의 계산 구간과 V_hat의 시작점이 겹치지 않도록 한다. 선형 버전은 V_hat=w^T f(s^x); 비선형 버전은 MLP/GNN 등으로 확장할 수 있다. 선형 기반과 신경망 기반을 같은 관측 및 동일 예산으로 먼저 비교한다.

실제 운송에 가까운 사례: Simão, Day, George, Gifford, Nienow & Powell (2009), Transportation Science 43(2):178–197, 의 Schneider National 운송 모델은 수학계획과 ADP로 다양한 운전자 유형의 장기 한계가치를 계산했다. 단, 목적은 운영 통계를 재현하는 것이었으므로 RL이 기존 운영보다 몇 % 개선했다는 증거로 인용하지 않는다. https://doi.org/10.1287/trsc.1080.0238 .

Qin et al. (2020)은 장기 차량 가치를 매칭 최적화에 사용하며 실제 궤적 데이터를 학습에 이용했다. Baty et al. (2024)은 학습한 dispatch 선택과 prize-collecting routing 해법을 결합한다. 두 사례는 learned scoring과 실행가능 최적화를 분리할 근거다. https://doi.org/10.1287/inte.2020.1047 ; https://arxiv.org/abs/2304.00789 .

### 3.6 지도학습/반사실적 분기: 우리 환경의 저비용 첫 단계

[제안] 기존 스냅샷 엔진에서 동일 결정 상태로부터 후보 실행(do)과 기준 대안(hold 또는 incumbent)을 분기한다. 전망 길이 L과 외생 시나리오를 동일하게 유지한다. 모든 분기에서 최초 행동 이후 동일한 봉인된 후속 정책 μ를 사용한다.

$$Y(o,a)=\frac1M\sum_{m=1}^M\left[J_L(o,a_0,\mu;\xi_m)-J_L(o,a,\mu;\xi_m)\right].$$

Y 단위는 비용단위, 값이 클수록 기준 행동보다 좋다. a_0은 단순 hold 또는 현재 baseline 선택. 후보가 실제로 어떤 제한을 받는지 동일하게 적용한다. 전체 장부와 축약 장부(정지+지각)를 모두 계산하며 편익과 운송비가 중복 차감되지 않게 한다.

학습형 순위 점수는 선형 회귀/트리/MLP로 Y를 근사한다. 두 후보 a,b의 실제 분기 결과를 짝으로 사용해 Y_a>Y_b인 순서를 예측하는 지도학습도 가능하다. 사후 미래를 알고 생성한 최적해를 훈련 라벨로 사용할 경우, 입력 특징에는 미래 실현값을 절대 포함하지 않고 평가에는 접근할 수 없는 새 시드를 사용한다. 사후해 모방이 항상 성공한다는 정리는 없고 Baty et al. (2024)에서 특정 VRPTW에 대해 긍정 결과를 보였다. https://doi.org/10.1287/trsc.2023.0107 .

내부 스냅샷 분기는 전역 결합으로 일찍 발산할 수 있다고 이미 보고되어 있다. 따라서 Y는 '같은 초기 상태에서 특정 후속 정책과 특정 외생 조건을 고정했을 때의 비용 차이'로 정의하며, 한 배송의 보편적 인과가치로 해석하지 않는다. 출처: 00-PROJECT-BRIEF.md, Findings 1, 6.

## 4. 실증 근거 — 수치와 비교 강도 (c)

### 4.1 비교 근거 등급

이 보고서에서 E0=방법 제시/초록, E1=합성 또는 실제 데이터 기반 시뮬레이션, E2=공개 경쟁/재현 가능한 기준과 비교, E3=실제 운영 비교로 정의한다(본 보고서의 분류이며 표준 인증등급 아님). 기준 강도는 W=단순 규칙, R=튜닝/현행 실무 규칙, O=동일 정보 온라인 최적화, H=사후 완전정보 또는 bound로 구분한다. H는 현실적인 온라인 경쟁자가 아니며 시간제한 내 feasible incumbent와 증명된 하한을 구분한다.

모든 %는 해당 논문에 명시된 목적함수 또는 KPI의 상대 개선이다. 서로 다른 분모를 가진 결과의 평균을 내거나 우리 판 예상치로 변환하지 않는다.

| 연구·발행처 | 연구 대상, 비교 | 보고된 결과 | 증거/전이 제한 |
|---|---|---|---|
| Singh, Akcay, Dang, Martagan & Adan, 2024, Computers & Industrial Engineering 187:109678 | 실제 KMWE 배치 기반 AGV; noisy dueling double DQN 대 현행 Multi-Att 및 사후 MILP | 대형 인스턴스 Multi-Att 대비 모델 비용 5.08–23.25% 감소(Table 3); 약 14% 대표 개선 | E1/R,H; 현장 A/B 아님, 제조운송이지만 조립정지 비용과 다름. https://doi.org/10.1016/j.cie.2023.109678 |
| Wei, Yan, Zhang, Xiao & Wang, 2024, IEEE TNNLS 35(6):7911–7922 (온라인 2022) | AGV·self-attention·invalid masking, 차량 가용 시 workcenter 선택 | 특정 환경에서 최단 대기열 규칙으로 수렴; 정량 개선 범위 not found | E0/E1; 논문 초록 확인, 공장 간 운송 아님. https://doi.org/10.1109/TNNLS.2022.3222206 ; https://pubmed.ncbi.nlm.nih.gov/36449577/ |
| Chang, Park & Baek, 2022, International Journal of Computer Integrated Manufacturing 35:662–677 | CNC 공정 2개 열, AGV, 픽셀 기반 CNN-DQN | 일반 휴리스틱보다 개선, 정확한 수치 not found | E1/W; 가상 작업장, 제한된 토폴로지. https://doi.org/10.1080/0951192X.2021.1992669 |
| Hu, Jia, He, Fu & Liu, 2020, Computers & Industrial Engineering 149:106749 | 유연 생산 AGV 혼합 규칙 실시간 스케줄 학습 | 정량 비교·강한 온라인 기준 not found | E0; 규칙 선택의 방법 참고. https://doi.org/10.1016/j.cie.2020.106749 |
| Zhang, Yang, Yan, Cai & Hu, 2024, Journal of Manufacturing Systems 72:492–503 | 디지털 트윈 AGV dispatch+routing, dueling double DQN, A*·충돌회피 | 4개 비교 방법보다 지각 및 에너지 개선(초록); 수치 not found | E1; 실제 상용 운영 효과 not found. https://doi.org/10.1016/j.jmsy.2023.12.008 |
| Lee, Wang, Katsumata, Matsui & Gupta, 2024, arXiv:2409.18435 | 컨베이어·공유 팔레트 material handling, 다중 에이전트/전문가 규칙 이용 | median throughput 최대 7.4% 개선 | E1/R, preprint로 확인; 일부 휴리스틱 모수 비공개. https://arxiv.org/abs/2409.18435 |
| Baty, Jungel, Klein, Parmentier & Schiffer, 2024, Transportation Science 58(4):708–725 | 동적 VRPTW, 지도학습+조합최적화, rolling horizon·Monte Carlo 및 공개 대회 | Monte Carlo 대비 1.57% 비용 감소(저자 공개 원문); 대회 동적 순위 1위 | E2/O; 중앙 depot·time window, 우리의 정지 장부 아님. https://doi.org/10.1287/trsc.2023.0107 ; https://arxiv.org/abs/2304.00789 |
| Akkerman, Mes & van Jaarsveld, 2025, Computers & Industrial Engineering 200:110747 | 동적 배송/AS-RS, 선형 및 신경망 VFA/PFA, PPO | 저수요 AS/RS에서 myopic 대비 19.1–27.3% 절감(비교군 일부); 고수요에서 유의한 우위 없음 | E1/W; 신경망 우위 불일치. https://doi.org/10.1016/j.cie.2024.110747 |
| Kullman, Cousineau, Goodson & Mendoza, 2022, Transportation Science 56(3):775–794 | Manhattan 전기차 ride-hailing, DQN 대 재최적화 및 perfect-information bound | 최선 DRL이 비교 reoptimization보다 우수; 정확한 개선률 not found | E1/O,H; 실제 데이터 기반 인스턴스, 현장 배차 실험 아님. https://doi.org/10.1287/trsc.2021.1042 |
| Simão et al., 2009, Transportation Science 43(2):178–197 | Schneider National, 6,000명 이상 운전자 이동 모델, ADP | 실운영 통계를 재현하고 300개 운전자 유형의 한계가치 추정. 기존 정책 대비 비용 절감률 not found | E1/모형 검증; 운송 도메인 직접성 높으나 승리 실험 아님. https://doi.org/10.1287/trsc.1080.0238 |
| Banerjee, Nguyen & Fookes, 2026, Applied Soft Computing 203(B):116153 | Mining-Gym 트럭·장비 고장·대기열 DES, 6개 시나리오 | 고정 학습 예산에서 tested off-the-shelf RL 중 최강 비학습 기준을 결정적으로 능가한 것 없음 | E2/R; 부정 근거, 도로 인바운드와는 다름. https://doi.org/10.1016/j.asoc.2026.116153 |
| Eshkevari, Tang, Qin, Mei, Zhang, Meng & Xu, 2022, KDD:3838–3848 | DiDi 차량-주문 매칭, 실제 A/B와 배치 | A/B 총 운전자 수입 1.3% 초과 개선; 전체 배치 후 별도 인과추정 주요 KPI 최대 5.3% | E3; 다른 경제적 목적, 기업 저자 연구, 독립 OEM 검증 not found. https://doi.org/10.1145/3534678.3539095 |

### 4.2 AGV 연구의 정량적 해석: Singh et al. (2024)

원문: https://pure.tue.nl/ws/portalfiles/portal/317341628/1-s2.0-S0360835223007027-main.pdf ; DOI: https://doi.org/10.1016/j.cie.2023.109678 .

§§6–7 및 Appendix C 확인. 사례는 고품종 소량 CNC 기반 생산시설이며, 61개 픽업/배송 지점, 주차 9개, 충전 9개, 일반 운송요청 약 900건/24h이다. 가용 요청을 바로 할당하고 할당 후 수정하지 않는다. 충돌 없는 AGV 이동과 도착 시 적재물 준비를 가정한다. 비용에는 지각, 이동, 요청 거절이 포함된다. 충전·주차 재배치 로직은 공통 규칙이며 차량 할당이 주요 학습 대상이다. 실제 트럭의 휴식, 도크 혼잡, 조립 BOM 보완성과 동일하지 않다.

다음은 원문 Table 3의 대형 인스턴스 비교에서 대표 사례만 발췌해 다시 정리한 것이다. 저자 비용단위를 그대로 표시한다. 감소율은 100×(Multi-Att−ND3QN)/Multi-Att, 값이 클수록 좋다.

| 운송요청 수 | AGV 수 | ND3QN 비용 | Multi-Att 비용 | 비용 감소율 |
|---:|---:|---:|---:|---:|
| 450 | 9 | 7,225.26 | 8,332.40 | 13.29% |
| 900 | 9 | 16,635.25 | 20,105.98 | 17.26% |
| 900 | 12 | 13,998.33 | 18,238.56 | 23.25% |
| 450 | 18 | 7,950.74 | 8,376.00 | 5.08% |
| 1800 | 18 | 31,549.79 | 33,780.10 | 6.60% |

출처: 위 원문 §7.3 Table 3. 이 연구 내 모든 Table 3 조건(450/900/1800 요청, 9/12/15/18대) 범위 5.08–23.25%. 차량을 늘렸을 때 개선 여지가 감소하는 사례가 있지만 단조 증가/감소의 보편 법칙은 아니다.

사후 MILP와의 비교는 중요한 반대 증거다. Table 2의 3개 요청에서는 120분 MILP 58.40 대비 ND3QN 58.88(+0.82% 비용), 4개 요청에서는 65.28 대비 80.23(+22.90%). 7개 요청에서는 시간제한 MILP 95.18 대비 129.75(+36.32%). 큰 인스턴스에서는 제한 내 MILP가 해를 찾지 못한 경우도 있다. 사후 최적/하한보다 높은 비용은 자연스러우며, 시간제한 feasible 해보다 낮은 비용을 얻어도 실제 최적값을 이겼다는 뜻은 아니다. 원문 Table 2의 각주로 최적 증명·일부 iteration 실패를 구분할 수 있다.

**우리 판에 전이할 수 있는 것은 차량 위치·ETA·휴식 상태와 장래 요청을 고려한 점수학습, 동일 실무 규칙과의 비교법이지 14% 혹은 23%라는 수치 자체가 아니다.** 우리 장부의 정지·작지 지각 감소율 not found.

### 4.3 동적 VRPTW에서 강한 최적화와 비교한 Baty et al. (2024)

정식 논문: https://doi.org/10.1287/trsc.2023.0107 . 저자 공개 원문: https://arxiv.org/abs/2304.00789 . 공식 대회 결과: https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

문제는 온라인으로 들어오는 요청을 발송 파동마다 선택하고, 중앙 depot 출발·귀환 경로를 최소비용으로 구성하는 것이다. 지도학습으로 미래 요청까지 고려한 발송 선택을 근사하고, prize-collecting HGS로 현재 실행가능한 경로를 찾는다. RL 단독의 승리가 아니다.

저자 공개 원문 §§6.2–6.3: 25개 dynamic instance, 인스턴스당 20개 seed, 기본 90초/epoch, 사후 anticipative 기준에는 3,600초 HGS를 부여했다. 후자는 미래 요청을 알고 있으나 heuristic이므로 엄밀한 전역 하한은 아니다.

| 정책 | anticipative 기준 대비 평균 비용 초과 |
|---|---:|
| Greedy | 20.99% |
| Rolling horizon (한 시나리오) | 7.12% |
| Monte Carlo | 6.97% |
| ML-CO | 5.15% |

출처: 위 arXiv 원문 §6.3. 저자의 비교 통계에서 ML-CO는 Monte Carlo 대비 1.57% 개선(Result 1)이라고 보고한다. 위 표의 평균 격차를 다시 나눈 값과 미세하게 다른 것은 집계 기준 차이일 수 있으므로 저자의 직접 보고 1.57%를 우선한다.

이 사례의 핵심은 greedy에서 선견적 비학습 정책으로 가는 개선이 강한 정책에서 학습을 더해 얻은 개선보다 훨씬 크다는 것이다. 우리도 greedy 대비 두 자릿수 절감을 RL 효과로 부르는 대신 가장 강한 온라인 비교군 대비 남은 이득을 측정한다.

원문 Table 2에서 ML-CO의 결정시간 제한 30/60/90/120/180/240초별 사후 기준 격차는 각각 5.66/5.18/5.15/5.01/4.89/4.87%였다. 이는 이 문제의 계산시간-품질 곡선이다. 우리 판의 30초는 시뮬레이션의 물리 시간이며 곧바로 30초의 실제 의사결정 지연을 허용한다는 뜻은 아니다.

공식 대회 dynamic 비용: Kleopatra 348,831.6, 동적 2위 Team_sb 358,161.4, 동적 3위 OptiML 359,270.1. 공식 점수로 dynamic 2위 대비 (358161.4−348831.6)/358161.4≈2.60% 낮았다(보고서 계산). static 부문 순위와 dynamic 부문 순위를 구별한다. 대회에서 사용한 데이터는 제한적 연구용 배포 조건을 갖는다(§6 참조).

### 4.4 신경망이 꼭 필요한가: Akkerman et al. (2025)

원문: https://research.tue.nl/files/351367438/1-s2.0-S0360835224008696-main.pdf ; DOI: https://doi.org/10.1016/j.cie.2024.110747 .

연구는 선형 VFA, 선형 PFA, 신경망 VFA, 신경망 PFA 및 PPO를 비교한다. AS/RS 사례의 낮은 수요 강도에서 myopic 기준 대비 비용 절감률은 LVFA 27.3%, LPFA 25.3%, NNPFA 25.5%, PPO 19.1%이다. 이 조건에서 선형 가치정책이 가장 좋았고 높은 균일 수요에서는 어느 정책도 myopic보다 유의하게 좋지 않았다. myopic 정책이 재배치·dequeue를 하지 않는 조건이므로 행동 정의상의 비교 차이도 읽어야 한다(§6, Fig. 6).

논문은 이 사례에서 선형 계열 대비 더 큰 학습 비용을 보고하며, 일부 설정에서 LVFA 4분, NNVFA 3개 노드 1시간, NNPFA 3개 노드 약 9시간(결정 자체는 모두 1초 미만)을 기록했다. 하드웨어·구현·문제 조건에 따른 수치이며 우리 실행시간은 not found. (위 원문 §6–8.)

같은 논문의 Amsterdam 사례 Table 6: myopic 비용 3,763, PPO 3,099, LVFA 2,953, LPFA 3,056, NNVFA 2,921, NNPFA 2,886. 그러나 이용 차량 수는 16에서 NNPFA 27로 늘었다. 차량대수를 정책이 선택하는 실험과 고정하는 실험을 혼합하지 말아야 한다. 이 결과는 다른 판의 학습형 점수가 유리할 가능성은 보여도, 우리 판의 차량 제약 아래 비용 절감을 입증하지는 않는다.

### 4.5 실제 자동차 인바운드: 비학습 최적화의 기준

Baller, Fontaine, Minner & Lai (2022), Transportation Research Part E 163:102734, 는 독일 자동차공장의 570개 공급업체, 3,927개 SKU 사례에서 현행 대비 총비용 33.86%, CO₂ 74.66% 감소를 보고했다. 주로 조달계획·운송방식·재고 및 용량 제약을 최적화한 결과이다. 정확한 수치는 출판 초록의 기관 인덱스와 저자 기관 발표에서 교차 확인했으며 전체 표 원문은 접근 제한으로 확인하지 못했다. https://doi.org/10.1016/j.tre.2022.102734 ; https://ideas.repec.org/a/eee/transe/v163y2022ics1366554522001259.html ; https://www.ku.de/en/wfi/loa/news/news-reading-view/neue-publikation-1-1-1-1 .

Meyer & Amberg (2018), Transportation Research Part E 113:147–169, 는 유럽 자동차 부품 조달의 정기 milk-run, 직송, area forwarding의 통합 선택 모델을 제시한다. https://doi.org/10.1016/j.tre.2017.07.004 . 이들은 시간 범위와 행동 결정이 다르므로 33.86%를 우리 온라인 배차의 개선 목표로 사용하지 않는다. 그 대신 MILP/ALNS와 고갈 예측 기반 기준을 반드시 마련할 이유로 사용한다.

2026년 JIT 부품 공급 논문 Optimal Assignment of Shipments to Milk Runs for Just-in-Time Part Supply Under Uncertain Due Dates, Transportation Science, https://doi.org/10.1287/trsc.2025.0189 은 생산 순서가 바뀌어 납기가 변경될 때 두 단계 확률계획으로 밀크런 할당과 후속 조정을 다룬다(초록 확인; 저자·수치의 이번 확인은 not found). 우리와 더 직접적인 맥락의 강한 비학습 비교 후보다.

### 4.6 실제 배포 근거와 실패 근거

Qin, Tang, Jiao, Zhang, Xu, Zhu & Ye (2020), INFORMS Journal on Applied Analytics 50(5):272–286, 의 DiDi 연구는 실시간 매칭 최적화에 실제 운전자 궤적에서 학습한 가치함수를 더하고 pilot city에서 시험했다. 상호작용하는 시장에서 단순 사용자별 A/B가 어렵다는 운영상의 문제를 설명한다. 훈련 시뮬레이터가 현실을 완전히 복제해야 한다고 주장하지 않고 실제 로그를 학습에 쓰는 방법을 선택했다. https://doi.org/10.1287/inte.2020.1047 .

Eshkevari et al. (2022), KDD, 은 위 표의 현장 개선 외에도 불확실성을 반영한 가치 업데이트, 매칭 utility와 주문 취소 위험에 대한 pruning을 사용한다. 이러한 현장 운영 장치가 학습 모형 그 자체와 분리되어 있음을 주목해야 한다. 1.3% A/B 수입 개선과 5.3% 인과추정 최대 KPI는 서로 다른 결과이므로 합산 또는 동일 근거로 취급하지 않는다. https://doi.org/10.1145/3534678.3539095 .

부정 근거: Banerjee, Nguyen & Fookes (2026), Mining-Gym, Applied Soft Computing 203(B):116153, 에서는 6개 운반 시나리오에서 일정 훈련예산의 RL이 가장 강한 비학습 배차를 명확하게 넘지 못했다. 공개 원문 초록 및 저자 preprint/README에서 벤치마크 구조를 확인했지만 최종판별 정확한 효과크기 및 전체 baseline 결과표는 not found. https://doi.org/10.1016/j.asoc.2026.116153 ; https://arxiv.org/abs/2503.19195 ; https://github.com/CBCodeHub/Mining-Gym .

이 반대 결과는 'RL은 물류에서 실패한다'는 보편 정리가 아니라 시험 예산, 문제 구성, 비교 강도에 따라 성과가 뒤집힐 수 있다는 실험 근거다.

### 4.7 수치의 전이 가능 범위

| 지표 | 관측된 조건부 수치 | 우리 판의 대응 |
|---|---|---|
| 제조 AGV 총 모델 비용 | Multi-Att 대비 5.08–23.25% 절감 | 같은 차량 할당 구조·요청 분포에서만 참고; 조립 정지 비용 절감률 not found. https://doi.org/10.1016/j.cie.2023.109678 |
| 강한 DVRP 온라인 기준 대비 | Monte Carlo 대비 1.57% 개선 | 복합 배차에서 학습 순위가 더하는 작은 이득을 검정할 이유; 우리 실측 not found. https://arxiv.org/abs/2304.00789 |
| AS/RS 저수요 | 선택된 정책 19.1–27.3% 절감 대 myopic; 고수요 유의 우위 없음 | 물류 여유 및 적재/재배치 선택지의 중요성; 고부하 개선률 not found. https://doi.org/10.1016/j.cie.2024.110747 |
| 컨베이어 처리량 | median 최대 +7.4% | 비용과 다른 KPI; 공유 자원 혼잡 측면만 참고. https://arxiv.org/abs/2409.18435 |
| 실제 배포 | 승차 호출 운전자 수입 +1.3% 초과 | 실제 데이터 학습 및 배포 구조 참고; 자동차 부품 현장 % not found. https://doi.org/10.1145/3534678.3539095 |
| 자동차 전용 최적화 | 공급 계획 비용 −33.86% | 강한 비학습 기준의 필요성; 틱별 learned dispatch와 직접 비교 금지. https://doi.org/10.1016/j.tre.2022.102734 |

종합 개선 범위(메타분석): not found. 다섯 OEM 판 전체의 시드쌍 평균 개선률, 분산 및 실현 가능한 현장 개선률: not found.

## 5. 실패 유형과 sim-to-real 격차

| 실패 유형 | 근거의 종류 및 문헌 | 우리 판에서 탐지하는 방법 |
|---|---|---|
| 약한 baseline에만 승리 | Baty et al.에서 greedy보다 선견 rolling horizon 개선폭이 큼, 학습 추가 개선은 더 작음; https://arxiv.org/abs/2304.00789 | 현행, 튜닝 규칙, rolling horizon 모두 비교 |
| 신경망의 학습비용·문제 의존성 | Akkerman et al.의 선형 정책 우위 사례, 고수요 무우위; https://doi.org/10.1016/j.cie.2024.110747 | 동일 특징 선형 VFA와 신경망 비교, 총 훈련비 기록 |
| 고정 예산에 따른 RL 실패 | Mining-Gym 최강 비학습 기준 대비 무결정적 우위; https://doi.org/10.1016/j.asoc.2026.116153 | simulation ticks/episode/CPU/GPU 시간 상한을 명시 |
| 시간제한과 종료 상태 누락 | Pardo et al. (2018), ICML; https://proceedings.mlr.press/v80/pardo18a.html | 잔여 시간, terminal/truncation 구분 및 종료 backlog 검정 |
| 유효 행동 대부분이 불가능 | Huang & Ontañón (2022), FLAIRS, action masking 분석; Wei et al. AGV 사례; https://doi.org/10.32473/flairs.v35i.130584 ; https://doi.org/10.1109/TNNLS.2022.3222206 | mask, 실행 전 검증, 안전 fallback 및 위반 로그 |
| 사후 최적화의 오독 | Singh et al. 시간제한 MILP 비교, Baty et al. offline HGS; https://doi.org/10.1016/j.cie.2023.109678 ; https://arxiv.org/abs/2304.00789 | 사후 완전정보, solver gap, feasible incumbent 구분 |
| 정적 경로·충돌 없는 이동 등의 단순화 | Singh et al. 충돌방지 장비 가정; https://pure.tue.nl/ws/portalfiles/portal/317341628/1-s2.0-S0360835223007027-main.pdf | 도크 대기·교통·상하차의 동시 경합 검정 |
| 적은 학습 시드와 좋은 체크포인트만 선택 | Agarwal et al. (2021), NeurIPS 34; Henderson et al. (2018), AAAI; https://arxiv.org/abs/2108.13264 ; https://www.microsoft.com/en-us/research/publication/deep-reinforcement-learning-matters/ | 훈련 seed 여러 개, validation 고정, 모든 결과·CI 공개 |
| 시뮬레이터 학습에서 현실 입력·시장 변화로 | Qin et al. 실제 로그에서 가치 학습; https://doi.org/10.1287/inte.2020.1047 | 관측 가용성 audit, 도착·하역 예측오차, shadow/live 단계 분리 |

### 5.1 우리 판에서 특히 중요한 세 가지 실패

첫째, **종료 편향 및 reward hacking**. RL이 비용정산의 허점을 발견할 수 있다는 것은 이 장부에서 검정할 위험 가설이다. §2의 반례는 학습 정책이 실제로 이를 악용했다는 실험적 증거는 아니나, 합리적 평가의 반례를 제공한다. 종료 10/5/1% 구간의 배차·대기·완료율을 비교하고 원 장부와 수정 장부의 순위가 반전하는지 검사한다. 기간 말에 정산되지 않는 작업을 미루는 정책은 비용 개선이라 판정하지 않는다.

둘째, **수요 포화 및 차량 시간의 비선형 가치**. 내부 잠정 결과: Leipzig에서 현행 대비 강제 빈 복귀 제거(29대, 15쌍)는 OTIF +3.06%p [+2.07,+4.11], 총비용 +3.27% [−2.31,+8.82], 빈 복귀 차량시간 비율 24.56%→거의 0, idle truck이 0대인 틱 비율 90.35%→90.16%, 도크 대기 약 1.7배였다. 이는 빈차 비율을 낮추는 것과 생산 장부를 낮추는 것이 동일하지 않음을 보여주는 내부 사례이며, 비용 방향은 불확실하다. 00-PROJECT-BRIEF.md, Findings 2–4. Akkerman et al.의 고수요 AS/RS 무우위 사례는 포화조건 별도 평가의 외부 참고다(https://doi.org/10.1016/j.cie.2024.110747 ).

셋째, **다중 부품 상호작용과 장거리 신용할당**. 상류로 보내는 트럭이 어느 조립 배치를 구할지, 어떤 다른 투어가 기회를 잃는지 결정 상태별로 달라진다. 모든 트럭이 동일한 local benefit을 최적화하면 shared resource를 과잉 사용하거나 동일 요청을 중복 예약할 수 있다. 우리 판에서 MARL이 단일 중앙집중 학습을 이긴다는 공개 근거는 not found. 따라서 먼저 중앙화된 후보 및 예약 모형에서 수치 검증하고 차량 간 경합을 로그로 확인한다. Lee et al. (2024)의 비동기 MARL은 공유자원과 독립 결정 시점의 인접 예시이지 우리 판에서 다중 에이전트가 필수라는 근거는 아니다(https://arxiv.org/abs/2409.18435 ).

### 5.2 실제 현장으로 갈 때의 단계별 판정

다음은 제안이다. 실제 OEM의 상세 운영 데이터 및 learned dispatch 현장 비교 결과는 not found이다.

| 단계 | 확인할 조건 | 실패 시 |
|---|---|---|
| S0 엔진 검증 | 수량 보존, 상태 저장/복구 동일성, 결정 시점의 observability, 차량·도크 제약 | 정책 비교 전 엔진부터 수정 |
| S1 동일 판의 새 시드 | 봉인된 관측·후보·정책, paired test | 과적합 또는 평가편향 원인 분석 |
| S2 다른 판/고장·피크 | 규모·도크·리드타임·BOM·합법성 변화 | 판별 fallback, 재훈련으로 별도 시험 |
| S3 현장 로그 기반 교정 | WMS/TMS/MES 기록의 수요/ETA/도크·라인정지 분포·상관, 누락/지연, 재고 정확도 | 실운영 우위 주장 금지 |
| S4 shadow | 기존 배차와 병렬로 추천만 생성; 승인 여부, 불가능 후보, 실행 지연 기록 | 현장 개입 없는 교정 |
| S5 제한적 현장 시험 | 관할 법규, 사용자 승인, 안전 fallback, 비교 대상 간 간섭 고려, 전환/군집 단위 비교 설계 | 원 정책으로 복귀 |

현장 실험에서 상호작용하는 차량·요청의 간섭 때문에 단순 독립 사용자 A/B가 곤란할 수 있다는 사례: Qin et al. (2020), https://doi.org/10.1287/inte.2020.1047 . 우리 공장 네트워크의 현장 평가 설계에 관한 공개 실증 결과 not found.

## 6. 공개 데이터·벤치마크·오픈소스 (d)

라이선스는 코드와 데이터, 모델 체크포인트에 별도로 적용된다. 접근 가능과 상업 재사용 허용은 다르다. 공개 저장소의 실제 실행 검증 및 모든 의존 라이선스 감사는 하지 않았다.

| 자료/저자 | 내용 및 접근 조건 | 우리가 재사용할 부분 |
|---|---|---|
| EURO Meets NeurIPS VRP 2022 Quickstart (ORTEC 및 대회 저자) | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; 코드 MIT, instances CC BY-NC 4.0이라고 README 명시. 데이터 비상업 조건 주의. 환경·controller·HGS 기반 baseline·최종 순위 제공 | 동일 controller로 baseline/learned policy 비교, seed 및 결과 형식 |
| Baty et al. ML-CO 재현 코드 | https://github.com/tumBAIS/euro-meets-neurips-2022 ; 공개 MIT 코드, 훈련/평가/특징/사후 목표해, PC-HGS C++20, SLURM 가정. 대회 유래 데이터의 조건은 별도 확인 | 후보 점수+조합최적화 및 사후 라벨 생성 구조 |
| Akkerman et al. DynaPlex 연구 코드 | https://github.com/frakkerman/dynamic_vrp_rl ; 공개 MIT, C++20, submodule 사용, README에 인용 요청. 각 데이터 파일의 별도 이용 조건은 not found | linear vs neural, VFA vs PFA 비교 설계 |
| Singh et al. KMWE AGV instances | 논문 §7.1 각주가 https://github.com/nitman118/drl-od-h-data 를 공개 인스턴스 위치로 명시. 이번 접근은 cache miss, 코드/데이터의 라이선스 및 현재 다운로드 성공 여부 not found. 논문 자체는 CC BY | 실제 제조 물류 요청·레이아웃을 기반으로 한 독립 참고 시험 |
| Mining-Gym (Banerjee et al.) | https://github.com/CBCodeHub/Mining-Gym ; 공개 MIT, DES/Gym 환경, classical scheduler, A–F 시나리오, 공통 seed/로그 모듈(README 버전에 따라 차이). 저자 preprint https://arxiv.org/abs/2503.19195 | 트럭 이벤트 기반 환경 및 강한 비학습 비교, 고장·혼잡 스트레스 |
| Agarwal et al. rliable | https://agarwl.github.io/rliable/ ; 저자 프로젝트와 평가 논문 공개, 구현 https://github.com/google-research/rliable ; 라이선스 세부 별도 확인 | bootstrap CI, aggregate IQM, 성과 프로파일(과제별 이질성 표시) |
| EU 운행규정 | https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; 공개 법령 원문 | 합법 후보 생성기 및 테스트 fixture의 규정 근거 |

대회 코드·데이터 라이선스 출처: https://github.com/ortec/euro-neurips-vrp-2022-quickstart#license ; CC BY-NC 4.0 원문 https://creativecommons.org/licenses/by-nc/4.0/ . 대회 자료가 상업용 TAKT에 자동 적용 가능하다고 보지 않는다. 라이선스가 불명확한 데이터는 재배포하지 말고 자체 생성한 인스턴스에 대해 같은 프로토콜을 사용한다.

**미발견 데이터:** Leipzig/Regensburg, Mlada Boleslav, Mikawa, Asan, Spartanburg의 동일 형식 실제 부품별 재고·작지/BOM·트럭-도크 사건 로그 및 dispatch policy counterfactual, OEM별 운송·라인정지의 공개 비용 원장, 다섯 판과 동일한 관측 집합의 RL 배차 모델 가중치 및 훈련 시드: not found. 현재 판이 실제 공장을 모티브로 하더라도 실측 공장 복제본임을 입증한 공개 데이터가 있는 것은 아니다.

## 7. TAKT 판에서 재현 가능한 반증 시험 (e)

이 절은 연구 설계 제안이다. 실측한 결과가 아니다. 시험 수, 예산, 효과 기준은 사용자가 지정하지 않아 초안으로 제시하며 기존 판정 계약의 수치가 있다면 그 수치를 우선한다. 이미 알고 있는 Leipzig 결과로 테스트를 재튜닝하는 것을 피한다.

### 7.1 사전 봉인 계약

가설 H1: 실행 가능한 운송 묶음에 학습 장기 가치 또는 반사실적 편익을 추가하면 같은 정보·차량·실행 제약에서 현재 최강 온라인 비학습 기준보다 수정 총비용을 낮추고 OTIF·법규·막힌 작지를 악화시키지 않는다.

영가설 H0: 비용이 우월하지 않거나 판정 계약의 다른 항목을 위반한다. 특히 신경망 학습의 추가 비용까지 고려해도 채택할 정도의 개선이 아닐 수 있다.

| 팔 | 정책 | 차이를 식별하는 역할 |
|---|---|---|
| B0 | 현재 활성화된 tour bundle+보충 순위, 변경 금지 | 현재 운영 대비 |
| B1 | EDD/slack+ETA+고갈 예측+도크 혼잡+부품 보완성 기반 선견적 가중 규칙. 훈련/검증에 한해 가중치 탐색 | 강한 비학습 규칙 |
| B2 | 동일 후보의 rolling horizon 또는 scenario rollout+자원 배정 최적화. 예산 내 M/L 고정 | 강한 온라인 최적화 기준 |
| L1 | 동일 후보·특징에 선형 반사실적 가치/지도학습 ranker, 필요하면 회귀트리 비교 | 값 학습 자체의 효과 |
| L2 | 동일 후보의 신경망 가치/마스킹된 DQN 또는 한 가지 사전 선정 신경망 ranker | 비선형 학습의 추가 효과 |
| O | 축소 문제에서 사후 완전정보 MILP 또는 exhaustive search | 오프라인 참조, 온라인 기준 아님 |

B0과 B1/B2를 모두 보고, validation 기준으로 사전에 하나의 주 비교군 B*를 선택한다(비학습 팔 중 비용·OTIF·합법성 계약을 만족한 가장 좋은 정책). 테스트 성적을 보고 B*를 바꾸지 않는다. baseline을 고의로 약하게 만드는 것, learned 팔만 새로운 투어 생성 기능을 얻는 것, 팔마다 다른 트럭 수를 쓰는 것을 금지한다. L2를 처음부터 복수 알고리즘으로 확대하면 다중 비교 계획을 따로 봉인한다.

B2의 핵심은 실제 제약이 완전히 들어간 공통 후보 생성기+전망 비용이다. 최적화 목적 근사의 품질과 RL의 정책 성능을 혼동하지 않도록 같은 후보를 사용한다. 추가 탐색 행동을 허용하는 실험은 별도 factorial test로 구분한다.

### 7.2 학습·검증·보류 판 및 시드

[제안, 실제 시드 충돌은 검사 필요] Leipzig/Regensburg에서 훈련 및 개발, Skoda 판에서 validation, Mikawa를 봉인된 최종 held-out topology로 둔다. Asan과 Spartanburg는 추가 외부 판 시험으로만 사용한다. 실제 프로젝트에서 이미 이 판의 정책 결과를 학습/튜닝에 광범위하게 사용했다면 진정한 holdout이 아니다. 그때는 기존에 보지 못한 맵 변형 또는 실험 조건을 새로 봉인한다.

- 훈련 seed 예: 100000–100199를 episode 생성에 사용하고 필요하면 봉인된 별도 훈련 범위로 확장. 모델 초기화 seed 5개 이상(예: 0,1,2,3,4).
- validation 예: 200000–200029. hyperparameter, 비용 기준, 정규화, 후보 개수, 체크포인트 선택, B* 선정은 여기까지만.
- test 예: 300000–300029(Leipzig의 새 외생 시드), 400000–400029(Mikawa holdout). 추가 판에 별도 비중복 범위를 할당.
- 위 30쌍은 실행 가능한 출발 설계이지 표본력 보장이 아니다. validation의 paired variance로 확인 시험의 필요 n을 계산하고 test를 한 번만 개봉한다. 결과를 확인하고 임의로 표본 수를 늘리는 방식은 금지한다.
- 고정 차량 대수(기존 Leipzig의 29대 조건은 비교 예)와 별도 차량 부족/여유 조건을 구별하고, 다른 판에는 그 판에 사전 설정된 동일 차량 대수를 적용한다. 어떤 판이 실제 29대를 쓰는지 현재 내부 요약 외 코드 검증은 not found.

seed 공통화의 이론적 근거: Glasserman & Yao (1992), Management Science 38(6):884–908, https://doi.org/10.1287/mnsc.38.6.884 . RL 훈련 반복 및 불확실성 보고 근거: Agarwal et al. (2021), NeurIPS, https://arxiv.org/abs/2108.13264 ; Henderson et al. (2018), AAAI, https://www.microsoft.com/en-us/research/publication/deep-reinforcement-learning-matters/ .

### 7.3 공통 난수와 누수 검사

동일 random seed를 설정했다고 해서 정책 간 모든 외생 조건이 항상 일치하는 것은 아니다. 정책의 사건 순서가 달라질 때 하나의 순차 RNG를 여러 용도로 공유하면, 주문과 이동시간의 난수 소비가 재배치된다. [제안] 별도 스트림 또는 keyed randomness를 사용한다.

- 외생 수요: board/seed/발생시간/작지ID.
- 공통 교통·고장: board/seed/시간구간/차량 또는 설비ID.
- 상하차·운송과 같은 정책 의존 사건: 동일 외생 shock를 공유하면서 해당 사건의 물리적 조건에 맞춰 결과를 계산. 존재하지 않는 행동의 결과를 강제로 같게 만들지는 않는다.
- 정책의 탐색/학습 난수는 환경 난수와 분리한다. 평가 때 학습 업데이트를 끄고, stochastic 정책의 랜덤 추출 규칙을 고정한다.

학습 label 생성에서는 분기를 공통 난수로 비교하되 실제 온라인 평가의 상태 입력에는 평가 시드/미래 난수/미래 작지 파일을 노출하지 않는다. 전체 로그의 공표 시각 필드를 검증한다.

[확립] CRN을 이용한 쌍차이 분산은 Var(X−Y)=Var(X)+Var(Y)−2Cov(X,Y)이다. 양의 공분산이면 분산 감소가 가능하지만 항상 보장되지는 않는다. 출처: Glasserman & Yao (1992), https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf .

### 7.4 학습 예산과 운영 예산

[제안] 모든 팔에 같은 실제 wall-clock decision cap을 적용한다. 우리 30초 물리 tick을 그대로 CPU 예산으로 착각하지 않는다. 개발 초기 시험은 예를 들어 의사결정당 100 ms / 1 s 두 예산 트랙을 운영하되, 실제 latency 계약은 별도 계측 후 봉인한다. 학습 팔은 훈련 에피소드 수·환경 step 수·CPU/GPU 시간·튜닝 시도 수와 체크포인트를 기록한다. 비학습 B1도 충분히 튜닝하며 B2는 동일 예산 내 최선 feasible 해와 solver status를 저장한다.

지도학습 분기는 시작점의 후속 정책을 μ로 고정하고, 전망 길이 L을 검증 세트로 정한다. 예시 L=120/480/1440 ticks(1/4/12시간)는 시험 후보값이지 문헌에서 입증한 최적 horizon이 아니다. 최적 L은 not found. 상류→조립 효과가 그보다 늦게 나타나는 경우 terminal value 또는 더 긴 롤아웃을 검토한다.

훈련 기간의 후보 수와 테스트 기간의 후보 생성규칙을 봉인한다. 최대 K개로 제한하는 경우 top-K에 강한 후보를 넣는 규칙 자체가 성능 요소이므로 candidate-recall audit를 한다. 모든 팔의 후보 수 분포·누락률·비용을 기록하고, 제한되지 않은 작은 상태에서는 oracle 최선 후보가 포함되었는지 측정한다.

### 7.5 구현과 재현 로그

다음은 엔진에 추가할 논리 인터페이스 예시이며 실제 repo의 함수명은 아님.

    observe(t, visible_state) -> observation
    generate_feasible_bundles(observation) -> candidates
    rank_or_optimize(observation, candidates, deadline) -> selection
    validate_against_live_state(selection) -> accepted_or_fallback
    execute(selection) -> event stream
    ledger_delta(events) -> costs by term
    snapshot_and_restore(state) -> verified state hash

한 결정마다 board_id, env_seed, policy_id, model_seed, t, event_id, observation_hash, candidate IDs 및 feature hash, mask/제외 이유, chosen candidate, fallback 이유, runtime_ms, solver_status/gap, 비용 항목 증분을 기록한다. 한 판마다 엔진/정책/설정 commit 또는 hash, 작지별 r/d/C/q, 정지 사유, 차량 활동, 도크 대기, 최종 backlog 및 합법성 집계를 저장한다. 동일 상태·동일 행동·동일 외생 상태의 재실행에서 산출 로그가 일치하는지 먼저 시험한다.

훈련 실행의 개념 코드:

    for board, seed in sealed_train:
        env = reset(board, seed)
        while not env.terminated:
            obs = visible_observation(env)
            candidates = feasible_generator(obs)
            action = policy.select(obs, candidates)
            transition = env.advance_to_next_event(action)
            reward = -sum(corrected_ledger_delta(transition))
            policy.learn(obs, action, reward, transition.elapsed_ticks)
    select_checkpoint_on_validation_only()
    freeze_policy_and_all_hyperparameters()

평가는 환경의 실제 종료와 훈련의 인위적 truncation을 구분하고, 같은 H와 초기 상태를 쓴다. 근거 Pardo et al. (2018), https://proceedings.mlr.press/v80/pardo18a.html .

### 7.6 통계량 및 판정 계약

seed pair i, 고정 판·조건에서 C_i^B, C_i^L을 수정 총비용이라고 하자. baseline 비용 양수인 조건에서

$$D_i=C_i^L-C_i^B,\qquad R_i=\frac{C_i^L-C_i^B}{C_i^B},\qquad O_i=OTIF_i^L-OTIF_i^B.$$

D는 비용단위, R은 무차원, O는 비율 차이(100을 곱하면 %p). R<0 및 O>0가 좋은 방향이다. 분모가 0인 경우 절대 차이 D로 보고하고 R을 억지로 정의하지 않는다. seed별 상대비용 평균 mean(R_i)와 pooled ratio (sum C^L−sum C^B)/sum C^B는 가중치가 다르므로 둘을 함께 보고하되 1차 통계량을 고정한다.

독립적인 시드쌍에서 평균 차이의 근사 95% t 구간:

$$\bar D\pm t_{n-1,0.975}\frac{s_D}{\sqrt n},\qquad s_D^2=\frac1{n-1}\sum_i(D_i-\bar D)^2.$$

R과 O에도 적용할 수 있지만 왜도/이상치가 심하면 seed pair 단위 bootstrap CI를 주 또는 보조로 사전 지정한다. 훈련 모델 seed까지 여러 개 비교하면 같은 환경 시드를 반복 사용한 결과를 독립 표본처럼 세지 않는다. 모델 seed와 환경 seed를 구분한 계층적/블록 bootstrap 또는 정책별 분석을 사용한다. 다섯 판을 합쳐 보고할 때 판별 결과를 반드시 제시한다.

validation에서 측정한 표준편차 σ_R과 목표 차이 δ>0로부터 단순 근사 표본수는

$$n\approx\left(\frac{(z_{1-\alpha}+z_{1-\beta})\sigma_R}{\delta}\right)^2.$$

이는 한쪽 평균 우월성 검정의 정규근사 설계식이다(α 유의수준, 1−β 검정력). 우리 판 σ_R와 사업상 최소 δ는 not found. 따라서 30쌍을 충분하다고 주장하지 않는다. 다중 주요 비교·반복 검정이 있다면 가족오류율 또는 별도 사전 계획을 명시한다.

[제안] 아래는 기존 계약에 수치가 없을 때만 적용할 보수적 연구 초안이다.

| 기준 | 채택 조건 예시 | 근거/의미 |
|---|---|---|
| 수정 총비용 | B* 대비 평균 상대비용 차이 R의 사전 정의 95% CI 상한 < −0.01 | 적어도 1% 절감이라는 실용적 문턱. 1%는 외부 법칙이 아니라 제안값 |
| OTIF | O의 CI 하한 ≥ −0.005, 그리고 원래 프로젝트 OTIF margin보다 느슨하지 않음 | −0.5%p 이내 비열등 초안; 마진은 사용자가 승인할 값 |
| 법적 위반 | 새 실제 위반 0, 실행 전 안전 검사 실패·fallback 별도 보고 | 비용 감소로 법 위반 상쇄 금지 |
| 막힌 작지 | 기존 계약에 따른 신규 blocked work order 0, 원인별 확인 | 처리량·정시율 분모 조작 방지 |
| 종료 상태 | 미완료 지각 누적/종료 backlog 개선 또는 계약상 비열등; drain 결과와 순위 비교 | 종료 편향 감시 |
| 보류 판 | 별도 평가에서 비용·OTIF·제약 계약 통과 | topology 일반화 주장에 필수 |
| 지연 | 실서비스 예산 충족 및 p95/p99/fallback 보고 | 평균만으로 지연을 은폐하지 않음 |

비용 1%와 OTIF 0.5%p는 연구자가 임의로 제안한 수치이며 현행 공식 판정 계약의 수치는 not found이다. 기존 프로젝트 계약이 우선한다. 여러 기준을 모두 만족시키는 것을 채택 조건으로 쓰며, 비용·OTIF의 보상 가중치를 테스트 결과로 바꾸지 않는다.

### 7.7 반증 결과와 원인 식별

| 관측 결과 | 판정 |
|---|---|
| 원 장부만 개선, 수정 장부나 drain에서 악화 | 원장부 허점 가능성. 비용 절감 주장을 반증하거나 보류 |
| B0는 이기나 B1 또는 B2에 지거나 불확실 | 강한 기준 대비 학습 우월성 미입증. 단순 선견 정책 채택 고려 |
| L1과 L2의 차이 없음 또는 L2가 열세 | 신경망 추가 복잡성의 우월성 미입증. L1 채택 가능 |
| Leipzig 개선, Mikawa 보류판에서 계약 위반 | 제로샷 전이 주장 반증. 동일 판 전용 정책 여부 별도 판정 |
| 실측 장부 비용 감소 CI가 0보다 높음 | 해당 조건에서 유의한 악화의 증거. 후보 정책 거부 |
| CI가 0을 포함 | 방향 미확정. 성공도 실패 확정도 아님. 사전 정의 기준 미통과 |
| OTIF 마진 초과 악화, 신규 불법/blocked 발생 | 비용이 감소해도 채택 실패 |
| 최강 기준에 대한 승리가 동일 후보/동일 예산에서 사라짐 | 학습 자체의 기여 주장 반증 |
| 긴급/고부하에서 지속 fallback 또는 대기열 폭증 | robust dispatch/실시간 사용 주장 실패; 안전 규칙 강화 또는 비학습 복귀 |

[제안] stress test는 평균 수요를 바꾸는 것뿐 아니라 시간대별 수요 동시 급증, 공급 지연의 상관, 도크 용량 축소, 차량 고장·가용 대수 변화, 교통/상하차의 긴 꼬리, 상류 다품목 동시 부족, 잔여기간이 짧은 상태를 별도 조건으로 구성한다. 현재 판의 역사적 변동 분포가 없으면 인위적 수치를 실운영 분포라고 부르지 않는다. 모든 스트레스 범위는 실제 자료 또는 명시된 가상 조건으로 출처를 구분한다.

### 7.8 최소 검증용 작은 문제

(1) 단일 부품·단일 차량·2개 요청: 모든 후보를 열거하여 cost-to-go의 부호와 선택 일치 확인.

(2) 조립 BOM A+B: A만/B만/동시 투어, 차량 대기 및 수량 예약을 비교해 비가산성을 재현. 상류에 보낸 부품이 하류에 영향을 주는 최소 경로 포함.

(3) 두 차량·한 도크: 개별 점수는 모두 같은 도크를 선호하도록 설정한 뒤 공유 제약과 동시 배차 검증.

(4) 납기 전후/마지막 틱: §2의 완료/미완료 지각 반례, 정상 종료와 truncation, 원 장부·수정 장부 정합성.

(5) 운행/휴식 경계: 가능한 투어와 불가능한 투어, 대기/휴식 fallback, 이력 복구 시 누적시간 유지 검증.

(6) 상태 해시 반복: 동일 snapshot+action+외생 stream을 다시 실행하여 이벤트/비용/물량 일치. 정책이 바뀔 때는 같은 미래 정보에 접근하는지 확인한다.

이 단위 시험은 정책에 대해 최적성 보증을 주는 것이 아니라 실험 도구와 장부가 실제 의도를 측정하는지 확인한다.

## 8. 확립된 것 / 논쟁 또는 관행 / 미발견

[확립] 시간 제한이 있는 RL에서 남은 시간 및 실제 종료/절단 구분은 중요하다(Pardo et al., 2018). 공통 난수는 조건에 따라 paired 비교의 분산을 줄인다(Glasserman & Yao, 1992). 학습형 정책이 특정 AGV 및 DVRP 연구에서 실무 규칙 또는 온라인 최적화보다 우수했다(Singh et al., 2024; Baty et al., 2024; Kullman et al., 2022). 이들은 각각의 시험 조건에 대한 결과이지 일반 우위 정리가 아니다. https://proceedings.mlr.press/v80/pardo18a.html ; https://doi.org/10.1287/mnsc.38.6.884 ; https://doi.org/10.1016/j.cie.2023.109678 ; https://doi.org/10.1287/trsc.2023.0107 ; https://doi.org/10.1287/trsc.2021.1042 .

[조건부/논쟁] 신경망이 해석 가능한 선형 정책보다 항상 강한가, MARL이 중앙 배차보다 유리한가, 학습-최적화 결합이 다른 지형과 운영 제약에 전이되는가, 고정 계산 예산에서 학습의 비용 대비 이득이 유지되는가는 조건별 검정 문제다. Akkerman et al. (2025) 및 Mining-Gym (2026)에 반대 증거가 있다. https://doi.org/10.1016/j.cie.2024.110747 ; https://doi.org/10.1016/j.asoc.2026.116153 .

[관행 및 제안] 강한 규칙을 baseline으로 두고, 학습 모델의 출력으로 후보 가치만 바꾸며, 법적·물리 제약은 독립 검증기로 관리한다. 실험 설계 근거는 Singh, Baty, Qin 및 Huang & Ontañón이지만 우리 판에서는 검증할 제안이다. https://doi.org/10.1016/j.cie.2023.109678 ; https://doi.org/10.1287/trsc.2023.0107 ; https://doi.org/10.1287/inte.2020.1047 ; https://doi.org/10.32473/flairs.v35i.130584 .

[not found] 같은 자동차 인바운드 네트워크/다단 BOM/차량 운행규칙/정지 및 작지 지각 원장을 함께 사용한 독립 공개 RL 대 최강 온라인 최적화 실운영 비교; 5개 OEM 판별 기대 성과, 정확한 표본 수, 허용 가능한 운영 의사결정 시간, 필요한 학습 에피소드 수, 적정 discount 또는 horizon, 실운영 상업용으로 검증된 전체 데이터/코드 라이선스 조합. 이 항목은 수치 추정으로 채우지 않는다.

## 9. 추가 참고문헌 및 원문 접근 메모

중요 논문은 각 절에 서지와 URL을 연결했다. 아래는 후속 재현에 유용한 참고문헌과 접근 수준이다.

| 문헌 | 접근 및 용도 |
|---|---|
| Ropke & Pisinger (2006), Transportation Science 40(4), 455–472, An Adaptive Large Neighborhood Search Heuristic for the Pickup and Delivery Problem with Time Windows | 출판사 초록, 350개 초과 benchmark와 최대 500개 요청 시험. https://doi.org/10.1287/trsc.1050.0135 |
| Sutton & Barto (2018), Reinforcement Learning: An Introduction, 2nd ed., MIT Press | RL 표준 교과서의 공식 서지. https://mitpress.mit.edu/9780262039246/reinforcement-learning/ |
| Mnih et al. (2015), Nature 518, 529–533, Human-level control through deep reinforcement learning | DQN의 기본 원전. https://doi.org/10.1038/nature14236 |
| Pardo, Tavakoli, Levdik & Kormushev (2018), ICML, PMLR 80, 4045–4054 | 공개 학회 페이지, 유한시간과 truncation. https://proceedings.mlr.press/v80/pardo18a.html |
| Huang & Ontañón (2022), FLAIRS 35, A Closer Look at Invalid Action Masking in Policy Gradient Algorithms | 공개 출판 페이지. https://doi.org/10.32473/flairs.v35i.130584 |
| Glasserman & Yao (1992), Management Science 38(6), 884–908, Some Guidelines and Guarantees for Common Random Numbers | 저자 기관 PDF와 DOI. https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf ; https://doi.org/10.1287/mnsc.38.6.884 |
| Agarwal, Schwarzer, Castro, Courville & Bellemare (2021), NeurIPS 34, Deep Reinforcement Learning at the Edge of the Statistical Precipice | 공개 학회 원문 및 프로젝트. https://papers.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; https://agarwl.github.io/rliable/ |
| Henderson, Islam, Bachman, Pineau, Precup & Meger (2018), AAAI, Deep Reinforcement Learning that Matters | 재현성 및 결과 분산. https://www.microsoft.com/en-us/research/publication/deep-reinforcement-learning-matters/ |
| Chen, Hai & Lang (2026), Computers & Industrial Engineering 214:111826 | cross-dock truck dispatch, 출판사 초록. https://doi.org/10.1016/j.cie.2026.111826 |

접근 제한: Singh 및 Akkerman은 대학 저장소의 출판사 PDF, Baty 및 Lee는 저자 공개 원문, 대회 결과·코드 라이선스는 공식 GitHub README를 확인했다. ScienceDirect/ACM/INFORMS 일부 열람은 HTTP 403 또는 cache miss여서 해당 항목은 검색에서 반환된 출판 초록 및 기관·저자 페이지의 범위로 제한했다. 전체 원문을 확인하지 않은 연구의 상세 표/하이퍼파라미터/측정 오차는 not found로 취급했다. 접근한 결과 수치를 독립 재현한 것은 아니다. 자료의 최신성은 조사 시점까지이며 산업체의 비공개 운영 기록을 포함하지 않는다.

## 10. 최종 권고 → 근거 URL

| 우선순위 | 우리 판 권고 | 뒷받침하는 출처 URL |
|---|---|---|
| P0 | 종료 장부를 미완료 지각 포함 방식으로 수정하고 잔여 시간을 관측에 포함 | 내부 장부 수학적 유도(§2); https://proceedings.mlr.press/v80/pardo18a.html |
| P0 | 같은 후보와 차량·도크·법규를 강제하고 실행 전 확인 | https://doi.org/10.32473/flairs.v35i.130584 ; https://doi.org/10.1109/TNNLS.2022.3222206 ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| P1 | 현행 규칙 외에 고갈·보완성 규칙 및 rolling horizon/ALNS를 강한 비교군으로 구축 | https://doi.org/10.1016/j.tre.2022.102734 ; https://doi.org/10.1287/trsc.1050.0135 ; https://arxiv.org/abs/2304.00789 |
| P1 | snapshot 분기 비용 차이의 선형/지도학습 점수부터 구현, 최적화 결합 | https://doi.org/10.1287/trsc.2023.0107 ; https://doi.org/10.1016/j.cie.2024.110747 ; https://doi.org/10.1287/inte.2020.1047 |
| P2 | 동일 특징·후보의 masked DQN을 선형 모델과 비교; 무우위도 결과로 남김 | https://doi.org/10.1016/j.cie.2023.109678 ; https://doi.org/10.1016/j.asoc.2026.116153 |
| P2 | 독립 훈련시드, paired 환경시드, 미사용 판, CI 및 중단/거부 계약을 사전에 봉인 | https://doi.org/10.1287/mnsc.38.6.884 ; https://arxiv.org/abs/2108.13264 ; https://www.microsoft.com/en-us/research/publication/deep-reinforcement-learning-matters/ |
| P3 | 공개 benchmark의 controller·seed·baseline 구조 재사용, 코드/데이터 라이선스 분리 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://github.com/tumBAIS/euro-meets-neurips-2022 ; https://github.com/CBCodeHub/Mining-Gym |
| P3 | 시뮬레이션 우위를 실제 OEM 성과로 해석하지 말고 현장 로그, shadow, 제한 시험을 별도 추진 | https://doi.org/10.1287/inte.2020.1047 ; https://doi.org/10.1145/3534678.3539095 |
