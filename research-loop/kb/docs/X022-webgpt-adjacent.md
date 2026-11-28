---
id: X022-webgpt-adjacent
question_id: X022
domain: simulation-evaluation
source: webgpt-adjacent
title: 동일 틱 사건 순서의 편향
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #22 — 30초 틱에서 같은 시각의 하역과 생산 착수 순서가 배차 성능 차이로 잘못 계측되는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X022 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X022 보완 연구 — 동시 사건을 다루는 대기행렬·교통·제어·분산시스템·시장설계·기계학습의 최근 방법

- 조사일: 2026-11-28 (KST)
- 대상: TAKT 자동차 부품 인바운드 물류, 30초 틱, 트럭 해제·하역·재고 소비·배차의 동일 시각 충돌.
- 관점: 인접 분야의 이전 가능한 해법, 2021–2026 연구의 진전 및 검증 설계. 일반 채팅의 웹 검색과 GitHub 읽기만 사용했다. Deep Research 미사용.
- 기존 일반 보고서(읽기 확인): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X022/webgpt.md (blob SHA 20fadb3da24edf7cd533b099726ece5f075aaf56). 기존 보고서의 ROSS 수치, Lamport, 고전 DEVS, MOOSE, 기본 CRN/층화/짝 CI 설명을 그대로 다시 전재하지 않는다. 지정 seed 문헌은 연결 근거로만 확인하고 새로운 문헌 중심으로 구성한다.

## 0. 결론 — 순서 문제는 엔진의 정렬 문제가 아니라 관측·거래·배정 계약의 문제다

**가능하다.** 30초 안에 사건이 뭉쳐 있을 때, 서로 인과적으로 강제되지 않는 사건을 엔진이 임의로 직렬화하면 가용 재고·차량·도크의 관측과 자원 배정 결과가 달라질 수 있다. 다만 실제 TAKT에서 어느 정도 발생하는지는 not found. 기존 보고서는 이 문제의 DES 근거를 이미 제시했다. 이번 조사에서 추가로 확인한 것은 다음이다.

1. **OR/대기행렬**에서는 같은 슬롯의 도착·출발, 즉시 서비스·지연 서비스 및 상태 관측 시점을 별개의 수학적 모델로 구분한다. 즉 '해제 먼저'는 중립적인 구현 옵션이 아니라 모델 가정이다. Muhammad El-Taha, 2023, Advances in Operations Research: https://doi.org/10.1155/2023/6620393 .
2. **교통/차량 매칭**에서는 수치 시간 간격과 정책 판단 간격을 분리하고, 배치 매칭 대기창 자체가 정책 레버임을 인정한다. 시간 해상도를 바꾸면서 더 자주 배차하면 순서 효과와 새로운 정책 효과를 섞게 된다. SUMO 공식 문서: https://sumo.dlr.de/docs/Simulation/Safety.html ; https://sumo.dlr.de/docs/Simulation/Basic_Definition.html ; Bao et al., 2026: https://doi.org/10.1016/j.trc.2026.105644 .
3. **동기 에이전트 시뮬레이션/제어**에서는 상태 접근 그래프, 버전이 있는 스냅숏, 충돌 해결 및 실제 시간 안의 논리적 미세단계(superdense time)를 분리한다. Tan et al., 2021: https://doi.org/10.1145/3437959.3459262 ; Hansen et al., 2022: https://doi.org/10.3390/electronics11213635 ; FMI 3.0.2: https://fmi-standard.org/docs/3.0.2/ .
4. **분산 데이터베이스/검증**에서는 운영 코드를 유지한 채 스케줄러와 외생 고장만 통제하여 불변식 위반을 찾고, 같은 실패를 재현한다. 최근 DPOR는 비동등 경로만 탐색하는 비용을 줄이지만 완전 탐색은 일반적으로 어렵다. Zhou et al., 2021: https://doi.org/10.1145/3448016.3457559 ; Kokologiannakis et al., 2023: https://doi.org/10.1007/978-3-031-37706-8_12 ; Herbreteau et al., 2025: https://doi.org/10.4230/LIPIcs.CONCUR.2025.22 .
5. **금융시장/다중 에이전트 RL/통계**에서는 동일 정보의 제공, 실패한 시도의 기록, 순서 우선권의 명시, 적은 반복의 불확실성을 따로 관리한다. Aquilina et al., 2022: https://doi.org/10.1093/qje/qjab032 ; Terry et al., 2021: https://proceedings.neurips.cc/paper_files/paper/2021/file/7ed2d3454c5eea71148b11d0c25104ff-Paper.pdf ; Agarwal et al., 2021: https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html .

**우리 적용 결론(제안):** 기존 기준판을 그대로 봉인하고, (a) 의미론적 불변식과 실패 시도 계측, (b) 실제 동시성 계약과 결정 스냅숏 고정, (c) 고정 결정의 국소 순서 반증, (d) 의존 관계 기반 탐색, (e) 전체 짝 정책 및 해상도 비교를 수행한다. 무작위 tie-break만 도입하여 물리적 타당성을 획득했다고 주장하지 않는다. 원자 단계 방식과 새로운 자원 배정 최적화는 각각 별도 팔이다.

## 1. 전제와 근거 분류

[내부 입력] 사용자 과제 및 프로젝트 00-PROJECT-BRIEF.md(2026-11-28, 5–25행): Leipzig 24,780틱×30초 = 743,400초(약 8.604일); 여러 자동차 물류 판, 전 부품 충족 시 생산 시작, 법규 및 총비용/정시율 판정 계약. 내부 요약은 잠정 프로젝트 자료이며 외부 검증된 사실이 아니다. 공개 URL: not found. 기존 보고서의 조건: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X022/webgpt.md .

[보존] 기존 수요·작지·고장 생성 규칙, 차량 및 도크 용량·법규, 운전자 휴식, 운송시간의 물리 단위, 물리 horizon, 비용 항목·단가·관측 계약 및 작업 종료 시 지각 부과를 유지한다. 미종료 작지의 지각 장부 문제를 이 실험에 섞지 않는다. 기준판 공유 여부와 판정 마진은 그대로 기록한다. 정책별로 실제로 발생하는 내생 하역·소비·운행 사건을 똑같이 강제하지 않는다. 외생 입력은 정책 간 공유, 국소 재생에서는 의사결정까지 고정, 전체 실험에서는 각 정책이 다시 결정한다.

표기: [확립] 명시 가정 내 수학·형식 결과; [문헌 실험] 해당 모형/데이터에 한정; [관행] 공식 구현의 선택; [논쟁/미정] 실제 현장 의미·배포 분포가 필요한 부분; [제안/도출] 본 보고서 설계 또는 예시. [not found] 이번 조사에서 근거를 확보하지 못함(존재 부정 아님). 아래 수식과 테스트 숫자는 별도 인용된 문헌 수치가 아닌 경우 명시적으로 합성·도출이다.

## 2. OR: 이산시간 대기행렬이 이미 구분한 5가지 슬롯 의미

### 2.1 도착/출발/관측은 서로 다른 규칙

Muhammad El-Taha, “A Review of Birth-Death and Other Markovian Discrete-Time Queues”, Advances in Operations Research, 2023, article 6620393, 22 pp., §4.1. https://doi.org/10.1155/2023/6620393 ; https://onlinelibrary.wiley.com/doi/10.1155/2023/6620393 .

[확립/문헌 정리] Bernoulli 도착·기하 서비스의 단일 서버 이산시간 분석에서 EAS, LAS-IA, LAS-DA, LA-AF, LA-DF를 나누고 슬롯 경계·중앙·도착 직전의 정상분포를 구별한다. 핵심은 같은 슬롯이라도 실제 업무상 언제 도착이 유효하고 서비스가 가능한지 모델링하는 것이다. IA/DA는 새 도착의 즉시 서비스 여부를 가른다. 본문 검색 발췌와 서지로 확인했으며 출판사 직접 열기 403; 개별 표/정상분포 수치 재검증 not found. 위 논문 §4.1.

| 문헌의 규칙 | 우리 쪽 유사 가정(정확한 등가 아님) | 잘못 적용할 위험 |
|---|---|---|
| EAS | 슬롯 시작에 재고/요청 입장 | 실제 하역 완료 이전 소비 |
| LAS-IA | 슬롯 말에 입고, 유효하면 즉시 다음 서비스 시작 | 승인 시각 없이 즉시 배치 |
| LAS-DA | 슬롯 말에 입고, 서비스 진입은 다음 경계 | 실제 가능한 일을 한 틱 미뤄 인공 기아 |
| LA-AF (late arrivals, arrivals first) | 동일 말단 경계에서 입장 먼저 | 만차·만재고 시 아직 해제되지 않은 공간 |
| LA-DF (late arrivals, departures first) | 동일 말단 경계에서 출발/해제 먼저 | 실재하는 예약 순서 무시 |

