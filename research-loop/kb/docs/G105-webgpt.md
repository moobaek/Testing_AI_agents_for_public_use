---
id: G105-webgpt
question_id: G105
domain: game-design
source: webgpt
title: 미션 도움말이 실제 가능한 다음 행동을 고르는지 평가
origin: platform_all/factory_automation_mvp_web/claude/mission-step-guide-laya-20261010.md — 미확인 맵·상황·문장 틀 보류 평가 제안
---
# G105 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# G105 연구 보고서 — 공장·물류 시뮬레이션 게임의 맥락 기반 다음 미션 행동 추천 평가

조사일: 2026-11-28. 조사 방식: 일반 채팅에서 웹 검색, 논문 원문·저자 프로젝트 페이지·공식 표준·공개 실행 도구 확인. Deep Research 미사용.

## 0. 요약 및 연구 판정

**권고: 자유 문장 생성의 정답률을 최종 성능으로 사용하지 말고, 게임 엔진에 의해 검증된 행동의 정밀도(feasible-action precision), 미션 완료율, 완료까지의 행동 수를 공동 평가한다.** 전제조건 필터와 목표까지의 계획 탐색을 분리하여 비교하고, 새로운 지도 및 동일 의미의 미지 표현을 독립적으로 보류한다. 실제 플레이어에게는 무힌트 기준군과 비교하여 도움말의 효과를 따로 검증한다.

이 권고의 근거는 네 갈래다.

- **확립된 형식적 근거:** Fox & Long(2003)의 PDDL2.1은 상태에서 행동 전제조건이 충족되는지, 계획이 시간·수치·동시성 제약을 지키는지 명시한다. 게임 엔진이 동일한 규칙을 정확히 구현한다는 조건에서 행동의 실행 가능 여부는 단순한 전문가 취향과 구분되는 검증 대상이다. https://aiinternational.org/Library/JAIR/Vol20/jair20-002.php ; https://www.cs.cmu.edu/afs/cs/project/jair/pub/volume20/fox03a-html/node16.html
- **공개 실험 근거:** ALFWorld는 미지 환경, 목표 표현의 변화, 텍스트 행동과 실제 환경 실행의 간극을 평가할 수 있다. SayCan은 언어상의 적절성과 실행 가능성의 결합을 실제 로봇 과제에서 평가했다. https://arxiv.org/pdf/2010.03768 ; https://proceedings.mlr.press/v205/ichter23a.html
- **평가 관행:** 이동 에이전트 평가 합의안의 SPL(Success weighted by Path Length)은 성공과 경로 효율을 함께 반영한다. ISO 9241-11:2018은 사용성을 특정 사용 맥락에서의 결과로 다룬다. 이를 게임의 단계 수 및 플레이어 성과에 응용하되, 본 보고서의 단계 수 지표를 ISO의 의무 공식이라고 부르지 않는다. https://arxiv.org/abs/1807.06757 ; https://www.iso.org/standard/63500.html
- **반례 및 불확실성:** O’Rourke, Ballweber & Popović(2014)의 실제 교육 게임 실험에서는 힌트의 제공이 완료 성과를 저하시킨 경우가 있었다. 따라서 자동 실행 에이전트의 좋은 점수가 사용자에게 유익한 힌트를 보장한다는 주장은 채택하지 않는다. https://doi.org/10.1145/2556325.2566248 ; https://grail.cs.washington.edu/wp-content/uploads/2015/08/orourke2014hsm.pdf

**채택 상태:** 실험 설계·지표·엔진 연동 원리는 채택 권고. 제품 임계값, 특정 언어 모델의 성능, 최적 힌트 주기, 실제 플레이어 향상률은 보류. 공장·물류 편집형 지도와 계약·진행도·NPC를 모두 포함한 동일 게임에서 측정한 공개 연구 데이터는 **not found**. 다음 절의 문헌 수치는 외부 벤치마크 측정값이지 TAKT 실측값이 아니다.

### 0.1 검색 범위 및 근거 등급

검색 축: STRIPS/PDDL/plan validation/invalid action masking, contextual affordance/SayCan, ALFWorld/ALFRED/TextWorld/TEACh, held-out layout/human goal/paraphrase, SPL/steps to completion, player hints/randomized game experiment/usability. 원 논문 및 공개 코드의 문서를 우선했다. ALFWorld 논문의 표와 SPL 정의는 원문 PDF 페이지를 확인했다. O’Rourke 논문은 본문과 결과표 텍스트를 확인했으나 PDF 페이지 이미지 조회는 실패했다. 별도 원시 데이터·재분석은 수행하지 못했다.

근거 표기: **[확립]** 형식 정의 또는 공인 표준에서 확인한 내용; **[실증]** 해당 연구 조건에서 보고된 실험 결과; **[관행/권고]** 문헌에서 제시하거나 본 연구에서 응용하는 방법; **[쟁점]** 외삽·인과 효과·일반화가 확정되지 않은 내용; **[설계안]** 프로젝트용으로 이번 조사에서 정의한 규칙, 수치 또는 가설. 설계안 수치는 외부 출처에서 측정된 값으로 가장하지 않으며, 관련 방법의 근거 URL을 함께 명시한다. not found는 이번 검색에서 확인하지 못했다는 의미이지 문헌이 존재하지 않는다는 단정이 아니다.

## 1. (a) 평가 대상과 관측 단위

### 1.1 대상: 상황을 보고 다음 한 행동을 추천하는 도우미

[설계안] 도우미는 플레이어의 질문 또는 정해진 도움 요청 시점에, 현재 지도 및 권한으로 실행 가능한 다음 미션 행동을 제시한다. 문장 생성 능력, 행동 후보의 타당성, 미션 해결 능력, 사람에게 도움이 되는 정도는 서로 다른 측정 대상이다. 원칙의 근거: ALFWorld의 관측-목표-행동 분해와 ISO의 사용 맥락 개념. https://arxiv.org/pdf/2010.03768 ; https://www.iso.org/standard/63500.html

| 구성 | 프로젝트에서 기록할 정의 |
|---|---|
| 미션 인스턴스 | 지도 ID 및 지도 버전, 계약 ID, 목표 조건, 초기 상태, 시드, 규칙 버전의 조합 |
| 관측 단위 1: 결정 | 미션이 아직 종료되지 않은 한 상태에서 추천을 요청하거나 추천을 노출하는 1회 |
| 관측 단위 2: 후보 행동 | 결정 내 순위가 부여된 구체적인 행동 ID와 대상·수량·경로 등 인자 |
| 관측 단위 3: 실행 시도 | 플레이어 또는 테스트 에이전트가 엔진에 명령 1건을 제출하는 사건. 실패 및 거절 포함 |
| 관측 단위 4: 에피소드 | 초기 상태부터 미션 성공, 영구 실패, 중도 이탈 또는 행동/시간 한도 도달까지 |
| 관측 단위 5: 사람 | A/B 실험의 무작위 배정 및 통계적 독립 단위. 동일 플레이어의 반복 미션은 군집 자료 |
| 목표 판정 | 화면 문구가 아니라 계약의 상태와 엔진의 목표 술어로 판정 |

결정 시점 t는 벽시계 시간이 아닌 순차적인 의사결정 번호로 두고, 별도 필드 tick_t에 시뮬레이션 틱, timestamp_t에 실제 시각을 보존한다. 단위는 각각 결정/에피소드, 행동 시도/에피소드, tick, s 또는 ms이다. 한 번의 운송 주문이 수십 틱을 소비하더라도 주문 제출을 행동 1회로 기록한다. 차량 이동 틱이나 NPC 애니메이션 프레임은 별도 시간량이다. 플레이어가 클릭한 횟수와 엔진 명령 수를 섞지 않는다. 이는 [설계안]이다. 경로 길이와 성공을 분리하는 방법적 근거: https://arxiv.org/pdf/1807.06757

### 1.2 정보 집합과 정보 누출 방지

[설계안] 다음을 정의한다.

$$
s_t=(M_t,C_t,R_t,P_t,N_t,E_t,\tau_t),\quad
o_t=O(s_t),\quad
I_t=(o_0,\ldots,o_t,a_0,\ldots,a_{t-1},g,u_t,v_t)
$$

- $s_t$: 엔진의 완전한 상태. $M_t$는 지도·도로·접속, $C_t$는 계약·진행도, $R_t$는 재고·자금·트럭 등 자원, $P_t$는 플레이어 권한·해금 상태, $N_t$는 NPC 상태, $E_t$는 설비·차량·사건 상태, $\tau_t$는 시뮬레이션 시각(tick 또는 s).
- $O$: 정보 공개 규칙. $o_t$는 시점 t까지 도우미에 허용된 관측. $a_{0:t-1}$은 과거 행동과 결과의 이력. $g$는 미션 목표, $u_t$는 사용자 자연어, $v_t$는 상태/지도 버전. 술어는 불리언, 재고는 개·kg 등 스키마 단위, 자금은 게임 화폐 단위.
- $\pi(I_t)$: 도우미 정책. 출력은 순위가 있는 행동 후보와 근거, 또는 명시적 보류/정보 요청이다.
- 도우미가 보지 못하는 미래 수요, 미래 난수, 숨은 NPC 정보, 보류 지도 정답 계획, 결과 평가용 전체 상태는 입력에서 제거한다. 평가기에는 별도로 완전 상태를 제공할 수 있다.

부분 관측을 가진 에이전트와 완전 상태 정보를 얻는 오라클을 구분하는 근거: Shridhar et al.(2021), ICLR, ALFWorld, §3–4. https://arxiv.org/pdf/2010.03768 ; ALFRED의 평가 입력 제한: https://github.com/askforalfred/alfred

추천 응답에는 decision_id, state_version, map_hash, mission_id, action_type, target_id, arguments, assumptions, unmet_preconditions, alternatives, confidence(확률로 보정된 경우에만), reason_code를 둔다. 표시 직전과 실제 실행 직전에 상태 버전을 비교한다. 버전 변경으로 인해 조건을 만족하지 않게 된 행동은 다시 검증한다. **원래부터 불가능한 추천과 추천 후 상황 변화로 불가능해진 실행을 별도 집계한다.** 설계 근거: PDDL의 상태 의존 행동 적용 가능성 및 인간-AI 상호작용 가이드라인. https://aiinternational.org/Library/JAIR/Vol20/jair20-002.php ; https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/

