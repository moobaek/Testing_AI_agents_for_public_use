---
id: X020-webgpt-adjacent
question_id: X020
domain: simulation-evaluation
source: webgpt-adjacent
title: 동시 부족의 인과 기여 배분
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #20 — 동시에 모자란 부품 때문에 발생한 정지 비용을 특정 품목이나 배송에 자의적으로 몰아주는 오류를 줄여야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X020 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 동시 결품과 상류 배송 밀어내기의 인과 귀속: 이웃 분야의 해법과 2021–2026년 동향

작성일: 2026-11-28. **판정: 조건부 채택. 실제 양품 완성량에 대한 물리적으로 가능한 연합 재생을 1차 판정으로 삼고, 인과 경로 및 확률 가중 신뢰성 분석을 별도 층으로 추가한다.**

## 0. 요약과 조사 범위

전력·가스·열 통합망은 여러 설비가 동시에 고장 났을 때 공급하지 못한 부하를 연합별로 계산해 기여를 배분한다. 순차 다중 에이전트 연구는 하나의 행동이 다른 의사결정자의 후속 행동과 상태 변화에 미치는 영향을 분리한다. 이 두 분야가 TAKT의 질문과 가장 가깝다. 전력망의 부하 미공급량을 조립 완성차 회복량으로, 상태·행동의 전파를 상류 입고→생산→배송→조립과 배차 재결정으로 옮길 수 있다. 다만 물리적으로 불가능한 중간 상태 교체는 운영 대안으로 사용할 수 없다. 근거: Cao et al. (2022), Energy, https://doi.org/10.1016/j.energy.2022.124997 ; Triantafyllou et al. (2025), ICML, https://proceedings.mlr.press/v267/triantafyllou25a.html ; Karimi et al. (2021), FAccT, https://doi.org/10.1145/3442188.3445899 .

기존 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X020/webgpt.md (읽은 blob SHA accc1fbb11a2d73b5cc28702957dc3847f358834)는 기본 인과 모델, Shapley 공리, DoWhy, 생산 병목, CRN, 계측, 두 개의 소형 오라클을 이미 다룬다. 본 보고서는 이를 대체하지 않으며 새 출처와 새 검증 관점에 집중한다. 지정 시드 3개도 다시 열어 확인했다: Budhathoki, Minorics, Bloebaum, Janzing (2022), ICML 39, https://proceedings.mlr.press/v162/budhathoki22a.html ; Budhathoki et al. (2021), AISTATS, 저자 기관 https://www.amazon.science/publications/why-did-the-distribution-change ; DoWhy 공식 문서 https://www.pywhy.org/dowhy/main/user_guide/causal_tasks/root_causing_and_explaining/distribution_change.html . 첫 논문의 이상치 점수 분해나 두 집단 분포 변화 귀속을 물리적으로 실현 가능한 생산량 차이와 동일시하지 않는다.

검색은 일반 채팅의 웹 검색으로 수행했다. 검색 계열: integrated energy reliability tracing/load shedding, security-constrained transmission planning, causal effect propagation/multi-agent MDP, recourse/feasible intervention, target Shapley effects, production networks/lockdown, perturbation causal benchmark, stratified Shapley interactions, cluster inference. 2021–2026년 논문과 공식 코드/데이터를 우선했다. Energy 본문 직접 열기는 403이어서 검색에 노출된 출판사 초록·사례 일부와 서지 자료까지만 확인했다. 2026 IJCAI 논문은 학회 검색 결과 및 저자 기관 서지·초록까지만 확인; 상세 수식·실험 수치 not found. 접근 불가한 원문을 전부 읽었다고 주장하지 않는다. 체계적 전수 문헌고찰은 아니다.

| 근거 유형 | 판정 및 사용 범위 |
|---|---|
| 확립된 수학 | 명시된 가치함수에 대한 순열 평균과 합계 보존, 직접 유도한 연합 상호작용, 선형 기대값 |
| 출판된 방법·모형 실험 | 전력망 신뢰성 귀속(2022), Shapley Flow(2021), recursive Shapley(2024), 순차 에이전트의 ASE(2024/2025), target Shapley(2021), shapiq/SVARM-IQ(2024), CausalBench(2025) |
| 관행 및 실증 | 산업 네트워크의 준실험적 공급충격 분석, 군집 단위 통계 추론; 개입과 수요의 불변성은 별도로 입증 |
| 본 보고서의 제안·실행 | 아래 제약형 게임, 재생 의미, 두 신규 합성 사례 및 시간창/수요 변형, 통계 카드·반증 규약 |
| 논쟁·조건부 | 경로별 귀속의 선택, 반사실 잡음 결합의 식별, 귀속과 책임·운영 실행의 관계, 노드/간선 설명의 유일성 |
| not found | 실차 조립에서 동일 외생 충격과 모든 동시 결품·상류 밀어내기 연합을 직접 검증한 공개 사건 자료; TAKT 전체 엔진에서의 귀속 정확도·런타임·배치 모집단 가중치 |

내부 제공 00-PROJECT-BRIEF.md(2026-11-28, 잠정 내부 기록)에 의하면 한 틱 30초, Leipzig 한 판 24,780틱, BOM 동시 충족 시 배치 시작, 재고는 공장×품목 집계 수량, 저장/복원 및 분기 재생은 존재하지만 전역 결합이 강하다. 이 정보의 공개 독립 검증 URL은 not found. 기존 장부의 정지·지각·트럭·재고 비용, 정시율, 운전/휴식 규칙, 외부 수요 및 판정 계약은 고정한다. 합성 시험은 이 규약의 축소 모형이며 실제 원장 코드 실행이 아니다. 아래 새 수치들은 명시적 합성 입력과 직접 실행 결과 또는 각 원문 출처를 근거로 한다.

## 1. 2021–2026년의 새 흐름: 무엇을 옮길 수 있는가

| 연도·분야 | 주요 원문·성과 | 우리 문제에 적용할 부분 / 적용하지 않을 부분 |
|---|---|---|
| 2021 ML 설명 | Wang, Wiens, Lundberg, AISTATS 24:721–729, Shapley Flow. https://proceedings.mlr.press/v130/wang21b.html | 간선별 설명과 설명 경계. 예측값 귀속을 물질 흐름이나 개입의 정답으로 사용하지 않음 |
| 2021 신뢰성 | Il Idrissi, Chabridon, Iooss, Environmental Modelling & Software, 105115. https://doi.org/10.1016/j.envsoft.2021.105115 ; 공개 저자 원고 https://arxiv.org/abs/2101.08083 | 고장 위험 및 상관 입력의 민감도. 조건부 분산 배분은 실제 회복 대수와 별개 |
| 2021 행동 추천 | Karimi, Schölkopf, Valera, FAccT 2021:353–362. https://doi.org/10.1145/3442188.3445899 ; https://arxiv.org/abs/2002.06278 | 원하는 상태와 실행 가능한 행동을 분리 |
| 2022 OR/에너지 | Cao, Shao, Hu, Xie, Zhou, Leng, Zhang, Energy 260:124997. https://doi.org/10.1016/j.energy.2022.124997 | 공급 실패 규모 배분 및 고장 확률 가중, 공동 자원 재계산 |
| 2023 경제 네트워크 | Inoue, Todo, PLOS ONE 18:e0294574. https://doi.org/10.1371/journal.pone.0294574 | 보완 투입물, 재고, 파급, 배분. 일 단위 산업별 대체를 차량 BOM에 직접 적용하지 않음 |
| 2023 통계 | MacKinnon, Nielsen, Webb, Journal of Econometrics 232:272–299. https://doi.org/10.1016/j.jeconom.2022.04.001 | 군집 추론의 유한표본 한계, 기준판 재사용 시 독립성의 정확한 단위 |
| 2024 인과 전파 | Singal, Michailidis, JMLR 25(52):1–71. https://www.jmlr.org/papers/v25/22-0285.html | recursive Shapley의 DAG 흐름 관점, 간선 총합의 중복 경고 |
| 2024 간섭 | Sävje, Biometrika 111:1–15. https://doi.org/10.1093/biomet/asad019 | 요약 노출 변수의 정의와 실제 간섭 구조에 대한 가정을 분리 |
| 2024 제어/다중 에이전트 | Triantafyllou, Sukovic, Mandal, Radanovic, ICML 41:48578–48607. https://proceedings.mlr.press/v235/triantafyllou24a.html | 후속 행동을 매개하는 효과, 반사실 식별 조건 |
| 2024 계산 | Kolpaczki, Bengs, Muschalik, Hüllermeier, AAAI 38:13246–13255. https://doi.org/10.1609/aaai.v38i12.29225 ; Kolpaczki et al., AISTATS, https://proceedings.mlr.press/v238/kolpaczki24a.html | 같은 연합 평가를 여러 근사량 계산에 재사용, 별도 MC 오차 |
| 2025 제어 | Triantafyllou, Sukovic, Zolfimoselo, Radanovic, ICML 42:60072–60098. https://proceedings.mlr.press/v267/triantafyllou25a.html | 상태 전파와 행동 반응의 분리, 혼합 세계의 실행 불가능성 확인 |
| 2025 생명과학 | Chevalley, Roohani, Mehrjou, Leskovec, Schwab, Communications Biology 8:412. https://www.nature.com/articles/s42003-025-07764-y | 실제 개입 데이터와 합성 정답의 성능 차이, 독립 외부 검증 |
| 2025 RCA | Orchard, Okati, Garrido Mejia, Blöbaum, Janzing, NeurIPS 38. https://proceedings.neurips.cc/paper_files/paper/2025/hash/ec87ccda449e853c2876093d682cf3a5-Abstract-Conference.html | 단일 원인·polytree 제약하 후보 탐색. 복수 원인·재합류 DAG에 직접 보증 없음 |
| 2026 책임/형식 검증 | Mu, Najib, IJCAI 35:288–296, https://doi.org/10.24963/ijcai.2026/33 ; https://ijcai.org/proceedings/2026/33 | 확률적 다중 행위자의 회고적 책임 배분, 전략 균형. 법적 책임이나 물리 공급량과 동일시 금지 |

