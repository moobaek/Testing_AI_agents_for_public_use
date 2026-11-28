---
id: K101-webgpt-adjacent
question_id: K101
domain: knowledge-retrieval
source: webgpt-adjacent
title: 규칙이 읽을 수 있는 값과 실행에서 실제 읽은 값
origin: platform_all/factory_automation_mvp_web/claude/backward-graph-ontology-mapping-20261128.md — 선언과 판에서 활성화된 조건의 불일치
---
# K101 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 조건부 의존성과 관측된 실행 사실: 이웃 분야에서 가져올 설계와 검증 방법

조사일: 2026-11-29. 범위: 2021–2026년의 정책 엔진, 운영연구·제약 프로그래밍, 프로세스 마이닝, 과학 워크플로, 통계·경제학의 정책 평가, 다국어 정보 검색과 사실 검증, 최신 RDF 표준화. Deep Research 미사용. 일반 웹 검색과 원문·공식 문서 조회, 공개 코드 조회, Python 재현 실험을 수행했다.

선행 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/K101/webgpt.md (읽은 blob SHA: 779ae3cd301959ecf041a91d2ab832357bd40fa7)를 GitHub 플러그인으로 확인했다. 그 보고서의 RDF 1.1 named graph, PROV-O, n-ary relation, OWL의 열린 세계, SHACL, CWL, SKOS, FEVER/SciFact, 기본 SPARQL 합성 실험을 전제로 한다. 여기서는 해당 내용을 다시 서술하기보다 다른 분야에서 추가로 얻을 수 있는 증거와 반례를 중심으로 한다.

판정: **확립**은 표준의 규정·정리·해당 실험에서 확인한 결과, **실무 사례**는 구현이 공개된 패턴(산업 전체 채택률이 아님), **제안**은 K101에 이식할 설계 계약, **미확립/쟁점**은 일반화·효과 또는 의미론 선택이 남아 있는 경우다. **not found**는 조사 범위 내에 직접 근거를 찾지 못했음을 뜻한다. 2026년 초안과 정식 표준을 구별한다. 현재 제품의 실제 스키마 및 엔진 성능은 검사하지 않았다.

## 0. 요약

이웃 분야가 가장 강하게 뒷받침하는 개선은 **조건 자체의 진리와 실제 시스템이 반환한 값, 그 값을 사용한 조치의 실행 여부를 각각 저장하는 것**이다. 보안·기능 플래그에서는 실패 시 반환되는 기본값이 정상 평가값과 같을 수 있다. 그러므로 True/False/Unknown 셋만으로 표시하는 화면은 가능하더라도 원장에서는 평가 상태·평가 사유·반환값을 분리해야 한다. Cedar의 판단과 진단, OpenFeature의 value/reason/error code가 직접적인 선례다. https://docs.cedarpolicy.com/auth/authorization.html ; https://openfeature.dev/specification/sections/flag-evaluation/ ; https://openfeature.dev/specification/types/

프로세스 마이닝은 실제 이벤트 하나가 여러 객체(작지, 트럭, 설비 등)에 서로 다른 역할로 관계할 수 있다는 것을 보여준다. OCEL 2.0과 tEKG는 객체 역할 및 시간 변화에 대한 공개 구현·데이터를 제공한다. 그러나 이벤트의 부재로 조건이 거짓이었다고 증명하지는 못한다. https://www.ocel-standard.org/ ; https://arxiv.org/abs/2406.07596 ; https://zenodo.org/records/10824628

과학 계산에서는 Workflow Run RO-Crate가 계획과 실제 실행의 입력·산출물·코드를 함께 패키징하는 선례를 제공한다. 경제학/추천 시스템의 off-policy evaluation은 로그로 관측한 조치와 관측되지 않은 대안 효과의 경계를 설명한다. https://doi.org/10.1371/journal.pone.0309210 ; https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/33e75ff09dd601bbe69f351039152189-Abstract-round2.html

본 조사에서는 공개 기능 플래그 테스트의 정상 on/off, 관리상 disabled, 오류로 반환된 기본값을 원문에서 확인했다. 그리고 자체 합성 사례 9개·27개 결정-간선 쌍을 비교했다. 정적 조회의 micro precision은 14/27, 반환 Boolean만 보는 조회는 13/18, 평가 사유·버전·시간 한정 조회는 14/14였다. 이 숫자는 본 보고서의 재현 코드 결과이지 독립된 외부 검증 성능이 아니다. 실제 프로젝트의 다국어 연구 검색·제조 결정 그래프에 대한 독립 정답 평가의 개선 폭은 **not found**.

## 1. (a) 관측 단위: 결정, 반환, 실행, 효과를 분리

### 1.1 각 분야의 관측 대상과 K101 대응

| 이웃 분야 | 원래의 관측 단위 | K101 대응 및 주의점 | 근거 |
|---|---|---|---|
| 정책 엔진 | 요청 하나, 정책 묶음 판본, 결과 및 진단 | 결정 발생 ID, 규칙 판본, 판단 사유; Allow가 실행 성공이라는 뜻은 아님 | https://docs.cedarpolicy.com/auth/authorization.html ; https://www.openpolicyagent.org/docs/management-decision-logs |
| 기능 플래그 | flag key + 평가 context + 평가 호출 | gate 평가, 반환 Boolean, 오류, 기본값, variant; flag 관리 상태와 업무 조건을 구별 | https://openfeature.dev/specification/sections/flag-evaluation/ ; https://openfeature.dev/specification/types/ |
| 운영연구 | 의사결정변수의 값, 활성 제약, feasible solution | 후보 허용 조건과 실제 선택 기록; 최적화 변수의 가정값은 센서 관측이 아님 | https://developers.google.com/optimization/cp/channeling |
| 프로세스 마이닝 | timestamp가 있는 event, 관계한 객체와 역할 | 한 실행 사건을 작지·부품·트럭·공장 등과 연결하되 존재하지 않는 물리 lot ID를 만들어내지 않음 | https://www.ocel-standard.org/ |
| 과학 계산 | workflow run, action, input/output artifact | 판·정책·시드·실행 환경·결과·원문 해시를 함께 재현 가능하게 보존 | https://doi.org/10.1371/journal.pone.0309210 |
| 통계/경제학 | context, 실제 선택 action, reward, 선택 확률 | 선택하지 않은 대안은 결과 미관측; 대안 효과는 별도 실험 | https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/33e75ff09dd601bbe69f351039152189-Abstract-round2.html |
| 정보 검색/검증 | query–document qrel, claim–evidence–verdict | 두 독립 정답지 및 근거 가용 시점의 분리 | https://aclanthology.org/2023.tacl-1.63/ ; https://proceedings.neurips.cc/paper_files/paper/2023/hash/cd86a30526cd1aff61d6f89f107634e4-Abstract-Datasets_and_Benchmarks.html |

### 1.2 시간, 정보집합 및 수량

**제안 정의**: 결정 단위는 d=(run, decision occurrence, policy version, cutoff)이다. 같은 run이라도 결정 발생 순서가 다르면 다른 d다. 시간 t는 simulation tick 또는 초이며 동일 tick의 순번을 명시한다. wall-clock 수집 시각은 별도 축이다. 입력 i는 값, 단위, 대상, 현상 시점, 사용 가능 시점, 출처, 원시 데이터 식별자, 품질 상태를 갖는다. 시점 규칙은 다음과 같이 고정한다.

$$
I_d=\{i:t_{\mathrm{available}}(i)\le t_d,\ \mathrm{scope}(i)\sim d,\ \mathrm{valid}(i)=1\}.
$$

여기서 t_d는 결정 컷오프, scope는 실행·판본·대상 범위의 호환 관계이며 valid는 승인된 유효성 계약의 무차원 indicator다. 시계가 비교 불가능하거나 누락되면 적합하다고 가정하지 않는다. 수정된 과거 센서값은 원래 현상 시각이 오래되었더라도 당시 사용 가능했다는 증거가 없다면 사후 판정에만 넣는다. OPA의 결정·bundle revision·input 보존 및 AVeriTeC의 미래 문헌 누출 방지 사례에서 유도한 제안이지 해당 시스템의 동일한 시간 모델은 아니다. https://www.openpolicyagent.org/docs/management-decision-logs ; https://proceedings.neurips.cc/paper_files/paper/2023/hash/cd86a30526cd1aff61d6f89f107634e4-Abstract-Datasets_and_Benchmarks.html

결정의 출력은 다음 4개 축으로 정리한다.