명칭과 시간축 해석은 문헌마다 달라질 수 있다. 사건 이름보다 구체 전이 및 관측점을 기록할 것. 논문의 제목·규칙 약칭 및 정의 출처: https://doi.org/10.1155/2023/6620393 .

### 2.2 대기행렬의 수학적 오라클을 물류로 이전

[도출] 슬롯 k의 유효 대기열 길이 n_k [건], 도착 a_k [건], 가능한 서비스 d_k [건], 용량 K [건]라 한다. 만료·실패·진행 중 서비스가 없는 합성 무한용량 단일 큐에서 도착 먼저와 서비스 먼저를 다음 두 전이로 비교할 수 있다.

$$n_{k+1}^{AF}=\max(0,n_k+a_k-d_k),\qquad n_{k+1}^{DF}=\max(0,n_k-d_k)+a_k.$$

$$n_{k+1}^{DF}-n_{k+1}^{AF}=\min(a_k,(d_k-n_k)_+),\qquad (z)_+=\max(0,z).$$

같은 경계에서 n=0, a=d=1이면 AF 잔량 0, DF 잔량 1. 이것은 요청·서비스의 경계 의미가 다를 때 차이가 나는 예이며 실제 현장에서는 서비스 시간이 양수라면 같은 슬롯 안의 출발을 함부로 허용할 수 없다. 용량 1, 초기 점유 1, 해제 1, 진입 1의 또 다른 합성 큐에서는 해제 먼저이면 진입 가능, 진입 먼저이면 용량 초과로 대기/거절된다. 후자의 거절을 손실로 처리하는지 재시도하는지까지 따로 명세해야 한다. 산술은 본 보고서 도출, 모델링 근거: https://doi.org/10.1155/2023/6620393 .

[이전] 도크, 가용 차량, 생산 자재를 각각 boundary contract가 있는 큐로 만들고, (i) 재고 승인 유효시각, (ii) 차량/도크 해제 유효시각, (iii) 배치 시작 검사, (iv) 실패 후 재시도 의미를 표로 명시한다. 상태 관측 지점이 다른 통계는 합치지 않는다.

[이전 불가] 단일 서버 정상상태 공식은 다단 BOM·차량 경로·휴식·유한 horizon·공유 도크가 있는 우리 문제에 그대로 맞지 않는다. 정상상태의 대기시간을 8.6일 유한 run의 작지 지각 비용으로 변환하지 않는다. 실제 공장별 immediate access SOP와 시간표: not found.

## 3. 교통 시뮬레이션과 모빌리티 OR: 두 시계와 자원 배정의 분리

### 3.1 SUMO의 수치 스텝과 행동 스텝

[관행] Eclipse SUMO의 공식 Safety 및 Basic Definition 문서는 속도 결정이 이전 스텝의 교통 상태를 기준으로 동시 이루어지는 반면, 도로 edge 안의 차선 변경은 진행방향 앞쪽부터 순차 처리된다고 설명한다. 따라서 한 스텝의 모든 하위 활동에 같은 순서 규칙을 강제하지 않는다. 기본 스텝은 1초, 문서상 설정 범위는 0.001–1.0초; action-step-length로 차량 판단 간격을 수치 스텝과 분리하며 판단 간격은 스텝의 정수배여야 한다. 더 짧은 수치 스텝이 진입·차선 변경 검사 기회 등을 늘리고 계산시간을 증가시킬 수 있다고 명시한다. 출처: https://sumo.dlr.de/docs/Simulation/Safety.html ; https://sumo.dlr.de/docs/Simulation/Basic_Definition.html ; https://sumo.dlr.de/docs/Car-Following-Models/index.html . 공식 현행 문서, 논문 실험값 아님.

[도출/제안] 우리 모델에서 다음 세 시계를 명시한다.

- 물리 진행 격자 $\Delta_p$ [초] — 30, 15, 5, 1초는 제안 실험점.
- 정책 결정 시각 집합 $\mathcal T_d$ [초] — 기준판의 기존 결정 기회를 보존; 기준이 30초 주기라는 가정은 코드 확인 후 확정. 주기가 일정할 때 $\Delta_d=m\Delta_p$ ($m$ 정수).
- 장부 관측 집합 $\mathcal T_c$ [초] — 기존 30초 장부 관측/부과 방식을 보존하거나 동일 물리 단가의 시간 적분이라는 명시적 대안 팔.

[도출] 기존 판단 주기를 유지하는 실험에서 $\Delta_p=5$초, $\Delta_d=30$초라면 매 6번째 수치 스텝만 정책 호출(가상 산술). 모든 5초 스텝마다 재배차하는 실험은 별도 레버 변화다. SUMO 설계가 주는 근거는 시간척도 분리이지 특정 안전 틱의 수치가 아니다.

### 3.2 배치 매칭은 시간 해상도 변경과 다르다

Feng, Yiding; Niazadeh, Rad; Saberi, Amin, “Two-Stage Stochastic Matching and Pricing with Applications to Ride Hailing”, Operations Research 72(4), 1574–1594, 온라인 2023(학회 선행판 SODA 2021), https://doi.org/10.1287/opre.2022.2398 . [문헌/출판사 초록] 미래 요청의 확률적 정보를 이용하는 두 단계 매칭 알고리즘을 연구한다. 우리 적용에서는 가용 집합·공유 자원에 대한 배정 문제를 명시하는 관점만 가져온다.

Bao, Yiman; Gao, Jie; He, Jinke; Oliehoek, Frans A.; Cats, Oded, “A timely match for ride-hailing and ride-pooling services using a deep reinforcement learning approach”, Transportation Research Part C 187, 105644, June 2026. https://doi.org/10.1016/j.trc.2026.105644 ; https://www.sciencedirect.com/science/article/pii/S0968090X26001324 .

[문헌 실험] 2026년 논문은 매칭을 실행할 시점을 유한 horizon MDP로 정식화했다. Manhattan 택시 데이터 기반 실험에서 고정 시간창 비교점은 단독 승차 5/15/30/60초, 합승 10/20/40/80초, 대기 요청 수 기반 동적 창 20/40/60건. 출판사 highlights는 고정 및 규칙 기반 동적 방식 대비 합승 우회 지연 36.1%와 전체 대기시간 20.1% 감소를 보고한다. 정확히 어느 팔 대비 어떤 집계인지와 CI는 직접 원문 열기 403으로 not found; 검색 엔진이 제공한 출판사 §5.3 및 highlights에서 위 비교점만 확인했다. 이 개선율을 TAKT 기대 효과로 사용하지 않는다. 출처: 위 두 URL.

[제안] 같은 스냅숏에서 배차 후보 v [트럭]와 운송 요청 j [투어/운송 단위]를 모으는 대안 팔에서

$$\max_x \sum_{v,j} w_{vj}(S^{obs})x_{vj},\qquad
\sum_j x_{vj}\le1,\quad \sum_v x_{vj}\le1,\quad x_{vj}\in\{0,1\}.$$

$w_{vj}$는 기존 정책이 정의한 점수(그 정책의 단위), $x$는 해당 배정 여부(무차원). 불가능한 후보는 x=0; 실제 다품목/복수 배송·공유 도크·차량 운행시간·용량 제약은 추가해야 한다. 기존 정책에 점수 합 최대화가 없었다면 이 수식을 도입하는 것은 새로운 배차 정책이다. 순서 반증 실험에서는 기존 정책의 순위/결정 자체를 바꾸지 말고, 같은 후보·자원 충돌의 commit 순서만 통제한다. 대안 매칭의 연구 근거: https://doi.org/10.1287/opre.2022.2398 ; https://doi.org/10.1016/j.trc.2026.105644 .

[미정] 실제 배차 창 길이, 차량 해제의 물리 지연, 동시 후보 재검사 시간, 운송 혼합 비용을 위한 가중치: not found. 승차 호출 플랫폼의 거래 목적함수와 승객 대기는 자동차 공장의 all-BOM 제약·정지 비용과 동일하지 않다.

## 4. 동기 에이전트 시뮬레이션·제어: 상태 접근 그래프와 superdense time

### 4.1 상태의 인과성과 정합성을 따로 검증

Wen Jun Tan, Philipp Andelfinger, David Eckhoff, Wentong Cai, Alois Knoll, 2021, ACM SIGSIM-PADS, pp.57–68, “Causality and Consistency of State Update Schemes in Synchronous Agent-based Simulations”. 원문 https://mediatum.ub.tum.de/doc/1633500/document.pdf ; 서지 https://doi.org/10.1145/3437959.3459262 .