### 1.1 전력망의 reliability tracing: 가장 직접적인 비유

Cao et al. (2022)의 통합 에너지망은 동시 고장 시 미공급 부하를 고장 구성요소에 배분한 뒤 사건 확률로 가중하며, 동적 최적 에너지 흐름을 고려한다. 사례는 IEEE 30-bus 전력망, Belgian 20-node 가스망, 16-node 열망을 연결한 시험계통이다. 저자들은 비례배분법 대비 신뢰성 개선이 더 컸다고 보고한다. 구체적인 개선율·실행시간·샘플 수와 전체 최적화 제약식은 접근 가능한 부분에서 not found. 근거: https://www.sciencedirect.com/science/article/pii/S0360544222018941 ; https://ideas.repec.org/a/eee/energy/v260y2022ics0360544222018941.html .

이웃 분야의 일반화된 문제(다음 수식은 본 보고서에서 정의하며 원 논문의 세부 수식 인용이 아님):

$$
L(F,u)=\min_{z\in\mathcal F(F,u)}\sum_{p,t} e_{p,t}(z)\Delta t .
$$

F는 고장 집합, u는 수요와 외생 충격, z는 네트워크 운전 계획, e는 미공급 전력[MW], Δt는 시간[h], L은 미공급 에너지[MWh]. 전력망의 물리 유량, 계통 한계 및 동적 제약을 F에 대응하는 실행 가능 집합으로 표현한다. TAKT에서는 eΔt의 합을 사용하지 않고 완료 차량 수 차이[대]를 사용해야 한다. 최적화로 최소 출력 손실을 구한 게임과 실제 배차 규칙을 실행한 게임을 구분한다.

실제 고장 집합 F에 대한 복구 게임:

$$
g_u(S)=L(F,u)-L(F\setminus S,u),\quad S\subseteq F .
$$

복구 후 다른 모든 자원의 운전도 동일 규칙 또는 명시한 최적화 규칙으로 다시 푼다. 전력망에서 가능한 부하 절감은 공장에서는 외부 수요 삭제나 취소로 잘못 구현될 수 있으므로 수요를 그대로 두고 미충족 수요를 기록한다. 열·가스·전력의 연속 유량이나 최적 에너지 흐름은 차량의 비분할성, 운전자 시계, 도크와 배치의 시간 순서로 단순 치환할 수 없다.

**중요한 파생 정리(본 보고서의 직접 유도):** 고장 추가 게임 l(S)=L(S)-L(∅)과 위 복구 게임 g(S)=l(F)-l(F\setminus S)는 같은 F와 같은 세계 정의를 사용한다면 Shapley 값이 동일하다. 임의 순열을 역순으로 읽으면 복구의 한계 차이가 고장 추가의 대응하는 한계 차이와 같아지기 때문이다. 그런데 고장 추가 시와 복구 시의 스케줄러가 다르거나 과거 상태가 다르면 같은 l에 대한 쌍대 게임이 아니므로 동일성이 성립한다고 주장할 수 없다.

운영 계획을 추가하는 OR 쪽 비교로 Churkin, Kong, Alizadeh, Capitanescu, Mancarella, Martínez Ceseña (2024), Electric Power Systems Research 235:110669, https://doi.org/10.1016/j.epsr.2024.110669 는 보안제약 송전 확장 계획의 유연성을 협력게임으로 해석한다. 이 논문의 목적은 최적 계획 설명에 가깝다. 실제 사건의 원인 귀속은 아니다. 세부 사례 수치 not found. 이를 참조해 TAKT에서는 현실 정책의 회복량과 최적 운용 상한을 구분할 필요가 있다.

## 2. 인과 단위, 제약, 행동과 경로: 전력망·제어에서 배울 규약

### 2.1 단위 및 정보 가용성

본 보고서의 제안. 원인 단위는 부품 이름이나 틱이 아니라, 시작 시각과 종료 조건을 갖는 개입 가능한 메커니즘이다. 예: 실제 출고 지연 A, 공유 차량의 우선순위 사건 D. D가 초래한 상류 투입재 지연·중간부품 B 결품은 같은 원인의 후속 효과일 수 있다. 관측된 사건과 주입 원인, 경로와 수량 귀속을 분리한다. 순차 인과 전파 근거: https://proceedings.mlr.press/v235/triantafyllou24a.html ; https://proceedings.mlr.press/v267/triantafyllou25a.html .

| 층 | 단위 / 기록 | 관측 시점 |
|---|---|---|
| 독립 평가 단위 | 판×독립 외생 테이프 묶음, 저장점 이전 이력 포함 | 실험 설계 |
| 반사실 단위 | 그 묶음의 특정 저장점에서 동일 종료시각까지 연결망 전체 | 사후 |
| 원인 플레이어 | 출고/배차/장애 규칙의 원자적 교체와 버전 | 사후 후보; 주입 레이블은 맹검 평가 전용 |
| 의사결정 | 당시 알려진 재고, 수요, 후보, ETA, 도크, 차량·운전자 가능성, 시각 | 당시 관측만 |
| 사후 계측 | 실제 입출고/변환/완료, 밀려난 배송의 재결정, 주입 ID, 난수 테이프 | 온라인 입력 금지 |
| 결과 | 공장별 양품 완료량[대], 전체 합계, 원래 원장 항목과 정시율 | 고정 평가 창 |

시간 전개: x_(t+1)=F_m(x_t,a_t,u_t), a_t=π(H_t^obs). x는 재고·WIP·차량·큐·장부, u는 외부 수요/충격, m은 메커니즘 버전, a는 행동, t는 틱. 같은 틱 내 사건 단계와 우선순위를 고정하고 후속 행동은 각 연합의 실제 관측 이력에서 다시 계산한다. 원래 재생과의 무개입 trace/장부 일치가 전제다. 이벤트마다 tick/phase, stable ID, 발생 메커니즘, 실제 자원·수량·시점, 선행·경쟁 이벤트, 당시 관측 가능한 입력의 시점, 대안 후보와 제약 위반 사유, 선택된 행동·정책 버전을 저장하고 주입 원인 레이블은 별도 보관한다. 개입보다 늦은 저장점으로 과거를 수정하지 않는다.

### 2.2 실제 행위와 희망하는 반사실 상태를 분리

Karimi, Schölkopf, Valera (2021), FAccT, https://doi.org/10.1145/3442188.3445899 ; 공개 원고 https://arxiv.org/abs/2002.06278 는 원하는 분류 결과를 얻을 때 가까운 반사실 특징 벡터를 알려 주는 것과 실제 개입을 추천하는 것이 다르다고 지적한다. 우리 경우 다음 세 개의 양을 구분한다(본 적용).

$$
\mathcal F_u(S)=\{z:\text{연합 }S\text{에서 허용한 행동 및 모든 원래 제약을 만족}\}.
$$

$$
Y_\pi(S;u)=Y(z_\pi(S;u)),\qquad
Y^*(S;u)=\max_{z\in\mathcal F_u(S)}Y(z).
$$

Y는 평가기간에 완료한 양품 차량 수[대], z는 사건 일정. Yπ는 명시된 재생 정책, Y*는 별도 자원·시간 제약을 갖는 최적화 상한(실제로 풀거나 입증한 상한만 그렇게 부를 수 있다). 최적화를 도입하더라도 미래 정보를 이용했다면 oracle이라고 표시한다.

선택형 레버를 추가할수록 F(S)⊆F(S∪{i})이고 목적·수요·제약·초기상태가 동일하면 Y*는 감소하지 않는다(최대화 가능 집합 포함관계에서 직접 유도). 반대로 의무적으로 규칙을 정상화하는 Yπ는 자원 충돌 및 우선순위 때문에 감소할 수 있다. 그러므로 음수 Shapley를 오류로 간주할 수 없으며, 최적화 게임의 단조성을 실제 정책 귀속에 강제하지 않는다. 기존 정책을 기준으로 한 차이 Y*(S)−Yπ(∅)를 Shapley로 배분하려면 Y*(∅)−Yπ(∅)라는 최적화만의 이득을 별도로 분리한다.

예시 제약(계측/검증에 적용할 본 설계): 품목별 입고·출고·생산·소비·폐기 수량보존, 운송별 적재량 및 시간 겹침 금지, 가공능력 및 라인 가동 가능성, 도크 용량, 차량·운전자 가능성, 실제 BOM 대체 허용 여부.

$$
I_{pkt+1}=I_{pkt}+R_{pkt}+P_{pkt}-L_{pkt}-\sum_j b_{jk}z_{pjt}-W_{pkt}\ge0.
$$