### 1.3 도메인 보정값과 게임 설계값의 분리

[설계안] 모든 설정에 value, unit, provenance, scope, version, uncertainty, owner, decision_class 필드를 둔다. 물리·업무 규칙의 출처가 있다면 원문과 적용 범위, 게임 재미를 위해 선택한 값이라면 사용자 실험과 채택 근거를 남긴다.

| 분류 | 예시(개념 예시이며 프로젝트 실제 설정값 아님) | 검증 |
|---|---|---|
| 도메인 보정 | 트럭 적재 용량, 설비 처리시간, 공정 제약, 실제 계약을 모사하는 조건 | 독립 측정·법규·제조사/업무 자료와 단위 검증 |
| 게임 규칙 | 해금 조건, NPC 임무 순서, 계약 보상·미션 난이도, 임의 튜토리얼 제약 | 규칙 적합성 및 플레이어 관측 결과 |
| 추천 정책 | 추천 수, 힌트 노출 방식, 행동 순위, 보류 기준, 탐색 비용 가중치 | 고정 시나리오 및 실제 사용자 A/B |
| 혼합 | 현실 소요시간을 축약한 이동, 보정된 비용에 추가한 게임 점수 | 현실 원값과 변환식, 게임 변형값을 둘 다 저장 |

게임 규칙에 대한 실행 가능성 정답은 규칙 버전에서 확정하되, 그 규칙이 좋은 플레이 경험을 만든다는 것은 별도 가설이다. ISO 사용 결과 개념 및 무힌트 대조 실험이 이 분리를 지지한다. https://www.iso.org/standard/63500.html ; https://grail.cs.washington.edu/wp-content/uploads/2015/08/orourke2014hsm.pdf

실제 자동차 공장 수치·경제성·현장 법규를 이 연구에서 보정한 결과: **not found**(별도 연구 대상). 특정 힌트 빈도와 권장 난이도의 공장 게임 보편값: **not found**.

## 2. (b) 전제조건, 여러 정답 및 불가능한 행동을 처리하는 방법

### 2.1 행동 모델: STRIPS 계열 및 PDDL2.1

[확립] Maria Fox, Derek Long(2003), “PDDL2.1: An Extension to PDDL for Expressing Temporal Planning Domains”, Journal of Artificial Intelligence Research 20, 61–124. 논문은 수치 상태, 시간 및 지속 행동, 전제조건, 계획 검증을 형식화한다. §7의 ground action applicability와 계획 검증 절을 기준으로 한다. https://aiinternational.org/Library/JAIR/Vol20/jair20-002.php ; https://www.cs.cmu.edu/afs/cs/project/jair/pub/volume20/fox03a-html/JAIRpddl.html ; https://www.cs.cmu.edu/afs/cs/project/jair/pub/volume20/fox03a-html/node16.html

[설계안: STRIPS의 간단한 불리언 상태 전이 표기]

$$
a=(\mathrm{id},\theta,\mathrm{Pre}^{+},\mathrm{Pre}^{-},\mathrm{Add},\mathrm{Del},f)
$$

$$
F(s)=\{a\in A:\mathrm{Pre}^{+}(a)\subseteq s,\ 
\mathrm{Pre}^{-}(a)\cap s=\varnothing,\ f(s,a)=1\}
$$

$$
T(s,a)=(s\setminus \mathrm{Del}(a))\cup \mathrm{Add}(a),\quad a\in F(s).
$$

$s$는 참인 술어 집합, $A$는 실행 명령 스키마에 실제 인자를 대입한 유한 후보 행동 집합, $\theta$는 인자, $\mathrm{Pre}^{+/-}$는 각각 참/거짓이어야 하는 술어 집합, $\mathrm{Add/Del}$은 추가/제거 술어, $f$는 수치·권한·시간·동시성 검사 결과(0/1), $F(s)$는 실행 가능 행동 집합이다. 수치 자원 상태는 별도로 $x_{t+1}=U(x_t,a_t)$와 같은 엔진의 실제 전이로 갱신한다. 위 식은 긍정·부정 리터럴을 다루는 단순형이며 PDDL2.1의 전체 지속/연속 효과 의미론을 대체하지 않는다. 이론 근거는 위 Fox & Long 원문이다.

[설계안] 계약 인수, 생산설비 해금, 물품 적재, 도크 예약, 출하 승인, 계약 제출 등을 행동 스키마로 모델링한다.

| 행동 | 예시 전제조건 | 예시 효과 |
|---|---|---|
| 계약 인수 | 계약 공개, NPC 대화/권한 조건, 미수락 | 수락됨 |
| 적재 | 수락, 올바른 품목·수량, 가용 차량·공간·재고 | 재고 감소·차량 적재 |
| 이동 | 이동 가능 차량, 연결 및 통행 조건, 연료 또는 운행 자원 | 이동 또는 이동 작업 시작 |
| 생산 시작 | 설비 가용, 레시피 해금, 자재·안전 조건 | 생산 작업 생성 |
| 납품 | 올바른 계약·장소·품목, 수량, 차량 적재 | 납품량 증가·하역 |
| 보상 수령 | 계약의 완료 조건 및 수령 가능 상태 | 보상 지급·계약 종료 |

표는 제안된 스키마 예시다. 실제 엔진의 법적/물리적 판정은 게임 엔진을 단일 권위로 삼고, 계획기에 복제한 규칙은 차등 테스트를 거쳐야 한다. 계획 검증기 예: KCL-Planning/VAL, https://github.com/KCL-Planning/VAL . 지속 행동이 있는 경우 시작·종료 전제조건과 전체 지속 중 불변조건, 자원 예약 충돌을 검사한다. 단순히 버튼이 존재하거나 현재 수행 시작이 된다는 사실만으로 목표 완료까지 가능하다고 보지 않는다. 근거: https://www.cs.cmu.edu/afs/cs/project/jair/pub/volume20/fox03a-html/node16.html

### 2.2 여러 유효 행동과 목표 기여를 구분

[설계안] 유효 행동은 당장 실행할 수 있다는 의미로 한정한다. 목표에 유효한 행동은 다음과 같이 별도로 구한다. 결정론적 완전 상태 및 모든 행동 비용이 양수인 소규모 벤치에서:

$$
d^*(s,g)=\min_{\rho:\,T_\rho(s)\models g}\sum_{a\in\rho}c(s_a,a),\qquad
Q^*(s,a;g)=c(s,a)+d^*(T(s,a),g).
$$

$$
G_\epsilon(s,g)=\{a\in F(s): Q^*(s,a;g)\le d^*(s,g)+\epsilon,\ Q^*<\infty\}.
$$

$\rho$는 실행 가능한 행동열, $T_\rho$는 그 행동열의 최종 상태, $g$는 목표 술어, $d^*$는 최적 잔여 비용, $c$는 행동 비용, $s_a$는 행동 직전 상태, $\epsilon\ge0$은 허용 최적성 손실(동일 비용 단위). 모든 행동 비용을 1로 놓으면 단위는 행동 수(step), $\epsilon=0$일 때 모든 최단 계획의 첫 행동이 정답 집합에 들어간다. 도달할 수 없는 상태는 $d^*=\infty$이며 별도 unsolvable 클래스로 처리한다. 최단 경로 평가를 미션 상태 그래프에 확장한 본 보고서의 정의다. 근거: 계획 유효성 https://aiinternational.org/Library/JAIR/Vol20/jair20-002.php ; 최단 경로 기반 평가 https://arxiv.org/pdf/1807.06757

예를 들어 같은 품목을 보유한 두 창고에서 동일 비용으로 납품 가능하면 두 선택 모두 정답이다. 길을 돌아가는 이동도 현재 실행 가능한 경우 $F$에는 포함되지만, 시간과 비용이 더 들면 $G_0$에서는 제외될 수 있다. 대기 행동이 목표 진척에 필요한 게임에서는 정당한 대기를 정답에 포함하며, 단순한 즉시 진척 여부만으로 판단하지 않는다.

[쟁점] 큰 공장 상태의 최적 계획을 모든 결정에서 계산 가능한지는 not found. 시간 제한 탐색으로 찾은 계획을 진짜 최적해라고 표시하지 않는다. 탐색 결과를 proven-optimal, feasible-upper-bound, unsolved, infeasible-proven으로 구분하고, 전문가 라벨은 all-valid-set인지 일부 예시인지 표시한다. 확률적 사건·숨은 상태가 있는 경우 위 식은 한 가지 미래를 안다는 의미가 되므로, 관측과 일치하는 시뮬레이션 분기 및 성공 확률, 기대 비용으로 별도 검증한다. 엔진 규칙 및 실제 관측을 기준으로 하며 미래 시드를 도우미에 노출하지 않는다. 실시간 최적성 인증이 불가능한 상황의 대안으로 외부 검증기와 계획기 결합의 실증 근거: Valmeekam et al.(2023), NeurIPS, https://proceedings.neurips.cc/paper/2023/hash/efb2072a358cefb75886a315a6fcf880-Abstract-Conference.html

### 2.3 후보 생성과 실행 가능성 필터의 결합

[실증/관행] Huang & Ontañón(2022), “A Closer Look at Invalid Action Masking in Policy Gradient Algorithms”, FLAIRS 35. 정책경사에서 불가능 행동을 제외하는 방식의 수학적 근거와 실험을 제공한다. 특정 게임의 자연어 추천 점수로 직접 이전되는 연구는 아니다. https://doi.org/10.32473/flairs.v35i.130584

[설계안] 후보별 기본 확률 $p_\theta(a|I_t)$가 있다면, 엔진의 관측 가능한 전제조건 마스크 $m_t(a)\in\{0,1\}$에 대해 다음처럼 재정규화한다.

$$
p_{\rm mask}(a|I_t)=\frac{m_t(a)p_\theta(a|I_t)}
{\sum_{b\in A}m_t(b)p_\theta(b|I_t)}.
$$

