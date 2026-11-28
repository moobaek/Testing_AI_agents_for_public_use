---
id: Q115-webgpt-adjacent
question_id: Q115
domain: simulation-evaluation
source: webgpt-adjacent
title: 정책이 사건 순서를 바꿀 때의 공통 난수 맞추기
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q115 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q115 추가 연구보고서 — 사건 순서가 달라지는 정책의 공통난수: 이웃 분야의 결합 설계와 2021–2026년 동향

조사 기준일: 2026-11-29 (KST). 범위: 확률적 제어·강화학습, 계산생물학의 점프 과정, 수치해석의 적응형 확률미분방정식, 기계학습 평가, 베이지안 최적화, 경제학의 반사실적 효과. Deep Research 미사용. GitHub에서 master의 기존 일반 조사 research-loop/results/Q115/webgpt.md(읽은 blob SHA 43955277da01672b975415433b0d22fa9481c35d)를 먼저 열람하고, 그 보고서에 포함된 콜센터, 의료 미시모형, Starsim, Random123, SimOpt 및 기본 CRN 설명을 반복하지 않는 방향으로 조사하였다. 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q115/webgpt.md .

표시 규칙: **[확립]** 수학적 항등식 또는 명시된 조건에서의 정리; **[관행]** 실제 문헌·코드에 구현된 방식; **[실증]** 특정 논문 실험에서 보고된 결과; **[조건부]** 조건 외 일반화 불가; **[제안]** 우리 프로젝트 적용을 위해 이 보고서에서 설계한 시험·판정; **not found** 검색한 범위에서 확인하지 못한 증거. 수치의 분모, 비교 상대, 단위를 구분한다. 내부 프로젝트의 실제 현행 소스와 짝별 결과 원자료는 이번 조사에서 읽거나 실행하지 않았으며, 내부 brief의 수치는 잠정 사양이다(공개 URL not found). 외부 자료는 원문 URL로 연결하고, 본 보고서의 직접 도출 예시는 원리에 해당하는 근거와 계산식을 붙인다.

## 0. 요약: 일반 조사에 추가되는 발견

기존 일반 조사에서는 사건의 의미 주소와 독립 반복의 관리가 중심이었다. 이웃 분야는 한 단계 더 나아가 **어떤 확률적 세계를 공유할지 자체를 평가 대상과 목적에 따라 설계**한다.

| 새 관점 | 이웃 분야의 해결 방법 | 우리 프로젝트에서 바뀌는 것 | 근거 |
|---|---|---|---|
| 2026년 rollout 제어 | 정책이 다른 앞부분과 공통 정책을 따르는 뒷부분에 서로 다른 결합 적용 | 전체 판 비교와 단일 레버 what-if 비교를 분리; 깊이별 부분 공유 시험 | https://arxiv.org/html/2605.04732v1 ; https://rlj.org/papers/yadav2026using |
| 화학반응 점프 과정 | 공통 반응 경로(CRP), 공유 강도와 잔여 강도 분리(CFD/split coupling) | 고장·마모·재시도 발생 시간이 달라도 같은 위험 기회를 결합하되 원래 발생률 보존 | https://doi.org/10.3390/e25081168 ; https://doi.org/10.1063/1.4790650 |
| 2024–2025년 수치해석 | Virtual Brownian Tree로 같은 경로를 비시간순 조회 | 다중 물리 엔진이 서로 다른 내부 시간 간격을 써도 같은 확률 환경장에 접근할 수 있는 구조 | https://arxiv.org/abs/2405.06464 ; https://docs.kidger.site/diffrax/api/brownian/ |
| 2021년 인과 ML | 명목 범주의 Gumbel-max 및 학습형 결합 | 순서가 없는 상태·고장 종류를 누적확률 순서 하나로 결합하지 말고 대안을 비교 | https://proceedings.neurips.cc/paper/2021/hash/e143c01e314f7b950daca31188cb5d0f-Abstract.html |
| 2022년 베이지안 최적화 | 레버와 시드를 동시에 다음 평가의 선택 대상으로 사용 | 기준판 재사용을 탐색 비용 절감 수단으로 제한하고 신규 세계에서 일반화 확인 | https://doi.org/10.1287/opre.2021.2208 |
| 2021년 ML·RL 평가 | 다양한 분산원을 포함하고 성능의 구간 추정·분포 보고 | 시드 수만 늘리는 것이 아니라 판·원인·모델 입력의 변동을 구분 | https://proceedings.mlsys.org/paper_files/paper/2021/hash/0184b0cd3cfb185989f858a1d9f5c1eb-Abstract.html ; https://papers.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html |
| 2021년 경제학 | 관측된 주변분포로부터 반사실적 효과의 결합이 유일하게 식별되지 않음을 인정 | 평균 개선과 '모든 시드에서 손해 없음', 특정 고장을 막았다는 인과 주장을 다른 증거 계약으로 관리 | https://doi.org/10.3982/QE1273 |

**판정:** 모든 난수를 무조건 공유하는 설계보다, (1) 물리적으로 동일한 외생 조건 공유, (2) 상태 의존 확률과 공통 위험 기회 결합, (3) 정책별 고유 사건 격리, (4) rollout 후반 공유 여부 검증, (5) 평균 효과와 세계별 효과 분포 구분을 권한다. 이 분류는 본 보고서의 통합 설계 제안이다. 2026년 rollout 연구는 한정된 MDP 구조에서 독립 대비 분산 비증가를 증명하지만, 물류 DES 전반의 보장은 아니다. 출처: https://arxiv.org/html/2605.04732v1 .

우리 물류 및 AMS에서 어느 방법이 어느 정도 분산을 줄이는지, 동일 데이터에서 위 방법을 전부 비교한 공개 자동차 물류 원자료, 2021–2026년 실제 TAKT와 동일한 사건 모델의 수치: **not found**. 아래 외부 실험 수치와 분석적 예시는 해당 질문을 검증할 우선순위를 정하는 근거이며, 실측 예측값이 아니다.

## 1. (a) 대상의 조작적 정의: 동일 난수보다 동일 확률적 기회를 정의한다

### 1.1 세 가지 비교 문제를 혼동하지 않는다

[제안] 시나리오 층을 h, 독립 외생 세계를 r, 정책을 A/B, 시간 범위를 H, 정책 입력의 외생 잠재 난수를 U로 둔다. 누적 비용을 C, 정시율 또는 해결률을 O로 둔다. 낮은 비용이 개선이므로 D=C_B-C_A, 높은 성과가 개선이면 D=O_A-O_B이다. D의 단위는 비용 단위/실행 또는 퍼센트포인트(%p)/실행이다. 두 결과를 각각 한 번 실행해 얻는 D는 한 세계의 관측값이다.

| 비교 | 실제 질문 | 독립 표본의 후보 | 필요한 결합 |
|---|---|---|---|
| 전체 정책 | 실제 배포에서 어떤 배차/정비 정책의 평균 장부가 더 나은가 | 서로 독립인 완전한 외생 세계(시나리오·시드·초기 상태) | 외생 조건이 같은 A/B; 상태 의존 사건의 주변분포 보존 |
| 국소 의사결정 | 현재 스냅샷에서 행동을 바꾸면 이후 기존 정책으로 복귀했을 때 비용 차이는? | 독립 스냅샷 또는 외생 세계별 독립 미래 복제; 동일 스냅샷 내 복제는 조건부 자료 | 공통 초기 상태, 후보 행동 구간과 이후 공통 rollout 정책 구분 |
| 고장 원인 반사실 | 그 고장 기회에서 실제로 그 레버가 물리적으로 해결했는가 | 고장 주입 이전의 외생 세계/스냅샷 클러스터 | 동일한 잠재 환경, 비교 가능한 원인·노출·위험 규칙; 단순히 같은 결과를 강제하면 안 됨 |

이 구분의 근거는 정책 가치 비교/rollout을 분리한 Yadav et al. (2026) §1–3, 평균과 세계별 효과의 결합을 구분한 Lorberbom et al. (2021) §1, 경제학의 잠재 결과 식별 문제이다. https://arxiv.org/html/2605.04732v1 ; https://proceedings.neurips.cc/paper/2021/hash/e143c01e314f7b950daca31188cb5d0f-Abstract.html ; https://doi.org/10.3982/QE1273 .

### 1.2 의사결정 시점의 정보와 엔진의 정보

[제안] 결정 시각 t에 실제 정책이 볼 수 있는 정보 집합을 \(\mathcal I_t\)라고 하면 \(a_t=\pi(\mathcal I_t)\)이다. 엔진의 평가용 세계 \(U^{eval}\) 전체는 정책의 정보가 아니다. 정책은 관측된 재고, 도크/트럭 상태, 공정 센서, 승인된 작업 및 공개된 계획만 읽는다. 숨겨진 설비 수명, 미래 교통 실현값, 고장 주입 정답, 상대 정책의 미래 경로, 평가 시드는 가린다. 확률적 계획에는 별도 \(U^{plan}\)을 사용한다. what-if의 후보들은 계획 난수를 공유할 수 있으나 최종 정책의 검증 세계와 독립으로 유지한다. 공통 시작 상태가 초기 스냅샷을 고르는 정책의 사후 결과라면, 조건부 국소 효과와 전체 정책 효과를 구분한다. 근거: 가치 추정 및 실제 행동 선택의 구분 https://arxiv.org/html/2605.04732v1 ; 최적화의 목표가 시드 전체 평균이라는 설계 https://doi.org/10.1287/opre.2021.2208 .

[제안] 내부 자료의 Leipzig 유한기간(H=24,780틱, 틱당 30초)과 기존 비용/정시율 정의를 변경하지 않는 비교를 기본으로 한다. 미완결 지각 비용 누락 가능성은 기존 일반 보고서에 지적되어 있어 본 시험에서는 장부 버전을 고정하고, 별도 민감도 장부를 병행한다. AMS의 해결률은 주입 기회·평가 가능 기회의 분모를 사전에 선언하며, 발생/탐지 성공 사례만 사후 선택하지 않는다. 이 내부 수치·사양 공개 URL: not found. 본 보고서의 관심은 장부 자체 수정이 아니라 난수 결합과 추정 불확실성의 검증이다.

### 1.3 다른 분야에서의 공통 '세계' 정의

| 분야 | 공유하는 기본 확률적 객체 | 조회 주소의 자연스러운 기준 | 정책에 따라 달라질 수 있는 것 |
|---|---|---|---|
| 확률 제어 | 시각별 상태 전이 표에서 추출한 결정론적 MDP | 상태, 행동, 단계, 세계 | 도달 상태와 행동 |
| 화학반응 | 반응 채널별 단위 포아송 경로 또는 공유/잔여 강도 | 채널, 내부 위험시간, 반응 기회 | 강도, 실제 반응 횟수와 발생시간 |
| 연속 확률 물리 | 브라운 운동 경로와 그 적분 | 물리 시간 구간, 환경 성분, 세계 | 수치 적분 간격과 조회 순서 |
| 범주 인과 모형 | 범주별 잠재 Gumbel 등 | 범주 고유 ID, 원인 기회, 세계 | 각 범주의 조건부 확률 |
| BO/ML | 데이터 분할·시나리오별 반응 함수 | 시드 세계와 후보 매개변수 | 동일 세계에서 후보별 반응 및 최적점 |

출처(각 행 순서): https://arxiv.org/html/2605.04732v1 ; https://doi.org/10.3390/e25081168 ; https://arxiv.org/abs/2405.06464 ; https://arxiv.org/abs/2111.06888 ; https://doi.org/10.1287/opre.2021.2208 .

## 2. (b) 확률적 제어: 2026년의 깊이별 결합 정리

### 2.1 문헌과 수학

Sandarbh Yadav, Frederic J Maliakkal, Harshad Khadilkar, Shivaram Kalyanakrishnan (2026), *Using Common Random Numbers for Simulation-based Planning with Rollouts*, Reinforcement Learning Journal, vol. 7; RLC 2026, Montréal, 2026-08-15–17. 원문 https://arxiv.org/html/2605.04732v1 ; 출판 기록 https://rlj.org/papers/yadav2026using ; https://rlj.cs.umass.edu/2026/papers/Paper52.html .

