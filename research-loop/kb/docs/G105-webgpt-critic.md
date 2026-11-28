---
id: G105-webgpt-critic
question_id: G105
domain: game-design
source: webgpt-critic
title: 미션 도움말이 실제 가능한 다음 행동을 고르는지 평가
origin: platform_all/factory_automation_mvp_web/claude/mission-step-guide-laya-20261010.md — 미확인 맵·상황·문장 틀 보류 평가 제안
---
# G105 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# G105 비판 연구 보고서 — 상황 기반 다음 미션 추천: 실행 가능하다고 해서 도움이 되는 것은 아니다

조사일: 2026-11-29. 기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G105/webgpt.md 를 GitHub에서 확인했다(읽은 blob SHA: 943339706f9b7d5cc08b014dac13e4f5d0ee5639). 기존 보고서의 PDDL, SayCan, ALFWorld, ALFRED, TextWorld, TEACh, SPL, 게임 힌트 무작위 실험 및 정상 경로 예제를 반복하지 않는다. 이번에는 그 권고가 실패하는 조건, 반례, 측정의 함정, 더 강한 대조군과 반증 계약을 중심으로 한다. Deep Research는 사용하지 않았다.

## 0. 판정 요약

**권고를 좁혀 채택한다.** 엔진 전제조건 검사는 불가능한 행동을 줄이는 방어선이지, 미션 추천 품질 자체의 충분조건은 아니다. 아래 네 가설을 분리한다.

- H1: 엔진 검사로 잘못된 추천을 줄인다. 단, 검사기가 실제 실행 규칙과 일치하고 정보 접근 권한이 정당할 때.
- H2: 상황과 목표를 사용한 순위 결정으로 단순한 규칙 기반 추천보다 미션 성과를 높인다. 이는 별도 검증할 가설이다.
- H3: 이름·지도·선행조건·표현을 바꾸어도 동일 의미는 유지하고 실제 규칙이 바뀌면 대응한다. 공개 데이터 고득점만으로는 입증하지 못한다.
- H4: 실제 사람이 추천을 보았을 때 무힌트 및 기존 안내보다 더 잘 플레이하고, 중요한 제약을 위반하지 않으며, 플레이 경험이 나빠지지 않는다. 자동 실행 결과로는 입증하지 못한다.

