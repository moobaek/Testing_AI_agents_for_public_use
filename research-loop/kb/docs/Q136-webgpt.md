---
id: Q136-webgpt
question_id: Q136
domain: logistics
source: webgpt
title: 보완성이 있는 온라인 자원 배분 — 원쌍대 알고리즘과 공정성
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — Claude 가 이웃 연구 갈래에서 뽑음(그록 탐색은 시간 초과)
---
# Q136 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q136 연구 보고서 — 상호보완적 자원의 온라인 배분, 공정성 제약 및 실시간 트럭 배차

조사일: 2026-11-28. 조사 방식: 일반 채팅에서 공개 웹 검색 및 원문 열람. Deep Research 미사용.

## 0. 결론과 적용 판정

**조건부 채택 권고: 조립 가능량과 미래 정지·지각 비용의 변화로 운송 묶음의 가치를 계산하고, 자원별 그림자가격 및 공장별 서비스 부족 승수를 별도로 적용하는 온라인 primal-dual 배차를 시험한다.** 고정된 단일 트럭-틱 가격으로 모든 배차를 평가하거나, 독립 부품의 점수를 합한 다음 높은 점수부터 싣는 방식은 비교 기준으로만 남긴다. 기존 정책을 즉시 대체하지 않는다.

세 가지 중요한 구분이 있다.

- **[확립: 조건부 정리]** 고정 자원 재고를 다루는 온라인 packing/네트워크 수익관리에서 bid-price, dual mirror descent(DMD)는 강한 이론적 근거가 있다. 그러나 bid-price 자체는 일반적으로 최적이 아니며, 충분히 큰 용량 또는 특정 입력 조건 등이 필요하다. Talluri & van Ryzin(1998), Balseiro et al.(2020, 2022 온라인 출판): https://doi.org/10.1287/mnsc.44.11.1577 ; https://proceedings.mlr.press/v119/balseiro20a.html ; https://doi.org/10.1287/opre.2021.2242
- **[확립: 조건부 정리]** 재사용 자원과 상호보완적 정수 묶음은 서로 다른 문제다. 재사용 자원의 약 63.2% 경쟁비를 조립 묶음의 경쟁비로 읽으면 안 된다. 정수 hypergraph matching에는 묶음 크기에 의존하는 근본적 한계가 있다. Goyal, Iyengar & Udwani(2025), Tröbst & Udwani(2024): https://doi.org/10.1287/opre.2021.0695 ; https://arxiv.org/abs/2402.08775
- **[제안: 미검증]** TAKT에는 (1) 조립 의존성을 반영한 묶음 가치 평가기, (2) 차량 위치·시간·도크·재고 제약이 반영된 실행 가능 계획 생성기, (3) 자원 희소성 가격, (4) 서비스 부족 보정, (5) 법규 및 정수 실행 가능성 검사를 결합한다. 공정성은 자원 소비량의 동일화가 아니라 공장별 수요 대비 서비스 부족 및 기아 방지로 정의한다. 이 설계는 위 연구들을 TAKT에 맞추어 합성한 연구 가설이지 발표된 하나의 알고리즘이 아니다.

동일한 자동차 인바운드 공장 네트워크, 30초 틱, 8.6일 유한 기간, 비용 장부, 조립 상호보완성, 위치가 변하는 재사용 트럭, 공정성 제약까지 모두 충족하면서 입증된 경쟁비나 절감률: **not found**. 0.632라는 수를 비용 36.8% 절감이나 OTIF 63.2% 보장으로 해석하지 않는다.

### 0.1 조사 범위와 근거 등급

- [확립] 문헌의 명시적 수학적 결과 또는 출판사·저자·공식 데이터 제공자의 명시적 기술. 정리는 반드시 가정과 함께 인용한다.
- [문헌 실험] 특정 데이터와 조건의 관측치. 다른 판에서 동일한 효과를 뜻하지 않는다.
- [통상/설계 선택] 실무적으로 사용할 수 있는 모델링·구현 방법. 보편적 최적성을 주장하지 않는다.
- [제안] 본 보고서의 수식, 반례, 시험 임계값, 알고리즘 조합. 외부 문헌의 실측값이 아니다.
- [내부 잠정] 사용자 질문 및 프로젝트 첨부 자료 00-PROJECT-BRIEF.md(2026-11-28, 6–24행). 외부 공개 URL 없음: not found. 원 코드와 실험 원시 로그는 이번 조사에서 직접 실행·검증하지 않았다.

검색 범위: online linear programming, packing/covering, bid-price control, dual mirror descent, regularized allocation, group-fair combinatorial optimization, online hypergraph matching, reusable resources, mirror backpressure, assemble-to-order, dynamic assignment 및 동적 VRP 공개 벤치마크. 학회 논문 전문, 공개 저자 원고, 출판사 초록/서지, 공식 코드 및 데이터 페이지를 확인했다. 모든 유료 원문의 전문을 확보한 것은 아니다. 일부 PDF 페이지 화면 조회 실패로 해당 부분은 텍스트 추출본에 근거한다. 아래 명시적인 URL은 원문 추적용이다. 문헌을 재실행한 결과가 아니라 문헌 조사와 신규 시험 설계다.

## 1. (a) 의사결정의 운영적 정의

### 1.1 TAKT의 목적과 정보 경계

[내부 잠정] 판은 허브, 상류 부품 공장, 조립 공장, 트럭 및 도크를 포함한다. EU-LEIPZIG는 24,780틱, 틱당 30초, 약 8.6일이다. 다른 판은 Leipzig/Regensburg 계열, Mladá Boleslav, Mikawa, Asan, Spartanburg를 모델링한다. 배치는 수요가 있고 라인이 가용하며 모든 필수 부품이 존재할 때 시작한다. 재고는 (공장, 품목) 수량으로 관리되며 재고 입고 뒤 물리적 lot 식별을 가정할 수 없다. 출처: 사용자 질문 및 00-PROJECT-BRIEF.md 6–24행(비공개 첨부, 공개 URL not found). 공장명은 판의 모티브이지 실제 해당 공장의 운영 로그로 검증되었다는 의미가 아니다.

결정 시점 t는 트럭이 신규 작업을 받을 수 있거나, 작지 release·배송 완료·도크 변경·교통/차량 상태 등 기존 정책에서 배차를 재평가할 수 있는 이벤트 시점이다. 모든 틱마다 전체 경로를 다시 풀 필요는 없다. 단, 비교 실험 팔은 동일 이벤트/계산 예산을 사용한다. 기존 실행 중 약속은 원칙적으로 변경하지 않는다(제안).

| 기호 | 의미 | 단위 |
|---|---|---|
| H | 실행 종료 틱 | tick |
| t | 현재 물리 시간 | tick |
| e | 의사결정 이벤트 순번 | event |
| p, i, j, v, d | 공장, 품목, 작지, 트럭, 도크 | ID |
| I_{pi}(t) | 공장 p에서 사용 가능한 품목 i의 재고 | 부품 수 |
| R_{pi}(t,s) | 시각 s까지 도착하는 것으로 현재 확인/예측되는 입고 수량 | 부품 수 |
| b_{ij} | 작지 j의 한 배치에 필요한 품목 i 수량 | 부품/배치 |
| r_j,d_j,q_j,C_j | 작지 release, due, 주문 수량, 완료 시각 | tick, tick, 제품 수, tick |
| X_v(t) | 위치, 적재, 목적지, 작업 약속, 운전/휴식 시계 등의 트럭 상태 | 구조체 |
| S_t | 전체 관측 상태 | 구조체 |
| F_t | 현재까지 합법적으로 관측한 정보의 시그마 대수 | 정보 집합 |
| A(S_t) | 현재 실행 가능한 배차 계획(묶음) 집합 | 유한 집합 |
| a_t | 실제 선택한 계획 | 이산 변수 |
| ω | 미래 외생 수요·교통·고장 등 불확실성 | 시나리오 |

온라인 정책의 정확한 정보 조건:

$$
a_t=\pi(S_t),\qquad a_t\in\mathcal A(S_t),\qquad a_t\text{는 }\mathcal F_t\text{-가측}.
$$

F_t에 현재 확정된 생산계획, 이미 알려진 미래 due/release, 계약된 운송 일정은 포함 가능하다. 반면 시뮬레이터의 숨겨진 미래 난수, 고장 실제 시각, 미공개 작지 release, 실제 미래 주행시간, 미래 최적 배차의 출력은 포함하지 않는다. 수요 예측 분포는 별도로 동결한 추정 모델에서 취한다. 알려진 계획과 미래 난수는 구별한다. 같은 입력에 대한 사후 최적화(offline oracle)는 오직 비교 기준이며 온라인 정책에 유출하면 안 된다.

