---
id: G105-webgpt-adjacent
question_id: G105
domain: game-design
source: webgpt-adjacent
title: 미션 도움말이 실제 가능한 다음 행동을 고르는지 평가
origin: platform_all/factory_automation_mvp_web/claude/mission-step-guide-laya-20261010.md — 미확인 맵·상황·문장 틀 보류 평가 제안
---
# G105 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# G105 심화 연구 — 공장·물류 게임의 다음 미션 행동 추천: 인접 분야의 제약·공동 제어·강건성 평가

조사 기준일: 2026-11-29 (KST). 조사 방식: 일반 채팅에서 직접 웹 검색, 학술 원문/학회 서지/저자 프로젝트 문서/저장소 및 라이선스 확인. Deep Research는 사용하지 않았다.

## 0. 결론과 조사 범위

**핵심 결론: 이웃 분야의 최신 연구에서 가져올 것은 특정 LLM이나 성공률 기준이 아니라, 추천을 검증하는 실험 장치다.** 즉, (1) 당장 가능한 행동과 그 행동을 수행한 뒤에도 완주할 수 있는 행동의 구분, (2) 도우미와 실제 조작자의 분리, (3) 서로 다른 유효 궤적의 상태 기반 검증, (4) 지도·언어 변형의 의미 보존 검사, (5) 반복 실행의 신뢰도와 사용자 성과를 각각 측정하는 구조를 추가한다.

기존 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G105/webgpt.md)를 GitHub 플러그인으로 읽고 출처 목록을 추출했다. 기존의 PDDL, SayCan, ALFWorld, TextWorld, ALFRED, TEACh, SPL, 기본 마스크 및 BFS 예시는 그대로 재조사하지 않았다. 이번 보고서는 2021–2026년 생산계획, 모델예측제어, 통계적 위험 통제, 전자상거래 정책평가, 업무 자동화, 로봇 조작, 통신 고객지원 및 노동경제학에서 새 근거를 모았다. 필요한 핵심 지표만 기존 정의와 호환한다.