| 필드 | 값의 예 | 분모/단위 |
|---|---|---|
| gateTruth | True/False/Unknown | 무차원, decision×gate@version |
| evaluationStatus / reason | OK, error, missing, stale, conflict, default, not evaluated 등 자체 분류 | 평가 시도 및 기대 gate 발생 수; 원 제공자의 원문 reason도 보존 |
| returnedValue | true/false/null 또는 기타 값 | 반환 호출당 1개, 설정 타입 및 단위 |
| observedAction | 선택, 요청, 시작, 끝, skip, 실패, 미관측 | 결정별 실행 event ID, 대상 객체, event 시각 |

이 4축은 자체 설계다. 특히 평가 엔진 오류는 관측된 오류 사건이며 조건 진리가 Unknown인 것과 동일한 종류의 사실이 아니다. 정상적인 false, 기본값 false, 실행하지 않았다는 명시적 skip, 아직 기록이 없다는 미관측은 동일 값으로 저장하지 않는다. 설계 근거: https://openfeature.dev/specification/types/ ; https://docs.cedarpolicy.com/auth/authorization.html ; https://www.ocel-standard.org/

### 1.3 관측된 실행과 원인 효과

결정 시점의 허용 후보 A(d), 선택 a_d, 실제 실행 x_d, 결과 y_d를 분리한다. 예를 들어 보정 설정이 허용되었지만 다른 후보가 선택되었을 수 있다. x_d가 관측되었다고 해서 효과가 검증되었다는 뜻도 아니다. 결정의 gate를 열어 놓은 것, 그 경로를 실제 사용한 것, 물리적으로 문제를 해결한 것, 비용까지 개선한 것은 네 개의 별도 평가 대상이다(프로젝트 적용 제안). 경제학적 반사실 평가의 근거: https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/33e75ff09dd601bbe69f351039152189-Abstract-round2.html

## 2. (b) 분야별 방법 및 의미론

### 2.1 정책-as-code: Cedar와 OPA

**확립(해당 언어의 규칙)**: Joseph W. Cutler, Craig Disselkoen, Aaron Eline 외 (2024), Cedar: A New Language for Expressive, Fast, Safe, and Analyzable Authorization, PACMPL/OOPSLA, DOI https://doi.org/10.1145/3649835 ; 저자 확장본 https://arxiv.org/abs/2403.04651 ; 발표 https://2024.splashcon.org/details/splash-2024-oopsla/25/Cedar-A-New-Language-for-Expressive-Fast-Safe-and-Analyzable-Authorization . Lean에 모델링하고 정책의 검증 및 논리 분석 가능성을 연구한다. 단, 저자들의 성능 비교가 제조 시뮬레이터에서 그대로 재현된다는 뜻은 아니다.

Cedar는 요청 (principal, action, resource, context)에 대해 개별 정책의 true/false/error 결과를 집계한다. 금지 정책이 허용 정책보다 우선하고, 허용 정책이 충족되지 않으면 기본 거부한다. 오류를 낸 정책은 판단에서 제외하지만 그 진단을 반환한다. 공식 알고리즘: https://docs.cedarpolicy.com/auth/authorization.html . 이를 단순화한 식은 다음과 같다.

$$
S_p(r)=\{p:\mathrm{effect}(p)=permit,\ \mathrm{eval}(p,r)=T\},\quad
S_f(r)=\{p:\mathrm{effect}(p)=forbid,\ \mathrm{eval}(p,r)=T\}.
$$

$$
\mathrm{Allow}(r)=\mathbf 1[|S_p(r)|>0\ \land\ |S_f(r)|=0],\qquad
E(r)=\{p:\mathrm{eval}(p,r)=error\}.
$$

r은 요청 인스턴스, p는 정책, 두 S 및 E는 정책 ID의 집합, |·|의 단위는 정책 개수다. Allow는 무차원 Boolean이다. 중요한 점은 E가 비어 있는지 여부와 최종 Allow가 별개라는 것이다. 예컨대 금지 정책 평가에 오류가 났더라도 다른 허용 정책이 충족되어 Allow가 나올 수 있는 이 언어의 의미론을 안전 인터록에 무조건 복사하면 안 된다.

**이식:** 결정 엔진의 gate 평가 결과를 정책 ID와 함께 보존하고 최종 조치 결과와 분리한다. 정책 v1→v2의 동치 여부를 유효한 입력 도메인 D에서 확인할 때,

$$
\exists x\in D:\pi_{v1}(x)\ne\pi_{v2}(x)
$$

의 만족 가능성을 검사해 반례를 만든다(제안; Cedar의 정책 논리 분석에서 영감을 받음). 조치 출력이 같더라도 활성 의존성 집합은 다를 수 있으므로 비교 목표가 설명 동치라면 출력 대신 A_v(x)도 비교한다. 범위 D의 타입/단위/입력 제한을 고정하지 않고 동치라고 선언하지 않는다.

**실무 사례:** OPA 공식 decision log에는 decision_id, trace_id, policy bundle revision, 질의, 입력, 반환 결과 등과 일부 마스킹·삭제 및 비결정적 builtin 캐시 관련 정보가 정의되어 있다. 이는 정책 변경 후 어떤 입력으로 어떤 판정을 내렸는지 재현하는 데 유용하다. https://www.openpolicyagent.org/docs/management-decision-logs . 다만 로그가 선택적으로 계측되거나 입력이 삭제된 경우 모든 사실을 복원할 수 있다는 의미는 아니다.

OPA REST API의 Data API에서는 undefined document에 대해 HTTP 200이더라도 result 필드가 빠질 수 있다. Compile API의 부분 평가에서는 알려지지 않은 입력을 지정할 수 있고 잔여 조건을 반환한다. https://www.openpolicyagent.org/docs/rest-api . 이를 K101에 일반화한 설계:

$$
\mathrm{residual}_e(z)=g_e(x_K,z),\quad z\in D_U,
$$

여기서 x_K는 현재 확정된 입력, z는 아직 관측되지 않은 입력 벡터, D_U는 가능한 값의 도메인이다. 잔여 조건이 모든 허용 z에서 참이면 확정 활성, 모든 허용 z에서 거짓이면 확정 비활성, 둘 다 가능한 경우에는 조건부 미확정으로 분류한다. 도메인이 비어 있거나 모델 오류라면 별도 오류로 보고한다. 이는 논리적 확정에 대한 **제안**이며 OPA의 undefined와 K101의 Unknown을 동일시하지 않는다. 운영자가 나중에 조건을 확인하면 잔여식을 재평가할 수 있다. 현재 제조 정책 전체에 대한 solver 적용 가능성과 실행 비용은 **not found**.

### 2.2 기능 플래그: false라는 같은 값이 전혀 다른 근거를 가질 수 있다

OpenFeature의 상세 평가 계약은 flag key, value와 함께 reason·variant·error code 등의 정보를 표현한다. 정상적으로 설정한 off 값과 오류 발생시 코드 기본값은 동일 Boolean이 될 수 있다. 메타데이터는 provider에 따라 완전하지 않을 수 있다. 공식 사양 https://openfeature.dev/specification/sections/flag-evaluation/ 및 유형 정의 https://openfeature.dev/specification/types/ ; 로그 hook https://openfeature.dev/specification/appendix-a/ .

| 상태 예 | 반환값 예 | K101 gateTruth | 무엇을 기록할 것인가 |
|---|---:|---|---|
| 정상 동적 조건 일치 | true | T | 규칙·입력·정상 평가 근거 |
| 정상 off 조건 | false | F | false 근거, 해당 버전 |
| 입력 누락 또는 오류, 기본값 false | false | U | error code, default=false, 실제 fallback 경로 |
| 오류, 기본값 true | true | U | error code, default=true, 해당 조치 실행 사실 |
| flag 관리자가 DISABLED로 설정 | 기본값일 수 있음 | 업무 의미에 따라 F 또는 U | 관리 상태와 업무 조건을 분리 |
| 평가 자체가 기록되지 않음 | 없음 | U | 미관측 사유, 계측 범위 |

이 표는 OpenFeature의 reason을 K101 정책에 적용한 설계이며 모든 provider가 같은 reason을 반환한다는 주장이 아니다. 특히 DEFAULT는 의도된 정상 정책일 수도 있으므로 무조건 오류라고 정하면 안 된다. STALE/CACHED/UNKNOWN에 대한 신뢰성 판정은 판본·유효기간·원본 계측 규칙을 추가로 요구한다. https://openfeature.dev/specification/types/

결정 실행의 안전 정책을 h라고 두면 다음을 구별한다.