이 구별은 문헌에서 요청의 보상·자원소비를 도착 때 알되 이후 요청은 아직 모르는 모형과 일치한다(Balseiro et al., The Best of Many Worlds, 원문 §1–2, https://arxiv.org/abs/2011.10124). 다만 우리의 결정 집합과 보상은 상태에 의존한다는 차이가 있다.

### 1.2 배차 묶음의 정의

하나의 후보 a는 트럭 ID, 출발 시각, 출발/도착 위치, 순서가 있는 방문·상하차, 품목별 수량, 예상 도착/완료 시간, 휴식, 예약된 도크를 가진다. wait/hold(신규 출발 보류), 기존 계획 유지, 허용된 빈차 이동도 후보로 포함한다. 여러 트럭의 동시 협력으로 한 배치를 완성하는 경우 a는 단일 투어가 아니라 여러 투어를 함께 묶은 계획일 수 있다. 그렇지 않으면 상호보완성이 후보 집합 바깥으로 밀려난다.

하드 제약은 차량 중복 배정 금지, 물량 보존, 적재/중량 제한, 상차 재고, 납품 가능 품목, 도크 시간, 노선, 운전/휴식 및 기타 시뮬레이터의 합법적 운행 규칙이다. 사용자의 기존 규칙을 그대로 적용하고 실제 법률과의 적합성은 별도 검증 대상이다. 공정성 승수를 높여도 이 조건을 우회할 수 없다. 법규 상수는 이번 질문의 조사 범위가 아니므로 외부 검증값 not found.

### 1.3 조립은 Leontief형 상호보완성이 있다

[제안: BOM 수량에서 직접 유도] 한 제품의 단일 배치 유형, 공유 재고 경쟁 없음, 공정 가용성과 수요가 따로 제한된 경우, 해당 공장의 잠재 완성 가능 배치 수는 다음과 같다.

$$
M_j(I)=\min_{i:b_{ij}>0}\left\lfloor\frac{I_{p(j)i}}{b_{ij}}\right\rfloor.
$$

납품 벡터 y에 의해 증가하는 배치 수는 다음이다.

$$
\Delta M_j(y\mid I)=M_j(I+y)-M_j(I).
$$

예: 한 배치에 A 1개, B 1개가 필요하고 현재 둘 다 0개이다. A만 납품하면 0배치, B만 납품해도 0배치, A와 B를 함께 납품하면 1배치다. 동일한 상태에서 두 납품의 개별 가치 합은 0이나 결합 가치는 양수일 수 있다. 이는 diminishing returns를 갖는 submodular set function의 정의를 위반하는 간단한 구성 반례다. 따라서 전체 조립 목적에 submodular greedy 보장을 바로 붙이지 않는다. 또한 이 식은 설비 속도, 다른 작지와의 재고 경쟁, 운송 도착 시각, 생산 완료 시각을 아직 반영하지 않았다.

복수 작지의 동시 배치 가능량은 공유 재고를 이중 배분하지 않도록 다음과 같은 정수 문제로 계산할 수 있다.

$$
\max_{n\in\mathbb Z_+^{|\mathcal J|}}\ \sum_{j\in\mathcal J}w_j n_j,\qquad
\sum_{j:p(j)=p} b_{ij} n_j\le I_{pi}+\sum_a y_{api},\qquad 0\le n_j\le D_j .
$$

여기서 n_j는 할당한 배치 수, D_j는 현재 계획 기간의 잔여 수요 배치 수, w_j는 배치당 잠정 서비스 가치(비용 단위/배치), y_{api}는 후보에 의해 실제로 입고 가능한 수량이다. 시간에 따라 소비·입고가 엇갈리면 위 재고 제약을 시간별로 작성해야 한다.

[확립] ATO(assemble-to-order) 연구는 품목 단위가 아닌 주문 단위 충족률과 공동 부품 배분의 중요성을 뒷받침한다. Song(1998), Operations Research 46(6):831–845는 복합 Poisson 수요·일정 보충 lead time 아래 주문 충족률을 다룬다(https://doi.org/10.1287/opre.46.6.831). Akçay & Xu(2004), Management Science 50(1):99–116은 다품목·다제품 ATO의 배분 문제를 다차원 배낭 문제로 정식화하며 NP-hard임을 보인다(https://doi.org/10.1287/mnsc.1030.0167). Lu, Song & Yao(2003), Operations Research 51(2):292–308은 lead time 변동 및 선행 수요 정보의 효과를 분석한다(https://doi.org/10.1287/opre.51.2.292.12781). 이 결과들은 ATO의 정식화 근거이며, 우리 엔진의 모든 상류·하류 동역학에 대한 최적성 정리는 아니다.

## 2. 비용 장부 및 공정성: 목표를 먼저 고정해야 한다

### 2.1 유한기간 비용 장부

사용자가 제시한 현행 장부를 수식화한다. 비용 단위를 CU로 부르며 실제 화폐 단위나 계수는 미확인이다.

$$
C_{\rm idle}(\pi)=\sum_{t=0}^{H-1}\sum_p c_p^{\rm idle} B_p(t;\pi)
$$

B_p(t)는 수요가 있고 자재 부족 때문에 생산을 시작하지 못해 정지 비용이 부과되는 틱의 지시변수, c_p^{idle}은 CU/tick이다. 라인 점유/정비/비가동과 자재 부족을 혼동하지 않도록 기존 엔진의 판정 로직을 그대로 계측한다.

$$
C_{\rm late,closed}(\pi)=\sum_{j:C_j\le H} u_jq_j[C_j-d_j]_+,
\qquad [z]_+=\max(z,0).
$$

u_j는 CU/(제품·tick), q_j는 작지 전체 수량이다. 미완료 C_j=+∞로 정의한다. 기존 총비용은 정지+지각+운송(임금·연료·감가·기타 기존 항목)+재고 보유 등의 동일한 장부를 사용한다. H 시점 완료 포함 여부 및 tick 경계는 엔진의 실제 명세와 일치시키고 모든 팔에 고정한다.

[제안: 평가 누락의 대수적 보정] 현행 지각 비용은 미완료 작지가 H에서 사라지는 효과가 있다. 기존 장부를 지우지 말고 누적 지각 노출을 병기한다.

$$
C_{\rm late,accrued}(H)=
\sum_{j:r_j\le H}u_jq_j[\min(C_j,H)-d_j]_+.
$$

$$
C_{\rm late,accrued}=C_{\rm late,closed}+
\sum_{j:r_j\le H<C_j}u_jq_j[H-d_j]_+ .
$$

이 항등식은 release≤due, 동일한 경계 처리, 전량 완료 시 비용 부과라는 사용자 정의에서 유도했다. 부분 완료 수량에 따라 벌금을 줄이는 별도 계약은 포함하지 않는다. 이는 실행 종료까지 발생한 비용을 기록하는 것이지, 종료 뒤 완료 시각이나 미래 지각 비용을 안다는 뜻이 아니다. 장기적 비용에는 잔여 작지·운송/재고의 별도 terminal value 또는 모든 팔에 동일한 종료 후 drain 정책이 필요할 수 있다. 해당 업종에 통용되는 terminal penalty 수치: not found.

반례(구성 예): H=10, due=5, q=1, u=1. 정책 A가 틱 9에 완료하면 기존/보정 비용 모두 4. 정책 B가 종료까지 미완료면 기존 0, 보정 5. A가 비용과 서비스 모두 더 합리적인지 판단할 때 기존 지각 항목만 보면 방향이 뒤집힌다. 이 예의 수치는 실제 물류 측정값이 아니다. 또 둘 다 지각이므로 이 작지 하나의 OTIF는 둘 모두 0이다. 전체 판에서 다른 주문의 정시율이 개선될 수는 있다.

이 보정된 장부와 현행 장부를 별도 열로 평가한다. 비용 계산식을 바꾸면서 동시에 배차 정책을 바꾸면 효과 식별이 어려워지므로 회계 보정의 채택은 별도 의사결정으로 남긴다. 정지+지각은 사용자 정의의 합산 비용이며 실제 손실이 중복 계상되지 않는지는 이번 조사에서 확인되지 않았다(not found). 원 자료: 사용자 질문 및 00-PROJECT-BRIEF.md 11–24행(공개 URL not found).

### 2.2 공정성 지표의 운영적 선택

공정성을 공장마다 동일한 트럭 수로 나누는 것으로 정의하면 크기, 수요, 상류 기여와 병목 차이를 무시한다. 여기서는 서비스 결과를 기준으로 한다(제안).

정시 대상 집합 D_p={j: p(j)=p, 0≤d_j≤H, 사전 고정된 평가 코호트의 작지}. 기존 OTIF는 주문 수 기준으로 다음과 같다.

$$
O_p= \frac{\sum_{j\in D_p}\mathbf 1[C_j\le d_j]}{|D_p|},\qquad
O_{\rm all}=\frac{\sum_p\sum_{j\in D_p}\mathbf 1[C_j\le d_j]}{\sum_p|D_p|}.
$$

분모 0은 NA로 제외한다. 모든 정책에 동일한 외생 작지 코호트를 사용한다. 상류·하류 작지가 정책에 의해 새로 생성되는 구조라면 사전 확정한 외생 고객 주문 또는 동일 기준 작지 코호트로 주 분석을 하고, 정책 의존 분모는 별도 표시한다. OTIF는 늦게 닫혔거나 미완료인 주문을 정시 성공으로 세지 않는다. 수량 가중 정시율은 보조 지표이며 기존 정시율과 섞지 않는다.

| 공정성 후보 | 식/정의 | 선택 및 한계 |
|---|---|---|
| 공장별 최소 정시율 | min_{p: D_p≠∅} O_p | 주 보조 지표; 작은 분모의 변동과 구조적으로 달성 불가능한 목표에 민감 |
| 목표 대비 서비스 부족 | v_p=[τ_p |D_p|−∑_{j∈D_p}1(C_j≤d_j)]_+ | 주문 수 단위; τ_p∈[0,1]은 사전에 승인한 목표 |
| 평균 정지 노출률 | sum_t B_p(t) / sum_t E_p(t) | E_p: 정지 여부와 독립적으로 정의한 수요·라인 가용 틱; 분모 0은 NA |
| 기아/장기 기다림 | 요청 release부터 적법한 첫 서비스까지의 최대 및 p95 경과 틱, 종료 미서비스는 censored | 외진/소규모 공장 방치 확인; 미완료 제외 금지 |
| 트럭 workload equity | 운전·업무시간 분포, 최대 업무량 | 별도 기사/법규 문제; 공장 서비스 fairness의 대용이 아님 |
| 비율 공정성 | sum_p α_p log(ε+O_p), ε>0 | 선택적 민감도 분석; 임의 ε에 의존하며 hard minimum을 보장하지 않음 |

목표 정시율 τ_p 또는 허용 정지 노출은 실제 계약/SLA가 있으면 그 값을 쓴다. 없으면 학습 시드에서 현재 기준판의 서비스 수준을 기반으로 연구용 목표를 사전 등록하고, 운영 계약이라고 부르지 않는다. 목표가 모든 판에서 실행 가능하다는 실측 근거: not found.

[문헌] Balseiro, Lu & Mirrokni(2021 ICML, 2025 M&SOM)은 총자원 사용량의 정규화를 통해 효율과 max-min fairness 등을 함께 다룬다(https://proceedings.mlr.press/v139/balseiro21a.html ; https://doi.org/10.1287/msom.2022.0212). Matl, Hartl & Vidal(2018), Transportation Science 52(2):239–260은 VRP 작업부하 균등화의 비단조 목적이 불필요하게 긴 투어를 유도할 수 있음을 보였다(https://doi.org/10.1287/trsc.2017.0744). 이를 참고하되 우리는 서비스 부족에 대한 단조 개선을 지향하고, 의도적으로 잘 되는 공장의 서비스를 떨어뜨려 차이를 줄이는 방식은 금지한다.

## 3. (b) 표준 방법 및 수학적 보장

### 3.1 Offline packing LP와 bid-price의 기원

[표준 정식화: 본 보고서 기호로 재구성] 요청 e=1,...,N마다 선택 가능한 실행 후보 a∈A_e가 있다. 보상 v_{ea}≥0, 자원 사용량 A_{rea}≥0, 총 자원 B_r, 선택 변수 x_{ea}∈[0,1]이다. 선택하지 않는 행동을 포함한다.

$$
P=\max_x\sum_e\sum_{a\in A_e}v_{ea}x_{ea}
$$
$$
\sum_e\sum_a A_{rea}x_{ea}\le B_r\quad(\forall r),\qquad
\sum_a x_{ea}\le1\quad(\forall e),\qquad x_{ea}\ge0.
$$

쌍대 문제는 다음이다.

$$
D=\min_{\lambda,\nu\ge0}\left(\sum_r B_r\lambda_r+\sum_e\nu_e\right)
$$
$$
\nu_e+\sum_r A_{rea}\lambda_r\ge v_{ea}\quad(\forall e,a).
$$

상태 독립 고정 요청과 자원이라면 약한 쌍대성으로 D≥P이며, 해당 유한 LP가 실행 가능하고 유계이면 강한 쌍대성이 성립한다. λ_r는 CU/자원 단위, ν_e는 CU이다. 정수 원문제에는 x∈{0,1}을 사용한다. LP는 정수 최적 보상의 상계이지 곧바로 실행 가능한 배차는 아니다.

쌍대 가격으로 조정한 보상:

$$
a_e^*=\arg\max_{a\in A_e}\left\{v_{ea}-\sum_r\lambda_r A_{rea}\right\}.
$$

값이 양수이고 실제 잔여 자원 제약을 만족하면 선택하고 아니면 hold. 위 식의 도출 근거는 Niv Buchbinder & Joseph (Seffi) Naor(2009), Online Primal-Dual Algorithms for Covering and Packing, Mathematics of Operations Research 34(2):270–286, https://doi.org/10.1287/moor.1080.0363 및 Talluri & van Ryzin(1998), Management Science 44:1577–1593, https://doi.org/10.1287/mnsc.44.11.1577 이다.

[주의] 우리 문제에서는 a를 선택하면 이후 상태, 후보, 가용 트럭 위치, 정지 위험 및 가치가 바뀐다. 위처럼 모든 e에 대한 v와 A를 독립적으로 미리 고정하는 것은 완전한 동적 원문제가 아니라 제한된 planning relaxation이다. 중복 작지 및 중복 비용 절감의 경우 선형 목적 합이 실제 장부와 일치하지 않는다. 따라서 surrogate LP의 D를 검증 없이 전체 TAKT의 실제 총비용 하계 또는 보상의 상계라고 부르면 안 된다.

### 3.2 고정/재계산 bid-price

Talluri & van Ryzin(1998), 위 논문(출판사 원문 초록 https://pubsonline.informs.org/doi/abs/10.1287/mnsc.44.11.1577?journalCode=mnsc ; 저자 소속 기관 https://business.columbia.edu/faculty/research/analysis-bid-price-controls-network-revenue-management)은 여러 자원을 사용하는 상품에 대해 보상이 필요한 자원 가격의 합을 넘는지 판정한다. 일반 최적성은 부정되고, 적절한 가격과 대규모 용량/판매량에서는 점근적 최적성이 성립한다. 따라서 항공편의 좌석처럼 소모되는 자원에 대한 모델과 다일간 트럭 순환은 구별한다.

실무 후보로는 초기 예상 수요를 넣어 정적 LP를 풀고 λ를 얻는 방법, 또는 rolling horizon마다 잔여 용량과 알려진 미래 작업으로 LP를 재계산하여 λ를 갱신하는 방법이 있다. 초기 가격을 얻은 후 매 이벤트마다 전체 MILP를 풀 필요는 없다(제안). 비용 단위 및 품목 수량, 도크 시간의 스케일을 보존한다. 가격을 0으로 두는 팔을 반드시 남겨 가격 자체의 추가 효과를 분리한다.

Shipra Agrawal, Zizhuo Wang & Yinyu Ye(2014), A Dynamic Near-Optimal Algorithm for Online Linear Programming, Operations Research 62(4):876–890, https://doi.org/10.1287/opre.2014.1289 ; 저자 원고 https://web.stanford.edu/~yyye/ORonlinelp_final.pdf 는 관측된 이전 열에서 가격을 학습하고 기하급수적 시점에 갱신한다. 무작위 순열(random permutation), A 계수의 정규화 및 충분한 자원 용량 조건에서 1−O(ε)의 경쟁 성능을 얻는다. 원고 정리 1의 충분조건은

$$
B_{\min}=\min_r B_r\ \ge\ \Omega\left(\frac{m\log(N/\epsilon)}{\epsilon^2}\right).
$$

m은 자원 제약 수, N은 요청 수, ε는 정확도 파라미터, B는 각 요청의 최대 자원 사용량을 기준으로 스케일한 용량이다. 다중 선택의 원고 정리 3은 로그 항에 후보 수 k를 포함한다. 절대 B=트럭 수 또는 총 tick 수를 무조건 대입하는 것은 잘못이다. 상수와 실제 최소 정규화 용량이 확인되지 않았으므로 TAKT의 90% 또는 95% 보장을 주장할 수 없다.

### 3.3 Dual mirror descent: 빠른 가격 업데이트

Balseiro, Lu & Mirrokni(2020), ICML, PMLR 119:613–628, https://proceedings.mlr.press/v119/balseiro20a.html 및 같은 저자들의 The Best of Many Worlds: Dual Mirror Descent for Online Allocation Problems, Operations Research, 2022 online publication, https://doi.org/10.1287/opre.2021.2242 ; 공개 저자 원문 https://arxiv.org/abs/2011.10124.

[표준 모형을 본 기호로 재표기] 한 이벤트의 보상 f_e(x), 자원소비 벡터 b_e(x), 고정 총예산 B=Nρ. 목표 max sum_e f_e(x_e) subject to sum_e b_e(x_e)≤Nρ.

$$
\tilde x_e\in\arg\max_{x\in X_e}\{f_e(x)-\lambda_e^\top b_e(x)\},
\qquad
g_e=\rho-b_e(\tilde x_e).
$$

실제 용량이 부족하면 실행하지 않고 void 행동으로 처리한다. Bregman divergence를 쓰는 가격 갱신은

$$
\lambda_{e+1}=\arg\min_{\lambda\ge0}
\left\{\eta_e\langle g_e,\lambda\rangle+D_h(\lambda,\lambda_e)\right\},
$$
$$
D_h(u,v)=h(u)-h(v)-\nabla h(v)^\top(u-v).
$$

h=½||λ||²이면 다음 투영 갱신으로 단순화된다.

$$
\lambda_{r,e+1}=[\lambda_{r,e}+\eta_e(b_{re}(\tilde x_e)-\rho_r)]_+.
$$

소비가 계획보다 크면 가격 상승, 작으면 하락. 이 부호가 올바르다. λ는 자원 단위당 CU, b와 ρ는 자원 수량/이벤트이며 η는 두 차원의 환산을 포함한다. 실무 구현에서는 b와 ρ를 같은 자원별 참조 스케일로 정규화한 후 학습률을 설정하고 원 단위로 환산한다. 원 논문의 갱신은 최적 응답 및 잔여 용량 처리까지 함께 고려하므로 실제 소비로 단순 치환하거나 cap을 추가한 우리의 변형에 그 정리를 직접 붙이지 않는다.

[확립: 가정 한정] i.i.d. 요청과 유계 보상/소비, 고정된 자원 예산이 기간에 비례해 확대되는 조건에서 기대 총 regret O(√N), 평균 regret O(1/√N). 후속 원고의 adversarial 모델은 소비/예산 비율에 의존하는 보장을 제공한다. 동일 원고 §4 정리 2의 α*는

$$
\alpha^*=\max\left\{1,\sup_{(f,b,X)\in\mathcal S}\sup_{r,x\in X}\frac{b_r(x)}{\rho_r}\right\}.
$$

α*-competitive라는 저자 표현은 보상 최대화에서 점근적으로 OPT/α* 규모를 뜻하며 유한기간 잔여항이 있다. 보상과 소비가 무관할 수 있는 일반 모형에서 데이터와 무관한 고정 양의 보장은 일반적으로 불가능하다. 원문의 α* 조건·비교 기준이 적용되어야 한다(https://arxiv.org/abs/2011.10124). 30초 틱을 N으로 사용해 √N이 크다고 해서 regret 비율이 자동으로 작아지지 않는다. 요청/결정 수와 유효 독립 표본 수가 중요하다.

### 3.4 공정성: regularizer와 하한 제약을 구분

Balseiro, Lu & Mirrokni(2021), Regularized Online Allocation Problems: Fairness and Beyond, ICML, PMLR 139:630–639, https://proceedings.mlr.press/v139/balseiro21a.html ; 전문 https://proceedings.mlr.press/v139/balseiro21a/balseiro21a.pdf ; 확장 저널판 2025, Manufacturing & Service Operations Management 27(3):720–735, https://doi.org/10.1287/msom.2022.0212.

논문 모형을 간추려 기호를 재정의하면

$$
\max_{x_e\in X_e}\sum_{e=1}^N f_e(x_e)+N R\left(\frac1N\sum_{e=1}^N b_e(x_e)\right),
\qquad \sum_e b_e(x_e)\le N\rho.
$$

R은 총 자원 소비의 평균에 대한 concave regularizer. 예를 들어 R(z)=κ min_r(z_r/ρ_r), ρ_r>0, κ≥0. 이 함수는 자원 사용의 최소 비율을 올리는 목적이지 우리 공장의 납기 이행률 하한은 아니다. 제약 z≤ρ에 대한 표준 분리 후 쌍대의 한 형태는

$$
D(\mu)=\sum_e\max_{x\in X_e}\{f_e(x)-\mu^\top b_e(x)\}
+N\max_{z\le\rho}\{R(z)+\mu^\top z\}.
$$

각 이벤트에서 최적 응답과 목표 z_e를 구한 뒤 쌍대 subgradient z_e−b_e(\tilde x_e)로 갱신한다. μ는 regularizer의 효과로 음수가 될 수 있으므로 무조건 μ≥0으로 투영하는 알고리즘은 원문과 동일하지 않다. 적정한 dual feasible set 및 weighted norm을 사용한다. ICML 정리 1은 상수 C1,C2,C3가 해당 가정에서 정해질 때 Regret≤C1+C2ηN+C3/η 형태를 제공한다. η=Θ(N^{-1/2})이면 총 regret O(√N)이다. 출처: 위 PDF §3–4. 기대 regret는 모든 공장이 매번 목표 OTIF를 만족함을 의미하지 않는다.

**TAKT 공장별 서비스 하한을 적용하는 별도 설계**:

고정된 비교 기간에 요청별 보상 v와 공장별 완료 기여 s_{pe}(a)를 얻을 수 있다고 가정하는 planning relaxation에서 다음 목표를 둔다.

$$
\max_a\sum_e v_e(a_e),\quad
\sum_e b_{re}(a_e)\le B_r,\quad
\sum_e s_{pe}(a_e)\ge L_p.
$$

L_p=τ_p D_p^{plan}은 목표 정시 완료 주문 수, D_p^{plan}은 현재까지 알려졌거나 사전에 추정된 대상 주문 수. s_p는 중복 없는 정시 완료 기여(주문 수 또는 사전에 약속한 정규화 서비스 단위)이다. 최대화의 Lagrangian은

$$
\mathcal L=\sum_e v_e
-\sum_r\lambda_r(\sum_e b_{re}-B_r)
+\sum_p\theta_p(\sum_e s_{pe}-L_p),\quad \lambda,\theta\ge0.
$$

따라서 가격 조정 점수는

$$
v_e(a)-\lambda^\top b_e(a)+\theta^\top s_e(a).
$$

하한 부족분은 반대로 θ를 상승시켜야 한다. 이벤트별 계획 목표 ℓ_{pe}를 사용하면 ∑_eℓ_{pe}=L_p에 대응하는 이산 갱신은

$$
\theta_{p,e+1}=[\theta_{p,e}+\eta_p(\ell_{pe}-s_{pe})]_+.
$$

이는 제약 위반을 낮추기 위한 제안이며 θ의 안정화/상한, 남은 기간, 서비스 기여 지연을 별도로 처리한다. 단일 공장에 대한 지나친 가산과 이중 주문 보상을 금지한다.

실제 서비스 피드백은 주문 due를 지날 때까지 지연될 수 있다. 실현된 정시 성공을 예측치와 별도로 저장한다. 계획 점수에는 현재 상태에서의 반사실적 예상 정시 완료 증가량을 사용할 수 있지만, 실제 θ 업데이트와 종결 평가에는 관측된 결과 또는 고정 cohort의 부족 채무를 사용한다. 추천 구현은 일정 평가 창에서 확정된 due cohort를 한 번씩 처리하고, 목표를 τ_p 곱으로 누적하며, 실현값을 한 번 차감하는 것이다. 시간당 모든 미완료 주문을 계속 합산하여 같은 채무를 중복 증가시키지 않는다. Hard SLA를 정말 보장하려면 robust feasibility 및 구체적인 예약/안전망이 추가되어야 한다.

[확립: 조건부] Golrezaei, Niazadeh, Patel & Susan(2024), Online Combinatorial Optimization with Group Fairness Constraints, IJCAI-24:394–402, https://doi.org/10.24963/ijcai.2024/44 ; 공개 전문 https://ijcai.org/proceedings/2024/0044.pdf 는 discrete 조합 선택에 group fairness를 부여하는 max-min 게임의 온라인 primal-dual 구조를 제시한다. 정리 1의 전제는 문제 실행 가능성과 γ-approximate no-regret oracle 및 OLO oracle이다. 조건부 기대함수, 완화량 δ와 근사율 γ 아래 평균 fairness 하한은 γτ_p에서 δ f_max 및 regret 관련 항을 뺀 수준이다. 이 결과는 ex-ante 평균 제약이지 매 시점 hard guarantee가 아니다. 논문은 submodular/shortest-path 등 특정 oracle을 다루며 Leontief형 조립 가치의 근사율 γ가 자동으로 얻어지지 않는다.

### 3.5 조립 묶음의 경쟁비: hypergraph matching과 한계

Tröbst & Udwani(2024), Almost Tight Bounds for Online Hypergraph Matching, Operations Research Letters 55, article 107143, https://doi.org/10.1016/j.orl.2024.107143 ; 공개 원문 https://arxiv.org/abs/2402.08775.

[확립] k개의 정점(자원)을 모두 사용하는 hyperedge가 적대적 순서로 도착한다. 정수 matching은 서로 겹치지 않는 hyperedge 수를 최대화한다. 무가중 정수 greedy의 경쟁비 1/k. 모든 무작위 알고리즘에 대해 (2+o(1))/k보다 좋은 일반 보장은 불가능하다(큰 k에 대한 상계). 분수 할당을 허용하면 (1−o(1))/ln(k)의 보장 및 (1+o(1))/ln(k) 상계가 제시된다. 분수 가중 버전의 free-disposal 가정은 또 별도다.

구성적 해석: k=2,3,5,10이면 무가중 정수 greedy의 1/k는 각각 50%, 33.3%, 20%, 10%이다. 이는 문헌 공식에서 직접 계산한 예이지 자동차 실험 결과가 아니다. 또한 k는 한 묶음이 소비하는 수학적 정점 수이지 기계적으로 BOM 품목 개수나 트럭 적재 품목 개수로 정할 수 없다. 시간 슬롯까지 포함하면 모델링에 따라 k가 달라진다. 분수 결과를 정수 배차에 반올림하면 충돌과 전체 조립 실패가 발생할 수 있다.

또 다른 한계(본 보고서의 구성적 반례): 하나의 소모성 자원만 있고 첫 요청 가치 1을 즉시 승인/거절해야 한다. 거절 뒤 요청이 종료되면 OPT=1 대비 0이고, 승인 뒤 가치 M≫1인 두 번째 요청이 오면 비율=1/M이다. 결정론적 알고리즘에는 값 범위 등 추가 제한 없이 양의 상수 경쟁비가 없음을 보인다. 이 반례는 무작위 알고리즘의 동일 상계를 증명하는 것은 아니다. 따라서 일반 가중 배차에 1/k나 1−1/e를 기계적으로 옮길 수 없다.

### 3.6 1−1/e의 정확한 맥락: AdWords와 재사용 자원

Aranyak Mehta, Amin Saberi, Umesh Vazirani & Vijay Vazirani(2007), AdWords and Generalized Online Matching, Journal of the ACM 54(5), article 22, https://doi.org/10.1145/1284320.1284321 ; 저자 원문 https://people.eecs.berkeley.edu/~vazirani/pubs/adwords.pdf.

광고 예산 B_i 대비 개별 bid b_{ie}가 작은 모형에서 지출 비율 u_i∈[0,1]에 따라 보상을 조정한다. 대표적인 MSVV 형태는 b_{ie}(1−exp(u_i−1))을 최대화하는 할당이다. u_i=0에서는 약 0.632 b, u_i→1에서는 0으로 간다. 이 선택은 잔여 예산이 적은 자원에 페널티를 준다. [확립] 적대적 요청 순서에서도 작은 bid/예산 비율 조건의 최적 경쟁비 1−1/e≈0.632. 출처: 위 원문 §1–2. 일반 가중 packing, 상호보완 BOM, 위치가 바뀌는 재사용 트럭은 이 모형이 아니다.

Vineet Goyal, Garud Iyengar & Rajan Udwani(2025), Asymptotically Optimal Competitive Ratio for Online Allocation of Reusable Resources, Operations Research 73(4):1897–1915, https://doi.org/10.1287/opre.2021.0695 ; 공개 원문 https://arxiv.org/abs/2002.02430.

[확립] 자원은 일정 기간 사용된 뒤 원래 자원 풀로 복귀한다. 요청 순서는 적대적일 수 있고 사용기간은 자원별 알려진 분포에서 독립 추출된다. 원문 정리 1의 Sample G-ALG는 최소 시작 용량 c_min이 큰 reusable matching에서

$$
{\rm CR}\ge 1-1/e-\delta,\qquad
\delta=O(\sqrt{\log(c_{\min})/c_{\min}}).
$$

기존 greedy의 0.5 보장과 점근적 0.632가 비교된다. 저자들의 fluid guide와 rank 기반 아이디어는 자원 재사용 가능성을 반영한다. multi-unit assortment 일반화에도 해당 조건이 따로 있으며 모든 부품이 동시에 필요하다는 조립 수요로 동일시하지 않는다.

우리 트럭의 복귀는 동일 타입 풀의 독립적인 임대 반환이 아니라, 다른 공장 위치·도크 대기·적재 상태·기사 시계·다른 트럭의 간섭을 가진다. 최소 시작 용량은 전체 차량 29 또는 40이 아니라 동질 자원 타입별 가용 용량일 수 있다. 정규화된 타입별 값 및 δ의 실용 상수: not found. 따라서 이 보장은 현재 TAKT에 이전할 수 없다.

### 3.7 위치가 변하는 재사용 트럭: mirror backpressure와 동적 할당

Yash Kanoria & Pengyu Qian(2023 온라인 출판, 2024 권호), Blind Dynamic Resource Allocation in Closed Networks via Mirror Backpressure, Management Science 70(8):5445–5462, https://doi.org/10.1287/mnsc.2023.4934 ; 공개 원문 https://arxiv.org/abs/1903.02764.

[확립: 조건부] 고정 K개의 공급 단위가 네트워크 노드 사이를 순환하고, 고객 처리로 자원이 출발 노드에서 도착 노드로 재배치된다. 정리의 손실은 적절한 연결성 및 입력 조건에서 고객당

$$
O(K/N+1/K+\sqrt{\zeta K})
$$

이다. N은 도착 고객 수, ζ는 고객 도착당 수요 변동 규모이다(원 논문은 η로 표기). 비교 대상은 도착률을 아는 최적 정책이다. 정상 입력이면 마지막 항이 사라진다. 기본 예시는 즉시 재배치이며 실제 운송에 적용할 때는 transit 상태가 필요하다. 이 결과는 24,780틱을 N으로 넣어 얻는 TAKT의 비용률이 아니다.

Michael Z. Spivey & Warren B. Powell(2004), The Dynamic Assignment Problem, Transportation Science 38(4):399–419, https://doi.org/10.1287/trsc.1030.0073 는 차량/컨테이너/기사의 시간적 동적 배분에 미래 가치와 계층적 속성 집약을 이용한다. Mathias A. Klapp, Alan L. Erera & Alejandro Toriello(2016 온라인 출판, 2018 권호), The One-Dimensional Dynamic Dispatch Waves Problem, Transportation Science 52(2):402–415, https://doi.org/10.1287/trsc.2016.0682 은 요청을 모아 출발할지, 보류할지, 어떤 묶음을 싣는지를 다룬다. 단일 차량·선형 지리 등의 가정이 있어 직접 이전은 곤란하다.

[제안] 위에서 착안하여 트럭의 위치별 가용 가치 V_l(t)를 추정한다. 동일 트럭의 기존 보류/계획 유지와 비교하여 다음 위치와 남은 적법 업무시간에 따른 continuation value를 계산한다. 단순 MBP형 보정의 예는 출발지 가용차량이 많으면 보너스, 도착지에 차가 많으면 페널티를 부여하는 방식이다. 이는 가용차량 분포의 가격 보정이며 재고나 총비용을 직접 의미하지 않는다. 다른 후보 평가에서 이미 장래 위치 가치를 계산했다면 중복 차감/가산하지 않는다.

## 4. TAKT에 제안하는 알고리즘: Bundle-aware rolling primal-dual dispatch (BPD)

### 4.1 반사실적 가치 평가

[제안] 내부 brief의 'do it vs hold' 축약 장부 차이를 계산하는 아이디어를 확장한다. 다음 W틱(또는 시간 이벤트까지)을 상태 복제 후 후보별 비교한다. 하나의 후보에 대한 비용을 C_W(a;ω)로 표기한다.

$$
\widehat v_t(a)=\frac1{M}\sum_{m=1}^M
\left[C_W(a_0;\omega_m)-C_W(a;\omega_m)
+\Phi(S^{a_0}_{t+W,m})-\Phi(S^a_{t+W,m})\right].
$$

a_0는 동일 의사결정 시점의 hold/기존 계획 유지, M은 예측 시나리오 수, Φ는 잔여 작지·재고·트럭 위치 등의 종료 상태에 대한 CU 비용 추정치다. Φ는 실측된 미래 난수/실제 미래 값을 쓰면 안 되며 훈련에서 동결한 모델 또는 보수적 proxy만 사용한다. Φ=0인 비교 팔을 둔다. W는 H−t를 넘지 않는다. C_W는 정지+발생 지각의 변화+증분 트럭 직접비+보유비이며 초기/후보 간 공통 고정비는 상쇄된다. C_W에 포함되지 않은 비용 항목은 최종 시뮬레이션 장부에서는 모두 포함한다.

이 식은 우리 정의에서 유도한 비교 모델이다. 외부 근거: 샘플 기반 기대 최적화의 일반 접근은 Kleywegt, Shapiro & Homem-de-Mello(2001), The Sample Average Approximation Method for Stochastic Discrete Optimization, SIAM Journal on Optimization 12(2):479–502, 공개 원문 https://www.im-uff.mat.br/puc-rio/disciplinas/2006.1/soe/arquivos/kleywegt-shapiro-homem-de-melo-siam-2001.pdf ; DOI와 정확한 코드 배포 여부 이번 확인 not found. 후보 간 공통 난수는 Glasserman & Yao(1992), Management Science 38(6):884–908, https://doi.org/10.1287/mnsc.38.6.884 의 비교 원리와 맞는다.

후보 평가 순서:
1. BOM, 현재 및 이미 예약된 도착의 시간표를 이용해 다음 가능한 배치와 자재 부족 시각 계산.
2. 부족을 해소하는 최소 수송 묶음을 구성. 한 트럭으로 모두 싣지 못하면 협력 투어 후보를 생성하고 공유 자원 충돌을 검사.
3. 상류 입고가 상류 생산 시작·완료 및 하류 출고 가능량에 어떤 영향을 주는지 시간 지연과 생산능력 제한을 넣어 전파. 입고 즉시 하류 완제품을 생성하지 않는다.
4. 보수적 간이 비용 차이로 후보를 선별하고, 고정 계산 예산 안에서 동결한 상태 분기·롤아웃을 실행한다.
5. 비용 추정 및 공정성 추정의 편향은 이후 실제 장부와 비교한다. 같은 작지/같은 비용 감소량을 두 후보에 중복 크레딧하지 않는다.

특히 상류 공장에 재고가 추가되어도 하류의 다른 핵심 부품이 없다면 바로 정지가 해소되는 것은 아니다. 반대로 현재 개별 부품의 단기 가치가 0이어도 두 개의 보완 운송이 함께 가치를 창출할 수 있다. 그러므로 단독 do/hold만이 아니라 공동 후보를 포함해야 한다. 위 구성 반례가 단독 가치 합의 결함을 보여 준다.

### 4.2 재사용 트럭의 시간·공간 제약과 가격

물리 제약은 시간별 점유와 유량 보존으로 모델링한다. 기간 전체 단일 총 트럭-틱 예산만 사용하면 특정 트럭이 동시에 두 곳을 방문하는 것이 허용될 수 있다.

- 자원 r=(트럭 또는 동질 차량군, 시간 구간), r=(도크, 시간 구간), r=(출발지, 품목, 시간), 필요 시 정비 등.
- A_{ra}는 후보의 해당 자원 사용량. 시간 슬롯으로 쓰면 0/1 점유 또는 실제 tick, 재고는 부품 수. 단위 변환을 명확히 한다.
- 예컨대 차량 v, 슬롯 s의 제약은 ∑_a A_{vsa}z_a≤1. 도크 d의 슬롯 용량은 ∑_a A_{dsa}z_a≤K_{ds}.
- 인벤토리의 상태 방정식은 I_{pi}(s+1)=I_{pi}(s)+입고+생산−상차−생산소비이며 I≥0. 각 이동의 출발과 도착을 시간 확장 arc로 연결한다. 실제로 미도착 물량을 가용으로 두지 않는다.
- 모든 차량은 idle, transit, loading/unloading, rest 등 중 정확히 하나의 실제 상태에 있다. ∑_l idle_l + busy + rest = K를 계측하되 상태 집합을 상호 배타적으로 구성한다.

계획 창 h에서 λ_{r,h}는 이 제한된 planning LP의 쌍대 가격 또는 이용량 피드백 가격이다. 아래 온라인 형태는 실제 처리된/예약된 사용량 및 같은 창의 목표 q_r를 사용한다.

$$
\lambda_{r,e+1}=\Pi_{[0,\Lambda_r]}
\left(\lambda_{r,e}+\eta_r(\widehat A_{r,e}-q_{r,e})\right).
$$

재사용 자원은 새 창마다 용량이 회복되고 이미 예약된 점유를 차감해야 한다. θ와 달리 트럭 이용 목표를 채우는 것 자체는 목적이 아니다. 혼잡 창의 가격은 희소성을 반영하고, 남는 자원은 0 가격에 가까워지도록 한다. 이 식은 원래 소모 자원 DMD를 재사용 예약 창으로 변형한 heuristic이다. 상한 Λ_r, 목표 q_r, step size는 훈련 데이터에서 사전 등록한다. λ 추정의 실측 범위 not found. 내부 잠정 2.16 CU/truck-tick은 차량 29→40의 평균 효과로 보고된 값이며 상태별 한계가격으로 사용하지 않는다(00-PROJECT-BRIEF.md 20행, 공개 URL not found). 트럭 임금·연료를 이미 비용 차이에 반영했다면 λ에 다시 직접비를 더하지 않는다. λ는 물리적 한 단위 추가의 기회비용에 대한 surrogate다.

### 4.3 공정성을 포함한 후보 선택

$$
{\rm score}_t(a)=\widehat v_t(a)-\sum_r\lambda_{r,t}A_{ra}
+\sum_p\theta_{p,t}\Delta\widehat S_{p,t}(a)+\Delta\widehat V_{\rm loc}(a).
$$

- ΔS_p는 기준 a_0 대비 공장 p의 미래 정시 완료 주문 수 차이(예상치), θ_p는 CU/주문이다. 음수도 허용하여 다른 공장 서비스 악화를 반영한다.
- ΔV_loc는 트럭 위치·상태의 잔존 가치 차이(CU), Φ에 포함되었으면 0으로 둔다.
- 모든 점수 항목은 CU로 일치한다. 이동시간으로 다시 나누는 정책은 별도 baseline이며 최적성 보장이 없다.
- 회계 장부와 알고리즘의 shadow price/서비스 벌점을 분리한다. λ, θ는 순위 산정을 위한 내부 값이지 최종 비용 장부에 추가 징수하는 항목이 아니다.
- 여러 후보의 효과가 겹치는 경우 단순 합으로 승자 조합을 고르지 않는다. 자원·수량·서비스 중복 제약을 넣거나 후보 하나를 잠정 예약할 때 상태를 갱신하고 잔여 후보를 재평가한다. 동시 조립 묶음 자체의 결합 가치는 별도 계산한다.

동시 여러 대를 고르는 소규모 정수 후보 문제의 형태:

$$
\max_{z_a\in\{0,1\}}\sum_a {\rm score}_t(a)z_a,\qquad
\sum_a A_{ra}z_a\le B_r^{\rm rem}.
$$

공유 자원과 같은 주문에 대한 중복 크레딧 제약을 추가한다. 단, 독립 점수 합이 정확하지 않은 경우에는 해당 문제를 후보 생성 relaxation으로만 활용하고 전체 선택 묶음에 대한 joint rollout으로 재판정한다. 상호보완성을 이중계상하지 않는다는 조건에서만 합산 목적이 적절하다.

### 4.4 실행 절차 (언어 독립 의사코드)

    at eligible decision event e, tick t:
        observe permitted S_t and all already committed reservations
        update due-cohort service deficit using realized, nonduplicated outcomes
        refresh scarcity prices from remaining window or a frozen update rule
        A = feasible plans from existing tour generator + wait
        extend A with BOM-completing coordinated plans
        reject plans violating stock, vehicle, dock, duty, or other constraints
        evaluate cheap bundle-aware value for A
        for candidates selected by pre-registered deterministic budget:
            estimate paired do-vs-hold accrued cost difference
            estimate nonduplicated group service and continuation values
        score each feasible plan with scarcity and fairness prices
        select best feasible joint plan, with hold as an option
        if no valid result before computational budget:
            execute safe baseline fallback
        atomically commit reservations and issue allowed actions
        record model inputs, prices, candidate set, scores, reason, runtime
        advance actual simulation without changing its physical semantics

기존 tour generator를 폐기하지 않고 A의 출처로 사용한다. hold와 candidate tie-break를 고정하고, 승인 후 같은 틱에 다른 트럭의 재고 예약과 충돌하지 않게 원자적으로 commit한다. 하나의 정책이 미래 운송 시뮬레이션을 무제한 호출하는 반면 다른 정책이 빠른 점수만 쓰는 것은 실시간 비교로 불공정하므로 동일 wall-clock 예산과 성능 계측을 둔다. 계산 예산 값, 허용 배차 대기 시간은 실제 환경에서 측정 전까지 not found. 30초 simulated tick은 물리 시간 단위이지 반드시 허용 wall-clock 30초라는 뜻은 아니다.

### 4.5 왜 이 조합인가

| 설계 요소 | 채택 이유 | 분류 |
|---|---|---|
| 묶음 공동 가치 | 단품 기여 합으로 놓칠 수 있는 조립 해소 효과 | ATO와 hypergraph 근거 + 본 가설 |
| bid-price / DMD | 희소한 자원 소비에 실시간 비용 신호 | 고정 자원 모델에서 확립, 우리 변형 미검증 |
| 시간 확장 예약/위치 가치 | 재사용과 차량 위치 이동의 기회비용 | 동적 배분/MBP 문헌 + 우리 모델 |
| 서비스 부족 승수 | 공장별 목표에 못 미친 서비스에 보정 | regularized/group-fair 문헌 + 우리 모델 |
| hard feasibility | 법규와 물리 제약은 가격으로 위반하지 않음 | 우리 판정 계약 |
| 분기 rollout | 상류-하류, 도크 및 지각 비용 효과 추정 | 기존 내부 구조의 활용 제안 |
| 기존/발생 지각 장부 병기 | 종료 전 미완료를 남기는 정책에 회계상 이익을 주지 않음 | 사용자 정의에서 유도 |

공정성 목표가 불가능한 경우 θ가 커져도 해결할 수 없다. 그때는 사전 고정한 relaxation에서 최대 달성 가능한 서비스와 부족 사유(불충분 재고, 차량, 도크, 라인, 주문 due)를 진단하고, 목표 자체를 사후 수정하지 않는다. 실현 가능성을 위반하지 않는 fallback을 계속 사용한다.

## 5. (c) 보고된 수치 및 전이 조건

아래 표는 서로 다른 분모, 입력 조건, 비교 대상을 갖는다. 경쟁비, regret, 절감률, 경험적 효율-공정성 tradeoff를 같은 성능 수치로 합치지 않는다.

| 문헌/결과 | 수치 또는 수식 | 가정 및 비교 기준 | TAKT 전이 판정 | 원문 URL |
|---|---|---|---|---|
| Talluri & van Ryzin (1998), Management Science | 큰 용량에서 점근적 최적. 특정 유한 용량 개선 %: not found | 네트워크 수익관리, 올바른 가격 | 방향만 채택 | https://doi.org/10.1287/mnsc.44.11.1577 |
| Mehta et al. (2007), JACM | 1−1/e≈63.2% | 작은 bid/예산, 광고 보상/소비 구조, 보상 최대화 | 직접 전이 불가 | https://people.eecs.berkeley.edu/~vazirani/pubs/adwords.pdf |
| Agrawal et al. (2014), Operations Research | 1−O(ε); B_min=Ω(m log(N/ε)/ε²) 규모 조건 | 무작위 순열, 정규화된 소모성 용량 | 예약 LP 연구용 비교 | https://web.stanford.edu/~yyye/ORonlinelp_final.pdf |
| Balseiro et al. (2020), ICML | 총 기대 regret O(√N) | i.i.d. 및 B∝N, 유계 요청 | 가격 갱신 구조만 | https://proceedings.mlr.press/v119/balseiro20a.html |
| Balseiro et al. (2022 online), Operations Research | 점근 α* 경쟁계수(보상 비율 1/α*) | 고정 소모성 예산, 소비/ρ 기반 | 정리 전제 미충족 | https://arxiv.org/abs/2011.10124 |
| Balseiro et al. (2021), ICML §5 | max-min fairness 약 2배, reward 약 4% 감소(λ=0.01) | 광고 publisher 2, 12 advertisers, budget sum=1.5로 재조정, 정규화된 소비 목표 | 자동차 수치 추정 금지 | https://proceedings.mlr.press/v139/balseiro21a/balseiro21a.pdf |
| Tröbst & Udwani (2024), OR Letters | 정수 greedy 1/k, 일반 상계 (2+o(1))/k; 분수 Θ(1/ln k) | 무가중 k-uniform hyperedge의 적대 도착·서로 비겹침 | 묶음 난이도 근거 | https://arxiv.org/abs/2402.08775 |
| Goyal et al. (2025), Operations Research | greedy 0.5; Sample G-ALG 1−1/e−O(√(ln c_min/c_min)) | 독립 사용시간 분포, 재사용 동일 자원, 큰 최소 용량 | 방향만, 위치/의존성 모델 필요 | https://arxiv.org/abs/2002.02430 |
| Golrezaei et al. (2024), IJCAI | γ-근사 평균 fairness, δ 및 regret 항의 손실; exact hard quota 보장 아님 | 실행 가능성, no-regret 및 근사 oracle, 조건부 기대 보상 | 승수 구조만 | https://ijcai.org/proceedings/2024/0044.pdf |
| Kanoria & Qian (2024), Management Science | 고객당 gap O(K/N+1/K+√(ζK)) | 순환 자원, 연결성, 수요 변동 가정, 도착률을 아는 비교 정책 | 위치 가치 개념 우선 | https://doi.org/10.1287/mnsc.2023.4934 |

ICML 2021 광고 실험의 조건을 상세 기록한다(§5, https://proceedings.mlr.press/v139/balseiro21a/balseiro21a.pdf). regularization λ는 {0,0.0001,0.001,0.01,0.1}, horizon N은 100, 1000, 2000,…,10000, 독립 반복 100회, step size 0.01/√N, weighted norm 계수 ρ_j²이다. 저자들은 log-normal 혼합으로 추정한 클릭률 분포에서 샘플링했다. Figure 2의 약 4% reward 손실은 광고 모형의 해당 정규화에서의 관측 결과다. 절대 서비스 비율이나 비용 개선폭으로 이전하지 않는다. 원자료와 재실행 코드의 명확한 공개 저장소 및 사용 라이선스: not found.

### 5.1 경쟁비와 regret를 우리 비용에 읽는 법

보상 최대화 문제에서는 ALG≥α OPT(0≤α≤1), 또는 E[ALG]≥α OPT를 경쟁비라고 부른다. 기대 regret는 E[OPT−ALG]이다. 최소화 경쟁비는 통상 ALG≤c OPT(c≥1)로 정의하며 OPT=0 등은 주의해야 한다. 문헌마다 α, c 표기가 반대일 수 있다(위 DMD 원문 https://arxiv.org/abs/2011.10124 및 hypergraph 원문 https://arxiv.org/abs/2402.08775 의 정의 참조).

우리 사례에서 고정된 공통 기준 비용 C_ref로 절감 보상 V=C_ref−C를 정의하면, 절감 보상이 항상 비음수이고 실제로 α 경쟁 정리가 적용되는 경우에만 C_alg≤(1−α)C_ref+α C_opt라는 식이 대수적으로 따라온다. 이 식조차 C_alg≤C_opt/α와 동일하지 않다. C_ref 또는 rollout baseline에 따라 보상이 음수가 될 수도 있으므로 기존 최대화 정리의 전제부터 확인해야 한다. 당연히 정책별 상태에서 다른 hold 대비 이득을 단순 합해 전체 비용 차이라고 부를 수도 없다.

### 5.2 전이 여부 점검표

| 전제 | TAKT 상황 | 결과 |
|---|---|---|
| i.i.d. 또는 random permutation 요청 | 작지 release, 공정 생산, upstream/downstream의 인과 순서 | 미확인/일반적으로 강한 가정 |
| 고정 예산, 선택 후 영구 소모 | 트럭·도크 재사용, 재고 보충과 소모 | 직접 불일치 |
| 독립 사용기간·같은 풀로 복귀 | 위치·도크·휴식·다른 작업에 의존 | 직접 불일치 |
| 큰 정규화 용량 | 총 fleet 수와 병목별 최소 용량이 다름 | not found |
| 보상 및 소비 유계, 알려진 후보 가치 | 복합 비용의 반사실적 추정 | 추정 오차를 계측해야 함 |
| 분수 할당 가능 | 트럭/배치의 정수성과 약속 | 실행에서는 불가 |
| 모든 fairness target 실행 가능 | 공급 부족·교통·법규·마감 | 판별 별도 feasibility test 필요 |
| 동일 목적/정보를 가진 OPT | 사후의 전지적 계획과 온라인 계획 다름 | 작은 예제 oracle만 가능 |

정리의 가정이 불일치한다는 것이 알고리즘이 반드시 나쁘다는 뜻은 아니다. 다만 효율은 실험으로 확인해야 하며 이론을 판매 근거로 과장할 수 없다. 실제 Leipzig, Regensburg, Mladá Boleslav, Mikawa, Asan, Spartanburg 공장의 묶음 기반 실시간 배차의 공정성 가중치 범위, 비용률, OTIF 효과, CPU 시간: not found.

## 6. (d) 공개 데이터·벤치마크·구현

| 자원 | 무엇을 얻을 수 있는가 | 접근 및 라이선스 | TAKT 적용 범위/빠진 것 | 출처 |
|---|---|---|---|---|
| EURO Meets NeurIPS 2022 VRP competition quickstart | instances, controller, HGS 기반 baseline, papers/results, 동적 및 정적 routing | 공개 repo. 코드 MIT, 데이터 CC BY-NC 4.0으로 명시. 상업적 데이터 재사용은 별도 허가 검토 | 온라인 release·time window·dispatch epoch 검증; BOM, 다일 공장 생산, 실제 장부 없음 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://euro-neurips-vrp-2022.challenges.ortec.com/ |
| Competition paper | 문제/절차/hidden test 결과 | PMLR 공개 원문. 재배포 시 해당 권리 별도 확인 | 동적 라우팅 비교 설계 | https://proceedings.mlr.press/v220/kool23a.html |
| OR-Tools | routing, CP-SAT 등 조합최적화 구현 기반 | 공개 소프트웨어 Apache-2.0 | 소규모 oracle와 후보 선택; 조립·공정성·회계는 직접 모델링 | https://github.com/google/or-tools |
| NYC TLC trip records | 승하차 위치 및 시각, 거리 등 관측 이동 기록 | 공개 다운로드, NYC 이용조건. AWS 경로는 계정 필요할 수 있음 | 위치 순환/이동시간 스트레스 테스트; 미수락 요청 및 공장 BOM 관측 불가 | https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page ; https://registry.opendata.aws/nyc-tlc-trip-records-pds/ ; https://www.nyc.gov/home/terms-of-use.page |
| Balseiro et al. (2021) 광고 실험 | 모형 식, 정규화·시드 반복의 시험 조건 | 논문 전문 공개; 원 데이터/코드 라이선스 not found | DMD fairness toy model 재구현; 자동차 검증 아님 | https://proceedings.mlr.press/v139/balseiro21a/balseiro21a.pdf |
| Goyal et al. (2025), Tröbst & Udwani (2024) | 정리와 알고리즘, 스스로 synthetic instance 생성 가능 | arXiv 저자 원문 공개 열람; 저자의 동일 구현 코드/재사용 라이선스 not found | 수학적 unit benchmark | https://arxiv.org/abs/2002.02430 ; https://arxiv.org/abs/2402.08775 |
| TAKT 판에 일치하는 실제 OEM 주문·BOM·도크·트럭·정지/지각 원장 | not found | not found | 산업 실증 불가능; 내부 데이터 및 합성 실험 필요 | not found |

경쟁 대회의 공식 보고서는 Wouter Kool, Laurens Bliek, Danilo Numeroso, Yingqian Zhang, Tom Catshoek, Kevin Tierney, Thibaut Vidal & Joaquim Gromicho(2022 대회, PMLR 220:35–49), The EURO Meets NeurIPS 2022 Vehicle Routing Competition이다(https://proceedings.mlr.press/v220/kool23a.html). 공개 결과에서 상위 팀 Kleopatra dynamic cost=348831.56, OptiML=359270.1로 기록된다(https://euro-neurips-vrp-2022.challenges.ortec.com/). 이 숫자는 공식 competition objective의 집계값이며 TAKT의 CU가 아니다. 데이터와 코드의 권리가 다르므로 데이터 자체를 상업적 시뮬레이션 제품에 동봉하기 전에 NC 조건을 확인해야 한다. 위 데이터로 재현한 성능은 routing subproblem 성능으로만 보고한다.

**추가 공개 자료의 사용 원칙**: 논문 공개 열람과 소프트웨어 또는 데이터의 자유로운 재배포 권리는 동일하지 않다. 공개 레포의 라이선스 파일, 의존 라이브러리와 데이터의 별도 약관을 확인한다. 논문에서 사용한 정확한 OEM 급여, 도크 대기시간 또는 단위 부품 가치의 범위는 not found.

## 7. (e) 재현 가능 시험 설계

### 7.1 가설과 시험 팔

주 가설: 묶음 인식과 시간·위치별 희소성 가격, 서비스 부족 보정을 결합한 정책이 현재 활성화 정책 대비 동일한 자원과 정보 경계에서 수정된 발생 지각 기준 총비용을 악화시키지 않으면서 공장별 서비스 부족과 정지 비용을 줄인다. 이 가설은 아직 검증되지 않았다.

| 팔 | 배차 정책 | 목적 |
|---|---|---|
| A0 | 현재 켜진 tour bundle + replenishment ranking. 기존 빈 복귀/머무름 설정 그대로 | 봉인 baseline |
| A1 | A0 후보 및 제약 동일. 개별 가치/시간 순위 대신 묶음 반사실적 비용 차이, λ=θ=0 | 묶음 가치의 기여 |
| A2 | A1+고정 학습 가격 또는 rolling LP bid-price, θ=0 | 가격 효과 |
| A3 | A1+온라인 DMD형 희소성 갱신, θ=0 | 가격 적응 효과 |
| A4 | A3+공장별 서비스 부족 θ, 후보군/계산 예산 동일 | fairness 추가 효과 |
| A5 | A4+위치·종료 상태 가치(이미 Φ에 들어가 있으면 분리한 ablation) | 순환 차량 효과 |
| O | 소규모 인스턴스에서 동일 물리·장부의 완전정보 최적화 | 모델·점수 검증용, 실제 경쟁 정책 아님 |

A1~A5에 동일한 묶음 후보 생성기를 사용하되 A0의 기존 구현은 유지한다. 후보 생성 자체의 영향까지 분리하려면 A0에 새로운 후보만 허용한 추가 ablation을 사전 등록한다. A2와 A3는 같은 λ 초기화와 참조 스케일을 공유한다. A4와 A5에서 다른 조건을 변경하지 않는다. 단독 후보 평가와 협력 묶음 후보 평가의 차이는 아래 반례를 통해 별도 검증한다.

### 7.2 작은 결정론적 unit benchmark: 정답을 먼저 계산한다

모든 수치는 연구용 synthetic 설정이다(문헌 실험치 아님). 외생 랜덤 입력 없이 계산한다.

| ID | 초기 상태 및 후보 | 정답/기대 조건 | 실패의 의미 |
|---|---|---|---|
| U1 | A=B=0, 한 배치 A1+B1, 충분한 수요·라인·도크, 동일 도착 시각. 단독/공동 후보 | 단독 배치 증가 0, 공동 +1. 배치의 정지 절감이 공동 평가에 표시됨 | 묶음 누락 또는 단독 가치 합 오류 |
| U2 | 작지 1·2가 동일한 A1을 필요, 재고 A1만. 나머지 부품 충족 | 두 작지 동시 시작 불가 | 공유 재고/보상 중복 |
| U3 | 상류 생산시간 L>0, 하류 다음 배치 부족. 운송 납품 후 상류 공정 진행 필요 | 상류 입고 직후 하류 재고 증가하지 않음, 물리적으로 가능한 이후 시각에만 효과 | 선행 인과 누락 |
| U4 | 한 트럭이 겹치는 시간의 두 투어 가능, 도크 K=1 중첩 | 실제 선택은 트럭/도크 중첩 불가 | 정수/예약 실패 |
| U5 | H=10, due=5,q=u=1. close=9 또는 open | 현행 지각 4/0, 발생 지각 4/5, 정시율 둘 다 0 | 종료 회계 오류 |
| U6 | 동일 서비스 개선 가능성, 소외 공장에만 양의 θ. 비용·λ 동일 | 해당 공장 계획의 점수가 더 큼 | fairness 부호 오류 |
| U7 | 동일 이득과 직접비, 한 후보가 미래 차량 부족 위치에 차를 남김 | 위치 가치 켠 팔의 선택이 명시된 모델과 일치 | 위치 가치 부호·중복 |
| U8 | 미래 난수만 바꿔 t까지 동일 관측 상태 재생 | 같은 정책 RNG 및 t까지 동일 관측이면 동일 행동 | 미래 정보 누출 |
| U9 | target이 물리적으로 불가능, θ 증가 | 불법 운행/중복을 하지 않고 부족 원인과 fallback 기록 | fairness를 하드 물리 제약보다 앞세움 |
| U10 | 같은 조립 주문을 해결한다고 계산된 두 후보를 동시 승인 시도 | shared credit 또는 joint rollout에서 중복 이득 제거 | 비용 절감의 이중 계상 |
| U11 | 같은 물리 사건과 비용을 재생하면서 계측만 활성화 | A0 실행 event/ledger hash 동일 | 계측이 정책/난수 소비를 변경 |

O는 예를 들어 공장 2~3, 트럭 1~3, 부품 유형 2~3, 짧은 기간을 설정한 정확 열거/DP/CP-SAT으로 구성한다. 수치는 연구자가 정한 시험 범위다. 완전정보 oracle이 동일 물리 규칙과 동일 비용을 갖는 작은 사례에서는 C_opt≤C_alg인지 검사한다. 정수 제약을 완전히 표현하지 못한 surrogate는 별도 lower/upper bound로 표시한다. 솔버 시간 초과는 최적이 아니라 incumbent/bound를 기록한다. 테스트용 경쟁비는 cost ratio 또는 동일 C_ref 기반 reward ratio 중 하나를 사전에 선택하고 zero-denominator는 NA로 둔다. 전체 판으로 수학적 보장을 일반화하지 않는다.

### 7.3 판/시드 분리와 스트레스 조건

[제안: 사전등록 가능한 구체적 예시] Leipzig를 개발/훈련 판으로 사용한다. Regensburg/Mladá Boleslav는 보조 검증, Mikawa와 Asan은 이질적 구조 검증, Spartanburg를 최종 untouched hold-out으로 선택한다. 실제로 이미 해당 판을 사용해 정책을 튜닝한 적이 있다면 그 판을 genuinely held-out이라고 부르지 말고 독립 신규 판/구조 변형 및 미래 시드를 봉인한다. 이 연구에서 판별 변경 이력과 시드 사용 이력을 확인하지 않았다(not found).

- 학습 시드: 1001–1030. 모델/가격/창 길이 후보 선정에만 사용.
- 검증 시드: 2001–2030. 학습된 정책 중 하나를 고른다. 최종 H, 비용 정의, 평가 창, threshold, 계산 예산, fallback을 동결한다.
- 최종 시드: 3001–3030 각 판별 30쌍. 실제 PRNG에서 사용 가능하고 미사용이라는 조건 아래 선택. 같은 정수를 이전 실험에 이미 사용했다면 사전등록 시 새로 봉인한다.
- 우선 15쌍으로 pilot variance를 확인하되 pilot을 hold-out으로 소비하지 않는다. 필요 쌍 수는 허용 검출 효과 및 훈련 paired variance에 근거해 사전에 고정한다.
- 정상, 조립 필수 부품 하나의 부족, 동시 다부품 부족, 도크 병목, 특정 노드 차량 부족, late-release burst, 장기 운송, 종료 직전 due 집중을 별도 블록으로 구성한다.
- 가능한 경우 현행 29대 기준 fleet 및 40대 민감도 팔을 구분하되 배차 정책의 주 비교에는 동일 fleet를 유지한다. 부품 수량 변화 등 스트레스 수준은 기준판의 실측 제약과 사전 합의하여 결정한다. OEM 관측에 기반한 실제 발생 확률은 not found.

추천 연구용 parameter grid(임의 설계이며 문헌에서 확인된 자동차 범위가 아님): W∈{120,360,720} ticks(1,3,6시간), M∈{1,4,8}, 정규화된 가격 학습률 η∈{0.01,0.03,0.1}/√e 또는 constant step의 별도 팔, fairness 강도는 정규화된 값 {0,0.25,1,4}를 훈련에서 비교. η의 단위는 자원 및 보상 정규화 후 정의한다. 실제 실시간 예산을 넘기는 조합은 제외하고 fallback 비율을 보고한다. 모든 조합을 hold-out에서 다시 탐색하지 않는다. 동적 수요에 감소 step과 상수 step의 장단점이 있으므로 고정 규칙을 기록한다.

### 7.4 Common random numbers의 올바른 사용

Paul Glasserman & David D. Yao(1992), Some Guidelines and Guarantees for Common Random Numbers, Management Science 38(6):884–908, https://doi.org/10.1287/mnsc.38.6.884 ; 공개 저자 기관 원문 https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf. CRN은 차이의 분산을 다음처럼 줄일 수 있으나 항상 감소하는 것은 아니다.

$$
{\rm Var}(X-Y)={\rm Var}(X)+{\rm Var}(Y)-2{\rm Cov}(X,Y).
$$

동일 초기 seed만 주면 정책이 다른 순서로 난수를 호출할 때 서로 다른 교통이나 고장을 받게 될 수 있다. 외생 입력을 event/entity ID와 시간/이벤트 키로 결정하는 스트림으로 분리하거나 외생 tape를 사전에 생성한다. 수요 release, 교통·고장 등 외생 난수와 내부 후보 rollout·tie-break 난수는 분리한다. 정책이 방문하지 않은 노선의 실제 미래 결과는 입력 tape에 있어도 온라인 결정기에 노출하지 않는다. 내생적 사건이 달라지는 것은 정책 효과로 허용하되 외생 과정의 비교 가능성을 유지한다. 상태 복제에 따른 PRNG side effect는 U8/U11로 확인한다.

### 7.5 로그와 지표

원시 로그는 아래 열을 최소 저장한다(제안).

    run_id, board_hash, engine_commit, policy_config_hash, exogenous_tape_hash,
    seed, arm, tick, decision_event_id, pre_state_hash,
    visible_order_ids, candidate_id, member_tours, truck_ids, item_quantities,
    reserved_time_slots, forecast_version, scenario_seeds, horizon_ticks,
    predicted_idle_delta, predicted_late_accrued_delta, predicted_direct_cost,
    predicted_service_delta_by_plant, position_value_delta, terminal_value,
    resource_price_by_key, fairness_multiplier_by_plant, constraint_violations,
    selected_action, fallback_reason, wall_ms, actual_delivery_and_completion_events

판 종료 시 독립 장부 계산기로 재집계:

| 지표 | 계산 |
|---|---|
| 현행 비용 | C_old=기존 장부 전 항목 합 |
| 발생 지각 보정 비용 | C_new=C_old−C_late,closed+C_late,accrued |
| 정지 비용 | C_idle 및 공장별 정지 틱 |
| 지각/미완료 | 종료 미완료 due 수, 미완료 overdue 틱×수량, 종료 backlog |
| 정시율 | O_all, O_p, 분자/분모 모두 공개 |
| 서비스 fairness | min O_p, v_p 및 ∑v_p, 최대 대기, p95 대기, censored 수 |
| 운송 | 총 트럭 비용, 빈차/적재 시간, 도크 대기, 위치별 가용량 |
| 물리/법규 | 음수 재고, 중복 배정, 운전/휴식·도크 위반, 신규 blocked work orders |
| 실행 성능 | decision runtime p50/p95/p99/max, 타임아웃 수, fallback 비율, 후보 수 |
| 예측 품질 | joint/individual delta 예측과 사후 관측 차이, 순위 정확도, 부호 불일치율 |

예측 품질의 '실제 차이'는 선택되지 않은 후보에 대해 반사실적 분기가 필요하다. 온라인에서 관측할 수 없는 다른 정책의 결과를 아는 것처럼 기록하지 않고, 사후 진단용으로만 동일 상태와 외생 tape의 별도 분기 replay를 수행한다. 이후 양팔 상태가 달라지는 영향까지 포함되는 분석은 단일 결정의 효과와 전체 정책의 효과를 분리한다.

### 7.6 통계 판정 계약

모든 비교는 같은 seed/판의 짝 차이를 사용한다. cost의 주 지표는 기준 비용이 양수일 때 상대 차이:

$$
d_s^C=\frac{C_{{\rm new},s}^{\rm arm}-C_{{\rm new},s}^{A0}}{C_{{\rm new},s}^{A0}},\qquad
d_s^O=100(O_s^{\rm arm}-O_s^{A0})\ \text{percentage points}.
$$

seed별 비율의 평균과 전체 비용 합의 비율은 다르므로 주 지표를 전자로 고정하고 후자를 보조 표시한다. C_base=0인 경우 절대 차이와 NA 규칙을 보고한다.

$$
\bar d=\frac{1}{n}\sum_{s=1}^n d_s,\quad
s_d^2=\frac{1}{n-1}\sum_s(d_s-\bar d)^2,\quad
CI_{95\%}=\bar d\pm t_{n-1,0.975}s_d/\sqrt n.
$$

독립적인 짝 차이에 대한 통상적 t interval이다. 작은 표본·큰 왜도에서는 paired bootstrap(시드 짝 전체를 단위로 재추출)을 함께 보고한다. 같은 판 내 틱과 작지를 독립 표본으로 취급하지 않는다. 여러 판을 합치면 판별 결과 및 사전 고정 가중치를 모두 표시한다. 여러 팔·지표에서 유리한 결과를 고르는 선택 편향을 방지하려면 주 비교 A4 또는 A5 중 하나와 주 판/주 지표를 검증 단계에서 지정한다. 다중 탐색 결과는 탐색적 표기로 남긴다. CRN 근거: https://doi.org/10.1287/mnsc.38.6.884. 위 통계식 및 acceptance margin은 본 시험 설계이지 논문이 권장하는 OEM 산업 규격이 아니다.

**제안 임시 판정 계약(운영 계약 확정 전의 예시)**:

| 기준 | 채택 조건(검증 후 동결) |
|---|---|
| 보정 비용 비열등 | 상대 비용 차이 95% CI 상한 ≤ +1% |
| 전체 정시율 비열등 | 정시율 차이 95% CI 하한 ≥ −0.5 pp |
| fairness 개선 | 서비스 부족 ∑v_p의 짝 차이 CI 상한 <0 또는 사전 지정한 min O_p 개선 기준 충족(둘 중 하나를 시험 전 primary로 고정) |
| 물리/법규 | 신규 위반 0, 신규 blocked work order 0 (각 paired 판 기준) |
| latency | 지정된 실제 wall-time budget 및 fallback 비율 한도 충족 |
| robust | 최종 hold-out 판과 스트레스 판별 효과 및 방향을 공개, 특정 판에서 심각한 손해를 숨기지 않음 |

+1%, −0.5pp는 내가 임의 제안한 최소 계약 예시이고 사용자 승인 값이 아니다. 프로젝트에 이미 봉인된 상대 비용 bound/OTIF margin이 있다면 그것이 우선하며 값을 변경하지 않는다. 기존 judge 값 자체는 not found(내부 brief에는 계약 유형만 명시). 30쌍은 실용적 시작 제안이지 사전에 계산된 검정력 보장값이 아니다. 데이터가 불충분해 CI가 경계를 넘으면 '판정 보류/미충족'이지 효과 없음의 증명은 아니다.

### 7.7 이 방법을 반증하거나 채택을 막는 관측 결과

다음은 구체적인 반증 및 실패 분류다.

1. U1/U10에서 묶음 효과가 사라지거나 공동 비용이 중복된다. 핵심 상호보완성 처리 구현을 기각한다.
2. 작은 oracle에서 계산한 정수 계획에 음수 재고, 중복 차량, 도크 중복, 법규 위반이 나온다. 최적화 모형/실행 레이어를 기각한다.
3. 미래 난수 변경만으로 현재 결정이 달라지거나 baseline 계측 활성화만으로 외생 입력이 달라진다. 실험 전체 무효.
4. 독립 hold-out의 보정 비용 차이 CI 하한이 사전 지정 허용 비용 증가보다 크다. 주 비용 비열등 가설에 대한 반대 증거다. CI 상한이 기준을 초과하지만 하한은 넘지 않는 경우는 미충족/불확실로 분류한다.
5. 전체 정시율이 계약보다 확실히 하락하거나 신규 blocked work orders/물리 위반이 발생하면 배포 기각.
6. A4의 공정성 지표가 A3보다 개선되지 않거나 비용 개선이 공장 하나의 의도적 서비스 희생에서만 나온다. fairness 설계를 기각 또는 보류한다.
7. 학습판에서만 이득이고 새로운 판에서는 A1/A0보다 명확히 열등하다. 일반화 가설 기각.
8. 보정 비용은 나빠지는데 기존 close-only 비용만 좋아진다. 장부의 종료 효과를 이용했을 가능성이므로 채택 금지.
9. 후보 평가가 실시간 예산 안에 끝나지 않고 baseline fallback이 대부분의 결정을 대신한다. 실시간 적용 가설 기각; policy-only 결과와 fallback 혼합 결과를 분리.
10. A3가 A1보다 개선하지 못하면 가격 갱신 복잡성을 제거한다. A4가 A3보다 이득이 없으면 공정성 승수의 채택을 보류한다. A5가 추가 가치를 주지 못하면 위치 추정 비용을 제거한다.

어느 한 판에서 나쁜 결과가 나온다고 문헌의 정리가 반증되는 것은 아니다. 우리 변형의 성능 주장만 반증된다. 반대로 몇 개의 시드에서 좋은 결과가 나와도 적대적 입력 전체에 대한 competitive theorem이 성립하는 것은 아니다.

## 8. 구현 순서 및 의사결정 기록

### 8.1 단계별 권고

P0: A0 봉인, 종료 지각 보정 장부를 추가 계측, U1–U11 및 입력정보 경계 테스트. 실제 데이터의 작지 코호트/부분 완료/정지 조건을 확인. 기존 비용 변경은 별도 승인.

P1: 현재 후보 생성기를 유지하고 BOM 묶음 및 joint rollout을 추가. 가격 없이 A1의 순위 변화와 정지 감소가 실제 발생하는지 측정. ATO가 주 근거다.

P2: 고정/rolling LP bid-price(A2), DMD형(A3) 도입. 자원 스케일 및 시간·도크 예약의 실측값을 기록하고, λ=0 비교로 부가 효과 확인. 한 개의 평균 차량 시간 가격에 묶이지 않음.

P3: 공장별 서비스 하한/부족 채무(A4) 추가. 분모와 target을 판정 계약으로 동결하고, Pareto 곡선을 학습판에서만 비교. 실현 불가능 시 진단. hard 법규와 물리 제약은 유지.

P4: 필요 시 위치 가치 및 terminal value(A5)를 추가해 빈 복귀/머무름과 분리 검증. 기존 설정을 섞지 말고 별도의 실험으로 시행. 모든 튜닝을 동결 후 Spartanburg 또는 새로운 봉인 판에서 최종 검증.

최종적으로 A1이 가장 좋은 결과를 내면 A1만 채택해도 된다. 알고리즘을 복잡하게 만드는 것이 목적이 아니다.

### 8.2 not found 및 연구 한계

| 확인 대상 | 결과 |
|---|---|
| 모든 OEM 판과 동일한 통합 문제에 대한 competitive guarantee | not found |
| OEM별 실제 공정성 SLA·품목별 손실/가중치·그림자가격 | not found |
| 동일 목적함수/기간/트럭 수의 공개 배차 benchmark | not found |
| 전체 부품 의존성과 실제 주문·트럭 이동·도크 데이터를 연결한 공개 데이터 | not found |
| 광고 regularized 연구의 정확한 재현 코드 및 데이터 라이선스 | not found |
| 정확한 본 프로젝트 정책 소스, 평가 코드, 실제 비용률, hold-out 미사용 여부 | not found / 이번 조사에서 미검증 |
| 실제 장부 개선율·OTIF 변화·계산 latency 및 최적 λ, θ | not found — 제안 시험을 아직 수행하지 않음 |
| 상용 배포 가능한 모든 데이터·논문 구현의 통합 라이선스 | not found |
| 논문 PDF 전문 확보 | ICML, IJCAI 및 저자 공개 원고 등은 확인; 일부 출판사 초록만 확인, 몇 PDF screenshot cache miss |

본 보고서가 직접 선택한 가정: 공장별 공정성은 주문 단위 정시 서비스 부족으로 우선 정의, Spartanburg를 가상의 최종 hold-out으로 지정, 숫자 임계값/시드/창 길이는 연구용 제안. 기존 운영 계약의 값과 실제 과거 튜닝 이력은 확인되지 않았으므로 반드시 봉인 전 점검한다. 보고서는 실제 OEM 운영 성능이나 시뮬레이터의 측정 결과를 새로 생성한 것이 아니다.

## 9. 주요 참고문헌 (원문 URL)

| 저자·연도·venue | 논문/자료 | URL |
|---|---|---|
| Talluri, K.; van Ryzin, G. (1998), Management Science 44:1577–1593 | An Analysis of Bid-Price Controls for Network Revenue Management | https://doi.org/10.1287/mnsc.44.11.1577 |
| Buchbinder, N.; Naor, J. (2009), Mathematics of Operations Research 34(2):270–286 | Online Primal-Dual Algorithms for Covering and Packing | https://doi.org/10.1287/moor.1080.0363 |
| Mehta, A.; Saberi, A.; Vazirani, U.; Vazirani, V. (2007), JACM 54(5) | AdWords and Generalized Online Matching | https://doi.org/10.1145/1284320.1284321 ; https://people.eecs.berkeley.edu/~vazirani/pubs/adwords.pdf |
| Agrawal, S.; Wang, Z.; Ye, Y. (2014), Operations Research 62(4):876–890 | A Dynamic Near-Optimal Algorithm for Online Linear Programming | https://doi.org/10.1287/opre.2014.1289 ; https://web.stanford.edu/~yyye/ORonlinelp_final.pdf |
| Balseiro, S.; Lu, H.; Mirrokni, V. (2020), ICML PMLR 119:613–628 | Dual Mirror Descent for Online Allocation Problems | https://proceedings.mlr.press/v119/balseiro20a.html |
| Balseiro, S.; Lu, H.; Mirrokni, V. (2022 online), Operations Research | The Best of Many Worlds: Dual Mirror Descent for Online Allocation Problems | https://doi.org/10.1287/opre.2021.2242 ; https://arxiv.org/abs/2011.10124 |
| Balseiro, S.; Lu, H.; Mirrokni, V. (2021), ICML PMLR 139:630–639; (2025), M&SOM 27(3):720–735 | Regularized Online Allocation Problems: Fairness and Beyond | https://proceedings.mlr.press/v139/balseiro21a.html ; https://proceedings.mlr.press/v139/balseiro21a/balseiro21a.pdf ; https://doi.org/10.1287/msom.2022.0212 |
| Golrezaei, N.; Niazadeh, R.; Patel, K. K.; Susan, F. (2024), IJCAI:394–402 | Online Combinatorial Optimization with Group Fairness Constraints | https://doi.org/10.24963/ijcai.2024/44 ; https://ijcai.org/proceedings/2024/0044.pdf |
| Tröbst, T.; Udwani, R. (2024), Operations Research Letters 55:107143 | Almost Tight Bounds for Online Hypergraph Matching | https://doi.org/10.1016/j.orl.2024.107143 ; https://arxiv.org/abs/2402.08775 |
| Goyal, V.; Iyengar, G.; Udwani, R. (2025), Operations Research 73(4):1897–1915 | Asymptotically Optimal Competitive Ratio for Online Allocation of Reusable Resources | https://doi.org/10.1287/opre.2021.0695 ; https://arxiv.org/abs/2002.02430 |
| Kanoria, Y.; Qian, P. (2024 권호), Management Science 70(8):5445–5462 | Blind Dynamic Resource Allocation in Closed Networks via Mirror Backpressure | https://doi.org/10.1287/mnsc.2023.4934 ; https://arxiv.org/abs/1903.02764 |
| Song, J.-S. (1998), Operations Research 46(6):831–845 | On the Order Fill Rate in a Multi-Item, Base-Stock Inventory System | https://doi.org/10.1287/opre.46.6.831 |
| Akçay, Y.; Xu, S. H. (2004), Management Science 50(1):99–116 | Joint Inventory Replenishment and Component Allocation Optimization in an Assemble-to-Order System | https://doi.org/10.1287/mnsc.1030.0167 |
| Lu, Y.; Song, J.-S.; Yao, D. D. (2003), Operations Research 51(2):292–308 | Order Fill Rate, Leadtime Variability, and Advance Demand Information in an Assemble-to-Order System | https://doi.org/10.1287/opre.51.2.292.12781 |
| Spivey, M. Z.; Powell, W. B. (2004), Transportation Science 38(4):399–419 | The Dynamic Assignment Problem | https://doi.org/10.1287/trsc.1030.0073 |
| Klapp, M. A.; Erera, A. L.; Toriello, A. (2018 권호), Transportation Science 52(2):402–415 | The One-Dimensional Dynamic Dispatch Waves Problem | https://doi.org/10.1287/trsc.2016.0682 |
| Matl, P.; Hartl, R. F.; Vidal, T. (2018 권호), Transportation Science 52(2):239–260 | Workload Equity in Vehicle Routing Problems: A Survey and Analysis | https://doi.org/10.1287/trsc.2017.0744 |
| Glasserman, P.; Yao, D. D. (1992), Management Science 38(6):884–908 | Some Guidelines and Guarantees for Common Random Numbers | https://doi.org/10.1287/mnsc.38.6.884 |
| Kleywegt, A. J.; Shapiro, A.; Homem-de-Mello, T. (2001), SIAM Journal on Optimization 12(2):479–502 | The Sample Average Approximation Method for Stochastic Discrete Optimization | https://www.im-uff.mat.br/puc-rio/disciplinas/2006.1/soe/arquivos/kleywegt-shapiro-homem-de-melo-siam-2001.pdf |
| Kool, W.; Bliek, L.; Numeroso, D.; Zhang, Y.; Catshoek, T.; Tierney, K.; Vidal, T.; Gromicho, J. (2022 대회), PMLR 220:35–49 | The EURO Meets NeurIPS 2022 Vehicle Routing Competition | https://proceedings.mlr.press/v220/kool23a.html |
| ORTEC 경쟁 대회 | 공식 benchmark·코드·라이선스 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://euro-neurips-vrp-2022.challenges.ortec.com/ |

## 10. 최종 권고 → 근거 URL

| TAKT 권고 | 근거 원문 URL |
|---|---|
| 단품 가치/시간 대신 조립 묶음의 joint do-vs-hold 비용 차이를 시험 | https://doi.org/10.1287/mnsc.1030.0167 ; https://doi.org/10.1287/opre.46.6.831 ; https://arxiv.org/abs/2402.08775 |
| 자원별 bid-price를 rolling horizon에서 추정하고 온라인 DMD와 비교 | https://doi.org/10.1287/mnsc.44.11.1577 ; https://doi.org/10.1287/opre.2014.1289 ; https://proceedings.mlr.press/v119/balseiro20a.html |
| 트럭 재사용 및 위치 변화에 맞는 시간/공간 예약과 continuation value | https://arxiv.org/abs/2002.02430 ; https://doi.org/10.1287/mnsc.2023.4934 ; https://doi.org/10.1287/trsc.1030.0073 |
| 공장별 정시 서비스 부족 승수를 추가하되 법규/물리 제약을 하드로 유지 | https://proceedings.mlr.press/v139/balseiro21a/balseiro21a.pdf ; https://ijcai.org/proceedings/2024/0044.pdf ; https://doi.org/10.1287/trsc.2017.0744 |
| 종료 미완료 발생 지각 장부 병기, 미래 정보 차단 및 paired hold-out 검증 | 사용자 정의와 프로젝트 brief(공개 URL not found) ; https://doi.org/10.1287/mnsc.38.6.884 |
| 정수 oracle과 공개 동적 VRP benchmark로 서브모형을 검증 | https://github.com/google/or-tools ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://proceedings.mlr.press/v220/kool23a.html |
| 63.2%나 1/k를 통합 TAKT의 성능 보장으로 발표하지 말 것 | https://people.eecs.berkeley.edu/~vazirani/pubs/adwords.pdf ; https://arxiv.org/abs/2002.02430 ; https://arxiv.org/abs/2402.08775 |