$p_\theta$ 및 $p_{\rm mask}$는 무차원 확률, $m_t$는 불리언이다. 분모가 0이면 임의의 불가능 행동을 생성하지 않고 보류한다. 부분 관측에서 조건의 참/거짓이 확정되지 않을 경우 true/false/unknown의 세 상태를 반환한다. unknown을 false와 같게 학습시키지 말고, 필요한 정보 요청이나 위험 없는 탐색을 추천한다. 소프트 점수의 크기만으로 금지 행동을 허용하지 않는다.

[실증] Brian Ichter, Anthony Brohan, Yevgen Chebotar, Chelsea Finn, Karol Hausman 등(2023), “Do As I Can, Not As I Say: Grounding Language in Robotic Affordances”, CoRL 2022의 PMLR 205(2023) 287–318. arXiv 판(2022)은 Michael Ahn을 첫 저자로 표시한다. 이 연구에서 언어 모델이 지시를 완수하기 위한 행동의 유용성을, 학습된 스킬 가치 함수가 현 상태에서 실행할 가능성을 평가한다. https://proceedings.mlr.press/v205/ichter23a.html ; https://arxiv.org/abs/2204.01691 ; https://say-can.github.io/

[설계안: SayCan 방식의 개념적 응용]

$$
\operatorname{score}(a)=m_t(a)\,r(a|I_t,g)\,q_{\rm exec}(a|I_t).
$$

$r$은 언어 및 목표 적합 점수(무차원, 확률일 필요 없음), $q_{\rm exec}$는 실행 성공 가능성(보정된 추정치가 있을 때 $[0,1]$), $m_t$는 확정 규칙 마스크다. 이 점수는 그 자체가 미션 성공 확률이라는 보장이 없다. 제품의 결정론적 규칙은 학습된 $q_{\rm exec}$로 대체하지 않는다. $q_{\rm exec}$는 설비 고장 등의 불확실성을 모델링할 때만 추가한다. 가능하면 다음처럼 비용 및 기여를 사전 선언한 목적함수에 사용한다: $a_t=\arg\min_{a\in F(s_t)} Q^*(s_t,a;g)$ (완전 상태 작은 시험), 큰 실제 환경에서는 휴리스틱 탐색 및 재계획. 가중치나 상위 후보 개수는 플레이어 실험에서 선택할 게임 설계값이다.

### 2.4 단일 정답 모방의 한계와 대안

[확립/실증] Ross, Gordon & Bagnell(2011), “A Reduction of Imitation Learning and Structured Prediction to No-Regret Online Learning”, AISTATS, PMLR 15, 627–635. 순차 모방은 자기 행동으로 이후 관측 분포가 바뀌므로 고정 전문가 자료의 독립 예측과 다르다. DAgger는 정책이 방문한 상태의 전문가 라벨을 수집하는 방식이다. https://proceedings.mlr.press/v15/ross11a.html

[실증] Kruengkrai & Yoshino(2025), “Teaching Text Agents to Learn Sequential Decision Making from Failure”, ACL 63, 31619–31635. ALFWorld·ScienceWorld의 실패 행동 피드백을 학습에 반영하는 실험을 제시했다. https://aclanthology.org/2025.acl-long.1526/

[설계안] 유효한 집합 전체가 알려진 경우 학습 손실의 한 후보로 다음을 쓸 수 있다.

$$
\mathcal L_{\rm set}=-\frac1N\sum_{i=1}^{N}\log\left(\sum_{a\in G_{\epsilon,i}}p_\theta(a|I_i)\right).
$$

$N$은 라벨이 완전하고 목표 도달 가능성이 입증된 결정 수, $G_{\epsilon,i}$는 그 결정의 허용 행동 집합, $p_\theta$는 후보 분포. 손실은 무차원이며 허용 집합에 부여한 확률 질량을 높인다. 이는 특정 논문의 원 공식 인용이 아니라 다중 정답 문제를 위한 제안이다. 대체 행동이 있으면 단일 전문가 문장 exact match를 주지표로 두지 않는다. 보류 지도와 교란 상태에서 롤아웃을 수행한다. 전문가가 본 유효 행동 일부만 라벨링했다면 그 밖의 행동을 자동 오답으로 간주하지 말고 엔진 판정과 완주 검증을 추가한다. DAgger와 ALFWorld의 상호작용 평가가 그 방법의 근거다. https://proceedings.mlr.press/v15/ross11a.html ; https://arxiv.org/pdf/2010.03768

## 3. 핵심 지표: feasible-action precision와 미션 완료 단계 수

이 절의 지표는 G105용 운영 정의이다. Precision/recall의 집합식은 자체 정의이고, SPL 및 사용성의 외부 근거와 구별한다. https://arxiv.org/pdf/1807.06757 ; https://www.iso.org/standard/63500.html

### 3.1 추천 단위

결정 i에 노출된 실제 추천의 순위 리스트를 $R_i=(a_{i1},...,a_{ik_i})$, 엔진 판정된 실행 가능 집합을 $F_i=F(s_i)$, 목표 관련 허용 집합을 $G_i=G_\epsilon(s_i,g_i)$라 한다. 동일한 행동 ID 및 인자 조합의 반복은 결정 내에서 중복 제거하되, 원문 중복률을 따로 기록한다. 구문 오류, 존재하지 않는 ID, 해석 불가능한 주장, 누락 인자 등 실제 행동을 추천했는데 파싱되지 않는 항목은 실행 불가능으로 분모에 포함한다. 명시적으로 불확실성을 표명하고 행동을 제안하지 않은 보류와 구분한다.

$$
P_F^{micro}=\frac{\sum_{i=1}^N\sum_{j=1}^{k_i}\mathbf1[a_{ij}\in F_i]}
{\sum_{i=1}^N k_i}
$$

$$
P_F^{macro}=\frac{1}{N_+}\sum_{i:k_i>0}\frac{\sum_{j=1}^{k_i}\mathbf1[a_{ij}\in F_i]}{k_i},\quad
N_+=\sum_i\mathbf1[k_i>0].
$$

$$
C=\frac{N_+}{N},\qquad
\mathrm{InfeasibleRate}=1-P_F^{micro}.
$$

$N$은 사전 고정된 모든 평가 결정 수, $k_i$는 해당 결정에 실제 표시된 행동 수, $N_+$는 한 개 이상 추천된 결정 수, $\mathbf1[\cdot]$는 참이면 1인 지시함수이다. $P_F$는 추천 행동당 비율, $C$는 결정당 추천 커버리지이다. 모두 무차원이며 %로도 보고한다. 분모가 0인 경우 점수는 NA(not applicable)이고, 0 또는 100%로 치환하지 않는다. 보류만 하여 높은 정밀도를 달성하는 편법을 막기 위해 $C$와, 가능할 때 $F_i\ne\varnothing$인 결정에서의 보류율을 같이 제시한다.

$$
H_G@k=\frac{1}{N_G}\sum_{i:G_i\ne\varnothing}\mathbf1[R_i^{(k)}\cap G_i\ne\varnothing],\quad
N_G=\sum_i\mathbf1[G_i\ne\varnothing].
$$

$$
\mathrm{Recall}_G@k=\frac{1}{N_G}\sum_{i:G_i\ne\varnothing}
\frac{|R_i^{(k)}\cap G_i|}{|G_i|}.
$$

$R_i^{(k)}$는 처음 k개 추천을 행동 집합으로 표현한 것. $H_G@k$는 하나라도 목표에 적합한 행동이 존재하는 결정의 비율이며, $\mathrm{Recall}_G@k$는 라벨된 모든 허용 행동 중 제시된 비율의 결정별 평균이다. 보류는 해당 결정에서 0으로 처리한다. $G_i$가 전체 집합인지 입증되지 않은 경우 recall을 계산하지 않는다(not found 또는 unknown 라벨). $H_G@1$과 $P_F@1$은 다르다. 목표와 무관하나 실행 가능한 행동도 $P_F@1$의 성공이 될 수 있다. Top-k를 바꾸어 정밀도·커버리지를 조작하지 않도록 k를 사전 등록하고, raw 후보/필터 후 후보/실제 실행 행동을 분리한다.

### 3.2 에피소드 지표: 미션 성공 및 효율

$$
S_i=\mathbf1[\text{미션 }i\text{가 제한 이내에 엔진 목표를 만족하고 종료}],\quad
SR=\frac{\sum_{i=1}^{n}S_i}{n}.
$$

$$
\overline{T}_{success}=\frac{\sum_i S_i T_i}{\sum_i S_i},\qquad
T_i^{cap}=\begin{cases}T_i&S_i=1\\H_i+1&S_i=0.\end{cases}
$$

$$
\overline{T}_{cap}=\frac1n\sum_i T_i^{cap}.
$$

$n$은 시작한 모든 평가 에피소드 수(사전 정의한 불가피한 기술 오류 처리 제외), $T_i$는 성공까지 제출한 행동 시도 수, $H_i$는 허용 최대 시도 수. $T_i$에는 거절·잘못된 행동 시도도 포함한다. 성공한 경우만의 평균 단계는 실패율을 숨길 수 있으므로 SR과 cap 평균을 함께 보고한다. $H_i+1$은 실패에 대한 비교용 인위적 페널티로 실제 수행 단계가 아니다. 단계 한도가 서로 다르면 같은 층별 비교 또는 정규화가 필요하다. 성공이 한 건도 없으면 성공 조건부 평균은 NA이다. 정지/보류는 실제 엔진 행동을 발생시키지 않더라도 의사결정 횟수 및 응답시간에서 추적하며, 자동 실험이 더 진행하지 못하면 에피소드를 실패로 종료한다.

[관행] Peter Anderson, Angel Chang, Devendra Singh Chaplot, Alexey Dosovitskiy, Saurabh Gupta, Vladlen Koltun, Jana Kosecka, Jitendra Malik, Roozbeh Mottaghi, Manolis Savva, Amir R. Zamir(2018), “On Evaluation of Embodied Navigation Agents”, 연구 작업반 합의 보고서, arXiv:1807.06757. 원문 공식:

$$
SPL=\frac1n\sum_i S_i\frac{\ell_i}{\max(p_i,\ell_i)}.
$$