I는 재고[개], R 입고, P 생산 입고, L 출고, W 기타 실제 차감[개/틱], b는 배치당 투입 개수, z는 시작 배치[배치/틱]. 조립 시작은 수요·능력 외에 각 품목의 시작 직전 재고를 넘어서는 소비가 없어야 한다. 단일 차종이면 z≤min_k floor(I_k/b_k); 다차종은 전체 소비 합을 각 재고 이하로 제한한다. 차량 r의 적재량 q_rk[개]에 대해 sum_k w_k q_rk≤W_r[kg], sum_k v_k q_rk≤V_r[m³]. w,v는 개당 질량/체적. 도크 d의 동시 점유 차량 수는 용량 D_d[대] 이하. 차량·운전자별 시간 중복을 금지한다. EU 판 법규의 외부 근거는 Regulation (EC) No 561/2006 Arts. 6–9 https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; 판별 실제 적용은 기존 코드 검사로 판정하고 동일한 법규 버전/hash 유지. 운전자 규칙 완화는 별도 대안 시험이지 원인 복구의 숨은 옵션이 아니다.

불가능 연합의 처리: (a) 충돌하는 레버를 하나의 공동 메커니즘으로 정의하고 게임 자체를 재설계, (b) 모든 요청 부분집합에 동일한 사전 고정 실행 가능 해석기(예: 허용 조치 중 적법한 것만 선택, 미실현 이유 기록)를 사용, 또는 (c) 제약 순열 게임으로 명시하고 허용 순서의 가중 공개. (b)에서는 요청된 레버와 실제 시행된 조합이 다른 estimand이며, (c)는 표준 Shapley와 다르다. 불가능한 값에 0이나 기존 출력 평균을 넣어 완전 게임인 척하지 않는다. 최소 개입 원칙 근거: https://doi.org/10.1145/3442188.3445899 . 구체적 최선의 해석기는 not found; 실제 제약형 시뮬레이션에서 검증한다.

### 2.3 순차 다중 에이전트의 인과 분해: 행동 반응은 상태 효과와 다르다

2024년 ASE 연구는 한 에이전트 행동이 다른 에이전트 행동을 통해 결과에 미치는 효과를 정의하고, 반사실 ASE의 식별 충분조건과 샘플링 알고리즘을 제시했다. 2025년 후속 연구는 전체 반사실 효과를 상태 경로와 후속 에이전트 경로로 구별한다. 출처: Triantafyllou et al. (2024), ICML https://proceedings.mlr.press/v235/triantafyllou24a.html ; Triantafyllou et al. (2025), ICML https://proceedings.mlr.press/v267/triantafyllou25a.html ; 공개 상세 원고 §3–6, Appendix E,I,J,L https://arxiv.org/html/2410.12539 .

논문의 Theorem 3.3을 자체 기호로 정리하면:

$$
TCFE_{a,a_0}(Y|\tau)=ASE^{all}_{a,a_0}(Y|\tau)-SSE_{a_0,a}(Y|\tau).
$$

τ는 실제 실현 궤적, a₀는 실제 행동, a는 대안 행동, Y는 최종 성과, TCFE는 전체 반사실 효과, ASE는 이후 에이전트 행동을 통한 효과, 오른쪽 SSE는 역방향 상태별 효과이다. 부호 및 기준 상태가 중요하다. 정방향 ASE와 정방향 SSE를 단순 합하면 항상 TCFE가 된다는 명제는 저자들이 반례를 제시한다. 결과량을 차량 대수로 바꿨을 때도 같은 수학적 형식을 사용하려면 해당 SCM 가정이 만족되어야 한다. 위 식을 적용하지 않고 실행 가능 정책 비교만 수행해도 전체 효과는 계산된다.

논문의 실험: Gridworld 및 패혈증 치료 시뮬레이터. 패혈증에서 AI 권고와 임상의의 순차 행동, 최대 20라운드 생존 또는 퇴원을 성공으로 삼는다. 실패 궤적 600개에서 TCFE≥0.8인 대안 행동 8,728개를 골라 평가했다. 별도의 상태 기여 실험은 절대 역방향 SSE≥0.1 및 분산≥0.01인 437개 대안 행동을 사용했다. 이는 고효과 행동 조건부 표본이지 전체 환자 모집단 성능이 아니다. 해당 값은 성공 지표 효과 단위이며 차량 대수가 아니다. Appendix L은 패혈증 실험의 추정 변동을 10개 seed로 반복했다. 환자 실제 치료 효과 임상 검증은 not found. 출처: https://arxiv.org/html/2410.12539 .

전이: 허브 배차 결정 하나가 상류 입고를 바꾸고, 상류 생산과 재고가 변하며, 다음 배차 담당 행동도 변한다. "직접 운송만", "다른 에이전트 반응을 포함", "전역 최종 결과"를 서로 다른 보고 층으로 삼는다. 단, 논문의 다른 세계에서 얻은 후속 행동을 사실 상태에 강제하는 중첩 개입은 이미 떠난 차량/없는 재고를 지정할 수 있다. 이때는 경로 진단으로만 표시하거나 평가 불가로 둔다. 현실적 행동 반응을 평가할 때는 기존 정책을 각각 변화된 상태에서 호출하는 것이 기본이다. 예를 들어 같은 트럭이 먼저 X를 배송했는데 사실 세계의 C 도크 예약까지 그대로 유지하며 이중 점유하는 경로 개입은 금지한다.

**반사실 식별의 반례(본 보고서의 직접 구성):** U~Uniform(0,1), D∈{0,1}이고, A 모델은 X(0)=1{U<1/2}, X(1)=1{U<1/2}, B 모델은 X(0)=1{U<1/2}, X(1)=1{U≥1/2}. 두 모델은 각 do(D)에서 X가 Bernoulli(1/2)로 같은 분포를 갖는다. 그런데 실제 D=0, X=1인 사건을 관측한 뒤 D=1로 바꾸면 A에서는 X=1, B에서는 X=0이다. 두 세계의 주변분포만으로 같은 사건의 반사실은 식별되지 않는다. 2024/2025 연구의 noise monotonicity는 가능한 반사실 모델을 제한하는 가정이며, 순차 MDP 분포 자체가 이를 보장하지 않는다(2025 Appendix E,M). 출처: https://arxiv.org/html/2410.12539 . TAKT에서는 난수 소비 순서가 달라지는 것을 막기 위해 외생 사건의 의미 기반 키와 저장된 값으로 결합을 명시하고, 다른 합리적인 결합에 대한 민감도를 별도 표시한다. 이는 구조가 정확하다는 증명이 아니다.

### 2.4 간선 귀속: 근본 원인 총계와 파급 경로를 함께 보여주는 법

Wang, Wiens, Lundberg (2021), AISTATS, https://proceedings.mlr.press/v130/wang21b.html 는 DAG의 노드 대신 간선에 예측 설명량을 부여한다. Singal, Michailidis (2024), JMLR, https://www.jmlr.org/papers/v25/22-0285.html 는 구조식의 두 입력 상태 차이로부터 recursive Shapley(RSV)를 정의해 흐름 분해를 연구했다. 선형 SEM에서 경로 계수와 연결되는 계산 가능 해가 있으며 비선형 SEM에는 Monte Carlo 추정법을 제시한다. 논문의 식별·정확성은 명시된 DAG 및 구조식 조건에 따른다. 자동차 운송망의 비선형·정수·시간 결합에서 해당 추정법 속도 및 정확도 not found.

TAKT용 계층 제안: 원인 D의 회복량을 전역 Shapley에서 한 번만 합산하고, D→X 입고→상류 B 생산→P 조립의 양의 경로 및 D→C 지연→Q 조립의 음의 경로를 설명한다. 간선별 수치는 원래 물질량이 아니라 결과량 효과일 수 있으므로 단위를 명시한다. 동일 경로의 직렬 간선마다 +2대를 표시하면 경로 합은 +2대이지 간선 합 +6대가 아니다. 한 cut에서 동일 경로가 한 번만 지나가는 보존 검사를 할 수 있는 경우에만 cut 총계를 표시한다. 여러 cut, 경로와 원인 총계, 재고 물량을 더하지 않는다. DAG 간선 설명을 후속 시간층으로 확장하되, 실제 재생 제약을 증명하지 못한 중첩 세계의 귀속은 운영 근거로 사용하지 않는다.

## 3. 가치함수와 상호작용: 상태·물질·통계를 섞지 않는 최소 계약

아래 수식은 위 전력망/다중 에이전트 연구의 아이디어와 기존 X020을 연결하기 위한 본 설계이다. 외생 테이프 u, 시작 저장점 c, 종료 T를 고정한 실행에서

$$
Y_p(S;u)=\sum_{e:\,c<t_e\le T,\;p_e=p,\;e=\text{양품 완료}}q_e,\quad
Y(S;u)=\sum_{p\in P_{\rm assembly}}Y_p(S;u).
$$

q_e[대], Y[대/판 또는 지정 창], t_e[틱]. 분모를 요구량 D[대]로 잡은 충족률은 동일 수요 코호트에 대한 Y/D이고 D=0이면 NA이다. 기존 정시율의 분모(창 내 납기 작지 수)와 다르다. 현재 실행에서 완성되지 않은 물량까지 손실로 포함하려면 별도 기준 Y_ref를 선언한다.

$$
v_u(S)=Y(S;u)-Y(\varnothing;u),\quad
\Delta_i(S)=v_u(S\cup\{i\})-v_u(S).
$$