$$
g_e(I_d)\in\{T,F,U\},\quad b_d=h(g_e(I_d),f_d,\mathrm{reason}_d).
$$

f_d는 정책상 fallback Boolean, b_d는 엔진에 실제 반환한 Boolean이다. b_d=T와 g_e=T는 서로 동치가 아닐 수 있다. 예컨대 U 상태에서 안전 우선으로 b_d=F를 반환하는 것은 실행 정책으로 가능하지만 연구 지식 그래프에서 g_e=F라고 선언할 근거가 되지 않는다. 안전 인터록의 구체 기본값은 이번 조사에서 결정하지 않는다.

### 2.3 운영연구·제약 프로그래밍: 반쪽 함의와 반대 방향을 구별

**확립(공식 구현 예시):** Google OR-Tools CP-SAT의 channeling 예제는 Boolean b가 참일 때만 제약 C를 강제하는 half-reification을 설명한다. https://developers.google.com/optimization/cp/channeling . b=0이면 C를 반드시 위반한다는 뜻은 아니다. 예제에서 정수 x,y의 범위는 각각 0..10, b는 x≥5라는 조건이고, b=T이면 y=10−x, 아니면 y=0이다. 문서에 제시된 11개 정수 해는 x의 각 값에 대응한다(물리 단위 없는 예제 수치, 제조 자료 아님).

$$
b\Rightarrow C(x),\qquad
b\Leftrightarrow C(x)\ \text{를 원할 때만}\ (b\Rightarrow C)\land(\neg b\Rightarrow\neg C).
$$

반대 방향도 필요하면 명시적으로 제약을 추가한다. 제약의 유형에 따라 solver 지원 범위가 다르므로 실제 구현 지원을 확인해야 한다. https://github.com/google/or-tools/blob/stable/ortools/sat/cp_model.h

**이식:** gate가 참일 때만 점수 항을 사용하는 관계와 해당 항이 0이 아닌 조건을 동일시하지 않는다. 값이 우연히 0인 활성 비용 항도 있을 수 있기 때문이다. 예컨대 특정 모드 m에서만 항 c(x)를 적용하는 목적 함수는 다음과 같이 설계할 수 있다.

$$
J(x,m)=J_0(x)+b_m c(x),\quad b_m\in\{0,1\}.
$$

J와 c는 같은 비용 단위(예: cost unit/decision), b_m은 무차원 indicator다. b_m=1은 항 적용을 의미하지만 최종 조치 채택이나 효과 크기를 증명하지 않는다. 미관측 모드는 최적화 문제 안에서 가능한 값을 찾을 수 있더라도 과거 실제 모드를 그 해로 덮어쓰지 않는다.

**제안:** 동일한 결정 당시 정보집합을 가진 시나리오 s,s'에서 정책이 아직 관측할 수 없는 미래값 때문에 서로 다른 행동을 선택하지 않게 하려면 다음 비예지성 검사를 한다.

$$
I_t(s)=I_t(s')\ \Longrightarrow\ a_t(s)=a_t(s')
$$

여기서 결정적 정책 또는 동일한 난수 상태·동점 규칙을 전제한다. 난수 상태가 다르면 행동의 정확한 동일성 대신 정책 분포나 지정 공통 난수를 비교한다. 위 검사는 본 보고서의 테스트 제안이며 CP-SAT 예제가 이 조건을 자동 보장하는 것이 아니다. 프로젝트 실제 정책에 대한 비예지성 검증 결과는 **not found**.

### 2.4 프로세스 마이닝: 객체 중심의 실행 로그와 시간 상태

**확립(공개 표준·연구):** OCEL 2.0은 사건 및 객체를 분리하고 이벤트-객체(E2O)와 객체-객체(O2O) 관계에 qualifier를 둔다. 객체 속성의 시간 변화도 지원한다. https://www.ocel-standard.org/ . OCEL 2.0 자료 목록 및 공개 사례: https://www.ocel-standard.org/event-logs/overview/

이를 요약한 수학적 구조(이 보고서의 기호)는 다음과 같다.

$$
L=(E,O,\tau,\alpha,R_{EO},R_{OO},H),
\quad R_{EO}\subseteq E\times O\times Q,\quad
R_{OO}\subseteq O\times O\times Q.
$$

E는 고유 사건 ID 집합, O는 객체 ID 집합, τ:E→Time은 사건의 시각, α:E→Activity는 활동 유형, Q는 역할의 집합, H는 객체 속성의 시각별 기록이다. 사건 수와 객체 수는 각각 |E|, |O| [개]다. 한 event가 n개 객체를 참조할 때 사건은 여전히 1개이고 관계는 n개다. 조립 생산량·운송 비용을 객체별로 집계할 때 사건 비용을 n배 계상하지 않도록 분배 계약을 따로 둔다(이식 제안).

Shahrzad Khayatbashi, Olaf Hartig, Amin Jalali, Transforming Object-Centric Event Logs to Temporal Event Knowledge Graphs, BPM 2024 Workshops, 2025년 Springer revised selected papers, pp. 300–313, https://doi.org/10.1007/978-3-031-78666-2_23 ; 2024년 확장본 https://arxiv.org/abs/2406.07596 . 이 연구는 OCEL 2.0에서 tEKG로 변환하며 객체 속성의 역사 보존을 다룬다. 공개 Neo4j dump는 세 도메인(logistics, order management, procure-to-payment)으로 제공되고 dump 버전은 5.12.0이다. https://zenodo.org/records/10824628

**실무 제안:** 한 트럭 운송 사건을 차량·운송 지시·하역 단위와 역할로 묶는 방식은 K101의 실행 사실과 직접 호환된다. 다만 내부 프로젝트 설명상 재고에는 입고 이후 lot identity가 없는 범위가 있으므로 가상의 physical lot lineage를 만들면 안 된다. 필요한 경우 수량 배분의 출처를 별도 추정 관계로 표기한다. 일반적인 객체 중심 표현의 근거는 OCEL이며 해당 내부 구현을 감사한 결과는 아니다. https://www.ocel-standard.org/

속성 이력을 질의할 때 유효 시각 t_valid와 조회자에게 알려진 시각 t_known를 둘 다 포함한 as-of 선택을 제안한다.

$$
h(o,k,t_d)=\mathrm{latest}_{t_{\rm valid}}\{(v,t_{\rm valid},t_{\rm known}):t_{\rm valid}\le t_d,\ t_{\rm known}\le t_d\}.
$$

o는 객체, k는 속성, v는 값(단위는 속성별), 시간은 명시적 시계 기준이다. 상충 기록의 latest 적용은 승인된 supersession 규칙을 전제로 하며 동률·권위 불일치시 Unknown으로 둔다. tEKG가 시간 이력의 중요성을 뒷받침하지만 이 이중 시점 규칙 전체를 논문에 귀속시키지는 않는다. https://arxiv.org/abs/2406.07596

**2026년 진전:** Berti, State-Aware Object-Centric Process Mining: Two Synthetic OCEL 2.0 Evaluation Logs, Zenodo, 2026-08-28, https://zenodo.org/records/22140119 . 공개 검색 메타데이터에서 재고 정책 상태 및 설비 운영·정비 상태의 합성 로그 두 개와 상태 표현식·상태 전이·KPI 평가 목적을 확인했다. 원문 상세 열기에는 실패했다. 실제 데이터의 사건 수·정답 파일·라이선스: **not found**(이번 확인 범위). 이 자료를 독립 gold라고 주장하지 않고 후속 수집 후보로만 분류한다.

**이식하지 않을 부분:** 발견된 directly-follows 관계는 실행 순서에 관한 요약이며, 잠재 정책 조건·허용·실제 입력 사용·원인 효과를 자동으로 알려준다는 근거는 **not found**. 먼저 원시 event와 gate 평가 로그가 필요하다.

### 2.5 과학 워크플로: 재실행 가능한 근거 꾸러미

Simone Leo, Michael R. Crusoe, Laura Rodríguez-Navas 외 (2024), Recording provenance of workflow runs with RO-Crate, PLOS ONE 19(9):e0309210, https://doi.org/10.1371/journal.pone.0309210 ; 공개 원문 https://pmc.ncbi.nlm.nih.gov/articles/PMC11386446/ . **확립(논문에 보고):** WRROC는 prospective 및 retrospective provenance를 패키징하는 여러 상세 수준의 프로파일을 정의했고 6개 워크플로 시스템과 1개 변환 도구에 구현을 보고했다. 디지털 이미지 분석 ML의 2개 적용 사례도 설명한다. 이 수치는 도구·사례의 개수이지 정확도 분모가 아니다.