$\ell_i$는 출발지에서 목표까지의 최단 경로 길이, $p_i$는 실제 이동 경로 길이(일관된 거리 단위, 예: m), $S_i$는 에피소드 성공 여부, $n$은 전체 시험 에피소드 수이다. 실패는 0점. 원 논문의 권고는 이동 문제에 관한 것으로 ISO나 법적 강제 표준은 아니다. https://arxiv.org/pdf/1807.06757

[설계안: 행동 수에 대한 SPL 응용]

$$
SPS=\frac1n\sum_{i=1}^n S_i\frac{L_i^*}{\max(T_i,L_i^*)}.
$$

$L_i^*$는 동일 초기 상태와 동일 행동 단위에서 최적 완료 행동 수(steps), $T_i$는 제출한 실제 행동 수(steps). 모든 성공의 정의와 단위가 동일해야 한다. 초기부터 성공 상태($L_i^*=0$)인 사례는 별도 보고하고 이 공식의 분모에서 제외한다. 실패 사례의 항은 0으로 정의한다. $L_i^*$를 입증하지 못하면 SPS 최적 기준은 **not found**; 알려진 전문가 시연 길이로 대신할 경우 별도 이름(reference-normalized score)을 사용하며 최적이라는 주장을 하지 않는다.

단계 수가 적더라도 실시간 소요가 길 수 있고, 현실 시간과 게임 틱 및 사람의 실제 조작 비용이 다르므로 함께 기록한다. 비용/시간 목적은 별도 보조 지표로 남긴다.

### 3.3 실제 플레이어의 관측 성과

[확립] ISO 9241-11:2018, “Ergonomics of human-system interaction — Part 11: Usability: Definitions and concepts.” 지정된 사용자 및 목표와 환경에서의 효과성, 효율성, 만족도를 사용 결과로 다룬다. 구체적인 힌트 알고리즘이나 수치 합격선을 규정하지 않는다. 공식 표준 설명: https://www.iso.org/standard/63500.html ; ISO/TR 25060:2023의 정의(ISO 9241-11:2018 인용): https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3Atr%3A25060%3Aed-1%3Av1%3Aen

[설계안] 실제 사용자의 미션 완료율 및 시도 수 외에 다음을 수집한다.

| 지표 | 운영 정의 및 분모 |
|---|---|
| 추천 노출률 | 추천을 노출한 결정 / 추천 대상 결정 |
| 채택률 | 추천을 실행한 노출 결정 / 추천 노출 결정. 행동 일치 기준 사전 정의 |
| 노출 후 실패율 | 추천 행동을 채택했지만 실행 거절된 건 / 채택 실행 건 |
| 완료율 | 정해진 한도 내 완료한 미션 / 시작한 미션. 중도 이탈 포함 |
| 포기율 | 미션 미완료 상태에서 종료/이탈한 미션 / 시작 미션 |
| 완료 시도 수 | 실제 명령 시도/에피소드; 성공 조건부 및 cap 평균 |
| 소요 시간 | 활성 플레이 시간(s), 추천 대기 시간(ms), 시뮬레이션 시간(tick) 분리 |
| 후속 무힌트 전이 | 새로운 유사 미션에서 도움 없이 성공한 건 / 배정된 후속 미션 수 |
| 만족/자율성 | 미션 종료 시 사전 정의한 설문 항목의 분포. 응답률도 기록 |

채택률이 높다는 사실만으로 추천이 유익하다는 결론을 내리지 않는다. 힌트 제공/미제공 무작위 실험의 근거: https://grail.cs.washington.edu/wp-content/uploads/2015/08/orourke2014hsm.pdf . 인간-AI 상호작용에서 사용자 통제와 오류 수정 인터페이스를 설계하는 참고: Amershi et al.(2019), CHI, “Guidelines for Human-AI Interaction”, https://doi.org/10.1145/3290605.3300233 ; https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/

## 4. (c) 공개 연구의 수치, 측정 조건과 전이 가능성

아래 범위는 해당 실험에서 실제 보고된 결과의 비교 범위이며, 서로 다른 연구의 수치로 하나의 통합 효과나 권장 허용 구간을 구성하지 않는다. 성공률의 분모는 원 연구의 과제/에피소드로, G105의 추천 행동 단위 정밀도와 다르다.

### 4.1 실험 수치

| 연구(저자·연도·게재처) | 보고 수치와 단위 | 분모·조건 | 전이 판정 및 원문 URL |
|---|---|---|---|
| Shridhar, Yuan, Côté, Bisk, Trischler, Hausknecht(2021), ICLR, ALFWorld | 훈련 3,553 / seen 140 / unseen 134 과제; 6 과제 유형 | 표 1; 가정 내 목표 및 배치, 보류 환경. 120개 방을 기반으로 하며 유형별 부분 집합 사용 | 지도 보류 및 다단계 환경 설계에 유용. 공장 목표 수치로 전이 불가. https://arxiv.org/pdf/2010.03768 |
| 같은 연구, 표 2 All Tasks | TextWorld 40%/35%(seen/unseen); BUTLER 19%/10%; 오라클 상태 추정·제어 BUTLER 37%/26%; 사람 작성 목표 조건 BUTLER 8%/3% | 성공 에피소드 / 평가 에피소드; 표 2의 3회 평가 평균. 괄호의 goal-condition 부분점수와 구분. TextWorld와 embodied 환경 및 인간 목표 표현 조건이 다름 | 단순 텍스트 성공이 실제 실행을 보장하지 않음을 보여줌. https://arxiv.org/pdf/2010.03768 |
| 같은 연구, 표 3 | unseen 23.1%(embodied-only), 34.3%(text-only pretrain), 23.1%(hybrid); 학습 속도 각각 0.9, 6.1, 0.7 episodes/s | 각 전략 50,000 학습 에피소드, 오라클 상태 추정기·제어기 이용 | 추상 모델의 학습·검증 가치에 대한 특정 실험 근거, 일반적 속도 배수 아님. https://arxiv.org/pdf/2010.03768 |
| 같은 연구, 부록 B/H | 훈련 에피소드 한도 50 text steps; 인간 목표에서 학습 템플릿에 없던 동사 66개·명사 189개 | 훈련 및 언어 비교 조건; 실제 문장 변형의 난이도와 훈련 데이터 조건에 의존 | 단어 변형/보류 목표의 필요성을 지지. 공장 미션에 50 단계 제한을 적용할 근거는 아님. https://arxiv.org/pdf/2010.03768 |
| Shridhar, Thomason, Gordon, Bisk, Han, Mottaghi, Zettlemoyer, Fox(2020), CVPR, ALFRED | 25,743 영어 지시, 8,055 전문가 시연, 시연당 평균 약 50 steps, 428,322 영상-행동 쌍 | AI2-THOR의 120개 실내 장면 및 고수준·저수준 지시. step은 해당 시뮬레이터 동작 단위 | 복수 표현과 전문가 궤적 구조는 전이 가능; 단계 수와 시연 수치를 TAKT의 목표로 사용하지 않음. https://openaccess.thecvf.com/content_CVPR_2020/papers/Shridhar_ALFRED_A_Benchmark_for_Interpreting_Grounded_Instructions_for_Everyday_Tasks_CVPR_2020_paper.pdf |
| Ichter et al.(2023), CoRL/PMLR, SayCan; 2022 업데이트 | 계획 성공 84%, 실제 실행 성공 74% | 총 101개 로봇 과제에 대한 저자 프로젝트 페이지의 PaLM-SayCan 보고. 비율은 과제 기준, 반올림 | 계획 타당성과 실행 성공의 분리 근거. 추천 precision 및 사용자 성과로 해석 불가. https://say-can.github.io/ ; https://proceedings.mlr.press/v205/ichter23a.html |
| Valmeekam, Marquez, Sreedharan, Kambhampati(2023), NeurIPS, “On the Planning Abilities of Large Language Models - A Critical Investigation” | 당시 최선 모델 GPT-4의 자율 계획 성공률 평균 약 12% | IPC 유사 도메인 전반의 평균(원문 초록); 현재 모델이나 이 게임의 수치 아님. 상세 표본별 재계산은 not found(본 조사 범위) | 외부 실행 검증과 계획기 기준군의 필요성. https://proceedings.neurips.cc/paper/2023/hash/efb2072a358cefb75886a315a6fcf880-Abstract-Conference.html |
| Kim, Song, Ko, Lee, Lee, Jung(2026), arXiv 사전출판, ALFWorld-Para | 원 템플릿 대비 성공률 하락 21–52%(저자 초록의 상대 하락 표기); 제안법의 synonym 조건 개선 17.5–49.1 percentage points; GiGPO-7B 전체 SR 61.8%→77.4% | ALFWorld의 통제된 표현 변형 조건. 논문 초록·본문 확인; 별도 코드 실행 및 동료심사 출판 확인은 not found | 최신 보조 증거이지 확립된 결과 아님. 특히 객체 별칭과 부분 관측에 주의. https://arxiv.org/abs/2611.07599 |
| O’Rourke, Ballweber, Popović(2014), ACM Learning @ Scale, “Hint Systems May Negatively Impact Performance in Educational Games” | 무힌트의 후속 평가 레벨 완료율 77.82%, 4개 힌트 조건 75.52–77.01%; 무힌트 도입 레벨 성공 89.45% | BrainPOP Refraction; 원 자료 79,895명, 분석 5군 각 10,000명(총 50,000명). 후속 평가는 해당 도입 레벨 시작자를 분모로 하고 8개 개념별 비율 평균 | 실제 사용자 평가 필수. 교육 게임 및 첫 세션, 개인화되지 않은 레벨 힌트이므로 TAKT에 효과크기를 이전할 수 없음. https://doi.org/10.1145/2556325.2566248 ; https://grail.cs.washington.edu/wp-content/uploads/2015/08/orourke2014hsm.pdf |
| 같은 연구 | 획득형 힌트 활성 시간 중앙값 192 s, 내장형 178 s, 효과크기 η²=0.001 | 두 힌트 제시 방식 비교; 메뉴 및 30초 이상 행동 간 유휴 제외. 무힌트 대비 확정 이득이라는 뜻 아님 | 체류시간과 목표 성과가 별개일 수 있음. https://grail.cs.washington.edu/wp-content/uploads/2015/08/orourke2014hsm.pdf |
| Amershi et al.(2019), CHI, 인간-AI 상호작용 가이드라인 | 18개 가이드라인, 49명의 디자인 실무자 및 20개 AI 제품을 포함한 평가 | 가이드라인 관련성 평가이지 게임 플레이어 성공률 실험이 아님 | 추천 설명·수정·사용자 통제 설계 참고. https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/ |