$$
\phi_i(u)=\sum_{S\subseteq N\setminus\{i\}}
\frac{|S|!(m-|S|-1)!}{m!}\Delta_i(S),\qquad m=|N|.
$$

각 항의 단위 [대], m과 조합 가중치는 무차원이다. 출처: Shapley (1953), https://doi.org/10.1515/9781400881970-018 ; 이웃 분야 구현 근거: https://doi.org/10.1016/j.energy.2022.124997 ; https://proceedings.mlr.press/v267/triantafyllou25a.html .

명시적 보존: 각 순열의 연속 한계기여의 합이 v_u(N)-v_u(∅)로 망원합되므로 sum_i φ_i=v_u(N). 더 큰 기준을 쓰면

$$
Y_{\rm ref}-Y(\varnothing)=\sum_i\phi_i+(Y_{\rm ref}-Y(N)).
$$

잔차를 숨기지 않는다. 음수도 허용한다. 예를 들어 P 회복 +3대와 Q 희생 −1대는 순회복 +2대이다. 공장별 게임에 대한 선형성으로 φ_i^net=sum_p φ_i^p. 이 특성을 직접 검사한다.

두 플레이어 상호작용:

$$
\delta_{AB}=v(AB)-v(A)-v(B)+v(\varnothing),\quad
\phi_A=v(A)+\delta_{AB}/2,\quad \phi_B=v(B)+\delta_{AB}/2 .
$$

위 φ 표현은 v(∅)=0일 때이다. δ>0 보완성, δ<0 중복 또는 상쇄의 증거이며 어느 쪽이 구조적 원인인지 그 자체로 증명하지 않는다. 상호작용을 이미 배분한 φ 총계에 δ를 재가산하지 않는다. 고차 항을 포함하려면 Möbius 배당 d(K)=sum_{S⊆K}(-1)^{|K|-|S|}v(S), v(N)=sum_{K≠∅}d(K), φ_i=sum_{K∋i}d(K)/|K|로 유도된다. 한 게임에서 합계 보존하는 배당과 Shapley 표시 중 하나를 총합으로 사용한다. shapiq의 다양한 상호작용 지수 중 효율성의 대상이 서로 다를 수 있으므로 지수 종류를 명시한다. https://papers.nips.cc/paper_files/paper/2024/hash/eb3a9313405e2d4175a5a3cfcd49999b-Abstract-Datasets_and_Benchmarks_Track.html .

| 무엇을 설명? | 값/단위 | 유효한 용도 | 금지 |
|---|---|---|---|
| 물질 흐름 | 입고·소비·재고[개] | 물질수지와 실제 기록 | 집계 재고에서 실제 lot ID를 지어냄 |
| 관측 상관/예측 | 상관계수, 예측 기여 등 | 후보 검색 | 인과 개입 증명이라고 표시 |
| 사건 귀속 | φ_i(u)[대] | 같은 저장점·같은 외생 충격에서 물리 회복량 배분 | 한 정지 틱을 임의 한 부품에 몰아줌 |
| 경로 귀속 | 간선/경로 효과[대] 또는 별도 지표 | 왜 전파됐는지 설명 | 연속 간선 중복 합산 |
| 위험 귀속 | E[φ] 또는 분산 배분 | 실제 발생빈도를 고려한 관리 우선순위 | 배치 비중을 모르면서 실배치 성과 주장 |
| 운영 판정 | 기존 원장의 비용/정시율/법규/막힌 작지 | 실제 정책 채택 | 생산량 회복만으로 정책 합격 |

### 3.1 상류 위험의 확률 가중: 에너지망과 신뢰성 분야의 차이

고장 종류/조합 h의 실제 확률을 p_h라 하면(무고장 포함, 상호 배타적이고 전체를 덮는 h), 동일 모집단에서

$$
R_i=\sum_h p_h E[\phi_i(U)\mid H=h],\qquad
\sum_i R_i=E[v_U(N)].
$$

어떤 층에 없는 플레이어의 값은 해당 층 게임에 진짜 더미/미발생 ID로 명시할 때 0으로 처리한다. R_i[대/판]는 실배치에서의 귀속 기대량이다. 단위 생산량을 분모로 바꾸면 다른 estimand이다. 발생빈도를 줄이는 예방 효과는 위험 귀속 값과 항상 같지 않다. 예를 들어 고장 B가 A와 함께 발생해야만 큰 손실을 유발하면 B의 개별 Shapley 순위와 B를 제거해 얻을 정책 위험 감소 순위가 다를 수 있다. 예방 순위는 별도 발생 메커니즘 개입으로 계산한다. 출처: Cao et al. (2022) https://doi.org/10.1016/j.energy.2022.124997 .

Il Idrissi, Chabridon, Iooss (2021), Environmental Modelling & Software, https://doi.org/10.1016/j.envsoft.2021.105115 ; 공개 원고 https://arxiv.org/abs/2101.08083 는 종속 입력에도 적용할 수 있는 target Shapley effects를 제안한다. 실패 지표 Z=1{Y<y_min}에서 p=P(Z=1), 다음 가치함수는 논문의 L² target sensitivity 관점을 나타낸다.

$$
c(S)=\frac{\operatorname{Var}(E[Z\mid X_S])}{\operatorname{Var}(Z)}
=\frac{\operatorname{Var}(E[Z\mid X_S])}{p(1-p)},\qquad 0<p<1 .
$$

X는 입력 확률변수 벡터, Z와 c는 무차원. Z가 전체 X의 결정론적 함수라면 c(∅)=0, c(N)=1; 따라서 c의 Shapley 합은 1이다. 잔류 난수가 있으면 전체 난수를 포함하거나 설명된 분산까지만 배분해야 한다. p=0 또는 1이면 분모가 0이다. 조건부 분포를 쓰는 target sensitivity는 물리 개입이 아니다.

논문의 §5.3은 출력 식에 없는 입력도 다른 입력과 상관이 강하면 기여를 받을 수 있음을 실제 모형 예로 보인다. 우리 반례(직접 유도): X는 실제 원인, W=X는 복사된 센서, Z=X∈{0,1}, P(X=1)=1/2. 조건부 분산 게임 c(X)=c(W)=c(X,W)=1이므로 φ_X=φ_W=0.5. 센서 W를 변경하되 실제 원인을 그대로 두는 물리적 개입은 회복량 0이다. 따라서 **위험 예측의 중요도와 실제 원인 복구의 중요도를 같은 표에 같은 단위로 쓰면 실패**이다. 논문은 홍수 및 COVID-19 ICU 수요 모형에도 적용했지만 자동차 조립의 사건별 참값은 아니다.

## 4. 경제 네트워크와 산업 실증이 알려주는 한계

### 4.1 입력 보완성과 배급: 일본 기업망 모형

Inoue & Todo (2023), PLOS ONE 18(11):e0294574, https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0294574 는 일본의 약 105만 기업 및 약 496만 거래 연결을 사용해 수입 중단의 파급을 모의했다. Leontief형 보완 생산, 재고, 공급 부족 시 배급 규칙을 둔다. 저자들은 중간재 수입 중단의 기간·강도가 증가하면 하류 전파가 커지고 네트워크 구조와 공급처 대체가 결과를 바꾼다고 보고했다. 자료는 기업 네트워크와 거래량의 직접 측정이 모두 공개된 형태가 아니다: TSR 네트워크는 상용 자료, METI 자료는 승인 접근, 일부 연결 거래량은 산업 IO 통계로 추정했다(원문 Data Availability/Materials and method). 공개 모든 기업 원자료는 not found.

핵심 생산 제약을 TAKT 단위로 재구성(본 적용): P_i(t)≤min_s [I_is(t)/b_is], 여기서 P_i는 생산량[제품 개/틱], I_is는 투입 품목 s 재고[개], b_is는 제품당 투입량[개/제품]. 여기에 가동능력·수요 및 정수 배치를 적용한다. 저자 모형의 하루 단위 및 같은 산업 상품의 대체 가능 가정을 정확한 차종 BOM 호환성으로 옮기지 않는다. 원문은 중간재 재고 정보 부족으로 Poisson 평균 9일, 하한 4일, 복원 시간 6일을 가정했다. 이 값들은 해당 연구 모형 설정이며 TAKT의 안전재고나 배송 리드타임으로 이식하면 안 된다. 출처: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0294574 .

관련 2024 RIETI 연구(working paper, 동료평가와 구분): Inoue & Todo, 24-E-076, https://www.rieti.go.jp/en/publications/summary/24110001.html . 업체보다 사업장·실제 제품 수준으로 구조를 정교화했을 때 파급 규모가 달라진다는 결과를 보고한다. 이는 같은 기업 다른 공장이나 같은 산업 분류 내 다른 부품을 하나의 플레이어로 합쳐도 된다는 주장에 대한 반례가 될 수 있다. 그 연구에서의 수치가 TAKT 적정 그래프 해상도라는 근거는 not found.

### 4.2 관측 실증: 입력 충격이 산출로 전파되지만, 모든 연합은 관측되지 않는다