프로파일(논문이 가리키는 고정 0.5 버전):
- Process Run Crate: https://w3id.org/ro/wfrun/process/0.5 ; https://doi.org/10.5281/zenodo.12158562
- Workflow Run Crate: https://w3id.org/ro/wfrun/workflow/0.5 ; https://doi.org/10.5281/zenodo.12159311
- Provenance Run Crate: https://w3id.org/ro/wfrun/provenance/0.5 ; https://doi.org/10.5281/zenodo.12160782
- 논문 동반 crate: https://doi.org/10.5281/zenodo.10368990 ; 작업 그룹 https://www.researchobject.org/workflow-run-crate/

**K101 제안:** 매 연구 판정에 원본 보고서와 원시 실행 산출물의 URL·hash, 정책 commit, 실행 환경, 입력 스냅숏, 결과 산출물, 독립 판정 기록의 묶음을 둔다. graph name은 버전/범위의 인덱스이고 crate는 다른 엔진이나 저장소에서 재실행하기 위한 배포 단위다. 모든 tick을 일괄 상세 기록할지, 결정·전이 시점만 기록할지는 비용 실측 후 판단한다. 명시된 이벤트가 없는 것만으로 '실행 안 됨'을 결론 내리지 않는다. 논문은 재현 가능한 패키지 패턴을 제공할 뿐 누락 없는 시뮬레이션 계측을 보장하지 않는다.

### 2.6 통계·경제학·ML: 관측되지 않은 조치와 반사실

Yuta Saito, Shunsuke Aihara, Megumi Matsutani, Yusuke Narita (2021), Open Bandit Dataset and Pipeline: Towards Realistic and Reproducible Off-Policy Evaluation, NeurIPS Datasets and Benchmarks, https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/33e75ff09dd601bbe69f351039152189-Abstract-round2.html . ZOZOTOWN에서 서로 다른 정책의 로그를 얻어 정책 평가 연구용 공개 자료를 제공했다. 프로젝트 README는 7일 수집, 세 캠페인, uniform random 및 Bernoulli Thompson Sampling 두 행동 정책을 설명한다. https://github.com/st-tech/zr-obp ; 소형판은 캠페인×정책 쌍당 10,000 records https://github.com/st-tech/zr-obp/blob/master/obd/README.md . 이 값은 실험 기간·캠페인·레코드의 개수이지 시뮬레이션 정확도가 아니다.

**표준적인 IPS 식(이식 설명):**

$$
\widehat V_{\mathrm{IPS}}(\pi)=\frac1n\sum_{i=1}^{n}\frac{\pi(a_i|x_i)}{\mu(a_i|x_i)}r_i .
$$

x_i는 결정 당시 context, a_i는 실제 선택한 행동, r_i는 관측 보상(예: 클릭 indicator, 또는 단위가 지정된 금액), μ는 로그 수집 행동 정책의 확률, π는 평가하려는 정책의 확률, n은 기록 개수다. V의 단위는 r의 단위이며 확률 및 가중치는 무차원이다. 일관된 action/reward 정의, 비교 가능한 분포, 필요한 support(π(a|x)>0이면 μ(a|x)>0), 정확한 propensity가 필요하다. 근거와 비교 실험: https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/33e75ff09dd601bbe69f351039152189-Abstract-round2.html ; https://github.com/st-tech/zr-obp .

**이식:** 후보, 실제 선택, 선택 확률 또는 결정적 선택 규칙, 결과를 별도 저장한다. 지원되지 않는 대안은 평가 불가로 남긴다. **이식 금지:** 추천 클릭의 one-step 보상 모델을 여러 트럭·재고·생산 병목·후속 의사결정이 연결되는 유한 지평 시뮬레이션의 전역 정책 비교에 그대로 사용하지 않는다. 결정적 정책이 선택하지 않는 행동에는 propensity가 0일 수 있으므로 IPS로 대안 효과를 복원할 수 없다. 해당 제조 전역 정책의 IPS 검증 성능은 **not found**. 프로젝트가 이미 사용하는 동일 seed의 명시적 대안 재실행은 별도 원장으로 보존할 것을 제안한다.

Wiebke Günther, Urmi Ninad, Jakob Runge (2023), Causal Discovery for time series from multiple datasets with latent contexts, UAI, PMLR 216:766–776, https://proceedings.mlr.press/v216/gunther23a.html . J-PCMCI+는 여러 시계열 자료에서 관측 및 잠재 context를 함께 고려하는 인과 그래프 발견법이며, 조건부 이론 결과 및 수치 실험을 제시한다. 이는 서로 다른 공장 판·시드에서 context를 명시해야 한다는 근거지만, 구조적 정책 의존성의 정답을 대체하지 못한다.

조건부 독립성은 예를 들어 $X\perp Y\mid Z$ 또는 적절히 정의된 분포에서 $P(X,Y|Z)=P(X|Z)P(Y|Z)$로 표현한다. X,Y,Z는 확률변수, P는 확률/분포다. 이 식은 관측 분포의 성질이지 어느 코드 gate가 true라는 뜻이 아니다. 특정 관계의 통계적 유의성, 활성 상태, 관측된 실행, 인과효과는 별도 relation type으로 둔다. J-PCMCI+의 특정 연구 실험 성능을 프로젝트의 활성 조회 정밀도로 옮길 근거는 **not found**.

### 2.7 최신 그래프 표준화: RDF 1.2 triple term은 주장과 단언의 차이를 명시

**진행 중인 표준화:** W3C RDF 1.2 Concepts, Candidate Recommendation Snapshot 2026-04-07, https://www.w3.org/TR/2026/CR-rdf12-concepts-20260407/ ; Candidate Recommendation Draft 2026-11-11, https://www.w3.org/TR/2026/CRD-rdf12-concepts-20261111/ ; 2026-11-16까지의 문서 이력 https://www.w3.org/standards/history/rdf12-concepts/ . 11월 19일 Primer 역시 Group Note Draft다. https://www.w3.org/TR/2026/DNOTE-rdf12-primer-20261119/ . 2026-11-29 현재 확인 자료 기준 정식 Recommendation과 구별한다.

새 추상 모델에서 triple term으로 명제를 표현하고 rdf:reifies로 별도 자원을 그 명제에 연결할 수 있다. 명제를 참조했다고 해서 그 명제를 그래프에서 단언한 것은 아니다. 동일 명제에 여러 reifier를 둘 수 있고, reifier가 실제 사건·진술·신념 등 무엇을 가리키는지는 추가 도메인 계약이 필요하다. https://www.w3.org/TR/2026/CRD-rdf12-concepts-20261111/

이 점은 K101의 named graph 구조를 보완한다. 다음은 실제 RDF 문법이 아닌 추상 표현(제안)이다.

~~~text
graph rule:v7       : relation edge7 describes dependency A -> B, with gate g
graph report:r12:v3 : claim c12 reifies proposition (A influences B)
graph review:j8    : judgment j8 about c12, verdict unresolved
graph run:42       : evaluation ev42 about g, result true, version v7
graph run:42       : execution event ex42 about edge7, trace evidence
~~~

명제 c12의 존재 때문에 A influences B를 단언하거나 실제 사용을 생성하지 않는다. 실행 보고서의 소유·버전·출처·시점은 각 그래프와 각 사건에 붙인다. 기존 RDF 1.1 n-ary/PROV 표현을 정본으로 계속 사용하고, 향후 RDF 1.2로 이중 내보내기를 시험하는 것이 이 보고서의 제안이다. 엔진별 RDF 1.2 지원 및 성능 이득의 검증은 **not found**. RDF 1.2 테스트 및 구현 보고서 후보: https://w3c.github.io/rdf-tests/rdf/rdf12/ ; https://w3c.github.io/rdf-tests/rdf/rdf12/reports/ .

## 3. (c) 공개 정량 근거와 전이 조건