[쟁점] 위 연구의 모델·훈련 자료·행동 단위·정보 공개·목표 판정 및 중도 종료 처리가 같지 않다. 숫자를 합쳐 “권장 정확도 84%” 또는 “50단계가 적절”이라고 추론하지 않는다. ALFWorld에서 텍스트와 embodied 결과가 서로 달라지는 것은 같은 가정 과제에서도 단위/물리 환경이 달라지면 성능이 달라질 수 있다는 구체적 반례이다. https://arxiv.org/pdf/2010.03768

### 4.2 G105의 미확인 수치

| 요청 수치 | 확인 결과 |
|---|---|
| 동일 공장·물류 미션 게임의 feasible-action precision 평균·분산·신뢰구간 | not found |
| 여러 유효 행동을 전수 라벨링한 TAKT 유사 공개 자료의 precision@k 분포 | not found |
| 실제 플레이어의 평균 미션 단계 절감량, 반복 플레이 학습 효과 | not found |
| 최적 자동 힌트 빈도(초/틱/미션당), 추천 개수, 보류 임계값 | not found |
| 한국어 공장 계약·NPC 대화에 대한 미지 패러프레이즈 일반화 수치 | not found |
| 해당 게임의 표준 허용 불가능 추천률 및 미션 성공률 합격 기준 | not found |
| 원 연구의 플레이 로그 전체 및 독립 검증 가능한 개인 수준 데이터 | not found(Refraction 연구의 논문 결과만 확인) |

전이의 최소 조건은 [설계안] 행동 원자 단위, 명령 스키마, 상태 관측 범위, 목표 판정, 지도 다양성, 난이도 분포, 사용자 숙련도와 힌트 제공 방식이 어느 정도 일치한다는 점을 확인하는 것이다. 다르면 외부 연구는 방법 선택의 근거로만 사용한다. https://www.iso.org/standard/63500.html ; https://arxiv.org/pdf/1807.06757

## 5. (d) 보류 지도·패러프레이즈·실행 궤적을 갖춘 공개 검증 자료

### 5.1 후보 자료와 라이선스

| 자료 | 실제 검증 재료 | 접근 조건/실행 경로 | 알려진 제한 및 사용 권고 |
|---|---|---|---|
| ALFWorld — Shridhar et al., ICLR 2021 | seen/unseen 과제, PDDL 상태와 게임, 템플릿 및 사람 작성 목표, 룰 기반 전문가, 행동-관측 상호작용 | https://github.com/alfworld/alfworld ; https://arxiv.org/pdf/2010.03768 . README: ALFWorld·TextWorld MIT, Fast Downward GPLv3. 데이터 원본의 모든 추가 재배포 조건은 별도 확인 필요 | 텍스트 엔진과 embodied 모드의 물리 제약 차이. 가정 과제, 부분 관측. 1차 규칙·상태 기반 평가 추천 |
| ALFRED — Shridhar et al., CVPR 2020 | 보류 실내 장면, 동일 전문가 시연에 대응하는 여러 영어 지시, trajectory JSON 및 실행 시뮬레이터 | https://github.com/askforalfred/alfred ; https://github.com/askforalfred/alfred/tree/master/data ; https://github.com/askforalfred/alfred/tree/master/gen ; https://openaccess.thecvf.com/content_CVPR_2020/html/Shridhar_ALFRED_A_Benchmark_for_Interpreting_Grounded_Instructions_for_Everyday_Tasks_CVPR_2020_paper.html . 저장소 MIT 표기; 원본 에셋 등 별도 권리 범위 확인 | 저수준 영상 동작은 G105의 고수준 명령과 다름. 공식 README상 평가의 RGB·언어 입력 제한 및 버전 2.1.0, 2025년 Ai2 리더보드 종료 공지. 공개 validation split으로 재현 권고 |
| TextWorld — Côté, Kádár, Yuan, Kybartas, Barnes, Fine, Moore, Tao, Hausknecht, El Asri, Adada, Tay, Trischler(2018), Computer Games Workshop, Springer | 게임 생성, 시드 기반 보류 지도, 상태 facts, admissible commands, 정책 명령, 생성 게임 walkthrough | https://arxiv.org/abs/1806.11532 ; https://github.com/microsoft/TextWorld ; https://textworld.readthedocs.io/en/stable/textworld.html ; https://github.com/microsoft/TextWorld/blob/main/textworld/agents/walkthrough.py . MIT 저장소 | 자동 생성 문장 위주. 이 게임 전용의 사람 작성 패러프레이즈 고정 테스트는 not found. 사용자 정의 지도/미션 테스트용 적합 |
| TEACh — Padmakumar, Thomason, Shrivastava, Lange, Narayan-Chen, Gella, Piramuthu, Tur, Hakkani-Tur(2022), AAAI 36(2), 2017–2025 | 3,000개 이상 사람-사람 대화, Commander–Follower, 미지 장면, 상태 차분, 행동 JSON, EDH(대화 이력부터 실행) | https://ojs.aaai.org/index.php/AAAI/article/view/20097 ; https://github.com/alexa/teach . 코드 및 모델 MIT, 이미지 Apache-2.0, 그 외 데이터 CDLA-Sharing 1.0. replay/평가 도구 문서 제공 | 동일 과제에 대한 통제된 의미 보존 패러프레이즈 쌍이 모든 에피소드에 존재하는 것은 not found. oracle Commander 정보와 실제 Follower 관측 분리. NPC/질문/모호성 평가에 보조 사용 |
| ALFWorld-Para — Kim et al.(2026), arXiv | ALFWorld 목표의 통제된 패러프레이즈 | https://arxiv.org/abs/2611.07599 ; 저자 공개 예정/공개 링크 https://github.com/cau-hai-lab/ALFWorld-Para | 논문에서 링크를 제시하지만 이번 저장소 페이지 재조회는 실패. 다운로드·실행·라이선스 독립 확인 not found. 핵심 검증 재료로 채택 보류 |
| PlanBench — Valmeekam, Marquez, Olmo, Sreedharan, Kambhampati(2023), NeurIPS Datasets and Benchmarks | IPC 스타일 도메인 및 형식적 계획 평가, 계획 생성과 변화 추론 | https://proceedings.neurips.cc/paper_files/paper/2023/hash/7a92bcdede88c7afd108072faf5485c8-Abstract.html ; 실행 검증 도구 https://github.com/KCL-Planning/VAL | 자연어 게임 편집 맵, 사람 NPC 대화/플레이어 관측이 함께 있는 자료는 not found. 계획 판정기 독립 테스트에 참고 |
| Room-to-Room — Anderson, Wu, Teney, Bruce, Johnson, Sünderhauf, Reid, Gould, van den Hengel(2018), CVPR | 실제 실내 영상 기반 탐색 지시와 경로, 미지 환경 탐색 평가 | https://openaccess.thecvf.com/content_cvpr_2018/html/Anderson_Vision-and-Language_Navigation_Interpreting_CVPR_2018_paper.html ; https://eval.ai/web/challenges/challenge-page/97/evaluation | Matterport3D 데이터 접근·재배포 조건 전체는 이번 조사에서 not found. 단순 경로 효율 참고로만 사용, 계약·재고 상태 검증에는 부적합 |

공개라는 사실은 모든 데이터의 상업적 재배포를 허용한다는 뜻이 아니다. 각 라이선스 및 원본 에셋 약관을 검토한 뒤, 외부 자료는 내부 평가용으로 격리하거나 라이선스와 호환되는 방식으로 사용한다. TEACh의 데이터와 소프트웨어 라이선스가 서로 다른 실제 예: https://github.com/alexa/teach

### 5.2 공개 자료의 실행·재생 절차

**ALFWorld 텍스트 모드.** 공식 README의 빠른 시작 및 환경 인터페이스를 확인했다. https://github.com/alfworld/alfworld

~~~sh
# 원문 README의 텍스트 중심 사용 방식
python -m venv .venv
# 환경 활성화는 OS에 맞게 수행
pip install alfworld
alfworld-download
alfworld-play-tw
~~~

공식 예시는 환경 초기화 후 admissible_commands에서 무작위로 명령을 선택하고 env.step으로 실행한다. 이 집합은 텍스트 환경에서 이용 가능하고 AlfredThorEnv에는 제공되지 않는다고 README에 명시되어 있다. 학습/평가 설정 및 실제 사용 버전을 고정한다. 템플릿/사람 목표 조건 및 seen/unseen 게임 목록을 데이터에서 가져와 초기 상태와 목표를 고정한다. 평가기만 admissible_commands를 라벨로 쓰는 조건과, 양쪽 정책에게 합법 후보 집합을 제공하는 조건은 구분한다. 전문가 경로가 모든 유효 행동 집합이라는 가정은 하지 않는다. TextWorld의 last_action이 None인 경우의 판정 정의 및 policy_commands/walkthrough 관련 문서: https://textworld.readthedocs.io/en/stable/textworld.html ; https://github.com/microsoft/TextWorld/blob/main/textworld/agents/walkthrough.py

**ALFRED 전문가 시연/표현.** 공식 데이터 폴더의 다운로드 구조와 gen 폴더의 replay 관련 지침을 활용한다. 동일 trajectory ID의 고수준 목표 표현을 하나씩 사용하고 동일 초기 상태·전문가 행동 시연으로 재생한다. 원문에서 영상 모드에 대한 조건을 확인한다. 실제 공개 파일의 특정 ID와 checksum을 본 조사에서 다운로드하여 확인한 것은 아니다(not found). 결정론적 재현 선정 규칙은 공개 valid_unseen 분할의 시나리오 ID를 정렬하여, 재생 가능하고 서로 다른 사람 작성 목표가 둘 이상 있는 최초의 항목으로 한다. 실패한 재생 및 탈락 이유를 기록한다. https://github.com/askforalfred/alfred/tree/master/data ; https://github.com/askforalfred/alfred/tree/master/gen ; https://github.com/askforalfred/alfred