[문헌 실험/형식] 논문은 동기 ABS의 상태 접근 그래프로 업데이트 의존성을 분석하고, 인과 보전과 경쟁 해결을 별도로 다룬다. 교통 등 두 사례 실험에서 순차 실행의 의존성 기반 갱신이 높은 성능을 보였고, 병렬 실행에서는 메모리·시간 trade-off가 나타났다. 경쟁을 무조정 실행 순서에 맡기면 결정론 보장이 없었고, 결정론 필요 시 분산 조정 방식이 중앙 조정보다 대체로 빨랐다. Table 1은 무조정 1단계/비결정적, 중앙 pull/push 2단계/반복 가능/결정적, 분산 반복 및 비반복 1단계/결정적을 대조한다. 테스트 기계는 물리 24코어(2×12), 128GB RAM, GCC 4.9.3/OpenMP. 실제 그래프 수치 캡처가 실패하여 정확한 시간 비율은 not found. 출처: 원문 §5 및 Table 1/2, https://mediatum.ub.tum.de/doc/1633500/document.pdf .

[제안] TAKT에서 시간 부분순서 P와 상태 접근 충돌 그래프 G를 구분한다. 이벤트 e의 read/write 집합 R_e,W_e에는 자료뿐 아니라 미래 이벤트 생성, 원장, 로그 관측, RNG 소비, 예약 및 legal state를 포함한다. 무방향 충돌 후보 간선은

$$\{e,f\}\in G\quad\Longleftrightarrow\quad
(W_e\cap(R_f\cup W_f))\cup(W_f\cap R_e)\ne\varnothing.$$

P는 물리·생성·업무 선행 제약의 방향 DAG이며 G가 충돌한다는 이유만으로 e→f의 물리 인과를 새로 만들지 않는다. 비교불가능하지만 충돌 가능한 쌍만 우선 탐색한다. 숨은 효과가 없고 두 사건의 활성 여부도 서로 바꾸지 않을 때 G에 간선이 없는 사건은 교환 가능하다는 충분조건이다. 읽기/쓰기 집합은 구현의 모든 의미 있는 접근을 포착해야 한다. 근거: Tan et al. 원문; 탐색 방식은 §5의 DPOR 참고.

[제안] 행렬 대신 (time, stateKey, version, writerEvent, readerEvent) 로그를 남기면 다음 질문에 답할 수 있다. 배차 후보가 이전 트럭 상태 버전을 읽었는가? 생산 실패가 이미 확정된 재고 버전을 보지 못한 것인가? 같은 재고가 두 번 예약되었는가? 상태 충돌과 물리적 자원 경쟁을 분리할 수 있는가?

### 4.2 FMI 3.0/3.0.2: 시간 안에 논리 단계가 있는 제어 명세

Simon Thrane Hansen, Cláudio Ângelo Gonçalves Gomes, Masoud Najafi 등 13명, “The FMI 3.0 Standard Interface for Clocked and Scheduled Simulations”, Electronics 11(21), 3635, 2022. https://doi.org/10.3390/electronics11213635 ; 공개 원문 https://clagms.github.io/assets/pdfs/Hansen2022a.pdf . Modelica Association Project FMI, FMI 3.0(2022-05-10): https://fmi-standard.org/docs/3.0/ ; FMI 3.0.2(2024-11-27): https://fmi-standard.org/docs/3.0.2/ .

[확립/표준] FMI의 synchronous clocked simulation은 논리적으로 동시에 발생하는 사건을 clock과 event iteration으로 다룬다. Scheduled Execution은 외부 스케줄러에 모델 partition의 실행 관리를 드러낸다. Co-Simulation의 event mode는 하나의 물리 시각 내 여러 논리 instants를 처리할 수 있다. 표준에서 clock 간 특정 동시 활성이나 순서가 필요하면 importer의 의미론 계약으로 보장한다. FMI는 물류 우선순위를 정해주지 않는다. 출처: Hansen et al. §3–4; FMI 3.0.2 §2.2 및 §5.

[제안] 두 시간축 $\tau=(t,\mu)$, t [초], $\mu$ [무차원, 논리 순번], 사전식 순서 $(t,\mu)<(t',\mu')$ iff $t<t'$ 또는 $t=t',\mu<\mu'$. 물리 시간 경과 없이 다음 상태를 계산하는 반복 $S_{\mu+1}=F(S_\mu,E_\mu)$로 표현. $E_\mu$는 현 단계에 활성화된 사건들의 집합. 즉시 연쇄가 종료되고 모든 미처리 즉시 사건이 없을 때 물리 시간을 전진한다. 상태 equality만으로 종료를 판단하지 않는다(반복 발생 이벤트가 남아 있을 수 있음). cycle/무한 즉시 연쇄는 오류 또는 모델에 명시된 지연으로 처리하며 임의 30초 추가로 숨기지 않는다. 미세단계에서 비용을 한 틱씩 더하지 않는다.

한 가지 **후보 계약**(현장 확인 전, 전체 틱 순서는 고정 정답이 아님):

| 논리 단계 | 읽는 상태/내는 결과 | 가정 |
|---|---|---|
| 0 | t에 유효해진 외생 작업과 기존 물리 작업 완료의 event bag | 물리 timestamp/부모 검증 |
| 1 | 실제 승인된 재고 게시, 트럭/도크 해제의 원자 거래 | 원자 거래 경계가 같은 경우만 묶음 |
| 2 | 게시된 버전의 스냅숏, 생산/배차의 의도 생성 | 기존 현장 관측 시점이 이 단계일 경우에만 |
| 3 | 공유 자원 충돌 resolver, 적법성 재검증, 원자 commit | 기존 자원 우선권 유지 |
| 4 | 같은 시각의 후속 즉시 이벤트를 처리, 관측·장부 | 기존 관측 계약, 중복 부과 금지 |

생산 예약과 배차가 같은 재고를 요구한다면 둘 사이에 실제 업무 우선권이 있는지 확인한다. 동시 경쟁이라면 일관된 resolver가 필요하다. 전역 phase barrier가 서로 다른 공장의 실제 사건을 불필요하게 기다리게 하는지 점검하고, 가능한 경우 local conflict component 단위만 묶는다. 물리 시각을 바꾸지 않는 논리 순번은 임의 과거/미래 정보가 아니며, 실제 선후 정보가 없는 사건의 물리적 동시성을 증명하지 않는다.

[이전 불가] FMI 형식 명세 자체가 물류 모델 구현에 대한 적합성 인증은 아니다. 실제 TAKT clock/partition 지원, 현장 event-mode 상당 기능, 재고 승인 시각 not found. 공통 물리 엔진과의 접점은 인터페이스 설계 가능성이지 이미 구현되었다는 주장이 아니다.

## 5. 분산시스템 검증: 우연히 발견된 레이스를 재현 가능한 반례로

### 5.1 산업의 결정론적 시뮬레이션 테스트(DST)

Jingyu Zhou, Meng Xu, Alexander Shraer, Bala Namasivayam 등, “FoundationDB: A Distributed Unbundled Transactional Key Value Store”, ACM SIGMOD 2021, https://doi.org/10.1145/3448016.3457559 ; 공개 원문 https://www.foundationdb.org/files/fdb-paper.pdf (§4 및 §6.2); 공식 테스트 문서 https://github.com/apple/foundationdb/blob/main/documentation/sphinx/source/testing.rst .

[산업 사례] FoundationDB는 결정론적 시뮬레이션에 외생 고장을 주입하고, 검증 및 정확한 재생을 지원한다. 개발자의 논문은 시뮬레이션 재생에 로그 추가가 일반적으로 영향을 주지 않는다고 보고한다. 테스트 문서는 단일 프로세스에서 클러스터를 재현하고 순환 데이터의 정합성 검사를 예로 든다. 이는 특정 DB의 설계/운영 경험이지 물류 고장률의 추정법이나 테스트 완전성 증명은 아니다. 출처: 위 논문 및 공식 문서.

[최근 산업 사례] TigerBeetle, “Protocol-Aware Deterministic Simulation Testing”, 2026-08-20, 개발사 블로그 https://tigerbeetle.com/blog/2026-08-20-protocol-aware-dst/ ; Chaitanya Bhandari의 개발자 발표 https://antithesis.com/bugbash/talks/protocol-aware-deterministic-simulation-testing/ . 검색에서 확인한 개발사 글은 VOPR로 네트워크/저장장치 등 물리 상호작용을 통제하고, 운영 중 비싼 내부 불변식 검사까지 시뮬레이션에서 수행하는 접근을 소개한다. 웹 페이지 직접 열기는 cache miss였으므로 검색 발췌/발표 소개 수준, 정량 독립 검증 not found. 2026년의 방법적 참고이며 특정 제품의 성능 주장을 우리 엔진에 전용하지 않는다.

[제안] 물류에서 사용하는 것은 DB 엔진이 아니라 다음 검증 패턴이다.