| 자료, 연도/장소 | 보고 수치와 단위·분모 | 어떤 조건에서 쓸 수 있는가 | 원문 URL |
|---|---|---|---|
| OR-Tools channeling 공식 예제 | x,y 0..10 정수, 임계값 5, x별 11개 해 | 함의/반대 함의의 회귀 테스트; 물리 단위·성능 없음 | https://developers.google.com/optimization/cp/channeling |
| Saito 외, NeurIPS 2021 | 7일, 3 캠페인, 2 수집 정책; 소형판 10,000 records/캠페인×정책 | action/context/propensity 기록 구조; long-horizon 제조 정책 효과로 전용 불가 | https://github.com/st-tech/zr-obp ; https://github.com/st-tech/zr-obp/blob/master/obd/README.md |
| Zhang 외, TACL 2023 MIRACL | 18개 언어, 약 78,000 질의, 726,000 초과 relevance judgments | 각 언어 원어민 판정 기반 단일언어 질의–문헌 평가; 제조 및 교차언어는 따로 평가 | https://aclanthology.org/2023.tacl-1.63/ |
| Schlichtkrull, Guo, Vlachos, NeurIPS 2023 AVeriTeC | 4,568개 claim, 50개 fact-check 조직; verdict κ=0.619 | 원문 근거 및 시간 통제를 위한 주석 프로토콜; 제조 주장으로 숫자를 전이하지 않음 | https://proceedings.neurips.cc/paper_files/paper/2023/hash/cd86a30526cd1aff61d6f89f107634e4-Abstract-Datasets_and_Benchmarks.html |
| Knopp, Graves, OCEL Logistics 공개 사례 | 사건 35,761개, 객체 14,013개, 사건 유형 14, 객체 유형 7 | 합성 항만·운송 사례에서 역할 관계·시간 질의 검증; 차량 운영 최적화 정확도 아님 | https://www.ocel-standard.org/event-logs/simulations/logistics/ |
| Heinisch, OCEL Hinge Production | 약 3,850 사건, 약 23,700 객체, 사건 유형 11, 객체 유형 12 | 이상화 CPN 제조 사례의 사건–객체 연결; 실제 공장 물리 검증 불가 | https://www.ocel-standard.org/event-logs/simulations/hinge/ |
| Khayatbashi 외, BPM 2024/2025 | 공개 Neo4j dump 3개; 버전 5.12.0 | 이력 그래프 변환 예제; gate truth 정답은 별도 | https://zenodo.org/records/10824628 |
| Leo 외, PLOS ONE 2024 | 구현 WMS 6개, 변환 도구 1개, 적용 사례 2개 | 실행 재현 패키지 구현 선례; 제조 의존성 P/R 아님 | https://doi.org/10.1371/journal.pone.0309210 |
| Schlichtkrull 외, FEVER Workshop 2024 | 21 제출 중 18이 baseline 초과; 최고 AVeriTeC score 63% | 해당 과제에서 verdict 및 증거 품질 기준을 함께 만족한 claim의 비율; active-edge precision 아님 | https://aclanthology.org/2024.fever-1.1/ |
| Berti, Zenodo 2026 | 합성 상태 로그 2개(검색 메타데이터만 확인) | 재고 및 정비 상태 테스트 후보; 원시 row 수/독립 gold/라이선스 not found | https://zenodo.org/records/22140119 |
| K101 실제 프로젝트 | graph query latency(ms/query), 계측 비용(ms/decision), 저장량(bytes/event), 활성 검색 P/R(%), 한영 교차 검색 성능 | 같은 데이터·판본·하드웨어·질의 분모에서 직접 측정해야 함 | not found |

수치 범위를 하나의 통합 benchmark처럼 비교하지 않는다. 0.619는 판정 일치도, 63%는 공동 검증 과제의 점수, 35,761은 이벤트 수다. 물리량의 단위 또는 정밀도의 분모가 서로 다르다. 별도 조건에서의 P/R 개선 폭, 제조 운영 원장의 저장 및 처리 시간 범위, RDF 1.1 대비 1.2의 성능 우위는 **not found**. 합성 검사 결과는 §6에 분리한다.

## 4. 다국어 검색과 연구 근거 평가에 대한 최근 동향

Xinyu Zhang, Nandan Thakur, Odunayo Ogundepo, Ehsan Kamalloo, David Alfonso-Hermelo, Xiaoguang Li, Qun Liu, Mehdi Rezagholizadeh, Jimmy Lin (2023), MIRACL: A Multilingual Retrieval Dataset Covering 18 Diverse Languages, Transactions of the Association for Computational Linguistics 11:1114–1131, https://aclanthology.org/2023.tacl-1.63/ . 한국어 쿼리와 qrels 파일이 실제 공개 디렉터리에 있다. https://huggingface.co/datasets/miracl/miracl/tree/main/miracl-v1.0-ko . 공개 데이터 카드 Apache-2.0 표시; 위키피디아 원문에 관한 재사용 조건은 별도 확인해야 한다. 영문 코퍼스 https://huggingface.co/datasets/miracl/miracl/tree/main ; 코퍼스 https://huggingface.co/datasets/miracl/miracl-corpus .

**이식:** 한영 원어민 또는 분야 전문가가 query–doc@version을 독립 판정하고 표제어 개정 전후를 query family로 묶는다. 한국어→한국어, 영어→영어, 한국어→영어, 영어→한국어 네 방향의 P@K 및 Recall@K를 각각 보고한다. 번역만 한 동일 질의나 같은 문헌의 개정판이 train/test 양쪽으로 나뉘지 않게 한다. MIRACL은 본래 same-language retrieval 과제이므로 한영 교차언어·기술 용어의 정답을 제공한다는 주장은 금지한다.

Michael Schlichtkrull, Zhijiang Guo, Andreas Vlachos (2023), AVeriTeC: A Dataset for Real-world Claim Verification with Evidence from the Web, NeurIPS Datasets and Benchmarks, https://proceedings.neurips.cc/paper_files/paper/2023/hash/cd86a30526cd1aff61d6f89f107634e4-Abstract-Datasets_and_Benchmarks.html . 출처에 대한 질문–답과 판정 설명을 주석화하여 근거 부족 및 시간 누출을 줄이는 방법을 제시했다. 2024 과제에서는 Supported, Refuted, Not Enough Evidence, Conflicting Evidence/Cherry-picking을 구분했다. https://fever.ai/2024/task.html ; Michael Schlichtkrull, Yulong Chen 외, The Automated Verification of Textual Claims (AVeriTeC) Shared Task, FEVER 2024, https://aclanthology.org/2024.fever-1.1/ .

**이식:** 연구 주장마다 아래를 독립적으로 정답지에 둔다. 예를 들어 '특정 판·설정에서 비용이 감소했다'는 주장에 출처 URL만 맞아도 충분하다고 하지 않고, 비교 기준·모집단·시드·단위·분모 및 결과 표를 모두 연결해야 한다. claim의 과거 시점 답변과 최신 재평가를 분리한다.

$$
S_{\mathrm{joint}}=\frac1N\sum_{i=1}^{N}\mathbf 1[\widehat v_i=v_i]\mathbf 1[M(\widehat E_i,E_i)\ge\theta].
$$

N은 평가 claim 수, v_i는 독립 판정 verdict, E_i는 독립 정답 근거 집합, hat은 예측, M은 미리 고정한 근거 품질 함수, θ는 그 무차원 기준이다. 이는 AVeriTeC의 공동 평가 아이디어를 단순화한 K101용 정의다(공식 scoring의 세부 구현을 동일하게 재현한 것은 아님). 근거 P/R과 verdict accuracy를 공동 지표와 별도 보고한다. 합의에 필요한 완전 근거 집합이 복수일 때 어느 정답 대안을 선택해도 정당한지 규정한다. AVeriTeC 원문 코드·데이터 라이선스 CC BY-NC 4.0: https://github.com/MichSchli/AVeriTeC ; 상업적 라이브러리에 통합하기 전 별도 허용 조건 확인 필요.

판정자 일치도는 Cohen κ의 통상 정의 $\kappa=(p_o-p_e)/(1-p_e)$로 나타낼 수 있다. p_o는 독립 판정자 간 실제 일치 비율, p_e는 각 범주 주변분포로 계산한 우연 일치 기대 비율, 모두 무차원이다. AVeriTeC의 κ=0.619는 그 데이터셋의 verdict 판정 결과이며 우리 시스템의 허용 기준이 아니다. https://proceedings.neurips.cc/paper_files/paper/2023/hash/cd86a30526cd1aff61d6f89f107634e4-Abstract-Datasets_and_Benchmarks.html

## 5. (d) 공개 검증 자료: gate 켜짐·꺼짐·미관측

### 5.1 직접 확인한 공개 fixture 및 접근 조건