**TEACh 실제 대화 궤적.** 공식 문서에 따라 공개 valid_unseen의 게임 JSON을 고정하고 다음 CLI로 재생할 수 있다.

~~~sh
teach_replay \
  --game_fn /path/to/heldout.game.json \
  --write_frames_dir /path/to/replay \
  --write_frames \
  --write_states \
  --status-out-fn /path/to/replay_status.json
~~~

위 명령의 파일 경로는 예시이며 실제 다운로드한 데이터에 맞춘다. 공식 문서는 이미 제공된 이미지/상태 출력도 설명하며, 기존 결과 디렉터리 및 상태 파일을 재사용할 때의 주의 사항과 teach_inference, teach_eval도 명시한다. 2022-12-28 데이터 수정으로 valid_unseen 일부 게임과 인스턴스가 삭제되었다는 README 공지가 있으므로 버전을 고정한다. https://github.com/alexa/teach

본 조사에서 외부 게임 설치·대규모 데이터 다운로드 및 실행을 수행한 것은 아니다. 공개 자료의 실행 가능성은 원 저자 문서에서 확인했다. 본문 §6의 자체 미니 환경만 직접 실행했다.

### 5.3 TAKT 자체 held-out 평가 재료의 형식

[설계안] 공개 벤치마크 방식으로 게임 자체 자료를 구성한다. 아래는 새로운 파일을 실제 생성하라는 지시가 아니라 평가 산출물 구조 제안이다.

- map.json: 지도 토폴로지, 시설·차량·NPC ID, 좌표·연결, 제약 및 데이터 출처.
- mission.json: 목표 조건, 자원, 시간 한도, 성공/실패, 행동 원자 단위.
- paraphrases.jsonl: canonical goal, 언어, 인간/생성 출처, 동치 검수 여부, 표현군 ID. 목표와 수량, 제한, 대상, 순서, 부정 표현을 바꾸지 않는다.
- initial_state.json: snapshot, RNG seed/stream, 지도·규칙·데이터 버전.
- trace.jsonl: 순서, 관측, 제출 행동, 전제조건 판정, 상태 변화, 사유, 목표 판정, 비용 및 시간.
- labels.jsonl: 가능한 행동 집합, 허용 목표 행동 집합 또는 부분 라벨 및 완전성 상태, 증명/검색 방법.
- manifest.json: 파일 hash, 라이선스, 실험 버전, 분할 ID, 평가 프로토콜, 중복 검사.

지도 편집이 가능한 환경이므로 지도 파일 이름만 다르고 그래프 구조·계약과 경로가 동일한 사례를 무조건 독립 지도라고 보지 않는다. 개발/검증/최종 시험은 지도 계열, 목표 구조, 표현군 단위로 구분하며, 아래 2×2 설계를 고정한다.

| 분할 | 익숙한 표현 | 보류 표현 |
|---|---|---|
| 익숙한 지도 계열의 신규 미션 인스턴스 | A: 재현·기본선 | B: 표현 일반화 |
| 보류 지도 계열 또는 편집된 토폴로지 | C: 지도 일반화 | D: 동시 일반화 |

동일 canonical goal의 모든 변형을 하나의 그룹으로 묶고, 미션 목표가 동치인지 사람이 검수한다. 단, 표현 일반화 시험에서는 동일한 상태에서 학습 표현과 보류 표현을 대조할 수 있도록 일부 독립 시험 쌍을 별도 구성하되, 어느 표현도 시험 결과를 본 뒤 최적화하지 않는다. 숫자·계약·NPC ID를 변경하면 의미가 달라질 수 있으므로 단순 표현 변형과 분리한다. 평가를 위한 토폴로지 및 동치 표현의 분리 근거: https://arxiv.org/pdf/2010.03768 ; https://arxiv.org/abs/2611.07599 ; https://openaccess.thecvf.com/content_CVPR_2020/html/Shridhar_ALFRED_A_Benchmark_for_Interpreting_Grounded_Instructions_for_Everyday_Tasks_CVPR_2020_paper.html

외부에서 원시 데이터·지도·한국어 표현·엔진 로그를 모두 제공하는 TAKT 직접 비교용 벤치마크: **not found**.

## 6. (e) 재현 가능한 비교: 기준군, 보류 사례, 반증 조건

### 6.1 비교 방법

[설계안] 기계 자동 실행을 먼저, 실제 인간 도움말 효과를 두 번째로 검증한다.

| 팔 | 비교 방법 |
|---|---|
| B0 | 기존 고정 우선순위 또는 현재 운용 추천기. 외부 상태 검증 없음. 구체적 기존 정책을 동결하여 사용 |
| B1 | 같은 기본 후보 순위에 엔진 전제조건 마스크만 추가 |
| B2 | 전제조건 마스크 + 목표 계획 비용 순위 및 실행 후 재계획 |
| B3(실제 제품 실험) | B2와 같은 검증 규칙 + 자연어 문장/대상 정규화. 동일 목표의 변형 표현에서 평가 |
| Oracle(평가용) | 작고 완전한 상태에서 최단 유효 계획; 미래를 보는 경우 상한으로 표시하고 공정한 비교 정책이라고 주장하지 않음 |

별도의 강한 기준군으로 현재 지도에서 작동하는 단순 규칙 기반 안내 및 가능 후보 무작위 선택을 추가할 수 있다. 단순 무작위만을 기준으로 삼아 개선을 과장하지 않는다. 전제조건·계획·언어 모듈을 단계별로 제거하는 실험의 방법적 근거: https://doi.org/10.32473/flairs.v35i.130584 ; https://proceedings.neurips.cc/paper/2023/hash/efb2072a358cefb75886a315a6fcf880-Abstract-Conference.html

### 6.2 직접 실행한 미니 검증 사례

아래 지도, 상태, 설정값 및 결과는 **이번 보고서에서 자체 설계하고 Python으로 실행한 결정론적 예제**이다. 외부 문헌의 수치가 아니며 실제 TAKT 엔진 결과도 아니다. PDDL 전제조건과 SPL 방식 응용의 출처는 https://aiinternational.org/Library/JAIR/Vol20/jair20-002.php ; https://arxiv.org/pdf/1807.06757 이다.

가정: 계약을 인수한 후 허브 H에서 물품 1개를 적재하고 D로 운송한 뒤 납품한다. 이동 및 납품은 명령 1건을 1 step으로 계산한다. 모든 도로는 방향성이 있고, 각 명령 비용은 1 step이다. 미션은 납품 성공으로 완료. 물리 시간과 돈은 모델에서 제외했다. X는 H로 되돌아가는 막다른 지선이며 Y, Z는 각각 D로 이어진다.

| 지도 | 도로 | 최단 완료 단계 |
|---|---|---:|
| 개발 TRAIN | H→D, H→X, H→Y, H→Z, X→H, Y→D, Z→D | 4 |
| 보류 TEST | 개발 지도에서 H→D만 제거 | 5 |

고정 우선순위 B0는 개발 지도 후보 D, X, Y, Z를 순서대로 추천한다. 동일 상태에서 이미 시도한 후보는 다시 선택하지 않는다. B1은 해당 우선순위에서 불가능한 후보만 거른다. B2는 현재 지도에서 BFS(단위 비용 최단 상태 탐색)로 첫 행동을 선택한다. 동일한 지도·규칙·초기 상태를 각 팔에 제공하며, B0가 지도 편집을 반영하지 않는 것은 의도적으로 만든 약한 기준군이다. B1과의 차이가 마스크를 넘는 효율을 보여준다. 모든 팔에 최대 시도 12회를 적용한다. B2가 전체 후보와 완전 상태를 사용한다는 가정을 명시한다.

상태 $s=(p,c,l,d)$: 위치, 계약 수락 여부, 적재 여부, 납품 여부. 계약 수락·적재·이동·납품의 전제조건은 다음 코드에 모두 정의한다. 납품 후 적재 여부는 false가 된다. 다음은 실행한 코드 전문이다. 표준 Python 라이브러리만 필요하다.

~~~python
from collections import deque, defaultdict

TRAIN = {'H': ('D','X','Y','Z'), 'X': ('H',),
         'Y': ('D',), 'Z': ('D',), 'D': ()}
TEST = {**TRAIN, 'H': ('X','Y','Z')}
S0 = ('H', False, False, False)

def feasible(s, a, edges):
    p,c,l,d = s
    kind,target = a
    if d:
        return False
    if kind == 'sign':
        return p == 'H' and not c
    if kind == 'load':
        return p == 'H' and c and not l
    if kind == 'deliver':
        return p == 'D' and c and l
    return kind == 'move' and c and l and target in edges[p]

def step(s, a, edges):
    if not feasible(s, a, edges):
        return s, False
    p,c,l,d = s
    k,x = a
    if k == 'sign':
        c = True
    elif k == 'load':
        l = True
    elif k == 'deliver':
        d = True
        l = False
    else:
        p = x
    return (p,c,l,d), True

def candidates(s):
    p,c,l,d = s
    if not c:
        return [('sign','')]
    if not l:
        return [('load','')]
    if p == 'D':
        return [('deliver','')]
    return [('move',x) for x in TRAIN[p]]

def all_actions(s, edges):
    return ([(k,'') for k in ('sign','load','deliver')
             if feasible(s,(k,''),edges)]
            + [('move',x) for x in edges[s[0]]
               if feasible(s,('move',x),edges)])

def shortest(s, edges):
    q = deque([(s,[])])
    seen = {s}
    while q:
        u,path = q.popleft()
        if u[3]:
            return path
        for a in all_actions(u,edges):
            v,_ = step(u,a,edges)
            if v not in seen:
                seen.add(v)
                q.append((v,path+[a]))
    return None