$$I_{\text{qty}}(t)=Q_{\text{initial}}+Q_{\text{external-in}}+Q_{\text{produced}}
-Q_{\text{consumed}}-Q_{\text{external-out}}-Q_{\text{scrap}}
-Q_{\text{onhand}}-Q_{\text{in-transit}}-Q_{\text{other-owned}}=0.$$

수량은 품목별 동일 단위, 분류는 상호 배타적이어야 하고 실제 생산 변환은 BOM 기준으로 품목별 반영한다. 예약량은 실물과 중복 합산하지 않는다. 트럭별 동시에 활성 운송 할당 수 ≤1, 도크 점유 ≤용량, 예약량 ≤법적으로/업무상 가용한 수량, 배치 부분 소비 금지, 비용 사건의 유일 부과, 법규 카운터 불변도 검사한다. 안전 불변식과 진척(liveness)은 다르다. 안전 불변식이 만족해도 실재하지 않는 starvation이 생길 수 있어 가능한 배치의 실행 여부/재시도 시간을 따로 검사한다. 이러한 오라클은 본 보고서 설계이며 DB 근거는 https://www.foundationdb.org/files/fdb-paper.pdf 와 위 2026 발표다.

### 5.2 DPOR: 무의미한 순열을 줄이되 blocked 증거를 지우지 않는다

Michalis Kokologiannakis, Iason Marmanis, Viktor Vafeiadis, “Unblocking Dynamic Partial Order Reduction”, CAV 2023, LNCS 13964, 230–250. 공개 원문 https://link.springer.com/chapter/10.1007/978-3-031-37706-8_12 .

[형식/실험] 실행에서 경합하는 접근을 찾아 인과를 유지하는 다른 실행으로 역전하는 DPOR를 사용한다. Awamoche는 await/confirmation-CAS loop가 만들어내는 불필요한 중단 탐색을 피하며, 특정 프로그램 클래스에서 sound/complete/strongly optimal임을 제시한다. 데이터 구조 벤치마크에서 큰 성능 개선을 보고한다. 원문 §2.1의 간단 예시는 가능한 interleaving 5개를 독립 사건 교환에 따른 등가 클래스 3개로 나눈다. [주의] 물류의 genuine blocked work order는 검증 대상이다. 논문의 불필요한 막힌 탐색 제거와 실제 물류 차단 제거를 혼동해서는 안 된다. 출처: 위 공개 원문.

Frédéric Herbreteau, Sarah Larroze-Jardiné, Igor Walukiewicz, “Partial-Order Reduction Is Hard”, CONCUR 2025, LIPIcs 22, https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CONCUR.2025.22 ; https://doi.org/10.4230/LIPIcs.CONCUR.2025.22 . [형식, 초록 확인] stateful POR의 최적 근사가 일반적으로 어렵다는 복잡성 하계를 제시한다(P=NP가 아니라면 다항 인자 근사 알고리즘이 없다는 결과, 논문의 모델/가정 내). 이 때문에 현실적인 탐색에 휴리스틱이 필요할 수 있다. 모든 물류 DAG가 NP-hard라는 결론은 아니다.

Mohammad Hossein Khoshechin Jorshari, Michalis Kokologiannakis, Rupak Majumdar, Srinidhi Nagendra, “Optimal Concolic Dynamic Partial Order Reduction”, CONCUR 2025, https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CONCUR.2025.26 . [형식/초록] ConDpor는 Java의 동시성 선택과 데이터 선택을 함께 탐색한다. 실험은 작은 데이터 영역 전수 비교에 비해 큰 개선을 보고한다. 우리 쪽에서는 외생 fault/부하 선택과 순서 선택을 두 축으로 분리하는 설계 참고; 논문의 완전성은 우리 엔진의 완전성이 아니다.

Ao Li, Byeongjee Kang, Vasudev Vikram, Isabella Laybourn, Samvid Dharanikota, Shrey Tiwari, Rohan Padhye, “Fray: An Efficient General-Purpose Concurrency Testing Platform for the JVM”, OOPSLA 2025, https://doi.org/10.1145/3764119 ; 2025 preprint https://arxiv.org/abs/2501.12618 . [문헌 실험, preprint 초록 확인] 53개 기존 버그 벤치마크에서 random search로 JPF 대비 70%, RR chaos mode 대비 77% 더 많은 버그 발견을 보고했고 실제 프로젝트의 concurrency bug 18건을 발견했다. 버전별 테스트 수가 다른 자료가 있어 그 수는 여기서 채택하지 않는다. 정식 논문 직접 접근 not found; 위 preprint 수치만 사용. 핵심은 실제 동시성 primitive를 교체하지 않고 선택 스케줄을 통제한다는 점이다. 물류에서 버그 검출률이 70% 개선된다는 뜻은 아니다.

### 5.3 TAKT용 국소 DPOR 스타일 검사(제안/도출)

$P=(E,\prec)$는 같은 논리 경계의 인과 DAG, $\mathcal L(P)$는 선행 조건을 모두 만족하는 선형 확장 집합. 독립 교환 관계 $\sim$를 두 순열이 **인접하고 비교불가능하며 실행 상태에서 교환 가능한** 사건의 교환으로 연결될 때 정의한다. 모든 의미 있는 상태·출력·미래 사건·활성 여부가 동일함을 확인하는 경우에만 같은 등가 클래스로 제거한다.

$$F_f(F_e(S))\equiv F_e(F_f(S))$$

위 동등성은 재고 숫자만이 아니라 물리 상태·예약·원장·법규·event queue·정책 관측·결정 및 난수 사용의 의미 동등성이다. 독립성이 상태 의존일 경우 실행마다 재평가한다. 실제 실행 가능한 사건만 준비 집합에 둔다. 그러나 한 순서에서만 의도가 거절되는 경우는 증거이며 탐색 대상에서 버리지 않는다.

합성 예: 4개 사건 A,B,C,D 중 A,B만 서로 비가환이며 C,D가 모두와 독립이면 전수 24개 대신 A→B, B→A 두 대표 클래스를 비교할 수 있다(다른 선행 제약이 없다는 가정). 모든 사건이 비가환이면 감소 보장 없음. 이 수치는 본 보고서의 산술 예, 근거 https://link.springer.com/chapter/10.1007/978-3-031-37706-8_12 ; https://doi.org/10.4230/LIPIcs.CONCUR.2025.22 .

실행 순서: (1) 기준 trace에서 state access/인과 간선/결정 스냅숏 수집, (2) 최초 비교불가능 충돌 지점으로 restore, (3) 원래 의미에서 허용되는 반대 순서만 실행, (4) 최초 비동등성의 원인과 blocked 여부를 기록, (5) 필요한 후속 분기만 진행. 원래 오류를 재현하는 최소 witness를 유지하되 실제 blocked가 사라지는 축소는 금지한다. 제한된 depth/branch budget 탐색 결과는 존재 반증 또는 탐색 범위 내 검증이지 전체 무결성 증명은 아니다.

## 6. 시장설계·MARL: 숨은 순서 우위, 실패 메시지, 동일 정보의 보장

### 6.1 금융시장에서는 실패한 시도까지 관측

Matteo Aquilina, Eric Budish, Peter O'Neill, “Quantifying the High-Frequency Trading ‘Arms Race’”, Quarterly Journal of Economics 137(1), 493–564, 2022(온라인 2021), https://doi.org/10.1093/qje/qjab032 ; 원문 https://academic.oup.com/qje/article/137/1/493/6368348 .

[문헌 실험] 영국 거래소 메시지 데이터에서 성공하지 못한 거래·취소 시도도 이용해 레이스를 식별했다. FTSE 100 종목당 약 1회/분, 레이스 지속시간의 최빈 범위 5–10 μs, 거래량 약 20%가 레이스 관련, 상위 여섯 기업이 승패 참여의 80% 이상이라는 보고다. 논문의 17% 유동성 비용 감소 수치는 레이스 제거의 추정 반사실이며 현장 변경의 무작위 실험 효과가 아니다. 위 논문 초록 및 §I.

[이전] 성공한 배차/하역/생산만 로그하면 경쟁에서 밀린 후보, 해제 전에 조회하여 제외된 차량, 재고 버전 때문에 실패한 배치가 보이지 않는다. 따라서 모든 시도에 request_id, snapshot_version, eligible 후보 집합, rejection_reason, winner_id, resource_key, 시각 및 결과를 남긴다. 시장 연구의 microsecond 수치나 거래 비용 절감률은 전혀 전용할 수 없다. 경쟁자가 전략적으로 레이스를 선택하는 금융시장과 물류 엔진 내부의 비의도적 정렬 편향은 원인이 다르다.