| 자료 | 확인한 검증 단위 | 접근 및 이용 조건 | K101에서 직접 검증되지 않는 것 |
|---|---|---|---|
| flagd-testbed evaluation.feature | 정상 Boolean true/false 및 null-default에서 fallback true/false + 오류 | 공개 GitHub 원문; 해당 repository의 별도 라이선스 표시 확인 not found, 복제/배포 전 확인 | 미관측 gate 진리, RDF 조회 gold |
| flagd-testbed disabled.feature | 같은 key가 selector별 disabled/정상 static으로 해석되는 사례 | 공개 GitHub 원문, 파일 blob SHA 아래 참조 | disabled가 항상 false인 보편 규칙 |
| Cedar integration tests | 요청과 기대 Allow/Deny, determining policy IDs, 오류 정책 IDs | Apache-2.0, 공개 수작업·fuzz 생성 corpus | 제조 행동 실행 및 시간 조건 독립 gold |
| OPA REST API | 상수 true/false, undefined, unknowns 잔여 조건 | 공식 공개 문서; 예제 읽기 가능, 코드 재배포 조건은 별도 확인 | 로그 유실 또는 물리적 실제 사용 |
| OR-Tools channeling example | true/false 함의 예제와 11개 해 | 예제 코드 Apache-2.0 표시 | 미관측 조건 truth; 이는 solver의 가능한 해 |
| OCEL Logistics, Hinge | CPN 실행 로그, 사건-객체 역할, 객체 상태 | 공개 소개 및 데이터 링크; 해당 원본 데이터 레코드의 라이선스 이번 확인 범위 not found | 독립 gate on/off/unknown qrels |
| tEKG dump | 물류·주문·조달 그래프 | 공개 다운로드, CC BY 4.0, 저자 출처 표시 | 데이터 누락 및 gate truth 정답 |
| WRROC | 실행 패키지/프로파일, 동반 crate | 공개 논문 CC BY; 각 artifact의 조건은 해당 레코드 참조 | 조건 활성 조회 gold |
| MIRACL | ko/en topics 및 qrels | 데이터 카드 Apache-2.0; 원문 권리 별도 | 양방향 cross-language 기술문헌 및 gate |
| AVeriTeC | claim, evidence QA, verdict | 공개 repo CC BY-NC 4.0 | 제조 수치·조건 및 실행 trace |

URL:
- https://github.com/open-feature/flagd-testbed ; https://github.com/open-feature/flagd-testbed/blob/main/gherkin/evaluation.feature ; https://github.com/open-feature/flagd-testbed/blob/main/gherkin/disabled.feature
- https://github.com/cedar-policy/cedar-integration-tests
- https://www.openpolicyagent.org/docs/rest-api ; https://developers.google.com/optimization/cp/channeling
- https://www.ocel-standard.org/event-logs/simulations/logistics/ ; https://www.ocel-standard.org/event-logs/simulations/hinge/ ; https://zenodo.org/records/10824628
- https://doi.org/10.1371/journal.pone.0309210 ; https://doi.org/10.5281/zenodo.10368990
- https://huggingface.co/datasets/miracl/miracl/tree/main/miracl-v1.0-ko ; https://huggingface.co/datasets/miracl/miracl/tree/main ; https://github.com/MichSchli/AVeriTeC

**중요한 제한:** 독립 심사자가 K101과 같은 질문(버전별 named graph의 활성 의존성)을 판정하고, enabled·disabled·unobserved 모두의 정답을 제공하는 단일 공개 benchmark는 **not found**. 공개 자료는 구성요소별 conformance test이며 아래 K101 파생 실험과 구별한다. 외부 공개 테스트 suite를 실제 실행하지는 않았다.

### 5.2 공개 원문에서 확인한 구체 fixture

flagd-testbed의 두 파일을 GitHub 플러그인으로 원문 확인했다. 읽은 blob SHA는 evaluation.feature=04cac474a707d7e8e36016c691aa4be256c0a82d, disabled.feature=926238f6472362d13036279fc19d6a84f8fc435d이다. 브랜치 main의 변경 가능성 때문에 재검증시 blob SHA도 함께 고정할 것을 제안한다. 아래는 원문 내용을 요약한 표이며 테스트 코드의 재배포가 아니다.

| 공개 입력 key / 조건 | 호출 기본값 | 기대 반환 | 기대 사유/오류 | K101 이식 |
|---|---:|---:|---|---|
| boolean-flag | false | true | 원문 해당 정상 평가 예제 | 정상 활성 |
| boolean-zero-flag | true | false | 원문 해당 정상 평가 예제 | 정상 비활성 |
| cross-flagset-flag, selector flags/allFlags.json | false | false | DISABLED | 관리 상태의 off 및 scope 확인 |
| 같은 cross-flagset-flag, selector rawflags/selector-flags.json | false | true | STATIC | scope에 따라 활성 |
| null-default-flag | true | true | ERROR, FLAG_NOT_FOUND (해당 테스트 모드) | 반환 true지만 gate 확정 불가 |
| null-default-flag | false | false | ERROR, FLAG_NOT_FOUND (해당 테스트 모드) | 반환 false지만 gate 확정 불가 |

출처 https://github.com/open-feature/flagd-testbed/blob/main/gherkin/evaluation.feature ; https://github.com/open-feature/flagd-testbed/blob/main/gherkin/disabled.feature . evaluation.feature에는 다른 실행 경로에서 DEFAULT를 기대하는 경우도 있어서 테스트 tag/SDK/provider 설정을 고정해야 한다. 원문 사례의 ERROR는 평가 오류가 실제로 관측된 경우다. 이를 단순 로그 누락과 동일한 사실로 분류하지 않고 조건 진리만 U로 분류한다.

OPA Compile API 공개 예제에는 1>0의 항상 참, 1<0의 항상 거짓, unknowns=["input"]일 때 input.x>0의 잔여식이 있다. unknowns=[]로 지정했을 때 같은 입력 참조가 false/undefined로 처리되는 사례도 있다. https://www.openpolicyagent.org/docs/rest-api . 미관측 입력을 어느 집합에 선언했는지에 따라 의미가 달라짐을 검증할 수 있다.

Cedar integration tests의 공개 README는 각 요청의 decision, reason(결정 정책), errors(오류 정책)를 기대값에 포함하고 수작업 및 fuzz 생성 테스트를 제공한다고 설명한다. corpus 생성에 6시간 coverage-guided fuzzing을 이용한다는 설명은 검사 방법이며 최소 충분한 테스트 시간의 보장이 아니다. https://github.com/cedar-policy/cedar-integration-tests . 이를 K101에서는 실제 결과값 뿐 아니라 설명 ID와 오류 ID까지 gold에 넣는 패턴으로 이식한다. 개별 Cedar fixture의 3상태 원문 실행은 하지 않았다.

## 6. (e) 재현 가능한 비교: Boolean 반환값만 보면 얼마나 틀리는가?

### 6.1 설계 및 독립성의 한계

선행 보고서의 SPARQL 실행 실험과 별도로, OpenFeature 및 Cedar의 진단 분리, OPA bundle revision, 시간 이력의 아이디어를 반영한 합성 시험을 설계했다. 원문을 복제한 것이 아닌 아래 자체 생성 데이터다. 출처: https://openfeature.dev/specification/sections/flag-evaluation/ ; https://docs.cedarpolicy.com/auth/authorization.html ; https://www.openpolicyagent.org/docs/management-decision-logs ; https://arxiv.org/abs/2406.07596 .

각 결정에는 base(항상), fast(G=T), fallback(G=F)의 세 후보 의존성이 있다. 여기서 fallback은 **명시적 G=F에서 허용되는 규칙상 간선의 이름**이며, 오류시 기본값으로 실행되는 실제 시스템 fallback과 반드시 같은 의미가 아니다. gate U일 때 두 조건부 간선 모두 확인 활성 집합에 넣지 않는다. 전체 후보는 결정별 세 개의 (decision, edge@version) 쌍이다. 관측의 version과 available tick을 해당 결정의 policy version 및 컷오프(10 tick)와 비교한다. 이 10은 임의의 예시 단위이며 실제 프로젝트 tick 길이와 무관하다.

| 결정 | 버전 | 평가 기록 (version, available tick, value, status) | 손으로 지정한 확인 활성 gold | 실제 사용(합성 trace) | 주의점 |
|---|---:|---|---|---|---|
| d1 | 1 | (1,9,T,OK) | base, fast | base, fast | 정상 on |
| d2 | 1 | (1,9,F,OK) | base, fallback | base, fallback | 정상 off |
| d3 | 1 | 없음 | base | base | 미관측 |
| d4 | 1 | (1,9,T,ERROR) | base | base, fast | 오류 기본값으로 실제 사용 |
| h1 | 2 | (2,9,T,OK) | base, fast | base | 활성이나 사용되지 않음 |
| h2 | 2 | (2,8,F,OK); (1,9,T,OK) | base, fallback | base, fallback | 다른 판본의 더 최신 로그 |
| h3 | 2 | (2,11,T,OK) | base | base | 결정 이후 기록 |
| h4 | 2 | (2,8,T,OK); (2,9,F,OK) | base | base | supersession 없는 상충 |
| h5 | 2 | (2,9,F,OK) | base, fallback | base, fast | 선언과 실제 사용의 불일치 |