def run(edges, arm, H=12):
    s = S0
    used = defaultdict(set)
    trace = []
    for _ in range(H):
        if arm == 'B2':
            plan = shortest(s,edges)
            a = plan[0] if plan else None
        else:
            opts = [a for a in candidates(s)
                    if a not in used[s] and
                    (arm == 'B0' or feasible(s,a,edges))]
            a = opts[0] if opts else None
        if a is None:
            break
        used[s].add(a)
        s,ok = step(s,a,edges)
        trace.append((a,ok,s))
        if s[3]:
            break
    n = len(trace)
    v = sum(t[1] for t in trace)
    success = int(s[3])
    L = len(shortest(S0,edges))
    return trace, (v/n if n else None,
                   n if success else None,
                   n if success else H+1,
                   success, success*L/max(L,n))

for name,edges in [('train',TRAIN),('heldout',TEST)]:
    for arm in ('B0','B1','B2'):
        trace,metrics = run(edges,arm)
        print(name,arm,metrics,
              [(k,x,ok) for (k,x),ok,_ in trace])
~~~

실제 실행 결과:

| 지도/팔 | 실행 가능 추천 / 전체 시도 | feasible-action precision | 완료 steps | 완료율 | SPS |
|---|---:|---:|---:|---:|---:|
| TRAIN B0 | 4/4 | 100% | 4 | 1/1 | 1 |
| TRAIN B1 | 4/4 | 100% | 4 | 1/1 | 1 |
| TRAIN B2 | 4/4 | 100% | 4 | 1/1 | 1 |
| TEST B0 | 7/8 | 87.5% | 8 | 1/1 | 0.625 |
| TEST B1 | 7/7 | 100% | 7 | 1/1 | 0.7142857 |
| TEST B2 | 5/5 | 100% | 5 | 1/1 | 1 |

보류 지도 실행 궤적(각 팔이 실제로 제출한 다음 행동 순서):

| 순서 | B0 | B1 | B2 |
|---:|---|---|---|
| 1 | sign ✓ | sign ✓ | sign ✓ |
| 2 | load ✓ | load ✓ | load ✓ |
| 3 | move D ×(도로 없음) | move X ✓ | move Y ✓ |
| 4 | move X ✓ | move H ✓ | move D ✓ |
| 5 | move H ✓ | move Y ✓ | deliver ✓ |
| 6 | move Y ✓ | move D ✓ | 종료 |
| 7 | move D ✓ | deliver ✓ | 종료 |
| 8 | deliver ✓ | 종료 | 종료 |

B2는 B0 대비 precision +12.5 percentage points, 완료 시도 수 −3(−37.5%), B1 대비 시도 수 −2(−28.57%). 수치는 위 단일 자체 실행으로부터 산술적으로 얻었다. 실제 제품 성능·신뢰구간·일반화 효과가 아니다. B1과 B2가 모두 100% precision임에도 B1은 더 많은 행동을 소비한다는 점이 공동 지표의 필요성을 예시한다.

결정 단위 복수 정답 테스트: TEST에서 sign/load 후 H 상태의 $F$는 move X, move Y, move Z의 세 개다. $G_0$는 move Y와 move Z이다. B2가 Y를 골라도 Z는 정답이다. 후보 [move D, move X, move Z]의 precision은 2/3, $H_G@3=1$, $\mathrm{Recall}_G@3=1/2$이다. 이 목록은 설명용 계산이며 위 실제 실행의 B2 출력이라고 주장하지 않는다.

표현 쌍의 예시(자체 제작, 한국어 동치 판단을 실제 NLP 모델로 실행하지 않았음):
- 기본: “계약을 수락하고 허브에서 물품 한 개를 적재하여 D에 납품하라.”
- 보류: “D 쪽에 화물 1개를 넘겨야 해. 먼저 계약을 맡고 H에서 싣자.”
- 보류: “허브에서 한 개를 싣기 전에 계약부터 받고, 목적지 D까지 운송해 인도해 줘.”

모두 구조적 목표와 수량을 유지하도록 작성했다. 계약 상태·품목·수량·목적지·필수 순서를 파싱한 후 동일 canonical goal로 정규화하는 시험은 아직 미실행(not found). 위 실행은 자연어 인식 및 플레이어 행동을 검증하지 않는다.

### 6.3 실제 엔진 실험의 사전 등록 프로토콜

[설계안] 다음 순서로 진행한다. 숫자 예시는 제품 목표치가 아니라 실험의 고정 설정 또는 예비 설계이다.

1. 지도/계약/규칙/상태/정답 라벨/표현군 및 정책의 hash를 사전 등록한다. 예를 들어 일반 지도, 도로 삭제, 설비 잠김, 계약 선행 조건 미충족, 재고 부족, NPC 부재, 자원 충돌, 이미 완료된 미션, 두 개 이상의 최단 경로, 목표 도달 불가를 각각 검증한다.
2. 독립 스냅샷에서 동일 관측으로 각 팔의 후보를 생성하고 엔진에서 검사한다. 이 one-step 공통 상태 평가는 정책이 스스로 만든 쉬운 상태만 방문하는 편향을 줄이는 용도다.
3. 같은 미션·초기 상태·지도·시드의 짝별 폐루프 자동 실행을 수행한다. 행동에 따른 난수 소비가 달라질 수 있으므로 가능하면 수요·고장 등 외생 사건을 분리된 RNG stream으로 재생한다. 분기할 때 상태와 이벤트 큐를 함께 복원한다. 서로 다른 정책이 달라진 상태를 방문하는 것은 실제 정책 효과의 일부로 기록한다.
4. 언어 변형 조건에서는 구조화 상태가 동일한 지시 쌍으로 대상·수량·목표 파싱 차이를 먼저 평가한다. 지도만, 표현만, 둘 다 보류한 결과를 개별 보고한다.
5. 평가 데이터는 정책 수정에 사용하지 않는다. 개선판에는 새로운 별도 보류 집합을 준비한다. 실제 게임의 시나리오 목록, 계산 한도, random seed 값, RNG 분리 정책을 모두 기록한다.
6. 행동 예산 H, 추천 개수 k, 최대 호출/계산 예산, timeout/보류 처리 및 심각한 금지 행동의 기준을 각 팔에서 동일하게 둔다. 성능과 지연을 함께 기록한다. 실행 시뮬레이션이 느린 경우 단위 명령 검증은 경량 상태 모델을 사용할 수 있지만 최종 완주 판정은 실제 엔진에서 확인한다.

근거: 독립 환경 평가와 SPL https://arxiv.org/pdf/1807.06757 ; 순차적 정책 유도 분포 https://proceedings.mlr.press/v15/ross11a.html ; ALFWorld의 보류 환경 https://arxiv.org/pdf/2010.03768 ; 계획 검증 https://www.cs.cmu.edu/afs/cs/project/jair/pub/volume20/fox03a-html/node16.html

### 6.4 불확실성·통계 및 판정 계약

[설계안] 에피소드 i의 paired 차이를 계산한다. $B$는 기준, $A$는 후보 정책이다.

$$
D_i=T^{cap}_{i,A}-T^{cap}_{i,B},\quad \bar D=\frac1n\sum_iD_i.
$$

$$
\Delta SR=\frac1n\sum_i(S_{i,A}-S_{i,B}),\quad
\Delta P_F=P_{F,A}-P_{F,B}.
$$

$\bar D$의 단위는 step/episode이고 음수가 개선. $\Delta SR$과 $\Delta P_F$는 비율 차, 100을 곱하면 percentage points이다. Precision은 각 팔에서 해당 resample 전체의 분자·분모를 다시 합산한다. 결정 또는 한 세션의 여러 시도는 동일 시나리오·지도 또는 사용자의 관측에 종속되므로, 본 설계에서는 지도 계열과 그 내부 시나리오 쌍을 함께 재표집하는 군집 bootstrap으로 신뢰구간을 산출하는 것을 권장한다. 지도 수가 극히 적으면 지도 수준 일반화의 추론을 제한한다. 동일 참가자의 반복 미션은 참가자 군집으로 처리한다. 표본 수는 사전 파일럿에서 분산, 군집 내 상관, 최소 의미 효과를 얻은 뒤 검정력 기반으로 정한다. TAKT의 군집 내 상관 및 필요한 최소 표본 수 실측값: not found.

여러 분할과 팔의 비교를 시험 전에 주평가·보조평가로 나누며, 사후 임계값 조정과 성공 사례만의 분석을 피한다. 실제 인간 게임 실험의 무작위 배정 및 효과크기 보고 관행의 근거: https://grail.cs.washington.edu/wp-content/uploads/2015/08/orourke2014hsm.pdf . 순차 자료의 분포 차이에 대한 근거: https://proceedings.mlr.press/v15/ross11a.html

**제안 판정 계약(정량 마진은 사용자 승인 전 확정하지 않는다).**

- 엔진 계약에서 절대 금지된 행동이 표준 출력에 나타나면 개별 실패로 기록하고, 원인을 확인할 때까지 안전 필터의 채택을 보류한다. 완전한 규칙 접근이 가능하고 마스크와 실행 엔진이 일치하는 결정론적 테스트에서 이론상 invalid 0은 모델 불변식 검증 목표이다. 확률적 세계에서 실패율 0을 외부 문헌이 보증한 것은 아니다.
- 후보의 feasible precision이 기준보다 개선 또는 유지되어야 한다. 사전에 정한 의미 있는 개선폭 $\delta_P$를 기준과 비교한다. 실제 추천 커버리지 $C$도 기준 대비 사전 정한 허용 하락폭 내에 있어야 한다.
- 미션 완료율은 사전 정한 비열등 마진 $m_S$보다 나빠지지 않아야 한다. 보류 지도에서 $\bar D$는 음수(단계 수 감소)이고, 최소 의미 개선폭 $\delta_T$와 비교한다.
- 통계적 예시: $\mathrm{LCB}_{95\%}(\Delta SR)\ge -m_S$와 $\mathrm{UCB}_{95\%}(\bar D)<-\delta_T$를 함께 요구할 수 있다. $m_S$는 비율, $\delta_T$는 step 단위이다. 95%는 본 보고서의 예시 평가 설정이지 게임 분야의 강제 표준이나 검증된 최적값이 아니다. 마진과 신뢰 수준은 시험 전 동결한다.
- $P_F$ 개선이 오직 추천 거부/보류의 증가 또는 쉬운 시나리오 선택 때문이면 채택하지 않는다. 좋은 행동을 빠뜨리는 false negative, 반복 행동, 구문 오류와 물리 불가능을 분해한다.