[논쟁/미정] 배치 경매가 모든 시장에서 최적인지는 위 논문이 확립하지 않는다. 문헌 비교의 핵심은 경쟁 규칙을 명시했을 때 우선권 가치가 달라지고 실패한 시도를 관측해야 평가 가능하다는 것. 물류에서는 실제 예약 순서가 존재하면 그것을 존중해야 한다. 배치 매칭은 새로운 정책일 수 있어 별도 팔로 평가한다.

### 6.2 다중 에이전트 강화학습의 관측 누설

J. K. Terry, Benjamin Black, Nathaniel Grammel, Mario Jayakumar 등, “PettingZoo: A Standard API for Multi-Agent Reinforcement Learning”, NeurIPS 2021. 원문 §4.2 https://proceedings.neurips.cc/paper_files/paper/2021/file/7ed2d3454c5eea71148b11d0c25104ff-Paper.pdf ; 공식 API https://pettingzoo.farama.org/main/api/aec/ ; https://pettingzoo.farama.org/main/api/parallel/ .

[문헌/관행] PettingZoo의 AEC API는 순차 관측·행동을, Parallel API는 동시 행동·관측을 표현한다. 논문은 같은 공간을 요구한 두 에이전트 중 목록의 앞쪽이 항상 이기는 경우 등 숨은 tie-breaking의 문제를 제시한다. AEC에서 Parallel로 바꾸려면 cycle 마지막에만 환경을 갱신하는 등의 조건이 있다. 이는 순차 API를 사용하면 물리 모델의 모든 동시성 결함이 자동 제거된다는 주장이 아니다. 출처: 위 원문 §4.2, API 문서.

[도출] 두 배차 결정의 공통 관측 상태를 $S^*$라 하자. 동시 모델은 $a_i=\pi_i(S^*)$, $S'=F(S^*,a_1,a_2)$이고, 실제 순차 모델은 $a_1=\pi_1(S^*)$, $S_1=F_1(S^*,a_1)$, $a_2=\pi_2(S_1)$, $S'=F_2(S_1,a_2)$이다. 두 모델의 정보 집합은 다르다. 동일 틱이라는 이유만으로 결과가 같아야 하는 것은 아니다.

[제안] 정책 A/B 각각 같은 관측 계약과 접근 가능한 정보 버전을 적용한다. 이전 정책이 만든 상태 차이는 유지하지만, 한쪽만 하역 후 확정된 재고나 방금 해제된 트럭을 먼저 보도록 엔진이 숨은 정보를 주지 않는다. 정책의 순위 tie와 엔진 tie를 구분한다. 의미가 실제 순차라면 순차 계약을 그대로 공개하고 다른 정책에도 동일하게 적용한다. 학습형 정책이 있다면 고정 comparator에서 우연히 유리한 배열 인덱스를 학습할 가능성을 검사하기 위해 ID relabel/순서 스트레스를 validation에 포함한다(가설; TAKT 학습 여부와 실측 not found).

## 7. 최근 DEVS 성능 진전과 공개 구현의 사용법

### 7.1 지정 seed 세 건의 재확인(중복 최소화)

| 원문 | 확인 범위와 인접 분야 접점 |
|---|---|
| Neil McGlohon & Christopher D. Carothers, WSC 2021, https://ieeexplore.ieee.org/abstract/document/9715459 | IEEE 초록 재확인: 별도의 tie 시드로 인과성을 보전하면서 순서 탐색; 상세 수치/원문은 기존 보고서 https://informs-sim.org/wsc21papers/005.pdf 참조 |
| Andrea Piccione & Alessandro Pellegrini, DS-RT 2023, https://ieeexplore.ieee.org/abstract/document/10305602 | IEEE 초록 및 저자 공개 PDF 검색: payload 비트 기반 결정론 및 큐 관리 비용; https://www.alessandropellegrini.it/publications/Pic23c.pdf . 재현성과 모델 타당성 구별 |
| John M. Carboni, AFIT 석사논문 2019, https://scholar.afit.edu/etd/2249/ | 기관 초록 재열람: AFSIM과 Classic DEVS/PythonPDEVS의 명시적 선택 검토. 정량 표/원본 시험 코드 not found. 2021–2026 밖의 seed 연결 근거 |

### 7.2 새 문헌: DEVStone의 검산과 실행비 절감

José L. Risco-Martín, Saurabh Mittal, K. Henares, Román Cárdenas, Patricia Arroba, “xDEVS: A toolkit for interoperable modeling and simulation of formal discrete event systems”, Software: Practice and Experience, 2022 온라인, https://doi.org/10.1002/spe.3168 ; https://iscar-ucm.github.io/xdevs/ . [문헌 실험/도구] 출판사 검색 발췌는 Python chained simulator에서 동시 다중 메시지/많은 coupling의 공유 메모리 최적화, 선행 연구에서 동기화 오버헤드 최대 40% 감소, DEVStone LI/HI/HO 깊이/폭 100–1200, 간격 50 실험을 설명한다. 해당 40%는 전체 실행속도 40% 증가가 아니다. 직접 출판사 열기 403이라 개별 표의 정확한 재검증 not found. 공식 매뉴얼 및 GitHub 코드로 실제 API/예제를 확인했다.

José L. Risco-Martín, Saurabh Mittal, Juan Carlos Fabero, Marina Zapater, Román Hermida, “Reconsidering the performance of DEVS modeling and simulation environments using the DEVStone benchmark”, arXiv preprint 2024-02-08, https://arxiv.org/abs/2402.05483 . [문헌/원문 텍스트 확인] 발생 이벤트 수에 대한 새 수식을 제공하고 HOmod 대안 HOmem을 제시하며, 두 하드웨어 플랫폼에서 다섯 DEVS 시뮬레이터의 성능과 메모리를 비교한다. HOmem은 계산·메모리 요구를 비슷하게 두면서 분석을 용이하게 하는 목적이다. 최종 출판 venue 및 HOmem 공개 독립 실행 경로 not found. 측정 이벤트 개수가 잘못된 벤치마크의 초당 처리량은 비교 기준이 될 수 없다는 점을 우리 검산에 반영한다.

Román Cárdenas, Patricia Arroba, José L. Risco-Martín, “Lock-free simulation algorithm to enhance the performance of sequential and parallel DEVS simulators in shared-memory architectures”, Journal of Parallel and Distributed Computing 203, 105105, September 2025, https://doi.org/10.1016/j.jpdc.2025.105105 ; https://www.sciencedirect.com/science/article/pii/S0743731525000723 . [문헌 실험, 출판사 초록/highlights] 전이 방문 수를 줄이고 work-stealing 기반 두 병렬 구현을 제안했으며, xDEVS/DEVStone의 계산집약적 복잡 모형에서 90% 초과 병렬 효율을 보고한다. 효율의 정확한 실험별 코어수/표/원시 데이터 및 코드 링크 상세는 not found. 표준 병렬 효율의 정의는 $E_p=T_1/(pT_p)$ (p는 worker 수, T는 동일 작업 wall seconds, 무차원)이다. 논문 표가 이 정의에 어떤 baseline을 쓰는지는 확인 못했으므로 90%를 TAKT 속도 예측치로 사용하지 않는다. 이는 lock-free 구현이 물리적 tie 편향을 제거했다는 결과도 아니다.

### 7.3 공개 구현과 새 비교 벤치마크

| 구현/자원 | 확인 및 활용 | URL |
|---|---|---|
| ROSS v8.0.0 | 공식 릴리스: model/core RNG 분리 및 영지연 tie, 사용자 priority. PHOLD 소스 디렉터리 GitHub API 재확인(phold.c, phold.h, CMakeLists.txt). | https://ross-org.github.io/announcement/release-8.0.0.html ; https://github.com/ROSS-org/ROSS/blob/v8.0.0/models/phold/phold.c |
| ROSS Event-Ties/Stress | 정수 동시 사건, 영지연 사슬/트리의 논문 참고. 원본 재현 전용 모델 소스 not found. | https://arxiv.org/abs/2105.00069 ; https://nmcglo.com/public-files/papers/2021_arxiv_ordering.pdf |
| xDEVS Python | 실제 Simulator.deltfcn 소스에서 입력이 있고 현재 시각이 time_next이면 deltcon(), 외부 입력만 있으면 deltext(), 내부 전이면 deltint() 분기 확인. | https://github.com/iscar-ucm/xdevs.py/blob/main/xdevs/sim.py |
| xDEVS DEVStone | devstone.py, generator.py, main.py, pystone.py 존재를 API 재확인. 이벤트 수 오라클 및 속도 벤치마크 확장. | https://github.com/iscar-ucm/xdevs.py/tree/main/xdevs/examples/devstone ; https://arxiv.org/abs/2402.05483 |
| xDEVS queueing example | 공식 매뉴얼의 queueing system example, parallel example; 독립 참조 모델 작성용. | https://iscar-ucm.github.io/xdevs/ |
| PythonPDEVS | 기존 보고서 및 AFIT에 나온 참조 구현. 이번에는 DEVS 새 연구 및 xDEVS 코드가 주된 보강. | https://msdl.uantwerpen.be/documentation/PythonPDEVS/ ; https://scholar.afit.edu/etd/2249/ |