개발 d1~d4, 보류 h1~h5로 분리했다. 보류는 다른 정책 버전과 새로운 오류 종류를 포함하지만 실제 독립 표본도 아니고 제3자 판정도 아니다. 동일 보고서 작성자가 설계와 gold를 모두 만들었으며 사전등록된 시간 순서의 독립 테스트가 아니다. 실제 프로젝트의 code/trace와 독립 심사자 평가는 수행하지 않았다.

비교군:
- B0: 버전별 후보 구조만 보고 모든 간선을 활성으로 반환.
- Bval: 동일 결정 ID 범위 내 가장 최근 반환 Boolean만 사용(판본·컷오프·사유 무시); 기록이 없으면 false를 기본값으로 사용.
- Bqual: 해당 판본·컷오프·정상 status인 평가만 확인한다. 승인된 수정 규칙을 가정하지 않았으므로 서로 다른 값이 남으면 미확정. 확인 활성 집합과 관측 사용 집합은 별도 출력한다.

Bval은 현재 제품 구현이라는 뜻이 아니라 나쁜 경우와 정상 사례의 차이를 보기 위해 만든 약한 기준이다. 모든 조건을 동일하게 구현한 원시 로그 직접 조회(Bcode)와 Bqual은 본질적으로 동치일 수 있으며 그래프 저장의 정확도 우위를 이 실험으로 입증할 수 없다.

### 6.2 실행 코드(표준 라이브러리 Python 3)

이 코드를 그대로 파일로 저장하여 실행하면 된다. 입력과 gold는 별도 자료 구조에 명시되어 있다. 외부 패키지나 API가 필요 없다. 실제 SPARQL/OPA/Cedar/flagd를 실행하는 것이 아니라 한정 평가 계약의 참조 구현을 실행한 것이다.

~~~python
from collections import Counter

# id, version, list of (version, available tick, returned bool, reason), actual used
cases = [
    ('d1',1,[(1,9,True,'OK')],{'base','fast'}),
    ('d2',1,[(1,9,False,'OK')],{'base','fallback'}),
    ('d3',1,[],{'base'}),
    ('d4',1,[(1,9,True,'ERROR')],{'base','fast'}),
    ('h1',2,[(2,9,True,'OK')],{'base'}),
    ('h2',2,[(2,8,False,'OK'),(1,9,True,'OK')],{'base','fallback'}),
    ('h3',2,[(2,11,True,'OK')],{'base'}),
    ('h4',2,[(2,8,True,'OK'),(2,9,False,'OK')],{'base'}),
    ('h5',2,[(2,9,False,'OK')],{'base','fast'})
]
gold = {
    'd1':{'base','fast'}, 'd2':{'base','fallback'},
    'd3':{'base'}, 'd4':{'base'},
    'h1':{'base','fast'}, 'h2':{'base','fallback'},
    'h3':{'base'}, 'h4':{'base'}, 'h5':{'base','fallback'}
}
E = {'base','fast','fallback'}

def edges(v):
    return {'base'} | (
        {'fast'} if v is True else
        {'fallback'} if v is False else set()
    )

def bval(rows):
    v = max(enumerate(rows),
            key=lambda z:(z[1][1],z[0]))[1][2] if rows else False
    return edges(v)

def bqual(v, rows):
    vals = {x[2] for x in rows
            if x[0] == v and x[1] <= 10 and x[3] == 'OK'}
    return edges(next(iter(vals)) if len(vals) == 1 else None)

for prefix in ['d','h','']:
    for name in ['B0','Bval','Bqual']:
        c = Counter()
        for ident,v,rows,used in cases:
            if not ident.startswith(prefix):
                continue
            p = E if name=='B0' else bval(rows) if name=='Bval' else bqual(v,rows)
            g = gold[ident]
            c.update(tp=len(p&g), fp=len(p-g), fn=len(g-p))
            if name=='Bqual':
                assert p==g
        t,f,n = c['tp'],c['fp'],c['fn']
        print(prefix or 'all',name,t,f,n,t/(t+f),t/(t+n))

for ident,v,rows,used in cases:
    p=bqual(v,rows)
    print(ident, sorted(p), sorted(used-p), sorted(p-used))
~~~

実際の graph store では rule graph/version と observed graph/run のレジストリを decision occurrence ID から固定し、上記と同等の条件で join する。例えば version が違う記録は事前に捨てるのではなく監査用に保存し、当該 active query では対象外とする。エラー行は raw trace に残す。参照実装は per gate の時刻を固定した単純化であり、複合条件、権威の違い、明示訂正、時計順序、重複 ID、ログ完全性の一般問題は解いていない。

### 6.3 指標と実行結果

gold A_dと予測 B_dは確認された active dependency ID 集合である。

$$
TP=\sum_d|A_d\cap B_d|,\quad
FP=\sum_d|B_d\setminus A_d|,\quad
FN=\sum_d|A_d\setminus B_d|.
$$

$$
P=\frac{TP}{TP+FP},\qquad R=\frac{TP}{TP+FN},\qquad
F_1=\frac{2TP}{2TP+FP+FN}.
$$

TP/FP/FNの単位は決定×版付き간선の対の個数、P/R/F1は無次元で100倍すると百分率になる。gold が確認できない条件を確定活性と返した場合は **確認活性検索契約の FP** とするが、現実に偽だったと見なすわけではない。分母0の扱いは実運用では undefined とし対象件数を別報告する。情報検索の独立関連判定の近年の先例 https://aclanthology.org/2023.tacl-1.63/ 。

Pythonで実行した値（自己作成 fixture、本報告書のコードが出典）:

| 分割 | 方法 | TP | FP | FN | Precision | Recall | F1 |
|---|---|---:|---:|---:|---:|---:|---:|
| 開発4決定 | B0 | 6 | 6 | 0 | 6/12=50.00% | 6/6=100% | 66.67% |
| 開発4決定 | Bval | 6 | 2 | 0 | 6/8=75.00% | 6/6=100% | 85.71% |
| 開発4決定 | Bqual | 6 | 0 | 0 | 6/6=100% | 6/6=100% | 100% |
| 保留5決定 | B0 | 8 | 7 | 0 | 8/15=53.33% | 8/8=100% | 69.57% |
| 保留5決定 | Bval | 7 | 3 | 1 | 7/10=70.00% | 7/8=87.50% | 77.78% |
| 保留5決定 | Bqual | 8 | 0 | 0 | 8/8=100% | 8/8=100% | 100% |
| 全体micro | B0 | 14 | 13 | 0 | 14/27=51.85% | 14/14=100% | 68.29% |
| 全体micro | Bval | 13 | 5 | 1 | 13/18=72.22% | 13/14=92.86% | 81.25% |
| 全体micro | Bqual | 14 | 0 | 0 | 14/14=100% | 14/14=100% | 100% |

全27候補のうち確定活性14、確定非活性5、未知8(4決定×2간선)である。未知8のうちB0は8、Bvalは4、Bqualは0を活性として返した。従って未知過剰確定率は8/8、4/8、0/8。それらは真偽が未確定の候補に対する率である。確認活性に対する100%を潜在的実在活性全体の100% recallと読んではならない。仮に4件の未知決定の真のGが必ず Booleanで、各々に実在活性が1件ずつあると仮定すると真の活性は18件となり、Bqualの実在活性 recallは14/18=77.78%になる。この仮定は未知の理由が本当に Boolean 評価可能なときのみ成立する感度計算であり、実測ではない。

実際に得た使用差分（省略せず9件）:

~~~text
d1 ['base', 'fast'] [] []
d2 ['base', 'fallback'] [] []
d3 ['base'] [] []
d4 ['base'] ['fast'] []
h1 ['base', 'fast'] [] ['fast']
h2 ['base', 'fallback'] [] []
h3 ['base'] [] []
h4 ['base'] [] []
h5 ['base', 'fallback'] ['fast'] ['fallback']
~~~

各行は id, 確認活性, used-active, active-used である。d4では gate 未確定のまま fast が使用され、h5では確定非活性 fast が使用され、h1では活性 fast が使用されていない。実際の不一致をグラフの整合化で削除してはならない。なお、この fixture の used は完全な合成リストだが、実運用の used-active/active-used は trace の観測範囲に依存する。使用されなかった事実を立証するには別途完全性契約又は明示 skip が要る。