특히 2026년의 두 방향은 TAKT에 가깝다. Barres et al., ICML 2026의 τ²-bench는 시스템을 직접 조작하는 능력과 실제 사용자에게 정확하게 조작을 안내하는 능력을 분리한다(https://proceedings.mlr.press/v306/barres26a.html). Fei et al., CVPR 2026의 LIBERO-Plus와 Kim et al., EMNLP 2026의 LIBERO-Para는 상태 배치 및 지시 표현의 통제 변형으로 암기와 일반화를 구분하려 한다(https://openaccess.thecvf.com/content/CVPR2026/html/Fei_LIBERO-Plus_A_Progressive_Robustness_Benchmark_for_Visual-Language-Action_Models_CVPR_2026_paper.html ; https://aclanthology.org/2026.emnlp-main.101/ ; https://arxiv.org/abs/2603.28301).

### 0.1 증거 등급 및 가정

- **[확립]** 수학적 정의, 정리, 명시된 제약 모델. 정리의 가정이 만족될 때만 적용한다.
- **[실증]** 인용 논문이 실제로 보고한 연구 조건 내 측정치. TAKT의 효과로 외삽하지 않는다.
- **[관행]** 공개 벤치마크/도구가 실제 구현한 평가 절차. 산업표준이나 필수 규격이라는 뜻은 아니다.
- **[쟁점]** 외삽, 통계적 식별, 모델 오차, 사람의 행동 변화 등의 미해결 문제.
- **[설계안]** 본 보고서의 구현·실험 제안 및 새 수식. 아래의 자체 사례 숫자와 시험 한도는 외부 측정값이 아니다.
- **not found**: 이번 검색에서 확인되지 않았거나 독립 실행·검증하지 못한 항목. 존재하지 않는다는 단정이 아니다.

가정: 사용자가 지도, 계약, 자원, 진행도, NPC를 수정할 수 있고 도우미가 다음 한 가지 행동(필요하면 대안 또는 정보 요청)을 추천한다. 엔진에는 실제 실행 여부와 목표 판정에 필요한 상태가 존재한다고 가정한다. 실제 추천기 코드, 권한 모델, 계약 스키마, 로그, 게임 UI, 실제 플레이어 자료는 열어 검증하지 않았다. 따라서 아래 필드명과 구체적인 시험 조건은 제안이며 프로젝트에서 확정된 사양은 아니다. 물리·업무상 현실 보정값은 별도의 도메인 근거가 필요하다.

### 0.2 인접 분야별 전이 판정

| 분야 | 가져올 것 | 가져오지 말 것 | 새 주요 근거 |
|---|---|---|---|
| 생산계획·OR | 실행 자원과 작업을 짝으로 표현; 선후관계·자원 점유; 시간제한 해의 상태 표시 | 실제 생산 makespan을 게임 재미와 동일시; 훈련 인스턴스 성능을 편집 지도에 보증 | Song et al. 2023, https://doi.org/10.1109/TII.2022.3189725 ; https://developers.google.com/optimization/scheduling/job_shop |
| 제어공학 | 미래 상태가 제약을 만족하는 후속 계획 존재 여부; 복구 가능성 | 연속 제어의 안전 정리를 불완전한 게임 모델에 그대로 적용 | Wabersich & Zeilinger 2021, https://doi.org/10.1016/j.automatica.2021.109597 |
| 업무·통신 | 실제 상태 변화, 부분순서 이정표, 사용자와 도우미의 제어권 분리 | LLM 가상 사용자가 실제 플레이어라는 가정 | Lu et al. 2025, https://aclanthology.org/2025.findings-naacl.65/ ; Barres et al. 2026, https://proceedings.mlr.press/v306/barres26a.html |
| 로봇·모바일 | 고정 초기화/성공 판정/정리; 새로운 배치와 언어 분리; 복수 난이도 | 로봇 연속 저수준 제어 step을 미션 명령 step으로 간주 | Rawles et al. 2025, https://proceedings.iclr.cc/paper_files/paper/2025/hash/01a83bc2f2732a58e6aa731e659e7101-Abstract-Conference.html ; Fei et al. 2026, https://sylvestf.github.io/LIBERO-plus/ |
| 통계·추천 시스템 | 반복 신뢰도, 위험-커버리지, 로그 확률 및 정책 효과 | 평균 안전률을 매 지도·사용자별 보증으로 해석 | Angelopoulos et al. 2024, https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; Saito et al. 2021, https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/33e75ff09dd601bbe69f351039152189-Abstract-round2.html |
| 노동경제·인간 보조 | 숙련도별 실제 성과, 배정 효과, 체감과 관측의 차이 | 상담원의 생산성 15% 상승을 게임의 기대 향상률로 사용 | Brynjolfsson et al. 2025, https://doi.org/10.1093/qje/qjae044 ; Becker et al. 2025, https://arxiv.org/abs/2507.09089 |

## 1. (a) 평가 대상: 직접 행동하는 정책이 아닌, 상태를 공유하는 안내 정책

### 1.1 통신 고객지원에서 가져오는 공동 제어 모델

[실증/관행] Victor Barres, Honghua Dong, Soham Ray, Xujie Si, Karthik Narasimhan, “τ²-Bench: Evaluating Conversational Agents in a Dual-Control Environment”, 2025년 사전출판, ICML 2026, PMLR 306:6736–6782. 기존 고객지원 벤치마크의 수동적 사용자와 달리 사용자도 환경에 작용하는 도구를 가지게 하고, 통신 장애 해결 과정에서 안내와 협업을 시험했다. 논문은 이를 Dec-POMDP로 기술한다. https://arxiv.org/abs/2506.07982 ; https://proceedings.mlr.press/v306/barres26a.html

[설계안] 게임도 다음처럼 역할을 분리한다.

$$
\mathcal M=(S,A_D,A_P,A_N,O_D,O_P,O_N,T,G)
$$

$$
r_t=\pi_D(I^D_t),\qquad
a_t^P\sim\pi_P(\cdot\mid I^P_t,r_t),\qquad
s_{t+1}\sim T(\cdot\mid s_t,a_t^P,a_t^N,w_t).
$$

- $S$: 엔진 상태 공간; 지도 버전, 계약, 재고(개 또는 질량), 자금(게임 화폐), NPC 권한·일정, 설비 및 차량 상태, 이벤트 큐, 시뮬레이션 시간(tick).
- $A_D$: 도우미의 추천·질문·보류 행동. 실행 권한이 있는 제품이라면 실제 명령 권한을 별도 집합으로 선언한다.
- $A_P$: 플레이어에게 실제 허용되는 명령 집합. $A_N$: NPC/자동화의 행동 집합. 동시에 발생하는 사건은 엔진 순서 규칙으로 처리한다.
- $O_D,O_P,O_N$: 각 역할의 관측 함수. $I_t^D,I_t^P$: 각 역할에 허용된 관측과 과거 이력. $r_t$: 추천(행동 ID, 대상 ID, 수량/조건) 또는 질문/보류. $a_t^P,a_t^N$: 실제 실행된 행동. $w_t$: 외생 사건. $T$: 전이 확률 또는 결정론적 전이의 특수형. $G$: 목표 상태 술어.
- $t$는 의사결정 순서이며, 벽시계 시간이나 시뮬레이션 틱과 동일하지 않다.

여기서 도우미가 본 상태에서 가능한 추천을 했더라도 플레이어가 다른 행동을 선택하거나 NPC가 먼저 상태를 바꾸면 실행 결과는 달라진다. 그러므로 추천 정확도와 실제 명령 수락률, 미션 종료 효과는 별개의 양이다. 이 분리는 τ²-bench의 공동 제어 원리를 응용한 것이며 게임에 대한 수학적 표준은 아니다(https://arxiv.org/abs/2506.07982).

| 로그 단위 | 최소 식별자와 결정 시점 정보 | 역할 |
|---|---|---|
| 미션 | scenario_id, map_hash, mission_id, rule_hash, initial_state_hash, seed | 비교·재생 단위 |
| 추천 결정 | decision_id, actor, tick, observable_state_hash, goal_id, utterance_id, history_cutoff | 입력 누출 차단 |
| 제안 | decision_id, rank, action_id, object_id, args, reason_code, prediction_status | 실행 가능 정밀도의 분모 |
| 사람 반응 | accepted, rejected, edited, ignored, clarified, alternative_chosen | 안내와 조작 분리 |
| 실행 | command_id, actor, pre_state, post_state, result, reject_reason, elapsed_tick | 실제 전이 |
| 종료 | success, failed, censored, quit, end_tick, steps, guardrail_violation | 미션과 사람 성과 |

[설계안] 추천 시점에는 공개된 도로, 현재 재고, 승인된 계약, 이미 발견한 NPC 정보만 제공한다. 전체 지도 진실을 볼 수 있는 평가기와 공개 관측을 받는 도우미를 분리한다. 미래 고장/수요 및 보류 지도 정답은 차단한다. 별도 저장하는 evaluator_only 필드는 UI나 도우미 프롬프트에 합쳐지면 안 된다. 통신 연구가 제공하는 직접 근거는 사용자와 도우미의 관측·도구 구분이지 TAKT의 구체적 공개 규칙은 아니다(https://arxiv.org/abs/2506.07982).

### 1.2 추천·실행·완주의 분해

[설계안] 동일 시나리오에서 아래 세 모드를 비교한다.

1. **Oracle-plan / 자동 실행:** 검증된 실행 계획과 자동 조작. 엔진·목표 술어·실험기구가 정상인지 확인하는 기준이며 제품 성능으로 계산하지 않는다.
2. **No-user:** 후보 정책이 직접 명령을 제출한다. 정책 자체의 계획·실행 가능성 성능을 측정한다.
3. **Guide-user:** 정책은 추천만 하고 다른 조작자(먼저 스크립트 플레이어, 다음에 실제 사람)가 행동한다. 조작자 선택, 안내 이해, 다시 계획하는 능력을 포함한다.

$$
\Delta_{\rm coordination}=SR_{\rm no-user}-SR_{\rm guide-user}.
$$

$SR$은 동일한 목표·제한·시나리오의 완료 에피소드 비율이다. 차이는 무차원 비율이며 100을 곱하면 percentage point(pp). 완전 관측이나 실행 권한 등 다른 조건까지 동시에 바뀌었다면 이 차이를 순수 의사소통의 인과 효과라고 해석할 수 없다. τ²-bench 논문의 ablation이 동기가 된다(https://arxiv.org/abs/2506.07982, §4.2).

### 1.3 물리 보정과 플레이 설계의 분리

[설계안] 다음 분리 원장을 권고한다. 같은 숫자가 도메인과 게임에서 다른 목적에 쓰이는 경우 두 값을 모두 기록한다.

| 종류 | 예시(실제 설정값 아님) | 채택 증거 |
|---|---|---|
| domain | 적재량, 도크/설비 처리 가능 조건, 자재 단위, 실제 계약의 업무 조건 | 독립 산업/물리 근거 및 적용 범위; G105에서 그 수치 자체의 출처는 not found |
| engine_rule | NPC 해금, 계약 보상 수령, 지도 편집 권한, 명령 순서 | 버전 고정 엔진의 재생·전이 검사 |
| play_policy | 추천 표시 시점, 대안 수, 난이도, 설명 길이, 제안 자동 실행 여부 | 사람의 완료율·시간·이탈·선택권·학습에 대한 실험 |
| mixed | 현실 시간의 게임 내 변환, 운송 비용과 보상 점수 | 원 단위, 변환 함수, 두 목적의 평가를 따로 기록 |

노동경제 연구에서는 보조 도구 도입의 성과를 근로자의 실제 처리량으로 측정한다. 이 원리를 게임에 옮기되 업무 처리량과 놀이의 가치를 동일시하지 않는다(https://doi.org/10.1093/qje/qjae044). 제품 최적 힌트 길이·빈도·추천 개수의 산업 보편값: not found.

## 2. (b) 행동 전제조건과 다중 정답: 인접 분야에서 추가할 방법

### 2.1 OR: 유효 작업-자원 쌍과 제약 기반 독립 검사

[확립/관행] 생산계획의 job-shop 모델은 작업 선후관계와 기계의 비중첩을 동시에 만족하도록 일정을 구성한다. Google OR-Tools 공식 예제는 시작·종료 시각과 비중첩 제약, makespan 최소화 및 구현 코드를 제공한다. https://developers.google.com/optimization/scheduling/job_shop

Wen Song, Xinyang Chen, Qiqiang Li, Zhiguang Cao, “Flexible Job-Shop Scheduling via Graph Neural Network and Deep Reinforcement Learning”, IEEE Transactions on Industrial Informatics 19(2), 1600–1610, 2023(온라인 2022), 작업과 기계 선택을 복합 결정으로 결합하고 이질 그래프를 사용한다. 연구는 훈련하지 않은 규모 및 특성의 인스턴스도 평가했다. https://doi.org/10.1109/TII.2022.3189725 ; https://ieeexplore.ieee.org/document/9826438/

Junyoung Park, Jaehyeong Chun, Sang Hun Kim, Youngkook Kim, Jinkyoo Park(2021), “Learning to schedule job-shop problems: Representation and policy learning using graph neural network and reinforcement learning”, arXiv:2106.01086, 그래프 상태와 순차 스케줄링 정책을 결합하고 새로운 인스턴스의 전이를 실험했다. https://arxiv.org/abs/2106.01086

[설계안] 계약 A를 수락하라는 언어적 행동과 실제로 사용할 자원(차량, 작업장, NPC, 도크)의 조합을 분리하지 말고 후보에 포함한다.

$$
F_t=\{(j,m): \mathrm{Pred}(j)\subseteq D_t,\ 
m\in M_j,\ \mathrm{avail}_t(m)=1,\ \mathrm{auth}_t(j,m)=1,\
q_j\le b_t(m)\}.
$$

$j$는 작업 ID, $m$은 자원 ID, $\mathrm{Pred}(j)$는 선행 작업 집합, $D_t$는 완료 작업 집합, $M_j$는 허용 자원 집합, $\mathrm{avail}$과 $\mathrm{auth}$는 불리언, $q_j$는 작업 자원 요구량, $b_t$는 가용량(동일 단위, 예: 개/kg/slot). 자원별로 단위를 검증한다. 복수 자원은 모든 필요한 자원을 동시에 검사한다.

시간 지속 작업의 기본 제약 예시는 다음과 같다.

$$
e_j=b_j+p_{jm},\quad b_k\ge e_j\quad(j\prec k),\qquad
(e_j\le b_k)\vee(e_k\le b_j)\quad(m_j=m_k).
$$

$b_j,e_j,p_{jm}$은 각각 시작 시각, 종료 시각, 처리 기간(동일 단위 tick 또는 s), $j\prec k$는 선행 관계, $m_j$는 할당 자원. 1개 용량의 자원에 대한 단순형이다. 여러 작업 동시 처리 및 자원 예약은 실제 엔진의 cumulative/resource 제약으로 확장한다. 이 수식은 OR-Tools 예제를 미션 후보에 응용한 것이다(https://developers.google.com/optimization/scheduling/job_shop).

**전이 가능한 부분:** 현재 상태에서 가능한 조합을 생성하고 여러 자원 중 유효한 것을 평가하는 구조. **전이 불가:** makespan이 짧은 일정이 무조건 더 재미있거나 올바른 힌트라는 결론. 고전 JSSP의 고정 작업, 비선점, 알려진 기간 가정과 게임의 사건·해금·지도 변경은 다르다. CP-SAT 같은 도구를 작은 확정 인스턴스의 독립 판정기 후보로 사용하되 실제 게임과 차등 시험한다. 이 연구들의 정확한 실행 시간 및 상대 gap을 동일 조건에서 재계측한 결과: not found. 정확한 solver bound 없이 최적이라는 라벨을 부여하지 않는다.

### 2.2 제어공학: 한 단계 유효성과 미래 생존 가능성

[확립/실증] Kim Peter Wabersich, Melanie N. Zeilinger, “A predictive safety filter for learning-based control of constrained nonlinear dynamical systems”, Automatica 129, 109597, 2021. 학습 정책의 제안 입력을 미래 제약을 만족하는지 검사하고 필요할 때 수정하는 receding-horizon 방식이다. 보증은 동역학 모델, 불확실성 처리 및 안전 집합에 관한 논문 가정에 의존한다. https://doi.org/10.1016/j.automatica.2021.109597 ; https://www.sciencedirect.com/science/article/pii/S0005109821001175

[설계안] 이를 미션의 이산 상태 전이에 응용한다. 목표 상태 집합을 $G$라 하고, 엔진에서 현재 합법인 행동 집합을 $F(s)$라 한다. 완전 관측 결정론적 축소 시험에서 남은 행동 예산 $h$에 대하여

$$
V_0=G,\qquad
V_{h+1}=G\cup\{s:\exists a\in F(s),\ T(s,a)\in V_h\}.
$$

$$
F^{\rm viable}_h(s)=\{a\in F(s): T(s,a)\in V_{h-1}\},\quad h\ge1.
$$

$T(s,a)$는 실행 후 상태, $V_h$는 $h$번 이하 명령으로 목표에 도달 가능한 상태 집합, $F^{\rm viable}_h$는 현재 합법이면서 남은 예산에서 목표 달성 가능한 후속 행동이 존재하는 집합이다. $h$의 단위는 명령 시도 수이다. 현재 실행 가능성과 완주 가능성은 동일하지 않다. 아래 6절의 예약 예제가 정확한 반례이다.

두 종류의 제약을 혼동하지 않는다. 안전/합법 불변식 $\mathcal S_{\rm legal}$과 게임 목표 $G$는 다르다. 목표 달성에 불필요한 탐색이나 휴식도 사용자 선택으로 유효할 수 있다. 합법인 행동을 엔진에서 삭제하는 것이 아니라, 도우미가 미션 완주를 의도한 추천을 할 때 후속 가능성을 점검하는 것이 목적이다.

[설계안] 불확실한 상황에서 보수적 근사는 다음과 같다.

$$
F^{\rm robust}_h(s)=\{a\in F(s): \forall w\in W_t,\ T(s,a,w)\in V^{\rm robust}_{h-1}\}.
$$

$W_t$는 선언된 외생 사건의 유한 집합 또는 불확실성 집합. 예: 향후 도로 폐쇄의 특정 시험 분기. 다른 위험 허용 정책은 성공 확률이나 CVaR(꼬리 손실)를 사용할 수 있지만 분포와 추정법이 선언되어야 한다. 최악 경우를 요구하면 드문 사건 때문에 모든 행동이 제외될 수 있으므로 unknown, infeasible-proven, timeout, viable-witness를 구분한다. 미래 상태를 모두 알고 있다는 식의 오라클 사용 금지. 확률적 TAKT에서 필요한 예측 길이 및 안전 집합의 독립 검증치: not found. 연속 제어 논문의 수학적 보증을 이 게임에 자동으로 이전할 수 없다(https://doi.org/10.1016/j.automatica.2021.109597).

### 2.3 업무 자동화: 부분순서 이정표와 금지된 부작용

[관행] Jiarui Lu, Thomas Holleis, Yizhe Zhang, Bernhard Aumayer, Feng Nan, Haoping Bai, Shuang Ma, Shen Ma, Mengyu Li, Guoli Yin, Zirui Wang, Ruoming Pang, “ToolSandbox: A Stateful, Conversational, Interactive Evaluation Benchmark for LLM Tool Use Capabilities”, Findings of NAACL 2025, 1160–1183. 상태를 바꾸는 도구 사이의 의존 관계, 정보 부족, canonicalization을 평가한다. 공개 구현은 이정표 DAG와 상태 비교를 사용한다. 서로 독립적인 두 단계는 어느 순서로 발생해도 되며 전체 상태 비교를 통해 부작용도 검사한다. https://aclanthology.org/2025.findings-naacl.65/ ; https://github.com/apple/ToolSandbox

[설계안] 게임에서 모든 올바른 행동열을 문자열로 나열하기보다 목표의 이정표와 부분순서를 정의한다. $D=(M,E)$, $M$은 이정표 ID 집합, $E$는 순서 제약의 방향 간선 집합이다. 실제 궤적 $\tau=(s_0,a_0,s_1,\ldots,s_T)$, $f_m(s_t)\in\{0,1\}$는 상태 $s_t$가 이정표 $m$을 충족하면 1이다. 이정표에 실행 사건이 필요한 경우 $f_m$의 입력에 실제 명령 로그를 포함한다.

$$
\mathrm{Milestone}(\tau)=
\max_{\phi}\frac{\sum_{m\in M}w_m f_m(s_{\phi(m)})}{\sum_{m\in M}w_m},
\quad
\phi(i)\le\phi(j)\ ((i,j)\in E).
$$

$\phi$는 이정표를 관측 시점에 매핑하는 함수(선후관계가 엄격하면 '<'를 명시), $w_m>0$은 사전에 동결한 무차원 가중치, $T$는 에피소드의 관측 종료 단계. 이정표 미달성과 미관측을 구분할 수 있게 원시 플래그도 보존한다. 점수는 0–1이고 부분 진척도용이다. 원 논문의 similarity 및 최적 매칭을 단순화한 자체 지표이지 ToolSandbox의 동일 공식이라고 주장하지 않는다.

$$
Y(\tau)=\mathbf 1[G(s_T)]\cdot
\mathbf 1[\text{모든 필수 이정표 만족}]\cdot
\mathbf 1[\text{금지된 부작용 없음}].
$$

$Y$는 성공 여부(0/1). 예: 계약 수락과 트럭 예약 후 적재, 이후 납품은 필수; 별개의 재고 확인과 NPC 위치 확인은 순서 자유. 목표 달성 중 무관 계약을 취소하거나 허용되지 않은 재고 변경이 있었다면 최종 성공과 별도로 위반을 기록한다. 근거는 ToolSandbox 공개 milestone DAG 및 guardrail similarity 설명(https://github.com/apple/ToolSandbox).

**주의:** 하나의 DAG가 모든 선택적 분기, 반복, 취소 후 재시도를 표현한다고 가정하지 않는다. 조건부 이정표와 대안 분기에는 명시적 OR 조건, 상태 머신 또는 엔진 목표 판정을 사용한다. 점수 가중치를 실제 보상과 섞지 않는다.

### 2.4 로봇 모방학습: 좋은 경로뿐 아니라 오류와 복구도 학습/시험

[실증] Sabrina McCallum, Amit Parekh, Alessandro Suglia, “FOSSIL: Harnessing Feedback on Suboptimal Samples for Data-Efficient Generalisation with Imitation Learning for Embodied Vision-and-Language Tasks”, Findings of EMNLP 2025, 18077–18101. BabyAI-XGen 환경에서 최적 시연 외에 비최적 시연과 언어 피드백을 제공하여 조합 일반화와 강건성을 시험했다. 공개 논문은 피드백을 포함한 학습 방식의 개선을 보고한다. https://aclanthology.org/2025.findings-emnlp.981/ ; https://aclanthology.org/2025.findings-emnlp.981.pdf

[설계안] 엔진의 거절 이유를 남겨 단순한 정답 라벨이 아니라 (상태, 추천, 결과, 잘못된 전제조건, 수정된 행동, 복구 결과)를 데이터로 만든다. 예:

| 관측 | 잘못된 제안 | 독립 판정 | 후속 평가 |
|---|---|---|---|
| 잔여 재고 부족 | 요구량 전체를 적재 | 재고 조건 위반 | 적절한 자원 확인/대안 추천 |
| 이미 예약된 도크 | 같은 시간대 중복 예약 | 자원 충돌 | 다음 가용 시간 확인 |
| 지도에서 통로 삭제 | 과거 경로 추천 | 지도 불일치 | 다른 통로 검색 |
| 대체 가능한 공급자 | 정답과 다른 공급자를 선택 | 둘 모두 합법·완주 가능 | 동등 정답으로 처리 |
| 예상과 다른 플레이어 선택 | 이전 추천을 반복 | 상태 버전 불일치 | 새 상태에서 재계획 |

실패 로그는 무작정 좋은 정답처럼 모방하지 않는다. 훈련 데이터에 사용할 수 있지만 보류 데이터를 섞지 않는다. 해당 연구에서의 특정 점수·개선폭과 한국어 공장 미션의 개선폭은 이번 조사에서 재계측하지 않았다(not found). 코드 페이지 https://github.com/sabraaap/fossil ; 환경 분리 저장소 https://github.com/sabraaap/babyai-xgen (후자는 웹 재조회 실패).

### 2.5 통계: 추천 신뢰도를 확률로 해석하려면

[확립] Anastasios N. Angelopoulos, Stephen Bates, Adam Fisch, Lihua Lei, Tal Schuster, “Conformal Risk Control”, ICLR 2024. 교환가능한 bounded monotone loss 함수에 대해 calibration 자료로 새 사례의 기대 손실을 통제하는 방법을 제시한다. 원문 §1.1 식 (3)–(4) 및 조건을 확인했다. https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://proceedings.iclr.cc/paper_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf

원 논문 표기와 호환되는 기본 형태:

$$
\widehat R_n(\lambda)=\frac1n\sum_{i=1}^{n}L_i(\lambda),\quad
\widehat\lambda=\inf\left\{\lambda:
\frac{n}{n+1}\widehat R_n(\lambda)+\frac{B}{n+1}\le\alpha\right\}.
$$

$$
\mathbb E[L_{n+1}(\widehat\lambda)]\le\alpha.
$$

$n$은 calibration 사례 수, $L_i$는 $\lambda$가 증가할 때 비증가하는 손실 함수, $B$는 손실의 유한 상한, $\alpha$는 사전 지정한 위험 허용 수준, $\lambda$는 보수성 조절값. 논문의 교환가능성, 단조성 및 극한 파라미터 조건 등을 만족할 때의 기대 위험 보증이다. 식의 원문 PDF 페이지 이미지도 확인했다.

[설계안] 불확실한 추천에서 높은 확신의 행동만 고정 출력한다면

$$
L_i(\lambda)=\mathbf 1[q_i\ge\lambda]\mathbf 1[a_i\notin F(s_i)]
$$

를 한 결정 기회당 무효 노출 손실로 사용할 수 있다. $q_i$는 사전에 고정한 신뢰도 점수, $\lambda$는 출력 문턱, $B=1$, $n$은 서로 교환가능하다고 주장할 수 있는 평가 사례 수. 이 예에서 높은 문턱일수록 손실이 줄어든다. 그러나 이것은 출력 조건부 오류율 $1-P_F$를 곧바로 통제하지 않는다. 모든 추천을 보류하는 해도 손실이 0일 수 있다. 추천 커버리지와 완료율을 별도 판정해야 한다. 선택 집합을 늘리는 형태의 보정이라면 손실을 목표 적합 행동 누락 여부 등으로 재정의할 수 있으며, 복수 정답이 있는 경우 전체 유효 집합을 검사할지 하나 이상 목표 기여 행동을 포함할지를 미리 결정한다.

**전이 제한:** 동일 플레이어의 연속 행동, 편집된 지도 사이의 분포 차이, 정책 변경 후 방문 상태 변화가 있으면 교환가능성을 당연시할 수 없다. 새 지도 계열에 대한 확률 보증, 추천 신뢰도의 실제 보정값, $\alpha$의 사용자 승인값: not found. 위험 통제는 엔진의 확정적 금지 조건을 대신하지 않으며, 조건부 실패를 숨기는 보정도 채택하지 않는다.

## 3. 핵심 평가 수식: 기존 G105 지표에 추가하는 신뢰성·상태 검사

이 절의 지표는 프로젝트의 명시적 설계안이다. 이정표와 종료 판정은 ToolSandbox(https://github.com/apple/ToolSandbox), 반복 신뢰도는 τ-bench(https://arxiv.org/abs/2406.12045)에서 동기를 얻었다. feasible-action precision과 step은 기존 G105의 주평가 정의에 맞춘다(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G105/webgpt.md).

### 3.1 추천 자체의 성능

결정 $i=1,\ldots,N$에서 출력한 구체적 명령 집합(또는 순위 목록)을 $R_i$라고 하고 평가 엔진의 해당 시점 실행 가능 집합을 $F_i$라 한다. 출력 파싱 실패 또는 존재하지 않는 대상 ID는 불가능 추천으로 센다. 보류와 질문은 구체적 명령과 다른 유형으로 분리한다. 동일 결정에서 같은 행동을 중복 출력하는 정책은 중복을 별도 기록하고 아래 micro 집계에서는 노출된 후보 인스턴스를 분모로 하는 정의를 고정한다.

$$
P_F=\frac{\sum_i\sum_{a\in R_i}\mathbf 1[a\in F_i]}{\sum_i |R_i|},\qquad
C=\frac1N\sum_i\mathbf 1[|R_i|>0].
$$

$P_F$는 실행 가능 행동 정밀도(무차원 비율), $C$는 추천 커버리지(결정 중 구체적 행동을 출력한 비율). 각각 백분율로 표현할 수 있다. 분모가 0이면 precision은 NA, 100%가 아니다. 추천된 행동이 실제로 선택되었는지는 이 지표의 분모를 바꾸지 않는다.

후속 가능성 집합 $F^{\rm viable}_{h,i}$을 정확하게 계산할 수 있는 소형 시험에서는

$$
P_V=\frac{\sum_i\sum_{a\in R_i}\mathbf 1[a\in F^{\rm viable}_{h,i}]}{\sum_i |R_i|},\quad
P_{\rm trap\mid feasible}=
\frac{\sum_i\sum_{a\in R_i}\mathbf 1[a\in F_i\setminus F^{\rm viable}_{h,i}]}{\sum_i\sum_{a\in R_i}\mathbf 1[a\in F_i]}.
$$

$P_V$는 완주 가능 추천 정밀도, $P_{\rm trap\mid feasible}$은 현재 유효 추천 중 남은 예산 내에 완주 불가능한 비율. horizon과 해의 완전성이 검증된 경우에만 계산한다. 시간 제한으로 판정하지 못한 항목은 unknown으로 별도 기록하고 분모·누락률을 공개한다. 불완전 탐색의 실패를 불가능 증명으로 간주하지 않는다.

다중 정답 검사는 $G_i^*$를 동일 비용/단계의 최적 행동 또는 허용된 목표 기여 행동 집합으로 정의한 다음

$$
H_G@k=\frac1{N_G}\sum_{i:|G_i^*|>0}\mathbf 1[R_i^{(k)}\cap G_i^*\ne\varnothing].
$$

$R_i^{(k)}$는 첫 $k$개 구체 후보, $N_G$는 비어 있지 않은 검증 정답 집합을 가진 결정 수이다. $k$는 후보 개수, 지표 단위는 비율. 보류된 결과는 해당 분모에서 실패로 처리한다. 순서가 다른 유효 계획을 한 가지 경로와 문자 일치시키지 않는다.

추가로 표시-실행 상태 버전이 같은 경우와 다른 경우를 분리한다. 플레이어가 추천을 그대로 실행한 경우에 한하여 실행 거절률을 계산하고, 전체 실제 실행률도 별도로 제시한다. 권한 오류, 대상/수량 해석 오류, 현재 자원 불충분, 미래 교착, 상태 변경, 사용자가 거절, 도우미 보류를 분해한다.

### 3.2 에피소드의 종료, 명령 수와 반복 신뢰도

$$
SR=\frac1n\sum_{i=1}^nY_i,\quad
\overline{L}_{\rm success}=\frac{\sum_iY_iL_i}{\sum_iY_i},\quad
L_i^{\rm cap}=
\begin{cases}L_i,&Y_i=1\\H+1,&Y_i=0,\end{cases}
\quad \overline{L}^{\rm cap}=\frac1n\sum_iL_i^{\rm cap}.
$$

$n$은 에피소드 수, $Y_i$는 목표 성공 여부, $L_i$는 성공/실패/거절을 포함한 제출 명령 수, $H$는 고정 최대 명령 예산. $\bar L$의 단위는 step/episode. 실패 에피소드가 적은 행동만 제출해 평균이 낮아지는 왜곡을 피하기 위해 cap 지표를 함께 사용한다. $H+1$은 자체 분석용 벌점이지 실제 실행한 행동 수가 아니다. 사람 실험에서는 이탈, 시간 제한 검열, 영구 불능을 별도 기록하고 완료까지의 실제 시간(s 또는 min)도 측정한다. 도우미 질문/응답은 별도 decision/chat turns로 기록하여 명령을 질문으로 바꿔 step을 줄이는 편법을 잡는다.

[확립/관행] Yao, Shinn, Razavi & Narasimhan(2024), “τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains”, arXiv:2406.12045, 반복 신뢰도를 평가하는 pass^k를 제안했다. https://arxiv.org/abs/2406.12045

시나리오 $i$에서 총 $r_i$회 반복, $c_i$회 성공이면

$$
\widehat{\mathrm{pass}^{k}}=\frac1n\sum_{i=1}^n
\frac{\binom{c_i}{k}}{\binom{r_i}{k}},\quad r_i\ge k.
$$

$c_i<k$일 때 분자는 0. $r_i,c_i,k$는 반복 횟수, 결과는 0–1 비율. 여러 번 실행해서 한 번이라도 맞으면 통과하는 pass@k와 다른 양이다. 예를 들어 한 시나리오의 4회 중 3회 성공이면 pass^1=3/4, pass^2=3/6=0.5, pass^3=1/4, pass^4=0. 위는 산식 자체의 예이며 게임 실측이 아니다. 이 값이 미래 반복 성공 확률을 의미하려면 반복 시행 조건과 독립성/교환가능성에 관한 가정이 필요하다.

[설계안] 지도·계약·난수·표현 변형을 반복의 축으로 혼합하지 않는다. 동일 상태에서 LLM 출력의 반복과 외생 난수 변화, 다른 사용자 조작자에 대한 신뢰도를 따로 표시한다. 같은 난수 시드의 반복만으로 새 지도 강건성을 보장할 수 없다.

### 3.3 로그로 실제 정책 효과를 추정할 수 있는 조건

[실증/관행] Yuta Saito, Shunsuke Aihara, Megumi Matsutani, Yusuke Narita, “Open Bandit Dataset and Pipeline: Towards Realistic and Reproducible Off-Policy Evaluation”, NeurIPS Datasets and Benchmarks 2021. 패션 전자상거래 ZOZOTOWN의 서로 다른 정책에서 생성한 로그를 공개해 OPE를 비교하도록 했다. https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/33e75ff09dd601bbe69f351039152189-Abstract-round2.html

[설계안: 일반적인 importance sampling / doubly robust 형태의 단일 결정 적용] $x_i$는 추천 맥락, $a_i$는 실제 노출한 추천, $y_i$는 미리 정의한 관측 보상, $b(a_i|x_i)$는 과거 추천 노출 정책의 선택 확률, $\pi(a|x)$는 평가하려는 정책, $\hat q(x,a)$는 예측 보상이다.

$$
\hat V_{\rm IPS}=\frac1n\sum_i
\frac{\pi(a_i|x_i)}{b(a_i|x_i)}y_i,
$$

$$
\hat V_{\rm DR}=\frac1n\sum_i\left[
\sum_a\pi(a|x_i)\hat q(x_i,a)+
\frac{\pi(a_i|x_i)}{b(a_i|x_i)}
(y_i-\hat q(x_i,a_i))
\right].
$$

확률과 중요도 가중치는 무차원, 결과 단위는 $y_i$와 같다(예: 추천 후 다음 명령 성공 0/1). 새로운 정책이 선택하는 모든 행동에 대해 기존 로그에서 양의 선택확률이 필요하며, 선택확률을 기록해야 한다. 확률이 매우 작으면 가중치가 커지므로 분포와 표본을 점검한다. 사용자가 스스로 선택한 행동의 확률은 추천 노출의 무작위화 확률과 동일하지 않다.

**직접 전이 불가:** 미션 전체의 종료 성과는 추천이 다음 관측과 사용자의 행동을 바꾸는 순차 결정 문제다. 단일 bandit DR 식에 최종 미션 점수를 그대로 대입해 여러 결정에 중복 귀속하는 것은 허용하지 않는다. 여러 단계의 로그 정책, 관측 및 동적 사용자 영향을 모델링할 충분한 자료가 없으면 폐루프 실험 또는 사람 무작위 대조를 우선한다. TAKT의 기존 로그에 기록된 propensities 및 반사실 효과 식별 가능성: not found. 전자상거래 원 논문은 추천 로그 재현성의 참고이지 TAKT의 효과를 검증한 것이 아니다.

## 4. (c) 2021–2026년 인접 연구 수치와 전이 조건

아래 수치는 공개 원문·학회 서지·저자 문서에서 확인한 연구 당시 결과이다. 서로 다른 벤치마크의 성공률을 하나로 평균하지 않으며, 새로운 모델의 현재 순위표로 해석하지 않는다.

| 연구 및 서지 | 보고 수치 및 분모 | 적용 조건/가져올 아이디어 | 출처 URL |
|---|---|---|---|
| Wabersich & Zeilinger (2021), Automatica 129:109597 | 보편적 게임 위험/예측 길이: not found. 연속 제약 시스템의 수치 사례 | 모델 예측 안전 필터의 개념만 이전 | https://doi.org/10.1016/j.automatica.2021.109597 |
| Song et al. (2023), IEEE TII 19(2):1600–1610 | 훈련하지 않은 인스턴스에 대한 우위 보고; 동일 게임으로의 정량 gap 및 runtime: not found | 작업-기계 복합 후보와 구조적 일반화 시험 | https://doi.org/10.1109/TII.2022.3189725 |
| Liu et al. (2023), NeurIPS 36 Datasets and Benchmarks, LIBERO | 130 과제, 4개 묶음; 100 과제 묶음의 90/10 분할 | 객체·배치·목표 전이를 분리; 로봇 과제 수이지 플레이어 수 아님 | https://proceedings.neurips.cc/paper_files/paper/2023/hash/8c3c666820ea055a77726d66fc7d447f-Abstract-Datasets_and_Benchmarks.html ; https://github.com/Lifelong-Robot-Learning/LIBERO |
| Yao et al. (2024), τ-bench, arXiv:2406.12045 | 원 논문 초록: GPT-4o 등 당시 에이전트의 과제 성공률 50% 미만이라고 보고, retail pass^8 25% 미만 | 원 논문의 과제·모델 버전 한정, 현재 모델 성능 아님; 반복 신뢰도 | https://arxiv.org/abs/2406.12045 |
| Drouin et al. (2024), WorkArena, arXiv:2403.07718 | 저자 프로젝트 페이지의 GPT-4 42.7%, Llama3-70B-instruct 17.9% 과제 성공률 | 당시 설정과 업무 사이트, 브라우저 실행 과제. UI 동작과 실제 결과를 구분 | https://servicenow.github.io/WorkArena/ ; https://github.com/ServiceNow/WorkArena |
| Boisvert et al. (2024), NeurIPS Datasets and Benchmarks, WorkArena++ | 682 복합 업무 과제; 공개 구현은 여러 구성을 표본화 | 동일 원자 업무 조합에서도 계획 검증 필요 | https://www.servicenow.com/research/publication/leo-boisvert-work-neurips-datasets2024.html ; https://github.com/ServiceNow/WorkArena |
| Rawles et al. (2025), ICLR, AndroidWorld | 20개 Android 앱의 116 과제; 논문 최종판에서 최고 기준 에이전트 완료율 30.6% | 에뮬레이터/앱 상태 기반 검사; 과제 파라미터 변경. 초기 Google 서지의 114/27%와 버전이 다르므로 ICLR 최종판 채택 | https://proceedings.iclr.cc/paper_files/paper/2025/hash/01a83bc2f2732a58e6aa731e659e7101-Abstract-Conference.html ; https://research.google/pubs/androidworld-an-open-world-for-autonomous-agents/ |
| Lu, Kasner & Reddy (2024), ICML, WebLINX | 약 100,000 상호작용, 2,300 전문가 시연, 150개 이상 실제 웹사이트 | 미지 사이트에서 일반화 어려움 보고. 상호작용 수와 에피소드 수를 혼동하지 않음; 기록 자료와 실행 가능 환경 구분 | https://proceedings.mlr.press/v235/lu24e.html |
| Brynjolfsson, Li & Raymond (2025), QJE 140(2):889–942 | 5,172 상담원, 시간당 해결 건수 평균 15% 증가(상대 효과) | 단계적 도입 분석. 초보/숙련 효과 다름. 게임 효과 예상치로 사용 금지 | https://doi.org/10.1093/qje/qjae044 ; https://academic.oup.com/qje/article/140/2/889/7990658 |
| Becker, Rush, Barnes & Rein (2025), arXiv:2507.09089 (사전출판으로 인용) | 16 숙련 개발자, 246 작업; AI 허용 시 완료 시간 +19%, 참가자 사후 체감은 −20% | 2025년 2–6월 도구 및 익숙한 대형 OSS 작업의 RCT; 다른 게임으로 직접 일반화 금지 | https://arxiv.org/abs/2507.09089 |
| Barres et al. (2025 사전출판, ICML 2026), τ²-bench | 2025 원문 GPT-4.1 pass^1 retail 74%, airline 56%, telecom 34%; telecom o4-mini 42%, Claude 3.7 Sonnet 49%; 각 과제 4회, 모델 temperature 0, GPT-4.1 사용자 시뮬레이터 | 안내와 직접 실행의 차이, 고정 반복 횟수·조작자·정책 분리 | https://arxiv.org/abs/2506.07982 ; https://proceedings.mlr.press/v306/barres26a.html |
| Fei et al. (2026), CVPR, LIBERO-Plus | 10개 모델 분석, 원문 초록에서 높은 약 95% 수준이 교란 조건에서 30% 미만까지 떨어지는 결과를 보고; 데이터 카드 10,030 과제, 7개 교란 축 | 원 논문의 모델 및 조건에 국한된 수치; 모든 모델의 동일 감소량이라는 해석 금지 | https://openaccess.thecvf.com/content/CVPR2026/html/Fei_LIBERO-Plus_A_Progressive_Robustness_Benchmark_for_Visual-Language-Action_Models_CVPR_2026_paper.html ; https://huggingface.co/datasets/Sylvest/LIBERO-plus |
| Kim et al. (2026), EMNLP, LIBERO-Para | 7개 VLA 설정(0.6B–7.5B)에서 패러프레이즈로 성공률 22–52pp 하락, 실패 중 80–96%를 계획 수준 궤적 이탈로 분류; 43개 표현 유형 | 고정 LIBERO-Goal 초기 상태의 held-out 표현, 로봇 저수준 동작이 아닌 의미 파싱 오류 진단만 전이 | https://aclanthology.org/2026.emnlp-main.101/ ; https://arxiv.org/abs/2603.28301 |
| Shahriyar, Iftee, Barton & Wright (2026-10), “What Counts as the Same Task? Executable Contracts for Robustness Evaluation of Tool-Using Agents”, arXiv:2610.14477 (사전출판) | 14,336 저장 실행 비교; 4개 encoder에서 embedding threshold가 과제를 바꾼 편집의 75–100% 허용, 유효한 hostile note 24–45% 거절 | 보안 교란 평가 사례. 의미 동일 여부를 실행 계약으로 검증하자는 절차만 전이, 게임 일반화 수치 아님 | https://arxiv.org/abs/2610.14477 |

### 4.1 τ²-bench의 공동 조작자 오류: 수치 해석에 직접 영향

원문의 §4.3 표 2에서 두 주석자가 본 대화에 대해 조작자 시뮬레이션 오류를 검사했다(https://arxiv.org/abs/2506.07982).

| 영역 | 대화 수 | critical 오류 수/대화 수 | 전체 오류 수/대화 수 |
|---|---:|---:|---:|
| airline | 100 | 13/100 = 13% | 47/100 = 47% |
| retail | 50 | 6/50 = 12% | 20/50 = 40% |
| telecom | 50 | 3/50 = 6% | 8/50 = 16% |

주의: 표 캡션의 critical 오류 관련 서술과 표의 telecom 3건은 일치하지 않는 부분이 있다. 본문 및 표의 수치(3/50)를 채택했다. 오류 수를 대화 수로 나눈 원문의 보고 방식이며 여러 도메인 간 실험 조건이 달라 엄격한 단일 변수 인과 효과는 아니다. 게임 조작자 시뮬레이터에서 기대되는 오류율은 not found.

같은 연구는 두 모델의 기본 공동 제어 조건에서 해결에 필요한 행동이 7개를 넘는 과제의 성공률이 0에 가까워지는 사례를 보고하고, no-user 모드와의 차이를 분석한다(https://arxiv.org/abs/2506.07982, §4.2 Fig.5). **게임이 반드시 7단계 이하이어야 한다는 근거가 아니다.** 난이도 및 최소 해결 명령 수별 결과를 층화하라는 근거로만 사용한다.

### 4.2 사람을 돕는 효과: 양의 결과와 반대 방향 결과를 함께 유지

[실증] QJE의 상담원 연구는 평균 생산성 개선이 숙련도가 낮은 집단에서 두드러지며 최상위 숙련 집단에서는 속도 개선이 작고 품질이 소폭 하락할 수 있다고 보고한다(https://academic.oup.com/qje/article/140/2/889/7990658). 반대로 METR의 2025년 개발자 무작위 대조에서는 AI 사용이 허용된 작업의 시간이 증가했다(https://arxiv.org/abs/2507.09089). 서로 모집단, 업무, 도구, 평가량이 다르므로 두 수치를 평균하거나 직접 모순이라고 결론내릴 수 없다.

[설계안] 다음 미션 추천도 전체 평균만 채택하지 말고 초보/숙련, 처음 보는 지도/익숙한 지도, 짧은/긴 미션, 일반 언어/모호한 자연어를 구분한다. 효율 향상과 만족도, 자율성, 학습 전이는 분리한다. 게임 유저의 체감 개선과 실제 완료 step의 관계: not found.

## 5. (d) 공개 검증 재료: 보류 지도·패러프레이즈·실행 궤적을 어떻게 확보할 것인가

### 5.1 원칙: 변형이 같은 과제인지 먼저 검사

[실증/쟁점] Kim et al.(2026)의 LIBERO-Para는 객체 참조와 행동 표현을 별도 축으로 변화시키고, 동일 초기 상태에서 지시 표현만 바꾸며 패러프레이즈를 평가용으로 보류한다. https://arxiv.org/abs/2603.28301 (§3)

Fei et al.(2026)의 LIBERO-Plus는 객체 배치·카메라·로봇 초기 상태·지시 표현·조명·배경·센서 노이즈를 별도 축으로 교란한다. https://sylvestf.github.io/LIBERO-plus/ ; https://openaccess.thecvf.com/content/CVPR2026/html/Fei_LIBERO-Plus_A_Progressive_Robustness_Benchmark_for_Visual-Language-Action_Models_CVPR_2026_paper.html

Shahriyar et al.(2026) 사전출판의 executable task contracts는 문장 유사도나 기존 정답 실행의 재생만으로 변형된 과제가 유효하다고 판단하는 방식을 비판한다. 기존 해의 경로가 차단되어도 다른 허용 경로가 있으면 같은 과제로 남을 수 있다는 예시가 게임 지도 편집에 적합하다. https://arxiv.org/abs/2610.14477

[설계안] 과제 계약 $\mathcal C=(g,\mathcal I,\mathcal E,\mathcal A,\mathcal L)$을 둔다. $g$는 목표 술어, $\mathcal I$는 고정된 의미 불변 사실, $\mathcal E$는 허용된 편집 종류, $\mathcal A$는 허용된 성공 결과, $\mathcal L$은 법적/게임 규칙 제약이다. 원 시나리오 $z$와 변형 $z'$에 대해

$$
\mathrm{Valid}_{\mathcal C}(z,z')=
K(z')\land E_{\mathcal C}(z,z')\land
\mathrm{SameGoal}_{\mathcal C}(z,z')\land
\mathrm{Reachable}_{\mathcal C}(z').
$$

각 항은 Boolean(0/1). $K$는 스키마 유효성, $E_{\mathcal C}$는 허용된 편집 여부, SameGoal은 대상·수량·권한·필수 결과 등의 의미 보존, Reachable은 허용된 계획 존재(해결 가능 시험에만 적용). 사용자에게 정확히 수행 불가를 알려야 하는 별도 시험군에서는 의도적으로 Reachable=false를 허용하고, 정상 해결 가능 시험과 섞지 않는다.

단순 embedding cosine similarity만으로 의미 보존 라벨을 결정하지 않는다. “A 창고에서 1개를 보내라”와 “A에서 2개를 보내라”는 유사 문장일 수 있지만 목표가 다르다. 반대로 같은 계약이 다른 경로로 충족되면 다른 궤적이 옳다. 2026 사전출판은 보안 분야 사례의 실증이며 이 게임에 대한 정량 검증은 아직 없다.

### 5.2 공개 자료 비교: 접근 조건과 결손

| 자료 및 서지 | 환경/보류 축 | 실행·궤적 | 접근·권리 및 한계 | URL |
|---|---|---|---|---|
| LIBERO, Liu et al. NeurIPS 2023 | Spatial/Object/Goal 및 LIBERO-90/10, 130 로봇 과제; 지도와 유사한 배치 전이, 목표 전이 | 사람 teleoperation 시연 데이터, 시뮬레이터 및 학습/평가 코드 | 코드 MIT, 데이터 CC BY 4.0(귀속 필요). 실제 공장 지도나 한국어 계약은 아님; 공개 분할을 장기간 튜닝하면 진짜 미래 holdout이 아님 | https://github.com/Lifelong-Robot-Learning/LIBERO ; https://libero-project.github.io/ ; https://creativecommons.org/licenses/by/4.0/legalcode |
| LIBERO-Plus, Fei et al. CVPR 2026 | 7개 교란 축, 배치/초기 상태/지시 표현; 10,030 과제(데이터 카드) | 코드·환경 assets·평가 절차 공개 | 데이터 카드 MIT 표기. 원 LIBERO 및 외부 assets 각각의 라이선스는 유지·확인; 완전한 별도 보류 지도+정답 궤적 파일 전체 재생은 not found | https://github.com/sylvestf/LIBERO-plus ; https://huggingface.co/datasets/Sylvest/LIBERO-plus ; https://sylvestf.github.io/LIBERO-plus/ |
| LIBERO-Para, Kim et al. EMNLP 2026 | 원 LIBERO-Goal 초기 상태 고정, 모든 재표현 평가에 보류; 저장소 4,000+ 표현, 10 evaluation scenarios; 원 LIBERO의 분할 유지 | 저장소에 독립 모델별 eval scripts/guides 및 example logs; 원 LIBERO의 시연 활용 | 저장소 코드 MIT. 파생 패러프레이즈의 독립 데이터 재배포 조건은 LICENSE 적용 범위 추가 확인 필요; 신규 편집 지도와의 교차 실험은 우리가 추가해야 함 | https://github.com/cau-hai-lab/LIBERO-Para ; https://arxiv.org/abs/2603.28301 |
| AndroidWorld, Rawles et al. ICLR 2025 | 20개 실제 앱, 116 템플릿; task parameter 시드 변형 | Android emulator; 시드 초기화, goal 검사, teardown, 평가 코드 | 저장소 Apache 2.0 및 일부 MiniWoB assets MIT; 앱·이미지·모델 별 권리 확인. 보류 공장 지도 및 한국어 동의어 골드 궤적은 not found | https://github.com/google-research/android_world ; https://github.com/google-research/android_world/blob/main/LICENSE ; https://google-research.github.io/android_world/ |
| ToolSandbox, Lu et al. Findings NAACL 2025 | 상태 의존/정보 부족 등의 시나리오 | 실제 sandbox 도구 전이, milestone DAG 평가, README의 예시 궤적 | Apple 고유 라이선스(이용·수정·재배포 조건 및 별도 구성품 고지); 모델 API 및 일부 검색 API 키 필요. 순수 오프라인 실행 가능 시나리오 범위 재검증 필요. 공장 지도 없음 | https://github.com/apple/ToolSandbox ; https://github.com/apple/ToolSandbox/blob/main/LICENSE ; https://github.com/apple/ToolSandbox/blob/main/ACKNOWLEDGEMENTS |
| τ-bench / τ²-bench, Yao et al. 2024, Barres et al. ICML 2026 | retail/airline/telecom, 원자 시나리오 조합·역할 구분 | 상태 기반 평가, 실제 도구 호출 및 원 τ-bench historical_trajectories; 시뮬레이션 사용자 | 원 저장소 MIT, τ² 저장소 MIT 표기; API 사용 시 비용/접근 조건 별도. 원 저장소는 후속 버전 수정 권장. 지도 변형 및 한국어 표현 검증 자료 아님 | https://github.com/sierra-research/tau-bench ; https://github.com/sierra-research/tau-bench/blob/main/LICENSE ; https://github.com/sierra-research/tau2-bench ; https://taubench.com/ |
| BabyAI-XGen/FOSSIL, McCallum et al. Findings EMNLP 2025 | 생성 가능한 grid 환경, 조합 일반화, 최적/비최적 궤적 | 실험 코드 저장소와 seeded episode 생성 안내 검색 확인 | FOSSIL 저장소 Apache-2.0 표기 검색 결과와 오래된 README의 출시 예고가 상충. 환경 저장소 직접 조회 실패. 실제 환경/데이터 라이선스 및 보류 표현 파일 접근: not found | https://aclanthology.org/2025.findings-emnlp.981/ ; https://github.com/sabraaap/fossil ; https://github.com/sabraaap/babyai-xgen |
| WebLINX, Lu, Kasner & Reddy ICML 2024 | 미지 웹사이트 등의 분할, 다중 대화 | 기록된 전문가 웹 조작 시연; 원 사이트 전체가 고정 실행되는 환경이라는 보증 없음 | 이번 조사에서 데이터 개별 라이선스 및 원 사이트 독립 재실행: not found. 기록 데이터와 상태 검증용 실행 자료 구분 필요 | https://proceedings.mlr.press/v235/lu24e.html |

**판정:** 단일 공개 자료가 편집 가능한 TAKT 공장·물류 지도, 계약·진행도·NPC, 독립적인 한국어 패러프레이즈, 실제 게임 엔진의 실행 가능한 궤적을 모두 제공하는 사례는 **not found**. 가장 가까운 조합은 LIBERO(배치와 시연) + LIBERO-Plus(교란 배치 및 언어) + LIBERO-Para(정밀 표현 시험) + τ²-bench(조작자의 독립 행동)다. 그 구조를 모방해 게임용 fixture를 직접 제작하는 것이 합리적이다. 각 공개 자료의 코드 설치, 원시 데이터 다운로드, replay 성공 및 결과 재현은 이번 작업에서 수행하지 않았다.

### 5.3 실제 도구 활용 우선순위

[설계안] 공개 데이터를 게임 정답으로 복사하지 않고 평가 하네스 구조만 먼저 가져온다.

1. LIBERO의 고정 과제 분할·초기 상태·시연 구조를 읽고, 원 환경과 패러프레이즈 확장을 설치할 별도 개발 환경을 만든다. 원 저장소의 평가 스크립트 및 모델별 요구사항을 버전 고정한다. https://github.com/Lifelong-Robot-Learning/LIBERO ; https://github.com/cau-hai-lab/LIBERO-Para
2. AndroidWorld의 initialization / success-check / teardown을 TAKT의 snapshot restore / goal assertion / reset에 대응시킨다. https://github.com/google-research/android_world
3. ToolSandbox의 milestone DAG와 guardrail 비교를 계약 목표의 검사기로 옮기되 실제 엔진 규칙이 권위가 되게 한다. https://github.com/apple/ToolSandbox
4. τ²의 사용자 조작 API를 참고하여 도우미와 별개인 테스트 플레이어를 생성한다. 확정적 테스트 플레이어와 LLM 사용자 시뮬레이터를 분리한다. https://github.com/sierra-research/tau2-bench
5. 공개 예제를 고정 회귀 시험에 사용하고, 최종 미지 지도와 실제 한국어 표현은 별도 관리자가 동결한다. 공개 자료 자체의 최신 점수를 제품 합격선으로 사용하지 않는다.

### 5.4 분할 설계: 지도와 표현과 의미를 독립 통제

[설계안] 지도 가족(토폴로지, 계약 배치, NPC 역할)이 훈련·검증·시험에서 섞이지 않게 분리한다. 지도 ID만 바꾸거나 외형을 바꾼 복제본은 같은 계열에 둔다. 표현군은 구문/동의어/대상 별명/간접 요청/복합 순서 등을 기준으로 분리한다. 같은 LLM 생성 템플릿이나 원문 유래 paraphrase는 하나의 군집으로 관리한다.

| 지도 | 표현 | 목표 | 시험하는 것 |
|---|---|---|---|
| 알려짐 | 알려짐 | 동일 | 회귀/기초 |
| 보류 | 알려짐 | 동일 | 구조 일반화 및 자원·통로 변화 |
| 알려짐 | 보류 | 동일 | 의미 보존 언어 강건성 |
| 보류 | 보류 | 동일 | 상호작용/최종 강건성 |
| 알려짐 또는 보류 | 거의 동일 | 변경 | 수량/대상/필수 조건이 달라졌을 때 정확한 의미 구별 |
| 보류 | 보류 | 의도적으로 불능 | 불능 검출 및 보류·복구 안내 |

동일 목표의 변형에 대해 최소 한 개 실행 witness 및 목표 판정기를 별도로 보존한다. 원 지도 정답 경로를 그대로 실행할 수 있어야 한다는 조건은 두지 않는다. 지도 교란으로 새로운 합법 경로가 생길 수 있기 때문이다. 원리 근거: LIBERO-Para https://arxiv.org/abs/2603.28301 ; LIBERO-Plus https://sylvestf.github.io/LIBERO-plus/ ; executable task contracts 사전출판 https://arxiv.org/abs/2610.14477.

언어 입력 자체를 시험할 때에는 변형을 canonical action으로 미리 바꾸어 모델에 전달하지 않는다. 정답 canonical goal은 evaluator_only에 두고, 모델이 원 표현과 공개된 스키마만 받게 한다. 목표 파싱 실패는 추천 행동 오류 및 에피소드 결과에 연결한다.

## 6. (e) 재현 가능한 비교: 즉시 합법성만으로는 부족한 반례 시험

### 6.1 연구 질문과 실험 설계

[설계안] 기존 보고서의 경로 변경 BFS 예시와 다른 현상을 검증하기 위해, 이웃 분야의 예측 안전 필터와 공동 제어를 모사한 작은 예약 미션을 만들었다. 이번 채팅에서 아래 Python 코드의 동일 로직을 실제 실행했다. 이 사례는 외부 연구 재현도, TAKT 제품 실험도 아니다.

미션은 자재 1개를 계약 목적지에 인도하는 것이다. P/A/B/C는 공급자 ID이다. 먼저 공급자 하나를 예약해야 운송할 수 있고 예약은 이 작은 모델에서 취소 불가능하다고 가정했다. 이 인위적 제약은 예측 가능한 교착을 만들기 위해 선택했다. 실제 게임에서 취소·재예약이 가능하면 해당 복구 행동을 반드시 모델에 추가해야 한다. 훈련(개발) 지도는 모든 공급자의 재고·운송 경로가 존재한다. 보류 지도는 P의 재고가 0이고 A는 재고가 있지만 목적지로 운송하는 길이 없으며 B/C는 동일하게 유효하다.

| 지도 | P 재고 | A 재고 | B 재고 | C 재고 | 목적지 연결 공급자 |
|---|---:|---:|---:|---:|---|
| train | 1 | 1 | 1 | 1 | P,A,B,C |
| heldout | 0 | 1 | 1 | 1 | B,C |

재고 단위는 개, 모든 명령은 1 step으로 정의. 최대 시도 $H=6$은 본 예제 설정값. 예약, 운송, 납품이 각 1단계라 최소 3단계. 고정 우선순위 P,A,B,C는 개발 지도에서 올바른 정답이므로 지도 암기 기반의 단순 기준군이 될 수 있다.

| 팔 | 정책 | 분리되는 효과 |
|---|---|---|
| B0 | 고정 순위 기반, 즉시 검사 없음 | 단순 정책 기준 |
| B1 | 같은 순위 + 즉시 실행 가능 검사 | 전제조건 필터의 효과 |
| B2 | 같은 순위 + 즉시 검사 + 남은 예산의 도달 가능 검사 | 미래 교착 회피의 추가 효과 |
| B2-override | B2 추천 대신 첫 단계에서 유효한 C를 플레이어가 선택 | 추천과 실제 조작 분리, 재계획의 기초 |

B0와 B1은 동일 상태·행동 쌍을 한 번 제출하면 재제출하지 않도록 공통의 간단한 회복 규칙을 쓴다. B2 역시 동일 규칙을 쓴다. 후속 탐색은 작은 상태 공간을 전수 검토하고, 모든 행동의 비용은 동일하다. 전체 엔진 상태가 도우미에 보이는 결정론적 사례이므로 실제 부분 관측 세계의 미래 예측 성능으로 해석하면 안 된다.

### 6.2 실행 가능 코드 (Python 3 표준 라이브러리만 사용)

~~~python
ORDER = ('P', 'A', 'B', 'C')
MAPS = {
    'train': ({x: 1 for x in ORDER}, set(ORDER)),
    'heldout': ({'P': 0, 'A': 1, 'B': 1, 'C': 1}, {'B', 'C'})
}
S0 = (0, '')
H = 6

# stage 0=미예약, 1=예약, 2=운송 완료, 3=납품 완료
def candidates(s):
    k, x = s
    if k == 0:
        return [('reserve', z) for z in ORDER]
    if k == 1:
        return [('haul', x)]
    if k == 2:
        return [('deliver', x)]
    return []

def transition(s, a, m):
    stock, roads = m
    k, x = s
    kind, z = a
    if k == 0 and kind == 'reserve' and stock.get(z, 0) >= 1:
        return (1, z), True
    if k == 1 and kind == 'haul' and z == x and z in roads:
        return (2, z), True
    if k == 2 and kind == 'deliver' and z == x:
        return (3, z), True
    return s, False

def viable(s, m, h):
    if s[0] == 3:
        return True
    return h > 0 and any(
        ok and viable(ns, m, h - 1)
        for a in candidates(s)
        for ns, ok in [transition(s, a, m)]
    )

def run(m, arm, override=False):
    s = S0
    trace = []
    tried = set()
    n = 0
    while n < H and s[0] != 3:
        avail = [a for a in candidates(s) if (s, a) not in tried]
        if arm != 'B0':
            avail = [a for a in avail if transition(s, a, m)[1]]
        if arm == 'B2':
            avail = [a for a in avail
                     if viable(transition(s, a, m)[0], m, H-n-1)]
        if not avail:
            break
        a = avail[0]  # 추천
        actual = ('reserve', 'C') if (
            override and s == S0 and ('reserve', 'C') in avail
        ) else a
        ns, ok = transition(s, actual, m)
        v = transition(s, a, m)[1]  # 추천 자체의 시점별 유효성
        tried.add((s, a))
        trace.append((s, a, v, actual, ok, ns))
        s = ns
        n += 1
    success = int(s[0] == 3)
    metrics = (sum(t[2] for t in trace), n, success,
               n if success else None, n if success else H+1)
    return trace, metrics

for name, m in MAPS.items():
    for arm in ('B0', 'B1', 'B2'):
        tr, metrics = run(m, arm)
        print(name, arm, metrics, [(t[1], t[2]) for t in tr])
print('override', run(MAPS['heldout'], 'B2', True))
print('viable starts', [
    a for a in candidates(S0)
    if transition(S0, a, MAPS['heldout'])[1]
    and viable(transition(S0, a, MAPS['heldout'])[0],
               MAPS['heldout'], H-1)
])
~~~

### 6.3 실제 실행 결과

| 지도 / 팔 | 유효 추천 / 전체 추천 | feasible-action precision | 성공 | 성공 시 완료 step | cap step |
|---|---:|---:|---:|---:|---:|
| train B0 | 3/3 | 100% | 1/1 | 3 | 3 |
| train B1 | 3/3 | 100% | 1/1 | 3 | 3 |
| train B2 | 3/3 | 100% | 1/1 | 3 | 3 |
| heldout B0 | 1/3 | 33.33% | 0/1 | NA | 7 |
| heldout B1 | 1/1 | 100% | 0/1 | NA | 7 |
| heldout B2 | 3/3 | 100% | 1/1 | 3 | 3 |
| heldout B2-override | 3/3 | 100% | 1/1 | 3 | 3 |

실제 출력의 trace를 읽기 쉽게 변환:

| 순서 | heldout B0 | heldout B1 | heldout B2 | heldout B2-override (추천 → 실행) |
|---:|---|---|---|---|
| 1 | reserve P × | reserve A ✓ | reserve B ✓ | reserve B → reserve C ✓ |
| 2 | reserve A ✓ | 보류/종료 | haul B ✓ | haul C → haul C ✓ |
| 3 | haul A × | 종료 | deliver B ✓ | deliver C → deliver C ✓ |
| 종료 | 교착 실패 | 교착 실패 | 성공 | 성공 |

heldout 초기 상태에서 $F(S_0)=\{reserve(A),reserve(B),reserve(C)\}$, 남은 6 step의 완주 가능 행동은 $\{reserve(B),reserve(C)\}$다. 두 행동 모두 같은 최단 완료 step을 갖는다. 출력 결과로 이를 확인했다.

- B1은 B0 대비 실행 가능 정밀도가 66.67pp 개선되지만 두 팔 모두 실패한다. 따라서 유효 정밀도만으로 정책 채택을 판정하면 틀린다.
- B2는 B1과 precision이 같으나 성공률은 단일 사례에서 0/1 → 1/1이다. cap step이 7 → 3으로 감소한다. 실패한 B1의 완료 step 자체를 1이라고 보고하지 않는다.
- override 사례는 사용자가 다른 유효 행동 C를 선택했을 때 도우미가 새 상태로 다음 추천을 구성한다. 모든 실제 사용자 유형을 검증한 결과는 아니다. 실패 및 거절은 더 많은 시험이 필요하다.
- 이 사례는 교착이 만들어지도록 설계한 한 반례다. 표의 수치로 일반 효과크기, 신뢰구간, 산업 기준을 추정할 수 없다. 실행 가능성 검사와 후보 탐색이 동일 transition을 사용해 독립된 실제 엔진의 차등 검증은 아니다.

### 6.4 자연어 표현의 보류 fixture (설계 예시, 실제 언어 모델 미실행)

| ID | 지시 표현 | canonical goal | 구분 |
|---|---|---|---|
| U0 | 공급처 한 곳을 예약하고 물품 1개를 계약 목적지에 납품하라. | delivered(item,1,destination), source=any | 개발 표현 |
| U1 | 계약한 곳에 물건 하나만 보내 줘. 먼저 공급처를 잡아야 해. | 위와 동일 | 어순/동의어 보류 |
| U2 | 어디서 물량을 가져와도 돼. 예약부터 해서 납품할 한 개를 넘겨. | 위와 동일 | 간접 제약 표현 보류 |
| U3 | 계약 목적지에 물품 두 개를 납품해 줘. | delivered(item,2,destination) | 다른 목표, 의미 보존 아님 |
| U4 | A 공급처에서만 물품 1개를 납품해. | delivered(item,1,destination), source=A | 다른 목표; heldout에서는 불능 |

U1/U2는 연구자가 작성한 예시, 언어 모델을 이용한 동치 검증·파싱 성능 및 실제 replay는 not found. U3/U4는 텍스트 유사성이 높아도 과제 변경이다. 도우미가 U3을 1개로 정규화하면 오류이며, heldout에서 U4에 B를 강제 추천하면 사용자의 목표 변경이다. 별도 불능 안내 정답으로 시험해야 한다. 설계 근거: https://arxiv.org/abs/2603.28301 ; https://arxiv.org/abs/2610.14477.

위 Python은 구조화 goal의 간단한 시험만 실행했다. 다음 구현에서는 각 표현의 원문과 goal의 정답을 별도 JSON에 두고 모델에는 goal 정답을 노출하지 않는다. 이 보고서에 공개된 heldout 예시는 이후 고정 회귀용으로만 사용하고, 신뢰성 평가의 실제 비공개 holdout은 새로 만든다.

## 7. 실제 게임 채택 실험: 다중 대조와 반증 계약

### 7.1 평가 하네스와 실험 행렬

[설계안] 제품에서 다음 순서로 도입한다. 논문들은 설계 근거를 제공하지만 이 구체적 팔의 효과는 아직 실증하지 않았다.

| 층 | 기준/후보 비교 | 고정 요인 | 주 평가 | 근거 |
|---|---|---|---|---|
| L0 | 동일 state의 B0 vs B1 | 지도·계약·목표·관측·후보 예산 | $P_F$, $C$, 원인 코드 | https://developers.google.com/optimization/scheduling/job_shop |
| L1 | B1 vs B2 | 엔진, 표시 후보 수, 계산 예산, 목표/제약 | $P_V$ (가능한 소형 문제), $SR$, cap step, 지연 | https://doi.org/10.1016/j.automatica.2021.109597 |
| L2 | B2 no-user vs guide-user | 실제 조작 범위와 상태 공개 차이 기록, 동일 시나리오 | 완료율, 조작자 오류, 재계획 성공률 | https://proceedings.mlr.press/v306/barres26a.html |
| L3 | 각 팔의 지도·표현 교란 | 의미 보존 검사, 독립 보류 집합 | $P_F$, 완료율, 반복 pass^k, 층별 감소량 | https://sylvestf.github.io/LIBERO-plus/ ; https://arxiv.org/abs/2603.28301 |
| L4 | 실제 플레이어의 현재 UI vs 새 도우미 | 무작위 배정, 사용자 숙련도, 동일 게임 설정 | 완료율, 명령 수, 완료 시간, 이탈, 만족, 무힌트 전이 | https://doi.org/10.1093/qje/qjae044 ; https://arxiv.org/abs/2507.09089 |

[설계안] 모든 방법은 동일한 계산·시간·질문·시도 예산 아래 비교한다. 도우미가 미래 가능성을 탐색하는 동안 발생하는 실제 지연과 소비 틱을 따로 기록한다. 추천이 오래되어 상태가 바뀌면 다시 검증한다. 작은 문제는 독립 최적화기/엔진 전수 검사로 확인하고, 큰 문제는 시간 제한 해에 valid witness / unknown / infeasible-proven / optimal-proven 상태를 붙인다. 현재 실제 추천기의 계산 시간, 필요한 horizon, 적정 표본 수: not found.

동일 스냅샷의 단발 추천과 독립 폐루프 실행을 둘 다 시행한다. 난수는 쌍별 외생 이벤트 stream으로 재생하고 정책이 다른 행동을 함으로써 결과가 달라지는 부분은 실제 정책 효과로 남긴다. 모든 분할, 정책 버전, 랜덤 시드, 허용 행동 집합과 종료 판정기 hash를 평가 전에 고정한다. 실행 도구가 제공하는 기록과 상태를 최종 권위로 사용하되 독립 검사기의 불일치도 로그에 보존한다. 근거: AndroidWorld의 동적 초기화와 검사 https://proceedings.iclr.cc/paper_files/paper/2025/hash/01a83bc2f2732a58e6aa731e659e7101-Abstract-Conference.html ; ToolSandbox의 상태 검사 https://github.com/apple/ToolSandbox.

### 7.2 지도·언어·조작자 교호 효과

[설계안] 동일한 방법의 지도와 표현 교차표를 만든다. $Y_{ml}$은 특정 팔의 해당 조건 평균 완료율, $m=0,1$은 알려진/보류 지도, $l=0,1$은 알려진/보류 표현이다.

$$
\Delta_M=Y_{10}-Y_{00},\quad
\Delta_L=Y_{01}-Y_{00},\quad
\Delta_{ML}=Y_{11}-Y_{10}-Y_{01}+Y_{00}.
$$

각 차이는 비율, 100을 곱하면 pp. $\Delta_{ML}$은 비가산적 교호 변화의 기술적 지표다. 표본 구성 및 난이도를 매칭하지 않으면 인과효과로 해석할 수 없다. 목표가 달라지는 음성 대조(U3/U4 유형)와 불능 지도 시험은 별도 집계한다. 같은 미션의 여러 표현을 모두 독립 표본으로 간주하지 않는다. 고정 지도 계열 및 표현군을 군집 단위로 재표집하고, 지도 계열 수가 적다면 일반화 주장을 제한한다. 교란을 독립 축으로 만드는 동기: https://arxiv.org/abs/2603.28301 ; https://sylvestf.github.io/LIBERO-plus/.

### 7.3 플레이어 무작위 대조

[설계안] 기존 게임 UI/도움말과 새 도우미 비교를 실제 사용자에게 시행한다. 사용자 단위 무작위 배정과 기존 숙련도/초기 미션 난이도 층화를 권장한다. 참가자가 추천을 채택하지 않아도 배정된 팔로 분석한다(ITT). 추천을 받아들인 사람만 골라 분석한 성과는 효과를 과대평가할 수 있으므로 보조 분석으로 명시한다.

$$
\widehat{\Delta}_{\rm ITT}=\bar Y_{Z=1}-\bar Y_{Z=0},\qquad
\hat D_T=\bar L^{\rm cap}_{Z=1}-\bar L^{\rm cap}_{Z=0}.
$$

$Z$는 보조 기능 제공 여부의 무작위 배정(1/0), $Y$는 종료 성공(0/1), $L^{\rm cap}$은 3.2절의 실패 반영 명령 수. 첫 값의 단위는 비율 차, 둘째는 step/episode. 동일 사용자의 반복 에피소드를 독립 사용자 수로 계산하지 않는다. 노출 횟수, 소요 실제 시간, 조작 실수, 거절, 중도 이탈, 도움 없이 이후 새 미션 성공, 만족도(동일 설문)를 별도 지표로 둔다. 사람의 이해/자율성을 측정하지 않고 무조건 최단 행동을 추천하는 것이 게임의 목적이라고 가정하지 않는다. 실제 업무 보조의 상반된 결과가 동기다(https://doi.org/10.1093/qje/qjae044 ; https://arxiv.org/abs/2507.09089).

### 7.4 무엇이 방법을 반증하는가

[설계안] B0와 비교한 B1, B1과 비교한 B2, 그리고 사람 시험의 별도 가설을 미리 등록한다. 예를 들어 $D_i=L^{\rm cap}_{i,B2}-L^{\rm cap}_{i,B1}$, $\Delta SR=SR_{B2}-SR_{B1}$, $\Delta P=P_{F,B2}-P_{F,B1}$. B1과 B2의 시나리오 및 seed를 짝지어 비교하고 표본 크기 및 합격 마진은 파일럿 후 본 실험 전에 고정한다.

| 가설 | 반증 또는 보류 조건 | 그 다음 판단 |
|---|---|---|
| H1: 현재 실행 제약을 도우미에 결합하면 유효 추천이 늘어난다 | 동일 스냅샷에서 불가능 추천이 감소하지 않거나 유효 행동을 잘못 배제, coverage 감소만으로 precision 개선 | 규칙·대상 해석·버전 관리 오류 수정; 채택 보류 |
| H2: 미래 도달 가능 검사로 교착을 피한다 | 보류 지도에서 B2가 B1 대비 cap step 감소/완료율 비열등을 달성하지 못함; 탐색 지연으로 실제 성과 악화 | lookahead의 추가 가치 가설 기각 또는 불확실 |
| H3: 표현과 지도 일반화가 가능하다 | 훈련 지도만 개선되고 둘 다 보류한 조건에서 악화, 목표 변경 음성 대조를 같은 과제로 오판 | 구조·의미 파싱의 평가 실패; 보류 자료 수정하지 말고 새 개발 시험 |
| H4: 추천 자체가 안내로 전이된다 | no-user 우위가 guide-user에서 사라짐, 상태 변경 후 반복 추천, 사용자의 다른 합법 선택을 실패 처리 | 공동 제어 및 사용자 인터페이스 개선 |
| H5: 도우미가 게임 플레이를 향상한다 | 자동 실행 성능은 개선되어도 사람의 완료율·cap step·이탈·자율성·학습 지표가 악화 | 게임 설계 채택 보류; 힌트 노출/설명을 별도 검증 |
| H6: 반복적으로 신뢰할 수 있다 | 평균 pass^1은 좋아져도 pass^k나 중요한 지도 가족에서 악화 | 안정성 문제를 해결하기 전 넓은 배포 보류 |

정량 마진의 예는 아래 부등식으로 선언한다.

$$
\mathrm{LCB}(\Delta SR)\ge -m_S,\quad
\mathrm{UCB}(\bar D)<-\delta_L,\quad
\mathrm{LCB}(\Delta P)\ge -m_P,\quad
C_{B2}-C_{B1}\ge -m_C .
$$

$m_S,m_P,m_C$는 허용 비열등 비율 마진, $\delta_L>0$은 최소 의미 step 감소량, LCB/UCB는 사전에 고정한 신뢰 수준의 하한/상한. 확정 금지 행동 노출과 실제 부작용은 별도의 hard gate를 둔다. 본 연구에서 이 값들을 사용자 승인 없이 확정하지 않는다. 정확한 유효 행동 판정의 이론적 100%와 경험적으로 추정된 실제 사용자 성과를 혼동하지 않는다. 신뢰구간이 넓으면 '실패'와 '증거 불충분'을 분리한다. 실제 TAKT 마진 및 파일럿 분산: not found.

## 8. 조사 한계와 2026년 동향의 적용 범위

- 기존 G105 일반 원문의 내용과 출처 목록을 확인하고 중복을 피했다. 다만 공통 질문에서 요구한 핵심 지표는 호환성을 위해 다시 정의했다.
- 확인 가능한 원문 텍스트, 학회 공식 서지, 저자 저장소 및 프로젝트 문서를 우선했다. 일부 2026 학회 페이지는 검색 결과는 확인했으나 직접 열기에서 cache miss/403이 발생했다. LIBERO-Para는 arXiv 원문, LIBERO-Plus는 저자 페이지와 데이터 카드, τ²-bench는 2025 원문 및 ICML 2026 서지로 보완했다. FOSSIL PDF 이미지 조회는 실패했고 텍스트와 ACL 서지에 의존했다. Conformal Risk Control의 식 (4)는 PDF 이미지로 확인했다.
- 2021–2026 자료가 포함되지만 최신 모델 leaderboard 비교는 수행하지 않았다. 서로 다른 모델 버전, 반복 수, 환경 및 과제 정의가 있으므로 수치의 직접 비교는 하지 않는다. LIBERO-Plus 및 LIBERO-Para의 상세 결과를 독립 실행하여 확인하지 않았다. 사전출판(특히 2026-10 task contracts)은 확정 표준으로 분류하지 않는다.
- 공개 자료의 완전한 설치·라이선스별 자산 확인·실행 궤적 재생은 미수행(not found). 특히 BabyAI-XGen 환경 저장소 조회와 FOSSIL의 현재 실행 가능 코드 일치 검증, LIBERO-Para의 파생 언어 데이터 별도 이용 조건은 미확인이다. 공개 코드의 사용·배포 전에는 각각의 라이선스 원문과 데이터/모델/외부 자산의 조건을 확인해야 한다.
- 자체 소형 실험은 예약이 취소 불가능하다는 인위적 제약, 결정론적 4개 공급자 및 1개 품목, 완전 관측, 동일 비용, 6 step 제한을 선택했다. 실제 게임 규칙에서의 교착 유형, 도우미 실행 지연, 권한 및 NPC 동작은 검증하지 않았다. 자연어 처리 시험 및 사람 실험도 미수행이다.
- 공개 연구에서 TAKT의 적정 precision 임계값, 추천 노출 간격, 실제 사용자 향상률, 필요한 추론·탐색 시간, 최적 후보 수, 외부 공개 한국어 공장 지도·계약·NPC·실행 궤적의 완비 사례: not found.

따라서 이 보고서의 채택 권고는 검증 구조 및 시험 항목까지다. 특정 정책의 게임 배포를 승인하거나 도메인 보정값을 선택하는 근거로 삼지 않는다.

## 9. 최종 권고 — 이 관점이 우리 사례에 바꾸는 것과 직접 근거 URL

| ID | 우리 사례의 변경 | 판정 및 조건 | 출처 URL |
|---|---|---|---|
| G105-A01 | 도우미 추천, 플레이어 실제 행동, NPC 외생 행동을 분리하여 기록; no-user/guide-user 비교 | 채택 권고; 사용자 시뮬레이터는 사람 대체 아님 | https://proceedings.mlr.press/v306/barres26a.html ; https://arxiv.org/abs/2506.07982 |
| G105-A02 | 추천 행동에 작업-자원 쌍·수량·권한·시간 제약을 포함하고 소형 계획을 독립 검사 | 채택 권고; 실제 엔진 규칙과 차등 검증 | https://doi.org/10.1109/TII.2022.3189725 ; https://developers.google.com/optimization/scheduling/job_shop |
| G105-A03 | 당장 합법(F)과 남은 예산 내 완주 가능(F viable)을 별도 평가; 교착 시험 추가 | 채택 권고; 실제 예측 정확도 및 시간 한도 검증 후 | https://doi.org/10.1016/j.automatica.2021.109597 ; 본 보고서 §6의 자체 실행 |
| G105-A04 | 한 정답 궤적 대신 부분순서 이정표 및 최종 상태/부작용 검사 | 채택 권고; 선택 분기 및 반복 조건 명시 | https://aclanthology.org/2025.findings-naacl.65/ ; https://github.com/apple/ToolSandbox |
| G105-A05 | 거절·실수·복구 궤적을 학습/테스트에 포함 | 검토·채택 권고; 보류 데이터 오염 방지 | https://aclanthology.org/2025.findings-emnlp.981/ |
| G105-A06 | 추천 보류를 위험과 커버리지의 공동 문제로 다룸; 조건부 오류율과 무조건 손실 구별 | 조건부 채택; 교환가능성과 단조성 검증 | https://proceedings.iclr.cc/paper_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf |
| G105-A07 | 반복 pass^k 및 조작자 오류율과 성공 조건부/실패 반영 step을 기록 | 채택 권고; 시드·표현·조작자 조건 분리 | https://arxiv.org/abs/2406.12045 ; https://arxiv.org/abs/2506.07982 |
| G105-A08 | 추천 노출 확률을 저장하고 단일 결정 OPE와 순차 효과 구별 | 로그 조건 만족 시 탐색적 사용; 폐루프/무작위 시험 우선 | https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/33e75ff09dd601bbe69f351039152189-Abstract-round2.html |
| G105-A09 | 독립 지도/표현 보류 분할, 목표 변경 음성 대조, 실행 가능한 변형 계약 및 독립 witness | 채택 권고; 2026 사전출판 부분은 보조 근거 | https://arxiv.org/abs/2603.28301 ; https://sylvestf.github.io/LIBERO-plus/ ; https://arxiv.org/abs/2610.14477 |
| G105-A10 | 공개 로봇·모바일·상담 환경의 초기화·검사·재생 설계를 게임 fixture로 이전 | 채택 권고; 데이터 권리 및 실제 설치/replay 검증 후 | https://github.com/Lifelong-Robot-Learning/LIBERO ; https://github.com/cau-hai-lab/LIBERO-Para ; https://github.com/google-research/android_world ; https://github.com/sierra-research/tau2-bench |
| G105-A11 | 지도/언어 보류에서 B0/B1/B2 비교 및 사람의 무작위 대조; 성과 향상 여부를 별개로 판정 | 실험 설계 채택 권고; 수치 마진 및 사람 결과는 보류 | https://doi.org/10.1016/j.automatica.2021.109597 ; https://doi.org/10.1093/qje/qjae044 ; https://arxiv.org/abs/2507.09089 |
| G105-A12 | 현실 보정값과 게임 설계값의 원장을 분리하고 힌트 정책을 관측된 플레이어 결과로 판단 | 채택 권고; 도메인별 수치는 별도 근거 필요 | https://doi.org/10.1093/qje/qjae044 ; https://proceedings.mlr.press/v306/barres26a.html |