코드 검증 범위는 읽기 및 API 디렉터리 조회이며 실행/빌드/라이선스 세부 검증은 하지 않았다. TAKT 엔진 교체 없이 참조 오라클로 사용한다.

[제안] 새로운 벤치마크 축:

| ID | 인접 분야 유래 | 입력과 오라클(합성) |
|---|---|---|
| Q-BOUND | 이산시간 큐 | AF/DF, 즉시/지연 접근, full/empty 경계; 계약별 기대 잔량 및 거절 일치 |
| CLOCK-0 | FMI | 동일 물리 시각의 영지연 fan-in/fan-out, logical iteration; 물리 시간 불변, 부모 선행, 무한 즉시 연쇄 경보 |
| SNAP-PAIR | SUMO/MARL | 동일 두 요청, 같은 스냅숏 버전; 순차 팔과 동시 팔 구별; double reservation 0 |
| RACE-LOG | 금융 메시지 | 성공 1건, 실패 1건의 동일 자원 경합; 시도/실패 reason 100% 보존(합성 기대) |
| POR-CHECK | DPOR | 4개 사건 중 한 비가환 쌍, 전수 24와 대표 2 비교; 불변식 위반 집합이 일치하는지 확인 |
| DST-LEGAL | DB DST | 법규 한계/휴식 완료/차량 release, 하역 후 도크 해제, 배치 재시도; 안전·진척 검사 및 정확 재생 |
| PERF-DENSE | ROSS/DEVStone | 저밀도 PHOLD 대조, 고밀도 동시 fan-in, 모델 크기 및 충돌률 변화; 실행 의미와 이벤트 수 먼저 검산 후 비용 |

근거: https://doi.org/10.1155/2023/6620393 ; https://fmi-standard.org/docs/3.0.2/ ; https://sumo.dlr.de/docs/Simulation/Safety.html ; https://pettingzoo.farama.org/main/api/parallel/ ; https://doi.org/10.1093/qje/qjab032 ; https://link.springer.com/chapter/10.1007/978-3-031-37706-8_12 ; https://www.foundationdb.org/files/fdb-paper.pdf ; https://arxiv.org/abs/2402.05483 .

[도출] 비교 성능은 $v=N_{\rm committed}/T_{\rm wall}$ [events/s], $r=T_{\rm arm}/T_{\rm sealed}$ [무차원], 메모리 peak [bytes], conflict component당 분기 수 및 상태 복원 횟수. 이벤트 재실행은 committed와 별도 카운터; 논리 microstep 수, 각 phase의 CPU/wall seconds, 원장 및 로깅 비용을 분해. 서로 다른 의미론으로 결과가 달라진 팔을 처리율로만 우열 비교하지 않는다. 실제 TAKT 수치 not found.

## 8. 통계·ML 평가: 스트레스 검출과 배포 효과 추정을 분리

### 8.1 최근 ML의 평가 개선

Rishabh Agarwal, Max Schwarzer, Pablo Samuel Castro, Aaron C. Courville, Marc G. Bellemare, “Deep Reinforcement Learning at the Edge of the Statistical Precipice”, NeurIPS 2021, https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; 저자 설명 https://psc-g.github.io/posts/research/rl/precipice/ .

[문헌 실험] 여러 RL benchmark에서 점추정만으로 한 결론과 불확실성을 고려한 결론이 달랐다고 보고하며, 층화 bootstrap CI, performance profile, interquartile mean(IQM) 등을 제안한다. 저자 설명의 Atari 사례는 일부 집계에 대해 적은 run에서 CI를 비교하지만, 이를 우리 실험의 보편적 최소 반복수로 쓰지 않는다. 출처: 위 논문 초록 및 저자 설명.

[제안] IQM이나 wins 비율은 보조 지표다. 상하 25%를 제외한 IQM은 희귀하지만 비용이 큰 고장의 영향을 줄이므로 기존 총비용 기대값의 대체물로 적합하다고 단정하지 않는다. 법규/새 blocked 같은 hard guard는 집계량으로 희석시키지 않는다.

### 8.2 세 개의 추정 대상과 독립 표본 단위

[제안] h: 사전 고정한 판×부하×외생 고장 층(서로 배타적), s: 독립적으로 생성한 외생 시나리오 seed/block, r: 순서 선택 키, d: 물리 해상도, a: 정책 A 또는 B. 모집단은 실제 운영 분포 또는 지정된 합성 시험 모집단 중 어느 것인지 기록한다. 배포 비중 $w_h$는 무차원, $\sum_h w_h=1$. 실제 배포 판 비중/희귀 고장 발생률/순서 확률 not found. 스트레스 선정 빈도는 배포 비중이 아니다.

$$D_{hsrd}=C_{A,hsrd}-C_{B,hsrd}\quad[\text{비용단위}],\quad
D^O_{hsrd}=100(O_{B,hsrd}-O_{A,hsrd})\quad[\text{pp}].$$

$O$는 horizon 내 due 작지 중 정시 종료의 비율, 분모는 해당 due 작지 수(공통 외생 수요, 0인 run 처리 규칙 사전 선언). 양수는 후보 개선. 기존 장부 비용 그대로.

1. $\theta_{\rm deploy}(d)=\sum_h w_h E_{s,r\mid h}[D_{hsrd}]$: 선언한 배포 분포의 평균 개선. 실제 순서 분포가 미정이면 배포 효과를 주장할 수 없으며 명시된 실험 분포의 결과로 표현한다.
2. $\theta_{\rm test}(d)=H_s^{-1}\sum_h E_{s,r\mid h}[D_{hsrd}]$: 고정된 H_s개 시험 층의 동일 가중 평균. 배포 대표성 없음.
3. $D_{\rm min}(h,s,d)=\min_{r\in R(h,s,d)}D_{hsrd}$: 고정 시나리오에서 탐색한 허용 순서의 최소 개선. 전수 아닐 때 표본 최소이며 진짜 worst case의 상계(더 작은 값이 있을 수 있음). 의도적인 경합 순서 탐색은 반증을 위한 것이지 무작위 표본이 아니다.

[도출] 중첩 짝 표본은 $Z_{hs}=m_{hs}^{-1}\sum_r D_{hsrd}$, $\widehat\theta=\sum_h w_h n_h^{-1}\sum_{s=1}^{n_h} Z_{hs}$. $m_{hs}$는 순서 반복수, $n_h$는 독립 외생 시드 수. 여러 r/해상도/정책을 수행해도 n_h는 증가하지 않는다. 층 간 공통 seed라면 실제 독립 블록을 함께 묶는다. 서로 다른 h의 독립 시드 block을 고정 층 내에서 복원추출하고, block의 기준판 및 모든 후보·해상도·순서 조건 결과를 함께 가져와 차이를 재계산한다. 교차 공통 tie 시드를 별도 모집단으로 추론하려면 교차 설계/공분산이 필요하며 이 간단 bootstrap을 무조건 적용하지 않는다. 근거: https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; https://psc-g.github.io/posts/research/rl/precipice/ ; 기존 보고서 §10 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X022/webgpt.md .

[도출] 기존 보고서의 평균·CI에 더하여 배포 가중 성과 프로파일을 보조로 정의:

$$\widehat P_d(z)=\sum_h \frac{w_h}{n_h}\sum_s\frac{1}{m_{hs}}\sum_r {\bf 1}(D_{hsrd}>z).$$

z는 비용단위의 개선 문턱; P는 무차원 비율. 정시율은 pp 단위로 별도. 적응적·편향적 순서 탐색의 결과에는 이 확률 추정량을 적용하지 않고 발견 비율이라고 명시한다. 공장 전체 비용이 큰 판이 평균을 지배할 수 있으므로 동일 가중 판·실제 가중 비용·판별 결과를 병기한다. 상대 개선을 사용하면 분모 C_A>0, 각 run 상대비의 평균과 총비용 비율을 구분.

### 8.3 무작위 스케줄러와 CRN은 별개

[확립/제안] 두 정책의 외생 수요/고장/여행시간 latent draw를 대응시키는 공통 난수와, 동일 시각 경쟁의 순서를 선택하는 난수 키는 서로 다른 역할이다. ROSS v8.0.0이 core/model RNG를 분리한 실제 선례: https://ross-org.github.io/announcement/release-8.0.0.html .