Lafrogne-Joussier, Martin, Méjean (2022 온라인 출판, 2023 권호), IMF Economic Review 71(1):170–215, Supply Shocks in Supply Chains: Evidence from the Early Lockdown in China, https://doi.org/10.1057/s41308-022-00166-8 ; 공개 출판 원문 https://pmc.ncbi.nlm.nih.gov/articles/PMC9131315/ ; 2021 working paper https://cepr.org/publications/dp16813 . 중국 조기 봉쇄 노출을 이용한 프랑스 기업 분석에서 2020년 2–6월 노출 기업의 국내 판매는 비교 비노출 기업 대비 5.5%, 수출은 5% 감소했다고 보고했다. 사전 재고가 충격 흡수와 관련됐으며 사전 지역 다변화가 충격을 줄였다는 증거는 해당 연구에서 얻지 못했다. 수치의 분모는 비교 기업 대비 판매 변화이며 차량 생산 대수/정지 틱이 아니다. 거래 자료의 완전 공개 재생 코호트 not found.

Khanna, Morales, Pandalai-Nayar (2022, 2026년 10월 수정), Richmond Fed Working Paper 22-11R, https://www.richmondfed.org/publications/research/working_papers/2022/wp_22-11 ; 학술지 게재 예정 표기 American Economic Journal: Macroeconomics https://www.aeaweb.org/articles?from=f&id=10.1257%2Fmac.20230076 . 인도 업체간 거래에 대해 사전 구매 비중을 통한 공급 충격 노출과 이벤트 연구를 사용했다. 상류 노출이 더 큰 기업에서 관계 단절과 실물 투입 및 판매 감소를 보고했으며, 입력 복잡도 및 대체 공급자 부족에 따라 관계 유지·충격 흡수가 달랐다. 잠정 연구 결과이며 TAKT의 최적 안전재고나 공급자 수를 직접 추정하지 않는다.

이벤트 연구의 원리를 본 평가의 진단식으로 적으면, y_it=α_i+λ_t+sum_{k≠−1} β_k E_i 1{t−t0=k}+ε_it. y는 업체 결과량 또는 그 로그, E_i는 사전 공급 노출(무차원), α/λ는 고정효과, β_k는 기준 시점 대비 노출별 차이, k는 사건 상대기간. 실제 연구는 보다 구체적인 고정효과/노출 통제를 쓴다. 평행추세 및 별도 수요 충격 등 식별 가정이 필요하다. TAKT는 상태 재생이 가능하므로 이 회귀를 실제 연합 oracle 대신 쓰지 않고 현실 자료에 대한 평균 충격 반응과 사전 추세·음성 대조의 외적 검증에만 사용한다.

Thomas & Fung (2023), ASSA/AEA Conference, NIST https://www.nist.gov/publications/power-disturbances-examination-short-term-losses-downstream-supply-chain 는 공급망의 전력 중단에 대한 Cobb–Douglas 회귀로 전력 중단 제거 시 2016년 미국 제조업 부가가치가 2.3%, 490억 달러 증가할 것으로 추정했다. 이는 국가 수준 추정치이며 실차 물리 손실이나 개별 동시 고장의 Shapley를 관측한 결과가 아니다. Cobb–Douglas의 투입 대체 가능성이 정확 BOM 공동 필요성을 일반적으로 보장하지도 않는다.

**정리:** 현장 관측 자료는 총 파급의 현실성을 검증하는 데 중요하나 같은 사건의 모든 가능 세계를 직접 제공하지 않는다. 개별 연합 참값은 검증된 시뮬레이터 또는 통제 개입으로 얻어야 한다. 실제 자동차 공장에서 동일 공동 결품 사건의 모든 가능 배송을 재현한 공개 데이터 not found.

## 5. 공개 도구, 벤치마크 및 계산비용

| 구현 / 자료 | 접근 URL | 검증할 수 있는 것 | 검증하지 못하는 것 |
|---|---|---|---|
| DoWhy GCM | https://github.com/py-why/dowhy ; https://www.pywhy.org/dowhy/main/user_guide/causal_tasks/root_causing_and_explaining/distribution_change.html ; https://www.pywhy.org/dowhy/v0.14/_modules/dowhy/gcm/shapley.html | 완전 연합 함수의 exact/approx 계산 비교, 별도 분포변화 실험 | 차량·도크·법규·재고 물리 feasibility 자동 보장 |
| ASE 2024 | https://github.com/stelios30/agent-specific-effects ; https://proceedings.mlr.press/v235/triantafyllou24a.html | 다중 에이전트 graph 및 sepsis 시뮬레이션 재현 | 실제 자동차 상태 저장·운전자 제약 |
| CF-effect-decomposition 2025 | https://github.com/stelios30/cf-effect-decomposition ; https://proceedings.mlr.press/v267/triantafyllou25a.html | 동일 궤적, ASE와 상태 효과 분해·반례 | 혼합 행동 세계가 물리적으로 가능한지 |
| shapiq 2024 | https://github.com/mmschlk/shapiq ; https://papers.nips.cc/paper_files/paper/2024/hash/eb3a9313405e2d4175a5a3cfcd49999b-Abstract-Datasets_and_Benchmarks_Track.html | 여러 근사 알고리즘, 사전 계산된 11개 ML 응용 게임, 상호작용 참값 비교 | ML 게임 참값은 물류 인과 참값 아님 |
| SVARM / SVARM-IQ | https://github.com/kolpaczki/Approximating-the-Shapley-Value-without-Marginal-Contributions ; https://proceedings.mlr.press/v238/kolpaczki24a.html | 연합 평가 재사용과 층화 근사의 효율 검증 | 연합 자체의 개입 의미, 독립 판 수 증가 |
| CausalBench 2025 | https://github.com/causalbench/causalbench ; https://gwps.wi.mit.edu/ ; https://www.nature.com/articles/s42003-025-07764-y | 실제 유전자 교란 데이터 및 추론 평가, 합성 대비 차이 | 직접 간선 참값 전체, 물류 물질수지, 사건 귀속 |
| RTS-GMLC 에너지망 시험 데이터 | https://www.nlr.gov/grid/reliability-test-system | 공개 전력망 구조·시간별 입력으로 제약형 실패/회복 테스트 구성 가능 | Cao 논문의 통합 열·가스 시험 원본이나 실제 전력망 모든 연합과 동일하지 않음 |
| target Shapley 예제 | https://arxiv.org/abs/2101.08083 (Appendix D R 예제) | 조건부 민감도와 상관된 무효 입력 반례 | 구조적 개입에 의한 회복량 |
| 실제 TAKT/실차 동시 결품 + 공유 트럭 전연합 실측 | not found | 별도 내부 벤치마크 작성 필요 | 외적 타당성 미검증 |

DoWhy는 기존 보고서와 중복되므로 사용 계약만 재확인한다. 일반 shap 예측 특징 중요도 API로 시뮬레이션 상태를 독립 치환하지 않고, 우리가 만든 유효한 v(mask) 함수를 별도 전달한다. GCM 분포 변화 API는 기준판과 신규판의 분포 차이(예: 평균, KL 등 명시한 거리)를 메커니즘별로 해석하는 별도 연구이며 사건별 대수 단위 회복량의 정답은 아니다. 설치·버전별 실행은 이번에 수행하지 않았으므로 호환 여부 not found.

CausalBench의 경고는 강하다. Chevalley et al. (2025), Communications Biology 8:412는 두 공개 single-cell 교란 자료에 20만 개 이상 개입 관측을 활용한 평가에서 개입 정보를 쓰는 방법들이 관측 전용 방법을 능가하지 못했으며 여러 방법의 큰 그래프 확장성도 제한적이었다고 보고한다. 자원 설정은 CPU 20개, 각각 32GB 메모리, 일부 방법 GPU, 30시간 미만 목표였다고 명시한다. 세포주를 독립 반복으로 취급하며 데이터와 코드 접근 경로를 공개한다. 이는 해당 benchmark 결론이지 개입 정보가 무용하다는 보편 정리가 아니다. 근거: https://www.nature.com/articles/s42003-025-07764-y (Results, Methods, Compute resources, Data availability). TAKT에도 합성 정답의 정확성→독립 실측/현장 개입 확인→규모 확장성이라는 세 수준을 분리한다.

2025 NeurIPS Orchard et al.의 방법은 단일 원인과 polytree에서 marginal anomaly score를 활용한 후보 탐색의 정당화를 제시한다. 우리의 공동 결품과 상류·하류 재합류 구조는 그 가정을 정면으로 위반한다. 이상치가 가장 큰 하류 센서를 곧바로 원인으로 채택하지 말고 후보 탐색 비교군으로만 둔다. 출처: https://proceedings.neurips.cc/paper_files/paper/2025/hash/ec87ccda449e853c2876093d682cf3a5-Abstract-Conference.html . 2026 Mu & Najib은 확률적 동시 게임에서 회고적 책임과 전략 안정성을 함께 다루지만, 접근 가능한 초록 수준에서 차량 스케줄 실증/구체 실행비용 not found. https://doi.org/10.24963/ijcai.2026/33 .

### 5.1 계산량과 두 종류의 불확실성

m개 독립 플레이어면 캐시 가능한 서로 다른 연합은 2^m개(무개입 포함). 전체 순열 m!개를 실제로 다시 실행할 필요는 없다. 한 시드 한 연합 평균 시간이 c초라면 직렬 비용은 대략 2^m c초, 저장과 검증 비용 별도; 실제 TAKT c는 not found.

| m(개) | 연합 수(기준 포함) | c=1초라는 가상 조건에서 직렬 비용 |
|---:|---:|---:|
| 2 | 4 | 4초 |
| 3 | 8 | 8초 |
| 5 | 32 | 32초 |
| 10 | 1024 | 1024초 |
| 15 | 32768 | 32768초 |