[확립, 논문의 조건] 유한기간 MDP \(M=(S,A,P,R,H,s_1)\)에서 단계 \(t=1,\ldots,H\), 상태 \(s\in S\), 행동 \(a\in A\), 전이확률 \(P(s,a,t,s')\), 단계 보상 \(R(s,a,t)\), 초기 상태 \(s_1\)을 둔다. 보상은 실수(비용의 음수라면 비용 단위), 확률은 무차원이다. 가치:

$$
V^\pi(s,t)=R(s,\pi(s,t),t)+
\sum_{s'}P(s,\pi(s,t),t,s')V^\pi(s',t+1),
\quad V^\pi(s_\top,H+1)=0.
$$

한 세계 M'은 각 (s,a,t)에 대한 다음 상태를 해당 분포로부터 독립적으로 추출해 고정한 전이 표로 표현한다. 같은 세계에서는 두 정책이 동일 (s,a,t)에 도달할 때 같은 다음 상태를 사용한다. 전이 표는 필요한 주소만 지연 생성할 수 있다. 논문 §1, §3.1: https://arxiv.org/html/2605.04732v1 .

\(\pi_1(s,t)=\pi_2(s,t)\)가 모든 s와 \(t>d\)에서 성립한다고 가정한다. d는 정책이 서로 다를 수 있는 최대 단계, H는 종료 단계다. 독립 세계 \(M_1,M_2\)를 두고 \(M_3=M_2(1:d)\cdot M_1(d+1:H)\)로 정의한다. \(U(\pi,M')\)를 그 세계에서의 누적 보상이라고 할 때:

$$
X_I=U(\pi_1,M_1)-U(\pi_2,M_2),\qquad
X_D=U(\pi_1,M_1)-U(\pi_2,M_1),
$$
$$
X_{DD}=U(\pi_1,M_1)-U(\pi_2,M_3).
$$

\(X_I\)는 독립, \(X_D\)는 전체 공유, \(X_{DD}\)는 깊이별 부분 공유. 세 추정량의 기대값은 같은 정책 가치 차이다. **Theorem 2**는 위 전이 표의 독립성과 두 정책이 d 이후 모든 상태에서 동일 행동 규칙이라는 조건 아래 \(\operatorname{Var}(X_{DD})\le\operatorname{Var}(X_I)\)를 증명한다. 공통 rollout 시작 상태에서 분산 있는 미래 보상을 양쪽이 도달할 양의 확률이 있는 조건에서는 엄격한 개선도 성립한다. 전체 공유 \(X_D\)에 대한 비증가 보장은 없다. 원문 Theorem 2 및 증명: https://arxiv.org/html/2605.04732v1 .

[직접 도출] 공유 구간 이후 상태가 동일할 때의 미래 누적 보상은 동일 변수라 차이에서 소거된다. 공유 구간 시작 상태가 다르면 반드시 소거되지는 않는다. 따라서 \(\Pr(S_A(t)=S_B(t))\), 또는 전체 상태가 너무 클 경우 정책에 관련된 상태 요약의 일치율을 분산비와 함께 측정하는 것이 합리적이다. 단, 요약 일치만으로 논문의 완전 상태 일치 가정을 충족하지 않는다. 원문 §2: https://arxiv.org/html/2605.04732v1 .

### 2.2 동일 seed를 상태 전이 주소로 바꾸는 방법

[관행] 논문의 §3.1 구현은 시뮬레이션 번호 r, 상태 s, 행동 a, 단계 t를 시드의 구성 요소로 하고, 독립 구간에만 정책 ID를 더한다. 실제 표를 모두 메모리에 만들 필요가 없다. 원문: https://arxiv.org/html/2605.04732v1 .

[제안] TAKT에서 이 방식의 설계적 번역은 다음과 같다. 문자열 단순 연결이 아니라 타입과 길이가 분리된 canonical encoding을 사용한다. seed 함수의 결과에 충돌 방지 검사를 적용하고, 전체 세계·시드 schema를 판정 계약에 고정한다.

~~~text
evalTransition(world, stage, stateId, actionId, source, coupling, arm):
    scope = shared if coupling == FULL_TABLE
    scope = shared if coupling == DEPTH and stage > d
    scope = arm    otherwise
    key = derive(world, "transition", stage, stateId, actionId, source, scope)
    u = uniform(key)
    return sample_conditional(stateId, actionId, u)
~~~

중요: 위 방식은 (s,a,t)마다 별도의 전이 표를 만드는 통계적 결합이다. 같은 도로 구간의 폭우, 같은 시각의 공급 중단처럼 두 상태·행동에서도 물리적으로 동일해야 하는 외생 충격을 stateId로 분할하면 공통 원인 구조를 깨뜨릴 수 있다. 외생 환경장은 별도 키와 시간 축을 사용해야 하며, 독립적으로 모델링할 수 있는 전이의 결합만 위 방식으로 시험한다. 실제 모든 DES에 Theorem 2가 성립한다는 주장: **not found**. 원문 정리의 전이 표 가정: https://arxiv.org/html/2605.04732v1 .

### 2.3 이 정리의 강력한 반례를 수치로 재현

[직접 도출] 논문 Proposition 1 및 Figure 2(c)의 설정. 공통 시작 상태에서 확률 1/2씩 두 상태로 전이한다. 후보 1의 보상은 (2,3), 후보 2의 보상은 (4,2)로 둔다. 표에 있는 보상 수치는 논문의 반례 설정으로, 단위는 보상 단위. 원문: https://arxiv.org/html/2605.04732v1 .

- 두 정책의 평균 보상: 2.5와 3, 따라서 평균 차이는 -0.5.
- 각 보상 분산: 0.25와 1. 독립이면 차이의 분산 1.25.
- 전체 공유이면 두 상태의 차이는 -2 또는 1이 각각 확률 1/2, 분산 2.25.
- 독립 대비 분산비 \(R=2.25/1.25=1.8\), 분산 감소율 \(1-R=-80\%\), 즉 80% 증가.
- 정책이 종료까지 다르므로 d=H. 깊이별 방법은 독립과 동일하여 이 반례에서는 R=1.

이 계산은 논문 그림에서 분산을 읽은 것이 아니라 명시된 확률과 보상에서 계산하였다. 결론은 전이 주소가 완벽하게 일치해도, 그 전이가 두 정책에 반대 효과를 주면 전체 공유가 악화될 수 있다는 것이다.

### 2.4 최근 실증: 제한된 계획 시간에서의 의미

[실증] 위 논문 §3.2–5에서 합성 MDP(7개 상태, 4개 행동, 20단계), 연금 지급, Ludo를 비교하였다. 합성 실험은 200회 평균과 1표준오차를 나타내고, 연금은 20년 horizon, 101개 첫 행동과 이후 고정 rollout, Ludo 실험은 5,000경기(승률 분모)이다. 합성 정책 비교에서는 공유가 유리했으나 반례에서는 악화되었으며, 동적으로 탐색하는 UCT에서는 깊이별 정리의 직접 증명이 없고 Ludo에서 전체 공유가 더 좋은 성능을 보였다. 원문 §3.2, §4–5: https://arxiv.org/html/2605.04732v1 . 이 원문의 그림별 정확한 paired variance 숫자 표와 원시 복제 데이터: not found. 승률과 누적 연금 보상은 분산 감소율이 아니다.

[제안] AMS의 제한된 what-if 예산과 물류의 do-it/hold 비교에 먼저 적용한다. 한 행동 또는 짧은 레버 개입이 끝나고 양쪽이 실제로 동일한 현재 운영 정책으로 돌아가는 경우, 별도의 가짜 최적 정책으로 미래를 고정하지 않고 기존 정책을 공통 rollout으로 쓴다. 깊이 d는 사건의 전역 처리 개수가 아니라 사전 고정된 결정 epoch 또는 물리 시간 경계에 매핑한다. 단일 정비의 물리 효과가 계속 남을 수 있으므로 정책 규칙이 같아도 상태 일치가 보장되지 않는다. 실제 전체 정책(빈 복귀 제거 등)처럼 운영 규칙 자체가 끝까지 다르면 이 정리의 장점을 보장받지 못한다. 독립·완전 공유·깊이 공유를 모두 비교한다. 근거: https://arxiv.org/html/2605.04732v1 .

## 3. (b) 계산생물학·점프 과정: 같은 사건 번호 대신 같은 내부 위험시간

### 3.1 발전의 계보와 최근 활용

Gholami, Samaneh; Ilie, Silvana (2023), *Quantifying Parameter Interdependence in Stochastic Discrete Models of Biochemical Systems*, Entropy 25(8):1168, https://doi.org/10.3390/e25081168 ; 원문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10452982/ . 이 연구는 CRN, Common Reaction Path(CRP), Coupled Finite Difference(CFD)를 이용하여 확률적 반응 모형의 국소 민감도를 계산하고, 민감도 행렬의 특이값 분해로 식별 가능한 모수 집합을 분석한다. 이 기법 자체가 2023년에 발명된 것은 아니다.

선행 실증: Srivastava, Rishi; Anderson, David F.; Rawlings, James B. (2013), *Comparison of finite difference based methods to obtain sensitivities of stochastic chemical kinetic models*, Journal of Chemical Physics 138:074110, https://doi.org/10.1063/1.4790650 ; 저자 공개 원문 https://people.math.wisc.edu/~dfanderson/papers/2013_SrivastavaAndersonRawlings.pdf . 시간 의존 강도에 대한 확장: Anderson, David F.; Yuan, Chaojie (2019), *Low Variance Couplings for Stochastic Models of Intracellular Processes with Time-Dependent Rate Functions*, Bulletin of Mathematical Biology 81:2902–2930, https://doi.org/10.1007/s11538-018-0430-6 . 2020년 비-Lipschitz 강도 연구 https://doi.org/10.1137/19M1303940 . 최근 2023년 논문의 비교법을 이해하는 데 필요한 이전 연구를 보조 근거로 쓴다.

### 3.2 Common Reaction Path: 채널별 내부 시계

[확립/정의] 연속시간 점프 모형을 다음의 random time change representation으로 나타낼 수 있다. \(\pi\)는 정책, \(X_\pi(t)\)는 상태 벡터, \(\nu_k\)는 채널 k의 상태 변화 벡터(예: 물품 개수, 이산 상태 변화), \(a_k^\pi(t,X)\ge 0\)은 발생 강도 [사건/시간], \(Y_k(z)\)는 내부 시간 z에 대한 독립 단위율 포아송 과정 [사건 개수]이다.

$$
A_k^\pi(t)=\int_0^t a_k^\pi(u,X_\pi(u))\,du,\qquad
X_\pi(t)=X_\pi(0)+\sum_{k=1}^K\nu_kY_k(A_k^\pi(t)).
$$

\(A_k\)는 누적 강도(기대 사건 수, 무차원), \(K\)는 채널 수. 두 정책은 같은 \(Y_k\)를 사용하고 자신들의 \(A_k^\pi\)로 조회한다. 즉 전역 사건 순서는 달라도 채널 내부 포아송 점을 공유한다. CRP의 정의와 식: Gholami & Ilie (2023) §2.2.3, https://pmc.ncbi.nlm.nih.gov/articles/PMC10452982/ .

[직접 도출/구현] 채널 k의 j번째 내부 임계값은 \(\Gamma_{kj}=\sum_{i=1}^{j}-\log U_{ki}\), 여기서 \(U_{ki}\sim U(0,1)\)이다. 각 정책이 자신의 누적 강도 \(A^\pi_k(t)\ge\Gamma_{kj}\)에 도달할 때 해당 기회가 발동한다. 사건 기회 j는 채널의 내부 강도 시계에 결부되며, 다른 반응/트럭의 처리 순번과 무관하다. 채널당 고정 의미 ID를 쓰면 상태 저장·복원은 누적 강도와 다음 임계값의 복원으로 표현된다. 원리: https://doi.org/10.3390/e25081168 .

TAKT 적용(제안):
- 고장 위험이 노출 시간이나 가동률에 의존하면 달력 시간의 같은 고장 발생 시각을 강제하지 않는다. 같은 잠재 고장 임계값과 각각의 누적 위험을 사용한다.
- 정비가 완전 교체인지 부분 수리인지 명시하고, 물리적으로 새 수명 주기가 시작되는 경우에만 새 채널 기회를 만든다. 단순히 양쪽의 실제 정비 횟수 n번째를 같다고 취급하지 않는다.
- 물류의 도로 외생 혼잡은 물리 시간장을 공유하고, 운행 중 상태 의존 고장 위험은 별도 채널로 처리한다. 부품 재고가 lot를 보존하지 않는 현행 모형에서는 입고 후 가상의 lot ID를 만들어 붙이지 않는다(내부 brief 공개 URL not found).
- 비포아송적 기억 효과, 수명 의존, 공통 충격, 상관된 고장 과정은 독립 채널식으로 무리하게 대체하지 않고 상태 또는 잠재 환경을 확장한다. 해당 엔진에서 채널별 독립 포아송 가정이 실제로 맞는지는 **not found**.

### 3.3 Split coupling/CFD: 현재의 공유 강도와 각 정책의 잔여 강도

[확립, 점프 모형 조건] 두 실행에서 의미가 같은 채널 k의 예측 가능한 강도 \(\lambda_k^B,\lambda_k^A\)를 각 현재 상태로부터 계산한다. 각 강도 단위는 사건/시간이다.

$$
m_k=\min(\lambda_k^B,\lambda_k^A),\quad
b_k=\lambda_k^B-m_k,\quad
c_k=\lambda_k^A-m_k.
$$

결합된 과정에서 공통 채널은 강도 \(m_k\)로 두 상태를 동시에 변화시키고, 잔여 두 채널은 강도 \(b_k,c_k\)로 한 상태만 변화시킨다. 각각 별도의 독립 단위 포아송 경로 \(Y_{k,0},Y_{k,B},Y_{k,A}\)를 사용한다.

$$
N_k^B(t)=Y_{k,0}\left(\int_0^tm_k(u)du\right)+
Y_{k,B}\left(\int_0^tb_k(u)du\right),
$$
$$
N_k^A(t)=Y_{k,0}\left(\int_0^tm_k(u)du\right)+
Y_{k,A}\left(\int_0^tc_k(u)du\right).
$$

각 팔의 총 강도는 \(m_k+b_k=\lambda_k^B\), \(m_k+c_k=\lambda_k^A\). 조건부 강도가 원래 개별 모형을 정확히 정의하는 경우 두 주변 점프 법칙을 보존한다. 공통 사건은 양쪽에 적용 가능하고 동일 의미의 채널이어야 한다. 원리와 사례: https://doi.org/10.1063/1.4790650 ; 2023년 적용 https://doi.org/10.3390/e25081168 .

[제안] 이 방법은 엔진을 두 실행이 서로 통신하는 결합 시뮬레이터로 확장해야 할 수 있어 개체별 독립 실행보다 침습적이다. 결합기는 정책의 정보집합 밖에 둔다. 어떤 팔의 현재 상태에 맞지 않는 물리적 사건은 공통으로 발생시키지 않는다. 재고 반응, 도크 처리와 같이 예정된 완료시간이 결정론적인 이벤트나 비마르코프 예약을 모두 강도로 바꾸는 것은 권하지 않는다. 동일 사건 원인에서 정책별 강도 차이가 있는 부분 모형으로 제한한다.

### 3.4 30초 틱에 맞춘 정확한 베르누이 결합

[직접 도출] 한 틱에 채널별 발생이 최대 1개인 베르누이 모형으로 이미 정의되었다고 가정한다. \(p_B,p_A\in[0,1]\)는 각 팔에서 틱당 발생확률. 공통 U를 사용하는 역변환 \(I_\pi=1\{U<p_\pi\}\)는 다음 결합을 준다.

$$
\Pr(I_B=1,I_A=1)=\min(p_B,p_A),
$$
$$
\Pr(I_B=1,I_A=0)=[p_B-p_A]_+,\quad
\Pr(I_B=0,I_A=1)=[p_A-p_B]_+,
$$
$$
\Pr(I_B=0,I_A=0)=1-\max(p_B,p_A).
$$

각 주변 베르누이 확률이 유지된다. \(\delta=p_A-p_B\), \(\operatorname{Var}(I_A-I_B)=|\delta|-\delta^2\), 독립일 때 \(p_A(1-p_A)+p_B(1-p_B)\)이다. 동일한 임계 U라는 방법을 한 채널의 한 기회에서 해석한 식으로, split coupling의 공통/잔여 분리를 이산적으로 옮긴 직접 도출이다. 참고 원리: https://doi.org/10.3390/e25081168 ; 결합을 설계 대상으로 취급하는 연구 https://arxiv.org/abs/2111.06888 .

예시(실측 아님): \(p_B=0.10,p_A=0.12\). 독립 차이 분산 0.1956, 공유 차이 분산 0.0196, 비율 약 0.1002, 감소 약 89.98%. 1틱 독립 사건을 합산하는 가상의 모델에서는 이 비율이 유지되지만, 실제 설비의 위험 노출·상태·재고 피드백이 있으면 출력 분산 감소율은 이 수치와 달라진다.

[직접 도출] 일정 포아송 강도 \(\lambda\) [1/초]에 대해 틱 간격 \(\Delta t=30\)초 동안 하나 이상 발생할 확률 \(p=1-e^{-\lambda\Delta t}\). 이 식은 적어도 한 건 여부이며 원래 모형이 여러 건을 허용할 경우 개수를 베르누이로 바꾸면 주변분포가 달라진다. 여러 건이 중요한 채널은 포아송 개수 또는 정확한 점프 모형을 쓴다. 근거: 포아송 시간 변화 표현 https://pmc.ncbi.nlm.nih.gov/articles/PMC10452982/ . 우리 각 고장 발생률의 공개 검증 수치는 not found.

### 3.5 분산 감소가 유지되는 조건과 정량 근거

[실증] Srivastava et al. (2013) Figure 2의 단순 반응 민감도에서는 t=0.3 이후 CFD의 추정량 표준편차가 CRN의 약 절반이며, Figure 11의 빠르게 변하는 종 C는 1/3 미만이었다. 같은 표본수에서 표준편차 비를 제곱하면 CFD/CRN 분산비가 각각 약 0.25, 1/9 미만, 즉 CRN 대비 추가 분산 감소 약 75%, 88.9% 초과에 해당한다. 그러나 Figure 11의 풍부한 종 G는 두 추정량 표준편차가 비슷했고, Figure 12의 토글 모형에서는 t=5초 이후 CRN 표준편차가 CRP보다 작아지는 반례도 관측되었다. 원문 §III A,D,E, https://people.math.wisc.edu/~dfanderson/papers/2013_SrivastavaAndersonRawlings.pdf .

[실증] 같은 논문의 pap operon 희귀 상태 확률 민감도(각 추정량 500회)에서 CRN/CFD RMSE 비는 4.75이며, 모형 축약과 likelihood 방법의 장점도 관찰됐다. 이는 RMSE 비로, 편향을 포함하는 오차이며 곧바로 22.56배의 순수 분산 감소라고 읽으면 안 된다. 원문 §III C: https://doi.org/10.1063/1.4790650 .

[조건부] 위 수치의 추정 대상은 작은 모수 변화의 민감도이다. 차분 모수 \(\epsilon\ne0\), 출력 f, 독립 짝 R개에 대해

$$
\widehat S_\epsilon=\frac1{R}\sum_{r=1}^R
\frac{f(X_{\theta+\epsilon,r})-f(X_{\theta,r})}{\epsilon}.
$$

\(\epsilon\)의 단위는 모수 단위, 민감도 단위는 f 단위/모수 단위, \(\widehat S_\epsilon\)은 차분의 추정량이지 반드시 정확한 미분의 불편추정량은 아니다. Gholami & Ilie (2023)는 모델별 1%, 2%, 5% 수준의 작은 perturbation을 사용하는 민감도 분석을 설명한다. 출처 §3: https://www.mdpi.com/1099-4300/25/8/1168 . 이 범위를 차량 정책의 큰 구조 변경에 그대로 적용할 근거는 not found.

[제안] 먼저 고장률·가동률·정비 임계값의 작은 변경을 시험하고, 이후 정비 순서 또는 배차 규칙이 크게 달라지는 정책으로 옮긴다. 작은 변화에서 강한 결합이 유지되더라도 큰 개입에서 유지된다고 가정하지 않는다. 화학 연구의 CRP/CFD 결과는 해당 과정의 통계적 모형 및 민감도 결과이며 물리적 자동차 공장 전체의 측정 결과가 아니다.

## 4. (b) 2024–2025 수치해석: 서로 다른 시간 간격에서도 같은 확률 경로를 조회

Andraž Jelinčič, James Foster, Patrick Kidger (2024, 2025 개정 v6), *Single-seed generation of Brownian paths and integrals for adaptive and high order SDE solvers*, arXiv:2405.06464. 공개 원문 https://arxiv.org/abs/2405.06464 ; v6 https://arxiv.org/pdf/2405.06464v6 . 정식 저널 게재 정보는 이 조사에서 not found. Diffrax의 공식 구현 문서 https://docs.kidger.site/diffrax/api/brownian/ .

### 4.1 난수 호출 인덱스의 물리적 의미가 달라지는 문제

[확립/정의] 확률미분방정식의 예:

$$
dX_t=b_\pi(t,X_t)\,dt+\sigma_\pi(t,X_t)\,dW_t.
$$

\(X_t\)는 물리 상태, b는 드리프트 [X/시간], \(\sigma\)는 확산 계수 [X/√시간], \(W_t\)는 표준 Brownian motion [√시간]. 두 솔버가 dt를 달리하거나 스텝을 거부한 후 더 작게 재시도해도 같은 확률 경로를 사용해야 강한 오차/같은 외생 경로의 차이를 비교할 수 있다. Jelinčič et al. v6 §1–4: https://arxiv.org/pdf/2405.06464v6 .

기본 성질:

$$
W_{s,t}=W_t-W_s\sim N(0,t-s),\qquad
W_{s,u}=W_{s,t}+W_{t,u}.
$$

브라운 경로의 중간 시각 t (\(s<t<u\))를 이미 생성한 양 끝으로 조건부 생성하는 기본 브리지 식:

$$
W_t\mid W_s,W_u\sim N\!\left(
\frac{u-t}{u-s}W_s+\frac{t-s}{u-s}W_u,\,
\frac{(t-s)(u-t)}{u-s}
\right).
$$

조건부 평균은 선형 보간, 조건부 분산의 단위는 시간. 이는 Brownian bridge의 식으로, 연구의 더 고차 적분까지 포함한 VBT에 대한 기본 원리이다. 출처: https://arxiv.org/pdf/2405.06464v6 ; https://docs.kidger.site/diffrax/api/brownian/ .

[조건부 정리] Virtual Brownian Tree(VBT)는 이진 트리 및 결정론적 키 재생성으로 한 시드에서 비시간순 경로·적분 조회를 가능하게 한다. 논문의 Theorem 4.2는 고정된 조회 시간 집합과 인접 쿼리 간 트리 분리 조건(허용오차 \(\varepsilon\) 이상 간격이 충분조건)을 전제로 해당 유한차원 결합분포가 일치함을 증명한다. 경로 전체 샘플을 저장하지 않고 메모리 부담을 일정하게 유지하는 것이 설계의 핵심이다. https://arxiv.org/pdf/2405.06464v6 .

[실증] 해당 원문 초록은 고변동 CIR 모형의 adaptive solver에서 일정 스텝 방식보다 두 배 넘는 수렴 차수, 특정 Langevin MCMC 예제에서 NUTS의 약 1/10의 함수 평가를 보고한다. 이는 각각 수치 수렴 차수와 함수 평가 수에 대한 비교이며 paired policy variance가 아니다. 정확한 TAKT 대응 분산율: not found. https://arxiv.org/abs/2405.06464 .

### 4.2 TAKT의 공통 물리 엔진으로 옮길 때

[제안] 공장 물리 엔진은 확률적 주변 온도/습도, 계측 잡음, 연속 공정 변동에 서로 다른 시간 스텝을 쓰게 될 수 있다. 실제로 Brownian 또는 적절한 Gaussian process로 모델링된 연속 환경 성분에 한해서, 물리 시각을 받는 공통 경로 API를 고려한다.

~~~text
environmentPath(worldId, physicalFieldId, componentId, interval, modelVersion)
    -> path increment / integral / correlated field sample
~~~

- stepIndex로 독립 정규변량을 뽑으면 적응형 solver의 세분화가 다른 솔버의 외생 경로와 어긋난다. 하나의 경로를 분할해 조회하고 합성 일관성을 테스트한다.
- Diffrax 문서에서 levy_area 설정 자체가 동일 key의 경로를 바꿀 수 있다고 명시한다. 따라서 RNG 종류, tree tolerance, 경로 영역, Lévy 적분 형식, solver version을 잠금 대상에 포함한다. https://docs.kidger.site/diffrax/api/brownian/ .
- 실제 환경 시계열이 독립 Brownian이 아니면 VBT를 적용하기 위해 Brownian으로 바꾸지 않는다. 상관된 환경장 또는 측정된 궤적을 별도로 정의한다. 일반 분포의 jump process는 3절의 위험시간 표현을 검토한다.
- 서로 다른 솔버가 동일 경로를 사용한다는 것과 실물 측정 정확성은 다른 판정이다. 우리 공통 엔진에서 실제 확률 경로 API 구현 여부·정밀도: not found.

### 4.3 병렬·함수형 난수 API의 설계 교훈

[관행] JAX의 2023년 JEP 9263 (Jake VanderPlas, Roy Frostig)은 PRNG 키를 일반 수치 배열과 구분되는 typed key로 도입하고 RNG 구현 정보를 키 타입에 포함하며, 잘못된 키 연산·재사용을 줄이는 목적을 설명한다. https://docs.jax.dev/en/latest/jep/9263-typed-keys.html . 공식 fold_in API는 32비트 정수 data와 키로부터 결정론적인 새 키를 생성한다. https://docs.jax.dev/en/latest/_autosummary/jax.random.fold_in.html . 기능적 분리 설계와 순서 제약 제거: https://docs.jax.dev/en/latest/jep/263-prng.html .

[제안] TS 엔진에 JAX 자체를 이식할 필요는 없다. 대신 공유할 외생 경로의 주소와 정책 고유 주소를 다른 타입으로 만들고, 의도적 공유와 우발 재사용을 런타임에서 구별하도록 한다. 키를 단순 더하기/잘라내기로 만들지 않는다. 32비트 ID에 복잡한 문자열을 단순 축약하면 충돌 가능성이 있으므로 주소 인코딩과 키 알고리즘을 별도 검증한다. 개체마다 순차 스트림을 갖는 방식도 ID가 안정적일 때 유효하되, 개체 내 호출 수 차이와 재시도는 기회/서브드로 번호로 제한한다. JAX의 split만 재귀 호출하는 방식이 의미 키 없이도 정책 변경에 자동으로 견고하다는 근거는 not found.

## 5. (b) 인과 ML과 경제학: 역변환의 선택이 세계별 개선 분포를 바꾼다

### 5.1 명목 범주 결합: Gumbel-max와 학습된 coupling

Guy Lorberbom, Daniel D. Johnson, Chris J. Maddison, Daniel Tarlow, Tamir Hazan (2021), *Learning Generalized Gumbel-max Causal Mechanisms*, Advances in Neural Information Processing Systems 34. 공식 https://proceedings.neurips.cc/paper/2021/hash/e143c01e314f7b950daca31188cb5d0f-Abstract.html ; 원문 https://arxiv.org/abs/2111.06888 ; https://papers.nips.cc/paper/2021/file/e143c01e314f7b950daca31188cb5d0f-Paper.pdf .

[확립/정의] 결과 범주 \(j=1,\ldots,K\)에 대해 두 정책의 확률 벡터를 \(p=(p_j)\), \(q=(q_j)\)로 둔다. 모든 확률은 무차원, 합은 각각 1. 공통 균등난수 \(U_j\)로부터 독립 표준 Gumbel \(G_j=-\log[-\log U_j]\)을 만들고,

$$
J_B=\arg\max_j(\log p_j+G_j),\qquad
J_A=\arg\max_j(\log q_j+G_j).
$$

\(p_j=0\)이면 점수 \(-\infty\)로 처리한다. 두 주변 결과는 각각 범주분포 p,q를 따른다. 공유 Gumbel은 같은 범주 ID에 귀속한다. 모든 범주를 같이 재정렬해도 같은 범주 ID의 잠재변량을 보존하면 범주 대응을 유지할 수 있다. 반면 누적 확률 역변환에는 범주의 선형 순서 선택이 들어간다. 원리: https://arxiv.org/abs/2111.06888 .

[확립/직접 도출] 결합행렬 \(\gamma_{ij}=\Pr(J_B=i,J_A=j)\)는

$$
\gamma_{ij}\ge0,\quad \sum_j\gamma_{ij}=p_i,\quad
\sum_i\gamma_{ij}=q_j.
$$

범주별 보상 \(g(i)\)가 주어졌을 때 같은 g를 쓰는 차이의 평균은 주변분포로 결정되지만 분산은

$$
\operatorname{Var}(g(J_B)-g(J_A))=
\sum_{ij}\gamma_{ij}[g(i)-g(j)]^2-
\left(\sum_i p_i g(i)-\sum_jq_j g(j)\right)^2.
$$

g 단위는 비용 또는 보상, 분산 단위는 그 제곱. 따라서 특정 g에서 최적 결합을 찾는 것은 제약 아래 첫 항 최소화로 볼 수 있다. 실제 한 상태의 수치 보상이 다른 팔에서 다르면 \(g_B(i)-g_A(j)\)로 확장한다. 원리: Lorberbom et al. §7.2, https://arxiv.org/abs/2111.06888 .

[실증/조건부] 이 논문은 비단조 reward에서 학습형 결합이 고정 역 CDF와 Gumbel-max보다 작은 치료효과 추정 분산을 보일 수 있다고 보고하였다. 합성 sepsis 환경은 20,000개의 초기 환자 궤적, 최대 20단계, 146개의 이산 상태 범주라는 모형 설정을 사용하고, 단일 전이 결합 테스트에서는 2,000개 샘플, 10개 무작위 시드, 6개의 확률 벡터 쌍과 5개 reward 실현(설정당 30회 시험)을 사용하였다. §7.3의 Figure 2는 학습형 gadget의 개선을 보고하나 정확한 분산 원시 숫자 표는 not found. 이는 합성 모형의 단일 전이 실험이지 실제 환자 임상 데이터나 장기 궤적의 검증이 아니다. 출처 https://arxiv.org/abs/2111.06888 ; https://papers.nips.cc/paper/2021/file/e143c01e314f7b950daca31188cb5d0f-Paper.pdf .

[제안] AMS에서 외생 고장 원인을 정해진 모집단으로부터 주입한다면 원인 종류 자체를 양 팔에 고정하는 것이 기본이다. 반대로 정책/상태에 따라 실패 종류의 조건부 확률이 바뀌는 사건이라면 같은 결과를 강제하지 말고, 확률 벡터와 범주 ID를 정의한 뒤 역 CDF·Gumbel-max·독립·물리적 전이 모형을 비교한다. Gumbel-max는 명목 범주의 순서 민감성을 줄일 수 있지만, 실제 수명·고장 물리 메커니즘을 대신할 수는 없다. 학습형 coupling은 개발 세계에서만 학습하고 봉인된 검증 세계로 효용을 측정한다. 특정 KPI의 분산을 낮추려고 결합을 선택했음을 공개한다. 여러 틱에 걸친 궤적 결합과 실제 TAKT 이식의 우월성은 not found. 이 한계는 논문의 Discussion에도 명시: https://arxiv.org/abs/2111.06888 .

### 5.2 경제학: 평균 효과와 피해를 보는 세계의 비율은 다른 추정 대상

Brigham R. Frandsen, Lars J. Lefgren (2021), *Partial identification of the distribution of treatment effects with an application to the Knowledge is Power Program (KIPP)*, Quantitative Economics 12(1):143–171, https://doi.org/10.3982/QE1273 ; 공개 논문 https://onlinelibrary.wiley.com/doi/full/10.3982/QE1273 ; 저자 working paper https://www.nber.org/papers/w24616 .

[확립/조건부] 경제학에서 개인의 두 잠재 결과 \(Y(0),Y(1)\)의 주변분포를 각각 알더라도 결합분포를 일반적으로 알 수 없으므로 효과의 평균과 개인별 효과의 분포를 구분한다. Frandsen & Lefgren은 mutually stochastically increasing이라는 추가 가정으로 결합에 제약을 두어 피해를 보는 비율 등에 대한 범위를 좁힌다. 그 가정은 모든 물류 세계에서 당연한 사실이 아니다. https://doi.org/10.3982/QE1273 .

[직접 도출] TAKT에서 좋은 결과를 1로 하는 이진 성공 \(S_A,S_B\)에 대해 \(p_A=\Pr(S_A=1)\), \(p_B=\Pr(S_B=1)\), \(z=\Pr(S_A=1,S_B=1)\)이면

$$
\max(0,p_A+p_B-1)\le z\le\min(p_A,p_B),
$$
$$
E[S_A-S_B]=p_A-p_B,\qquad
\Pr(S_A>S_B)=p_A-z,\qquad
\Pr(S_A<S_B)=p_B-z.
$$

효과는 확률 또는 %p 단위이며, 피해/개선 확률은 세계 수를 분모로 한다. \(p_A=0.6,p_B=0.5\)라는 설명용 예시라면 z는 0.1–0.5, 개선 비율은 0.1–0.5, 피해 비율은 0–0.4다. 평균 차이는 모든 결합에서 +0.1(10%p)이지만 피해 확률은 다르다. 수치는 Fréchet 주변제약의 직접 계산이며 실제 AMS 수치가 아니다. 근거 https://doi.org/10.3982/QE1273 .

[실증] Frandsen & Lefgren의 Table 5, KIPP 사례에서 통제 상태 성취도 10번째 백분위의 음의 치료효과 비율 추정 bound는 공변량 없이 [0,0.16], 공변량 사용 [0,0.13]이고, 후자의 표에 표시된 95% 불확실성 범위는 [0,0.22]이다. 통제 상태 90번째 백분위에서는 공변량 사용 bound [0,0.59]로 넓다. 분모는 그 논문의 해당 조건부 학생 모집단이며, 이 수치를 공장에 전이하지 않는다. 핵심은 표본 오차의 구간과 결합을 식별하지 못해 발생하는 범위가 다른 것이라는 점이다. 출처 https://onlinelibrary.wiley.com/doi/full/10.3982/QE1273 (Table 5).

**TAKT에 대한 중요 변경:** 같은 세계의 경제 손실이 한 건도 없어야 한다는 판정 계약은 평균 차이와 별개이다. 시뮬레이터가 물리적으로 해석 가능한 공동 외생 세계를 명시했다면 그 모델 안에서 세계별 개선/피해 비율을 계산할 수 있다. 통계적 효율을 위해 임의의 전이 coupling을 채택했을 뿐이라면 피해 비율이나 특정 고장 반사실 주장은 그 coupling에 조건부이다. 평균 차이는 두 주변분포를 보존하는 결합이면 동일하나, 피해 비율은 그렇지 않다. 근거 https://doi.org/10.3982/QE1273 ; https://arxiv.org/abs/2111.06888 . 실제 공장에 대한 세계별 인과 주장 검증 데이터: not found.

## 6. (b) 2022년 베이지안 최적화: 기존 시드 재사용과 새 시드 탐색을 동시에 결정

Michael Arthur Leopold Pearce, Matthias Poloczek, Juergen Branke (2022), *Bayesian Optimization Allowing for Common Random Numbers*, Operations Research 70(6):3457–3472, https://doi.org/10.1287/opre.2021.2208 . 공개된 2019년 사전 원고 https://arxiv.org/abs/1910.09259 ; https://arxiv.org/pdf/1910.09259 . 수치 인용은 확인한 공개 사전 원고의 Table 1로 명시하며, 최종 게재 표와 동일한지 직접 대조하지 못했다.

### 6.1 시드를 블록/공변량이 아니라 획득 함수의 선택으로

[관행] \(x\)를 후보 레버/정책의 변수, \(r\)을 시드 세계, \(Y(x,r)\)를 평가 출력이라 하면 최적화 대상은

$$
x^*=\arg\max_x\mu(x),\qquad \mu(x)=E_r[Y(x,r)].
$$

보상 단위는 예를 들어 -비용/실행. 같은 r에서 결과가 상관될 수 있으므로 그 정보를 모델링한다. 논문은 Gaussian process와 CRN knowledge gradient를 통해 다음 평가할 (x,r)을 결정한다. 원리: https://doi.org/10.1287/opre.2021.2208 .

개념을 단순화한 모형(본 보고서의 요약 수식):

$$
Y(x,r)=\mu(x)+b_r+\eta_r(x)+e_r(x),
$$
$$
\operatorname{Cov}(Y(x,r),Y(x',r'))=
k_\mu(x,x')+1\{r=r'\}
[\sigma_b^2+k_\eta(x,x')+\sigma_e^2\,1\{x=x'\}].
$$

\(b_r\)는 세계 전체에 공통인 무작위 오프셋, \(\eta_r(x)\)는 세계별 후보 반응, \(e_r(x)\)는 white-noise형 세계-후보 잔차(같은 x,r을 완전히 재현하면 고정된 값이지 호출마다 새 노이즈가 아님), k는 공분산 커널, 분산의 단위는 출력 제곱이다. 이는 논문의 구조적 잡음 모형을 이해하기 위한 표기이며 모든 모형 상세를 동일하게 옮긴 것은 아니다. 원문 §3–4: https://arxiv.org/pdf/1910.09259 .

최대화 문제의 획득함수 개념:

$$
KG_n(x,r)=E_n[\max_{x'}\mu_{n+1}(x')\mid \text{다음 평가 }(x,r)]-
\max_{x'}\mu_n(x').
$$

\(\mu_n\)은 n회 평가까지의 posterior 평균, n은 평가 횟수, KG의 단위는 보상. 같은 시드의 평가를 추가해 후보간 차이를 명확히 할지 새 시드로 모집단 평균을 추정할지 고른다. 출처 https://doi.org/10.1287/opre.2021.2208 .

### 6.2 정량 사례 — 강한 공통 오프셋만 가정하면 실패

[실증] 공개 사전 원고 §7.4, Table 1: 30km×30km의 가상 도시에서 세 구급차 기지 위치를 선택하며, 세계 시드는 환자의 도착 위치와 시간을 정의한다. 모형은 1,800 시뮬레이션 시간 단위, 평균 30명의 환자 도착을 사용한다. AIS의 목적은 환자 이동시간 최소화이며 ATO(조립형 재고 모형)는 이익 최대화. 아래 표는 논문 표의 일부 수치를 원문의 보고 단위로 발췌했다(평균 ± 2 SE, N은 평가 예산). 비교율은 별도 계산이다. 절대 시간의 SI 단위 변환은 not found.

| 과제와 평가 예산 | KG | KGCRN-CS(단순 상관 가정) | KGCRN(세계별 bias 함수 포함) |
|---|---:|---:|---:|
| ATO, N=500 | 109.35 ± 1.88 | 120.99 ± 0.71 | 119.84 ± 1.13 |
| AIS, N=500 | 0.1498 ± 0.0011 | 0.1512 ± 0.0010 | 0.1482 ± 0.0010 |
| AIS, N=1,000 | 0.1455 ± 0.0010 | 0.1481 ± 0.0009 | 0.1436 ± 0.0008 |

원문(사전 원고, p.21 Table 1): https://arxiv.org/pdf/1910.09259 . ATO에서 KGCRN의 이익은 KG 대비 계산상 약 9.6% 높고, AIS N=1,000에서는 약 1.3% 짧은 시간. 단순 KGCRN-CS는 AIS에서 오히려 KG보다 약 1.8% 나쁜 시간이다. 이는 최적화 결과의 평균 성능 차이지 짝 분산 감소율이 아니다. 같은 사전 원고는 과도하게 이전 시드에만 집중하는 단순 공분산 가정이 AIS에서 부적절함을 논의한다. 출처 동일.

### 6.3 우리 기준판 재사용 문제에 적용

[제안] 15개 시드의 고정 기준판이 있을 때 후보마다 기준판을 재실행할 필요는 없으나, 같은 기준판을 수십 번 차용해도 독립적인 기준판 수는 늘지 않는다. 후보가 많아지면 기존 세계의 순위가 실제 세계 순위를 대변하는지 별도 확인해야 한다.

1. 탐색: 기존 공통 세계에서 후보 효과를 비용 효율적으로 탐색하고 일부 신규 세계를 추가한다. 후보별 결측 팔과 평가 비용을 남긴다.
2. 후보 봉인: 정책/레버·코드·장부·결합 종류·추정 대상을 잠근다.
3. 확인: 탐색에 사용하지 않은 독립 세계와 보지 않은 판 또는 원인 층에서 기준과 후보를 균형 있게 짝짓는다.
4. 같은 기준판을 공유하는 후보들의 효과는 세계별 벡터로 취급한다. 후보 A/B 간 효과 차이를 계산할 때 공통 기준은 상쇄되지만 각 효과의 불확실성은 여전히 연관되어 있다.
5. surrogate가 추정한 posterior 불확실성과 독립 확인에서의 Monte Carlo 구간을 별개로 저장한다.

원리와 근거: https://doi.org/10.1287/opre.2021.2208 ; https://arxiv.org/pdf/1910.09259 . 실제 TAKT에서 위 GP의 커널 적합성·비용 대비 이득은 not found. 당장 GP 구현을 필수화하지 않고 개발/검증의 세계 분리부터 적용한다.

## 7. (c) 얼마나 짝 분산 감소가 남는가 — 비교 가능한 숫자만 분리

### 7.1 단위가 맞는 결과의 비교표

| 연구/연도 | 비교 방법 | 보고 결과 또는 직접 도출 | 분모와 해석 | 전이 조건 |
|---|---|---|---|---|
| Yadav et al. 2026, RLJ Proposition 1 | 전체 공유 vs 독립 | 분산 2.25 vs 1.25, R=1.8, 증가 80% (논문 명시 보상에서 직접 도출) | 동일 가치 차이, 보상 단위² | 두 정책이 같은 상태 충격에 반대 방향 반응할 수 있음 |
| Yadav et al. 2026, Theorem 2 | depth-dependent vs 독립 | \(0\le R\le1\), 독립 분산 양수일 때; strict 조건 별도 | 동일 유한 MDP 가치 차이; 수학적 범위, 관측 범위 아님 | 전이표의 독립성 및 d 이후 모든 상태에서 동일한 정책 |
| Srivastava et al. 2013, JCP Fig.2 | CFD vs 순차 CRN | SE 비 약 1/2, 분산비 약 1/4 (직접 환산) | 작은 모수 변화의 민감도 추정, 동일 반복수 | 반응 채널이 정의된 점프 모형 |
| Srivastava et al. 2013, JCP Fig.11 | CFD vs 순차 CRN | 빠른 종 C SE 비 1/3 미만, 분산비 1/9 미만; 종 G는 비슷 | 화학 종별 민감도 추정; 보편적 범위 아님 | 채널별 민감도와 시간 규모에 따라 다름 |
| Srivastava et al. 2013, JCP Fig.12 | CRP vs CRN | t=5초 이후 CRP가 더 큰 SE; 정확한 비 not found | 같은 모형, 민감도 SE | 공통 위험시간만으로 최적성 보장 안 됨 |
| Gholami & Ilie 2023, Entropy | CRN/CRP/CFD | 1%, 2%, 5% 수준 perturbation을 사용하는 민감도 설정; 방법별 보편 VRF not found | 모수 변화 비율, 분산 감소율 아님 | 작은 모수 변화 |
| Lorberbom et al. 2021, NeurIPS | 학습형 결합 vs 역 CDF/Gumbel | 특정 단일 전이 시험 분산 감소; 정확한 표 수치 not found | 합성 상태 전이별 치료효과 분산 | 동일 주변 확률, 평가 reward, 학습분포 |
| Jelinčič et al. 2024/25, arXiv | adaptive VBT 기반 vs 고정 스텝 | 수렴 차수 >2배; 별도 MCMC 함수 평가 약 1/10 | solver 수렴 및 함수 호출 수; CRN 분산비 아님 | Brownian 경로·정리의 시간 조건 |
| Pearce et al. 2022, Operations Research (2019 공개 원고 표) | KGCRN vs KG | ATO 이익 약 +9.6%, AIS 시간 약 -1.3%; 단순 CS 가정은 AIS +1.8% | 최적화 결과 평균; 짝 분산 아님 | 시드별 정책 반응이 적절히 모델링됨 |

각 행 원문: https://arxiv.org/html/2605.04732v1 ; https://people.math.wisc.edu/~dfanderson/papers/2013_SrivastavaAndersonRawlings.pdf ; https://doi.org/10.3390/e25081168 ; https://arxiv.org/abs/2111.06888 ; https://arxiv.org/abs/2405.06464 ; https://arxiv.org/pdf/1910.09259 . 이 표는 연구 간 pooled effect size나 메타분석이 아니다. 특히 화학 연구에서 분모는 독립난수가 아니라 기존 순차 CRN이다. 원 연구에서 IRN 대비 분산값이 주어지지 않은 경우 그 값을 역산할 수 없다.

### 7.2 분산 감소가 얼마나 보존되는지 진단하는 추가 수식

[직접 도출] 같은 주변분포가 유지되는 한, 독립의 차이 분산 \(V_I=\sigma_A^2+\sigma_B^2\), 결합 m의 분산 \(V_m=V_I-2\operatorname{Cov}_m(Y_A,Y_B)\). 따라서

$$
R_m=\frac{V_m}{V_I},\quad VRR_m=1-R_m,\quad
VRF_m=1/R_m.
$$

분산 단위는 KPI 단위², 비율은 무차원. 기존 순차 동일 시드를 S, 의미 결합을 K, 위험시간 결합을 C, 깊이 결합을 DD로 표시한다. **기존 방식 대비 추가 이득** \(V_S/V_m\)과 **독립 대비 총 이득** \(V_I/V_m\)은 다른 수치다. 기준 \(V_I=0\) 또는 분모 0인 경우 비율을 NA 또는 이론적 극한으로 따로 표시한다. 원리: https://arxiv.org/html/2605.04732v1 .

[제안/직접 도출] 이벤트 로그에서 같은 주소 raw-bit 일치율을 \(q(t)=M(t)/N(t)\)로 두자. N(t)는 사전 정의된 공유 기회 수, M(t)는 그중 동일 raw bits인 수, 단위는 무차원. 미매칭·양쪽 미사용·한쪽만 사용·의도적으로 분리한 기회 수를 함께 기록한다. q는 출력 상관계수 \(\rho\)와 다르다. 예를 들어 명시적으로 반대 보상의 MDP에서 q=1이어도 R=1.8이다. 상태나 경로 분기 이후의 시간별 출력 상관 \(\rho(t)\) 및 누적 차이 분산 \(V_m(t)\)을 별도로 산출한다. 분산비는 스냅샷 시각마다 같은 KPI와 horizon 절단 규칙을 사용한다. 근거 https://arxiv.org/html/2605.04732v1 .

[직접 도출] 점프 모델의 상수 강도 분석적 기준: \(\lambda_B=2,\lambda_A=3\) [사건/시간 단위], H=10 시간 단위. 각각의 기대 사건 수는 20,30. 독립이면 \(D=N_A-N_B\)의 분산 50 [사건²]. split coupling에서는 공통 포아송(평균 20)이 소거되고 잔여 포아송(평균 10)만 남아 분산 10, R=0.2, VRR=80%, VRF=5. 이 단순 모형에서 채널별 CRP도 \(Y(30)-Y(20)\)이므로 같은 분산을 얻는다. 이는 이론적 단위시험이며 상태 의존 네트워크 실측은 아니다. 원리 https://doi.org/10.3390/e25081168 ; https://doi.org/10.1063/1.4790650 .

### 7.3 정책 변경의 강도와 시간에 따라 효과를 층화

[제안] 동일한 외생 세계에서 다음 축을 사전 고정한다.

| 축 | 소규모 변경 | 대규모 변경 | 검증 의도 |
|---|---|---|---|
| 정책 변경 | 고장률/정비 임계값의 작은 변화 | 도크 순서·배차·교체 유무 변경 | 작은 민감도에서 얻은 coupling 효과의 외삽 여부 |
| 시간 | 1회 결정 이후 짧은 rollout | 전체 8.6일 내부 horizon | 상태 분기 및 공통 상태 회복 측정 |
| 고장 유형 | 상태 독립 주입 | 노출/정비에 의존하는 고장 | 외생 원인과 내생 위험 분리 |
| 결과 | 사건 수·연속 비용 | 정시율·희귀 해결 여부·안전 제약 | 임계값·이산화로 인한 공분산 변화 |
| 계산 | 개별 실행 키 기반 | 두 팔 동시 CFD 및 지연 경로 | 동일 계산시간 대비 실제 효율 |

근거: https://doi.org/10.1063/1.4790650 ; https://doi.org/10.3390/e25081168 ; https://arxiv.org/html/2605.04732v1 ; https://arxiv.org/abs/2405.06464 . 우리 특정 층의 전이 확률·변화율·효율 실측: not found.

## 8. (a,c) 통계와 ML 평가의 최근 교훈: 모집단·시드·공통 기준판의 불확실성

### 8.1 분산원 자체를 실험 설계에 포함

Xavier Bouthillier, Pierre Delaunay, Mirko Bronzi, Assya Trofimov, Brennan Nichyporuk, Justin Szeto, Nazanin Mohammadi Sepahvand, Edward Raff, Kanika Madan, Vikram Voleti, Samira Ebrahimi Kahou, Vincent Michalski, Tal Arbel, Chris Pal, Gael Varoquaux, Pascal Vincent (2021), *Accounting for Variance in Machine Learning Benchmarks*, MLSys 3, https://proceedings.mlsys.org/paper_files/paper/2021/hash/0184b0cd3cfb185989f858a1d9f5c1eb-Abstract.html ; 공개 원고 https://arxiv.org/abs/2103.03098 . 저자 표기는 공식 proceedings 기준이다.

[실증] 이 연구는 데이터 샘플링·초기화·증강·하이퍼파라미터 선택 등 복수 분산원이 ML 비교를 좌우함을 평가하며, 다섯 가지 과제/구조를 분석하였다. 여러 변동원을 반영하는 근사 추정량이 해당 실험에서 이상적 추정량을 더 잘 근사하고 계산 비용 51배 절감을 보고한다. 이는 CRN의 직접 분산비가 아니라 전체 ML 평가 절차에 대한 계산 비용의 특정 비교이다. 출처 공식 초록: https://proceedings.mlsys.org/paper_files/paper/2021/hash/0184b0cd3cfb185989f858a1d9f5c1eb-Abstract.html .

[제안] TAKT의 무작위 세계를 최소 세 계층으로 관리한다: (i) 실제 배포 운영 조건/시나리오, (ii) 조건 내 외생 실현 시드, (iii) 정책 또는 AMS 모델의 학습·탐색 시드. 단일 봉인 모델에 대한 성능이면 (iii)를 고정하고 그 조건을 명시한다. 매번 재학습하는 알고리즘의 성능이면 학습 시드까지 독립 클러스터로 반복한다. 시드 여러 개가 동일 수요 프로파일·동일 스냅샷을 공유할 때 해당 프로파일/스냅샷에 조건부인지, 모집단에 일반화하는지 명시한다. 원리 https://arxiv.org/abs/2103.03098 .

### 8.2 층화된 평가와 꼬리 분포

Rishabh Agarwal, Max Schwarzer, Pablo Samuel Castro, Aaron C. Courville, Marc Bellemare (2021), *Deep Reinforcement Learning at the Edge of the Statistical Precipice*, NeurIPS 34, https://papers.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; 저자 프로젝트 https://agarwl.github.io/rliable/ ; 공개 코드 https://github.com/google-research/rliable .

[관행] 논문 및 rliable은 점 추정만의 순위를 피하고 층화 bootstrap 구간, performance profile, IQM(중앙 50%의 평균), probability of improvement 등을 함께 제시한다. 이들은 다양한 게임/태스크의 평가를 위한 도구이다. https://github.com/google-research/rliable .

[제안] 우리 KPI의 단위가 비용과 %p처럼 서로 다르면 무작정 표준화해 하나의 IQM으로 합치지 않는다. 실제 비용 총합/평균은 이상치 또는 희귀 손실도 의미 있으므로 IQM은 보조 지표일 뿐이다. 공통 기준 대비 큰 손실을 꼬리로 보존한다. 평가 벡터에서 고장 유형이나 판을 균등 가중하는 benchmark 평균과 실제 배포 가중 평균을 분리한다.

실제 배포의 층 확률 \(w_h\ge0,\sum_h w_h=1\), 층 내 독립 세계 수 \(n_h\), 차이 \(D_{hr}\)이면 [직접 도출/제안]:

$$
\widehat\Delta=\sum_h w_h\bar D_h,\quad
\bar D_h=\frac{1}{n_h}\sum_rD_{hr},\quad
\widehat{\operatorname{Var}}(\widehat\Delta)=
\sum_h\frac{w_h^2s_{D,h}^2}{n_h}
$$

마지막 식은 층 사이 독립·가중치 고정 가정이다. \(s_{D,h}^2\)는 n_h−1 분모의 짝 표본분산. 동일 잠재 수요 세계/스냅샷이 여러 층에 걸쳐 재사용되면 층별 공분산을 포함하거나 상위 클러스터를 함께 재표본화한다. 가중치가 추정값이면 그 불확실성도 따로 전달한다. 문헌의 층화 평가 원리 https://papers.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; 분산/모집단 원리 https://arxiv.org/abs/2103.03098 .

[직접 도출 예시, 실측 아님] 희귀 원인 층 1의 배포 확률이 0.01이고 층 0이 0.99, 층별 평균 효과가 각각 +20과 -1 비용 단위라면 동일 개수 과표집 평균은 +9.5지만 배포 가중 평균은 \(0.01(20)+0.99(-1)=-0.79\) 비용 단위이다. 따라서 과표집 자체는 정확한 희귀 층 평가에 유용해도, 배포 평균의 부호를 바꿀 수 있다. 실제 배포 가중치: not found. 위 값은 계산 예시.

### 8.3 공통 기준판의 벡터와 resampling

[직접 도출] 비용 기준 \(D_{1r}=B_r-A_{1r},D_{2r}=B_r-A_{2r}\)라 하면

$$
\operatorname{Cov}(D_1,D_2)=\operatorname{Var}(B)
-\operatorname{Cov}(B,A_1)-\operatorname{Cov}(B,A_2)
+\operatorname{Cov}(A_1,A_2).
$$

각 항의 단위는 비용². 같은 기준 실행을 재사용하면 독립이라는 가정이 일반적으로 성립하지 않는다. 평가에서는 동일 세계에 대한 모든 후보 벡터를 함께 재표본화하며, 실제 평가 시드의 중복을 세계 ID로 식별한다. (공분산 항등식 직접 도출, 관련 MDP 정리 https://arxiv.org/html/2605.04732v1 ; 시드 재사용 모델 https://doi.org/10.1287/opre.2021.2208 .)

[관행/제안] rliable 라이브러리의 get_interval_estimates는 score dictionary, metric 함수, 층화 bootstrap 등을 제공한다. 공식 코드 https://github.com/google-research/rliable/blob/master/rliable/library.py . 일반적인 알고리즘 점수표에 대한 기본 구현이 TAKT의 공유 기준·짝·중첩 세계 구조를 자동으로 알아내는 것은 아니다. 원시 결과를 독립 알고리즘별 표로 따로 bootstrap하지 말고, 이미 짝지은 D 또는 세계별 전체 후보 벡터를 하나의 관측 클러스터로 구성한다. 동일 평가 세계에 대한 복수 고장 순간과 복수 KPI를 독립 행으로 늘리지 않는다.

### 8.4 손실 없는 비율의 분모와 결합 의존성

[제안] 경제적 비열등을 주장할 때 배포 가중 평균 차이 \(\Delta\)와 별도로

$$
q_{\rm harm}=\sum_hw_h\,\Pr(D_{hr}<-\delta\mid h),\qquad
q_{\rm improve}=\sum_hw_h\,\Pr(D_{hr}>\delta\mid h).
$$

\(\delta\ge0\)는 사전 정의한 실무 비용 마진 [비용/실행 또는 KPI 단위]. 분모는 독립 외생 세계이고, 두 값은 합성 세계 결합에 조건부인 확률이다. 여러 사건을 독립 표본으로 취급하지 않는다. 0건 손해 관측은 유한 표본에서의 관찰이지 모든 미래 세계에 대한 논리적 보증이 아니다. 효과 분포와 평균의 식별 차이 https://doi.org/10.3982/QE1273 ; 결합 의존성 https://arxiv.org/abs/2111.06888 .

## 9. (d) 공개 자료·벤치마크·접근 조건

| 자료 | 공개 원문/코드 | 접근·재사용 조건 및 검증 범위 | TAKT에 쓸 수 있는 부분 |
|---|---|---|---|
| Yadav et al. 2026 rollout | https://arxiv.org/html/2605.04732v1 ; https://rlj.org/papers/yadav2026using | arXiv HTML의 표시 라이선스 CC BY-NC-ND 4.0, 연구 아이디어 참고; 저자 전체 실행 코드 및 원시 표 not found | §3.1의 알고리즘을 자체 작성, 반례와 정책 복귀 시험 |
| LUDOpy | https://github.com/SimonLBSoerensen/LUDOpy ; https://github.com/SimonLBSoerensen/LUDOpy/blob/master/LICENSE | 공개 Python 게임 시뮬레이터, MIT; 2026 논문의 CRN 래퍼 자체와 데이터는 별도 확인 필요 | 분기·가변 게임 길이·상태 전이의 작은 벤치마크 |
| Gholami & Ilie 2023 | https://doi.org/10.3390/e25081168 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10452982/ | 원문 공개; Data Availability에 새 자료 미생성 명시, 정확한 실험 코드/paired raw data not found | CRP/CFD 수식, 작은 모수 변화 fixture를 재구현 |
| Srivastava et al. 2013 | https://people.math.wisc.edu/~dfanderson/papers/2013_SrivastavaAndersonRawlings.pdf ; https://doi.org/10.1063/1.4790650 | 저자 공개 열람 원문, 출판물 저작권과 코드 라이선스는 별개, 원시 쌍 자료 not found | 반응 모형·정량 비교의 기준 |
| Diffrax | https://github.com/patrick-kidger/diffrax ; https://github.com/patrick-kidger/diffrax/blob/main/LICENSE ; https://docs.kidger.site/diffrax/api/brownian/ | Apache-2.0, VBT와 Brownian control API 공개 | 공통 연속 환경장, 경로의 비시간순 조회·분할 일관성 테스트 |
| JAX | https://docs.jax.dev/en/latest/jep/9263-typed-keys.html ; https://github.com/jax-ml/jax ; https://github.com/jax-ml/jax/blob/main/LICENSE | 공개 구현, Apache-2.0(배포 시 LICENSE 확인); typed key 및 fold_in 설계 참조 | TS 엔진의 타입 분리·순서 독립 RNG API 설계, 직접 의존은 불필요 |
| Lorberbom et al. 2021 | https://arxiv.org/abs/2111.06888 ; https://proceedings.neurips.cc/paper/2021/hash/e143c01e314f7b950daca31188cb5d0f-Abstract.html | 논문 공개; 이 조사에서 실험 전체 재현 코드·명시적 코드 라이선스·원시 sepsis pair data not found | 명목 범주의 확률 결합과 검증용 합성 reward |
| Pearce et al. 2022 | https://doi.org/10.1287/opre.2021.2208 ; https://arxiv.org/pdf/1910.09259 | 사전 원고 공개 및 출판사 e-companion 안내; 전체 paired raw data와 확인된 코드 라이선스 not found | 기존 세계·신규 세계의 평가 배분, 시드 편향 stress test |
| rliable | https://github.com/google-research/rliable ; https://github.com/google-research/rliable/blob/master/LICENSE ; https://agarwl.github.io/rliable/ | Apache-2.0; 공개 repo는 2025-10-15 archive/read-only 표시, 버전 고정 후 참조. Colab/원 저자 자료 링크 공개, 해당 데이터의 개별 조건 별도 확인 | 층화 구간·성능 분포, 짝 및 클러스터 단위는 별도 구현 |
| Frandsen & Lefgren 2021 | https://onlinelibrary.wiley.com/doi/full/10.3982/QE1273 ; https://www.nber.org/papers/w24616 | 공개 논문, 출판사 supporting information의 Data and Programs ZIP 안내; ZIP 내부 원 학생 데이터의 재사용 조건 직접 확인 못함: not found | 효과 분포의 식별 범위, 가정 민감도 분석 |

공개 열람 가능성과 소스 코드의 수정·재배포 권한은 같은 말이 아니다. 위 목록 중 원문만 열람한 연구는 독립적으로 알고리즘을 구현하고, 코드나 데이터의 재배포 전에 실제 버전의 라이선스를 확인한다. 우리 자동차 물류와 공장 원인별 공통난수의 공개 ground-truth 쌍 데이터: not found.

## 10. (e) 우리 시뮬레이션용 재현 시험 — 반증을 위한 새 비교군

### 10.1 기존 일반 조사에 추가할 팔

[제안] 기존 보고서의 독립/동일 시드/발생원별/개체별/의미 주소형 CRN 비교는 유지한다. 본 보고서는 다음 팔을 별도 추가한다. 각 팔에서 다른 것은 난수 결합뿐이며 각 개별 정책의 주변 동역학, 장부, 초기 스냅샷 선택 규칙은 동일해야 한다.

| 팔 | 결합 방식 | 목적 | 비교 범위 |
|---|---|---|---|
| I | 독립난수, 같은 모형의 독립 키 | 분산 기준 | 모든 실험 |
| S | 현행 동일 seed 구현 | 현행 효과 | 모든 실험 |
| K | 의미 주소·개체/사건 기회별 공통 U, 조건부 역변환 | 기존 일반 조사 기준 | 모든 실험 |
| P | 위험시간 CRP | 서로 다른 사건 횟수·순서에서 채널 결합 | 적합한 점프/위험 채널 |
| F | split coupling/CFD | 공통 위험과 잔여 위험 분리 | 동일 의미·예측가능 강도의 채널 |
| T | (상태,행동,단계,세계) 전이 표 완전 공유 | 제어 분야의 전체 결합 | 고정 시간 epoch의 적합한 축약 MDP |
| DD | 정책 분기 전반 독립 + 공통 rollout 후반 전이 표 공유 | 2026 정리의 조건부 비교 | 단일 레버/단일 행동 계획 |
| G | 고장 범주별 Gumbel-max | 명목 범주 순서 민감성 비교 | 상태 의존 범주 확률 모형 |
| W | 동일 연속 경로의 물리시각 조회 | 솔버 step 변화 내성 | Brownian 모형이 실제 사용된 경우 |

출처(비교군의 이론/구현 근거): https://arxiv.org/html/2605.04732v1 ; https://doi.org/10.3390/e25081168 ; https://doi.org/10.1063/1.4790650 ; https://arxiv.org/abs/2111.06888 ; https://docs.kidger.site/diffrax/api/brownian/ . 전체 엔진에서 모든 팔을 무조건 실행하지 않는다. 모델 가정이 충족되지 않는 팔은 not applicable로 기록하고 이유를 남긴다. 독립·동일 seed·기존 의미 키의 결과는 이미 검증됐다 가정하지 않는다.

### 10.2 개발·홀드아웃 계획

[제안: 아래 판·표본수·마진은 본 보고서의 잠정 설계값이지 외부 검증 기준이나 실제 실행 결과가 아니다.]

| split | 판/고장 | 기준 및 후보 | 독립 세계 |
|---|---|---|---|
| unit | 아래의 작은 점프/MDP/경로 fixture | 알려진 분석 해 | 100,000 복제 또는 정확 열거; 제안값 |
| pilot logistics | EU-LEIPZIG | 현재 가동 정책 vs 하나의 배차 변경; 작은 모수 변경도 별도 | 64개 세계, 분산/실행시간 추정용 |
| pilot AMS | 기존 설비/소모품 원인 | 현재 분석·레버 vs 후보 정책, 별도 단일 유지보수 행동 | 원인별 64개 독립 주입 이전 세계를 목표로 하되 실제 예산에 맞춰 사전 확정 |
| confirm logistics | 봉인된 Leipzig 신규 세계 + 기존 개발에 사용하지 않은 다른 판, 우선 Škoda를 제안 | 사전 잠근 기준/후보 정책 | 판별 128개 세계를 초기 계획, 필요한 n은 pilot에서 확정 |
| confirm AMS | 봉인된 신규 스냅샷/원인 조합; 개발에 사용하지 않은 원인 층 최소 1개 | 사전 잠근 기준/후보 | 층별 최소 필요 n을 pilot에서 확정; 희귀 층 과표집 후 배포 가중치 별도 |
| stress | 강한 배차 순서 변경, 빈 복귀 제거 등 및 교체가 고장 수명을 바꾸는 경우 | 같은 기준 정책 | 독립·의미 키·가능한 위험 결합 |

실제 현재 코드와 보유 시드 목록을 읽지 못했으므로 Škoda 또는 특정 고장층이 진정한 holdout인지 확인되지 않았다. 이미 개발에서 사용한 판이면 다른 미사용 판 또는 사전 생성한 신규 운영조건으로 교체해야 한다. holdout 배정, 가중치, 정책 버전, 비용 장부, 목표 정밀도를 pilot 이후 결과를 보지 않은 확인 단계 전에 고정한다. 내부 실제 계산 예산과 시드 목록: not found. 방법 근거 https://doi.org/10.1287/opre.2021.2208 ; https://proceedings.mlsys.org/paper_files/paper/2021/hash/0184b0cd3cfb185989f858a1d9f5c1eb-Abstract.html .

### 10.3 분석적으로 답을 아는 단위 시험과 실행 코드

[제안] 다음 Python 3 표준 라이브러리만 쓰는 fixture는 이 보고서의 자체 작성 코드이다. 3.4·7.2의 포아송/베르누이와 2.3의 반례를 수치로 재현할 수 있다. 일반 보고서의 단순 개체 재정렬 toy를 반복하지 않고, 위험 결합 및 음의 공분산을 별도 검증한다. 정확한 목표값은 위 수학식에서 도출된 것이며 아래 코드를 실제 TAKT에서 실행하지 않았다. 이 코드 자체도 이번 조사에서는 실행하지 않았고 예상값을 실행 결과로 표기하지 않는다.

~~~python
import math
import random
import statistics as st

N = 100_000
BASE = 115_000_000

def poisson(rng, mu):
    # Product algorithm for these small fixed means only.
    lim = math.exp(-mu)
    p, k = 1.0, 0
    while p > lim:
        p *= rng.random()
        k += 1
    return k - 1

def paired_counts(r, mode):
    # Separate independent generator per replication/channel/role.
    # Here integers are collision-free by construction for fixed bounds.
    seed = BASE + 32 * r
    if mode == "I":
        b = poisson(random.Random(seed + 0), 20.0)
        a = poisson(random.Random(seed + 1), 30.0)
    elif mode == "P":
        # Fixed-rate common reaction path: Y(20), Y(30).
        b = poisson(random.Random(seed + 2), 20.0)
        a = b + poisson(random.Random(seed + 3), 10.0)
    elif mode == "F":
        common = poisson(random.Random(seed + 4), 20.0)
        b = common
        a = common + poisson(random.Random(seed + 5), 10.0)
    else:
        raise ValueError(mode)
    return b, a

def paired_bernoulli(r, mode):
    seed = BASE + 32 * r
    u = random.Random(seed + 6).random()
    v = u if mode == "K" else random.Random(seed + 7).random()
    return int(u < .10), int(v < .12)

def opposed_mdp(r, mode):
    seed = BASE + 32 * r
    s = int(random.Random(seed + 8).random() < .5)
    t = s if mode == "T" else int(
        random.Random(seed + 9).random() < .5)
    return (2, 3)[s], (4, 2)[t]

def metrics(pairs):
    b, a = zip(*pairs)
    d = [x-y for x,y in zip(a,b)]
    return {
        "n": len(d),
        "mean_B": st.mean(b), "mean_A": st.mean(a),
        "var_B": st.variance(b), "var_A": st.variance(a),
        "mean_D": st.mean(d), "var_D": st.variance(d),
    }

for name, f, modes in [
    ("poisson", paired_counts, ("I", "P", "F")),
    ("bernoulli", paired_bernoulli, ("I", "K")),
    ("opposed_mdp", opposed_mdp, ("I", "T", "DD")),
]:
    out = {m: metrics([f(r, m) for r in range(N)]) for m in modes}
    v0 = out["I"]["var_D"]
    for m in modes:
        out[m]["R"] = out[m]["var_D"] / v0
        out[m]["VRR"] = 1 - out[m]["R"]
    print(name, out)
~~~

注意: Python random.Random은 fixture를 위한 재현용 도구이며 실제 엔진의 RNG 독립성 보증으로 쓰는 코드는 아니다. 아래는 정확한 해(표본 실행값 아님)이다. 코드의 D는 A-B로 통일했으므로 MDP는 0.5(앞선 논문 X의 부호와 반대)이고 분산은 같다.

| fixture | 모드 | E[B], E[A] | E[D] | Var(D) | R |
|---|---|---|---:|---:|---:|
| 포아송 | I | 20,30 | 10 | 50 | 1 |
| 포아송 | P/F | 20,30 | 10 | 10 | 0.2 |
| Bernoulli | I | 0.10,0.12 | 0.02 | 0.1956 | 1 |
| Bernoulli | K | 0.10,0.12 | 0.02 | 0.0196 | 약 0.1002 |
| 반대 보상 MDP | I/DD(d=H) | 2.5,3 | 0.5 | 1.25 | 1 |
| 반대 보상 MDP | T | 2.5,3 | 0.5 | 2.25 | 1.8 |

수식 근거 https://doi.org/10.3390/e25081168 ; https://arxiv.org/html/2605.04732v1 . 본 fixture는 상태 독립 상수 강도에 대한 검증에 불과하다. 다음 단계에서는 양 팔 각각의 누적 위험시간이 달라지는 상태 의존 birth/death 또는 고장/교체 모형을 추가하고 직접 독립 실행과 주변분포를 검증한다.

### 10.4 실제 엔진의 결정론적·통계적 시험 항목

| ID | 조작 | 통과 조건(제안) | 실패 시 의미 |
|---|---|---|---|
| A01 | 무관한 다른 개체 이벤트를 삽입/삭제, 사건 큐의 동률 정렬을 재배치 | 변경 대상과 무관한 의미 키 raw bits가 일치; 실행 상태가 논리적으로 동등한 경우 결과도 동일 | RNG 호출 순서 의존 |
| A02 | 가동 노출만 변경, 같은 고장 위험 임계값 | 동일 채널의 누적 위험 기준 첫 사건이 일치하고 각 팔의 달력 시간은 다를 수 있음 | 고장 발생시각을 잘못 강제 |
| A03 | 고장 예방으로 한 팔에서 실제 사건이 없음 | 사건 없는 팔에도 잠재 기회·노출 규칙이 정의되어 있고 다른 채널에 영향 없음 | 정책 고유 사건을 잘못 정렬 |
| A04 | 정책별 강도와 공통/잔여 강도를 계측 | 채널마다 주변 총 강도 일치, 음수/중복 사건 없음 | 결합에 의해 실제 법칙이 변함 |
| A05 | DD 반례 및 공통 suffix가 있는 합성 MDP | 반례에서 전체 공유 악화 허용, 조건 충족한 DD는 독립보다 비증가(분석해/오차 범위) | 이론이 요구하는 주소 또는 정책 동일 조건 위반 |
| A06 | 고장 상태의 명목 범주 순서를 permute | 같은 범주 ID에 Gumbel 잠재변량을 배정하면 대응 유지; 각 범주의 주변 확률 동일 | category order에 우연히 의존 |
| A07 | Brownian 경로 구간을 [s,u]에서 [s,t],[t,u]로 분할·역순 질의·restore | 정의된 허용오차 안에서 합성 일관성과 재생; 경로 타입 동일 | 물리시간 난수 경로 위반 |
| A08 | planning branch 및 실제 eval 세계 교차 접근 감시 | 미래 평가 난수나 정답 원인에 접근 0건 | 미래정보 누출로 효과 추정 무효 |
| A09 | 공유 기준판 복수 후보 및 희귀 고장 과표집 | 세계별 전체 후보 벡터 및 상위 클러스터 유지, 층별 가중치를 명시 | 독립 표본 부풀리기/모집단 왜곡 |
| A10 | 결합 모드를 바꾸고 단일 정책의 주변분포 비교 | 사전 지정된 평균·분위수·발생률·주요 상관 구조의 동등성 허용범위 내; 물리 불변식 통과 | CRN 효과가 아니라 모형 변경 |

근거: 위험 과정 https://doi.org/10.3390/e25081168 ; rollout https://arxiv.org/html/2605.04732v1 ; 명목 범주 https://arxiv.org/abs/2111.06888 ; 연속 경로 https://arxiv.org/abs/2405.06464 ; 키 API https://docs.jax.dev/en/latest/jep/9263-typed-keys.html ; 최적화 https://doi.org/10.1287/opre.2021.2208 . A01–A10은 위 근거를 TAKT의 시험 계약으로 번역한 제안이다. 실제 허용오차와 운영규칙은 not found. 정책 변경으로 이벤트 상태가 달라진 경우 raw bits와 결과 값 자체를 혼동하지 않는다.

### 10.5 표본·계산 예산과 평가 기록

[제안] pilot에서 층별 \(s_{D,h}\)와 평균 짝 실행시간 \(c_h\) [초/짝]을 얻고, 원하는 Monte Carlo 오차와 총 실행 시간에 맞춰 확인의 n_h를 고른다. 독립 층 및 고정 가중치에서 목표 \(\operatorname{Var}(\widehat\Delta)\)를 최소화하고 \(\sum_h c_h n_h=C_{\rm budget}\)을 만족하는 연속 근사 할당은

$$
n_h\propto \frac{w_h\sigma_{D,h}}{\sqrt{c_h}}.
$$

이는 8절의 가중 분산식에서 라그랑주 승수로 직접 도출한 이상적인 할당(정수·최소 희귀층 표본·안전 기준 별도)이다. 64/128은 계획 초깃값에 불과하다. 미래 시드의 무작위 선택과 후보 고정을 사전등록하고 효율 차이에 대한 불확실성을 확인한다. 복수 분산원과 시드 선택 근거 https://arxiv.org/abs/2103.03098 ; https://doi.org/10.1287/opre.2021.2208 .

[제안] 평가 원장은 이전 Q115 일반 보고서의 필드에 다음의 새로운 필드를 더한다.

~~~text
couplingModelId, couplingPurpose(mean_estimation|physical_counterfactual),
causalAssumptionId, marginalLawVersion,
sourceChannelId, hazardClock, cumulativeHazard,
opportunityId, sharedIntensity, residualIntensityB, residualIntensityA,
transitionStateKey, actionKey, decisionEpoch, rolloutDepth,
commonRolloutPolicyHash, independentPrefix, environmentPathId,
physicalInterval, pathTolerance, pathIntegralType,
categoryId, probabilityVectorHash, categoryCoupling,
trainingSeedId, scenarioParentId, snapshotParentId,
worldClusterId, baselineRunId, candidateVectorId,
stratumWeightSource, weightUncertainty, holdoutSeal,
marginalCheckResult, alignedDrawCount, expectedSharedCount,
pairedVariance, varianceReference, effectiveComputeCost,
deltaMean, harmRateConditionalOnCoupling, uncertaintyMethod
~~~

모형 ID/결합 목적이 없으면 평균 효과와 세계별 피해율을 같은 근거로 볼 수 없다. 계획/실행의 RNG 접근 제약과 채널 식별자, 공통 기준판의 묶음을 저장한다. 근거 https://arxiv.org/abs/2111.06888 ; https://doi.org/10.3982/QE1273 ; https://arxiv.org/html/2605.04732v1 .

### 10.6 확인 표와 반증 기준

[제안] 동일 independent world cluster 단위의 bootstrap 또는 사전 고정한 독립 반복 추정으로 아래 값을 계산한다. 공통 baseline을 사용하는 모든 후보 차이 벡터 및 층을 묶어 재표본화한다. 효율은 \(E_m=(V_Ic_I)/(V_mc_m)\)로, c는 비교 짝 평균 wall time. 동일 계산 예산에서 E_m>1이 분산 감소에 유리하다(큰 n 근사, 직접 도출).

| 검증 대상 | 사전 판정 예시 | 반증/무효 |
|---|---|---|
| 주변분포 보존 | 정책별 정의·물리 불변식·분포의 사전 동등성 범위 검증 | 평균 또는 주요 조건부/공동 분포가 원래 목표에서 벗어나면 해당 결합 무효, VRR이 높아도 채택 금지 |
| 정확한 의미 공유 | 의도된 공유 raw bits 및 위험시계/범주/환경장 불일치 0 | 단일 불일치라도 수정 전 '동기화됨' 판정 금지 |
| 위험시간 및 split의 추가 효과 | holdout에서 K 대비 \(V_K/V_F>1\) 및 95% 구간 하한>1 | 상한<1이면 개선 주장 반증, 1을 포함하면 미확정. 실제 강도 모델 부적합시 별도 실패 |
| 깊이 공유의 이득 | 정리 조건 충족 fixture에서 독립 대비 비증가; 실제 국소 비교에서는 별도 VRF 구간 | 조건을 모두 충족하는 분석적 시험에서 위반하면 구현 오류 의심. 일반 DES에서 효과가 없으면 전이 실패 |
| 동일 계산시간 효율 | 주 KPI의 E_m 구간 하한>1, 또는 재현성만을 위한 별도 채택 근거 | E_m이 낮으면 효율을 이유로 채택하지 않는다 |
| 배포 효과 | 별도 잠금된 기준과 독립 검증에서 평균 개선/제약 충족 | holdout 효과가 사라지거나 손실/안전 계약 위반 시 정책 채택 보류 |
| 세계별 무손실·인과 해석 | 물리적으로 승인한 결합에서 평가하고 대체 허용 coupling으로 민감도 점검 | 결합 선택에 따라 피해/개선 비율 결론이 역전되면 무조건적 세계별 효과 주장을 폐기 |
| 희귀 층 | 층별 결과와 배포 가중치(및 출처/불확실성) 명시 | 가중치 미상일 때 전체 배포 개선 수치를 만들지 않음 |

95%와 하한 기준은 본 보고서 제안이며 문헌이 요구하는 보편 표준이 아니다. 실제 margin과 안전·법적 조건은 기존 판정 계약을 따르고 알려지지 않은 값은 not found. 여러 후보·여러 주장을 같은 확인 세트에서 판정한다면 동시 오류 관리 계획을 사전 고정한다. 평균 개선, 결합 효율, 실제 물리적 해결, 세계별 인과 주장을 독립적으로 승인한다. 근거 https://arxiv.org/html/2605.04732v1 ; https://doi.org/10.3982/QE1273 ; https://doi.org/10.1287/opre.2021.2208 ; https://agarwl.github.io/rliable/ .

결과표(미실행):

| split / 층 | mode | 독립 n | mean D [CI] | Var(D) | R vs I | V_K/V_m | E_m | 정렬 오류 | 주변분포 | 피해율 및 coupling | 판정 |
|---|---|---:|---|---|---|---|---|---|---|---|---|
| pilot logistics | I/S/K/P/F | 계획 | 미측정 | 미측정 | 미측정 | 미측정 | 미측정 | 미측정 | 미측정 | 미측정 | pending |
| confirm logistics | 적합 모드 | 사전 확정 | 미측정 | 미측정 | 미측정 | 미측정 | 미측정 | 미측정 | 미측정 | 미측정 | pending |
| confirm AMS | I/S/K/P/F/T/DD/G 중 적합 모드 | 사전 확정 | 미측정 | 미측정 | 미측정 | 미측정 | 미측정 | 미측정 | 미측정 | 미측정 | pending |
| stochastic physics | I/K/W | 사전 확정 | 미측정 | 미측정 | 미측정 | 미측정 | 미측정 | 미측정 | 미측정 | 미측정 | pending |

## 11. 확립/관행/논쟁과 이식 판정

| 구분 | 결론 | 근거 |
|---|---|---|
| 확립 | 올바른 주변분포 아래에서 평균 효과 보존과 공분산에 의한 분산 변화 | https://arxiv.org/html/2605.04732v1 |
| 확립(조건부) | 공통 rollout 이후 동일 정책, 독립 전이 표 등 조건에서 DD 분산 비증가 | https://arxiv.org/html/2605.04732v1 |
| 확립(모형 조건부) | 점프 과정의 채널별 위험시간 및 공유/잔여 강도 분해 | https://doi.org/10.3390/e25081168 ; https://doi.org/10.1063/1.4790650 |
| 관행 | 2023년 typed key, 2024–2025년 적응형 solver용 재현 경로 | https://docs.jax.dev/en/latest/jep/9263-typed-keys.html ; https://arxiv.org/abs/2405.06464 |
| 관행 | 시드 선택을 BO 획득에 포함하고 ML의 다양한 분산원을 비교 | https://doi.org/10.1287/opre.2021.2208 ; https://arxiv.org/abs/2103.03098 |
| 논쟁/조건부 | 학습형 결합으로 낮은 분산을 얻는 것이 참된 인과 기제를 발견한 것인가? 일반적으로 식별되지 않으며 목적별 가정임 | https://arxiv.org/abs/2111.06888 ; https://doi.org/10.3982/QE1273 |
| 실증 반례 | 공통 경로 CRP가 항상 순차 CRN보다 우월하지 않으며, 전체 공유가 독립보다 악화 가능 | https://doi.org/10.1063/1.4790650 ; https://arxiv.org/html/2605.04732v1 |
| not found | 실제 자동차 인바운드 물류와 AMS의 VRR/VRF, 배포 가중치, 공개 paired raw data, 실제 상태의 강도 모형 검증, 보편적인 최소 시드 수 | 내부 실행 및 외부 실측 필요 |
| not found | 2026년 이후의 문헌, 조사 범위에서 확인 가능한 모든 관련 논문의 전수 목록, 전체 정책 수준의 DD 일반 DES 보장 | 기준일 이후 문헌 사용 금지, 본 보고서는 선택적 이웃 분야 조사 |

## 12. 조사 범위 및 한계

기존 일반 조사의 출처 목록을 추출한 뒤 새 문헌을 우선했다. 주요 검색 주제: rollout CRN, stochastic chemical sensitivity/CRP/CFD, Gumbel counterfactual coupling, Bayesian optimization CRN, ML benchmark variance, treatment-effect partial identification, virtual Brownian tree, JAX typed key. 2021–2026년에 나온 연구를 중심으로 하고, 2013·2019·2020년 화학 반응 연구는 최근 연구의 이론적 계보와 확인 가능한 수치 근거에 한하여 사용했다.

열람 범위: 2026 rollout의 arXiv HTML 정리·pseudocode·실험, 2022 BO의 출판사 기록 및 공개 사전 원고 표(페이지 이미지 확인), 2021 Gumbel 논문의 proceedings 및 본문 텍스트, 화학 논문의 저자 공개 PDF 텍스트 및 출판사/PMC 검색 원문, 2025 VBT 개정 PDF 및 공식 문서, 경제학 논문의 출판사 검색 원문(Table 5 포함), 2021 ML/RL 공식 초록·프로젝트와 rliable 코드. 일부 PDF 페이지 이미지 요청은 cache miss로 실패하고, 일부 MDPI/PMC/Wiley 본문 직접 접속은 429/403 또는 확인 화면으로 실패했다. 해당 내용은 검색으로 확인 가능한 원문 텍스트 및 별도의 원문 사본의 범위에만 근거했다. 그림에만 있는 정확 수치나 raw data는 not found 처리했다. BO 수치는 최종 출판판의 표와 대조하지 못했으므로 2019 공개 원고의 수치라고 표시했다. VBT의 게재 저널을 확인하지 못해 arXiv 버전으로 표시했다.

실제 프로젝트 코드를 변경하지 않았으며, 단위 fixture와 엔진 실험 모두 아직 실행하지 않았다. 모든 실험 계획의 표본수, 비교군, 예시 holdout, 마진 및 승인 조건은 사용자 확정 사항이 아닌 이 보고서의 제안이다. 특히 실제 미사용 판/원인 층, 물리적 공통 위험 채널, 배포 모집단 가중치는 실제 엔진 기록과 운영자료로 검증해야 한다. 본 연구에서 원문이 뒷받침하지 않는 보편적인 분산 감소율이나 실물 정확성은 주장하지 않는다.

## 13. 최종 권고 — 이웃 분야가 우리 사례에서 바꾸는 것 → 출처

| ID | 우리 사례에 추가할 변경 | 근거 원문 URL |
|---|---|---|
| Q115-A01 | 전체 정책과 단일 레버 rollout의 CRN 계약을 분리; 공통 정책 suffix가 있는 때만 깊이별 결합 시험 | https://arxiv.org/html/2605.04732v1 ; https://rlj.org/papers/yadav2026using |
| Q115-A02 | 완벽한 주소 일치가 양의 공분산을 보장하지 않음을 반례 fixture로 검사 | https://arxiv.org/html/2605.04732v1 |
| Q115-A03 | 고장·마모 같은 상태 의존 사건을 달력 발생 번호 대신 채널별 누적 위험시간으로 연결 | https://doi.org/10.3390/e25081168 |
| Q115-A04 | 동일 채널에 한해 split coupling의 공유 강도·잔여 강도를 별도로 평가; 기존 K/CRP와 실측 비교 | https://doi.org/10.1063/1.4790650 ; https://doi.org/10.3390/e25081168 |
| Q115-A05 | 물리 솔버의 시간 간격이 달라도 확률 경로와 적분이 일치하는 VBT형 API 검토, tolerance와 설정 봉인 | https://arxiv.org/abs/2405.06464 ; https://docs.kidger.site/diffrax/api/brownian/ |
| Q115-A06 | 엔진 난수 키의 타입·의도적 공유·키 재사용 검사를 추가 | https://docs.jax.dev/en/latest/jep/9263-typed-keys.html ; https://docs.jax.dev/en/latest/_autosummary/jax.random.fold_in.html |
| Q115-A07 | 상태 의존 명목 범주는 역 CDF와 범주별 Gumbel을 비교; 배포 평균과 물리적 반사실 결합을 분리 | https://arxiv.org/abs/2111.06888 |
| Q115-A08 | 세계별 손해 확률과 '모든 시드 무손실' 주장에 결합의 물리적 근거 및 민감도 표시 | https://doi.org/10.3982/QE1273 ; https://arxiv.org/abs/2111.06888 |
| Q115-A09 | 기준판 재사용은 탐색 효율 수단, 새 세계 추가 및 독립 최종 확인을 강제 | https://doi.org/10.1287/opre.2021.2208 |
| Q115-A10 | 판·외생 시드·학습 시드·스냅샷 클러스터를 분산원으로 구별 | https://arxiv.org/abs/2103.03098 ; https://proceedings.mlsys.org/paper_files/paper/2021/hash/0184b0cd3cfb185989f858a1d9f5c1eb-Abstract.html |
| Q115-A11 | 층화 bootstrap과 성능 분포를 활용하되 공유 기준판 전체 벡터·실제 배포 가중치·희귀 꼬리를 보존 | https://agarwl.github.io/rliable/ ; https://github.com/google-research/rliable/blob/master/rliable/library.py |
| Q115-A12 | SE·RMSE·최적화 성능·수렴 차수와 paired variance를 혼동하지 않고 각각의 분모 및 계산시간을 기록 | https://doi.org/10.1063/1.4790650 ; https://arxiv.org/abs/2405.06464 ; https://arxiv.org/pdf/1910.09259 |
| Q115-A13 | 각 결합을 분석해 fixture와 독립 홀드아웃으로 반증 가능하게 검사하고 실제 VRF/배포 효과 미측정은 pending 처리 | https://arxiv.org/html/2605.04732v1 ; https://doi.org/10.3390/e25081168 ; https://doi.org/10.1287/opre.2021.2208 |