**무엇이 방법을 반증하는가:** B2가 지도와 표현 모두 보류한 조건에서 B1보다 단계 수를 줄이지 못하고 완료율도 개선하지 못한다면 계획 비용 순위 모듈의 추가 가치 가설은 기각 또는 보류한다. B1이 B0와 비교해 유효 정밀도와 심각한 불가능 추천을 개선하지 않거나, 누락 규칙 때문에 유효 행동을 차단해 완료율을 악화시키면 마스크 구현 또는 규칙 모델의 가설이 깨진다. B2가 precision만 높이고 보류 증가·완료 단계 악화·실패 증가를 초래하면 전체 접근의 실용 가설을 채택하지 않는다. 신뢰구간이 넓어 사전 마진을 판단할 수 없으면 효과 없음이 아니라 증거 불충분으로 분류한다.

### 6.5 사람을 대상으로 하는 별도 무작위 비교

[설계안] 게임 내 도우미의 추천 효과는 자동 실행 성능과 별개이므로, 최소 다음 세 팔을 사용자 또는 독립 세션 단위로 무작위 배정한다. 반복 참여자의 학습/교차 오염을 고려해 사용자 단위 배정을 우선 검토한다.

- U0: 현재 게임 UI(무힌트 또는 기존 도움말), 두 경우 중 실제 운용 기준을 명시.
- U1: 정적인 미션 안내/현재 플레이어의 기본 추천 방식.
- U2: 맥락 기반 도우미(B2/B3) 추천, 실행은 사용자 선택.

주평가는 배정 기준(ITT: 배정된 팔로 분석)으로 완료율과 시도 수를 측정하고, 힌트를 채택한 사람만의 분석은 보조적으로 표시한다. 장르 경험·초기 숙련도·지도/미션 난이도를 기록하고 균형을 검사한다. 추천 빈도/언어/선택지 수 등 게임 설계값은 한 번에 하나씩 또는 사전 등록한 요인 실험으로 바꾼다. 후속 보류 미션의 무힌트 완주도 측정하여 즉각적인 편의와 도움 없는 학습 전이를 구분한다. 플레이어가 원치 않는 힌트를 거절하거나 숨길 수 있게 설계한다.

직접 반례가 되는 실제 무작위 실험: O’Rourke et al.(2014), ACM L@S, https://doi.org/10.1145/2556325.2566248 ; https://grail.cs.washington.edu/wp-content/uploads/2015/08/orourke2014hsm.pdf . 사용성 정의 및 인간-AI 가이드라인: https://www.iso.org/standard/63500.html ; https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/

U2가 자동 실행에서는 우수하지만 실제 사용자 실험에서 완료율, 시도 수, 포기율, 만족도 또는 무힌트 전이를 악화시키면 “도우미가 플레이를 향상한다”는 가설은 채택하지 않는다. 안내를 덜 방해하는 방식, 노출 조건, 사용자 선택권 등으로 수정하되 새 실험으로 검증한다.

## 7. 한계, 미확인 항목 및 구현 결정

- 프로젝트의 실제 게임 추천기 코드·운영 로그·미션 스키마·지도 파일을 독립적으로 열어 동작 검증한 것은 아니다. 위 정의 및 사례는 제안이다.
- 외부 벤치마크는 논문 원문·공식 저장소 및 재생 문서에 근거했다. 전체 데이터의 다운로드, 특정 공개 trajectory의 실제 재생 및 독립 성능 재현은 not found(미수행). ALFWorld-Para의 저장소 재조회와 라이선스 검증도 실패했다. O’Rourke 연구의 PDF 페이지 이미지는 조회 실패했지만 본문 결과 텍스트와 서지 정보를 확인했다.
- 외부 연구의 결과를 공장·물류 게임 추천 정밀도의 산업 표준으로 사용할 근거는 not found. 특히 특정 수치 합격선, 사람 성과의 예상 효과 크기, optimal k, 최적 힌트 빈도는 제안할 수는 있지만 현 단계에서 확정할 수 없다.
- 자체 실험은 단일 계약·유한 결정론적 그래프·완전 관측·동일 비용·무한정 안정적인 지도라는 매우 좁은 조건이다. BFS와 상태 전이 검사 코드가 같은 함수에 의존하므로 독립된 실제 게임 엔진을 이용한 검증이 아니다. 시험 지도는 공개된 예시이므로 향후 제품 평가의 비공개 holdout으로 재사용할 수 없다. 한국어 표현은 직접 만들었으나 언어 모델에 입력해 실행한 결과는 없다.
- 제품 평가에서 물리·물류 현실성 및 경제적 적합성은 별도 원장과 별도 실증이 필요하다. 미션 효율을 개선한다고 실제 공장의 성과가 개선된다는 증거는 not found.

따라서 이번 작업에서 직접 입증된 것은 작은 상태 공간에서 실행 가능성 검사와 목표 계획을 분리한 평가가 가능하다는 사실이다. 실제 제품에 유효한지는 사전 등록한 보류 시험과 플레이어 실험을 통과해야 한다.

## 8. 권고-근거 URL 대응표 (최종)

| ID | 구현/평가 권고 | 판정 | 직접 지지하는 원문 URL 및 적용 한계 |
|---|---|---|---|
| G105-R01 | 추천 관측 단위를 결정·후보·실행·에피소드로 분해하고 시점 정보를 동결 | 채택 권고 | https://arxiv.org/pdf/2010.03768 ; https://www.iso.org/standard/63500.html — 입력 관측과 사용 맥락 |
| G105-R02 | 정식 행동 스키마 및 게임 엔진 전제조건/상태 전이 검증 | 채택 권고 | https://aiinternational.org/Library/JAIR/Vol20/jair20-002.php ; https://www.cs.cmu.edu/afs/cs/project/jair/pub/volume20/fox03a-html/node16.html ; https://github.com/KCL-Planning/VAL — 규칙 모델이 엔진과 일치해야 함 |
| G105-R03 | 불가능한 행동을 확정 마스크, unknown 상태 및 보류는 별도 기록 | 채택 권고 | https://doi.org/10.32473/flairs.v35i.130584 ; https://proceedings.mlr.press/v205/ichter23a.html — 정책 마스크/affordance 근거이며 게임 수치 아님 |
| G105-R04 | 여러 목표 적합 행동을 정답 집합으로 두고 정확한 문자열 일치만으로 판정하지 않기 | 채택 권고 | https://aiinternational.org/Library/JAIR/Vol20/jair20-002.php ; https://arxiv.org/pdf/1807.06757 — 계획 타당성 및 경로 최적성에서 응용한 자체 정의 |
| G105-R05 | feasible-action precision, coverage, goal hit/recall 및 실패 사유를 함께 보고 | 채택 권고 | https://textworld.readthedocs.io/en/stable/textworld.html ; https://doi.org/10.32473/flairs.v35i.130584 ; https://aclanthology.org/2025.acl-long.1526/ — 상태 기반 명령/실패 피드백, G105 지표는 자체 정의 |
| G105-R06 | SR, 성공 조건부 단계 수, cap 평균, SPS를 함께 측정 | 채택 권고 | https://arxiv.org/pdf/1807.06757 ; https://www.iso.org/standard/63500.html — SPL의 단계 수 응용 및 사용 결과, 수치 마진은 not found |
| G105-R07 | 보류 지도와 보류 표현을 독립적으로 분할하고 교차 평가 | 채택 권고 | https://arxiv.org/pdf/2010.03768 ; https://openaccess.thecvf.com/content_CVPR_2020/html/Shridhar_ALFRED_A_Benchmark_for_Interpreting_Grounded_Instructions_for_Everyday_Tasks_CVPR_2020_paper.html ; https://arxiv.org/abs/2611.07599 — 마지막 자료는 사전출판 |
| G105-R08 | 공개 실행 재료 1차 ALFWorld/TextWorld, 표현과 궤적 ALFRED, 대화 TEACh | 채택 권고(라이선스 검토 및 실제 설치 시험 조건) | https://github.com/alfworld/alfworld ; https://github.com/microsoft/TextWorld ; https://github.com/askforalfred/alfred/tree/master/data ; https://github.com/askforalfred/alfred/tree/master/gen ; https://github.com/alexa/teach |
| G105-R09 | 고정 스냅샷 시험과 폐루프 실행을 병행하고 동일 상태·시드에서 B0/B1/B2 비교 | 채택 권고 | https://proceedings.mlr.press/v15/ross11a.html ; https://arxiv.org/pdf/2010.03768 ; https://proceedings.neurips.cc/paper/2023/hash/efb2072a358cefb75886a315a6fcf880-Abstract-Conference.html — 분포 변화 및 외부 계획 검증 |
| G105-R10 | 플레이어 무작위 대조, 무힌트 후속 시험, 완료율·시도·이탈·만족 동시 측정 | 필수 검증 권고 | https://doi.org/10.1145/2556325.2566248 ; https://grail.cs.washington.edu/wp-content/uploads/2015/08/orourke2014hsm.pdf ; https://www.iso.org/standard/63500.html — 힌트가 성과에 악영향인 사례 및 사용성 개념 |
| G105-R11 | 보류·수정·재검증 인터페이스와 실행 시점 상태 버전 검사 | 채택 권고 | https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/ ; https://aiinternational.org/Library/JAIR/Vol20/jair20-002.php — 인간-AI 상호작용 지침 및 상태 의존 규칙 |
| G105-R12 | 현실 보정값과 게임 설계값을 별도 출처로 관리하고 수치 채택은 실험 후 결정 | 채택 권고 | https://www.iso.org/standard/63500.html ; https://grail.cs.washington.edu/wp-content/uploads/2015/08/orourke2014hsm.pdf — 사용 결과 기반 설계. TAKT의 물리·경제 보정값 출처와 추천 최적 임계값: not found |