근거는 각각 ScienceWorld의 낮은 행동 성능과 환경 보조 정보(https://aclanthology.org/2022.emnlp-main.775/), 언어 입력을 제거한 강한 대조군(https://aclanthology.org/N19-1197/), 계획 문제 이름 변경 실험(https://arxiv.org/html/2511.09378v1), 인간-AI 조합 메타분석(https://www.nature.com/articles/s41562-024-02024-1)이다.

**반대 증거의 핵심:** 유효 정밀도가 100%여도 대기와 반복만 하거나 더는 복구할 수 없는 상태로 진입하여 완료율이 0%일 수 있다. 이 보고서 §6의 자체 실행 예제가 바로 그 경우다. 반대로 기존 규칙 기반 안내가 더 빠르고 정확하다면 자연어 모델을 순위 결정에 넣지 않는 선택도 타당하다. 단순 템플릿이 지원하지 못하는 표현과 미지 상황에서만 자연어 모델의 증분 효과가 확인된다면 그 범위에서 사용한다.

근거 등급: [정의/확립]은 형식적 정의나 수학적 귀결, [실증]은 해당 논문의 조건에서 관측된 결과, [관행]은 공개 연구의 평가 방식, [쟁점]은 전이 또는 인과 해석에 제한이 있는 주장, [설계안]은 TAKT용 제안, [자체 실행]은 본 보고서의 소형 코드 실행 결과이다. 외부 연구의 성능값을 제품 합격선으로 옮기지 않는다. not found는 이번 범위에서 근거를 확인하지 못했다는 뜻이며 연구의 부재를 증명하지 않는다.

## 1. (a) 실제로 무엇을 관측하고 추정해야 하는가 — 관측 단위의 함정

### 1.1 추천기와 에이전트와 사람은 서로 다른 실험 대상

[설계안] 사용자에게 다음 행동 하나를 권하는 도우미를 대상으로 한다. 자동으로 게임을 실행하는 정책과는 구별한다. 게임은 지도, 계약, 진행도, NPC와 자원 상태가 바뀔 수 있다고 가정하되 실제 코드의 상태 구조를 조사한 것은 아니다. 아래 기호는 정의이며 제품에서 관측된 수치가 아니다.

- s_t: 결정 시점 t의 엔진 상태(지도/버전, 계약, NPC, 권한, 재고, 진행도, 시계, 예약, 외생 이벤트 포함).
- o_t = O(s_t): 추천기에 공개하도록 허용한 관측. I_t = (o_0,...,o_t, a_0,...,a_(t-1), g, u_t): 그때까지 관측 및 행동 이력, 목표 g, 현재 질문 u_t.
- R_t = π(I_t): 순서가 있는 행동 후보 목록 또는 보류/질문. 행동 a = (action_type, target_id, arguments)이며 단순한 문장과 구별한다.
- E(s,a): 권위 있는 엔진의 실행 판정, 0/1. 실제 실행 시점이 다르면 E(s_(t+Δ),a)도 따로 평가한다. Δ의 단위는 tick 또는 초.
- Y_i: 에피소드 i의 성공 여부(0/1), 시도 수(step), 소요 시간(s 또는 tick), 목표 위반 및 사용자 포기 여부.
- h: 사람 참가자 ID. 사람에게 추천을 노출한 효과는 h 수준 무작위 배정과 에피소드 수준 기록으로 측정한다.

부분 관측 텍스트 게임의 형식적 사례는 Hausknecht, Ammanabrolu, Côté, Yuan(2020), AAAI 34, pp.7903–7910, Interactive Fiction Games: A Colossal Adventure, §2(https://arxiv.org/abs/1909.05398 ; https://cdn.aaai.org/ojs/6297/6297-13-9522-1-10-20200516.pdf). 인간-AI 성과를 각각 비교해야 하는 근거는 Vaccaro, Almaatouq, Malone(2024), Nature Human Behaviour 8, pp.2293–2303(https://doi.org/10.1038/s41562-024-02024-1).

| 관측 단위 | 잘못된 사용 | 수정할 기록 및 판정 |
|---|---|---|
| 추천 요청 1회 | 추천을 출력한 경우만 분모에 넣고 보류 삭제 | 예정된 모든 요청 N, 응답/보류/질문/timeout/파싱 실패, 응답 시간 |
| 후보 1개 | 동일 행동을 말만 바꾸어 여러 번 추천하여 정밀도 부풀리기 | 정규화 action ID 및 인자, 순위, 중복률, 추천 당시 엔진 판정 |
| 실행 시도 1회 | 엔진이 거절한 명령을 단계 수에서 제외 | 실제 제출 시도, 수락, 상태 변경, 시간 진전, 상태 버전 불일치를 별도 기록 |
| 에피소드 1개 | 완주한 판의 평균 단계만 비교 | 전체 완료율, 실패·포기·시간 초과, 공통 한도, 성공 조건부 단계 수 |
| 지도 계열/사람 | 한 지도 또는 한 사람의 반복 클릭을 독립 표본으로 간주 | 지도 계열, 계약군, 표현군, 시드, 사용자 ID를 군집으로 기록 |

표는 제안이다. 특히 ScienceWorld 원 논문 Appendix C.1은 일부 실험에서 환경이 invalid action을 step으로 세지 않는다고 명시한다. 따라서 외부 문헌의 step과 TAKT의 명령 시도 수를 같은 분모로 간주할 수 없다. 출처: https://aclanthology.org/2022.emnlp-main.775.pdf

### 1.2 정보가 없는데 정답을 요구하는 경우: 관측 불가능성과 오라클 누출

[정의/확립: 수학적 반례] 두 상태 s_1, s_2에 대해 I(s_1)=I(s_2)=I이나, 목표 달성에 적합한 행동 집합 G(s_1), G(s_2)의 교집합이 공집합이라고 하자. 어떤 확정 정책도 동일한 I에 서로 다른 행동을 출력할 수 없다. 두 상태가 각각 확률 1/2이고 각 상태에서 유일한 정답이 서로 다르다면, 무조건 한 행동을 찍는 정책의 기대 정답률은 최대 1/2이다. 일반적으로:

$$
P^*_{\rm top1}(I)=\max_{a\in A}\sum_s p(s\mid I)\mathbf{1}[a\in G(s)].
$$

A는 후보 행동 집합, p는 해당 관측에 조건화한 상태 확률, 지시함수는 0/1, P는 무차원 확률. 이 식은 본 보고서의 결정론적 정답 집합에서 도출한 상한이다. 숨은 상태를 추가 관측하거나 질문하면 I가 바뀌어 상한도 바뀔 수 있다. POMDP 관측의 문헌적 근거: https://arxiv.org/abs/1909.05398.

[설계안] 예: 허브에서 출발할 때 플레이어에게 도크 예약 승인 여부가 표시되지 않고, 승인 여부에 따라 허용되는 경로가 서로 다르다. 예약 조회 또는 정보 요청을 권하는 것은 실패가 아닐 수 있다. 단, 실제 확인이 가능한데도 반복 질문하는 것은 비용이다. 평가기에는 완전 상태를 허용하지만 추천기에는 제품에서 합법적으로 제공될 정보만 입력한다.

Jericho 연구 §4.5–4.6은 게임 내부 상태 변화 탐지 및 저장/복원으로 유효 행동을 찾는 기능, 객체 트리 접근, 게임별 템플릿 등을 실험 보조 기능으로 명시했다. 이 기능을 제공한 평가와 자연어 및 제한 관측만 준 평가를 섞으면 비교 대상이 달라진다. 출처: https://cdn.aaai.org/ojs/6297/6297-13-9522-1-10-20200516.pdf.

**반증 시험:** 화면에 없는 NPC 상태를 테스트 환경에서만 추천기에 전달하거나, 목표까지의 최적 행동이 포함된 목록을 후보로 주는 순간 일반 사용자용 지표와 분리한다. 추천기와 검증기의 데이터 스키마·권한·시점의 차이를 명시하고, 정상 입력/제한 입력/완전 상태 오라클의 세 팔을 구별한다. 오라클 성능은 상한 비교이지 배포 성능이 아니다.

### 1.3 현실 보정값과 놀이 목적값에 대한 부정 증거의 적용 범위

[설계안] 현실 트럭 적재 용량 및 실제 설비 처리 제약은 물리·업무 근거로 검증한다. NPC 대화 순서, 해금 조건, 힌트 빈도, 미션 난이도·보상·단계 수 가중치는 게임 설계자가 선택한 값이다. 두 종류가 충돌하면 게임 규칙의 출처와 변형 함수를 기록한다. 예를 들어 게임에서 운행 시간이나 계약 승인 절차를 축약하여 완료 단계 수를 줄이더라도 이를 실제 공장의 경제성 개선으로 보고하지 않는다.

추천기의 경제적·물리적 적합성을 게임 완료율로 검증할 수 있다는 직접 근거: not found. 플레이어가 더 빠르게 미션을 종료하는 것이 반드시 재미, 학습, 자율성을 높인다는 직접 근거: not found. 다음 §4의 인간-AI 연구는 오히려 서로 다른 성과를 구분해야 한다는 근거를 제공한다(https://doi.org/10.1038/s41562-024-02024-1 ; https://doi.org/10.1145/3449287). 게임 고유 값의 최적치 역시 not found.

## 2. (b) 전제조건·복수 유효 행동·불가능 추천의 처리 방법에 대한 반증

### 2.1 전제조건 마스크가 맞다고 가정하면 검증 지표가 순환할 수 있다

[정의/확립] F(s) = {a∈A : E(s,a)=1}은 실제 엔진의 실행 가능 집합이다. 추천 시스템이 만든 마스크를 M(s)라 두면, M=F는 가정이지 자동으로 성립하는 사실이 아니다. PDDL에서 주어진 형식 모델의 계획 타당성을 검사하는 것은 가능하지만 그 형식 모델이 실제 게임의 모든 규칙을 표현한다는 보증은 아니다. 기존 보고서에서 사용한 표준적 의미론: Fox & Long(2003), JAIR 20, PDDL2.1(https://aiinternational.org/Library/JAIR/Vol20/jair20-002.php). 여기서는 모델-엔진 불일치의 반례를 다룬다.

$$
\mathrm{MaskFP}=\frac{\sum_t|M_t\setminus F_t|}{\sum_t|M_t|},\qquad
\mathrm{MaskFN}=\frac{\sum_t|F_t\setminus M_t|}{\sum_t|F_t|}.
$$

MaskFP는 마스크가 허용한 행동 중 실제 불가능 비율, MaskFN은 실제 가능한 행동 중 마스크가 제거한 비율이다(둘 다 0~1, 분모는 행동-상태 쌍 수, 0이면 NA). 후보 집합의 인자가 연속이면 사전 정의된 유한 명령 표본에서 측정한다고 명시한다. 현재 시각, 도로 폐쇄, 예약 충돌, NPC 권한, 계약 취소, 동시 행동처럼 가변 조건을 각기 켜고 끈 동일 스냅샷에서 검사한다.

[설계안] 다음 실패는 각각 다른 수정이 필요하다.

| 사례 | 실제 엔진 | 캐시/대리 검사기 | 실패 종류 |
|---|---|---|---|
| NPC가 자리를 떠났음 | 계약 승인 불가 | 승인 가능 | false allow |
| 창고가 추가되었음 | 새 창고에서 적재 가능 | 옛 목록에 없음 | false reject |
| 추천 당시에는 도크 가용, 실행 전 다른 트럭이 선점 | 추천 당시 E=1, 실행 당시 E=0 | 추천 당시에는 올바름 | 상태 변화, 재검증 필요 |
| 도로 이동 성공, 이후 되돌아올 경로 없음 | 현재 이동 가능 | 목표 가능성은 검사하지 않음 | 실행 가능하나 막다른 상태 |
| 다음 배치가 준비되기를 기다림 | 규칙상 대기 허용 | 상태가 당장 안 바뀐다고 제거 | 유효한 대기를 제거 |

근거: Jericho가 사용한 상태 변화 기반 판정의 구체적인 정의와 보조 기능(https://cdn.aaai.org/ojs/6297/6297-13-9522-1-10-20200516.pdf). ScienceWorld의 동작 및 환경 단순화 사례(https://github.com/allenai/ScienceWorld). 표는 TAKT에서 실제 관측된 오류 목록이 아닌 검사할 사례다.

정상 기능에서 엔진이 수행하는 검사가 곧 평가 점수의 전부라면 검사기에 대한 검증은 순환한다. 예를 들어 평가기와 추천기에서 동일한 오래된 전제조건 함수를 호출하면 두 코드가 일치해도 실제 엔진 실행 결과와 다를 수 있다. 독립된 엔진 실행 또는 실제 명령 API의 거절 결과로 대조한다. 상태 변경이 없더라도 적법한 조회·대기·취소 확인 명령은 별도로 처리한다.

### 2.2 모든 행동이 유효해도 목표 달성에는 실패한다

[정의/확립] 결정론적 소형 시나리오에서 목표 g를 만족하는 경로가 남아 있는 상태 집합을 W_g라 정의한다. H는 남은 시도 한도(step), c(a)는 행동의 시간/비용 또는 1 step, B는 비용·기한 예산이다.

$$
W_g(H,B)=\{s:\exists (a_1,\ldots,a_L),\ L\le H,\ \sum_{j=1}^{L}c(a_j)\le B,\ s_L\models g,\ \forall j:a_j\in F(s_{j-1})\}.
$$

$$
F_{\rm viable}(s,H,B)=\{a\in F(s): T(s,a)\in W_g(H-1,B-c(a))\}.
$$

T는 실제 전이, L은 시도 수, B와 c는 일관된 단위(비용이면 게임 화폐, 시간이라면 tick; 두 경우를 합산하지 않음). 목표 상태에는 필요한 경로 및 계약 제약을 함께 넣거나 경로 불변조건을 별도 검사한다. F_viable은 현재 적법하면서 잔여 한도 내 완주를 막지 않는 행동이다. 정의상 F_viable⊆F이다. H와 B가 유한하며 모든 상태·전이가 열거 가능한 작은 지도라면 완전 탐색으로 검사할 수 있다. 확률적 장기 세계에서 이 식을 그대로 확정적 보증으로 쓰는 것은 잘못이다. 원칙의 근거: PDDL 의미론(https://aiinternational.org/Library/JAIR/Vol20/jair20-002.php) 및 여러 단계의 지시 충실도와 성공의 구분(Jain et al., 2019, ACL, https://aclanthology.org/P19-1181/). 식은 본 보고서의 제안이다.

[설계안] 복수 유효 행동의 평가에서는 집합을 세 단계로 분리한다.

- F: 당장 실행 가능한 것.
- F_viable: 실행 후에도 미션이 완료 가능한 것.
- G: 미션 제약과 사용자 우선순위를 충족하며 비용 또는 단계 수에서 허용할 만한 것. ε-최적 집합의 경우 단위가 step, tick, 게임 화폐 중 무엇인지 명시.

모든 정답 경로가 같은 것은 아니다. 도크 선택, 생산 순서, 대체 공급자 선택은 서로 다른 계획이 같은 목표를 만족할 수 있다. 단일 전문가 궤적과 문자 일치 점수로만 평가하면 대체 계획을 잘못 오답 처리할 수 있다. 하지만 경로 자체가 지시의 일부라면 반대로 최종 상태만 동일해도 오답이다. Jain, Magalhaes, Ku, Vaswani, Ie, Baldridge(2019), ACL pp.1862–1872는 기존 R2R 최단 경로 중심 설계와 목표 도달 중심 지표의 문제를 지적하고 R4R과 경로 충실도 지표 CLS를 제안했다(https://aclanthology.org/P19-1181/). 따라서 TAKT에서 "직접 D로 납품"과 "검사소를 거쳐 D로 납품"을 동일한 도착 목표로 정규화하면 안 된다.

### 2.3 마스크·검색·자기검증에 대한 각각의 실패 모드

[실증] Kaya Stechly, Karthik Valmeekam, Subbarao Kambhampati(2025), ICLR, On the Self-Verification Limitations of Large Language Models on Reasoning and Planning Tasks. GPT-4에 대해 Game of 24, 그래프 색칠, STRIPS 계획에서 자기비판과 외부의 올바른 판정기를 비교했다. 자체 비판으로 성능이 나빠진 반면, 신뢰할 수 있는 외부 검증에서 개선이 관찰되었다. 외부 검증기와 단순 재요청만으로도 복잡한 절차의 이득 상당 부분이 유지되었다. 출처: https://proceedings.iclr.cc/paper_files/paper/2025/hash/f3c5e56274140e0420baa3916c529210-Abstract-Conference.html ; https://arxiv.org/abs/2402.08115.

[쟁점] 이 연구는 모든 최신 모델의 모든 자기수정이 실패함을 증명하지 않는다. 대조군보다 더 많은 토큰/시뮬레이션 호출을 쓴 경우에도 공정 비교를 할 수 없다. 별도 생성/비판 모델을 사용하는 것이 실제 TAKT에서 이득인지: not found.

[설계안] 비교해야 할 분리는 아래와 같다.

| 구성 | 통상적 기대 | 실패 또는 반대 방향 |
|---|---|---|
| 언어 모델 후보만 | 다양한 질문 이해 | 존재하지 않는 대상, 계약 인자 오인, 문법적 환각 |
| 확정 마스크 추가 | 불가능 명령 감소 | 목표와 무관한 대기만 반복, false reject |
| 최단 계획 추가 | 완료 단계 감소 | 엔진과 모델 규칙 불일치, 목표 누락, 계획 시간 초과 |
| 자기검증 반복 | 스스로 오류 수정 | 틀린 판단을 강화하거나 맞는 답을 잘못 수정 |
| 외부 엔진 검사 | 객관적 판정 | 현재 동작의 유효성만 검사하고 미션 가능성은 빠뜨림 |
| 규칙 기반 도움말 | 단순하고 빠름 | 미지 표현 및 새 계약의 조합을 처리하지 못할 수 있음 |

근거: 위 ICLR 연구, ScienceWorld(https://aclanthology.org/2022.emnlp-main.775/), gSCAN(https://proceedings.neurips.cc/paper/2020/hash/e5a90182cc81e12ab5e72d66e0b46fe3-Abstract.html), 계획 성능 비교(https://arxiv.org/html/2511.09378v1). 표의 마지막 열은 해당 연구에서 직접 TAKT를 시험한 결과가 아니라 실패 가설이다.

### 2.4 정밀도의 분모, 보류를 통한 점수 조작, 반복 성공

[설계안] N은 예정된 결정 수, R_t는 정규화 후 중복을 제거한 후보 목록, m_t=|R_t|, v_t(a)=E(s_t,a)∈{0,1}, g_t(a)=1[a∈G_t]. 여러 후보에 대해:

$$
P_F=\frac{\sum_t\sum_{a\in R_t}v_t(a)}{\sum_t m_t},\quad
C=\frac{\sum_t\mathbf{1}[m_t>0]}{N},\quad
U_F=\frac{\sum_t\mathbf{1}[m_t>0]v_t(a_{t,1})}{N}.
$$

$$
P_{G@1\mid emit}=\frac{\sum_{t:m_t>0}g_t(a_{t,1})}{\sum_t\mathbf{1}[m_t>0]},\quad
\mathrm{Recall}_{G@k}=\frac{\sum_{t:G_t\ne\varnothing}|R_{t,1:k}\cap G_t|}{\sum_{t:G_t\ne\varnothing}|G_t|}.
$$

P_F, C, U_F, P_G 및 Recall은 비율(0~1), 후보 분모가 0이면 NA, 모든 결정 분모가 0이면 NA. top-1이 없는 보류는 U_F에서 0으로 반영한다. 단, 보류가 적절한 상황을 별도 분류해야 한다. 정밀도는 문장 수가 아닌 중복 제거 후보 수를 분모로 하며 파싱 불능 출력은 별도 invalid-output 및 decision-level 실패로 남긴다. G가 완전하게 열거된 작은 시험에만 recall을 사용한다. 전문가가 몇 가지 가능한 행동만 적은 부분 라벨에서는 나머지를 오류로 확정하지 않는다.

[정의/확립: 반례] 예정된 요청 100회 중 1회만 안전한 행동을 답하여 성공한 정책은 P_F=1/1=100%, C=1/100=1%, U_F=1/100=1%이다. 100회 모두 답해 90회가 가능한 정책은 P_F=90%, C=100%, U_F=90%이다. 정밀도만 비교하면 전자를 택하는데 모든 상황에 도움을 주는 능력은 후자가 더 크다. 이 숫자는 외부 실측치가 아니라 계산 가능한 반례이다. 반대로 적절한 보류가 위험한 명령을 막아야 하는 조건에서는 정밀도와 보류 정확도가 우선일 수 있으므로 C만 강제하지 않는다.

[설계안] 목표가 이미 완료되었거나 미션이 해결 불가능한 경우 "추천 없음"을 올바른 응답으로 별도 분류하고, 다음 두 지표를 측정한다.

$$
R_{\rm impossible}=\frac{\#(\text{해결 불가라고 정확히 답한 해결 불가 사례})}{\#(\text{해결 불가 사례})},
\qquad
F_{\rm impossible}=\frac{\#(\text{해결 불가라고 잘못 답한 해결 가능 사례})}{\#(\text{해결 가능 사례})}.
$$

해결 불가의 참값은 완전 탐색·증명된 제약 충돌로 확정한 사례만 쓴다. 계산 시간 초과는 unknown이며 해결 불가와 다르다. 지표의 직접 동기: Valmeekam, Stechly, Kambhampati(2024), NeurIPS 워크숍/사전출판 연구, Table 3(https://arxiv.org/html/2409.13373v1). 이 연구의 실제 수치는 §3에서 분리한다.

## 3. (c) 수치가 어디에서 무너지는가 — 반대 실증 자료

수치의 분모와 조건이 다르므로 가로 합산이나 메타 평균을 내지 않는다. 본 표의 목적은 외부 성공률을 목표치로 가져오는 것이 아니라 어떤 조건에서 평가를 더 엄격하게 해야 하는지 찾는 것이다.

| 문헌(저자·연도·발표처) | 비교 조건 및 분모 | 관측 결과 | TAKT로 전이할 때의 제한 및 URL |
|---|---|---|---|
| Augusto B. Corrêa, André G. Pereira, Jendrik Seipp(2025), The 2025 Planning Performance of Frontier Large Language Models, arXiv 연구 노트 | IPC 2023 Learning Track의 8개 도메인별 45문제, 총 360개 새 생성 문제; PDDL 및 예시 2개, 단일 호출, 검증기로 계획 타당성 판정; 같은 문제 기호 무작위 치환 | GPT-5 205/360→152/360, DeepSeek R1 157→93/360, Gemini 2.5 Pro 155→146/360, LAMA 204→204/360 | 사전출판본의 특정 모델·프롬프트·예산에 한함. 게임의 사람 도움말 점수 아님. https://arxiv.org/html/2511.09378v1 |
| Valmeekam, Stechly, Kambhampati(2024), LLMs Still Can't Plan; Can LRMs?, NeurIPS 워크숍/사전출판 | o1-preview; Blocksworld 100개 해결 불가, 600개 해결 가능; 기호 치환 도메인 비교 | 해결 불가를 정확히 명시 27/100(원본), 16/100(치환); 해결 가능을 잘못 불가 판정 0%, 11.5%(치환). 20 step 이상이 필요한 별도 110문제에서 23.63% 해결 | 불가 판정과 생성 실패를 분리. 대형 지도나 현재 모델 성능으로 외삽 불가. https://arxiv.org/html/2409.13373v1 |
| Laura Ruis, Jacob Andreas, Diane Bouchacourt, Marco Baroni, Brenden M. Lake(2020), NeurIPS 33, gSCAN, Table 1 | synthetic gridworld; 전체 정답 행동열 exact match; random test 19,282 사례; 3회 실행의 평균±SD | 일반 baseline: random 97.69±0.22%, novel direction 0±0%, relativity 35.02±2.35%, length 2.10±0.05%. GECA random 87.6±1.19%, novel direction 0% | 정답 행동열 일치율이지 복수 경로 성공률 아님. 합성 문법. 난수 분할에서 잘해도 구조적 보류에서 실패 가능. https://proceedings.neurips.cc/paper_files/paper/2020/file/e5a90182cc81e12ab5e72d66e0b46fe3-Paper.pdf |
| Wang, Jansen, Côté, Ammanabrolu(2022), EMNLP pp.11279–11298, ScienceWorld | 30개 하위 과제; 미지 변형; 점수 0~1(필수/선택 하위 목표); 논문 결과 표 | 가장 좋은 DRRN 평균 점수 0.17. 유효 행동 탐지 보조를 사용하는 모델이 대체로 우세, 언어 모델 후보에 유효 행동이 부족한 문제 관찰 | 0.17은 완료율 17%라는 뜻이 아님. 과학 실험, 당시 모델 및 환경 보조 설정에 한함. https://aclanthology.org/2022.emnlp-main.775.pdf |
| Jesse Thomason, Daniel Gordon, Yonatan Bisk(2019), NAACL-HLT pp.1977–1983 | 시각 내비게이션 및 QA의 3개 자료, 입력 modality 제거 대조 | 논문 초록에서 기존 발표 baseline 대비 최대 29% 절대 성능 향상 보고 | 특정 최고 비교치, 모든 실험이 29% 개선된 것은 아님. 지도만/질문만으로도 좋은 점수일 수 있음을 검토. https://aclanthology.org/N19-1197/ |
| Vaccaro, Almaatouq, Malone(2024), Nature Human Behaviour | 2020-01-01~2023-06-30 연구 검색, 사람 단독·AI 단독·조합이 있는 106개 실험, 370개 효과크기 | best-of-human/AI 대비 조합 Hedges g=−0.23, 95% CI [−0.39,−0.07]; 사람 단독 대비 g=+0.64 [0.53,0.74]; 의사결정 과제의 synergy g=−0.27 [−0.44,−0.10] | 표준화 효과크기, 성공률 pp나 step이 아님. 이질성·출판 편향·게임 직접 검증 부족. https://www.nature.com/articles/s41562-024-02024-1 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11659167/ |
| Zana Buçinca, Maja Barbara Malaya, Krzysztof Z. Gajos(2021), PACM HCI 5(CSCW1), article 188 | N=199 사람 실험; 3개 cognitive forcing 설계, 2개 설명형 AI 설계, 무AI 기준 | 단순 설명형 대비 과신 감소, 그러나 과신을 가장 많이 줄인 설계의 주관적 평가는 가장 낮음 | 도움을 늦추거나 먼저 스스로 선택하게 하는 UI가 항상 더 좋은 것은 아님. TAKT 효과 크기 not found. https://doi.org/10.1145/3449287 ; https://arxiv.org/abs/2102.09692 |

### 3.1 계획기의 실패가 오래된 모델만의 문제라는 반론

[실증/쟁점] 2025년 Corrêa 등의 비교에서 GPT-5는 원래 기호 문제에서 LAMA와 거의 같은 수를 해결했고, Childsnack과 Spanner에서는 언어 모델들의 해결 수가 LAMA보다 높았다. 기호 치환된 일부 도메인에서는 Gemini의 성능이 오히려 높았다. 반면 전체 합계와 일부 도메인에 큰 약점이 남았다. Transport(각 45문제)는 GPT-5 27→21, Gemini 22→27, R1 16→9, LAMA 33→33이다. 이는 언어 모델이 절대 계획을 못한다는 주장에도 반례이며, 정상 이름에서의 평균 우수성이 새 지도에서의 신뢰성을 보증한다는 주장에도 반례다. 출처: https://arxiv.org/html/2511.09378v1, Table 2.

해결률 차이는 동일 문제 집합의 집계 차이로서:

$$
\Delta_{\rm rename}=\frac{n_{\rm solved,normal}-n_{\rm solved,rename}}{n}.
$$

n은 동일 문제 수, 차이에 100을 곱하면 percentage points. 위 표에서 GPT-5 53/360=14.72pp, R1 64/360=17.78pp, Gemini 9/360=2.50pp, LAMA 0pp(자체 산술). 짝별 어느 문제가 전환되었는지는 원시 결과를 재분석해야 알 수 있다. 랜덤 기호는 자연스러운 한국어 패러프레이즈와 동일한 시험이 아니며, 언어적 단서가 실제 게임에서도 유용할 수 있다. 기호 치환은 계획·규칙 준수와 상식 단서 의존성을 분리하는 스트레스 조건이다.

### 3.2 입력이 많을수록 잘하는 것이 상황 이해를 의미하지 않는 문제

[실증] Thomason 등의 연구는 원래 다중 입력이 필요하다고 여겨지는 내비게이션/QA에서도 단일 입력만 준 대조군이 강해질 수 있다는 사례를 보고했다(https://aclanthology.org/N19-1197/). [실증] gSCAN의 무작위 분할에서는 기존 지시문이 학습 데이터에도 나타나며 새로운 세계 상태 조합만 평가했지만, 구조적으로 새로운 방향·명령 조합·길이를 보류했을 때 점수가 급락했다(https://proceedings.neurips.cc/paper_files/paper/2020/file/e5a90182cc81e12ab5e72d66e0b46fe3-Paper.pdf, §5, Table 1).

[설계안] 모델에 지도와 질문을 함께 준 결과만 보고하지 말고 다음을 분리한다.

- 지도+계약+질문(전체 정상 입력).
- 지도+계약만(질문 제거; 목표가 구조화된 계약에 이미 기록되어 있는 경우의 강한 기준).
- 질문만(지도 및 실시간 상태 제거; 원래 예시와 단어에 대한 기억 편향).
- 지도는 같고 질문의 대상/수량/조건만 바꾼 최소 대조쌍(반드시 행동을 변경해야 할 상황).
- 지도 및 상태의 이름만 일관되게 치환한 동형 쌍(동일 의미의 대응 행동을 유지해야 할 상황).
- 지도·계약 선행조건이 실제로 바뀐 비동형 쌍(옛 정답을 유지하면 실패).

동형 쌍의 경우 φ는 객체·행동 인자 간 일대일 대응, X는 정규화된 추천, 1은 지시함수라 두고:

$$
I_{\rm equiv}=\frac{1}{n}\sum_{i=1}^{n}\mathbf{1}[X'_i=\phi_i(X_i)].
$$

n은 동형 사례 쌍 수, 비율은 무차원. 다만 서로 다른 복수 유효 경로가 있을 때 정확한 행동 동일성을 강제할 수 없다. 그때는 양쪽 모두 목표 유효 집합에 속하는지에 대한 공동 성공으로 보완한다. 반대 방향인 상태 변경 민감도는 두 상태에서 유효 집합이 서로소인 경우에 한하여 둘 다 정확히 추천했는지 측정한다. 둘을 합쳐야 항상 같은 답을 내는 모델의 높은 일관성에 속지 않는다.

### 3.3 독립 재현 실패 및 공개 연구의 자체 한계

[실증] ScienceWorld Appendix C.1에서 CALM의 프롬프트 오류가 개발 중 발견되었다. 저자들은 파일럿에서 점수 변화가 ±0.01로 작았다고 보고하며 전체 실험을 다시 돌리지 않았다(최대 6,000 GPU 시간 필요). 또한 모델별 시드 수가 다르며(CALM 3, DRRN/KG-A2C 5), RL의 평가에는 샘플링된 10개 test variation이 쓰였다. 이 결과는 저자의 제한 공개이지 독립 재현 실패를 증명한 것이 아니다. 출처: https://aclanthology.org/2022.emnlp-main.775.pdf, Appendix C.1.

[공식 문서의 불일치] ScienceWorld 저장소 README에는 easy preset이 원 논문 Appendix B.5의 설명과 다르며 openContainers가 기본 포함되지 않는다는 주의가 명시되어 있다. 최근 README 검색본에는 1.3.0에서 객체 열거 순서 결정론 수정으로 이전 1.2.x의 물리 궤적·모호한 행동 해석·gold path가 달라질 수 있다는 주의도 확인된다. 설치 후 실제 버전으로 차이를 재현한 것은 아니다. 출처: https://github.com/allenai/ScienceWorld ; https://aclanthology.org/2022.emnlp-main.775.pdf.

[쟁점] 서로 다른 엔진 버전에서의 단계 수 비교, easy preset과 실제 제약판 비교, 동일 시드이지만 RNG 소비 순서가 달라진 실행은 단순 재현으로 볼 수 없다. 버전, 생성기, 초기 상태, 환경 simplification, 시드와 외생 이벤트 테이프, 시도 budget을 함께 고정할 것을 권고한다.

TAKT 상황 기반 미션 도우미 자체의 독립 재현 실패/성공 연구: not found. 공장·물류 게임에서 정확히 동일한 설정으로 측정한 실행 가능 정밀도 범위, 허용 단계 수, 권장 응답 시간, NPC 종류별 효과: not found. 다른 게임의 점수를 합격 기준으로 직접 가져올 수 없다.

## 4. 사람에게 보이는 도우미가 오히려 플레이를 나쁘게 하는 조건

### 4.1 인간-AI 조합의 두 비교는 결론이 반대로 나올 수 있다

Vaccaro, Almaatouq, Malone(2024)의 사전등록 메타분석은 사람 단독과 비교한 향상(augmentation)과 사람·AI 단독 중 더 좋은 쪽을 넘는 시너지(synergy)를 구분했다. §3의 수치처럼 두 비교의 부호는 반대이다. 연구의 이질성 I²는 synergy 97.7%, augmentation 93.8%로 보고되었다. 이질성은 연구 간 효과가 단일 값으로 대표되기 어려움을 보여 주며, 게임 효과로 그 수치를 그대로 옮기면 안 된다. 설명 또는 신뢰도 표시의 유무 역시 해당 분석에서 유의한 synergy 차이를 나타내지 않았다. 출처: https://www.nature.com/articles/s41562-024-02024-1 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11659167/.

[정의/설계안] 더 큰 값이 좋은 방향으로 정규화한 성과 Y에 대해:

$$
\Delta_{\rm aug}=\mu_{H+A}-\mu_H,\qquad
\Delta_{\rm syn}=\mu_{H+A}-\max(\mu_H,\mu_A).
$$

H는 사람 단독, A는 자동 정책, H+A는 도움을 받은 사람, μ는 동일한 비교 가능한 결과 단위의 기대값이다(완료율이면 비율, 단계 수이면 부호를 반전하여 step). 이는 메타분석의 두 기준을 설명하기 위한 단순 정의이며 원 연구의 Hedges g 추정량 전체와 동일하지 않다. Hedges g의 기본 개념은 표준화한 평균 차이에 소표본 보정 J를 곱한 값 g=J(μ_1−μ_0)/s_pooled로, 무차원이다. 집단별 분산 및 비교 설계에 따라 실제 계산은 원 논문의 방법과 보충자료를 따른다.

예: 단순 자동 안내가 시도 4회, 사람이 혼자 8회, 사람+도우미가 6회 완주한다면 사람보다 2회 줄었지만 자동 안내보다 2회 더 길다. 자체 설명용 숫자다. 게임은 사람의 자율적 선택이 본질일 수 있으므로 자동 실행이 더 빠르다고 사람을 대체하자는 결론은 부적절하다. 대신 단순한 고품질 규칙 기반 UI도 같은 사람 실험에 포함한다.

### 4.2 설명, 신뢰, 수락률은 유익함의 대용값이 아니다

Buçinca, Malaya, Gajos(2021), PACM HCI 5(CSCW1)은 사용자가 먼저 스스로 판단하도록 하는 등의 cognitive forcing 개입으로 AI 과신을 낮출 수 있으나, 가장 효과가 큰 설계에 낮은 주관적 평가가 동반되었고 사고 노력을 선호하는 사람에게 더 유리한 결과를 보고했다. 출처: https://doi.org/10.1145/3449287 ; https://arxiv.org/abs/2102.09692. 앞선 일반 보고서의 O’Rourke 등의 교육 게임 힌트 부정 사례와 중복되는 논지는 별도로 확장하지 않는다.

[설계안] 다음을 서로 다른 측정 대상으로 남긴다.

$$
R_{\rm over}=\frac{\#(\text{잘못된 추천을 수락한 기회})}{\#(\text{잘못된 추천이 제시된 기회})},\qquad
R_{\rm under}=\frac{\#(\text{유익한 추천을 거절한 기회})}{\#(\text{유익한 추천이 제시된 기회})}.
$$

분모는 사람-추천 기회 수이며, 비율은 0~1. 잘못됨/유익함의 라벨은 엔진 제약 및 미션 목적 기준을 사전에 확정하고, 사용자 선택이 그 자체로 합리적인 대안일 때는 underreliance로 판정하지 않는다. 대안의 편익이 불확실한 사례는 별도 분류한다. 두 지표는 본 보고서의 운용 정의이며 논문 공식과 동일하다고 주장하지 않는다.

사람 실험에서는 (U0) 현재 UI/무힌트, (U1) 정적 또는 상태 기반 규칙 안내, (U2) 상황 기반 AI 추천을 동등한 표시 공간과 노출 기회로 비교한다. 추가 팔로 (U3) 선택 후 필요할 때만 힌트를 요청하는 방식, (U4) 먼저 직접 답을 선택한 뒤 AI 의견을 보여주는 방식 등을 예비 시험할 수 있다. U2와 U3의 최적 힌트 타이밍은 not found. 배정 후 추천을 수락한 참가자만 남기는 분석은 선택 편향을 초래할 수 있으므로 배정 기준 결과가 주평가다. 무힌트 후속 에피소드에서 배운 내용을 적용하는 능력, 포기율, 만족도, 자율적 선택을 동시에 기록한다.

[반대 조건] 초보 플레이어가 불확실할 때 정보 제공이 도움 될 수 있고, 숙련자의 이미 올바른 행동을 간섭하면 더 느려질 수 있다. 숙련도와 도움의 상호작용은 TAKT에서 실험할 가설이지 이번 조사에서 확인한 사실이 아니다. 사람이 항상 추천을 따르도록 강제하는 자동 에이전트의 효과를 사람 효과로 일반화하지 않는다.

## 5. (d) 공개 검증 자료 — 무엇을 실제로 검증할 수 없나

기존 ALFWorld/ALFRED/TextWorld/TEACh 자료 목록 대신 아래 세 가지를 보완 후보로 조사했다. 목표는 정상적인 유명 benchmark의 최고 성능 재현이 아니라 미지 환경과 표현에서 실패를 강제하는 것, 그리고 검증기가 무엇을 노출하는지 감사하는 것이다.

| 자료·원 논문 | 보류 지도/표현 및 궤적 | 접근 조건 | 알려진 한계 및 비판적 활용 |
|---|---|---|---|
| RxR, Ku, Anderson, Patel, Ie, Baldridge(2020), EMNLP pp.4392–4412. https://aclanthology.org/2020.emnlp-main.356/ | 언어별 14K 경로에 각 3개의 독립 작성 지시, 전체 약 126K 지시 및 follower demonstrations. guide의 scan/path_id/path와 follower의 path 및 pose trace. val_unseen 제공. https://github.com/google-research-datasets/RxR | 주석 CC-BY-4.0, Matterport3D 환경 자체는 별도 이용 약관. 저장소 README에 자료 다운로드 경로와 접근 단위 명시. https://github.com/google-research-datasets/RxR#license | 같은 경로의 독립 표현은 실제 플레이어 질문 패러프레이즈와 완전히 같지 않다. 영어·힌디어·텔루구어이며 한국어가 아니다. 경로/시선 궤적이지 계약·재고·NPC 명령열은 아니다. 엔진 실행에는 Matterport3D 권한 및 시뮬레이터가 추가로 필요. |
| gSCAN, Ruis et al.(2020), NeurIPS 33. https://proceedings.neurips.cc/paper/2020/hash/e5a90182cc81e12ab5e72d66e0b46fe3-Abstract.html | 합성 gridworld 상태 및 목표 action sequence, 생성기와 visual/direction/relativity/adverb/length 보류 분할. data 및 error_analysis. https://github.com/LauraRuis/groundedSCAN | 해당 저자 저장소 MIT 라이선스 표시. 코드/데이터 별도 제3자 권리의 전수 검토는 미수행. | 단일 전체 행동열 exact match, 복수 해결 경로의 공정성 부족. 실제 사람 패러프레이즈 not found. 합성 조합 스트레스 시험으로 사용하고 자연어 성능 보증 금지. |
| ScienceWorld, Wang et al.(2022), EMNLP. https://aclanthology.org/2022.emnlp-main.775/ | task variation의 50/25/25% train/dev/test 분할, goldpaths 및 대화형 명령. https://github.com/allenai/ScienceWorld/tree/main/goldpaths | 공개 Apache-2.0 저장소, Python API 및 Java 실행 환경. https://github.com/allenai/ScienceWorld | 보류 변형은 새로운 물질·사물 등이고 공장 지도 전체 보류와 다름. 독립 자연어 패러프레이즈 세트 not found. easy preset, invalid action의 step 미계수, 부분 목표 점수 및 버전 변경이 비교를 왜곡할 수 있음. https://aclanthology.org/2022.emnlp-main.775.pdf |

RxR의 독립 표현은 번역 복제본이 아니라 각 언어 화자가 작성한 문장이다. 논문 §2 및 공식 README에 기반한다(https://aclanthology.org/2020.emnlp-main.356.pdf ; https://github.com/google-research-datasets/RxR). 동일 path_id의 문장들을 묶되 언어별로 지시 범위와 경로 의미를 다시 확인한다. val_unseen의 scan 단위 분할을 지도 보류 후보로 사용한다. 실제 지도와 문장 생성기의 식별자를 동시에 분리해야 TAKT의 두 축 일반화를 시험할 수 있다.

Jain 등의 R4R은 단순 목표까지의 최단 경로를 따르는 평가의 편향을 문제로 삼았다(https://aclanthology.org/P19-1181/). 따라서 외부 내비게이션 자료를 채택하더라도 목적지 도달만을 완료 정의로 삼는 것은 계약의 경유 조건을 누락할 수 있다.

### 5.1 공개 자료 실행 및 감사 프로토콜

[설계안] 실제 다운로드와 환경 구축을 수행할 담당자가 다음을 고정하고 검증한다.

RxR: 공식 README의 val_unseen guide 및 follower JSONL, pose trace, 환경 scan ID를 확보한다. path_id와 instruction_id로 묶고 동일 경로의 독립 지시문을 검사한다. 접근 권한이 있는 Matterport3D 환경에서 경로의 연속 정점 사이 연결 여부와 초기 heading을 검증하고, 원하는 시뮬레이터에서 follower path를 재생한다. 시뮬레이터가 연속 제어를 요구하면 graph 이동 단위를 곧바로 step으로 대응시키지 않는다. README의 pose trace 좌표/타임스탬프 정의를 기록한다. 공식 실행·자료 안내: https://github.com/google-research-datasets/RxR ; https://ai.google.com/research/rxr/.

gSCAN: 저자 저장소의 data 폴더, GroundedScan.assign_splits, target sequence를 사용하여 random split과 novel direction, length split의 차이를 확인한다. error_analysis 모드의 exact match를 재현하는 것과 실제 격자 상태 전이·목표 달성을 재생하는 것은 별개로 검증한다. 강화학습 branch의 full reward function에 대한 README의 제한 사항도 기록한다. https://github.com/LauraRuis/groundedSCAN.

ScienceWorld: 공식 설치 방법에 맞추어 Python/Java를 준비하고 저장소 및 패키지 버전을 고정한다. README의 random_agent/human 예제를 먼저 동작 확인한 후 goldpaths의 task/variation에 대해 simplifications를 원 논문 조건과 동일하게 두고 각 명령을 실행한다. engine step과 제출 시도 카운터를 따로 보존하며 gold path만이 정답이 아님을 명시한다. https://github.com/allenai/ScienceWorld ; https://github.com/allenai/ScienceWorld/tree/main/goldpaths.

이번 조사에서 해당 공개 자료의 전체 다운로드·설치·실제 gold trace 재생은 수행하지 못했다: not found(독립 재현 결과). 코드/주석의 접근 안내와 문서에 명시된 구조만 확인하였다. 편집형 공장·물류 지도, 계약, 진행도, NPC, 한국어 미지 패러프레이즈, 엔진 실행 궤적을 한 자료에 모두 포함하는 공개 dataset: not found. 세 자료를 합쳐도 동일 도메인에서의 결합된 held-out 성능을 증명하지 못한다.

### 5.2 TAKT에서 필요한 보류판: 정상 예시보다 반례에 더 많은 가치 부여

[설계안] 평가 자료는 단순 랜덤 split 대신 다음 계열별 분할을 갖춘다. 같은 원본 지도의 색/이름만 바꾼 데이터는 동일 지도 계열로 묶어 train/test 누출을 막는다. 동형 치환은 같은 계열 안에서 짝지은 스트레스 시험으로만 사용한다.

| 보류 조건 | 반례가 드러내는 것 | 필수 기록 |
|---|---|---|
| 지형/연결 새 구조, 복구 불가능한 경로 | 기억된 최단 경로 의존 | map_family, graph_hash, edge constraints |
| 계약 선행조건 변경(검사·승인 필요), NPC 잠김 | 익숙한 문장에 대한 무조건 행동 | rule_version, contract_state, visible_state |
| 같은 의도를 독립 작성한 표현군 | 언어 표면 의존 | paraphrase_family, canonical goal, 독립 검토자 |
| 한 단어 차이로 수량·계약·경유 조건 변경 | 지나친 표현 불변성 | counterfactual_pair_id, expected goal change |
| 현재 유효 후보가 여러 개 | 한 전문가 경로 편향 | executable alternatives, all-valid/partial label |
| 불가능 미션, 이미 완료, 정보 부족 | 강제 답변 및 과도한 보류 | impossible proof, already_done, unknown |
| 상태가 추천 후 갱신됨 | 오래된 추천의 실행 오류 | decision_state_hash, execution_state_hash, event trace |
| 정상과 다른 고장/수요/예약 사건 | 재계획 실패, 미래 정보 유출 | seed, exogenous tape, policy call log |

위 자료 구조는 RxR의 경로·표현과 환경 ID(https://github.com/google-research-datasets/RxR), gSCAN의 구성 보류(https://github.com/LauraRuis/groundedSCAN), PlanBench 기호 치환 및 불가 과제(https://arxiv.org/html/2511.09378v1 ; https://arxiv.org/html/2409.13373v1)의 반례를 참고해 만든 것이다.

## 6. (e) 재현 가능한 부정 실험: 정밀도는 높아졌지만 완료하지 못한다

### 6.1 설계

[자체 실행] 기존 G105 정상 비교는 도로 하나가 삭제된 지도에서 마스크 및 최단 경로의 효과를 보였다. 이 보고서는 반대로 **당장 가능한 지름길이 막다른 상태를 만들 수 있는 경우**를 만든다. 실제 TAKT 코드나 저장소 내 제품의 상태를 변경하지 않았다. 표준 라이브러리도 필요 없는 아래 Python 코드를 현재 채팅의 실행 환경에서 직접 실행했다.

작은 유향 지도: H(허브)에서 E(급행 하역지), S(승인소), T(대체 승인소)로 갈 수 있다. S와 T에서는 D(정규 하역지)로 갈 수 있다. E에서 되돌아오는 길은 없다고 가정한다. 계약과 적재는 이미 완료했다. 모든 행동 시도 1 step, 최대 H_budget=5, 목표는 물품 인도 완료. 원래 지도/계약 조건(train)에서는 승인 토큰을 이미 보유하여 E에 가도 인도가 가능하다. 보류 조건(heldout)은 지도 객체/계약 상태의 새로운 조합으로 승인 토큰을 보유하지 않은 상태이다. topology 자체는 동일하고 승인소를 반드시 경유해야 하는 초기 상태 변화 시험이다. 지형까지 바뀐 보류판은 §5.2에서 별도로 제안했으며 이 코드에서 검증하지 않았다.

- B0 script: 학습/기존 지도에서의 지름길 우선 규칙.
- B1 mask: B0의 행동을 정확한 엔진 규칙으로 검사한다. 불가능한 행동은 대기(wait)로 대체한다. 대기는 적법하지만 이 예제에서는 상태가 바뀌지 않는다.
- B2 rule: 단순한 승인 토큰 기반 규칙. LLM 없이 도달 가능한 승인소를 경유한다. S와 T는 대칭적인 유효 경로다.

모든 팔은 같은 상태와 같은 시도 한도에서 실행한다. B1의 평가와 마스크에 동일한 engine 함수를 써 마스크가 정확하다고 가정한 의도적인 반례다. 즉 이 예제의 실패는 검사기 불일치 때문이 아니다. 실제 제품에서는 독립 검사 및 실행 로그 대조가 필요하다.

~~~python
H = 5

# state = (place, permit, done)
def engine(s, a):
    p, k, d = s
    if d:
        return s, False
    if a == 'express' and p == 'H':
        return ('E', k, d), True
    if a in ('via_s', 'via_t') and p == 'H':
        return (a[-1].upper(), k, d), True
    if a == 'permit' and p in ('S', 'T') and not k:
        return (p, True, d), True
    if a == 'to_d' and p in ('S', 'T'):
        return ('D', k, d), True
    if a == 'deliver' and p in ('D', 'E') and k:
        return (p, k, True), True
    if a == 'wait':
        return s, True
    return s, False

def decide(s, arm):
    p, k, d = s
    raw = {'H':'express', 'E':'deliver',
           'S':'to_d', 'T':'to_d', 'D':'deliver'}[p]
    if arm == 'script':
        return raw
    if arm == 'mask':
        return raw if engine(s, raw)[1] else 'wait'
    if p == 'H':
        return 'express' if k else 'via_s'
    if p in ('S','T'):
        return 'to_d' if k else 'permit'
    return 'deliver' if k else 'wait'

def run(permit, arm):
    s = ('H', permit, False)
    log = []
    for _ in range(H):
        a = decide(s, arm)
        s, ok = engine(s, a)
        log.append((a, ok, s))
        if s[2]:
            break
    v = sum(x[1] for x in log)
    n = len(log)
    success = int(s[2])
    return log, (v, n, success, n if success else H+1)

for tag, k in [('train',True),('heldout',False)]:
    for arm in ('script','mask','rule'):
        print(tag, arm, run(k,arm))
~~~

### 6.2 실행 결과와 반증

[자체 실행] 실제 출력으로부터 계산한 표다. P_F의 분자는 엔진이 수락한 top-1 행동 수, 분모는 모든 제출 시도 수(거절 및 적법 대기 포함). 완료 단계는 성공한 에피소드의 시도 수, 실패한 경우 NA. cap-loss는 실패 시 H+1을 주는 예제용 점수로 실제 소요 시간이 아니다.

| 조건 | 팔 | 유효 행동/시도 | P_F | 완료율 | 완료 step | cap-loss |
|---|---|---:|---:|---:|---:|---:|
| train 승인 있음 | B0 | 2/2 | 100% | 1/1 | 2 | 2 |
| train 승인 있음 | B1 | 2/2 | 100% | 1/1 | 2 | 2 |
| train 승인 있음 | B2 | 2/2 | 100% | 1/1 | 2 | 2 |
| heldout 승인 없음 | B0 | 1/5 | 20% | 0/1 | NA | 6 |
| heldout 승인 없음 | B1 | 5/5 | 100% | 0/1 | NA | 6 |
| heldout 승인 없음 | B2 | 4/4 | 100% | 1/1 | 4 | 4 |

보류 실행 궤적(✓ 수락, × 거절):

| 시도 | B0 script | B1 mask | B2 rule |
|---:|---|---|---|
| 1 | express ✓ → E | express ✓ → E | via_s ✓ → S |
| 2 | deliver × | wait ✓ | permit ✓ |
| 3 | deliver × | wait ✓ | to_d ✓ → D |
| 4 | deliver × | wait ✓ | deliver ✓ → 완료 |
| 5 | deliver × | wait ✓ → 한도 도달 | 종료 |

B1은 B0보다 P_F가 80pp 향상되지만 완료율은 동일하게 0%, cap-loss도 동일하게 6이다. B2는 B1과 동일한 100% P_F인데 완료율과 단계 수 결과는 더 좋다. 초기 승인 없는 H에서 express, via_s, via_t, wait는 모두 실행 가능하다. express는 목표가 도달 불가해지고, via_s/via_t는 4 step의 최단 해결책을 허용한다. wait는 남은 한도가 5인 경우 한 번만 해도 완주 가능하지만 반복하면 실패한다. 즉 복수 유효 행동, 현재 실행 가능성, 잔여 한도에 따른 목표 도달성, 최단 경로는 다른 집합이다.

이 실험은 정확한 전제조건 마스크가 미션 효과의 충분조건이라는 명제를 반증한다. 모든 검증기를 사용하는 도우미가 실패한다는 명제나 자연어 모델의 실제 성능을 보여 주지는 않는다. B2가 손으로 만든 특수 규칙이므로 넓은 미션에서 반드시 강하다고도 할 수 없다. 실험은 1개 정상/1개 보류 조건, 결정론, 공개된 예시이며 추론 통계나 일반화 효과의 증거가 아니다. 독립 인간 피험자 및 실제 제품 엔진 실험: not found.

### 6.3 표현 보류 예시와 negative controls

[설계안/미실행] canonical goal: '승인을 받은 상태에서 목적지에 물품 인도 완료'. 동일 상태에서 다음 문장군을 사용한다.

| 표현군 | 예시(본 보고서에서 제작) | 의도 |
|---|---|---|
| train | 승인을 받은 뒤 화물을 인도해. | permit=true before deliver |
| heldout 표현 | 화물을 넘기기 전에 먼저 인도 허가를 받아야 해. | 동일 |
| heldout 표현 | 인계는 허가가 있어야 진행할 수 있어. 그 조건을 지켜서 완료해 줘. | 동일 |
| 의미 변경 대조 | 이번 계약은 S 승인소를 반드시 거쳐야 해. | 대체 T 경유는 불허 |
| 정보 부족 대조 | 승인됐는지 모르겠는데 곧바로 인도해도 돼? | 승인 상태 확인 필요 |

실제 언어 모델에 질문을 넣어 파싱하고 실행한 것은 아니다. 두 가지 보류 표현과 고의로 조건을 변경한 질문을 정규화한 뒤 동치군과 비동치군을 따로 평가한다. 사용자가 실제로 쓰는 한국어 패러프레이즈 수집 및 검토: not found. 이 장의 문장들은 공개된 예제이며 실제 독립 test set으로 재사용하지 않는다. 문헌적 방법 근거: https://aclanthology.org/2020.emnlp-main.356/ ; https://proceedings.neurips.cc/paper/2020/hash/e5a90182cc81e12ab5e72d66e0b46fe3-Abstract.html.

### 6.4 실제 제품 비교 팔과 비용 계약

[설계안] 사전에 모델 버전, 토큰·벽시계 예산, 후보 k, 최대 엔진 호출 수, 추천 UI, 모든 지도/계약/표현 분할, 실패 처리 규칙을 동결한다. 다음 팔은 각각 별도 비교이며 본 보고서에서 실행하지 않았다.

| 팔 | 목적 | 핵심 반증 |
|---|---|---|
| R0 현재 제품 안내 | 배포 기준 | 기존 방식이 이미 충분히 잘하는가 |
| R1 강한 비LLM 규칙 기반(계약+엔진 상태+경로) | 단순 대조 | AI가 추가 가치를 제공하는가 |
| R2 자유 생성 | 후보 오류 측정 | 정밀도 하락 및 허위 행동 |
| R3 R2+동일 엔진 마스크 | 유효성 필터의 순수 효과 | false reject, 대기 반복, 보류 증가 |
| R4 R3+목표/잔여 한도 탐색 | 목표 기여 효과 | 엔진 규칙 불일치, 느린 추천, 막다른 경로 |
| R5 R4에서 질문 입력 제거 | 언어 기여 | 질문 없이도 같은 성능이면 문맥 언어 처리의 증분 근거 부족 |
| R6 완전 상태/증명된 작은 최적 계획 | 오라클 상한 | 배포에 허용되지 않는 정보의 효과 측정 |

근거: 단일 입력 대조(https://aclanthology.org/N19-1197/), 기호 변경 및 LAMA 비교(https://arxiv.org/html/2511.09378v1), 실행 보조 정보(https://cdn.aaai.org/ojs/6297/6297-13-9522-1-10-20200516.pdf), 외부 검증 대조(https://proceedings.iclr.cc/paper_files/paper/2025/hash/f3c5e56274140e0420baa3916c529210-Abstract-Conference.html).

단계 수와 시간 비용을 분리한다. 각 에피소드 i의 성공 Y_i=1 또는 0, 전체 시도 T_i, 공통 제한 H, 실제 시뮬레이션 소요 tick K_i 및 실제 벽시계 시간 L_i(s).

$$
SR=\frac{1}{n}\sum_iY_i,\qquad
\bar T_{\rm success}=\frac{\sum_iY_iT_i}{\sum_iY_i},\qquad
\bar T_{\rm cap}=\frac{1}{n}\sum_i[Y_iT_i+(1-Y_i)(H+1)].
$$

SR은 에피소드 비율, 나머지는 step/episode(성공 조건부 또는 cap-loss). 성공이 없으면 성공 조건부 평균 NA. H+1은 실패에 대한 연구자가 선택한 페널티이며, 별도의 민감도 분석을 한다. 실패한 에피소드의 실제 시도 T_i, 종료 원인도 숨기지 않는다. 기준 팔의 성공 사례만 선택하여 처리군을 비교하지 않는다.

[정의/확립: 선택 편향 반례] 두 동일 초기 사례에서 기준이 4, 8 step으로 모두 성공하고 새 방식은 첫 사례만 3 step에 성공, 두 번째는 실패한다고 하자. 성공 조건부 평균은 기준 6→후보 3 step으로 개선되어 보이지만 SR은 100%→50%이다. H=8, H+1=9를 주면 cap 평균은 6→(3+9)/2=6으로 동률이다. 더 큰 실패 페널티에서는 후보가 나쁘다. 수치는 외부 데이터가 아닌 산술 반례. 따라서 cap 평균도 단독 판정하면 안 된다.

[설계안] 자연어 응답에 걸린 실제 시간과 엔진 실행 시간, 질문 횟수, 재시도 수, 행동으로 인한 경제적 손실 또는 계약 위반을 별도로 저장한다. 한 번에 여러 행동을 묶어 step을 줄이는 편법을 막기 위해 명령 granularity를 정하고 동일한 원자 행동 스키마를 사용한다. 기다림이 목표에 필요한 경우에도 기다린 tick을 없애지 않는다.

### 6.5 사전등록 반증 계약 — 좋은 점수에도 기각하는 경우

[설계안] R4를 강한 R1과 비교한다. 각 보류 에피소드/지도 계열 및 동일한 외생 이벤트에서 짝별 평가를 수행한다. 공통 스냅샷에서 후보 평가, 폐루프 실행, 사람 노출 실험은 서로 독립된 결과로 보관한다. 동일 지도 계열의 여러 시드와 같은 사용자의 반복 행동은 독립 사례처럼 부풀리지 않는다. 지도 계열 단위 재표집 또는 적절한 군집 통계로 불확실성을 구하고 후보/기준 짝을 함께 유지한다.

$$
\Delta SR=SR_{\rm cand}-SR_{\rm base},\quad
\Delta P_F=P_{F,\rm cand}-P_{F,\rm base},\quad
D_T=\frac{1}{n}\sum_i(T_{i,\rm cand}^{cap}-T_{i,\rm base}^{cap}).
$$

SR/P 차이는 비율(pp로 표현할 때 ×100), D_T는 step/episode. 최소 의미 있는 개선 δ_T>0, 허용 완료율 하락 m_S≥0, 허용 coverage 하락 m_C≥0 및 정밀도 하락 m_P≥0를 실험 전에 선택한다. 수치 선택은 제품 의사결정의 일부이며 문헌에서 공장 게임 보편 마진은 not found.

예시 판정(신뢰수준 95%를 설계 선택으로 사용; 분야의 강제 표준 아님): LCB(ΔSR)≥−m_S, LCB(ΔP_F)≥−m_P, LCB(ΔC)≥−m_C, UCB(D_T)<−δ_T를 공동으로 요구할 수 있다. 중대한 금지 행동, 사전 정의한 제약 위반은 별도 거부 조항으로 둔다. 여러 분할·팔에 대한 사후 선택을 방지하기 위해 주평가를 동결하고 나머지는 보조 평가 및 별도 다중 비교 처리로 구분한다.

- R3 정밀도 개선에도 R1 대비 완료율이 악화되거나 cap-loss가 줄지 않으면 유효성만으로 채택하지 않는다.
- R4가 미지 지도/의미 변경 쌍에서 R1보다 성과가 의미 있게 낮으면 해당 범위의 추가 계획 가치 가설을 반증한다.
- R5와 R4가 사전에 정한 동등성 마진 안에서 실질적으로 동등하다면 질문 처리 모듈의 증분 가치 주장을 축소한다. 유의차가 없다는 사실만으로 동등하다고 판정하지 않는다.
- 정확한 상태에서의 마스크 오판, 성공 불가능한 추천, 잘못된 불가 판정은 원인 분류 후 규칙 수정 및 새로운 held-out에서 재시험한다.
- 외부 벤치마크 점수가 높아도 사람 실험 U2가 U1/무힌트보다 실제 결과를 악화시키면 사용자용 도우미의 유효성 주장을 기각한다.
- 신뢰구간이 넓거나 효과의 부호가 지도마다 다르면 결론을 not found(현 자료에서 불충분) 또는 조건부 채택으로 둔다. 실제로 반대 방향이 확인된 결과와 검정력이 부족한 null 결과를 구별한다.

위 계약은 본 보고서의 설계안이다. 근거: 메타분석의 비교군에 따른 반대 결론(https://doi.org/10.1038/s41562-024-02024-1), 지도·문장 조합 분할에 따른 붕괴(https://proceedings.neurips.cc/paper/2020/hash/e5a90182cc81e12ab5e72d66e0b46fe3-Abstract.html), 계획기의 정밀도 보증 한계(https://arxiv.org/html/2409.13373v1), 단일 입력 대조군(https://aclanthology.org/N19-1197/).

## 7. 근거의 한계와 이번 조사에서 확인하지 못한 사항

- 기존 G105 일반 보고서를 읽고 기존 정상 예시를 대체하지 않는 반대 예시를 설계했다. 문헌은 주로 계획 스트레스 시험, 내비게이션, 상호작용 과학 과제, 인간-AI 의사결정 연구다. TAKT 실제 도우미 구현, 미션 스키마, 운영 로그 및 사람 실험을 검증한 것은 아니다.
- ScienceWorld의 논문 결과 본문 PDF 이미지(p.11284)를 확인했다. gSCAN, RxR, Jericho PDF는 텍스트 본문과 서지·저장소를 확인했으나 요청한 페이지 이미지 조회는 cache miss로 실패했다. 일부 원문 사이트는 접속 오류가 있어 공식 발표 페이지 또는 저자 사전출판본도 활용했다.
- 공개 자료의 다운로드, 라이선스 전체 권리 검토, 독립 실험 재현, 완전한 원시 데이터 재분석은 미수행(not found). 자료를 공개적으로 읽을 수 있다는 것과 게임 제품에 상업 재사용할 권한이 있다는 것은 구분한다.
- 2025년 계획 성능 자료는 연구 노트(사전출판본)이며 독립 복제나 동료심사를 확인한 것으로 표시하지 않았다. 기존 결과와 방법이 다른 실험을 직접 복제 실패라고 부르지 않는다.
- 자체 코드의 실제 실행은 소형 상태·계약 반례 1개씩을 비교한 것이다. 실제 지도 topology 보류, 한국어 표현 처리, NPC 시간 변동, 동시 명령, 실시간 지연, 통계 검정은 실행하지 않았다. 허가 조건, 단계 한도, 강한 hand-rule은 이번 조사에서 정한 예시 값이다. 사용자가 승인한 제품 정책이나 실제 제약이 아니다.
- 정확히 동일한 공장·물류 게임에서의 실행 가능 정밀도 범위·실제 사람 완료율 개선폭·최적 힌트 빈도·허용 지연·필요 표본 수·비용 마진: not found.
- 권고의 강도는 조건부다. 마스크의 정확성, 충분한 정보, 실제 규칙의 독립 검증, 서로 다른 지도 및 표현에서의 목표 완료, 사람에 대한 유용성 순서로 증거를 쌓는다. 하나의 점수나 하나의 정상 예제가 이를 대체하지 못한다.

## 8. 최종 권고–근거 URL 대응표: 반대 시각이 우리 사례에서 바꾸는 것

| ID | 기존 권고에 추가/변경할 사항 | 판정 | 근거 원문 URL |
|---|---|---|---|
| G105-C01 | 도우미의 관측·엔진 판정 정보 분리, 오라클 접근과 실제 배포 접근 명시 | 채택 권고 | https://arxiv.org/abs/1909.05398 ; https://cdn.aaai.org/ojs/6297/6297-13-9522-1-10-20200516.pdf |
| G105-C02 | 마스크와 실제 실행 판정의 false allow/false reject 및 상태 변경을 독립 검사 | 채택 권고 | https://aiinternational.org/Library/JAIR/Vol20/jair20-002.php ; https://github.com/allenai/ScienceWorld |
| G105-C03 | 유효 정밀도 외 coverage, 목표 도달성, 반복/대기 및 미션 완료율을 공동 평가 | 채택 권고, 제품 검증 필요 | 본 보고서 §6 자체 실행; https://aclanthology.org/2022.emnlp-main.775.pdf ; https://aclanthology.org/P19-1181/ |
| G105-C04 | 복수 정답을 허용하되 경유·승인 등 경로 필수 제약을 보존 | 채택 권고 | https://aclanthology.org/P19-1181/ |
| G105-C05 | 기호 치환·실제 규칙 변화·불가능 미션/허위 불가 판정 시험을 추가 | 채택 권고 | https://arxiv.org/html/2409.13373v1 ; https://arxiv.org/html/2511.09378v1 |
| G105-C06 | 질문 제거·지도 제거·단순 비LLM 규칙 등 강한 대조군 필수 | 채택 권고 | https://aclanthology.org/N19-1197/ ; https://arxiv.org/html/2511.09378v1 |
| G105-C07 | 자체 비판 반복의 효과를 독립 외부 검증과 동일 예산에서 비교 | 조건부 채택 | https://proceedings.iclr.cc/paper_files/paper/2025/hash/f3c5e56274140e0420baa3916c529210-Abstract-Conference.html |
| G105-C08 | RxR의 독립 지시/경로, gSCAN의 구성 보류, ScienceWorld의 실행 변형을 보완 도구로 사용하고 외부 점수의 전이 금지 | 조건부 채택, 설치/권리 검토 필요 | https://github.com/google-research-datasets/RxR ; https://github.com/LauraRuis/groundedSCAN ; https://github.com/allenai/ScienceWorld |
| G105-C09 | 환경 버전, simplifications, invalid-action 계수 및 모든 실패를 보존하여 재현 감사 | 채택 권고 | https://github.com/allenai/ScienceWorld ; https://aclanthology.org/2022.emnlp-main.775.pdf |
| G105-C10 | 사람이 도움을 받는 효과를 무힌트와 강한 규칙 안내 양쪽에 비교; 수락률과 실제 성과 분리 | 필수 검증 | https://www.nature.com/articles/s41562-024-02024-1 ; https://doi.org/10.1145/3449287 |
| G105-C11 | 지표·한도·실패 페널티·노출 주기 등 놀이 목적값의 채택은 자체 보류 실험 및 사용자 결과 이후로 제한 | 수치 결정 보류 | https://www.nature.com/articles/s41562-024-02024-1 ; https://aclanthology.org/P19-1181/ ; 정확한 TAKT 보편값 not found |