위 숫자는 산술식 예시이며 측정된 실행시간이 아니다. 2025 ICML 연구 Appendix I은 exact ASE-SV 계산량이 에이전트 수에 대해 지수적이며, r-SSE-ICC는 시간 길이에 선형인 알고리즘 실행 횟수를 요구한다고 분석한다. 시간 그룹화로 호출 수를 줄이는 방법도 논의한다. 출처: https://arxiv.org/html/2410.12539 . 따라서 매 30초 틱을 플레이어로 등록하기보다 최초 독립 주입 사건/결정 메커니즘의 그룹을 정의한다. 그룹 해상도는 결과에 영향을 주므로 버전으로 저장한다.

2024 AAAI의 SVARM 및 Stratified SVARM은 연합 가치를 여러 기여 추정에 재사용하는 근사법을 제안한다. SVARM-IQ는 고차 상호작용까지 층화하는 연구다. https://doi.org/10.1609/aaai.v38i12.29225 ; https://proceedings.mlr.press/v238/kolpaczki24a.html . 본 프로젝트에서는 다음 단순 순열 추정기를 비교 기준으로 둔다:

$$
\widehat\phi_i(u)=K^{-1}\sum_{k=1}^{K}[v_u(P_i^{(k)}\cup\{i\})-v_u(P_i^{(k)})].
$$

P_i^(k)는 무작위 순열 k에서 i 이전 연합, K는 순열 표본 수. 독립 균등 순열 및 결정적 연합값이면 불편이며, 같은 순열 집합을 모든 i에 사용하면 샘플 수가 적어도 합계는 망원합으로 정확히 보존한다. 그러나 합계 보존만으로 개별 기여가 정확하지는 않다. 조건부 MC 표준오차는 순열별 한계차의 표준편차/sqrt(K)이며 이는 배치 시드 불확실성과 다르다. 같은 순열을 모든 시드에 공통 사용하면 근사 오차도 상관될 수 있어 별도 기록한다. 정확 게임 대비 최대 절대오차, L1 오차[대], 중요 원인 누락, 실행 호출·벽시계·메모리·feasibility 실패 수를 측정한다. 모든 값이 같은 부호라고 강제하거나 합계 정규화만으로 근사를 합격시키지 않는다.

## 6. 새로운 소형 정확 오라클: 회복 시각, 공유 자원, 전역 손실

### 6.1 합성 시험 설정 및 저장점

아래 수치는 모두 이번 보고서에서 정의해 Python으로 실행한 결정론적 축소 모형이다. 기존 보고서의 숫자를 복사한 것이 아니다. 1틱 단위는 예시(실제 30초로 해석할 경우에도 현실적 공정시간이라는 주장 없음). 모든 배송량 4개, 조립은 1틱에 1대 시작하여 다음 틱에 양품 완성, P는 A+B 각각 1개, Q는 C 1개를 필요로 한다. t=0 직전 공급원 재고와 외부 수요, 최초 이벤트 시점 규칙을 JSON 저장점과 고정된 replay 함수로 정의하고 모든 연합이 동일 저장점 복제에서 시작한다. 각 연합의 모든 사건을 재계산. 동일 판 안에서 수요를 바꾸지 않는다.

**사례 I — 두 독립 출고 지연 A, B.** 공급원 SA와 SB가 4개씩 갖고 각각 별도 배송 가능. 사실 세계의 두 도착은 t=5, 각 출고 지연 복구 시 해당 품목 도착 t=1. P 수요 4대, 평가 종료 t=7, Q 수요 0. 첫 원인만 또는 둘째 원인만 복구해도 다른 품목 때문에 생산 시작은 그대로이다. 둘 다 복구하면 P가 4대까지 완성한다. 기간을 t=9로 늘린 별도 게임에서는 사실 세계에서도 4대를 모두 완성하므로 실제 종료량 귀속 0이다. 정지와 납기 영향은 남을 수 있다. P 수요 3의 별도 저장점도 시험한다.

**사례 II — 독립 A 출고 지연 + 공유 차량 우선순위 D가 밀어낸 상류 배송.** P의 A는 사실 t=7 도착, A 복구 t=1. 공유 차량은 t=0 또는 4에 한 번씩 출발하여 다음 틱 입고, 각각 적재 4. 사실 D는 첫 슬롯에 C를 Q로, 두 번째 슬롯에 원재료 X를 상류 U로 보낸다. D를 복구하면 X가 먼저, C가 나중이다. U는 X 입고 후 한 틱 뒤 1:1 가공하여 B 4개를 만들고 별도 차량으로 다음 틱 P에 입고(사실 B t=7, 복구 B t=3). Q의 C 입고는 t=1→5로 늦어진다. P/Q 수요 각각 4, T=8. P에서 A와 B가 함께 충분해야 하며 B는 D의 파생 결품이다. D가 밀어낸 Q의 C 배송을 삭제하지 않고 다음 슬롯에 보낸다. 별도 Q 수요 3 저장점을 상쇄 효과 음성 대조로 추가했다.

합성 차량 제약은 두 공유 슬롯 각각 1대 운송 및 4개 적재, 나머지는 명시한 별도 수송, 재고 음수·중복 슬롯 금지, 가공 물질수지다. 실제 국가 운전자 법규, 트럭 비용·지각 원장, 실제 TAKT 저장 파일은 이 오라클에서 실행하지 않았으므로 합격 판정하지 않는다. 외부 수요/기존 장부/법규의 실제 비교는 본 적용 시 그대로 유지해야 한다. 원래 장부 대신 합성 오라클의 idle tick을 총비용이라고 부르지 않는다.

### 6.2 실행된 결과(완료량 단위 대; 연합 순서 ∅, A, B 또는 D, A+B 또는 A+D)

| 저장점·종료 | 결과 범위 | Y(∅),Y(A),Y(B/D),Y(AB/AD) | v(순서 동일) | φ_A, φ_B/D | δ |
|---|---|---|---|---|---:|
| I P수요4, T7 | P=net | 2,2,2,4 | 0,0,0,2 | 1,1 | 2 |
| I P수요3, T7 | P=net | 2,2,2,3 | 0,0,0,1 | 0.5,0.5 | 1 |
| I P수요4, T9 | P=net | 4,4,4,4 | 0,0,0,0 | 0,0 | 0 |
| II P4/Q4, T8 | P | 1,1,1,4 | 0,0,0,3 | 1.5,1.5 | 3 |
| II P4/Q4, T8 | Q | 4,4,3,3 | 0,0,−1,−1 | 0,−1 | 0 |
| II P4/Q4, T8 | net | 5,5,4,7 | 0,0,−1,2 | 1.5,0.5 | 3 |
| II P4/Q3, T8 | P | 1,1,1,4 | 0,0,0,3 | 1.5,1.5 | 3 |
| II P4/Q3, T8 | Q | 3,3,3,3 | 0,0,0,0 | 0,0 | 0 |
| II P4/Q3, T8 | net | 4,4,4,7 | 0,0,0,3 | 1.5,1.5 | 3 |

II 결과는 핵심이다. P만 보면 D가 1.5대, 전체 연결망으로 보면 0.5대이다. 같은 D의 경로를 P와 Q에서 합치면 0.5가 된다. D 단독 복구는 전체 생산량을 1대 줄이지만 A와 함께 복구하면 3대의 상호작용이 있다. 정지 틱 하나당 원인을 하나만 정하면 이런 손실과 보완성을 복원할 수 없다. 음수/0 기여는 정상적으로 가능하다. I의 T9 결과는 두 주입 원인이 여전히 존재하는데 종료 생산량 기여는 0인 명확한 반례다. 따라서 "주입 원인 찾기"와 "선택 결과량의 회복 귀속"을 따로 채점한다.

### 6.3 실행 코드(표준 라이브러리만; 이번 채팅에서 실행한 시험과 동일한 핵심 코드)

~~~python
from copy import deepcopy
from itertools import permutations
from fractions import Fraction
import json

def replay(saved, coalition, T):
    x = deepcopy(saved); S = frozenset(coalition)
    kind=x['kind']; d=x['d']; q=x['q']; inv=x['inv']; trace=[]
    conversion={}; finish={}; y={'P':0,'Q':0}; started={'P':0,'Q':0}
    cargo=[]; used=set(); idle={'P':0,'Q':0}
    def send(src,dst,t,k):
        assert inv[src]>=4
        inv[src]-=4
        cargo.append((t,dst,k,4))
        trace.append((t-1,'dispatch',src,dst,k,4))
    for t in range(T+1):
        if kind==1:
            if t==(0 if 'A' in S else 4): send('SA','A',t+1,'A')
            if t==(0 if 'B' in S else 4): send('SB','B',t+1,'B')
        else:
            if t==(0 if 'A' in S else 6): send('SA','A',t+1,'A')
            if t in (0,4):
                assert t not in used; used.add(t)
                first='X' if 'D' in S else 'C'
                k=first if t==0 else ('C' if first=='X' else 'X')
                send('SX' if k=='X' else 'SC',k,t+1,k)
        for event in list(cargo):
            at,dst,k,n=event
            if at==t:
                inv[dst]+=n; cargo.remove(event)
                trace.append((t,'arrival',dst,k,n))
                if dst=='X': conversion[t+1]=n
        if t in conversion:
            n=conversion.pop(t); assert inv['X']>=n
            inv['X']-=n; inv['U_B']+=n
            trace.append((t,'conversion','X','U_B',n))
            send('U_B','B',t+1,'B')
        for p in ('P','Q'):
            if (p,t) in finish:
                y[p]+=finish.pop((p,t))
                trace.append((t,'completion',p,1))
        if t<T:
            for p,bom,dem in [('P',('A','B'),d),('Q',('C',),q)]:
                if started[p]>=dem: continue
                if all(inv[k]>0 for k in bom):
                    for k in bom: inv[k]-=1
                    started[p]+=1; finish[p,t+1]=1
                    trace.append((t,'start',p,1))
                else: idle[p]+=1
        assert all(v>=0 for v in inv.values())
        assert started['P']<=d and started['Q']<=q
        in_flight=lambda keys:sum(n for _,_,k,n in cargo if k in keys)
        assert inv['SA']+inv['A']+in_flight({'A'})+started['P']==4
        if kind==1:
            assert inv['SB']+inv['B']+in_flight({'B'})+started['P']==4
        else:
            assert inv['SX']+inv['X']+inv['U_B']+inv['B']+in_flight({'X','B'})+started['P']==4
            assert inv['SC']+inv['C']+in_flight({'C'})+started['Q']==4
    return y,idle,trace