### 6.4 独立比較の計画と反証条件

**提案:** 実運用で B_prod（現行実装）、Bcode（raw policy/logから同じ意味契約を評価）、Bqual（graphの版・時点・理由を用いる）を比較する。B0/Bvalより Bcode/B_prod が主要基準である。同じ入力・同じ情報利用可能時点・同じ観測完全性を保証する。別の評価者2人以上が予測結果を見ず、原始コード・ログ・論文をもとに gold を作り、不一致は第3者が裁定する。人数は提案であって最適人数の実証ではない。

分割は同一シナリオと近接政策・同一報告書の翻訳や版をまとめ、別版・別板・別用語を含む保留組を作る。評価単位ごとに次の3種類の gold を凍結する。

| gold | 対象単位 | 誤差/欠損の扱い |
|---|---|---|
| active dependency | decision occurrence × edge@version × cutoff | T/F/Uと理由、実行状態は別列 |
| query–document | query@language × report@version | relevant/not relevant/unjudged、翻訳群 ID |
| claim–evidence | claim@version × source span/set | 支持/反証/不足/相反、単位・分母・公開時点 |

外部先例: https://github.com/cedar-policy/cedar-integration-tests ; https://aclanthology.org/2023.tacl-1.63/ ; https://aclanthology.org/2024.fever-1.1/ . 保留組の micro P/R/F1、Unknownを誤って確定した比率、gold unknownへの正答率、観測使用の P/R、根拠集合同定率、言語別 P/R を出す。時間・容量も ms/query、bytes/decision、ms/decision として実測する。全 query をまとめた点推定だけでなく、同一 run の多数간선を独立と扱わないよう run/板/政策 family で対にした再標本化などを事前に規定する。ここで具体許容値を決める実証は **not found**。

以下は明示的な反証契約であり、採用基準の候補である。

- 意味論の反証: dの cutoff より後のログ、別版の同じ key、エラー時返却値だけで T/F を確定する、または実際の違反 trace を削除する場合、意味契約不適合。
- 説明性能の反証: 主要基準 Bcode/B_prod に比べ独立保留の P/R が実質改善せず、graphの追加コストが予算を超える場合、グラフによる活性検索の増分価値は支持されない。出典整理だけへの限定採用は可能。
- 再現率の反証: Unknownとして除外するだけで見かけのprecisionを上げ、確認活性又は独立に確認できる真の活性のrecallを許容下限未満にする場合は不採用。
- 政策意味の反証: 同一情報集合同一乱数状態で異なる未来の観測に依存して過去の判定が変わる場合、時点契約を修正する。
- 観測完全性の反証: gateの評価記録と実際の使用を別々に監査できない場合、確定判定の範囲を縮小し、未観測を明示する。
- 介入主張の反証: 観測された依存性から予測した効果が同一条件の対照実行で再現しない場合、その効果主張の採用を保留する。観測実行という事実は消さない。

## 7. 実装優先順・限界

1. 既存 TBox/RBox/ABox および RDF 1.1 関係資源を維持し、gateEvaluationの値・reason・error・default・authority・版・availableAt、実際の実行 event ID を区別する。
2. 結果の Booleanのみで関係を色付けする実装を禁止し、正常評価・未確定・評価エラー・未観測・scope不一致の理由を説明に残す。残余条件を表示できる場合は未観測入力を明示する。
3. OCEL型の event/object/role と時刻別履歴を使い、シミュレーションが実際に保持する識別子だけを関係づける。出典と hash の実行再現パッケージを併用する。
4. 独立 qrels と claim–evidence gold を作り、時点と文献版の固定を義務化する。gate試験は公開 fixtureから派生した小試験の後に実機保留を行う。
5. RDF 1.2 は候補技術として draft を固定し、既存データの意味を保った往復変換と query の一致を確認する。直ちに正本形式に変更しない。

未実施/制約: 実プロジェクトコード及び独立審査者の gold 未取得、外部 suite の実行・OCEL/Neo4j dump のダウンロード再生未実施、Cedar の詳細性能表は原著の全文を確認できず数値引用を避けた。2026 state-aware OCEL は公開メタデータを確認したが詳細ページの再取得が失敗した。外部の gate enabled/disabled/unobserved を全て含む同型 gold は not found。合成9決定の Python 実行だけを実測とする。版付き trace が取得できない場合の真の活性 recall、分野別に適切な許容閾値、物理シミュレーションの妥当性を推定しない。RDF 1.2への移行保留、正常 statusのみを採用する簡易集約、強い基準群と保留ケースの構成は本報告書独自の判断である。

## 8. この視角が我々のケースで変えること → 根拠 URL

| 推奨変更 | 判定・移植限界 | 根拠 URL |
|---|---|---|
| K101-A01: gateTruth・評価サマリー・返却値・観測実行を独立に保持 | 確立した政策/フラグ仕様からの設計移植、既定値の選択は業務契約 | https://openfeature.dev/specification/sections/flag-evaluation/ ; https://openfeature.dev/specification/types/ ; https://docs.cedarpolicy.com/auth/authorization.html |
| K101-A02: 条件の未知入力を残余式として明示、版別に反例検査 | OPA/Cedarの分析先例; 製造への適用費用 not found | https://www.openpolicyagent.org/docs/rest-api ; https://doi.org/10.1145/3649835 |
| K101-A03: 決定の証拠にbundle revision、input、cutoff、reasonを固定 | OPAの実装先例、時間制約は自社契約 | https://www.openpolicyagent.org/docs/management-decision-logs |
| K101-A04: gateの含意と双方向同値を区別、非活性でも数値が偶然一致することを許す | CP-SATの明示的半再ification; solver解を観測とはしない | https://developers.google.com/optimization/cp/channeling ; https://github.com/google/or-tools/blob/stable/ortools/sat/cp_model.h |
| K101-A05: 観測を事象×対象×役割、時刻付き状態履歴で保存 | OCEL/tEKGの実装例及びデータ、未観測は別 | https://www.ocel-standard.org/ ; https://doi.org/10.1007/978-3-031-78666-2_23 ; https://zenodo.org/records/10824628 |
| K101-A06: 研究判定の再実行用パッケージ（入力、版、出力、環境、証拠） | WRROC公開プロファイル、実測網羅率 not found | https://doi.org/10.1371/journal.pone.0309210 ; https://www.researchobject.org/workflow-run-crate/ |
| K101-A07: 観測されない代替行動は効果を不明とし、独立実験で検証 | OPEの観測・支持条件の先例、逐次製造へのIPS移植は不可と判断 | https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/33e75ff09dd601bbe69f351039152189-Abstract-round2.html ; https://proceedings.mlr.press/v216/gunther23a.html |
| K101-A08: 原語別・交差言語別の独立qrels、文献版と語彙世代を固定 | MIRACLはsame-language benchmark; 技術横断精度 not found | https://aclanthology.org/2023.tacl-1.63/ ; https://huggingface.co/datasets/miracl/miracl/tree/main/miracl-v1.0-ko |
| K101-A09: claim–evidenceの共同判定、根拠不足・相反・時間漏洩を別扱い | AVeriTeCの公開結果; 非商用ライセンス制約 | https://proceedings.neurips.cc/paper_files/paper/2023/hash/cd86a30526cd1aff61d6f89f107634e4-Abstract-Datasets_and_Benchmarks.html ; https://aclanthology.org/2024.fever-1.1/ ; https://github.com/MichSchli/AVeriTeC |
| K101-A10: on/off/disabled/error default/未観測/別版/未来ログ/相反のfixtureを追加 | 公開原文からの派生＋本報告書の9件実行。独立製造gold not found | https://github.com/open-feature/flagd-testbed/blob/main/gherkin/evaluation.feature ; https://github.com/open-feature/flagd-testbed/blob/main/gherkin/disabled.feature ; https://github.com/cedar-policy/cedar-integration-tests |
| K101-A11: 最新RDF 1.2では未断言命題とreifierを試すが移行を保留 | 2026 CR Draft、性能効果未確立 | https://www.w3.org/TR/2026/CRD-rdf12-concepts-20261111/ ; https://www.w3.org/standards/history/rdf12-concepts/ |
| K101-A12: 主要基準B_prod/Bcode・独立保留・P/Rと未知過剰確定率の反証を先に登録 | 研究設計提案。自己作成fixtureの成績だけでは導入しない | https://aclanthology.org/2023.tacl-1.63/ ; https://aclanthology.org/2024.fever-1.1/ ; https://github.com/cedar-policy/cedar-integration-tests |