$$K_{\rm exo}, K_{\rm tie}, K_{\rm policy}\quad\text{별도 도메인};\qquad
u_e=\mathrm{PRNG}(K_{\rm tie},\mathrm{stableEventID}(e)).$$

$u_e$는 단위 없는 우선권 값, 이벤트 ID는 물리적으로 같은 업무·발생 원인에 대응하는 안정적 키. 정책 자체가 달라 생성되지 않은 사건에는 억지로 대응 난수를 만들지 않는다. 공통 대응이 불가능한 정책 고유 사건은 고유 키로 기록한다. 실제 RNG 독립성 및 키 생성은 구현 확인 사항.

[도출] 준비 집합에서 균일하게 하나씩 뽑는 것이 전체 선형 확장의 균일 표집을 보장하지 않음을 합성 예로 확인: A≺C, B 독립이면 ABC, ACB, BAC 세 가지. 처음 A/B를 1/2씩 뽑고 A 뒤 B/C를 1/2씩 뽑으면 각각 1/4, 1/4, 1/2이다. 작은 DAG에서 정확한 uniform extension이 필요하면 $N(P)$를 남은 부분순서 선형 확장 수로 놓고, 준비 사건 e를 $N(P-e)/N(P)$로 선택하는 재귀를 사용한다. N은 개수, 확률은 무차원. 큰 DAG에서는 정확한 수 계산 비용 때문에 분포를 명시한 랜덤 우선권/DPOR 스트레스와 별도로 취급한다. 이는 수학적 도출이며 ROSS가 모든 선형 확장에 균등분포를 보장한다는 주장 아님.

[제안] 사전 고정한 확인 seed set과 새로운 후보를 찾는 탐색 set을 분리한다. 공유 기준판을 여러 비교에 복제해 표본수 증가처럼 계산하지 않는다. 전체 후보 벡터의 paired covariance 보존, 확인적 claim 목록 및 다중비교 조정, CI 방법·수준·사전 마진 기록. 실제 표본수/배포 가중치/마진은 not found. 기존 보고서의 판정 계약을 그대로 적용한다.

## 9. 프로젝트 적용 절차 — 새 기법과 기존 정책·장부를 섞지 않는 반증

### 9.1 세 종류의 계약과 시험 팔

다음은 본 연구의 제안이지 적용 완료 상태가 아니다. 계약 K0(기존 구현): 아무 것도 수정하지 않은 30초 기준 comparator와 관측/비용. K1(순서 실험): K0의 물리 조건을 유지하되 인과적으로 비교불가능한 사건의 순서만 외부 제어 가능하게 한다. K2(명시 의미론 대안): 현장 SOP에 맞춘 원자 phase/충돌 처리 및 관측 버전; K0와 달라지면 변경 이유를 명시하여 새 기준판도 병기한다. K3(새 정책): 새로운 매칭 창·점수·결정 빈도, 다른 ledger 등을 별도로 표시한다.

| 팔 | 외생 입력 | 결정 | 사건 규칙/해상도 | 목적 |
|---|---|---|---|---|
| A0 | 봉인 | 기준/후보 기존 | K0, 30초 | 현재 재현성·비용 |
| L | 동일 checkpoint와 외생 trace | 의도/관측 시각 고정 | K1, 허용 인접 swap | 최초 순서 원인·불변식 |
| P | 공통 seed/키 | 정책마다 재계산 | K1, 랜덤 tie 및 역 ID, 30초 | 순서×정책 상호작용 |
| F | 동일한 연속 잠재 draw | 같은 물리 판단 cadence | K1, 15/5/1초 | 양자화 민감도 |
| X | 동일 외생 분포 | 동일 정책·관측 계약 또는 변경 명시 | K2, 30초와 finer | 의미론 수정 효과 |
| ALT | 명시적 변경 | 정책/장부 변경 | K3 | 별도 실험 |

해상도 시험점은 제안. 시간 입력이 이미 30초 정수로만 남아 있다면 더 미세한 원래 시각을 복원할 수 없다. 이 경우 finer tick 실험은 기존 경계에 사건을 유지하는 grid test와, 명시한 sub-tick timing 분포를 도입하는 새로운 입력 가정 sensitivity test를 구별한다. 임의 jitter로 부모 선행이나 관측 가능한 timestamp를 뒤집지 않는다. 관련 근거: https://sumo.dlr.de/docs/Simulation/Basic_Definition.html ; https://fmi-standard.org/docs/3.0.2/ ; https://informs-sim.org/wsc21papers/005.pdf .

### 9.2 동일 행동의 국소 반증 프로토콜

1. 사건 전 checkpoint에서 상태, 이벤트 큐, 외생 난수, 정책 난수, 순서 난수, 원장, 법규 카운터, 결정 snapshot의 해시와 원본을 저장.
2. 실제 물리 시각·부모·업무 precondition으로 P를 작성. G 접근 충돌 그래프 및 활성 조건을 기록.
3. 원래 의도와 관측 계약을 보존하고 비교불가능한 사건의 실행 선택만 바꾼다. 원래 의도가 새 순서에서 불가능해지면 infeasible-intent 증거로 남기고 불법 실행을 강제하지 않는다. 자동 재시도 규칙이 K0에 있으면 그대로 적용.
4. 최소 witness를 저장: event_id, before/after snapshot, attempted/committed 여부, candidate set, 실패 이유, 첫 divergence와 물리 시각, 원장 차이, 법규/blocked. 의미론상 허용되지 않는 순서는 제외 근거를 함께 기록.
5. 실제 유효 재고/트럭이 임의 순서로만 보이지 않아서 배치/배차가 실패하는지 확인. 물리 승인·관측 경계가 미정이면 '인공 기아 확정'이 아니라 '순서 민감 기아'로 분류.

근거: https://link.springer.com/chapter/10.1007/978-3-031-37706-8_12 ; https://www.foundationdb.org/files/fdb-paper.pdf ; https://doi.org/10.1093/qje/qjab032 ; https://doi.org/10.1155/2023/6620393 .

### 9.3 해상도·장부와 법규 보존

[도출] 기존 정지 단가 $c_{\ell,30}$ [비용단위/(라인·30초)]이고 기존 장부가 물리 시간의 정지 비용률을 근사한다는 가정을 별도로 선언한 경우, 비교 진단용으로

$$C_{\rm idle}^{\rm duration}=\sum_\ell c_{\ell,30}\sum_k {\bf1}(\text{starved}_{\ell,k})\Delta_p/30.$$

그러나 기준 장부가 30초 경계의 이산 표본을 부과하는 계약이면 그대로 유지한 주평가 $C_{\rm idle}^{K0}=\sum_{\ell,t\in\mathcal T_c}c_{\ell,30}{\bf1}(\text{starved}_{\ell,t})$와 위 duration 진단을 별도 표시한다. 더 미세한 정지 시간 부과 자체를 조용히 새 ledger로 바꾸지 않는다.

지각의 기존 종료시 부과 $C_{\rm late}=\sum_{j:\,closed}q_j c_{j,30}\max(0,k^{close}_{j,30}-k^{due}_{j,30})$. q_j [수량], c [비용단위/(수량·30초)], k [기존 틱]. 미종료는 기존 부과 0을 유지하고 별도 backlog 진단. finer tick의 연속 시간 지각을 계산하려면 $(t_{close}-t_{due})_+/30$라는 환산을 별도 가정/장부 팔로 선언해야 한다. rounding·종료 horizon 경계까지 기존 계약에 맞춘다. 연료/임금/재고 보유료 등 시간 기반 항목도 동일한 원칙을 사용한다.

법규 및 차량/공장의 실제 소요시간은 초 단위로 비교하고 기존 30초 판의 규칙/경계가 그대로인지 검증. 단순 tick count를 새 $\Delta_p$에 그대로 복사하지 않는다. 실제 시간/판정 계약 재검증 not found. 내부 조건의 외부 공개 URL not found; 보존 원리의 참고: https://sumo.dlr.de/docs/Simulation/Safety.html ; https://fmi-standard.org/docs/3.0.2/ .

### 9.4 진단 지표와 반증 규칙

[도출/제안] 계측 대상으로 선언한 동시 경합 시도 집합 J에서