def checkpoint(kind,d,q):
    inv={k:0 for k in ['SA','SB','SX','SC','A','B','C','X','U_B']}
    inv['SA']=4
    if kind==1: inv['SB']=4
    else: inv['SX']=inv['SC']=4
    return json.dumps(dict(kind=kind,d=d,q=q,inv=inv),sort_keys=True)

def audit(kind,d,q,T):
    ck=checkpoint(kind,d,q); N=('A','B' if kind==1 else 'D'); a,b=N
    sets=[(),(a,),(b,),N]
    rows={s:replay(json.loads(ck),s,T) for s in sets}
    for s in reversed(sets):
        assert rows[s]==replay(json.loads(ck),tuple(reversed(s)),T)
    assert rows[()]==replay(json.loads(ck),('dummy',),T)
    assert ck==checkpoint(kind,d,q)
    for target in ('P','Q','net'):
        out=[r[0][target] if target!='net' else sum(r[0].values())
             for r in rows.values()]
        v=[x-out[0] for x in out]
        f=(Fraction(v[1]+v[3]-v[2],2),Fraction(v[2]+v[3]-v[1],2))
        delta=v[3]-v[1]-v[2]
        assert sum(f)==v[3]
        g={i:Fraction(0) for i in N}
        vals={frozenset(k):z for k,z in zip(sets,v)}
        for perm in permutations(N):
            s=frozenset()
            for i in perm:
                g[i]+=Fraction(vals[s|{i}]-vals[s],2); s|={i}
        assert tuple(g[i] for i in N)==f
        print(kind,d,q,T,target,out,v,tuple(map(str,f)),delta)
    return rows

for args in [(1,4,0,7),(1,3,0,7),(1,4,0,9),(2,4,4,8),(2,4,3,8)]:
    audit(*args)
~~~

실제 실행에서 예외 없이 위 표를 얻었다. 역순 재생/동일 S/무관 레버/정확 분수 합계/순열과 닫힌식 일치/재고와 수요 및 공유 슬롯 검사가 통과했다. 코드의 X→B 1:1은 합성 물질 계보에 대한 수량 보존을 뜻한다. 신규 부품 창조 없이 가공 입력을 차감한다. 이 시험은 실제 난수 발생을 포함하지 않는 결정론적 fixture이므로 두 수요 조건 및 기간 변형을 독립 난수 반복처럼 취급하지 않는다. 실제 저장 파일은 JSON으로 복원된 소형 모형일 뿐 실제 TAKT의 이벤트 큐·차량 엔진이 아니다. 위 두 원인 후보를 알고 계산했으므로 자동 RCA 맹검 성능도 측정하지 않았다.

### 6.4 다음 단계 실제 엔진 반증 계약(제안)

| 검증 | 합격 또는 실패 규칙 |
|---|---|
| 원본 재생 | 연합 ∅의 사건 및 원장 hash가 계측 전 원본과 일치해야 함 |
| 알려진 2원인 | I은 A/B, II는 A/D가 주입 참값; 파생 B를 별도 주입 원인으로 등록하면 실패 |
| 복구 효과 정확성 | 위 수치와 동일한 별도 fixture를 실제 엔진으로 만들었을 때 4연합 출력 및 합계 일치; 원래 엔진의 공정 시간이 다른 fixture는 새 참값 사전 명시 |
| 입력/연합 순서 | 역순, 셔플, 작업자 병렬화에서 동일 mask 상태/출력 불변; 개별 순열 한계치 차이는 정상 |
| 수량·법규·자원 | 실제 불가능한 입고·중복 차량·법규 위반을 성공 복구라 표시하면 실패 |
| 범위/수요 | P만 개선됐는데 Q 손실 삭제, 수요 몰래 축소, 종료시각 연합별 변경 시 실패 |
| 독립 검증 | 주입 레이블을 후보 탐색 코드에 숨기고 별도 공개된 답지와 비교; 참값 후보를 강제로 제공한 시험과 구분 |
| 의도적 오지정 | D→X→B 간선 삭제, X와 B를 동시에 창조하는 개입, D와 파생 B 이중 등록, 상관 센서만 원인 등록한 대조에서 오류 검출 |
| 원인 발견 vs 효과 | 실제 영향 없는 주입 및 무관 레버는 별도 표; 양수 기여 요구로 원인 검출 점수를 조작하지 않음 |
| 채택 | 기존 장부·정시율·운전규칙·blocked order 판정 계약 통과 별도; 회복량 하나로 판정하지 않음 |

주입 참집합 G, 탐색 결과 Ĝ에 대해 recall=|G∩Ĝ|/|G|, precision=|G∩Ĝ|/|Ĝ|, exact-set accuracy=1{G=Ĝ}. 단위 비율, 분모 0은 NA. 모형 내 순기여 0이지만 참원인이 존재하는 사례와 실제 무고장 음성 대조를 분리한다. 오류량 e=|sum_i φ_i-v(N)|[대]는 정확 오라클에서 0이어야 한다. 근사 추정 오차가 허용치를 초과하면 정확 오라클과 별도의 근사 시험에 실패한 것으로 판정한다. 원래 시험의 목적이 실제 엔진에서 자동 메커니즘을 찾는 것이라면 정확식 합계만으로 통과시킬 수 없다. 출처 개념: 2025 NeurIPS 단일 원인 가정 https://proceedings.neurips.cc/paper_files/paper/2025/hash/ec87ccda449e853c2876093d682cf3a5-Abstract-Conference.html ; 실제 개입 benchmark 설계 https://www.nature.com/articles/s42003-025-07764-y . TAKT 맹검 결과와 런타임은 not found.

## 7. 평가 모집단과 불확실성: 이웃 분야의 최신 통계 교훈

### 7.1 노출의 정의와 간섭 가정을 별도로 보관

Sävje (2024), Biometrika 111:1–15, https://doi.org/10.1093/biomet/asad019 는 노출 매핑이 관심 효과를 정의하는 역할과 간섭 구조를 가정하는 역할을 분리할 수 있음을 보인다. 우리 경우 "현재 부족 품목 2개" 또는 "상류 배송 밀어내기 발생"이라는 노출 h는 평가 층의 정의에는 유용하다. 그러나 이 요약만으로 다른 차량·공장과의 간섭 구조 전체를 정확히 포착했다고 가정하지 않는다. 같은 h에서도 수요, 도크, 남은 운전시간, 후속 배차에 따라 효과가 달라질 수 있다. h별 분포를 보고하고 전체 연결망의 동일 저장점 연합 재생을 독립 반복의 한 벡터로 보관한다.

실배치 모집단: 판별 실제 운영일/주문 구성/외생 장애·공동 원인 빈도/심각도/계절 및 적재 상태. 실제 빈도 not found. 다섯 판 동일 가중은 연구용 벤치마크이며 실제 배치 모집단과 다르다. 희귀·복합고장을 강화하는 시험은 stress-test 모집단을 별도 표시한다.

### 7.2 희귀 사건, 공통 기준판, 여러 비교의 공동 불확실성

h별 독립 시드 묶음 r=1,…,n_h에서 기여 벡터 d_hr=(φ_A,…, φ_m, v(N), Y_new−Y_base, 원래 비용 차이, 정시율 차이 …). 각 좌표 단위는 별도로 정의한다. 가중 평균:

$$
\bar{\mathbf d}_h=\frac1{n_h}\sum_r\mathbf d_{hr},\quad
\widehat{\boldsymbol\mu}=\sum_h p_h\bar{\mathbf d}_h .
$$

$$
\widehat{\Sigma}_h=\frac1{n_h-1}\sum_r(\mathbf d_{hr}-\bar{\mathbf d}_h)(\mathbf d_{hr}-\bar{\mathbf d}_h)^\top,\quad
\widehat{\operatorname{Cov}}(\widehat{\boldsymbol\mu})=
\sum_h p_h^2\widehat\Sigma_h/n_h .
$$

독립 층 및 고정 p_h 가정이다. 같은 외생 충격을 층 사이에 공유하면 교차 공분산이 필요하다. 대비 벡터 a에 대한 분산은 aᵀCov a이고 각 좌표 단위의 곱을 가진다. 여러 정책이 동일 기준 B를 공유할 때 Δ_a=Y_a−B, Δ_b=Y_b−B이므로 독립 대비가 아니고 공분산은 Cov(Y_a,Y_b)−Cov(Y_a,B)−Cov(Y_b,B)+Var(B)이다. 연합별 표본이 일치하지 않으면 시드별 완전한 게임부터 별도 정의한다.

희귀 원인 과표집 q_h에 대해 p_h/q_h(지원영역 q_h>0)는 배치 위험 평균의 중요도 가중치, 반면 순열 표집 가중은 Shapley 조합 가중치이다. 둘을 혼용하지 않는다. 간단한 합성 예: 복합고장 층에서 net 회복 3대, 일반 층에서 0대, 실배치 빈도 0.01 가정이면 기대 회복 0.03대/판; 평가를 절반씩 했다면 단순 평균은 1.5대/판이다. 실제 빈도가 불명인 경우 0.01을 현장 수치라고 주장하지 않는다. 가중치 변동을 포함한 민감도를 제시한다. 위험 가중의 이웃 분야 근거 https://doi.org/10.1016/j.energy.2022.124997 .

MacKinnon, Nielsen, Webb (2023), Journal of Econometrics, https://doi.org/10.1016/j.jeconom.2022.04.001 는 군집 추론의 유한표본 문제와 pairs cluster bootstrap, wild cluster bootstrap, randomization inference를 정리한다. 특히 적거나 이질적인 군집에서는 단순 점근 추론이 신뢰하기 어려울 수 있다. 우리 대상은 군집 회귀가 아니라 시드별 짝 차이이므로 논문의 wild bootstrap 회귀 권고를 그대로 적용하지 않는다. 본 제안은 사전 고정 시드 묶음 전체를 재표집하고 동일 기준과 모든 연합·정책 벡터를 함께 재표집하는 방법이다. 층당 n_h=1이면 분산 추정 불가, 동일 시드의 많은 틱/작지로 n을 늘리지 않는다. 소표본에서는 정확성 검증과 배치 개선 추론을 별도 보고한다. 유효한 무작위 할당/교환가능성이 없는 상황에서 permutation p-value를 자동 생성하지 않는다. 95% CI는 모형 구조 오류나 개입 정의 오류를 포함하지 않는다.

동시에 여러 원인/정책을 비교한다면 사전 정의한 주 대비와 동시 구간을 사용한다. 예시 구현은 전체 클러스터 bootstrap에서 최대 절대 표준화 대비 통계량의 분위수 c_(1−α)를 구해 각 대비를 estimate±c_(1−α)SE로 표시한다(표준오차가 정의되고 bootstrap이 근사 타당한 경우, 설계 제안). 단일 짝 차이의 일반 t 구간은 독립 반복 n에서 평균±t_(1−α/2,n−1) s/√n, s는 시드별 짝 차이 표준편차[결과 단위], 정규성 또는 근사 조건 필요. n_h가 매우 작은 상황에 대한 유효한 보편 최소 n은 not found. 필요한 반복 수는 pilot의 독립 시드 변동과 원하는 정밀도를 근거로 산정한다.

### 7.3 지식 베이스에 반드시 분리할 필드

| 필드(제안) | 의미/분모/실패 사유 |
|---|---|
| estimand_kind | realized recovery, deploy-weighted recovery, predictive risk sensitivity, optimal-recovery bound, path diagnostic 중 하나 |
| population_id / exposure_definition | 고장 유형/복합고장, 판, 기간, 배치 비중 출처; 노출 요약과 실제 인과 그래프 구분 |
| independent_unit / shared_baseline_id | 독립 외생 테이프 cluster, 모든 연합의 저장점 lineage, 공통 기준판 재사용 ID |
| player / intervention | 원인 그룹과 정상화 규칙, 물리 feasible subset resolver, 당시 관측 정보/사후 정보 구분 |
| reference / horizon / demand_cohort | 종료시각, 비교 기준량, 포함 공장 및 완성·정시율 분모 |
| per-coalition evidence | 상태 hash, 사건 trace, 실제 시행된 조치, 출력 벡터, 제약·원장 검사, 실행시간 |
| covariance / weights / CI | 층별 n, p_h/q_h, 공동 공분산, 근사 MC 및 외생 시드 불확실성 별도 |
| falsification / validity | 주입·음성 대조, 실측 검증 수준, 미확인 항목, 원인 발견과 양품 대수 귀속의 독립 점수 |

이 schema 자체의 동일한 공개 표준은 not found. 이웃 분야 연구에 근거한 프로젝트 제안이다.

## 8. 판정과 미확인 사항

조건부 채택 근거는 원인의 실제 작용 경로를 반사실 복구로 수량화하고, 공동 필요성·자원 경쟁을 효율성 공리로 분해할 수 있다는 점이다. 기존 조사에 추가하는 관점은 전력망 방식의 확률 가중 위험 귀속, 순차 행동과 상태 전파 분리, 경로 흐름 보존 경계, 조건부 민감도에서 무효 센서가 기여를 얻는 반례, 실제 개입 자료에서 합성 benchmark 성능이 재현되지 않는 위험, 노출 정의와 간섭 가정의 구분이다. 모두 실제 연합 가치함수 및 자료 품질의 조건을 필요로 한다.

이번에 결정한 것은 소형 모형 두 메커니즘, 배송/가공시간, 수요, 종료창, 제약과 결과 단위이며 내부 운영 기준으로 확정하지 않는다. 실제 TAKT 원본 상태 파일, 본래 장부 비용 구현·법규 검사 및 실제 엔진 외생 테이프 복원 실험은 수행하지 않았다. 실차/현장 동시 결품 개입별 양품 회복 참값, 실제 8.6일 판 실행시간과 연합 캐시 이득, 자동 RCA 맹검 적중률, 자연 발생 공동고장 확률, 2026 IJCAI 원문의 상세 실험 및 Energy 원문의 정확한 개선율, 현장 운전자 준수 검증은 모두 not found. 현재 실행된 결과는 위 합성 시험 산술·물질수지·저장 복제/순서 불변뿐이다. 라이브러리 통합이나 현장 검증 합격을 주장하지 않는다.

## 9. 이 시각이 우리 사례에 바꾸는 것 → 근거 URL(최종)

| 변경 권고 | 새 근거 URL |
|---|---|
| R1. 전력망처럼 동시 고장 연합의 실제 미공급/회복량을 자원 재배분까지 재생하고 사건 확률로 가중 | https://doi.org/10.1016/j.energy.2022.124997 |
| R2. 사실 정책 회복과 최적 feasible 운용 상한을 다른 게임으로 저장; 원하는 재고 상태와 적법한 개입 구분 | https://doi.org/10.1145/3442188.3445899 ; https://doi.org/10.1016/j.epsr.2024.110669 |
| R3. 후속 배차 행동의 반응 및 상태 전파를 별도 설명하되 혼합 세계가 불가능하면 운영 대안에서 제외 | https://proceedings.mlr.press/v235/triantafyllou24a.html ; https://proceedings.mlr.press/v267/triantafyllou25a.html ; https://arxiv.org/html/2410.12539 |
| R4. 근본 원인 총계와 경로 설명을 분리하고 직렬 간선의 중복 총합 금지 | https://proceedings.mlr.press/v130/wang21b.html ; https://www.jmlr.org/papers/v25/22-0285.html |
| R5. 상관 센서의 target Shapley는 위험 예측 후보일 뿐 복구량 귀속으로 사용하지 않음 | https://doi.org/10.1016/j.envsoft.2021.105115 ; https://arxiv.org/abs/2101.08083 |
| R6. 보완 투입물·실제 사업장·배급과 다른 공장 손실 포함; 산업 단위 대체/재고 수치를 이식하지 않음 | https://doi.org/10.1371/journal.pone.0294574 ; https://www.rieti.go.jp/en/publications/summary/24110001.html |
| R7. 외부 자료로 평균 파급을 검증하되 개별 연합 참값은 통제 재생으로 검증 | https://doi.org/10.1057/s41308-022-00166-8 ; https://www.richmondfed.org/publications/research/working_papers/2022/wp_22-11 |
| R8. shapiq/SVARM으로 근사 계산 별도 비교, DoWhy와 정확 연합 oracle 사용 | https://github.com/mmschlk/shapiq ; https://doi.org/10.1609/aaai.v38i12.29225 ; https://proceedings.mlr.press/v238/kolpaczki24a.html ; https://github.com/py-why/dowhy |
| R9. 정확 합성 시험, 종료창·Q 손실 반례, 독립 맹검과 실제 개입 자료를 차례로 검증 | 본 보고서 §6 실행; https://www.nature.com/articles/s42003-025-07764-y ; https://github.com/stelios30/cf-effect-decomposition |
| R10. 단일 원인/트리 가정 anomaly 후보법을 공동 결품에 직접 채택하지 않음 | https://proceedings.neurips.cc/paper_files/paper/2025/hash/ec87ccda449e853c2876093d682cf3a5-Abstract-Conference.html |
| R11. 시드 묶음·공통 기준판 공동 공분산, 희귀 원인 배치 가중, 노출 정의와 간섭 가정을 별도 기록 | https://doi.org/10.1016/j.jeconom.2022.04.001 ; https://doi.org/10.1093/biomet/asad019 ; https://doi.org/10.1016/j.energy.2022.124997 |
| R12. 회고적 책임과 운영 선택은 별도 문제, 법적 책임 및 정책 채택의 자동 추론 금지 | https://doi.org/10.24963/ijcai.2026/33 ; https://doi.org/10.1145/3442188.3445899 |