$$p_{\rm orderfail}=\frac{\#\{j\in J:\text{고정 의도에서 순서만 바꿔 실패/성공 전환}\}}{|J|}.$$

단위 없는 비율; 분모는 합성이나 실제 시도 집합의 고유 ID, 분모 0이면 NA. 물리적 계약에 의해 이미 가능했어야 한다는 증거가 있을 때만 인공 기아로 판정. 그렇지 않으면 경쟁 민감성. 경합 시도에 대한 통계는 원인 진단이며 시드 독립 반복 수가 아니다.

$$D_{\rm span}(h,s,d)=\max_r D_{hsrd}-\min_r D_{hsrd},\quad
I_{\rm flip}={\bf1}(\min_r D_{hsrd}<0<\max_r D_{hsrd}).$$

D_span [비용단위]; I_flip [0/1]. 실제 숫자 오차/실질 차이 마진은 사전 계약 적용. 해상도 차이 $J_{hs}(d,d')=\overline D_{hs,d}-\overline D_{hs,d'}$ [비용단위], OTIF 차이는 pp. 같은 외생 블록으로 계산, 순서 분포 명시. 순서만으로 신규 blocked/불변식 위반을 발생시키면 witness ID와 원인 남김.

| 증거 | 판정 |
|---|---|
| 단일 고정 comparator에서 반복 완전 동일 | 재현성 통과만. 물리 정당성/순서 중립성 미입증 |
| 명세상 교환 가능 사건에서 trace/관측/원장 차이 | 의미론 결함 후보, 재생 반례 등록 |
| 순서만 바꿔 유효 재고/차량이 인위적으로 사용 불가, 신규 blocked 발생 | 강건·안전 정책 주장 반증/보류; 수정 후 새 기준판과 재시험 |
| 허용 순서의 정책 개선 부호 반전 | 순서 불변 개선 주장 반증. 평균 개선 주장은 별도 추정 가능하나 기존 승격 보류 |
| fine tick에서만 결과 변화 | 순서 양자화/관측 계약/결정 빈도/장부 변환이 혼입했는지 구분. 실험 범위 밖 보장 금지 |
| 짝 CI가 기존 계약을 충족하지 않음 | 불충분. 동등성/우월성 임의 선언 금지 |
| 확인 모집단·정책·장부·법규·blocked·순서·해상도 판정 모두 통과 | 그 범위 내에서만 승격 후보. 미탐색 순서의 부재 증명 아님 |

근거: https://informs-sim.org/wsc21papers/005.pdf ; https://link.springer.com/chapter/10.1007/978-3-031-37706-8_12 ; https://doi.org/10.1145/3437959.3459262 ; https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html . 판정 조건 자체는 사용자 계약에 맞춘 제안이다.

## 10. 지식 베이스에 추가할 증거 및 조사 한계

일반 보고서의 claim schema에 추가: boundary_contract_id, physical_time_source, observation_phase/version, action_cadence, ledger_sampling_cadence, conflict_graph_version, admissible_schedule_definition, schedule_sampler_version/distribution, conflict_component_id, fixed_intent_id, unsuccessful_attempts_ref, causal_edge_reason, first_divergence_witness, invariant_id, liveness_check, state_equivalence_scope, search_budget, explored_equivalence_classes, proof_vs_sample, benchmark_event_count_oracle, deploy_vs_stress_estimand, shared_baseline_id, independent_block_id, paired_covariance/CI, ledger/legal/demand hash. 이 레코드를 통한 추적은 제안이며 실제 기존 KB 스키마 확인 not found.

| 필요한 추가 근거 | 결과 |
|---|---|
| TAKT 실제 동시성 발생률, 현재 event comparator, 실제 데이터 접근/원장 로그 | not found; 엔진 분석/실행은 본 연구 범위 밖 |
| 물류 현장별 하역 완료·재고 승인·트럭 해제의 sub-tick 순서 및 관측 SOP | not found |
| 30초 자동차 인바운드 물류에서 이 순서만 바꾼 정량 비용/OTIF 연구 | not found |
| 정답 tie 확률 분포, deployment 층 비중, 최소 안전 해상도 | not found |
| AFIT 논문 원시 모델·표, ROSS Event-Ties/Stress 원본 공개 코드 | not found |
| Tan/PettingZoo PDF 스크린샷 | web screenshot 시도 cache miss, 텍스트 원문/서지로 확인. 정량 그림값을 임의 추출하지 않음 |
| FoundationDB/Hansen PDF | 공개 원문 텍스트 및 표지 screenshot 확인 |
| El-Taha, xDEVS 2022, Bao 2026 출판사 전문 직접 열기 | 403; 출판사 검색 발췌/공식 매뉴얼·서지까지, 세부 표별 수치 not found |
| Fray 최종 논문 전문, TigerBeetle 2026 직접 열기 | 접근 실패; preprint 초록 및 공식 검색 발췌/발표 소개만 활용 |
| 2025 DEVS 병렬 성능의 세부 원시 데이터/코드 재실행 및 2024 HOmem 독립 실행 | not found |
| 본 연구의 실제 TAKT·ROSS·DEVS 실행값, 정책 부호 반전·인공 기아 건수 | 실험 미수행, not found |

검색 범위: discrete-time queues early/late arrivals, synchronous ABS state access graph, FMI clocked simulation, SUMO step/action length, ride-hailing matching windows, deterministic simulation testing, DPOR 2023–2025, Fray, DEVStone 2024–2025, MARL race conditions, RL uncertainty, latency arbitrage, TigerBeetle 2026. 학술 원문 및 공식 문서 중심이며 모든 2021–2026 문헌의 체계적 완전 검색은 아니다. 현장 우선순위/phase·해상도 점·통계 프로파일·테스트 설계는 사용자의 기존 제약을 보존하는 방향으로 연구자가 제안한 사항이며, 실제 채택 결정은 하지 않았다.

## 11. 최종 표 — 이웃 분야 관점이 우리 사례에서 바꾸는 것

| 권고 | 추가로 바뀌는 것 | 근거 URL |
|---|---|---|
| A1. 슬롯 계약 | 해제/입고 먼저라는 관행을 자동 정답으로 삼지 않고 즉시/지연 접근 및 관측점 명시 | https://doi.org/10.1155/2023/6620393 |
| A2. 세 시계 분리 | 물리 해상도, 배차 판단 간격, 장부 관측 간격을 독립 변수로 관리 | https://sumo.dlr.de/docs/Simulation/Safety.html ; https://sumo.dlr.de/docs/Simulation/Basic_Definition.html ; https://doi.org/10.1016/j.trc.2026.105644 |
| A3. 새로운 매칭은 별도 팔 | 원자 commit과 최적화 정책 변경을 분리, 기존 배차 점수 보존 | https://doi.org/10.1287/opre.2022.2398 ; https://doi.org/10.1016/j.trc.2026.105644 |
| A4. 상태 접근 그래프와 microstep | P 인과와 G 충돌을 분리, 실제 물리 시간 안의 갱신/관측 버전 명세 | https://doi.org/10.1145/3437959.3459262 ; https://doi.org/10.3390/electronics11213635 ; https://fmi-standard.org/docs/3.0.2/ |
| A5. 불변식/진척의 결정론 재생 | 실패한 시도·차단 원인을 체크포인트에서 재현, 계측이 행동을 바꾸는지 검증 | https://www.foundationdb.org/files/fdb-paper.pdf ; https://tigerbeetle.com/blog/2026-08-20-protocol-aware-dst/ |
| A6. 충돌 중심 순서 탐색 | DPOR식으로 비동등 경로를 우선 조사하되 실제 blocked 반례 보존, 한계 명시 | https://link.springer.com/chapter/10.1007/978-3-031-37706-8_12 ; https://doi.org/10.4230/LIPIcs.CONCUR.2025.22 ; https://arxiv.org/abs/2501.12618 |
| A7. 실패한 시도 및 공통 스냅숏 | 보이지 않는 후보/거절을 로그하고 순차 정보 우위 검출 | https://doi.org/10.1093/qje/qjab032 ; https://pettingzoo.farama.org/main/api/aec/ ; https://pettingzoo.farama.org/main/api/parallel/ |
| A8. 공개 오라클과 성능 검산 | ROSS PHOLD 대조 + xDEVS confluence/DEVStone, 이벤트 수·메모리·wall time 동시 계측 | https://github.com/ROSS-org/ROSS/blob/v8.0.0/models/phold/phold.c ; https://github.com/iscar-ucm/xdevs.py/blob/main/xdevs/sim.py ; https://arxiv.org/abs/2402.05483 ; https://doi.org/10.1016/j.jpdc.2025.105105 |
| A9. 독립 순서 키/짝 시드 | 실제 배포와 스트레스의 추정 대상 구별, 순서 난수와 외생 CRN 분리, 공유 기준판 블록 보존 | https://ross-org.github.io/announcement/release-8.0.0.html ; https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html |
| A10. 반증·승격 계약 | 고정 의도 swap → 전체 짝 재실행 → finer tick; 부호 반전/임의 신규 차단이면 순서 불변 개선 주장 반증. 기존 장부/법규/수요 유지 | https://informs-sim.org/wsc21papers/005.pdf ; https://doi.org/10.1155/2023/6620393 ; https://sumo.dlr.de/docs/Simulation/Basic_Definition.html ; https://link.springer.com/chapter/10.1007/978-3-031-37706-8_12 |
